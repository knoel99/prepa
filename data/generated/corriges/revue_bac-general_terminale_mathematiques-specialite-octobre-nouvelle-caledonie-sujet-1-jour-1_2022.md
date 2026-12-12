# Revue — Bac général Terminale — Mathématiques (spécialité) (octobre) — Nouvelle-Calédonie sujet 1, jour 1 2022

La revue porte sur les deux corrigés rédigés à partir des six pages de `sujet.txt`, pour l’épreuve 22-MATJ1NC1. Les pages 3 à 6 du `sujet.pdf` présent dans le même dossier ont servi à vérifier les figures, l’indentation du programme Python et la typographie du QCM.

## Limites de l’extraction texte

- **Exercice 2, Q2.b, page 3.** Les flèches du tableau ont disparu de l’extraction. Le signe de $f'$ permet de reconstruire la décroissance jusqu’à $-3$, puis la croissance. Le PDF confirme le sens des deux flèches et les trois valeurs du tableau.
- **Exercice 3, Q3 et Q4, page 4.** Le schéma du toit manque dans l’extraction. Le texte permet de déterminer $x_I=\tfrac32$ par égalité des distances à $E$ et $F$, puis $z_I=2$ par appartenance à $(EHI)$. Les corrigés s’appuient sur le placement du pignon $EIF$ dans le prolongement de la façade $ABFE$ sur la figure du PDF pour fixer $y_I=0$. Avec le texte seul, l’ordonnée reste indéterminée et le cosinus de l’angle dépend de cette ordonnée. Le calcul général donne $\cos(\widehat{EIF})=(y_I^2-\tfrac54)/(y_I^2+\tfrac{13}{4})$. Dans la configuration représentée, on obtient $-\tfrac5{13}$, d’où $113^\circ$ au degré près.
- **Exercice 4, Q1 à Q4, page 5.** L’extraction mêle les étiquettes des branches de l’arbre et le texte voisin. Les trois probabilités données dans le texte suffisent. Les autres branches sont obtenues par complémentarité, puis les probabilités de chemin par multiplication.
- **Exercice 4, Q6, page 6.** Les exposants des propositions du QCM sont aplatis dans le texte. Le PDF confirme que la proposition a est $1-0{,}12^{10}$.

## Contrôles mathématiques

- **Exercice 1.** La factorisation de $f'$ donne les changements de variation en $1$ et $2$. Les images $f(4)$ et $f(5)$ encadrent zéro sur un intervalle de stricte croissance. Elles valent respectivement $-2{,}455$ et $1{,}438$ au millième. Le signe de $f''$ change en $\sqrt2$. La corde est sous la courbe du côté concave et au-dessus du côté convexe, avec égalité aux deux extrémités dans les deux cas.
- **Exercice 2.** L’application de la récurrence donne $u_2=-e^{-3-e^{-1}}$, soit $-0{,}034$ au millième, que renvoie aussi `fonc(2)` au même arrondi. Le zéro isolé de la dérivée en $0$ laisse la fonction croissante sur $[-3\,;\,+\infty[$. L’encadrement transmis par récurrence rend le point fixe $0$ seul admissible comme limite.
- **Exercice 3.** Le point $I$ obtenu satisfait $2x-3z+3=0$. Le produit scalaire $\overrightarrow{IE}\cdot\overrightarrow{IF}$ vaut $-\tfrac54$. Le paramètre $1$ donne $K(3\,;\,1\,;\,0)$, milieu de $[BC]$.
- **Exercice 4.** Les lettres vérifiées sont **b, c, c, b, d, a, b**. Le quotient de la Q3 vaut environ $0{,}00675676$ et la probabilité de la Q5 vaut environ $0{,}08474297$. Pour la Q7, $0{,}88^{18}$ dépasse le seuil $0{,}1$ et $0{,}88^{19}$ lui est inférieur. La décroissance de la probabilité en fonction de $N$ confirme que le maximum vaut $18$.

## Contrôles de forme

Chaque corrigé contient 28 solutions et suit les repères du sujet exercice par exercice. Le guidé propose 35 indications et représente environ 2,1 fois la longueur du brut en caractères. Les en-têtes, les délimiteurs mathématiques, l’encodage UTF-8 et le nombre de relations par ligne de bloc ont été contrôlés. Les formules et tableaux de variations ont été rendus localement avec KaTeX.
