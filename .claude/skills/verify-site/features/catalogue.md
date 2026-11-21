# Catalogue et recherche (`/epreuves`)

## Sub-features
- La recherche GET `?q=` fonctionne depuis le bandeau et le catalogue, y compris sans JavaScript.
- La recherche précède les catégories de concours, le raccourci « Avec corrigé » et les filtres Concours, Filière, Matière et Année. Sur téléphone, le bouton « Filtres » ouvre les options dans la page. Les filtres explicites apparaissent sous forme de liens qui permettent de les retirer.
- La vue Liste défile avec la page. Les groupes de concours restent repliables. La vue Galerie (`?affichage=galerie`) présente une carte par épreuve de la page, sur deux colonnes à 320 px. Les deux vues partagent les filtres et la pagination.

## How to get to it (user POV)
Taper un mot dans « Rechercher une épreuve… » du bandeau, puis Entrée.

## Driving it with Playwright
`parcours.mjs catalogue` vérifie la recherche sans JavaScript dans les deux vues. Avec JavaScript, il déplie un groupe, puis vérifie à 320 px le défilement de la liste, les deux colonnes de la galerie et la conservation de l’affichage pendant la pagination et le filtrage.

## Gotchas
- Sans JavaScript, le bouton d'une famille ne peut rien ouvrir : les lignes des familles repliées sont toujours dans le HTML (`tr.catalogue__ligne--repliee`, masquées en CSS) et une règle `<noscript>` de `TableauCatalogue.tsx` les affiche. Avec JavaScript, elles restent masquées tant que la famille est repliée : compter les liens **visibles**, pas tous les liens du DOM.
- La recherche garde l'année par défaut 2026 (pastille « Année 1 ») : chercher « demo » (fiche 2024) ne trouve rien sans `&annee=2024` ou une famille (`&famille=ingenieurs`), qui lève l'année d'office (`familles.md`).
