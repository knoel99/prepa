# apps/web — interface web prepa

Application Next.js (App Router) consommant l'API Django du SaaS.

## Prérequis

- API Django sur le port 8000 (`cd apps/api && python manage.py runserver`)
- Catalogue ingéré : `python manage.py ingest_catalogue`

## Développement local

```bash
cd apps/web
cp .env.local.example .env.local
npm install
npm run dev
```

Ouvrir [http://localhost:3000](http://localhost:3000). Les requêtes `/api/*` sont
proxifiées vers `API_ORIGIN` (défaut `http://127.0.0.1:8000`).

## Pages

| Route | Accès | Rôle |
|-------|-------|------|
| `/` | Public | Accueil |
| `/epreuves` | Public | Catalogue filtrable (SSR) |
| `/epreuves/[slug]` | Public | Copie IA / corrigé (Markdown + KaTeX) |
| `/tarifs` | Public | Offres et Checkout Stripe |
| `/inscription`, `/connexion` | Public | Auth session + CSRF |
| `/compte` | Connecté | Profil, jetons, abonnement |
| `/tuteur`, `/tuteur/[id]` | Connecté | Chat SSE avec le tuteur IA |

## Production

Déployer Next (Vercel ou Render) avec :

```
API_ORIGIN=https://prepa-web.onrender.com
```

Configurer sur Django :

```
DJANGO_CSRF_TRUSTED_ORIGINS=https://votre-domaine-front
STRIPE_SUCCESS_URL=https://votre-domaine-front/abonnement/succes
STRIPE_CANCEL_URL=https://votre-domaine-front/abonnement/annule
```