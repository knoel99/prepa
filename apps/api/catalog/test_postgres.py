"""Schémas Postgres, rôle runtime et garde superuser (`catalog.postgres`).

Sur SQLite, la migration et le signal post_migrate sont des no-op : le SQL est
contrôlé en texte. La CI rejoue ce module sur Postgres (étape dédiée de ci.yml),
où les tables créées par migrate doivent avoir rejoint leur schéma.
"""

from __future__ import annotations

from unittest import mock, skipIf, skipUnless

from django.core.exceptions import ImproperlyConfigured
from django.core.management import call_command
from django.core.management.base import CommandError
from django.db import connection
from django.test import SimpleTestCase, TestCase, override_settings

from catalog.models import ExamContext
from catalog.postgres import (
    INSTRUCTIONS_ROLES,
    ROLE_RUNTIME,
    SCHEMA_AUTH,
    SCHEMA_CATALOGUE,
    refuser_superuser_runtime,
    schema_pour_table,
)


class SchemaSqlTests(SimpleTestCase):
    def test_repartition_des_tables(self):
        for table in (
            "catalogue_epreuve",
            "catalogue_copieia",
            "catalogue_validation_corrige",
            "discussion_thread",
            "discussion_message",
            "discussion_modification",
        ):
            self.assertEqual(schema_pour_table(table), SCHEMA_CATALOGUE, table)
        for table in ("auth_user", "auth_identite_externe", "django_migrations", "django_session"):
            self.assertEqual(schema_pour_table(table), SCHEMA_AUTH, table)
        self.assertIsNone(schema_pour_table("spatial_ref_sys"))

    def test_role_runtime_least_privilege(self):
        texte = "\n".join(INSTRUCTIONS_ROLES)
        self.assertIn(ROLE_RUNTIME, texte)
        self.assertIn("NOSUPERUSER", texte)
        self.assertIn("NOBYPASSRLS", texte)
        self.assertIn("NOCREATEROLE", texte)
        compact = "".join(texte.split())
        self.assertIn("auth,catalogue,public", compact)
        self.assertNotIn("public,auth", compact)
        self.assertNotIn("bellecopie_lecture", texte)

    def test_garde_refuse_un_superuser(self):
        with (
            override_settings(DEBUG=False),
            mock.patch("catalog.postgres.connection") as faux,
            mock.patch("catalog.postgres.est_superuser", return_value=True),
        ):
            faux.vendor = "postgresql"
            with self.assertRaises(ImproperlyConfigured):
                refuser_superuser_runtime()

    def test_garde_muette_hors_postgres(self):
        with override_settings(DEBUG=False), mock.patch("catalog.postgres.connection") as faux:
            faux.vendor = "sqlite"
            refuser_superuser_runtime()


@skipIf(connection.vendor == "postgresql", "SQLite seulement")
class CommandeRolesTests(TestCase):
    def test_commande_exige_postgres(self):
        with self.assertRaises(CommandError):
            call_command("configurer_roles_db")


@skipUnless(connection.vendor == "postgresql", "Postgres seulement")
class SchemasReelsTests(TestCase):
    """Après migrate sur Postgres : chaque table dans son schéma."""

    def _schemas(self) -> dict[str, str]:
        with connection.cursor() as curseur:
            curseur.execute("SELECT tablename, schemaname FROM pg_tables")
            return dict(curseur.fetchall())

    def test_tables_rangees(self):
        schemas = self._schemas()
        self.assertEqual(schemas["catalogue_epreuve"], SCHEMA_CATALOGUE)
        self.assertEqual(schemas["catalogue_validation_corrige"], SCHEMA_CATALOGUE)
        self.assertEqual(schemas["discussion_thread"], SCHEMA_CATALOGUE)
        self.assertEqual(schemas["auth_user"], SCHEMA_AUTH)
        self.assertEqual(schemas["auth_identite_externe"], SCHEMA_AUTH)
        self.assertNotIn("catalogue_vue_epreuve", schemas)

    def test_colonne_nb_vues_gardee_pour_l_ancien_code(self):
        # catalog.0016 : l'instance précédente lit encore la colonne pendant le déploiement.
        fiche = ExamContext.objects.create(
            concours="X-ENS", filiere="MP", matiere="Maths A", annee=2022, slug="x-ens_mp_a_2022"
        )
        with connection.cursor() as curseur:
            curseur.execute("SELECT nb_vues FROM catalogue_epreuve WHERE id = %s", [fiche.pk])
            self.assertEqual(curseur.fetchone(), (0,))
