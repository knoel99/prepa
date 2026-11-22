"""Sujets officiels du bac et du DNB vérifiés, session 2022.

Lien seulement : le fichier reste sur le site du ministère. Produit par
``scripts/generer_registre_scolaire.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Bac général",
        "Première",
        "Français (épreuve anticipée écrite)",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-frgeme2pdf-96429.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 22-AACIRME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-technologique-2022-arts-arts-du-cirquepdf-96108.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 22-AAPME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-arts-arts-plastiques-1142150pdf-96312.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 22-ACINAME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-arts-cin-ma-audiovisuel-1142180pdf-96315.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 22-ADANME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-arts-danse-1142600pdf-96318.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 22-AHDAME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-arts-histoire-des-arts-1142210pdf-96321.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 22-AMUSME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-arts-musique-1142240pdf-96324.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 22-ATHEME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-arts-th-tre-1142270pdf-96327.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HGGSP (spécialité) — jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-histoire-g-ographie-g-opolitique-et-sciences-politiques"
        "-1142300pdf-96333.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HGGSP (spécialité) — jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-histoire-g-ographie-g-opolitique-et-sciences-politiques"
        "-preuve-du-12-mai-2022-114311pdf-96336.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HLP (spécialité) — jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-humanit-s-litt-rature-et-philosophie-1142330pdf-96339.p"
        "df",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HLP (spécialité) — jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-humanit-s-litt-rature-et-philosophie-preuve-du-12-mai-2"
        "022-114314pdf-96342.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "LLCER anglais (spécialité)",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-langues-litt-ratures-et-cultures-trang-res-et-r-gionale"
        "s-anglais-preuve-du-12-mai-2022-114323pdf-96351.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (octobre) — Nouvelle-Calédonie sujet 1, jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-matj1nc1pdf-96735.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (octobre) — Nouvelle-Calédonie sujet 2, jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-matj2nc1pdf-96813.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (septembre) — Amérique du Sud sujet 1, jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-matj1as1pdf-97182.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (septembre) — Amérique du Sud sujet 2, jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-matj2as1pdf-97185.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane sujet 1, jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-matj1me3pdf-97047.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane sujet 2, jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-matj2me3pdf-97083.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Amérique du Nord sujet 1, jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "sujet22-matj1an10522-v2pdf-96879.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Amérique du Nord sujet 2, jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "sujet22-matj2an10522-v2pdf-96909.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Asie sujet 1, jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "bg-asiemathsjour-1sujet-22matj1ja1pdf-96789.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Asie sujet 2, jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "bg-asiemathsjour-2sujet-22matj2ja1pdf-96837.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Centres étrangers sujet 1, jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-matj1g11pdf-100098.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Centres étrangers sujet 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-matj2g11pdf-100101.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Métropole Antilles-Guyane sujet 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-math-matiques-1142360pdf-96390.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Métropole Antilles-Guyane sujet 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-math-matiques-preuve-du-12-mai-2022-114335pdf-96393.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Métropole Antilles-Guyane sujet 2 (2)",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "additif-l-preuve-de-math-matiques-du-12-mai-2022-114338pdf-96309.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Polynésie sujet 1, jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-math-matiques-pf-jour-1-114752pdf-96276.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Polynésie sujet 2, jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-math-matiques-pf-jour-2-114755pdf-96279.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "NSI (spécialité) — jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-num-rique-et-sciences-informatiques-1142420pdf-96396.pd"
        "f",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "NSI (spécialité) — jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-num-rique-et-sciences-informatiques-preuve-du-12-mai-20"
        "22-114344pdf-96399.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Philosophie",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-phgeme1pdf-96432.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Physique-chimie (spécialité) — jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-physique-chimie-1142450pdf-96402.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Physique-chimie (spécialité) — jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-physique-chimie-preuve-du-12-mai-2022-114347pdf-96405.p"
        "df",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SES (spécialité) — jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-sciences-conomiques-et-sociales-1142510pdf-96408.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SES (spécialité) — jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-sciences-conomiques-et-sociales-preuve-du-12-mai-2022-1"
        "14353pdf-96411.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SVT (spécialité) — jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-sciences-de-la-vie-et-de-la-terre-1142540pdf-96414.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SVT (spécialité) — jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-sciences-de-la-vie-et-de-la-terre-preuve-du-12-mai-2022"
        "-114356pdf-96417.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Sciences de l'ingénieur (spécialité) — jour 1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-sciences-de-l-ing-nieur-1142480pdf-96420.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Sciences de l'ingénieur (spécialité) — jour 2",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-g-n-ral-2022-sciences-de-l-ing-nieur-preuve-du-12-mai-2022-114350pdf"
        "-96423.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "Première",
        "Français (épreuve anticipée écrite)",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-franteme1pdf-96426.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — s2tmd culture et sciences "
        "chor graphiques",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-s2tmd-culture-et-sciences-chor-graphiques-preuve-"
        "du-11-mai-2022pdf-96111.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — s2tmd culture et sciences musicales",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-s2tmd-culture-et-sciences-musicales-preuve-du-11-"
        "mai-2022pdf-96114.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — s2tmd culture et sciences th trales",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-s2tmd-culture-et-sciences-th-trales-preuve-du-11-"
        "mai-2022pdf-96117.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "ST2S",
        "Épreuves écrites de spécialité hors mathématiques — st2s chimie biologie et "
        "physiopathologie humaines",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-st2s-chimie-biologie-et-physiopathologie-humaines"
        "pdf-96120.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "ST2S",
        "Épreuves écrites de spécialité hors mathématiques — st2s sciences et "
        "techniques sanitaires et sociales",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-st2s-sciences-et-techniques-sanitaires-et-sociale"
        "s-preuve-du-12-mai-2022pdf-96123.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STHR",
        "Épreuves écrites de spécialité hors mathématiques",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-sthr-conomie-et-gestion-h-teli-repdf-96132.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques (octobre)",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "22-2dpcmanc1pcmpdf-96936.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques (septembre)",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-2dpcmame3pdf-97140.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques — Métropole — La Réunion",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-sti2d-physique-chimie-et-math-matiquespdf-96147.p"
        "df",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques — Polynésie",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-sti2d-ing-nierie-innovation-et-d-veloppement-dura"
        "ble-physique-chimie-et-math-matiques-pfpdf-96225.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques (octobre)",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-tl3bnc1pdf-96957.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques (septembre)",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-tl3bme3pdf-97125.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques — Mayotte mai",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-stl-physique-chimie-et-math-matiques-mayottepdf-9"
        "6195.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques — Métropole — Antilles-Guyane Biotechnologies",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-stl-biochimie-biologie-et-biotechnologiespdf-9615"
        "0.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques — Polynésie Biotechnologies",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-stl-biochimie-biologie-et-biotechnologies-pf-1148"
        "03pdf-96231.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Épreuves écrites de spécialité hors mathématiques",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-stl-sciences-physiques-et-chimiques-en-laboratoir"
        "epdf-96156.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STMG",
        "Épreuves écrites de spécialité hors mathématiques — 22-MGDEME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-stmg-droit-et-conomie-preuve-du-12-mai-2022pdf-96"
        "159.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STMG",
        "Épreuves écrites de spécialité hors mathématiques — 22-MGMSGNME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-stmg-management-sciences-de-gestion-et-num-riquep"
        "df-96162.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "Toutes séries",
        "Philosophie",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22-phteme1-pdf-96435.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 22-GENFRDME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "dnb22genfrdicteme1pdf-96018.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 22-GENFRQGCME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "22genfrqgcme1pdf-100173.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 22-GENFRRME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "dnb22genfrredacme1pdf-96015.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Histoire-géographie-EMC",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "dnb22genhgemcme2pdf-96012.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques (novembre)",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22genmatas1pdf-100167.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Amérique du Nord",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22genmatan1pdf-98091.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Asie",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22genmataa1pdf-98133.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Centres étrangers",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22genmatg113pdf-98196.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Métropole — La Réunion Antilles — Guyane",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "dnb22genmatmeagpdf-96468.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Nouvelle-Calédonie février",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22gennc1-mathpdf-98163.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Polynésie",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/22genmatpo1pdf-98247.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Sciences",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "dnb22genscmeagpdf-96474.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 22-PROFRDME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "dnb22profrdicteme1pdf-96009.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 22-PROFRQGCME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "dnb22profrgramcomprme1pdf-96006.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 22-PROFRRME1",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "dnb22profrrme1pdf-96003.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Histoire-géographie-EMC",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "dnb22prohgemcme1pdf-96000.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques (décembre)",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "22pronc1-mathspdf-98184.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques — Métropole — Antilles-Guyane série professionnelle",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "dnb22promatmeagpdf-96471.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques — Polynésie série professionnelle juin",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/2022promatpo1pdf-98226.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Sciences",
        2022,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "dnb22proscmeagpdf-96477.pdf",
        lien_seulement=True,
    ),
]
