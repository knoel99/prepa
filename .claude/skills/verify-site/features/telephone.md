# Lecture au téléphone

Le parcours ouvre aussi le menu Formats puis clique Markdown et Lecture à 344 px. Ces clics
doivent fonctionner normalement au-dessus de la barre Sommaire, sans clic forcé ni
injection de style. Une superposition peut être invisible dans les tests unitaires.

## Sub-features
- La copie tient dans la largeur : formules, tableaux et code défilent dans leur cadre, pas la page.

## How to get to it (user POV)
Ouvrir un corrigé sur un écran de 344 px.

## Driving it with Playwright
`parcours.mjs telephone` : viewport de 344×800, corrigé brut de la démo, attente du rendu KaTeX, puis comparaison `scrollWidth <= innerWidth`. Il ouvre ensuite le Sommaire (titres relevés sur la copie rendue, `rendreCopie`) et vérifie qu'un lien rejoint l'ancre du titre.

## Gotchas
- Ce parcours remplace avantageusement les tests qui lisent `globals.css` déclaration par déclaration (`htmlCopie.test.ts`) : il mesure le résultat, pas le CSS.
