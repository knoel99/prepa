# Revue — X M prime — Première composition de mathématiques 1985

## Périmètre

Le corrigé a été rédigé à partir du sujet. Les deux versions traitent ses 25 sous-questions dans l’ordre. Les 12 sous-questions de la partie I vont de I.1a à I.4d, les 7 de la partie II de II.1a à II.2d, et les 6 de la partie III de III.1 à III.3b. Les titres reprennent la numérotation à l’intérieur de chaque partie et conservent les lettres des sous-questions.

## Lecture des sources

- Le fichier texte local a été lu en entier. L’extraction entrelace les deux colonnes de la première page et omet l’essentiel de II.1a–c et II.2a–b, ainsi que l’en-tête indiquant la durée. [Extraction texte](../../../../sources/annales/x_m-prime_premiere-composition-de-mathematiques_1985/sujet.txt)
- La lecture des deux pages du PDF présent dans le dépôt rétablit ces passages. Elle confirme la durée de quatre heures, la numérotation I.4d pour la décomposition et l’hypothèse $1<p<n$ de I.4. Elle confirme en II.2d que la chaîne part de $e_n$ et que $e_k=B^{n-k}e_n$. [Sujet numérisé](../../../../sources/annales/x_m-prime_premiere-composition-de-mathematiques_1985/sujet.pdf)
- Le scan confirme également $[A,B]=\alpha B$ et $[A,C]=\beta C$, puis $\alpha=2$ en III.3. Aucune question ne dépend d’une figure ou d’une annexe. Les lacunes de l’extraction utiles aux démonstrations sont résolues par le PDF.

## Vérifications mathématiques

- **I.2–I.3.** La relation entre les rangs successifs utilise le noyau de la restriction à l’image. L’indice vaut la dimension lorsque le noyau est une droite. En I.3a, cette idée fonctionne aussi pour une restriction à une droite, sur laquelle l’endomorphisme est nul.
- **I.4.** L’évaluation par la forme itérée d’ordre $p-1-j_0$ isole le coefficient d’indice minimal $j_0$ dans la chaîne. Le noyau commun des formes est stable par $L$ et de dimension $n-p$. La récurrence traite explicitement l’endomorphisme nul et le cas où l’indice égale la dimension.
- **II.1c et II.2d.** Le degré dominant disparaît dans $dP_0-XP'_0$ et la minimalité force ce polynôme à être nul. Pour construire la base propre de II.2d, la dernière valeur propre est absente du spectre de la restriction à $\ker B^{n-1}$. Ainsi le vecteur choisi a bien un itéré d’ordre $n-1$ non nul.
- **III.2.** L’identité de trace fixe la somme des valeurs propres à zéro. La diagonale de $A$ comporte un unique zéro lorsque $n$ est impair. Pour $1\le k<n$, le coefficient de $Ce_k$ dans la direction $e_{k+1}$ est $\alpha k(n-k)/2$ dans l’ordre de base donné par le sujet. Le commutateur est vérifié aussi pour $e_1$ et $e_n$, où l’un des deux termes de la différence disparaît.
- **III.3.** À l’indice de nilpotence de $C$, l’égalité de commutateurs force l’image de $A-(q-1)I$ à se trouver dans un sous-espace propre, ce qui donne une valeur propre réelle. La chaîne finale est libre par distinction des valeurs propres. L’hypothèse de stabilité commune la fait engendrer $E$, et les coefficients de $B$ donnent alors le rang annoncé.
