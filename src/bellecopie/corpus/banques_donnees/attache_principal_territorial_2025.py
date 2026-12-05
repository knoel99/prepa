"""Examen professionnel d'attaché principal territorial, session 2025.

Contrôle du 2026-12-05. Garde nationale : session 2025, « ce sujet comprend
41 pages ». Le fichier en a 42, la dernière est blanche. Le PDF de Martinique
ajoute une couverture locale et reprend la même commande (open data).
La garde nationale ne nomme pas le CDG.
"""

from ._attache_principal import epreuve, miroir

EPREUVES = [
    epreuve(
        2025,
        "https://www.cdg-aura.fr/file/13008/download?token=k6sb2AK1",
        (
            miroir(
                "CDG Martinique",
                "https://www.cdg-martinique.fr/wp-content/uploads/2025/04/"
                "Attache-Ppal-2025-Note.pdf",
            ),
        ),
    )
]
