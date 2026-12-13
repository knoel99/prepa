# Revue du corrigé — BEL BL — Mathématiques (oral, tronc commun) — 13 juin, planche 2 2024

## Lecture du sujet

Les deux versions ont été rédigées à partir du fichier `sujet.txt` de la planche, lu en entier. La relecture porte sur ces deux rédactions originales.

Deux difficultés de mise en page ont été levées en consultant le PDF du même dossier.

- **Exercice 1, (2).** L’extraction juxtapose les chiffres dans l’ordre « 31 ». Le PDF place le 1 au numérateur et le 3 au dénominateur. La probabilité demandée est donc bien $1/3$.
- **Exercice 2.** L’extraction remplace le symbole $\ne$ par « 6= » et disperse les indices des sommes sur plusieurs lignes. La forme développée confirme que le dénominateur est la différence entre $n\sum_k x_k^2$ et le carré de la somme des abscisses. L’énoncé suppose cette différence non nulle.

Aucune question ne dépend d’une figure. Les neuf questions et sous-questions sont traitées dans l’ordre du sujet.

## Vérifications mathématiques

| Repère du corrigé | Repère du sujet | Point contrôlé |
|---|---|---|
| Q1 | Ex. 1 (1) | L’intervalle est inclus dans l’événement de conditionnement. La division par la probabilité de dépasser 1 décale les deux seuils de la même quantité. |
| Q2 | Ex. 1 (2) | Au seuil proposé, l’exponentielle vaut $2/3$. La répartition vaut donc $1/3$. Sa stricte croissance sur les réels positifs assure l’unicité du premier tercile. |
| Q3 | Ex. 1 (3) | La moyenne et la variance valent 1. L’inclusion dans l’événement de déviation absolue permet d’appliquer Bienaymé-Tchebychev pour tout $x>0$ sans calculer la probabilité demandée. |
| Q4 | Ex. 1 (4) | Le paramètre redevient quelconque. Les deux extractions de racine préservent l’équivalence sur le support de $X$. Les deux branches se raccordent en 0 et le seuil $t=2$ redonne $F_X(1)$. |
| Q5 | Ex. 2 (1a) | Le sens des inégalités est inversé pour les abscisses négatives. Les abscisses nulles ne nécessitent aucune division. |
| Q6 | Ex. 2 (1b) | Les points $(1,2)$ et $(2,2)$ respectent les contraintes. Avec les multiplicités proposées, le dénominateur vaut $n-1$ et le numérateur est nul. |
| Q7 | Ex. 2 (2a) | La première puissance est $z$ et la dernière est $z^n$. Seul $z=1$ est exclu pour la division. |
| Q8 | Ex. 2 (2b) | La raison complexe est différente de 1 pour tout $n\ge 2$. Sa puissance $n$-ième vaut 1, ce qui annule la somme géométrique. |
| Q9 | Ex. 2 (2c) | Les produits d’indices $k$ et $n-k$ sont opposés. Le point d’indice $n$ et, pour $n$ pair, celui d’indice $n/2$ ont une ordonnée nulle. Le cas $n=2$ est donc inclus. |

## Contrôle des deux versions

Les neuf solutions de chaque version aboutissent aux mêmes résultats. Le guidé contient 17 indications, avec une ou deux pistes avant chaque solution. Il mesure 12 961 octets contre 6 221 pour le brut, soit environ 2,08 fois sa taille.

Les formules des deux corrigés ont été vérifiées localement avec KaTeX. Les 55 blocs de calcul présentent chacun une seule relation principale. Les délimiteurs sont appariés et les trois fichiers sont en UTF-8, sans caractère de contrôle parasite.

**Aucune question omise et aucune ambiguïté de lecture en suspens.**
