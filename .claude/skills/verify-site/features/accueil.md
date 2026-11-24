# Accueil par concours et badges de banque (`/`, `/epreuves?famille=…&concours=…`)

## Sub-features
- La recherche d’annales est celle du bandeau (plus de second champ dans l’accueil), utilisable sans JavaScript. La méthode, le spécimen et les questions fréquentes sont sur `/methode`.
- Section « Catégories » : une rangée défilante, une carte par famille avec ses effectifs (épreuves, corrigées), vers `/epreuves?famille=…`.
- Section « Épreuves récentes » : les mêmes cartes que le catalogue (façon offre d'emploi : badge « Corrigé guidé » ou « Copie IA » s'il y a lieu, matière en gras, filière · session en gras, note grise s'il manque le rapport, petit logo carré + banque ; ni vignette ni cœur), en carrousel horizontal aimanté en CSS (`scroll-snap`), la plus récente de chaque banque d'abord. Plus de « Les plus vus » ni de compteur de vues.
- Section « Par concours », repliée à l’arrivée : une tuile par banque (logo officiel en `<img>` ou badge-sigle), regroupées par famille (Ingénieurs, Commerce…), classées par nombre d'épreuves, puis d'épreuves corrigées. Tout vient de l'instantané (`lib/instantane.ts`, règles dans `lib/recherche.ts`), logos dans `apps/web/src/lib/logos.ts`.
- Bureau (≥ 1024 px), façon site d'annonces : une seule ligne collée, centrée sur 80rem (marque, Contribuer, recherche à bouton loupe, Annales et Méthode, ☰), puis les catégories en libellés courts séparés par des points, sur une ligne, qui défilent avec la page.
- Téléphone : bandeau en deux lignes : la marque (+ Annales et Méthode dès 900 px) et le bouton plein « Contribuer » (→ `/contribuer`), qui défilent et sortent de l'écran ; puis ☰ + recherche, collés en haut (un seul `<header>` collant à `top` négatif, aucun JS). Ni Connexion ni Soutenir. « Soutenir » n'apparaît, dans le pied de page et le menu latéral, que si `BELLECOPIE_LIEN_DON` est un lien de don valide ; `/soutenir` reste accessible par son adresse.
- Clic sur une tuile → `/epreuves?famille=<famille>&concours=<banque>` ; une banque sans famille (groupe « Autres concours ») mène à `/epreuves?concours=<banque>`.
- Pages fixes : `/methode`, `/soutenir`, `/contribuer`, `/mentions-legales` et `/confidentialite` répondent 200 avec leur titre ; le serveur MCP a sa propre fiche (`mcp.md`).
- Catalogue : la banque choisie apparaît en puce pleine retirable (rangée des filtres actifs). Sans JavaScript, les liens par catégorie et par banque restent accessibles.
- Menu latéral (☰) : `<dialog>` modal à gauche (marque + ×, Contribuer, Rechercher surligné sur le catalogue, Méthode, Soutenir si don, réglage Thème, intertitre « Catégories » et familles → `/epreuves?famille=…`). Échap ferme, focus piégé, toucher sur le voile ou lien suivi ferme. Sans JavaScript, ☰ est un lien vers `/epreuves`.
- Pied de page : une colonne par famille (intitulé en capitales souligné → `/epreuves?famille=…`, puis ses concours → `&concours=…`, calculés sur l'instantané par `colonnesPied`), puis Contribuer, Méthode, Mentions légales, Confidentialité et Soutenir si don. Plus de sélecteur de thème.
- Mention « Logos : propriété de leurs titulaires, à titre d'identification » sous les tuiles et en bas du catalogue.
- INSP, ENM, Réseau ScPo (IEP) et Geipi Polytech ont leurs logos officiels, conservés localement avec source et date dans le registre.
- ENS réunit les visuels des quatre écoles : ENS-PSL, Lyon, Paris-Saclay et Rennes ; BEL ceux d'ENS-PSL et Lyon. ATS affiche Arts et Métiers avec la précision « organisateur » dans le titre et le texte alternatif. Les trois concours Agrégation, CAPES et Concours général gardent un sigle : aucun logo propre identifié, et le logotype ministériel nécessite une autorisation préalable.

## How to get to it (user POV)
Ouvrir l’accueil, déplier « Par concours », puis cliquer sur une tuile.

## Driving it with Playwright
`parcours.mjs accueil` vérifie les catégories (liens `?famille=`, effectifs) et les cartes d'épreuves récentes, compte les tuiles et vérifie les logos, leur texte alternatif, la mention, le titre « Épreuves récentes » et l'ordre des tuiles par nombre d'épreuves. Il vérifie le carrousel et l'ordre des lignes d'une carte, le bouton Contribuer du bandeau, sans Connexion ni Soutenir, les colonnes du pied de page (capitales, liens famille puis famille + concours), sa ligne de liens sans thème, et « Soutenir » dans le pied de page selon le lien de don de l'instance. Sans JavaScript, ☰ pointe vers `/epreuves`. Il clique sur la première tuile et vérifie que la banque est sélectionnée dans le catalogue. Il teste aussi le filtrage par banque sans JavaScript, puis ouvre `/soutenir` (titre de partage « Soutenir · <marque> », bouton « Faire un don » vers le lien configuré ou « Les dons ouvriront bientôt. ») et `/contribuer` (lien du dépôt, adresse du serveur MCP). Il vérifie enfin qu'aucune page servie (accueil, catalogue, fiche, pages fixes, `llms.txt`) ne montre l'ancienne marque.

Par défaut, l'instance n'a pas de lien de don, comme la prod. Pour prouver le cas configuré, relancer l'instance avec un lien de test : `VERIFY_LIEN_DON=https://buy.stripe.com/test_verification .claude/skills/verify-site/scripts/lancer.sh`, puis `parcours.mjs accueil telephoneAccueil`. `parcours.mjs telephoneAccueil` vérifie à 320 px que le contenu principal de l’accueil et du catalogue, avec ou sans filtre de famille, tient dans la largeur disponible.

Le parcours vérifie aussi que le panneau de filtres occupe tout l’écran à 320 px.

Au téléphone, le parcours vérifie ☰ et la recherche, ouvre le menu latéral (Contribuer, Rechercher, Méthode, puis Soutenir seulement avec un lien de don ; collé à gauche, toute la hauteur ; le seul sélecteur de thème ; catégories en liens `?famille=`), piège le focus (Tab ×30), ferme par Échap (focus rendu à ☰), par un lien suivi et par un toucher sur le voile. À 390 px, sur un catalogue chargé de filtres puis sur une recherche très longue, aucune puce ne dépasse la largeur, aucune rangée ne défile et la page n'a pas de défilement horizontal ; le libellé trop long est coupé avec des points de suspension (capture `telephone-puces-390.png`). Enfin, sur iPhone 13 après 600 px de défilement de `/epreuves`, la marque est hors écran, le champ de recherche reste visible en haut et les puces ne sont plus visibles (capture `telephone-bandeau-defile.png`).

## Gotchas
- La base de l'instance contient le registre des banques (`ingest_annales`) et la Démo. Une fiche posée dans la base n'apparaît qu'après 60 s (cache de l'instantané).
- Les logos blancs (X-ENS, CCINP) sont posés sur une carte sombre : c'est voulu, ils ne sont pas retouchés.
- Les images sont chargées à l'approche de l'écran : le parcours fait défiler chaque logo et attend son décodage avant de vérifier les images en bas de page.
