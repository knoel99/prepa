"""Compteur de vues des fiches : un visiteur unique par fiche et par session.

Une vue est un couple (visiteur, fiche). Tous les onglets d'une fiche (sujet,
rapport, corrigé brut ou guidé, prompt, discussions) comptent ensemble pour 1.
La session est une fenêtre **glissante** de `FENETRE_DEDUPLICATION` : une
nouvelle vue n'est comptée que si le visiteur n'a pas touché la fiche depuis
plus longtemps que cette durée ; chaque passage, compté ou non, repousse la
fenêtre.

Le visiteur est un identifiant aléatoire tiré par le front (cookie first-party
HttpOnly, `apps/web/src/lib/vues.ts`). Django n'en garde qu'un HMAC : ni
l'identifiant, ni adresse IP, ni compte, ni empreinte de navigateur. La clé
vient de `BELLECOPIE_VUES_CLE`, sinon de `SECRET_KEY` : aucun nouveau secret
n'est obligatoire.

Les lignes de déduplication plus vieilles que la fenêtre ne servent plus : elles
sont purgées au fil de l'eau (au plus une fois par `PERIODE_PURGE`), sans cron.
"""

from __future__ import annotations

import re
from datetime import datetime, timedelta

from django.conf import settings
from django.db import IntegrityError, transaction
from django.db.models import F
from django.utils import timezone
from django.utils.crypto import salted_hmac

from .models import ExamContext, VueEpreuve

# Seule durée de session du compteur : 30 minutes d'inactivité sur la fiche.
FENETRE_DEDUPLICATION = timedelta(minutes=30)

# La purge des lignes périmées passe au plus une fois par période et par process.
PERIODE_PURGE = timedelta(minutes=5)

# Identifiant tiré par le front (`crypto.randomUUID()`, ou base64url) : rien d'autre.
_ID_VISITEUR = re.compile(r"\A[A-Za-z0-9_-]{16,64}\Z")

# Robots connus. Le front filtre déjà ; Django refait le contrôle sur l'en-tête relayé.
_ROBOTS = re.compile(
    r"\bbot\b|bot/|bot;|bot\)|crawl|spider|slurp|archiver|facebookexternalhit|embedly|preview|"
    r"headless|phantomjs|puppeteer|playwright|selenium|lighthouse|pagespeed|"
    r"python-|python/|requests|aiohttp|httpx|curl|wget|libwww|go-http|okhttp|java/|"
    r"node-fetch|undici|axios|scrapy|httpclient|monitor|uptime|pingdom|statuscake|"
    r"validator|feedfetcher|mediapartners|adsbot|google-inspectiontool|gptbot|"
    r"chatgpt|claude|anthropic|perplexity|ccbot|bytespider|petalbot|yandex|baidu",
    re.IGNORECASE,
)

_SEL = "catalog.vues.visiteur"

_derniere_purge: datetime | None = None


def identifiant_valide(valeur: object) -> bool:
    return isinstance(valeur, str) and bool(_ID_VISITEUR.match(valeur))


def est_robot(user_agent: str | None) -> bool:
    """Vrai pour un User-Agent vide ou de robot connu."""
    ua = (user_agent or "").strip()
    if not ua:
        return True
    return bool(_ROBOTS.search(ua))


def _cle() -> str:
    dediee = (getattr(settings, "BELLECOPIE_VUES_CLE", "") or "").strip()
    return dediee or settings.SECRET_KEY


def empreinte_visiteur(identifiant: str) -> str:
    """HMAC-SHA256 de l'identifiant (64 caractères hexadécimaux)."""
    return salted_hmac(_SEL, identifiant, secret=_cle(), algorithm="sha256").hexdigest()


def compter(derniere: datetime | None, maintenant: datetime) -> bool:
    """Règle de la fenêtre : jamais vu, ou vu il y a strictement plus de 30 min."""
    return derniere is None or maintenant - derniere > FENETRE_DEDUPLICATION


def purger_vues(maintenant: datetime | None = None) -> int:
    """Efface les lignes que la fenêtre ne peut plus retenir. Renvoie leur nombre."""
    maintenant = maintenant or timezone.now()
    limite = maintenant - FENETRE_DEDUPLICATION
    supprimees, _ = VueEpreuve.objects.filter(derniere_vue__lt=limite).delete()
    return supprimees


def _purger_si_du(maintenant: datetime) -> None:
    global _derniere_purge
    if _derniere_purge is not None and maintenant - _derniere_purge < PERIODE_PURGE:
        return
    _derniere_purge = maintenant
    purger_vues(maintenant)


def enregistrer_vue(
    epreuve: ExamContext, identifiant: str, maintenant: datetime | None = None
) -> tuple[bool, int]:
    """Passe d'un visiteur sur une fiche. Renvoie (vue comptée, compte à jour)."""
    maintenant = maintenant or timezone.now()
    empreinte = empreinte_visiteur(identifiant)
    with transaction.atomic():
        ligne = (
            VueEpreuve.objects.select_for_update()
            .filter(epreuve=epreuve, visiteur=empreinte)
            .first()
        )
        if ligne is None:
            try:
                with transaction.atomic():
                    VueEpreuve.objects.create(
                        epreuve=epreuve, visiteur=empreinte, derniere_vue=maintenant
                    )
                comptee = True
            except IntegrityError:
                # Deux onglets ouverts au même instant : l'autre a créé la ligne.
                ligne = VueEpreuve.objects.select_for_update().get(
                    epreuve=epreuve, visiteur=empreinte
                )
        if ligne is not None:
            comptee = compter(ligne.derniere_vue, maintenant)
            if maintenant > ligne.derniere_vue:
                ligne.derniere_vue = maintenant
                ligne.save(update_fields=["derniere_vue"])
        if comptee:
            ExamContext.objects.filter(pk=epreuve.pk).update(nb_vues=F("nb_vues") + 1)
        nb_vues = ExamContext.objects.filter(pk=epreuve.pk).values_list("nb_vues", flat=True)[0]
    _purger_si_du(maintenant)
    return comptee, int(nb_vues)
