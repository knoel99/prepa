# ENS MP-PC — Mathématiques-informatique 2008 · Revue

## Sources et périmètre

Le fichier sujet.txt a été lu intégralement. Il ne restitue que l’interdiction des calculatrices et des sauts de page. Le corrigé s’appuie donc sur la lecture des sept pages de sujet.pdf, conservé dans le même dossier. Les 29 questions et leurs sous-questions sont lisibles sur le scan. Q2.3 suggère de faire des dessins au brouillon. Sa preuve repose sur des inclusions de boules et ne demande aucune lecture graphique.

La relecture porte sur les deux versions originales et les compare au sujet numérisé. Le dossier de l’épreuve contient le sujet, sans rapport de jury ni copie source. Les exemples du dépôt ont servi de gabarits éditoriaux.

## Écarts et précisions de l’énoncé

| Repère | Nature et gravité | Traitement dans les corrigés |
| --- | --- | --- |
| Q1.3 | Convention d’indexation, mineure | Les bases sont repérées par leurs indices, y compris pour des colonnes égales. La preuve de terminaison repère le plus grand indice dont la présence varie dans un cycle et examine son départ puis son retour. |
| Q1.5 | Bloc manquant dans le système, majeure | Le second membre imprimé a quatre blocs pour cinq lignes de blocs. La ligne de l’écart entre objectifs reçoit le zéro scalaire et la ligne de signe reçoit le zéro vectoriel de dimension $n$. |
| Q2.7 | Distinction des points implicite, mineure | Le dénombrement donne deux translatés distincts, donc une différence entière non nulle. C’est cette conclusion qui est utilisée en Q2.8. |
| Q2.11 | Hypothèse de signe manquante et borne fausse, majeures | Les demi-longueurs du pavé doivent être positives. Pour $N>2^n$ entier et $\alpha_1=1/(2N)$, toutes les fractions de dénominateur au plus $N$ sont à distance au moins $1/(2N)$ de $\alpha_1$. Le théorème de Minkowski donne la borne $1/(qN^{1/n})$ sur l’erreur, pour un dénominateur commun $1\le q\le N$. |
| Partie 3, Q3.1 | Facteurs positifs et atteinte du seuil, majeures pour la définition littérale | L’infimum porte sur $\lambda>0$. La symétrie rendrait l’infimum égal à $-\infty$ si les facteurs négatifs étaient autorisés. Pour un corps ouvert, le seuil de dilatation peut rester une borne inférieure stricte. Le minimum des valeurs de jauge sur les points entiers pertinents est, lui, atteint. |
| Q3.5 | Dimension limite, mineure | En dimension $1$, le pas de la grille imprimée reste égal à $1$ et la limite admise ne s’applique pas. Un intervalle symétrique de longueur inférieure à $1$ admet directement $\mathbb Z$ comme réseau admissible de déterminant $1$. |
| Q4.2, Q4.4, Q4.6 et Q4.7 | Symétrie non répétée dans les hypothèses de la partie 4, majeure | Les preuves poursuivent l’étude des corps symétriques. Les deux corrigés donnent des contre-exemples à ces formulations pour des jauges asymétriques et précisent les résultats qui valent pour toute jauge. |
| Q4.5 | Coquille de type, mineure | Les coefficients $\mu_{i,j}$ sont des entiers scalaires, comme l’exige leur rôle dans la combinaison linéaire. |
| Q4.7 | Intégralité implicite, majeure pour le raisonnement demandé | Les $x_j$ sont choisis parmi les vecteurs entiers produits en Q3.1. Un exemple montre que, pour des vecteurs réels satisfaisant seulement les conditions de jauge et d’indépendance, l’inégalité intermédiaire peut échouer. |
| Après Q4.3 | Dimensions des matrices, mineure | Avec $x\in\mathbb R^n$ et $b\in\mathbb Z^m$, le système $Ax\le b$ demande une matrice $A$ de taille $m\times n$. L’implantation mentionnée est admise par le sujet. Aucune question ne demande de code. |

## Vérifications mathématiques

- **Partie 1.** L’anti-cyclage est vérifié sur une suite de bases indicées. Dans la preuve de polyédralité, les formes séparatrices sont normalisées dans l’espace des générateurs, ce qui traite les rangs déficients. La dualité distingue le multiplicateur d’objectif nul et le cas strictement positif.
- **Partie 2.** Le calcul des volumes vérifie le cas de base en dimension $1$. Les passages à l’adhérence et au cas d’égalité de Minkowski utilisent respectivement une boule intérieure et la finitude des points entiers dans un borné. La preuve d’approximation vérifie le déterminant, puis l’exclusion de $q=0$.
- **Partie 3.** Le choix glouton fournit à la fois l’indépendance et la caractérisation de chaque minimum. L’argument par moyenne compte des classes disjointes. Les congruences font échapper au dénombrement seulement les vecteurs dont toutes les coordonnées sont multiples de $p$, que la borne de taille élimine hors de l’origine.
- **Partie 4.** L’invariant de réduction est conservé lors du recul de l’indice. Pour la terminaison, le quotient par un préfixe fixé donne une borne inférieure uniforme sur la jauge des vecteurs projetés non nuls du réseau. Les comparaisons finales contrôlent les deux sens de l’estimation des minima.

## Vérifications de forme

Les deux versions suivent les 29 repères imprimés, de Q1.1 à Q4.7. Le guidé contient 53 encadrés d’indication. Il représente 1,59 fois la longueur du brut en caractères et 1,68 fois sa longueur en mots séparés par des espaces. Les en-têtes, les sections obligatoires, les 164 blocs de formule et l’encodage UTF-8 ont été contrôlés.

Le contrôle local par KaTeX a validé toutes les formules. Dans les blocs, la vérification porte sur l’unicité de la relation principale par ligne.
