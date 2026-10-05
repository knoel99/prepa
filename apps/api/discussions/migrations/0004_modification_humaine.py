"""Modification humaine du contenu de blocs (issue #86).

Table `discussion_modification` : le préfixe la range dans le schéma
`catalogue`, comme les fils. Ce n'est pas un fil : pas d'`ancre_question`.
"""

import django.db.models.deletion
import django.utils.timezone
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("discussions", "0003_blocs"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="ModificationHumaine",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("epreuve_slug", models.SlugField(max_length=160)),
                ("blocs", models.CharField(max_length=8000)),
                ("contenu", models.TextField()),
                ("cree_a", models.DateTimeField(default=django.utils.timezone.now)),
                (
                    "auteur",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="modifications_humaines",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
            options={
                "verbose_name": "modification humaine",
                "verbose_name_plural": "modifications humaines",
                "db_table": "discussion_modification",
                "ordering": ["-cree_a", "-id"],
                "indexes": [
                    models.Index(
                        fields=["epreuve_slug", "-cree_a"], name="discussion_modif_epreuve"
                    )
                ],
            },
        ),
    ]
