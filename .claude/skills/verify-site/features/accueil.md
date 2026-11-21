# Accueil par concours et badges de banque (`/`, `/epreuves?famille=…&concours=…`)

## Sub-features
- L’accueil donne accès à une recherche d’annales utilisable sans JavaScript. La méthode, le spécimen et les questions fréquentes sont sur `/methode`.
- Section « Catégories » : une carte par famille avec ses effectifs (épreuves, corrigées), vers `/epreuves?famille=…`.
- Section « Épreuves récentes » : les mêmes cartes que le catalogue, la plus récente de chaque banque d'abord. Plus de « Les plus vus » ni de compteur de vues.
- Section « Par concours », repliée à l’arrivée : une tuile par banque (logo officiel en `<img>` ou badge-sigle), regroupées par famille (Ingénieurs, Commerce…), classées par nombre d'épreuves, puis d'épreuves corrigées. Tout vient de l'instantané (`lib/instantane.ts`, règles dans `lib/recherche.ts`), logos dans `apps/web/src/lib/logos.ts`.
- Bandeau : liens Annales et Méthode, bouton plein « Contribuer » (→ `/contribuer`). Ni Connexion ni Soutenir. « Soutenir » n'apparaît, dans le pied de page et le menu téléphone, que si `BELLECOPIE_LIEN_DON` est un lien de don valide ; `/soutenir` reste accessible par son adresse.
- Clic sur une tuile → `/epreuves?famille=<famille>&concours=<banque>`.
- Catalogue : la banque choisie apparaît comme puce Concours active, retirable. Sans JavaScript, les liens par catégorie et par banque restent accessibles.
- Mention « Logos : propriété de leurs titulaires, à titre d'identification » sous les tuiles et en bas du catalogue.
- INSP, ENM, Réseau ScPo (IEP) et Geipi Polytech ont leurs logos officiels, conservés localement avec source et date dans le registre.
- ENS réunit les visuels des quatre écoles : ENS-PSL, Lyon, Paris-Saclay et Rennes ; BEL ceux d'ENS-PSL et Lyon. ATS affiche Arts et Métiers avec la précision « organisateur » dans le titre et le texte alternatif. Les trois concours Agrégation, CAPES et Concours général gardent un sigle : aucun logo propre identifié, et le logotype ministériel nécessite une autorisation préalable.

## How to get to it (user POV)
Ouvrir l’accueil, déplier « Par concours », puis cliquer sur une tuile.

## Driving it with Playwright
`parcours.mjs accueil` vérifie les catégories (liens `?famille=`, effectifs) et les cartes d'épreuves récentes, compte les tuiles et vérifie les logos, leur texte alternatif, la mention, le titre « Épreuves récentes » et l'ordre des tuiles par nombre d'épreuves. Il vérifie le bouton Contribuer du bandeau, sans Connexion ni Soutenir, et « Soutenir » dans le pied de page selon le lien de don de l'instance. Il clique sur la première tuile et vérifie que la banque est sélectionnée dans le catalogue. Il teste aussi le filtrage par banque sans JavaScript, puis ouvre `/soutenir` (titre de partage « Soutenir · <marque> », bouton « Faire un don » vers le lien configuré ou « Les dons ouvriront bientôt. ») et `/contribuer` (lien du dépôt, adresse du serveur MCP). Il vérifie enfin qu'aucune page servie (accueil, catalogue, fiche, pages fixes, `llms.txt`) ne montre l'ancienne marque.

Par défaut, l'instance n'a pas de lien de don, comme la prod. Pour prouver le cas configuré, relancer l'instance avec un lien de test : `VERIFY_LIEN_DON=https://buy.stripe.com/test_verification .claude/skills/verify-site/scripts/lancer.sh`, puis `parcours.mjs accueil telephoneAccueil`. `parcours.mjs telephoneAccueil` vérifie à 320 px que le contenu principal de l’accueil et du catalogue, avec ou sans filtre de famille, tient dans la largeur disponible.

Le parcours vérifie aussi que le panneau de filtres occupe tout l’écran à 320 px.

Le bandeau du téléphone affiche un lien direct vers les annales. Le parcours ouvre le menu (Méthode, Contribuer, puis Soutenir seulement avec un lien de don, jamais Connexion, ni le thème : un seul sélecteur, dans le pied de page) et vérifie que la page défile dans le document, bandeau collé en haut (plus de masquage au défilement).

## Gotchas
- La base de l'instance contient le registre des banques (`ingest_annales`) et la Démo. Une fiche posée dans la base n'apparaît qu'après 60 s (cache de l'instantané).
- Les logos blancs (X-ENS, CCINP) sont posés sur une carte sombre : c'est voulu, ils ne sont pas retouchés.
- Les images sont chargées à l'approche de l'écran : le parcours fait défiler chaque logo et attend son décodage avant de vérifier les images en bas de page.
