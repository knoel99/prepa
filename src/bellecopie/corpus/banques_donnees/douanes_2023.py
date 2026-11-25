"""Sujets des douanes vérifiés, session 2023.

Lien seulement : le fichier reste sur www.economie.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Douanes",
        "Contrôleur — opérations commerciales",
        "QCM de présélection",
        2023,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "CTL%202023%20-%20QCM%20AGCO%20METRO.pdf?v=1732196287",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Douanes",
        "Contrôleur — surveillance",
        "QCM de pré-sélection",
        2023,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "CTL%202023%20-%20QCM%20SU%20METRO.pdf?v=1732197078",
        lien_seulement=True,
    ),
]
