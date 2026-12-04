"""Écrits communs de français et de langue vivante en MP, PC et PSI en 2019."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Français",
        2019,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/10/2019_MPPC_sujet_Fr.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/11/19_MPPC_rapport_eFr.pdf",
        sujet_provenance=(
            "Garde p. 1. Jean-Jacques Rousseau, « Entretien sur les romans », Julie ou la "
            "Nouvelle Héloïse, p. 912."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Allemand",
        2019,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/10/2019_MPPC_sujet_All.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/01/19_MPPC_rapport_eAll.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Pouvoir des réseaux sociaux et maîtrise de la vie numérique."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Anglais",
        2019,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/10/2019_MPPC_sujet_Angl.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/11/19_MPPC_rapport_eAng.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Augmentation des capacités humaines par les sciences et "
            "les techniques."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Arabe",
        2019,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/10/2019_MPPC_sujet_Arabe.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/11/19_MPPC_rapport_eAra.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Enseignement public et privé et accès à l’éducation dans "
            "le monde arabe."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Chinois",
        2019,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/10/2019_MPPC_sujet_Chinois.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/01/19_MPPC_rapport_eChi.pdf",
        sujet_provenance=("Garde et consignes p. 1. Vieillissement de la population chinoise."),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Espagnol",
        2019,
        "https://www.alloschool.com/assets/documents/course-300/x-ens-mp-pc-psi-2019-langues-vivantes-2.pdf#page=20",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/11/19_MPPC_rapport_eEsp.pdf",
        sujet_provenance=(
            "Le cahier de Banques Écoles s’arrête après deux pages. Dans le recueil AlloSchool, "
            "la garde se trouve page 20, les documents de synthèse pages 22 à 27 et le texte "
            "d’opinion pages 28 et 29. Le rapport du jury permet de recouper le thème et les "
            "publications citées."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Garde officielle et consignes des parties A et B.",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2019/10/2019_MPPC_sujet_Esp.pdf",
            ),
        ),
    ),
]
