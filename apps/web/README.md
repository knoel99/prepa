# apps/web — interface web de La Belle Copie

Application Next.js (App Router) : le **site de consultation** des sujets, rapports de
jury et corrigés IA. Entièrement public (pas de comptes) ; consomme l'API Django en
lecture seule via le proxy `/api`.

## Développement local

Depuis la **racine du dépôt** (recommandé) :

```bash
make setup     # une seule fois
make dev       # lance tout (API + frontend) → ouvre http://localhost:3000
```

`make dev` s'occupe de tout (migrations, semis du contenu de démonstration, démarrage
des deux services). Appuie sur Ctrl+C pour tout arrêter.

**Node.js ≥ 20.9** est requis (Next.js 16). La CI et le `.nvmrc` à la racine pin Node 22.
`make setup`, `make web-install`, `make web-dev` et `make dev` refusent immédiatement
si la version est trop ancienne.

---

Alternative manuelle (deux terminaux) :

```bash
# Terminal 1 (racine)
make api-migrate
make api-demo
make api-run

# Terminal 2
cd apps/web
cp .env.local.example .env.local
npm install
npm run dev
```

Ouvrir [http://localhost:3000](http://localhost:3000). Les requêtes `/api/*` sont
proxifiées vers `API_ORIGIN` (défaut `http://127.0.0.1:8000`).

## Pages

| Route | Rôle |
|-------|------|
| `/` | Accueil (positionnement : corrigés calés sur les rapports de jury) |
| `/methode` | La méthode : paliers, banc d'essai interne, pare-feu doctrinal |
| `/epreuves` | Catalogue SSR : recherche libre débouncée, filtres, pagination |
| `/epreuves/[slug]` | Consultation en onglets : Sujet / Rapport / Corrigé / Copie IA |

Chaque document se lit **rendu** (Markdown + KaTeX), en **source** (Markdown/LaTeX brut,
bouton « Copier » pour le coller dans un chatbot tiers) et en **PDF** (servi depuis la
base avec ETag/304). Les onglets sont chargés côté serveur : la bascule est instantanée.

## Production

Ce front est déployé comme service Node `bellecopie-front` du Blueprint Render
(`../../render.yaml`) : `npm ci && npm run build`, puis `next start`. Il faut une
seule variable, pointant vers l'API interne :

```
API_ORIGIN=https://bellecopie-api.onrender.com
```

C'est cette variable (côté serveur uniquement, jamais exposée au navigateur) qui
relie le front à l'API. Le domaine perso se pose sur **ce** service. Runbook
complet : `../../docs/DEPLOIEMENT.md`. Le site est public et sans état.
