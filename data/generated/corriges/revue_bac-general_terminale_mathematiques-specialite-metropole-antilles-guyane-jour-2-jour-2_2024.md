# Bac général Terminale — Mathématiques (spécialité) — Métropole, Antilles-Guyane jour 2, jour 2 2024 · Revue

## Périmètre

Corrigé original : aucune copie IA source n'a été relue ni réécrite. Les deux corrigés ont été rédigés d'après l'extraction `sujet.txt` de l'épreuve 24-MATJ2ME2, lue en entier (six pages). Les éléments perdus à l'extraction ont été contrôlés sur les pages 2 à 5 du `sujet.pdf` local.

Les corrigés suivent la numérotation du sujet, qui reprend à 1 à chaque exercice ou partie. Les sous-questions lettrées sont traitées séparément (`### Q2.a`) : 36 réponses en tout, soit 9 pour l'exercice 1, 9 pour l'exercice 2, 14 pour l'exercice 3 et 4 pour l'exercice 4. Le brut et le guidé contiennent chacun 36 `#### Solution`.

Aucun rapport de jury n'existe pour cette épreuve dans le dépôt. Les encadrés `[!JURY]` du guidé énoncent des exigences générales de rédaction, sans guillemets ni attribution. La seule citation entre guillemets (exercice 4) reproduit mot pour mot la consigne du sujet.

## Limites de l'extraction et vérification sur le PDF

| Repère | Perte dans `sujet.txt` | Lecture retenue (PDF) |
| :--- | :--- | :--- |
| Exercice 1, Q1 et Q2.a | Barres de complément et arbre éclatés en fragments | Il faut $P(Q)$ et $P_{\overline{R}}(\overline{Q})$ ; l'arbre porte $x$ sur $R$ et des pointillés sur les cinq autres branches |
| Exercice 1, Q6 | Fraction $M=\dfrac{S}{10}$ sur deux lignes | Confirmée |
| Exercice 2, partie B | Fractions de $(E)$ et de $f$ coupées | $(E)$ : $y'=-0{,}08y+\dfrac{q}{50}$ ; forme $f(x)=C\mathrm{e}^{-0{,}08x}+\dfrac{q}{4}$ |
| Exercice 3, partie A | Graphique réduit à quelques étiquettes | Un carreau vaut $0{,}2$ en abscisse et $0{,}5$ en ordonnée ; $B(-1\,;-2)$ ; $T$ passe par $A(0\,;-1)$ et par le point d'abscisse 1 de l'axe |
| Exercice 3, B2 et C2 | Fractions de $f'(x)$ et de $h'(x)$ éclatées | $f'(x)=\dfrac{2x^2+6x+5}{x+2}$ et $h'(x)=\dfrac{2f(x)}{x+2}$ |
| Exercice 3, partie C | Figure de $\mathcal{C}_g$ | $J(0\,;1)$, $I(1\,;0)$, repère orthonormé |

Seule limite résiduelle : la précision des lectures graphiques de la partie A de l'exercice 3. Elles concordent avec la partie B : $f(-1)=-2$ et $f'(-1)=1$ par le calcul. La courbe passe bien sous $T$ près de $-2$, puisque $f(x)-(x-1)=x^2+x+\ln(x+2)$ vaut environ $-0{,}17$ en $-1{,}8$. La solution lue vers $0{,}1$ correspond à $\alpha\approx 0{,}118$.

## Points vérifiés

Aucun code n'a été exécuté pendant la rédaction (consigne : lecture et écriture de fichiers seulement). Les valeurs ci-dessous ont été recalculées à la main, avec un contrôle croisé pour chacune.

| Repère | Contrôle |
| :--- | :--- |
| Exercice 1, Q2.b et Q3 | $0{,}63x+0{,}35=0{,}917$ donne $x=0{,}9$ ; $\dfrac{0{,}882}{0{,}917}\approx 0{,}96183$ |
| Exercice 1, Q4 | $P(N=12)\approx 0{,}17801$ (logarithmes), puis rapports successifs $\dfrac{P(N=k+1)}{P(N=k)}$ |
| Exercice 1, Q4 | $P(N\leqslant 10)\approx 0{,}2027$, $P(N\leqslant 11)\approx 0{,}3513$, $P(N\leqslant 12)\approx 0{,}5293$ ; la queue $P(N\geqslant 12)\approx 0{,}6487$, sommée de 12 à 20, complète bien à 1 |
| Exercice 1, Q5 et Q6 | $V(N_i)=4{,}7355$ ; borne de Bienaymé-Tchebychev $\dfrac{0{,}47355}{4}=0{,}1183875$ |
| Exercice 2, partie A | $v_1=0{,}944$ ; forme explicite de contrôle $v_n=3{,}75-3{,}05\times 0{,}92^n$ |
| Exercice 2, partie A | $v_{16}\approx 2{,}9466$ et $v_{17}\approx 3{,}0109$ ; puissances de $0{,}92$ calculées par produits successifs ; le 19 juin 2024 est un mercredi, 17 jours plus tard tombe le samedi 6 juillet |
| Exercice 2, partie B | Solution constante $\dfrac{q}{4}$ vérifiée dans $(E)$ ; $C=-1{,}3$ et $q=8$ |
| Exercice 3, partie B | $f(0{,}11)\approx -0{,}0212$, $f(0{,}115)\approx -0{,}0077$, $f(0{,}12)\approx 0{,}0058$, $f(0{,}1175)<0<f(0{,}118)$ |
| Exercice 3, partie B | $f''(x)=\dfrac{2x^2+8x+7}{(x+2)^2}$, racine utile $-2+\dfrac{\sqrt{2}}{2}\approx -1{,}2929$ |
| Exercice 3, partie C | Expression admise de $h'(x)$ redérivée ; coefficients directeurs $\dfrac{1}{\alpha+2}$ et $-(\alpha+2)$ |
| Exercice 4 | $A$, $C$, $D$ vérifient l'équation, $B$ donne $-24$ ; intersection en $(-8\,;-20\,;-5)$ pour $t=-5$ et $s=8$ |
| Exercice 4 | $H$ vérifie l'équation de $(ABC)$ ; $\overrightarrow{DH}=-\vec{n}$ ; la droite passant par $D$ et dirigée par $\vec{n}$ coupe le plan pour $t=-1$ |

## Points de vigilance

- **Exercice 1, Q4 (interprétation).** $P(N\geqslant 12)\approx 0{,}649$ est légèrement inférieur à $0{,}65$. Le corrigé lit « environ 65 % » et retient le seuil 12, seul seuil qui s'en approche. Une lecture « au moins 65 % » prise à la lettre conduirait à 11, qui récompense près de 80 % des étudiants. Les deux corrigés donnent les trois valeurs voisines ; le guidé discute ce choix.
- **Exercice 2, Q5.** L'interprétation en date suppose que $v_n$ est le taux mesuré $n$ jours après le mercredi 19 juin, comme le dit l'énoncé.
- **Exercice 2, partie B.** L'ensemble de définition de $f$ n'est pas précisé par le sujet ; le corrigé écrit la formule pour $x$ positif (durée écoulée).
- **Exercice 3, Q4 (partie B).** L'arrondi à $10^{-2}$ est justifié par le signe de $f(0{,}115)$, et non par le seul encadrement $0{,}11<\alpha<0{,}12$.
- **Calculatrice.** Le guidé cite binomFRép (TI) et BinomialCD (Casio) à titre d'exemples, sans syntaxe d'arguments.

## Erreurs trouvées et corrections

Aucune copie source : il n'y avait pas d'erreur à corriger. Relecture interne avant livraison :

- un paragraphe de l'exercice 1, Q6.c contenait sept formules en ligne : il a été coupé en deux, dans le brut et dans le guidé ;
- aucune erreur de calcul n'a été relevée lors des contrôles croisés listés plus haut.

## Conformité de forme

- Titre, mention non officielle et signature conformes à la consigne ; sections `## Présentation du sujet` et `## Bilan` dans les deux corrigés.
- `### Q…` puis `#### Solution` pour chacune des 36 réponses ; au moins une `[!INDICATION]` avant chaque solution du guidé (62 au total), aucune dans le brut.
- Pas de `\begin{align}`, `\newcommand` ni TikZ ; vecteurs en `pmatrix` ; `$$` appariés (136 dans chaque fichier) ; une relation par ligne de bloc ; aucun caractère de contrôle.
- Guidé environ 2,1 fois plus long que le brut (52 870 octets contre 25 202 octets, mesure faite avant la coupure de paragraphe).
- Pas de figure SVG : arbre en liste imbriquée et tableaux de variations ou de signes en tableaux Markdown.
- Pas de `meta.json`, conformément à la consigne.
