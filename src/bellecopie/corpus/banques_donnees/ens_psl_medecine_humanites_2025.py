"""Concours Médecine-Humanités de l’ENS-PSL en 2025."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Médecine-Humanités",
        "Contraindre pour soigner ?",
        2025,
        "https://web.archive.org/web/20250814104510id_/https://medecine-humanites.ens.fr/wp-content/uploads/2025/07/sujet-Ecrit-Contraindre-pour-soigner-1.pdf",
        "https://web.archive.org/web/20250814115007id_/https://medecine-humanites.ens.fr/wp-content/uploads/2025/07/CR-jury-2025_final.pdf",
        sujet_provenance=(
            "Le jury confirme que tous les candidats ont composé sur ce dossier. Fac-similé "
            "conservé dans les archives du Web."
        ),
    ),
]
