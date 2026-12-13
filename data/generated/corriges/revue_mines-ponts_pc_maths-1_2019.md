# Mines-Ponts PC — Maths 1 2019 · Revue

## Périmètre de la relecture

Les deux corrigés ont été rédigés directement à partir de l’énoncé **Comportement asymptotique de sommes de séries entières**. Cette revue porte sur ces deux rédactions. Aucune copie antérieure ni aucun rapport de jury n’a servi de source.

Le texte intégral de la page de garde et des cinq pages numérotées a été lu dans `sujet.txt`. Les formules ont été confrontées au PDF du même dossier. Les quatre parties et les vingt questions sont traitées dans l’ordre, avec les deux conclusions de Q13, les trois étapes de Q16 et le lemme admis en fin de sujet.

## Lecture de l’énoncé

- **Q2, extension de la notation.** Le préambule introduit la série pour un exposant strictement positif. La question demande explicitement le cas nul. La somme commence au rang un, ce qui impose de retrancher le terme constant de l’exponentielle et de sa partie paire.
- **Q12, Q13, Q19 et Q20, signes de comparaison.** En Q12, Q19 et Q20, le texte extrait affiche « ≥ » là où le PDF donne une équivalence. En Q13, les caractères « Ø » et « Æ » correspondent respectivement à la minoration de la somme et à la majoration du terme central.
- **Q16 et Q17, symboles rétablis.** Le PDF confirme le module de la somme dans la majoration, le dénominateur $|1-z|$ et la racine $\xi=\exp(2i\pi/p)$. Aucune question ne dépend d’une figure ou d’une lecture graphique.

## Vérifications mathématiques

| Questions | Point contrôlé | Justification retenue |
|---|---|---|
| Q1 et Q2 | Exposants et premier rang | La substitution de $z^p$ à $z$ évite de diviser par un coefficient nul. Les deux sommes de Q2 s’annulent en zéro. |
| Q3 à Q5 | Intégrabilité et sens de l’encadrement | Q1 justifie le transfert. La borne de probabilité est $x^{-1/3}$. L’indicatrice de Q5 fournit le minorant de l’espérance. |
| Q6 et Q7 | Moments factoriels | Le produit s’annule pour les valeurs inférieures à $N$. Le coefficient constant de la décomposition est nul et le coefficient dominant vaut un. |
| Q8 et Q9 | Cas limites de l’exposant | Le cas $s=0$ est traité avant la concavité. Pour $0<r<1$, le moment d’ordre zéro vaut un, même lorsque la variable s’annule. |
| Q10 à Q12 | Localisation du maximum | Le quotient est défini dès le premier rang. Deux rangs réalisent le maximum si $t_x$ est entier. Les décalages négatifs sont traités par un produit fini. |
| Q13 | Constante de la majoration | La somme contient $m+1$ termes. La première inégalité appliquée à $m+1$ absorbe la marge $1+1/m$ permise par Q9. L’équivalent seul ne fixe pas le signe du reste. |
| Q14 | Indice dépendant de $x$ | Le décalage du maximum appartient à un ensemble fixe de quatre entiers. La majoration par quatre termes évite de supposer une équivalence uniforme en l’indice. |
| Q15 et Q16 | Changement d’indice et termes de bord | Les deux séries convergent absolument. Le terme initial est nul et la limite à l’infini aussi. Les deux sommes télescopiques valent chacune $M_x$, d’où le facteur quatre après la borne géométrique. |
| Q17 | Domaine de l’identité | La sélection des multiples de $p$ est exacte pour tout réel. La limite est prise en $+\infty$ après avoir isolé la rotation d’indice zéro. |
| Q18 | Existence et unicité | Au point singulier, l’équation fixe le terme constant. La dérivée prescrite fixe le terme linéaire. La récurrence puis le rayon infini donnent les deux sens de la preuve. |
| Q19 et Q20 | Normalisation de l’équivalent | Le coefficient binomial central fournit le facteur $4^n$. Le lemme s’applique aux coefficients de comparaison strictement positifs dès le rang un. Le passage de $\sqrt n$ à $\sqrt{2n}$ introduit un facteur $1/\sqrt 2$. |

## Contrôles croisés

Pour $r=1$, la dérivation des séries de Q2 suivie d’une multiplication par $x$ donne directement

$$
\begin{aligned}
S_{1,1}(x)&=xe^x,\\
S_{1,2}(x)&=\frac{x}{2}(e^x-e^{-x}).
\end{aligned}
$$

On retrouve le facteur $1/2$ de Q17. Pour la partie IV, les trois premiers coefficients non nuls de Q18 donnent, au voisinage de zéro,

$$
f(t)=t+\frac{t^2}{2}+\frac{t^3}{12}+O(t^4).
$$

En dérivant deux fois la série puis en multipliant par $t$, on retrouve les mêmes coefficients aux degrés un et deux. À l’infini, le facteur $1/\sqrt{2\pi}$ et l’argument $2\sqrt t$ de Q20 donnent, avec le facteur $1/2$ de Q17, la constante finale

$$
\frac{1}{\sqrt{2\pi}}\cdot\frac{\sqrt 2}{2}=\frac{1}{2\sqrt\pi}.
$$

## Contrôles de forme

Chaque version contient vingt rubriques de solution. Le guide propose 37 indications, avec au moins une piste avant chaque solution. Sa longueur représente environ 2,32 fois celle du brut en caractères. Les contrôles locaux de structure, de densité et de lecture des formules par Markdown et KaTeX ont été effectués sur les deux versions.

**Bilan de la relecture.** Aucune question laissée en suspens et aucune ambiguïté de lecture restante après confrontation au PDF.
