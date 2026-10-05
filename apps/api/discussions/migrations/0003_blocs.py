"""Blocs visés par une question étudiante (`blocs`).

Les fils déjà en base ne visent pas de sélection (chaîne vide).
"""

from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("discussions", "0002_ancre_question"),
    ]

    operations = [
        migrations.AddField(
            model_name="discussionthread",
            name="blocs",
            field=models.CharField(blank=True, default="", max_length=8000),
        ),
    ]
