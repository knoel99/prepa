"""BEL, session 2026 : sujets et rapports des concours A/L et B/L."""

from ..banques import DocumentComplementaire, EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_LYON = "https://www.ens-lyon.fr/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "BEL",
        "BL",
        "Mathématiques (oral)",
        2026,
        f"{_PSL}/2026.bl_.planches.mathematiques.pdf",
        f"{_PSL}/2026_rapport_oral_mathematiques.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "BL",
        "Économie (oral)",
        2026,
        f"{_PSL}/2026_sujets_economie_tronc_commun.pdf",
        f"{_PSL}/2026_bl_rapport_oral_economie_tronc_commun.pdf",
    ),
    # Chaque rapport de Lyon commence par la composition écrite commune à la BEL.
    EpreuveExterne(
        "BEL",
        "AL",
        "Composition française",
        2026,
        f"{_PSL}/al_commun_francais.pdf",
        f"{_LYON}/2026-11/Composition%20fran%C3%A7aise%20et%20explication%20texte%202026_0.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Philosophie",
        2026,
        f"{_PSL}/al_philo_261107.pdf",
        f"{_LYON}/2026-10/Philosophie%202026.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Histoire contemporaine",
        2026,
        f"{_PSL}/al_commun_hist.pdf",
        f"{_LYON}/2026-10/Histoire%202026.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Géographie",
        2026,
        f"{_LYON}/2026-04/Composition%20de%20g%C3%A9ographie%202026.pdf",
        f"{_LYON}/2026-10/G%C3%A9ographie%202026.pdf",
    ),
]


def _psl(fichier: str) -> str:
    return f"{_PSL}/{fichier}"


def _lyon(fichier: str) -> str:
    return f"{_LYON}/2026-10/{fichier}"


def _ecrit(filiere: str, matiere: str, sujet: str, rapport: str | None = None) -> EpreuveExterne:
    return EpreuveExterne("BEL", filiere, matiere, 2026, sujet, rapport)


# L’ENS reproduit le sujet de français avec l’orthographe rectifiée de Mouawad et
# l’intégralité de l’intitulé de philosophie. Les deux liens « sujet » de l’index sont en 404.
for matiere, fichier, page in (
    ("Composition française", "2026_bl_rapport_ecrit_tronc_commun_francais.pdf", 3),
    ("Philosophie", "2026_bl_rapport_ecrit_tronc_commun_philosophie_v2.pdf", 1),
):
    rapport = _psl(fichier)
    EPREUVES.append(_ecrit("BL", matiere, f"{rapport}#page={page}", rapport))

# Le livret B/L J.26 1121 a sept dossiers distincts. La garde impose la langue d’inscription.
for langue, page, fichier_rapport in (
    ("Allemand", 2, "2026_bl_rapport_ecrit_option_allemand.pdf"),
    ("Anglais", 9, "fait_2026_bl_rapport_ecrit_option_anglais.pdf"),
    ("Chinois", 14, None),
    ("Espagnol", 19, "2026_bl_rapport_ecrit_option_espagnol.pdf"),
    ("Italien", 27, "2026_bl_rapport_ecrit_option_italien.pdf"),
    ("Portugais", 31, None),
    ("Russe", 37, None),
):
    sujet = _psl(f"livret_lve_allege.pdf#page={page}")
    EPREUVES.append(_ecrit("BL", langue, sujet, _psl(fichier_rapport) if fichier_rapport else None))

# Livret A/L commun à Lyon et Ulm (et à Paris-Saclay pour l’anglais).
for langue, page in (
    ("Allemand", 2),
    ("Anglais", 4),
    ("Arabe", 6),
    ("Chinois", 8),
    ("Espagnol", 10),
    ("Italien", 12),
    ("Japonais", 14),
    ("Polonais", 16),
    ("Portugais", 18),
    ("Russe", 20),
):
    sujet = _psl(f"al_lve_commun_commentaire_traduction_2026.pdf#page={page}")
    rapport = None if langue == "Japonais" else _lyon(f"{langue}%202026.pdf#page=2")
    EPREUVES.append(_ecrit("AL", f"{langue} (commentaire et traduction)", sujet, rapport))

# Options d’arts communes aux deux ENS, cf. garde du livret J.26 1062-P.
for matiere, page, fichier_rapport in (
    ("Études cinématographiques", 2, "Arts%20-%20Cin%C3%A9ma%202026.pdf"),
    ("Études théâtrales", 3, "Arts%20-%20Th%C3%A9%C3%A2tre%202026.pdf"),
    ("Histoire et théorie des arts", 4, "Arts%20-%20Histoire%20des%20arts%202026.pdf"),
    ("Histoire de la musique", 5, "Arts-%20Musique%202026.pdf"),
):
    EPREUVES.append(
        _ecrit("AL", matiere, _psl(f"al_spe_arts.pdf#page={page}"), _lyon(fichier_rapport))
    )

# Écrits propres à l’ENS Paris-PSL. Lyon donne d’autres versions et compositions la même année.
for matiere, sujet, jury in (
    (
        "Commentaire littéraire (Ulm)",
        "options_francais_philosophie.pdf#page=2",
        "2026_al_rapport_ecrit_francais_option.pdf",
    ),
    ("Commentaire philosophique (Ulm)", "options_francais_philosophie.pdf#page=3", None),
    (
        "Version latine (Ulm)",
        "al_version_lat-grec_261103.pdf#page=2",
        "2026_al_rapport_ecrit_version_latine.pdf",
    ),
    (
        "Version grecque (Ulm)",
        "al_version_lat-grec_261103.pdf#page=3",
        "2026_al_rapport_ecrit_version_grecque.pdf",
    ),
    (
        "Textes antiques latins (Ulm)",
        "textes_antiques_261101.pdf",
        "2026_al_rapport_latin_ecrit_textes_antiques.pdf",
    ),
    (
        "Textes antiques grecs (Ulm)",
        "al_textes_antiques_grec_261102.pdf",
        "2026_al_rapport_ecrit_tronc_commun_grec_textes_antiques.pdf",
    ),
    (
        "Version latine et court thème (Ulm)",
        "al_opt_vers_lat_261104.pdf",
        "fait_2026_al_rapport_option_ecrit_version_latine_court_theme.pdf",
    ),
    ("Géographie (option Ulm)", "al_opt_geo_261106.pdf", None),
):
    EPREUVES.append(_ecrit("AL", matiere, _psl(sujet), _psl(jury) if jury else None))

for langue, page in (
    ("Allemand", 2),
    ("Anglais", 4),
    ("Chinois", 6),
    ("Espagnol", 8),
    ("Italien", 10),
    ("Japonais", 12),
    ("Russe", 14),
):
    sujet = _psl(f"al_opt_lve_vers-theme_261109.pdf#page={page}")
    rapport = (
        _psl("2026_al_rapport_espagnol_ecrit_version_theme_option.pdf")
        if langue == "Espagnol"
        else None
    )
    EPREUVES.append(_ecrit("AL", f"{langue} (version et thème Ulm)", sujet, rapport))

# Le livret lyonnais LC 663 est également utilisé par Paris-Saclay pour le thème anglais.
_specialites = f"{_LYON}/2026-04/Epreuve%20de%20sp%C3%A9cialit%C3%A9%202026.pdf"
for matiere, page, jury in (
    ("Deuxième composition de philosophie (Lyon)", 3, _lyon("Philosophie%202026.pdf#page=11")),
    ("Version latine (Lyon)", 4, _lyon("Latin%202026.pdf#page=2")),
    ("Version grecque (Lyon)", 5, f"{_LYON}/2026-11/Grec%202026.pdf#page=2"),
    ("Étude de texte français (Lyon)", 6, _lyon("Lettres%20Modernes%202026.pdf#page=2")),
    ("Explication de documents historiques (Lyon)", 8, _lyon("Histoire%202026.pdf#page=7")),
):
    EPREUVES.append(_ecrit("AL", matiere, f"{_specialites}#page={page}", jury))

for langue, page, page_rapport in (
    ("Allemand", 10, 15),
    ("Anglais", 11, 24),
    ("Arabe", 12, None),
    ("Chinois", 13, 5),
    ("Espagnol", 14, 19),
    ("Italien", 15, 9),
    ("Japonais", 16, None),
    ("Polonais", 17, 15),
    ("Russe", 18, 11),
):
    rapport = _lyon(f"{langue}%202026.pdf#page={page_rapport}") if page_rapport else None
    EPREUVES.append(_ecrit("AL", f"{langue} (thème Lyon)", f"{_specialites}#page={page}", rapport))

EPREUVES.append(
    _ecrit(
        "AL",
        "Commentaire de carte géographique (Lyon)",
        f"{_LYON}/2026-04/Sp%C3%A9cialit%C3%A9%20g%C3%A9ographie%202026.pdf",
        _lyon("G%C3%A9ographie%202026.pdf#page=10"),
    )
)

# Les sujets directs de l’index B/L de Paris-PSL sont indisponibles. Le professeur
# Pierre-Emmanuel Metzger-Debrune a conservé les deux fac-similés complets et relevé
# les intitulés ci-dessous. La notice inter-ENS 2026 distingue les options écrites
# d’économie/sociologie de Paris-Saclay des épreuves orales de Paris-PSL.
_enseignant = "Pierre-Emmanuel Metzger-Debrune"
_annales_bl = "https://pe-dm.pages-perso.free.fr/sujets"
for matiere, fichier, jury in (
    ("Mathématiques", "maths", "2026_bl_rapport_ecrit_mathematiques.pdf"),
    ("Sciences sociales", "ses", "2026_bl_rapport_ecrit_tronc_commun_sciences_sociales.pdf"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "BL",
            matiere,
            2026,
            f"{_annales_bl}/sujets/{fichier}/2026.pdf",
            _psl(jury),
            sujet_provenance=f"Fac-similé du sujet publié par {_enseignant}",
            documents_complementaires=(
                (
                    DocumentComplementaire(
                        "sujet",
                        "Fascicule imprimé UHCE 654 — exemplaire conservé par l’APML",
                        "https://apml-maths.com/wp-content/uploads/2026/05/Sujet-ecrit-ENS-2026.pdf",
                    ),
                )
                if matiere == "Mathématiques"
                else ()
            ),
        )
    )

for matiere, rubrique, intitule, jury in (
    ("Histoire contemporaine", "histoire", "Les Français et les guerres (1870-1995)", None),
    ("Économie", "economie", "Que peut-on attendre d’une banque centrale ?", None),
    ("Sociologie", "sociologie", "Le travail comme (re)production des rapports sociaux", None),
    (
        "Géographie",
        "geographie",
        "Les paysages de la décroissance",
        "2026_bl_rapport_ecrit_geographie.pdf",
    ),
):
    provenance = f"Intitulé « {intitule} » relevé par {_enseignant}"
    if rubrique == "geographie":
        provenance += " (fond de carte indisponible)"
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "BL",
            matiere,
            2026,
            f"{_annales_bl}/{rubrique}.html",
            _psl(jury) if jury else None,
            sujet_provenance=provenance,
        )
    )

# Les dossiers de sociologie du tronc commun et de l’option ont des numéros de sujet
# distincts pour chaque journée. Leur page de garde identifie la modalité.
EPREUVES += [
    EpreuveExterne("BEL", "BL", matiere, 2026, f"{_PSL}/{sujet}", f"{_PSL}/{rapport}")
    for matiere, sujet, rapport in (
        (
            "Anglais (oral, tronc commun)",
            "2026_bl_sujets_oral_anglais_tronc_commun.pdf",
            "2026_bl_rapport_oral_tronc_commun_anglais.pdf",
        ),
        (
            "Sociologie (oral commun) — 22 juin, sujet 1",
            "dossier_democratie_entreprise.pdf",
            "2026_bl_rapport_oral_tronc_commun_sociologie.pdf",
        ),
        (
            "Sociologie (oral commun) — 22 juin, sujet 2",
            "dossier_discriminations.pdf",
            "2026_bl_rapport_oral_tronc_commun_sociologie.pdf",
        ),
        (
            "Sociologie (oral commun) — 22 juin, sujet 3",
            "dossier_tourisme.pdf",
            "2026_bl_rapport_oral_tronc_commun_sociologie.pdf",
        ),
        (
            "Sociologie (oral commun) — 22 juin, sujet 4",
            "sujet_socio_voisiner.pdf",
            "2026_bl_rapport_oral_tronc_commun_sociologie.pdf",
        ),
        (
            "Sociologie (oral commun) — 23 et 24 juin, sujet 1",
            "dossier_abstention.pdf",
            "2026_bl_rapport_oral_tronc_commun_sociologie.pdf",
        ),
        (
            "Sociologie (oral commun) — 23 et 24 juin, sujet 2",
            "dossier_contraception.pdf",
            "2026_bl_rapport_oral_tronc_commun_sociologie.pdf",
        ),
        (
            "Sociologie (oral commun) — 23 et 24 juin, sujet 3",
            "dossier_ne.pdf",
            "2026_bl_rapport_oral_tronc_commun_sociologie.pdf",
        ),
        (
            "Sociologie (oral commun) — 23 et 24 juin, sujet 4",
            "dossier_sobriete.pdf",
            "2026_bl_rapport_oral_tronc_commun_sociologie.pdf",
        ),
        (
            "Sociologie (oral commun) — 23 et 24 juin, sujet 5",
            "dossier_surdouance.pdf",
            "2026_bl_rapport_oral_tronc_commun_sociologie.pdf",
        ),
        (
            "Sociologie (oral commun) — 23 et 24 juin, sujet 6",
            "dossier_transition_adulte.pdf",
            "2026_bl_rapport_oral_tronc_commun_sociologie.pdf",
        ),
        (
            "Sociologie (oral commun) — 23 et 24 juin, sujet 7",
            "dossier_travail_plateforme.pdf",
            "2026_bl_rapport_oral_tronc_commun_sociologie.pdf",
        ),
        (
            "Sociologie (oral à option) — 25 juin, sujet 1",
            "elites_amitie.pdf",
            "2026_bl_rapport_oral_option_sociologie.pdf",
        ),
        (
            "Sociologie (oral à option) — 25 juin, sujet 2",
            "violence_meriter.pdf",
            "2026_bl_rapport_oral_option_sociologie.pdf",
        ),
        (
            "Sociologie (oral à option) — 25 juin, sujet 3",
            "obligations_durkheim.pdf",
            "2026_bl_rapport_oral_option_sociologie.pdf",
        ),
        (
            "Sociologie (oral à option) — 25 juin, sujet 4",
            "marx_face.pdf",
            "2026_bl_rapport_oral_option_sociologie.pdf",
        ),
        (
            "Sociologie (oral à option) — 26 juin, sujet 1",
            "election_desint.pdf",
            "2026_bl_rapport_oral_option_sociologie.pdf",
        ),
        (
            "Sociologie (oral à option) — 26 juin, sujet 2",
            "dette_distinction.pdf",
            "2026_bl_rapport_oral_option_sociologie.pdf",
        ),
        (
            "Sociologie (oral à option) — 26 juin, sujet 3",
            "famille_loyalty.pdf",
            "2026_bl_rapport_oral_option_sociologie.pdf",
        ),
    )
] + [
    EpreuveExterne(
        "BEL",
        "BL",
        "Version grecque",
        2026,
        "https://scaife.perseus.org/reader/urn:cts:greekLit:tlg0085.tlg003.perseus-grc2:306-326/",
        f"{_PSL}/2026_bl_rapport_ecrit_et_oral_grec_ancien.pdf",
        sujet_provenance=(
            "Passage identifié par le rapport du jury B/L. Les v. 304–324 du sujet correspondent "
            "aux v. 306–326 de l’édition Smyth du Prométhée enchaîné. "
            "Le fac-similé officiel est indisponible."
        ),
    ),
    EpreuveExterne(
        "BEL",
        "BL",
        "Français (oral, tronc commun)",
        2026,
        f"{_PSL}/textes_oral_francais_session_2026_bl.pdf",
        f"{_PSL}/2026_bl_rapport_oral_tronc_commun_francais.pdf",
        sujet_provenance=(
            "Liste des auteurs et des œuvres publiée par le jury. "
            "Les extraits ne sont pas délimités dans ce document."
        ),
    ),
]

# Le jury de la banque B/L publie chaque journée de philosophie et d’histoire séparément.
for matiere, document, jury in (
    (
        "Philosophie (oral, tronc commun) — 16 juin",
        "sujet_oraux_bl_philosophie.pdf",
        "2026_bl_rapport_oral_tronc_commun_philosophie.pdf",
    ),
    (
        "Philosophie (oral, tronc commun) — 17 juin",
        "sujet_oraux_bl_17_juin.pdf",
        "2026_bl_rapport_oral_tronc_commun_philosophie.pdf",
    ),
    (
        "Philosophie (oral, tronc commun) — 18 juin",
        "sujet_oraux_bl_18_juin_philosophie.pdf",
        "2026_bl_rapport_oral_tronc_commun_philosophie.pdf",
    ),
    (
        "Philosophie (oral, tronc commun) — 19 juin",
        "sujet_oraux_philosophie_bl_19_juin.pdf",
        "2026_bl_rapport_oral_tronc_commun_philosophie.pdf",
    ),
    (
        "Philosophie (oral, tronc commun) — 22 juin",
        "sujet_oraux_philosophie_22_juin_b.pdf",
        "2026_bl_rapport_oral_tronc_commun_philosophie.pdf",
    ),
    (
        "Philosophie (oral, tronc commun) — 25 juin",
        "sujet_oraux_philosophie_bl.pdf",
        "2026_bl_rapport_oral_tronc_commun_philosophie.pdf",
    ),
    (
        "Histoire contemporaine (oral, tronc commun) — 16 juin",
        "sujet_oraux_histoire_b_l_j1.pdf",
        "2026_bl_rapport_oral_tronc_commun_histoire_contemporaine_v2.pdf",
    ),
    (
        "Histoire contemporaine (oral, tronc commun) — 17 juin",
        "sujet_oraux_histoire_b_l_j2.pdf",
        "2026_bl_rapport_oral_tronc_commun_histoire_contemporaine_v2.pdf",
    ),
    (
        "Histoire contemporaine (oral, tronc commun) — 22 juin",
        "sujet_oraux_histoire_b_l_j3.pdf",
        "2026_bl_rapport_oral_tronc_commun_histoire_contemporaine_v2.pdf",
    ),
    (
        "Allemand (oral, tronc commun) — 23 juin",
        "allemand_ulm_2026.pdf",
        "2026_bl_rapport_oral_tronc_commun_allemand.pdf",
    ),
):
    EPREUVES.append(_ecrit("BL", matiere, _psl(document), _psl(jury)))

EPREUVES.append(
    EpreuveExterne(
        "BEL",
        "BL",
        "Économie (oral à option)",
        2026,
        _psl("2026_bl_rapport_oral_economie_option.pdf#page=3"),
        _psl("2026_bl_rapport_oral_economie_option.pdf"),
        sujet_provenance=(
            "Le rapport du jury donne sept paires d’intitulés à la page 3. "
            "Les documents d’accompagnement ne figurent pas dans cette liste."
        ),
    )
)

EPREUVES.append(
    EpreuveExterne(
        "BEL",
        "BL",
        "Anglais (oral à option) — Bamford et Peterloo",
        2026,
        _psl("2026_bl_rapport_oral_option_anglais.pdf#page=2"),
        _psl("2026_bl_rapport_oral_option_anglais.pdf"),
        sujet_provenance=(
            "Le jury reproduit cet exemple de la session 2026 aux pages 2 et 3 de son rapport. "
            "Le passage est tiré des mémoires de Samuel Bamford édités par Henry Dunckley."
        ),
    )
)

EPREUVES.append(
    EpreuveExterne(
        "BEL",
        "BL",
        "Histoire contemporaine (oral tronc commun, autres tirages du jury)",
        2026,
        _psl("2026_bl_rapport_oral_tronc_commun_histoire_contemporaine_v2.pdf#page=5"),
        _psl("2026_bl_rapport_oral_tronc_commun_histoire_contemporaine_v2.pdf"),
        sujet_provenance=(
            "Les pages 5 à 7 du rapport donnent les tirages 37 à 69 après les 36 paires "
            "des feuilles des 16, 17 et 22 juin. Les dates de ces 33 tirages ne sont pas "
            "précisées."
        ),
    )
)

EPREUVES.append(
    EpreuveExterne(
        "BEL",
        "BL",
        "Philosophie (oral tronc commun, autres tirages du jury)",
        2026,
        _psl("2026_bl_rapport_oral_tronc_commun_philosophie.pdf#page=7"),
        _psl("2026_bl_rapport_oral_tronc_commun_philosophie.pdf"),
        sujet_provenance=(
            "Le rapport énumère 68 paires pour 69 personnes interrogées. Les six "
            "feuilles datées en donnent 63. La page 7 donne cinq paires supplémentaires "
            "dont la date n’est pas précisée."
        ),
    )
)
