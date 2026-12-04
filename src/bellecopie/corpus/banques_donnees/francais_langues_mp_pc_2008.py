"""Français et langues des concours inter-ENS et X–ESPCI en MP et PC en 2008."""

from ..banques import DocumentComplementaire, EpreuveExterne

_CAHIER_LV1 = "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2008/sujet-ecrit-2008_mppc_sujet_langue_vivante_1.pdf"
_CAHIER_LE2 = "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2008/sujet-ecrit-2008_mp-pc_sujet_langue_etrangere_2.pdf"
_LANGUES_X = (
    "https://www.alloschool.com/assets/documents/course-286/x-ens-mp-pc-2008-langues-vivantes.pdf"
)

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Français",
        2008,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2008/sujet-ecrit-2008_mp-pc_sujet_francais.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2008/rapport-2008-pc_ecrit_francais.pdf",
        sujet_provenance=(
            "Garde 80.11PM, ENS de Paris, de Lyon et de Cachan. Composition de quatre heures. "
            "Paul Ricœur, Histoire et vérité. Le rapport principal est celui de la filière PC."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Rapport du jury de MP",
                "https://www.ens.psl.eu/IMG/file/concours/2008/INFO/mp_ecrit_francais.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Allemand (LV1)",
        2008,
        _CAHIER_LV1 + "#page=2",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2008/rapport-2008-pc_ecrit_langue_vivante_1_allemand.pdf",
        sujet_provenance=(
            "Garde 80.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 2. L’épreuve dure deux heures. Le rapport principal est celui "
            "de la filière PC."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Rapport du jury de MP",
                "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/rapport-de-jury-session-2008/rapport-2008-mp_ecrit_langue_vivante_1_allemand.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Anglais (LV1)",
        2008,
        _CAHIER_LV1 + "#page=3",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2008/rapport-2008-pc_ecrit_langue_vivante_1_anglais.pdf",
        sujet_provenance=(
            "Garde 80.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 3. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Espagnol (LV1)",
        2008,
        _CAHIER_LV1 + "#page=4",
        None,
        sujet_provenance=(
            "Garde 80.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 4. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Italien (LV1)",
        2008,
        _CAHIER_LV1 + "#page=5",
        None,
        sujet_provenance=(
            "Garde 80.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 5. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Russe (LV1)",
        2008,
        _CAHIER_LV1 + "#page=6",
        None,
        sujet_provenance=(
            "Garde 80.12PM, ENS de Paris, de Lyon et de Cachan. La garde désigne les écoles et "
            "annonce l’option p. 6. L’épreuve dure deux heures. Le rapport écrit correspondant "
            "reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Allemand (LE2)",
        2008,
        _CAHIER_LE2 + "#page=2",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2008/rapport-2008-pc_ecrit_langue_etrangere_2_allemand.pdf",
        sujet_provenance=(
            "Garde 80.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 2. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Anglais (LE2)",
        2008,
        _CAHIER_LE2 + "#page=3",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2008/rapport-2008-pc_ecrit_langue_etrangere_2_anglais.pdf",
        sujet_provenance=(
            "Garde 80.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 3. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Arabe (LE2)",
        2008,
        _CAHIER_LE2 + "#page=4",
        None,
        sujet_provenance=(
            "Garde 80.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 4. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Chinois (LE2)",
        2008,
        _CAHIER_LE2 + "#page=5",
        "https://www.ens.psl.eu/IMG/file/concours/2008/MP/mp_ecrit_chinois_le2.pdf",
        sujet_provenance=(
            "Garde 80.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 5. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Espagnol (LE2)",
        2008,
        _CAHIER_LE2 + "#page=6",
        None,
        sujet_provenance=(
            "Garde 80.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 6. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Italien (LE2)",
        2008,
        _CAHIER_LE2 + "#page=7",
        None,
        sujet_provenance=(
            "Garde 80.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 7. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Japonais (LE2)",
        2008,
        _CAHIER_LE2 + "#page=8",
        None,
        sujet_provenance=(
            "Garde 80.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 8. L’épreuve dure deux heures. Le rapport écrit correspondant reste à "
            "retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Portugais (LE2)",
        2008,
        _CAHIER_LE2 + "#page=9",
        "https://www.ens.psl.eu/IMG/file/concours/2008/MP/mp_ecrit_portugais_le2.pdf",
        sujet_provenance=(
            "Garde 80.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 9. L’épreuve dure deux heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Russe (LE2)",
        2008,
        _CAHIER_LE2 + "#page=10",
        None,
        sujet_provenance=(
            "Garde 80.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 10. L’épreuve dure deux heures. Le rapport écrit correspondant reste "
            "à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Grec ancien (LE2)",
        2008,
        _CAHIER_LE2 + "#page=11",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2008/rapport-2008-pc_ecrit_langue_etrangere_2_grec_ancien.pdf",
        sujet_provenance=(
            "Garde 80.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 11. L’épreuve dure deux heures. Isocrate, Éloge d’Hélène, § 41–43, « "
            "Le jugement de Pâris »."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Latin (LE2)",
        2008,
        _CAHIER_LE2 + "#page=12",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2008/rapport-2008-pc_ecrit_langue_etrangere_2_latin.pdf",
        sujet_provenance=(
            "Garde 80.10PM, ENS de Paris et de Cachan. La garde désigne les écoles et annonce "
            "l’option p. 12. L’épreuve dure deux heures. Pline le Jeune, « Meurtre de Larcius "
            "Macédon »."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Français",
        2008,
        "https://upls.fr/wp-content/uploads/2011/04/2008_mp-pc_sujet_ecrit_francais.pdf",
        "https://web.archive.org/web/20090425190952id_/http://gargantua.polytechnique.fr:80/siatel-web/linkto/?objectId=DOCF0009000003C400000000000004B100000000",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Fac-similé conservé par l’UPLS. "
            "La garde nomme les deux écoles et les filières MP et PC. Paul Veyne, Comment on "
            "écrit l’histoire."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Allemand",
        2008,
        _LANGUES_X + "#page=3",
        "https://web.archive.org/web/20090416235949id_/http://gargantua.polytechnique.fr:80/siatel-web/linkto/?objectId=DOCF0009000003C600000000000004B700000000",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Fac-similé conservé par "
            "AlloSchool. La version et l’expression écrite forment une composition. Chacune "
            "dure une heure et demie."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en allemand",
                _LANGUES_X + "#page=1",
            ),
            DocumentComplementaire(
                "rapport",
                "Rapport sur l’expression écrite",
                "https://web.archive.org/web/20090416235954id_/http://gargantua.polytechnique.fr:80/siatel-web/linkto/?objectId=DOCF0009000003C600000000000004C300000000",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Anglais",
        2008,
        _LANGUES_X + "#page=4",
        "https://web.archive.org/web/20090428220503id_/http://gargantua.polytechnique.fr:80/siatel-web/linkto/?objectId=DOCF0009000003C600000000000004C900000000",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Fac-similé conservé par "
            "AlloSchool. La version et l’expression écrite forment une composition. Chacune "
            "dure une heure et demie."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en anglais",
                _LANGUES_X + "#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Arabe",
        2008,
        _LANGUES_X + "#page=5",
        None,
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Fac-similé conservé par "
            "AlloSchool. La version et l’expression écrite forment une composition. Chacune "
            "dure une heure et demie. Le rapport écrit correspondant reste à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en arabe",
                _LANGUES_X + "#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Espagnol",
        2008,
        _LANGUES_X + "#page=6",
        "https://web.archive.org/web/20090415233110id_/http://gargantua.polytechnique.fr:80/siatel-web/linkto/?objectId=DOCF0009000003C600000000000004B900000000",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Fac-similé conservé par "
            "AlloSchool. La version et l’expression écrite forment une composition. Chacune "
            "dure une heure et demie."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en espagnol",
                _LANGUES_X + "#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Italien",
        2008,
        _LANGUES_X + "#page=7",
        "https://web.archive.org/web/20090415233018id_/http://gargantua.polytechnique.fr:80/siatel-web/linkto/?objectId=DOCF0009000003C600000000000004B800000000",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Fac-similé conservé par "
            "AlloSchool. La version et l’expression écrite forment une composition. Chacune "
            "dure une heure et demie."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en italien",
                _LANGUES_X + "#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Portugais",
        2008,
        _LANGUES_X + "#page=8",
        None,
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Fac-similé conservé par "
            "AlloSchool. La version et l’expression écrite forment une composition. Chacune "
            "dure une heure et demie. Le rapport écrit correspondant reste à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en portugais",
                _LANGUES_X + "#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Russe",
        2008,
        _LANGUES_X + "#page=9",
        "https://web.archive.org/web/20090415233115id_/http://gargantua.polytechnique.fr:80/siatel-web/linkto/?objectId=DOCF0009000003C600000000000004CA00000000",
        sujet_provenance=(
            "Admission à l’X en MP et PC et à l’ESPCI en PC. Fac-similé conservé par "
            "AlloSchool. La version et l’expression écrite forment une composition. Chacune "
            "dure une heure et demie."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en russe",
                _LANGUES_X + "#page=1",
            ),
        ),
    ),
]
