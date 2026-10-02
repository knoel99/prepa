"""Catalogue : la matrice d'épreuves (concours × filière × matière × année), les
copies IA pré-générées et les documents officiels (sujets, rapports) qui leur sont
rattachés.

Une **copie IA** est la production de l'IA-candidate. Quand elle a été générée avec le
rapport du jury de l'épreuve (`avec_rapport_jury`), c'est un **corrigé** ; sinon, une
copie IA. La distinction est exposée via la propriété `type`.

Le `slug` d'une `ExamContext` est le même que celui produit par le moteur
(`bellecopie.corpus.index.slug`) et par les noms de fichiers `copie_<slug>_<provider>.md`,
ce qui permet à `ingest_catalog` de rapprocher fichiers et lignes de base sans ambiguïté.

Les corrigés IA vivent en base (`GeneratedCopy`). Sujet et rapport de jury ne sont
pas réhébergés : `ExamContext` conserve leurs URL officielles (banque d'origine).
Postgres ne stocke pas les PDF officiels.
"""

from __future__ import annotations

from django.db import models


class ExamContext(models.Model):
    """Une épreuve de concours, indépendamment de toute copie."""

    concours = models.CharField(max_length=64)  # ex. "X-ENS"
    filiere = models.CharField(max_length=16)  # ex. "MP"
    matiere = models.CharField(max_length=64)  # ex. "Maths A"
    annee = models.PositiveIntegerField()
    slug = models.SlugField(max_length=160, unique=True)  # = bellecopie.corpus.index.slug(...)
    has_sujet = models.BooleanField(default=False)
    has_rapport = models.BooleanField(default=False)
    # URL officielles de la banque (pas le PDF). Remplies par ingest_annales.
    sujet_url = models.URLField(max_length=800, blank=True, default="")
    rapport_url = models.URLField(max_length=800, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "catalogue_epreuve"
        unique_together = [("concours", "filiere", "matiere", "annee")]
        ordering = ["-annee", "concours", "filiere", "matiere"]
        indexes = [
            models.Index(fields=["filiere", "matiere"]),
            models.Index(fields=["concours", "annee"]),
        ]

    def __str__(self) -> str:
        return f"{self.concours} {self.filiere} {self.matiere} {self.annee}"


class GeneratedCopy(models.Model):
    """Une copie IA pré-générée (gratuite) rattachée à une épreuve.

    Une épreuve peut avoir plusieurs copies (une par provider/run) ; une seule est
    typiquement publiée. `avec_rapport_jury` distingue un corrigé (rapport du jury de
    l'épreuve injecté) d'une copie IA ordinaire. Le métrage de coût provient de la `meta`.
    """

    epreuve = models.ForeignKey(ExamContext, on_delete=models.CASCADE, related_name="copies")
    provider = models.CharField(max_length=32)  # "opus", "sonnet", …
    model = models.CharField(max_length=64)  # "claude-opus-4-8", …
    contenu = models.TextField()  # copie Markdown (LaTeX inline)
    analyse = models.TextField(blank=True)  # audit question → rapport de jury
    avec_rapport_jury = models.BooleanField(default=False)  # True ⇒ c'est un corrigé
    meta = models.JSONField(default=dict, blank=True)
    cout_usd = models.DecimalField(max_digits=8, decimal_places=4, null=True, blank=True)
    published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "catalogue_copieia"
        unique_together = [("epreuve", "provider")]
        ordering = ["-published", "provider"]
        verbose_name = "copie IA"
        verbose_name_plural = "copies IA"

    @property
    def type(self) -> str:
        """Libellé à deux termes : « corrigé » si le rapport du jury a été injecté."""
        return "corrigé" if self.avec_rapport_jury else "copie IA"

    def __str__(self) -> str:
        return f"{self.type.capitalize()} {self.provider} — {self.epreuve}"


class Document(models.Model):
    """Un document officiel stocké en base : PDF original et/ou Markdown (OCR).

    Rattaché à une épreuve (sujet, rapport de jury) ou global (programme officiel,
    `epreuve` nulle). Le PDF vit en `BinaryField` : un seul backend (Postgres, déjà
    sauvegardé), pas de disque éphémère ni d'object storage. Les requêtes hors service
    du PDF doivent poser `defer("fichier_pdf")` — les vues et l'admin le font.
    """

    SUJET = "sujet"
    RAPPORT = "rapport"
    PROGRAMME = "programme"
    TYPES = [(SUJET, "sujet"), (RAPPORT, "rapport de jury"), (PROGRAMME, "programme officiel")]

    epreuve = models.ForeignKey(
        ExamContext,
        on_delete=models.CASCADE,
        related_name="documents",
        null=True,
        blank=True,  # nul ⇒ document global (programme officiel)
    )
    type = models.CharField(max_length=16, choices=TYPES)
    nom = models.CharField(max_length=160)  # nom de fichier d'origine (traçabilité)
    fichier_pdf = models.BinaryField(null=True, blank=True, editable=False)
    contenu_markdown = models.TextField(blank=True)  # sortie OCR (ou rédigé main)
    taille = models.PositiveIntegerField(default=0)  # octets du PDF (0 si Markdown seul)
    sha256 = models.CharField(max_length=64, blank=True)  # empreinte du PDF (ETag)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "catalogue_document"
        constraints = [
            models.UniqueConstraint(
                fields=["epreuve", "type"],
                condition=models.Q(epreuve__isnull=False),
                name="document_epreuve_type_unique",
            ),
            models.UniqueConstraint(
                fields=["type", "nom"],
                condition=models.Q(epreuve__isnull=True),
                name="document_global_nom_unique",
            ),
        ]
        indexes = [models.Index(fields=["type"])]
        verbose_name = "document"

    def __str__(self) -> str:
        cible = self.epreuve or "global"
        return f"{self.get_type_display()} — {cible} ({self.nom})"
