"""Français et langues des concours inter-ENS et X–ESPCI en MP et PC en 2005."""

from ..banques import DocumentComplementaire, EpreuveExterne

_CAHIER_LV1 = "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2005/sujet-2005-ecrit-mp_pc_langue_vivante_1.pdf"
_CAHIER_LE2 = "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2005/sujet-2005-ecrit-mp_pc_langue_etrangere_2.pdf"
_VERSIONS_X = "https://web.archive.org/web/20061125010640id_/http://www.imprimerie.polytechnique.fr/EnLignes/Files/05_Version.pdf"
_EXPRESSION_X = "https://web.archive.org/web/20061125010606id_/http://www.imprimerie.polytechnique.fr/EnLignes/Files/05_ExprEcrit.pdf"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Français",
        2005,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2005/sujet-2005-ecrit-mp_pc_francais.pdf",
        None,
        sujet_provenance=(
            "Garde ULC 526, ENS de Paris, de Lyon et de Cachan. Composition de quatre heures. "
            "Paul Valéry, Tel quel. Le rapport écrit correspondant reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Allemand (LV1)",
        2005,
        _CAHIER_LV1 + "#page=2",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2005/rapport-2005-pc_ecrit_langue_vivante_1_allemand.pdf",
        sujet_provenance=(
            "Garde ULC 527, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 2. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Anglais (LV1)",
        2005,
        _CAHIER_LV1 + "#page=3",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2005/rapport-2005-pc_ecrit_langue_vivante_1_anglais.pdf",
        sujet_provenance=(
            "Garde ULC 527, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 3. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Espagnol (LV1)",
        2005,
        _CAHIER_LV1 + "#page=4",
        None,
        sujet_provenance=(
            "Garde ULC 527, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 4. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Italien (LV1)",
        2005,
        _CAHIER_LV1 + "#page=5",
        None,
        sujet_provenance=(
            "Garde ULC 527, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 5. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Russe (LV1)",
        2005,
        _CAHIER_LV1 + "#page=6",
        None,
        sujet_provenance=(
            "Garde ULC 527, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 6. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Allemand (LE2)",
        2005,
        _CAHIER_LE2 + "#page=2",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2005/rapport-2005-pc_ecrit_langue_etrangere_2_allemand.pdf",
        sujet_provenance=(
            "Garde UC 528, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 2. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Anglais (LE2)",
        2005,
        _CAHIER_LE2 + "#page=3",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2005/rapport-2005-pc_ecrit_langue_etrangere_2_anglais.pdf",
        sujet_provenance=(
            "Garde UC 528, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 3. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Arabe (LE2)",
        2005,
        _CAHIER_LE2 + "#page=4",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2005/rapport-2005-pc_ecrit_langue_etrangere_2_arabe.pdf",
        sujet_provenance=(
            "Garde UC 528, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 4. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Chinois (LE2)",
        2005,
        _CAHIER_LE2 + "#page=5",
        None,
        sujet_provenance=(
            "Garde UC 528, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 5. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Espagnol (LE2)",
        2005,
        _CAHIER_LE2 + "#page=6",
        None,
        sujet_provenance=(
            "Garde UC 528, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 6. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Italien (LE2)",
        2005,
        _CAHIER_LE2 + "#page=7",
        None,
        sujet_provenance=(
            "Garde UC 528, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 7. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Japonais (LE2)",
        2005,
        _CAHIER_LE2 + "#page=8",
        None,
        sujet_provenance=(
            "Garde UC 528, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 8. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Portugais (LE2)",
        2005,
        _CAHIER_LE2 + "#page=9",
        None,
        sujet_provenance=(
            "Garde UC 528, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 9. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Russe (LE2)",
        2005,
        _CAHIER_LE2 + "#page=10",
        None,
        sujet_provenance=(
            "Garde UC 528, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 10. L’épreuve dure deux heures. Le rapport écrit correspondant reste "
            "à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Grec ancien (LE2)",
        2005,
        _CAHIER_LE2 + "#page=11",
        None,
        sujet_provenance=(
            "Garde UC 528, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 11. L’épreuve dure deux heures. Le rapport écrit correspondant reste "
            "à retrouver. Démosthène, « Démosthène exhorte les Athéniens à l’action »."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Latin (LE2)",
        2005,
        _CAHIER_LE2 + "#page=12",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2005/rapport-2005-pc_ecrit_langue_etrangere_2_latin.pdf",
        sujet_provenance=(
            "Garde UC 528, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 12. L’épreuve dure deux heures. Cicéron, « L’appétit est le meilleur "
            "des cuisiniers »."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Français",
        2005,
        "https://web.archive.org/web/20061125011449id_/http://www.imprimerie.polytechnique.fr/EnLignes/Files/05_ComposFranc.pdf",
        "https://web.archive.org/web/20061125010704id_/http://www.imprimerie.polytechnique.fr/EnLignes/Files/05_ComposFranc_Rap.pdf",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La garde nomme les deux écoles et les filières MP et PC. "
            "Jacques Derrida, « L’animal que donc je suis »."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Allemand",
        2005,
        _VERSIONS_X + "#page=1",
        None,
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en allemand",
                _EXPRESSION_X,
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Anglais",
        2005,
        _VERSIONS_X + "#page=2",
        None,
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en anglais",
                _EXPRESSION_X,
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Arabe",
        2005,
        _VERSIONS_X + "#page=3",
        None,
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en arabe",
                _EXPRESSION_X,
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Espagnol",
        2005,
        _VERSIONS_X + "#page=4",
        None,
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en espagnol",
                _EXPRESSION_X,
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Italien",
        2005,
        _VERSIONS_X + "#page=5",
        None,
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en italien",
                _EXPRESSION_X,
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Portugais",
        2005,
        _VERSIONS_X + "#page=6",
        None,
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en portugais",
                _EXPRESSION_X,
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Russe",
        2005,
        _VERSIONS_X + "#page=7",
        None,
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en russe",
                _EXPRESSION_X,
            ),
        ),
    ),
]
