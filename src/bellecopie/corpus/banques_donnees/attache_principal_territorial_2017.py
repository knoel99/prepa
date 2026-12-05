"""Examen professionnel d'attaché principal territorial, session 2017.

Contrôle du 2026-12-05. La garde dit « sujet national », session 2017, épreuve de
rédaction d'une note, et « ce dossier contient 34 pages ». Le PDF du CDG 76 a ces
34 pages. Le CDG 31 republie le même sujet. La garde ne nomme pas le centre.
Le fichier du CDG 59 s'arrête à la consigne (2 pages) et n'est pas versé.
"""

from ._attache_principal import epreuve, miroir

EPREUVES = [
    epreuve(
        2017,
        "https://www.cdg76.fr/wp-content/uploads/2020/10/"
        "sujet-examen-professionnel-attache-principal-admissibilite.pdf",
        (
            miroir(
                "CDG 31",
                "https://www.cdg31.fr/sites/default/files/file/file/"
                "ep_attache_ppal_annales_note_2017.pdf",
            ),
        ),
    )
]
