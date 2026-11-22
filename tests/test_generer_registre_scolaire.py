"""Choix des fiches bac et DNB à partir des lignes ``trouve`` d'un lot."""

import importlib.util
import sys
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "generer_registre_scolaire",
    Path(__file__).parents[1] / "scripts" / "generer_registre_scolaire.py",
)
gr = importlib.util.module_from_spec(_SPEC)
sys.modules["generer_registre_scolaire"] = gr
_SPEC.loader.exec_module(gr)


def _ligne(**champs: str) -> dict[str, str]:
    base = {
        "type": "sujet",
        "statut": "trouve",
        "concours": "Bac général",
        "voie_filiere": "Terminale",
        "epreuve": "Philosophie",
        "session": "2026",
        "url": "https://www.education.gouv.fr/philo.pdf",
        "remarque": "",
        "preuve": "",
    }
    base.update(champs)
    return base


def test_session_simple_et_session_de_septembre():
    fiches = gr.fiches_depuis(
        [
            _ligne(),
            _ligne(session="2024-sept", url="https://www.education.gouv.fr/philo-sept.pdf"),
            _ligne(type="corrige_officiel", url="https://www.education.gouv.fr/corrige.pdf"),
        ],
        set(),
        set(),
    )
    assert [(f.matiere, f.annee) for f in fiches] == [
        ("Philosophie", 2026),
        ("Philosophie (septembre)", 2024),
    ]


def test_nom_de_fichier_descriptif_prime_sur_l_identifiant_d_upload():
    url = (
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "baccalaur-technologique-2022-st2s-chimie-biologie-et-physiopathologie-humainespdf-"
        "96120.pdf"
    )
    libelle = gr.discriminant(_ligne(url=url, zone="toutes zones"))
    assert libelle == "st2s chimie biologie et physiopathologie humaines"


def test_deux_zones_sont_des_fiches_distinctes():
    fiches = gr.fiches_depuis(
        [
            _ligne(zone="Polynésie 16 juin 2026", url="https://www.education.gouv.fr/po.pdf"),
            _ligne(zone="Métropole 16 juin 2026", url="https://www.education.gouv.fr/me.pdf"),
        ],
        set(),
        set(),
    )
    assert {f.matiere for f in fiches} == {"Philosophie — Polynésie", "Philosophie — Métropole"}


def test_deux_pdf_distingués_et_url_deja_au_registre_ignoree():
    fiches = gr.fiches_depuis(
        [
            _ligne(url="https://www.education.gouv.fr/j1.pdf", remarque="manuel : jour 1"),
            _ligne(url="https://www.education.gouv.fr/j2.pdf", remarque="manuel : jour 2"),
            _ligne(url="https://www.education.gouv.fr/deja.pdf"),
        ],
        {"https://www.education.gouv.fr/deja.pdf"},
        set(),
    )
    assert {f.matiere for f in fiches} == {"Philosophie — jour 1", "Philosophie — jour 2"}


def test_slug_deja_pris_utilise_la_zone_avant_un_numero():
    from bellecopie.corpus.index import slug

    deja = slug("DNB", "Professionnelle", "Mathématiques", 2026)
    fiches = gr.fiches_depuis(
        [
            _ligne(
                concours="DNB",
                voie_filiere="Professionnelle",
                epreuve="Mathématiques",
                zone="Antilles, Guyane 30 juin 2026",
                url="https://www.education.gouv.fr/ag.pdf",
            )
        ],
        set(),
        {deja},
    )
    assert fiches[0].matiere == "Mathématiques — Antilles, Guyane"


def test_slug_deja_pris_recoit_un_suffixe():
    from bellecopie.corpus.index import slug

    deja = slug("Bac général", "Terminale", "Philosophie", 2026)
    pris = {deja}
    fiches = gr.fiches_depuis([_ligne(url="https://www.education.gouv.fr/autre.pdf")], set(), pris)
    assert fiches[0].matiere == "Philosophie — autre"
    pris.add(slug(fiches[0].concours, fiches[0].filiere, fiches[0].matiere, fiches[0].annee))
    encore = gr.fiches_depuis([_ligne(url="https://www.education.gouv.fr/autre.pdf")], set(), pris)
    assert encore[0].matiere == "Philosophie — autre (2)"


def test_rendu_tient_en_cent_colonnes_et_declare_le_lien_seulement():
    fiche = gr.Fiche(
        "DNB",
        "Générale",
        "Français",
        2019,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "diplome-national-du-brevet-2019-francais.pdf",
    )
    longue = gr.Fiche(
        "Bac technologique",
        "ST2S",
        "Épreuves écrites de spécialité hors mathématiques — chimie biologie et physiopathologie",
        2019,
        fiche.url,
    )
    texte = gr.rendre_module(2019, [fiche, longue])
    assert "lien_seulement=True" in texte
    assert all(len(ligne) <= 100 for ligne in texte.splitlines())
    assert "https://eduscol.education.gouv.fr/sites/default/files/document/" in texte
