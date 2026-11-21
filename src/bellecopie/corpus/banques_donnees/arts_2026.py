"""Sujets et rapports officiels du lot arts, session 2026."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Louis-Lumière",
        "Master Photographie",
        "Sciences",
        2026,
        "https://www.ens-louis-lumiere.fr/wp-content/uploads/2026/09/"
        "Annales-Concours-PHOTO-2026.pdf",
    ),
    EpreuveExterne(
        "ENSATT",
        "Administration du spectacle vivant",
        "Cas pratique",
        2026,
        "https://www.ensatt.fr/wp-content/uploads/2026/10/adm-2026-epreuve-4-cas-pratique-vf.pdf",
    ),
    EpreuveExterne(
        "CNSMD de Paris",
        "Parcours conjoint DE/DNSPM",
        "Commentaire de texte",
        2026,
        "https://www.conservatoiredeparis.fr/sites/default/files/Cursus/"
        "ANNALES_Pedago_DE_DNSPM_2026.pdf",
    ),
]
