"""Suppression de l'abonnement Stripe (site gratuit, dons à la place).

Les tables `auth_abonnement`, `auth_abonnement_clos` et `auth_evenement_stripe`
disparaissent (le search_path de la connexion est `auth,catalogue,public`).
"""

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("comptes", "0007_forfaits_max_ultra"),
    ]

    operations = [
        migrations.RemoveConstraint(
            model_name="abonnement",
            name="auth_abonnement_customer_unique",
        ),
        migrations.RemoveConstraint(
            model_name="abonnement",
            name="auth_abonnement_subscription_unique",
        ),
        migrations.DeleteModel(
            name="AbonnementClos",
        ),
        migrations.DeleteModel(
            name="EvenementStripe",
        ),
        migrations.DeleteModel(
            name="Abonnement",
        ),
    ]
