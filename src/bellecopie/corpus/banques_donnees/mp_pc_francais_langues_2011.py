"""Français et langues en MP et PC, session 2011."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Composition française",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20MP-PC%20SUJET%20ECRIT%20FRANCAIS.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2011/rap_ecrit_francais_xeulc_mppc2011.pdf",
        sujet_provenance=(
            "Composition de quatre heures, commune aux filières MP et PC. La garde porte XEULC "
            "pour l’X, l’ESPCI et les ENS de Paris, Lyon et Cachan."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Allemand",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Version_LVA2.pdf#page=2",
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
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20MP-PC%20SUJET%20EXPRESSION%20ECRITE_LVA1.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Anglais",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Version_LVA2.pdf#page=3",
        "https://upls.fr/wp-content/uploads/2014/03/X-ENS_2011_rapport_anglais_expression.pdf",
        sujet_provenance=(
            "La version en anglais figure page 3 du fascicule. Le cahier complémentaire donne "
            "le texte commun et les questions d’expression écrite. Chaque exercice dure une "
            "heure et demie. Les gardes portent XEULC. Le rapport retrouvé par l’UPLS traite de "
            "l’expression écrite. Le rapport de version reste à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en anglais",
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20MP-PC%20SUJET%20EXPRESSION%20ECRITE_LVA1.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Arabe",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Version_LVA2.pdf#page=4",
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
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20MP-PC%20SUJET%20EXPRESSION%20ECRITE_LVA1.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Espagnol",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Version_LVA2.pdf#page=5",
        None,
        sujet_provenance=(
            "La version en espagnol figure page 5 du fascicule. Le cahier complémentaire donne "
            "le texte commun et les questions d’expression écrite. Chaque exercice dure une "
            "heure et demie. Les gardes portent XEULC. Le rapport propre à cet écrit reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en espagnol",
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20MP-PC%20SUJET%20EXPRESSION%20ECRITE_LVA1.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Italien",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Version_LVA2.pdf#page=6",
        None,
        sujet_provenance=(
            "La version en italien figure page 6 du fascicule. Le cahier complémentaire donne "
            "le texte commun et les questions d’expression écrite. Chaque exercice dure une "
            "heure et demie. Les gardes portent XEULC. Le rapport propre à cet écrit reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en italien",
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20MP-PC%20SUJET%20EXPRESSION%20ECRITE_LVA1.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Portugais",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Version_LVA2.pdf#page=7",
        None,
        sujet_provenance=(
            "La version en portugais figure page 7 du fascicule. Le cahier complémentaire donne "
            "le texte commun et les questions d’expression écrite. Chaque exercice dure une "
            "heure et demie. Les gardes portent XEULC. Le rapport propre à cet écrit reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en portugais",
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20MP-PC%20SUJET%20EXPRESSION%20ECRITE_LVA1.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Russe",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Version_LVA2.pdf#page=8",
        None,
        sujet_provenance=(
            "La version en russe figure page 8 du fascicule. Le cahier complémentaire donne le "
            "texte commun et les questions d’expression écrite. Chaque exercice dure une heure "
            "et demie. Les gardes portent XEULC. Le rapport propre à cet écrit reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite commune, réponses en russe",
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20MP-PC%20SUJET%20EXPRESSION%20ECRITE_LVA1.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Allemand (langue étrangère B)",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Langue%20E-B.pdf#page=2",
        None,
        sujet_provenance=(
            "La page 2 du fascicule donne le sujet de allemand. La première page fixe les "
            "consignes et la durée de deux heures. Son code UC désigne l’ENS de Paris et l’ENS "
            "de Cachan. Le rapport propre à cette option reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Anglais (langue étrangère B)",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Langue%20E-B.pdf#page=3",
        None,
        sujet_provenance=(
            "La page 3 du fascicule donne le sujet de anglais. La première page fixe les "
            "consignes et la durée de deux heures. Son code UC désigne l’ENS de Paris et l’ENS "
            "de Cachan. Le rapport propre à cette option reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Arabe (langue étrangère B)",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Langue%20E-B.pdf#page=4",
        None,
        sujet_provenance=(
            "La page 4 du fascicule donne le sujet de arabe. La première page fixe les "
            "consignes et la durée de deux heures. Son code UC désigne l’ENS de Paris et l’ENS "
            "de Cachan. Le rapport propre à cette option reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Chinois (langue étrangère B)",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Langue%20E-B.pdf#page=5",
        None,
        sujet_provenance=(
            "La page 5 du fascicule donne le sujet de chinois. La première page fixe les "
            "consignes et la durée de deux heures. Son code UC désigne l’ENS de Paris et l’ENS "
            "de Cachan. Le rapport propre à cette option reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Espagnol (langue étrangère B)",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Langue%20E-B.pdf#page=6",
        None,
        sujet_provenance=(
            "La page 6 du fascicule donne le sujet de espagnol. La première page fixe les "
            "consignes et la durée de deux heures. Son code UC désigne l’ENS de Paris et l’ENS "
            "de Cachan. Le rapport propre à cette option reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Italien (langue étrangère B)",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Langue%20E-B.pdf#page=7",
        None,
        sujet_provenance=(
            "La page 7 du fascicule donne le sujet de italien. La première page fixe les "
            "consignes et la durée de deux heures. Son code UC désigne l’ENS de Paris et l’ENS "
            "de Cachan. Le rapport propre à cette option reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Japonais (langue étrangère B)",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Langue%20E-B.pdf#page=8",
        None,
        sujet_provenance=(
            "La page 8 du fascicule donne le sujet de japonais. La première page fixe les "
            "consignes et la durée de deux heures. Son code UC désigne l’ENS de Paris et l’ENS "
            "de Cachan. Le rapport propre à cette option reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Portugais (langue étrangère B)",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Langue%20E-B.pdf#page=9",
        None,
        sujet_provenance=(
            "La page 9 du fascicule donne le sujet de portugais. La première page fixe les "
            "consignes et la durée de deux heures. Son code UC désigne l’ENS de Paris et l’ENS "
            "de Cachan. Le rapport propre à cette option reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Russe (langue étrangère B)",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Langue%20E-B.pdf#page=10",
        None,
        sujet_provenance=(
            "La page 10 du fascicule donne le sujet de russe. La première page fixe les "
            "consignes et la durée de deux heures. Son code UC désigne l’ENS de Paris et l’ENS "
            "de Cachan. Le rapport propre à cette option reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Grec (langue étrangère B)",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Langue%20E-B.pdf#page=11",
        None,
        sujet_provenance=(
            "La page 11 du fascicule donne le sujet de grec. La première page fixe les "
            "consignes et la durée de deux heures. Son code UC désigne l’ENS de Paris et l’ENS "
            "de Cachan. Le rapport propre à cette option reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Latin (langue étrangère B)",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Langue%20E-B.pdf#page=12",
        None,
        sujet_provenance=(
            "La page 12 du fascicule donne le sujet de latin. La première page fixe les "
            "consignes et la durée de deux heures. Son code UC désigne l’ENS de Paris et l’ENS "
            "de Cachan. Le rapport propre à cette option reste à retrouver."
        ),
    ),
]
