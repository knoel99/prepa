"""Défauts de process quand les variables Django ne sont pas posées.

Le client de test force DEBUG et `testserver` dans `manage.py`. Ces vérifications
lancent un interpréteur neuf, sans hériter de cet environnement.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from django.test import SimpleTestCase

_API = Path(__file__).resolve().parents[1]


def _environnement_nu(**extra: str) -> dict[str, str]:
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": os.environ.get("HOME", ""),
        "LANG": os.environ.get("LANG", "C.UTF-8"),
        "DJANGO_SETTINGS_MODULE": "config.settings",
    }
    pythonpath = os.environ.get("PYTHONPATH")
    if pythonpath:
        env["PYTHONPATH"] = pythonpath
    env.update(extra)
    return env


class DefautsSecuriteTests(SimpleTestCase):
    def test_debug_eteint_et_hotes_locaux(self):
        script = (
            "import django\n"
            "django.setup()\n"
            "from django.conf import settings\n"
            "assert settings.DEBUG is False, settings.DEBUG\n"
            "publics = ['sujet-corriges.ai', 'www.sujet-corriges.ai',"
            " 'labellecopie.fr', 'www.labellecopie.fr']\n"
            "hotes = ['localhost', '127.0.0.1', *publics]\n"
            "assert settings.ALLOWED_HOSTS == hotes, settings.ALLOWED_HOSTS\n"
            "assert settings.CSRF_TRUSTED_ORIGINS == [f'https://{h}' for h in publics]\n"
            "assert settings.BELLECOPIE_MARQUE == 'Sujets et corrigés.ai'\n"
            "assert settings.BELLECOPIE_ORIGINE_PUBLIQUE == 'https://sujet-corriges.ai'\n"
            "assert settings.DEFAULT_FROM_EMAIL == "
            "'Sujets et corrigés.ai <ne-pas-repondre@labellecopie.fr>'\n"
            "assert settings.SECURE_SSL_REDIRECT is True\n"
            "assert settings.SECURE_REDIRECT_EXEMPT == [r'^healthz$']\n"
            "assert settings.DATABASES['default']['CONN_HEALTH_CHECKS'] is True\n"
        )
        resultat = subprocess.run(
            [sys.executable, "-c", script],
            cwd=_API,
            env=_environnement_nu(DJANGO_SECRET_KEY="cle-de-test-uniquement"),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(resultat.returncode, 0, resultat.stderr)

    def test_secret_obligatoire_hors_debug(self):
        script = (
            "try:\n"
            "    import django\n"
            "    django.setup()\n"
            "except Exception as exc:\n"
            "    raise SystemExit(0 if 'DJANGO_SECRET_KEY' in str(exc) else 1)\n"
            "raise SystemExit(2)\n"
        )
        resultat = subprocess.run(
            [sys.executable, "-c", script],
            cwd=_API,
            env=_environnement_nu(),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(resultat.returncode, 0, resultat.stderr)
