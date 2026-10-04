# Corrigé — Épreuve de Physique-Chimie

Banque « Agro-Véto », concours d'admission 2026 — filière TB

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le niveau attendu de la filière et sur les pièges intrinsèques
de la question, jamais sur une statistique ou une remarque de jury.

**Thème et fil directeur.** Le sujet est une épreuve de « résolution de problèmes » de 3 heures
entièrement construite autour de la mission européenne Juice (Jupiter Icy Moons Explorer), lancée
en avril 2023 vers Jupiter et ses lunes glacées. Il est bâti en deux parties indépendantes, ellesmêmes découpées en trois sous-parties indépendantes, ce qui donne six blocs autonomes de six à
neuf questions. La **partie A** porte sur les océans sous-glaciaires d'Europe et de Ganymède : un
modèle de diffusion thermique stationnaire en géométrie sphérique donne l'épaisseur de la croûte
de glace d'Europe (A1); la statique des fluides donne la pression au fond de l'océan de Ganymède
(A2); un titrage conductimétrique par précipitation donne la teneur en sulfate de magnésium de cet
océan (A3). La **partie B** porte sur les moteurs-fusées de la sonde : atomistique, Lewis, VSEPR et
thermochimie sur le couple d'ergols NTO/MMH (B1); premier principe en système ouvert appliqué
à la détente des gaz dans la tuyère, jusqu'au calcul de la poussée (B2); chimie organique et cinétique
sur la synthèse de la monométhylhydrazine (B3). Le fil rouge est donc moins un objet mathématique
qu'une méthode : à chaque bloc, on part de deux ou trois lois fondamentales (Fourier, statique des
fluides, loi de Hess, premier principe ouvert, approximation de l'état quasi stationnaire) et on les
conduit jusqu'à un nombre que l'on doit commenter. Presque toutes les questions terminales du sujet
comportent le mot « commenter » ou « comparer » : c'est là que se joue la différence entre une copie
moyenne et une bonne copie.

**Carte stratégique.** Sans rapport de jury disponible, l'ordre de traitement conseillé se déduit de la
structure du sujet et du coût de chaque bloc :
— Les six sous-parties sont réellement indépendantes : aucune donnée, aucune notation n'est reprise
d'un bloc à l'autre (les données utiles sont même redonnées à la fin de chaque sous-partie). On
peut donc composer dans n'importe quel ordre, à condition de numéroter très clairement les
questions traitées.
— Blocs à traiter en premier, parce que le rapport « points par minute » y est le meilleur : **A2**
(analyse dimensionnelle, application numérique de $g$, statique des fluides à une dimension : sept
questions très courtes) et **B1** (configuration électronique, Lewis, VSEPR, loi de Hess : du cours
pur, sans piège de calcul autre que la stœchiométrie de la question B1.5).
— Blocs de coût moyen : **A1**, dont les questions A1.4 à A1.8 forment une chaîne — rater le bilan
A1.6 fait perdre A1.7 et A1.8, mais l'énoncé donne les résultats intermédiaires, donc on peut
toujours repartir de la formule fournie pour traiter la question suivante; et **A3**, où seules A3.6
et A3.7 exigent un vrai raisonnement quantitatif (facteurs de dilution).
— Blocs les plus coûteux, à garder pour la fin : **B2**, dont la question B2.5 demande une exploitation
soignée du premier principe en système ouvert avec deux approximations à justifier, et surtout
**B3.6**, la seule question de cinétique formelle du sujet (pré-équilibre rapide, étape cinétiquement
déterminante, passage de $[HO^{-}]$ à $[H_{3}O^{+}]$ par $K_{e}$) : c'est la question la plus discriminante de
l'épreuve.

— Deux questions se traitent « pour rien » si l'on ne prend pas trois lignes de réflexion : A2.3
(schéma légendé, souvent bâclé alors qu'il est intégralement payé) et A3.5 (allure de la courbe
conductimétrique, qui se justifie par comparaison des conductivités molaires ioniques et non par
mémoire d'une forme de courbe).
— Enfin, le sujet contient une incohérence numérique entre la réaction (1) et les données de la partie
B2 (voir le commentaire de la question B2.6) : l'énoncé invite explicitement le candidat à signaler
ce genre d'erreur, le faire est valorisé.
## Partie A1. Estimation de l'épaisseur de la croûte glacée d'Europe

On étudie la conduction thermique stationnaire à travers la croûte de glace d'Europe, de rayon
interne $R$ et d'épaisseur $e \ll R$, la surface d'échange étant assimilée à $S = 4\pi R^{2}$ constante. À
l'interface eau/glace ( $r = R$) la température vaut $T_{0} = 270$ K, à la surface ( $r = R + e$) elle vaut
$T_{1} = 90$ K. Données : $\lambda = 5,0 W \cdot m^{-1} \cdot K^{-1}$ et $\varphi_{th} = 50 mW \cdot m^{-2}$.

**Question A1.1**

**Stratégie.** Lire le diagramme $(T,p)$ de l'eau en repérant les trois domaines par leur position relative : le solide occupe les basses températures, le gaz les basses pressions et les hautes températures,
le liquide le domaine intermédiaire délimité par la courbe de fusion et la courbe de vaporisation. Les
points $A$ et $B$ sont sur la même horizontale que l'on identifie avant tout.
**Rédaction.** Le diagramme est tracé en coordonnées $(T,p)$ avec une échelle logarithmique en
pression. Trois courbes d'équilibre diphasé partent du point triple (273,16 K; 611,657 Pa) : la courbe
de sublimation vers les basses pressions, la courbe de vaporisation qui s'achève au point critique
(647 K; 22,064 MPa), et la courbe de fusion, quasi verticale et de pente légèrement négative au
voisinage de 273 K.
— Domaine **I** (basses températures, à gauche de la courbe de fusion et au-dessus de la courbe de
sublimation) : l'eau y est **solide** (glace).
— Domaine **II** (compris entre la courbe de fusion à gauche et la courbe de vaporisation à droite) :
l'eau y est **liquide**.
— Domaine **III** (basses pressions et hautes températures, sous les courbes de sublimation puis de
vaporisation) : l'eau y est à l'état de **gaz** (vapeur d'eau).
Les points $A$ et $B$ sont les deux intersections de l'isobare $p = 1,0$ bar $= 10^{5}$ Pa avec les courbes
d'équilibre :
$A =$ point de fusion normal de l'eau $(T \simeq 273 K = 0 \circ C)$
$B =$ point d'ébullition normal de l'eau $(T \simeq 373 K = 100 \circ C)$

$\square$

$p$ (échelle log)
## II
point critique
## I $l_{iquide}$

solide
$\frac{A}{B} 1$ bar

surface d'Europe ( $9$ p $0$ oKin)t triple
## III
gaz

$T$

**Figure 1** – Diagramme de phases de l'eau redessiné : domaines, points $A$ et $B$ sur l'isobare $1$ bar,
et position du point représentatif de la surface d'Europe.

**Commentaire du correcteur.** Trois erreurs classiques. (i) Confondre $A$ et $B$ avec le point
triple et le point critique : ceux-ci sont déjà nommés sur la figure, $A$ et $B$ sont autre chose, et le
trait rouge horizontal à $1$ bar est là pour le signaler. (ii) Placer le solide « en bas » du diagramme
par analogie avec un diagramme $(T,V )$ : ici l'axe vertical est la pression, comprimer favorise la
phase la plus dense, donc le solide est en haut à gauche. (iii) Oublier de préciser que l'on parle de
fusion/ébullition sous une pression de $1$ bar : sans cette précision, dire « $A$ est le point de fusion »
n'a pas de sens, la température de fusion dépendant de la pression.

**Question A1.2**

**Stratégie.** Placer le point représentatif de la surface d'Europe ( $T \simeq 90$ K, pression quasi nulle)
sur le diagramme et lire le domaine correspondant. Puis chercher sur le diagramme la température la
plus basse pour laquelle le domaine liquide est encore atteint, c'est-à-dire l'abscisse la plus à gauche
du domaine II.
**Rédaction.** Stabilité de la glace. La température de surface d'Europe est d'environ $-180^{\circ}C$, soit
$T_{1} \simeq 90$ K, et Europe ne possède qu'une exosphère extrêmement ténue : la pression y est de l'ordre
d(dlie'ae $1$ gx $0$ rta $r^{-}$ a $m^{6}$ pmPolaea,.tOdioornn,cdàep $9$ rl $0$ aaKtciqo,uulaerbmceoeudnrtobnnenudellee $p$.suLbe $($ l $9$ ipm $0$ oai $K$ nt$)$ ito $\ll$ rnepesr $1$ tésPreeanj)etat:étteiofàu $(9$ tde $0$ esp $K$ rp$,$ erse $p$ ssis $\rightarrow$ oinon $0$ ssu$)$ pisneéirmsieitauugreientparblèalsceeàmlgeenasutycbshateèsmsdeues

$sub$
dans le domaine I. La glace est donc la phase thermodynamiquement stable à la surface d'Europe.
En pratique, la seule évolution possible serait une sublimation lente si la pression de vapeur d'eau
devenait inférieure à la pression de sublimation, ce qui est exclu à une température aussi basse.
Température minimale de l'eau liquide. Le domaine liquide II est limité à gauche par la courbe
de fusion. Celle-ci est quasi verticale à $T \simeq 273$ K jusqu'à quelques dizaines de MPa, puis s'infléchit
vers la gauche : sa pente $dp/dT$ est négative, ce qui est l'anomalie caractéristique de l'eau (la glace
ordinaire est moins dense que l'eau liquide, donc comprimer favorise la fusion). Le point le plus à
gauche du domaine II se lit sur le diagramme aux alentours de $250$ K sous quelques centaines de
MPa :

$T_{min} \simeq 250 K ($ soit environ $- 23 \circ C),$ atteinte sous une pression de l'ordre de $2 \times 10^{8} Pa$

En dessous de cette température, quelle que soit la pression, l'eau pure ne peut plus être liquide.
La valeur $T_{0} = 270$ K annoncée pour l'interface eau/glace de l'océan est bien compatible avec cette
lecture. $\square$

**Commentaire du correcteur.** La question porte sur deux choses, et la seconde est la plus
discriminante : il faut avoir compris que l'on cherche l'extremum du domaine liquide, donc exploiter
la pente négative de la courbe de fusion. Répondre « $273$ K » est la réponse réflexe et elle est fausse
ici : c'est précisément parce que la courbe de fusion penche vers la gauche que l'eau peut rester
liquide sous $0 \circ$ C à haute pression. Une bonne copie relie ce point à l'anomalie de densité de l'eau (la
glace flotte) et remarque que la pression régnant dans un océan sous-glaciaire de plusieurs centaines
de kilomètres est justement de cet ordre de grandeur — ce que la partie A2 confirmera.

**Question A1.3**

**Stratégie.** Question de cours : donner les caractéristiques physiques de la conduction (support,
mécanisme microscopique, sens du transfert, absence de mouvement macroscopique de matière) puis
citer convection et rayonnement.
**Rédaction.** La **conduction** thermique est le transfert d'énergie thermique de proche en proche
à l'intérieur d'un milieu matériel, sans transport macroscopique de matière. Ses caractéristiques :
— elle exige un support matériel (elle est impossible dans le vide);
— elle est due à l'agitation thermique microscopique : chocs entre molécules dans un fluide, vibrations du réseau cristallin (phonons) et déplacement des électrons libres dans un solide, ces
derniers expliquant que les métaux soient bons conducteurs thermiques et électriques;
— elle est un phénomène diffusif, donc lent, et irréversible : le transfert se fait spontanément du
chaud vers le froid, dans le sens opposé au gradient de température, ce que traduit le signe $-$ de
— eglalrlaelnoeidsedteedtF'aoquuutreaienlret $\vec{\jmath_{t}}$ gpr $l^{h}$ au $=$ dsiee$-$ ffint $\lambda$ cda$-g$ c$-$ e $r$ e $a\rightarrow$ t $d$ eqm $T$ uep; élaractounreduecsttivéilteévét.hermique $\lambda$ du milieu (en $W \cdot m^{-1} \cdot K^{-1}$) est

Les deux autres modes de transfert thermique sont :

la convection : transport d'énergie par mouvement macroscopique d'un fluide
le rayonnement : ondes électromagnétiques, sans support matériel

$\square$

**Commentaire du correcteur.** Question « facile » où l'on perd pourtant des points en étant
trop bref. Le correcteur attend au minimum : nécessité d'un milieu matériel, absence de déplacement
dmseeoullmécmautoliaèdireree,q(uscei'netssrtacvdheearusledalce $\rightarrow$ ovnidfdrueocidt—i.onDc'eedusatxnpscrouénncfiusflésumioidennestifmrpéamqruorebaniylteoe)nsne:etmaopeupnbetllieeqrru'«qEuuceoronlepveercaptyieoornndn»el'méln'eaengrtgitieaesttqioulnei

traverse sa croûte, ce qui donne tout son sens au flux surfacique $\varphi_{th}$ mesuré à la surface.

**Question A1.4**

**Stratégie.** Le système est la coquille de glace comprise entre $r$ et $r + dr$. L'amont est du côté
$r$ ; le flux $\Phi_{th}(r)$ est compté positivement selon $+\vec{u}_{r}$, donc il entre dans le système par la face $r$.
**Rédaction.** Par définition, le flux thermique $\Phi_{th}(r)$ est la puissance thermique traversant la
sphère de rayon $r$, comptée positivement dans le sens des $r$ croissants. Cette puissance traverse la
face amont vers le système : pendant $dt$, le transfert thermique reçu algébriquement par le système
depuis l'amont vaut donc $\bigl( \bigr)$
$\delta_{e}Q = \Phi_{th}(r)dt = -\lambda S \frac{dT}{dr} dt$

$r$

Le signe est cohérent : la température décroît vers l'extérieur ( $dT/dr < 0$), donc $\Phi_{th}(r) > 0$ et le
système reçoit effectivement de l'énergie de l'amont. $\square$

**Commentaire du correcteur.** La difficulté est purement conventionnelle : il faut dire pourquoi
le signe est $+$. Une copie qui écrit $\delta_{e}Q = \Phi_{th}(r)dt$ sans un mot de justification obtient le point, mais
une copie qui écrit $\delta_{e}Q = -\Phi_{th}(r)dt$ « parce que c'est reçu » perd la question et, souvent, le bilan
A1.6 qui suit. Le réflexe à avoir : le flux est orienté par l'axe, pas par le système; on décide ensuite,
face par face, s'il entre ou s'il sort.

**Question A1.5**

**Stratégie.** Même raisonnement à la face $r +dr$, mais cette fois le flux orienté selon $+\vec{u}_{r}$ sort du
système.
**Rédaction.** À la face aval, située en $r + dr$, le flux $\Phi_{th}(r + dr)$ compté selon $+\vec{u}_{r}$ quitte le
système. Le transfert thermique reçu algébriquement par le système depuis l'aval pendant $dt$ est
donc l'opposé :
$\delta_{s}Q = -\Phi_{th}(r + dr)dt$
$\square$

**Commentaire du correcteur.** Symétrique de la précédente : le point porte uniquement sur le
signe $-$. Erreur classique : développer tout de suite $\Phi_{th}(r + dr) = \Phi_{th}(r) + \frac{d\Phi_{th}}{dr}dr$ — ce n'est pas
faux, mais c'est prématuré : l'énoncé demande une expression, le développement limité est l'outil de
la question suivante.

**Question A1.6**

**Stratégie.** Écrire le premier principe pour le système fermé « coquille de glace entre $r$ et $r+dr$ »
en régime stationnaire : son énergie interne ne varie pas, il n'y a pas de travail (solide indéformable)
ni de source interne, donc la somme des transferts thermiques reçus est nulle.
**Rédaction.** Le système est une coquille de glace fixe et indéformable : il n'échange aucun travail.
En l'absence de source de chaleur interne, les seuls échanges d'énergie sont les transferts thermiques
par les faces $r$ et $r + dr$. Le premier principe appliqué à ce système fermé pendant $dt$ s'écrit

$dU = \delta W + \delta Q = 0 + \delta_{e}Q + \delta_{s}Q.$

Le régime est stationnaire : toutes les grandeurs, en particulier la température en chaque point, donc
l'énergie interne du système, sont indépendantes du temps; ainsi $dU = 0$. Il vient

$\Phi_{th}(r)dt - \Phi_{th}(r + dr)dt = 0 =\Rightarrow \Phi_{th}(r + dr) = \Phi_{th}(r).$
En divisant par $dr$ après développement au premier ordre, $\Phi_{th}(r + dr) - \Phi_{th}(r) = \frac{d\Phi_{th}}{dr} dr$, d'où

$\frac{d\Phi_{th}}{dr} = 0 =\Rightarrow \Phi$ est indépendant de $r$
$\frac{th}{2}$

Comme la surface $S = 4\pi R$ est supposée constante (car $e \ll R$), le flux surfacique $\varphi_{th} = \Phi_{th}/S$ est
lui aussi uniforme dans toute l'épaisseur de la croûte. $\square$

**Commentaire du correcteur.** Le mot-clé attendu est régime stationnaire $\Rightarrow dU = 0$ : c'est
lui qui est payé, bien plus que l'algèbre. Deux fautes répandues : (i) écrire $dU = \delta Q$ sans justifier
que $\delta W = 0$ (solide indéformable, pas de travail des forces de pression); (ii) conclure « le flux
est constant donc la température est constante » — c'est le contraire : le flux constant impose un
gradient de température constant, donc un profil affine. Enfin, il est bon de noter que ce résultat
n'est vrai qu'en géométrie « plane déguisée » : en sphérique exacte, ce serait $\Phi = -\lambda4\pi r^{2} dT/dr$
qui serait constant, et le profil serait en $1/r$. L'hypothèse $e \ll R$ est donc essentielle et mérite d'être
rappelée.

**Question A1.7**

**Stratégie.** Intégrer la loi de Fourier avec $\Phi_{th}$ constant, en utilisant la condition aux limites
$T(R) = T_{0}$.
**Rédaction.** La loi de Fourier s'écrit $\Phi_{th} = -\lambda S\frac{dT}{dr}$. Comme $\Phi_{th}$ et $S$ sont constants, on obtient

$\frac{dT}{dr} = -\frac{\Phi_{th}}{\lambda S} = -\frac{\varphi_{th}}{\lambda} =$ constante$,$

en posant $\varphi_{th} = \Phi_{th}/S$. Le profil de température est donc **affine** en $r$. En intégrant entre $R$ et $r$ :

$\int_{T0}^{T(r)} dT = -\frac{\varphi_{th}}{\lambda} \int_{R}^{r} dr^{\prime} =\Rightarrow T(r) - T_{0} = -\frac{\varphi_{th}}{\lambda} (r - R),$

soit
$T(r) = T_{0} - \frac{\varphi_{th}}{\lambda} (r - R)$

$\square$

$270 p_{ente} -_{\varphi th/\lambda} = -_{10} K_{\cdot km^{-1}}$
$T0 = 270$ K
) $210$
K(
$T 150$

$T1 = 90$ K
$90$
$0 5 10 15 18$
$r - R$ (km)

**Figure 2** – Profil radial de température dans la croûte glacée d'Europe : affine décroissant, de
$T_{0} = 270$ K à l'interface eau/glace à $T_{1} = 90$ K en surface.

**Commentaire du correcteur.** La seule vraie difficulté est de ne pas se tromper de borne :
l'énoncé impose $T(R) = T_{0}$, donc l'intégration part de $R$. Écrire directement « $T$ est affine donc
$T = ar + b$ » puis identifier $a$ et $b$ est parfaitement admis et souvent plus rapide, à condition
d'expliciter les deux conditions aux limites. Attention enfin à la cohérence des notations : l'énoncé
passe de $\Phi_{th}$ (en W) à $\varphi_{th}$ (en $W \cdot m^{-2}$) dans cette question; ne pas le signaler donne une expression
fausse d'un facteur $S = 4\pi R^{2}$.

**Question A1.8**

**Stratégie.** Appliquer le profil précédent en $r = R + e$, où la température vaut $T_{1}$, et résoudre
en $e$.
**Rédaction.** En $r = R + e$, le profil donne

$T_{1} = T(R + e) = T_{0} - \frac{\varphi_{th}}{\lambda} \bigl((R + e) - R\bigr) = T_{0} - \frac{\varphi_{th}}{\lambda} e,$

d'où, puisque $\varphi_{th} /= 0$,
$e = \frac{\lambda(T_{0} - T_{1})}{\varphi_{th}}$

La formule est cohérente sur le plan physique : à flux surfacique imposé, une croûte d'autant plus
épaisse qu'elle est bonne conductrice ( $\lambda$ grand) ou que l'écart de température qu'elle supporte est
grand; et une croûte d'autant plus mince que le flux géothermique sortant est intense. $\square$

**Commentaire du correcteur.** Question de deux lignes, entièrement gratuite si A1.7 est acquise
— et même si elle ne l'est pas, puisque l'énoncé donne le profil. Le piège consiste à ne pas voir que
la question est indépendante : un candidat bloqué en A1.6 doit impérativement traiter A1.7 et A1.8
à partir des expressions fournies. C'est le réflexe le plus rentable d'une épreuve de ce format.

**Question A1.9**

**Stratégie.** Application numérique avec conversion soigneuse du flux surfacique en $W \cdot m^{-2}$,
puis commentaire comparant à la fourchette annoncée dans l'introduction (« quelques kilomètres à
quelques dizaines de kilomètres »).
**Rédaction.** Numériquement, $\lambda = 5,0 W \cdot m^{-1} \cdot K^{-1}$, $T_{0} - T_{1} = 270 - 90 = 180$ K et $\varphi_{th} =$
$50 mW \cdot m^{-2} = 50 \times 10^{-3} W \cdot m^{-2}$. Donc

$e = \frac{5,0 \times 180}{50 \times 10^{-3}} = \frac{900}{5,0 \times 10^{-2}} = 1,8 \times 10^{4} m, e \simeq 18 km$

Commentaire. Cette valeur tombe exactement dans la fourchette annoncée par les modèles actuels
(de quelques kilomètres à quelques dizaines de kilomètres) : le modèle, pourtant très fruste, est
donc pertinent en ordre de grandeur. Elle est par ailleurs cohérente avec l'hypothèse $e \ll R$ faite au
départ, puisque le rayon d'Europe vaut $R \simeq 1,56\times10^{3}$ km, soit $e/R \simeq 1,2\times10^{-2}$ : l'approximation de
surface constante est légitime à environ $1 \%$ près. Les limites du modèle sont néanmoins nombreuses :
conductivité $\lambda$ supposée uniforme alors qu'elle dépend fortement de la température pour la glace;
absence de source interne (chauffage radioactif et par effet de marée) dans la croûte elle-même;
et surtout hypothèse d'un transfert purement conductif, alors qu'une croûte de glace épaisse peut
développer une convection solide qui, en évacuant l'énergie plus efficacement, conduirait à une croûte
plus épaisse pour le même flux.
$\square$

$\vec{u}r$

$r + dr$
**croûte** $r$

**océan** $R$
**manteau**
$R + e$
$O$

**Figure 3** – Géométrie du problème (échelle non respectée) : le système élémentaire est la coquille
de glace comprise entre les deux sphères pointillées $r$ et $r + dr$.

**Commentaire du correcteur.** Deux pièges numériques : le préfixe « milli » du flux (oublier
le facteur $10^{-3}$ donne $18$ m, aberrant) et l'écart $T_{0} - T_{1}$ que l'on doit prendre en kelvins — ici sans
difficulté puisqu'un écart de température a la même valeur en K et en $\circ$ C. Sur le commentaire, une

copie qui se contente de « le résultat est cohérent » obtient peu : le correcteur attend qu'on confronte
la valeur à l'information donnée en introduction et qu'on discute au moins une hypothèse du modèle.
La vérification a posteriori de $e \ll R$ est le genre de réflexe qui distingue nettement une bonne copie.
## Partie A2. Pression hydrostatique dans l'océan de Ganymède

Données : $R = 2631$ km, $M = 1,48 \times 10^{23}$ kg, $G = 6,67 \times 10^{-11} N \cdot m^{2} \cdot kg^{-2}$, $\rho = 10^{3} kg \cdot m^{-3}$,
croûte de glace $e \simeq 150$ km, profondeur de l'océan $H \simeq 800$ km, $1$ bar $= 10^{5}$ Pa.

**Question A2.1**

**Stratégie.** Partir de $g = GM/R^{2}$ et remplacer chaque grandeur par ses unités, en convertissant
d'abord le newton en unités de base par la deuxième loi de Newton ( $1 N = 1 kg \cdot m \cdot s^{-2}$).
**Rédaction.** La constante de gravitation est donnée en $N \cdot m^{2} \cdot kg^{-2}$. Or, d'après la deuxième loi
de Newton $F\vec = m\vec{a}$,

$1 N = 1 kg \cdot m \cdot s^{-2},$ donc $[G] = kg \cdot m \cdot s^{-2} \cdot m^{2} \cdot kg^{-2} = m^{3} \cdot kg^{-1} \cdot s^{-2}.$

Il vient alors, pour $g = GM/R^{2}$,

$[g] = \frac{m^{3} \cdot kg^{-1} \cdot s^{-2} \times kg}{m^{2}} = m \cdot s^{-2}.$

$[g] = m \cdot s^{-2}$ (unités de base SI : mètre et seconde)

On retrouve bien la dimension d'une accélération, ce qui est cohérent : $g$ est l'accélération de chute
libre, et aussi le rapport poids sur masse ( $1 N \cdot kg^{-1} = 1 m \cdot s^{-2}$). $\square$

**Commentaire du correcteur.** L'énoncé demande explicitement les unités de base du SI :
laisser le newton dans la réponse ne répond pas à la question, car le newton est une unité dérivée. Le
point-clé de la rédaction est donc la ligne $1 N = 1 kg \cdot m \cdot s^{-2}$, à écrire explicitement. Petite finesse
de vocabulaire : on parle d'analyse dimensionnelle mais la question porte sur les unités; les deux
raisonnements sont formellement identiques ici, il suffit d'être cohérent avec la notation choisie ( $[\cdot]$
pour la dimension, ou les unités entre crochets).

**Question A2.2**

**Stratégie.** Convertir le rayon en mètres avant tout calcul, puis évaluer $g = GM/R^{2}$ et former
le rapport $g_{Terre}/g_{Gan}$.
**Rédaction.** Conversion : $R = 2631 km = 2,631 \times 10^{6}$ m, d'où $R^{2} = (2,631 \times 10^{6})^{2} = 6,92 \times$
$10^{12} m^{2}$. Alors
$g = \frac{GM}{R^{2}} = \frac{6,67 \times 10^{-11} \times 1,48 \times 10^{23}}{6,92 \times 10^{12}} = \frac{9,87 \times 10^{12}}{6,92 \times 10^{12}},$

soit
$-2$
$\frac{g \simeq 1,4 m \cdot s}{-2}$

Le rapport à la pesanteur terrestre $g_{T} = 9,81 m \cdot s$ vaut

$\frac{g_{T}}{g} = \frac{9,81}{1,43} \simeq 6,9 \simeq 7,$

ce qui établit bien que la pesanteur sur Ganymède est environ $7$ fois plus faible que sur Terre : un
objet de $70$ kg y « pèserait » $100$ N au lieu de $690$ N. $\square$

**Commentaire du correcteur.** L'énoncé exige « en explicitant le calcul de $g$ avec les conversions
énqcuérceiesrstesioacneirereasnpt»pièo:rretl.a, Dpcaeosunxvseieèurmsleieomneexnkitmgelen $\rightarrow$ scedemiumxpevslitacliedtueorns:c.oEnnnotfidéneem,, rale'nomduaebrlqdieueremrdoqonunnetreGer $g$ anu $=$ ynm $1$ rè$,$ ad $4$ pe $\times$ peos $1$ rtt $0$, $p^{6}$ illuetsfagcurotoûsdteqounlaec

Mercure mais nettement moins dense (glace et eau au lieu de fer) explique physiquement ce $g$ faible :
c'est le genre de phrase courte qui valorise une copie.

**Question A2.3**

**Stratégie.** Un schéma d'énoncé se note sur trois critères : présence de tous les éléments nommés
dans le texte ( $S$, $H$, $e$, origine $O$ en $z = 0$ à l'interface eau/glace, axe $(Oz)$ descendant), lisibilité, et
représentation vectorielle correcte du poids.
**Rédaction.** La situation étudiée est une colonne verticale de section $S$ : une tranche de croûte
de glace d'épaisseur $e$, surmontant une tranche d'océan liquide de profondeur $H$. Au-dessus de la
glace règne l'atmosphère de Ganymède, de pression prise nulle. L'origine $O$ est placée à l'interface
eau/glace, l'axe $(Oz)$ étant descendant (orienté vers le bas, donc dans le même sens que $\vec{g}$).

secti **a** o **t** n **m** $S$ **osphère de Ganymède :** $p = 0$

glace, $\rho e$

$z = 0O$
$P\vec = \rho Se\vec{g}$
$p S$ **(poussée du liquide sur la croûte)** $\vec{g}$
$0$
océan liquide, $\rho$
$H$

$z = H$ **fond marin rocheux**
$z$

**Figure 4** – Schéma de la situation : colonne de section $S$, croûte de glace d'épaisseur $e$, océan de
profondeur $H$, axe $(Oz)$ descendant d'origine $O$ à l'interface eau/glace, poids $P\vec$ de la croûte.

Schéma légendé ci-dessus : $O$ en $z = 0$ à l'interface eau/glace,
$(Oz)$ descendant$, P\vec$ vertical vers le bas

$\square$

**Commentaire du correcteur.** Un schéma vaut souvent autant qu'un calcul, et il est bien plus
rapide. Les oublis sanctionnés : l'axe $(Oz)$ non orienté ou orienté vers le haut alors que l'énoncé
impose le contraire (c'est justement ce qui fixera le signe en A2.5); l'origine placée au sommet de
la glace au lieu de l'interface eau/glace; le poids représenté comme un scalaire (une flèche et une
notation vectorielle $P\vec$ sont attendues); la section $S$ non figurée. Astuce : reporter sur le schéma la
pression nulle en surface, car elle servira immédiatement en A2.4.

**Question A2.4**

**Stratégie.** Le poids se calcule par $P = mg$ avec $m = \rho V = \rho Se$. Puis on écrit l'équilibre statique
de la seule tranche de glace, soumise à son poids, à la force de pression nulle du dessus et à la force

de pression du liquide par dessous.
**Rédaction.** Poids de la croûte. Le volume de la tranche de glace est $V = Se$, sa masse $m =$
$\rho V = \rho Se$ (l'énoncé précise que la masse volumique de l'eau solide ou liquide vaut la même valeur
$\rho$). Donc
$P = mg = \rho S eg.$

Pression à l'interface. La tranche de glace est en équilibre dans le référentiel ganymédien supposé
galiléen. Elle est soumise à :
— son poids $P\vec$, vertical descendant, de valeur $\rho Seg$ ;
— la force pressante de l'atmosphère sur sa face supérieure, de valeur $p_{atm}S = 0$ puisque la pression
atmosphérique est prise nulle;
— la force pressante du liquide sur sa face inférieure, verticale ascendante, de valeur $p_{0}S$ où $p_{0}$ est
la pression de l'océan en $z = 0$;
— les forces latérales, horizontales, sans projection verticale.
La projection de l'équilibre sur la verticale ascendante donne $p S - \rho Seg = 0$, d'où
$\frac{0}{P = \rho S eg et p_{0} = \rho g e}$

Numériquement, $p_{0} = 10^{3} \times 1,43 \times 1,50 \times 10^{5} \simeq 2,1 \times 10^{8}$ Pa, soit environ $2,1 \times 10^{3}$ bar : la seule
croûte de glace exerce déjà deux fois la pression du fond des océans terrestres. $\square$

**Commentaire du correcteur.** La question est un bilan de forces déguisé : il faut nommer le
système (la tranche de glace, et elle seule) et inventorier les forces, sans quoi le résultat $p_{0} = \rho ge$
ressemble à une application aveugle de « $p = \rho gh$ ». Le point subtil est que la pression au-dessus
est nulle : sur Terre, la formule correcte serait $p_{0} = p_{atm} + \rho ge$, et c'est l'absence d'atmosphère qui
simplifie ici. Une copie qui écrit $S$ puis le simplifie en signalant que le résultat est indépendant de
la section choisie montre qu'elle a compris la structure du raisonnement.

**Question A2.5**

**Stratégie.** Comparer l'orientation de l'axe et le sens de variation physique de la pression : la
pression augmente quand on s'enfonce, or ici s'enfoncer, c'est augmenter $z$.
**Rédaction.** La relation fondamentale de la statique des fluides s'écrit, sous forme vectorielle,
$-g$ v$-$ e $ra$ r $\rightarrow$ s $d$ le $p$ b $=$ as $\rho$. $\vec{g}$ Ici:,lle'agxread $(O$ ie $z$ n$)$ t edset pchreosissiiodnesecsetnddairnigt,éddoanncs $\vec{g}$ le $=$ se $+$ n $g$ s $\vec{u}$ duavcehcam $g$ p $>$ d $0$ e, epteslaanptreoujre,ccti'oesnt-sàu-rdi $\vec{u}$ re

$z z$
donne
$\frac{dp}{dz} = \rho g > 0.$

Le signe $+$ traduit donc simplement le fait physique suivant : la pression augmente lorsque l'on
descend dans le fluide, et descendre revient ici à augmenter $z$. Si l'axe avait été orienté vers le haut,
on aurait obtenu $dp/dz = -\rho g$.

signe $+$ car $(Oz)$ est descendant : $z$ croissant $\Leftrightarrow$ profondeur croissante $\Leftrightarrow p$ croissante

$\square$

**Commentaire du correcteur.** Question de trois lignes qui piège les candidats récitant «
$dp/dz = -\rho g$ » appris avec un axe ascendant. Le correcteur attend l'argument physique (la pression croît avec la profondeur) accompagné de l'argument géométrique (l'axe est descendant). Dire
seulement « c'est la convention de l'énoncé » ne vaut rien.

**Question A2.6**

**Stratégie.** Intégrer l'équation différentielle à coefficients constants entre $0$ et $z$, avec la condition
initiale $p(0) = p_{0}$ obtenue en A2.4.

**Rédaction.** $\rho$ et $g$ étant supposés indépendants de la profondeur, l'intégration de $dp/dz = \rho g$
entre l'origine et la cote $z$ donne
$\int_{p0}^{p(z)} dp = \rho g \int_{0}^{z} dz^{\prime} =\Rightarrow p(z) - p_{0} = \rho gz.$

Avec $p_{0} = \rho ge$ (question A2.4) :

$p(z) = \rho g (z + e) , 0 \leq z \leq H$

L'expression s'interprète immédiatement : la pression à la profondeur $z$ dans l'océan est celle d'une
colonne de fluide de hauteur totale $z + e$, c'est-à-dire l'épaisseur de glace plus la profondeur d'eau,
ce qui est cohérent puisque glace et eau ont ici la même masse volumique. $\square$

**Commentaire du correcteur.** Le piège est d'oublier la constante d'intégration, c'est-à-dire
d'écrire $p = \rho gz$ en négligeant la croûte : cela revient à supprimer $150$ km de glace, soit $16 \%$ d'erreur
sur le résultat final. Une bonne pratique consiste à vérifier les deux cas limites : $p(0) = \rho ge = p_{0}$
(imqupeossteiounnperpécreésdseinonte)nueltle $p$. $\rightarrow 0$ quand $z \rightarrow -e$, c'est-à-dire au sommet de la glace, là où l'énoncé

**Question A2.7**

**Stratégie.** Prendre $z = H$ dans l'expression précédente avec les données de l'introduction ( $e \simeq$
$150$ km, $H \simeq 800$ km), convertir en bars et comparer aux $10^{3}$ bar terrestres en discutant séparément
l'effet de $g$ et celui de la profondeur.
**Rédaction.** Au fond de l'océan, $z = H$ et
$p_{max} = \rho g (H + e) = 10^{3} \times 1,43 \times \bigl(800 \times 10^{3} + 150 \times 10^{3}\bigr) = 10^{3} \times 1,43 \times 9,5 \times 10^{5}$

$p_{max} \simeq 1,4 \times 10^{9} Pa = 1,4 \times 10^{4} bar$

Comparaison. La pression au fond des océans terrestres est de l'ordre de $10^{3}$ bar : la pression au
fond de l'océan de Ganymède est donc environ **14 fois plus grande**. Le résultat peut surprendre
puisque la pesanteur y est $7$ fois plus faible, mais l'océan est bien plus profond : environ $950$ km de
fluide contre une dizaine de kilomètres au maximum sur Terre, soit un facteur $\sim 10^{2}$ qui l'emporte
largement sur le facteur $1/7$ de la pesanteur ( $10^{2}/7 \simeq 14$).

Conséquence physique. Une telle pression, reportée sur le diagramme de phases de la question
A1.1, place le fond de l'océan à $1,4$ GPa : à cette pression, la courbe de fusion est déjà remontée bien
au-dessus de $273$ K. Il est donc probable que le fond de l'océan de Ganymède soit tapissé de glace de
haute pression (glaces VI, VII), plus dense que l'eau liquide, formant une couche solide entre l'océan
et le manteau rocheux — ce qui est effectivement le modèle admis aujourd'hui et pose la question
de l'apport des sels minéraux du manteau à l'océan. $\square$

**Commentaire du correcteur.** Trois niveaux de réponse. (i) Le calcul brut sans la croûte :
$1,1 \times 10^{4}$ bar, presque juste, une bonne partie des points. (ii) Le calcul complet avec conversion
correcte en bar. (iii) La comparaison argumentée : c'est là que la copie se distingue, en expliquant
que le facteur $14$ résulte de la compétition entre une pesanteur $7$ fois plus faible et une profondeur
$\sim 100$ fois plus grande. Le lien avec le diagramme de phases de A1 est un bonus, mais il montre que
le candidat a lu le sujet comme un tout. Attention enfin à l'ambiguïté de l'énoncé sur « profondeur
$800$ km » : préciser l'interprétation retenue (profondeur d'eau sous l'interface) est indispensable, et
un candidat qui compte $800$ km en tout obtient $1,1 \times 10^{4}$ bar, ce qui ne change pas la conclusion.
## Partie A3. Étude de la composition de l'océan de Ganymède

L'océan est modélisé par une solution de sulfate de magnésium $(Mg^{2+} ;SO_{4}^{2-})$ dont on cherche
le pourcentage massique, estimé à $10 \%$. La solution $S_{0}$ ( $\rho = 1,10 g \cdot mL^{-1}$) est diluée $20$ fois

en $S_{1}$ ; $10,0$ mL de $S_{1}$ additionnés de $90$ mL d'eau distillée donnent $S_{2}$, titrée par $BaCl_{2}$ à $C =$
$5,00 \times 10^{-2} mol \cdot L^{-1}$, avec $V_{e} = 9,50$ mL.

**Question A3.1**

**Stratégie.** Une dilution se prépare avec de la verrerie jaugée : une pipette jaugée pour le prélèvement, une fiole jaugée pour le volume final. Le facteur $20$ et le volume final $100$ mL imposent le
volume à prélever.
**Rédaction.** Diluer $20$ fois pour obtenir $V_{1} = 100,0$ mL impose de prélever

$V_{prélevé} = \frac{V_{1}}{20} = \frac{100,0}{20} = 5,00 mL$ de $S_{0}.$

La verrerie nécessaire est donc :
— une **pipette jaugée de** $5,00$ **mL** (à un ou deux traits), munie d'une propipette, pour prélever
la solution mère $S_{0}$ ;
— une **fiole jaugée de** $100,0$ **mL** avec son bouchon, pour ajuster le volume final;
— accessoirement un bécher pour verser $S_{0}$ avant prélèvement, une pissette d'eau distillée pour
compléter jusqu'au trait de jauge (bas du ménisque tangent au trait, à hauteur de l'œil), et une
agitation par retournements successifs pour homogénéiser.
pipette jaugée $5,00 mL +$ fiole jaugée $100,0 mL$
$\square$

**Commentaire du correcteur.** Question de savoir-faire expérimental où l'on perd des points
pour trois raisons : proposer de la verrerie graduée (éprouvette, pipette graduée, bécher) au lieu de
jaugée, ce qui ruine la précision revendiquée par les trois chiffres significatifs de l'énoncé; ne pas
calculer le volume à prélever, alors que c'est l'essentiel de la réponse; oublier l'homogénéisation.
Écrire les chiffres significatifs avec la précision de la verrerie ( $5,00$ et non $5$) est un détail qui se
remarque.

**Question A3.2**

**Stratégie.** Le titrage d'ions sulfate par des ions baryum est un titrage par précipitation : la
réaction de titrage est l'inverse de la dissolution de $BaSO_{4}(s)$, sa constante est donc l'inverse du
produit de solubilité.
**Rédaction.** Les ions baryum versés précipitent les ions sulfate présents en solution sous forme
de sulfate de baryum solide, blanc et très peu soluble :

$Ba_{(aq)}^{2+} + SO_{4 (aq)}^{2-} = BaSO_{4(s)}$

Sa constante thermodynamique d'équilibre est, par définition,

$K^{\circ} = \frac{1}{2-} = \frac{1}{K_{s}},$
$\frac{[Ba^{2+}]}{c^{\circ}} \cdot \frac{[SO_{4} ]}{c^{\circ}}$

puisque le produit de solubilité $K_{s}$ est la constante de la réaction inverse (dissolution de $BaSO_{4}(s)$).
Avec $K_{s} = 10^{-9,9}$ :
$K^{\circ} = \frac{1}{K_{s}} = 10^{9,9} \simeq 8 \times 10^{9}$

Cette constante, très supérieure à $10^{4}$, garantit que la réaction est **quantitative** : c'est une condition
indispensable pour qu'elle puisse servir de réaction de titrage. Elle est de plus rapide (précipitation
ionique) et unique, les deux autres conditions requises. $\square$

**Commentaire du correcteur.** Erreurs classiques : écrire l'équation dans le mauvais sens (celui
de la dissolution) et donner $K^{\circ} = K_{s} = 10^{-9,9}$, ce qui reviendrait à affirmer que la réaction de
titrage n'a pas lieu; oublier le solide en indice $(s)$; oublier de conclure sur le caractère quantitatif,
alors que c'est la raison d'être de la question. Rappeler au passage les trois conditions d'une réaction
de titrage (totale, rapide, unique) coûte une ligne et est toujours valorisé.

**Question A3.3**

**Stratégie.** Identifier, parmi les quatre sondes photographiées, celle qui mesure une conductivité :
c'est une cellule à deux électrodes planes et parallèles, à l'opposé des électrodes potentiométriques
à corps de verre et bulbe (pH, référence).
**Rédaction.** Un suivi conductimétrique impose de mesurer la conductance $G$ entre deux électrodes planes, parallèles, de surface $s$ et distantes de $\ell$, la conductivité s'en déduisant par $\sigma = K_{cell} G$
où $K_{cell} = \ell/s$ est la constante de cellule.

Il faut utiliser la **sonde 4** : la cellule conductimétrique,
seule à porter deux plaques planes parallèles (platine platiné).

Les autres sondes du document 1 sont des sondes potentiométriques ou thermiques, inadaptées ici :
les sondes à corps de verre terminées par un bulbe ou une jonction poreuse (sondes 1 et 3) sont
des électrodes de mesure de pH ou des électrodes de référence, qui mesurent une différence de
potentiel et non une conductance; la sonde à gaine métallique effilée (sonde 2) n'expose pas deux
surfaces conductrices en regard. Il est en revanche judicieux d'associer à la cellule une mesure ou
une régulation de température, car la conductivité varie d'environ $2 \%$ par degré : c'est pour cela
que les cellules du commerce intègrent souvent une sonde de température (mention Pt 1000 sur la
sonde 4). $\square$

**ed vers le conductimètre**
**no**
**s**
**al**
**ed**
**sp**
**ro**
**c**

$\ell$ **deux plaques de platine, surface** $s$

**solution** $S_{2}$ **constante de cellule** $Kcell = \ell/s$

**Figure 5** – Principe de la cellule conductimétrique : deux plaques de platine parallèles plongées
dans la solution titrée, entièrement immergées.

**Commentaire du correcteur.** Question de reconnaissance de matériel : on ne peut pas la «
calculer », il faut avoir manipulé. Le critère décisif est visuel : deux plaques en regard $\Rightarrow$ conductimétrie; un bulbe de verre fin $\Rightarrow$ électrode de pH; une jonction poreuse et un corps rempli de KCl
$\Rightarrow$ électrode de référence. Une précision qui rapporte : la cellule doit être immergée de sorte que les
deux plaques soient entièrement sous le niveau du liquide durant tout le titrage, sinon la surface
active change et la conductance mesurée chute artificiellement.

**Question A3.4**

**Stratégie.** Suivre chaque ion séparément : le magnésium est spectateur, le sulfate est le réactif
titré, le baryum est le réactif titrant (donc consommé avant l'équivalence et accumulé après), le
chlorure est un contre-ion spectateur apporté en continu.
**Rédaction.** Le titrage est $Ba^{2+} + SO_{4}^{2-} = BaSO_{4}(s)$, la solution titrante apportant $1$ ion $Ba^{2+}$
pour $2$ ions $Cl^{-}$.

$Mg^{2+} SO_{4}^{2-} Ba^{2+} Cl^{-}$

Évolution de la quantité de matière avant l'équivalence $= \searrow 0 \nearrow$

Évolution de la quantité de matière après l'équivalence $= 0 \nearrow \nearrow$

Justifications, ion par ion :
— $Mg^{2+}$ : ion spectateur, il n'est ni apporté par le titrant ni consommé par la réaction; sa quantité
de matière reste constante tout au long du titrage (seule sa concentration diminue, par dilution,
effet qu'on néglige ici).
— $SO_{4}^{2-}$ : c'est le réactif titré; il est consommé au fur et à mesure ( $\searrow$) et a totalement disparu à
l'équivalence; après, il n'en subsiste que des traces imposées par $K_{s}$ ( $0$).
— $Ba^{2+}$ : réactif titrant, entièrement consommé dès son introduction tant qu'il reste des sulfates :
il n'est présent qu'à l'état de traces avant l'équivalence ( $0$); après, il s'accumule ( $\nearrow$).
— $Cl^{-}$ : contre-ion du titrant, spectateur, apporté en continu à raison de $2C dV$ : sa quantité
augmente linéairement avant comme après l'équivalence ( $\nearrow$ dans les deux cases).

Tableau ci-dessus : le chlorure croît des deux côtés, le magnésium ne varie jamais.
$\square$

**Commentaire du correcteur.** La case la plus souvent fausse est celle du chlorure après l'équivalence : beaucoup de candidats y mettent « $=$ », par symétrie machinale avec le magnésium, alors
que le chlorure continue d'être versé. La seconde erreur fréquente est de confondre quantité de matière et concentration : l'énoncé demande bien la quantité de matière, ce qui évite d'avoir à discuter
la dilution. Enfin, écrire « $0$ » pour $Ba^{2+}$ avant l'équivalence plutôt que « $\searrow$ » est le signe qu'on a
compris que le titrant est immédiatement consommé.

**Question A3.5**

**Stratégie.** La conductivité est $\sigma = \sum_{i} \lambda_{i}^{\circ} [X_{i}]$. On calcule la variation de $\sigma$ par mole de titrant
ajoutée, avant puis après l'équivalence, en comparant les conductivités molaires ioniques des ions
qui disparaissent et de ceux qui apparaissent. Deux segments de droite, dont l'intersection donne $V_{e}$.
**Rédaction.** Avant l'équivalence. Verser $dn$ moles de $BaCl_{2}$ fait disparaître $dn$ moles de $SO_{4}^{2-}$
(le baryum étant instantanément consommé) et apparaître $2dn$ moles de $Cl^{-}$. La variation de
conductivité est donc proportionnelle à

$2\lambda^{\circ}(Cl^{-}) - \lambda^{\circ}(SO_{4}^{2-}) = 2 \times 7,6 - 16,0 = 15,2 - 16,0 = -0,8 < 0.$

La conductivité décroît donc, mais très faiblement : la pente est presque nulle.
Après l'équivalence. Il n'y a plus de sulfate à précipiter : les ions $Ba^{2+}$ et $Cl^{-}$ versés s'accumulent
tous les deux. La variation est proportionnelle à

$\lambda^{\circ}(Ba^{2+}) + 2\lambda^{\circ}(Cl^{-}) = 12,7 + 15,2 = +27,9 \gg 0,$

soit une croissance forte, environ $35$ fois plus raide en valeur absolue que la décroissance initiale.

Valeurs numériques indicatives (en négligeant la dilution, avec $V_{0} = 100$ mL, $n_{0}(SO_{4}^{2-}) =$
$4,75 \times 10^{-4}$ mol, donc $[SO_{4}^{2-}]_{0} = [Mg^{2+}]_{0} = 4,75 mol \cdot m^{-3}$) : $\sigma(0) = 4,75(10,6 + 16,0) \simeq 1,26 \times$
$10^{2} mS \cdot m^{-1}$, $\sigma(V_{e}) = 4,75\times10,6+9,50\times7,6 \simeq 1,23\times10^{2} mS \cdot m^{-1}$, et $\sigma(2V_{e}) \simeq 2,6\times10^{2} mS \cdot m^{-1}$.

$250 a^{vant} é^{quivalence}$ **:** $p^{ente} \propto 2^{\lambda Cl} -^{\lambda SO_{4}} < 0$
**après équivalence : pente** $\propto \lambda Ba + 2\lambda Cl > 0$
$1$)
$-$
$m 200$
$\cdot$
$S$
$m$ (
$\sigma 150$
**équivalence :** $Ve = 9,50$ **mL**

$100$
0 2 4 6 8 $V_{e}$ 12 14 16 18
$V$ versé de $BaCl_{2}$ (mL)

**Figure 6** – Allure du suivi conductimétrique : décroissance très faible jusqu'à l'équivalence, puis
forte croissance. L'équivalence se repère à l'intersection des deux droites, prolongées si besoin (pointillés).

Deux segments de droite : quasi-plateau légèrement décroissant,
puis rupture de pente franche et montée raide; $V_{e}$ à l'intersection.

$\square$

**Commentaire du correcteur.** C'est la question de savoir-faire la plus discriminante de la
partie A3. Ce qui est attendu : (i) la formule $\sigma = \sum\lambda_{i}^{\circ}[X_{i}]$ citée; (ii) le calcul des deux pentes à
partir du tableau de données — sans lui, on ne peut pas savoir que la première branche descend
plutôt qu'elle ne monte, car $2 \times 7,6$ et $16,0$ sont très proches; (iii) le tracé en deux segments de
droite (l'énoncé autorise à négliger la dilution, donc les branches sont rigoureusement affines); (iv)
la détermination de $V_{e}$ par intersection des prolongements, jamais par le « point d'inflexion » ou par
une dérivée, méthodes propres à la pH-métrie. Erreur fréquente : dessiner un minimum arrondi au
voisinage de l'équivalence — c'est ce qu'on observe expérimentalement, mais dans le modèle proposé
la rupture est anguleuse, et de toute façon on n'exploite jamais les points proches de l'équivalence.

**Question A3.6**

dan **S** s **t** $1$ **r** $0$ **a**$,$ **t** $0$ **é** m **gi** L **e.** dRee $S$ mon $\rightarrow$ tercolanccehnatîrnaetidoens ddielu $S$ tion $\rightarrow$ s :céoqnucievnatlreantcieondadnes $SS_{2} \rightarrow$ parquleanfaticttéeudre $2$ su $0$ l.faLt'eajporuétlevdéees
$1 1 0$
$90$ mL d'eau ne change aucune quantité de matière.
**Rédaction.** Relation à l'équivalence. À l'équivalence, les réactifs ont été introduits dans les
proportions stœchiométriques ( $1 : 1$) :

$n(Ba^{2+})_{versé} = n(SO_{4}^{2-})_{initial dans S2} =\Rightarrow C V_{e} = n(SO_{4}^{2-})_{S2}.$

Numériquement,

$n(SO_{4}^{2-})_{S2} = 5,00 \times 10^{-2} \times 9,50 \times 10^{-3} = 4,75 \times 10^{-4} mol.$

De $S_{2}$ à $S_{1}$. La solution $S_{2}$ a été obtenue en ajoutant $90$ mL d'eau distillée à $10,0$ mL de $S_{1}$ : l'ajout
d'eau ne modifie pas la quantité de matière de sulfate. Donc les $10,0$ mL de $S_{1}$ contenaient déjà

$4,75 \times 10^{-4}$ mol, d'où

$[SO_{4}^{2-}]_{S1} = \frac{4,75 \times 10^{-4}}{10,0 \times 10^{-3}} = 4,75 \times 10^{-2} mol \cdot L^{-1}.$

De $S_{1}$ à $S_{0}$. $S_{1}$ résulte d'une dilution par $20$ de $S_{0}$, donc $[SO^{2-}]_{S} = 20 \times [SO_{4}^{2-}]_{S1}$ :
$\frac{4 0}{[SO^{2-}] = 20 \times 4,75 \times 10^{-2} = 0,950 mol \cdot L^{-1}}$

$4 S0$
$\square$

**Commentaire du correcteur.** L'énoncé insiste : « en expliquant soigneusement la démarche
». Les points sont donc autant sur le raisonnement que sur le nombre. Deux pièges sont tendus.
(i) L'ajout de $90$ mL d'eau : il ne faut pas le compter comme une dilution supplémentaire dans le
calcul de $n$; il ne sert qu'à immerger correctement la cellule conductimétrique (et à limiter l'effet de
dilution par le titrant). Un candidat qui multiplie encore par $10$ trouve $9,50 mol \cdot L^{-1}$, une valeur
absurde (supérieure à la solubilité). (ii) La stœchiométrie $1 : 1$ : le baryum est apporté par $BaCl_{2}$,
dont la concentration $C$ est celle du sel, donc celle des ions $Ba^{2+}$ (et non des $Cl^{-}$, deux fois plus
concentrés). Confondre les deux introduit un facteur $2$.

**Question A3.7**

**Stratégie.** Convertir la concentration molaire en concentration massique par la masse molaire
de $MgSO_{4}$, puis rapporter à la masse d'un litre de solution obtenue grâce à la masse volumique
$\rho = 1,10 g \cdot mL^{-1}$.

**Rédaction.** Masse molaire du sulfate de magnésium :

$M(MgSO_{4}) = 24,3 + 32,0 + 4 \times 16,0 = 120,3 g \cdot mol^{-1}.$

La solution étant électriquement décrite par le sel $MgSO_{4}$, on a $n(MgSO_{4}) = n(SO_{4}^{2-})$. Raisonnons
sur $1,00$ L de $S_{0}$ :

$m(MgSO_{4}) = 0,950 \times 120,3 = 114 g, m($ solution$) = \rho V = 1,10 \times 1000 = 1,10 \times 10^{3} g.$

Le pourcentage massique vaut donc

$w = \frac{m(MgSO_{4})}{m(solution)} = \frac{114}{1,10 \times 10^{3}} = 0,104, w \simeq 10,4 \%$ en masse

Vérification sur l'échantillon de $100$ g. Son volume est $V = m/\rho = 100/1,10 = 90,9$ mL; il contient
$n = 0,950 \times 90,9 \times 10^{-3} = 8,63 \times 10^{-2}$ mol de $MgSO_{4}$, soit $m = 8,63 \times 10^{-2} \times 120,3 = 10,4$ g pour
$100$ g de solution : on retrouve bien $10,4 \%$.
Commentaire. La valeur obtenue est en excellent accord avec l'estimation de $10 \%$ annoncée
en introduction : le protocole (dilution au $1/20$, titrage conductimétrique par précipitation) valide
donc le modèle d'un océan à environ $10 \%$ de $MgSO_{4}$. À titre de comparaison, la salinité des océans
terrestres est de $3,5 \%$ : l'océan de Ganymède serait donc environ trois fois plus concentré en sels,
ce qui est cohérent avec le rôle attendu de ces sels — l'abaissement cryoscopique qu'ils provoquent
aide à maintenir l'eau liquide malgré le froid, et leur présence augmente la conductivité électrique de
l'océan, propriété que la mission Juice exploitera par sondage magnétique pour confirmer l'existence
même de cet océan. $\square$

seirqrue **C** uer **o**:s **m** iclo **m** fûatu **e** e **n** tu **t** lsa **a** es **i** m **r**: **e** ads **d** isv **u** eisve **c** or **o** lpu **r** a **r** m **e** ri **c** q $1$ **t** u $0$ **e** $0$ e **u** $0$ d **r** ge**.** aLlauasldoieilffiuutcdiouenlt $1$,é $1$ d $0$ eo $0$ sntgnlée(eopndaatsrnsoasuglve'éecn $1$ oo $1$ nn$,$ cc $4$ eén $\%$ tpr,raéetcniiosonéumb $\rightarrow$ elinaptnotpuoqruucreencltaealsago.elDumteiauosnx-

est plus dense que l'eau); et utiliser $M(SO_{4}^{2-}) = 96,0 g \cdot mol^{-1}$ au lieu de $M(MgSO_{4})$, ce qui donne
$8,3 \%$ — l'énoncé demande bien le pourcentage en sulfate de magnésium. Sur le commentaire, il faut
au minimum confronter à la valeur de $10 \%$ annoncée; la remarque sur les chiffres significatifs (trois,
cohérents avec la verrerie jaugée et les données) est appréciée.

## Partie B1. Étude du mélange d'ergols utilisé pour la propulsion

Les ergols hypergoliques sont le tétraoxyde de diazote $N_{2}O_{4}$ (NTO, comburant) et la monométhylhydrazine $CH_{3}-NH-NH_{2}$ (MMH, combustible), stockés dans des réservoirs de titane. Réaction
de combustion :

$4 CH_{3}NHNH_{2(g)} + 5 N_{2}O_{4(g)} = 9 N_{2(g)} + 12 H_{2}O_{(g)} + 4 CO_{2(g)}$ réaction (1)$.$

**Question B1.1**

**Stratégie.** La configuration électronique donne directement la période (plus grand nombre quantique principal occupé), le bloc (sous-couche en cours de remplissage) et la colonne (nombre d'électrons de valence pour le bloc $d$). Les ions usuels s'obtiennent par départ des électrons de valence, en
visant une configuration stable.
**Rédaction.** La configuration donnée est $1s^{2} 2s^{2} 2p^{6} 3s^{2} 3p^{6} 4s^{2} 3d^{2}$, soit $Z = 2 + 2 + 6 + 2 + 6 +$
$2 + 2 = 22$ électrons : l'atome étant neutre, $Z = 22$.
— **Période** : le plus grand nombre quantique principal occupé est $n = 4$, donc le titane appartient
à la $4^{e}$ **période** ( $4^{e}$ ligne).
— **Bloc** : la sous-couche en cours de remplissage est $3d$ (partiellement remplie), donc le titane est
un **élément de transition, bloc** $d$.
— **Colonne** : dans le bloc $d$, le numéro de colonne est le nombre total d'électrons de valence, ici
$4s^{2}3d^{2}$ soit $2 + 2 = 4$ : **colonne 4** (groupe IV B, sous le zirconium et l'hafnium).
— **Électrons de valence** : ce sont les électrons de la couche externe $n = 4$ et ceux de la sous-couche
$d$ incomplète, soit $4s^{2}3d^{2}$ : **4 électrons de valence**.
— **Ions usuels** : en perdant ses $4$ électrons de valence, le titane atteint la configuration du gaz
noble argon $[Ar] = 1s^{2}2s^{2}2p^{6}3s^{2}3p^{6}$ : c'est l'ion $Ti^{4+}$, le plus stable. En n'en perdant que trois,
il donne $Ti^{3+}$, de configuration $[Ar]3d^{1}$, également courant (solutions violettes).

$4^{e}$ période, colonne 4, bloc $d ; 4$ électrons de valence $; Ti^{3+}$ et $Ti^{4+}$

$\square$

**Commentaire du correcteur.** Le piège est l'ordre d'écriture : la configuration est donnée par
énergies croissantes ( $4s$ avant $3d$, règle de Klechkowski), mais c'est le $n$ maximal — et non la dernière
sous-couche écrite — qui fixe la période. Deuxième piège : compter $2$ électrons de valence (les seuls
$4s$); dans le bloc $d$, les électrons $d$ incomplets sont des électrons de valence, sans quoi le titane
serait dans la colonne du calcium. Enfin, justifier $Ti^{4+}$ par la configuration de gaz noble atteinte est
exactement le type d'argument attendu par le mot « en le justifiant ».

**Question B1.2**

**Stratégie.** Méthode systématique : compter les électrons de valence de chaque atome, en déduire
le nombre total de doublets, placer les liaisons imposées par la formule semi-développée, compléter
les octets par des doublets non liants, puis vérifier les charges formelles.
**Rédaction.** NTO, $O_{2}N-NO_{2}$. Électrons de valence : $N$ ( $Z = 7$, $2s^{2}2p^{3}$) en apporte $5$, $O$ ( $Z = 8$,
$2s^{2}2p^{4}$) en apporte $6$. Total : $2\times5+4\times6 = 34$ électrons, soit $17$ doublets. La formule semi-développée
impose une liaison $N-N$ et deux liaisons $N-O$ par azote. Un azote ne peut former que quatre
liaisons (pas de sous-couche $d$ accessible en deuxième période) : chaque groupe $NO_{2}$ comporte donc
une liaison double $N=O$ et une liaison simple $N-O^{-}$, l'azote portant alors une charge formelle $+1$
(quatre liaisons, aucun doublet non liant) et l'oxygène simplement lié une charge $-1$ (une liaison,
trois doublets non liants). La molécule est globalement neutre.
MMH, $CH_{3}-NH-NH_{2}$. Électrons de valence : $C$ en apporte $4$, chaque $N 5$, chaque $H 1$. Total :
$4+2\times5+6\times1 = 20$ électrons, soit $10$ doublets. La formule semi-développée impose $8$ liaisons simples,

donc $8$ doublets liants (trois $C-H$, une $C-N$, une $N-N$ et trois $N-H$, soit $3 + 1 + 1 + 3 = 8$) :
il reste $10 - 8 = 2$ doublets non liants, un sur chaque azote. Tous les atomes respectent la règle de
l'octet (duet pour $H$) et aucune charge formelle n'apparaît.

$O O H$

$\oplus \oplus$
$N N H C N N H$

$\ominus O O \ominus H H H$

NTO : $O_{2}N-NO_{2}$ MMH : $CH_{3}-NH-NH_{2}$

**Figure 7** – Schémas de Lewis du tétraoxyde de diazote (charges formelles $+1$ sur chaque azote, $-1$
sur un oxygène de chaque groupe) et de la monométhylhydrazine (un doublet non liant par azote,
aucune charge formelle).

NTO : $17$ doublets, deux $N^{+}$ et deux $O^{-}$

MMH : $10$ doublets, un doublet non liant par azote

$\square$

**Commentaire du correcteur.** Le NTO est la structure la plus souvent ratée du sujet. Deux
fautes majeures : donner cinq liaisons à l'azote (deux doubles $N=O$ plus la liaison $N-N$), ce qui
viole la règle de l'octet pour un élément de la deuxième période; et oublier les charges formelles, alors
qu'elles sont ici indispensables — c'est précisément d'elles que découlera l'explication demandée en
B1.4. On peut mentionner que chaque groupe $NO_{2}$ possède deux formules mésomères équivalentes
(la charge $-1$ pouvant être portée par l'un ou l'autre oxygène), donc que les deux liaisons $N-O$ sont
en réalité identiques : cette remarque est valorisée. Pour la MMH, l'erreur classique est d'oublier
les doublets non liants des azotes, qui font pourtant de cette molécule un bon nucléophile — ce qui
resservira en B3.

**Question B1.3**

**Stratégie.** Appliquer la méthode VSEPR : compter autour de chaque azote le nombre de directions $X$ (atomes liés, une liaison double comptant pour une seule direction) et de doublets non
liants $E$, écrire le type $AX_{n}E_{m}$ et en déduire la figure de répulsion.
**Rédaction.** NTO. Autour de chaque azote : trois atomes liés (deux oxygènes, un azote) et aucun
doublet non liant, puisque l'azote y est chargé $+1$ et engage ses quatre liaisons. Le type VSEPR est
donc $AX_{3}E_{0}$ : les trois directions de liaison se repoussent en s'écartant au maximum dans un plan,
ce qui donne une géométrie **triangulaire plane**, d'angles voisins de $120^{\circ}$. La liaison double, plus
répulsive, referme légèrement l'angle $O-N-N$ opposé.

MMH. Autour de chaque azote : trois atomes liés ( $C$, $N$, $H$ pour l'azote central; $N$ et deux $H$
pour l'azote terminal) et un doublet non liant. Le type est $AX_{3}E_{1}$ : les quatre entités se repoussent
selon un tétraèdre, mais la géométrie de la molécule ne retient que les atomes, d'où une géométrie
**pyramidale à base triangulaire**. Le doublet non liant, plus encombrant qu'une liaison, referme
les angles en dessous de la valeur tétraédrique : $\widehat{XNY} \simeq 107^{\circ}$ au lieu de $109,5^{\circ}$.

NTO : $AX_{3}E_{0} \Rightarrow$ triangulaire plane $(\simeq 120^{\circ}) ;$ MMH : $AX_{3}E_{1} \Rightarrow$ pyramidale $(\simeq 107^{\circ})$

$\square$

$O$

$\circ$ **doublet non liant**
$120$
$N N$

$O N$
$C N$
$H$
**NTO :** $AX_{3}E_{0}$**, plan MMH :** $AX_{3}E_{1}$**, pyramidale**

**Figure 8** – Géométries VSEPR autour de l'azote : triangulaire plane dans le NTO (pas de doublet
non liant), pyramidale dans la MMH (un doublet non liant qui referme les angles).

**Commentaire du correcteur.** La question dit « justifier », donc la mention du type $AX_{n}E_{m}$
et de la règle de répulsion maximale est obligatoire : donner la géométrie sans le raisonnement ne
rapporte presque rien. Le piège spécifique du NTO est de compter la liaison double comme deux
directions, ce qui conduirait à un $AX_{4}$ tétraédrique — faux : en VSEPR, une liaison multiple compte
pour une seule direction. Le piège de la MMH est de répondre « tétraédrique » : le tétraèdre décrit la
figure de répulsion des quatre doublets, pas la géométrie des atomes, qui est pyramidale. Une copie
qui distingue explicitement ces deux mots gagne le point.

**Question B1.4**

**Stratégie.** Comparer les deux liaisons $N-N$ : dans les deux cas il s'agit d'une liaison simple,
donc l'écart doit s'expliquer par l'environnement électronique. Le point décisif est la présence des
charges formelles $+1$ dans le NTO, identifiées en B1.2.
**Rédaction.** Dans la MMH, la liaison $N-N$ (143 pm) est une liaison simple ordinaire entre deux
azotes neutres, comparable à celle de l'hydrazine ( $145$ pm) : c'est la valeur « de référence ».
Dans le NTO, la même liaison mesure $178$ pm, soit $35$ pm ( $24 \%$) de plus. Deux effets, liés,
l'expliquent :
— Répulsion électrostatique. Le schéma de Lewis montre que chaque azote du NTO porte une
charge formelle $+1$. Les deux atomes reliés par la liaison $N-N$ sont donc tous les deux chargés
positivement : ils se repoussent, ce qui allonge et affaiblit la liaison. Rien de tel dans la MMH,
où les deux azotes sont neutres.
— Délocalisation. Dans chaque groupe $NO_{2}$, le doublet de l'azote est mobilisé par la mésomérie
avec les deux oxygènes; la densité électronique est attirée par les oxygènes très électronégatifs,
appauvrissant la région internucléaire de la liaison $N-N$, qui s'en trouve d'autant plus faible
(énergie de liaison de l'ordre de $60 kJ \cdot mol^{-1}$ seulement, contre environ $160 kJ \cdot mol^{-1}$ pour
l'hydrazine).

Dans le NTO, les deux azotes portent une charge formelle $+ 1 :$
leur répulsion électrostatique allonge la liaison $N-N$

Conséquence pratique. Cette liaison très longue et très fragile se rompt facilement, ce qui explique
que le NTO se dissocie spontanément en deux radicaux $NO_{2}$ et qu'il soit un comburant si réactif :
c'est la clé du caractère hypergolique du couple NTO/MMH, qui s'enflamme au simple contact, sans
allumeur — propriété capitale pour un moteur devant se rallumer plus de vingt-cinq fois après des
années de voyage. $\square$

**Commentaire du correcteur.** Question ouverte (« proposer une explication ») donc généreuse, à condition que l'argument soit fondé sur les schémas de Lewis de la question précédente. Les
mauvaises réponses invoquent une différence d'ordre de liaison (« la liaison est double dans la MMH

») : c'est faux, les deux sont simples. L'argument d'encombrement stérique (les $NO_{2}$ seraient plus
volumineux que $H$ et $CH_{3}$) est acceptable comme argument secondaire, mais insuffisant seul : c'est
bien la répulsion entre charges formelles positives qui est attendue. Relier le résultat à l'hypergolie
est un vrai plus, car cela montre qu'on a compris pourquoi le sujet pose la question.

**Question B1.5**

**Stratégie.** Écrire que le mélange est stœchiométrique, c'est-à-dire que les quantités de matière
sont dans le rapport des coefficients ( $4$ MMH pour $5$ NTO), puis traduire cette contrainte en masses
à l'aide des masses molaires et de la masse totale.
**Rédaction.** Masses molaires :

$M(MMH) = M(CH_{6}N_{2}) = 12,0 + 6 \times 1,0 + 2 \times 14,0 = 46,0 g \cdot mol^{-1},$

$M(NTO) = M(N_{2}O_{4}) = 2 \times 14,0 + 4 \times 16,0 = 92,0 g \cdot mol^{-1}.$

Les proportions étant stœchiométriques, il existe $x$ tel que $n(MMH) = 4x$ et $n(NTO) = 5x$. La
masse totale s'écrit

$m_{tot} = 4xM(MMH) + 5xM(NTO) = x(4 \times 46,0 + 5 \times 92,0) = 644x ($ en $g \cdot mol^{-1} \times mol),$

d'où, avec $m_{tot} = 3650 kg = 3,650 \times 10^{6}$ g,

$x = \frac{3,650 \times 10^{6}}{644} = 5,668 \times 10^{3} mol.$

Les masses embarquées valent alors

$m(MMH) = 4xM(MMH) = 4 \times 5,668 \times 10^{3} \times 46,0 = 1,043 \times 10^{6} g,$

$m(NTO) = 5xM(NTO) = 5 \times 5,668 \times 10^{3} \times 92,0 = 2,607 \times 10^{6} g,$

soit
$3 3$
$\frac{m(MMH) \simeq 1,04 \times 10 kg et m(NTO) \simeq 2,61 \times 10 kg}{43 + 2607 = 3650 kg, conforme à l'énoncé. En fractions massi}$

Vérification : $10$ ques, le mélange
contient $28,6 \%$ de MMH pour $71,4 \%$ de NTO, soit un rapport de mélange (mixture ratio)
$m(NTO)/m(MMH) = 2,5$, valeur classique pour ce couple d'ergols. $\square$

**Commentaire du correcteur.** Erreur numéro un : partager la masse totale selon les coefficients
stœchiométriques ( $4/9$ et $5/9$), c'est-à-dire confondre proportions molaires et massiques. Erreur
numéro deux : oublier que la MMH et le NTO n'ont pas la même masse molaire, et donc que le
NTO, deux fois plus lourd et en excès stœchiométrique, représente les trois quarts de la masse
embarquée. La vérification finale (somme égale à $3650$ kg) coûte une ligne et sécurise entièrement la
question; la donner est le réflexe d'une copie sûre d'elle.

**Question B1.6**

**Stratégie.** Calculer l'enthalpie standard de réaction par la loi de Hess à partir des enthalpies
standard de formation, puis multiplier par l'avancement final de la combustion totale, déduit de la
question précédente. Justifier l'usage de $\Delta_{r}H^{\circ}$ à $3000 \circ$ C par l'approximation d'Ellingham.

**Rédaction.** Enthalpie standard de réaction. La loi de Hess donne

$\Delta_{r}H^{\circ} = \sum_{i}\nu_{i} \Delta_{f}H_{i}^{\circ} = \bigl[9\Delta_{f}H^{\circ}(N_{2}) + 12\Delta_{f}H^{\circ}(H_{2}O) + 4\Delta_{f}H^{\circ}(CO_{2})\bigr]$

$- \bigl[4\Delta_{f}H^{\circ}(MMH) + 5\Delta_{f}H^{\circ}(NTO)\bigr].$

Numériquement :

$\Delta_{r}H^{\circ} = \bigl[9 \times 0 + 12 \times (-242) + 4 \times (-394)\bigr] - \bigl[4 \times 95 + 5 \times 11\bigr] = (-2904 - 1576) - (380 + 55),$

$\Delta_{r}H^{\circ} = -4480 - 435 = -4915 kJ \cdot mol^{-1}.$

La réaction est fortement **exothermique**, comme attendu d'une combustion.
Avancement final. La combustion étant totale et le mélange stœchiométrique, aucun réactif ne
subsiste. D'après B1.5, $n(MMH) = 4x$ avec $x = 5,668 \times 10^{3}$ mol, et la réaction consomme $4$ mol de
MMH par mole d'avancement :

$\xi_{f} = \frac{n(MMH)}{4} = x = 5,668 \times 10^{3} mol \bigl($ on vérifie aussi $\xi_{f} = n(NTO)/5 = x\bigr).$

Énergie thermique dégagée. La combustion se déroulant en régime monobare, le transfert thermique
reçu par le milieu extérieur est l'opposé de $\Delta H = \xi_{f} \Delta_{r}H^{\circ}$ (approximation d'Ellingham : $\Delta_{r}H^{\circ}$
indépendante de la température, donc utilisable à $3000 \circ$ C) :

$Q_{dégagée} = \vert\xi_{f} \Delta_{r}H^{\circ}\vert = 5,668 \times 10^{3} \times 4915 = 2,786 \times 10^{7} kJ,$

$10$
$\frac{Q_{dégagée} \simeq 2,8 \times 10 J = 28 GJ}{nte environ 7,6 MJ par kilogramme}$

Ordre de grandeur. Cela représe d'ergols, soit l'équivalent énergétique d'environ $6$ tonnes de TNT, ou encore la consommation électrique annuelle de deux à trois
foyers français — libérée ici en quelques minutes cumulées de poussée. $\square$

**Commentaire du correcteur.** L'énoncé exige « en détaillant la démarche » : trois étapes
doivent apparaître nettement (loi de Hess, avancement final, produit des deux). Les erreurs récurrentes : (i) oublier de multiplier par l'avancement et rendre $-4915 kJ \cdot mol^{-1}$ comme réponse, ce
qui n'est pas une énergie; (ii) prendre $\xi_{f} = n(MMH)$ au lieu de $n(MMH)/4$, soit un facteur $4$; (iii)
confondre le signe : $\Delta_{r}H^{\circ} < 0$ mais l'énergie dégagée est positive, il faut donc répondre en valeur
absolue en le disant. Deux points de rigueur sont valorisés : mentionner que l'eau est prise à l'état
gazeux (d'où une valeur inférieure à celle qu'on obtiendrait avec l'eau liquide) et invoquer explicitement l'approximation d'Ellingham pour justifier l'emploi de données à $298$ K dans une chambre à
$3273$ K.
## Partie B2. Étude de la tuyère du moteur-fusée principal

Le gaz issu de la réaction (1) est injecté à $T_{e} = 3385$ K dans la tuyère. Données : $R =$
$8,31 J \cdot K^{-1} \cdot mol^{-1}$, $M = 25,8 g \cdot mol^{-1}$, $\gamma = 1,3$, débit massique $D_{m} = 0,141 kg \cdot s^{-1}$, poussée
attendue $425$ N.

détente : conversion enthalpie $\rightarrow$ énergie cinétique

col $Ts \ll Te$, $cs \gg ce$
chambre de $Te = 3385$ K
combustion $ce$ faible
gaz expulsés

poussée $F$

**Figure 9** – Tuyère convergente-divergente : le gaz chaud et lent entre à gauche, se détend et sort
froid et rapide à droite; la poussée sur la sonde est la réaction à l'éjection.

**Question B2.1**

**Stratégie.** Question de cours : énoncer les hypothèses microscopiques du modèle du gaz parfait,
puis donner l'équation d'état.
**Rédaction.** Le modèle du gaz parfait repose sur les hypothèses suivantes :
— le gaz est constitué de particules en mouvement désordonné permanent (agitation thermique),
dont la répartition des vitesses est isotrope ;
— les particules sont assimilées à des points matériels : leur volume propre est négligeable devant
le volume offert au gaz (gaz dilué);
— les particules n'exercent aucune interaction à distance les unes sur les autres : il n'y a d'interaction
que lors des chocs, supposés ponctuels et élastiques (et sur les parois);
— il en résulte que l'énergie interne du gaz est purement cinétique et ne dépend que de la température (première loi de Joule), ce qui est cohérent avec l'expression fournie $U = nRT/(\gamma - 1)$.

L'équation d'état s'écrit
$pV = nRT$

avec $p$ la pression (Pa), $V$ le volume ( $m^{3}$), $n$ la quantité de matière (mol), $R = 8,31 J \cdot K^{-1} \cdot mol^{-1}$
et $T$ la température absolue (K). $\square$

**Commentaire du correcteur.** Question de récitation, donc à traiter vite mais complètement :
les deux hypothèses essentielles sont l'absence d'interactions à distance et le volume propre négligeable; les omettre au profit de généralités sur l'agitation thermique fait perdre l'essentiel. Erreur
de vocabulaire fréquente : écrire $pV = nRT$ avec $T$ en degrés Celsius, ou nommer $R$ « constante
de Boltzmann ». La remarque sur la première loi de Joule, qui justifie l'expression de $U$ donnée par
l'énoncé, est un lien pertinent avec la question suivante.

**Question B2.2**

**Stratégie.** Partir de la définition $H = U + pV$ et remplacer $pV$ par $nRT$.
**Rédaction.** Par définition de l'enthalpie, $H = U + pV$ . Pour un gaz parfait, $pV = nRT$ et
l'énoncé donne $U = \frac{nRT}{\gamma - 1}$. Donc

$H = \frac{nRT}{\gamma - 1} + nRT = nRT \bigl(\frac{1}{\gamma - 1} + 1\bigr) = nRT \frac{1 + \gamma - 1}{\gamma - 1},$

$H = \frac{\gamma}{\gamma - 1} nRT$

On vérifie que $H$, comme $U$, ne dépend que de $T$ : c'est la deuxième loi de Joule, valable pour tout
gaz parfait. $\square$

**Commentaire du correcteur.** Deux lignes de calcul sans piège, à condition de ne pas se
tromper dans la mise au même dénominateur. Le seul risque est d'écrire $H = U +pV$ avec $pV = RT$
(oubli de $n$). Signaler la deuxième loi de Joule montre qu'on a compris pourquoi cette expression
sera utilisable plus loin sous la forme $\Delta h = c_{P} \Delta T$, quelles que soient les variations de pression dans
la tuyère — point crucial en B2.5.

**Question B2.3**

**Stratégie.** Rappeler la définition $C_{P} = (\partial H/\partial T)_{p}$, dériver l'expression précédente, puis diviser
par la masse $m = nM$ pour obtenir la grandeur massique.

**Rédaction.** Définition. La capacité thermique à pression constante d'un système est la dérivée
partielle de son enthalpie par rapport à la température, à pression constante :

$C_{P} = \bigl(\frac{\partial H}{\partial T}\bigr)_{p} (J \cdot K^{-1}),$

c'est-à-dire l'énergie qu'il faut fournir sous forme de transfert thermique, à pression constante, pour
élever la température du système de un kelvin.
Application au gaz parfait. $H$ ne dépendant que de $T$ (deuxième loi de Joule), la dérivée partielle
est une dérivée totale :
$C_{P} = \frac{dH}{dT} = \frac{\gamma}{\gamma - 1} nR.$

Grandeur massique. La capacité thermique massique est $c_{P} = C_{P}/m$ avec $m = nM$ la masse du gaz
( $M$ masse molaire) :
$c_{P} = \frac{1}{nM} \frac{\gamma}{\gamma - 1} nR, c_{P} = \frac{1}{M} \frac{\gamma}{\gamma - 1} R$

ce qui est bien l'expression demandée. On vérifie l'homogénéité :

$\frac{[R]}{[M]} = \frac{J \cdot K^{-1} \cdot mol^{-1}}{kg \cdot mol^{-1}} = J \cdot K^{-1} \cdot kg^{-1},$

unité correcte d'une capacité thermique massique. $\square$

**Commentaire du correcteur.** Le mot « définir » impose d'écrire la dérivée partielle à pression
constante : $C_{P} = dH/dT$ sans indice est incomplet pour un système quelconque, même si l'égalité
devient vraie pour un gaz parfait. Deuxième point de vigilance : ne pas confondre capacité molaire
( $C_{P,m} = \gamma R/(\gamma - 1)$, ici $36,0 J \cdot K^{-1} \cdot mol^{-1}$) et capacité massique (division supplémentaire par
$M$) : c'est la seconde qui interviendra dans le bilan enthalpique massique de B2.5. Le contrôle
d'homogénéité final est court et rassure le correcteur.

**Question B2.4**

**Stratégie.** Revenir à la définition physique de chacun des deux termes : le travail utile est celui
échangé avec les parties mobiles du dispositif, et $q$ est le transfert thermique avec les parois.
**Rédaction.** Travail utile nul. Dans le premier principe en système ouvert, le travail utile massique $w_{u}$ désigne le travail échangé entre le fluide et les parties mobiles du dispositif (pales d'une
turbine, piston d'un compresseur), à l'exclusion du travail des forces de pression d'admission et de
refoulement, déjà pris en compte dans les termes d'enthalpie. Or l'énoncé précise qu'une tuyère est
« un dispositif sans partie mobile » : le fluide n'a aucun organe avec lequel échanger un travail autre
que celui de transvasement. Donc $w_{u} = 0$.
Transfert thermique nul. L'écoulement est rapide : le temps de séjour du gaz dans la tuyère (de
l'ordre de la longueur divisée par la vitesse, soit quelques dixièmes de milliseconde) est très court
devant le temps caractéristique de diffusion thermique à travers les parois. Le gaz n'a donc pas le
temps d'échanger une quantité de chaleur significative avec la tuyère : l'évolution est adiabatique,
$q = 0$, comme le suppose l'énoncé.

$w_{u} = 0$ (aucune partie mobile) et $q = 0$ (écoulement rapide donc adiabatique)

$\square$

**Commentaire du correcteur.** Question de justification pure : le correcteur veut lire les mots
« pas de partie mobile » et « écoulement rapide devant les transferts thermiques ». Deux confusions
à éviter. (i) Dire que $w_{u} = 0$ « parce que le fluide ne travaille pas » : le fluide travaille au contraire
beaucoup, mais ce travail est celui des forces de pression de transvasement, contenu dans $\Delta h$. (ii)

Dire que $q = 0$ « parce que la tuyère est calorifugée » : elle ne l'est pas, elle est même refroidie
activement sur les gros moteurs; c'est la brièveté du séjour qui autorise l'hypothèse. Signaler que
cette hypothèse est approchée (les tuyères réelles perdent quelques pour cent d'énergie aux parois)
prépare la discussion de B2.6.

**Question B2.5**

**Stratégie.** Écrire le premier principe en système ouvert avec les deux termes nuls, expliciter
$\Delta h = c_{P}\Delta T$ et $\Delta e_{c} = (c_{s}^{2} - c_{e}^{2})/2$, puis appliquer les deux approximations autorisées par l'énoncé :
$T_{s} \ll T_{e}$ et $c_{e} \ll c_{s}$.

**Rédaction.** Avec $w_{u} = q = 0$, le premier principe en système ouvert s'écrit

$2 2$
$\Delta h + \Delta e_{m} = 0,$ soit $c_{P} (T_{s} - T_{e})+ \frac{c_{s} - c_{e}}{2} = 0,$

$\{ \Delta\}\{_{h} \} \{ \Delta\}_{e}\{_{c} \}$

l'énergie mécanique massique se réduisant ici à l'énergie cinétique massique (la variation d'altitude
est négligeable, et de toute façon absente de l'énoncé). On a utilisé $\Delta h = c_{P}\Delta T$, licite pour un gaz
parfait quelles que soient les variations de pression (deuxième loi de Joule).
Les approximations de l'énoncé, $T_{s} \ll T_{e}$ et $c_{s} \gg c_{e}$, permettent de négliger $T_{s}$ devant $T_{e}$ et $c_{e}^{2}$
devant $c_{s}^{2}$ :
$2 \sqrt{2c_{P} T_{e}}$
$-c_{P} T_{e} + \frac{c_{s}}{2} \simeq 0 =\Rightarrow c_{s} = .$

En remplaçant $c_{P}$ par l'expression de la question B2.3 :

$\surd$
$cs = \frac{2\gamma}{\gamma - 1} \frac{RT_{e}}{M}$

La formule s'interprète simplement : toute l'enthalpie massique disponible du gaz chaud est convertie
en énergie cinétique. Elle donne la vitesse d'éjection maximale théorique, atteinte pour une détente
complète jusqu'à température nulle — d'où l'intérêt d'une chambre la plus chaude possible ( $T_{e}$ grand)
et d'ergols produisant des gaz légers ( $M$ petit), ce qui explique le choix universel de l'hydrogène ou,
ici, d'un mélange riche en $H_{2}O$ et $N_{2}$. $\square$

**Commentaire du correcteur.** Question centrale de la partie B2, et la plus sanctionnée. Trois
exigences : (i) écrire $\Delta$ comme « valeur en sortie moins valeur en entrée » — l'inversion donne un
signe faux sous la racine et rend le résultat impossible; (ii) annoncer les deux approximations plutôt
que de les appliquer en silence, car l'énoncé les a explicitement préparées par les mentions $T_{s} \ll T_{e}$
et $c_{s} \gg c_{e}$ ; (iii) utiliser $c_{P}$ ( n travaille en enthalpie. Un candidat qui garde les
$\frac{et non c_{V} ), car o}{2c_{P}(T_{e} - T_{s}) + c^{2}}$
termes exacts et écrit $c_{s} = \surd e$ avant de simplifier fait la meilleure copie possible :
il montre d'où viennent les approximations.

**Question B2.6**

**Stratégie.** Application numérique en unités SI ( $M$ en $kg \cdot mol^{-1}$), puis $F = D_{m} c_{s}$, enfin comparaison avec la valeur de $425$ N et discussion des hypothèses qui expliquent l'écart.
**Rédaction.** Vitesse d'éjection. Avec $M = 25,8 g \cdot mol^{-1} = 2,58 \times 10^{-2} kg \cdot mol^{-1}$, $\gamma = 1,3$ et
$T_{e} = 3385$ K :

$c_{P} = \frac{1}{M} \frac{\gamma}{\gamma - 1}R = \frac{1}{2,58 \times 10^{-2}} \times \frac{1,3}{0,3} \times 8,31 = \frac{36,0}{2,58 \times 10^{-2}} \simeq 1,40 \times 10^{3} J \cdot kg^{-1} \cdot K^{-1},$

$\sqrt{2c_{P} T_{e}} \sqrt{9,45 \times 10^{6}}_{3} 3 -_{1}$
$c_{s} = = 2 \times 1,396 \times 10 \times 3385 = \surd \simeq 3,07 \times 10 m \cdot s .$

Poussée. $F = D_{m} c_{s} = 0,141 \times 3,07 \times 10^{3}$ :

$F \simeq 4,3 \times 10^{2} N (433 N)$

Comparaison. La valeur attendue est $425$ N : l'écart relatif vaut $(433 - 425)/425 \simeq 2 \%$, ce qui est
remarquablement faible pour un modèle aussi simple. Le modèle surestime légèrement la poussée,
ce qui est cohérent avec les approximations faites, toutes optimistes :
— on a négligé $T_{s}$ devant $T_{e}$, c'est-à-dire supposé une détente complète ; en réalité les gaz sortent à
quelques centaines de kelvins, si bien qu'une fraction de l'enthalpie n'est pas convertie en vitesse;
— l'écoulement n'est pas rigoureusement adiabatique : les parois de la tuyère sont refroidies, une
partie de l'énergie est évacuée ( $q < 0$);
— l'écoulement réel n'est ni parfaitement unidimensionnel ni sans frottement : la divergence du jet
en sortie et la viscosité du gaz dissipent une partie de l'énergie cinétique utile;
— le mélange gazeux à $3385$ K n'est pas un gaz parfait de $\gamma$ constant : il est partiellement dissocié,
et $\gamma$ comme $M$ varient le long de la détente;
— enfin, la poussée réelle comporte un terme de pression $(p_{s} - p_{0})A_{s}$ que le modèle ignore, et la
combustion n'est jamais totale à $100 \%$.
Ordre de grandeur associé. L'impulsion spécifique correspondante vaut $I_{sp} = c_{s}/g_{0} = 3070/9,81 \simeq$
$3,1 \times 10^{2}$ s, valeur tout à fait caractéristique des moteurs à ergols stockables NTO/MMH (environ
$320$ s en pratique), ce qui confirme la pertinence du modèle. $\square$

**Commentaire du correcteur.** Deux fautes numériques guettent : oublier de convertir $M$
en $kg \cdot mol^{-1}$ (on trouve alors $c_{s} \simeq 97 m \cdot s^{-1}$, absurde), et écrire $\gamma - 1 = 0,7$. Sur le fond, la
question demande de « formuler une ou des hypothèses pour expliquer l'éventuel écart » : il faut
donc citer au moins deux hypothèses du modèle et, mieux, préciser dans quel sens chacune biaise
le résultat — ici toutes vont dans le sens d'une surestimation, ce qui est cohérent avec $433 > 425$.
Une remarque honnête mérite d'être faite sur la copie : les données de la partie B2 annoncent le
mélange « $9 N_{2}$ ; $18 H_{2}O$; $4 CO_{2}$ », alors que la réaction (1) produit $12 H_{2}O$ (et l'équation est bien
équilibrée : $24$ H de part et d'autre). La masse molaire moyenne donnée le confirme : avec $12 H_{2}O$,
$M = (9\times28+12\times18+4\times44)/25 = 644/25 = 25,8 g \cdot mol^{-1}$, exactement la valeur de l'énoncé, alors
que $18 H_{2}O$ donnerait $24,3$. Il s'agit donc d'une coquille sans conséquence sur le calcul; l'énoncé
demandant explicitement de signaler ce qui semble être une erreur, le mentionner est valorisé.
## Partie B3. Étude de la synthèse de la monométhylhydrazine (MMH)

Deux voies sont comparées : la méthylation directe de l'hydrazine par le chlorométhane, et le
procédé Raschig (chloramine + méthylamine). Électronégativités de Pauling : $\chi(H) = 2,2$, $\chi(C) =$
$2,6$, $\chi(N) = 3,0$, $\chi(O) = 3,4$, $\chi(Cl) = 3,2$.

**Question B3.1**

**Stratégie.** La méthylation transfère un groupe $CH_{3}$ du chlorométhane à l'hydrazine; les ions
hydroxyde servent à neutraliser le proton libéré, ce qui rend la réaction totale. Équilibrer ensuite les
éléments et les charges.
**Rédaction.** L'hydrazine, nucléophile par ses doublets non liants, attaque le chlorométhane et
se substitue au chlorure; l'ion ammonium formé $CH_{3}-NH_{2}^{+}-NH_{2}$ est ensuite déprotoné par l'ion
hydroxyde. Le bilan s'écrit

$H_{2}N-NH_{2} + CH_{3}Cl + HO^{-} -\rightarrow CH_{3}-NH-NH_{2} + Cl^{-} + H_{2}O$

Vérification : à gauche comme à droite, $1$ C, $2$ N, $7$ H, $1$ Cl, $1$ O, et une charge globale $-1$. La
réaction est bien équilibrée en éléments et en charge. $\square$

**Commentaire du correcteur.** Le rôle des ions hydroxyde est le point noté : sans eux, le
produit obtenu serait le chlorhydrate $[CH_{3}NH_{2}NH_{2}]^{+},Cl^{-}$ et non la MMH libre. Une copie qui écrit
l'équation sans $HO^{-}$ ni $H_{2}O$ perd des points, alors même que l'énoncé mentionne « en présence
d'ions hydroxyde ». Vérifier l'équilibre des charges est ici indispensable, car les espèces ioniques sont
nombreuses.

**Question B3.2**

**Stratégie.** Justifier le choix $S_{N}2$ par la classe du substrat (halogénoalcane primaire, ici même un
dérivé du méthane) et par la stabilité (nulle) du carbocation qui interviendrait en $S_{N}1$; puis écrire
le mécanisme en une étape concertée avec les flèches courbes, suivi de l'étape acido-basique.
**Rédaction.** Nature du mécanisme. Le substrat est le chlorométhane, dont l'atome de carbone
porteur du groupe partant n'est lié à aucun groupe alkyle : c'est le cas extrême d'un halogénoalcane
primaire. Deux arguments concordants imposent le mécanisme limite $S_{N}2$ :
— Argument électronique : un mécanisme $S_{N}1$ passerait par le carbocation $CH_{3}^{+}$, qui ne bénéficie
d'aucun effet inductif donneur ni d'hyperconjugaison — c'est le carbocation le moins stable qui
soit. Cette voie est donc interdite.
— Argument stérique : le carbone est très peu encombré (trois hydrogènes seulement), ce qui facilite
l'approche dorsale du nucléophile.
De plus, le nucléophile (l'hydrazine, riche en doublets non liants) est bon et présent en concentration
élevée, ce qui favorise le processus bimoléculaire. La cinétique est alors d'ordre $1$ par rapport à
chaque réactif, donc globalement d'ordre $2$ : $v = k [CH_{3}Cl][N_{2}H_{4}]$.
Mécanisme. **Étape 1** (lente, déterminante, concertée) : le doublet non liant d'un azote de l'hydrazine attaque le carbone électrophile du côté opposé à la liaison $C-Cl$ (attaque dorsale, ou anti),
tandis que la liaison $C-Cl$ se rompt de façon hétérolytique en libérant l'ion chlorure. Le passage
par un état de transition pentacoordiné, où le carbone est plan et les trois hydrogènes « s'inversent
comme un parapluie », s'accompagne d'une inversion de Walden (ici sans conséquence stéréochimique, le carbone n'étant pas asymétrique).
**Étape 2** (rapide, acido-basique) : l'ion hydroxyde arrache le proton excédentaire de l'azote
devenu ammonium, libérant la MMH et l'eau.

attaque dorsale
$\delta_{+} H \delta_{-}$
$H_{2}N-N\cdot\cdot H_{2} C Cl l^{ent}\bigl[^{e}H_{2}N-NH_{2}-CH_{3}\bigr]^{+} + Cl^{-}$

$H$

$\bigl[H_{2}N-NH_{2}-CH_{3}\bigr]^{+} + HO^{-} r^{apide} CH_{3}-NH-NH_{2} + H_{2}O$

**Figure 10** – Mécanisme $S_{N}2$ : étape concertée d'attaque dorsale du nucléophile avec départ simultané du nucléofuge, puis déprotonation rapide par $HO^{-}$.

$S_{N}2$ : substrat méthylique, carbocation $CH_{3}^{+}$ impossible;

une seule étape concertée, cinétique d'ordre $2$

$\square$

**Commentaire du correcteur.** Le mécanisme se note sur la forme autant que sur le fond :
flèches courbes partant d'un doublet (celui de l'azote, celui de la liaison $C-Cl$) et pointant vers un
atome ou une liaison, jamais l'inverse; charges et doublets non liants représentés; les deux étapes

distinguées. Erreurs fréquentes : oublier l'étape acido-basique finale, ce qui laisse un produit chargé
incompatible avec l'équation de B3.1; faire attaquer $HO^{-}$ sur le carbone (ce serait une réaction
parasite d'hydrolyse, réelle mais non demandée); et invoquer la « stabilité du carbocation primaire
», qui n'existe pas ici — c'est un carbocation méthylique, encore moins stable.

**Question B3.3**

**Stratégie.** Une seconde méthylation ajoute un $CH_{3}$ à la MMH; il n'y a que deux sites possibles
(l'azote déjà méthylé ou l'autre), d'où deux isomères de position.
**Rédaction.** La MMH possède deux azotes nucléophiles : une seconde méthylation peut donc se
produire sur l'un ou l'autre, ce qui donne les deux isomères de position de la diméthylhydrazine, de
formule brute commune $C_{2}H_{8}N_{2}$ :

1,1-diméthylhydrazine (UDMH) : $(CH_{3})_{2}N-NH_{2}$ (les deux méthyles sur le même azote)

1,2-diméthylhydrazine : $CH_{3}-NH-NH-CH_{3}$ (un méthyle sur chaque azote)

$\square$

$CH_{3} H CH_{3} CH_{3}$

$N N N N$

$CH3 H H H$

**1,1-diméthylhydrazine (UDMH) 1,2-diméthylhydrazine**

**Figure 11** – Les deux isomères de position de la diméthylhydrazine, tous deux utilisés comme
propergols.

**Commentaire du correcteur.** Question courte, deux erreurs possibles : proposer des formules
de brutes différentes (donc des isomères de constitution qui ne sont pas des isomères de position,
par exemple l'éthylhydrazine $CH_{3}CH_{2}-NH-NH_{2}$ — c'en est pourtant bien un, mais il ne provient
pas d'une seconde méthylation); ou n'en donner qu'un. Écrire la formule semi-développée, comme
l'exige l'énoncé, et non une formule topologique ou brute, fait partie de la consigne.

**Question B3.4**

**Stratégie.** Attribuer les doublets de chaque liaison à l'atome le plus électronégatif, en comptant
$+1$ par doublet cédé et $-1$ par doublet capté, et $0$ pour une liaison entre atomes identiques. Comparer
ensuite les nombres d'oxydation de part et d'autre de la réaction (3).
**Rédaction.** Réaction (3) : $ClO^{-} + NH_{3} = NH_{2}Cl + HO^{-}$. Électronégativités : $O(3,4) >$
$Cl(3,2) > N(3,0) > H(2,2)$. Attention, l'ordre $\chi(Cl) > \chi(N)$ est déterminant ici.

Espèce n.o.(Cl) n.o.(N) Justification
$ClO^{-} +I$ — $O$ plus électronégatif capte le doublet; somme $= -1$
$NH_{3}$ — $-III N$ capte les trois doublets $N-H$
$NH_{2}Cl -I -I N$ capte $2 \times N-H$ ($-2$), $Cl$ capte $N-Cl$ ( $+1$)
$HO^{-}$ — — n.o. $(O) = -II$, n.o. $(H) = +I$

Détail pour $NH_{2}Cl$ : l'azote est lié à deux hydrogènes (il capte les deux doublets, contribution
$-2$) et à un chlore plus électronégatif que lui (il cède ce doublet, contribution $+1$), d'où n.o. $(N) =$
$-2 + 1 = -I$; symétriquement, le chlore capte ce doublet, d'où n.o. $(Cl) = -I$.

Bilan électronique.

$Cl : +I -\rightarrow -I ($ diminution de $2) \Rightarrow$ **réduction**$,$
$N : -III -\rightarrow -I ($ augmentation de $2) \Rightarrow$ **oxydation**$.$

Deux éléments changent de nombre d'oxydation, en sens opposés et avec le même nombre d'électrons
échangés ( $2$) : il s'agit bien d'une réaction d' **oxydoréduction**, transfert de deux électrons de l'azote
vers le chlore.

$ClO^{-}$ est l' **oxydant** (le chlore est réduit)$, NH_{3}$ est le **réducteur** (l'azote est oxydé)

$\square$

**Commentaire du correcteur.** Tout repose sur une donnée que l'énoncé fournit exprès : $\chi(Cl) =$
$3,2 > \chi(N) = 3,0$. Le candidat qui attribue machinalement n.o. $(Cl) = -I$ « parce que le chlore est
toujours à $-I$ » tombe juste par hasard dans $NH_{2}Cl$, mais se trompe sur n.o. $(N)$ s'il ne raisonne pas
liaison par liaison. Erreur symétrique : croire que l'azote est réduit parce que son nombre d'oxydation
est négatif; ce qui compte est la variation, ici de $-III$ à $-I$, donc une augmentation, donc une
oxydation. Enfin, la question demande d'identifier oxydant et réducteur parmi les réactifs : il faut
nommer les espèces $ClO^{-}$ et $NH_{3}$, pas seulement les éléments.

**Question B3.5**

**Stratégie.** Une substitution nucléophile requiert un site électrophile (pauvre en électrons, siège
de l'attaque) et un nucléofuge (groupe partant emportant le doublet). Il suffit d'examiner la polarisation de la liaison $N-Cl$ à partir des électronégativités.

**Rédaction.** Dans $NH_{2}Cl$, on compare les électronégativités des atomes liés :
—— lliiaaiissoonns $NN--CHl$ :: $\chi\chi\left(CNl\right)==33,,02>>\chi\chi\left(HN\right)==23,,20$,, ld'aoznoctelaelsitaidsoonnce $\delta$ st$-$ pdoelacreiséceôt $Né^{\delta};^{+}-Cl^{\delta-}$.

L'azote de la chloramine est donc, contrairement à l'ordinaire, appauvri en électrons du côté du
chlore : il constitue un **site électrophile** attaquable par un nucléophile (ici le doublet non liant de
l'azote de la méthylamine). La liaison se rompt de façon hétérolytique en faveur du chlore, qui part
avec le doublet sous forme d'ion chlorure $Cl^{-}$, base très faible donc bon groupe partant : $Cl$ est le
**nucléofuge**.

site électrophile : l'atome d' **azote** de $NH_{2}Cl ;$ nucléofuge : $Cl^{-}$

$H$
**attaque du nucléophile** $\delta+ \delta-$
$N Cl$

$\cdot\cdot H$ **départ de** $Cl^{-}$
$CH_{3}-NH_{2}$

**Figure 12** – Substitution nucléophile sur l'azote de la chloramine : la polarisation $N^{\delta+}-Cl^{\delta-}$ rend
l'azote électrophile.

$\square$

**Commentaire du correcteur.** La question est déroutante parce que l'on est habitué à des
substitutions nucléophiles sur un carbone. Le réflexe attendu est le bon : chercher la polarisation de
la liaison qui va se rompre. L'erreur classique consiste à désigner le chlore comme site électrophile
(il est $\delta-$, donc au contraire riche) ou à répondre « le carbone » — il n'y a pas de carbone dans
$NH_{2}Cl$. Il est bon d'ajouter que la différence d'électronégativité est faible ( $0,2$), donc la polarisation
modeste : c'est la qualité du nucléofuge chlorure, et la présence d'un nucléophile abondant, qui
rendent la réaction possible malgré tout.

**Question B3.6**

**Stratégie.** Traiter le pré-équilibre rapide par sa constante $K$ pour exprimer $[NHCl^{-}]$, écrire
la vitesse de l'étape lente (cinétiquement déterminante), additionner les deux voies parallèles, puis
remplacer $[HO^{-}]$ par $K_{e}$ et $[H_{3}O^{+}]$.

**Rédaction.** Voie 1 ( $S_{N}2$). L'énoncé donne

$v^{\prime} = k_{S_{N}2} [NH_{2}Cl][CH_{3}NH_{2}].$

Voie 2 (via l'anion chloramidure). Le pré-équilibre est rapide devant l'étape suivante : il est donc
constamment réalisé, et sa constante d'équilibre s'écrit, l'eau étant le solvant (activité $1$),

$K = \frac{\bigl([NHCl^{-}]/c^{\circ}\bigr)}{\bigl([NH Cl]/c^{\circ}\bigr)\bigl([HO^{-}]/c^{\circ}\bigr)} = \frac{[NHCl^{-}] c^{\circ}}{[NH_{2}Cl][HO^{-}]},$ d'où $[NHCl ] = \frac{K [NH_{2}Cl][HO ]}{c^{\circ}}.$
$- -$

$2$

La seconde étape est l'étape lente, donc cinétiquement déterminante : elle impose la vitesse de la
voie 2,
$v^{\prime\prime} = k [NHCl^{-}][CH_{3}NH_{2}] = \frac{kK}{c^{\circ}} [NH_{2}Cl][HO^{-}][CH_{3}NH_{2}].$

$+ - - \circ 2$
Le milieu étant aqueux, l'autoprotolyse de l'eau impose $K_{e} = \frac{[H_{3}O ][HO ]}{(c^{\circ})^{2}}$, soit $[HO ] = \frac{K_{e} (c )}{[H_{3}O^{+}]}$.

En reportant : $\circ$
$v^{\prime\prime} = \frac{kK K_{e} c}{[H_{3}O^{+}]} [NH_{2}Cl][CH_{3}NH_{2}].$

Somme des deux voies. Les deux mécanismes sont en concurrence, c'est-à-dire qu'ils consomment
les mêmes réactifs en parallèle : les vitesses de formation s'ajoutent,

$v = v^{\prime} + v^{\prime\prime} = \bigl(k_{S_{N}2} + \frac{kK K_{e} c}{[H_{3}O^{+}]}^{\circ}\bigr)[NH_{2}Cl][CH_{3}NH_{2}].$

On retrouve exactement la forme expérimentale $v = k_{0} [NH_{2}Cl][CH_{3}NH_{2}]$ avec $k_{0} = a + b/[H_{3}O^{+}]$,
ce qui valide l'hypothèse des deux mécanismes compétitifs, à condition d'identifier

$a = k_{S_{N}2}$ et $b = k K K_{e} c^{\circ}$

Contrôle d'homogénéité. $a$ et $k_{S_{N}2}$ sont bien des constantes de vitesse d'ordre $2$ ( $L \cdot mol^{-1} \cdot s^{-1}$); $b$
a la dimension de $a$ multipliée par une concentration, ce qui est cohérent avec le quotient $b/[H_{3}O^{+}]$.
Physiquement, $k_{0}$ croît quand $[H_{3}O^{+}]$ diminue : plus le milieu est basique, plus la réaction est rapide,
ce qui explique que le procédé Raschig soit conduit en milieu basique — la voie 2, qui passe par la
base conjuguée de la chloramine, y devient prépondérante. $\square$

**Commentaire du correcteur.** C'est la question la plus difficile du sujet et elle se joue sur
quatre points précis. (i) L'approximation du pré-équilibre rapide : il faut dire explicitement qu'elle
permet d'exprimer $[NHCl^{-}]$, intermédiaire réactionnel, en fonction des réactifs. (ii) L'étape cinétiquement déterminante : la vitesse de la voie est celle de l'étape lente. (iii) L'addition des vitesses
des voies parallèles — écrire un produit, ou choisir « la plus rapide », est faux. (iv) Le passage

ma $[H$ dei $O$ nm $t^{-}$ ea$]$ nle $\rightarrow$ s.ioLn $K$ e $n^{e}$ féa$/$ ec $[$ s $H$ t, $e^{3}$ iul $O$ r $f^{+}$ a $cu^{\circ}]$,tessleetulrleeétdfaaébtçlaoirinlpqdoueuirfdaiqisruteiena $a$ gpupeetalr $b$ easîatmireeneit $[$ l $H$ lle $e^{3}$ us $O$ re $b^{+}$ so$]$ ncconopemisemsun:ei $K$ tléese.dteU $K$ m $n_{e}$ acnéadtnaednlitaddafteosrpmcroeenssseétxappnéetrueits-

mener le raisonnement sans $c^{\circ}$ et le signaler : c'est mieux que de rester bloqué.

**Question B3.7**

**Stratégie.** Le procédé Raschig couple une chloramine et une amine : chaque azote du produit
provient d'un réactif différent. Il suffit donc de répartir les deux méthyles souhaités entre la chloramine et l'amine, et d'écrire pour chaque isomère les deux équations (préparation de la chloramine,
puis couplage).
**Rédaction.** Le squelette $N-N$ se forme entre l'azote de la chloramine $R_{2}N-Cl$ et celui de
l'amine $R_{2}^{\prime}N-H$ : les substituants portés par chacun des deux azotes du produit sont donc choisis à
l'avance par le choix des réactifs. D'où une synthèse sélective, contrairement à la méthylation directe.

**(a) 1,1-diméthylhydrazine** $(CH_{3})_{2}N-NH_{2}$**.** Les deux méthyles sont sur le même azote : il faut
donc coupler la chloramine non substituée $NH_{2}Cl$ avec la diméthylamine $(CH_{3})_{2}NH$ :

$ClO^{-} + NH_{3} -\rightarrow NH_{2}Cl + HO^{-}$ (préparation de la chloramine, réaction (3))

$NH_{2}Cl + (CH_{3})_{2}NH + HO^{-} -\rightarrow (CH_{3})_{2}N-NH_{2} + H_{2}O + Cl^{-}$

Variante équivalente : coupler la $N,N$-diméthylchloramine $(CH_{3})_{2}N-Cl$ (obtenue par $ClO^{-} +$
$(CH_{3})_{2}NH \rightarrow (CH_{3})_{2}NCl + HO^{-}$) avec l'ammoniac $NH_{3}$.

**(b) 1,2-diméthylhydrazine** $CH_{3}-NH-NH-CH_{3}$**.** Un méthyle sur chaque azote : il faut donc que
la chloramine et l'amine soient toutes deux méthylées. On prépare d'abord la $N$-méthylchloramine
à partir de la méthylamine, puis on la couple à une autre molécule de méthylamine :

$ClO^{-} + CH_{3}-NH_{2} -\rightarrow CH_{3}-NH-Cl + HO^{-}$ (chloration analogue à la réaction (3))

$CH_{3}-NH-Cl + CH_{3}-NH_{2} + HO^{-} -\rightarrow CH_{3}-NH-NH-CH_{3} + H_{2}O + Cl^{-}$

$+ClO^{-} +(CH3)2NH, HO^{-}$
$NH_{3} NH_{2}Cl (CH_{3})_{2}N-NH_{2}$
(UDMH, 1,1)

$+ClO^{-} +CH3NH2, HO^{-}$
$CH_{3}NH_{2} CH_{3}NHCl CH^{3}NH$ (1$-$,2 $N$) $HCH^{3}$

**Figure 13** – Deux voies Raschig sélectives : le choix de l'amine et de la chloramine détermine sur
quel azote se trouve chaque méthyle.

$\square$

**Commentaire du correcteur.** La question paraît difficile mais elle est presque entièrement
guidée : il suffit de transposer la réaction (2) en remplaçant les réactifs. Le raisonnement à expliciter
est le suivant : dans le procédé Raschig, les deux azotes du produit proviennent de deux molécules
distinctes, donc leurs substituants sont choisis indépendamment — c'est exactement là que réside
la sélectivité, et c'est ce que l'énoncé veut voir écrit. Erreurs classiques : oublier les ions hydroxyde
et l'eau dans les équations, ou ne pas écrire la préparation de la chloramine méthylée alors que
la question demande « les équations des réactions modélisant les transformations en jeu », donc

bien l'ensemble de la séquence. Enfin, il est judicieux de rappeler l'intérêt du procédé, souligné
par l'énoncé : contrairement à la méthylation directe (questions B3.1 à B3.3), il ne produit pas un
mélange d'isomères qu'il faudrait séparer, ce qui est décisif pour un composé destiné à la propulsion,
où la pureté conditionne les performances et la sécurité.

**Bilan méthodologique de l'épreuve.** Sur les $42$ questions du sujet, une vingtaine relèvent de
restitutions de cours ou d'applications immédiates (A1.3, A2.1, A2.5, B1.1 à B1.3, B2.1 à B2.4) :
elles constituent le socle sur lequel se joue la moyenne. Une douzaine sont des calculs guidés dont
chaque résultat est fourni par l'énoncé (A1.4 à A1.8, A2.4, A2.6, B2.2, B2.3, B2.5), ce qui rend
l'épreuve très « rattrapable » : aucun blocage n'est définitif, puisque la question suivante repart
toujours d'une expression donnée. Restent une dizaine de questions réellement discriminantes : les
lectures de diagramme argumentées (A1.1, A1.2), les commentaires quantitatifs (A1.9, A2.7, A3.7,
B2.6), la construction de la courbe conductimétrique (A3.5), la stœchiométrie massique (B1.5) et la
cinétique formelle (B3.6). La stratégie gagnante consiste donc à sécuriser d'abord les deux premiers
groupes en soignant unités, chiffres significatifs et justifications, puis à consacrer le temps restant
aux commentaires — systématiquement demandés et systématiquement sous-traités.
