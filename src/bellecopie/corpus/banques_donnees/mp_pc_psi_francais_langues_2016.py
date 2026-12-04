"""Écrits communs de français et de langue vivante en MP, PC et PSI en 2016."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Composition française",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/05/16_mppc_sujet_franc.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2017/03/16_MP-PC_rap_Efra.pdf",
        sujet_provenance=(
            "La garde du cahier de quatre heures donne les filières MP, PC et PSI et le code "
            "XEULCR. Le sujet est une composition française. Le rapport lié est celui de "
            "l’écrit."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Rapport de français publié par l’ENS-PSL, version distincte",
                "https://www.ens.psl.eu/IMG/file/concours/2016/rapports/16_mppc_rap_efr.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Allemand",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/06/16_mp_pc__LV_Allemand_XEULC.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2017/03/16_MP-PC_rap_Eall.pdf",
        sujet_provenance=(
            "La garde du cahier de quatre heures donne les filières MP, PC et PSI et le code "
            "XEULCR. Le sujet de langue vivante comprend les parties A et B. Le rapport lié "
            "est celui de l’écrit."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Anglais",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/06/16_mp_pc_LV_Anglais_XEULCR.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2017/03/16_MP-PC_rap_Eang.pdf",
        sujet_provenance=(
            "La garde du cahier de quatre heures donne les filières MP, PC et PSI et le code "
            "XEULCR. Le sujet de langue vivante comprend les parties A et B. Le rapport lié "
            "est celui de l’écrit."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Arabe",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/06/16_mp_pc_sujet_-Arabe-XEULCR.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2017/03/16_MP-PC_rap_Earabe.pdf",
        sujet_provenance=(
            "La garde du cahier de quatre heures donne les filières MP, PC et PSI et le code "
            "XEULCR. Le sujet de langue vivante comprend les parties A et B. Le rapport lié "
            "est celui de l’écrit."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Chinois",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/06/2016_mp_pc_sujet_-chinoisXEULCR.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2017/03/16_MP-PC_rap_Echin.pdf",
        sujet_provenance=(
            "La garde du cahier de quatre heures donne les filières MP, PC et PSI et le code "
            "XEULCR. Le sujet de langue vivante comprend les parties A et B. Le rapport lié "
            "est celui de l’écrit."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Espagnol",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/06/16_mp_pc_LV_Espagnol_XEULCR.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2017/03/16_MP-PC_rap_Eesp.pdf",
        sujet_provenance=(
            "La garde du cahier de quatre heures donne les filières MP, PC et PSI et le code "
            "XEULCR. Le sujet de langue vivante comprend les parties A et B. Le rapport lié "
            "est celui de l’écrit."
        ),
    ),
]
