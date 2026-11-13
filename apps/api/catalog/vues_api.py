"""Routes du compteur de vues et de l'accueil.

`POST epreuves/<slug>/vue/` n'est appelé que par la route Next `/vues/<slug>`
(balise du navigateur), avec l'en-tête du front comme tout `/api/catalog/` ;
le proxy Next refuse cette voie au navigateur. `GET accueil/` donne au rendu
serveur de l'accueil les concours classés par vues et les fiches les plus vues.
"""

from __future__ import annotations

from config.limitation import MarquePortee
from django.db.models import Count, Exists, OuterRef, Q, Sum
from django.http import Http404
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.views import APIView

from .corpus_v1 import filtrer_v1
from .fenetre import annoter
from .models import NATURES_CORRIGE, ExamContext, GeneratedCopy
from .serializers import ExamContextListSerializer
from .views import _CachePublicMixin, epreuve_par_slug
from .vues import enregistrer_vue, est_robot, identifiant_valide

# Fiches de la section « Les plus vus » de l'accueil.
TAILLE_PLUS_VUES = 8


class PlafondVues(MarquePortee, AnonRateThrottle):
    """Garde-fou global : la route Next limite déjà par adresse du visiteur."""

    scope = "vue"


class VueEpreuveView(APIView):
    throttle_classes = [PlafondVues]

    def post(self, request, slug: str):
        epreuve = epreuve_par_slug(filtrer_v1(ExamContext.objects.all()), slug)
        if epreuve is None:
            raise Http404
        visiteur = request.data.get("visiteur") if isinstance(request.data, dict) else None
        if est_robot(request.META.get("HTTP_USER_AGENT")) or not identifiant_valide(visiteur):
            reponse = Response({"nb_vues": epreuve.nb_vues, "comptee": False})
        else:
            comptee, nb_vues = enregistrer_vue(epreuve, visiteur)
            reponse = Response({"nb_vues": nb_vues, "comptee": comptee})
        reponse["Cache-Control"] = "no-store"
        return reponse


class AccueilCatalogueView(_CachePublicMixin, APIView):
    """Concours (somme des vues, épreuves, épreuves corrigées) et fiches les plus vues.

    Deux requêtes quel que soit le catalogue : l'agrégat des concours, puis
    les fiches « plus vues » annotées comme les listes (pas de N+1).
    """

    def get(self, request):
        # Même définition que `has_corrige` des listes, sans la jointure de `annoter`
        # (qui multiplierait la somme des vues par le nombre de copies).
        corrigee = Exists(
            GeneratedCopy.objects.filter(epreuve=OuterRef("pk"), published=True).filter(
                Q(nature__in=NATURES_CORRIGE) | Q(avec_rapport_jury=True)
            )
        )
        concours = (
            filtrer_v1(ExamContext.objects.all())
            .annotate(corrigee=corrigee)
            .order_by()
            .values("concours")
            .annotate(
                nb_epreuves=Count("pk"),
                nb_corrigees=Count("pk", filter=Q(corrigee=True)),
                nb_vues=Sum("nb_vues"),
            )
            .order_by("concours")
        )
        lignes = [
            {
                "concours": ligne["concours"],
                "nb_epreuves": ligne["nb_epreuves"],
                "nb_corrigees": ligne["nb_corrigees"],
                "nb_vues": int(ligne["nb_vues"] or 0),
            }
            for ligne in concours
        ]
        plus_vues = (
            filtrer_v1(annoter(ExamContext.objects.all()))
            .filter(nb_vues__gt=0)
            .order_by("-nb_vues", "-annee", "concours", "filiere", "matiere")[:TAILLE_PLUS_VUES]
        )
        serie = ExamContextListSerializer(plus_vues, many=True, context={"request": request})
        return Response({"concours": lignes, "plus_vues": serie.data})
