"""Économie-gestion option I, sujets attestés par le jury de Paris-Saclay en 2018."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Analyse monétaire et politique économique",
        2018,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2018_Rapports_Excrits_D2_AMPE.pdf#page=1",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2018_Rapports_Excrits_D2_AMPE.pdf",
        sujet_provenance=(
            "Le jury reproduit en page 1 l’intitulé de la dissertation, « Les politiques "
            "économiques face à la soutenabilité de la dette ». Le feuillet remis en salle "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Analyse économique (oral)",
        2018,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2018_Rapports_Oraux_D2_AEG.pdf#page=1",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2018_Rapports_Oraux_D2_AEG.pdf",
        sujet_provenance=(
            "Le jury publie quatre exemples de tirages en page 1. La préparation dure trente "
            "minutes et l’exposé quinze à vingt minutes. Le rapport donne quatre exemples. Le "
            "nombre total de tirages et les autres intitulés restent inconnus."
        ),
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Allemand (oral)",
        2018,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2018_Rapports_Oraux_D2_Allemand.pdf#page=1",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2018_Rapports_Oraux_D2_Allemand.pdf",
        sujet_provenance=(
            "Le jury décrit deux enregistrements, un entretien avec Daniela Kolbe et un "
            "reportage de Deutschlandfunk sur Hartz IV. Les durées annoncées sont 2 min 48 s et "
            "3 min 10 s. Les transcriptions des émissions sources ont été retrouvées. Les "
            "bornes des extraits passés aux candidats restent à vérifier."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Émission du 24 avril 2018 avec Daniela Kolbe",
                "https://www.deutschlandfunk.de/streit-um-werbung-fuer-schwangerschaftsabbrueche-es-waere-100.html",
            ),
            DocumentComplementaire(
                "sujet",
                "Reportage du 29 mars 2018 sur Hartz IV",
                "https://www.deutschlandfunk.de/spd-olaf-scholz-will-hartz-iv-nicht-abschaffen-100.html",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Espagnol (oral)",
        2018,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2018_Rapports_Oraux_D2_Espagnol.pdf#page=1",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2018_Rapports_Oraux_D2_Espagnol.pdf",
        sujet_provenance=(
            "Le jury énumère en page 1 les titres ou mots clés des cinq enregistrements de "
            "Radio 5 et de Radio Nacional de España. Les extraits duraient de 4 min 30 s à 5 "
            "min. Les cinq enregistrements distribués, leurs dates et leurs bornes précises "
            "restent à retrouver."
        ),
    ),
]
