"""Sujets des douanes vérifiés, session 2022.

Lien seulement : le fichier reste sur www.economie.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Douanes",
        "Contrôleur — opérations commerciales",
        "QCM de présélection",
        2022,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "2022%20-%20QCM%20-%20OPCO%20zone%201%202.pdf?v=1732196287",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Douanes",
        "Contrôleur — opérations commerciales",
        "épreuve écrite n°1",
        2022,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "2022%20-%20CTL%20EXT%20CO%20METRO%20EP1.pdf?v=1732196287",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Douanes",
        "Contrôleur — opérations commerciales",
        "épreuve écrite n°2",
        2022,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "2022%20-%20CTL%20EXT%20CO%20%20METRO%20EP2.pdf?v=1732196287",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Douanes",
        "Contrôleur — surveillance",
        "QCM de pré-sélection",
        2022,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "2022%20-%20QCM%20-%20SURV%20zone%201%202.pdf?v=1732197078",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Douanes",
        "Contrôleur — surveillance",
        "épreuve écrite n°1",
        2022,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "2022%20-%20CTL%20EXT%20SU%20EP1.pdf?v=1732197078",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Douanes",
        "Contrôleur — surveillance",
        "épreuve écrite n°2",
        2022,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/"
        "2022%20-%20CTL%20EXT%20SU%20EP2.pdf?v=1732197078",
        lien_seulement=True,
    ),
]
