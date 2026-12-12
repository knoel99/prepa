# Bac général Terminale — Mathématiques (spécialité) (septembre) — Amérique du Sud sujet 1, jour 1 2022 · Revue

## Périmètre

Les cinq pages du fichier `sujet.txt` de l’épreuve `22-MATJ1AS1` ont été lues intégralement. Les deux versions sont une rédaction originale suivie d’une relecture. Chacune couvre les quatre exercices avec 23 sections de solution et 39 réponses en comptant les sous-questions lettrées. L’unique question de la partie C de l’exercice 1, sans numéro dans l’énoncé, porte le repère Q1 dans cette partie.

## Limites de l’extraction texte

| Emplacement | Élément absent ou altéré dans le texte | Traitement dans les corrigés |
| --- | --- | --- |
| Exercice 1, partie A, page 2 | Barre du symbole de l’événement contraire | Les événements contraires sont notés avec une barre. L’arbre pondéré est construit à partir des probabilités de l’énoncé et complété en Q3. |
| Exercice 2, Q1 b, page 3 | Gabarit Python sous forme d’image | La lecture du PDF du dépôt a permis de retrouver l’initialisation, le début de la boucle à l’indice 1 et l’affectation à compléter. Le code rendu conserve cette structure. |
| Exercice 3, partie B, Q2, page 4 | Figure de la courbe et de la corde | Les coordonnées des deux points sont obtenues avec la définition de la fonction et le zéro trouvé dans la partie A. L’équation de droite et la propriété des cordes d’une fonction concave donnent la réponse par calcul. |
| Exercice 4, page 5 | Dessin du parallélépipède et flèches vectorielles de Q2 dégradées | Les arêtes du parallélépipède et les coordonnées données suffisent à reconstruire les sommets utiles. La colinéarité de $\overrightarrow{HM}$ et $\overrightarrow{HG}$, puis le produit scalaire de $\overrightarrow{AM}$ et $\overrightarrow{CM}$, sont écrits avec leurs notations vectorielles. |

## Vérifications mathématiques

- **Exercice 1.** La somme des deux chemins de dysfonctionnement donne $0{,}00525$. La probabilité conditionnelle de Q2 b s’arrondit à $0{,}662$. Pour cinq tirages, les valeurs d’un seul dysfonctionnement et d’au moins un s’arrondissent respectivement à $0{,}0257$ et $0{,}0260$. La probabilité d’au moins un dysfonctionnement vaut environ $0{,}06614$ pour 13 tirages et $0{,}07104$ pour 14. La croissance de cette probabilité avec le nombre de tirages confirme le seuil strict.
- **Exercice 2.** La fonction Python des deux versions a été vérifiée localement aux rangs 0 à 7, avec la formule exacte $u_p=5(4/5)^{2^p}$ déduite de l’expression de $v_p$. La preuve par continuité conserve la borne $4$, qui exclut la racine $5$ de l’équation de limite.
- **Exercice 3.** Les évaluations de $g$ aux deux centièmes retenus donnent environ $0{,}02427$ puis $-0{,}02419$. La stricte décroissance sur $[1\,;+\infty[$ donne l’unicité. La dérivée seconde négative justifie que la corde se trouve sous la courbe sur $[1\,;\alpha]$.
- **Exercice 4.** Les deux valeurs de $k$ trouvées annulent le produit scalaire et appartiennent au segment paramétré. Les calculs par les deux bases donnent une aire de $\sqrt{70}$ pour la face $AMC$ et un volume de 5. La distance a aussi été vérifiée par projection. Le vecteur de coordonnées $(3\,;-5\,;6)$ est orthogonal à $\overrightarrow{AM}$ et $\overrightarrow{AC}$. En substituant la droite issue de $D$ de cette direction dans l’équation du plan, on obtient le paramètre $\frac{3}{14}$. La distance est ainsi $\frac{3}{14}\sqrt{70}$, qui vaut $\frac{15}{\sqrt{70}}$ et s’arrondit à $1{,}8$ au dixième.

## Contrôles de forme

Les deux versions comportent la présentation, le bilan et les en-têtes demandés. Le guide place 35 indications avant les solutions et atteint environ 2,23 fois la taille du brut en caractères. Les blocs mathématiques sont appariés et portent une seule relation par ligne. Les trois fichiers sont encodés en UTF-8 avec des sauts de ligne simples.
