"""Écrits communs de français et de langue vivante en MP, PC et PSI en 2018."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Français",
        2018,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/05/2018_MPPC_sujet_Fr.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/10/18_MPPC_rapport_eFran.pdf",
        sujet_provenance=(
            "Garde p. 1. Matthieu Letourneux, Le Roman d’aventure. 1870-1930, p. 252."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Allemand",
        2018,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/05/2018_MPPC_sujet_All.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/11/18_MPPC_rapport_eAll.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Édition allemande et place du livre numérique."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Anglais",
        2018,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/05/2018_MPPC_sujet_Angl.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/10/18_MPPC_rapport_eAng.pdf",
        sujet_provenance=("Garde et consignes p. 1. Influence politique des réseaux sociaux."),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Arabe",
        2018,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/05/2018_MPPC_sujet_Arabe.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/10/18_MPPC_rapport_eArabe.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Travail, pauvreté et situation économique des femmes dans "
            "le monde arabe."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Chinois",
        2018,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/05/2018_MPPC_sujet_Chinois.pdf",
        None,
        sujet_provenance=(
            "Le cahier chinois conserve les quatre documents de synthèse (pages 1 à 4) et le "
            "texte d’opinion (pages 5 et 6). La notice accorde quatre heures pour une synthèse "
            "titrée de 600 à 675 mots et une réponse de 500 à 600 mots. La garde propre au "
            "chinois et le rapport écrit restent à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Notice de la session, modalités MP et PC, page imprimée 14",
                "https://www.ens.psl.eu/sites/default/files/notice_ENS_2018.pdf#page=16",
            ),
            DocumentComplementaire(
                "sujet",
                "Notice de la session, renvoi pour PSI, page imprimée 18",
                "https://www.ens.psl.eu/sites/default/files/notice_ENS_2018.pdf#page=20",
            ),
            DocumentComplementaire(
                "sujet",
                "Arrêté du 5 janvier 2018, programme de l’épreuve écrite",
                "https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000036484682",
            ),
            DocumentComplementaire(
                "sujet",
                "Fac-similé des documents A et B conservé par l’ENS-PSL",
                "https://www.ens.psl.eu/sites/default/files/2018_mppc_sujet_chinois.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Espagnol",
        2018,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/05/2018_MPPC_sujet_Esp.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/11/18_MPPC_rapport_eEsp.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Crise catalane et réponses politiques espagnoles."
        ),
    ),
]
