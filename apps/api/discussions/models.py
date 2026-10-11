"""Discussions rattachées à une épreuve : des fils, et des messages dans chaque fil.

Le fil vise une épreuve par son slug (`ExamContext.slug`), pas par clé étrangère :
le catalogue est réaligné sur R2 par le sync du process web, et un fil ne doit pas
disparaître si une ligne d'épreuve est recréée. La vue vérifie que le slug existe
à la création.

Rien n'est effacé par l'API. Un auteur ou un membre du staff pose `soft_deleted` ;
le contenu reste en base pour la modération. `signale` est réservé au staff.
`masque` retire un fil de la lecture publique (fiche et compteur) sans le
supprimer : le remettre à faux le réaffiche.
Si un compte est supprimé, ses fils et messages restent, sans auteur
(`auteur_id` à NULL).

Tables `discussion_thread`, `discussion_message`, `discussion_modification`,
`discussion_redaction_ia` et `discussion_redaction_message` : le préfixe
`discussion_` les range dans le schéma Postgres `catalogue`
(voir `comptes.postgres`).

`ancre_question` est l'id stable du titre commenté (`h2`, `h3` ou `h4`).
Vide : le fil porte sur l'épreuve entière. C'est le champ `ancre_question`
du modèle `Commentaire` décrit dans `docs/COMPTES-ET-RENDER.md`.

`blocs` vise la sélection de la copie (issue #88) : ids `data-bloc`
(`l12`, `l13-17`), ordre du document, séparés par un espace. Vide si
la question ne part pas d'une sélection. L'ancre de titre, quand la
sélection en a une, reste dans `ancre_question`.

`ModificationHumaine` (issue #86) est un autre objet : le nouveau contenu
des blocs choisis, rédigé par la personne. Elle ne remplit pas `blocs`
ni `ancre_question` d'un fil, et le Markdown source n'est pas réécrit.

`RedactionIa` (issue #87) est le chat écrit sur les mêmes blocs. La
personne demande par écrit ; la réponse de l'IA est un message. Elle
peut aussi déposer son propre texte. Ni fil, ni badge public, ni
réécriture du Markdown source.
"""

from __future__ import annotations

import re

from django.conf import settings
from django.db import models
from django.utils import timezone

TITRE_MAX = 200
CORPS_MAX = 10_000
# Même alphabet que `ancre()` côté front : le id d'un h2, h3 ou h4.
ANCRE_MAX = 500
# Ids `data-bloc` stockés en une chaîne. 400 blocs tiennent largement
# dans une copie ; au-delà, la saisie est refusée plutôt que tronquée.
BLOCS_MAX = 8_000
BLOCS_MAX_NOMBRE = 400
LIGNE_BLOC_MAX = 1_000_000
# Un corrigé entier tient dans cette borne : la personne peut soumettre
# plusieurs blocs d'un coup. Au-delà, refus plutôt que troncature.
CONTENU_MAX = 100_000
# Demande écrite du chat de rédaction (issue #87). Même borne qu'un message.
DEMANDE_MAX = CORPS_MAX
ROLE_PERSONNE = "personne"
ROLE_IA = "ia"
REDACTEUR_PERSONNE = "personne"
REDACTEUR_IA = "ia"
_ANCRE = re.compile(r"^[0-9a-z_À-ɏ]+(?:-[0-9a-z_À-ɏ]+)*\Z")
_BLOC = re.compile(r"^l([1-9]\d*)(?:-([1-9]\d*))?\Z")


def ancre_question_valide(valeur: str) -> bool:
    """Vrai si `valeur` est un id de titre produit par le rendu de la copie."""
    return bool(valeur) and len(valeur) <= ANCRE_MAX and _ANCRE.fullmatch(valeur) is not None


class BlocsInvalides(ValueError):
    """Saisie de `blocs` refusée. Le message est montré à l'étudiant."""


def _ligne_bloc(texte: str) -> int | None:
    if len(texte) > 7:
        return None
    valeur = int(texte)
    if valeur > LIGNE_BLOC_MAX:
        return None
    return valeur


def bloc_valide(jeton: str) -> bool:
    """Vrai pour `l12` ou `l13-17` (fin strictement après le début, sans zéro de tête)."""
    m = _BLOC.fullmatch(jeton)
    if not m:
        return False
    debut = _ligne_bloc(m.group(1))
    if debut is None:
        return False
    if m.group(2) is None:
        return True
    fin = _ligne_bloc(m.group(2))
    return fin is not None and fin > debut


def normaliser_blocs(valeur: str | list | tuple) -> str:
    """Chaîne canonique `l12 l15-18`. Doublons retirés, ordre conservé.

    Lève `BlocsInvalides` si un jeton n'est pas un id de bloc.
    """
    if isinstance(valeur, str):
        jetons = valeur.split()
    elif isinstance(valeur, (list, tuple)):
        jetons = []
        for item in valeur:
            if not isinstance(item, str):
                raise BlocsInvalides("Identifiant de bloc invalide.")
            jetons.extend(item.split())
    else:
        raise BlocsInvalides("Identifiant de bloc invalide.")
    vus: list[str] = []
    for jeton in jetons:
        if not bloc_valide(jeton):
            raise BlocsInvalides("Identifiant de bloc invalide.")
        if jeton not in vus:
            vus.append(jeton)
    if len(vus) > BLOCS_MAX_NOMBRE:
        raise BlocsInvalides(f"Trop de blocs ({BLOCS_MAX_NOMBRE} au plus).")
    stocke = " ".join(vus)
    if len(stocke) > BLOCS_MAX:
        raise BlocsInvalides(f"Référence de blocs trop longue ({BLOCS_MAX} caractères au plus).")
    return stocke


def blocs_liste(valeur: str) -> list[str]:
    """Ids stockés, dans l'ordre. Chaîne vide : liste vide."""
    if not valeur or not valeur.strip():
        return []
    return valeur.split()


class DiscussionThread(models.Model):
    """Un fil de discussion sur une épreuve."""

    epreuve_slug = models.SlugField(max_length=160)
    titre = models.CharField(max_length=TITRE_MAX)
    # Vide : le fil porte sur l'épreuve. Sinon, id stable du titre (h2, h3 ou h4).
    ancre_question = models.CharField(max_length=ANCRE_MAX, blank=True, default="")
    # Ids `data-bloc` visés, ordre du document, séparés par un espace.
    blocs = models.CharField(max_length=BLOCS_MAX, blank=True, default="")
    auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="discussion_threads",
    )
    cree_a = models.DateTimeField(default=timezone.now)
    # Date du dernier message visible ou non : tri des fils, pas un audit.
    dernier_message_a = models.DateTimeField(default=timezone.now)
    soft_deleted = models.BooleanField(default=False)
    # Hors lecture publique. La ligne reste ; faux la réaffiche.
    masque = models.BooleanField(default=False)

    class Meta:
        db_table = "discussion_thread"
        ordering = ["-dernier_message_a", "-id"]
        indexes = [
            models.Index(
                fields=["epreuve_slug", "-dernier_message_a"],
                name="discussion_thread_epreuve",
            ),
            models.Index(
                fields=["epreuve_slug", "ancre_question"],
                name="discussion_thread_ancre",
            ),
        ]
        verbose_name = "fil de discussion"
        verbose_name_plural = "fils de discussion"

    def __str__(self) -> str:
        return f"{self.epreuve_slug} — {self.titre}"


class DiscussionMessage(models.Model):
    """Un message dans un fil. Le premier message est posté avec le fil."""

    thread = models.ForeignKey(
        DiscussionThread,
        on_delete=models.CASCADE,
        related_name="messages",
    )
    auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="discussion_messages",
    )
    corps = models.TextField()
    cree_a = models.DateTimeField(default=timezone.now)
    soft_deleted = models.BooleanField(default=False)
    # Modération : posé et lu par le staff seulement, jamais exposé au public.
    signale = models.BooleanField(default=False)

    class Meta:
        db_table = "discussion_message"
        ordering = ["cree_a", "id"]
        indexes = [
            models.Index(fields=["thread", "cree_a"], name="discussion_message_fil"),
            models.Index(fields=["signale", "soft_deleted"], name="discussion_message_signale"),
        ]
        verbose_name = "message de discussion"
        verbose_name_plural = "messages de discussion"

    def __str__(self) -> str:
        return f"Message {self.pk} du fil {self.thread_id}"


class ModificationHumaine(models.Model):
    """Nouveau contenu de blocs, rédigé par la personne (issue #86).

    Distincte d'une question étudiante : on n'écrit ni `DiscussionThread.blocs`
    ni `ancre_question`. Le Markdown d'origine (R2, issue #92) n'est pas
    réécrit. Votes et liste publique : issue #91. Le chat où une IA rédige
    est `RedactionIa` (issue #87), pas cette table.
    """

    epreuve_slug = models.SlugField(max_length=160)
    # Ids `data-bloc`, ordre du document, séparés par un espace. Jamais vide.
    blocs = models.CharField(max_length=BLOCS_MAX)
    contenu = models.TextField()
    auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="modifications_humaines",
    )
    cree_a = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "discussion_modification"
        ordering = ["-cree_a", "-id"]
        indexes = [
            models.Index(
                fields=["epreuve_slug", "-cree_a"],
                name="discussion_modif_epreuve",
            ),
        ]
        verbose_name = "modification humaine"
        verbose_name_plural = "modifications humaines"

    def __str__(self) -> str:
        return f"{self.epreuve_slug} — {self.blocs}"


class RedactionIa(models.Model):
    """Chat de rédaction sur des blocs (issue #87).

    La personne demande par écrit. L'IA répond par un message (notification
    écrite). `contenu` est le texte soumis pour les blocs : celui de l'IA,
    ou celui que la personne a rédigé elle-même (`redacteur`). On n'écrit
    ni `DiscussionThread.blocs` ni `ancre_question`. Le Markdown source
    n'est pas réécrit. Pas de lecture publique : pas de badge, pas de
    mention d'IA au public (issue #60). Votes et liste : issue #91.
    L'agent oral est hors de ce modèle.
    """

    epreuve_slug = models.SlugField(max_length=160)
    # Ids `data-bloc`, ordre du document, séparés par un espace. Jamais vide.
    blocs = models.CharField(max_length=BLOCS_MAX)
    # Texte soumis. Vide tant que la personne n'a pas validé le bloc.
    contenu = models.TextField(blank=True, default="")
    # Qui a rédigé `contenu`. Vide tant qu'il n'est pas soumis.
    # Jamais renvoyé par l'API : ce n'est pas un badge public.
    redacteur = models.CharField(max_length=16, blank=True, default="")
    auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="redactions_ia",
    )
    cree_a = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "discussion_redaction_ia"
        ordering = ["-cree_a", "-id"]
        indexes = [
            models.Index(
                fields=["epreuve_slug", "-cree_a"],
                name="discussion_redac_ia_epreuve",
            ),
        ]
        verbose_name = "rédaction IA"
        verbose_name_plural = "rédactions IA"

    def __str__(self) -> str:
        return f"{self.epreuve_slug} — {self.blocs}"


class MessageRedactionIa(models.Model):
    """Un message du chat de rédaction : la personne, ou l'IA par écrit."""

    redaction = models.ForeignKey(
        RedactionIa,
        on_delete=models.CASCADE,
        related_name="messages",
    )
    role = models.CharField(max_length=16)
    corps = models.TextField()
    cree_a = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "discussion_redaction_message"
        ordering = ["cree_a", "id"]
        verbose_name = "message de rédaction IA"
        verbose_name_plural = "messages de rédaction IA"

    def __str__(self) -> str:
        return f"{self.role} — rédaction {self.redaction_id}"
