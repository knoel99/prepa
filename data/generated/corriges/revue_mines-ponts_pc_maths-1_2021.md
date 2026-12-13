# Mines-Ponts PC — Maths 1 2021 · Revue

## Périmètre

Les deux corrigés ont été rédigés à partir de la lecture intégrale de `data/sources/annales/mines-ponts_pc_maths-1_2021/sujet.txt`. Les formules ambiguës ont été vérifiées dans le fichier `sujet.pdf` du même répertoire. La revue porte sur ces deux rédactions originales. Aucune copie antérieure ni aucun rapport de jury n’a servi de source.

Les cinq parties et les 22 questions sont traitées dans l’ordre. Le dernier paragraphe de l’énoncé présente la convergence en loi vers une loi de Cauchy comme un prolongement par l’analyse de Fourier. La démonstration demandée s’arrête à la convergence simple des fonctions caractéristiques et à la discussion de son uniformité.

## Difficultés de lecture résolues

Les trois points suivants concernent l’extraction du texte. La lecture du PDF les lève sans modifier l’énoncé.

- **Q8, page 2, risque majeur.** Les barres de module de la première intégrale sont peu visibles dans le texte. La puissance porte sur $\lvert(1-t)/(1-tz)\rvert$. La seconde intégrale est complexe et on majore son module.
- **Q9, page 3, risque majeur.** L’ordre des caractères extraits brouille la puissance au numérateur. Il faut lire $z^n/n$, ce que confirme le calcul du coefficient de Taylor.
- **Q17, page 4, risque majeur.** L’exponentielle multiplie toute la différence $R_n-\alpha/n$. Cette portée des parenthèses est essentielle pour la convergence normale.

Aucune figure n’est nécessaire à la résolution. Aucune donnée n’a dû être estimée.

## Relecture mathématique

| Questions | Point vérifié | Justification retenue |
|---|---|---|
| Q1 à Q3 | Existence des espérances | Regroupement des masses positives ou nulles, puis troncature à un nombre fini de seuils. La comparaison au carré utilise le fait que $X$ est à valeurs entières. |
| Q4 et Q5 | Conservation de la symétrie | Le transfert de l’égalité en loi précède le calcul éventuel de l’espérance. L’indépendance permet de comparer les masses des couples. |
| Q6 à Q9 | Bord du disque unité | L’inégalité est stricte pour $t>0$. La convergence dominée s’applique sur $]0,1]$. Le reste de Taylor à l’ordre $n$ est exactement la seconde intégrale de Q8. |
| Q10 à Q13 | Dérivation et signe | Les majorants sont locaux en $t$. Le choix $t=\theta-\pi$ impose $L_z(1)=-F(t)$. La constante d’intégration est fixée par $F(0)=\ln 2$. |
| Q14 à Q16 | Continuité et décalage d’indice | Les masses majorent les termes de la série de Q15. Au rang $N$ en Q16, le terme final est $-R_{N+1}\cos(Nt)$ et tend vers zéro. |
| Q17 et Q18 | Comportement en zéro | Le reste sommable a une somme réelle en zéro. La contribution du cosinus est en $o(t)$ à droite. Les pentes à droite et à gauche sont respectivement $-\pi\alpha/2$ et $\pi\alpha/2$. |
| Q19 et Q20 | Produit et changement d’échelle | Les sinus ont une espérance nulle par imparité. La récurrence porte sur la somme, puis la division par $n$ agit sur l’argument. |
| Q21 et Q22 | Portée de la limite | À $t$ fixé, la base de la puissance est positive à partir d’un certain rang. En $t_n=2\pi n$, l’écart à la limite tend vers un. |

## Vérification indépendante du signe en Q18

Pour ce contrôle, prenons comme loi de $|X|$ celle qui attribue à tout entier $n\ge 1$ la masse $1/(n(n+1))$. Répartissons chaque masse également entre les deux signes pour obtenir une loi symétrique. Par télescopage, la masse totale vaut un et $R_n=1/n$ pour $n\ge 1$.

En $t=\pi/2$, seuls les indices pairs contribuent au calcul direct par les masses. On obtient

$$
\begin{aligned}
\Phi_X(\pi/2)&=\sum_{k=1}^{+\infty}\frac{(-1)^k}{2k(2k+1)}\\
&=-\int_0^1\frac{u(1-u)}{1+u^2}\,\mathrm du\\
&=1-\frac{\ln 2}{2}-\frac{\pi}{4}.
\end{aligned}
$$

En effet, on intègre la somme géométrique de termes $(-1)^k u^{2k-1}(1-u)$. La série des intégrales des modules converge par comparaison à $\sum 1/k^2$, ce qui justifie l’intégration terme à terme sur $]0,1[$.

La Q13 donne pour cette loi $A(\pi/2)=-(\ln 2)/2$ et $B(\pi/2)=\pi/4$. On retrouve bien le calcul direct avec le signe moins devant la contribution des sinus en Q18.

## Contrôles de forme

Chaque version contient 22 titres de question et 22 solutions. Le guidé comporte 32 indications, avec au moins une indication avant chaque solution, et représente environ 2,2 fois la longueur du brut en caractères. Les contrôles locaux portent sur les en-têtes, l’ordre des parties, les délimiteurs, la densité des formules et leur lecture par Markdown et KaTeX.

**Bilan de la relecture.** Aucune question omise, aucune ambiguïté de lecture restante et aucune erreur mathématique repérée dans les versions finales.
