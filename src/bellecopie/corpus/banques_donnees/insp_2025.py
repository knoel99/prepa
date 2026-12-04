"""INSP (ex-ENA), concours externe de la voie générale, session 2025 : épreuves d'admissibilité.

Relevé du 2026-11-17 sur le site de l'INSP (« Sujets, meilleures copies et rapports des jurys »,
voie générale, « Concours externe et concours externe "Talents" », sujets 2025). Pages de garde
lues : « Concours d'entrée 2025 / Voie générale / Concours externe / <n>e épreuve d'admissibilité ».
Les sujets sont aussi ceux du 2e concours externe « Talents » (QRC : sujet du seul externe).
Le rapport de la présidente des jurys (143 pages, voie générale et Orient, daté du 25/09/2025)
est commun ; pages de chaque épreuve : question contemporaine 11-19, économie 20-29, droit public
30-38, questions à réponses courtes 39-61, cas pratique 62-73 (à découper avant injection,
plafond de 100 pages).
"""

from ..banques import DocumentComplementaire, EpreuveExterne

_SUJETS = (
    "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/"
    "sujets-copies-rapports/Sujets%202025/Voie%20g%C3%A9n%C3%A9rale/"
)
_RAPPORT = (
    "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/"
    "sujets-copies-rapports/rapport_de_la_presidente_des_jurys_de_concours_insp_2025.pdf"
)

_MEILLEURES_COPIES = {
    "Question contemporaine": "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-externe/concours-externe-2025/ce_2025_question_contemporaine.pdf",
    "Économie": "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-externe/concours-externe-2025/ce_2025_economie.pdf",
    "Droit public": "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-externe/concours-externe-2025/ce_2025_droit_public.pdf",
    "Questions à réponses courtes": "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-externe/concours-externe-2025/ce_2025_questions_a_reponse_courte.pdf",
    "Cas pratique": "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/concours-externe/concours-externe-2025/ce_2025_cas_pratique.pdf",
}

EPREUVES = [
    EpreuveExterne(
        "INSP",
        "Externe",
        matiere,
        2025,
        f"{_SUJETS}{fichier}.pdf",
        _RAPPORT,
        documents_complementaires=(
            DocumentComplementaire("sujet", "Meilleure copie publiée", _MEILLEURES_COPIES[matiere]),
        )
        if matiere in _MEILLEURES_COPIES
        else (),
    )
    for matiere, fichier in (
        ("Question contemporaine", "1_2025_ce_ce_talents_question_contemporaine"),
        ("Économie", "2_2025_ce_ce_talents_question_economie"),
        ("Droit public", "3_2025_ce_ce_talents_droit_public"),
        ("Questions à réponses courtes", "4_2025_ce_qrc"),
        ("Cas pratique", "5_2025_ce_ce_talents_cas_pratique"),
    )
]
