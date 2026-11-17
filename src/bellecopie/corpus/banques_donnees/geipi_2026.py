"""Concours Geipi Polytech (post-bac, bac général), session 2026. **Lien seulement.**

Relevé du 2026-11-16 sur https://www.geipi-polytech.org/annales-du-concours-geipi-polytech/.
Livret unique « Épreuves du mardi 28 avril 2026 » de 20 pages : QCM de maths p.2-3, maths
spécialité p.4-5, physique-chimie p.6-8 (SVT, NSI et SI non repris). Le même PDF sert donc aux
trois épreuves. Aucun rapport de jury n'est publié (corrigés officiels seulement, jamais injectés).
Reproduction interdite sans autorisation écrite de l'éditeur : catalogue et lien uniquement.
"""

from ..banques import EpreuveExterne

_SUJETS = "https://www.geipi-polytech.org/wp-content/uploads/2026/04/Sujets-GP-2026.pdf"

EPREUVES = [
    EpreuveExterne("Geipi Polytech", "Lycée", matiere, 2026, _SUJETS, lien_seulement=True)
    for matiere in ("Maths QCM", "Maths spécialité", "Physique-chimie")
]
