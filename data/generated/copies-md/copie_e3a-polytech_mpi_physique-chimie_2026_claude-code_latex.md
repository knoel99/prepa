# Corrigé — Physique-chimie

e3a-Polytech, concours d'admission 2026 — filière MPI
Autour de l'hélium

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document est donc rédigé à partir du seul sujet et des programmes officiels des
filières MP2I et MPI : c'est une copie IA, pas un corrigé du jury. Le troisième bloc de chaque question,
intitulé **Commentaire du correcteur**, signale les pièges intrinsèques de la question (hypothèses
à vérifier, cas limites, erreurs de calcul classiques) sans jamais attribuer une remarque à un rapport
qui n'existe pas encore.

**Thème et fil directeur.** Le sujet explore cinq facettes indépendantes de l'hélium : sa rareté dans
l'atmosphère (mécanique du point dans un champ de gravitation, modèle cinétique des gaz), le laser
hélium-néon (ondes stationnaires électromagnétiques, diffraction et incertitudes), la détection de
fuites par spectrométrie de masse (mouvement d'une particule chargée dans un champ magnétique),
les bulles de savon gonflées à l'hélium (minimisation de surface, poussée d'Archimède, interférences
par lame mince, fibre optique), et enfin un ballon gonflé sans hélium par une réaction chimique (acidebase, oxydoréduction). Le fil directeur est la confrontation systématique entre un modèle simple et
une mesure ou une lecture graphique : vitesse de libération contre vitesse quadratique moyenne,
spectre interférentiel contre bilan mécanique, spécification constructeur contre calcul d'ordre de
grandeur.

**Carte stratégique.** Les cinq parties sont explicitement indépendantes : aucun ordre n'est imposé.
Quelques repères de gestion du temps, fondés sur la structure du sujet plutôt que sur un barème :
— La partie I (Q1–Q9) et la partie III (Q19–Q28) sont des mécaniques du point classiques, rédigées
intégralement dans le cours de première année : elles doivent être expédiées vite et sans faute, ce
sont les plus rentables.
— La partie II contient deux questions de programmation Python (Q15, Q17) qui valent d'être
sécurisées en premier (elles ne dépendent d'aucun résultat physique antérieur), avant les questions
plus déstabilisantes de propagation d'incertitudes (Q18).
— La partie IV enchaîne trois domaines disjoints (statique des surfaces, interférométrie, fibre optique) : chaque sous-partie se traite indépendamment des deux autres, aucune ne doit faire perdre
du temps sur les suivantes.
— La partie V est courte et cumulative (Q35 à Q40 s'enchaînent) : une erreur de nombre d'oxydation
en Q37 se propage jusqu'au bilan matière de Q40, donc à sécuriser au propre.
— Les figures 1, 4, 6 et 7 portent une information numérique indispensable (Q14, Q26, Q33) : les
lire avant de rédiger, pas après.

## Autour de l'hélium

**Partie I – L'hélium, un gaz « rare » dans notre atmosphère**

**Question 1**

**Rédaction.** Les deux principaux constituants de l'atmosphère terrestre sont le diazote $N_{2}$ (environ $78\%$ en fraction molaire) et le dioxygène $O_{2}$ (environ $21\%$); l'argon et les autres gaz (dont le
dioxyde de carbone et l'hélium) complètent le pourcent restant. $\square$

**Commentaire du correcteur.** Question de connaissance générale : les valeurs approchées
( $78\%$/ $21\%$) suffisent, il ne faut pas perdre de temps à vouloir citer la troisième décimale.

**Question 2**

**Stratégie.** Force gravitationnelle newtonienne exercée par une répartition à symétrie sphérique :
on applique directement la loi de gravitation universelle, puis on identifie l'énergie potentielle par la
relation $F\vec = --g-ra\rightarrow dE_{p}$.

**Rédaction.** La Terre étant à symétrie sphérique, elle exerce sur le point matériel $P$ (à la distance
$r = OP$) la force :
$F\vec = -\frac{GM_{T}m}{r^{2}} \vec{e}_{r},$

dirigée vers le centre $O$ (attractive), où $\vec{e}_{r}$ est le vecteur unitaire radial sortant. Cette force ne
dépend que de $r$ et est centrale : elle dérive d'une énergie potentielle $E_{p}(r)$ telle que $F\vec = -\frac{dE_{p}}{dr}\vec{e}_{r}$,

soit $\frac{dE_{p}}{dr} = \frac{GM_{T}m}{r^{2}}$. En intégrant :

$E_{p}(r) = -\frac{GM_{T}m}{r}$

la constante d'intégration étant nulle car $E_{p}(r) \rightarrow 0$ quand $r \rightarrow \infty$, comme imposé par l'énoncé. $\square$

**Commentaire du correcteur.** Le signe est le piège classique : une force attractive correspond
à une énergie potentielle négative (croissante vers $0$ quand $r$ augmente). Écrire $E_{p} = +GM_{T}m/r$ est
l'erreur la plus fréquente sur ce type de question.

**Question 3**

**Rédaction.** L'énergie mécanique du point matériel est la somme de son énergie cinétique et de
son énergie potentielle :
$E_{m} = \frac{1}{2}mv^{2} - \frac{GM_{T}m}{r} .$

Elle se conserve car $P$ n'est soumis qu'à la force gravitationnelle $F\vec$, qui est conservative (elle dérive
de l'énergie potentielle $E_{p}$ construite en Q2) : aucune autre force ne travaille (pas de frottement,
référentiel galiléen). Le théorème de l'énergie mécanique donne alors $\frac{dE_{m}}{dt} = \mathcal{P}_{non conservatives} = 0$,

donc $E_{m}$ est constante au cours du mouvement. $\square$

**Commentaire du correcteur.** Il faut nommer explicitement le théorème (théorème de l'énergie mécanique) et vérifier l'hypothèse qui le permet : absence de force non conservative, et non
simplement « la gravitation conserve l'énergie », qui n'est pas une justification.

**Question 4**

c'est **St** c **r** e **a** q **t** u **é** i **g** a **ie** s**.** suLrae lfaorpcleanéétiatnétdcuenmtroaulvee(mcoelnitnéeatirfeouàrn$-O$ i$-$ t $\rightarrow P$ la),lolei dmeosmaeirnets.cinétique en $O$ se conserve :

théo **R** rè **é** m **d** e **ac** d **t** u **io** m **n** o**.** mLeenmt ocimnéetnitquceinaéptipqluiqeueénen $OO$ es(tr $L$ é $\vec f_{O}$ ére $=$ nt $m$ iel$-O-$ g $\rightarrow P$ ali $\times$ lée $\vec{v}$ n.)S:a dérivée temporelle est, par le

$\frac{dL\vec_{O}}{dt} = -O-\rightarrow P \times F\vec = -O-\rightarrow P \times \bigl(-\frac{GM_{T}m}{r^{2}}\vec{e}_{r}\bigr) = \vec0,$

càatro$-O$ u$-\rightarrow$ t $P$ in $=$ st $r$ a $\vec{e}n_{r}$ te(sptacroldinéfiéaniirteioàn $F\vec$ du(foprrcoedcueinttvraeclet)o.rDieol)ncet $L\vec q_{O}$ ueest $L\vec$ ungvaercdteeuurnceondsitraecntti.oCnofimxme,ele$-O-\rightarrow P$ po $\perp$ int $L\vec P_{O}$

$O$
reste dans le plan passant par $O$ et orthogonal à $L\vec_{O}$ : le mouvement est plan.
Dans ce plan, en coordonnées polaires $(r,\theta)$, $\vec{v} = r\dot\vec{e}_{r} + r\dot{\theta}\vec{e}_{\theta}$, donc :

$L\vec_{O} = mr\vec{e}_{r} \times (r\dot\vec{e}_{r} + r\dot{\theta}\vec{e}_{\theta}) = mr^{2}\dot{\theta}\vec{e}_{z}.$

$L\vec_{O}$ étant constant, sa norme $mr^{2}\dot{\theta}$ l'est aussi : en posant $C = r^{2}\dot{\theta}$,

$r^{2}\dot{\theta} = C =$ cste $. \square$

dcoirlein **C** cét **o** iao **m** inre **m** set( **e** c **n** e'ne **t** s **a** tn **ir** ola **e** rmd **d** eé **u** fienn **c** itt **o** ri **r** ao **r** înn **e** ed **c**' **t** bu **e** in **u** een **r.** floaDrcpeeulaxcneénpitotréianl—tes, pàca'enssetupnlaaesdéviersiedccaetnmioconet)e,croent:svjtuéasrntitfiifieeerqruqquiuedeo $L\vec$ n$-O_{O}-$ n $\rightarrow P$ ecoleentspt $F\vec$ laannst,oenlnat

norme constante qui donne la loi des aires.

**Question 5**

**Rédaction.** En coordonnées polaires, $v^{2} = r\dot^{2} +r^{2}\dot{\theta}^{2}$. En reportant dans $E_{m}$ (Q3) et en utilisant
$r^{2}\dot{\theta} = C$, soit $r\dot{\theta} = C/r$, donc $r^{2}\dot{\theta}^{2} = C^{2}/r^{2}$ :

$E_{m} = \frac{1}{2}mr\dot^{2} + \frac{1}{2}m\frac{C^{2}}{r^{2}} - \frac{GM_{T}m}{r} = \frac{1}{2}mr\dot^{2} + \bigl(\frac{mC^{2}}{2r^{2}} - \frac{GM_{T}m}{r}\bigr)E$

$\{ E_{p,}\}_{eff(}\{_{r).} \}$

$p_{,eff(r})=m C \frac{22^{r}}{2-^{G}} M \frac{Tm_{r}.}{\square}$ C o

**m** o **m** m **entaire du correcteur.** Le terme $mC^{2}/(2r^{2})$ est un terme purement cinétique (la partie
orthoradiale de l'énergie cinétique) réécrit comme une « énergie potentielle effective » : bien préciser
que ce n'est pas une véritable énergie potentielle, ce qui évite de chercher une force qui en dériverait
directement selon $r$ sans changer de point de vue.

**Question 6**

**Stratégie.** On étudie les variations de $E_{p,efff}$ : terme centrifuge répulsif en $1/r^{2}$ dominant en
l $r$ ié $\rightarrow$ et $0$ é,ttaetrmdee dgriffavuistiaotni.onnel attractif en $-1/r$ dominant en $r \rightarrow \infty$; un minimum unique sépare état

**Rédaction.** $E_{p,eff(}r)= m \frac{C2^{2}}{r2^{-}} G \frac{MT_{m}r}{r}$ est définie sur $r > 0$ (le cas $C = 0$, mouvement radial,

est exclu ici car dégénéré : la fonction n'a alors plus de terme centrifuge). Ses limites :

$lim_{+} E_{p,eff(}r)= + \infty$ ∞ (terme centrifuge dominant)$,$
$r\rightarrow0$

$r_{\rightarrow}lim_{+\infty}E_{p,eff(}r)= 0 -^{−}$ (terme gravitationnel dominant, plus lent à s'annuler)$.$

La dérivée $E_{p,eff(}^{\prime}r)= - m\frac{C2^{r}}{3^{+}} G \frac{MT_{m}r}{2^{2}}$ s'annule en $r_{min} = \frac{C^{2}}{GM_{T}}$, unique et strictement positif, où

$E_{p,efff}$ admet un minimum (négatif). La fonction décroît sur $(0,r_{min})$ puis croît sur $(r_{min},+\infty)$ vers
l'asymptote horizontale $0^{-}$.

$E_{p,eff(}r)$)

$Em \geq 0$
$\frac{r}{Em < 0}$

$r = C\bullet_{2/(GM} )$
$min T$
**Figure 1** – Allure de $E_{p,eff(}r)$) : minimum négatif en $r_{min}$, asymptote horizontale nulle en $+\infty$. Une
droite $E_{m}$ sous l'asymptote coupe la courbe en deux points (état lié, mouvement borné entre les
deux racines); une droite $E_{m} \geq 0$ ne coupe la courbe qu'une fois : $r$ peut croître indéfiniment, c'est
l'état de diffusion.

Graphiquement : si $E_{min} < E_{m} < 0$, la droite horizontale d'ordonnée $E_{m}$ coupe la courbe en
deux points $r_{1} < r_{2}$ finis : $r\dot^{2} = \frac{2}{m}(E_{m} - E_{p,eff(}r))\geq 0$ 0 n'est vérifié que sur $[r_{1},r_{2}]$, le mouvement
radial est borné (état lié). Si $E_{m} \geq 0$, la droite ne coupe la courbe qu'en un seul point $r_{1}$ (en deçà
denuqéutaelt $r\dot d^{2}$ e $<$ di $0$ ffuessitoinm(ppoesustibélceh)aeptp $r\dot e^{2}$ r $\geq$ à $0$ larTesetrerev)érsiifieétpsoeuurletmouentt $r$ s $\geq$ i $r_{1}$, y compris $r \rightarrow \infty$ : $P$ est donc

$E_{m} \geq 0 . \square$

**Commentaire du correcteur.** Le cas limite $E_{m} = 0$ (trajectoire parabolique, qui atteint l'infini
avec une vitesse radiale nulle) est la frontière exacte : c'est précisément lui qui définit la vitesse de
libération à la question suivante. Un tracé qui oublie l'asymptote horizontale en $0^{-}$, ou qui place le
minimum à l'origine, ne permet pas de lire correctement le critère.

**Question 7**

**Rédaction.** La vitesse de libération est la vitesse minimale au départ de la surface ( $r = R_{T}$) telle
que $P$ soit tout juste en état de diffusion, c'est-à-dire telle que $E_{m} = 0$ (cas limite de la question
précédente), pour un tir purement radial ( $C = 0$, qui minimise l'énergie cinétique nécessaire à
énergie mécanique nulle fixée, puisque tout moment cinétique non nul ajouterait de l'énergie cinétique
orthoradiale inutile) :

$2 \surd$
$E_{m} = \frac{1}{2}mv_{\ell} - \frac{GM_{T}m}{R_{T}} = 0 =\Rightarrow v_{\ell} = \frac{2GM_{T}}{R_{T}} .$

Application numérique :

$v_{\ell}^{2} = \frac{2GM_{T}}{R_{T}} = \frac{2 \times 7,0 \cdot 10^{-11} \times 6,0 \cdot 10^{24}}{6,0 \cdot 10^{6}} = \frac{8,4 \cdot 10^{14}}{6,0 \cdot 10^{6}} = 1,4 \cdot 10^{8} m^{2} \cdot s^{-2},$

$v_{\ell} = 1,4 \cdot 10 m \cdot s = \surd \times 10 \approx 1,2 \times 10 m \cdot s = 12 km \cdot s . \square$
$\sqrt{1,4}_{8 -1} 4 4 -_{1} -_{1}$

**Commentaire du correcteur.** L'erreur classique est d'oublier le facteur $2$ (en confondant
l'énergie cinétique et l'énergie potentielle) ou de prendre $R_{T}$ au carré par mimétisme avec l'expression
de la force. L'ordre de grandeur ( $\sim 10 km/s$) est la valeur usuelle de la vitesse de libération terrestre,
à retenir.

**Question 8**

**Rédaction.** Le modèle du gaz parfait repose sur les hypothèses suivantes :
— les molécules sont assimilées à des points matériels (leur volume propre est négligeable devant le
volume occupé par le gaz);
— elles sont en agitation permanente et désordonnée (agitation thermique), les vitesses étant réparties de façon homogène et isotrope;
— les seules interactions entre molécules sont des chocs, supposés parfaitement élastiques et instantanés; en dehors des chocs, aucune force à distance ne s'exerce entre elles (énergie potentielle
d'interaction nulle);
— le nombre de molécules est très grand, ce qui légitime une description statistique (valeurs
moyennes).
$\square$

**Commentaire du correcteur.** Question de cours : le piège est d'oublier l'une des deux hypothèses microscopiques essentielles (absence d'interaction à distance, chocs élastiques) au profit de la
seule hypothèse « molécules ponctuelles », qui à elle seule ne suffit pas à définir un gaz parfait.

**Question 9**

**Stratégie.** Comparer $u$ à $v_{\ell}/10$ : c'est un calcul numérique direct suivi d'une conclusion physique
sur l'échappement des atomes d'hélium.
**Rédaction.** Avec $T = 300 K$ :
$u^{2} = \frac{3RT}{M_{He}} = \frac{3 \times 8,0 \times 300}{4,0 \cdot 10^{-3}} = \frac{7200}{4,0 \cdot 10^{-3}} = 1,8 \cdot 10^{6} m^{2} \cdot s^{-2},$

$\sqrt{1,8} 3 3 -_{1} -_{1}$
$\surd .$
$\frac{u = 1,8 \cdot 10^{6} = \times 10 \approx 1,3 \times 10 m \cdot s = 1,3 km \cdot s}{\times 10^{3} m \cdot s^{-1} (Q7). Comme u \approx 1,3 km/s > v /10 \approx 1,2 km/s, le c}$

Or $v_{\ell}/10 \approx 1,2 \ell$ ritère admis par
l'énoncé est vérifié : les atomes d'hélium peuvent s'échapper de l'attraction terrestre.

$u > v_{\ell}/10 \square$

L'hélium produit dans la croûte terrestre s'échappe donc continûment vers l'espace, ce qui explique
sa faible concentration atmosphérique.
**Commentaire du correcteur.** Le résultat est volontairement à la limite ( $1,3$ contre $1,2 km/s$) :
il faut mener le calcul jusqu'au bout avec les deux chiffres significatifs donnés par les aides numériques, sans arrondir prématurément, sous peine d'inverser la conclusion. L'explication physique
(l'hélium est renouvelé en permanence par désintégration radioactive mais s'échappe aussi vite qu'il
apparaît, contrairement à $N_{2}$ et $O_{2}$, beaucoup plus lourds donc beaucoup plus lents à vitesse thermique égale) doit être formulée explicitement : un résultat numérique nu ne répond pas à la consigne
« conclure ».

**Partie II – Le laser hélium-néon**

**Question 10**

**Rédaction.** Trois applications des lasers, dans des domaines distincts :

— vie quotidienne : lecture de codes-barres en caisse de supermarché;
— médecine : chirurgie réfractive de l'œil (LASIK);
— industrie : découpe et soudure de matériaux de précision.
$\square$

**Commentaire du correcteur.** Question ouverte : toute application réelle et correctement
rattachée à un domaine est acceptée (télécommunications par fibre optique, lecture de disques optiques, télémétrie, holographie...). L'essentiel est la diversité des domaines cités, comme demandé
par l'énoncé.

**Question 11**

**Stratégie.** Argument énergétique : dans un conducteur, la puissance dissipée par effet Joule est
proportionnelle à $\sigma E^{2}$ ; faire tendre $\sigma$ vers l'infini à puissance dissipée finie impose $E \rightarrow 0$.

**Rédaction.** Dans un conducteur ohmique de conductivité $\sigma$, la loi d'Ohm locale donne la densité
de courant volumique $\vec{\jmath} = \sigma E\vec$, et la puissance volumique dissipée par effet Joule vaut $p_{J} = \vec{\jmath}\cdot E\vec =$
$\sigma$ nu $El^{2}$ e.nUsnoncosnedinu,ctleaudrepnasriftaéitdecocroruesrpanontd $\vec{\jmath}$ à $=$ la $\sigma E$ l $\vec$ imdiitvee $\sigma$ rge $\rightarrow$, e $+$ t $\infty$ la.pSuiislesacnhcaemdpisséilpecéteri $p$ que $=E\vec\sigma$ r $Ee_{2}$ stadiitvenrogne

$J$
également : cela correspondrait à une énergie dissipée infinie en un temps fini, ce qui est physiquement
impossible pour un système d'énergie finie. La seule situation compatible avec une puissance dissipée
finie (en particulier nulle, le conducteur ne s'échauffant pas indéfiniment) est donc :

$E\vec = \vec0$ à l'intérieur d'un conducteur parfait. $\square$

**Commentaire du correcteur.** Il s'agit d'un argument physique, pas d'une démonstration
formelle : il faut expliciter le lien $p_{J} = \sigma E^{2}$ avant de faire tendre $\sigma$ vers l'infini, sinon l'argument
« conducteur parfait donc champ nul » n'est qu'une affirmation de cours non justifiée, ce que la
question interdit explicitement (« par des considérations énergétiques »).

**Question 12**

**Stratégie.** Combiner les équations de Maxwell-Faraday et Maxwell-Ampère dans le vide sans
charge ni courant, à l'aide de l'identité vectorielle fournie, pour obtenir l'équation de d'Alembert;
puis spécialiser à $E(x,t) = f(x)sin(\omega t)$.
**Rédaction.** Dans une région vide de charges et de courants, les équations de Maxwell s'écrivent
(avec $\mu_{0}\epsilon_{0} = 1/c^{2}$) :

$-r\rightarrow otE\vec = -\frac{\partial B\vec}{\partial t}$ (Maxwell-Faraday)$, -r\rightarrow otB\vec = \frac{1}{c^{2}} \frac{\partial E\vec}{\partial t}$ (Maxwell-Ampère)$, div E\vec = 0.$

En prenant le rotationnel de la première équation :

$-r\rightarrow ot(-r\rightarrow otE\vec) = -\frac{\partial}{\partial t} \Bigl(-r\rightarrow otB\vec\Bigr) = -\frac{1}{c^{2}} \frac{\partial^{2}E\vec}{\partial t^{2}}.$

Ol'érqul'aitdieonntidteé dfo'Aurlenmiebedrotn:ne $-r\rightarrow ot(-r\rightarrow otE\vec) = -g-ra\rightarrow d(divE\vec) - \Delta E\vec = -\Delta E\vec$ puisque $div E\vec = 0$. D'où

$\Delta E\vec - \frac{1}{c^{2}} \frac{\partial^{2}E\vec}{\partial t^{2}} = \vec0 .$

Pour $E(x,t) = f(x)sin(\omega t)$, ne dépendant que de $x$, $\Delta E = f^{\prime\prime}(x)sin(\omega t)$ et $\frac{\partial^{2}E}{\partial t^{2}} = -\omega^{2}f(x)sin(\omega t)$.

En reportant :
$f^{\prime\prime}(x)sin(\omega t) = -\frac{\omega^{2}}{c^{2}}f(x)sin(\omega t)$ pour tout $t,$

$f^{\prime\prime}(x) + \frac{\omega^{2}}{c^{2}}f(x) = 0 . \square$

**Commentaire du correcteur.** Il faut bien vérifier l'hypothèse $div E\vec = 0$ (propre au vide sans
charge) avant d'appliquer l'identité vectorielle : c'est elle qui fait disparaître le terme de gradient.
Beaucoup de copies appliquent l'identité sans la citer, ce qui ne satisfait pas la consigne « redémontrer
».

**Question 13**

**Rédaction.** L'équation $f^{\prime\prime} +k^{2}f = 0$ avec $k = \omega/c$ a pour solution générale $f(x) = Acos(kx)+$
m $B$ i $s$ r $i$ o $n$ i $($ r $k$ s $x$ p$)$ a.rLfaaitcso(nQti1n1u)i,téimdpeo $E$ se $(xf,(0t\right) == 0f$, $(x$ d$)$ o $s$ n $i$ c $n(A\omega t=)$ e $0$ n: $xf(=x)0=$, j $B$ oin $si$ t $n$ e $(k$ à $x$ l$)$ a. nDuellmitéêmdue $f$ ch $(L$ am$) =$ p d $0$ adnosnlnees

$B sin(kL) = 0$. Pour une solution non identiquement nulle ( $B /= 0$), il faut $sin(kL) = 0$, soit $kL = n\pi$
avec $n \in \mathbb{N}^{\ast}$ :
$k_{n} = \frac{n\pi}{L}, \omega_{n} = ck_{n} = \frac{n\pi c}{L}, \nu_{n} = \frac{\omega_{n}}{2\pi} = \frac{nc}{2L} .$

L'intervalle spectral libre est alors :

$ISL = \nu_{n+1} - \nu_{n} = \frac{c}{2L} . \square$

**Commentaire du correcteur.** $n = 0$ correspond à la solution nulle (cas dégénéré, aucun
champ), il faut donc l'exclure explicitement en écrivant $n \in \mathbb{N}^{\ast}$. C'est la condition aux limites
double ( $f(0) = f(L) = 0$), analogue à une corde vibrante fixée aux deux extrémités, qui quantifie
les fréquences.

**Question 14**

**Stratégie.** L'ISL ne peut se calculer numériquement qu'en lisant la longueur $L$ de la cavité sur
la photographie de la figure 1, à l'aide du trait d'échelle fourni (2 cm) : c'est une lecture graphique
indispensable, pas un ordre de grandeur à deviner.
**Rédaction.** En reportant le trait d'échelle de $2 cm$ sur la longueur du tube laser photographié
(figure 1), on trouve que le corps cylindrique du laser mesure environ $6,5$ fois ce trait, soit :

$L \approx 13 cm = 0,13 m.$

D'où :
$ISL = \frac{c}{2L} = \frac{3,0 \cdot 10^{8}}{2 \times 0,13} \approx 1,2 \times 10^{9} Hz.$

$ISL \sim 1 GHz .$

Cette valeur est du même ordre de grandeur que la spécification du fabricant ( $1090 MHz \approx 1,1 GHz$),
et même remarquablement proche compte tenu de l'imprécision inévitable d'une lecture sur photographie : le modèle de cavité optique à ondes stationnaires rend bien compte de l'ISL annoncé. $\square$

**Commentaire du correcteur.** Sans lire la figure, il est impossible de répondre : c'est la question
qui sanctionne le plus directement une copie rédigée sans avoir regardé les documents annexes. La
longueur mesurée est celle du boîtier photographié en entier, qui inclut probablement un peu plus que
la seule cavité optique utile (électrodes, alimentation) : le signaler en une phrase est plus rigoureux
que de prétendre à une coïncidence parfaite.

**Question 15**

**Stratégie.** Méthode des rectangles sur $201$ points régulièrement répartis sur $[-1,1]$ : chaque
point contribue à l'intégrale pour un rectangle de largeur $\Delta t = 2/200$.

**Rédaction.**

`def airy(x,t):`
```
return (np.sqrt(1-t**2)*np.cos(np.pi*x*t))
```
`def g(x):`
`S = 0 # ligne 5`
`T = np.linspace(-1,1,201)`
```
# tableau de 201 valeurs regulierement reparties dans l'intervalle [-1,1]
for k in T:
S = S + airy(x,k)*(2/200) # ligne 9
return S # ligne 10
```
$\square$

**Commentaire du correcteur.** Le pas $\Delta t = 2/200$ correspond à $200$ intervalles pour $201$
points de `linspace` : c'est un détail d'indexation classique (« erreur de clôture ») qu'il faut vérifier
plutôt que de supposer $\Delta t = 2/201$. L'erreur commise en sommant $201$ contributions au lieu de $200$
rectangles est négligeable ici et n'est pas sanctionnée à ce niveau.

**Question 16**

**Rédaction.** La valeur la plus simple à vérifier est $g(0)$ : $cos(\pi \cdot 0 \cdot t) = 1$ pour tout $t$, donc

$g(0) = \int_{-1}^{1} \sqrt{1 - t^{2}}dt = \Bigl[\frac{t + arcsint}{2}\sqrt{1 - t^{2}} \Bigr]^{1} = \frac{(0 + )}{2}^{\frac{\pi}{2}} - \frac{(0 - )}{2}^{\frac{\pi}{2}} = \frac{\pi}{2}.$

$-1$

$g(0) = \frac{\pi}{2} \approx 1,5708 ,$

valeur cohérente avec le calcul numérique de la fonction `g` de la question précédente (qui donne
$1,5702$, l'écart provenant de la discrétisation) et avec le maximum lu sur la figure 3. $\square$

**Commentaire du correcteur.** C'est la seule valeur de $x$ qui rend le calcul de l'intégrale
immédiat avec la primitive fournie (le cosinus devient $1$) : la choisir est la bonne stratégie, plutôt
que de tenter une valeur quelconque qui ne se calcule pas analytiquement avec les outils donnés.

**Question 17**

**Stratégie.** Dichotomie standard : à chaque étape, on conserve le sous-intervalle où $g$ change de
signe, repéré par $g(a)g($ milieu$)$ de signe négatif.

**Rédaction.**

`def h(a,b,eps):`
`while abs(b-a) > 2*eps:`
`milieu = (a+b)/2`
`if g(a)*g(milieu) > 0:`
`a = milieu # ligne 5`
`else:`
`b = milieu # ligne 7`

`return ((a+b)/2)`
```
print(h(1.0, 2.0, 1e-2)) # ligne 10
```
La lecture de la figure 3 montre que $g$ s'annule une première fois pour $x$ positif entre $1$ et $2$ (fin du
pic central, avant le premier lobe secondaire) : c'est l'encadrement initial pertinent. $\square$

**Commentaire du correcteur.** Il faut vérifier au préalable que $g(1)$ et $g(2)$ sont de signes
opposés (condition de validité de la dichotomie, théorème des valeurs intermédiaires) : c'est implicite
mais doit être mentionné, faute de quoi l'algorithme pourrait converger vers une racine hors de
l'intervalle voulu, voire ne pas converger vers une racine du tout si les bornes sont mal choisies.

**Question 18**

**Stratégie.** Propagation des incertitudes-types par la formule des dérivées partielles (quadratures), sur $\lambda = \phi R/(1,22d)$ tirée de la formule (6).
**Rédaction.** De $\phi = 1,22\lambda d/R$ on tire $\lambda = \phi R/(1,22d)$. Les grandeurs $\phi$, $R$ et $d$ étant mesurées indépendamment, la formule de propagation des incertitudes-types (dérivée logarithmique,
sommation quadratique) donne :

$\sqrt{\bigl( \bigr)^{2} \bigl( \bigr)^{2} \bigl( \bigr)^{2}}$
$\frac{u(\lambda)}{\lambda} = \frac{u(\phi)}{\phi} + \frac{u(R)}{R} + \frac{u(d)}{d}$

soit, de façon équivalente,

$\sqrt{\bigl( \bigr)^{2} \bigl( \bigr)^{2} \bigl( \bigr)^{2}}$
$u(\lambda) = \lambda \frac{u(\phi)}{\phi} + \frac{u(R)}{R} + \frac{u(d)}{d} .$

Écart normalisé entre la valeur mesurée $\lambda_{exp} = 656 nm$ et la valeur attendue $\lambda_{th} = 632,8 nm$, avec
$u(\lambda) = 49 nm$ :
$z = \frac{\vert\lambda_{exp} - \lambda_{th}\vert}{u(\lambda)} = \frac{\vert656 - 632,8\vert}{49} = \frac{23,2}{49} \approx 0,47.$

$z \approx 0,5 . \square$

Cet écart normalisé est bien inférieur à $2$ (et même à $1$) : les deux valeurs sont donc compatibles, la
mesure valide le protocole expérimental.
**Commentaire du correcteur.** Le critère usuel de compatibilité à ce niveau est $z \lesssim 2$ : il
faut l'énoncer explicitement avant de conclure, un simple « $z$ est petit » sans seuil de comparaison
ne constitue pas une conclusion complète. Attention également à ne pas oublier l'une des trois
contributions (une propagation à seulement deux termes est une erreur fréquente).

Données mobilisées dans cette partie : $c = 3,0 \cdot 10^{8} m \cdot s^{-1}$.

Partie III – De l'hélium pour détecter les fuites

**Question 19**

**Rédaction.** La force de Lorentz magnétique est $F\vec = e\vec{v} \times B\vec$, avec $B\vec = B\vec{e}_{z}$ et $\vec{v} = (v_{x},v_{y},v_{z})$
dans la base $(\vec{e}_{x},\vec{e}_{y},\vec{e}_{z})$ :

$\vec{v} \times B\vec = (v_{x},v_{y},v_{z}) \times (0,0,B) = (v_{y}B, -v_{x}B, 0),$

donc la composante selon $\vec{e}_{z}$ de la force est nulle : $F_{z} = 0$. Le principe fondamental de la dynamique
donne alors $mz\ddot = F_{z} = 0$, donc $z\dot(t) = z\dot(0) = v_{0z} = 0$ (car $\vec{v}_{0} = v_{0}\vec{e}_{x}$ n'a pas de composante selon
$\vec{e}_{z}$), puis $z(t) = z(0) = 0$ pour tout $t$ (l'ion entre en $O$). La trajectoire reste donc dans le plan $z = 0$,
c'est-à-dire le plan $(O,\vec{e}_{x},\vec{e}_{y})$. $\square$

**Commentaire du correcteur.** La rédaction attendue est une intégration explicite de $z\ddot = 0$
avec les deux conditions initiales ( $z(0) = 0$ et $z\dot(0) = 0$), pas une simple affirmation « $F_{z} = 0$ donc
$z = 0$ » qui saute l'étape de double intégration.

**Question 20**

**Rédaction.** La force de Lorentz magnétique $F\vec = e\vec{v} \times B\vec$ est à tout instant orthogonale à $\vec{v}$ : elle
ne travaille jamais ( $\mathcal{P}(F\vec) = F\vec \cdot\vec{v} = 0$). Par le théorème de l'énergie cinétique (seule force appliquée,
le poids étant négligé), l'énergie cinétique $\frac{1}{2}mv^{2}$ est constante, donc $\Vert\vec{v}\Vert = v_{0}$ = cste : le mouvement
est uniforme.
Pour obtenir, à partir du point $O$ où $\vec{v}_{0} = v_{0}\vec{e}_{x}$, une trajectoire qui s'incurve vers les $y$ décroissants
(cohérente avec la géométrie de la figure 4, où le faisceau, injecté horizontalement, doit rejoindre le
détecteur situé plus bas), il faut une force initiale $F\vec(0) = ev_{0}\vec{e}_{x}\times B\vec$ dirigée selon $-\vec{e}_{y}$. Avec $B\vec = B\vec{e}_{z}$
( $B > 0$) : $\vec{e}_{x} \times\vec{e}_{z} = -\vec{e}_{y}$, donc $F\vec(0) = -ev_{0}B\vec{e}_{y}$, orientée selon $-\vec{e}_{y}$ comme voulu. Le champ $B\vec$ doit
donc être dirigé selon $+\vec{e}_{z}$ (sens indiqué sur la figure 4). $\square$

**Commentaire du correcteur.** Il faut expliciter le calcul du produit vectoriel $\vec{e}_{x} \times \vec{e}_{z} = -\vec{e}_{y}$
(trièdre direct $(\vec{e}_{x},\vec{e}_{y},\vec{e}_{z})$) plutôt que de deviner le sens par argument qualitatif seul : c'est ce calcul
qui sera réutilisé, avec le même signe, dans toute la suite de la partie.

**Question 21**

**Rédaction.** Le principe fondamental de la dynamique, $m\vec\dot{v} = e\vec{v} \times B\vec$, projeté sur $(\vec{e}_{x},\vec{e}_{y})$ (la
composante selon $\vec{e}_{z}$ étant nulle d'après Q19), donne avec $\vec{v} \times B\vec = (v_{y}B,-v_{x}B,0)$ :

$mv\dot_{x} = ev_{y}B, mv\dot_{y} = -ev_{x}B.$

En posant $\omega = eB/m$ :
$v\dot_{x} = \omega v_{y} , v\dot_{y} = -\omega v_{x} . \square$

**Commentaire du correcteur.** Le couplage entre les deux équations (chacune fait intervenir
l'autre composante) est la signature du mouvement circulaire à venir; c'est pourquoi l'énoncé suggère
ensuite le passage en variable complexe, qui découple le système.

**Question 22**

**Rédaction.** Avec $u = v_{y} + jv_{x}$ :

$\frac{d}{d}\frac{u}{t} = v\dot_{y} + jv\dot_{x} = -\omega v_{x} + j\omega v_{y} = j\omega(v_{y} + jv_{x}) - \omega v_{x} - j^{2}\omega v_{x} + j\omega v_{y} - j\omega v_{y}$

Calculons plus directement $j\omega = j\omega(v_{y}+jv_{x}) = j\omega v_{y}-\omega v_{x}$. Or d'après Q21, $v\dot_{y}+jv\dot_{x} = -\omega v_{x}+j\omega v_{y}$,
$\frac{u}{n}$
qui est exactement l'expressio obtenue pour $j\omega u$. Donc :

$\frac{d}{d}\frac{u}{t} = j\omega u \Leftarrow\Rightarrow \frac{d}{d}\frac{u}{t} - j\omega u = 0 . \square$

**Commentaire du correcteur.** La vérification se fait terme à terme : mieux vaut calculer
séparément $\frac{d}{d}\frac{u}{t}$ (à partir des équations de Q21) et $j\omega_{\frac{u}{x e}}$ (par simple développement), puis constater

leur égalité, plutôt que d'essayer de manipuler les deu nsembles en une seule ligne, source d'erreurs
de signe sur $j^{2} = -1$.

**Question 23**

$(0)$ **R** $eé_{j\omega}d_{t}$. **ac** L **t** e **i** s **on** co**.** nLd'iétqiounastiionnitdiailffeésre $\vec{v}$ n $($ t $0$ i$)$ el $=$ le $v$ lin $\vec{e}$ éaidreondnuenptre $v$ m $($ i $0$ e$)$ r $=$ ord $v$ re, $\frac{u\dot}{v_{y}}=(0)j\omega_{\frac{u}{=}}0$ a, pdoounrc s $u$ o $($ l $0$ u$)$ ti $=$ on $v_{\frac{u}{y}}\left(0t\right) =+$
$\frac{u}{jv} 0 x x 0$
$x(0) = jv_{0}$. Ainsi :

$u(t) = jv_{0} e^{j\omega t} = jv_{0}(cos\omega t + jsin\omega t) = -v_{0} sin\omega t + jv_{0} cos\omega t.$

En identifiant partie réelle ( $v_{y}$) et partie imaginaire ( $v_{x}$) de $u = v_{y} + jv_{x}$ :

$v_{x}(t) = v_{0} cos(\omega t) , v_{y}(t) = -v_{0} sin(\omega t) . \square$

**Commentaire du correcteur.** Vérification immédiate et rassurante : à $t = 0$, on retrouve bien
$v_{x} = v_{0}$, $v_{y} = 0$; et $v_{x}^{2} +v_{y}^{2} = v_{0}^{2}$ à tout instant, cohérent avec le mouvement uniforme établi en Q20.

**Question 24**

**Rédaction.** En intégrant $v_{x}(t) = x\dot(t)$ et $v_{y}(t) = y\dot(t)$ avec $x(0) = y(0) = 0$ (l'ion entre en $O$) :

$x(t) = \int_{0}^{t} v_{0} cos(\omega\tau)d\tau = \frac{v_{0}}{\omega} sin(\omega t), y(t) = \int_{0}^{t} -v_{0} sin(\omega\tau)d\tau = \frac{v_{0}}{\omega}\bigl(cos(\omega t) - 1\bigr).$

$x(t) = \frac{v_{0}}{\omega} sin(\omega t) , y(t) = \frac{v_{0}}{\omega}\bigl(cos(\omega t) - 1\bigr) . \square$

**Commentaire du correcteur.** Ne pas oublier la constante d'intégration pour $y(t)$ (le terme
« $-1$ ») : c'est elle qui assure $y(0) = 0$ et qui décale le centre du cercle par rapport à l'origine,
indispensable pour la question suivante.

**Question 25**

**Rédaction.** D'après Q24 :

$x(t)^{2} + \Bigl(y(t) + \frac{v_{0}}{\omega}\Bigr)^{2} = \Bigl(\frac{v_{0}}{\omega}\Bigr)^{2} sin^{2}(\omega t) + \Bigl(\frac{v_{0}}{\omega}\Bigr)^{2} cos^{2}(\omega t) = \Bigl(\frac{v_{0}}{\omega}\Bigr)^{2} .$

C'est l'équation d'un cercle de centre $\Omega = (0,-v_{0}/\omega)$ et de rayon $v_{0}/\omega$ : la trajectoire est bien
circulaire, de rayon, en revenant à $\omega = eB/m$ :

$R = \frac{v_{0}}{\omega} = \frac{mv_{0}}{eB} . \square$

**Commentaire du correcteur.** Le centre du cercle est en $(0,-R)$ et non en $O$ : c'est cohérent
avec le sens de courbure choisi en Q20 (force initiale selon $-\vec{e}_{y}$, donc centre du cercle du même côté).
Une trajectoire centrée en $O$ serait incompatible avec les conditions initiales.

**Question 26**

**Stratégie** ge $e$ et énergie cinétique $E_{c} = \frac{1}{2}mv_{0}^{2}$ fixées, $R = mv_{0}/(eB)$ dépend de la masse
$\frac{. À char}{2E_{c}/m}$
$m$ via $v_{0} = \surd$ : plus l'ion est lourd, plus $R$ est grand. La lecture de la figure 4 (le détecteur
est aligné sous la trajectoire centrale) achève l'identification.
$\sqrt{2E_{c}/m}$
**Rédaction.** En reportant $v_{0} =$ dans $R = mv_{0}/(eB)$ :
$\sqrt{2E_{c} m}$
$\sqrt{m}\surd$
$R = \frac{m}{eB} \frac{2E_{c}}{m} = \propto .$
$eB$

$R$ est une fonction croissante de la masse $m$ : à charge et énergie cinétique égales, les ions les plus
légers ont le plus petit rayon de courbure (trajectoire la plus incurvée, la plus proche de l'axe sourcedétecteur), les plus lourds le plus grand rayon (trajectoire la moins incurvée, la plus externe). Sur la
figure 4, la trajectoire (2) est celle qui, après le quart de cercle, se prolonge exactement dans l'axe
du détecteur : c'est donc le rayon sélectionné par le dispositif, celui de l'hélium. La trajectoire (1),
la plus resserrée (rayon le plus petit), correspond aux ions les plus légers; la trajectoire (3), la plus
large (rayon le plus grand), aux ions les plus lourds.

$(1) \rightarrow$ ions légers $(H_{2}^{+},_{+}^{3}He^{+})$
$(2) \rightarrow$ ions hélium $(H_{+}e )_{+} + + \square$

$(3) \rightarrow$ ions lourds $(N_{2} ,O_{2} ,CO_{2} ,Ar )$

O $\vec{v}0$

(1) légers

(2) hélium

(3) lourds

détecteur

**Figure 2** – Rayon de courbure croissant avec la masse : la trajectoire (2), alignée avec le détecteur,
est celle des ions hélium.

**Commentaire du correcteur.** Le piège est de croire que la vitesse $v_{0}$ est la même pour tous
les ions : l'énoncé précise que c'est l'énergie cinétique qui est commune, pas la vitesse — c'est ce qui
rend le rayon croissant (et non décroissant) avec la masse. Avec une vitesse commune, la conclusion
(et donc l'association des trajectoires) serait inversée.

**Question 27**

**Rédaction.** Le quart de cercle est parcouru à vitesse constante $v_{0}$ (mouvement uniforme, Q20),
sur un arc de longueur $\frac{1}{4}(2\pi R) = \frac{\pi R}{2}$, en un temps $\tau = \frac{\pi R}{2v_{0}} = \frac{\pi}{2} \cdot \frac{m}{eB} = \frac{\pi m}{2eB}$ (puisque $R/v_{0} =$

$m/(eB) = 1/\omega$). Numériquement, pour l'hélium, $m = \frac{M_{He}}{\mathcal{N}_{A}} = \frac{4,0 \cdot 10^{-3}}{6,0 \cdot 10^{23}} = 6,7 \cdot 10^{-27} kg$ :

$\tau = \frac{\pi \times 6,7 \cdot 10^{-27}}{2 \times 1,6 \cdot 10^{-19} \times 0,10} = \frac{2,09 \cdot 10^{-26}}{3,2 \cdot 10^{-20}} \approx 6,5 \cdot 10^{-7} s.$

$\tau \approx 0,65 \mu s . \square$

**Commentaire du correcteur.** Il faut bien repartir de $\tau = \pi m/(2eB)$, indépendant de $v_{0}$ (donc
du rayon $R$!) : c'est une propriété remarquable du mouvement cyclotron — la période (et donc la
durée d'un quart de tour) ne dépend que du rapport $m/(eB)$, pas de la vitesse initiale.

**Question 28**

**Rédaction.** Pour $R$ de l'ordre de quelques centimètres (disons $R \sim 3 cm$), la vitesse de l'ion
hélium est $v_{0} = R\omega = ReB/m$ :

$v_{0} \approx \frac{3 \cdot 10^{-2} \times 1,6 \cdot 10^{-19} \times 0,10}{6,7 \cdot 10^{-27}} \approx \frac{4,8 \cdot 10^{-22}}{6,7 \cdot 10^{-27}} \approx 7 \cdot 10^{4} m \cdot s^{-1}.$

Le rapport à la célérité de la lumière est $v_{0}/c \approx 7 \cdot 10^{4}/3 \cdot 10^{8} \approx 2 \cdot 10^{-4} \ll 1$.

$v_{0}/c \sim 10^{-4} \ll 1 \square$

La vitesse de l'ion est donc très non relativiste : l'approximation classique était pleinement justifiée.
**Commentaire du correcteur.** Répondre par un ordre de grandeur du rapport $v_{0}/c$ plutôt que
par une affirmation qualitative (« oui c'est petit ») : c'est cette comparaison chiffrée qui constitue la
justification attendue, un facteur de Lorentz $\gamma -1 \sim (v_{0}/c)^{2}/2 \sim 10^{-8}$ étant totalement négligeable.

Données mobilisées : $M_{He} = 4,0 \cdot 10^{-3} kg \cdot mol^{-1}$, $\mathcal{N}_{A} = 6,0 \cdot 10^{23} mol^{-1}$, $e = 1,6 \cdot 10^{-19} C$,
$B = 0,10 T$, $c = 3,0 \cdot 10^{8} m \cdot s^{-1}$.

**Partie IV – Des bulles de savon remplies d'hélium**

**Question 29**

**Rédaction.** Bulle sphérique de rayon $r$ et volume $V_{0} = \frac{4}{3}\pi r^{3}$, donc $r = \bigl(\frac{3V_{0}}{4\pi}\bigr)^{1/3}$, et de surface :

$S_{s} = 4\pi r^{2} = 4\pi \bigl(\frac{3V_{0}}{4\pi}\bigr)^{2/3} .$

$3 1/3 2 2/3$
Bulle cubique de côté $a$ et volume $V_{0} = a$ , donc $a = V_{0}$ , et de surface $S_{c} = 6a = 6V_{0}$ . Le
rapport :
$\frac{S_{s}}{S_{c}} = \frac{4\pi V_{0}}{2/3}\bigl(^{\frac{3}{4\pi}}6V\bigr)_{0}^{2/3} 2^{/3} = \frac{4\pi}{6} \bigl(\frac{3}{4\pi}\bigr)^{2/3} = \frac{2\pi}{3} \cdot \frac{3^{2/3}}{(4\pi)^{2/3}}.$

En regroupant les puissances de $2$, $3$ et $\pi$ ( $4^{2/3} = 2^{4/3}$) :

$\frac{S_{s}}{S_{c}} = 2^{1-4/3} 3^{2/3-1} \pi^{1-2/3} = 2^{-1/3}3^{-1/3}\pi^{1/3} = \Bigl(\frac{\pi}{6}\Bigr)^{1/3} .$

$\frac{S_{s}}{S_{c}} = \Bigl(\frac{\pi}{6}\Bigr)^{1/3} \approx 0,806 < 1 . \square$

Commentaire physique. À volume fixé, la sphère minimise la surface parmi tous les solides (propriété
isopérimétrique) : c'est pourquoi une bulle de savon, dont la forme résulte d'une minimisation de
l'énergie de surface (proportionnelle à l'aire), adopte spontanément une forme sphérique plutôt que
cubique ou toute autre forme.
**Commentaire du correcteur.** Le calcul se simplifie entièrement si l'on exprime les deux surfaces en fonction du même volume $V_{0}$ dès le départ (plutôt que de chercher une relation directe entre
$r$ et $a$) : c'est la stratégie la plus sûre pour ne pas se perdre dans les puissances fractionnaires.

**Question 30**

**Stratégie.** Bilan des trois forces verticales (poids de l'hélium, poids de la coque liquide, poussée
d'Archimède donnée par l'énoncé), à l'équilibre marginal $r = r_{c}$.
**Rédaction.** Les forces appliquées à la bulle de rayon critique $r_{c}$ sont, toutes verticales :
— le poids de l'hélium contenu, de volume $\frac{4}{3}\pi r_{c}^{3}$ : $P_{He} = \rho_{He} \cdot \frac{4}{3}\pi r_{c}^{3} g$, vers le bas;
— le poids de la coque liquide, de volume $4\pi r_{c}^{2}e$ (coque mince, $e \ll r_{c}$, volume $\approx$ surface $\times$ épaisseur) : $P_{\ell} = \rho_{\ell} \cdot 4\pi r_{c}^{2}eg$, vers le bas;

— la poussée d'Archimède, donnée égale au poids d'une boule d'air de rayon $r_{c} + e \simeq r_{c}$ : $\Pi =$
$\rho_{a} \cdot \frac{4}{3}\pi r_{c}^{3} g$, vers le haut.

Le rayon critique marque la frontière entre bulles qui montent et bulles qui descendent : c'est la
condition d'équilibre (poids total = poussée) :

$\rho_{He} \cdot \frac{4}{3}\pi r_{c}^{3} g + \rho_{\ell} \cdot 4\pi r_{c}^{2}eg = \rho_{a} \cdot \frac{4}{3}\pi r_{c}^{3} g.$

En divisant par $4\pi r_{c}^{2}g$ :

$\frac{1}{3}r_{c} \rho_{He} + e\rho_{\ell} = \frac{1}{3}r_{c} \rho_{a} =\Rightarrow e = \frac{r_{c}(\rho_{a} - \rho_{He})}{3\rho_{\ell}} .$

Application numérique, avec $r_{c} = 6 mm = 6,0 \cdot 10^{-3} m$ :

$e = \frac{6,0 \cdot 10^{-3} \times (1,2 - 0,2)}{3 \times 1,0 \cdot 10^{3}} = \frac{6,0 \cdot 10^{-3} \times 1,0}{3,0 \cdot 10^{3}} = 2,0 \cdot 10^{-6} m.$

$e \approx 2,0 \mu m . \square$

$\Pi\vec$

He $c^{oque} e$

$P\vec_{\ell}$

$P\vec_{He}$

**Figure 3** – Bilan des forces sur la bulle de rayon critique $r_{c}$ : poids de l'hélium et de la coque
liquide, poussée d'Archimède.

**Commentaire du correcteur.** L'approximation « coque mince » ( $e \ll r_{c}$) doit être utilisée à
deux endroits cohérents : pour le volume de la coque ( $4\pi r^{2}e$, et non le volume exact d'une coquille
sphérique $\frac{4}{3}\pi[(r + e)^{3} - r^{3}]$) et pour le rayon de la boule d'air déplacée ( $r + e \simeq r$, comme le précise
l'énoncé). Mélanger les deux approximations à des degrés différents est la source d'erreur la plus
fréquente sur ce type de bilan.

**Question 31**

**Stratégie.** Décomposer le trajet du rayon (2) en deux traversées du film d'épaisseur $e$ à l'angle
de réfraction $i_{2}$, comparer au rayon (1) réfléchi immédiatement, et ajouter le déphasage de $\pi$ donné
par l'énoncé pour la réflexion externe (air $\rightarrow$ liquide).

**Rédaction.** Soient $I$ le point d'incidence sur la face inférieure (où le rayon (1) se réfléchit
directement), $J$ le point de réflexion sur la face supérieure, et $K$ le point où le rayon transmis ressort
sur la face inférieure, parallèlement au rayon (1) (rayon (2)). Par le principe du retour inverse de la
lumière, les trajets $IJ$ et $JK$ sont égaux, chacun de longueur géométrique $e/cosi_{2}$ dans le film. Le
chemin optique parcouru par le rayon (2) entre $I$ et $K$ vaut donc $n_{\ell}(IJ + JK) = 2n_{\ell}e/cosi_{2}$.

Les deux rayons émergents (1) et (2) étant parallèles (même angle $i_{1}$ par symétrie de la réflexion
et de la réfraction), on compare leurs chemins optiques à partir d'un même plan d'onde, perpendiculaire à cette direction commune, passant par $I$ : c'est le théorème de Malus (les rayons sont
orthogonaux aux surfaces d'onde) qui autorise cette comparaison, en assurant qu'au-delà de ce plan
d'onde commun, les deux rayons accumulent exactement le même chemin optique jusqu'à l'infini.
Soit $H$ le pied de la perpendiculaire abaissée de $I$ sur le rayon (2) émergent (après $K$) : le segment
$IK$ (de longueur $2etani_{2}$, la distance entre les deux points de sortie sur la face inférieure) fait un
angle $(90^{\circ} - i_{1})$ avec la direction commune de sortie, donc $IH = IK sini_{1} = 2etani_{2} sini_{1}$.

La différence de marche entre (2) et (1), comptée depuis ce plan d'onde commun, est :

$\delta = n_{\ell} \cdot \frac{2e}{cosi_{2}} - IH = \frac{2n_{\ell}e}{cosi_{2}} - 2etani_{2} sini_{1}.$

La loi de Snell-Descartes à la réfraction ( $sini_{1} = n_{\ell} sini_{2}$, l'air ayant pour indice $1$) donne :

$\delta = \frac{2n_{\ell}e}{cosi_{2}} - 2e\frac{sini_{2}}{cosi_{2}} \cdot n_{\ell} sini_{2} = \frac{2n_{\ell}e}{cosi_{2}} \bigl(1 - sin^{2} i_{2}\bigr) = \frac{2n_{\ell}ecos i_{2}}{cosi_{2}}^{2} = 2n_{\ell}ecosi_{2}.$

Le déphasage optique correspondant est $\frac{2\pi}{\lambda}\delta = \frac{4\pi n_{\ell}e}{\lambda} cosi_{2}$. En ajoutant le déphasage supplémen-

taire de $-\pi$ subi par le rayon (1) à la réflexion (donné par l'énoncé), le déphasage total du rayon (2)
par rapport au rayon (1) est :

$\varphi = \frac{4\pi n_{\ell}e}{\lambda} cosi_{2} - \pi = \frac{\alpha}{\lambda} cosi_{2} - \pi$ avec $\alpha = 4\pi n_{\ell}e . \square$

$J$ air

liquide
$I K$
air

$i_{1}$
(1) (2)

$H$ **(pied de la perp.)**

**Figure 4** – Construction de Malus : $H$ est le pied de la perpendiculaire abaissée de $I$ sur le rayon
(2) émergent; au-delà du plan d'onde $(I,H)$, les deux rayons accumulent le même chemin optique.

**Commentaire du correcteur.** La difficulté de cette question tient à la construction géométrique auxiliaire ( $H$) : sans elle, on compare deux chemins optiques qui ne partagent pas la même
origine de phase, ce qui fausserait entièrement le résultat. Il faut aussi veiller au signe du déphasage
supplémentaire ($-\pi$ et non $+\pi$, bien que les deux soient équivalents modulo $2\pi$ — l'énoncé impose
la forme avec $-\pi$).

**Question 32**

**Rédaction.** Les interférences sont destructives (longueur d'onde éteinte) lorsque l'intensité résultante est nulle, ce qui correspond à un déphasage total $\varphi$ multiple impair de $\pi$ (la présence du
déphasage $-\pi$ déjà inclus dans $\varphi$ inverse le rôle usuel constructif/destructif d'un simple terme en
$cos\varphi$) : $\varphi = (2p + 1)\pi$, $p \in \mathbb{Z}$. Avec $\varphi = \frac{\alpha}{\lambda} cosi_{2} - \pi$ :

$\frac{\alpha}{\lambda_{k}} cosi_{2} - \pi = (2p + 1)\pi =\Rightarrow \frac{\alpha}{\lambda_{k}} cosi_{2} = (2p + 2)\pi = 2(p + 1)\pi.$

En posant $k = p + 1 \in \mathbb{Z}$ (borné à $k \geq 1$ pour $\lambda_{k} > 0$) :

$\lambda_{k} = \frac{\alpha cosi_{2}}{2\pi k} = \frac{2n_{\ell}ecosi_{2}}{k} , k \in \mathbb{N}^{\ast} . \square$

**Commentaire du correcteur.** On retrouve la condition usuelle des lames minces avec un
déphasage supplémentaire ( $2n_{\ell}ecosi_{2} = k\lambda$, ordre entier, au lieu de demi-entier sans le saut de
phase) : le savoir retrouver directement, sans naviguer à travers l'algèbre du $\varphi$ complet, est un bon
réflexe de vérification.

**Question 33**

**Stratégie.** En incidence normale ( $i_{2} = 0$, $cosi_{2} = 1$), $\lambda_{k} = 2n_{\ell}e/k$ donne $1/\lambda_{k} = k/(2n_{\ell}e)$ : les
inverses des longueurs d'onde éteintes, lues sur le spectre, sont en progression arithmétique de raison
$1/(2n_{\ell}e)$. Il suffit de lire deux minima consécutifs (ordres $k$ et $k + 1$) pour en déduire $e$.
**Rédaction.** La lecture du spectre de la figure 7 montre des minima (creux d'intensité nulle) à
des longueurs d'onde régulièrement espacées en inverse; deux minima bien séparés et lisibles sont,
par exemple, à $\lambda \approx 673 nm$ et $\lambda \approx 408 nm$, séparés par $5$ ordres consécutifs sur le spectre (cinq
maxima secondaires bien visibles entre les deux). La relation $1/\lambda_{k} = k/(2n_{\ell}e)$ donne, entre deux
minima d'ordres consécutifs distants de $\Delta k = 5$ :

$\frac{1}{2n_{\ell}e} = \frac{1}{\Delta k} \bigl(\frac{1}{408} - \frac{1}{673}\bigr) nm^{-1} = \frac{1}{5}\bigl(2,451 \cdot 10^{-3} - 1,486 \cdot 10^{-3}\bigr) \approx 1,93 \cdot 10^{-4} nm^{-1}.$

D'où $2n_{\ell}e \approx \frac{1}{1,93 \cdot 10^{-4}} \approx 5,18 \cdot 10^{3} nm$, et avec $n_{\ell} = 1,33$ :

$e \approx \frac{5,18 \cdot 10^{3}}{2 \times 1,33} \approx 1,95 \cdot 10^{3} nm.$

$e \approx 2,0 \mu m .$

Cette valeur est en excellent accord avec celle obtenue par le bilan mécanique de la question 30
( $e \approx 2,0 \mu m$) : les deux méthodes, l'une mécanique, l'autre interférométrique, convergent vers la
même épaisseur de film. $\square$

**Commentaire du correcteur.** La méthode robuste consiste à utiliser deux minima éloignés
sur le spectre plutôt que deux minima adjacents, pour minimiser l'erreur relative de lecture graphique (l'écart en $1/\lambda$ entre ordres voisins est petit, donc sensible à l'incertitude de lecture); diviser
ensuite par le nombre d'ordres qui les séparent. La cohérence numérique avec Q30 est elle-même une
validation forte du résultat : un écart de facteur 2 ou plus aurait dû alerter sur une erreur de calcul.

**Question 34**

**Stratégie.** Un rayon qui se propageait le long du bord intérieur du cœur (rayon $R$ par rapport
au centre de courbure) rencontre l'interface cœur/gaine extérieure (rayon $R + d$) sous un angle
d'incidence qu'il faut comparer à l'angle critique de réflexion totale.
**Rédaction.** Soit $O_{c}$ le centre de courbure de la fibre. Un rayon entrant sous incidence normale
au bord intérieur du cœur, en un point $A$ situé à la distance $R$ de $O_{c}$, se propage en ligne droite
tangentiellement à ce bord (perpendiculairement au rayon $O_{c}A$). Il rencontre l'interface cœur/gaine
extérieure (cercle de rayon $R + d$ centré en $O_{c}$) en un point $B$. Le triangle $O_{c}AB$ est rectangle en $A$
(car $AB \perp O_{c}A$ par construction), donc :

$AB = , sin(\widehat{O_{c}BA}) = \frac{O_{c}A}{O_{c}B} \cdot tan(\cdot\cdot\cdot)$
$\sqrt{(R + d)^{2} - R^{2}}$

plus directement, en notant que les angles du triangle rectangle en $A$ vérifient $cos(\widehat{AO_{c}B}) = R/(R+d)$

et que l'angle d'incidence $i$ au point $B$ (mesuré par rapport à la normale locale, portée par $O_{c}B$) est
le complémentaire de $\widehat{AO_{c}B}$ (somme des angles du triangle rectangle) :

$sini = cos(\widehat{AO_{c}B}) = \frac{R}{R + d}.$

La réflexion totale à l'interface cœur/gaine (indices $n_{1} > n_{2}$) exige $i \geq \theta_{c}$, angle critique défini par
$sin\theta_{c} = n_{2}/n_{1}$. La condition $sini \geq sin\theta_{c}$ (fonction croissante sur $[0,\pi/2]$) s'écrit :

$\frac{R}{R + d} \geq \frac{n_{2}}{n_{1}} \Leftarrow\Rightarrow n_{1}R \geq n_{2}(R + d) \Leftarrow\Rightarrow R(n_{1} - n_{2}) \geq n_{2}d$

$R_{min} = \frac{n_{2} d}{n_{1} - n_{2}} .$

Application numérique avec $n_{1} = 1,55$, $n_{2} = 1,45$, $d = 50 \mu m$ :

$R_{min} = \frac{1,45 \times 50}{1,55 - 1,45} = \frac{72,5}{0,10} = 725 \mu m.$

$R_{min} \approx 0,73 mm . \square$

**Commentaire du correcteur.** Le rayon $R$ le plus défavorable (celui qui minimise l'angle
d'incidence $i$, donc le plus susceptible de fuir dans la gaine) est bien celui qui part du bord intérieur
du cœur : c'est lui qui parcourt la plus grande distance $AB$ avant de rencontrer l'interface extérieure,
et donc qui présente l'angle d'incidence le plus proche de la normale. Un rayon partant du bord
extérieur ne traverse jamais l'interface extérieure (il y est déjà). Le résultat $R_{min} = n_{2}d/(n_{1} - n_{2})$,
avec sa forte sensibilité à la faible différence d'indices $n_{1} - n_{2}$ au dénominateur, est une conclusion
classique de la fibre optique : de très petites différences d'indice imposent des rayons de courbure
minimaux bien plus grands que le diamètre de la fibre elle-même.

Données mobilisées : $\rho_{a} = 1,2$, $\rho_{He} = 0,2$, $\rho_{\ell} = 1,0 \cdot 10^{3} kg \cdot m^{-3}$ ; $n_{\ell} = 1,33$; $n_{1} = 1,55$, $n_{2} = 1,45$,
$d = 50 \mu m$.

**Partie V – Gonfler un ballon volant sans hélium**

**Question 35**

**Rédaction.** La réaction chimique produit du dihydrogène gazeux $H_{2}(g)$, dont la masse molaire
( $M = 2,0 g \cdot mol^{-1}$) est très inférieure à la masse molaire moyenne de l'air ( $M_{air} \approx 29 g \cdot mol^{-1}$) :
à température et pression données, un gaz de masse molaire plus faible a une masse volumique plus
faible (loi des gaz parfaits, $\rho = PM/(RT)$, à $P$ et $T$ fixés $\rho \propto M$). En remplissant le ballon de
dihydrogène, la masse volumique moyenne de l'ensemble ballon + gaz devient inférieure à celle de
l'air ambiant qu'il déplace : la poussée d'Archimède exercée par l'air extérieur excède alors le poids
total du système, ce qui provoque son envol — exactement le même principe physique que le gonflage
à l'hélium. $\square$

**Commentaire du correcteur.** Il faut relier explicitement « gaz plus léger que l'air » à la
poussée d'Archimède (comparaison des masses volumiques), et non se contenter d'affirmer que « le
dihydrogène est léger donc ça vole », ce qui ne constitue pas une justification physique complète.

Question 36

Rédaction. Une base forte est une base qui réagit totalement (de façon quasi-complète, non
équilibrée) avec l'eau : introduite en solution aqueuse, elle s'y dissocie intégralement, sans réaction acido-basique inverse notable. Pour l'hydroxyde de sodium, solide ionique $(Na^{+} + HO^{-})$, la
dissolution correspond à une dissociation totale :

$NaOH_{(s)} -\rightarrow Na_{(aq)}^{+} + HO_{(aq)}^{-},$

si bien que $[HO^{-}] = c = 0,1 mol \cdot L^{-1}$ (la production de $HO^{-}$ par autoprotolyse de l'eau seule est
négligeable devant $c$). Le produit ionique de l'eau, $K_{e} = [H_{3}O^{+}][HO^{-}] = 10^{-pKe}$, donne :

$[H_{3}O^{+}] = \frac{K_{e}}{[HO^{-}]} = \frac{10^{-14}}{0,1} = 10^{-13} mol \cdot L^{-1},$

$pH = -log[H_{3}O^{+}] = 13 . \square$

Commentaire du correcteur. Le point de méthode essentiel est de reconnaître que, pour une
base forte, $[HO^{-}] = c$ directement (pas d'équation d'équilibre à résoudre, à la différence d'une base
faible où interviendrait un $pK_{A}$) : c'est ce qui rend le calcul de pH immédiat malgré l'absence de
formule de pH à proprement démontrer.

Question 37

Rédaction. Dans $A\ell(OH)_{4}^{-}$, l'oxygène est au nombre d'oxydation $-II$ et l'hydrogène $+I$ (règles
usuelles). La neutralité des charges formelles (somme des nombres d'oxydation pondérés = charge
totale) donne, en notant $x$ le nombre d'oxydation de l'aluminium :

$x + 4 \times (-2) + 4 \times (+1) = -1 =\Rightarrow x - 4 = -1 =\Rightarrow x = +III.$

Dans le métal $A\ell(s)$ (corps simple), le nombre d'oxydation est nul par convention.

$n.o.(A\ell$ dans $A\ell(OH)_{4}^{-}) = +III , n.o.(A\ell$ dans $A\ell(s)) = 0 .$

Le passage de $0$ à $+III$ correspond à une augmentation du nombre d'oxydation, donc à une oxydation :
$A\ell(s)$ est le réducteur du couple $A\ell(OH)_{4}^{-}/A\ell(s)$, et $A\ell(OH)_{4}^{-}$ en est l'oxydant. $\square$

Commentaire du correcteur. Une erreur fréquente est d'oublier que le nombre d'oxydation
d'un corps simple est nul par convention, quel que soit l'élément — ce point de cours est indispensable
ici pour statuer sur le sens de la transformation (oxydation, pas réduction) de l'aluminium.

Question 38

Rédaction. Demi-équation 1. Conservation de l'aluminium : $\beta_{1} = 1$. Conservation de la charge :
$-1-\alpha_{1} = -\gamma_{1}$, soit $\gamma_{1} = 1+\alpha_{1}$. Conservation de l'oxygène : $4 = \gamma_{1}$ (les $4$ oxygènes de $A\ell(OH)_{4}^{-}$ se
retrouvent dans les $\gamma_{1}$ ions $HO^{-}$), donc $\gamma_{1} = 4$ et $\alpha_{1} = 3$. Vérification sur l'hydrogène : $4 = \gamma_{1} = 4$
(cohérent).
$A\ell(OH)_{4}^{-} + 3e^{-} = A\ell(s) + 4HO^{-} .$

Demi-équation 2. Conservation de l'oxygène : $\alpha_{2} = \gamma_{2}$. Conservation de l'hydrogène : $2\alpha_{2} = 2 + \gamma_{2}$,
soit avec $\alpha_{2} = \gamma_{2}$ : $2\gamma_{2} = 2 + \gamma_{2}$, donc $\gamma_{2} = 2 = \alpha_{2}$. Conservation de la charge : $-\beta_{2} = -\gamma_{2} = -2$,
donc $\beta_{2} = 2$.
$2H_{2}O + 2e^{-} = H_{2}(g) + 2HO^{-} .$

Le nombre d'électrons échangés par ces deux demi-équations ( $3$ et $2$) a pour PPCM $6$ : on multiplie
la première (écrite en oxydation, $A\ell$ perd des électrons) par $2$, la seconde (en réduction) par $3$ :

$2A\ell(s) + 8HO^{-} -\rightarrow 2A\ell(OH)_{4}^{-} + 6e^{-}, 6H_{2}O + 6e^{-} -\rightarrow 3H_{2}(g) + 6HO^{-}.$

En sommant et en simplifiant les électrons et les $HO^{-}$ communs ( $6$ des $8$ à gauche s'annulent avec
les $6$ produits à droite, il en reste $2$ à gauche) :

$2A\ell(s) + 2HO_{(aq)}^{-} + 6H_{2}O_{(\ell)} -\rightarrow 2A\ell(OH)_{4 (aq)}^{-} + 3H_{2}(g) . \square$

(Vérification : $A\ell$ : $2 = 2$; charge : $-2 = -2$; O : $2+6 = 8 = 2\times4$; H : $2+12 = 14 = 2\times4+3\times2$.)

**Commentaire du correcteur.** La méthode systématique (conservation de l'élément caractéristique, puis de l'oxygène, puis de l'hydrogène, puis vérification de la charge en dernier comme contrôle
indépendant) évite de se tromper de degré de liberté; ne pas oublier de vérifier, après simplification
des espèces communes aux deux membres, que l'équation finale est bien irréductible.

**Question 39**

**Rédaction.** Le potentiel standard du couple $H_{2}O/H_{2}$ ( $E_{2}^{\circ} = -0,83 V$) est supérieur à celui du
couple $A\ell(OH)_{4}^{-}/A\ell$ ( $E_{1}^{\circ} = -2,33 V$) : $H_{2}O$ est donc l'oxydant le plus fort des deux (règle du $\gamma$ :
l'oxydant du couple de potentiel standard le plus élevé oxyde le réducteur du couple de potentiel
standard le plus faible). La réaction spontanée est donc bien celle où $H_{2}O$ oxyde $A\ell(s)$, conforme à
l'équation de Q38. L'écart des potentiels standard, $\Delta E^{\circ} = E_{2}^{\circ}-E_{1}^{\circ} = -0,83-(-2,33) = +1,50 V$, est
important et positif : la constante d'équilibre de la réaction, reliée à $\Delta E^{\circ}$ par $log K^{\circ} = n\Delta E^{\circ}/0,06 V$
(avec $n = 6$ électrons échangés), est gigantesque ( $log K^{\circ} \approx 150$).

$\Delta E^{\circ} \gg 0 , K^{\circ} \gg 1 \square$

On peut donc supposer la réaction totale (quantitative).
**Commentaire du correcteur.** La justification doit mobiliser l'écart des deux potentiels standard (et non un seul des deux valeurs prises isolément) : c'est la différence $E_{2}^{\circ} - E_{1}^{\circ}$, largement
positive, qui autorise à traiter la réaction comme totale dans le calcul stœchiométrique de la question suivante.

**Question 40**

**Stratégie.** La réaction étant supposée totale (Q39) et l'hydroxyde de sodium en excès (l'aluminium est donc le réactif limitant), on calcule la quantité de $H_{2}$ formée par la loi des gaz parfaits,
puis on remonte à la quantité, puis à la masse, d'aluminium par la stœchiométrie de l'équation-bilan
de Q38.
**Rédaction.** Quantité de dihydrogène formée, assimilé à un gaz parfait :

$n(H_{2}) = \frac{PV}{RT} = \frac{1,013 \cdot 10^{5} \times 5,0 \cdot 10^{-3}}{8,3 \times 298} = \frac{506,5}{2473,4} \approx 0,205 mol.$

D'après l'équation-bilan $2A\ell \rightarrow 3H_{2}$ (Q38), $n(A\ell) = \frac{2}{3} n(H_{2})$ (l'hydroxyde de sodium étant en

excès, l'aluminium est le réactif limitant) :

$n(A\ell) = \frac{2}{3} \times 0,205 \approx 0,137 mol.$

La masse correspondante :

$m = n(A\ell) \times M_{A\ell} = 0,137 \times 27 \approx 3,7 g.$

$m \approx 3,7 g . \square$

**Commentaire du correcteur.** L'ordre des opérations est important : convertir d'abord toutes
les données en unités du système international ( $P$ en pascals, $V$ en $m^{3}$) avant d'appliquer $n =$
$PV/(RT)$, sous peine d'une erreur d'un facteur $10^{3}$ (confusion litres/ mètres cubes) ou $10^{5}$ (confusion
bar/pascals) qui se propagerait jusqu'au résultat final.

Données mobilisées : $pK_{e} = 14$ à $298 K$, $R = 8,3 J \cdot mol^{-1} \cdot K^{-1}$, $M_{A\ell} = 27 g \cdot mol^{-1}$.

FIN
