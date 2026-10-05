"""Correspondance d'une adresse avec la liste de domaines autorisés.

Un motif sans `*` accepte le domaine exact et ses sous-domaines
(`lab.cnrs.fr` pour `cnrs.fr`). Un motif `ac-*.fr` accepte un label
`ac-` suivi d'un nom d'académie, et les sous-domaines de ce domaine
(`lycee.ac-paris.fr`). `evilcnrs.fr` ne correspond pas à `cnrs.fr` :
le suffixe doit être un label entier, précédé d'un point.
"""

from __future__ import annotations

import re
from collections.abc import Sequence

_LABEL = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$")


class DomaineRefuse(Exception):
    """L'adresse n'appartient pas à un domaine de la liste."""


def message_domaine_refuse(email: str, *, deja_envoye: bool = False) -> str:
    domaine = domaine_de(email) or "inconnu"
    if deja_envoye:
        suite = "Le rôle vérifié n'est pas attribué."
    else:
        suite = "Aucun lien n'a été envoyé, et le rôle vérifié n'est pas attribué."
    return f"Le domaine « {domaine} » ne figure pas parmi les domaines autorisés. {suite}"


def domaine_de(email: str) -> str | None:
    """Partie domaine d'une adresse, en minuscules, ou None si elle est illisible."""
    if not isinstance(email, str):
        return None
    adresse = email.strip().lower()
    if adresse.endswith("."):
        adresse = adresse[:-1]
    if adresse.count("@") != 1:
        return None
    local, domaine = adresse.split("@", 1)
    if not local or not _domaine_valide(domaine):
        return None
    return domaine


def correspond(domaine: str, motif: str) -> bool:
    """Vrai si `domaine` est le motif ou un de ses sous-domaines."""
    if not _domaine_valide(domaine):
        return False
    motif_propre = motif.strip().lower()
    if motif_propre.endswith("."):
        motif_propre = motif_propre[:-1]
    if not motif_propre or "*" in motif_propre and motif_propre.count("*") != 1:
        return False
    parties = motif_propre.split(".")
    if any(not partie or partie.count("*") > 1 for partie in parties):
        return False
    labels = domaine.split(".")
    if len(labels) < len(parties):
        return False
    base = labels[-len(parties) :]
    return all(_label_motif(label, partie) for label, partie in zip(base, parties, strict=True))


def email_autorise(email: str, motifs: Sequence[str] | None = None) -> bool:
    domaine = domaine_de(email)
    if domaine is None:
        return False
    if motifs is None:
        from django.conf import settings

        motifs = settings.DOMAINES_EMAIL_VERIFIE
    return any(correspond(domaine, motif) for motif in motifs)


def _domaine_valide(domaine: str) -> bool:
    if not domaine or ".." in domaine or domaine.startswith(".") or domaine.endswith("."):
        return False
    labels = domaine.split(".")
    if len(labels) < 2:
        return False
    return all(_LABEL.fullmatch(label) is not None for label in labels)


def _label_motif(label: str, partie: str) -> bool:
    if "*" not in partie:
        return label == partie
    if not _LABEL.fullmatch(label):
        return False
    avant, apres = partie.split("*", 1)
    if any(caractere not in "abcdefghijklmnopqrstuvwxyz0123456789-" for caractere in avant + apres):
        return False
    if not label.startswith(avant) or not label.endswith(apres):
        return False
    fin = len(label) - len(apres) if apres else len(label)
    return fin > len(avant)
