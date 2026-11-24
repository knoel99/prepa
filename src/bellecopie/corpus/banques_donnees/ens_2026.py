"""Épreuves écrites des ENS, session 2026."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/sites/default/files"
EPREUVES = [
    EpreuveExterne("ENS", "BCPST", "Français", 2026, f"{_PSL}/261239_bcpst_francais_2026.pdf")
]

# Le livret commun propose trois dossiers de synthèse. Les ancres suivent la
# pagination du PDF (couverture comprise). Le jury n’est pas lié sur l’index.
for langue, page in (("Allemand", 2), ("Anglais", 6), ("Espagnol", 10)):
    EPREUVES.append(
        EpreuveExterne(
            "ENS", "BCPST", langue, 2026, f"{_PSL}/261243_bcpst_lve_2026.pdf#page={page}"
        )
    )

EPREUVES += [
    ecrit_pc(
        2026,
        "Physique-chimie",
        "https://generation-prepa.com/wp-content/uploads/2026/04/PhysiqueChimie2026-PC-concours-X-ENS.pdf",
        provenance="Fac-similé du sujet diffusé par Génération Prépa (CPGE Paradise)",
    ),
]
