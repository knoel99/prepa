"""Écrits de concours propres aux ENS, session 2023."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Design",
        "Histoire de l’art",
        2023,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_Design/2023_Sujet_ecrit_HistDeLart_Design.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_Design/2023_Design_rapport_ecrit_Dissertation_Histoire.pdf",
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Design",
        "Philosophie de l’art",
        2023,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_Design/2023_Sujet_ecrit_Philo_Design.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_Design/2023_Design_rapport_ecrit_Dissertation_Philo.pdf",
        lien_seulement=True,
        sujet_provenance=(
            "Feuillet original de philosophie sur Gilbert Simondon et la genèse de "
            "l’objet de design. La rubrique de philosophie des annales de l’école "
            "renvoie par erreur au sujet de techno-design."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Calendrier et coefficient de l’écrit de philosophie",
                "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/CONCOURS_2023/2023_Notice_interENS.pdf#page=38",
            ),
        ),
        modalite="écrit",
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Analyse macroéconomique",
        2023,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_sujet_ecrit_ecoG_macro_jeudi_2023.pdf",
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Analyse microéconomique",
        2023,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_sujet_ecrit_ecoG_micro_lundi_2023.pdf",
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Épreuve à option — dominante économique",
        2023,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_sujet_ecrit_ecoG_option_mercredi_2023_V2.pdf#page=2",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_EcoG1_Rapport_%C3%A9crit_option_Eco.pdf",
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Épreuve à option — dominante gestion",
        2023,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_sujet_ecrit_ecoG_option_mercredi_2023_V2.pdf#page=3",
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Mathématiques et statistiques",
        2023,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_sujet_ecrit_ecoG_maths_mardi_2023.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_EcoG1_rapport_ecrit_Maths.pdf",
    ),
]
