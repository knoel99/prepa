"""Cache mémoire des corps Markdown lus sur R2 pour une fiche.

Un process, un cache. Durée de vie d'environ 60 s, comme le
``Cache-Control`` des réponses JSON et l'inventaire des clés. Plafond
d'octets et d'entrées : une rafale de fiches ne retient pas tout le seau.

Le cache est thread-safe (worker gthread). Il ne couvre que le texte R2,
pas la réponse entière : une copie publiée en base ou une validation
restent lues à chaque requête. ``sync_catalog_from_r2`` le vide après une
écriture. Les autres workers, eux, attendent au plus le TTL — pas de cache
partagé, rien à payer.
"""

from __future__ import annotations

import threading
import time
from collections import OrderedDict
from dataclasses import dataclass

# Même ordre de grandeur que le max-age JSON du catalogue.
TTL_SECONDES = 60
# 16 Mio par worker. Deux workers : 32 Mio, loin du quota de 512.
MAX_OCTETS = 16 * 1024 * 1024
MAX_ENTREES = 64


def _maintenant() -> float:
    return time.monotonic()


@dataclass
class _Entree:
    texte: str
    octets: int
    expire: float


class CacheMarkdown:
    """LRU borné. Une entrée plus grosse que le plafond n'est pas stockée."""

    def __init__(
        self,
        *,
        ttl: float = TTL_SECONDES,
        max_octets: int = MAX_OCTETS,
        max_entrees: int = MAX_ENTREES,
    ):
        if ttl <= 0 or max_octets < 1 or max_entrees < 1:
            raise ValueError("bornes de cache invalides")
        self.ttl = ttl
        self.max_octets = max_octets
        self.max_entrees = max_entrees
        self._entrees: OrderedDict[str, _Entree] = OrderedDict()
        self._octets = 0
        self._verrou = threading.Lock()

    @property
    def octets(self) -> int:
        with self._verrou:
            return self._octets

    @property
    def taille(self) -> int:
        with self._verrou:
            return len(self._entrees)

    def lire(self, cle: str) -> str | None:
        with self._verrou:
            entree = self._entrees.get(cle)
            if entree is None:
                return None
            if entree.expire <= _maintenant():
                self._retirer(cle)
                return None
            self._entrees.move_to_end(cle)
            return entree.texte

    def ecrire(self, cle: str, texte: str) -> None:
        if not cle or not texte:
            return
        octets = len(texte.encode("utf-8"))
        if octets > self.max_octets:
            return
        with self._verrou:
            maintenant = _maintenant()
            self._purger_expirees(maintenant)
            if cle in self._entrees:
                self._retirer(cle)
            while self._entrees and (
                self._octets + octets > self.max_octets or len(self._entrees) >= self.max_entrees
            ):
                self._retirer(next(iter(self._entrees)))
            self._entrees[cle] = _Entree(texte, octets, maintenant + self.ttl)
            self._octets += octets

    def vider(self) -> None:
        with self._verrou:
            self._entrees.clear()
            self._octets = 0

    def _retirer(self, cle: str) -> None:
        entree = self._entrees.pop(cle)
        self._octets -= entree.octets

    def _purger_expirees(self, maintenant: float) -> None:
        perimees = [cle for cle, entree in self._entrees.items() if entree.expire <= maintenant]
        for cle in perimees:
            self._retirer(cle)


cache_markdown = CacheMarkdown()


def vider_cache_markdown() -> None:
    """Oublie les corps mis en cache. Appelé après une écriture du catalogue."""
    cache_markdown.vider()
