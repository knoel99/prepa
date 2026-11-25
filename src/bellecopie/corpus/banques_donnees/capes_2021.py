"""Sujets du CAPES vérifiés, session 2021.

Lien seulement : le fichier reste sur media.devenirenseignant.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "CAPES",
        "Interne",
        "Fichier audio du cinquième extrait — éducation musicale et chant choral",
        2021,
        "https://media.devenirenseignant.gouv.fr/file/fichiers_audios_emcc/05/2/"
        "capes_interne_emcc_2021_Extrait_5_1424052.mp3",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CAPES",
        "Interne",
        "Fichier audio du deuxième extrait — éducation musicale et chant choral",
        2021,
        "https://media.devenirenseignant.gouv.fr/file/fichiers_audios_emcc/04/6/"
        "capes_interne_emcc_2021_Extrait_2_1424046.mp3",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CAPES",
        "Interne",
        "Fichier audio du premier extrait — éducation musicale et chant choral",
        2021,
        "https://media.devenirenseignant.gouv.fr/file/fichiers_audios_emcc/04/4/"
        "capes_interne_emcc_2021_Extrait_1_1424044.mp3",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CAPES",
        "Interne",
        "Fichier audio du quatrième extrait — éducation musicale et chant choral",
        2021,
        "https://media.devenirenseignant.gouv.fr/file/fichiers_audios_emcc/05/0/"
        "capes_interne_emcc_2021_Extrait_4_1424050.mp3",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CAPES",
        "Interne",
        "Fichier audio du troisième extrait — éducation musicale et chant choral",
        2021,
        "https://media.devenirenseignant.gouv.fr/file/fichiers_audios_emcc/04/8/"
        "capes_interne_emcc_2021_Extrait_3_1424048.mp3",
        lien_seulement=True,
    ),
]
