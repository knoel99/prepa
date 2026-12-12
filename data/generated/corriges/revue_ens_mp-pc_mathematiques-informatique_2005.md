# ENS MP-PC — Mathématiques-informatique 2005 · Revue

## Verdict

Les 26 questions de l’épreuve ULC 523 sont couvertes dans les deux versions, de Q1.1 à Q4.6, dans l’ordre du sujet. La relecture n’a relevé aucun défaut bloquant ou majeur après vérification des démonstrations et des cas limites.

## Source et figures

Le fichier sujet.txt a été lu en entier. Il contient sept sauts de page et aucun contenu textuel. Les sept pages du PDF numérisé présent dans le même dossier ont donc servi de source pour lire intégralement l’énoncé, les notations, le pseudo-code et les cinq figures. Aucun rapport de jury de la session ne figure parmi les pièces locales de cette épreuve.

| Figure | Vérification et restitution |
| --- | --- |
| 1 — Ensemble majoré par $(1,0,3)$ | L’orientation du repère a été vérifiée sur le scan. Les sommets projetés sont calculés exactement. Les deux corrigés donnent le tableau des coordonnées, l’ordre de parcours et un croquis du contour. |
| 2 — Coloration à trois couleurs | L’exemple du scan illustre la définition. La preuve s’appuie sur la structure des composantes à deux couleurs. |
| 3 — Tournoi à quatre sommets | L’exemple du scan illustre la convention des arcs et des victoires. Le raisonnement s’applique à un tournoi quelconque. |
| 4 — Polygone inscrit | Les angles de la figure sont décrits par leur ordre trigonométrique. La solution traite également les positions du centre qui ne figurent pas sur le dessin. |
| 5 — Polygone circonscrit | Le scan permet d’identifier les arcs conservés. Leur longueur est calculée à partir des équations des tangentes, sans mesure sur l’image. |

## Vérifications mathématiques

- **Q2.5–Q2.7.** Le mélange peut produire un vecteur qui cesse d’être décroissant. L’itération repose sur des inégalités de préfixes maintenues dans l’ordre courant. Le programme du corrigé a été exécuté en fractions exactes sur 630 couples majorés distincts, de dimension 2 à 5, avec vérification de l’invariant, des coefficients de la matrice et de l’atteinte de la cible.
- **Q2.8–Q2.10.** La récurrence sur les colonnes prouve l’existence d’une sélection non nulle sans invoquer un théorème de couplage. Le décompte de la décomposition de Birkhoff inclut la dernière matrice de permutation.
- **Q3.6.** La preuve vérifie les sommes de préfixes après le tri des scores résiduels. Une simulation du pseudo-code a contrôlé les 264 profils admissibles de 2 à 8 sommets, avec vérification à chaque étape de la majoration résiduelle et, en sortie, des arcs et des scores.
- **Q4.3–Q4.4.** La preuve distingue l’aire obtenue par triangulation depuis un centre intérieur de l’aire orientée, valable aussi lorsque le centre est sur le bord ou extérieur. Le cas d’un angle supérieur à $\pi$ est traité avant de conclure sur l’égalité.
- **Q4.5–Q4.6.** Le calcul des arcs repose sur les demi-plans des tangentes. La longueur $h_r$ contient déjà le facteur radial. Les deux minima sont établis pour un nombre de côtés fixé, avec le cas d’égalité et les valeurs minimales.

## Vérifications éditoriales

La numérotation, les en-têtes, les encadrés d’indication, les sections, les blocs mathématiques et l’encodage UTF-8 ont été contrôlés. Les formules des deux versions passent le rendu strict de KaTeX. Le guide compte environ 1,7 fois la longueur du brut. Le dossier de livraison contient les trois fichiers Markdown demandés.
