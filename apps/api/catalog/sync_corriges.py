"""Rafraîchit le Markdown des corrigés publiés quand l'objet R2 change.

Le corps d'un corrigé brut ou guidé est stocké en base (``GeneratedCopy.contenu``,
écrit par ``ingest_catalog``). Le même Markdown est publié sur R2 sous
``corriges/<slug>/{brut,guide}.md`` (``sync_docs_to_r2 --canonique``). Sans ce
module, republier un corrigé sur R2 ne changeait pas ce que le site affiche.

À chaque passage de ``sync_catalog_from_r2`` :

1. liste ``corriges/`` avec les ETag (liste complète ou rien : une pagination
   coupée n'écrit rien) ;
2. pour chaque ligne ``corrige_brut`` / ``corrige_guide`` en base, la clé vient du
   slug recalculé depuis ``meta["epreuve"]``, comme à la publication ;
3. si l'ETag diffère de ``meta["r2_etag"]``, lit l'objet, réécrit les liens de
   figures (``reecrire_figures``, comme ``ingest_catalog``) et met à jour
   ``contenu`` si le texte change. L'ETag est retenu dans ``meta`` : l'objet n'est
   relu qu'après un nouvel envoi.

Une clé absente de R2 ne retire rien. Une lecture en erreur laisse la ligne telle
quelle. La revue (``analyse``) ne part pas sur R2 : elle n'est pas touchée.
"""

from __future__ import annotations

import logging
import threading
from collections import defaultdict
from dataclasses import dataclass, field

from django.db import transaction

from catalog.corriges import reecrire_figures, slug_source
from catalog.models import GeneratedCopy, NatureCopie
from catalog.sync_r2 import ListeInutilisable

logger = logging.getLogger(__name__)

PREFIXE = "corriges/"
_PAGES_MAX = 10_000
_FICHIER = {NatureCopie.CORRIGE_BRUT: "brut.md", NatureCopie.CORRIGE_GUIDE: "guide.md"}
_CLE_VERROU = (7482, 1082)
_verrou = threading.Lock()


@dataclass
class Bilan:
    """Ce qu'un passage a vu et fait (ou ferait, en dry-run)."""

    lus: list[str] = field(default_factory=list)
    mis_a_jour: list[tuple[str, str, str]] = field(default_factory=list)  # (fiche, nature, clé)
    etags_seuls: int = 0
    erreurs: list[str] = field(default_factory=list)


def lire_etags(client, bucket: str, prefixe: str = PREFIXE) -> dict[str, str]:
    """``{clé: etag}`` des Markdown de corrigés. Lève ``ListeInutilisable`` si incomplet."""
    jeton = ""
    vus: set[str] = set()
    etags: dict[str, str] = {}
    for _ in range(_PAGES_MAX):
        kwargs: dict = {"Bucket": bucket, "Prefix": prefixe}
        if jeton:
            kwargs["ContinuationToken"] = jeton
        try:
            page = client.list_objects_v2(**kwargs)
        except Exception as exc:
            raise ListeInutilisable(prefixe) from exc
        if not isinstance(page, dict):
            raise ListeInutilisable(prefixe)
        for objet in page.get("Contents") or []:
            if not isinstance(objet, dict):
                continue
            cle = objet.get("Key") or ""
            if cle.endswith(("/brut.md", "/guide.md")):
                etags[cle] = str(objet.get("ETag") or "").strip('"')
        if not page.get("IsTruncated"):
            return etags
        suivant = page.get("NextContinuationToken") or ""
        if not suivant or suivant in vus:
            raise ListeInutilisable(f"{prefixe} pagination coupée")
        vus.add(suivant)
        jeton = suivant
    raise ListeInutilisable(f"{prefixe} pagination coupée")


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


def _prendre_verrou() -> bool:
    from django.db import connection

    if connection.vendor != "postgresql":
        return True
    with connection.cursor() as curseur:
        curseur.execute("SELECT pg_try_advisory_lock(%s, %s)", list(_CLE_VERROU))
        (pris,) = curseur.fetchone()
    return bool(pris)


def _relacher_verrou() -> None:
    from django.db import connection

    if connection.vendor != "postgresql":
        return
    with connection.cursor() as curseur:
        curseur.execute("SELECT pg_advisory_unlock(%s, %s)", list(_CLE_VERROU))


def _oublier_contenu(ligne: GeneratedCopy) -> None:
    ligne.__dict__.pop("contenu", None)


def rafraichir_corriges(client, bucket: str, *, dry_run: bool = False) -> Bilan:
    """Aligne ``contenu`` des corrigés sur R2 quand l'ETag a changé (voir le module)."""
    with _verrou:
        if not _prendre_verrou():
            logger.info("rafraîchissement des corrigés déjà en cours")
            return Bilan()
        try:
            return _rafraichir_corriges(client, bucket, dry_run=dry_run)
        finally:
            _relacher_verrou()


def _rafraichir_corriges(client, bucket: str, *, dry_run: bool = False) -> Bilan:
    etags = lire_etags(client, bucket)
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


def decrire(bilan: Bilan) -> list[str]:
    lignes = [f"corrigé mis à jour : {f} [{n}] depuis {c}" for f, n, c in bilan.mis_a_jour]
    lignes += [f"corrigé illisible : {e}" for e in bilan.erreurs]
    if bilan.lus:
        lignes.append(
            f"corrigés R2 : {len(bilan.lus)} objet(s) relu(s), "
            f"{len(bilan.mis_a_jour)} ligne(s) changée(s), {bilan.etags_seuls} inchangée(s)"
        )
    return lignes
