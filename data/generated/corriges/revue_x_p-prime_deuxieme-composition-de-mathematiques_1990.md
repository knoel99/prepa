# X-ENS P prime — Deuxième composition de mathématiques 1990 · Revue

## Identification du sujet

Le fichier `data/sources/annales/x_p-prime_deuxieme-composition-de-mathematiques_1990/sujet.txt`, lu intégralement, contient la notice de la composition commune aux options M′ et P′. Il ne reproduit aucune question. La référence UPS `m90xm2` et l’identifiant `123d3d2006fad55d0649` concordent avec l’entrée de la deuxième composition commune dans `src/bellecopie/corpus/banques_donnees/x_mathematiques_1990.py`.

La transcription `sujet.txt` et les trois pages du fac-similé `sujet.pdf` ont été lues dans le dossier local `data/sources/annales/x_m-prime-p-prime_deuxieme-composition-de-mathematiques_1990/`. La garde, page 112, attribue les parties I et II à P′ pour une durée de quatre heures. La page 114 réserve explicitement la partie III à M′.

Les deux corrigés traitent la question préliminaire, non numérotée dans le sujet et repérée **Q0** pour conserver le gabarit, puis Q1 à Q8 dans l’ordre du fac-similé. Les 22 sous-questions lettrées sont présentes. Q5 est sans subdivision. Les questions 9 à 12 sont hors du programme de travail indiqué pour P′.

## Lecture du fac-similé

| Repère | Difficulté de transcription | Lecture retenue et incidence |
|---|---|---|
| Garde et préambule | La liste des parties et plusieurs inégalités sont brouillées. | L’option P′ s’arrête à Q8c. L’espace est complexe de dimension $n\ge 2$. La sous-algèbre peut ne pas contenir l’identité. |
| Q1 à Q3 | Des accents circonflexes et des lettres calligraphiques sont détachés. | L’évaluation $\widehat e$ est définie sur $\mathcal A$. En Q3c, la multiplication à gauche reste celle de tous les éléments de $\mathcal A$. |
| Q2d et Q4 | La lettre de Q2d et les indices des hyperplans et des formes sont mal reconnus. | Le noyau commun est un hyperplan. Q2d demande aussi la réciproque. En Q4, $V$ est l’intersection des $H_i$. Chaque $\ell_i$ est une forme de noyau $H_i$. |
| Q6 et Q7 | L’indice de la famille de formes et plusieurs puissances sont altérés. | Les formes sont indexées par les éléments du groupe. Le même entier $s\ge 1$ convient à tous les éléments, donc aussi à chaque produit. |
| Q8 | Les indices des deux applications et l’exposant de Q8b sont peu lisibles dans le texte. | Le second bloc est $g_W=(qg)\vert_W$. La puissance à calculer est $g^s$. |

Le fac-similé permet de lever toutes ces ambiguïtés. Aucune question de P′ ne dépend d’une figure ni d’une lecture graphique.

## Relecture mathématique

La revue porte sur les deux rédactions produites pour P′. Les points suivants ont été contrôlés dans chacune.

- **Q0 et Q1.** L’irréductibilité s’applique à l’image de l’évaluation dans $E$. La minimalité s’applique au noyau de sa restriction dans $\mathcal M$. La preuve ne suppose jamais que l’identité appartient à la sous-algèbre.
- **Q2.** L’existence d’une valeur propre utilise le corps complexe. La linéarité du rapport découle de celle des évaluations en fonction du vecteur. La réciproque de Q2d part d’un endomorphisme quelconque de noyau $H$ et utilise la décomposition $E=H\oplus\mathbb C e$.
- **Q3 à Q5.** Les intersections successives de noyaux conservent la stabilité par multiplication à gauche. La dimension baisse de $n$ à chaque étape. Le calcul de l’orthogonal ne présuppose pas l’indépendance des formes. Les deux comparaisons de dimensions donnent $r=n$.
- **Q6 et Q7.** Le test sur $E_{ij}$ donne le coefficient $a_{ji}$. Dans le cas irréductible, la base est extraite des formes associées aux éléments du groupe. Ce choix permet d’appliquer Q7a à chaque coordonnée.
- **Q8.** Le supplémentaire est arbitraire. La projection sur $W$ intervient dans le second bloc. L’injectivité du couple de blocs repose sur le carré nul de $pgq$ et sur la non-nullité de $s$ dans $\mathbb C$. La récurrence forte débute en dimension un.

**Conclusion de la relecture.** Les deux versions couvrent toutes les demandes de P′. Aucune erreur mathématique résiduelle ni donnée manquante n’a été identifiée.

## Contrôles de forme

- Les deux versions contiennent neuf rubriques de question et neuf solutions. Le guidé propose 21 indications, à raison d’une à trois avant chaque solution.
- Le comptage par séparation sur les espaces et sauts de ligne donne 1 882 mots pour le brut et 4 198 pour le guidé, soit un rapport de 2,23.
- Le rendu local par le lecteur Markdown et KaTeX a été contrôlé pour les 303 formules du brut et les 503 du guidé. Les 60 blocs affichés respectent la règle d’une relation par ligne. Les matrices utilisent `pmatrix`.
