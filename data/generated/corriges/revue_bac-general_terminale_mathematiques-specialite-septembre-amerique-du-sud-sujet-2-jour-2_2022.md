# Bac général Terminale — Mathématiques (spécialité) (septembre) — Amérique du Sud sujet 2, jour 2 2022 · Revue

## Périmètre

Rédaction à partir des cinq pages de l’épreuve 22-MATJ2AS1, lues intégralement dans `sujet.txt`. Les deux corrigés couvrent les quatre exercices, soit 36 solutions en comptant séparément les sous-questions lettrées. Les numéros et les lettres reprennent ceux de l’énoncé. Le repère Q1 désigne la question unique de l’exercice 1, partie C, qui est sans numéro dans le sujet.

## Limites de l’extraction texte

- **Page 2, exercice 1.** La barre de l’événement contraire disparaît dans le texte. La définition permet de rétablir $\overline D$. L’arbre pondéré est construit à partir des proportions par chaîne, des taux de défaut et de leurs compléments.
- **Page 3, exercice 2.** La courbe de $f$ est absente de l’extraction. Le tracé a été consulté dans le PDF du dépôt. Les tableaux et le point d’inflexion sont obtenus par le calcul, en étudiant les signes de $g$ et de $f''$.
- **Page 5, exercice 3, question 6.b.** L’extraction décrit les variables. Le canevas du programme figure en image dans le PDF local, qui donne le nom `population(S)`, les initialisations et l’ordre des lignes. La condition de boucle et les mises à jour se déduisent du seuil demandé et de la relation de récurrence.
- **Page 5, exercice 4.** Le dessin du triangle et du repère est absent de l’extraction. Il a été consulté dans le PDF local. Les directions, longueurs et angles sont établis à partir des coordonnées énoncées.

## Vérifications mathématiques

- **Exercice 1.** Les trois chemins menant à un défaut ont pour probabilités $0{,}005$, $0{,}0015$ et $0{,}008$. Leur somme vaut $0{,}0145$. Les probabilités binomiales ont été recalculées avant arrondi. Les tailles 11 et 12 donnent respectivement $0{,}8516$ et $0{,}8392$ à quatre décimales pour un lot sans défaut. La décroissance de cette probabilité justifie la taille maximale de 11.
- **Exercice 2.** Les calculs donnent $g(4{,}92)>0$ et $g(4{,}93)<0$. La continuité et la stricte décroissance sur la branche issue de $e$ justifient l’encadrement d’amplitude $0{,}01$. Le signe transféré à $f'$ donne les variations et le changement de signe de $f''$ en 2 justifie l’inflexion.
- **Exercice 3.** Le calcul de la suite par récurrence et par sa formule explicite donne le même résultat. Les rangs 37 et 38 donnent des effectifs d’environ $1\,020{,}28$ et $1\,018{,}25$. La Q6.a autorise l’égalité au seuil et la Q6.b demande de passer strictement en dessous. Au seuil de 1 900, l’arrêt strict donne 2 et l’arrêt inclusif donne 1. Le programme emploie le coefficient exact $9/10$ pour éviter que des arrondis successifs figent l’effectif près de 1 000. Les deux tests d’arrêt ont été vérifiés avec le premier flottant strictement supérieur à 1 000 et avec un seuil rationnel encore plus proche.
- **Exercice 4.** Le milieu $I(4;4;2)$ est obtenu avec le paramètre $t=4$ de la droite $(DE)$. Le calcul direct de la norme de $\overrightarrow{AI}$ confirme la hauteur $4\sqrt 3$ et l’aire $8\sqrt 6$. Le produit scalaire donne un angle de $44{,}4^\circ$ à la précision demandée. Les coordonnées de $H$ satisfont l’équation du plan et le vecteur $\overrightarrow{OH}$ est colinéaire à la normale, ce qui donne la distance $\frac{5\sqrt 6}{3}$.

## Contrôle de la forme

Les en-têtes, les sections, les 36 solutions et le découpage des relations en bloc ont été vérifiés. Le guide comprend 50 indications, avec au moins une indication avant chaque solution. Il mesure 2,04 fois la longueur du brut en nombre de caractères. Le rendu KaTeX des formules et des trois tableaux a été contrôlé localement dans les deux versions.
