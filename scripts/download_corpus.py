#!/usr/bin/env python3
"""Télécharge (ou vérifie) tous les PDF du corpus (sujets, rapports, programmes).

Usage :
    python scripts/download_corpus.py              # télécharge les URLs connues
    python scripts/download_corpus.py --dry-run    # affiche sans télécharger
    python scripts/download_corpus.py --status     # inventaire local uniquement
    python scripts/download_corpus.py --force      # re-télécharge même si présent
    python scripts/download_corpus.py --only programmes   # filtre par préfixe de chemin
    python scripts/download_corpus.py --only rapports-jury

Pour ajouter un PDF : renseigner son URL dans le dictionnaire CORPUS ci-dessous.
Laisser la chaîne vide si l'URL n'est pas encore connue.
"""

from __future__ import annotations
import argparse
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# ---------------------------------------------------------------------------
# Manifeste — renseigner l'URL face à chaque destination.
# Format : "chemin/relatif/depuis/racine.pdf": "https://...",
# ---------------------------------------------------------------------------
CORPUS: dict[str, str] = {

    # ── X Maths A (XLSR/XLCR — épreuve commune X+ENS) ─────────────────────
    # 2010 : nommé M1 (ancien code) ; 2011-2021 : MA ; 2022+ : XLSR
    # Rapports 2010-2016 : banques-ecoles.fr (source officielle banque MP)
    "rapports-jury/x-ens_mp_maths_2010/2010_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2010_MP_M1_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2010/2010_MP_RAPPORT_MATHS_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-ecrit-maths1.pdf",
    "rapports-jury/x-ens_mp_maths_2011/2011_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2011_MP_MA_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2011/2011_MP_RAPPORT_MATHS_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2011/PC/rap_ecrit_maths_c_ulc_mp2011.pdf",
    "rapports-jury/x-ens_mp_maths_2012/2012_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2012_MP_MA_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2012/2012_MP_RAPPORT_MATHS_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/rap_ecrit_mathC_ulc_mpi2012%5B1%5D.pdf",
    "rapports-jury/x-ens_mp_maths_2013/2013_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2013_MP_MA_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2013/2013_MP_RAPPORT_MATHS_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mpi_rap_emathc.pdf",
    "rapports-jury/x-ens_mp_maths_2014/2014_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2014_MP_MA_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2014/2014_MP_RAPPORT_MATHS_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_mp_rap_ecrit_mathC.pdf",
    "rapports-jury/x-ens_mp_maths_2015/2015_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2015_MP_MA_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2015/2015_MP_RAPPORT_MATHS_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2015/MPI/rapports/15_mp_rap_emathc.pdf",
    "rapports-jury/x-ens_mp_maths_2016/2016_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2016_MP_MA_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2016/2016_MP_RAPPORT_MATHS_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2016/rapports/mpi-i/16_mp_rap_math_c.pdf",
    "rapports-jury/x-ens_mp_maths_2017/2017_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2017_MP_MA_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2017/2017_MP_RAPPORT_MATHS_A_X.pdf": "https://www.ens.psl.eu/sites/default/files/17_MP_rap_eMathC.pdf",
    "rapports-jury/x-ens_mp_maths_2018/2018_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2018_MP_MA_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2018/2018_MP_RAPPORT_MATHS_A_X.pdf": "https://www.ens.psl.eu/sites/default/files/18_mp_rap_emathc.pdf",
    "rapports-jury/x-ens_mp_maths_2019/2019_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2019_MP_MA_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2019/2019_MP_RAPPORT_MATHS_A_X.pdf": "",
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_SUJET_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20SUJET%20ECRIT%20MATHEMATIQUES%20A%20%28XLCR%29.pdf",
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20RAPPORT%20ECRIT%20MATHEMATIQUES%20A%20%28XLCR%29.pdf",
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2021_MP_MA_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20RAPPORT%20ECRIT%20MATHEMATIQUES%20A%20%28XLCR%29.pdf",
    "rapports-jury/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20SUJET%20DE%20MATHS%20A%20%28XLSR%29.pdf",
    "rapports-jury/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20RAPPORT%20ECRIT%20MATHS%20A%20%28XLSR%29.pdf",
    "rapports-jury/x-ens_mp_maths_2023/2023_MP-MPI_SUJET_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20SUJET%20DE%20MATHEMATIQUES%20A%20%28XLSR%29.pdf",
    "rapports-jury/x-ens_mp_maths_2023/2023_MP-MPI_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20RAPPORT%20ECRIT%20MATHEMATIQUES%20A%20%28XLSR%29.pdf",
    "rapports-jury/x-ens_mp_maths_2024/2024_MP-MPI_SUJET_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP-MPI%20SUJET%20MATHS%20A%20%28XLSR%29.pdf",
    "rapports-jury/x-ens_mp_maths_2024/2024_MP-MPI_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP-MPI%20RAPPORT%20ECRIT%20MATHEMATIQUES%20A%20%28XLSR%29.pdf",

    # ── X Maths B (X uniquement) ───────────────────────────────────────────
    # 2010 : nommé M2 (ancien code) ; 2011+ : MB
    "rapports-jury/x-ens_mp_maths_2010/2010_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2010_MP_M2_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2010/2010_MP_RAPPORT_MATHS_B_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-ecrit-maths2.pdf",
    "rapports-jury/x-ens_mp_maths_2011/2011_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2011_MP_MB_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2011/2011_MP_RAPPORT_MATHS_B_X.pdf": "",
    "rapports-jury/x-ens_mp_maths_2012/2012_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2012_MP_MB_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2012/2012_MP_RAPPORT_MATHS_B_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/rap_ecrit_mathD_u_mpi2012.pdf",
    "rapports-jury/x-ens_mp_maths_2013/2013_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2013_MP_MB_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2013/2013_MP_RAPPORT_MATHS_B_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mpi_rap_emathd.pdf",
    "rapports-jury/x-ens_mp_maths_2014/2014_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2014_MP_MB_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2014/2014_MP_RAPPORT_MATHS_B_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_mp_rap_ecrit_mathD.pdf",
    "rapports-jury/x-ens_mp_maths_2015/2015_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2015_MP_MB_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2015/2015_MP_RAPPORT_MATHS_B_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2015/MPI/rapports/15_mp_rap_emathd.pdf",
    "rapports-jury/x-ens_mp_maths_2016/2016_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2016_MP_MB_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2016/2016_MP_RAPPORT_MATHS_B_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2016/rapports/mpi-i/16_mp_rap_emath_d.pdf",
    "rapports-jury/x-ens_mp_maths_2017/2017_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2017_MP_MB_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2017/2017_MP_RAPPORT_MATHS_B_X.pdf": "https://www.ens.psl.eu/sites/default/files/17_MP_rap_eMathD.pdf",
    "rapports-jury/x-ens_mp_maths_2018/2018_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2018_MP_MB_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2018/2018_MP_RAPPORT_MATHS_B_X.pdf": "https://www.ens.psl.eu/sites/default/files/18_mp_rap_emathd.pdf",
    "rapports-jury/x-ens_mp_maths_2019/2019_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2019_MP_MB_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2019/2019_MP_RAPPORT_MATHS_B_X.pdf": "",
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_SUJET_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20SUJET%20ECRIT%20MATHEMATIQUES%20B%20%28X%29.pdf",
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20RAPPORT%20ECRIT%20MATHEMATIQUES%20B%20%28X%29.pdf",
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2021_MP_MB_enonce.pdf",
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20RAPPORT%20ECRIT%20MATHEMATIQUES%20B%20%28X%29.pdf",
    "rapports-jury/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20SUJET%20ECRIT%20DE%20MATHS%20B%20%28X%29.pdf",
    "rapports-jury/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20RAPPORT%20ECRIT%20MATHS%20B%20%28X%29.pdf",
    "rapports-jury/x-ens_mp_maths_2023/2023_MP-MPI_SUJET_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20SUJET%20DE%20MATHEMATIQUES%20B%20%28X%29.pdf",
    "rapports-jury/x-ens_mp_maths_2023/2023_MP-MPI_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20RAPPORT%20ECRIT%20MATHEMATIQUES%20B%20%28X%29.pdf",
    "rapports-jury/x-ens_mp_maths_2024/2024_MP-MPI_SUJET_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP-MPI%20SUJET%20MATHS%20B%20%28X%29_0.pdf",
    "rapports-jury/x-ens_mp_maths_2024/2024_MP-MPI_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP%2C%20MPI%20RAPPORT%20ECRIT%20DE%20MATHS%20B%20%28X%29.pdf",

    # ── X Physique (XULSR/XULCR — épreuve commune X+ENS) ──────────────────
    # 2010-2018 : sujets+rapports ens.psl.eu (sauf 2011 sujet alloschool, 2018 sujet alloschool)
    # rapports manquants : 2010, 2011, 2014 (introuvables)
    "rapports-jury/x_mp_physique/2010_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-sujet-physique.pdf",
    "rapports-jury/x_mp_physique/2010_MP_RAPPORT_PHYSIQUE_X.pdf": "",
    "rapports-jury/x_mp_physique/2011_MP_SUJET_PHYSIQUE_X.pdf": "https://www.alloschool.com/assets/documents/course-250/x-ens-mp-2011-physique-epreuve.pdf",
    "rapports-jury/x_mp_physique/2011_MP_RAPPORT_PHYSIQUE_X.pdf": "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/session-2011/rap_ecrit_physique_xulc_mp2011.pdf",
    "rapports-jury/x_mp_physique/2012_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/mp2012_sujet_physique%5B1%5D.pdf",
    "rapports-jury/x_mp_physique/2012_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/rap_mp2012_e_phy%5B1%5D.pdf",
    "rapports-jury/x_mp_physique/2013_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mp_phy_xulc.pdf",
    "rapports-jury/x_mp_physique/2013_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mpi_rap_ephy.pdf",
    "rapports-jury/x_mp_physique/2014_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_sujet_phy_MP.pdf",
    "rapports-jury/x_mp_physique/2014_MP_RAPPORT_PHYSIQUE_X.pdf": "",
    "rapports-jury/x_mp_physique/2015_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2015/MPI/sujets/sujet_mpi_phy2015.pdf",
    "rapports-jury/x_mp_physique/2015_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2015/MPI/rapports/15_mp_rap_ephy.pdf",
    "rapports-jury/x_mp_physique/2016_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2016/sujets/MPI/16_mpi_sujet_phy.pdf",
    "rapports-jury/x_mp_physique/2016_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2016/rapports/mpi-i/16_mp_rap_ephy.pdf",
    "rapports-jury/x_mp_physique/2017_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/sites/default/files/2017_MP_sujet_Phy.pdf",
    "rapports-jury/x_mp_physique/2017_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/sites/default/files/17_MP_rap_ePhy.pdf",
    "rapports-jury/x_mp_physique/2018_MP_SUJET_PHYSIQUE_X.pdf": "https://www.alloschool.com/assets/documents/course-250/x-ens-mp-2018-physique-epreuve.pdf",
    "rapports-jury/x_mp_physique/2018_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/sites/default/files/18_mp_rap_ephy.pdf",
    "rapports-jury/x_mp_physique/2019_MP_SUJET_PHYSIQUE_X.pdf": "https://groupe-reussite.fr/ressources/wp-content/uploads/Annales/x-ens/physique/mp/x-ens-mp-physique-2019-sujet.pdf",
    "rapports-jury/x_mp_physique/2019_MP_RAPPORT_PHYSIQUE_X.pdf": "",
    "rapports-jury/x_mp_physique/2020_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20SUJET%20ECRIT%20PHYSIQUE%20%28XULCR%29_0.pdf",
    "rapports-jury/x_mp_physique/2020_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20%28XULCR%29.pdf",
    "rapports-jury/x_mp_physique/2021_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20Sujet%20de%20Physique%20%28XULCR%29_0.pdf",
    "rapports-jury/x_mp_physique/2021_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20%28XULCR%29.pdf",
    "rapports-jury/x_mp_physique/2022_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20SUJET%20ECRIT%20DE%20PHYSIQUE%20%28XULSR%29_0.pdf",
    "rapports-jury/x_mp_physique/2022_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20%28XULSR%29_0.pdf",
    "rapports-jury/x_mp_physique/2023_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP%20SUJET%20DE%20PHYSIQUE%20%28XULSR%29_0.pdf",
    "rapports-jury/x_mp_physique/2023_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20%28XULSR%29_0.pdf",
    "rapports-jury/x_mp_physique/2024_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP%20SUJET%20PHYSIQUE%20%28XULSR%29_0.pdf",
    "rapports-jury/x_mp_physique/2024_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20%28XULSR%29_0.pdf",

    # ── X Informatique A (XULSR/XULCR — épreuve commune X+ENS) ───────────
    # 2010-2018 : sujets+rapports ens.psl.eu (sauf 2011 sujet alloschool — introuvable sur ens.psl.eu)
    "rapports-jury/x_mp_info/2010_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-sujet-info.pdf",
    "rapports-jury/x_mp_info/2010_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-ecrit-info.pdf",
    "rapports-jury/x_mp_info/2011_MP_SUJET_INFO_A_X.pdf": "https://www.alloschool.com/assets/documents/course-269/x-ens-informatique-2011-mp-option-info-epreuve.pdf",
    "rapports-jury/x_mp_info/2011_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2011/MP/ecrit-info-MP-%20XULC.pdf",
    "rapports-jury/x_mp_info/2012_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/mp2012_sujet_informatique_a%5B1%5D.pdf",
    "rapports-jury/x_mp_info/2012_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/rap_ecrit_info%204%20h%20ULCX_mpi2012.pdf",
    "rapports-jury/x_mp_info/2013_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mp_info_a_xulc.pdf",
    "rapports-jury/x_mp_info/2013_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mpi_rap_einfoa.pdf",
    "rapports-jury/x_mp_info/2014_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_sujet_infoA_MPI.pdf",
    "rapports-jury/x_mp_info/2014_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_mpi_rap_einfoa.pdf",
    "rapports-jury/x_mp_info/2015_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2015/MPI/sujets/sujet_mpi_infoa2015.pdf",
    "rapports-jury/x_mp_info/2015_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2015/MPI/rapports/15_mp_i_rap_einfoa.pdf",
    "rapports-jury/x_mp_info/2016_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2016/sujets/MPI/16_mpi_sujet_infoa.pdf",
    "rapports-jury/x_mp_info/2016_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2016/rapports/mpi-i/16_mp_rap_einfo_a.pdf",
    "rapports-jury/x_mp_info/2017_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/sites/default/files/2017_Info_sujet_infoA.pdf",
    "rapports-jury/x_mp_info/2017_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/sites/default/files/2017_Info_rap_eInfoA.pdf",
    "rapports-jury/x_mp_info/2018_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/sites/default/files/2018_mp_sujet_infoa.pdf",
    "rapports-jury/x_mp_info/2018_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/sites/default/files/18_info_rap_einfoa.pdf",
    "rapports-jury/x_mp_info/2019_MP_SUJET_INFO_A_X.pdf": "https://groupe-reussite.fr/ressources/wp-content/uploads/Annales/x-ens/info/mpinfo/x-ens-mp-info-2019-sujet.pdf",
    "rapports-jury/x_mp_info/2019_MP_RAPPORT_INFO_A_X.pdf": "",
    "rapports-jury/x_mp_info/2020_MP_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20SUJET%20ECRIT%20INFORMATIQUE%20A%20%28XULCR%29_0.pdf",
    "rapports-jury/x_mp_info/2020_MP_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20RAPPORT%20ECRIT%20INFORMATIQUE%20A%20%28XULCR%29.pdf",
    "rapports-jury/x_mp_info/2021_MP_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20Sujet%20d%27Informatique%20A%20%28XULCR%29_0.pdf",
    "rapports-jury/x_mp_info/2021_MP_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20RAPPORT%20ECRIT%20INFORMATIQUE%20A%20%28XULCR%29.pdf",
    "rapports-jury/x_mp_info/2022_MP_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20SUJET%20ECRIT%20D%27INFORMATIQUE%20A%20%28XULSR%29_0.pdf",
    "rapports-jury/x_mp_info/2022_MP_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20RAPPORT%20ECRIT%20INFORMATIQUE%20A%20%28XULSR%29_0.pdf",
    "rapports-jury/x_mp_info/2023_MP-MPI_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20SUJET%20D%27INFORMATIQUE%20A%20%28XULSR%29_0.pdf",
    "rapports-jury/x_mp_info/2023_MP-MPI_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20RAPPORT%20ECRIT%20INFORMATIQUE%20A%20%28XULSR%29_0.pdf",
    "rapports-jury/x_mp_info/2024_MP-MPI_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP-MPI%20SUJET%20INFORMATIQUE%20A%20%28XULSR%29_0.pdf",
    "rapports-jury/x_mp_info/2024_MP-MPI_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP%20RAPPORT%20ECRIT%20INFORMATIQUE%20A%20%28XULSR%29.pdf",

    # ── ENS Maths C/D 2020 ─────────────────────────────────────────────────
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_ENS_SUJET_MATHS_C.pdf": "",
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_ENS_RAPPORT_MATHS_C.pdf": "",
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_ENS_SUJET_MATHS_D.pdf": "",
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_ENS_RAPPORT_MATHS_D.pdf": "",

    # ── ENS Maths C/D 2021 ─────────────────────────────────────────────────
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_ENS_SUJET_MATHS_C.pdf": "",
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_ENS_RAPPORT_MATHS_C.pdf": "",
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_ENS_SUJET_MATHS_D.pdf": "",
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_ENS_RAPPORT_MATHS_D.pdf": "",

    # ── ENS inter-ENS ──────────────────────────────────────────────────────
    "rapports-jury/x-ens_inter-ens/2017_MP_ENS_RAPPORT_MATHS_C.pdf": "",
    "rapports-jury/x-ens_inter-ens/2023_MP_ENS_RAPPORT_MATHS_D.pdf": "",

    # ── Centrale-Supélec ───────────────────────────────────────────────────
    "rapports-jury/centrale_mp_maths-1_2022/2022_MP_RAPPORT_MATHS-1_CENTRALE.pdf": "",
    "rapports-jury/centrale_mp_maths-1_2023/2023_MP_RAPPORT_MATHS-1_CENTRALE.pdf": "",
    "rapports-jury/centrale_pc_maths-1_2022/2022_PC_RAPPORT_MATHS-1_CENTRALE.pdf": "",

    # ── Mines-Ponts ────────────────────────────────────────────────────────
    "rapports-jury/mines_mp_maths-1_2023/2023_MP_RAPPORT_MATHS-1_MINES.pdf": "",
    "rapports-jury/mines_mp_maths-1_2024/2024_MP_RAPPORT_MATHS-1_MINES.pdf": "",
    "rapports-jury/mines_mp_maths-1_2025/2025_MP_RAPPORT_MATHS-1_MINES.pdf": "",

    # ── CCINP ──────────────────────────────────────────────────────────────
    "rapports-jury/_autres-banques/ccinp/2023_MP_ECRIT_Maths_2.pdf": "",
    "rapports-jury/_autres-banques/ccinp/2024_MP_ECRIT_Maths_1.pdf": "",

    # ── Programmes officiels MPSI/MP — Mathématiques ───────────────────────
    # Programme 2013 (épreuves ≤ 2022)
    # NB : programme_mpsi_maths.pdf (99 p.) contient aussi physique-chimie MPSI (p.37-84)
    "programmes/programme_mpsi_maths.pdf": "https://www.bibmath.net/ressources/mathsup/programme-MPSI.pdf",
    "programmes/programme_mp_maths.pdf": "https://www.louboutin.org/LeSite20182019/mathematiques/Ressources/programmeMP.pdf",
    # Programme 2021 (épreuves ≥ 2023)
    "programmes/programme_mpsi_maths_2021.pdf": "https://prepas.org/index.php?document=69",
    "programmes/programme_mp_maths_2021.pdf": "https://www.bibmath.net/ressources/mathspe/programme-MP.pdf",

    # ── Programmes officiels MPSI/MP — Physique-Chimie ─────────────────────
    # Programme 2013 : MPSI physique-chimie est dans programme_mpsi_maths.pdf (p.37-84)
    # → programme_mpsi_physique.pdf pointe sur le même fichier ; le .md sera partagé
    "programmes/programme_mpsi_physique.pdf": "https://www.bibmath.net/ressources/mathsup/programme-MPSI.pdf",
    "programmes/programme_mp_physique.pdf": "https://cache.media.education.gouv.fr/file/special_1_MEN_ESR/42/6/MP-physique-chimie_287426.pdf",
    # Programme 2021
    "programmes/programme_mpsi_physique_2021.pdf": "https://prepas.org/index.php?document=71",
    "programmes/programme_mp_physique_2021.pdf": "https://prepas.org/ups.php?document=87",

    # ── Programmes officiels MPSI/MP — Informatique ────────────────────────
    # Programme 2013 : un seul document couvre option info MPSI et MP
    "programmes/programme_mpsi_info.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/973-programme-option-informatique-mpsi.pdf",
    "programmes/programme_mp_info.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/973-programme-option-informatique-mpsi.pdf",
    # Programme 2021 : tronc commun (MPSI+MP, 11 p.) + option (MPSI+MP, 11 p.)
    "programmes/programme_mpsi_info_2021.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/cpge/cpge-mathematiques-physique-sciences-de-lingenieur-mpsi-mp/mp-cycle-complet-2021/18312-informatique-tronc-commun-2021.pdf",
    "programmes/programme_mp_info_2021.pdf": "https://prepas.org/ups.php?document=70",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true",
                        help="affiche ce qui serait fait sans télécharger")
    parser.add_argument("--status", action="store_true",
                        help="affiche l'état local de chaque fichier (présent / manquant / URL inconnue)")
    parser.add_argument("--force", action="store_true",
                        help="re-télécharge même les fichiers déjà présents")
    parser.add_argument("--only", metavar="PREFIXE",
                        help="ne traite que les entrées dont le chemin commence par PREFIXE "
                             "(ex. programmes, rapports-jury/x_mp_physique)")
    args = parser.parse_args()

    ok = skip = missing_url = errors = 0

    corpus = CORPUS.items()
    if args.only:
        corpus = ((r, u) for r, u in corpus if r.startswith(args.only))

    for rel, url in corpus:
        dest = ROOT / rel
        present = dest.exists()

        if args.status:
            if present:
                print(f"  ✅  {rel}")
            elif not url:
                print(f"  ❓  {rel}  (URL inconnue)")
            else:
                print(f"  ❌  {rel}")
            continue

        if not url:
            print(f"  [URL manquante]  {rel}")
            missing_url += 1
            continue

        if present and not args.force:
            print(f"  [déjà présent]   {rel}")
            skip += 1
            continue

        if args.dry_run:
            print(f"  [dl]  {rel}")
            print(f"        ← {url}")
            ok += 1
            continue

        dest.parent.mkdir(parents=True, exist_ok=True)
        print(f"  [dl]  {rel} ...", end="", flush=True)
        try:
            urllib.request.urlretrieve(url, dest)
            print(f"  OK ({dest.stat().st_size // 1024} ko)")
            ok += 1
        except Exception as exc:
            print(f"  ERREUR : {exc}")
            dest.unlink(missing_ok=True)
            errors += 1

    if not args.status:
        print()
        print(f"Résumé : {ok} téléchargé(s), {skip} déjà présent(s), "
              f"{missing_url} URL manquante(s), {errors} erreur(s).")
        if missing_url:
            print("→ Renseigner les URLs dans scripts/download_corpus.py (dictionnaire CORPUS).")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
