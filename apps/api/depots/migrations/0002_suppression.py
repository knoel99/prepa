"""Suppression de la table de l'app « depots » (fonction retirée du site).

Le site est désormais gratuit et sans IA intégrée : l'app est réduite à
`apps.py` et `migrations/`, et cette migration supprime son modèle (donc sa
table en prod, dont le search_path est `auth,catalogue,public`).

À retirer d'INSTALLED_APPS après déploiement de la migration de suppression.
"""

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("depots", "0001_depot_copie"),
    ]

    operations = [
        migrations.DeleteModel(name="Depot"),
    ]
