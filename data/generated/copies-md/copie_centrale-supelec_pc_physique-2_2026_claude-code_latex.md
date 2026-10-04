# Copie — Physique 2

Concours Centrale-Supélec, session 2026 — filière PC
Un bref aperçu des instruments du télescope spatial James Webb

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a été rédigé à partir du seul énoncé et des programmes officiels de
physique des classes de PCSI et de PC (arrêté 2021) : c'est une copie IA, pas un corrigé du jury.
Les blocs « Commentaire du correcteur » signalent les pièges intrinsèques de chaque question ; ils
n'attribuent aucune statistique ni aucune remarque à un jury.

**Thème et fil directeur.** Le sujet démonte trois pièces du télescope spatial James Webb et, à
chaque fois, remonte du dispositif à la physique qui le gouverne. La **partie A** construit pas à pas
la théorie du réseau — deux ondes, puis $N$, puis une infinité — pour aboutir au réseau échelette,
dont toute l'astuce tient dans une marche de hauteur $h$ qui déplace le maximum de diffraction hors
de l'ordre $0$. La **partie B** modélise une liaison covalente par un ressort, mesure sa raideur sur la
raie d'absorption de CO à $4,67 \mu$ m, constate l'échec de la mécanique classique et refait le calcul en
résolvant l'équation de Schrödinger dans un puits de profondeur finie. La **partie C** traite du froid
: refroidissement passif par
rayonnement (bilan d'énergie, loi de Stefan, méthode d'Euler en Python), puis refroidissement
actif par effet thermo-acoustique (ondes stationnaires dans un tuyau, puis cycle frigorifique d'une
particule de fluide le long d'une plaque).
Le fil commun est un aller-retour permanent entre un modèle simple et une mesure réelle : le
réseau plan qu'il faut corriger, le ressort classique qu'il faut quantifier, la courbe modélisée que le
capteur du JWST dément après 40 jours.

**Carte du sujet et ordre de traitement conseillé.** Les trois parties sont rigoureusement
indépendantes, et à l'intérieur de chacune la plupart des résultats pivots sont donnés par l'énoncé
sous forme de « montrer que » (Q5, Q9, Q14, Q23, Q35) : une question ratée n'interdit jamais de
poursuivre, à condition d'admettre explicitement le résultat fourni.
• **Partie A** (Q1–Q15). Q1 à Q7 sont du cours de PC sur les interférences à $N$ ondes ; le calcul de
Q5 sert ensuite partout. Q10, Q11 et Q13 sont des questions de discussion : elles se traitent en
quelques lignes mais demandent d'avoir compris ce que « ordre » veut dire. Q14 et Q15 sont le
cœur du problème et se traitent même sans avoir fait ce qui précède.
• **Partie B** (Q16–Q25). Q16 à Q19 sont mécaniques et rapides ; Q21 à Q24 suivent exactement
le déroulé du cours de PC sur le puits de profondeur finie (séparation des variables, formes
des solutions, conditions de raccordement, discussion graphique). Q25 est la seule question de
synthèse, avec une application numérique et un regard critique.
• **Partie C** (Q26–Q43). C.I (Q26–Q31) est courte et très abordable, Python compris. C.II
commence par un bloc de cours d'acoustique (Q32–Q38) qu'il faut traiter vite pour garder du
temps sur Q39–Q43, la partie la plus exigeante du sujet : tout y repose sur des développements
limités à l'ordre 2 fournis par le tableau de l'énoncé.
Une remarque de méthode qui vaut pour tout le sujet : les infiniment petits y sont omniprésents
(Q7, Q9, Q33, Q41–Q43) et l'énoncé précise à chaque fois l'ordre attendu. Confondre un ordre 1 et
un ordre 2 fait perdre le résultat lui-même — c'est le cas en Q42, où le travail du cycle est du second
ordre alors que les échanges thermiques sont du premier.

## Partie A — Spectrométrie par un réseau à échelette

**Question 1**

**Stratégie.** Une seule raison est demandée : on donne la plus décisive pour un instrument
d'astronomie, celle qui distingue structurellement réflexion et réfraction.
**Rédaction.** La loi de la réflexion, $i_{réfl} = i_{inc}$, ne fait intervenir aucun indice : elle est
indépendante de la longueur d'onde. Un miroir concave possède donc la même distance focale pour
toutes les longueurs d'onde. Au contraire, la vergence d'une lentille dépend de l'indice $n(\lambda)$ du verre
: une lentille souffre d' **aberration chromatique**, chaque longueur d'onde convergeant en un point
différent. Pour un instrument qui doit former une même image sur toute la gamme $0,6$– $28 \mu$ m, ce
défaut serait rédhibitoire.
Deuxième raison, tout aussi valable : les verres usuels absorbent fortement l'infrarouge au-delà
de quelques $\mu$ m, alors que la lumière ne traverse pas un miroir. $\square$

**Commentaire du correcteur.** La question demande une raison : en donner cinq ne rapporte
rien de plus et coûte du temps. Le piège est de répondre « les miroirs sont moins lourds » sans
mentionner l'optique : c'est vrai (un miroir se soutient par l'arrière, une lentille seulement par le
bord) mais c'est un argument de génie mécanique, pas la raison optique attendue. Attention aussi à
ne pas écrire que les miroirs « n'ont pas d'aberrations » : un miroir sphérique présente de l'aberration
de sphéricité et de la coma ; c'est l'aberration chromatique qui disparaît.

**Interférences à deux ondes**

**Question 2**

**Stratégie.** Source et détecteur sont tous deux à l'infini : les surfaces d'onde sont des plans. On
cparlocpualegadtioonncinlaciddeiffnétreeentcedidfferamctaérec.he géométriquement, en projetant $-M--_{1}M-\rightarrow_{2}$ sur les directions de

**Rédaction.** Notons $\vec{u}_{i}$ le vecteur unitaire de propagation de l'onde incidente et $\vec{u}_{d}$ celui de l'onde
diffractée vers $P$. L'incidence est normale aux miroirs, donc $\vec{u}_{i} = -\vec{u}_{y}$, et $\vec{u}_{d} = sin\theta \vec{u}_{x} + cos\theta \vec{u}_{y}$.
Pour une onde plane incidente, le chemin optique jusqu'à un point $M$ vau$-$ t$-(\rightarrow SM) = (SO)+\vec{u}_{i}\cdot-O-M\rightarrow$

; pour une observation à l'infini dans la direction $\vec{u}_{d}$, $(MP) = (OP) - \vec{u}_{d} \cdot OM$. Donc

$(SMP) =$ cte $+ (\vec{u}_{i} - \vec{u}_{d}) \cdot -O-M\rightarrow,$ d'où $\delta = (SM_{1}P) - (SM_{2}P) = (\vec{u}_{d} - \vec{u}_{i}) \cdot -M--_{1}M-\rightarrow_{2}.$

IIcliv$-M$ i$-$ en$-_{1}M$ t$-\rightarrow_{2} = a\vec{u}_{x}$ (les deux miroirs sont à la même hauteur, $h = 0$), et $\vec{u}_{d}-\vec{u}_{i} = sin\theta \vec{u}_{x}+(1+cos\theta)\vec{u}_{y}$.

$\delta = asin\theta$ et $\phi = \frac{2\pi\delta}{\lambda} = \frac{2\pi asin\theta}{\lambda}$

Contrôle. Pour $\theta > 0$, $P$ est du côté de $M_{2}$ : le rayon issu de $M_{2}$ est « en avance » sur celui issu de
$M_{1}$, son chemin jusqu'à $P$ est plus court de $asin\theta$, donc $\delta > 0$. $\square$

$S(\infty)$ ( $\vec{u}_{i} = -\vec{u}_{y}$)

$P(\infty)$

$\theta$
$K$
$\delta = asin\theta$

$x$
$M^{1} M^{2}$ **plan d'onde diffracté**

$a$

Figure 1: Réseau de deux miroirs ponctuels (figure 3 de l'énoncé). Le trait bleu est le plan d'onde
diffracté passant par $M_{2}$ ; le segment rouge $M_{1}K$, de longueur $asin\theta$, est le chemin supplémentaire
que doit parcourir le rayon issu de $M_{1}$ pour l'atteindre. L'incidence étant normale, les chemins **avant**
les miroirs sont égaux.

**Commentaire du correcteur.** Deux erreurs de signe guettent. D'abord l'ordre de la
soustraction : l'énoncé impose $\delta = (SM_{1}P)-(SM_{2}P)$, pas l'inverse ; écrire $\delta = -asin\theta$ propage un
signe faux jusqu'à Q6. Ensuite l'oubli du trajet **avant** le réseau : il est ici nul parce que l'incidence
est normale, mais il faut le dire — en incidence oblique $i$, on aurait $\delta = a(sin\theta - sini)$. Enfin, on
raisonne bien avec $h = 0$ : la marche n'intervient qu'en Q14.

**Question 3**

**Stratégie.** Deux ondes de même amplitude : on somme les amplitudes complexes et on prend le
module au carré ; la normalisation se lit sur le maximum, atteint $\bigl($ en in $t_{i}e_{\phi}$ r $\bigr)$ férences constructives.
**Rédaction.** En prenant $M_{1}$ pour référence de phase, $s = A_{0} 1 + e$ , donc

$I_{2}(\phi) = \vert s\vert^{2} = A_{0}^{2} \vert1 + e^{i\phi}\vert^{2} = A_{0}^{2} \vert e^{i\phi/2}\vert^{2} \vert e^{-i\phi/2} + e^{i\phi/2}\vert^{2} = 4A_{0}^{2} cos^{2}\bigl(\frac{\phi}{2}\bigr).$

Le maximum $4A_{0}^{2}$ est atteint pour $\phi \in 2\pi\mathbb{Z}$ (interférences constructives), donc $max(I_{2}) = 4A_{0}^{2}$ et

$I_{n,2}(\phi) = cos^{2}\bigl(\frac{\phi}{2}\bigr) = \frac{1 + cos\phi}{2}$

$\square$

$1$

$)$
$\phi(_{2,}$
$n 0.5$
$I$

$0$
$-4\pi -3\pi -2\pi -\pi 0 \pi 2\pi 3\pi 4\pi$

$\phi$ (rad)

Figure 2: Intensité normalisée à deux ondes : sinusoïde de période $4\pi$ en $\phi$, maxima égaux à $1$ en
$\phi = 2p\pi$, minima nuls en $\phi = (2p + 1)\pi$.

**Commentaire du correcteur.** La faute la plus fréquente sur ce type de tracé est la période :
$c$ et $osI_{n}^{2}(_{,}\phi_{2}(/\pi2\right) =$ a p $0$ o.uPrapréariiolldeeur $4$ s $\pi$ leenm $\phi$ in,iemtunmones $2$ t $\pi$ n. uLle(rleespèdreeusxûornedstesdoenvtérlaifimerêdmeeuxamvaplleiutursde:) $I:^{n,}u^{2}($ n $0)$ tr $=$ ac $1$ é

qui ne redescend pas à zéro est faux.

**Interférences à** $N$ **ondes**

**Question 4**

**Stratégie.** Les miroirs sont régulièrement espacés : la différence de marche s'additionne de proche
en proche, ce qui donne une suite arithmétique de déphasages.
**Rédaction.** Avec $-M--_{1}M-\rightarrow_{k} = (k - 1)a\vec{u}_{x}$, le calcul de Q2 donne directement

$\delta_{k} = (SM_{1}P) - (SM_{k}P) = (\vec{u}_{d} - \vec{u}_{i}) \cdot -M--_{1}M-\rightarrow_{k} = (k - 1)asin\theta,$ soit $\delta_{k} = (k - 1)\delta$

et, en divisant par $\lambda$ et en multipliant par $2\pi$,

$\phi_{k} = (k - 1)\phi$

(avec la convention $\phi_{1} = 0$ de l'énoncé, la phase de la première onde servant de référence). Les $N$
ondes ont donc des phases en progression arithmétique de raison $\phi$. $\square$

**Commentaire du correcteur.** L'erreur classique est le décalage d'indice : c'est $(k -1)$ et non
$k$, puisque $\delta_{1} = 0$ par construction. Vérifier sur $k = 2$ ( $\delta_{2} = \delta$, cohérent avec Q2) coûte une ligne et
sécurise toute la suite.

**Question 5**

**Stratégie.** Somme géométrique de raison $e^{i\phi}$ : on utilise le formulaire, puis la factorisation par
l'angle moitié. Le point délicat, que l'énoncé souligne (« justifier soigneusement »), est l'identification
du maximum de $I_{N}$, qui n'est pas atteint là où la formule est définie.
**Rédaction.** L'amplitude totale vaut, pour $\phi \in/ 2\pi\mathbb{Z}$,

$s = \sum_{k=1}^{N}A_{0} e^{i(k-1)\phi} = A_{0} \sum_{m=0}^{N-1}\Bigl(e^{i\phi}\Bigr)^{m} = A_{0} \frac{1 - e^{iN\phi}}{1 - e^{i\phi}},$

(formulaire, licite car $e^{i\phi} /= 1$). En factorisant numérateur et dénominateur par l'exponentielle de
l'angle moitié, $1 - e^{i\alpha} = -2ie^{i\alpha/2} sin(\alpha/2)$, d'où

$s = A_{0} e^{i(N-1)\phi/2} \frac{sin(N\phi/2)}{sin(\phi/2)}$ et $I_{N}(\phi) = A_{0}^{2} \frac{sin^{2}(N\phi/2)}{sin^{2}(\phi/2)}$

Détermination de $max(I_{N})$. L'inégalité triangulaire donne, pour tout $\phi$,

$\vert s\vert = \vert\sum_{k=1}^{N}A_{0} e^{i(k-1)\phi}\vert \leqslant \sum_{k=1}^{N}A_{0} = NA_{0},$

avec égalité si et seulement si les $N$ complexes de module $A_{0}$ sont tous colinéaires et de même sens,
c'est-à-dire $e^{i\phi} = 1$, soit $\phi \in 2\pi\mathbb{Z}$. Cette valeur est atteinte : $\theta = 0$ donne $\phi = 0$. Donc $I_{N} \leqslant N^{2}A_{0}^{2}$
et $max(I_{N}) = N^{2}A_{0}^{2}$.

$sin($ C $p\pi$ o $+$ hé $u$ re$/$ n $2)$ ce $=$ a $($ v$-$ ec $1)l^{p}$ a $s$ f $i$ o $n$ r $($ m $u/$ u $2$ le$)$. $\sim$ P $($ o$-$ u $1$ r$)^{p}\phi u/\rightarrow2$ e $2$ t $ps\pi in$, $($ e $N$ n $\phi$ p$/$ o $2$ s$)$ a $=$ nt $s\phi in(=N2pp\pi\pi++Nuu/$ a $2$ v$)$ e $=$ c $u(-\rightarrow1)^{N}0^{p}$: $sinsi(nN(\phi u//22\right) \sim=$

$($ e$-$ t s $1$ o$)n^{Np}$ s $N$ up $u$ r$/$ e $2$ m;ulme qvuaouttiebnitente $N$ n $d_{2}A$ d $o_{2}$ n. cFvinearsle $\pm$ m $N$ entet $I_{N} \rightarrow N^{2}A_{0}^{2}$. La formule se prolonge par continuité

$0$

$I_{n,N}(\phi) = \bigl(\frac{sin(N\phi/2)}{N sin(\phi/2)}\bigr)^{2}$

$\square$

**Commentaire du correcteur.** C'est la question de la partie A : « justifier soigneusement »
signifie qu'écrire $max(I_{N}) = N^{2}A_{0}^{2}$ sans preuve ne vaut rien. Deux justifications sont recevables —
ll'ainféogrmaluitlée.trDiaenugxulpaiièrgeeasv:eclasofonrmcausled'déugafloitrém(ulalapirleussucpopuortsee), $q$ o$/=$ u $1$ le, pilafsasuatgedoànlca élicmaritteer $\phi\phi\rightarrow\in 22p\pi\pi\mathbb{Z}$ dpauniss

traiter ce cas séparément ; et la factorisation par l'angle moitié doit être menée au numérateur et
apuhadséengolmobinaaleteduirs,pafaruaîtte, dilenq'auoaiulceumneodimulpeonrteasnecesimphpylsifiiqeupe.as. Enfin $\vert e^{i(N-1)\phi/2}\vert = 1$ : ce facteur de

**Question 6**

**Stratégie.** Les pics principaux sont les maxima d'intensité, atteints exactement là où l'inégalité
triangulaire de Q5 est une égalité.
**Rédaction.** D'après Q5, $I_{n,N} = 1$ si et seulement si $\phi = 2p\pi$, $p \in \mathbb{Z}$. Avec $\phi = 2\pi asin\theta/\lambda$ (Q2),
le $p$-ième pic principal est dans la direction $\theta_{p}$ telle que

$\frac{2\pi asin\theta_{p}}{\lambda} = 2p\pi \Leftarrow\Rightarrow sin\theta_{p} = \frac{p\lambda}{a}$

Comme $\theta_{p} \in [-\pi/2;\pi/2]$, seuls les ordres vérifiant $\vert p\vert \leqslant a/\lambda$ existent. $\square$

**Commentaire du correcteur.** Cette relation est la formule des réseaux, au programme de
PfinCi.dL'eorsderuels.vrÉaicrpiirèege $\theta$ es $=$ t d $p$' $\lambda$ o$/$ u $a$ bl(iesranlas cleonsdinituiso)neds'texuinsteeanpcepr $\vert$ o $p$ x $\lambda$ i$/$ m $a$ a $\vert$ t $\leqslant$ ion $1$ :deusnpreétsietasuann'galeqsuq'uunenroiemnbircei

$p$
n'autorise, l'énoncé travaillant sur tout $[-\pi/2;\pi/2]$.

**Question 7**

**Stratégie.** Les zéros qui encadrent un pic principal s'obtiennent en annulant le numérateur de $I_{n,N}$
sans annuler le dénominateur. On repasse ensuite de $\phi$ à $\theta$ par le développement limité de $arcsin$
donné par le formulaire.
**Rédaction.** $I_{n,N}(\phi) = 0$ exige $sin(N\phi/2) = 0$ et $sin(\phi/2) /= 0$, soit $\phi = 2m\pi/N$ avec $m \in \mathbb{Z}$ non
multiple de $N$. Les deux zéros encadrant le pic $p$ (situé en $\phi = 2p\pi$, soit $m = pN$) correspondent
donc à $m = pN \pm 1$ :

$\phi_{\pm} = 2p\pi \pm \frac{2\pi}{N} \Leftarrow\Rightarrow sin\theta_{\pm} = \frac{p\lambda}{a} \pm \frac{\lambda}{Na}.$

Le terme $\epsilon = \pm\lambda/(Na)$ est un infiniment petit devant $sin\theta_{p} = p\lambda/a$ dès que $N \gg 1$ ; le formulaire
donne alors
$\theta_{\pm} = arcsin(sin\theta_{p} + \epsilon) \simeq \theta_{p} + \frac{\epsilon}{1 - sin^{2} \theta} = \theta_{p} \pm \frac{\lambda}{Nacos\theta_{p}},$
$\surd p$

en utilisant $cos\theta_{p} > 0$ sur $[-\pi/2;\pi/2]$. D'où la largeur angulaire

$\delta\theta_{p} = \theta_{+} - \theta_{-} = \frac{2\lambda}{N a cos\theta_{p}}$

$\square$

**Commentaire du correcteur.** Trois points de vigilance. (i) Il faut annuler le numérateur sans
annuler le dénominateur : les $m$ multiples de $N$ sont les pics principaux, pas des zéros. (ii) La largeur
demandée est l'écart total entre les deux zéros, donc $2\lambda/(Nacos\theta_{p})$ ; la demi-largeur $\lambda/(Nacos\theta_{p})$
est un résultat de cours (« demi-largeur $2\pi/N$ en $\phi$ »), mais ce n'est pas ce que l'énoncé définit. (iii)
Le passage de $\phi$ à $\theta$ n'est pas linéaire : le facteur $1/cos\theta_{p}$ vient du $arcsin$ et se perd si l'on raisonne
directement sur les angles. Conséquence physique à retenir : plus $N$ est grand, plus les pics sont
fins — c'est tout l'intérêt d'un réseau devant deux fentes.

**Question 8**

**Stratégie.** Le critère compare l'écart entre deux pics à leur demi-largeur. S'il n'est pas respecté,
les deux profils se recouvrent trop : on discute l'allure de la somme des deux intensités, qui est ce
que détecte réellement la caméra.
**Rédaction.** Les deux longueurs d'onde étant incohérentes entre elles, la caméra reçoit la somme
des deux intensités. Si $\theta_{p}^{\lambda+\delta\lambda} - \theta_{p}^{\lambda} < \delta\theta_{p}^{\lambda}/2$, les deux pics sont plus proches que leur demi-largeur :
le creux entre eux se comble et la somme présente un unique maximum, plus large qu'un pic isolé.
On observe alors une seule raie et l'on ne peut plus affirmer que la source contient deux longueurs
d'onde : elles ne sont pas résolues. À la limite du critère, les deux pics restent séparés par un creux
visible. $\square$

critère respecté : deux raies distinctes critère non respecté : une seule raie

éti
s
net
ni

$\theta \theta$

Figure 3: Allure des pics d'ordre $p$ pour $\lambda$ (rouge) et $\lambda + \delta\lambda$ (bleu) et de leur somme (noir, ce que
reçoit la caméra). À gauche l'écart des pics dépasse la demi-largeur : la somme garde deux maxima
séparés par un creux. À droite l'écart est trop faible : la somme n'a plus qu'un maximum, les deux
longueurs d'onde sont confondues.

**Commentaire du correcteur.** L'énoncé impose un schéma : une réponse purement littéraire
est incomplète. Le point de physique à ne pas manquer est que l'on somme les intensités et non les
amplitudes — deux longueurs d'onde différentes sont incohérentes, elles n'interfèrent pas entre elles.
Sur le dessin, il faut faire figurer les deux pics et leur somme : c'est la somme, seule observable, qui
décide de la résolution.

**Question 9**

**Stratégie.** On exprime le membre de gauche du critère par le même développement de $arcsin$ qu'en
Q7, on y reporte $\delta\theta_{p}$, et l'on constate que le facteur $1/(acos\theta_{p})$ se simplifie.
**Rédaction.** D'après Q6, $sin\theta_{p}^{\lambda+\delta\lambda} = p(\lambda + \delta\lambda)/a = sin\theta_{p}^{\lambda} + p\delta\lambda/a$. Le terme $p\delta\lambda/a$ est
infiniment petit ( $\delta\lambda \ll \lambda$), donc par le formulaire

$\theta_{p}^{\lambda+\delta\lambda} - \theta_{p}^{\lambda} \simeq \frac{p\delta\lambda/a}{1 - sin^{2} \theta^{\lambda}} = \frac{p\delta\lambda}{acos\theta^{\lambda}}.$
$\surd p p$

Le critère $\theta_{p}^{\lambda+\delta\lambda} - \theta_{p}^{\lambda} \geqslant \delta\theta_{p}^{\lambda}/2$ s'écrit alors, avec Q7,

$\frac{p\delta\lambda}{acos\theta^{\lambda}} \geqslant \frac{1}{2} \cdot \frac{2\lambda}{Nacos\theta^{\lambda}} = \frac{\lambda}{Nacos\theta^{\lambda}}.$

$p p p$

Le facteur $acos\theta_{p}^{\lambda} > 0$ se simplifie sans changer le sens de l'inégalité, et $p > 0$ par hypothèse :

$p\delta\lambda \geqslant \frac{\lambda}{N} \Leftarrow\Rightarrow \delta\lambda \geqslant \delta\lambda_{min}$ avec $\delta\lambda_{min} = \frac{\lambda}{pN}$

d'où le pouvoir de résolution
$P_{r} = \frac{\lambda}{\delta\lambda_{min}} = pN$

$\square$

**Commentaire du correcteur.** Résultat de cours à connaître : le pouvoir de résolution d'un
réseau vaut le produit de l'ordre par le nombre de traits éclairés. Deux remarques utiles pour la
suite du sujet : $P_{r}$ ne dépend ni de $a$ ni de $\theta$, et il croît avec l'ordre $p$ — c'est précisément l'argument
qui rend un réseau échelette intéressant. Le piège de rédaction est de simplifier par $cos\theta_{p}$ sans dire
qu'il est strictement positif sur $[-\pi/2;\pi/2]$, ou de diviser par $p$ sans invoquer $p > 0$ (rappelé par
l'énoncé).

**Interférences à une infinité d'ondes**

**Question 10**

**Stratégie.** Chaque ordre étale les longueurs d'onde du filtre sur un intervalle de directions. On écrit
ces deux intervalles en $sin\theta$, grandeur monotone de $\theta$ sur $[-\pi/2;\pi/2]$, et l'on impose qu'ils soient
disjoints.
**Rédaction.** À l'ordre $p > 0$, la longueur d'onde $\lambda$ est envoyée en $sin\theta = p\lambda/a$ (Q6). Quand $\lambda$
décrit $[\lambda_{min} ;\lambda_{max}]$, le spectre d'ordre $p$ occupe donc l'intervalle

$S_{p} = \bigl[\frac{p\lambda_{min}}{a} ; \frac{p\lambda_{max}}{a}\bigr]$ en $sin\theta.$

Comme $\theta \mapsto sin\theta$ est strictement croissante sur $[-\pi/2;\pi/2]$, deux spectres sont disjoints en $\theta$ si et
seulement s'ils le sont en $sin\theta$. Les bornes inférieures croissant avec $p$, la non-superposition de $S_{p}$ et
$S_{p+1}$ s'écrit

$\frac{p\lambda_{max}}{a} < \frac{(p + 1)\lambda_{min}}{a} \Leftarrow\Rightarrow p(\lambda_{max} - \lambda_{min}) < \lambda_{min} \Leftarrow\Rightarrow p < \frac{\lambda_{min}}{\lambda_{max} - \lambda_{min}}$

$\square$

**Commentaire du correcteur.** Le facteur $a$ disparaît : la condition ne porte que sur la largeur
relative de la bande du filtre. Piège classique : comparer $\lambda_{max}$ de l'ordre $p$ avec $\lambda_{max}$ de l'ordre $p+1$
— il faut comparer le bord haut de $S_{p}$ au bord bas de $S_{p+1}$. Autre piège : conclure sur $\theta$ sans justifier
la monotonie du sinus.

**Question 11**

**Stratégie.** On applique le critère de Q10 aux quatre filtres et on cherche l'intersection des ensembles
d'ordres admissibles.
**Rédaction.** On calcule $R_{f} = \lambda_{min}/(\lambda_{max} - \lambda_{min})$ pour chaque filtre :

Filtre f070lp f100lp f170lp f295lp

$\lambda_{min}$ ( $\mu$ m) $0,70 0,97 1,66 2,87$
$\lambda_{max} - \lambda_{min}$ ( $\mu$ m) $0,57 0,92 1,51 2,40$
$R_{f} 1,23 1,05 1,10 1,20$

La condition $p < R_{f}$ avec $p$ entier strictement positif impose $p = 1$ pour les quatre filtres, puisque
$R_{f} > 1$ dans les quatre cas (l'ordre $1$ est donc toujours permis) et $R_{f} < 2$ dans les quatre cas (l'ordre
$2$ est donc toujours interdit ; le cas le plus contraignant est f100lp avec $R_{f} = 1,05$).

$p_{0} = 1$

La caméra doit être placée en face de l'ordre $1$, quel que soit le filtre sélectionné par la roue — ce
qui évite d'avoir à déplacer la caméra à chaque changement de filtre. $\square$

**Commentaire du correcteur.** Il faut traiter les quatre filtres, pas seulement le plus étroit :
l'énoncé demande de montrer que le résultat est le même pour tous. La double borne $1 < R_{f} < 2$
est le cœur de la réponse et doit être écrite explicitement. Attention aussi à l'ordre $p = 0$ : il est
bien « sans recouvrement » puisqu'il envoie toutes les longueurs d'onde en $\theta = 0$, mais il ne disperse
rien — et l'énoncé impose $p$ positif, c'est-à-dire ici non nul, un point que Q13 vient éclairer.

**Prise en compte de la diffraction par les miroirs**

**Question 12**

**Stratégie.** Fonction sinus cardinal au carré : maximum central, zéros aux multiples non nuls de
$2\pi$, décroissance rapide. La discussion sur $a \gg \lambda$ se mène en revenant à la variable physique $\theta$.
**Rédaction.** $I_{n,diff}(\phi) = sinc^{2}(\phi/2)$ vaut $1$ en $\phi = 0$ (prolongement par continuité), s'annule
pour $\phi = 2m\pi$, $m \in \mathbb{Z}^{\ast}$, et ses maxima secondaires décroissent en $1/\phi^{2}$ (le premier vaut environ
$4,7\%$ du maximum central).

$1$

)
$)\phi_{ff(}$
$id_{,} 0.5$
$I^{n}$

$0$
$-6\pi -4\pi -2\pi 0 2\pi 4\pi 6\pi$
$\phi$ (rad)

Figure 4: Figure de diffraction d'un miroir unique de largeur $a$ : lobe principal de largeur totale $4\pi$
en $\phi$ (deux fois la largeur des lobes secondaires), zéros aux multiples non nuls de $2\pi$.

Cas $a \gg \lambda$. Avec $\phi = 2\pi asin\theta/\lambda$, le premier zéro $\phi = 2\pi$ correspond à $sin\theta = \lambda/a$, soit
$\theta$ ni $n^{1}$ écgi $\simeq$ ldigene $\lambda$ ac$/$ be $a$ l.enoQarumutaaonluedr. $a$ dO$/$ en $\lambda\theta$ r $\rightarrow$ e $=$ tr $\infty$ o $0$ u,,vec $\theta'^{1}$ edso $\rightarrow$ tn-àc- $0$ d **le** i:r **s** et **l** od **o** ua **is** tnes **d** lla **e** a l **l** ud **a** mir **r** ei **é** ècr **fl** tei **e** o **x** nes **io** td **n** uren **d** rav **e** yooy **l** n**'** é **o** e **p** rdé **t** fla **iq** énc **u** sh **e** ui n **g** p **é** ac **o** rô **m** nlee **ét** md **r**'io **i** r **q** uo **u** vire **e** rst:ouurlaes

diffraction devient imperceptible dès que l'obstacle est très grand devant la longueur d'onde. $\square$

**Commentaire du correcteur.** Le tracé doit faire apparaître que le lobe central est deux fois
plus large que les lobes secondaires — c'est la signature du sinus cardinal, et un tracé où tous les
lobes ont la même largeur est faux. Pour la discussion, raisonner sur $\phi$ seul ne suffit pas : $\phi$ ne
contient pas $a$ tant qu'on ne l'a pas remplacé par $2\pi asin\theta/\lambda$. Enfin la conclusion attendue est le
retour à l'optique géométrique, pas simplement « la tache est plus fine ».

**Question 13**

**Stratégie.** Le produit $I_{n,\infty} \times I_{n,diff}$ n'est non nul qu'aux positions des pics d'interférences : il suffit
d'y évaluer le facteur de diffraction.
**Rédaction.** $I_{n,\infty}(\phi)$ est nulle sauf en $\phi = 2p\pi$, $p \in \mathbb{Z}$, où elle vaut $1$. L'intensité totale est donc
nulle partout sauf en ces points, où

$I_{n,tot}(2p\pi) = I_{n,diff}(2p\pi) = \bigl(\frac{sin(p\pi)}{p\pi}\bigr)^{2} = \Bigl\{10$ ssii $pp =\in \mathbb{Z}0,_{\ast}.$

En effet $sin(p\pi) = 0$ pour tout entier $p$, et seul le cas $p = 0$ échappe à la conclusion puisque le quotient
s'y prolonge par continuité en $1$. Autrement dit : les zéros de diffraction tombent exactement sur les
ordres d'interférence non nuls, ce qui n'a rien d'un hasard, la largeur $a$ du miroir étant égale au pas
$a$ du réseau.

L'ordre $p = 0$ concentre toute la lumière ; tous les autres ordres sont éteints.

Pourquoi c'est fâcheux. L'ordre $0$ correspond à $sin\theta_{0} = 0$ indépendamment de $\lambda$ (Q6) : toutes les
longueurs d'onde y sont superposées dans la même direction. C'est le seul ordre qui ne disperse
pas. Un spectromètre construit ainsi enverrait toute son énergie dans la direction où il n'y a
aucune information spectrale, et rien dans les ordres $p /= 0$, seuls exploitables. L'instrument serait
inutilisable. $\square$

**enveloppe** $I_{n,diffI}$
$1$
$n_{,tott}$ **aux ordres** $p$
éti
s
net $0.5$
ni

$0$
$-4\pi -2\pi 0 2\pi 4\pi$
$\phi$ (rad)

Figure 5: Réseau plan ( $h = 0$) : les ordres d'interférence (points) tombent aux zéros de l'enveloppe
de diffraction, sauf l'ordre $0$. Toute l'énergie part dans l'ordre non dispersif.

**Commentaire du correcteur.** Le raisonnement tient en une ligne de calcul ( $sin(p\pi) = 0$),
mais il faut penser à traiter à part le cas $p = 0$, où le sinus cardinal est en $0/0$. La deuxième partie de
la question vaut autant que la première : la raison n'est pas « on perd de la lumière » (au contraire,
on la garde toute) mais « on la met dans l'ordre qui ne disperse pas ». C'est exactement le problème
que le réseau échelette va résoudre.

**Réseau à échelette**

**Question 14**

**S** le **t** c **r** a **a** l **t** c **é** u **g** l **i** s **e** e**.** rMamêmèneefoàrmunulperqoud'ueint Qsc2a,lamiraei.s $-M--_{k}-M-_{k}-_{+}\rightarrow_{1}$ a maintenant une composante verticale $h$. Tout

**Rédaction.** D'après la figure 2, les centres de deux miroirs adjacents sont séparés de
$-M--_{k}-M-_{k}-_{+}\rightarrow_{1} = a\vec{u}_{x} + h\vec{u}_{y}.$

Avec $\vec{u}_{i} = -\vec{u}_{y}$ et $\vec{u}_{d} = sin\theta \vec{u}_{x} + cos\theta \vec{u}_{y}$, le résultat général établi en Q2 donne
$\delta_{e} = (SM_{k}P) - (SM_{k+1}P) = (\vec{u}_{d} - \vec{u}_{i}) \cdot -M--_{k}-M-_{k}-_{+}\rightarrow_{1} = \bigl[sin\theta \vec{u}_{x} + (1 + cos\theta)\vec{u}_{y}\bigr] \cdot \bigl[a\vec{u}_{x} + h\vec{u}_{y}\bigr],$

soit
$\delta_{e} = asin\theta + h(1 + cos\theta)$

Lecture physique. Le terme $asin\theta$ est l'avance du rayon diffracté déjà obtenue en Q2 ; le terme
$h(1 + cos\theta)$ se décompose en $h \times 1$ (retard à l'aller, le miroir $M_{k+1}$ étant plus haut de $h$, l'onde
incidente l'atteint plus tôt) et $hcos\theta$ (avance au retour). $\square$

$S(\infty)$
$P(\infty)$
$\vec{u}_{y}$
$\theta$
$\vec{u}_{x}$

$h Mk+1$

$M$
$\frac{k}{a}$

Figure 6: Réseau échelette : deux miroirs adjacents sont décalés de $a$ horizontalement et de $h$
verticalement (hauteur très exagérée). La composante verticale ajoute $h(1+cos\theta)$ à la différence de
marche, dont $h$ à l'aller et $hcos\theta$ au retour.

**Commentaire du correcteur.** La faute typique est de traiter le décalage vertical comme si
l'incidence était quelconque et d'écrire $h(cosi + cos\theta)$ sans dire que $i = 0$ ici. Autre écueil : mettre
un signe $-$ devant $h$, en oubliant que le trajet incident vers le miroir haut est raccourci alors que
l'ordre de soustraction impose $(SM_{k}P) - (SM_{k+1}P)$. La vérification à faire absolument : pour
$h = 0$ on doit retrouver $\delta_{e} = asin\theta$ de Q2, et pour $\theta = 0$ on doit trouver $\delta_{e} = 2h$ (aller-retour sur
la marche) — ce dernier contrôle est exactement ce dont Q15 a besoin.

**Question 15**

**Stratégie.** Le maximum de diffraction reste en $\theta = 0$ (les miroirs sont parallèles au plan du réseau,
ils réfléchissent spéculairement). Il suffit donc d'écrire que la direction $\theta = 0$ est celle de l'ordre $p_{0}$
pour $\lambda_{m}$ : cela fixe $h$.
**Rédaction.** Chaque miroir étant un miroir plan de largeur $a$ éclairé sous incidence normale, la
figure de diffraction d'un miroir isolé reste centrée sur $\theta = 0$ : la variable de diffraction est toujours
$\phi = 2\pi asin\theta/\lambda$, maximale (et égale à $0$) en $\theta = 0$. Le maximum de diffraction est donc dans la
direction $\theta = 0$, quelle que soit $h$.
Les directions des ordres d'interférence, elles, sont modifiées : elles sont données par $\delta_{e} = p\lambda$,
soit, d'après Q14,
$asin\theta + h(1 + cos\theta) = p\lambda.$

Imposons que l'ordre $p_{0}$ de la longueur d'onde $\lambda_{m}$ soit précisément en $\theta = 0$ :

$a \times 0 + h(1 + 1) = p_{0}\lambda_{m} \Leftarrow\Rightarrow h = \frac{p_{0}\lambda_{m}}{2}$

Un tel $h$ existe et est positif : le choix est donc possible. Avec $p_{0} = 1$ (Q11), $h = \lambda_{m}/2$, soit par
exemple $h = 2,0 \mu$ m pour le filtre f295lp ( $\lambda_{m} = (2,87 + 5,27)/2 = 4,07 \mu$ m) et $h = 0,49 \mu$ m pour
f070lp ( $\lambda_{m} = 0,985 \mu$ m).

Intérêt du réseau échelette. Dans un réseau plan en réflexion ( $h = 0$), la direction du maximum
de diffraction ( $\theta = 0$) coïncide avec l'ordre $0$ : toute l'énergie part dans l'ordre qui ne disperse pas
(Q13). Dans un réseau en transmission tel qu'on l'utilise en travaux pratiques, la conclusion est la
même : le maximum de diffraction par une fente est dans la direction de la lumière transmise en
ligne droite, qui est encore l'ordre $0$. Dans les deux cas les ordres dispersifs ne reçoivent que les
miettes des lobes secondaires.
En donnant aux miroirs une marche $h = p_{0}\lambda_{m}/2$, on découple les deux conditions : la diffraction
envoie toujours l'énergie vers $\theta = 0$, mais c'est désormais l'ordre $p_{0} = 1$, et non l'ordre $0$, qui s'y
trouve. On concentre donc la lumière dans un ordre dispersif. Deux gains simultanés :
• la luminosité, l'ordre utile recevant maintenant le maximum de l'enveloppe ;
• et, si l'on choisit $p_{0}$ plus grand (réseaux échelette à grand angle de « blaze »), le pouvoir de
résolution $P_{r} = p_{0}N$ de Q9, qui croît avec l'ordre.
$\square$

enveloppe de diffraction (centrée s $p$ ur $=\theta0= 0$)
$1$
réseau plan $h = 0$ : ordres $p /= 0$ éteints
éti
s
net $0.5$
ni

$p = 1 p = 2$
$0$
$-0.5 -0.25 0 0.25 0.5$
$sin\theta$

Figure 7: Situation du réseau plan (tracé pour $a = 4\lambda$) : les ordres $sin\theta_{p} = p\lambda/a$ tombent sur les
zéros de l'enveloppe et seul l'ordre $0$ subsiste. L'échelette conserve exactement la même enveloppe,
mais décale les ordres de $h(1 + cos\theta)/\lambda$ : avec $h = \lambda_{m}/2$, c'est l'ordre $p_{0} = 1$ de $\lambda_{m}$ qui vient se
placer au sommet de l'enveloppe.

**Commentaire du correcteur.** L'erreur qui coûte la question est de croire que la marche
déplace le maximum de diffraction. Elle ne le déplace pas : les faces réfléchissantes restent
perpendiculaires au faisceau incident, l'enveloppe reste centrée sur $\theta = 0$ ; ce sont les ordres
d'interférence qui se déplacent, par le terme $h(1 + cos\theta)$. La démonstration est alors immédiate
: on écrit la condition à $\theta = 0$, et le $2$ vient du fait que la marche est parcourue deux fois. Pour
le commentaire, il faut traiter les deux cas demandés (réflexion et transmission) et conclure sur le
vrai bénéfice : mettre l'énergie dans un ordre dispersif, pas « augmenter la lumière » en général.
## Partie B — Absorption IR d'une molécule diatomique

**Approche classique**

**Question 16**

**Stratégie.** Principe fondamental de la dynamique appliqué à la masse dans le référentiel galiléen,
projeté sur $\vec{e}_{x}$ ; la variable naturelle est $\ell$, l'abscisse de la masse comptée depuis le point d'attache
fixe.
**Rédaction.** Le système est la masse ponctuelle $\mu$, dans le référentiel d'étude supposé galiléen.
La seule force est le rappel élastique $F\vec = -k (\ell - \ell_{0})\vec{e}_{x}$, le point d'attache étant fixe et l'abscisse de

la masse valant $\ell(t)$ (figure 5). Le PFD projeté sur $\vec{e}_{x}$ donne $\mu\ddot{\ell}= -k(\ell - \ell_{0})$, soit

$2 \surd$
$\ddot{\ell}+ \omega_{0} (\ell - \ell_{0}) = 0$ avec $\omega_{0} = \frac{k}{\mu}$

$\ell - \ell_{0}$ est donc une fonction sinusoïdale du temps de pulsation $\omega_{0}$. $\square$

**Commentaire du correcteur.** Trois précautions de rédaction que le contexte impose : préciser
le système et le caractère galiléen du référentiel, écrire la force de rappel avec son signe (elle s'oppose
à l'allongement), et ne pas oublier que $\ell_{0}$ est une constante — la dérivée seconde de $\ell - \ell_{0}$ est bien
$\ddot{\ell.}$ L'oubli du $\ell_{0}$ dans l'équation ( $\ddot{\ell}+ \omega_{0}^{2}\ell = 0$) est faux et se paiera en Q17.

**Question 17**

**Stratégie.** On écrit le PFD sur chaque atome, en prenant garde au sens de la force sur chacun,
puis on soustrait les deux équations pour faire apparaître $\ell = x_{B} - x_{A}$.

**Rédaction.** Système : les deux atomes, dans le référentiel supposé galiléen. Le ressort a pour
longueur $\ell = x_{B} -x_{A}$ (avec $x_{B} > x_{A}$, figure 6). S'il est allongé ( $\ell > \ell_{0}$), il tire $A$ vers les $x$ croissants
et $B$ vers les $x$ décroissants :

$m_{A} x\ddot_{A} = +k (\ell - \ell_{0}), m_{B} x\ddot_{B} = -k (\ell - \ell_{0}).$

En divisant chaque équation par la masse correspondante puis en soustrayant :

$\ddot{\ell}= x\ddot_{B} - x\ddot_{A} = -k (\ell - \ell_{0})\bigl(\frac{1}{m_{B}} + \frac{1}{m_{A}}\bigr) = -\frac{k}{\mu} (\ell - \ell_{0}),$

soit exactement l'équation de Q16, $\ddot{\ell}+ \omega_{0}(\ell - \ell_{0}) = 0$ avec $\omega_{0} =$ , à condition de poser
$2 \sqrt{k/\mu}$

$\frac{1}{\mu} = \frac{1}{m_{A}} + \frac{1}{m_{B}} \Leftarrow\Rightarrow \mu = \frac{m_{A} m_{B}}{m_{A} + m_{B}}$

Le mouvement interne de la molécule est donc celui d'un point de masse $\mu$ accroché à un ressort
fixe : c'est ce qui justifie a posteriori le modèle de la figure 5. $\square$

**Commentaire du correcteur.** Le signe des deux forces est le seul vrai risque : il faut les
prendre opposées (principe des actions réciproques), sinon on obtient $1/\mu = 1/m_{A}-1/m_{B}$, absurde.
Cmounrt,roônlerdeterocouhveérleancfieguàrefa5ir.eEfitgu $\mu$ reerst: tsoiu $m$ j $o^{B}$ ur $\gg$ s in $m$ f $é^{A}$ r,ieaulroersà $\mu$ la $\rightarrow$ pl $m$ u $s^{A}$ p—etilt'eatdoems edelouuxrdmajosusees.le rôle du

**Question 18**

**Stratégie.** On identifie la pulsation propre du modèle à celle du photon absorbé, puis $k = \mu\omega_{0}^{2}$.

**Rédaction.** La pulsation associée à la longueur d'onde $\lambda$ est $\omega_{0} = 2\pi c/\lambda$, donc

$k = \mu\omega_{0}^{2} = \mu\bigl(\frac{2\pi c}{\lambda}\bigr)^{2} .$

Application numérique avec $\mu = 1,14 \times 10^{-26}$ kg, $c = 3,00 \times 10^{8}$ m $\cdot s^{-1}$ et $\lambda = 4,67 \mu$ m :

$\frac{c}{\lambda} = \frac{3,00 \times 10^{8}}{4,67 \times 10^{-6}} = 6,42 \times 10^{13}$ Hz$, \omega_{0} = 2\pi \times 6,42 \times 10^{13} = 4,04 \times 10^{14}$ rad $\cdot s^{-1},$

$k = 1,14\times10^{-26}\times\bigl(4,04 \times 10^{14}\bigr)^{2} = 1,14\times10^{-26}\times1,63\times10^{29} =\Rightarrow k \simeq 1,9 \times 10^{3}$ N $\cdot m^{-1}$

Commentaire de la valeur. C'est une raideur considérable : un ressort de travaux pratiques vaut
quelques dizaines de N $\cdot m^{-1}$, soit cent fois moins. Elle traduit la solidité de la liaison C $\equiv$ O, une
triple liaison, l'une des plus fortes de la chimie. Ordre de grandeur cohérent : les constantes de force
des liaisons covalentes s'échelonnent de quelques centaines (liaison simple) à environ $2 \times 10^{3}$ N $\cdot m^{-1}$
(triple liaison). $\square$

**Commentaire du correcteur.** Deux erreurs numériques guettent : confondre pulsation et
fréquence (oubli du $2\pi$, qui divise $k$ par $4\pi^{2} \simeq 40$), et se tromper d'un facteur $10^{6}$ sur les micromètres.
Un contrôle d'homogénéité est rapide : $[\mu\omega^{2}] =$ kg $\cdot s^{-2} =$ N $\cdot m^{-1}$. La question demande explicitement
un commentaire : une valeur nue ne répond qu'à la moitié de l'énoncé, et il faut la comparer à quelque
chose de connu.

**Question 19**

**Stratégie.** Le modèle du ressort est l'approximation harmonique du potentiel de Morse : on
développe $V (\ell)$ au voisinage de son minimum $\ell_{0}$ à l'ordre 2 et on identifie au potentiel élastique
$\frac{1}{2}k(\ell - \ell_{0})^{2}$.

**Rédaction.** Posons $u = \ell - \ell_{0}$. Le formulaire donne $e^{-au} = 1 - au + O(u^{2})$, donc $1 - e^{-au} =$
$au + O(u^{2})$ et
$V (\ell) = V_{0} \bigl(1 - e^{-au}\bigr)^{2} = V_{0} a^{2}u^{2} + O(u^{3}).$

Le potentiel élastique d'un ressort de raideur $k$ s'écrit $\frac{1}{2}k u^{2}$. L'identification des termes quadratiques
donne $V_{0}a^{2} = \frac{1}{2}k$, soit
$V = \frac{k}{2a^{2}}$
$\frac{0}{-au}$

Vérification par la dérivée seconde : $V^{\prime}(\ell) = 2V_{0}ae (1 - e^{-au})$ s'annule bien en $u = 0$ ( $\ell_{0}$ est un
minimum), et $V^{\prime\prime}(\ell_{0}) = 2V_{0}a^{2} = k$, ce qui est la définition même de la raideur.
Application numérique avec $a = 2,27 \times 10^{10} m^{-1}$ :

$V_{0} = \frac{1,86 \times 10^{3}}{10 2 2 \times (2,27 \times 10 )} = \frac{1,86 \times 10^{3}}{1,03 \times 10^{21}} =\Rightarrow V_{0} \simeq 1,80 \times 10^{-18}$ J $\simeq 11,3$ eV

soit, par mole, $V_{0} \mathcal{N}_{A} \simeq 1,08 \times 10^{3}$ kJ $\cdot$ mo $l^{-1}$.

suénpamCrioelrmlielmersedndeteakuiJxr $\cdot$ ematdooel $m_{-}l_{1}$ ae,sv,easctl'eeeusxtr-a.àc-Qtdeiumraeennld't **én** $\ell$ l'o **e** $\rightarrow$ r **r** d **g** r $+$ **i** e **e** $\infty$ d **d** e, **e** g $V$ **d** ra **i** $\rightarrow$ **s** n **s** d **o** e $V$ **c** $u^{0}$ **i** r **a**:a **t** t **i** $V$ **o** $t^{0}$ e **n** neddsute llp'aéonulierarigusioneneq.luiUa'iinlseofnaduicztoavfioanuleernndti'ereVfpo,oroutuer

(les énergies de liaison tabulées vont de $\sim 150$ à $\sim 1100$ kJ $\cdot$ mo $l^{-1}$) ; la valeur trouvée place C $\equiv$ O
tout en haut de cette échelle, ce qui est cohérent avec la raideur trouvée en Q18. $\square$

$2$
**potentiel de Morse**
**approximation harmonique** $1_{2}k(\ell - \ell_{0})^{2}$
$1.5$

$V^{0} V0$ **(dissociation)**
$/ 1$
$V$
$0.5$

$0$
$0.6 0.8 1 1.2 1.4 1.6 1.8 2 2.2 2.4 2.6$
$\ell/\ell_{0}$

Figure 8: Potentiel de Morse de CO ( $a\ell_{0} = 2,57$) et son approximation harmonique. Les deux courbes
coïncident au voisinage du minimum $\ell = \ell_{0}$ ; le modèle du ressort échoue dès que l'élongation dépasse
quelques pour cent de $\ell_{0}$, et ne prévoit pas la dissociation.

**Commentaire du correcteur.** Le piège est d'identifier $V_{0}$ à $\frac{1}{2}k$ en oubliant le $a^{2}$, ou d'écrire
$V \simeq V_{0}a^{2}u^{2}$ puis de conclure $k = V_{0}a^{2}$ : le facteur $\frac{1}{2}$ du potentiel élastique est décisif. Le
développement doit partir de l'exponentielle fournie par le formulaire, et il faut aller à l'ordre 1
sur $1 - e^{-au}$ pour obtenir l'ordre 2 sur $V$ . Enfin, le commentaire attendu porte sur le sens physique
de $V_{0}$ (limite du potentiel à l'infini = énergie de dissociation), pas seulement sur son ordre de
grandeur.

**Question 20**

**Stratégie.** Comparer ce que prévoit l'oscillateur classique (un continuum d'énergies et une réponse
à toute excitation) à ce qu'on observe (une raie).
**Rédaction.** Dans le modèle classique, l'énergie mécanique de l'oscillateur vaut $E = \frac{1}{2}\mu\omega_{0}^{2}A^{2}$ où
$A$ est l'amplitude : elle peut prendre n'importe quelle valeur positive, en variant continûment avec $A$.
La molécule pourrait donc absorber une quantité d'énergie arbitrairement petite ou arbitrairement
grande, et rien n'interdit qu'elle le fasse à n'importe quelle fréquence : un oscillateur soumis à une
excitation de pulsation $\omega /= \omega_{0}$ répond avec une amplitude non nulle. Le modèle classique prévoit
une réponse maximale en $\omega_{0}$ (résonance), mais pas une absorption restreinte au voisinage de $\omega_{0}$, et
surtout pas un spectre fait de raies discrètes.
L'observation — l'absorption ne se produit que pour des longueurs d'onde très voisines de $4,67 \mu$ m
— impose que l'énergie de vibration de la molécule soit **quantifiée** : elle ne peut prendre qu'un
ensemble discret de valeurs $E_{n}$, et un photon n'est absorbé que si son énergie $hc/\lambda$ coïncide avec un
écart $E_{n}\prime - E_{n}$ entre deux niveaux permis. C'est un fait hors de portée de la mécanique classique,
où l'énergie interne varie continûment : il faut une description quantique, objet de la suite. $\square$

**Commentaire du correcteur.** La réponse « la mécanique classique ne prévoit pas de résonance
» est fausse : elle en prévoit une, en $\omega_{0}$, et c'est justement pourquoi Q18 donne le bon $k$. L'argument
juste porte sur la quantification de l'énergie, pas sur la position du maximum. Un candidat qui
invoque l'amortissement (largeur de raie) répond à côté : la largeur observée n'est pas le problème,
c'est le caractère discret du spectre qui l'est.

**Approche quantique**

**Question 21**

**Stratégie.** Séparation des variables : on injecte $=$ dans l'équation de Schrödinger et on isole
$\frac{\psi}{d} \frac{\phi}{in}\frac{f}{ct}$
les dépendances en $x$ et en $t$ dans deux membres ist s.
**Rédaction.** Avec $(x,t) = \phi(x)f(t)$, $\partial^{2}\psi/\partial x^{2} = \phi^{\prime\prime}(x)f(t)$ et $\partial\psi/\partial t = \phi(x)f^{\prime}(t)$. L'équation
$\frac{\psi}{t}$
de Schrödinger devien
$-\frac{\hslash^{2}}{2\mu} \phi^{\prime\prime}(x)f(t) + V_{app}(x)\phi(x)f(t) = i\hslash\phi(x)f^{\prime}(t).$

En divisant par $\phi(x)f(t)$, non nul sur le domaine considéré,

$\frac{1}{(x)} \bigl[-\frac{\hslash^{2}}{2\mu} \phi^{\prime\prime}(x) + V_{app}(x)\phi(x)\bigr] = i\hslash \frac{f^{\prime}}{f}\frac{(t)}{(t)} .$

$\frac{\phi}{\{}$
$f_{onction}\}_{d}\{_{e x seul} \} f_{onc}\{_{tion}\}\{_{de t}\}_{seul}$

Une fonction de $x$ seul égale à une fonction de $t$ seul, pour tout $x$ et tout $t$, est nécessairement une
constante $A$ (fixer $t$ montre que le membre de gauche ne dépend pas de $x$, et réciproquement). D'où

$i\hslash \frac{f^{\prime}}{f}\frac{(t)}{(t)} = A$

Homogénéité. $[\hslash]$ = J $\cdot$ s et $[ / ]$ = $s^{-1}$, donc $[A]$ = J : $A$ est bien homogène à une énergie. (On
$\frac{f^{\prime}}{me}\frac{f}{mb}$
peut aussi lire directement le re de gauche : $V_{app} /$ est une énergie.)
$\frac{\phi}{on}\frac{\phi}{d}$
Intégration. Avec $A = E$, $/ = -iE/\hslash$, équati ifférentielle linéaire du premier ordre à
$\frac{f^{\prime}}{ol} \frac{f}{ti}$
coefficients constants, dont les s u ons sont $f(t) = C exp(-iEt/\hslash)$. La constante étant prise égale
à $1$ : $\bigl( \bigr)$
$f(t) = exp -\frac{iEt}{\hslash}$

Lstaatidoennnsaitiére.de probabilité $\vert\psi\vert^{2} = \vert\phi(x)\vert^{2}$ est alors indépendante du temps : c'est bien un éta $\square$ t

**Commentaire du correcteur.** L'argument « fonction de $x$ = fonction de $t$ donc constante
» doit être écrit, pas sous-entendu : c'est lui qui fait la séparation des variables. Il faut aussi
$\frac{\phi}{i}\frac{f}{m}$
mentionner la division par , qui suppose de se placer là où ce produit ne s'annule pas. Enfin, le
signe de l'exponentielle est posé par la convention de l'équation de Schrödinger telle qu'elle est
écrite : $exp(-iEt/\hslash)$, et non $exp(+iEt/\hslash)$ — la relation de Planck-Einstein $E = \hslash\omega$ se lit alors
directement.

**Question 22**

**Stratégie.** Le membre de gauche de la séparation vaut $E$ : c'est l'équation de Schrödinger
stationnaire. On la résout ensuite dans chacune des trois zones, où $V$ est constant, en tenant
compte de $E < V_{0}$.
**Rédaction.** Le membre de gauche de Q21 étant égal à $A = E$, la partie spatiale vérifie

$-\frac{\hslash^{2}}{2\mu} \phi^{\prime\prime}(x) + V_{app}(x)\phi(x) = E \phi(x)$

Zone 1 ( $x < 0$, $V = +\infty$). La particule ne peut pas s'y trouver : la probabilité de présence y
est nulle, donc
$\phi_{1}(x) = 0$

Zon ( $0 \leqslant x \leqslant L$, $V = 0$). L'équation s'écrit $\prime + \frac{2\mu E}{\hslash^{2}} = 0$, soit $\prime + K^{2} = 0$ avec
$\surd\frac{e 2}{2\mu E} \frac{\phi^{\prime}}{t l} \frac{\phi}{rg} \frac{\phi^{\prime}}{au} \frac{\phi}{s d}$
$K = /\hslash$ réel ( $E > 0$ : la particule est dans un éta ié d'éne ie positive -dessu u fond du
puits). Les solutions sont sinusoïdales :

$\phi_{2}(x) = \alpha cos(Kx) + \beta sin(Kx) (\alpha,\beta) \in \mathbb{C}^{2}.$

Zone $V = V_{0}$). L'équation s'écrit $\prime - \frac{2\mu(V0-E)}{\hslash^{2}} = 0$, soit $\prime - K^{\prime2}\phi = 0$ avec
$\prime \frac{3 (x > L,}{2\mu(V_{0} - E)} \frac{\phi^{\prime}}{.} \frac{\phi}{s} \frac{\phi^{\prime}}{xp}$
$K = \surd \prime /\hslash r_{\prime}$ éel positif puisqu $e_{\prime}E < V_{0}$ Les solution sont des e onentielles réelles :
$\frac{\phi}{(l}_{3}$ a $(x$ p$)$ ar $=$ tic $\gamma$ u $e$ l $e^{-K}$ e $s^{x}$ t $+$ da $\delta$ n $es^{+}u^{K}n^{x}$ é.tLate ltieér)m:eoenni $em^{+}p^{K}$ o $s^{x}$ ed $\delta$ iv $=$ erg $0$ e, dq'uoaùnd $x \rightarrow +\infty$ et rendrait $\vert\phi\vert^{2}$ non intégrable

$-K^{\prime}x$
$\phi_{3}(x) = \gamma e$

C'est une onde évanescente : la particule a une probabilité de présence non nulle dans une région
classiquement interdite, sur une profondeur caractéristique $1/K^{\prime}$. $\square$

**Commentaire du correcteur.** Le point qui distingue une bonne copie : justifier $\delta = 0$ par le
caractère lié (normalisabilité) et non par un vague « sinon ça diverge ». Attention aussi à ne pas
écrire des exponentielles complexes en zone 3 : $E < V_{0}$ rend $K^{\prime}$ réel, la solution n'oscille pas. Et
$\phi_{1} = 0$ doit être énoncée, pas oubliée — c'est elle qui fournit la condition $\phi_{2}(0) = 0$ en Q23.

**Question 23**

$\prime \frac{\phi}{es}$
**Stratégie.** On écrit les conditions de raccordement admises par le programme : continuité de
partout, continuité de $\phi$ là où $V$ est fini. Le quotient des deux relations en $x = L$ élimine l
constantes.

**Rédaction.**
En $x = 0$. Le potentiel y est infini : seule $\phi$ est continue (et non sa dérivée). $\phi_{2}(0) = \phi_{1}(0^{-}) = 0$
donne $\alpha = 0$, donc
$\phi_{2}(x) = \beta sin(Kx).$

En $x = L$. Le potentiel y présente une discontinuité finie : $\phi$ et $\phi^{\prime}$ sont toutes deux continues.

$-K^{\prime}L \prime -K^{\prime}L$
(i) $\beta sin(KL) = \gamma e ,$ (ii) $\beta K cos(KL) = -\gamma K e .$

Élimination$._{\prime}$ Montrons d'abord que $sin(KL) /= 0$. Supposons $sin(KL) = 0$ : la relation (i)
donnerait $\gamma e^{-K} L = 0$, donc $\gamma = 0$ ; la relation (ii) donnerait alors $\beta K cos(KL) = 0$, or $K /= 0$ et
$cos(KL) /= 0$ (puisque $sin(KL) = 0$), donc $\beta = 0$. La fonction d'onde serait identiq $u_{\prime}$ ement nulle, ce
qui est exclu. Donc $sin(KL) /= 0$, et par (i) les deux membres $\beta sin(KL)$ et $\gamma e^{-K} L$ sont non nuls
(sinon $\beta = \gamma = 0$). Le quotient (ii)/(i) est donc licite et donne

$\frac{K cos(KL)}{sin(KL)} = -K^{\prime} \Leftarrow\Rightarrow K^{\prime} = -\frac{K}{tan(KL)}.$

En multipliant par $L > 0$ :
$K^{\prime}L = -\frac{KL}{tan(KL)}$

$\square$

$V_{app}$, $\phi$

$+\infty$
$\phi_{2} = \beta sin(Kx)$
$V_{0}$

$\phi_{1} = 0 \frac{E}{-K^{\prime}x}$
$\frac{\phi_{3} = \gamma e}{0 L} x$

Figure 9: État fondamental dans le puits $V_{app}$ : sinusoïde s'annulant en $x = 0$ (mur infini), raccordée
en $x = L$ à une exponentielle décroissante. Le raccordement se fait avec continuité de $\phi$ et de $\phi^{\prime}$ en
$L$, ce qui quantifie $E$.

**Commentaire du correcteur.** Le point de rigueur : en $x = 0$ la dérivée n'est pas continue
(potentiel infini), et l'écrire ferait aboutir à $\equiv 0$. En $x = L$ en revanche les deux conditions
$\frac{\phi}{ti}$
s'appliquent. Deuxième point : former un quo ent suppose que le dénominateur ne s'annule pas —
c'est la vérification faite ci-dessus, qu'une copie soignée écrit en deux lignes. Enfin, remarquer
que $K^{\prime} > 0$ et $KL/tan(KL)$ doit donc être négatif : cela sélectionne d'emblée les intervalles
$]n\pi - \pi/2;n\pi[$, ce qui prépare Q24.

**Question 24**

**Stratégie.** $K$ et $K^{\prime}$ ne sont pas indépendants : ils sont liés par $E$. En éliminant $E$ entre leurs deux
définitions, on obtient un cercle dans le plan $(KL, K^{\prime}L)$.

**Rédaction.** Par définition,

$K^{2} = \frac{2\mu E}{\hslash^{2}}, K^{\prime2} = \frac{2\mu(V_{0} - E)}{\hslash^{2}},$ donc $K^{2} + K^{\prime2} = \frac{2\mu V_{0}}{\hslash^{2}}$ (indépendant de $E).$

En multipliant par $L^{2}$ :

$\sqrt{2\mu V_{0}}$
$(KL)^{2} + \bigl(K^{\prime}L\bigr)^{2} = R^{2}$ avec $R = \frac{L}{\hslash}$

Dans le plan $(z,y)$ où $z = KL$ et $y = K^{\prime}L$, le couple solution doit donc appartenir simultanément
• à la courbe $y = -z/tanz$ (relation de raccordement, Q23) ;
• au cercle de centre $O$ et de rayon $R$ (relation de définition ci-dessus).

De plus $0 < E < V_{0}$ impose $z > 0$ et $y > 0$ : seul le quart de cercle du premier quadrant est
pertinent. Les valeurs admissibles de $KL$ sont donc les abscisses des points d'intersection entre la
courbe $z \mapsto -z/tanz$ et ce quart de cercle ; à chacune correspond une énergie $E = \hslash^{2}(KL)^{2}/(2\mu L^{2})$.
L'énergie est ainsi **quantifiée**, et le nombre d'états liés est fini : c'est le nombre de branches de la
courbe qui coupent le quart de cercle, soit le nombre d'entiers $n \geqslant 1$ tels que $n\pi - \pi/2 < R$. $\square$

$z_{1} = 2,79$
$2\pi$
$\prime L z2 = 5,52$
$K$
$=$
$y$
$\pi$

$z \mapsto -z/tanz$
quart de cercle $z^{2} + y^{2} = R^{2}$ ( $R = 8$)
$00 \pi 2\pi 3\pi$

$z = KL$

Figure 10: Résolution graphique (tracée ici pour $R = 8$, valeur choisie pour la lisibilité). Chaque
intersection du quart de cercle avec une branche de $-z/tanz$ donne un état lié. Ici deux états
seulement : l'état fondamental $z_{1}$ et le premier état excité $z_{2}$. Les branches n'existent que sur
$]n\pi - \pi/2;n\pi[$, où $-z/tanz > 0$.

**Commentaire du correcteur.** La difficulté est de comprendre **pourquoi** il faut une seconde
relation : la question Q23 est une équation à deux inconnues $K$ et $K^{\prime}$, elle ne suffit pas. C'est
l'élimination de $E$ qui ferme le système. Deux détails souvent négligés : préciser que seul le quart de
cercle $z > 0$, $y > 0$ convient (conséquence de $0 < E < V_{0}$), et rappeler que $R$ dépend de $L$ — c'est
ce qui permettra en Q25 de choisir $L$. On note enfin que si $R < \pi/2$, il n'y a **aucune** intersection :
un puits trop étroit ou trop peu profond ne retient aucun état lié.

**Question 25**

**Stratégie.** Le puits est très profond dans le cas de CO ( $R \gg 1$, à vérifier a posteriori) : les deux
premiers niveaux sont alors ceux du puits infini, $K_{n}L \simeq n\pi$. On en tire $L$, puis on compare cette
valeur à la largeur réelle du puits de Morse aux énergies concernées.
**Rédaction.** L'énergie du photon absorbé vaut

$\Delta E = \frac{hc}{\lambda} = \frac{2\pi\hslash c}{\lambda} = \frac{2\pi \times 1,05 \times 10^{-34} \times 3,00 \times 10^{8}}{4,67 \times 10^{-6}} = 4,24 \times 10^{-20}$ J $(= 0,265$ eV$).$

**Estimation par le puits infini.** Si $R \gg 1$, les branches de $-z/tanz$ coupent le cercle très près
de leurs asymptotes verticales $z = n\pi$ (figure ci-dessus, où l'on voit déjà $z_{2}/\pi = 1,76$ pour $R = 8$
seulement). On prend donc $K_{n}L \simeq n\pi$, d'où $E_{n} = \frac{\hslash K_{n}}{2\mu} \simeq \frac{n^{2}\pi^{2}\hslash^{2}}{2\mu L^{2}}$ et
$2 2$

$\Delta E = E_{2} - E_{1} \simeq \frac{3\pi^{2}\hslash^{2}}{2\mu L^{2}} =\Rightarrow L \simeq \pi\hslash \frac{3}{2\mu\Delta E}.$
$\surd$

$-_{26} -_{20} -_{46} \sqrt{3/9,66 \times 10^{-46}}$
Numériquement, $2\mu\Delta E = 2\times1,14\times10 \times4,24\times10 = 9,66\times10$ , donc $=$
$5,57 \times 10^{22}$ et

$L \simeq \pi \times 1,05 \times 10^{-34} \times 5,57 \times 10^{22} =\Rightarrow L \simeq 1,8 \times 10^{-11}$ m $= 18$ pm

$-_{18} \sqrt{2\mu V_{0}} -_{22}$
**Validation de l'approximation.** Avec $V_{0} = 1,80 \times 10$ J (Q19), $= 2,03 \times 10$ et
$\sqrt{2\mu V_{0}}$
$R = \frac{L}{\hslash} = \frac{1,8 \times 10^{-11} \times 2,03 \times 10^{-22}}{1,05 \times 10^{-34}} \simeq 35.$

$R \simeq 35 \gg \pi$ : le puits contient une dizaine d'états liés et les deux premiers sont très proches de
ceux du puits infini. (En reprenant le calcul exact, $z_{n} \simeq n\pi \Bigl[1 - 1/\surd R^{2} - n^{2}\pi^{2}\Bigr]$ donne $z_{1} = 3,05$

et $z_{2} = 6,10$, soit $\Delta E$ inférieur de $6 \%$ à la valeur du puits infini et $L \simeq 17,8$ pm : l'estimation à $18$
pm est confirmée.)
En Qréusaollivtaéntde $V$ l $($'a $\ell)$ pp $=$ rox $E$ im, act'ieosnt-à $V$-di $\rightarrow$ re $1V_{a}-_{pp}e._{-a}C_{(\ell}o_{-}m_{\ell0}p_{)}$ a $=$ ron $\pm$ s $\surd L_{\frac{à la}{E/V_{0}}}$,laorngeoubrtireénetlleladluarpgeuuitrs ddee lMa ozrosnee.

classiquement permise :

$E/V_{0}$ largeur permise
niveau fondamental ( $E \simeq \frac{1}{2}\hslash\omega_{0} = 2,1 \times 10^{-20}$ J) $1,2 \times 10^{-2} 9,6$ pm
premier excité ( $E \simeq \frac{3}{2}\hslash\omega_{0} = 6,4 \times 10^{-20}$ J) $3,5 \times 10^{-2} 17$ pm

La valeur $L \simeq 18$ pm est donc du bon ordre de grandeur : c'est bien la largeur du puits de Morse
dans la région explorée par les deux premiers niveaux, et c'est petit devant $\ell_{0} = 113$ pm et devant la
portée $1/a = 44$ pm du potentiel. À ce titre, l'approximation est acceptable pour estimer une taille.
Elle reste pourtant grossière sur le fond, pour deux raisons :
• $V_{app}$ a un fond plat et une paroi gauche verticale, là où le potentiel de Morse est parabolique
au fond et de pente finie à gauche. Les niveaux d'un puits carré varient en $n^{2}$, donc les écarts
$E_{n+1} - E_{n}$ croissent avec $n$ ; ceux d'un potentiel de Morse sont quasi équidistants près du fond
(approximation harmonique) et leurs écarts décroissent ensuite à l'approche de la dissociation.
Les deux modèles divergent qualitativement dès le troisième niveau.
• pLaermamodètèrlee $L$ a ént'éesctalpibarséusnuervlaalitdraatnisointi.on $1 \rightarrow 2$ : reproduire une donnée qu'on a servi à ajuster le

$V_{app}$ est donc un modèle pédagogique utile — il montre d'où vient la quantification et donne la
bonne échelle de longueur — mais il ne prédit pas le spectre de vibration de CO. $\square$

**Commentaire du correcteur.** L'énoncé dit « estimer » : l'approximation du puits infini est
légitime, à condition de la justifier a posteriori par le calcul de $R$ — sans quoi on utilise un résultat
(les niveaux du puits infini) dans un problème qui n'en relève pas. Piège numérique : $\Delta E = E_{2}-E_{1}$
fait intervenir $2^{2}-1^{2} = 3$, pas $2^{2} = 4$ ni $1$. Piège de vocabulaire : « état fondamental » correspond à
$n = 1$ (première branche), pas à $n = 0$ — dans un puits, $K = 0$ donnerait $\equiv 0$. Enfin la conclusion
$\frac{\phi}{ai}$
doit être argumentée dans les deux sens : dire seulement « c'est une mauv se approximation » sans
chiffre, ou seulement « ça marche » parce qu'on retrouve $4,67 \mu$ m, sont deux réponses également
incomplètes.
## Partie C — Refroidissement du télescope

**I — Refroidissement passif par rayonnement**

**Question 26**

**Stratégie.** Le Soleil rayonne comme un corps de température $T_{sol}$ ; on calcule sa puissance totale
par la loi de Stefan, on la répartit sur la sphère de rayon $d$ pour obtenir l'éclairement au niveau du
JWST, puis on multiplie par la surface qui fait face au Soleil, c'est-à-dire le bouclier.
**Rédaction.** La puissance totale émise par le Soleil, sphère de rayon $R_{sol}$ et de température $T_{sol}$,
vaut
$P_{tot} = 4\pi R_{sol}^{2} \sigma T_{sol}^{4}.$

En régime stationnaire et en négligeant l'absorption dans le vide interplanétaire, cette puissance

traverse toute sphère de rayon $d$ centrée sur le Soleil. L'éclairement à la distance $d$ vaut donc

$\varphi = \frac{P_{tot}}{4\pi d^{2}} = \sigma T_{sol}^{4} \bigl(Rd^{sol}\bigr)^{2} .$

Application numérique : $\sigma T_{sol}^{4} = 5,67 \times 10^{-8} \times (5,77 \times 10^{3})^{4} = 6,28 \times 10^{7}$ W $\cdot m^{-2}$, et $R_{sol}/d =$
$6,96 \times 10^{8}/1,51 \times 10^{11} = 4,61 \times 10^{-3}$, donc

$\varphi = 6,28 \times 10^{7} \times \bigl(4,61 \times 10^{-3}\bigr)^{2} \simeq 1,34 \times 10^{3}$ W $\cdot m^{-2},$

valeur qu'on reconnaît : c'est la constante solaire (le JWST est très légèrement au-delà de l'orbite
terrestre, au point de Lagrange $L_{2}$).
La surface qui intercepte ce flux est celle du bouclier, présenté face au Soleil : $S_{b} = 240 m^{2}$. D'où

$P_{sol} = \varphi S_{b} \simeq 1,34 \times 10^{3} \times 240 \simeq 3,2 \times 10^{5}$ W $= 320$ kW

Mise en perspective. Le bouclier n'en laisse passer que $P_{t} = 23$ mW vers le côté froid : son facteur
d'atténuation est de l'ordre de $10^{7}$. $\square$

**Commentaire du correcteur.** Le mot « estimer » autorise à négliger l'inclinaison du bouclier
et son albédo, mais il faut choisir une surface et le dire : prendre $S = 150 m^{2}$ (surface du côté froid)
serait un contresens, ce côté étant justement à l'ombre. Erreur de calcul fréquente : oublier le carré
dans $(R_{sol}/d)^{2}$, ou confondre rayon et diamètre solaires. Le contrôle qui sauve : l'éclairement doit
retomber sur $\sim 1,4$ kW $\cdot m^{-2}$, ordre de grandeur connu.

**Question 27**

**Stratégie.** Bilan d'énergie sur le côté froid, assimilé à un système fermé de capacité thermique
$mc$ et de température uniforme $T(t)$ : il reçoit $P_{t}$ à travers le bouclier et perd de la puissance par
rayonnement selon la loi de Stefan.
**Rédaction.** Système : le côté froid du télescope, de masse $m$, de capacité thermique massique $c$,
de surface rayonnante $S$, supposé de température uniforme $T(t)$ (hypothèse forte, discutée en Q31).
Il n'y a ni travail échangé ni matière échangée : le premier principe sous forme différentielle s'écrit,
pour un solide indilatable,
$mc \frac{dT}{dt} = P_{reçue} - P_{émise}.$

La puissance reçue est celle que transmet le bouclier, $P_{t}$ (on néglige le rayonnement du fond diffus
cosmologique, qui donne $\sigma S T_{cmb}^{4} \simeq 0,5$ mW à $T_{cmb} = 2,7$ K, soit $2 \%$ de $P_{t}$). La puissance émise
est donnée par la loi de Stefan appliquée à la surface $S$ : $P_{émise} = \sigma S T^{4}$. Donc

$mc \frac{dT}{dt} = P_{t} - \sigma S T^{4} \Leftarrow\Rightarrow \frac{dT}{dt} + aT^{4} = b$ avec $a = \frac{\sigma S}{mc} > 0, b = \frac{P_{t}}{mc} > 0$

$\square$

**Commentaire du correcteur.** Trois exigences de rédaction sur un bilan : nommer le système,
dire ce qu'il reçoit et ce qu'il perd, et écrire $mcdT/dt$ (une puissance) et non $mcdT$ (une énergie).
Piège d'homogénéité : $a$ n'est pas l'inverse d'un temps, c'est un $K^{-3}\cdot s^{-1}$ — d'où la question suivante.
Enfin le signe : la puissance rayonnée sort du système, elle vient avec un $-$ ; une équation où $aT^{4}$
serait au second membre décrirait un télescope qui chauffe indéfiniment.

**Question 28**

**Stratégie.** Le régime permanent annule la dérivée. Le temps caractéristique se construit par analyse
dimensionnelle : $b$ est en K $\cdot s^{-1}$, il suffit donc de le diviser dans une température.

**Rédaction.** Régime permanent. $dT/dt = 0$ donne $aT_{\infty}^{4} = b$, soit

$T_{\infty} = \bigl(\frac{b}{a}\bigr)^{1/4} = \bigl(\frac{P_{t}}{\sigma S}\bigr)^{1/4}$

(la solution positive est la seule physiquement acceptable).
Temps caractéristique. Dans l'équation $dT/dt = b - aT^{4}$, le terme $b$ est homogène à K $\cdot s^{-1}$. Le
seul temps que l'on puisse former avec $T_{\infty}$, $a$ et $b$ est donc

$\tau = \frac{T_{\infty}}{b} = \frac{1}{aT^{3}} = \frac{mcT_{\infty}}{P_{t}}$

$\infty$

les deux écritures étant équivalentes puisque $b = aT_{\infty}^{4}$. Physiquement, $\tau$ est le temps qu'il faudrait
pour faire varier la température de $T_{\infty}$ au rythme $b$.
Applications numériques.

$\frac{P_{t}}{\sigma S} = \frac{23 \times 10^{-3}}{5,67 \times 10^{-8} \times 150} = \frac{2,30 \times 10^{-2}}{8,51 \times 10^{-6}} = 2,70 \times 10^{3} K^{4}, T_{\infty} = \bigl(2,70 \times 10^{3}\bigr)^{1/4} .$

$\sqrt{52,0}_{3}\surd$
$2,70 \times 10 = 52,0$ puis $= 7,21$ :

$T_{\infty} \simeq 7,2$ K

$b = \frac{P_{t}}{mc} = \frac{23 \times 10^{-3}}{6,0 \times 10^{3} \times 1,6 \times 10^{3}} = 2,40 \times 10^{-9}$ K $\cdot s^{-1}, \tau = \frac{7,21}{2,40 \times 10^{-9}} = 3,01 \times 10^{9}$ s$,$

$\tau = \frac{3,01 \times 10^{9}}{86400} \simeq 3,5 \times 10^{4}$ jours $(\simeq 95$ ans$)$

Interprétation. $\tau$ est gigantesque devant la durée de la mission, mais cela ne signifie pas que le
refroidissement est lent : la puissance rayonnée varie comme $T^{4}$, si bien qu'à $300$ K le télescope perd
$\sigma ST^{4} \simeq 69$ kW, soit $3 \times 10^{6}$ fois $P_{t}$, et chute très vite. C'est seulement l'approche finale de $T_{\infty}$ qui
est interminable, la puissance nette $b - aT^{4}$ devenant infinitésimale. Un calcul direct confirme : en
négligeant $P_{t}$ devant le rayonnement, on intègre $mcdT = -\sigma ST^{4}dt$ et l'on obtient un temps de $300$
K à $50$ K de $\bigl( \bigr) 6$
$t = \frac{mc}{3\sigma S} \frac{1}{50^{3}} - \frac{1}{300^{3}} \simeq 3,0 \times 10$ s $\simeq 35$ jours$,$

ce qui est bien l'ordre de grandeur observé sur la figure 11. $\square$

**Commentaire du correcteur.** Le raisonnement dimensionnel demandé doit être conduit, pas
deviné : on part de $[b] =$ K $\cdot s^{-1}$ et on écrit $\tau = T_{\infty}/b$. Piège numérique : la racine quatrième — on
cepolrlneen-cmlduêrdmeeue«xqleufoitiéselseltascfrooarpcteienmmeeecntatr9rn5éoean,nelstinà $\bigl($ é $2$ as$,$ ei $7$ rer $\times$ e,fer $1$ to $0i^{3}\tau$ d $\bigr)$ i $n^{1}r^{/}$' $»^{4}$ esvetasptuatfas $7$ uu$,$ x $2$ n,etpteamcsop $7$ ns$,$ t $2$ rde $\times$ edi $1$ rte $0$ l $l^{0}$ a $a^{,7}$ x $fi^{5}$ a.gtuiPorineèg1eex1pd;o'icnn'eetnsetrtpile'rléélqet.autaitoinon:

**Question 29**

**Stratégie.** Traduction littérale du second membre de l'équation de Q27.
**Rédaction.** L'équation s'écrit $y^{\prime}(t) = f(y)$ avec $f(y) = b - ay^{4}$ :

`1 def f(y):`
`2 return b - a * y**4`

Cohérence des unités. Les listes de temps demandées en Q30 étant graduées en jours, il faut
donner à `a` et `b` leurs valeurs exprimées avec le jour comme unité de temps :

$a = \frac{\sigma S}{mc} \times 86400 = 7,65 \times 10^{-8} K^{-3} \cdot j^{-1}, b = \frac{P_{t}}{mc} \times 86400 = 2,07 \times 10^{-4}$ K $\cdot j^{-1}.$

$\square$

**Commentaire du correcteur.** La ligne est courte mais deux détails la rendent fausse : écrire
`a*y^4` (en Python, `^` est le « ou exclusif » bit à bit, la puissance s'écrit `**`), et intervertir les deux
termes en `a*y**4 - b`, ce qui donne un télescope qui chauffe. L'énoncé précise que `a` et `b` sont déjà
définies : il ne faut ni les passer en argument, ni les redéfinir dans la fonction.

**Question 30**

**Stratégie.** Méthode d'Euler explicite : $T_{n+1} = T_{n} + dtf(T_{n})$, avec une boucle qui avance tant
que la date reste inférieure à 150 jours. Seules les listes et la boucle `while` du langage de base sont
utilisées, comme l'exige l'énoncé.

**Rédaction.**

`1 def euler(f, dt, T0):`
`2 t = [0]`
`3 T = [T0]`
```
4 while t[-1] + dt <= 150: # on s'arrete des 150 jours atteints
5 T.append(T[-1] + dt * f(T[-1])) # schema d'Euler explicite
6 t.append(t[-1] + dt)
7 return t, T
```
Aucun module n'est importé : seules la construction de listes, la méthode `append` et l'indexation
`[-1]` (dernier élément) sont utilisées. Le schéma est le schéma d'Euler explicite : la dérivée est
évaluée à l'instant courant, ce qui permet un calcul direct sans résolution d'équation.
Vérification. Exécuté avec `dt = 0.01` jour et `T0 = 300`, ce code donne $T(10$ j$) = 75$ K, $T(30$ j$) =$
$52$ K, $T(60$ j$) = 42$ K et $T(150$ j$) = 31$ K, valeurs conformes à la courbe rouge de la figure 11. $\square$

**Commentaire du correcteur.** Trois fautes récurrentes sur ce grand classique. (i) Écrire
`T[-1] + dt * f(T[-1] + dt)` : on évalue $f$ en une température, pas en un temps. (ii) Décaler les
`append` : il faut ajouter la nouvelle température calculée à partir de la précédente, puis la nouvelle
date ; inverser l'ordre en utilisant `t[-1]` après mise à jour fausse la borne d'arrêt. (iii) Utiliser
une boucle `for i in range(150/dt)` : la division renvoie un flottant et `range` lève une erreur — il
faudrait `int(150/dt)`. La boucle `while` est plus sûre et lit directement la condition de l'énoncé.

**Question 31**

**Stratégie.** On confronte les deux courbes sur trois zones : le début (avant $\sim$ 35 jours), la zone de
croisement, et le palier final. Chaque écart doit être relié à une hypothèse du modèle.
**Rédaction.** Ce que le modèle réussit. L'allure générale est bonne : décroissance très rapide (de
plus de $250$ K à environ $50$ K en une quarantaine de jours), puis ralentissement marqué. Un modèle
à un seul corps, une seule capacité thermique et une seule surface rayonnante reproduit donc le bon
ordre de grandeur et la bonne échelle de temps du refroidissement — ce qui valide le mécanisme
physique dominant : le côté froid se refroidit essentiellement par rayonnement.
Ce qui diffère avant $\sim$ 35 jours. Les points de mesure sont systématiquement au-dessus de la
modélisation : à $10$ jours, environ $95$ K mesurés contre $75$ K prévus. Le télescope refroidit donc
plus lentement que le modèle. Plusieurs hypothèses du modèle sont en cause : la température n'est

pas uniforme (le miroir, la structure et les instruments ont des inerties différentes et se refroidissent
en cascade, par conduction interne, ce que le modèle à une seule température ignore) ; le bouclier
thermique n'a été déployé que progressivement après le lancement, de sorte que la puissance transmise
a été bien supérieure à $23$ mW pendant les premiers jours ; enfin l'électronique de bord dissipe en
permanence. On remarque d'ailleurs un net épaulement des données autour de $20$– $30$ jours (palier
vers $63$ K), signature d'un événement de la mission qu'aucun modèle autonome ne peut prévoir.
Ce qui diffère après $\sim$ 45 jours. Les deux courbes se croisent vers $40$ jours, puis les rôles s'inversent
: les données mesurées se stabilisent autour de $43$– $45$ K et n'évoluent pratiquement plus, alors que la
modélisation continue à décroître lentement (vers $31$ K à $150$ jours) en direction de $T_{\infty} = 7,2$ K. La
température réelle d'équilibre est donc environ $6$ fois plus élevée que celle du modèle. La puissance
résiduelle réellement reçue par le côté froid s'en déduit :

$P_{réelle} = \sigma S T_{obs}^{4} \simeq 5,67 \times 10^{-8} \times 150 \times (43)^{4} \simeq 29$ W$,$

soit plus de mille fois $P_{t} = 23$ mW. La donnée $P_{t}$ sous-estime massivement les apports : dissipation
de l'électronique embarquée, conduction résiduelle par la structure qui relie les deux côtés, et
rayonnement du bouclier lui-même, dont la couche côté froid n'est pas à $0$ K.
Conclusion. Le modèle est excellent pour décrire le transitoire, gouverné par le terme $-aT^{4}$ ;
il échoue sur l'asymptote, gouvernée par le terme $+b$, parce que $b$ n'a pas été correctement évalué.
C'est cohérent avec le texte introductif de la partie C, qui annonce un côté froid sous $50$ K et non
à $7$ K — et cela justifie l'existence du réfrigérateur thermo-acoustique de la partie C.II, sans lequel
MIRI ne descendrait jamais à $7$ K. $\square$

**Commentaire du correcteur.** « Commenter une figure » demande des chiffres relevés sur les
axes et pas seulement des adjectifs. Trois relevés suffisent ici : l'écart initial (données au-dessus),
la date du croisement ( $\simeq 40$ jours) et le palier final ( $\simeq 43$ K contre $31$ K modélisés à $150$ jours).
Le piège serait de conclure « le modèle est faux » : il est au contraire remarquablement bon sur la
phase rapide, et c'est d'identifier quelle hypothèse tombe en défaut, et à quel moment, qui constitue
la réponse.

**II — Refroidissement thermo-acoustique**

**Question 32**

**Stratégie.** Restitution de cours. On donne les deux équations locales sous leur forme générale, en
précisant les hypothèses (fluide parfait, c'est-à-dire sans viscosité).
**Rédaction.** Équation d'Euler — c'est l'équation de Navier-Stokes privée du terme visqueux,
l'écoulement étant supposé parfait (l'énoncé néglige la viscosité). Elle traduit le principe fondamental
de la dynamique appliqué à une particule de fluide :

$\mu\bigl[\frac{\partial\vec v}{\partial t} + \Bigl(\vec{v} \cdot -$ g$-$ ra $\rightarrow$ d $\Bigr)\vec{v}\bigr] = --$ g$-$ ra $\rightarrow$ d $p + \mu f\vec_{v}$

où $\mu f\vec_{v}$ désigne l'éventuelle densité volumique de force extérieure (pesanteur). On la négligera ici :
le gaz est confiné dans une enceinte horizontale et les effets de pesanteur sont sans rapport avec la
propagation acoustique.
Équation locale de conservation de la masse :

$\frac{\partial\mu}{\partial t} +$ div $(\mu\vec{v}) = 0$

$\square$
« le **C** c **o** as **m** le **m** p **e** l **n** u **t** s **a** g **i** é **r** n **e** é **d** ra **u** l » **c**. **o** E **rr** r **e** re **c** u **te** r **u** c **r** la**.** ssLiqeuteer:méecrciorenvdeicvt $($ i $\vec{v}$ f$)(\vec{v}=\cdot0-$ g$-$ rda $\rightarrow$ adn$)\vec{v}$ s ld'éoqituafitgiounredre: cl'oénnsoenrvcaétdioenmdaendlae

masse, ce qui suppose l'écoulement incompressible — hypothèse rigoureusement incompatible avec
la propagation du son, qui n'existe que par la compressibilité du fluide.

**Question 33**

**Stratégie.** Approximation acoustique : les grandeurs d'indice 1 sont du premier ordre, on ne garde
que les termes du premier ordre dans chaque équation. Un produit de deux grandeurs d'ordre 1 est
d'ordre 2 et se néglige.
**Rédaction.** On pose $\mu = \mu_{0} + \mu_{1}$, $p = p_{0} + p_{1}$, $\vec{v} = \vec{v}_{1}$, avec $\mu_{1} \ll \mu_{0}$, $p_{1} \ll p_{0}$, et $\mu_{0}$, $p_{0}$
uniformes et constants.
Euler. Le terme convectif $(\vec{v}_{1} \cdot -$ g$-$ ra $\rightarrow$ d$)-\vec{v}-_{1}\rightarrow$ est d'o$-$ r$-$ d $\rightarrow$ re 2 : on le néglige. De plus $\mu\partial\vec{v}_{1}/\partial t =$

$(\mu_{0} + \mu_{1})\partial\vec{v}_{1}/\partial t = \mu_{0} \partial\vec{v}_{1}/\partial t + O(2)$. Et grad $p =$ grad $p_{1}$ puisque $p_{0}$ est uniforme. En géométrie
unidimensionnelle ( $\vec{v}_{1} = v_{1}(x,t)\vec{u}_{x}$) :

$\mu_{0} \frac{\partial v_{1}}{\partial t} = -\frac{\partial p_{1}}{\partial x}$ (1)

Conservation de la masse. $\partial\mu/\partial t = \partial\mu_{1}/\partial t$ (car $\mu_{0}$ est constante), et div $(\mu\vec{v}_{1}) = \mu_{0}$ div $\vec{v}_{1} +$
div $(\mu_{1}\vec{v}_{1})$ où le second terme est d'ordre 2 :

$\frac{\partial\mu_{1}}{\partial t} + \mu_{0} \frac{\partial v_{1}}{\partial x} = 0$ (2)

Compressibilité isentropique. L'écoulement est isentropique (ni viscosité ni conduction
thermique) : chaque particule de fluide évolue sur une isentropique, le long de laquelle $\mu$ est fonction
de la seule pression $P$. Un développement à l'ordre 1 autour de l'état de repos donne

$\mu_{1} = \bigl(\frac{\partial\mu}{\partial P}\bigr)_{S,0} p_{1} = \mu_{0} \chi_{S} p_{1},$

en reconnaissant la définition $\chi_{S} = \frac{1}{\mu} (\partial\mu/\partial P)_{S}$ évaluée en $(\mu_{0},p_{0})$ :

$\mu_{1} = \mu_{0} \chi_{S} p_{1}$ (3)

Les trois relations (1), (2), (3) forment un système fermé de trois équations aux trois inconnues $p_{1}$,
$\mu_{1}$, $v_{1}$. $\square$

**Commentaire du correcteur.** Chaque terme négligé doit être nommé et son ordre justifié :
«po $($ i $\vec{v}n_{1}$ t $\cdot$:$-$ g$-\mu$ ra $\rightarrow$ de$)\vec{v}t_{1}p$ esstodn'tosrdurpepo2s»ésnuencifooûrtmeeqsue—sicx'emstotcsetettech'eysptoetxhaècsete,metenetllecesequulie,esqtuéivpaelrumé eicti.d'Aécurtirree

$0 0$
$-$ gd$-$ r'éa $\rightarrow$ tda $p$ t l $=$ iné$-$ ga$-$ rra $\rightarrow$ isdé $pe_{1}$, p;aesnunperéésqenucaetiodne dpieffséarnetnetuierlleell:e ct'oemstbeelrleaiqt.uiEfenrfimnelalerseylasttèiomne.(3) est une relation

**Question 34**

**Stratégie.** On croise (1) et (2) pour éliminer $v_{1}$, puis (3) pour éliminer $\mu_{1}$.
**Rédaction.** Dérivons (2) par rapport à $t$ et (1) par rapport à $x$ (les fonctions sont supposées
suffisamment régulières pour que les dérivées croisées commutent) :

$2 2 2 2$
$\frac{\partial \mu_{1}}{\partial t^{2}} + \mu_{0} \frac{\partial v_{1}}{\partial x\partial t} = 0, \mu_{0} \frac{\partial v_{1}}{\partial t\partial x} = -\frac{\partial p_{1}}{\partial x^{2}}.$

$2 2$
En soustrayant, $\frac{\partial \mu_{1}}{\partial t^{2}} = \frac{\partial p_{1}}{\partial x^{2}}$. En reportant (3), $\mu_{1} = \mu_{0}\chi_{S}p_{1}$ avec $\mu_{0}\chi_{S}$ constant :

$2 2$
$\frac{\partial p_{1}}{\partial x^{2}} - \mu_{0}\chi_{S} \frac{\partial p_{1}}{\partial t^{2}} = 0$

C'est l'équation de d'Alembert unidimensionnelle, $\partial_{x}^{2}p_{1} = \frac{1}{c^{2}}\partial_{t}^{2}p_{1}$, avec

$c = \sqrt{0 S}\frac{1}{\mu \chi}$

Contrôle d'homogénéité. $[\chi_{S}] =$ P $a^{-1}$ et $[\mu_{0}] =$ kg $\cdot m^{-3}$, donc $[\mu_{0}\chi_{S}] =$ kg $\cdot m^{-3}\cdot$ m $\cdot s^{2}\cdot$ k $g^{-1} = s^{2}\cdot m^{-2}$
: $c$ est bien une vitesse. $\square$

**Commentaire du correcteur.** Le sens de l'élimination importe : c'est $v_{1}$ qu'on élimine en
premier, par dérivations croisées. Le piège de calcul est le signe — on soustrait les deux relations,
on ne les additionne pas ; un signe faux donnerait une équation de diffusion et non de propagation,
ce qu'un contrôle d'homogénéité ne détecterait pas. Le résultat est un résultat de cours (célérité du
son) qu'il faut savoir retrouver.

**Question 35**

**Stratégie.** On injecte la forme complexe dans l'équation d'onde, ce qui donne une équation
différentielle en $x$ ; les conditions aux limites en $x = 0$ (paroi rigide) fixent la forme du cosinus.
**Rédaction.** Avec $p_{1}(x,t) = p_{1}(x)e^{i\omega t}$, l'équation de Q34 donne $p_{1}^{\prime\prime}(x) = \mu_{0}\chi_{S}(i\omega)^{2}p_{1}(x) =$
$-\mu_{0}\chi_{S}\omega^{2}p_{1}(x)$, soit

$\prime_{\prime} 2 \sqrt{\mu_{0}\chi_{S}}$
$p_{1}(x) + k p_{1}(x) = 0$ avec $k = \omega = \frac{\omega}{c}$

Les solutions sont $p_{1}(x) = \alpha cos(kx) + \beta sin(kx)$.
Condition à la paroi $x = 0$. La paroi est rigide et indéformable : la vitesse normale du fluide
y est nulle, $v_{1}(0,t) = 0$ pour tout $t$, donc $v_{1}(0) = 0$. Or, en reportant $v_{1}(x,t) = iv_{1}(x)e^{i\omega t}$ dans
l'équation d'Euler linéarisée (1) :

$\mu_{0} (i\omega)\bigl(iv_{1}(x)\bigr) = -p_{1}^{\prime}(x) \Leftarrow\Rightarrow p_{1}^{\prime}(x) = \mu_{0} \omega v_{1}(x).$ (4)

$p$ L $\vert p_{1}$ a $(\vert x$,c$)$ oant $=$ tdeiit $\alpha$ niot $c$ n $o$ e $s$ n $v(k^{1}x(x0=\right)$, $=0$ et) $0$: $\vert\alpha$ é $\vert$ qeusitvapuatrddoénficniàtio $pn^{\prime 1}(0$ l'$)$ am $=$ p $0$ li,tusdoiet $p\beta_{a}k$ d $=$ e l $0$'o,ndd'oeùde $\beta$ s $=$ urp $0$ r(ecsasiron $k$ ($/=$ ma $0$ x).imIul mresdtee

$1$
$p_{1}(x) = p_{a} cos(kx)$
$\square$

**Commentaire du correcteur.** La relation (4) est le pivot de toute la fin du problème : elle
relie surpression et vitesse et sert encore en Q36. La justification de $\beta = 0$ doit passer par la vitesse,
pas par une intuition sur la pression : c'est la vitesse normale qui s'annule sur une paroi rigide, et il
se trouve qu'ici cela impose un ventre de pression. Le facteur $i$ de la définition de $v_{1}(x,t)$ n'est pas
décoratif : c'est lui qui rend $v_{1}(x)$ réelle et exprime le déphasage de $\pi/2$ entre pression et vitesse
dans une onde stationnaire.

**Question 36**

**Stratégie.** La seconde paroi impose une seconde condition, qui ne peut être satisfaite que pour des
valeurs discrètes de $k$ : c'est la quantification des modes propres.

**Rédaction.** La paroi en $x = L$ est elle aussi rigide : $v_{1}(L) = 0$, donc $p_{1}^{\prime}(L) = 0$ d'après (4). Or
$p_{1}^{\prime}(x) = -p_{a}k sin(kx)$, d'où
$-p_{a} k sin(kL) = 0.$

Comme $p_{a} /= 0$ (sinon aucune onde) et $k /= 0$, il vient $sin(kL) = 0$, soit $kL = n\pi$ avec $n$ entier. La
valeur $n = 0$ donnerait $k = 0$, c'est-à-dire une surpression uniforme et une vitesse nulle partout :
pas d'onde. Les valeurs négatives redonnent les mêmes modes. Donc

$k_{n} = \frac{n\pi}{L}, n \in \mathbb{N}^{\ast}$

La pulsation est elle aussi quantifiée : $\omega_{n} = ck_{n} = n\pi c/L$.
Champ de vitesse. D'après (4),

$\prime$
$v_{1}(x) = \frac{p_{1}(x)}{\mu_{0}\omega} = -\frac{p_{a}k_{n}}{\mu_{0}\omega} sin(k_{n}x) = -\frac{p_{a}}{\mu_{0}c} sin(k_{n}x).$

L'amplitude de l'onde de survitesse est donc $v_{a} = p_{a}/(\mu_{0}c)$ et

$\frac{v_{1}(x)}{v_{a}} = -sin(k_{n}x), \frac{p_{1}(x)}{p_{a}} = cos(k_{n}x).$

Les **nœuds de pression** ( $cosk_{n}x = 0$) coïncident exactement avec les **ventres de vitesse**, et
réciproquement : les deux profils sont en quadrature spatiale.
Pour $n = 2$, $k_{2} = 2\pi/L$ : la longueur d'onde vaut $L$, il y a un nœud de vitesse au milieu du tube
en plus des deux parois. $\square$

$p_{1}(x)/p_{a} = cos(k_{2}x) v_{1}(x)/v_{a} = -sin(k_{2}x)$
seé
sil
a $1$
mr
o
n
se $0$
d
uti
l
p $-1$
m
a
$0 L/4 L/2 3L/4 L$

$x/L$

Figure 11: Mode $n = 2$ : profils spatiaux de la surpression et de la survitesse. Les points noirs
marquent les nœuds de vitesse (les deux parois rigides et le milieu du tube), qui sont des ventres
de pression. Le signe $-$ devant le sinus découle du choix $v_{a} = p_{a}/(\mu_{0}c) > 0$ ; ce qui compte
physiquement est la quadrature spatiale.

**Commentaire du correcteur.** Deux exigences. D'abord écarter $n = 0$ en disant pourquoi
(solution triviale sans onde) : l'énoncé impose $n \in \mathbb{N}^{\ast}$, il faut le justifier. Ensuite, tracer les deux
courbes sur le même graphique avec les mêmes abscisses, et faire apparaître la quadrature : un tracé
où pression et vitesse s'annulent aux mêmes points est faux. La vérification imparable est la paroi :
en $x = 0$ et $x = L$ la vitesse doit être nulle et la pression extrémale.

**Question 37**

**Stratégie.** Restitution de cours, avec les hypothèses — c'est la moitié de la question.

**Rédaction.** Pour un **gaz parfait** de coefficient de Laplace $\gamma = c_{p}/c_{v}$ **supposé constant**,
subissant une transformation **adiabatique et réversible** (donc isentropique), les lois de Laplace
s'écrivent
$P V^{\gamma} =$ cte$, T V^{\gamma-1} =$ cte$, T^{\gamma} P^{1-\gamma} =$ cte

la dernière étant celle qui relie directement $T$ et $P$. On peut aussi l'écrire $T P^{(1-\gamma)/\gamma} =$ cte.

Hypothèses, à réunir toutes les trois : gaz parfait ; $\gamma$ constant sur le domaine de température
exploré ; transformation adiabatique et réversible (ou plus généralement isentropique). $\square$

**Commentaire du correcteur.** Oublier la réversibilité est la faute la plus fréquente : une
détente de Joule-Gay-Lussac est adiabatique et ne suit pas la loi de Laplace. Ici les hypothèses
sont bien réunies : l'écoulement acoustique a été supposé sans viscosité ni conduction thermique,
donc isentropique (Q33). Écrire seulement $PV^{\gamma}$ = cte ne répond pas à la question, qui demande la
relation entre $T$ et $P$.

**Question 38**

**Stratégie.** On linéarise la loi de Laplace autour de l'état de repos $(T_{0},p_{0})$, par différentiation
logarithmique.
**Rédaction.** La loi $T^{\gamma}P^{1-\gamma} =$ cte donne, en passant au logarithme puis en différentiant,

$\gamma \frac{dT}{T} + (1 - \gamma) \frac{dP}{P} = 0.$

Au premier ordre autour de l'état de repos, $dT \rightarrow T_{1}$, $T \rightarrow T_{0}$, $dP \rightarrow p_{1}$, $P \rightarrow p_{0}$ :

$\gamma \frac{T_{1}}{T_{0}} = (\gamma - 1) \frac{p_{1}}{p_{0}} \Leftarrow\Rightarrow T_{1}(x,t) = \frac{\gamma - 1}{\gamma} \frac{T_{0}}{p_{0}} p_{1}(x,t).$

La surtempérature est donc en phase avec la surpression, et proportionnelle à elle. En particulier,
avec $p_{1}(x) = p_{a} cos(kx)$ :

$T_{1}(x) = \frac{\gamma - 1}{\gamma} \frac{T_{0}}{p_{0}} p_{a} cos(kx)$ et $T_{a} = \frac{\gamma - 1}{\gamma} \frac{T_{0}}{p_{0}} p_{a}$

Contrôle. $\gamma > 1$ donc $T_{a} > 0$ : une surpression s'accompagne d'un échauffement, ce qui est le
comportement attendu d'une compression adiabatique. $\square$

**Commentaire du correcteur.** Le facteur $(\gamma - 1)/\gamma$ est celui qui revient dans tout le reste
du problème, dissimulé dans la définition de $\epsilon_{p}^{\prime}$ : une erreur ici se propage jusqu'à Q43. Erreur de
signe classique : écrire $(1 - \gamma)/\gamma$, ce qui donnerait $T_{a} < 0$. Vérification instantanée : comprimer
adiabatiquement un gaz l'échauffe.

**Perturbation par une plaque : approche lagrangienne**

**Question 39**

**Stratégie.** Identifier avec quoi la particule échange de la chaleur (la plaque, aux deux extrémités
de son excursion) et d'où vient l'énergie mécanique (l'onde sonore).
**Rédaction.** Les sources. La particule de fluide n'échange de chaleur avec la plaque que pendant
l $x$ es d $+$ eu $x$ x éetta $x$ pes$-$ is $x$ ob.arLeess $[2$ «$]$ s $\rightarrow$ ou $[$ r $3$ c$]$ eset» $[4$ s$]$ on $\rightarrow$ t d $[1$ o$]$ n, cc'desetu-xà-pdoirretiaounxs ddeeulax pexlatqruéme,itdéosndtelasotnemexpcéurarstiuorne,eesnt
**m** $a$ **m** $a$
maintenue stationnaire par un dispositif extérieur :
• la **source chaude** est la plaque en $x = x_{m} + x_{a}$, à la température $T_{m}(1 + \epsilon_{T})$, puisque $T_{m}^{\prime} > 0$ :
la température de la plaque croît avec $x$ ;

• la **source froide** est la plaque en $x = x_{m} - x_{a}$, à la température $T_{m}(1 - \epsilon_{T})$.

Les deux sources sont donc distantes de $2x_{a}$ seulement : chaque particule ne transporte la chaleur
que sur une distance microscopique, mais toutes les particules alignées le long de la plaque se relaient,
ce qui produit un flux thermique macroscopique de l'extrémité froide vers l'extrémité chaude de la
plaque.
dpéutiesLnd'toéertsieganiddniealabdaputaiqtrrutaiecvsuapliela.rcolL'noesnsidddeéersuéoexn.oaLrueetr:tercsa'veéasttialplneeeflst,uri $[$ de $1$ çe$]$ uv $\rightarrow$ opias $[$ ri $2$ n$]$ laqeutpia, $[$ r $3$ pt$]$ aicr $\rightarrow$ ullees $[4$ af$]$ ou,rcsceoosnudtrseddpe'rsuenscsoicmoynpc,lreceospsmrioopvnrisiemneett

donc de l' **onde acoustique** elle-même, entretenue par un transducteur extérieur (haut-parleur,
membrane piézoélectrique) qui joue le rôle du compresseur d'un réfrigérateur classique. C'est l'onde
sonore qui « paie » le transfert de chaleur du froid vers le chaud, comme l'exige le second principe.
$\square$

$T_{m}^{\prime} > 0$ : la plaque est plus chaude vers la droite

Plaque
$T_{m}(1 - \epsilon_{T}) T_{m} T_{m}(1 + \epsilon_{T})$

$q_{41} > 0 q_{23} < 0$
$[1] \rightarrow [2]$ : compression

[1][4] [2][3]

$[3] \rightarrow [4]$ : détente

$w_{cycle} > 0$, fourni par l'onde sonore
$x$
$x_{m} - x_{a} x_{m} + x_{a}$

Figure 12: Principe du réfrigérateur thermo-acoustique. La particule prend la chaleur $q_{41}$ à la plaque
du côté froid, se déplace vers la droite en étant comprimée par l'onde (son volume diminue), cède
la chaleur $q_{23}$ du côté chaud, puis revient. La chaleur remonte donc le gradient de température, au
prix du travail $w_{cycle} > 0$ fourni par l'onde acoustique.

**Commentaire du correcteur.** La réponse « la source chaude est le fluide comprimé » est
un contresens : les sources sont extérieures au système, or le système est la particule de fluide. Il
faut désigner deux portions de plaque et justifier laquelle est chaude par le signe $T_{m}^{\prime} > 0$, donné par
l'énoncé. Pour le travail, répondre « la compression adiabatique » est incomplet : il faut remonter à
sa cause, l'onde sonore, et à son entretien par un dispositif extérieur — sinon on obtient une machine
qui viole le second principe.

**Question 40**

**Stratégie.** On place les quatre points dans le plan $(v,p)$ en calculant les volumes massiques par la
leoti $3$ d $\rightarrow$ es g $4$ a,zhoprairzfoanittsal $v$ es $=$ (i $r$ so $T$ b$/$ a $p$ redsé)vpeloouprp $2$ ée $\rightarrow$ au $3$ perte $4$ m $\rightarrow$ ier $1$ o.rdre, puis on relie : adiabatiques pour $1 \rightarrow 2$

**Rédaction.** Pour un gaz parfait de constante massique $r$, $v = rT/p$. En posant $v_{0} = rT_{m}/p_{m}$
et en développant au premier ordre :

$\frac{v_{1}}{v_{0}} = \frac{1 - \epsilon_{T}}{1 - \epsilon_{p}} \simeq 1 - \epsilon_{T} + \epsilon_{p}, \frac{v_{2}}{v_{0}} \simeq 1 - \epsilon_{T} + 2\epsilon_{p}^{\prime} - \epsilon_{p},$

$\frac{v_{3}}{v_{0}} = \frac{1 + \epsilon_{T}}{1 + \epsilon_{p}} \simeq 1 + \epsilon_{T} - \epsilon_{p}, \frac{v_{4}}{v_{0}} \simeq 1 + \epsilon_{T} - 2\epsilon_{p}^{\prime} + \epsilon_{p}.$

Comme $\epsilon_{p}^{\prime} = \frac{\gamma-1}{\gamma}\epsilon_{p} < \epsilon_{p}$ (car $\gamma > 1$), on a

$v_{1} - v_{2} = v_{4} - v_{3} = \frac{2\epsilon_{p}}{\gamma} v_{0} > 0$ (compression sur les adiabatiques)$,$

$v_{1} - v_{4} = v_{2} - v_{3} = 2\bigl(\epsilon_{p}^{\prime} - \epsilon_{T}\bigr)v_{0} > 0$ ( $d_{\prime}$ ilatation sur les isobares)$,$

la dernière inégalité résultant de la condition frigorifique $\epsilon_{p} > \epsilon_{T}$ (Q41). Le cycle est donc parcouru
dans le **sens trigonométrique** (anti-horaire) dans le diagramme de Clapeyron, ce qui est la
signature d'un cycle récepteur : l'aire enclose vaut $-\oint pdv = w_{cycle} > 0$, cohérent avec Q42.
$\square$

$p$

isobares

$3 2$
$p_{m}(1+\epsilon_{p})$

adiabatiques

$p_{m}(1-\epsilon_{p})$
$4 1$
sens trigonométrique $\Rightarrow$ cycle récepteur
$v$ (volume massique)

Figure 13: Cycle frigorifique de la particule de fluide en diagramme de Clapeyron (échelles
trreèfrsoiddiilsasteémesen:t liessobéacraertasusocnotntdaecst idnefinliamepnlatqpueetictsh)a.ud $1$ e, $\rightarrow3 2\rightarrow$ co $4$ mdpéretessnitoen aaddiiaabbaattiiqquuee,, $42 \rightarrow\rightarrow 31$

échauffement isobare au contact de la plaque froide. L'aire du cycle vaut $w_{cycle} > 0$.

**Commentaire du correcteur.** Le sens de parcours est la seule chose vraiment discriminante
ici : un cycle frigorifique est parcouru dans le sens trigonométrique en diagramme de Clapeyron
$(v,p)$ — et non horaire, qui serait un moteur. Deuxième point : les deux isobares ne sont pas au
même niveau et les deux adiabatiques n'ont pas la même longueur ; un « rectangle » n'est pas le
cycle demandé. Troisième point : il faut préciser que les écarts sont infinitésimaux et que le dessin
est à échelle dilatée, sans quoi le tracé est trompeur.

**Question 41**

**Stratégie.** Un cycle frigorifique prend de la chaleur au froid et en cède au chaud. On traduit
ces deux exigences en inégalités sur les températures aux étapes isobares, puis on remplace par les
expressions du tableau.
**Rédaction.** Traduction des exigences.
• tÉetmappeér $[$ a $2$ t$]$ u $\rightarrow$ re d $[3$ o$]$ i,tabuaicsosenrta:ct $T$ de $<$ la $T$ p.laque chaude : la particule doit céder de la chaleur, donc sa

$3 2$
• tÉetmappeér $[$ a $4$ t$]$ u $\rightarrow$ re $[$ d $1$ o$]$,itamuocnotnetrac:t $T$ de $>$ la $T$ pl.aque froide : la particule doit recevoir de la chaleur, donc sa

$1 4$
Calcul. D'après le tableau de l'énoncé,

$T_{2} - T_{3} = T_{m}\bigl[\bigl(1 - \epsilon_{T} + 2\epsilon_{p}^{\prime} - 2\epsilon_{p}^{\prime}\epsilon_{T} + 2\epsilon_{p}^{\prime2}\bigr) - (1 + \epsilon_{T})\bigr] = 2T_{m} \bigl(\epsilon_{p}^{\prime} - \epsilon_{T}\bigr)\bigl(1 + \epsilon_{p}^{\prime}\bigr),$

$T_{1} - T_{4} = T_{m}\bigl[(1 - \epsilon_{T}) - \bigl(1 + \epsilon_{T} - 2\epsilon_{p}^{\prime} - 2\epsilon_{p}^{\prime}\epsilon_{T} + 2\epsilon_{p}^{\prime2}\bigr)\bigr] = 2T_{m} \bigl(\epsilon_{p}^{\prime} - \epsilon_{T}\bigr)\bigl(1 - \epsilon_{p}^{\prime}\bigr).$

(Les deux factorisations se vérifient en développant : $(\epsilon_{p}^{\prime} - \epsilon_{T})(1 \pm \epsilon_{p}^{\prime}) = \epsilon_{p}^{\prime} - \epsilon_{T} \pm \epsilon_{p}^{\prime2} \mp \epsilon_{p}^{\prime}\epsilon_{T}$.)
Comme $\epsilon_{p}^{\prime}$ est un infiniment petit, $1\pm\epsilon_{p}^{\prime} > 0$ ; les deux conditions $T_{2} > T_{3}$ et $T_{1} > T_{4}$ sont donc
équivalentes et se réduisent toutes deux à

$\epsilon_{p}^{\prime} > \epsilon_{T}$

Traduction sur $T_{m}^{\prime}$. Avec $\epsilon_{p}^{\prime} = \frac{\gamma-1}{\gamma} \frac{xap_{m}^{\prime}}{pm}$ et $\epsilon_{T} = \frac{xaT_{m}^{\prime}}{Tm}$, en simplifiant par $x_{a} > 0$ :

$\prime \prime \prime \prime \prime$
$\frac{\gamma - 1}{\gamma} \frac{p_{m}}{p_{m}} > \frac{T_{m}}{T_{m}} \Leftarrow\Rightarrow T_{m} < T_{lim} = \frac{\gamma - 1}{\gamma} \frac{T_{m}}{p_{m}} p_{m}$

Interprétation. $T_{lim}^{\prime}$ est exactement le gradient de température que l'onde sonore imprimerait au
fluide toute seule : d'après Q38, $T_{1}/T_{0} = \frac{\gamma-1}{\gamma} p_{1}/p_{0}$, donc le fluide qui oscille adiabatiquement voit
sa température varier avec un gradient $\frac{\gamma-1}{\gamma} \frac{Tm}{pm}p_{m}^{\prime}$. Si la plaque a un gradient plus faible, le gaz est
toujours plus chaud que la plaque quand il arrive à droite et plus froid quand il arrive à gauche : la
machine pompe la chaleur du froid vers le chaud (réfrigérateur). Si la plaque a un gradient plus fort,
les échanges s'inversent et la machine devient un moteur thermo-acoustique, qui entretient l'onde
au lieu de la consommer. $\square$

**Commentaire du correcteur.** Le piège consiste à comparer $T_{2}$ et $T_{3}$ à l'ordre 1 seulement et
à croire que les deux conditions pourraient différer : elles sont en réalité équivalentes, et le montrer
proprement (par la factorisation ci-dessus) vaut mieux que de traiter les deux cas séparément à
l'ordre 1. Autre piège : oublier que la comparaison de $T_{1}$ et $T_{4}$ se fait dans le sens « la particule se
réchauffe », soit $T_{1} > T_{4}$, et non l'inverse — il faut relire l'ordre du cycle. Enfin, la simplification
par $x_{a}$ suppose $x_{a} > 0$, ce que l'énoncé garantit (c'est une amplitude).

**Question 42**

**Stratégie.** Deux étapes sont adiabatiques, deux sont isobares : pour un gaz parfait en évolution
isobare, $\delta q = dh = c_{p} dT$. Le travail du cycle s'obtient ensuite par le premier principe appliqué au
cycle entier.
**Rédaction.** Chaleurs massiques. Les étapes $[1] \rightarrow [2]$ et $[3] \rightarrow [4]$ sont adiabatiques :

$q_{12} = 0, q_{34} = 0$

L $dh$ es $=$ éta $c$ pe $d$ s $T[$, $2]$ et $\rightarrow$ le $[3$ p$]$ reemt $[$ i $4$ er$] \rightarrow$ prin $[1$ c$]$ ipseonetnissoybstaèrmese. fPeromuré usnougsafzorpmarefaeint,thl'aelnptihqualepideomnnaess $\delta$ iq $q$ ue $=$ vé $d$ r $h$ ifiàe
$p$
pression constante. Donc

$q_{23} = c_{p} (T_{3} - T_{2}), q_{41} = c_{p} (T_{1} - T_{4})$

Avec Q41 :

$q_{23} = -2c_{p}T_{m} \bigl(\epsilon_{p}^{\prime} - \epsilon_{T}\bigr)\bigl(1 + \epsilon_{p}^{\prime}\bigr) < 0, q_{41} = +2c_{p}T_{m} \bigl(\epsilon_{p}^{\prime} - \epsilon_{T}\bigr)\bigl(1 - \epsilon_{p}^{\prime}\bigr) > 0,$

ce qui confirme le fonctionnement frigorifique : chaleur cédée au chaud, prise au froid.
Travail du cycle. L'énergie interne est une fonction d'état : sur un cycle, $\Delta u = 0$, donc le premier
principe donne $w_{cycle} + q_{cycle} = 0$ avec $q_{cycle} = q_{12} + q_{23} + q_{34} + q_{41}$. Ainsi

$w_{cycle} = -(q_{23} + q_{41}) = 2c_{p}T_{m} \bigl(\epsilon_{p}^{\prime} - \epsilon_{T}\bigr)\bigl[\bigl(1 + \epsilon_{p}^{\prime}\bigr) - \bigl(1 - \epsilon_{p}^{\prime}\bigr)\bigr]$

$w_{cycle} = 4c_{p} T_{m} \epsilon_{p}^{\prime} \bigl(\epsilon_{p}^{\prime} - \epsilon_{T}\bigr)$

Commentaire de l'expression. Trois choses s'y lisent.

• $w_{cycle} > 0$ dès que la condition frigorifique $\epsilon_{p}^{\prime} > \epsilon_{T}$ est remplie (et $\epsilon_{p}^{\prime} > 0$ puisque $p_{m}^{\prime} > 0$) : la
particule reçoit du travail. C'est bien un récepteur, conformément au sens de parcours trouvé en
Q40.
• Ce travail est du **second ordre** en les infiniment petits, alors que les chaleurs échangées $q_{23}$ et
$q_{41}$ sont du premier ordre : la machine transfère beaucoup de chaleur pour très peu de travail, ce
qui annonce une efficacité très grande (Q43). C'est la raison d'être du procédé.
• Si $\epsilon_{p}^{\prime} = \epsilon_{T}$, $w_{cycle} = 0$ et les échanges thermiques s'annulent aussi : c'est le gradient critique de
Q41, où la machine ne fait plus rien.
$\square$

**Commentaire du correcteur.** L'erreur qui coûte tout est de calculer $w_{cycle}$ à l'ordre 1 : les
termes du premier ordre de $q_{23}$ et $q_{41}$ se compensent exactement, et le résultat n'apparaît qu'à l'ordre
2 — c'est pour cela que l'énoncé a pris soin de fournir $T_{2}$ et $T_{4}$ avec leurs termes d'ordre 2. Deuxième
point : $\delta q = c_{p} dT$ n'est valable qu'à pression constante ; sur les étapes adiabatiques, c'est $q = 0$ qui
s'applique, pas $c_{v} dT$. Troisième point : le signe de $w_{cycle}$ doit être discuté et rapproché du sens de
parcours de Q40 — deux résultats qui doivent s'accorder.

**Question 43**

**Stratégie.** Définir l'efficacité d'un réfrigérateur (ce qu'on veut sur ce qu'on paie), puis appliquer le
résultat de Carnot aux deux températures extrêmes réellement mises en jeu.
**Rédaction.** Définition et calcul de l'efficacité réelle. Pour une machine frigorifique, l'effet utile
est la chaleur prélevée à la source froide et le coût est le travail fourni :

$q_{froid} q_{41}$
$e = = .$
$w_{cycle} w_{cycle}$

Avec les expressions de Q42,

$e = \frac{2c_{p}T_{m} \epsilon_{p} - \epsilon_{T} 1 - \epsilon_{p}}{4c T \epsilon^{\prime} \bigl(\epsilon^{\prime} - \epsilon \bigr)}_{p}\bigl(_{m}^{\prime} p p\bigr)\bigl( T \prime \bigr) = \frac{1 - \epsilon_{p}}{2\epsilon^{\prime}}_{p}^{\prime} =\Rightarrow e \simeq \frac{1}{2\epsilon^{\prime}}_{p}$

(la simplification par $\epsilon_{p}^{\prime} - \epsilon_{T}$ est licite car cette quantité est strictement positive d'après Q41).

Efficacité de Carnot. Le théorème de Carnot donne, pour une machine frigorifique ditherme
réversible fonctionnant entre les températures $T_{f}$ et $T_{c}$ : $e_{C} = T_{f}/(T_{c} - T_{f})$. Ici les deux sources
sont les deux portions de plaque identifiées en Q39, à $T_{f} = T_{m}(1 - \epsilon_{T})$ et $T_{c} = T_{m}(1 + \epsilon_{T})$ :

$e_{C} = \frac{T_{m} (1 - \epsilon_{T})}{T_{m} (1 + \epsilon_{T}) - T_{m} (1 - \epsilon_{T})} = \frac{1 - \epsilon_{T}}{2\epsilon_{T}} =\Rightarrow e_{C} \simeq \frac{1}{2\epsilon_{T}}$

Cohérence avec le second principe. Le rapport des deux efficacités vaut

$\frac{e}{e_{C}} = \frac{\epsilon_{T} 1 - \epsilon_{p}}{\epsilon^{\prime} (1 - \epsilon_{T})}_{p}\bigl( \prime \bigr) \simeq \frac{\epsilon_{T}}{\epsilon^{\prime}}_{p} < 1$

puisque $\epsilon_{T} < \epsilon_{p}^{\prime}$ (Q41). L'inégalité $e < e_{C}$ est donc équivalente à la condition de fonctionnement
frigorifique : la machine ne peut fonctionner qu'en restant sous l'efficacité de Carnot, et elle s'en
approche d'autant plus que le gradient de la plaque se rapproche du gradient critique — au prix,
alors, d'une puissance frigorifique qui s'annule. C'est la traduction habituelle du second principe :
réversibilité et puissance nulle vont de pair.
Enfin, $\epsilon_{p}^{\prime}$ étant un infiniment petit, $e \gg 1$ : la machine transfère beaucoup plus de chaleur qu'elle
ne consomme de travail — mais par cycle, et sur une distance $2x_{a}$ minuscule, d'où la nécessité de
faire travailler un très grand nombre de particules en relais. $\square$

**Commentaire du correcteur.** Trois attendus. D'abord définir l'efficacité avant de la calculer
: l'énoncé le demande explicitement, et une efficacité de réfrigérateur n'est pas un rendement (elle
peut dépasser $1$). Ensuite ne pas se tromper de chaleur au numérateur : c'est $q_{41}$, la chaleur prise
saaouuuxrfrcpoeoisdinà,tpfsaai2sree $\vert q$ t $fi^{2}g^{3}$ 4u $\vert$,r(qeqruuidi andneosnsCnoneartranpiotatsl'sedoffinestcacsceoilutléerscded'sue.nleLaeppolcamoqnupteer,ôàl $Te_{m}$ cfih $(1$ naal $\pm$ elu $\epsilon er_{T}$) $<$.$)$,Ee $e$ tnfindnoo,niltceesêltltereesmdfpaeiétlraa:tpuialrreftseicrdumelees

**C**
le problème en montrant que la condition mécanique de Q41 et le second principe disent la même
chose.

**Récapitulatif des résultats encadrés.**
• Partie A : $\delta = asin\theta$, $\phi = 2\pi asin\theta/\lambda$ ; $I_{n,2} = cos^{2}(\phi/2)$ ; $I_{N} = A_{0}^{2} sin^{2}(N\phi/2)/sin^{2}(\phi/2)$ ;
$sin\theta_{p} = p\lambda/a$ ; $\delta\theta_{p} = 2\lambda/(Nacos\theta_{p})$ ; $\delta\lambda_{min} = \lambda/(pN)$ et $P_{r} = pN$ ; $p < \lambda_{min}/(\lambda_{max} -\lambda_{min})$ d'où
$p_{0} = 1$ ; l'ordre $0$ est le seul allumé pour éseau plan ; $\delta_{e} = asin\theta + h(1 + cos\theta)$ ; $h = p_{0}\lambda_{m}/2$.
$2 \frac{un r}{k/\mu} 3 -_{1}$
• Partie B : $\ddot{\ell}+ \omega_{0}(\ell - \ell_{0}) = 0$, $\omega_{0} = \surd$ ; $\mu = m_{A}m_{B}/(m_{A} + m_{B})$ ; $k \simeq 1,9 \times 10$ N $\cdot m_{\prime}$
; $V_{0} = k/(2a^{2}) \simeq 1,80 \times 10^{-18}$ J $1,3$ eV ; $(t) = e^{-iEt/\hslash}$ ; $\phi_{2} = \beta sin(Kx)$, $\phi_{3} = \gamma e^{-K} x$ ;
$\prime \surd_{\frac{\simeq 1}{2\mu V_{0}}} \frac{f}{1}$
$K L = -KL/tan(KL)$ ; $R = L /\hslash$ ; $L \simeq 8$ pm.
• Partie C : $P_{sol} \simeq 3,2 \times 10^{5}$ W ; $a = \sigma c)$, $b = P )$ ; $T_{\infty} = (P_{t}/\sigma S)^{1/4} \simeq 7,2$ K,
$\tau = T_{\infty}/b \simeq 3,5 \times 10^{4}$ jours ; $c = 1/\surd^{\frac{S/(m}{0 S}}\mu \chi$ ; $k = \omega\surd^{\frac{t/(mc}{0 S}}\mu \chi$ , $k_{n} = n\pi/L$ ; $T_{a} = \frac{\gamma-1}{\gamma} \frac{T0}{p0}p_{a}$ ;

$T_{m}^{\prime} < \frac{\gamma-1}{\gamma} \frac{Tm}{pm}p_{m}^{\prime}$ ; $w_{cycle} = 4c_{p}T_{m}\epsilon_{p}^{\prime}(\epsilon_{p}^{\prime} - \epsilon_{T})$ ; $e \simeq 1/(2\epsilon_{p}^{\prime})$, $e_{C} \simeq 1/(2\epsilon_{T})$.
