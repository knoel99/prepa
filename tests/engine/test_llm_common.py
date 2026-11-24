"""Tests de la logique partagée des providers (bellecopie.llm.common) — hors-ligne.

Couvre le comptage des questions, la construction des métadonnées, le parsing de la
sortie structurée, la relance sur erreur transitoire et la mémoïsation des PDF.
"""

from __future__ import annotations

import pytest

from bellecopie.llm import anthropic_provider
from bellecopie.llm.common import (
    compter_questions,
    construire_meta,
    est_transitoire,
    parser_sortie_structuree,
    relancer_api,
)

# --- Comptage des questions -----------------------------------------------------------


def test_compter_questions_copie_et_audit():
    texte = (
        "| Question | Attendu |\n| 1a | ok |\n| 1b | ok |\n| 2 | ok |\n"
        "## Question 1a\nréponse\n## Question 2\nréponse\n"
    )
    done, total = compter_questions(texte)
    assert (done, total) == (2, 3)


def test_compter_questions_texte_vide():
    assert compter_questions("") == (0, 0)


# --- Métadonnées ----------------------------------------------------------------------


def test_construire_meta_structure():
    meta = construire_meta(
        provider="opus",
        model="claude-opus-4-8",
        speed="standard",
        effort="high",
        max_tokens=64000,
        parties=2,
        duree_s=125.6,
        usage={"input": 1000, "cache_read": 500, "output": 2000},
        cout_usd=1.23456,
        stop_reason="end_turn",
        texte="| 1 |\n## Question 1\n",
    )
    assert meta["modele"]["provider"] == "opus"
    assert meta["parties"] == 2
    assert meta["duree_hms"] == "2 min 05 s"
    assert meta["usage"] == {"input": 1000, "cache_creation": 0, "cache_read": 500, "output": 2000}
    assert meta["cout_usd"] == 1.2346
    assert meta["questions"] == {"repondues": 1, "total": 1, "pourcentage": 100}


def test_construire_meta_cout_inconnu():
    meta = construire_meta(
        provider="nvidia-large",
        model="nemotron",
        speed="standard",
        effort="high",
        max_tokens=32000,
        parties=1,
        duree_s=3.0,
        usage={},
        cout_usd=None,
        stop_reason="stop",
        texte="",
    )
    assert meta["cout_usd"] is None
    assert meta["questions"]["pourcentage"] is None


# --- Sortie structurée ------------------------------------------------------------------


def test_parser_sortie_structuree():
    assert parser_sortie_structuree('{"a": 1}', {"type": "object"}, "test") == {"a": 1}
    assert parser_sortie_structuree("pas du json", {"type": "object"}, "test") is None
    assert parser_sortie_structuree('{"a": 1}', None, "test") is None


# --- Relance sur erreur transitoire ------------------------------------------------------


class _ErreurStatut(Exception):
    def __init__(self, status_code):
        self.status_code = status_code
        super().__init__(f"statut {status_code}")


class _FausseConnectionError(Exception):
    pass


def test_est_transitoire():
    assert est_transitoire(_ErreurStatut(429))
    assert est_transitoire(_ErreurStatut(529))
    assert not est_transitoire(_ErreurStatut(400))
    assert est_transitoire(_FausseConnectionError())
    assert not est_transitoire(ValueError("boom"))
    # urllib (téléchargement du corpus) : HTTPError porte `code`, URLError = réseau.
    from urllib.error import HTTPError, URLError

    assert est_transitoire(HTTPError("https://x", 503, "indispo", {}, None))
    assert est_transitoire(HTTPError("https://x", 429, "trop", {}, None))
    assert not est_transitoire(HTTPError("https://x", 404, "absent", {}, None))
    assert est_transitoire(URLError(ConnectionRefusedError()))


def test_relancer_api_reussit_apres_echecs(monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)
    appels = {"n": 0}

    def fn():
        appels["n"] += 1
        if appels["n"] < 3:
            raise _ErreurStatut(503)
        return "ok"

    assert relancer_api(fn, tentatives=3, nom="test") == "ok"
    assert appels["n"] == 3


def test_relancer_api_ne_masque_pas_les_erreurs_permanentes(monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)
    appels = {"n": 0}

    def fn():
        appels["n"] += 1
        raise ValueError("erreur permanente")

    with pytest.raises(ValueError):
        relancer_api(fn, tentatives=3, nom="test")
    assert appels["n"] == 1  # aucune relance sur une erreur non transitoire


def test_relancer_api_abandonne_apres_le_quota(monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)

    appels = {"n": 0}

    def fn():
        appels["n"] += 1
        raise _ErreurStatut(429)

    with pytest.raises(_ErreurStatut):
        relancer_api(fn, tentatives=3, nom="test")
    assert appels["n"] == 3  # trois essais, pas un de plus


# --- Mémoïsation des PDF (fournisseur Anthropic) -----------------------------------------


def test_pdf_b64_memoise(tmp_path):
    pdf = tmp_path / "doc.pdf"
    pdf.write_bytes(b"%PDF-1.4 contenu initial")

    d1 = anthropic_provider._pdf_b64(pdf)
    # Même fichier inchangé : le cache doit servir la même valeur sans relire.
    assert anthropic_provider._pdf_b64(pdf) is d1

    # Fichier modifié (taille différente) : le cache est invalidé.
    pdf.write_bytes(b"%PDF-1.4 contenu modifie et rallonge")
    d2 = anthropic_provider._pdf_b64(pdf)
    assert d2 != d1


# --- Flux des fournisseurs compatibles OpenAI --------------------------------------------


def test_suivre_accepte_un_delta_en_blocs():
    """Mistral renvoie `delta.content` en blocs typés là où les autres envoient une chaîne :
    les deux formes doivent aboutir au même texte (sinon TypeError en pleine génération)."""
    from types import SimpleNamespace as N

    from bellecopie.llm.openai_compat import OpenAICompatibleProvider

    def chunk(contenu, finish=None):
        return N(usage=None, choices=[N(delta=N(content=contenu), finish_reason=finish)])

    flux = [
        chunk("Bonjour "),  # forme chaîne (OpenAI, Gemini…)
        chunk([N(text="le "), N(text="monde")]),  # forme blocs (Mistral)
        chunk(None, finish="stop"),
    ]
    texte, finish, _ = OpenAICompatibleProvider._suivre(N(name="test"), flux)
    assert texte == "Bonjour le monde"
    assert finish == "stop"
