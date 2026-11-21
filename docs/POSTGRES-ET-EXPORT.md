# Postgres sur Render et export des données retirées

## Base, schémas et rôle

Une base Postgres (`bellecopie-db`, plan Basic), deux schémas. Next ne s'y connecte
pas : seul Django tient des connexions.

| Schéma | Tables |
|---|---|
| `auth` | `auth_*`, `django_*` |
| `catalogue` | `catalogue_*`, `discussion_*` |

À chaque `migrate`, le récepteur `post_migrate` de `catalog` (`catalog/postgres.py`)
crée les schémas, y range les tables et pose les droits du rôle `bellecopie_runtime` :
`USAGE` et `SELECT/INSERT/UPDATE/DELETE` sur les deux schémas, `search_path`
`auth, catalogue, public`, ni superuser, ni `CREATE`, ni `BYPASSRLS`. Les migrations
restent sur le **propriétaire** provisionné par Render (il a `CREATE`).

Gunicorn ne doit pas être superuser : au démarrage, `BELLECOPIE_DB_RUNTIME=1` bascule
sur `DATABASE_URL_RUNTIME` si cette variable est posée dans le dashboard (jamais dans le
dépôt), et `config/wsgi.py` refuse de démarrer avec un rôle superuser. Tant que la
variable est absente, le process garde `DATABASE_URL`.

Mot de passe du rôle, sur la machine qui a l'URL **propriétaire** :

```bash
export DATABASE_URL='postgres://…'   # propriétaire, URL externe
export BELLECOPIE_ROLE_RUNTIME_PASSWORD='…'
cd apps/api && python manage.py configurer_roles_db
```

Puis poser `DATABASE_URL_RUNTIME` (URL interne du rôle `bellecopie_runtime`) sur le
service `bellecopie-api`. L'ancien rôle `bellecopie_lecture` n'avait aucun
consommateur et n'est plus créé. Facultatif, avec le propriétaire :
`DROP OWNED BY bellecopie_lecture; DROP ROLE bellecopie_lecture;`.

## Données des fonctions retirées

Les comptes, les discussions, « Modifier un passage » et la validation des corrigés
ont quitté le site : les contributions passent par GitHub. Leurs données restent en
base, intactes, jusqu'à l'export du propriétaire. Aucun code ne les lit ni ne les
écrit. Les applications `comptes` et `discussions` et le modèle
`catalog.ValidationCorrige` ne gardent que leurs champs et leurs migrations : Django
continue d'appliquer les cascades, et la suppression d'une fiche ou d'une copie
n'est bloquée par aucune clé étrangère.

| Données | Tables |
|---|---|
| Comptes | `auth_user`, `auth_identite_externe`, `auth_verification_email`, `auth_jeton_verification_email`, `auth_jeton_reinitialisation` |
| Discussions | `discussion_thread`, `discussion_message`, `discussion_modification` |
| Validations | `catalogue_validation_corrige` |
| Jetons de session (ancien `simplejwt`) | `token_blacklist_outstandingtoken`, `token_blacklist_blacklistedtoken` |

Les tables `token_blacklist_*` (schéma `auth`, rattachées à `auth_user`) restent elles
aussi intactes, mais `dumpdata` ne les voit plus : l'application est retirée. Pour les
garder, `pg_dump --data-only -t 'auth.token_blacklist_*'` avec l'URL du propriétaire.
Tant qu'elles existent, supprimer un utilisateur qui a des jetons échoue sur leur clé
étrangère : c'est voulu, rien ne se supprime avant l'export.

Rien à exporter pour le compteur de vues : `catalog.0016` supprime sa table. La colonne
`catalogue_epreuve.nb_vues` ne quitte que l'état Django (valeur par défaut 0 en base) :
`migrate` tourne au build Render, pendant que l'instance précédente, qui la lit, sert
encore le trafic.

### Export (propriétaire)

Le fichier contient des adresses e-mail et des empreintes de mot de passe. Il ne va
**jamais** sur R2, dans le dépôt, dans un ticket ou dans un journal de CI. Depuis la
machine du propriétaire, par l'accès SSH du service `bellecopie-api` (commande donnée
par le dashboard Render), la sortie arrive directement dans un fichier local :

```bash
ssh <accès SSH de bellecopie-api> \
  'cd apps/api && python manage.py dumpdata auth.user comptes discussions \
     catalog.validationcorrige --natural-foreign --indent 2' \
  > export-comptes-$(date +%F).json
```

Sans SSH, la même commande `dumpdata` lancée dans le Shell du service écrit sur la
sortie du terminal ; ou bien la lancer en local avec l'URL externe du propriétaire
(`DJANGO_DEBUG=true DATABASE_URL='postgres://…' python manage.py dumpdata …`).
Vérifier le fichier (nombre d'objets par modèle), puis le chiffrer et le ranger hors
ligne.

### Étape suivante

Une fois l'export vérifié, une PR supprime ces données :

1. migrations `DeleteModel` des modèles de `comptes`, de `discussions` et de
   `ValidationCorrige`, et `RunSQL` qui supprime les tables `token_blacklist_*` et la
   colonne `catalogue_epreuve.nb_vues`, déployées ;
2. puis retrait des applications `comptes` et `discussions` (code et
   `INSTALLED_APPS`), comme pour `depots`, `entrainement` et `ia_gratuite` : la
   dépendance de `catalog.0014` envers `discussions` et l'appel à
   `catalog.postgres.appliquer` de `comptes.0001` sont à neutraliser dans la même PR.

Leurs lignes de `django_migrations` resteront en base, sans effet.
