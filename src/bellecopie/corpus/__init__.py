"""Package corpus : acquisition reproductible et résolution des documents sources.

- manifest  : le dictionnaire CORPUS (chemin -> URL) ;
- download  : téléchargement / vérification du corpus PDF ;
- index     : résolution des chemins sujet / rapport / copie IA d'une épreuve ;
- millesime : sélection des programmes officiels selon l'année de l'épreuve.
"""

from __future__ import annotations

from . import download, index, manifest, millesime, urls
from .index import ExamPaths, annales_anterieures, chemins_epreuve, copie_existante, slug
from .millesime import programme_pour_annee
from .urls import urls_epreuve

__all__ = [
    "download",
    "index",
    "manifest",
    "millesime",
    "urls",
    "ExamPaths",
    "annales_anterieures",
    "chemins_epreuve",
    "copie_existante",
    "slug",
    "programme_pour_annee",
    "urls_epreuve",
]
