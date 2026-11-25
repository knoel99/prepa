"""Figures des corrigés publiés (docs/CORRIGES.md, section « Figures »).

Contrat des fichiers, côté production :

- SVG autonome ``data/generated/corriges/figures/<slug>/<nom>.svg`` (``<nom>`` en
  kebab-case ASCII). Les sources du dessin (``figures/<slug>/src/``) ne partent pas.
- Dans le Markdown, une figure est un paragraphe seul :
  ``![Figure N — légende](figures/<slug>/<nom>.svg)``, chemin relatif à ``corriges/``.

Côté plateforme :

- clé R2 ``corriges/<slug>/figures/<nom>.svg`` ;
- URL publique **même origine** ``/figures/corriges/<slug>/<nom>.svg`` (route Next qui
  relaie vers ``/api/catalog/figures/corriges/<slug>/<nom>.svg``).

``<slug>`` est le slug **source** du corrigé (celui de sa méta, éventuellement
composite comme ``centrale-supelec_mp-mpi_maths-1_2026``). L'URL ne dépend donc pas
de la fiche qui affiche le corrigé : la même ligne réécrite peut être rattachée à
chaque fiche par filière sans être retouchée.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass

# Slug canonique (bellecopie.corpus.index.slug) : minuscules ASCII, chiffres, `_ - .`
# entre deux caractères alphanumériques. Les tirets peuvent se suivre (« physique-b---chimie »,
# issu de « Physique B - Chimie ») ; jamais `..`, `__` ni séparateur en tête/fin.
MOTIF_SLUG = r"[a-z0-9]+(?:(?:[._]|-+)[a-z0-9]+)*"
# Nom de figure : kebab-case ASCII (`q12-circuit-rlc`).
MOTIF_NOM = r"[a-z0-9]+(?:-[a-z0-9]+)*"

SLUG_MAX = 160  # Longueur du champ ExamContext.slug et des identifiants du lecteur.
NOM_MAX = 80

_SLUG = re.compile(rf"{MOTIF_SLUG}\Z")
_NOM = re.compile(rf"{MOTIF_NOM}\Z")

PREFIXE_URL = "/figures/corriges"

# `![alt](cible)` ou `![alt](cible "titre")`. L'alt ne contient pas de `]` non échappé.
_IMAGE = re.compile(
    r"!\[(?P<alt>(?:\\.|[^\]\\])*)\]\((?P<cible>[^)\s]+)(?P<titre>\s+\"[^\"]*\")?\)"
)


def slug_valide(slug: str) -> bool:
    return isinstance(slug, str) and len(slug) <= SLUG_MAX and _SLUG.fullmatch(slug) is not None


def nom_valide(nom: str) -> bool:
    return isinstance(nom, str) and len(nom) <= NOM_MAX and _NOM.fullmatch(nom) is not None


def cle_figure(slug: str, nom: str) -> str:
    """Clé R2 d'une figure. Lève ``ValueError`` si le slug ou le nom sont invalides."""
    if not slug_valide(slug) or not nom_valide(nom):
        raise ValueError(f"figure invalide : {slug!r} / {nom!r}")
    return f"corriges/{slug}/figures/{nom}.svg"


def url_figure(slug: str, nom: str) -> str:
    """URL publique (même origine) d'une figure."""
    if not slug_valide(slug) or not nom_valide(nom):
        raise ValueError(f"figure invalide : {slug!r} / {nom!r}")
    return f"{PREFIXE_URL}/{slug}/{nom}.svg"


@dataclass(frozen=True)
class Reecriture:
    contenu: str
    figures: tuple[str, ...]  # noms réécrits ou déjà publics, dans l'ordre du texte
    refusees: tuple[str, ...]  # cibles d'image hors contrat, laissées telles quelles


def reecrire_figures(
    contenu: str,
    slug_source: str,
    *,
    avertir: Callable[[str], None] | None = None,
) -> Reecriture:
    """Remplace ``](figures/<slug_source>/<nom>.svg)`` par l'URL publique.

    - Idempotente : une cible déjà publique pour ce slug est laissée telle quelle.
    - Toute autre image (autre slug, chemin absolu, ``data:``, autre extension, URL
      externe…) est laissée telle quelle et signalée via ``avertir`` : le front ne la
      chargera pas (ou en 404) et ``scripts/verifier_corriges.py`` la refuse en amont.
    - Pure : n'ouvre aucun fichier, ne vérifie pas l'existence du SVG.
    """
    if not slug_valide(slug_source):
        raise ValueError(f"slug source invalide : {slug_source!r}")
    relatif = re.compile(rf"figures/{re.escape(slug_source)}/(?P<nom>{MOTIF_NOM})\.svg\Z")
    public = re.compile(
        rf"{re.escape(PREFIXE_URL)}/{re.escape(slug_source)}/(?P<nom>{MOTIF_NOM})\.svg\Z"
    )
    figures: list[str] = []
    refusees: list[str] = []

    def remplacer(m: re.Match[str]) -> str:
        cible = m.group("cible")
        trouve = relatif.fullmatch(cible) or public.fullmatch(cible)
        if trouve is None or not nom_valide(trouve.group("nom")):
            refusees.append(cible)
            if avertir is not None:
                avertir(f"image hors contrat laissée telle quelle : {cible}")
            return m.group(0)
        nom = trouve.group("nom")
        figures.append(nom)
        return f"![{m.group('alt')}]({url_figure(slug_source, nom)}{m.group('titre') or ''})"

    nouveau = _IMAGE.sub(remplacer, contenu)
    return Reecriture(nouveau, tuple(figures), tuple(refusees))


def figures_meta(meta: dict) -> list[dict]:
    """Liste ``figures`` de la méta, filtrée aux entrées bien formées."""
    brut = meta.get("figures") if isinstance(meta, dict) else None
    if not isinstance(brut, list):
        return []
    sortie = []
    for entree in brut:
        if not isinstance(entree, dict):
            continue
        fichier = entree.get("fichier")
        if not isinstance(fichier, str) or not fichier:
            continue
        sortie.append(
            {
                "fichier": fichier,
                "question": str(entree.get("question") or ""),
                "legende": str(entree.get("legende") or ""),
            }
        )
    return sortie


def slug_source(meta: dict, slug_recalcule: str) -> str:
    """Slug des figures d'un corrigé : le champ ``slug`` de la méta (contrat), sinon le
    slug recalculé depuis ``epreuve``. C'est lui qui nomme ``figures/<slug>/``."""
    brut = meta.get("slug") if isinstance(meta, dict) else None
    return brut if isinstance(brut, str) and slug_valide(brut) else slug_recalcule
