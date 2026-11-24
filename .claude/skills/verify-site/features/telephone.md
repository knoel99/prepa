# Lecture au téléphone

Le parcours ouvre aussi le menu Formats puis clique Markdown et Lecture à 344 px. Ces clics
doivent fonctionner normalement au-dessus de la barre Sommaire, sans clic forcé ni
injection de style. Une superposition peut être invisible dans les tests unitaires.

## Sub-features
- La copie tient dans la largeur : formules, tableaux et code défilent dans leur cadre, pas la page.
- Sous 1280 px, le sommaire est un tiroir fermé, ouvert par le bouton « Sommaire » collant ; le menu Formats déplié passe au-dessus de cette barre.
- Sous 640 px, la navigation Sujet / Rapport / Corrigé IA / Prompt de la fiche passe en grille.
- Catalogue sous 480 px : les puces de rubrique (Catégorie, Concours, Filière, Matière, Session, Documents) perdent leur chevron ; à 390 px, elles et le bouton rond tiennent sur deux lignes.
- Menu latéral ☰ (`<dialog>`) et accueil à 320 px : voir `accueil.md` (`telephoneAccueil`).

## How to get to it (user POV)
Ouvrir un corrigé sur un écran de 344 px.

## Driving it with Playwright
`parcours.mjs telephone` : viewport de 344×800, corrigé brut de la démo, attente du rendu KaTeX, puis comparaison `scrollWidth <= innerWidth`. Avant chaque clic du menu Formats (Markdown, puis Lecture), il vérifie avec `elementFromPoint` que le centre du lien appartient au lien : rien ne le recouvre. Il ouvre ensuite le Sommaire (titres relevés sur la copie rendue, `rendreCopie`) et vérifie qu'un lien rejoint l'ancre du titre.

## Gotchas
- Ce parcours remplace avantageusement les tests qui lisent `globals.css` déclaration par déclaration (`htmlCopie.test.ts`) : il mesure le résultat, pas le CSS.
