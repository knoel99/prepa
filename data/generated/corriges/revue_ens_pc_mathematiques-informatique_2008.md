# ENS PC — Mathématiques-informatique 2008 · Revue

## Source et couverture

Le fichier `data/sources/annales/ens_pc_mathematiques-informatique_2008/sujet.txt`, lu intégralement, est une notice JSON. Il indique l’origine du cahier commun aux filières MP et PC. Son adresse source correspond à l’entrée « Mathématiques-informatique » de `src/bellecopie/corpus/banques_donnees/ens_informatique_2008.py`.

L’énoncé a été lu sur les sept pages de `data/sources/annales/ens_mp-pc_mathematiques-informatique_2008/sujet.pdf`. La garde porte le code 80.05M, la session 2008 et la mention PC, groupe I, pour les ENS de Paris et de Lyon. Elle indique quatre heures sans calculatrice. L’écrit d’informatique seul est une épreuve distincte.

Les quatre parties comptent respectivement 5, 11, 6 et 7 questions. Les deux versions couvrent les 29 repères de Q1.1 à Q4.7 et les subdivisions internes, notamment les cinq points de Q1.2 et les trois points de Q1.3. Tous les passages utiles sont lisibles sur le scan. Q2.3 suggère des dessins pour la recherche. Les inclusions de boules donnent une preuve complète sans donnée graphique.

La relecture confronte les deux rédactions PC au cahier commun. La revue et des passages du corrigé brut MP-PC déjà présents dans le dépôt ont servi de points de comparaison. Aucun rapport de jury n’a été utilisé.

## Points relevés dans l’énoncé

| Repère | Nature et portée | Traitement retenu |
| --- | --- | --- |
| Q1.3, page 2 | Convention d’indexation, mineure | On suit les indices des colonnes, même si certaines ont les mêmes valeurs. La preuve de terminaison peut ainsi appliquer les deux règles de priorité au cours d’un cycle. |
| Q1.5, page 3 | Second membre incomplet, majeure | La matrice comporte cinq lignes de blocs. Le système rétablit un zéro scalaire pour la comparaison des objectifs et un vecteur nul de taille $n$ pour la positivité du vecteur dual. |
| Q2.7, page 4 | Distinction implicite, mineure | Le recouvrement dans le cube unité fournit deux indices de translation différents. La différence entière est donc non nulle, point indispensable en Q2.8. |
| Q2.11, page 5 | Hypothèse de signe manquante, majeure | Les demi-longueurs doivent être strictement positives. Deux valeurs égales à $-1$ ont un produit égal à $1$ et rendent les contraintes impossibles. |
| Q2.11, page 5 | Estimation universelle fausse, majeure | Le pavé en dimension $n+1$ borne les erreurs avant division par le dénominateur. Le contre-exemple et l’estimation valable figurent dans les deux solutions. |
| Partie 3, page 5 | Domaine de l’infimum et atteinte du seuil, majeurs | On prend des facteurs positifs. Pour un corps symétrique, autoriser les facteurs négatifs donnerait un infimum égal à $-\infty$. L’exemple de l’intervalle ouvert distingue la valeur minimale de la jauge et l’appartenance au corps dilaté au seuil. |
| Q3.5, page 6 | Cas limite, mineur | En dimension un, le pas de la grille reste égal à $1$. L’argument de limite est remplacé par la vérification directe pour le réseau entier. |
| Q4.2, Q4.4, Q4.6 et Q4.7, pages 6 et 7 | Hypothèse de symétrie non reprise, majeure | On conserve la symétrie de la partie 3 pour ces estimations. Deux exemples asymétriques montrent les échecs de la formulation générale. Q4.1, Q4.3 et Q4.5 restent valides sans symétrie. |
| Après Q4.3, page 6 | Dimensions inversées, mineure | Pour $x$ de taille $n$ et $b$ de taille $m$, la matrice du système $Ax\le b$ a $m$ lignes et $n$ colonnes. La possibilité d’implanter l’algorithme est admise. Aucun programme n’est demandé. |
| Q4.5, page 7 | Type des coefficients, mineure | Les multiplicateurs des vecteurs de base sont des entiers scalaires. Les opérations triangulaires et leurs inverses restent entières. |
| Q4.7, page 7 | Intégralité omise, majeure pour le choix de l’indice intermédiaire | On emploie les vecteurs entiers de Q3.1. L’argument de dimension vaut aussi pour des vecteurs réels. La minoration utilisant le coefficient non nul exige une justification supplémentaire, fournie ici par son intégralité. Un contre-exemple réel montre la nécessité de cette précaution. |

## Vérifications mathématiques

**Q1.3 à Q1.5.** Lors du retour de la colonne d’indice maximal dont la présence varie, la forme linéaire est négative sur le second membre. Le développement dans la base précédant la sortie donne au contraire une somme positive. En rang déficient, on normalise les vecteurs séparateurs dans l’espace des colonnes. Dans le système de dualité, le cas du multiplicateur nul utilise la faisabilité des deux problèmes et évite toute division par zéro.

**Q2.1 à Q2.9.** Le calcul intégral passe par un triangle tronqué pour maîtriser les singularités éventuelles sur les axes. La formule des volumes redonne la longueur $2$ en dimension un. Le cas d’égalité du théorème de Minkowski emploie la fermeture et la finitude des points entiers dans un borné. La borne de jauge de Q2.9 se déduit du cas strict par infimum, ce qui couvre aussi les corps ouverts.

**Q2.11.** Le facteur de la dernière division est $1/q$. Avec un même entier $q$ entre $1$ et $N$, la conclusion justifiée pour chaque coordonnée est

$$
\left|\alpha_i-\frac{p_i}{q}\right|\le\frac{1}{qN^{1/n}}.
$$

Pour un entier $N>2^n$, le point $1/(2N)$ est à mi-distance de zéro et de $1/N$. Aucune fraction de dénominateur positif au plus $N$ ne se trouve strictement entre ces deux valeurs. L’erreur minimale sur cette coordonnée dépasse donc la borne imprimée $N^{-1-1/n}$.

**Q3.1 à Q3.6.** Le choix du minimum hors de l’espace déjà engendré autorise des valeurs successives égales. La partition de Q3.4 porte sur les vecteurs dont la première coordonnée est inversible modulo $p$. La borne de taille élimine ensuite les multiples non nuls de $p$. Le facteur d’échelle ramène le déterminant à $1$.

**Q4.1 à Q4.7.** Pour la terminaison, une base de référence reste fixe après le dernier échange de rang inférieur à l’indice retenu. Le minorant des jauges projetées est alors uniforme. En Q4.6, la borne sur la jauge est vérifiée pour les premiers vecteurs jusqu’au rang demandé, ce qui permet de contrôler le minimum correspondant. La comparaison inverse exploite la dernière coordonnée non nulle en Q4.7.

## Contrôles éditoriaux

Les titres, l’avertissement, la signature, les quatre parties, les sections de présentation et de bilan ainsi que l’ordre des 29 solutions ont été contrôlés. Le guide comporte 56 indications, avec une à trois pistes avant chaque solution, 10 encadrés de méthode et 10 encadrés de piège. Le brut ne comporte aucun encadré pédagogique.

Le guide compte 61 986 caractères et le brut 40 829, sauts de ligne compris, soit un rapport de 1,52. La vérification locale par KaTeX a validé les 865 expressions du brut et les 1 011 du guide, dont 96 blocs dans chaque version. Les délimiteurs sont appariés, les lignes de calcul portent chacune une relation principale et les matrices emploient `pmatrix`. L’encodage UTF-8 et l’absence de caractères de contrôle parasites ont été vérifiés.
