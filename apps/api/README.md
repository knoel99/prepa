# apps/api — API de consultation de La Belle Copie (Django)

Surcouche web du moteur `bellecopie`. Le catalogue est **public et en lecture**.
Le moteur (sous `src/bellecopie/`) génère les copies IA hors-ligne ; une pipeline
d'ingestion indépendante pousse documents et copies en base ; cette API les **sert**.
Les comptes V1 (`/api/auth/`, mot de passe, SimpleJWT) sont appelés par le BFF Next,
pas par le navigateur. Pas de paiement, pas de dépôt de copie, pas d'appel IA.

## Architecture

```
apps/api/
├── config/        projet Django : settings, urls, wsgi
├── catalog/       épreuves (ExamContext), copies IA (GeneratedCopy),
│                  API REST lecture seule
└── comptes/       inscription, jetons, export, suppression, schémas Postgres
```

- **`catalog`** — deux modèles. `ExamContext` = une épreuve (concours × filière ×
  matière × année), identifiée par le `slug` canonique du moteur
  (`bellecopie.corpus.index.slug`). `GeneratedCopy` = une copie Markdown rattachée à une
  épreuve ; `avec_rapport_jury=True` ⇒ c'est un *corrigé* (doctrine « deux termes » du
  CLAUDE.md racine). Sujet et rapport : URL officielles `sujet_url` / `rapport_url`
  (pas de PDF réhébergé). Le modèle `Document` (PDF `BinaryField`) a été retiré
  (migration `0004`). Les fichiers hors base (PDF, Markdown) se lisent par clé via
  `GET /api/catalog/documents/<clé>` — disque en dev, Cloudflare R2 en prod
  ([`../../docs/LOCAL-DOCS-R2.md`](../../docs/LOCAL-DOCS-R2.md)).
- **API** sous `/api/catalog/` (DRF), **corpus V1** (Maths A, concours X / X-ENS, filière MP) :
  liste paginée annotée (aucun N+1), recherche `?q=`, filtre `?corrige=1`, détail avec
  copies publiées. `sujet` et `rapport` redirigent vers l'URL officielle stockée en base
  (repli manifeste). Le Markdown sujet/rapport n'est pas réhébergé (404). `Cache-Control`
  public sur tous les GET.
- **`config`** — settings 12-factor (variables d'env, repli SQLite en dev,
  `DJANGO_SECRET_KEY` obligatoire hors DEBUG, throttling anonyme) ; `/healthz` pour la
  sonde Render.

## Pipeline d'alimentation (indépendante du site)

```bash
python manage.py ingest_documents          # n'écrit rien (compatibilité)
python manage.py ingest_documents --r2      # corpus local → R2 (clés canoniques)
python manage.py sync_docs_to_r2 --canonique
python manage.py ingest_catalog             # copies générées   → GeneratedCopy
python manage.py ingest_annales             # épreuves du corpus → ExamContext
python manage.py seed_demo                  # contenu de démonstration versionné (idempotent)
```

Flux complet : [`../../docs/PIPELINE.md`](../../docs/PIPELINE.md).
Relevé de couverture : [`../../docs/COUVERTURE-V1.md`](../../docs/COUVERTURE-V1.md).
Déploiement Render (web + Postgres, région Frankfurt) : `../../render.yaml` —
le build lance `migrate` puis `ingest_annales` (catalogue V1). Les corrigés
s'ajoutent par la pipeline hors-ligne. Ce dépôt n'effectue pas ce déploiement.

## Lecture locale (corpus V1)

Depuis la **racine du dépôt**, avec le venv actif (`make setup` une fois) :

```bash
cd apps/api
python manage.py migrate
python manage.py ingest_annales          # Maths A 2010–2026, URL du manifeste, aucun téléchargement
python manage.py couverture_v1           # relevé sujet / rapport / PDF / corrigés
python manage.py runserver 127.0.0.1:8000
```

Puis :

```bash
curl -s http://127.0.0.1:8000/healthz
curl -s 'http://127.0.0.1:8000/api/catalog/epreuves/?matiere=Maths%20A' | head
curl -s http://127.0.0.1:8000/api/catalog/epreuves/x-ens_mp_maths-a_2022/
curl -sI http://127.0.0.1:8000/api/catalog/epreuves/x-ens_mp_maths-a_2022/sujet
curl -s 'http://127.0.0.1:8000/api/catalog/epreuves/?corrige=1'
```

La liste et le détail ne renvoient que Maths A, X / X-ENS, filière MP. Le corps d'un
corrigé est le champ `copies[].contenu` (Markdown) une fois `ingest_catalog` passé sur
`data/generated/copies/`. Sujet et rapport : en-tête `Location` vers la banque, pas de
PDF en base. Postgres en local est optionnel : SQLite suffit (`DATABASE_URL` absent).

`make dev` enchaîne migrate, `ingest_annales` et le semis de démo, puis l'API :8000 et
le front :3000. Le semis « Démo » reste en base pour les fixtures ; il n'apparaît pas
dans l'API publique.

Pour reproduire la prod, exporter `DATABASE_URL` (Postgres) et `DJANGO_DEBUG=false`.
Tests : `python manage.py test` (SQLite, hors-ligne, aucun réseau).
