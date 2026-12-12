# ENS PC — Mathématiques-informatique 2007 · Revue du corrigé

## Identification du sujet

Le fichier `data/sources/annales/ens_pc_mathematiques-informatique_2007/sujet.txt`, lu intégralement, contient une notice de provenance. Son champ `lien_source` correspond à l’entrée Mathématiques-informatique MP-PC du registre `src/bellecopie/corpus/banques_donnees/ens_informatique_2007.py`.

Les huit pages du sujet commun ont été lues sur le fac-similé local `data/sources/annales/ens_mp-pc_mathematiques-informatique_2007/sujet.pdf`. La première page porte la référence 70.05M, la session 2007, la durée de quatre heures et la mention PC, groupe I, pour les ENS de Paris et Lyon. La dernière question est la 8.3, page 8. Aucun rapport de jury n’a été utilisé.

## Couverture

Les huit parties comptent respectivement 4, 4, 4, 9, 4, 7, 3 et 3 réponses. Les numéros 1.1, 1.2, 4.2, 4.3 et 4.4 introduisent des sous-questions. Chaque sous-question possède son propre titre et sa propre solution, soit **38 solutions dans chaque version**. Les principes des algorithmes sont exposés en prose conformément à la note de la page 2.

## Relecture mathématique

La vérification porte sur les deux corrigés rédigés pour la filière PC. Les points suivants distinguent les précisions apportées au texte du sujet et les contrôles des démonstrations.

- **Q2.1, lecture du scan.** Les barres du mot ont été vérifiées sur un agrandissement de la page 2. Les sept suppressions détaillées dans le guide laissent, dans l’ordre, les lettres de positions $1,6,13,18,19$ du mot initial. On obtient $a\bar b aab$. La longueur passe de 19 à 5.
- **Q2.2 à Q2.4, unicité et coût.** La rencontre de deux réductions en un pas ne garantit pas que leur descendant commun soit déjà réduit. La récurrence est appliquée séparément aux deux mots plus courts. La pile conserve la réduction du préfixe et atteint le coût linéaire optimal dans le pire cas.
- **Q3.1, portée de la notation.** Le sujet définit le produit sur les mots réduits, puis demande une identité pour des mots quelconques. Les deux versions explicitent l’emploi de la formule de réduction de la concaténation dans cette identité. Le neutre de la loi de groupe est vérifié sur les mots réduits.
- **Q4.2 et Q4.3, preuve de liberté.** Le changement de générateurs de Q4.2.1 est contrôlé dans les deux sens. Les deux mots de Q4.2.2 ont un compte signé nul en $a$, ce qui exclut la surjectivité. Dans le diagramme de Q4.3.1, les images des lettres donnent des vecteurs de base. On utilise ensuite la surjectivité de l’application linéaire sur l’espace réel.
- **Q4.4 et Q5, simplifications possibles.** En Q4.4.2, des indices consécutifs distincts empêchent deux blocs de puissances de $b$ de se rejoindre. La factorisation de Q5.1 est littérale. En Q5.3, la récurrence raccourcit le conjugateur et garde le mot central cycliquement réduit. En Q5.4, le test de rotation porte sur les facteurs centraux de même longueur et traite le mot vide séparément.
- **Q6.6 et Q6.7, indépendance des générateurs.** La lecture qui oublie les arêtes de l’arbre attribue un symbole distinct à chaque arête restante. Elle fournit un inverse à gauche du morphisme surjectif et établit l’absence de relation.
- **Q6.7 et Q7.2, cas du rang zéro.** Les définitions initiales supposent les alphabets et les bases non vides. Un arbre ou une liste de générateurs tous vides donne le groupe trivial. Les corrigés signalent l’extension usuelle $F(\varnothing)=\{1\}$, avec la base vide.
- **Q7.1 à Q7.3, fusions et complexité.** Le relèvement d’un lacet raccorde aussi le point de base. La preuve sur le bouquet initial efface seulement les retours sur une même arête. Elle précise pourquoi deux lettres d’un générateur réduit de longueur deux donnent des arêtes distinctes. Pour $n$ mots de longueur totale $N$, le temps $O(n+N^2)$ inclut les recherches de conflits, les fusions et l’écriture des éléments de base.
- **Q8.1 à Q8.3, injectivité.** La preuve matricielle utilise les intérieurs disjoints des quatre régions. L’ordre d’action des matrices est vérifié de droite à gauche. Pour les séries, les puissances négatives contribuent avec leur signe. La longueur du mot visé impose une lettre par facteur, même si une même lettre revient dans des blocs non voisins.

## Figures et limites

La notice PC ne contient aucune figure. Le diagramme de la page 4 et les deux figures du PDF commun sont lisibles. La figure 1, page 5, permet de vérifier que deux arêtes étiquetées $a$ issues de $s_2$ mènent à des sommets différents. Le guide s’en sert pour illustrer la nécessité de l’hypothèse de Q6.1. La figure 2, page 8, confirme les régions définies par les inégalités de la page 7. **Aucune donnée graphique n’a dû être estimée.**

## Contrôles de forme

Les repères et l’ordre des solutions concordent dans les deux versions. Le guide comporte 69 indications et huit rappels de cours. Il dépasse le double de la longueur du brut en caractères. Un délimiteur de bloc en Q8.1 a été corrigé lors de la relecture. Les tableaux du guide ont été adaptés au rendu local, puis les formules et les 38 solutions repliables ont été contrôlées avec le moteur du dépôt.
