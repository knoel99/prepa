# apps/web — interface web de Sujets et corrigés.ai

Application Next.js (App Router) : le **site de consultation** des sujets, rapports de
jury et corrigés IA, et le **BFF** des comptes (`/compte`). La lecture reste publique.
Le catalogue passe par le proxy `/api`. Les jetons Django ne sont pas proxifiés :
Next les scelle dans un cookie HttpOnly.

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
| `/` | Catalogue : semis de démo et Maths A (X / X-ENS), colonne Discussions (nombre de fils) |
| `/compte` | Visiteur : boutons Inscription et Connexion. Compte connecté : export, suppression |
| `/compte/connexion` | E-mail et mot de passe, et les fournisseurs configurés |
| `/compte/inscription` | E-mail et mot de passe, et les fournisseurs configurés |
| `/epreuves/[slug]` | Fiche : onglets Sujet, Rapport, Corrigé, Copie lorsqu'ils existent, et Discussions |
| `/epreuves/[slug]?doc=discussions` | Fils de l'épreuve ; `&thread=<id>` ouvre un fil (non indexé) |
| `/mentions-legales` | Éditeur, adresse, contact et hébergeur |
| `/confidentialite` | Données du compte et des discussions ; Stripe comme prestataire des dons |
| `/epreuves` | Annales corrigées : recherche (`?q=`, aussi depuis le bandeau), filtres |
| `/contribuer` | Signaler une erreur, proposer une modification, poser une question ; dépôt GitHub annoncé |
| `/soutenir` | Dons : bouton vers le lien Stripe de `BELLECOPIE_LIEN_DON`, sinon « bientôt » |

Pages retirées, redirigées en 308 (`src/lib/redirections.ts`) : `/tarifs` et
`/abonnement/*` → `/soutenir`, `/entrainement*` → `/epreuves`, `/cgv` →
`/mentions-legales`, `/compte/depots/*` → `/compte`. Le site ne vend rien et
n'intègre aucune IA.

Le corrigé et la copie se lisent en Markdown (KaTeX) ou en source. Sujet et rapport
ouvrent l'URL officielle de la banque.

Discussions : lecture publique, rendue côté serveur (`/api/catalog/discussions/`, sans
cache). Écrire demande un compte : les Server Actions de
`src/app/epreuves/[slug]/actionsDiscussions.ts` posent le jeton du cookie scellé en
`Authorization: Bearer`. Le navigateur n'appelle pas Django pour écrire. Suppression
(soft-delete) par l'auteur ou le staff ; « Signaler » réservé au staff, détecté par un
appel à `messages/signales/` (le jeton ne porte pas `is_staff`).

## Production

Ce front est déployé comme service Node `bellecopie-front` du Blueprint Render
(`../../render.yaml`) : `npm ci && npm run build`, puis `next start`. Variables côté serveur (jamais exposées au navigateur) :

```
API_ORIGIN=<hostport privé Render>   # le code préfixe http:// si le schéma manque
AUTH_SESSION_SECRET=<généré par le Blueprint>
BELLECOPIE_FRONT_SECRET=<même valeur que sur l'API, dashboard, pas dans git>
```

`BELLECOPIE_FRONT_SECRET` est envoyé par le serveur dans `X-Bellecopie-Front` vers
`/api/catalog/`. Il n'est pas préfixé `NEXT_PUBLIC_` et ne part pas dans le JS client.
Les appels `/api/auth/` ne l'utilisent pas.

`API_ORIGIN` relie le front à l'API sur le réseau privé. Le domaine perso se pose
sur **ce** service. Runbook : `../../docs/DEPLOIEMENT.md`. Comptes :
`../../docs/COMPTES-ET-RENDER.md`.
