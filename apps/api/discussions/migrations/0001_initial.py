"""Discussions d'épreuve : fils et messages (tables discussion_*, schéma catalogue).

Générée par Django 6.1.1 le 2026-10-05. Sur Postgres, le signal post_migrate de
`comptes` range les deux tables dans le schéma `catalogue` et pose les GRANT.
"""

import django.db.models.deletion
import django.utils.timezone
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        ("comptes", "0001_schemas_auth_catalogue"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="DiscussionThread",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("epreuve_slug", models.SlugField(max_length=160)),
                ("titre", models.CharField(max_length=200)),
                ("cree_a", models.DateTimeField(default=django.utils.timezone.now)),
                ("dernier_message_a", models.DateTimeField(default=django.utils.timezone.now)),
                ("soft_deleted", models.BooleanField(default=False)),
                (
                    "auteur",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="discussion_threads",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
            options={
                "verbose_name": "fil de discussion",
                "verbose_name_plural": "fils de discussion",
                "db_table": "discussion_thread",
                "ordering": ["-dernier_message_a", "-id"],
            },
        ),
        migrations.CreateModel(
            name="DiscussionMessage",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("corps", models.TextField()),
                ("cree_a", models.DateTimeField(default=django.utils.timezone.now)),
                ("soft_deleted", models.BooleanField(default=False)),
                ("signale", models.BooleanField(default=False)),
                (
                    "auteur",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="discussion_messages",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
                (
                    "thread",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="messages",
                        to="discussions.discussionthread",
                    ),
                ),
            ],
            options={
                "verbose_name": "message de discussion",
                "verbose_name_plural": "messages de discussion",
                "db_table": "discussion_message",
                "ordering": ["cree_a", "id"],
            },
        ),
        migrations.AddIndex(
            model_name="discussionthread",
            index=models.Index(
                fields=["epreuve_slug", "-dernier_message_a"], name="discussion_thread_epreuve"
            ),
        ),
        migrations.AddIndex(
            model_name="discussionmessage",
            index=models.Index(fields=["thread", "cree_a"], name="discussion_message_fil"),
        ),
        migrations.AddIndex(
            model_name="discussionmessage",
            index=models.Index(
                fields=["signale", "soft_deleted"], name="discussion_message_signale"
            ),
        ),
    ]
