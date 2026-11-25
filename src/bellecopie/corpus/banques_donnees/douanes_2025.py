"""Sujets des douanes vérifiés, session 2025.

Lien seulement : le fichier reste sur www.economie.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Douanes",
        "Contrôleur — opérations commerciales",
        "QCM de présélection",
        2025,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "DGDDI/recrutement-par-concours/categorie-B_Bac/controleur-DGDDI-OCAG/"
        "CTL25%20-%20QCM%20CO%20Metro.pdf?v=1790693526",
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "DGDDI/recrutement-par-concours/categorie-B_Bac/controleur-DGDDI-OCAG/"
        "Rapport%20du%20jury%20OPCO%202025.pdf?v=1790693526",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Douanes",
        "Contrôleur — surveillance",
        "QCM de pré-sélection",
        2025,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "DGDDI/recrutement-par-concours/categorie-B_Bac/controleur-DGDDI-OCAG/"
        "CTL25%20-%20QCM%20SURV%20Metro.pdf?v=1791545945",
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "DGDDI/recrutement-par-concours/categorie-B_Bac/controleur-DGDDI-surveillance/"
        "Rapport%20du%20jury%20SU%202025.pdf?v=1791545945",
        lien_seulement=True,
    ),
]
