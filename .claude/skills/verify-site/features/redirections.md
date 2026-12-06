# Redirections des pages retirées

## Sub-features
- 308 : `/tarifs` et `/abonnement/*` → `/soutenir`, `/entrainement` et `/entrainement/*` → `/epreuves`, `/cgv` → `/mentions-legales`, `/compte` et `/compte/*` → `/contribuer` (`apps/web/src/lib/redirections.ts`).
- 308 des neuf fiches HEC 2025 renommées en BCE (`SLUGS_RENOMMES`), ancien slug et ses sous-chemins.
- 308 des 25 fiches en double de corrigés publiés sous d'autres libellés que le registre (ENS de Cachan → ENS Rennes, CentraleSupélec → Centrale-Supélec, Agro-Véto « SVT sur documents » → SVT…), même table (`SLUGS_RENOMMES`, côté API `ALIAS_DOUBLONS_CORRIGES` et migration `catalog/0019`).
- 308 qui retire le slash final de toute page hors `/api` (`src/proxy.ts`).
- 301 des anciens domaines (`labellecopie.fr`, `www.labellecopie.fr`) vers `SITE_URL` (`lib/marque.ts`).
- 308 de l'ancien catalogue de l'accueil (clés `famille`, `concours`, `filiere`, `matiere`, `annee`, `q`, `corrige`, `page`) vers `/epreuves`, requête recopiée par Next (`redirects` à condition `has`) ; un accueil sans filtre (`/?utm_source=…`) reste en 200.
- Plan du site : `app/sitemap.ts` (convention Next), servi à `/sitemap.xml` (un `urlset`, plus d'index), annoncé par `robots.txt`.

## How to get to it (user POV)
Un ancien lien ou favori.

## Driving it with Playwright
`parcours.mjs redirections` : requête sans suivre la redirection, puis vérification du statut 308 et du `Location` (dont `/compte`, `/compte/connexion`, `/compte/depots/1`, `/abonnement/annuel`, une fiche HEC renommée, `/methode/` et l'ancien catalogue de l'accueil). Il lit aussi `/sitemap.xml` (pages et fiches) et `robots.txt`.

## Gotchas
- Les 301 des anciens domaines (`marque.ts`) ne se testent pas en local : il faudrait l'en-tête Host du domaine historique.
