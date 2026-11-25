"""Sujets de l'ENS de Lyon (lettres et sciences humaines) vérifiés, session 2017.

Lien seulement : le fichier reste sur www.ens-lyon.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Composition d'histoire (écrit)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "17-bel-composition-dhistoire_1506586016009_0.pdf",
        "https://www.ens-lyon.fr/sites/default/files/2018-03/HISTOIRE_2017.pdf",
        lien_seulement=True,
        sujet_provenance="Les institutions de la colonisation et l’Afrique, 1871–1962.",
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Composition de géographie (écrit)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "17-bel-composition-de-geographie-lyon_1506586291986_0.pdf",
        "https://www.ens-lyon.fr/sites/default/files/2018-03/GEO_TC_SPE_2017.pdf",
        lien_seulement=True,
        sujet_provenance="Inégalités et migrations dans le monde. Fond de carte à la page 2.",
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Composition de philosophie (écrit)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "17-bel-composition-philo_1506585550581_0.pdf",
        "https://www.ens-lyon.fr/sites/default/files/2018-03/PHILO_TC_SP_2017.pdf",
        lien_seulement=True,
        sujet_provenance="Peut-on délimiter l’humain ?",
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Composition française (écrit)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "17-bel-composition-francaise_1506585817855_0.pdf",
        "https://www.ens-lyon.fr/sites/default/files/2018-03/FRANCAIS_EXPLIC_TXT_LIT_2017.pdf",
        lien_seulement=True,
        sujet_provenance=(
            "Discuter la conception de la lecture proposée par Julien Gracq dans "
            "En lisant en écrivant."
        ),
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Série SES (B/L)",
        "Épreuves communes (écrit)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "2017-ecrits-communs-ses_1506586985330_0.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Série SES (B/L)",
        "Épreuves orales (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/sujet-ses-oral-2017_1506590888219.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Anglais (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/anglais-2017_1506588084124.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Arts (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "sujets-arts-oraux-2017_1506587669086.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Chinois (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/chinois-2017_1506588142976.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Commentaire d'un texte en LVE et traduction (écrit)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "17-bel-commentaire-et-traduction-lve_1506586192589_0.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Espagnol (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/espagnol-2017_1506588202509.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Grec (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/grec-2017_1506588504714.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Géographie (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "geo-spe-listesujets-2017-2_1506587895754.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Histoire (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "sujets-oral-specialite-histoire-2017_1506587769415.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Italien (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/italien-2017_1506588301935.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Latin (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/latin-2017_1506588436937.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Philosophie (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/philosophie-2017_1506587957750.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Polonais (oral)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/polonais-2017_1506588363924.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Épreuve de spécialité (écrit)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "17-bel-epreuves-de-specailite-lyon_1506586608686_0.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Épreuve de spécialité géographie (écrit)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "17-bel-epreuve-de-specialite-geographie_1506586871716_0.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Épreuve de spécialité version grecque (écrit)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "17-bel-epreuve-de-specialite-version-grecque_1506586717944_0.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Épreuves d'options artistiques (écrit)",
        2017,
        "https://www.ens-lyon.fr/sites/default/files/2017-11/"
        "17-bel-epreuves-en-arts_1506586794135_0.pdf",
        lien_seulement=True,
    ),
]

_ORAL_SES = (
    "https://www.ens-lyon.fr/sites/default/files/2017-11/sujet-ses-oral-2017_1506590888219.pdf"
)
_JURY_SES = "https://www.ens-lyon.fr/sites/default/files/2018-03/SES_2017.pdf"

for matiere, sujet, page, page_rapport in (
    ("Économie (oral)", _ORAL_SES, 1, 1),
    ("Sociologie (oral)", _ORAL_SES, 5, 3),
    ("Allemand (oral)", _ORAL_SES, 10, 7),
    ("Anglais (oral)", _ORAL_SES, 10, 8),
    ("Géographie (oral)", _ORAL_SES, 12, 6),
    ("Histoire contemporaine (oral)", _ORAL_SES, 12, 7),
):
    EPREUVES.append(
        EpreuveExterne(
            "ENS de Lyon",
            "Série SES (B/L)",
            matiere,
            2017,
            f"{sujet}#page={page}",
            f"{_JURY_SES}#page={page_rapport}",
            lien_seulement=True,
        )
    )
