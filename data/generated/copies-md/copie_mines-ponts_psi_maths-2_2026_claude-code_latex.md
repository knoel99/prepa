# Mines-Ponts 2026 — Maths 2 — filière PSI

Copie rédigée par une IA-candidate — La Belle Copie

Session 2026
## En-tête et carte stratégique

**Le sujet.** Le problème calcule la probabilité $q_{n}(k)$ qu'un entier tiré uniformément dans $\left[1;n\right]$ soit
sans facteur à la puissance $k$, et montre que cette probabilité converge vers $1/\zeta(k)$ quand $n \rightarrow +\infty$.
Le fil directeur est une chaîne de trois calculs indépendants qui se rejoignent à la toute fin : la partie
1 calcule $\sum_{n\geq1} \frac{1}{n^{2}+x^{2}}$ par une équation différentielle satisfaite par une série de fonctions; la partie
2 en déduit le développement en série entière de $x \mapsto x/(e^{x} - 1)$, donc les nombres de Bernoulli
et les valeurs $\zeta(2) = \pi^{2}/6$ et $\zeta(4) = \pi^{4}/90$; la partie 3 traite le problème de dénombrement par
inclusion–exclusion et fonction de Möbius, puis passe à la limite par convergence dominée; la partie
4 établit l'identité $\sum_{i\geq1} \mu(i)i^{-s} = 1/\zeta(s)$ en contournant les familles sommables (hors programme
en PSI) par un encadrement d'aires sous une hyperbole.

**Avertissement sur les commentaires.** Le rapport du jury de la session 2026 n'est pas encore
paru (les rapports des Mines-Ponts sont publiés à l'automne suivant la session). Aucune statistique de
réussite, aucun barème et aucune citation de jury ne sont donc disponibles : les blocs « Commentaire
du correcteur » ci-dessous n'engagent que le correcteur qui rédige cette copie. Ils signalent les pièges
réels de chaque question, les erreurs qu'un candidat a le plus de chances de commettre, et les points
de rédaction où les points se perdent d'ordinaire sur ce type de sujet. Rien n'y est attribué au jury.

**Ordre de traitement conseillé.** Les quatre parties sont, à deux questions près, indépendantes;
l'énoncé le dit explicitement. En 3 heures, le meilleur rendement s'obtient ainsi :

1. **Partie 3 (questions 15 à 19) en premier** : c'est le bloc le plus rentable. Les questions 15, 16
et 17 sont des questions de cours déguisées (formule du crible démontrée par les indicatrices) et
ne dépendent de rien. Les questions 18 et 19 sont de la traduction soignée.
2. **Partie 1, questions 1 à 4** : la question 1 est une somme géométrique intégrée, la question 2
une majoration de reste, la question 4 une convergence normale. Trois questions faciles, dont la
2 fournit la majoration uniforme qui sert à la question 5.
3. **Partie 4, questions 21 à 25** : la question 23 (somme des $\mu(d)$ sur les diviseurs) et la question
25 (conclusion) sont courtes et se traitent même sans avoir fait 21 et 22.
4. **Partie 2, questions 10 à 14** : calculatoire mais très guidé; la question 14 donne $\zeta(2)$ et $\zeta(4)$,
résultats spectaculaires qui valorisent la copie.
5. **Questions difficiles, à garder pour la fin** : 5, 8, 20, 22.

**Questions discriminantes (analyse du correcteur).**
— **Question 5** : c'est le verrou de la partie 1. Intégrer terme à terme $\sum sin(nt)/n$ sur $[0;\theta]$ est faux
tel quel (la convergence n'y est pas uniforme : la somme est discontinue en $0$). L'outil naturel,
la transformation d'Abel, est hors programme en PSI. La voie propre consiste à réutiliser la
majoration de la question 2, qui est uniforme sur tout segment de $]0;\pi[$, puis à faire tendre la
borne inférieure vers $0$ en invoquant la continuité de $S$ établie à la question 4.

— **Question 8** : il faut voir que $g_{x}$ restreinte à $[0;\pi]$ résout $(E_{x})$, donc s'écrit $P + Ae^{xt} + B e^{-xt}$,
et que les deux conditions $g_{x}^{\prime}(0) = g_{x}^{\prime}(\pi) = 0$ déterminent $A$ et $B$. Le raccordement est le pas
conceptuel du sujet.
— **Question 20** : la domination est le point délicat. La majoration naïve $\vert f_{n}(t)\vert \leq 1/d^{k}$ ne suffit
pas telle quelle; il faut la convertir en une fonction de $t$ intégrable sur $[1;+\infty[$, ce qui s'obtient
par $d > t/2$.
— **Question 22** : la clé est la réindexation $(m,d) \mapsto (d,m/d)$, déjà utilisée en 21, et le fait que la
différence entre le produit des sommes partielles et la somme partielle du produit ne porte que
sur $E_{N} \backslash F_{N}$.

**Périmètre du programme.** Tous les outils employés sont au programme de PSI (millésime 2021) :
séries de fonctions et convergence uniforme, dérivation et intégration terme à terme, théorème de
convergence dominée, séries entières et produit de Cauchy, équations différentielles linéaires du second
ordre à coefficients constants, espaces probabilisés et espérance, et les « rudiments d'arithmétique
dans $\mathbb{N}$ » de PCSI (divisibilité, nombres premiers, décomposition en facteurs premiers). Deux outils
naturels sont explicitement hors programme et sont donc écartés, avec mention à l'endroit où ils
tenteraient : la **transformation d'Abel** (question 5) et les **familles sommables** hors du contexte
probabiliste (questions 21–22).
## Partie 1 : calcul de la somme $\sum_{2}^{+\infty}$
## $1$
## $n + x^{2}$
$n=1$

**Question 1**

**Stratégie.** Le second membre contient le quotient caractéristique d'une somme géométrique de
raison $e^{i\theta}t$. On reconnaît cette somme, on la multiplie par $e^{i\theta}$ pour retrouver les exposants $e^{ik\theta}$, puis
on intègre terme à terme — il s'agit ici d'une somme finie, donc la linéarité de l'intégrale suffit,
aucun théorème d'interversion n'est requis.

**Rédaction.** Soit $\theta \in \mathbb{R} \backslash 2\pi\mathbb{Z}$ et $n \in \mathbb{N}^{\ast}$.

Le second membre a un sens. Pour $t \in [0;1]$, $\vert e^{i\theta}t\vert = t \leq 1$; si l'on avait $e^{i\theta}t = 1$, alors
$t = \vert e^{i\theta}t\vert = 1$ puis $e^{i\theta} = 1$, c'est-à-dire $\theta \in 2\pi\mathbb{Z}$, ce qui est exclu. Donc $1 - e^{i\theta}t /= 0$ pour tout
$t \in [0;1]$ et la fonction intégrée est continue sur $[0;1]$ (quotient de fonctions continues dont le
dénominateur ne s'annule pas).
Somme géométrique. La raison $q = e^{i\theta}t$ vérifie $q /= 1$, donc

$j n$
$\sum_{j=0}^{n-1} e t = \frac{1 - \bigl(e^{i\theta}t\bigr)}{1 - e^{i\theta}t}.$
$\Bigl( i_{\theta} \Bigr)$

En multipliant par $e^{i\theta}$ :

$n n-1 n$
$e^{i\theta} \frac{1 - \bigl(e^{i\theta}t\bigr)}{1 - e^{i\theta}t} = \sum_{j=0}^{i(j+1)\theta}e t^{j} = \sum_{k=1}^{ik\theta}e t^{k-1},$

après le changement d'indice $k = j + 1$.
Intégration. Les deux membres sont continus sur $[0;1]$; par linéarité de l'intégrale sur une somme
finie, $n$
$n$
$\int_{0}^{1} e^{i\theta} \frac{1 - \bigl(e^{i\theta}t\bigr)}{1 - e^{i\theta}t} dt = \sum_{k=1}^{ik\theta}e \int_{0}^{1} t^{k-1} dt = \sum_{k=1}^{n} \frac{e^{ik\theta}}{k}.$

$\square$

**Commentaire du correcteur.** Question d'ouverture, à traiter en dix lignes. Deux vérifications
sont néanmoins nécessaires : que $1 - e^{i\theta}t$ ne s'annule pas sur $[0;1]$ (sans elle, l'intégrale écrite dans
l'énoncé n'a pas de sens, et l'hypothèse $\theta \in/ 2\pi\mathbb{Z}$ n'aurait aucune raison d'être), et la mention explicite
que la somme est finie. Le piège de rédaction consiste à partir du membre de gauche et à « faire
apparaître » l'intégrale : il est bien plus sûr de partir du membre de droite, qui est le plus contraint.
Ne pas oublier $\int_{0}^{1} t^{k-1}dt = 1/k$ : c'est là que naît le $1/k$ de l'énoncé.

**Question 2**

**Stratégie.** L'écart entre la somme partielle de la question 1 et l'intégrale limite est
$-\int_{0}^{1} e^{i\theta}(e^{i\theta}t)^{n}/(1 - e^{i\theta}t)dt$. Il suffit de minorer $\vert1 - e^{i\theta}t\vert$ par une constante strictement positive
indépendante de $t$ pour majorer cet écart par $O(1/n)$. Cette minoration se lit géométriquement :
$\vert1 - e^{i\theta}t\vert$ est la distance de $1$ à un point du segment $[0,e^{i\theta}]$.

**Rédaction. Minoration du dénominateur.** Soit $\theta \in \mathbb{R} \backslash 2\pi\mathbb{Z}$ et $u \in [0;1]$. On a

$i\theta 2 2 2 2$
$\vert1 - e u\vert = 1 - 2ucos\theta + u = (u - cos\theta) + sin \theta.$

— Si $sin\theta /= 0$, on en déduit $\vert1 - e^{i\theta}u\vert \geq \vert sin\theta\vert$.
— Si $sin\theta = 0$ avec $\theta \in/ 2\pi\mathbb{Z}$, alors $\theta \equiv \pi [2\pi]$, donc $cos\theta = -1$ et $\vert1 - e^{i\theta}u\vert = \vert1 + u\vert \geq 1$.

Dans les deux cas, en posant $c_{\theta} = min(1,\vert sin\theta\vert) > 0$ :

$\forall u \in [0;1], \vert1 - e^{i\theta}u\vert \geq c_{\theta}.$ ( $\star$)

$Im$

$e^{i\theta}$

$te^{i\theta}$
$\vert sin\theta\vert$

$\theta \vert1 - te^{i\theta}\vert$
$Re$
$1$

**Figure 1** – Le point $te^{i\theta}$ décrit le segment $[0,e^{i\theta}]$ lorsque $t$ parcourt $[0;1]$; la distance de $1$ à ce
segment vaut $\vert sin\theta\vert$ dès que $cos\theta \geq 0$, et au moins $1$ sinon. D'où la minoration $(\star)$.

**Convergence.** La fonction $t \mapsto e^{i\theta}/(1-e^{i\theta}t)$ est continue sur $[0;1]$ d'après $(\star)$, donc son intégrale
$I(\theta) = \int_{0}^{1} e^{i\theta}/(1 - e^{i\theta}t)dt$ est bien définie. Par la question 1, pour tout $n \geq 1$,

$n$
$\sum_{k=1}^{n} \frac{e^{ik\theta}}{k} - I(\theta) = -\int_{0}^{1} e^{i\theta} \frac{\bigl(e^{i\theta}t\bigr)}{1 - e^{i\theta}t} dt,$

d'où, par l'inégalité triangulaire pour les intégrales et $(\star)$ :

$\vert\sum_{k=1}^{n} \frac{e^{ik\theta}}{k} - I(\theta)\vert \leq \int_{0}^{1} \frac{t^{n}}{c_{\theta}} dt = \frac{1}{c_{\theta} (n + 1)} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0.$ ( $\star\star$)

La suite des sommes partielles converge : la série $\sum_{k\geq1} e^{ik\theta}/k$ converge et

$\sum_{k=1}^{+\infty} \frac{e^{ik\theta}}{k} = \int_{0}^{1} \frac{e^{i\theta}}{1 - e^{i\theta}t} dt.$

$\square$

**Commentaire du correcteur.** C'est ici que se joue la question 5, et rien dans l'énoncé ne le
signale : la majoration $(\star\star)$ est uniforme en $\theta$ sur tout segment de $]0;\pi[$, puisque $c_{\theta}$ y est minoré
par une constante. Il faut donc encadrer cette majoration et y revenir. Deux erreurs prévisibles :
croire que la série converge parce que $e^{ik\theta}/k \rightarrow 0$ (grossièrement faux comme argument), et minorer
$\vert1 - e^{i\theta}t\vert$ par $1 - t$ (majoration inutilisable, car nulle en $t = 1$). La forme $(u - cos\theta)^{2} + sin^{2} \theta$ est le
bon réflexe; l'oubli du cas $sin\theta = 0$ coûte le traitement du cas dégénéré.

**Question 3**

**Stratégie.** On prend la partie imaginaire de la question 2. Le calcul de $Im\bigl(e^{i\theta}/(1 - e^{i\theta}t)\bigr)$ se fait
en multipliant par le conjugué du dénominateur; l'indication fournit alors une primitive explicite,
qu'il suffit de vérifier par dérivation.

**Rédaction.** Soit $\theta \in]0;\pi[$.
Passage aux parties imaginaires. La série $\sum_{k\geq1} e^{ik\theta}/k$ converge (question 2) donc, ses sommes
partielles convergeant dans $\mathbb{C}$, leurs parties imaginaires convergent vers la partie imaginaire de la
limite. Comme $Im\bigl(e^{ik\theta}/k\bigr) = sin(k\theta)/k$, la série $\sum_{k\geq1} sin(k\theta)/k$ converge et

$\sum_{k=1}^{+\infty} \frac{sin(k\theta)}{k} = Im \int_{0}^{1} \frac{e^{i\theta}}{1 - e^{i\theta}t} dt = \int_{0}^{1} Im \frac{e^{i\theta}}{1 - e^{i\theta}t} dt,$
$\bigl( \bigr) \bigl( \bigr)$

la dernière égalité venant de la définition de l'intégrale d'une fonction à valeurs complexes.
Calcul de la partie imaginaire. Pour $t \in [0;1]$,

$\frac{e^{i\theta}}{1 - e^{i\theta}t} = \frac{e^{i\theta} \bigl(1 - e^{-i\theta}t\bigr)}{i\theta 2} = \frac{e^{i\theta} - t}{1 - 2tcos\theta + t^{2}},$ donc $Im \frac{e^{i\theta}}{1 - e^{i\theta}t} = \frac{sin\theta}{1 - 2tcos\theta + t^{2}}.$
$\bigl( \bigr)$
$\vert1 - e t\vert$

La fonction $u_{\theta}$. Pour $t \in [0;1]$, on a $1 - tcos\theta > 0$ : si $cos\theta \leq 0$ alors $1 - tcos\theta \geq 1$, et si
$cos\theta \in]0;1[$ alors $1-tcos\theta \geq 1-cos\theta > 0$. Donc $u_{\theta}$ est bien définie et de classe $\mathcal{C}^{1}$ sur $[0;1]$ comme
composée. En posant $f(t) = \frac{tsin\theta}{1 - tcos\theta}$, on obtient

$f^{\prime}(t) = \frac{sin\theta(1 - tcos\theta) + tsin\theta cos\theta}{(1 - tcos\theta)^{2}} = \frac{sin\theta}{(1 - tcos\theta)^{2}},$

puis, avec $Arctan^{\prime} = 1/(1 + X^{2})$ :

$u_{\theta}^{\prime}(t) = \frac{f^{\prime}(t)}{1 + f(t)^{2}} = \frac{sin\theta}{(1 - tcos\theta)^{2} + t^{2} sin^{2} \theta} = \frac{sin\theta}{1 - 2tcos\theta + t^{2}}.$

On a donc bien $\sum_{k=1}^{+\infty} \frac{sin(k\theta)}{k} = \int_{0}^{1} u_{\theta}^{\prime}(t)dt$.

**Conclusion.** $u_{\theta}$ étant $\mathcal{C}^{1}$ sur $[0;1]$, $\int_{0}^{1} u_{\theta}^{\prime}\left(t)dt = u_{\theta}(1)-u_{\theta}(0) = u_{\theta}(1)$ car $u_{\theta}(0) = Arctan(0) = 0$.
Or, avec les formules de duplication et $sin \theta/2) /= 0$ puisque $\theta/2 \in]0;\pi/2[$ :

$\bigl( \bigr)$
$\frac{sin\theta}{1 - cos\theta} = \frac{2sin(\theta/2)cos(\theta/2)}{2sin^{2}(\theta/2)} = \frac{1}{tan(\theta/2)} = tan \frac{\pi}{2} - \frac{\theta}{2} .$

Comme $\frac{\pi - \theta}{2} \in 0; \frac{\pi}{2} \subset -\frac{\pi}{2}; \frac{\pi}{2}$ , on conclut
$\Bigr] \Bigl[ \Bigr] \Bigl[$

$\sum_{k=1}^{+\infty} \frac{sin(k\theta)}{k} = Arctan tan \frac{\pi - \theta}{2} = \frac{\pi - \theta}{2}.$
$\bigl( \bigr)$

$\square$

**Commentaire du correcteur.** La faute classique est de conclure $Arctan(tanx) = x$ sans vérifier
que $x \in] - \pi/2;\pi/2[$ : ici la vérification est immédiate mais elle doit être écrite, c'est exactement le
genre de détail qui sépare deux copies de même contenu. Deuxième point de vigilance : justifier que
la partie imaginaire d'une série convergente est la série des parties imaginaires (c'est vrai, mais cela
se dit). Enfin, on remarquera que le résultat est faux en $\theta = 0$ (la somme y vaut $0$, pas $\pi/2$) : la
somme $\sum sin(k\theta)/k$ est **discontinue** en $0$. Cette discontinuité est la raison profonde pour laquelle la
question 5 sera délicate.

**Question 4**

**Stratégie.** Convergence normale sur $\mathbb{R}$ : le terme général est majoré en module par $1/n^{2}$, terme
d'une série de Riemann convergente. La convergence normale entraîne la convergence uniforme, et
la continuité de chaque terme donne la continuité de la somme.

**Rédaction.** Posons $s_{n}(t) = \frac{cos(nt)}{n^{2}}$ pour $n \in \mathbb{N}^{\ast}$ et $t \in \mathbb{R}$. Chaque $s_{n}$ est continue sur $\mathbb{R}$ et

$\forall t \in \mathbb{R}, \vert s_{n}(t)\vert \leq \frac{1}{n^{2}},$ donc $\Vert s_{n}\Vert_{\infty,\mathbb{R}} \leq \frac{1}{n^{2}}.$

La série de Riemann $\sum1/n^{2}$ converge ( $\alpha = 2 > 1$), donc la série de fonctions $\sum s_{n}$ **converge**
**normalement sur** $\mathbb{R}$. En particulier elle converge simplement en tout point : $S$ est bien définie sur
$\mathbb{R}$.
La convergence normale entraîne la convergence uniforme sur $\mathbb{R}$; les $s_{n}$ étant continues sur $\mathbb{R}$, le
théorème de continuité de la somme d'une série de fonctions donne : $S$ **est continue sur** $\mathbb{R}$. $\square$

**Remarque.** $S$ est de plus paire et $2\pi$-périodique, chacune de ses termes l'étant. On note dès maintenant $S(0) = \sum_{n\geq1} 1/n^{2} = \zeta(2)$; cette valeur restera formelle jusqu'à la question 14, où la partie
2 la calcule.

**Commentaire du correcteur.** Question de cours : deux lignes suffisent, à condition de nommer
la convergence **normale** (et non « uniforme » directement, qu'il faudrait alors prouver) et d'invoquer
le théorème de continuité par son nom. Le piège d'inattention : écrire $\vert cos(nt)/n^{2}\vert \leq 1/n^{2}$ **sans**
préciser « pour tout $t \in \mathbb{R}$ », ce qui vide la majoration de son sens (c'est l'uniformité en $t$ qui fait la
convergence normale).

**Question 5**

**Stratégie.** On veut intégrer la relation de la question 3 entre $0$ et $\theta$. Mais $\sum sin(nt)/n$ ne converge
pas uniformément sur $[0;\theta]$ : sa somme est discontinue en $0$ alors que les sommes partielles sont
continues. L'outil qui donnerait la convergence uniforme sur les segments de $]0;\pi[$ est la transformation d'Abel — explicitement hors programme en PSI. On la remplace par la majoration $(\star\star)$
de la question 2, qui est déjà uniforme sur tout segment de $]0;\pi[$ : on intègre sur $[a;\theta]$ avec $a > 0$,
puis on fait $a \rightarrow 0^{+}$ en utilisant la continuité de $S$ en $0$ (question 4).

**Rédaction.** Le cas $\theta = 0$ est immédiat (les deux membres valent $S(0)$). Soit donc $\theta \in]0;\pi[$ et
$a \in]0;\theta[$.

Étape 1 : convergence uniforme sur $[a;\theta]$. La fonction $sin$ est continue et strictement positive
sur $[a;\theta] \subset]0;\pi[$; concave sur $[0;\pi]$, elle y atteint son minimum sur un segment en l'une des deux
bornes, donc
$m := min sint = min(sina,sin\theta) > 0.$
$t\in[a;\theta]$
Ainsi $c_{t} = min(1,sint) \geq c := min(1,m) > 0$ pour tout $t \in [a;\theta]$. La majoration $(\star\star)$ de la question
2 donne alors, pour tout $n \geq 1$ et tout $t \in [a;\theta]$ :
$\vert\sum_{k=1}^{n} \frac{e^{ikt}}{k} - I(t)\vert \leq \frac{1}{c(n + 1)}.$

Comme $\vert Im(z)\vert \leq \vert z\vert$ et comme $Im(I(t)) = \frac{\pi - t}{2}$ par la question 3,

$\forall t \in [a;\theta], \vert\sum_{k=1}^{n} \frac{sin(kt)}{k} - \frac{\pi - t}{2}\vert \leq \frac{1}{c(n + 1)} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0,$

le majorant étant indépendant de $t$ : la série de fonctions continues $\sum_{k\geq1} sin(kt)/k$ **converge uni-**formément sur $[a;\theta]$, de somme $t \mapsto (\pi - t)/2$.

Étape 2 : intégration terme à terme sur le segment $[a;\theta]$. Le théorème d'intégration terme à terme
d'une série de fonctions continues uniformément convergente sur un segment s'applique :
$\sum_{n=1 a}^{+\infty}\int^{\theta} \frac{sin(nt)}{n} dt = \int_{a}^{\theta} \frac{\pi - t}{2} dt.$

$\bigl[ \bigr]^{\theta} 2$
Or $\int_{a}^{\theta} \frac{sin(nt)}{n} dt = -\frac{cos(nt)}{n^{2}} = \frac{cos(na) - cos(n\theta)}{n^{2}}$, et les deux séries $\sum cos(na)/n$ et

$2 a$
$\sum cos(n\theta)/n$ convergent (question 4), donc

$\sum_{n=1}^{+\infty} \frac{cos(na) - cos(n\theta)}{n^{2}} = S(a) - S(\theta).$

$\bigl[ \bigr]^{\theta} \bigl( \bigr) \bigl( \bigr)$
Par ailleurs $\int_{a}^{\theta} \frac{\pi - t}{2} dt = \frac{\pi t}{2} - \frac{t^{2}}{4} = \frac{\pi\theta}{2} - \frac{\theta^{2}}{4} - \frac{\pi a}{2} - \frac{a^{2}}{4}$ . D'où

$a$
$S(a) - S(\theta) = \frac{\pi\theta}{2} - \frac{\theta^{2}}{4} - \frac{\pi a}{2} + \frac{a^{2}}{4}.$

Étape 3 : passage à la limite $a \rightarrow 0^{+}$. $S$ est continue sur $\mathbb{R}$ (question 4), donc $S(a) \rightarrow S(0)$, et le
membre de droite tend vers $\frac{\pi\theta}{2} - \frac{\theta^{2}}{4}$. Ainsi $S(0) - S(\theta) = \frac{\pi\theta}{2} - \frac{\theta^{2}}{4}$, c'est-à-dire

$\forall\theta \in [0;\pi[, S(\theta) = \frac{\theta^{2}}{4} - \frac{\pi\theta}{2} + S(0).$

$\square$

**Remarque.** Les deux membres étant continus sur $\mathbb{R}$, l'égalité s'étend par continuité à $\theta = \pi$ :
$S(\pi) = \pi^{2}/4 - \pi^{2}/2 + S(0)$. Cette extension servira à la question 8.

$S(t)$

$\pi^{2}/6$

$\frac{t}{-2\pi -\pi \pi 2\pi 3\pi}$

$-\pi^{2}/12$

**Figure 2** – La fonction $S$ : sur $[0;2\pi]$ c'est l'arc de parabole $t \mapsto t^{2}/4 - \pi t/2 + \zeta(2)$, prolongé par
$2\pi$-périodicité (en pointillés). $S$ est continue et paire, avec des points anguleux en $2k\pi$ — signature
de la discontinuité de la série dérivée $\sum sin(nt)/n$.

**Commentaire du correcteur.** C'est la question qui départage. La rédaction spontanée consiste
à écrire « par convergence uniforme, on intègre terme à terme sur $[0;\theta]$ » : c'est faux, et cela se voit
immédiatement puisque la somme $\sum sin(nt)/n$ vaut $0$ en $t = 0$ et $\pi/2$ en $0^{+}$ — une limite uniforme
de fonctions continues serait continue. Le candidat qui détecte la difficulté et qui la contourne par
le segment $[a;\theta]$ puis $a \rightarrow 0^{+}$ fait la différence; celui qui invoque la transformation d'Abel utilise un
outil hors programme (le programme PSI 2021 la déclare explicitement hors programme) et doit alors
la démontrer, ce qui est long. La voie proposée ici ne coûte rien de plus que de relire la majoration
de la question 2. Vigilance annexe : ne pas oublier de traiter séparément $\theta = 0$, et ne pas confondre
$\int_{a}^{\theta} sin(nt)/ndt$ avec $\int_{a}^{\theta} sin(nt)dt$.

**Question 6**

**Stratégie.** Théorème de dérivation terme à terme, appliqué deux fois : on majore $\Vert u_{n}^{\prime}\Vert_{\infty}$ et $\Vert u_{n}^{\prime\prime}\Vert_{\infty}$
par des termes de séries convergentes, d'où la convergence normale donc uniforme sur $\mathbb{R}$. La relation
différentielle se lit ensuite sur les séries, en réduisant au même dénominateur.

**Rédaction.** Fixons $x \in \mathbb{R}$ et posons pour $n \in \mathbb{N}^{\ast}$ et $t \in \mathbb{R}$ :

$u_{n}(t) = \frac{cos(nt)}{n^{2}(n^{2} + x^{2})}, u_{n}^{\prime}(t) = \frac{-nsin(nt)}{n^{2}(n^{2} + x^{2})} = \frac{-sin(nt)}{n(n^{2} + x^{2})}, u_{n}^{\prime\prime}(t) = \frac{-cos(nt)}{n^{2} + x^{2}}.$

Chaque $u_{n}$ est de classe $\mathcal{C}^{2}$ (même $\mathcal{C}^{\infty}$) sur $\mathbb{R}$ et, pour tout $t \in \mathbb{R}$, comme $n^{2} + x^{2} \geq n^{2}$ :

$\vert u_{n}(t)\vert \leq \frac{1}{n^{4}}, \vert u_{n}^{\prime}(t)\vert \leq \frac{1}{n^{3}}, \vert u_{n}^{\prime\prime}(t)\vert \leq \frac{1}{n^{2}}.$

Les trois séries de Riemann $\sum1/n^{4}$, $\sum1/n^{3}$ et $\sum1/n^{2}$ convergent, donc les séries $\sum u_{n}$, $\sum u_{n}^{\prime}$ et
$\sum u_{n}^{\prime\prime}$ convergent **normalement, donc uniformément, sur** $\mathbb{R}$. Le théorème de dérivation terme
à terme (extension à la classe $\mathcal{C}^{k}$, ici $k = 2$) s'applique : $g_{x}$ est de classe $\mathcal{C}^{2}$ sur $\mathbb{R}$, avec

$g_{x}^{\prime}(t) = -\sum_{n=1}^{+\infty} \frac{sin(nt)}{n(n^{2} + x^{2})}, g_{x}^{\prime\prime}(t) = -\sum_{n=1}^{+\infty} \frac{cos(nt)}{n^{2} + x^{2}}.$

Enfin, les deux séries ci-dessous convergeant absolument, on peut les soustraire terme à terme :

$g_{x}(t)-x g_{x}(t) = -\sum_{n=1}^{+\infty}cos(nt) \frac{1}{n^{2} + x^{2}} + \frac{x^{2}}{n^{2}(n^{2} + x^{2})} = -\sum_{n=1}^{+\infty}cos(nt) \frac{n^{2} + x^{2}}{n^{2}(n^{2} + x^{2})} = -\sum_{n=1}^{+\infty} \frac{cos(nt)}{n^{2}},$
$\prime_{\prime} 2 \bigl( \bigr)$

soit
$\forall t \in \mathbb{R}, g_{x}^{\prime\prime}(t) - x^{2}g_{x}(t) = -S(t).$

$\square$

**Commentaire du correcteur.** Question technique sans piège conceptuel, mais où les hypothèses
doivent être vérifiées dans l'ordre du théorème : convergence simple (ou normale) de $\sum_{\prime\prime}u_{n}$, puis
convergence uniforme de $\sum u_{n}^{\prime}$ et de $\sum u_{n}^{\prime\prime}$. Une copie qui n'écrit que la majoration de $u_{n}$ perd le
bénéfice du théorème. Point de vigilance de calcul : $u_{n}^{\prime\prime}(t) = -cos(nt)/(n^{2} +x^{2})$ — le $n^{2}$ du dénominateur disparaît, c'est précisément ce qui fait apparaître $-S$ après réduction au même dénominateur.
Noter enfin que le résultat est valable pour tout $x$ réel, $x = 0$ compris (où il redonne $g_{0}^{\prime\prime} = -S$).

**Question 7**

**Stratégie.** Identification des coefficients : on injecte $P(t) = at^{2} + bt + c$ dans $(E_{x})$ et on identifie
les coefficients des polynômes obtenus, ce qui est licite car un polynôme est nul si et seulement si
tous ses coefficients le sont.

**Rédaction.** Soit $x \in \mathbb{R}^{\ast}$ fixé et $P(t) = at^{2} + bt + c$ avec $(a,b,c) \in \mathbb{R}^{3}$. Alors $P^{\prime\prime}(t) = 2a$ et

$P^{\prime\prime}(t) - x^{2}P(t) = -ax^{2}t^{2} - bx^{2}t + \bigl(2a - cx^{2}\bigr).$

$P$ est solution de $(E_{x})$ si et seulement si ce polynôme est égal à $-\frac{t^{2}}{4} + \frac{\pi t}{2} - S(0)$ pour tout $t$, donc,

par identification des coefficients (deux fonctions polynomiales égales sur $\mathbb{R}$ ont mêmes coefficients) :

$\right\}\left\{-ax = -\frac{1}{4} \right\}\left\{a = \frac{1}{4x^{2}}$
$\left\{ 2 \left\{$

$-bx^{2} = \frac{\pi}{2} \Leftarrow\Rightarrow b = -\frac{\pi}{2x^{2}}$

$\right\}\left\{2a - cx^{2} = -S(0) \right\}\left\{c = \frac{2a + S(0)}{x^{2}} = \frac{1}{2x^{4}} + \frac{S(0)}{x^{2}}$

(les divisions par $x^{2}$ sont légitimes puisque $x /= 0$). D'où l'unique solution polynomiale de degré $2$ :

$P(t) = \frac{t^{2}}{4x^{2}} - \frac{\pi t}{2x^{2}} + \frac{1}{2x^{4}} + \frac{S(0)}{x^{2}}.$

$\square$

**Commentaire du correcteur.** Question de calcul, à ne pas rater : c'est la brique de la question
8. On retiendra seulement, pour la suite, $P^{\prime}(t) = \frac{t - \pi}{2x^{2}}$ et $P^{\prime\prime}(t) = \frac{1}{2x^{2}}$ — le terme constant $c$, seul à

contenir $S(0)$, ne servira jamais. Erreur prévisible : oublier le signe de $-x^{2}P$ et obtenir $a = -1/(4x^{2})$.
Il est prudent de vérifier le résultat en réinjectant.

**Question 8**

**Stratégie.** Les deux dérivées se lisent directement sur la série obtenue en question 6 : $sin(0) =$
$sin(n\pi) = 0$. Pour $g_{x}^{\prime\prime}(0)$, on remarque que sur $[0;\pi]$ la question 5 donne $-S(t) = -t^{2}/4+\pi t/2-S(0)$ :
la question 6 dit alors que $g_{x}$ restreinte à $[0;\pi]$ est solution de $(E_{x})$. On écrit sa forme générale
$P + Ae^{xt} + Be^{-xt}$, et les deux conditions $g_{x}^{\prime}(0) = g_{x}^{\prime}(\pi) = 0$ déterminent $A$ et $B$.

**Rédaction.** Les deux dérivées premières. D'après la question 6, pour tout $x$ réel,

$g_{x}^{\prime}(0) = -\sum_{n=1}^{+\infty} \frac{sin(0)}{n(n^{2} + x^{2})} = 0, g_{x}^{\prime}(\pi) = -\sum_{n=1}^{+\infty} \frac{sin(n\pi)}{n(n^{2} + x^{2})} = 0,$

puisque $sin(n\pi) = 0$ pour tout $n \in \mathbb{Z}$. Donc

$\forall x \in \mathbb{R}, g_{x}^{\prime}(0) = g_{x}^{\prime}(\pi) = 0.$

Résolution sur $[0;\pi]$. Soit maintenant $x \in \mathbb{R}^{\ast}$. D'après la question 5 (et sa remarque, qui étend
l'égalité à $\theta = \pi$ par continuité), pour $t \in [0;\pi]$ : $S(t) = \frac{t^{2}}{4} - \frac{\pi t}{2} + S(0)$. La question 6 donne alors

$\forall t \in [0;\pi], g_{x}^{\prime\prime}(t) - x^{2}g_{x}(t) = -\frac{t^{2}}{4} + \frac{\pi t}{2} - S(0),$

c'est-à-dire que $g_{x}$ est solution sur $[0;\pi]$ de l'équation différentielle $(E_{x})$. L'équation homogène $y^{\prime\prime} -$
$x^{2}y = 0$ a pour équation caractéristique $r^{2}-x^{2} = 0$, de racines réelles distinctes $x$ et $-x$ (car $x /= 0$);
ses solutions sur $[0;\pi]$ sont donc les $t \mapsto Ae^{xt} + Be^{-xt}$, $(A,B) \in \mathbb{R}^{2}$. Comme $P$ (question 7) est une
solution particulière de $(E_{x})$, il existe $(A,B) \in \mathbb{R}^{2}$ tel que

$\forall t \in [0;\pi], g_{x}(t) = P(t) + Ae^{xt} + Be^{-xt}.$

Détermination de $A$ et $B$. En dérivant, $g_{x}^{\prime}(t) = P^{\prime}(t)+Axe^{xt} -Bxe^{-xt}$ avec $P^{\prime}(t) = \frac{t - \pi}{2x^{2}}$, donc

$P^{\prime}(0) = -\frac{\pi}{2x^{2}}$ et $P^{\prime}(\pi) = 0$. Les deux conditions $g_{x}^{\prime}(0) = g_{x}^{\prime}(\pi) = 0$ s'écrivent

$\left\{-\frac{\pi}{2x^{2}} + Ax - Bx = 0 \left\{A - B = \frac{\pi}{2x^{3}}$
$\pi_{x} -_{\pi x} \Leftarrow\Rightarrow 2_{\pi x}$
$\left\{Axe - Bxe = 0 \left\{B = Ae$

(on a divisé par $x /= 0$, puis par $e^{-\pi x} /= 0$). En reportant : $A\bigl(1 - e^{2\pi x}\bigr) = \frac{\pi}{2x^{3}}$, et $1 - e^{2\pi x} /= 0$ car

$x /= 0$, d'où

$A = \frac{\pi}{2x^{3} (1 - e^{2\pi x})}, B = \frac{\pi e^{2\pi x}}{2x^{3} (1 - e^{2\pi x})}, A + B = \frac{\pi \bigl(1 + e^{2\pi x}\bigr)}{2x^{3} (1 - e^{2\pi x})}.$

Calcul de $g_{x}^{\prime\prime}(0)$. On a $g_{x}^{\prime\prime}(t) = P^{\prime\prime}(t) + Ax^{2}e^{xt} + Bx^{2}e^{-xt}$, donc

$g_{x}^{\prime\prime}(0) = P^{\prime\prime}(0) + x^{2}(A + B) = \frac{1}{2x^{2}} + \frac{\pi \bigl(1 + e^{2\pi x}\bigr)}{2x(1 - e^{2\pi x})}.$

En multipliant numérateur et dénominateur de la fraction par $e^{-2\pi x}$ :

$\frac{\pi \bigl(1 + e^{2\pi x}\bigr)}{2x(1 - e^{2\pi x})} = \frac{\pi \bigl(e^{-2\pi x} + 1\bigr)}{2x(e^{-2\pi x} - 1)} = -\frac{\pi}{2x} \times \frac{1 + e^{-2\pi x}}{1 - e^{-2\pi x}}.$

D'où le résultat annoncé :
$g_{x}^{\prime\prime}(0) = -\frac{\pi}{2x} \times \frac{1 + e^{-2\pi x}}{1 - e^{-2\pi x}} + \frac{1}{2x^{2}}.$

$\square$

$g_{x}^{\prime}\left(0\right) = 0$
$g_{x} t$

$\frac{t}{\pi/2 \pi}$

$g_{x}^{\prime}(\pi) = 0$

**Figure 3** – Allure de $g_{x}$ sur $[0;\pi]$ (le terme $n = 1$, en $cost/(1 + x^{2})$, domine la série). Les deux
tangentes horizontales aux extrémités sont les conditions aux limites qui déterminent $A$ et $B$ : c'est
un problème aux limites, pas un problème de Cauchy.

**Commentaire du correcteur.** Question charnière et question difficile. Le pas décisif est d'oser
dire que $g_{x}$, restreinte à $[0;\pi]$, est solution de $(E_{x})$ : hors de $[0;\pi]$ ce n'est plus vrai, car $S$ n'y coïncide
plus avec le polynôme. Les erreurs à redouter : (i) résoudre $y^{\prime\prime} - x^{2}y = 0$ avec des sinus et cosinus
(l'équation caractéristique a des racines réelles $\pm x$, pas imaginaires); (ii) oublier de justifier $x /= 0$
avant de diviser par $x$, $x^{3}$ ou $1 - e^{2\pi x}$ ; (iii) chercher à déterminer $A$ et $B$ par $g_{x}(0)$ et $g_{x}(\pi)$, dont
on ne sait rien, au lieu des dérivées, qui sont nulles. La dernière étape est une simple manipulation
d'exponentielles, mais elle est indispensable : c'est la forme $\bigl(1 + e^{-2\pi x}\bigr)/\bigl(1 - e^{-2\pi x}\bigr)$ qui produira
le $e^{2\pi x} - 1$ de la question 9.

**Question 9**

**Stratégie.** On dispose de deux expressions de $g_{x}^{\prime\prime}(0)$ : celle de la question 6 (la série évaluée en
$t = 0$) et celle de la question 8. On les égale, on multiplie par $2x^{2}$, et on transforme $\frac{1 + e^{-2\pi x}}{1 - e^{-2\pi x}}$ en

$1 + \frac{2}{e^{2\pi x} - 1}$.

**Rédaction.** Soit $x \in \mathbb{R}^{\ast}$. D'après la question 6 avec $t = 0$ : $g_{x}^{\prime\prime}(0) = -\sum_{n=1}^{+\infty} \frac{1}{n^{2} + x^{2}}$ (série conver-

gente car $0 < \frac{1}{n^{2}+x^{2}} \leq \frac{1}{n^{2}}$). La question 8 donne alors

$\sum_{n=1}^{+\infty} \frac{1}{n^{2} + x^{2}} = \frac{\pi}{2x} \times \frac{1 + e^{-2\pi x}}{1 - e^{-2\pi x}} - \frac{1}{2x^{2}},$

puis, en multipliant par $2x^{2} > 0$ :

$\sum_{n=1}^{+\infty} \frac{2x^{2}}{n^{2} + x^{2}} = \pi x \times \frac{1 + e^{-2\pi x}}{1 - e^{-2\pi x}} - 1.$

Or, en multipliant haut et bas par $e^{2\pi x}$ puis en écrivant $e^{2\pi x} + 1 = (e^{2\pi x} - 1) + 2$ :

$\frac{1 + e^{-2\pi x}}{1 - e^{-2\pi x}} = \frac{e^{2\pi x} + 1}{e^{2\pi x} - 1} = 1 + \frac{2}{e^{2\pi x} - 1} ($ licite car $e^{2\pi x} /= 1$ puisque $x /= 0).$

D'où
$\sum_{n=1}^{+\infty} \frac{2x^{2}}{n^{2} + x^{2}} = \pi x + \frac{2\pi x}{e^{2\pi x} - 1} - 1,$

c'est-à-dire
$\forall x \in \mathbb{R}^{\ast}, \frac{2\pi x}{e^{2\pi x} - 1} = 1 - \pi x + \sum_{n=1}^{+\infty} \frac{2x^{2}}{n^{2} + x^{2}}.$

$\square$

**Commentaire du correcteur.** Question courte mais qui n'est accessible qu'à qui a réussi la 8.
Le seul piège est algébrique : la transformation $\frac{1+e^{-2\pi x}}{1-e^{-2\pi x}} = 1 + \frac{2}{e^{2\pi x}-1}$ n'est pas immédiate à voir, et
beaucoup s'arrêteront à la forme avec $e^{-2\pi x}$ sans reconnaître le résultat demandé. On remarquera
pour la suite que le membre de gauche vaut $h(2\pi x)$, où $h$ est la fonction de la partie 2 : c'est le pont
entre les deux premières parties.
## $x$
## Partie 2 : développement en série entière de $x \mapsto$
## $e^{x} - 1$

**Question 10**

**Stratégie.** Somme géométrique finie de raison $q = -x^{2}/n^{2}$, exactement comme en question 1. La
majoration du reste se fait avec $\frac{1}{x^{2}+n^{2}} \leq 1$ (car $n \geq 1$), qui laisse apparaître $\zeta(2N + 2)$.

**Rédaction.** Soient $x \in] - 1;1[$, $N \in \mathbb{N}$ et $n \in \mathbb{N}^{\ast}$. Posons $q = -\frac{x^{2}}{n^{2}}$ ; comme $q \leq 0$, on a $q /= 1$,

donc $N$
$\sum_{k=0}^{k}q = \frac{1 - q^{N+1}}{1 - q}, 1 - q = 1 + \frac{x^{2}}{n^{2}} = \frac{n^{2} + x^{2}}{n^{2}}.$

Par conséquent

$\frac{1}{n^{2}} \sum_{k=0}^{N} \frac{-x^{2}}{n^{2}} = \frac{1}{n^{2}} \cdot \frac{n^{2}}{n^{2} + x^{2}} \bigl(1 - q \bigr) = \frac{1}{x^{2} + n^{2}} - \frac{q^{N+1}}{x^{2} + n^{2}}.$
$\bigl( \bigr)^{k} N_{+1}$

Or $q^{N+1} = (-1)^{N+1}\frac{x^{2N+2}}{n^{2N+2}}$, donc $\frac{q^{N+1}}{x^{2} + n^{2}} = (-1)^{N+1}\frac{1}{x^{2} + n^{2}} \times \frac{x^{2N+2}}{n^{2N+2}} = R_{N,n}(x)$, et l'on obtient

bien
$\frac{1}{x^{2} + n^{2}} = \frac{1}{n^{2}} \sum_{k=0}^{N} \frac{-x^{2}}{n^{2}} + R_{N,n}(x).$
$\Bigl( \bigl( \bigr)k\Bigr)$

**Majoration.** Pour $n \geq 1$, $x^{2} + n^{2} \geq n^{2} \geq 1$, donc $\frac{1}{x^{2} + n^{2}} \leq 1$ et

$\vert R_{N,n}(x)\vert = \frac{1}{x^{2} + n^{2}} \times \frac{\vert x\vert^{2N+2}}{n^{2N+2}} \leq \frac{\vert x\vert^{2N+2}}{n^{2N+2}}.$

La série $\sum_{n\geq1} n^{-(2N+2)}$ converge ( $2N + 2 \geq 2 > 1$) et sa somme vaut $\zeta(2N + 2)$; par comparaison
de séries à termes positifs, $\sum_{n\geq1} \vert R_{N,n}(x)\vert$ converge et

$\sum_{n=1}^{+\infty}\vert R_{N,n}(x)\vert \leq \zeta(2N + 2)\vert x\vert^{2N+2}.$

$\square$

**Commentaire du correcteur.** Question calculatoire sans difficulté, à condition de partir de la
somme géométrique (membre de droite) et non du membre de gauche. La majoration à retenir est la
plus grossière, $\frac{1}{x^{2}+n^{2}} \leq 1$ : c'est elle qui fait apparaître exactement le $\zeta(2N + 2)$ demandé. (Majorer
plutôt $\frac{1}{x^{2}+n^{2}}$ par $\frac{1}{n^{2}}$ donne $\zeta(2N + 4)\vert x\vert^{2N+2}$, majorant plus fin; comme $\zeta(2N + 4) \leq \zeta(2N + 2)$
l'inégalité demandée en découle encore, mais il faut alors le dire, ce qui allonge inutilement.) Il faut
aussi énoncer la convergence de la série des $\vert R_{N,n}(x)\vert$ avant d'écrire sa somme.

**Question 11**

**Stratégie.** On multiplie l'identité de la question 10 par $x^{2}$ et on somme sur $n$ : la partie « somme
géométrique » produit les $\zeta(2j)x^{2j}$ (interversion licite car la somme sur $k$ est finie), et le reste tend
vers $0$ quand $N \rightarrow +\infty$ grâce à $\zeta(2N + 2) \rightarrow 1$ et $\vert x\vert < 1$.

**Rédaction.** Limite de $\zeta$. Pour $s \geq 2$ et $n \geq 2$, on a $\frac{1}{n^{s}} = \frac{1}{n^{2}} \cdot \frac{1}{n^{s-2}} \leq \frac{1}{n^{2}} \cdot \frac{1}{2^{s-2}}$, donc

$0 \leq \zeta(s) - 1 = \sum_{n=2}^{+\infty} \frac{1}{n^{s}} \leq \frac{1}{2^{s-2}} \sum_{n=2}^{+\infty} \frac{1}{n^{2}} = \frac{\zeta(2) - 1}{2^{s-2}} -_{s}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 0.$

Par encadrement, $s_{\rightarrow}lim_{+\infty}\zeta(s) = 1$. En particulier $(\zeta(2N + 2))_{N}$ est convergente donc bornée.

Somme sur $n$. Soit $x \in] - 1;1[$ (le cas $x = 0$ est trivial, les deux membres étant nuls; on peut
donc supposer $x /= 0$, mais ce n'est pas nécessaire ci-dessous). En multipliant l'identité de la question
10 par $x^{2}$ et en posant $j = k + 1$ :

$\frac{x^{2}}{x^{2} + n^{2}} = \sum_{k=0}^{N} \frac{(-1)^{k}x^{2k+2}}{n^{2k+2}} + x^{2}R_{N,n}(x) = \sum_{j=1}^{N+1} \frac{(-1)^{j+1}x^{2j}}{n^{2j}} + x^{2}R_{N,n}(x).$

Sommons sur $n \in \mathbb{N}^{\ast}$ : chacune des $N +1$ séries $\sum_{n} n^{-2j}$ ( $1 \leq j \leq N +1$) converge, de somme $\zeta(2j)$,
et $\sum_{n} \vert R_{N,n}(x)\vert$ converge (question 10); la somme portant sur $j$ étant finie, la linéarité s'applique
et $+_{\infty}$
$\sum_{n=1}^{+\infty} \frac{x^{2}}{x^{2} + n^{2}} = \sum_{j=1}^{N+1}(-1)^{j+1}\zeta(2j)x^{2j} + x\sum_{n=1}^{2}R_{N,n}(x).$

(La série de gauche converge : $0 \leq \frac{x^{2}}{x^{2}+n^{2}} \leq \frac{x^{2}}{n^{2}}$.)

Passage à la limite en $N$. D'après la question 10,

$+\infty$
$\vert x\sum_{n=1}^{2}R_{N,n}(x)\vert \leq x^{2} \zeta(2N + 2)\vert x\vert^{2N+2} -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0,$

car $\zeta(2N + 2)$ est bornée et $\vert x\vert^{2N+2} \rightarrow 0$ puisque $\vert x\vert < 1$. La suite des sommes partielles
$\sum_{j=1}^{N+1}(-1)^{j+1}\zeta(2j)x^{2j}$ converge donc, ce qui signifie que la série $\sum_{k\geq1}(-1)^{k+1}\zeta(2k)x^{2k}$ converge,
et
$\forall x \in] - 1;1[, \sum_{n=1}^{+\infty} \frac{x^{2}}{x^{2} + n^{2}} = \sum_{k=1}^{+\infty}(-1)^{k+1}\zeta(2k)x^{2k}.$

$\square$

**Commentaire du correcteur.** La question demande explicitement de justifier $\zeta(s) \rightarrow 1$ avant
d'en déduire le reste : c'est la seule façon de contrôler $\zeta(2N +2)\vert x\vert^{2N+2}$, et sauter cette étape ampute
la démonstration. Le point de rédaction important est de dire pourquoi l'interversion $\sum_{n} \sum_{k}$ est
licite : ce n'est pas un théorème d'interversion de séries doubles (hors programme sous cette forme),
c'est simplement la linéarité appliquée à une somme finie sur $k$. Une copie qui invoque les familles
sommables sort du programme de PSI (elles y sont réservées au contexte probabiliste).

**Question 12**

**Stratégie.** Le membre de gauche de la question 9 est $h(2\pi x)$. On pose donc $X = 2\pi x$, et on
applique la question 11 à $x = X/(2\pi)$, qui appartient à $] - 1;1[$ exactement lorsque $\vert X\vert < 2\pi$. Les
coefficients du développement se lisent alors directement, et $b_{k}$ s'en déduit par $b_{k} = h^{(k)}(0) = k!a_{k}$.

**Rédaction.** Soit $X \in] - 2\pi;2\pi[$ avec $X /= 0$, et posons $x = \frac{X}{2\pi}$, de sorte que $x \in] - 1;1[\backslash\{0\}$. La

question 9 s'écrit
$\frac{X}{e^{X} - 1} = 1 - \frac{X}{2} + 2\sum_{n=1}^{+\infty} \frac{x^{2}}{n^{2} + x^{2}},$

soit, en appliquant la question 11 (licite car $\vert x\vert < 1$) :

$h(X) = 1 - \frac{X}{2} + 2\sum_{k=1}^{+\infty}(-1)^{k+1}\zeta(2k) \frac{X^{2k}}{(2\pi)^{2k}} = 1 - \frac{X}{2} + \sum_{k=1}^{+\infty}(-1)^{k+1}\frac{\zeta(2k)}{2^{2k-1}\pi^{2k}} X^{2k},$

puisque $\frac{2}{(2\pi)^{2k}} = \frac{2}{2^{2k}\pi^{2k}} = \frac{1}{2^{2k-1}\pi^{2k}}$. Pour $X = 0$, les deux membres valent $1$ (par définition

$h(0) = 1$, et la série vaut $1$). Donc

$\forall X \in] - 2\pi;2\pi[, h(X) = 1 - \frac{1}{2}X + \sum_{k=1}^{+\infty}(-1)^{k+1}\frac{\zeta(2k)}{2^{2k-1}\pi^{2k}} X^{2k}.$

La série entière du second membre converge en tout point de $]-2\pi;2\pi[$, donc son rayon de convergence
est $\geq 2\pi$ : $h$ **est développable en série entière sur** $] - 2\pi;2\pi[$.
Les coefficients $b_{k}$. La somme d'une série entière est de classe $\mathcal{C}^{\infty}$ sur l'intervalle ouvert de
convergence et ses dérivées s'obtiennent par dérivation terme à terme; en particulier, si $h(X) =$
$\sum_{m\geq0} a_{m}X^{m}$ sur $] - 2\pi;2\pi[$, alors $a_{m} = \frac{h^{(m)}(0)}{m!} = \frac{b_{m}}{m!}$, soit $b_{m} = m!a_{m}$. Ici $a_{0} = 1$, $a_{1} = -\frac{1}{2}$,

$a_{2k} = (-1)^{k+1}\frac{\zeta(2k)}{2^{2k-1}\pi^{2k}}$ pour $k \geq 1$ et $a_{2k+1} = 0$ pour $k \geq 1$. D'où

$b_{0} = 1, b_{1} = -\frac{1}{2}, b_{2k} = (-1)^{k+1} \frac{(2k)! \zeta(2k)}{2^{2k-1}\pi^{2k}} (k \geq 1), b_{2k+1} = 0 (k \geq 1).$

$\square$

$y x$
$h(x) = x/(e - 1)$
$1 - \frac{x}{2} + \frac{x^{2}}{12}$

$1$
$\frac{x}{-2\pi -\pi \pi 2\pi}$

**Figure 4** – La fonction $h$ (prolongée par $h(0) = 1$) et le début de son développement en série
entière. Les droites pointillées marquent $\pm2\pi$ : le développement obtenu est valable strictement à
l'intérieur, ce qui traduit $R \geq 2\pi$.

**Commentaire du correcteur.** Le changement de variable $X = 2\pi x$ est la seule idée, et elle est
courte; encore faut-il vérifier que $\vert x\vert < 1 \Leftarrow\Rightarrow \vert X\vert < 2\pi$, ce qui explique enfin d'où sort l'intervalle
$] - 2\pi;2\pi[$ de l'énoncé. Deux pièges de rédaction : traiter à part le point $X = 0$ (la question 9 exige
$x /= 0$, alors que le développement demandé est valable en $0$); et ne pas confondre les coefficients
$a_{m}$ du développement avec les $b_{m} = h^{(m)}(0) = m!a_{m}$ — oublier le $m!$ est une confusion facile sur ce
type de question, et elle se propage jusqu'au calcul de $\zeta\left(2\right)$ en question 14. Noter que la nullité de
$b_{2k+1}$ pour $k \geq 1$ (mais pas de $b_{1}$) traduit la parité de $h X + X/2$.

**Question 13**

**Stratégie.** L'indication donne le produit de deux fonctions développables en série entière valant
$1$. On calcule le produit de Cauchy des deux séries entières, licite car elles convergent absolument
sur un voisinage de $0$, puis on identifie les coefficients par unicité du développement en série entière.

**Rédaction.** Sur $] - 2\pi;2\pi[$, $h(X) = \sum_{k\geq0} \frac{b_{k}}{k!}X^{k}$ (question 12). Par ailleurs, pour tout $X \in \mathbb{R}$,

$e^{X} - 1 = \sum_{p\geq1} \frac{X^{p}}{p!}$, donc en posant $j = p - 1$ :

$\varphi(X) := \sum_{j\geq0} \frac{X^{j}}{(j + 1)!}$ vérifie $\varphi(X) = \frac{e^{X} - 1}{X} (X /= 0), \varphi(0) = 1,$

et cette série entière a un rayon de convergence infini.
Soit $X \in] - 2\pi;2\pi[$. Les deux séries entières convergent absolument en $X$ (on est à l'intérieur
des intervalles ouverts de convergence), donc leur produit de Cauchy converge et sa somme est le
produit des sommes :

$h(X)\varphi(X) = \sum_{n=0}^{+\infty}c_{n}X^{n},$ avec $c_{n} = \sum_{k=0}^{n} \frac{b_{k}}{k!} \cdot \frac{1}{(n - k + 1)!} = \sum_{k=0}^{n} \frac{b_{k}}{k!(n + 1 - k)!}.$

Or, pour $X /= 0$, $h(X)\varphi(X) = \frac{X}{e^{X} - 1} \times \frac{e^{X} - 1}{X} = 1$ (l'indication), et pour $X = 0$, $h(0)\varphi(0) = 1$.

Donc $\sum_{n\geq0} c_{n}X^{n} = 1$ pour tout $X \in] - 2\pi;2\pi[$.

La fonction constante $1$ étant elle-même somme de la série entière $1 + 0 \cdot X + 0 \cdot X^{2} + \cdot\cdot\cdot$, et les
coefficients d'un développement en série entière étant uniques (ils valent $f^{(n)}(0)/n!$, la somme d'une
série entière étant $\mathcal{C}^{\infty}$ et dérivable terme à terme), on identifie : $c_{0} = 1$ et $c_{n} = 0$ pour tout $n \geq 1$.
C'est exactement
$\forall n \in \mathbb{N}^{\ast}, \sum_{k=0}^{n} \frac{b_{k}}{k!(n + 1 - k)!} = 0.$

$\square$

**Commentaire du correcteur.** Le produit de Cauchy exige une hypothèse : convergence absolue
des deux séries, qui est acquise à l'intérieur des intervalles ouverts de convergence : il faut l'écrire. Le
second appui de la démonstration est l'unicité des coefficients d'un développement en série entière,
souvent utilisée sans être nommée. Piège d'indices : le second facteur est $\sum X^{j}/(j + 1)!$ et non
$\sum X^{j}/j!$ — une erreur ici décale tout et rend la question 14 incohérente. Enfin, remarquer que la
relation obtenue est exactement la récurrence qui définit les nombres de Bernoulli : le sujet la fait
démontrer, il ne faut donc pas la citer comme connue.

**Question 14**

**Stratégie.** La relation de la question 13 pour $n = 2$ donne $b_{2}$, pour $n = 4$ donne $b_{4}$ (après avoir
vérifié $b_{3} = 0$). On reporte ensuite dans les expressions de $b_{2}$ et $b_{4}$ obtenues en question 12, qui font
intervenir $\zeta(2)$ et $\zeta(4)$.

**Rédaction.** On part de $b_{0} = 1$ et $b_{1} = -\frac{1}{2}$.

Vérification ( $n = 1$). $\frac{b_{0}}{0!2!} + \frac{b_{1}}{1!1!} = \frac{1}{2} - \frac{1}{2} = 0$ : cohérent.

Calcul de $b_{2}$ ( $n = 2$).

$\frac{b_{0}}{0!3!} + \frac{b_{1}}{1!2!} + \frac{b_{2}}{2!1!} = 0 \Leftarrow\Rightarrow \frac{1}{6} - \frac{1}{4} + \frac{b_{2}}{2} = 0 \Leftarrow\Rightarrow \frac{b_{2}}{2} = \frac{1}{4} - \frac{1}{6} = \frac{1}{12} \Leftarrow\Rightarrow b_{2} = \frac{1}{6} .$

Calcul de $b_{4}$ ( $n = 4$). On sait déjà $b_{3} = 0$ (question 12); on peut aussi le retrouver avec $n = 3$ :
$\frac{1}{4!} - \frac{1}{2 \cdot 3!} + \frac{1/6}{2!2!} + \frac{b_{3}}{3!1!} = \frac{1}{24} - \frac{1}{12} + \frac{1}{24} + \frac{b_{3}}{6} = \frac{b_{3}}{6} = 0$, d'où $b_{3} = 0$. Puis, pour $n = 4$ :

$\frac{b_{0}}{0!5!} + \frac{b_{1}}{1!4!} + \frac{b_{2}}{2!3!} + \frac{b_{3}}{3!2!} + \frac{b_{4}}{4!1!} = 0 \Leftarrow\Rightarrow \frac{1}{120} - \frac{1}{48} + \frac{1}{72} + 0 + \frac{b_{4}}{24} = 0.$

Au dénominateur commun $720$ : $\frac{6}{720} - \frac{15}{720} + \frac{10}{720} = \frac{1}{720}$, donc $\frac{b_{4}}{24} = -\frac{1}{720}$ et

$b_{4} = -\frac{24}{720} = -\frac{1}{30} .$

Valeurs de $\zeta(2)$ et $\zeta(4)$. La question 12 donne, pour $k = 1$ :

$b_{2} = (-1)^{2}\frac{2!\zeta(2)}{2^{1}\pi^{2}} = \frac{\zeta(2)}{\pi^{2}} =\Rightarrow \zeta(2) = \pi^{2}b_{2} = \frac{\pi^{2}}{6}$

et, pour $k = 2$ :

$3 4$
$b_{4} = (-1) \frac{4!\zeta(4)}{2^{3}\pi^{4}} = -\frac{24\zeta(4)}{8\pi^{4}} = -\frac{3\zeta(4)}{\pi^{4}} =\Rightarrow \zeta(4) = -\frac{\pi b_{4}}{3} = \frac{\pi^{4}}{90} .$

$\square$

**Remarque.** On retrouve incidemment $S(0) = \zeta(2) = \pi^{2}/6$, ce qui achève d'expliciter la formule
de la question 5 : $S(\theta) = \frac{\theta^{2}}{4} - \frac{\pi\theta}{2} + \frac{\pi^{2}}{6}$ sur $[0;\pi]$. Les $b_{k}$ sont, au facteur $k!$ près, les nombres de

Bernoulli.

**Commentaire du correcteur.** Question de calcul pur, mais à fort rendement symbolique : $\zeta(2) =$
$\pi^{2}/6$ et $\zeta(4) = \pi^{4}/90$ sont les résultats « visibles » du problème, et une erreur d'arithmétique
de fractions y est particulièrement coûteuse. Deux recommandations : poser systématiquement le
dénominateur commun (ici $720$) plutôt que de sommer des décimaux, et vérifier le résultat sur le
cas $n = 1$, qui doit redonner $0$ — c'est un test gratuit de la formule de la question 13. Le piège le
plus probable est l'oubli du facteur $(2k)!$ dans l'expression de $b_{2k}$, qui donnerait $\zeta(2) = \pi^{2}/12$.
## Partie 3 : probabilité qu'un entier de $\left[1;n\right]$ soit sans facteur à la
## puissance $k$

**Question 15**

**Stratégie.** Récurrence sur $r$. Le passage de $r$ à $r+1$ repose sur la partition des parties de $\left[1;r+1\right]$
selon qu'elles contiennent ou non l'indice $r + 1$; c'est la relation de Pascal sous forme ensembliste.

**Rédaction.** Pour $r \in \mathbb{N}^{\ast}$, $m \in \left[1;r\right]$ et $(x_{1},...,x_{r}) \in \mathbb{R}^{r}$, notons

$\Sigma_{m}^{(r)} = \sum_{1\leq i1<\cdot\cdot\cdot<im\leq r} x_{i1}x_{i2} \cdot\cdot\cdot x_{im},$ avec les conventions $\Sigma_{0}^{(r)} = 1, \Sigma_{m}^{(r)} = 0$ si $m > r.$

Montrons par récurrence sur $r \geq 1$ la propriété $\mathcal{P}(r)$ : « pour tout $(x_{1},...,x_{r}) \in \mathbb{R}^{r}$, $\prod_{i=1}^{r}(1+x_{i}) =$
$(r)$
$1 + \sum_{m=1}^{r} \Sigma m$ ».

$(1)$
Initialisation. Pour $r = 1$ : $\prod_{i=1}^{1}(1 + x_{i}) = 1 + x_{1} = 1 + \Sigma_{1}$ . Vrai.

Hérédité. Supposons $\mathcal{P}(r)$ et soit $(x_{1},...,x_{r+1}) \in \mathbb{R}^{r+1}$. Alors

$\Bigl( r \Bigr) r \Bigl( r \Bigr)$
$\prod_{i=1}^{r+1}(1 + x_{i}) = 1 + \sum_{m=1}^{(r)}\Sigma_{m} (1 + x_{r+1}) = 1 + \sum_{m=1}^{(r)}\Sigma_{m} + x_{r+1} 1 + \sum_{m=1}^{(r)}\Sigma_{m} .$

Par ailleurs, en partitionnant les $m$-uplets $1 \leq i_{1} < \cdot\cdot\cdot < i_{m} \leq r+1$ selon que $i_{m} = r+1$ ou $i_{m} \leq r$,
on obtient pour $1 \leq m \leq r + 1$ :

$(r+1) (r) (r)$
$\Sigma_{m} = \Sigma_{m} + x_{r+1} \Sigma_{m-1}.$

Donc

$r+1 r+1 r+1 r \Bigl( r \Bigr)$
$1 + \sum_{m=1}^{(r+1)}\Sigma_{m} = 1 + \sum_{m=1}^{(r)}\Sigma_{m} + x_{r+1} \sum_{m-1}^{(r)}\Sigma = 1 + \sum_{m=1}^{(r)}\Sigma_{m} + x_{r+1} 1 + \sum_{m=1}^{(r)}\Sigma_{m} ,$

$m=1$

$(r) (r) (r) (r)$
en utilisant $\Sigma_{r+1} = 0$ et $\sum_{m=1}^{r+1} \Sigma_{m-1} = \Sigma_{0} +\sum_{m=1}^{r} \Sigma m$ . Les deux expressions coïncident : $\mathcal{P}(r+1)$
est vraie.
Par récurrence,

$\left( \right)$
$\forall r \in \mathbb{N}^{\ast}, \forall(x_{1},...,x_{r}) \in \mathbb{R}^{r}, \prod_{i=1}^{r}(1 + x_{i}) = 1 + \sum_{m=1}^{r}\left(\sum_{1\leq i1<\cdot\cdot\cdot<im\leq r} x_{i1} \cdot\cdot\cdot x_{im}\right).$

$\square$

**Remarque** (coquille bénigne de l'énoncé)**.** L'énoncé décrit la somme comme portant sur les « $m$uplets $(x_{i1},...,x_{im})$ de $\mathbb{R}^{m}$ » vérifiant $1 \leq i_{1} < \cdot\cdot\cdot < i_{m} \leq r$ : ce sont bien sûr les $m$-uplets d'indices
$(i_{1},...,i_{m})$ qui sont soumis à cette condition. L'abus est sans conséquence.

**Commentaire du correcteur.** Une preuve par récurrence rédigée proprement est ici plus sûre
qu'un argument de « développement du produit », souvent expédié en une ligne agitée. Le point
$(r+1) (r) (r) (r)$
technique est la relation $\Sigma m = \Sigma m + x_{r+1}\Sigma_{m-1}$ et la gestion des conventions $\Sigma_{0} = 1$, $\Sigma_{r+1} = 0$ :
sans elles, les bornes de somme se désalignent et la copie s'embrouille. On peut aussi, et c'est accepté,
dire que développer le produit revient à choisir dans chaque facteur $1$ ou $x_{i}$, ce qui indexe les termes
par les parties de $\left[1;r\right]$ — à condition de le dire précisément.

**Question 16**

**Stratégie.** Ce sont des égalités de fonctions sur $\Omega$ : on les démontre en évaluant en un point $\omega$
quelconque et en distinguant les cas.

**Rédaction.** Premier point. Soit $\omega \in \Omega$.
— Si $\omega \in A$, alors $\omega \in/ \bar{A}$, donc $1_{\bar{A}}(\omega) = 0 = 1 - 1 = 1 - 1_{A}(\omega)$.
— Si $\omega \in/ A$, alors $\omega \in \bar{A}$, donc $1_{\bar{A}}(\omega) = 1 = 1 - 0 = 1 - 1_{A}(\omega)$.

Dans les deux cas $1_{\bar{A}}(\omega) = 1 - 1_{A}(\omega)$, d'où $1_{\bar{A}} = 1 - 1_{A}$.
Second point. Soit $\omega \in \Omega$. Les $1_{A_{i}}(\omega)$ valent $0$ ou $1$, donc leur produit vaut $1$ si et seulement
si ils valent tous $1$, c'est-à-dire si et seulement si $\omega \in A_{i}$ pour tout $i \in \left[1;m\right]$, c'est-à-dire $\omega \in$

$A_{1} \cap A_{2} \cap \cdot\cdot\cdot \cap A_{m}$ ; sinon l'un des facteurs est nul et le produit vaut $0$. Le produit et $1_{A1\cap\cdot\cdot\cdot\cap Am}$
prennent donc la même valeur en tout $\omega$ :

$1_{\bar{A}} = 1 - 1_{A}$ et $1_{A1}1_{A2} \cdot\cdot\cdot1_{Am} = 1_{A1\cap A2\cap\cdot\cdot\cdot\cap Am}.$

$\square$

**Commentaire du correcteur.** Question la plus élémentaire du sujet : quatre lignes, mais qui
doivent être écrites comme des égalités de fonctions (« pour tout $\omega \in \Omega$ »), et non comme des
manipulations formelles. Une copie qui écrit seulement « c'est évident » ne démontre rien. Point de
vigilance : $A$ et les $A_{i}$ sont des événements (éléments de la tribu $\mathcal{A}$), ce qui garantit que $\bar{A}$ et $\bigcap A_{i}$
en sont aussi; c'est ce qui rendra légitime le calcul de leurs probabilités en question 17.

**Question 17**

**Stratégie.** On passe au complémentaire (loi de De Morgan), on applique la question 15 avec
$x_{i} = -1_{A_{i}}$, puis on prend l'espérance : la formule $P(A) = E(1_{A})$ et la linéarité de l'espérance sur
une somme finie concluent.

**Rédaction.** Soient $A_{1},...,A_{r} \in \mathcal{A}$. Par la loi de De Morgan, $A_{1} \cup \cdot\cdot\cdot \cup A_{r} = \bar{A}_{1} \cap \cdot\cdot\cdot \cap \bar{A}_{r}$, donc,
par la question 16 appliquée deux fois :

$1_{A1\cup\cdot\cdot\cdot\cup Ar} = 1 - 1_{\bar{A}1\cap\cdot\cdot\cdot\cap\bar{A}r} = 1 - \prod_{i=1}^{r}1_{\bar{A}_{i}} = 1 - \prod_{i=1}^{r}(1 - 1_{A_{i}}).$

Appliquons la question 15 avec $x_{i} = -1_{A_{i}}(\omega)$, pour $\omega \in \Omega$ fixé :

$\left( \right) \left( \right)$
$\prod_{i=1}^{r}(1 - 1_{A_{i}}) = 1+\sum_{m=1}^{r}\left(\sum_{1\leq i1<\cdot\cdot\cdot<im\leq r}(-1)^{m} 1_{A_{i1}} \cdot\cdot\cdot1_{A_{im}}\right) = 1+\sum_{m=1}^{r}(-1)^{m} \left(\sum_{1\leq i1<\cdot\cdot\cdot<im\leq r} 1_{A_{i1}\cap\cdot\cdot\cdot\cap A_{im}}\right),$

la dernière égalité par la question 16. Par conséquent

$\left( \right)$
$1_{A1\cup\cdot\cdot\cdot\cup Ar} = \sum_{m=1}^{r}(-1)^{m+1} \left(\sum_{1\leq i1<\cdot\cdot\cdot<im\leq r} 1_{A_{i1}\cap\cdot\cdot\cdot\cap A_{im}}\right).$

Toutes les variables aléatoires en présence sont des indicatrices : elles sont bornées, donc d'espérance
finie. Le nombre de termes étant fini, la linéarité de l'espérance s'applique; avec $E(1_{B}) = P(B)$
pour tout événement $B$, on obtient

$\left( \right)$
$P (A_{1} \cup A_{2} \cup \cdot\cdot\cdot \cup A_{r}) = \sum_{m=1}^{r}(-1)^{m+1} \left(\sum_{1\leq i1<\cdot\cdot\cdot<im\leq r} P (A_{i1} \cap \cdot\cdot\cdot \cap A_{im})\right).$

$\square$

$\Omega$

$A_{1} A_{2}$
$\cap$

$\cap\cap$

$A_{3}$

**Figure 5** – Formule du crible pour $r = 3$ : la somme $P(A_{1}) + P(A_{2}) + P(A_{3})$ compte deux fois
les intersections deux à deux (bleu clair) et trois fois l'intersection triple (bleu foncé). Les signes
alternés $(-1)^{m+1}$ rétablissent exactement le compte.

**Commentaire du correcteur.** La formule du crible (ou de Poincaré) est un résultat classique,
mais l'énoncé demande de la démontrer par les indicatrices : la citer comme résultat de cours
ne répond pas à la question posée. Trois éléments doivent figurer : la loi de De Morgan écrite
explicitement, le choix $x_{i} = -1_{A_{i}}$ dans la question 15 (le signe $-$ est ce qui produit les $(-1)^{m}$), et
la justification de la linéarité de l'espérance — sur une somme finie de variables bornées, aucune
hypothèse de sommabilité n'est requise, ce qu'il faut dire pour montrer qu'on ne l'a pas oubliée.

**Question 18**

**Stratégie.** Traduire $S_{n}(k)$ comme complémentaire d'une réunion, appliquer la question 17, puis
observer que l'intersection des $A_{n}(p_{i}^{k})$ est encore un $A_{n}(\cdot)$ : c'est ici qu'intervient l'arithmétique (les
$p_{i}^{k}$ sont deux à deux premiers entre eux, donc divisibilité simultanée équivaut à divisibilité par le
produit).

**Rédaction.** Le complémentaire. Par définition, $S_{n}(k) = \{m \in \left[1;n\right] : \forall j \in \left[1;r\right], p_{j}^{k} \nmid m\}$, donc
son complémentaire dans $\left[1;n\right]$ est

$S_{n}(k) = \Bigl\{m \in \left[1;n\right] : \exists j \in \left[1;r\right], p_{j}^{k} \vert m\Bigr\} = \bigcup_{i=1}^{r}A_{n}\Bigl(p_{i}^{k}\Bigr).$

Comme $P_{n}$ est une probabilité sur $\left[1;n\right]$,

$q_{n}(k) = P_{n} (S_{n}(k)) = 1 - P_{n} \bigcup_{i=1}^{r}A_{n} p_{i} .$
$\Bigl( \Bigr)$
$\Bigl( k\Bigr)$

**Remarque.** La définition de « sans facteur à la puissance $k$ » porte sur tous les nombres premiers
$p$, alors que $S_{n}(k)$ ne teste que $p_{1},...,p_{r}$. Les deux conditions coïncident bien : si $p$ est premier et
$p^{k} \vert m$ avec $1 \leq m \leq n$, alors $p \vert m$ donc $p \leq m \leq n$, et $p$ est donc l'un des $p_{1},...,p_{r}$. Pour $n = 1$,
on a $r = 0$, la réunion est vide et $q_{1}(k) = 1$, ce qui est correct ( $1$ est sans facteur à la puissance $k$).

Crible. La question 17 appliquée à $A_{i} = A_{n}(p_{i}^{k})$ donne

$q_{n}(k) = 1-\sum_{m=1}^{r}(-1) \sum_{1\leq i1<\cdot\cdot\cdot<im\leq r} P_{n} A_{n} p_{i1} \cap \cdot\cdot\cdot \cap A_{n} p_{im} = 1+\sum_{m=1 1\leq i1<\cdot\cdot\cdot<im\leq r}^{r}\sum (-1) P_{n} \bigcap_{\ell=1}^{m}A_{n} p_{i_{\ell}} .$
$\Bigl( \Bigr)$
$m_{+1} \Bigl( \Bigl( k \Bigr) \Bigl( k \Bigr)\Bigr) m \Bigl( k \Bigr)$

Identification de l'intersection. Soient $i_{1} < \cdot\cdot\cdot < i_{m}$ et $j \in \left[1;n\right]$. Dire que $j \in \bigcap_{\ell} A_{n}(p_{i_{\ell}}^{k})$,
c'est dire que $p_{i_{\ell}}^{k} \vert j$ pour tout $\ell$. Les $p_{i_{\ell}}$ étant des nombres premiers deux à deux distincts, la
décomposition en facteurs premiers de $j$ contient alors $p_{i_{\ell}}$ avec un exposant $\geq k$ pour chaque $\ell$, donc
$j$ est divisible par $p_{i1}^{k}p_{i2}^{k} \cdot\cdot\cdot p_{im}^{k}$ ; la réciproque est immédiate. Ainsi

$\bigcap_{\ell=1}^{m}A_{n} p_{i_{\ell}} = A_{n} p_{i1}p_{i2} \cdot\cdot\cdot p_{im} ,$
$\Bigl( k \Bigr) \Bigl( k k k \Bigr)$

et l'on conclut :

$q_{n}(k) = 1 + \sum_{m=1 1\leq i1<i2<\cdot\cdot\cdot<im\leq r}^{r}\sum (-1) P_{n} A_{n} p_{i1}p_{i2} \cdot\cdot\cdot p_{im} .$
$m \Bigl( \Bigl( k k k \Bigr)\Bigr)$

$\square$

**Commentaire du correcteur.** Question de traduction, où les points se perdent sur les détails
plutôt que sur l'idée. Trois vigilances : (i) justifier que se limiter aux premiers $p_{1},...,p_{r}$ ne change
rien (l'énoncé définit « sans facteur à la puissance $k$ » avec tous les premiers); (ii) justifier l'égalité $\bigcap A_{n}(p_{i_{\ell}}^{k}) = A_{n}(\prod_{i_{\ell}}^{k}p )$, qui est de l'arithmétique et non de l'évidence — l'argument par les
valuations dans la décomposition en facteurs premiers est le plus direct, et reste dans les « rudiments d'arithmétique » de PCSI; (iii) le changement de signe $-(-1)^{m+1} = (-1)^{m}$, source classique
d'erreur.

**Question 19**

**Stratégie.** Deux ingrédients : $CardA_{n}(d) = \lfloor n/d\rfloor$, et le fait que $(i_{1} < \cdot\cdot\cdot < i_{m}) \mapsto p_{i1} \cdot\cdot\cdot p_{im}$
réalise une bijection entre les parties non vides de $\{p_{1},...,p_{r}\}$ et les entiers sans facteur carré dont
tous les facteurs premiers sont $\leq n$, avec $(-1)^{m} = \mu(D)$. Les autres entiers $d$ contribuent pour $0$.

**Rédaction.** Cardinal. Pour $d \in \mathbb{N}^{\ast}$, les multiples de $d$ dans $\left[1;n\right]$ sont $d,2d,...,\lfloor n/d\rfloor d$, donc
$CardA_{n}(d) = \frac{n}{d}$ et, $P_{n}$ étant uniforme,
$\Bigl\lfloor \Bigr\rfloor$

$P_{n} (A_{n}(d)) = \frac{1}{n} \frac{n}{d} .$
$\Bigl\lfloor \Bigr\rfloor$

Réécriture de la question 18. Pour $1 \leq i_{1} < \cdot\cdot\cdot < i_{m} \leq r$, posons $D = p_{i1}p_{i2} \cdot\cdot\cdot p_{im}$ ; alors
$p_{i1}^{k} \cdot\cdot\cdot p_{im}^{k} = D^{k}$ et, $D$ étant produit de $m$ nombres premiers distincts, $\mu(D) = (-1)^{m}$. La question
18 devient donc

$q_{n}(k) = 1 + \frac{1}{n} \sum_{m=1 1\leq i1<\cdot\cdot\cdot<im\leq r}^{r}\sum \mu(p_{i1} \cdot\cdot\cdot p_{im}) \frac{n}{k (p \cdot\cdot\cdot p )} .$
$\Bigl\lfloor \Bigr\rfloor$

$i1 im$

L'application $(i_{1} < \cdot\cdot\cdot < i_{m}) \mapsto p_{i1} \cdot\cdot\cdot p_{im}$ est injective (unicité de la décomposition en facteurs
premiers) et son image est exactement l'ensemble $\mathcal{D}$ des entiers $D > 1$ sans facteur carré dont tous
les facteurs premiers appartiennent à $\{p_{1},...,p_{r}\}$. En outre le terme $D = 1$ (cas $m = 0$) vaut
$\frac{1}{n}\mu(1)\bigl\lfloor n/1^{k}\bigr\rfloor = \frac{1}{n} \times n = 1$ : c'est le $1$ isolé. Donc

$q_{n}(k) = \frac{1}{n} \sum_{D\in\mathcal{D}\cup\{1\}}\mu(D) \frac{n}{D^{k}} .$
$\Bigl\lfloor \Bigr\rfloor$

Extension à tous les entiers. Soit $d \in \mathbb{N}^{\ast}$ n'appartenant pas à $\mathcal{D} \cup \{1\}$.

— Si $d$ possède un facteur carré, alors $\mu(d) = 0$ : le terme est nul.
— Sinon $d$ est sans facteur carré et possède un facteur premier $p \in/ \{p_{1},...,p_{r}\}$, donc $p > n$ (les
premiers $\leq n$ sont exactement $p_{1},...,p_{r}$); alors $d \geq p > n$ et, comme $k \geq 2$, $d^{k} \geq d > n$, donc
$\bigl\lfloor n/d^{k}\bigr\rfloor = 0$ : le terme est nul.

On peut donc ajouter tous ces termes sans rien changer. De plus la « série » obtenue n'a qu'un
nombre fini de termes non nuls (ceux pour lesquels $d^{k} \leq n$, soit $d \leq n^{1/k}$), donc elle converge
trivialement, et
$q_{n}(k) = \frac{1}{n} \sum_{d=1}^{+\infty}\mu(d) \frac{n}{d^{k}} .$
$\Bigl\lfloor \Bigr\rfloor$

$\square$

**Commentaire du correcteur.** La question paraît anodine et concentre pourtant trois justifications indépendantes, toutes nécessaires : le cardinal $\lfloor n/d\rfloor$ (à démontrer, pas à asséner), la bijection
avec les entiers sans facteur carré (c'est elle qui fait apparaître $\mu$), et surtout la disparition des termes
surnuméraires. Il est tentant d'écrire la formule finale sans expliquer pourquoi on peut sommer jusqu'à l'infini : c'est précisément le cœur de la question. Un mot sur le fait que la somme est en réalité
finie évite en outre d'avoir à discuter sa convergence.

**Question 20**

**Stratégie.** La suite $(q_{n}(k))_{n}$ est une suite d'intégrales, comme le suggère l'énoncé : $q_{n}(k) =$
$\int_{1}^{+\infty} f_{n}$. On applique le théorème de convergence dominée. La domination est le point sensible :
la majoration naturelle $\vert f_{n}(t)\vert \leq 1/d^{k}$ doit être convertie en une fonction de $t$ intégrable sur $[1;+\infty[$,
ce que permet l'encadrement $t/2 < d \leq t$.

**Rédaction.** Notons $\ell = \sum_{d=1}^{+\infty} \frac{\mu(d)}{d^{k}}$ ; cette série converge absolument car $\vert\mu(d)/d^{k}\vert \leq 1/d^{k}$ avec

$k \geq 2 > 1$.
Les fonctions $f_{n}$. Pour $n \in \mathbb{N}^{\ast}$, $f_{n}$ est constante sur chaque $[d;d+1[$, donc continue par morceaux
sur tout segment de $\left[1;+\infty[$; elle est nulle dès que $d^{k} > n$, donc nulle sur $[n + 1;+\infty[$ : elle est
intégrable sur $[1;+\infty$ , et

$\int_{1}^{+\infty} f_{n}(t)dt = \sum_{d=1 d}^{+\infty}\int^{d+1} \frac{1}{n}\mu(d) \frac{n}{d^{k}} dt = \frac{1}{n} \sum_{d=1}^{+\infty}\mu(d) \frac{n}{d^{k}} = q_{n}(k),$
$\Bigl\lfloor \Bigr\rfloor \Bigl\lfloor \Bigr\rfloor$

d'après la question 19 (les deux sommes n'ont qu'un nombre fini de termes non nuls).
Convergence simple. Soit $t \in [1;+\infty[$ et $d = \lfloor t\rfloor \in \mathbb{N}^{\ast}$, de sorte que $t \in [d;d + 1[$. L'encadrement
$\frac{n}{d^{k}} - 1 < \frac{n}{d^{k}} \leq \frac{n}{d^{k}}$ donne, après division par $n > 0$,
$\Bigl\lfloor \Bigr\rfloor$

$\frac{1}{d^{k}} - \frac{1}{n} < \frac{1}{n} \frac{n}{d^{k}} \leq \frac{1}{d^{k}},$ donc $f_{n}(t) = \mu(d) \cdot \frac{1}{n} \frac{n}{d^{k}} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{\mu(d)}{d^{k}}.$
$\Bigl\lfloor \Bigr\rfloor \Bigl\lfloor \Bigr\rfloor$

La suite $(f_{n})$ converge donc simplement sur $[1;+\infty[$ vers $f : t \mapsto \frac{\mu(\lfloor t\rfloor)}{\lfloor t\rfloor^{k}}$, qui est constante par

morceaux donc continue par morceaux sur tout segment.
Domination. Soit $t \in [1;+\infty[$ et $d = \lfloor t\rfloor$. Alors $d \leq t < d + 1 \leq 2d$ (car $d \geq 1$), donc $d > \frac{t}{2}$, et

$\vert f_{n}(t)\vert = \vert\mu(d)\vert \cdot \frac{1}{n} \frac{n}{d^{k}} \leq \frac{1}{d^{k}} < \frac{2^{k}}{t^{k}} =: \varphi(t),$
$\Bigl\lfloor \Bigr\rfloor$

où $\varphi$ est continue, positive, indépendante de $n$, et intégrable sur $[1;+\infty[$ puisque $k \geq 2 > 1$ (intégrale
de Riemann convergente en $+\infty$).
**Conclusion.** Le théorème de convergence dominée s'applique : $f$ est intégrable sur $[1;+\infty[$ et
$q_{n}(k) = \int_{1}^{+\infty} f_{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \int_{1}^{+\infty} f.$

Enfin, pour $M \in \mathbb{N}^{\ast}$, $\int_{1}^{M+1} f = \sum_{d=1}^{M} \frac{\mu(d)}{d^{k}}$, et en faisant $M \rightarrow +\infty$ ( $f$ étant intégrable) : $\int_{1}^{+\infty} f = \ell$.

D'où
$(q_{n}(k))_{n\in\mathbb{N}}\ast$ converge et $n_{\rightarrow}lim_{+\infty}q_{n}(k) = \sum_{d=1}^{+\infty} \frac{\mu(d)}{d^{k}}.$

$\square$

$y$

$1$
$f(t) = \mu(\lfloor t\rfloor)/\lfloor t\rfloor^{k}$

$\varphi(t) = 2^{k}/t^{k}$

$1 1 2 3 4 5 6 7 8 t$
$-_{4} -\varphi(t)$

**Figure 6** – Cas $k = 2$ : la fonction en escalier $f$, limite simple des $f_{n}$, et la fonction dominante
$\varphi(t) = 2^{k}/t^{k}$ (tracée à partir de $t = 2$ pour la lisibilité). Les marches nulles correspondent aux $d$
ayant un facteur carré ( $d = 4$, $d = 8$).

**Commentaire du correcteur.** Question difficile, et la seule de la partie 3 où le candidat doit
produire une idée technique : transformer une majoration en $1/d^{k}$ en une majoration en $1/t^{k}$. Écrire
$\vert f_{n}(t)\vert \leq 1/d^{k}$ et s'arrêter là ne domine rien, puisque $d$ dépend de $t$ et que $1/d^{k} \geq 1/t^{k}$ : la majoration
va dans le mauvais sens. L'astuce $d > t/2$ (valable parce que $d \geq 1$) est courte mais indispensable.
Autres points de vigilance : justifier $\int_{1}^{+\infty} f_{n} = q_{n}(k)$ (c'est l'énoncé qui suggère les $f_{n}$, pas qui les
impose), et vérifier la convergence simple avec l'encadrement standard de la partie entière. Enfin, on
peut noter que la difficulté vient de ce que le facteur $\lfloor n/d^{k}\rfloor/n$ n'est pas monotone : sans domination,
aucun passage à la limite n'est licite.
## Partie 4 : calcul de la somme $\sum_{d=1}^{+\infty}$
## $\mu(d)$
## $d^{k}$

**Question 21**

**Stratégie.** L'inclusion $E_{N} \subset F_{N}2$ est immédiate ( $ij \leq N^{2}$). La suite $(S_{N})$ est croissante (termes
positifs) et majorée par le produit des sommes partielles : elle converge. L'identité finale s'obtient
alors par encadrement, l'inclusion double donnant $S_{N} \leq T_{N} \leq S_{N}2$ où $T_{N}$ est le produit des sommes
partielles.

**Rédaction.** Soit $s > 1$ fixé; on a $\vert u_{i}\vert = \frac{\vert\mu(i)\vert}{i^{s}} \leq \frac{1}{i^{s}}$ et $v_{j} = \frac{1}{j^{s}} > 0$, et les séries $\sum\vert u_{i}\vert$ et $\sum v_{j}$

convergent (séries de Riemann, $s > 1$). Notons

$\Bigl( \Bigr)\left( \right)$
$U = \sum_{i=1}^{+\infty} \frac{\vert\mu(i)\vert}{i^{s}}, V = \sum_{j=1}^{+\infty} \frac{1}{j^{s}} = \zeta(s), T_{N} = \sum_{i=1}^{N}\vert u_{i}\vert \left(\sum_{j=1}^{N}v_{j}\right) = \sum_{(i,j)\in E_{N}} \vert u_{i}\vert v_{j}.$

Les inclusions. $F_{N} \subset E_{N}$ par définition de $F_{N}$. Si $(i,j) \in E_{N}$, alors $1 \leq i \leq N \leq N^{2}$ et
$1 \leq j \leq N \leq N^{2}$, donc $(i,j) \in \left[1;N^{2}\right]^{2} = E_{N}2$, et $ij \leq N \times N = N^{2}$ : ainsi $(i,j) \in F_{N}2$. D'où

$F_{N} \subset E_{N} \subset F_{N}2.$

Réindexation. L'application $(m,d) \mapsto (d,m/d)$ est une bijection de $\bigl\{(m,d) \in \mathbb{N}^{\ast2} : m \leq N, d \vert m\bigr\}$
sur $F_{N}$ : elle est bien définie ( $d \leq m \leq N$, $m/d \leq m \leq N$ et $d \times (m/d) = m \leq N$), et sa réciproque
est $(i,j) \mapsto (ij,i)$. Par conséquent

$S_{N} = \sum_{m=1 d\vert m}^{N}\sum\vert u_{d}\vert v_{\frac{m}{d}} = \sum_{(i,j)\in F_{N}} \vert u_{i}\vert v_{j}.$

Convergence de $(S_{N})$. Tous les termes $\vert u_{i}\vert v_{j}$ sont positifs et $F_{N} \subset F_{N+1}$, donc $(S_{N})$ est croissante.
De plus $F_{N} \subset E_{N}$ donne
$\Bigl( \Bigr)\left( \right)$
$S_{N} \leq T_{N} = \sum_{i=1}^{N}\vert u_{i}\vert \left(\sum_{j=1}^{N}v_{j}\right) \leq U V.$

Croissante et majorée, $(S_{N})$ converge; notons $L$ sa limite.
Identité. L'inclusion $E_{N} \subset F_{N}2$ et la positivité des termes donnent $T_{N} \leq S_{N}2$. On a donc
l'encadrement
$S_{N} \leq T_{N} \leq S_{N}2.$

Or $S_{N} \rightarrow L$ et $S_{N}2 \rightarrow L$ (suite extraite d'une suite convergente). Par encadrement, $T_{N} \rightarrow L$. Mais
$T_{N} \rightarrow U V$ par produit de limites. Par unicité de la limite, $L = UV$ , soit

$\left( \right) \Bigl( \Bigr)\left( \right)$
$\sum_{m=1}^{+\infty}\left(\sum_{d\vert m}\vert u_{d}\vert v_{\frac{m}{d}}\right) = \sum_{i=1}^{+\infty} \frac{\vert\mu(i)\vert}{i^{s}} \left(\sum_{j=1}^{+\infty} \frac{1}{j^{s}}\right).$

$\square$

$j$

$N ij = N^{2}$
$E_{N}$

$F_{N}$
$ij = N$
$1$

$1 N N^{2} i$

**Figure 7** – Les inclusions $F_{N} \subset E_{N} \subset F_{N}2$ : $F_{N}$ est la partie du carré $E_{N} = \left[1;N\right]^{2}$ située sous
l'hyperbole $ij = N$ ; le carré tout entier est sous l'hyperbole $ij = N^{2}$, qui passe par son coin supérieur
droit. C'est cet encadrement qui remplace, en PSI, le théorème sur les familles sommables.

**Commentaire du correcteur.** Question conceptuellement importante : elle construit à la main,
pour des termes positifs, ce que le théorème de sommation par paquets donnerait immédiatement
— mais les familles sommables sont, en PSI, réservées au contexte probabiliste. Le pas décisif est la
réindexation $(m,d) \mapsto (d,m/d)$, qu'il faut écrire comme une bijection explicite (avec sa réciproque),
et non par un vague « on reconnaît ». Le second pas est le double encadrement $S_{N} \leq T_{N} \leq S_{N}2$,
qui n'a de sens que grâce à la positivité : c'est pour cela que l'énoncé met des valeurs absolues sur
$u_{d}$ dans la définition de $w_{N}$. Erreur prévisible : croire que $S_{N}2$ ne converge pas parce que l'indice
grandit — c'est une suite extraite, elle a la même limite.

**Question 22**

**Stratégie.** Avec la même réindexation qu'en 21, la différence des deux membres est la somme de
$u_{i}v_{j}$ sur $E_{N} \backslash F_{N}$ ; l'inégalité triangulaire donne alors la majoration voulue. Le passage à la limite
utilise la question 21 : le majorant $T_{N} - S_{N}$ tend vers $0$.

**Rédaction.** L'inégalité. Par la réindexation établie en question 21 (appliquée cette fois sans valeurs
absolues, ce qui est licite puisqu'il s'agit d'une somme finie et d'une bijection) :

$\left( \right) \Bigl( \Bigr)\left( \right)$
$\sum_{m=1}^{N}\left(\sum_{d\vert m}u_{d}v_{\frac{m}{d}}\right) = \sum_{(i,j)\in F_{N}} u_{i}v_{j}, \sum_{i=1}^{N}u_{i} \left(\sum_{j=1}^{N}v_{j}\right) = \sum_{(i,j)\in E_{N}} u_{i}v_{j}.$

Comme $F_{N} \subset E_{N}$, la différence vaut $\sum_{(i,j)\in E_{N}\backslash F_{N}} u_{i}v_{j}$, donc, par inégalité triangulaire et $v_{j} > 0$ :

$\vert \sum_{i=1}^{N}u_{i} \left(\sum_{j=1}^{N}v_{j}\right) - \sum_{m=1}^{N}\left(\sum_{d\vert m}u_{d}v_{\frac{m}{d}}\right)\vert \leq \sum_{(i,j)\in E_{N}\backslash F_{N}} \vert u_{i}\vert v_{j} = \sum_{(i,j)\in E_{N}} \vert u_{i}\vert v_{j} - \sum_{(i,j)\in F_{N}} \vert u_{i}\vert v_{j},$
$\Bigl( \Bigr)\left( \right) \left( \right)$

ce qui est exactement l'inégalité demandée. $\square$

Passage à la limite. Le membre de droite vaut $T_{N} - S_{N}$ avec les notations de la question
21; or $T_{N} \rightarrow UV$ et $S_{N} \rightarrow L = UV$ , donc $T_{N} - S_{N} \rightarrow 0$. Par ailleurs les séries $\sum u_{i}$ et $\sum v_{j}$

$\Bigl( \Bigr)\Bigl( \Bigr) \Bigl( \Bigr)\Bigl( \Bigr)$
convergent absolument, donc $\sum_{i\leq N} u_{i} \sum_{j\leq N} v_{j} \rightarrow \sum_{i\geq1} u_{i} \sum_{j\geq1} v_{j}$ . Par encadrement, la
$\Bigl( \Bigr)$
suite $\sum_{m=1}^{N} \sum_{d\vert m} u_{d}v_{m/d} N$ converge vers cette même limite. Enfin, pour $d \vert m$,

$u_{d} v_{\frac{m}{d}} = \frac{\mu(d)}{d^{s}} \times \frac{1}{(m/d)^{s}} = \frac{\mu(d)}{d^{s}} \times \frac{d^{s}}{m^{s}} = \frac{\mu(d)}{m^{s}},$ donc $\sum_{d\vert m}u_{d}v_{\frac{m}{d}} = \frac{1}{m^{s}} \sum_{d\vert m}\mu(d).$

D'où
$\left( \right) \Bigl( \Bigr)\left( \right)$
$\sum_{m=1}^{+\infty} \frac{1}{m^{s}} \left(\sum_{d\vert m}\mu(d)\right) = \sum_{i=1}^{+\infty} \frac{\mu(i)}{i^{s}} \left(\sum_{j=1}^{+\infty} \frac{1}{j^{s}}\right).$

$\square$

**Commentaire du correcteur.** La question est courte si l'on a compris la 21, illisible sinon : tout
repose sur la même bijection. Le point à ne pas manquer est la simplification $u_{d}v_{m/d} = \mu(d)/m^{s}$, qui
fait disparaître $d$ du dénominateur et prépare la question 23; sans elle, l'énoncé du résultat demandé
reste inaccessible. Deux vigilances : ne pas oublier que le majorant $T_{N} - S_{N}$ tend vers $0$ grâce à la
question 21 (c'est l'unique endroit où elle sert), et ne pas confondre convergence de la série $\sum_{m}(...)$
avec convergence de la suite double.

**Question 23**

**Stratégie.** Les seuls diviseurs $d$ de $m$ contribuant sont ceux sans facteur carré, c'est-à-dire les
produits de facteurs premiers distincts de $m$. On compte alors par le nombre de facteurs premiers
choisis : c'est la formule du binôme appliquée à $(1 - 1)^{r}$ — ou, ce qui revient au même, la question
15 avec tous les $x_{i} = -1$.

**Rédaction.** Cas $m = 1$. Le seul diviseur de $1$ est $1$, et $\mu(1) = 1$ : la somme vaut $1$.
$r$
Cas $m \geq 2$. Écrivons la décomposition en facteurs premiers $m = \prod_{i}^{\alpha}q i$ avec $r \geq 1$, les $q_{i}$

$i=1$
premiers deux à deux distincts et $\alpha_{i} \geq 1$. Soit $d$ un diviseur de $m$ tel que $\mu(d) /= 0$ : $d$ est alors sans
facteur carré, donc $d = \prod_{i\in I} q_{i}$ pour une unique partie $I \subset \left[1;r\right]$ (les facteurs premiers de $d$ divisent
$m$, donc figurent parmi les $q_{i}$, chacun avec exposant $1$); réciproquement, tout tel produit divise $m$
et vérifie $\mu(d) = (-1)^{CardI}$. L'application $I \mapsto \prod_{i\in I} q_{i}$ étant injective (unicité de la décomposition
en facteurs premiers), on peut regrouper selon $CardI = \nu$, et il y a $\bigl(_{\nu}^{r}\bigr)$ parties de cardinal $\nu$ :

$\sum_{d\vert m}\mu(d) = \sum_{I\subset\left[1;r\right]}(-1) = \sum_{\nu=0}^{r} (-1) = (1 - 1) = 0,$
$C_{ardI} \bigl(r\bigr) \nu r$
$\nu$

la dernière égalité par la formule du binôme de Newton, valable car $r \geq 1$. On conclut :

$\Bigl\{$
$\ast 1$ si $m = 1$
$\forall m \in \mathbb{N} , \sum_{d\vert m}\mu(d) =$
$0$ sinon.

$\square$

**Remarque.** On peut aussi invoquer la question 15 avec $x_{1} = \cdot\cdot\cdot = x_{r} = -1$ : elle donne $0 =$
$\prod_{i=1}^{r}(1 - 1) = 1 + \sum_{m=1}^{r} \bigl(_{m}^{r}\bigr)(-1)^{m}$, ce qui est le même calcul.

**Commentaire du correcteur.** Question courte et très rentable, accessible même sans avoir traité
21 et 22. Le seul risque est de sauter l'étape « les diviseurs à $\mu$ non nul sont les produits de $q_{i}$
distincts », qui est le vrai contenu arithmétique : sans elle, le passage de la somme sur les diviseurs à
une somme sur les parties de $\left[1;r\right]$ est injustifié. Attention aussi à ne pas oublier $\nu = 0$ (le diviseur
$d = 1$) dans le binôme, et à traiter à part $m = 1$, où $r = 0$ et où $(1 - 1)^{0} = 1$ — c'est exactement le
cas d'exception de l'énoncé.

**Question 24**

**Stratégie.** Dans l'identité de la question 22, la question 23 annule tous les termes sauf $m = 1$. Le
membre de gauche vaut donc $1$, et il ne reste qu'à diviser par $\zeta(s) /= 0$.

**Rédaction.** Soit $s > 1$. D'après la question 23, pour tout $m \geq 2$ on a $\sum_{d\vert m} \mu(d) = 0$, et pour
$m = 1$ on a $\frac{1}{1^{s}} \sum_{d\vert1} \mu(d) = 1$. Le membre de gauche de l'identité de la question 22 se réduit donc à

son premier terme :
$\left( \right)$
$\sum_{m=1}^{+\infty} \frac{1}{m^{s}} \left(\sum_{d\vert m}\mu(d)\right) = 1.$

La question 22 donne alors
$\sum_{i=1}^{+\infty} \frac{\mu(i)}{i^{s}} \zeta(s) = 1.$
$\Bigl( \Bigr)$

Or $\zeta(s) = \sum_{n\geq1} n^{-s} \geq 1 > 0$ (le terme $n = 1$ vaut $1$ et tous les termes sont positifs), donc on peut
diviser :
$\forall s > 1, \sum_{i=1}^{+\infty} \frac{\mu(i)}{i^{s}} = \frac{1}{\zeta(s)}.$

$\square$

**Commentaire du correcteur.** Trois lignes, à condition de ne pas oublier de justifier $\zeta(s) /= 0$
avant de diviser : c'est le seul point de rigueur, et il est gratuit. On notera que la série $\sum\mu(i)i^{-s}$
converge absolument (majorée par $\sum^{-s}i$ ), donc l'écriture a bien un sens; le dire coûte une demi-ligne
et sécurise la question.

**Question 25**

**Stratégie.** Assemblage final : la question 20 identifie la limite de $(q_{n}\left(k\right))_{n}$ à $\sum_{d\geq1} \mu(d)/d^{k}$, et la
question 24, appliquée à $s = k$ (licite car $k \geq 2 > 1$), l'évalue à $1/\zeta k$ . Les valeurs numériques
viennent de la question 14.

**Rédaction.** Soit $k \geq 2$ un entier. D'après la question 20, la suite $(q_{n}(k))_{n}$ converge et

$n_{\rightarrow}lim_{+\infty}q_{n}(k) = \sum_{d=1}^{+\infty} \frac{\mu(d)}{d^{k}}.$

Comme $k \geq 2 > 1$, la question 24 s'applique avec $s = k$ et donne $\sum_{d\geq1} \mu(d)/d^{k} = 1/\zeta(k)$. Donc

$n_{\rightarrow}lim_{+\infty}q_{n}(k) = \frac{1}{\zeta(k)}.$

En particulier, avec $\zeta(2) = \frac{\pi^{2}}{6}$ et $\zeta(4) = \frac{\pi^{4}}{90}$ (question 14) :

$n_{\rightarrow}lim_{+\infty}q_{n}(2) = \frac{6}{\pi^{2}} \approx 0,6079, n_{\rightarrow}lim_{+\infty}q_{n}(4) = \frac{90}{\pi^{4}} \approx 0,9239.$

$\square$

**Remarque.** Interprétation : un entier tiré au hasard a environ $61\%$ de chances d'être sans facteur
carré ( $k = 2$), et plus de $92\%$ de chances d'être sans facteur à la puissance $4$. Ces probabilités
croissent vers $1$ quand $k \rightarrow +\infty$, puisque $\zeta(k) \rightarrow 1$ (question 11) : plus la puissance exigée est
grande, plus la condition est facile à satisfaire.

$00,,9986134$
$0,924$

$)k 0,832$
$($
$\zeta$
$/$
$1$
$0,608$

$2 3 4 5 6 7 8 9 10$
$k$

**Figure 8** – Limite $1/\zeta(k)$ de la probabilité qu'un entier tiré uniformément dans $\left[1;n\right]$ soit sans
facteur à la puissance $k$. La suite croît rapidement vers $1$; les deux premières valeurs, $6/\pi^{2}$ et $90/\pi^{4}$,
sont celles calculées dans la partie 2.

**Commentaire du correcteur.** Question de conclusion, à ne surtout pas manquer même si les
questions 20 à 24 n'ont pas été traitées : elle ne coûte que trois lignes et rassemble tout le problème.
Deux vigilances : vérifier que $s = k$ est bien $> 1$ avant d'invoquer la question 24 (c'est là que sert
l'hypothèse $k \geq 2$ posée dès le début de la partie 3), et donner les valeurs numériques demandées,
avec $\zeta(2)$ et $\zeta(4)$ explicitement issues de la question 14 – la copie qui écrit « $1/\zeta(2)$ » sans expliciter
$6/\pi^{2}$ ne répond pas à la question posée. Un mot d'interprétation probabiliste, ici, valorise la copie
sans coûter de temps.

**Fin de la copie**
