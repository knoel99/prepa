"""API du catalogue — lecture seule, réservée au serveur Next.

Aucun appel IA ici. Les métadonnées et les copies publiées viennent de Postgres ;
les PDF et Markdown stockés viennent du store fichiers (disque ou R2). Les GET
JSON réussis portent un Cache-Control court (le contenu ne change qu'à l'ingestion)
et `Vary: X-Bellecopie-Front` (posé par le middleware, pour les caches partagés).

Les listes sont annotées (pas de N+1 SQL). La présence des fichiers est un
inventaire du store, pas une lecture par épreuve. Les routes historiques
`sujet` / `rapport` redirigent vers la banque. Le Markdown lu depuis le
chemin stocké (`chemin_*_md`) part sur `…/sujet/markdown`,
`…/rapport/markdown` et `…/copie/markdown`, pas dans le JSON de la fiche.
Le fichier adressé par sa clé reste `GET /api/catalog/documents/<clé>`.
"""

from __future__ import annotations

import unicodedata

from config.limitation import limiter_lecture
from django.db.models import Count, Exists, OuterRef, Prefetch, Q
from django.http import Http404, HttpResponse, HttpResponseRedirect
from rest_framework import generics

from bellecopie.corpus.index import _slugify

from .alias_identite import identite_canonique
from .cles import decouper_slug
from .corpus_v1 import filtrer_v1, urls_officielles
from .filieres import decouper_liste
from .markdown_fiche import lire_markdown
from .models import NATURES_CORRIGE, ExamContext, GeneratedCopy, NatureCopie, ValidationCorrige
from .presence import cles_publiees
from .serializers import ExamContextDetailSerializer, ExamContextListSerializer

# Types d'URL officielle (le modèle Document PDF a été retiré).
TYPE_SUJET = "sujet"
TYPE_RAPPORT = "rapport"

# Filtres acceptés en query string sur la liste (clé publique -> champ modèle).
_FILTRES = {
    "concours": "concours__iexact",
    "filiere": "filiere__iexact",
    "matiere": "matiere__icontains",
    "annee": "annee",
}

# Durée de fraîcheur des réponses JSON publiques (le contenu ne bouge qu'à l'ingestion).
_MAX_AGE_JSON = 60


def normaliser_recherche(valeur: str) -> str:
    """Forme comparable d'une recherche : NFD, diacritiques retirés, casse repliée.

    Calculée dans l'application, sur la requête et sur le texte stocké.
    Pas d'extension ``unaccent`` : le même résultat sous SQLite et Postgres.
    """
    decompose = unicodedata.normalize("NFD", valeur or "")
    sans_diacritiques = "".join(
        car for car in decompose if not unicodedata.category(car).startswith("M")
    )
    return sans_diacritiques.casefold()


def _annoter(qs):
    """Annotations communes liste/détail : compte de copies et présence des corrigés.

    `nb_copies` ne compte que les copies d'origine (`nature=copie`) : les deux
    corrigés publiés ont leurs propres drapeaux. `has_corrige` reste vrai pour
    une ancienne copie générée avec le rapport du jury, et l'est aussi dès qu'un
    corrigé brut ou guidé est publié. Trois sous-requêtes `EXISTS` corrélées et
    un `COUNT` : une seule requête SQL pour toute la page (pas de N+1).

    Les drapeaux de fichiers (Markdown, PDF) ne sont pas des annotations SQL :
    ils décrivent le store, via `cles_publiees` posé dans le contexte serializer.
    """
    publiees = Q(copies__published=True, copies__nature=NatureCopie.COPIE)

    def _existe(**filtre):
        return Exists(
            GeneratedCopy.objects.filter(epreuve=OuterRef("pk"), published=True, **filtre)
        )

    return qs.annotate(
        nb_copies_annote=Count("copies", filter=publiees),
        has_corrige_brut_annote=_existe(nature=NatureCopie.CORRIGE_BRUT),
        has_corrige_guide_annote=_existe(nature=NatureCopie.CORRIGE_GUIDE),
        has_corrige_annote=_existe(nature__in=NATURES_CORRIGE)
        | _existe(nature=NatureCopie.COPIE, avec_rapport_jury=True),
    )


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


class _DocumentsMixin:
    """Inventaire du store, une fois par requête, partagé par toutes les lignes."""

    def get_serializer_context(self):
        contexte = super().get_serializer_context()
        contexte["cles_documents"] = cles_publiees()
        return contexte


class ExamContextListView(_CachePublicMixin, _DocumentsMixin, generics.ListAPIView):
    """Catalogue publié : épreuves ingérées, semis Démo compris.

    Filtres inchangés : ``concours``, ``filiere``, ``matiere``, ``annee``, ``q``,
    ``corrige=1`` (épreuves qui ont un corrigé publié).
    """

    serializer_class = ExamContextListSerializer

    def get_queryset(self):
        qs = filtrer_v1(_annoter(ExamContext.objects.all()))
        if self.request.query_params.get("corrige") == "1":
            qs = qs.filter(has_corrige_annote=True)
        for param, lookup in _FILTRES.items():
            value = self.request.query_params.get(param)
            if value:
                qs = qs.filter(**{lookup: value})
        # Recherche plein-champ : matière, concours ou année, sans tenir
        # compte des accents. Le filtre se fait en mémoire sur les lignes
        # déjà sélectionnées, puis on restreint par clé primaire pour que
        # la pagination DRF reste un queryset.
        q = (self.request.query_params.get("q") or "").strip()
        if q:
            aiguille = normaliser_recherche(q)
            annee = int(q) if q.isdigit() else None
            ids = [
                ep.pk
                for ep in qs.iterator()
                if (annee is not None and ep.annee == annee)
                or (
                    aiguille
                    and (
                        aiguille in normaliser_recherche(ep.matiere)
                        or aiguille in normaliser_recherche(ep.concours)
                    )
                )
            ]
            qs = qs.filter(pk__in=ids) if ids else qs.none()
        # Le filtre sur l'annotation `has_corrige_annote` peut perdre le tri du modèle.
        return qs.order_by("-annee", "concours", "filiere", "matiere")


class ExamContextDetailView(_CachePublicMixin, _DocumentsMixin, generics.RetrieveAPIView):
    serializer_class = ExamContextDetailSerializer
    lookup_field = "slug"

    def get_queryset(self):
        publiees = GeneratedCopy.objects.filter(published=True).prefetch_related(
            Prefetch(
                "validations",
                queryset=ValidationCorrige.objects.filter(annulee_le__isnull=True).order_by(
                    "-validee_le"
                ),
                to_attr="validations_actives",
            )
        )
        return filtrer_v1(_annoter(ExamContext.objects.all())).prefetch_related(
            Prefetch("copies", queryset=publiees, to_attr="copies_publiees")
        )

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
    ep = epreuve_par_slug(filtrer_v1(ExamContext.objects.all()), slug)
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
    ep = epreuve_par_slug(filtrer_v1(ExamContext.objects.all()), slug)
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
