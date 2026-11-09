# apps/api — API de consultation de Sujets et corrigés.ai (Django)

Surcouche web du moteur `bellecopie`. Le catalogue est en lecture, réservé au
serveur Next (`X-Bellecopie-Front` / `BELLECOPIE_FRONT_SECRET`).
Le moteur (sous `src/bellecopie/`) génère les copies IA hors-ligne ; une pipeline
d'ingestion indépendante pousse documents et copies en base ; cette API les **sert**.
Les comptes V1 (`/api/auth/`, mot de passe, SimpleJWT) sont appelés par le BFF Next,
pas par le navigateur. L'abonnement Stripe suit STRIPE_MODE (voir plus bas).
Le dépôt d'une copie (voie IA) est noté par un placeholder local,
remplaçable par `NOTATEUR_DEPOT` — pas d'appel modèle
par défaut.

## Architecture

```
apps/api/
├── config/        projet Django : settings, urls, wsgi
├── catalog/       épreuves (ExamContext), copies IA (GeneratedCopy),
│                  API REST lecture seule
├── comptes/       inscription, jetons, export, suppression, schémas Postgres
├── discussions/   fils et messages par épreuve (lecture publique, écriture par compte)
└── depots/        copie déposée par un compte, notation indicative (schéma auth)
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
  Les POST qui appellent le rédacteur ont le leur : `API_THROTTLE_REDACTION_IA`
  (défaut `5/min`). Un dépôt de contenu seul reste au plafond de discussion.
- **`depots`** — `Depot` (table `auth_depot`, schéma Postgres `auth` : le rôle
  lecture du catalogue ne voit pas le texte). Routes `/api/catalog/depots/`
  (secret du front + jeton) : `GET|POST` la liste du compte, `GET <id>/` le
  détail. Markdown collé ou fichier `.md` / `.txt` / `.pdf` (texte via `pypdf`,
  pas d'OCR). Voie `ia` seulement ; `expert` répond 400 (« bientôt »). Statuts
  `en_file` → `en_cours` → `note` ou `echec`. `DEPOT_PLANIFICATION=inline`
  (défaut) note dans la requête avec le placeholder de `depots.notation`
  (barème 6+1, score recalculé, `note_jury` et fidélité vides). `file` laisse
  la ligne en attente : `python manage.py noter_depots` (`--relancer`,
  `--debloquer`). Accroche d'un vrai juge : `settings.NOTATEUR_DEPOT` ou
  `BELLECOPIE_NOTATEUR_DEPOT=module.fonction` — callable
  `(contenu, *, epreuve_slug) -> dict`, forme décrite dans `depots/notation.py`.
  Un modèle lent doit rester en `file` (gunicorn, 60 s). Plafond :
  `API_THROTTLE_DEPOT` (défaut `10/min`). `Cache-Control: no-store`.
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
s'ajoutent par la pipeline hors-ligne. Ce dépôt n'effectue pas ce déploiement.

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

## Abonnement Stripe

Checkout, webhook et portail client. Aucune clé dans le dépôt. `STRIPE_MODE`
vaut `test` par défaut : `sk_live_` empêche alors le démarrage. `STRIPE_MODE=live`
accepte `sk_live_` et refuse `sk_test_`. Le mode est journalisé au démarrage,
jamais la clé. Variables : `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`,
`STRIPE_PRICE_PRO`, `STRIPE_PRICE_MAX`, `STRIPE_PRICE_ULTRA`. Sans ce jeu, le
paiement reste fermé. En live, les prix et le secret de webhook sont ceux du
tableau de bord live, pas ceux de test. Au premier appel qui demande si le
paiement est ouvert (tarifs ou checkout), chaque `STRIPE_PRICE_*` est lu en
HTTP (`GET /v1/prices`, sans le SDK) et son `livemode` est comparé au mode.
Un prix introuvable ou d'un autre mode laisse les boutons « Bientôt disponible »
et un journal d'erreur nomme la variable, jamais la clé. Seul un succès est
gardé dans le processus ; un échec est retenté au plus une fois par minute.
Un événement d'un autre mode est ignoré.

Le SDK `stripe` n'est importé que dans `comptes/stripe_vues.py` (`_sdk`), au
premier checkout, portail ou webhook. Le reste du process ne le charge pas.

- `GET /api/stripe/disponibilite/` — `{actif: true|false}`, sans secret.
- `POST /api/stripe/webhook/` — signature Stripe, corps brut. Public (Stripe
  n'a pas le secret du front). Signature invalide : 400. Événement `livemode`
  ignoré. Crée, renouvelle, change ou résilie le forfait (`gratuit`, `pro`,
  `max`, `ultra`) sur `auth_abonnement`.
- `GET /api/auth/abonnement/`, `POST …/checkout/`, `POST …/portail/` — BFF, jeton.

`comptes/accroche_openrouter.py` est appelé à la confirmation d'un paiement
(création, renouvellement, changement). Il ne fait rien : l'issue #237 y créera
la clé OpenRouter de l'abonné. Le verrouillage des fonctions réservées n'est
pas fait ici ; `est_abonne` lit seulement le statut.

Essai local, aucun paiement réel : `stripe listen --forward-to localhost:8000/api/stripe/webhook/`
puis la clé `whsec_…` affichée dans `STRIPE_WEBHOOK_SECRET`. Carte `4242…`.

Pour reproduire la prod, exporter `DATABASE_URL` (Postgres) et `DJANGO_DEBUG=false`.
Tests : `python manage.py test` (SQLite, hors-ligne, aucun réseau).
