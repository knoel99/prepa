"""Français et langues en MP et PC, session 2012."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Composition française",
        2012,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_francais.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2012/PC/2012MP_PCrapportfrancXEULC.pdf",
        sujet_provenance=(
            "Composition de quatre heures, commune aux filières MP et PC. La garde porte XEULC "
            "pour l’X, l’ESPCI et les ENS de Paris, Lyon et Cachan."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Allemand",
        2012,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_langue_vivante_version.pdf#page=2",
        "https://www.ens.psl.eu/IMG/file/concours/2012/PC/2012MP_PCrapport_LVAllemand_XEULC.pdf",
        sujet_provenance=(
            "La version en allemand figure page 2 du fascicule. Le cahier complémentaire donne "
            "le texte commun et les questions d’expression écrite. Chaque exercice dure une "
            "heure et demie. Les gardes portent XEULC. Le rapport du jury couvre l’expression "
            "écrite. Le rapport de version reste à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en allemand",
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_langue_vivante_expression.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Anglais",
        2012,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_langue_vivante_version.pdf#page=3",
        "https://www.ens.psl.eu/IMG/file/concours/2012/PC/2012MP_PCrapport_LVAnglais_XEULC.pdf",
        sujet_provenance=(
            "La version en anglais figure page 3 du fascicule. Le cahier complémentaire donne "
            "le texte commun et les questions d’expression écrite. Chaque exercice dure une "
            "heure et demie. Les gardes portent XEULC."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en anglais",
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_langue_vivante_expression.pdf",
            ),
            DocumentComplementaire(
                "rapport",
                "Rapport d’anglais — expression écrite",
                "https://www.ens.psl.eu/IMG/file/concours/2012/PC/2012MP_PCrapport_expressionecriteLVAnglais_XEULC.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Arabe",
        2012,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_langue_vivante_version.pdf#page=4",
        "https://www.ens.psl.eu/IMG/file/concours/2012/PC/2012MP_PCrapportversion%20et%20expressionecrite%20Arabe%20XEULC.pdf",
        sujet_provenance=(
            "La version en arabe figure page 4 du fascicule. Le cahier complémentaire donne le "
            "texte commun et les questions d’expression écrite. Chaque exercice dure une heure "
            "et demie. Les gardes portent XEULC."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en arabe",
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_langue_vivante_expression.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Chinois",
        2012,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_langue_vivante_version.pdf#page=5",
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
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_langue_vivante_expression.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Espagnol",
        2012,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_langue_vivante_version.pdf#page=6",
        "https://www.ens.psl.eu/IMG/file/concours/2012/PC/2012MP_PCrapport_LVEspagnol_XEULC.pdf",
        sujet_provenance=(
            "La version en espagnol figure page 6 du fascicule. Le cahier complémentaire donne "
            "le texte commun et les questions d’expression écrite. Chaque exercice dure une "
            "heure et demie. Les gardes portent XEULC."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en espagnol",
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_langue_vivante_expression.pdf",
            ),
        ),
    ),
]
