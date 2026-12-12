# Revue — X M prime — Deuxième composition de mathématiques 1993

## Sources et couverture

Les deux pages de l'extraction texte ont été lues intégralement, puis confrontées au PDF local (pages imprimées 121 et 122). La rédaction part de l'énoncé. Le dossier source contient le sujet et son extraction, sans rapport du jury. Les deux versions traitent les quatorze questions dans l'ordre.

L'OCR omet des expressions, notamment l'intégrale de la Q3, la condition de positivité de la Q6 et la définition de la courbure affine avant la Q7. Les données des applications Q4 et Q9, ainsi que les exposants de régularité des Q5 et Q14, ont été relevés sur le scan. Le sujet ne contient aucune figure. Toutes les données nécessaires ont pu être lues sur le PDF.

## Vérifications mathématiques

- **Q1 à Q4.** Le signe du quart de tour donne la multiplication par $i$. La tangente reste unitaire. En Q4, l'affixe s'annule bien en $t=1$ et sa dérivée donne la tangente calculée. Le pôle de la spirale est $(-1/2,1/2)$.
- **Q5 et Q6.** Le scan indique $C^\infty$ en Q5. Le déterminant est multiplié par le cube de la dérivée du changement de paramètre. L'hypothèse $x\in C^3$ donne en Q6 un difféomorphisme $C^2$ vers son image, ce qui suffit pour l'identité demandée. La régularité $C^3$ de la courbe reparamétrée demanderait une hypothèse supplémentaire.
- **Q7 à Q9.** L'ordre des vecteurs dans $\chi=x''\wedge x'''$ donne le signe négatif dans l'équation de reconstruction. La preuve d'existence vérifie la conservation du déterminant. En Q9, les dérivées de la solution donnent en $1$ les composantes $(1/5,-1)$ et $(3/5,2)$. Le déterminant $x''\wedge x'''$ vaut $-6/t^2$, conformément à la donnée du scan.
- **Q10.** La classification donne l'image exacte pour $I=\mathbb R$. Le cas hyperbolique fournit une branche entière, car la coordonnée en cosinus hyperbolique est positive et celle en sinus hyperbolique parcourt $\mathbb R$.
- **Q11 à Q13.** La composition transforme le vecteur de translation du second facteur par la partie linéaire du premier. En Q13, les deux bases de dérivées ont pour déterminant un. La transformation construite appartient donc à $G$ et l'unicité en Q8 s'applique après transport des données initiales.
- **Q14.** Le scan impose $C^4$ et demande les composantes dans une nouvelle base. On conserve les valeurs des coordonnées en $t^0$. Le coefficient quartique a été vérifié en écrivant le graphe $v=f(u)$. Comme la base a pour déterminant un, la relation $(\mathcal R)$ donne
  $$
  f''(u(t))=\frac{1}{u'(t)^3}.
  $$
  Or $u'(t^0)=1$, $u''(t^0)=0$ et $u'''(t^0)=-\chi^0$. Deux dérivations au point initial donnent $f^{(4)}(0)=3\chi^0$, soit le coefficient $\chi^0/8$.

## Contrôles éditoriaux

Les intitulés, les signatures et l'ordre des quatorze solutions ont été vérifiés dans les deux versions. Le guidé présente des indications avant chaque solution, des rappels de cours et un bilan étoffé. Les contrôles portent aussi sur les délimiteurs LaTeX, les caractères de contrôle et les trois fichiers attendus.

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0
