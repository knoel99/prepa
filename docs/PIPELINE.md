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
│  manage.py ingest_documents   no-op (plus de PDF en base)                   │
│  manage.py ingest_catalog     copies MD  → catalog.GeneratedCopy            │
│  manage.py ingest_annales     épreuves   → catalog.ExamContext + URL banque │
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

   L'OCR écrit un `.md` **jumeau à côté de chaque PDF** (moteur hors-ligne). Le site
   ne réhéberge ni le PDF ni ce Markdown : l'onglet Sujet/Rapport pointe vers l'URL
   de la banque (`sujet_url` / `rapport_url`).

2. **Générer les copies** (clé `ANTHROPIC_API_KEY` ou fournisseur compatible) :

   ```bash
   bellecopie copie --niveau jury --concours X-ENS --filiere MP --matiere "Maths A" --annee 2022
   ```

3. **Pousser en base** — cible unique :

   ```bash
   make pipeline        # migrate + ingest_catalog + ingest_annales
                        # (ingest_documents reste appelé : no-op, compatibilité)
   ```

   `ingest_annales` (V1) n'écrit que **Maths A, X / X-ENS, filière MP**, à partir des URL
   déjà dans le manifeste. Il ne télécharge pas les PDF et n'ajoute pas les autres matières
   ni les banques hors prépa scientifique. Les URL sont stockées sur `ExamContext` ;
   l'API de lecture les sert depuis Postgres.

   Pour viser la production, exporter d'abord `DATABASE_URL` (Postgres Render).
   Chaque commande est **idempotente** : réexécuter met à jour, ne duplique pas.

## Garde-fous

- Aucun PDF en base. Le modèle `Document` (`BinaryField` + Markdown OCR, table
  `catalogue_document`) a été supprimé par `0004_suppression_document`. Les blobs
  éventuellement encore présents sont abandonnés à la migration ; les URL officielles
  restent sur `ExamContext` (ajoutées en `0003`).
- `ingest_documents` et `vider_documents_officiels` sont des no-op : elles n'écrivent
  plus rien. `make pipeline` appelle encore la première pour ne pas casser les scripts.
- Les drapeaux `has_sujet` / `has_rapport` reflètent la présence d'une URL dans le
  manifeste, pas un fichier stocké.
- Le contenu de **démonstration** (`manage.py seed_demo`, fixtures versionnées) est
  semé au build Render : le catalogue n'est jamais vide, même avant la première
  vraie ingestion.
