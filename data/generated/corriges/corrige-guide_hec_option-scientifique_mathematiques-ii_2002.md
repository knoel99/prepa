# HEC Option scientifique — Mathématiques II 2002 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Pourquoi deux clients qui passent en moyenne des durées très différentes à la poste peuvent-ils néanmoins avoir la même probabilité d’être servis sans attendre ? La dernière question distingue deux quantités : une durée, qui dépend de l’échelle de temps, et une probabilité, qui dépend du rapport entre les taux d’arrivée et de service. Pour pouvoir les calculer, le sujet construit d’abord un outil d’identification de fonctions.

- **Partie I, Q1–Q6.** Définir la transformée de Laplace, calculer celle d’une exponentielle et établir deux règles : le décalage du paramètre et la transformation d’une dérivée.
- **Partie II, Q7–Q10.** Justifier la dérivation d’une intégrale impropre. La difficulté est d’obtenir une borne utilisable sur toute la demi-droite.
- **Partie III, Q11–Q20.** Faire apparaître dans une espérance les dérivées de la transformée. La loi des grands nombres, ici démontrée par une majoration de variance, permet alors de retrouver la valeur de la fonction en un point.
- **Partie IV, Q21–Q36.** Traduire une chronologie en événements, puis en relations intégrales. En régime permanent, ces relations se résolvent à l’aide des trois premières parties.

**Organisation possible des quatre heures.** Consacrer environ 50 minutes aux parties I et II, une heure à la partie III, puis 1 h 55 à la file en gardant un quart d’heure pour vérifier les indices et les formules finales. Les calculs de I.2 et III.1 ainsi que la chronologie de IV.1 sont de bons points d’entrée. En cas de blocage sur les tranches de IV.3, l’encadrement à obtenir suffit pour reprendre en IV.4.

## Partie I — Définition de l’application $L$

**Rappel.** Une intégrale impropre absolument convergente est convergente. Ici, appartenir à $E$ exige la continuité sur $\mathbb R_+=[0,+\infty[$ et la convergence absolue après multiplication par $e^{-pt}$ **pour tout** $p>0$.

### Q1
> [!INDICATION]
> **I.1.a)** Se placer dans l’espace vectoriel des fonctions continues. Quelle inégalité permet de contrôler une combinaison linéaire de deux intégrandes ?

#### Solution

La fonction nulle convient. Si $f,g\in E$ et $a,b\in\mathbb R$, la continuité de $af+bg$ est acquise. Fixons maintenant $p>0$. L’inégalité triangulaire donne
$$
e^{-pt}|af(t)+bg(t)|
\le |a|e^{-pt}|f(t)|+|b|e^{-pt}|g(t)|.
$$
Chacun des deux termes de droite a une intégrale finie. Cela prouve la convergence absolue exigée pour $af+bg$, et le raisonnement vaut pour tout $p>0$. **$E$ est donc un espace vectoriel réel.**

### Q2
> [!INDICATION]
> **I.1.b)** Dans l’intégrale de la valeur absolue, remplacer la fonction par une constante qui la majore en valeur absolue.

#### Solution

Si $|f|\le M$, le seul facteur à intégrer pour obtenir une borne est le poids exponentiel :
$$
\int_0^\infty e^{-pt}|f(t)|\,dt
\le M\int_0^\infty e^{-pt}\,dt
=\frac Mp.
$$
Pour chaque $p>0$, la borne est finie. **Une fonction continue bornée appartient donc à $E$.** La réciproque n’est pas nécessaire : par exemple, $t\mapsto t$ n’est pas bornée et son produit par $e^{-pt}$ est intégrable pour tout $p>0$.

### Q3
> [!INDICATION]
> **I.2.a)** Distinguer l’existence de la fonction $L(f)$ et la vérification de sa linéarité.

#### Solution

Pour $f\in E$ et pour chaque $p>0$, l’intégrale
$$
L(f)(p)=\int_0^\infty e^{-pt}f(t)\,dt
$$
existe et est réelle. On a donc bien une fonction de $]0,+\infty[$ dans $\mathbb R$. Pour deux fonctions de $E$, on peut développer l’intégrale de leur combinaison linéaire puisque toutes les intégrales en jeu convergent absolument. Il vient, point par point,
$$
\boxed{L(af+bg)(p)=aL(f)(p)+bL(g)(p).}
$$

### Q4
> [!INDICATION]
> **I.2.b)** Multiplier les deux exponentielles avant de chercher une primitive. Penser aussi au cas où $\lambda=0$.

#### Solution

La fonction $\varepsilon_\lambda(t)=e^{-\lambda t}$ est continue et bornée par $1$ pour $\lambda\ge0$ et $t\ge0$. Elle appartient donc à $E$. Le produit avec le poids est $e^{-(p+\lambda)t}$, dont l’intégrale sur la demi-droite vaut
$$
\boxed{L(\varepsilon_\lambda)(p)=\frac1{p+\lambda}.}
$$
En particulier, **la transformée de la fonction constante $1$ est $p\mapsto1/p$.** Les deux termes seront utiles pour reconnaître une fonction de répartition à la fin du problème.

### Q5
> [!INDICATION]
> **I.2.c)** Comparer l’intégrande au point $p$ à celui de $L(f)$ en un autre point. Faire d’abord cette comparaison avec les valeurs absolues.

#### Solution

La fonction $t\mapsto e^{-\lambda t}f(t)$ est continue. On a
$$
e^{-pt}|e^{-\lambda t}f(t)|=e^{-(p+\lambda)t}|f(t)|.
$$
Comme $p+\lambda>0$, le membre de droite est intégrable par définition de $E$. Le produit appartient donc à $E$. En ôtant les valeurs absolues et en intégrant, on trouve
$$
\boxed{L(\varepsilon_\lambda f)(p)=L(f)(p+\lambda).}
$$

> [!PIEGE]
> Le décalage est de signe **plus** dans l’argument de $L(f)$ : une décroissance exponentielle supplémentaire augmente le coefficient de $t$ dans le poids $e^{-pt}$.

### Q6
> [!INDICATION]
> **I.3)** Intégrer par parties sur un segment. Quelles hypothèses règlent, l’une le terme de bord, l’autre la convergence absolue de l’intégrale de la dérivée ?

#### Solution

Pour $T>0$, l’intégration par parties porte sur deux fonctions de classe $C^1$ :
$$
\int_0^T e^{-pt}H'(t)\,dt
=e^{-pT}H(T)-H(0)+p\int_0^T e^{-pt}H(t)\,dt.
$$
Comme $H$ est bornée, $e^{-pT}H(T)\to0$. Comme $H\in E$, l’intégrale de droite a une limite finie. Celle de gauche en a donc une aussi. Enfin, $H'\ge0$ par croissance de $H$ : cette convergence est bien absolue. Avec la continuité de $H'$, cela établit $H'\in E$, et l’on a
$$
\boxed{L(H')(p)=pL(H)(p)-H(0).}
$$

> [!METHODE]
> Conserver le terme au bord inférieur jusqu’au bout. La formule se simplifiera pour $G$ dans la partie IV parce que $G(0)=0$ ; rien n’autorise à supprimer par principe la valeur en zéro d’une fonction de répartition.

## Partie II — Dérivabilité de la fonction $L(f)$

La dérivée formelle du poids $e^{-xt}$ est $-te^{-xt}$. Il faut prouver que l’intégrale du quotient de différences tend vers l’intégrale de cette dérivée, même lorsque $f$ n’est pas bornée.

### Q7
> [!INDICATION]
> **II.1.a)** Factoriser $e^{-xt}$ dans la différence des deux poids. Quel est le reste de l’approximation affine de l’exponentielle ?
 
> [!INDICATION]
> Majorer la dérivée seconde de l’exponentielle sur le segment reliant $0$ à $-ht$, sans supposer $h$ positif.

#### Solution

Fixons $x>0$ et prenons $0<|h|<x/2$. La formule de Taylor appliquée à $v\mapsto e^v$ donne
$$
0\le e^{-ht}-1+ht\le \frac{h^2t^2}{2}e^{|h|t}.
$$
En effet, la dérivée seconde est positive et elle est majorée par $e^{|h|t}$ sur le segment considéré. Or la différence entre le quotient de différences et la dérivée attendue s’écrit
$$
\frac{e^{-(x+h)t}-e^{-xt}}h+te^{-xt}
=\frac{e^{-xt}}h\bigl(e^{-ht}-1+ht\bigr).
$$
Puisque $e^{-xt}e^{|h|t}\le e^{-xt/2}$, on obtient
$$
\boxed{\left|\frac{e^{-(x+h)t}-e^{-xt}}h+te^{-xt}\right|
\le \frac{|h|}{2}t^2e^{-xt/2}.}
$$
De même, le théorème des accroissements finis appliqué au poids lui-même majore le quotient de différences en valeur absolue par $te^{-xt/2}$.

### Q8
> [!INDICATION]
> **II.1.b)** Intégrer la majoration de Q7 sur $[0,T]$. Pour contrôler le résultat indépendamment de $T$, partager la décroissance exponentielle en deux facteurs.

#### Solution

L’inégalité triangulaire pour l’intégrale donne
$$
\left|\int_0^T
\left(\frac{e^{-(x+h)t}-e^{-xt}}h+te^{-xt}\right)f(t)\,dt\right|
\le\frac{|h|}{2}\int_0^T t^2e^{-xt/2}|f(t)|\,dt.
$$
Il n’est pas permis de remplacer $|f(t)|$ par une constante : on sait seulement que $f\in E$. En revanche, on peut écrire
$$
t^2e^{-xt/2}|f(t)|=
\bigl(t^2e^{-xt/4}\bigr)e^{-xt/4}|f(t)|.
$$
La parenthèse est bornée : elle est continue et tend vers zéro à l’infini. Le facteur restant est intégrable par l’hypothèse sur $f$ au paramètre $x/4$. Le membre de droite de la première inégalité est donc au plus $C_x|h|$, avec $C_x$ fini indépendant de $T$ et de $h$.

### Q9
> [!INDICATION]
> **II.1.c)** Faire tendre d’abord la borne d’intégration vers l’infini. Quelle propriété doit encore avoir le majorant pour conclure lorsque $h$ tend vers zéro ?

#### Solution

Pour tout entier $m\ge0$ et tout $p>0$, la fonction $t\mapsto t^me^{-pt/2}$ est bornée. La factorisation de Q8 permet donc d’intégrer $t^me^{-pt}|f(t)|$ : **la fonction $t\mapsto t^mf(t)$ appartient à $E$.**

En particulier, chaque intégrale figurant à gauche en Q8 converge lorsque $T\to\infty$. Après ce passage à la limite,
$$
\left|\frac{L(f)(x+h)-L(f)(x)}h+\int_0^\infty te^{-xt}f(t)\,dt\right|
\le C_x|h|.
$$
La borne tend vers zéro. C’est exactement la définition de la dérivabilité en $x$, avec
$$
\boxed{(L(f))'(x)=-\int_0^\infty te^{-xt}f(t)\,dt.}
$$

> [!METHODE]
> Pour dériver une intégrale impropre sans supposer l’échange acquis, estimer l’écart **après division par $h$**. Une majoration de cet écart par $|h|$ fois une fonction intégrable suffit.

### Q10
> [!INDICATION]
> **II.1.d)** Lire la dérivée obtenue comme la transformée d’une nouvelle fonction de $E$. Peut-on recommencer ?

#### Solution

À l’ordre zéro, on a la définition de $L(f)$. Supposons qu’à l’ordre $k$ la dérivée soit la transformée de $t\mapsto(-t)^kf(t)$. Cette fonction appartient à $E$ d’après Q9. Sa transformée est donc dérivable, et une nouvelle dérivation introduit dans l’intégrande un facteur $-t$. La récurrence donne, pour tout $x>0$,
$$
\boxed{(L(f))^{(k)}(x)=(-1)^k\int_0^\infty t^ke^{-xt}f(t)\,dt.}
$$
Toutes ces dérivées sont elles-mêmes dérivables, donc continues. Ainsi $L(f)$ est de classe $C^\infty$ sur $]0,+\infty[$.

## Partie III — Injectivité de l’application $L:f\mapsto L(f)$

On cherche à retrouver $f(x)$ pour un $x>0$ fixé. L’idée est de construire une variable qui se concentre près de $x$ et dont la densité ressemble à l’intégrande de Q10. Dans toute cette partie, $f$ est continue **et bornée** sur $\mathbb R_+$.

### Q11
> [!INDICATION]
> **III.1.a)** Reconnaître une somme d’exponentielles indépendantes de même paramètre. Pour retrouver sa densité sans mémoriser la constante, procéder par convolution.

#### Solution

La densité commune des $X_j$ vaut $x^{-1}e^{-u/x}$ pour $u>0$ et est nulle sur les réels négatifs. La somme $S_n$ a pour densité, sur $u>0$,
$$
\boxed{s_n(u)=\frac{u^{n-1}}{(n-1)!\,x^n}e^{-u/x}.}
$$
Vérifions le passage de $n$ à $n+1$. Les deux termes de $S_n+X_{n+1}$ sont indépendants et positifs. À $u>0$ fixé, la variable d’intégration $v$ parcourt donc $[0,u]$. Il vient
$$
\begin{aligned}
s_{n+1}(u)
&=\int_0^u \frac{v^{n-1}e^{-v/x}}{(n-1)!\,x^n}\,
                 \frac{e^{-(u-v)/x}}{x}\,dv\\
&=\frac{e^{-u/x}}{(n-1)!\,x^{n+1}}\int_0^u v^{n-1}\,dv\\
&=\frac{u^ne^{-u/x}}{n!\,x^{n+1}}.
\end{aligned}
$$
La formule étant vraie pour $n=1$, la récurrence est établie. La densité est nulle sur $u<0$ ; en $0$, on choisit sa limite à droite.

### Q12
> [!INDICATION]
> **III.1.b)** Commencer par la probabilité que la moyenne soit inférieure à $u$, puis dériver par rapport à $u$.

#### Solution

Notons $Y_n=S_n/n$. Pour tout $u$, $\mathbb P(Y_n\le u)=\mathbb P(S_n\le nu)$. Sur $u>0$, la dérivation de la fonction de répartition composée introduit le facteur $n$. On obtient
$$
\begin{aligned}
g_n(u)&=n s_n(nu)\\
&=\frac{(n/x)^n}{(n-1)!}u^{n-1}e^{-nu/x}.
\end{aligned}
$$
Cette densité est nulle pour $u<0$ et peut être prise continue à droite en zéro.

> [!PIEGE]
> Le facteur $n$ ne provient pas de la puissance $(nu)^{n-1}$ : il s’y **ajoute** lors du changement d’échelle. Il faut obtenir une puissance $n$ dans le coefficient, contre une puissance $n-1$ sur $u$.

### Q13
> [!INDICATION]
> **III.2.a)** Calculer l’espérance et la variance de la moyenne. Utiliser une inégalité qui borne une probabilité d’écart à la moyenne.

#### Solution

Une exponentielle de paramètre $1/x$ a pour espérance $x$ et pour variance $x^2$. Par linéarité de l’espérance, $\mathbb E(Y_n)=x$. Par indépendance,
$$
\operatorname{Var}(Y_n)=\frac{1}{n^2}\sum_{j=1}^n\operatorname{Var}(X_j)=\frac{x^2}{n}.
$$
Pour chaque $\alpha>0$, l’inégalité de Bienaymé-Tchebychev fournit donc
$$
\mathbb P(|Y_n-x|\ge\alpha)\le\frac{x^2}{n\alpha^2}.
$$
La probabilité d’être à l’extérieur du voisinage de rayon $\alpha$ tend vers zéro ; celle d’être à l’intérieur tend vers un. **La moyenne $Y_n$ converge en probabilité vers $x$.**

### Q14
> [!INDICATION]
> **III.2.b)** Choisir le rayon du voisinage de $x$ à partir de la précision souhaitée sur $f$. Raisonner ensuite par contraposition.

#### Solution

Soit $\varepsilon>0$. La continuité de $f$ au seul point $x$ permet de prendre $\alpha>0$ assez petit pour avoir
$$
|u-x|\le\alpha\quad\Longrightarrow\quad |f(u)-f(x)|<\varepsilon.
$$
On peut en effet prendre pour $\alpha$ la moitié d’un rayon fourni par la définition de la continuité. Pour que l’écart entre les images atteigne $\varepsilon$, il faut alors que $Y_n$ soit sorti du voisinage choisi. L’inclusion des événements donne, pour chaque $n$,
$$
\boxed{\mathbb P(|f(Y_n)-f(x)|\ge\varepsilon)\le\mathbb P(|Y_n-x|>\alpha).}
$$

### Q15
> [!INDICATION]
> **III.2.c)** Une fois $\varepsilon$ choisi, vérifier que le rayon utilisé en Q14 n’a pas à changer avec $n$.

#### Solution

Le réel $\alpha$ dépend de $x$, de $f$ et de $\varepsilon$, non de $n$. La borne $x^2/(n\alpha^2)$ tend donc vers zéro. Par comparaison,
$$
\boxed{\lim_{n\to\infty}\mathbb P\bigl(|f(S_n/n)-f(x)|>\varepsilon\bigr)=0.}
$$
Le même raisonnement vaut avec $\ge\varepsilon$. À ce stade, on a une convergence **en probabilité**, pas encore un résultat sur les espérances.

### Q16
> [!INDICATION]
> **III.3.a)** Sur l’événement où l’approximation est bonne, utiliser sa définition. Quelle borne reste disponible sur toutes les autres issues ?

#### Solution

Posons $D_n=|f(Y_n)-f(x)|$ et $A_n=\{D_n<\varepsilon\}$. Lorsque $A_n$ se réalise, l’écart est majoré par $\varepsilon$. Dans le cas contraire, la majoration $|f|\le M$ s’applique aussi bien à $f(Y_n)$ qu’à $f(x)$, d’où $D_n\le2M$. En réunissant les deux cas par des indicatrices,
$$
\boxed{D_n\le \varepsilon\mathbf 1_{A_n}+2M\mathbf 1_{A_n^c}.}
$$
Cette inégalité est vraie issue par issue ; on peut donc maintenant en prendre l’espérance.

### Q17
> [!INDICATION]
> **III.3.b)** L’espérance d’une indicatrice est la probabilité de l’événement. Faire tendre $n$ vers l’infini avant de faire décroître $\varepsilon$.

#### Solution

Toutes les variables de Q16 sont bornées, donc intégrables. On en déduit
$$
\mathbb E(D_n)\le \varepsilon\mathbb P(A_n)+2M\mathbb P(A_n^c)
\le \varepsilon+2M\mathbb P(A_n^c).
$$
Q14–Q15 entraînent que $\mathbb P(A_n^c)\to0$. La limite supérieure de $\mathbb E(D_n)$ est donc au plus $\varepsilon$. Cette conclusion vaut pour toute précision $\varepsilon>0$ ; comme $D_n\ge0$, elle impose $\mathbb E(D_n)\to0$. Enfin
$$
|\mathbb E(f(Y_n))-f(x)|\le\mathbb E(D_n).
$$
Ainsi
$$
\boxed{\mathbb E\bigl(f(S_n/n)\bigr)\longrightarrow f(x).}
$$

> [!METHODE]
> La continuité contrôle l’erreur près du point visé. La borne globale sur $f$ contrôle le coût des issues rares où l’on en est loin. C’est ce deuxième contrôle qui autorise ici le passage aux espérances.

### Q18
> [!INDICATION]
> **III.4.a)** Calculer l’espérance de Q17 par transfert avec la densité de Q12.

> [!INDICATION]
> Dans l’intégrale obtenue, repérer séparément la puissance de la variable d’intégration et le coefficient de cette variable dans l’exponentielle. Ils jouent deux rôles différents en Q10.

#### Solution

Puisque $|f|\le M$, l’intégrale de $|f|g_n$ est au plus $M$. Le transfert donne $\mathbb E(f(Y_n))=\int_0^\infty f(u)g_n(u)\,du$. Q17 devient
$$
f(x)=\lim_{n\to\infty}
\frac{(n/x)^n}{(n-1)!}\int_0^\infty u^{n-1}e^{-nu/x}f(u)\,du.
$$
Dans Q10, le facteur $u^{n-1}$ correspond à une dérivée d’ordre $n-1$, et le poids $e^{-nu/x}$ à une évaluation au point $p=n/x$. D’où la formule de reconstruction
$$
\boxed{f(x)=\lim_{n\to\infty}
\frac{(-1)^{n-1}}{(n-1)!}\left(\frac nx\right)^n
(L(f))^{(n-1)}\!\left(\frac nx\right).}
$$

> [!METHODE]
> Vérification sur $f=1$ : la dérivée d’ordre $n-1$ de $p\mapsto1/p$ est $(-1)^{n-1}(n-1)!/p^n$. La formule doit donc donner $1$ avant même le passage à la limite. Ce test contrôle le signe, la factorielle et la puissance.

### Q19
> [!INDICATION]
> **III.4.b)** Comparer les formules de reconstruction pour $f$ et $g$. Quel point de leur domaine n’est pas directement couvert ?

#### Solution

Si deux transformées sont égales sur $]0,+\infty[$, elles y ont les mêmes dérivées à tout ordre. Pour chaque $x>0$, les expressions dont on prend la limite en Q18 sont alors identiques pour $f$ et $g$. Il s’ensuit que $f(x)=g(x)$. La formule n’utilise pas $x=0$, mais les deux fonctions sont continues à droite en ce point ; l’égalité s’y prolonge. **On a bien l’injectivité sur les fonctions continues bornées de $\mathbb R_+$.**

### Q20
> [!INDICATION]
> **III.4.c)** Pour un $x$ fixé, regarder où se trouvent les points d’évaluation de Q18 lorsque $n$ grandit.

#### Solution

Supposons que l’égalité des transformées ne soit connue que sur $]a,+\infty[$. Sur cet intervalle ouvert, elles ont encore toutes leurs dérivées égales. Fixons $x>0$. Dès que $n>ax$, le point $n/x$ appartient à cet intervalle. Les deux suites de Q18 peuvent donc différer par leurs premiers termes, mais elles sont égales à partir d’un certain rang : elles ont la même limite. Il en résulte $f(x)=g(x)$, puis aussi $f(0)=g(0)$ par continuité.

**Une égalité des transformées sur une demi-droite finale suffit.** Cette précision servira en IV.8 : on n’y obtiendra d’abord la transformée cherchée que pour les paramètres supérieurs à $\lambda$.

## Partie IV — Étude du régime permanent d’une file d’attente

On change de contexte : $S_n$ désigne maintenant le **service** du client $n$, et non la somme de la partie III. L’interarrivée $A_n=T_n-T_{n-1}$ est exponentielle de taux $\lambda$, le service est exponentiel de taux $\mu$, avec $\lambda<\mu$. L’attente $U_n$ a pour fonction de répartition $F_n$ ; la présence totale $W_n=U_n+S_n$ a pour fonction de répartition $G_n$.

### Q21
> [!INDICATION]
> **IV.1)** Placer sur un même axe la date de départ du client précédent et la date d’arrivée du nouveau client.

#### Solution

Le client $n-1$ entre à $T_{n-1}$ et reste $W_{n-1}$ unités de temps : il part à $T_{n-1}+W_{n-1}$. Si le client $n$ arrive après ce départ ou au même instant, il n’attend pas. S’il arrive avant, son attente est exactement la différence entre la date de départ et sa date d’arrivée ; aucun client ultérieur ne peut le dépasser.

En retranchant $T_n$ à la date de départ, il reste $W_{n-1}-A_n$. Ainsi
$$
\boxed{U_n=(W_{n-1}-A_n)^+,\qquad v^+=\max(0,v).}
$$

> [!PIEGE]
> Le temps à comparer à $A_n$ est $W_{n-1}$, non $S_{n-1}$. Si le client précédent a lui-même attendu, cette attente retarde aussi son départ.

### Q22
> [!INDICATION]
> **IV.2)** Lister les variables nécessaires pour connaître le départ du client $n-1$. L’interarrivée suivante est-elle déjà utilisée ?

#### Solution

Dans la file commencée à vide, le premier client n’a pas de prédécesseur : $W_1=S_1$. Pour passer de $W_{j-1}$ à $W_j$, Q21 fait intervenir seulement $A_j$, puis l’on ajoute $S_j$. Ainsi $W_{n-1}$ est une fonction des arrivées et des services jusqu’au rang $n-1$. La famille de toutes les interarrivées et de tous les services étant indépendante, cette fonction du passé est indépendante de $A_n$.

Le même argument vaut si l’on représente un passé de la file indépendant des entrées futures. **C’est la séparation entre passé et nouvelle interarrivée qui donne l’indépendance, non la forme exponentielle des lois.**

### Q23
> [!INDICATION]
> **IV.3.a)** Sur une tranche de largeur $h$ pour $A_n$, remplacer $A_n$ par l’extrémité qui rend la condition d’attente la moins restrictive.

> [!INDICATION]
> Pour passer d’une valeur de la fonction de répartition à une intégrale qui la majore, regarder la tranche immédiatement à droite.

#### Solution

Fixons $z\ge0$ et posons $B=\{U_n\le z\}$. Grâce à $z\ge0$, Q21 se traduit exactement par $B=\{W_{n-1}\le z+A_n\}$. Pour $k\ge0$, posons
$$
I_k=\{kh\le A_n<(k+1)h\}.
$$
La probabilité de cette tranche exponentielle est $p_k=e^{-\lambda kh}(1-e^{-\lambda h})$. Sur $B\cap I_k$, on a nécessairement $W_{n-1}\le z+(k+1)h$. Par Q22,
$$
\mathbb P(B\cap I_k)\le p_kG_{n-1}(z+(k+1)h).
$$
Pour suivre le décalage d’une tranche, introduisons
$$
J_z(a,b)=\int_a^b\lambda e^{-\lambda s}G_{n-1}(z+s)\,ds.
$$
Sur $[(k+1)h,(k+2)h]$, la croissance de $G_{n-1}$ montre que sa valeur dans l’intégrale est au moins $G_{n-1}(z+(k+1)h)$. La masse du poids exponentiel sur cet intervalle est $p_{k+1}$. Par conséquent,
$$
J_z((k+1)h,(k+2)h)\ge p_{k+1}G_{n-1}(z+(k+1)h).
$$
Or $p_k=e^{\lambda h}p_{k+1}$. On a donc la majoration annoncée :
$$
\boxed{\mathbb P(B\cap I_k)\le e^{\lambda h}J_z((k+1)h,(k+2)h).}
$$

### Q24
> [!INDICATION]
> **IV.3.b)** Chercher cette fois une condition suffisante sur $W_{n-1}$. Utiliser la tranche de gauche, ce qui explique la restriction sur $k$.

#### Solution

Si $W_{n-1}\le z+kh$ et si $I_k$ se réalise, alors $W_{n-1}\le z+A_n$. Ceci prouve, toujours grâce à l’indépendance,
$$
\mathbb P(B\cap I_k)\ge p_kG_{n-1}(z+kh).
$$
Pour $k\ge1$, la tranche $[(k-1)h,kh]$ appartient à $\mathbb R_+$. La valeur de $G_{n-1}(z+s)$ n’y dépasse pas $G_{n-1}(z+kh)$, d’où
$$
J_z((k-1)h,kh)\le p_{k-1}G_{n-1}(z+kh).
$$
On a maintenant $p_k=e^{-\lambda h}p_{k-1}$. En rapprochant les deux inégalités,
$$
\boxed{\mathbb P(B\cap I_k)\ge e^{-\lambda h}J_z((k-1)h,kh).}
$$

### Q25
> [!INDICATION]
> **IV.3.c)** Écrire la probabilité de $B$ comme une somme sur les tranches. Noter où commencent les intervalles d’intégration pour chacune des deux bornes.

#### Solution

Les événements $I_k$, à partir de $k=0$, forment une partition puisque l’interarrivée est positive. Ainsi $F_n(z)=\sum_{k\ge0}\mathbb P(B\cap I_k)$. Pour la borne supérieure, Q23 permet de sommer à partir de $k=0$ : la première tranche d’intégration commence en $h$. Pour la borne inférieure, on peut omettre le terme $k=0$ car il est positif ou nul. La première tranche d’intégration de Q24, correspondant à $k=1$, commence alors en $0$. On trouve
$$
\boxed{
e^{-\lambda h}\int_0^\infty\lambda e^{-\lambda s}G_{n-1}(z+s)\,ds
\le F_n(z)\le
e^{\lambda h}\int_h^\infty\lambda e^{-\lambda s}G_{n-1}(z+s)\,ds.}
$$

### Q26
> [!INDICATION]
> **IV.4)** Pour comparer les deux intégrales lorsque $h$ décroît, il suffit de majorer la contribution de $[0,h]$.

#### Solution

L’intégrande est positif et ne dépasse pas la densité de $A_n$, car $G_{n-1}\le1$. Il est donc intégrable sur la demi-droite. De plus,
$$
0\le J_z(0,h)\le \int_0^h\lambda e^{-\lambda s}\,ds=1-e^{-\lambda h}.
$$
Cette quantité tend vers zéro, et les facteurs extérieurs de Q25 tendent vers un. Le théorème d’encadrement donne
$$
\boxed{F_n(z)=\int_0^\infty\lambda e^{-\lambda s}G_{n-1}(z+s)\,ds.}
$$
L’interprétation est directe : pour une interarrivée de durée $s$, le client attend au plus $z$ si son prédécesseur reste au plus $z+s$ après sa propre arrivée.

Pour le service, on utilise au contraire une **somme**. L’attente du client $n$ est déterminée avant son service, donc indépendante de $S_n$. En intégrant sur les durées de service $s\le z$, on obtient
$$
G_n(z)=\int_0^z\mu e^{-\mu s}F_n(z-s)\,ds.
$$
L’indice dans cette formule est celui de l’attente du **même** client. Dès la question suivante, on n’utilise que sa version stationnaire.

### Q27
> [!INDICATION]
> **IV.5.a)** En régime permanent, supprimer les indices dans la première intégrale de Q26. Faire du temps qui figure dans $G$ la nouvelle variable d’intégration.

#### Solution

L’hypothèse de régime permanent signifie que les fonctions de répartition ne changent plus avec le rang du client : on les note $F$ et $G$. Il ne s’agit pas de prouver ici la convergence depuis une file vide. Dans la relation pour $F$, le changement de variable $t=z+s$ donne
$$
F(z)=\lambda e^{\lambda z}\int_z^\infty e^{-\lambda t}G(t)\,dt.
$$
On sépare l’intégrale de queue en une intégrale totale et une intégrale sur un segment :
$$
\boxed{F(z)=\lambda e^{\lambda z}
\left(\int_0^\infty e^{-\lambda t}G(t)\,dt-
      \int_0^z e^{-\lambda t}G(t)\,dt\right).}
$$
Les deux intégrales sont bien définies puisque $0\le G\le1$.

### Q28
> [!INDICATION]
> **IV.5.b)** Évaluer l’identité précédente en zéro. Quelle quantité indépendante de $z$ peut-on ainsi éliminer ?

#### Solution

Au point $z=0$, l’intégrale sur le segment est nulle et le facteur exponentiel vaut $1$. Par conséquent,
$$
F(0)=\lambda\int_0^\infty e^{-\lambda t}G(t)\,dt.
$$
On multiplie la formule de Q27 par $e^{-\lambda z}$ et l’on substitue cette valeur à l’intégrale totale multipliée par $\lambda$ :
$$
\boxed{e^{-\lambda z}F(z)=F(0)-\lambda\int_0^z e^{-\lambda t}G(t)\,dt.}
$$
Le réel $F(0)$ n’est pas encore connu. Comme l’attente est positive ou nulle, il représente déjà une probabilité concrète : celle de trouver le guichet libre.

### Q29
> [!INDICATION]
> **IV.6.a)** Pour employer I.3, vérifier séparément la régularité, la croissance et la borne de la primitive introduite en IV.5.

#### Solution

Posons
$$
H(z)=\int_0^z e^{-\lambda t}G(t)\,dt.
$$
L’intégrande est continu sur $\mathbb R_+$, donc $H$ est de classe $C^1$ avec $H'(z)=e^{-\lambda z}G(z)$. L’intégrande est positif ou nul, donc $H$ est croissante. Enfin, $G\le1$ donne
$$
0\le H(z)\le \int_0^\infty e^{-\lambda t}\,dt=\frac1\lambda.
$$
Toutes les hypothèses de Q6 sont vérifiées, et le terme initial est nul. Par la règle de dérivation puis par la règle de décalage,
$$
\begin{aligned}
pL(H)(p)&=L(H')(p)\\
&=L(G)(p+\lambda).
\end{aligned}
$$

### Q30
> [!INDICATION]
> **IV.6.b)** Transformer l’égalité de Q28 au point $q>0$. Ne changer le nom du paramètre décalé qu’à la fin.

#### Solution

La transformée du membre de gauche de Q28 au point $q$ vaut $L(F)(q+\lambda)$. À droite, $F(0)$ est une constante et l’intégrale est $H$. On trouve
$$
L(F)(q+\lambda)=\frac{F(0)}q-\lambda L(H)(q).
$$
Par Q29, on peut remplacer $L(H)(q)$ par $L(G)(q+\lambda)/q$. Les deux transformées sont maintenant évaluées au même point. Posons $p=q+\lambda$ :
$$
\boxed{(p-\lambda)L(F)(p)=F(0)-\lambda L(G)(p)\qquad(p>\lambda).}
$$
La forme demandée s’obtient en divisant par $p-\lambda$.

> [!PIEGE]
> Les transformées existent pour tout $p>0$, mais le calcul que l’on vient de faire exige $q=p-\lambda>0$. Ce n’est pas une raison pour étendre d’office l’identité aux paramètres plus petits.

### Q31
> [!INDICATION]
> **IV.7)** Dans l’intégrale de service, un changement de variable permet d’éviter de dériver $F$. Repérer ensuite la valeur de $G$ en zéro avant d’appliquer I.3.

#### Solution

On part de la relation de service en régime permanent et on pose $t=z-s$ :
$$
\begin{aligned}
G(z)&=\int_0^z\mu e^{-\mu s}F(z-s)\,ds\\
&=\mu e^{-\mu z}\int_0^z e^{\mu t}F(t)\,dt.
\end{aligned}
$$
Sous cette forme, il suffit de dériver un produit et une primitive à intégrande continu. Ainsi $G$ est de classe $C^1$ sur $\mathbb R_+$, avec dérivée à droite en $0$, et
$$
\boxed{G'(z)=-\mu G(z)+\mu F(z).}
$$
De plus, $G$ est une fonction de répartition, donc croissante et bornée ; la formule intégrale donne $G(0)=0$. L’application de Q6 à $G$ fournit
$$
pL(G)(p)=-\mu L(G)(p)+\mu L(F)(p).
$$
On en tire la seconde relation algébrique :
$$
\boxed{L(G)(p)=\frac{\mu}{p+\mu}L(F)(p)\qquad(p>0).}
$$

### Q32
> [!INDICATION]
> **IV.8.a)** Éliminer $L(G)$ entre les deux relations obtenues. Pour préparer l’identification, décomposer le résultat en fractions dont les transformées inverses sont connues.

#### Solution

On travaille dans le domaine commun $p>\lambda$. En portant Q31 dans Q30, on trouve
$$
\left(p-\lambda+\frac{\lambda\mu}{p+\mu}\right)L(F)(p)=F(0).
$$
Au numérateur, $(p-\lambda)(p+\mu)+\lambda\mu=p(p+\mu-\lambda)$. Posons $\delta=\mu-\lambda$, strictement positif par l’hypothèse sur les durées moyennes. Alors
$$
L(F)(p)=F(0)\frac{p+\mu}{p(p+\delta)}.
$$
Pour décomposer la fraction, écrivons $p+\mu=A(p+\delta)+Bp$. Le terme constant donne $A=\mu/\delta$ ; le coefficient de $p$ donne $B=1-A=-\lambda/\delta$. D’où
$$
\boxed{L(F)(p)=\frac{F(0)}{\delta}
\left(\frac{\mu}{p}-\frac{\lambda}{p+\delta}\right).}
$$

### Q33
> [!INDICATION]
> **IV.8.b)** Construire une fonction à partir de I.2.b. Identifier précisément le résultat d’unicité qui permet d’affirmer qu’il s’agit de $F$.

#### Solution

Le terme $1/p$ est associé à la constante $1$ ; le terme $1/(p+\delta)$ est associé à $z\mapsto e^{-\delta z}$. Posons donc sur $\mathbb R_+$
$$
K(z)=\frac{F(0)}{\delta}\bigl(\mu-\lambda e^{-\delta z}\bigr).
$$
Cette fonction est continue et bornée, et Q32 dit exactement que $L(K)(p)=L(F)(p)$ pour $p>\lambda$. La fonction $F$ est bornée et sa restriction à $\mathbb R_+$ est continue. On peut donc appliquer **III.4.c**, qui ne requiert l’égalité des transformées que sur une demi-droite finale. Ainsi
$$
\boxed{F(z)=\frac{F(0)}{\delta}\bigl(\mu-\lambda e^{-\delta z}\bigr)\qquad(z\ge0).}
$$

### Q34
> [!INDICATION]
> **IV.8.c)** La relation de Q33 contient encore un facteur inconnu. Quelle normalisation doit satisfaire une fonction de répartition à l’infini ?

#### Solution

L’attente $U$ est une variable aléatoire réelle. Les événements $\{U\le m\}$, pour $m$ entier croissant, ont pour réunion tout l’espace. Par continuité croissante de la probabilité, $F(z)\to1$ en $+\infty$. Par ailleurs, $e^{-\delta z}\to0$. La limite de Q33 impose donc
$$
F(0)=\frac{\delta}{\mu}=1-\frac{\lambda}{\mu}.
$$
On en déduit la fonction de répartition complète de l’attente :
$$
F(z)=
\begin{cases}
0,&z<0,\\
1-\dfrac{\lambda}{\mu}e^{-(\mu-\lambda)z},&z\ge0.
\end{cases}
$$

> [!PIEGE]
> Cette loi **n’est pas** une loi exponentielle. Sa fonction de répartition saute en zéro : le client est servi sans attendre avec probabilité $1-\lambda/\mu$. La continuité de $F$ sur la demi-droite fermée $\mathbb R_+$ n’exclut pas ce saut par rapport aux valeurs négatives.

### Q35
> [!INDICATION]
> **IV.9.a)** Passer de la transformée de l’attente à celle de la présence totale au moyen de IV.7. Comparer la fonction obtenue à une fonction de répartition, pas à une densité.

#### Solution

Avec $F(0)=\delta/\mu$, Q32 et Q31 donnent, pour $p>\lambda$,
$$
\begin{aligned}
L(G)(p)
&=\frac{\mu}{p+\mu}\frac{\delta}{\mu}\frac{p+\mu}{p(p+\delta)}\\
&=\frac1p-\frac1{p+\delta}.
\end{aligned}
$$
Le membre de droite est la transformée de $z\mapsto1-e^{-\delta z}$ sur $\mathbb R_+$. Les fonctions à identifier sont continues et bornées ; Q20 donne $G(z)=1-e^{-\delta z}$ pour $z\ge0$. Comme $W$ est positive ou nulle, $G$ est nulle sur les réels négatifs. Ainsi
$$
\boxed{W\sim\mathcal E(\mu-\lambda).}
$$
Contrairement à l’attente, la présence totale ne peut être nulle avec une probabilité positive : même un client qui n’attend pas doit être servi.

### Q36
> [!INDICATION]
> **IV.9.b)** Traduire les changements de rythme en paramètres de lois exponentielles. Examiner séparément la quantité qui fixe la durée moyenne et celle qui fixe la probabilité d’attente nulle.

#### Solution

Des arrivées deux fois plus fréquentes correspondent au taux $2\lambda$. Un service deux fois plus rapide divise par deux la durée moyenne de service et porte son taux à $2\mu$. La stabilité est conservée. La différence des taux vaut désormais $2(\mu-\lambda)$ ; par la loi trouvée en Q35,
$$
\boxed{\mathbb E(W_{\mathrm{nouveau}})=\frac1{2(\mu-\lambda)}
=\frac12\,\mathbb E(W_{\mathrm{ancien}}).}
$$
Pour la probabilité de service immédiat, c’est le rapport des taux qui intervient :
$$
\boxed{\mathbb P(U_{\mathrm{nouveau}}=0)=1-\frac{2\lambda}{2\mu}
=1-\frac{\lambda}{\mu}.}
$$
Les deux mécanismes fonctionnent deux fois plus vite. Le temps moyen est divisé par deux, mais la proportion de clients trouvant le guichet libre ne change pas.

## Bilan

- **Dériver une transformée.** Une dérivation en son paramètre introduit le facteur $-t$ dans l’intégrande. La justification repose ici sur une majoration du reste et sur la possibilité de réserver une partie du poids exponentiel pour absorber une puissance de $t$.
- **Identifier une fonction.** Une densité dont la masse se concentre près de $x$ permet de retrouver $f(x)$ par des moyennes. Ici, ces moyennes sont calculables à partir des dérivées de $L(f)$. C’est pourquoi la transformée, même connue seulement pour les grands paramètres, détermine $f$.
- **Écrire une récurrence d’attente.** Comparer deux dates avant de faire des probabilités. La partie positive en IV.1 explique l’atome en zéro de l’attente ; l’addition du service explique pourquoi la durée totale n’a pas cet atome.
- **Contrôler la réponse.** Lorsque $\lambda$ se rapproche de $\mu$ par valeurs inférieures, le temps moyen de présence augmente sans borne et la probabilité de service immédiat tend vers zéro. Ces deux vérifications permettent notamment de détecter une inversion des taux.
