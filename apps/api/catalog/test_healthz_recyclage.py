"""La sonde ``/healthz`` ne recycle pas le worker gunicorn.

``--max-requests`` compte chaque requête. Render interroge ``/healthz``
en continu. Le test rejoue la commande de ``render.yaml`` avec un plafond
de 2, pour voir le recyclage sans attendre 500 requêtes.
"""

from __future__ import annotations

import os
import re
import shlex
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

from django.test import SimpleTestCase

RACINE = Path(__file__).resolve().parents[3]
API = RACINE / "apps" / "api"
DRAPEAUX = ("--worker-class gthread", "--workers 1", "--threads 3")


def _commande_api() -> str:
    texte = (RACINE / "render.yaml").read_text(encoding="utf-8")
    bloc = texte.split("name: bellecopie-api", 1)[1].split("name: bellecopie-front", 1)[0]
    trouve = re.search(r'startCommand: "(.*)"', bloc)
    if trouve is None:
        raise AssertionError("startCommand de bellecopie-api introuvable")
    return trouve.group(1)


def _port_libre() -> int:
    with socket.socket() as prise:
        prise.bind(("127.0.0.1", 0))
        return prise.getsockname()[1]


def _remplacer(argv: list[str], drapeau: str, valeur: str) -> None:
    argv[argv.index(drapeau) + 1] = valeur


def _argv_gunicorn(commande: str, port: int, repertoire: Path) -> list[str]:
    morceaux = shlex.split(commande)
    argv = morceaux[morceaux.index("gunicorn") + 1 :]
    argv[argv.index("config.wsgi:application")] = "app:app"
    _remplacer(argv, "--bind", f"127.0.0.1:{port}")
    _remplacer(argv, "--max-requests", "2")
    _remplacer(argv, "--max-requests-jitter", "0")
    _remplacer(argv, "--timeout", "10")
    _remplacer(argv, "--graceful-timeout", "3")
    if "-c" in argv:
        chemin = argv[argv.index("-c") + 1]
        if not Path(chemin).is_absolute():
            argv[argv.index("-c") + 1] = str(API / chemin)
    binaire = [shutil.which("gunicorn") or sys.executable]
    if binaire == [sys.executable]:
        binaire.append("-m")
        binaire.append("gunicorn")
    argv[0:0] = [*binaire, "--chdir", str(repertoire)]
    return argv


def _attendre(url: str, proc: subprocess.Popen[str]) -> None:
    echec: Exception | None = None
    for _ in range(50):
        if proc.poll() is not None:
            break
        try:
            with urllib.request.urlopen(url, timeout=0.5) as reponse:
                if reponse.status == 200:
                    return
        except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
            echec = exc
        time.sleep(0.1)
    raise AssertionError(f"gunicorn n'a pas répondu ({echec})")


class RecyclageSondeTests(SimpleTestCase):
    def test_la_sonde_ne_recycle_pas_le_worker(self):
        commande = _commande_api()
        for drapeau in DRAPEAUX:
            self.assertIn(drapeau, commande)

        with tempfile.TemporaryDirectory() as dossier:
            repertoire = Path(dossier)
            (repertoire / "app.py").write_text(
                "def app(environ, start_response):\n"
                "    start_response('200 OK', [('Content-Type', 'text/plain')])\n"
                "    return [b'ok']\n",
                encoding="utf-8",
            )
            journal = repertoire / "gunicorn.log"
            port = _port_libre()
            argv = _argv_gunicorn(commande, port, repertoire)
            argv += ["--access-logfile", str(journal), "--error-logfile", str(journal)]
            proc = subprocess.Popen(
                argv,
                cwd=repertoire,
                # Le plafond de 2 de la ligne de commande, pas celui de post_fork.
                env={**os.environ, "BELLECOPIE_GUNICORN_PLAFOND": "0"},
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
                text=True,
            )
            try:
                base = f"http://127.0.0.1:{port}"
                # /pret compte. Les sondes suivantes ne doivent pas compter.
                _attendre(f"{base}/pret", proc)
                for _ in range(6):
                    _attendre(f"{base}/healthz", proc)
                time.sleep(0.3)
                texte = journal.read_text(encoding="utf-8")
                self.assertEqual(texte.count("Booting worker"), 1, texte)
                self.assertNotIn("Autorestarting worker", texte)
                for _ in range(2):
                    _attendre(f"{base}/autre", proc)
                time.sleep(0.4)
                texte = journal.read_text(encoding="utf-8")
                self.assertIn("Autorestarting worker", texte)
                self.assertGreaterEqual(texte.count("Booting worker"), 2, texte)
            finally:
                if proc.poll() is None:
                    os.killpg(proc.pid, signal.SIGTERM)
                    try:
                        proc.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        os.killpg(proc.pid, signal.SIGKILL)
                        proc.wait(timeout=5)

        doc = (RACINE / "docs" / "DEPLOIEMENT.md").read_text(encoding="utf-8")
        for drapeau in DRAPEAUX:
            self.assertIn(drapeau, doc)
        if "-c config/gunicorn_conf.py" in commande:
            self.assertIn("gunicorn_conf.py", doc)


class ReglagesGunicornTests(SimpleTestCase):
    def test_prechargement_et_plafond_releve_dans_la_configuration(self):
        texte = (API / "config" / "gunicorn_conf.py").read_text(encoding="utf-8")
        self.assertIn("preload_app = True", texte)
        espace: dict[str, object] = {}
        exec(compile(texte, "gunicorn_conf.py", "exec"), espace)  # noqa: S102
        worker = type("Worker", (), {"max_requests": 500})()
        espace["post_fork"](None, worker)
        self.assertGreaterEqual(worker.max_requests, 3000)
        self.assertLessEqual(worker.max_requests, 3500)

    def test_wsgi_ferme_la_connexion_avant_le_fork(self):
        texte = (API / "config" / "wsgi.py").read_text(encoding="utf-8")
        garde = texte.index("refuser_superuser_runtime()\n")
        self.assertGreater(texte.index("connections.close_all()"), garde)
