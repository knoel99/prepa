"""Sujets du CAPES vérifiés, session 2020.

Lien seulement : le fichier reste sur media.devenirenseignant.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "CAPES",
        "Interne",
        "Fichier audio du cinquième extrait — éducation musicale et chant choral",
        2020,
        "https://media.devenirenseignant.gouv.fr/file/fichiers_audios_emcc/06/2/"
        "capes_interne_emcc_2020_extrait_5_1424062.mp3",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CAPES",
        "Interne",
        "Fichier audio du deuxième extrait — éducation musicale et chant choral",
        2020,
        "https://media.devenirenseignant.gouv.fr/file/fichiers_audios_emcc/05/6/"
        "capes_interne_emcc_2020_Extrait_2_1424056.mp3",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CAPES",
        "Interne",
        "Fichier audio du premier extrait — éducation musicale et chant choral",
        2020,
        "https://media.devenirenseignant.gouv.fr/file/fichiers_audios_emcc/05/4/"
        "capes_interne_emcc_2020_Extrait_1_1424054.mp3",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CAPES",
        "Interne",
        "Fichier audio du quatrième extrait — éducation musicale et chant choral",
        2020,
        "https://media.devenirenseignant.gouv.fr/file/fichiers_audios_emcc/06/0/"
        "capes_interne_emcc_2020_Extrait_4_1424060.mp3",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CAPES",
        "Interne",
        "Fichier audio du troisième extrait — éducation musicale et chant choral",
        2020,
        "https://media.devenirenseignant.gouv.fr/file/fichiers_audios_emcc/05/8/"
        "capes_interne_emcc_2020_Extrait_3_1424058.mp3",
        lien_seulement=True,
    ),
]
