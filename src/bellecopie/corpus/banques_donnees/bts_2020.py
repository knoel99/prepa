"""Sujets de BTS STI vérifiés, session 2020.

Lien seulement : le fichier reste sur sti.eduscol.education.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BTS",
        "CIM",
        "e4 bts cim septembre — 2020 corrige 1",
        2020,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/12491/12491-12491-bts-cim-e4-2020-corrige-1.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e4 bts cim septembre — e4 2020 sujet",
        2020,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/12491/12491-bts-cim-e4-2020-sujet.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim septembre",
        2020,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/12480/12480-sujet-e51-septembre-2020.zip",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "Environnement nucléaire",
        "sous e41 bts environnement nucleaire juin",
        2020,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/12770/12770-bts20-ene4mod-u41-corrige.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "Environnement nucléaire",
        "sous e42 bts environnement nucleaire juin 0 — ene4jct u42 sujet",
        2020,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/12771/12771-bts20-ene4jct-u42-sujet.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "Environnement nucléaire",
        "sous e42 bts environnement nucleaire juin 0 — ene4mod u41 corrige",
        2020,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/12771/12771-bts20-ene4mod-u41-corrige.pdf",
        lien_seulement=True,
    ),
]
