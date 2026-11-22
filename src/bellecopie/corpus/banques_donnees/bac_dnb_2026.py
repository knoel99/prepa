"""Sujets officiels du bac et du DNB vérifiés, session 2026.

Lien seulement : le fichier reste sur le site du ministère. Produit par
``scripts/generer_registre_scolaire.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Bac général",
        "Première",
        "Français (épreuve anticipée écrite)",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-francais-epreuve-anticipee-517283.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 26-AACIRME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-arts-arts-du-cirque-517568.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 26-AAPME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-arts-arts-plastiques-517571.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 26-ACINAME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-arts-cinema-audiovisuel-517574.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 26-ADANME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-arts-danse-517577.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 26-AHDAME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-arts-histoire-des-arts-517580.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 26-AMUSME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-arts-musique-517583.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 26-ATHEME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-arts-theatre-517586.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HGGSP (spécialité) — 26-HGGSPJ1ME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-histoire-geographie-geopolitique-et-sciences-politiq"
        "ues-517592.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HGGSP (spécialité) — 26-HGGSPJ2ME2",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-histoire-geographie-geopolitique-et-sciences-politiq"
        "ues-517778.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HLP (spécialité) — 26-HLPJ1ME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-humanites-litterature-et-philosophie-517595.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HLP (spécialité) — 26-HLPJ2ME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-humanites-litterature-et-philosophie-517781.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "LLCER anglais (spécialité)",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-langues-litteratures-et-cultures-etrangeres-et-regio"
        "nales-anglais-517790.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Amérique du Nord jour 1, jour 1",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-matj1an1-127694.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Amérique du Nord jour 2, jour 2",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-matj2an1-127697.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Antilles, Guyane jour 1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-mathematiques-517718.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Antilles, Guyane jour 2",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-mathematiques-jour-2-517928.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Asie jour 1, jour 1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-mathematiques-jour-1-517442.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Asie jour 2, jour 2",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-mathematiques-jour-2-517439.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Centres étrangers jour 1, jour 1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-mathematiques-jour-1-517247.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Centres étrangers jour 2, jour 2",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-mathematiques-jour-2-517376.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Métropole jour 1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-mathematiques-517598.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Métropole jour 2",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-mathematiques-jour-2-517817.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Polynésie jour 1, jour 1",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-matj1po1-127898.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Polynésie jour 2, jour 2",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-matj2po1-127901.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "NSI (spécialité) — 26-NSIJ1ME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-numerique-et-sciences-informatiques-517601.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "NSI (spécialité) — jour 2",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-numerique-et-sciences-informatiques-jour-2-517820.pd"
        "f",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Philosophie",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-philosophie-517487.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Physique-chimie (spécialité) — 26-PYCJ1ME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-physique-chimie-517604.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Physique-chimie (spécialité) — jour 2",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-physique-chimie-jour-2-517823.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SES (spécialité) — 26-SESJ1ME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-sciences-economiques-et-sociales-517619.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SES (spécialité) — jour 2",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-sciences-economiques-et-sociales-jour-2-517838.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SVT (spécialité) — 26-SVTJ1ME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-sciences-de-la-vie-et-de-la-terre-517607.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SVT (spécialité) — jour 2",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-sciences-de-la-vie-et-de-la-terre-jour-2-517829.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Sciences de l'ingénieur (spécialité) — 26-SCIPCJ1ME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-sciences-de-l-ingenieur-517616.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Sciences de l'ingénieur (spécialité) — jour 2",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-sciences-de-l-ingenieur-jour-2-517835.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "Première",
        "Français (épreuve anticipée écrite)",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-technologique-2026-francais-epreuve-anticipee-517286.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — 26-2tmdcschme1",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-2tmdcschme1-128052.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — 26-2tmdcsmume1",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-2tmdcsmume1-128055.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — 26-2tmdcsthme1",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-2tmdcsthme1-128058.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "ST2S",
        "Épreuves écrites de spécialité hors mathématiques — 26-2scbphme1",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-2scbphme1-128046.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "ST2S",
        "Épreuves écrites de spécialité hors mathématiques — 26-2sst2sme1",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-2sst2sme1-128049.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STHR",
        "Épreuves écrites de spécialité hors mathématiques",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-hreghme1-128118.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques — Antilles, Guyane",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-2dpcmaag1-128262.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques — Métropole La Réunion",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-2dpcmame1-128043.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques — Polynésie",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-2dpcmapo1-127826.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques — Antilles, Guyane",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-tlpcmaag1-128433.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques — Métropole",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-tlpcmame1-128238.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques — Polynésie",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-tlpcmapo1-127949.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Épreuves écrites de spécialité hors mathématiques — 26-TL3BME1",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-tl3bme1-128235.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Épreuves écrites de spécialité hors mathématiques — 26-TLSPCLME1",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-tlspclme1-128241.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STMG",
        "Épreuves écrites de spécialité hors mathématiques — 26-MGDEME1",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-mgdeme1-128184.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STMG",
        "Épreuves écrites de spécialité hors mathématiques — 26-MGMSGNME1",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26-mgmsgnme1-128187.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 26-GENFRDAME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-francais-dictee-amenagee-serie-generale-518399"
        ".pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 26-GENFRDME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-francais-dictee-serie-generale-518393.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 26-GENFRQGCME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-francais-grammaire-et-competences-linguistique"
        "s-comprehension-et_3.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 26-GENFRRME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-francais-redaction-serie-generale-518405.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Histoire-géographie-EMC",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-histoire-geographie-enseignement-moral-et-civi"
        "que-serie-generale_2.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Amérique du Nord",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-mathematiques-serie-generale-516986.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Asie",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-mathematiques-serie-generale-517553.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Centres étrangers",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-mathematiques-serie-generale-518132.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Métropole",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-sciences-serie-generale-518633.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Sciences",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-sciences-serie-generale-518603.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 26-PROFRDAME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-francais-dictee-amenagee-serie-professionnelle"
        "-518402.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 26-PROFRDME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-francais-dictee-serie-professionnelle-518396.p"
        "df",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 26-PROFRQGCME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-francais-grammaire-et-competences-linguistique"
        "s-comprehension-et_2.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 26-PROFRRME1",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-francais-redaction-serie-professionnelle-51840"
        "8.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Histoire-géographie-EMC",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-histoire-geographie-enseignement-moral-et-civi"
        "que-serie.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques — Antilles, Guyane",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-mathematiques-serie-professionnelle-518663.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Sciences",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2026-sciences-serie-professionnelle-518609.pdf",
        lien_seulement=True,
    ),
]
