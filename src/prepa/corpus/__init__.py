"""Package corpus : acquisition reproductible et résolution des documents sources.

- manifest  : le dictionnaire CORPUS (chemin -> URL) ;
- download  : téléchargement / vérification du corpus PDF ;
- index     : résolution des chemins sujet / rapport / corrigé d'une épreuve ;
- millesime : sélection des programmes officiels selon l'année de l'épreuve.
"""

from __future__ import annotations

from . import download, index, manifest, millesime
from .index import CheminsEpreuve, annales_anterieures, chemins_epreuve, corrige_existant, slug
from .millesime import programme_pour_annee

__all__ = [
    "download",
    "index",
    "manifest",
    "millesime",
    "CheminsEpreuve",
    "annales_anterieures",
    "chemins_epreuve",
    "corrige_existant",
    "slug",
    "programme_pour_annee",
]
