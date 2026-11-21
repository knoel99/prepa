from __future__ import annotations

from django.db.models import Q
from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from .cles import assembler, cle_pdf_fiche
from .fiches import nombre_copies, url_officielle
from .filieres import libelle_filiere
from .historique import lire_historique
from .matieres import libelle_matiere
from .models import NATURES_CORRIGE, ExamContext, GeneratedCopy, NatureCopie
from .presence import PresenceDocuments, cles_publiees, presence_de


class _VarianteListeSerializer(serializers.Serializer):
    variante = serializers.CharField()
    cle_md = serializers.CharField(allow_null=True)
    cle_pdf = serializers.CharField(allow_null=True)


class _HistoriqueSerializer(serializers.Serializer):
    dossier = serializers.CharField()
    date = serializers.DateField(allow_null=True)
    modele = serializers.CharField(allow_null=True)


class CopieDetailSerializer(serializers.ModelSerializer):
    """Métadonnées d'une copie publiée. Le corps part sur ``/texte/``.

    Le JSON `meta` (jetons, effort, noms de fichiers du run) reste en base et
    dans l'admin. Il ne part pas sur le catalogue public.
    """

    type = serializers.CharField(read_only=True)
    a_texte = serializers.SerializerMethodField()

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
            "a_texte",
        )

    @extend_schema_field(serializers.BooleanField())
    def get_a_texte(self, obj: GeneratedCopy) -> bool:
        return bool(getattr(obj, "a_texte", False))


class ExamContextListSerializer(serializers.ModelSerializer):
    """Ligne du catalogue. Lit les annotations posées par `fenetre.annoter` —
    aucune requête par ligne (pas de N+1). Les drapeaux de fichiers lisent la colonne
    `presence` une fois la synchro passée. Une colonne nulle relit l'inventaire du
    store, une seule fois pour la requête."""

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
    has_sujet = serializers.SerializerMethodField()
    has_rapport = serializers.SerializerMethodField()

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
        if obj.presence is None and "cles_documents" not in self.context:
            self.context["cles_documents"] = cles_publiees()
        return presence_de(obj, self.context.get("cles_documents", frozenset()))

    def _variantes(self, obj: ExamContext) -> list[dict[str, str | None]]:
        return assembler(list(obj.cles_copies or []))

    def _drapeau(self, obj: ExamContext, annotation: str, **filtre) -> bool:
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
        return nombre_copies(n, obj, self._presence(obj))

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

    # Exports du corrigé (PDF, source LaTeX) : drapeaux de la colonne `presence`.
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

    # Source LaTeX du sujet (`annales/<slug>/sujet.tex`), même colonne `presence`.
    @extend_schema_field(serializers.BooleanField())
    def get_has_sujet_tex(self, obj: ExamContext) -> bool:
        return self._presence(obj).sujet_tex

    @extend_schema_field(_VarianteListeSerializer(many=True))
    def get_copies_commentees(self, obj: ExamContext) -> list[dict[str, str | None]]:
        """Variantes enregistrées, sans leur corps : le catalogue ne lit pas les fichiers."""
        return self._variantes(obj)

    def get_sujet_url(self, obj: ExamContext) -> str | None:
        return url_officielle(obj, "sujet")

    def get_rapport_url(self, obj: ExamContext) -> str | None:
        return url_officielle(obj, "rapport")

    # Même source que `sujet_url` / `rapport_url` : drapeau stocké, sinon une URL résolue
    # (stockée ou registre). Une fiche créée par la sync R2 sans URL en base garde ses
    # drapeaux à faux alors que l'API sert l'URL du registre (docs/PIPELINE.md, Garde-fous).
    @extend_schema_field(serializers.BooleanField())
    def get_has_sujet(self, obj: ExamContext) -> bool:
        return bool(obj.has_sujet or url_officielle(obj, "sujet"))

    @extend_schema_field(serializers.BooleanField())
    def get_has_rapport(self, obj: ExamContext) -> bool:
        return bool(obj.has_rapport or url_officielle(obj, "rapport"))


class ExamContextDetailSerializer(ExamContextListSerializer):
    """Détail d'une épreuve. Les copies sont des métadonnées, sans leur corps.

    Le sujet, le rapport et la copie fichier restent sur ``/sujet/markdown``,
    ``/rapport/markdown`` et ``/copie/markdown``. Une variante fichier reste
    sur ``/documents/<clé>``. Le corps d'une copie en base part sur ``/texte/``.
    """

    copies = serializers.SerializerMethodField()
    filiere_libelle = serializers.SerializerMethodField()
    matiere_libelle = serializers.SerializerMethodField()
    cle_sujet_pdf = serializers.SerializerMethodField()
    cle_rapport_pdf = serializers.SerializerMethodField()
    historique_corrige = serializers.SerializerMethodField()

    class Meta(ExamContextListSerializer.Meta):
        fields = ExamContextListSerializer.Meta.fields + (
            "copies",
            "cle_sujet_pdf",
            "cle_rapport_pdf",
            "historique_corrige",
            "filiere_libelle",
            "matiere_libelle",
        )

    def get_filiere_libelle(self, obj: ExamContext) -> str:
        return libelle_filiere(obj.filiere)

    def get_matiere_libelle(self, obj: ExamContext) -> str:
        return libelle_matiere(obj.matiere)

    @extend_schema_field(_HistoriqueSerializer(allow_null=True))
    def get_historique_corrige(self, obj: ExamContext) -> dict | None:
        if not (self.get_has_corrige_brut(obj) or self.get_has_corrige_guide(obj)):
            return None
        return lire_historique(obj.slug)

    @extend_schema_field(CopieDetailSerializer(many=True))
    def get_copies(self, obj: ExamContext):
        from .texte import copies_meta

        qs = getattr(obj, "copies_publiees", None)
        if qs is None:
            qs = copies_meta().filter(epreuve=obj)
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
