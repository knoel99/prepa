"""Épreuves de la sélection internationale Lettres de 2023 : dossiers oraux retrouvés."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files/"

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        matiere,
        2023,
        _PSL + sujet,
        _PSL + rapport if rapport else None,
        sujet_provenance=precision,
    )
    for matiere, sujet, rapport, precision in (
        (
            "Études cognitives — signaux de communication (oral)",
            "cogsci-oral-sil2023.pdf",
            "rapport_sil_dec_2022-2023.pdf",
            "Dix questions en anglais et en français sur l’article de Kourtis et collègues "
            "(2020) au sujet du regard, du pointage et de l’observation de l’attention "
            "conjointe. Article : https://doi.org/10.1038/s41598-020-75283-3",
        ),
        (
            "Études classiques — Galien (oral)",
            "dsa-oral-2-sil2023.pdf",
            "sil2023_oral_etudesclassiques_rapport.pdf",
            "Le dossier comprend huit extraits de Galien. Le rapport expose la démarche de "
            "synthèse et la discussion avec le jury.",
        ),
        (
            "Sociologie — le conseil et les dispositifs de jugement (oral)",
            "oral-3.pdf",
            None,
            "Document 3. Relier l’extrait d’Odile Henry sur les activités de conseil en "
            "France de 1912 à 1952 au projet sur la facilitation.",
        ),
    )
]
