"""Drapeau `masque` et masquage des deux fils de test QA (issue #224).

Le drapeau vaut faux : tout fil déjà en base reste visible. La seconde
opération ne met à vrai que les deux fils de l'épreuve X-ENS MP Maths A 2026
dont le titre est exactement « QA export smoke fil contenu » ou
« QA discussion courte ». Rien d'autre n'est modifié. L'inverse remet ces
deux fils à faux, sans toucher aux autres fils masqués. Aucune ligne n'est
supprimée.

L'UPDATE est une seule requête : les fils ne sont pas chargés en mémoire.
"""

from django.db import migrations, models

# Fiche publique revue le 11/10/2026 : ces deux titres, ce slug, et rien d'autre.
SLUG_QA = "x-ens_mp_maths-a_2026"
TITRES_QA = (
    "QA export smoke fil contenu",
    "QA discussion courte",
)


def _fils_qa(apps):
    Thread = apps.get_model("discussions", "DiscussionThread")
    return Thread.objects.filter(epreuve_slug=SLUG_QA, titre__in=TITRES_QA)


def masquer(apps, schema_editor):
    _fils_qa(apps).update(masque=True)


def demasquer(apps, schema_editor):
    _fils_qa(apps).update(masque=False)


class Migration(migrations.Migration):
    dependencies = [
        ("discussions", "0005_redaction_ia"),
    ]

    operations = [
        migrations.AddField(
            model_name="discussionthread",
            name="masque",
            field=models.BooleanField(default=False),
        ),
        migrations.RunPython(masquer, demasquer),
    ]
