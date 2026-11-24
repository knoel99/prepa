# Serveur MCP public (`/mcp`)

Les IA des visiteurs lisent le catalogue par ce serveur (mode d'emploi sur `/contribuer`).

## Sub-features
- Transport HTTP « streamable » sans état, réponses JSON (`app/mcp/route.ts`, `lib/mcp/http.ts`) : POST seulement, GET et DELETE en 405, OPTIONS en 204 avec CORS ouvert.
- Sept outils de lecture (`lib/mcp/serveur.ts`) : `rechercher_epreuves` (instantané filtré, paginé), `lire_epreuve`, `lire_corrige` (option `question`), `lire_sujet`, `lire_rapport_jury`, et `search` / `fetch` pour ChatGPT.
- Réponses bornées à 40 000 caractères, 60 requêtes par minute et par IP, corps de requête limité à 32 Ko.

## How to get to it (user POV)
Ajouter `https://sujet-corriges.ai/mcp` comme serveur MCP dans son assistant.

## Driving it with Playwright
`parcours.mjs mcp` : GET (405), OPTIONS (204, `Access-Control-Allow-Origin: *`, POST permis), `tools/list` (les sept outils), `rechercher_epreuves` avec `texte: "maths"` (des épreuves, toutes de maths) et `lire_epreuve` sur la démo.

## Gotchas
- Un argument inconnu est ignoré sans erreur : `rechercher_epreuves` avec `requete` au lieu de `texte` renvoie tout le catalogue.
- Le débit est compté par processus : relancer le parcours en boucle sur la même instance peut finir en 429.
