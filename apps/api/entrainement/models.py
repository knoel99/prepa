"""Sujets d'entraînement inédits, rattachés au compte qui les a demandés.

Table `auth_sujet_inedit` : le préfixe `auth_` la range dans le schéma Postgres
`auth` (voir `comptes.postgres`). Le rôle `bellecopie_lecture` ne lit que
`catalogue` : ces sujets ne sont pas des annales publiques.

Le corps est en base, pour pouvoir rouvrir le sujet sans le disque éphémère de
Render. Une copie fichier, quand elle existe, vit sous `inedits/` — jamais
sous `annales/`.
"""

from __future__ import annotations

from django.conf import settings
from django.db import models

ETIQUETTE = "Sujet d'entraînement inédit — non officiel"
MODE_HORS_LIGNE = "hors-ligne"
MODE_MOTEUR = "moteur"
MODE_OPENROUTER = "openrouter"
THEME_MAX = 200


class SujetInedit(models.Model):
    """Un sujet généré pour un compte. Ce n'est pas une ligne du catalogue."""

    slug = models.SlugField(max_length=64, unique=True)
    auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="sujets_inedits",
    )
    epreuve = models.CharField(max_length=8)
    concours = models.CharField(max_length=64)
    filiere = models.CharField(max_length=40)
    matiere = models.CharField(max_length=64)
    annee = models.PositiveIntegerField()
    theme = models.CharField(max_length=THEME_MAX, blank=True, default="")
    contenu = models.TextField()
    copie = models.TextField(blank=True, default="")
    notice = models.TextField(blank=True, default="")
    mode = models.CharField(max_length=16)
    # Clé prévue sous inedits/. Le fichier peut manquer : le corps est en base.
    cle_sujet = models.CharField(max_length=1024)
    meta = models.JSONField(default=dict, blank=True)
    cree_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "auth_sujet_inedit"
        ordering = ["-cree_le", "-id"]
        indexes = [
            models.Index(fields=["auteur", "-cree_le"], name="auth_sujet_inedit_auteur"),
        ]
        verbose_name = "sujet d'entraînement inédit"
        verbose_name_plural = "sujets d'entraînement inédits"

    @property
    def etiquette(self) -> str:
        return ETIQUETTE

    def __str__(self) -> str:
        return f"{self.matiere} {self.annee} — {self.slug}"
