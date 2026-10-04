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


@dataclass(frozen=True)
class MiseAJour:
    pk: int
    slug: str
    fichiers: Fichiers


@dataclass(frozen=True)
class Suppression:
    pk: int
    slug: str


@dataclass(frozen=True)
class Plan:
    creations: tuple[Creation, ...] = ()
    mises_a_jour: tuple[MiseAJour, ...] = ()
    suppressions: tuple[Suppression, ...] = ()

    @property
    def a_un_diff(self) -> bool:
        return bool(self.creations or self.mises_a_jour or self.suppressions)


def lire_prefixe(client, bucket: str, prefixe: str) -> set[str]:
    """Toutes les clés du préfixe. Lève si l'appel échoue ou si la pagination est coupée.

    La pagination s'arrête seulement quand une page n'est pas tronquée. Une page
    tronquée sans jeton de suite, un jeton qui se répète, ou le plafond de pages,
    rendent la liste inutilisable : l'appelant ne doit rien écrire.
    """
    prefixe_s3 = prefixe if prefixe.endswith("/") else f"{prefixe}/"
    jeton = ""
    jetons_vus: set[str] = set()
    cles: set[str] = set()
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
            if cle:
                cles.add(cle)
        if not page.get("IsTruncated"):
            return cles
        suivant = page.get("NextContinuationToken") or ""
        if not suivant or suivant in jetons_vus:
            raise ListeInutilisable(f"{prefixe_s3} pagination coupée")
        jetons_vus.add(suivant)
        jeton = suivant
    raise ListeInutilisable(f"{prefixe_s3} pagination coupée")


def decouper(cle: str) -> CleHierarchique | None:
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


def preparer(annales: set[str], copies: set[str], epreuves) -> Plan:
    """Plan d'écritures. Lève ``ListeInutilisable`` sans produire de plan applicable."""
    garde_prefixes(annales, copies, epreuves)
    brut = set(annales) | set(copies)
    par_slug: dict[str, list[CleHierarchique]] = {}
    for cle in brut:
        parse = decouper(cle)
        if parse is None:
            continue
        par_slug.setdefault(parse.slug, []).append(parse)

    par_existant = {epreuve.slug: epreuve for epreuve in epreuves}
    creations: list[Creation] = []
    mises_a_jour: list[MiseAJour] = []
    suppressions: list[Suppression] = []

    for slug in sorted(par_slug):
        cles = par_slug[slug]
        epreuve = par_existant.get(slug)
        fichiers = _fichiers(epreuve, cles, brut)
        if epreuve is None:
            premiere = cles[0]
            creations.append(
                Creation(
                    concours=premiere.concours,
                    filiere=premiere.filiere,
                    matiere=premiere.matiere,
                    annee=premiere.annee,
                    slug=slug,
                    has_sujet=any(cle.racine == "annales" and cle.nom == "sujet" for cle in cles),
                    has_rapport=any(
                        cle.racine == "annales" and cle.nom == "rapport" for cle in cles
                    ),
                    fichiers=fichiers,
                )
            )
            continue
        # Des clés hiérarchiques existent encore : on ne supprime pas la fiche,
        # même si seul un PDF est listé (il ne remplit aucun chemin Markdown).
        if not _fichiers_egaux(epreuve, fichiers):
            mises_a_jour.append(MiseAJour(epreuve.pk, slug, fichiers))

    for slug in sorted(par_existant):
        if slug in par_slug:
            continue
        epreuve = par_existant[slug]
        fichiers = _fichiers(epreuve, [], brut)
        if fichiers.vide() and _peut_supprimer(epreuve):
            suppressions.append(Suppression(epreuve.pk, slug))
            continue
        if not _fichiers_egaux(epreuve, fichiers):
            mises_a_jour.append(MiseAJour(epreuve.pk, slug, fichiers))

    return Plan(tuple(creations), tuple(mises_a_jour), tuple(suppressions))


def decrire(plan: Plan) -> list[str]:
    """Lignes affichées par ``--dry-run`` et par le passage réel."""
    lignes: list[str] = []
    for creation in plan.creations:
        lignes.append(f"créer {creation.slug} {_resume(creation.fichiers)}")
    for maj in plan.mises_a_jour:
        lignes.append(f"mettre à jour {maj.slug} {_resume(maj.fichiers)}")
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
            chemin_sujet_md=creation.fichiers.chemin_sujet_md,
            chemin_rapport_md=creation.fichiers.chemin_rapport_md,
            chemin_copie_md=creation.fichiers.chemin_copie_md,
            cles_copies=list(creation.fichiers.cles_copies),
        )
    for maj in plan.mises_a_jour:
        epreuve = ExamContext.objects.get(pk=maj.pk)
        epreuve.chemin_sujet_md = maj.fichiers.chemin_sujet_md
        epreuve.chemin_rapport_md = maj.fichiers.chemin_rapport_md
        epreuve.chemin_copie_md = maj.fichiers.chemin_copie_md
        epreuve.cles_copies = list(maj.fichiers.cles_copies)
        epreuve.save(
            update_fields=[
                "chemin_sujet_md",
                "chemin_rapport_md",
                "chemin_copie_md",
                "cles_copies",
                "updated_at",
            ]
        )
    for suppression in plan.suppressions:
        ExamContext.objects.filter(pk=suppression.pk).delete()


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

    Une fiche qui a encore une URL de banque, une copie en base, ou « demo »
    dans son identité n'est pas une fiche devenue vide : on la garde.
    Une fiche dont l'identité est exactement les segments du chemin (posée
    par cette commande, souvent pour un PDF seul) part aussi, une fois sans
    fichier. Une fiche du manifeste, au libellé affiché, reste.
    """
    if "demo" in (epreuve.slug or "").lower() or "demo" in (epreuve.concours or "").lower():
        return False
    if (epreuve.sujet_url or "").strip() or (epreuve.rapport_url or "").strip():
        return False
    if epreuve.copies.exists():
        return False
    if cles_stockees(epreuve):
        return True
    attendu = "_".join((epreuve.concours, epreuve.filiere, epreuve.matiere, str(epreuve.annee)))
    return epreuve.slug == attendu
