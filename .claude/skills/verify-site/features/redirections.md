# Redirections des pages retirées

## Sub-features
- 308 : `/tarifs` → `/soutenir`, `/entrainement` → `/epreuves`, `/cgv` → `/mentions-legales`, `/compte` et `/compte/*` → `/contribuer` (`apps/web/src/lib/redirections.ts`).

## How to get to it (user POV)
Un ancien lien ou favori.

## Driving it with Playwright
`parcours.mjs redirections` : requête sans suivre la redirection, puis vérification du statut 308 et du `Location` (dont `/compte`, `/compte/connexion` et `/compte/depots/1`).

## Gotchas
- Les 301 des anciens domaines (`marque.ts`) ne se testent pas en local : il faudrait l'en-tête Host du domaine historique.
