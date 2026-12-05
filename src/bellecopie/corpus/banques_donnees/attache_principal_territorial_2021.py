"""Examen professionnel d'attaché principal territorial, session 2021.

Contrôle du 2026-12-05. Garde : cellule pédagogique nationale, session 2021,
40 pages. Le texte du CDG 31 et celui du CDG 69 décrivent la même mise en
situation (Admiville, culture et sport). La garde ne nomme pas le CDG.
"""

from ._attache_principal import epreuve, miroir

EPREUVES = [
    epreuve(
        2021,
        "https://www.cdg31.fr/sites/default/files/file/file/ep_attache_ppal_annales_note_2021.pdf",
        (miroir("CDG 69", "https://www.cdg-aura.fr/file/9357/download?token=5cemK1Pn"),),
    )
]
