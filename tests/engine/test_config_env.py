"""Variables d'environnement du projet : préfixe BELLECOPIE_ seul, l'ancien PREPA_ signalé."""

from __future__ import annotations

import pytest

from bellecopie import config


def test_prefixe_bellecopie_lu(monkeypatch):
    monkeypatch.setenv("BELLECOPIE_ESSAI_MODEL", "m-nouveau")
    assert config.env_projet("ESSAI_MODEL", "defaut") == "m-nouveau"


def test_ancien_prefixe_ignore_mais_signale(monkeypatch):
    monkeypatch.delenv("BELLECOPIE_ESSAI_MODEL", raising=False)
    monkeypatch.setenv("PREPA_ESSAI_MODEL", "m-ancien")
    with pytest.warns(UserWarning, match="BELLECOPIE_ESSAI_MODEL"):
        assert config.env_projet("ESSAI_MODEL", "defaut") == "defaut"
