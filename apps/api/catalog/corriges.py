"""Figures des corrigés publiés (docs/CORRIGES.md, section « Figures »).

Contrat des fichiers, côté production :

- SVG autonome ``data/generated/corriges/figures/<slug>/<nom>.svg`` (``<nom>`` en
  kebab-case ASCII). Les sources du dessin (``figures/<slug>/src/``) ne partent pas.
- Dans le Markdown, l’image est un paragraphe seul ; un lien peut aussi ouvrir son original :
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
from typing import Literal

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

# Liens et images en ligne, avec libellé et titre conservés octet pour octet.
# Les exemples de Markdown (blocs, code en ligne, crochets échappés) sont littéraux.
_LIEN_OU_CODE = re.compile(
    r"^ {0,3}(?P<cloture>(?P<marque>[`~])(?P=marque){2,})[^\n]*\n"
    r"(?s:.*?)(?:^ {0,3}(?P=cloture)(?P=marque)*[ \t]*$|\Z)"
    r"|^(?: {4}|\t)[^\n]*"
    r"|(?<!`)(?P<ticks>`+)(?!`)(?s:.*?)(?<!`)(?P=ticks)(?!`)"
    r"|<!--(?s:.*?)(?:-->|\Z)"
    r"|\\[^\n]"
    # Les anciennes légendes scientifiques contiennent aussi des intervalles comme [0,1).
    r"|(?:(?P<image>!)\[(?:\\.|[^\]\\\n]|\](?!\())*"
    r"|\[(?:\\.|[^\[\]\\\n]|\[(?:\\.|[^\[\]\\\n])*\])*)\]\("
    r"""(?P<cible>[^)\s]+)(?:[ \t]+(?:"[^"]*"|'[^']*'))?\)""",
    re.MULTILINE,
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
    images_du_depot: Literal["relatives", "publiques"] | None = None,
) -> Reecriture:
    """Remplace ``](figures/<slug_source>/<nom>.svg)`` par l'URL publique.

    - Idempotente : une cible déjà publique pour ce slug est laissée telle quelle.
    - Toute autre image (autre slug, chemin absolu, ``data:``, autre extension, URL
      externe…) est laissée telle quelle et signalée via ``avertir`` : le front ne la
      chargera pas (ou en 404) et ``scripts/verifier_corriges.py`` la refuse en amont.
    - Un lien textuel vers le SVG source utilise aussi le proxy. Les autres liens
      restent intacts, sans avertissement.
    - Pour convertir le dépôt public, les chemins lus sont ``figures/<nom>.svg`` :
      ``images_du_depot`` précise si les images prennent une URL relative ou publique. Les liens
      textuels reçoivent directement leur URL publique, y compris sur les anciennes fiches
      dont la synchronisation est déclenchée par le changement de contenu sur R2.
    - Pure : n'ouvre aucun fichier, ne vérifie pas l'existence du SVG.
    """
    if not slug_valide(slug_source):
        raise ValueError(f"slug source invalide : {slug_source!r}")
    dossier = f"figures/{slug_source}/" if images_du_depot is None else "figures/"
    relatif = re.compile(rf"{re.escape(dossier)}(?P<nom>{MOTIF_NOM})\.svg\Z")
    public = re.compile(
        rf"{re.escape(PREFIXE_URL)}/{re.escape(slug_source)}/(?P<nom>{MOTIF_NOM})\.svg\Z"
    )
    figures: list[str] = []
    refusees: list[str] = []

    def remplacer(m: re.Match[str]) -> str:
        cible = m.group("cible")
        if cible is None:
            return m.group()
        trouve = relatif.fullmatch(cible) or public.fullmatch(cible)
        if trouve is None or not nom_valide(trouve.group("nom")):
            if m["image"]:
                refusees.append(cible)
                if avertir is not None:
                    avertir(f"image hors contrat laissée telle quelle : {cible}")
            return m.group(0)
        nom = trouve.group("nom")
        figures.append(nom)
        destination = url_figure(slug_source, nom)
        if images_du_depot == "relatives" and m["image"] and trouve.re is relatif:
            destination = f"figures/{slug_source}/{nom}.svg"
        return (
            contenu[m.start() : m.start("cible")] + destination + contenu[m.end("cible") : m.end()]
        )

    nouveau = _LIEN_OU_CODE.sub(remplacer, contenu)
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
