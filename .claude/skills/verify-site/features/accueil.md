# Accueil par concours et badges de banque (`/`, `/epreuves?famille=…&concours=…`)

## Sub-features
- L’accueil donne accès à une recherche d’annales utilisable sans JavaScript. La méthode, le spécimen et les questions fréquentes sont sur `/methode`.
- Section « Par concours », repliée à l’arrivée : une tuile par banque (logo officiel en `<img>` ou badge-sigle), regroupées par famille (Ingénieurs, Commerce…), classées par vues (somme des vues des épreuves de la banque), puis épreuves corrigées, puis épreuves. Source : `GET /api/catalog/accueil/`, règles dans `apps/web/src/lib/tuiles.ts`, logos dans `apps/web/src/lib/logos.ts`.
- Section « Les plus vus » (fiches vues au moins une fois) ; tant qu'aucune vue n'existe, la même section garde « Épreuves récentes ».
- Clic sur une tuile → `/epreuves?famille=<famille>&concours=<banque>`.
- Catalogue : la banque choisie apparaît dans la rangée de filtres actifs. Sans JavaScript, les liens par catégorie et par banque restent accessibles.
- Mention « Logos : propriété de leurs titulaires, à titre d'identification » sous les tuiles et en bas du catalogue.
- INSP, ENM, Réseau ScPo (IEP) et Geipi Polytech ont leurs logos officiels, conservés localement avec source et date dans le registre.
- ENS réunit les visuels des quatre écoles : ENS-PSL, Lyon, Paris-Saclay et Rennes ; BEL ceux d'ENS-PSL et Lyon. ATS affiche Arts et Métiers avec la précision « organisateur » dans le titre et le texte alternatif. L'ancien libellé HEC utilise le logo BCE. Les trois concours Agrégation, CAPES et Concours général gardent un sigle : aucun logo propre identifié, et le logotype ministériel nécessite une autorisation préalable.

## How to get to it (user POV)
Ouvrir l’accueil, déplier « Par concours », puis cliquer sur une tuile.

## Driving it with Playwright
`parcours.mjs accueil` compte les tuiles et vérifie les logos, leur texte alternatif, la mention et le titre de la section des fiches. Il clique sur la première tuile et vérifie que la banque est sélectionnée dans le catalogue. Il teste aussi le filtrage par banque sans JavaScript. `parcours.mjs telephoneAccueil` vérifie à 320 px que le contenu principal de l’accueil et du catalogue, avec ou sans filtre de famille, tient dans la largeur disponible.

Le parcours vérifie aussi que le panneau de filtres occupe tout l’écran à 320 px.

Le bandeau du téléphone affiche un lien direct vers les annales. Le parcours vérifie qu’il se replie en descendant et revient quand on remonte la page.

## Gotchas
- La base de l'instance n'a que X-ENS (corpus local) et la Démo : une seule tuile. Pour voir plusieurs familles, poser des fiches temporaires dans la base de l'instance (comme le parcours `familles`), puis attendre 60 s (cache des appels au catalogue).
- Les logos blancs (X-ENS, CCINP) sont posés sur une carte sombre : c'est voulu, ils ne sont pas retouchés.
- Les images sont chargées à l'approche de l'écran : le parcours fait défiler chaque logo et attend son décodage avant de vérifier les images en bas de page.
