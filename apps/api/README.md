# apps/api — API de consultation de La Belle Copie (Django)

Surcouche web du moteur `bellecopie`, **en lecture seule et publique**. Le moteur
(sous `src/bellecopie/`) génère les copies IA hors-ligne ; une pipeline d'ingestion
indépendante pousse documents et copies en base ; cette API les **sert**.
Ni comptes, ni paiement, ni appel IA.

## Architecture

```
apps/api/
├── config/        projet Django : settings, urls, wsgi
└── catalog/       épreuves (ExamContext), copies IA (GeneratedCopy),
                   documents PDF+Markdown (Document), API REST lecture seule
```

- **`catalog`** — trois modèles. `ExamContext` = une épreuve (concours × filière ×
  matière × année), identifiée par le `slug` canonique du moteur
  (`bellecopie.corpus.index.slug`). `GeneratedCopy` = une copie Markdown rattachée à une
  épreuve ; `avec_rapport_jury=True` ⇒ c'est un *corrigé* (doctrine « deux termes » du
  CLAUDE.md racine). `Document` = sujet ou rapport de jury **stocké en base** : PDF
  (`BinaryField`, servi avec ETag/304) et Markdown (OCR) — plus de dépendance au
  filesystem en production.
- **API** sous `/api/catalog/` (DRF) : liste paginée annotée (aucun N+1), recherche
  `?q=`, détail avec copies publiées, `sujet`/`rapport` en PDF et en `…/markdown`.
  `Cache-Control` public sur tous les GET.
- **`config`** — settings 12-factor (variables d'env, repli SQLite en dev,
  `DJANGO_SECRET_KEY` obligatoire hors DEBUG, throttling anonyme) ; `/healthz` pour la
  sonde Render.

## Pipeline d'alimentation (indépendante du site)

```bash
python manage.py ingest_documents   # PDF + .md jumeaux → Document
python manage.py ingest_catalog     # copies générées   → GeneratedCopy
python manage.py ingest_annales     # épreuves du corpus → ExamContext
python manage.py seed_demo          # contenu de démonstration versionné (idempotent)
```

Flux complet : [`../../docs/PIPELINE.md`](../../docs/PIPELINE.md).
Déploiement Render (web + Postgres, région Frankfurt) : `../../render.yaml` —
`seed_demo` tourne au build, le catalogue n'est jamais vide.

## Développement local

Depuis la **racine du dépôt** :

```bash
make setup     # une seule fois (venv + dépendances + npm)
make dev       # migrations + seed démo + API :8000 + front :3000
```

Puis ouvrir **http://localhost:3000**. Ctrl+C pour tout arrêter.

Vérification rapide :

```bash
curl http://127.0.0.1:8000/healthz
curl 'http://127.0.0.1:8000/api/catalog/epreuves/?q=maths'
curl http://127.0.0.1:8000/api/catalog/epreuves/demo_mp_maths-a_2024/sujet/markdown
```

En local, SQLite et une `SECRET_KEY` de dev suffisent : **aucune variable d'env requise**.
Pour reproduire la prod, exporter `DATABASE_URL` (Postgres) et `DJANGO_DEBUG=false`.
Tests : `python manage.py test` (SQLite, hors-ligne, aucun réseau).
