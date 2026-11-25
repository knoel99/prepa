"""Sujets de l'ENS de Lyon (lettres et sciences humaines) vérifiés, session 2019.

Lien seulement : le fichier reste sur www.ens-lyon.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Composition de philosophie (écrit)",
        2019,
        "https://www.ens-lyon.fr/sites/default/files/2019-10/"
        "2019%20composition%20de%20philosophie.pdf",
        "https://www.ens-lyon.fr/sites/default/files/2019-11/PHILO_TC_SP_2019_0.pdf",
        lien_seulement=True,
        sujet_provenance="Peut-il y avoir des expériences métaphysiques ?",
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Commentaire d'un texte en LVE et traduction (écrit)",
        2019,
        "https://www.ens-lyon.fr/sites/default/files/2019-10/"
        "2019%20Commentaire%20et%20traduction%20en%20LVE.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Composition d'histoire (écrit)",
        2019,
        "https://www.ens-lyon.fr/sites/default/files/2019-10/2019%20composition%20d%27histoire.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Composition de géographie (écrit)",
        2019,
        "https://www.ens-lyon.fr/sites/default/files/2019-10/"
        "2019%20composition%20de%20g%C3%A9ographie.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Composition française (écrit)",
        2019,
        "https://www.ens-lyon.fr/sites/default/files/2019-10/"
        "2019%20composition%20fran%C3%A7aise.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Épreuve de spécialité (écrit)",
        2019,
        "https://www.ens-lyon.fr/sites/default/files/2019-10/"
        "2019%20Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Épreuve de spécialité version grecque (écrit)",
        2019,
        "https://www.ens-lyon.fr/sites/default/files/2019-10/2019%20Version%20grecque.pdf",
        lien_seulement=True,
    ),
]
