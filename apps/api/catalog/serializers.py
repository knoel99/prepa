from __future__ import annotations

from django.db.models import Q
from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from .cles import assembler, cle_pdf_fiche, segments_epreuve
from .corpus_v1 import urls_officielles
from .markdown_fiche import lire_markdown
from .models import NATURES_CORRIGE, ExamContext, GeneratedCopy, NatureCopie
from .presence import PresenceDocuments, cles_publiees, presence_pour


class _VarianteListeSerializer(serializers.Serializer):
    variante = serializers.CharField()
    cle_md = serializers.CharField(allow_null=True)
    cle_pdf = serializers.CharField(allow_null=True)


class _VarianteDetailSerializer(_VarianteListeSerializer):
    markdown = serializers.CharField(allow_null=True)


class _ValidationActiveSerializer(serializers.Serializer):
    validee_le = serializers.DateTimeField()


class CopieDetailSerializer(serializers.ModelSerializer):
    """Copie publiée (contenu Markdown + audit) — pour la page d'une épreuve.

    Le JSON `meta` (jetons, effort, noms de fichiers du run) reste en base et
    dans l'admin. Il ne part pas sur le catalogue public. `validation` est
    nulle sans validation active : pas de nom de relecteur dans la réponse.
    """

    type = serializers.CharField(read_only=True)
    validation = serializers.SerializerMethodField()

    class Meta:
        model = GeneratedCopy
        fields = (
            "id",
            "type",
            "nature",
            "avec_rapport_jury",
            "provider",
            "model",
            "published",
            "cout_usd",
            "contenu",
            "analyse",
            "validation",
        )

    @extend_schema_field(_ValidationActiveSerializer(allow_null=True))
    def get_validation(self, obj: GeneratedCopy) -> dict | None:
        actives = getattr(obj, "validations_actives", None)
        if actives is None:
            active = obj.validations.filter(annulee_le__isnull=True).order_by("-validee_le").first()
        else:
            active = actives[0] if actives else None
        if active is None:
            return None
        return {"validee_le": active.validee_le}


class ExamContextListSerializer(serializers.ModelSerializer):
    """Ligne du catalogue. Lit les annotations posées par les vues (`views._annoter`) —
    aucune requête par ligne (pas de N+1). Les drapeaux de fichiers lisent l'inventaire
    du store passé dans le contexte (`cles_documents`), pas une colonne."""

    nb_copies = serializers.SerializerMethodField()
    has_corrige = serializers.SerializerMethodField()
    has_corrige_brut = serializers.SerializerMethodField()
    has_corrige_guide = serializers.SerializerMethodField()
    has_sujet_markdown = serializers.SerializerMethodField()
    has_rapport_markdown = serializers.SerializerMethodField()
    has_sujet_pdf = serializers.SerializerMethodField()
    has_rapport_pdf = serializers.SerializerMethodField()
    has_copie_markdown = serializers.SerializerMethodField()
    has_copie_pdf = serializers.SerializerMethodField()
    has_corrige_brut_pdf = serializers.SerializerMethodField()
    has_corrige_brut_tex = serializers.SerializerMethodField()
    has_corrige_guide_pdf = serializers.SerializerMethodField()
    has_corrige_guide_tex = serializers.SerializerMethodField()
    has_sujet_tex = serializers.SerializerMethodField()
    copies_commentees = serializers.SerializerMethodField()
    sujet_url = serializers.SerializerMethodField()
    rapport_url = serializers.SerializerMethodField()

    class Meta:
        model = ExamContext
        fields = (
            "slug",
            "concours",
            "filiere",
            "matiere",
            "annee",
            "has_sujet",
            "has_rapport",
            "has_corrige",
            "has_corrige_brut",
            "has_corrige_guide",
            "has_sujet_markdown",
            "has_rapport_markdown",
            "has_sujet_pdf",
            "has_rapport_pdf",
            "has_copie_markdown",
            "has_copie_pdf",
            "has_corrige_brut_pdf",
            "has_corrige_brut_tex",
            "has_corrige_guide_pdf",
            "has_corrige_guide_tex",
            "has_sujet_tex",
            "copies_commentees",
            "sujet_url",
            "rapport_url",
            "nb_copies",
        )

    def _presence(self, obj: ExamContext) -> PresenceDocuments:
        memo = self.context.setdefault("_presences", {})
        if obj.pk not in memo:
            cles = self.context.get("cles_documents")
            if cles is None:
                cles = cles_publiees()
                self.context["cles_documents"] = cles
            memo[obj.pk] = presence_pour(
                obj.slug,
                cles,
                segments=segments_epreuve(obj.concours, obj.filiere, obj.matiere, obj.annee),
                cles_copies=list(obj.cles_copies or []),
                cles_annales=list(obj.cles_annales or []),
            )
        return memo[obj.pk]

    def _variantes(self, obj: ExamContext) -> list[dict[str, str | None]]:
        return assembler(list(obj.cles_copies or []))

    def _drapeau(self, obj: ExamContext, annotation: str, **filtre) -> bool:
        """Annotation posée par `views._annoter`, sinon requête (serializer hors vue)."""
        valeur = getattr(obj, annotation, None)
        if valeur is None:
            valeur = obj.copies.filter(published=True, **filtre).exists()
        return bool(valeur)

    @extend_schema_field(serializers.BooleanField())
    def get_has_corrige(self, obj: ExamContext) -> bool:
        valeur = getattr(obj, "has_corrige_annote", None)
        if valeur is None:
            valeur = (
                obj.copies.filter(published=True)
                .filter(Q(nature__in=NATURES_CORRIGE) | Q(avec_rapport_jury=True))
                .exists()
            )
        return bool(valeur)

    @extend_schema_field(serializers.BooleanField())
    def get_has_corrige_brut(self, obj: ExamContext) -> bool:
        return self._drapeau(obj, "has_corrige_brut_annote", nature=NatureCopie.CORRIGE_BRUT)

    @extend_schema_field(serializers.BooleanField())
    def get_has_corrige_guide(self, obj: ExamContext) -> bool:
        return self._drapeau(obj, "has_corrige_guide_annote", nature=NatureCopie.CORRIGE_GUIDE)

    @extend_schema_field(serializers.IntegerField())
    def get_nb_copies(self, obj: ExamContext) -> int:
        """Copies publiées en base, sinon le nombre de variantes enregistrées.

        Sans ligne publiée et sans liste, un fichier plat ``copies/<slug>.*``
        compte pour 1. La liste ne désigne pas de copie officielle.
        """
        n = getattr(obj, "nb_copies_annote", None)
        if n is None:
            n = obj.copies.filter(published=True, nature=NatureCopie.COPIE).count()
        n = int(n)
        if n:
            return n
        variantes = self._variantes(obj)
        if variantes:
            return len(variantes)
        presence = self._presence(obj)
        if presence.copie_md or presence.copie_pdf:
            return 1
        return 0

    @extend_schema_field(serializers.BooleanField())
    def get_has_sujet_markdown(self, obj: ExamContext) -> bool:
        return self._presence(obj).sujet_md

    @extend_schema_field(serializers.BooleanField())
    def get_has_rapport_markdown(self, obj: ExamContext) -> bool:
        return self._presence(obj).rapport_md

    @extend_schema_field(serializers.BooleanField())
    def get_has_sujet_pdf(self, obj: ExamContext) -> bool:
        return self._presence(obj).sujet_pdf

    @extend_schema_field(serializers.BooleanField())
    def get_has_rapport_pdf(self, obj: ExamContext) -> bool:
        return self._presence(obj).rapport_pdf

    @extend_schema_field(serializers.BooleanField())
    def get_has_copie_markdown(self, obj: ExamContext) -> bool:
        return self._presence(obj).copie_md

    @extend_schema_field(serializers.BooleanField())
    def get_has_copie_pdf(self, obj: ExamContext) -> bool:
        return self._presence(obj).copie_pdf

    # Exports du corrigé (PDF, source LaTeX) : clés exactes `corriges/<slug>/<mode>.<ext>`
    # dans l'inventaire du store, comme les autres drapeaux de fichiers (pas de N+1).
    @extend_schema_field(serializers.BooleanField())
    def get_has_corrige_brut_pdf(self, obj: ExamContext) -> bool:
        return self._presence(obj).corrige_brut_pdf

    @extend_schema_field(serializers.BooleanField())
    def get_has_corrige_brut_tex(self, obj: ExamContext) -> bool:
        return self._presence(obj).corrige_brut_tex

    @extend_schema_field(serializers.BooleanField())
    def get_has_corrige_guide_pdf(self, obj: ExamContext) -> bool:
        return self._presence(obj).corrige_guide_pdf

    @extend_schema_field(serializers.BooleanField())
    def get_has_corrige_guide_tex(self, obj: ExamContext) -> bool:
        return self._presence(obj).corrige_guide_tex

    # Source LaTeX du sujet (`annales/<slug>/sujet.tex`), même inventaire du store.
    @extend_schema_field(serializers.BooleanField())
    def get_has_sujet_tex(self, obj: ExamContext) -> bool:
        return self._presence(obj).sujet_tex

    @extend_schema_field(_VarianteListeSerializer(many=True))
    def get_copies_commentees(self, obj: ExamContext) -> list[dict[str, str | None]]:
        """Variantes enregistrées, sans leur corps : le catalogue ne lit pas les fichiers."""
        return self._variantes(obj)

    def _url(self, obj: ExamContext, champ: str) -> str | None:
        """URL stockée en base, sinon repli manifeste (lignes antérieures à l'ingestion)."""
        stockee = getattr(obj, champ, "") or ""
        if stockee:
            return stockee
        sujet, rapport = urls_officielles(obj.concours, obj.filiere, obj.matiere, obj.annee)
        valeur = sujet if champ == "sujet_url" else rapport
        return valeur or None

    def get_sujet_url(self, obj: ExamContext) -> str | None:
        return self._url(obj, "sujet_url")

    def get_rapport_url(self, obj: ExamContext) -> str | None:
        return self._url(obj, "rapport_url")


class ExamContextDetailSerializer(ExamContextListSerializer):
    """Détail d'une épreuve avec ses copies publiées (contenu inclus, gratuit).

    Le corps Markdown vient du chemin stocké sur la ligne (`chemin_*_md`), lu
    côté serveur. La liste du catalogue ne porte pas ces champs : pas de lecture
    de fichier par ligne.
    """

    copies = serializers.SerializerMethodField()
    sujet_markdown = serializers.SerializerMethodField()
    rapport_markdown = serializers.SerializerMethodField()
    copie_markdown = serializers.SerializerMethodField()
    cle_sujet_pdf = serializers.SerializerMethodField()
    cle_rapport_pdf = serializers.SerializerMethodField()

    class Meta(ExamContextListSerializer.Meta):
        fields = ExamContextListSerializer.Meta.fields + (
            "copies",
            "sujet_markdown",
            "rapport_markdown",
            "copie_markdown",
            "cle_sujet_pdf",
            "cle_rapport_pdf",
        )

    @extend_schema_field(CopieDetailSerializer(many=True))
    def get_copies(self, obj: ExamContext):
        # `copies_publiees` est préchargé par la vue (Prefetch → to_attr) ; repli requête
        # directe si le serializer est utilisé hors de cette vue (tests, admin).
        qs = getattr(obj, "copies_publiees", None)
        if qs is None:
            qs = obj.copies.filter(published=True)
        return CopieDetailSerializer(qs, many=True).data

    @extend_schema_field(serializers.CharField())
    def get_cle_sujet_pdf(self, obj: ExamContext) -> str:
        return cle_pdf_fiche(
            obj.concours,
            obj.filiere,
            obj.matiere,
            obj.annee,
            obj.cles_annales,
            "sujet",
        )

    @extend_schema_field(serializers.CharField())
    def get_cle_rapport_pdf(self, obj: ExamContext) -> str:
        return cle_pdf_fiche(
            obj.concours,
            obj.filiere,
            obj.matiere,
            obj.annee,
            obj.cles_annales,
            "rapport",
        )

    @extend_schema_field(serializers.CharField(allow_null=True))
    def get_sujet_markdown(self, obj: ExamContext) -> str | None:
        return lire_markdown(obj.chemin_sujet_md)

    @extend_schema_field(serializers.CharField(allow_null=True))
    def get_rapport_markdown(self, obj: ExamContext) -> str | None:
        return lire_markdown(obj.chemin_rapport_md)

    @extend_schema_field(serializers.CharField(allow_null=True))
    def get_copie_markdown(self, obj: ExamContext) -> str | None:
        return lire_markdown(obj.chemin_copie_md)

    @extend_schema_field(_VarianteDetailSerializer(many=True))
    def get_copies_commentees(self, obj: ExamContext) -> list[dict[str, str | None]]:
        """Chaque variante. Le Markdown n'est lu que si la clé elle-même est un .md."""
        vues: list[dict[str, str | None]] = []
        for variante in self._variantes(obj):
            vue = dict(variante)
            vue["markdown"] = lire_markdown(variante["cle_md"] or "")
            vues.append(vue)
        return vues
