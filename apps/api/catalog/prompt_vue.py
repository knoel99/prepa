"""GET /api/catalog/epreuves/<slug>/prompt/ — onglet « Prompt » d'une fiche.

Rend de quoi reproduire nos corrigés avec sa propre IA : documents à joindre (avec
liens), prompts brut et guidé prêts à copier, et comment nous avons produit ce corrigé.
Le texte vient de ``bellecopie.generation.prompt_public`` (fonction pure, dérivée des
prompts du moteur et de ``docs/CORRIGES.md``). Aucune lecture de fichier ni appel IA :
la base et l'inventaire du store suffisent.

Même protection que le reste du catalogue (en-tête ``X-Bellecopie-Front``, posée par
le middleware) et même ``Cache-Control`` public court.
"""

from __future__ import annotations

from django.http import Http404
from rest_framework import generics
from rest_framework.response import Response

from bellecopie.generation.prompt_public import Production, prompt_public

from .cles import cle_pdf_fiche
from .models import ExamContext, GeneratedCopy, NatureCopie
from .serializers import ExamContextListSerializer
from .views import (
    TYPE_RAPPORT,
    ExamContextDetailView,
    _CachePublicMixin,
    _DocumentsMixin,
    _url_officielle,
    epreuve_par_slug,
)

PREFIXE_DOCUMENTS = "/api/catalog/documents/"


def _lien(officiel: str | None, present: bool, cle: str) -> str | None:
    """URL officielle de la banque, sinon le PDF hébergé s'il existe."""
    if officiel:
        return officiel
    if present and cle:
        return PREFIXE_DOCUMENTS + cle
    return None


def production_de(copies: list[GeneratedCopy]) -> Production:
    """Sous-ensemble utile des métas : modèle, niveau, effort, rapport, figures."""
    corrige = next((c for c in copies if c.nature == NatureCopie.CORRIGE_BRUT), None) or next(
        (c for c in copies if c.nature == NatureCopie.CORRIGE_GUIDE), None
    )
    if corrige is None:
        return Production()
    meta = corrige.meta if isinstance(corrige.meta, dict) else {}
    source = meta.get("source") if isinstance(meta.get("source"), dict) else {}
    origines = [c for c in copies if c.nature == NatureCopie.COPIE]
    nom_source = source.get("copie")
    copie = next(
        (
            c
            for c in origines
            if isinstance(c.meta, dict) and (c.meta.get("sorties") or {}).get("copie") == nom_source
        ),
        origines[0] if origines else None,
    )
    meta_copie = copie.meta if copie is not None and isinstance(copie.meta, dict) else {}
    modele_copie = meta_copie.get("modele") if isinstance(meta_copie.get("modele"), dict) else {}
    modele = meta.get("modele") if isinstance(meta.get("modele"), dict) else {}
    figures = meta.get("figures")
    return Production(
        copie_modele=str(modele_copie.get("model") or ""),
        copie_niveau=str(meta_copie.get("niveau") or ""),
        copie_effort=str(modele_copie.get("effort") or ""),
        corrige_modele=str(modele.get("model") or corrige.model or ""),
        rapport_reference=bool(source.get("rapport_reference")),
        figures=len(figures) if isinstance(figures, list) else 0,
        a_corrige=True,
    )


def rapport_precedent(epreuve: ExamContext) -> str | None:
    """URL officielle du rapport de la session précédente (même épreuve), s'il est connu."""
    precedente = ExamContext.objects.filter(
        concours=epreuve.concours,
        filiere=epreuve.filiere,
        matiere=epreuve.matiere,
        annee=epreuve.annee - 1,
    ).first()
    if precedente is None:
        return None
    return _url_officielle(precedente, TYPE_RAPPORT) or None


class PromptEpreuveView(_CachePublicMixin, _DocumentsMixin, generics.GenericAPIView):
    serializer_class = ExamContextListSerializer
    lookup_field = "slug"

    def get_queryset(self):
        return ExamContextDetailView().get_queryset()

    def get(self, request, *args, **kwargs):
        epreuve = epreuve_par_slug(self.get_queryset(), kwargs["slug"])
        if epreuve is None:
            raise Http404
        donnees = self.get_serializer(epreuve).data
        cles = {
            role: cle_pdf_fiche(
                epreuve.concours,
                epreuve.filiere,
                epreuve.matiere,
                epreuve.annee,
                epreuve.cles_annales,
                role,
            )
            for role in ("sujet", "rapport")
        }
        rapport = _lien(donnees.get("rapport_url"), donnees.get("has_rapport_pdf"), cles["rapport"])
        corps = prompt_public(
            concours=epreuve.concours,
            filiere=epreuve.filiere,
            matiere=epreuve.matiere,
            annee=epreuve.annee,
            sujet_url=_lien(donnees.get("sujet_url"), donnees.get("has_sujet_pdf"), cles["sujet"]),
            rapport_url=rapport,
            rapport_anterieur_url=None if rapport else rapport_precedent(epreuve),
            production=production_de(list(getattr(epreuve, "copies_publiees", []))),
        )
        return Response({"slug": epreuve.slug, **corps})
