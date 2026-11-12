# Catalogue et recherche (`/epreuves`)

## Sub-features
- Recherche GET `?q=` depuis le bandeau (formulaire `role="search"`, champ `name="q"`), utilisable sans JS.
- Filtres en pastilles (Concours, Filière, Matière, Année), bascule Toutes / Avec corrigé.
- Familles de concours repliables (`button.catalogue__groupe-bouton`, `aria-expanded`).

## How to get to it (user POV)
Taper un mot dans « Rechercher une épreuve… » du bandeau, puis Entrée.

## Driving it with Playwright
`parcours.mjs catalogue` : remplit le champ sans JavaScript et vérifie l'URL `/epreuves?q=maths`, puis compte les liens de fiche. Il refait ensuite la recherche avec JavaScript, déplie la première famille et compte les liens de fiche.

## Gotchas
- **Défaut connu (KO attendu)** : sans JavaScript, les familles restent repliées. Leur ouverture dépend de `useState` (`apps/web/src/components/TableauCatalogue.tsx:188`) et les liens des fiches ne sont pas dans le HTML. La recherche aboutit, mais ses résultats ne sont pas atteignables.
- La recherche garde l'année par défaut 2026 (pastille « Année 1 ») : chercher « demo » (fiche 2024) ne trouve rien sans `&annee=2024`.
