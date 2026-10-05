"""Schémas `auth` et `catalogue`, et les deux rôles least-privilege.

Une seule base. Next ne s'y connecte pas : seul Django tient des connexions.
Le rôle `bellecopie_runtime` sert le process web (DML, pas CREATE, pas superuser).
Le rôle `bellecopie_lecture` ne lit que `catalogue`. Les migrations restent sur le
propriétaire de la base (rôle Render déjà provisionné) : le runtime n'a pas CREATE.

`public` n'est jamais placé devant `auth` dans le search_path. SQLite (tests, dev
sans Postgres) ignore ce module.
"""

from __future__ import annotations

import re

from django.db import connection, transaction
from django.db.utils import DatabaseError
from django.db.utils import Error as DbError

ROLE_RUNTIME = "bellecopie_runtime"
ROLE_LECTURE = "bellecopie_lecture"
SCHEMA_AUTH = "auth"
SCHEMA_CATALOGUE = "catalogue"

_IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")

# Instructions idempotentes. Les mots de passe ne figurent pas ici.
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
    f"""
    DO $$
    BEGIN
        IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = '{ROLE_LECTURE}') THEN
            CREATE ROLE {ROLE_LECTURE}
                LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOBYPASSRLS;
        ELSE
            ALTER ROLE {ROLE_LECTURE}
                LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOBYPASSRLS;
        END IF;
    END
    $$;
    """,
    f"ALTER ROLE {ROLE_RUNTIME} SET search_path TO {SCHEMA_AUTH}, {SCHEMA_CATALOGUE}, public",
    f"ALTER ROLE {ROLE_LECTURE} SET search_path TO {SCHEMA_CATALOGUE}",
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
    # Lecture : SELECT sur catalogue seulement. Aucun droit sur auth.
    f"GRANT USAGE ON SCHEMA {SCHEMA_CATALOGUE} TO {ROLE_LECTURE}",
    f"GRANT SELECT ON ALL TABLES IN SCHEMA {SCHEMA_CATALOGUE} TO {ROLE_LECTURE}",
    (
        f"ALTER DEFAULT PRIVILEGES IN SCHEMA {SCHEMA_CATALOGUE} "
        f"GRANT SELECT ON TABLES TO {ROLE_LECTURE}"
    ),
    f"REVOKE CREATE ON SCHEMA {SCHEMA_CATALOGUE} FROM {ROLE_LECTURE}",
)


def schema_pour_table(nom: str) -> str | None:
    """Schéma cible d'une table Django, ou None si elle ne nous appartient pas."""
    # discussion_* : contenu public d'épreuve, rangé avec le catalogue.
    if nom.startswith(("catalogue_", "discussion_")):
        return SCHEMA_CATALOGUE
    if nom.startswith(("auth_", "django_", "token_blacklist_")):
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
    """Crée les schémas, déplace les tables, pose les rôles et les GRANT.

    Retourne False si le rôle courant n'a pas le droit de CREATE ROLE (les schémas
    restent appliqués ; `configurer_roles_db` reprend les rôles).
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


def poser_mots_de_passe(conn, runtime: str, lecture: str) -> None:
    """Pose les mots de passe hors dépôt. Les rôles sont des constantes du module."""
    for secret in (runtime, lecture):
        if not secret or "\x00" in secret:
            raise ValueError("Mot de passe de rôle vide ou invalide.")
    with conn.cursor() as curseur:
        for role, secret in ((ROLE_RUNTIME, runtime), (ROLE_LECTURE, lecture)):
            litteral = "'" + secret.replace("'", "''") + "'"
            curseur.execute(f"ALTER ROLE {role} PASSWORD {litteral}")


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
