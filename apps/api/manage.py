#!/usr/bin/env python
"""Utilitaire de ligne de commande Django pour le SaaS La Belle Copie (apps/api/)."""

from __future__ import annotations

import os
import secrets
import sys


def _secret_de_test_si_absent(argv: list[str]) -> None:
    """Pose un secret aléatoire pour `manage.py test` s'il n'est pas déjà là.

    La valeur vit dans l'environnement du process, pas dans le dépôt.
    """
    if len(argv) < 2 or argv[1] != "test":
        return
    if (os.environ.get("BELLECOPIE_FRONT_SECRET") or "").strip():
        return
    os.environ["BELLECOPIE_FRONT_SECRET"] = secrets.token_urlsafe(32)


def main() -> None:
    _secret_de_test_si_absent(sys.argv)
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:  # pragma: no cover
        raise ImportError(
            "Django introuvable. Installez les dépendances web : "
            "pip install -e '.[web]' (depuis la racine du dépôt)."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
