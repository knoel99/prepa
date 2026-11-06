"""Forfait du compte, à partir d'un événement Stripe déjà authentifié.

Pas d'appel réseau et pas de SDK : les vues vérifient la signature, puis
appellent ``traiter``. L'accroche OpenRouter (#237) est appelée ici, après
l'écriture, et seulement pour un paiement confirmé.

Stripe ne garantit pas l'ordre des webhooks et réessaie plusieurs jours.
Un abonnement clos (identifiant enregistré dans ``AbonnementClos``) n'est
plus rouvert par un événement « active » ou « paid » qui le concerne.
Un nouvel abonnement porte un autre identifiant. Si la résiliation date
d'avant ce registre, on s'appuie sur ``created`` : plus vieux que la
résiliation, l'événement est périmé ; plus récent, c'est un nouvel achat.
"""

from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone

from django.contrib.auth import get_user_model
from django.db import transaction

from .accroche_openrouter import a_la_confirmation_du_paiement
from .models import Abonnement, AbonnementClos, EvenementStripe
from .stripe_reglages import FORFAITS_PAYANTS, forfait_du_prix, normaliser_forfait

log = logging.getLogger(__name__)

FORFAIT_GRATUIT = "gratuit"
STATUT_AUCUN = "aucun"
STATUT_ACTIF = "actif"
STATUT_IMPAYE = "impaye"
STATUT_RESILIE = "resilie"

_STATUTS_OUVERTS = {STATUT_ACTIF, STATUT_IMPAYE}
_RAISONS_FACTURE = {"subscription_cycle", "subscription_create", "subscription_update"}
# ``created`` est en secondes. La marge couvre ce grain et un petit écart
# d'horloge, pour une résiliation antérieure au registre seulement.
_MARGE_ANTERIORITE = timedelta(seconds=5)


def forfait_de(user) -> str:
    ligne = _ligne(user)
    if ligne is None:
        return FORFAIT_GRATUIT
    return ligne.forfait or FORFAIT_GRATUIT


def statut_de(user) -> str:
    ligne = _ligne(user)
    if ligne is None:
        return STATUT_AUCUN
    return ligne.statut or STATUT_AUCUN


def est_abonne(user) -> bool:
    """Vrai pour un forfait payant encore ouvert (actif ou impayé).

    La résiliation ramène le forfait à gratuit. Le verrouillage des fonctions
    réservées n'est pas fait dans ce module : c'est seulement la lecture du statut.
    """
    ligne = _ligne(user)
    if ligne is None:
        return False
    return ligne.forfait in FORFAITS_PAYANTS and ligne.statut in _STATUTS_OUVERTS


def portail_disponible(user) -> bool:
    ligne = _ligne(user)
    return bool(ligne and ligne.stripe_customer_id)


def abonnement_en_cours(user) -> bool:
    """Un abonnement Stripe est déjà ouvert : le changement passe par le portail."""
    ligne = _ligne(user)
    if ligne is None or not ligne.stripe_subscription_id:
        return False
    return ligne.statut in _STATUTS_OUVERTS


def _hors_mode(evenement: dict) -> bool:
    """Vrai si l'événement n'est pas du mode configuré.

    En ``test``, un événement live est ignoré. En ``live``, un événement de
    test (ou sans ``livemode``) est ignoré.
    """
    from django.conf import settings

    live = evenement.get("livemode") is True
    mode = (getattr(settings, "STRIPE_MODE", "test") or "test").strip().lower()
    if mode == "live":
        return not live
    return live


def traiter(evenement: dict) -> None:
    """Applique l'événement. Un identifiant déjà vu ne réécrit rien."""
    if not isinstance(evenement, dict):
        raise ValueError("Événement illisible.")
    identifiant = _identifiant(evenement)
    if not identifiant:
        raise ValueError("Événement sans identifiant.")
    if _hors_mode(evenement):
        log.warning("Événement Stripe ignoré : hors du mode configuré (%s).", _type(evenement))
        EvenementStripe.objects.get_or_create(
            identifiant=identifiant,
            defaults={"type": _type(evenement)},
        )
        return
    with transaction.atomic():
        if EvenementStripe.objects.filter(identifiant=identifiant).exists():
            return
        _appliquer(evenement)
        EvenementStripe.objects.create(identifiant=identifiant, type=_type(evenement))


def _type(evenement: dict) -> str:
    return str(evenement.get("type") or "")[:64]


def _identifiant(evenement: dict) -> str:
    brut = evenement.get("id")
    if not isinstance(brut, str):
        return ""
    brut = brut.strip()
    if not brut or len(brut) > 255:
        return ""
    return brut


def _appliquer(evenement: dict) -> None:
    type_evt = evenement.get("type")
    objet = _objet(evenement)
    cree = _cree(evenement)
    if type_evt == "checkout.session.completed":
        _checkout(objet, cree)
    elif type_evt == "invoice.paid":
        _facture(objet, cree)
    elif type_evt == "customer.subscription.updated":
        _abonnement_maj(objet, cree)
    elif type_evt == "customer.subscription.deleted":
        _abonnement_supprime(objet)


def _objet(evenement: dict) -> dict:
    data = evenement.get("data")
    if not isinstance(data, dict):
        return {}
    objet = data.get("object")
    return objet if isinstance(objet, dict) else {}


def _cree(evenement: dict) -> int | None:
    """Horodatage Stripe (secondes), ou None s'il est absent."""
    valeur = evenement.get("created")
    if isinstance(valeur, bool) or not isinstance(valeur, int) or valeur < 0:
        return None
    return valeur


def _checkout(session: dict, cree: int | None) -> None:
    if session.get("mode") != "subscription":
        return
    if session.get("payment_status") not in {"paid", "no_payment_required"}:
        return
    user = _utilisateur(
        session.get("metadata"),
        session.get("client_reference_id"),
        "",
        "",
    )
    if user is None:
        log.warning("Checkout sans compte correspondant.")
        return
    forfait = _forfait_metadata(session.get("metadata"))
    if forfait not in FORFAITS_PAYANTS:
        log.warning("Checkout sans forfait payant reconnu.")
        return
    deja = forfait_de(user) == forfait and est_abonne(user)
    _ecrire(
        user,
        forfait=forfait,
        statut=STATUT_ACTIF,
        customer_id=_identite(session.get("customer")),
        subscription_id=_identite(session.get("subscription")),
        accroche="" if deja else "creation",
        evenement_cree=cree,
    )


def _facture(facture: dict, cree: int | None) -> None:
    raison = facture.get("billing_reason")
    if raison not in _RAISONS_FACTURE:
        return
    customer_id = _identite(facture.get("customer"))
    subscription_id = _abonnement_facture(facture)
    meta = _metadata_facture(facture)
    user = _utilisateur(meta, "", customer_id, subscription_id)
    if user is None:
        log.warning("Facture payée sans compte correspondant.")
        return
    forfait = forfait_du_prix(_prix_facture(facture)) or _forfait_metadata(meta)
    if forfait not in FORFAITS_PAYANTS:
        forfait = forfait_de(user)
    if forfait not in FORFAITS_PAYANTS:
        return
    ancien = forfait_de(user)
    if raison == "subscription_cycle":
        accroche = "renouvellement"
    elif ancien == FORFAIT_GRATUIT:
        accroche = "creation"
    elif ancien in FORFAITS_PAYANTS and ancien != forfait:
        accroche = "changement"
    else:
        accroche = ""
    _ecrire(
        user,
        forfait=forfait,
        statut=STATUT_ACTIF,
        customer_id=customer_id,
        subscription_id=subscription_id or None,
        accroche=accroche,
        evenement_cree=cree,
    )


def _abonnement_maj(abonnement: dict, cree: int | None) -> None:
    customer_id = _identite(abonnement.get("customer"))
    subscription_id = _identite(abonnement.get("id"))
    user = _utilisateur(abonnement.get("metadata"), "", customer_id, subscription_id)
    if user is None:
        log.warning("Abonnement mis à jour sans compte correspondant.")
        return
    statut_stripe = str(abonnement.get("status") or "")
    if statut_stripe in {"canceled", "incomplete_expired"}:
        _resilier(user, customer_id, subscription_id)
        return
    if statut_stripe == "incomplete":
        return
    forfait = forfait_du_prix(_prix_items(abonnement)) or _forfait_metadata(
        abonnement.get("metadata")
    )
    if statut_stripe in {"past_due", "unpaid"}:
        if forfait not in FORFAITS_PAYANTS:
            forfait = forfait_de(user)
        if forfait not in FORFAITS_PAYANTS:
            return
        _ecrire(
            user,
            forfait=forfait,
            statut=STATUT_IMPAYE,
            customer_id=customer_id,
            subscription_id=subscription_id or None,
            accroche="",
            evenement_cree=cree,
        )
        return
    if statut_stripe not in {"active", "trialing"}:
        return
    if forfait not in FORFAITS_PAYANTS:
        log.warning("Prix d'abonnement inconnu, forfait inchangé.")
        forfait = forfait_de(user)
        accroche = ""
    else:
        ancien = forfait_de(user)
        accroche = "changement" if ancien in FORFAITS_PAYANTS and ancien != forfait else ""
    if forfait not in FORFAITS_PAYANTS:
        return
    _ecrire(
        user,
        forfait=forfait,
        statut=STATUT_ACTIF,
        customer_id=customer_id,
        subscription_id=subscription_id or None,
        accroche=accroche,
        evenement_cree=cree,
    )


def _abonnement_supprime(abonnement: dict) -> None:
    customer_id = _identite(abonnement.get("customer"))
    subscription_id = _identite(abonnement.get("id"))
    user = _utilisateur(abonnement.get("metadata"), "", customer_id, subscription_id)
    if user is None:
        log.warning("Résiliation sans compte correspondant.")
        return
    _resilier(user, customer_id, subscription_id)


def _resilier(user, customer_id: str, subscription_id: str) -> None:
    """Clôt cet identifiant Stripe, puis retire le forfait s'il est encore le sien.

    Un événement de clôture en retard ne doit pas effacer un abonnement plus
    récent déjà enregistré pour le même compte.
    """
    _verrouiller(user)
    if subscription_id:
        AbonnementClos.objects.get_or_create(stripe_subscription_id=subscription_id)
    ligne = _ligne(user)
    courant = ligne.stripe_subscription_id if ligne is not None else ""
    if courant and courant != subscription_id:
        log.info(
            "Résiliation Stripe %s ignorée : le compte %s porte %s.",
            subscription_id or "sans identifiant",
            user.pk,
            courant,
        )
        return
    _ecrire(
        user,
        forfait=FORFAIT_GRATUIT,
        statut=STATUT_RESILIE,
        customer_id=customer_id,
        subscription_id="",
        accroche="",
    )


def _verrouiller(user) -> None:
    """Sérialise les webhooks du compte. La ligne d'abonnement peut ne pas exister."""
    pk = getattr(user, "pk", None)
    if not pk:
        return
    get_user_model().objects.select_for_update().filter(pk=pk).first()


def _ouverture_bloquee(user, subscription_id: str | None, cree: int | None) -> bool:
    """Vrai si cette écriture payante rouvrirait un abonnement Stripe déjà clos.

    L'identifiant clos est refusé même si un achat plus récent est en place :
    l'événement ancien ne doit ni remplacer cet achat, ni relancer OpenRouter.
    Un compte résilié sans identifiant dans l'événement ne se rouvre pas non plus.

    Si la résiliation est antérieure à ce registre, l'identifiant n'est plus en
    base. On compare alors ``created`` à l'heure de cette résiliation : un
    événement plus vieux est périmé, un plus récent est un nouvel abonnement.
    """
    identifiant = (subscription_id or "").strip()
    if identifiant and _abonnement_clos(identifiant):
        return True
    ligne = _ligne(user)
    if ligne is None or ligne.statut != STATUT_RESILIE:
        return False
    if not identifiant:
        return True
    # Clôture écrite ici : l'identifiant inconnu est un nouvel abonnement.
    # On ne le compare pas à l'heure locale, un webhook de résiliation peut
    # être traité après la création du suivant.
    if ligne.clos_enregistre:
        return False
    return _anterieur_a_la_resiliation(ligne, cree)


def _anterieur_a_la_resiliation(ligne, cree: int | None) -> bool:
    if cree is None or ligne.mis_a_jour_le is None:
        return False
    moment = datetime.fromtimestamp(cree, tz=timezone.utc)
    return moment + _MARGE_ANTERIORITE <= ligne.mis_a_jour_le


def _abonnement_clos(subscription_id: str) -> bool:
    return AbonnementClos.objects.filter(stripe_subscription_id=subscription_id).exists()


def _ecrire(
    user,
    *,
    forfait: str,
    statut: str,
    customer_id: str,
    subscription_id: str | None,
    accroche: str,
    evenement_cree: int | None = None,
) -> None:
    """``subscription_id`` vide efface l'abonnement. ``None`` le laisse en place.

    Sans accroche explicite, le passage à un forfait payant actif (ou d'un
    forfait payant à un autre) confirme quand même le paiement pour #237.
    Le renouvellement, lui, est passé par l'appelant : le forfait ne change pas.

    Une écriture payante est abandonnée si l'identifiant Stripe est déjà clos,
    si le compte est résilié sans identifiant dans l'événement, ou si la
    résiliation est antérieure au registre et que ``created`` est plus vieux.
    L'accroche OpenRouter n'est alors pas appelée.
    """
    _verrouiller(user)
    if (
        forfait in FORFAITS_PAYANTS
        and statut in _STATUTS_OUVERTS
        and _ouverture_bloquee(user, subscription_id, evenement_cree)
    ):
        log.info(
            "Abonnement Stripe %s clos : forfait inchangé pour le compte %s.",
            (subscription_id or "").strip() or "sans identifiant",
            user.pk,
        )
        return
    avant_forfait = forfait_de(user)
    avant_abonne = est_abonne(user)
    ligne, creee = Abonnement.objects.get_or_create(
        user=user,
        defaults={
            "forfait": forfait,
            "statut": statut,
            "stripe_customer_id": customer_id,
            "stripe_subscription_id": subscription_id or "",
            "clos_enregistre": statut == STATUT_RESILIE,
        },
    )
    if not creee:
        ligne.forfait = forfait
        ligne.statut = statut
        if customer_id:
            ligne.stripe_customer_id = customer_id
        if subscription_id is not None:
            ligne.stripe_subscription_id = subscription_id
        if statut == STATUT_RESILIE:
            ligne.clos_enregistre = True
        ligne.save()
    if not accroche and forfait in FORFAITS_PAYANTS and statut == STATUT_ACTIF:
        if not avant_abonne:
            accroche = "creation"
        elif avant_forfait in FORFAITS_PAYANTS and avant_forfait != forfait:
            accroche = "changement"
    if accroche and forfait in FORFAITS_PAYANTS:
        a_la_confirmation_du_paiement(
            utilisateur_id=user.pk,
            forfait=forfait,
            evenement=accroche,
        )
    log.info("Forfait %s (%s) pour le compte %s.", forfait, statut, user.pk)


def _ligne(user):
    # Pas le descripteur inverse : il mémorise l'absence et raterait une ligne
    # créée plus tôt dans le même traitement.
    pk = getattr(user, "pk", None)
    if not pk:
        return None
    return Abonnement.objects.filter(user_id=pk).first()


def _utilisateur(metadata, reference, customer_id: str, subscription_id: str):
    User = get_user_model()
    for cle in (_entier(_meta(metadata).get("user_id")), _entier(reference)):
        if cle is None:
            continue
        user = User.objects.filter(pk=cle).first()
        if user is not None:
            return user
    if subscription_id:
        ligne = (
            Abonnement.objects.filter(stripe_subscription_id=subscription_id)
            .select_related("user")
            .first()
        )
        if ligne is not None:
            return ligne.user
    if customer_id:
        trouve = Abonnement.objects.filter(stripe_customer_id=customer_id)
        ligne = trouve.select_related("user").first()
        if ligne is not None:
            return ligne.user
    return None


def _entier(valeur) -> int | None:
    if isinstance(valeur, bool) or valeur is None:
        return None
    texte = str(valeur).strip()
    if not texte.isdigit():
        return None
    return int(texte)


def _meta(valeur) -> dict:
    return valeur if isinstance(valeur, dict) else {}


def _forfait_metadata(metadata) -> str:
    forfait = normaliser_forfait(_meta(metadata).get("forfait"))
    if forfait in FORFAITS_PAYANTS:
        return forfait
    return ""


def _identite(valeur) -> str:
    if isinstance(valeur, str):
        return valeur.strip()
    if isinstance(valeur, dict):
        return str(valeur.get("id") or "").strip()
    return ""


def _metadata_facture(facture: dict) -> dict:
    meta = _meta(facture.get("metadata"))
    if meta.get("user_id") or meta.get("forfait"):
        return meta
    parent = facture.get("parent")
    if isinstance(parent, dict):
        details = parent.get("subscription_details")
        if isinstance(details, dict) and isinstance(details.get("metadata"), dict):
            return details["metadata"]
    return meta


def _abonnement_facture(facture: dict) -> str:
    direct = _identite(facture.get("subscription"))
    if direct:
        return direct
    parent = facture.get("parent")
    if isinstance(parent, dict):
        details = parent.get("subscription_details")
        if isinstance(details, dict):
            return _identite(details.get("subscription"))
    return ""


def _prix_facture(facture: dict) -> str:
    lignes = facture.get("lines")
    data = lignes.get("data") if isinstance(lignes, dict) else None
    if not isinstance(data, list):
        return ""
    for ligne in data:
        if not isinstance(ligne, dict):
            continue
        prix = _prix_ligne(ligne)
        if forfait_du_prix(prix):
            return prix
    if data and isinstance(data[0], dict):
        return _prix_ligne(data[0])
    return ""


def _prix_ligne(ligne: dict) -> str:
    prix = ligne.get("price")
    if isinstance(prix, dict):
        return str(prix.get("id") or "").strip()
    if isinstance(prix, str):
        return prix.strip()
    pricing = ligne.get("pricing")
    if isinstance(pricing, dict):
        details = pricing.get("price_details")
        if isinstance(details, dict) and isinstance(details.get("price"), str):
            return details["price"].strip()
    plan = ligne.get("plan")
    if isinstance(plan, dict):
        return str(plan.get("id") or "").strip()
    return ""


def _prix_items(abonnement: dict) -> str:
    items = abonnement.get("items")
    data = items.get("data") if isinstance(items, dict) else None
    if not isinstance(data, list) or not data or not isinstance(data[0], dict):
        return ""
    return _prix_ligne(data[0])
