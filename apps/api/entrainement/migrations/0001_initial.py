"""Sujets d'entraînement inédits (table auth_sujet_inedit, schéma auth).

Générée à la main sur le modèle des migrations Django 6 du dépôt. Sur Postgres,
le signal post_migrate de `comptes` range la table dans le schéma `auth`.
"""

import django.db.models.deletion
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
            name="SujetInedit",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("slug", models.SlugField(max_length=64, unique=True)),
                ("epreuve", models.CharField(max_length=8)),
                ("concours", models.CharField(max_length=64)),
                ("filiere", models.CharField(max_length=40)),
                ("matiere", models.CharField(max_length=64)),
                ("annee", models.PositiveIntegerField()),
                ("theme", models.CharField(blank=True, default="", max_length=200)),
                ("contenu", models.TextField()),
                ("copie", models.TextField(blank=True, default="")),
                ("notice", models.TextField(blank=True, default="")),
                ("mode", models.CharField(max_length=16)),
                ("cle_sujet", models.CharField(max_length=1024)),
                ("meta", models.JSONField(blank=True, default=dict)),
                ("cree_le", models.DateTimeField(auto_now_add=True)),
                (
                    "auteur",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="sujets_inedits",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
            options={
                "verbose_name": "sujet d'entraînement inédit",
                "verbose_name_plural": "sujets d'entraînement inédits",
                "db_table": "auth_sujet_inedit",
                "ordering": ["-cree_le", "-id"],
                "indexes": [
                    models.Index(
                        fields=["auteur", "-cree_le"],
                        name="auth_sujet_inedit_auteur",
                    )
                ],
            },
        ),
    ]
