# apps/web — interface web de Sujets et corrigés.ai

Application Next.js (App Router) : le **site de consultation** des sujets, rapports de
jury et corrigés IA. Il n'y a pas de compte : la lecture est publique et les
contributions passent par le dépôt GitHub public des corrigés (`src/lib/github.ts`).
Le catalogue est servi comme un instantané : le serveur Next lit `GET /api/catalog/instantane/`
(`src/lib/instantane.ts`, cache 60 s) et le filtre en mémoire (`src/lib/recherche.ts`). Le navigateur
n'atteint l'API que pour les fichiers du store, par le proxy `/api/catalog/documents/`.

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
| `/` | Accueil : catégories en rangée défilante, épreuves récentes en carrousel de cartes, tuiles par concours |
| `/epreuves` | Annales corrigées : recherche du bandeau (`?q=`, tous les mots, accents ignorés), puces de filtres + panneau Filtres, tri (`sort=`), liste ou galerie de cartes, pagination numérotée |
| `/epreuves/compte` | Route GET : nombre d'épreuves et effectifs du brouillon de filtres (panneau) |
| `/epreuves/[slug]` | Fiche-annonce : fil d'Ariane, critères, encadré d'actions (PDF, partage, liens GitHub), navigation Sujet / Rapport / Corrigé IA / Prompt, épreuves similaires |
| `/mentions-legales` | Éditeur non professionnel (LCEN 6-III-2), contact par les issues GitHub, hébergeurs Render et Cloudflare |
| `/confidentialite` | Aucune donnée personnelle collectée : pas de compte, de cookie ni de mesure d'audience ; thème gardé dans le navigateur ; journaux des hébergeurs ; GitHub et Stripe (dons) sous leur propre politique |
| `/contribuer` | Signaler une erreur, corriger ou réserver un corrigé sur GitHub ; serveur MCP |
| `/soutenir` | Dons : bouton vers le lien Stripe de `BELLECOPIE_LIEN_DON`, sinon « bientôt » |

Pages retirées, redirigées en 308 (`src/lib/redirections.ts`) : `/tarifs` et
`/abonnement/*` → `/soutenir`, `/entrainement*` → `/epreuves`, `/cgv` →
`/mentions-legales`, `/compte` et `/compte/*` → `/contribuer`. Le site ne vend rien et
n'intègre aucune IA.

Mise en page commune (`src/app/layout.tsx`, qui lit l'instantané) : bandeau en deux lignes dans
un `<header>` collant à `top` négatif — la ligne marque + Contribuer sort de l'écran au défilement,
la ligne ☰ + recherche reste collée (CSS seul). ☰ ouvre un menu latéral `<dialog>` (Contribuer,
Rechercher, Méthode, Soutenir si don, réglage Thème — seul sélecteur de thème —, catégories) ;
sans JavaScript, c'est un lien vers `/epreuves`. Pied de page en colonnes par famille et leurs
concours. Les cartes `CarteEpreuve` imitent une offre d'emploi (sans vignette ni cœur).

Le corrigé et la copie se lisent en Markdown (KaTeX) ou en source. Sujet et rapport
ouvrent l'URL officielle de la banque.

Contributions : toute fiche qui a un corrigé ou une copie propose « Signaler une erreur »
(document prérempli quand un corrigé publié est affiché, « Autre » sinon). Un corrigé publié
affiché ajoute « Proposer une correction » ; sans corrigé publié, la fiche propose « Proposer
un corrigé ». « Contributions sur GitHub » est toujours là. Les adresses (formulaires
`erreur.yml` et `corrige.yml` du dépôt public, édition directe) viennent de `src/lib/github.ts`.

Le proxy (`src/proxy.ts`) ne relaie que `/api/catalog/documents/…`, et seulement en GET et HEAD.

## Production

Ce front est déployé comme service Node `bellecopie-front` du Blueprint Render
(`../../render.yaml`) : `npm ci && npm run build`, puis `next start`. Variables côté serveur (jamais exposées au navigateur) :

```
API_ORIGIN=<hostport privé Render>   # le code préfixe http:// si le schéma manque
BELLECOPIE_FRONT_SECRET=<même valeur que sur l'API, dashboard, pas dans git>
```

`BELLECOPIE_FRONT_SECRET` est envoyé par le serveur dans `X-Bellecopie-Front` vers
`/api/catalog/`. Il n'est pas préfixé `NEXT_PUBLIC_` et ne part pas dans le JS client.

`API_ORIGIN` relie le front à l'API sur le réseau privé. Le domaine perso se pose
sur **ce** service. Runbook : `../../docs/DEPLOIEMENT.md`.
