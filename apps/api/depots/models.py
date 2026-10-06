"""Copie déposée par un compte, rattachée à une épreuve du catalogue.

La table `auth_depot` vit dans le schéma Postgres `auth`
(`comptes.postgres.schema_pour_table`). Le rôle `bellecopie_lecture` lit tout
le schéma `catalogue` : le texte d'une copie d'élève n'y a pas sa place.

L'épreuve est visée par son slug, pas par clé étrangère. Le sync du catalogue
recrée des lignes ; le dépôt reste, comme un fil de discussion. Le slug
canonique est vérifié à la création.

La suppression du compte emporte les dépôts (`CASCADE`) : le texte est une
donnée du compte.
"""

from __future__ import annotations

from django.conf import settings
from django.db import models

CONTENU_MIN = 40
CONTENU_MAX = 100_000
PDF_MAX_OCTETS = 8 * 1024 * 1024
PDF_MAX_PAGES = 30
NOM_FICHIER_MAX = 200

VOIE_IA = "ia"
VOIE_EXPERT = "expert"

FORMAT_MARKDOWN = "markdown"
FORMAT_PDF = "pdf"

STATUT_FILE = "en_file"
STATUT_COURS = "en_cours"
STATUT_NOTE = "note"
STATUT_ECHEC = "echec"

STATUTS = (
    (STATUT_FILE, "en file"),
    (STATUT_COURS, "en cours"),
    (STATUT_NOTE, "notée"),
    (STATUT_ECHEC, "échec"),
)


class Depot(models.Model):
    """Une copie déposée, et l'état de sa notation."""

    auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="depots",
    )
    epreuve_slug = models.SlugField(max_length=160)
    voie = models.CharField(max_length=16, default=VOIE_IA)
    format_source = models.CharField(max_length=16)
    nom_fichier = models.CharField(max_length=NOM_FICHIER_MAX, blank=True, default="")
    contenu = models.TextField()
    statut = models.CharField(max_length=16, choices=STATUTS, default=STATUT_FILE)
    moteur = models.CharField(max_length=64, blank=True, default="")
    # Verdict normalisé (critères, score, synthèse). L'arithmétique du score
    # est refaite à l'enregistrement : le JSON ne fait pas foi seul.
    verdict = models.JSONField(null=True, blank=True)
    score_qualite_20 = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    note_jury_20 = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    synthese = models.TextField(blank=True, default="")
    erreur = models.TextField(blank=True, default="")
    cree_le = models.DateTimeField(auto_now_add=True)
    note_le = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "auth_depot"
        ordering = ["-cree_le", "-id"]
        verbose_name = "dépôt de copie"
        verbose_name_plural = "dépôts de copies"
        indexes = [
            models.Index(fields=["auteur", "cree_le"], name="auth_depot_auteur_cree"),
        ]

    def __str__(self) -> str:
        return f"Dépôt {self.pk} — {self.epreuve_slug} ({self.statut})"
