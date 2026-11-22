"""Annales ENM (professionnel et complémentaire), session 2022.

Lien seulement : le fichier reste sur www.enm.justice.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENM - concours professionnel / complementaire (magistrats)",
        "concours professionnel/complementaire",
        "Annales écrites",
        2022,
        "https://www.enm.justice.fr/api/getFile/sites/default/files/2023-04/"
        "Annales_session_CC2022.zip",
        lien_seulement=True,
    ),
]
