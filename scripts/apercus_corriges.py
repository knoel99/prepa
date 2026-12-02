"""Sélectionne les schémas des corrigés et transforme les extraits retenus en WebP."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from base64 import b64decode
from collections import defaultdict
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unicodedata import normalize

from publier_sujets import MOTIF_SLUG, empreinte, vignette

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apps/api"))

from catalog.filieres import slugs_par_filiere  # noqa: E402

ATTRIBUTION = "Corrigés de concours, sujet-corriges.ai"
LICENCE = "https://creativecommons.org/licenses/by/4.0/"
DEPOT = "https://github.com/knoel99/corriges-concours"
FICHIER = re.compile(r"figures/[a-z0-9]+(?:-[a-z0-9]+)*\.svg")
IMAGE_MD = re.compile(r"!\[[^\]]*\]\((figures/[^\s)]+\.svg)")
DTD_MATPLOTLIB = re.compile(
    rb'<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1\.1//EN"\s+'
    rb'"http://www\.w3\.org/Graphics/SVG/1\.1/DTD/svg11\.dtd">'
)
SVG_INTERDIT = re.compile(
    rb"<\s*(?:!DOCTYPE|(?:[\w-]+:)?(?:script|foreignObject|image))\b"
    rb"|@import\b"
    rb"|(?:href|src)\s*=\s*['\"]\s*(?!#)"
    rb"|url\(\s*['\"]?\s*(?![#'\"])",
    re.IGNORECASE,
)
PNG_INTERNE = re.compile(
    rb"""(<image\b[^>]*?\bhref\s*=\s*['"])data:image/png;base64,([A-Za-z0-9+/=\s]+)(?=['"])"""
)
STATUTS_SUJET_PRIORITAIRES = {"deja_publiee", "a_generer", "generee"}
MOTIF_VUE_ENSEMBLE = re.compile(
    r"\b(?:bilan|schema|synthese|principe|mecanisme|architecture|strategie|modelisation)\b"
)


def dossiers_corriges(racine: Path) -> dict[str, Path]:
    if not racine.is_dir():
        raise ValueError("répertoire des corrigés introuvable")
    dossiers = {}
    communs = defaultdict(list)
    for chemin in sorted(racine.glob("[0-9][0-9][0-9][0-9]/*/*/meta.json")):
        slug = chemin.parent.name
        if not MOTIF_SLUG.fullmatch(slug) or ".." in slug or slug in dossiers:
            raise ValueError(f"slug de corrigé invalide ou en double : {slug}")
        dossiers[slug] = chemin.parent
        meta = json.loads(chemin.read_text(encoding="utf-8"))
        for fiche in slugs_par_filiere(meta["epreuve"]):
            communs[fiche].append(chemin.parent)
    for fiche, candidats in communs.items():
        if len(candidats) == 1:
            dossiers.setdefault(fiche, candidats[0])
    return dossiers


def figures_citees(dossier: Path) -> list[dict]:
    meta = json.loads((dossier / "meta.json").read_text(encoding="utf-8"))
    if meta.get("slug") != dossier.name:
        raise ValueError("le slug du corrigé ne correspond pas à son dossier")
    cites = defaultdict(set)
    for nom in ("guide.md", "brut.md"):
        chemin = dossier / nom
        if chemin.is_file():
            texte = re.sub(r"```.*?```", "", chemin.read_text(encoding="utf-8"), flags=re.S)
            for fichier in IMAGE_MD.findall(texte):
                cites[fichier].add(nom)
    return [
        {**figure, "corriges": cites[figure["fichier"]]}
        for figure in meta.get("figures", [])
        if FICHIER.fullmatch(figure["fichier"])
        and figure["fichier"] in cites
        and (dossier / figure["fichier"]).is_file()
    ]


def classer_figures(figures: list[dict]) -> list[dict]:
    """Privilégie une vue d'ensemble, puis une figure utilisée dans les deux corrigés."""

    def priorite(figure: dict) -> tuple:
        mots = f"{Path(figure['fichier']).stem} {figure.get('legende', '')}"
        mots = normalize("NFKD", mots.lower()).encode("ascii", "ignore").decode()
        corriges = figure["corriges"]
        return (
            bool(MOTIF_VUE_ENSEMBLE.search(mots)),
            len(corriges),
            "guide.md" in corriges,
        )

    return sorted(figures, key=priorite, reverse=True)


def rendre_premiere_figure(dossier: Path, candidats: list[dict]):
    noms = {figure["fichier"] for figure in candidats}
    rejets = []
    for choix in candidats:
        try:
            return preparer_image(dossier, choix, noms)
        except (OSError, ValueError, RuntimeError) as erreur:
            rejets.append(f"{choix['fichier']} : {erreur}")
    raise ValueError(" | ".join(rejets))


def du_bloc_au_png(contenu: bytes, repere: str) -> bytes:
    """Conserve la disposition d'un tableau ou diagramme monospace du corrigé."""
    from PIL import Image, ImageDraw, ImageFont

    blocs = re.findall(r"^```(?:text)?\s*\n(.*?)^```\s*$", contenu.decode(), re.M | re.S)
    trouves = [bloc for bloc in blocs if repere in bloc]
    if len(trouves) != 1:
        raise ValueError("le repère doit désigner un seul bloc de texte")
    lignes = trouves[0].strip("\n").expandtabs(4).splitlines()
    colonnes = max(map(len, lignes), default=0)
    if not lignes or len(lignes) > 14 or not 1 <= colonnes <= 72:
        raise ValueError("dimensions du bloc inadaptées à une vignette")
    police = ImageFont.truetype("DejaVuSansMono.ttf", 24)
    texte = "\n".join(lignes)
    gabarit = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    gauche, haut, droite, bas = gabarit.multiline_textbbox((0, 0), texte, font=police, spacing=3)
    image = Image.new("RGB", (droite - gauche + 24, bas - haut + 24), "white")
    ImageDraw.Draw(image).multiline_text(
        (12 - gauche, 12 - haut), texte, font=police, fill="#172531", spacing=3
    )
    sortie = BytesIO()
    image.save(sortie, "PNG")
    return sortie.getvalue()


def verifier_svg(contenu: bytes, *, png_interne: bool) -> bytes:
    """Accepte un PNG Matplotlib incorporé uniquement après choix manuel."""
    from PIL import Image

    def neutraliser(match: re.Match) -> bytes:
        png = b64decode(re.sub(rb"\s+", b"", match[2]), validate=True)
        with Image.open(BytesIO(png), formats=["PNG"]) as image:
            if image.width * image.height > 4_000_000:
                raise ValueError("PNG incorporé trop grand")
            image.verify()
        return match[1].replace(b"<image", b"<g", 1) + b"#"

    a_rendre = DTD_MATPLOTLIB.sub(b"", contenu)
    a_verifier = PNG_INTERNE.sub(neutraliser, a_rendre) if png_interne else a_rendre
    if b"\x00" in a_verifier or SVG_INTERDIT.search(a_verifier):
        raise ValueError("SVG avec élément actif, image intégrée ou lien externe")
    return a_rendre


def image_lisible(webp: bytes) -> bool:
    from PIL import Image, ImageChops

    with Image.open(BytesIO(webp)) as fichier:
        image = fichier.convert("RGB")
        cadre = ImageChops.difference(image, Image.new("RGB", image.size, "white")).getbbox()
    return bool(cadre and min(cadre[2] - cadre[0], cadre[3] - cadre[1]) >= 10)


def rendre_svg_inkscape(contenu: bytes, largeur: float, hauteur: float) -> bytes:
    with TemporaryDirectory() as temporaire:
        source = Path(temporaire) / "figure.svg"
        image = Path(temporaire) / "figure.png"
        source.write_bytes(contenu)
        taille = "--export-width=800" if largeur >= hauteur else "--export-height=800"
        try:
            subprocess.run(
                ["inkscape", str(source), taille, f"--export-filename={image}"],
                check=True,
                timeout=15,
                capture_output=True,
            )
        except (OSError, subprocess.SubprocessError) as erreur:
            raise ValueError("SVG vide après rendu et repli Inkscape indisponible") from erreur
        return image.read_bytes()


def preparer_image(dossier: Path, choix: dict, figures: set[str]) -> tuple[bytes, dict]:
    import pymupdf

    nom = choix["fichier"]
    page = choix.get("page", 1)
    cadre = choix.get("cadre")
    bloc = choix.get("bloc")
    if nom in figures:
        type_document, limite = "svg", 512 * 1024
    elif nom in {"brut.md", "guide.md"} and isinstance(bloc, str) and bloc.strip():
        type_document, limite = "texte", 512 * 1024
    elif nom in {"brut.pdf", "guide.pdf"} and cadre:
        type_document, limite = "pdf", 50 * 1024 * 1024
        if not (dossier / nom.replace(".pdf", ".md")).is_file():
            raise ValueError("le PDF doit correspondre à un corrigé du dépôt")
    else:
        raise ValueError("choisir un SVG cité, un bloc de texte ou une zone d’un PDF du corrigé")
    chemin = dossier / nom
    if not chemin.resolve().is_relative_to(dossier.resolve()):
        raise ValueError("la figure doit se trouver dans le dossier du corrigé")
    with chemin.open("rb") as flux:
        contenu = flux.read(limite + 1)
    if not contenu or len(contenu) > limite:
        raise ValueError("source vide ou trop lourde")
    a_rendre = contenu
    if type_document == "texte":
        a_rendre, type_document = du_bloc_au_png(contenu, bloc), "png"
    if type_document == "svg":
        a_rendre = verifier_svg(a_rendre, png_interne=choix.get("png_interne") is True)
    with pymupdf.open(stream=a_rendre, filetype=type_document) as document:
        if type(page) is not int or not 1 <= page <= len(document):
            raise ValueError("numéro de page hors du document")
        webp = vignette(document, page, cadre)
        largeur, hauteur = document[page - 1].rect.br
    if not image_lisible(webp) and type_document == "svg":
        png = rendre_svg_inkscape(a_rendre, largeur, hauteur)
        with pymupdf.open(stream=png, filetype="png") as document:
            webp = vignette(document, 1, cadre)
    if not image_lisible(webp):
        raise ValueError("vignette vide ou illisible")
    if len(webp) > 512 * 1024:
        raise ValueError("aperçu trop lourd pour le catalogue")
    return webp, {
        "fichier": nom,
        "page": page,
        "cadre": cadre,
        "bloc": bloc,
        "sha256_source": empreinte(contenu),
    }


def produire_corriges(
    fiches: dict[str, dict],
    racine: Path,
    choix_manuels: dict[str, dict],
    sortie: Path,
    *,
    generer: bool,
    reconstruire: bool,
    choix_automatique: bool = False,
) -> list[dict]:
    dossiers = dossiers_corriges(racine)
    sources = {chemin.name for chemin in dossiers.values()}
    inconnus = sorted(choix_manuels.keys() - ((fiches.keys() & dossiers.keys()) | sources))
    if inconnus:
        raise ValueError(f"choix manuel sans fiche ou corrigé : {', '.join(inconnus)}")
    dossier_webp = sortie / "apercus" / "corriges"
    if generer:
        dossier_webp.mkdir(parents=True, exist_ok=True)
    lot = []
    for slug, fiche in fiches.items():
        if fiche["statut"] in STATUTS_SUJET_PRIORITAIRES:
            continue
        if fiche.get("apercu_corrige") and not reconstruire:
            fiche["statut"] = "schema_corrige_deja_publie"
            continue
        dossier = dossiers.get(slug)
        if dossier is None:
            fiche["statut_corrige"] = "sans_corrige_dans_le_depot"
            continue
        try:
            figures = figures_citees(dossier)
            fiche["figures_corrige"] = " | ".join(
                f"{figure['fichier']} — {figure.get('legende', '')}" for figure in figures
            )
            choix = (
                choix_manuels.get(slug)
                or choix_manuels.get(dossier.name)
                or (figures[0] if len(figures) == 1 else None)
            )
            candidats = [choix] if choix is not None else []
            if not candidats and choix_automatique:
                candidats = classer_figures(figures)
            if not candidats:
                fiche["statut_corrige"] = "schema_a_choisir" if figures else "corrige_sans_schema"
                continue
            fiche["statut_corrige"] = "schema_a_generer"
            if not generer:
                continue
            if choix is not None:
                webp, notice = preparer_image(
                    dossier, choix, {figure["fichier"] for figure in figures}
                )
            else:
                webp, notice = rendre_premiere_figure(dossier, candidats)
            (dossier_webp / f"{slug}.webp").write_bytes(webp)
            fiche["statut_corrige"] = fiche["statut"] = "schema_corrige_genere"
            lot.append(
                {
                    "slug": slug,
                    "source": str(dossier.relative_to(racine) / notice["fichier"]),
                    "attribution": ATTRIBUTION,
                    "licence": LICENCE,
                    "depot": DEPOT,
                    "sha256": empreinte(webp),
                    "selection": "automatique" if choix is None else "explicite_ou_unique",
                    **notice,
                }
            )
        except (KeyError, OSError, ValueError, RuntimeError) as erreur:
            fiche["statut_corrige"] = "erreur"
            fiche["detail"] = " | ".join(filter(None, (fiche.get("detail"), str(erreur))))
    return lot
