"""Sources HTML officielles explicitement déclarées, pour la fabrique hors ligne.

Pas de conversion en PDF ni de réécriture : le texte est une extraction déterministe
des pages d'annales auditées du Réseau ScPo. Une autre structure exige un nouvel audit.
Le HTML brut et sa provenance restent locaux ; le site renvoie vers la banque.
"""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

EXTRACTEUR = "reseau-scpo-questions-contemporaines-v1"
_BLOCS = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6"}
_PAGES_AUDITEES = {"/concours-commun-2024-les-sujets", "/annales-2025", "/annales-2026"}


class _ContenuScpo(HTMLParser):
    """Texte du seul div.content ; les limites de blocs et les br sont conservés."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.profondeur = 0
        self.nombre = 0
        self.ignore = False
        self.fragments: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "div":
            if self.profondeur:
                self.profondeur += 1
            elif "content" in (dict(attrs).get("class") or "").split():
                self.profondeur = 1
                self.nombre += 1
        if not self.profondeur:
            return
        if tag in {"script", "style"}:
            self.ignore = True
        if tag in _BLOCS or tag in {"br", "hr"}:
            self.fragments.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if not self.profondeur:
            return
        if tag in {"script", "style"}:
            self.ignore = False
        if tag in _BLOCS:
            self.fragments.append("\n")
        if tag == "div":
            self.profondeur -= 1

    def handle_data(self, data: str) -> None:
        if self.profondeur and not self.ignore:
            self.fragments.append(data)


def extraire_questions_contemporaines(html: bytes, url: str) -> str:
    """Section QC, horaire et consignes compris ; échoue si les repères ont changé.

    Seuls les espaces HTML et les entités sont normalisés. Aucun libellé de sujet
    n'est stocké dans le code ni reconstitué par un modèle.
    """
    adresse = urlsplit(url)
    if (
        adresse.scheme != "https"
        or adresse.netloc not in {"reseau-scpo.fr", "www.reseau-scpo.fr"}
        or adresse.path not in _PAGES_AUDITEES
        or adresse.query
        or adresse.fragment
    ):
        raise ValueError(f"source HTML sans extracteur audité : {url}")
    parseur = _ContenuScpo()
    parseur.feed(html.decode("utf-8"))
    parseur.close()
    if parseur.nombre != 1 or parseur.profondeur:
        raise ValueError("source ScPo : div.content unique et fermé attendu")
    lignes = [
        re.sub(r"\s+", " ", ligne).strip()
        for ligne in "".join(parseur.fragments).splitlines()
        if ligne.strip()
    ]
    debuts = [
        i
        for i, ligne in enumerate(lignes)
        if re.match(r"^(?:[–-]\s*)?[ÉE]preuve de Questions contemporaines\s*\(", ligne)
    ]
    fins = [
        i
        for i, ligne in enumerate(lignes)
        if re.match(r"^[ÉE]preuves d[’']Histoire et de Langues vivantes\b", ligne)
    ]
    if len(debuts) != 1 or len(fins) != 1 or fins[0] <= debuts[0]:
        raise ValueError("source ScPo : limites de l'épreuve QC introuvables ou ambiguës")
    section = lignes[debuts[0] : fins[0]]
    sujets = [re.match(r"^Sujet\s+(\d+)\s*:\s*\S", ligne) for ligne in section]
    numeros = [int(m.group(1)) for m in sujets if m]
    if numeros != [1, 2] or section.count("OU") != 1:
        raise ValueError("source ScPo : deux sujets numérotés 1 et 2 séparés par OU attendus")
    separateur = section.index("OU")
    positions = [i for i, m in enumerate(sujets) if m]
    if not positions[0] < separateur < positions[1]:
        raise ValueError("source ScPo : ordre des deux sujets et du choix OU invalide")
    return "\n".join(section) + "\n"


def chemins_source_html(texte: Path) -> tuple[Path, Path]:
    """HTML original et reçu de provenance associés à sujet.txt."""
    return texte.with_suffix(".html"), texte.with_suffix(".provenance.json")


def source_html_presente(texte: Path) -> bool:
    """L'artefact texte n'est complet qu'avec son original et son reçu."""
    return all(p.is_file() for p in (texte, *chemins_source_html(texte)))


def enregistrer_source_html(
    html: bytes, url: str, destination: Path, *, date_collecte: datetime | None = None
) -> None:
    """Valide puis archive la source, le texte fidèle et leurs empreintes SHA-256."""
    if destination.suffix != ".txt":
        raise ValueError("une source HTML s'extrait vers .txt, jamais vers .pdf")
    texte = extraire_questions_contemporaines(html, url).encode("utf-8")
    date = date_collecte or datetime.now(timezone.utc)
    if date.tzinfo is None:
        raise ValueError("la date de collecte doit porter un fuseau horaire")
    original, recu = chemins_source_html(destination)
    provenance = {
        "format_source": "html",
        "format_texte": "text/plain; charset=utf-8",
        "url": url,
        "date_collecte_utc": date.astimezone(timezone.utc).isoformat(),
        "extracteur": EXTRACTEUR,
        "fichier_html": original.name,
        "fichier_texte": destination.name,
        "sha256_html": hashlib.sha256(html).hexdigest(),
        "sha256_texte": hashlib.sha256(texte).hexdigest(),
        "normalisation": (
            "Entités HTML décodées, espaces normalisés, limites de blocs et br conservés."
        ),
    }
    destination.parent.mkdir(parents=True, exist_ok=True)
    original.write_bytes(html)
    recu.write_text(json.dumps(provenance, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    destination.write_bytes(texte)
