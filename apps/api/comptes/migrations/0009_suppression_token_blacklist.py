"""Supprime les tables de `rest_framework_simplejwt.token_blacklist`, application retirée.

Ce ne sont que des jetons révocables (rien à exporter). Laissée en base,
`token_blacklist_outstandingtoken.user_id` bloquerait toute suppression d'utilisateur.
Le search_path `auth, catalogue, public` résout les noms. Irréversible.
"""

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("comptes", "0008_suppression_fonctions"),
    ]

    operations = [
        # La liste noire pointe les jetons émis : elle part la première.
        migrations.RunSQL(
            [
                "DROP TABLE IF EXISTS token_blacklist_blacklistedtoken",
                "DROP TABLE IF EXISTS token_blacklist_outstandingtoken",
            ],
            migrations.RunSQL.noop,
        ),
    ]
