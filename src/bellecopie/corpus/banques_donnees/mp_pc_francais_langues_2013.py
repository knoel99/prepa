"""Français et langues en MP et PC, session 2013."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Composition française",
        2013,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_fr_xeulc.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mppc_rap_efran.pdf",
        sujet_provenance=(
            "Composition de quatre heures, commune aux filières MP et PC. La garde porte XEULC "
            "pour l’X, l’ESPCI et les ENS de Paris, Lyon et Cachan."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Allemand",
        2013,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_lv_version_xeulc.pdf#page=2",
        None,
        sujet_provenance=(
            "La version en allemand figure page 2 du fascicule. Le cahier complémentaire donne "
            "le texte commun et les questions d’expression écrite. Chaque exercice dure une "
            "heure et demie. Les gardes portent XEULC. Le rapport propre à cet écrit reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en allemand",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_lv_expressionecrite_xeulc.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Anglais",
        2013,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_lv_version_xeulc.pdf#page=3",
        "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mppc_rap_eangexprecr.pdf",
        sujet_provenance=(
            "La version en anglais figure page 3 du fascicule. Le cahier complémentaire donne "
            "le texte commun et les questions d’expression écrite. Chaque exercice dure une "
            "heure et demie. Les gardes portent XEULC. Le rapport du jury couvre l’expression "
            "écrite. Le rapport de version reste à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en anglais",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_lv_expressionecrite_xeulc.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Arabe",
        2013,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_lv_version_xeulc.pdf#page=4",
        None,
        sujet_provenance=(
            "La version en arabe figure page 4 du fascicule. Le cahier complémentaire donne le "
            "texte commun et les questions d’expression écrite. Chaque exercice dure une heure "
            "et demie. Les gardes portent XEULC. Le rapport propre à cet écrit reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en arabe",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_lv_expressionecrite_xeulc.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Chinois",
        2013,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_lv_version_xeulc.pdf#page=5",
        None,
        sujet_provenance=(
            "La version en chinois figure page 5 du fascicule. Le cahier complémentaire donne "
            "le texte commun et les questions d’expression écrite. Chaque exercice dure une "
            "heure et demie. Les gardes portent XEULC. Le rapport propre à cet écrit reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en chinois",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_lv_expressionecrite_xeulc.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Espagnol",
        2013,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_lv_version_xeulc.pdf#page=6",
        "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mppc_rap_eesp.pdf",
        sujet_provenance=(
            "La version en espagnol figure page 6 du fascicule. Le cahier complémentaire donne "
            "le texte commun et les questions d’expression écrite. Chaque exercice dure une "
            "heure et demie. Les gardes portent XEULC."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en espagnol",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_lv_expressionecrite_xeulc.pdf",
            ),
        ),
    ),
]
