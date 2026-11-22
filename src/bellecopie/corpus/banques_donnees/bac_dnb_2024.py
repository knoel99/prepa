"""Sujets officiels du bac et du DNB vérifiés, session 2024.

Lien seulement : le fichier reste sur le site du ministère. Produit par
``scripts/generer_registre_scolaire.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Bac général",
        "Première",
        "Français (épreuve anticipée écrite)",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-frgeme1v1-0pdf-106293.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 24-AACIRME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "sujetbcgartscirque24-aacirme1v1-0pdf-106191.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 24-AAPME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-aapme1v1-0pdf-106194.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 24-ACINAME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-aciname1v1-0pdf-106197.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 24-ADANME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "sujetbcgartsdanse24-adanme1v1-0pdf-106200.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 24-AHDAME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-ahdame1v2-0pdf-106203.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 24-AMUSME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24-amusme1v1pdf-106206.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 24-ATHEME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-atheme1v1-0pdf-106209.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HGGSP (spécialité) — jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-hggspj1me1v1-0pdf-106215.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HGGSP (spécialité) — jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-hggspj2me1v1-0pdf-106242.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HLP (spécialité) — jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-hlpj1me1v1-0pdf-106218.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HLP (spécialité) — jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-hlpj2me1v1-0pdf-106245.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "LLCER anglais (spécialité)",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-llceranme1v1-0pdf-106254.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24-matj1me3pdf-110613.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24-matj2me3pdf-110616.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Amérique du Nord jour 1, jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24matj1an1v1pdf-106629.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Amérique du Nord jour 2, jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-matj2an1v1pdf-106665.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Asie jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-matj1ja1v1pdf-106704.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Asie jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-matj2ja1v1pdf-106707.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Centres étrangers jour 1, jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "sujetbglmathematiques24-matj1g11v1pdf-106437.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Centres étrangers jour 2, jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "sujetbglmathematiques24-matj2g11v1pdf-106476.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Métropole, Antilles-Guyane jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-matj1me1v1-0pdf-106221.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Métropole, Antilles-Guyane jour 2, jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-matj2me2v1pdf-106281.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Polynésie jour 1, jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-matj1po1v1pdf-106512.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Polynésie jour 2, jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-matj2po1v1pdf-106545.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "NSI (spécialité) — jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-nsij1me1v2-0pdf-106224.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "NSI (spécialité) — jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-nsij2me1v1-0pdf-106260.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Philosophie",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-phgeme1v1-0pdf-106296.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Physique-chimie (spécialité) — jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-pycj1me1v1-0pdf-106227.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Physique-chimie (spécialité) — jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-pycj2me1v1-0pdf-106263.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SES (spécialité) — jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-sesj1me1sujv1-0pdf-106233.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SES (spécialité) — jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-sesj2me1sujv1-0pdf-106269.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SVT (spécialité) — jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-svtj1me1v1-0pdf-106236.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SVT (spécialité) — jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-svtj2me1v1-0pdf-106272.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Sciences de l'ingénieur (spécialité) — jour 1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-scipcj1me1v1-0pdf-106230.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Sciences de l'ingénieur (spécialité) — jour 2",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-scipcj2me1v1-0pdf-106266.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "Première",
        "Français (épreuve anticipée écrite)",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-franteme1v2v1-0pdf-106356.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — 24-2tmdcschme1v1-0",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-2tmdcschme1v1-0pdf-106311.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — 24-2tmdcsmume1v1-0",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-2tmdcsmume1v1-0pdf-106314.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — 24-2tmdcsthme1v1-0",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-2tmdcsthme1v1-0pdf-106317.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "ST2S",
        "Épreuves écrites de spécialité hors mathématiques — 24-2scbphme1v1-0",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-2scbphme1v1-0pdf-106308.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "ST2S",
        "Épreuves écrites de spécialité hors mathématiques — 24-2sst2sme1v1-0",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-2sst2sme1v1-0pdf-106344.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STHR",
        "Épreuves écrites de spécialité hors mathématiques",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-hreghme1sujetv1-01pdf-106320.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques (septembre)",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24-2dpcmame3pdf-110544.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques — Métropole — Antilles-Guyane",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-2dpcmame1v1-0pdf-106305.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques — Polynésie",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-2dpcmapo1v1pdf-106572.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques (septembre)",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-tlpcmame3v1pdf-110667.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques — Métropole — Antilles-Guyane Biotechnologies",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-tl3bme1v1-0pdf-106350.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques — Polynésie Biotechnologies",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24-tl3bpo1v1pdf-106617.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Épreuves écrites de spécialité hors mathématiques",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-tlspclme1v1-0pdf-106353.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STMG",
        "Épreuves écrites de spécialité hors mathématiques — 24-MGDEME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-mgdeme1sujv4v2-0pdf-106347.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STMG",
        "Épreuves écrites de spécialité hors mathématiques — 24-MGMSGNME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-mgmsgnme1v1-0pdf-106323.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "Toutes séries",
        "Philosophie",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24-phteme1v1-0pdf-106299.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 24-GENFRDAME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24genfrdame1v1pdf-110292.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 24-GENFRDME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24genfrdme1v1pdf-110295.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 24-GENFRQGCME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24genfrqgcme1v1pdf-110286.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 24-GENFRRME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24genfrrme1v11pdf-110289.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Histoire-géographie-EMC",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24genhgemcme1pdf-110313.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques (décembre)",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24genmatas1pdf-110256.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques (septembre) — Métropole — Antilles-Guyane",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24genmatmeag3pdf-110403.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques (septembre) — Polynésie septembre",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24genmatpo3pdf-110778.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Amérique du Nord",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24genmatan1pdf-110229.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Asie",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24genmataa1pdf-110271.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Centres étrangers",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24genmatg11pdf-110466.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Métropole — Antilles-Guyane 1 er juillet",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24genmatmeag1pdf-110346.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Polynésie",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24genmatpo1pdf-110511.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Sciences",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24genscmeag1pdf-110355.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 24-GENFRDAAG1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24profrdame1pdf-110298.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 24-PROFRDME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24profrdme1pdf-110301.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 24-PROFRQGCME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24profrqgcme1pdf-110304.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 24-PROFRRME1",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24profrrme1pdf-110307.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Histoire-géographie-EMC",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24prohgemcme1v1pdf-110310.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques (septembre) — Métropole — Antilles-Guyane voie professionnelle",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24promatmeag3pdf-110406.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques (septembre) — Polynésie voie professionnelle",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24promatpo3pdf-110781.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques — Métropole — Antilles-Guyane voie professionnelle 1er juin",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "24promatmeag1pdf-110349.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques — Polynésie voie professionnelle",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24promatpo1pdf-110514.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Sciences",
        2024,
        "https://eduscol.education.gouv.fr/sites/default/files/document/24proscmeag1pdf-110352.pdf",
        lien_seulement=True,
    ),
]
