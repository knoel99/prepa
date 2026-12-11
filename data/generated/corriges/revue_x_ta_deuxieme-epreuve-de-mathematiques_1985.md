# X TA — Deuxième épreuve de mathématiques 1985 · Revue du corrigé

## Sources et périmètre

Relecture des deux versions rédigées à partir de l’énoncé. L’extraction texte a été lue en entier et les passages mal transcrits ont été confrontés aux quatre pages du fac-similé local, numérotées 62 à 65. La couverture comprend les huit questions du premier problème et les trois du second. Les numéros reprennent à Q1 dans chacune des parties du premier problème, puis dans le second problème, conformément au sujet. [Sujet texte](../../../../sources/annales/x_ta_deuxieme-epreuve-de-mathematiques_1985/sujet.txt) · [Fac-similé](../../../../sources/annales/x_ta_deuxieme-epreuve-de-mathematiques_1985/sujet.pdf)

## Lacunes de l’extraction texte

| Passage | Lecture confirmée sur le fac-similé |
|---|---|
| Problème 1, nota et partie I | Valeur de $j$, trois familles de sommes binomiales, rangs $pt+q$ et bornes supérieures données par la partie entière de $(n-q)/p$. |
| Problème 1, partie II | Somme des $p$ puissances de raison $\alpha^\ell$ de $m=1$ à $p$ avec exposant $\ell(m-1)$. Condition $0\le q\le p-1<n$ en II.3. |
| Problème 1, partie III | Termes $x^{3t+r}/(3t+r)!$ pour les $f_r$ et $x^{4t+r}/(4t+r)!$ pour les $\phi_r$. Les expressions finales de III.1 doivent être exemptes de $i$ et de $j$. |
| Problème 2 | Terme constant $a_0$ dans la série (1), seconde somme alternée avec le signe $(-1)^{n+1}$ et dernière somme d’exposant $4$. L’application prend $h(x)=f(-x)$. |

Les lacunes de l’OCR concernent des formules. Le fac-similé permet de toutes les lire. Aucune question ne dépend d’une figure ni d’une donnée graphique manquante.

## Vérifications mathématiques

- **Problème 1, partie I.** Les systèmes utilisent les parties réelle et imaginaire des bonnes évaluations. Le rang $1$ porte le signe positif devant le sinus pour les modules $3$ et $4$. Les équivalents résultent d’une correction bornée pour $p=3$ et d’une correction d’ordre au plus $2^{n/2}$ pour $p=4$.
- **Problème 1, partie II.** Le produit $A_p\overline{A_p}$ place $p$ sur la diagonale et zéro ailleurs. L’inverse introduit le facteur $1/p$. La somme trigonométrique traite séparément le rang zéro et le rang $p/2$ lorsque $p$ est pair. Ses cas $p=1$ et $p=2$ donnent une correction vide. Les cas $p=3$ et $p=4$ reproduisent les expressions de la partie I.
- **Problème 1, partie III.** Le regroupement repose sur la convergence absolue sur $\mathbb C$. La formule des $f_r$ utilise le cosinus d’argument complexe via deux exponentielles d’arguments opposés. Les signes des quatre $\phi_r$ suivent ceux des séries du sinus et du cosinus.
- **Problème 2, Q1 et Q2.** La normalisation donne $a_0=4\pi^2/3$. La somme de Fourier vaut $2\pi^2$ aux sauts alors que $f$ y vaut zéro. Les valeurs en $0$ et $\pi$ donnent $S_1=\pi^2/6$ et $S_2=\pi^2/12$. Le découpage de l’intégrale en $t=x$ donne la même valeur aux deux extrémités de la période, ce qui assure la continuité de $F$ sur la droite réelle.
- **Problème 2, Q3.** Le remplacement de $f$ par sa somme de Fourier modifie l’intégrande en un nombre fini de points sur une période. Le sujet admet l’intégration terme à terme. Les facteurs des coefficients sont $2\pi$ pour la constante et $\pi$ pour les autres rangs. La réflexion change le signe des coefficients sinus et l’intégrale du carré en zéro donne $S_3=\pi^4/90$.

## Contrôle éditorial

Chaque version comporte onze solutions. Le guidé ajoute des indications graduées avant chaque solution, des rappels de cours et des détails de preuve, dont la justification directe de la convergence de la série de Fourier aux sauts. Les résultats ont été relus à partir de l’énoncé et les deux versions concordent sur les onze réponses.
