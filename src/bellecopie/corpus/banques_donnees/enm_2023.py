"""Annales ENM (professionnel et complémentaire), session 2023.

Lien seulement : le fichier reste sur www.enm.justice.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENM - concours professionnel / complementaire (magistrats)",
        "concours professionnel/complementaire",
        "Annales écrites",
        2023,
        "https://www.enm.justice.fr/api/getFile/sites/default/files/2024-02/"
        "Annales%20session%20CC2023.zip",
        lien_seulement=True,
    ),
]
