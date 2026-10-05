"""Chat de rédaction IA sur des blocs (issue #87).

Tables `discussion_redaction_ia` et `discussion_redaction_message` :
le préfixe les range dans le schéma `catalogue`. Ce n'est pas un fil :
pas d'`ancre_question`. Le champ `redacteur` n'est pas exposé au public.
"""

import django.db.models.deletion
import django.utils.timezone
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("discussions", "0004_modification_humaine"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="RedactionIa",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("epreuve_slug", models.SlugField(max_length=160)),
                ("blocs", models.CharField(max_length=8000)),
                ("contenu", models.TextField(blank=True, default="")),
                ("redacteur", models.CharField(blank=True, default="", max_length=16)),
                ("cree_a", models.DateTimeField(default=django.utils.timezone.now)),
                (
                    "auteur",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="redactions_ia",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
            options={
                "verbose_name": "rédaction IA",
                "verbose_name_plural": "rédactions IA",
                "db_table": "discussion_redaction_ia",
                "ordering": ["-cree_a", "-id"],
                "indexes": [
                    models.Index(
                        fields=["epreuve_slug", "-cree_a"], name="discussion_redac_ia_epreuve"
                    )
                ],
            },
        ),
        migrations.CreateModel(
            name="MessageRedactionIa",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("role", models.CharField(max_length=16)),
                ("corps", models.TextField()),
                ("cree_a", models.DateTimeField(default=django.utils.timezone.now)),
                (
                    "redaction",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="messages",
                        to="discussions.redactionia",
                    ),
                ),
            ],
            options={
                "verbose_name": "message de rédaction IA",
                "verbose_name_plural": "messages de rédaction IA",
                "db_table": "discussion_redaction_message",
                "ordering": ["cree_a", "id"],
            },
        ),
    ]
