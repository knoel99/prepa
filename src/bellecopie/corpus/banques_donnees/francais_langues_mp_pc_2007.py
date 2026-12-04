"""Français et langues des concours inter-ENS et X–ESPCI en MP et PC en 2007."""

from ..banques import DocumentComplementaire, EpreuveExterne

_CAHIER_LV1 = "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2007/sujet-ecrit-2007-mp-pc_langue_vivante_1.pdf"
_CAHIER_LE2 = "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2007/sujet-ecrit-2007-mp-pc_langue_etrangere_2.pdf"
_VERSIONS_X = "https://web.archive.org/web/20090424050957id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_Version.pdf"
_EXPRESSION_X = "https://web.archive.org/web/20090424045418id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_ExprEcrit.pdf"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Français",
        2007,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2007/sujet-ecrit-2007-mp-pc_francais.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2007/rapport-2007-pc_ecrit_francais.pdf",
        sujet_provenance=(
            "Garde 71.11PM, ENS de Paris, de Lyon et de Cachan. Composition de quatre heures. "
            "Julien Gracq, sur le pouvoir de l’imagination. Le rapport principal est celui de "
            "la filière PC."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Rapport du jury de MP",
                "https://www.ens.psl.eu/IMG/file/concours/2007/MP/mp_ecrit_francais.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Allemand (LV1)",
        2007,
        _CAHIER_LV1 + "#page=2",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2007/rapport-2007-pc_ecrit_langue_vivante_1_allemand.pdf",
        sujet_provenance=(
            "Garde 71.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 2. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Anglais (LV1)",
        2007,
        _CAHIER_LV1 + "#page=3",
        None,
        sujet_provenance=(
            "Garde 71.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 3. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Espagnol (LV1)",
        2007,
        _CAHIER_LV1 + "#page=4",
        None,
        sujet_provenance=(
            "Garde 71.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 4. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Italien (LV1)",
        2007,
        _CAHIER_LV1 + "#page=5",
        None,
        sujet_provenance=(
            "Garde 71.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 5. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Russe (LV1)",
        2007,
        _CAHIER_LV1 + "#page=6",
        None,
        sujet_provenance=(
            "Garde 71.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 6. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Allemand (LE2)",
        2007,
        _CAHIER_LE2 + "#page=2",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2007/rapport-2007-pc_ecri_langue_etrangere_2_allemand.pdf",
        sujet_provenance=(
            "Garde 71.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 2. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Anglais (LE2)",
        2007,
        _CAHIER_LE2 + "#page=3",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2007/rapport-2007-pc_ecrit_langue_etrangere_2_anglais.pdf",
        sujet_provenance=(
            "Garde 71.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 3. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Arabe (LE2)",
        2007,
        _CAHIER_LE2 + "#page=4",
        None,
        sujet_provenance=(
            "Garde 71.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 4. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Chinois (LE2)",
        2007,
        _CAHIER_LE2 + "#page=5",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2007/rapport-2007-pc_ecrit_langue_etrangere_2_chinois.pdf",
        sujet_provenance=(
            "Garde 71.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 5. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Espagnol (LE2)",
        2007,
        _CAHIER_LE2 + "#page=6",
        None,
        sujet_provenance=(
            "Garde 71.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 6. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Italien (LE2)",
        2007,
        _CAHIER_LE2 + "#page=7",
        None,
        sujet_provenance=(
            "Garde 71.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 7. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Japonais (LE2)",
        2007,
        _CAHIER_LE2 + "#page=8",
        None,
        sujet_provenance=(
            "Garde 71.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 8. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Portugais (LE2)",
        2007,
        _CAHIER_LE2 + "#page=9",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2007/rapport-2007-pc_ecrit_langue_etrangere_2_portugais.pdf",
        sujet_provenance=(
            "Garde 71.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 9. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Russe (LE2)",
        2007,
        _CAHIER_LE2 + "#page=10",
        None,
        sujet_provenance=(
            "Garde 71.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 10. L’épreuve dure deux heures. Le rapport écrit correspondant reste "
            "à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Grec ancien (LE2)",
        2007,
        _CAHIER_LE2 + "#page=11",
        "https://www.ens.psl.eu/IMG/file/concours/2007/MP/mp_ecrit_grec.pdf",
        sujet_provenance=(
            "Garde 71.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 11. L’épreuve dure deux heures. Lysias, Contre Philon, § 31–32, « Un "
            "mauvais citoyen ». Le rapport principal est celui de la filière MP."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Latin (LE2)",
        2007,
        _CAHIER_LE2 + "#page=12",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2007/rapport-2007-pc_ecrit_langue_etrangere_2_latin.pdf",
        sujet_provenance=(
            "Garde 71.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 12. L’épreuve dure deux heures. César, « Les Gaulois décident de "
            "défendre Avaricum »."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Français",
        2007,
        "https://web.archive.org/web/20090424050904id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_ComposFranc.pdf",
        "https://web.archive.org/web/20090424045408id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_Compos_Francais_MP_PC_Rap.pdf",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Copie archivée du site de "
            "l’imprimerie de l’X. La garde nomme les deux écoles et les filières MP et PC. "
            "Jean Starobinski, L’Œil vivant II, La Relation critique."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Allemand",
        2007,
        _VERSIONS_X + "#page=1",
        "https://web.archive.org/web/20090424045533id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_compos_Allemand_MP_PC_Rap.pdf",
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
                "https://web.archive.org/web/20090424045539id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_compos_Allemand_expressionecrite_MP_PC_Rap.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Anglais",
        2007,
        _VERSIONS_X + "#page=2",
        "https://web.archive.org/web/20090424045355id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_Compos_Anglais_MP_PC_rap.pdf",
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
                "https://web.archive.org/web/20090424045349id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_Compos_Anglais_Exp_MP_PC_Rap.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Arabe",
        2007,
        _VERSIONS_X + "#page=3",
        "https://web.archive.org/web/20090424084421id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_Compos_Arabe_MP_PC_Rap2.pdf",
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
        2007,
        _VERSIONS_X + "#page=4",
        "https://web.archive.org/web/20090424084537id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_Compos_Espagnol_MP_PC_Rap.pdf",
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
        2007,
        _VERSIONS_X + "#page=5",
        "https://web.archive.org/web/20090424084426id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_Compos_Italien_MP_PC_Rap.pdf",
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
        2007,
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
        2007,
        _VERSIONS_X + "#page=7",
        "https://web.archive.org/web/20090424084544id_/http://www.imprimerie.polytechnique.fr:80/EnLignes/Files/07_Compos_Russe_MP_PC_Rap.pdf",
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
