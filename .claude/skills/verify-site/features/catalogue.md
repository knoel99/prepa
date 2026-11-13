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
- Sans JavaScript, le bouton d'une famille ne peut rien ouvrir : les lignes des familles repliées sont toujours dans le HTML (`tr.catalogue__ligne--repliee`, masquées en CSS) et une règle `<noscript>` de `TableauCatalogue.tsx` les affiche. Avec JavaScript, elles restent masquées tant que la famille est repliée : compter les liens **visibles**, pas tous les liens du DOM.
- La recherche garde l'année par défaut 2026 (pastille « Année 1 ») : chercher « demo » (fiche 2024) ne trouve rien sans `&annee=2024` ou une famille (`&famille=ingenieurs`), qui lève l'année d'office (`familles.md`).
