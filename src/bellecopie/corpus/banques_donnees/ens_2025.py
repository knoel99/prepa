"""Épreuves écrites des ENS, session 2025."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    # L’index MP/MPI lie le rapport C mais ne donne pas le PDF du sujet. Le scan
    # de neuf pages reproduit la garde et les formules imprimées.
    EpreuveExterne(
        "ENS",
        "MP-MPI",
        "Maths C",
        2025,
        "https://cpge-paradise.com/Concours2025/XENS/MP/MathC2025.pdf",
        f"{_BANQUE}/2025/11/Rapport_ECRIT_Maths_C_2025.pdf",
        sujet_provenance="Fac-similé du sujet publié par CPGE Paradise",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2025,
        f"{_PSL}/2025.mathsd.pdf",
        f"{_BANQUE}/2025/11/Rapport_ECRIT_Maths_D_2025.pdf",
    ),
]

EPREUVES += [
    ecrit_pc(
        2025,
        "Chimie B",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/enonces.pdf/2025/PC_CHIMIE_ENS_1_2025.enonce.pdf",
        "2025/11/Rapport_jury_Ecrit_Chimie_B_U_PC_2025.pdf",
        provenance="Sujet reproduit par Doc-Solus",
    ),
    ecrit_pc(
        2025,
        "Physique C",
        "https://www.ens.psl.eu/sites/default/files/sujet_physique_c_2025_1.pdf",
        "https://www.ens.psl.eu/sites/default/files/rapport_jury_ecrit_physique_pc_2025.pdf",
    ),
    ecrit_pc(
        2025,
        "Physique-chimie",
        "2025/05/25_pc_suj_phychi_ls.pdf",
        "2025/06/25_pc_rap_phychi_ls.pdf",
    ),
]
