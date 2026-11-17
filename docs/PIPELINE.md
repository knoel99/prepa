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
│                               + corrigés brut/guidé (data/generated/corriges)│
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

### Énoncé officiel en HTML : IEP questions contemporaines

Les entrées explicitement marquées `sujet_format="html"` sont collectées sans PDF fictif.
Le téléchargement produit `sujet.html` (réponse originale), `sujet.txt` (extraction déterministe
de l'énoncé, toutes les options et consignes présentes) et `sujet.provenance.json` (URL,
date UTC, format, extracteur et SHA-256 des deux fichiers). L'extracteur audité refuse une
structure inattendue au lieu d'inventer un énoncé. Exemple de collecte ciblée :

```bash
bellecopie corpus --only annales/iep_1a_questions-contemporaines_2026
```

La résolution de l'épreuve et le compositeur acceptent ce texte comme document ; le prompt
public présente une page HTML officielle et invite à copier l'énoncé complet. Le site garde
le lien vers la banque et n'annonce aucun PDF de sujet qui n'existe pas. Les banques PDF et
les entrées en lien seulement conservent leur fonctionnement. Les thèmes et rapports doivent
toujours être vérifiés dans le bon millésime.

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
   (URL de banque, aucun téléchargement), puis crée les fiches du registre (ci-dessous,
   « Une fiche par épreuve du registre ») ; `--sans-registre` s'arrête au manifeste.
   C'est ce que lancent `make pipeline` et le build Render. `ingest_annales --dir data/sources/annales` ne lit pas le manifeste :
   il parcourt les dossiers locaux `<concours>_<filiere>_<matiere>_<année>`
   (drapeaux sujet/rapport selon les fichiers présents, toujours sans téléchargement).
   Cette option n'est pas branchée sur Render. Les URL déjà stockées ne sont pas
   effacées. Le papier `x-ens_mp_maths_<année>` met à jour le slug canonique
   `x-ens_mp_maths-a_<année>`. Les URL du manifeste sont stockées sur `ExamContext` ;
   l'API de lecture les sert depuis Postgres. Le Markdown des copies va dans
   `GeneratedCopy`. Les PDF et les `.md` fichiers partent vers R2 sous
   `annales/<slug>/…`, `copies/<slug>.…`, `corriges/<slug>/…`, `programmes/…`
   ([`LOCAL-DOCS-R2.md`](LOCAL-DOCS-R2.md)).

4. **Corrigés brut et guidé** (contrat [`CORRIGES.md`](CORRIGES.md)). Les sessions de
   production déposent, par épreuve, dans `data/generated/corriges/`
   (`config.CORRIGES_DIR`) : `corrige-brut_<slug>.md`, `corrige-guide_<slug>.md`,
   `revue_<slug>.md` et `corrige_<slug>.meta.json`. `make pipeline` les ingère avec
   les copies :

   ```bash
   python scripts/verifier_corriges.py                 # contrôle de forme d'abord
   python manage.py ingest_catalog --dry-run           # copies + corrigés, sans écrire
   python manage.py ingest_catalog                     # les deux répertoires de config
   python manage.py ingest_catalog --corriges-dir /chemin/corriges   # corrigés seuls
   ```

   Chaque méta donne **deux lignes** `GeneratedCopy` : `nature=corrige_brut` et
   `nature=corrige_guide`, avec `analyse` = le contenu de la revue et `provider` /
   `model` repris de `modele`. Le slug est **recalculé** par
   `bellecopie.corpus.index.slug` depuis `epreuve` (un champ `slug` divergent est
   signalé et ignoré). L'upsert porte sur `(épreuve, provider, nature)` : relancer met
   à jour, ne duplique pas, et ne touche pas la copie d'origine (`nature=copie`) du
   même provider. Un fichier manquant n'empêche pas l'autre corrigé d'entrer. Avec
   `--dir` ou `--corriges-dir`, seuls les répertoires explicites sont lus. La copie
   d'origine reste ingérée depuis `data/generated/copies/` (`COPIES_DIR` n'a plus de
   repli sur l'ancien nom `corriges/`, désormais réservé à ces corrigés).
   `sync_docs_to_r2 --canonique` pousse en plus `corriges/<slug>/brut.md` et
   `corriges/<slug>/guide.md` (option `--corriges-dir`) ; la revue reste en base.

   **Piège du `.gitignore` sur les branches de données.** Les corrigés sont versionnés
   sur des branches `donnees/*`, mais le bloc « Repli legacy » du `.gitignore` ignore
   `data/generated/corriges/*.md|*.pdf|*.json` : un **nouveau** fichier y est ignoré en
   silence (rien dans `git status`, rien dans le commit). `scripts/verifier_corriges.py`
   liste les fichiers du dossier présents sur disque, ignorés et non suivis (hors
   `.construction/`) : **erreur bloquante** sur une branche `donnees/*`, avertissement
   ailleurs, avec la commande à lancer. Hors dépôt git (dépôt public extrait, archive),
   ce contrôle est sauté. Pour ajouter :

   ```bash
   make donnees-add ARGS=--dry-run     # ce qui serait ajouté
   make donnees-add                    # git add -f (scripts/ajouter_donnees.py)
   make donnees-add ARGS="<slug> …"    # restreint à quelques épreuves
   ```

   Sont repris les corrigés nouveaux ou modifiés (`.md`, `.tex`, `.pdf`, `.meta.json`),
   les revues (`revue*_<slug>.md`), `BILAN-*`, `MANIFESTE-*`, `figures/` et les sources
   `data/sources/annales/<slug>/` des épreuves concernées ; jamais `.construction/` ni les
   sous-produits LaTeX (`.aux`, `.log`…).

   **Figures** ([`CORRIGES.md`](CORRIGES.md#figures)). `sync_docs_to_r2 --canonique`
   envoie `figures/<slug>/<nom>.svg` vers `corriges/<slug>/figures/<nom>.svg`, sans
   `src/`. `ingest_catalog` réécrit, dans le brut et le guidé,
   `](figures/<slug>/<nom>.svg)` en `](/figures/corriges/<slug>/<nom>.svg)`
   (`catalog.corriges.reecrire_figures`, pure et idempotente) et recopie `figures` dans
   `meta` (plus `slug_source`). Une image hors contrat est laissée telle quelle et
   signalée (`[warn] … image hors contrat`). `<slug>` est le slug source de la méta :
   l'URL ne dépend pas de la fiche qui affiche le corrigé.

   **Épreuves communes → fiches par filière.** Un corrigé dont la filière est une liste
   (`MP-MPI`, slug `centrale-supelec_mp-mpi_maths-1_2026`) entre d'abord sur la fiche
   composite. En prod, la sync périodique R2 supprime ces fiches composites et ne garde
   que les fiches par filière (`…_mp_…`, `…_mpi_…`). Jusqu'ici on rattachait les
   corrigés à la main dans un `manage.py shell`. C'est désormais une option :

   ```bash
   python manage.py ingest_catalog --corriges-dir /chemin/corriges --fiches-par-filiere --dry-run
   python manage.py ingest_catalog --corriges-dir /chemin/corriges --fiches-par-filiere
   ```

   Pour chaque méta à filière composite, les deux lignes (brut, guidé) sont upsertées
   aussi sur chaque fiche par filière **déjà en base** (une fiche absente est signalée,
   jamais créée). Le contenu est le même partout, figures réécrites vers le slug
   source. Idempotent (upsert `(épreuve, provider, nature)`). Les fonctions
   `preparer_corrige` / `ecrire_corrige` / `slugs_par_filiere` de la commande sont
   réutilisables depuis un script si besoin.

   Pour viser la production, exporter `DATABASE_URL` (URL **externe** du
   Postgres Render) et les `R2_*` déjà posées sur le service API.
   `DOCUMENT_STORAGE=r2` reste le réglage de **lecture** de l'API Render ;
   l'envoi ne le consulte pas. Chaque commande est **idempotente**.

### Une fiche par épreuve du registre (`ingest_annales`, par défaut)

Le registre (`corpus/banques.py` : `BANQUES_EXTERNES`, dont le paquet
`corpus/banques_donnees/`, et `EPREUVES_X_2026`) décrit plus d'épreuves que R2 n'en
porte. Sans objet `annales/<slug>/…`, `copies/<slug>` ou `corriges/<slug>/…`,
`sync_catalog_from_r2` ne crée pas de fiche : une épreuve ajoutée au seul registre
n'apparaissait pas sur le site. `ingest_annales` (manifeste Maths A, puis
`catalog.fiches_registre` ; `--registre`, devenu le défaut, reste accepté sans effet) crée la
fiche manquante de chaque épreuve du registre. C'est le comportement **par défaut**, et non
une option du `buildCommand` : Render n'applique un `buildCommand` modifié dans
`render.yaml` qu'après resynchronisation du Blueprint (cause probable, en 2026-11, d'une prod
restée sur l'ancien `ingest_annales` sans option, sans aucune fiche du registre). Elle crée :

- **une par filière** : une épreuve commune `MP-MPI-PC-PSI` donne `…_mp_…`, `…_mpi_…`,
  `…_pc_…`, `…_psi_…` (même découpage que la synchro R2 et `ingest_catalog
  --fiches-par-filiere`, `catalog.filieres.identites_par_filiere`), jamais de fiche
  composite ; une identité source d'alias (`alias_identite`) n'est pas créée ;
- aux **libellés du registre** (« Centrale-Supélec », « Rédaction ») ;
- **sans** `sujet_url` / `rapport_url` en base, ni `has_sujet` / `has_rapport` : l'API les
  lit dans le registre (Garde-fous ci-dessous), y compris pour une épreuve « lien
  seulement » (ECRICOME), qui n'a aucun PDF ; `presence` reste nulle jusqu'à la synchro ;
- **idempotente** : une fiche déjà là (même slug, ou même identité en slug) n'est ni
  modifiée ni supprimée, ses corrigés non plus. Une lecture, puis des `INSERT` par lots
  de 500 (`bulk_create(ignore_conflicts=True)`) ; un second passage n'écrit rien. Ni
  réseau ni R2. `--dry-run` liste les fiches à créer.

Elle tourne **au build** de `bellecopie-api`, juste après `migrate` : la base est là, et
le `preDeployCommand` (`sync_catalog_from_r2`) qui suit rattache aux nouvelles fiches les
clés R2 éventuelles (même slug ou même identité) et aligne leur colonne `presence` (une
colonne nulle relirait le store à chaque requête). Créées après la synchro, elles
attendraient le déploiement suivant. La synchro **ne supprime pas** une fiche dont le
slug est au registre, même sans objet R2 ou après le retrait de ses clés (elle est
vidée, pas retirée) ; ce test passe avant `copies.exists()`, pour ne pas faire une
requête par fiche. Les URL du registre sont servies par un index construit une fois
(`corpus.urls._index_registre`), pas par un parcours du registre à chaque fiche.

Sur une base vide, avec le registre de master au 2026-11-13 : 17 fiches du manifeste et
1 244 du registre (1 245 attendues, Maths A 2026 en commun ; BCE 50, ECRICOME 20), soit 1 261 fiches.

## Garde-fous

- Aucun PDF en base. Le modèle `Document` (`BinaryField` + Markdown OCR, table
  `catalogue_document`) a été supprimé par `0004_suppression_document`. Les blobs
  éventuellement encore présents sont abandonnés à la migration ; les URL officielles
  restent sur `ExamContext` (ajoutées en `0003`).
- `ingest_documents` sans `--r2` n'écrit rien. `make pipeline` l'appelle encore
  pour ne pas casser les scripts.
  `ingest_documents --r2` envoie les blobs (même effet que
  `sync_docs_to_r2 --canonique`) et n'écrit toujours pas en base.
- Les drapeaux `has_sujet` / `has_rapport` reflètent la présence d'une URL dans le
  manifeste, pas un fichier stocké. L'API les calcule comme `sujet_url` / `rapport_url` :
  drapeau stocké, sinon URL stockée, sinon URL du registre (`corpus/banques.py`, lue à
  chaque requête). Une fiche dont les URL sont vides en base (créée par la sync R2) est
  donc déjà servie avec les URL officielles : **on ne remplit pas ces colonnes après coup**.
  Une URL stockée prime sur le registre et figerait une valeur qu'une correction ultérieure
  de `banques.py` ne mettrait plus à jour. `has_sujet_markdown`, `has_rapport_markdown`
  et les drapeaux PDF (`has_sujet_pdf`, `has_rapport_pdf`, `has_copie_markdown`,
  `has_copie_pdf`) reflètent le store (`annales/<slug>/…`, `copies/<slug>.*`).
  `has_corrige_brut` / `has_corrige_guide` reflètent la base (`GeneratedCopy.nature`) ;
  `has_corrige` vaut vrai pour l'un des deux ou pour une ancienne copie générée avec
  le rapport du jury. `nb_copies` ne compte que les copies d'origine.
- Le contenu de **démonstration** (`manage.py seed_demo`, fixtures versionnées) est
  semé au build Render : le catalogue n'est jamais vide, même avant la première
  vraie ingestion.

## Publication R2 depuis GitHub Actions (`publication-r2.yml`)

Sans poste ni accès à Postgres. **Corrigés** : la source est le dépôt public
`knoel99/corriges-concours` (`master`), plus aucune branche de données. Le workflow le récupère,
compile `.tex` et `.pdf` (`scripts/exporter`, incrémental, cache d'un run à l'autre), convertit au
format plat (`outils/depot-public/vers_publication.py`) et envoie. Il part après chaque fusion
sur le dépôt public (`repository_dispatch` « corriges-publies », si le secret
`PREPA_DISPATCH_TOKEN` y est posé), chaque nuit (sauté si le commit est déjà publié) ou à la
main : `gh workflow run publication-r2.yml -f type=corriges`. **Sujets LaTeX** : à la main,
depuis une branche de données, `-f type=sujets -f branche=<branche ou tag>`. Le code vient de
`master`. Les autres familles reçoivent des dossiers vides. À la main, `dry_run` vaut `true` par
défaut : le journal montre le plan et rien ne part ; relancer avec `-f dry_run=false` pour
l'envoi réel. En fin d'envoi, le workflow demande un déploiement de `bellecopie-api` (secret
`RENDER_DEPLOY_HOOK_API`, facultatif) pour que `sync_catalog_from_r2` relise R2. Une étape refuse tout contenu
qui porte encore une marque ou un nom de site (`bellecopie.export.sans_marque --verifier`).
Secrets lus dans `secrets.R2_*` (et `DOCUMENT_STORAGE`) ; s'ils manquent, le job échoue sans rien
afficher.

**Données archivées.** Les branches de données ne sont jamais mergées dans `master` : une fois
publiées, elles sont gardées en tag `archive/<branche>` puis supprimées. Les corrigés n'en passent
plus par là : leur dernière version en branche de données est
`archive/donnees/corrections-2026-11-12`, versée telle quelle dans le dépôt public. Un retour
arrière se fait désormais par `git revert` sur le dépôt public, puis publication.

`make pipeline-r2` envoie les blobs puis lance `sync_catalog_from_r2` sur le
`DATABASE_URL` exporté (Postgres de production). La commande aligne les fiches
(`annales/`, `copies/`), la colonne `presence`, puis le **Markdown des corrigés**
(`corriges/<slug>/{brut,guide}.md`). Quand l'ETag d'un objet diffère de
`meta["r2_etag"]` de la ligne, l'objet est relu, les liens de figures réécrits comme à
l'ingestion, et `GeneratedCopy.contenu` mis à jour (`catalog/sync_corriges.py`). Un passage
sans changement d'ETag ni de LastModified n'écrit rien. Le même ordre tourne au
déploiement de l'API (`preDeployCommand` de `bellecopie-api`), dans un process qui
se termine avant gunicorn. Il n'y a pas de cron, ni de fil dans le worker. La revue
(`analyse`) ne part pas sur R2 : seul `ingest_catalog` la met à jour. La commande signale
aussi les corrigés présents en base et absents du seau. `publication-r2.yml` n'a pas
la base : la présence est rattrapée par `make pipeline-r2` ou par le déploiement suivant.

**Corrigés publiés sur R2 sans ligne en base.** `ingest_catalog` ne tourne que depuis le
poste qui a la base de prod ; `publication-r2.yml` publie sans la base. Un corrigé publié par
ce chemin (ex. les 8 corrigés de langues du 2026-11-12) n'a donc pas de ligne `GeneratedCopy`,
et le rafraîchissement par ETag n'a rien à mettre à jour. `sync_catalog_from_r2` **crée** alors
les lignes `corrige_brut` / `corrige_guide` de chaque clé `corriges/<slug>/{brut,guide}.md`
qui n'en a pas (`creer_corriges_absents`, `catalog/sync_corriges.py`) :

- `<slug>` est le slug source. Une épreuve commune (`ccinp_mp-mpi-pc-psi-tpc-tsi_anglais_2026`)
  est rattachée à **chaque fiche par filière** (`ccinp_mp_…` … `ccinp_tsi_…`), comme
  `ingest_catalog --fiches-par-filiere` ; aucune fiche composite n'est créée. Une fiche qui
  manque est créée comme dans `sync_r2` : libellés du registre (`catalog/libelles_registre.py`),
  sinon segments de la clé, alias X/X-ENS appliqués, URL officielles du manifeste ;
- contenu relu sur R2, figures réécrites par `reecrire_figures` sous le slug source ;
- `meta` : `epreuve` (libellés dont le slug recalculé redonne la clé, d'où un
  rafraîchissement par ETag normal ensuite), `slug`, `slug_source`, `r2_etag`,
  `figures: []`, `modele`, `origine: "sync_catalog_from_r2"`.

R2 ne porte ni la méta ni la revue. Valeurs par défaut (`VALEURS_PAR_DEFAUT`) :
`provider = "claude-code"` (le défaut d'`ingest_catalog`, et le provider de tous les corrigés
publiés), `model` vide, `avec_rapport_jury` faux, `cout_usd` nul, **`analyse` vide** (pas de
revue). Comme le provider est le même, un `ingest_catalog` ultérieur depuis le poste met à jour
ces lignes (méta complète, revue) au lieu d'en ajouter. Une fiche qui a déjà une ligne de cette
nature, quel que soit son provider, n'est pas touchée : la création est idempotente. Elle tourne
aussi quand l'empreinte de l'inventaire n'a pas changé (passage rapide), sans relire R2.
`--dry-run` liste « créer la fiche … » / « créer le corrigé … » sans rien lire ni écrire.

### Copies IA déjà publiées (`nettoyage-marque-r2.yml`)

`gh workflow run nettoyage-marque-r2.yml -f branche=archive/donnees/corriges-sans-marque` lance
`manage.py nettoyer_marque_r2` sur `copies/` : les objets texte qui portent la marque sont
nettoyés, les PDF marqués remplacés par les PDF recompilés de la branche
(`data/generated/copies/copie_<slug>_<variante>_latex.{pdf,meta.json}`). Chaque original
modifié est d'abord copié sous `sauvegarde/2026-11-09/<clé>`. `dry_run=true` par défaut.

### Sujets transcrits en LaTeX

`sync_docs_to_r2 --canonique --sujets-latex-dir <dossier>` envoie `<slug>/sujet.tex` vers
`annales/<slug>/sujet.tex` et `<slug>/sujet.pdf` vers `annales/<slug>/sujet-latex.pdf` (jamais
sur `sujet.pdf` : le PDF officiel reste le document affiché), aussi sous le slug de chaque fiche
par filière pour une épreuve commune. Figures et préambule restent hors R2. Le catalogue lit la
présence dans l'inventaire du store (`has_sujet_tex`) et l'onglet Sujet affiche alors un lien
« Source LaTeX ». Publication : `publication-r2.yml` avec `type=sujets`.

## Publication ciblée des annales officielles

Le mode manuel `type=annales` du workflow `publication-r2.yml` lit uniquement le manifeste
`data/generated/lots/annales.json` d'une branche ou d'un tag de données ; le code exécuté
vient de `master`. Le manifeste est une liste non vide d'objets portant exactement
`slug`, `role` (`sujet` ou `rapport`), `url`, `sha256` et `pages`. L'URL doit être celle du
rôle dans le registre du code. Chaque PDF est contrôlé par empreinte et nombre de pages,
puis le dry-run doit contenir exactement les clés canoniques attendues, sans fichier ignoré.

```bash
gh workflow run publication-r2.yml -R knoel99/prepa \
  -f type=annales -f branche=donnees/lot-annales
gh workflow run publication-r2.yml -R knoel99/prepa \
  -f type=annales -f branche=donnees/lot-annales -f dry_run=false
```

Le premier lancement prépare le plan sans envoi. Le lot refuse les banques en lien seul,
Geipi Polytech, Concours général et ECRICOME, les archives ZIP et les sources HTML ; aucun
PDF n'est fabriqué pour ces dernières. Les rapports administratifs et attendus pré-examen
ne doivent pas être inscrits comme rapports pédagogiques pour satisfaire ce contrat.
Ce mode ne publie pas les corrigés et n'accède pas à Postgres.
