"""Écrits communs de français et de langue vivante en MP, PC et PSI en 2020."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Français",
        2020,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/2020_MPPC_sujet_Fr.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/01/20_MP_PC_rap_eFr.pdf",
        sujet_provenance=(
            "Garde p. 1. Philippe Breton, « La démocratie, d’abord une question de parole ? », "
            "Raison présente, n° 166. La garde indique le calendrier initial du 20 avril. Pour "
            "les MP et PC, l’avis rectificatif fixe le français au 22 juin."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Avis rectificatif du calendrier des écrits de 2020",
                "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000041939780",
            ),
            DocumentComplementaire(
                "sujet",
                "Horaires rectifiés de la filière PSI et épreuves communes",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2020/05/Coeffs_ENS_BqSc_2020_PSI.pdf#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Allemand",
        2020,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/2020_MPPC_sujet_All.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/20_MP_PC_rap_eAll-1.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Mémoire de la RDA après la réunification. La garde indique "
            "le calendrier initial du 22 avril. Pour les MP et PC, l’avis rectificatif fixe les "
            "langues au 24 juin."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Avis rectificatif du calendrier des écrits de 2020",
                "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000041939780",
            ),
            DocumentComplementaire(
                "sujet",
                "Horaires rectifiés de la filière PSI et épreuves communes",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2020/05/Coeffs_ENS_BqSc_2020_PSI.pdf#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Anglais",
        2020,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/2020_MPPC_sujet_Ang.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/20_MP_PC_rap_eAng-1.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Place des lettres et des sciences humaines dans les études "
            "et le travail. La garde indique le calendrier initial du 22 avril. Pour les MP et "
            "PC, l’avis rectificatif fixe les langues au 24 juin."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Avis rectificatif du calendrier des écrits de 2020",
                "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000041939780",
            ),
            DocumentComplementaire(
                "sujet",
                "Horaires rectifiés de la filière PSI et épreuves communes",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2020/05/Coeffs_ENS_BqSc_2020_PSI.pdf#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Arabe",
        2020,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/2020_MPPC_sujet_Arabe.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/20_MP_PC_rap_eArabe.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Transformations de la vie familiale dans les sociétés "
            "arabes. La garde indique le calendrier initial du 22 avril. Pour les MP et PC, "
            "l’avis rectificatif fixe les langues au 24 juin."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Avis rectificatif du calendrier des écrits de 2020",
                "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000041939780",
            ),
            DocumentComplementaire(
                "sujet",
                "Horaires rectifiés de la filière PSI et épreuves communes",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2020/05/Coeffs_ENS_BqSc_2020_PSI.pdf#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Espagnol",
        2020,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/2020_MPPC_sujet_Esp.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/20_MP_PC_rap_eEsp-1.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Les mobilisations au Chili en 2019. La garde indique le "
            "calendrier initial du 22 avril. Pour les MP et PC, l’avis rectificatif fixe les "
            "langues au 24 juin."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Avis rectificatif du calendrier des écrits de 2020",
                "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000041939780",
            ),
            DocumentComplementaire(
                "sujet",
                "Horaires rectifiés de la filière PSI et épreuves communes",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2020/05/Coeffs_ENS_BqSc_2020_PSI.pdf#page=1",
            ),
        ),
    ),
]
