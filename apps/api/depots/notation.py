"""Notation d'un dépôt sur le barème 6+1 (`docs/BAREME.md`).

Le score qualité /20 est recalculé ici, comme dans `bellecopie.benchmark.grade`
(`score_qualite`) : l'arithmétique ne se délègue pas au modèle. Les poids sont
les mêmes ; un test les compare à `grade.POIDS`.

Accroche d'un vrai correcteur
-----------------------------
`settings.NOTATEUR_DEPOT`, s'il est appelable, remplace le placeholder :

    def notateur(contenu: str, *, epreuve_slug: str) -> dict: ...

Le dictionnaire renvoyé a la forme normalisée par `normaliser_verdict` :
`moteur`, `indicatif` (bool), `criteres` (les six noms, notes entières 0–10,
`commentaire`), `synthese`, et en option `note_jury` (0–20) et `fidelite`
(0–10, axe III, seulement si le rapport est réellement injecté). Le score
qualité du retour est ignoré et recalculé.

Variable d'environnement, lue au démarrage : `BELLECOPIE_NOTATEUR_DEPOT`,
chemin `module.fonction` de la même signature. Vide : placeholder, zéro appel
réseau.

Le placeholder (`moteur="placeholder"`, `indicatif=True`) ne juge pas le fond.
Il pose des notes de forme pour que l'élève voie le barème. `note_jury` et
`fidelite` restent vides : pas de note de concours simulée, pas de rapport
injecté.

File d'attente
--------------
`DEPOT_PLANIFICATION=inline` (défaut) note dans la requête, après l'INSERT.
`file` laisse le dépôt `en_file` : `python manage.py noter_depots` le consomme.
Un modèle lent doit passer par `file` : gunicorn coupe à 60 s
(`render.yaml`). `--debloquer` remet un `en_cours` orphelin en file.
"""

from __future__ import annotations

import logging
import re
from decimal import Decimal

from django.conf import settings
from django.utils import timezone

from .models import STATUT_COURS, STATUT_ECHEC, STATUT_FILE, STATUT_NOTE, Depot

log = logging.getLogger(__name__)

MOTEUR_PLACEHOLDER = "placeholder"

# docs/BAREME.md §3 — identique à bellecopie.benchmark.grade.POIDS.
POIDS: dict[str, int] = {
    "Exactitude": 30,
    "Rigueur & justification": 25,
    "Honnêteté intellectuelle": 10,
    "Complétude & profondeur": 15,
    "Maîtrise du cours & périmètre": 10,
    "Rédaction, structure & concision": 10,
}

_CONNECTEUR = re.compile(r"\b(donc|car|parce que|ainsi|on a)\b", re.IGNORECASE)
_QUESTION = re.compile(r"(?im)^(?:#{1,6}\s*)?(?:question|exercice|probl[eè]me)\s+\d+\b")

_ERREUR_ELEVE = "La notation n'a pas abouti. Réessayez plus tard."


class NotationImpossible(Exception):
    """Le notateur n'a pas renvoyé un verdict exploitable."""


def score_qualite(notes: dict[str, int]) -> float:
    """Score /20 = somme(poids × note) / 50. Même formule que le moteur."""
    manquants = [nom for nom in POIDS if nom not in notes]
    if manquants:
        raise NotationImpossible(f"critères absents : {manquants}")
    return round(sum(POIDS[nom] * notes[nom] for nom in POIDS) / 50, 1)


def _base_longueur(nb: int) -> int:
    if nb < 400:
        return 3
    if nb < 1500:
        return 4
    if nb < 6000:
        return 5
    return 6


def _bornes(note: int) -> int:
    return max(0, min(10, note))


def notation_placeholder(contenu: str, *, epreuve_slug: str) -> dict:
    """Barème structuré sans modèle. Les notes suivent des signaux de forme."""
    texte = contenu.strip()
    base = _base_longueur(len(texte))
    questions = len(_QUESTION.findall(texte))
    a_connecteur = _CONNECTEUR.search(texte) is not None
    a_formule = "$" in texte or r"\(" in texte or r"\[" in texte
    a_titre = questions >= 1 or "#" in texte
    notes = {
        "Exactitude": base,
        "Rigueur & justification": base if a_connecteur else _bornes(base - 1),
        "Honnêteté intellectuelle": 5,
        "Complétude & profondeur": _bornes(2 + min(questions, 5)),
        "Maîtrise du cours & périmètre": 5,
        "Rédaction, structure & concision": _bornes(base + (1 if a_formule and a_titre else 0)),
    }
    commentaires = {
        "Exactitude": (
            "Aucune vérification de calcul : la note suit seulement la longueur du texte."
        ),
        "Rigueur & justification": (
            "Repérage de connecteurs (« donc », « car », « ainsi »), pas une relecture des preuves."
        ),
        "Honnêteté intellectuelle": "Le placeholder ne détecte pas le bluff. Note neutre.",
        "Complétude & profondeur": "Compte des questions repérées, pas leur traitement.",
        "Maîtrise du cours & périmètre": "Le programme de l'épreuve n'est pas consulté.",
        "Rédaction, structure & concision": "Titres et formules seulement.",
    }
    return {
        "moteur": MOTEUR_PLACEHOLDER,
        "indicatif": True,
        "criteres": [
            {"nom": nom, "note": notes[nom], "commentaire": commentaires[nom]} for nom in POIDS
        ],
        "note_jury": None,
        "fidelite": None,
        "synthese": (
            f"Notation indicative (moteur placeholder), épreuve {epreuve_slug}. "
            "Ce n'est pas une note de jury : aucun modèle n'a relu la copie. "
            "Le score qualité applique les poids du barème 6+1 à des signaux de forme. "
            "L'axe fidélité au rapport n'est pas noté."
        ),
    }


def _note_entiere(valeur: object, *, plafond: int) -> int | None:
    if valeur is None:
        return None
    if isinstance(valeur, bool) or not isinstance(valeur, (int, float)):
        raise NotationImpossible("note hors échelle")
    if isinstance(valeur, float) and not valeur.is_integer():
        raise NotationImpossible("note non entière")
    note = int(valeur)
    if note < 0 or note > plafond:
        raise NotationImpossible("note hors échelle")
    return note


def normaliser_verdict(brut: object) -> dict:
    """Forme stable servie à l'élève. Le score qualité est recalculé."""
    if not isinstance(brut, dict):
        raise NotationImpossible("verdict illisible")
    moteur = brut.get("moteur")
    if not isinstance(moteur, str) or not moteur.strip() or len(moteur.strip()) > 64:
        raise NotationImpossible("moteur")
    moteur = moteur.strip()
    if "indicatif" not in brut:
        indicatif = moteur == MOTEUR_PLACEHOLDER
    elif isinstance(brut["indicatif"], bool):
        indicatif = brut["indicatif"]
    else:
        raise NotationImpossible("indicatif")

    criteres_bruts = brut.get("criteres")
    if not isinstance(criteres_bruts, list):
        raise NotationImpossible("criteres")
    notes: dict[str, int] = {}
    commentaires: dict[str, str] = {}
    for item in criteres_bruts:
        if not isinstance(item, dict):
            raise NotationImpossible("critere")
        nom = item.get("nom")
        if not isinstance(nom, str) or nom not in POIDS or nom in notes:
            raise NotationImpossible("nom de critère")
        note = item.get("note")
        if isinstance(note, bool) or not isinstance(note, int) or note < 0 or note > 10:
            raise NotationImpossible("note de critère")
        commentaire = item.get("commentaire", "")
        if not isinstance(commentaire, str):
            raise NotationImpossible("commentaire")
        notes[nom] = note
        commentaires[nom] = commentaire.strip()[:500]
    if set(notes) != set(POIDS):
        raise NotationImpossible("critères incomplets")

    synthese = brut.get("synthese")
    if not isinstance(synthese, str) or not synthese.strip():
        raise NotationImpossible("synthese")

    score = score_qualite(notes)
    return {
        "moteur": moteur,
        "indicatif": indicatif,
        "criteres": [
            {
                "nom": nom,
                "poids": POIDS[nom],
                "note": notes[nom],
                "commentaire": commentaires[nom],
            }
            for nom in POIDS
        ],
        "score_qualite_20": score,
        "note_jury": _note_entiere(brut.get("note_jury"), plafond=20),
        "fidelite": _note_entiere(brut.get("fidelite"), plafond=10),
        "synthese": synthese.strip()[:4000],
    }


def produire_verdict(contenu: str, *, epreuve_slug: str) -> dict:
    """Placeholder, ou `settings.NOTATEUR_DEPOT` s'il est appelable."""
    notateur = getattr(settings, "NOTATEUR_DEPOT", None)
    if callable(notateur):
        brut = notateur(contenu, epreuve_slug=epreuve_slug)
    else:
        brut = notation_placeholder(contenu, epreuve_slug=epreuve_slug)
    return normaliser_verdict(brut)


def _decimal(valeur: float | int | None) -> Decimal | None:
    if valeur is None:
        return None
    return Decimal(str(valeur))


def noter_depot(depot_id: int, *, relancer: bool = False) -> str:
    """Passe un dépôt de la file à noté, ou à l'échec.

    Retourne `note`, `echec` ou `ignore` (déjà pris, ou pas dans la file).
    `relancer` reprend aussi un échec. Un `en_cours` n'est pas repris ici :
    `noter_depots --debloquer` le remet en file.
    """
    admis = [STATUT_FILE]
    if relancer:
        admis.append(STATUT_ECHEC)
    pris = Depot.objects.filter(pk=depot_id, statut__in=admis).update(
        statut=STATUT_COURS, erreur=""
    )
    if not pris:
        return "ignore"
    depot = Depot.objects.get(pk=depot_id)
    try:
        verdict = produire_verdict(depot.contenu, epreuve_slug=depot.epreuve_slug)
    except Exception:
        log.exception("notation du dépôt %s", depot_id)
        Depot.objects.filter(pk=depot_id).update(
            statut=STATUT_ECHEC,
            erreur=_ERREUR_ELEVE,
            moteur="",
            verdict=None,
            score_qualite_20=None,
            note_jury_20=None,
            synthese="",
            note_le=None,
        )
        return "echec"
    Depot.objects.filter(pk=depot_id).update(
        statut=STATUT_NOTE,
        moteur=verdict["moteur"],
        verdict=verdict,
        score_qualite_20=_decimal(verdict["score_qualite_20"]),
        note_jury_20=_decimal(verdict["note_jury"]),
        synthese=verdict["synthese"],
        erreur="",
        note_le=timezone.now(),
    )
    return "note"
