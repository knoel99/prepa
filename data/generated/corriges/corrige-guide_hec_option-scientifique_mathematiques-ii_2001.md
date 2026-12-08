# HEC Option scientifique — Mathématiques II 2001 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, pose une question d’assurance : si les primes entrent à vitesse constante mais que les indemnisations arrivent par sauts, quelle est la probabilité que le capital devienne négatif ? Les délais $A_i$ entre sinistres sont exponentiels d’espérance $1$. Les coûts $C_i$ sont exponentiels d’espérance $c$. Toute la famille est indépendante. La date du $n$-ième sinistre est $T_n=\sum_{i=1}^n A_i$, avec $T_0=0$.

| Partie | Question directrice | Outil principal |
|---|---|---|
| I | Combien de sinistres ont eu lieu à la date $t$ ? | Passer du nombre d’arrivées à la date de l’arrivée suivante. |
| II | Y a-t-il eu déficit à l’un des deux premiers sinistres ? | Calculer la densité d’une perte nette et décomposer suivant la première perte. |
| III | Que change le signe du gain moyen par sinistre ? | Comparer la dérive aux fluctuations par Tchebychev ou par le théorème central limite. |
| IV | Quand les primes sont suffisantes en moyenne, quel risque subsiste ? | Majorer la probabilité de franchissement, puis prouver l’unicité dans une équation intégrale. |

**Organisation du travail.** Un découpage possible est de consacrer 40 min à I, 55 min à II, 55 min à III et 75 min à IV, puis 15 min à la relecture. Les calculs de moments en I.1, III.4 et IV.2 restent accessibles même si l’on a bloqué sur un calcul intégral. Dans la dernière partie, il est utile de lire IV.5 avant de commencer : on comprend alors pourquoi il faut démontrer la limite de $\Pi$ à l’infini. Les 38 repères ci-dessous suivent les questions et sous-questions de l’énoncé.

## Partie I — Étude d’une variable aléatoire

Il y a deux variables différentes : $T_n$ a un **rang fixé** et une date aléatoire ; $N(t)$ a une **date fixée** et compte un nombre aléatoire d’arrivées. La croissance des dates permet de passer de l’une à l’autre.

### Q1
> [!INDICATION]
> **I.1.** Partir des moments d’une exponentielle. Pour lequel des deux moments demandés l’indépendance intervient-elle ?

#### Solution

Pour une loi exponentielle de taux $\lambda$, l’espérance vaut $1/\lambda$ et la variance $1/\lambda^2$. Ici le taux vaut $1$. Dans la somme $T_n$, les espérances s’ajoutent par linéarité. Les variances s’ajoutent également, cette fois parce que les délais sont indépendants :
$$\boxed{\bigl(\mathbb E(T_n),\operatorname{Var}(T_n)\bigr)=(n,n).}$$
Pour $n=0$, il s’agit bien de l’espérance et de la variance de la constante zéro.

### Q2
> [!INDICATION]
> **I.2 a)** Placer sur une droite les trois nombres $T_n$, $t$ et $n$ lorsque l’événement de gauche se réalise.

#### Solution

Si $T_n\le t$ avec $n>t$, la distance de $T_n$ à $n$ se calcule sans ambiguïté de signe : c’est $n-T_n$. Elle est donc au moins égale à $n-t$, d’où
$$\{T_n\le t\}\subseteq\{|T_n-n|\ge n-t\}.$$
Si l’on part de $T_n<t$, la distance est strictement supérieure à $n-t$. L’intérêt de l’inclusion est de faire apparaître l’écart à **l’espérance** calculée en Q1.

### Q3
> [!INDICATION]
> **I.2 b)** Appliquer l’inégalité de concentration avec le seuil trouvé en Q2. C’est $t$, et non $n-t$, qui reste fixé dans la limite.

#### Solution

Pour une variable $X$ de variance finie et un seuil $u>0$, l’inégalité de Bienaymé-Tchebychev majore $\mathbb P(|X-\mathbb E X|\ge u)$ par $\operatorname{Var}(X)/u^2$. Avec $X=T_n$ et $u=n-t>0$, Q2 donne
$$0\le\mathbb P(T_n\le t)\le\frac{n}{(n-t)^2}.$$
Le numérateur est d’ordre $n$ alors que le dénominateur est d’ordre $n^2$. Par encadrement,
$$\boxed{\lim_{n\to\infty}\mathbb P(T_n\le t)=0.}$$

### Q4
> [!INDICATION]
> **I.2 c)** Si la $(n+1)$-ième arrivée a déjà eu lieu à la date $t$, que sait-on de la $n$-ième ?

#### Solution

Notons $B_n=\{T_n\le t\}$. Comme $T_n<T_{n+1}$, on a $B_{n+1}\subseteq B_n$. L’événement $D_t=\bigcap_{n\ge1} B_n$ signifie que toutes les arrivées tiennent dans l’intervalle de temps $[0,t]$. Par continuité décroissante de la probabilité,
$$\mathbb P(D_t)=\lim_{n\to\infty}\mathbb P(B_n).$$
Cette limite est nulle d’après Q3. **Une infinité de sinistres avant une date fixée forme donc un événement négligeable.**

### Q5
> [!INDICATION]
> **I.3.** Décrire d’abord l’événement « exactement $k$ sinistres », pour $k\ge1$. Relire ensuite la convention particulière qui peut attribuer la valeur zéro à $N(t)$.

#### Solution

Si $k\ge1$, il y a exactement $k$ sinistres à la date $t$ lorsque le $k$-ième est survenu mais pas le suivant :
$$\{N(t)=k\}=\{T_k\le t\}\cap\{T_{k+1}>t\}.$$
Pour $k=0$, deux cas sont prévus par la définition : aucune arrivée, ou bien une infinité d’arrivées. Ainsi
$$\{N(t)=0\}=\{T_1>t\}\cup D_t.$$
Nous avons écrit toutes les fibres de cette application à valeurs entières comme des événements mesurables ; cela prouve sa mesurabilité. En prenant les probabilités, le second cas pour $k=0$ ne contribue pas, d’après Q4. Comme $T_1=A_1$ est exponentielle de taux $1$,
$$\boxed{\mathbb P(N(t)=0)=e^{-t}.}$$

> [!PIEGE]
> Une égalité de probabilités n’est pas nécessairement une égalité d’événements. La convention de l’énoncé impose de garder $D_t$ dans la description de la fibre de zéro.

### Q6
> [!INDICATION]
> **I.4 a)** Reconnaître une somme de temps d’attente indépendants de même loi exponentielle. Si la formule de densité hésite entre deux factorielles, repartir de $n=1$.

#### Solution

La somme de $n$ exponentielles indépendantes de taux $1$ suit la **loi gamma de forme $n$ et de taux $1$**, aussi appelée loi d’Erlang dans ce cas entier. Sa densité $p_n$ est nulle sur $]-\infty,0]$ et vaut, pour $s>0$,
$$p_n(s)=e^{-s}\frac{s^{n-1}}{(n-1)!}.$$
On peut retrouver la formule sans la mémoriser. Pour $n=1$, c’est bien la densité exponentielle. Si elle est vraie au rang $n$, la convolution avec la densité de $A_{n+1}$ donne, pour $s>0$,
$$\int_0^s e^{-u}\frac{u^{n-1}}{(n-1)!}e^{-(s-u)}\,du
=e^{-s}\frac{s^n}{n!}.$$
C’est la densité attendue au rang suivant.

### Q7
> [!INDICATION]
> **I.4 b)** L’identité annoncée contient une somme finie et une intégrale : chercher un développement de Taylor avec reste intégral.

> [!INDICATION]
> Dans le reste, inverser le sens du parcours de l’intervalle $[0,t]$. Quelle densité de Q6 apparaît ?

#### Solution

Le développement de $e^t$ en zéro à l’ordre $n$ est exact si l’on conserve le reste intégral. Multiplions-le par $e^{-t}$ :
$$1=e^{-t}\sum_{k=0}^n\frac{t^k}{k!}
+e^{-t}\int_0^t\frac{(t-u)^n}{n!}e^u\,du.$$
Posons $s=t-u$. Le facteur $e^{-t}e^u$ devient $e^{-s}$, et l’inversion des bornes compense le signe de $du=-ds$. Le reste est donc
$$\int_0^t e^{-s}\frac{s^n}{n!}\,ds=\mathbb P(T_{n+1}\le t).$$
Son complément à $1$ est la probabilité que la $(n+1)$-ième arrivée n’ait pas encore eu lieu. À l’événement négligeable $D_t$ près, c’est précisément $\{N(t)\le n\}$. On obtient
$$\boxed{\mathbb P(N(t)\le n)=e^{-t}\sum_{k=0}^n\frac{t^k}{k!}.}$$

> [!METHODE]
> Pour traduire « au plus $n$ arrivées », regarder **l’arrivée suivante**. Pour traduire « au moins $n$ arrivées », regarder la $n$-ième.

### Q8
> [!INDICATION]
> **I.4 c)** Pour une variable entière, comment passe-t-on de la fonction de répartition à la probabilité d’une valeur ?

#### Solution

Pour $n\ge1$, on soustrait à $\mathbb P(N(t)\le n)$ la probabilité $\mathbb P(N(t)\le n-1)$. Dans les deux sommes de Q7, tous les termes se compensent sauf le dernier. Au rang $0$, Q5 fournit directement la probabilité. Pour $t>0$, la loi complète est donc
$$\mathbb P(N(t)=n)=e^{-t}\frac{t^n}{n!}\qquad(n\ge0).$$
C’est la **loi de Poisson de paramètre $t$**. À la date zéro, aucune arrivée n’a eu lieu puisque $A_1>0$ : $N(0)=0$, cas dégénéré de cette famille de lois.

## Partie II — Étude de la probabilité d’être en déficit après le premier ou le second sinistre

Entre deux sinistres, le capital croît à vitesse $r>0$ ; c’est donc juste après une indemnisation qu’il risque de devenir négatif. Au $i$-ième sinistre, la **perte nette** est $L_i=C_i-rA_i$, pas seulement $C_i$. Notons $d=c+r$, $S_n=\sum_{i=1}^n L_i$ et $S_0=0$. L’identité à garder sous les yeux est $K(T_n)=a-S_n$.

### Q9
> [!INDICATION]
> **II.1 a)** Écrire la fonction de répartition avant de dériver. La multiplication par un nombre négatif inverse l’inégalité.

#### Solution

La variable $-rA_1$ est négative. Pour $x<0$, le seuil $-x/r$ est positif et
$$\mathbb P(-rA_1\le x)=\mathbb P(A_1\ge -x/r)=e^{x/r}.$$
Pour $x\ge0$, la fonction de répartition vaut $1$. En dérivant sur les deux intervalles ouverts, on trouve une densité :
$$\boxed{p_{-rA_1}(x)=\frac1r e^{x/r}\mathbf1_{\{x<0\}}.}$$
La valeur choisie en zéro ne change pas la loi.

### Q10
> [!INDICATION]
> **II.1 b)** Dans la convolution, prendre $u$ pour valeur du coût $C_1$. Écrire les deux conditions sur $u$ pour que le produit des densités ne soit pas nul.

#### Solution

Le coût a pour densité $u\mapsto c^{-1}e^{-u/c}$ sur la demi-droite positive. Pour obtenir $L_1=x$ à partir d’un coût $u$, le terme $-rA_1$ doit valoir $x-u$. Les contraintes sont $u>0$ et $x-u<0$ : la borne inférieure d’intégration est $\max(0,x)$, non pas $\min(0,x)$.

Les deux termes étant indépendants, on obtient par convolution
$$f(x)=\frac{e^{x/r}}{cr}\int_{\max(0,x)}^\infty e^{-u(1/c+1/r)}\,du.$$
Si $x<0$, l’intégration part de zéro. Si $x\ge0$, elle part de $x$ et le facteur $e^{x/r}$ se simplifie avec une partie de l’exponentielle à la borne. Finalement,
$$f(x)=
\begin{cases}
d^{-1}e^{x/r},&x<0,\\
d^{-1}e^{-x/c},&x\ge0.
\end{cases}$$
Les deux expressions valent $1/d$ à la limite en zéro : **cette version de la densité est continue sur $\mathbb R$**.

### Q11
> [!INDICATION]
> **II.1 c)** Pour un seuil positif, calculer directement la probabilité de dépassement évite de décomposer une intégrale en deux morceaux.

#### Solution

Pour $x<0$, on intègre $d^{-1}e^{u/r}$ de $-\infty$ à $x$. Pour $x\ge0$, on intègre $d^{-1}e^{-u/c}$ de $x$ à $+\infty$ : cette fois on obtient $1-F(x)$, et non $F(x)$. D’où
$$F(x)=
\begin{cases}
\dfrac r d e^{x/r},&x<0,\\
1-\dfrac c d e^{-x/c},&x\ge0.
\end{cases}$$
La perte $L_1$ met le capital en déficit si elle **dépasse** $a$. En notant $\overline F=1-F$, on trouve
$$\mathbb P(K(T_1)<0)=\overline F(a)=
\begin{cases}
1-\dfrac r d e^{a/r},&a<0,\\
\dfrac c d e^{-a/c},&a\ge0.
\end{cases}$$
En particulier, à capital initial nul, la probabilité d’être en déficit **après le premier sinistre** est $c/d$. Ce n’est pas encore la probabilité d’être un jour en déficit.

### Q12
> [!INDICATION]
> **II.2 a)** Dans la différence de deux valeurs de $g$, repérer la tranche de valeurs de $L_1$ qui vient d’être ajoutée.

> [!INDICATION]
> Sur cette tranche, encadrer le seuil aléatoire de $L_2$ par deux seuils déterministes avant d’utiliser l’indépendance.

#### Solution

Les variables $L_1$ et $L_2$ sont indépendantes car elles sont formées à partir de deux couples disjoints de la famille indépendante. Elles ont même fonction de répartition $F$. Par définition de $g$,
$$g(x+h)-g(x)=\mathbb P(x<L_1\le x+h,\ L_2\le a-L_1).$$
Sur $B=\{x<L_1\le x+h\}$, il suffit que $L_2\le a-x-h$ pour avoir $L_2\le a-L_1$. Inversement, $L_2\le a-L_1$ y impose $L_2\le a-x$. On intersecte avec $B$ et on prend les probabilités. Pour les deux événements qui encadrent celui du milieu, le seuil de $L_2$ est fixe : la probabilité se factorise. Il vient
$$\mathbb P(B)F(a-x-h)\le g(x+h)-g(x)\le\mathbb P(B)F(a-x),$$
avec $\mathbb P(B)=F(x+h)-F(x)$.

### Q13
> [!INDICATION]
> **II.2 b)** Former le taux d’accroissement à droite. Distinguer le facteur pour lequel il faut la dérivabilité de $F$ de celui pour lequel sa continuité suffit.

#### Solution

Après division par $h>0$, les deux bornes de Q12 contiennent $(F(x+h)-F(x))/h$. Comme $F$ est l’intégrale d’une densité continue $f$, ce quotient tend vers $f(x)$, même si $x=0$. Le second facteur de la borne inférieure tend vers $F(a-x)$ par continuité ; celui de la borne supérieure est déjà $F(a-x)$. Le théorème d’encadrement donne
$$\boxed{g'_+(x)=f(x)F(a-x).}$$
Pour la suite, l’énoncé autorise à utiliser la dérivée sur $\mathbb R$, de même expression. Cette dérivée est continue.

### Q14
> [!INDICATION]
> **II.3 a)** La seule condition qui varie avec l’entier est la borne inférieure de $L_1$. Déterminer le sens de variation des événements, pas celui des densités.

#### Solution

Soit $E=\{L_1\le a,\ L_1+L_2\le a\}$. En imposant en plus $L_1>-m$, on obtient un événement $E_m$ inclus dans $E$. Quand $m$ augmente, la contrainte s’assouplit. Toute valeur réelle de $L_1$ est supérieure à $-m$ pour un certain $m$, donc $\bigcup_m E_m=E$. La continuité croissante de la probabilité donne exactement
$$\mathbb P(L_1\le a,\ L_1+L_2\le a)
=\lim_{m\to\infty}\mathbb P(-m<L_1\le a,\ L_1+L_2\le a).$$

### Q15
> [!INDICATION]
> **II.3 b)** Reconnaître la probabilité tronquée comme la différence de deux valeurs de la fonction étudiée en Q13.

#### Solution

Dès que $-m<a$, on a $\mathbb P(E_m)=g(a)-g(-m)$ : dans les deux valeurs de $g$, la contrainte sur la somme est identique. Le théorème fondamental de l’analyse sur le segment $[-m,a]$ donne
$$\mathbb P(E_m)=\int_{-m}^a f(x)F(a-x)\,dx.$$
L’intégrale impropre obtenue lorsque $m$ tend vers l’infini existe, car l’intégrande est positif ou nul et majoré par la densité $f$. Avec Q14, cela donne
$$\boxed{\mathbb P(E)=\int_{-\infty}^a f(x)F(a-x)\,dx.}$$

> [!METHODE]
> Lire l’intégrande de gauche à droite : $f(x)\,dx$ décrit la première perte ; $F(a-x)$ est la probabilité que la seconde ne dépasse pas le capital restant. Les questions sur $g$ justifient précisément cette lecture.

### Q16
> [!INDICATION]
> **II.3 c)** Traduire « déficit au premier ou au second » en passant à l’événement complémentaire. Pour la seconde écriture, isoler le déficit immédiat.

#### Solution

Ne subir **aucun** déficit à ces deux rangs impose simultanément $a-L_1\ge0$ et $a-L_1-L_2\ge0$. On reconnaît l’événement $E$ étudié en Q15. La probabilité $p_{12}(a)$ d’être en déficit à l’un au moins de ces rangs vaut donc
$$\boxed{p_{12}(a)=1-\int_{-\infty}^a f(x)F(a-x)\,dx.}$$
La masse totale de $f$ se décompose en la masse à gauche de $a$, égale à $\int_{-\infty}^a f(x)\,dx$, et celle à droite, égale à $\overline F(a)$. En remplaçant $1$ par cette somme, on obtient
$$\boxed{p_{12}(a)=\overline F(a)+\int_{-\infty}^a f(x)\overline F(a-x)\,dx.}$$
Les deux termes comptent maintenant des cas disjoints : déficit immédiat, ou premier rang sans déficit suivi d’un déficit au second. Additionner les deux probabilités marginales de déficit aurait compté deux fois certaines trajectoires.

### Q17
> [!INDICATION]
> **II.4.** Dans la seconde intégrale de Q16, déterminer le signe de $a-x$. C’est pour l’autre facteur, $f(x)$, que la coupure en zéro est nécessaire.

#### Solution

Ici $a\ge0$. Pour tout $x\le a$, l’argument $a-x$ appartient à la branche positive de la queue, donc
$$\overline F(a-x)=\frac c d e^{-a/c}e^{x/c}.$$
En sortant le facteur indépendant de $x$, on trouve
$$p_{12}(a)=\frac c d e^{-a/c}\left(1+\int_{-\infty}^a f(x)e^{x/c}\,dx\right).$$
Sur la partie négative, le produit des exponentielles est $e^{(1/r+1/c)x}$ ; sur la partie positive, il vaut $1$. Les deux contributions sont donc
$$\begin{aligned}
\int_{-\infty}^0 f(x)e^{x/c}\,dx&=\frac{1}{d(1/r+1/c)}=\frac{cr}{d^2},\\
\int_0^a f(x)e^{x/c}\,dx&=\frac a d.
\end{aligned}$$
En revenant aux paramètres du sujet :
$$\boxed{p_{12}(a)=\frac{c}{c+r}\left(1+\frac{a}{c+r}+\frac{cr}{(c+r)^2}\right)e^{-a/c}.}$$
Un contrôle utile est le cas $a=0$ : l’intégrale de $0$ à $a$ disparaît, mais celle sur la demi-droite négative subsiste. Le risque sur deux sinistres est donc déjà strictement supérieur au risque sur un seul.

## Partie III — Étude de la probabilité d’être en déficit au cours du temps : deux premiers cas

On passe d’un horizon de deux sinistres à un horizon illimité. La probabilité $\Pi(a)$ concerne l’existence d’**au moins un** rang déficitaire, en incluant $n=0$. Pour $a<0$, la réponse est donc $1$ sans calcul. Pour $a\ge0$, il faut étudier les pertes cumulées.

### Q18
> [!INDICATION]
> **III.1.** Comparer deux capitaux initiaux en utilisant exactement les mêmes délais et les mêmes coûts de sinistres.

#### Solution

Fixons $a\le b$. Sur chaque trajectoire, après chaque sinistre,
$$K_b(T_n)-K_a(T_n)=b-a.$$
La trajectoire partie de $b$ est translatée vers le haut. Si elle descend sous zéro à un certain rang, celle partie de $a$ est sous zéro à ce même rang. Cette inclusion reste vraie après réunion sur tous les rangs, d’où $\Pi(b)\le\Pi(a)$. C’est la **décroissance au sens large** ; une décroissance stricte sur tout $\mathbb R$ serait d’ailleurs impossible puisque $\Pi$ vaut $1$ sur $]-\infty,0[$.

### Q19
> [!INDICATION]
> **III.2.** Comparer les horizons d’observation. Une trajectoire déjà déficitaire au second sinistre peut-elle échapper à l’événement de ruine sur l’horizon illimité ?

#### Solution

L’événement du premier déficit au sens de Q11, $\{K_a(T_1)<0\}$, est inclus dans la réunion des déficits aux deux premiers rangs. Celle-ci est incluse dans la réunion sur tous les rangs. Pour tout $a$, on dispose donc de la double minoration
$$\Pi(a)\ge \overline F(a)+\int_{-\infty}^a f(x)\overline F(a-x)\,dx\ge\overline F(a).$$
Pour $a\ge0$, elle se lit explicitement
$$\Pi(a)\ge\frac c d e^{-a/c}\left(1+\frac a d+\frac{cr}{d^2}\right)\ge\frac c d e^{-a/c}.$$
Pour $a<0$, la borne au premier sinistre serait $1-(r/d)e^{a/r}$, mais on sait davantage : le capital est déficitaire au rang zéro, donc $\Pi(a)=1$.

### Q20
> [!INDICATION]
> **III.3.** Une fois la première indemnité payée, quelle information du passé faut-il garder pour calculer le risque futur ?

#### Solution

Si $L_1>a$, le déficit est réalisé et aucune condition sur la suite n’est nécessaire. Ce cas a pour probabilité $\overline F(a)$. Sinon, si la première perte vaut $x\le a$, le capital restant est $a-x\ge0$. Les pertes à venir sont formées à partir de nouvelles variables indépendantes ; leur loi ne dépend ni de la première date ni du premier coût. Pour la suite du problème, tout se passe comme si l’on démarrait avec le capital $a-x$.

La probabilité de déficit dans cette seconde situation s’obtient donc en pondérant $\Pi(a-x)$ par la densité de la première perte. On retrouve l’équation, admise pour $a\ge0$ :
$$\boxed{\Pi(a)=\overline F(a)+\int_{-\infty}^a f(x)\Pi(a-x)\,dx.}$$

> [!METHODE]
> Comparer avec Q16 : après un premier sinistre non déficitaire, le risque au **seul rang suivant** était $\overline F(a-x)$. Sur **tous les rangs suivants**, c’est précisément cette fonction qui est remplacée par $\Pi(a-x)$.

### Q21
> [!INDICATION]
> **III.4 a)** Calculer le gain moyen sur un intervalle entre deux sinistres, en y incluant le paiement à la fin de l’intervalle.

#### Solution

Entre les rangs $i-1$ et $i$, le capital gagne $rA_i$ en primes et perd $C_i$ en indemnité. Le gain moyen sur ce pas est donc $r-c$. Après $n$ pas,
$$\boxed{\mathbb E(K_a(T_n))=a+n(r-c).}$$
Si $c>r$, l’espérance tend vers $-\infty$. Si $c=r$, elle reste égale à $a$. Si $c<r$, elle tend vers $+\infty$. Ce classement porte sur une moyenne : même quand elle tend vers $+\infty$, un déficit précoce reste possible, comme le montre Q11.

### Q22
> [!INDICATION]
> **III.4 b)** Le signe moins affecte la moyenne d’une perte, mais comment intervient-il lorsqu’on calcule une variance ?

#### Solution

Le terme $rA_i$ a pour variance $r^2$, car la variance est quadratique par changement d’échelle. Le terme $C_i$ a pour variance $c^2$, puisque c’est une exponentielle d’espérance $c$. Leurs fluctuations sont indépendantes, donc la différence a pour variance $r^2+c^2$, et non $r^2-c^2$. En sommant les $n$ pas indépendants et en tenant compte du fait que $a$ est une constante, on trouve
$$\boxed{\operatorname{Var}(K_a(T_n))=n(r^2+c^2).}$$

### Q23
> [!INDICATION]
> **III.5 a)** Quand la moyenne du capital est négative, traduire « rester au-dessus de zéro au rang $n$ » par un écart minimal à cette moyenne.

#### Solution

Notons $m_n=a+n(r-c)$. La condition $n>a/(c-r)$ garantit exactement que $m_n<0$. Si $K_a(T_n)\ge0$, ce capital se trouve à une distance d’au moins $-m_n$ de sa moyenne. Par Bienaymé-Tchebychev,
$$\mathbb P(K_a(T_n)\ge0)\le\frac{\operatorname{Var}(K_a(T_n))}{(-m_n)^2}.$$
Le complémentaire de l’événement de gauche est bien $\{K_a(T_n)<0\}$. En remplaçant la variance par la valeur de Q22 :
$$\boxed{\mathbb P(K_a(T_n)<0)\ge1-\frac{n(c^2+r^2)}{(a+nr-nc)^2}.}$$

### Q24
> [!INDICATION]
> **III.5 b)** Il n’est pas nécessaire que les événements de déficit aux différents rangs soient emboîtés. Comparer chacun d’eux avec un même événement.

#### Solution

Le terme d’erreur dans Q23 tend vers zéro : son numérateur croît linéairement et son dénominateur quadratiquement. Il en résulte que la probabilité de déficit au rang $n$ tend vers $1$. Or l’événement « au moins un déficit » contient celui du déficit au rang $n$, quel que soit $n$. Ainsi
$$\mathbb P(K_a(T_n)<0)\le\Pi(a)\le1,$$
puis $\boxed{\Pi(a)=1}$. L’argument ne suppose pas qu’une compagnie déficitaire au rang $n$ le soit encore au rang suivant.

### Q25
> [!INDICATION]
> **III.6 a)** Dans le cas $c=r$, standardiser la somme des gains par sinistre. Bien distinguer la variance d’un gain de son écart-type.

#### Solution

Les gains $-L_i=rA_i-C_i$ sont indépendants, de même loi, de moyenne nulle et de variance $\sigma^2=c^2+r^2=2r^2$. Le théorème central limite s’applique donc à leur somme :
$$\frac{K_a(T_n)-a}{\sigma\sqrt n}\ \xrightarrow{\ \mathcal L\ }\ \mathcal N(0,1).$$
L’événement $K_a(T_n)\le a+y\sqrt n$ correspond à un seuil fixe $y/\sigma$ pour la variable standardisée. Comme la fonction de répartition normale $\Phi$ est continue en tout point réel, on a
$$\boxed{\lim_{n\to\infty}\mathbb P(K_a(T_n)\le a+y\sqrt n)=\Phi\left(\frac{y}{r\sqrt2}\right).}$$

### Q26
> [!INDICATION]
> **III.6 b)** Pour comparer au seuil zéro, commencer par fixer le nombre $y>0$, puis seulement choisir le rang $n$.

#### Solution

Quand $n>(a/y)^2$, le seuil inférieur $a-y\sqrt n$ est strictement négatif. Le seuil supérieur $a+y\sqrt n$ est strictement positif. Ainsi, être au-dessous du seuil inférieur impose le déficit ; être en déficit impose d’être au-dessous du seuil supérieur. On obtient
$$\mathbb P(K_a(T_n)\le a-y\sqrt n)
\le\mathbb P(K_a(T_n)<0)
\le\mathbb P(K_a(T_n)\le a+y\sqrt n).$$
Pour $n\ge1$, le capital a une densité : c’est une constante moins une somme de variables indépendantes à densité. Il n’y a donc pas de masse aux seuils.

### Q27
> [!INDICATION]
> **III.6 c)** Les deux bornes de Q26 ont des limites pour $y$ fixé. Après le passage à la limite en $n$, quel paramètre peut-on encore faire varier ?

#### Solution

Notons $p_n=\mathbb P(K_a(T_n)<0)$. Pour chaque $y>0$, les résultats de Q25 donnent
$$\Phi(-y/\sigma)\le\liminf_{n\to\infty}p_n
\le\limsup_{n\to\infty}p_n\le\Phi(y/\sigma).$$
Lorsque $y$ décroît vers zéro, les deux bornes tendent vers $\Phi(0)=1/2$. Par conséquent,
$$\boxed{\lim_{n\to\infty}p_n=\tfrac12.}$$
Comme $\Pi(a)\ge p_n$ pour tout $n$, on a **$\Pi(a)\ge1/2$ pour chaque $a\ge0$**. C’est une minoration, pas l’affirmation que le risque total vaut $1/2$. On peut déjà rendre l’inégalité stricte : en Q20, tout capital restant $a-x$ est positif ou nul, donc $\Pi(a-x)\ge1/2$. Il vient $\Pi(a)\ge(1+\overline F(a))/2>1/2$.

**Complément, au-delà de la minoration demandée.** L’uniformité de la borne en le capital permet même de conclure à la ruine certaine dans le cas critique. Notons $H_n$ l’événement de survie jusqu’au rang $n$ inclus et $H_\infty$ la survie à tous les rangs. Sur $H_n$, quel que soit le capital restant, les accroissements futurs sont indépendants du passé et la probabilité de survie future est au plus $1/2$. Ainsi $\mathbb P(H_\infty)\le\mathbb P(H_n)/2$. Or $H_n$ décroît vers $H_\infty$, d’où $\mathbb P(H_\infty)=0$. C’est le redémarrage après le rang $n$, et non la seule valeur de la limite de $p_n$, qui justifie ce complément.

## Partie IV — Étude de la probabilité d’être en déficit au cours du temps : le dernier cas

Ici $r>c$ : la dérive du capital est favorable. La démonstration procède en trois temps. Une itération de l’équation de Q20 minore le risque. Une estimation exponentielle montre ensuite qu’il tend vers zéro. Enfin, cette condition à l’infini permet d’identifier la bonne solution de l’équation.

### Q28
> [!INDICATION]
> **IV.1 a)** Pour itérer une minoration, utiliser la positivité de l’intégrande. Sur quelle partie de l’intervalle $]-\infty,a]$ l’expression de $f(x)$ permet-elle une simplification des exponentielles ?

> [!INDICATION]
> Formuler l’hypothèse de récurrence pour **tout** capital positif ou nul, puisqu’il faudra l’utiliser en $a-x$.

#### Solution

Au rang zéro, la somme demandée vaut $1$ : il suffit de conserver le risque immédiat $\overline F(a)=(c/d)e^{-a/c}$. Supposons maintenant que, pour tout $u\ge0$,
$$\Pi(u)\ge\frac c d e^{-u/c}\sum_{k=0}^n\frac{u^k}{k!d^k}.$$
Dans l’équation de Q20, gardons le terme de déficit immédiat et l’intégrale sur $[0,a]$ seulement. Le morceau abandonné est positif ou nul. Dans le morceau gardé, $f(x)=e^{-x/c}/d$, et l’hypothèse appliquée à $u=a-x$ apporte le facteur $e^{-(a-x)/c}$. Leur produit exponentiel ne dépend plus de $x$. Il reste
$$\Pi(a)\ge\frac c d e^{-a/c}
\left(1+\sum_{k=0}^n\frac1{k!d^{k+1}}\int_0^a(a-x)^k\,dx\right).$$
L’intégration fait passer le monôme de degré $k$ au degré $k+1$ et change $k!$ en $(k+1)!$ au dénominateur. Avec le terme initial $1$, c’est exactement la somme jusqu’au rang $n+1$. Ainsi, pour tout $n\ge0$,
$$\boxed{\Pi(a)\ge\frac c d e^{-a/c}\sum_{k=0}^n\frac{a^k}{k!d^k}.}$$

### Q29
> [!INDICATION]
> **IV.1 b)** Fixer $a$ et reconnaître la série entière dont les sommes partielles apparaissent dans la minoration.

#### Solution

Le membre de gauche de Q28 ne dépend pas de $n$. Les sommes partielles à droite convergent vers $\exp(a/d)$. On peut donc prendre la limite dans l’inégalité :
$$\Pi(a)\ge\frac c d\exp\left(-\frac a c+\frac a d\right).$$
La différence des inverses vaut $1/c-1/d=r/(cd)$. La minoration est donc
$$\boxed{\Pi(a)\ge\frac{c}{c+r}\exp\left(-\frac{ar}{c(c+r)}\right).}$$
Il ne s’agit pas encore d’une formule exacte : à chaque itération, la contribution des premières pertes négatives a été écartée.

### Q30
> [!INDICATION]
> **IV.2 a)** Écrire l’exponentielle d’une différence comme un produit. Repérer lequel des deux facteurs impose une restriction sur $\lambda$.

#### Solution

Le facteur associé au délai est $e^{-\lambda rA_1}$, borné par $1$ lorsque $\lambda\ge0$. Son espérance est
$$\mathbb E(e^{-\lambda rA_1})=\int_0^\infty e^{-(1+r\lambda)t}\,dt=\frac1{1+r\lambda}.$$
Pour le coût, le signe est opposé :
$$\mathbb E(e^{\lambda C_1})=\frac1c\int_0^\infty e^{-(1/c-\lambda)t}\,dt.$$
L’intégrale converge pour $\lambda<1/c$ et vaut $1/(1-c\lambda)$. Sur le domaine demandé, l’indépendance permet de multiplier les deux espérances finies :
$$\boxed{\mathbb E(e^{\lambda L_1})=\frac1{(1+r\lambda)(1-c\lambda)}.}$$

### Q31
> [!INDICATION]
> **IV.2 b)** Comparer l’exponentielle de la perte cumulée avec les exponentielles des pertes élémentaires, avant de prendre l’espérance.

#### Solution

Les pertes $L_k=C_k-rA_k$ sont indépendantes d’un rang à l’autre. Il en est de même de leurs exponentielles. Comme $S_n=L_1+\cdots+L_n$, l’exponentielle transforme cette somme en un produit de $n$ facteurs. Tous ont l’espérance calculée en Q30 ; ainsi
$$\boxed{\mathbb E(e^{\lambda S_n})=\bigl((1+r\lambda)(1-c\lambda)\bigr)^{-n}.}$$
Cette puissance $n$ est la raison du choix d’une exponentielle : elle va permettre une sommation sur tous les rangs de sinistre.

### Q32
> [!INDICATION]
> **IV.3 a)** La perte $S_n$ n’est pas toujours positive. Appliquer Markov à une variable positive dont le dépassement traduit celui de $S_n$.

#### Solution

Pour $\lambda>0$, la fonction $s\mapsto e^{\lambda s}$ est strictement croissante. On a donc l’égalité d’événements
$$\{S_n>a\}=\{e^{\lambda S_n}>e^{\lambda a}\}.$$
La variable $e^{\lambda S_n}$ est positive et possède une espérance finie pour $\lambda<1/c$. Markov au seuil $e^{\lambda a}$ fournit
$$\boxed{\mathbb P(S_n>a)\le e^{-\lambda a}\mathbb E(e^{\lambda S_n}).}$$
Si $\lambda=0$, l’égalité d’événements ne s’applique pas, mais l’inégalité finale reste vraie : son membre de droite est $1$.

### Q33
> [!INDICATION]
> **IV.3 b)** Pour sommer sur $n$, il ne suffit pas que chaque espérance soit finie. Chercher quand la raison de la suite géométrique est strictement inférieure à $1$.

#### Solution

Posons $\rho=1/c-1/r$. Comme $r>c$, on a $0<\rho<1/c$. Sur $]0,\rho[$, le dénominateur qui apparaît en Q30 vérifie
$$\begin{aligned}
(1+r\lambda)(1-c\lambda)
&=1+(r-c)\lambda-cr\lambda^2\\
&=1+cr\lambda(\rho-\lambda)>1.
\end{aligned}$$
Notons ce dénominateur $D$. Puisque $D>1$, la série de terme général $D^{-n}$ converge et sa somme, à partir de $n=1$, vaut $1/(D-1)$. Or la probabilité d’une réunion est au plus la somme des probabilités, même si les événements ne sont pas indépendants. Q32 donne donc
$$\begin{aligned}
\mathbb P\left(\bigcup_{n\ge1}\{S_n>a\}\right)
&\le e^{-\lambda a}\sum_{n=1}^\infty D^{-n}\\
&=\frac{e^{-\lambda a}}{cr\lambda(\rho-\lambda)}.
\end{aligned}$$

> [!PIEGE]
> Les **accroissements** $L_n$ sont indépendants ; les **sommes cumulées** $S_n$ ne le sont pas. C’est la sous-additivité, et non une formule de produit, qui convient à la réunion.

### Q34
> [!INDICATION]
> **IV.4 i)** Pour $a\ge0$, traduire le déficit en termes de $S_n$, puis fixer une seule valeur admissible de $\lambda$.

#### Solution

Au rang zéro, le capital $a\ge0$ n’est pas déficitaire. Aux autres rangs, $K_a(T_n)=a-S_n$. Le risque $\Pi(a)$ est donc exactement la probabilité de la réunion majorée en Q33. Choisissons, par exemple, $\lambda=\rho/2$. Le dénominateur de la majoration devient une constante strictement positive, indépendante de $a$, alors que le numérateur tend vers zéro. On en déduit
$$\boxed{\lim_{a\to+\infty}\Pi(a)=0.}$$
Cette information sera une condition de sélection de la solution de l’équation intégrale.

### Q35
> [!INDICATION]
> **IV.4 ii)** La borne de Q33 a un facteur constant qui peut dépasser $1$. Utiliser une décroissance un peu plus rapide que celle visée.

#### Solution

Fixons $\lambda$ strictement entre $0$ et $\rho$. Il reste de la place pour choisir $\mu$ avec $\lambda<\mu<\rho$. Q33 appliquée à $\mu$, puis multipliée par $e^{\lambda a}$, donne
$$e^{\lambda a}\Pi(a)\le\frac1{cr\mu(\rho-\mu)}e^{-(\mu-\lambda)a}.$$
Le terme exponentiel à droite tend vers zéro puisque $\mu-\lambda>0$. Quel que soit le facteur constant, le produit est donc strictement inférieur à $1$ pour $a$ assez grand. On obtient bien $\boxed{\Pi(a)<e^{-\lambda a}}$ à partir d’un certain capital, qui peut dépendre de $\lambda$.

### Q36
> [!INDICATION]
> **IV.5 a)** Le théorème du maximum porte sur un segment. Comment utiliser la limite en $+\infty$ pour ramener la recherche du maximum à un segment ?

#### Solution

Si $|\psi|$ vaut zéro partout, tout point est un point de maximum. Sinon, choisissons un point $b$ tel que $|\psi(b)|>0$. La convergence de $\psi$ vers zéro permet de choisir $B>b$ tel que, pour $t\ge B$, on ait par exemple $|\psi(t)|<|\psi(b)|/2$.

Sur $[0,B]$, la fonction continue $|\psi|$ atteint un maximum, nécessairement supérieur ou égal à $|\psi(b)|$. Aucune valeur prise au-delà de $B$ ne peut le dépasser : **$|\psi|$ atteint bien son maximum sur toute la demi-droite**. La valeur absolue est importante ; par exemple, $t\mapsto-e^{-t}$ tend vers zéro sans atteindre elle-même son supremum.

### Q37
> [!INDICATION]
> **IV.5 b)** Soustraire les deux équations. Pour utiliser une inégalité stricte, se placer au point où la valeur absolue de la différence est maximale.

#### Solution

Soit $u=\Pi_1-\Pi_2$. Le terme de déficit immédiat disparaît par soustraction et l’on obtient
$$u(a)=\int_{-\infty}^a f(x)u(a-x)\,dx.$$
La fonction $u$ est continue et tend vers zéro. D’après Q36, il existe un point **fini** $b\ge0$ où $M=\max|u|$ est atteint. Comme $a-x\ge0$ dans l’intégrale, toutes les valeurs de $u$ qui interviennent sont bien majorées en module par $M$. Au point $b$ :
$$\begin{aligned}
M&\le\int_{-\infty}^b f(x)|u(b-x)|\,dx\\
&\le M F(b).
\end{aligned}$$
La densité $f$ conserve de la masse au-delà de tout $b$ fini : $\overline F(b)=(c/d)e^{-b/c}>0$. Si $M$ était strictement positif, on obtiendrait $1\le F(b)<1$. Donc $M=0$, ce qui donne **$\Pi_1=\Pi_2$ sur $\mathbb R_+$**.

> [!PIEGE]
> On ne peut pas remplacer $F(b)$ par un majorant uniforme strictement inférieur à $1$ : $F$ tend vers $1$. Le fait que le maximum soit **atteint** est décisif. La condition à l’infini l’est aussi : sans elle, la fonction constante $1$ résout également l’équation de Q20.

### Q38
> [!INDICATION]
> **IV.5 c)** Essayer une fonction exponentielle dans l’équation intégrale. À la frontière de l’intervalle trouvé en Q33, que vaut l’espérance exponentielle d’une perte ?

> [!INDICATION]
> Pour calculer l’intégrale tronquée en $a$, on peut partir de l’intégrale sur toute la droite et retrancher la queue. Sur cette queue, une seule branche de la densité intervient.

#### Solution

La valeur $\rho=1/c-1/r$ est particulière : elle est strictement inférieure à $1/c$, donc Q30 s’applique, mais $(1+r\rho)(1-c\rho)=1$. Autrement dit,
$$\int_{\mathbb R}f(x)e^{\rho x}\,dx=1.$$
Essayons $h(a)=k e^{-\rho a}$ et déterminons $k$. Dans l’intégrale de Q20, $h(a-x)$ fournit le facteur $e^{\rho x}$. Pour $a\ge0$, on a
$$\begin{aligned}
\int_{-\infty}^a f(x)e^{\rho x}\,dx
&=1-\frac1d\int_a^\infty e^{-(1/c-\rho)x}\,dx\\
&=1-\frac r d e^{-a/r}.
\end{aligned}$$
Le membre de droite de l’équation intégrale devient alors
$$\begin{aligned}
\overline F(a)+\int_{-\infty}^a f(x)h(a-x)\,dx
&=\frac c d e^{-a/c}+k e^{-\rho a}\left(1-\frac r d e^{-a/r}\right)\\
&=h(a)+\frac{c-kr}{d}e^{-a/c}.
\end{aligned}$$
Il suffit donc de choisir $k=c/r$. La fonction obtenue est continue et de limite nulle. La véritable probabilité $\Pi$ a ces deux propriétés, par l’hypothèse de III.3 et par Q34. L’unicité de Q37 transforme la vérification en une identification :
$$\boxed{\Pi(a)=\frac c r\exp\left[-a\left(\frac1c-\frac1r\right)\right]\qquad(a\ge0,\ c<r).}$$

**Contrôle aux bornes.** À $a=0$, le risque vaut $c/r$, compris strictement entre $0$ et $1$. À capital de plus en plus grand, il tend vers zéro. Il ne faut pas prolonger cette expression aux capitaux négatifs : ceux-ci sont déjà en déficit avant le premier sinistre.

## Bilan

- **Comptage et dates.** Pour trouver la répartition d’un compteur, traduire un seuil sur le nombre d’arrivées en un seuil sur une date. Le décalage d’un rang en Q7 explique le lien entre lois gamma et de Poisson.
- **Déficit à une date et ruine.** Le premier concerne le signe d’une variable ; la seconde concerne une réunion d’événements. La distinction est particulièrement nette dans le cas critique de Q27.
- **Rôle de la dérive.** Une moyenne négative d’ordre $n$ pour le capital domine des fluctuations d’ordre $\sqrt n$. Quand elle ne dérive plus, il faut regarder ces fluctuations à leur propre échelle.
- **Identification d’une probabilité inconnue.** Le dernier calcul ne consiste pas seulement à deviner une exponentielle. Il faut établir une condition à l’infini, démontrer l’unicité dans cette classe, puis vérifier la solution. Ces trois étapes sont réutilisables dans d’autres problèmes où l’expérience redémarre après un premier événement.
