"""Archives publiques du concours INSP, session 2024."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "INSP",
        "Externe",
        "Question contemporaine",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_ce_2024_question_contemporaine_light.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-externe/concours-externe-2024/ce_2024_meilleure_copie_question_contemporaine.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Externe",
        "Économie",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_ce_2024_economie_light_1.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-externe/concours-externe-2024/ce_2024_meilleure_copie_note_operationnelle_en_economie.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Externe",
        "Droit public",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_ce_2024_droit_public_light_1.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-externe/concours-externe-2024/ce_2024_meilleure_copie_note_operationnelle_en_droit_public.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Externe",
        "Questions à réponses courtes",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_ce_2024_questions_a_reponses_courtes_light_1.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-externe/concours-externe-2024/ce_2024_meilleure_copie_questions_a_reponses_courtes.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Externe",
        "Cas pratique",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_ce_2024_cas_pratique_light_1.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-externe/concours-externe-2024/ce_2024_meilleure_copie_cas_pratique.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Docteurs",
        "Note d’analyse et de propositions",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_docteurs_2024_epreuve_ecrite_light_1.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-docteurs/cd_2024_meilleure_copie_note_d_analyse_et_de_propositions.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Interne",
        "Question contemporaine",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_ci_2024_question_contemporaine_light.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-interne/concours-interne-2024/ci_2024_meilleure_copie_question_contemporaine.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Interne",
        "Économie",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_ci_2024_economie_light.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-interne/concours-interne-2024/ci_2024_meilleure_copie_note_operationnelle_en_economie.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Interne",
        "Droit public",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_ci_2024_droit_public_light.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-interne/concours-interne-2024/ci_2024_meilleure_copie_note_operationnelle_en_droit_public.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Interne",
        "Questions à réponses courtes",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_ci_2024_questions_a_reponses_courtes_light.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-interne/concours-interne-2024/ci_2024_meilleure_copie_questions_a_reponses_courtes.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Interne",
        "Cas pratique",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_ci_2024_cas_pratique_light.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-interne/concours-interne-2024/ci_2024_meilleure_copie_cas_pratique.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Troisième concours",
        "Question contemporaine",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_tc_2024_question_contemporaine_light.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
    ),
    EpreuveExterne(
        "INSP",
        "Troisième concours",
        "Économie",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_tc_2024_economie_light.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/troisieme-concours/troisieme-concours-2024/tc_2024_meilleure_copie_note_operationnelle_en_economie.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Troisième concours",
        "Droit public",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_tc_2024_droit_public_light.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/troisieme-concours/troisieme-concours-2024/tc_2024_meilleure_copie_note_operationnelle_en_droit_public.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Troisième concours",
        "Questions à réponses courtes",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_tc_2024_questions_a_reponses_courtes_light.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/troisieme-concours/troisieme-concours-2024/tc_2024_meilleure_copie_questions_a_reponses_courtes.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "INSP",
        "Troisième concours",
        "Cas pratique",
        2024,
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/sujet_tc_2024_cas_pratique_light.pdf",
        "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-copies-rapports/rapport_du_president_des_jurys_2024.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/troisieme-concours/troisieme-concours-2024/tc_2024_meilleure_copie_cas_pratique.pdf",
            ),
        ),
    ),
]
