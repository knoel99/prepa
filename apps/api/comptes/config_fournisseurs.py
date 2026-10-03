"""Identifiants lus dans l'environnement. Un champ vide ferme ce fournisseur seul."""

from __future__ import annotations

import os
from dataclasses import dataclass


def _lire(nom: str) -> str:
    return (os.getenv(nom) or "").strip()


@dataclass(frozen=True)
class ConfigFournisseurs:
    google_client_id: str
    apple_client_id: str
    apple_team_id: str
    apple_key_id: str
    apple_private_key: str
    github_client_id: str
    github_client_secret: str
    openai_client_id: str
    openai_client_secret: str

    @property
    def google_pret(self) -> bool:
        return bool(self.google_client_id)

    @property
    def apple_pret(self) -> bool:
        # Le secret client Apple est un JWT signé : la clé privée fait partie
        # de l'identifiant du client, pas un jeton à committer.
        return bool(
            self.apple_client_id
            and self.apple_team_id
            and self.apple_key_id
            and self.apple_private_key
        )

    @property
    def github_pret(self) -> bool:
        return bool(self.github_client_id and self.github_client_secret)

    @property
    def openai_pret(self) -> bool:
        # Client public sans secret, ou confidentiel si OPENAI_CLIENT_SECRET est posé.
        return bool(self.openai_client_id)


def config_fournisseurs() -> ConfigFournisseurs:
    return ConfigFournisseurs(
        google_client_id=_lire("GOOGLE_CLIENT_ID"),
        apple_client_id=_lire("APPLE_CLIENT_ID"),
        apple_team_id=_lire("APPLE_TEAM_ID"),
        apple_key_id=_lire("APPLE_KEY_ID"),
        apple_private_key=_lire("APPLE_PRIVATE_KEY").replace("\\n", "\n"),
        github_client_id=_lire("GITHUB_CLIENT_ID"),
        github_client_secret=_lire("GITHUB_CLIENT_SECRET"),
        openai_client_id=_lire("OPENAI_CLIENT_ID"),
        openai_client_secret=_lire("OPENAI_CLIENT_SECRET"),
    )
