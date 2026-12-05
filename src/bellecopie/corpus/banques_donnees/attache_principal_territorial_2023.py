"""Examen professionnel d'attaché principal territorial, session 2023.

Contrôle du 2026-12-05. Garde nationale : session 2023, 40 pages, budget vert.
Le PDF de Martinique ajoute une couverture locale et reprend la même commande.
La garde nationale ne nomme pas le CDG.
"""

from ._attache_principal import epreuve, miroir

EPREUVES = [
    epreuve(
        2023,
        "https://www.cdg-aura.fr/file/11355/download?token=H8HJac3_",
        (
            miroir(
                "CDG Martinique",
                "https://www.cdg-martinique.fr/wp-content/uploads/2025/04/"
                "Exam-Pro-Attache-Principal-2023.pdf",
            ),
        ),
    )
]
