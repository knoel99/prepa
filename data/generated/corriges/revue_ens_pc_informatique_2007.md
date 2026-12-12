# Revue — ENS PC — Informatique 2007

## Source et périmètre

Le fichier `data/sources/annales/ens_pc_informatique_2007/sujet.txt` a été lu en entier. Il contient une notice de provenance qui rattache la filière PC au cahier commun MP-PC. Le registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2007.py` donne la même référence pour l’épreuve d’informatique.

L’extraction `data/sources/annales/ens_mp-pc_informatique_2007/sujet.txt` ne contient que des sauts de page. Les huit pages du scan `data/sources/annales/ens_mp-pc_informatique_2007/sujet.pdf` ont donc été lues intégralement. La garde porte le code 70.04M et identifie le groupe I de PC, ENS de Paris et Lyon, session 2007. L’épreuve dure quatre heures sans calculatrice. Le titre du problème est *Graphes et jeux à deux joueurs*.

La revue porte sur les deux rédactions PC confrontées au scan. Le corrigé commun MP-PC déjà présent dans le dépôt a aussi servi de contrôle indépendant. Aucune appréciation n’est attribuée au jury.

## Couverture et figures

Les deux versions suivent les 35 questions terminales et isolent en Q2.8 la vérification de l’arène et de la condition de gain demandée avant Q2.8.1. Elles contiennent donc chacune **36 solutions**. Les énoncés 2.1, 2.6 et 2.11 introduisent leurs sous-questions. La conclusion de positionnalité de 2.6 est donnée à la fin de Q2.6.2.

| Repère | Lecture et vérification |
|---|---|
| Q1.2, figure 1, page imprimée 3 | Huit arêtes pondérées. Les diagonales sont $3\to1$ de poids $-1$ et $2\to4$ de poids 2. Le sens de chacune des arêtes horizontales a été vérifié sur le scan agrandi. |
| Q2.1.1 et Q2.1.2, figure 2, page imprimée 4 | Le cercle 1 a deux sorties. Les carrés 0 et 2 reviennent chacun en 1. La visite initiale de 0 compte dans la première condition. |
| Q2.14, arène colorée, page imprimée 6 | Sept sommets et quinze arêtes. Les lettres utilisées dans les deux corrigés repèrent la position des sommets sur le dessin. Elles distinguent notamment les deux sommets de couleur 2 et les deux sommets de couleur 3. |

Les figures manquent dans les fichiers texte. Le scan local permet de lire tous les poids, propriétaires, couleurs et sens de parcours utiles. **Aucune réponse graphique ne reste indéterminée.**

## Points de fond et corrections

| Question | Nature et gravité | Traitement retenu |
|---|---|---|
| Q1.4 | Lacune majeure de l’hypothèse sur les poids | La condition (2) n’impose pas la finitude du poids d’une arête présente. La preuve par remplacement est donnée pour un optimum fini. Un contre-exemple acyclique réfute l’assertion sans cette hypothèse. |
| Q1.9 | Insuffisance majeure des données dans le cas infini | Deux graphes de même matrice peuvent exiger des listes différentes. Les deux versions donnent la reconstruction pour une distance finie, le résultat sous la convention des poids d’arêtes finis et la solution avec l’adjacence supplémentaire. |
| Q1.9 | Précision de preuve apportée à la relecture | La diagonale nulle est ignorée. Le chemin témoin est choisi sans répétition par Q1.1 avant d’appliquer Q1.4 aux suffixes. Les dates de découverte empêchent un circuit de pointeurs de poids nul. |
| Q2.8 à Q2.8.3 | Précision de domaine et correction de formulation | Une boucle existe sur un sommet diagonal du rectangle, donc pour une coordonnée commune au plus égale à $\min(a,b)$. Elle conserve $z$. La quantité qui décroît strictement hors des boucles est $x+y$, car le changement de tour peut augmenter $z$. |
| Q2.11 à Q2.13 | Justification de la stratégie adverse | La caractérisation de l’attracteur positif est prouvée dans les deux sens. C’est sa réciproque qui permet d’imposer une baisse d’indice à chaque départ de la cible. |
| Q2.15 à Q2.20 | Contrôle de la portée des stratégies | La réunion par priorité traite aussi les parties où 0 joue un nombre fini de fois. Les sorties des sous-arènes sont vérifiées selon leur propriétaire. En Q2.20, la positionnalité dans l’arène restreinte justifie le test contre les adversaires positionnels. |

## Contrôles locaux

- **Q1.2.** L’énumération des chemins sans répétition à partir de la matrice de la figure 1 restitue les seize coefficients de la matrice à deux arêtes au plus et les seize distances finales.
- **Q1.10.** Sur les 15 625 affectations des six poids hors diagonale à trois sommets dans $\{-2,-1,0,1,\infty\}$, le test diagonal concorde avec l’examen direct des cycles simples.
- **Q2.8.** Les 12 800 positions ayant leurs deux premières coordonnées entre 1 et 80 et les deux valeurs possibles de $z$ ont été évaluées par récurrence sur les coups légaux. Les gagnants concordent avec les deux classes de Q2.8.3. Le multiplicateur proposé en Q2.8.1 donne bien une position de $\gamma$ nul.
- **Q2.6 et Q2.12–Q2.13.** Les stratégies par rang ont été testées contre tous les choix adverses positionnels sur les 21 952 configurations à trois sommets obtenues en faisant varier les listes de successeurs non vides, les propriétaires et la cible. Ces essais complètent les preuves pour des parties adverses quelconques.
- **Q2.14.** Les 27 stratégies de 0 et les 4 stratégies de 1 donnent 108 couples. L’examen des cycles atteints depuis chaque départ confirme les régions $\{a,d,e\}$ pour 0 et $\{b,c,f,g\}$ pour 1, ainsi que les deux stratégies communes.
- **Forme.** Même numérotation et mêmes quatre blocs de pseudo-code dans les deux versions. Le guide comporte 61 indications réparties à raison d’une à trois par question avant la solution. Il mesure environ 2,30 fois la longueur du brut en caractères. Les en-têtes, les bilans, l’appariement des délimiteurs mathématiques, les matrices et l’absence de caractères de contrôle parasites ont été contrôlés.
