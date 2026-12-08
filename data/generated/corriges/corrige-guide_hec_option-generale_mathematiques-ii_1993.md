# HEC Option générale — Mathématiques II 1993 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Une boule porte le numéro $i$ : quelle est la probabilité qu'elle sorte précisément au rang $i$ ? Cette première question a la même réponse avec et sans remise. Ce qui distingue les deux expériences, c'est l'effet d'une coïncidence sur la possibilité d'en observer une autre.

| Partie | Question étudiée | Outil principal |
|---|---|---|
| I | Comment faire apparaître $e^{-1}$ dans deux calculs différents ? | Logarithme, intégration par parties et contrôle du reste |
| II | Combien de rangs sont corrects avec remise ? | Indicatrices indépendantes et loi binomiale |
| III | Combien de permutations ont exactement $k$ points fixes ? | Choix d'un sous-ensemble, dérangements, récurrence |
| IV | Que deviennent la variance et la loi sans remise ? | Covariances et dénombrement équiprobable |
| V | Comment calculer toute la loi pour un $N$ donné ? | Récurrence à deux termes et calcul des effectifs |

**Organisation des quatre heures.** Les espérances de II.1 et IV.1.a, ainsi que les premiers dénombrements de III, sont accessibles indépendamment de la somme double de III.2.c. Pour celle-ci, mieux vaut écrire les bornes des deux indices au brouillon avant de les regrouper. En fin d'épreuve, réserver un contrôle à l'algorithme : le premier terme de la liste ne désigne plus la même probabilité après le changement d'indice de V.2.

## Partie I

Les deux résultats de cette partie serviront à des endroits distincts. La limite d'une puissance intervient dans le modèle avec remise ; la limite d'une somme alternée intervient dans le dénombrement des permutations.

### Q1
> [!INDICATION]
> Chercher la fonction dont le quotient proposé est un taux d'accroissement en zéro. Tenir compte de la dérivée de son argument.

#### Solution

**1. a)** Posons $f(x)=\ln(1-x)$ au voisinage de $0$. Comme $f(0)=0$, le quotient $\ln(1-x)/x$ est celui qui définit la dérivée de $f$ en $0$. Or $f'(x)=-1/(1-x)$. La limite à droite est donc

$$\boxed{\lim_{x\to0^+}\frac{\ln(1-x)}{x}=-1.}$$

### Q2
> [!INDICATION]
> Quand la base d'une puissance tend vers $1$ et que son exposant grandit, passer au logarithme avant de prendre la limite.

#### Solution

**1. b)** À partir de $n=2$, la base $1-1/n$ est strictement positive. Le logarithme de la puissance est

$$n\ln(1-1/n)=\frac{\ln(1-1/n)}{1/n}.$$

C'est le quotient de la question précédente évalué en $x=1/n$, qui tend vers $0$ par valeurs positives. Ce logarithme tend vers $-1$. En reprenant l'exponentielle,

$$\boxed{\left(1-\frac1n\right)^n\longrightarrow e^{-1}.}$$

**Complément utile pour la partie II.** Si $h$ est un entier fixé, ajouter $h$ à l'exposant revient à multiplier par $(1-1/n)^h$, de limite $1$. La limite de la puissance ne change donc pas.

### Q3
> [!INDICATION]
> Isoler l'intégrale et examiner d'abord le rang zéro.

> [!INDICATION]
> Pour passer d'un rang au précédent, dériver le facteur polynomial et prendre une primitive du facteur exponentiel. Surveiller le terme à la borne inférieure.

#### Solution

**2. a)** Notons $R_n$ l'intégrale positive

$$R_n=\frac1{n!}\int_0^1(1-u)^n e^{-u}\,du.$$

Au rang zéro, on intègre simplement $e^{-u}$ : on trouve $R_0=1-e^{-1}$. Pour $n\ge1$, la dérivée de $(1-u)^n/n!$ est $-(1-u)^{n-1}/(n-1)!$. Une primitive de $e^{-u}$ est $-e^{-u}$. L'intégration par parties donne

$$\begin{aligned}
R_n
&=\left[-\frac{(1-u)^n}{n!}e^{-u}\right]_0^1
  -\int_0^1\frac{(1-u)^{n-1}}{(n-1)!}e^{-u}\,du\\
&=\frac1{n!}-R_{n-1}.
\end{aligned}$$

Partons de $e^{-1}=1-R_0$. Supposons que la formule cherchée soit écrite au rang $n-1$ : son dernier terme est $(-1)^nR_{n-1}$. En remplaçant $R_{n-1}$ par $1/n!-R_n$, on ajoute le terme $(-1)^n/n!$ à la somme et il reste $(-1)^{n+1}R_n$. Cela établit par récurrence

$$\boxed{e^{-1}=\sum_{k=0}^n\frac{(-1)^k}{k!}+(-1)^{n+1}R_n.}$$

> [!PIEGE]
> L'intégrale $R_n$ est positive. C'est son **coefficient** qui change de signe. Au rang zéro, la formule doit redonner $e^{-1}=1-R_0$, et non $1+R_0$.

### Q4
> [!INDICATION]
> Enlever, en majorant l'intégrande, le facteur le moins commode à intégrer. Le facteur polynomial restant a une primitive immédiate.

#### Solution

**2. b)** Pour $0<u<1$, les deux facteurs de l'intégrande sont positifs et $e^{-u}<1$. On peut donc majorer strictement l'intégrale en remplaçant l'exponentielle par $1$. L'intégrale restante vaut

$$\int_0^1(1-u)^n\,du=\frac1{n+1}.$$

En conservant le facteur $1/n!$, on obtient un encadrement un peu plus précis que celui nécessaire :

$$\boxed{0<R_n<\frac1{(n+1)!}\le\frac1{n!}.}$$

### Q5
> [!INDICATION]
> Évaluer la distance entre la somme finie et la valeur annoncée, plutôt que d'essayer de calculer directement une somme infinie.

#### Solution

**2. c)** La formule de 2. a) donne la distance exacte :

$$\left|e^{-1}-\sum_{k=0}^n\frac{(-1)^k}{k!}\right|=R_n.$$

D'après 2. b), elle est majorée par $1/(n+1)!$, qui tend vers zéro. Donc

$$\boxed{e^{-1}=\lim_{n\to\infty}\sum_{k=0}^n\frac{(-1)^k}{k!}.}$$

On a ainsi prouvé à la fois la convergence de la somme et la valeur de sa limite, sans supposer connu le développement en série de l'exponentielle.

## Partie II

Au rang $i$, le succès est « tirer $B_i$ », et non « tirer une boule donnée au moins une fois dans toute l'expérience ». La boule visée change avec le rang, mais la probabilité de succès reste la même.

### Q6
> [!INDICATION]
> Rappeler ce que vaut l'espérance d'une indicatrice. Quelle propriété de l'espérance permet ensuite de traiter le nombre total de succès ?

#### Solution

**1.** L'indicatrice $X_i$ vaut $1$ pour un seul des $N$ résultats équiprobables du tirage $i$ et $0$ pour les autres. Son espérance vaut donc

$$\boxed{\mathbb E(X_i)=\frac1N.}$$

Le nombre de coïncidences $S_N$ est la somme des $N$ indicatrices. Par linéarité,

$$\boxed{\mathbb E(S_N)=\sum_{i=1}^N\frac1N=1.}$$

> [!METHODE]
> Écrire un comptage aléatoire comme somme d'indicatrices permet de calculer son espérance sans connaître sa loi. Aucune indépendance n'est requise à cette étape ; on pourra reprendre ce raisonnement sans remise.

### Q7
> [!INDICATION]
> Pour réaliser exactement $k$ succès, commencer par choisir leurs rangs. Une fois ces rangs choisis, que faut-il imposer à tous les autres ?

#### Solution

**2. a)** Les tirages avec remise sont indépendants. Chaque $X_i$ étant déterminé par le seul tirage de rang $i$, les indicatrices sont indépendantes. Pour un ensemble fixé de $k$ rangs, la probabilité que ces rangs soient les seuls corrects est

$$\left(\frac1N\right)^k\left(1-\frac1N\right)^{N-k}.$$

On a $\binom Nk$ choix de l'ensemble des succès. Les événements ainsi construits étant disjoints, on obtient

$$\boxed{p(N,k)=\binom Nk\frac1{N^k}\left(1-\frac1N\right)^{N-k}\qquad(0\le k\le N).}$$

C'est la loi binomiale $\mathcal B(N,1/N)$. Il ne peut pas y avoir plus de $N$ succès : **$p(N,k)=0$ pour $k>N$**. Le cas $N=1$ donne un unique succès certain, en accord avec la convention du produit vide pour le facteur d'exposant zéro.

### Q8
> [!INDICATION]
> Séparer le coefficient binomial accompagné de $N^{-k}$ et la puissance restante. Dans le premier facteur, écrire un produit comportant seulement $k$ termes.

#### Solution

**2. b)** L'entier $k$ ne varie pas. Pour $N\ge k$, on simplifie les $k$ facteurs du numérateur du coefficient binomial en les divisant chacun par $N$ :

$$\frac{\binom Nk}{N^k}=\frac1{k!}\prod_{j=0}^{k-1}\left(1-\frac jN\right).$$

Chaque facteur tend vers $1$, et leur nombre reste fixe. Le produit vaut également $1$ si $k=0$. L'autre facteur de $p(N,k)$ vérifie, pour $N\ge2$,

$$\left(1-\frac1N\right)^{N-k}=\frac{(1-1/N)^N}{(1-1/N)^k}.$$

Le numérateur tend vers $e^{-1}$ d'après I.1.b et le dénominateur vers $1$. Finalement,

$$\boxed{\lim_{N\to\infty}p(N,k)=\frac{e^{-1}}{k!}.}$$

Ce sont les probabilités ponctuelles d'une loi de Poisson de paramètre $1$.

## Partie III

Un **dérangement** est une permutation sans point fixe. On note $\alpha_m$ le nombre de dérangements de $m$ éléments. La convention $\alpha_0=1$ traduit qu'il y a une seule façon de permuter un ensemble vide ; elle évitera d'exclure le cas où tous les points sont fixes.

### Q9
> [!INDICATION]
> Si des éléments sont déjà fixés, leurs images ne sont plus disponibles. Examiner ce qui reste à faire lorsqu'on en a fixé $N-1$.

#### Solution

**1. a)** Fixer les $N$ éléments impose l'identité sur $E_N$ ; il y a donc une seule possibilité. Si l'on demande exactement $N-1$ points fixes, les images de ces $N-1$ éléments sont prises. La bijectivité force le dernier élément à prendre la seule image libre, qui est lui-même : il serait donc fixe aussi. Ainsi

$$\boxed{F(N,N)=1,\qquad F(N,N-1)=0.}$$

### Q10
> [!INDICATION]
> Classer toutes les permutations par leur nombre de points fixes. Une permutation peut-elle appartenir à deux classes différentes ?

#### Solution

**1. b)** Il y a $N!$ permutations, puisqu'on a successivement $N$, puis $N-1$, et ainsi de suite jusqu'à $1$ choix pour les images. Chaque permutation possède un nombre déterminé de points fixes entre $0$ et $N$. Les classes comptées par $F(N,k)$ sont donc disjointes et exhaustives :

$$\boxed{\sum_{k=0}^N F(N,k)=N!.}$$

### Q11
> [!INDICATION]
> Choisir d'abord les points qui seront fixes. Sur les points restants, une permutation quelconque convient-elle ?

#### Solution

**2. a)** Choisissons un sous-ensemble $A$ de $k$ éléments destiné à être l'ensemble **exact** des points fixes. Il y a $\binom Nk$ choix. Une fois $A$ fixé point par point, aucun élément extérieur à $A$ ne peut avoir son image dans $A$, par injectivité. Il reste donc à permuter les $N-k$ éléments du complémentaire.

Cette dernière permutation ne doit avoir aucun point fixe : le nombre de choix est $\alpha_{N-k}$. Inversement, tout dérangement du complémentaire, prolongé par l'identité sur $A$, possède exactement $A$ pour ensemble de points fixes. On a donc

$$\boxed{F(N,k)=\binom Nk\alpha_{N-k}.}$$

> [!PIEGE]
> Le facteur $(N-k)!$ compterait toutes les permutations fixant les éléments choisis, y compris celles qui fixent aussi d'autres éléments. Il ne répond pas à la condition « exactement $k$ ».

### Q12
> [!INDICATION]
> Réinjecter le dénombrement dans la partition de la question 1. b), puis écrire le coefficient binomial en factorielles.

#### Solution

**2. b)** La somme des effectifs donne

$$N!=\sum_{k=0}^N\binom Nk\alpha_{N-k}.$$

Dans chaque terme, le numérateur $N!$ du coefficient binomial disparaît lorsqu'on divise les deux membres par $N!$. On obtient

$$\boxed{\sum_{k=0}^N\frac1{k!}\frac{\alpha_{N-k}}{(N-k)!}=1.}$$

Cette forme indique la suite à étudier : si $b_m=\alpha_m/m!$, le terme d'indice $k=0$ est précisément $b_N$, et les autres ne font intervenir que des rangs antérieurs.

### Q13
> [!INDICATION]
> La formule que l'on veut démontrer propose déjà une suite candidate. Pour une preuve par récurrence, vérifier qu'elle satisfait la même relation et la même condition initiale.

> [!INDICATION]
> Après substitution de la somme candidate, regrouper les couples d'indices dont la somme est un entier $s$ fixé. Le binôme de Newton s'applique à l'intérieur de chaque groupe.

#### Solution

**2. c)** La relation de 2. b) s'écrit, pour $N\ge1$,

$$b_N=1-\sum_{k=1}^N\frac{b_{N-k}}{k!}.$$

Posons $v_m=\sum_{j=0}^m(-1)^j/j!$. Calculons le membre de gauche de 2. b) en remplaçant $b$ par $v$ :

$$\sum_{k=0}^N\frac{v_{N-k}}{k!}
=\sum_{k=0}^N\sum_{j=0}^{N-k}\frac{(-1)^j}{k!\,j!}.$$

La contrainte sur les deux indices est $j+k\le N$. Pour $s=j+k$ fixé, $j$ varie de $0$ à $s$ et $k=s-j$. La contribution de ce groupe est

$$\sum_{j=0}^s\frac{(-1)^j}{(s-j)!\,j!}=\frac1{s!}\sum_{j=0}^s\binom sj(-1)^j.$$

Pour $s\ge1$, cette dernière somme binomiale est le développement de $(1-1)^s$, donc elle est nulle. Pour $s=0$, la contribution vaut $1$. Au total, $\sum_{k=0}^N v_{N-k}/k!=1$. En isolant le terme $k=0$, on voit que les $v_N$ vérifient la même récurrence que les $b_N$.

**Initialisation :** $b_0=v_0=1$. **Hérédité :** si les deux suites coïncident aux rangs $0$ à $N-1$, chacun des termes qui détermine $b_N$ est égal au terme correspondant pour $v_N$. Donc $b_N=v_N$. Cela prouve

$$\boxed{\frac{\alpha_N}{N!}=\sum_{k=0}^N\frac{(-1)^k}{k!}.}$$

> [!METHODE]
> Dans une somme double contenant $1/(j!\,k!)$, regrouper les termes selon $j+k=s$ permet de faire apparaître $\binom sj/s!$. Ici, ce regroupement explique pourquoi tous les groupes sauf un s'annulent.

### Q14
> [!INDICATION]
> Comparer la formule exacte à la somme partielle obtenue à la fin de la partie I.

#### Solution

**2. d)** Le quotient $\alpha_N/N!$ est précisément la somme de I.2.c au rang $N$. Ainsi

$$\boxed{\lim_{N\to\infty}\frac{\alpha_N}{N!}=e^{-1}.}$$

Ce quotient s'interprète comme la probabilité qu'une permutation uniforme n'ait aucun point fixe. Le calcul de la partie I donne même une précision à rang fini : l'écart à $e^{-1}$ est strictement inférieur à $1/(N+1)!$.

## Partie IV

Sans remise, le résultat complet des tirages est un ordre des $N$ boules, donc une permutation uniforme. On peut calculer les moments sans connaître toute la loi : pour la variance, il suffit de savoir compter les ordres où **deux** positions sont imposées.

### Q15
> [!INDICATION]
> Comparer le nombre total d'ordres au nombre d'ordres possibles lorsqu'une position est réservée, puis lorsque deux positions distinctes sont réservées.

#### Solution

**1. a)** Chacun des $N!$ ordres des boules a la même probabilité. Pour imposer $Y_i=1$, on réserve la position $i$ à la boule $B_i$ et on permute librement les $N-1$ autres boules. Comme $Y_i$ est une indicatrice,

$$\boxed{\mathbb E(Y_i)=\frac{(N-1)!}{N!}=\frac1N.}$$

Pour $i<j$, le produit $Y_iY_j$ vaut $1$ si et seulement si **les deux** positions sont correctes. Les $N-2$ autres boules peuvent être ordonnées arbitrairement. On a donc

$$\boxed{\mathbb E(Y_iY_j)=\frac{(N-2)!}{N!}=\frac1{N(N-1)}.}$$

### Q16
> [!INDICATION]
> Utiliser la définition de la covariance et mettre les deux termes au même dénominateur.

#### Solution

**1. b)** La probabilité conjointe calculée en 1. a) n'est pas le produit des probabilités marginales. Leur différence vaut

$$\begin{aligned}
\operatorname{Cov}(Y_i,Y_j)
&=\mathbb E(Y_iY_j)-\mathbb E(Y_i)\mathbb E(Y_j)\\
&=\frac1{N(N-1)}-\frac1{N^2}.
\end{aligned}$$

D'où

$$\boxed{\operatorname{Cov}(Y_i,Y_j)=\frac1{N^2(N-1)}>0.}$$

### Q17
> [!INDICATION]
> Quelle condition sur la covariance serait nécessaire pour que ces deux indicatrices soient indépendantes ?

#### Solution

**1. c)** L'indépendance impliquerait une covariance nulle. Le résultat de 1. b) montre donc que **les deux indicatrices ne sont pas indépendantes**.

Le signe se comprend aussi par conditionnement : sachant que $B_i$ est à sa place, $B_j$ n'a plus que $N-1$ positions possibles, équiprobables, dont la sienne. Sa probabilité d'être à sa place passe de $1/N$ à $1/(N-1)$. L'absence de remise favorise ici la seconde coïncidence, car les deux rangs visent **deux boules différentes**.

### Q18
> [!INDICATION]
> Pour l'espérance, reprendre la partie II. Pour la variance, compter séparément les termes portant sur une seule position et les paires de positions distinctes.

#### Solution

**2.** Par linéarité, les $N$ indicatrices d'espérance $1/N$ donnent

$$\boxed{\mathbb E(T_N)=1.}$$

La variance d'une indicatrice de paramètre $p$ vaut $p(1-p)$. La somme des variances individuelles vaut ici $1-1/N$. Pour la variance du total, on doit encore ajouter deux fois la covariance de chaque paire non ordonnée. Il y a $\binom N2$ paires ; leur contribution est

$$2\binom N2\frac1{N^2(N-1)}=\frac1N.$$

Par conséquent,

$$\boxed{\operatorname{Var}(T_N)=1\qquad(N\ge2).}$$

> [!PIEGE]
> Les lois individuelles de $X_i$ et de $Y_i$ sont les mêmes. Cela n'autorise pas à reprendre la variance binomiale $1-1/N$ pour $T_N$ : ce serait omettre exactement le terme $1/N$ dû aux covariances.

### Q19
> [!INDICATION]
> Associer à chaque rang le numéro sorti à ce rang. Comment lire une coïncidence sur l'application ainsi construite ?

#### Solution

**3. a)** Définissons $s(i)$ comme le numéro de la boule tirée au rang $i$. Chaque numéro apparaît une et une seule fois, donc $s$ est une permutation. De plus, $Y_i=1$ équivaut à $s(i)=i$. Le nombre $T_N$ est donc le nombre de points fixes de $s$.

Pour $0\le k\le N$, l'événement $T_N=k$ compte $F(N,k)$ ordres parmi $N!$. Avec la formule de III.2.a, on obtient

$$\boxed{q(N,k)=\frac{\binom Nk\alpha_{N-k}}{N!}=\frac{\alpha_{N-k}}{k!(N-k)!}.}$$

Lorsque $k>N$, l'événement est impossible. **Sa probabilité est nulle.** Aux deux derniers rangs, on retrouve bien $q(N,N-1)=0$ et $q(N,N)=1/N!$.

### Q20
> [!INDICATION]
> Garder $k$ fixe et repérer dans $q(N,k)$ le quotient d'un nombre de dérangements par une factorielle du même rang.

#### Solution

**3. b)** Le facteur $1/k!$ ne dépend pas de $N$. Le facteur restant est $\alpha_{N-k}/(N-k)!$, et son indice $N-k$ tend vers l'infini. Par III.2.d,

$$\boxed{\lim_{N\to\infty}q(N,k)=\frac{e^{-1}}{k!}.}$$

La limite est identique à celle de $p(N,k)$ en II.2.b. Les probabilités ainsi obtenues sont celles de la loi de Poisson de paramètre $1$. Il s'agit d'une **même loi limite**, non d'une égalité des lois à taille finie : par exemple, pour $N\ge2$, exactement $N-1$ coïncidences sont possibles avec remise et impossibles sans remise.

## Partie V

L'expression alternée de $\alpha_n$ est bien adaptée au passage à la limite. Pour calculer une liste d'effectifs, on va lui préférer une récurrence qui ne fait intervenir que des termes positifs ou nuls.

### Q21
> [!INDICATION]
> Soustraire deux sommes partielles consécutives de III.2.c. Écrire ensuite la relation obtenue à deux rangs voisins pour éliminer le signe alterné.

#### Solution

**1.** Pour $n\ge1$, la somme partielle au rang $n$ comporte un terme de plus que celle au rang $n-1$. Ainsi

$$\frac{\alpha_n}{n!}-\frac{\alpha_{n-1}}{(n-1)!}=\frac{(-1)^n}{n!}.$$

Après multiplication par $n!$, il vient $\alpha_n=n\alpha_{n-1}+(-1)^n$. Au rang $n-1$, pour $n\ge2$, on obtient

$$\alpha_{n-1}=(n-1)\alpha_{n-2}+(-1)^{n-1}.$$

Le terme $(-1)^n$ de la première relation peut donc être remplacé par $(n-1)\alpha_{n-2}-\alpha_{n-1}$. Il reste

$$\boxed{\alpha_n=(n-1)(\alpha_{n-1}+\alpha_{n-2}).}$$

Contrôle au premier rang utile : avec $\alpha_0=1$ et $\alpha_1=0$, la formule donne $\alpha_2=1$, correspondant à l'échange des deux éléments.

### Q22
> [!INDICATION]
> Avant tout calcul, traduire le nouvel indice : désigne-t-il des positions correctes ou des positions incorrectes ?

#### Solution

**2. a)** Écrivons $Q(N,k)=q(N,N-k)$. Dans cette écriture, $k$ désigne le nombre de positions **incorrectes**. La formule de IV.3.a devient

$$Q(N,k)=\frac{\alpha_k}{k!(N-k)!}.$$

Pour $k=0$, toutes les boules sont à leur place : un seul ordre convient. Pour $k=1$, une seule position serait incorrecte, ce qui est impossible pour une permutation. Ainsi

$$\boxed{Q(N,0)=\frac1{N!},\qquad Q(N,1)=0.}$$

### Q23
> [!INDICATION]
> Remplacer $\alpha_k$ par sa récurrence. Pour reconnaître les deux probabilités antérieures, écrire leurs dénominateurs avant de simplifier.

#### Solution

**2. b)** D'après la question V.1, pour $2\le k\le N$,

$$Q(N,k)=\frac{k-1}{k!(N-k)!}\big(\alpha_{k-1}+\alpha_{k-2}\big).$$

Pour le premier terme, on remplace $\alpha_{k-1}$ par $(k-1)!(N-k+1)!\,Q(N,k-1)$. Le coefficient qui reste est

$$\frac{(k-1)(k-1)!(N-k+1)!}{k!(N-k)!}=\frac{(k-1)(N-k+1)}k.$$

Pour le deuxième terme, le multiplicateur de $Q(N,k-2)$ se simplifie en

$$\frac{(k-1)(k-2)!(N-k+2)!}{k!(N-k)!}=\frac{(N-k+1)(N-k+2)}k.$$

En mettant en facteur le coefficient commun, on trouve la relation à programmer :

$$\boxed{Q(N,k)=\frac{N-k+1}{k}\Big((k-1)Q(N,k-1)+(N-k+2)Q(N,k-2)\Big).}$$

### Q24
> [!INDICATION]
> Une fois les deux premières cases remplies, combien de valeurs antérieures faut-il lire pour en remplir une nouvelle ?

> [!INDICATION]
> Toutes les probabilités sont des nombres de permutations divisés par un même entier. Exploiter ce dénominateur commun pour que les calculs intermédiaires soient exacts.

#### Solution

**3.** Fixons $N$ et posons $c_k=N!Q(N,k)$. La récurrence de V.2.b est linéaire et homogène : multiplier tous ses termes par $N!$ la laisse inchangée. Les valeurs initiales deviennent $c_0=1$ et $c_1=0$. On peut ainsi avancer en nombres entiers ; à chaque étape, on multiplie avant de diviser par $k$, la division étant exacte puisque le résultat compte des permutations.

```python
from fractions import Fraction

def valeurs(N):
    c = [0] * (N + 1)
    c[0] = 1
    d = 1
    for k in range(2, N + 1):
        r = N - k + 1
        c[k] = r * ((k - 1) * c[k-1] + (r + 1) * c[k-2]) // k
        d *= k
    for k in range(N + 1):
        c[k] = Fraction(c[k], d)
    return c
```

**Pourquoi la liste est correcte.** À l'issue de l'itération de rang $k$, les cases $0$ à $k$ contiennent les effectifs voulus et $d=k!$. La première propriété résulte de la récurrence, la seconde de la multiplication par $k$. À la sortie de cette boucle, le dénominateur $d$ est donc $N!$. La deuxième boucle forme les probabilités exactes. La case $k$ représente $Q(N,k)$ ; pour accéder à $q(N,j)$, on lit la case $N-j$.

**Coût.** Il y a $N-1$ étapes de récurrence, chacune demandant un nombre borné d'opérations arithmétiques. On ne calcule ni une nouvelle factorielle ni une somme de $k+1$ termes pour chaque probabilité. Le calcul des effectifs et de leur dénominateur est linéaire en $N$, en nombre d'opérations et non en coût binaire. On peut conserver ce dénominateur commun sans réduire les fractions si seule une représentation exacte est souhaitée. La production d'une liste de $N+1$ valeurs exige déjà un nombre linéaire d'écritures.

**Test d'indexation.** Pour $N=3$, les numérateurs calculés sont $1,0,3,2$, de somme $6$. La probabilité de zéro point fixe est donc la **dernière** valeur de la liste renvoyée, soit $2/6$ ; la première, $1/6$, est la probabilité que tous les points soient fixes.

## Bilan

- **Espérance et indépendance ont des rôles distincts.** Une somme d'indicatrices donne immédiatement une espérance. L'indépendance permet en plus d'identifier une loi binomiale ; en son absence, les termes croisés doivent être conservés dans la variance.
- **Le mot « exactement » commande le dénombrement.** Choisir $k$ points fixes ne suffit pas : le complémentaire doit être dérangé. C'est cette contrainte qui explique la loi sans remise et l'impossibilité d'avoir $N-1$ points fixes.
- **Le même $e^{-1}$ apparaît pour deux raisons.** Avec remise, il vient de la puissance $(1-1/N)^N$. Sans remise, il vient des sommes alternées qui comptent les dérangements. Les deux calculs donnent la masse limite $e^{-1}/k!$ pour chaque $k$ fixé.
- **Choisir la formule selon l'usage.** Une somme partielle et son reste contrôlent bien une limite ; une récurrence à deux termes calcule plus efficacement une liste complète.
