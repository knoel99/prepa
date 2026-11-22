# Thème clair/sombre

## Sub-features
- Trois choix (Système, Clair, Sombre), gardés dans le navigateur (`localStorage`, clé `theme`, `apps/web/src/lib/theme.ts`). Un seul sélecteur, réglage « Thème » du menu latéral (☰). Clair et Sombre posent `data-theme` sur `<html>` ; Système n'en pose pas et suit `prefers-color-scheme`.
- Le script inline du `<head>` (`SCRIPT_THEME`) repose le choix avant la première peinture : pas de flash, et le serveur n'a rien à lire. Le site ne pose aucun cookie ; les pages sans paramètres sont statiques (ISR).
- `globals.css` écrit les jetons sombres deux fois : `:root[data-theme="dark"]` (choix forcé) et `:root:not([data-theme="light"])` sous `@media (prefers-color-scheme: dark)`. Les deux doivent donner les mêmes couleurs.
- `<meta name="theme-color">` : deux méta (par `media`) servies par le layout ; un choix forcé leur donne la même couleur, celle du fond affiché.

## How to get to it (user POV)
Ouvrir ☰, choisir Sombre dans « Thème », ou régler le système en sombre.

## Driving it with Playwright
`parcours.mjs theme` ouvre `/methode` avec la préférence système sombre, puis claire ; puis, en préférence claire, ouvre le menu latéral, clique Sombre et recharge la page. Il lit les jetons déclarés par le bloc `data-theme="dark"`, calculés sur `<html>`, et vérifie qu'ils sont identiques entre système sombre et Sombre choisi, que le fond sombre diffère du fond clair, que le bouton Sombre est pressé après rechargement, que les `theme-color` valent le fond affiché, et que le contexte du navigateur n'a reçu aucun cookie.

## Gotchas
- Le choix vit dans le stockage du contexte Playwright : chaque contexte neuf repart de Système.
