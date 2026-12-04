"""Épreuve orale d’espagnol du concours économie-gestion de Paris-Saclay en 2022."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Espagnol (oral)",
        2022,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2022_Rapport_Oral_Economie_Gestion_Option1_espagnol.pdf#page=1",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2022_Rapport_Oral_Economie_Gestion_Option1_espagnol.pdf",
        sujet_provenance=(
            "Le jury cite deux enregistrements proposés aux quatre candidats. Les extraits "
            "duraient de 4 min 30 s à 5 min. Radio Nacional de España conserve les deux "
            "émissions, de 6 min 08 s et 4 min 43 s. Les bornes des extraits restent inconnues."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Radio Nacional de España · El reggaetón toma una dimensión de género",
                "https://www.rtve.es/play/audios/reportajes-5-continentes/reggaeton-dimension-genero/6469279/",
            ),
            DocumentComplementaire(
                "sujet",
                "RNE · Mesa del mundo: la falta de control en las armas de fuego",
                "https://www.rtve.es/play/audios/24-horas/falta-control-armas-fuego/6548669/",
            ),
        ),
    ),
]
