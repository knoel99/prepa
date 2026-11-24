"""Provenance observée sur les trois protocoles de génération, sans appel réseau."""

from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from bellecopie.llm.anthropic_provider import AnthropicProvider
from bellecopie.llm.openai_compat import VARIANTES, OpenAICompatibleProvider


def _compatible(nom):
    moteur = object.__new__(OpenAICompatibleProvider)
    moteur.cfg = VARIANTES[nom]
    moteur.model = moteur.cfg.model
    moteur.name = nom
    moteur.speed = "standard"
    moteur._client = Mock()
    return moteur


def _delta(texte, fin, **champs):
    choix = SimpleNamespace(delta=SimpleNamespace(content=texte), finish_reason=fin)
    return SimpleNamespace(choices=[choix], **champs)


def test_chat_effort_plafonne_tiers_des_continuations():
    moteur = _compatible("openai-small")
    appel = moteur._client.chat.completions.create
    appel.side_effect = [
        [
            _delta("A", "length", model="modele-date"),
            SimpleNamespace(choices=[], service_tier="priority"),
        ],
        [_delta("B", "length", model="modele-date")],
        [_delta("C", "stop", model="modele-date", service_tier="default")],
    ]
    resultat = moteur.generate("", "répondre", [], effort="xhigh")
    assert all(partie.kwargs["reasoning_effort"] == "high" for partie in appel.call_args_list)
    assert resultat.meta["parametres_effectifs"] == {
        "provider": "openai",
        "model": "modele-date",
        "effort": "high",
        "service_tier": "priority → non renseigné → default",
        "continuations": [
            {"model": "modele-date", "service_tier": "priority"},
            {"model": "modele-date", "service_tier": None},
            {"model": "modele-date", "service_tier": "default"},
        ],
    }
    assert resultat.meta["modele"]["model"] == moteur.model
    assert resultat.meta["modele"]["provider"] == "openai-small"


def test_responses_modele_demande_si_absent_et_pas_de_palier_implicite():
    moteur = _compatible("openai-pro")
    appel = moteur._client.with_options.return_value.responses.create
    appel.return_value = SimpleNamespace(output_text="réponse", status="completed")
    resultat = moteur.generate("", "répondre", [], effort="xhigh")
    assert "reasoning" not in appel.call_args.kwargs
    assert resultat.meta["parametres_effectifs"] == {
        "provider": "openai",
        "model": moteur.model,
        "effort": None,
        "service_tier": None,
    }


def test_responses_modele_et_tier_declares():
    moteur = _compatible("openai-pro")
    appel = moteur._client.with_options.return_value.responses.create
    appel.side_effect = [
        SimpleNamespace(
            id="r1",
            model="m1",
            output_text="a",
            service_tier="default",
            status="incomplete",
            incomplete_details=SimpleNamespace(reason="max_output_tokens"),
        ),
        SimpleNamespace(model="m2", output_text="b", service_tier="priority", status="completed"),
    ]
    resultat = moteur.generate("", "répondre", [])
    assert resultat.meta["parametres_effectifs"]["model"] == "m1 → m2"
    assert resultat.meta["parametres_effectifs"]["service_tier"] == "default → priority"
    assert resultat.meta["parametres_effectifs"]["continuations"] == [
        {"model": "m1", "service_tier": "default"},
        {"model": "m2", "service_tier": "priority"},
    ]
    assert appel.call_args.kwargs["previous_response_id"] == "r1"


@pytest.mark.parametrize(
    ("variante", "tier", "effort_attendu"),
    [("opus-fast", "standard", "high"), ("opus-fast", None, "high"), ("haiku", None, None)],
)
def test_anthropic_vitesse_distincte_du_service_tier(variante, tier, effort_attendu):
    moteur = object.__new__(AnthropicProvider)
    moteur.name, moteur.model = variante, "alias"
    moteur.speed = "fast" if variante == "opus-fast" else "standard"
    moteur._client = Mock()
    appel = (
        moteur._client.beta.messages if moteur.speed == "fast" else moteur._client.messages
    ).stream
    final = SimpleNamespace(
        model="instantane",
        content=[SimpleNamespace(type="text", text="réponse")],
        stop_reason="end_turn",
        usage=SimpleNamespace(service_tier=tier),
    )
    flux = Mock()
    flux.__iter__ = Mock(return_value=iter([]))
    flux.get_final_message.return_value = final
    appel.return_value = nullcontext(flux)
    resultat = moteur.generate("", "répondre", [])
    assert appel.call_args.kwargs.get("output_config", {}).get("effort") == effort_attendu
    assert appel.call_args.kwargs.get("speed") == ("fast" if moteur.speed == "fast" else None)
    assert resultat.meta["parametres_effectifs"] == {
        "provider": "anthropic",
        "model": "instantane",
        "effort": effort_attendu,
        "service_tier": tier,
    }


@pytest.mark.parametrize(
    ("nom", "distributeur"), [("deepseek-r1", "openrouter"), ("kimi-large", "moonshot")]
)
def test_chat_publie_le_distributeur_de_la_variante(nom, distributeur):
    moteur = _compatible(nom)
    moteur._client.chat.completions.create.return_value = [_delta("a", "stop")]
    resultat = moteur.generate("", "répondre", [])
    assert resultat.meta["parametres_effectifs"]["provider"] == distributeur
    assert resultat.meta["modele"]["provider"] == nom


def test_chronologie_des_couples_garde_les_repetitions_et_les_absences():
    from bellecopie.llm.common import parametres_execution

    a = ("version-a", "default")
    b = (None, "priority")
    journal = parametres_execution("openai", "alias", None, [a, a, b, a])
    assert journal["continuations"] == [
        {"model": "version-a", "service_tier": "default"},
        {"model": "version-a", "service_tier": "default"},
        {"model": None, "service_tier": "priority"},
        {"model": "version-a", "service_tier": "default"},
    ]
    assert "continuations" not in parametres_execution("openai", "alias", None, [a, a])
