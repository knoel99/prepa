# Corrigé — Physique-chimie

e3a Polytech, concours d'admission 2026 — filière MP
Autour de l'hélium

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels des
filières MPSI et MP : c'est une copie IA, pas un corrigé du jury. Le troisième bloc de chaque question,
intitulé « Commentaire du correcteur », signale les pièges intrinsèques de la question (hypothèses à
vérifier, cas limites, erreurs de calcul classiques) et ne cite jamais de statistique ou de remarque de
jury.

**Thème et fil directeur.** Le sujet suit l'hélium à travers cinq parties indépendantes, de l'astrophysique à la chimie organique en passant par l'optique et la mécanique du point : sa rareté dans
l'atmosphère terrestre s'explique par la théorie cinétique des gaz comparée à la vitesse de libération
(partie I); le laser hélium-néon sert de prétexte à l'électromagnétisme dans le vide et à l'interférométrie de Michelson (partie II); la détection de fuites par spectromètre de masse mobilise la force
de Lorentz et le mouvement circulaire (partie III); les bulles de savon remplies d'hélium combinent
tension superficielle, poussée d'Archimède et interférences en lame mince, avec une ouverture sur
les fibres optiques (partie IV); enfin, un ballon gonflé sans hélium clôt le sujet par de la chimie des
solutions, de l'électrochimie et de la thermodynamique chimique (partie V).

**Carte stratégique.** Les cinq parties sont indépendantes et peuvent être traitées dans n'importe
quel ordre : il n'y a aucun intérêt à les survoler toutes avant d'en approfondir une seule. Quelques
repères de structure, sans préjuger d'un barème que seul le jury connaît :
— Les parties I et III sont des enchaînements de mécanique du point classiques (énergie potentielle
effective, force de Lorentz) : chaque question s'appuie sur la précédente, une erreur tôt dans la
partie se propage.
— La partie II combine deux méthodes indépendantes de mesure de $\lambda$ (cavité résonante, puis Michelson) : les deux peuvent être traitées séparément si le temps manque sur l'une.
— La partie IV est la plus dense en changements de thème (statique des fluides, optique ondulatoire,
guidage de la lumière) : chaque sous-partie est autonome.
— La partie V est la seule à mobiliser la chimie; elle est également la plus courte et peut être traitée
en début ou fin d'épreuve selon les affinités du candidat.
Aucune application numérique n'est optionnelle : l'énoncé précise qu'un résultat sans unité ou avec
une unité fausse n'est pas comptabilisé, et impose de justifier même ce qui n'est pas explicitement
demandé.

**Note de lecture.** Les figures de l'énoncé (photographie du laser, schéma du spectromètre, spectre
cannelé, diagramme potentiel-pH) ont été lues et mesurées avec soin — en particulier la longueur
du laser (question 15) et les frontières du diagramme E-pH (questions 39 et 40) sont extraites
directement des figures fournies, pas estimées de mémoire.

## Partie I – L'hélium, un gaz « rare » dans notre atmosphère

**Question 1**

**Rédaction.** L'atmosphère terrestre est constituée principalement de diazote $N_{2}$ ( $\approx 78\%$ en
fraction molaire) et de dioxygène $O_{2}$ ( $\approx 21\%$), le pourcent restant regroupant l'argon, le dioxyde de
carbone et les gaz traces (dont l'hélium).

$N_{2} (\approx 78\%)$ et $O_{2} (\approx 21\%)$

$\square$

**Commentaire du correcteur.** Question de connaissance générale; l'ordre de grandeur des
proportions (loin devant tout autre constituant) importe plus que la troisième décimale.

**Question 2**

**Rédaction.** La loi de gravitation universelle donne, pour le point $P$ de masse $m$ situé à la
distance $r$ du centre $O$ de la Terre :

$F\vec = -\frac{GM_{T}m}{r^{2}} \vec{e}_{r}$

force centrale, attractive, dirigée de $P$ vers $O$. Elle dérive de l'énergie potentielle $E_{p}(r)$ telle que
$F\vec = --g-ra\rightarrow dE_{p}$, soit $\frac{dE_{p}}{dr} = \frac{GM_{T}m}{r^{2}}$, d'où $E_{p}(r) = -\frac{GM_{T}m}{r} +$ cste. La condition $E_{p}(r \rightarrow \infty) = 0$

impose la constante nulle :
$E_{p}(r) = -\frac{GM_{T}m}{r}$

$\square$
**Commentaire du correcteur.** Piège classique : oublier le signe $-$ dans $F\vec$ (force attractive) ou
dans $E_{p}$ (qui doit tendre vers $0^{-}$ en croissant avec $r$, jamais vers $0^{+}$).

**Question 3**

**Rédaction.** L'énergie mécanique est la somme de l'énergie cinétique et de l'énergie potentielle :

$E_{m} = \frac{1}{2}mv^{2} - \frac{GM_{T}m}{r}$

Le point $P$ n'est soumis qu'à la force gravitationnelle $F\vec$, qui est conservative (elle dérive
de $E_{p}$) : dans le référentiel géocentrique galiléen, le théorème de l'énergie mécanique donne
$\frac{dE_{m}}{dt} = \mathcal{P}($ forces non conservatives$) = 0$. L'énergie mécanique se conserve donc au cours du

mouvement. $\square$

**Commentaire du correcteur.** La conservation vient de l'absence de toute force non conservative (pas de frottement, pas d'action extérieure) : le rappeler explicitement évite de la présenter
comme un postulat.

**Question 4**

**Stratégie.** La force étant centrale (dirigée selon $\vec{e}_{r}$), son moment par rapport à $O$ est nul : le
moment cinétique $L\vec_{O}$ se conserve, ce qui donne à la fois la planéité et la constante $C$.

**Rédaction.** Le moment de $F\vec$ en $O$ vaut $-\mathcal{M}\rightarrow_{O}(F\vec) = -O-\rightarrow P \wedge F\vec = r\vec{e}_{r} \wedge\bigl(-\frac{GM_{T}m}{r^{2}}\vec{e}_{r}\bigr) = \vec0$ (produit

vectoriel d'un vect$-$ e$-\rightarrow$ ur par lui-même). Le théorème du moment cinétique en $O$, $\frac{dL\vec_{O}}{dt} = -\mathcal{M}\rightarrow_{O}(F\vec)$,

donne alors $L\vec_{O} = OP \wedge m\vec{v} =$ constante (vecteur fixe).
le pOoirnt$-O-\rightarrow PP$ r $\cdot$ e $L\vec s_{O}$ te $=$ do$-O$ n$-\rightarrow$ c $P$ t $\cdot$ o $($ u$-O-$ j $\rightarrow$ o $P$ ur $\wedge$ s $m$ da $\vec{v}$ n$)$ s $=$ le $0$ pàlatnoufitxeinpsatassnatn(tpproadru $O$ it emtioxrttehàogdoenuaxl vàe $L\vec$ cteu. rLseidmeonutivqeumese)nt:

$O$
est plan.
Dans ce plan, en coordonnées polaires $(r,\theta)$ de centre $O$, $\vec{v} = r\dot\vec{e}_{r} + r\dot{\theta}\vec{e}_{\theta}$, donc $L\vec_{O} = mr\vec{e}_{r} \wedge$
$(r\dot\vec{e}_{r} + r\dot{\theta}\vec{e}_{\theta}) = mr^{2}\dot{\theta}\vec{e}_{z}$ (avec $\vec{e}_{z} = \vec{e}_{r} \wedge \vec{e}_{\theta}$). Puisque $L\vec_{O}$ est constant, sa norme l'est aussi :

$r^{2}\dot{\theta} = C =$ constante

$\square$

**Commentaire du correcteur.** C'est l'analogue de la loi des aires de Kepler. Bien distinguer
les deux conséquences de $L\vec_{O}$ constant : la direction fixe donne la planéité, la norme fixe donne
la constante $C$ — une rédaction qui saute l'argument du produit mixte nul perd la moitié de la
démonstration.

**Question 5**

**Rédaction.** Avec $\vec{v} = r\dot\vec{e}_{r} + r\dot{\theta}\vec{e}_{\theta}$, $v^{2} = r\dot^{2} + r^{2}\dot{\theta}^{2}$, donc

$E_{m} = \frac{1}{2}mr\dot^{2} + \frac{1}{2}mr^{2}\dot{\theta}^{2} - \frac{GM_{T}m}{r}.$

D'après la question précédente, $r^{2}\dot{\theta} = C$, donc $r^{2}\dot{\theta}^{2} = C^{2}/r^{2}$ :

$E_{m} = \frac{1}{2}mr\dot^{2} + \frac{mC^{2}}{2r^{2}} - \frac{GM_{T}m}{r}, E_{p,eff}(r) = \frac{mC^{2}}{2r^{2}} - \frac{GM_{T}m}{r}$

$\{ E_{p,}\}_{e}\{_{ff(r)} \}$

$\square$

**Commentaire du correcteur.** $E_{p,eff}$ n'est pas une énergie potentielle physique : c'est un artifice
qui absorbe le terme centrifuge $\frac{1}{2}mr^{2}\dot{\theta}^{2}$ pour ramener le problème à un problème à une seule variable
$r$, formellement identique à un problème rectiligne.

**Question 6**

**Stratégie.** Étudier les limites de $E_{p,eff}$ en $0$ et en $+\infty$, chercher son minimum, puis lire la condition d'échappement sur le graphe comme une comparaison entre $E_{m}$ (horizontale) et l'asymptote de
$E_{p,eff}$.
(taertmt **R** rae **é** ce **d** tni **a** f, **c** $1$ **t** e$/$ **i** n $ro_{2}$ **n** $1$)$/$**.**: $r$ Q $E$)u:an $E$ d $(_{p}r_{,e}r)_{ff}\rightarrow\rightarrow(r)00\rightarrow_{-}^{+}$., l $+$ e $\infty$ ter.mQeu $m$ an $Cd^{2}/r(2\rightarrow r^{2})+$ ( $\infty$ ré,pucl'seisft, el'nin $1$ v$/$ e $rr^{2}$ se) d(olemtienremlee teenrm $1$ e$/r-$ d $G$ o $Mm^{T}$ in $m$ e$/$ l $r$ e

$p,$ `eff`
La dérivée $E_{p,eff}^{\prime}(r) = -mC^{2}/r^{3} + GM_{T}m/r^{2}$ s'annule en $r_{0} = C^{2}/(GM_{T})$, seul extremum,
$2$
négatif avant, positif après : c'est un minimum, de valeur $E_{p,eff}(r_{0}) = -\frac{m(GM_{T})}{2C^{2}} < 0$. La fonction

$E_{p,eff}$ décroît donc de $+\infty$ à $r = 0^{+}$ jusqu'à ce minimum en $r_{0}$, puis croît en tendant vers $0^{-}$ à l'infini
(figure 1).

$E_{p,eff}(r)$

$E_{m} > 0$ (diffusion)

$\frac{r}{r0 E_{m} < 0 (ét}$
at lié)

$E_{p,eff}(r_{0})$

**Figure 1** – Allure de l'énergie potentielle effective $E_{p,eff}(r)$ : minimum négatif en $r_{0}$, asymptote
horizontale $0$ à l'infini.

Le mouvement radial équivaut à celui d'un point fictif d'énergie $\frac{1}{2}mr\dot^{2} + E_{p,eff}(r) = E_{m}$ dans
ce puits effectif : $r\dot^{2} \geqslant 0$ impose $E_{m} \geqslant E_{p,eff}(r)$ pour tout $r$ atteint. Si $E_{m} < 0$, le point $P$ reste
confiné entre deux valeurs de $r$ où $E_{p,eff}(r) = E_{m}$ (état lié). Si $E_{m} \geqslant 0$, la droite horizontale $E_{m}$
reste au-dessus de l'asymptote $0^{-}$ pour tout $r$ au-delà du premier point de rebroussement : $r$ peut
croître indéfiniment, $P$ s'échappe à l'infini.

État de diffusion (échappement) si et seulement si $E_{m} \geqslant 0$

$\square$

**Commentaire du correcteur.** Le seuil $E_{m} = 0$ est indépendant de $C$ (donc du moment
cinétique, donc de la direction du tir) : c'est ce qui permettra à la question 7 d'ignorer l'angle de tir.

**Question 7**

**Rédaction.** D'après la question 6, l'échappement a lieu dès que $E_{m} \geqslant 0$, quelle que soit la valeur
de $C$. La vitesse de libération est donc la vitesse minimale au décollage ( $r = R_{T}$) telle que $E_{m} = 0$ :

$2 \surd$
$\frac{1}{2}mv_{\ell} - \frac{GM_{T}m}{R_{T}} = 0 =\Rightarrow v_{\ell} = \frac{2GM_{T}}{R_{T}}$

Numériquement :

$\sqrt{1,4}\sqrt{1,4 \cdot 10^{8}} 4 -_{1} 4 -_{1} -_{1}$
$v_{\ell} = \frac{2 \times 7,0 \cdot 10^{-11} \times 6,0 \cdot 10^{24}}{6,0 \cdot 10^{6}} = = \surd \times10 m \cdot s \approx 1,2 \cdot 10 m \cdot s = 12 km \cdot s$

$\square$

**Commentaire du correcteur.** Valeur cohérente avec la vitesse de libération terrestre usuelle
( $11,2$ km/s); l'écart vient des données arrondies de l'énoncé.

**Question 8**

**Rédaction.** Le modèle du gaz parfait suppose :
— les molécules sont assimilées à des points matériels (leur taille est négligeable devant la distance
moyenne qui les sépare);

— elles n'interagissent entre elles que par des chocs, supposés instantanés et élastiques; il n'y a
aucune autre interaction à distance;
— leur nombre est très grand, ce qui autorise une description statistique (vitesses distribuées de
façon isotrope et aléatoire, agitation thermique).
$\square$

**Commentaire du correcteur.** Question de cours; les trois hypothèses (taille négligeable, absence d'interaction à distance, grand nombre) doivent être données ensemble, pas seulement « les
molécules ne s'attirent pas ».

**Question 9**

$\sqrt{\langle v^{2}\rangle} 2$
**Rédaction.** La vitesse quadratique moyenne $u$ est définie par $u =$ , où $\langle v \rangle$ est la moyenne
du carré de la vitesse des molécules du gaz. Le théorème d'équipartition de l'énergie (modèle du gaz
parfait monoatomique, un seul degré de liberté de translation par direction) donne, pour une molécule
de masse $m_{at} = M_{He}/\mathcal{N}_{A}$ :
$\frac{1}{2}m_{at}\langle v^{2}\rangle = \frac{3}{2}k_{B}T, k_{B} = R/\mathcal{N}_{A}.$

En simplifiant par $\mathcal{N}_{A}$ :
$2 \surd$
$\frac{1}{2}M_{He} u = \frac{3}{2}RT =\Rightarrow u = \frac{3RT}{M_{He}}$

$\square$

$\sqrt{\langle v^{2}\rangle}$
**Commentaire du correcteur.** Ne pas confondre $u =$ (vitesse quadratique moyenne)
avec $\langle v\rangle$ (vitesse moyenne) : les deux diffèrent d'un facteur numérique proche de $1$ mais distinct, et
seule $u$ est demandée ici.

**Question 10**

**Rédaction.** Numériquement, à $T = 300$ K :

$\sqrt{1,8}\sqrt{1,8 \cdot 10^{6}} 3 -_{1} 3 -_{1} -_{1}$
$u = \frac{3 \times 8,0 \times 300}{4,0 \cdot 10^{-3}} = = \surd \times 10 m \cdot s \approx 1,3 \cdot 10 m \cdot s = 1,3 km \cdot s$

Le critère d'échappement donné par l'énoncé est $u > v_{\ell}/10$. Or $v_{\ell}/10 \approx 1,2 km \cdot s^{-1}$ (question 7),
donc
$u \approx 1,3 km \cdot s^{-1} > v_{\ell}/10 \approx 1,2 km \cdot s^{-1}.$

$u > v_{\ell}/10 :$ les atomes d'hélium peuvent s'échapper de l'atmosphère

Ceci explique la faible abondance de l'hélium dans l'atmosphère terrestre : contrairement aux molécules $N_{2}$ et $O_{2}$, bien plus lourdes (donc de $u$ bien plus faible à même température), l'hélium, très
léger, atteint une vitesse quadratique moyenne suffisante pour s'échapper continûment vers l'espace.
$\square$

**Commentaire du correcteur.** Le résultat est volontairement à la limite ( $1,3$ contre $1,2$ km/s) :
c'est cette proximité qui rend l'argument qualitatif utile — il faut comparer les deux valeurs numériquement, pas se contenter d'un « l'hélium est léger donc il s'échappe » sans le chiffrer.
## Partie II – Le laser hélium-néon

**Question 11**

**Rédaction.** Trois applications usuelles des lasers :

— Vie quotidienne / industrie : lecture optique de codes-barres et de disques (CD/DVD/Blu-ray);
— Médecine : chirurgie oculaire réfractive (LASIK), découpe et cautérisation tissulaire;
— Recherche / télécommunications : transmission de données par fibre optique sur de longues distances, et interférométrie de haute précision (mesure de longueurs, LIGO).
$\square$

**Commentaire du correcteur.** Question ouverte, sans piège : trois domaines distincts suffisent,
inutile d'en développer davantage.

**Question 12**

vnoolnu **R** mn **é** uiq **d** l,u **a** le **c** a **t** d **i** loi **o** si **n** sid**.** p'UéOenhpmcaornlodecffuaeclette $\vec{\jmath}$ Juor $=$ upl $\sigma$ ear $E\vec\vec{\jmath}$ fa $\cdot$ ii $E$ mt $\vec$ ap $=$ ousne $\sigma$ er $E$ ac $i_{2}$ otniundnfiuenctideievn:itscéi'te $\sigma$ éstd $\rightarrow$ eph $\infty$ cyos.uirqSauineltemicenhnfiatnmiienp,aédclcoeencptctraiuqbnuleeep( $E\vec$ lu'éiysnseéartngaciieet

dissipée resterait finie en temps fini). La seule possibilité compatible avec une énergie finie est

$E\vec = \vec0$ à l'intérieur d'un conducteur parfait

$\square$

**Commentaire du correcteur.** L'argument énergétique demandé par l'énoncé est précisément
celui-ci (dissipation Joule infinie); un simple « c'est le cas d'un conducteur » sans le lien courantpuissance ne répond pas à la question posée.

**Question 13**

**Stratégie.** Combiner les deux équations de Maxwell qui font intervenir $E\vec$ sans charge ni courant
(Maxwell-Faraday et Maxwell-Ampère), à l'aide de l'identité vectorielle fournie.
**Rédaction.** En l'absence de charges et de courants, les équations de Maxwell donnent

$-r\rightarrow otE\vec = -\frac{\partial B\vec}{\partial t}, -r\rightarrow otB\vec = \mu_{0}\epsilon_{0}\frac{\partial E\vec}{\partial t}, div E\vec = 0.$

En prenant le rotationnel de la première équation :

$-r\rightarrow ot\bigl(-r\rightarrow otE\vec\bigr) = -\frac{\partial}{\partial t}-r\rightarrow otB\vec = -\mu_{0}\epsilon_{0}\frac{\partial^{2}E\vec}{\partial t^{2}}.$

OD'rolù'i,deenntpitoésavnetct $c$ or $=$ ie $1$ ll$/$ e $\surd$ d $\mu$ on $\epsilon$ née: s'écrit $-r\rightarrow ot(-r\rightarrow otE\vec) = -g-ra\rightarrow d(divE\vec) - \Delta E\vec = -\Delta E\vec$ (puisque $div E\vec = 0$).

$0 0$
$\Delta E\vec - \frac{1}{c^{2}} \frac{\partial^{2}E\vec}{\partial t^{2}} = \vec0$

P $\partial_{2}$ o $E$ u $\vec$ r$/\partial E\vec t(_{2}x=,t)-=\omega_{2}ff\left(xx\right)ssiinn\left(\omega\omega tt\right)\vec{u}$, d('oonùd,eanperèdséspimenpdlaifinctaqtiuoendpea $x$ r) $s$, $in$ le $(\omega$ la $t$ p$)$ l:acien se réduit à $f^{\prime\prime}(x)sin(\omega t)$ et

$f^{\prime\prime}(x) + \frac{\omega^{2}}{c^{2}}f(x) = 0$

$\square$

**Commentaire du correcteur.** La « redémonstration » demandée par l'énoncé signifie qu'il
faut repartir des équations de Maxwell, pas admettre directement l'équation de d'Alembert : c'est
l'identité fournie qui permet l'étape clé (élimination du double rotationnel).

**Question 14**

**Rédaction.** La solution générale de $f^{\prime\prime} + k^{2}f = 0$ (avec $k = \omega/c$) est $f(x) = Acos(kx) +$
$B sin(kx)$. La continuité de $E$ et la nullité du champ dans les miroirs parfaits (question 12) imposent
$f(0) = 0$ et $f(L) = 0$ :
—— $ff\left(L0\right)==00\Rightarrow\Rightarrow AB=sin0($; $kL) = 0 \Rightarrow kL = n\pi, n \in \mathbb{N}^{\ast}$ (le cas $B = 0$ est exclu, sinon $f \equiv 0$).

D'où $k_{n} = n\pi/L$, $\omega_{n} = ck_{n}$, et
$\nu_{n} = \frac{\omega_{n}}{2\pi} = \frac{nc}{2L}$

L'intervalle spectral libre vaut alors

$ISL = \nu_{n+1} - \nu_{n} = \frac{c}{2L}$

$\square$

**Commentaire du correcteur.** L'ISL ne dépend pas de $n$ : les modes sont équirépartis en
fréquence, propriété caractéristique d'une cavité de longueur fixe qui sera exploitée telle quelle à la
question 15.

miroir ( $x = 0$) miroir ( $x = L$)

$x$

mode $n = 3$ : $f(x) = B sin(3\pi x/L)$, nœuds en $x = 0, 2L/3, 4L/3\rightarrow$ ici $x = 0,2,4,6$

**Figure 2** – Onde stationnaire dans la cavité : condition aux limites $f(0) = f(L) = 0$, ici pour $n = 3$.

**Question 15**

**Stratégie.** Mesurer la longueur $L$ du tube laser sur la photographie (figure 1) à l'aide de la barre
d'échelle « 2 cm », puis appliquer $ISL = c/(2L)$.
**Rédaction.** Sur la figure 1, la barre d'échelle représente $2$ cm; le boîtier du laser (du cône avant
au flasque arrière) mesure environ $6,8$ fois cette longueur, soit

$L \approx 6,8 \times 2 cm \approx 14 cm.$

D'où
$ISL = \frac{c}{2L} \approx \frac{3,0 \cdot 10^{8}}{2 \times 0,14} \approx 1,1 \cdot 10^{9} Hz = 1,1 GHz$

Cohérent avec la spécification du fabricant, $1090 MHz$

(écart relatif inférieur à $2\%$, tout à fait compatible avec la précision d'une mesure sur photographie).
$\square$

**Commentaire du correcteur.** La cavité optique réelle (entre les deux miroirs internes) est
légèrement plus courte que le boîtier externe mesuré sur la photo; l'accord obtenu ici est donc, pour
partie, favorisé par cette compensation — mais l'ordre de grandeur (le gigahertz) est en tout état
de cause le bon, et c'est lui qui est demandé.

**Question 16**

**Stratégie.** Relier le défilement des anneaux au déplacement du miroir mobile : un anneau apparaît (ou disparaît) au centre chaque fois que la différence de marche varie de $\lambda$.
**Rédaction.** Dans un Michelson en lame d'air, un déplacement $x$ du miroir mobile fait varier
la différence de marche de $\delta = 2x$ (aller-retour). Un anneau brillant défile au centre à chaque fois
que $\delta$ varie de $\lambda$. Pendant la durée $\tau$, le miroir se déplace de $x = V_{0}\tau$, donc $\delta$ varie de $2V_{0}\tau$, ce qui
correspond au défilement de $k = 2V_{0}\tau/\lambda$ anneaux :

$k = \frac{2V_{0}\tau}{\lambda} \Leftarrow\Rightarrow \lambda = \frac{2V_{0}\tau}{k}$

$\square$

**Commentaire du correcteur.** Le facteur $2$ (aller-retour de la lumière) est l'erreur la plus
fréquente sur ce type de protocole; il vient du fait que le trajet optique dans le bras mobile est
parcouru deux fois.

**Question 17**

**Stratégie.** $\lambda$ s'exprimant comme un produit/quotient de $V_{0}$, $\tau\bar$ et $k$, les incertitudes relatives
s'ajoutent en quadrature.
**Rédaction.** Avec $\lambda = 2V_{0}\tau\bar/k$, la loi de propagation des incertitudes (variables indépendantes)
donne
$\sqrt{\bigl( \bigr)^{2} \bigl( \bigr)^{2} \bigl( \bigr)^{2}}$
$u(\lambda) = \lambda \frac{u(V_{0})}{V_{0}} + \frac{u(\tau\bar)}{\tau\bar} + \frac{u(k)}{k}$

$\sqrt{n} \sqrt{20}$
avec $u(\tau\bar) = s_{\tau}/ = 1,9/ \approx 0,42$ s. Numériquement,

$\frac{u(V_{0})}{V_{0}} \approx 1,5 \cdot 10^{-3}, \frac{u(\tau\bar)}{\tau\bar} \approx 8,9 \cdot 10^{-3}, \frac{u(k)}{k} = 10^{-2},$

ce qui conduit à $u(\lambda) \approx \lambda\times1,35\cdot10^{-2} \approx 8,5$ nm, du même ordre de grandeur que la valeur $u(\lambda) = 7,6$
nm fournie par l'énoncé (l'écart, de l'ordre de $10\%$, est imputable aux arrondis successifs des données
expérimentales intermédiaires).
En retenant la valeur fournie $u(\lambda) = 7,6$ nm, l'écart normalisé entre la mesure $\lambda = 633,7$ nm et
la valeur attendue $632,8$ nm vaut

$z = \frac{\vert\lambda - 632,8\vert}{u(\lambda)} = \frac{0,9}{7,6} \approx 0,12.$

$z \approx 0,12 \ll 2 :$ la mesure est compatible avec la valeur attendue
$\square$
**Commentaire du correcteur.** Le critère usuel de compatibilité est $z \lesssim 2$; ici $z$ est très inférieur
à ce seuil, ce qui valide pleinement le protocole expérimental.

**Question 18**

**Stratégie.** Deux modes de fréquences voisines $\nu_{1},\nu_{2}$ produisent deux systèmes de franges légèrement décalés; le contraste s'annule (brouillage) quand les deux systèmes sont en opposition.
**Rédaction.** Pour une radiation unique de longueur d'onde $\lambda_{i} = c/\nu_{i}$, l'intensité au centre s'écrit
$I_{i}(\delta) \propto 1 + cos(2\pi\delta/\lambda_{i})$. Avec les deux modes d'intensités égales, l'intensité totale est

$I(\delta) \propto 2 + cos\bigl(\frac{2\pi\delta\nu_{1}}{c}\bigr) + cos\bigl(\frac{2\pi\delta\nu_{2}}{c}\bigr) = 2 + 2cos\bigl(\frac{\pi\delta(\nu_{1} + \nu_{2})}{c}\bigr)cos\bigl(\frac{\pi\delta ISL}{c}\bigr),$

en posant $\nu_{2} - \nu_{1} = ISL$. Le facteur rapide (fréquence moyenne) porte les franges; le facteur
lent $cos(\pi\delta ISL/c)$ est l'enveloppe qui module leur contraste. Le premier brouillage (annulation du
contraste) a lieu quand cette enveloppe s'annule pour la première fois :

$\frac{\pi\delta_{b} ISL}{c} = \frac{\pi}{2} =\Rightarrow \delta_{b} = \frac{c}{2ISL}$

$\square$

**Commentaire du correcteur.** C'est le même mécanisme que le brouillage du doublet du
sodium en TP de Michelson; ici c'est l'écart entre deux modes longitudinaux de la cavité qui joue
le rôle du doublet.

**Question 19**

**Rédaction.** Numériquement,

$\delta_{b} = \frac{c}{2ISL} = \frac{3,0 \cdot 10^{8}}{2 \times 1,1 \cdot 10^{9}} \approx 0,136 m \approx 13,6 cm$

ce qui correspond à un déplacement du miroir mobile $x_{b} = \delta_{b}/2 \approx 6,8$ cm depuis le contact optique.
Cette valeur est du même ordre de grandeur que la course maximale d'un interféromètre de Michelson pédagogique usuel (quelques centimètres à une dizaine de centimètres selon les modèles), voire
supérieure à celle des modèles à vis micrométrique fine.

Le brouillage n'est observable qu'à la limite, voire hors, de la course usuelle d'un Michelson de TP

$\square$

**Commentaire du correcteur.** Ce résultat explique pourquoi, en pratique, observer le
brouillage dû aux modes longitudinaux d'un laser He-Ne exige un interféromètre à grande course
ou un chariot motorisé, contrairement au doublet du sodium qui brouille à quelques dixièmes de
millimètre.
## Partie III – De l'hélium pour détecter les fuites

**Question 20**

**Rédaction.** Le principe fondamental de la dynamique appliqué à l'ion dans le référentiel galiléen
donne $m\frac{d\vec v}{dt} = e\vec{v} \wedge B\vec$, avec $B\vec = B\vec{e}_{z}$. En projection :

$\frac{dv_{x}}{dt} = \frac{eB}{m}v_{y}, \frac{dv_{y}}{dt} = -\frac{eB}{m}v_{x}, \frac{dv_{z}}{dt} = 0.$

La troisième équation donne $v_{z}(t) = v_{z}(0) = 0$ (car $\vec{v}(0) = v_{0}\vec{e}_{x}$), donc $z(t) = z(0) = 0$ pour tout $t$ :

la trajectoire de l'ion reste dans le plan $(O,\vec{e}_{x},\vec{e}_{y})$

$\square$

**Commentaire du correcteur.** Il faut bien projeter les trois équations avant de conclure sur
$v_{z}$ : c'est la seule composante non couplée aux deux autres, ce qui est spécifique à un champ $B\vec$ selon
$\vec{e}_{z}$.

**Question 21**

**Rédaction.** La force de Lorentz magnétique $e\vec{v} \wedge B\vec$ est à tout instant or $\bigl($ thogona $\bigr)$ le à $\vec{v}$ : sa
puissance $\mathcal{P} = e(\vec{v}\wedge B\vec)\cdot\vec{v} = 0$. Le théorème de l'énergie cinétique donne alors $\frac{d}{dt} \frac{1}{2}mv^{2} = \mathcal{P} = 0$,

donc $\Vert\vec{v}\Vert = v_{0}$ constante :

le mouvement est uniforme (vitesse de norme constante $v_{0}$)

D'après le repère de la figure 2 (axe $\vec{e}_{z}$ sortant du plan de la figure vers l'observateur), et puisque
l'ion doit s'incurver de $\vec{e}_{x}$ vers $-\vec{e}_{y}$ (du point $O$ vers le détecteur, situé en dessous), la force initiale
doit valoir $F\vec(0) = -ev_{0}B\vec{e}_{y}$ : or $F\vec(0) = ev_{0}\vec{e}_{x} \wedge B\vec = ev_{0}B (\vec{e}_{x} \wedge\vec{e}_{z}) = -ev_{0}B\vec{e}_{y}$ (car $\vec{e}_{x} \wedge\vec{e}_{z} = -\vec{e}_{y}$)
est bien orienté selon $-\vec{e}_{y}$ dès que $B > 0$ :

$B\vec$ est dirigé selon $+ \vec{e}_{z}$ (sortant du plan de la figure)

$\square$
**Commentaire du correcteur.** Le sens de $B\vec$ n'est pas donné a priori par l'énoncé (seule la
norme $B$ l'est) : il faut le déterminer par cohérence avec le sens de courbure dessiné sur la figure 2,
ce que l'énoncé demande explicitement.

**Question 22**

**Rédaction.** En reprenant les deux premières équations de la question 20 et en posant $\omega = eB/m$ :

$\frac{dv_{x}}{dt} = \omega v_{y}, \frac{dv_{y}}{dt} = -\omega v_{x}$

$\square$

**Commentaire du correcteur.** Système linéaire couplé du premier ordre : c'est exactement la
structure qui justifie l'introduction de la variable complexe à la question suivante.

**Question 23**

**Rédaction.** Avec $u = v_{y} + jv_{x}$,

$\frac{d}{d}\frac{u}{t} = \frac{dv_{y}}{dt} + j\frac{dv_{x}}{dt} = -\omega v_{x} + j\omega v_{y} = j\omega(v_{y} + jv_{x}) = j\omega u,$

(en utilisant $j\omega(v_{y} + jv_{x}) = j\omega v_{y} - \omega v_{x}$, qui redonne bien $-\omega v_{x} + j\omega v_{y}$). D'où

$\frac{d}{d}\frac{u}{t} - j\omega u = 0$

$\square$

**Commentaire du correcteur.** Vérifier le calcul en développant $j\omega_{\frac{u}{pl}}$ terme à terme évite l'erreur
de signe la plus fréquente sur ce genre de changement de variable com exe.

**Question 24**

**Rédaction.** L'équation différentielle du premier ordre à coefficient constant se résout en $u(t) =$
$u(0)e^{j\omega t}$. Les conditions initiales $v_{x}(0) = v_{0}$, $v_{y}(0) = 0$ donnent $u(0) = 0 + jv_{0} = jv_{0}$, donc

$u(t) = jv_{0} e^{j\omega t} = jv_{0}(cos\omega t + jsin\omega t) = -v_{0} sin\omega t + jv_{0} cos\omega t.$

En identifiant partie réelle ( $v_{y}$) et partie imaginaire ( $v_{x}$) :

$v_{x}(t) = v_{0} cos(\omega t), v_{y}(t) = -v_{0} sin(\omega t)$

$\square$

**Commentaire du correcteur.** On vérifie immédiatement $v_{x}(0) = v_{0}$, $v_{y}(0) = 0$ : ce contrôle
rapide des conditions initiales sur le résultat final est indispensable et coûte deux lignes.

**Question 25**

**Rédaction.** En intégrant, avec $x(0) = y(0) = 0$ :

$x(t) = \int_{0}^{t} v_{0} cos(\omega t^{\prime})dt^{\prime} = \frac{v_{0}}{\omega} sin(\omega t),$

$y(t) = \int^{t} -v_{0} sin(\omega t^{\prime})dt^{\prime} = \frac{v_{0}}{\omega}\bigl(cos(\omega t) - 1\bigr).$

$\frac{0}{x(t) = sin(\omega t), y(t) = \bigl(cos(\omega t) - 1\bigr)}$
$\frac{v_{0}}{\omega} \frac{v_{0}}{\omega}$

$\square$

**Commentaire du correcteur.** Ne pas oublier la constante d'intégration dans $y(t)$ (imposée
par $y(0) = 0$) : c'est elle qui décale le centre du cercle par rapport à $O$, point essentiel pour la
question suivante.

**Question 26**

**Rédaction.** Calculons $x(t)^{2} + \bigl(y(t) + v_{0}/\omega\bigr)^{2}$ :

$x^{2} + \Bigl(y + \frac{v_{0}}{\omega}\Bigr)^{2} = \frac{v_{0}}{\omega^{2}}^{2} sin^{2}(\omega t) + \frac{v_{0}}{\omega^{2}}^{2} cos^{2}(\omega t) = \frac{v_{0}}{\omega^{2}}^{2} =$ constante$.$

La trajectoire est donc le cercle de centre $\Omega = (0,-v_{0}/\omega)$ et de rayon $R = v_{0}/\omega$. Avec $\omega = eB/m$ :

trajectoire circulaire de rayon $R = \frac{mv_{0}}{eB}$

$\square$

**Commentaire du correcteur.** Le centre du cercle n'est pas $O$ mais $(0,-v_{0}/\omega)$ : $O$ est un point
de la trajectoire (celui où l'ion entre dans le champ), pas son centre.

$\vec{e}^{y} O \vec{v}_{0}$
$\vec{e}_{x}$
$B\vec$ (sortant)
$R$

$\Omega(0,-R)$

**Figure 3** – Trajectoire circulaire de l'ion dans le champ $B\vec = B\vec{e}_{z}$ : centre en $(0,-R)$, rayon
$R = mv_{0}/(eB)$.

**Question 27**

$\sqrt{2E_{c}/m}$
**Stratégie.** À charge et énergie nétique fixées, $v_{0} =$ ne dépend que de $m$, donc
$\surd \surd_{\frac{ci}{m}}$
$R = mv_{0}/(eB) = 2mE_{c}/(eB) \propto$ : plus l'ion est lourd, plus son rayon de courbure est grand.

**Rédaction.** Sur la figure 2, les trois trajectoires s'écartent d'autant plus de l'axe d'entrée que
leur rayon est grand : la trajectoire (1), la plus resserrée (rayon le plus petit), correspond aux ions
les plus légers; la trajectoire (3), la plus large (rayon le plus grand), correspond aux ions les plus
lourds; la trajectoire (2), intermédiaire, alignée avec l'ouverture du détecteur, correspond à l'espèce
que l'appareil est réglé pour détecter, c'est-à-dire l'hélium.

$(1) :$ ions légers $(H_{2}, 3He) [$ masse la plus faible$]$
$(2) :$ ions hélium $(^{4}He) [$ trajectoire calibrée sur le détecteur$]$

$(3) :$ ions lourds $(N_{2},O_{2},CO_{2},Ar) [$ masse la plus forte$]$

$\square$

**Commentaire du correcteur.** L'hypothèse « même charge, même énergie cinétique » est
essentielle : c'est elle qui permet de comparer les rayons uniquement via la masse; avec des vitesses
initiales différentes, l'ordre des rayons ne serait plus celui des masses.

**Question 28**

**Rédaction.** Le quart de cercle est parcouru à vitesse constante $v_{0}$ sur un arc de longueur
$\pi R/2$, donc $\tau = \pi R/(2v_{0}) = \pi m/(2eB)$ (en utilisant $R = mv_{0}/(eB)$). Avec $m = M_{He}/\mathcal{N}_{A} =$
$4,0 \cdot 10^{-3}/6,0 \cdot 10^{23} \approx 6,67 \cdot 10^{-27}$ kg :

$\tau = \frac{\pi m}{2eB} = \frac{\pi \times 6,67 \cdot 10^{-27}}{2 \times 1,6 \cdot 10^{-19} \times 0,10} \approx 6,5 \cdot 10^{-7} s$

$\square$

**Commentaire du correcteur.** $\tau$ ne dépend pas de $v_{0}$ (il s'exprime uniquement en fonction de
$m$, $e$, $B$) : c'est une propriété générale du mouvement cyclotron, la période (et donc la fraction de
période que représente un quart de tour) étant indépendante de la vitesse.

**Question 29**

**Rédaction.** D'après $R = mv_{0}/(eB)$, $v_{0} = eBR/m$. Pour $R$ de l'ordre du centimètre (prenons
$R = 3 \cdot 10^{-2}$ m) :

$v_{0} = \frac{eBR}{m} = \frac{1,6 \cdot 10^{-19} \times 0,10 \times 3 \cdot 10^{-2}}{6,67 \cdot 10^{-27}} \approx 7 \cdot 10^{4} m \cdot s^{-1}.$

Le rapport à la célérité de la lumière vaut

$\frac{v_{0}}{c} \approx \frac{7 \cdot 10^{4}}{3,0 \cdot 10^{8}} \approx 2 \cdot 10^{-4} \ll 1.$

$v_{0} \ll c :$ l'approximation non relativiste est parfaitement justifiée
$\square$

**Commentaire du correcteur.** Le facteur de Lorentz correspondant, $\gamma-1 \sim \frac{1}{2}(v_{0}/c)^{2} \sim 2\cdot10^{-8}$,
est totalement négligeable : le traitement classique du mouvement (question 20 à 28) était bien licite
a priori, et cette question le confirme a posteriori.

## Partie IV – Des bulles de savon remplies d'hélium

**Question 30**

**Rédaction.** Pour la sphère de rayon $r$ : $V_{0} = \frac{4}{3}\pi r^{3}$ donc $r = \bigl(\frac{3V_{0}}{4\pi}\bigr)^{1/3}$, et $S_{s} = 4\pi r^{2} =$

$4\pi \bigl(\frac{3V_{0}}{4\pi}\bigr)^{2/3}$. Pour le cube d'arête $a$ : $V_{0} = a^{3}$ donc $a = V_{0}^{1/3}$, et $S_{c} = 6a^{2} = 6V_{0}^{2/3}$. Le rapport (à

$2/3$
$V_{0}$ fixé, les puissances de $V_{0}$ se simplifient) :

$\frac{S_{s}}{S_{c}} = \frac{4\pi}{6} \bigl(\frac{3}{4\pi}\bigr)^{2/3} = \frac{2\pi}{3} \bigl(\frac{3}{4\pi}\bigr)^{2/3} .$

Élevons ce rapport au cube pour vérifier qu'il vaut bien $\pi/6$ :

$\bigl(\frac{2\pi}{3}\bigr)^{3} \bigl(\frac{3}{4\pi}\bigr)^{2} = \frac{8\pi^{3}}{27} \times \frac{9}{16\pi^{2}} = \frac{72\pi^{3}}{432\pi^{2}} = \frac{\pi}{6}.$

Donc $\frac{S_{s}}{S_{c}} = \Bigl(\frac{\pi}{6}\Bigr)^{1/3}$, et puisque $\pi/6 \approx 0,52 < 1$ :

$\frac{S_{s}}{S_{c}} = \Bigl(\frac{\pi}{6}\Bigr)^{1/3} \approx 0,81 < 1$

À volume égal, la sphère a une surface strictement plus petite que le cube : parmi tous les solides,
la sphère minimise la surface à volume fixé. C'est cette minimisation de l'énergie de surface (tension
superficielle) qui explique la forme sphérique des bulles de savon. $\square$

**Commentaire du correcteur.** Le calcul intermédiaire « élever au cube pour vérifier » évite
de manipuler des puissances $2/3$ peu maniables : c'est une astuce de rédaction, pas une étape
supplémentaire de physique.

$r$

$a$
sphère : $V_{0} = \frac{4}{3}\pi r^{3}$, $S_{s} = 4\pi r^{2}$ cube : $V_{0} = a^{3}$, $S_{c} = 6a^{2}$

**Figure 4** – Sphère et cube de même volume $V_{0}$ : la sphère a la plus petite surface.

**Question 31**

**Stratégie.** Écrire l'équilibre des forces verticales (poids de l'hélium intérieur, poids de la coque
liquide, poussée d'Archimède) à $r = r_{c}$, rayon pour lequel la bulle est à la limite entre monter et
descendre.
**Rédaction.** La bulle de rayon critique $r_{c}$ est soumise à :
— son poids, somme du poids de l'hélium intérieur ( $\rho_{He} \cdot \frac{4}{3}\pi r_{c}^{3} \cdot g$) et du poids de la coque liquide,
de volume $\approx 4\pi r_{c}^{2}e$ (coque mince, $e \ll r_{c}$) : $\rho_{\ell} \cdot 4\pi r_{c}^{2}e \cdot g$ ;
— la poussée d'Archimède, égale au poids d'une boule d'air de rayon $r_{c} + e \approx r_{c}$ : $\rho_{a} \cdot \frac{4}{3}\pi r_{c}^{3} \cdot g$.

À la limite (rayon critique), ces forces s'équilibrent :

$\rho_{He}\frac{4}{3}\pi r_{c}^{3}g + \rho_{\ell} 4\pi r_{c}^{2}eg = \rho_{a}\frac{4}{3}\pi r_{c}^{3}g.$

En divisant par $4\pi r_{c}^{2}g$ :

$\frac{\rho_{He}r_{c}}{3} + \rho_{\ell}e = \frac{\rho_{a}r_{c}}{3} =\Rightarrow e = \frac{(\rho_{a} - \rho_{He})r_{c}}{3\rho_{\ell}}$

Numériquement :

$e = \frac{(1,2 - 0,2) \times 6 \cdot 10^{-3}}{3 \times 1,0 \cdot 10^{3}} = \frac{6 \cdot 10^{-3}}{3 \cdot 10^{3}} = 2 \cdot 10^{-6} m = 2 \mu m$

$\square$

**Commentaire du correcteur.** Le poids de la coque n'est pas négligeable devant celui de
l'hélium malgré sa faible épaisseur : $\rho_{\ell}$ est mille fois plus grand que $\rho_{He}$, ce qui compense largement
le facteur $e/r_{c} \ll 1$. L'oublier conduirait à une équation sans solution pour $e$.

**Question 32**

**Stratégie.** Utiliser le théorème de Malus (les surfaces d'onde sont orthogonales aux rayons, où
qu'on les prenne) pour comparer, à l'infini, le chemin optique du rayon (2) — qui traverse deux fois
le film — à celui du rayon (1) — qui se réfléchit directement en surface.
**Rédaction.** D'après le théorème de Malus et le retour inverse de la lumière, la différence de
marche entre (2) et (1), à l'infini, se ramène à la différence de chemin optique accumulée strictement
à l'intérieur du film : le rayon (2) parcourt deux fois la traversée oblique du film d'épaisseur $e$ sous
l'angle de réfraction $i_{2}$, soit un chemin optique $2n_{\ell}ecosi_{2}$ (projection normale du trajet oblique
aller-retour). En phase, cela correspond à un déphasage $\frac{2\pi}{\lambda} \times 2n_{\ell}ecosi_{2} = \frac{4\pi n_{\ell}e}{\lambda} cosi_{2}$.

À cela s'ajoute le déphasage de réflexion : le rayon (1) subit, à la réflexion air/liquide, un saut
de phase de $\pi$ (donné); le rayon (2), lui, se réfléchit à l'intérieur du film sur l'interface liquide/air
(indice décroissant), ce qui ne produit aucun saut de phase. Le déphasage total entre (2) et (1) est
donc
$\varphi = \frac{4\pi n_{\ell}e}{\lambda} cosi_{2} - \pi = \frac{\alpha}{\lambda} cosi_{2} - \pi , \alpha = 4\pi n_{\ell}e$

$\square$

**Commentaire du correcteur.** Le point délicat est le décompte des sauts de phase : seul le
arauycounn((1s)aernéflaecxcuiomnuslee ufanit( $\pi$ liq, uàildaer $\rightarrow$ éfleaxiiro,ninadiric $\rightarrow$ e dliéqcuroidises,ainntd)ic—e cdro'oisùsalent$-$), $\pi$ leisroalyéonet(n2)onn'$-$ en $2\pi$ acocuum $0$ u. le

**Question 33**

**Rédaction.** Les longueurs d'onde éteintes correspondent à des interférences destructives, soit
$\varphi \equiv \pi [2\pi]$ : $\varphi_{k} = (2k + 1)\pi$, $k \in \mathbb{Z}$. Avec $\varphi_{k} = (\alpha/\lambda_{k})cosi_{2} - \pi$ :

$\frac{\alpha}{\lambda_{k}} cosi_{2} - \pi = (2k + 1)\pi =\Rightarrow \frac{\alpha}{\lambda_{k}} cosi_{2} = 2(k + 1)\pi.$

En posant $k^{\prime} = k + 1 \in \mathbb{Z}$ (renommé $k$ pour l'écriture finale, $k \in \mathbb{N}^{\ast}$ pour $\lambda_{k} > 0$) :

$\lambda_{k} = \frac{\alpha cosi_{2}}{2\pi k} = \frac{2n_{\ell}ecosi_{2}}{k}, k \in \mathbb{N}^{\ast}$

$\square$

**Commentaire du correcteur.** Un décalage d'indice dans la définition de l'entier $k$ (ici $k =$
$k^{\prime}+1$) est sans incidence physique : seul compte l'espacement régulier des $\lambda_{k}$ en $1/\lambda$, qui sera exploité
à la question suivante.

**Question 34**

**Stratégie.** À incidence normale ( $i_{2} = 0$), les longueurs d'onde éteintes vérifient $1/\lambda_{k} = k/(2n_{\ell}e)$ :
elles sont donc en progression arithmétique en $1/\lambda$, de raison $1/(2n_{\ell}e)$. Repérer sur le spectre (figure
5) l'écart entre extrema successifs en $1/\lambda$ donne directement $e$.
**Rédaction.** La lecture précise du spectre de la figure 5 donne les longueurs d'onde des maxima
successifs (constructifs, alternant régulièrement avec les minima éteints) : approximativement $368$,
$395$, $427$, $464$, $507$, $560$, $622$ et $697$ nm. En portant $1000/\lambda$ (en $\mu m^{-1}$) pour chacun, l'écart entre
deux extrema consécutifs est remarquablement constant, de valeur moyenne

$\Delta\bigl(\frac{1}{\lambda}\bigr) \approx 0,183 \mu m^{-1}.$

Or cet écart vaut, d'après la question précédente (deux ordres $k$ consécutifs), $1/(2n_{\ell}e)$ :

$e = \frac{1}{2n_{\ell} \Delta(1/\lambda)} = \frac{1}{2 \times 1,33 \times 0,183} \approx 2,0 \mu m$

Accord excellent avec $e \approx 2 \mu m$ trouvé à la question 31
$\square$

**Commentaire du correcteur.** La méthode par écart entre extrema (plutôt qu'un unique
maximum, dont l'ordre $k$ absolu est inconnu) est la seule exploitable ici : elle ne requiert pas de
connaître l'ordre d'interférence, seulement l'espacement régulier en $1/\lambda$.

**Question 35**

**Stratégie.** Modéliser un rayon entrant parallèlement à l'axe de la fibre au bord intérieur de
la courbure : en ligne droite, il rencontre le bord extérieur sous un angle d'incidence qui décroît
quand le rayon de courbure $R$ diminue; il faut que cet angle reste au moins égal à l'angle critique
de réflexion totale.
**Rédaction.** Notons $r_{i} = R - d/2$ le rayon (par rapport au centre de courbure $O^{\prime}$) du bord
intérieur du cœur, et $r_{o} = R + d/2$ celui du bord extérieur. Un rayon qui entre tangentiellement au
cercle intérieur (distance de $O^{\prime}$ à ce rayon égale à $r_{i}$) rencontre le cercle extérieur en un point $P$ tel
que le triangle rectangle formé par $O^{\prime}$, le pied de la perpendiculaire, et $P$ donne, pour l'angle $i$ entre
le rayon lumineux et la normale $O^{\prime}P$ en $P$ :

$sini = \frac{r_{i}}{r_{o}} = \frac{R - d/2}{R + d/2}.$

La réflexion totale à l'interface cœur/gaine exige $i \geqslant i_{c}$, angle critique défini par $sini_{c} = n_{2}/n_{1}$. Le
rayon minimal correspond à l'égalité :

$\frac{R - d/2}{R + d/2} = \frac{n_{2}}{n_{1}} =\Rightarrow n_{1}(R - d/2) = n_{2}(R + d/2) =\Rightarrow R(n_{1} - n_{2}) = \frac{d}{2}(n_{1} + n_{2})$

$R_{min} = \frac{d(n_{1} + n_{2})}{2(n_{1} - n_{2})}$

Numériquement :

$R_{min} = \frac{50 \cdot 10^{-6} \times (1,55 + 1,45)}{2 \times (1,55 - 1,45)} = \frac{50 \cdot 10^{-6} \times 3,00}{0,20} = 7,5 \cdot 10^{-4} m = 0,75 mm$

$\square$

**Commentaire du correcteur.** Le résultat $R_{min} \propto 1/(n_{1} - n_{2})$ est cohérent avec l'intuition :
plus le contraste d'indice cœur/gaine est grand, mieux la lumière est confinée, et plus la fibre tolère
un rayon de courbure petit sans perte.

$P$

$i$

$O^{\prime} d$

rayon $r_{o} = R + d/2$

rayon $r_{i} = R - d/2$

**Figure 5** – Géométrie du confinement dans la fibre courbée : rayon tangent au bord intérieur, angle
d'incidence $i$ sur le bord extérieur en $P$.
## Partie V – Gonfler un ballon volant sans hélium

**Question 36**

**Rédaction.** Le dihydrogène gazeux produit par la réaction est beaucoup moins dense que l'air
( $\rho_{H2} \approx 0,09$ kg $\cdot m^{-3}$ contre $\rho_{a} = 1,2$ kg $\cdot m^{-3}$). À mesure qu'il s'accumule dans le ballon, la masse
volumique moyenne de l'ensemble (enveloppe $+$ gaz) diminue; lorsque la poussée d'Archimède (qui
dépend du volume du ballon et de la masse volumique de l'air ambiant) dépasse le poids total du
système, le ballon s'envole — exactement comme un ballon gonflé à l'hélium, autre gaz plus léger
que l'air.
Le $H_{2}$, très peu dense, joue le même rôle porteur que l'hélium
$\square$

**Commentaire du correcteur.** L'argument est purement qualitatif (aucune donnée numérique
n'est fournie ni demandée ici) : il suffit de comparer les masses volumiques du gaz produit et de l'air,
sans calcul de poussée détaillé.

**Question 37**

**Rédaction.** Une base forte est une espèce qui réagit totalement (transformation quantitative,
n $N$ o $an_{+}$ éq $+$ uil $H$ ib $O$ r $é_{-}$ e) aevsetculn'eeasuimppoluerdliisbséorleurtidoenstiootnasleh(yld'iroonxy $H$ d $Oe_{-}$: pesotudrélj'àhypdrréosxeyndtedadnessloedsioulmid,e $N$ io $a$ n $O$ iq $H$ ue $\rightarrow$),

$(aq) (aq)$
par opposition à une base faible qui ne se protonerait que partiellement.
Pour $c = 0,1$ mol $\cdot L^{-1}$, la dissociation étant totale, $[HO^{-}] = c$ (l'autoprotolyse de l'eau est
négligeable car $c \gg 10^{-7}$ mol $\cdot L^{-1}$). D'où $pOH = -log c = 1$, et

$pH = pK_{e} - pOH = 14 - 1 = 13$

$\square$

**Commentaire du correcteur.** Le qualificatif « forte » porte sur la dissociation (totale), pas
sur la concentration : une base forte très diluée reste une base forte, seul le pH change.

**Question 38**

**Stratégie.** Calculer le nombre d'oxydation de l'aluminium dans chaque espèce (règle de la neutralité électrique globale, O au n.o. $-II$, H au n.o. $+I$), puis positionner les domaines en lisant les
frontières de la figure 7 : deux niveaux de n.o. ( $0$ et $+III$) séparent les domaines par des frontières
horizontales/obliques (redox), tandis que les frontières verticales séparent les espèces de même n.o.
(acido-basique).
**Rédaction.** Nombres d'oxydation :
— $A\ell_{(s)}$ : corps simple, n.o. $= 0$.
— $A\ell^{3}\left(_{aq)}^{+}$ : ion monoatomique, n.o. $= +III$.
— $A\ell OH)_{3(s)}$ : neutralité, $n.o.(A\ell) + 3(-II) + 3(+I) = 0 \Rightarrow n.o.(A\ell) = +III$.
— $A\ell(OH)_{4}^{-}$ : charge $-1$, $n.o.(A\ell) + 4(-II) + 4(+I) = -1 \Rightarrow n.o.(A\ell) = +III$.

La lecture précise de la figure 7 (frontières à $pH = 4$ et $pH = 9$, niveau redox à $E = -1,75$ V pour
$pH < 4$) donne, en croisant avec la position relative des quatre boîtes A, B, C, D :

$A = A\ell_{(aq)}^{3+} (n.o. = +III, pH < 4)$

$B = A\ell_{(s)} (n.o. = 0,$ domaine du bas, tout pH$)$
$C = A\ell(OH)_{3(s)} (n.o. = +III, 4 < pH < 9)$
$D = A\ell(OH)_{4}^{-} (n.o. = +III, pH > 9)$

Le domaine B, celui du métal $A\ell_{(s)}$ lui-même, est le domaine d' **immunité** (aucune forme oxydée n'y
est stable, le métal ne peut pas se corroder). Le domaine C, celui du solide $A\ell(OH)_{3}$ qui forme une
couche protectrice adhérente à la surface du métal, est le domaine de **passivation**. Les domaines A
et D, où l'aluminium n'existe que sous forme dissoute (ions), sont les domaines de **corrosion**. $\square$

**Commentaire du correcteur.** Piège classique : confondre passivation et immunité. L'immunité
est le domaine du métal natif (aucune réaction possible), la passivation est le domaine d'un composé solide protecteur (réaction possible mais bloquée par la couche formée) — seule la corrosion
correspond à une dissolution effective et durable.

**Question 39**

Ndaenr **S** nss **t** lt' **r** é **a** dq **t** uu **é** i **g** clio **i** b **e** ur**.** peSldeue $A$ rp $\ell$ la $r_{3}é_{+}$ fcr$/$ iop $A$ ni $\ell$ ttaiètrioeanv $A$.ec $\vert$ S $C$ ular(vmlaeêrftmricoeanlcteoi,ènr $p$ ve $H$ e $A$ nt $=\vert$ i $B$ o $4$ n().h, ourtiizloisnetrallae,c $E$ on $=$ ven$-$ t $1$ io$,7$ n $5$ dVe)t,rauctéili $[$ s $A$ er $\ell^{3}l^{+}$ a$]$ lo $=$ i $cd^{T}$ e

$(s)$
**Rédaction.** Estimation de $E^{\circ}(A\ell^{3+}/A\ell)$. Sur la frontière $A\vert B$, le couple $A\ell^{3+} + 3e^{-} \leftrightharpoons A\ell_{(s)}$
obéit à la loi de Nernst $E = E^{\circ} + \frac{0,06}{3} log[A\ell^{3+}]$. À la frontière, $[A\ell^{3+}] = c_{T} = 10^{-3}$ mol $\cdot L^{-1}$, et la

figure donne $E = -1,75$ V (indépendant de pH, cohérent avec une frontière horizontale) :

$-1,75 = E^{\circ} + 0,02log(10^{-3}) = E^{\circ} - 0,06 =\Rightarrow E^{\circ} \approx -1,69 V$

Comparable à la valeur fournie $E^{\circ} = -1,66 V ($ écart $0,03 V)$

appEarsatiîtmqautiaonndd $[$ e $Ap\ell K_{s 3+}]([AH\ell O(O_{-}]H_{3})=_{3})K$. À,laavferco,nàtièlaref $A$ ro $\vert$ n $C$ ti(è $p$ re $H$, $=[A\ell4_{3},_{+}$ lu$]$ e $=$ su $c$ r laetfi $[$ g $H$ u $O$ r $e_{-}$),$]$ l $=$ e p $1$ r $0é_{p}c_{H}$ i $p_{-}i_{1}t_{4}$ é : $A\ell(OH)_{3}$
$s T$
$K_{s} = c_{T} \times 10^{3(pH-14)} =\Rightarrow pK_{s} = -log c_{T} - 3(pH - 14) = 3 - 3 \times (4 - 14) = 3 + 30$

$pK_{s} \approx 33$

Comparable à la valeur fournie $pK_{s} = 33,5$

$\square$

**Commentaire du correcteur.** Les deux estimations, obtenues indépendamment à partir de
deux frontières différentes de la même figure, tombent chacune à moins de $2\%$ des valeurs fournies
par l'énoncé : c'est un bon test de cohérence de la lecture graphique.

**Question 40**

**Stratégie.** Écrire la de $m_{-}$ i-équation du couple $A\ell(OH)_{4}^{-}/A\ell_{(s)}$ (frontière $B\vert D$), ap $p_{-}$ liquer Nernst
avec la convention $[A\ell(OH)_{4} ] = c_{T}$, et faire apparaître la dépendance en pH via $[HO ]$.
atom **R** e **é** s **d**: **a**$-$ **ct** $1$ **io**$-$ **n** $3$**.** L $=$ e$-$ c $4$ ouàplgeaus'céhcer,it $4A\times\ell\left(O-H1\right)_{4}^{-}=+-34eà^{-}$ d $\leftrightharpoons$ roi $A$ te $\ell)_{(s}._{)}$ L $+$ a $4$ lo $H$ i $O$ d $e^{-}$ N(derénjàstédqounilniberé en charge et en

$\circ\prime - \circ\prime - -$
$E = E + \frac{0,06}{3} log \frac{[A\ell(OH)_{4} ]}{[HO^{-}]^{4}} = E + 0,02log[A\ell(OH)_{4} ] - 0,08log[HO ].$

Avec $log[HO^{-}] = pH - 14$ et $[A\ell(OH)_{4}^{-}] = c_{T}$ à la frontière (constante), le seul terme dépendant de
pH est $-0,08(pH - 14)$ :
$\frac{dE}{dpH} = -0,08$ V/unité de pH

Or la lecture de la figure 7 entre les points $(pH = 9, E = -2,05$ V$)$ et $(pH = 14, E = -2,45$ V$)$
donne une pente
$\frac{-2,45 - (-2,05)}{14 - 9} = \frac{-0,40}{5} = -0,08$ V/unité de pH$.$

Accord exact entre la pente théorique et la pente lue sur le diagramme
$\square$

**Commentaire du correcteur.** L'accord parfait ($-0,08$ V/pH des deux côtés) confirme à la
fois l'écriture correcte de la demi-équation (coefficient $4$ devant $HO^{-}$, donc facteur $0,08 = 4 \times 0,02$)
et la lecture graphique des deux points remarquables de la frontière.

$E$ (V) 4 9 14
pH

A : $A\ell^{3+}$ C : $A\ell(OH)_{3}$

D : $A\ell(OH)_{4}^{-}$
$-1,75$

$-2,05$

B : $A\ell_{(s)}$
$-2,45$

**Figure 6** – Reconstitution du diagramme potentiel-pH de l'aluminium (figure 7) avec les points
remarquables utilisés aux questions 38 à 40.

**Question 41**

**Rédaction.** En milieu basique, avec la production observée d'ions aluminate et de dihydrogène :

Oxydation : $A\ell_{(s)} + 4HO_{(aq)}^{-} \rightarrow A\ell(OH)_{4 (aq)}^{-} + 3e^{-}$

Réduction : $2H_{2}O_{(\ell)} + 2e^{-} \rightarrow H_{2(g)} + 2HO_{(aq)}^{-}$

Pour équilibrer les électrons échangés (ppcm de $3$ et $2$ = $6$), on multiplie la première par $2$ et la
seconde par $3$ :

$2A\ell + 8HO^{-} \rightarrow 2A\ell(OH)_{4}^{-} + 6e^{-}, 6H_{2}O + 6e^{-} \rightarrow 3H_{2} + 6HO^{-}.$

En sommant et en simplifiant les $6e^{-}$ et $6HO^{-}$ communs aux deux membres ( $8 - 6 = 2$ restants à
gauche) :
$2A\ell_{(s)} + 2HO_{(aq)}^{-} + 6H_{2}O_{(\ell)} \rightarrow 2A\ell(OH)_{4 (aq)}^{-} + 3H_{2(g)}$

$\square$

**Commentaire du correcteur.** Vérification systématique : Al (2=2), O ( $2 + 6 = 8$ à gauche,
$2 \times 4 = 8$ à droite), H ( $2 + 12 = 14$ à gauche, $2 \times 4 + 3 \times 2 = 14$ à droite), charge ( $2 \times (-1) = -2$
des deux côtés). Les quatre bilans doivent être vérifiés, pas seulement la charge.

**Question 42**

**Rédaction.** La loi de Hess appliquée à l'enthalpie libre standard de la réaction $2A\ell + 2HO^{-} +$
$6H_{2}O \rightarrow 2A\ell(OH)_{4}^{-} + 3H_{2}$ donne

$\Delta_{r}G^{\circ} = \bigl[2\Delta_{f}G^{\circ}(A\ell(OH)_{4}^{-}) + 3\Delta_{f}G^{\circ}(H_{2})\bigr] - \bigl[2\Delta_{f}G^{\circ}(A\ell) + 2\Delta_{f}G^{\circ}(HO^{-}) + 6\Delta_{f}G^{\circ}(H_{2}O)\bigr]$

$= \bigl[2(-1325) + 0\bigr] - \bigl[0 + 2(-230) + 6(-237)\bigr] = -2650 - (-460 - 1422) = -2650 + 1882$

$\circ -1$
$\frac{\Delta_{r}G = -768 kJ \cdot mol}{\bigl( \circ\bigr)}$

La relation $\Delta_{r}G^{\circ} = -RT lnK^{\circ}$ donne $K^{\circ} = exp -\frac{\Delta_{r}G}{RT}$ :

$lnK^{\circ} = \frac{768000}{8,3 \times 298} \approx 310,5 =\Rightarrow log_{10} K^{\circ} = \frac{310,5}{ln10} \approx 134,9$

$K^{\circ} \approx 8 \cdot 10^{134} ($ cohérent avec la valeur donnée $K^{\circ} = 7 \cdot 10^{134})$

Une constante d'équilibre aussi gigantesque signifie que la réaction est thermodynamiquement totale :
à l'équilibre, les réactifs limitants sont intégralement consommés, ce qui justifie de la traiter comme
une transformation quantitative dans le calcul de la question 43. $\square$

**Commentaire du correcteur.** L'accord entre le $K^{\circ}$ recalculé ( $8 \cdot 10^{134}$) et celui donné par
l'énoncé ( $7 \cdot 10^{134}$) valide le calcul de $\Delta_{r}G^{\circ}$ ; un écart de plusieurs ordres de grandeur aurait signalé
une erreur de signe ou de stœchiométrie.

**Question 43**

**Rédaction.** Le dihydrogène est assimilé à un gaz parfait : $n(H_{2}) = \frac{PV}{RT}$, avec $P = 1,013 \cdot 10^{5}$

Pa, $V = 5,0 \cdot 10^{-3} m^{3}$, $T = 298$ K :

$n(H_{2}) = \frac{1,013 \cdot 10^{5} \times 5,0 \cdot 10^{-3}}{8,3 \times 298} = \frac{506,5}{2473,4} \approx 0,205 mol.$

La réaction (question 41) étant totale (question 42) et l'hydroxyde de sodium en excès, le réactif
limitant est l'aluminium, dans le rapport stœchiométrique $n(A\ell) = \frac{2}{3} n(H_{2})$ :

$n(A\ell) = \frac{2}{3} \times 0,205 \approx 0,137 mol.$

D'où la masse nécessaire :

$m = n(A\ell) \times M_{A\ell} = 0,137 \times 27 \approx 3,7 g$

$\square$

**Commentaire du correcteur.** Le caractère total de la réaction (question 42) est ce qui autorise
à raisonner directement en stœchiométrie plutôt qu'à composer avec une constante d'équilibre finie;
un candidat qui aurait sauté la question 42 doit tout de même le justifier ici (« NaOH en excès »
suffit déjà à l'énoncé pour l'affirmer).
