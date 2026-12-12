# ENS MP — Mathématiques-informatique 2006 · Revue

## Source et périmètre

Le fichier demandé, `data/sources/annales/ens_mp_mathematiques-informatique_2006/sujet.txt`, a été lu intégralement. Il contient une notice de provenance et le lien source du cahier. Le registre `src/bellecopie/corpus/banques_donnees/ens_informatique_2006.py` associe ce même lien à l’épreuve commune MP-PC.

Les sept pages du fac-similé local `data/sources/annales/ens_mp-pc_mathematiques-informatique_2006/sujet.pdf` ont été lues directement. La couverture porte la référence **60.24M**, la session 2006 et la durée de quatre heures. Elle indique les ENS de Paris, Lyon et Cachan pour le groupe I de MP, ainsi que Paris et Lyon pour le groupe I de PC. Toutes les formules utiles sont lisibles. Aucune réponse ne dépend d’une figure manquante.

La revue porte sur les deux rédactions du présent lot, confrontées au cahier. Aucun rapport de jury n’a été utilisé. Les deux textes suivent les **20 questions**, de Q1.1 à Q4.4. Les subdivisions de Q1.1, Q3.1, Q3.4 et Q3.6 sont conservées à l’intérieur des solutions.

## Points vérifiés et corrections de rédaction

**Q1.1 à Q1.6 — Calcul formel.** Le maximum du nombre de produits non nuls tient compte du cas d’un intervalle d’indices vide. L’associativité utilise la finitude à degré fixé. La construction de la racine distingue la série normalisée de la racine elle-même, qui porte le facteur $z^k$. La stabilisation des coefficients justifie le passage au carré sans hypothèse de convergence analytique.

**Q2.1 à Q2.3 — Réserve majeure sur la portée de l’énoncé.** Dans un corps quelconque, le fait que les termes d’indice positif soient non nuls ne garantit pas l’existence de toutes les inversions imbriquées. Le suffixe $[1,-1]$ est nul dans $\mathbb Q$. Les deux versions précisent le domaine de la formule et le programme détecte la tentative d’inversion d’un zéro. Le déterminant demeure valable indépendamment des divisions. La positivité en Q2.4 et la condition de degré en partie 3 écartent cette difficulté.

**Q3.2 à Q3.4 — Indices et meilleure approximation.** Le calcul de l’erreur inclut le rang zéro, nécessaire lorsque le dénominateur à approcher est constant. La preuve finale examine directement le cas où le coefficient de la seconde colonne est non nul. Elle ne déduit jamais l’égalité des fractions de la seule proportionnalité des dénominateurs.

**Q3.5 et Q3.6 — Calcul fini.** La partie polynomiale est obtenue en corrigeant les coefficients par degrés décroissants. Cette variante de la construction suggérée emploie uniquement des polynômes de degré au plus $\deg D$. Le calcul du quotient partiel est une division euclidienne. La division donnant le dénominateur suivant est exacte par l’invariant de divisibilité.

**Q4.1 à Q4.3 — Signe et hypothèses.** L’indépendance de la racine et de la constante est justifiée séparément sur un intervalle réel et dans le corps des séries. L’identité du déterminant a été contrôlée dès $k=1$. L’existence d’un $Q_k$ constant à un rang positif et la quasi-périodicité sont obtenues sous l’hypothèse d’une intégrale pseudo-hyperelliptique. Le facteur de proportionnalité des quotients partiels alterne avec son inverse.

**Q4.4 — Normalisation.** La borne $x_0$ est un paramètre fixé par l’intégrale, que l’on peut laisser symbolique. Les seuls polynômes d’entrée sont $D$ et $h$. Les deux signes sont essayés et les deux identités différentielles sont contrôlées. Un échec à un indice admissible laisse la recherche se poursuivre. La division de la combinaison retenue par sa valeur en $x_0$ garantit la positivité de l’argument du logarithme et la valeur initiale nulle de l’intégrale.

## Vérifications effectuées

- Les quatre pseudo-codes sont identiques dans les deux versions. Des transcriptions en mémoire ont été contrôlées en arithmétique rationnelle exacte, notamment pour l’inversion tronquée, les fractions continues contenant des termes négatifs et les deux choix de signe du logarithme.
- Pour l’exemple de la page 6, la première constante d’indice positif est $Q_5=-108$. Le couple du convergent d’indice quatre vaut le quart du couple imprimé. La différence $p_4^2-Dq_4^2$ vaut $108$ et les deux identités différentielles sont satisfaites pour $h(x)=6x$. Avec $x_0=0$, le diviseur commun à appliquer aux polynômes imprimés vaut $32$.
- Chaque version comporte 20 titres de question et 20 solutions. Le guide contient 42 indications. Les 55 blocs de formules du brut et les 81 du guide ont été reconnus en Markdown et vérifiés avec KaTeX, ainsi que les formules en ligne.

**Bilan de la revue.** Les quatre parties sont traitées en entier. La restriction de définition de Q2.1 est explicitée dans les deux textes. Aucune question ne reste en suspens.
