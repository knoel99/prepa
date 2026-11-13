"""Assistant des fichiers `ccinp_<annee>.py` (CCINP, ex-CCP, sessions ≤ 2025)."""

from __future__ import annotations

from ..banques import EpreuveExterne

# `annales écrits` (espace et accent) percent-encodé : c'est le nom du répertoire.
_BASE = "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/"


def _url(chemin: str | None) -> str | None:
    if chemin is None or chemin.startswith("https://"):
        return chemin
    return _BASE + chemin


def ccinp(
    annee: int, filiere: str, matiere: str, sujet: str, rapport: str | None
) -> EpreuveExterne:
    """Épreuve CCINP : sujet et rapport relevés sur la page « Annales » de la filière.

    Les chemins sont relatifs à `annales écrits/` et suivent l'arborescence de la session
    (`MP/2019/…` jusqu'en 2019, `2021/MP/…` ensuite) ; le `?download=true` du site est
    retiré (même PDF). Le concours s'appelait CCP jusqu'en 2018 : on garde « CCINP » pour
    que le slug ne change pas d'une session à l'autre.
    """
    return EpreuveExterne("CCINP", filiere, matiere, annee, _url(sujet), _url(rapport))
