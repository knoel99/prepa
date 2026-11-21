"""Cinq épreuves écrites des écoles d’arts, contrôlées sur les PDF des écoles.

ENS Louis-Lumière : sciences, phase 2, pages PDF 16–21 des annales de photographie.
Le corrigé officiel distinct est référencé dans la notice du corrigé pédagogique.
La Fémis : l’énoncé de réalisation figure aux pages 7–8 du bilan 2025. Ce bilan
regroupe plusieurs concours et ne constitue pas un rapport pédagogique de l’épreuve.
ENSATT : le cas pratique est un sujet autonome. Aucun rapport n’est associé.
Paris : deux textes au choix dans le concours d’entrée en pédagogie DE/DNSPM.
Lyon : commentaire d’André Giordan, pages PDF 12–14 des annales 2004–2024,
concours d’entrée 2018 en formation de professeurs de danse.
"""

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
        "La Fémis",
        "Concours général",
        "Épreuve écrite de réalisation",
        2025,
        "https://www.femis.fr/IMG/pdf/bilan_concours_2025.pdf",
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
    EpreuveExterne(
        "CNSMD de Lyon",
        "CA de professeur de danse",
        "Commentaire de texte",
        2018,
        "https://cnsmd-lyon.fr/wp-content/uploads/2025/04/"
        "ANNALES-EPREUVES-ECRITES-CAD-2004-2024.pdf",
    ),
]
