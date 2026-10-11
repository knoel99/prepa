"""API des discussions d'épreuve, servie sous /api/catalog/discussions/.

Le préfixe /api/catalog/ place ces routes derrière `FrontSecretMiddleware` :
seul le serveur Next les appelle, comme le reste du catalogue. La lecture ne
demande pas de compte. L'écriture demande le jeton d'accès du compte (#89),
que le BFF transmet en `Authorization: Bearer`. Une lecture ignore un jeton
expiré : elle ne dépend pas de l'identité.

Aucune suppression physique : DELETE pose `soft_deleted`. `signale` ne se lit
et ne s'écrit que par le staff. Les réponses portent `Cache-Control: no-store`
(contenu vivant, et la vue staff ne doit pas être rejouée par un cache).
"""

from __future__ import annotations

from collections.abc import Mapping

from catalog.corpus_v1 import filtrer_v1
from catalog.models import ExamContext
from catalog.views import epreuve_par_slug
from config.limitation import LectureAnonyme, MarquePortee
from django.db import transaction
from django.db.models import Count, Q
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.utils import timezone
from drf_spectacular.utils import extend_schema
from rest_framework import generics, status
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import SAFE_METHODS
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from .models import (
    CONTENU_MAX,
    REDACTEUR_IA,
    REDACTEUR_PERSONNE,
    ROLE_IA,
    ROLE_PERSONNE,
    DiscussionMessage,
    DiscussionThread,
    MessageRedactionIa,
    ModificationHumaine,
    RedactionIa,
    ancre_question_valide,
)
from .permissions import AuteurOuStaff, LectureOuverteEcritureCompte, StaffSeulement
from .redacteur import RedactionImpossible, rediger
from .serializers import (
    ContenuRedactionCreationSerializer,
    ContenuRedactionSerializer,
    DemandeRedactionSerializer,
    MessageCreationSerializer,
    MessageRedactionCreationSerializer,
    MessageSerializer,
    MessageStaffSerializer,
    ModificationCreationSerializer,
    ModificationSerializer,
    RedactionIaSerializer,
    SignalementSerializer,
    ThreadCreationSerializer,
    ThreadSerializer,
)


class JWTEcriture(JWTAuthentication):
    """Le jeton n'est lu que pour écrire. Une lecture reste anonyme."""

    def authenticate(self, request):
        if request.method in SAFE_METHODS:
            return None
        return super().authenticate(request)


class EcritureDiscussion(MarquePortee, UserRateThrottle):
    """Plafond par compte : toutes les requêtes arrivent de la même IP (le BFF)."""

    scope = "discussion"


class EcritureRedactionIa(MarquePortee, UserRateThrottle):
    """Plafond par compte des POST qui appellent `rediger`.

    Toutes les requêtes arrivent de la même IP (le BFF), comme pour
    `EcritureDiscussion`. La portée est séparée : ces requêtes peuvent
    facturer Anthropic. Un dépôt de contenu seul reste sur `discussion`.
    """

    scope = "redaction_ia"


def _appel_redacteur(request) -> bool:
    """Vrai si ce POST va appeler `rediger` (une `demande`, sans `contenu`)."""
    donnees = request.data
    if not isinstance(donnees, Mapping):
        return False
    return "demande" in donnees and "contenu" not in donnees


def _throttles_ecriture(request, *, redacteur: bool):
    if request.method in SAFE_METHODS:
        return [LectureAnonyme()]
    if redacteur:
        return [EcritureRedactionIa()]
    return [EcritureDiscussion()]


class _VueDiscussion:
    authentication_classes = [JWTEcriture]
    permission_classes = [LectureOuverteEcritureCompte]

    def get_throttles(self):
        return _throttles_ecriture(self.request, redacteur=False)

    def finalize_response(self, request, response, *args, **kwargs):
        response = super().finalize_response(request, response, *args, **kwargs)
        response["Cache-Control"] = "no-store"
        return response


def _fils_publics():
    """Fils lisibles par le public. Un fil masqué reste en base."""
    return DiscussionThread.objects.filter(soft_deleted=False, masque=False)


def _fils_visibles():
    # Tri explicite : Django n'applique pas Meta.ordering à une requête agrégée
    # (GROUP BY), la liste sortait dans l'ordre de la base.
    return (
        _fils_publics()
        .annotate(nb_messages=Count("messages", filter=Q(messages__soft_deleted=False)))
        .order_by("-dernier_message_a", "-id")
    )


def _ancre_demandee(request) -> str | None:
    """Filtre `?ancre_question=`. Absent ou vide : tous les fils. Invalide : 400."""
    brut = request.query_params.get("ancre_question")
    if brut is None or not str(brut).strip():
        return None
    propre = str(brut).strip()
    if not ancre_question_valide(propre):
        raise ValidationError({"ancre_question": "Ancre de question invalide."})
    return propre


def _epreuve(slug: str) -> ExamContext:
    epreuve = epreuve_par_slug(filtrer_v1(ExamContext.objects.all()), slug)
    if epreuve is None:
        raise Http404("épreuve inconnue")
    return epreuve


class CompteursView(_VueDiscussion, APIView):
    """GET : nombre de fils visibles par épreuve, pour la colonne de l'accueil.

    Une seule requête agrégée au lieu d'un appel par ligne du catalogue. Seules
    les épreuves qui ont au moins un fil visible figurent dans la réponse.
    Un fil masqué n'est pas compté.
    """

    @extend_schema(responses={200: {"type": "object", "additionalProperties": {"type": "integer"}}})
    def get(self, request):
        lignes = _fils_publics().order_by().values("epreuve_slug").annotate(nb=Count("id"))
        return Response({ligne["epreuve_slug"]: ligne["nb"] for ligne in lignes})


class FilsEpreuveView(_VueDiscussion, generics.ListCreateAPIView):
    """GET : fils visibles d'une épreuve, le plus actif d'abord. POST : nouveau fil."""

    serializer_class = ThreadSerializer

    def get_queryset(self):
        epreuve = _epreuve(self.kwargs["slug"])
        fils = _fils_visibles().filter(epreuve_slug=epreuve.slug)
        ancre = _ancre_demandee(self.request)
        if ancre is not None:
            fils = fils.filter(ancre_question=ancre)
        return fils

    @extend_schema(request=ThreadCreationSerializer, responses={201: ThreadSerializer})
    def post(self, request, slug: str):
        epreuve = _epreuve(slug)
        saisie = ThreadCreationSerializer(data=request.data)
        saisie.is_valid(raise_exception=True)
        maintenant = timezone.now()
        with transaction.atomic():
            fil = DiscussionThread.objects.create(
                epreuve_slug=epreuve.slug,
                titre=saisie.validated_data["titre"],
                ancre_question=saisie.validated_data.get("ancre_question") or "",
                blocs=saisie.validated_data.get("blocs") or "",
                auteur=request.user,
                cree_a=maintenant,
                dernier_message_a=maintenant,
            )
            DiscussionMessage.objects.create(
                thread=fil,
                auteur=request.user,
                corps=saisie.validated_data["corps"],
                cree_a=maintenant,
            )
        fil.nb_messages = 1
        return Response(ThreadSerializer(fil).data, status=status.HTTP_201_CREATED)


class ModificationsEpreuveView(_VueDiscussion, APIView):
    """POST : la personne soumet le nouveau contenu des blocs choisis (issue #86).

    N'écrit ni `DiscussionThread.blocs` ni `ancre_question`. Ne réécrit pas
    le Markdown source. Pas de lecture ici : la liste et les votes sont #91.
    """

    @extend_schema(request=ModificationCreationSerializer, responses={201: ModificationSerializer})
    def post(self, request, slug: str):
        epreuve = _epreuve(slug)
        saisie = ModificationCreationSerializer(data=request.data)
        saisie.is_valid(raise_exception=True)
        modification = ModificationHumaine.objects.create(
            epreuve_slug=epreuve.slug,
            blocs=saisie.validated_data["blocs"],
            contenu=saisie.validated_data["contenu"],
            auteur=request.user,
        )
        return Response(ModificationSerializer(modification).data, status=status.HTTP_201_CREATED)


def _reponse_redaction(redaction: RedactionIa, code: int) -> Response:
    objet = RedactionIa.objects.prefetch_related("messages").get(pk=redaction.pk)
    return Response(RedactionIaSerializer(objet).data, status=code)


def _texte_redige(*, demande: str, origine: str) -> str:
    try:
        texte = rediger(demande=demande, origine=origine)
    except RedactionImpossible as exc:
        raise ValidationError({"demande": ["La rédaction n'a pas abouti. Réessayez."]}) from exc
    if not isinstance(texte, str) or not texte.strip():
        raise ValidationError({"demande": ["La rédaction n'a pas abouti. Réessayez."]})
    texte = texte.strip()
    if len(texte) > CONTENU_MAX:
        raise ValidationError(
            {"demande": [f"Rédaction trop longue ({CONTENU_MAX} caractères au plus)."]}
        )
    return texte


def _poser_messages(redaction: RedactionIa, *, demande: str, texte: str) -> None:
    """Les deux messages d'un tour. Le texte de l'IA est déjà produit."""
    maintenant = timezone.now()
    MessageRedactionIa.objects.create(
        redaction=redaction,
        role=ROLE_PERSONNE,
        corps=demande,
        cree_a=maintenant,
    )
    MessageRedactionIa.objects.create(
        redaction=redaction,
        role=ROLE_IA,
        corps=texte,
        cree_a=maintenant,
    )


def _redaction_de(slug: str, pk: int, user) -> RedactionIa:
    epreuve = _epreuve(slug)
    return get_object_or_404(RedactionIa, pk=pk, epreuve_slug=epreuve.slug, auteur=user)


class RedactionsIaEpreuveView(_VueDiscussion, APIView):
    """POST : ouvre un chat de rédaction, ou dépose le texte rédigé par la personne.

    N'écrit ni `DiscussionThread.blocs` ni `ancre_question`. Ne réécrit pas
    le Markdown source. Pas de lecture : la liste publique est #91, et
    aucune mention d'IA n'est servie au public (#60).
    """

    def get_throttles(self):
        # Seule une demande déclenche `rediger`. Le dépôt de contenu seul
        # reste au plafond `discussion`.
        redacteur = self.request.method == "POST" and _appel_redacteur(self.request)
        return _throttles_ecriture(self.request, redacteur=redacteur)

    @extend_schema(request=DemandeRedactionSerializer, responses={201: RedactionIaSerializer})
    def post(self, request, slug: str):
        epreuve = _epreuve(slug)
        a_demande = "demande" in request.data
        a_contenu = "contenu" in request.data
        if a_demande and a_contenu:
            raise ValidationError("Écrivez une demande ou le contenu du bloc, pas les deux.")
        if not a_demande and not a_contenu:
            raise ValidationError("Écrivez une demande ou le contenu du bloc.")
        if a_contenu:
            saisie = ContenuRedactionCreationSerializer(data=request.data)
            saisie.is_valid(raise_exception=True)
            redaction = RedactionIa.objects.create(
                epreuve_slug=epreuve.slug,
                blocs=saisie.validated_data["blocs"],
                contenu=saisie.validated_data["contenu"],
                redacteur=REDACTEUR_PERSONNE,
                auteur=request.user,
            )
            return _reponse_redaction(redaction, status.HTTP_201_CREATED)
        saisie = DemandeRedactionSerializer(data=request.data)
        saisie.is_valid(raise_exception=True)
        demande = saisie.validated_data["demande"]
        # Avant toute ligne : un échec du rédacteur ne laisse pas de chat vide.
        texte = _texte_redige(demande=demande, origine=saisie.validated_data.get("origine") or "")
        with transaction.atomic():
            redaction = RedactionIa.objects.create(
                epreuve_slug=epreuve.slug,
                blocs=saisie.validated_data["blocs"],
                auteur=request.user,
            )
            _poser_messages(redaction, demande=demande, texte=texte)
        return _reponse_redaction(redaction, status.HTTP_201_CREATED)


class RedactionIaMessagesView(_VueDiscussion, APIView):
    """POST : un autre tour du chat. La réponse de l'IA est un message écrit."""

    def get_throttles(self):
        # Chaque POST valide appelle `rediger`.
        return _throttles_ecriture(self.request, redacteur=self.request.method == "POST")

    @extend_schema(
        request=MessageRedactionCreationSerializer, responses={201: RedactionIaSerializer}
    )
    def post(self, request, slug: str, pk: int):
        redaction = _redaction_de(slug, pk, request.user)
        saisie = MessageRedactionCreationSerializer(data=request.data)
        saisie.is_valid(raise_exception=True)
        demande = saisie.validated_data["demande"]
        texte = _texte_redige(demande=demande, origine=saisie.validated_data.get("origine") or "")
        with transaction.atomic():
            _poser_messages(redaction, demande=demande, texte=texte)
        return _reponse_redaction(redaction, status.HTTP_201_CREATED)


class RedactionIaContenuView(_VueDiscussion, APIView):
    """POST : la personne soumet le texte du bloc (proposition de l'IA, ou le sien)."""

    @extend_schema(request=ContenuRedactionSerializer, responses={200: RedactionIaSerializer})
    def post(self, request, slug: str, pk: int):
        redaction = _redaction_de(slug, pk, request.user)
        saisie = ContenuRedactionSerializer(data=request.data)
        saisie.is_valid(raise_exception=True)
        contenu = saisie.validated_data["contenu"]
        dernier = redaction.messages.filter(role=ROLE_IA).order_by("-cree_a", "-id").first()
        redaction.contenu = contenu
        if dernier is not None and dernier.corps == contenu:
            redaction.redacteur = REDACTEUR_IA
        else:
            redaction.redacteur = REDACTEUR_PERSONNE
        redaction.save(update_fields=["contenu", "redacteur"])
        return _reponse_redaction(redaction, status.HTTP_200_OK)


class FilView(_VueDiscussion, generics.RetrieveDestroyAPIView):
    """GET : un fil visible. DELETE : soft-delete par l'auteur ou le staff."""

    serializer_class = ThreadSerializer
    permission_classes = [LectureOuverteEcritureCompte, AuteurOuStaff]

    def get_queryset(self):
        return _fils_visibles()

    def perform_destroy(self, instance):
        DiscussionThread.objects.filter(pk=instance.pk).update(soft_deleted=True)


class MessagesFilView(_VueDiscussion, generics.ListCreateAPIView):
    """GET : messages visibles d'un fil, du plus ancien au plus récent. POST : réponse."""

    serializer_class = MessageSerializer

    def _fil(self) -> DiscussionThread:
        return get_object_or_404(_fils_publics(), pk=self.kwargs["pk"])

    def get_queryset(self):
        fil = self._fil()
        return DiscussionMessage.objects.filter(thread=fil, soft_deleted=False)

    @extend_schema(request=MessageCreationSerializer, responses={201: MessageSerializer})
    def post(self, request, pk: int):
        fil = self._fil()
        saisie = MessageCreationSerializer(data=request.data)
        saisie.is_valid(raise_exception=True)
        maintenant = timezone.now()
        with transaction.atomic():
            message = DiscussionMessage.objects.create(
                thread=fil,
                auteur=request.user,
                corps=saisie.validated_data["corps"],
                cree_a=maintenant,
            )
            DiscussionThread.objects.filter(pk=fil.pk).update(dernier_message_a=maintenant)
        return Response(MessageSerializer(message).data, status=status.HTTP_201_CREATED)


class MessageView(_VueDiscussion, generics.GenericAPIView):
    """DELETE : soft-delete par l'auteur ou le staff. PATCH `signale` : staff seulement."""

    permission_classes = [LectureOuverteEcritureCompte, AuteurOuStaff]
    serializer_class = MessageStaffSerializer
    http_method_names = ["patch", "delete", "options"]

    def get_queryset(self):
        return DiscussionMessage.objects.select_related("thread").filter(
            soft_deleted=False, thread__soft_deleted=False, thread__masque=False
        )

    def get_permissions(self):
        if self.request.method == "PATCH":
            return [StaffSeulement()]
        return super().get_permissions()

    def delete(self, request, pk: int):
        message = self.get_object()
        DiscussionMessage.objects.filter(pk=message.pk).update(soft_deleted=True)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @extend_schema(request=SignalementSerializer, responses={200: MessageStaffSerializer})
    def patch(self, request, pk: int):
        message = self.get_object()
        saisie = SignalementSerializer(data=request.data)
        saisie.is_valid(raise_exception=True)
        message.signale = saisie.validated_data["signale"]
        message.save(update_fields=["signale"])
        return Response(MessageStaffSerializer(message).data)


class MessagesSignalesView(_VueDiscussion, generics.ListAPIView):
    """Staff : messages signalés, supprimés compris, les plus récents d'abord."""

    authentication_classes = [JWTAuthentication]
    permission_classes = [StaffSeulement]
    serializer_class = MessageStaffSerializer

    def get_throttles(self):
        return []

    def get_queryset(self):
        return (
            DiscussionMessage.objects.select_related("thread")
            .filter(signale=True)
            .order_by("-cree_a", "-id")
        )
