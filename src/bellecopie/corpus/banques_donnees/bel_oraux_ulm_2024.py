"""Épreuves orales B/L de 2024, calendrier et rapports du jury de l’ENS-PSL."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_CALENDRIER = "https://www.ens.psl.eu/sujets-des-epreuves-orales-du-concours-bl-session-2024"
_SOMMAIRE = (
    "https://www.ens.psl.eu/rapports-et-sujets-du-concours-2024-section-des-lettres-groupe-bl"
)

# Les dates des supports de langue sont celles de leur publication au calendrier.
# Chaque commission renvoie au rapport que le jury lui consacre.
EPREUVES = [
    EpreuveExterne(
        "BEL",
        "BL",
        f"{matiere} — {seance}",
        2024,
        f"{_PSL}/{fichier}",
        f"{_PSL}/2024_bl_rapport_oral_{rapport}.pdf",
    )
    for matiere, rapport, seances in (
        (
            "Anglais (oral)",
            "anglais_epreuve_commune",
            (
                ("10 juin", "bl_sujets_oraux_anglais_10062024.pdf"),
                ("11 juin", "bl_sujets_oraux_anglais_11062024.pdf"),
                ("12 juin", "bl_sujets_oraux_anglais_12062024.pdf"),
                ("13 juin", "bl_sujets_oraux_anglais_13062024.pdf"),
            ),
        ),
        (
            "Espagnol (oral)",
            "espagnol_epreuve_commune_et_a_option",
            (
                ("17 juin, sujet 1", "bl_sujets_oraux_espagnol_1_17062024.pdf"),
                ("17 juin, sujet 2", "bl_sujets_oraux_espagnol_2_17062024.pdf"),
                ("20 juin", "bl_sujets_oraux_espagnol_20062024.pdf"),
            ),
        ),
        (
            "Français (oral)",
            "francais",
            (
                ("10 juin", "bl_sujets_oraux_francais_10062024.pdf"),
                ("11 juin", "bl_sujets_oraux_francais_11062024.pdf"),
                ("12 juin", "bl_sujets_oraux_francais_12062024.pdf"),
                ("13 juin", "bl_sujets_oraux_francais_13062024.pdf"),
                ("14 juin", "bl_sujets_oraux_francais_14062024.pdf"),
            ),
        ),
        (
            "Histoire contemporaine (oral, tronc commun)",
            "histoire",
            (
                ("10 juin", "bl_sujets_oraux_histoire_10062024.pdf"),
                ("11 juin", "bl_sujets_oraux_histoire_11062024.pdf"),
                ("12 juin", "bl_sujets_oraux_histoire_12062024.pdf"),
                ("17 juin", "bl_sujets_oraux_histoire_17062024.pdf"),
                ("18 juin", "bl_sujets_oraux_histoire_18062024.pdf"),
                ("19 juin", "bl_sujets_oraux_histoire_19062024.pdf"),
                ("20 juin", "bl_sujets_oraux_histoire_20062024.pdf"),
                ("21 juin", "bl_sujets_oraux_histoire_21062024.pdf"),
            ),
        ),
        (
            "Italien (oral, tronc commun)",
            "italien_epreuve_commune",
            (("18 juin", "bl_sujets_oraux_italien_18062024.pdf"),),
        ),
        ("Latin (oral, option)", "latin", (("10 juin", "bl_sujets_oraux_latin_10062024.pdf"),)),
        (
            "Mathématiques (oral, tronc commun)",
            "mathematiques",
            (
                ("12 juin", "bl_sujets_oraux_mathematiques_12062024.pdf"),
                ("13 juin, planche 1", "bl_sujets_oraux_mathematiques_1_13062024.pdf"),
                ("13 juin, planche 2", "bl_sujets_oraux_mathematiques_2_13062024.pdf"),
                ("15 juin, planche 1", "bl_sujets_oraux_mathematiques_1_14062024.pdf"),
                ("15 juin, planche 2", "bl_sujets_oraux_mathematiques_2_14062024.pdf"),
                ("18 juin, planche 1", "bl_sujets_oraux_mathematiques_1_18062024.pdf"),
                ("18 juin, planche 2", "bl_sujets_oraux_mathematiques_2_18062024.pdf"),
                ("19 juin, planche 1", "bl_sujets_oraux_mathematiques_1_19062024.pdf"),
                ("19 juin, planche 2", "bl_sujets_oraux_mathematiques_2_v2_19062024.pdf"),
                ("21 juin, planche 1", "bl_sujets_oraux_mathematiques_1_21062024.pdf"),
                ("21 juin, planche 2", "bl_sujets_oraux_mathematiques_2_21062024.pdf"),
            ),
        ),
        (
            "Philosophie (oral, tronc commun)",
            "philosophie",
            (
                ("10 juin", "bl_sujets_oraux_philosophie_10062024.pdf"),
                ("12 juin", "bl_sujets_oraux_philosophie_12062024.pdf"),
                ("13 juin", "bl_sujets_oraux_philosophie_13062024.pdf"),
                ("17 juin", "bl_sujets_oraux_philosophie_17062024.pdf"),
            ),
        ),
        (
            "Sociologie (oral commun)",
            "sociologie_epreuve_commune",
            (
                ("12 juin, dossier 2", "bl_sujets_oraux_sociologie_2_12062024.pdf"),
                ("12 juin, dossier 3", "bl_sujets_oraux_sociologie_3_12062024.pdf"),
                ("12 juin, dossier 4", "bl_sujets_oraux_sociologie_4_12062024.pdf"),
                ("14 juin, dossier 1", "bl_sujets_oraux_sociologie_1_14062024.pdf"),
                ("14 juin, dossier 2", "bl_sujets_oraux_sociologie_2_14062024.pdf"),
                ("19 juin, dossier 3", "bl_sujets_oraux_sociologie_tc_3_19062024.pdf"),
                ("21 juin, dossier 1", "bl_sujets_oraux_sociologie_tc1_21062024.pdf"),
                ("21 juin, dossier 2", "bl_sujets_oraux_sociologie_tc2_21062024.pdf"),
            ),
        ),
        (
            "Sociologie (oral option)",
            "sociologie_option",
            (
                ("13 juin, billet 1", "bl_sujets_oraux_sociologie_opt_1_13062024.pdf"),
                ("13 juin, billet 2", "bl_sujets_oraux_sociologie_opt_2_13062024.pdf"),
                ("13 juin, billet 3", "bl_sujets_oraux_sociologie_opt_3_13062024.pdf"),
                ("13 juin, billet 4", "bl_sujets_oraux_sociologie_opt_4_13062024.pdf"),
                ("20 juin, billet 1", "bl_sujets_oraux_sociologie_opt_1_20062024.pdf"),
                ("20 juin, billet 2", "bl_sujets_oraux_sociologie_opt_2_20062024.pdf"),
                ("20 juin, billet 3", "bl_sujets_oraux_sociologie_opt_3_20062024.pdf"),
            ),
        ),
        (
            "Économie (oral commun)",
            "economie_epreuve_commune",
            (
                ("10 juin, dossier 1", "bl_sujets_oraux_economie_1_10062024.pdf"),
                ("11 juin, dossier 3", "bl_sujets_oraux_economie_tc_3_11062024.pdf"),
                ("14 juin, dossier 1", "bl_sujets_oraux_economie_1_14062024.pdf"),
                ("20 juin", "bl_sujets_oraux_economie_tc_20062024.pdf"),
            ),
        ),
        (
            "Économie (oral option)",
            "economie_option",
            (
                ("13 juin", "bl_sujets_oraux_economie_opt_13062024.pdf"),
                ("17 juin, billet 1", "bl_sujets_oraux_economie_opt_1_17062024.pdf"),
                ("17 juin, billet 2", "bl_sujets_oraux_economie_opt_2_17062024.pdf"),
                ("17 juin, billet 3", "bl_sujets_oraux_economie_opt_3_17062024.pdf"),
                ("18 juin", "bl_sujets_oraux_economie_opt_1_18062024.pdf"),
                ("20 juin, billet 1", "bl_sujets_oraux_economie_opt_1_20062024.pdf"),
                ("20 juin, billet 2", "bl_sujets_oraux_economie_opt_2_20062024.pdf"),
            ),
        ),
    )
    for seance, fichier in seances
]

# L’ENS maintient l’entrée du calendrier, mais ces onze liens PDF répondent 404.
# Le calendrier reste consultable et seul le rapport entre dans les téléchargements.
EPREUVES += [
    EpreuveExterne(
        "BEL",
        "BL",
        matiere,
        2024,
        _CALENDRIER,
        f"{_PSL}/2024_bl_rapport_oral_{rapport}.pdf",
        sujet_provenance=f"Le lien du calendrier vers {fichier} renvoie HTTP 404.",
    )
    for matiere, fichier, rapport in (
        (
            "Économie (oral commun) — 10 juin, dossier 2",
            "bl_sujets_oraux_economie_2_10062024.pdf",
            "economie_epreuve_commune",
        ),
        (
            "Économie (oral commun) — 11 juin, dossier 1",
            "bl_sujets_oraux_economie_tc_1_11062024.pdf",
            "economie_epreuve_commune",
        ),
        (
            "Économie (oral commun) — 11 juin, dossier 2",
            "bl_sujets_oraux_economie_tc_2_11062024.pdf",
            "economie_epreuve_commune",
        ),
        (
            "Économie (oral commun) — 12 juin, dossier 1",
            "bl_sujets_oraux_economie_1_12062024.pdf",
            "economie_epreuve_commune",
        ),
        (
            "Économie (oral commun) — 12 juin, dossier 2",
            "bl_sujets_oraux_economie_2_12062024.pdf",
            "economie_epreuve_commune",
        ),
        (
            "Économie (oral commun) — 12 juin, dossier 3",
            "bl_sujets_oraux_economie_3_12062024.pdf",
            "economie_epreuve_commune",
        ),
        (
            "Sociologie (oral commun) — 12 juin, dossier 1",
            "bl_sujets_oraux_sociologie_1_12062024.pdf",
            "sociologie_epreuve_commune",
        ),
        (
            "Économie (oral commun) — 14 juin, dossier 2",
            "bl_sujets_oraux_economie_2_14062024.pdf",
            "economie_epreuve_commune",
        ),
        ("Français (oral) — 15 juin", "bl_sujets_oraux_francais_15062024.pdf", "francais"),
        (
            "Sociologie (oral commun) — 19 juin, dossier 1",
            "bl_sujets_oraux_sociologie_tc_1_19062024.pdf",
            "sociologie_epreuve_commune",
        ),
        (
            "Sociologie (oral commun) — 19 juin, dossier 2",
            "bl_sujets_oraux_sociologie_tc_2_19062024.pdf",
            "sociologie_epreuve_commune",
        ),
    )
]

# Le rapport de philosophie publie dix autres billets à la page 7.
EPREUVES += [
    EpreuveExterne(
        "BEL",
        "BL",
        "Philosophie (oral, tronc commun) — 15 juin",
        2024,
        f"{_PSL}/bl_sujets_oraux_philosophie_14062024.pdf",
        f"{_PSL}/2024_bl_rapport_oral_philosophie.pdf",
        sujet_provenance=(
            "La garde du feuillet indique le 15 juin. Le calendrier de l’ENS le classe au 14 juin."
        ),
    ),
    EpreuveExterne(
        "BEL",
        "BL",
        "Philosophie (oral, tronc commun) — Autres tirages du jury",
        2024,
        f"{_PSL}/2024_bl_rapport_oral_philosophie.pdf#page=7",
        f"{_PSL}/2024_bl_rapport_oral_philosophie.pdf",
        sujet_provenance=(
            "Le jury reproduit les deux sujets de chacun de ces dix billets dans "
            "son rapport, page 7."
        ),
    ),
]

# Quand le sommaire est la seule source de l’épreuve, il reste un lien HTML.
# Le rapport conserve sa fonction propre même quand il identifie les textes du tirage.
EPREUVES += [
    EpreuveExterne(
        "BEL",
        "BL",
        "Allemand (oral, option)",
        2024,
        _SOMMAIRE,
        f"{_PSL}/2024_bl_rapport_oral_allemand_epreuve_a_option.pdf",
        sujet_provenance=(
            "Sommaire institutionnel de l’épreuve. Le rapport identifie le texte "
            "proposé à l’unique candidat."
        ),
    ),
    EpreuveExterne(
        "BEL",
        "BL",
        "Allemand (oral, tronc commun)",
        2024,
        _SOMMAIRE,
        f"{_PSL}/2024_bl_rapport_oral_allemand_epreuve_commune.pdf",
        sujet_provenance=(
            "Sommaire institutionnel de l’épreuve. Le jury dénombre quatre "
            "candidats et deux textes de presse."
        ),
    ),
    EpreuveExterne(
        "BEL",
        "BL",
        "Anglais (oral, option)",
        2024,
        _SOMMAIRE,
        None,
        sujet_provenance=(
            "La rubrique annonce les sujets et le rapport. Les libellés n’ont pas "
            "d’hyperlien dans le sommaire."
        ),
    ),
    EpreuveExterne(
        "BEL",
        "BL",
        "Chinois (oral, tronc commun)",
        2024,
        _SOMMAIRE,
        f"{_PSL}/2024_bl_rapport_oral_chinois_epreuve_commune.pdf",
        sujet_provenance=(
            "Sommaire institutionnel de l’épreuve. Le jury décrit l’article sur le "
            "tourisme en Chine, publié le 7 juin 2024 et proposé à l’unique "
            "candidat."
        ),
    ),
    EpreuveExterne(
        "BEL",
        "BL",
        "Géographie (oral, option)",
        2024,
        f"{_PSL}/2024_bl_sujets_oral_geographie.pdf",
        f"{_PSL}/2024_bl_rapport_oral_geographie_epreuve_a_option.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "BL",
        "Russe (oral, tronc commun)",
        2024,
        _SOMMAIRE,
        None,
        sujet_provenance=(
            "La rubrique du rapport n’a pas d’hyperlien. Les tirages effectifs restent à établir."
        ),
    ),
]
