# Catalogue et recherche (`/epreuves`)

Page de résultats façon petites annonces, servie depuis l'instantané du catalogue
(`GET /api/catalog/instantane/`, lu côté serveur par `apps/web/src/lib/instantane.ts`,
filtré en mémoire par `apps/web/src/lib/recherche.ts`).

## Sub-features
- Une seule recherche : celle du bandeau, préremplie avec `?q=` sur le catalogue ; elle garde les filtres posés (sauf la page). Tous les mots doivent se retrouver dans le concours, la filière, la matière ou l'année, accents, casse et tirets ignorés (« centrale physique », « CENTRALE-SUPÉLEC Physique »).
- Ordre d'une page d'annonces : bandeau, puces, titre `<h1>` qui décrit la recherche (`titreRecherche` : « Annales : tous les concours », « Annales Ingénieurs : toutes les sessions », « Annales CCINP MP : session 2025 »), « N épreuves » en gras, cartes. « Annales corrigées » ne reste que dans le `<title>` et le fil d'Ariane des fiches.
- Puces en deux rangées qui passent à la ligne (aucun défilement horizontal, libellés longs coupés par des points de suspension) : 1) Catégorie, Concours, Filière, Session, Documents (bordées, chevron), puis un bouton rond à icône seule qui ouvre le panneau, avec la pastille du nombre de filtres actifs ; 2) chaque filtre actif en puce pleine claire retirable (×), puis la puce « Tri : Plus récentes ›», un `<details>` de liens `?sort=` (marche sans JS). À 390 px, la rangée 1 tient sur deux lignes : cinq libellés lisibles plus le bouton ne tiennent pas sur une seule.
- Panneau en brouillon : chaque choix porte son effectif ; « Effacer » et « Afficher N épreuves ». Le compte et les effectifs du brouillon viennent de la route Next `GET /epreuves/compte?…` (mêmes paramètres que la page), jamais de l'API Django. Échap ou Fermer abandonne le brouillon.
- Tri par la puce (`sort=` : récentes par défaut, `anciennes`, `concours`). Liste | Galerie (`affichage=galerie`) est le réglage « Affichage » du panneau Filtres ; sans JS, des liens Liste | Galerie dans le `<noscript>`.
- Liste plate paginée (40 par page) : chaque épreuve une seule fois, une carte-lien identique partout, qui ne montre que ce qui la distingue (`lignesCarte`) : badge « Corrigé guidé » ou « Copie IA » s'il y a lieu, matière en gras, filière · **session**, note grise seulement s'il manque le rapport (« Sans rapport du jury », « Rapport à paraître », « Sujet seul »), « Nouveau ! » en vert pour la session la plus récente de l'instantané, logo carré + banque sauf liste filtrée sur un seul concours. Jamais « Sujet et rapport » ni « Corrigé disponible ». Galerie : deux colonnes au téléphone. Pagination numérotée.
- Au défilement, seul le bandeau ☰ + recherche reste collé : les puces partent avec la page.
- Le navigateur n'appelle jamais `/api/catalog/epreuves*`, `accueil/` ni `instantane/` : le proxy ne relaie que `/api/catalog/documents/…`.

## How to get to it (user POV)
Taper « centrale physique » dans « Rechercher une épreuve… » du bandeau, puis Entrée.

## Driving it with Playwright
`parcours.mjs catalogue` vérifie sans JavaScript : recherche du bandeau depuis l'accueil, absence de second champ de recherche dans la page, champ du bandeau prérempli, galerie conservée par la recherche du bandeau, « centrale physique » (≥ 1 résultat, tous de Centrale-Supélec et de physique) et sa variante en capitales accentuées, liste plate sans doublon de slug ni groupe, sessions décroissantes par défaut, page 2 disjointe de la page 1, `?sort=anciennes`. Sans JS aussi : la puce Tri (`<details>`) mène à `?sort=concours`, les titres descriptifs, l'ordre puces → h1 → nombre → cartes, aucune carte avec « Sujet et rapport » ni « Corrigé disponible », et pas de logo de banque dans une liste filtrée sur CCINP. Avec JavaScript : la puce Tri (menu refermé après le choix, plus de `<select>` ni de bascule dans la page), au défilement le bandeau ☰ + recherche collé en haut, la marque hors écran et les puces parties avec la page, les deux rangées de puces (libellés, pastille du bouton rond, filtres actifs retirables, Tri), Affichage Liste | Galerie par le panneau, la restauration du défilement au retour, la galerie à deux colonnes à 320 px, le panneau (session en brouillon, « Afficher 1 épreuve », retrait par la puce, documents, Échap, Effacer). Il enregistre toutes les requêtes du navigateur et vérifie qu'aucune ne vise `/api/catalog/(epreuves|accueil|instantane)` et que `/epreuves/compte` a servi.

## Gotchas
- L'instantané est mis en cache 60 s par Next : une fiche semée dans la base n'apparaît qu'après ce délai (le parcours `familles` relit toutes les 5 s).
- Le compte du panneau arrive après ~150 ms : attendre le libellé « Afficher N épreuves » plutôt que de lire le bouton tout de suite.
