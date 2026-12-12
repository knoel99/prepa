# X M prime — Première composition de mathématiques 1990 · Revue

## Sources et périmètre

Le fichier `sujet.txt` a été lu en entier. Les trois pages du `sujet.pdf` voisin ont ensuite été lues pour rétablir les passages omis ou déformés par l'extraction de texte. Les deux corrigés ont été rédigés à partir de cet énoncé et couvrent les huit questions et leurs sous-questions, soit 26 items.

## Limites de la transcription

| Passage | Limite du texte extrait | Lecture retenue après vérification du PDF |
|---|---|---|
| Q1 à Q3 | Définitions et formules absentes ou altérées. La Q2 est omise. | Définition des restes $D_n$, borne exponentielle de Q1, convergence dans $\Omega(\theta)$ et limite sectorielle en Q2. L'exposant de Q3.a est le réel $\rho>0$. |
| Q4 | Moyenne et estimation de variation déformées. La Q4.e est omise. | Phase $e^{i\omega y}$ sur $[-Y,Y]$, convergence uniforme pour $Y>0$ à $x$ et $\omega$ fixés, puis injectivité de l'application des coefficients vers la somme. |
| Q5 et Q6 | Équation, conditions de bord et normalisation partiellement absentes ou altérées. Le repère de Q6.e est déformé. | Équation $\partial_t^2F=\partial_xF$, conditions en $t=0$ et $t=\pi/2$, normalisation en module. La donnée $h$ est de classe $C^1$ en Q6, et le quotient est étudié sur $Q^*$ en Q6.e. |
| Q7 | Définition de $U_{x,t}$ incomplète, fin de Q7.c et Q7.d omises. | Le quotient de Q7.c est prolongé par $1/s$ lorsque $t=0$. La majoration de queue demandée en Q7.d est $K\sqrt{x}+4/(4p+1)$. |
| Q8 | Ordre de régularité, carré de $\beta_n$ et dénominateurs partiellement effacés. | L'hypothèse est $h\in C^2$. La première série à contrôler est $\sum\beta_n^2$. Le saut demandé est la dérivée à droite moins la dérivée à gauche. |

Les trois pages du PDF donnent toutes les données nécessaires. L'épreuve ne comporte aucune figure à interpréter.

## Relecture mathématique

- **Q1 à Q4.** Les bornes des restes d'Abel sont uniformes dans les domaines indiqués. Le contrôle de la moyenne pour $Y>0$ a été distingué de celui qui justifie l'intégration sur un segment fini. Le signe de la phase et la fréquence de résonance ont été vérifiés.
- **Q5.** Les facteurs sont reconstitués à partir de tranches où les divisions sont licites. Les conditions de bord éliminent les constantes de séparation positives et nulle. La normalisation en module fixe l'amplitude et la croissance initiale fixe son signe.
- **Q6.** Le prolongement par réflexion et imparité produit les fréquences demandées. Les estimations quadratiques sont déduites de projections finies. La convergence des sommes de Fourier est démontrée à l'aide d'une somme trigonométrique finie, ce qui permet aussi de vérifier la valeur de la série en Q7.b.
- **Q7.** La dérivée de $U_{x,t}$ a été contrôlée aussi pour $t=0$ et $x=0$. Les intervalles disjoints donnent la constante demandée devant $1/(4p+1)$. La séparation entre somme finie et queue justifie la limite conjointe en $(0,0)$.
- **Q8.** La seconde intégration par parties donne $c=(4/\pi)(t h(t))'|_{t=\pi/2}$. Le reste converge normalement dans l'expression de $G$ et sa trace est de classe $C^1$ près de $\pi/2$. Le saut de dérivée est $-c$ et provient de la contribution alternée. La valeur du prolongement de $G$ à l'origine est $h(0)$.

## Contrôle de forme

Les deux fichiers suivent les parties I et II et les repères Q1 à Q8. Le guidé comporte 22 indications, réparties avant les huit solutions, et mesure environ 1,72 fois la longueur du brut en caractères. Les en-têtes, les délimiteurs, le rendu KaTeX des formules et l'absence de caractères de contrôle hors sauts de ligne ont été vérifiés localement.
