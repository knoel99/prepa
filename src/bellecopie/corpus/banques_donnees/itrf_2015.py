"""Sujets ITRF vérifiés, session 2015.

Lien seulement : le fichier reste sur concours.univ-lyon1.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ITRF",
        "BAP D — Assistant ingénieur",
        "D3B42 — admissibilité — Assistant-e ingénieur-e en sciences de l’information géographique",
        2015,
        "https://concours.univ-lyon1.fr/medias/fichier/"
        "2015-asi-d3b42-ex-assistant-cartographe-ext-admissibilite-univ-paris1_16521888"
        "70737-pdf?ID_FICHE=407820",
        lien_seulement=True,
    ),
]
