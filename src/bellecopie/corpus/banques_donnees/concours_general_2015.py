"""Sujets et corrigés du concours général STI2D vérifiés, session 2015.

Lien seulement : le fichier reste sur sti.eduscol.education.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Concours général des lycées",
        "Terminale STI2D",
        "Corrigé — Ingénierie, innovation et développement durable (STI2D)",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/7249/7249-correction.docx",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Concours général des lycées",
        "Terminale STI2D",
        "Corrigé — Ingénierie, innovation et développement durable (STI2D) — 2",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/7249/7249-dr3-corrige.docx",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Concours général des lycées",
        "Terminale STI2D",
        "Ingénierie, innovation et développement durable (STI2D)",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/7249/7249-concours-general-sti2d-2015.pdf",
        lien_seulement=True,
    ),
]
