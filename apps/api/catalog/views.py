"""API du catalogue — lecture seule, réservée au serveur Next.

Aucun appel IA ici. Les métadonnées et les copies publiées viennent de Postgres ;
les PDF et Markdown stockés viennent du store fichiers (disque ou R2). Les GET
JSON réussis portent un Cache-Control court (le contenu ne change qu'à l'ingestion)
et `Vary: X-Bellecopie-Front` (posé par le middleware, pour les caches partagés).

Les listes sont annotées (pas de N+1 SQL). La présence des fichiers est la
colonne `presence` une fois écrite. Une colonne nulle relit le store. Les routes historiques
`sujet` / `rapport` redirigent vers la banque. Le Markdown lu depuis le
chemin stocké (`chemin_*_md`) part sur `…/sujet/markdown`,
`…/rapport/markdown` et `…/copie/markdown`, pas dans le JSON de la fiche.
Le fichier adressé par sa clé reste `GET /api/catalog/documents/<clé>`.
"""

from __future__ import annotations

from config.limitation import limiter_lecture
from django.db.models import Count, Exists, OuterRef, Q
from django.http import Http404, HttpResponse, HttpResponseRedirect
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from bellecopie.corpus.index import _slugify

from .alias_identite import identite_canonique
from .cles import decouper_slug
from .corpus_v1 import urls_officielles
from .fenetre import facettes_catalogue, lire_selection, queryset_catalogue, voisines_epreuve
from .filieres import decouper_liste
from .instantane import lire_instantane
from .markdown_fiche import lire_markdown
from .models import NATURES_CORRIGE, ExamContext, GeneratedCopy
from .serializers import ExamContextDetailSerializer, ExamContextListSerializer
from .texte import lire_texte, parser_adresse, queryset_fiche

# Types d'URL officielle (le modèle Document PDF a été retiré).
TYPE_SUJET = "sujet"
TYPE_RAPPORT = "rapport"

# Durée de fraîcheur des réponses JSON publiques (le contenu ne bouge qu'à l'ingestion).
_MAX_AGE_JSON = 60


class _CachePublicMixin:
    """Pose un Cache-Control public sur les GET réussis (proxy Next + navigateurs).

    La fraîcheur ne change pas. Le middleware ajoute Vary sur l'en-tête du front
    pour qu'un cache partagé ne serve pas ce corps sans le secret.
    """

    def finalize_response(self, request, response, *args, **kwargs):
        response = super().finalize_response(request, response, *args, **kwargs)
        if request.method == "GET" and response.status_code == 200:
            response["Cache-Control"] = f"public, max-age={_MAX_AGE_JSON}"
        return response


class ExamContextListView(_CachePublicMixin, generics.ListAPIView):
    """Catalogue publié : épreuves ingérées, semis Démo compris.

    ``concours``, ``filiere``, ``matiere``, ``annee`` et ``q`` se filtrent en SQL.
    Une clé répétée est une union. L'année absente ne filtre pas.
    ``corrige=1`` garde les épreuves qui ont un corrigé publié.
    """

    serializer_class = ExamContextListSerializer

    def get_queryset(self):
        return queryset_catalogue(lire_selection(self.request.query_params))

    def list(self, request, *args, **kwargs):
        if request.query_params.get("compte") == "1":
            return Response({"count": self.get_queryset().count()})
        return super().list(request, *args, **kwargs)


class FacettesCatalogueView(_CachePublicMixin, APIView):
    def get(self, request):
        selection = lire_selection(request.query_params)
        facettes = facettes_catalogue(selection.concours, selection.filieres)
        return Response(
            {
                "concours": list(facettes.concours),
                "filieres": list(facettes.filieres),
                "matieres": list(facettes.matieres),
                "annees": list(facettes.annees),
                "avec_corrige": facettes.avec_corrige,
            }
        )


class AccueilCatalogueView(_CachePublicMixin, APIView):
    """Tuiles de l'accueil : épreuves et épreuves corrigées par concours, en une requête.

    Les plus fournis d'abord. Les épreuves récentes viennent de la liste.
    """

    def get(self, request):
        # Même définition que `has_corrige` des listes, sans la jointure de `annoter`.
        corrigee = Exists(
            GeneratedCopy.objects.filter(epreuve=OuterRef("pk"), published=True).filter(
                Q(nature__in=NATURES_CORRIGE) | Q(avec_rapport_jury=True)
            )
        )
        lignes = (
            ExamContext.objects.annotate(corrigee=corrigee)
            .order_by()
            .values("concours")
            .annotate(
                nb_epreuves=Count("pk"),
                nb_corrigees=Count("pk", filter=Q(corrigee=True)),
            )
            .order_by("-nb_epreuves", "concours")
        )
        # ponytail : clé vide gardée pour le front en ligne, qui exige une liste `plus_vues`
        # sinon n'affiche aucune tuile — la retirer une fois le lot front déployé.
        return Response({"concours": list(lignes), "plus_vues": []})


class InstantaneCatalogueView(_CachePublicMixin, APIView):
    """Instantané JSON de tout le catalogue (contrat dans ``catalog.instantane``)."""

    def get(self, request):
        return Response(lire_instantane())


class VoisinesEpreuveView(_CachePublicMixin, APIView):
    def get(self, request, slug: str):
        precedente, suivante = voisines_epreuve(slug)

        def _vue(voisine):
            if voisine is None:
                return None
            return {"slug": voisine.slug, "matiere": voisine.matiere, "annee": voisine.annee}

        return Response({"precedente": _vue(precedente), "suivante": _vue(suivante)})


class ExamContextDetailView(_CachePublicMixin, generics.RetrieveAPIView):
    serializer_class = ExamContextDetailSerializer
    lookup_field = "slug"

    def get_queryset(self):
        return queryset_fiche()

    def get_object(self):
        epreuve = epreuve_par_slug(self.get_queryset(), self.kwargs[self.lookup_field])
        if epreuve is None:
            raise Http404
        return epreuve


def _url_officielle(ep: ExamContext, type_doc: str) -> str:
    """URL stockée sur l'épreuve, sinon repli manifeste."""
    stockee = ep.sujet_url if type_doc == TYPE_SUJET else ep.rapport_url
    if stockee:
        return stockee
    sujet_url, rapport_url = urls_officielles(ep.concours, ep.filiere, ep.matiere, ep.annee)
    return sujet_url if type_doc == TYPE_SUJET else rapport_url


def epreuve_par_slug(qs, slug: str):
    """Ligne de slug, ou la fiche canonique si l'adresse est un alias.

    Deux alias : identité X/X-ENS (``ALIAS_IDENTITE``) et ancienne filière
    composée. L'alias est résolu avant la ligne directe pour qu'une fiche
    orpheline du même slug ne masque pas le canonique. Une filière déjà
    simple, sans alias, se résout par son slug.
    """
    alias = _identite_alias(slug)
    if alias is not None:
        concours, filiere, matiere, annee = alias
        candidat = f"{concours}_{filiere}_{matiere}_{annee}"
        trouve = qs.filter(slug=candidat).first()
        if trouve is None:
            for epreuve in qs.filter(annee=annee):
                if (
                    _slugify(epreuve.concours),
                    _slugify(epreuve.filiere),
                    _slugify(epreuve.matiere),
                ) == (concours, filiere, matiere):
                    trouve = epreuve
                    break
        if trouve is not None:
            return trouve
    directe = qs.filter(slug=slug).first()
    if directe is not None and decouper_liste(directe.filiere) is None:
        return directe
    return directe


def _identite_alias(slug: str):
    """Identité canonique d'un ancien slug, ou ``None`` si le slug n'est pas un alias."""
    segments = decouper_slug(slug)
    if segments is None:
        return None
    concours, filiere, matiere, annee = segments
    canon_c, canon_f, canon_m = identite_canonique(concours, filiere, matiere)
    if (canon_c, canon_f, canon_m) != (concours, filiere, matiere):
        return canon_c, canon_f, canon_m, int(annee)
    liste = decouper_liste(filiere)
    if liste is None:
        return None
    return concours, liste[0], matiere, int(annee)


def _rediriger_officiel(request, slug: str, type_doc: str):
    """Redirige vers le PDF officiel de la banque — le site n'héberge pas sujet/rapport."""
    ep = epreuve_par_slug(ExamContext.objects.all(), slug)
    if ep is None:
        raise Http404
    url = _url_officielle(ep, type_doc)
    if not url:
        raise Http404("document officiel indisponible")
    return HttpResponseRedirect(url)


@limiter_lecture
def sujet_pdf(request, slug: str):
    """Redirection vers le PDF officiel du sujet (banque d'origine)."""
    return _rediriger_officiel(request, slug, TYPE_SUJET)


@limiter_lecture
def rapport_pdf(request, slug: str):
    """Redirection vers le PDF officiel du rapport de jury."""
    return _rediriger_officiel(request, slug, TYPE_RAPPORT)


def _markdown_stocke(slug: str, champ: str) -> HttpResponse:
    ep = epreuve_par_slug(ExamContext.objects.all(), slug)
    if ep is None:
        raise Http404
    texte = lire_markdown(getattr(ep, champ) or "")
    if not texte:
        raise Http404
    reponse = HttpResponse(texte, content_type="text/markdown; charset=utf-8")
    reponse["Cache-Control"] = "public, max-age=60"
    return reponse


@limiter_lecture
def sujet_markdown(request, slug: str):
    return _markdown_stocke(slug, "chemin_sujet_md")


@limiter_lecture
def rapport_markdown(request, slug: str):
    return _markdown_stocke(slug, "chemin_rapport_md")


@limiter_lecture
def copie_markdown(request, slug: str):
    return _markdown_stocke(slug, "chemin_copie_md")


@limiter_lecture
def texte_epreuve(request, slug: str, adresse: str) -> HttpResponse:
    """Corps d'une copie publiée. ``brut``, ``guide`` ou ``copie-<id>``."""
    texte = lire_texte(slug, parser_adresse(adresse))
    reponse = HttpResponse(texte, content_type="text/markdown; charset=utf-8")
    reponse["Cache-Control"] = "public, max-age=60"
    return reponse
