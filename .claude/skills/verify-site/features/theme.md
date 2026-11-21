# Thème clair/sombre

## Sub-features
- Trois choix (Système, Clair, Sombre), mémorisés dans le cookie `theme` (`apps/web/src/lib/theme.ts`). Clair et Sombre posent `data-theme` sur `<html>` ; Système n'en pose pas et suit `prefers-color-scheme`.
- `globals.css` écrit les jetons sombres deux fois : `:root[data-theme="dark"]` (choix forcé) et `:root:not([data-theme="light"])` sous `@media (prefers-color-scheme: dark)`. Les deux doivent donner les mêmes couleurs.
- `<meta name="theme-color">` : une couleur pour un choix forcé, deux (par `media`) pour Système.

## How to get to it (user POV)
Choisir Sombre dans le pied de page (ou le menu téléphone), ou régler le système en sombre.

## Driving it with Playwright
`parcours.mjs theme` ouvre `/methode` trois fois : préférence système sombre sans cookie, préférence claire avec le cookie `theme=sombre`, préférence claire sans cookie. Il lit les jetons déclarés par le bloc `data-theme="dark"`, calculés sur `<html>`, et vérifie qu'ils sont identiques dans les deux premiers cas, que le fond sombre diffère du fond clair, et que le `theme-color` du choix Sombre est le fond affiché.

## Gotchas
- Le parcours pose le cookie directement : c'est l'état que le sélecteur laisse après un clic, relu par le serveur à la requête suivante.
