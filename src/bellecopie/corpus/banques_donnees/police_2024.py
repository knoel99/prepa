"""Sujets de la police nationale vérifiés, session 2024.

Lien seulement : le fichier reste sur www.police-nationale.interieur.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Police",
        "Commissaire",
        "Culture générale (sur un sujet d'ordre général)",
        2024,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/"
        "2024_cre_ext_et_ext_special_sujet_culture_generale.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Commissaire",
        "droit administratif général ou libertés publiques",
        2024,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/"
        "2024_cre_ext_et_ext_special_sujet_compostion_droit_administratif_general_liber"
        "te_publiques_droit_de_union_europeenne.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Commissaire",
        "droit pénal ou procédure pénale",
        2024,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/"
        "2024_cre_ext_et_ext_special_sujet_composition_droit_penal_general_procedure_pe"
        "nale.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Commissaire",
        "résolution de cas pratique",
        2024,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/2024_cre_ext_et_ext_special_sujet_cas%20pratique.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Gardien de la paix",
        "cas pratique — sujet cas pratique",
        2024,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-05/2024%20gpx%20commun%20sujet%20cas%20pratique.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Gardien de la paix",
        "cas pratique — sujet cas pratique 2",
        2024,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-05/2024_session_sept_gpx_commun_sujet_cas_pratique.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Officier",
        "droit pénal général et procédure pénale",
        2024,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-05/"
        "2024_off_ext_sujet_droit_p%C3%A9nal_procedure_penale.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Officier",
        "résolution de cas pratiques",
        2024,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "2024-08/2024_off_ext_et_premier_interne_sujet_cas%20pratique.pdf",
        lien_seulement=True,
    ),
]
