"""Alignement des fiches sur les clés du seau.

Pour créer ou rattacher, seules les clés hiérarchiques comptent. La liste
brute (clés plates et noms contenant « demo » compris) sert seulement à
savoir si une clé déjà stockée est encore là. Un PDF ne fabrique pas le
Markdown d'à côté.

Aucune écriture n'est décidée ici : la commande applique le plan, ou pas.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from bellecopie.corpus.index import _slugify
from bellecopie.corpus.index import slug as slug_epreuve
from catalog.alias_identite import est_source_alias, identite_canonique
from catalog.fiches_registre import slugs_registre
from catalog.filieres import decouper_liste, est_simple
from catalog.libelles_registre import est_segment, libelles_a_corriger, libelles_officiels

_EXT_PUBLIEES = frozenset({"pdf", "md", "markdown"})
_EXT_MD = frozenset({"md", "markdown"})
_ROLES_ANNALE = frozenset({"sujet", "rapport"})
_ANNEE = re.compile(r"^\d{4}$")
_PAGES_MAX = 10_000


class ListeInutilisable(Exception):
    """Liste en erreur, tronquée, ou vide alors qu'un document de ce préfixe est en base."""


@dataclass(frozen=True)
class CleHierarchique:
    """Une clé publiée qui identifie une épreuve par ses segments."""

    cle: str
    racine: str
    concours: str
    filiere: str
    matiere: str
    annee: int
    nom: str
    ext: str

    @property
    def slug(self) -> str:
        """Segments du chemin, tels quels, joints par ``_``."""
        return f"{self.concours}_{self.filiere}_{self.matiere}_{self.annee}"


@dataclass(frozen=True)
class Fichiers:
    """Chemins stockés sur une fiche. Vide : plus aucun fichier retenu."""

    chemin_sujet_md: str = ""
    chemin_rapport_md: str = ""
    chemin_copie_md: str = ""
    cles_copies: tuple[str, ...] = ()

    def vide(self) -> bool:
        return not (
            self.chemin_sujet_md
            or self.chemin_rapport_md
            or self.chemin_copie_md
            or self.cles_copies
        )


@dataclass(frozen=True)
class Creation:
    concours: str
    filiere: str
    matiere: str
    annee: int
    slug: str
    has_sujet: bool
    has_rapport: bool
    fichiers: Fichiers
    filieres_liees: tuple[str, ...] = ()
    cles_annales: tuple[str, ...] = ()
    sujet_url: str = ""
    rapport_url: str = ""


@dataclass(frozen=True)
class MiseAJour:
    pk: int
    slug: str
    fichiers: Fichiers
    filieres_liees: tuple[str, ...] = ()
    cles_annales: tuple[str, ...] = ()
    sujet_url: str = ""
    rapport_url: str = ""
    #: (concours, filière, matière) officiels à poser à la place des segments de clé.
    libelles: tuple[str, ...] = ()


@dataclass(frozen=True)
class Suppression:
    pk: int
    slug: str
    # Slug simple qui reprend les copies en base avant l'effacement.
    slug_cible: str = ""


@dataclass(frozen=True)
class Deplacement:
    """Un objet à déplacer. La destination est la seule clé qui reste."""

    source: str
    destination: str


@dataclass(frozen=True)
class Plan:
    creations: tuple[Creation, ...] = ()
    mises_a_jour: tuple[MiseAJour, ...] = ()
    suppressions: tuple[Suppression, ...] = ()

    @property
    def a_un_diff(self) -> bool:
        return bool(self.creations or self.mises_a_jour or self.suppressions)


def _horodatage(valeur) -> str:
    if valeur is None or valeur == "":
        return ""
    iso = getattr(valeur, "isoformat", None)
    if callable(iso):
        return iso()
    return str(valeur)


def lire_objets(client, bucket: str, prefixe: str) -> dict[str, tuple[str, str]]:
    """``{clé: (etag, last_modified)}``. Lève si l'appel échoue ou si la pagination est coupée.

    La pagination s'arrête seulement quand une page n'est pas tronquée. Une page
    tronquée sans jeton de suite, un jeton qui se répète, ou le plafond de pages,
    rendent la liste inutilisable : l'appelant ne doit rien écrire.
    """
    prefixe_s3 = prefixe if prefixe.endswith("/") else f"{prefixe}/"
    jeton = ""
    jetons_vus: set[str] = set()
    objets: dict[str, tuple[str, str]] = {}
    for _ in range(_PAGES_MAX):
        kwargs: dict = {"Bucket": bucket, "Prefix": prefixe_s3}
        if jeton:
            kwargs["ContinuationToken"] = jeton
        try:
            page = client.list_objects_v2(**kwargs)
        except Exception as exc:
            raise ListeInutilisable(prefixe_s3) from exc
        if not isinstance(page, dict):
            raise ListeInutilisable(prefixe_s3)
        for objet in page.get("Contents") or []:
            if not isinstance(objet, dict):
                continue
            cle = objet.get("Key") or ""
            if not cle:
                continue
            etag = str(objet.get("ETag") or "").strip('"')
            objets[cle] = (etag, _horodatage(objet.get("LastModified")))
        if not page.get("IsTruncated"):
            return objets
        suivant = page.get("NextContinuationToken") or ""
        if not suivant or suivant in jetons_vus:
            raise ListeInutilisable(f"{prefixe_s3} pagination coupée")
        jetons_vus.add(suivant)
        jeton = suivant
    raise ListeInutilisable(f"{prefixe_s3} pagination coupée")


def lire_prefixe(client, bucket: str, prefixe: str) -> set[str]:
    """Toutes les clés du préfixe. Même garde de pagination que ``lire_objets``."""
    return set(lire_objets(client, bucket, prefixe))


def empreinte_objets(objets: dict[str, tuple[str, str]]) -> str:
    """Empreinte stable d'un inventaire (clé, ETag, LastModified)."""
    import hashlib

    lignes = [f"{cle}\t{etag}\t{modifie}" for cle, (etag, modifie) in sorted(objets.items())]
    return hashlib.sha256("\n".join(lignes).encode()).hexdigest()


def decouper(cle: str) -> CleHierarchique | None:
    """Identité d'une clé hiérarchique. Une liste de filières n'en est pas une."""
    parse = _lire_cle(cle)
    if parse is None or decouper_liste(parse.filiere):
        return None
    return parse


def appliquer_alias_identite(parse: CleHierarchique) -> CleHierarchique:
    """Réécrit concours/filière/matière selon ``ALIAS_IDENTITE``. La clé R2 ne bouge pas."""
    concours, filiere, matiere = identite_canonique(parse.concours, parse.filiere, parse.matiere)
    if (concours, filiere, matiere) == (parse.concours, parse.filiere, parse.matiere):
        return parse
    return CleHierarchique(
        parse.cle,
        parse.racine,
        concours,
        filiere,
        matiere,
        parse.annee,
        parse.nom,
        parse.ext,
    )


def analyser_commune(cle: str) -> tuple[CleHierarchique, tuple[str, ...]] | None:
    """Clé dont le segment filière est une liste, et les sigles dans l'ordre du chemin."""
    parse = _lire_cle(cle)
    if parse is None:
        return None
    liste = decouper_liste(parse.filiere)
    if liste is None:
        return None
    return parse, liste


def cle_sous_filiere(cle: str, filiere: str) -> str:
    """Même objet, segment filière remplacé. Les cinq autres segments ne bougent pas."""
    morceaux = cle.split("/")
    morceaux[2] = filiere
    return "/".join(morceaux)


def deplacements(cles: set[str]) -> tuple[Deplacement, ...]:
    """Un déplacement par objet dont la filière est une liste. Pas un par filière."""
    prevus: list[Deplacement] = []
    for cle in sorted(cles):
        info = analyser_commune(cle)
        if info is None:
            continue
        parse, liste = info
        destination = cle_sous_filiere(cle, liste[0])
        if destination != parse.cle:
            prevus.append(Deplacement(parse.cle, destination))
    return tuple(prevus)


def jeu_canonique(cles: set[str], moves: tuple[Deplacement, ...]) -> set[str]:
    """Clés après déplacement : la source sort, la destination entre, une fois."""
    sorties = set(cles)
    for move in moves:
        sorties.discard(move.source)
        sorties.add(move.destination)
    return sorties


def liens_effectifs(cles: set[str], epreuves) -> dict[tuple, tuple[str, ...]]:
    """Filières qui partagent un fichier. Le chemin liste, s'il est encore là, prime."""
    liens: dict[tuple, tuple[str, ...]] = {}
    for epreuve in epreuves:
        liees = _filieres_stockees(epreuve)
        if len(liees) >= 2:
            liens[_identite_stockee(epreuve, liees[0])] = liees
        liste = decouper_liste(getattr(epreuve, "filiere", "") or "")
        if liste:
            liens[_identite_stockee(epreuve, liste[0])] = liste
    for cle in cles:
        info = analyser_commune(cle)
        if info is None:
            continue
        parse, liste = info
        liens[(parse.concours, liste[0], parse.matiere, parse.annee)] = liste
    return liens


def appliquer_deplacements(client, bucket: str, moves: tuple[Deplacement, ...]) -> None:
    """Déplace chaque objet. Ne copie pas si la destination est déjà le même objet.

    Destination absente : copie puis suppression de la source.
    Destination identique (taille et ETag) : suppression de la source seule.
    Destination différente : on n'écrase pas et on ne supprime pas.
    """
    from catalog.document_store import _erreurs_boto, _est_absent

    erreur_coeur, erreur_client = _erreurs_boto()

    def tete(cle: str):
        try:
            return client.head_object(Bucket=bucket, Key=cle)
        except erreur_client as exc:
            if _est_absent(exc):
                return None
            raise
        except erreur_coeur:
            raise

    for move in moves:
        if move.source == move.destination:
            continue
        source = tete(move.source)
        if source is None:
            continue
        destination = tete(move.destination)
        if destination is not None:
            if _meme_objet(source, destination):
                client.delete_object(Bucket=bucket, Key=move.source)
            continue
        client.copy_object(
            Bucket=bucket,
            Key=move.destination,
            CopySource={"Bucket": bucket, "Key": move.source},
        )
        client.delete_object(Bucket=bucket, Key=move.source)


def _lire_cle(cle: str) -> CleHierarchique | None:
    """Clé hiérarchique publiée, ou ``None`` si elle ne sert pas à créer.

    Formes retenues :
    ``annales/<c>/<f>/<m>/<année>/sujet|rapport.<ext>`` et
    ``copies/<c>/<f>/<m>/<année>/<variante>.<ext>``.

    Ignorées : clé plate, ``programmes/``, tout nom contenant ``demo``,
    suffixe autre que pdf, md ou markdown (tex, meta, aux, log, …).
    """
    if not isinstance(cle, str) or not cle or "demo" in cle.lower():
        return None
    if cle.startswith("programmes/"):
        return None
    morceaux = cle.split("/")
    if len(morceaux) != 6:
        return None
    racine, concours, filiere, matiere, annee_s, fichier = morceaux
    if racine not in {"annales", "copies"}:
        return None
    if not _segment(concours) or not _segment(filiere) or not _segment(matiere):
        return None
    # Le plafond de filière est celui de la colonne : une composée
    # (« mp-mpi-pc-psi-tpc-tsi ») tient, une plus longue est ignorée.
    if len(concours) > 64 or len(filiere) > _plafond_filiere() or len(matiere) > 64:
        return None
    if not _ANNEE.fullmatch(annee_s):
        return None
    if "." not in fichier:
        return None
    nom, ext = fichier.rsplit(".", 1)
    ext = ext.lower()
    if not _segment(nom) or ext not in _EXT_PUBLIEES:
        return None
    if racine == "annales" and nom not in _ROLES_ANNALE:
        return None
    slug = f"{concours}_{filiere}_{matiere}_{annee_s}"
    if len(slug) > 160:
        return None
    return CleHierarchique(cle, racine, concours, filiere, matiere, int(annee_s), nom, ext)


def cles_stockees(epreuve) -> list[str]:
    """Clés déjà écrites sur la fiche, chemins puis ``cles_copies``."""
    trouvees: list[str] = []
    for champ in ("chemin_sujet_md", "chemin_rapport_md", "chemin_copie_md"):
        valeur = (getattr(epreuve, champ, "") or "").strip()
        if valeur and valeur not in trouvees:
            trouvees.append(valeur)
    for brut in getattr(epreuve, "cles_copies", None) or []:
        if not isinstance(brut, str):
            continue
        valeur = brut.strip()
        if valeur and valeur not in trouvees:
            trouvees.append(valeur)
    return trouvees


def garde_prefixes(annales: set[str], copies: set[str], epreuves) -> None:
    """Un préfixe vide alors qu'une fiche garde un document de ce préfixe est inutilisable."""
    stockees: list[str] = []
    for epreuve in epreuves:
        stockees.extend(cles_stockees(epreuve))
    if not annales and any(cle.startswith("annales/") for cle in stockees):
        raise ListeInutilisable("préfixe annales vide")
    if not copies and any(cle.startswith("copies/") for cle in stockees):
        raise ListeInutilisable("préfixe copies vide")


def preparer(annales: set[str], copies: set[str], epreuves, liens=None) -> Plan:
    """Plan d'écritures. Lève ``ListeInutilisable`` sans produire de plan applicable.

    ``liens`` associe l'identité canonique (concours, première filière, matière,
    année) aux filières simples qui partagent le fichier. Une filière seule
    suit le chemin, comme avant.
    """
    garde_prefixes(annales, copies, epreuves)
    brut = set(annales) | set(copies)
    liens = dict(liens or {})
    par_slug: dict[str, list[CleHierarchique]] = {}
    for cle in brut:
        parse = decouper(cle)
        if parse is None:
            continue
        parse = appliquer_alias_identite(parse)
        par_slug.setdefault(parse.slug, []).append(parse)

    par_slug_existant, par_identite = _indexer(epreuves)
    creations: list[Creation] = []
    mises_a_jour: list[MiseAJour] = []
    suppressions: list[Suppression] = []
    slugs_tenus: set[str] = set()
    slug_par_identite: dict[tuple, str] = {}

    for slug in sorted(par_slug):
        cles = par_slug[slug]
        premiere = cles[0]
        identite = (premiere.concours, premiere.filiere, premiere.matiere, premiere.annee)
        filieres = _filieres_du_groupe(identite, liens)
        _poser_groupe(
            identite,
            filieres,
            cles,
            brut,
            epreuves,
            par_slug_existant,
            par_identite,
            creations,
            mises_a_jour,
            slugs_tenus,
            slug_par_identite,
        )

    _poser_listes_plates(
        brut,
        epreuves,
        par_slug_existant,
        par_identite,
        creations,
        mises_a_jour,
        slugs_tenus,
        slug_par_identite,
    )

    for epreuve in epreuves:
        liste = decouper_liste(getattr(epreuve, "filiere", "") or "")
        if not liste:
            continue
        identite = _identite_stockee(epreuve, liste[0])
        cible = slug_par_identite.get(identite)
        if not cible or epreuve.slug in slugs_tenus:
            continue
        suppressions.append(Suppression(epreuve.pk, epreuve.slug, cible))
        slugs_tenus.add(epreuve.slug)

    for slug in sorted(par_slug_existant):
        if slug in slugs_tenus:
            continue
        epreuve = par_slug_existant[slug]
        # Ancienne identité aliasée : vider les pointeurs (les clés vont à la
        # fiche canonique) sans supprimer la ligne ici. Les fiches HEC 2025 sont
        # supprimées par la migration `catalog/0014_suppression_fiches_hec`.
        if est_source_alias(
            _slugify(getattr(epreuve, "concours", "") or ""),
            _slugify(getattr(epreuve, "filiere", "") or ""),
            _slugify(getattr(epreuve, "matiere", "") or ""),
        ):
            fichiers_vides = Fichiers()
            if not _aligne(epreuve, fichiers_vides, (), ()):
                mises_a_jour.append(MiseAJour(epreuve.pk, slug, fichiers_vides, (), ()))
            continue
        fichiers = _fichiers(epreuve, [], brut)
        if fichiers.vide() and not _annales_encore_la(epreuve, brut) and _peut_supprimer(epreuve):
            suppressions.append(Suppression(epreuve.pk, slug))
            continue
        if not _aligne(epreuve, fichiers, _filieres_stockees(epreuve), _annales_stockees(epreuve)):
            mises_a_jour.append(
                MiseAJour(
                    epreuve.pk,
                    slug,
                    fichiers,
                    _filieres_stockees(epreuve),
                    _annales_stockees(epreuve),
                )
            )

    return Plan(tuple(creations), tuple(mises_a_jour), tuple(suppressions))


def decrire(plan: Plan) -> list[str]:
    """Lignes affichées par ``--dry-run`` et par le passage réel."""
    lignes: list[str] = []
    for creation in plan.creations:
        lignes.append(f"créer {creation.slug} {_resume(creation.fichiers)}")
    for maj in plan.mises_a_jour:
        libelles = f" libellés « {' / '.join(maj.libelles)} »" if maj.libelles else ""
        lignes.append(f"mettre à jour {maj.slug} {_resume(maj.fichiers)}{libelles}")
    for suppression in plan.suppressions:
        lignes.append(f"supprimer {suppression.slug}")
    if not lignes:
        lignes.append("aucun écart")
    return lignes


def ecrire(plan: Plan) -> None:
    """Applique le plan. L'appelant tient la transaction."""
    from catalog.models import ExamContext

    for creation in plan.creations:
        ExamContext.objects.create(
            concours=creation.concours,
            filiere=creation.filiere,
            matiere=creation.matiere,
            annee=creation.annee,
            slug=creation.slug,
            has_sujet=creation.has_sujet,
            has_rapport=creation.has_rapport,
            sujet_url=creation.sujet_url,
            rapport_url=creation.rapport_url,
            chemin_sujet_md=creation.fichiers.chemin_sujet_md,
            chemin_rapport_md=creation.fichiers.chemin_rapport_md,
            chemin_copie_md=creation.fichiers.chemin_copie_md,
            cles_copies=list(creation.fichiers.cles_copies),
            filieres_liees=list(creation.filieres_liees),
            cles_annales=list(creation.cles_annales),
        )
    for maj in plan.mises_a_jour:
        epreuve = ExamContext.objects.get(pk=maj.pk)
        epreuve.chemin_sujet_md = maj.fichiers.chemin_sujet_md
        epreuve.chemin_rapport_md = maj.fichiers.chemin_rapport_md
        epreuve.chemin_copie_md = maj.fichiers.chemin_copie_md
        epreuve.cles_copies = list(maj.fichiers.cles_copies)
        epreuve.filieres_liees = list(maj.filieres_liees)
        epreuve.cles_annales = list(maj.cles_annales)
        champs = [
            "chemin_sujet_md",
            "chemin_rapport_md",
            "chemin_copie_md",
            "cles_copies",
            "filieres_liees",
            "cles_annales",
            "updated_at",
        ]
        if maj.sujet_url and not (epreuve.sujet_url or "").strip():
            epreuve.sujet_url = maj.sujet_url
            champs.append("sujet_url")
        if maj.rapport_url and not (epreuve.rapport_url or "").strip():
            epreuve.rapport_url = maj.rapport_url
            champs.append("rapport_url")
        if maj.libelles:
            epreuve.concours, epreuve.filiere, epreuve.matiere = maj.libelles
            champs += ["concours", "filiere", "matiere"]
        epreuve.save(update_fields=champs)
    for suppression in plan.suppressions:
        source = ExamContext.objects.filter(pk=suppression.pk).first()
        if source is None:
            continue
        if suppression.slug_cible:
            cible = ExamContext.objects.filter(slug=suppression.slug_cible).first()
            if cible is not None:
                for copie in list(source.copies.all()):
                    if cible.copies.filter(provider=copie.provider, nature=copie.nature).exists():
                        continue
                    copie.epreuve = cible
                    copie.save(update_fields=["epreuve", "updated_at"])
        source.delete()


def _poser_groupe(
    identite,
    filieres,
    cles,
    brut,
    epreuves,
    par_slug,
    par_identite,
    creations,
    mises_a_jour,
    slugs_tenus,
    slug_par_identite,
) -> None:
    """Une ligne par filière simple. Toutes pointent les mêmes clés."""
    concours, _filiere, matiere, annee = identite
    partage = len(filieres) > 1
    liees = filieres if partage else ()
    annale = tuple(sorted(cle.cle for cle in cles if cle.racine == "annales")) if partage else ()
    sujet_url, rapport_url = _urls_liste(epreuves, concours, matiere, annee, filieres)
    base = _trouver(par_slug, par_identite, concours, filieres[0], matiere, annee)
    fichiers = _fichiers(base, cles, brut)
    has_sujet = any(cle.racine == "annales" and cle.nom == "sujet" for cle in cles)
    has_rapport = any(cle.racine == "annales" and cle.nom == "rapport" for cle in cles)
    for filiere in filieres:
        _poser_ligne(
            concours,
            filiere,
            matiere,
            annee,
            fichiers,
            liees,
            annale,
            has_sujet,
            has_rapport,
            sujet_url,
            rapport_url,
            par_slug,
            par_identite,
            creations,
            mises_a_jour,
            slugs_tenus,
            slug_par_identite,
        )


def _poser_listes_plates(
    brut,
    epreuves,
    par_slug,
    par_identite,
    creations,
    mises_a_jour,
    slugs_tenus,
    slug_par_identite,
) -> None:
    """Liste dont le fichier est encore une clé plate : une ligne par filière, même clé."""
    for epreuve in epreuves:
        liste = decouper_liste(getattr(epreuve, "filiere", "") or "")
        if not liste:
            continue
        identite = _identite_stockee(epreuve, liste[0])
        if identite in slug_par_identite:
            continue
        cles = _cles_plates(epreuve, brut)
        if not cles:
            continue
        _concours, _filiere, _matiere, annee = identite
        fichiers, annale = _fichiers_plats(cles)
        sujet_url, rapport_url = _urls_liste(epreuves, _concours, _matiere, annee, liste)
        has_sujet = any("/sujet." in cle for cle in annale)
        has_rapport = any("/rapport." in cle for cle in annale)
        for simple in liste:
            _poser_ligne(
                epreuve.concours,
                simple,
                epreuve.matiere,
                annee,
                fichiers,
                liste,
                annale,
                has_sujet,
                has_rapport,
                sujet_url,
                rapport_url,
                par_slug,
                par_identite,
                creations,
                mises_a_jour,
                slugs_tenus,
                slug_par_identite,
            )


def _poser_ligne(
    concours,
    filiere,
    matiere,
    annee,
    fichiers,
    liees,
    annale,
    has_sujet,
    has_rapport,
    sujet_url,
    rapport_url,
    par_slug,
    par_identite,
    creations,
    mises_a_jour,
    slugs_tenus,
    slug_par_identite,
) -> None:
    slug = slug_epreuve(concours, filiere, matiere, annee)
    epreuve = _trouver(par_slug, par_identite, concours, filiere, matiere, annee)
    cle_identite = _cle_identite(concours, filiere, matiere, annee)
    if epreuve is None:
        # Libellés du registre pour la même épreuve, sinon les segments de la clé.
        libelles = libelles_officiels(concours, filiere, matiere, annee)
        if libelles is not None:
            concours, filiere, matiere = libelles
        creations.append(
            Creation(
                concours=concours,
                filiere=filiere,
                matiere=matiere,
                annee=annee,
                slug=slug,
                has_sujet=has_sujet,
                has_rapport=has_rapport,
                fichiers=fichiers,
                filieres_liees=liees,
                cles_annales=annale,
                sujet_url=sujet_url,
                rapport_url=rapport_url,
            )
        )
        slugs_tenus.add(slug)
        slug_par_identite[cle_identite] = slug
        return
    # Le slug d'une épreuve déjà simple ne bouge pas.
    slugs_tenus.add(epreuve.slug)
    slug_par_identite[cle_identite] = epreuve.slug
    sujet = sujet_url if not (epreuve.sujet_url or "").strip() else ""
    rapport = rapport_url if not (epreuve.rapport_url or "").strip() else ""
    libelles = libelles_a_corriger(epreuve)
    if libelles or not _aligne(epreuve, fichiers, liees, annale, sujet, rapport):
        mises_a_jour.append(
            MiseAJour(epreuve.pk, epreuve.slug, fichiers, liees, annale, sujet, rapport, libelles)
        )


def _filieres_du_groupe(identite, liens) -> tuple[str, ...]:
    filieres = liens.get(identite) or (identite[1],)
    if identite[1] not in filieres:
        return (identite[1],) + tuple(filiere for filiere in filieres if filiere != identite[1])
    return tuple(filieres)


def _indexer(epreuves):
    par_slug = {}
    par_identite = {}
    for epreuve in epreuves:
        par_slug[epreuve.slug] = epreuve
        cle = (
            _slugify(epreuve.concours),
            _slugify(epreuve.filiere),
            _slugify(epreuve.matiere),
            int(epreuve.annee),
        )
        par_identite.setdefault(cle, epreuve)
    return par_slug, par_identite


def _cle_identite(concours, filiere, matiere, annee) -> tuple:
    return (_slugify(concours), _slugify(filiere), _slugify(matiere), int(annee))


def _trouver(par_slug, par_identite, concours, filiere, matiere, annee):
    trouve = par_slug.get(slug_epreuve(concours, filiere, matiere, annee))
    if trouve is not None:
        return trouve
    return par_identite.get(_cle_identite(concours, filiere, matiere, annee))


def _identite_stockee(epreuve, filiere: str) -> tuple:
    return _cle_identite(
        getattr(epreuve, "concours", "") or "",
        filiere,
        getattr(epreuve, "matiere", "") or "",
        epreuve.annee,
    )


def _filieres_stockees(epreuve) -> tuple[str, ...]:
    brut = getattr(epreuve, "filieres_liees", None)
    if not isinstance(brut, list):
        return ()
    vues: list[str] = []
    for item in brut:
        if not isinstance(item, str):
            continue
        propre = item.strip().lower()
        if est_simple(propre) and propre not in vues:
            vues.append(propre)
    return tuple(vues)


def _annales_stockees(epreuve) -> tuple[str, ...]:
    return _liste_triee(getattr(epreuve, "cles_annales", None))


def _annales_encore_la(epreuve, brut: set[str]) -> bool:
    return any(cle in brut for cle in _annales_stockees(epreuve))


def _aligne(epreuve, fichiers, liees, annale, sujet_url="", rapport_url="") -> bool:
    if not _fichiers_egaux(epreuve, fichiers):
        return False
    if _filieres_stockees(epreuve) != liees:
        return False
    if _annales_stockees(epreuve) != annale:
        return False
    if sujet_url and not (getattr(epreuve, "sujet_url", "") or "").strip():
        return False
    return not (rapport_url and not (getattr(epreuve, "rapport_url", "") or "").strip())


def _urls_liste(epreuves, concours, matiere, annee, filieres) -> tuple[str, str]:
    if len(filieres) < 2:
        return "", ""
    sujet = rapport = ""
    for epreuve in epreuves:
        liste = decouper_liste(getattr(epreuve, "filiere", "") or "")
        if liste != filieres:
            continue
        if _identite_stockee(epreuve, liste[0]) != (concours, filieres[0], matiere, annee):
            continue
        sujet = sujet or (getattr(epreuve, "sujet_url", "") or "")
        rapport = rapport or (getattr(epreuve, "rapport_url", "") or "")
    return sujet, rapport


def _cles_plates(epreuve, brut: set[str]) -> list[str]:
    slug = epreuve.slug
    candidats = [
        f"annales/{slug}/{role}.{ext}"
        for role in ("sujet", "rapport")
        for ext in ("pdf", "md", "markdown")
    ]
    candidats.extend(f"copies/{slug}.{ext}" for ext in ("pdf", "md", "markdown"))
    candidats.extend(cles_stockees(epreuve))
    vues: list[str] = []
    for cle in candidats:
        if cle in brut and cle not in vues and analyser_commune(cle) is None:
            vues.append(cle)
    return vues


def _fichiers_plats(cles: list[str]) -> tuple[Fichiers, tuple[str, ...]]:
    annale = tuple(sorted(cle for cle in cles if cle.startswith("annales/")))
    copies = tuple(sorted(cle for cle in cles if cle.startswith("copies/")))

    def markdown(role: str) -> str:
        for ext in ("md", "markdown"):
            for cle in annale:
                if cle.endswith(f"/{role}.{ext}"):
                    return cle
        return ""

    return Fichiers(markdown("sujet"), markdown("rapport"), "", copies), annale


def _meme_objet(source: dict, destination: dict) -> bool:
    meme_etag = source.get("ETag") == destination.get("ETag")
    meme_taille = source.get("ContentLength") == destination.get("ContentLength")
    return meme_etag and meme_taille


def _plafond_filiere() -> int:
    """Longueur stockable de ``ExamContext.filiere``. La découpe ne peut pas diverger."""
    from catalog.models import ExamContext

    return ExamContext._meta.get_field("filiere").max_length


def _segment(valeur: str) -> bool:
    return bool(valeur) and valeur not in {".", ".."}


def _resume(fichiers: Fichiers) -> str:
    copies = ",".join(fichiers.cles_copies) if fichiers.cles_copies else "-"
    return (
        f"sujet={fichiers.chemin_sujet_md or '-'} "
        f"rapport={fichiers.chemin_rapport_md or '-'} "
        f"copies={copies}"
    )


def _liste_triee(valeur) -> tuple[str, ...]:
    if not isinstance(valeur, list):
        return ()
    vues: list[str] = []
    for brut in valeur:
        if not isinstance(brut, str):
            continue
        cle = brut.strip()
        if cle and cle not in vues:
            vues.append(cle)
    return tuple(sorted(vues))


def _fichiers_egaux(epreuve, fichiers: Fichiers) -> bool:
    return (
        (epreuve.chemin_sujet_md or "") == fichiers.chemin_sujet_md
        and (epreuve.chemin_rapport_md or "") == fichiers.chemin_rapport_md
        and (epreuve.chemin_copie_md or "") == fichiers.chemin_copie_md
        and _liste_triee(epreuve.cles_copies) == fichiers.cles_copies
    )


def _garder_si_listee(actuel: str, brut: set[str]) -> str:
    """La clé exacte reste si l'objet est dans la liste brute. Sinon elle est vide."""
    valeur = (actuel or "").strip()
    if valeur and valeur in brut:
        return valeur
    return ""


def _markdown_annale(cles: list[CleHierarchique], role: str) -> str:
    """Le Markdown hiérarchique de ce rôle, s'il est vraiment listé. Jamais déduit d'un PDF."""
    candidats = [
        cle for cle in cles if cle.racine == "annales" and cle.nom == role and cle.ext in _EXT_MD
    ]
    candidats.sort(key=lambda cle: (0 if cle.ext == "md" else 1, cle.cle))
    return candidats[0].cle if candidats else ""


def _fichiers(epreuve, cles: list[CleHierarchique], brut: set[str]) -> Fichiers:
    sujet_conserve = _garder_si_listee(
        getattr(epreuve, "chemin_sujet_md", "") if epreuve is not None else "", brut
    )
    rapport_conserve = _garder_si_listee(
        getattr(epreuve, "chemin_rapport_md", "") if epreuve is not None else "", brut
    )
    copie_conservee = _garder_si_listee(
        getattr(epreuve, "chemin_copie_md", "") if epreuve is not None else "", brut
    )
    retenues: list[str] = []
    if epreuve is not None:
        for cle in _liste_triee(epreuve.cles_copies):
            if cle in brut:
                retenues.append(cle)
    for cle in sorted(item.cle for item in cles if item.racine == "copies"):
        if cle not in retenues:
            retenues.append(cle)
    return Fichiers(
        chemin_sujet_md=sujet_conserve or _markdown_annale(cles, "sujet"),
        chemin_rapport_md=rapport_conserve or _markdown_annale(cles, "rapport"),
        chemin_copie_md=copie_conservee,
        cles_copies=tuple(sorted(retenues)),
    )


def _peut_supprimer(epreuve) -> bool:
    """La fiche part seulement lorsqu'il ne reste aucun fichier.

    Une fiche qui a encore une URL de banque, une copie en base, « demo »
    dans son identité, ou dont le slug est celui d'une épreuve du registre
    (``catalog.fiches_registre``) n'est pas une fiche devenue vide : on la garde.
    Une fiche dont la filière et la matière sont encore les segments du chemin,
    et dont le slug est le leur, part aussi une fois sans fichier. Le concours
    peut déjà être le libellé. Une fiche au libellé affiché pour la filière
    et la matière reste.
    """
    if "demo" in (epreuve.slug or "").lower() or "demo" in (epreuve.concours or "").lower():
        return False
    # Fiche d'une épreuve du registre (`fiches_registre`) : elle existe sans objet R2,
    # ses URL viennent du registre. Testé avant `copies.exists()` : pas de requête
    # par fiche pour les milliers de fiches du registre.
    if epreuve.slug in slugs_registre():
        return False
    if (epreuve.sujet_url or "").strip() or (epreuve.rapport_url or "").strip():
        return False
    if epreuve.copies.exists():
        return False
    if cles_stockees(epreuve):
        return True
    if not (est_segment(epreuve.filiere) and est_segment(epreuve.matiere)):
        return False
    attendu = "_".join(
        (
            _slugify(epreuve.concours or ""),
            epreuve.filiere,
            epreuve.matiere,
            str(epreuve.annee),
        )
    )
    return epreuve.slug == attendu
