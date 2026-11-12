# Déploiement — Sujets et corrigés.ai

Mise en ligne du **site de consultation** sur Render, avec un nom de domaine
personnalisé. Ce document est le runbook de référence ; la configuration vit dans
[`../render.yaml`](../render.yaml).

## Architecture déployée

Un seul Blueprint Render (région Frankfurt / EU, RGPD) crée trois ressources :

```
Visiteur ──► bellecopie-front (Next.js, SSR)  ──► bellecopie-api (API Django)  ──► bellecopie-db
             porte le domaine perso                URL interne .onrender.com        Postgres 256 Mo
             tondomaine.fr                          (jamais vue du navigateur)
```

- **`bellecopie-front`** (runtime Node) : le site que voient les gens. Rend les pages
  (`/`, `/methode`, `/epreuves`, `/epreuves/[slug]`) et proxifie `/api/*` vers l'API via
  `API_ORIGIN`. C'est **ce** service qui porte le domaine perso.
- **`bellecopie-api`** (runtime Python) : l'API Django lecture seule (`/api/catalog/...`).
  Ne sert aucune page HTML au public ; le front l'appelle en server-to-server.
  Gunicorn tourne avec `--worker-class gthread --workers 1 --threads 3`
  (`render.yaml`, `config/gunicorn_conf.py`). `--max-requests 500` recycle
  le worker parce que la RSS ne redescendait pas. La sonde `/healthz` ne
  compte pas dans ce plafond. Un déploiement Git ne réécrit pas le
  `startCommand` déjà enregistré dans le tableau de bord Render. Après
  un changement de cette commande, la reporter à la main dans le tableau
  de bord.
- **`bellecopie-db`** : Postgres. Le runtime du site n'a **besoin d'aucune clé API LLM** —
  il lit la base, il ne génère rien.

Le contenu de démonstration (`seed_demo`, idempotent) est semé **au build** de l'API :
le catalogue n'est jamais vide, même sans corpus.

## Prérequis

- Un compte Render connecté au dépôt GitHub `knoel99/prepa`.
- Un registrar pour le domaine (Gandi, OVH, Cloudflare Registrar… ~10-15 €/an).

## 1. Créer le Blueprint

1. Render Dashboard → **New** → **Blueprint**.
2. Connecter le dépôt `knoel99/prepa`, choisir la branche à déployer (`master`).
3. Render lit `render.yaml` et propose de créer `bellecopie-api`, `bellecopie-front`
   et `bellecopie-db`. Valider.

## 2. Variables d'environnement

La plupart sont posées automatiquement par le Blueprint. Deux sont manuelles :

| Service | Variable | Valeur | Origine |
|---|---|---|---|
| `bellecopie-api` | `DJANGO_ALLOWED_HOSTS` | `bellecopie-api.onrender.com` | **à saisir** (dashboard) |
| `bellecopie-api` | `DJANGO_SECRET_KEY` | *(généré)* | auto |
| `bellecopie-api` | `DATABASE_URL` | *(connexion Postgres)* | auto |
| `bellecopie-api` | `DJANGO_DEBUG` | `false` | render.yaml |
| `bellecopie-api` | `PYTHON_VERSION` | `3.12.9` | render.yaml |
| `bellecopie-api` et `bellecopie-front` | `BELLECOPIE_FRONT_SECRET` | *(identique, saisie au dashboard)* | `sync: false`, pas de `generateValue` |
| `bellecopie-front` | `API_ORIGIN` | hostport privé de `bellecopie-api` (`host:port`, préfixé `http://` par le code) | render.yaml `fromService.hostport` |
| `bellecopie-front` | `NODE_VERSION` | `22` | render.yaml |

`BELLECOPIE_FRONT_SECRET` doit être **la même** sur les deux services avant de merger
le garde-fou, sinon le catalogue en ligne s'éteint. Le Blueprint ne la génère pas :
Render fabriquerait deux valeurs différentes.

> `DJANGO_ALLOWED_HOSTS` (API) = hôte **public** (`bellecopie-web.onrender.com`).
> `API_ORIGIN` (front) = adresse **privée** (Connect → Internal / `fromService.hostport`),
> jamais `https://…onrender.com` : sinon l'auth BFF reçoit `X-Forwarded-For` et échoue.

## 3. Premier déploiement

Le build de `bellecopie-api` exécute `collectstatic + migrate + seed_demo`. Une fois vert :

- `https://bellecopie-api.onrender.com/healthz` → `{"status": "ok"}` (503 si Postgres ne répond pas : Render ne bascule pas le trafic)
- `https://bellecopie-front.onrender.com/healthz` → `{"status": "ok"}` sans charger le catalogue (la sonde n'est pas `/`)
- `https://bellecopie-api.onrender.com/api/catalog/epreuves/` sans en-tête → refusé
- le même appel avec `X-Bellecopie-Front: $BELLECOPIE_FRONT_SECRET` → le catalogue
- le site front affiche le catalogue (le serveur Next pose l'en-tête, pas le navigateur)

Puis ouvrir l'URL du service **front** (`https://bellecopie-front.onrender.com`) : la home,
`/epreuves` (2 épreuves), et une fiche épreuve avec ses onglets Sujet / Rapport / Corrigé IA.

## 4. Domaine personnalisé

1. Acheter le domaine chez le registrar.
2. Service **`bellecopie-front`** → **Settings** → **Custom Domains** → ajouter
   `tondomaine.fr` **et** `www.tondomaine.fr`.
3. Render affiche les enregistrements DNS à créer chez le registrar (ALIAS/A pour l'apex,
   CNAME pour `www`). Les créer.
4. Après propagation DNS, Render émet le certificat TLS (Let's Encrypt) automatiquement.

> Le domaine ne se pose **que** sur le front : l'API reste sur son URL `.onrender.com`
> interne. Pas de `DJANGO_CSRF_TRUSTED_ORIGINS` à configurer pour le catalogue
> public ; ne l'ajouter que si tu exposes l'admin Django derrière un domaine.

## Comptes V1

Le front est le BFF (`/compte`). `API_ORIGIN` vient du hostport privé de
`bellecopie-api` (Blueprint, `fromService.hostport`). Sans cette variable,
le process Next appelle `http://127.0.0.1:8000`. `AUTH_SESSION_SECRET` est
généré par Render.
Les schémas `auth` / `catalogue` et les rôles `bellecopie_runtime` /
`bellecopie_lecture` s'appliquent au `migrate`. Le process web ne devient le rôle
runtime que lorsque `DATABASE_URL_RUNTIME` est posée dans le dashboard — procédure
et flux de login : [`COMPTES-ET-RENDER.md`](COMPTES-ET-RENDER.md). Pas de deuxième
base, pas de secret dans le dépôt.

## 4 bis. Domaine canonique et ancien domaine

- Domaine canonique : **`sujet-corriges.ai`** (`SITE_URL` dans `apps/web/src/lib/marque.ts`,
  `BELLECOPIE_SITE_URL` dans `apps/api/config/settings.py`).
- L'ancien domaine `labellecopie.fr` (et `www.`) reste attaché au front : Next le redirige
  en **301** vers `https://sujet-corriges.ai`, chemin et query conservés
  (`redirectionsDomaine()`, `next.config.ts`). Ne sont **pas** redirigés : `/api/*`
  (relais du catalogue), `/healthz` et `/_next/*`.
- L'API accepte les deux domaines dans `ALLOWED_HOSTS` et `CSRF_TRUSTED_ORIGINS`
  (ajoutés à la liste du dashboard). Elle n'a pas de CORS : le navigateur ne parle qu'au front.
- Les e-mails partent sous le nom « Sujets et corrigés.ai », adresse
  `ne-pas-repondre@labellecopie.fr` (seul domaine dont l'envoi est configuré).

## 5. Coûts et option économique

| Ressource | Plan | Prix indicatif |
|---|---|---|
| `bellecopie-api` + `bellecopie-front` | Starter (×2) | ~14 $/mois |
| `bellecopie-db` | Basic-256 Mo | ~6 $/mois |
| Domaine + TLS | inclus | 0 |

**Version endormie** (~6 $/mois) : passer les deux services web en plan **Free** (réveil
~30-50 s après inactivité) et garder Postgres en **Basic-256mb** (le Free Postgres est
supprimé après 30 jours).

## Passer de la démo au corpus réel

`seed_demo` ne charge que 2 épreuves fictives. Pour publier le vrai corpus, exécuter la
**pipeline d'ingestion** depuis la machine qui a les fichiers (WSL), pas au build
Render (voir [`PIPELINE.md`](PIPELINE.md) et [`LOCAL-DOCS-R2.md`](LOCAL-DOCS-R2.md)) :

```bash
export DATABASE_URL='…'   # URL externe du Postgres Render
export R2_BUCKET_NAME='…' R2_ENDPOINT='…' R2_ACCESS_KEY_ID='…' R2_SECRET_ACCESS_KEY='…'
make pipeline-r2          # base, blobs R2, puis sync_catalog_from_r2
```

`make pipeline-r2` envoie les fichiers puis lance `python manage.py sync_catalog_from_r2`
sur ce `DATABASE_URL`. C'est ce passage qui remplit la colonne `presence`. Le
workflow GitHub `publication-r2.yml` n'a pas la base (`DATABASE_URL` vide) : il
ne met pas `presence` à jour. Le `preDeployCommand` de `bellecopie-api` relance
la même commande à chaque déploiement, avant gunicorn, et rattrape cet écart.
Ce même passage **crée** en base les corrigés brut/guidé publiés sur R2
(`corriges/<slug>/{brut,guide}.md`) qui n'y ont pas encore de ligne, par exemple après une
publication par `publication-r2.yml` : un déploiement suffit pour que l'onglet « Corrigé IA »
apparaisse, sans `ingest_catalog` depuis le poste. Valeurs par défaut (provider
`claude-code`, pas de revue) et rattachement aux fiches par filière : voir
[`PIPELINE.md`](PIPELINE.md), « Corrigés publiés sur R2 sans ligne en base ». Pour voir le plan
sans écrire : `python manage.py sync_catalog_from_r2 --dry-run`.

Le build Render lance seulement `migrate` et `ingest_annales` (URL du manifeste).
Avec `DOCUMENT_STORAGE=r2`, l'API **lit** le bucket ; elle n'y écrit pas. Une
ligne dont `presence` est encore nulle relit l'inventaire du store, comme avant
la migration. Dès que la synchro a écrit la colonne, les vues ne listent plus R2.

## Vérifier localement avant de pousser

```bash
# driver Postgres présent
pip install -e '.[web]' && python -c "import psycopg; print(psycopg.__version__)"

# config de prod saine (reproduit la garde CI)
cd apps/api && DJANGO_DEBUG=false DJANGO_SECRET_KEY=x DJANGO_ALLOWED_HOSTS=example.com \
  python manage.py check --deploy --fail-level ERROR

# reproduit le buildCommand Render (API) + build du front
make build-deploy
```
