# Corrigé — Deuxième épreuve de physique

Concours commun Mines-Ponts, session 2026 — filière MPI
Le « jumping ring » d'Elihu Thomson

**Avertissement.** Le rapport du jury de la session 2026 n'est pas publié au moment où ce document
est rédigé. Celui-ci s'appuie donc uniquement sur l'énoncé et sur le programme officiel de physique de
la filière MPI (arrêté 2021). Aucune statistique, aucune attente et aucune citation ne sont attribuées
à un rapport : les blocs Commentaire du correcteur signalent les pièges intrinsèques de chaque
question — hypothèses à vérifier, cas dégénérés, erreurs de calcul ou de signe classiques.

**Thème et fil directeur.** Le sujet décortique une expérience de cours de 1877 : un anneau conducteur
posé sur une bobine alimentée en alternatif est éjecté vers le haut. La partie **I** construit, à partir
du seul théorème d'Ampère et de la conservation du flux magnétique, la composante radiale $B_{r}$ du
champ au-dessus de l'extrémité d'un solénoïde : c'est elle, et elle seule, qui produira une force axiale.
La partie **II** boucle l'induction (loi de Faraday, mutuelle $M(z)$, régime sinusoïdal forcé) et calcule
la valeur moyenne de la force de Laplace; le résultat central y est que sans auto-inductance, la force
moyenne est nulle. La partie **III** exploite la loi de force obtenue ( $\langle F_{z}\rangle_{t} = K^{\prime}/z^{5}$) en mécanique du
point : théorème de l'énergie cinétique, frottement quadratique puis linéaire, et intégration numérique
par schéma d'Euler. La partie **IV**, indépendante, fait un bilan thermique de l'anneau chauffé par
effet Joule et refroidi par conducto-convection.
mouLveemfielndtir $\rightarrow$ ectéecuhraueffstemdeonntc, cuhnaequcehamînaeilluonniqfouuern:isgséaonmt él'ternietrédeudcuhasumivpan $\rightarrow$ t. induction $\rightarrow$ force $\rightarrow$

**Carte stratégique** (déduite de la structure du sujet, aucun barème n'étant connu). Les quatre
parties sont explicitement déclarées indépendantes. Trois observations :
— Les questions **1 à 4** et **7** sont du cours strict (symétries, théorème d'Ampère, équations de
Maxwell, loi de Lenz) : elles se traitent vite et sans faute. La partie **IV** (questions 23 à 27) est
un bilan d'énergie standard, entièrement indépendant : c'est le second bloc à sécuriser.
— Le pivot du problème est la **question 5** : la conservation du flux donne $B_{r} = -\frac{r}{2} \partial_{z}B_{z}$, dont
découlent la question 6, puis toute la partie II (la force axiale vaut $-2\pi ai_{2}B_{r}$). Un candidat qui
échoue en 5 peut néanmoins repartir de la formule fournie par l'énoncé.
— Les questions **10 et 12** concentrent la difficulté technique (notation complexe, puis moyenne
d'un produit de deux sinusoïdes déphasées). La question **13** est la question d'interprétation du
sujet : elle ne demande aucun calcul mais l'exploitation d'un résultat, ce qui en fait souvent la
plus discriminante.

**Coquille de l'énoncé.** La page de données annonce « la perméabilité diélectrique du vide : $\mu_{0} =$
$4\pi \cdot10^{-7} H \cdot m^{-1}$ ». La constante $\mu_{0}$, en henry par mètre, est la perméabilité magnétique du vide; la
permittivité diélectrique est $\epsilon_{0}$, en farad par mètre. La valeur et l'unité étant correctes, on poursuit
sans ambiguïté.

**Conventions numériques.** Conformément à l'énoncé, tout résultat numérique final est donné avec
un chiffre significatif; la valeur non arrondie est rappelée entre parenthèses lorsqu'elle sert à un
calcul ultérieur, afin de ne pas propager l'arrondi.

## I. Champ magnétique créé par un solénoïde

**Question 1**

**Stratégie.** On applique le principe de Curie sous sa forme opérationnelle : les invariances de
la distribution de courants fixent les variables dont dépendent les composantes de $B\vec$, les plans
de symétrie et d'antisymétrie fixent sa direction. Le solénoïde infini est modélisé par un bobinage
cylindrique de rayon $b$ portant $n$ spires par unité de longueur, chacune parcourue par $I$ dans le sens
$+\vec{e}_{\theta}$ (le programme MPI n'introduisant pas les distributions de courants surfaciques, on ne raisonne
pas sur une nappe de courant).
**Rédaction.** Invariances. La distribution de courants est invariante par toute rotation d'axe
$(Oz)$ et par toute translation le long de $(Oz)$ (le solénoïde est infini et uniformément bobiné). Les
composantes de $B\vec$ dans la base cylindrique ne dépendent donc ni de $\theta$ ni de $z$ :

$B\vec(M) = B_{r}(r)\vec{e}_{r} + B_{\theta}(r)\vec{e}_{\theta} + B_{z}(r)\vec{e}_{z}.$

Antisymétrie. Soit $\Pi^{\ast}$ un plan contenant l'axe $(Oz)$ et le point $M$. En tout point de $\Pi^{\ast}$ la densité
de courant, orthoradiale, est orthogonale à $\Pi^{\ast}$ : la réflexion par rapport à $\Pi^{\ast}$ conserve la distribution
géométrique mais renverse le sens des courants. $\Pi^{\ast}$ est donc un plan d'antisymétrie de la distribution.
Le champ magnétique étant un pseudo-vecteur, il appartient à tout plan d'antisymétrie passant par
le point considéré : $B\vec(M) \in \Pi^{\ast} = (M,\vec{e}_{r},\vec{e}_{z})$, d'où $B_{\theta} = 0$.

Symétrie. Soit $\Pi$ le plan perpendiculaire à $(Oz)$ passant par $M$. La réflexion par rapport à $\Pi$
laisse invariant le bobinage (infini) et conserve $\vec{e}_{\theta}$, qui lui est tangent : $\Pi$ est un plan de symétrie
de la distribution. Le champ magnétique est alors orthogonal à tout plan de symétrie passant par le
point : $B\vec(M) \perp \Pi$, d'où $B_{r} = 0$. Finalement

$B\vec(M) = B(r)\vec{e}_{z}$

$\square$

**Commentaire du correcteur.** Deux pièges. D'abord la confusion entre les deux règles : pour un
plan de symétrie des courants, $B\vec$ est orthogonal au plan; pour un plan d'antisymétrie, $B\vec$ est contenu
dans le plan. C'est l'inverse du champ électrostatique, parce que $B\vec$ est un pseudo-vecteur. Ensuite,
il faut deux arguments distincts : le plan méridien seul ne donne que $B_{\theta} = 0$ et laisserait subsister
une composante radiale; c'est le caractère infini du solénoïde (donc l'existence des plans $z =$ cte)
qui l'élimine. Cette composante $B_{r}$ n'est nulle que pour le solénoïde infini — tout le problème est
bâti sur le fait qu'elle ne l'est plus dès qu'on coupe le solénoïde (question 5).

**Question 2**

**Stratégie.** Le champ est axial et ne dépend que de $r$ : un contour rectangulaire contenu dans
u $\bigl(B$ n $($ p $r$ la$)$ n$-$ m $B$ é $($ r $r$ idi$)$ e $\bigr)$ n $h$,.àOdneeunx pcôlatcées upnarcaôlltèéleàs là'in $($ t $O$ é $z$ ri$)$ e,utrraentslf'oarumtreelàa lc'eirxctuélraietiuorn, oeùn luencehsaimmppleestdisffuéprpenocsée
$1 2$
nul.
**Rédaction.** Soit le contour fermé orienté $ABCD$ du plan $(\vec{e}_{r},\vec{e}_{z})$ représenté ci-dessous : $AB$ et
$CD$ sont parallèles à $\vec{e}_{z}$, de longueur $h$, aux rayons $r < b$ et $r^{\prime} > b$; $BC$ et $DA$ sont radiaux.

$z$

$B\vec$

$B C$

$h$
$r$

$A D$

$-b b$

**Figure 1** – Coupe méridienne du solénoïde infini ( $\odot$ : courant sortant, $\otimes$ : courant entrant, conformément à la figure 2 de l'énoncé, où le courant circule dans le sens $+\vec{e}_{\theta}$) et contour d'Ampère $ABCD$,
de côté $AB$ intérieur et de côté $CD$ extérieur, tous deux parallèles à $\vec{e}_{z}$ et de longueur $h$.

**Théorème d'Ampère** (régime stationnaire, milieu de perméabilité $\mu_{0}$) : la circulation de $B\vec$ le
long d'un contour fermé orienté $\mathcal{C}$ vaut $\mu_{0}$ fois l'intensité enlacée, comptée algébriquement avec
l'orientation transverse déduite de $\mathcal{C}$ par la règle du tire-bouchon : $\oint_{\mathcal{C}} B\vec \cdot d\vec\ell = \mu_{0}I_{enl}$.

Les côtés radiaux $BC$ et $DA$ ne contribuent pas ( $B\vec \cdot \vec{e}_{r} = 0$ d'après la question 1). Sur $AB$,
parcouru dans le sens $+\vec{e}_{z}$ : $+B(r)h$; sur $CD$, parcouru dans le sens $-\vec{e}_{z}$ : $-B(r^{\prime})h = 0$ par
hypothèse. Le contour enlace les $nh$ spires comprises entre les deux altitudes, parcourues par $I$ dans
le sens $+\vec{e}_{\theta}$, soit $I_{enl} = nhI$. D'où $B(r)h = \mu nhI$ :
$\frac{0}{B\vec(M) = \mu_{0}nI \vec e_{z} pour r < b , B\vec = \vec0 pour r > b.}$

Le champ intérieur est donc **uniforme**. $\square$

**Commentaire du correcteur.** Trois exigences de rédaction sur cette question de cours : (i)
énoncer que les côtés radiaux ne contribuent pas, et **pourquoi** (c'est la question 1 qui le donne); (ii)
compter les spires enlacées, $nh$ et non $n$ ou $h$; (iii) cohérence de l'orientation entre le contour et le
courant — le sens de $B\vec$ (ici $+\vec{e}_{z}$) est imposé par le sens de $I$ lu sur la figure 2 de l'énoncé. Écrire
$B\vec = \mu_{0}nI\vec{e}_{z}$ sans discuter ce sens est acceptable à condition d'avoir précisé que $I > 0$ est compté
dans le sens $+\vec{e}_{\theta}$. Enfin, l'uniformité du champ à l'intérieur est un résultat du calcul ( $B$ ne dépend
pas de $r$) et non une hypothèse.

**Question 3**

**Stratégie.** Les milieux magnétiques ne figurent pas au programme de la filière MPI : c'est
l'énoncé lui-même qui introduit la perméabilité relative $\mu_{r}$. La seule lecture accessible est la définition
même de $\mu_{r}$ : à distribution de courants inchangée, le remplacement du vide par un milieu magnétique
l2i.néOanireapdpelipqeuremeénasbuiliitteénruelmatéirviequ $\mu e_{r}$ mreevnite.nt à substituer $\mu_{0} \rightarrow \mu = \mu_{r}\mu_{0}$ dans le résultat de la question

**Rédaction.** La distribution de courants (celle du bobinage) est inchangée, et le noyau remplit
tout l'intérieur du solénoïde. En substit $u_{\frac{0 r 0}{B\vec = \mu_{r}\mu_{0}nI \vec e_{z}}}$ ant $\mu \rightarrow \mu \mu$ dans le résultat de la question 2 :

Le champ est multiplié par $\mu_{r} = 100$. Numériquement, avec $\mu_{0}nI = 4\pi \cdot 10^{-7} \times 10^{3} \times 10,0 =$
$4\pi \cdot 10^{-3} \simeq 1,26 \cdot 10^{-2} T$ :

$B = 100 \times 1,26 \cdot 10^{-2} = 1,26 T =\Rightarrow B \simeq 1 T$

$\square$

**Commentaire du correcteur.** L'application numérique se fait sans calculatrice : $4\pi \cdot 10^{-7} \times$
$10^{3} \times 10 = 4\pi \cdot 10^{-3}$, et $400\pi \cdot 10^{-3} \simeq 1,26$. Deux pièges. Le premier est l'oubli pur et simple du
qfaucete $n$ urc $\mu h_{r}$ anogue,).àLl'einsveecrosne,dsoenstapphpylisciqatuieon: d $\mu$ eux $=$ fo $1$ i $0$ s $0$ (ucnoensftoainstdeasnts u $\mu n_{0} \rightarrow$ mo $\mu$ d $è_{r}$ l $\mu e_{0}$,liunnéaeirfeo,isaelonrscrqouya'unnt
$r$
ferromagnétique sature typiquement vers $1$ à $2T$; l'ordre de grandeur obtenu est justement celui de
la saturation, ce qui indique que le modèle linéaire est ici à la limite de sa validité. Le signaler est un
plus, pas une obligation. Attention enfin à l'unité : le tesla, jamais le gauss ni le henry. Sur le fond,
la question sort du programme de la filière (ni la perméabilité relative, ni l'excitation magnétique
$H\vec$ , ni l'aimantation n'y figurent) : il n'est donc pas attendu d'introduire $H\vec$ , seule la substitution
$\mu_{0} \rightarrow \mu_{r}\mu_{0}$, admise avec la donnée de $\mu_{r}$, est exigible.

**Question 4**

**Stratégie.** Les quatre équations sont à restituer exactement, avec leurs noms. La conservation
du flux se déduit de $div B\vec = 0$ par le théorème de Green-Ostrogradski, dont il faut vérifier les
hypothèses (volume borné, champ de classe $\mathcal{C}^{1}$).

**Rédaction.** Dans un milieu de perméabilité $\mu_{0}$ et de permittivité $\epsilon_{0}$, avec les sources $\rho$ et $\vec{\jmath}$ :

Maxwell-Gauss : $div E\vec = \frac{\rho}{\epsilon_{0}}$ Maxwell-Faraday : $-r\rightarrow otE\vec = -\frac{\partial B\vec}{\partial t}$

Maxwell-Thomson (flux) : $div B\vec = 0$ Maxwell-Ampère : $-r\rightarrow otB\vec = \mu_{0}\vec{\jmath}+ \mu_{0}\epsilon_{0}\frac{\partial E\vec}{\partial t}$

Soit $\mathcal{S}$ une surface fermée, orientée vers l'extérieur, délimitant un volume borné $\mathcal{V}$ sur lequel $B\vec$
est de classe $\mathcal{C}^{1}$. Le théorème de Green-Ostrogradski s'applique et donne

$\phi_{B} = \int_{\mathcal{S}}\int B\vec \cdot dS\vec = \int\int_{\mathcal{V}}\int div B\vec d\tau = \int\int_{\mathcal{V}}\int 0d\tau = 0.$

Le flux de $B\vec$ à travers toute surface fermée est nul : $B\vec$ est à flux conservatif.

$\square$

**Commentaire du correcteur.** L'équation de Maxwell-Ampère est celle qu'on écorche : le terme
de courant de déplacement $\mu_{0}\epsilon_{0} \partial_{t}E\vec$ est indispensable (c'est lui qui rend le système compatible avec
la conservation de la charge). Attention aussi au signe de Maxwell-Faraday. Enfin, la conséquence
pratique de $\phi_{B} = 0$ mérite d'être énoncée puisque c'est elle qu'on utilisera : le flux de $B\vec$ à travers
une surface ouverte ne dépend que du contour sur lequel elle s'appuie — c'est ce qui autorise à parler
du « flux à travers un circuit » sans préciser la surface choisie.

**Question 5**

**Stratégie.** On applique $\phi_{B} = 0$ au petit cylindre proposé. Deux approximations, à énoncer,
rendent le calcul possible : pour $r$ petit, $B_{z}$ est assimilé sur chaque disque à sa valeur sur l'axe, et
$B_{r}$ est assimilé sur la surface latérale à sa valeur en $(r,z)$. Il reste à dériver l'expression fournie de
$B_{z}(z)$.
**Rédaction.** Soit le cylindre $\mathcal{V}$ d'axe $(Oz)$, de rayon $r$, compris entre les altitudes $z$ et $z + dz$,
orienté vers l'extérieur.

$z$
$B_{z}(z + dz)\pi r^{2}$

$r$
$z + dz$

$B_{r} 2\pi r dz$

$z$

$B_{z}(z)\pi r^{2}$

**Figure 2** – Cylindre élémentaire servant au bilan de flux : ce qui entre par la base sort par le
sommet et par la surface latérale.

Le flux sortant se décompose en trois termes :

$\pi r^{2}B_{z}(z + dz) - \pi r^{2}B_{z}(z) + 2\pi r dz B_{r}(r,z) = 0,$
$\{_{disque}\}_{su}\{_{périeur}\}$ d $\{_{isque}\}_{in}\{_{férieu}\}_{r} \{_{surface}\}\{_{latérale}\}$

où l'on a assimilé $B_{z}$ à sa valeur sur l'axe sur chacun des deux disques (licite au premier ordre en
$r$) et $B_{r}$ à sa valeur en $(r,z)$ sur la couronne latérale, d'aire $2\pi r dz$. En divisant par $2\pi r dz$ et en
faisant tendre $dz$ vers $0$ :
$B_{r}(r,z) = -\frac{r}{2} \frac{dB_{z}}{dz}(z)$

C'est l'équation cherchée liant $B_{r}$ et $B_{z}$. Il reste à dériver l'expression admise. Pour tout $z$,

$\frac{d}{dz}\bigl(\surd_{\frac{z}{b^{2} + z^{2}}}\bigr) = \surd_{\frac{1}{b^{2} + z^{2}}} - \frac{z^{2}}{(b^{2} + z^{2})^{3/2}} = \frac{(b^{2} + z^{2}) - z^{2}}{(b^{2} + z^{2})^{3/2}} = \frac{b^{2}}{(b^{2} + z^{2})^{3/2}},$

donc, avec $B_{z}(z) = \frac{\mu_{0}nI}{2}\Bigl(1 - \surd_{\frac{z}{b^{2} + z^{2}}}\Bigr)$,

$\frac{dB_{z}}{dz} = -\frac{\mu_{0}nI}{2} \frac{b^{2}}{(b^{2} + z^{2})^{3/2}}$ et $B_{r}(r,z) = \frac{\mu_{0}nI r}{4} \frac{b^{2}}{(b^{2} + z^{2})^{3/2}}$

conformément à l'énoncé. $\square$

**Commentaire du correcteur.** Le résultat étant donné, c'est la **démarche** qui est évaluée : le
bilan de flux doit être écrit avec ses trois termes et l'orientation sortante, et les deux approximations
(champ axial uniforme sur le disque, champ radial uniforme sur la couronne) doivent être énoncées
— elles sont exactement le sens de la mention « pour $r$ proche de l'axe ». Deux erreurs de signe
guettent : oublier que le disque inférieur est orienté vers le bas (d'où le $-$), et perdre le signe $-$
de la dérivée. Un contrôle immédiat : $B_{z}$ décroît quand $z$ croît (on s'éloigne de la bobine), donc
$dB_{z}/dz < 0$, donc $B_{r} > 0$ : les lignes de champ s'écartent de l'axe en sortant du solénoïde, ce qui
est bien l'allure attendue. Vérification supplémentaire en $z = 0$ : $B_{z}(0) = \mu_{0}nI/2$, moitié du champ
du solénoïde infini — c'est le résultat de cours sur l'extrémité d'un solénoïde semi-infini.

**Question 6**

**Stratégie.** On développe les deux composantes pour $z \gg b$ en ne conservant que le terme
dominant; pour $B_{z}$, dont l'expression est une différence de deux termes qui se compensent, il faut
un développement limité à l'ordre 2 en $b/z$. L'équation des lignes de champ suit de la colinéarité
$d\vec\ell \wedge B\vec = \vec0$.

**Rédaction.** Pour $z \gg b$, $(b^{2} + z^{2})^{3/2} = z^{3}\bigl(1 + b^{2}/z^{2}\bigr)^{3/2} \sim z^{3}$, donc

$2$
$B_{r}(r,z) \simeq \frac{\mu_{0}nI b}{4} \frac{r}{z^{3}}$

Pour $B_{z}$, le terme entre parenthèses est une forme indéterminée $1 - 1$ à l'ordre $0$ : on développe.
Avec $u = b^{2}/z^{2} \rightarrow 0$ et $(1 + u)^{-1/2} = 1 - \frac{u}{2} + o(u)$ :

$1 - \surd_{\frac{z}{b^{2} + z^{2}}} = 1 - \bigl(1 + u\bigr)^{-1/2} = \frac{u}{2} + o(u) = \frac{b^{2}}{2z^{2}} + o\bigl(\frac{b^{2}}{z^{2}}\bigr),$ d'où $B_{z}(z) \simeq \frac{\mu_{0}nI b}{4}^{2} \frac{1}{z^{2}}$

Lignes de champ. Un déplacement élémentaire le long d'une ligne de champ s'écrit $d\vec\ell = dr\vec{e}_{r} +$
$r d\theta\vec{e}_{\theta}+dz\vec{e}_{z}$, et $B\vec = B_{r}\vec{e}_{r}+B_{z}\vec{e}_{z}$ (question 1 : $B_{\theta} = 0$). La condition $d\vec\ell\wedge B\vec = \vec0$ donne, composante
par composante,
$r d\theta B_{z} = 0 , dz B_{r} - dr B_{z} = 0 , -r d\theta B_{r} = 0.$
$\{ \}_{\vec{e}r}\{ \} \{ \}_{\vec{e}_{\theta}}\{ \} \{ \}_{\vec{e}z}\{ \}$

Les première et troisième donnent $d\theta = 0$ : les lignes de champ sont contenues dans un plan méridien.
La deuxième s'écrit, en un point où $r /= 0$ et $z /= 0$ (l'axe $r = 0$ est lui-même une ligne de champ,
traitée à part) :
$2$
$\frac{\mu_{0}nIb}{4} \frac{r}{z^{3}}$
$\frac{dr}{dz} = \frac{B_{r}}{B_{z}} = 2 = \frac{r}{z} \Leftarrow\Rightarrow \frac{dr}{r} = \frac{dz}{z}.$
$\frac{\mu_{0}nIb}{4} \frac{1}{z^{2}}$

En intégrant sur un intervalle où $r > 0$ et $z > 0$ : $lnr = lnz +$ cte, soit

$r = kz , k > 0$ constante d'intégration

Les lignes de champ sont donc, dans cette zone, des demi-droites issues de $O$, comme si le champ
était engendré par une source ponctuelle placée à l'extrémité du solénoïde.

$z$

$r = kz$

$O r$

**bobine**

**Figure 3** – Allure des lignes de champ magnétique pour $z \gg b$ au voisinage de l'axe : des demidroites issues de $O$, qui s'écartent de l'axe. La figure est tracée dans un plan méridien; l'ensemble
s'obtient par rotation autour de $(Oz)$.

$\square$
$\sqrt{b^{2} + z^{2}}$
**Commentaire du correcteur.** Le piège est entier sur $B_{z}$ : écrire $z/ \simeq 1$ donne $B_{z} \simeq 0$
et interdit toute suite. Il faut un développement limité à l'ordre suivant — et c'est ce même ordre qui
rend $B_{r}$ et $B_{z}$ comparables (tous deux en $\mu_{0}nIb^{2}/4$), ce qui est indispensable pour que le rapport
$B_{r}/B_{z}$ ait une limite finie. Second point : le rapport vaut $r/z$, sans aucune constante physique;
toute réponse contenant encore $\mu_{0}$, $n$, $I$ ou $b$ est fausse. Enfin, la constante d'intégration apparaît

naturellement comme $lnk$ : écrire directement $r = kz$ sans passer par les logarithmes, ou intégrer
sans préciser qu'on travaille en $r > 0$, $z > 0$, sont des raccourcis à éviter. Le tracé doit être orienté
(sens de $B\vec$, ici vers les $z$ croissants puisque $B_{z} > 0$) et montrer l'évasement.
## II. Lévitation magnétique

**Question 7**

**Stratégie.** Restitution de la loi de Lenz, puis énoncé de la procédure concrète de détermination
du sens du courant induit : orienter le circuit, calculer le flux inducteur, étudier le signe de sa
variation, appliquer la loi de modération.
**Rédaction.** Loi de Lenz. Les phénomènes d'induction s'opposent, par leurs effets, aux causes
qui leur donnent naissance. Autrement dit, le courant induit dans un circuit fermé circule dans le
sens tel que le champ magnétique qu'il crée tende à s'opposer à la variation du flux qui lui a donné
naissance (loi de modération).
Mise en œuvre. Pour prévoir le sens de $i_{2}$ :

(i) on oriente arbitrairement l'anneau, par exemple dans le sens $+\vec{e}_{\theta}$, ce qui oriente sa normale
selon $+\vec{e}_{z}$ ;
(ii) on calcule le flux $\Phi_{1}$ du champ de la bobine à travers l'anneau; ici le champ axial est dirigé
selon $+\vec{e}_{z}$ lorsque $i_{1} > 0$, donc $\Phi_{1}$ est du signe de $i_{1}$ ;
(iii) on regarde le signe de $d\Phi_{1}/dt$; le courant induit crée un flux propre de signe opposé à cette
variation.
dhAeaiunuxsti.,cLlooourrrssaqqnuutees $\vert\vert i$ s $i^{1}$ o $\vert\vert$ nctdréaocnîrtto,iîplte,ar $i$ flaullexèsltiensadueutcctoleenustrrdaceirruoexîtdceeinrmcuvêaimtlseeussreigarnbeespooqluuuseesee $i$ ntte $i^{2}$ t—leesslt'acdnirencesuiaigtunseess'oatpttcpihoraesnséstéà. v $i^{1}$ er:sleles

$1 2 1$

Lenz : le courant induit s'oppose à la variation du flux;
sens obtenu en orientant le circuit puis en étudiant le signe de $d\Phi_{1}/dt.$

$\square$

**Commentaire du correcteur.** La formulation « l'induction s'oppose à la cause qui lui donne
naissance » n'a de contenu que si l'on précise que la cause est la variation du flux — et non le flux
lui-même. Le piège majeur, ici, serait d'en déduire que l'anneau est repoussé à tout instant : sur
une période le courant $i_{1}$ croît autant qu'il décroît, la force instantanée change de signe, et c'est
seulement sa valeur moyenne qui est ascendante. Les questions 10 à 13 montreront précisément que
cette moyenne serait nulle si le courant induit était en quadrature exacte : c'est le déphasage dû
à $L$ qui sauve l'expérience. Annoncer dès ici que l'anneau est « toujours repoussé » contredirait la
question 13.

**Question 8**

**Stratégie.** Le problème passe en régime variable : il faut invoquer l'approximation des régimes
quasi-stationnaires (ARQS) pour transposer les résultats statiques de la partie I en remplaçant $I$
par $i_{1}(t)$.
**Rédaction.** Le dispositif a une taille caractéristique $\ell_{dis} \sim 10cm$, très petite devant la longueur
d'onde associée à la fréquence du secteur ( $\lambda = c/f \sim 6 \cdot 10^{3} km$ à $50Hz$) : le temps de propagation
est négligeable devant la période, l'ARQS magnétique s'applique et le champ prend à chaque instant
la valeur donnée par les formules statiques évaluées avec le courant instantané. En substituant
$I \rightarrow i_{1}(t) = I_{1} cos(\omega t)$ dans les résultats de la question 5, on obtient, au voisinage de l'axe et pour

$z > 0$ : $\bigl( \bigr)$
$B\vec(r,z,t) = \frac{\mu_{0}ni_{1}(t)r}{4} \frac{b^{2}}{(b^{2} + z^{2})^{3/2}} \vec{e}_{r} + \frac{\mu_{0}ni_{1}(t)}{2} 1 - \surd_{\frac{z}{b^{2} + z^{2}}} \vec{e}_{z}$

avec $i_{1}(t) = I_{1} cos(\omega t)$. $\square$

gleraste **C** uui **o** lt **m** epo: **m** inel **e** tle **n** d **t** es **a** uf **i** po **r** pn **e** ods **d** de **u** el'lA **c** a **o** Rq **r** Qu **re** eSs **c**,t **t** iq **e** ou **u** n'. **r** il**.** DfLaeuuatxsnauoubmtsrtmeitsueértcieoutneijlu $I$ ss:t $\rightarrow$ infiee $ir^{1}$ d $($ op $t$ na$)$ nreeusrtnqeiumceomlmaédpciaoarmtaeip,soomsnaandist'éeecalhlxeeilalnel'see.s(Ctal'poeasrsts

que c'est la composante radiale qui produira la force axiale, cf. question 12), et introduire ici le
facteur $\mu_{r}$ du noyau — l'énoncé demande $M(z)$ en fonction de $\mu_{0}$, $n$, $a$, $b$ et $z$ à la question suivante,
donc sans $\mu_{r}$ : on reste sur le modèle de la partie I sans noyau.

**Question 9**

**Stratégie.** L'anneau est un circuit fixe placé dans un champ variable (induction de Neumann).
On écrit le flux total à travers l'anneau comme somme du flux inducteur $M(z)i_{1}$ et du flux propre
$Li_{2}$, puis la loi des mailles du circuit $R$- $L$ fermé sur lui-même, la f.é.m. étant donnée par la loi de
Faraday.
**Rédaction.** L'anneau, de rayon $a$, est orienté selon $+\vec{e}_{\theta}$, de normale $+\vec{e}_{z}$. Le flux du champ de
la bobine à travers l'anneau vaut, en assimilant $B_{z}$ à sa valeur sur l'axe sur tout le disque de rayon
$a$ (approximation de la question 5, licite car $a$ est petit devant l'échelle de variation transverse du
champ) :
$\Phi_{1\rightarrow2} = \int_{disque}\int B\vec \cdot dS\vec \simeq \pi a^{2} B_{z}(z,t) = \frac{\mu_{0}n\pi a}{2}^{2} \bigl(1 - \surd_{\frac{z}{b^{2} + z^{2}}}\bigr) i_{1}(t).$

$\{ \}\{ \}$
$M(z)$

Le flux total à travers l'anneau est donc $\Phi = M(z)i_{1} + Li_{2}$, l'anneau étant immobile ( $z$ fixé) et
indéformable, de sorte que $M$ et $L$ sont des constantes du temps.
La loi de Faraday donne la f.é.m. induite $e = -\frac{d\Phi}{dt}$ ; l'anneau étant une simple résistance $R$

fermée sur elle-même, la loi des mailles s'écrit $e = Ri_{2}$ (convention générateur pour la f.é.m.), soit

$Ri_{2} = -M(z)\frac{di_{1}}{dt} - L\frac{di_{2}}{dt} \Leftarrow\Rightarrow Ri_{2}(t) + L\frac{di_{2}}{dt}(t) + M(z)\frac{di_{1}}{dt}(t) = 0$

avec
$M(z) = \frac{\mu_{0}n\pi a}{2}^{2} \bigl(1 - \surd_{\frac{z}{b^{2} + z^{2}}}\bigr)$

$\square$

$2$
**Remarque.** On vérifie que $\frac{dM}{dz} = -\frac{\mu_{0}n\pi a}{2} \frac{b^{2}}{(b^{2} + z^{2})^{3/2}}$, de sorte que la force calculée à la question

12 s'écrira $F_{z} = i_{1}i_{2} dM/dz$. Cette relation générale entre force et dérivée de l'inductance mutuelle
n'est pas au programme et n'est pas utilisée ici; elle ne sert que de contrôle de cohérence.

**Commentaire du correcteur.** Le point délicat est de ne pas oublier le flux propre $Li_{2}$ : c'est lui
qui produit le terme $Ldi_{2}/dt$ imposé par l'énoncé, et toute la question 13 repose dessus. Deuxième
piège, l'approximation faite sur le flux : on remplace $B_{z}(r,z)$ par $B_{z}(0,z)$ sur tout le disque, ce
qui doit être dit; le rayon $a$ de l'anneau vaut ici $a = 1cm$ contre $b = 5cm$, l'approximation est
raisonnable mais pas exacte. Troisième piège, les signes : la loi de Faraday porte un signe $-$, et
l'orientation de l'anneau doit être cohérente avec celle utilisée pour le flux. Enfin $M$ dépend de $z$
mais pas de $t$ ici, l'anneau étant à altitude fixée; si l'anneau se déplaçait, un terme $i_{1} (dM/dz)z\dot$
apparaîtrait, ce qui sortirait du cadre du circuit fixe.

**Question 10**

**Stratégie.** L'équation est linéaire à coefficients constants et l'excitation est sinusoïdale : on
cherche le régime forcé en notation complexe, où la dérivation devient une multiplication par $j\omega$. On
identifie ensuite module et argument.
**Rédaction.** On pose $= I_{1}e^{j\omega t}$ et $= e^{j\omega t}$, les grandeurs réelles étant les parties réelles (avec
$2 \frac{i_{1}}{a} \frac{i_{2}}{de} \frac{I_{2}}{nt}$
$j = -1$). L'équation de l question 9 vie

$\bigl(R + jL\omega\bigr)I_{2} + jM\omega I_{1} = 0 =\Rightarrow i_{2}(t) = \frac{-jM(z)\omega I_{1}}{R + jL\omega} e^{j\omega t}$

Le régime forcé est unique et le régime transitoire, en $e^{-Rt/L}$, s'amortit avec la constante de temps
$L/R = 10^{-4} s$, négligeable devant la durée de l'expérience : seul subsiste le régime sinusoïdal permanent.
Amplitude. En prenant les modules, avec $M(z) > 0$ :

$I_{2}(z) = \surd_{\frac{M(z)\omega I_{1}}{R^{2} + L^{2}\omega^{2}}}$

Phase. Écrivons $I_{2} = I_{2} e^{j\varphi}$. En multipliant numérateur et dénominateur par le conjugué :

$I_{2} = \frac{-jM\omega I_{1} (R - jL\omega)}{R^{2} + L^{2}\omega^{2}} = \frac{M\omega I_{1} - L\omega - jR}{R^{2} + L^{2}\omega^{2}}\bigl( \bigr) = I_{2} \cdot \surd_{\frac{-L\omega - jR}{R^{2} + L^{2}\omega^{2}}},$

d'où, par identification des parties réelle et imaginaire,

$cos\varphi = \surd_{\frac{-L\omega}{R^{2} + L^{2}\omega^{2}}} , sin\varphi = \surd_{\frac{-R}{R^{2} + L^{2}\omega^{2}}}$ et $i_{2}(t) = I_{2}(z)cos(\omega t + \varphi).$

Les deux étant négatifs, $\varphi \in] - \pi,-\pi/2[$ : le courant induit est en retard de plus d'un quart de
période sur $i_{1}$. $\square$

$Im$

$I_{2} cos\varphi < 0 I1 = I1$
$Re$

$\varphi$
**division par** $R + jL\omega$ **:**
**rotation de** $-arctan(L\omega/R) I_{2} -jM\omega I_{1}$

**Figure 4** – Diagramme de Fresnel des amplitudes complexes. Le facteur $-j$ place la réponse en
quadrature retard; la division par $R+jL\omega$ la fait tourner d'un angle supplémentaire $-arctan(L\omega/R)$,
ce qui amène dans le troisième quadrant. C'est cette rotation supplémentaire, donc $L$, qui rend
$\frac{I_{2}}{—}$
$cos\varphi$ non nul et la force moyenne de la question 12 non nulle.

**Commentaire du correcteur.** Trois points. (i) Il faut justifier qu'on ne cherche que le régime
forcé, en évaluant le temps d'amortissement $L/R$ du régime libre. (ii) Le calcul du signe de $cos\varphi$
et $sin\varphi$ est la difficulté réelle : donner $tan\varphi = R/(L\omega)$ ne suffit pas, car cette relation ne distingue
pas $\varphi$ de $\varphi + \pi$ — et c'est justement le signe de $cos\varphi$ qui décidera du sens de la force à la question
12. La méthode sûre est celle employée ici : ramener le complexe à la forme $I_{2} e^{j\varphi}$ et identifier

les deux composantes. (iii) Contrôle du cas limite : si $L = 0$, alors $cos\varphi = 0$ et $sin\varphi = -1$,
soit $\varphi = -\pi/2$ et $i_{2} = I_{2} sin(\omega t)$, en quadrature retard sur $i_{1} = I_{1} cos(\omega t)$; on retrouve bien
$Ri_{2} = -M di_{1}/dt = M\omega I_{1} sin(\omega t)$. Numériquement, $L\omega = 3 \cdot 10^{-6} \Omega$ à $50Hz$ contre $R = 10^{-4} \Omega$ : le
déphasage est très proche de $-\pi/2$, ce qui rendra la force moyenne faible mais non nulle.

**Question 11**

**Stratégie.** On écrit la force de Laplace élémentaire sur un élément de l'anneau, on projette, et
on intègre sur $\theta$ : la composante radiale est portée par $\vec{e}_{r}$, dont l'intégrale sur un tour est nulle. C'est
un argument de symétrie de révolution, qu'on peut mener par le calcul.
**Rédaction.** Un élément de l'anneau situé à l'angle $\theta$ est $d\vec\ell = ad\theta\vec{e}_{\theta}$ ; il est parcouru par $i_{2}$ et
plongé dans le champ extérieur $B\vec(a,z,t) = B_{r}\vec{e}_{r} +B_{z}\vec{e}_{z}$, dont les composantes ne dépendent pas de
$\theta$ (question 1). La force de Laplace élémentaire vaut

$dF\vec = i_{2} d\vec\ell \wedge B\vec = i_{2} ad\theta \bigl(B_{r} \vec{e}_{\theta} \wedge \vec{e}_{r} + B_{z} \vec{e}_{\theta} \wedge \vec{e}_{z}\bigr) = i_{2} ad\theta \bigl( - B_{r} \vec{e}_{z} + B_{z} \vec{e}_{r}\bigr),$

en utilisant $\vec{e}_{\theta} \wedge \vec{e}_{r} = -\vec{e}_{z}$ et $\vec{e}_{\theta} \wedge \vec{e}_{z} = \vec{e}_{r}$. La composante radiale de la résultante est donc

$F\vec_{radiale} = i_{2} aB_{z} \int_{0}^{2\pi} \vec{e}_{r}(\theta)d\theta = i_{2} aB_{z} \int_{0}^{2\pi} \bigl(cos\theta\vec{e}_{x} + sin\theta\vec{e}_{y}\bigr)d\theta = \vec0,$

puisque $\int_{0}^{2\pi} cos\theta d\theta = \int_{0}^{2\pi} sin\theta d\theta = 0$.

$F_{r} = 0$
$\square$

**Commentaire du correcteur.** L'erreur classique est d'écrire $\int \vec{e}_{r} d\theta = 2\pi\vec{e}_{r}$ : $\vec{e}_{r}$ dépend de $\theta$
et ne sort pas de l'intégrale. Il faut soit le projeter sur une base fixe comme ci-dessus, soit invoquer
explicitement l'argument de symétrie : deux éléments diamétralement opposés subissent des forces
radiales opposées, car $B_{z}$ et $i_{2}$ y sont identiques et $\vec{e}_{r}$ y est renversé. On notera que ce résultat signifie
seulement que la résultante radiale est nulle : chaque élément subit bien une force radiale, qui met
l'anneau en tension (ou en compression) — c'est d'ailleurs elle qui, en pratique, peut déformer un
anneau trop mince.

**Question 12**

**Stratégie.** La composante axiale de la résultante s'obtient en intégrant le terme en $-B_{r}$ de la
force élémentaire. Les deux facteurs $i_{2}$ et $B_{r}$ étant sinusoïdaux de même pulsation mais déphasés,
leur produit se moyenne avec la formule $\langle cos(\omega t)cos(\omega t + \varphi)\rangle_{t} = \frac{1}{2} cos\varphi$.

**Rédaction.** D'après la question 11, la composante axiale de la force élémentaire est $dF_{z} =$
$-i_{2} aB_{r}(a,z,t)d\theta$, et $B_{r}$ ne dépendant pas de $\theta$ :

$F_{z}(t) = -2\pi ai_{2}(t)B_{r}(a,z,t).$

Avec les questions 8 et 10,

$B_{r}(a,z,t) = \frac{\mu_{0}nI_{1}a}{4} \frac{b^{2}}{(b^{2} + z^{2})^{3/2}} cos(\omega t), i_{2}(t) = I_{2}(z)cos(\omega t + \varphi),$

donc $2 2$
$F_{z}(t) = -\frac{\pi\mu_{0}nI_{1} I_{2}(z)a b}{2(b^{2} + z^{2})^{3/2}} cos(\omega t)cos(\omega t + \varphi).$

L $\frac{1}{2}\bigl[$ a $c$ m $os$ o $\varphi$ ye $+$ nn $c$ e $os$ t $($ e $2$ m $\omega$ p $t$ o $+$ re $\varphi$ ll$)$ e $\bigr]$,seutrluanmeopyéerniondeed $T$ u s $=$ ec $2$ o $\pi$ nd$/\omega$ tesremcea,lsciunlueseonïdlainl édaeripsualnstat:io $c$ n $os2(\omega\omega t$,$)$ e $c$ s $o$ t $s$ n $(\omega$ ul $t$ le $+$. A $\varphi$ i$)$ n $=$ si

$\langle cos(\omega t)cos(\omega t + \varphi)\rangle_{t} = \frac{1}{2} cos\varphi$ et

$\langle F_{z}\rangle_{t} = \frac{K(z)}{(b^{2} + z^{2})^{3/2}}$ avec $K(z) = -\frac{\pi}{4} a^{2} b^{2} \bigl(\mu_{0}nI_{1}\bigr)I_{2}(z) cos\varphi$

$\sqrt{R^{2} + L^{2}\omega^{2}}$
Comme $cos\varphi = -L\omega/ < 0$, la constante $K(z)$ est positive : la force moyenne est bien
dirigée vers le haut, l'anneau lévite. En explicitant $I_{2}(z)$ :

$K(z) = \frac{\pi}{4} a^{2}b^{2} \mu_{0}nI_{1} \cdot \surd_{\frac{M(z)\omega I_{1}}{R^{2} + L^{2}\omega^{2}}} \cdot \surd_{\frac{L\omega}{R^{2} + L^{2}\omega^{2}}} = \frac{\pi}{4} a^{2}b^{2} \mu_{0}nI_{1}^{2} \frac{L\omega^{2}M(z)}{R^{2} + L^{2}\omega^{2}} > 0.$

$\square$

**Remarque.** Contrôle de cohérence avec la partie III : pour $z \gg b$, $M(z) \simeq \mu_{0}n\pi a^{2}b^{2}/(4z^{2})$ (question
6) et $(b^{2} + z^{2})^{3/2} \simeq z^{3}$, d'où $\langle F_{z}\rangle_{t} \propto z^{-5}$ — c'est exactement la forme (2) admise par l'énoncé au
début de la partie III, avec
$\prime 2 2 2 4 4 2 2$
$K = \frac{\pi \mu_{0}n a b \omega LI_{1}}{16(R^{2} + L^{2}\omega^{2})}.$

**Commentaire du correcteur.** Deux difficultés. La première est de comprendre que seule la
composante radiale du champ produit une force axiale : c'est le $\vec{e}_{\theta} \wedge\vec{e}_{r} = -\vec{e}_{z}$ qui le dit. Un candidat
qui écrit $F_{z} \propto B_{z}$ se trompe de produit vectoriel et perd la question. La seconde est la moyenne du
produit : la formule $\langle coscos\rangle = \frac{1}{2} cos\varphi$ doit être établie par linéarisation, pas assénée, et surtout ne
pas être remplacée par le produit des moyennes (qui vaut zéro). Enfin, il faut conclure sur le signe :
le résultat n'a de sens physique que si $K > 0$, ce qu'on vérifie grâce au signe de $cos\varphi$ obtenu en
question 10. Toute réponse aboutissant à une force moyenne dirigée vers le bas est en contradiction
avec l'énoncé, qui parle d'une force « ascendante ».

$z$

$\langle F_{z}\rangle_{t} > 0 B_{z} B\vec$

**anneau,** $i_{2}(t)$**, rayon** $a B^{r}$

$O r$

**demi-solénoïde, courant** $i_{1}(t)$

**Figure 5** – Géométrie de la partie II. Le champ au niveau de l'anneau possède une composante
radiale $B_{r} > 0$ (évasement des lignes de champ) : c'est le produit $i_{2}B_{r}$ qui donne la force axiale
$dF_{z} = -i_{2}aB_{r}d\theta$, dont la moyenne est ascendante.

**Question 13**

**Stratégie.** Il suffit de reporter $L = 0$ dans les résultats de la question 10, puis d'exploiter le
résultat obtenu : le mécanisme de la lévitation est identifié, on cherche donc comment le supprimer
en pratique.
**Rédaction.** Si l'on néglige l'auto-inductance, $L = 0$ donne $cos\varphi = 0$ (question 10), donc $K(z) =$
$0$ et
$\langle F_{z}\rangle_{t} = 0$ si $L = 0.$

Physiquement, sans auto-inductance le courant induit est en quadrature exacte avec le champ inducteur ( $i_{2} \propto sin\omega t$ tandis que $B_{r} \propto cos\omega t$) : la force instantanée est de moyenne nulle, l'anneau
vibre à la pulsation $2\omega$ mais ne lévite pas. C'est le déphasage supplémentaire apporté par $L$ qui rend
la force moyenne non nulle.

Pour empêcher la lévitation, il faut donc empêcher l'établissement du courant induit, ou détruire
ce déphasage. La force moyenne s'écrit en effet

$\langle F_{z}\rangle_{t} \propto \frac{L\omega^{2}}{R^{2} + L^{2}\omega^{2}} ,$

et tend vers $0$ lorsque $R \rightarrow \infty$. La solution pratique et radicale :

fendre l'anneau (une entaille radiale) : le circuit est ouvert, $i_{2} = 0,$ et l'anneau ne décolle pas.

À défaut, remplacer l'anneau de cuivre par un anneau beaucoup plus résistif (alliage à faible conduct $\square$ ivité, section plus faible), de sorte que $R \gg L\omega$ : $cos\varphi \rightarrow 0$ et la force moyenne devient négligeable.

**Commentaire du correcteur.** La question comporte deux temps, et le second n'a de sens
qu'appuyé sur le premier : il faut dire pourquoi l'anneau fendu ne saute pas, à savoir que le courant
induit ne peut plus circuler. Réponse fausse fréquente : « il suffit d'alourdir l'anneau » — cela ne
supprime pas la force, cela l'empêche seulement de soulever l'anneau, ce qui ne répond pas à la
question posée sur la force. Contrôle de cohérence utile : la formule ci-dessus prédit que la force croît
quand $R$ diminue (tant que $R \gg L\omega$); c'est bien ce que montre la variante classique de l'expérience
où l'anneau, refroidi à l'azote liquide, voit sa résistance chuter et saute nettement plus haut.
## III. « Jumping ring »

**Question 14**

**Stratégie.** À l'équilibre, la force moyenne de Laplace compense exactement le poids. La mesure
de $z_{eq}$ fournit alors $K^{\prime}$ sans connaître aucune des grandeurs électriques.

**Rédaction.** L'anneau, en équilibre à l'altitude $z_{eq}$, est soumis à son poids $-mg\vec{e}_{z}$ et à la force
moyenne de Laplace $\frac{K^{\prime}}{z^{5}}\vec{e}_{z}$. La condition d'équilibre s'écrit

$eq$
$\frac{K^{\prime}}{z^{5}} - mg = 0 =\Rightarrow K^{\prime} = mg z_{eq}^{5}$

$eq$

Application numérique : $z_{eq}^{5} = (0,15)^{5}$. Or $(0,15)^{2} = 2,25\cdot10^{-2}$, $(0,15)^{4} = (2,25)^{2}\cdot10^{-4} = 5,06\cdot10^{-4}$,
donc $(0,15)^{5} = 7,6 \cdot 10^{-5} m^{5}$. Alors

$K^{\prime} = 3\cdot10^{-3}\times9,81\times7,6\cdot10^{-5} = 2,94\cdot10^{-2}\times7,6\cdot10^{-5} \simeq 2,2\cdot10^{-6} =\Rightarrow K^{\prime} \simeq 2 \cdot 10^{-6} N \cdot m^{5}$

Stabilité de l'équilibre. La fonction $z \mapsto K^{\prime}/z^{5}$ est strictement décroissante sur $\mathbb{R}_{+}^{\ast}$ : si l'anneau
descend, la force devient supérieure au poids et le renvoie vers le haut; s'il monte, elle devient
inférieure et il retombe. L'équilibre est donc stable, ce qui rend la mesure de $z_{eq}$ possible en pratique.
$\square$

) $3 \langle Fz\rangle t = K^{\prime}/z^{5}$
$g$
$m$ **poids** $mg$
e
d
sé $2$
ti
nu $zeq = 15$ **cm**
(
ec $1$
ro **sens du mouvement**
f
$0$
$0.1 0.15 0.2 0.25 0.3 0.35$
$z$ (m)

**Figure 6** – Force de Laplace moyenne et poids, rapportés à $mg$. L'intersection définit $z_{eq}$ ; les flèches
donnent le sens du mouvement de l'anneau écarté de sa position d'équilibre : la résultante le ramène
toujours vers $z_{eq}$, l'équilibre est stable.

**Commentaire du correcteur.** L'unité est le seul vrai piège : $K^{\prime}$ n'est pas une force, c'est le
produit d'une force par $z^{5}$, donc des $N \cdot m^{5}$ (soit $kg \cdot m^{6} \cdot s^{-2}$). Une réponse en newtons est fausse.
Sur le calcul, sans calculatrice, il faut mener $0,15^{5}$ par carrés successifs comme ci-dessus. Enfin, la
cohérence de la modélisation mérite d'être vue : la loi en $z^{-5}$ n'a rien d'arbitraire, elle découle du
produit du champ radial $B_{r} \propto z^{-3}$ (question 6) par l'amplitude induite $I_{2} \propto M(z) \propto z^{-2}$ (remarque
de la question 12). Pour la suite, on conserve la valeur non arrondie $K^{\prime} = 2,23 \cdot 10^{-6} N \cdot m^{5}$.

**Question 15**

**Stratégie.** Les deux forces sont conservatives ou du moins de travail calculable : on intègre $\langle F_{z}\rangle_{t}$
de $z_{0}$ à $\ell$ pour $W_{1}$, et le poids étant constant, $W_{2} = -mg(\ell - z_{0})$. Le déplacement est purement
vertical le long du barreau.
**Rédaction.** Travail de la force de Laplace moyenne. Le déplacement étant $d\vec{r} = dz\vec{e}_{z}$ :

$W_{1} = \int_{z0}^{\ell} \frac{K^{\prime}}{z^{5}} dz = K^{\prime} \bigl[-\frac{1}{4z^{4}}\bigr]_{z0}^{\ell} = \frac{K^{\prime}}{4} \bigl(\frac{1}{z^{4}}_{0} - \frac{1}{\ell^{4}}\bigr).$

Avec $z_{0} = 5 \cdot 10^{-2} m$ : $z_{0}^{4} = 6,25 \cdot 10^{-6} m^{4}$, donc $1/z_{0}^{4} = 1,6 \cdot 10^{5} m^{-4}$, tandis que $1/\ell^{4} = 1m^{-4}$ est
totalement négligeable devant lui. Ainsi

$W_{1} \simeq \frac{2,23 \cdot 10^{-6}}{4} \times 1,6 \cdot 10^{5} = 5,6 \cdot 10^{-7} \times 1,6 \cdot 10^{5} \simeq 8,9 \cdot 10^{-2} =\Rightarrow W_{1} \simeq 9 \cdot 10^{-2} J$

Travail du poids. La force $-mg\vec{e}_{z}$ est constante :

$W_{2} = -mg(\ell - z_{0}) = -3 \cdot 10^{-3} \times 9,81 \times 0,95 \simeq -2,8 \cdot 10^{-2} =\Rightarrow W_{2} \simeq -3 \cdot 10^{-2} J$

$\square$

**Commentaire du correcteur.** La primitive de $z^{-5}$ est $-z^{-4}/4$ : les erreurs d'exposant ($-z^{-4}$,
$-z^{-6}/6$) sont fréquentes et ruinent tout le reste de la partie. Le signe de $W_{1}$ doit être positif (force
et déplacement de même sens) et celui de $W_{2}$ négatif — un simple contrôle qui détecte la plupart
des fautes. Enfin, la comparaison $1/z_{0}^{4} = 1,6 \cdot 10^{5}$ contre $1/\ell^{4} = 1$ mérite d'être signalée : tout le
travail moteur est fourni sur les tout premiers centimètres, ce qui justifie a posteriori l'expression «
propulsion ». On garde $W_{1} = 8,9 \cdot 10^{-2} J$ et $W_{2} = -2,8 \cdot 10^{-2} J$ pour la question suivante.

**Question 16**

**Stratégie.** Théorème de l'énergie cinétique entre le départ ( $z_{0}$, au repos) et la sortie du barreau
( $\ell$); puis, une fois l'anneau libre, conservation de l'énergie mécanique jusqu'au sommet.
**Rédaction.** Énergie cinétique en sortie de barreau. On applique le théorème de l'énergie cinétique
à l'anneau, dans le référentiel du laboratoire supposé galiléen, entre $z_{0}$ (où il part sans vitesse
initiale) et $\ell$. Les forces sont le poids, la force moyenne de Laplace, et la réaction du barreau : cette
dernière, normale au déplacement (frottements solides négligés d'après l'énoncé), ne travaille pas.
Donc $E_{c,0} - 0 = W_{1} + W_{2}$ :

$E_{c,0} = W_{1} + W_{2} = 8,9 \cdot 10^{-2} - 2,8 \cdot 10^{-2} = 6,1 \cdot 10^{-2} =\Rightarrow E_{c,0} \simeq 6 \cdot 10^{-2} J$

Vitesse initiale. De $E_{c,0} = \frac{1}{2}mv_{0}$ on tire $v_{0} =$ :
$2 \sqrt{2E_{c,0}/m}$

$\sqrt{41}\sqrt{v \simeq 6 m \cdot s^{-1}}$
$v_{0} = \frac{2 \times 6,1 \cdot 10^{-2}}{3 \cdot 10^{-3}} = \simeq 6,4 =\Rightarrow 0$

Hauteur maximale. Au-delà du barreau, l'anneau n'est plus soumis qu'à son poids (force de
Laplace supposée nulle, frottement de l'air négligé) : l'énergie mécanique se conserve. Entre la sortie
du barreau (altitude $\ell$, vitesse $v_{0}$) et le sommet (vitesse nulle) :

$2 2$
$\frac{1}{2}mv_{0} + mg\ell = mg z_{max} =\Rightarrow z_{max} = \ell + \frac{v_{0}}{2g} = 1 + \frac{41}{2 \times 9,81} = 1 + 2,1 = 3,1 m,$

$\frac{z_{max} \simeq 3 m au-dessus de la bobine}{sommet du barreau.}$
soit environ $2m$ au-dessus du $\square$

**Commentaire du correcteur.** Deux points de rigueur. Le premier : justifier que la réaction
du barreau ne travaille pas — c'est le sens de l'indication « on négligera les frottements solides »,
sans quoi le théorème de l'énergie cinétique ne se réduit pas à $W_{1} + W_{2}$. Le second, l'origine des
altitudes : dans cette partie $z$ est compté depuis le sommet de la bobine ( $z_{0}$ et $z_{eq}$ y sont mesurés),
donc $z_{max}$ inclut la longueur $\ell$ du barreau; répondre $2,1m$ sans préciser l'origine est ambigu. Contrôle
d'ordre de grandeur : $6m \cdot s^{-1}$ et deux mètres de montée sont bien ce qu'on observe sur les vidéos
de l'expérience — le résultat n'est pas absurde.

**Question 17**

**Stratégie.** Deuxième loi de Newton avec le frottement quadratique. Dans la phase ascendante,
$\vec{v} = v\vec{e}_{z}$ avec $v > 0$, donc $\Vert\vec{v}\Vert\vec{v} = v^{2}\vec{e}_{z}$ et l'équation scalaire est à variables séparables. La primitive
fait apparaître un arctangente; on en déduit $t_{1}$.
**Rédaction.** Équation du mouvement. Dans le référentiel terrestre supposé galiléen, l'anneau
(point matériel de masse $m$) subit son poids et le frottement $f\vec = -\alpha v\vec{v}$ :

$m\frac{d\vec v}{dt} = m\vec{g} - \alpha\Vert\vec{v}\Vert\vec{v}$

Phase ascendante. On y a $\vec{v} = v\vec{e}_{z}$ avec $v > 0$, donc $\Vert\vec{v}\Vert = v$ et la projection sur $\vec{e}_{z}$ donne, en
posant $\beta = \alpha/m$ :
$\frac{dv}{dt} = -g - \beta v^{2}.$

L'équation est à variables séparables; comme $g + \beta v^{2} > 0$ ne s'annule jamais, on peut diviser :

$\frac{dv}{g + \beta v^{2}} = -dt.$

Posons $v_{\ell} = \sqrt{g\beta}g/\beta$ (vitesse limite de chute) et $\omega_{0} = \surd = g/v_{\ell}$. Alors $g + \beta v^{2} = g\bigl(1 + (v/v_{\ell})^{2}\bigr)$ et

$\frac{1}{\omega_{0}} \frac{d(v/v_{\ell})}{1 + (v/v_{\ell})^{2}} = -dt =\Rightarrow \frac{1}{\omega_{0}} arctan\bigl(\frac{v}{v_{\ell}}\bigr) = -t +$ cte$.$

La condition initiale $v(0) = v_{0}$ fixe la constante, d'où

$v(t) = v_{\ell} tan\bigl(arctan \frac{v_{0}}{v_{\ell}} - \omega_{0}t\bigr), v_{\ell} = \sqrt{g\beta}\frac{g}{\beta}, \omega_{0} = \surd$

valable tant que $v \geq 0$, c'est-à-dire sur la phase ascendante.
**Temps de montée.** $v(t_{1}) = 0$ équivaut à $arctan(v_{0}/v_{\ell}) - \omega_{0}t_{1} = 0$ :

$t_{1} = \surd_{\frac{1}{g\beta}} arctan\Bigl(v_{0}\surd\frac{\beta}{g}\Bigr)$

$-_{5} -_{6} 2 -_{2} \sqrt{\beta/g} -_{3} -_{1}$
Application mérique : $\beta/g = 2 \cdot 10 /9,81 \simeq 2,0 \cdot 10 s \cdot m$ , donc $\simeq 1,4 \cdot 10 s \cdot m$
$\frac{nu}{\beta/g} -_{3} -_{3} 3 3$
et $x \equiv v_{0}\surd \simeq 6,4 \times 1,4 \cdot 10 \simeq 9,1 \cdot 10 \ll 1$. Comme $arctanx = x - x /3 + o(x )$, on peut
remplacer $arctanx$ par $x$ à moins de $3 \cdot 10^{-3} \%$ près, et

$\sqrt{g}$
$v_{0}\sqrt{t_{1} \simeq 0,7 s}$
$t_{1} \simeq \frac{\beta/}{g\beta} = \frac{v_{0}}{g} = \frac{6,4}{9,81} \simeq 0,65 s =\Rightarrow$

Le est donc totalement négligeable ici : la vitesse limite associée vaut $v_{\ell} =$
$\frac{frottement}{9,81/2 \cdot 10^{-5}} 2 -_{1}$
$\surd \simeq 7 \cdot 10 m \cdot s$ , très au-dessus de $v_{0}$. $\square$

**Commentaire du correcteur.** Le piège central est le module : $f\vec = -\alpha v\vec{v}$ avec $v = \Vert\vec{v}\Vert \geq 0$
signifie que le frottement s'oppose **toujours** au mouvement. À la montée l'équation est $v\dot = -g -\beta v^{2}$
(les deux termes freinent), à la descente elle devient $v\dot = -g + \beta v^{2}$ : écrire une seule équation
valable partout est faux, et c'est pourquoi l'énoncé demande explicitement de résoudre « dans la
partie ascendante ». Ensuite, l'intégration : penser à la forme $\int du/(1 + u^{2}) = arctanu$ suppose de
factoriser $g$ ; poser d'emblée $v_{\ell}$ et $\omega_{0}$ évite les erreurs de constantes. Enfin l'application numérique
doit se conclure par un jugement physique : comme $v_{0} \ll v_{\ell}$, on retrouve la chute libre $t_{1} \simeq v_{0}/g$, ce
qui valide à la fois le calcul et l'ordre de grandeur.

**Question 18**

**Stratégie.** Même loi de Newton, mais avec le frottement linéaire $f\vec = -\gamma\vec{v}$ qui, lui, se projette
sans difficulté sur chaque axe : les deux équations se découplent.
**Rédaction.** La deuxième loi de Newton s'écrit $m \frac{d\vec v}{dt} = m\vec{g} - \gamma\vec{v}$ avec $\vec{g} = -g\vec{e}_{z}$. En projetant

sur $\vec{e}_{x}$ et $\vec{e}_{z}$, et puisque $\vec{v} = v_{x}\vec{e}_{x} + v_{z}\vec{e}_{z}$ :

$\frac{dv_{x}}{dt} = -\frac{\gamma}{m} v_{x} , \frac{dv_{z}}{dt} = -g - \frac{\gamma}{m} v_{z}$

avec les conditions initiales $v_{x}(0) = v_{0} cos\theta$ et $v_{z}(0) = v_{0} sin_{-}\theta_{\gamma}._{t/}L_{m}$ e système est décou $\Bigl($ plé et linéaire; il s'intègre d'ailleurs analytiquement en $v_{x}(t) = v_{0} cos\theta e$ et $v_{z}(t) = -\frac{mg}{\gamma} + v_{0} sin\theta +$

$\frac{mg}{\gamma}\Bigr)e^{-\gamma t/m}$, ce qui servira à contrôler l'intégration numérique. $\square$

**Commentaire du correcteur.** L'intérêt de la linéarisation doit être vu : le modèle quadratique
$-\alpha v\vec{v}$ ne se projette pas simplement (chaque composante fait intervenir $\surd v_{x}^{2} + v_{z}^{2}$, les équations
sont couplées et non linéaires), alors que $-\gamma\vec{v}$ donne deux équations indépendantes. La mention de

l'énoncé « sur la base des résultats de la question précédente » indique le sens de l'approximation :
puisque la vitesse reste de l'ordre de $v_{0}$, on remplace $\alpha v$ par $\gamma \simeq \alpha v_{0}$. Piège de signe : le poids
ne contribue qu'à $v_{z}$, et avec un signe $-$ puisque $\vec{g} = -g\vec{e}_{z}$. Attention enfin à ne pas confondre $\gamma$
(ici, coefficient de frottement, en $kg \cdot s^{-1}$) avec le $\gamma$ de la partie IV, qui désigne une conductivité
électrique : ce sont deux grandeurs distinctes que l'énoncé note malheureusement de la même façon.

**Question 19**

**Stratégie.** Le schéma d'Euler explicite pour $u^{\prime} = F(u,t)$ s'écrit $u_{k+1} = u_{k} + \Delta tF(u_{k},t_{k})$; la
fonction doit être générique (l'argument `F` est une fonction) et renvoyer la liste des $N + 1$ valeurs
approchées.

**Rédaction.**

`def euler(u0, F, dt, N):`
```
"""Schema d'Euler explicite pour u'(t) = F(u, t) avec u(0) = u0.
Renvoie la liste [u_0, u_1, ..., u_N] des valeurs approchees
aux instants t_k = k*dt."""
U = [u0]
for k in range(N):
U.append(U[k] + dt * F(U[k], k * dt))
return U
```
La liste renvoyée contient $N + 1$ éléments : la valeur initiale et les $N$ valeurs calculées. $\square$

**Commentaire du correcteur.** Trois erreurs classiques. (i) Écrire `U.append(u0 + dt*F(...))`
au lieu de partir de la dernière valeur calculée : le schéma est récurrent. (ii) Passer `F` comme une
expression et non comme une fonction : la signature impose `F` en argument, donc `F(U[k], t)` est
un appel. (iii) Se tromper sur la longueur de la liste ( `range(N)` donne $N$ pas donc $N + 1$ valeurs;
`range(N+1)` en donnerait $N + 2$ et décalerait toutes les listes de la question 21). Il est également
prudent de fixer la convention sur `F` : ici $F(u,t)$ à deux arguments, ce qui permet de traiter aussi les
seconds membres dépendant explicitement du temps.

**Question 20**

**Stratégie.** Les seconds membres se lisent directement sur les équations de la question 18; on
les code avec la même signature $(u,t)$ que celle attendue par `euler`, puis on appelle `euler` avec les
bonnes conditions initiales.

**Rédaction.**

`from math import cos, sin, pi`
```
m = 3e-3 # masse de l'anneau (kg)
g = 9.81 # pesanteur (m.s^-2)
gamma = 4e-7 # coefficient de frottement lineaire (kg.s^-1)
v0 = 6.4 # vitesse initiale (m.s^-1), question 16
theta = pi / 4 # angle d'inclinaison du barreau (rad)
dt = 1e-3 # pas de temps (s)
N = 3000 # nombre de pas
```
`def Fx(vx, t):`
`return -gamma * vx / m`

`def Fz(vz, t):`

`return -g - gamma * vz / m`
```
Vx = euler(v0 * cos(theta), Fx, dt, N)
Vz = euler(v0 * sin(theta), Fz, dt, N)
```
Les listes `Vx` et `Vz` contiennent les vitesses approchées aux instants $t_{k} = k \Delta t$, $0 \leq k \leq N$. $\square$

**Commentaire du correcteur.** Le paramètre $\gamma$ n'est pas fourni numériquement par l'énoncé :
il faut le déclarer comme une constante du programme (la valeur retenue ici, $\gamma \simeq \alpha v_{0}$ avec $\alpha = \beta m$,
prolonge le modèle de la question 17). Deux pièges de programmation : oublier de diviser par $m$ (les
équations de la question 18 sont déjà divisées par $m$, mais $\gamma$ ne l'est pas), et intervertir les conditions
initiales $v_{0} cos\theta$ et $v_{0} sin\theta$. Enfin, il faut que la durée simulée $N\Delta t$ couvre tout le vol : ici $3s$ pour
un vol d'environ $1,1s$, c'est confortable.

**Question 21**

**Stratégie.** Les positions s'obtiennent en intégrant les vitesses; on réutilise le même schéma
d'Euler explicite, ce qui donne $x_{k+1} = x_{k} + \Delta tv_{x,k}$. On part de l'origine $O$, sommet du barreau.

**Rédaction.**

`X = [0.0]`
`Z = [0.0]`
`for k in range(N):`
`X.append(X[k] + dt * Vx[k])`
`Z.append(Z[k] + dt * Vz[k])`

Les listes `X` et `Z` ont la même longueur $N + 1$ que `Vx` et `Vz`, et `X[k]`, `Z[k]` sont les coordonnées
approchées de l'anneau à l'instant $t_{k}$, comptées depuis $O$. $\square$

**Commentaire du correcteur.** On peut aussi appeler `euler` en lui passant une fonction qui va
lire `Vx` — mais cela suppose de retrouver l'indice $k$ à partir de $t$, source d'erreurs d'arrondi; la boucle
explicite est plus sûre et plus lisible. Piège d'indice : utiliser `Vx[k+1]` (schéma implicite) ou `Vx[-1]`
donnerait un schéma différent, et surtout `Vx[k+1]` sortirait de la liste au dernier pas. Vérification
numérique du programme complet : la trajectoire obtenue avec $\theta = \pi/4$ donne une flèche de $1,046m$
et une portée de $5,01m$, contre $1,044m$ et $5,01m$ pour la solution analytique sans frottement : l'écart
est bien de l'ordre de $\Delta t$, comme attendu d'un schéma d'ordre 1.

**Question 22**

**Stratégie.** La flèche est le maximum de la liste des altitudes. La portée demande de détecter le
premier instant où l'anneau atteint le sol; il faut donc fixer l'altitude du sol dans le repère choisi,
dont l'origine $O$ est au sommet du barreau, à la hauteur $\ell$ au-dessus de la bobine posée au sol.

**Rédaction.**
```
ell = 1.0 # hauteur du barreau (m)
z_sol = -ell # le sol est a la hauteur ell sous l'origine O
```
`def fleche(X, Z):`
```
"""Hauteur maximale atteinte par la trajectoire, comptee depuis O."""
return max(Z)
```
`def portee(X, Z):`
```
"""Abscisse du point de chute : premier instant ou l'anneau atteint le sol.
```

```
Renvoie None si l'anneau n'est pas retombe au bout des N pas."""
for k in range(1, len(Z)):
if Z[k] <= z_sol:
return X[k]
return None
```
La flèche est comptée depuis $O$ ; la hauteur maximale au-dessus du sol vaut donc $\ell +$ `fleche(X,Z)`.
La constante `z_sol` est le seul paramètre à modifier si l'on convient au contraire de placer le sol
au niveau du lancement ( `z_sol` $= 0$). Sur le jeu de paramètres de la question 20 avec $\theta = \pi/4$, on
obtient `fleche` $\simeq 1,05m$ et `portee` $\simeq 5,0m$. $\square$

$z$ (m)
flèche $\simeq 1,05$ m
$1$

$0.5 \vec{v}_{0}$

$x$ (m)
$1 2 3 4 5$
$-0.5$
sol ( $z = -\ell$)
$-1$
portée $\simeq 5,0$ m

**Figure 7** – Trajectoire calculée par le schéma d'Euler pour $\theta = \pi/4$, $v_{0} = 6,4m \cdot s^{-1}$ et $\gamma =$
$4 \cdot 10^{-7} kg \cdot s^{-1}$ (frottement quasi négligeable : la courbe est indiscernable de la parabole de chute
libre). L'origine $O$ est au sommet du barreau, le sol en $z = -\ell = -1m$.

**Commentaire du correcteur.** Deux exigences. D'abord la définition du sol : la question parle
de « retombe au sol » alors que l'origine du repère est au sommet du barreau; il faut donc expliciter
la convention, faute de quoi la fonction ne calcule rien de défini. Ensuite, la boucle doit démarrer
à $k = 1$ : en $k = 0$ on a $Z[0] = 0 > z_{sol}$ ici, mais avec la convention $z_{sol} = 0$ le test serait vrai dès
le départ et la fonction renverrait $0$. Le cas où l'anneau n'est pas retombé au bout de $N$ pas doit
être traité (ici par `None`) plutôt que laissé silencieux. Raffinement possible, non exigé : interpoler
linéairement entre $Z[k - 1]$ et $Z[k]$ pour améliorer la précision de la portée, l'erreur commise sans
interpolation étant de l'ordre de $v_{x}\Delta t \simeq 5mm$.
## IV. Température de l'anneau

**Question 23**

**Stratégie.** Le courant suit le fil : dans un anneau, il est orthoradial. La densité volumique s'en
déduit en divisant l'intensité par la section droite traversée, qui est ici le rectangle $e \times d$ de la figure
5 de l'énoncé.
**Rédaction.** Le courant circule le long de l'anneau, donc dans la direction orthoradiale $\vec{e}_{\theta}$. La
section droite du conducteur, perpendiculaire au courant, est le rectangle d'épaisseur radiale $e$ et
de hauteur $d$, d'aire $S = ed$. La densité volumique de courant étant supposée uniforme sur cette
section :
$\vec{\jmath} (t) = \frac{i_{2}(t)}{ed} \vec{e} = \frac{I_{2} cos(\omega t)}{ed} \vec{e}$
$\frac{2 \theta \theta}{-3 -3}$

Numériquement, l'amplitude vaut $I_{2}/(ed) = 15/(10 \times 5 \cdot 10 ) = 3 \cdot 10^{6} A \cdot m^{-2}$. $\square$

$z$
$e$

$\vec{\jmath}_{2} \Vert \vec{e}_{\theta}$

$d$
$h$

$a$
$O r$

**Figure 8** – Coupe méridienne de l'anneau : section droite $e \times d$ à la distance $a$ de l'axe, courant
orthoradial (ici sortant du plan de figure), et flux thermique cédé à l'air par les deux faces latérales
(cas $T > T_{0}$), d'aire $2\pi ad$ chacune au premier ordre en $e/a$.

**Commentaire du correcteur.** L'erreur à éviter est de diviser par une mauvaise surface : ni
$2\pi ad$ (surface latérale, parallèle au courant), ni $\pi a^{2}$ (disque intérieur), mais bien la section droite
$e\times d$ que le courant traverse. Le repérage sur la figure 5 de l'énoncé est indispensable : $e$ est l'épaisseur
radiale et $d$ la hauteur, ce que l'on vérifie sur le dessin, où $e$ mesure l'écart entre les deux cercles et
$d$ la hauteur du cylindre. Enfin, la réponse est vectorielle et dépend du temps : donner $j_{2} = I_{2}/(ed)$
sans $cos(\omega t)$ ni $\vec{e}_{\theta}$ répond incomplètement.

**Question 24**

**Stratégie.** La puissance volumique dissipée par effet Joule dans un conducteur ohmique de
conductivité $\gamma$ est $p = \vec{\jmath}\cdot E\vec = j^{2}/\gamma$ (loi d'Ohm locale $\vec{\jmath} = \gamma E\vec$). Il reste à moyenner un $cos^{2}$.
**Rédaction.** La loi d'Ohm locale donne $E\vec = \vec{\jmath}_{2}/\gamma$, donc la puissance volumique instantanée
dissipée vaut
$2 2 2$
$p(t) = \vec{\jmath}_{2} \cdot E\vec = \frac{j_{2}(t)}{\gamma} = \frac{I_{2} cos (\omega t)}{\gamma e^{2}d^{2}}.$

La valeur moyenne de $cos^{2}$ sur une période vaut $1/2$ (linéarisation : $cos^{2} x = \frac{1}{2}(1 + cos2x)$, et
$\langle cos2\omega t\rangle_{t} = 0$), d'où
$2$
$p_{J} = \langle p\rangle_{t} = \frac{I_{2}}{2\gamma e^{2}d^{2}}$

Application numérique : $p_{J} = \frac{(3 \cdot 10^{6})^{2}}{2 \times 6 \cdot 10^{7}} = \frac{9 \cdot 10^{12}}{1,2 \cdot 10^{8}} = 7,5 \cdot 10^{4}$, soit

$p_{J} \simeq 8 \cdot 10^{4} W \cdot m^{-3}$

$\square$

**Commentaire du correcteur.** Deux confusions à éviter. La première : $\gamma$ est ici une conductivité
( $S \cdot m^{-1}$), donc $p = j^{2}/\gamma$ et non $\gamma j^{2}$ — un contrôle d'homogénéité tranche immédiatement, $[j^{2}/\gamma] =$
$A^{2} m^{-4}/(Sm^{-1}) = W \cdot m^{-3}$. La seconde : le facteur $1/2$ de la valeur moyenne du $cos^{2}$, o $\surd$ u ié presque
$\frac{bl}{2}$
aussi souvent qu'il est écrit; on peut aussi l'énoncer via la valeur efficace, $I_{2,eff} = I_{2}/$ . Enfin, la
puissance totale dissipée vaut $P_{J} = p_{J}\times2\pi aed = 7,5\cdot10^{4}\times2\pi\times10^{-2}\times5\cdot10^{-6} \simeq 2,4\cdot10^{-2} W$ : quelques
dizaines de milliwatts, ce qui est bien l'ordre de grandeur d'un objet qui « chauffe sensiblement »
au toucher sans être dangereux. On conserve $p_{J} = 7,5 \cdot 10^{4} W \cdot m^{-3}$ pour la suite.

**Question 25**

**Stratégie.** Loi de Newton du transfert conducto-convectif à l'interface solide-fluide, appliquée
aux deux surfaces latérales (intérieure et extérieure), dont les aires sont égales au premier ordre en

$e/a$.
**Rédaction.** Loi de Newton. À l'interface entre un solide de température $T$ et un fluide de
température $T_{0}$, la densité de flux thermique cédée par le solide au fluide vaut $h(T - T_{0})$, où $h$ est
le coefficient de conducto-convection.
Les deux faces latérales de l'anneau sont le cylindre intérieur, de rayon $a - e/2$, et le cylindre
extérieur, de rayon $a+e/2$, toutes deux de hauteur $d$. Leurs aires valent $2\pi(a\mp e/2)d$; comme $e \ll a$
( $e/a = 0,1$ ici), elles s'identifient toutes deux à $2\pi ad$ au premier ordre, et l'aire totale d'échange vaut
$S_{éch} = 2 \times 2\pi ad = 4\pi ad$. Le flux thermique reçu par l'anneau est donc

$\Phi_{th} = -hS_{éch} \bigl(T(t) - T_{0}\bigr) = -4\pi adh\bigl(T(t) - T_{0}\bigr)$

Il est négatif tant que $T > T_{0}$ : l'anneau, plus chaud que l'air, cède de l'énergie. $\square$

**Commentaire du correcteur.** Le signe est le point sensible : il faut annoncer si l'on compte le
flux reçu ou cédé, sous peine d'obtenir à la question suivante une équation divergente (température
qui s'emballe). La mention de l'énoncé sur $e \ll a$ sert exactement à confondre les deux rayons;
l'écrire sans l'utiliser, ou traiter les deux faces avec des rayons distincts, complique inutilement.
Deux surfaces, pas une : « ses deux faces latérales » est explicite. Les faces annulaires supérieure et
inférieure, d'aire $2\pi ae$ chacune, sont ignorées conformément à l'énoncé — ce qui est cohérent puisque
leur aire est $e/d = 0,2$ fois celle des faces latérales.

**Question 26**

**Stratégie.** Bilan d'énergie sur l'anneau entier, supposé de température uniforme (hypothèse
admise par l'énoncé) : la variation de son énergie interne est due à la puissance Joule reçue et au
flux conducto-convectif. Le volume se simplifie partiellement, ce qui explique que $a$ disparaisse du
résultat.
**Rédaction.** L'anneau, de volume $V = 2\pi aed$ (section $ed$ développée sur la circonférence
moyenne $2\pi a$) et de masse $\rho V$ , est un solide indéformable de capacité thermique massique $c$ : son
énergie interne vaut $U = \rho V cT(t)$ à une constante près. Le premier principe appliqué à l'anneau
entier, entre $t$ et $t + dt$, s'écrit (travail des forces de pression nul, solide indéformable) :

$\rho V c \frac{dT}{dt} = p_{J} V - 4\pi adh(T - T_{0}).$

$\{_{Jo}\}_{u}\{_{le}\} \{_{conducto}\}_{-c}\{_{onvection}\}$

En divisant par $\rho V c = \rho c2\pi aed$ :

$\frac{dT}{dt} + \frac{4\pi adh}{\rho c2\pi aed} (T - T_{0}) = \frac{p_{J}}{\rho c} \Leftarrow\Rightarrow \frac{dT}{dt} + \frac{T - T_{0}}{\tau} = A$

avec, en reportant $p_{J} = I_{2}^{2}/(2\gamma e^{2}d^{2})$ :

$2$
$\tau = \frac{\rho ce}{2h} , A = \frac{p_{J}}{\rho c} = \frac{I_{2}}{2\gamma \rho ce^{2}d^{2}}$

Le rayon $a$ a bien disparu : les deux termes du bilan sont proportionnels à la circonférence. Numériquement,

$\tau = \frac{9 \cdot 10^{3} \times 380 \times 10^{-3}}{2 \times 0,5} = 3,4 \cdot 10^{3} s (\simeq 1 h), A = \frac{7,5 \cdot 10^{4}}{9 \cdot 10^{3} \times 380} = 2,2 \cdot 10^{-2} K \cdot s^{-1}.$

$\square$

**Commentaire du correcteur.** Le volume de l'anneau est $2\pi aed$ et non $\pi a^{2}d$ ni $2\pi ad$ : c'est
une couronne mince, pas un disque. L'erreur se détecte par homogénéité (un volume est en $m^{3}$)

et par le fait que $a$ doit disparaître du résultat, comme l'annonce l'énoncé en imposant $\tau$ et $A$ en
fonction de $h,c,\rho,\gamma,I_{2},e,d$ seulement. Deuxième point, le signe du terme convectif : il doit conduire
à un $+(T - T_{0})/\tau$ au premier membre, c'est-à-dire à une relaxation, non à une divergence. Enfin
l'hypothèse de température uniforme est admise par l'énoncé; elle se justifierait en comparant la
résistance thermique de conduction dans le cuivre à celle de convection (nombre de Biot), mais
l'énoncé ne le demande pas.

**Question 27**

**Stratégie.** Équation différentielle linéaire du premier ordre à coefficients constants et second
membre constant : solution générale de l'équation homogène plus solution particulière constante,
puis condition initiale. On compare enfin l'asymptote à la température de fusion.
**Rédaction.** L'équation $\frac{dT}{dt} + \frac{T - T_{0}}{\tau} = A$ se réécrit, en posant $\Theta = T - T_{0}$, $\Theta^{\prime} + \Theta/\tau = A$.

La solution générale de l'équation homogène est $\Theta_{h} = \lambda e^{-t/\tau}$, et $\Theta_{p} = A\tau$ est solution particulière
constante. Avec la condition initiale $T(0) = T_{0}$, soit $\Theta(0) = 0$, on trouve $\lambda = -A\tau$ :

$T(t) = T_{0} + A\tau \Bigl(1 - e^{-t/\tau}\Bigr)$

La température croît de façon monotone et tend, pour $t \gg \tau$, vers la valeur asymptotique

$T_{\infty} = T_{0} + A\tau = T_{0} + \frac{p_{J} e}{2h} = 300 + \frac{7,5 \cdot 10^{4} \times 10^{-3}}{2 \times 0,5} = 300 + 75 = 375 K,$

soit $T_{\infty} \simeq 4 \cdot 10^{2} K \simeq 1 \cdot 10^{2} \circ C$ (valeur non arrondie : $375K = 102^{\circ}C$).

La température de fusion du cuivre vaut $\theta_{fus} = 1085^{\circ}C$, soit $T_{fus} = 1358K$. Comme $T(t) <$
$T_{\infty} = 375K \ll 1358K$ pour tout $t$ :

Non : l'anneau ne fondra pas, sa température plafonne à environ $100^{\circ}C.$

$\sqrt{14}$
Il faudrait une puissance volumique environ $\frac{1058}{75} \simeq 14$ fois plus grande, donc un courant $\simeq 4$

fois plus intense (environ $60A$), pour approcher la fusion. $\square$

$375$
$T_{\infty} = 375$ K

)K $350$
(
$T$
$325$ pente initiale $A$

$T_{0} = 300$ K
$300$
$0 \tau 2\tau 3\tau 4\tau$
$t$ (s)

**Figure 9** – Évolution de la température de l'anneau : croissance exponentielle de constante de temps
$\tau \simeq 3,4 \cdot 10^{3} s$ vers l'asymptote $T_{\infty} = 375K$. La température de fusion du cuivre, $T_{fus} = 1358K$, est
très au-dessus du cadre de la figure : elle n'est jamais atteinte.

**Commentaire du correcteur.** La résolution est un classique, mais trois points décident de
la question. (i) La condition initiale $T(0) = T_{0}$ impose que l'exponentielle parte de zéro : écrire

$T = T_{0} + A\tau e^{-t/\tau}$ (au lieu de $1 - e^{-t/\tau}$) donne une température qui décroît, ce qui contredit
l'énoncé disant que l'anneau chauffe. (ii) La conversion des unités de température : $1085^{\circ}C$ doit
être converti en kelvins (ou $T_{\infty}$ en degrés Celsius) avant toute comparaison; comparer $375$ à $1085$
sans conversion donne la bonne conclusion pour une mauvaise raison. (iii) La conclusion doit être
explicitement justifiée par la majoration $T(t) < T_{\infty}$ pour tout $t$, qui résulte de la croissance monotone
vers l'asymptote — c'est elle qui interdit la fusion, et non un simple calcul à un instant particulier.
Une remarque physique bienvenue : le modèle suppose $h$ constant et néglige le rayonnement, deux
approximations qui vont dans le sens d'une surestimation de $T_{\infty}$ ; la conclusion en est renforcée.
