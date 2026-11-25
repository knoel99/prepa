"""Retire ``/healthz`` du compteur ``--max-requests`` de gunicorn.

``ThreadWorker.handle_request`` incrémente ``nr`` avant l'application, puis
arrête le worker quand ``nr`` atteint le plafond. Render appelle ``/healthz``
environ 14 fois par minute. Avec ``--max-requests 500``, le worker
redémarre en moins d'une heure, même sans autre trafic.

Le plafond reste pour les autres chemins. ``SELECT 1`` reste dans la vue
``healthz``. Un 200 sans Postgres ferait prendre le trafic.

Deux sondes peuvent se croiser dans le même worker. On relève le plafond
une fois, on compte les sondes en cours, et on le remet quand la dernière
sort. Sinon la seconde sonde restaurerait ``sys.maxsize`` pour de bon.
"""

from __future__ import annotations

import os
import random
import sys
import threading

from gunicorn.workers.gthread import ThreadWorker

# Réglages lus par gunicorn (`-c`). La commande de démarrage enregistrée dans Render
# ne suit pas `render.yaml` après sa création ; ce fichier part avec chaque déploiement.
#
# Préchargement : Django est chargé une fois dans le maître. Un worker recyclé reprend
# en ~2 s au lieu de 4 à 6 s sans réponse : l'unique worker rechargeait tout à 0,5 CPU
# pendant que le front coupe ses appels à 3 s. `wsgi.py` ferme sa connexion Postgres
# avant le fork. Banc 0,5 CPU / 512 Mo du 25 novembre 2026 : 205 Mio au plus, maître et
# worker compris (pages partagées).
preload_app = True

# Plafond de requêtes d'un worker : 3000 (+0 à 500), au lieu des 500 (+100) de la ligne
# de commande, qui le faisaient redémarrer toutes les 18 à 50 s sous la charge du front.
# `post_fork` s'applique après la ligne de commande, qui garde sinon la priorité.
# `BELLECOPIE_GUNICORN_PLAFOND=0` garde le plafond de la ligne de commande (tests).
PLAFOND_REQUETES = int(os.environ.get("BELLECOPIE_GUNICORN_PLAFOND", "3000"))
ALEA_REQUETES = 500


def post_fork(server: object, worker: object) -> None:
    if PLAFOND_REQUETES > 0:
        worker.max_requests = PLAFOND_REQUETES + random.randint(0, ALEA_REQUETES)


_SONDE = "/healthz"
_INIT_VERROU = threading.Lock()


def _chemin(req: object) -> str:
    chemin = getattr(req, "path", "") or ""
    if isinstance(chemin, bytes):
        chemin = chemin.decode("latin-1", "replace")
    return chemin.split("?", 1)[0]


def _etat(worker: ThreadWorker) -> None:
    if getattr(worker, "_sonde_verrou", None) is not None:
        return
    with _INIT_VERROU:
        if getattr(worker, "_sonde_verrou", None) is None:
            worker._sonde_verrou = threading.Lock()
            worker._sondes_en_cours = 0


def _envelopper(methode):
    if getattr(methode, "_sonde_exclue", False):
        return methode

    def handle(self, req, *args, **kwargs):
        if _chemin(req) != _SONDE:
            return methode(self, req, *args, **kwargs)
        _etat(self)
        with self._sonde_verrou:
            if self._sondes_en_cours == 0:
                self._plafond_reel = self.max_requests
            self._sondes_en_cours += 1
            self.max_requests = sys.maxsize
        try:
            return methode(self, req, *args, **kwargs)
        finally:
            with self._sonde_verrou:
                self._sondes_en_cours -= 1
                if self.nr > 0:
                    self.nr -= 1
                if self._sondes_en_cours == 0:
                    plafond = self._plafond_reel
                    self.max_requests = plafond
                    if self.alive and self.nr >= plafond:
                        self.log.info("Autorestarting worker after current request.")
                        self.alive = False

    handle._sonde_exclue = True
    return handle


ThreadWorker.handle_request = _envelopper(ThreadWorker.handle_request)
if hasattr(ThreadWorker, "handle_http2_request"):
    ThreadWorker.handle_http2_request = _envelopper(ThreadWorker.handle_http2_request)
