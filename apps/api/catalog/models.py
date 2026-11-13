"""Catalogue : la matrice d'épreuves (concours × filière × matière × année) et les
copies IA pré-générées qui leur sont rattachées.

Une **copie IA** est la production de l'IA-candidate. Quand elle a été générée avec le
rapport du jury de l'épreuve (`avec_rapport_jury`), c'est un **corrigé** ; sinon, une
copie IA. La distinction est exposée via la propriété `type`.

Depuis `docs/CORRIGES.md`, une épreuve publie aussi deux **corrigés** relus : `nature`
vaut `corrige_brut` ou `corrige_guide` (la copie d'origine garde `nature=copie`).

Le `slug` d'une `ExamContext` est le même que celui produit par le moteur
(`bellecopie.corpus.index.slug`) et par les noms de fichiers `copie_<slug>_<provider>.md`,
ce qui permet à `ingest_catalog` de rapprocher fichiers et lignes de base sans ambiguïté.

Les copies publiées en base vivent dans `GeneratedCopy`. Les PDF et Markdown
de sujet, de rapport et de copie sont servis depuis le store fichiers (R2 ou
disque), pas depuis Postgres. `ExamContext` conserve les URL de la banque et,
quand ils sont connus, les chemins Markdown du store (`chemin_*_md`).
"""

from __future__ import annotations

from django.conf import settings
from django.db import models

from .concours import JETONS_INTERDITS, concours_canonique


class ExamContext(models.Model):
    """Une épreuve de concours, indépendamment de toute copie."""

    concours = models.CharField(max_length=64)  # ex. "X-ENS"
    # Sigle simple (« mp », « MP »). Une liste n'est plus une filière de ligne.
    filiere = models.CharField(max_length=40)
    matiere = models.CharField(max_length=64)  # ex. "Maths A"
    annee = models.PositiveIntegerField()
    slug = models.SlugField(max_length=160, unique=True)  # = bellecopie.corpus.index.slug(...)
    has_sujet = models.BooleanField(default=False)
    has_rapport = models.BooleanField(default=False)
    # URL officielles de la banque (pas le PDF). Remplies par ingest_annales.
    sujet_url = models.URLField(max_length=800, blank=True, default="")
    rapport_url = models.URLField(max_length=800, blank=True, default="")
    # Clé du store (chemin relatif POSIX). Vide : la fiche n'affiche pas de corps
    # Markdown et ne devine pas un `.md` à côté du PDF.
    chemin_sujet_md = models.CharField(max_length=1024, blank=True, default="")
    chemin_rapport_md = models.CharField(max_length=1024, blank=True, default="")
    chemin_copie_md = models.CharField(max_length=1024, blank=True, default="")
    # Clés de copies, une par fichier déjà nommé. Vide : rien n'est inventé.
    # Remplie plus tard ; cette migration n'écrit pas les lignes du catalogue.
    cles_copies = models.JSONField(blank=True, default=list)
    # Épreuve commune : les sigles qui partagent le fichier, première = clé canonique.
    # Vide pour une épreuve simple. Le sync du process web remplit ces listes.
    filieres_liees = models.JSONField(blank=True, default=list)
    # Clés d'annales réellement servies (souvent la filière canonique). Vide :
    # la présence se déduit du chemin de la ligne.
    cles_annales = models.JSONField(blank=True, default=list)
    # Drapeaux de fichiers tenus par la synchro R2. Null : pas encore aligné.
    # Les vues lisent cette colonne et ne listent pas le seau.
    presence = models.JSONField(null=True, blank=True)
    # Visiteurs uniques de la fiche, tous onglets confondus (`catalog/vues.py`).
    # Compteur dénormalisé, incrémenté par `F()` : les listes le lisent sans jointure.
    nb_vues = models.PositiveIntegerField(default=0)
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
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(concours__in=JETONS_INTERDITS),
                name="catalogue_epreuve_concours_canonique",
            )
        ]

    def save(self, *args, **kwargs):
        canon = concours_canonique(self.concours)
        if canon != self.concours:
            self.concours = canon
            champs = kwargs.get("update_fields")
            if champs is not None:
                kwargs["update_fields"] = list(dict.fromkeys([*champs, "concours"]))
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.concours} {self.filiere} {self.matiere} {self.annee}"


class EmpreinteR2(models.Model):
    """Empreinte du dernier inventaire R2 appliqué (clé, ETag, LastModified).

    Une seule ligne. Un passage dont l'empreinte n'a pas bougé n'écrit rien.
    """

    empreinte = models.CharField(max_length=64)
    relevee_le = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "catalogue_empreinte_r2"

    def __str__(self) -> str:
        return self.empreinte


class VueEpreuve(models.Model):
    """Dernier passage d'un visiteur sur une fiche, pour la déduplication des vues.

    `visiteur` est un HMAC de l'identifiant du cookie, jamais l'identifiant
    lui-même, ni une adresse IP, ni un compte. Une ligne plus vieille que la
    fenêtre de `catalog/vues.py` ne sert plus à rien : la purge l'efface.
    """

    epreuve = models.ForeignKey(ExamContext, on_delete=models.CASCADE, related_name="vues")
    visiteur = models.CharField(max_length=64)
    derniere_vue = models.DateTimeField()

    class Meta:
        db_table = "catalogue_vue_epreuve"
        constraints = [
            models.UniqueConstraint(
                fields=["epreuve", "visiteur"], name="catalogue_vue_epreuve_unique"
            )
        ]
        indexes = [models.Index(fields=["derniere_vue"], name="catalogue_vue_derniere")]

    def __str__(self) -> str:
        return f"Vue {self.epreuve_id} ({self.derniere_vue:%Y-%m-%d %H:%M})"


class NatureCopie(models.TextChoices):
    """Ce que la ligne publie : la copie IA d'origine ou l'un des deux corrigés.

    `corrige_brut` et `corrige_guide` suivent le contrat de `docs/CORRIGES.md`
    (fichiers de `data/generated/corriges/`). `copie` couvre tout l'historique,
    y compris les copies générées avec le rapport du jury (`avec_rapport_jury`).
    """

    COPIE = "copie", "copie IA"
    CORRIGE_BRUT = "corrige_brut", "corrigé brut"
    CORRIGE_GUIDE = "corrige_guide", "corrigé guidé"


NATURES_CORRIGE = (NatureCopie.CORRIGE_BRUT, NatureCopie.CORRIGE_GUIDE)


class GeneratedCopy(models.Model):
    """Une copie IA pré-générée (gratuite) rattachée à une épreuve.

    Une épreuve peut avoir plusieurs copies (une par provider/run) ; une seule est
    typiquement publiée. `nature` dit ce que la ligne publie (copie IA d'origine,
    corrigé brut, corrigé guidé). `avec_rapport_jury` reste un indicateur de
    provenance : le rapport du jury de l'épreuve a été injecté à la génération.
    Le métrage de coût provient de la `meta`.
    """

    epreuve = models.ForeignKey(ExamContext, on_delete=models.CASCADE, related_name="copies")
    provider = models.CharField(max_length=32)  # "opus", "sonnet", …
    nature = models.CharField(max_length=16, choices=NatureCopie.choices, default=NatureCopie.COPIE)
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
        unique_together = [("epreuve", "provider", "nature")]
        ordering = ["-published", "provider"]
        verbose_name = "copie IA"
        verbose_name_plural = "copies IA"

    @property
    def type(self) -> str:
        """Libellé historique à deux termes : « corrigé » si le rapport du jury a été
        injecté ou si la ligne est un corrigé publié (brut ou guidé)."""
        if self.nature in NATURES_CORRIGE:
            return "corrigé"
        return "corrigé" if self.avec_rapport_jury else "copie IA"

    def __str__(self) -> str:
        return f"{self.type.capitalize()} {self.provider} — {self.epreuve}"


class ValidationCorrige(models.Model):
    """Validation humaine d'un corrigé : qui, quand, et l'annulation éventuelle.

    Une seule validation active par copie (`annulee_le` vide). L'annulation
    garde la ligne et retire le badge. Le compte qui valide peut disparaître :
    la validation reste, sans nom public.
    """

    copie = models.ForeignKey(
        GeneratedCopy,
        on_delete=models.CASCADE,
        related_name="validations",
    )
    validateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="validations_corrige",
    )
    validee_le = models.DateTimeField()
    annulee_le = models.DateTimeField(null=True, blank=True)
    annulee_par = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="annulations_corrige",
    )

    class Meta:
        db_table = "catalogue_validation_corrige"
        constraints = [
            models.UniqueConstraint(
                fields=["copie"],
                condition=models.Q(annulee_le__isnull=True),
                name="catalogue_validation_corrige_active",
            )
        ]
        verbose_name = "validation de corrigé"
        verbose_name_plural = "validations de corrigés"

    def __str__(self) -> str:
        etat = "annulée" if self.annulee_le else "active"
        return f"Validation {etat} — {self.copie_id}"
