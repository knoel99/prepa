# Consignes front (`apps/web`)

- **Architecture légère** : serveur HTTP SSR natif Node 22 (`src/serveur/index.ts`, bundlé dans `dist/server.mjs` par `esbuild`) + CSS Tailwind v4 (`src/styles/app.css`) + îlots client TypeScript vanille (`src/client/app.ts` et chunk différé `src/client/katex-client.ts`). Aucune dépendance lourde au runtime serveur (pas de Next.js, React, `unified`, `katex`, `@vercel/og`, `@modelcontextprotocol/sdk` ni `undici` dans `dist/server.mjs`).
- **Empreinte mémoire** : l'instantané est lu en streaming avec `ETag` / `304` et compacté (`src/serveur/compactInstantane.ts`). Le cache API est un LRU borné (`src/serveur/httpClient.ts`). `sitemap.xml` est streamé par lots.
- **Préfixe d'assets** : conserver `/_next/static/` pour les fichiers de build afin de ne pas rompre la mesure d'audience (`scripts/audience.py`).
- **Qualité** : `npm run lint` (ESLint + `tsc --noEmit`), `npm test`, `npm run build`.
