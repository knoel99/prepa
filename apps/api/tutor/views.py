"""API du tuteur : gestion des conversations (DRF) et streaming des réponses (SSE).

Le streaming passe par une **vue Django nue** renvoyant un `StreamingHttpResponse` de type
`text/event-stream` : compatible avec le `gunicorn` WSGI déjà déployé, sans ASGI ni worker.
Le contrat est : on vérifie d'abord que le tuteur est disponible (clé API) et que l'élève a
des jetons, on **débite avant** de diffuser, puis on **rembourse** si la génération n'a rien
produit. Chaque morceau est un événement SSE JSON ; la réponse du tuteur est persistée à la
fin du flux.
"""

from __future__ import annotations

import json

from django.conf import settings
from django.http import JsonResponse, StreamingHttpResponse
from django.views.decorators.http import require_POST
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from billing import services
from billing.services import JetonsInsuffisants
from prepa.llm import AnthropicProvider
from prepa.prompts import tuteur_system_prompt

from .models import Conversation, Message
from .serializers import ConversationSerializer


class ConversationListCreateView(generics.ListCreateAPIView):
    serializer_class = ConversationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Conversation.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ConversationDetailView(generics.RetrieveAPIView):
    serializer_class = ConversationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Conversation.objects.filter(user=self.request.user)


def _sse(obj: dict) -> str:
    """Sérialise un événement Server-Sent Events (une ligne `data:` + ligne vide)."""
    return f"data: {json.dumps(obj, ensure_ascii=False)}\n\n"


def _system_pour(conversation: Conversation) -> str:
    """Prompt système du tuteur, calé sur l'épreuve d'ancrage si la conversation en a une."""
    ep = conversation.epreuve
    if ep:
        return tuteur_system_prompt(concours=ep.concours, matiere=ep.matiere, filiere=ep.filiere)
    return tuteur_system_prompt()


def _flux_sse(provider, system, historique, conversation, cout, solde):
    """Générateur SSE : diffuse la réponse, la persiste, rembourse si rien n'est produit."""
    morceaux: list[str] = []
    yield _sse({"type": "debut", "solde": solde})
    try:
        for delta in provider.stream_chat(
            historique, system=system, effort=settings.TUTEUR_EFFORT
        ):
            morceaux.append(delta)
            yield _sse({"type": "delta", "texte": delta})
    except Exception:  # erreur réseau/modèle en cours de flux
        morceaux.clear()
        yield _sse({"type": "erreur", "detail": "Le tuteur a rencontré une erreur."})

    texte = "".join(morceaux)
    if texte:
        Message.objects.create(
            conversation=conversation, role=Message.TUTEUR, contenu=texte, jetons=cout
        )
        conversation.save(update_fields=["updated_at"])
    else:
        rembourse = services.crediter(conversation.user, cout, motif="remboursement_tuteur")
        yield _sse({"type": "rembourse", "jetons": cout, "solde": rembourse})
    yield _sse({"type": "fin"})


@require_POST
def envoyer_message(request, pk: int):
    """Poste un message d'élève et diffuse la réponse du tuteur en SSE.

    Codes : 401 non connecté · 404 conversation tierce · 400 message vide ·
    503 tuteur indisponible (pas de clé) · 402 jetons insuffisants.
    """
    if not request.user.is_authenticated:
        return JsonResponse({"detail": "Authentification requise."}, status=401)
    conversation = Conversation.objects.filter(pk=pk, user=request.user).first()
    if conversation is None:
        return JsonResponse({"detail": "Conversation introuvable."}, status=404)
    try:
        payload = json.loads(request.body or b"{}")
    except json.JSONDecodeError:
        return JsonResponse({"detail": "Corps JSON invalide."}, status=400)
    contenu = (payload.get("contenu") or "").strip()
    if not contenu:
        return JsonResponse({"detail": "Message vide."}, status=400)

    # Tuteur disponible (clé API présente) ? — vérifié avant tout débit.
    try:
        provider = AnthropicProvider(variant=settings.TUTEUR_VARIANTE)
    except RuntimeError:
        return JsonResponse({"detail": "Tuteur indisponible."}, status=503)

    cout = settings.COUTS_JETONS["tuteur_message"]
    try:
        solde = services.consommer(request.user, cout, motif="tuteur_message")
    except JetonsInsuffisants as exc:
        return JsonResponse(
            {"detail": "Jetons insuffisants.", "solde": exc.solde, "requis": exc.requis},
            status=402,
        )

    Message.objects.create(conversation=conversation, role=Message.ELEVE, contenu=contenu)
    historique = [{"role": m.role, "content": m.contenu} for m in conversation.messages.all()]
    system = _system_pour(conversation)

    reponse = StreamingHttpResponse(
        _flux_sse(provider, system, historique, conversation, cout, solde),
        content_type="text/event-stream",
    )
    reponse["Cache-Control"] = "no-cache"
    reponse["X-Accel-Buffering"] = "no"   # pas de tampon proxy → flux immédiat
    return reponse
