# Corrigé — Épreuve de Mathématiques

Concours G2E, session 2026 — filière BCPST

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur les attendus usuels de la filière BCPST et sur les pièges
intrinsèques de la question, jamais sur une statistique, une remarque ou un pourcentage de réussite
émanant d'un jury.

**Thème et fil directeur.** L'épreuve se compose de deux problèmes indépendants qui, chacun,
articulent une partie technique et une partie probabiliste, et qui se referment tous les deux sur une
question de synthèse réutilisant explicitement les résultats antérieurs.
Le **problèm** $\surd$ **e** une variation sur un seul nombre : $\pi/4$. La partie A l'obtient par l'analyse,
$\frac{1 est}{1 - x^{2}}$
en calculant $\int_{0}^{1} dx$ à l'aide de deux fonctions auxiliaires $\varphi$ et $\psi$ fournies par l'énoncé — $\varphi$
sert de changement de variable (elle réalise une bijection de $[1,+\infty[$ sur $[0,1[$, ce qui transforme
une intégrale sur un segment en une intégrale impropre convergente), $\psi$ sert de primitive toute faite
pour $2/(t^{2} + 1)^{2}$. La partie B l'obtient par le dénombrement, en comptant les points à coordonnées
entières d'un disque de rayon $n$ : l'encadrement par parties entières, puis une somme de Riemann,
ramènent le comptage à l'intégrale de la partie A et donnent $Card(D_{n}) \sim \pi n^{2}$. La partie C l'obtient
enfin par les probabilités : en tirant un point entier au hasard dans le carré $-n,n^{2}$, la probabilité de
tomber dans le disque vaut $Card(D_{n})/(2n + 1)^{2}$, qui tend vers $\pi/4$ — d'où une convergence en loi
vers une Bernoulli de paramètre $\pi/4$, et une méthode de Monte-Carlo pour $\pi$.
Le **problème 2** est une variation sur une seule équation matricielle : $A^{2} = O$. La partie A
établit les faits structurels (toute valeur propre est nulle; une matrice symétrique de carré nul est
nulle; en taille $2$, $A^{3} = O$ entraîne $A^{2} = O$ ; et $(MN)^{2} = O$ entraîne $(NM)^{2} = O$). La partie B
classe complètement les endomorphismes de $\mathbb{R}^{3}$ de carré nul en exhibant une base dans laquelle la
matrice vaut $E_{13}$ ou $O$. La partie C, apparemment déconnectée, compte des lancers de dé jusqu'au
sixième six; mais la question finale range ces six variables dans une matrice triangulaire supérieure
et demande la probabilité qu'elle soit de carré nul — les parties A et C se rejoignent alors en une
seule ligne.

**Carte stratégique.** Aucun rapport de jury n'étant disponible, l'ordre de traitement conseillé se
déduit de la seule structure interne du sujet :
— **Les deux problèmes sont totalement indépendants** et de longueur comparable. Sur quatre
heures, un découpage $1$ h $45$ / $1$ h $45$ avec $30$ minutes de relecture et de mise au propre est raisonnable. Commencer par le problème 2, plus court en calculs et plus rentable en début d'épreuve,
est une option défendable.
— **Dans le problème 1, la partie A commande tout.** La valeur $I = \pi/4$ obtenue en question 2(c) est réinvestie en 3(b), en 6(b) et en 6(c), et c'est elle qui donne la limite $\pi/4$ de la
partie C. Un candidat qui échoue en 2 doit admettre $I = \pi/4$ (l'énoncé l'annonce d'ailleurs) et
poursuivre : les parties B et C restent intégralement accessibles.
— **La partie B enchaîne trois maillons fragiles** : la décomposition par symétrie (5(a)), le
comptage par tranches verticales (5(b)) et l'encadrement par partie entière (5(c)). Chacun est
admis pour la suite si le précédent échoue; il ne faut donc jamais s'arrêter.
— **La partie C n'exige de la partie B que le résultat final** $Card(D_{n}) \sim \pi n^{2}$. Elle est donc

traitable même si toute la partie B a été sautée, à condition de le dire.
— **Dans le problème 2, la question 2 est le nœud technique** (famille libre de trois vecteurs
dans un espace de dimension $2$). La question 3 en découle en trois lignes et ne coûte presque
rien : ne pas la sacrifier.
— **La partie B du problème 2 est une descente en escalier** : chaque question fournit l'objet
dont la suivante a besoin ( $a$, puis $e$, puis $\varphi$, puis $e^{\prime}$). Toutes les questions se traitent en admettant
les précédentes; la question 6(d) se rédige en trois lignes et rapporte la conclusion du problème.
— **Les questions les plus coûteuses** sont la 2(a) et la 2(b) du problème 1 (rigueur du changement
de variable impropre, intégration par parties avec passage à la limite), la 5(c) du problème 1
(double encadrement à indices décalés) et la 2(c) du problème 2. Les questions 7(a), 8(a) et 8(b)
du problème 2 sont, à l'inverse, les plus rapidement rentables de toute l'épreuve.
— **Piège de présentation** : les deux problèmes ont chacun une numérotation partant de 1.
L'énoncé demande explicitement de « préciser, dans chaque cas, la numérotation de la question posée » : écrire « Problème 2, question 5(b) » et non « 5(b) ».
## Problème 1 — Partie A : calcul d'une intégrale à l'aide de deux
## fonctions intermédiaires

On travaille sur $[1,+\infty[$ avec

$\varphi(t) = \frac{t^{2} - 1}{t^{2} + 1}, \psi(t) = \frac{t}{t^{2} + 1} + arctan(t),$

et l'on cherche $I = \int_{0}^{1} f(x)dx$ où $f(x) =$ .
$\sqrt{1 - x^{2}}$

**Question 1**

**Stratégie.** Deux quotients de fonctions usuelles dont le dénominateur $t^{2}+1$ ne s'annule jamais :
la régularité est immédiate. Le seul travail réel est le calcul des dérivées, et surtout la simplification
de $\psi^{\prime}$, dont la forme compacte $2/(t^{2} + 1)^{2}$ est la clé de toute la partie A.

**Rédaction.**
**(a)** La fonction $t \mapsto t^{2} -1$ et la fonction $t \mapsto t^{2} +1$ sont polynomiales, donc de classe $C^{\infty}$ sur $\mathbb{R}$,
et $t^{2} + 1 \geq 1 > 0$ pour tout $t$ réel : le dénominateur ne s'annule pas. Par quotient, $\varphi$ est de classe
$C^{\infty}$, donc en particulier de classe $C^{1}$, sur $\mathbb{R}$ et a fortiori sur $[1,+\infty[$.
De même $t \mapsto t/(t^{2}+1)$ est $C^{\infty}$ sur $\mathbb{R}$; et $arctan$ est de classe $C^{\infty}$ sur $\mathbb{R}$, de dérivée $t \mapsto 1/(1+t^{2})$.
Par somme, $\psi$ est de classe $C^{\infty}$, donc $C^{1}$, sur $[1,+\infty[$.
Calculons $\varphi^{\prime}$ par la formule du quotient :

$\varphi^{\prime}(t) = \frac{2t(t^{2} + 1) - (t^{2} - 1)2t}{(t^{2} + 1)^{2}} = \frac{2t^{3} + 2t - 2t^{3} + 2t}{(t^{2} + 1)^{2}} = \frac{4t}{(t^{2} + 1)^{2}}.$

Pour $\psi$ :

$\bigl(\frac{t}{t^{2} + 1}\bigr)^{\prime} = \frac{(t^{2} + 1) - t \cdot 2t}{(t^{2} + 1)^{2}} = \frac{1 - t^{2}}{(t^{2} + 1)^{2}}, \bigl(arctant\bigr)^{\prime} = \frac{1}{1 + t^{2}} = \frac{t^{2} + 1}{(t^{2} + 1)^{2}},$

d'où, en mettant sur le dénominateur commun $(t^{2} + 1)^{2}$,

$\psi^{\prime}(t) = \frac{1 - t^{2}}{(t^{2} + 1)^{2}} + \frac{t^{2} + 1}{(t^{2} + 1)^{2}} = \frac{2}{(t^{2} + 1)^{2}}.$

$\varphi^{\prime}(t) = \frac{4t}{(t^{2} + 1)^{2}}, \psi^{\prime}(t) = \frac{2}{(t^{2} + 1)^{2}}$ pour tout $t \in [1,+\infty[.$

$\square$

**(b)** Pour $t \geq 1$ on a $4t > 0$ et $(t^{2} + 1)^{2} > 0$, donc $\varphi^{\prime}(t) > 0$ : $\varphi$ est strictement croissante sur
$[1,+\infty[$.
En $t = 1$ : $\varphi(1) = \frac{1 - 1}{1 + 1} = 0$. Comme $\varphi$ est continue en $1$, sa limite à droite en $1$ vaut $0$.

En $+\infty$, on factorise par $t^{2}$ (licite car $t /= 0$) :

$\frac{1}{t^{2}} \frac{1}{t^{2}}$
$\varphi(t) = \frac{t^{2} \bigl(1 - \bigr)}{t^{2} \bigl(1 + \bigr)}_{\frac{1}{t^{2}}} = \frac{1 -}{1 +}_{\frac{1}{t^{2}}} -_{t}-_{\rightarrow}-_{+}-_{\infty}\rightarrow \frac{1 - 0}{1 + 0} = 1.$

$\varphi$ est strictement croissante sur $[1,+\infty[, \varphi(1) = 0, t_{\rightarrow}li_{+}m_{\infty}\varphi(t) = 1.$

Ainsi $\varphi$ réalise une bijection strictement croissante de $[1,+\infty[$ sur $[0,1[$. $\square$

$1$
$y = 1$

$)t($
$\varphi 0.5$

$\varphi$
$0$
$1 2 3 4 5 6 7 8$
$t$

$[$ **F** $0$ **i**$,$ **g** $1$ **u**$]$ **r** en **e** u **1** n–e iLnatébgirjaelcetiiomnp $\varphi$ ro$:$ p $[$ r $1$ e$,+$ su $\infty$ r $\left[1\rightarrow,+\infty[0,[$. $1[$ : c'est elle qui transforme l'intégrale $I$ sur le segment

**Commentaire du correcteur.** Trois points départagent les copies. Premièrement, la justification de la classe $C^{1}$ ne doit pas être expédiée par « c'est évident » : il faut nommer l'argument
(quotient de fonctions $C^{\infty}$ à dénominateur ne s'annulant pas) car c'est précisément l'hypothèse que
la question 2(a) va réclamer pour le changement de variable. Deuxièmement, la simplification de $\psi^{\prime}$
est obligatoire : une copie qui laisse $\psi^{\prime}(t) = \frac{1-t^{2}}{(t^{2}+1)^{2}} + \frac{1}{1+t^{2}}$ sans réduire ne verra pas que $\psi$ est, à un
facteur $2$ près, la primitive de $1/(t^{2} + 1)^{2}$ recherchée en 2(c), et perdra le fil du problème. Troisièmement, la question demande les limites « en $1$ et en $+\infty$ » : en $1$ il ne s'agit pas d'une limite au
sens strict puisque $1$ appartient au domaine — répondre $\varphi(1) = 0$ par continuité est correct, mais il
faut le dire. Erreur classique enfin : conclure « $\varphi$ est une bijection de $[1,+\infty[$ sur $[0,1]$ »; l'intervalle
image est semi-ouvert, $[0,1[$, car la valeur $1$ n'est jamais atteinte. Cette nuance est exactement la
raison pour laquelle l'intégrale transformée sera impropre.

**Question 2**

**Stratégie.** (a) On applique le théorème de changement de variable sur un segment $[1,A]$, puis
on fait tendre $A$ vers $+\infty$ : c'est le seul moyen rigoureux de traiter une substitution dont la borne
image n'est atteinte qu'à la limite. Le calcul clé est $1 - \varphi(t)^{2} = 4t^{2}/(t^{2} + 1)^{2}$, obtenu par identité

remarquable. (b) Intégration par parties en posant $u(t) = t$ et $v^{\prime}(t) = 8t/(t^{2} + 1)^{3}$, dont on sait
primitiver. (c) On reconnaît $\psi^{\prime}/2$ dans l'intégrande restante : $\psi$ est la primitive offerte par l'énoncé.

**Rédaction.**
$\sqrt{1 - x^{2}}$
**(a)** La fonction $f : x \mapsto$ est définie et continue sur $[-1,1]$, donc sur $[0,1]$ : l'intégrale
$I = \int_{0}^{1} f$ est une intégrale de fonction continue sur un segment, elle est bien définie (elle n'est pas
impropre).
Hypothèses du changement de variable. D'après la question 1, $\varphi$ est de classe $C^{1}$ sur $[1,+\infty[$ et
strictement croissante, avec $\varphi(1) = 0$. Soit $A \geq 1$ fixé. Sur le segment $[1,A]$, $\varphi$ est de classe $C^{1}$ et $f$
desotncnoen,taivneuce $x$ su $=$ r $\varphi\varphi\left([t1),$, $Adx]) ==\varphi[0_{\prime}(,t\varphi)(dAt$,$)] \subset [0,1]$ : le théorème de changement de variable s'applique et

$\int_{\varphi(1)}^{\varphi(A)} f(x)dx = \int_{1}^{A} f\bigl(\varphi(t)\bigr)\varphi^{\prime}(t)dt,$ c'est-à-dire $\int_{0}^{\varphi(A)} \sqrt{1 - x^{2}}dx = \int_{1}^{A} f\bigl(\varphi(t)\bigr)\varphi^{\prime}(t)dt.$

Calcul de l'intégrande. Par l'identité $\alpha^{2} - \beta^{2} = (\alpha - \beta)(\alpha + \beta)$,

$1-\varphi(t)^{2} = \frac{(t^{2} + 1)^{2} - (t^{2} - 1)^{2}}{(t^{2} + 1)^{2}} = \frac{\bigl[(t^{2} + 1) - (t^{2} - 1)\bigr]\bigl[(t^{2} + 1) + (t^{2} - 1)\bigr]}{(t^{2} + 1)^{2}} = \frac{2 \times 2t^{2}}{(t^{2} + 1)^{2}} = \frac{4t^{2}}{(t^{2} + 1)^{2}}.$

Comme $t \geq 1 > 0$ et $t^{2} + 1 > 0$, la racine carrée se calcule sans valeur absolue :

$f\bigl(\varphi(t)\bigr) = \sqrt{1 - \varphi(t)^{2}} = \frac{2t}{t^{2} + 1}.$

Donc
$f\bigl(\varphi(t)\bigr)\varphi^{\prime}(t) = \frac{2t}{t^{2} + 1} \times \frac{4t}{(t^{2} + 1)^{2}} = \frac{8t^{2}}{(t^{2} + 1)^{3}}.$

Passage à la limite. La fonction $F : y \mapsto \int_{0}^{y} f(x)dx$ est continue sur $[0,1]$ (primitive d'une
fonction continue), et $\varphi(A) \rightarrow 1^{-}$ quand $A \rightarrow +\infty$ d'après la question 1(b). Donc

$\int_{0}^{\varphi(A)} f(x)dx = F\bigl(\varphi(A)\bigr) -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow F(1) = I.$

Le membre de droite $\int_{1}^{A} \frac{8t^{2}}{(t^{2}+1)^{3}}dt$ admet donc une limite finie quand $A \rightarrow +\infty$ : l'intégrale impropre
$\int_{1}^{+\infty} \frac{8t^{2}}{(t^{2}+1)^{3}}dt$ converge et

$I = \int_{1}^{+\infty} \frac{8t^{2}}{(t^{2} + 1)^{3}} dt.$

$\square$

**(b)** Soit $A \geq 1$. Posons sur $[1,A]$

$u(t) = t, v^{\prime}(t) = \frac{8t}{(t^{2} + 1)^{3}},$

de sorte que $u(t)v^{\prime}(t)$ soit bien l'intégrande. Les deux fonctions $u$ et

$v(t) = -\frac{2}{(t^{2} + 1)^{2}}$

sont de classe $C^{1}$ sur $[1,A]$; on vérifie $v^{\prime}(t) = -2\times(-2) \frac{2t}{(t^{2}+1)^{3}} = \frac{8t}{(t^{2}+1)^{3}}$, ce qui est bien la fonction
voulue. La formule d'intégration par parties donne

$\int_{1}^{A} \frac{8t^{2}}{(t^{2} + 1)^{3}} dt = \Bigl[t \times \Bigl(- \frac{2}{(t^{2} + 1)^{2}}\Bigr)\Bigr]_{1}^{A} + \int_{1}^{A} \frac{2}{(t^{2} + 1)^{2}} dt = -\frac{2A}{(A^{2} + 1)^{2}} + \frac{2}{4} + 2\int_{1}^{A} \frac{dt}{(t^{2} + 1)^{2}}.$

Or $\frac{2A}{(A^{2} + 1)^{2}} \sim \frac{2A}{A^{4}} = \frac{2}{A^{3}} -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$. Par ailleurs le membre de gauche tend vers $I$ d'après (a); par

différence, l'intégrale $\int_{1}^{A} \frac{dt}{(t^{2}+1)^{2}}$ admet une limite finie quand $A \rightarrow +\infty$, c'est-à-dire que $\int_{1}^{+\infty} \frac{dt}{(t^{2}+1)^{2}}$

converge, et en passant à la limite :

$I = \frac{1}{2} + 2\int_{1}^{+\infty} \frac{dt}{(t^{2} + 1)^{2}}.$

$\square$
**(c)** D'après la question 1(a), $\psi^{\prime}(t) = \frac{2}{(t^{2} + 1)^{2}}$, autrement dit $\frac{1}{(t^{2} + 1)^{2}} = \frac{1}{2}\psi^{\prime}(t)$ : la fonction

$\frac{1}{2}\psi$ est une primitive de $t \mapsto \frac{1}{(t^{2}+1)^{2}}$ sur $[1,+\infty[$. Donc pour $A \geq 1$

$\int_{1}^{A} \frac{dt}{(t^{2} + 1)^{2}} = \frac{1}{2}\bigl[\psi(t)\bigr]_{1}^{A} = \frac{1}{2}\bigl(\psi(A) - \psi(1)\bigr).$

On calcule les deux valeurs :

$\psi(1) = \frac{1}{1 + 1} + arctan(1) = \frac{1}{2} + \frac{\pi}{4}, \psi(A) = \frac{A}{A^{2} + 1} +\{arct\}a\{n(A\}) -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{\pi}{2}.$

$\{ \rightarrow\}\{_{0} \} \rightarrow\pi/2$

(La première limite vient de $\frac{A}{A^{2}+1} \sim \frac{1}{A}$, la seconde de la limite usuelle de $arctan$ en $+\infty$.) Ainsi

$\int_{1}^{+\infty} \frac{dt}{(t^{2} + 1)^{2}} = \frac{1}{2} \bigl(\frac{\pi}{2} - \frac{1}{2} - \frac{\pi}{4}\bigr) = \frac{1}{2} \bigl(\frac{\pi}{4} - \frac{1}{2}\bigr) = \frac{\pi}{8} - \frac{1}{4}.$

En reportant dans (b) : $\bigl( \bigr)$
$I = \frac{1}{2} + 2 \frac{\pi}{8} - \frac{1}{4} = \frac{1}{2} + \frac{\pi}{4} - \frac{1}{2} = \frac{\pi}{4}.$

$I = \int_{0}^{1} dx = \frac{\pi}{4}$
$\sqrt{1 - x^{2}}$

$\square$

**Commentaire du correcteur.** C'est la question la plus exigeante de la partie A, et la seule où
la rigueur rapporte autant que le calcul.

Sur (a), l'énoncé prévient : « on détaillera avec soin les hypothèses relatives à ce changement
de variable ». Trois hypothèses doivent apparaître noir sur blanc : $\varphi$ de classe $C^{1}$ ; $\varphi$ strictement
monotone (donc bijective sur son image); $f$ continue sur l'intervalle image. L'erreur de méthode la
plus fréquente consiste à écrire directement $\int_{0}^{1} f = \int_{1}^{+\infty} f(\varphi(t))\varphi^{\prime}(t)dt$ en « changeant les bornes
» : cela revient à appliquer un théorème valable sur un segment à une borne infinie, ce qui n'est pas
licite. Le détour par $[1,A]$ puis la limite est la seule rédaction propre — et il a l'avantage de démontrer
au passage la convergence de l'intégrale impropre, ce que la question ne demande pas explicitement
mais qui est indispensable pour que l'écriture $\int_{1}^{+\infty}$ ait un sens. Erreur de calcul classique : oublier
iqlufeau $\surd$ t $4$ le $t^{2}$ d$/$ i $($ r $te^{2}$, $+$ sa $1$ n$)s^{2}$ q $=$ uo $2$ i $\vert t$ l $\vert$ e$/($ s $t$ i $g^{2}$ n $+$ e $1$ e$)$ settancequpiasspjaurstcihfiaenrcqeu.e $\vert t\vert = t$ ici; sur $[1,+\infty[$ c'est immédiat, mais

Sur (b), le choix $u = t$, $v^{\prime} = 8t/(t^{2} + 1)^{3}$ est le seul qui fonctionne : le choix inverse ( $u = 8t^{2}$,
$v^{\prime} = (t^{2} + 1)^{-3}$) mène à une primitive inconnue. Le repérage se fait en observant que $8t^{2}/(t^{2} + 1)^{3}$
contient le facteur $2t$ de la dérivée de $t^{2} + 1$. Là encore, le terme tout intégré doit être évalué en $A$
puis passé à la limite, jamais « en $+\infty$ » directement; et la valeur en $1$ vaut $-2/(1 + 1)^{2} = -1/2$,
d'où le $+\frac{1}{2}$ après changement de signe : une erreur de signe ici propage un $-\frac{1}{2}$ jusqu'au bout et
fait trouver $I = \pi/4 - 1$, valeur négative, donc absurde pour une intégrale de fonction positive. Un
candidat attentif détecte l'anomalie par ce contrôle de signe.

Sur (c), tout l'intérêt de l'énoncé apparaît : $\psi$ n'a pas été introduite par hasard, c'est la primitive
« offerte ». Une copie qui, ne l'ayant pas vu, se lance dans une seconde intégration par parties ou
dans un changement de variable $t = tan\theta$ perd dix minutes pour le même résultat. Enfin, le contrôle
de vraisemblance final est gratuit et doit être fait : $I$ est l'aire sous un quart de cercle de rayon $1$,
donc $I < 1$ et $I > 1/2$ (l'aire du triangle de sommets $(0,0)$, $(1,0)$, $(0,1)$); $\pi/4 \approx 0,785$ passe le test.

**Question 3**

**Stratégie.** On identifie le graphe de $f$ à un demi-cercle, puis on interprète l'intégrale comme
une aire — celle d'un quart de disque de rayon $1$.

**Rédaction.**
**(a)** Le cercle $\mathcal{C}$ de c $= (0,0)$ et de rayon $1$ est l'ensemble des points $M = (x,y)$ tels que
$\frac{entre O}{x^{2} + y^{2}}$
$OM = 1$, c'est-à-dire $\surd = 1$, soit, en élevant au carré (les deux membres étant positifs) :

$\mathcal{C} : x^{2} + y^{2} = 1.$

$\sqrt{1 - x^{2}} 2$
La fonction $f : x \mapsto$ est définie pour $1 - x \geq 0$, soit $x \in [-1,1]$. Soit $M = (x,f(x))$ un
point de sa courbe représentative, $x \in [-1,1]$. Alors

$x^{2} + f(x)^{2} = x^{2} + \Bigl(\sqrt{1 - x^{2}}\Bigr)^{2} = x^{2} + (1 - x^{2}) = 1,$

donc $M \in \mathcal{C}$. La courbe de $f$ est donc incluse dans $\mathcal{C}$ ; plus précisément, comme $f(x) \geq 0$, c'est
exactement le demi-cercle supérieur de $\mathcal{C}$. $\square$
**(b)** La fonction $f$ est continue et positive sur $[0,1]$ : l'intégrale $I = \int_{0}^{1} f$ est donc l'aire (en unités
d'aire) du domaine
$\sqrt{1 - x^{2}}\mathcal{D} = \bigl\{(x,y) \in \mathbb{R}^{2} : 0 \leq x \leq 1, 0 \leq y \leq f(x)\bigr\}.$

Or, d'après (a), $0 \leq y \leq$ équivaut, pour $y \geq 0$, à $x^{2} + y^{2} \leq 1$. Donc

$\mathcal{D} = \bigl\{(x,y) : x \geq 0, y \geq 0, x^{2} + y^{2} \leq 1\bigr\},$

c'est-à-dire l'intersection du disque unité fermé avec le premier quadrant : un quart de disque de
rayon $1$. Le repère étant orthonormal, son aire vaut le quart de l'aire du disque, soit $\frac{1}{4}\pi \times 1^{2}$. D'où

$I = \frac{\pi \times 1^{2}}{4} = \frac{\pi}{4},$

ce qui confirme le résultat de la question 2(c). $\square$

$y$

$1$ courbe de $f$

$\mathcal{C}$

$\frac{\pi}{4}$

$x$
$-1 1$

**Figure 2** – La courbe de $f$ est le demi-cercle supérieur de $\mathcal{C}$ ; $I$ est l'aire grisée, un quart de disque
de rayon $1$.

**Commentaire du correcteur.** Question courte et très rentable, mais qui se rate de deux façons.
Première façon : oublier de préciser le repère est orthonormal — c'est une hypothèse de l'énoncé,
rappelée dès la première ligne du problème, et c'est elle seule qui autorise à identifier « intégrale » et
« aire géométrique du quart de disque ». Deuxième façon : affirmer que la courbe de $f$ est le cercle
$\mathcal{C}$. Elle n'en est que la moitié supérieure, car une courbe représentative de fonction ne peut pas avoir
deux points de même abscisse; la question demande d'ailleurs seulement l'inclusion (« tout point
de la courbe appartient à $\mathcal{C}$ »), mais la conclusion de (b) exige, elle, de savoir de quelle moitié il
s'agit et de se restreindre à $x \in [0,1]$, soit un quart et non un demi-disque. L'erreur « $I = \pi/2$ »
vient exactement de là. Signalons enfin que cette question, si elle est traitée en premier, fournit la
valeur de $I$ et permet de contrôler le résultat de la question 2 — une stratégie légitime, à condition
de ne pas prétendre avoir démontré 2(c) par 3(b), ce que l'énoncé n'autorise pas (il demande de «
retrouver » la valeur).
## Problème 1 — Partie B : dénombrement de points dans un disque

Pour $n \in \mathbb{N}^{\ast}$ on note

$D_{n} = \bigl\{(x,y) \in \mathbb{Z}^{2} : x^{2} + y^{2} \leq n^{2}\bigr\}, Q_{n} = \bigl\{(x,y) \in (\mathbb{N}^{\ast})^{2} : x^{2} + y^{2} \leq n^{2}\bigr\}.$

**Question 4**

**Stratégie.** Trois dénombrements explicites, à conduire par balayage systématique sur une des
deux coordonnées pour ne rien oublier.

**Rédaction.**
Calcul de $Card(D_{1})$. Il s'agit des couples d'entiers $(x,y)$ tels que $x^{2} + y^{2} \leq 1$. Nécessairement
$x^{2} \leq 1$ et $y^{2} \leq 1$, donc $x,y \in \{-1,0,1\}$. On teste les neuf couples : $x^{2} + y^{2}$ vaut $0$ pour $(0,0)$, $1$

pour $(\pm1,0)$ et $(0,\pm1)$, et $2$ pour $(\pm1,\pm1)$. Seuls les cinq premiers conviennent :

$D_{1} = \{(0,0),(1,0),(-1,0),(0,1),(0,-1)\}, Card(D_{1}) = 5.$

Calcul de $Card(Q_{1})$. Si $(x,y) \in (\mathbb{N}^{\ast})^{2}$ alors $x \geq 1$ et $y \geq 1$, donc $x^{2} + y^{2} \geq 2 > 1 = 1^{2}$. Aucun
couple ne convient : $Q_{1} = \varnothing$.

Calcul de $Card(Q_{3})$. On cherche $(x,y)$ avec $x \geq 1$, $y \geq 1$ et $x^{2} + y^{2} \leq 9$. Comme $y \geq 1$, on a
$x^{2} \leq 8$ donc $x \in \{1,2\}$ (car $3^{2} = 9 > 8$).
—— $xx == 21$ :: $yy_{2}^{2} \leq\leq 58$,, ddoonncc $yy \in\in \left\{11,,22\right\}$ —— ddeeuuxx vvaalleeuurrss..

D'où $Q_{3} = \{(1,1),(1,2),(2,1),(2,2)\}$.

$Card(D_{1}) = 5, Card(Q_{1}) = 0, Card(Q_{3}) = 4.$

$\square$

$y$

$Card(D_{3}) = 29$

$Q_{3}$

$x$
$3$

**Figure 3** – Les $29$ points de $D_{3}$ ; les quatre cercles blancs sont les points de $Q_{3}$ (coordonnées toutes
deux $\geq 1$). Le disque contient $13$ points sur les axes et $4 \times 4 = 16$ points hors des axes.

**Commentaire du correcteur.** Question de mise en jambes, mais qui piège les distraits sur
deux points. D'abord, $\mathbb{N}^{\ast}$ exclut $0$ : $Q_{1}$ est vide, et répondre $Card(Q_{1}) = 1$ en comptant $(0,0)$, ou
$Card(Q_{1}) = 2$ en comptant $(1,0)$ et $(0,1)$, est l'erreur la plus fréquente. Ensuite, l'inégalité est large
( $\leq n^{2}$) : le point $(3,0)$ appartient bien à $D_{3}$, et $(2,2)$ appartient bien à $Q_{3}$ car $4+4 = 8 \leq 9$ — l'oublier
fait tomber à $3$. Il est utile de vérifier la cohérence avec l'exemple de l'énoncé ( $Card(D_{2}) = 13$,
$Card(Q_{2}) = 1$) et avec la formule de la question suivante : $1 + 4 \times 3 + 4 \times 4 = 29$, qui est bien le
nombre de points de la figure. Une copie qui, à ce stade, dresse une petite figure comme ci-dessus
s'épargne beaucoup d'erreurs dans les questions 5 et 6.

**Question 5**

**Stratégie.** (a) Partitionner $D_{n}$ en trois morceaux : l'origine, les points situés sur un axe, les points
hors axes — ces derniers se regroupant par paquets de quatre grâce aux symétries $(x,y) \mapsto (\pm x,\pm y)$.
(b) Compter $Q_{n}$ par tranches verticales : à $x$ fixé, les $y$ admissibles forment un intervalle d'entiers

dont la borne s'exprime par une partie entière. (c) Encadrer chaque partie entière par $t-1 < \lfloor t\rfloor \leq t$
et sommer.

**Rédaction.**
**(a)** Partitionnons $D_{n}$ en trois parties deux à deux disjointes :

$D_{n} = \{(0,0)\} \sqcup \{(x,y) \in D_{n} : xy = 0, (x,y) /= (0,0)\} \sqcup \{(x,y) \in D_{n} : x /= 0$ et $y /= 0\}.$
$\{ \}\{ \} \{ \}\{ \} \{ \}\{ \}$
$A B C$

Cette réunion est bien une partition (tout couple est soit nul, soit à une coordonnée nulle exactement,
soit à deux coordonnées non nulles), donc $Card(D_{n}) = 1 + Card(B) + Card(C)$.
**Comptage de** $B$**.** Un point de $B$ est de la forme $(x,0)$ avec $x /= 0$, ou $(0,y)$ avec $y /= 0$ (les deux
$2$ ca $n$ spsooinnttsin. cSoymmpéattriibqlueesm).eOntr, $(2xn,0$ p$)$ o $\in$ in $D$ t $s_{n}$ de $\Leftarrow$ l $\Rightarrow$ a fo $x$ r $m^{2}\leq$ e $(n0^{2},y\Leftarrow)$. $\Rightarrow$ Don $\vert x$ c $\vert C\leq arnd$, $($ d $B$ o$)$ nc $=x4n\in$.$-n,n\backslash\{0\}$ : cela fait

**Comptage de** $C$**.** Considérons l'application

$\sigma : C -\rightarrow Q_{n}, (x,y) \mapstochar-\rightarrow (\vert x\vert,\vert y\vert).$

$\vert$ Ep $x$ al $\vert$ l $r^{2}$ e $+\sigma$ ess $\vert$ t $y$ o $\vert$ n $b^{2}$ tie $=$ enx $x$ a $d^{2}$ cét $+$ fienm $y$ i $e^{2}$ en $\leq$:tsl $n$ i $e^{2}$ s $x$,qd$/=$ uoant $0$ cree $($ t $\vert$ c $x$ o $y\vert$ u$,\vert$ p$/=y$ l $\vert$ e$)$ s $0\in($ s $\epsilon Q$ on $u_{n}$ t$,$. $\epsilon$ eRn $v$ ét$)$ cieiaprvsr,oecqaul $($ oe $\epsilon$ rms$,$ e $\epsilon\vert$ n $x$ t$)\vert$, $\in\geq$ so $\{$ i $1$ t$-($ e $1u$ t$,,1v\vert\}y)_{2}\vert$, $\in\geq$ q $Q$ u $1i_{n}$ ss:oonsnettsddaeanuntxéscàé $\mathbb{N}$ d $d^{\ast}$ e,enuetxst

$1 2 1 2$
distincts puisque $u /= 0$ et $v /= 0$, et qui appartiennent tous à $C$ (même somme de carrés). Chaque
élément de $Q_{n}$ possède donc exactement $4$ antécédents, d'où $Card(C) = 4Card(Q_{n})$.
En rassemblant :
$\forall n \in \mathbb{N}^{\ast}, Card(D_{n}) = 1 + 4n + 4Card(Q_{n}).$

$\square$
**(b)** Comptons $Q_{n}$ « colonne par colonne ». Posons, pour $x \in \mathbb{N}^{\ast}$, $L_{x} = \{y \in \mathbb{N} : (x,y) \in Q_{n}\}$;
les ensembles $\{x\}\times L_{x}$ pour $x \in \mathbb{N}^{\ast}$ forment une partition de $Q_{n}$, donc $Card(Q_{n}) =\sum_{x\geq1}^{\ast} Card(L_{x})$.

Soit $x \in \mathbb{N}^{\ast}$. Si $x > n$, alors $x^{2} > n^{2}$ et $L_{x} = \varnothing$ : seuls les $x \in 1,n$ contribuent. Pour $x \in 1,n$ et
$y \in \mathbb{N}^{\ast}$, $\sqrt{n^{2} - x^{2}}$
$(x,y) \in Q_{n} \Leftarrow\Rightarrow y^{2} \leq n^{2} - x^{2} \Leftarrow\Rightarrow y \leq$
$\surd$
(la dernière équivalence vient de la croissance de $t \mapsto t$ sur $\mathbb{R}_{+}$ et de la p $\surd$ ositivité de $y$ et de
$n\surd^{2}$ omme $y$ est entier, la caractérisation de la partie entière donne : $y \leq n^{2} - x^{2} \Leftarrow\Rightarrow y \leq$
$\bigl\lfloor \frac{-x^{2}). C}{n^{2} - x^{2}}\bigr\rfloor$. Donc $\bigl\lfloor\sqrt{n^{2} - x^{2}}\bigr\rfloor \bigl\lfloor\sqrt{n^{2} - x^{2}}\bigr\rfloor$

$L_{x} = 1, , Card(L_{x}) = .$

(Cette formule reste corr $\surd$ e e lorsque la partie entière est nulle : l'intervalle est alors vide.) En
$\frac{ct}{0}$
particulier pour $x = n$ : $\lfloor \rfloor = 0$, terme nul que l'on peut retirer de la somme. D'où

$\forall n \in \mathbb{N}^{\ast}, Card(Q_{n}) = \sum_{x=1}^{n}\bigl\lfloor\sqrt{n^{2} - x^{2}}\bigr\rfloor = \sum_{x=1}^{n-1}\bigl\lfloor\sqrt{n^{2} - x^{2}}\bigr\rfloor.$

$\sqrt{8} \sqrt{5}$
(Pour $n = 1$ la somme est vide, ce qui redonne $Card(Q_{1}) = 0$; pour $n = 3$ elle vaut $\lfloor \rfloor + \lfloor \rfloor =$
$2 + 2 = 4$, conforme à la question 4.) $\square$

**(c)** La caractérisation rappelée par l'énoncé, $\lfloor t\rfloor \leq t < \lfloor t\rfloor + 1$, se réécrit

$\forall t \in \mathbb{R}, t - 1 < \lfloor t\rfloor \leq t.$
$\sqrt{n^{2} - x^{2}}$
Appliquons-la à $t =$ pour $x \in 1,n - 1$ et sommons ces $n - 1$ encadrements :

$\sum_{x=1}^{n-1}\Bigl(\sqrt{n^{2} - x^{2}}n^{2} - x^{2} - 1\Bigr) < \sum_{x=1}^{n-1}\bigl\lfloor\sqrt{n^{2} - x^{2}}\bigr\rfloor \leq \sum_{x=1}^{n-1}\surd .$

$\sqrt{0}_{2 2}\surd$
Le term $\surd$ e d'indice $x = n$ de $\surd$ la somme $\sum_{x=1}^{n} n - x$ vaut $= 0$ : on peut donc remplacer partout
$\sum_{x=1}^{n-1} n^{2} - x^{2}$ par $\sum_{x=1}^{n} n^{2} - x^{2}$. Il vient, avec $\sum_{x=1}^{n-1} 1 = n - 1$,

$\sum_{x=1}^{n} n^{2} - x^{2} - (n - 1) < Card(Q_{n}) \leq \sum_{x=1}^{n}\surd ,$
$\sqrt{n^{2} - x^{2}}$

soit, en remplaçant l'inégalité stricte par l'inégalité large (qui lui est impliquée) :

$\forall n \in \mathbb{N} , 1 - n + \sum_{x=1}^{n} \leq Card(Q_{n}) \leq \sum_{x=1}^{n} .$
$\ast \sqrt{n^{2} - x^{2}} \sqrt{n^{2} - x^{2}}$

$\square$

**Commentaire du correcteur.** La question 5(a) est une question de méthode : le correcteur
attend une partition explicite et un argument de dénombrement, pas un dessin accompagné de « on
voit bien ». Deux erreurs y sont récurrentes. La première consiste à écrire $Card(D_{n}) = 4Card(Q_{n})+$
(points sur les axes) en comptant les points des axes comme $4n + 1$ sans le justifier : il faut dire
pl $C$ eoseu $2$ tr $n$ q $Q$ upooi:in $($ c $x$ tes$,$ n $0$ h'$)$ oer $\in$ sitz $D$ opn $a^{n}$ tsaéuuqnxueinvbiaiudjetacnàtsio $\vert$ l $x$ ne $\vert$ sm $\leq2$ a $nn$ isv,euerntteipcaaopuupxrql.iucLaoatiislo'enocro«ingid $4$ nepe,coocunorsm $1$ ispt»te,éàeetiuncnv'eeosqtsuepuerrléecufinsoéeismb, einjne'etcstltieonnfaicedtnaetnuresr

$n$
$4$ de la formule.
$\sqrt{n^{2} - x^{2}} \sqrt{n^{2} - x^{2}}$
En 5(b), le point délicat est le passage de « $y \leq$ » à « $y \leq \lfloor \rfloor$ », qui n'est valable
que parce que $y$ est entier : la propriété utilisée est $\forall y \in \mathbb{Z}, (y \leq t \Leftarrow\Rightarrow y \leq \lfloor t\rfloor)$. C'est exactement
pour cela que l'énoncé a pris soin de rappeler la caractérisation de $\lfloor\cdot\rfloor$ en préambule. Deuxième
subtilité : la borne supérieure de sommation. L'énoncé propose $\sum_{x=1}^{n-1}$ ; il faut donc expliquer que
le terme $x = n$ est nul et que $x > n$ ne contribue pas. Beaucoup de copies écrivent $\sum_{x=1}^{n}$ sans
commentaire, ce qui n'est pas faux mais ne répond pas à la question posée.
En 5(c), le décalage d'indice est le seul vrai obstacle : on encadre une somme à $n - 1$ termes et
l'on doit produire une somme à $n$ termes. L'astuce — ajouter le terme nul $x = n$ — est gratuite
mais doit être écrite. Erreur classique : soustraire $n$ au lieu de $n - 1$, ce qui donne $-n$ au lieu de
$1 - n$ et ne correspond pas à l'énoncé; le nombre de termes de la somme des « $-1$ » est bien $n - 1$.
Notons enfin que ces inégalités sont d'excellente qualité : l'écart entre les deux bornes vaut $n - 1$, à
comparer à un terme principal d'ordre $n^{2}$ — c'est ce qui rendra la question 6(c) immédiate.

**Question 6**

**Stratégie.** Faire apparaître dans $R_{n}$ la forme canonique $\frac{1}{n} \sum g(k/n)$ d'une somme de Riemann,
en factorisant $n$ sous la racine. La fonction obtenue est exactement celle de la partie A, d'où la limite
$\pi/4$; puis on divise l'encadrement de 5(c) par $n^{2}$ et l'on applique le théorème d'encadrement.

**Rédaction.**
**(a)** Pour $x \in 1,n$, on a $n^{2} - x^{2} \geq 0$ et

$\sqrt{\Bigl( \Bigr)^{2}}$
$\sqrt{n^{2} - x^{2}} = n^{2} \bigl(1 - \frac{x^{2}}{n^{2}}\bigr) = n\surd1 - \frac{x}{n}$

(car $n > 0$). Donc

$R_{n} = \frac{1}{n^{2}} \sum_{x=1}^{n}\sqrt{1 - u^{2}}n^{2} - x^{2} = \frac{1}{n^{2}} \sum_{x=1}^{n}n 1 - \frac{x}{n} = \frac{1}{n} \sum_{x=1}^{n}g\Bigl(\frac{x}{n}\Bigr),$ où $g(u) = \surd .$
$\sqrt{\Bigl( \Bigr)^{2}}$

On reconnaît la somme de Riemann à pas constant $\frac{1}{n}$, associée à la subdivision régulière de $[0,1]$ et
au choix des extrémités droites des sous-intervalles, pour la fonction $g = f$ (celle de la partie A) sur

le segment $[0,1]$.

$R_{n} = \frac{1}{n} \sum_{x=1}^{n}g\Bigl(\frac{x}{n}\Bigr)$ est la somme de Riemann de $g : u \mapsto \sqrt{1 - u^{2}}$ sur le segment $[0,1].$

$\square$

$y$

$1$

$\sqrt{1 - u^{2}}$
$g(u) =$

$u$
$1$

**Figure 4** – La somme de Riemann $R_{n}$ pour $n = 8$ : l'aire totale des rectangles (hauteurs prises
à droite) tend vers l'aire sous la courbe, c'est-à-dire vers $I = \pi/4$. Les rectangles étant ici sous la
courbe, $R_{n} \leq \pi/4$ pour tout $n$.

$\sqrt{1 - u^{2}} 2$
**(b)** La fonction $g : u \mapsto$ est continue sur $[0,1]$ (composée de $u \mapsto 1 - u$ , continue et à
valeurs dans $[0,1] \subset \mathbb{R}_{+}$, et de la racine carrée, continue sur $\mathbb{R}_{+}$). Le théorème de convergence des
sommes de Riemann d'une fonction continue sur un segment s'applique donc :

$R_{n} = \frac{1}{n} \sum_{x=1}^{n}g\Bigl(\frac{x}{n}\Bigr) -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \int_{0}^{1} g(u)du = \int_{0}^{1} \sqrt{1 - u^{2}}du = I.$

Or $I = \pi/4$ d'après la question 2(c) (ou 3(b)). Donc

$(R_{n})$ converge et $n_{\rightarrow}lim_{+\infty}R_{n} = \frac{\pi}{4}.$

$\square$

**(c)** Divisons l'enc $\surd$ adrement de la question 5(c) par $n^{2} > 0$ (ce qui préserve le sens des inégalités)
et utilisons $\frac{1}{n^{2}} \sum_{x=1}^{n} n^{2} - x^{2} = R_{n}$ :

$\frac{1 - n}{n^{2}} + R_{n} \leq \frac{Card(Q_{n})}{n^{2}} \leq R_{n}.$

Comme $\frac{1 - n}{n^{2}} \sim -\frac{1}{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$ et $R_{n} \rightarrow \pi/4$, les deux membres extrêmes tendent vers $\pi/4$. Par le

théorème d'encadrement,

$\frac{Card(Q_{n})}{n^{2}} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{\pi}{4},$ c'est-à-dire $Card(Q_{n})_{n\rightarrow}\sim_{+\infty} \frac{\pi}{4} n^{2}.$

(L'équivalence est licite car $\pi/4 /= 0$.)

Reportons enfin dans la formule de la question 5(a) :

$\frac{Card(D_{n})}{n^{2}} = \frac{1}{n^{2}} + \frac{4}{n} + 4 \frac{Card(Q_{n})}{n^{2}} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0 + 0 + 4 \times \frac{\pi}{4} = \pi.$

Comme $\pi /= 0$, cela signifie exactement

$Card(D_{n})_{n\rightarrow}\sim_{+\infty} \pi n^{2}.$

$\square$

$2 2$
$\frac{n Card(Q_{n}) Card(D_{n}) \pi n Card(D_{n})/(\pi n )}{1 0 5 3,14 1,592}$

$2 1 13 12,57 1,035$
$3 4 29 28,27 1,026$
$4 8 49 50,27 0,975$
$5 15 81 78,54 1,031$
$10 69 317 314,16 1,009$

**Table 1** – Vérification numérique de l'équivalent : le quotient $Card(D_{n})/(\pi n^{2})$ tend vers $1$, sans
être monotone.

**Commentaire du correcteur.** La question 6(a) exige de préciser la fonction et le segment :
$\surd$ répondre « c'est e de Riemann » sans nommer $g$ et $[0,1]$ ne vaut rien. La factorisation
$2 2 \frac{une somm}{1 - (x/n)^{2}} 2$
$n - x = n\surd$ est le geste décisif; l'erreur classique est de sortir $n$ de la racine (on
obtient alors $n^{2}$ au lieu de $n$ et la limite trouvée est fausse d'un facteur $n$). Autre exigence de rigueur :
la somme porte sur $x \in 1,n$, donc les points d'évaluation sont $x/n \in \{1/n,...,1\}$, c'est-à-dire les
extrémités droites — il est bon de le dire, même si le théorème vaut pour les deux choix.
En 6(b), il faut citer l'hypothèse du théorème : $g$ continue sur le segment $[0,1]$. Une copie qui écrit
idNniotreetrocdtneistmqceuenretta $gR$ i $n^{n}$ ne'se $\rightarrow$ smt $\int_{0}^{1}$ apjao $g$ sradstaéionrinsvsavbdél'reeifirereenrul $1$ ra. (ctoanntgiennutietévreartteicaleles)e,uclepqouinitnd'ae ajuusctuinfiecaitmiopnordteanlacequiceismtioanis.

En 6(c), l'énoncé demande « l'équivalent le plus simple possible » : la réponse attendue est $\frac{\pi}{4}n^{2}$,
pas $\frac{\pi n^{2}-4n-1}{4}$, ni « $Card(Q_{n}) \sim n^{2}R_{n}$ » qui ne simplifie rien. Le piège technique est ailleurs : on
ne peut pas conclure $Card(D_{n}) \sim \pi n^{2}$ en « sommant les équivalents » $1 + 4n + 4Card(Q_{n})$ — les
équivalents ne s'additionnent pas. Il faut, comme ci-dessus, diviser par $n^{2}$ et passer à la limite, ou
bien dire que $1 + 4n = o(n^{2})$ est négligeable devant le terme dominant. Enfin, un équivalent ne se
déduit d'une limite de quotient que si la limite est non nulle : c'est le cas ici ( $\pi/4$ puis $\pi$), mais il faut
le mentionner. Le tableau numérique ci-dessus n'est pas demandé; il constitue toutefois un excellent
contrôle de vraisemblance, et une copie qui trouverait $Card(D_{n}) \sim \pi n^{2}/4$ verrait immédiatement
l'incohérence avec $Card(D_{10}) = 317$.
## Problème 1 — Partie C : convergence en loi

Les variables $X_{n}$ et $Y_{n}$ suivent la loi uniforme sur $-n,n$, la famille $(X_{1},...,X_{N},Y_{1},...,Y_{N})$ est
mutuellement indépendante pour tout $N$, et

$Z_{n} = 1_{\{X_{n}^{2}+Y_{n}^{2}\leq n^{2}\}} = \Bigl\{1$ si $X_{n}^{2} + Y_{n}^{2} \leq n^{2},$

$0$ sinon.

**Question 7**

**Stratégie.** L'ensemble $-n,n$ est symétrique par rapport à $0$ : l'espérance est nulle sans calcul,
ou par la formule de la somme des entiers. Pour la variance, on utilise $V (X_{n}) = E(X_{n}^{2})-E(X_{n})^{2} =$
$E(X_{n}^{2})$ et la somme des carrés.

**Rédaction.**
**(a)** $X_{n}$ suit la loi uniforme sur $-n,n$, ensemble fini de cardinal $2n + 1$ : pour tout $k \in -n,n$,
$P(X_{n} = k) = \frac{1}{2n+1}$. La variable étant finie, elle admet une espérance et

$E(X_{n}) = \sum_{k=-n}^{n}k P(X_{n} = k) = \frac{1}{2n + 1} \sum_{k=-n}^{n}k.$

Or dans $\sum_{k=-n}^{n} k$, les termes $k$ et $-k$ se compensent deux à deux et le terme $k = 0$ est nul : la
somme est nulle. (Formellement, le changement d'indice $k \mapsto -k$ montre que cette somme est égale
à son opposée, donc nulle.) Ainsi

$\forall n \in \mathbb{N}^{\ast}, E(X_{n}) = 0.$

$\square$
le th **(** é **b** o**)** rèPmare ldaeftorramnusfleertd,e Kœnig-Huygens, $V (X_{n}) = E(X_{n}^{2}) - \bigl(E(X_{n})\bigr)^{2} = E(X_{n}^{2})$ d'après (a). Par

$E(X_{n}^{2}) = \frac{1}{2n + 1} \sum_{k=-n}^{2}^{n}k = \frac{1}{2n + 1} \Bigl(0 + 2\sum_{k=1}^{2}^{n}k \Bigr) = \frac{2}{2n + 1} \times \frac{n(n + 1)(2n + 1)}{6},$

où l'on a utilisé la parité de $k \mapsto k^{2}$ puis la formule usuelle $\sum_{k=1}^{n} k^{2} = \frac{n(n+1)(2n+1)}{6}$. En simplifiant
par $2n + 1$ :
$E(X_{n}^{2}) = \frac{2n(n + 1)}{6} = \frac{n(n + 1)}{3}.$

$\forall n \in \mathbb{N}^{\ast}, V (X_{n}) = \frac{n(n + 1)}{3}.$

$\square$

**Commentaire du correcteur.** Question de cours déguisée, à traiter vite et sans faute. Trois
vigilances. D'abord le cardinal : $-n,n$ compte $2n + 1$ éléments et non $2n$ — l'oubli du $0$ fausse tout
et, symptôme utile, empêche la simplification finale par $2n+1$, ce qui doit alerter. Ensuite, la nullité
de $E(X_{n})$ mérite un mot de justification (symétrie ou changement d'indice); « c'est évident par
symétrie » est accepté à condition que la symétrie soit nommée. Enfin, le recours à Kœnig-Huygens
doit être explicite : $V (X_{n}) = E(X_{n}^{2})$ n'est vrai que parce que $E(X_{n}) = 0$, et l'écrire sans le dire est
une faute de raisonnement, pas une abréviation. Un contrôle rapide : pour $n = 1$, $X_{1}$ est uniforme
sur $\{-1,0,1\}$, donc $V (X_{1}) = E(X_{1}^{2}) = \frac{1+0+1}{3} = \frac{2}{3}$, et la formule donne $\frac{1\times2}{3} = \frac{2}{3}$. Cohérent.

**Question 8**

**Stratégie.** (a) $Z_{n}$ est une fonction du seul couple $(X_{n},Y_{n})$ : le lemme des coalitions donne
l'indépendance. (b) $Z_{n}$ ne prend que les valeurs $0$ et $1$, c'est donc une Bernoulli; il reste à calculer
$P(Z_{n} = 1)$, ce qui est un simple quotient « cas favorables / cas possibles » — à condition d'avoir
vérifié que $(X_{n},Y_{n})$ est uniforme sur le carré.

**Rédaction.**
**(a)** Soit $N \in \mathbb{N}^{\ast}$. Par hypothèse, la famille $(X_{1},...,X_{N},Y_{1},...,Y_{N})$ est mutuellement indépendante. Les couples $(X_{1},Y_{1}),(X_{2},Y_{2}),...,(X_{N},Y_{N})$ sont formés à partir de blocs deux à deux disjoints

de cette famille : d'après le lemme des coalitions, les vecteurs aléatoires $(X_{1},Y_{1}),...,(X_{N},Y_{N})$ sont
mutuellement indépendants.
pdaesrO $h$ f $o_{n}$ rn, $($ c $x$ pt$,$ ioo $y$ un$)$ rs $=$ càh $1$ adqseius $x$ e $v^{2}$ e $n+$ c,t $y$ e $Z^{2}u^{n}$ r $\leq$ s $=$ m $n^{2}hu^{n}$ teu $($ t $X$ e $0l^{n}$ lse$,$ imn $Yo^{n}$ enn$)$.toUiùnnd $h$ e $é^{n}$ fpae$:$ mn $\mathbb{Z}$ di $l^{2}$ alen $\rightarrow$ dtse $\{$ ev $0$ sa$,$ tr $1$ ie $\}$ allbeel-semts êlaamléfeaotnmociurteitosuneolbl(edtmeénteuenretmsieinnndiséatppeep)nldidqéaufinantneiet.

Donc $(Z_{1},...,Z_{N})$ est mutuellement indépendante, et ce pour tout $N \in \mathbb{N}^{\ast}$ :

la suite $(Z_{n})_{n\in\mathbb{N}}\ast$ est constituée de variables mutuellement indépendantes.

$\square$

**(b)** Par construction $Z_{n}(\Omega) \subseteq \{0,1\}$ : $Z_{n}$ suit donc une loi de Bernoulli, de paramètre $p_{n} =$
$P(Z_{n} = 1)$.
Calculons $p_{n}$. Comme $X_{n}$ et $Y_{n}$ sont indépendantes et uniformes sur $-n,n$, pour tout $(x,y) \in$
$-n,n^{2}$ :

$P\bigl((X_{n},Y_{n}) = (x,y)\bigr) = P(X_{n} = x)P(Y_{n} = y) = \frac{1}{2n + 1} \times \frac{1}{2n + 1} = \frac{1}{(2n + 1)^{2}},$

c'est-à-dire que le couple $(X_{n},Y_{n}\bigl\{)$ suit la loi un $\bigr\}$ iforme sur $-n,n^{2}$, ensemb $l_{2}$ e d $e_{2}$ card $i_{2}$ nal $(2n_{2} + 1)^{2}$.

L'événement $\{Z_{n} = 1\}$ est $(X_{n},Y_{n}) \in \mathcal{E}$ où $\mathcal{E} = \{(x,y) \in -n,n : x + y \leq n \}$. Or si
$\left(xx,,yy\right) \in\in -\mathbb{Z}^{2}n,$ v $né^{2}$ rifi»ee $x$ s $t^{2}$ a $+$ ut $yo^{2}$ m $\leq$ at $n$ i $q^{2}$ u, eamloernst $xs^{2}$ a $\leq$ tisf $na^{2}$ iteet. D $y^{2}$ on $\leq$ c $n\mathcal{E}^{2}$, $=$ d $D$ o $n_{n}$ c. $\vert$ P $x$ a $\vert$ r $\leq$ éq $n$ uieptro $\vert y$ b $\vert$ a $\leq$ bil $n$ ité:,la contrainte «

$p_{n} = P(Z_{n} = 1) = \frac{Card(D_{n})}{(2n + 1)^{2}}.$

$\forall n \in \mathbb{N}^{\ast}, Z_{n} \hookleftarrow\rightarrow \mathcal{B}\bigl(\frac{Card(D_{n})}{(2n + 1)^{2}}\bigr).$

$\square$

**Commentaire du correcteur.** En 8(a), la référence attendue est le lemme des coalitions (ou
lemme des paquets) : l'indépendance mutuelle des $X_{i}$ et $Y_{i}$ pris ensemble entraîne celle des couples
formés par paquets disjoints, puis celle de leurs images par des fonctions. Deux erreurs à éviter. La
première : croire que l'indépendance deux à deux suffit — l'énoncé prend soin de dire « mutuellement
indépendantes », et c'est cette hypothèse forte qui sera utilisée en question 10(b) pour additionner les
variances. La seconde : confondre l'indépendance de $X_{n}$ et $Y_{n}$ (indispensable en 8(b)) avec celle des
$Z_{n}$ entre eux (demandée ici); ce sont deux énoncés distincts, tous deux conséquences de l'hypothèse
globale. Signalons que $Z_{n}$ dépend de $n$ à la fois par les variables $(X_{n},Y_{n})$ et par le seuil $n^{2}$ : les $Z_{n}$
ne sont donc pas identiquement distribuées, seulement indépendantes.
En 8(b), il faut absolument justifier que le couple est uniforme sur le carré; sans cela, l'écriture «
cas favorables sur cas possibles » n'est pas légitime. Le second point, plus subtil et souvent négligé,
est que l'ensemble des cas favorables est exactement $D_{n}$ : il n'y a pas à intersecter avec le carré,
car le disque de rayon $n$ est inclus dans le carré $[-n,n]^{2}$. Une copie qui écrit $Card(D_{n} \cap -n,n^{2})$
sans le simplifier n'est pas fausse, mais montre qu'elle n'a pas vu l'inclusion. Enfin, il est légitime et
même souhaitable de rappeler qu'une variable à valeurs dans $\{0,1\}$ est de Bernoulli par définition :
la question n'est pas de « montrer » une loi mais d'identifier son paramètre.

**Question 9**

**Stratégie.** (a) Restituer la définition. (b) Combiner 8(b) et l'équivalent de la question 6(c) :
$p_{n} = Card(D_{n})/(2n + 1)^{2} \rightarrow \pi/4$, ce qui suffit à identifier la limite en loi.

**Rédaction.**

**(a)** Soient $(T_{n})_{n\in\mathbb{N}}\ast$ une suite de variables aléatoires à valeurs dans $\mathbb{N}$ et $T$ une variable aléatoire
à valeurs dans $\mathbb{N}$, toutes définies sur $(\Omega,\mathcal{T} )$. On dit que $(T_{n})$ converge en loi vers $T$ lorsque

$\forall k \in \mathbb{N}, n_{\rightarrow}lim_{+\infty}P(T_{n} = k) = P(T = k).$

Autrement dit, la convergence en loi de variables entières se lit sur la convergence simple (point par
$\mathcal{L}$
point) des lois. On note alors $T_{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow T$. $\square$

**(b)** Les $Z_{n}$ sont à valeurs dans $\{0,1\} \subseteq \mathbb{N}$ : le critère de (a) s'applique. D'après 8(b), $P(Z_{n} =$
$1) = p_{n} = \frac{Card(D_{n})}{(2n + 1)^{2}}$. Or, d'après la question 6(c), $Card(D_{n}) \sim \pi n^{2}$, et par ailleurs $(2n+1)^{2} \sim 4n^{2}$.

Par quotient d'équivalents,

$p_{n} = \frac{Card(D_{n})}{(2n + 1)^{2}} n_{\rightarrow}\sim_{+\infty} \frac{\pi n^{2}}{4n^{2}} = \frac{\pi}{4},$ donc $p_{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{\pi}{4}.$

Il vient alors, pour chaque valeur entière $k$ :
$P(Z_{n} = 1) = p_{n} \rightarrow \frac{\pi}{4}, P(Z_{n} = 0) = 1 - p_{n} \rightarrow 1 - \frac{\pi}{4}, \forall k \geq 2, P(Z_{n} = k) = 0 \rightarrow 0.$

Soit $Z$ une variable aléatoire de loi de Bernoulli de paramètre $\pi/4$ (ce paramètre est licite car
$0 < \pi/4 < 1$, puisque $3 < \pi < 4$). Alors $P(Z = 1) = \pi/4$, $P(Z = 0) = 1 - \pi/4$ et $P(Z = k) = 0$
pour $k \geq 2$ : les limites ci-dessus coïncident exactement avec la loi de $Z$. Donc

$Z_{n} -_{n}-_{\rightarrow}-^{\mathcal{L}}-_{+}-_{\infty}\rightarrow Z, Z \hookleftarrow\rightarrow \mathcal{B}\Bigl(\frac{\pi}{4}\Bigr).$

Ses caractéristiques usuelles sont celles d'une Bernoulli :

$Z \hookleftarrow\rightarrow \mathcal{B}\Bigl(\frac{\pi}{4}\Bigr), E(Z) = \frac{\pi}{4} \approx 0,785, V (Z) = \frac{\pi}{4} \Bigl(1 - \frac{\pi}{4}\Bigr) \approx 0,168.$

$\square$

$\pi/4$

$0,7$
$n$
$p$
$0,6$
$p_{n} = Card(D_{n})/(2n + 1)^{2}$
$0,5 \pi/4$

$1 2 3 4 5 6 7 8 9 10$
$n$

**Figure 5** – Le paramètre $p_{n}$ de la loi de $Z_{n}$ converge — lentement et sans monotonie — vers $\pi/4$ :
c'est tout le contenu de la convergence en loi de $(Z_{n})$.

**Commentaire du correcteur.** La question 9(a) est une pure restitution : il faut donner la
caractérisation pour des variables entières (convergence des $P(T_{n} = k)$ vers $P(T = k)$ pour chaque
$k$), et non la définition générale par les fonctions de répartition, qui n'est pas ce que l'énoncé demande
et qui alourdirait inutilement la question 9(b). Une copie qui énonce le critère avec un quantificateur
mal placé (« il existe $k$ » au lieu de « pour tout $k$ ») perd tout le bénéfice de la question.

En 9(b), le point technique est le quotient d'équivalents : $(2n + 1)^{2} \sim 4n^{2}$ doit être écrit, car
$(2n + 1)^{2} = 4n^{2} + 4n + 1$ et l'on ne peut pas « simplifier le $+1$ » sans argument. L'erreur la
plus coûteuse consiste à écrire $p_{n} \sim \frac{\pi n^{2}}{(2n+1)^{2}}$ puis à conclure hâtivement $p_{n} \rightarrow \pi$ ou $p_{n} \rightarrow \pi/2$. Le

contrôle de bon sens est immédiat : $p_{n}$ est une probabilité, donc $p_{n} \in [0,1]$, ce qui élimine $\pi$ ; et
géométriquement, $p_{n}$ est le rapport entre l'aire du disque de rayon $n$ et celle du carré de côté $2n$,
soit $\pi n^{2}/4n^{2} = \pi/4$. Enfin, l'énoncé demande de « préciser les caractéristiques usuelles » : il faut
donner la loi et l'espérance et la variance, ces deux dernières étant celles de la loi limite $\mathcal{B}(\pi/4)$ —
surtout pas les limites de $E(Z_{n})$ et $V (Z_{n})$, qui coïncident ici mais dont l'égalité avec les moments
de la limite n'est pas automatique en général (la convergence en loi n'entraîne pas en général celle
des moments; elle l'entraîne ici parce que les variables sont bornées et à valeurs dans $\{0,1\}$).

**Question 10**

**Stratégie.** Poser $Z_{n} = \frac{1}{n} \sum_{k=1}^{n} Z_{k}$. Par linéarit de l'espérance, $E(Z_{n})$ est la moyenne de Cesàro
$\frac{é}{Z}$
dcoenlvaesrugeitneteco $\bigl($ n $p$ ve $($ r $1$ g$-$ en $p$ te$)(\bigr)p,_{k}$ d$)$';opùaurninedliémpeitnednaunlclee,. $V ( n)$ vaut $\frac{1}{n}$ fois la moyenne de Cesàro de la suite

$k k$
**Rédaction.** Notons, pour $n \in \mathbb{N}^{\ast}$,

$Z_{n} = \frac{1}{n} \sum_{k=1}^{n}Z_{k}$ (moyenne empirique de $Z_{1},...,Z_{n}$)$, p_{k} = \frac{Card(D_{k})}{(2k + 1)^{2}}.$

On a établi en 9(b) que $p_{k} -_{k}-_{\rightarrow}-_{+}-_{\infty}\rightarrow \frac{\pi}{4}$.

**(a)** Chaque $Z_{k}$ est bornée donc admet une espérance, et $E(Z_{k}) = p_{k}$ (espérance d'une Bernoulli
de paramètre $p_{k}$). Par linéarité de l'espérance,

$E\bigl(Z_{n}\bigr) = \frac{1}{n} \sum_{k=1}^{n}E(Z_{k}) = \frac{1}{n} \sum_{k=1}^{n}p_{k}.$

La suite $(p_{k})_{k\in\mathbb{N}}\ast$ converge vers $\ell = \pi/4 \in \mathbb{R}$; le théorème de Cesàro, admis par l'énoncé, s'applique
à $u_{k} = p_{k}$ et donne
$E\bigl(Z_{n}\bigr) = \frac{1}{n} \sum_{k=1}^{n}p_{k} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{\pi}{4}.$

$\square$

**(b)** Les variables $Z_{1},...,Z_{n}$ sont mutuellement indépendantes d'après la question 8(a); la variance d'une somme de variables indépendantes est donc la somme des variances. Avec $V (aX) =$
$a^{2}V (X)$ appliqué à $a = 1/n$ :

$V \bigl(Z_{n}\bigr) = \frac{1}{n^{2}} V \Bigl(\sum_{k=1}^{n}Z_{k}\Bigr) = \frac{1}{n^{2}} \sum_{k=1}^{n}V (Z_{k}) = \frac{1}{n^{2}} \sum_{k=1}^{n}p_{k}(1 - p_{k}) = \frac{1}{n} \times \Bigl(\frac{1}{n} \sum_{k=1}^{n}p_{k}(1 - p_{k})\Bigr),$

en utilisant $V (Z_{k}) = p_{k}(1 - p_{k})$ pour une Bernoulli.
$v \rightarrow$ P $o_{\frac{\pi}{4}}$ so $\bigl($ n $1$ s$-v_{k \frac{\pi}{4}}\bigr)=$. P $pa_{k}$ r $($ l $1$ e$-$ th $p$ é $o_{k}$ r$)$ è.mCeomdemCees $pà_{k}$ ro $\rightarrow$, $\pi/4$ et que $t \mapsto t(1 - t)$ est continue sur $\mathbb{R}$, on a

$k$
$\frac{1}{n} \sum_{k=1}^{n}v_{k} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{\pi}{4} \Bigl(1 - \frac{\pi}{4}\Bigr) \approx 0,1685.$

Cette suite étant convergente donc bornée, et $\frac{1}{n} \rightarrow 0$, le produit tend vers $0$ :

$V \bigl(Z_{n}\bigr) = \frac{1}{n} \times \Bigl(\frac{1}{n} \sum_{k=1}^{n}v_{k}\Bigr) -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0.$

$\square$

**Remarque.** Les deux résultats se lisent ensemble : la moyenne empirique $Z_{n}$ a une espérance qui
nd vers $\pi/4$ et une variance qui tend vers $0$. L'inégalité de Bienaymé-Tchebychev montre alors que
$\frac{te}{Z} 2$
$n$ converge en probabilité vers $\pi/4$ : en tirant $n$ points entiers au hasard dans les carrés $-k,k$
( $k = 1,...,n$) et en comptant la proportion de ceux qui tombent dans le disque correspondant, on
obtient un estimateur de $\pi/4$, donc une méthode de Monte-Carlo pour approcher $\pi$. C'est la clef
de voûte du problème 1 : la même constante a été atteinte par une intégrale (partie A), par un
dénombrement (partie B) et par une expérience aléatoire (partie C).

**Comme aire du correcteur.** L'expression « moyenne empirique » doit être définie en tête
$\frac{nt}{Z}$
de réponse : $n = \frac{1}{n} \sum_{k=1}^{n} Z_{k}$. Sans cette ligne, le reste du raisonnement est illisible.

En (a), aucun piège autre que l'oubli mentionner que les $Z_{k}$ ne sont pas identiquement
$\frac{de}{Z}$
distribuées : on ne peut donc pas écrire $E( n) = p$, il faut passer par la moyenne des $p_{k}$ — et
c'est exactement pour cela que l'énoncé offre le théorème de Cesàro. Une copie qui écrit « $E(Z_{n}) =$
$E(Z_{1}) = \pi/4$ » commet une double faute.
En (b), l'indépendance est indispensable pour écrire $V (\sum Z_{k}) = \sum V (Z_{k})$; elle doit être citée
en renvoyant à la question 8(a). Deuxième vigilance : le facteur $1/n^{2}$, et non $1/n$, devant la somme.
Troisième : la conclusion. La limite n'est pas $\frac{\pi}{4}(1-\frac{\pi}{4})$ mais bien $0$ — le théorème de Cesàro s'applique
à $\frac{1}{n} \sum v_{k}$, qu'il reste ensuite à multiplier par $\frac{1}{n}$. Confondre les deux est l'erreur dominante de la
question et fait manqu tout l'intérêt statistique du résultat : c'est précisément l'annulation de
$\frac{er}{Z}$
la variance qui fait de $n$ un bon estimateur. Enfin, une copie qui, comme la remarque ci-dessus,
conclut sur la méthode de Monte-Carlo montre qu'elle a compris l'architecture du problème; ce n'est
pas exigé, mais c'est le genre de recul qui distingue une très bonne copie.
## Problème 2 — Partie A : matrices de carré nul

On étudie les matrices $A \in \mathcal{M}_{n}(\mathbb{R})$ telles que $A^{2} = O_{n}$.

**Question 1**

**Stratégie.** (a) Trois produits matriciels à mener, la question précisant « sans justifier » : on
peut donner le résultat, mais un calcul rapide au brouillon reste indispensable. (b) On part d'un
vecteur propre et on applique $A$ une seconde fois. (c) Le plus efficace n'est pas le théorème spectral
mais l'identité $tr(A^{\top}A) = \sum_{ij}^{2}a$ .

**Rédaction.** $\bigl( \bigr)$
$-2 4$
**(a)** Calculons. Pour $S =$ :
$-1 2$

$S2 = \bigl(\left(--12\right)\left(--22\right) ++ 42\left(--11\right) \left(--21\right)\left(44\right) ++ 42\left(22\right)\bigr) = \bigl(24 -- 24 --48 ++ 48\bigr) = O_{2}.$

Pour $T = \left(\left(028 001 000\right)\right)$, la troisième ligne de $T^{2}$ vaut $8L_{1}(T) + 1 \cdot L_{2}(T) + 0 \cdot L_{3}(T) = 8(0,0,0) +$

$(2,0,0) = (2,0,0) /= (0,0,0)$, donc $T^{2} /= O_{3}$ (on trouve $T^{2} = \left(\left(002 000 000\right)\right)$, et d'ailleurs $T^{3} = O_{3}$).

Pour $U = \left(\left(000 ---141 1446\right)\right)$, la $i$-ème ligne de $U^{2}$ vaut $0\cdot L_{1}(U)+u_{i2}L_{2}(U)+u_{i3}L_{3}(U)$ avec $L_{2}(U) =$

$4(0(,0-,-41,1,64\right)$ e $=$ t $L_{3}0(,U4,)-=16(0+,-10,,4-)$, $4,$ s $1$ o $6$ it$) u=_{i2}(0(0,,-04,,01)6$;$)$ p $+$ ou $ur_{i3}(i0,=-12,4$:$)$;$-$ p $4$ o $(0$ u$,$ r$-i4=,161)$ : $+-116\left(00,,--41,,146)) =+$
$(0,16,-64) + \left(0,-16,64\right) = \left(0,0,0)$; pour $i = 3$ : identique à $i = 1$, nul. Donc $U^{2} = O_{3}$.

Sont de carré nul : $S$ et $U. T$ ne l'est pas.

$\square$
**(b)** Soit $A \in \mathcal{M}_{n}(\mathbb{R})$ telle que $A^{2} = O_{n}$, et soit $\lambda$ une valeur propre de $A$. Par définition, il existe
$X \in \mathcal{M}_{n,1}(\mathbb{R})$, $X /= 0$, tel que $AX = \lambda X$. Multiplions à gauche par $A$ :

$A^{2}X = A(\lambda X) = \lambda AX = \lambda(\lambda X) = \lambda^{2}X.$

Or $A^{2} = O_{n}$, donc $A^{2}X = 0$. Ainsi $\lambda^{2}X = 0$ avec $X /= 0$, ce qui impose $\lambda^{2} = 0$, donc

$\lambda = 0 :$ la seule valeur propre possible d'une matrice de carré nul est $0.$

$\square$
**(c)** Soit $A \in \mathcal{M}_{n}(\mathbb{R})$ symétrique ( $A^{\top} = A$) telle que $A^{2} = O_{n}$. Alors

$A^{\top}A = AA = A^{2} = O_{n},$ donc $tr\bigl(A^{\top}A\bigr) = 0.$

Or, en notant $A = (a_{ij})$, le coefficient diagonal d'indice $j$ de $A^{\top}A$ vaut $\sum_{i=1}^{n}(A^{\top})_{ji}a_{ij} = \sum_{i=1}^{n} a_{ij}^{2}$,
d'où
$tr\bigl(A^{\top}A\bigr) = \sum_{j=1 i=1}^{n n}\sum^{2}a_{ij}.$

C'est une somme de carrés de réels, nulle : chacun de ses termes est donc nul, soit $a_{ij} = 0$ pour tous
$i,j$. Ainsi
$A = O_{n}.$
$\square$

**Remarque.** Variante par le théorème spectral : $A$ symétrique réelle est diagonalisable, donc semblable à la matrice diagonale $D$ de ses valeurs propres; celles-ci sont toutes nulles d'après (b), donc
$D = O_{n}$ et $A = PDP^{-1} = O_{n}$. Les deux rédactions sont recevables; la première a l'avantage de
n'utiliser aucun théorème lourd.

**Commentaire du correcteur.** En (a), l'énoncé dispense de justifier mais pas de calculer juste.
Le piège est $T$ : elle est triangulaire inférieure stricte, donc nilpotente, et beaucoup de candidats
concluent « nilpotente $\Rightarrow$ carré nul », ce qui est faux — son indice de nilpotence est $3$. Réciproquement
$U$, qui n'a rien de triangulaire, est bien de carré nul : l'apparence ne décide de rien, seul le produit
tranche. On remarquera que $U$ est de rang $1$ et de trace nulle, ce qui est la caractérisation des
matrices de rang $1$ et de carré nul.
En (b), la faute la plus fréquente est d'oublier la condition $X /= 0$ : sans elle, l'égalité $\lambda^{2}X = 0$
n'entraîne rien. C'est pourtant le seul point de la démonstration. Autre erreur : raisonner sur le
polynôme caractéristique et invoquer « $X^{2}$ annulateur donc les valeurs propres sont racines de $X^{2}$ »
— c'est correct, mais suppose connu le résultat sur les racines des polynômes annulateurs; l'argument
direct ci-dessus est plus sûr et tient en deux lignes.
En (c), l'erreur classique est de croire que l'implication vaut sans l'hypothèse de symétrie : la
matrice $S$ de la question (a) est de carré nul et non nulle — elle n'est simplement pas symétrique.
Il faut donc que la symétrie serve explicitement quelque part; dans la rédaction proposée, elle sert à
transformer $A^{\top}A$ en $A^{2}$. Attention aussi à ne pas écrire « $A^{2} = O$ donc $A = O$ » par « racine carrée
» : l'anneau des matrices possède des diviseurs de zéro, c'est précisément l'objet du problème.

**Question 2**

**Stratégie.** (a) Cas triviaux. (b) La négation de « $A^{2} = O_{2}$ » signifie que l'application $X \mapsto A^{2}X$
n'est pas nulle. (c) Le cœur : montrer que $(X,AX,A^{2}X)$ est libre en multipliant successivement
une relation de liaison par $A^{2}$ puis par $A$; trois vecteurs libres dans un espace de dimension $2$ :
contradiction.

**Rédaction.**
**(a)** Supposons $m < 3$, c'est-à-dire $m \in \{1,2\}$.
— Si $m = 1$ : $A^{1} = O_{2}$, donc $A = O_{2}$ et $A^{2} = O_{2} \times O_{2} = O_{2}$.
— Si $m = 2$ : $A^{2} = O_{2}$, c'est exactement la conclusion voulue.

Dans les deux cas,
$m < 3 =\Rightarrow A^{2} = O_{2}.$

$\square$

**(b)** Supposons $m = 3$ (donc $A^{3} = O_{2}$) et raisonnons par l'absurde en supposant $A^{2} /= O_{2}$. Notons
$E_{1},E_{2}$ les colonnes de la base canonique de $\mathcal{M}_{2,1}(\mathbb{R})$. Si l'on avait $A^{2}X = 0$ pour **tout** $X \in \mathcal{M}_{2,1}(\mathbb{R})$,
on aurait en particulier $A^{2}E_{1} = 0$ et $A^{2}E_{2} = 0$; or $A^{2}E_{j}$ est la $j$-ème colonne de $A^{2}$, donc toutes
les colonnes de $A^{2}$ seraient nulles et $A^{2} = O_{2}$, contrairement à l'hypothèse. Donc

$\exists X \in \mathcal{M}_{2,1}(\mathbb{R})$ tel que $A^{2}X /= 0.$

$\square$
**(c)** Fixons un tel $X$ et montrons que la famille $\mathcal{F} = (X,AX,A^{2}X)$ est libre dans $\mathcal{M}_{2,1}(\mathbb{R})$. Soient
$\alpha,\beta,\gamma \in \mathbb{R}$ tels que
$\alpha X + \beta AX + \gamma A^{2}X = 0.$ ( $\star$)

Remarquons d'abord que $A^{3} = O_{2}$ entraîne $A^{4} = A \cdot A^{3} = O_{2}$.
**Étape 1.** Multiplions $(\star)$ à gauche par $A^{2}$ :

$\alpha A^{2}X + \beta A^{3}X + \gamma A^{4}X = 0 =\Rightarrow \alpha A^{2}X + 0 + 0 = 0 =\Rightarrow \alpha A^{2}X = 0.$

Comme $A^{2}X /= 0$, il vient $\alpha = 0$.
**Étape 2.** La relation $(\star)$ devient $\beta AX + \gamma A^{2}X = 0$. Multiplions-la à gauche par $A$ :

$\beta A^{2}X + \gamma A^{3}X = 0 =\Rightarrow \beta A^{2}X = 0 =\Rightarrow \beta = 0.$

**Étape 3.** Il reste $\gamma A^{2}X = 0$ avec $A^{2}X /= 0$, donc $\gamma = 0$.
La famille $\mathcal{F}$ est donc libre. Mais $\mathcal{M}_{2,1}(\mathbb{R})$ est un $\mathbb{R}$-espace vectoriel de dimension $2$, et toute
famille libre y compte au plus $2$ vecteurs : une famille libre de $3$ vecteurs est impossible. **Contradiction.**
L'hypothèse $A^{2} /= O_{2}$ est donc absurde. En conjuguant avec (a) :

$\forall A \in \mathcal{M}_{2}(\mathbb{R}), \forall m \in \{1,2,3\}, A^{m} = O_{2} =\Rightarrow A^{2} = O_{2}.$

$\square$

**Commentaire du correcteur.** La question 2(b) est courte mais doit être argumentée : dire «
$A^{2} /= O_{2}$ donc il existe $X$ avec $A^{2}X /= 0$ » sans preuve, c'est utiliser sans le nommer le fait qu'une
matrice est nulle si et seulement si l'application linéaire canoniquement associée l'est. Le passage
par les colonnes de la base canonique rend l'argument incontestable en deux lignes.
La question 2(c) est le sommet technique du problème 2, et l'ordre des multiplications y est tout.
Il faut multiplier par la **plus haute** puissance d'abord ( $A^{2}$), qui annule les deux derniers termes et
isole $\alpha$; puis descendre à $A$; puis rien. Multiplier par $A$ d'abord laisse deux inconnues et ne conclut

pas. Erreur récurrente : oublier de justifier $A^{4} = O_{2}$ (ou plus généralement $A^{k} = O_{2}$ pour $k \geq 3$)
avant de l'utiliser. Autre erreur : conclure la contradiction en disant « $3 > 2$ donc la famille est liée
» sans avoir énoncé le théorème sous-jacent (dans un espace de dimension $p$, toute famille de plus
de $p$ vecteurs est liée) — c'est ce théorème qui est le ressort de la question. Signalons enfin que le
résultat est spécifique à la taille $2$ : la matrice $T$ de la question 1(a) vérifie $T^{3} = O_{3}$ et $T^{2} /= O_{3}$,
ce qui montre que l'énoncé de la question 2 tomberait en défaut en dimension $3$. Une copie qui le
remarque prouve qu'elle a compris le rôle de l'hypothèse.

**Question 3**

**Stratégie.** Le produit $NM$ élevé au cube fait apparaître $(MN)^{2}$ par « télescopage » : $(NM)^{3} =$
$N(MN)^{2}M$. On conclut par la question 2 avec $m = 3$.
**Rédaction.** Soient $M,N \in \mathcal{M}_{2}(\mathbb{R})$ telles que $(MN)^{2} = O_{2}$. Posons $B = NM$. Par associativité
du produit matriciel, en regroupant les facteurs autrement :

$B^{3} = (NM)(NM)(NM) = N (MN)(MN)M = N (MN)^{2} M = N O_{2} M = O_{2}.$

Ainsi $B \in \mathcal{M}_{2}(\mathbb{R})$ vérifie $B^{m} = O_{2}$ avec $m = 3 \in \{1,2,3\}$. D'après la question 2, $B^{2} = O_{2}$,
c'est-à-dire

$\bigl((MN)^{2} = O_{2}\bigr) =\Rightarrow \bigl((NM)^{2} = O_{2}\bigr)$ pour toutes $M,N \in \mathcal{M}_{2}(\mathbb{R}).$

Par symétrie des rôles de $M$ et $N$, l'implication réciproque vaut également : $(MN)^{2} = O_{2}$ si et
seulement si $(NM)^{2} = O_{2}$. $\square$

**Commentaire du correcteur.** Question très rentable dès lors qu'on a vu le regroupement.
L'écriture $(NM)^{3} = N(MN)^{2}M$ doit être posée soigneusement : on écrit six facteurs $N M N M N M$
et on les regroupe en $N (MN)(MN)M$. Deux erreurs à éviter. La première est de croire que $MN$ et
$NM$ commutent ou sont égales : elles ne le sont pas en général, et le problème n'aurait aucun intérêt
si elles l'étaient. La seconde est d'essayer $(NM)^{2} = N(MN)M$ — c'est vrai, mais on ne peut rien
en tirer : $MN$ n'est pas nulle, seul son carré l'est. C'est bien le cube qu'il faut former, et c'est ce qui
explique pourquoi l'énoncé a pris la peine, en question 2, d'inclure la valeur $m = 3$ dans l'ensemble
$\{1,2,3\}$ : la question 2 a été construite exactement pour servir ici. Une copie qui explicite ce lien («
la question 2 s'applique avec $m = 3$ ») fait la démonstration attendue; une copie qui recommence
le raisonnement de la question 2 sur $B$ perd du temps sans gagner de crédit.
## Problème 2 — Partie B : endomorphisme de $\mathbb{R}$ de carré nul
$3$

On fixe $u \in \mathcal{L}(\mathbb{R}^{3})$ tel que $u^{2} = 0$, et l'on cherche une base $\mathcal{B}$ et $\epsilon \in \{0,1\}$ tels que

$Mat_{\mathcal{B}}(u) = \left(\left(000 000 00\epsilon\right)\right).$

**Question 4**

**Stratégie.** Cas dégénéré : la matrice d'une application nulle est nulle dans n'importe quelle base.

**Rédaction.** Supposons $u = 0$ (l'endomorphisme nul). Soit $\mathcal{B} = (b_{1},b_{2},b_{3})$ une base quelconque
de $\mathbb{R}^{3}$ — par exemple la base canonique. Pour tout $j$, $u(b_{j}) = 0$, donc la $j$-ème colonne de $Mat_{\mathcal{B}}(u)$
est nulle. Ainsi $\left(0 0 0\right)$

$Mat_{\mathcal{B}}(u) = O_{3} = \left(00 00 00\right),$

qui est bien de la forme voulue avec $\epsilon = 0$ :

$u = 0 =\Rightarrow$ toute base $\mathcal{B}$ convient, avec $\epsilon = 0.$

(Notons au passage que $u = 0$ vérifie bien $u^{2} = 0$ : ce cas fait partie de l'étude.) $\square$

**Commentaire du correcteur.** Question de démarrage, à ne surtout pas sauter : elle vaut des
points et elle est indispensable à la complétude de la démonstration finale — sans elle, la valeur
$\epsilon = 0$ ne serait jamais atteinte et l'énoncé « il existe $\epsilon \in \{0,1\}$ » serait faux. L'unique faute possible
est de croire qu'il faut exhiber une base particulière : l'intérêt de ce cas est justement que toutes les
bases conviennent, et il faut le dire.

**Question 5**

**Stratégie.** (a) Prendre $a$ tel que $u(a) /= 0$ (possible car $u /= 0$) et montrer par l'absurde que
$(u(a),a)$ ne peut pas être liée : la colinéarité, composée avec $u$, contredirait $u^{2} = 0$. (b) Théorème
de la base incomplète. (c) Lecture directe des coordonnées : les vecteurs $a$ et $u(a)$ sont eux-mêmes
des vecteurs de la base $\mathcal{A}$.

**Rédaction.**
**(a)** Comme $u /= 0$, il existe $a \in \mathbb{R}^{3}$ tel que $u(a) /= 0$. Montrons que la famille $(u(a),a)$ est libre.

Supposons par l'absurde qu'elle soit liée. Une famille de deux vecteurs est liée si et seulement si
ses vecteurs sont colinéaires; comme $u(a) /= 0$, cela signifie qu'il existe $\lambda \in \mathbb{R}$ tel que $a = \lambda u(a)$.
Appliquons $u$ à cette égalité, en utilisant sa linéarité :

$u(a) = u\bigl(\lambda u(a)\bigr) = \lambda u^{2}(a) = \lambda \cdot 0 = 0,$

ce qui contredit $u(a) /= 0$. La famille est donc libre :

$\exists a \in \mathbb{R}^{3}$ tel que $(u(a),a)$ soit une famille libre de $\mathbb{R}^{3}.$

$\square$
**(b)** La famille $(u(a),a)$ est une famille libre de l'espace vectoriel $\mathbb{R}^{3}$, qui est de dimension finie
$3$. D'après le théorème de la base incomplète, toute famille libre d'un espace de dimension finie peut
être complétée en une base de cet espace, à l'aide de vecteurs choisis dans une base quelconque de
l'espace. Il existe donc $e \in \mathbb{R}^{3}$ tel que

$\mathcal{A} = (u(a),a,e)$ soit une base de $\mathbb{R}^{3}.$

(La famille comportant $3 = dim\mathbb{R}^{3}$ vecteurs, il suffit d'un seul vecteur supplémentaire.) $\square$
**(c)** Par définition des coordonnées dans la base $\mathcal{A} = (u(a),a,e)$, tout $x \in \mathbb{R}^{3}$ s'écrit de manière
unique $x = x_{1}u(a) + x_{2}a + x_{3}e$, et $x_{1}$ désigne la première coordonnée de $x$ dans $\mathcal{A}$.
Or le vecteur $a$ est le deuxième vecteur de la base $\mathcal{A}$ : il s'écrit

$a = 0 \cdot u(a) + 1 \cdot a + 0 \cdot e,$

et par unicité de la décomposition, ses coordonnées dans $\mathcal{A}$ sont $(0,1,0)$. De même, le vecteur $u(a)$
est le premier vecteur de $\mathcal{A}$ :
$u(a) = 1 \cdot u(a) + 0 \cdot a + 0 \cdot e,$

donc ses coordonnées sont $(1,0,0)$. On en déduit

$a_{1} = 0$ et $\bigl(u(a)\bigr)_{1} = 1.$

$\square$

**Commentaire du correcteur.** En 5(a), l'erreur la plus fréquente est de mal écrire la liaison :
une famille $(v,w)$ liée avec $v /= 0$ donne $w \in Vect(v)$, soit $w = \lambda v$ ; écrire au contraire $u(a) = \lambda a$
conduit à $0 = u^{2}(a) = \lambda u(a)$ donc $\lambda = 0$ donc $u(a) = 0$ — le raisonnement aboutit quand même, mais
seulement parce qu'on a supposé implicitement $a /= 0$. La rédaction proposée évite cette subtilité.
Autre point : il faut d'abord obtenir $a$ (grâce à $u /= 0$) avant de raisonner sur lui; une copie qui part
d'un $a$ quelconque ne démontre rien.
En 5(b), le nom du théorème est attendu : « théorème de la base incomplète ». On peut aussi
r $V$ baa $e$ is $c$ seo $t$. $($ n $u$ Cn $($ ee $a$ rt$)$ t$,$ ea $a$ i$)$ vn,asrilaia:nf $V$ atme $ec$ ei $t$ lsl $($ te $u$ p $\left(au$ a$)$ r $(,$ f $a$ a $a\right)$ i$,$ t $a$ eem$,$ s $e$ te$)$ nuetnsrtepcllieabvnrae,b,dldeo.onncc,stcroimctpemtaenntt $3$ invcelcutseudrasnesn $\mathbb{R}d^{3}$ im; eennsicohnoi $3$ si,ssca'enstt $e$ un $\in/$ e

En 5(c), le piège est purement notationnel et il est redoutable : $a_{1}$ ne désigne pas « le premier
vecteur $a$ » mais la première coordonnée du vecteur $a$ dans la base $\mathcal{A}$, et l'ordre des vecteurs de
$\mathcal{A}$ place $u(a)$ en première position et $a$ en deuxième. D'où $a_{1} = 0$ et $(u(a))_{1} = 1$, et non l'inverse.
Beaucoup de copies inversent, ce qui contamine toute la question 6 (le rang de $\varphi$ et surtout la matrice
finale). Un candidat prudent réécrit explicitement les deux décompositions comme ci-dessus.

**Question 6**

**Stratégie.** (a) Montrer la surjectivité de $\varphi$ en exhibant deux antécédents de $(1,0)$ et $(0,1)$ — les
vecteurs $u(a)$ et $a$ eux-mêmes conviennent grâce à 5(c); puis théorème du rang. (b) Liberté testée
en appliquant $\varphi$ à une relation de liaison. (c) Vérifier que $\varphi(u(e^{\prime})) = (0,0)$, donc $u(e^{\prime}) \in Ker\varphi =$
$Vect(e^{\prime})$, puis éliminer le facteur par $u^{2} = 0$. (d) Écrire les trois colonnes.

**Rédaction.** $3 2 \bigl( \bigr)$
e $Im$ sp $($ a **(** $\varphi$ c **a**$)$ e**)**. dLe'a $\mathbb{R}$ p $p^{2}$,licdaotniocn $rg\varphi(\varphi:)\mathbb{R}\leq\rightarrow2$. $\mathbb{R}$ Mo,n $x$ tr $\mapsto$ ons $x$ l$'^{1}$ é$,$ g $u$ a $($ li $x$ t$)é^{1}$ e,nesetxhliinbéaanitred(eaudxmvies)c.teSuorns iimndaégpeenesdtanutns sdoaunss-

Image de $a$. D'après 5(c), $a_{1} = 0$ et $u(a)_{1} = 1$, donc

$\varphi(a) = \bigl(a_{1}, u(a)_{1}\bigr) = (0,1).$

sontImnualgleesd,een $u($ p $a$ a$)$ r.tOicnulaier $u($ l $a$ a$)p_{1}$ r $=$ em $1$ ièdr'eap:r $\bigl($ è $u$ s $($ 5 $u$ ( $($ c $a$)$)$,$)$ e $\bigr)$ t $u=\bigl(u0($. $a$ D$)\bigr)$ on $=$ c $u^{2}(a) = 0$, dont toutes les coordonnées

$1$
$\varphi\bigl(u(a)\bigr) = \bigl(u(a)_{1}, u(u(a))_{1}\bigr) = (1,0).$

Ainsi $Im(\varphi)$ contient $(1,0)$ et $(0,1)$, donc contient $Vect\bigl((1,0),(0,1)\bigr) = \mathbb{R}^{2}$. D'où $Im(\varphi) = \mathbb{R}^{2}$ et

$rg(\varphi) = dim\mathbb{R}^{2} = 2.$

Le théorème du rang appliqué à $\varphi \in \mathcal{L}(\mathbb{R}^{3},\mathbb{R}^{2})$ donne alors

$dimKer(\varphi) = dim\mathbb{R}^{3} - rg(\varphi) = 3 - 2 = 1.$

$rg(\varphi) = 2$ et $Ker(\varphi)$ est une droite vectorielle de $\mathbb{R}^{3}.$

$\square$

**(b)** Soit $e^{\prime}$ un vecteur directeur de la droite $Ker(\varphi)$; en particulier $e^{\prime} /= 0$, $Ker(\varphi) = Vect(e^{\prime})$ et
$\varphi(e^{\prime}) = (0,0)$. Montrons que $\mathcal{B} = (u(a),e^{\prime},a)$ est libre. Soient $\alpha,\beta,\gamma \in \mathbb{R}$ tels que

$\alpha u(a) + \beta e^{\prime} + \gamma a = 0.$

Appliquons $\varphi$, qui est linéaire, et utilisons les trois images calculées ci-dessus :

$\alpha\varphi\bigl(u(a)\bigr) + \beta \varphi(e^{\prime}) + \gamma \varphi(a) = \alpha(1,0) + \beta(0,0) + \gamma(0,1) = (\alpha,\gamma) = \varphi(0) = (0,0).$

Donc $\alpha = 0$ et $\gamma = 0$. Il reste $\beta e^{\prime} = 0$ avec $e^{\prime} /= 0$, donc $\beta = 0$.
La famille $\mathcal{B}$ est libre et compte $3 = dim\mathbb{R}^{3}$ vecteurs : c'est une base.

$\mathcal{B} = (u(a),e^{\prime},a)$ est une base de $\mathbb{R}^{3}.$

**(c)** Comme $e^{\prime} \in Ker(\varphi)$, on a $\varphi(e^{\prime}) = \bigl(e_{1}^{\prime},u(e^{\prime})_{1}\bigr) = (0,0)$, donc en particulier $\square$

$u(e^{\prime})_{1} = 0.$

Calculons alors $\varphi\bigl(u(e^{\prime})\bigr)$ :

$\varphi\bigl(u(e^{\prime})\bigr) = \Bigl(u(e^{\prime})_{1}, \bigl(u(u(e^{\prime}))\bigr)_{1}\Bigr) = \Bigl(0, \bigl(u^{2}(e^{\prime})\bigr)_{1}\Bigr) = (0,0),$

car $u^{2} = 0$. Donc $u(e^{\prime}) \in Ker(\varphi) = Vect(e^{\prime})$ : il existe $\mu \in \mathbb{R}$ tel que $u(e^{\prime}) = \mu e^{\prime}$.

Appliquons $u$ à cette relation :

$0 = u^{2}(e^{\prime}) = u\bigl(\mu e^{\prime}\bigr) = \mu u(e^{\prime}) = \mu \cdot \mu e^{\prime} = \mu^{2}e^{\prime}.$

Comme $e^{\prime} /= 0$, il vient $\mu^{2} = 0$ donc $\mu = 0$, et par conséquent

$u(e^{\prime}) \in Ker(\varphi)$ et $u(e^{\prime}) = 0.$

$\square$

**(d)** Écrivons la matrice de $u$ dans la base $\mathcal{B} = (u(a),e^{\prime},a)$, colonne par colonne : la $j$-ème colonne
conti $\bigl($ ent le $\bigr)$ s coo $r_{2}$ données, dans $\mathcal{B}$, de l'image du $j$-ème vecteur de $\mathcal{B}$.

——— $uuu\left(aeu^{\prime}\right)(a==) 10=\cdot$ d $uu$' $($ a $a$ p $()a$ rè $+)$ s $=0$ (c $\cdot0$) $e$:$:_{\prime} +$ ccoo $0$ oorr $\cdot$ dd $a$ oonn:nncééoeeossrd $\left(0$ o $0,$ n$,00$ n$,,$ é $00$ e $\right)$ s.. $(1,0,0)$.

D'où $\left(0 0 1\right)$

$Mat_{\mathcal{B}}(u) = \left(00 00 00\right),$

qui est bien de la forme annoncée avec $\epsilon = 1$.
En rassemblant avec la question 4 (cas $u = 0$, qui fournit $\epsilon = 0$), on a démontré le résultat
annoncé en tête de partie :

Pour tout endomorphisme $u$ d $\left($ e $0\mathbb{R}^{3}0$ te $\epsilon$ l $\right)$ que $u^{2} = 0$, il existe une base $\mathcal{B}$ de $\mathbb{R}^{3}$ et

$\epsilon \in \{0,1\}$ tels que $Mat_{\mathcal{B}}(u) = \left(00 00 00\right)$; $\epsilon = 0$ si et seulement si $u = 0$.

$\square$

$\mathcal{B} = (u(a), e^{\prime}, a)$
$a u u(a) u 0 Im(u) = Vect\bigl(\bigl(u(a)\bigr) \prime\bigr)$

$Ker(u) = Vect u(a),e$

$\prime u$
$e 0$
**chaîne engendrée par** $a$**, plus** $e^{\prime}$

**Figure 6** – Structure d'un endomorphisme de $\mathbb{R}^{3}$ de carré nul non nul : une seule « chaîne »
$a \mapsto u(a) \mapsto 0$ de longueur $2$, complétée par un vecteur $e^{\prime}$ du noyau. On a alors $rg(u) = 1$ et $Ker(u)$
est un plan contenant $Im(u)$.

**Remarque.** La condition $u^{2} = 0$ équivaut à $Im(u) \subseteq Ker(u)$. Le théorème du rang donne alors
$rg(u) \leq dimKer(u) = 3 - rg(u)$, soit $rg(u) \leq 3/2$, donc $rg(u) \in \{0,1\}$ : on retrouve la dichotomie
$\epsilon = 0$ (rang $0$) / $\epsilon = 1$ (rang $1$) sans aucun calcul. Cette remarque n'est pas exigée par l'énoncé,
mais elle éclaire l'ensemble de la partie B.

**Commentaire du correcteur.** La question 6(a) demande deux choses : le rang, puis la dimension du noyau. Pour le rang, la voie la plus sûre est d'exhiber deux antécédents, comme ci-dessus;
on peut aussi dire « $\varphi$ est surjective ». L'erreur classique est de calculer $\varphi(u(a)) = (1,0)$ en oubliant
que la seconde coordonnée fait intervenir $u(u(a)) = u^{2}(a) = 0$ et non $u(a)$ : c'est là que $u^{2} = 0$ sert
pour la première fois dans cette question. Pour le noyau, le théorème du rang doit être invoqué nommément, avec la bonne dimension de départ ( $3$, celle de l'espace source); une inversion source/but
conduit à $dimKer = 2 - 2 = 0$, absurde puisqu'une application de $\mathbb{R}^{3}$ dans $\mathbb{R}^{2}$ ne peut pas être
injective.
En 6(b), le geste attendu — appliquer $\varphi$ à la relation de liaison — est exactement le même
qu'en question 2(c) du problème (appliquer une application bien choisie à une combinaison nulle
pour tuer sélectivement des termes). Le fait que $\varphi(e^{\prime}) = (0,0)$ soit nul est ce qui permet de faire
disparaître $\beta$ à la première étape et de le récupérer ensuite; c'est aussi ce qui explique pourquoi
l'énoncé introduit $\varphi$ plutôt que de raisonner directement. Attention à l'ordre des vecteurs : l'énoncé
impose $\mathcal{B} = (u(a),e^{\prime},a)$, avec $e^{\prime}$ au milieu — ordre différent de $\mathcal{A}$, et c'est cet ordre précis qui produit
la matrice $E_{13}$ en 6(d). Une copie qui range $\mathcal{B} = (u(a),a,e^{\prime})$ obtiendra $E_{12}$, matrice non conforme à
l'énoncé.
En 6(c), la double conclusion doit être nettement séparée : d'abord $u(e^{\prime}) \in Ker\varphi$ (par le calcul
de $\varphi(u(e^{\prime}))$), ensuite $u(e^{\prime}) = 0$ (en écrivant $u(e^{\prime}) = \mu e^{\prime}$ et en appliquant $u$). Sauter la première étape
en écrivant directement $u(e^{\prime}) = \mu e^{\prime}$ n'est pas justifié. Le raccourci « $u(e^{\prime}) \in Ker(u)$ donc $u(e^{\prime}) = 0$
» est faux : $Ker(u)$ n'est pas réduit à $\{0\}$, il est même de dimension $2$ ici.

En 6(d), la seule difficulté est de ne pas se tromper de base pour exprimer les images : les
coordonnées doivent être prises dans $\mathcal{B}$, pas dans $\mathcal{A}$. Et il faut penser à conclure en réunissant avec
le cas $u = 0$ de la question 4 : c'est cette réunion, et elle seule, qui démontre l'énoncé « il existe
$\epsilon \in \{0,1\}$ » annoncé au début de la partie.
## Problème 2 — Partie C : avec un dé

Un enfant lance un dé équilibré à six faces jusqu'à obtenir six fois la face $6$. Pour $i \in 1,6$, $X_{i}$
compte les lancers « perdus » précédant le $i$-ème six (c'est-à-dire situés entre le $(i - 1)$-ème et le
$i$-ème six).

$1 6 3 4 5 6 1 6 2 3 6 6 1 5 3 6$

$X_{1}=1 X_{2}=3 X_{3}=1 X_{4}=2 X_{5}=0 X_{6}=3$

**Figure 7** – L'exemple de l'énoncé : la partie s'arrête au sixième « $6$ » (cases grisées). Chaque $X_{i}$
compte les lancers strictement compris entre deux six consécutifs; il peut valoir $0$ (cas de $X_{5}$, deux
six consécutifs).

**Question 7**

**Stratégie.** Chaque $X_{i}$ compte les échecs précédant un succès de probabilité $1/6$ : c'est une
variable géométrique décalée de $1$. On en déduit la loi, puis espérance et variance par translation.
Pour (b), invoquer l'indépendance des lancers et l'absence de mémoire du dé.

**Rédaction.**
**(a)** Notons $G_{1}$ le rang du premier six, c'est-à-dire le numéro du lancer où apparaît le premier
six. Les lancers étant indépendants et chacun donnant un six avec probabilité $p = \frac{1}{6}$ (dé équilibré à
six faces), $G_{1}$ suit la loi géométrique de paramètre $\frac{1}{6}$ : $G_{1}(\Omega) = \mathbb{N}^{\ast}$ et

$\forall k \in \mathbb{N}^{\ast}, P(G_{1} = k) = \bigl(\frac{5}{6}\bigr)^{k-1} \times \frac{1}{6}.$

Or $X_{1}$ est le nombre de lancers avant le premier six, donc $X_{1} = G_{1} - 1$, et $X_{1}(\Omega) = \mathbb{N}$. Pour $n \in \mathbb{N}$,

$P(X_{1} = n) = P(G_{1} = n + 1) = \bigl(\frac{5}{6}\bigr)^{n} \times \frac{1}{6}.$

$\forall n \in \mathbb{N}, P(X_{1} = n) = \frac{1}{6} \bigl(\frac{5}{6}\bigr)^{n} .$

(On vérifie que c'est bien une loi de probabilité : $\sum_{n\geq0} \frac{1}{6} \bigl(\frac{5}{6}\bigr)^{n} = \frac{1}{6} \times \frac{1}{1-5/6} = \frac{1}{6} \times 6 = 1$, la série

géométrique convergeant car $\vert\frac{5}{6}\vert < 1$.)

Espérance et variance s'en déduisent par translation. Pour la loi géométrique de paramètre $p$,
$E(G_{1}) = \frac{1}{p}$ et $V (G_{1}) = \frac{1-p}{p^{2}}$. Avec $p = \frac{1}{6}$ :

$E(G_{1}) = 6, V (G_{1}) = \frac{5/6}{1/36} = 30.$

Donc, par linéarité de l'espérance et invariance de la variance par translation,

$E(X_{1}) = E(G_{1}) - 1 = 5, V (X_{1}) = V (G_{1} - 1) = V (G_{1}) = 30.$

$E(X_{1}) = 5, V (X_{1}) = 30.$
$\square$

**(b)** Les lancers du dé sont mutuellement indépendants et identiquement distribués (dé équilibré,
relancé à l'identique). Chaque $X_{i}$ ne dépend que des lancers effectués strictement après le $(i-1)$-ème
six et jusqu'au $i$-ème six inclus : les six variables $X_{1},...,X_{6}$ sont donc déterminées par des blocs
de lancers disjoints, ce qui assure leur indépendance mutuelle. De plus, une fois le $(i - 1)$-ème six
obtenu, l'expérience redémarre à l'identique (le dé n'a pas de mémoire) : le nombre d'échecs avant
le six suivant suit la même loi que $X_{1}$.

$X_{1},X_{2},X_{3},X_{4},X_{5},X_{6}$ sont mutuellement indépendantes et de même loi que $X_{1},$ c'est-à-dire $P(X_{i} = n) = \frac{1}{6} \bigl(\frac{5}{6}\bigr)^{n} .$

En particulier $E(X_{i}) = 5$ et $V (X_{i}) = 30$ pour tout $i \in 1,6$. $\square$

**Commentaire du correcteur.** Tout se joue sur la distinction entre « rang du premier succès
» (loi géométrique, à valeurs dans $\mathbb{N}^{\ast}$) et « nombre d'échecs avant le premier succès » (à valeurs
dans $\mathbb{N}$). L'énoncé dit explicitement « nombre de lancers avant le premier six », et son exemple
lève toute ambiguïté : $X_{5} = 0$ est possible, donc $X_{1}(\Omega) = \mathbb{N}$ et non $\mathbb{N}^{\ast}$. L'erreur consistant à écrire
$P$ rqéu $($ de $X$ asc $t^{1}$ itoi $=$ onns $n$ 8e$)$ ne $=$ tim $9^{\frac{1}{6}}$ p, $\bigl($ o $o^{\frac{5}{6}}$ sù $\bigr)a^{n}Pn^{-}$ t $(^{1}X$ de $(_{i}$ dp $=$ oans $0$ cs$)$ e $E$ r $=($ « $X\frac{1}{6}à^{1}$ e$)$ ls'ta $=$ ilda $6$ eq)due'ausntnteliatvéapcrleuiansbtcrleaolûseut.eiLvua'sénentdounencleéaloopriaiegrntéitoeemCdé'ta:riileqlleulueerfs»auv:esisrlesfalaauutbssdoinolnneces

introduire $G_{1}$, dire pourquoi elle est géométrique (répétition indépendante d'épreuves de Bernoulli
de paramètre $1/6$ jusqu'au premier succès), et seulement ensuite écrire $X_{1} = G_{1} - 1$.

Sur la variance, rappelons que $V (X+c) = V (X)$ : le décalage ne change pas la variance, seulement
l'espérance. Une copie qui « corrige » la variance en $30 - 1$ ou $29$ se trompe.

En 7(b), l'énoncé demande de justifier « succinctement », mais deux affirmations sont attendues :
indépendance mutuelle et même loi. Se contenter de « elles sont indépendantes » perd la moitié de
la question; et l'argument d'indépendance doit reposer sur la disjonction des blocs de lancers, pas
sur une invocation vague de « l'absence de mémoire ».

**Question 8**

**Stratégie.** (a) Événements portant sur trois variables indépendantes : produit des probabilités.
(b) Union et non intersection : formule du crible (Poincaré) à deux termes.
prem **R** i **é** er **da** la **c** n **t** c **io** er **n** d**.** uDb'alopcrèdsolnanqeudeisrteicotnem7,enptouunr tsoixu)t. $i$, $P(X_{i} = 0) = \frac{1}{6} \bigl(\frac{5}{6}\bigr)^{0} = \frac{1}{6}$ (probabilité que le

**(a)** Les variables $X_{1},X_{4},X_{6}$ sont mutuellement indépendantes (question 7(b)), donc les événements $\{X_{1} = 0\}$, $\{X_{4} = 0\}$, $\{X_{6} = 0\}$ le sont aussi et

$P(X_{1} = X_{4} = X_{6} = 0) = P\bigl(\{X_{1} = 0\}\cap\{X_{4} = 0\}\cap\{X_{6} = 0\}\bigr) = P(X_{1} = 0)P(X_{4} = 0)P(X_{6} = 0) = \bigl(\frac{1}{6}\bigr)^{3} .$

$P(X_{1} = X_{4} = X_{6} = 0) = \frac{1}{216} \approx 4,63 \times 10^{-3}.$

$\square$

**(b)** Il s'agit ici d'une réunion. Par la formule du crible à deux événements,

$P\bigl(\{X_{2} = 0\} \cup \{X_{5} = 0\}\bigr) = P(X_{2} = 0) + P(X_{5} = 0) - P\bigl(\{X_{2} = 0\} \cap \{X_{5} = 0\}\bigr).$

Les variables $X_{2}$ et $X_{5}$ étant indépendantes, la dernière probabilité vaut $\frac{1}{6} \times \frac{1}{6} = \frac{1}{36}$. D'où

$P\bigl(\{X_{2} = 0\} \cup \{X_{5} = 0\}\bigr) = \frac{1}{6} + \frac{1}{6} - \frac{1}{36} = \frac{6}{36} + \frac{6}{36} - \frac{1}{36} = \frac{11}{36}.$

$P\bigl(\{X_{2} = 0\} \cup \{X_{5} = 0\}\bigr) = \frac{11}{36} \approx 0,306.$

$\square$

Événement Calcul Valeur
$\{X_{i} = 0\} \frac{1}{6} \bigl(\frac{5}{6}_{3}\bigr)^{0} \frac{1}{6} \approx 0,167$

$\{X_{1} = 0\} \cap \{X_{4} = 0\} \cap \{X_{6} = 0\} \bigl(\frac{1}{6}\bigr)_{2} \frac{1}{216} \approx 0,00463$

$\{X_{2} = 0\} \cap \{X_{5} = 0\} \bigl(\frac{1}{6}\bigr) \frac{1}{36} \approx 0,0278$
$\{X_{2} = 0\} \cup \{X_{5} = 0\} \frac{1}{6} + \frac{1}{6} - \frac{1}{36} \frac{11}{36} \approx 0,306$

**Table 2** – Les quatre probabilités élémentaires de la partie C; les deux dernières lignes servent
directement à la question 9.

**Commentaire du correcteur.** Deux questions jumelles, mais dont la seconde piège les lecteurs
pressés. En (a), l'écriture $\{X_{1} = X_{4} = X_{6} = 0\}$ désigne une intersection : on multiplie. En (b),

l'énoncé écrit « $X_{2} = 0 \cup X_{5} = 0$ », notation abrégée pour la réunion des deux événements : on ne
multiplie pas, on applique le crible. Répondre $\frac{1}{36}$ à la question (b) est l'erreur dominante; répondre
$\frac{1}{3}$ (en additionnant sans retirer l'intersection) en est une autre, plus subtile — les deux événements
ne sont pas incompatibles, puisque les deux blocs peuvent parfaitement commencer chacun par un
six.
Une vérification de bon sens : $\frac{11}{36} \approx 0,31$ doit être compris entre $\frac{1}{6}$ (probabilité d'un seul des
deux événements) et $\frac{1}{3}$ (majorant par sous-additivité) — c'est le cas. On peut aussi calculer par
cl'oénvtérnôelme,eenttscoounvternatirlea:r $1$ éd$-$ ac $P$ ti $($ o $Xn_{2}$ la $\geq$ p $1$ lu$)P$ s $($ r $X$ a $p_{5}$ id $\geq$ e. $1) = 1 - \bigl(\frac{5}{6}\bigr)^{2} = 1 - \frac{25}{36} = \frac{11}{36}$, ce qui est un excellent

Enfin, l'indépendance doit être citée : elle vient de la question 7(b) et n'est pas gratuite; sans
elle, ni le produit de (a) ni le terme d'intersection de (b) ne se calculent.

**Question 9**

**Stratégie.** Question de synthèse : caractériser d'abord, par l'algèbre linéaire de la partie A, la
condition « $A(\omega)^{2} = O_{3}$ » sur les six variables; puis calculer la probabilité de l'événement obtenu à
l'aide des questions 8(a) et 8(b).
**Rédaction.** Posons, pour $\omega \in \Omega$,

$A(\omega) = \left(\left(X^{1}0(\omega) XX_{4}^{2}\left(\omega\omega\right) XX_{5}^{3}\left(\omega\omega\right)\right)\right).$

$0 0 X_{6}(\omega)$

Étape 1 : la diagonale doit être nulle. La matrice $A(\omega)$ est triangulaire supérieure; ses valeurs
propres sont donc ses coefficients diagonaux $X_{1}(\omega),X_{4}(\omega),X_{6}(\omega)$. Si $A(\omega)^{2} = O_{3}$, la question 1(b)
de la partie A impose que toute valeur propre soit nulle, donc

$X_{1}(\omega) = X_{4}(\omega) = X_{6}(\omega) = 0.$

Étape 2 : condition restante. Réciproquement, supposons $X_{1}(\omega) = X_{4}(\omega) = X_{6}(\omega) = 0$ et notons
$b = X_{2}(\omega)$, $c = X_{3}(\omega)$, $d = X_{5}(\omega)$, de sorte que

$A(\omega) = \left(\left(000 00b d0c\right)\right).$

Calculons son carré :

$A(\omega)^{2} = \left(\left(000 00b d0c\right)\right)\left(\left(000 00b d0c\right)\right) = \left(\left(000 000 b00d\right)\right).$

(La première ligne du produit vaut $0 \cdot L_{1} + b \cdot L_{2} + c \cdot L_{3} = (0,0,bd)$; les deux autres lignes sont
nulles.) Donc $A(\omega)^{2} = O_{3} \Leftarrow\Rightarrow bd = 0 \Leftarrow\Rightarrow b = 0$ ou $d = 0$.

Conclusion sur les événements. En rassemblant les deux étapes :

$\bigl\{\omega \in \Omega : A(\omega)^{2} = O_{3}\bigr\} = \{X_{1} = 0\} \cap \{X_{4} = 0\} \cap \{X_{6} = 0\} \cap \Bigl(\{X_{2} = 0\} \cup \{X_{5} = 0\}\Bigr).$

Étape 3 : calcul de la probabilité. L'événement $E_{1} = \{X_{1} = 0\} \cap \{X_{4} = 0\} \cap \{X_{6} = 0\}$ ne
dépend que de $(X_{1},X_{4},X_{6})$, et $E_{2} = \{X_{2} = 0\} \cup \{X_{5} = 0\}$ ne dépend que de $(X_{2},X_{5})$. Ces deux
paquets d'indices étant disjoints et la famille $(X_{1},...,X_{6})$ mutuellement indépendante, le lemme
des coalitions assure que $E_{1}$ et $E_{2}$ sont indépendants. Donc, avec les questions 8(a) et 8(b) :

$P\bigl(A(\omega)^{2} = O_{3}\bigr) = P(E_{1})P(E_{2}) = \frac{1}{216} \times \frac{11}{36} = \frac{11}{7776}.$

$P\bigl(A$ est de carré nul $\bigr) = \frac{11}{7776} \approx 1,41 \times 10^{-3}.$

$\square$

**Remarque.** On peut aussi invoquer la question 2 de la partie A : $A(\omega)$ étant triangulaire supérieure
stricte d'ordre $3$, elle vérifie toujours $A(\omega)^{3} = O_{3}$ — mais cela ne suffit pas à conclure, car la
question 2 ne vaut qu'en taille $2$ et la matrice $T$ de la question 1(a), justement d'ordre $3$, en est le
contre-exemple. Le calcul direct de $A(\omega)^{2}$ reste donc indispensable.

**Commentaire du correcteur.** C'est la question de synthèse du problème, et elle demande trois
choses distinctes que beaucoup de copies confondent.
Premièrement, la condition sur la diagonale. Le raisonnement propre passe par la question 1(b) :
les valeurs propres d'une triangulaire sont ses coefficients diagonaux, et une matrice de carré nul
n'a que $0$ pour valeur propre. On peut aussi l'obtenir par le calcul brut de $A^{2}$ — le coefficient $(1,1)$
vaut $X_{1}^{2}$, le $(2,2)$ vaut $X_{4}^{2}$, le $(3,3)$ vaut $X_{6}^{2}$ — mais c'est plus long et plus exposé aux erreurs.
Une troisième voie, également correcte : $det(A) = X_{1}X_{4}X_{6}$ et $A^{2} = O$ entraîne $det(A)^{2} = 0$, donc
$X_{1}X_{4}X_{6} = 0$; attention, cela ne donne qu'un facteur nul, pas les trois, et ne suffit donc pas.
Deuxièmement, il ne faut pas s'arrêter à la diagonale. Une fois la diagonale nulle, la matrice n'est
pas encore de carré nul : il reste la condition $X_{2}X_{5} = 0$, c'est-à-dire $\{X_{2} = 0\} \cup \{X_{5} = 0\}$. L'oubli
de cette seconde condition, qui donne la réponse $\frac{1}{216}$, est l'erreur la plus fréquente — et l'existence
même de la question 8(b) dans l'énoncé aurait dû mettre la puce à l'oreille : si la réponse avait été
$\frac{1}{216}$, la question 8(b) n'aurait servi à rien. C'est un réflexe précieux en concours : toutes les questions
préliminaires servent.
Troisièmement, l'indépendance des deux événements $E_{1}$ et $E_{2}$ doit être justifiée par le lemme des
coalitions (paquets d'indices disjoints $\{1,4,6\}$ et $\{2,5\}$). Sans elle, on ne peut pas multiplier $P(E_{1})$
par $P(E_{2})$. Une copie qui écrit directement le produit sans un mot d'explication perd le point de
rigueur.
Enfin, un contrôle de vraisemblance : la probabilité cherchée est nécessairement inférieure à
$P(E_{1}) = \frac{1}{216} \approx 4,6 \times 10^{-3}$, et $\frac{11}{7776} \approx 1,4 \times 10^{-3}$ respecte bien cette contrainte. Le résultat est petit,
ce qui est intuitif : il faut à la fois que les $1^{er}$, $4^{e}$ et $6^{e}$ six tombent du premier coup, et qu'il en aille
de même pour le $2^{e}$ ou le $5^{e}$.
## Bilan de l'épreuve

**Ce que l'épreuve évalue.** Le sujet est remarquablement équilibré et ne contient aucune question
« hors-sol » : chaque partie repose sur des techniques standard de la filière, mais leur enchaînement
exige de la constance sur quatre heures.

— **Analyse (problème 1, partie A)** : dérivation, changement de variable justifié, intégration
par parties, intégrales impropres et passage à la limite. C'est la partie la plus « technique » de
l'épreuve et celle où la rigueur de rédaction pèse le plus lourd.
— **Dénombrement et encadrements (problème 1, partie B)** : partitions, symétries, partie entière, sommes de Riemann, théorème d'encadrement, équivalents. La difficulté n'est pas
conceptuelle mais organisationnelle : il faut mener trois encadrements successifs sans se tromper
d'indice.
— **Probabilités (problème 1, partie C ; problème 2, partie C)** : lois usuelles (uniforme
discrète, Bernoulli, géométrique), lemme des coalitions, convergence en loi, espérance et variance
d'une moyenne empirique, formule du crible. Le fil conducteur est la manipulation soigneuse de
l'indépendance mutuelle.

— **Algèbre linéaire (problème 2, parties A et B)** : calcul matriciel, valeurs propres, familles
libres, théorème du rang, matrice d'un endomorphisme dans une base adaptée. La partie B est
un exercice de « réduction sans polynôme caractéristique », entièrement guidé.

**Les cinq points de rédaction qui font la différence.**
1. **Justifier les hypothèses avant d'appliquer un théorème** (changement de variable, sommes
de Riemann, théorème du rang, lemme des coalitions). L'énoncé le demande explicitement en
question 2(a) du problème 1; c'est un signal.
2. **Ne jamais franchir directement une borne infinie** : travailler sur $[1,A]$ puis faire tendre
$A \rightarrow +\infty$.
3. **Distinguer intersection et réunion** d'événements (problème 2, questions 8(a) et 8(b)) : c'est
la seule difficulté conceptuelle de la partie C du problème 2, et elle est décisive pour la question 9.
4. **Utiliser les questions précédentes** : le sujet est un escalier. $I = \pi/4$ sert quatre fois; la
question 2 du problème 2 a été écrite pour la question 3; les questions 8(a) et 8(b) ont été écrites
pour la question 9.
5. **Contrôler ses résultats** : une probabilité est dans $[0,1]$, une aire est positive, un équivalent
doit être numériquement plausible. Trois contrôles gratuits sont disponibles dans ce sujet ( $I < 1$,
$p_{n} \leq 1$, $\frac{11}{7776} < \frac{1}{216}$).

**Ce qui n'a pas été démontré ici.** Aucune question du sujet n'a été laissée de côté : les dix
questions du problème 1 et les neuf questions du problème 2 sont traitées intégralement, calculs
conduits jusqu'au résultat numérique. Les seuls énoncés admis sont ceux que le sujet lui-même
autorise à admettre : la linéarité de $\varphi$ (problème 2, question 6) et le théorème de Cesàro (problème 1,
question 10).
