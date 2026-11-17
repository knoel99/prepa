# apps/api — API de consultation de Sujets et corrigés.ai (Django)

Surcouche web du moteur `bellecopie`. Le catalogue est en lecture, réservé au
serveur Next (`X-Bellecopie-Front` / `BELLECOPIE_FRONT_SECRET`).
Le moteur (sous `src/bellecopie/`) génère les copies IA hors-ligne ; une pipeline
d'ingestion indépendante pousse documents et copies en base ; cette API les **sert**.
Les comptes V1 (`/api/auth/`, mot de passe, SimpleJWT) sont appelés par le BFF Next,
pas par le navigateur. Le site est gratuit : pas d'abonnement, pas d'IA
intégrée (aucun appel modèle depuis l'API).

## Architecture

```
apps/api/
├── config/        projet Django : settings, urls, wsgi
├── catalog/       épreuves (ExamContext), copies IA (GeneratedCopy),
│                  API REST lecture seule
├── comptes/       inscription, jetons, export, suppression, schémas Postgres
└── discussions/   fils et messages par épreuve (lecture publique, écriture par compte)
```

`depots/`, `entrainement/` et `ia_gratuite/` ne contiennent plus que `apps.py` et
`migrations/` : leur dernière migration supprime leurs tables (fonctions retirées).
À retirer d'`INSTALLED_APPS` après déploiement de la migration de suppression.

- **`catalog`** — deux modèles. `ExamContext` = une épreuve (concours × filière ×
  matière × année), identifiée par le `slug` canonique du moteur
  (`bellecopie.corpus.index.slug`). `GeneratedCopy` = une copie Markdown rattachée à une
  épreuve ; `avec_rapport_jury=True` ⇒ c'est un *corrigé* (doctrine « deux termes » du
  CLAUDE.md racine). Sujet et rapport : URL officielles `sujet_url` / `rapport_url`
  (pas de PDF réhébergé). Le modèle `Document` (PDF `BinaryField`) a été retiré
  (migration `0004`). Les fichiers hors base (PDF, Markdown) se lisent par clé via
  `GET /api/catalog/documents/<clé>` — disque en dev, Cloudflare R2 en prod
  ([`../../docs/LOCAL-DOCS-R2.md`](../../docs/LOCAL-DOCS-R2.md)).
- **API** sous `/api/catalog/` (DRF) : liste paginée annotée (aucun N+1) des épreuves
  ingérées (Maths A comme les autres banques, et le semis Démo), recherche `?q=`,
  filtres `concours` / `filiere` / `matiere` / `annee`, filtre `?corrige=1`, détail avec
  copies publiées. `sujet` et `rapport` redirigent vers l'URL officielle stockée en base
  (repli manifeste). Le Markdown sujet/rapport n'est pas réhébergé (404). `Cache-Control`
  public sur les GET réussis, avec `Vary: X-Bellecopie-Front`. Sans l'en-tête, 403.
- **`discussions`** — `DiscussionThread` (table `discussion_thread`) et
  `DiscussionMessage` (`discussion_message`), schéma Postgres `catalogue`. Un fil
  vise une épreuve par `epreuve_slug` (slug canonique, vérifié à la création).
  Routes sous `/api/catalog/discussions/`, donc derrière le secret du front :
  `GET|POST epreuves/<slug>/` (fils, le plus actif d'abord ; création avec le premier
  message), `GET|DELETE fils/<id>/`, `GET|POST fils/<id>/messages/`,
  `DELETE|PATCH messages/<id>/`, `GET messages/signales/`, `GET compteurs/`
  (`{slug: nombre de fils visibles}`, colonne de l'accueil). Lecture sans compte ;
  écriture avec le jeton d'accès du compte (`Authorization: Bearer`, posé par le BFF).
  DELETE = soft-delete par l'auteur ou le staff ; `signale` lu et écrit par le staff
  seulement (`is_staff`), jamais exposé au public. `Cache-Control: no-store`.
  Plafond d'écriture par compte : `API_THROTTLE_DISCUSSION` (défaut `20/min`).
- **`config`** — settings 12-factor (variables d'env, repli SQLite en dev,
  `DJANGO_SECRET_KEY` obligatoire hors DEBUG, throttling anonyme) ; `/healthz` pour la
  sonde Render (200 seulement si Postgres répond à `SELECT 1`, sinon 503).

## Pipeline d'alimentation (indépendante du site)

```bash
python manage.py ingest_documents          # n'écrit rien (compatibilité)
python manage.py ingest_documents --r2      # corpus local → R2 (clés canoniques)
python manage.py sync_docs_to_r2 --canonique
python manage.py ingest_catalog             # copies générées   → GeneratedCopy
python manage.py ingest_annales             # manifeste Maths A → ExamContext
python manage.py ingest_annales --dir … --dry-run   # dossiers locaux, n'écrit rien
python manage.py seed_demo                  # contenu de démonstration versionné (idempotent)
```

Flux complet : [`../../docs/PIPELINE.md`](../../docs/PIPELINE.md).
Relevé de couverture : [`../../docs/COUVERTURE-V1.md`](../../docs/COUVERTURE-V1.md).
Déploiement Render (web + Postgres, région Frankfurt) : `../../render.yaml` —
le build lance `migrate` puis `ingest_annales` (catalogue V1). Les corrigés
sont publiés hors ligne depuis le dépôt public, puis synchronisés depuis R2
par la commande de pré-déploiement de l'API (voir ci-dessous).

## Lecture locale (corpus V1)

Depuis la **racine du dépôt**, avec le venv actif (`make setup` une fois) :

```bash
cd apps/api
python manage.py migrate
python manage.py ingest_annales          # Maths A 2010–2026, URL du manifeste, aucun téléchargement
# Dossiers locaux (dry-run, n'écrit rien) : python manage.py ingest_annales --dir ../../data/sources/annales --dry-run
python manage.py couverture_v1           # relevé sujet / rapport / PDF / corrigés
python manage.py runserver 127.0.0.1:8000
```

Puis :

```bash
curl -s http://127.0.0.1:8000/healthz
curl -s -H "X-Bellecopie-Front: $BELLECOPIE_FRONT_SECRET" \
  'http://127.0.0.1:8000/api/catalog/epreuves/?matiere=Maths%20A' | head
curl -s -H "X-Bellecopie-Front: $BELLECOPIE_FRONT_SECRET" \
  http://127.0.0.1:8000/api/catalog/epreuves/x-ens_mp_maths-a_2022/
curl -sI -H "X-Bellecopie-Front: $BELLECOPIE_FRONT_SECRET" \
  http://127.0.0.1:8000/api/catalog/epreuves/x-ens_mp_maths-a_2022/sujet
curl -s -H "X-Bellecopie-Front: $BELLECOPIE_FRONT_SECRET" \
  'http://127.0.0.1:8000/api/catalog/epreuves/?corrige=1'
```

La liste, le détail et les redirections renvoient les épreuves en base (manifeste,
dossiers ingérés avec `--dir`, semis Démo). Les query params restent les filtres.
Le corps d'un corrigé est le champ `copies[].contenu` (Markdown) une fois
`ingest_catalog` passé sur `data/generated/copies/`. Sujet et rapport : en-tête
`Location` vers la banque, pas de PDF en base. Postgres en local est optionnel :
SQLite suffit (`DATABASE_URL` absent).

`make dev` enchaîne migrate, `ingest_annales` (manifeste, sans `--dir`) et le semis
de démo, puis l'API :8000 et le front :3000. Le semis « Démo » reste lisible.

Pour reproduire la prod, exporter `DATABASE_URL` (Postgres) et `DJANGO_DEBUG=false`.
Tests : `python manage.py test` (SQLite, hors-ligne, aucun réseau).

## Publication des corrigés et rafraîchissement du catalogue

L’API lit le catalogue en base ; l’envoi de Markdown sur R2 ne suffit pas, à lui seul,
à créer immédiatement les lignes de corrigés qu’elle sert.

Le workflow `publication-r2.yml` récupère le dépôt public, compile les documents et les
verse sur R2. Il appelle ensuite le hook `RENDER_DEPLOY_HOOK_API` s’il est configuré.
Sans ce secret, le workflow réussit mais signale que la lecture attend le prochain
déploiement de `bellecopie-api` : il faut distinguer la réussite du transfert et
l’apparition des nouveaux corrigés sur les fiches.

Au déploiement, `render.yaml` exécute `sync_catalog_from_r2` avant le démarrage des
workers. Cette commande crée les corrigés absents et rafraîchit les contenus modifiés
par leur ETag. Un déploiement normal de l’API réconcilie donc le catalogue avec R2.
Le filtre de construction de ce service comprend `apps/api/**` et `src/**` ; une
modification des seules pages du site ou de la documentation générale ne le déclenche pas.

Après publication, contrôler une fiche réelle : présence du corrigé brut et guidé,
contenu attendu, liens PDF et absence d’erreur de rendu. Un workflow vert ne remplace
pas cette vérification. La configuration du hook demeure le moyen prévu pour rendre
la chaîne automatique à chaque publication du dépôt public.

Les douze extraits INSP 2025/2026 et agrégation de mathématiques 2025 disposent d’un
envoi séparé : `gh workflow run publication-r2.yml -f type=rapports -f dry_run=false`.
Ce mode télécharge les trois rapports officiels complets, applique les découpages du
corpus et refuse tout plan différent des douze clés hiérarchiques
`annales/<concours>/<filière>/<matière>/<année>/rapport.pdf` attendues. Il utilise les secrets R2 de GitHub, sans `prod.env` ni accès à la base.
Le mode `type=corriges` conserve son périmètre : il ne transfère aucun rapport.

Voir aussi [PIPELINE.md](../../docs/PIPELINE.md) et [DEPOT-PUBLIC.md](../../docs/DEPOT-PUBLIC.md).

Les anciens PDF d’annales restent lisibles pendant la migration des clés. La
route privilégie la clé demandée ; si elle manque, elle peut rediriger vers la
clé équivalente existante, plate ou hiérarchique. Les paramètres sont conservés,
et un document absent aux deux adresses reste en 404. Le nouveau repli de la clé
hiérarchique vers la clé plate est limité aux PDF d’annales ; le repli inverse
conserve son comportement existant. Aucun objet n’est déplacé. Les six derniers sujets ENM 2025 ont
ainsi été retrouvés dans les anciennes clés publiques du stockage.

### Sources officielles HTML et lots d’annales

L’existence d’un sujet ne se déduit pas de celle d’un PDF. Les questions contemporaines
IEP 2024–2026 sont des énoncés officiels HTML, déclarés explicitement dans le registre
avec `sujet_format="html"`. La fabrique conserve l’original, une extraction fidèle de
tous les choix et sa provenance ; elle ne fabrique pas de PDF officiel. L’onglet Prompt
désigne la page HTML et demande son texte complet. L’onglet Sujet conserve le lien
officiel ; l’absence de PDF n’empêche pas les corrigés brut et guidé d’être publiés.

Les annales PDF d’un lot borné ont un mode manuel distinct :
`publication-r2.yml`, `type=annales`, avec une branche ou un tag de données contenant
`data/generated/lots/annales.json`. Le code exécuté vient de master. Le préparateur
résout chaque slug dans le registre, exige l’URL du bon rôle, puis contrôle SHA-256,
pages et liste exacte des clés canoniques du dry-run avant tout envoi. Les banques en
lien seul et les sources HTML sont exclues de ce transfert PDF. Ce mode n’ingère rien
en base : la lecture du nouvel inventaire reste celle du déploiement décrit ci-dessus.

Pour les sujets au choix, les deux modèles de dissertation ne correspondent qu’à une
épreuve. Les repères réels restent visibles, notamment A/B pour IEP 2018. Un rapport
administratif Parcoursup ou des attendus pré-examen ne doivent pas devenir un rapport
pédagogique par leur simple nom de fichier ; ils ne justifient pas le niveau jury.
