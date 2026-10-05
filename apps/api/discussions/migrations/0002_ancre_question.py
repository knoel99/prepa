"""Ancre de titre sur le fil (`ancre_question`).

Les fils déjà en base restent sans ancre (chaîne vide) : leurs cibles h2,
s'il y en avait, ne sont pas réécrites.
"""

from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("discussions", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="discussionthread",
            name="ancre_question",
            field=models.CharField(blank=True, default="", max_length=500),
        ),
        migrations.AddIndex(
            model_name="discussionthread",
            index=models.Index(
                fields=["epreuve_slug", "ancre_question"],
                name="discussion_thread_ancre",
            ),
        ),
    ]
