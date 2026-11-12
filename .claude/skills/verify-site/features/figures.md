# Figures SVG des corrigés (`/figures/corriges/<slug>/<nom>.svg`)

## Sub-features
- Relais même origine vers Django, CSP propre (`default-src 'none'`), `nosniff`, aucun script.

## How to get to it (user POV)
Une figure d'un corrigé, ou « Ouvrir en grand » sous la figure.

## Driving it with Playwright
`parcours.mjs figures` : GET de `q3-projection-orthogonale.svg` de la démo, puis vérification du statut, du type, de la CSP, de `nosniff` et de l'absence de `<script`. Les en-têtes sont écrits dans `figure-entetes.json`.

## Gotchas
- La figure de démo vient de `apps/api/catalog/fixtures/demo/figures/`, semée par `seed_demo`.
