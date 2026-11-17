"""INSP (ex-ENA), concours externe de la voie générale, session 2026 : épreuves d'admissibilité.

Relevé du 2026-11-16 sur le site de l'INSP (« Sujets, meilleures copies et rapports des jurys »,
voie générale). Pages de garde lues : « Concours d'entrée 2026 / Voie générale / Concours externe /
<n>e épreuve d'admissibilité ». Les sujets sont aussi ceux du 2e concours externe « Talents ».
Le rapport du président des jurys (163 pages, voie générale et Orient) est commun ; pages de
chaque épreuve : question contemporaine 15-26, économie 27-38, droit public 39-48, questions à
réponses courtes 49-73, cas pratique 74-87 (à découper avant injection, plafond de 100 pages).
Le sujet de la question contemporaine tient en une page d'images (énoncé seul).
"""

from ..banques import EpreuveExterne

_SUJETS = (
    "https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/"
    "sujets-2026/voie-generale/voie_generale_concours_externe_2026_"
)
_RAPPORT = (
    "https://www.insp.gouv.fr/files/files/actualites/2026-10/Rapport%20du%20jury/"
    "rapport_president_des_jurys_de_concours_insp_2026.pdf"
)

EPREUVES = [
    EpreuveExterne("INSP", "Externe", matiere, 2026, f"{_SUJETS}{fichier}.pdf", _RAPPORT)
    for matiere, fichier in (
        ("Question contemporaine", "question_contemporaine"),  # note de réflexion
        ("Économie", "economie"),  # note opérationnelle sur dossier
        ("Droit public", "droit_public"),  # note opérationnelle sur dossier
        ("Questions à réponses courtes", "questions_a_reponses_courtes"),
        ("Cas pratique", "cas_pratique"),
    )
]
