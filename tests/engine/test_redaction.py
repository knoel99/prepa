"""Détection des épreuves rédactionnelles (bellecopie.redaction) : table locale, explicite."""

from __future__ import annotations

import pytest

from bellecopie.redaction import (
    DISSERTATION,
    ETUDE_DE_CAS,
    SYNTHESE,
    est_redactionnelle,
    est_resume,
    gabarit_corrige,
    genre_epreuve,
    normaliser,
)


def test_normaliser():
    assert normaliser("  Étude et synthèse de textes ") == "etude et synthese de textes"
    assert normaliser("Économie, sociologie et histoire") == "economie sociologie et histoire"
    assert normaliser("culture-generale") == "culture generale"


@pytest.mark.parametrize(
    ("matiere", "genre"),
    [
        # Codes matière (table locale, sans dépendre de corpus.millesime).
        ("esh", DISSERTATION),
        ("hggmc", DISSERTATION),
        ("culture-generale", DISSERTATION),
        ("synthese", SYNTHESE),
        ("management", ETUDE_DE_CAS),
        # Libellés du registre et des banques.
        ("Culture générale", DISSERTATION),
        ("ESH", DISSERTATION),
        ("HGGMC", DISSERTATION),
        ("Économie, sociologie et histoire du monde contemporain", DISSERTATION),
        ("Histoire, géographie et géopolitique du monde contemporain", DISSERTATION),
        ("Synthèse de textes", SYNTHESE),
        ("Étude et synthèse de textes", SYNTHESE),
        ("Note de synthèse", SYNTHESE),
        ("Contraction de texte", SYNTHESE),
        # Résumé de texte : synthèse d'un seul texte (BCE ECT, ECRICOME ECG).
        ("Résumé de texte", SYNTHESE),
        ("Résumé de texte (ICN-ISC)", SYNTHESE),
        ("Management", ETUDE_DE_CAS),
        ("Management et sciences de gestion", ETUDE_DE_CAS),
    ],
)
def test_genres(matiere, genre):
    assert genre_epreuve(matiere) == genre
    assert est_redactionnelle(matiere)


@pytest.mark.parametrize(
    "matiere",
    [
        "Maths approfondies",
        "Maths 2 appliquées",
        "Physique-chimie",
        "Chimie",
        "Synthèse organique",  # chimie : pas une synthèse de textes
        "Français-philosophie",  # épreuves littéraires mixtes : gabarit à questions
        "Français",
        "Français et culture générale",
        "Rédaction",
        "Composition française",
        "Humanités",
        "Langue vivante A",
        "Anglais",
        "Sciences industrielles",
        "Economie-droit",
        "",
        None,
    ],
)
def test_hors_table(matiere):
    assert genre_epreuve(matiere) is None
    assert not est_redactionnelle(matiere)
    assert gabarit_corrige(matiere) == "questions"


def test_gabarit_corrige():
    assert gabarit_corrige("ESH") == "dissertation"
    assert gabarit_corrige("Synthèse de textes") == "synthese"
    assert genre_epreuve("Synthèse de documents") == "synthese"
    assert genre_epreuve("Analyse et synthèse de documents techniques et scientifiques") is None
    # Étude de cas : dossiers numérotés, gabarit à questions.
    assert gabarit_corrige("Management") == "questions"
    # Agrégation d'économie et gestion : le management est le sujet d'une dissertation.
    matiere = (
        "dissertation portant sur le management — Option A administration et ressources humaines"
    )
    assert genre_epreuve(matiere) == "dissertation"
    assert gabarit_corrige(matiere) == "dissertation"


def test_matieres_du_registre():
    """Sur tout le registre : seuls les intitulés rédactionnels connus sont détectés."""
    from bellecopie.corpus import banques

    detectees = set()
    for nom in dir(banques):
        valeur = getattr(banques, nom)
        if isinstance(valeur, list):
            for e in valeur:
                if hasattr(e, "matiere") and genre_epreuve(e.matiere):
                    # BCE : école conceptrice entre parenthèses (« ESH (ESSEC-HEC) »).
                    detectees.add(e.matiere.split(" (")[0])
    assert detectees
    assert detectees <= {
        "Culture générale",
        "Culture générale et expression",  # BTS
        "Composition de culture générale - Septembre, zone 1",  # Gendarmerie
        "ESH",
        "HGGMC",
        "Synthèse de textes",
        "Synthèse de documents",  # DALF
        "Résumé de texte",
        "Contraction de texte",
        "Management",
        # Agrégation d'économie et gestion, option A (externe, puis interne avec la virgule).
        "dissertation portant sur le management — Option A administration et ressources humaines",
        "dissertation portant sur le management — Option A, administration et ressources humaines",
        "Question contemporaine",  # INSP (note de réflexion)
        "Questions contemporaines",  # IEP
        "Note de synthèse",  # ENM
    }


def test_resume_de_texte_gabarit_synthese():
    """BCE `bce_ect_resume-de-texte-icn-isc_*`, ECRICOME `ecricome_ecg_resume-de-texte_*` :
    gabarit synthèse (contrainte de mots), repéré comme résumé d'un seul texte."""
    for matiere in ("Résumé de texte (ICN-ISC)", "Résumé de texte", "Contraction de texte"):
        assert gabarit_corrige(matiere) == "synthese"
        assert est_resume(matiere)
    for matiere in ("Synthèse de textes (ESCP-HEC)", "Note de synthèse", "Rédaction", None):
        assert not est_resume(matiere)
