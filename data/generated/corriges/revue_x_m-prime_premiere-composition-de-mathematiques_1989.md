# X-ENS M prime — Première composition de mathématiques 1989 · Revue du corrigé

## Périmètre et verdict

Les deux versions traitent les douze questions de l’option M′, avec 35 sous-questions lettrées et la question 5 non subdivisée. Les preuves et les cas d’égalité ont été relus à partir de l’énoncé. Aucune question ne reste en suspens. Aucune erreur mathématique bloquante ou majeure n’a été relevée dans les versions finales.

Il s’agit d’une rédaction originale. La revue porte sur le brut et le guidé, sans notation d’une copie antérieure ni attribution au jury.

## Identification de l’énoncé

Le fichier `data/sources/annales/x_m-prime_premiere-composition-de-mathematiques_1989/sujet.txt` contient la notice de provenance. Celle-ci identifie la première composition de 1989 par la référence UPS `m89xm1` et l’identifiant `f87d10e5710a4b3899f2`. Le registre local `src/bellecopie/corpus/banques_donnees/x_mathematiques_1989.py` rattache ce même identifiant à l’épreuve commune M′ et P′.

La transcription et les trois pages du fac-similé ont été lues dans `data/sources/annales/x_m-prime-p-prime_premiere-composition-de-mathematiques_1989/`. Le fichier `sujet.pdf` permet de contrôler les formules et les mentions marginales. Aucune figure n’est nécessaire et aucun élément de l’énoncé ne reste illisible.

## Écarts de source et corrections

- **Ensemble du sujet · bloquant pour la notice seule.** La notice M′ ne contient aucune des questions rédigées. Le fac-similé commun fournit l’intégralité de l’épreuve de quatre heures. Les questions 1.d, 2.c, 8.c, 9.b et 12, réservées à M′, figurent dans les deux versions. En 10.b, seule la demande entre crochets de distinguer deux cas est propre à P′. Le minimum est donné par une formule unique et ses conditions géométriques sont explicitées selon l’ordre des rangs.
- **Q1 à Q4, Q6 et Q8 · majeur pour les notations.** La transcription confond plusieurs barres de norme et plusieurs lettres. On distingue la norme euclidienne des vecteurs, la norme issue de la trace et la norme d’opérateur, notée $\|a\|_{\mathrm{op}}$ pour les trois barres de l’imprimé. Le feuillet 2 confirme $\ker(gf)$ en 6.a. En 8, il donne $s=I-f+fgf$, la racine $t$ et le produit $b=gt^{-1}f$.
- **Q9.b et Q9.c · omission majeure de la transcription.** Les deux lignes figurent sur le feuillet 3. La première demande de réaliser chaque valeur de $[0,1]$ comme valeur propre d’un produit de projecteurs. La seconde demande la distance au carré en fonction des rangs et de la trace du produit. Elles ont été rétablies séparément.
- **Q10.c · renvoi mineur de l’imprimé.** Le sujet renvoie à 9.c pour la définition de $m$, qui figure en 9.d. On conserve $m$ pour la dimension de l’intersection des images et on note $m_0$ sa plus petite valeur possible. C’est cette dernière qui intervient dans le maximum global.

## Relecture mathématique

- **Q1 à Q3.** La condition d’égalité de Cauchy-Schwarz est contrôlée pour chaque couple ligne-colonne. Les facteurs nuls sont isolés. Pour deux facteurs non nuls, leurs rangs seuls ne suffisent pas. Il faut que les images de $a^*$ et de $b$ soient une même droite. L’identité teste la constante optimale de Q2, et le chemin diagonal atteint les deux extrémités de l’intervalle.
- **Q4 à Q6.** Les projecteurs nul et identité sont inclus dans Q4. Pour deux droites orthogonales, la distance vaut $\sqrt 2$. Pour un angle de $\pi/4$, elle vaut exactement $1$, valeur exclue par l’inégalité stricte de Q6. Le calcul sur les normales donne le même seuil pour les plans.
- **Q7 et Q8.** Le sens des deux isométries et l’ordre des produits avec l’adjoint ont été contrôlés. L’unicité de la racine repose sur la diagonalisation des restrictions à chaque espace propre, y compris en cas de multiplicité. En 8.e, la surjectivité sur l’image de $g$ utilise l’égalité des dimensions.
- **Q9 et Q10.** L’expression par la trace vaut sans hypothèse de commutation. Pour deux droites à $\pi/4$, la trace vaut $1/2$ alors que l’intersection est nulle. Le passage au projecteur complémentaire ramène le maximum au minimum. Si les rangs coïncident, la distance minimale est nulle. Si leur somme vaut $n$, seule la projection complémentaire réalise la distance $\sqrt n$.
- **Q11 et Q12.** Les cas d’égalité de Q10 sont établis pour tous les projecteurs, ce qui justifie Q11.c. La relation $BB^*=A-A^2$ entraîne que $B^*$ annule le noyau de $A$. Les vecteurs propres associés à zéro sont donc traités sans division. La construction finale fournit un vecteur par élément d’une base propre de $A$, puis une base du noyau de $g$. Les cas $q=0$ et $q=n$ sont traités à part.

## Contrôles locaux

Les distances extrêmes et les inclusions caractérisant l’égalité ont aussi été vérifiées sur 9 212 couples de projecteurs diagonaux en dimensions 2 à 9. Pour chaque rang du second projecteur, on a fixé son image aux premiers axes et fait varier le premier sur tous les sous-espaces de coordonnées. Les preuves de Q10 couvrent également les projecteurs non commutants.

Le rendu Markdown et KaTeX du dépôt a été contrôlé en mémoire. Les deux textes comportent chacun douze rubriques de solution. Le guidé comprend 31 indications graduées, des rappels de cours et des encadrés de méthode et de pièges. Sa longueur est proche du double de celle du brut.
