"""Sème les trois paliers d'abonnement.

Les `stripe_price_id` sont lus dans l'environnement (`STRIPE_PRICE_PRO`,
`STRIPE_PRICE_PREMIUM`) : laissés vides en dev/CI, renseignés en prod. Les allocations de
jetons et les prix sont des valeurs de départ, ajustables ensuite dans l'admin.
"""

from __future__ import annotations

import os

from django.db import migrations

OFFRES = [
    {
        "code": "gratuit",
        "libelle": "Gratuit",
        "prix_eur": "0",
        "jetons_mensuels": 20,
        "stripe_price_id": "",
        "ordre": 0,
    },
    {
        "code": "pro",
        "libelle": "Pro",
        "prix_eur": "9.90",
        "jetons_mensuels": 300,
        "stripe_price_id": os.getenv("STRIPE_PRICE_PRO", ""),
        "ordre": 1,
    },
    {
        "code": "premium",
        "libelle": "Premium",
        "prix_eur": "19.90",
        "jetons_mensuels": 1000,
        "stripe_price_id": os.getenv("STRIPE_PRICE_PREMIUM", ""),
        "ordre": 2,
    },
]


def semer(apps, schema_editor):
    Offre = apps.get_model("billing", "Offre")
    for o in OFFRES:
        Offre.objects.update_or_create(code=o["code"], defaults=o)


def desemer(apps, schema_editor):
    Offre = apps.get_model("billing", "Offre")
    Offre.objects.filter(code__in=[o["code"] for o in OFFRES]).delete()


class Migration(migrations.Migration):
    dependencies = [("billing", "0001_initial")]

    operations = [migrations.RunPython(semer, desemer)]
