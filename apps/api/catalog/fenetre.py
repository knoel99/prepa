from __future__ import annotations

import re
from dataclasses import dataclass

from django.db import connection
from django.db.models import Count, Exists, OuterRef, Q
from django.db.models.functions import Lower
from django.http import Http404

from .fiches import document_disponible
from .filieres import retient_filiere
from .models import NATURES_CORRIGE, ExamContext, GeneratedCopy, NatureCopie
from .presence import cles_publiees, presence_de

SUBSTITUTIONS: tuple[tuple[str, str], ...] = (
    ("à", "a"),
    ("á", "a"),
    ("â", "a"),
    ("ä", "a"),
    ("ã", "a"),
    ("å", "a"),
    ("À", "a"),
    ("Á", "a"),
    ("Â", "a"),
    ("Ä", "a"),
    ("Ã", "a"),
    ("Å", "a"),
    ("é", "e"),
    ("è", "e"),
    ("ê", "e"),
    ("ë", "e"),
    ("É", "e"),
    ("È", "e"),
    ("Ê", "e"),
    ("Ë", "e"),
    ("ï", "i"),
    ("î", "i"),
    ("ì", "i"),
    ("í", "i"),
    ("Ï", "i"),
    ("Î", "i"),
    ("Ì", "i"),
    ("Í", "i"),
    ("ô", "o"),
    ("ö", "o"),
    ("ó", "o"),
    ("ò", "o"),
    ("õ", "o"),
    ("Ô", "o"),
    ("Ö", "o"),
    ("Ó", "o"),
    ("Ò", "o"),
    ("Õ", "o"),
    ("ù", "u"),
    ("û", "u"),
    ("ü", "u"),
    ("ú", "u"),
    ("Ù", "u"),
    ("Û", "u"),
    ("Ü", "u"),
    ("Ú", "u"),
    ("ç", "c"),
    ("Ç", "c"),
    ("ñ", "n"),
    ("Ñ", "n"),
    ("œ", "oe"),
    ("Œ", "oe"),
    ("æ", "ae"),
    ("Æ", "ae"),
    ("ÿ", "y"),
    ("Ÿ", "y"),
    ("-", " "),
    ("–", " "),
    ("—", " "),
)


def _tirets_vers_espace() -> frozenset[str]:
    return frozenset(source for source, destination in SUBSTITUTIONS if destination == " ")


def plus_long_tiret(valeur: str) -> int:
    tirets = _tirets_vers_espace()
    meilleur = 0
    courant = 0
    for car in valeur:
        if car in tirets:
            courant += 1
            meilleur = max(meilleur, courant)
        else:
            courant = 0
    return meilleur


def passes_espaces(longueur: int) -> int:
    restant = longueur
    n = 0
    while restant > 1:
        restant -= restant // 2
        n += 1
    return n


_PLUS_LONG_TIRET_LIBELLE = 3
PASSES_ESPACES = passes_espaces(_PLUS_LONG_TIRET_LIBELLE)

_ANNEE = re.compile(r"\A\d{4}\Z")


@dataclass(frozen=True)
class Selection:
    concours: tuple[str, ...]
    filieres: tuple[str, ...]
    matieres: tuple[str, ...]
    # None : le paramètre est absent, toutes les années. () : aucune année lisible.
    annees: tuple[int, ...] | None
    q: str
    corrige: bool
    sujet: bool = False
    rapport: bool = False
    formats_corrige: tuple[str, ...] = ()


@dataclass(frozen=True)
class Facettes:
    concours: tuple[str, ...]
    filieres: tuple[str, ...]
    matieres: tuple[str, ...]
    annees: tuple[int, ...]
    avec_corrige: bool


@dataclass(frozen=True)
class Voisine:
    slug: str
    matiere: str
    annee: int


def annoter(qs):
    publiees = Q(copies__published=True, copies__nature=NatureCopie.COPIE)

    def _existe(**filtre):
        return Exists(
            GeneratedCopy.objects.filter(epreuve=OuterRef("pk"), published=True, **filtre)
        )

    return qs.annotate(
        nb_copies_annote=Count("copies", filter=publiees),
        has_corrige_brut_annote=_existe(nature=NatureCopie.CORRIGE_BRUT),
        has_corrige_guide_annote=_existe(nature=NatureCopie.CORRIGE_GUIDE),
        has_corrige_annote=_existe(nature__in=NATURES_CORRIGE)
        | _existe(nature=NatureCopie.COPIE, avec_rapport_jury=True),
    )


def normaliser_comparaison(valeur: str) -> str:
    """Même forme que la chaîne SQL : substitutions, casse, espaces."""
    texte = valeur or ""
    for source, destination in SUBSTITUTIONS:
        texte = texte.replace(source, destination)
    texte = texte.casefold()
    for _ in range(PASSES_ESPACES):
        texte = texte.replace("  ", " ")
    return texte.strip()


def cle_banque(valeur: str) -> str:
    """Forme comparable d'un concours. Un ``x`` nu vaut ``x ens``."""
    norme = normaliser_comparaison(valeur)
    if norme == "x":
        return "x ens"
    return norme


# Un seul Replace imbriqué dépasse la pile du parseur SQLite. Chaque palier
# reste une chaîne Replace, dans un CTE séparé : les deux moteurs voient le même SQL.
_PALIER = 20


def _remplacer(expr: str, couples: tuple[tuple[str, str], ...], params: list) -> str:
    sql = expr
    for source, destination in couples:
        sql = f"replace({sql}, %s, %s)"
        params.extend((source, destination))
    return sql


def _paliers() -> tuple[tuple[tuple[str, str], ...], ...]:
    return tuple(
        SUBSTITUTIONS[indice : indice + _PALIER] for indice in range(0, len(SUBSTITUTIONS), _PALIER)
    )


def _chaine(
    champs: tuple[str, ...],
    bruts: tuple[str, ...],
    where: str,
    where_params: list,
) -> tuple[str, str, list]:
    params: list = []
    table = ExamContext._meta.db_table
    paliers = _paliers()
    ctes: list[str] = []
    for index, palier in enumerate(paliers):
        nom = f"n{index}"
        colonnes = ["id", *bruts]
        if index == 0:
            for champ in champs:
                colonnes.append(f"{_remplacer(champ, palier, params)} AS {champ}_norm")
            if where:
                source = f"{table} WHERE {where}"
                params.extend(where_params)
            else:
                source = table
        else:
            for champ in champs:
                colonnes.append(f"{_remplacer(f'{champ}_norm', palier, params)} AS {champ}_norm")
            source = f"n{index - 1}"
        ctes.append(f"{nom} AS (SELECT {', '.join(colonnes)} FROM {source})")
    colonnes = ["id", *bruts]
    for champ in champs:
        expr = f"lower({champ}_norm)"
        for _ in range(PASSES_ESPACES):
            expr = f"replace({expr}, %s, %s)"
            params.extend(("  ", " "))
        colonnes.append(f"trim({expr}) AS {champ}_norm")
    ctes.append(f"nfin AS (SELECT {', '.join(colonnes)} FROM n{len(paliers) - 1})")
    return "WITH " + ", ".join(ctes), "nfin", params


def lire_normes() -> list[tuple[str, str, str, str]]:
    with_sql, fin, params = _chaine(("matiere", "concours"), ("matiere", "concours"), "", [])
    sql = f"{with_sql} SELECT concours, matiere, concours_norm, matiere_norm FROM {fin}"
    with connection.cursor() as curseur:
        curseur.execute(sql, params)
        return list(curseur.fetchall())


def _valeurs(params, cle: str) -> tuple[str, ...]:
    vues: list[str] = []
    deja: set[str] = set()
    for brut in params.getlist(cle):
        valeur = (brut or "").strip()
        if not valeur or valeur in deja:
            continue
        deja.add(valeur)
        vues.append(valeur)
    return tuple(vues)


def lire_selection(params) -> Selection:
    brutes = params.getlist("annee")
    if not brutes:
        annees: tuple[int, ...] | None = None
    else:
        annees = tuple(int(valeur.strip()) for valeur in brutes if _ANNEE.fullmatch(valeur.strip()))
    return Selection(
        concours=_valeurs(params, "concours"),
        filieres=_valeurs(params, "filiere"),
        matieres=_valeurs(params, "matiere"),
        annees=annees,
        q=(_valeurs(params, "q") or ("",))[0],
        corrige=(params.get("corrige") or "") == "1",
        sujet=params.get("sujet") == "1",
        rapport=params.get("rapport") == "1",
        formats_corrige=tuple(
            valeur for valeur in _valeurs(params, "format_corrige") if valeur in {"brut", "guide"}
        ),
    )


def _motif(aiguille: str) -> str:
    echappe = aiguille.replace("!", "!!").replace("%", "!%").replace("_", "!_")
    return f"%{echappe}%"


def _ids_normes(selection: Selection) -> list[int] | None:
    """Clés primaires retenues par concours, matière ou q. None si ces filtres sont absents."""
    if not (selection.concours or selection.matieres or selection.q):
        return None
    cles = tuple(
        dict.fromkeys(cle for cle in (cle_banque(valeur) for valeur in selection.concours) if cle)
    )
    normes = tuple(
        dict.fromkeys(
            norme
            for norme in (normaliser_comparaison(valeur) for valeur in selection.matieres)
            if norme
        )
    )
    if selection.concours and not cles:
        return []
    if selection.matieres and not normes:
        return []
    aiguille = normaliser_comparaison(selection.q) if selection.q else ""
    annee_q = int(selection.q) if selection.q.isdigit() else None
    if selection.q and not aiguille and annee_q is None:
        return []
    clauses: list[str] = []
    finaux: list = []
    if cles:
        clauses.append(f"cle_banque IN ({', '.join('%s' for _ in cles)})")
        finaux.extend(cles)
    if normes:
        clauses.append(f"matiere_norm IN ({', '.join('%s' for _ in normes)})")
        finaux.extend(normes)
    if selection.q:
        morceaux: list[str] = []
        if aiguille:
            motif = _motif(aiguille)
            morceaux.append("matiere_norm LIKE %s ESCAPE '!'")
            morceaux.append("cle_banque LIKE %s ESCAPE '!'")
            finaux.extend((motif, motif))
        if annee_q is not None:
            morceaux.append("annee = %s")
            finaux.append(annee_q)
        clauses.append("(" + " OR ".join(morceaux) + ")")
    with_sql, fin, params = _chaine(("matiere", "concours"), ("annee",), "", [])
    sql = (
        f"{with_sql}, ncle AS ("
        f"SELECT id, annee, matiere_norm, "
        f"CASE WHEN concours_norm = %s THEN %s ELSE concours_norm END AS cle_banque "
        f"FROM {fin}) "
        f"SELECT id FROM ncle WHERE {' AND '.join(clauses)}"
    )
    params.extend(("x", "x ens"))
    params.extend(finaux)
    with connection.cursor() as curseur:
        curseur.execute(sql, params)
        return [ligne[0] for ligne in curseur.fetchall()]


def _filieres_retenues(demandees: tuple[str, ...]) -> tuple[str, ...]:
    stockees = ExamContext.objects.all().values_list("filiere", flat=True).distinct()
    return tuple(valeur for valeur in stockees if retient_filiere(valeur, demandees))


def _filtre_concours(qs, concours: tuple[str, ...]):
    if not concours:
        return qs
    ids = _ids_normes(Selection(concours, (), (), None, "", False))
    if not ids:
        return qs.none()
    return qs.filter(pk__in=ids)


def queryset_catalogue(selection: Selection):
    """Queryset paginable. Dans une clé, l'union. D'une clé à l'autre, l'intersection."""
    qs = annoter(ExamContext.objects.all())
    if selection.corrige:
        qs = qs.filter(has_corrige_annote=True)
    if selection.formats_corrige:
        formats = Q()
        for format_corrige in selection.formats_corrige:
            formats |= Q(**{f"has_corrige_{format_corrige}_annote": True})
        qs = qs.filter(formats)
    if selection.annees is not None:
        if not selection.annees:
            return qs.none()
        qs = qs.filter(annee__in=selection.annees)
    if selection.filieres:
        retenues = _filieres_retenues(selection.filieres)
        if not retenues:
            return qs.none()
        qs = qs.filter(filiere__in=retenues)
    ids = _ids_normes(selection)
    if ids is not None:
        if not ids:
            return qs.none()
        qs = qs.filter(pk__in=ids)
    if selection.sujet or selection.rapport:
        candidats = qs.order_by().only(
            "slug",
            "concours",
            "filiere",
            "matiere",
            "annee",
            "presence",
            "has_sujet",
            "sujet_url",
            "has_rapport",
            "rapport_url",
            "cles_copies",
            "cles_annales",
        )
        ids_documents = []
        cles: frozenset[str] | None = None
        for epreuve in candidats.iterator():
            if epreuve.presence is None and cles is None:
                cles = cles_publiees()
            presence = presence_de(epreuve, cles or frozenset())
            if (not selection.sujet or document_disponible(epreuve, presence, "sujet")) and (
                not selection.rapport or document_disponible(epreuve, presence, "rapport")
            ):
                ids_documents.append(epreuve.pk)
        qs = qs.filter(pk__in=ids_documents)
    return qs.order_by("-annee", "concours", Lower("filiere"), Lower("matiere"), "slug")


def facettes_catalogue(concours: tuple[str, ...], filieres: tuple[str, ...]) -> Facettes:
    """Menus. L'année, la matière et le corrigé ne réduisent pas ces listes.

    Le concours se réduit aux filières demandées. La filière, aux concours demandés.
    """
    base = ExamContext.objects.all()
    annees = tuple(base.order_by("-annee").values_list("annee", flat=True).distinct())
    source_matieres = _filtre_concours(base, concours)
    if filieres:
        source_matieres = source_matieres.filter(filiere__in=_filieres_retenues(filieres))
    matieres = tuple(
        source_matieres.order_by("matiere").values_list("matiere", flat=True).distinct()
    )
    avec_corrige = annoter(base).filter(has_corrige_annote=True).exists()
    source_concours = base
    if filieres:
        retenues = _filieres_retenues(filieres)
        source_concours = base.filter(filiere__in=retenues) if retenues else base.none()
    concours_vus = tuple(
        source_concours.order_by("concours").values_list("concours", flat=True).distinct()
    )
    filieres_vues = tuple(
        _filtre_concours(base, concours)
        .order_by("filiere")
        .values_list("filiere", flat=True)
        .distinct()
    )
    return Facettes(concours_vus, filieres_vues, matieres, annees, avec_corrige)


def voisines_epreuve(slug: str) -> tuple[Voisine | None, Voisine | None]:
    """Précédente et suivante dans le concours stocké, comparaison exacte hors casse.

    X et X-ENS restent deux familles. L'ordre est l'année décroissante, puis la
    matière, puis la filière, sur la forme normalisée. Au plus deux lignes sortent.
    """
    from .views import epreuve_par_slug

    epreuve = epreuve_par_slug(ExamContext.objects.all(), slug)
    if epreuve is None:
        raise Http404
    with_sql, fin, params = _chaine(
        ("matiere", "filiere"),
        ("slug", "matiere", "annee", "filiere"),
        "lower(concours) = lower(%s)",
        [epreuve.concours],
    )
    sql = (
        f"{with_sql}, ranges AS ("
        f"SELECT slug, matiere, annee, "
        f"row_number() OVER (ORDER BY annee DESC, matiere_norm, filiere_norm, slug) AS rang "
        f"FROM {fin}), "
        f"courant AS (SELECT rang FROM ranges WHERE slug = %s) "
        f"SELECT ranges.slug, ranges.matiere, ranges.annee, ranges.rang, courant.rang "
        f"FROM ranges CROSS JOIN courant "
        f"WHERE ranges.rang BETWEEN courant.rang - 1 AND courant.rang + 1 "
        f"AND ranges.slug <> %s"
    )
    params.extend((epreuve.slug, epreuve.slug))
    with connection.cursor() as curseur:
        curseur.execute(sql, params)
        lignes = curseur.fetchall()
    precedente = suivante = None
    for slug_voisin, matiere, annee, rang, rang_courant in lignes:
        voisine = Voisine(slug=slug_voisin, matiere=matiere, annee=annee)
        if rang < rang_courant:
            precedente = voisine
        elif rang > rang_courant:
            suivante = voisine
    return precedente, suivante
