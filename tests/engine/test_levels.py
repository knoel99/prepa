"""Tests du composeur de niveaux (benchmark.levels) — hors-ligne, corpus factice."""

from __future__ import annotations

from pathlib import Path

import bellecopie.corpus
from bellecopie.benchmark import levels
from bellecopie.corpus.index import ExamPaths
from bellecopie.generation import documents_programmes


def test_documents_programmes_cache_sur_le_dernier():
    progs = [Path("/tmp/p2013.md"), Path("/tmp/p2021.md")]
    docs = documents_programmes(progs)
    assert [d.cache_after for d in docs] == [False, True]
    assert docs[0].label == "programme_p2013"
    assert docs[0].source.startswith("Programme officiel")


def test_documents_programmes_vide():
    assert documents_programmes([]) == []


def test_annales_documents_cache_apres_la_derniere_annale(monkeypatch, tmp_path):
    """Le bloc d'annales (volumineux, stable) doit porter le 2e point de cache,
    posé sur son dernier document — pas sur le sujet cible qui le suit."""
    annales = [
        ExamPaths(2020, tmp_path / "s2020.pdf", tmp_path / "r2020.pdf"),
        ExamPaths(2021, tmp_path / "s2021.pdf", tmp_path / "r2021.pdf"),
    ]
    monkeypatch.setattr(bellecopie.corpus, "annales_anterieures", lambda m, a, c, f: annales)
    monkeypatch.setattr(bellecopie.corpus, "copie_existante", lambda c, f, m, a: None)

    programmes = [tmp_path / "prog.md"]
    docs = levels._annales_documents("X-ENS", "MP", "Maths A", 2022, programmes, tmp_path / "s.pdf")

    # programmes(1) + 2 annales × (sujet, rapport) + sujet cible = 6 documents.
    assert len(docs) == 6
    assert docs[0].cache_after is True  # dernier programme
    assert docs[-2].cache_after is True  # dernière annale (rapport 2021)
    assert docs[-2].label == "rapport_2021"
    assert docs[-1].cache_after is False  # le sujet cible n'est jamais mis en cache
    assert docs[-1].label == "sujet"


def test_annales_documents_sans_annales(monkeypatch, tmp_path):
    """Sans annale sur disque, aucun point de cache supplémentaire n'est posé."""
    monkeypatch.setattr(bellecopie.corpus, "annales_anterieures", lambda m, a, c, f: [])
    monkeypatch.setattr(bellecopie.corpus, "copie_existante", lambda c, f, m, a: None)

    programmes = [tmp_path / "prog.md"]
    docs = levels._annales_documents("X-ENS", "MP", "Maths A", 2022, programmes, tmp_path / "s.pdf")
    assert [d.cache_after for d in docs] == [True, False]
