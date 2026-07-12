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
3. **Vérification académique** : à la confirmation d'email, si le domaine matche →
   `verifie=True`. Re-vérification si changement d'email. Badge « ✓ vérifié »
   uniquement sur cette base.
4. **Premium** : Stripe Checkout (abonnement) + webhook `checkout.session.completed`
   / `customer.subscription.*` → `Abonnement.statut`. La correction approfondie =
   paiement one-shot Stripe, versé au correcteur (Stripe Connect à terme).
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
