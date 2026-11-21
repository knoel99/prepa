"""Schémas `auth` et `catalogue`, et le rôle least-privilege du process web.

Une seule base. Next ne s'y connecte pas : seul Django tient des connexions.
Le rôle `bellecopie_runtime` sert le process web (DML, pas CREATE, pas superuser).
Les migrations restent sur le propriétaire de la base (rôle Render déjà provisionné) :
le runtime n'a pas CREATE.

`public` n'est jamais placé devant `auth` dans le search_path. SQLite (tests, dev
sans Postgres) ignore ce module.
"""

from __future__ import annotations

import re

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.db import connection, transaction
from django.db.utils import DatabaseError
from django.db.utils import Error as DbError

ROLE_RUNTIME = "bellecopie_runtime"
SCHEMA_AUTH = "auth"
SCHEMA_CATALOGUE = "catalogue"

_IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")

# Instructions idempotentes. Le mot de passe ne figure pas ici.
INSTRUCTIONS_ROLES = (
    f"""
    DO $$
    BEGIN
        IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = '{ROLE_RUNTIME}') THEN
            CREATE ROLE {ROLE_RUNTIME}
                LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOBYPASSRLS;
        ELSE
            ALTER ROLE {ROLE_RUNTIME}
                LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOBYPASSRLS;
        END IF;
    END
    $$;
    """,
    f"ALTER ROLE {ROLE_RUNTIME} SET search_path TO {SCHEMA_AUTH}, {SCHEMA_CATALOGUE}, public",
    "REVOKE CREATE ON SCHEMA public FROM PUBLIC",
    f"GRANT USAGE ON SCHEMA {SCHEMA_AUTH}, {SCHEMA_CATALOGUE} TO {ROLE_RUNTIME}",
    (
        f"GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA {SCHEMA_AUTH} "
        f"TO {ROLE_RUNTIME}"
    ),
    (
        f"GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA {SCHEMA_CATALOGUE} "
        f"TO {ROLE_RUNTIME}"
    ),
    f"GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA {SCHEMA_AUTH} TO {ROLE_RUNTIME}",
    f"GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA {SCHEMA_CATALOGUE} TO {ROLE_RUNTIME}",
    (
        f"ALTER DEFAULT PRIVILEGES IN SCHEMA {SCHEMA_AUTH} "
        f"GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO {ROLE_RUNTIME}"
    ),
    (
        f"ALTER DEFAULT PRIVILEGES IN SCHEMA {SCHEMA_CATALOGUE} "
        f"GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO {ROLE_RUNTIME}"
    ),
    (
        f"ALTER DEFAULT PRIVILEGES IN SCHEMA {SCHEMA_AUTH} "
        f"GRANT USAGE, SELECT ON SEQUENCES TO {ROLE_RUNTIME}"
    ),
    (
        f"ALTER DEFAULT PRIVILEGES IN SCHEMA {SCHEMA_CATALOGUE} "
        f"GRANT USAGE, SELECT ON SEQUENCES TO {ROLE_RUNTIME}"
    ),
    f"REVOKE CREATE ON SCHEMA {SCHEMA_AUTH} FROM {ROLE_RUNTIME}",
    f"REVOKE CREATE ON SCHEMA {SCHEMA_CATALOGUE} FROM {ROLE_RUNTIME}",
)


def schema_pour_table(nom: str) -> str | None:
    """Schéma cible d'une table Django, ou None si elle ne nous appartient pas."""
    # discussion_* : contenu d'épreuve, rangé avec le catalogue.
    if nom.startswith(("catalogue_", "discussion_")):
        return SCHEMA_CATALOGUE
    if nom.startswith(("auth_", "django_")):
        return SCHEMA_AUTH
    return None


def _citer(ident: str) -> str:
    if not _IDENT.fullmatch(ident):
        raise ValueError(f"Identifiant SQL inattendu : {ident}")
    return f'"{ident}"'


def _essayer(curseur, sql: str) -> bool:
    """Exécute `sql`. Un refus de privilège annule seulement ce savepoint."""
    try:
        with transaction.atomic():
            curseur.execute(sql)
    except (DatabaseError, DbError) as exc:
        cause = exc.__cause__
        sqlstate = getattr(cause, "sqlstate", None) or getattr(exc, "sqlstate", None)
        if sqlstate == "42501":  # insufficient_privilege
            return False
        raise
    return True


def _deplacer_tables(curseur) -> None:
    curseur.execute(
        """
        SELECT schemaname, tablename
        FROM pg_tables
        WHERE schemaname IN ('public', 'auth', 'catalogue')
        """
    )
    for schema, nom in list(curseur.fetchall()):
        cible = schema_pour_table(nom)
        if cible is None or cible == schema:
            continue
        curseur.execute(f"ALTER TABLE {_citer(schema)}.{_citer(nom)} SET SCHEMA {_citer(cible)}")


def appliquer(conn) -> bool:
    """Crée les schémas, déplace les tables, pose le rôle et ses GRANT.

    Retourne False si le rôle courant n'a pas le droit de CREATE ROLE (les schémas
    restent appliqués ; `configurer_roles_db` reprend le rôle).
    """
    roles_ok = True
    with conn.cursor() as curseur:
        curseur.execute(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA_AUTH}")
        curseur.execute(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA_CATALOGUE}")
        _deplacer_tables(curseur)
        for sql in INSTRUCTIONS_ROLES:
            if not _essayer(curseur, sql):
                roles_ok = False
                break
    return roles_ok


def poser_mot_de_passe(conn, secret: str) -> None:
    """Pose le mot de passe du rôle runtime, lu hors dépôt."""
    if not secret or "\x00" in secret:
        raise ValueError("Mot de passe de rôle vide ou invalide.")
    litteral = "'" + secret.replace("'", "''") + "'"
    with conn.cursor() as curseur:
        curseur.execute(f"ALTER ROLE {ROLE_RUNTIME} PASSWORD {litteral}")


def deplacer_tables_et_droits(sender, **kwargs) -> None:
    """Signal post_migrate : no-op hors Postgres."""
    if connection.vendor != "postgresql":
        return
    appliquer(connection)


def est_superuser(conn) -> bool:
    with conn.cursor() as curseur:
        curseur.execute("SELECT current_setting('is_superuser')")
        (valeur,) = curseur.fetchone()
    return valeur == "on"


def refuser_superuser_runtime() -> None:
    """Garde de démarrage (wsgi) : gunicorn refuse un rôle Postgres superuser."""
    if settings.DEBUG or connection.vendor != "postgresql":
        return
    if est_superuser(connection):
        raise ImproperlyConfigured(
            "Le rôle Postgres du process web est superuser. "
            "Utiliser DATABASE_URL_RUNTIME (bellecopie_runtime)."
        )
