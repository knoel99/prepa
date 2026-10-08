"""Relance ``sync_catalog_from_r2`` depuis le process web.

Le service web démarre par gunicorn sur ``config.wsgi``. Ce module n'est pas
chargé par ``manage.py`` : ni le build (``migrate``, ``ingest_annales``), ni
un appel manuel de la commande ne lancent le fil.

Un drapeau d'environnement posé seulement sur le ``startCommand`` dirait la
même chose, en modifiant ``render.yaml`` pour rien. Le point d'entrée WSGI
suffit. Il n'y a pas de service cron, et pas d'appel en fin de
``sync_docs_to_r2``.

Chaque worker gunicorn importerait le fil. ``pg_try_advisory_lock`` n'en
laisse qu'un exécuter la commande. Les autres passent leur tour. Hors
Postgres, le fil ne lance rien : le verrou n'existe pas.

Le fil est lancé à l'import de ``wsgi.py``, mais le premier passage attend
``DELAI_PREMIER_PASSAGE``. Charger boto3 et lister R2 pendant ce chargement
prend le verrou d'import : le worker ne répond plus à ``/healthz`` et
gunicorn le tue (``WORKER TIMEOUT``).
"""

from __future__ import annotations

import logging
import sys
import threading
import time

from django.core.management import call_command

logger = logging.getLogger(__name__)

# 15 minutes entre deux passages, une fois le worker en service.
INTERVALLE_SECONDES = 15 * 60
# Le worker finit d'importer, ouvre le port et répond à /healthz avant que
# ce fil ne charge la commande. Au-dessus du délai de sonde Render (5 s),
# en dessous du timeout gunicorn (60 s).
DELAI_PREMIER_PASSAGE = 20
# Couple stable, propre à cette commande. Pas une clé métier.
_CLE_VERROU = (7482, 1081)

_deja_lance = False
_garde_lancement = threading.Lock()


def est_processus_web() -> bool:
    """Vrai quand gunicorn a chargé l'application. Faux pour manage.py."""
    return "gunicorn" in sys.modules


def demarrer_sync_periodique() -> None:
    """Démarre le fil daemon, une fois par process, et seulement sous gunicorn."""
    global _deja_lance
    if not est_processus_web():
        return
    with _garde_lancement:
        if _deja_lance:
            return
        _deja_lance = True
    fil = threading.Thread(target=_boucle, name="sync-catalogue-r2", daemon=True)
    fil.start()


def passer_une_fois() -> None:
    """Un passage : le verrou, puis la commande. Sans verrou, rien n'est lancé."""
    if not _prendre_verrou():
        logger.debug("sync catalogue R2 déjà tenu par un autre worker")
        return
    try:
        call_command("sync_catalog_from_r2")
    except Exception:
        logger.exception("sync_catalog_from_r2 a échoué")
    finally:
        _relacher_verrou()


def _boucle() -> None:
    time.sleep(DELAI_PREMIER_PASSAGE)
    _tourner()


def _tourner() -> None:
    from django.db import connections

    while True:
        try:
            passer_une_fois()
        except Exception:
            logger.exception("passage de sync catalogue R2 interrompu")
        finally:
            connections.close_all()
        time.sleep(INTERVALLE_SECONDES)


def _prendre_verrou() -> bool:
    from django.db import connection

    if connection.vendor != "postgresql":
        return False
    with connection.cursor() as curseur:
        curseur.execute("SELECT pg_try_advisory_lock(%s, %s)", list(_CLE_VERROU))
        (pris,) = curseur.fetchone()
    return bool(pris)


def _relacher_verrou() -> None:
    from django.db import connection

    if connection.vendor != "postgresql":
        return
    with connection.cursor() as curseur:
        curseur.execute("SELECT pg_advisory_unlock(%s, %s)", list(_CLE_VERROU))
