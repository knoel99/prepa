# X-ENS – Physique, filière MP, épreuve nř5 (2026)

Corrigé rédigé : ondes mécaniques dans une plaque élastique

Corrigé exemplaire

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.
**Thème et fil directeur.** Le problème construit, par une démarche exclusivement énergétique, la
physique des ondes dans une plaque élastique. On part d'une chaîne de masses-ressorts (onde de
compression non dispersive, partie I), on en déduit l'énergie élastique d'une plaque comprimée (II)
puis fléchie (III), ce qui conduit à la relation de dispersion dispersive des ondes de flexion $\omega \propto k^{2}$
(IV). Les parties V et VI exploitent ces résultats : modes propres (flûte, séismes, lac gelé) puis
mesure optique des vibrations par vibrométrie laser (interférences, effet Doppler, démodulation).
Les parties sont pour partie indépendantes.
## I. Préambule : onde de compression unidimensionnelle

**Question 1**

**Stratégie.** Résultat de cours sur l'énergie d'un ressort.
**Rédaction.** L'énergie potentielle élastique d'un ressort de raideur $\kappa$ dont l'allongement
(algébrique) vaut $\delta_{n}$ est
$E_{p,n} = \frac{1}{2} \kappa\delta_{n}^{2} .$

$\square$

**Commentaire.** Piège : $\delta_{n}$ est l'écart à la longueur à vide, comptée algébriquement (extension
ou compression), le carré rendant l'énergie identique dans les deux cas.

**Question 2**

**Stratégie.** Sommer l'énergie de tous les ressorts contenus dans une longueur d'onde. L'allongement
du $n$-ième ressort est la différence des déplacements de ses deux extrémités. $\bigl( \bigr)$
**Rédaction.** Le ressort compris entre les molécules $n$ et $n+1$ s'allonge de $\delta_{n} = u (n+1)a -u(na)$.
Sur une longueur d'onde on compte $N = \lambda/a$ ressorts, d'où

$E_{p}^{\lambda} = \sum_{ressorts sur \lambda} \frac{1}{2} \kappa\delta_{n}^{2} = \sum_{n=1}^{\lambda/a} \frac{1}{2} \kappa\bigl(u_{n+1} - u_{n}\bigr)^{2} .$

$\square$

**Commentaire.** Piège : ne pas confondre l'élongation du ressort ( $u_{n+1}-u_{n}$) avec le déplacement
$u_{n}$ d'une molécule.

**Question 3**

**Stratégie.** Injecter $\delta_{n} = a\partial_{x}u$ dans la somme, puis passer à l'intégrale en notant qu'il y a une
molécule (donc un ressort) to $\bigl($ us les $a\bigr)$: $\sum_{n} \rightarrow \frac{1}{a} \int dx$.

**Rédaction.** Avec $\delta_{n} = a \partial u/\partial x \vert_{xn}$,

$\frac{1}{2}\kappa\delta_{n}^{2} = \frac{1}{2}\kappa a^{2}\Bigl(\frac{\partial u}{\partial x}\Bigr)^{2}.$

Comme le pas entre ressorts vaut $a$, une somme discrète se convertit en $\sum_{n} f(x_{n}) = \frac{1}{a} \int f(x)dx$
(approximation du milieu continu, licite car $a \ll \lambda$). Donc

$E_{p}^{\lambda} = \frac{1}{a} \int_{0}^{\lambda} \frac{1}{2}\kappa a^{2}\Bigl(\frac{\partial u}{\partial x}\Bigr)^{2}dx = \frac{1}{2} \kappa a\int_{0}^{\lambda} \Bigl(\frac{\partial u}{\partial x}\Bigr)^{2}dx .$

$\square$

laiss **C** e **o** u **m** n **m** $a$ **e** (e **n** t **ta** n **i** o **r** n **e.** $a_{2}$ P)ièdgaensrélceurrérseunltta:to.ublier le facteur $1/a$ de la conversion somme $\rightarrow$ intégrale, qui

**Question 4**

**Stratégie.** Même conversion, appliquée à l'énergie cinétique des molécules (une molécule tous les
$a$).
**Rédaction.** Chaque molécule de masse $m$ a la vitesse $\partial u/\partial t$ ; en convertissant $\sum_{n} \rightarrow \frac{1}{a} \int dx$,

$E_{c}^{\lambda} = \frac{m}{2a} \int_{0}^{\lambda} \Bigl(\frac{\partial u}{\partial t}\Bigr)^{2}dx .$

$\square$

**Commentaire.** Cohérence dimensionnelle : $[m/a] \cdot [$ vitesse$]^{2} \cdot [$ longueur$] =$ énergie.

**Question 5**

**Stratégie.** Calculer $E_{p}^{\lambda}$ et $E_{c}^{\lambda}$ pour l'OPPH, en utilisant $\int_{0}^{\lambda} cos^{2}(kx - \omega t)dx = \lambda/2$, puis égaler.

**Rédaction.** Avec $u = U sin(kx - \omega t)$ : $\partial_{x}u = Uk cos$, $\partial_{t}u = -U\omega cos$, et $\int_{0}^{\lambda} cos^{2} = \lambda/2$. Donc

$E_{p}^{\lambda} = \frac{1}{2}\kappa aU^{2}k^{2} \frac{\lambda}{2}, E_{c}^{\lambda} = \frac{m}{2a} U^{2}\omega^{2} \frac{\lambda}{2}.$

L'égalité $E_{p}^{\lambda} = E_{c}^{\lambda}$ (équipartition admise) donne $\kappa ak^{2} = \frac{m}{a} \omega^{2}$, soit

$2 2 2 \surd$
$\omega = k c , c = a \frac{\kappa}{m} .$

$c$ est la célérité de propagation des ondes de compression le long de la chaîne (vitesse du son).
$\square$

$\sqrt{[\kappa]/[m]} \sqrt{(N/m)/kg}$
**Commentaire.** Piège : bien identifier $c$ comme une vitesse ( $[a] =$ m $=$
m/s).

**Question 6**

**Stratégie.** Traduire $\omega^{2} = c^{2}k^{2}$ en o $p_{2}$ érateur $s_{2}$ : $\partial_{t}^{2}\rightarrow_{2}-\omega^{2}$, $\partial_{x 2}^{2}\rightarrow-k^{2}$. $2 2 2$

**Rédaction.** Pour une OPPH, $\omega u = -\partial_{t} u$ et $k u = -\partial_{x}u$. La relation $\omega = c k$ devient

$\frac{\partial^{2}u}{\partial t^{2}} = c^{2} \frac{\partial^{2}u}{\partial x^{2}} .$

C'est l'équation de d'Alembert : la relation de dispersion $\omega = \pm ck$ est linéaire, donc la propagation
est non dispersive (toutes les fréquences se propagent à la même célérité $c$).
$\square$

aux **C** Q **o** 2 **m** 0 **m**: b **e** i **n** e **t** n **a** l **i** a **re** m**.** aCîtreitsteer.structure « relation de dispersion $\rightarrow$ équation d'onde » sera réutilisée

$u$
$u = U sin(kx - \omega t)$

$x$

Figure 1: Champ de déplacement de l'onde de compression : les molécules (points) sont écartées de
leur position au repos d'une quantité $u(x,t)$ ; l'élongation locale d'un ressort est reliée à $\partial u/\partial x$.
## II. Énergie élastique pour une plaque en compression homogène

**Question 7**

**Stratégie.** Compression homogène : tous les ressorts (selon $Ox$) se raccourcissent de la même
quantité $\delta$, donc $\partial u/\partial x$ est constant.
**Rédaction.** Chaque ressort se contracte de $\delta$, donc le déplacement cumulé croît linéairement :
$u(x)$ est une droite, de pente $\partial_{x}u = -\delta/a = -\Delta L/L$, passant de $u(0) = 0$ à $u(L) = -\Delta L$.

$u$
$L x$

$-\Delta L$

Figure 2: Déplacement $u(x)$ dans le régime de compression homogène : linéaire, de pente $-\Delta L/L$.

$\square$

**Commentaire.** Piège : $u$ est le déplacement (décroissant), non l'élongation ; la pente doit être
négative (contraction).

**Question 8**

**Stratégie.** Compter les chaînes de ressorts orientées selon $Ox$ (section $e\times l$) et le nombre de ressorts
par chaîne ( $L/a$).

**Rédaction.** La section droite $(Oy,Oz)$ contient $\frac{e}{a} \cdot \frac{l}{a}$ chaînes ; chaque chaîne compte $\frac{L}{a}$ ressorts

selon $Ox$. Nombre total :
$N = \frac{el}{a^{2}} \cdot \frac{L}{a} = \frac{elL}{a^{3}} .$

$\square$

**Commentaire.** Piège : seuls les ressorts orientés selon $Ox$ travaillent (compression uniaxiale
sans déformation transverse imposée).

**Question 9**

**Stratégie.** Répartir $\Delta L$ sur les $L/a$ ressorts d'une chaîne, puis sommer sur les $N$ ressorts.
**Rédaction.** Une chaîne de $L/a$ ressorts se raccourcit de $\Delta L$, donc chaque ressort de $\delta = \frac{\Delta L}{L/a} =$

$\frac{a\Delta L}{L}$. L'énergie totale :

$E_{p}^{L} = N \cdot \frac{1}{2}\kappa\delta^{2} = \frac{elL}{a^{3}} \cdot \frac{1}{2}\kappa\Bigl(\frac{a\Delta L}{L}\Bigr)^{2} = \frac{1}{2} \frac{\kappa}{a} \frac{el}{L} \Delta L^{2}.$

Avec $K = \kappa/a$,
$E_{p}^{L} = \frac{1}{2} K \frac{el}{L} \Delta L^{2} .$

$\square$

**Commentaire.** La grandeur $K = \kappa/a$ (raideur par unité de longueur) est un module d'élasticité
en Pa : c'est elle qui portera toute la suite.
## III. Flexion

**Question 10**

**Stratégie.** La fibre neutre garde la longueur $L$ ; elle épouse un arc de cercle de rayon $R_{C}$ et d'angle
$\theta$.
**Rédaction.** $R_{C}$ est le rayon de courbure de la fibre neutre. Sa longueur, inchangée, vaut l'arc :

$L = R_{C} \theta .$

$\square$

**Commentaire.** Relation géométrique élémentaire (arc = rayon $\times$ angle) mais indispensable
pour la suite.

**Question 11**

**Stratégie.** La fibre à la distance $r$ de la neutre est un arc de rayon $R_{C} + r$ et de même angle $\theta$ ;
comparer sa longueur à $L$.
**Rédaction.** Longueur de la fibre : $\ell(r) = (R_{C} + r)\theta$. Élongation :

$\Delta L(r) = (R_{C} + r)\theta - R_{C}\theta = r\theta = \frac{rL}{R_{C}}$

(en utilisant $\theta = L/R_{C}$). Elle est positive du côté extérieur ( $r > 0$, extension) et négative du côté
intérieur.

$\square$

**Commentaire.** Le caractère algébrique de $r$ garantit automatiquement le signe (extension ou
compression).

fi $r$ bre $r > 0$

fibre neutre

$R_{C}$

$\theta$

$C$

Figure 3: Flexion en arc de cercle : la fibre neutre (pointillés) garde la longueur $L = R_{C}\theta$ ; une fibre
à la distance $r$ s'allonge de $rL/R_{C}$.

**Question 12**

**S** $L$ **t** e **r** t **at** d **é**'é **g** l **i** o **e** n**.** gAatpiopnliq $\Delta$ u $L$ er $(r$ la$)$.Q9 à l'élément d'épaisseur $dr$ (donc « $e$ » $\rightarrow dr$), de largeur $l$, de longueur

**Rédaction.** En remplaçant dans $E_{p}^{L} = \frac{1}{2}K\frac{el}{L}\Delta L^{2}$ l'épaisseur $e$ par $dr$ et $\Delta L$ par $rL/R_{C}$ :

$dE_{p} = \frac{1}{2} K \frac{ldr}{L}\Bigl(\frac{rL}{R_{C}}\Bigr)^{2} = \frac{1}{2} K \frac{lL}{R^{2}}_{C} r^{2} dr .$

$\square$

**Commentaire.** Piège : c'est bien l'épaisseur $e$ (direction $Oz$) qui devient $dr$, la longueur $L$
(direction $Ox$) et la largeur $l$ restant inchangées.

**Question 13**

**Stratégie.** Intégrer sur $r \in [-e/2, e/2]$.

**Rédaction.**
$E_{p}^{L} = \frac{1}{2}K \frac{lL}{R^{2}}\int_{C -e/2}^{e/2} r^{2} dr = \frac{1}{2}K \frac{lL}{R^{2}} \cdot \frac{e^{3}}{12} = \frac{1}{24} K \frac{Lle^{3}}{R^{2}} , A = \frac{1}{24}.$

$C C$
en utilisant $\int_{-e/2}^{e/2} r^{2}dr = \frac{2}{3}\Bigl(\frac{e}{2}\Bigr)^{3} = \frac{e^{3}}{12}$.

$\square$

**Commentaire.** Question discriminante : l'intégrale symétrique donne $e^{3}/12$ (et non $e^{3}/3$). La
dépendance en $e^{3}$ est le résultat physique majeur : une plaque épaisse est bien plus rigide en flexion.
## IV. Relation de dispersion des ondes de flexion

**Question 14**

**Stratégie.** Petite pente : l'inclinaison est la dérivée spatiale de la déformée.

**Rédaction.** En régime de faibles déformations, $tan\alpha \simeq \alpha$ et la pente locale vaut

$\alpha(x,t) = \frac{\partial Z}{\partial x} .$

$\square$

**Commentaire.** L'hypothèse « faibles déformations » est explicitement rappelée par l'énoncé :
c'est elle qui autorise $\alpha \simeq \partial_{x}Z$ et $1/R_{C} \simeq \partial_{x}^{2}Z$.

**Question 15**

**Stratégie.** Reprendre la Q13 localement ( $L \rightarrow dx$, $1/R_{C} = \partial_{x}^{2}Z$) et int $é_{3}$ gre $r_{2}$ su $r_{2} \lambda$.

**Rédaction.** L'énergie d'un élément de longueur $dx$ est $dE_{p} = AKle (\partial_{x}Z) dx$, d'où

$E_{p}^{\lambda} = AKle\int_{0}^{3}^{\lambda} \Bigl(\frac{\partial^{2}Z}{\partial x^{2}}\Bigr)^{2}dx.$

Avec $Z = a_{Z} sin(kx - \omega t)$, $\partial_{x}^{2}Z = -a_{Z}k^{2} sin$, et $\int_{0}^{\lambda} sin^{2} = \lambda/2$ :

$\lambda 3 2 4 3 2 4$
$E_{p} = AK l e a_{Z} k \frac{\lambda}{2} = \frac{Kle a_{Z}k \lambda}{48} .$

$\square$

**Commentaire.** Le facteur $k^{4}$ (courbure au carré) est la clé de la dispersion à venir.

**Question 16**

**Stratégie.** Masse par unité de longueur $\rho el$ (toute la section se déplace transversalement à la vitesse
$\partial_{t}Z$).

**Rédaction.**

$E_{c}^{\lambda} = \int_{0}^{\lambda} \frac{1}{2} \rho el \Bigl(\frac{\partial Z}{\partial t}\Bigr)^{2}dx = \frac{1}{2} \rho el a_{Z}^{2}\omega^{2} \frac{\lambda}{2} = \frac{\rho ela_{Z} \omega \lambda}{4}^{2 2} .$

$\square$

**Commentaire.** Piège : la masse linéique est $\rho\times$ (section $el$), pas $\rho e$.

**Question 17**

**Stratégie.** Égaler les moyennes temporelles (ici $E_{p}^{\lambda}$ et $E_{c}^{\lambda}$ sont déjà constantes) et injecter $A = 1/24$.

**Rédaction.** $\langle E_{p}^{\lambda}\rangle = \langle E_{c}^{\lambda}\rangle$ :

$3 2 4 2 2 2$
$\frac{Kle a_{Z}k \lambda}{48} = \frac{\rho ela_{Z}\omega \lambda}{4} =\Rightarrow \frac{Ke^{2}k^{4}}{12} = \rho\omega .$

Soit, en posant $c^{2} = K/\rho$,
$12\omega^{2} = e^{2}c^{2}k^{4} .$

$\square$

**Commentaire.** Question centrale : l'apparition de $k^{4}$ (et non $k^{2}$) signe une propagation
dispersive.

**Question 18**

**Stratégie.** Identifier $c$ dans $12\omega^{2} = e^{2}c^{2}k^{4}$ puis évaluer numériquement.

**Rédaction.**
$\sqrt{2,8 \times 10^{7}}\surd 3$
$c = \frac{K}{\rho} = \frac{70 \times 10^{9}}{2500} = \surd \approx 5,3 \times 10$ m/s$.$

$c \approx 5,3$ km/s : c'est la célérité des ondes de compression (Q5–6), ordre de grandeur typique de la
vitesse du son dans un solide (verre). Attention, ce n'est pas la vitesse de propagation des ondes de
flexion, qui dépend de $k$.
$\square$
$6 \sqrt{28} 3$
**Commentaire.** Sans calculatrice : $70/2,5 = 28$, $\times10$ , $\approx 5,3$, $\times10$ .

**Question 19**

**Stratégie.** De $\omega = \surd_{\frac{ec}{12}} k^{2}$, calculer $v_{\varphi} = \omega/k$ et $v_{g} = d\omega/dk$.

**Rédaction.** $\omega = \surd_{\frac{ec}{12}}k^{2}$ donne

$v_{\varphi} = \frac{\omega}{k} = \frac{ec}{12} k, v_{g} = \frac{d\omega}{dk} = 2 \surd_{\frac{ec}{12}} k = .$
$\sqrt{2v_{\varphi}}$

$\sqrt{f}\sqrt{f}\surd$
Comme $k \propto \omega \propto$ , les deux vitesses croissent en : les hautes fréquences se propagent
plus vite. Conséquence sur un paquet d'ondes : milieu dispersif, le paquet s'étale au cours de la
propagation et se « désaccorde » (les composantes rapides de haute fréquence prennent de l'avance
sur les basses).
$\square$

**Commentaire.** Résultat exploité aux Q26–29 : la dispersion des ondes de flexion est le cœur
physique de tout le problème.

**Question 20**

**Stratégie.** Substituer $\omega^{2} \rightarrow -\partial_{t}^{2}$, $k_{2}^{4} \rightarrow +\partial_{x 2}^{4}$ dans $12_{4}\omega^{2} = e_{4}^{2}c^{2}k^{4}$. $2 2 2 4$

**Rédaction.** Pour une OPPH, $\omega Z = -\partial_{t} Z$ et $k Z = \partial_{x}Z$. Alors $12(-\partial_{t} Z) = e c \partial_{x}Z$, soit

$\frac{\partial^{2}Z}{\partial t^{2}} + \frac{e^{2}c^{2}}{12} \frac{\partial^{4}Z}{\partial x^{4}} = 0 .$

Commentaire des termes : $\partial_{t}^{2}Z$ est le terme d'inertie (accélération transverse $\times$ masse linéique) ;
le terme en $\partial_{x}^{4}Z$ traduit la rigidité en flexion (force de rappel $\propto$ dérivée quatrième, i.e. courbure
de la courbure). L'ordre quatre en espace (au lieu de deux dans d'Alembert) est la signature de la
dispersion.
$\square$

**Commentaire.** C'est l'équation de poutre/plaque (Euler–Bernoulli). Piège de signe : les deux
termes sont de même signe (somme nulle).

$\omega$

$\omega \propto k (_{2}$ non dispersif)
$\omega \propto k$ (flexion)

$\frac{k}{2}$

Figure 4: Relation de dispersion des ondes de flexion (parabole $\omega \propto k$ ) comparée au cas non dispersif
(droite). La courbure du graphe traduit $v_{g} = 2v_{\varphi}$ et la dépendance en fréquence des vitesses.
## V. Applications

**Question 21**

**Stratégie.** Citer un système où une condition aux limites périodique quantifie un nombre d'onde.
**Rédaction.** La condition de périodicité (la déformée doit se refermer sur elle-même) quantifie $k$.
On la retrouve, en physique quantique, pour une particule confinée sur un anneau (modèle de Bohr
: la circonférence contient un nombre entier de longueurs d'onde de de Broglie), ce qui quantifie
l'énergie.
$\square$

**Commentaire.** Toute réponse pertinente (particule dans un puits infini, modes d'une
corde/cavité) est acceptable ; le point-clé demandé est la condition périodique, mieux illustrée par
l'électron sur un anneau.

**Question 22**

**Stratégie.** Le périmètre doit contenir un nombre entier de longueurs d'onde.
**Rédaction.** Périodicité : $2\pi R_{0} = n\lambda = n \frac{2\pi}{k}$, $n \in \mathbb{N}$, d'où

$k_{n} = \frac{n}{R_{0}} .$

$\square$

**Commentaire.** Piège : c'est le périmètre $2\pi R_{0}$, pas le rayon, qui intervient.

**Question 23**

**Stratégie.** La figure 5 (ellipse à deux directions en opposition de phase) est le mode $n = 2$ ; dessiner
$n = 1$.
**Rédaction.** Le premier mode $n = 1$ ( $k = 1/R_{0}$, une seule longueur d'onde sur le tour)
correspond à une déformée $\propto cos\theta$ : un bombement d'un côté, un creux diamétralement opposé. Le
cercle se déplace globalement d'un côté puis de l'autre : c'est en fait une translation d'ensemble de
l'anneau (aucune fibre n'est réellement étirée), de courbure moyenne nulle. Ce mode ne stocke pas
d'énergie élastique et ne « chante » pas : c'est pourquoi le premier mode réellement vibrant (celui
de la figure 5) est $n = 2$.

**in out**

Figure 5: Premier mode $n = 1$ de l'anneau : déformée $\propto cos\theta$, équivalente à une translation
d'ensemble (pointillés = repos).

$\square$

**Commentaire.** Piège conceptuel : $n = 1$ n'est pas une vraie vibration élastique (translation),
d'où la sélection naturelle de $n = 2$ (Q24).

**Question 24**

**Stratégie.** Injecter $k_{2} = 2/R_{0}$ dans $\omega = \surd\frac{ec}{12}k^{2}$, puis $f = \omega/2\pi$.

**Rédaction.**

$\omega_{2} = \sqrt{\pi R^{2}}_{\frac{ec}{12}}\Bigl(\frac{2}{R_{0}}\Bigr)^{2} = \sqrt{\pi R^{2}}\frac{c}{R^{2}}_{\frac{4e}{12} 0} = \surd\frac{c}{R^{2}}_{\frac{2e}{3} 0}, f_{2} = \frac{\omega_{2}}{2\pi} = \surd_{\frac{ec}{3}} 0 = \surd_{\frac{e}{3}} 0\surd\frac{K}{\rho} .$

$\square$

$\sqrt{K/\rho}$
**Commentaire.** Bien garder $c =$ pour l'A.N.

**Question 25**

**Stratégie.** A.N. avec $e = 0,5$ mm, $R_{0} = 2$ cm, $c \approx 5,3 \times 10^{3}$ m/s.

**Rédaction.**

$f_{2} = \frac{(5 \times 1 -^{4})(5,3 \times 10^{3})}{\pi (2 \times 10^{-2})^{2}}\sqrt{3}_{\frac{0}{3}}= \frac{2,65}{\pi \times 4 \times 10^{-4}}\surd \approx 1,2 \times 10^{3}$ Hz$.$

$f_{2} \approx 1,2$ kHz : fréquence audible, cohérente avec le tintement aigu d'une flûte à champagne. Le
modèle simplifié rend bien l'ordre de grandeur.
$\square$

**Commentaire.** Sans calculatrice, exiger seulement l'ordre de grandeur ( $\sim$ kHz).

**Question 26**

$\sqrt{K/\rho}$
**Stratégie.** Comparer $6$ km/s à la célérité de compression $c =$ avec $K = 100$ GPa, $\rho = 2800$.

**Rédaction.**
$\sqrt{3,57 \times 10^{7}} 3$
$c = \frac{100 \times 10^{9}}{2800} = \surd \approx 6,0 \times 10$ m/s$.$

On retrouve $\approx 6$ km/s : la valeur des ondes P est cohérente, ces ondes étant bien des ondes de
compression longitudinales (Q5, non dispersives).
$\square$

**Commentaire.** La concordance avec la théorie « compression » (et non « flexion ») est le point
à souligner.

**Question 27**

**Stratégie.** Les ondes de flexion sont dispersives : une vitesse unique ne peut être qu'une vitesse de
transport d'énergie/de paquet.
**Rédaction.** Pour une onde de flexion, $v_{\varphi}$ et $v_{g}$ dépendent de la fréquence : parler d'« une »
vitesse n'a de sens que pour la vitesse à laquelle se propage l'énergie (le train d'ondes), c'est-à-dire
la vitesse de groupe. La valeur de 4 km/s doit donc s'entendre comme une vitesse de groupe (à une
fréquence donnée).
$\square$

**Commentaire.** Piège : justifier par le transport d'information/énergie ( $v_{g}$), non par la phase.

**Question 28**

$e$
**Stratégie.** Utiliser $v_{g} = \surd_{\frac{c}{3}} k = 4$ km/s pour extraire $k$ puis $\lambda = 2\pi/k$.

$e 3$
**Rédaction.** Avec $v_{g} = 2v_{\varphi} = \surd_{\frac{c}{3}}k$, $e = 30$ km, $c \approx 6,0 \times 10$ m/s :

$\sqrt{3}$
$k = \frac{v_{g}}{ec} = \frac{1,73 \times 4 \times 10^{3}}{3 \times 10^{4} \times 6,0 \times 10^{3}} \approx 3,9 \times 10^{-5} m^{-1}, \lambda = \frac{2\pi}{k} \approx 1,6 \times 10^{5}$ m $\approx 160$ km $.$

Ordre de grandeur très grand : rappel des limites du modèle « flexion » pour la croûte terrestre
(assimilation abusive signalée par l'énoncé).
$\square$

**Commentaire.** On pouvait aussi conserver $v_{\varphi}$ ; l'énoncé fixant $v_{g}$ (transport), la valeur retenue
est $\lambda \sim$ centaine de km.

**Question 29**

**Stratégie.** Interpréter le diagramme temps–fréquence par la dispersion : chaque impact large bande
s'étale en fréquence à l'arrivée.
**Rédaction.** On observe deux trains d'ondes (deux impacts), décalés dans le temps. Chacun t
un glissando : l'impact émet toutes les fréquences en même temps, mais la dispersion ( $v_{g} \propto \surd^{\frac{es}{f}}$)

fait arriver d'abord les hautes fréquences puis les basses. À distance fixée du récepteur, la fréquence
instantanée décroît donc au cours du temps : d'où l'aspect « chirp » (le fameux son de « pistolet
laser » sur la glace). La courbe de chaque impact matérialise la loi $t\rightarrow f$ imposée par la dispersion.
$\square$

**Commentaire.** Piège : bien relier le sens du chirp à $v_{g}$ croissant avec $f$ (hautes fréquences en
tête).

$f$
impact 1 impact 2

$t$

Figure 6: Allure du spectrogramme : deux impacts, chacun donnant un chirp descendant (hautes
fréquences reçues en premier), signature de la dispersion.

**Question 30**

**Stratégie.** Exprimer $v_{g}(f)$ ; sa dépendance en $e$ permet de remonter à l'épaisseur.
$2 4\pi f c \surd 2 \surd_{e}$
**Rédaction.** On a $v_{g} = \surd_{\frac{e}{3}}$ (en éliminant $k$ entre $\omega = \frac{ec}{12}k$ et $v_{g} = \frac{c}{3}k$). Le temps

d'arrivée d'une composante de fréquence $f$, à la distance $x$ de l'impact, vaut
$t(f) = \frac{x}{v_{g}(f)} = \sqrt{3}_{\frac{x}{4\pi f ec/}}\surd .$

En mesurant la pente de la courbe $t(f)$ du chirp (figure 6) et en connaissant $c$ (propriétés de la glace)
et la distance $x$, on isole l'unique inconnue $e$ : l'épaisseur de la glace se déduit de la loi de dispersion
mesurée.
$\square$

**Commentaire.** La distance $x$ peut s'obtenir par ailleurs (deux capteurs, ou temps entre onde
directe et onde acoustique) ; l'idée à valoriser est : dispersion mesurée $\Rightarrow$ épaisseur.

**Question 31**

**Stratégie.** L'étalement temporel du chirp croît avec la distance. $\bigl( \bigr)$
**Rédaction.** Le décalage temporel entre deux fréquences vaut $\Delta t = x 1/v_{g}(f_{2})-1/v_{g}(f_{1}) \propto x$.
À 500 m, le glissando est $\sim 10$ fois plus long et plus lent qu'à 50 m (où il ressemble à un « clic
» bref) ; de plus, les hautes fréquences sont davantage atténuées à grande distance. Le son perçu
(durée et balayage de hauteur) diffère donc nettement selon la distance.
$\square$

**Commentaire.** Argument principal : étalement dispersif $\propto x$ (avec en second lieu l'atténuation
sélective des hautes fréquences).
## VI. Détection des ondes de flexion : vibrométrie laser

**Question 32**

**Stratégie.** Suivre l'amplitude le long de chaque trajet : $\surd$ c que séparatrice idéale transmet/réfléchit
$\frac{ha}{2}$
la moitié de l'énergie, donc multiplie l'amplitude par $1/$ .
**Rédaction.** Rayon de référence $OS_{0}S_{1}M_{1}S_{1}S_{3}P$ : réflexion sur $S_{0}$, t $\surd$ r smission $S_{1}$, réflexion
$\frac{an}{2}$
$M_{1}$ (miroir, facteur $1$), réflexion $S_{1}$, transmission $S_{3} \Rightarrow$ quatre facteurs $1/$ :

$a_{1} = \Bigl(\surd\frac{1}{2}\Bigr)^{4}a_{0} = \frac{a0}{4} .$

Rayon sonde $OS_{0}S_{2}M_{2}S_{2}S_{3}P$ : $\surd$ ansmission $S_{0}$, transmission $S_{2}$, réflexion $M_{2}$, réflexion $S_{2}$,
$\frac{tr}{2}$
réflexion $S_{3} \Rightarrow$ quatre facteurs $1/$ :

$a_{2} = \frac{a0}{4} = a_{1}.$

Pourquoi une séparatrice en $S_{1}$ et non un simple miroir ? Le rayon de référence doit à la fois
traverser $S_{1}$ (aller vers $M_{1}$) et être renvoyé par $S_{1}$ vers la photodiode au retour : un miroir plein
bloquerait l'aller ; seule une lame semi-réfléchissante sépare les faisceaux contra-propageants.
$\square$
$\sqrt{2}$
**Commentaire.** Piège classique : raisonner en énergie ( $1/2$) au lieu d'amplitude ( $1/$ ) ; l'égalité
$a_{1} = a_{2}$ garantit le meilleur contraste des franges (Q46).

**Question 33**

**Stratégie.** $\varphi = \omega_{l}t - \frac{2\pi}{\lambda_{l}}($ chemin optique$)$, en sommant tous les segments (aller-retour comptés

deux fois).
**Rédaction.** Longueurs : référence $L_{1} = d + d + 2(d + \varepsilon) + d + d = 6d + 2\varepsilon$ ; sonde $L_{2} =$
$d + d + 2(D + z) + d + d = 4d + 2D + 2z(t)$. D'où, avec $\omega = 2\pi f$ ,
$\frac{l l}{\bigl( \bigr)}$
$\varphi_{1} = \omega_{l}t - \frac{2\pi}{\lambda_{l}} (6d + 2\varepsilon) , \varphi_{2} = \omega_{l}t - \frac{2\pi}{\lambda_{l}} 4d + 2D + 2z(t) .$

$\square$

**Commentaire.** Piège : compter deux fois les segments parcourus à l'aller et au retour ( $S_{1}M_{1}$
et $S_{2}M_{2}$).

**Question 34**

**Stratégie.** Interférences possibles si la différence de marche reste inférieure à la longueur de
cohérence temporelle du laser.
**Rédaction.** Différence de marche $\delta = L_{1}-L_{2} = 2d+2\varepsilon-2D-2z(t)$. Les franges n'apparaissent
qpuoertseis $\vert$ u $\delta\vert$ r $\lesssim$ l'é $\ell c_{c}$ ar(tlodnegsuedueruxdebcraoshé:rence $\ell_{c} = c_{0}/\Delta f_{l}$). Comme $z$ et $\varepsilon$ sont microscopiques, la condition

$\vert D - d\vert \lesssim \frac{\ell_{c}}{2}, \ell_{c} = \frac{c_{0}}{\Delta f_{l}}$

et non sur $D$ seul. Ordre de grandeur de $D$ : pour un laser monomode, $\Delta f_{l} \sim 1$ MHz donne
$\ell$ Ls $a^{c}$ en $=$ cshdo $ci^{0}$ iffix$/\Delta$ c $D$ u $f$ l $t^{l}=$ é $\sim$ t $d$ ra $3$ avn $\times$ anilu $1$ le $0$ le $r^{2}$ à $2$ m $dD$,$-$ dd $2$ oe $D$ nlc'oeurtdnrneeetdloauliésmrsaeèntqcreeu,e $\vert$ c $D$ leaq$-$ cuoi $d$ n $\vert$ etsrdtibebupiteilnounsli'ei $\sim$ nutré $2$ sr $\varepsilon$ êd,titzrdaè'isunnepesetmditeeesmu:rècet'resesastn;slecoronéngtplaaecugtet.

optimal.
$\square$

**Commentaire.** Le concept attendu est la cohérence temporelle, pas seulement une égalité
géométrique.

**Question 35**

**Stratégie.** Intensité $\propto \langle(s_{1} + s_{2})^{2}\rangle$, moyenne sur la période optique : le terme somme (à $2\omega_{l}$)
s'annule, seul survit le terme en $cos(\varphi_{1} - \varphi_{2})$.
**Rédaction.** Avec $a_{1} = a_{2} \equiv a$ et $\langle cos^{2}\rangle = 1/2$ :

$\langle(s_{1} + s_{2})^{2}\rangle = \frac{a^{2}}{2} + \frac{a^{2}}{2} +2a^{2}\langle cos\varphi_{1} cos\varphi_{2}\rangle.$

$i_{nten}\{_{sit}\}_{és}\{_{pr}\}_{opres}$

Or $2cos\varphi_{1} cos\varphi_{2} = cos(\varphi_{1} + \varphi_{2}) + cos(\varphi_{1} - \varphi_{2})$ ; le premier terme oscille à $2\omega_{l}$ et sa moyenne est
nulle. Avec $D = d$,
$\varphi_{1} - \varphi_{2} = \frac{2\pi}{\lambda_{l}}\bigl(4d + 2D + 2z - 6d - 2\varepsilon\bigr) = \frac{4\pi}{\lambda_{l}}\bigl(z(t) - \varepsilon\bigr).$

Donc $\langle(s_{1} + s_{2})^{2}\rangle = a^{2}\Bigl(1 + cos\bigl(\frac{4\pi}{\lambda_{l}}(z - \varepsilon)\bigr)\Bigr)$, et la tension (proportionnelle à l'intensité) :

$U(t) = U_{0}\Bigl(1 + cos\Bigl(4\pi \frac{z(t) - \varepsilon}{\lambda_{l}}\Bigr)\Bigr) .$

$\square$

**Commentaire.** Question charnière : bien justifier la disparition du terme à $2\omega_{l}$ par la lenteur
de la photodiode.

**Question 36**

**Stratégie.** Développer $cos$ au 2e ordre pour $4\pi a_{z}/\lambda_{l} \ll 1$, $\varepsilon = 0$.
**Rédaction.** $z = a_{z} sin\omega t$, et $cos(x) \simeq 1 - x^{2}/2$ :

$U(t) \simeq U_{0}\Bigl(2 - \frac{1}{2}\bigl(\frac{4\pi az}{\lambda_{l}}\bigr)^{2} sin^{2} \omega t\Bigr).$

La tension reste quasi constante $\approx 2U_{0}$, avec une faible ondulation à la fréquence double $2\omega$ (via
$sin^{2}$). Commentaire : au contact optique ( $\varepsilon = 0$) on est à un extremum de frange, où $dU/dz \approx 0$ :
la sensibilité est nulle au premier ordre, le signal est faible et à $2\omega$.

$U$

$2U_{0}$

$t$

Figure 7: Q36 : $U(t)$ au contact optique, très faibles vibrations. Tension quasi constante $\approx 2U_{0}$ avec
faible ondulation à $2\omega$ : sensibilité nulle.

$\square$

**Commentaire.** Piège : le doublement de fréquence ( $sin^{2}$) montre que le contact optique est le
pire réglage.

**Question 37**

**Stratégie.** Se placer en quadrature (flanc de frange), où $dU/dz$ est maximal.
$\pi/2$ **R**, s **é** o **d** it **a** ( **c** a **t** u **io** to **n** u**.** r Ldae $z$ se $\approx$ ns $0$ ib)ilité $dU/dz = -U_{0}\frac{4\pi}{\lambda_{l}} sin\bigl(\frac{4\pi(z-\varepsilon)}{\lambda_{l}}\bigr)$ est maximale quand l'argument vaut

$\frac{4\pi\varepsilon}{\lambda_{l}} = \frac{\pi}{2} =\Rightarrow \varepsilon = \frac{\lambda_{l}}{8} \approx 39$ nm $.$

Il faut donc régler la vis pour placer $M_{1}$ à la mi-frange. Précision : un écart $\delta\varepsilon$ change la phase de
$4\pi \delta\varepsilon/\lambda_{l}$ ; pour rester proche de la quadrature il faut $\delta\varepsilon \ll \lambda_{l}$, typiquement quelques nanomètres
(précision nanométrique).
$\square$

**Commentaire.** Piège : la vis micrométrique doit être réglée à une fraction de $\lambda_{l}$, exigence
sévère.

**Question 38**

**Stratégie.** Reprendre $U(t)$ avec $\varepsilon = \lambda_{l}/8$ : le cosinus devient un sinus, linéaire en $z$.

**Rédaction.** $U(t) = U_{0}\bigl(1 + cos(\frac{4\pi z}{\lambda_{l}} - \frac{\pi}{2})\bigr) = U_{0}\bigl(1 + sin \frac{4\pi z}{\lambda_{l}}\bigr)$. Pour $4\pi a_{z}/\lambda_{l} \ll 1$ :

$U(t) \simeq U_{0}\Bigl(1 + \frac{4\pi a_{z}}{\lambda_{l}} sin\omega t\Bigr).$

La tension est sinusoïdale à la fréquence $\omega$ de la vibration, d'amplitude $U_{0} 4\pi a_{z}/\lambda_{l}$ : mesure directe
et linéaire de $a_{z}$.

$U$

$U_{0}$

$t$

Figure 8: Q38 : réglage optimal (quadrature). $U(t)$ sinusoïdale à la fréquence $\omega$ de vibration,
proportionnelle à $a_{z}$.

$\square$

**Commentaire.** Contraste avec la Q36 : quadrature $\Rightarrow$ signal à $\omega$ (et non $2\omega$), maximal.

**Question 39**

**S** $\vert z\dot$ **t** $\vert$ **r** e **a** s **t** t **é** g **g** r **i** a **e** n**.** dPeo. ur $a_{z} \gg \lambda_{l}$, l'argument $4\pi z/\lambda_{l}$ balaie de nombreux tours : franges denses où la vitesse

$za_{z}=\omega$ **R** $\vert\pm c$ **é** $oa$ **d** $s$ **a** $\omega$ ( **c** $tz\dot\vert$ **ti** $=$: **on** l $0$ e**.**)s. o $UU$ sc $((t$ i $t$ l$))$ lae $=$ tsito $U$ nu $s^{0}$ n $\bigl($ s $1$ torn $+$ atin $c$ s $o$ ed $s$ re $($ r $é^{\frac{4\pi az}{\lambda_{l}}}$ fersanag $s$ u $i$ e $n$ sp $\omega$ ma $t$ s$)$ os $\bigr)$ da.guelLépaeanfrr«é $z$ qdu $=$ eenn $0$ scie(t $\omega$ éi $t$ n»s. $=$ ta $0$ n$,$ ta $\pi$ n)éeetdéetsiréferasnaguexs $\propto$ ext $\vert$ r $z\dot$ é $\vert$ m $=$ a

$z$

$U z = 0 z = +_{az}$
$2U0$

$U0$

$t$

**période de vibration** $1/f$

Figure 9: Q39 : $a_{z} \gg \lambda_{l}$. Franges denses aux passages par $z = 0$ (vitesse maximale), espacées aux
points de rebroussement $z = \pm a_{z}$.

$\square$

**Commentaire.** Le nombre de franges par demi-période est $\sim 4a_{z}/\lambda_{l}$ : idée exploitée en Q40.

**Question 40**

**Stratégie.** Compter les franges : le déphasage total sur une demi-période donne $a_{z}$.
**Rédaction.** Quand $z$ passe de $-a_{z}$ à $+a_{z}$, l'argument varie de $\frac{4\pi(2a_{z})}{\lambda_{l}} = \frac{8\pi a_{z}}{\lambda_{l}}$, soit $\mathcal{N} = \frac{4a_{z}}{\lambda_{l}}$

franges. En comptant $\mathcal{N}$ maxima sur une demi-période à l'oscilloscope,

$a_{z} = \frac{\mathcal{N} \lambda_{l}}{4} .$

$\square$

**Commentaire.** Méthode robuste (indépendante du réglage $\varepsilon$), au prix d'une résolution en $\lambda_{l}/4$.

**Question 41**

**Stratégie.** Le front suivant, distant de $\lambda = c_{0}T$, rattrape le miroir ; vitesse de rapprochement
$c_{0} - v$.

**Rédaction.** À $t = 0$ un front touche le miroir ; le suivant est à la distance $\lambda = c_{0}T$. Ils se
rapprochent à la vitesse relative $c_{0} - v$ (miroir fuyant à $v$), donc l'impact suivant a lieu après

$T^{\prime} = \frac{c_{0}T}{c_{0} - v} = \frac{T}{1 - v/c_{0}} \simeq T\Bigl(1 + \frac{v}{c_{0}}\Bigr) (v \ll c_{0}).$

Bien $T^{\prime} > T$ pour $v > 0$.
$\square$

**Commentaire.** Piège de signe : $v > 0$ correspond ici au miroir s'éloignant (dilatation de
période).

**Question 42**

**Stratégie.** Le miroir réémet vers $S_{2}$ : pendant $T^{\prime}$, le front avance de $c_{0}T^{\prime}$ (vers $S_{2}$) tandis que le
miroir recule de $vT^{\prime}$.

**Rédaction.** Entre deux fronts réémis, l'écart spatial (comptés vers $S_{2}$) vaut

$\lambda^{\prime\prime} = (c_{0} + v)T^{\prime}, T^{\prime\prime} = \frac{\lambda^{\prime\prime}}{c_{0}} = T^{\prime}\Bigl(1 + \frac{v}{c_{0}}\Bigr) .$

$\square$

**Commentaire.** Le double effet (réception mobile puis réémission mobile) est la subtilité de la
réflexion sur miroir mobile.

**Question 43**

**Stratégie.** Composer les deux étapes et linéariser.

**Rédaction.** $\prime_{\prime} \prime\Bigl( \Bigr) \Bigl( \Bigr)$
$T = T 1 + \frac{v}{c_{0}} = T \frac{1 + v/c_{0}}{1 - v/c_{0}} \simeq T 1 + \frac{2v}{c_{0}} .$

Donc $f^{\prime\prime} = 1/T^{\prime\prime} \simeq f_{l}\bigl(1 - 2v/c_{0}\bigr)$ et

$f_{D} = f^{\prime\prime} - f_{l} = -2f_{l} \frac{v}{c_{0}} .$

$\square$

**Commentaire.** Le facteur 2 (double passage / miroir) est le point à ne pas manquer.

**Question 44**

**Stratégie.** $f_{l} = c_{0}/\lambda_{l}$ ; amplitude de $f_{D}$ via $v_{max} = a_{z}\omega$.

**Rédaction.**
$f_{l} = \frac{c_{0}}{\lambda_{l}} = \frac{3 \times 10^{8}}{315 \times 10^{-9}} \approx 9,5 \times 10^{14}$ Hz$.$

Vitesse maximale de la plaque : $v_{max} = a_{z} \omega = a_{z} 2\pi f = (10^{-4})(2\pi \times 10^{3}) \approx 0,63$ m/s. Amplitude
du décalage :
$\vert f_{D}\vert_{max} = 2f_{l}\frac{v_{max}}{c_{0}} = 2 \times 9,5 \times 10^{14} \times \frac{0,63}{3 \times 10^{8}} \approx 4$ MHz $.$

$\square$

**Commentaire.** Ordre de grandeur clé : $f_{D} \sim$ MHz $\ll f_{l} \sim 10^{15}$ Hz, ce qui rend le battement
mesurable.

**Question 45**

**Stratégie.** Sonde décalé à $f_{l} +f_{D}$ ; les phases fixes ( $6d$) se compensent, il reste un battement à $f_{D}$.
**Rédaction.** Avec $\varepsilon = 0$, $D = d$ ( $L_{1} = L_{2} = 6d$) :

$\varphi_{1} = 2\pi f_{l} t - \frac{2\pi}{\lambda_{l}}6d, \varphi_{2} = 2\pi(f_{l} + f_{D})t - \frac{2\pi}{\lambda_{l}}6d.$

L'énoncé demande l'intensité à un instant donné : on garde donc l'expression instantanée, sans
aucune moyenne. Avec $a_{1} = a_{2} = a$ et $2cos\alpha cos\beta = cos(\alpha + \beta) + cos(\alpha - \beta)$ :

$(s_{1} + s_{2})^{2} = a^{2}\bigl[cos^{2} \varphi_{1} + cos^{2} \varphi_{2} + cos(\varphi_{1} + \varphi_{2}) + cos(\varphi_{1} - \varphi_{2})\bigr],$

soit, en linéarisant les deux carrés,

$I \propto a^{2}\Bigl[1 + \frac{1}{2} cos2\varphi_{1} + \frac{1}{2} cos2\varphi_{2} + cos(\varphi_{1} + \varphi_{2}) + cos(\varphi_{1} - \varphi_{2})\Bigr]$

avec $\varphi_{1} - \varphi_{2} = -2\pi f_{D} t$ (battement lent) et $\varphi_{1} + \varphi_{2} \simeq 2\omega_{l}t +$ cste (terme rapide). L'intensité
instantanée contient donc à la fois des termes à $2\omega_{l}$ et le battement à $f_{D}$ ; c'est l'objet de la question
suivante de dire lesquels survivent à la détection.
$\square$

**Commentaire.** Ne pas moyenner ici : le terme à $2\omega_{l}$ doit rester visible, c'est son élimination
que la Q46 demande de justifier. Malgré des fréquences différentes, l'interférence subsiste sous forme
de battement à $f_{D}$.

**Question 46**

**Stratégie.** L'intégration doit éliminer $2f_{l}$ mais conserver $f_{D}$ : durée entre $1/f_{l}$ et $1/f_{D}$.
**Rédaction.** Il faut moyenner sur une durée $\tau_{int}$ telle que

$\frac{1}{f_{l}} \sim 10^{-15}$ s $\ll \tau_{int} \ll \frac{1}{f_{D}} \sim 2,5 \times 10^{-7}$ s$.$

Le temps de réponse de la photodiode ( $5$ ns) convient exactement. Sur cette durée, les trois termes
rapides de la Q45 ( $cos2\varphi_{1}$, $cos2\varphi_{2}$, $cos(\varphi_{1} + \varphi_{2})$, tous à $\sim 2\omega_{l}$) sont lissés à zéro, et il reste

$\langle I\rangle \propto a^{2}\bigl(1 + cos(2\pi f_{D} t)\bigr) :$

le battement lent à $f_{D}$ (MHz) survit, l'intensité reste donc variable dans le temps à la fréquence
Doppler.
$\square$

**Commentaire.** Le point-clé est la séparation des échelles de temps ( $10^{-15}$, $5\times10^{-9}$, $2,5\times10^{-7}$
s).

**Question 47**

**Stratégie.** Reprendre les phases en tenant compte du retard de propagation (temps de vol) du
faisceau sonde.
**Rédaction.** En écrivant les phases retardées ( $\varphi = 2\pi f(t - L/c_{0})$) :

$\varphi_{1} - \varphi_{2} = 2\pi f_{l}\frac{L_{2} - L_{1}}{c_{0}} - 2\pi f_{D} t + 2\pi f_{D}\frac{L_{2}}{c_{0}}.$

Avec $L_{1} = L_{2} = 6d$, le premier terme est nul et

$\varphi_{1} - \varphi_{2} = -2\pi f_{D}\Bigl(t - \frac{6d}{c_{0}}\Bigr).$

Le cosinus étant pair,

$U(t) = U_{0}\Bigl(1 + cos\bigl[2\pi f_{D}(t)(t - \tau)\bigr]\Bigr), \tau = \frac{6d}{c_{0}} = \frac{L_{2}}{c_{0}} .$

$\tau$ est le temps de vol de la lumière le long du trajet sonde.
$\square$

**Commentaire.** Question fine : $\tau$ est un retard de propagation, non un déphasage géométrique.

**Question 48**

**Stratégie.** A.N. de $\tau = 6d/c_{0}$.

**Rédaction.**
$\tau = \frac{6 \times 10^{-2}}{3 \times 10^{8}} = 2 \times 10^{-10}$ s $= 0,2$ ns$.$

Valeur minuscule, très inférieure à la période de vibration ( $1$ ms), à la période de battement ( $\sim 250$
ns) et même au temps de réponse de la photodiode ( $5$ ns) : le retard $\tau$ est totalement négligeable.
**Commentaire.** Conclusion : $U(t) \simeq U_{0}\bigl(1 + cos[2\pi f_{D}(t)t]\bigr)$ en pratique. $\square$

**Question 49**

**Stratégie.** $cos$ est pair en $f_{D}$, donc en $v$.
**Rédaction.** $U(t)$ ne dépend de la vitesse que via $cos(2\pi f_{D}t)$ avec $f_{D} = -2f_{l}v/c_{0}$. Comme
$cos$ est pair, $U$ est identique pour $+v$ et $-v$ : on ne peut pas distinguer si la plaque s'approche ou
s'éloigne. Le signe de $v$ (le sens du mouvement) est perdu.
$\square$

**Commentaire.** Cette indétermination motive l'ajout du décalage de Bragg (Q50).

**Question 50**

**Stratégie.** Le décalage constant $f_{B}$ déporte le battement à $f_{B} + f_{D}(t)$ : la symétrie est brisée.
**Rédaction.** Avec la cellule de Bragg, la sonde arrive à la fréquence $f_{l} + f_{B}$ (plus le Doppler),
d'où un battement à $f_{B} + f_{D}(t)$ :

$U(t) = U_{0}\Bigl(1 + cos\bigl[2\pi\bigl(f_{B} + f_{D}(t)\bigr)t\bigr]\Bigr) .$

La fréquence instantanée $f_{B} + f_{D} = f_{B} - 2f_{l}v/c_{0}$ passe au-dessus de $f_{B}$ quand $v < 0$ et en-dessous
quand $v > 0$. En mesurant si le battement est plus rapide ou plus lent que la porteuse $f_{B}$, on
retrouve le signe de $v$ : l'indétermination est levée.
$\square$

bien **C** d **o** é **m** fin **m** i. **entaire.** La porteuse $f_{B} = 40$ MHz $\gg \vert f_{D}\vert_{max} \approx 4$ MHz garantit que $f_{B} + f_{D} > 0$ reste

**Question 51**

**Stratégie.** Identifier la grandeur mesurée dans la fréquence du signal.
**Rédaction.** La fréquence instantanée du signal, $f_{B} + f_{D}(t) = f_{B} - 2f_{l} v(t)/c_{0}$, varie dans le
temps au rythme de la vibration : l'information (la vitesse $v(t)$) est codée dans la fréquence de la
porteuse, autour de $f_{B}$. C'est la définition d'une modulation de fréquence (FM).
$\square$

**Commentaire.** Bien opposer FM (fréquence porteuse d'information) à AM (amplitude
porteuse).

**Question 52**

**Rédaction.** Signal sinusoïdal de fréquence instantanée $f_{B} + f_{D}(t)$, comprimé/dilaté au rythme
(lent) de $v(t)$. Avec la convention de l'énoncé ( $f_{D} = -2f_{l} v/c_{0}$, $v > 0$ pour une plaque qui s'éloigne),
les oscillations sont resserrées là où $f_{D} > 0$, c'est-à-dire quand $v < 0$ et que la plaque s'approche, et
espacées là où $f_{D} < 0$, quand elle s'éloigne — en accord avec la Q50, où $f_{B} + f_{D}$ passe en dessous
de $f_{B}$ pour $v > 0$.

$U v < 0 v > 0$
$U0 + \hat{U}$

$U0$

$t$

**période de vibration** $1/f = 1$ **ms** $\gg 1/f_{B}$

Figure 10: Q52 : signal modulé en fréquence (modulation exagérée). La fréquence instantanée
$f_{B} + f_{D}(t)$ oscille au rythme de la vibration.

$\square$

**Commentaire.** Schéma qualitatif : montrer la variation de densité des oscillations.

**Question 53**

**Stratégie.** Loi des mailles sur le circuit $C$ en série, $R$ en sortie (filtre CR passe-haut).
**Rédaction.** $U = U_{C} + U_{s}$ avec $U_{s} = Ri$ et $i = C \frac{dU_{C}}{dt} = C \frac{d(U - U_{s})}{dt}$. Comme $i = U_{s}/R$ :

$\frac{U_{s}}{R} = C\Bigl(\frac{dU}{dt} - \frac{dU_{s}}{dt}\Bigr) =\Rightarrow \frac{dU}{dt} = \frac{U_{s}}{RC} + \frac{dU_{s}}{dt} .$

$\square$

**Commentaire.** Piège : $U_{s}$ est pris aux bornes de $R$ (sortie du montage dérivateur).

$C$

$U(t) R U_{s}(t)$

Figure 11: Q53 : montage CR (dérivateur). $C$ en série, sortie $U_{s}$ aux bornes de $R$.

**Question 54**

**Stratégie.** Régime dérivateur : $U_{s} \simeq RC \frac{dU}{dt}$ requiert $\frac{dU_{s}}{dt} \ll \frac{U_{s}}{RC}$, i.e. $RC$ très petit devant la

période du signal ( $\sim 1/f_{B}$).
**Rédaction.** La condition $\frac{dU_{s}}{dt} \ll \frac{U_{s}}{RC}$ impose $RC \ll \frac{1}{2\pi f_{B}} = \frac{1}{2\pi \times 40 MHz} \approx 4$ ns. On choisit

par exemple
$R = 100 \Omega, C = 10$ pF $\Rightarrow RC = 1$ ns $\ll 4$ ns $,$

et alors $U_{s} \simeq RC \frac{dU}{dt}$.

$\square$

**Commentaire.** Tout couple $(R,C)$ vérifiant $RC \ll 1/(2\pi f_{B})$ convient ; l'essentiel est de
justifier l'inégalité.

**Question 55**

**Stratégie.** $U_{s} \simeq RC \dot{U}$ : la dérivation transforme la FM en AM (amplitude $\propto$ fréquence
instantanée).
**Rédaction.** Avec $U = U_{0}(1 + cos\Phi)$, $\Phi(t) = 2\pi(f_{B} + f_{D}(t))t$ :

$U_{s} \simeq RC \dot{U} = -RC U_{0} 2\{\pi\bigl(f_{B} \}+\{f_{D}(t)\bigr)\}sin\Phi(t).$

$\Phi^{\prime}(t)$

C'est une oscillation rapide (à $\sim f_{B}$) dont l'amplitude est modulée par la fréquence instantanée
$f_{B} + f_{D}(t) = f_{B} - 2f_{l}v(t)/c_{0}$ : l'enveloppe suit la vitesse $v(t)$. La FM est devenue AM.

$U_{s}$
$1/f_{B}$
$U_{s,max}$ **enveloppe** $\propto f_{B} + f_{D}(t)$

$t$

$-Us,max$
$T_{vib} = 1/f (= 1$ **ms**$)$

Figure 12: Q55 : sortie $U_{s}(t)$ du dérivateur. Porteuse rapide ( $\sim f_{B}$) dont l'enveloppe (pointillés)
suit la vitesse $v(t)$ de la plaque.

$\square$

en m **C** o **o** d **m** e **m** « **e** v **n** it **t** e **a** ss **ir** e **e** »**.**. Le dérivateur réalise la **démodulation FM** $\rightarrow$ **AM**, principe même du vibromètre

**Question 56**

**Stratégie.** De l'enveloppe on tire $v(t)$, puis $a_{z}$ par $v_{max} = a_{z}\omega$ (ou par intégration).
**Rédaction.** L'enveloppe de $U_{s}$ donne la fréquence instantanée $f_{B} + f_{D}(t)$, donc

$f_{D}(t) = -2f_{l}\frac{v(t)}{c_{0}} =\Rightarrow v(t) = -\frac{c_{0}}{2f_{l}} f_{D}(t).$

La vibration étant $z = a_{z} sin\omega t$, on a $v(t) = a_{z}\omega cos\omega t$ ; en mesurant l'amplitude $v_{max}$ de l'enveloppe
(et la fréquence $\omega$ de sa modulation),

$a_{z} = \frac{v_{max}}{\omega} = \frac{c_{0}}{2f_{l}} \frac{\vert f_{D}\vert_{max}}{\omega} .$

Le signe de la relation $v = -c_{0}f_{D}/(2f_{l})$ disparaît en passant aux modules : $a_{z}$ est une amplitude,
donc positive. Contrôle numérique : $\frac{3 \times 10^{8} \times 4 \times 10^{6}}{2 \times 9,5 \times 10^{14} \times 2\pi \times 10^{3}} \approx 1 \times 10^{-4}$ m, on retrouve bien

$a_{z} = 100 \mu$ m.
(De façon équivalente, on intègre $v(t)$ dans le temps pour reconstruire $z(t)$ et lire son amplitude.)
$\square$

**Commentaire.** Contrairement à la mesure d'amplitude (Q40, comptage de franges), la mesure
Doppler fournit directement la vitesse, plus robuste sur une large gamme d'amplitudes.

**Fin du corrigé.**
