# Pipeline d'alimentation de la base

Le site est un **pur site de consultation** : il ne génère rien et ne lit que Postgres.
Toute l'alimentation passe par une pipeline **indépendante**, exécutée à la main (ou en
cron) depuis un poste qui possède le corpus et les clés API. Le déploiement du site
n'en dépend jamais.

```
┌────────────────────── pipeline (hors ligne, clés API) ──────────────────────┐
│                                                                             │
│  bellecopie corpus            télécharge sujets/rapports PDF   → data/sources/   │
│  bellecopie convert           OCR Mistral : PDF → .md jumeaux  → data/sources/   │
│  bellecopie copie …           génère les copies IA / corrigés  → data/generated/ │
│                                                                             │
│  manage.py ingest_documents   PDF + .md  → catalog.Document (Postgres)      │
│  manage.py ingest_catalog     copies     → catalog.GeneratedCopy            │
│  manage.py ingest_annales     épreuves   → catalog.ExamContext              │
│                                                                             │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               │  (DATABASE_URL de production)
                               ▼
                    ┌─────────────────────┐        ┌──────────────────┐
                    │  API Django (Render)│ ◄───── │  Next.js (front) │
                    │  lecture seule      │  /api  │  SSR + ISR       │
                    └─────────────────────┘        └──────────────────┘
```

## Étapes

1. **Constituer le corpus** (une fois, puis à chaque nouvelle session de concours) :

   ```bash
   bellecopie corpus                    # télécharge les PDF manquants (manifest)
   bellecopie convert --batch           # OCR des programmes
   bellecopie convert data/sources/annales/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf
   ```

   L'OCR écrit un `.md` **jumeau à côté de chaque PDF** ; `ingest_documents` le lit
   automatiquement (c'est lui qui alimente l'onglet « Sujet » rendu en LaTeX).

2. **Générer les copies** (clé `ANTHROPIC_API_KEY` ou fournisseur compatible) :

   ```bash
   bellecopie copie --niveau jury --concours X-ENS --filiere MP --matiere "Maths A" --annee 2022
   ```

3. **Pousser en base** — cible unique :

   ```bash
   make pipeline        # migrate + ingest_documents + ingest_catalog + ingest_annales
   ```

   `ingest_annales` (V1) n'écrit que **Maths A, X / X-ENS, filière MP**, à partir des URL
   déjà dans le manifeste. Il ne télécharge pas les PDF et n'ajoute pas les autres matières
   ni les banques hors prépa scientifique. Les URL sont stockées sur `ExamContext` ;
   l'API de lecture les sert depuis Postgres.

   Pour viser la production, exporter d'abord `DATABASE_URL` (Postgres Render).
   Chaque commande est **idempotente** : réexécuter met à jour, ne duplique pas.

## Garde-fous

- `ingest_documents` refuse un PDF **> 10 Mo** et avertit au-delà de 5 Mo : Postgres
  (basic-256mb) n'est pas un object storage. Budget indicatif : ~150 Mo de PDF au total.
- Les drapeaux `has_sujet` / `has_rapport` sont recalculés d'après ce qui est
  réellement ingéré en base.
- Le contenu de **démonstration** (`manage.py seed_demo`, fixtures versionnées) est
  semé au build Render : le catalogue n'est jamais vide, même avant la première
  vraie ingestion.
