"""Sérialiseurs du catalogue (lecture seule).

La fiche vient de ``fiches.queryset_fiche`` (annotée, copies préchargées) : aucune
requête par copie. ``types.ts`` du front (``EpreuveDetail``) est le miroir manuel de
ces champs. Les listes ne passent plus par ici : elles lisent l'instantané.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

from rest_framework import serializers

from bellecopie.corpus.banques import complements_epreuve, provenance_sujet
from bellecopie.corpus.index import RAPPORTS_MP_REATTRIBUES

from .cles import assembler
from .fiches import cle_pdf, nombre_copies, url_officielle
from .filieres import libelle_filiere
from .historique import lire_historique
from .matieres import libelle_matiere
from .models import ExamContext, GeneratedCopy
from .presence import PresenceDocuments, presence_fiche


class CopieDetailSerializer(serializers.ModelSerializer):
    """Métadonnées d'une copie publiée. Le corps part sur ``/texte/``.

    Le JSON `meta` (jetons, effort, noms de fichiers du run) reste en base et
    dans l'admin. Il ne part pas sur le catalogue public.
    """

    type = serializers.CharField(read_only=True)
    a_texte = serializers.BooleanField(read_only=True)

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


@dataclass(frozen=True)
class _Lue:
    """Ce qu'une ligne lit une seule fois : la présence et les deux URL officielles."""

    presence: PresenceDocuments
    sujet_url: str | None
    rapport_url: str | None


def _drapeau(source: str) -> serializers.BooleanField:
    return serializers.BooleanField(source=source, read_only=True)


class ExamContextDetailSerializer(serializers.ModelSerializer):
    """Détail d'une épreuve. Les drapeaux de fichiers lisent la colonne ``presence`` ;
    les copies sont des métadonnées, sans leur corps."""

    has_sujet = serializers.SerializerMethodField()
    has_rapport = serializers.SerializerMethodField()
    has_corrige = _drapeau("has_corrige_annote")
    has_corrige_brut = _drapeau("has_corrige_brut_annote")
    has_corrige_guide = _drapeau("has_corrige_guide_annote")
    has_sujet_markdown = _drapeau("lue.presence.sujet_md")
    has_rapport_markdown = _drapeau("lue.presence.rapport_md")
    has_sujet_pdf = _drapeau("lue.presence.sujet_pdf")
    has_rapport_pdf = _drapeau("lue.presence.rapport_pdf")
    has_copie_markdown = _drapeau("lue.presence.copie_md")
    has_copie_pdf = _drapeau("lue.presence.copie_pdf")
    has_corrige_brut_pdf = _drapeau("lue.presence.corrige_brut_pdf")
    has_corrige_brut_tex = _drapeau("lue.presence.corrige_brut_tex")
    has_corrige_guide_pdf = _drapeau("lue.presence.corrige_guide_pdf")
    has_corrige_guide_tex = _drapeau("lue.presence.corrige_guide_tex")
    has_sujet_tex = _drapeau("lue.presence.sujet_tex")
    copies_commentees = serializers.SerializerMethodField()
    sujet_url = serializers.CharField(source="lue.sujet_url", read_only=True)
    sujet_provenance = serializers.SerializerMethodField()
    documents_complementaires = serializers.SerializerMethodField()
    rapport_url = serializers.CharField(source="lue.rapport_url", read_only=True)
    nb_copies = serializers.SerializerMethodField()
    copies = CopieDetailSerializer(source="copies_publiees", many=True, read_only=True)
    cle_sujet_pdf = serializers.SerializerMethodField()
    cle_rapport_pdf = serializers.SerializerMethodField()
    historique_corrige = serializers.SerializerMethodField()
    filiere_libelle = serializers.SerializerMethodField()
    matiere_libelle = serializers.SerializerMethodField()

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
            "sujet_provenance",
            "documents_complementaires",
            "rapport_url",
            "nb_copies",
            "copies",
            "cle_sujet_pdf",
            "cle_rapport_pdf",
            "historique_corrige",
            "filiere_libelle",
            "matiere_libelle",
        )

    def to_representation(self, instance):
        instance.lue = _Lue(
            presence=presence_fiche(instance),
            sujet_url=url_officielle(instance, "sujet"),
            rapport_url=url_officielle(instance, "rapport"),
        )
        return super().to_representation(instance)

    # Drapeau stocké, sinon une URL résolue (stockée ou registre) : une fiche créée par la
    # sync R2 sans URL en base sert quand même l'URL du registre (docs/PIPELINE.md).
    def get_documents_complementaires(self, obj: ExamContext) -> list[dict]:
        return [asdict(piece) for piece in complements_epreuve(obj.slug, obj.lue.sujet_url)]

    def get_sujet_provenance(self, obj: ExamContext) -> str | None:
        return provenance_sujet(obj.lue.sujet_url, obj.slug)

    def get_has_sujet(self, obj: ExamContext) -> bool:
        return bool(obj.has_sujet or obj.lue.sujet_url)

    def get_has_rapport(self, obj: ExamContext) -> bool:
        if obj.slug in RAPPORTS_MP_REATTRIBUES:
            return bool(obj.lue.rapport_url)
        return bool(obj.has_rapport or obj.lue.rapport_url)

    def get_copies_commentees(self, obj: ExamContext) -> list[dict[str, str | None]]:
        """Variantes enregistrées, sans leur corps : la fiche ne lit pas les fichiers."""
        return assembler(list(obj.cles_copies or []))

    def get_nb_copies(self, obj: ExamContext) -> int:
        return nombre_copies(obj.nb_copies_annote, obj, obj.lue.presence)

    def get_historique_corrige(self, obj: ExamContext) -> dict | None:
        if not (obj.has_corrige_brut_annote or obj.has_corrige_guide_annote):
            return None
        return lire_historique(obj.slug)

    def get_cle_sujet_pdf(self, obj: ExamContext) -> str:
        return cle_pdf(obj, "sujet")

    def get_cle_rapport_pdf(self, obj: ExamContext) -> str:
        return cle_pdf(obj, "rapport")

    def get_filiere_libelle(self, obj: ExamContext) -> str:
        return libelle_filiere(obj.filiere)

    def get_matiere_libelle(self, obj: ExamContext) -> str:
        return libelle_matiere(obj.matiere)
