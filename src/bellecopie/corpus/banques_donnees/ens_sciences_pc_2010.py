"""Écrits scientifiques des ENS en PC, session 2010."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "PC",
        "Physique PC1",
        2010,
        "https://www.ens.psl.eu/IMG/file/concours/2010/PC/pc-sujet-physique1.pdf",
        None,
        sujet_provenance=(
            "La garde 10.11P attribue cette composition de six heures à l’ENS de Paris."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "PC",
        "Physique PC2",
        2010,
        "https://www.ens.psl.eu/IMG/file/concours/2010/PC/pc-sujet-physique2.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2010/PC/pc-ecrit-physique2.pdf",
        sujet_provenance=(
            "La garde 10.13P attribue cette composition aux ENS de Lyon et de Cachan pour "
            "une durée de 5 heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "PC",
        "Chimie",
        2010,
        "https://www.ens.psl.eu/IMG/file/concours/2010/PC/pc-sujet-chimie.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2010/PC/pc-ecrit-chimie.pdf",
        sujet_provenance=(
            "La garde 10.12P attribue cette composition aux ENS de Paris, Lyon et Cachan "
            "pour une durée de 5 heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "PC",
        "Mathématiques",
        2010,
        "https://www.ens.psl.eu/IMG/file/concours/2010/PC/pc-sujet-maths.pdf",
        None,
        sujet_provenance=(
            "La garde 10.14P attribue cette composition aux ENS de Paris, Lyon et Cachan "
            "pour une durée de 4 heures."
        ),
    ),
]
