# Accueil par concours et badges de banque (`/`, `/epreuves?famille=…&concours=…`)

## Sub-features
- Section « Par concours » : une tuile par banque (logo officiel en `<img>` ou badge-sigle), regroupées par famille (Ingénieurs, Commerce…), classées par vues (somme des vues des épreuves de la banque), puis épreuves corrigées, puis épreuves. Source : `GET /api/catalog/accueil/`, règles dans `apps/web/src/lib/tuiles.ts`, logos dans `apps/web/src/lib/logos.ts`.
- Section « Les plus vus » (fiches vues au moins une fois) ; tant qu'aucune vue n'existe, la même section garde « Épreuves récentes ».
- Clic sur une tuile → `/epreuves?famille=<famille>&concours=<banque>`.
- Catalogue : sous les familles, une rangée de badges de banque (logo + nom), des liens GET ; le badge actif porte `aria-current="page"` et le recliquer retire la banque.
- Mention « Logos : propriété de leurs titulaires, à titre d'identification » sous les tuiles et en bas du catalogue.
- INSP, ENM, Réseau ScPo (IEP) et Geipi Polytech ont leurs logos officiels, conservés localement avec source et date dans le registre.
- ENS réunit les visuels des quatre écoles : ENS-PSL, Lyon, Paris-Saclay et Rennes ; BEL ceux d'ENS-PSL et Lyon. ATS affiche Arts et Métiers avec la précision « organisateur » dans le titre et le texte alternatif. L'ancien libellé HEC utilise le logo BCE. Les trois concours Agrégation, CAPES et Concours général gardent un sigle : aucun logo propre identifié, et le logotype ministériel nécessite une autorisation préalable.

## How to get to it (user POV)
Ouvrir l'accueil, cliquer une tuile de concours.

## Driving it with Playwright
`parcours.mjs accueil` : compte les tuiles, vérifie que chaque `<img>` de logo se charge et porte un `alt`, la mention, le titre de la section des fiches ; clique la première tuile et attend le badge actif de la même banque ; sans JavaScript, clique un badge de `/epreuves?famille=ingenieurs`. `parcours.mjs telephoneAccueil` : à 375 px, ni l'accueil ni le catalogue filtré ne défilent horizontalement.

## Gotchas
- La base de l'instance n'a que X-ENS (corpus local) et la Démo : une seule tuile. Pour voir plusieurs familles, poser des fiches temporaires dans la base de l'instance (comme le parcours `familles`), puis attendre 60 s (cache des appels au catalogue).
- Les logos blancs (X-ENS, CCINP) sont posés sur une carte sombre : c'est voulu, ils ne sont pas retouchés.
- Les images sont chargées à l'approche de l'écran : le parcours fait défiler chaque logo et attend son décodage avant de vérifier les images en bas de page.
