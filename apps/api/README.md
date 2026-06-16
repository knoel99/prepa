# apps/api — SaaS `prepa` (Django)

Surcouche web du moteur `prepa`. Le moteur (sous `src/prepa/`) génère les **copies IA**
hors-ligne ; cette API les **sert** (catalogue gratuit).

## Architecture

```
apps/api/
├── config/        projet Django : settings, urls, wsgi
├── accounts/      Profile étudiant (filière, consentement RGPD) — extension du User Django
└── catalogue/     matrice d'épreuves (ExamContext) + copies IA pré-générées (GeneratedCopy), API REST
```

- **`catalogue`** — deux modèles. `ExamContext` = une épreuve (concours × filière × matière ×
  année), identifiée par le `slug` canonique du moteur (`prepa.corpus.index.slug`).
  `GeneratedCopy` = une copie Markdown rattachée à une épreuve ; `avec_rapport_jury=True` ⇒
  c'est un *corrigé* (cf. doctrine « deux termes » du CLAUDE.md racine). API **lecture
  seule, publique** sous `/api/catalogue/` (DRF, aucun appel IA — tout vient de Postgres).
- **`accounts`** — `Profile` (auth via le `User` Django standard).
- **`config`** — settings 12-factor (tout par variables d'env, replis SQLite + clé dev pour
  le local) ; `/healthz` pour la sonde Render.
- **Pont moteur → SaaS** : `manage.py ingest_catalogue` lit `data/generated/copies/*.meta.json`
  et upsert `ExamContext` + `GeneratedCopy`. Réexécutable (upsert, pas de doublon).

Déploiement Render (web + Postgres, région Frankfurt) : `../../render.yaml`.

## Frontend Next.js

L'interface utilisateur vit dans [`../web/`](../web/) : catalogue SSR,
auth session, tarifs Stripe, tuteur SSE. En dev, lancer les deux services :

```bash
# Terminal 1 — API
cd apps/api && python manage.py runserver

# Terminal 2 — front (proxy /api → :8000)
cd apps/web && npm run dev
```

Voir [`../web/README.md`](../web/README.md).

## Déploiement local

Depuis la **racine du dépôt** :

```bash
source .venv/bin/activate
pip install -e '.[web]'                 # Django, DRF, gunicorn, whitenoise…

cd apps/api
python manage.py migrate                # crée db.sqlite3 (repli local par défaut)
python manage.py ingest_catalogue       # charge les copies de data/generated/copies/
python manage.py createsuperuser        # (optionnel) accès à /admin
python manage.py runserver              # http://127.0.0.1:8000
```

Vérification :

```bash
curl http://127.0.0.1:8000/healthz
curl http://127.0.0.1:8000/api/catalogue/epreuves/
curl 'http://127.0.0.1:8000/api/catalogue/epreuves/?filiere=MP&matiere=Maths%20A'
```

En local, SQLite et une `SECRET_KEY` de dev suffisent : **aucune variable d'env requise**.
Pour reproduire la prod, exporter `DATABASE_URL` (Postgres) et `DJANGO_DEBUG=false`.