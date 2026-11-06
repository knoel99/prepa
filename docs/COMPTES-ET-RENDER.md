# Comptes utilisateurs & architecture Render

## V1 retenue (issue #44) — c'est ce qui est implémenté

Une base Postgres (`bellecopie-db`, plan Basic déjà en place), deux schémas, deux
rôles. Django est la source de vérité des comptes. Next est un BFF : le navigateur
ne parle qu'à l'origine du front, et ne stocke pas les JWT.

Le reste de ce document (allauth, Redis, worker, Stripe, dépôt de copies,
e-mail académique) est un **horizon**. Il n'est pas la V1.

### Schémas et rôles

Appliqués par la migration `comptes.0001` (Postgres seulement ; SQLite no-op) et
rejouables avec `python manage.py configurer_roles_db` :

| Rôle | search_path | Droits |
|---|---|---|
| `bellecopie_runtime` | `auth, catalogue, public` | `USAGE` + `SELECT/INSERT/UPDATE/DELETE` sur `auth` et `catalogue`. Pas superuser, pas `CREATE`, pas `BYPASSRLS`. |
| `bellecopie_lecture` | `catalogue` | `USAGE` + `SELECT` sur `catalogue` seulement. Aucun droit sur `auth`. |

`public` n'est pas devant `auth`. Pas de RLS en V1. Next ne se connecte pas à
Postgres. Les migrations restent sur le **propriétaire** déjà provisionné par
Render (il a `CREATE`). Gunicorn ne doit pas être superuser : au démarrage,
`BELLECOPIE_DB_RUNTIME=1` bascule sur `DATABASE_URL_RUNTIME` si cette variable est
posée dans le dashboard (jamais dans le dépôt). Tant qu'elle est absente, le
process garde `DATABASE_URL` pour ne pas couper le site.

Mots de passe des rôles, sur la machine qui a l'URL **propriétaire** :

```bash
export DATABASE_URL='postgres://…'   # propriétaire, URL externe
export BELLECOPIE_ROLE_RUNTIME_PASSWORD='…'
export BELLECOPIE_ROLE_LECTURE_PASSWORD='…'
cd apps/api && python manage.py configurer_roles_db
```

Puis, dans le dashboard du service `bellecopie-web`, poser `DATABASE_URL_RUNTIME`
(URL interne du rôle `bellecopie_runtime`). Le build continue de migrer avec le
propriétaire.

### Comment on se connecte

1. Page `/compte` (même origine que le site). Inscription : e-mail, mot de passe,
   case « 15 ans et mention lue ». La mention (finalité, base contrat, données
   minimales, Render / DPF, durée, droits, cookie dispensé de consentement) est
   sur la page, avant le formulaire.
2. Server Action Next → `POST` Django **interne** `/api/auth/inscription/` puis
   `/api/auth/jeton/` (`API_ORIGIN` = hostport privé Render, préfixé `http://`).
   Hors `DEBUG`, ces vues répondent 403 si `X-Forwarded-For` est présent **sans**
   `X-Bellecopie-Front` valide : le proxy public ne peut pas obtenir de JWT. Le
   BFF pose le secret (comme pour le catalogue) pour couvrir un hairpin si
   `API_ORIGIN` pointe encore l'URL publique. Le proxy Next `/api/auth/*` répond 404.
3. Django (`djangorestframework-simplejwt`) renvoie un access (5 min) et un
   refresh (1 jour). Claims : `user_id` et `role` (`etudiant`). Pas d'e-mail, pas
   de mot de passe. Rotation et blacklist sont actives.
4. Next scelle `{id, role, access, refresh}` dans un cookie `bellecopie_session`
   (`HttpOnly`, `Secure` en production, `SameSite=Lax`, `Path=/`, JWE `jose`).
   L'interface ne lit que `id` et `role`. Le refresh est dans le sceau pour
   pouvoir le révoquer sans store de session (pas de Redis, pas de deuxième base).
5. Déconnexion : `POST /api/auth/jeton/revoquer/` (blacklist du refresh) **et**
   effacement du cookie. Un refresh déjà révoqué reste un 204.
6. Compte connecté : export JSON (`GET /compte/export` → `/api/auth/export/`) et
   suppression immédiate (`DELETE /api/auth/compte/` avec le mot de passe), qui
   blacklist les jetons encore en cours.

Le catalogue `/api/catalog/` exige l'en-tête `X-Bellecopie-Front`
(`BELLECOPIE_FRONT_SECRET`, la même valeur sur l'API et le front). `/api/auth/`
l'exige seulement si `X-Forwarded-For` est présent (hairpin / URL publique) ;
sur le réseau privé sans cet en-tête, le secret reste optionnel.

### Hors périmètre V1

OAuth, magic link, vérification d'e-mail, dépôt ou notation de copies, rôles
correcteur / Premium / Stripe, bannière cookies, RLS, deuxième base, SEO /
`llms.txt`, cron de purge (la durée de deux ans est écrite dans la mention ;
l'avertissement par e-mail attend un canal HTTPS, le SMTP Free étant bloqué).

---

# Horizon (non implémenté)

# Comptes utilisateurs & architecture Render

Extension du handoff : comment implémenter la gestion des comptes (étudiant /
correcteur, vérification par email académique, Premium) **sur l'infrastructure
Render existante** (`render.yaml` : `bellecopie-api` Django + `bellecopie-front`
Next.js + `bellecopie-db` Postgres, région Frankfurt — bon choix RGPD, à garder).

## Le design de référence

Page **Compte** dans `design/La Belle Copie v4.dc.html` (Tweaks → startPage →
« compte ») : onglets Connexion / Inscription, choix du rôle (Étudiant « je dépose
mes copies » / Correcteur « je corrige, rémunéré à la copie »), champ email avec
**détection en direct de l'email académique** (badge vert « ✓ email académique
détecté — statut vérifié après confirmation »), panneau droit « ce que le compte
débloque » (gratuit / Premium ✦ / statut vérifié). Lecture = toujours sans compte.

## Principes produit (rappel)

- **Lire ne demande jamais de compte.** Le compte ouvre l'écriture : fils, dépôt de
  copies, progression. Premium ouvre l'interaction IA + 1 relecture humaine/mois.
- **Deux rôles** : `etudiant` | `correcteur`. Chacun peut être **vérifié** si
  l'email appartient à un domaine académique (`ac-*.fr`, `education.gouv.fr`,
  `univ-*.fr`, `etu.*`, `*.edu`, `ens.psl.eu`, `polytechnique.edu` — liste à
  maintenir en table, pas en dur).
- Un correcteur vérifié **choisit** d'afficher son établissement (champ optionnel,
  jamais déduit automatiquement de l'email — c'est un choix explicite).

## Architecture cible sur Render

```
bellecopie-front (Next.js SSR)  ← navigateur (cookies de session)
        │ proxy /api (API_ORIGIN interne — existant)
bellecopie-api (Django + gunicorn)
        │                    ├── bellecopie-db (Postgres — users, rôles, copies, fils, abonnements)
        │                    ├── bellecopie-kv (Render Key Value — sessions, rate-limit, cache)   [nouveau]
bellecopie-worker (background worker Django-RQ)                                                    [nouveau]
        └── corrections IA, envoi d'emails, génération — hors requête HTTP
cron jobs Render : ingestion hebdo du corpus, relances, nettoyage tokens          [nouveau]
```

Ce que Render fournit (et qu'on utilise) :
- **Postgres managé** (existant) — ajouter les tables comptes ; passer du plan
  `basic-256mb` à un plan avec sauvegardes point-in-time avant l'ouverture des comptes.
- **Key Value (Redis managé)** — backend de sessions Django + file Django-RQ +
  rate-limiting (tentatives de connexion). Plan free/starter suffit au début.
- **Background workers** — un service `type: worker` qui exécute Django-RQ : la
  correction IA d'une copie (30–120 s) ne doit jamais bloquer gunicorn.
- **Cron jobs** — `bellecopie corpus`/`make pipeline` planifiés (ingestion), purge
  des tokens de vérification expirés.
- **Env groups** — regrouper les secrets partagés web/worker (clés LLM, Stripe,
  Resend, `DJANGO_SECRET_KEY`).
- **Autoscaling & health checks** — déjà en place ; garder `/healthz`.
- Ce que Render **ne fournit pas** : envoi d'emails (prendre **Resend** ou Brevo —
  domaine vérifié, DKIM), paiement (**Stripe** Checkout + webhooks), stockage objet
  pour les copies uploadées (**Cloudflare R2** ou S3 eu-central — Render n'a pas de
  stockage objet ; le disque persistant Render est mono-service, insuffisant ici).

## Implémentation Django (bellecopie-api)

1. **Auth** : `django-allauth` (email + mot de passe, vérification obligatoire à
   l'inscription). Sessions cookies (`SESSION_ENGINE` → cache Redis), `HttpOnly`,
   `Secure`, `SameSite=Lax`. Le front Next lit l'état de session via un endpoint
   `/api/me` proxifié (SSR) — pas de JWT nécessaire, même origine via le proxy.
2. **Modèle** :
   - `Profile(user, role: etudiant|correcteur, verifie: bool, etablissement: str?, etablissement_affiche: bool)`
   - `DomaineAcademique(pattern)` — la même regex que le design, en données.
   - `Abonnement(user, statut, stripe_customer_id, stripe_subscription_id)`
   - `CopieDeposee(user, epreuve, fichier_url, note_ia, rapport_json, statut)`
   - `Commentaire(user, epreuve, ancre_question, contenu, parent)` — les fils.
     Réalisé par `DiscussionThread` : `ancre_question` (optionnel, vide si le fil
     porte sur l'épreuve) est l'id stable du titre (`h2`, `h3` ou `h4`) produit
     par le rendu de la copie. `blocs` (optionnel) est la sélection visée par
     une question étudiante : ids `data-bloc` (`l12`, `l13-17`), ordre du
     document, séparés par un espace. Les messages du fil sont le `contenu` ;
     le fil est le `parent`.
   - `ModificationHumaine(user, epreuve, blocs, contenu)` — mode humain
     (issue #86). Mêmes ids de blocs, nouveau texte rédigé par la personne.
     Table `discussion_modification`. Elle ne remplit pas `blocs` ni
     `ancre_question` d'un fil, et ne réécrit pas le Markdown source.
   - `RedactionIa(user, epreuve, blocs, messages, contenu)` — mode IA écrit
     (issue #87). Chat sur les mêmes ids : la personne demande par écrit,
     l'IA répond par un message, ou la personne dépose son texte.
     Tables `discussion_redaction_ia` et `discussion_redaction_message`.
     Pas de fil, pas de badge public, pas de réécriture du Markdown source.
3. **Vérification académique** : à la confirmation d'email, si le domaine matche →
   `verifie=True`. Re-vérification si changement d'email. Badge « ✓ vérifié »
   uniquement sur cette base.
4. **Abonnement** : Stripe Checkout (mode subscription) + webhook signé
   (`checkout.session.completed`, `invoice.paid`, `customer.subscription.updated`,
   `customer.subscription.deleted`) → forfait du compte (`gratuit`, `pro`, `max`,
   `ultra`). Ces deux codes remplacent `max5` / `max20` (2026-11, migration
   `comptes.0007`) : les anciens codes reçus dans les métadonnées Stripe sont convertis, et
   `STRIPE_PRICE_MAX5` / `STRIPE_PRICE_MAX20` (comme `BELLECOPIE_OPENROUTER_MODELE_MAX5/MAX20`)
   restent lus en repli si les nouveaux noms sont vides. `STRIPE_MODE=test` par défaut ; `live` exige une clé, des prix et un
   webhook live. Le portail client sert à changer ou résilier.
   `comptes.accroche_openrouter` est le point d'accroche de #237 (clé OpenRouter),
   non implémenté. La correction approfondie = paiement one-shot Stripe, versé au
   correcteur (Stripe Connect à terme).
5. **CSRF** : le front SSR passe le cookie ; garder le middleware Django standard.
6. **RGPD** : région Frankfurt déjà bonne ; ajouter export + suppression de compte
   (le design l'annonce : « suppression du compte et des données en un clic »).

## Modifications render.yaml (delta)

```yaml
services:
  # … bellecopie-api : ajouter envVars REDIS_URL (fromService bellecopie-kv),
  #   RESEND_API_KEY / STRIPE_* / R2_* via env group « bellecopie-secrets »

  - type: keyvalue
    name: bellecopie-kv
    region: frankfurt
    plan: starter
    ipAllowList: []          # accès interne uniquement

  - type: worker
    name: bellecopie-worker
    runtime: python
    region: frankfurt
    plan: starter
    buildCommand: "pip install -e '.[web]'"
    startCommand: "cd apps/api && python manage.py rqworker default"
    envVars: [...mêmes DATABASE_URL / REDIS_URL / clés LLM...]

  - type: cron
    name: bellecopie-ingestion
    runtime: python
    region: frankfurt
    schedule: "0 4 * * 1"    # lundi 4h — ingestion corpus
    buildCommand: "pip install -e '.[web]'"
    startCommand: "cd apps/api && python manage.py ingest_corpus"
```

## Front Next.js (bellecopie-front)

- Route `/compte` : recréer la page du design (onglets, rôle, détection email —
  la regex du prototype est dans `La Belle Copie v4.dc.html`, classe `Component`,
  const `emailAcad`). Server Actions ou POST vers `/api/auth/...` proxifié.
- NavBar : « Se connecter » (ghost) quand déconnecté ; avatar/initiale + menu quand
  connecté (le design montre l'état déconnecté).
- Gating : boutons « ✦ Expliquer à partir du cours », dépôt de copie, réponse dans
  un fil → redirigent vers `/compte` si anonyme, vers Stripe Checkout si non-Premium.

## Ordre de livraison conseillé

1. Key Value + allauth + page /compte (comptes gratuits, fils en écriture).
2. Vérification académique + badges ✓ (table des domaines).
3. Worker + upload copies (R2) + correction IA en file.
4. Stripe (Premium, puis correction approfondie).
