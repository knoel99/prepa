"""Sujets officiels du bac et du DNB vérifiés, session 2025.

Lien seulement : le fichier reste sur le site du ministère. Produit par
``scripts/generer_registre_scolaire.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Bac général",
        "Première",
        "Français (épreuve anticipée écrite) — 25-FRGEME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-frgeme1v1pdf-112473.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Première",
        "Français (épreuve anticipée écrite) — 25-FRGEME2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-frgeme2v1pdf-112470.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 25-AACIRME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-aacirme1v1pdf-112590.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 25-AAPME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-aapme1v1pdf-112593.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 25-AAPME2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-aapme2v1pdf-112596.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 25-ACINAME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-aciname1v1pdf-112599.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 25-ADANME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-adanme1v1pdf-112602.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 25-AHDAME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-ahdame1v1-01pdf-112605.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 25-AMUSME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-amusme1v1pdf-112608.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts (sept arts) (spécialité) — 25-ATHEME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-atheme1v1pdf-112611.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HGGSP (spécialité) — jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-hggspj1me1v1pdf-112623.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HGGSP (spécialité) — jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-hggspj2me1v1pdf-112626.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HLP (spécialité) — jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-hlpj1me1v1pdf-112629.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "HLP (spécialité) — jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-hlpj2me1v1pdf-112632.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "LLCER anglais (spécialité)",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-llceranme1v1pdf-112557.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (novembre) — Nouvelle Calédonie jour 1, jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matj1nc1v1pdf-123677.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (novembre) — Nouvelle Calédonie jour 2, jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-matj2nc1v1-123674.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (septembre) — Asie jour 1 5 septembre juin",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-matpe4v1pdf-120501.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (septembre) — Métropole jour 1 9 septembre juin, jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matj1me3v1pdf-120399.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (septembre) — Métropole jour 2 10 septembre juin, jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matj2me3v1pdf-120402.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) (septembre) — Polynésie jour 1, jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matj1po3v1pdf-120525.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Amérique du Nord jour 1, jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matj1an1v2v1pdf-113043.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Amérique du Nord jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matpe2v1-1pdf-113046.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Asie jour 1, jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matj1ja1v1pdf-113103.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Asie jour 2, jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matj2ja1v1pdf-113106.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Centres étrangers jour 1, jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-matj1g11v2v1-123785.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Centres étrangers jour 2, jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-matj2g11v2v1-123782.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Métropole jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matj1me1v1pdf-112641.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Métropole jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matj2me1v1pdf-112644.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Polynésie jour 1, jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matj1po1v1pdf-112962.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Mathématiques (spécialité) — Polynésie jour 2, jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-matj2po1v1pdf-112965.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "NSI (spécialité) — jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-nsij1me1v1-1pdf-112647.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "NSI (spécialité) — jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-nsij2me1v1pdf-112650.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Philosophie — 25-PHGEME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-phgeme1v1pdf-112464.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Philosophie — 25-PHGEME2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-phgeme2v1pdf-112461.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Physique-chimie (spécialité) — jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-pycj1me1v1pdf-112653.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Physique-chimie (spécialité) — jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-pycj2me1v2pdf-112656.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Physique-chimie (spécialité) — jour 2 (2)",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-pycj2me4v1pdf-112659.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SES (spécialité) — jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-sesj1me1v1pdf-112668.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SES (spécialité) — jour 1 (2)",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-sesj1me2v1pdf-112671.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SES (spécialité) — jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-sesj2me1v1pdf-112674.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SVT (spécialité) — jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-svtj1me1v1pdf-112677.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "SVT (spécialité) — jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-svtj2me1v1pdf-112680.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Sciences de l'ingénieur (spécialité) — jour 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-scipcj1me1v1pdf-112662.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Sciences de l'ingénieur (spécialité) — jour 2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-scipcj2me1v2pdf-112665.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "Première",
        "Français (épreuve anticipée écrite) — 25-FRANTEME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-franteme1v1pdf-112518.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "Première",
        "Français (épreuve anticipée écrite) — 25-FRANTEME2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-franteme2v1pdf-112521.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — 25-2tmdcschme1v1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-2tmdcschme1v1pdf-112506.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — 25-2tmdcsmume1v1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-2tmdcsmume1v1pdf-112509.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Épreuves écrites de spécialité hors mathématiques — 25-2tmdcsthme1v1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-2tmdcsthme1v1pdf-112512.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "ST2S",
        "Épreuves écrites de spécialité hors mathématiques — 25-2scbphme1v1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-2scbphme1v1pdf-112500.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "ST2S",
        "Épreuves écrites de spécialité hors mathématiques — 25-2sst2sme1v1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-2sst2sme1v1pdf-112503.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STHR",
        "Épreuves écrites de spécialité hors mathématiques",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-hreghme1v1pdf-112524.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques — Métropole — Antilles-Guyane",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-2dpcmame1v1pdf-112497.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Mathématiques — Polynésie",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-2dpcmapo1v1-1pdf-112902.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques (novembre)",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-tl3bnc1v1-123863.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques (septembre)",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-tl3bme3v1pdf-120606.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques — Métropole — Antilles-Guyane Biotechnologies",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-tl3bme1v1pdf-112542.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Mathématiques — Polynésie Biotechnologies",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-tl3bpo1v1pdf-113007.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STL",
        "Épreuves écrites de spécialité hors mathématiques",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-tlspclme1v1pdf-112548.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STMG",
        "Épreuves écrites de spécialité hors mathématiques — 25-MGDEME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-mgdeme1v2v2pdf-112527.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STMG",
        "Épreuves écrites de spécialité hors mathématiques — 25-MGMSGNME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25-mgmsgnme1v1pdf-112530.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "Toutes séries",
        "Philosophie — 25-PHTEME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-phteme1v1pdf-112536.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "Toutes séries",
        "Philosophie — 25-PHTEME2",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25-phteme2v1pdf-112539.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 25-GENFRDAME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25genfrdame1v1pdf-116886.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 25-GENFRDME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25genfrdme1v1pdf-116889.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 25-GENFRQGCME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25genfrqgcme1v1pdf-116892.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Français — 25-GENFRRME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25genfrrme1v1pdf-116871.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Histoire-géographie-EMC",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25genhgemcme1v3pdf-116931.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques (décembre)",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25genmatnc1pdf-123500.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques (septembre)",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25genmatmeag3pdf-117069.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Amérique du Nord",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25genmatan1pdf-116751.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Asie",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25genmataa1v1pdf-116781.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Centres étrangers groupe 1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25genmatg11v1pdf-116826.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Métropole — Antilles-Guyane",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25genmatmeag1pdf-125624.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques — Polynésie",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25genmatpo1v1pdf-116982.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Sciences",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25genscmeag1pdf-116934.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 25-PROFRDAME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25profrdame1-dictee-amenageev1-1pdf-116874.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 25-PROFRDME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25profrdme1-dicteev1pdf-116877.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 25-PROFRQGCME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25profrqgcme1-questionsv1pdf-116880.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Français — 25-PROFRRME1",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25profrrme1-redactionv1pdf-116883.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Histoire-géographie-EMC",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25prohgemcme1pdf-116925.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques (décembre)",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25promatnc1pdf-123521.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques (septembre)",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25promatmeag3pdf-117060.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques — Métropole — Antilles-Guyane",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25promatmeag1pdf-125627.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques — Polynésie",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/25promatpo1pdf-116976.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Sciences",
        2025,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "25proscmeag1v1pdf-116928.pdf",
        lien_seulement=True,
    ),
]
