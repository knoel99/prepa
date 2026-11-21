# Catalogue et recherche (`/epreuves`)

## Sub-features
- La recherche GET `?q=` fonctionne depuis le bandeau et le catalogue, y compris sans JavaScript.
- La rangée de raccourcis donne accès au panneau Filtres, à la catégorie, à la session et aux documents. Elle affiche les filtres appliqués et permet de les retirer un par un.
- Le panneau s’ouvre en plein écran sur téléphone. Chaque rubrique a sa propre liste. Les choix restent en brouillon jusqu’à « Afficher les épreuves », qui indique le nombre de résultats dès que l’API le calcule. Échap ou Fermer abandonne le brouillon.
- La page défile dans le document (bandeau `position: sticky`) : le retour arrière depuis une fiche retrouve la position. La vue Liste défile avec la page. Les groupes de concours restent repliables. La vue Galerie (`?affichage=galerie`) présente une carte par épreuve de la page, sur deux colonnes à 320 px. Les deux vues partagent les filtres et la pagination.

## How to get to it (user POV)
Taper un mot dans « Rechercher une épreuve… » du bandeau, puis Entrée.

## Driving it with Playwright
`parcours.mjs catalogue` vérifie la recherche sans JavaScript dans les deux vues. Avec JavaScript, il déplie un groupe ; puis, au bureau, il déplie toutes les familles, défile à 1 500 px, vérifie le bandeau collé en haut, ouvre une fiche déjà à l'écran et revient en arrière : la position doit être la même. Il vérifie enfin à 320 px le défilement de la liste, les deux colonnes de la galerie et la conservation de l’affichage pendant la pagination et le filtrage.

## Gotchas
- Sans JavaScript, le bouton d'une famille ne peut rien ouvrir : les lignes des familles repliées sont toujours dans le HTML (`tr.catalogue__ligne--repliee`, masquées en CSS) et une règle `<noscript>` de `TableauCatalogue.tsx` les affiche. Avec JavaScript, elles restent masquées tant que la famille est repliée : compter les liens **visibles**, pas tous les liens du DOM.
