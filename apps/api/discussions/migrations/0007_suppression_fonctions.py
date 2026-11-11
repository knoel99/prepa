"""Suppression du chat « Demander à l'IA » (plus d'IA intégrée au site).

Les tables `discussion_redaction_ia` et `discussion_redaction_message`
disparaissent. `ModificationHumaine` et les fils sont conservés.
"""

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("discussions", "0006_masque"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="messageredactionia",
            name="redaction",
        ),
        migrations.RemoveIndex(
            model_name="redactionia",
            name="discussion_redac_ia_epreuve",
        ),
        migrations.DeleteModel(
            name="MessageRedactionIa",
        ),
        migrations.DeleteModel(
            name="RedactionIa",
        ),
    ]
