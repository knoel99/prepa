# apps/api — SaaS `prepa` (Django)

Surcouche web du moteur `prepa`. Le moteur (sous `src/prepa/`) génère les **copies IA**
hors-ligne ; cette API les **sert** (catalogue gratuit).

## Architecture

```
apps/api/
├── config/        projet Django : settings, urls, wsgi
├── accounts/      Profile étudiant (filière, consentement RGPD) — extension du User Django
└── catalog/       matrice d'épreuves (ExamContext) + copies IA pré-générées (GeneratedCopy), API REST
```

- **`catalog`** — deux modèles. `ExamContext` = une épreuve (concours × filière × matière ×
  année), identifiée par le `slug` canonique du moteur (`prepa.corpus.index.slug`).
  `GeneratedCopy` = une copie Markdown rattachée à une épreuve ; `avec_rapport_jury=True` ⇒
  c'est un *corrigé* (cf. doctrine « deux termes » du CLAUDE.md racine). API **lecture
  seule, publique** sous `/api/catalog/` (DRF, aucun appel IA — tout vient de Postgres).
- **`accounts`** — `Profile` (auth via le `User` Django standard).
- **`config`** — settings 12-factor (tout par variables d'env, replis SQLite + clé dev pour
  le local) ; `/healthz` pour la sonde Render.
- **Pont moteur → SaaS** : `manage.py ingest_catalog` lit `data/generated/copies/*.meta.json`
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

Depuis la **racine du dépôt**, la façon la plus simple est :

```bash
make setup     # une seule fois (crée le venv + installe tout)
make dev       # lance l'API + le frontend Next.js ensemble
```

Puis ouvre simplement **http://localhost:3000** dans ton navigateur.

`make dev` fait automatiquement :
- les migrations
- l'ingestion du catalogue (`ingest_catalog`)
- le démarrage de l'API sur le port 8000
- le démarrage du frontend sur le port 3000 (avec proxy `/api` → Django)

Appuie sur **Ctrl+C** pour arrêter les deux services d'un coup.

---

Si tu préfères lancer manuellement :

```bash
make api-migrate
make api-ingest
make api-run
```

Puis dans un autre terminal :

```bash
make web-dev
```

Vérification :

```bash
curl http://127.0.0.1:8000/healthz
curl http://127.0.0.1:8000/api/catalog/epreuves/
curl 'http://127.0.0.1:8000/api/catalog/epreuves/?filiere=MP&matiere=Maths%20A'
```

En local, SQLite et une `SECRET_KEY` de dev suffisent : **aucune variable d'env requise**.
Pour reproduire la prod, exporter `DATABASE_URL` (Postgres) et `DJANGO_DEBUG=false`.