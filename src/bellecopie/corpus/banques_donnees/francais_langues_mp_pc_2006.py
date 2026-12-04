"""Français et langues des concours inter-ENS et X–ESPCI en MP et PC en 2006."""

from ..banques import DocumentComplementaire, EpreuveExterne

_CAHIER_LV1 = "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2006/sujet-2006-ecrit-mp_pc_langue_vivante_1.pdf"
_CAHIER_LE2 = "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2006/sujet-2006-ecrit-mp_pc_langue_etrangere_2.pdf"
_VERSIONS_X = "https://web.archive.org/web/20090320042100id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/06_Version.pdf"
_EXPRESSION_X = "https://web.archive.org/web/20090320034643id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/06_ExprEcrit.pdf"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Français",
        2006,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2006/sujet-2006-ecrit-mp-pc_francais.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2006/rapport-2006-pc_ecrit_francais.pdf",
        sujet_provenance=(
            "Garde 61.11PM, ENS de Paris, de Lyon et de Cachan. Composition de quatre heures. "
            "Eugène Fromentin, Dominique (1862)."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Allemand (LV1)",
        2006,
        _CAHIER_LV1 + "#page=2",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2006/rapport-2006-pc_ecrit_langue_vivante_1_allemand.pdf",
        sujet_provenance=(
            "Garde 61.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 2. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Anglais (LV1)",
        2006,
        _CAHIER_LV1 + "#page=3",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2006/rapport-2006-pc_ecrit_langue_vivante_1_anglais.pdf",
        sujet_provenance=(
            "Garde 61.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 3. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Espagnol (LV1)",
        2006,
        _CAHIER_LV1 + "#page=4",
        None,
        sujet_provenance=(
            "Garde 61.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 4. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Italien (LV1)",
        2006,
        _CAHIER_LV1 + "#page=5",
        None,
        sujet_provenance=(
            "Garde 61.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 5. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Russe (LV1)",
        2006,
        _CAHIER_LV1 + "#page=6",
        None,
        sujet_provenance=(
            "Garde 61.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 6. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Allemand (LE2)",
        2006,
        _CAHIER_LE2 + "#page=2",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2006/rapport-2006-pc_ecrit_langue_etrangere_2_allemand.pdf",
        sujet_provenance=(
            "Garde 61.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 2. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Anglais (LE2)",
        2006,
        _CAHIER_LE2 + "#page=3",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2006/rapport-2006-pc_ecrit_langue_etrangere_2_anglais.pdf",
        sujet_provenance=(
            "Garde 61.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 3. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Arabe (LE2)",
        2006,
        _CAHIER_LE2 + "#page=4",
        None,
        sujet_provenance=(
            "Garde 61.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 4. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Chinois (LE2)",
        2006,
        _CAHIER_LE2 + "#page=5",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2006/rapport-2006-pc_ecrit_langue_etrangere_2_chinois.pdf",
        sujet_provenance=(
            "Garde 61.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 5. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Espagnol (LE2)",
        2006,
        _CAHIER_LE2 + "#page=6",
        None,
        sujet_provenance=(
            "Garde 61.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 6. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Italien (LE2)",
        2006,
        _CAHIER_LE2 + "#page=7",
        None,
        sujet_provenance=(
            "Garde 61.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 7. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Japonais (LE2)",
        2006,
        _CAHIER_LE2 + "#page=8",
        None,
        sujet_provenance=(
            "Garde 61.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 8. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Portugais (LE2)",
        2006,
        _CAHIER_LE2 + "#page=9",
        None,
        sujet_provenance=(
            "Garde 61.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 9. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Russe (LE2)",
        2006,
        _CAHIER_LE2 + "#page=10",
        None,
        sujet_provenance=(
            "Garde 61.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 10. L’épreuve dure deux heures. Le rapport écrit correspondant reste "
            "à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Grec ancien (LE2)",
        2006,
        _CAHIER_LE2 + "#page=11",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/rapport-de-jury-session-2006/rapport-2006-mp_ecrit_langue_etrangere_2_grec_ancien.pdf",
        sujet_provenance=(
            "Garde 61.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 11. L’épreuve dure deux heures. Démosthène, Sur la couronne, § "
            "196–197."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Latin (LE2)",
        2006,
        _CAHIER_LE2 + "#page=12",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2006/rapport-2006-pc_ecrit_langue_etrangere_2_latin.pdf",
        sujet_provenance=(
            "Garde 61.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 12. L’épreuve dure deux heures. Aulu-Gelle, Nuits attiques, « Une "
            "prophétie remarquable »."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Français",
        2006,
        "https://web.archive.org/web/20061208144857id_/http://www.imprimerie.polytechnique.fr/EnLignes/Files/06_ComposFranc.pdf",
        "https://web.archive.org/web/20090320034638id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/06_ComposFranc_Rap.pdf",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La garde nomme les deux écoles et les filières MP et PC. "
            "Theodor Adorno, Minima moralia."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Allemand",
        2006,
        _VERSIONS_X + "#page=1",
        "https://web.archive.org/web/20090320042917id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/06_Version_AL.pdf",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en allemand",
                _EXPRESSION_X,
            ),
            DocumentComplementaire(
                "rapport",
                "Rapport sur l’expression écrite",
                "https://web.archive.org/web/20090320034646id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/06_ExprEcrit_AL.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Anglais",
        2006,
        _VERSIONS_X + "#page=2",
        "https://web.archive.org/web/20090320042919id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/06_Version_AN.pdf",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en anglais",
                _EXPRESSION_X,
            ),
            DocumentComplementaire(
                "rapport",
                "Rapport sur l’expression écrite",
                "https://web.archive.org/web/20061208144725id_/http://www.imprimerie.polytechnique.fr/EnLignes/Files/06_ExprEcrit_AN.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Arabe",
        2006,
        _VERSIONS_X + "#page=3",
        "https://web.archive.org/web/20070312141925id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/06_Version_ExprEcrit_AR.pdf",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie."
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
        2006,
        _VERSIONS_X + "#page=4",
        "https://web.archive.org/web/20061208142506id_/http://www.imprimerie.polytechnique.fr/EnLignes/Files/06_Version_ExprEcrit_ES.pdf",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie."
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
        2006,
        _VERSIONS_X + "#page=5",
        "https://web.archive.org/web/20061208144551id_/http://www.imprimerie.polytechnique.fr/EnLignes/Files/06_Version_ExprEcrit_IT.pdf",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie."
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
        2006,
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
        2006,
        _VERSIONS_X + "#page=7",
        "https://web.archive.org/web/20061208145026id_/http://www.imprimerie.polytechnique.fr/EnLignes/Files/06_Version_ExprEcrit_RU.pdf",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La version et l’expression écrite forment une composition. "
            "Chacune dure une heure et demie."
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
