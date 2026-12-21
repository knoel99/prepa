"""Rafraîchit le Markdown des corrigés publiés quand l'objet R2 change.

Le corps d'un corrigé brut ou guidé est stocké en base (``GeneratedCopy.contenu``,
écrit par ``ingest_catalog``). Le même Markdown est publié sur R2 sous
``corriges/<slug>/{brut,guide}.md`` (``sync_docs_to_r2 --canonique``). Sans ce
module, republier un corrigé sur R2 ne changeait pas ce que le site affiche.

À chaque passage de ``sync_catalog_from_r2`` :

1. reçoit les ETag de ``corriges/`` tirés de l'inventaire complet de la commande
   (liste complète ou rien : une pagination coupée n'écrit rien) ;
2. pour chaque ligne ``corrige_brut`` / ``corrige_guide`` en base, la clé vient du
   slug recalculé depuis ``meta["epreuve"]``, comme à la publication ;
3. si l'ETag diffère de ``meta["r2_etag"]``, lit l'objet, réécrit les liens de
   figures (``reecrire_figures``, comme ``ingest_catalog``) et met à jour
   ``contenu`` si le texte change. L'ETag est retenu dans ``meta`` : l'objet n'est
   relu qu'après un nouvel envoi.

Une clé absente de R2 ne retire rien. Une lecture en erreur laisse la ligne telle
quelle. La revue (``analyse``) ne part pas sur R2 : elle n'est pas touchée.

**Journal des interventions** (``rafraichir_contributions``). La fiche lit ses signatures
dans ``corriges/<slug>/meta.json`` sur R2 (``catalog.historique``), mais l'instantané
calcule ✓✓ (``corrige_relu``) sur ``meta["contributions"]`` en base. Quand l'ETag de ce
``meta.json`` change, son journal est recopié dans la méta des lignes du corrigé
(ETag retenu sous ``r2_meta_etag``) : les deux affichages lisent alors le même journal.

**Création des corrigés absents** (``creer_corriges_absents``). Une clé
``corriges/<slug>/{brut,guide}.md`` sans ligne en base (le corrigé a été publié sur R2
mais ``ingest_catalog`` n'a jamais tourné contre la base de prod) donne une ligne
``corrige_brut`` / ``corrige_guide``, avec les mêmes champs qu'``ingest_catalog`` :

- ``<slug>`` est le slug **source** (``ccinp_mp-mpi-pc-psi-tpc-tsi_anglais_2026``).
  Une filière composée est rattachée à **chaque fiche par filière** (``ccinp_mp_…``,
  ``ccinp_mpi_…``…), comme ``ingest_catalog --fiches-par-filiere`` ; une fiche qui
  manque est créée comme dans ``sync_r2`` (libellés du registre via
  ``catalog.libelles_registre``, sinon segments de la clé ; alias X/X-ENS appliqués) ;
  une clé d'alias (ancienne clé d'un corrigé, ``ALIAS_DOUBLONS_CORRIGES``) passe après
  les clés canoniques : si les deux existent, la ligne suit l'objet que la publication
  met à jour ;
- contenu relu sur R2, figures réécrites par ``reecrire_figures`` (slug source) ;
- ``meta`` : ``epreuve`` (libellés dont le slug recalculé redonne la clé, ce qui
  permet le rafraîchissement par ETag ci-dessus), ``slug``, ``slug_source``,
  ``r2_etag``, ``figures`` = ``[]``, ``modele``, ``origine``.

R2 ne porte ni la méta ni la revue : valeurs par défaut documentées
(``VALEURS_PAR_DEFAUT``). ``provider`` = ``claude-code`` (celui d'``ingest_catalog``
sans méta, et celui de tous les corrigés publiés à ce jour) : un ``ingest_catalog``
ultérieur depuis le poste met donc à jour la même ligne au lieu d'en ajouter une.
``model`` vide, ``avec_rapport_jury`` faux, ``cout_usd`` nul, ``analyse`` vide.

Une fiche qui a déjà une ligne de cette nature (quel que soit le provider) n'est pas
touchée : idempotent. ``dry_run`` décrit ce qui serait créé sans rien lire ni écrire.
"""

from __future__ import annotations

import json
import logging
from collections import defaultdict
from dataclasses import dataclass, field

from django.db import transaction

from catalog.alias_identite import est_source_alias, identite_canonique
from catalog.corriges import reecrire_figures, slug_source, slug_valide
from catalog.filieres import decouper_liste, libelle_filiere
from catalog.libelles_registre import contient_marqueur_demo, libelles_officiels
from catalog.models import ExamContext, GeneratedCopy, NatureCopie

logger = logging.getLogger(__name__)

PREFIXE = "corriges/"
_FICHIER = {NatureCopie.CORRIGE_BRUT: "brut.md", NatureCopie.CORRIGE_GUIDE: "guide.md"}


#: Champs qu'``ingest_catalog`` lit dans la méta locale et que R2 ne porte pas.
VALEURS_PAR_DEFAUT = {
    "provider": "claude-code",
    "model": "",
    "avec_rapport_jury": False,
    "cout_usd": None,
    "analyse": "",
}
ORIGINE = "sync_catalog_from_r2"
_NATURE = {fichier: nature for nature, fichier in _FICHIER.items()}


@dataclass
class Bilan:
    """Ce qu'un passage a vu et fait (ou ferait, en dry-run)."""

    lus: list[str] = field(default_factory=list)
    mis_a_jour: list[tuple[str, str, str]] = field(default_factory=list)  # (fiche, nature, clé)
    etags_seuls: int = 0
    erreurs: list[str] = field(default_factory=list)


def etags_corriges(objets: dict[str, tuple[str, str]]) -> dict[str, str]:
    """``{clé: etag}`` des Markdown de corrigés, tirés de l'inventaire déjà lu."""
    return {
        cle: etag
        for cle, (etag, _modifie) in objets.items()
        if cle.startswith(PREFIXE) and cle.endswith(("/brut.md", "/guide.md"))
    }


def etags_metas(objets: dict[str, tuple[str, str]]) -> dict[str, str]:
    """``{clé: etag}`` des ``corriges/<slug>/meta.json``, tirés de l'inventaire déjà lu."""
    return {
        cle: etag
        for cle, (etag, _modifie) in objets.items()
        if cle.startswith(PREFIXE) and cle.endswith("/meta.json")
    }


def rafraichir_contributions(
    client, bucket: str, etags: dict[str, str], *, dry_run: bool = False
) -> Bilan:
    """Recopie le journal publié (``contributions`` du ``meta.json`` R2) dans la méta en base."""
    bilan = Bilan()
    par_cle: dict[str, list[GeneratedCopy]] = defaultdict(list)
    lignes = (
        GeneratedCopy.objects.filter(nature__in=list(_FICHIER))
        .select_related("epreuve")
        .defer("contenu", "analyse")
        .iterator(chunk_size=64)
    )
    for ligne in lignes:
        cle = cle_corrige(ligne)
        cle_meta = cle and cle.rsplit("/", 1)[0] + "/meta.json"
        meta = ligne.meta if isinstance(ligne.meta, dict) else {}
        if cle_meta in etags and meta.get("r2_meta_etag") != etags[cle_meta]:
            par_cle[cle_meta].append(ligne)
    for cle in sorted(par_cle):
        try:
            journal = json.loads(_lire(client, bucket, cle)).get("contributions")
        except Exception as exc:  # une lecture ratée ne bloque pas les autres
            bilan.erreurs.append(f"{cle} : {type(exc).__name__}")
            continue
        bilan.lus.append(cle)
        for ligne in par_cle[cle]:
            meta = dict(ligne.meta) if isinstance(ligne.meta, dict) else {}
            # Pas de journal publié : on garde celui de la base.
            change = isinstance(journal, list) and meta.get("contributions") != journal
            if change:
                meta["contributions"] = journal
                bilan.mis_a_jour.append((ligne.epreuve.slug, ligne.nature, cle))
            else:
                bilan.etags_seuls += 1
            if not dry_run:
                meta["r2_meta_etag"] = etags[cle]
                ligne.meta = meta
                ligne.save(update_fields=["meta"])
    return bilan


def cle_corrige(ligne: GeneratedCopy) -> str | None:
    """Clé R2 du Markdown d'une ligne de corrigé, ou None si la méta ne la donne pas."""
    from bellecopie.corpus.index import slug as slug_canonique

    fichier = _FICHIER.get(ligne.nature)
    meta = ligne.meta if isinstance(ligne.meta, dict) else {}
    ep = meta.get("epreuve")
    if fichier is None or not isinstance(ep, dict):
        return None
    try:
        sg = slug_canonique(ep["concours"], ep["filiere"], ep["matiere"], int(ep["annee"]))
    except (KeyError, TypeError, ValueError):
        return None
    return f"{PREFIXE}{sg}/{fichier}"


def _lire(client, bucket: str, cle: str) -> str:
    objet = client.get_object(Bucket=bucket, Key=cle)
    return objet["Body"].read().decode("utf-8")


def _oublier_contenu(ligne: GeneratedCopy) -> None:
    ligne.__dict__.pop("contenu", None)


def rafraichir_corriges(
    client, bucket: str, etags: dict[str, str], *, dry_run: bool = False
) -> Bilan:
    """Aligne ``contenu`` des corrigés sur R2 quand l'ETag a changé (voir le module).

    ``etags`` : ``etags_corriges`` de l'inventaire complet déjà lu.
    """
    bilan = Bilan()
    par_cle: dict[str, list[GeneratedCopy]] = defaultdict(list)
    lignes = (
        GeneratedCopy.objects.filter(nature__in=list(_FICHIER))
        .select_related("epreuve")
        .defer("contenu", "analyse")
        .iterator(chunk_size=64)
    )
    for ligne in lignes:
        cle = cle_corrige(ligne)
        if cle and cle in etags:
            meta = ligne.meta if isinstance(ligne.meta, dict) else {}
            if meta.get("r2_etag") != etags[cle]:
                par_cle[cle].append(ligne)

    for cle in sorted(par_cle):
        etag = etags[cle]
        texte = ""
        try:
            texte = _lire(client, bucket, cle)
        except Exception as exc:  # une lecture ratée ne bloque pas les autres
            bilan.erreurs.append(f"{cle} : {type(exc).__name__}")
            continue
        if not texte.strip():
            bilan.erreurs.append(f"{cle} : objet vide")
            continue
        bilan.lus.append(cle)
        for ligne in par_cle[cle]:
            meta = dict(ligne.meta) if isinstance(ligne.meta, dict) else {}
            sg = cle[len(PREFIXE) :].split("/", 1)[0]
            contenu = reecrire_figures(texte, slug_source(meta, sg)).contenu
            change = contenu != ligne.contenu
            if change:
                bilan.mis_a_jour.append((ligne.epreuve.slug, ligne.nature, cle))
            else:
                bilan.etags_seuls += 1
            if not dry_run:
                meta["r2_etag"] = etag
                ligne.meta = meta
                champs = ["meta"]
                if change:
                    ligne.contenu = contenu
                    champs.append("contenu")
                with transaction.atomic():
                    ligne.save(update_fields=champs)
            _oublier_contenu(ligne)
        texte = ""
        par_cle[cle].clear()
    return bilan


def absents(cles: set[str]) -> list[str]:
    """Corrigés publiés en base dont le Markdown n'est pas dans l'inventaire R2.

    Lecture par paquets. N'écrit rien.
    """
    lignes: list[str] = []
    qs = (
        GeneratedCopy.objects.filter(nature__in=list(_FICHIER))
        .select_related("epreuve")
        .defer("contenu", "analyse")
        .iterator(chunk_size=64)
    )
    for ligne in qs:
        cle = cle_corrige(ligne)
        if cle is not None and cle in cles:
            continue
        cible = cle or "(clé inconnue)"
        lignes.append(f"corrigé absent de R2 : {ligne.epreuve.slug} [{ligne.nature}] {cible}")
    return lignes


@dataclass(frozen=True)
class Identite:
    """Ce qu'une clé ``corriges/<slug>/`` dit de son épreuve."""

    slug: str  # slug source, celui de la clé
    epreuve: dict  # libellés dont le slug recalculé redonne ``slug``
    fiches: tuple[tuple[str, tuple[str, str, str]], ...]  # (slug fiche, libellés à créer)
    annee: int


@dataclass
class BilanCreation:
    fiches_creees: list[str] = field(default_factory=list)
    lignes_creees: list[tuple[str, str, str]] = field(default_factory=list)  # (fiche, nature, clé)
    erreurs: list[str] = field(default_factory=list)


def identite_depuis_slug(sg: str) -> Identite | None:
    """Identité d'un slug source ``<concours>_<filière>_<matière>_<année>``, ou None."""
    from bellecopie.corpus.index import slug as slug_epreuve

    morceaux = sg.split("_") if slug_valide(sg) else []
    if len(morceaux) != 4 or not (morceaux[3].isdigit() and len(morceaux[3]) == 4):
        return None
    concours, filiere, matiere, annee_s = morceaux
    if not all((concours, filiere, matiere)) or contient_marqueur_demo(sg):
        return None
    annee = int(annee_s)
    simples = decouper_liste(filiere) or (filiere,)

    fiches = []
    for simple in simples:
        c, f, m = identite_canonique(concours, simple, matiere, annee)
        libelles = libelles_officiels(c, f, m, annee) or (c, f, m)
        fiches.append((slug_epreuve(c, f, m, annee), libelles))

    # Libellés de la méta : le slug recalculé doit redonner la clé (cle_corrige).
    officiels = libelles_officiels(concours, simples[0], matiere, annee)
    epreuve = {"concours": concours, "filiere": filiere, "matiere": matiere, "annee": annee}
    if officiels is not None:
        lib_filiere = libelle_filiere(filiere) if len(simples) > 1 else officiels[1]
        candidat = {
            "concours": officiels[0],
            "filiere": lib_filiere,
            "matiere": officiels[2],
            "annee": annee,
        }
        if slug_epreuve(officiels[0], lib_filiere, officiels[2], annee) == sg:
            epreuve = candidat
    return Identite(sg, epreuve, tuple(dict.fromkeys(fiches)), annee)


def _alias_en_dernier(sg: str) -> tuple[bool, str]:
    """Clé de tri : les clés d'une identité canonique avant celles d'un alias.

    Quand l'ancienne clé d'un alias (``ALIAS_DOUBLONS_CORRIGES``) et la clé canonique
    sont toutes deux sur R2, la ligne naît de la clé canonique : sa méta désigne l'objet
    que la publication met à jour, et le rafraîchissement par ETag le suit.
    """
    morceaux = sg.split("_")
    if len(morceaux) == 4 and morceaux[3].isdigit():
        concours, filiere, matiere, annee = morceaux
        simple = (decouper_liste(filiere) or (filiere,))[0]
        return est_source_alias(concours, simple, matiere, int(annee)), sg
    return False, sg


def _fiche(slug_fiche: str, libelles: tuple[str, str, str], annee: int, bilan) -> ExamContext:
    """Fiche existante (slug, sinon identité), ou créée comme ``catalog.fiches_registre``.

    Ni URL ni drapeau ``has_sujet`` / ``has_rapport`` en base : l'API les lit dans le
    registre à chaque requête (docs/PIPELINE.md, garde-fous). Une valeur stockée primerait
    sur le registre et figerait ce qu'une correction de ``banques.py`` ne changerait plus.
    """
    fiche = ExamContext.objects.filter(slug=slug_fiche).first()
    if fiche is not None:
        return fiche
    concours, filiere, matiere = libelles
    fiche = ExamContext.objects.filter(
        concours=concours, filiere=filiere, matiere=matiere, annee=annee
    ).first()
    if fiche is not None:
        return fiche
    bilan.fiches_creees.append(slug_fiche)
    return ExamContext.objects.create(
        slug=slug_fiche, concours=concours, filiere=filiere, matiere=matiere, annee=annee
    )


def creer_corriges_absents(
    client, bucket: str, etags: dict[str, str], *, dry_run: bool = False
) -> BilanCreation:
    """Crée les lignes des clés ``corriges/<slug>/{brut,guide}.md`` sans ligne en base.

    ``etags`` : ``etags_corriges`` de l'inventaire déjà lu. Voir la docstring du module
    pour les champs et les valeurs par défaut. Deux passages simultanés ne créent pas
    de doublon : l'unicité (épreuve, provider, nature) fait échouer le second.
    """
    bilan = BilanCreation()
    par_slug: dict[str, dict[str, tuple[str, str]]] = defaultdict(dict)
    for cle, etag in etags.items():
        morceaux = cle[len(PREFIXE) :].split("/") if cle.startswith(PREFIXE) else []
        if len(morceaux) == 2 and morceaux[1] in _NATURE:
            par_slug[morceaux[0]][_NATURE[morceaux[1]]] = (cle, etag)
    if not par_slug:
        return bilan
    tenues = set(
        GeneratedCopy.objects.filter(nature__in=list(_FICHIER)).values_list(
            "epreuve__slug", "nature"
        )
    )
    for sg in sorted(par_slug, key=_alias_en_dernier):
        identite = identite_depuis_slug(sg)
        if identite is None:
            bilan.erreurs.append(f"corriges/{sg}/ : slug hors contrat, ignoré")
            continue
        manquants = [
            (slug_fiche, libelles, nature)
            for slug_fiche, libelles in identite.fiches
            for nature in _FICHIER
            if nature in par_slug[sg] and (slug_fiche, nature) not in tenues
        ]
        if not manquants:
            continue
        if dry_run:
            existantes = set(
                ExamContext.objects.filter(slug__in=[s for s, _, _ in manquants]).values_list(
                    "slug", flat=True
                )
            )
            for slug_fiche in dict.fromkeys(s for s, _, _ in manquants):
                if slug_fiche not in existantes:
                    bilan.fiches_creees.append(slug_fiche)
            for slug_fiche, _, nature in manquants:
                bilan.lignes_creees.append((slug_fiche, nature, par_slug[sg][nature][0]))
            continue

        textes: dict[str, str] = {}
        for nature in dict.fromkeys(n for _, _, n in manquants):
            cle = par_slug[sg][nature][0]
            try:
                texte = _lire(client, bucket, cle)
            except Exception as exc:  # une lecture ratée ne bloque pas les autres
                bilan.erreurs.append(f"{cle} : {type(exc).__name__}")
                continue
            if not texte.strip():
                bilan.erreurs.append(f"{cle} : objet vide")
                continue
            textes[nature] = reecrire_figures(texte, sg).contenu
        if not textes:
            continue
        with transaction.atomic():
            for slug_fiche, libelles, nature in manquants:
                if nature not in textes:
                    continue
                cle, etag = par_slug[sg][nature]
                fiche = _fiche(slug_fiche, libelles, identite.annee, bilan)
                GeneratedCopy.objects.create(
                    epreuve=fiche,
                    provider=VALEURS_PAR_DEFAUT["provider"],
                    model=VALEURS_PAR_DEFAUT["model"],
                    nature=nature,
                    contenu=textes[nature],
                    analyse=VALEURS_PAR_DEFAUT["analyse"],
                    avec_rapport_jury=VALEURS_PAR_DEFAUT["avec_rapport_jury"],
                    cout_usd=VALEURS_PAR_DEFAUT["cout_usd"],
                    meta={
                        "epreuve": identite.epreuve,
                        "slug": sg,
                        "slug_source": sg,
                        "r2_etag": etag,
                        "figures": [],
                        "modele": {
                            "provider": VALEURS_PAR_DEFAUT["provider"],
                            "model": VALEURS_PAR_DEFAUT["model"],
                        },
                        "origine": ORIGINE,
                    },
                )
                tenues.add((fiche.slug, nature))
                bilan.lignes_creees.append((fiche.slug, nature, cle))
    return bilan


def decrire_creation(bilan: BilanCreation, *, dry_run: bool = False) -> list[str]:
    provider = VALEURS_PAR_DEFAUT["provider"]
    if dry_run:
        lignes = [f"créer la fiche {s} (corrigé sans fiche)" for s in bilan.fiches_creees]
        lignes += [
            f"créer le corrigé {f} [{n}] depuis {c} (provider {provider})"
            for f, n, c in bilan.lignes_creees
        ]
    else:
        lignes = [f"fiche créée pour un corrigé : {s}" for s in bilan.fiches_creees]
        lignes += [
            f"corrigé créé : {f} [{n}] depuis {c} (provider {provider})"
            for f, n, c in bilan.lignes_creees
        ]
    lignes += [f"corrigé non créé : {e}" for e in bilan.erreurs]
    return lignes


def decrire(bilan: Bilan) -> list[str]:
    lignes = [f"corrigé mis à jour : {f} [{n}] depuis {c}" for f, n, c in bilan.mis_a_jour]
    lignes += [f"corrigé illisible : {e}" for e in bilan.erreurs]
    if bilan.lus:
        lignes.append(
            f"corrigés R2 : {len(bilan.lus)} objet(s) relu(s), "
            f"{len(bilan.mis_a_jour)} ligne(s) changée(s), {bilan.etags_seuls} inchangée(s)"
        )
    return lignes
