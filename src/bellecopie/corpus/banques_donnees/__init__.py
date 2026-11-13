"""Registre des banques externes, un fichier de données par banque et par session.

Chaque module `<banque>_<annee>.py` expose `EPREUVES: list[EpreuveExterne]` ; les modules
dont le nom commence par `_` sont des assistants. `corpus.banques` les agrège tous, triés
par nom de module. Les listes 2026 historiques restent dans `corpus.banques`.
"""

# `banques` d'abord : importer directement un module de données ne doit pas le trouver
# à moitié initialisé quand `banques` l'agrège (les deux modules s'importent).
from .. import banques as _banques  # noqa: F401
