"""GET /api/catalog/epreuves/<slug>/prompt/ — onglet « Prompt » d'une fiche.

Rend de quoi reproduire nos corrigés avec sa propre IA : documents à joindre (avec
liens), prompts brut et guidé prêts à copier, et comment nous avons produit ce corrigé.
Le texte vient de ``bellecopie.generation.prompt_public`` (fonction pure, dérivée des
prompts du moteur et de ``docs/CORRIGES.md``). Aucune lecture de fichier ni appel IA :
la base et la colonne ``presence`` suffisent.

Même protection que le reste du catalogue (en-tête ``X-Bellecopie-Front``, posée par
le middleware) et même ``Cache-Control`` public court.
"""

from __future__ import annotations

from django.http import Http404
from django.urls import reverse
from rest_framework.response import Response
from rest_framework.views import APIView

from bellecopie.generation.prompt_public import Production, prompt_public

from .fiches import Role, cle_pdf, epreuve_par_slug, queryset_fiche, url_officielle
from .models import ExamContext, GeneratedCopy, NatureCopie
from .presence import PresenceDocuments, presence_fiche
from .views import _CachePublicMixin


def _lien(epreuve: ExamContext, presence: PresenceDocuments, role: Role) -> str | None:
    """URL officielle de la banque, sinon le PDF hébergé s'il existe."""
    officiel = url_officielle(epreuve, role)
    if officiel:
        return officiel
    present = presence.sujet_pdf if role == "sujet" else presence.rapport_pdf
    cle = cle_pdf(epreuve, role)
    if present and cle:
        return reverse("catalog:document", kwargs={"cle": cle})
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
    return url_officielle(precedente, "rapport")


class PromptEpreuveView(_CachePublicMixin, APIView):
    def get(self, request, slug: str):
        epreuve = epreuve_par_slug(queryset_fiche(), slug)
        if epreuve is None:
            raise Http404
        presence = presence_fiche(epreuve)
        rapport = _lien(epreuve, presence, "rapport")
        corps = prompt_public(
            concours=epreuve.concours,
            filiere=epreuve.filiere,
            matiere=epreuve.matiere,
            annee=epreuve.annee,
            sujet_url=_lien(epreuve, presence, "sujet"),
            rapport_url=rapport,
            rapport_anterieur_url=None if rapport else rapport_precedent(epreuve),
            production=production_de(list(getattr(epreuve, "copies_publiees", []))),
        )
        return Response({"slug": epreuve.slug, **corps})
