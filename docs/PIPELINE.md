# Pipeline d'alimentation de la base

Le site est un **pur site de consultation** : il ne génère rien. Il lit Postgres
(métadonnées, Markdown des copies) et, en production, Cloudflare R2 (PDF et
Markdown fichiers). Toute l'alimentation passe par une pipeline **indépendante**,
exécutée à la main depuis le poste qui possède le corpus (WSL). Le déploiement
Render n'envoie pas les fichiers.

```
┌────────────────────── pipeline (hors ligne, clés API) ──────────────────────┐
│                                                                             │
│  bellecopie corpus            télécharge sujets/rapports PDF   → data/sources/   │
│  bellecopie convert           OCR Mistral : PDF → .md jumeaux  → data/sources/   │
│  bellecopie copie …           génère les copies IA / corrigés  → data/generated/ │
│                                                                             │
│  manage.py ingest_catalog     copies MD  → catalog.GeneratedCopy            │
│  manage.py ingest_annales     épreuves   → catalog.ExamContext + URL banque │
│  manage.py sync_docs_to_r2    PDF / MD   → Cloudflare R2 (clés canoniques)  │
│      --canonique              (make pipeline-r2 ; pas sur le service Render)│
│                                                                             │
└──────────────┬───────────────────────────────┬──────────────────────────────┘
               │ DATABASE_URL (Postgres        │ objets R2
               │ externe, depuis WSL)          │ annales/<slug>/… copies/<slug>
               ▼                               ▼
    ┌─────────────────────┐        ┌──────────────────┐
    │  API Django (Render)│ ◄───── │  Next.js (front) │
    │  lecture seule      │  /api  │  SSR + ISR       │
    │  DOCUMENT_STORAGE=r2│───────►│  bucket R2       │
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

3. **Pousser la base, puis les fichiers vers R2** — depuis la machine qui a
   le corpus (WSL / ARTIK), pas depuis Render :

   ```bash
   make pipeline        # migrate + ingest_catalog + ingest_annales
                        # (ingest_documents sans --r2 : n'écrit rien)
   make pipeline-r2     # la même chose, puis sync_docs_to_r2 --canonique
   ```

   `ingest_annales` sans option lit le **manifeste Maths A, X / X-ENS, filière MP**
   (URL de banque, aucun téléchargement). C'est ce que lancent `make pipeline` et le
   build Render. `ingest_annales --dir data/sources/annales` ne lit pas le manifeste :
   il parcourt les dossiers locaux `<concours>_<filiere>_<matiere>_<année>`
   (drapeaux sujet/rapport selon les fichiers présents, toujours sans téléchargement).
   Cette option n'est pas branchée sur Render. Les URL déjà stockées ne sont pas
   effacées. Le papier `x-ens_mp_maths_<année>` met à jour le slug canonique
   `x-ens_mp_maths-a_<année>`. Les URL du manifeste sont stockées sur `ExamContext` ;
   l'API de lecture les sert depuis Postgres. Le Markdown des copies va dans
   `GeneratedCopy`. Les PDF et les `.md` fichiers partent vers R2 sous
   `annales/<slug>/…`, `copies/<slug>.…`, `programmes/…`
   ([`LOCAL-DOCS-R2.md`](LOCAL-DOCS-R2.md)).

   Pour viser la production, exporter `DATABASE_URL` (URL **externe** du
   Postgres Render) et les `R2_*` déjà posées sur le service API.
   `DOCUMENT_STORAGE=r2` reste le réglage de **lecture** de l'API Render ;
   l'envoi ne le consulte pas. Chaque commande est **idempotente**.

## Garde-fous

- Aucun PDF en base. Le modèle `Document` (`BinaryField` + Markdown OCR, table
  `catalogue_document`) a été supprimé par `0004_suppression_document`. Les blobs
  éventuellement encore présents sont abandonnés à la migration ; les URL officielles
  restent sur `ExamContext` (ajoutées en `0003`).
- `ingest_documents` sans `--r2` et `vider_documents_officiels` n'écrivent
  rien. `make pipeline` appelle encore la première pour ne pas casser les scripts.
  `ingest_documents --r2` envoie les blobs (même effet que
  `sync_docs_to_r2 --canonique`) et n'écrit toujours pas en base.
- Les drapeaux `has_sujet` / `has_rapport` reflètent la présence d'une URL dans le
  manifeste, pas un fichier stocké. `has_sujet_markdown`, `has_rapport_markdown`
  et les drapeaux PDF (`has_sujet_pdf`, `has_rapport_pdf`, `has_copie_markdown`,
  `has_copie_pdf`) reflètent le store (`annales/<slug>/…`, `copies/<slug>.*`).
- Le contenu de **démonstration** (`manage.py seed_demo`, fixtures versionnées) est
  semé au build Render : le catalogue n'est jamais vide, même avant la première
  vraie ingestion.
