"""Catalogue : la matrice d'épreuves (concours × filière × matière × année) et les
corrigés pré-générés qui leur sont rattachés.

Le `slug` d'une `Epreuve` est le même que celui produit par le moteur
(`prepa.corpus.index.slug`) et par les noms de fichiers `corrige_<slug>_<provider>.md`,
ce qui permet à `ingest_catalogue` de rapprocher fichiers et lignes de base sans ambiguïté.

Incrément 1 : le contenu Markdown du corrigé est stocké directement en base (`contenu`),
ce qui rend le service exploitable sans dépendance object storage. `storage_key` est
réservé pour une migration ultérieure vers S3 (R2/Scaleway) si le volume l'exige.
"""

from __future__ import annotations

from django.db import models


class Epreuve(models.Model):
    """Une épreuve de concours, indépendamment de tout corrigé."""

    concours = models.CharField(max_length=64)            # ex. "X-ENS"
    filiere = models.CharField(max_length=16)             # ex. "MP"
    matiere = models.CharField(max_length=64)             # ex. "Maths A"
    annee = models.PositiveIntegerField()
    slug = models.SlugField(max_length=160, unique=True)  # = prepa.corpus.index.slug(...)
    has_sujet = models.BooleanField(default=False)
    has_rapport = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = [("concours", "filiere", "matiere", "annee")]
        ordering = ["-annee", "concours", "filiere", "matiere"]
        indexes = [
            models.Index(fields=["filiere", "matiere"]),
            models.Index(fields=["concours", "annee"]),
        ]

    def __str__(self) -> str:
        return f"{self.concours} {self.filiere} {self.matiere} {self.annee}"


class Corrige(models.Model):
    """Un corrigé pré-généré (gratuit) rattaché à une épreuve.

    Une épreuve peut avoir plusieurs corrigés (un par provider/run) ; un seul est
    typiquement publié. Le métrage de coût provient de la `meta` du moteur.
    """

    epreuve = models.ForeignKey(Epreuve, on_delete=models.CASCADE, related_name="corriges")
    provider = models.CharField(max_length=32)   # "opus", "sonnet", …
    model = models.CharField(max_length=64)       # "claude-opus-4-8", …
    contenu = models.TextField()                  # corrigé Markdown (LaTeX inline)
    analyse = models.TextField(blank=True)        # audit question → rapport de jury
    meta = models.JSONField(default=dict, blank=True)
    cout_usd = models.DecimalField(max_digits=8, decimal_places=4, null=True, blank=True)
    storage_key = models.CharField(max_length=255, blank=True)  # futur : pointeur S3
    published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = [("epreuve", "provider")]
        ordering = ["-published", "provider"]

    def __str__(self) -> str:
        return f"Corrigé {self.provider} — {self.epreuve}"
