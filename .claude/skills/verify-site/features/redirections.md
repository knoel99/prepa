# Redirections des pages retirées

## Sub-features
- 308 : `/tarifs` → `/soutenir`, `/entrainement` → `/epreuves`, `/cgv` → `/mentions-legales`, `/compte` et `/compte/*` → `/contribuer` (`apps/web/src/lib/redirections.ts`).
- 308 de l'ancien catalogue de l'accueil (`/?q=…`, `/?concours=…`, etc.) vers `/epreuves`, requête recopiée par Next (`redirects` à condition `has`) ; un accueil sans filtre (`/?utm_source=…`) reste en 200.
- Plan du site : `app/sitemap.ts` (convention Next), servi à `/sitemap.xml` (un `urlset`, plus d'index), annoncé par `robots.txt`.

## How to get to it (user POV)
Un ancien lien ou favori.

## Driving it with Playwright
`parcours.mjs redirections` : requête sans suivre la redirection, puis vérification du statut 308 et du `Location` (dont `/compte`, `/compte/connexion`, `/compte/depots/1` et l'ancien catalogue de l'accueil). Il lit aussi `/sitemap.xml` (pages et fiches) et `robots.txt`.

## Gotchas
- Les 301 des anciens domaines (`marque.ts`) ne se testent pas en local : il faudrait l'en-tête Host du domaine historique.
