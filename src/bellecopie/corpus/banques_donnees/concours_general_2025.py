"""Concours général des lycées, session 2025, terminale générale. **Lien seulement.**

Sujets et rapports de jury publiés par Eduscol (page de garde « SESSION 2025 » lue). Les pages
Eduscol répondent 403 aux clients automatisés : ces URL de PDF viennent d'une recherche web, au
contenu vérifié, et sont à reconfirmer sur la page « Sujets et rapports de jury du concours
général ». Sujets 2026 non relevés (même blocage).
"""

from ..banques import EpreuveExterne

_ED = "https://eduscol.education.gouv.fr/sites/default/files/document"

EPREUVES = [
    EpreuveExterne(
        "Concours général",
        "Lycée",
        matiere,
        2025,
        f"{_ED}/{sujet}.pdf",
        f"{_ED}/{rapport}.pdf",
        lien_seulement=True,
    )
    for matiere, sujet, rapport in (
        ("Maths", "2025cglmathpdf-111783", "rapport-de-jury-cgl-maths-2025pdf-116286"),
        (
            "Physique-chimie",
            "2025cglphchpdf-111792",
            "rapport-de-jury-cgl-physique-chimie-2025pdf-116289",
        ),
    )
]
