# HEC Option générale — Mathématiques II 1989 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Un jeton part de $C_1$. De cette case, il choisit entre quatre destinations équiprobables, **y compris $C_1$**. Ailleurs, son mouvement est forcé : $C_4\to C_3\to C_2\to C_1$. Le sujet pose trois questions différentes sur ce mouvement : où est le jeton à un instant donné ? Combien de fois a-t-il occupé une case ? Quand la visite-t-il pour la première fois ?

| Partie | Travail à faire | Outil principal |
|---|---|---|
| I, Q1–Q2 | Résoudre un système avec une condition supplémentaire de somme | Élimination et équation dépendante |
| II, Q3–Q10 | Prouver la convergence d'une suite, puis encadrer numériquement sa limite | Minimum et maximum de quatre termes consécutifs |
| III, Q11–Q16 | Passer des positions aux nombres moyens de visites | Probabilités totales, indicatrices, somme télescopique |
| IV, Q17–Q22 | Distinguer les trajectoires qui atteignent une cible de celles qui l'ont déjà visitée | Décomposition en chemins, récurrence d'ordre deux |

**Organisation des quatre heures.** Une répartition possible est de consacrer 25 minutes à I, 55 minutes à II, 75 minutes à III et 65 minutes à IV, en gardant 20 minutes pour les contrôles. Les monotonies de II.1, la matrice de III.1.a et les indicatrices de III.2.a-b sont accessibles indépendamment des calculs plus longs. Deux passages demandent davantage de soin : majorer non pas un terme mais une fenêtre entière en II.2.a, et conserver le décalage d'un instant en III.2.c. Il n'est pas nécessaire de savoir calculer les puissances d'une matrice d'ordre quatre.

## Partie I — Système linéaire

Le système ne peut pas fixer quatre inconnues indépendamment : une relation lie ses lignes. La première question recherche la condition qui rend les équations compatibles. La seconde utilise une information qui n'est pas dans ces équations : la somme des inconnues.

### Q1
> [!INDICATION]
> Additionner les quatre équations sans chercher d'abord à les résoudre. Que devient le membre de gauche ?

> [!INDICATION]
> Pour la réciproque, choisir librement la première inconnue. Dans quel ordre peut-on calculer les trois autres sans division supplémentaire ?

#### Solution
**I.1.** Pour lever l'ambiguïté de signe de la formule extraite, utilisons la convention $BX=Y$, où $B=A-I_4$ et où $A$ sera la matrice de transition de III.1.a :
$$
B=\begin{pmatrix}
-3/4&1&0&0\\
1/4&-1&1&0\\
1/4&0&-1&1\\
1/4&0&0&-1
\end{pmatrix}.
$$
Dans la première colonne, les trois quarts positifs compensent $-3/4$. Dans chacune des autres colonnes, les deux coefficients non nuls sont opposés. En additionnant les équations, il reste donc $0=y_1+y_2+y_3+y_4$. C'est la **nécessité**.

Pour la **suffisance**, fixons $x_1=4t$. La dernière équation se lit $t-x_4=y_4$. La troisième se lit $t-x_3+x_4=y_3$, et la deuxième $t-x_2+x_3=y_2$. On en tire
$$
\begin{aligned}
x_4&=t-y_4,\\
x_3&=2t-y_3-y_4,\\
x_2&=3t-y_2-y_3-y_4.
\end{aligned}
$$
Il reste une seule équation à vérifier : $-3t+x_2=y_1$. Elle est satisfaite pour tout $t$ précisément lorsque
$$
\boxed{y_1+y_2+y_3+y_4=0.}
$$

> [!METHODE]
> Une relation entre les lignes fournit une condition nécessaire sur le second membre. Pour prouver qu'elle suffit, on peut construire une solution en omettant une ligne, puis vérifier cette dernière.

### Q2
> [!INDICATION]
> Réutiliser la famille de solutions déjà obtenue. Dans la somme des quatre inconnues, compter les occurrences de $t$, puis celles de chaque $y_j$.

#### Solution
**I.2.** Chaque solution compatible est déterminée par $t$. Dans $x_4$, on retranche $y_4$ ; dans $x_3$, on retranche $y_3+y_4$ ; dans $x_2$, on retranche $y_2+y_3+y_4$. La somme est donc
$$
x_1+x_2+x_3+x_4=10t-y_2-2y_3-3y_4.
$$
Le coefficient de $t$ n'étant pas nul, il y a exactement une valeur de ce paramètre qui convient :
$$
\boxed{t=\frac{a+y_2+2y_3+3y_4}{10}.}
$$
La réponse est alors
$$
\boxed{(x_1,x_2,x_3,x_4)=(4t,\;3t-y_2-y_3-y_4,\;2t-y_3-y_4,\;t-y_4).}
$$
Elle ne fait pas intervenir $y_1$, déjà imposé par la compatibilité. Pour un système écrit avec $I_4-A$ au lieu de $A-I_4$, les seconds membres à insérer dans ces deux formules sont les $-y_i$. Si le coefficient matriciel est $cB$, on divise d'abord le second membre par $c$.

**Contrôle.** Lorsque $Y=0$, on obtient les solutions proportionnelles à $(4,3,2,1)$. Leur somme détermine bien le facteur de proportionnalité ; cette direction réapparaîtra comme loi limite à la partie III.

## Partie II — Une récurrence de moyenne

On suppose ici que $p_{n+4}$ est la moyenne arithmétique des quatre termes qui le précèdent. Ces termes peuvent être des réels quelconques. Plutôt que de chercher un sens de variation pour $p_n$, on suit les bornes de la fenêtre allant du rang $n$ au rang $n+3$.

### Q3
> [!INDICATION]
> Comparer deux fenêtres consécutives : trois de leurs termes sont inchangés. Situer le terme qui entre par rapport aux bornes de la fenêtre qu'il quitte.

#### Solution
**II.1.a.** Posons $m_n=\min_{0\le j\le3}p_{n+j}$ et $M_n=\max_{0\le j\le3}p_{n+j}$. Chacun des quatre termes est compris entre ces deux bornes. En additionnant les quatre encadrements et en divisant par quatre, on obtient le même encadrement pour $p_{n+4}$.

Dans la fenêtre suivante, les trois termes conservés et le terme ajouté appartiennent donc tous à $[m_n,M_n]$. Le plus petit n'est pas inférieur à $m_n$ et le plus grand n'est pas supérieur à $M_n$ :
$$
\boxed{m_{n+1}\ge m_n,\qquad M_{n+1}\le M_n.}
$$

### Q4
> [!INDICATION]
> Combiner l'appartenance de $p_n$ à sa propre fenêtre et les deux sens de variation obtenus en Q3.

#### Solution
**II.1.b.** Le terme $p_n$ figure dans le calcul de $m_n$ et de $M_n$, d'où $m_n\le p_n\le M_n$. Depuis le rang zéro, le minimum n'a pu que monter et le maximum n'a pu que descendre. Cela donne
$$
\boxed{m_0\le m_n\le p_n\le M_n\le M_0.}
$$
Les bornes extrêmes dépendent seulement des quatre conditions initiales.

### Q5
> [!INDICATION]
> Pour chacune des suites monotones, repérer dans Q4 la borne dont on a besoin pour appliquer le théorème de convergence monotone.

#### Solution
**II.1.c.** Par Q4, la suite croissante $(m_n)$ est majorée par $M_0$ : elle converge vers un réel $m$. De même, $(M_n)$ décroît et est minorée par $m_0$ : elle converge vers un réel $M$. L'ordre large passe à la limite dans $m_n\le M_n$, donc $\boxed{m\le M}$.

> [!PIEGE]
> Des intervalles emboîtés peuvent conserver une longueur non nulle. On ne peut pas encore déduire la convergence de $p_n$ de son seul encadrement.

### Q6
> [!INDICATION]
> Pour améliorer la majoration d'une moyenne par le maximum, isoler un terme dont on connaît une valeur plus précise.

> [!INDICATION]
> Le maximum visé porte sur quatre nouveaux termes. Écrire la même majoration à quatre rangs de départ successifs, puis chercher un majorant qui leur soit commun.

#### Solution
**II.2.a.** L'un au moins des quatre termes de la fenêtre vaut exactement $m_n$. Même s'il y en a plusieurs, on peut en distinguer un et majorer chacun des trois autres par $M_n$. Il vient
$$
p_{n+4}\le \frac{m_n+3M_n}{4}.
$$
Comme $(m_n)$ croît vers $m$, remplacer $m_n$ par $m$ donne encore un majorant. Ainsi
$$
p_{n+4}\le \frac{m+3M_n}{4}.
$$
Appliquons cette dernière inégalité en remplaçant $n$ par $n+j$, pour $j$ allant de 0 à 3 :
$$
p_{n+4+j}\le \frac{m+3M_{n+j}}4.
$$
Or $M_{n+j}\le M_n$. Le nombre $(m+3M_n)/4$ majore donc les quatre termes $p_{n+4},\ldots,p_{n+7}$, et pas seulement le premier. Par définition de leur maximum,
$$
\boxed{M_{n+4}\le\frac{3M_n+m}{4}.}
$$

> [!METHODE]
> Le décalage de quatre rangs sert à renouveler toute la fenêtre. Avec un seul pas, un ancien terme égal à $M_n$ pourrait encore y figurer.

### Q7
> [!INDICATION]
> Faire tendre $n$ vers l'infini dans la dernière inégalité. Comparer le sens de l'inégalité obtenue avec celui établi en Q5.

#### Solution
**II.2.b.** Les suites $(M_{n+4})$ et $(M_n)$ ont la même limite $M$. On obtient donc $4M\le 3M+m$, ce qui implique $M\le m$. Comme on sait déjà que $m\le M$, on a $\boxed{m=M}$.

### Q8
> [!INDICATION]
> Revenir à l'encadrement du terme lui-même, sans supposer que la suite $(p_n)$ est monotone.

#### Solution
**II.2.c.** Dans $m_n\le p_n\le M_n$, les deux suites extrêmes convergent à présent vers le même nombre. Par encadrement,
$$
\boxed{p_n\longrightarrow \ell,\qquad \ell=m=M.}
$$
La preuve vaut pour **toute** donnée initiale réelle. La valeur de la limite, elle, dépend de cette donnée.

### Q9
> [!INDICATION]
> Au moment d'un calcul, de combien de termes précédents a-t-on besoin ? Prévoir aussi le cas où l'on demande moins de quatre valeurs.

#### Solution
**II.3.a.** Les termes de départ sont
$$
(p_0,p_1,p_2,p_3)=\left(1,\frac14,\frac5{16},\frac{25}{64}\right).
$$
On peut n'utiliser que quatre emplacements de mémoire, plus une variable temporaire :

```text
Lire N, entier naturel.
Placer 1, 1/4, 5/16 et 25/64 dans a, b, c et d, respectivement.
Pour k allant de 0 à N :
    Afficher k et la valeur de a.
    Calculer s, moyenne de a, b, c et d.
    Remplacer simultanément (a, b, c, d) par (b, c, d, s).
```

Au début de l'itération de rang $k$, les quatre variables contiennent les termes de rangs $k$ à $k+3$. C'est vrai au départ, et la mise à jour le conserve puisque $s=p_{k+4}$. Le premier nombre affiché est donc $p_0$ et le dernier $p_N$, y compris si $N<3$.

### Q10
> [!INDICATION]
> Utiliser les quatre derniers termes disponibles ensemble, plutôt que de prendre la dernière valeur affichée comme limite.

#### Solution
**II.3.b.** Par exemple, la première application de la récurrence donne
$$
p_4=\frac{1+1/4+5/16+25/64}{4}=\frac{125}{256}.
$$
Voici les résultats. La colonne entière permet de vérifier les décimales sans arrondi intermédiaire.

| $n$ | $4^n p_n$ | $p_n$ |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 1 | 0,25 |
| 2 | 5 | 0,3125 |
| 3 | 25 | 0,390625 |
| 4 | 125 | 0,48828125 |
| 5 | 369 | 0,3603515625 |
| 6 | 1589 | 0,387939453125 |
| 7 | 6665 | 0,40679931640625 |
| 8 | 26925 | 0,4108428955078125 |
| 9 | 102625 | 0,391483306884765625 |
| 10 | 418661 | 0,39926624298095703125 |

La dernière fenêtre intégralement connue commence en 7. On y lit $m_7=p_9$ et $M_7=p_8$. Comme $m_7\le \ell\le M_7$, on obtient l'encadrement exact
$$
\boxed{\frac{102625}{262144}\le\ell\le\frac{26925}{65536}.}
$$
Un encadrement décimal, arrondi **vers l'extérieur**, est $0{,}39148\le\ell\le0{,}41085$.

**Complément : un contrôle exact.** Posons
$$
S_n=p_n+2p_{n+1}+3p_{n+2}+4p_{n+3}.
$$
En soustrayant $S_n$ de $S_{n+1}$, il reste $4p_{n+4}-(p_n+p_{n+1}+p_{n+2}+p_{n+3})$, qui est nul. Ainsi $S_n=S_0=4$. Maintenant que la convergence est démontrée, on peut passer à la limite : $10\ell=4$. La valeur $2/5$ est bien dans l'intervalle calculé. L'invariant seul, sans preuve de convergence, n'aurait pas suffi.

## Partie III — Positions et nombres moyens de passages

Les probabilités $q(n,i)$ concernent **un instant**. Les variables $Y(n,i)$ compteront ensuite **tous les instants** d'occupation de la case jusqu'à $n$. Le passage des unes aux autres utilise seulement le fait qu'un compteur est une somme d'indicatrices.

### Q11
> [!INDICATION]
> Le sujet écrit la loi comme un vecteur colonne. Fixer d'abord la case de départ et inscrire toutes les probabilités d'arrivée dans une même colonne.

#### Solution
**III.1.a.** Avec $Q_n=(q(n,1),q(n,2),q(n,3),q(n,4))^{\mathsf T}$, le coefficient $A_{ij}$ donne la probabilité d'aller **de $C_j$ vers $C_i$**. Depuis $C_1$, les quatre coefficients valent $1/4$. Depuis chacune des trois autres cases, une seule arrivée est possible et son coefficient vaut 1. On obtient
$$
A=\begin{pmatrix}
1/4&1&0&0\\
1/4&0&1&0\\
1/4&0&0&1\\
1/4&0&0&0
\end{pmatrix}.
$$
En décomposant l'arrivée en $C_i$ selon la position à l'instant $n$, on obtient la ligne $i$ du produit, donc $\boxed{Q_{n+1}=A Q_n}$. Au départ, $Q_0=(1,0,0,0)^{\mathsf T}$.

> [!PIEGE]
> Dans cette convention, ce sont les **colonnes** de $A$ qui somment à 1. Le produit $AQ_0$ doit redonner la première colonne : au premier pas, toutes les cases sont bien équiprobables.

### Q12
> [!INDICATION]
> Partir de l'arrivée en $C_4$, dont la provenance est unique. Substituer cette relation dans celle de l'arrivée en $C_3$ un instant plus tard, puis continuer.

> [!INDICATION]
> Une fois les quatre limites exprimées à l'aide de celle de la première case, quelle identité sur les probabilités permet d'en fixer la valeur ?

#### Solution
**III.1.b.** La dernière ligne de la matrice donne directement
$$
q(n+1,4)=\tfrac14 q(n,1).
$$
Pour entrer en $C_3$ à l'instant $n+2$, on peut soit avoir choisi $C_3$ depuis $C_1$, soit venir de $C_4$. Ainsi
$$
\begin{aligned}
q(n+2,3)
&=\tfrac14 q(n+1,1)+q(n+1,4)\\
&=\tfrac14\bigl(q(n,1)+q(n+1,1)\bigr).
\end{aligned}
$$
La même substitution, d'abord pour l'arrivée en $C_2$ puis pour l'arrivée en $C_1$, donne
$$
\begin{aligned}
q(n+3,2)&=\tfrac14\bigl(q(n,1)+q(n+1,1)+q(n+2,1)\bigr),\\
q(n+4,1)&=\tfrac14\sum_{j=0}^3 q(n+j,1).
\end{aligned}
$$
Cette dernière relation est celle de la partie II. Vérifions les valeurs initiales : $Q_1=(1,1,1,1)^{\mathsf T}/4$, puis $Q_2=(5,5,5,1)^{\mathsf T}/16$. La première composante de $Q_3$ vaut donc $5/64+5/16=25/64$. Avec $q(0,1)=1$, les quatre valeurs initiales coïncident bien : $\boxed{q(n,1)=p_n}$.

Notons $\ell$ la limite établie en II. Les relations précédentes font tendre les composantes de $Q_n$ vers $\ell$, $3\ell/4$, $2\ell/4$ et $\ell/4$, dans cet ordre. À tout instant, le jeton est sur une et une seule case, donc la somme des quatre probabilités vaut 1. À la limite, cela donne $(10/4)\ell=1$, d'où
$$
\boxed{\lim_{n\to\infty}Q_n=\frac{1}{10}(4,3,2,1)^{\mathsf T}.}
$$

> [!METHODE]
> Résoudre $A\pi=\pi$ suggère une loi limite, mais ne prouve pas que $Q_n$ converge. Ici, la récurrence et la partie II apportent la convergence ; la somme des probabilités fixe ensuite la normalisation.

### Q13
> [!INDICATION]
> Compter les occupations d'abord instant par instant, sans prendre d'espérance.

#### Solution
**III.2.a.** Pour chaque trajectoire et pour chaque $k$, une des indicatrices $Z(k,i)$ vaut 1 et les trois autres valent 0. En échangeant l'ordre des deux sommes finies, on trouve
$$
\sum_{i=1}^4Y(n,i)=\sum_{k=0}^n\sum_{i=1}^4 Z(k,i)=n+1.
$$
C'est une **identité sur chaque trajectoire**. L'instant initial compte ; deux occupations successives d'une même case comptent aussi séparément.

### Q14
> [!INDICATION]
> Rappeler la loi d'une variable qui vaut 1 sur un événement et 0 en dehors. Quelle propriété de l'espérance s'applique à un compteur ?

#### Solution
**III.2.b.** La variable $Z(n,i)$ vaut 1 avec probabilité $q(n,i)$, et 0 avec la probabilité complémentaire. Par conséquent,
$$
\mathbb E[Z(n,i)]=q(n,i).
$$
On passe à $Y(n,i)$ par linéarité :
$$
\mathbb E[Y(n,i)]=\sum_{k=0}^n q(k,i).
$$
En rassemblant ces quatre relations en colonne, on a
$$
\boxed{E_n=Q_0+Q_1+\cdots+Q_n.}
$$
Aucune indépendance entre les positions successives n'est nécessaire pour additionner ces espérances.

### Q15
> [!INDICATION]
> Multiplier la somme des $Q_k$ par $A$. Comparer la somme obtenue avec la somme de départ : quels termes ne se compensent pas ?

> [!INDICATION]
> Pour appliquer la partie I, identifier séparément le second membre et la somme des inconnues. Cette dernière est connue par un argument de comptage.

#### Solution
**III.2.c.** La somme $A E_n$ commence par $Q_1$ et se termine par $Q_{n+1}$. En lui retranchant $E_n$, on trouve
$$
\boxed{(A-I_4)E_n=Q_{n+1}-Q_0.}
$$
Sous la convention opposée, la même égalité s'écrit $(I_4-A)E_n=Q_0-Q_{n+1}$. Dans les deux cas, le second membre a une somme nulle, puisqu'il s'agit d'une différence de lois de probabilité.

La contrainte supplémentaire vient de Q13 en prenant l'espérance :
$$
\sum_{i=1}^4\mathbb E[Y(n,i)]=n+1.
$$
Dans la convention de Q2, on prend ainsi $a=n+1$. Comme le jeton part de $C_1$, les composantes 2, 3 et 4 du second membre sont simplement $s_j=q(n+1,j)$ pour $j=2,3,4$. Définissons
$$
T_n=\frac{n+1+s_2+2s_3+3s_4}{10}.
$$
La substitution dans la solution de la partie I donne la réponse exacte à tout rang :
$$
\begin{aligned}
\mathbb E[Y(n,1)]&=4T_n,\\
\mathbb E[Y(n,2)]&=3T_n-s_2-s_3-s_4,\\
\mathbb E[Y(n,3)]&=2T_n-s_3-s_4,\\
\mathbb E[Y(n,4)]&=T_n-s_4.
\end{aligned}
$$

**Contrôle au rang zéro.** Les trois $s_j$ valent alors $1/4$, car ils sont évalués à l'instant 1. On trouve $T_0=1/4$, puis $E_0=(1,0,0,0)^{\mathsf T}$ : seul le passage initial en $C_1$ est compté.

### Q16
> [!INDICATION]
> Dans $T_n$, séparer le terme proportionnel à $n$ de ce qui possède une limite finie. Faire de même dans chacune des quatre espérances.

#### Solution
**III.2.d.** D'après Q12, $s_2\to 3/10$, $s_3\to 2/10$ et $s_4\to 1/10$. La combinaison pondérée figurant dans $T_n$ a donc pour limite
$$
\frac{3+2\cdot2+3\cdot1}{10}=1.
$$
Le $1$ déjà présent dans $n+1$ doit être conservé. Il vient $T_n=(n+2)/10+o(1)$. Pour la deuxième case, par exemple, le terme constant de $3T_n$ vaut $6/10$, exactement compensé par la limite de $s_2+s_3+s_4$. Voici le résultat pour les quatre cases :

| Case | Nombre moyen de passages jusqu'à $n$ | $f_i$ | $g_i$ |
|---|---|---:|---:|
| $C_1$ | $\frac25 n+\frac45+o(1)$ | $2/5$ | $4/5$ |
| $C_2$ | $\frac3{10}n+o(1)$ | $3/10$ | $0$ |
| $C_3$ | $\frac15 n+\frac1{10}+o(1)$ | $1/5$ | $1/10$ |
| $C_4$ | $\frac1{10}n+\frac1{10}+o(1)$ | $1/10$ | $1/10$ |

Chaque reste est une combinaison linéaire des écarts entre les $s_j$ et leurs limites ; il tend donc bien vers zéro. Les $f_i$ somment à 1, et les $g_i$ aussi, comme l'impose l'identité exacte de somme $n+1$.

> [!PIEGE]
> La convergence de $q(n,i)$ permet d'identifier la pente moyenne, mais pas de sommer indistinctement des erreurs $o(1)$ en espérant obtenir encore $o(1)$. La formule télescopique de Q15 est ce qui donne le terme constant.

## Partie IV — Premiers passages

On cherche maintenant un **premier** instant. Pour $U$, la première sortie de $C_1$ suffit à prévoir quand le jeton atteindra $C_2$. Pour $V$, une sortie vers $C_2$ peut au contraire ramener le jeton au départ sans lui avoir fait visiter $C_3$ : il faut garder en mémoire l'absence de visite antérieure.

### Q17
> [!INDICATION]
> Avant sa première sortie de $C_1$, le jeton n'a qu'une trajectoire possible. Après cette sortie, regarder le nombre de pas forcés qui restent jusqu'à $C_2$.

#### Solution
**IV.1.a.** Supposons que la première sortie de $C_1$ ait lieu à l'instant $k$ et se fasse vers $C_j$, où $j$ vaut 2, 3 ou 4. Il faut $k-1$ choix successifs de $C_1$, puis un choix de $C_j$. Chacun de ces choix a probabilité $1/4$ indépendamment du passé, si bien que l'événement décrit a probabilité $4^{-k}$.

| Destination de la première sortie | Instant du premier passage en $C_2$ | Sortie nécessaire pour que $U=n$ |
|---|---:|---:|
| $C_2$ | $k$ | $k=n$ |
| $C_3$ | $k+1$ | $k=n-1$ |
| $C_4$ | $k+2$ | $k=n-2$ |

Il faut conserver uniquement les lignes où $k\ge1$. Pour $n=1$, seule la première convient : $\mathbb P(U=1)=1/4$. Pour $n=2$, les deux premières conviennent, d'où
$$
\mathbb P(U=2)=\frac1{16}+\frac14=\frac5{16}.
$$
Pour $n\ge3$, les trois événements sont possibles et disjoints. On additionne leurs probabilités :
$$
\boxed{\mathbb P(U=n)=4^{-n}+4^{-(n-1)}+4^{-(n-2)}=\frac{21}{4^n}.}
$$

### Q18
> [!INDICATION]
> Isoler les deux premiers rangs. À partir de quel indice commence la série géométrique à sommer ?

#### Solution
**IV.1.b.** Les rangs 1 et 2 portent une masse totale de $9/16$. À partir du rang 3, la masse vaut
$$
21\sum_{n=3}^{\infty}4^{-n}=21\frac{1/64}{1-1/4}=\frac7{16}.
$$
La somme totale est donc $\boxed{1}$. Autrement dit, l'éventualité « le jeton n'atteint jamais $C_2$ » a probabilité nulle. Cela correspond ici au seul moyen d'éviter indéfiniment $C_2$ : choisir $C_1$ à chaque pas.

### Q19
> [!INDICATION]
> On peut pondérer chaque probabilité par son rang. Une autre voie consiste à décomposer le temps total en un temps d'attente de sortie et un délai déterminé par la case choisie.

#### Solution
**IV.1.c.** Notons $K$ l'instant de première sortie et $J$ l'indice de sa destination. L'analyse des trajectoires donne exactement $U=K+(J-2)$. À chaque pas passé en $C_1$, la probabilité de sortir vaut $3/4$. Ainsi $K$ est géométrique de paramètre $3/4$ sur les entiers strictement positifs et $\mathbb E(K)=4/3$.

Pour chacune des trois destinations, $\mathbb P(K=k,J=j)=4^{-k}$. En sommant pour $k\ge1$, on trouve $\mathbb P(J=j)=1/3$. Le délai $J-2$ est donc uniforme sur $\{0,1,2\}$ et son espérance vaut 1. Finalement,
$$
\boxed{\mathbb E(U)=\frac43+1=\frac73.}
$$

**Vérification par la loi.** La formule $\sum_{n\ge1}nx^n=x/(1-x)^2$ donne $4/9$ en $x=1/4$. Pour sommer $n\mathbb P(U=n)$, il faut utiliser le facteur 21 seulement après avoir retranché les contributions $1/4$ et $2/16$ de cette série. On retrouve $7/3$.

### Q20
> [!INDICATION]
> Reconstituer le dernier pas d'un chemin qui arrive en $C_1$ sans avoir visité $C_3$. Dans le cas où il vient de $C_2$, reconstituer aussi l'avant-dernier pas.

> [!INDICATION]
> Pour expliciter la suite, chercher les solutions géométriques de sa récurrence. Utiliser leur somme et leur produit pour simplifier le calcul des constantes.

#### Solution
**IV.2.a.** Abrégeons $r(n,1)$ en $h_n$. À l'instant 0, le jeton est en $C_1$ et n'a pas vu $C_3$, donc $h_0=1$. À l'instant 1, il doit avoir choisi de rester sur place : $h_1=1/4$.

Pour $n\ge2$, il y a deux fins de chemin disjointes :

- le jeton était en $C_1$ à l'instant $n-1$ sans visite de $C_3$, puis a choisi $C_1$ ;
- le jeton était en $C_2$ à l'instant $n-1$, puis est revenu en $C_1$. Comme il n'est pas passé en $C_3$, il a nécessairement fait $C_1\to C_2$ au pas précédent.

Les contributions sont $h_{n-1}/4$ et $h_{n-2}/4$. Ainsi
$$
h_n=\tfrac14(h_{n-1}+h_{n-2}).
$$
L'équation caractéristique est $4z^2-z-1=0$. Ses deux racines distinctes sont
$$
\alpha=\frac{1+\sqrt{17}}8,\qquad \beta=\frac{1-\sqrt{17}}8.
$$
La solution générale est de la forme $h_n=c\alpha^n+d\beta^n$. Il faut $c+d=1$ et $c\alpha+d\beta=1/4$. Comme $1/4=\alpha+\beta$, ces équations donnent $c=\alpha/(\alpha-\beta)$ et $d=-\beta/(\alpha-\beta)$. D'où
$$
\boxed{r(n,1)=\frac{\alpha^{n+1}-\beta^{n+1}}{\alpha-\beta}.}
$$

> [!PIEGE]
> $r(n,1)$ n'est pas $q(n,1)$. Un chemin $C_1\to C_3\to C_2\to C_1$, par exemple, contribue à $q(3,1)$ mais pas à $r(3,1)$.

### Q21
> [!INDICATION]
> Examiner les provenances possibles des arrivées en $C_2$ et en $C_4$, en retirant les chemins qui ont visité la case interdite.

#### Solution
**IV.2.b.** Aucune de ces deux cases n'est occupée au départ, donc $r(0,2)=r(0,4)=0$. L'unique provenance de $C_4$ est $C_1$. Pour $C_2$, il y aurait normalement deux provenances, $C_1$ et $C_3$, mais la seconde est exclue. Il faut donc, dans les deux cas, avoir été en $C_1$ sans visite de $C_3$ et avoir effectué un choix de probabilité $1/4$. Pour $n\ge1$,
$$
\boxed{r(n,2)=r(n,4)=\frac{h_{n-1}}4
=\frac{\alpha^n-\beta^n}{4(\alpha-\beta)}.}
$$
Un chemin qui arrive en $C_4$ reste autorisé : son passage forcé en $C_3$ aura lieu **à l'instant suivant**.

### Q22
> [!INDICATION]
> Décomposer le premier passage en $C_3$ selon la position juste avant ce passage. Employer les probabilités avec évitement, non les probabilités de présence ordinaires.

> [!INDICATION]
> Pour l'espérance, vérifier d'abord qu'elle est finie. Puis examiner, après chacun des quatre choix du premier pas, si l'on touche la cible ou si l'on revient au point de départ.

#### Solution
**IV.2.c.** Juste avant le premier passage, le jeton peut être en $C_1$, auquel cas il doit choisir $C_3$, ou en $C_4$, auquel cas le pas est forcé. Cela donne pour tout $n\ge1$
$$
\mathbb P(V=n)=\tfrac14 h_{n-1}+r(n-1,4).
$$
Au rang 1, la formule donne $1/4$. Pour $n\ge2$, elle donne $(h_{n-1}+h_{n-2})/4$, que l'on reconnaît comme $h_n$. L'égalité vaut donc dès le rang 1 :
$$
\boxed{\mathbb P(V=n)=h_n=\frac{\alpha^{n+1}-\beta^{n+1}}{\alpha-\beta}\quad(n\ge1).}
$$

Si la cible n'a pas été atteinte à l'instant $n$ ni auparavant, le jeton est dans l'une des trois cases $C_1,C_2,C_4$. Pour $n\ge1$, on a donc $\mathbb P(V>n)=h_n+h_{n-1}/2$. Les deux racines ont un module strictement inférieur à 1 : cette probabilité tend vers zéro et la série $\sum_{n\ge1}n h_n$ converge absolument. Ainsi $V$ est presque sûrement fini et son espérance $v$ est finie.

Calculons $v$ en conditionnant par le premier choix. À tout retour en $C_1$ sans visite de $C_3$, l'attente moyenne restante est de nouveau $v$, puisque le prochain choix est indépendant des positions antérieures.

| Premier choix | Suite jusqu'à la cible ou au retour en $C_1$ | Temps moyen total conditionnel |
|---|---|---:|
| $C_1$ | un pas déjà effectué, nouveau départ | $1+v$ |
| $C_2$ | retour forcé en $C_1$ au deuxième pas | $2+v$ |
| $C_3$ | cible atteinte au premier pas | $1$ |
| $C_4$ | cible atteinte au deuxième pas | $2$ |

Chaque ligne a probabilité $1/4$, d'où $4v=(1+v)+(2+v)+1+2$. Il en résulte
$$
\boxed{\mathbb E(V)=3.}
$$

## Bilan

- **Pour une récurrence de moyenne**, suivre les extrêmes de la fenêtre, puis utiliser le poids d'un terme minimal pour montrer que les deux limites coïncident. La monotonie de la suite elle-même n'est pas requise.
- **Pour un nombre de visites**, sommer des indicatrices. Ici, la différence entre la somme des lois et sa translatée ne contient plus que deux termes de bord ; c'est ce qui rend possible le calcul exact des espérances.
- **Pour une première visite**, éliminer les chemins qui ont déjà touché la cible. La loi obtenue peut ensuite être sommée directement, ou son espérance calculée en conditionnant sur le premier pas.
- **Contrôles à conserver sur la copie** : somme des probabilités égale à 1, somme des nombres de visites égale à $n+1$, et conditions initiales vérifiées dans toute formule de récurrence. Ces trois tests détectent respectivement une transition oubliée, un décalage de rang et une erreur dans les constantes.
