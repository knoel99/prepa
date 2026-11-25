"""Manifeste du corpus : chemin (relatif à data/sources/) -> URL officielle.

Renseigner l'URL face à chaque destination ; chaîne vide si l'URL n'est pas connue.
Les chemins sont relatifs à config.SOURCES_DIR (data/sources/) :
  annales/<concours_filiere_matiere_annee>/<fichier>.pdf  — sujets + rapports
  programmes/<fichier>.pdf                                  — programmes officiels
"""

from __future__ import annotations

CORPUS: dict[str, str] = {
    "annales/x-ens_mp_maths_2010/2010_MP_SUJET_MATHS_A_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2010_MP_M1_enonce.pdf",
    "annales/x-ens_mp_maths_2010/2010_MP_RAPPORT_MATHS_A_BANQUE.pdf": "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2010/MP_MATHS_X_1_2010.rapport.pdf",
    "annales/x-ens_mp_maths_2011/2011_MP_SUJET_MATHS_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2011/2011%20MP%20SUJET%20ECRIT%20MATH%20A%20-XLC.pdf",
    "annales/x-ens_mp_maths_2011/2011_MP_RAPPORT_MATHS_A_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/session-2011/rap_ecrit_maths_a_xlc_mp2011.pdf",
    "annales/x-ens_mp_maths_2012/2012_MP_SUJET_MATHS_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2012/mp2012_sujet_mathematiques_a.pdf",
    "annales/x-ens_mp_maths_2012/2012_MP_RAPPORT_MATHS_A_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/12_mp_rap_ecrit_math_a_xlc.pdf",
    "annales/x-ens_mp_maths_2013/2013_MP_SUJET_MATHS_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mp_math_a_-xlc.pdf",
    "annales/x-ens_mp_maths_2013/2013_MP_RAPPORT_MATHS_A_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2013/07/13_mpi_rap_ematha.pdf",
    "annales/x-ens_mp_maths_2014/2014_MP_SUJET_MATHS_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2014/10/14_mp_suj_math_a.pdf",
    "annales/x-ens_mp_maths_2014/2014_MP_RAPPORT_MATHS_A_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2015/01/14_mp_rap_ecrit_maths_a.pdf",
    "annales/x-ens_mp_maths_2015/2015_MP_SUJET_MATHS_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2015/09/15_mp_sujet_mathsA_xlcr.pdf",
    "annales/x-ens_mp_maths_2015/2015_MP_RAPPORT_MATHS_A_BANQUE.pdf": "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2015/MP_MATHS_X_1_2015.rapport.pdf",
    "annales/x-ens_mp_maths_2016/2016_MP_SUJET_MATHS_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2016/05/16_mp_sujet_maths_a.pdf",
    "annales/x-ens_mp_maths_2016/2016_MP_RAPPORT_MATHS_A_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2017/03/16_MP_rap_EmathA.pdf",
    "annales/x-ens_mp_maths_2017/2017_MP_SUJET_MATHS_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2017/07/2017_MP_sujet_MathA.pdf",
    "annales/x-ens_mp_maths_2017/2017_MP_RAPPORT_MATHS_A_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2017/11/17_MP_rap_eMathA.pdf",
    "annales/x-ens_mp_maths_2018/2018_MP_SUJET_MATHS_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2018/05/2018_MPI_sujet_MathA.pdf",
    "annales/x-ens_mp_maths_2018/2018_MP_RAPPORT_MATHS_A_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2018/10/18_MP_rap_eMathA.pdf",
    "annales/x-ens_mp_maths_2019/2019_MP_SUJET_MATHS_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2019/10/2019_MPI_sujet_MathA.pdf",
    "annales/x-ens_mp_maths_2019/2019_MP_RAPPORT_MATHS_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2019/10/19_MP_rap_eMathA.pdf",
    "annales/x-ens_mp_maths_2020/2020_MP_SUJET_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20SUJET%20ECRIT%20MATHEMATIQUES%20A%20%28XLCR%29.pdf",
    "annales/x-ens_mp_maths_2020/2020_MP_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20RAPPORT%20ECRIT%20MATHEMATIQUES%20A%20%28XLCR%29.pdf",
    "annales/x-ens_mp_maths_2021/2021_MP_SUJET_MATHS_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2021/07/2021_MP_sujet_MathA.pdf",
    "annales/x-ens_mp_maths_2021/2021_MP_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20RAPPORT%20ECRIT%20MATHEMATIQUES%20A%20%28XLCR%29.pdf",
    "annales/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20SUJET%20DE%20MATHS%20A%20%28XLSR%29.pdf",
    "annales/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20RAPPORT%20ECRIT%20MATHS%20A%20%28XLSR%29.pdf",
    "annales/x-ens_mp_maths_2023/2023_MP-MPI_SUJET_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20SUJET%20DE%20MATHEMATIQUES%20A%20%28XLSR%29.pdf",
    "annales/x-ens_mp_maths_2023/2023_MP-MPI_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20RAPPORT%20ECRIT%20MATHEMATIQUES%20A%20%28XLSR%29.pdf",
    "annales/x-ens_mp_maths_2024/2024_MP-MPI_SUJET_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP-MPI%20SUJET%20MATHS%20A%20%28XLSR%29.pdf",
    "annales/x-ens_mp_maths_2024/2024_MP-MPI_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP-MPI%20RAPPORT%20ECRIT%20MATHEMATIQUES%20A%20%28XLSR%29.pdf",
    # 2025-2026 : l'X ne stampe plus l'année dans l'URL ; seuls ces noms génériques
    # « courants » résolvent (vérifié 2026-06-15). Rapports 2025 : nommage inédit
    # « Ecrits_MP…OK.pdf ». Rapports 2026 (relevés le 2026-11-10) :
    # « <filière>_<épreuve> OK.pdf ».
    "annales/x-ens_mp_maths_2025/2025_MP-MPI_SUJET_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Maths%20A%20MP-MPI%20sujet.pdf",
    "annales/x-ens_mp_maths_2025/2025_MP-MPI_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Ecrits_MP%20et%20MPI_Maths%20A%20OK.pdf",
    "annales/x-ens_mp_maths_2026/2026_MP-MPI_SUJET_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Maths%20A_0.pdf",
    "annales/x-ens_mp_maths_2026/2026_MP-MPI_RAPPORT_MATHS_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/MP%2C%20MPI_Maths%20A%20OK.pdf",
    "annales/x-ens_mp_maths_2010/2010_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2010_MP_M2_enonce.pdf",
    "annales/x-ens_mp_maths_2010/2010_MP_RAPPORT_MATHS_B_BANQUE.pdf": "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2010/MP_MATHS_X_2_2010.rapport.pdf",
    "annales/x-ens_mp_maths_2011/2011_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2011_MP_MB_enonce.pdf",
    "annales/x-ens_mp_maths_2011/2011_MP_RAPPORT_MATHS_B_BANQUE.pdf": "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2011/MP_MATHS_X_2_2011.rapport.pdf",
    "annales/x-ens_mp_maths_2012/2012_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2012_MP_MB_enonce.pdf",
    "annales/x-ens_mp_maths_2012/2012_MP_RAPPORT_MATHS_B_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/12_mp_rap_ecrit_math_b_x.pdf",
    "annales/x-ens_mp_maths_2013/2013_MP_SUJET_MATHS_B_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mp_math_b_x.pdf",
    "annales/x-ens_mp_maths_2013/2013_MP_RAPPORT_MATHS_B_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2013/07/13_mpi_rap_emathb.pdf",
    "annales/x-ens_mp_maths_2014/2014_MP_SUJET_MATHS_B_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2014/10/14_mp_suj_math_b.pdf",
    "annales/x-ens_mp_maths_2014/2014_MP_RAPPORT_MATHS_B_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2015/01/14_mp_rap_ecrit_maths_b.pdf",
    "annales/x-ens_mp_maths_2015/2015_MP_SUJET_MATHS_B_X.pdf": "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2015_MP_MB_enonce.pdf",
    "annales/x-ens_mp_maths_2015/2015_MP_RAPPORT_MATHS_B_BANQUE.pdf": "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2015/MP_MATHS_X_2_2015.rapport.pdf",
    "annales/x-ens_mp_maths_2016/2016_MP_SUJET_MATHS_B_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2016/05/16_mp_sujets_maths_b.pdf",
    "annales/x-ens_mp_maths_2016/2016_MP_RAPPORT_MATHS_B_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2017/03/16_MP_rap_EmathB.pdf",
    "annales/x-ens_mp_maths_2017/2017_MP_SUJET_MATHS_B_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2017/07/2017_MP_sujet_MathB.pdf",
    "annales/x-ens_mp_maths_2017/2017_MP_RAPPORT_MATHS_B_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2017/12/17_MP_rap_eMathB.pdf",
    # Le sujet initial (_1.pdf, oscillations) a été annulé. La composition du 5 mai,
    # sur les polynômes positifs et les polynômes de Legendre, correspond au rapport.
    "annales/x-ens_mp_maths_2018/2018_MP_SUJET_MATHS_B_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2018/10/18_MP_sujet_eMathB_2.pdf",
    "annales/x-ens_mp_maths_2018/2018_MP_RAPPORT_MATHS_B_BANQUE.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2018/11/18_MP_rap_eMathB.pdf",
    "annales/x-ens_mp_maths_2019/2019_MP_SUJET_MATHS_B_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2019/10/2019_MPI_sujet_MathB.pdf",
    "annales/x-ens_mp_maths_2019/2019_MP_RAPPORT_MATHS_B_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2019/11/19_MP_rap_eMathB.pdf",
    "annales/x-ens_mp_maths_2020/2020_MP_SUJET_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20SUJET%20ECRIT%20MATHEMATIQUES%20B%20%28X%29.pdf",
    "annales/x-ens_mp_maths_2020/2020_MP_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20RAPPORT%20ECRIT%20MATHEMATIQUES%20B%20%28X%29.pdf",
    "annales/x-ens_mp_maths_2021/2021_MP_SUJET_MATHS_B_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2021/07/2021_MP_sujet_MathB.pdf",
    "annales/x-ens_mp_maths_2021/2021_MP_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20RAPPORT%20ECRIT%20MATHEMATIQUES%20B%20%28X%29.pdf",
    "annales/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20SUJET%20ECRIT%20DE%20MATHS%20B%20%28X%29.pdf",
    "annales/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20RAPPORT%20ECRIT%20MATHS%20B%20%28X%29.pdf",
    "annales/x-ens_mp_maths_2023/2023_MP-MPI_SUJET_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20SUJET%20DE%20MATHEMATIQUES%20B%20%28X%29.pdf",
    "annales/x-ens_mp_maths_2023/2023_MP-MPI_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20RAPPORT%20ECRIT%20MATHEMATIQUES%20B%20%28X%29.pdf",
    "annales/x-ens_mp_maths_2024/2024_MP-MPI_SUJET_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP-MPI%20SUJET%20MATHS%20B%20%28X%29_0.pdf",
    "annales/x-ens_mp_maths_2024/2024_MP-MPI_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP%2C%20MPI%20RAPPORT%20ECRIT%20DE%20MATHS%20B%20%28X%29.pdf",
    "annales/x-ens_mp_maths_2025/2025_MP-MPI_SUJET_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Maths%20B%20MP-MPI%20sujet.pdf",
    "annales/x-ens_mp_maths_2025/2025_MP-MPI_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Ecrits_MP_Maths%20B%20OK.pdf",
    "annales/x-ens_mp_maths_2026/2026_MP-MPI_SUJET_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Maths%20B.pdf",
    "annales/x-ens_mp_maths_2026/2026_MP-MPI_RAPPORT_MATHS_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/MP%2C%20MPI_Maths%20B%20OK.pdf",
    "annales/x_mp_physique/2010_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-sujet-physique.pdf",
    "annales/x_mp_physique/2010_MP_RAPPORT_PHYSIQUE_X.pdf": "",
    "annales/x_mp_physique/2011_MP_SUJET_PHYSIQUE_X.pdf": "https://www.alloschool.com/assets/documents/course-250/x-ens-mp-2011-physique-epreuve.pdf",
    "annales/x_mp_physique/2011_MP_RAPPORT_PHYSIQUE_X.pdf": "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/session-2011/rap_ecrit_physique_xulc_mp2011.pdf",
    "annales/x_mp_physique/2012_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/mp2012_sujet_physique%5B1%5D.pdf",
    "annales/x_mp_physique/2012_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/rap_mp2012_e_phy%5B1%5D.pdf",
    "annales/x_mp_physique/2013_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mp_phy_xulc.pdf",
    "annales/x_mp_physique/2013_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mpi_rap_ephy.pdf",
    "annales/x_mp_physique/2014_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_sujet_phy_MP.pdf",
    "annales/x_mp_physique/2014_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2014/MP_PHYSIQUE_X_1_2014.rapport.pdf",
    "annales/x_mp_physique/2015_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2015/MPI/sujets/sujet_mpi_phy2015.pdf",
    "annales/x_mp_physique/2015_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2015/MPI/rapports/15_mp_rap_ephy.pdf",
    "annales/x_mp_physique/2016_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2016/sujets/MPI/16_mpi_sujet_phy.pdf",
    "annales/x_mp_physique/2016_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2016/rapports/mpi-i/16_mp_rap_ephy.pdf",
    "annales/x_mp_physique/2017_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/sites/default/files/2017_MP_sujet_Phy.pdf",
    "annales/x_mp_physique/2017_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/sites/default/files/17_MP_rap_ePhy.pdf",
    "annales/x_mp_physique/2018_MP_SUJET_PHYSIQUE_X.pdf": "https://www.alloschool.com/assets/documents/course-250/x-ens-mp-2018-physique-epreuve.pdf",
    "annales/x_mp_physique/2018_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/sites/default/files/18_mp_rap_ephy.pdf",
    "annales/x_mp_physique/2019_MP_SUJET_PHYSIQUE_X.pdf": "https://www.ens.psl.eu/sites/default/files/19_mpi_phy_sujet.pdf",
    "annales/x_mp_physique/2019_MP_RAPPORT_PHYSIQUE_X.pdf": "https://banques-ecoles.fr/cms/wp-content/uploads/2019/11/19_MPI_rap_ePhy.pdf",
    "annales/x_mp_physique/2020_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20SUJET%20ECRIT%20PHYSIQUE%20%28XULCR%29_0.pdf",
    "annales/x_mp_physique/2020_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20%28XULCR%29.pdf",
    "annales/x_mp_physique/2021_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20Sujet%20de%20Physique%20%28XULCR%29_0.pdf",
    "annales/x_mp_physique/2021_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20%28XULCR%29.pdf",
    "annales/x_mp_physique/2022_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20SUJET%20ECRIT%20DE%20PHYSIQUE%20%28XULSR%29_0.pdf",
    "annales/x_mp_physique/2022_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20%28XULSR%29_0.pdf",
    "annales/x_mp_physique/2023_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP%20SUJET%20DE%20PHYSIQUE%20%28XULSR%29_0.pdf",
    "annales/x_mp_physique/2023_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20%28XULSR%29_0.pdf",
    "annales/x_mp_physique/2024_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP%20SUJET%20PHYSIQUE%20%28XULSR%29_0.pdf",
    "annales/x_mp_physique/2024_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20%28XULSR%29_0.pdf",
    # 2025 : sujet « Physique MP.pdf » (le variant « _0 » est 2026) — vérifier le millésime à l'œil.
    "annales/x_mp_physique/2025_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Physique%20MP.pdf",
    "annales/x_mp_physique/2025_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Ecrits_MP_Physique%20OK.pdf",
    # 2026 : nom générique « courant » (l'X ne stampe plus l'année). Rapport 2026 : 2026-11-10.
    "annales/x_mp_physique/2026_MP_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Physique%20MP_0.pdf",
    "annales/x_mp_physique/2026_MP_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/MP_Physique%20OK%20.pdf",
    # Ces deux anciens chemins contiennent le sujet et le rapport des ENS en 2010.
    # L’épreuve propre à l’X dispose de son entrée Informatique (option) au registre.
    "annales/x_mp_info/2010_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-sujet-info.pdf",
    "annales/x_mp_info/2010_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-ecrit-info.pdf",
    "annales/x_mp_info/2011_MP_SUJET_INFO_A_X.pdf": "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-i/session-2011/2011%20MP%20SUJET%20ECRIT%20INFORMATIQUE%20A%20-4H-%20-XULC-%20.pdf",
    "annales/x_mp_info/2011_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2011/MP/ecrit-info-MP-%20XULC.pdf",
    "annales/x_mp_info/2012_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/mp2012_sujet_informatique_a%5B1%5D.pdf",
    "annales/x_mp_info/2012_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/rap_ecrit_info%204%20h%20ULCX_mpi2012.pdf",
    "annales/x_mp_info/2013_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mp_info_a_xulc.pdf",
    "annales/x_mp_info/2013_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mpi_rap_einfoa.pdf",
    "annales/x_mp_info/2014_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_sujet_infoA_MPI.pdf",
    "annales/x_mp_info/2014_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_mpi_rap_einfoa.pdf",
    "annales/x_mp_info/2015_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2015/MPI/sujets/sujet_mpi_infoa2015.pdf",
    "annales/x_mp_info/2015_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2015/MPI/rapports/15_mp_i_rap_einfoa.pdf",
    "annales/x_mp_info/2016_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2016/sujets/MPI/16_mpi_sujet_infoa.pdf",
    "annales/x_mp_info/2016_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/IMG/file/concours/2016/rapports/mpi-i/16_mp_rap_einfo_a.pdf",
    "annales/x_mp_info/2017_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/sites/default/files/2017_Info_sujet_infoA.pdf",
    "annales/x_mp_info/2017_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/sites/default/files/2017_Info_rap_eInfoA.pdf",
    "annales/x_mp_info/2018_MP_SUJET_INFO_A_X.pdf": "https://www.ens.psl.eu/sites/default/files/2018_mp_sujet_infoa.pdf",
    "annales/x_mp_info/2018_MP_RAPPORT_INFO_A_X.pdf": "https://www.ens.psl.eu/sites/default/files/18_info_rap_einfoa.pdf",
    "annales/x_mp_info/2019_MP_SUJET_INFO_A_X.pdf": "https://groupe-reussite.fr/ressources/wp-content/uploads/Annales/x-ens/info/mpinfo/x-ens-mp-info-2019-sujet.pdf",
    "annales/x_mp_info/2019_MP_RAPPORT_INFO_A_X.pdf": "",
    "annales/x_mp_info/2020_MP_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20SUJET%20ECRIT%20INFORMATIQUE%20A%20%28XULCR%29_0.pdf",
    "annales/x_mp_info/2020_MP_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2020%20MP%20RAPPORT%20ECRIT%20INFORMATIQUE%20A%20%28XULCR%29.pdf",
    "annales/x_mp_info/2021_MP_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20Sujet%20d%27Informatique%20A%20%28XULCR%29_0.pdf",
    "annales/x_mp_info/2021_MP_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2021%20MP%20RAPPORT%20ECRIT%20INFORMATIQUE%20A%20%28XULCR%29.pdf",
    "annales/x_mp_info/2022_MP_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20SUJET%20ECRIT%20D%27INFORMATIQUE%20A%20%28XULSR%29_0.pdf",
    "annales/x_mp_info/2022_MP_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2022%20MP%20RAPPORT%20ECRIT%20INFORMATIQUE%20A%20%28XULSR%29_0.pdf",
    "annales/x_mp_info/2023_MP-MPI_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20SUJET%20D%27INFORMATIQUE%20A%20%28XULSR%29_0.pdf",
    "annales/x_mp_info/2023_MP-MPI_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2023%20MP-MPI%20RAPPORT%20ECRIT%20INFORMATIQUE%20A%20%28XULSR%29_0.pdf",
    "annales/x_mp_info/2024_MP-MPI_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP-MPI%20SUJET%20INFORMATIQUE%20A%20%28XULSR%29_0.pdf",
    "annales/x_mp_info/2024_MP-MPI_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/2024%20MP%20RAPPORT%20ECRIT%20INFORMATIQUE%20A%20%28XULSR%29.pdf",
    # 2025 : sujet + rapport publiés (nommage « MP-MPI sujet » / « Ecrits_… OK »).
    "annales/x_mp_info/2025_MP-MPI_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Info%20A%20MP-MPI%20sujet.pdf",
    "annales/x_mp_info/2025_MP-MPI_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Ecrits_MP%20et%20MPI_Info%20A%20OK.pdf",
    # 2026 : nom générique « courant » (l'X ne stampe plus l'année). Rapport 2026 : 2026-11-10.
    "annales/x_mp_info/2026_MP-MPI_SUJET_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Info%20A_0.pdf",
    "annales/x_mp_info/2026_MP-MPI_RAPPORT_INFO_A_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/MP%2C%20MPI_Info%20A_1.pdf",
    "annales/x-ens_inter-ens/2017_MP_ENS_RAPPORT_MATHS_C.pdf": "",
    "annales/x-ens_inter-ens/2023_MP_ENS_RAPPORT_MATHS_D.pdf": "",
    "annales/centrale_mp_maths-1_2022/2022_MP_RAPPORT_MATHS-1_CENTRALE.pdf": "",
    "annales/centrale_mp_maths-1_2023/2023_MP_RAPPORT_MATHS-1_CENTRALE.pdf": "",
    "annales/centrale_pc_maths-1_2022/2022_PC_RAPPORT_MATHS-1_CENTRALE.pdf": "",
    "annales/mines_mp_maths-1_2023/2023_MP_RAPPORT_MATHS-1_MINES.pdf": "",
    "annales/mines_mp_maths-1_2024/2024_MP_RAPPORT_MATHS-1_MINES.pdf": "",
    "annales/mines_mp_maths-1_2025/2025_MP_RAPPORT_MATHS-1_MINES.pdf": "",
    "annales/_autres-banques/ccinp/2023_MP_ECRIT_Maths_2.pdf": "",
    "annales/_autres-banques/ccinp/2024_MP_ECRIT_Maths_1.pdf": "",
    # ------------------------------------------------------------------
    # Session 2026, épreuves hors filière MP historique (MP Phys-SI, Info B
    # commune MP-PC-PSI, MPI, PC). L'X ne stampe plus l'année dans l'URL : ces
    # noms génériques désignent la session courante (vérifié 2026-07-27, chaque
    # PDF contrôlé « CONCOURS D'ADMISSION 2026 » en page 1). Rapports 2026 relevés le 2026-11-10.
    # ------------------------------------------------------------------
    "annales/x_mp_phys-si/2026_MP_SUJET_PHYS_SI_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Phys%20SI.pdf",
    "annales/x_mp_phys-si/2026_MP_RAPPORT_PHYS_SI_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/MP_Phys%20%26%20SI%20OK.pdf",
    "annales/x_info-b/2026_MP-PC-PSI_SUJET_INFO_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Info%20B.pdf",
    "annales/x_info-b/2026_MP-PC-PSI_RAPPORT_INFO_B_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/MP_Info%20B%20OK.pdf",
    "annales/x_mpi_info/2026_MPI_SUJET_INFO_C_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Info%20C.pdf",
    "annales/x_mpi_info/2026_MPI_RAPPORT_INFO_C_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/MPI_Info%20C%20OK.pdf",
    "annales/x_mpi_physique/2026_MPI_SUJET_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Physique%20MPI_0.pdf",
    "annales/x_mpi_physique/2026_MPI_RAPPORT_PHYSIQUE_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/MPI_Physique%20OK.pdf",
    "annales/x-ens_pc_maths_2026/2026_PC_SUJET_MATHS_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Maths%20PC.pdf",
    "annales/x-ens_pc_maths_2026/2026_PC_RAPPORT_MATHS_X.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/PC_Maths%20OK.pdf",
    "annales/x-ens_pc_physique_2026/2026_PC_SUJET_PHYSIQUE_A.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Physique%20A.pdf",
    "annales/x-ens_pc_physique_2026/2026_PC_RAPPORT_PHYSIQUE_A.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/PC_Physique%20A%20OK.pdf",
    "annales/x-ens_pc_physique_2026/2026_PC_SUJET_PHYSIQUE_B.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Physique%20B.pdf",
    "annales/x-ens_pc_physique_2026/2026_PC_RAPPORT_PHYSIQUE_B.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/PC_Physique%20B%20OK.pdf",
    "annales/x-ens_pc_chimie_2026/2026_PC_SUJET_CHIMIE_A.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Chimie%20A.pdf",
    "annales/x-ens_pc_chimie_2026/2026_PC_RAPPORT_CHIMIE_A.pdf": "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/PC_Chimie%20A%20OK.pdf",
    "programmes/programme_mpsi_maths.pdf": "https://www.bibmath.net/ressources/mathsup/programme-MPSI.pdf",
    "programmes/programme_mp_maths.pdf": "https://www.louboutin.org/LeSite20182019/mathematiques/Ressources/programmeMP.pdf",
    # MPSI et MP 2021 : ids lus sur prepas.org/index.php?rubrique=53 le 2026-11-12, page de
    # garde relue (« Voies MP2I et MPSI, Annexe 1, Programme de mathématiques », ministère
    # 2021 ; « Voie MPSI, Annexe 2, Programme de physique-chimie »). Le doc 69 est commun à
    # MPSI et MP2I (même PDF que programme_mp2i_maths_2021). MP maths : doc 85, octet pour
    # octet le PDF que publiait bibmath.net (ancienne source, site tiers).
    "programmes/programme_mpsi_maths_2021.pdf": "https://prepas.org/ups.php?document=69",
    "programmes/programme_mp_maths_2021.pdf": "https://prepas.org/ups.php?document=85",
    "programmes/programme_mpsi_physique.pdf": "https://www.bibmath.net/ressources/mathsup/programme-MPSI.pdf",
    "programmes/programme_mp_physique.pdf": "https://cache.media.education.gouv.fr/file/special_1_MEN_ESR/42/6/MP-physique-chimie_287426.pdf",
    "programmes/programme_mpsi_physique_2021.pdf": "https://prepas.org/ups.php?document=71",
    "programmes/programme_mp_physique_2021.pdf": "https://prepas.org/ups.php?document=87",
    "programmes/programme_mpsi_info.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/973-programme-option-informatique-mpsi.pdf",
    "programmes/programme_mp_info.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/973-programme-option-informatique-mpsi.pdf",
    "programmes/programme_mpsi_info_2021.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/cpge/cpge-mathematiques-physique-sciences-de-lingenieur-mpsi-mp/mp-cycle-complet-2021/18312-informatique-tronc-commun-2021.pdf",
    "programmes/programme_mp_info_2021.pdf": "https://prepas.org/ups.php?document=70",
    # Millésime 2021 des filières MPI et PC (identifiés un à un sur prepas.org, le
    # titre discipline-filière est lu en page 1). Pas de programme 2013 : ces filières
    # n'existaient pas (MPI) ou ne sont couvertes qu'à partir de la session 2023.
    "programmes/programme_mp2i_maths_2021.pdf": "https://prepas.org/ups.php?document=69",
    "programmes/programme_mp2i_physique_2021.pdf": "https://prepas.org/ups.php?document=74",
    "programmes/programme_mpi_physique_2021.pdf": "https://prepas.org/ups.php?document=89",
    # Maths MPI : prepas.org (rubrique 53, ligne MPI) renvoie au doc 85, l'annexe
    # « Voie MP, Programme de mathématiques » : la MPI n'a pas de texte propre.
    "programmes/programme_mpi_maths_2021.pdf": "https://prepas.org/ups.php?document=85",
    "programmes/programme_mp2i_info_2021.pdf": "https://prepas.org/ups.php?document=88",
    "programmes/programme_mpi_info_2021.pdf": "https://prepas.org/ups.php?document=88",
    # Page de garde contrôlée le 2026-11-12 : « Mathématiques – PCSI », ministère 2021.
    # L'ancienne URL bibmath renvoyait le programme 2013.
    "programmes/programme_pcsi_maths_2021.pdf": "https://prepas.org/ups.php?document=14",
    # La PCSI est la seule voie dont l'arrêté 2021 sépare physique et chimie en deux
    # annexes ; le ministère ne les publie qu'à l'intérieur d'un PDF de 125 p. regroupant
    # les quatre annexes — on prend donc les découpages UPS (mêmes documents).
    # (L'id 75, ancien « programme-pcsi_chimie », est une entrée morte : 0 octet.)
    "programmes/programme_pcsi_physique_2021.pdf": "https://prepas.org/ups.php?document=15",
    "programmes/programme_pcsi_chimie_2021.pdf": "https://prepas.org/ups.php?document=13",
    "programmes/programme_pc_maths_2021.pdf": "https://prepas.org/ups.php?document=91",
    "programmes/programme_pc_physique_2021.pdf": "https://prepas.org/ups.php?document=92",
    "programmes/programme_pc_chimie_2021.pdf": "https://prepas.org/ups.php?document=90",
    # Informatique « tronc commun » MP-PC-PSI-PT : le programme de l'épreuve Info B.
    "programmes/programme_mp_info-tc_2021.pdf": "https://prepas.org/ups.php?document=72",
    # Même arrêté « Informatique – Filières MP, PC, PSI, PT », deux années.
    # Déposé aussi sous PCSI pour que PC et PSI le trouvent sans lire un fichier MP.
    "programmes/programme_pcsi_info-tc_2021.pdf": "https://prepas.org/ups.php?document=72",
    # Sciences industrielles de l'ingénieur (épreuves SI des Mines-Ponts) : deux documents
    # officiels mutualisés seulement, MPSI-MP et PCSI-PSI — d'où l'URL répétée (la
    # déduplication est faite à la résolution, cf. `millesime.programme_pour_annee`).
    "programmes/programme_mpsi_si_2021.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/cpge/cpge-mathematiques-physique-sciences-de-lingenieur-mpsi-mp/mp-cycle-complet-2021/18309-mpsi-et-mp-sciences-industrielles-de-lingenieur-2021.pdf",
    "programmes/programme_mp_si_2021.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/cpge/cpge-mathematiques-physique-sciences-de-lingenieur-mpsi-mp/mp-cycle-complet-2021/18309-mpsi-et-mp-sciences-industrielles-de-lingenieur-2021.pdf",
    "programmes/programme_pcsi_si_2021.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/cpge/cpge-physique-chimie-sciences-de-lingenieur-pcsi-psi/psi-cycle-complet-2021/18314-pcsi-et-psi-sciences-industrielles-de-lingenieur-2021.pdf",
    "programmes/programme_psi_si_2021.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/cpge/cpge-physique-chimie-sciences-de-lingenieur-pcsi-psi/psi-cycle-complet-2021/18314-pcsi-et-psi-sciences-industrielles-de-lingenieur-2021.pdf",
    # Filières PSI et TSI (ouverture aux Mines-Ponts, session 2026) — mêmes ids
    # prepas.org, titre discipline-filière lu en page 1. La PSI n'a pas de programme
    # de sup propre : sa sup est la PCSI (déjà présente).
    "programmes/programme_psi_maths_2021.pdf": "https://prepas.org/ups.php?document=93",
    "programmes/programme_psi_physique_2021.pdf": "https://prepas.org/ups.php?document=94",
    # TSI1 : ids lus sur prepas.org/index.php?rubrique=53 le 2026-11-12
    # (page de garde « 1ère année »). Le niveau `tsi` reste la seconde année.
    # Informatique et SII sont des documents « 1ère et 2nde années ».
    "programmes/programme_tsi1_maths_2021.pdf": "https://prepas.org/ups.php?document=20",
    "programmes/programme_tsi1_physique_2021.pdf": "https://prepas.org/ups.php?document=21",
    "programmes/programme_tsi_maths_2021.pdf": "https://prepas.org/ups.php?document=102",
    "programmes/programme_tsi_physique_2021.pdf": "https://prepas.org/ups.php?document=103",
    "programmes/programme_tsi_chimie_2021.pdf": "https://prepas.org/ups.php?document=103",
    "programmes/programme_tsi_info_2021.pdf": "https://prepas.org/ups.php?document=101",
    "programmes/programme_tsi_si_2021.pdf": "https://prepas.org/ups.php?document=104",
    # Filières PT et TPC (ouverture Banque PT / CCINP, session 2026). Les ids ne sont pas
    # dans la plage 69-96 : la table complète filière × discipline est publiée sur
    # prepas.org/index.php?rubrique=53 — titre discipline-filière relu en page 1.
    # PT : les SII et l'informatique sont des documents « PTSI et PT » communs aux deux
    # années (URL répétée, la déduplication est faite à la résolution).
    "programmes/programme_ptsi_maths_2021.pdf": "https://prepas.org/ups.php?document=17",
    "programmes/programme_pt_maths_2021.pdf": "https://prepas.org/ups.php?document=95",
    "programmes/programme_ptsi_physique_2021.pdf": "https://prepas.org/ups.php?document=18",
    "programmes/programme_pt_physique_2021.pdf": "https://prepas.org/ups.php?document=96",
    "programmes/programme_ptsi_si_2021.pdf": "https://prepas.org/ups.php?document=19",
    "programmes/programme_pt_si_2021.pdf": "https://prepas.org/ups.php?document=19",
    "programmes/programme_ptsi_info_2021.pdf": "https://prepas.org/ups.php?document=72",
    "programmes/programme_pt_info_2021.pdf": "https://prepas.org/ups.php?document=72",
    # TPC : documents séparés par année (TPC1 / TPC2), sauf l'informatique, commune.
    "programmes/programme_tpc1_maths_2021.pdf": "https://prepas.org/ups.php?document=27",
    "programmes/programme_tpc_maths_2021.pdf": "https://prepas.org/ups.php?document=98",
    "programmes/programme_tpc1_physique_2021.pdf": "https://prepas.org/ups.php?document=28",
    "programmes/programme_tpc_physique_2021.pdf": "https://prepas.org/ups.php?document=99",
    "programmes/programme_tpc1_chimie_2021.pdf": "https://prepas.org/ups.php?document=26",
    "programmes/programme_tpc_chimie_2021.pdf": "https://prepas.org/ups.php?document=97",
    "programmes/programme_tpc1_info_2021.pdf": "https://prepas.org/ups.php?document=100",
    "programmes/programme_tpc_info_2021.pdf": "https://prepas.org/ups.php?document=100",
    # Annexes extraites le 2026-11-12 des BO officiels (page de garde relue).
    # Le fragment #page= ouvre l'annexe. Même URL de BO, pages différentes.
    "programmes/programme_bcpst1_svt_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_26_MESRI_1414720.pdf-308913.pdf#page=24",
    "programmes/programme_bcpst1_physique_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_26_MESRI_1414720.pdf-308913.pdf#page=106",
    "programmes/programme_bcpst2_physique_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_26_MESRI_1414720.pdf-308913.pdf#page=138",
    "programmes/programme_bcpst1_maths_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_26_MESRI_1414720.pdf-308913.pdf#page=165",
    "programmes/programme_bcpst2_maths_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_26_MESRI_1414720.pdf-308913.pdf#page=190",
    "programmes/programme_bcpst1_info_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_26_MESRI_1414720.pdf-308913.pdf#page=206",
    "programmes/programme_ecg1_maths-appliquees_2021.pdf": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/BOSPE1_MESRI_1378831.pdf#page=13",
    "programmes/programme_ecg2_maths-appliquees_2021.pdf": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/BOSPE1_MESRI_1378831.pdf#page=44",
    "programmes/programme_ecg1_maths-approfondies_2021.pdf": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/BOSPE1_MESRI_1378831.pdf#page=69",
    "programmes/programme_ecg2_maths-approfondies_2021.pdf": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/BOSPE1_MESRI_1378831.pdf#page=100",
    "programmes/programme_ecg1_esh_2021.pdf": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/BOSPE1_MESRI_1378831.pdf#page=128",
    "programmes/programme_ecg1_hggmc_2021.pdf": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/BOSPE1_MESRI_1378831.pdf#page=136",
    "programmes/programme_ect1_maths_2021.pdf": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/BOSPE1_MESRI_1378831.pdf#page=150",
    "programmes/programme_ect2_maths_2021.pdf": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/BOSPE1_MESRI_1378831.pdf#page=173",
    "programmes/programme_ect1_eco-droit_2021.pdf": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/BOSPE1_MESRI_1378831.pdf#page=188",
    "programmes/programme_ect1_management_2021.pdf": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/BOSPE1_MESRI_1378831.pdf#page=204",
    "programmes/programme_tb1_maths_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_30_MESRI_1416610.pdf-309183.pdf#page=284",
    "programmes/programme_tb2_maths_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_30_MESRI_1416610.pdf-309183.pdf#page=301",
    "programmes/programme_tb1_physique_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_30_MESRI_1416610.pdf-309183.pdf#page=315",
    "programmes/programme_tb2_physique_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_30_MESRI_1416610.pdf-309183.pdf#page=344",
    "programmes/programme_tb1_svt_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_30_MESRI_1416610.pdf-309183.pdf#page=369",
    "programmes/programme_tb1_biotech_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_30_MESRI_1416610.pdf-309183.pdf#page=427",
    "programmes/programme_tb1_info_2021.pdf": "https://www.education.gouv.fr/sites/default/files/document/BO_30_MESRI_1416610.pdf-309183.pdf#page=473",
    # ATS : ids de prepas.org/index.php?rubrique=53, page de garde relue le 2026-11-12.
    # Plusieurs documents sont antérieurs à 2021 (BO 2015, page 2019) : c'est le
    # texte que l'UPS publie encore comme programme de la voie.
    "programmes/programme_ats-ii_maths_2021.pdf": "https://prepas.org/ups.php?document=144",
    "programmes/programme_ats-ii_physique_2021.pdf": "https://prepas.org/ups.php?document=143",
    "programmes/programme_ats-ii_si_2021.pdf": "https://prepas.org/ups.php?document=142",
    "programmes/programme_ats-ii_info_2021.pdf": "https://prepas.org/ups.php?document=145",
    "programmes/programme_ats-gc_maths_2021.pdf": "https://prepas.org/ups.php?document=138",
    "programmes/programme_ats-gc_physique_2021.pdf": "https://prepas.org/ups.php?document=140",
    "programmes/programme_ats-gc_si_2021.pdf": "https://prepas.org/ups.php?document=141",
    "programmes/programme_ats-gc_info_2021.pdf": "https://prepas.org/ups.php?document=139",
    "programmes/programme_ats-chimie_maths_2021.pdf": "https://prepas.org/ups.php?document=57",
    "programmes/programme_ats-chimie_physique_2021.pdf": "https://prepas.org/ups.php?document=58",
    "programmes/programme_ats-chimie_chimie_2021.pdf": "https://prepas.org/ups.php?document=54",
    "programmes/programme_ats-chimie_procedes_2021.pdf": "https://prepas.org/ups.php?document=55",
    "programmes/programme_ats-chimie_info_2021.pdf": "https://prepas.org/ups.php?document=56",
    # Session 2026 : arrêté du 21 juillet 2025, JO du 23 août 2025.
    # Le suffixe _2021 est le créneau d'après 2022, pas l'année du texte.
    "programmes/programme_ats_maths_2021.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/cpge/cpge-adaptation-technicien-superieur-ats/19318-cpge-ats-ingenierie-industrielle-joe-20250823-0195-0001.pdf#page=5",
    "programmes/programme_ats_info_2021.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/cpge/cpge-adaptation-technicien-superieur-ats/19318-cpge-ats-ingenierie-industrielle-joe-20250823-0195-0001.pdf#page=43",
    "programmes/programme_ats_physique_2021.pdf": "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/textes/cpge/cpge-adaptation-technicien-superieur-ats/19318-cpge-ats-ingenierie-industrielle-joe-20250823-0195-0001.pdf#page=47",
}

# Banques externes (BCE, Mines-Ponts…) : documents officiels téléchargeables, décrits dans
# `banques.py`. Fusionnés ici pour que `bellecopie corpus` les traite comme le reste.
from .banques import telechargements as _telechargements_externes  # noqa: E402

CORPUS.update(_telechargements_externes())
