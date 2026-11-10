"""Suppression de la table de l'app « entrainement » (fonction retirée du site).

Le site est désormais gratuit et sans IA intégrée : l'app est réduite à
`apps.py` et `migrations/`, et cette migration supprime son modèle (donc sa
table en prod, dont le search_path est `auth,catalogue,public`).

À retirer d'INSTALLED_APPS après déploiement de la migration de suppression.
"""

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("entrainement", "0001_initial"),
    ]

    operations = [
        migrations.DeleteModel(name="SujetInedit"),
    ]
