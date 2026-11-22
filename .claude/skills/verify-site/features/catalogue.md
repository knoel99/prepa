# Catalogue et recherche (`/epreuves`)

Page de résultats façon petites annonces, servie depuis l'instantané du catalogue
(`GET /api/catalog/instantane/`, lu côté serveur par `apps/web/src/lib/instantane.ts`,
filtré en mémoire par `apps/web/src/lib/recherche.ts`).

## Sub-features
- Une seule recherche : celle du bandeau, préremplie avec `?q=` sur le catalogue ; elle garde les filtres posés (sauf la page). Tous les mots doivent se retrouver dans le concours, la filière, la matière ou l'année, accents, casse et tirets ignorés (« centrale physique », « CENTRALE-SUPÉLEC Physique »).
- Puces de filtres rapides (Catégorie, Concours, Filière, Session, Documents) + bouton « Filtres » avec la pastille du nombre de filtres actifs. Une puce active affiche son choix et se retire d'un clic (×). Matière et recherche s'affichent en filtres retirables.
- Panneau en brouillon : chaque choix porte son effectif ; « Effacer » et « Afficher N épreuves ». Le compte et les effectifs du brouillon viennent de la route Next `GET /epreuves/compte?…` (mêmes paramètres que la page), jamais de l'API Django. Échap ou Fermer abandonne le brouillon.
- « N épreuves », menu « Trier par » (`sort=` : récentes par défaut, `anciennes`, `concours`), bascule Liste | Galerie (`affichage=galerie`).
- Liste plate paginée (40 par page) : chaque épreuve une seule fois, une carte-lien identique partout, façon offre d'emploi (matière, corrigé publié, filière · session, détails + statut vert, logo carré + banque). Galerie : deux colonnes au téléphone. Pagination numérotée.
- La rangée de puces reste collée sous le bandeau ☰ + recherche pendant tout le défilement de la liste (`.barre` en `display: contents`).
- Le navigateur n'appelle jamais `/api/catalog/epreuves*`, `accueil/` ni `instantane/` : le proxy ne relaie que `/api/catalog/documents/…`.

## How to get to it (user POV)
Taper « centrale physique » dans « Rechercher une épreuve… » du bandeau, puis Entrée.

## Driving it with Playwright
`parcours.mjs catalogue` vérifie sans JavaScript : recherche du bandeau depuis l'accueil, absence de second champ de recherche dans la page, champ du bandeau prérempli, galerie conservée par la recherche du bandeau, « centrale physique » (≥ 1 résultat, tous de Centrale-Supélec et de physique) et sa variante en capitales accentuées, liste plate sans doublon de slug ni groupe, sessions décroissantes par défaut, page 2 disjointe de la page 1, `?sort=anciennes`. Avec JavaScript : le menu « Trier par », au défilement le bandeau ☰ + recherche collé en haut, la marque hors écran et les puces collées juste dessous, la restauration du défilement au retour, la galerie à deux colonnes à 320 px, le panneau (session en brouillon, « Afficher 1 épreuve », retrait par la puce, documents, Échap, Effacer). Il enregistre toutes les requêtes du navigateur et vérifie qu'aucune ne vise `/api/catalog/(epreuves|accueil|instantane)` et que `/epreuves/compte` a servi.

## Gotchas
- L'instantané est mis en cache 60 s par Next : une fiche semée dans la base n'apparaît qu'après ce délai (le parcours `familles` relit toutes les 5 s).
- Le compte du panneau arrive après ~150 ms : attendre le libellé « Afficher N épreuves » plutôt que de lire le bouton tout de suite.
