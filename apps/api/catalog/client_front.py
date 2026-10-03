"""Client de test du catalogue : même en-tête que le serveur Next.

La valeur vient de ``settings.BELLECOPIE_FRONT_SECRET`` (environnement de test).
Aucune valeur n'est écrite dans ce module.
"""

from __future__ import annotations

from django.conf import settings
from django.test import Client


class ClientFront(Client):
    def request(self, **request):
        secret = settings.BELLECOPIE_FRONT_SECRET
        if secret:
            request.setdefault("HTTP_X_BELLECOPIE_FRONT", secret)
        return super().request(**request)


class AvecFront:
    client_class = ClientFront
