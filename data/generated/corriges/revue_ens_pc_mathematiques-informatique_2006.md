# ENS PC — Mathématiques-informatique 2006 · Revue du corrigé

## Source et couverture

Le [fichier demandé](../../../../sources/annales/ens_pc_mathematiques-informatique_2006/sujet.txt), lu intégralement, est une notice de provenance. Il identifie un cahier commun aux filières MP et PC. Les questions ont été lues sur les sept pages du [scan commun conservé dans le dépôt](../../../../sources/annales/ens_mp-pc_mathematiques-informatique_2006/sujet.pdf). La garde du sujet 60.24M confirme la session 2006, la filière PC, le groupe I, les ENS de Paris et Lyon et la durée de quatre heures.

Les deux versions couvrent les vingt questions principales, de Q1.1 à Q4.4. Les points numérotés à l’intérieur de Q1.1, Q3.1, Q3.4 et Q3.6 sont traités dans leur ordre. Le scan permet de lire toutes les formules, y compris l’exemple qui s’étend des pages 6 à 7. Aucune réponse ne dépend d’une figure illisible.

La relecture confronte la rédaction PC au sujet. Le corrigé commun MP-PC déjà présent dans le dépôt a également servi de contrôle. La notice PC ne fournit ni copie de candidat à noter ni rapport de jury.

## Points de fond et corrections

- **Q1.1 et Q1.2 — précision mineure.** Les bornes des indices portent sur les contributions non nulles. Le nombre maximal de termes du coefficient du produit est atteint même si l’addition dans le corps annule leur somme. La preuve de l’associativité justifie le regroupement des termes par leur nombre fini.
- **Q1.5 et Q1.6 — cas limite.** Les preuves conservent le coefficient constant de l’itéré et couvrent le cas où l’erreur devient identiquement nulle. Le passage au carré se vérifie à indice fixé.
- **Q2.1 à Q2.3 — réserve majeure sur l’énoncé.** La non-nullité des quotients partiels d’indice positif ne garantit pas que tout suffixe à inverser soit non nul. Dans $\mathbb Q$, le suffixe $[1,-1]$ annule le dénominateur de $[a_0,1,-1]$. Dans $[a_0,1,1,-1]$, le même obstacle survient malgré un dénominateur matriciel final non nul. Le programme teste donc chaque numérateur avant la remontée. Le décompte exact porte sur les entrées définies. La positivité en Q2.4 et la condition de degré en Q3.2 écartent l’obstacle.
- **Q3.3 et Q3.4 — justification indispensable.** La formule d’erreur est établie dès le rang zéro pour couvrir les dénominateurs de degré inférieur à celui de $q_1$. Lorsque $q$ est proportionnel à $q_{k-1}$, la soustraction des erreurs prouve aussi la proportionnalité des numérateurs avec le même facteur.
- **Q3.5 et Q3.6 — contrôle algorithmique.** La comparaison des coefficients du carré est une autre voie que l’itération suggérée. Il faut aller jusqu’à l’indice $m$ inclus pour conserver le terme constant. La borne de degré distingue le polynôme d’entrée des polynômes construits. La division qui fournit $a'_k$ est euclidienne, celle qui fournit $Q_{k+1}$ est exacte.
- **Q4.1 à Q4.3 — hypothèse déterminante.** L’identité de norme des convergents vaut pour tout $D$ admissible. L’existence d’un indice strictement positif où $Q_k$ est constant utilise l’existence de la représentation logarithmique des deux questions précédentes. Le décalage de la quasi-période s’obtient ensuite en suivant l’alternance des facteurs $c$ et $1/c$.
- **Q4.4 — validité du critère et de la sortie.** La norme constante ne sélectionne pas le numérateur $h$. Une fois la norme constante vérifiée, la première identité différentielle entraîne la seconde par dérivation et simplification par le dénominateur polynomial non nul. Le point $x_0$, fixé dans l’intégrale, intervient seulement dans la normalisation. Le quotient ainsi formé est positif et vaut $1$ en ce point. La recherche continue après un essai infructueux, même si la norme est constante.
- **Q4.4 — correction mineure du second exemple du guide.** Pour $D=x^4-1$, la récurrence donne au rang un le couple $(1-2x^4,-2x^2)$. Le guide indique explicitement le changement de signe commun qui conduit au couple de coefficients dominants positifs.

## Pourquoi la réserve de Q4.3 est nécessaire

Le polynôme $D=x^3(x-1)$ est unitaire, de degré quatre, non carré et strictement positif sur $[2,3]$. Supposons qu’il existe des polynômes $p,q$ avec $q$ non nul et

$$
p^2-Dq^2=\mu
$$

pour une constante $\mu$ non nulle. Alors $p(0)\ne0$, les deux polynômes sont premiers entre eux et $\deg p=\deg q+2$. La dérivation donne

$$
pp'=q\left(Dq'+\frac12D'q\right).
$$

La coprimalité entraîne que $q$ divise $p'$. Le quotient $H=p'/q$ est de degré un. Or

$$
Hp=Dq'+\frac12D'q.
$$

Le membre de droite est divisible par $x^2$, puisque $D$ et $D'$ le sont. Comme $p(0)\ne0$, il faudrait que $x^2$ divise $H$, ce qui contredit son degré. Par l’identité de Q4.3, aucun $Q_k$ de rang strictement positif ne peut donc être constant dans cet exemple.

## Contrôles de calcul

Pour le quartique imprimé page 6 avec $h=6x$, le calcul polynomial exact donne $A=x^2+2x-5$. Les polynômes $Q_1$ à $Q_4$ sont de degré un. Le premier retour à une constante donne $Q_5=-108$. Le déterminant et l’identité de norme ont été contrôlés jusqu’au rang 10 des convergents, ainsi que la répétition des cinq premiers quotients partiels d’indice positif aux facteurs alternés près.

Les polynômes imprimés sont $u=4p_4$ et $w=4q_4$. Le calcul exact vérifie séparément

$$
u^2-Dw^2=1728,
$$

$$
u'-6xw=0,
$$

$$
Dw'+\frac12D'w-6xu=0.
$$

Les récurrences de Q1.4 et Q2.2 ont aussi été contrôlées en arithmétique rationnelle sur des coefficients pris dans $\{-2,-1,1,2\}$. Les 1 024 inversions à cinq coefficients redonnent le produit attendu jusqu’à l’indice quatre. Pour les listes de longueur un à cinq, les 1 092 fractions imbriquées définies coïncident avec la remontée par couples.
