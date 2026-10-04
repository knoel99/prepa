# Corrigé — Épreuve de Mathématiques

« Méthodes de calcul et raisonnement »

Banque Agro-Véto, concours d'admission 2026 — filière BCPST

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le programme officiel de la filière BCPST et sur les pièges
intrinsèques de la question, jamais sur une statistique ou une remarque de jury.

**Thème et fil directeur.** Le sujet est bâti autour d'une question de biologie devenue un classique de
la modélisation probabiliste : l'expérience de Luria et Delbrück (1943). La question posée par ces deux
chercheurs est « les bactéries résistantes le deviennent-elles parce qu'on les expose au phage (adaptation dirigée), ou bien la mutation survient-elle au hasard lors des divisions, avant toute exposition?
». Les deux hypothèses ne se distinguent pas par la moyenne du nombre de bactéries résistantes,
mais par sa dispersion : sous l'hypothèse « adaptation », chaque bactérie mute indépendamment
avec une petite probabilité et le comptage suit une loi binomiale, donc approximativement une loi
de Poisson; sous l'hypothèse « mutation spontanée », une mutation précoce engendre une grappe
entière de descendantes résistantes, et le comptage possède une queue lourde. Toute l'architecture
du sujet est le déploiement mathématique de ce contraste :
— lvaau **p** t **a** $1$ **rt** p **ie** ou **I** r éutnaeblliotild'aepPprooisxsiomna;tion binomiale $\rightarrow$ Poisson et calcule le rapport $\mathbb{V}(X)/\mathbb{E}(X)$, qui

— la **partie II** construit, par l'inégalité de Markov puis la méthode de Chernoff, deux bornes de
queue et compare leur qualité : la loi de Poisson a une queue très légère;
— la **partie III**, d'apparence purement algébrique, étudie l'opérateur $\sum a_{k}X^{k} \mapsto \sum k!a_{k}X^{k}$, qui
n'est autre que la transformée $\nu \mapsto \frac{1}{\nu} \int^{+\infty}_{0} P(s)e^{-s/\nu}ds$ — la transformée de Laplace qui servira
à fabriquer la loi de la partie IV — complétée par une question de commutant matriciel;
— la **partie IV** construit la loi de Yule–Simon, loi à queue lourde, comme mélange continu de lois
géométriques;
— la **partie V** calcule ses moments et démontre que $\mathbb{V}(X)/\mathbb{E}(X) > 1$ : la conclusion expérimentale
de Luria et Delbrück tombe alors en une ligne (question 24).

$g = 0$ mutation **précoce**
$\Rightarrow$ 5 descendantes résistantes
$g = 1$

$g = 2$

$g = 3$

mutation **tardive**
$\Rightarrow$ 1 seule

**Le mécanisme de Luria–Delbrück.** Une mutation survenue tôt dans l'arbre généalogique est transmise à toute la
descendance : le nombre final de résistantes fait des sauts énormes d'une culture à l'autre. La moyenne reste modeste,
la variance explose — c'est ce que mesure le rapport $\mathbb{V}(X)/\mathbb{E}(X)$, fil rouge du sujet (questions 4, 23.c et 24).

**Carte stratégique.** L'énoncé annonce lui-même que, « à l'exception de la dernière question, les
parties sont indépendantes ». Cette indépendance est réelle mais inégale; voici l'ordre de traitement
conseillé pour une épreuve de deux heures.
— **Commencer par la partie I** (questions 1 à 4) : quatre questions de cours ou presque, la 3 étant
la seule calculatoire. C'est le meilleur rapport points/minute du sujet, et la question 4 (réponse :
$1$) se donne en une ligne.
— **Enchaîner sur la partie III à partir de la question 10**. Les questions 10 à 17 forment
un bloc d'algèbre linéaire très classique (endomorphisme diagonal dans la base canonique, puis
commutant d'une matrice diagonale) où presque tout est immédiat : la 11 est explicitement «
sans justification », la 12, la 13 et la 14 sont du cours appliqué, la 17 se traite par un calcul de
deux produits matriciels. C'est le second gisement de points faciles.
— **La partie II** (5 à 7) est de difficulté croissante : la 5 est du cours, la 6 est une application
directe, la 7.a demande le calcul de $\mathbb{E}(e^{tX})$ pour une loi de Poisson (théorème de transfert + série
exponentielle), et la 7.b est la seule véritable optimisation du sujet. La 7.c est une question de
croissances comparées qui se répond honnêtement en trois lignes.
— **Les questions 8 et 9** (intégrales généralisées et intégration par parties itérée) demandent de la
rigueur sur la convergence; la 9 est indispensable pour comprendre la partie III, mais la partie
III algébrique (10 à 17) peut être traitée sans elles.
— **La partie IV** (18 à 20) est courte et très guidée : le changement de variable $t = e^{-s}$ de la
question 19 est le seul obstacle, et l'énoncé donne le résultat à atteindre.
— **La partie V** (21 à 24) est la plus longue et la plus technique : elle recycle systématiquement les
questions 20.a, 21.b et 22.a. C'est aussi celle où l'on peut avancer par blocs : la 21 est autonome,
la 22.b est un calcul d'intégrale isolé, et la 24 se rédige même si l'on n'a pas fait la 23, à partir
de la seule question 4.
— **Question la plus coûteuse** : la 22.c, qui exige d'assembler la somme partielle de la 22.a, le
calcul de la 22.b et deux majorations de restes. Ne l'aborder qu'une fois les questions 21 et
22.a–22.b acquises.
— **Ne jamais laisser tomber la question 24** : elle vaut cher, se rédige en quatre lignes, et referme
la boucle biologique du sujet.
## Partie I : Approximation de la loi de Poisson

Dans toute cette partie $\lambda > 0$ est fixé, $N \in \mathbb{N}^{\ast}$, et l'on suppose implicitement $N \geq \lambda$ pour que
$\lambda/N$ soit bien une probabilité (c'est sans conséquence puisque tout le travail est asymptotique en
$pN \rightarrow= +\lambda/\infty N$).dLeedmevileineuir croénsitsiteanntte $N$ etbadcetésruiersvi;vcrhea. cLuanev,airniadbélpeen $X$ damcommenpttedleessabuatcrteésr,ieaslavivparnobteasbiàlitlaé
$N N$
fin de l'expérience.

**Question 1**

**Stratégie.** Reconnaître le schéma de Bernoulli : $N$ épreuves identiques et indépendantes, deux
issues, même probabilité de succès.
**Rédaction.** Pour $i \in \{1,...,N\}$, notons $B_{i}$ la variable de Bernoulli qui vaut $1$ si la $i$-ième bactérie devient résistante et survit, $0$ sinon. Par hypothèse, $B_{i} \sim \mathcal{B}(\lambda/N)$ et les $B_{i}$ sont mutuellement
indépendantes. Le nombre de bactéries vivantes à la fin est

$X_{N} = \sum_{i=1}^{N}B_{i},$

somme de $N$ variables de Bernoulli indépendantes de même paramètre : c'est exactement la définition

d'une loi binomiale. Donc $X_{N}(\Omega) = \{0,1,...,N\}$ et

$X_{N} \sim \mathcal{B}\bigl(N, \frac{\lambda}{N}\bigr), \forall k \in \{0,...,N\}, \mathbb{P}(X_{N} = k) = \bigl(Nk \bigr)\bigl(\frac{\lambda}{N}\bigr)^{k} \bigl(1 - \frac{\lambda}{N}\bigr)^{N-k} .$

$\square$

**Commentaire du correcteur.** La question vaut ses points à trois conditions : nommer la loi,
donner ses **deux** paramètres, et préciser le support. L'erreur la plus fréquente est d'écrire « $X_{N}$
suit une loi binomiale » sans expliciter $\mathbb{P}(X_{N} = k)$, alors que la formule sera reprise telle quelle en
question 3 : autant la poser ici. Seconde erreur : justifier le schéma de Bernoulli par « les bactéries sont
identiques » alors que c'est l' **indépendance**, explicitement donnée par l'énoncé, qui est l'hypothèse à
citer. Enfin il est de bon ton de signaler la contrainte $N \geq \lambda$ : un correcteur y voit un candidat qui
lit ce qu'il écrit.

**Question 2**

**Stratégie.** Passer par le logarithme et utiliser le développement limité $ln(1 + u) \sim u$ en $0$. À $k$
fixé, l'exposant $N - k$ est équivalent à $N$.
**Rédaction.** Soit $k \in \mathbb{N}$ fixé. Pour $N > \lambda$, on a $0 < 1 - \lambda/N < 1$, donc la quantité étudiée est
strictement positive et l'on peut écrire

$\bigl(1 - \frac{\lambda}{N}\bigr)^{N-k} = exp\bigl[(N - k)ln\bigl(1 - \frac{\lambda}{N}\bigr)\bigr].$

Quand $N \rightarrow +\infty$, $u_{N} = -\lambda/N \rightarrow 0$ et $ln(1 + u_{N}) = u_{N} + o(u_{N})$, d'où

$ln\bigl(1 - \frac{\lambda}{N}\bigr) = -\frac{\lambda}{N} + o\bigl(\frac{1}{N}\bigr),$ puis $(N - k)ln\bigl(1 - \frac{\lambda}{N}\bigr) = (N - k)\bigl(-\frac{\lambda}{N} + o\bigl(\frac{1}{N}\bigr)\bigr).$

En développant : $(N - k) \times \bigl(-\frac{\lambda}{N}\bigr) = -\lambda + \frac{k\lambda}{N} -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow -\lambda$, et $(N - k)o(1/N) = o(1) \rightarrow 0$ puisque

$(N - k)/N \rightarrow 1$. Donc $(N - k)ln(1 - \lambda/N) \rightarrow -\lambda$, et par continuité de l'exponentielle :

$N_{\rightarrow}lim_{+\infty}\bigl(1 - \frac{\lambda}{N}\bigr)^{N-k} = e^{-\lambda}.$

$\square$

**Commentaire du correcteur.** Le piège est de vouloir traiter directement une forme indéterminée « $1^{\infty}$ » sans passer par $exp\circ ln$ : c'est la seule méthode propre et elle doit apparaître. Deuxième
piège, plus subtil : $k$ est **fixé** — l'énoncé dit « soit $k$ un entier positif », donc $k$ ne dépend pas de $N$ ; si
l'on oubliait cette hypothèse (par exemple avec $k = N/2$), la limite ne serait pas $e^{-\lambda}$. Le mentionner
el $1$ en.s udneuexinfcaicsteeu(«rsàsé $k$ pfiarxéém»e)netsetsatptpourétcaiéu.sEsinvfianla,bélcer,ireet $\bigl($ m $1$ ê$-$ m $e^{\frac{\lambda}{N}}$ p $\bigr)l^{N}u^{-}s^{k}$ ra $=$ pi $\bigl($ d $1$ e$-$: l $e^{\frac{\lambda}{N}}$ s $\bigr)e^{N}$ co $\bigl($ n $1$ d$-$ f $a^{\frac{\lambda}{N}}$ ct $\bigr)e^{-}u^{k}$ r teetntdravietersr

**Question 3**

$(1 -$ **S** $\lambda$ **tr**$/$ **a** $N$ **t**$)é_{N}g_{-}$ **i** $e_{k}$**.** dDééjàcoturpaietré $\mathbb{P}$ e $($ n $Xq_{N}$ ue $=$ sti $k$ o$)$ ne2n.tLroeissebullotcrsa:valeilqeusottliaenlitm $\bigl(i_{k}^{N}$ te $\bigr)/$ d $Nu^{k}$ p,rleemfaiecrtebulroc $\lambda.^{k}$, et le facteur

**Rédaction.** Soit $k \in \mathbb{N}$ fixé. Pour $N \geq max(k,\lambda)$, la question 1 donne

$\mathbb{P}(X_{N} = k) = \bigl(Nk \bigr)\frac{\lambda^{k}}{N^{k}} \bigl(1 - \frac{\lambda}{N}\bigr)^{N-k} = \frac{N(N - 1)\cdot\cdot\cdot(N - k + 1)}{N^{k}} \cdot\frac{\lambda^{k}}{k!} \cdot \bigl(1 - \frac{\lambda}{N}\bigr)^{N-k} ,$

$\{ =\}_{:c}\{_{N} \}$

où l'on a utilisé $\bigl(_{k}^{N}\bigr) = \frac{N(N - 1)\cdot\cdot\cdot(N - k + 1)}{k!}$ (produit de $k$ facteurs au numérateur).

Étudions $c_{N}$. En divisant chacun des $k$ facteurs du numérateur par $N$ :

$c_{N} = \prod_{j=0}^{k-1} \frac{N - j}{N} = \prod_{j=0}^{k-1}\bigl(1 - \frac{j}{N}\bigr).$

C'est un produit d'un nombre fixe ( $k$) de facteurs tendant chacun vers $1$, donc $c_{N} -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 1$.

Par la question 2, $\bigl(1 - \frac{\lambda}{N}\bigr)^{N-k} \rightarrow e^{-\lambda}$. Le facteur $\lambda^{k}/k!$ est constant. Par produit de limites :

$N_{\rightarrow}lim_{+\infty}\mathbb{P}(X_{N} = k) = 1 \cdot \frac{\lambda^{k}}{k!} \cdot e^{-\lambda} = e^{-\lambda}\frac{\lambda^{k}}{k!}.$

Autrement dit, la suite de lois binomiales $\mathcal{B}(N,\lambda/N)$ converge, point par point sur les probabilités
élémentaires, vers la loi de Poisson $\mathcal{P}(\lambda)$. $\square$
**Commentaire du correcteur.** Trois fautes se rencontrent régulièrement. (i) Écrire $\bigl(_{k}^{N}\bigr) =$
$\frac{N!}{k!(N-k)!}$ et tenter de faire tendre $N!$ vers l'infini : la forme factorisée $N(N - 1)\cdot\cdot\cdot(N - k + 1)$ est
indispensable, car c'est elle qui rend visible le produit de $k$ facteurs. (ii) Oublier de préciser que $k$
est fixé, donc que le produit a un nombre constant de facteurs : c'est précisément ce qui autorise
le passage à la limite terme à terme. (iii) Conclure « $X_{N}$ converge vers une loi de Poisson » sans
préciser en quel sens : ici on démontre la convergence des probabilités $\mathbb{P}(X_{N} = k)$ à $k$ fixé, ce qui est la
définition élémentaire au programme. Une copie qui écrit soigneusement l'égalité initiale et découpe
en trois facteurs obtient tous les points, même si la rédaction de la limite de $c_{N}$ est expéditive.

**Question 4**

**Stratégie.** Cours pur : espérance et variance d'une loi de Poisson coïncident.
**Rédaction.** Si $X \sim \mathcal{P}(\mu)$ avec $\mu > 0$, alors $\mathbb{E}(X) = \mu$ et $\mathbb{V}(X) = \mu$. Par conséquent

$\frac{\mathbb{V}(X)}{\mathbb{E}(X)} = \frac{\mu}{\mu} = 1.$

Ce rapport, appelé indice de dispersion (ou facteur de Fano), vaut donc $1$ pour toute loi de Poisson,
quel que soit son paramètre : c'est une caractéristique sans paramètre, donc directement testable sur
des données. $\square$

**Commentaire du correcteur.** Question à un point, mais point stratégique : c'est le seul
endroit du sujet où l'on apprend pourquoi on calculera $\mathbb{V}(X)/\mathbb{E}(X)$ en question 23.c. Une copie
qui se contente d'écrire « $1$ » répond correctement; une copie qui ajoute la phrase « ce rapport ne
dépend pas du paramètre, il est donc utilisable comme test » prépare la question 24 et se démarque.
Le seul écueil formel est d'oublier que $\mathbb{E}(X) = \mu > 0$, ce qui légitime la division.
## Partie II : Inégalités de concentration

**Question 5**

**Stratégie.** Démonstration de cours de l'inégalité de Markov : partir de la définition de l'espérance
comme somme, ne garder que les termes $x > a$, puis minorer $x$ par $a$ sur ces termes.
**Rédaction.** Soit $X$ une variable aléatoire discrète positive admettant une espérance, et soit
$a > 0$. Notons $X(\Omega) \subset \mathbb{R}_{+}$ son support (fini ou dénombrable). Par définition,

$\mathbb{E}(X) = \sum_{x\in X(\Omega)}x\mathbb{P}(X = x),$

la famille étant sommable par hypothèse. Séparons le support en deux :

$\mathbb{E}(X) = \sum_{x\in X(\Omega) x\leq a}x\mathbb{P}(X = x)+\sum_{x\in X(\Omega) x>a}x\mathbb{P}(X = x) \geq \sum_{x\in X(\Omega) x>a}x\mathbb{P}(X = x).$

$\{ \geq_{0}$ c $\}_{a}\{_{r x\geq0} \}$

La positivité de $X$ est ce qui rend la première somme positive, donc négligeable dans le bon sens.
Sur la seconde somme, tous les $x$ vérifient $x > a$, donc $x\mathbb{P}(X = x) \geq a\mathbb{P}(X = x)$ et

$\mathbb{E}(X) \geq a\sum_{x\in X(\Omega) x>a}\mathbb{P}(X = x) = a\mathbb{P}(X > a),$

la dernière égalité étant la $\sigma$-additivité : l'événement $\{X > a\}$ est la réunion disjointe des $\{X = x\}$
pour $x \in X(\Omega)$, $x > a$. Comme $a > 0$, on divise :

$\mathbb{P}(X > a) \leq \frac{\mathbb{E}(X)}{a}.$

$\square$

**Commentaire du correcteur.** C'est une démonstration de cours : elle doit être sue par cœur
et rédigée sans hésitation. Les deux hypothèses doivent être utilisées visiblement : la positivité de $X$
(pour jeter la première somme) et $a > 0$ (pour diviser sans changer le sens). Une copie qui écrit « on
jette les termes $x \leq a$ » sans dire qu'ils sont positifs perd le cœur de l'argument. Attention aussi à la
$\sigma$-additivité : passer de $\sum_{x>a} \mathbb{P}(X = x)$ à $\mathbb{P}(X > a)$ n'est pas une évidence typographique, c'est le
système complet d'événements $\{X = x\}_{x\in X(\Omega)}$ qui l'autorise. Enfin, l'énoncé demande une inégalité
stricte $\mathbb{P}(X > a)$, plus faible que la version usuelle $\mathbb{P}(X \geq a)$ : la démonstration ci-dessus donne
d'ailleurs les deux (avec $x \geq a$ dans le second cas), il n'y a aucun piège de ce côté.

**Question 6**

**Stratégie.** Traduire l'événement $\{X > a\}$ en un événement sur $Z_{t} = e^{tX}$ par stricte croissance
de l'exponentielle, puis appliquer Markov à $Z_{t}$, qui est positive.
**Rédaction.** Soit $t \geq 0$ réel et $a > 0$.
Cas $t = 0$. Alors $Z_{0} = e^{0} = 1$, $\mathbb{E}(Z_{0}) = 1$ et $\psi(0) = ln1 = 0$; l'inégalité annoncée s'écrit
$\mathbb{P}(X > a) \leq e^{0-0} = 1$, ce qui est vrai trivialement.
Cas $t > 0$. L'application $u \mapsto e^{tu}$ est strictement croissante sur $\mathbb{R}$, donc pour tout $\omega \in \Omega$ :

$X(\omega) > a \Leftarrow\Rightarrow tX(\omega) > ta \Leftarrow\Rightarrow e^{tX(\omega)} > e^{ta} \Leftarrow\Rightarrow Z_{t}(\omega) > e^{ta}.$

Les deux événements $\{X > a\}$ et $\{Z_{t} > e^{ta}\}$ sont donc égaux, et en particulier de même probabilité.
La variable $Z_{t} = e^{tX}$ est à valeurs strictement positives, et elle admet une espérance puisque
$\psi(t) = ln(\mathbb{E}(Z_{t}))$ est supposée bien définie sur $\mathbb{R}_{+}$ (ce qui signifie précisément que $\mathbb{E}(Z_{t})$ existe et
est $> 0$). Le seuil $e^{ta}$ est strictement positif. L'inégalité de Markov de la question 5, appliquée à $Z_{t}$
avec le seuil $e^{ta}$, donne

$\mathbb{P}(X > a) = \mathbb{P}\bigl(Z_{t} > e^{ta}\bigr) \leq \frac{\mathbb{E}(Z_{t})}{e^{ta}} = \mathbb{E}(Z_{t})e^{-ta}.$

Or par définition $\mathbb{E}(Z_{t}) = e^{\psi(t)}$, d'où

$\forall t \geq 0, \mathbb{P}(X > a) \leq e^{\psi(t)-ta}.$

$\square$

**Commentaire du correcteur.** Le point technique est l'égalité des deux événements, pas seulement une inclusion : elle repose sur la stricte croissance de $u \mapsto e^{tu}$, valable uniquement pour $t > 0$
— d'où le traitement séparé de $t = 0$, que beaucoup de copies oublient alors que l'énoncé écrit bien
« $t$ réel positif ». Les deux hypothèses de Markov doivent être vérifiées explicitement sur $Z_{t}$ : positivité (immédiate, l'exponentielle est $> 0$) et existence de l'espérance (donnée par l'hypothèse sur $\psi$).
Dernière subtilité, la meilleure : l'inégalité est valable pour tout $t \geq 0$, donc la vraie conclusion est
$\mathbb{P}(X > a) \leq inf_{t\geq0} e^{\psi(t)-ta}$ — c'est cette remarque, qu'on peut placer ici en une phrase, qui rend la
question 7.b naturelle. C'est la méthode de Chernoff.

**Question 7.a**

**Stratégie.** Théorème de transfert : $\mathbb{E}(e^{tX}) = \sum_{k} e^{tk}\mathbb{P}(X = k)$. Reconnaître la série exponentielle, dont le rayon de convergence est infini : c'est ce qui garantit l'existence pour tout $t$.
**Rédaction.** Soit $X \sim \mathcal{P}(\lambda)$ avec $\lambda > 0$, et soit $t \geq 0$. On a $X(\Omega) = \mathbb{N}$ et $\mathbb{P}(X = k) = e^{-\lambda}\lambda^{k}/k!$.
Psiaertlesetuhléeomrèemntesdielatrfaanmsfiellret $\bigl($ a $ep_{t}p_{k}$ l $e$ i $q_{-}u_{\lambda}$ é $\lambda_{k}$ à$/$ l $k$ a$!\bigr)$ fonctieosnt $u$ so $\mapsto$ mm $e^{t}a^{u}$ b,llea, veatraialobrlse $\mathbb{E}Z(_{t}Z=)ee^{tX}$ n easdtmlaetsuomnemees.péOrranccees

$k\in\mathbb{N} t$
termes sont positifs et
$k$
$\sum_{k=0}^{+\infty tk}e e^{-\lambda}\frac{\lambda^{k}}{k!} = e\sum_{k=0}^{+\infty -\lambda} \frac{\bigl(\lambda e^{t}\bigr)}{k!}.$

La série exponentielle $\sum_{k} u^{k}/k!$ converge pour tout réel $u$ et vaut $e^{u}$ ; ici $u = \lambda e^{t}$, réel bien défini.
La série converge donc, la famille est sommable (termes positifs), $Z_{t}$ admet une espérance et
$\mathbb{E}(Z_{t}) = e^{-\lambda}e^{\lambda e^{t}} = exp\bigl(\lambda\bigl(e^{t} - 1\bigr)\bigr) > 0.$

Ainsi $\psi(t) = ln(\mathbb{E}(Z_{t}))$ est bien définie pour tout $t \geq 0$ (et même pour tout $t \in \mathbb{R}$), et

$\forall t \geq 0, \psi(t) = \lambda\bigl(e^{t} - 1\bigr).$

$\square$

**Commentaire du correcteur.** Il y a ici deux choses à faire, et l'énoncé le dit (« justifier ...
et déterminer ») : justifier l'existence, puis calculer. Beaucoup de copies se jettent sur le calcul et
perdent la moitié des points. La justification tient en une phrase, mais elle doit citer le théorème
de transfert et la convergence de la série exponentielle sur $\mathbb{R}$ tou $t_{t}$ entier. Piège de calcul classique :
oublier le facteur $e^{-\lambda}$, ou écrire $\sum(\lambda e^{t})^{k}/k! = e^{\lambda}e^{t}$ au lieu de $e^{\lambda e}$ . Enfin, on notera en passant que
$\psi(0) = 0$ et $\psi^{\prime}(0) = \lambda = \mathbb{E}(X)$ : la fonction $\psi$ est la log-fonction génératrice des moments, et ses
dérivées en $0$ redonnent les cumulants. Rien de tout cela n'est exigible, mais une remarque juste est
toujours bien reçue.

**Question 7.b**

**Stratégie.** On dispose d'une famille de bornes indexée par $t \geq 0$ : on choisit le $t$ qui la minimise.
On minimise donc $\varphi(t) = \psi(t) - ta = \lambda(e^{t} - 1) - ta$ sur $\mathbb{R}_{+}$. L'hypothèse $\lambda \leq a$ sert exactement à
garantir que le point critique est dans $\mathbb{R}_{+}$.

**Rédaction.** D'après les questions 6 et 7.a, pour tout $t \geq 0$ :
$\mathbb{P}(X > a) \leq e^{\varphi(t)}, \varphi(t) = \lambda\bigl(e^{t} - 1\bigr) - ta.$

La fonction $\varphi$ est dérivable sur $\mathbb{R}_{+}$ avec $\varphi^{\prime}(t) = \lambda e^{t} - a$. Comme $\lambda > 0$,
$\varphi^{\prime}(t) \geq 0 \Leftarrow\Rightarrow e^{t} \geq \frac{a}{\lambda} \Leftarrow\Rightarrow t \geq ln\Bigl(\frac{a}{\lambda}\Bigr) =: t^{\ast}.$

L'hypothèse $\lambda \leq a$ donne $a/\lambda \geq 1$, donc $t^{\ast} = ln(a/\lambda) \geq 0$ : le point critique appartient bien à
l'intervalle $\mathbb{R}_{+}$ sur lequel la borne est valable. La fonction $\varphi$ est donc décroissante sur $[0,t^{\ast}]$ puis
croissante sur $[t^{\ast},+\infty[$ : elle atteint son minimum sur $\mathbb{R}_{+}$ en $t^{\ast}$.

$\frac{t 0 t^{\ast} = ln(a/\lambda) +\infty}{\varphi^{\prime}(t) - 0 +}$

$\varphi \searrow \varphi(t^{\ast}) \nearrow$

$\ast t^{\ast}$
Calculons $\varphi(t )$. On a $e = a/\lambda$, donc

$\varphi(t^{\ast}) = \lambda\Bigl(\frac{a}{\lambda} - 1\Bigr) - aln\Bigl(\frac{a}{\lambda}\Bigr) = a - \lambda - alna + aln\lambda.$

En choisissant $t = t^{\ast}$ dans l'inégalité de la question 6 :

si $\lambda \leq a, \mathbb{P}(X > a) \leq exp(aln\lambda - alna + a - \lambda).$

$\square$

**Commentaire du correcteur.** La question teste la compréhension de la question 6 : l'inégalité
y est vraie pour tout $t \geq 0$, donc on a le droit — et l'intérêt — de choisir le meilleur. Une copie qui
« devine » $t = ln(a/\lambda)$ et vérifie que le calcul tombe juste obtient la formule, mais une copie qui
justifie par une étude de variations obtient en plus la rigueur attendue. Le rôle de l'hypothèse $\lambda \leq a$
doit être explicité : sans elle $t^{\ast} < 0$, le minimum sur $\mathbb{R}_{+}$ serait atteint en $t = 0$ et donnerait la borne
triviale $\mathbb{P}(X > a) \leq 1$ — c'est cohérent, car pour $a < \lambda_{\ast}$ l'événement $\{X > a\}$ n'a rien d'improbable.
Piège de calcul : le terme $-\lambda$ vient de $\lambda\times(-1)$ dans $\lambda(e^{t} -1)$, et le terme $+a$ de $\lambda\times \frac{a}{\lambda}$ ; les intervertir
est l'erreur de signe la plus fréquente. Enfin l'écriture $aln\lambda - alna = -aln(a/\lambda)$ est plus lisible
pour la question suivante.

**Question 7.c**

rapp **S** o **t** r **r** t **a** e **t** t **ég** re **ie** g**.** arCdoermspoanrelrog $\lambda$ a$/$ r $a$ ith(mMea.rkov) et $e^{-aln(a/\lambda)+a-\lambda}$ (Chernoff) quand $a \rightarrow +\infty$ : former le

**Rédaction.** Notons, pour $a > \lambda$,

$B_{5}(a) = \frac{\mathbb{E}(X)}{a} = \frac{\lambda}{a}$ et $B_{7}(a) = exp(aln\lambda - alna + a - \lambda) = exp\Bigl(-aln \frac{a}{\lambda} + a - \lambda\Bigr),$

en utilisant $\mathbb{E}(X) = \lambda$ pour la loi de Poisson. Ces deux quantités sont strictement positives; formons
le logarithme de leur rapport :

$ln \frac{B_{7}(a)}{B_{5}(a)} = -aln \frac{a}{\lambda} + a - \lambda - ln\lambda + lna = -aln \frac{a}{\lambda} + ln \frac{a}{\lambda} + a - \lambda = -(a - 1)ln \frac{a}{\lambda} + a - \lambda.$

qPuoeso $a$ ns$-u\lambda=\sim aa/$. $\lambda$ C $\rightarrow$ om $+$ m $\infty$ e. $ln$ L $a$ e t $\rightarrow$ erm $+$ e $\infty$ d,oomninaa $a$ nt $ln$ es $a$ t $\gg-(aa$,$-$ do $1$ n$)$ c $ln(a/\lambda)$, qui est équivalent à $-alna$, tandis

$ln \frac{B_{7}(a)}{B_{5}(a)} a_{\rightarrow}\sim_{+\infty} -alna -_{a}-_{\rightarrow}-_{+}-_{\infty}\rightarrow -\infty,$ d'où $\frac{B_{7}(a)}{B_{5}(a)} -_{a}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 0.$

En particulier $B_{7}(a) < B_{5}(a)$ pour $a$ assez grand, et le rapport tend vers $0$ : la borne de la question
7.b est infiniment meilleure.

Quand $a \rightarrow +\infty,$ la borne de la question 7.b l'emporte : $B_{7}(a) = o(B_{5}(a)).$

Interprétation : Markov ne donne qu'une décroissance en $1/a$ (polynomiale), alors que la méthode
de Chernoff donne une décroissance en $e^{-alna}$, plus rapide que n'importe quelle exponentielle. C'est
la traduction quantitative du fait que la loi de Poisson a une queue très légère — à opposer, en fin
de sujet, à la queue lourde de la loi de Yule–Simon. $\square$

$10^{-1}$ Markov (Q5) : $\lambda/a$
$)$
$a$ Chernoff (Q7.b)
$>$
$X( 10^{-6}$
$\mathbb{P}$
r
us
e $-11$
nr $10$
o
b

$10^{-16}$
$2 4 6 8 10 12 14$
$a$

Question 7.c, illustration **(** $\lambda = 2$**, échelle logarithmique en ordonnée). Les deu** $x_{-7}$ **bornes coïncident en** $a = \lambda$**, puis**
**se séparent brutalement : en** $a = 14$**, Markov donne** $0,14$ **et Chernoff environ** $2 \cdot 10$ **.**

**Commentaire du correcteur.** La question demande une comparaison asymptotique : répondre
« la 7.b est meilleure » sans calcul ne vaut rien, il faut produire le rapport ou une comparaison de
logarithmes. L'erreur classique est de comparer $B_{7}$ à $B_{5}$ en oubliant que $\mathbb{E}(X) = \lambda$ dans la borne
de Markov : sans cette substitution, on ne sait pas quoi comparer. Deuxième erreur : conclure de
$l$ dp $n$ eos $B$ ur $l^{7}$ o $a$ g $\rightarrow$ a $\geq$ ri$-$ t $\lambda$ h $\infty$,mreéqsgu)iemqu $B$ e$'^{7}$ ijlu $<$ fsatue $B$ m $t^{5}$ ée,tnuatldopireesrr.tqUiunenene $l$ t $n$ co $B$ pp $u^{5}$ iies $\rightarrow$ qquue$-$ i $\infty$ s $a$ ig $\rightarrow$ naaul $+$ ses $\infty$ iqu—,emlcao'enbstotrrebniqeeund'eellelCerhaaeprcpnooomrfftpn(ro'iesuslt'laavratdliaicffbuélleraetqnioucnee

des questions.
## Partie III : Étude d'un endomorphisme

On se donne une fonction polynomiale $P$ et l'on étudie, pour $\nu > 0$,

$L_{P}(\nu) = \frac{1}{\nu} \int_{0}^{+\infty} P(s)e^{-s/\nu} ds.$

**Question 8**

cceormt **S** api **t** an **r** r **a** a $M$ **t** is **é** o **g**—n **ie** à**.** ceuCnqreouiiesxseapsntocneeexsnactcoitemelmlepeainnrétteélsg'ir:naé $\vert$ b $P$ glae $($ l. $s$ i$)$ t $\vert$ é $e^{-}d^{s}e^{/}m^{(2}a^{\nu}n^{)}$ d $\rightarrow$ ée $0$. ,Odnonecncdeétdteuiqtulaantciotnéveesrtge $\leq$ nc $1$ eaaub-dsoelluàedp'uanr

**Rédaction.** Soit $\nu > 0$ fixé et $P$ une fonction polynomiale, de degré $n$ disons. Posons $g(s) =$
$\vert P(s)\vert e^{-s/(2\nu)}$ pour $s \geq 0$.

Existence de $M$. Comme $1/(2\nu) > 0$, le théorème des croissances comparées affirme que
$s$ ed $x^{j}$ o $e$ in $s^{-}$ c $t^{s}e^{/}g^{(}M(^{2}s^{\nu})^{)}\geq\rightarrow\rightarrow000$ teqqluuqaaunnedd $ss \rightarrow\rightarrow ++\infty\infty$,ppaorucrotmobuitn $j$ ai $\in$ so $\mathbb{N}$ n.liOnéra $\vert$ i $P$ re $($. $s$ P$)\vert$ aersdtémfinaijtoiroénpdaer l $\sum^{n}$ a $l^{j}i^{=}m^{0}$ i $\vert$ t $ae^{j}$ ( $\vert sa^{j}$ vepcou $\epsilon$ r $=s1\geq$), $0$ il,

$\forall s > M, g(s) = \vert P(s)\vert e^{-s/(2\nu)} \leq 1.$

En multipliant par $e^{-s/(2\nu)} > 0$ et en utilisant $e^{-s/(2\nu)} \cdot e^{-s/(2\nu)} = e^{-s/\nu}$, on obtient bien

$\exists M \geq 0, \forall s > M, \vert P(s)\vert e^{-s/\nu} \leq e^{-s/(2\nu)}.$

Convergence de l'intégrale. La fonction $s \mapsto P(s)e^{-s/\nu}$ est continue sur $[0,+\infty[$ (produit de
fonctions continues), donc l'intégrale $\int^{M}_{0} P(s)e^{-s/\nu}ds$ est une intégrale de fonction continue sur un

segment : elle existe. Sur $[M,+\infty[$, la majoration ci-dessus donne $\vert P(s)e^{-s/\nu}\vert \leq e^{-s/(2\nu)}$, et

$\int_{M}^{+\infty} e^{-s/(2\nu)}ds = \Bigl[-2\nu e^{-s/(2\nu)}\Bigr]_{M}^{+\infty} = 2\nu e^{-M/(2\nu)} < +\infty$

converge. Par le théorème $d_{-}e_{s}c_{/}o_{\nu}$ mparaison pour les intégrales de fonctions positives, $\int^{+\infty}_{M} \vert P(s)e^{-s/\nu}\vert ds$
converge, d $\int_{-s/\nu}^{+\infty}$ onc $M P(s)e ds$ converge absolument, donc converge. Par la relation de Chasles,
$\int^{+\infty}_{0} P(s)e ds$ converge, et

$L_{P}(\nu) = \frac{1}{\nu} \int_{0}^{+\infty} P(s)e^{-s/\nu}ds$ est bien défini pour tout $\nu > 0.$

$\square$

$10^{1}$

$10^{-2} s = M$

$10^{-5} \vert P_{-}(_{s/}s_{(})_{2}\vert_{\nu}e_{)}^{-s/\nu}$ ( $P(s) = s^{3}$, $\nu = 1$)

$e$
$10^{-8}$
$0 5 10 15 20 25$
$s$

Question 8, illustration. La domination $\vert P(s)\vert e^{-s/\nu} \leq e^{-s/(2\nu)}$ est fausse sur une plage intermédiaire (ici $1 \lesssim s \lesssim$
$17$) et ne devient vraie qu'au-delà d'un seuil $M$. C'est précisément pourquoi l'énoncé écrit « il existe $M$ » et pourquoi
on découpe l'intégrale en $[0,M]$ (segment, continuité) et $[M,+\infty[$ (comparaison).

**Commentaire du correcteur.** La question demande deux choses et vaut donc double. (i)
L'existence de $M$ n'est pas une inégalité à « vérifier » mais une conséquence d'un passage à la
limite : il faut écrire la définition de la limite avec un $\epsilon$ choisi égal à $1$, ou dire « à partir d'un
certain rang ». (ii) La convergence de l'intégrale exige de découper en $[0,M]$ et $[M,+\infty[$ : oublier le
segment $[0,M]$ est l'erreur la plus fréquente, alors qu'il ne pose aucun problème — mais le théorème
de comparaison ne s'y applique pas, la majoration n'y étant pas valable (voir la figure). Troisième
point : la comparaison s'applique aux fonctions positives, d'où le passage par la valeur absolue
et la convergence absolue. Enfin, une copie soigneuse remarque que le facteur $1/2$ dans $e^{-s/(2\nu)}$ est
arbitraire : n'importe quel $\theta \in]0,1[$ marcherait, l'essentiel étant de « garder de la marge exponentielle
» pour absorber la croissance polynomiale.

**Question 9**

**Stratégie.** Intégration par parties pour obtenir une relation de récurrence sur $J_{k} =$
$\int^{+\infty}_{0} s^{k}e^{-s/\nu}ds$, puis récurrence. On conclut par linéarité de l'intégrale sur les coefficients de
$P$.
**Rédaction.** Soit $\nu > 0$. Pour $k \in \mathbb{N}$, posons $J_{k} = \int_{0}^{+\infty} s^{k}e^{-s/\nu}ds$; la convergence est acquise

par la question 8 appliquée à $P(s) = s^{k}$.
Initialisation. $J_{0} = \int_{0}^{+\infty} e^{-s/\nu}ds = \Bigl[-\nu e^{-s/\nu}\Bigr]_{0}^{+\infty} = \nu$.

Relation de récurrence. Soit $k \geq 1$ et $A > 0$. Les fonctions $s \mapsto s^{k}$ et $s \mapsto -\nu e^{-s/\nu}$ sont de classe

$\mathcal{C}^{1}$ sur $[0,A]$, donc

$\int_{0}^{A} s^{k}e^{-s/\nu}ds = \Bigl[-\nu s^{k}e^{-s/\nu}\Bigr]_{0}^{A} + k\nu \int_{0}^{A} s^{k-1}e^{-s/\nu}ds = -\nu A^{k}e^{-A/\nu} + k\nu \int_{0}^{A} s^{k-1}e^{-s/\nu}ds.$

Ppaasrsacnrotiàssalancliemsitceom: parées, $A^{k}e^{-A/\nu} \rightarrow 0$ quand $A \rightarrow +\infty$; les deux intégrales convergent; en

$J_{k} = k \nu J_{k-1}, k \geq 1.$

Récurrence. Montrons par récurrence sur $k$ que $J_{k} = k!\nu^{k+1}$. C'est vrai pour $k = 0$ ( $J_{0} = \nu =$
$0!\nu^{1}$). Si $J_{k-1} = (k-1)!\nu^{k}$, alors $J_{k} = k\nu\cdot(k-1)!\nu^{k} = k!\nu^{k+1}$. Donc pour tout $k \in \mathbb{N}$, $J_{k} = k!\nu^{k+1}$,
c'est-à-dire
$\frac{1}{\nu} \int^{+\infty} s^{k}e^{-s/\nu}ds = k!\nu^{k}.$

$\frac{0}{n}$

Expression de $L_{P}$. Écrivons $P = \sum_{k=0}a_{k}X^{k}$. Chacune des intégrales $\int^{+\infty}_{0} s^{k}e^{-s/\nu}ds$ converge; par

linéarité de l'intégrale (applicable puisqu'il s'agit d'une somme finie d'intégrales convergentes),

$L_{P}(\nu) = \frac{1}{\nu} \int_{0}^{+\infty} \Bigl(\sum_{k=0}^{n}a_{k}s^{k}\Bigr)e^{-s/\nu}ds = \sum_{k=0}^{n}a_{k} \cdot k!\nu^{k}.$

Autrement dit, $L_{P}(\nu)$ est la valeur en $\nu$ du polynôme obtenu en multipliant le coefficient de $X^{k}$ par
$k!$ : c'est exactement l'application $L$ introduite ensuite. $\square$

**Commentaire du correcteur.** Trois exigences de rigueur, souvent négligées. (i) L'intégration
par parties sur un intervalle non borné n'est pas au programme telle quelle : il faut la faire sur $[0,A]$
puis passer à la limite, ou invoquer explicitement la convergence du crochet. (ii) Le crochet en $+\infty$
est nul par croissances comparées — l'écrire. (iii) La linéarité de l'intégrale généralisée n'est licite
que si chaque morceau converge : c'est le cas ici, et c'est acquis grâce à la question 8, qu'il faut
donc citer. Erreur de calcul la plus fréquente : conclure $J_{k} = k!\nu^{k}$ (en oubliant un facteur $\nu$); la
vérification $J_{0} = \nu$ tranche immédiatement. Enfin, il est très bien vu de conclure en observant que
la question 9 motive la définition de $L$ dans la suite : le sujet ne le dit pas, mais le lien est le cœur
de la partie.

**Question 10**

**Stratégie.** Vérifier que $L$ est à valeurs dans $\mathbb{R}_{d}[X]$, puis la linéarité en prenant deux polynômes
et un scalaire. Travailler sur les coefficients.
**Rédaction.** L'application $L$ est définie sur $\mathbb{R}_{d}[X]$ par

$L\Bigl(\sum_{k=0}^{d}a_{k}X^{k}\Bigr) = \sum_{k=0}^{d}k!a_{k}X^{k}.$

Cette définition a un sens : tout élément de $\mathbb{R}_{d}[X]$ s'écrit de manière unique sous la forme $\sum^{d}_{k=0} a_{k}X^{k}$
(la famille $(1,X,...,X^{d})$ est une base), donc $L$ est bien une application.
Stabilité. L'image $\sum^{d}_{k=0} k!a_{k}X^{k}$ est une combinaison linéaire de $1,X,...,X^{d}$ : elle appartient à
$\mathbb{R}_{d}[X]$. Donc $L : \mathbb{R}_{d}[X] \rightarrow \mathbb{R} [X]$. $k k$
Linéarité. Soient $P = \sum_{k}^{d d}_{k=0} a_{k}X$ et $Q = \sum^{d}_{k=0} b_{k}X$ dans $\mathbb{R}_{d}[X]$ et $\mu \in \mathbb{R}$. Le polynôme $P +\mu Q$

a pour coefficients $a_{k} + \mu b$ , donc

$L(P + \mu Q) = \sum_{k=0}^{d}k!(a_{k} + \mu b_{k})X^{k} = \sum_{k=0}^{d}k!a_{k}X^{k} + \mu\sum_{k=0}^{d}k!b_{k}X^{k} = L(P) + \mu L(Q).$

Ainsi $L$ est une application linéaire de $\mathbb{R}_{d}[X]$ dans lui-même :

$L$ est un endomorphisme de $\mathbb{R}_{d}[X].$

$\square$

**Commentaire du correcteur.** Le mot « endomorphisme » contient deux informations : linéarité et espace de départ égal à l'espace d'arrivée. Les copies traitent souvent la première et oublient
la seconde, qui est pourtant la seule à vérifier vraiment ici (on pourrait imaginer un opérateur qui
augmente le degré). L'autre subtilité, plus fine, est le caractère bien défini de $L$ : la définition passe
par les coefficients, donc par l'unicité de l'écriture dans la base canonique. La mentionner en une
demi-phrase suffit et distingue une copie soignée.

**Question 11**

**Stratégie.** Question de cours, l'énoncé dispense de justification.
**Rédaction.** La famille $(1,X,X^{2},...,X^{d})$ est une base de $\mathbb{R}_{d}[X]$, appelée base canonique. Elle
possède $d + 1$ éléments, donc
$dim\mathbb{R}_{d}[X] = d + 1.$

$\square$

**Commentaire du correcteur.** La seule erreur possible est le classique « $d$ » au lieu de « $d+1$
» : le degré $0$ compte. L'énoncé écrit « sans justification », il est donc inutile — et même contreproductif en temps — de démontrer que la base canonique est libre et génératrice. En revanche,
nommer la base est gratuit et sera réutilisé aux questions 14 et 15.

**Question 12**

**Stratégie.** Rappeler la définition générale du noyau, puis résoudre $L(P) = 0$ en identifiant les
coefficients — ce qui est immédiat puisque $k! /= 0$.

**Rédaction.** Définition. Le noyau de $L$ est l'ensemble des antécédents du vecteur nul :

$kerL = \bigl\{P \in \mathbb{R}_{d}[X] : L(P) = 0_{\mathbb{R}_{d}[X]}\bigr\},$

c'est un sous-espace vectoriel de $\mathbb{R}_{d}[X]$.
Détermination. Soit $P = \sum^{d}_{k=0} a_{k}X^{k} \in \mathbb{R}_{d}[X]$. Alors $L(P) = \sum^{d}_{k=0} k!a_{k}X^{k}$, et un polynôme est
nul si et seulement si tous ses coefficients dans la base canonique sont nuls. Donc

$L(P) = 0 \Leftarrow\Rightarrow \forall k \in \{0,...,d\}, k!a_{k} = 0 \Leftarrow\Rightarrow \forall k \in \{0,...,d\}, a_{k} = 0$

car $k! \geq 1 > 0$ pour tout $k \in \mathbb{N}$ : on peut diviser par $k!$. La seule solution est donc le polynôme nul :

$kerL = \{0\},$ donc $L$ est injectif.

$\square$

**Commentaire du correcteur.** L'énoncé demande explicitement la définition : la donner rapporte des points, l'omettre en coûte, même si le calcul qui suit est juste. Le point de fond est que $k!$
ne s'annule jamais — c'est la seule propriété utilisée, et c'est elle qu'il faut écrire, plutôt que de se
contenter de « donc $a_{k} = 0$ ». Enfin la conclusion « $L$ injectif » n'est pas demandée mais prépare
la question 13 : la poser ici fait gagner du temps. Attention à ne pas confondre $kerL = \{0\}$ (le
sous-espace nul) et $kerL = \emptyset$ (impossible : un noyau contient toujours $0$).

**Question 13**

**Stratégie.** En dimension finie, pour un endomorphisme, injectif $\Leftarrow\Rightarrow$ surjectif $\Leftarrow\Rightarrow$ bijectif.
On utilise la question 12.
**Rédaction.** $L$ est un endomorphisme de $\mathbb{R}_{d}[X]$ (question 10), espace vectoriel de dimension
finie $d + 1$ (question 11). D'après la question 12, $kerL = \{0\}$, donc $L$ est injectif. Or pour un endomorphisme d'un espace de dimension finie, injectivité, surjectivité et bijectivité sont équivalentes.
Donc
$L$ est surjectif (et même bijectif : c'est un automorphisme de $\mathbb{R}_{d}[X]).$

Vérification directe (facultative mais rassurante) : soit $Q = \sum_{k}^{d}_{k=0} b_{k}X^{k} \in \mathbb{R}_{d}[X]$. Posons $P =$
a $\sum^{d}$ d $m^{k=}e^{0}t^{\frac{b_{k}}{k!}}d_{k}$ o $Xn^{k}$ c,uqnuianesttécbéideenntd,acnesq $\mathbb{R}u^{d}$ i $[X$ red$]$.éAmloonrtsre $L($ la $P)$ su $=$ rje $\sum^{d}$ ct $i^{k}v^{=}i^{0}$ té $k!e^{\frac{b_{k}}{k!}}$ t d $X$ onn $=$ e $Q$ au. pTaosustagpeol $L$ y $n^{-}ô^{1}$ m $\bigl(\sum$ e d $be_{k}X\mathbb{R}^{d k}\bigr)[X=]$

$\sum \frac{b_{k}}{k!}X$ . $\square$

**Commentaire du correcteur.** On peut répondre de deux façons; les deux sont acceptées, mais
la première (théorème du rang / caractérisation en dimension finie) est celle que la progression du
sujet appelle, puisque les questions 11 et 12 en fournissent exactement les ingrédients. Il faut alors
citer les trois hypothèses : endomorphisme, dimension finie, noyau nul — en oublier une (typiquement
« endomorphisme », c'est-à-dire l'égalité des espaces de départ et d'arrivée) invalide l'argument,
comme le montre l'exemple de $P \mapsto XP$ de $\mathbb{R}_{d}[X]$ dans $\mathbb{R}_{d+1}[X]$, injectif mais non surjectif. Donner
en prime l'inverse explicite est un plus, jamais une obligation.

**Question 14**

**Stratégie.** Calculer l'image de chaque vecteur de la base canonique et ranger les coordonnées
en colonnes.
**Rédaction.** Pour $d = 3$, la base canonique de $\mathbb{R}_{3}[X]$ est $\mathcal{B} = (1,X,X^{2},X^{3})$. On calcule :

$L(1) = 0! \cdot 1 = 1, L(X) = 1!X = X, L(X^{2}) = 2!X^{2} = 2X^{2}, L(X^{3}) = 3!X^{3} = 6X^{3}.$

Chaque vecteur de base est donc envoyé sur un multiple de lui-même; les colonnes de la matrice
sont les coordonnées de ces images dans $\mathcal{B}$ :

$\left(10 01 00 00\right)$

$Mat_{\mathcal{B}}(L) = \left(0 0 2 0\right) = diag(0!,1!,2!,3!).$

$0 0 0 6$

$\square$

**Commentaire du correcteur.** Deux pièges de calcul, tous deux banals mais coûteux : $0! = 1$
(et non $0$), et $1! = 1$ — d'où deux coefficients diagonaux égaux, ce qui sera l'observation décisive
des questions 15 et 16. L'autre erreur, de méthode celle-là, est de ranger les images en lignes :
la convention est que la $j$-ième colonne contient les coordonnées de l'image du $j$-ième vecteur de
base. Ici la matrice est symétrique, donc l'erreur ne se voit pas — raison de plus pour énoncer la
convention. Enfin, il faut préciser la base utilisée : « la matrice de $L$ » sans base n'a pas de sens.

**Question 15**

**Stratégie.** La base canonique est une base de vecteurs propres : lire directement le spectre et
les sous-espaces propres, en prenant garde à la coïncidence $0! = 1!$.
**Rédaction.** On revient au cas $d \in \mathbb{N}^{\ast}$ quelconque. Pour tout $k \in \{0,...,d\}$,

$L(X^{k}) = k!X^{k},$

donc $X^{k}$ est un vecteur propre de $L$ associé à la valeur propre $k!$. La base canonique $(1,X,...,X^{d})$ est
ainsi constituée de vecteurs propres, et la matrice de $L$ dans cette base est $D = diag(0!,1!,2!,...,d!)$.
Spectre. Les valeurs propres d'une matrice diagonale sont exactement ses coefficients diagonaux.
Ici la liste $0!,1!,2!,...,d!$ contient une répétition et une seule : $0! = 1! = 1$, tandis que $k \mapsto k!$ est
strictement croissante sur $\{1,2,...\}$. Donc

$Sp(L) = \{1,2!,3!,...,d!\} = \{1,2,6,24,...,d!\},$ de cardinal $d.$

Sous-espaces propres. Soit $P = \sum^{d}_{k=0} a_{k}X^{k}$ et $\mu$ un réel. Alors

$L(P) = \mu P \Leftarrow\Rightarrow \forall k, k!a_{k} = \mu a_{k} \Leftarrow\Rightarrow \forall k, (k! - \mu)a_{k} = 0 \Leftarrow\Rightarrow \forall k$ tel que $k! /= \mu, a_{k} = 0.$

Autrement dit, $E_{\mu}(L)$ est engendré par les $X^{k}$ tels que $k! = \mu$. D'où, pour $d \geq 1$ :

$E_{1}(L) = Vect(1,X) (dim2), E_{k!}(L) = Vect\Bigl(X^{k}\Bigr) (dim1)$ pour $2 \leq k \leq d.$

(Pour $d = 1$ le second cas est vide et $E_{1}(L) = \mathbb{R}_{1}[X]$ tout entier : $L = id$.) $\square$

**Commentaire du correcteur.** La question est facile à condition de repérer $0! = 1!$. Une
copie qui annonce « $d + 1$ valeurs propres distinctes $0!,1!,...,d!$ » se trompe deux fois : le cardinal
est $d$, et surtout elle passera à côté de la seule richesse de la question 16 en croyant que $L$ est
diagonalisable « parce que $d+1$ valeurs propres distinctes ». Deuxième exigence : l'énoncé demande
les espaces propres, pas seulement les valeurs propres — donner les deux, avec la dimension de
chacun. Troisième point : dire que la matrice dans la base canonique est diagonale ne dispense pas
de résoudre $L(P) = \mu P$ ; c'est cette résolution qui produit les $E_{\mu}$. Enfin, une copie qui vérifie que
$\sum_{\mu} dimE_{\mu} = 2 + (d - 1) = d + 1 = dim\mathbb{R}_{d}[X]$ a déjà fait la question 16.

**Question 16**

**Stratégie.** Piège volontaire : la question suggère qu'il y aurait des valeurs de $d$ exceptionnelles.
Il n'y en a pas — la base canonique est toujours une base propre.
**Rédaction.** Pour tout $d \in \mathbb{N}^{\ast}$, la base canonique $(1,X,...,X^{d})$ de $\mathbb{R}_{d}[X]$ est formée de vecteurs
propres de $L$ (question 15). Il existe donc une base de $\mathbb{R}_{d}[X]$ constituée de vecteurs propres de $L$,
ce qui est la définition de la diagonalisabilité. De façon équivalente, la matrice de $L$ dans cette base,
$diag(0!,1!,...,d!)$, est diagonale.
On peut aussi conclure par le critère dimensionnel : d'après la question 15,

$\sum_{\mu\in Sp(L)}dimE_{\mu}(L) = 2 + (d - 1) = d + 1 = dim\mathbb{R}_{d}[X],$
$\{_{E}\}\{_{1}\} E\{_{2_{!},}\}_{..}\{_{.,E}\}_{d!}$

ce qui caractérise la diagonalisabilité. Donc

$L$ est diagonalisable pour toute valeur de $d \in \mathbb{N}^{\ast}.$

$\square$

**Commentaire du correcteur.** La formulation « pour quelle(s) valeur(s) de $d$ » induit en erreur :
beaucoup de copies cherchent une condition et en inventent une (souvent « $d \leq 1$ », par confusion
avec la répétition $0! = 1!$ qu'elles interprètent à tort comme un obstacle). Or une valeur propre
multiple n'empêche nullement la diagonalisabilité — elle l'empêcherait seulement si la dimension du
sous-espace propre était strictement inférieure à sa multiplicité, ce qui n'est pas le cas ici puisque
$dimE_{1} = 2$. Le raisonnement le plus court et le plus sûr reste : « la matrice dans la base canonique
est diagonale, donc $L$ est diagonalisable » — une ligne, aucun risque. Une copie qui répond « toutes
» sans justifier ne prend qu'une partie des points; l'argument, lui, tient en une phrase.

**Question 17.a**

**Stratégie.** Montrer que $C(A)$ est le noyau d'une application linéaire, ou revenir à la caractérisation d'un sous-espace vectoriel (non vide, stable par combinaison linéaire).
**Rédaction.** Notons $\mathcal{M}_{3}(\mathbb{R})$ l'espace des matrices carrées réelles d'ordre $3$ et

$C(A) = \{M \in \mathcal{M}_{3}(\mathbb{R}) : AM = MA\}.$

Considérons l'application

$\varphi : \mathcal{M}_{3}(\mathbb{R}) -\rightarrow \mathcal{M}_{3}(\mathbb{R}), \varphi(M) = AM - MA.$

Elle est linéaire : pour $M,N \in \mathcal{M}_{3}(\mathbb{R})$ et $\mu \in \mathbb{R}$, la bilinéarité du produit matriciel donne

$\varphi(M + \mu N) = A(M + \mu N) - (M + \mu N)A = (AM - MA) + \mu(AN - NA) = \varphi(M) + \mu\varphi(N).$

Or $C(A) = \{M : \varphi(M) = 0\} = ker\varphi$. Le noyau d'une application linéaire est un sous-espace vectoriel
de l'espace de départ, donc

$C(A)$ est un sous-espace vectoriel de $\mathcal{M}_{3}(\mathbb{R}).$

Variante directe. $C(A) \subset \mathcal{M}_{3}(\mathbb{R})$; $0 \in C(A)$ car $A \cdot 0 = 0 = 0 \cdot A$, donc $C(A) /= \emptyset$; et si
$M,N \in C(A)$, $\mu \in \mathbb{R}$, alors $A(M + \mu N) = AM + \mu AN = MA + \mu NA = (M + \mu N)A$, donc
$M + \mu N \in C(A)$. $\square$

**Commentaire du correcteur.** Les deux rédactions valent le même nombre de points; la version
« noyau » est plus élégante, mais elle exige de démontrer la linéarité de $\varphi$ — l'omettre est l'erreur
classique. Dans la version directe, le point le plus souvent bâclé est la non-vacuité : il faut exhiber un
élément, et $0_{\mathcal{M}3(\mathbb{R})}$ est le plus commode (on peut aussi citer $I_{3}$, ou $A$ elle-même). Attention enfin à
ne pas écrire « $C(A)$ est un espace vectoriel » tout court : la question demande sous-espace vectoriel
de $\mathcal{M}_{3}(\mathbb{R})$, l'inclusion fait partie de la réponse.

**Question 17.b**

**Stratégie.** $A = diag(0,0,1)$ : multiplier à gauche par $A$ agit sur les lignes, à droite sur les
colonnes. On calcule les deu $\left($ x produit $\right)$ s et on ide $\left($ ntifie coeffi $\right)$ cient par coefficient.
$0 0 0 a b c$
**Rédaction.** Avec $A = \left(00 00 01\right)$ et $M = \left(dg he fk\right)$ :

Produit à gauche — la $i$-ième ligne de $AM$ est $A_{ii}$ fois la $i$-ième ligne de $M$ (car $A$ est diagonale) :

$AM = \left(\left(g00 h00 k00\right)\right).$

Produit à droite — la $j$-ième colonne de $MA$ est $A_{jj}$ fois la $j$-ième colonne de $M$ :

$MA = \left(\left(000 000 fkc\right)\right).$

L'égalité $AM = MA$ équivaut à l'égalité des neuf coefficients. En les comparant un à un :

$\frac{position (AM)_{ij} (MA)_{ij} condition}{1,1 , (1,2), (2,1), (2,2) 0 0 aucune}\left(12,,33\right) 00 fc fc == 00$

$\left(33,,12\right) hg 00 hg == 00$

$\left(3,3\right) k k$ aucune

D'où la condition nécessaire et suffisante :

$M \in C(A) \Leftarrow\Rightarrow c = f = g = h = 0,$ c'est-à-dire $M = \left(\left(ad0 0eb k00\right)\right)$ avec $a,b,d,e,k \in \mathbb{R}.$

$\square$

$a b 0$
bloc libre $2 \times 2$ : $4$ paramètres
$d e 0 b_{locs} h_{ors-diagonale}$ : $f_{orcés} n_{uls}$

$0 0 k$ bloc libre $1 \times 1$ : $1$ paramètre

**Structure de** $C(A)$**.** $A = diag(0,0,1)$ a deux valeurs propres, $0$ (de multiplicité $2$) et $1$ (simple). Le commutant est
l$'_{2}$ ense $m_{2}$ ble des matrices diagonales par blocs selon cette décomposition en sous-espaces propres : d'où $dimC(A) =$
$2 + 1 = 5$ (question 17.c).

**Commentaire du correcteur.** La faute la plus fréquente est d'inverser l'effet des deux produits : $AM$ agit sur les lignes de $M$, $MA$ sur ses colonnes. Le vérifier sur un seul coefficient suffit à
se rassurer; on peut aussi poser $(AM)_{ij} =\sum_{ij}_{\ell} A_{i\ell}M_{\ell j} = A_{ii}M_{ij}$ et $(MA)_{ij} = \sum_{\ell} M_{i\ell}A_{\ell j} = M_{ij}A_{jj}$,
d'où $AM = MA \Leftarrow\Rightarrow \forall i,j, (A_{ii} - A_{jj})M = 0$ : cette formule générale, valable pour toute $A$ diagonale, donne la réponse instantanément et se généralise. Seconde erreur : oublier que les coefficients
$(1,1),(1,2),(2,1),(2,2)$ et $(3,3)$ ne donnent aucune contrainte, et écrire par exemple « $a = e$ ». Enfin l'énoncé demande une condition nécessaire et suffisante : il faut donc bien traiter l'équivalence,
ce que fait la comparaison coefficient par coefficient (chaque étape est une équivalence).

**Question 17.c**

**Stratégie.** L'énoncé dispense de justification : lire la base sur la forme générale obtenue en 17.b.
**Rédaction.** D'après 17.b, toute $M \in C(A)$ s'écrit de manière unique

$M = \left(\left(ad0 0eb k00\right)\right) = aE_{1,1} + bE_{1,2} + dE_{2,1} + eE_{2,2} + k E_{3,3},$

où $E_{i,j}$ désigne la matrice élémentaire dont le seul coefficient non nul est un $1$ en position $(i,j)$. La
famille $(E_{1,1},E_{1,2},E_{2,1},E_{2,2},E_{3,3})$ est donc génératrice de $C(A)$, et libre comme sous-famille de la
base canonique de $\mathcal{M}_{3}(\mathbb{R})$. Ainsi

$(E_{1,1}, E_{1,2}, E_{2,1}, E_{2,2}, E_{3,3})$ est une base de $C(A), dimC(A) = 5.$

$\square$

**Commentaire du correcteur.** La question est offerte à qui a réussi la 17.b : les cinq paramètres
libres $a,b,d,e,k$ donnent directement les cinq vecteurs de base. Erreur possible : compter $4$ (en

oubliant $E_{3,3}$, car $A$ « ne contraint pas » le coefficient $k$) ou $6$ (en ajoutant $E_{3,3}$ deux fois, ou en
croyant que $A$ et $I_{3}$ doivent figurer dans la base). Il faut aussi noter le sens de « sans justification » :
donner la base et la dimension suffit, inutile de redémontrer la liberté. Un candidat qui écrit, en une
ligne, « $dimC(A) = 5$ et non $3$, car $A$ n'est pas à valeurs propres simples » montre qu'il maîtrise le
sujet — le commutant d'une matrice à spectre simple serait de dimension $3$, réduit aux polynômes
en $A$.

**Question 17.d**

**Stratégie.** $Vect(I_{3},A)$ est formé de matrices diagonales ; il suffit d'exhiber un élément de $C(A)$
qui ne l'est pas.
**Rédaction.** Décrivons d'abord $Vect(I_{3},A)$. Pour $\alpha,\beta \in \mathbb{R}$ :

$\alpha I_{3} + \beta A = \left(\left(\alpha00 \alpha00 \alpha +00 \beta\right)\right).$

Tout élément de $Vect(I_{3},A)$ est donc une matrice diagonale (et même dont les deux premiers coefficients diagonaux sont égaux).
Posons maintenant $\left(0 1 0\right)$

$M_{0} = E_{1,2} = \left(00 00 00\right).$

$M_{0} \in C(A)$ : c'est immédiat par le critère de 17.b, puisque ses coefficients en positions
$(1,3),(2,3),(3,1),(3,2)$ — c'est-à-dire $c,f,g,h$ — sont tous nuls. (On peut aussi vérifier directement : $AM_{0} = 0$ car les deux premières lignes de $AM_{0}$ sont nulles et la troisième ligne de $M_{0}$ est
nulle; $M_{0}A = 0$ car les deux premières colonnes de $M_{0}A$ sont nulles et la troisième colonne de $M_{0}$
est nulle.)
$M_{0} \in/ Vect(I_{3},A)$ : le coefficient de $M_{0}$ en position $(1,2)$ vaut $1 /= 0$, alors que tout élément de
$Vect(I_{3},A)$ a un coefficient nul en cette position (matrice diagonale). Donc

$M_{0} = \left(\left(000 100 000\right)\right) \in C(A) \backslash Vect(I_{3},A).$

**Remarque.** Ce contre-exemple n'est pas un accident : $dimVect(I_{3},A) = 2$ (les matrices $I_{3}$ et $A$ ne
sont pas colinéaires) alors que $dimC(A) = 5$ d'après 17.c. L'inclusion $Vect(I_{3},A) \subset C(A)$ est donc
stricte, et l'écart de dimension garantit l'existence d'une infinité de tels $M_{0}$. Ce comptage constitue
d'ailleurs une seconde justification, non constructive.

$\square$

**Commentaire du correcteur.** L'énoncé insiste : « avec justifications ». Il faut donc deux
vérifications, l'appartenance à $C(A)$ et la non-appartenance à $Vect(I_{3},A)$; les copies oublient presque
toujours la seconde, qui est pourtant l'objet de la question. La justification de la non-appartenance
doit être un argument, pas une affirmation : le plus simple est de décrire explicitement $Vect(I_{3},A)$
et de constater qu'un coefficient impose la contradiction. L'argument dimensionnel ( $2 < 5$) est
également recevable, mais il prouve l'existence sans exhiber de matrice, alors que l'énoncé demande
« une matrice » : le mieux est de donner $M_{0}$ et d'ajouter la remarque dimensionnelle. Attention
enfin à ne pas choisir un $M_{0}$ diagonal (par exemple $diag(1,0,0)$) : il est bien dans $C(A)$, il n'est pas
dans $Vect(I_{3},A)$, mais la justification est alors moins immédiate — le prouver demande de résoudre
$\alpha = 1, \alpha = 0$, système incompatible. C'est correct, mais $E_{1,2}$ est plus lisible.

## Partie IV : Loi de Yule–Simon

Dans toute cette partie, $\nu > 1$ est fixé et, pour $k \in \mathbb{N}$,

$p_{k} = \nu \int_{0}^{+\infty} \bigl(1 - e^{-s}\bigr)^{k} e^{-(\nu+1)s} ds.$

**Question 18**

**Stratégie.** Majorer $(1 - e^{-s})^{k}$ par $1$ et comparer à une exponentielle intégrable. Fonction positive : le critère de comparaison s'applique directement.
$-s k -(\nu+1)s$
**Rédaction.** Soit $k \in \mathbb{N}$. Posons $f_{k}(s) = (1 - e ) e$ pour $s \geq 0$.

Continuité. $f_{k}$ est continue sur $[0,+\infty[$ comme produit et composée de fonctions continues. Le
seul problème de convergence est donc en $+\infty$.
Majoration. Pour $s \geq 0$, on a $0 < e^{-s} \leq 1$, donc $0 \leq 1 - e^{-s} < 1$, et en élevant à la puissance
$-s k$
$k \in \mathbb{N}$ (fonction croissante sur $\mathbb{R}_{+}$) : $0 \leq (1 - e ) \leq 1$. Par conséquent

$0 \leq f_{k}(s) \leq e^{-(\nu+1)s}, s \geq 0.$

Conclusion. Comme $\nu > 1 > 0$, on a $\nu + 1 > 0$ et

$\int_{0}^{+\infty} e^{-(\nu+1)s}ds = \bigl[\frac{-1}{\nu + 1}e^{-(\nu+1)s}\bigr]_{0}^{+\infty} = \frac{1}{\nu + 1} < +\infty.$

Par le théorème de comparaison des intégrales de fonctions positives, $\int^{+\infty}_{0} f_{k}(s)ds$ converge. Donc

$\forall k \in \mathbb{N}, p_{k} = \nu \int_{0}^{+\infty} \bigl(1 - e^{-s}\bigr)^{k} e^{-(\nu+1)s}ds$ converge, et $0 \leq p_{k} \leq \frac{\nu}{\nu + 1}.$

$\square$

**Commentaire du correcteur.** Rien de difficile, mais trois mentions obligatoires : la continuité
sur $[0,+\infty[$ (sans quoi on ne sait pas de quelle intégrale on parle), la positivité de $f_{k}$ (le théorème de
comparaison ne vaut que pour des fonctions positives), et le calcul explicite de l'intégrale majorante
— écrire « converge car exponentielle décroissante » est un peu court, une primitive coûte une ligne.
Piège : justifier $0 \leq 1 - e^{-s} \leq 1$ demande $s \geq 0$; sur $\mathbb{R}$ tout entier, $1 - e^{-s}$ peut être négatif et de
valeur absolue grande. Le bonus $p_{k} \leq \nu/(\nu + 1)$ n'est pas demandé, mais prépare agréablement la
question 20.

**Question 19**

**Stratégie.** Le changement de variable $t = e^{-s}$ transforme l'intervalle $[0,+\infty[$ en $]0,1]$ et fait
apparaître $t^{\nu}$ et $(1 - t)^{k}$.
**Rédaction.** Soit $k \in \mathbb{N}$ et $A > 0$. Sur $[0,A]$, posons $t = \varphi(s) = e^{-s}$. L'application $\varphi$ est de classe
$\mathcal{C}^{1}$, strictement décroissante, $\varphi(0) = 1$, $\varphi(A) = e^{-A}$, et $dt = -e^{-s}ds$, c'est-à-dire $ds = -dt/t$ (licite
car $t = e^{-s} > 0$).
$-s -(\nu+1)s -s \nu+1 \nu+1$
Réécrivons l'intégrande. On a $1 - e = 1 - t$ et $e = (e ) = t$ . Donc

$\int_{0}^{A} \bigl(1 - e^{-s}\bigr)^{k} e^{-(\nu+1)s}ds = \int_{t=1}^{t=e}^{-A}(1 - t)^{k} t^{\nu+1} \bigl(-\frac{dt}{t}\bigr) = \int_{e^{-A}}^{1} t^{\nu}(1 - t)^{k} dt,$

le signe $-$ étant absorbé par l'inversion des bornes.

q $\int^{1}$ ui $tF_{\nu}$ c $($ ao $1$ insv$-$ oenr $t$ sg$)_{k}$ e $Ad$ d $t\rightarrow$'acop $+$ nr $\infty$ èvserl:gaealq—ouressd $e$ t'iaoinlle $\rightarrow$ 1u8r. $0$ sDc.'oeLnstec mmleêemmmeebmruebndreeeindgtaeéugdcrrhaoelietteedneaddfmovneecrtstiuo $\int^{+\infty}$ n $n^{0}$ ecloi $($ nm $1$ tii$-$ tneu, $e$ ecs'eu$)$ srt $e$-làe-dseirgemqe $d$ un $s$ et,
$-A + -s k -(\nu+1)s$

$0$
$[0,1]$ puisque $\nu > 1 > 0$ — et les deux limites sont égales. En multipliant par $\nu$ :

$\forall k \in \mathbb{N}, p_{k} = \nu \int_{0}^{1} t^{\nu}(1 - t)^{k} dt.$

$\square$

**Commentaire du correcteur.** C'est la question charnière de la partie : tout ce qui suit s'appuie
sur cette forme, beaucoup plus maniable (intégrale sur un segment, fonction polynomiale en $t$). Deux
exigences. (i) Un changement de variable dans une intégrale généralisée se fait proprement sur un
segment $[0,A]$ puis par passage à la limite, ou en invoquant le théorème de changement de variable
pour les intégrales convergentes avec une bijection $\mathcal{C}^{1}$ strictement monotone : dans les deux cas il
faut le dire. (ii) Ne pas se tromper sur $ds$ : de $t = e^{-s}$ on tire $s = -lnt$ et $ds = -dt/t$; oublier le $1/t$
conduit à $t^{\nu+1}$ au lieu de $t^{\nu}$, et toute la partie V s'effondre. Un bon réflexe de contrôle : vérifier sur
$k = 0$ que $p_{0} = \nu \int^{1}_{0} t^{\nu}dt = \frac{\nu}{\nu+1}$, ce qui coïncide bien avec le calcul direct $\nu \int^{+\infty}_{0} e^{-(\nu+1)s}ds = \frac{\nu}{\nu+1}$.

**Question 20.a**

**Stratégie.** Somme géométrique de raison $q = 1 - t$ : distinguer $q = 1$ (c'est-à-dire $t = 0$) du cas
général.
**Rédaction.** Soit $t \in [0,1]$ et $N \in \mathbb{N}$. La somme $S_{N}(t) = \sum^{N}_{k=0}(1-t)^{k}$ est géométrique de raison
$q = 1 - t \in [0,1]$.

Cas $t = 0$ : la raison vaut $1$, chaque terme vaut $1$ et il y a $N + 1$ termes, donc $S_{N}(0) = N + 1$.
Cas $t \in]0,1]$ : la raison $q = 1 - t$ est différente de $1$, donc

$S_{N}(t) = \frac{1 - q^{N+1}}{1 - q} = \frac{1 - (1 - t)^{N+1}}{t}.$

$\sum_{k=0}^{N}(1 - t)_{k} = \left\{\right\}\frac{1 - (1 - t)^{N+1}}{t}$ si $t \in]0,1],$

$\right\}\left\{N + 1$ si $t = 0.$

$\square$

**Commentaire du correcteur.** Le seul piège est la disjonction de cas : l'énoncé dit $t \in [0,1]$,
donc $t = 0$ est autorisé et la formule usuelle y est indéfinie. Beaucoup de copies l'oublient — c'est
vénielle ici, mais coûteux à la question 22.a où l'énoncé prend soin d'écrire $t \in]0,1]$. Signalons que
lqau'foonrmpueluetdvuércifiasergpénarérdaélvreelsotpepveamlaebnltel«impitaér. cLoentmineunittiéon»neqruaenstdu $t$ n $\rightarrow$ sig $0n^{+}$ e :d $e^{\frac{1-(1-t)^{N+1}}{t}}$ maîtrise. $\rightarrow N + 1$, ce

**Question 20.b**

**Stratégie.** Majorer $t^{\nu-1}$ par $1$ sur $[0,1]$ — licite car $\nu - 1 > 0$ — puis croissance de l'intégrale.
**Rédaction.** Comme $\nu > 1$, on a $\nu - 1 > 0$, donc pour tout $t \in [0,1]$ : $0 \leq t^{\nu-1} \leq 1$ (la fonction
$t \mapsto t^{\alpha}$ est croissante sur $[0,1]$ pour $\alpha > 0$, et vaut $1$ en $t = 1$). D'autre part $(1-t)^{N+1} \geq 0$ sur $[0,1]$.
En multipliant l'inégalité $t^{\nu-1} \leq 1$ par le facteur positif $(1 - t)^{N+1}$ :

$\forall t \in [0,1], 0 \leq t^{\nu-1}(1 - t)^{N+1} \leq (1 - t)^{N+1}.$

Les deux fonctions sont continues sur $[0,1]$ (car $\nu - 1 > 0$), et $0 \leq 1$ : par croissance de l'intégrale
sur un segment,

$\int_{0}^{1} t^{\nu-1}(1 - t)^{N+1}dt \leq \int_{0}^{1}(1 - t)^{N+1}dt = \bigl[\frac{-(1 - t)^{N+2}}{N + 2}\bigr]_{0}^{1} = \frac{1}{N + 2}.$

$\square$

**Commentaire du correcteur.** L'inégalité demandée est immédiate, mais le calcul de la majorante — non demandé explicitement — est indispensable pour la question 20.c : il faut le faire ici,
il coûte une ligne. Deux vigilances : la multiplication d'une inégalité par $(1 - t)^{N+1}$ n'est licite que
parce que ce facteur est positif sur $[0,1]$; et l'hypothèse $\nu > 1$ est ce qui rend $t \mapsto t^{\nu-1}$ continue en
$0$ (pour $\nu < 1$ elle exploserait). Signaler ce rôle de l'hypothèse est apprécié.

**Question 20.c**

**Stratégie.** Sommer les $p_{k}$ de $0$ à $N$ en intervertissant somme finie et intégrale (licite : somme
finie), utiliser 20.a pour la somme géométrique, puis 20.b pour majorer le reste. On obtient $\sum_{k\geq0} p_{k} =$
$1$, ce qui définit une loi.
**Rédaction.** Soit $N \in \mathbb{N}$. D'après la question 19 et par linéarité de l'intégrale (somme finie
d'intégrales de fonctions continues sur $[0,1]$) :

$\sum_{k=0}^{N}p_{k} = \nu \int_{0}^{1} t^{\nu} \Bigl(\sum_{k=0}^{N}(1 - t)^{k}\Bigr)dt.$

La fonction intégrée est continue sur $]0,1]$ et l'on peut y appliquer la question 20.a avec $t > 0$ (le
point $t = 0$ est de mesure nulle et n'affecte pas l'intégrale; on peut aussi intégrer sur $[\epsilon,1]$ puis faire
$\epsilon \rightarrow 0$) :

$\sum_{k=0}^{N}p_{k} = \nu \int_{0}^{1} t^{\nu} \cdot \frac{1 - (1 - t)^{N+1}}{t} dt = \nu \int_{0}^{1} t^{\nu-1}dt - \nu \int_{0}^{1} t^{\nu-1}(1 - t)^{N+1}dt.$

Les deux intégrales sont celles de fonctions continues sur $[0,1]$ (car $\nu - 1 > 0$), donc la séparation
est licite. La première vaut
$\nu \int_{0}^{1} t^{\nu-1}dt = \nu \bigl[\frac{t^{\nu}}{\nu}\bigr]_{0}^{1} = 1.$

Notons $R_{N} = \nu \int^{1}_{0} t^{\nu-1}(1 - t)^{N+1}dt$ le reste. Il est positif (intégrale d'une fonction positive) et,
d'après la question 20.b,
$0 \leq R_{N} \leq \frac{\nu}{N + 2} -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0.$

Par encadrement, $R_{N} \rightarrow 0$, donc

$\sum_{k=0}^{N}p_{k} = 1 - R_{N} -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 1.$

La série $\sum_{k k\in\mathbb{N}}_{k\geq0}p_{k}$ converge donc et vaut $1$. Comme de plus $p_{k} \geq 0$ pour tout $k$ (question 18), la
famille $(p )$ est une distribution de probabilité sur $\mathbb{N}$ : il existe donc une variable aléatoire réelle
discrète $X$, à valeurs dans $\mathbb{N}$, telle que $\mathbb{P}(X = k) = p_{k}$ pour tout $k \in \mathbb{N}$.

$p_{k} \geq 0$ et $\sum_{k=0}^{+\infty}p_{k} = 1 =\Rightarrow \exists X$ discrète telle que $\forall k \in \mathbb{N}, \mathbb{P}(X = k) = p_{k}.$

$\square$

**Commentaire du correcteur.** La question demande une existence, et la justification tient en
deux conditions à vérifier : positivité et somme égale à $1$. Beaucoup de copies calculent la somme
et oublient de dire que les $p_{k}$ sont positifs — c'est pourtant la moitié du critère, et elle est gratuite
(question 18). Le point technique est l'interversion $\sum^{N}_{k=0} \int = \int \sum^{N}_{k=0}$ : elle est licite car la somme
est finie, ce qui doit être écrit; une interversion avec la somme infinie serait, elle, hors programme.
Erreur de calcul classique : simplifier $t /t$ en $t^{\nu}$ au lieu de $t^{\nu-1}$. Enfin, on remarquera que le calcul
donne gratuitement le reste de la série $\sum^{\nu}$: $k_{>N} p_{k} = R_{N} \leq \nu/(N + 2)$, décroissance en $1/N$ — c'est

déjà la signature d'une queue lourde, à comparer avec la décroissance en $e^{-alna}$ de la partie II.
## Partie V : Calculs de moments

Dans cette partie, $\nu > 2$ et $X$ suit la loi de Yule–Simon de paramètre $\nu$ construite en partie IV :
$\mathbb{P}(X = k) = p_{k} = \nu \int^{1}_{0} t^{\nu}(1 - t)^{k}dt$.

**Question 21.a**

**Stratégie.** Intégration par parties sur $I_{n,p+1}$ en primitivant $t^{n}$ et en dérivant $(1 - t)^{p+1}$ : le
crochet s'annule aux deux bornes.
**Rédaction.** Pour $n,p \in \mathbb{N}$, $I_{n,p} = \int_{0}^{1} t^{n}(1 - t)^{p}dt$ est l'intégrale d'une fonction continue sur le

segment $[0,1]$ : elle existe.
Soient $n,p \in \mathbb{N}$. Les fonctions $u : t \mapsto \frac{t^{n+1}}{n + 1}$ et $v : t \mapsto (1-t)^{p+1}$ sont de classe $\mathcal{C}^{1}$ sur $[0,1]$, avec

$u^{\prime}(t) = t^{n}$ et $v^{\prime}(t) = -(p + 1)(1 - t)^{p}$. L'intégration par parties donne

$I_{n,p+1} = \int_{0}^{1} t^{n}(1 - t)^{p+1}dt = \bigl[\frac{t^{n+1}}{n + 1}(1 - t)^{p+1}\bigr]_{0}^{1} +\frac{p + 1}{n + 1} \int_{0}^{1} t^{n+1}(1 - t)^{p}dt.$

$\{ =\}\{_{0} \}$

Le crochet est nul : en $t = 1$ le facteur $(1-t)^{p+1}$ s'annule (car $p+1 \geq 1$), et en $t = 0$ le facteur $t^{n+1}$
s'annule (car $n + 1 \geq 1$). D'où

$\forall n,p \in \mathbb{N}, I_{n,p+1} = \frac{p + 1}{n + 1} I_{n+1,p}.$

$\square$

**Commentaire du correcteur.** Il n'y a qu'un choix à faire — qui dériver, qui primitiver — et
l'énoncé le dicte : puisque la relation attendue relie $I_{n,p+1}$ à $I_{n+1,p}$, l'exposant de $t$ doit augmenter
et celui de $(1 - t)$ diminuer, donc on primitive $t^{n}$. Une copie qui fait l'inverse obtient une relation
valable mais pas celle demandée, et perd du temps. Deux vigilances : le signe $-$ de $v^{\prime}$ compense celui
de l'intégration par parties (d'où un $+$ final); et l'annulation du crochet doit être justifiée aux deux
bornes, avec les exposants $n+1 \geq 1$ et $p+1 \geq 1$ — la formule serait fausse pour des exposants nuls.

**Question 21.b**

**Stratégie.** Récurrence sur $p$, l'hypothèse portant sur tous les $n$ simultanément (c'est indispensable, car la relation de 21.a change aussi $n$).
**Rédaction.** Montrons par récurrence sur $p \in \mathbb{N}$ la propriété

$\mathcal{H}_{p} : \forall n \in \mathbb{N}, I_{n,p} = \frac{n!p!}{(n + p + 1)!} .$

Initialisation ( $p = 0$). Pour tout $n \in \mathbb{N}$,

$I_{n,0} = \int_{0}^{1} t^{n}dt = \frac{1}{n + 1} = \frac{n! \times 1}{(n + 1) \times n!} = \frac{n!0!}{(n + 0 + 1)!},$

car $(n + 1)! = (n + 1)n!$ et $0! = 1$. Donc $\mathcal{H}_{0}$ est vraie.
Hérédité. Supposons $\mathcal{H}_{p}$ vraie pour un certain $p \in \mathbb{N}$, et soit $n \in \mathbb{N}$. La question 21.a donne
$I_{n,p+1} = \frac{p+1}{n+1}I_{n+1,p}$, et l'hypothèse de récurrence appliquée à l'entier $n + 1$ (c'est ici que l'on utilise
le « pour tout $n$ ») donne $I_{n+1,p} = \frac{(n + 1)!p!}{(n + p + 2)!}$. Donc

$I_{n,p+1} = \frac{p + 1}{n + 1} \cdot \frac{(n + 1)!p!}{(n + p + 2)!} = \frac{(p + 1)p!(n + 1)!}{(n + 1)(n + p + 2)!} = \frac{(p + 1)! n!}{(n + p + 2)!},$

en utilisant $(n + 1)!/(n + 1) = n!$ et $(p + 1)p! = (p + 1)!$. Or $n + (p + 1) + 1 = n + p + 2$, donc
$I_{n,p+1} = \frac{n!(p + 1)!}{(n + (p + 1) + 1)!}$ : $\mathcal{H}_{p+1}$ est vraie.

Conclusion. Par récurrence,

$\forall n,p \in \mathbb{N}, I_{n,p} = \int_{0}^{1} t^{n}(1 - t)^{p}dt = \frac{n!p!}{(n + p + 1)!} .$

$\square$

**Commentaire du correcteur.** Le point décisif est la forme de la récurrence : il faut récurrer
sur $p$ avec une propriété quantifiée sur tous les $n$, car la relation de 21.a fait passer de $I_{n,p+1}$ à
$I_{n+1,p}$ — l'indice $n$ change. Une récurrence « à $n$ fixé » ne boucle pas; c'est l'erreur structurelle la
plus fréquente sur cette question, et elle coûte cher car elle rend la démonstration invalide même
si tous les calculs sont justes. La symétrie $I_{n,p} = I_{p,n}$ (visible sur la formule, et démontrable par le
changement de variable $t \mapsto 1 - t$) est un bon contrôle. Cette intégrale est la fonction bêta d'Euler,
$I_{n,p} = B(n + 1,p + 1)$ : hors programme, mais la mention ne nuit pas.

**Question 21.c**

**Stratégie.** Reconnaître $I_{1,N}$ et appliquer 21.b.
**Rédaction.** Pour $N \in \mathbb{N}$, on a $\int_{0}^{1} t(1 - t)^{N}dt = I_{1,N}$, donc par la question 21.b avec $n = 1$,

$p = N$ :
$I_{1,N} = \frac{1!N!}{(1 + N + 1)!} = \frac{N!}{(N + 2)!} = \frac{N!}{(N + 2)(N + 1)N!} = \frac{1}{(N + 1)(N + 2)}.$

Par conséquent
$(N + 1)\int_{0}^{1} t(1 - t)^{N}dt = \frac{N + 1}{(N + 1)(N + 2)} = \frac{1}{N + 2},$

d'où
$N_{\rightarrow}lim_{+\infty}(N + 1)\int_{0}^{1} t(1 - t)^{N}dt =_{N\rightarrow}lim_{+\infty} \frac{1}{N + 2} = 0.$

$\square$

**Commentaire du correcteur.** Question de vérification : elle teste seulement qu'on sait appliquer 21.b avec les bons indices. Erreur possible : lire $\int^{1}_{0} t(1 - t)^{N}$ comme $I_{N,1}$ au lieu de $I_{1,N}$ —
la formule étant symétrique, cela ne change rien au résultat, mais l'écriture doit rester cohérente.
Le résultat est le point clé de la question 22.c : il dit que $\int^{1}_{0} t(1 - t)^{N}dt$ est un $o(1/N)$, ce qui
permettra de tuer le terme en $(N + 1)$ de la question 22.a. Un candidat qui, en fin de 21.c, écrit «
nous réutiliserons ce résultat en 22.c » a compris l'architecture de la partie.

**Question 22.a**

**Stratégie.** Dériver l'identité géométrique de la question 20.a par rapport à $t$. On peut aussi
dériver par rapport à $x = 1 - t$; l'énoncé invite à partir de 20.a.
**Rédaction.** Soit $N \in \mathbb{N}^{\ast}$ et $t \in]0,1]$. D'après la question 20.a,

$S_{N}(t) = \sum_{k=0}^{N}(1 - t)^{k} = \frac{1 - (1 - t)^{N+1}}{t}.$

Les deux membres sont des fonctions dérivables de $t$ sur $]0,1]$ (polynôme à gauche, quotient à
dénominateur non nul à droite). Dérivons.
Membre de gauche. $\frac{d}{dt}(1 - t)^{k} = -k(1 - t)^{k-1}$, donc

$S_{N}^{\prime}(t) = -\sum_{k=1}^{N}k(1 - t)^{k-1}$

(le terme $k = 0$, constant, disparaît).
Membre de droite. Posons $u(t) = 1-(1-t)^{N+1}$, de sorte que $S_{N} = u/t$ avec $u^{\prime}(t) = (N+1)(1-t)^{N}$.
Alors

$S_{N}^{\prime}(t) = \frac{u^{\prime}(t)t - u(t)}{t^{2}} = \frac{(N + 1)(1 - t)^{N}t - 1 + (1 - t)^{N+1}}{t^{2}} = \frac{(N + 1)(1 - t)^{N}}{t} - \frac{1}{t^{2}} + \frac{(1 - t)^{N+1}}{t^{2}}.$

En égalant les deux expressions et en multipliant par $-1$ :

$\forall N \in \mathbb{N}, \forall t \in]0,1], \sum_{k=1}^{N}k(1 - t)^{k-1} = \frac{1}{t^{2}} - \frac{(1 - t)^{N+1}}{t^{2}} - \frac{(N + 1)(1 - t)^{N}}{t} .$

Contrôle. Pour $t = 1$ : le membre de gauche vaut $\sum^{N}_{k=1} k \cdot 0^{k-1} = 1$ (seul le terme $k = 1$ survit,
avec $0^{0} = 1$), et le membre de droite vaut $1 - 0 - 0 = 1$. Pour $N = 1$ : à gauche $1$; à droite
$\frac{1}{t^{2}} - \frac{(1-t)^{2}}{t^{2}} - \frac{2(1-t)}{t} = \frac{1-(1-t)^{2}-2t(1-t)}{t^{2}} = \frac{2t-t^{2}-2t+2t^{2}}{t^{2}} = 1$. $\checkmark \square$

**Commentaire du correcteur.** L'énoncé impose la méthode (« en utilisant la question 20.a »),
il faut donc bien partir de l'identité géométrique et dériver — pas réciter une formule apprise. Trois
pièges. (i) La dérivation se fait par rapport à $t$, et $\frac{d}{dt}(1 - t)^{k} = -k(1 - t)^{k-1}$ : le signe $-$ venant
de la dérivée interne est l'erreur la plus commune; il se compense avec celui du membre de droite,
mais seulement si l'on ne l'a oublié nulle part. (ii) On dérive une identité valable sur un intervalle :
préciser $]0,1]$, ouvert en $0$, sans quoi le quotient n'a pas de sens. (iii) La dérivation d'une somme est
licite ici parce qu'elle est finie — dériver terme à terme une série entière serait un autre théorème.
Enfin, tester la formule sur $N = 1$ ou $t = 1$ coûte deux lignes et évite de propager une erreur de
signe dans toute la question 22.c.

**Question 22.b**

pass **S** a **t** g **r** e **a** l **t** a **ég** co **ie** n**.** veDrgévenelcoep,paesrsu $\nu$ r $té^{\nu}$ e $(1$ pa$-$ r $\nu t)/>t^{2}2$. $= \nu \bigl(t^{\nu-2} - t^{\nu-1}\bigr)$ et intégrer terme à terme. Vérifier au

**Rédaction.** Pour $t \in]0,1]$,

$\nu t^{\nu}(1 - t)\frac{1}{t^{2}} = \nu t^{\nu-2}(1 - t) = \nu \bigl(t^{\nu-2} - t^{\nu-1}\bigr).$

Comme $\nu > 2$, on a $\nu-2 > 0$ et $\nu-1 > 1 > 0$ : les deux fonctions $t \mapsto t^{\nu-2}$ et $t \mapsto t^{\nu-1}$ se prolongent
par continuité en $0$ (par la valeur $0$), donc l'intégrale porte en réalité sur une fonction continue sur
$[0,1]$ et converge. On calcule

$\int_{0}^{1} t^{\nu-2}dt = \bigl[\frac{t^{\nu-1}}{\nu - 1}\bigr]_{0}^{1} = \frac{1}{\nu - 1}, \int_{0}^{1} t^{\nu-1}dt = \bigl[\frac{t^{\nu}}{\nu}\bigr]_{0}^{1} = \frac{1}{\nu},$

d'où $\nu \bigl( \bigr)$
$\int_{0}^{1} \nu t (1 - t)\frac{1}{t^{2}} dt = \nu \frac{1}{\nu - 1} - \frac{1}{\nu} = \nu \cdot \frac{\nu - (\nu - 1)}{\nu(\nu - 1)} = \nu \cdot \frac{1}{\nu(\nu - 1)}.$

$\int_{0}^{1} \nu t^{\nu}(1 - t)\frac{1}{t^{2}} dt = \frac{1}{\nu - 1} .$

$\square$

**Commentaire du correcteur.** Calcul court, mais deux exigences. (i) La simplification $t^{\nu}/t^{2} =$
$t^{\nu-2}$ doit être écrite : c'est elle qui fait apparaître l'exposant critique $\nu -2$ et donc l'hypothèse $\nu > 2$
de la partie. (ii) Il faut dire un mot de la convergence en $0$ : $t^{\nu-2}$ n'est intégrable au voisinage de $0$
que si $\nu - 2 > -1$, et c'est largement le cas ici. Ne pas confondre avec la question 23, où l'exposant
descendra à $\nu -3$ et où l'hypothèse $\nu > 2$ deviendra tout juste suffisante. Enfin, le résultat $\frac{1}{\nu-1}$ n'est
pas un hasard : c'est déjà $\mathbb{E}(X)$, comme la question 22.c va le confirmer — le remarquer prépare la
suite.

**Question 22.c**

**Stratégie.** Écrire la somme partielle $\sum^{N}_{k=1} k p_{k}$, y injecter la formule de 22.a, identifier le terme
principal (22.b) et majorer les deux restes à l'aide de 20.b et 21.c. Les termes étant positifs, la
convergence de la somme partielle suffit à conclure à l'existence de l'espérance.
**Rédaction.** Par définition, $X$ admet une espérance si et seulement si la série $\sum_{k\geq0} k p_{k}$ converge
(les termes sont positifs, la sommabilité équivaut donc à la convergence de la série, et il n'y a pas
de problème d'absolue convergence).
Soit $N \in \mathbb{N}^{\ast}$. Par la question 19 et linéarité (somme finie) :

$\Sigma_{N} := \sum_{k=1}^{N}k p_{k} = \nu \int_{0}^{1} t^{\nu} \Bigl(\sum_{k=1}^{N}k(1 - t)^{k}\Bigr)dt = \nu \int_{0}^{1} t^{\nu}(1 - t)\Bigl(\sum_{k=1}^{N}k(1 - t)^{k-1}\Bigr)dt,$

où l'on a factorisé $(1 - t)$. En injectant la question 22.a (valable pour $t \in]0,1]$) :

$\Sigma_{N} = \nu \int_{0}^{1} t^{\nu}(1 - t)\frac{1}{t^{2}}dt-\nu \int_{0}^{1} t^{\nu}(1 - t)\frac{(1 - t)^{N+1}}{t^{2}}dt-\nu(N + 1)\int_{0}^{1} t^{\nu}(1 - t)\frac{(1 - t)^{N}}{t}dt.$

$\{ =\}_{:T}\{_{1} \} \{ \}\{_{(1)} \} \{ \}\{_{(2)} \}$
$=:R_{N} =:R_{N}$

Chacune des trois intégrales porte sur une fonction continue sur $[0,1]$ (les exposants de $t$ sont
$\nu - 2 > 0$, $\nu - 2 > 0$ et $\nu - 1 > 0$), donc la séparation est licite.
Terme principal. Par la question 22.b, $T_{1} = \frac{1}{\nu - 1}$.

Premier reste. $R_{N} = \nu \int_{0}^{1} t (1 - t) dt$. Comme $\nu - 2 > 0$, on a $0 \leq t \leq 1$ sur $[0,1]$,
$(1) \nu-2 N+2 \nu-2$

donc (même argument qu'en 20.b)

$0 \leq R_{N} \leq \nu \int_{0}^{1}(1 - t) dt = \frac{\nu}{N + 3} -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0.$
$(1) N+2$

Second reste. $R_{N} = \nu(N + 1)\int_{0}^{1} t (1 - t) dt$. Comme $\nu - 1 > 1$, on a $t \leq t$ pour
$(2) \nu-1 N+1 \nu-1$

$t \in [0,1]$, donc

$0 \leq R_{N} \leq \nu(N + 1)\int_{0}^{1} t(1 - t) dt = \nu(N + 1)I_{1,N+1} = \nu(N + 1) \cdot \frac{1}{(N + 2)(N + 3)},$
$(2) N+1$

en utilisant la question 21.b (ou 21.c au rang $N + 1$). Le majorant est équivalent à $\nu/N$, donc tend
$(2)$
vers $0$; par encadrement $R_{N} \rightarrow 0$.

Conclusion. La suite $(\Sigma_{N})$ des sommes partielles converge :

$\Sigma_{N} = \frac{1}{\nu - 1} - R_{N} - R_{N} -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{1}{\nu - 1}.$
$(1) (2)$

Comme les termes $k p_{k}$ sont positifs, la convergence de $(\Sigma_{N})$ signifie exactement que la série $\sum k p_{k}$
converge. Donc $X$ admet une espérance et

$\mathbb{E}(X) = \sum_{k=0}^{+\infty}k \mathbb{P}(X = k) = \frac{1}{\nu - 1} .$

$\square$

**Commentaire du correcteur.** C'est la question la plus longue du sujet et elle se joue sur la
méthode : on ne peut pas manipuler directement la série infinie sous l'intégrale (interversion hors
programme), il faut passer par les sommes partielles $\Sigma_{N}$, dont l'expression exacte est donnée par
22.a, puis faire tendre $N$. Écrire d'emblée $\mathbb{E}(X) = \nu \int^{1}_{0} t^{\nu}(1 - t)/t^{2}dt$ sans passer par $\Sigma_{N}$ donne le
bon résultat mais ne démontre rien, et perd l'essentiel des points. Trois vigilances techniques. (i) La
factorisation de $(1 - t)$ pour retrouver la somme $\sum k(1 - t)^{k-1}$ de 22.a. (ii) Pour le second reste,
la majoration $t^{\nu-1} \leq t$ utilise $\nu - 1 \geq 1$, donc $\nu \geq 2$ : c'est là que sert l'hypothèse $\nu > 2$, et c'est
emdlolaenjcoqrula'ietsipopenérrmianneutcteidlie'sixanibvsltoeeq.u»(eii—ri)2L1saa.cnp;somesilatleijv,oiritleérfadpueasdrrtae $1$ irtmadueissliceeusuttecdreelq' $t$ aubdisoponelnurmeerecatoitndv $\nu$ ee $($ cr $N$ ogne $+$ nclcu $1$ er.$)$ e$/($ « $N$ la $+$ sé $2$ r$)$ ie $\rightarrow$ con $\nu$ v$/=$ erg $0$ e,

**Question 23.a**

**Stratégie.** Développer $(1 - t)^{2}$, simplifier par $t^{3}$, et intégrer trois puissances. La convergence en
$0$ tient à $\nu - 3 > -1$, c'est-à-dire $\nu > 2$.
**Rédaction.** L'énoncé admet que $\mathbb{E}((X - 1)X) = \nu \int_{0}^{1} t^{\nu}(1 - t)^{2}\frac{2}{t^{3}}dt$. Pour $t \in]0,1]$,

$\nu t^{\nu}(1 - t)^{2}\frac{2}{t^{3}} = 2\nu t^{\nu-3} \bigl(1 - 2t + t^{2}\bigr) = 2\nu \bigl(t^{\nu-3} - 2t^{\nu-2} + t^{\nu-1}\bigr).$

Comme $\nu > 2$, on a $\nu - 3 > -1$, donc $t \mapsto t^{\nu-3}$ est intégrable au voisinage de $0$ (intégrale de
Riemann $\int^{1}_{0} t^{-\alpha}$ convergente pour $\alpha < 1$); les deux autres exposants sont plus grands, donc a
fortiori intégrables. Les trois intégrales convergent et

$\int_{0}^{1} t^{\nu-3}dt = \frac{1}{\nu - 2}, \int_{0}^{1} t^{\nu-2}dt = \frac{1}{\nu - 1}, \int_{0}^{1} t^{\nu-1}dt = \frac{1}{\nu}.$

D'où $\bigl( \bigr)$
$\mathbb{E}((X - 1)X) = 2\nu \frac{1}{\nu - 2} - \frac{2}{\nu - 1} + \frac{1}{\nu} .$

Réduisons au dénominateur commun $\nu(\nu - 1)(\nu - 2)$ :

$\frac{1}{\nu - 2} - \frac{2}{\nu - 1} + \frac{1}{\nu} = \frac{\nu(\nu - 1) - 2\nu(\nu - 2) + (\nu - 1)(\nu - 2)}{\nu(\nu - 1)(\nu - 2)}.$

Le numérateur vaut
$\bigl(\nu^{2} - \nu\bigr) - \bigl(2\nu^{2} - 4\nu\bigr) + \bigl(\nu^{2} - 3\nu + 2\bigr) = (1 - 2 + 1)\nu^{2} + (-1 + 4 - 3)\nu + 2 = 2.$

Donc
$\mathbb{E}((X - 1)X) = 2\nu \cdot \frac{2}{\nu(\nu - 1)(\nu - 2)},$

c'est-à-dire
$\mathbb{E}((X - 1)X) = \frac{4}{(\nu - 1)(\nu - 2)} .$

$\square$

**Commentaire du correcteur.** Calcul purement technique, où deux points se surveillent. (i)
La convergence : l'exposant $\nu - 3$ peut être négatif (par exemple $\nu = 2,5$ donne $t^{-0,5}$), l'intégrale
est alors généralisée en $0$ et il faut le signaler — c'est exactement pour cela que l'énoncé impose
$\nu > 2$ dans cette partie. Beaucoup de copies intègrent sans un mot et perdent le point de rigueur.
(ii) L'annulation miraculeuse du numérateur en $\nu^{2}$ et en $\nu$ : elle doit être conduite explicitement,
un développement bâclé donne un polynôme de degré $2$ au numérateur et un résultat faux. Contrôle
qraupiivdaeu:tp $0$ ouprre $\nu$ sq $\rightarrow$ ue $+$ sû $\infty$ re,m $\mathbb{E}$ e $($ n $($ t $X$ à$-$ la $1)$ li $X$ m$)$ it $\sim$ e. $4/\nu^{2}$ tandis que $\mathbb{E}(X) \sim 1/\nu$ — cohérent avec une variable

**Question 23.b**

**Stratégie.** $X^{2} = (X - 1)X + X$ : le moment d'ordre $2$ existe par somme de deux variables
admettant une espérance, puis $\mathbb{V}(X) = \mathbb{E}(X^{2}) - \mathbb{E}(X)^{2}$.

**Rédaction.** Existence. On a l'identité $X^{2} = (X - 1)X + X$. Or $(X - 1)X$ admet une espérance
(admis par l'énoncé, calculée en 23.a) et $X$ aussi (question 22.c). Par linéarité de l'espérance, $X^{2}$
admet une espérance et
$\mathbb{E}\bigl(X^{2}\bigr) = \mathbb{E}((X - 1)X) + \mathbb{E}(X) = \frac{4}{(\nu - 1)(\nu - 2)} + \frac{1}{\nu - 1}.$

Comme $X$ admet un moment d'ordre $2$, elle admet une variance (théorème de König–Huygens).

Calcul.
$\mathbb{V}(X) = \mathbb{E}\bigl(X^{2}\bigr) - \mathbb{E}(X)^{2} = \frac{4}{(\nu - 1)(\nu - 2)} + \frac{1}{\nu - 1} - \frac{1}{(\nu - 1)^{2}}.$

Réduisons au dénominateur commun $(\nu - 1)^{2}(\nu - 2)$ :

$\mathbb{V}(X) = \frac{4(\nu - 1) + (\nu - 1)(\nu - 2) - (\nu - 2)}{(\nu - 1)^{2}(\nu - 2)}.$

Le numérateur vaut
$(4\nu - 4) + \bigl(\nu^{2} - 3\nu + 2\bigr) - (\nu - 2) = \nu^{2} + (4 - 3 - 1)\nu + (-4 + 2 + 2) = \nu^{2}.$

Donc
$\mathbb{V}(X) = \frac{\nu^{2}}{(\nu - 1)^{2}(\nu - 2)} .$

$\square$

**Commentaire du correcteur.** L'énoncé demande de justifier l'existence avant de calculer :
c'est le premier point, et il repose sur l'astuce $X^{2} = (X - 1)X + X$, qui évite d'avoir à sommer
directement $\sum^{2}k p_{k}$. Le second point est König–Huygens, à citer nommément. Erreurs fréquentes :
oublier le carré dans $\mathbb{E}(X)^{2}$ (et écrire $-1/(\nu - 1)$ au lieu de $-1/(\nu - 1)^{2}$), ou se tromper de dénominateur commun. La simplification finale en $\nu^{2}$ est de nouveau spectaculaire : il faut la conduire
peqxuropeplsotrsieoemnae2un3tb..coC.rodndtruôldeodmeacionheédreenvcael:idqiutéa,ncde $\nu$ q $\rightarrow$ ui e $2s^{+}$ t,l $\mathbb{V}$ a $($ m $X$ a$)$ rq $\rightarrow$ ue $+$ d $\infty$ esaloloisrsàququee $\mathbb{E}$ u $($ e $X$ lo$)$ u $\rightarrow$ rde $1$ e—t alannvaornicaenclae

**Question 23.c**

**Stratégie.** Former le quotient, simplifier, puis comparer $\nu^{2}$ et $(\nu - 1)(\nu - 2)$ en étudiant leur
différence.
**Rédaction.** D'après 22.c et 23.b, avec $\nu > 2$ :

$\frac{\mathbb{V}(X)}{\mathbb{E}(X)} = \frac{\nu^{2}}{(\nu - 1)^{2}(\nu - 2)} \times (\nu - 1) = \frac{\nu^{2}}{(\nu - 1)(\nu - 2)}.$

(La division est licite car $\mathbb{E}(X) = 1/(\nu - 1) > 0$.)

Comme $\nu > 2$, les deux facteurs $\nu - 1 > 1 > 0$ et $\nu - 2 > 0$ sont strictement positifs, donc le
dénominateur $(\nu -1)(\nu -2)$ est strictement positif. Comparons alors numérateur et dénominateur :

$\nu^{2} - (\nu - 1)(\nu - 2) = \nu^{2} - \bigl(\nu^{2} - 3\nu + 2\bigr) = 3\nu - 2.$

Or $\nu > 2$ donne $3\nu - 2 > 4 > 0$. Donc $\nu^{2} > (\nu - 1)(\nu - 2) > 0$, et en divisant par le dénominateur
positif :
$\frac{\mathbb{V}(X)}{\mathbb{E}(X)} = \frac{\nu^{2}}{(\nu - 1)(\nu - 2)} > 1 .$

$\square$

**Commentaire du correcteur.** La difficulté est nulle, le formalisme compte : pour prouver
$A/B > 1$ avec $B > 0$, on montre $A - B > 0$ — l'écrire dans cet ordre évite toute manipulation
d'inégalité par un facteur de signe inconnu. Deux erreurs à éviter : diviser par $(\nu -1)(\nu -2)$ sans en
avoir vérifié le signe (il serait négatif pour $1 < \nu < 2$!), et oublier que le rapport se simplifie — le
calcul $\mathbb{V}/\mathbb{E} = \nu^{2}/((\nu - 1)(\nu - 2))$ doit être écrit avant toute comparaison. Enfin, il vaut la peine de
eresmt da'raquutearnqtupelules rmapaprqourtéeteqnudev $\nu$ eresst $1^{+}$ prqoucahnedd $\nu$ e $2\rightarrow$. $+\infty$ et vers $+\infty$ quand $\nu \rightarrow 2^{+}$ : la sur-dispersion

**Question 24**

**Stratégie.** Confronter les deux modèles par la statistique qui les sépare : l'indice de dispersion
$\mathbb{V}/\mathbb{E}$, égal à $1$ pour Poisson (question 4) et $> 1$ pour Yule–Simon (question 23.c). C'est la question
de synthèse annoncée par l'énoncé comme la seule non indépendante.
**Rédaction.** Les deux modèles proposés sont :
— **Partie I** (mutation induite par l'antibiotique, chaque bactérie mutant indépendamment) : $X$
suit approximativement une loi de Poisson, pour laquelle (question 4)
$\frac{\mathbb{V}(X)}{\mathbb{E}(X)} = 1;$

— **Partie V** (mutation spontanée survenant au fil des divisions, transmise à toute la descendance) :
$X$ suit une loi de Yule–Simon de paramètre $\nu > 2$, pour laquelle (question 23.c)

$\frac{\mathbb{V}(X)}{\mathbb{E}(X)} = \frac{\nu^{2}}{(\nu - 1)(\nu - 2)} > 1.$

Le rapport $\mathbb{V}/\mathbb{E}$ sépare donc les deux modèles, et il présente l'avantage décisif de ne dépendre d'aucun
paramètre dans le premier cas.
Protocole. On réalise $n$ cultures indépendantes, dans des conditions identiques, et on note
$x_{1},...,x_{n}$ les nombres de bactéries résistantes obtenus : c'est un échantillon de la loi de $X$. On
calcule alors la moyenne et la variance empiriques,

$x\bar = \frac{1}{n} \sum_{i=1}^{n}x_{i}, s^{2} = \frac{1}{n - 1} \sum_{i=1}^{n}(x_{i} - x\bar)^{2} ,$

puis l'indice de dispersion empirique $D = s^{2}/x\bar$. Par la loi des grands nombres, $x\bar$ et $s^{2}$ convergent (en
probabilité) vers $\mathbb{E}(X)$ et $\mathbb{V}(X)$ quan $\widehat{d} n \rightarrow +\infty$, donc $D\widehat$ converge vers $\mathbb{V}(X)/\mathbb{E}(X)$. On conclut :

$D = s^{2}/x\bar$ proche de $1 =\Rightarrow$ on privilégie le modèle de la partie I (Poisson)$,$
$\widehat 2$
$D = s /x\bar$ nettement supérieur à $1 =\Rightarrow$ on privilégie le modèle de la partie V (Yule–Simon)$.$
$\widehat$

Historiquement, c'est exactement ce que Luria et Delbrück ont observé : sur des cultures parallèles,
la variance du nombre de résistantes dépassait la moyenne de plusieurs ordres de grandeur (quelques
cultures « jackpot » contenant énormément de résistantes, la plupart n'en contenant presque aucune).
Cette sur-dispersion a permis de rejeter l'hypothèse d'une adaptation dirigée par l'antibiotique au
profit de mutations spontanées antérieures à l'exposition — résultat qui a valu à ses auteurs le prix
Nobel de médecine en 1969. $\square$

$0.8$
Yule–Simon, $\nu = 3$ ( $\mathbb{V}/\mathbb{E} = 4,5$)
Poisson, $\lambda = 0,5$ ( $\mathbb{V}/\mathbb{E} = 1$)
$0.6$
$)$
$k$
$=$
$0.4$
$X($
$\mathbb{P}$
$0.2$

$0$
$0 1 2 3 4 5 6 7 8$
$k$ (nombre de bactéries résistantes)

Question 24, illustration. Les deux lois ont exactement la même espérance $\mathbb{E}(X) = 0,5$ : la moyenne ne permet
donc pas d $e_{-}l_{(}e_{\nu}s_{+1}d_{)}$ istinguer. En revanche la loi de Yule–Simon met beaucoup plus de masse sur les grandes valeurs
(queue en $k$ , décroissance polynomiale) que la loi de Poisson (décroissance en $1/k!$) : c'est cette queue lourde
qui gonfle la variance et fait passer l'indice de dispersion de $1$ à $4,5$.

**Commentaire du correcteur.** C'est la question de synthèse, et l'énoncé prévient qu'elle est la
seule à dépendre des autres : il faut donc explicitement mobiliser les questions 4 et 23.c, pas seulement
raisonner « intuitivement ». Une réponse complète comporte trois éléments : (i) l'identification de la
statistique discriminante $\mathbb{V}/\mathbb{E}$ et la raison pour laquelle elle discrimine (valeur $1$ contre valeur $> 1$,
la première sans paramètre); (ii) sa version empirique, calculable sur un échantillon, avec la mention
de la loi des grands nombres qui justifie qu'elle approche la vraie valeur; (iii) la règle de décision. Les
erreurs typiques sont de proposer une comparaison des moyennes (les deux modèles peuvent avoir la
même espérance, cf. la figure), ou d'estimer $\lambda$ et $\nu$ séparément puis de « regarder laquelle colle mieux
» — ce qui n'est pas faux mais bien plus lourd, et suppose des outils d'ajustement hors programme.
Une remarque sur l'interprétation biologique (grappes de descendantes $\Rightarrow$ cultures « jackpot » $\Rightarrow$
sur-dispersion) est le meilleur moyen de montrer qu'on a compris ce que le sujet racontait depuis la
première page.

**Récapitulatif des résultats.**

Question Objet Résultat

1 loi de $X_{N} \mathcal{B}(N,\lambda/N)$
2 limite $e^{-\lambda}$
34 cinodnivceergdeendceispersion (Poisson) $\mathcal{B}(N,\lambda/N1) \rightarrow_{\psi}\mathcal{P}_{(t)}(_{-}\lambda_{t})_{a}$

5–6 Markov puis Chernoff $\mathbb{P}(X > a) \leq e$
7.a log-transformée $\psi(t) = \lambda(e^{t} - 1)$
7.b optimisation en $t^{\ast} = ln(a/\lambda) exp(aln\lambda - alna + a - \lambda)$
7.c comparaison la borne 7.b est un $o$ de celle de 5
8–9 transformée de Laplace $L_{P}(\nu) = \sum_{k} a_{k} k!\nu^{k}$
10–13 $L$ endomorphisme $kerL = \{0\}$, $L$ bijectif
14 matrice ( $d = 3$) $diag(1,1,2,6)$
15–16 spectre $\{1,2!,...,d!\}$, $L$ toujours diagonalisable
17 commutant de $diag(0,0,1) c = f = g = h = 0$, $dimC(A) = 5$
18–19 loi de Yule–Simon $p_{k} = \nu \int_{k}^{1} t^{\nu}(1 - t)^{k}dt$
20 somme des $p_{k} \sum^{0} p_{k} = 1$

21.b intégrale d'Euler $I_{n,p} = n!p!/(n + p + 1)!$
222323...bca vemsaoprmiéarneancnetcefactoriel $\nu4_{2}\mathbb{E}//(\left(X\left(\nu\nu) --=111\right)/\left(_{2}\nu(\nu\nu---212\right))\bigr)$

23.c indice de dispersion $\nu^{2}/((\nu - 1)(\nu - 2)) > 1$
24 test comparer $s^{2}/x\bar$ à $1$
