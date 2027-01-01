# apps/web — interface web de Sujets et corrigés.ai

Serveur SSR léger sur Node 22 (`node:http`, `esbuild`, Tailwind v4, TypeScript vanille) : le
**site de consultation** des sujets, rapports de jury et corrigés IA. Il n'y a pas de compte :
la lecture est publique et les contributions passent par le dépôt GitHub public des corrigés
(`src/lib/github.ts`).

Le catalogue est servi comme un instantané : le serveur lit `GET /api/catalog/instantane/`
(`src/lib/instantane.ts`, revalidation `ETag`/`304` toutes les 60 s, décodage streaming compact
dans `src/serveur/compactInstantane.ts`) et le filtre en mémoire (`src/lib/recherche.ts`). Le
navigateur n'atteint l'API que pour les fichiers du store, par le relais streaming
`/api/catalog/documents/`.

## Développement local

Depuis la **racine du dépôt** (recommandé) :

```bash
make setup     # une seule fois
make dev       # lance tout (API + frontend) → ouvre http://localhost:3000
```

**Node.js ≥ 20.9** est requis (CI et `.nvmrc` : Node 22).

Alternative manuelle :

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

## Architecture

- `src/serveur/` : serveur HTTP natif (`index.ts`), routage/redirections/sécurité (`routage.ts`), client HTTP sans `undici` + cache LRU borné (`httpClient.ts`), décodeur compact streaming de l'instantané (`compactInstantane.ts`), parseur Markdown léger sans `unified`/`katex` (`markdownServeur.ts`), gabarits HTML et vues (`html.ts`, `composants.ts`, `vuesCatalogue.ts`, `vuesContenu.ts`, `vuesTechniques.ts`).
- `src/client/` : script progressif léger (`app.ts` : thème, menu latéral, filtres, partage/copie) et chunk différé (`katex-client.ts` : rendu KaTeX en place, replis guidés, sommaire).
- `src/lib/` : logique métier pure partagée (filtres, recherche, banques, SEO, redirections, serveur MCP JSON-RPC 2.0 sans SDK).
- `scripts/build.mjs` : pré-rend le spécimen KaTeX de `/methode` (`dist/specimen.json`), compile Tailwind (`dist/static/app.css`), bundle le client avec code-splitting (`dist/static/app.js` + chunk KaTeX) et produit l'unique bundle serveur `dist/server.mjs`.

## Production

Déployé comme service Node `bellecopie-front` (`../../render.yaml`) :

- Build : `cd apps/web && npm ci --include=dev && npm run build`
- Start : `cd apps/web && exec env MALLOC_ARENA_MAX=2 UV_THREADPOOL_SIZE=2 KEEP_ALIVE_TIMEOUT=65000 node --max-old-space-size=40 --max-semi-space-size=2 --optimize-for-size dist/server.mjs -H 0.0.0.0 -p $PORT`

Variables côté serveur (jamais exposées au navigateur) :

```
API_ORIGIN=<hostport privé Render>
BELLECOPIE_FRONT_SECRET=<même valeur que sur l'API, dashboard, pas dans git>
```
