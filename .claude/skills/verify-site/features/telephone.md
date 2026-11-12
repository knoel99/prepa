# Lecture au téléphone

## Sub-features
- La copie tient dans la largeur : formules, tableaux et code défilent dans leur cadre, pas la page.

## How to get to it (user POV)
Ouvrir un corrigé sur un écran de 375 px.

## Driving it with Playwright
`parcours.mjs telephone` : viewport de 375×800, corrigé brut de la démo, attente du rendu KaTeX, puis comparaison `scrollWidth <= innerWidth`.

## Gotchas
- Ce parcours remplace avantageusement les tests qui lisent `globals.css` déclaration par déclaration (`htmlCopie.test.ts`) : il mesure le résultat, pas le CSS.
