# Corrigé — Épreuve de Modélisation mathématique et
# informatique

Banque Agro-Véto, concours d'admission 2026 — filière BCPST

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le niveau attendu de la filière BCPST et sur les pièges
intrinsèques de la question, jamais sur une statistique ou une remarque de jury.

**Thème et fil directeur.** Le sujet est un problème unique, entièrement construit autour de la fonction génératrice $G_{X}(t) = \sum_{n\geq0} P(X = n)t^{n}$ d'une variable aléatoire à valeurs entières. La partie I
installe l'outil et n'utilise que des séries à termes positifs : domaine de définition, croissance, encadrement, interprétation comme espérance $E(t^{X})$, caractérisation des variables bornées par le caractère
polynomial de $G_{X}$, et — point capital pour la suite — le fait qu'une fonction génératrice polynomiale
caractérise la loi. Les trois parties suivantes sont indépendantes entre elles et exploitent chacune cette
boîte à outils sur un objet biologique différent. La partie II traite un modèle à deux étapes (croissance
puis floraison de $n$ bulbes de jacinthe) et détermine trois fois la même loi $\mathcal{B}(n,p_{1}p_{2})$ : par conditionnement et manipulation de coefficients binomiaux, par composition des fonctions génératrices
$G_{J2} = G_{J1} \circ G_{X1}$, puis par un simple argument de succès simultané; deux programmes Python «
mystères » simulent la même variable de deux manières. La partie III, de très loin la plus longue, est
un processus de branchement (Galton-Watson) sur une population d'euglènes : croissance moyenne
géométrique $E(N_{j}) = E(D)^{j}$, puis calcul de la probabilité d'extinction $\alpha$, identifiée comme le plus
petit point fixe de $G_{D}$ sur $[0,1]$, avec la dichotomie classique sous-critique ( $E(D) \leq 1 \Rightarrow \alpha = 1$)
/ sur-critique ( $E(D) > 1 \Rightarrow \alpha < 1$), et son calcul numérique par dichotomie. La partie IV boucle
la boucle : on estime $G_{X}$ par méthode de Monte-Carlo, l'inégalité de Bienaymé-Tchebychev fournissant, grâce à la majoration $V (t^{X}) \leq 1$ obtenue dès la question 1.6, une bande de confiance de
demi-largeur $\epsilon$ autour du graphe.

**Carte stratégique.** Sans rapport de jury disponible, l'ordre de traitement conseillé se déduit de la
structure du sujet :
— La partie I est un passage obligé : les questions 1.5, 1.6 (espérance et variance de $t^{X}$), 3.1–3.2
(caractère polynomial, $E(X) = G_{X}^{\prime}(1)$) et 4 (injectivité loi $\mapsto$ génératrice) sont réutilisées telles
quelles en II.10, III.25, III.27 et IV.31. Les traiter en premier, et proprement, conditionne tout
le reste.
— Les parties II, III et IV sont explicitement indépendantes. La partie II est la plus courte et la
plus rentable : la loi cherchée y est obtenue trois fois, et les questions 11.1 et 11.2 (troisième
méthode) tiennent en quatre lignes — les traiter même si l'on a échoué sur la lourde question
8.5.
— Dans la partie III, la sous-partie III.C (questions 20 à 23) est utilisable sans avoir fait III.D :
l'énoncé admet le résultat « $\alpha$ est la plus petite solution de $G_{D}(t) = t$ ». Inversement III.D
(questions 24 à 29) est une étude de fonction très guidée, techniquement accessible, qui ne
demande rien de III.C.
— Les questions les plus coûteuses sont 8.5 (double somme et changement d'indice), 10.1 (construction d'un modèle et justification d'une indépendance), 18.1–18.3 (lemme des coalitions puis interversion de sommes) et 25.2 (propriété de branchement). Les questions courtes et sûres à sécuriser

en priorité : 1.1–1.4, 2, 5, 7, 9, 12, 13–16, 21, 26, 30, 33.
— Les six questions d'informatique (7.1, 9, 12, 22, 23.4, 30, 32, 33) représentent environ un quart
du sujet et ne demandent aucune subtilité algorithmique : elles se rédigent vite et rapportent
beaucoup. Ne pas les garder pour la fin.
## Partie I. Notion de fonction génératrice

Dans toute cette partie, $X$ est une variable aléatoire à valeurs dans $\mathbb{N}$, et on adopte la convention
ufasmueillllee $\bigl(t^{0}(X==1 n$ p$)$ o $\bigr)$ ur toeustt $t$ un $\in$ s $\mathbb{R}$ ys(tyèmceomcopmripsl $t$ et $=$ d' $0$ é)v,énquemi eesnttsa,udsosinccelle de $P$ P $($ y $X$ tho $=$ n $n$ ($)$ 0\* $=$ \*0 $1$.vaut $1$). La
$n_{\in\mathbb{N}} \sum_{n\geq0}$

**Question 1.1**

**Stratégie.** Majorer terme à terme par une série convergente et invoquer le théorème de comparaison des séries à termes positifs.
**Rédaction.** Soit $t \in [0,1]$ fixé. Pour tout $n \in \mathbb{N}$, on a $0 \leq t^{n} \leq 1$ et $P(X = n) \geq 0$, donc

$0 \leq P(X = n)t^{n} \leq P(X = n).$

La $\bigr)$ série $\sum_{n\geq0} P(X = n)$ est une série à termes positifs convergente (de somme $1$, puisque $\bigl((X =$
$n) n_{\in\mathbb{N}}$ est un système complet d'événements). Par le théorème de comparaison des séries à termes
positifs, la série $\sum_{n\geq0} P(X = n)t^{n}$ converge. Ceci valant pour tout $t \in [0,1]$, la fonction $G_{X}$ est
bien définie en tout point du segment $[0,1]$ :

$[0,1] \subset \mathcal{D}_{G_{X}}$

$\square$

**Commentaire du correcteur.** Le piège est de conclure « $t^{n} \leq 1$ donc ça converge » sans
mentionner la positivité : le théorème de comparaison $u_{n} \leq v_{n} \Rightarrow$ convergence de $\sum u_{n}$ est faux sans
l'hypothèse $u_{n} \geq 0$. Deuxième point de rigueur : la question demande « au moins définie sur $[0,1]$
», il ne faut donc surtout pas affirmer que $[0,1]$ est le domaine exact — la question 3.1 montrera
précisément que ce domaine peut être $\mathbb{R}$ tout entier. Enfin, on ne dispose pas en BCPST de la théorie
des séries entières : toute la partie I doit se traiter avec les seuls outils « séries numériques à termes
positifs », ce qui est parfaitement suffisant ici.

**Question 1.2**

**Stratégie.** Évaluer la série en $t = 0$ (tous les termes s'annulent sauf le premier) puis en $t = 1$
(système complet d'événements).
**Rédaction.** Pour $t = 0$ : $0^{0} = 1$ et $0^{n} = 0$ pour $n \geq 1$, donc $G_{X}(0) = P(X = 0)\cdot1+\sum_{n\geq1} P(X =$
$n\bigl() \cdot 0 = P\bigr) (X = 0)$. Pour $t = 1$ : $1^{n} = 1$ pour tout $n$, donc $G_{X}(1) = \sum_{n\geq0} P(X = n) = 1$ car
$(X = n) n_{\in\mathbb{N}}$ est un système complet d'événements.

$G_{X}(0) = P(X = 0)$ et $G_{X}(1) = 1$

$\square$

**Commentaire du correcteur.** Ces deux valeurs sont les deux « garde-fous » numériques du
problème : $G_{X}(1) = 1$ resservira à chaque vérification (questions 2, 10.2, 28.2), et $G_{X}(0) = p_{0}$ est
l'ingrédient exact de la question 26 (« $\alpha = 0$ si et seulement si $p_{0} = 0$ »). L'erreur classique consiste
à écrire $G_{X}(0) = 0$ en oubliant la convention $0^{0} = 1$ : c'est cette convention qui donne son sens à
toute la théorie.

**Question 1.3**

**Stratégie.** Comparer les deux séries terme à terme pour $0 \leq s \leq t \leq 1$.
**Rédaction.** Soient $s,t \in [0,1]$ avec $s \leq t$. Pour tout $n \in \mathbb{N}$, la fonction $u \mapsto u^{n}$ est croissante
sur $\mathbb{R}_{+}$, donc $s^{n} \leq t^{n}$, et comme $P(X = n) \geq 0$ :

$P(X = n)s^{n} \leq P(X = n)t^{n}.$

Les deux séries convergent (question 1.1); en sommant cette inégalité pour $n$ de $0$ à $N$ puis en faisant
tendre $N$ vers $+\infty$ (la relation d'ordre large passe à la limite), il vient $G_{X}(s) \leq G_{X}(t)$.

$t \in [0,1] \mapstochar-\rightarrow G_{X}(t)$ est croissante

$\square$

**Commentaire du correcteur.** Il faut sommer puis passer à la limite, et non « sommer une
infinité d'inégalités » : c'est l'occasion de montrer qu'on sait qu'une inégalité large se conserve par
passage à la limite (une inégalité stricte, elle, ne se conserve pas). Cette croissance est loin d'être
décorative : c'est elle qui fait marcher la récurrence de la question 25.5, donc toute la caractérisation
de $\alpha$ comme plus petit point fixe.

**Question 1.4**

**Stratégie.** Encadrer par $G_{X}(0) \geq 0$ et $G_{X}(1) = 1$ via la croissance.
**Rédaction.** Soit $t \in [0,1]$. D'une part, $G_{X}(t)$ est la somme d'une série à termes tous positifs, donc
$G_{X}(t) \geq 0$. D'autre part, $t \leq 1$ et $G_{X}$ est croissante sur $[0,1]$ (question 1.3), donc $G_{X}(t) \leq G_{X}(1) = 1$
(question 1.2). D'où
$\forall t \in [0,1], G_{X}(t) \in [0,1]$
$\square$

**Commentaire du correcteur.** Une réponse complète réutilise 1.2 et 1.3 plutôt que de refaire
une majoration terme à terme : le sujet est construit en escalier et le correcteur attend qu'on s'appuie
sur les marches précédentes. Ce résultat est ce qui permet d'écrire $G_{X}(t^{2})$ à la question suivante
(car $t \in [0,1] \Rightarrow t^{2} \in [0,1]$) et surtout de faire de $G_{D}$ une application de $[0,1]$ dans $[0,1]$ : la suite
$a_{j+1} = G_{D}(a_{j})$ de la partie III est bien définie grâce à cette stabilité.

**Question 1.5**

**Stratégie.** $t^{X}$ est la variable aléatoire image de $X$ par $n \mapsto t^{n}$ ; appliquer le théorème de transfert,
dont l'hypothèse de convergence absolue est exactement ce qu'a établi la question 1.1.
**Rédaction.** Soit $t \in [0,1]$. La variable aléatoire $t^{X}$ est l'image de $X$ par la fonction $\varphi : n \mapsto t^{n}$ ;
elle est discrète, à valeurs dans $\{t^{n}, n \in \mathbb{N}\}$. Le théorème de transfert affirme que $t^{X} = \varphi(X)$ admet
une espérance $\bigl($ si et $\bigr)$ seulement si la série $\sum_{n\geq0} \vert\varphi(n)\vert P(X = n) = \sum_{n\geq0} t^{n}P(X = n)$ converge,
et qu'alors $E \varphi(X) = \sum_{n\geq0} \varphi(n)P(X = n)$. Or cette série converge d'après la question 1.1 (ses
termes sont positifs, la valeur absolue est superflue). Donc $t^{X}$ admet une espérance et

$\forall t \in [0,1], E\bigl(t^{X}\bigr) = \sum_{n=0}^{+\infty}P(X = n)t^{n} = G_{X}(t)$

$\square$

**Commentaire du correcteur.** C'est la question pivot de la partie I : elle transforme un objet
analytique (une somme de série) en un objet probabiliste (une espérance), ce qui autorisera l'inégalité

de Bienaymé-Tchebychev en partie IV. Deux maladresses fréquentes : (i) invoquer le théorème de
transfert sans vérifier la convergence absolue, alors que c'est précisément l'objet de la question 1.1;
(ii) écrire $E(t^{X}) = t^{E(X)}$, faux en général (l'espérance ne commute pas avec une fonction non affine
— c'est même tout l'intérêt de la fonction génératrice).

**Question 1.6**

**Stratégie.** Écrire $(t^{X})^{2} = (t^{2})^{X}$ et appliquer 1.5 avec $t^{2} \in [0,1]$, puis la formule de König-
Huygens; majorer enfin par le moment d'ordre 2, qui est $\leq 1$ d'après 1.4.
**Rédaction.** Soit $t \in [0,1]$. Alors $t^{2} \in [0,1]$, et pour tout $\omega \in \Omega$ :

$\bigl(t^{X(\omega)}\bigr)^{2} = \bigl(t^{2}\bigr)^{X(\omega)},$ c'est-à-dire $\bigl(t^{X}\bigr)^{2} = \bigl(t^{2}\bigr)^{X}.$

D'après la question 1.5 appliquée au réel $t^{2} \in [0,1]$, la variable $(t^{2})^{X}$ admet une espérance égale à
$G_{X}(t^{2})$; autrement dit $t^{X}$ admet un moment d'ordre $2$, donc une variance. La formule de König-
Huygens donne alors
$V \bigl(t^{X}\bigr) = E\bigl[(t^{X})^{2}\bigr] - \bigl[E(t^{X})\bigr]^{2} = G_{X}\bigl(t^{2}\bigr) - G_{X}(t)^{2}.$

Enfin $G_{X}(t)^{2} \geq 0$ et $G_{X}(t^{2}) \leq 1$ d'après la question 1.4, donc

$V \bigl(t^{X}\bigr) = G_{X}\bigl(t^{2}\bigr) - G_{X}(t)^{2}$ et $V \bigl(t^{X}\bigr) \leq 1$

$\square$

**Commentaire du correcteur.** L'astuce à voir est $(t^{X})^{2} = (t^{2})^{X}$ : sans elle on reste bloqué,
avec elle tout est immédiat. La majoration finale $V (t^{X}) \leq 1$ paraît grossière — elle l'est — mais c'est
exactement la constante utilisée en partie IV pour dimensionner la taille $n$ de l'échantillon (question
32.1) : une majoration fine serait ici inutilisable car elle dépendrait de la loi inconnue de $X$. On
peut aussi voir directement que $0 \leq t^{X} \leq 1$, donc $V (t^{X}) \leq 1/4$ par l'inégalité de Popoviciu, mais ce
résultat est hors programme et la majoration par $1$ suffit.

**Question 2**

**Stratégie.** Écrire la somme sur le support fini $\{0,...,n\}$ et reconnaître la formule du binôme
de Newton.
r $\{$ é $0$ d$,$ u $1$ **R** i$,$ t$.$ **é**$.$ à **d**$.$ **a**$,$ u **c** $n$ n **t** $\}$ e **i**, **o** sd **n** oom**.** nmScoe $P$ itfi $(X$ n $X$ ie $=\hookleftarrow$: $\rightarrow k)\mathcal{B}=(n0,p$ p$)$ ouavre $k$ c $>(nn,p$ e$)$ t, $\in$ po $\mathbb{N}u^{\ast}$ r $\times$ tou $[0$ t$,1t]\in$. L $[0$ a$,1$ v$]$ a,rliaabsléerie $X$ déefistniàssavnatle $G$ u $r_{X}$ s $($ d $t)$ anses

$G_{X}(t) = \sum_{k=0}^{n}P(X = k)t^{k} = \sum_{k=0}^{n}\bigl(nk\bigr)p^{k}(1 - p)^{n-k}t^{k} = \sum_{k=0}^{n}\bigl(nk\bigr)(pt)^{k}(1 - p)^{n-k}.$

L $(a$ a $+$ fo $b$ r$)m_{n}$ u, lde'odùu binôme de Newton, appliquée aux réels $a = pt$ et $b = 1-p$, donne $\sum_{k=0}^{n} \bigl(_{k}^{n}\bigr)a^{k}b^{n-k} =$

$\forall t \in [0,1], G_{X}(t) = (pt + 1 - p)^{n}$
$\square$

**Vérification.** $G_{X}(1) = (p + 1 - p)^{n} = 1$ et $G_{X}(0) = (1 - p)^{n} = P(X = 0)$ : cohérent avec 1.2.
Par ailleurs $G_{X}^{\prime}(1) = np(p + 1 - p)^{n-1} = np = E(X)$, cohérent avec la question 3.2 à venir.

**Commentaire du correcteur.** Question de sécurité, à ne pas rater. Le seul vrai point de
rédaction est de justifier que la série est en fait une somme finie (support inclus dans $\{0,...,n\}$) :
c'est ce qui prouvera au passage que $G_{X}$ est un polynôme, donc définie sur $\mathbb{R}$ tout entier — l'énoncé
restreint prudemment à $[0,1]$, mais l'égalité vaut pour tout réel $t$. Ce résultat sera invoqué trois fois :
en 10.2 (avec $n = 1$ pour une loi de Bernoulli, $G_{X1}(t) = p_{2}t + 1 - p_{2}$), en 10.3 (identification de la
loi de $J_{2}$) et pour toute vérification de la partie II.

**Question 3.1**

**Stratégie.** Sens direct : si $P(X \leq m) = 1$, montrer que $P(X = n) = 0$ pour $n > m$ par un
argument de somme d'une série à termes positifs valant $1$. Sens réciproque : raisonner par l'absurde
edn'uncoemsépraieraennttilèersec(rhooisrssapnrcoegsrqaumamnde). $t \rightarrow +\infty$, ce qui évite tout recours à l'unicité des coefficients

**Rédaction.**
$nn\right) =$ e $($ s $i$ t$)1$ u $\Rightarrow$ éngea $($ l $i$ re $i$ ém$)$ u.neSinoutnp, pddoo'ésnovcnénseqmue'inltesxdisetuex $m$ à $\in$ de $\mathbb{N}$ uxteinl cqoumep $P$ a $($ t $X$ ibl $\leq$ es, $m\sum_{n=0}^{m}) = 1$. $P$ C $(X$ om $=$ m $n$ e$)(X= 1\leq$. O $m$ r$)\sum_{n=0}^{+\infty}= \bigcup_{n=0}^{m}P\left(XX ==$

$\sum_{n=m+1}^{+\infty}P(X = n) = 1 - 1 = 0.$

Cette série est à termes positifs et de somme nulle : tous ses termes sont nuls, donc $P(X = n) = 0$
pour tout $n > m$. Par conséquent, pour tout $t \in \mathbb{R}$, la série définissant $G_{X}(t)$ n'a qu'un nombre fini
de termes non nuls et
$G_{X}(t) = \sum_{n=0}^{m}P(X = n)t^{n},$

qui est bien définie sur $\mathbb{R}$ tout entier et est une fonction polynomiale (de degré au plus $m$).
tel q $(i$ u $i$ e$) G\Rightarrow_{X}\left(it\right)$. $=$ Su $Q$ pp $(t$ o$)$ sopnosur $Gt^{X}$ oudtéfi $t$ n $\in$ ie $\mathbb{R}$ su(lre $\mathbb{R}$ deegtrépoelsytnboimeniadleéfi:niliecxairst $Ge_{X}$ un $(1$ p$)$ o $=$ ly $1$ nô$/=$ m $0$ e, $Q$ dodnecd $Q$ egnr'ées $d$ t $\in$ pa $\mathbb{N}$ s

le polynôme nul). Notons $c /= 0$ son coefficient dominant. Raisonnons par l'absurde en supposant
qu'il existe $n_{0} > d$ tel que $P(X = n_{0}) > 0$. Alors, pour tout $t > 1$, tous les termes de la série étant
positifs,

$G_{X}(t) \geq P(X = n_{0})t^{n0}$ donc $\frac{G_{X}(t)}{t^{d}} \geq P(X = n_{0})t^{n0-d} -_{t}-_{\rightarrow}-_{+}-_{\infty}\rightarrow +\infty$

$P$ pu $($ i $X$ squ $=$ e $nn)_{0}-=d0\geq$ po $1$ u.rMtaoiust $Gn_{X}>(t)d/$, $t^{d}$ et $=PQ(X(t)\leq/t^{d}d)\rightarrow=c$, limite $P$ fi $($ n $X$ ie $=$, qu $n$ a$)$ n $=$ d $t \rightarrow +P\infty(X$: co $=$ nt $n$ ra$)$ d $=$ ict $1$ i.onL.'eDnotinecr
$\sum_{n=0}^{d} \sum_{n=0}^{+\infty}$
$m = d$ convient.

$\bigl(\exists m \in \mathbb{N}, P(X \leq m) = 1\bigr) \Leftarrow\Rightarrow \bigl(G_{X}$ est définie sur $\mathbb{R}$ et polynomiale $\bigr)$

$\square$

**Commentaire du correcteur.** Le sens direct repose sur un lemme à énoncer explicitement :
une série à termes positifs de somme nulle a tous ses termes nuls. L'écrire, c'est montrer qu'on ne
confond pas « la somme est nulle » et « la limite est nulle ». Le sens réciproque est le vrai morceau :
en filière BCPST on ne dispose pas de l'unicité des coefficients d'une série entière, il faut donc un
argument de croissance comparée comme ci-dessus (ou une comparaison de $G_{X}(t)$ à $t^{d+1}$). Attention
enfin à ne pas confondre « $X$ est bornée » (faux en toute rigueur : $X$ peut prendre une valeur $> m$
sur un événement négligeable) et « $P(X \leq m) = 1$ » : l'énoncé dit bien le second.

**Question 3.2**

**Stratégie.** Sous $(i)$– $(ii)$, la somme est finie : l'espérance existe trivialement et la dérivation terme
à terme d'un polynôme est licite.
**Rédaction.** On suppose $(i)$ et $(ii)$ satisfaites, et on reprend l'entier $m$ de $(i)$ : d'après la question
3.1, $P(X = n) = 0$ pour $n > m$.
Existence de $E(X)$. La série $\sum_{n\geq0} nP(X = n)$ n'a qu'un nombre fini de termes non nuls, donc
converge (absolument, ses termes étant positifs) : $X$ admet une espérance et $E(X) = \sum_{n=0}^{m} nP(X =$
$n)$.

Dérivabilité. D'après 3.1, $G_{X}$ coïncide sur $\mathbb{R}$ avec la fonction polynomiale $t \mapsto \sum_{n=0}^{m} P(X = n)t^{n}$,
qui est dérivable (et même de classe $\mathcal{C}^{\infty}$) sur $\mathbb{R}$, donc en particulier en $1$, avec

$(G_{X})^{\prime}(t) = \sum_{n=1}^{m}nP(X = n)t^{n-1}.$

En évaluant en $t = 1$ :

$(G_{X})^{\prime}(1) = \sum_{n=1}^{m}nP(X = n) = \sum_{n=0}^{m}nP(X = n) = E(X).$

$E(X) = (G_{X})^{\prime}(1)$

$\square$

**Commentaire du correcteur.** La dérivation terme à terme est ici gratuite parce que la somme
est finie; il ne faut surtout pas la présenter comme une dérivation de série (théorème hors programme
en BCPST). Signaler que le terme $n = 0$ est nul permet de recoller les deux écritures sans faute
d'indice. Ce résultat est réutilisé deux fois en partie III : $f^{\prime}(1) = E(D) - 1$ aux questions 28.1 et
29.1, c'est-à-dire au point exact où bascule tout le comportement du processus de branchement.

**Question 4**

**Stratégie.** Un sens est immédiat. Pour l'autre, la différence $G_{X} -G_{Y}$ est un polynôme de degré
$\leq m$ qui s'annule sur l'ensemble infini $[0,1]$ : il est nul, donc tous ses coefficients le sont.
**Rédaction.** Soient $m \in \mathbb{N}$ et $X,Y$ deux variables aléatoires à valeurs dans $\{0,...,m\}$.
$(i) \Rightarrow (ii)$. Si $X$ et $Y$ ont même loi, alors $P(X = n) = P(Y = n)$ pour tout $n \in \mathbb{N}$, donc les deux
séries définissant $G_{X}(t)$ et $G_{Y} (t)$ ont les mêmes termes : elles ont même somme, et $G_{X}(t) = G_{Y} (t)$
pour tout $t \in [0,1]$.
$\{\mathbb{R}0,$ a$.$ v $(.i$ e $i.$ c$),m$ l $\Rightarrow$ es $\}$,f $($ o $i$ o$)$ nn.ctSaiuo $P$ pnps $(X$ opsoo $\leq$ lnysn $m$ o $G)m^{X}=$ ia $(t$ l $P)$ es $(=Y G\leq^{Y}m(t\right) =$ po $1$ urett,oudt'a $t$ pr $\in$ ès $[0$ la$,1$ q$]$.ueCsotimonme3.1 $X$, $G$ e $t_{X}Y$ etso $Gn_{Y}$ t àcovïanlceiudresntdasnusr

$A(t) = \sum_{n=0}^{m}P(X = n)t^{n}, B(t) = \sum_{n=0}^{m}P(Y = n)t^{n}.$

Le polynôme $A-B$, de degré au plus $m$, s'annule en tout point de $[0,1]$, donc admet une infinité de
racines : c'est le polynôme nul. Ses coefficients sont donc tous nuls : $P(X = n)-P(Y = n) = 0$ pour
tout $n \in \{0,...,m\}$. Comme de plus $P(X = n) = P(Y = n) = 0$ pour $n > m$, les deux variables
ont la même loi.
$X$ et $Y$ ont même loi $\Leftarrow\Rightarrow \forall t \in [0,1], G_{X}(t) = G_{Y} (t)$
$\square$

**Commentaire du correcteur.** C'est le résultat le plus puissant de la partie I : il fait de la
fonction génératrice une signature de la loi, ce qui permettra en 10.3 de conclure « $J_{2}$ suit la loi
binomiale » sans jamais recalculer $P(J_{2} = \ell)$. La justification attendue est celle du polynôme ayant
une infinité de racines (un polynôme non nul de degré $d$ a au plus $d$ racines); l'erreur classique est
d'invoquer l'identification des coefficients sans avoir dit pourquoi les deux fonctions sont polynomiales
— c'est la question 3.1 qui le donne, et c'est là que sert l'hypothèse « à valeurs dans $\{0,...,m\}$ ».
Sans cette hypothèse de bornitude, le résultat reste vrai mais sa démonstration sort du programme.

## Partie II. Sommes aléatoires : un premier modèle

**Le modèle en un schéma**

$J1 \hookleftarrow\rightarrow \mathcal{B}(n,p1) J2 \hookleftarrow\rightarrow \mathcal{B}(n,p1p2)$

$n$ **bulbes** croissance $J1$ **plantes** floraison $J_{2}$ **plantes**
**plantés** succès $p_{1} \geq 20$ **cm** succès $p_{2}$ **retenues**

semaines 1 à 6 semaine 7

**Les deux phases du modèle : un tri en deux étapes indépendantes, dont on montre qu'il équivaut à un tri unique de**
**probabilité de succès** $p1p2$**.**

**Question 5**

**Stratégie.** Reconnaître un schéma de Bernoulli : $n$ épreuves identiques, indépendantes, à deux
issues.
**Rédaction.** Pour $i \in \{1,...,n\}$, notons $H_{i}$ la variable indicatrice de l'événement « la $i$-ième
jacinthe atteint le seuil de vingt centimètres ». D'après l'hypothèse $(A_{1})$, chaque $H_{i}$ suit la loi de
Bernoulli $\mathcal{B}(p_{1})$; d'après $(A_{3})$ (comportements des $n$ plantes indépendants), les variables $H_{1},...,H_{n}$
sont indépendantes. La variable $J_{1} = \sum_{i=1}^{n} H_{i}$ compte donc le nombre de succès dans une répéti-
tion de $n$ épreuves de Bernoulli identiques et indépendantes de paramètre $p_{1}$ : c'est un schéma de
Bernoulli. Par conséquent

$J_{1} \hookleftarrow\rightarrow \mathcal{B}(n,p_{1}), \forall i \in \{0,...,n\}, P(J_{1} = i) = \bigl(ni\bigr)p_{1}^{i}(1 - p_{1})^{n-i}$

Hypothèses utilisées : $(A_{1})$ pour la valeur du paramètre, $(A_{3})$ pour l'indépendance. $\square$

**Commentaire du correcteur.** L'énoncé demande explicitement de citer les hypothèses utilisées : une réponse qui écrit « $J_{1}$ suit $\mathcal{B}(n,p_{1})$, c'est évident » perd l'essentiel des points. Il faut
citer $(A_{1})$ et $(A_{3})$, et seulement celles-là : invoquer $(A_{2})$ ou $(A_{4})$ ici est une faute de lecture, la
floraison n'intervenant pas encore. La rédaction propre passe par l'introduction des indicatrices $H_{i}$,
qui resserviront en 10.1 et 11.

**Question 6**

**Stratégie.** Système complet d'événements $(J_{1} = i)_{0\leq i\leq2}$ et formule des probabilités totales, la
loi conditionnelle de $J_{2}$ sachant $(J_{1} = i)$ étant binomiale $\mathcal{B}(i,p_{2})$.
**Rédaction.** Ici $n = 2$, $p_{1} = \frac{2}{3}$, $p_{2} = \frac{3}{4}$. D'après la question 5, $J_{1} \hookleftarrow\rightarrow \mathcal{B}(2, \frac{2}{3})$ :

$P(J_{1} = 0) = \frac{1}{9}, P(J_{1} = 1) = 2 \cdot \frac{2}{3} \cdot \frac{1}{3} = \frac{4}{9}, P(J_{1} = 2) = \frac{4}{9}.$

Sachant que $i$ plantes ont été retenues, chacune fleurit avec probabilité $p_{2} = \frac{3}{4}$, indépendamment
d $J$ essaacuhtarenst $\left(AJ_{2},=A_{3}i\right)$ eetstin $\mathcal{B}$ d $($ é $i$ p$, e_{\frac{3}{4}}$ n$)$.daCmommmenet $($ d $J$ e l $=$ a p $i)$ hase de cersotisusnanscyest $($ è $Am_{4}$ e$)$ c:olmaplloeitcdo'nédviétnioenmneenltles ddee
$2 1 1 i\in\{0,1,2\}$
probabilités non nulles, la formule des probabilités totales donne, pour $\ell \in \{0,1,2\}$ :

$P(J_{2} = \ell) = \sum_{i=0}^{2}P(J_{1} = i)P_{(J1=i)}(J_{2} = \ell).$

On obtient :

$P(J_{2} = 0) = \frac{1}{9} \cdot 1 + \frac{4}{9} \cdot \frac{1}{4} + \frac{4}{9} \cdot \bigl(\frac{1}{4}\bigr)^{2} = \frac{1}{9} + \frac{1}{9} + \frac{1}{36} = \frac{4+4+1}{36} = \frac{9}{36} = \frac{1}{4},$

$P(J_{2} = 1) = \frac{4}{9} \cdot \frac{3}{4} + \frac{4}{9} \cdot 2 \cdot \frac{3}{4} \cdot \frac{1}{4} = \frac{1}{3} + \frac{4}{9} \cdot \frac{3}{8} = \frac{1}{3} + \frac{1}{6} = \frac{1}{2},$

$P(J_{2} = 2) = \frac{4}{9} \cdot \bigl(\frac{3}{4}\bigr)^{2} = \frac{4}{9} \cdot \frac{9}{16} = \frac{1}{4}.$

La somme vaut bien $\frac{1}{4} + \frac{1}{2} + \frac{1}{4} = 1$. On reconnaît la loi binomiale de paramètres $2$ et $\frac{1}{2} = p_{1}p_{2}$ :

$J_{2} \hookleftarrow\rightarrow \mathcal{B}\Bigl(2, \frac{1}{2}\Bigr) = \mathcal{B}(n,p_{1}p_{2})$

$\square$

$\frac{\ell 0 1 2}{P(J_{2} = \ell) 1/4 1/2 1/4}$

**Commentaire du correcteur.** Question de mise en jambes qui annonce le résultat de toute
la partie : un candidat attentif remarque immédiatement $\frac{1}{2} = \frac{2}{3} \cdot \frac{3}{4} = p_{1}p_{2}$ et sait dès lors ce qu'il
devra démontrer en 8.5, 10.3 et 11.2. Deux erreurs classiques : oublier le cas $i = 0$ (qui contribue
p $P$ o $($ u $J$ rta $=$ nt $1$ à $\vert JP(=J_{2}2=)$. $0$ L$)$ a),veétriofiucabtliieornl«e claoesffiomcimenet fbaiinto $1$ m»iaels $\bigl(t_{1}^{2}$ g $\bigr)$ r $=$ atu $2$ itdeaentsdleoictafilcguulredres $P$ ur $(J$ l $a_{1} =$ cop $1$ i$)$ e.ou de

$2 1$

**Question 7.1**

**Stratégie.** La première boucle simule la phase de croissance et marque les plantes retenues; la
seconde ne teste la floraison que sur ces plantes marquées.

**Rédaction.**

`def J2(n, p1, p2):`
`aux = 0`
`l = [0 for i in range(n)]`
`for i in range(n):`
```
if rd.binomial(1, p1) == 1: # ligne 5 : la plante i franchit le seuil
l[i] = 1 # ligne 6 : on la marque comme retenue
for i in range(n):
if l[i] == 1: # ligne 8 : uniquement les plantes retenues
if rd.binomial(1, p2) == 1: # ligne 9 : cette plante fleurit
aux = aux + 1 # ligne 10 : on l'ajoute au compte final
return aux
```
`== 1` (l.5)$,$ `l[i] = 1` (l.6)$,$ `== 1` (l.8)$,$ `== 1` (l.9)$,$ `aux = aux + 1` (l.10)
$\square$

**Commentaire du correcteur.** `rd.binomial(1, p1)` simule une loi de Bernoulli $\mathcal{B}(p_{1})$ : elle renvoie $1$ avec probabilité $p_{1}$ et $0$ sinon. Le piège de rédaction est d'écrire l[i] = rd.binomial(1, p1)
à la ligne 6, ce qui est juste mais ne respecte pas le squelette imposé (le test de la ligne 5 deviendrait inutile). Autre piège : utiliser = au lieu de == dans un test — en Python l'affectation dans
une condition est une erreur de syntaxe. Noter enfin que la structure en deux boucles séparées est
volontaire : elle matérialise la chronologie du modèle (six semaines, puis une semaine), alors qu'une
boucle unique suffirait algorithmiquement — c'est exactement ce que fera `mystere2` à la question
12.

**Question 7.2**

**Stratégie.** Faire correspondre chaque boucle à une phase du protocole expérimental.
**Rédaction.** La boucle des lignes 4 à 6 simule la phase de croissance : pour chacune des $n$
jacinthes, on tire indépendamment une épreuve de Bernoulli de paramètre $p_{1}$ (hypothèses $(A_{1})$ et
$(A_{3})$); la liste `l` joue le rôle de la liste des indicatrices $H_{1},...,H_{n}$ de la question 5, `l[i]` valant $1$ si
et seulement si la plante numéro $i$ a atteint vingt centimètres. À l'issue de cette boucle, la somme
des termes de `l` est une réalisation de $J_{1}$.
La boucle des lignes 7 à 10 simule la phase de floraison, restreinte aux plantes sélectionnées :
on ne tire une épreuve de Bernoulli de paramètre $p_{2}$ (hypothèses $(A_{2})$, $(A_{3})$ et $(A_{4})$) que pour les
indices $i$ tels que `l[i] == 1`, et le compteur `aux` est incrémenté à chaque double succès. À la sortie,
`aux` contient le nombre de plantes ayant franchi le seuil et fleuri, c'est-à-dire une réalisation de $J_{2}$.
$\square$

**Commentaire du correcteur.** La réponse attendue n'est pas une paraphrase du code (« on
petarvcaoruiartbllea $J$ lis,tese»c)omndaeisbuonuecltera $\leftrightarrow$ ducsteipotnièdmaensselemmaiondeèleet :vaprrieamblieère $J$ b.oUucnleca $\leftrightarrow$ ndsiidxaptrreimgoièurreesuxsemsiganinaeles
$1 2$
au passage que la seconde boucle ne teste la floraison que sur les plantes retenues, ce qui est la
traduction exacte du protocole (« on observe la floraison des plantes ainsi retenues »), et non de la
question 11 où toutes les plantes sont observées.

**Question 8.1**

**Stratégie.** Revenir à la définition : incompatibilité deux à deux et réunion égale à $\Omega$.
**Rédaction.** La variable $J_{1}$ compte des jacinthes parmi $n$ : elle est à valeurs dans $\{0,1,...,n\}$.
— Incompatibilité. Pour $i /= i^{\prime}$, $(J_{1} = i) \cap (J_{1} = i^{\prime}) = \varnothing$ : une application ne peut prendre deux
valeurs distinctes en un même $\omega$.
— Réunion totale. Pour tout $\omega \in \Omega$, $J_{1}(\omega) \in \{0,...,n\}$, donc $\omega$ appartient à l'un des $(J_{1} = i)$ :
$\bigcup_{i=0}^{n}(J_{1} = i) = \Omega$.

$\bigl((J_{1} = i)\bigr)_{i\in\{0,1,...,n\}}$ est un système complet d'événements

$\square$

**Commentaire du correcteur.** Question de définition, à traiter en trois lignes mais sans en
sauter aucune : beaucoup de copies oublient de justifier que la réunion est $\Omega$, ce qui suppose d'avoir
remarqué que $J_{1}$ ne peut dépasser $n$. C'est la question 8.2 qui ajoute la condition « toutes les
probabilités sont non nulles », indispensable pour que les probabilités conditionnelles $P_{(J1=i)}$ aient
un sens.

**Question 8.2**

**Stratégie.** Positivité : $p_{1} \in]0,1[$ rend chaque terme binomial strictement positif. Loi conditionnelle : sachant $(J_{1} = i)$, on répète $i$ épreuves de Bernoulli indépendantes de paramètre $p_{2}$.
$p \in$ **R**$]0$ **é**$,$ **d** $1$ **a** $[$ **c**, **t** o **i** n **on** a**.** $pS_{i}$ oi $>$ t $i0\in$ et $\{(01,.-..p,n)\}_{n}._{-}D_{i}>$'ap $0$ r,èsetla $\bigl(_{n}$ q $\bigr)$ ue $\geq$ st $1$ ion $>$ 5 $0$, : $P$ d $($ o $Jn_{1}$ c $=Pi()J==\bigl(_{i}^{n}i\bigr))p>_{1}^{i}(10-$, e $pt_{1}$ l$)a^{n-}p^{i}$ r.oCbaobmilmitée

$1 1 1 i 1$
conditionnelle sachant $(J_{1} = i)$ est bien définie.
Plaçons-nous sachant $(J_{1} = i)$ : exactement $i$ plantes ont été retenues à l'issue de la première
phase. Chacune d'elles fleurit avec probabilité $p_{2}$ d'après $(A_{2})$, ces floraisons sont indépendantes
entre elles d'après $(A_{3})$, et $(A_{4})$ garantit que la capacité à fleurir est indépendante de la phase de
croissance — c'est cette dernière hypothèse qui assure que le conditionnement par $(J_{1} = i)$, qui ne
porte que sur les hauteurs, ne modifie pas la loi des floraisons. On répète donc $i$ épreuves de Bernoulli

identiques et indépendantes de paramètre $p_{2}$, et $J_{2}$ compte les succès :

$P(J_{1} = i) > 0$ et $\bigl(J_{2} \vert (J_{1} = i)\bigr) \hookleftarrow\rightarrow \mathcal{B}(i,p_{2}) : P_{(J1=i)}(J_{2} = \ell) = \bigl(\ell i\bigr)p_{2}^{\ell}(1 - p_{2})^{i-\ell}$

pour $\ell \in \{0,...,i\}$, et $P_{(J1=i)}(J_{2} = \ell) = 0$ si $\ell > i$. $\square$

**Commentaire du correcteur.** Le point de doctrine est ici l'usage de $(A_{4})$ : sans elle, savoir
que $i$ plantes ont dépassé vingt centimètres pourrait renseigner sur leur aptitude à fleurir (les plus
vigoureuses fleurissant davantage), et la loi conditionnelle ne serait plus $\mathcal{B}(i,p_{2})$. C'est exactement
l'hypothèse que le sujet demande de citer. Deuxième point souvent négligé : préciser que $P_{(J1=i)}(J_{2} =$
$\ell) = 0$ pour $\ell > i$ — c'est ce qui justifiera le démarrage de la somme à $i = \ell$ en 8.3. Le cas $i = 0$
n'est pas dégénéré : $\mathcal{B}(0,p_{2})$ est la loi de la variable nulle.

**Question 8.3**

**Stratégie.** Formule des probabilités totales avec le système complet de 8.1, puis suppression des
termes nuls. $\bigl( \bigr)$
**Rédaction.** Soit $\ell \in \{0,...,n\}$. Le système $(J_{1} = i) 0_{\leq i\leq n}$ est complet (question 8.1) et tous
ses événements sont de probabilité non nulle (question 8.2) : la formule des probabilités totales
s'applique et donne
$P(J_{2} = \ell) = \sum_{i=0}^{n}P(J_{1} = i)P_{(J1=i)}(J_{2} = \ell).$

Or $P_{(J1=i)}(J_{2} = \ell) = 0$ dès que $i < \ell$ (on ne peut pas avoir plus de plantes fleuries que de plantes
retenues) : les termes d'indice $i < \ell$ sont nuls. En reportant les expressions des questions 5 et 8.2
pour $i \geq \ell$ :
$P(J_{2} = \ell) = \sum_{i=\ell}^{n}\bigl(\ell i\bigr)p_{2}^{\ell}(1 - p_{2})^{i-\ell}\bigl(ni\bigr)p_{1}^{i}(1 - p_{1})^{n-i}$

$\square$

**Commentaire du correcteur.** La seule difficulté est de justifier le changement de borne inférieure ( $i = 0$ devient $i = \ell$) par la nullité des termes, et non de l'imposer sans explication. L'énoncé
fournit le résultat : une copie qui « retombe » dessus sans justifier le démarrage de la somme sera
considérée comme ayant recopié.

**Question 8.4**

**Stratégie.** Développer les deux membres avec les factorielles et constater qu'ils coïncident.
**Rédaction.** Soient $\ell \in \{0,...,n\}$ et $i \in \{\ell,...,n\}$. Alors $0 \leq \ell \leq i \leq n$ et tous les coefficients
binomiaux écrits ont un sens. D'une part

$\bigl(\ell i\bigr)\bigl(ni\bigr) = \frac{i!}{\ell!(i - \ell)!} \cdot \frac{n!}{i!(n - i)!} = \frac{n!}{\ell!(i - \ell)!(n - i)!},$

d'autre part, comme $0 \leq i - \ell \leq n - \ell$,

$\bigl(n\bigr)\bigl(n - \ell\bigr) = \frac{n!}{\ell!(n - \ell)!} \cdot \frac{(n - \ell)!}{(i - \ell)!\bigl((n - \ell) - (i - \ell)\bigr)!} = \frac{n!}{\ell!(i - \ell)!(n - i)!}.$
$\ell i - \ell$

Les deux expressions sont égales :

$\bigl(i\bigr)\bigl(n\bigr) = \bigl(n\bigr)\bigl(n - \ell\bigr)$
$\ell i \ell i - \ell$

$\square$

**Interprétation.** Les deux membres comptent le même objet : choisir dans un ensemble à $n$
éléments une partie $I$ de cardinal $i$ puis, dans $I$, une partie $L$ de cardinal $\ell$ (membre de gauche),
revient à choisir d'abord $L$ de cardinal $\ell$ dans $n$, puis $I \backslash L$ de cardinal $i-\ell$ parmi les $n-\ell$ éléments
restants (membre de droite).
**Commentaire du correcteur.** Le calcul factoriel est infaillible; la seule maladresse serait
d'oublier de vérifier $(n-\ell)-(i-\ell) = n-i$. L'interprétation combinatoire (« choisir un sous-comité
d'un comité ») n'est pas exigée mais vaut toujours un bonus de lecture, d'autant qu'elle éclaire la
partie II tout entière : les plantes finalement retenues forment un sous-ensemble des plantes ayant
franchi le seuil.

**Question 8.5**

**Stratégie.** Injecter 8.4 dans 8.3, sortir de la somme tout ce qui ne dépend pas de $i$, poser le
changement d'indice $j = i - \ell$ et reconnaître un binôme de Newton.
**Rédaction.** Soit $\ell \in \{0,...,n\}$. En reportant l'identité de 8.4 dans 8.3 :

$P(J_{2} = \ell) = \sum_{i=\ell}^{n}\bigl(n\ell\bigr)\bigl(ni --\ell\ell\bigr)p_{2}^{\ell}(1 - p_{2})^{i-\ell} p_{1}^{i}(1 - p_{1})^{n-i}.$

On écrit $p_{1}^{i} = p_{1}^{\ell} p_{1}^{i-\ell}$ et l'on sort de la somme les facteurs indépendants de $i$ :

$P(J_{2} = \ell) = \bigl(n\ell\bigr)(p_{1}p_{2})\sum_{i=\ell}^{\ell}^{n}\bigl(ni --\ell\ell\bigr)\bigl(p_{1}(1 - p_{2})\bigr)^{i-\ell}(1 - p_{1})^{n-i}.$

Posons $j = i-\ell$ (donc $i = j +\ell$, et $j$ décrit $\{0,...,n-\ell\}$) et notons $N = n-\ell$; on a $n-i = N -j$,
d'où $\sum_{j=0}^{N}\bigl(Nj \bigr)\bigl(p_{1}(1 - p_{2})\bigr)^{j}(1 - p_{1})^{N-j} = \Bigl(p_{1}(1 - p_{2}) + 1 - p_{1}\Bigr)^{N} = \bigl(1 - p_{1}p_{2}\bigr)^{n-\ell},$

par la formule du binôme de Newton, puisque $p_{1}(1 - p_{2}) + 1 - p_{1} = 1 - p_{1}p_{2}$. Finalement

$\forall\ell \in \{0,...,n\}, P(J_{2} = \ell) = \bigl(n\ell\bigr)(p_{1}p_{2})^{\ell}(1 - p_{1}p_{2})^{n-\ell},$ c'est-à-dire $J_{2} \hookleftarrow\rightarrow \mathcal{B}(n,p_{1}p_{2})$

$\square$

**Vérification.** Pour $n = 2$, $p_{1}p_{2} = \frac{1}{2}$, on retrouve $(\frac{1}{4}, \frac{1}{2}, \frac{1}{4})$, conforme à la question 6. Et
$\sum_{\ell=0}^{n} P(J_{2} = \ell) = (p_{1}p_{2} + 1 - p_{1}p_{2})^{n} = 1$.

**Commentaire du correcteur.** C'est la question technique de la partie II; elle se joue sur trois
gestes : (i) scinder $p_{1}^{i}$ en $p_{1}^{\ell}p_{1}^{i-\ell}$ pour faire apparaître $(p_{1}p_{2})^{\ell}$ ; (ii) poser le changement d'indice
proprement, en précisant l'ensemble décrit par le nouvel indice; (iii) reconnaître le binôme et surtout
simplifier $p_{1}(1 - p_{2}) + 1 - p_{1} = 1 - p_{1}p_{2}$, ligne que beaucoup de copies laissent non factorisée et qui
empêche alors d'identifier la loi. Le résultat, très parlant, est que deux filtres successifs indépendants
équivalent à un filtre unique de probabilité $p_{1}p_{2}$.

**Question 9**

**Stratégie.** Lire le code comme la traduction exacte du conditionnement de 8.2, puis conclure
par la formule des probabilités totales.
**Rédaction.** La ligne 2, `i = rd.binomial(n, p1)`, simule une variable de loi $\mathcal{B}(n,p_{1})$, c'està-dire, d'après la question 5, le nombre $J_{1}$ de jacinthes ayant atteint vingt centimètres. La ligne

3 renvoie ensuite une réalisation d'une loi $\mathcal{B}($ `i`$,p_{2})$, qui est exactement la loi conditionnelle de $J_{2}$
sachant $(J_{1} =$ `i`$)$ obtenue en 8.2.
Notons $M$ la variable aléatoire renvoyée par `mystere1(n, p1, p2)`. Par construction, $P(M =$
a $\ell$ u $\vert$ `i` sy $=$ stè $i$ m$) =$ e c $\bigl(o_{\ell}^{i}$ m $\bigr)pp_{2}^{\ell}$ l $($ e $1$ t$-($ `i` $p=_{2})^{i}i^{-})^{\ell}$ pour, $M0 \leq$ a $\ell$ la $\leq$ m $i$,êmdoenlco,ipqaurela $J$ fo:rmule des probabilités totales appliquée

$0\leq i\leq n 2$
$P(M = \ell) = \sum_{i=\ell}^{n}\bigl(ni\bigr)p_{1}^{i}(1 - p_{1})^{n-i}\bigl(\ell i\bigr)p_{2}^{\ell}(1 - p_{2})^{i-\ell} = P(J_{2} = \ell).$

`mystere1(n,p1,p2)` simule et renvoie $J_{2} \hookleftarrow\rightarrow \mathcal{B}(n,p_{1}p_{2})$
$\square$

**Commentaire du correcteur.** L'énoncé insiste : « on justifiera avec soin ». Il ne suffit donc pas
de dire « ça simule $J_{2}$ » : il faut identifier la ligne 2 comme la simulation de $J_{1}$, la ligne 3 comme celle
de la loi conditionnelle de $J_{2}$ sachant $J_{1}$, et conclure par les probabilités totales — c'est la question
8.3 relue à l'envers. Noter au passage la subtilité informatique : à la ligne 3, le premier argument de
`rd.binomial` est lui-même aléatoire, ce qui est parfaitement licite en Python et constitue justement
le mécanisme de la « somme aléatoire » étudiée dans tout le sujet.

**Question 10.1**

**Stratégie.** Construire explicitement le modèle avec $2n$ variables de Bernoulli indépendantes,
puis réordonner les floraisons selon un ordre qui ne dépend que des hauteurs; l'indépendance des
deux blocs fait le reste.
**Rédaction.** Modélisons l'expérience par $2n$ variables aléatoires $H_{1},...,H_{n},F_{1},...,F_{n}$ mutuell $F$ de $a_{i}$ mn $\hookleftarrow\rightarrow$ ecnet $\mathcal{B}$ eni $($ n $p$ td $r_{2}$ e$)$ éplienendbdilqoauncetdeqesu,s'oehlùaleu $H$ tee $s^{i}$ ut $\hookleftarrow\rightarrow$ raspet $\mathcal{B}$ te $($ c $p$ à $e^{1}$ lfl$)$ ueiiundrdeirisq $($ ufl $A$ e $o_{2}$ rq$)$ aui;selo'nilnasdepéspltaenn $($ t $A$ dea $i)$ n.cfrAealdnoecrshsi $n$ t plelasnetueisl edset h $(A$ a $u_{3}$ t$)$ e,ul'rin $($ d $Aé^{1}$ p$)$ enet-

$4$
$J_{1} = \sum_{i=1}^{n}H_{i}, J_{2} = \sum_{i=1}^{n}H_{i}F_{i}.$

Réindexation. Pour $\omega \in \Omega$, notons $\sigma_{\omega}$ la permutation de $\{1,...,n\}$ qui range d'abord, par ordre croissant d'indice, les plantes telles que $H_{i}(\omega) = 1$, puis les autres. Ainsi $\sigma_{\omega}(1),...,\sigma_{\omega}(J_{1}(\omega))$ énumère
exactement les plantes retenues. Posons

$X_{k}(\omega) = F_{\sigma\omega(k)}(\omega), k \in \{1,...,n\}.$

Par construction, $H_{\sigma\omega(k)}(\omega) = 1$ pour $k \leq J_{1}(\omega)$ et $0$ sinon, donc

$J_{2}(\omega) = \sum_{i=1}^{n}H_{i}(\omega)F_{i}(\omega) = \sum_{k=1}^{n}H_{\sigma\omega(k)}(\omega)F_{\sigma\omega(k)}(\omega) = \sum_{k=1}^{J1(\omega)}X_{k}(\omega),$

la somme étant vide (donc nulle) si $J_{1}(\omega) = 0$, conformément à la convention de l'énoncé. On a bien
$J_{2} = \sum_{k=1}^{J1} X_{k}$.

Loi et indépendance. La permutation $\sigma_{\omega}$ ne dépend que de $(H_{1}(\omega),...,H_{n}(\omega))$. Fixons $h =$
$($ tmi $h$ o $e^{1}$ nn$,$ t$.\sigma.$ fi$.$ ex$,$ sé $ht^{n}$ du$)$ un $\in$ evpe $\{$ ce $0$ tr$,$ em $1$ u $\}$ u $r^{n}$ t $($ a $F$ tteilo$,$ n$.$ q$.$ ud$.$ eé$,$ t $FP$ er $($ m$)H$,ilne $=$ iqsut $h$ ee$)$ l $\sigma>e_{h}$ s,t $0$ eitn: d $($ c $X$ éop $n_{1}$ ed$,$ ni$.$ td$.$ i$.$ ao$,$ nn $X$ tn $e_{n}$ dl$)$ ule $=$ mble $($ on $F$ c $t_{\sigma}d_{h}$ à $e_{(1}$ s $(_{)}H,H.^{1}.,$.$..,$ D$.F.o_{\sigma},n_{h}Hc_{(n},_{)}^{n}$ c $\right)$ o $=$ ensdt $h$ itu,inolanrnépeaelrrlremamnuegtnaet--

$1 n i$
à $(H_{1},...,H_{n}) = h$, les variables $X_{1},...,X_{n}$ sont indépendantes de loi $\mathcal{B}(p_{2})$ — et cette loi conditionnelle ne dépend pas de $h$. Par la formule des probabilités totales, pour tout $(x_{1},...,x_{n}) \in \{0,1\}^{n}$
et tout $i$ : $n$
$P\bigl(X_{1} = x_{1},...,X_{n} = x_{n}, J_{1} = i\bigr) = P(J_{1} = i)_{k}\prod_{2}^{x}_{=1}p k(1 - p_{2})^{1-x_{k}}.$

Autrement dit $X_{1},...,X_{n}$ sont indépendantes, de loi $\mathcal{B}(p_{2})$, et les $n + 1$ variables $X_{1},...,X_{n},J_{1}$
sont indépendantes.

$J_{2} = \sum_{k=1}^{J1}X_{k}, X_{k} \hookleftarrow\rightarrow \mathcal{B}(p_{2}), (X_{1},...,X_{n},J_{1})$ indépendantes

$\square$

**Commentaire du correcteur.** C'est la question la plus délicate de la partie II, et elle est de
nature modélisatrice : il s'agit de justifier qu'on peut renuméroter les plantes sans casser l'indépendance. Le point crucial, souvent escamoté, est que la renumérotation $\sigma_{\omega}$ ne dépend que des hauteurs,
donc n'apporte aucune information sur les floraisons; c'est là, et là seulement, que sert $(A_{4})$. Une
copie qui écrit seulement « on renumérote les plantes, donc $J_{2} = \sum_{k\leq J1} X_{k}$ » obtient l'égalité mais
pas l'indépendance, qui est pourtant l'hypothèse dont la question 10.2 a besoin (la formule admise
$G_{J2} = G_{J1} \circ G_{X1}$ est fausse sans elle). Un contre-exemple éclairant : si l'on posait $X_{k} = F_{k}$ sans
réordonner, on aurait $\sum_{k\leq J1} X_{k} /= J_{2}$ en général.

**Question 10.2**

**Stratégie.** Calculer $G_{X1}$ par la question 2 avec $n = 1$, $G_{J1}$ par les questions 2 et 5, et composer.
**Rédaction.** La variable $X_{1}$ suit $\mathcal{B}(p_{2}) = \mathcal{B}(1,p_{2})$; d'après la question 2 avec $n = 1$ :

$\forall t \in [0,1], G_{X1}(t) = p_{2}t + 1 - p_{2}.$

La variable $J_{1}$ suit $\mathcal{B}(n,p_{1})$ (question 5); d'après la question 2 :

$\forall u \in [0,1], G_{J1}(u) = (p_{1}u + 1 - p_{1})^{n}.$

Comme $G_{X1}(t) \in [0,1]$ pour $t \in [0,1]$ (question 1.4), la composée a bien un sens et, en admettant
$G_{J2} = G_{J1} \circ G_{X1}$ :

$G_{J2}(t) = \bigl(p_{1}(p_{2}t + 1 - p_{2}) + 1 - p_{1}\bigr)^{n} = \bigl(p_{1}p_{2} t + p_{1} - p_{1}p_{2} + 1 - p_{1}\bigr)^{n}.$

$\forall t \in [0,1], G_{J2}(t) = \bigl(p_{1}p_{2} t + 1 - p_{1}p_{2}\bigr)^{n}$

$\square$

l'esp **V** ér **é** a **r** n **ifi** ce **ca** d **t**' **i** u **o** n **n** e**.** lo $Gi_{J}\mathcal{B}_{2}\left(1n),p=p(p)._{1}p_{2} + 1 - p_{1}p_{2})^{n} = 1$, et $G_{J2}^{\prime}(1) = np_{1}p_{2} = E(J_{2})$, cohérent avec

$1 2$
**Commentaire du correcteur.** Le calcul est court; le point à ne pas manquer est la simplification $p_{1} - p_{1}p_{2} + 1 - p_{1} = 1 - p_{1}p_{2}$. On peut ajouter une remarque de méthode : la formule
$G_{J2} = G_{J1} \circ G_{X1}$, admise ici, est le théorème de composition des fonctions génératrices pour une
somme aléatoire, et c'est le mécanisme réutilisé en partie III sous la forme $a_{j+1} = G_{D}(a_{j})$ (question
25.3). Vérifier $G(1) = 1$ coûte une ligne et détecte immédiatement une erreur de signe.

**Question 10.3**

**Stratégie.** Comparer $G_{J2}$ à la fonction génératrice d'une binomiale (question 2) et conclure par
l'unicité de la question 4.
**Rédaction.** Soit $Z$ une variable aléatoire de loi $\mathcal{B}(n,p_{1}p_{2})$ (une telle variable existe, $p_{1}p_{2} \in]0,1[$).
D'après la question 2, $G_{Z}(t) = (p_{1}p_{2} t + 1 - p_{1}p_{2})^{n}$ pour tout $t \in [0,1]$, donc $G_{J2} = G_{Z}$ sur $[0,1]$
d'après 10.2. Or $J_{2}$ et $Z$ sont toutes deux à valeurs dans $\{0,1,...,n\}$ : $J_{2}$ compte des plantes parmi
les $n$ initiales, $Z$ suit une binomiale de taille $n$. La question 4 (avec $m = n$) s'applique et donne
l'égalité des lois :
$J_{2} \hookleftarrow\rightarrow \mathcal{B}(n,p_{1}p_{2})$

$\square$

**Commentaire du correcteur.** Toute la valeur de cette question tient dans la vérification des
hypothèses de la question 4 : les deux variables doivent être à valeurs dans un même $\{0,...,m\}$.
L'omettre, c'est utiliser un théorème hors de son domaine. On mesure ici le gain de la méthode : la
question 8.5 demandait une double somme et un changement d'indice, la voie génératrice tient en
cinq lignes.

**Question 11.1**

**Stratégie.** Traduire « retenue » par l'intersection de deux événements indépendants.
**Rédaction.** Fixons une plante, disons la plante numéro $i$, et notons $C_{i}$ l'événement « elle atteint
vingt centimètres » et $\Phi_{i}$ l'événement « elle fleurit ». La plante est finalement retenue si et seulement
si $C_{i} \cap \Phi_{i}$ est réalisé. D'après $(A_{1})$, $P(C_{i}) = p_{1}$ ; d'après $(A_{2})$, $P(\Phi_{i}) = p_{2}$ ; d'après $(A_{4})$, la capacité
à fleurir est indépendante de la phase de croissance, donc $C_{i}$ et $\Phi_{i}$ sont indépendants et

$P(C_{i} \cap \Phi_{i}) = P(C_{i})P(\Phi_{i}) = p_{1}p_{2}$

$\square$

**Commentaire du correcteur.** Trois lignes, deux points : citer $(A_{4})$ pour l'indépendance (sinon
on n'a pas le droit de multiplier) et citer $(A_{1}),(A_{2})$ pour les valeurs. La faute serait d'écrire $P(C_{i} \cap$
$\Phi_{i}) = p_{1}p_{2}$ sans un mot sur l'indépendance : c'est exactement le genre d'automatisme que l'épreuve
cherche à débusquer.

**Question 11.2**

**Stratégie.** Nouveau schéma de Bernoulli, cette fois à $n$ épreuves de paramètre $p_{1}p_{2}$.
**Rédaction.** Pour $i \in \{1,...,n\}$, notons $R_{i}$ l'indicatrice de l'événement « la plante $i$ est finalem $(A$ en$)$ t, rleetsevnaureia»bl:eds' $R$ apr$,$ è$.$ s$..$ 1$,$ 1 $R$.1, $R$ s $o_{i}$ n $\hookleftarrow\rightarrow$ t in $\mathcal{B}$ d $($ é $pp_{1}$ e $pn_{2}$ d$)$.anLteess.coOmrp $J$ ort $=$ ements d $R$ es c $n$ omplpantetelseéntoamntbirneddépeepnldaanntetss
$3 1 n 2 \sum_{i=1}^{n} i$
retenues : c'est le nombre de succès dans un schéma de $n$ épreuves de Bernoulli identiques et indépendantes de paramètre $p_{1}p_{2}$. Donc
$J_{2} \hookleftarrow\rightarrow \mathcal{B}(n,p_{1}p_{2})$
$\square$

**Commentaire du correcteur.** Troisième démonstration du même résultat, et de loin la plus
courte : c'est la morale de la partie II, un tri en deux étapes indépendantes se comporte comme un
tri unique. Le correcteur attend qu'on note ce que cette voie ne montre pas : elle donne la loi de $J_{2}$
mais efface la structure de somme aléatoire, qui était l'objet d'étude et qui, elle, se généralise à la
partie III où le nombre de « plantes » n'est plus fixé à $n$.

**Question 12**

**Stratégie.** Reconnaître dans le code la troisième modélisation (question 11) : une seule boucle,
deux tirages par plante, comptage des doubles succès.
**Rédaction.** À chaque tour de la boucle (ligne 3), la fonction traite une plante et effectue deux
tirages indépendants : `hauteur_i` est une réalisation d'une loi $\mathcal{B}(p_{1})$ (indicatrice de « la plante atteint
v«inlagtplcaenntteimflèeturreist »»,, hhyyppootthhèèssee $\left(AA_{2}^{1}\right)$));etce `f` s `l` d `o` e `r` u `a` x `is` a `o` p `n` p `_` e `i` lsusnueccreésasliifssatàio `r` n `d.` d `b`'u `i` n `n` e `om` lo `i` i `al` $\mathcal{B}($ s $po^{2}$ n$)$ t(iinnddéipcaetnrdicaentdse,

ce qui traduit $(A_{4})$. Le test de la ligne 6 incrémente `aux` si et seulement si les deux indicatrices valent
$1$, c'est-à-dire si la plante est finalement retenue, événement de probabilité $p_{1}p_{2}$ (question 11.1). Les
$n$ tours de boucle sont indépendants, ce qui traduit $(A_{3})$.

La valeur renvoyée est donc $\sum_{i=1}^{n} R_{i}$ avec $R_{i}$ indépendantes de loi $\mathcal{B}(p_{1}p_{2})$, c'est-à-dire une
réalisation de $J_{2}$ :

`mystere2(n,p1,p2)` simule et renvoie $J_{2} \hookleftarrow\rightarrow \mathcal{B}(n,p_{1}p_{2})$

$\square$

**Commentaire du correcteur.** `mystere1` et `mystere2` simulent la même loi par deux mécanismes différents : le premier suit le conditionnement (questions 8 et 10), le second le tri simultané
(question 11). Une bonne copie souligne cette équivalence et compare les coûts : `mystere1` fait deux
appels à `rd.binomial` quel que soit $n$, alors que `mystere2` en fait $2n$; `mystere1` est donc bien plus
efficace, au prix de l'utilisation du résultat théorique de la question 9. Différence notable aussi avec
la fonction `J2` de la question 7 : celle-ci ne tire la floraison que pour les plantes retenues (en moyenne
$np_{1}$ tirages), tandis que `mystere2` la tire pour toutes — le résultat est le même en loi, ce qui est
précisément la traduction algorithmique de $(A_{4})$.
## Partie III. Sommes aléatoires : un second modèle

**Lecture du modèle**

Le modèle est un processus de branchement : une euglène au jour $0$, chaque individu vivant au
jour $j$ engendre $D_{j,k}$ descendants et meurt, d'où $N_{j+1} = \sum_{k=1}^{N_{j}} D_{j,k}$. C'est la somme aléatoire de
la partie II, mais itérée : le nombre de termes de la somme est lui-même la valeur précédente du
processus.

1 3 4 3

3 2 1 0 1 1 1 0 1 2 0

0 1 0 0 0 4 0 1 2 0 0 0

Les quatre expériences $\omega1,\omega2,\omega3,\omega4$ de l'énoncé, redessinées. Chaque nœud porte son nombre de descendants; par
exemple $N1(\omega1) = 1$, $N2(\omega1) = 3$, $N3(\omega1) = 1$, tandis que $N3(\omega4) = 0$ (extinction).

**Question 13**

**Stratégie.** Traduire chaque hypothèse formelle en une phrase de biologie des populations.

**Rédaction.**
— $(H_{3})$ : toutes les $D_{j,k}$ ont la loi de $D$. La fécondité est homogène : elle ne dépend ni de l'individu
considéré (numéro $k$), ni de la date (jour $j$), ni de la taille de la population à cet instant. Toutes les
euglènes se reproduisent selon la même loi de probabilité, du premier au dernier jour — le milieu
est supposé stable et les individus interchangeables (ce qui est cohérent avec la reproduction
strictement asexuée, donc clonale).
— $(H_{5})$ : $D_{j,k}$ est à valeurs dans $\{0,...,m\}$. La fécondité individuelle est bornée : aucune euglène ne
peut engendrer plus de $m$ descendants en une journée. C'est une contrainte physiologique réaliste
(durée du cycle de division, ressources d'un individu), et c'est elle qui rendra $G_{D}$ polynomiale,
donc tous les raisonnements de dérivation possibles.
— $(H_{6})$ : la famille $(D_{j,k})$ est indépendante. Les euglènes se reproduisent sans interaction : le
nombre de descendants d'un individu n'est influencé ni par celui de ses contemporaines (pas de
compétition pour la lumière ou la matière organique, pas de coopération), ni par l'histoire passée
de la lignée (pas d'hérédité de la fécondité, pas d'effet de mémoire du milieu). Autrement dit la
population n'exerce aucune rétroaction sur elle-même.

$\square$

**Commentaire du correcteur.** Question de modélisation pure, donc question où l'on perd des
points en restant formel (« $(H_{6})$ signifie que les variables sont indépendantes » ne dit rien). Il faut
nommer le phénomène biologique nié par chaque hypothèse : compétition et densité-dépendance
pour $(H_{6})$, variabilité individuelle et saisonnalité pour $(H_{3})$, fécondité illimitée pour $(H_{5})$. C'est la
question 19 qui exploitera cette lecture critique.

**Question 14**

**Stratégie.** Écrire la relation de récurrence au rang $j = 0$ et utiliser $N_{0} = 1$.
**Rédaction.** Par définition du processus et puisque $N_{0} = 1$ :

$N_{1} = \sum_{k=1}^{N0}D_{0,k} = \sum_{k=1}^{1}D_{0,k} = D_{0,1}.$

Or, d'après $(H_{3})$, $D_{0,1}$ et $D$ suivent la même loi. Comme $N_{1} = D_{0,1}$ (égalité de variables aléatoires,
pas seulement égalité en loi), $N_{1}$ et $D$ suivent la même loi :

$N_{1}$ et $D$ suivent la même loi $: \forall n \in \mathbb{N}, P(N_{1} = n) = p_{n}$

$\square$

**Commentaire du correcteur.** Question courte mais qui doit être écrite : la transitivité «
$N_{1} = D_{0,1}$ et $D_{0,1} \sim D$ donc $N_{1} \sim D$ » est le petit pas logique attendu. Ce résultat est réutilisé en
25.1, où le système complet employé est $(N_{1} = n)_{n\in S}$ avec $P(N_{1} = n) = p_{n}$ : sans la question 14,
cette identification est injustifiée.

**Question 15**

**Stratégie.** Récurrence sur $j$, en majorant chaque terme de la somme par $m$.
**Rédaction.** Montrons par récurrence sur $j \in \mathbb{N}$ la propriété $\mathcal{P}(j)$ : « $N_{j}$ est à valeurs dans
$\{0,1,...,m^{j}\}$ ».
Initialisation. $N_{0} = 1$ et $m^{0} = 1$ : $N_{0}$ est à valeurs dans $\{0,1\} = \{0,...,m^{0}\}$. $\mathcal{P}(0)$ est vraie.
Hérédité. Supposons $\mathcal{P}(j)$ vraie et soit $\omega \in \Omega$. Alors $0 \leq N_{j}(\omega) \leq m^{j}$ et

$N_{j+1}(\omega) = \sum_{k=1}^{N_{j}(\omega)}D_{j,k}(\omega).$

Cette somme comporte $N_{j}(\omega)$ termes, tous compris entre $0$ et $m$ d'après $(H_{5})$. Donc $N_{j+1}(\omega) \geq 0$
et
$N_{j+1}(\omega) \leq N_{j}(\omega) \times m \leq m^{j} \times m = m^{j+1},$

lDaecponluvsen $N$ tion $($ d $\omega$ e$)$ s $\in$ om $\mathbb{N}$ mcoemvmidee sdoomnnmaentd' $N$ e $n_{j}t_{+}$ i $e_{1}$ r $($ s $\omega$.$)$ D $=$ on $0$ cs $\mathcal{P}$ i $(Nj_{j}+(\omega1\right)=$ est $0$,vcraeieq.ui est bien dans l'intervalle.
$j+1$

$\forall j \in \mathbb{N}, N_{j}$ est à valeurs dans $\{0,1,...,m^{j}\}$

$\square$

**Commentaire du correcteur.** La récurrence est immédiate mais l'énoncé attend qu'on la
rédige : c'est ce résultat qui garantit que les systèmes complets utilisés en 18.2 et 18.3 sont finis,
donc que toutes les interversions de sommes qui suivent sont licites sans théorème de sommation
par paquets. Ne pas oublier de traiter le cas de la somme vide, seul cas où l'inégalité $N_{j+1} \leq mN_{j}$
pourrait sembler problématique.

**Question 16**

**Stratégie.** Traduire directement $(H_{4})$.
**Rédaction.** D'après $(H_{4})$, $D$ est à valeurs dans $\{0,1,...,m\}$, donc pour tout $n > m$ l'événement
$(D = n)$ est vide et $p_{n} = P(D = n) = 0$ : un tel $n$ n'appartient pas à $S$. Ainsi $S \subset \{0,1,...,m\}$.
D'autre part, toujours d'après $(H_{4})$, $p_{m} = P(D = m) > 0$, donc $m \in S$.

$S \subset \{0,1,...,m\}$ et $m \in S$

En particulier $S$ est un ensemble fini non vide, de plus grand élément $m$. $\square$

**Commentaire du correcteur.** Question de lecture d'hypothèse, à ne pas survoler : la conclusion
« $m = maxS$ » resservira en 27.2 et 27.3, où l'on a besoin de $p_{m} > 0$ avec $m \geq 2$ pour obtenir la
stricte convexité de $G_{D}$ et l'inégalité $p_{1} < 1$. C'est aussi ce qui permet en 25.3 de remplacer $\sum_{n\in S}$
par $\sum_{n=0}^{m}$ sans changer la somme.

**Question 17.1**

**Stratégie.** Dessiner l'arbre à deux niveaux correspondant à chaque liste de valeurs.
**Rédaction.** L'événement $A_{1}$ signifie : l'euglène initiale engendre $4$ descendants, qui engendrent
respectivement $0$, $2$, $1$ et $0$ descendants. L'événement $A_{2}$ : l'euglène initiale engendre $3$ descendants,
qui n'engendrent aucun descendant.

4 3

0 2 1 0 0 0 0

À gauche l'événement $A1$ : $N1 = 4$ puis $N2 = 0+2+1+0 = 3$. À droite l'événement $A2$ : $N1 = 3$ puis $N2 = 0+0+0 = 0$,
la population est éteinte au jour 2.

$\square$

**Commentaire du correcteur.** Le seul risque est de mal lire l'indexation : $D_{0,1}$ est le nombre
de descendants de l'unique euglène du jour $0$, donc l'étiquette de la racine ; $D_{1,k}$ étiquette le $k$-ième
nœud du niveau $1$. Il faut aussi noter que $A_{1}$ et $A_{2}$ ne décrivent l'expérience que jusqu'au jour $2$ : ce
sont des événements portant sur les deux premières générations, ce qui est exactement ce qui permet
d'écrire leur probabilité comme un produit fini en 17.2 et de conditionner par eux en 20.

**Question 17.2**

**Stratégie.** Intersection d'événements portant sur des variables indépendantes $(H_{6})$, chacune de
loi celle de $D (H_{3})$.
**Rédaction.** Les variables $D_{0,1},D_{1,1},D_{1,2},D_{1,3},D_{1,4}$ sont indépendantes d'après $(H_{6})$ (leurs
couples d'indices sont deux à deux distincts) et chacune suit la loi de $D$ d'après $(H_{3})$, donc $P(D_{j,k} =$
$n) = p_{n}$. D'où

$P(A_{1}) = P(D_{0,1} = 4)P(D_{1,1} = 0)P(D_{1,2} = 2)P(D_{1,3} = 1)P(D_{1,4} = 0) = p_{4} p_{0} p_{2} p_{1} p_{0},$

$P(A_{2}) = P(D = 3)P(D = 0)P(D = 0)P(D = 0) = p_{3} p_{0}^{3}.$
$\frac{0,1 1,1 1,2 1,3}{P(A ) = p^{2} p p p et P(A ) = p^{3} p}$

$1 0 1 2 4 2 0 3$
$\square$

**Commentaire du correcteur.** Il faut citer $(H_{6})$ et $(H_{3})$ : la première autorise le produit, la
seconde identifie chaque facteur à un $p_{n}$. Attention à ne pas oublier que $p_{0}$ apparaît deux fois dans
$P(A_{1})$ (les descendants numéros 1 et 4 sont tous deux stériles) et trois fois dans $P(A_{2})$ : l'exposant
est le nombre de nœuds portant l'étiquette correspondante.

**Question 17.3**

**Stratégie.** Un produit de réels strictement positifs est strictement positif; l'hypothèse
$\{0,1,2,3,4\} \subset S$ donne la positivité de chaque facteur.
**Rédaction.** Par hypothèse $\{0,1,2,3,4\} \subset S$, donc par définition de $S$ : $p_{0} > 0$, $p_{1} > 0$, $p_{2} > 0$,
$p_{3} > 0$ et $p_{4} > 0$. Comme un produit fini de réels strictement positifs est strictement positif,

$P(A_{1}) = p_{0}^{2}p_{1}p_{2}p_{4} > 0$ et $P(A_{2}) = p_{0}^{3}p_{3} > 0$

$\square$

**Commentaire du correcteur.** Question à une ligne, mais indispensable : c'est elle qui rend
ilpmiceirptmeosseetle $m$ ls'apr $\geq$ grou $4$ bmapebanirltiltadés'quucnoeicnsitdtiéoitnidoe1n6n1.e7l.l4e.s O $P$ n $(E$ r $e^{0}$ m $\vert$ a $A$ r $q^{1})$ ueerta $P$ a $($ u $Ep^{0}$ a $\vert$ ss $Aa^{2}$ g$)$ e dqeuelal'qhuyepsottiohnès2e0 $\{$, $0$ e$,$ t $1,$ c $2$'e$,$ s $3$ t$,$ e $4$ l $\}$ le $\subset$ qu $S$ i

**Question 17.4**

**Stratégie.** Calculer $N_{2}$ sur $A_{1}$ : la valeur est constante, ce qui donne l'inclusion; l'unicité vient
de l'incompatibilité des événements $(N_{2} = n)$ et de $P(A_{1}) > 0$.
**Rédaction.** Existence. Soit $\omega \in A_{1}$. Alors $N_{1}(\omega) = D_{0,1}(\omega) = 4$ (question 14), puis

$N_{2}(\omega) = \sum_{k=1}^{N1(\omega)}D_{1,k}(\omega) = D_{1,1}(\omega) + D_{1,2}(\omega) + D_{1,3}(\omega) + D_{1,4}(\omega) = 0 + 2 + 1 + 0 = 3.$

Donc $\omega \in (N_{2} = 3)$, et $A_{1} \subset (N_{2} = 3)$ : l'entier $n = 3$ convient.
Unicité. Supposons $A_{1} \subset (N_{2} = n)$ et $A_{1} \subset (N_{2} = n^{\prime})$ avec $n /= n^{\prime}$. Alors $A_{1} \subset (N_{2} = n)\cap(N_{2} =$
$n^{\prime}) = \varnothing$, donc $P(A_{1}) = 0$, ce qui contredit la question 17.3. Donc $n$ est unique.

$n = 3$ est l'unique entier tel que $A_{1} \subset (N_{2} = n)$

$\square$

**Commentaire du correcteur.** L'existence est un calcul de trois lignes; c'est l'unicité qui
distingue les copies, et l'argument correct est celui de la non-vacuité de $A_{1}$ (garantie par 17.3), pas
un vague « c'est évident ». Noter que l'ordre des étiquettes compte pour définir $A_{1}$, mais pas pour
la valeur de $N_{2}$, qui n'est que leur somme : c'est exactement pourquoi $(N_{2} = 3)$ est strictement plus
gros que $A_{1}$, objet de la question suivante.

**Question 17.5**

**Stratégie.** Exhiber un événement de probabilité strictement positive, inclus dans $(N_{2} = 3)$ et
incompatible avec $A_{1}$.
**Rédaction.** Posons

$B = (D_{0,1} = 3, D_{1,1} = 1, D_{1,2} = 1, D_{1,3} = 1).$

(a) Sur $B$ on a $N_{1} = 3$ puis $N_{2} = 1 + 1 + 1 = 3$, donc $B \subset (N_{2} = 3)$.

(b) $A_{1} \cap B = \varnothing$ : sur $A_{1}$ on a $D_{0,1} = 4$ et sur $B$ on a $D_{0,1} = 3$, valeurs incompatibles.

(c) Comme en 17.2 et 17.3, $P(B) = p_{3} p_{1}^{3} > 0$ puisque $p_{1} > 0$ et $p_{3} > 0$.

Les événements $A_{1}$ et $B$ étant incompatibles et tous deux inclus dans $(N_{2} = 3)$, la croissance et
l'additivité de la probabilité donnent

$P(N_{2} = 3) \geq P(A_{1} \cup B) = P(A_{1}) + P(B) > P(A_{1}),$

la dernière inégalité étant stricte car $P(B) > 0$.

$P(A_{1}) < P(N_{2} = 3)$

$\square$

**Commentaire du correcteur.** L'inclusion $A_{1} \subset (N_{2} = 3)$ ne donne que l'inégalité large :
pour la rendre stricte il faut exhiber un « témoin », et n'importe quelle autre configuration d'arbre
totalisant $3$ petits-enfants convient (par exemple $D_{0,1} = 1$, $D_{1,1} = 3$, dont la probabilité $p_{1}p_{3}$ est
également non nulle). L'erreur classique est d'invoquer « l'inclusion est stricte donc l'inégalité est
stricte » : c'est faux en probabilité, une inclusion stricte d'événements n'entraîne pas une inégalité
stricte des probabilités (la différence peut être négligeable). Il faut minorer la différence par la
probabilité non nulle d'un événement précis.

**Question 18.1**

**Stratégie.** Montrer que $N_{j}$ est une fonction des $D_{i,k}$ pour $i < j$ uniquement, puis appliquer le
lemme des coalitions à la famille indépendante $(H_{6})$.
une **R** fo **é** n **d** c **a** ti **c** o **t** n **io** ( **n** d**.** étÉertampieni1ste:) $Nd_{j}$ e nlae fdaémpeilnledfiqnuiee $\bigl($ d $D$ u pa $\bigr)$ ssé. Montrons p.aCr 'reésctuvrrraeni cpeousurr $jj=$ q $0$ ue( $NN_{j}=$ es $1$ t
$i,k 0\leq i\leq j-1,1\leq k\leq m^{i} 0$
est constante, la famille étant vide). Si c'est vrai au rang $j$, alors, d'après la question 15, $N_{j}$ est à
valeurs dans $\{0,...,m^{j}\}$ et

$N_{j+1} = \sum_{k=1}^{N_{j}}D_{j,k} = \sum_{k=1}^{m^{j}}1_{\{k\leq N_{j}\}} D_{j,k},$

qui est bien une fonction de $N_{j}$ (donc du passé strict de $j$) et de $D_{j,1},...,D_{j,m}j$ : la propriété est
vraie au rang $j + 1$.
Étape 2 : indépendance. D'après $(H_{6})$, la famille $(D_{i,k})_{(i,k)\in\mathbb{N}\times\mathbb{N}}\ast$ est indépendante. Considérons
les $m^{j} + 1$ « paquets » deux à deux disjoints

$\mathcal{C}_{0} = \bigl\{D_{i,k} ; 0 \leq i \leq j - 1\bigr\}, \mathcal{C}_{1} = \{D_{j,1}\}, ..., \mathcal{C}_{m}j = \{D_{j,m}j\}.$

Le lemme des coalitions assure que des fonctions de paquets disjoints d'une famille indépendante
sont indépendantes. Or $N_{j}$ est une fonction du paquet $\mathcal{C}_{0}$ (étape 1) et $D_{j,k}$ est (trivialement) une
fonction du paquet $\mathcal{C}_{k}$. Donc

les $m^{j} + 1$ variables $D_{j,1},D_{j,2},...,D_{j,m}j,N_{j}$ sont indépendantes

$\square$

**Commentaire du correcteur.** Deux points sont attendus, et le premier est le plus souvent oublié : justifier que $N_{j}$ ne fait intervenir que des $D_{i,k}$ avec $i \leq j - 1$. L'astuce d'écriture
$\sum_{k=1}^{m^{j}} 1_{\{k\leq N_{j}\}}D_{j,k}$ rend la dépendance fonctionnelle explicite et évite l'écueil de la « somme à nombre
aléatoire de termes », qui n'est pas une expression fonctionnelle recevable telle quelle. Le second point
est de nommer le lemme des coalitions. Attention enfin à ne pas confondre indépendance mutuelle
(ce qui est demandé) et indépendance deux à deux.

**Question 18.2**

**Stratégie.** Probabilités totales avec le système complet $(N_{j} = \ell)_{0\leq\ell\leq m}j$, puis usage de 18.1 pour
« oublier » le conditionnement.
$\{0,.$ **R**$..$ **é**$,$ **d** $ma^{j}$ **c** $\}$ **t**, **io** d **n** o**.** ncSo $\bigl($ i $($ e $N$ n $t_{j} =j \in\ell)\bigr)\mathbb{N}_{0\leq}e_{\ell}t_{\leq m}n_{j}\in$ es $\{$ t $0$ u$,.$ n$..$ sy$,m$ st $è^{j+}m^{1}$ e $\}$.coDm'applerètsdl'aévqéuneesmtieonnts1.5L,a $Nf^{j}$ oremstulàe vdaelseuprrsobdaabnis-

lités totales (les termes pour lesquels $P(N_{j} = \ell) = 0$ étant comptés comme nuls) donne

$P(N_{j+1} = n) = \sum_{\ell=0}^{m^{j}}P(N_{j} = \ell)P_{(N_{j}=\ell)}(N_{j+1} = n).$

Fixons $\ell$ tel que $P(N_{j} = \ell) > 0$. Sur l'événement $(N_{j} = \ell)$, on a $N_{j+1} = \sum_{k=1}^{\ell} D_{j,k}$, donc

$P_{(N} =_{\ell)}(N_{j+1} = n) = \frac{k=1 j,k j}{P(N_{j} = \ell)}P\Bigl(\bigl(\sum^{\ell} D = n\bigr) \cap (N = \ell)\Bigr).$

$j$

Or la variable $\sum_{k=1}^{\ell} D_{j,k}$ est une fonction de $D_{j,1},...,D_{j,\ell}$, qui sont indépendantes de $N_{j}$ d'après la
question 18.1 (lemme des coalitions à nouveau) : les deux événements ci-dessus sont donc indépendants, et
$P_{(N_{j}=\ell)}(N_{j+1} = n) = P\Bigl(\sum_{k=1}^{\ell}D_{j,k} = n\Bigr).$

En reportant :
$P(N_{j+1} = n) = \sum_{\ell=0}^{m^{j}}P(N_{j} = \ell)P\Bigl(\sum_{k=1}^{\ell}D_{j,k} = n\Bigr)$

$\square$

**Commentaire du correcteur.** Le cœur de la question est le passage de la probabilité conditionnelle $P_{(N_{j}=\ell)}(N_{j+1} = n)$ à la probabilité non conditionnelle $P(\sum_{k\leq\ell} D_{j,k} = n)$ : c'est là, et
seulement là, que sert la question 18.1. Une copie qui écrit directement l'égalité sans mentionner
l'indépendance n'a rien démontré. Attention aussi au cas $\ell = 0$ : la somme est vide, la probabilité
vaut $1$ si $n = 0$ et $0$ sinon — le formalisme le gère automatiquement, mais le signaler montre qu'on
maîtrise la convention.

**Question 18.3**

**Stratégie.** Toutes les variables sont à valeurs dans des ensembles finis, donc admettent une
espérance; multiplier 18.2 par $n$, sommer et intervertir deux sommes finies.
**Rédaction.** Existence des espérances. $D$ est à valeurs dans $\{0,...,m\}$ (hypothèse $(H_{4})$), $N_{j}$
dans $\{0,...,m^{j}\}$ et $N_{j+1}$ dans $\{0,...,m^{j+1}\}$ (question 15) : ces trois variables sont à valeurs dans
des ensembles finis, donc les séries définissant leurs espérances sont des sommes finies et convergent.
Les trois espérances existent.
Calcul. En multipliant la relation de 18.2 par $n$ et en sommant pour $n$ de $0$ à $m^{j+1}$ (sommes
finies, l'interversion est licite) :

$E(N_{j+1}) = \sum_{n=0}^{m^{j+1}} nP(N_{j+1} = n) = \sum_{n=0}^{m^{j+1}} n\sum_{\ell=0}^{m^{j}}P(N_{j} = \ell)P\Bigl(\sum_{k=1}^{\ell}D_{j,k} = n\Bigr) = \sum_{\ell=0}^{m^{j}}P(N_{j} = \ell)\sum_{n=0}^{m^{j+1}} nP\Bigl(\sum_{k=1}^{\ell}D_{j,k} = n\Bigr).$

Pour $\ell$ fixé, la variable $T_{\ell} = \sum_{k=1}^{\ell} D_{j,k}$ est à valeurs dans $\{0,...,\ell m\} \subset \{0,...,m^{j+1}\}$, donc la
somme intérieure vaut exactement $E(T_{\ell})$. Par linéarité de l'espérance et puisque $E(D_{j,k}) = E(D)$

pour tout $k$ (hypothèse $(H_{3})$) :

$E(T_{\ell}) = \sum_{k=1}^{\ell}E(D_{j,k}) = \ell E(D).$

Ainsi
$E(N_{j+1}) = \sum_{\ell=0}^{m^{j}}P(N_{j} = \ell)\ell E(D) = E(D)\sum^{m^{j}}\ell P(N_{j} = \ell) = E(D)E(N_{j}).$

$\frac{\ell=0}{\forall j \in \mathbb{N}, E(N_{j+1}) = E(D)E(N_{j})}$

$\square$

**Commentaire du correcteur.** Trois pièges. D'abord, l'existence des espérances : elle est gratuite ici (variables à valeurs dans un ensemble fini) et il suffit de le dire, mais l'oublier fait perdre
le premier point de la question. Ensuite, l'interversion des deux sommes doit être justifiée par leur
finitude — c'est le service que rend la question 15. Enfin, la linéarité de l'espérance s'applique sans
hypothèse d'indépendance : citer $(H_{6})$ ici serait inutile (l'indépendance sert en 18.2, pas en 18.3).
Ce résultat est l'équation de croissance de Malthus en version stochastique.

**Question 18.4**

**Stratégie.** Suite géomé $\bigl($ trique $\bigr)$: récurrence immédiate à partir de 18.3.
**Rédaction.** La suite $E(N_{j}) j_{\in\mathbb{N}}$ est géométrique de raison $E(D)$ d'après 18.3, de premier
terme $E(N_{0}) = E(1) = 1$. Montrons la formule par récurrence. $E(N_{0}) = 1 = E(D)^{0}$ (avec la
convention $x^{0} = 1$, valable même si $E(D) = 0$). Si $E(N_{j}) = E(D)^{j}$, alors $E(N_{j+1}) = E(D)E(N_{j}) =$
$E(D) \cdot E(D)^{j} = E(D)^{j+1}$.
$\forall j \in \mathbb{N}, E(N_{j}) = E(D)^{j}$

$\square$

((rréégg **I** ii **n** mm **t** ee **e** s **r** suo **p** ru **r**-s **é** c-r **t** ci **a** rti **t** itq **i** i **o** uq **n** eu)e**.**,)Lr.eeLsteneopcmaorbnarsmetaèmnttroeyége $E$ na $($ l $D$ dà'e$)1$,usgnilo $E$ èmn $($ eb $D$ sr$)$ eév $=$ molo $1$ uye(erngégédoimemdeéetcsrrciiqetinuqdeumaen)et,nsettp:taeirlniednxdvpielvorissde $0$ us,siie $EE$ st $\left($ d $DD$ o $\right)$ n $><$ c l $11$ e

paramètre de contrôle du modèle — c'est lui qui départagera les questions 28 et 29.

**Question 19**

biol **S** og **t** i **r** q **a** u **t** e **ég** d **i**' **e** u**.** nCmoinliferounfitenri.la conclusion mathématique ( $E(N_{j}) \rightarrow +\infty$ géométriquement) à la réalité

ggéroamn **R** dé **é** etu **d** rir **a** q, **c** ua **t** e **i** v **o** e: **n** cle**.** $E$ nS $($ oi $D$ m $E)$ b $($ r $D=$ e$)$ m $2>$,oyoe $1$ nn, ddaél'oepurasgssl $E$ èen $($ e $1N$ s $0_{9}^{j}$ e$)$ sitn $=$ dmi $E$ vuil $($ dt $D$ iups$)$ l $i^{j}$ éen $\rightarrow$ pamr $+$ o $E$ y $\infty$ e $(D$ nnq$)$ eucaahnuadqbu $j$ oeu $\rightarrow$ jtoud $+$ r'.u $\infty$ Àn,mteittoriesc.edU'donerdefrateçeoldlnee

croissance est biologiquement intenable : les euglènes vivent dans un milieu de volume fini, où la
lumière, la matière organique et l'espace sont limités.
C'est l'hypothèse $(H_{6})$ qui est la première à devenir irréaliste : en supposant que toutes les variables $D_{j,k}$ sont indépendantes, on interdit toute interaction entre individus, donc toute compétition
pour les ressources et toute densité-dépendance. Or, dès que la population devient dense, la fécondité
individuelle chute (moins de lumière par individu, épuisement du milieu) : le nombre de descendants
d'une euglène devrait dépendre de $N_{j}$, ce qu'interdisent conjointement $(H_{6})$ et $(H_{3})$ (loi de $D_{j,k}$
indépendante de $j$ et de la taille de la population).
Conclusion : le modèle n'est pertinent que sur une phase initiale, tant que la population reste
petite devant la capacité d'accueil du milieu; au-delà, il faudrait le remplacer par un modèle à

f—cé'ecsoctnodnceicteéqrundieesnjausuisttvéee-mdléaepnsetunlidetesantdtrueaj(seducejteottiy,replaseoqloùugelisasttipioqonupedu)el,aolt'ùieoxn $E$ tir $($ ne $D$ cst $t^{j}i^{,}$ e $o^{k}$ np $\vert$ e $N$—t $i^{j}$ t$)$ eétd:uésdcuriéroeîcteàallvpeesa-crltà $N$ i, $r^{j}$ lde.seEhlnayrpqeouvteahsnètcsihoenes,d2eu0t

modèle restent défendables. $\square$

**Commentaire du correcteur.** Question ouverte, donc question où l'on récolte des points en
égdtééaopnmetnédptrariénqccuiese).),Iel(tifi(a)iuinit)omd(ii)mreeexprpolleuicrpiqthueéroniloacm'ecèsontnec $($ b $H$ luiosi$)$ looqnguiqmiupaeètohchuéemb.laiUétin(qceuoerme(mp $E$ éat $($ ri $N$ qti $u^{j}$ o$)$ en, $=$ dree $E$ sfis $($ no $D$ ud$)$ r$'^{j}$ caer $\rightarrow$ sgulim $+$ me $\infty$ itnét,escb,rioedniesnsvasuintecée-:

$6$
$E$ teex $($ mt $N$ in $e^{j}$ nc$)$ tti $\rightarrow$ olans $+$ ciet $\infty$ rutaatniino'eenmndpeeêscolhanetqpnuuaessllteciomonnetn2rta9d,l'ioecùxtot $\alpha$ iinrec $>$ sti:o $0$ lnaaplmorroesysqequnueneeslûaesrtmepodoy'êrettnérneeeppeaoxrspsuilbonsleéev.—éEnsepcm'éeersantntmcreaêrmienefidneeixetarèecst-

grande population.
## III.C. Calcul de la probabilité d'extinction : étude d'exemples

Dans toute cette sous-partie, on utilise le résultat admis (démontré en III.D) : $\alpha$ est la plus petite
solution dans $[0,1]$ de l'équation $G_{D}(t) = t$.

**Question 20**

**Stratégie.** Conditionner par la configuration des deux premières générations : après le jour $2$,
chacun des individus présents engendre une lignée indépendante, de même loi que la population issue
d'une unique euglène.
**Rédaction.** Cas de $A_{2}$. Sur $A_{2}$, $N_{2} = 0 + 0 + 0 = 0$ (question 17.1) : la population est déjà
éteinte au jour $2$. Or $(N_{2} = 0) \subset E_{0}$ puisque $E_{0}$ est la réunion des $(N_{j} = 0)$. Donc $A_{2} \subset E_{0}$, et

$P(E_{0} \vert A_{2}) = \frac{P(E_{0} \cap A_{2})}{P(A_{2})} = \frac{P(A_{2})}{P(A_{2})} = 1.$

Cas de $A_{1}$. Sur $A_{1}$, $N_{2} = 3$ (question 17.4). Notons, pour $k \in \{1,2,3\}$, $E^{(k)}$ l'événement « la
lignée issue de la $k$-ième euglène présente au jour $2$ finit par s'éteindre ». La population globale
s'éteint si et seulement si les trois lignées s'éteignent : $E_{0} \cap A_{1} = E^{(1)} \cap E^{(2)} \cap E^{(3)} \cap A_{1}$. Or,
d'après $(H_{3})$ et $(H_{6})$, chacune de ces trois lignées est un processus de branchement de même loi
que le processus initial issu d'une euglène unique, ces trois processus sont indépendants entre eux et
ientdépendants de $A_{1}$ (qui ne porte que sur les variables $D_{0,1}$ et $D_{1,k}$). Donc $P(E^{(k)} \vert A_{1}) = P(E_{0}) = \alpha$

$P(E_{\frac{0 1 1 1 1}{P(E \vert A ) = \alpha^{3} et P(E \vert A ) = 1 = \alpha^{0}}}\vert A ) = P(E^{(1)} \vert A )P(E^{(2)} \vert A )P(E^{(3)} \vert A ) = \alpha^{3}.$

$0 1 0 2$
$\square$

**Commentaire du correcteur.** C'est la première apparition de la propriété de branchement,
qui sera formalisée en 25.2 : conditionnellement au fait qu'il y a $n$ individus à une date donnée,
tout se passe comme si l'on avait $n$ copies indépendantes du processus initial, d'où une probabilité
d'extinction $\alpha^{n}$. Les deux réponses se lisent d'ailleurs sous la forme unique $\alpha^{N2}$, avec $\alpha^{0} = 1$. Deux
erreurs à éviter : répondre $\alpha^{4}$ pour $A_{1}$ (en comptant les individus du jour 1 et non ceux du jour 2
— mais l'information $A_{1}$ décrit précisément ce que ces quatre individus ont engendré, il faut donc
repartir du jour 2), et oublier de justifier l'indépendance des trois sous-lignées.

**Question 21.1**

**Stratégie.** Vérifier point par point les trois exigences de $(H_{4})$.

**Rédaction.** Ici $p_{0} = 1 - p$ et $p_{2} = p$, avec $p \in]0,1]$, tous les autres $p_{n}$ étant nuls (leur somme
vaut $p_{0} + p_{2} = 1$, donc les autres termes de la série sont nuls). Prenons $m = 2$ :
— $m = 2 \geq 2$;
— $D$ est à valeurs dans $\{0,2\} \subset \{0,1,2\} = \{0,...,m\}$;
— $P(D = m) = P(D = 2) = p_{2} = p > 0$ puisque $p \in]0,1]$.

L'hypothèse $(H_{4})$ est satisfaite avec $m = 2$
$\square$

**Commentaire du correcteur.** Question de vérification, où le seul risque est l'étourderie : il
faut bien noter que $p_{1} = 0$ ici (une euglène ne peut pas engendrer exactement un descendant), ce
qui est autorisé — $(H_{4})$ n'exige pas que tous les $p_{n}$ soient non nuls, seulement $p_{m} > 0$. Il faut aussi
justifier que les $p_{n}$ pour $n \geq 3$ sont nuls, ce qui découle de $\sum p_{n} = 1 = p_{0} + p_{2}$.

**Question 21.2**

**Stratégie.** Écrire $G_{D}$, résoudre l'équation du second degré $G_{D}(t) = t$ en remarquant que $1$ en
est toujours racine, puis sélectionner la plus petite racine dans $[0,1]$.
**Rédaction.** On a, pour $t \in [0,1]$,

$G_{D}(t) = p_{0} + p_{2}t^{2} = (1 - p) + pt^{2}.$

L'équation $G_{D}(t) = t$ s'écrit $pt^{2} -t+(1-p) = 0$. Le réel $1$ en est racine évidente ( $p-1+1-p = 0$).
Le produit des racines valant $\frac{1 - p}{p}$, la seconde racine est $\frac{1 - p}{p}$. Les solutions réelles de $G_{D}(t) = t$

sont donc $1$ et $\frac{1 - p}{p}$. Or

$\frac{1 - p}{p} \leq 1 \Leftarrow\Rightarrow 1 - p \leq p \Leftarrow\Rightarrow p \geq \frac{1}{2}.$

— Si $p < \frac{1}{2}$ : $\frac{1-p}{p} > 1$, la seule solution appartenant à $[0,1]$ est $1$, donc $\alpha_{p} = 1$.
— Si $p \geq \frac{1}{2}$ : $\frac{1-p}{p} \in [0,1]$ et $\frac{1-p}{p} \leq 1$; la plus petite solution dans $[0,1]$ est $\frac{1-p}{p}$, donc $\alpha_{p} = \frac{1-p}{p}$.

$\alpha = \left\{1$ si $0 < p \leq \frac{1}{2},$
$\left\{\frac{1 - p}{p} = \frac{1}{p} - 1$ si $\frac{1}{2} \leq p \leq 1.$
$p$

(Les deux expressions coïncident en $p = \frac{1}{2}$, où elles valent $1$.) $\square$

**Vérification.** $E(D) = 0 \cdot p_{0} + 2 \cdot p_{2} = 2p$ : on a $E(D) > 1 \Leftarrow\Rightarrow p > \frac{1}{2}$, et c'est exactement le
cas où $\alpha_{p} < 1$, en accord avec les questions 28 et 29.
**Commentaire du correcteur.** Le réflexe payant est de tester $t = 1$ comme racine évidente :
c'est toujours vrai puisque $G_{D}(1) = 1$ (question 1.2), ce qui ramène toute équation $G_{D}(t) = t$ à la
recherche des autres points fixes. Le piège de la question est de répondre $\alpha_{p} = \frac{1-p}{p}$ sans discussion :
pour $p < \frac{1}{2}$ cette valeur est $> 1$ et n'est donc pas une probabilité. La discussion selon la position de
$\frac{1-p}{p}$ par rapport à $1$ est le cœur de la question.

**Question 21.3**

**Stratégie.** Étudier séparément les deux morceaux, vérifier le raccord, puis interpréter en termes
de fécondité moyenne.
**Rédaction.** Sur $]0, \frac{1}{2}]$, $\alpha_{p} = 1$ est constante. Sur $[\frac{1}{2},1]$, $\alpha_{p} = \frac{1}{p} - 1$ est dérivable de dérivée
$-\frac{1}{p^{2}} < 0$ : $\alpha$ y est strictement décroissante, de $\alpha_{1/2} = 1$ à $\alpha_{1} = 0$. Les deux expressions coïncident
en $p = \frac{1}{2}$, donc $p \mapsto \alpha_{p}$ est continue sur $]0,1]$.

$\alpha_{p}$

extinction certaine
$1$

$0.5$
survie possible
$p = 1_{2}$ : $E(D) = 1$
$0$
$0 0.25 0.5 0.75 1$
$p$

Probabilité d'extinction $\alpha p$ en fonction de $p$ pour $p0 = 1 - p$, $p2 = p$. Le seuil $p = 2^{1}$ correspond exactement à
$E(D) = 2p = 1$.

$\frac{1}{2} \frac{1}{2} \frac{1}{2}$
$\frac{p 0 < p < p = < p \leq 1}{E(D) = 2p < 1 = 1 > 1}$

régime sous-critique critique sur-critique
$\alpha_{p} 1 1 \frac{1}{p} - 1 < 1$

Interprétation. La probabilité d'extinction est une fonction décroissante (au sens large) de $p$,
ce qui est intuitif : plus une euglène a de chances d'engendrer deux descendants plutôt qu'aucun,
moins la population risque de disparaître. Le fait remarquable est l'existence d'un seuil en $p = \frac{1}{2}$,
c'est-à-dire $E(D) = 1$ : tant que la fécondité moyenne ne dépasse pas $1$ descendant par individu et
par jour, l'extinction est certaine, même dans le cas critique $E(D) = 1$ où la population moyenne
reste pourtant constante égale à $1$ (question 18.4). Au-delà du seuil, la population a une probabilité
strictement positive $1 - \alpha_{p} = 2 - \frac{1}{p}$ de survivre indéfiniment. Enfin $\alpha_{1} = 0$ : si chaque euglène
engendre systématiquement deux descendants ( $p = 1$), l'extinction est impossible — la population
double chaque jour de façon déterministe. $\square$

**Commentaire du correcteur.** L'étude de variations est facile; ce sont la continuité au raccord
et surtout l'interprétation qui font la différence. Le point à souligner est la brutalité du seuil : $\alpha$
vaut $1$ jusqu'à $p = \frac{1}{2}$ inclus puis décroît strictement — un phénomène de transition de phase typique
des processus de branchement, que le sujet retrouvera en toute généralité aux questions 28 et 29.
Signaler le cas critique $E(D) = 1$, où l'extinction est certaine bien que la population moyenne soit
constante, est un signe de vraie compréhension.

**Question 22.1**

**Stratégie.** Identifier la boucle interne comme le calcul d'une somme aléatoire de $N$ termes.
**Rédaction.** À l'entrée du tour d'indice `i` de la boucle externe, la variable `N` contient le nombre
$N_{i}$ d'euglènes vivantes au jour $i$. Les lignes 4 à 6

`aux = 0`
`for k in range(N):`
`aux = aux + simule_D()`

initialisent un accumulateur puis lui ajoutent, pour chacune des `N` euglènes vivantes, une réalisation
indépendante de la variable $D$, c'est-à-dire le nombre de descendants $D_{i,k}$ de l'euglène numéro $k$
(hypothèses $(H_{3})$ pour la loi et $(H_{6})$ pour l'indépendance des appels successifs). À l'issue de la

boucle interne,
`aux` $= \sum_{k=1}^{N_{i}}D_{i,k} = N_{i+1},$

qui est affecté à `N` en ligne 7. Les lignes 4 à 6 réalisent donc le passage d'une génération à la
suivante : elles simulent le nombre total de descendants de la génération courante. Si $N = 0$, la
boucle ne s'exécute pas et `aux` reste nul, ce qui traduit la convention de somme vide de l'énoncé. $\square$

**Commentaire du correcteur.** La réponse doit faire apparaître explicitement la formule $N_{i+1} =$
$\sum_{k=1}^{N_{i}} D_{i,k}$ : c'est le lien entre le code et le modèle qui est évalué, pas la paraphrase du code.
Bien signaler que chaque appel à `simule_D()` est indépendant des précédents — c'est la traduction
informatique de $(H_{6})$ — et traiter le cas $N = 0$, qui explique pourquoi la fonction renvoie `True` dès
qu'une génération est vide.

**Question 22.2**

**Stratégie.** Lire la ligne 16 à la lumière de la question 14.
**Rédaction.** La ligne 16, `N1 = simule_D()`, tire une réalisation de la loi de $D$. Dans l'appel
`extinction_rec(j)`, cette valeur représente le nombre de descendants engendrés par l'unique euglène
présente au jour $0$ (relativement à cet appel), c'est-à-dire la taille de la population au jour $1$ :

`N1` modélise $N_{1} = D_{0,1},$ de même loi que $D$ (question 14)

Les `N1` appels récursifs de la ligne 18 explorent alors les `N1` sous-arbres issus de ces descendants,
chacun étant lui-même un processus de branchement de même loi, initialisé à une euglène — d'où
la récursivité. $\square$

**Commentaire du correcteur.** La réponse tient en une ligne, mais elle doit citer la question 14
( $N_{1}$ et $D$ ont même loi), sans quoi rien ne justifie de simuler $N_{1}$ par un appel à `simule_D()`. Le second
point, plus profond, est que la récursion repose sur l'autosimilarité du processus : chaque sous-arbre
est une copie indépendante du tout, propriété qui est exactement celle utilisée mathématiquement
aux questions 20 et 25.2.

**Question 22.3**

**Stratégie.** Identifier l'ordre dans lequel chaque fonction visite les nœuds de l'arbre généalogique,
puis comparer coût mémoire et nombre d'appels à `simule_D()`.

**Rédaction.**
`extinction_iter` : parcours en largeur. La fonction traite l'arbre niveau par niveau : à chaque
tour de la boucle externe, elle simule tous les descendants de la génération courante avant de passer
à la génération suivante, et ne conserve d'une étape à l'autre que l'effectif `N` de la génération en
cours. C'est exactement la logique d'un parcours en largeur : on épuise le niveau $i$ avant d'aborder
le niveau $i + 1$.
`extinction_rec` : parcours en profondeur. La fonction simule d'abord le nombre `N1` d'enfants de
la racine, puis appelle `extinction_rec(j-1)` sur le premier enfant : cet appel explore intégralement
le sous-arbre de ce premier enfant (jusqu'à la profondeur $j -1$) avant que le deuxième enfant ne soit
examiné. On descend donc au plus profond d'une branche avant de remonter : c'est un parcours en
profondeur, la pile d'appels récursifs jouant le rôle de la pile explicite d'un tel parcours.
Comparaison. Notons $T$ le nombre d'appels à `simule_D()`.
— Mémoire. `extinction_iter` n'utilise que trois entiers : coût mémoire $O(1)$. `extinction_rec`
empile jusqu'à $j$ appels récursifs imbriqués : coût mémoire $O(j)$, avec un risque de dépassement
de la pile pour $j$ grand, et un surcoût constant par appel de fonction.

— Cas d'extinction rapide. `extinction_iter` s'arrête dès que `N` vaut $0$ (lignes 8–9) : elle simule
$\sum_{i<j}\prime N_{i}$ variables, où $j^{\prime}$ est le jour d'extinction. `extinction_rec` explore de même l'arbre entier,
qui est petit : les deux coûts sont comparables.
— Cas de survie. Ici les deux fonctions diffèrent radicalement. `extinction_iter` doit simuler toute
la population jusqu'au jour $j - 1$, soit $\sum_{i=0}^{j-1} N_{i}$ appels, quantité qui croît géométriquement (en
$E(D)^{j}$) lorsque $E(D) > 1$. `extinction_rec`, au contraire, s'arrête (ligne 19) dès qu'une seule
branche survit : elle peut conclure après avoir exploré une unique lignée profonde, soit de l'ordre
de $j$ appels seulement dans le meilleur cas.
Verdict. `extinction_iter` est préférable en mémoire (constante contre $O(j)$) et plus simple à
contrôler; `extinction_rec` peut être bien plus rapide dans le régime sur-critique, grâce à son arrêt
anticipé sur la première branche survivante, mais son coût en pile et son surcoût d'appel la rendent
fragile pour $j$ grand. Dans le pire des cas, les deux explorent un arbre de taille potentiellement
exponentielle en $j$. $\square$

**Commentaire du correcteur.** L'énoncé demande de « justifier avec soin » : il ne suffit pas
d'écrire « itératif = largeur, récursif = profondeur », il faut dire ce qui dans le code produit cet ordre
de visite (la variable `N` agrégée par génération d'un côté, la pile d'appels de l'autre). La comparaison
d'efficacité est le second point : la réponse complète distingue mémoire et nombre d'appels, et
repère l'arrêt anticipé de la ligne 19, qui est l'unique avantage algorithmique de la version récursive.
Signalons une subtilité que peu de copies verront : `extinction_iter` ne mémorise pas l'arbre mais
seulement son effectif, ce qui est possible parce que l'extinction ne dépend que des effectifs — cette
compression d'information est le pendant algorithmique du fait que $(N_{j})$ est une chaîne de Markov.

**Question 23.1**

**Stratégie.** Même vérification qu'en 21.1, avec $p = \frac{1}{2}$.
**Rédaction.** Ici $p_{0} = p_{2} = \frac{1}{2}$ et $p_{n} = 0$ pour $n \in/ \{0,2\}$ (leur somme vaut déjà $1$). Avec $m = 2$ :
$m \geq 2$, $D$ est à valeurs dans $\{0,2\} \subset \{0,1,2\}$, et $P(D = m) = P(D = 2) = \frac{1}{2} > 0$.

$(H_{4})$ est satisfaite avec $m = 2$

$\square$

**Commentaire du correcteur.** C'est le cas $p = \frac{1}{2}$ de la question 21, c'est-à-dire exactement
le cas critique $E(D) = 2 \times \frac{1}{2} = 1$ : le signaler dès maintenant prépare la question 23.2 et explique
pourquoi l'extinction y est certaine mais « lente ».

**Question 23.2**

**Stratégie.** Résoudre $G_{D}(t) = t$; ici le discriminant est nul et $1$ est racine double. Puis relier
$(J = 0)$ au complémentaire de $E_{0}$.
**Rédaction.** On a $G_{D}(t) = \frac{1}{2} + \frac{1}{2}t^{2}$, et

$G_{D}(t) = t \Leftarrow\Rightarrow \frac{1}{2}t^{2} - t + \frac{1}{2} = 0 \Leftarrow\Rightarrow t^{2} - 2t + 1 = 0 \Leftarrow\Rightarrow (t - 1)^{2} = 0 \Leftarrow\Rightarrow t = 1.$

L'unique solution dans $[0,1]$ est donc $t = 1$, et $\alpha$, plus petite solution, vaut $\alpha = 1$ : l'extinction est
presque sûre.
Par ailleurs, $N_{0} = 1 /= 0$, donc $E_{0} = \bigcup_{j\geq0}(N_{j} = 0) = \bigcup_{j\geq1}(N_{j} = 0)$. Ainsi, pour $\omega \in \Omega$ :

$\omega \in E_{0} \Leftarrow\Rightarrow \exists j \geq 1, N_{j}(\omega) = 0 \Leftarrow\Rightarrow \mathcal{E}(\omega) /= \varnothing \Leftarrow\Rightarrow J(\omega) /= 0.$

Autrement dit $(J = 0) = E_{0}$, d'où

$\alpha = 1$ et $P(J = 0) = 1 - P(E_{0}) = 1 - \alpha = 0$

$\square$

**Commentaire du correcteur.** Deux gestes attendus : la résolution complète (en signalant
que $1$ est racine double, ce qui est la signature du cas critique — le aphe de $G_{D}$ est tangent à la
$\frac{gr}{E_{0}}$
première bissectrice en $1$), et la traduction ensembliste $(J = 0) =$ , qui exige d'avoir remarqué
que $N_{0} = 1 /= 0$ permet de démarrer la réunion à $j = 1$. La conclusion $P(J = 0) = 0$ signifie que la
valeur de convention $J = 0$ (« la population ne s'éteint jamais ») est presque sûrement non atteinte :
$J$ est presque sûrement le vrai temps d'extinction.

**Question 23.3**

**Stratégie.** Comparer $\sum j P(J = j)$ à la série harmonique par équivalence de séries à termes
positifs.
**Rédaction.** La variable $J$ est à valeurs dans $\mathbb{N}$ et, d'après 23.2, $P(J = 0) = 0$; son espérance
existe si et seulement si la série $\sum_{j\geq1} j P(J = j)$ converge (les termes étant positifs, convergence et
convergence absolue coïncident). Or, par hypothèse, $P(J = j)_{j\rightarrow}\sim_{+\infty} \frac{2}{j^{2}}$, donc

$j P(J = j)_{j\rightarrow}\sim_{+\infty} \frac{2}{j}.$

Les deux suites sont à termes positifs (au moins à partir d'un certain rang) et la série $\sum_{j\geq1} \frac{2}{j}$ diverge

(série harmonique, série de Riemann d'exposant $1$). Par le théorème de comparaison par équivalents
des séries à termes positifs, la série $\sum_{j\geq1} j P(J = j)$ diverge.

$J$ n'admet pas d'espérance

$\square$

**Interprétation.** Bien que l'extinction soit certaine ( $\alpha = 1$), le temps d'extinction a une espérance infinie : les trajectoires qui « traînent » sont rares ( $P(J = j) \sim 2/j^{2}$) mais assez longues pour
rendre la moyenne divergente. C'est la signature du régime critique $E(D) = 1$.
**Commentaire du correcteur.** L'usage du théorème de comparaison par équivalents exige de
dire que les termes sont positifs — sans cette hypothèse le théorème est faux. Il faut également
justifier que l'existence de l'espérance équivaut ici à la convergence de la série (variable à valeurs
entières positives). L'interprétation « extinction certaine mais temps d'attente d'espérance infinie »
est le genre de commentaire qui distingue une copie comprise d'une copie mécanique.

**Question 23.4**

**Stratégie.** Traduire l'autosimilarité : si la racine n'a pas de descendant, l'extinction a lieu au
jour $1$; sinon elle a deux descendants, dont les lignées s'éteignent en $t_{1}$ et $t_{2}$ jours, et la population
globale s'éteint au jour $1 + max(t_{1},t_{2})$.
**Rédaction.** Comme $p_{0} = p_{2} = \frac{1}{2}$, l'euglène initiale engendre $0$ descendant avec probabilité $\frac{1}{2}$, et
$2$ descendants avec probabilité $\frac{1}{2}$. On simule ce choix par `rd.binomial(1, 1/2)`.

— Si elle n'engendre aucun descendant, alors $N_{1} = 0$ : le premier jour d'extinction est $1$, on renvoie
`1`.
— Sinon, $N_{1} = 2$ et les deux lignées issues des deux descendants sont deux processus indépendants
de même loi (questions 20 et 22.2). Si, comptées à partir du jour 1, ces lignées s'éteignent respectivement au bout de t1 et t2 jours, la population globale est éteinte au jour $1 + max($ t1$,$ t2$)$ :
elle n'est vide que lorsque les deux sous-populations le sont.

`def temps_extinction():`
```
if rd.binomial(1, 1/2) == 0: # ligne 2 : l'euglene n'a aucun descendant
return 1
else: # sinon elle a exactement deux descendants
t1 = temps_extinction()
t2 = temps_extinction()
return 1 + max(t1, t2) # ligne 7
```
`if rd.binomial(1, 1/2) == 0:` (l.2) `return 1 + max(t1, t2)` (l.7)
$\square$

**Commentaire du correcteur.** Deux pièges bien identifiés. Le premier est le `max` : écrire
`return 1 + t1 + t2` ou `1 + min(t1,t2)` est l'erreur la plus répandue — la population est éteinte
quand la dernière lignée disparaît, donc c'est bien le maximum. Le second est le décalage temporel :
les appels récursifs comptent les jours à partir du jour 1, d'où le `+1`. On notera que la fonction
termine presque sûrement, puisque $\alpha = 1$ (question 23.2), mais que son temps d'exécution moyen
est infini (question 23.3) : c'est un exemple, rare et instructif, d'algorithme correct dont l'espérance
de durée diverge.
## III.D. Calcul de la probabilité d'extinction : étude générale

**U** $j_{\prime}$ **n** $\geq$ **l** $j$ **em**: u **m** ne **e** p **p** o **r** p **é** u **l** l **i** a **m** ti **i** o **n** n **a** é **ir** te **e** i**,** n **u** te **ti** le **lis** r **é** es **à** te. **p** E **lu** n **si** e **e** ff **u** et **r**, **s** s **r** i **e** $N$ **pr** $($ **i** $\omega$ **se**$)$ **s** $=$**.** S $0$ i, $N$ l $a_{j}$ s $($ o $\omega$ m$)$ m $=$ e $0$ alors $DN_{j}\prime\left(\omega\omega\right)=$ est $0$ vpioduerdtoonuct
$j \sum_{k=1}^{0} j,k$
$N$ d $o_{j}n_{+}c_{1}($ l $\omega$ a$)$ su $=$ it $0$ e, $($ e $a$ t u$)$ ne rdécéufirnrieenpcearim $a$ m $=$ éd $P$ ia $($ t $N$ e co $=$ nc $0$ l$)$ ute.sOt cnroenissdaéndtuei,telt'in $a$ clu $=$ si $P$ on $(N(N=_{j}=0)0=) \subset P\left(N\varnothing_{j})_{+}=_{1} =0$. $0)$,
$j j\in\mathbb{N} j j 0 0$

**Question 24.1**

**Stratégie.** Double inclusion, en considérant le premier instant d'extinction.
**Rédaction.** Notons $F = \bigcup_{j=0}^{+\infty}(N_{j+1} = 0, N_{j} /= 0)$.

$F \subset E_{0}$. Si $\omega \in F$, il existe $j$ tel que $N_{j+1}(\omega) = 0$, donc $\omega \in (N_{j+1} = 0) \subset E_{0}$.
$E_{0} \subset F$. Soit $\omega \in E_{0}$ : l'ensemble $\mathcal{J} = \{j \in \mathbb{N} ; N_{j}(\omega) = 0\}$ est non vide. C'est une partie non
vide de $\mathbb{N}$, elle admet donc un plus petit élément $j_{0}$. Comme $N_{0}(\omega) = 1 /= 0$, on a $0 \in/ \mathcal{J}$ , donc
$j_{0} \geq 1$ et $j_{0} -1 \in \mathbb{N}$. Par minimalité, $N_{j0-1}(\omega) /= 0$, et $N_{j0}(\omega) = 0$. Donc $\omega \in (N_{j0} = 0, N_{j0-1} /= 0)$,
terme d'indice $j = j_{0} - 1$ de la réunion : $\omega \in F$.

$E_{0} = \bigcup_{j=0}^{+\infty}\bigl(N_{j+1} = 0, N_{j} /= 0\bigr)$

Incompatibilité. De plus, ces événements sont deux à deux incompatibles : si $j < j^{\prime}$ et $\omega$ appartient
au terme d'indice $j$, alors $N_{j+1}(\omega) = 0$, donc $N_{j}\prime(\omega) = 0$ par le lemme préliminaire (car $j^{\prime} \geq j + 1$),
ce qui contredit $N_{j}\prime(\omega) /= 0$ exigé par le terme d'indice $j^{\prime}$. $\square$
**Commentaire du correcteur.** L'argument central est le principe du bon ordre sur $\mathbb{N}$ : toute
partie non vide de $\mathbb{N}$ admet un plus petit élément. C'est lui qui permet de « découper » la réunion
cadrdeodsisietsniavsn.ittLée)'é. $\bigcup$ nIlo $(N$ nfa $c^{j}$ uét $=$ naeu $0$ ds$)$ seimeunatniuldinseeerpra $N$ és $u_{0}$ nl' $=$ iionnc $1$ odpmiospujaortiginbatierla,itncéte,imrd $j$ a $o_{0}$ ins $\geq$ tell $1$ ale, qfeausutetsientiddoienspq2eu4no.s3ialb'ailneadbeincseo2l $j$ u $4_{0}$.m3$-$ e: $1$ nltan'bdaéeumsroaoiinnttp(r $\sigma$ aers-

ici est un bon investissement.

**Question 24.2**

**Stratégie.** Découper $(N_{j+1} = 0)$ selon que $N_{j}$ s'annule ou non, puis simplifier grâce au lemme
préliminaire.
**Rédaction.** Soit $j \in \mathbb{N}$. Pour tout événement $A$, on a la partition $A = (A \cap B) \cup (A \cap B)$ avec
$B = (N_{j} = 0)$. Appliquée à $A = (N_{j+1} = 0)$ :

$(N_{j+1} = 0) = \bigl(N_{j+1} = 0, N_{j} = 0\bigr) \cup \bigl(N_{j+1} = 0, N_{j} /= 0\bigr).$

Or, d'après le lemme préliminaire, $(N_{j} = 0) \subset (N_{j+1} = 0)$, donc $(N_{j+1} = 0) \cap (N_{j} = 0) = (N_{j} = 0)$.
D'où $(N_{j+1} = 0) = \bigl(N_{j+1} = 0, N_{j} /= 0\bigr) \cup (N_{j} = 0)$

cette réunion étant de plus disjointe (les deux événements imposent des conditions contradictoires
sur $N_{j}$). $\square$

**Commentaire du correcteur.** La clé, encore une fois, est le lemme « une population éteinte
le reste », qu'il faut avoir énoncé et démontré une bonne fois pour toutes. Préciser que la réunion est
disjointe n'est pas exigé par l'énoncé mais est indispensable pour la question suivante — la même
remarque qu'en 24.1.

**Question 24.3**

**Stratégie.** Appliquer la $\sigma$-additivité à 24.1, puis exprimer chaque terme grâce à 24.2.
**Rédaction.** D'après 24.1, $E_{0}$ est la réunion dénombrable et disjointe des événements $B_{j} =$
$(N_{j+1} = 0, N_{j} /= 0)$. Par $\sigma$-additivité de la probabilité,

$\alpha = P(E_{0}) = \sum_{j=0}^{+\infty}P(B_{j}),$

cette série étant convergente (de somme $\leq 1$). D'autre part, d'après 24.2, la réunion $(N_{j+1} = 0) =$
$B_{j} \cup (N_{j} = 0)$ étant disjointe :

$a_{j+1} = P(N_{j+1} = 0) = P(B_{j}) + P(N_{j} = 0) = P(B_{j}) + a_{j},$ d'où $P(B_{j}) = a_{j+1} - a_{j}.$

En reportant :
$\alpha = \sum_{j=0}^{+\infty}\bigl(a_{j+1} - a_{j}\bigr)$

$\square$

**Commentaire du correcteur.** La $\sigma$-additivité ne s'applique qu'à une réunion d'événements
deux à deux incompatibles : c'est le point que 24.1 avait préparé, et l'omettre invalide tout le calcul.
Au passage, on retrouve $a_{j+1} \geq a_{j}$ (croissance de $(a_{j})$) puisque $P(B_{j}) \geq 0$, ce qui redonne le lemme
préliminaire par voie probabiliste.

**Question 24.4**

**Stratégie.** Reconnaître une série télescopique : ses sommes partielles valent $a_{J}$.
**Rédaction.** Pour $J \in \mathbb{N}^{\ast}$, la somme partielle d'ordre $J - 1$ de la série de 24.3 se télescope :

$\sum_{j=0}^{J-1}\bigl(a_{j+1} - a_{j}\bigr) = a_{J} - a_{0} = a_{J},$

puisque $a_{0} = P(N_{0} = 0) = 0$ (car $N_{0} = 1$). Or la série converge et sa somme vaut $\alpha$ (question 24.3),
c'est-à-dire que la suite de ses sommes partielles converge vers $\alpha$ :

$j_{\rightarrow}lim_{+\infty}a_{j} = \alpha$

$\square$

**Interprétation.** $a_{j} = P(N_{j} = 0)$ est la probabilité que la population soit éteinte **au plus tard** au
jour $j$ (par le lemme préliminaire); il est donc naturel qu'elle croisse vers la probabilité d'extinction
totale $\alpha$. Ce résultat est le passage à la limite qui rendra licite l'équation $\alpha = G_{D}(\alpha)$ en 25.4.
**Commentaire du correcteur.** Question courte à condition d'avoir le réflexe « télescopage », et
de ne pas oublier de calculer $a_{0} = 0$. Le raisonnement peut aussi se mener par continuité croissante
de la probabilité (la suite d'événements $(N_{j} = 0)$ est croissante, de réunion $E_{0}$), ce qui est encore
plus rapide et parfaitement rigoureux; mais le sujet impose la voie télescopique via 24.3, il faut la
suivre.

**Question 25.1**

**Stratégie.** Probabilités totales avec le système complet $(N_{1} = n)_{0\leq n\leq m}$, en ne gardant que les
termes de probabilité non nulle, c'est-à-dire $n \in S$.
dan **R** s $\{$ **é** $0$ **d**$,$ **a**$.$ **c**$.$ **t**$.$ **i**$,$ **o** $m$ **n** $\}$**.** aSvoeitc $jP(\in N\mathbb{N}=$. D $n$'$)$ ap $=$ rè $p$ s l.aLqaufeasmtioilnle 1 $\bigl($ 4 $($, $NN_{1}=$ s $n$ u$)$ it $\bigr)$ la loi deest $D$ do, ndconucn $N$ s $y_{1}$ steèsmteàcvoamlepulerts

$1 n 1 0\leq n\leq m$
d'événements, et la formule des probabilités totales donne

$a_{j+1} = P(N_{j+1} = 0) = \sum_{n=0}^{m}P(N_{1} = n)P\bigl(N_{j+1} = 0 \vert N_{1} = n\bigr),$

où les termes correspondant à $P(N_{1} = n) = 0$ sont comptés comme nuls (la probabilité conditionnelle
n'y étant pas définie). Or $P(N_{1} = n) = p_{n}$ est non nul exactement pour $n \in S$ (définition de $S$), et
$S \subset \{0,...,m\}$ (question 16). En supprimant les termes nuls :

$\forall j \in \mathbb{N}, a_{j+1} = \sum_{n\in S} p_{n} P\bigl(N_{j+1} = 0 \vert N_{1} = n\bigr)$

$\square$

**Commentaire du correcteur.** La finesse de rédaction consiste à traiter honnêtement les termes
l«d'éelneposrnotcebéramfbaieilstitséhoonmrusmlldeeer: $S$ s $P$ urs $($ o $NSn^{j}t^{+}$ et $n^{1}$ un $=$ losn $0$ »s $\vert$ us $N$ ar $n^{1}\{$ s $0=$ a$,$ v$.n.$ o$.)$ ir$,$ n $m$ r'ea $\}$ m. **p** aU **a** r **s** nqeudéecoqspueineeslqesuifia $p$ é $c^{n}$ ctre $=$ iutr $0$ la,coscno'edmsittmipoenrésncueirlsé $\{$ nm $0$'e$,$ es$.$ nt$.$ t$.$ p$,$ pa $m$ osu $\}$ drqépfiuunoisii

commet une faute légère mais réelle. Bien citer aussi la question 14, qui identifie la loi de $N_{1}$.

**Question 25.2**

**Stratégie.** Propriété de branchement : sachant $N_{1} = n$, le processus se décompose en $n$ copies
indépendantes issues chacune d'un individu, chacune observée pendant $j$ jours supplémentaires.
**Rédaction.** Soient $j \in \mathbb{N}$ et $n \in S$ (donc $P(N_{1} = n) = p_{n} > 0$, le conditionnement a un sens).
Plaçons-nous sur l'événement $(N_{1} = n)$ : il y a exactement $n$ euglènes au jour $1$, numérotées $1,...,n$.
$(k)$
Pour $k \in \{1,...,n\}$, notons $N_{i}$ le nombre de descendants, au jour $1 + i$, de la $k$-ième euglène du
jour $1$. Par construction, la population totale se répartit entre ces $n$ lignées :

$n$
$N_{1+i} = \sum_{i}^{(k)}N$ sur $(N_{1} = n),$

$k=1$

et, tous les termes étant positifs,

$(N_{j+1} = 0) \cap (N_{1} = n) = \bigcap_{k=1}^{n}\bigl(N_{j}^{(k)} = 0\bigr) \cap (N_{1} = n).$

Or la lignée numéro $k$ est engendrée par les variables $D_{i,\cdot}$ pour $i \geq 1$ attachées à ses propres
descendants : d'après $(H_{3})$ (même loi $D$ pour toutes) et $(H_{6})$ (indépendance de toute la famille), les
p $n$ laaprmtrioêcmcuelesieslurosi $\bigl($ q $N$ u $e^{(k i}l^{)}$ e $\bigr)^{i}p^{\in}r^{\mathbb{N}}$ o,c $k$ es $=$ sus $1,$ in$..$ it$.$ i$,$ a $n$ l, $(N$ s $o_{i}$ n$)t_{i\in}i_{\mathbb{N}}$ nd(éilppenardtandt'usneenturneiqeuuxe,eiungdléèpneenaduan«tsjoduer $N0^{1}$ », ertelcahtiafc)u. nEna

$P\bigl(N_{j}^{(k)} = 0\bigr) = P(N_{j} = 0) = a_{j}.$

Par indépendance,
$P\bigl(N_{j+1} = 0 \vert N_{1} = n\bigr) = \prod^{n} P\bigl(N_{j}^{(k)} = 0\bigr) = (a_{j})^{n}.$

$\frac{k=1}{\forall j \in \mathbb{N}, \forall n \in S, P\bigl(N = 0 \vert N = n\bigr) = (a )^{n}}$

$j+1 1 j$

(Pour $n = 0$ la formule donne $1$, ce qui est correct : si $N_{1} = 0$ la population est déjà éteinte, avec la
convention $x^{0} = 1$.) $\square$

**Commentaire du correcteur.** C'est la question conceptuellement la plus exigeante de la partie III : elle demande de formaliser l'autosimilarité du processus de branchement, déjà rencontrée en
20 et 22.2. Trois choses doivent apparaître : la décomposition de la population en $n$ sous-lignées, le
fait que chacune a la loi du processus global décalé d'un jour (grâce à $(H_{3})$), et leur indépendance
mutuelle (grâce à $(H_{6})$). Une copie honnête qui ne saurait pas rédiger l'argument d'indépendance
dans les règles peut l'admettre explicitement en le formulant clairement : c'est infiniment préférable
à un calcul faux. Le décalage d'indice ( $N_{j+1}$ pour le processus global correspond à $N_{j}$ pour chaque
sous-lignée) est le détail technique où l'on se trompe le plus souvent.

**Question 25.3**

**Stratégie.** Substituer 25.2 dans 25.1 et compléter la somme par des termes nuls pour reconnaître
$G_{D}$.
**Rédaction.** Soit $j \in \mathbb{N}$. D'après 25.1 et 25.2 :

$a_{j+1} = \sum_{n\in S} p_{n} (a_{j})^{n}.$

Pour $n \in/ S$, on a $p_{n} = 0$, donc $p_{n}(a_{j})^{n} = 0$ : on peut ajouter ces termes sans modifier la somme.
Comme $S \subset \{0,...,m\}$ (question 16) et $p_{n} = 0$ pour $n > m$,

$a_{j+1} = \sum_{n=0}^{m}p_{n}(a_{j})^{n} = \sum_{n=0}^{+\infty}P(D = n)(a_{j})^{n} = G_{D}(a_{j}),$

la dernière égalité étant la définition de $G_{D}$ évaluée en $a_{j}$, licite car $a_{j} = P(N_{j} = 0) \in [0,1]$.

$\forall j \in \mathbb{N}, a_{j+1} = G_{D}(a_{j})$

$\square$

**Commentaire du correcteur.** Question courte, mais qui doit mentionner deux points : $a_{j} \in$
$[0,1]$ (pour que $G_{D}(a_{j})$ soit défini, question 1.1), et l'ajout de termes nuls pour passer de $\sum_{n\in S}$ à
$\sum_{n\geq0}$. La relation obtenue est le cœur du problème : la suite des probabilités d'extinction au jour
$\circ j$
$j$ est la suite itérée de la fonction génératrice, $a_{j} = G_{D}(0)$. C'est exactement l'analogue itéré de la
composition $G_{J2} = G_{J1} \circ G_{X1}$ de la partie II.

**Question 25.4**

**Stratégie.** Passer à la limite dans $a_{j+1} = G_{D}(a_{j})$ en utilisant la continuité de $G_{D}$, garantie par
son caractère polynomial.
**Rédaction.** La variable $D$ vérifie $P(D \leq m) = 1$ (hypothèse $(H_{4})$), donc, d'après la question
3.1, $G_{D}$ est définie sur $\mathbb{R}$ et polynomiale : elle est en particulier continue sur $[0,1]$. D'après 24.4,
p $a_{j}$ as $\rightarrow$ san $\alpha$ t aàvleac l $a$ i $m_{j}\in$ ite $[0$ q$,$ u $1$ a$]$ npdou $j$ r $\rightarrow$ tou $+$ t $\infty j$, ddaonnsc l $\alpha$'ég $\in$ a $[$ l $0$ it$,$ é $1a]$ (pas $=$ sa $G$ ge à $(a$ la$)$ li:mite dans une inégalité large). En
$j+1 D j$
— le membre de gauche $a_{j+1}$ tend vers $\alpha$ (suite extraite de $(a_{j})$);
— le membre de droite $G_{D}(a_{j})$ tend vers $G_{D}(\alpha)$ par continuité de $G_{D}$ en $\alpha$ (théorème de composition
des limites).
Par unicité de la limite :
$\alpha = G_{D}(\alpha)$
$\square$

**Commentaire du correcteur.** Le passage à la limite dans une relation de récurrence $u_{n+1} =$
$\varphi(u_{n})$ n'est licite que si $\varphi$ est continue au point limite : c'est l'hypothèse à justifier, ici via 3.1
(polynôme). Signaler que $\alpha \in [0,1]$ est également nécessaire (sinon $G_{D}(\alpha)$ pourrait ne pas être
défini, même si en l'occurrence $G_{D}$ est définie sur $\mathbb{R}$). Beaucoup de copies escamotent la continuité :
c'est la seule chose que la question demande vraiment.

**Question 25.5**

**Stratégie.** Récurrence sur $j$, en utilisant la croissance de $G_{D}$ sur $[0,1]$ (question 1.3) et le fait
que $t$ est un point fixe.
**Rédaction.** Soit $t \in \mathcal{F}$, c'est-à-dire $t \in [0,1]$ et $G_{D}(t) = t$. Montrons par récurrence sur $j$ que
$a_{j} \leq t$.
Initialisation. $a_{0} = 0 \leq t$ puisque $t \in [0,1]$.
Hérédité. Supposons $a_{j} \leq t$. Comme $a_{j}$ et $t$ appartiennent à $[0,1]$ et que $G_{D}$ est croissante sur
$[0,1]$ (question 1.3 appliquée à $X = D$),

$a_{j+1} = G_{D}(a_{j}) \leq G_{D}(t) = t.$

$\forall t \in \mathcal{F}, \forall j \in \mathbb{N}, a_{j} \leq t$

$\square$

**Commentaire du correcteur.** Trois lignes, mais elles mobilisent deux résultats antérieurs :
la croissance de $G_{D}$ (question 1.3, qui prend ici tout son sens) et $a_{j+1} = G_{D}(a_{j})$ (question 25.3).
L'erreur serait d'invoquer une croissance de $G_{D}$ « par positivité de la dérivée » sans le dire — c'est
vrai, mais 1.3 est disponible et gratuite.

**Question 25.6**

**Stratégie.** Combiner « $\alpha \in \mathcal{F}$ » (25.4) et « $\alpha \leq t$ pour tout $t \in \mathcal{F}$ » (25.5 + passage à la limite).
**Rédaction.** D'une part, $\alpha \in [0,1]$ et $G_{D}(\alpha) = \alpha$ d'après 25.4, donc $\alpha \in \mathcal{F}$ : $\mathcal{F}$ est non vide.
(Dl''ianuétgraeliptéarlta,rgsoeitse $t$ c $\in$ on $\mathcal{F}$ ser:vde')aeptrèesn2u5t.5il,is $aa^{j}$ nt $\leq$ 24 $t$.4p,ou $\alpha$ r $\leq$ to $t$ u.tA $j$ in;sein $\alpha$ paapsspaanrttieànltaàli $\mathcal{F}$ mietet mquinanorde $j\mathcal{F}\rightarrow$: $+\infty$

$\alpha = min\mathcal{F} : \alpha$ est la plus petite solution dans $[0,1]$ de l'équation $G_{D}(t) = t$

$\square$

**Commentaire du correcteur.** C'est le résultat central du problème, celui que la sous-partie
III.C avait le droit d'admettre. La rédaction attendue est exactement celle d'un minimum : appartenance et minoration. À noter : $\mathcal{F}$ contient toujours $1$ (car $G_{D}(1) = 1$), donc $\mathcal{F} /= \varnothing$ de toute façon,
et $\alpha \leq 1$ — ce qui est rassurant pour une probabilité.

**Question 26**

**Stratégie.** Traduire $G_{D}(0) = p_{0}$ (question 1.2) et utiliser la caractérisation de $\alpha$ comme plus
petit point fixe.

**Rédaction.**
Sens $\Leftarrow$. Supposons $p_{0} = 0$. Alors $G_{D}(0) = P(D = 0) = p_{0} = 0$ (question 1.2), donc $0 \in \mathcal{F}$.
Comme $\mathcal{F} \subset [0,1]$, $0$ minore $\mathcal{F}$ : c'est donc son plus petit élément, et $\alpha = min\mathcal{F} = 0$.
Sens $\Rightarrow$. Supposons $\alpha = 0$. D'après 25.4, $G_{D}(\alpha) = \alpha$, soit $G_{D}(0) = 0$, c'est-à-dire $p_{0} = 0$
(question 1.2).
$\alpha = 0 \Leftarrow\Rightarrow p_{0} = 0$
$\square$

**Interprétation.** L'extinction est impossible si et seulement si aucune euglène ne peut être stérile.
C'est parfaitement intuitif : s'il existe une probabilité $p_{0} > 0$ qu'un individu n'ait aucun descendant,
alors dès le premier jour la population a une probabilité au moins $p_{0} > 0$ de s'éteindre, donc
$\alpha \geq p_{0} > 0$; réciproquement, si $p_{0} = 0$, chaque individu a au moins un descendant, la population ne
peut jamais décroître jusqu'à $0$.
**Commentaire du correcteur.** Les deux sens sont courts, mais il faut les traiter tous les deux
(c'est une équivalence). Le petit raisonnement direct de l'interprétation ( $\alpha \geq P(N_{1} = 0) = p_{0}$) est
un excellent contrôle de cohérence, et permet de repérer immédiatement une erreur de sens. Ne pas
oublier de citer 1.2 pour $G_{D}(0) = p_{0}$.

**Question 27.1**

**Stratégie.** $G_{D}$ est polynomiale (question 3.1), donc $f$ aussi.
**Rédaction.** D'après $(H_{4})$, $D$ est à valeurs dans $\{0,...,m\}$, donc $P(D \leq m) = 1$ : la question
3.1 s'applique et $G_{D}$ coïncide sur $\mathbb{R}$ avec la fonction polynomiale $t \mapsto \sum_{n=0}^{m} p_{n}t^{n}$. Par conséquent

$f(t) = G_{D}(t) - t = \sum_{n=0}^{m}p_{n}t^{n} - t$

est une fonction polynomiale sur $[0,1]$, donc de classe $\mathcal{C}^{\infty}$ ; en particulier elle est deux fois dérivable,
avec
$f^{\prime}(t) = \sum_{n=1}^{m}np_{n} t^{n-1} - 1, f^{\prime\prime}(t) = \sum_{n=2}^{m}n(n - 1)p_{n} t^{n-2}.$

$f$ est polynomiale sur $[0,1],$ donc deux fois dérivable
$\square$

**Commentaire du correcteur.** La seule justification attendue est la référence à 3.1 : c'est parce
que $D$ est bornée que $G_{D}$ est un polynôme, et donc que l'on peut dériver librement — sans cette
hypothèse, la dérivation terme à terme d'une série serait hors programme. Écrire les expressions de
$f^{\prime}$ et $f^{\prime\prime}$ dès maintenant fait gagner du temps aux questions 27.2, 27.3, 28.1 et 29.1.

**Question 27.2**

**Stratégie.** Montrer $f^{\prime\prime} \geq 0$ sur $[0,1]$, avec $f^{\prime\prime} > 0$ sur $]0,1]$ grâce à $p_{m} > 0$ et $m \geq 2$.

**Rédaction.** D'après 27.1, pour $t \in [0,1]$,

$f^{\prime\prime}(t) = \sum_{n=2}^{m}n(n - 1)p_{n} t^{n-2},$

somme de termes tous positifs (car $p_{n} \geq 0$, $t \geq 0$, $n(n - 1) > 0$ pour $n \geq 2$). Donc $f^{\prime\prime} \geq 0$ sur $[0,1]$.
Mieux : d'après $(H_{4})$, $m \geq 2$ et $p_{m} > 0$, donc le terme d'indice $n = m$ vaut $m(m - 1)p_{m} t^{m-2} > 0$
dès que $t > 0$. Ainsi
$\forall t \in]0,1], f^{\prime\prime}(t) > 0.$

La fonction $f^{\prime}$ est donc dérivable sur $[0,1]$, de dérivée positive, et strictement positive sur $]0,1]$ : $f^{\prime}$
est croissante sur $[0,1]$, et strictement croissante puisque sa dérivée ne s'annule qu'en au plus un
point (à savoir $t = 0$), donc sur aucun intervalle d'intérieur non vide.

$f^{\prime}$ est strictement croissante sur $[0,1]$

$\square$

**Commentaire du correcteur.** Le critère à citer est précis : une fonction dérivable de dérivée
positive, s'annulant seulement en des points isolés (ici au plus en $t = 0$), est strictement croissante.
Se contenter de « $f^{\prime\prime} \geq 0$ donc $f^{\prime}$ strictement croissante » est une faute de cours (cela ne donne
que la croissance large). C'est pour obtenir cette stricte croissance que le sujet a imposé $m \geq 2$ et
$p_{m} > 0$ dans $(H_{4})$ : sans cela $D$ pourrait être constante et $f^{\prime}$ constante. Traduction probabiliste :
$G_{D}$ est strictement convexe, ce qui garantit au plus deux points fixes.

**Question 27.3**

**Stratégie.** Calculer $f^{\prime}(0) = p_{1} - 1$ et montrer $p_{1} < 1$ grâce à $p_{m} > 0$ avec $m \geq 2$.
**Rédaction.** D'après 27.1, $f^{\prime}(0) = 1 \cdot p_{1} \cdot 0^{0} - 1 = p_{1} - 1$ (avec la convention $0^{0} = 1$; les termes
d'indice $n \geq 2$ contiennent $t^{n-2}$ avec $n-2 \geq 0$, mais sont multipliés par $np_{n}t^{n-1}$ qui s'annule en $0$).

Or $\sum_{n\geq0} p_{n} = 1$ avec des termes positifs, donc

$p_{1} \leq 1 - p_{m}.$

Comme $m \geq 2$, l'indice $m$ est différent de $1$, et $p_{m} > 0$ d'après $(H_{4})$ : donc $p_{1} \leq 1 - p_{m} < 1$. Par
conséquent
$f^{\prime}(0) = p_{1} - 1 < 0$

$\square$

**Commentaire du correcteur.** Le calcul de $f^{\prime}(0)$ demande un peu de soin : $f^{\prime}(t) =$
$\sum_{n\geq1} np_{n}t^{n-1} - 1$, et en $t = 0$ seul le terme $n = 1$ survit. La vraie substance est la majoration
$p_{1} < 1$, qui exige d'utiliser $m \geq 2$ et $p_{m} > 0$ : si l'on avait $m = 1$, on pourrait avoir $p_{1} = 1$ (chaque
euglène a exactement un descendant), $f^{\prime} \equiv 0$ et tout s'effondrerait. On voit ici pourquoi $(H_{4})$
impose $m \geq 2$ : c'est l'hypothèse de « non-dégénérescence » du processus.

**Question 28.1**

**Stratégie.** $f^{\prime}(1) = G_{D}^{\prime}(1) - 1$ et $G_{D}^{\prime}(1) = E(D)$ par la question 3.2.

**Rédaction.** On suppose $E(D) \leq 1$. La variable $D$ vérifie $P(D \leq m) = 1$, donc les assertions $(i)$
et $(ii)$ de la question 3.1 sont satisfaites et la question 3.2 s'applique : $G_{D}$ est dérivable en $1$ avec
$(G_{D})^{\prime}(1) = E(D)$. Ainsi
$f^{\prime}(1) = (G_{D})^{\prime}(1) - 1 = E(D) - 1 \leq 0.$

$f^{\prime}(1) = E(D) - 1 \leq 0$

$\square$

**Commentaire du correcteur.** Une ligne, mais elle referme la boucle avec la partie I : c'est
ici que sert la formule $E(X) = G_{X}^{\prime}(1)$. La citer explicitement (question 3.2) est attendu. À partir
d'ici, tout le comportement du processus est gouverné par le signe de $E(D)-1$ : la « criticité » d'un
processus de branchement se lit sur la pente de $G_{D}$ en $1$.

**Question 28.2**

**Stratégie.** $f^{\prime}$ strictement croissante et $f^{\prime}(1) \leq 0$ imposent $f^{\prime} < 0$ sur $[0,1[$.
**Rédaction.** D'après 27.2, $f^{\prime}$ est strictement croissante sur $[0,1]$. Donc, pour tout $t \in [0,1[$,

$f^{\prime}(t) < f^{\prime}(1) \leq 0,$

la dernière inégalité venant de 28.1. Ainsi $f^{\prime} < 0$ sur $[0,1[$ (et $f^{\prime}(1) \leq 0$) : $f$ est strictement
décroissante sur $[0,1]$. Ses valeurs aux bornes sont

$f(0) = G_{D}(0) - 0 = p_{0}$ et $f(1) = G_{D}(1) - 1 = 1 - 1 = 0.$

$t 0 1$
signe de $f^{\prime}(t) -$ (strict sur $[0,1[$)
variations de $f p_{0} \searrow 0$

En particulier $p_{0} = f(0) > f(1) = 0$ : le cas $E(D) \leq 1$ impose automatiquement $p_{0} > 0$. $\square$

Cas $E(D) \leq 1$ : $\alpha = 1$ Cas $E(D) > 1$ : $\alpha < 1$
$\alpha = 1 1$
$1 1$

$G_{D}$
$0.5 t \mapsto t 0.5 t \mapsto t$

$G_{D}$
$\alpha$

$0 0 \beta$
$0 0.5 1 0 0.25 0.5 0.75 1$
$t t$

$GD$ est convexe et croissante avec $GD(1) = 1$. Selon que s $a_{1}$ p $e_{1}$ n $t_{2}$ e en $1$, égale à $E(D)$, est $\leq 1$ ou $> 1$, la première
bissectrice ne la c $o_{1}$ up $e_{4}$ q $u_{2}$'en $1$ (à ga $u_{8}$ che, e $x_{1}$ emple $G_{5}D(t) = 2 +_{2}t$ , $E(D) = 1$) ou en un second point $\alpha < 1$ (à droite,
exemple $GD(t) = 5 + 5t$ , $E(D) = 5$, $\alpha = 4$, $\beta = 8$).

**Commentaire du correcteur.** L'inégalité stricte $f^{\prime}(t) < f^{\prime}(1)$ pour $t < 1$ provient de la stricte
croissance de $f^{\prime}$ (question 27.2) : c'est là que cette stricte croissance, péniblement acquise, sert enfin.
Le tableau de variations avec les valeurs aux bornes $f(0) = p_{0}$ et $f(1) = 0$ est le livrable attendu;
ne pas oublier de calculer ces deux valeurs, la seconde étant la clé de la question 28.3.

**Question 28.3**

**Stratégie.** Une fonction strictement monotone s'annule au plus une fois : $1$ est donc l'unique
zéro.

**Rédaction.** D'après 28.2, $f$ est strictement décroissante sur $[0,1]$ et $f(1) = 0$. Donc, pour tout
$t \in [0,1[$, $f(t) > f(1) = 0$ : $f$ ne s'annule pas sur $[0,1[$. Comme $f(1) = 0$, l'ensemble des zéros de $f$
dans $[0,1]$ est exactement $\{1\}$ :

$\mathcal{F} = \{t \in [0,1] ; f(t) = 0\} = \{1\},$

et, d'après 25.6, $\alpha = min\mathcal{F} = 1$.

$E(D) \leq 1 =\Rightarrow \mathcal{F} = \{1\}$ et $\alpha = 1$

Interprétation. Si chaque euglène engendre en moyenne au plus un descendant, la population
s'éteint presque sûrement. Le résultat est spectaculaire dans le cas critique $E(D) = 1$ : la taille
moyenne de la population reste constante, $E(N_{j}) = 1^{j} = 1$ pour tout $j$ (question 18.4), et pourtant
la population disparaît avec probabilité $1$. Il n'y a nulle contradiction : à mesure que $j$ croît, la
population est nulle avec une probabilité tendant vers $1$, tandis que sur l'événement de plus en plus
rare où elle survit, elle est de plus en plus grande — assez pour maintenir la moyenne à $1$. C'est
exactement la situation numérique de la question 23, où $\alpha = 1$ mais où le temps d'extinction n'a
même pas d'espérance finie. $\square$

**Commentaire du correcteur.** Le point de rédaction est l'implication « strictement monotone
$\Rightarrow$ au plus un zéro »; l'interprétation attendue est la comparaison entre $E(N_{j}) = 1$ et $\alpha = 1$, qui est
le paradoxe le plus riche du sujet. Une copie qui se contente d'écrire « donc $\alpha = 1$ » sans commenter
le cas critique passe à côté de ce que l'épreuve, intitulée modélisation, cherche à évaluer.

**Question 29.1**

**Stratégie.** Identique à 28.1, avec l'inégalité renversée.
**Rédaction.** On suppose $E(D) > 1$. D'après la question 3.2 (applicable car $P(D \leq m) = 1$),
$(G_{D})^{\prime}(1) = E(D)$, donc
$f^{\prime}(1) = (G )^{\prime}(1) - 1 = E(D) - 1 > 0.$
$\frac{D}{f^{\prime}(1) = E(D) - 1 > 0}$

$\square$

**Commentaire du correcteur.** Symétrique de 28.1; l'unique attention est de ne pas oublier de
re-justifier l'applicabilité de 3.2. Avec 27.3 ( $f^{\prime}(0) < 0$), on dispose maintenant d'un changement de
signe de $f^{\prime}$, ce qui prépare le théorème des valeurs intermédiaires de la question suivante.

**Question 29.2**

**Stratégie.** Théorème de la bijection appliqué à $f^{\prime}$, continue et strictement croissante, qui change
de signe entre $0$ et $1$.
**Rédaction.** La fonction $f^{\prime}$ est polynomiale (question 27.1), donc continue sur $[0,1]$, et strictem(qeunetstciroonis2sa7n.3t)ee(tqu $fe_{\prime}$ s $($ t $1$ i$)$ on $>$ 2 $0$ 7.(2q)u.eEsltlieonréa2l9i.s1e)d, odnocncun $0$ e $\in$ b$]$ i $f$ j $e_{\prime}$ c $($ t $0$ i$)$ o$,$ n $fd_{\prime}($ e $1)\left[0,$: $1$ i$]$ l seuxris $[$ t $fe^{\prime}($ u $0$ n$),$ u $fn^{\prime}($ i $1$ q$)$ u$]$ e. O $\beta$ r $\in f]^{\prime}0(0,)1[<$ te $0$ l

que $f^{\prime}(\beta) = 0$ (l'unicité vient de l'injectivité, et $\beta /= 0$, $\beta /= 1$ car $f^{\prime}(0) /= 0 /= f^{\prime}(1)$).

$\exists!\beta \in]0,1[$ tel que $f^{\prime}(\beta) = 0$

$\square$

**Commentaire du correcteur.** Théorème de la bijection : continuité et stricte monotonie
doivent être toutes deux énoncées. La précision « $\beta \in]0,1[$ et non $[0,1]$ » vient de la stricte négativité de $f^{\prime}(0)$ et de la stricte positivité de $f^{\prime}(1)$; l'oublier est une imprécision courante. Le point
$\beta$ est le minimum de $f$, donc le point où le graphe de $G_{D}$ est parallèle à la première bissectrice.

**Question 29.3**

**Stratégie.** Le signe de $f^{\prime}$ se lit sur sa stricte croissance et son unique zéro $\beta$.
**Rédaction.** $f^{\prime}$ est strictement croissante et s'annule en $\beta$, donc

$f^{\prime} < 0$ sur $[0,\beta[, f^{\prime}(\beta) = 0, f^{\prime} > 0$ sur $]\beta,1].$

Ainsi $f$ est strictement décroissante sur $[0,\beta]$ et strictement croissante sur $[\beta,1]$. Ses valeurs remarquables sont $f(0) = p_{0} \geq 0$, $f(1) = 0$ et $f(\beta) < f(1) = 0$ (stricte croissance sur $[\beta,1]$ avec
$\beta < 1$).

$\frac{t 0 \beta 1}{signe de f^{\prime}(t) - 0 +}$

variations de $f p_{0} \geq 0 \searrow f(\beta) < 0 \nearrow 0$

$\square$

**Commentaire du correcteur.** Le tableau doit comporter les trois valeurs $f(0) = p_{0}$, $f(\beta) < 0$
et $f(1) = 0$; c'est la stricte négativité de $f(\beta)$, déduite de $f(1) = 0$ et de la croissance stricte sur
$[\beta,1]$, qui permettra d'appliquer le théorème de la bijection sur $[0,\beta]$ à la question suivante.

**Question 29.4**

**Stratégie.** Chercher les zéros de $f$ sur chacun des deux intervalles de monotonie.

**Rédaction.**
Sur $[\beta,1]$. $f$ est continue et strictement croissante, $f(\beta) < 0$ et $f(1) = 0$ : elle réalise une bijection
de $[\beta,1]$ sur $[f(\beta),0]$, donc $0$ a exactement un antécédent, à savoir $t = 1$. Le seul zéro de $f$ sur $[\beta,1]$
est $1$.
Sur $[0,\beta]$. $f$ est continue et strictement décroissante de $f(0) = p_{0}$ à $f(\beta) < 0$ : elle réalise une
bijection de $[0,\beta]$ sur $[f(\beta),p_{0}]$. Comme $f(\beta) < 0 \leq p_{0}$, la valeur $0$ appartient à cet intervalle image
et admet donc un unique antécédent, que nous notons $\alpha_{0} \in [0,\beta[$ (il est $/= \beta$ car $f(\beta) < 0$).
— si $p_{0} > 0$, alors $\alpha_{0} \in]0,\beta[$;
— si $p_{0} = 0$, alors $f(0) = 0$ et $\alpha_{0} = 0$.
Ainsi $f$ possède exactement deux zéros sur $[0,1]$ : $\alpha_{0}$ et $1$, avec $\alpha_{0} < \beta < 1$. Donc $\mathcal{F} = \{\alpha_{0},1\}$
et, d'après 25.6, $\alpha = min\mathcal{F} = \alpha < 1$.
$\frac{0}{E(D) > 1 =\Rightarrow \mathcal{F} = \{\alpha,1\} avec \alpha < \beta < 1}$

Interprétation. Dès que la fécondité moyenne dépasse strictement $1$ descendant par euglène et
par jour, la population a une probabilité strictement positive $1 - \alpha > 0$ de survivre indéfiniment :
c'est le régime sur-critique. L'extinction reste néanmoins possible (et même de probabilité $\alpha > 0$)
dès que $p_{0} > 0$, c'est-à-dire dès qu'une euglène peut être stérile — conformément à la question 26; le
risque de disparition provient alors des « accidents » des premières générations, quand la population
est encore petite. On retrouve exactement la dichotomie observée sur l'exemple de la question 21 :
$\alpha_{p} = 1$ pour $2p = E(D) \leq 1$, $\alpha_{p} = \frac{1}{p} - 1 < 1$ pour $E(D) > 1$. $\square$

**Commentaire du correcteur.** Deux subtilités. D'abord, la discussion selon le signe de $p_{0}$ : si
$p_{0} = 0$ le second point fixe est $0$ lui-même, et $\mathcal{F} = \{0,1\}$; la formulation de l'énoncé « $\mathcal{F} = \{\alpha,1\}$ »
l'englobe, mais une copie qui n'y pense pas risque d'affirmer à tort $\alpha > 0$. Ensuite, l'application du
théorème de la bijection doit se faire sur chaque intervalle de monotonie séparément : c'est la seule
manière d'obtenir « exactement deux zéros » et non « au moins deux ». Enfin, l'interprétation en
termes de seuil (transition de phase en $E(D) = 1$) est le point d'orgue de la partie III et mérite trois
lignes.

## III.E. Une application : calcul numérique de la probabilité d'extinc-
## tion

**Question 30**

**Stratégie.** Dichotomie sur $[0,1]$ avec l'invariant $a \leq \alpha \leq c$ : le signe de $f(b) = G_{D}(b)-b$ indique
de quel côté de $\alpha$ se trouve $b$.
**Rédaction.** Les questions 28 et 29 montrent que sur $[0,\alpha[$ on a $f > 0$ (dans le cas sous-critique
$f$ est strictement décroissante et $f(1) = 0$ avec $\alpha = 1$; dans le cas sur-critique $f$ est strictement
décroissante sur $[0,\beta]$ avec $f(\alpha) = 0$), et que sur $]\alpha,1]$ on a $f \leq 0$ (avec $f(1) = 0$). Le signe de $f(b)$
localise donc $b$ par rapport à $\alpha$ :

$f(b) = G_{D}(b) - b > 0 =\Rightarrow b < \alpha, f(b) \leq 0 =\Rightarrow b \geq \alpha.$

On maintient donc l'invariant $a \leq \alpha \leq c$ : initialement $a = 0 \leq \alpha \leq 1 = c$; à chaque tour, si $f(b) > 0$
on remplace $a$ par $b$, sinon on remplace $c$ par $b$. La longueur $c - a$ est divisée par $2$ à chaque tour,
donc tend vers $0$ : on itère tant que $c - a >$ `epsilon`. À la sortie, $a \leq \alpha \leq c$ et $c - a \leq$ `epsilon`,
donc $c$ est une valeur approchée de $\alpha$ par excès à `epsilon` près : on renvoie `c`.

`def proba_extinction(epsilon):`
`a = 0`
`c = 1`
```
while c - a > epsilon: # ligne 4 : on itere tant que l'encadrement est trop large
b = (a+c)/2
if G_D(b) - b > 0:
a = b # ligne 7 : b < alpha, on remonte la borne inferieure
else:
c = b # ligne 9 : b >= alpha, on abaisse la borne superieure
return c # ligne 10 : c >= alpha et c - alpha <= epsilon
```
```
while c - a > epsilon: a = b c = b return c
```
$\square$

**Terminaison et coût.** Après $k$ tours, $c - a = 2^{-k}$ : la boucle s'arrête dès que $2^{-k} \leq \epsilon$, soit
après $k = \lceil log_{2}(1/\epsilon)\rceil$ tours, chacun coûtant un appel à `G_D`. Le coût est donc logarithmique en $1/\epsilon$ :
pour $\epsilon = 10^{-6}$, une vingtaine d'appels suffisent.

**Commentaire du correcteur.** Trois pièges. Le premier est le sens des affectations : il faut avoir
compris que $f > 0$ avant $\alpha$ et $f \leq 0$ après, sans quoi on inverse `a` et `c`. Le deuxième est la valeur
renvoyée : l'énoncé demande une approximation par excès, donc `c` et non `b` ni `(a+c)/2` — renvoyer
$b$ ou le milieu ne garantit pas $\geq \alpha$. Le troisième est le test de la boucle : `while c - a > epsilon`
garantit $c - a \leq \epsilon$ à la sortie; écrire `>=` donnerait un tour de trop sans erreur logique. Remarquons
enfin que l'algorithme converge aussi dans le cas sous-critique, où $\alpha = 1$ : $f(b) > 0$ pour tout $b < 1$,
donc `a` croît vers $1$ tandis que `c` reste égal à $1$, et la fonction renvoie $1$.
## Partie IV. Tracés de graphes

**Question 31.1**

**Stratégie.** La moyenne empirique des $t^{X_{j}}$ a pour espérance $G_{X}(t)$ et pour variance $V (t^{X})/n \leq$
$1/n$ : appliquer l'inégalité de Bienaymé-Tchebychev.
**Rédaction.** Soit $t \in [0,1]$. Pour $j \in \{0,...,n - 1\}$, posons $Y_{j} = t^{X_{j}}$. Comme $X_{j}$ a la même
loi que $X$, la variable $Y_{j}$ a la même loi que $t^{X}$ ; d'après les questions 1.5 et 1.6, elle admet une

espérance $E(Y_{j}) = G_{X}(t)$ et une variance $V (Y_{j}) = V (t^{X}) \leq 1$. De plus, les $X_{j}$ étant indépendantes,
les $Y_{j} = \varphi(X_{j})$ (images par une même fonction $\varphi : x \mapsto t^{x}$) sont indépendantes.

Posons $M_{n} = \frac{1}{n} \sum_{j=0}^{n-1}Y_{j}$. Par linéarité de l'espérance,

$E(M_{n}) = \frac{1}{n} \sum_{j=0}^{n-1}E(Y_{j}) = \frac{1}{n} \cdot nG_{X}(t) = G_{X}(t),$

et, les $Y_{j}$ étant indépendantes (donc la variance de la somme est la somme des variances) :

$V (M_{n}) = \frac{1}{n^{2}} \sum_{j=0}^{n-1}V (Y_{j}) = \frac{1}{n^{2}} \cdot nV (t^{X}) = \frac{V (t^{X})}{n} \leq \frac{1}{n}.$

L'inégalité de Bienaymé-Tchebychev appliquée à $M_{n}$ (qui admet une variance) donne, pour tout
$\epsilon > 0$ : $\bigl( \bigr)$
$P \vert M_{n} - E(M_{n})\vert \geq \epsilon \leq \frac{V (M_{n})}{\epsilon^{2}} \leq \frac{1}{n\epsilon^{2}}.$

$P \left(\vert\frac{1}{n} \sum_{j=0}^{X}t - G_{X}(t)\vert \geq \epsilon\right) \leq \frac{1}{n\epsilon^{2}}$
$\left( n_{-1} j \right)$

$\square$

**Commentaire du correcteur.** Il faut faire apparaître les trois ingrédients : $E(M_{n}) = G_{X}(t)$
(question 1.5), $V (M_{n}) = V (t^{X})/n \leq 1/n$ (question 1.6 et indépendance), puis Bienaymé-
Tchebychev. L'erreur la plus fréquente est d'oublier le carré au dénominateur de $V (M_{n}) =$
$\frac{1}{n^{2}} \sum V (Y_{j})$, ou d'utiliser l'additivité de la variance sans invoquer l'indépendance — c'est précisément là que sert l'hypothèse « $X_{j}$ indépendantes ». Il faut aussi justifier que les $Y_{j}$ héritent
de l'indépendance des $X_{j}$ (images par une même fonction déterministe). C'est ici, enfin, que
la majoration grossière $V (t^{X}) \leq 1$ de la question 1.6 devient précieuse : elle est universelle,
indépendante de la loi de $X$, ce qui rend la méthode utilisable alors même que $G_{X}$ est inconnue.

**Question 31.2**

**Stratégie.** Passer au complémentaire et majorer la probabilité d'une réunion par la somme des
probabilités (sous-additivité).
**Rédaction.** Pour $i \in \{0,...,p\}$, posons $t_{i} = \frac{i}{p} \in [0,1]$. L'événement $A_{i}$ s'écrit

$A_{i} = \left(\vert\frac{1}{n} \sum_{i}^{X_{j}}_{j=0}t - G_{X}(t_{i})\vert < \epsilon\right),$ donc $A_{i} = \left(\vert\frac{1}{n} \sum_{i}^{X_{j}}_{j=0}t - G_{X}(t_{i})\vert \geq \epsilon\right).$
$\left( n_{-1} \right) \left( n_{-1} \right)$

D'après la question 31.1 appliquée à $t = t_{i}$, $P\bigl(A_{i}\bigr) \leq \frac{1}{n\epsilon^{2}}$. Or, par les lois de De Morgan,

$\bigcap_{i=0}^{p}A_{i} = \bigcup_{i=0}^{p}A_{i},$

et la sous-additivité de la probabilité donne

$P \Bigl(\bigcup_{i=0}^{p}A_{i}\Bigr) \leq \sum_{i=0}^{p}P\bigl(A_{i}\bigr) \leq \frac{p + 1}{n\epsilon^{2}}$

(il y a $p + 1$ termes, pour $i$ de $0$ à $p$). En passant au complémentaire :

$P \Bigl(\bigcap_{i=0}^{p}A_{i}\Bigr) = 1 - P \Bigl(\bigcup_{i=0}^{p}A_{i}\Bigr) \geq 1 - \frac{p + 1}{n\epsilon^{2}}$

$\square$

**Commentaire du correcteur.** Deux points de vigilance. Le premier : le nombre de termes
est $p + 1$ et non $p$ — c'est l'origine du $(p + 1)$ au numérateur et l'erreur d'unité la plus fréquente.
Ldéc'eihnasdneéctpoilenlondnda: $X$ nocn$,$ e$.$;$.$ uc$.$ t'$,$ iel $X$ sistehseeu)u.rleUeumnxee,ncctoaprlialeesqsou $A$ u $i_{i}$ sm-nauedldtsiioptnilviteitrpéaaist $P$ iln $($ e $\bigcup$ sdép $B$ pro $e^{i})$ nbda $\leq$ banil $\sum$ titsé(s $P$ ilc $($ so $B$ m $s^{i}$ o$)$ mn,tevtcatolrnaabsittlreuunsitaesnfssauuhrtyeleploomuthêrdmèseee.

$0 n-1$
Noter enfin que l'inégalité n'a d'intérêt que si $n\epsilon^{2} > p+1$, sans quoi le minorant est négatif et l'énoncé
est vide.

**Question 31.3**

**Stratégie.** Rendre le terme d'erreur $\frac{p + 1}{n\epsilon^{2}}$ inférieur à $\eta$.

**Rédaction.** D'après 31.2, il suffit que $1- \frac{p + 1}{n\epsilon^{2}} \geq 1-\eta$, c'est-à-dire $\frac{p + 1}{n\epsilon^{2}} \leq \eta$, soit encore (tous

les termes étant strictement positifs)

$n \geq \frac{p + 1}{\eta \epsilon^{2}} =\Rightarrow P \Bigl(\bigcap_{i=0}^{p}A_{i}\Bigr) \geq 1 - \eta$

$\square$

**Commentaire du correcteur.** Condition suffisante : il n'est pas demandé qu'elle soit nécessaire, et elle ne l'est pas (Bienaymé-Tchebychev est très pessimiste). Le sens des inégalités lors du
passage de $n$ au dénominateur mérite une seconde de vigilance ( $n > 0$). Retenir la dépendance : le
coût explose en $1/\epsilon^{2}$, ce qui est la signature de toute méthode de Monte-Carlo — pour gagner un
chiffre significatif, il faut multiplier la taille d'échantillon par $100$.

**Question 32.1**

**Stratégie.** Reconnaître la condition de 31.3, rendue entière par `int(...)+1`.
**Rédaction.** La ligne 4 est
```
n = int((p+1)/(eta*epsilon**2))+1
```
La fonction `int` tronque un réel positif vers $0$, c'est-à-dire renvoie sa partie entière. En notant
$q = \frac{p + 1}{\eta\epsilon^{2}} > 0$, la ligne 4 pose $n = \lfloor q\rfloor + 1$, donc $n > q$ et en particulier

$n \geq \frac{p + 1}{\eta \epsilon^{2}}.$

C'est exactement la condition suffisante établie à la question 31.3. La ligne 4 choisit donc la taille de
l'échantillon de sorte que la probabilité que les $p+1$ encadrements soient tous simultanément vérifiés
soit au moins $1 - \eta$ ; c'est le plus petit entier strictement supérieur à $q$, donc un choix minimal (au
plus une unité de trop) parmi ceux qui garantissent le niveau de confiance demandé. $\square$

**Commentaire du correcteur.** La réponse doit relier la ligne à la question 31.3 : dire seulement
« on calcule un entier » ne rapporte rien. Le `+1` doit être justifié (assurer une inégalité large après
troncature); on peut signaler que `int` ne coïncide avec la partie entière que pour les réels positifs,
ce qui est le cas ici. Enfin, il est pertinent d'observer que $n$ croît comme $1/\epsilon^{2}$ : diviser la largeur de
la bande par $10$ multiplie le temps de calcul par $100$.

**Question 32.2**

**Stratégie.** Identifier la double boucle comme le calcul des $p + 1$ moyennes empiriques de la
question 31.2.
**Rédaction.** La ligne 5 a construit une liste `echantillon` de $n$ réalisations indépendantes de $X$,
qui joue le rôle de l'échantillon $X_{0},...,X_{n-1}$.
Les lignes 7 et 8 forment la boucle interne : pour l'abscisse $i$ fixée par la boucle externe (ligne 6),
on parcourt tout l'échantillon et l'on accumule dans `y_empir[i]` les quantités $\frac{x[i]^{echantillon[j]}}{n}$.

Comme `y_empir[i]` était initialisée à $0$ (ligne 3), on obtient à la sortie de la boucle interne

`y_empir[i]` $= \frac{1}{n} \sum_{j=0}^{n-1}\bigl(\frac{i}{p}\bigr)^{X_{j}} ,$

cl''eesstti-mà-adtieruerldae **m** M **o** o **y** n **e** t **n** e **n**-C **e** a **e** r **m** lo **p** d **ir** e **iq** $G$ **u** $e_{X}\bigl(a_{\frac{i}{p}}$ p $\bigr)$ p. aAruaitsrseamnetndtadnits, ll'aévdéonuebmleenbtou $Ac^{i}$ ledceallcaulqeuleesst $p$ io $+$ n $1$ 31o.r2do:ncn'éeesst

de la courbe empirique aux abscisses $0, \frac{1}{p},...,1$. $\square$

**Commentaire du correcteur.** Il faut faire apparaître la formule mathématique, pas seulement
décrire le code. Deux détails que le correcteur remarquera : la division par `n` est effectuée **dans**
l'accumulation (ce qui est équivalent à diviser à la fin, et légèrement plus stable numériquement), et
le **même** échantillon est utilisé pour toutes les abscisses — c'est un choix délibéré, qui économise les
simulations mais qui rend les événements $A_{i}$ dépendants entre eux : d'où l'usage de la sous-additivité,
et non de l'indépendance, en 31.2. Signalons enfin que pour $i = 0$ on calcule $0^{X_{j}}$, qui vaut $1$ si $X_{j} = 0$
et $0$ sinon : la moyenne empirique estime alors $P(X = 0) = G_{X}(0)$, conformément à la question 1.2.

**Question 32.3**

**Stratégie.** Reconnaître la construction de la bande de confiance de demi-largeur $\epsilon$.
**Rédaction.** Les lignes 9 et 10 construisent deux listes de $p + 1$ ordonnées :

`ymax[i]` $=$ `y_empir[i]` $+ \epsilon,$ `ymin[i]` $=$ `y_empir[i]` $- \epsilon.$

Cq `ym` ue `a` e `x` ssoeentttrcoleeuusvxeddeleuax `y` v `m` ae `i` lxe `n` tu)rrédmeéxliitamécsitteedne $Gt_{X}$ ld' $\bigl($ ion $\frac{i}{p}$ nt $\bigr)$ ec.rvuLanelesle **b** d **a** $\bigr]$ e **n** u $Y$ **d** $x^{i}$ **e**$-$ c **d** o **e** u $\epsilon,$ r **c** b **o** $Y$ e **n** $s^{i}$ **fi** $+$ **a** tr **n** a $\epsilon$ **c** c **e** $\bigl[$ éeddseaanluasrxgleeliqugurneeclsonl1'sé1tvaéennttee1m2 $2$ e $\epsilon$ (nltaesu $A$ tp $o^{i}$ ouairnffitdsremdlaee

courbe empirique, à l'intérieur de laquelle le graphe de $G_{X}$ se trouve avec probabilité au moins $1-\eta$
(questions 31.2 et 31.3, grâce au choix de $n$ à la ligne 4). $\square$

$1 y^{max}$

$0.8$
$G_{X}$
$0.6$

$0.4 y_{min}$

$0 0.2 0.4 0.6 0.8 1$
$t$

Question 32.4 : les $p + 1$ segments verticaux $[Mi,Ni]$ (en rouge, ici $p = 5$), de longueur $2\epsilon$ chacun, et la courbe de $GX$
qui les traverse tous avec probabilité au moins $1 - \eta$. La bande orange est la zone comprise entre **ymin** et **ymax**.

**Commentaire du correcteur.** On attend le mot « intervalle de confiance » (ou bande de
confiance) et le lien explicite avec l'événement $A_{i}$ : la bande n'est pas un ornement graphique, elle
est la traduction visuelle de l'encadrement probabiliste. Une réponse complète précise que la largeur
$2\epsilon$ est constante (ce qui est une conséquence de la majoration universelle $V (t^{X}) \leq 1$, indépendante
de $t$) : un intervalle de confiance plus fin serait possible pour les $t$ proches de $0$ ou de $1$, où la variance
est faible.

**Question 32.4**

**Stratégie.** Longueur : soustraire les ordonnées. Probabilité : traduire « $G_{X}$ coupe le segment
$[M_{i},N_{i}]$ » par l'événement $A_{i}$ et appliquer 31.2–31.3.
**Rédaction.** Longueur des segments. Pour $i \in \{0,...,p\}$, les points $M_{i} = ($ `x[i]`$,$ `ymax[i]`$)$ et
$N_{i} = ($ `x[i]`$,$ `ymin[i]`$)$ ont la même abscisse : le segment $[M_{i},N_{i}]$ est vertical et sa longueur vaut

`ymax[i]` $-$ `ymin[i]` $= \bigl($ `y_empir[i]` $+ \epsilon\bigr) - \bigl($ `y_empir[i]` $- \epsilon\bigr) = 2\epsilon.$

d'abIsnctiesrsseec `x` t `[` io `i` n`]` a $=$ v $e_{\frac{i}{p}}$ c ldeegcreapghrea.pLhee,gàraspahveoidre $\bigl(G_{\frac{i}{p}}^{X},Gc_{X}$ ou $(p_{\frac{i}{p}})$ e $\bigr)$ l,easesgomneonrtd $[$ o $M$ n $n^{i},$ é $Ne^{i}$ c$]$ osmi eptrisseeuelenmtreent `ym` si `in` le `[` p `i]` oinett

`ymax[i]`, c'est-à-dire si et seulement si

`y_empir[i]` $- \epsilon < G_{X}\bigl(\frac{i}{p}\bigr) <$ `y_empir[i]` $+ \epsilon,$

ce qui, d'après la question 32.2, est exactement la réalisation de l'événement $A_{i}$ de la question 31.2.
Par conséquent, l'événement « le graphe de $G_{X}$ coupe les $p + 1$ segments » est $\bigcap_{i=0}^{p} A_{i}$. Comme la
ligne 4 impose $n \geq \frac{p + 1}{\eta\epsilon^{2}}$ (question 32.1), les questions 31.2 et 31.3 donnent

chaque segment $[M_{i},N_{i}]$ est de longueur $2\epsilon, P\Bigl($ la courbe de $G_{X}$ coupe les $p + 1$ segments $\Bigr) = P\Bigl(\bigcap_{i=0}^{p}A_{i}\Bigr) \geq 1 - \eta$

$\square$

**Commentaire du correcteur.** Le calcul de la longueur est immédiat; le point à soigner est la
traduction géométrique de l'événement $A_{i}$ — c'est là que se joue la question. Attention à la logique :
oqdnues'idl $p$ él $+$ me o $1$ cnostnertgeimeqneutn.etUsl'énsivmédneuerlntmaieenrnétmp«oeinnltat,(ccso'oeuusrtvbeuennttermabvaaenlrsdfeoerldmeesuc $p$ léo $+$ n:fi $1$ laanspecgeromgbleoanbbtaislliet»,éde $1$ istt$-$ e $\bigcap$ s $\eta$ im $A$ p $u^{i}$ o,lrtetatennéseuo)nr, les'teeunnlsoeenmmesbunlert

chaque segment séparément — c'est tout l'intérêt du facteur $(p + 1)$ payé en 31.2.

**Question 33**

**Stratégie.** Ici la loi de $X$ est connue (la liste des $p_{n}$) : il n'y a plus rien à simuler, on évalue
directement le polynôme $G_{X}(t) = \sum_{n=0}^{m} p_{n}t^{n}$ en les $p + 1$ abscisses.

**Rédaction.** Puisque $P(X \leq m) = 1$, la question 3.1 donne

$G_{X}(t) = \sum_{n=0}^{m}P(X = n)t^{n} = \sum_{n=0}^{m}$ `liste[n]` $\cdot t^{n}.$

Il suffit donc, pour chaque abscisse `x[i]` $= \frac{i}{p}$, d'accumuler les $m + 1$ termes `liste[n]` $\cdot$ `x[i`$]^{n}$, puis
de tracer.

`def trace2(p, liste):`
```
x = [i/p for i in range(p+1)] # ligne 2 : les p+1 abscisses 0, 1/p, ..., 1
y = [0 for i in range(p+1)] # ligne 3 : accumulateurs, initialises a 0
m = len(liste)-1
for i in range(p+1): # ligne 5 : boucle sur les abscisses
for n in range(m+1): # ligne 6 : boucle sur les valeurs de X
y[i] = y[i] + liste[n]*x[i]**n # ligne 7 : terme p_n * t^n
plt.plot(x, y) # ligne 8
plt.show() # ligne 9
```
`x = [i/p for i in range(p+1)]`$,$ `y = [0 for i in range(p+1)]`$,$ `range(p+1)`$,$ `range(m+1)`$,$
```
y[i] = y[i] + liste[n]*x[i]**n`$,$ `plt.plot(x, y)`$,$ `plt.show()
```
$\square$

**Vérification sur l'exemple de l'énoncé.** Pour `trace2(10, [0.4, 0.6])` : $m = 1$, $p_{0} = 0,4$,
$p_{1} = 0,6$, donc $G_{X}(t) = 0,4+0,6t$ — c'est bien la fonction génératrice de $\mathcal{B}(3/5)$ d'après la question
2 avec $n = 1$, $p = 0,6$. La fonction trace onze points alignés, de $(0;0,4)$ à $(1;1)$, ce qui redonne
$G_{X}(0) = P(X = 0) = 0,4$ et $G_{X}(1) = 1$ (question 1.2).
**Commentaire du correcteur.** Quatre pièges. (i) Le nombre de points est $p + 1$ et non $p$ :
`range(p+1)` partout. (ii) La boucle interne va de $n = 0$ à $n = m$ inclus, donc `range(m+1)` : oublier
le `+1` supprime le terme dominant. (iii) Il faut initialiser `y` à une liste de zéros, puisqu'on accumule;
écrire `y = []` casserait l'indexation `y[i]`. (iv) Le cas $i = 0$ repose sur `0**0 == 1` en Python, qui
redonne bien $G_{X}(0) = p_{0}$ : c'est un point où la convention mathématique et la convention Python
coïncident heureusement. On peut enfin observer la différence de nature avec `trace1` : ici aucune
simulation, donc aucune incertitude — `trace2` trace le graphe exact, tandis que `trace1` n'en donne
qu'un encadrement probabiliste. Superposer les deux tracés est la manière naturelle de visualiser la
qualité de l'estimation de Monte-Carlo.
## Bilan

Le problème referme une boucle complète, et il est utile de la voir d'un seul tenant :
— **Partie I** — l'outil : $G_{X}(t) = E(t^{X})$, croissante de $[0,1]$ dans $[0,1]$, polynomiale exactement
lorsque $X$ est presque sûrement bornée, auquel cas $E(X) = G_{X}^{\prime}(1)$ et $G_{X}$ caractérise la loi.
— **Partie II** — une somme aléatoire simple : $G_{J2} = G_{J1} \circ G_{X1}$ transforme un calcul combinatoire
pénible (question 8.5) en une composition de deux polynômes du premier degré, et l'unicité de
la partie I fait le reste.
— **Partie III** — la même composition, itérée : $a_{j+1} = G_{D}(a_{j})$, dont la limite $\alpha$ est le plus petit
point fixe de $G_{D}$. La convexité de $G_{D}$ (conséquence de $p_{m} > 0$, $m \geq 2$) et la valeur de sa pente en
$1$ (qui vaut $E(D)$, partie I) produisent la dichotomie : $E(D) \leq 1 \Rightarrow \alpha = 1$, $E(D) > 1 \Rightarrow \alpha < 1$.
— **Partie IV** — le retour au concret : $G_{X}$ étant une espérance (question 1.5) de variance majorée
par $1$ (question 1.6), une moyenne empirique l'approche à $\epsilon$ près avec confiance $1 - \eta$ dès que
$n \geq (p + 1)/(\eta\epsilon^{2})$.

Le fil conducteur est donc que toute somme aléatoire se lit comme une composition de fonctions
génératrices — un énoncé simple dont le sujet explore, en trois modèles biologiques, les conséquences
combinatoires, asymptotiques et numériques.
