# Compteur de vues des fiches

## Sub-features
- Une vue = un visiteur unique sur une fiche, tous onglets confondus, fenêtre glissante de 30 min d'inactivité (`apps/api/catalog/vues.py`, `FENETRE_DEDUPLICATION`).
- Le navigateur poste `/vues/<slug>` (route Next, `apps/web/src/lib/balise.ts`) : préchargements, robots et autres sites écartés, 60 balises/min par adresse, cookie `bc_visiteur` (HttpOnly, SameSite=Lax, Secure en prod, 390 jours). Django ne garde qu'un HMAC de l'identifiant.
- `/api/catalog/epreuves/<slug>/vue/` est refusé au navigateur (404 par le proxy).
- Affichage : en-tête de la fiche (`.compteur-vues`, visible depuis tous les onglets), cartes du catalogue (`.catalogue__vues`), tuiles et fiches de l'accueil.

## How to get to it (user POV)
Ouvrir une fiche : le nombre de vues s'affiche à côté des pastilles (rien tant qu'il vaut 0).

## Driving it with Playwright
`parcours.mjs vues` : lit `nb_vues` (N) dans l'API ; un contexte piloté (`navigator.webdriver`) n'envoie aucune balise et la voie Django répond 404 ; un contexte « visiteur » (UA de bureau, `webdriver` masqué par script d'init) voit N+1 à la première visite, N+1 encore après rechargement et après passage à l'onglet Corrigé IA (Guidé) ; le cookie est HttpOnly et SameSite=Lax ; enfin le catalogue affiche « N vues » (après le cache de 60 s).

## Gotchas
- Playwright pose `navigator.webdriver` et un UA « HeadlessChrome » : sans le contexte « visiteur », rien n'est compté, et c'est le comportement voulu.
- Le compteur part du navigateur parce que les pages sont rendues en cache : il ne compte jamais au rendu serveur. Une fiche ouverte dans deux onglets au même instant, sans cookie encore posé, peut compter deux fois.
