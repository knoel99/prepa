"""Forfaits renommés : `max5` → `max` (« Max »), `max20` → `ultra` (« Ultra »)."""

from django.db import migrations, models

RENOMMAGE = {"max5": "max", "max20": "ultra"}


def renommer(apps, schema_editor):
    Abonnement = apps.get_model("comptes", "Abonnement")
    for ancien, nouveau in RENOMMAGE.items():
        Abonnement.objects.filter(forfait=ancien).update(forfait=nouveau)


def restaurer(apps, schema_editor):
    Abonnement = apps.get_model("comptes", "Abonnement")
    for ancien, nouveau in RENOMMAGE.items():
        Abonnement.objects.filter(forfait=nouveau).update(forfait=ancien)


class Migration(migrations.Migration):
    dependencies = [
        ("comptes", "0006_abonnement_clos"),
    ]

    operations = [
        migrations.AlterField(
            model_name="abonnement",
            name="forfait",
            field=models.CharField(
                choices=[
                    ("gratuit", "Gratuit"),
                    ("pro", "Pro"),
                    ("max", "Max"),
                    ("ultra", "Ultra"),
                ],
                default="gratuit",
                max_length=16,
            ),
        ),
        migrations.RunPython(renommer, restaurer),
    ]
