"""Supprime l'empreinte R2 : la synchro fait un passage complet à chaque déploiement."""

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0017_contrainte_concours_canonique"),
    ]

    operations = [
        migrations.DeleteModel(
            name="EmpreinteR2",
        ),
    ]
