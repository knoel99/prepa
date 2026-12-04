"""Fascicules des épreuves orales A/L de l’ENS-PSL, session 2026."""

from ..banques import DocumentComplementaire, EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"

_RAPPORT_GREC = "2026_al_rapport_oral_grec_ancien_option.pdf"
_BILLET_PLOUTOS = DocumentComplementaire(
    "sujet",
    "Exemple de billet publié par le jury et son corrigé (Aristophane, Ploutos)",
    "https://sujet-corriges.ai/epreuves/bel_al_grec-oral-option-exemple-du-jury-ploutos_2026?doc=corrige&mode=guide",
)

_RAPPORT_PLUTARQUE = "2026_al_rapport_oral_grec_tronc_commun_traduction_commentaire.pdf"
_RAPPORT_CHARITON = "2026_al_rapport_oral_grec_tronc_commun_textes_antiques.pdf"
_LECTEUR = "https://sujet-corriges.ai/epreuves"
_PLUTARQUE = DocumentComplementaire(
    "sujet",
    "Exemple de billet du jury et son corrigé (Plutarque, Les noces de la veuve)",
    f"{_LECTEUR}/bel_al_grec-oral-tronc-commun-exemple-du-jury-les-noces-de-la-veuve_2026"
    "?doc=corrige&mode=guide",
)
_CHARITON_EURIPIDE = DocumentComplementaire(
    "sujet",
    "Exemple de traduction de Chariton et de commentaire d’Euripide publié par le jury",
    f"{_LECTEUR}/bel_al_grec-oral-textes-antiques-exemple-du-jury-chariton-et-euripide_2026"
    "?doc=corrige&mode=guide",
)
_EXEMPLES_PAR_FASCICULE = {
    "Grec (oral tronc commun 22 juin)": (_PLUTARQUE,),
    "Grec (oral tronc commun 23 juin)": (_PLUTARQUE,),
    "Grec (oral tronc commun 25 juin)": (_PLUTARQUE,),
    "Grec (oral tronc commun 30 juin)": (_CHARITON_EURIPIDE,),
}

_RAPPORT_HISTOIRE = "2026_al_rappport_oral_histoire_contemporaine_tc.pdf"
_RAPPORT_PHILOSOPHIE = "2026_al_rapport_oral_philosophie_tc.pdf"
_TIRAGES_PHILOSOPHIE = DocumentComplementaire(
    "sujet",
    "Index des 182 tirages de philosophie et des sujets choisis",
    "https://github.com/knoel99/corriges-concours/blob/master/campagnes/x-ens/"
    "philosophie-al-2026-tirages.tsv",
)
_COMPLEMENTS = {
    _RAPPORT_GREC: (_BILLET_PLOUTOS,),
    _RAPPORT_PHILOSOPHIE: (_TIRAGES_PHILOSOPHIE,),
}

EPREUVES = [
    EpreuveExterne(
        "BEL",
        "AL",
        "Histoire contemporaine (oral tronc commun, billets complémentaires du rapport)",
        2026,
        f"{_PSL}/{_RAPPORT_HISTOIRE}#page=5",
        f"{_PSL}/{_RAPPORT_HISTOIRE}",
        sujet_provenance=(
            "Le rapport reproduit les 35 billets complémentaires. La commission 1 en donne "
            "11 aux pages 5 et 6, et la commission 3 en donne 24 aux pages 11 à 13. "
            "Le sujet choisi par le candidat figure en gras."
        ),
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Philosophie (oral tronc commun, autres tirages du jury)",
        2026,
        f"{_PSL}/{_RAPPORT_PHILOSOPHIE}#page=8",
        f"{_PSL}/{_RAPPORT_PHILOSOPHIE}",
        sujet_provenance=(
            "Les pages 8 et 9 donnent les 47 paires absentes des douze feuilles datées. "
            "Elles occupent les positions 112 à 123, 136 à 147 et 160 à 182 dans la liste "
            "du jury. Le sujet choisi pour chaque paire est imprimé en gras."
        ),
        documents_complementaires=(_TIRAGES_PHILOSOPHIE,),
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Grec (oral option, exemple du jury Ploutos)",
        2026,
        f"{_PSL}/{_RAPPORT_GREC}#page=5",
        f"{_PSL}/{_RAPPORT_GREC}",
        sujet_provenance=(
            "Le rapport de l’ENS reproduit « Vertueuse pauvreté », extrait du Ploutos "
            "d’Aristophane (vers 551 à 570, avec des coupures), aux pages 5 et 6. "
            "Le jury le présente comme exemple de billet, sans préciser la date du passage."
        ),
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Grec (oral tronc commun, exemple du jury Les noces de la veuve)",
        2026,
        f"{_PSL}/{_RAPPORT_PLUTARQUE}#page=6",
        f"{_PSL}/{_RAPPORT_PLUTARQUE}",
        sujet_provenance=(
            "Le jury reproduit « Les noces de la veuve », tiré du Dialogue sur l’Amour, 10. "
            "Les feuilles des 22, 23 et 25 juin citent Plutarque. Le rapport laisse la date "
            "de passage indéterminée."
        ),
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Grec (oral Textes antiques, exemple du jury Chariton et Euripide)",
        2026,
        f"{_PSL}/{_RAPPORT_CHARITON}#page=6",
        f"{_PSL}/{_RAPPORT_CHARITON}",
        sujet_provenance=(
            "L’exemple de la page 6 associe la traduction de Chairéas et Callirhoé III, "
            "3–4 et le commentaire d’Hippolyte, vers 439–481. La feuille du 30 juin cite les "
            "deux auteurs. Les candidats tiraient les exercices indépendamment. Le rapport "
            "laisse la date de passage indéterminée."
        ),
    ),
]

for rapport, precision, fascicules in (
    (
        "2026_al_rapport_oral_anglais_tc.pdf",
        (
            "Le fascicule indique les auteurs, les titres et les dates. Pour les œuvres "
            "longues, les bornes des extraits restent à établir."
        ),
        (
            (
                "Anglais (oral tronc commun 17 juin)",
                "anglais_tc_1_sujets_tires_17_juin_2026.pdf",
            ),
            (
                "Anglais (oral tronc commun 16 juin)",
                "anglais_tronc_commun_listes-sujets-16-juin.pdf",
            ),
            (
                "Anglais (oral tronc commun 23 juin)",
                "anglais_tronc_commun_sujets_tires_le_23_juin.pdf",
            ),
            (
                "Anglais (oral tronc commun 22 juin)",
                "sujet_oraux_anglais_tronc_commun_2_22juin_al.pdf",
            ),
            (
                "Anglais (oral tronc commun 20 juin)",
                "sujets_anglais_tc_20_juin_.pdf",
            ),
            (
                "Anglais (oral tronc commun 19 juin)",
                "sujets_anglais_tronc_commun19_juin1.pdf",
            ),
            (
                "Anglais (oral tronc commun 18 juin)",
                "sujets_anglais_tronc_commun_18_juin.pdf",
            ),
        ),
    ),
    (
        "2026_al_rapport_oral_francais_option.pdf",
        (
            "Les billets associent un thème et plusieurs passages du programme. Le jury demande "
            "la lecture d’un bref passage au choix."
        ),
        (
            (
                "Français (oral option 30 juin)",
                "30.06.2026_-_option_lettres_modernes.pdf",
            ),
            (
                "Français (oral option 16 juin)",
                "sujets_du_16.06.2026_-_option_lettres_modernes1.pdf",
            ),
            (
                "Français (oral option 18 juin)",
                "sujets_du_18.06.2026_-_option_histoire_litteraire.pdf",
            ),
            (
                "Français (oral option 20 juin)",
                "sujets_du_20.06.2026_-_option_lettres_modernes.pdf",
            ),
            (
                "Français (oral option 26 juin)",
                "sujets_du_26.06.2026_-_option_lettres_modernes.pdf",
            ),
        ),
    ),
    (
        "2026_al_rapport_oral_francais_tc.pdf",
        ("Le jury donne les textes et les repères de lecture."),
        (
            (
                "Français (oral tronc commun 29 juin)",
                "francais3_29_juin_2026.pdf",
            ),
            (
                "Français (oral tronc commun 23 juin)",
                "francais_2_sujets_jury23_juin.pdf",
            ),
            (
                "Français (oral tronc commun 30 juin)",
                "francais_3_30_juin_2026.pdf",
            ),
            (
                "Français (oral tronc commun 24 juin)",
                "francais_tc_24_juin.pdf",
            ),
            (
                "Français (oral tronc commun 25 juin)",
                "journee_4francais_2_sujets_jury2.pdf",
            ),
            (
                "Français (oral tronc commun 26 juin)",
                "journee_5_francais_sujets_jury_2.pdf",
            ),
            (
                "Français (oral tronc commun 17 juin)",
                "sujet_francais_tc_1_17_juin.pdf",
            ),
            (
                "Français (oral tronc commun 18 juin)",
                "sujet_francais_tronc_commun_oraux_al.pdf",
            ),
            (
                "Français (oral tronc commun 16 juin)",
                "sujet_oraux_al_francais_tc_1.pdf",
            ),
            (
                "Français (oral tronc commun 19 juin)",
                "sujet_oraux_francais_19_juin.pdf",
            ),
            (
                "Français (oral tronc commun 22 juin commission 1)",
                "sujet_oraux_francais_tc_1_22_juin_al.pdf",
            ),
            (
                "Français (oral tronc commun 22 juin commission 2)",
                "sujet_oraux_francais_tc_2_al.pdf",
            ),
        ),
    ),
    (
        "2026_al_rapport_oral_francais_option.pdf",
        (
            "Les billets associent un thème et plusieurs passages du programme. Le jury demande "
            "la lecture d’un bref passage au choix. L’index donne le 19 juin et le PDF porte le "
            "18 juin. Ses billets diffèrent de ceux de l’autre fascicule du 18 juin."
        ),
        (
            (
                "Français (oral option 19 juin)",
                "sujets_du_19.06.2026_-_option_lettres_modernes.pdf",
            ),
        ),
    ),
    (
        _RAPPORT_GREC,
        (
            "Le relevé donne des auteurs ou des œuvres. Les textes distribués et leurs bornes "
            "ne sont pas intégralement reproduits. L’index rattache le même PDF aux 16 et 18 "
            "juin. Il liste des auteurs grecs, sans bornes des extraits."
        ),
        (
            (
                "Grec (oral option 16 et 18 juin)",
                "sujet_oraux_al_grec_option_histoire_ancienne_et_traduction_et_commentaire.pdf",
            ),
        ),
    ),
    (
        _RAPPORT_PLUTARQUE,
        (
            "Le relevé donne des auteurs ou des œuvres. Les textes distribués et leurs bornes "
            "ne sont pas intégralement reproduits."
        ),
        (
            (
                "Grec (oral tronc commun 16 juin)",
                "sujet_oraux_al_trad_grec.pdf",
            ),
            (
                "Grec (oral tronc commun 23 juin)",
                "sujet_oraux_tradcom_grec_23_juin_al.pdf",
            ),
        ),
    ),
    (
        None,
        (
            "Le relevé donne des auteurs ou des œuvres. Les textes distribués et leurs bornes "
            "ne sont pas intégralement reproduits. Le PDF porte le 25 juin. Le 29 juin, l’index "
            "renvoie au même document."
        ),
        (
            (
                "Grec (oral tronc commun 25 juin)",
                "sujet_oraux_grec_al.pdf",
            ),
        ),
    ),
    (
        _RAPPORT_GREC,
        (
            "Le relevé donne des auteurs ou des œuvres. Les textes distribués et leurs bornes "
            "ne sont pas intégralement reproduits."
        ),
        (
            (
                "Grec (oral option 24 juin)",
                "sujet_oraux_grec_option_24_juin_al.pdf",
            ),
        ),
    ),
    (
        None,
        (
            "Le relevé donne des auteurs ou des œuvres. Les textes distribués et leurs bornes "
            "ne sont pas intégralement reproduits."
        ),
        (
            (
                "Grec (oral tronc commun 22 juin)",
                "sujet_oraux_grec_trad_et_textes_antiques_22_juin_al.pdf",
            ),
            (
                "Latin (oral tronc commun 29 juin)",
                "sujet_oraux_latin_al.pdf",
            ),
            (
                "Latin (oral tronc commun 22 juin)",
                "sujet_oraux_latin_tal_et_trad_com_22_juinal.pdf",
            ),
        ),
    ),
    (
        _RAPPORT_CHARITON,
        (
            "Le relevé donne des auteurs ou des œuvres. Les textes distribués et leurs bornes "
            "ne sont pas intégralement reproduits."
        ),
        (
            (
                "Grec (oral tronc commun 30 juin)",
                "sujet_oraux_tag_al.pdf",
            ),
        ),
    ),
    (
        "2026_al_rapport_oral_geographie.pdf",
        (
            "Les sujets nomment les territoires et les cartes. Les fonds cartographiques sont "
            "référencés dans le fascicule."
        ),
        (
            (
                "Géographie (oral option 19 juin)",
                "sujets_geographie190626.pdf",
            ),
            (
                "Géographie (oral option 25 juin)",
                "sujets_geographie_250626.pdf",
            ),
        ),
    ),
    (
        "2026_al_rapport_oral_histoire_ancienne.pdf",
        ("Le fascicule donne les énoncés proposés en histoire ancienne pour l’option latin-grec."),
        (
            (
                "Histoire ancienne (oral option 17 juin)",
                "al_option_histoire_ancienne_opt_lcl_sujets_17_juin_2026.pdf",
            ),
        ),
    ),
    (
        _RAPPORT_HISTOIRE,
        ("Le fascicule donne les intitulés des sujets d’histoire contemporaine."),
        (
            (
                "Histoire contemporaine (oral tronc commun 19 juin commission 2)",
                "19.06.26_sujets_histoire_2.pdf",
            ),
            (
                "Histoire contemporaine (oral tronc commun 23 juin)",
                "23.06.26_sujets_histoire_2.pdf",
            ),
            (
                "Histoire contemporaine (oral tronc commun 25 juin)",
                "25.06.26_sujets_histoire.pdf",
            ),
            (
                "Histoire contemporaine (oral tronc commun 17 juin)",
                "commission_1_-_histoire_-_17_juin.pdf",
            ),
            (
                "Histoire contemporaine (oral tronc commun 30 juin)",
                "sujet_oraux_histoire_al.pdf",
            ),
            (
                "Histoire contemporaine (oral tronc commun 24 juin)",
                "sujet_oraux_histoire_tc_24.06.26_.pdf",
            ),
            (
                "Histoire contemporaine (oral tronc commun 19 juin commission 1)",
                "sujets_commission_histoire_tc_1_19_juin.pdf",
            ),
            (
                "Histoire contemporaine (oral tronc commun 16 juin)",
                "sujets_histoire_commission_1_jour_1_mardi_16_juin.pdf",
            ),
        ),
    ),
    (
        _RAPPORT_HISTOIRE,
        (
            "Le fascicule donne les intitulés des sujets d’histoire contemporaine. Les entrées "
            "des 26 et 29 juin renvoient au même document, intitulé Histoire 3."
        ),
        (
            (
                "Histoire contemporaine (oral tronc commun 26 et 29 juin)",
                "sujet_oraux_histoire_3_al.pdf",
            ),
        ),
    ),
    (
        _RAPPORT_HISTOIRE,
        (
            "Le fascicule donne les intitulés des sujets d’histoire contemporaine. L’index "
            "indique la commission 2, le PDF la commission 1. Le jour et les intitulés "
            "concordent."
        ),
        (
            (
                "Histoire contemporaine (oral tronc commun 22 juin)",
                "sujet_oraux_histoire_tc_2_22_juin_al.pdf",
            ),
        ),
    ),
    (
        "2026_al_rapport_oral_histoire_ancienne.pdf",
        (
            "Le fascicule donne les énoncés proposés en histoire ancienne pour l’option "
            "latin-grec. L’index classe la pièce sous le programme tournant. L’en-tête "
            "identifie une épreuve d’histoire ancienne de l’option latin-grec."
        ),
        (
            (
                "Histoire ancienne (oral option 19 juin)",
                "al_option_histoire_ancienne_opt_lcl_sujets_19_juin_2026.pdf",
            ),
        ),
    ),
    (
        "2026_al_rapport_oral_option_commentaire_document_historique.pdf",
        (
            "Les documents et dossiers proposés sont nommés dans le relevé. Les pièces "
            "distribuées restent à retrouver."
        ),
        (
            (
                "Commentaire de documents historiques (oral option 17 juin)",
                "option_histoire_1_documents_donnes_le_17_juin.pdf",
            ),
        ),
    ),
    (
        "2026_al-rapport_oral_latin_traduction_commentaire.pdf",
        (
            "Le relevé donne des auteurs ou des œuvres. Les textes distribués et leurs bornes "
            "ne sont pas intégralement reproduits."
        ),
        (
            (
                "Latin (oral tronc commun 17 juin)",
                "17_juin_traduction_et_commentaire_latin.pdf",
            ),
            (
                "Latin (oral tronc commun 25 juin)",
                "sujet_oraux_latin_25_trad_com_25_al.pdf",
            ),
        ),
    ),
    (
        "2026_al_rapport_oral_histoire_ancienne.pdf",
        (
            "Le fascicule donne les énoncés proposés en histoire ancienne pour l’option "
            "latin-grec. L’index classe la pièce sous latin. L’en-tête identifie une épreuve "
            "d’histoire ancienne de l’option latin-grec."
        ),
        (
            (
                "Histoire ancienne (oral option 16 juin)",
                "al_option_histoire_ancienne_opt_lcl_sujets_16_juin_2026.pdf",
            ),
        ),
    ),
    (
        "2026_al_rapport_oral_latin_textes_antiques.pdf",
        (
            "Le relevé donne des auteurs ou des œuvres. Les textes distribués et leurs bornes "
            "ne sont pas intégralement reproduits."
        ),
        (
            (
                "Latin (oral tronc commun 16 juin)",
                "sujet_oraux_al-textes_antiques_latin_16_06.pdf",
            ),
        ),
    ),
    (
        "2026_al_rapport_oral_latin_option.pdf",
        (
            "Le relevé donne des auteurs ou des œuvres. Les textes distribués et leurs bornes "
            "ne sont pas intégralement reproduits."
        ),
        (
            (
                "Latin (oral option 18 juin)",
                "sujet_oraux_latin_textes_antiques_al.pdf",
            ),
            (
                "Latin (oral option 30 juin)",
                "sujet_oraux_latin_tradcom_al.pdf",
            ),
            (
                "Latin (oral option 19 juin)",
                "sujet_oraux_option_latin_al.pdf",
            ),
        ),
    ),
    (
        _RAPPORT_PHILOSOPHIE,
        ("Le fascicule donne les formulations des sujets proposés au choix."),
        (
            (
                "Philosophie (oral tronc commun 20 juin)",
                "philosophie_20_juin_tronc_commun.pdf",
            ),
            (
                "Philosophie (oral tronc commun 17 juin)",
                "philosophie_tronc_commun_1.pdf",
            ),
            (
                "Philosophie (oral tronc commun 22 juin commission 2)",
                "sujet_oraux_philo_tc_22_juinal.pdf",
            ),
            (
                "Philosophie (oral tronc commun 19 juin)",
                "sujet_oraux_philosophie_19_juin.pdf",
            ),
            (
                "Philosophie (oral tronc commun 22 juin commission 1)",
                "sujet_oraux_philosophie_1_al_22_juin.pdf",
            ),
            (
                "Philosophie (oral tronc commun 24 juin)",
                "sujet_oraux_philosophie_24_juin_al.pdf",
            ),
            (
                "Philosophie (oral tronc commun 23 juin)",
                "sujet_oraux_philosophie_2_23_juinal.pdf",
            ),
            (
                "Philosophie (oral tronc commun 30 juin)",
                "sujet_oraux_philosophie_al.pdf",
            ),
            (
                "Philosophie (oral tronc commun 16 juin)",
                "sujet_oraux_philosophie_tc_1al.pdf",
            ),
            (
                "Philosophie (oral tronc commun 18 juin)",
                "sujet_oraux_philosophie_tc_al.pdf",
            ),
        ),
    ),
    (
        _RAPPORT_PHILOSOPHIE,
        (
            "Le fascicule donne les formulations des sujets proposés au choix. Le PDF porte le "
            "26 juin. Le 29 juin, l’index renvoie au même document pour cette commission."
        ),
        (
            (
                "Philosophie (oral tronc commun 26 juin commission 2)",
                "sujet_oraux_philosophie_2_al.pdf",
            ),
            (
                "Philosophie (oral tronc commun 26 juin commission 3)",
                "sujet_oraux_philosophie_3_al.pdf",
            ),
        ),
    ),
    (
        None,
        ("Le fascicule identifie les extraits d’explication avec leurs références."),
        (
            (
                "Philosophie (oral option 19 et 20 juin)",
                "sujets_specialite_philosophie_19_et_20_juin.pdf",
            ),
            (
                "Philosophie (oral option 16 juin)",
                "sujets_specialite_philosophie_du_16_juin_20261.pdf",
            ),
        ),
    ),
):
    for matiere, sujet in fascicules:
        EPREUVES.append(
            EpreuveExterne(
                "BEL",
                "AL",
                matiere,
                2026,
                f"{_PSL}/{sujet}",
                f"{_PSL}/{rapport}" if rapport else None,
                sujet_provenance=precision,
                documents_complementaires=(
                    *_COMPLEMENTS.get(rapport, ()),
                    *_EXEMPLES_PAR_FASCICULE.get(matiere, ()),
                ),
            )
        )
