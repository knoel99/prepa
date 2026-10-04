# Corrigé — Physique-chimie

e3a-Polytech, épreuve spécifique filière PSI, session 2026

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document est donc une copie IA et non un corrigé du jury : il s'appuie
uniquement sur le sujet et sur les programmes officiels de PCSI et PSI (physique, version 2021). Le
bloc « Commentaire du correcteur » qui clôt chaque question signale les pièges intrinsèques repérés
par le rédacteur — jamais une statistique ni une remarque attribuée à un jury.

**Thème et fil directeur.** Le sujet part d'un cas concret, la production hydroélectrique de la Tinée
(Alpes-Maritimes), et suit l'énergie depuis la retenue d'eau jusqu'au réseau EDF, puis s'arrête sur
le matériau qui rend tout cela possible : l'acier des conduites forcées. La **partie I** convertit l'énergie
hydraulique en énergie électrique : statique des fluides pour le barrage, acoustique pour le capteur
de niveau du bassin de dessablage, puis mécanique des fluides en référentiel tournant pour la turbine
Francis. La **partie II** transporte cette énergie : transformateur de tension (équations de Maxwell
en régimes stationnaire et quasi-stationnaire), un montage à ALI pour tracer un cycle d'hystérésis
en TP, puis le bilan de puissance sur la ligne haute tension. La **partie III** quitte l'électrotechnique
pour la chimie de l'acier : diagramme $E$-pH du fer et protection cathodique, puis thermodynamique
de la réduction des oxydes de fer par le monoxyde de carbone dans un haut fourneau.

**Carte stratégique.** Les trois parties sont indépendantes et de longueur comparable (une douzaine
de questions chacune) : rien n'interdit de les traiter dans un autre ordre que celui du sujet. Quelques
repères, tirés de la seule structure du sujet (pas d'un barème) :
— la question 1 est un échauffement (ordre de grandeur, deux lignes) — à ne pas négliger, elle
ne coûte rien;
— les questions à fort enchaînement de calcul littéral (I.3 sur le couple de la turbine, II.2 sur le
montage à ALI, III.2 sur les équilibres) demandent de garder la trace des notations introduites
question après question : une erreur de report s'y propage vite;
— la question 36, seule étoilée du sujet, est une résolution de problème ouverte : le barème
y valorise la démarche et les hypothèses autant que le résultat chiffré — mieux vaut lister
clairement chaque hypothèse que chercher une précision illusoire;
— toutes les applications numériques s'écrivent avec deux chiffres significatifs au plus, sans calculatrice : les « aides au calcul » de l'énoncé signalent où une simplification est attendue, il
faut les utiliser plutôt que recalculer à la main;
— les figures 1 à 12 portent une information exploitable (valeurs sur les axes, sens des flèches) :
ce corrigé les relit systématiquement avant de répondre, en particulier pour les questions 6, 16,
21, 34 et 35.
## Question préliminaire

**Question 1**

**Stratégie.** Une puissance moyenne par client est une énergie totale annuelle rapportée à une
durée d'un an et à un nombre de clients : il suffit de convertir les térawattheures en un ordre de
grandeur de watts.

**Rédaction.** L'énergie hydroélectrique produite en 2022 est $E = 49,6 TW \cdot h$, répartie sur $\Delta t = 1$
an $= 365 \times 24 h \approx 8,8 \cdot 10^{3} h$ et $N = 4,0 \cdot 10^{7}$ clients. La puissance moyenne totale correspondante
est
$P_{moy} = \frac{E}{\Delta t} = \frac{49,6 \cdot 10^{12}}{8,8 \cdot 10^{3}} W \approx 5,6 \cdot 10^{9} W.$

Rapportée à un client, en utilisant l'aide $1/365 \approx 3 \cdot 10^{-3}$ (donc $1/8760 = (1/365) \times (1/24) \approx$
$3 \cdot 10^{-3}/24 \approx 1,3 \cdot 10^{-4}$) :

$\frac{P_{moy}}{N} = \frac{E}{N \Delta t} \approx \frac{49,6 \cdot 10^{12} \times 1,3 \cdot 10^{-4}}{4,0 \cdot 10^{7}} W \approx 1,4 \cdot 10^{2} W$ par client $.$

**Commentaire du correcteur.** Le piège classique d'une question d'ordre de grandeur est de
ecpneenrWtdariehneupnudeiespwduaiivtstisssaenprcaperadcrleiuednnitex,dsduearlnéitsecleaonmchomenuevrelerass,iposunaisnTssaWnrechpea $\rightarrow$ mssoeWyrepnhan $\rightarrow$ reldeW'susne:ecmoanmiedpuexos.uvlLeaeu—trécsuounnltvoaertrd,triurenlde'éenpgeerrtagintiee-

deur qu'il faut savoir commenter (l'hydroélectricité ne couvre qu'une fraction de la consommation
électrique par foyer, le reste venant des autres moyens de production).
## Partie I – Convertir l'énergie hydraulique en énergie électrique

**I.1 – Une retenue d'eau**

**Question 2**

**Stratégie.** Il s'agit de réciter la loi de Coulomb et la loi de Newton, puis de transposer par
analogie le théorème de Gauss électrostatique (au programme, cf. partie « Champ électrique en
régime stationnaire ») au champ de gravitation, en identifiant la correspondance entre les deux
interactions en $1/r^{2}$.

**Rédaction.** Force électrostatique exercée par $q_{2}$ sur $q_{1}$, distants de $r$, dans le vide :
$F\vec_{2\rightarrow1} = \frac{q_{1}q_{2}}{4\pi\epsilon_{0}r^{2}} \vec{u}_{21},$

où $\vec{u}_{21}$ est le vecteur unitaire dirigé de $2$ vers $1$. Force gravitationnelle exercée par $m_{2}$ sur $m_{1}$ (loi de
Newton) :
$F\vec_{2\rightarrow1} = -\frac{\mathcal{G} m_{1}m_{2}}{r^{2}} \vec{u}_{21}.$

Les deux lois ont la même structure en $1/r^{2} \vec{u}_{21}$ ; l'analogie formelle s'obtient par la correspondance

$q \leftarrow\rightarrow m, \frac{1}{4\pi\epsilon_{0}} \leftarrow\rightarrow -\mathcal{G},$ soit $\frac{1}{\epsilon_{0}} \leftarrow\rightarrow -4\pi\mathcal{G}.$

Le théorème de Gauss électrostatique s'écrit $\int_{\Sigma}\int E\vec \cdot dS\vec = \frac{Q_{int}}{\epsilon_{0}}$ pour toute surface fermée $\Sigma$. Par

l'analogie ci-dessus, le théorème de Gauss gravitationnel s'écrit

$\int_{\Sigma}\int G\vec \cdot dS\vec = -4\pi\mathcal{G} M_{int}.$

Pour un point $M$ extérieur à la Terre (masse $M_{T}$, symétrie sphérique, masse volumique $\mu_{T}$ uniforme),
on choisit $\Sigma$ = sphère de centre $O$ (centre de la Terre) et de rayon $r = OM > R_{T}$. Par symétrie
sphérique, $G\vec(M) = G(r)\vec{u}_{r}$ est uniforme sur $\Sigma$ et normal à $\Sigma$ en tout point. Le théorème donne
$G(r) \times 4\pi r^{2} = -4\pi\mathcal{G}M_{T}$, soit
$G\vec(M) = -\frac{\mathcal{G}M_{T}}{r^{2}} \vec{u}_{r}$

( $\vec{u}_{r}$ dirigé de $O$ vers $M$) : le champ est bien attractif, dirigé vers le centre de la Terre.
**Commentaire du correcteur.** Le piège est de se tromper de signe dans l'analogie : la force
électrostatique entre deux charges de même signe est répulsive alors que la force gravitationnelle
entre deux masses est toujours attractive, d'où le signe $-$ qui doit apparaître dans la correspondance
$1/\epsilon_{0} \leftrightarrow -4\pi\mathcal{G}$, faute de quoi le champ $G\vec$ obtenu serait, à tort, répulsif.

**Question 3**

**Stratégie.** Il suffit d'assimiler $\vec{g} = G\vec(M)$ à la surface, puis de faire un développement limité au
premier ordre en $h/R_{T}$ pour obtenir la variation relative du champ avec l'altitude.
**Rédaction.** Au niveau du sol ( $r = R_{T}$), $g_{T} = \frac{\mathcal{G}M_{T}}{R^{2}}$. Numériquement, avec $\mathcal{G} = 6,7 \cdot 10^{-11}$,

$24 3 6 T$
$M_{T} = 6,0 \cdot 10 kg$, $R_{T} = 6,4 \cdot 10 km = 6,4 \cdot 10 m$ :

$g_{T} = \frac{6,7 \cdot 10^{-11} \times 6,0 \cdot 10^{24}}{(6,4 \cdot 10^{6})^{2}} = \frac{4,0 \cdot 10^{14}}{4,1 \cdot 10^{13}} \approx 9,8 m \cdot s^{-2},$

cohérent avec la valeur tabulée du document 2.
À l'altitude $h \ll R_{T}$ :

$g(h) = \frac{\mathcal{G}M_{T}}{(R_{T} + h)^{2}} = \frac{g_{T}}{\bigl( \bigr)^{2}} h_{/R}=_{T\rightarrow0} g_{T} \bigl(1 - \frac{2h}{R_{T}} + o\bigl(\frac{h}{R_{T}}\bigr)\bigr).$
$1 + \frac{h}{R_{T}}$

La variation relative est donc $\frac{g_{T} - g(h)}{g_{T}} \approx \frac{2h}{R_{T}}$. Elle est inférieure à $0,1\% = 10^{-3}$ tant que

$-3 3$
$h < h_{max} = \frac{R_{T} \times 10}{2} = \frac{6,4 \cdot 10^{6} \times 10^{-3}}{2} \approx 3,2 \cdot 10 m .$

**Commentaire du correcteur.** Le développement limité doit être poussé au premier ordre non
trivial en $h/R_{T}$ : s'arrêter à l'ordre $0$ donnerait une variation relative nulle, ce qui rendrait la question
sans objet. Le facteur $2$ issu de l'exposant $-2$ est l'erreur de calcul la plus fréquente sur ce type de
développement.

**Question 4**

**Stratégie.** Comparer l'échelle caractéristique du problème (hauteur du barrage, quelques dizaines de mètres) à $h_{max}$ obtenu à la question précédente.
**Rédaction.** Le barrage et la retenue d'eau ont une extension verticale de l'ordre de $H \sim 10$ à
quelques dizaines de mètres, très inférieure à $h_{max} \approx 3,2 km$. La variation relative de $g$ sur cette
échelle est donc de l'ordre de $2H/R_{T} \sim 2 \times 30/6,4 \cdot 10^{6} \sim 10^{-5}$, totalement négligeable : **le champ**
**de pesanteur** $\vec{g}$ **peut être considéré comme uniforme à l'échelle d'un barrage ou d'une**
**retenue d'eau**, ce qui justifie l'hypothèse faite dans l'énoncé pour la suite du problème.
**Commentaire du correcteur.** Cette question ne demande pas un nouveau calcul mais une
comparaison d'ordres de grandeur : il faut explicitement rapprocher le résultat de la question 3 de
l'échelle du barrage plutôt que de se contenter d'affirmer l'uniformité sans justification chiffrée.

**Question 5**

**Stratégie.** L'eau est un fluide incompressible au repos dans le champ de pesanteur uniforme :
on applique la relation fondamentale de la statique des fluides, au programme de PCSI (partie «
Statique des fluides dans un référentiel galiléen »).

**Rédaction.** Dans un fluide au repos, en l'absence d'autre force volumique que le poids, la
relation fondamentale de la statique des fluides s'écrit gr $\vec$ ad $P = \mu_{e}\vec{g}$. Avec l'axe $(Oz)$ orienté vers le
bas (dans le sens de $\vec{g}$) et origine à l'interface air/eau, $\vec{g} = g \vec{u}_{z}$, d'où $\frac{dP}{dz} = \mu_{e}g$. Par intégration,

avec la condition à l'interface $P(0) = P_{0}$ (continuité de la pression à l'interface, air au repos de
pression uniforme $P_{0}$) :
$P(z) = P_{0} + \mu_{e}g z .$

**Commentaire du correcteur.** Le signe dépend entièrement de l'orientation choisie pour $(Oz)$ :
ici $z$ croît vers le bas, donc $P$ croît avec $z$, ce qui est physiquement attendu (la pression augmente
avec la profondeur). Une erreur de signe à ce stade se propage sur toute la suite du calcul de la
question 6.

**Question 6**

**Stratégie.** La résultante nette des forces pressantes sur le barrage s'obtient en intégrant la
pression sur la face mouillée verticale (figure 1); on retranche la contribution uniforme $P_{0}$, qui
s'exerce aussi sur les autres faces du barrage exposées à l'atmosphère et ne contribue donc pas à la
résultante nette sur un solide fermé.
**Rédaction.** La résultante des forces de pression sur une surface fermée entourant entièrement le
barrage est $F\vec = -\int_{\Sigma}\int P dS\vec$. En écrivant $P = P_{0} +(P -P_{0})$ et en utilisant $\int_{\Sigma}\int P_{0} dS\vec = \vec0$ (pression

uniforme sur une surface fermée), seule la surpression $P(z) - P_{0} = \mu_{e}gz$, non nulle uniquement sur
la face immergée du barrage (rectangle de hauteur $H$ et de longueur $L$, normale $\vec{u}_{x}$), contribue à la
résultante horizontale : $\bigl( \bigr) 2$
$F\vec = \int_{0}^{H} \mu_{e}gz Ldz \vec{u}_{x} = \frac{1}{2}\mu_{e}gH L\vec{u}_{x}.$

Numériquement, avec $\mu_{e} = 1,0\cdot10^{3} kg \cdot m^{-3}$, $g = 9,8 m \cdot s^{-2}$, $H = 15 m$, $L = 605 m = 6,05\cdot10^{2} m$,
et l'aide au calcul $6,05 \times 15 \approx 9 \cdot 10^{1}$ (donc $L \times H \approx 6,05 \cdot 10^{2} \times 15 \approx 9,1 \cdot 10^{3} m^{2}$) :

$\Vert F\vec\Vert = \frac{1}{2} \times 1,0 \cdot 10^{3} \times 9,8 \times 15 \times 9,1 \cdot 10^{3} \approx 6,7 \cdot 10^{8} N \sim 10^{9} N .$

**Commentaire du correcteur.** Oublier de retrancher $P_{0}$ conduirait à un résultat dépendant
arbitrairement de la convention de zéro de pression choisie, ce qui n'a pas de sens physique pour une
résultante de force sur un corps entièrement entouré de fluides : il faut le signaler explicitement, ce
n'est pas un simple raccourci de calcul.

**I.2 – Remplissage d'un bassin et contrôle du niveau**

**Question 7**

**Rédaction.** L'approximation acoustique consiste à supposer que le passage de l'onde perturbe
très faiblement l'état de repos du fluide : les grandeurs perturbées $p\tilde$, $\varrho\tilde$, $v\tilde$ sont des infiniment petits
du premier ordre devant les grandeurs de référence $P_{0}$, $\varrho_{0}$ et la célérité du son, ce qui permet de
**linéariser** les équations du mouvement (équation de continuité, équation d'Euler) en ne conservant
que les termes du premier ordre, et de négliger les termes quadratiques en les grandeurs perturbées
(par exemple $v\tilde\partial v\tilde/\partial z$).
**Commentaire du correcteur.** Il faut mentionner explicitement la conséquence opératoire (linéarisation, termes du premier ordre) et pas seulement l'idée qualitative de « petite perturbation » :
c'est cette linéarisation qui est mobilisée dans toutes les questions suivantes.

**Question 8**

**Rédaction.** L'équation unidimensionnelle de conservation de la masse s'écrit, pour un écoulement selon $(Oz)$ :
$\frac{\partial\varrho}{\partial t} + \frac{\partial(\varrho v)}{\partial z} = 0.$

Avec $\varrho = \varrho_{0} + \varrho\tilde$ et $v = v\tilde$ (l'écoulement de base est au repos), $\varrho v = (\varrho_{0} + \varrho\tilde)v\tilde = \varrho_{0}v\tilde + \varrho\tilde v\tilde$. Le terme
$\varrho\tilde v\tilde$ est du second ordre en perturbations : dans le cadre de l'approximation acoustique, on le néglige.
Il reste
$\frac{\partial\varrho\tilde}{\partial t} + \varrho_{0}\frac{\partial v\tilde}{\partial z} = 0.$

**Commentaire du correcteur.** C'est ici, et non à la question précédente, que la linéarisation
doit être exécutée explicitement terme à terme : signaler quel terme est supprimé et pourquoi (ordre
en perturbations) est ce qui distingue une réponse complète d'une réponse qui recopie seulement le
résultat attendu.

**Question 9**

**Rédaction.** Dans l'équation (1), $\varrho\partial v\tilde/\partial t$ est le terme d'accélération locale (inertie, dérivée temporelle de la vitesse en un point fixe), $\varrho v\tilde\partial v\tilde/\partial z$ est le terme d'accélération convective (non linéaire),
et $-\partial P/\partial z$ est la résultante volumique des forces de pression. Dans le cadre de l'approximation
acoustique, $\varrho \approx \varrho_{0}$ au premier ordre, et le terme convectif $v\tilde\partial v\tilde/\partial z$, quadratique en perturbations,
est négligé. Par ailleurs $\partial P/\partial z = \partial p\tilde/\partial z$ car $P_{0}$ est uniforme. L'équation se simplifie en

$\varrho_{0} \frac{\partial v\tilde}{\partial t} = -\frac{\partial p\tilde}{\partial z}.$

**Commentaire du correcteur.** Confondre accélération locale et convective est l'erreur classique
sur ce type de terme : la convective est bien celle qui disparaît en acoustique linéaire, pas celle d'inertie
temporelle, qui reste le cœur de l'équation.

**Question 10**

**Rédaction.** Par définition $\chi_{s} = \frac{1}{\varrho} \bigl(\frac{\partial\varrho}{\partial P}\bigr)_{S}$. Au voisinage de l'état de repos $(\varrho_{0},P_{0},T_{0})$, à l'ordre

1 en perturbations, $\chi_{s}$ est évalué en $(\varrho_{0},P_{0})$ et

$d\varrho = \varrho_{0} \chi_{s} dP =\Rightarrow \varrho\tilde = \varrho_{0} \chi_{s} p\tilde.$

**Commentaire du correcteur.** Le coefficient $\chi_{s}$ doit être pris constant, évalué à l'état de repos :
c'est un coefficient thermodynamique de l'état non perturbé, pas une fonction de $z$ et $t$ à travers
l'onde.

**Question 11**

**Stratégie.** On combine les trois équations linéarisées des questions 8, 9 et 10 en éliminant $\varrho\tilde$ et
$v\tilde$ au profit de $p\tilde$ seul.
**Rédaction.** Dérivons l'équation de continuité (Q8) par rapport à $t$ :

$\frac{\partial^{2}\varrho\tilde}{\partial t^{2}} = -\varrho_{0}\frac{\partial^{2}v\tilde}{\partial z \partial t}.$

Dérivons l'équation d'Euler linéarisée (Q9) par rapport à $z$ :

$\varrho_{0}\frac{\partial^{2}v\tilde}{\partial z \partial t} = -\frac{\partial^{2}p\tilde}{\partial z^{2}}.$

En reportant la seconde dans la première (les deux membres de droite portent sur la même grandeur
$\varrho_{0} \partial^{2}v\tilde/\partial z\partial t$, les dérivées croisées étant égales par le théorème de Schwarz, $v\tilde$ étant de classe $\mathscr{C}^{2}$) :

$\frac{\partial^{2}\varrho\tilde}{\partial t^{2}} = \frac{\partial^{2}p\tilde}{\partial z^{2}}.$

Par la relation de couplage (Q10), $\varrho\tilde = \varrho_{0}\chi_{s}p\tilde$, donc $\partial^{2}\varrho\tilde/\partial t^{2} = \varrho_{0}\chi_{s} \partial^{2}p\tilde/\partial t^{2}$. D'où

$\frac{\partial^{2}p\tilde}{\partial z^{2}} = \varrho_{0}\chi_{s} \frac{\partial^{2}p\tilde}{\partial t^{2}},$

qui est bien l'équation (2) en identifiant $\frac{1}{c^{2}} = \varrho_{0}\chi_{s}$. $\square$

$s$
**Commentaire du correcteur.** L'inversion de l'ordre des dérivations partielles (théorème de
Schwarz) doit être justifiée par la régularité supposée des champs, même brièvement : c'est l'interversion typique que les règles de rédaction de ce corrigé imposent de motiver.

**Question 12**

**Rédaction.** L'équation (2) est l' **équation de propagation (ou équation de d'Alembert)**
à une dimension. On identifie $\frac{1}{c^{2}} = \varrho_{0}\chi_{s}$, soit

$s$

$c_{s} = \sqrt{0 s}\frac{1}{\varrho \chi}.$

Sa dimension est celle d'une vitesse, $[c_{s}] = m \cdot s^{-1}$ (le contrôle dimensionnel : $[\varrho_{0}] = kg \cdot m^{-3}$,
$[\chi_{s}] = Pa^{-1} = kg^{-1} \cdot m \cdot s^{2}$, donc $[\varrho_{0}\chi_{s}] = s^{2} \cdot m^{-2}$). $c_{s}$ représente la **célérité de propagation des**
**ondes sonores** (ondes acoustiques) dans le milieu considéré.
**Commentaire du correcteur.** Une réponse correcte doit relier explicitement $c_{s}$ à la propagation (vitesse de phase de l'onde sonore) et pas seulement fournir la formule sans en donner le sens
physique, qui est justement ce qui est demandé (« que représente-t-elle »).

**Question 13**

**Rédaction.** L'air étant assimilé à un gaz parfait, l'équation d'état $PV = nRT$ appliquée à l'état
de repos donne, avec $\varrho_{0} = nM_{air}/V$ :
$\varrho_{0} = \frac{P_{0} M_{air}}{RT_{0}}.$

Pour une quantité fixée de gaz parfait subissant une évolution isentropique, la relation de Laplace
relie $P$ et $\varrho$ (à travers le volume massique $v = 1/\varrho$, avec $Pv^{\gamma} =$ cste, soit) :

$P \varrho^{-\gamma} =$ cste$.$

**Commentaire du correcteur.** La relation de Laplace ne s'applique qu'à une transformation
isentropique d'un gaz parfait (identifiable par le triplet « gaz parfait + transformation réversible +
adiabatique », ou directement isentropique comme énoncé ici) : le rappeler évite de l'invoquer hors
de son domaine de validité.

**Question 14**

**Stratégie.** On différencie la loi de Laplace au voisinage de l'état de repos pour obtenir $\chi_{s}$, puis
$\surd$
on reporte dans $c_{s} = 1/ \varrho_{0}\chi_{s}$ avec l'expression de $\varrho_{0}$ de la question 13.
**Rédaction.** En différenciant logarithmiquement $P\varrho^{-\gamma} =$ cste : $\frac{dP}{P} = \gamma\frac{d\varrho}{\varrho}$, soit au point de

repos $\bigl(\frac{\partial\varrho}{\partial P}\bigr)_{S} = \frac{\varrho_{0}}{\gamma P_{0}}$, d'où

$\chi_{s} = \frac{1}{\varrho_{0}} \times \frac{\varrho_{0}}{\gamma P_{0}} = \frac{1}{\gamma P_{0}}.$

Alors $\sqrt{\surd}$
$\surd$
$c_{s} = \sqrt{0 s}\frac{1}{\varrho \chi} = \frac{\gamma P_{0}}{\varrho_{0}} = \gamma P_{0} \times \frac{RT_{0}}{P_{0}M_{air}} = \frac{\gamma RT_{0}}{M_{air}}.$

L'air étant assimilé à un mélange de diazote et de dioxygène (fractions molaires usuelles $x_{N2} \approx 0,80$
et $x_{O2} \approx 0,20$), la masse molaire moyenne de l'air est

$M_{air} = x_{N2} M_{N2} + x_{O2} M_{O2} = x_{N2}(2\mathcal{M}_{N}) + x_{O2}(2\mathcal{M}_{O}).$

**Commentaire du correcteur.** La masse molaire moyenne d'un mélange gazeux est une
moyenne pondérée par les fractions molaires, pas par les fractions massiques : c'est la confusion la
plus fréquente sur ce type de calcul, à éviter explicitement en écrivant la définition $M_{air} = \sum_{i} x_{i}M_{i}$.

**Question 15**

**Rédaction.** Avec $x_{N2} = 0,80$, $x_{O2} = 0,20$, $\mathcal{M}_{N} = 14 \cdot 10^{-3}$, $\mathcal{M}_{O} = 16 \cdot 10^{-3} kg \cdot mol^{-1}$ :

$M_{air} = 0,80 \times 28 \cdot 10^{-3} + 0,20 \times 32 \cdot 10^{-3} = 22,4 \cdot 10^{-3} + 6,4 \cdot 10^{-3} \approx 2,9 \cdot 10^{-2} kg \cdot mol^{-1}.$

Avec $P_{0} = 1,0 bar = 1,0\cdot10^{5} Pa$, $T_{0} = 3,0\cdot10^{2} K$, $R = 8,3 J \cdot K^{-1} \cdot mol^{-1}$, et l'aide $1/8,3 \approx 0,12$ :

$\varrho_{0} = \frac{P_{0}M_{air}}{RT_{0}} = \frac{1,0 \cdot 10^{5} \times 2,9 \cdot 10^{-2}}{8,3 \times 3,0 \cdot 10^{2}} = \frac{2,9 \cdot 10^{3}}{2,5 \cdot 10^{3}} \approx 1,2 kg \cdot m^{-3}.$

Pour $c_{s}$, avec l'aide $1,4 \times 8,3 \approx 10$ :

$\sqrt{1,0 \cdot 10^{5}}\sqrt{3,5 \cdot 10^{2} m \cdot s^{-1}}$
$c_{s} = \frac{\gamma RT_{0}}{M_{air}} \approx \frac{10 \times 3,0 \cdot 10^{2}}{2,9 \cdot 10^{-2}} = \surd \approx$

$\sqrt{10} \sqrt{10}_{5}\sqrt{10^{4}}\surd 2 2 -_{1}$
(en utilisant $\approx 3,2$ pour affiner : $1,0 \cdot 10 = \times = 3,2 \times 10 \approx 3,2$- $3,5 \cdot 10 m \cdot s$ ,
ordre de grandeur cohérent avec la vitesse du son dans l'air).
**Commentaire du correcteur.** Le résultat, de l'ordre de $3,4$ à $3,5 \cdot 10^{2} m \cdot s^{-1}$, doit être
rapproché de la valeur usuelle de la vitesse du son dans l'air ( $340 m \cdot s^{-1}$ à température ambiante) :
un ordre de grandeur trop éloigné signale une erreur de calcul, en particulier un oubli du facteur $\gamma$
ou une confusion entre $R$ et $R/M_{air}$.

**Question 16**

**Stratégie.** Le capteur émet une salve qui se réfléchit sur l'interface air/eau; le retard entre
émission et réception, lu sur la figure 3, donne par un aller-retour à la célérité $c_{s}$ la distance capteursurface de l'eau, puis la hauteur d'eau par différence avec $H_{capteur}$.
**Rédaction.** Sur la figure 3, le paquet d'ondes émis présente son maximum d'amplitude au
voisinage de $t_{e} \approx 0 s$, et le paquet reçu (écho) présente son maximum au voisinage de $t_{r} \approx 0,044 s$,

soit un retard $\Delta t = t_{r} - t_{e} \approx 0,044 s$. Le milieu étant faiblement dispersif, la vitesse de groupe du
paquet d'ondes est confondue avec la célérité $c_{s}$ : l'enveloppe se propage donc à $c_{s}$, ce qui légitime
l'identification du retard sur les enveloppes des salves. La distance parcourue par l'onde lors de
l'aller-retour capteur $\rightarrow$ surface $\rightarrow$ capteur est

$2d = c_{s} \Delta t =\Rightarrow d = \frac{c_{s} \Delta t}{2} = \frac{3,4 \cdot 10^{2} \times 0,044}{2} \approx 7,5 m,$

où $d$ est la distance entre le capteur et la surface de l'eau. Le capteur étant placé à $H_{capteur} = 8,5 m$
du fond du bassin, la hauteur d'eau au moment de la mesure est

$h(t_{mes}) = H_{capteur} - d = 8,5 - 7,5 = 1,0 m.$

**Commentaire du correcteur.** L'erreur la plus probable est d'oublier le facteur $2$ de l'allerretour, ce qui donnerait une hauteur d'eau négative (incohérente) : le résultat obtenu ici, $h \approx 1,0 m$,
est physiquement raisonnable pour un bassin de dessablage et cohérent avec $H_{capteur} = 8,5 m$.

**I.3 – Couple hydraulique et puissance utile**

**Question 17**

**Stratégie.** On modélise le bassin comme un parallélépipède de section horizontale $S$ dont le
sol est à l'altitude $H$ au-dessus de l'entrée de la turbine (repère de la figure 12); l'eau contenue,
de hauteur $h_{0}$, tombe d'une hauteur variable selon la tranche considérée. On somme les énergies
potentielles de chaque tranche par rapport au niveau de la turbine.
**Rédaction.** Découpons l'eau du bassin en tranches horizontales d'épaisseur $dz$, repérées par
leur cote $z \in [0,h_{0}]$ au-dessus du sol du bassin. Une telle tranche, de masse $dm = \mu_{e}S dz$, doit
descendre, pour atteindre l'entrée de la turbine, une hauteur totale $H + z$ (la hauteur $H$ du sol du
bassin au-dessus de la turbine, plus sa propre cote $z$ au sein de la colonne d'eau). Dans l'hypothèse
où toute l'énergie potentielle de pesanteur ainsi libérée est intégralement convertie (sans perte),
l'énergie maximale convertible est

$E_{max} = \int_{0}^{h0} \mu_{e}S g (H + z)dz = \mu_{e}gS \bigl[Hh_{0} + \frac{h_{0}}{2}^{2}\bigr] = \mu_{e}gS h_{0} \bigl(H + \frac{h_{0}}{2}\bigr).$

Il s'agit d'une énergie maximale car ce calcul suppose une conversion parfaite, sans aucune perte : ni
frottements visqueux de l'eau dans la conduite forcée et la turbine, ni pertes mécaniques de la turbine,
ni énergie cinétique résiduelle non convertie en sortie de diffuseur, ni rendement de l'alternateur
inférieur à l'unité. En réalité, l'énergie électrique effectivement récupérée est strictement inférieure
à $E_{max}$.
**Commentaire du correcteur.** Le piège de cette question est de ne considérer que la chute
de hauteur $H$ (en oubliant la contribution propre de la colonne d'eau de hauteur $h_{0}$, qui n'est pas
négligeable si $h_{0}$ n'est pas très petit devant $H$) : l'intégration sur toute la hauteur $h_{0}$ de la colonne,
et non l'approximation d'une masse ponctuelle tombant de $H$, est ce qui distingue une réponse
complète.

**Question 18**

**Rédaction.** Sous les hypothèses simplificatrices (épaisseur des aubes négligée, veine fluide de
hauteur $e_{e}$ en entrée et $e_{s}$ en sortie, écoulement sur toute la périphérie de la roue, pas de composante
axiale), le débit volumique traverse, en entrée, la surface latérale du cylindre de rayon $R_{e}$ et de
hauteur $e_{e}$, à la vitesse radiale $V_{r,e}$ (seule composante normale à cette surface) :

$D_{v} = 2\pi R_{e} e_{e} V_{r,e} = 2\pi R_{s} e_{s} V_{r,s}$

(égalité en entrée et en sortie par conservation du débit volumique, écoulement stationnaire et
incompressible).
**Commentaire du correcteur.** Seule la composante radiale $V_{r}$ contribue au débit à travers
une surface cylindrique d'axe $(Oz)$ : les composantes orthoradiale $V_{\theta}$ et axiale $V_{a}$ sont tangentes à
cette surface et ne participent pas au flux, ce qu'il convient de justifier explicitement plutôt que de
l'admettre.

**Question 19**

**Rédaction.** Le référentiel lié à la roue Francis est en rotation, à la vitesse angulaire $\omega$, par
rapport au référentiel du laboratoire (supposé galiléen). Un point matériel fixe dans ce référentiel
tournant décrit, vu du référentiel du laboratoire, un mouvement circulaire uniforme : son accélération
(centripète) est non nulle. Un référentiel en rotation par rapport à un référentiel galiléen n'est donc
jamais lui-même galiléen : **le référentiel lié à la roue Francis est non galiléen.**
**Commentaire du correcteur.** Il ne suffit pas d'affirmer « il tourne donc il n'est pas galiléen » :
il faut relier explicitement la rotation à l'existence d'une accélération d'entraînement non nulle pour
un point fixe du référentiel tournant, ce qui est la définition opératoire du caractère non galiléen.

**Question 20**

**Stratégie.** On applique le théorème du moment cinétique, par rapport à l'axe $(\Delta)$ de rotation,
au fluide contenu dans la roue, en système ouvert (méthode du système fermé équivalent), dans
le référentiel non galiléen de la roue, en tenant compte du moment des forces d'inertie donné par
l'énoncé.
**Rédaction.** Volume de contrôle : le volume intérieur à la roue Francis, compris entre le cylindre
d'entrée (rayon $R_{e}$, hauteur de veine $e_{e}$) et le cylindre de sortie (rayon $R_{s}$, hauteur de veine $e_{s}$).
Système fermé équivalent : on introduit $\Sigma(t)$ = fluide contenu dans la roue à $t \cup$ tranche de fluide
de masse $dm = \mu_{e}D_{v} dt$ sur le point d'entrer entre $t$ et $t + dt$, et $\Sigma(t + dt)$ = fluide contenu dans
la roue à $t + dt \cup$ tranche sortie entre $t$ et $t + dt$, de sorte que $\Sigma(t)$ et $\Sigma(t + dt)$ désignent le même
ensemble de matière. En écoulement stationnaire, le moment cinétique du fluide contenu dans la roue
est constant au cours du temps; seule la différence entre le moment cinétique sortant et le moment
cinétique entrant, pendant $dt$, contribue à la variation du moment cinétique de $\Sigma$ :

$dL_{\Delta} = dm\bigl(R_{s}V_{\theta,s} - R_{e}V_{\theta,e}\bigr) = \mu_{e}D_{v}\bigl(R_{s}V_{\theta,s} - R_{e}V_{\theta,e}\bigr)dt,$

le moment cinétique élémentaire d'une tranche de fluide de masse $dm$ animée d'une vitesse orthoradiale $V_{\theta}$ à la distance $R$ de l'axe valant $dmRV_{\theta}$ (seule la composante orthoradiale de la vitesse a
un bras de levier non nul par rapport à $(\Delta)$).
Théorème du moment cinétique appliqué à $\Sigma$ dans le référentiel (non galiléen) de la roue :

$\frac{dL_{\Delta}}{dt} = \mathscr{M}_{\Delta}($ pression$) + \mathscr{M}_{\Delta}($ roue $\rightarrow$ fluide$) + \Gamma_{inertie}.$

Les forces de pression s'exercent sur les surfaces d'entrée et de sortie du volume de contrôle, orientées
radialement (normales aux surfaces cylindriques traversées) : leur moment par rapport à l'axe $(\Delta)$
est nul (bras de levier porté par $\vec{u}_{r}$, force portée par $\vec{u}_{r}$, produit vectoriel nul). D'où

$\mu_{e}D_{v}\bigl(R_{s}V_{\theta,s} - R_{e}V_{\theta,e}\bigr) = \mathscr{M}_{\Delta}($ roue $\rightarrow$ fluide$) + \Gamma_{inertie}.$

Par le principe des actions réciproques, le couple utile $\Gamma_{i}$ exercé par le fluide sur la roue (transmis
àenl'raerpborert)aenstt $\Gamma$ l'oppos $=$ é d$-$ u $\mu$ m $\mathcal{D}$ om $\omega$ e $($ n $Rt_{2}$ e$-$ xe $R$ r $c_{2}$ é$)$ pdaornlnaérpoaurels'éunrolnecfléu:ide : $\Gamma_{i} = -\mathscr{M}_{\Delta}($ roue $\rightarrow$ fluide$)$, soit,
inertie $e v s e$
$\Gamma_{i} = \mu_{e}D_{v}\bigl(R_{e}V_{\theta,e} - R_{s}V_{\theta,s}\bigr) + \Gamma_{inertie}.$

On admet, comme l'indique l'énoncé, que le moment des forces d'inertie ainsi introduit compense
exactement la dépendance parasite en $\omega$ que ferait apparaître un calcul mené entièrement dans le
référentiel tournant sans cette correction, et l'on retrouve l'expression d'Euler des turbomachines

$\Gamma_{i} = \mu_{e}D_{v}\bigl(R_{e}V_{\theta,e} - R_{s}V_{\theta,s}\bigr).$

En reportant $D_{v} = 2\pi R_{e}e_{e}V_{r,e}$ pour le terme d'entrée et $D_{v} = 2\pi R_{s}e_{s}V_{r,s}$ pour le terme de sortie
(question 18) :
$\Gamma_{i} = 2\pi \mu_{e}\bigl(R_{e}^{2}V_{r,e}V_{\theta,e} e_{e} - R_{s}^{2}V_{r,s}V_{\theta,s} e_{s}\bigr).$

**Commentaire du correcteur.** C'est le passage le plus délicat du sujet : le changement de
référentiel (non galiléen) fait intervenir un moment de forces d'inertie dont la justification complète
est technique et explicitement admise par l'énoncé (« on admet »). Le piège serait de vouloir redémontrer $\Gamma_{inertie}$ à partir de rien, ce que l'énoncé ne demande pas; il suffit de l'intégrer correctement
au bilan de moment cinétique et de vérifier, comme fait ici, que l'on retrouve exactement la formule
imposée (3) après report des relations de la question 18.

**Question 21**

**Stratégie.** $U\vec (M)$ est la vitesse d'entraînement d'un point de la roue en rotation; on projette la
relation de composition des vitesses sur les directions orthoradiale et radiale du triangle des vitesses.
**Rédaction.** Un point $M$ de la roue, à la distance $r$ de l'axe $(\Delta)$, est animé d'un mouvement
circulaire de vitesse angulaire $\omega$ : sa vitesse d'entraînement est

$U\vec (M) = \omega r \vec{u}_{\theta}.$

$U\vec$ est purement orthoradial. La relation de composition des vitesses $V\vec = U\vec + W\vec$ , projetée sur
$\vec{u}_{\theta}$, donne $V_{\theta} = U + W_{\theta}$ (puisque $U_{\theta} = U$). Sur le triangle des vitesses (figure 6), l'angle $\beta$ entre
$W\vec_{//}$ et $U\vec$ est tel que la composante radiale $W_{r}$ et la composante orthoradiale $W_{\theta}$ de $W\vec$ forment
un triangle rectangle d'angle $\beta$ à l'origine : $tan\beta = W_{r}/W_{\theta}$, soit $W_{\theta} = W_{r}/tan\beta$. Comme $U\vec$ est
purement orthoradial, la composante radiale de $V\vec$ est entièrement portée par $W\vec$ : $V_{r} = W_{r}$. D'où
$W_{\theta} = V_{r}/tan\beta$, et finalement
$V_{\theta} = U + W_{\theta} = U + \frac{V_{r}}{tan\beta}.$

**Commentaire du correcteur.** La lecture du triangle des vitesses de la figure 6 (angle $\beta$ entre
$W\vec_{//}$ et $U\vec$ , et non entre $W\vec_{//}$ et $V\vec_{r}$) conditionne le signe du terme en $tan\beta$ : une confusion entre $\alpha$ et
$\beta$, ou entre la composante portée par $U\vec$ et celle portée par $V\vec_{r}$, inverse le résultat.

roue
$U\vec (M)$
$\alpha$

$V\vec_{\theta} - U\vec$
$\beta$
$W\vec (M) V\vec (M)$
$V\vec_{r}$

**Figure 1** – Triangle des vitesses en un point $M$ de la roue : $V\vec = U\vec + W\vec$ , avec $\alpha$ entre $V\vec_{//}$ et $U\vec$ , $\beta$
entre $W\vec_{//}$ et $U\vec$ .

**Question 22**

**Stratégie.** On reporte $V_{\theta,e} = \omega R_{e} + V_{r,e}/tan\beta_{e}$ et $V_{\theta,s} = \omega R_{s} + V_{r,s}/tan\beta_{s}$ (question 21) dans
$\Gamma_{i} = \mu_{e}D_{v}(R_{e}V_{\theta,e} - R_{s}V_{\theta,s})$, en exprimant $V_{r,e}$ et $V_{r,s}$ en fonction de $D_{v}$ (question 18).

**Rédaction.** Avec $V_{r,e} = D_{v}/(2\pi R_{e}e_{e})$ et $V_{r,s} = D_{v}/(2\pi R_{s}e_{s})$ :

$R_{e}V_{\theta,e} - R_{s}V_{\theta,s} = \omega(R_{e}^{2} - R_{s}^{2}) + \frac{D_{v}}{2\pi} \bigl(\frac{1}{e_{e} tan\beta_{e}} - \frac{1}{e_{s} tan\beta_{s}}\bigr),$

d'où
$\Gamma_{i} = \mu_{e}D_{v} \omega (R_{e}^{2} - R_{s}^{2}) + \frac{\mu_{e}D_{v}}{2\pi}^{2} \bigl(\frac{1}{e_{e} tan\beta_{e}} - \frac{1}{e_{s} tan\beta_{s}}\bigr)$

et la puissance indiquée $\mathcal{P}_{i} = \Gamma_{i} \omega$ :

$\mathcal{P}_{i} = \mu_{e}D_{v} \omega^{2} (R_{e}^{2} - R_{s}^{2}) + \frac{\mu_{e}D_{v} \omega}{2\pi}^{2} \bigl(\frac{1}{e_{e} tan\beta_{e}} - \frac{1}{e_{s} tan\beta_{s}}\bigr).$

Le couple disponible en sortie d'arbre $\Gamma$ est inférieur au couple indiqué $\Gamma_{i}$ car une partie de la
puissance indiquée est dissipée par des **pertes mécaniques internes** à la turbine : frottements
solides dans les paliers et joints d'étanchéité, pertes par ventilation de l'arbre en rotation, frottements
visqueux résiduels de l'eau sur les parois non pris en compte dans le modèle d'écoulement parfait
adopté ici.
**Commentaire du correcteur.** La confusion entre couple indiqué (celui que le fluide transmet
réellement à la roue, calculé ici) et couple utile disponible en sortie d'arbre (après pertes mécaniques)
est le point clé de cette question : le modèle d'écoulement parfait ne peut par construction donner
accès qu'au premier.
## Partie II – Transport de l'énergie électrique

**II.1 – Transformateur de tension**

**Question 23**

**Rédaction.** Un transformateur ne peut pas fonctionner en régime continu. En régime continu, le
champ magnétique $B(t)$ est constant, donc le flux $\Phi$ à travers chaque spire est constant : $d\Phi/dt = 0$.
Par la loi de Faraday, la tension induite au secondaire $u_{2} = N_{2} d\Phi/dt$ serait alors nulle : aucune
puissance ne pourrait être transmise au secondaire. **Le fonctionnement d'un transformateur**
**repose essentiellement sur la variation temporelle du flux magnétique, donc sur un**
**régime variable.**
**Commentaire du correcteur.** Il faut relier explicitement l'absence de transmission de puissance à la nullité de $d\Phi/dt$, et non se contenter d'affirmer que « ça ne marche pas », pour que la
justification soit complète.

**Question 24**

**Rédaction.** L'équation de Maxwell-Thomson (Maxwell-flux) s'écrit

d $\vec$ iv $B\vec = 0.$

Le circuit magnétique torique canalise les lignes de champ (perméabilité relative $\mu_{r}$ suffisamment
grande pour négliger les fuites) : le champ magnétique constitue un tube de champ fermé sur luimême le long du tore. En appliquant le théorème de Green-Ostrogradsky à la portion de tube de

champ comprise entre deux sections droites quelconques du circuit (les parois latérales du tube étant,
par définition d'un tube de champ, tangentes à $B\vec$, sans flux sortant), d $\vec$ iv $B\vec = 0$ implique que le flux
de $B\vec$ sortant de cette portion est nul, donc que le flux entrant par une section égale le flux sortant
par l'autre : **le flux magnétique** $\Phi$ **est le même à travers chaque section droite du circuit**
**magnétique.**
**Commentaire du correcteur.** La conservation du flux le long du circuit magnétique n'est pas
une hypothèse supplémentaire mais une conséquence directe de d $\vec$ iv $B\vec = 0$ appliquée à un tube de
champ : c'est ce lien qu'il faut expliciter, pas seulement énoncer le résultat.

**Question 25**

**Rédaction.** L'équation de Maxwell-Faraday s'écrit

r $\vec$ ot $E\vec = -\frac{\partial B\vec}{\partial t}.$

En intégrant sur une spire du circuit primaire (théorème de Stokes), la circulation de $E\vec$ le long d'une
spire vaut $-d\Phi/dt$; sommée sur les $N_{1}$ spires (montées en série, mêmes conventions d'orientation
que la figure 7), la tension aux bornes du primaire est $u_{1} = N_{1} d\Phi/dt$. De même, au secondaire,
$u_{2} = N_{2} d\Phi/dt$ (même flux $\Phi$ par spire, cf. question 24). En divisant membre à membre :

$u_{2} = \frac{N_{2}}{N_{1}} u_{1}$

c'est la **loi de transformation des tensions**.
**Commentaire du correcteur.** Le rapport $u_{2}/u_{1} = N_{2}/N_{1}$ ne dépend que du rapport de spires,
pas de la charge : c'est cette indépendance vis-à-vis du courant secondaire qui fait du transformateur
de tension idéal un convertisseur « en tension imposée », propriété utilisée telle quelle dans la suite
du problème.

**Question 26**

**Rédaction.** Dans un milieu magnétique linéaire, homogène et isotrope, en l'ARQS magnétique,
le théorème d'Ampère s'écrit pour l'excitation magnétique $H\vec = B\vec/(\mu_{0}\mu_{r})$ :

$\oint_{\mathcal{C}} H\vec \cdot d\vec\ell = I_{enlacé}.$

En choisissant $\mathcal{C}$ le cercle moyen du tore (rayon $a$), et compte tenu du sens des enroulements (conventions des points de la figure 7 : les ampères-tours du primaire et du secondaire s'opposent) :

$H \times 2\pi a = N_{1}i_{1}(t) - N_{2}i_{2}(t).$

La perméabilité relative $\mu_{r}$ étant supposée suffisamment grande, $H = B/(\mu_{0}\mu_{r})$ reste fini (imposé
par ailleurs par la loi de Faraday, question 25) alors que $\mu_{r} \rightarrow \infty$ : il en résulte $H \approx 0$, soit

$N_{1}i_{1}(t) \approx N_{2}i_{2}(t) =\Rightarrow i_{2}(t) = \frac{N_{1}}{N_{2}} i_{1}(t)$

c'est la **loi de transformation des intensités** (le rapport des intensités est l'inverse du rapport
des tensions).
**Commentaire du correcteur.** L'argument clé, souvent occulté, est que $\mu_{r}$ grand ne rend
pas $H$ grand : c'est au contraire parce que $B$ reste fini (fixé par $u_{1}$ via la loi de Faraday) que
$H = B/(\mu_{0}\mu_{r}) \rightarrow 0$ quand $\mu_{r} \rightarrow \infty$. Confondre les deux conduirait à une conclusion inverse.

**Question 27**

**Rédaction.** Pour un transformateur idéal (enroulements de résistivité nulle, pas de fuites magnétiques, circuit magnétique sans perte), la puissance instantanée reçue au primaire est intégralement
restituée au secondaire : $u_{1}i_{1} = (N_{2}/N_{1} u_{1})\times(N_{1}/N_{2} i_{1}) = u_{1}i_{1}$, donc $p_{1} = p_{2}$ à chaque instant, et **le**
**rendement de conversion vaut** $\eta = 1$ **(100 %)**. Les pertes susceptibles de dégrader ce rendement
dans un transformateur réel sont :
— les **pertes Joule** (ou pertes cuivre) dans la résistance non nulle des enroulements primaire et
secondaire;
— les **pertes fer** dans le circuit magnétique : pertes par hystérésis (aire du cycle $B(H)$ parcouru
à chaque période) et pertes par courants de Foucault induits dans le noyau;
— les **fuites magnétiques** (flux non parfaitement canalisé par le circuit magnétique, en contradiction avec l'hypothèse $\mu_{r}$ très grande).
Les transformateurs réels de forte puissance atteignent des rendements très élevés, de l'ordre de **95**
**à 99 %**.
**Commentaire du correcteur.** Le rendement unitaire du modèle idéal n'est pas une approximation optionnelle : il découle directement de l'absence de tout mécanisme de dissipation dans les
hypothèses posées (résistivité nulle, pas de fuites); il faut le justifier par ce lien plutôt que l'énoncer
comme une évidence.

**II.2 – Tracé d'un cycle d'hystérésis**

**Question 28**

**Rédaction.** Un milieu ferromagnétique **doux** présente un cycle d'hystérésis étroit (aire faible,
donc pertes par hystérésis faibles à chaque cycle), une aimantation à saturation élevée, une perméabilité relative $\mu_{r}$ importante, et une excitation coercitive $H_{c}$ faible (le matériau se désaimante
et se remagnétise facilement) : c'est pourquoi les matériaux doux sont utilisés pour les noyaux de
transformateurs et de machines tournantes, à la différence des matériaux durs (aimants permanents,
cycle large). L'ordre de grandeur plausible de $H_{c}$ pour un matériau doux est de quelques dizaines
d'ampères par mètre, soit $H_{c} \sim 10^{1}$ **à** $10^{2} A \cdot m^{-1}$ (à comparer aux $10^{5}$- $10^{6} A \cdot m^{-1}$ d'un matériau
dur).

$B$

$B_{r}$

$H$
$H_{c}$

**Figure 2** – Allure du cycle d'hystérésis d'un milieu ferromagnétique doux : cycle étroit, champ
rémanent $B_{r}$ et excitation coercitive $H_{c}$ faibles.

**Commentaire du correcteur.** L'ordre de grandeur de $H_{c}$ est ce qui distingue qualitativement
et quantitativement un matériau doux (noyaux, quelques dizaines d'A/m) d'un matériau dur (aimants, $10^{5}$- $10^{6} A/m$) : le donner sans cet ordre de grandeur chiffré ne répond qu'à la moitié de la
question.

**Question 29**

**Stratégie.** L'ALI fonctionne en régime linéaire (contre-réaction par $C$ en parallèle sur $R$ de
rétroaction) : $i^{+} = i^{-} = 0$ et $v^{+} = v^{-}$. Le point clé est de repérer que $v^{+} = 0$ (la résistance $\sim R/2$
ne voit passer aucun courant), donc $v^{-} = 0$ (masse virtuelle), ce qui donne l'impédance d'entrée
puis, via l'hypothèse sur $i_{2}$, la relation $u_{r} = K H(t)$ attendue.
**Rédaction.** L'ALI étant idéal et en régime de fonctionnement linéaire, aucun courant n'entre
par ses bornes d'entrée. La résistance $\sim R/2$ reliant la borne $+$ à la masse ne voit donc passer aucun
courant : $v^{+} = 0$. La contre-réaction (par $C$, éventuellement en parallèle avec la résistance $R$ de
rétroaction visible sur la figure 8) impose le régime linéaire, donc $v^{-} = v^{+} = 0$ : le point d'entrée
de la résistance $R$ (en série, en amont du montage à ALI) est une **masse virtuelle**. Le courant $i(t)$
entrant dans cette résistance $R$ depuis $u_{e}$ vaut donc $i = (u_{e} - 0)/R = u_{e}/R$, d'où

$Z_{e} = -\frac{u_{e}}{i} = -\frac{u_{e}}{u_{e}/R} = -R.$

Ldàu'AorsLdeIcr,oenpddoeauirgrreuandneudettuernrasndisoefno $\vert$ r $Z$ d $m^{e}$'ea $\vert$ nt $=$ etrué $R$ rev $u=$ i $a_{e} 4$ ld' $7$ é' $0$ atam $k$ gp $\Omega$ eli1teus:tdieltrerèsastisgdoronannncadb **r** l: **a** e **i** l, **s** ee **o** sc **n** to **n** ud **a** roa **b** nn **l** ct **e** f $i$ **d** a $($ i $t$ **e** b$)$ l **s** ea **u**.p **p** Cp **p** eel **o** éc **s** op **e** u **r** arra $i$ nle $($ t $t$ m$)$ pr $\approx$ oonv $0$ tiae(gnleet

$2$
secondaire n'est chargé que par une impédance très élevée, il fonctionne quasiment à vide).
cneétgtlSeigofeuoasinscte—tletecthe'erysmptoejtuehsnètse $i$ em, le:anltoiled'rAégmimpèereno(tnhélionréèamireedd'Aummpaètréer,iaquuerséteiolnqu26e,ls'aonnssfoanirdeeteicnid)rse'é $\mu c^{r}$ ri $\rightarrow$ t, e $\infty$ n

$2$
$H(t) \times 2\pi a \approx N_{1} i_{1}(t).$

Or $i_{2}(t) \approx 0$ implique, par la loi de transformation des intensités (question 26, valable indépendamment du régime linéaire ou non du noyau, tant que l'ARQS magnétique est vérifiée), que le courant
primaire $i_{1}(t)$ n'est plus imposé par le rapport de transformation à un $i_{2}$ négligeable : c'est bien
$i_{1}(t)$ qui, seul, fixe $H(t)$. La tension $u_{r}(t) = r i_{1}(t)$ mesurée aux bornes de la résistance $r$ du circuit
primaire est donc

$u_{r}(t) = r i_{1}(t) = r \times \frac{2\pi a}{N_{1}} H(t) = K \cdot H(t) , K = \frac{2\pi ar}{N_{1}}.$

**Commentaire du correcteur.** Le point délicat est de bien distinguer les deux usages du
iptdhréééacolirsè(émdm'eoeùndt' $H$ Asmo $\approx$ np $0$ ècr)ye;cldiecain $B$, sa $($ uc $H$ ec$)$ sounnjoternta:ilriàen,élaaoinqrueneeqsutfiaeointl'oa2nu6,cvuoennueftahtiytrpatceoentrhd)èr,seee $\mu$ t $d^{r}H$ e $\rightarrow$ lirne $\infty$ ésaterpitouéunrseuugrnrlaemnmadteaéutrériarniuaoulnin(nécau'eilrsleet

directement proportionnelle à $i_{1}(t)$ grâce à l'hypothèse $i_{2} \approx 0$.

**Question 30**

**Stratégie.** Le montage à ALI est un amplificateur inverseur dont l'impédance de rétroaction est
$C$ en parallèle avec $R$ : on calcule la fonction de transfert par le pont diviseur usuel d'un montage
inverseur.
**Rédaction.** En représentation complexe, l'impédance de rétroaction (parallèle $R$ et $C$) est $Z_{f} =$
$\frac{1}{jC\omega}$
$\frac{R \times}{R +} = \frac{R}{1 + jRC\omega}$. Le montage étant un amplificateur inverseur (masse virtuelle en entrée $-$,
$\frac{1}{jC\omega}$
résistance $R$ en série côté source $u_{e}$) :

$H(j\omega) = \frac{u}{u}\frac{s}{e} = -^{\frac{Z}{R}^{f}} = -\frac{1}{1 + jRC\omega}.$

Sous la forme canonique demandée :

$H(j\omega) = \frac{H_{0}}{1 + j}, H_{0} = -1, \omega_{0} = \frac{1}{RC}.$
$\frac{\omega}{\omega_{0}}$

**Commentaire du correcteur.** Le signe $H_{0} = -1$ (et non $+1$) traduit le caractère inverseur
du montage : l'omettre serait cohérent en module mais faux en phase, ce qui importe pour la suite
(montage intégrateur, question 31).

**Question 31**

**Stratégie.** Aux fréquences très supérieures à $f_{0} = \omega_{0}/2\pi$, $\frac{H}{2}(j\omega) \approx -\omega_{0}/(j\omega)$ : c'est la fonction
de transfert d'un intégrateur. On relie ensuite $u_{e} = u_{2}$ (car $i \approx 0$ implique une chute de tension
négligeable dans l'étage 1) à $dB/dt$ par la loi de Faraday, puis on intègre.
**Rédaction.** Avec $R = 470 k\Omega$ et $C = 47 nF$, $\omega_{0} = 1/(RC) \approx 1/(470 \cdot 10^{3} \times 47 \cdot 10^{-9}) \approx$
$45 rad \cdot s^{-1}$, soit $f_{0} = \omega_{0}/2\pi \approx 7 Hz$. La fréquence de travail $f = 50 Hz$ vérifie $f \gg f_{0}$ (facteur $\sim 7$),
donc $\omega \gg \omega_{0}$ : dans ce régime,

$H(j\omega) \approx -\frac{1}{j \omega/\omega_{0}} = -\frac{\omega_{0}}{j\omega} = -\frac{1}{jRC\omega}.$

C'est la fonction de transfert d'un **montage intégrateur** : $u_{s} = -\frac{1}{jRC\omega}u_{e}$ correspond, dans le

domaine temporel, à
$u_{s}(t) = -\frac{1}{RC} \int u_{e}(t)dt +$ cste$.$

Par ailleurs, puisque $i_{2}(t) \approx 0$ (question 29), le courant traversant la résistance série de l'étage 1 est
négligeable, donc la chute de tension à ses bornes l'est aussi : la tension d'entrée du montage à ALI
est quasiment égale à la tension secondaire, $u_{e}(t) \approx u_{2}(t)$. Or, par la loi de Faraday appliquée au
secondaire (question 25, avec $\Phi = S B(t)$, section $S$ du circuit magnétique) :

$u_{2}(t) = N_{2} \frac{d\Phi}{dt} = N_{2} S \frac{dB}{dt}.$

En reportant dans l'expression de l'intégrateur :

$u_{s}(t) = -\frac{1}{RC} \int N_{2}S \frac{dB}{dt} dt +$ cste $= -\frac{N_{2}S}{RC} B(t) +$ cste$,$

soit
$u_{s}(t) = K^{\prime} \cdot B(t) , K^{\prime} = -\frac{N_{2}S}{RC}$

(à une constante d'intégration près, fixée en pratique par les conditions initiales ou par l'ajustement
du zéro de l'oscilloscope). L'intérêt de l'étage 1 est de fournir un point de mesure de $u_{2}(t)$ (aux bornes
de $R/10$) exploitable à l'oscilloscope sans perturber notablement le secondaire du transformateur :
son impédance équivalente reste très faible devant celle, très grande, présentée par le montage à ALI,
ce qui préserve l'hypothèse $i_{2}(t) \approx 0$ tout en protégeant le secondaire (rôle de limiteur de courant
de la résistance série $R$ en cas de dysfonctionnement).
**Commentaire du correcteur.** Le montage réalise ainsi $u_{s} \propto B(t)$ et, d'après la question 29,
$u_{r} \propto H(t)$ : en visualisant $u_{s}$ en fonction de $u_{r}$ à l'oscilloscope (mode XY), on obtient directement
une image du cycle $B(H)$ du matériau, à un facteur d'échelle près sur chaque axe — c'est tout l'objet
$\frac{H}{0 q}$
de ce montage de travaux pratiques. Le piège serait d'utiliser la forme exacte de $(j\omega)$ (question
30) au lieu de son équivalent haute fréquence : c'est uniquement parce que $\omega \gg \omega$ ue le montage
se comporte en intégrateur et non en simple filtre passe-bas déphasant.

**II.3 – Couplage de la centrale hydraulique au réseau EDF**

**Question 32**

**Rédaction.** La célérité des ondes électrocinétiques dans un câble coaxial est de l'ordre de la
célérité de la lumière divisée par l'indice du diélectrique, soit typiquement

$c 8 -_{1}$
$v \sim \sqrt{\epsilon_{r}} \sim 2 \cdot 10 m \cdot s$

(pour $\epsilon_{r} \sim 2$ à $3$, ordre de grandeur usuel des diélectriques employés). En admettant cet ordre
de grandeur pour la ligne aérienne considérée ici, l'approximation des régimes quasi-stationnaires
(ARQS) est valable si la taille caractéristique $L$ de l'installation est très inférieure à la longueur
d'onde $\lambda = v/f$ associée à la fréquence du réseau $f = 50 Hz$ :

$\lambda = \frac{v}{f} = \frac{2 \cdot 10^{8}}{50} = 4 \cdot 10^{6} m = 4 \cdot 10^{3} km.$

Pour une ligne de transport reliant une centrale hydroélectrique des Alpes-Maritimes à un point
de consommation régional, $L$ est de l'ordre de quelques dizaines à une centaine de kilomètres, soit
$L \sim 10^{2} km$ :
$\frac{L}{\lambda} \sim \frac{10^{2}}{4 \cdot 10^{3}} \sim 2,5 \cdot 10^{-2} \ll 1.$

**L'ARQS est donc largement valable** à l'échelle de cette ligne de transport.
**Commentaire du correcteur.** Le critère de validité de l'ARQS est bien $L \ll \lambda$, et non $L \ll c/f$
sans tenir compte du milieu de propagation : utiliser directement $c = 3 \cdot 10^{8} m \cdot s^{-1}$ au lieu de la
vitesse effective dans le câble ne change cependant pas la conclusion ici, le rapport restant très
inférieur à 1 dans les deux cas.

**Question 33**

**Rédaction.** La valeur efficace de la tension aux bornes d'une prise électrique standard en France
est
$U_{e,eff} = 230 V.$

La puissance moyenne (active) reçue par l'installation est

$\mathscr{P} = U_{e,eff} I_{e,eff} cos\varphi.$

EDF impose un facteur de puissance $cos\varphi$ proche de $1$ car, à puissance active $\mathscr{P}$ fixée, l'intensité
efficace nécessaire est $I_{e,eff} = \mathscr{P}/(U_{e,eff} cos\varphi)$ : un facteur de puissance faible impose un courant
plus élevé pour transporter la même puissance utile, ce qui accroît les pertes par effet Joule dans
les lignes (proportionnelles à $I_{e,eff}^{2}$) et impose de surdimensionner conducteurs et transformateurs
sans bénéfice énergétique — la puissance réactive ainsi véhiculée ne fait qu'osciller entre source et
récepteur sans être consommée.
EDF réalise le transport de l'énergie électrique sous très haute tension pour, à puissance transportée $\mathscr{P}$ fixée, minimiser le courant $I_{e,eff} = \mathscr{P}/(U_{e,eff} cos\varphi)$ circulant dans les lignes, et donc les
pertes Joule $r_{ligne}I_{e,eff}^{2}$ (qui varient comme $1/U_{e,eff}^{2}$ à puissance transportée fixée) sur les grandes
distances séparant les centrales des zones de consommation.
**Commentaire du correcteur.** La justification quantitative (pertes en $1/U^{2}$ et en $1/cos^{2} \varphi$
à puissance utile fixée) est ce qui distingue une réponse argumentée d'une réponse qui se contente
d'affirmer « pour réduire les pertes » sans relier explicitement la tension (ou le facteur de puissance)
au courant, seule grandeur responsable des pertes Joule.

## Partie III – L'acier des conduites forcées

**III.1 – Corrosion des conduites forcées et protection**

**Question 34**

**Stratégie.** On compare, sur le diagramme $E$-pH du fer (figure 10), le domaine du fer métallique
$Fe_{(s)}$ aux domaines de stabilité de l'eau (bornés par les deux droites en pointillés, $O_{2}/H_{2}O$ en haut
et $H_{2}O/H_{2}$ en bas).
**Rédaction.** Sur la figure 10, le domaine de $Fe_{(s)}$ se situe, pour les pH usuels des eaux naturelles
(pH $\sim 6$ à $8$), à des potentiels nettement inférieurs à la droite basse (frontière $H_{2}O/H_{2}$) délimitant le
domaine de stabilité thermodynamique de l'eau : le fer métallique se trouve donc, à ces pH, **en des-**sous du domaine de stabilité de l'eau, qu'elle soit aérée (présence d'oxygène dissous, droite haute)
ou désaérée (seul l'équilibre $H_{2}O/H_{2}$ compte). **Le fer métallique n'est donc pas thermodyna-**miquement stable au contact de l'eau : il est oxydé, soit par l'eau elle-même (dégagement de
$H_{2}$, milieu désaéré), soit, plus efficacement, par le dioxygène dissous (milieu aéré).

$E$ (V)

$Fe_{(aq)}^{3+}$

$O_{2}/H_{2}O$

$2_{+} Fe_{2}O_{3}(s)$ **/** $Fe_{3}O_{4}(s)$
$Fe_{(aq)}$

pH
**0 2 4 6 8 10 12 14**

$H_{2}O/H_{2}$

$Fe_{(s)}$ **(immunité)**
**corrosion (aq)**

**Figure 3** – Diagramme $E$-pH du fer, simplifié : domaines d'immunité ( $Fe_{(s)}$), de corrosion (espèces dissoutes $Fe^{2+}$, $Fe^{3+}$, $FeOH^{+}$, $FeO_{2}^{2-}$) et de passivation (oxydes/hydroxydes $Fe_{2}O_{3}$, $Fe_{3}O_{4}$,
$Fe(OH)_{2}$), comparés au fuseau de stabilité de l'eau (droites pointillées).

**Commentaire du correcteur.** Le diagramme distingue trois types de domaines qu'il faut
nommer précisément : immunité ( $Fe_{(s)}$, le métal ne réagit pas), corrosion (espèces dissoutes, le
métal se dissout) et passivation (oxydes ou hydroxydes solides, susceptibles de former une couche
protectrice cinétiquement, bien que le métal soit thermodynamiquement instable). La question porte
sur la stabilité thermodynamique, pas cinétique : la passivation observée en pratique à pH élevé
n'invalide pas la conclusion d'instabilité thermodynamique du fer métallique.

**Question 35**

**Stratégie.** On construit graphiquement le potentiel mixte du système fer + magnésium connectés
électriquement, en superposant la branche anodique de $Mg$ à celles de $Fe$ et de $H^{+}$ sur les courbes
intensité-potentiel (figure 11).

**Rédaction.** Sur la figure 11, la branche anodique $Mg_{(s)} \rightarrow Mg_{(aq) 2+}^{2+}$ démarre à un potentiel très

npcoélungsadtufiaift,cenileeetmnteefmnetre,noltxeisyndfdaéerbuilexeurqmàuéecteallueuxifdesreo.nlaEtbnimrarpnelocihsaéenstaanéuoledcmitqrêuimqeue $F$ e $e$ m $p^{(s}$ o $e^{)}$ tne $\rightarrow$ tntu $F$ ien $e$ l $e^{(a}(^{q}$ l $é^{)}$ elue:crlterpmoodainegtndédeseiumfmoangecnstétisobinuenameumcàoeunlpat

commun, ou « potentiel mixte » $E_{mixte}$), déterminé par l'égalité entre le courant anodique total et
le courant cathodique total (réduction de $H^{+}$, ou de $O_{2}$ en milieu aéré) sur l'ensemble de la surface
métallique connectée.

$i$ **(mA)**

$2_{+} Fe \rightarrow Fe^{2+}$
$Mg \rightarrow Mg$

$E$**/ENH (V)**

$H^{+} \rightarrow H_{2}$

$E$ **mixte** $E_{corr,Fe seul}$

**Figure 4** – Construction graphique du potentiel mixte : en couplant Fe et Mg, le point de fonctionnement commun $E_{mixte}$ (intersection anodique $Mg$ / cathodique $H^{+}$) est très inférieur au potentiel
de corrosion du fer seul $E_{corr,Fe seul}$, et se situe sous le seuil d'oxydation anodique du fer : le fer est
protégé, le magnésium se dissout à sa place.

Le point de fonctionnement du système couplé se situe, sur la figure 11, à un potentiel inférieur
as **le** uur **f** p **e** loe **r** tfe **p** enr **a** t **r** eies **d** ltd **e** n **s** eud **b** l é( **lo** poua **c** r **s** nt **d** édg **e** eli **m** lgae **a** ab **g** br **n** laen **é**)c, **s** h **i** l **u** ee **m** faenr:ondce'ieqssuteelce $F$ o $e$ prrr $\rightarrow$ oindce $F$ ip $ep^{2}$ e $a^{+}$ sd.:e **O** dlaa **u** n **pi** s**,r** c **iol** e **t** s **ees** c **ct** o **t** n **ieo** d **nn** it **v** i **ci** o **sa** n **at** s **gh**, **eo** le **adb** c **i** o **qle** u **u** r **ed** an **ep** t **ap** a **rr** n **oa** o **tn** d **é** i **og** q **d** u **eer** e

**sacrificielle**, le magnésium jouant le rôle d'anode (il se dissout) tandis que la conduite en fer,
polarisée cathodiquement, est protégée.
**Commentaire du correcteur.** La construction graphique doit explicitement placer le potentiel
mixte à l'intersection des courbes (égalité des valeurs absolues des courants anodique et cathodique,
condition d'électroneutralité du système couplé isolé), et vérifier qu'il tombe bien dans une zone où
le courant anodique du fer est nul : se contenter d'affirmer que « Mg est plus réducteur que Fe »
sans exploiter la construction graphique demandée ne répond pas complètement à la question posée.

**Question 36 (** $\star$**)**

**Stratégie.** Résolution de problème : il faut évaluer le courant total nécessaire à partir de la
densité de courant de protection et de la surface latérale de la conduite enterrée, puis en déduire la
charge totale sur la durée $\Delta t$, et enfin le nombre d'électrodes de magnésium à partir de la charge
disponible par électrode.

**Hypothèses de travail et grandeurs introduites.**
— La conduite, de longueur $\ell = 100 m$ et de diamètre $D = 30 cm$, est assimilée à un cylindre
dont on ne protège que la **surface latérale** extérieure $S_{cond} = \pi D\ell$ (on néglige les surfaces
des extrémités, négligeables devant la surface latérale pour $\ell \gg D$).
— La densité de courant de protection $j = 11 mA \cdot m^{-2}$ est supposée **uniforme** sur toute la surface de la conduite (hypothèse de répartition homogène du courant de protection, raisonnable

si les électrodes sacrificielles sont réparties le long de la conduite).
— Chaque électrode de magnésium, de masse $m_{électrode} = 5,0 kg$, délivre une charge totale
$Q_{électrode} = m_{électrode} \times Q_{m}$ avant d'être intégralement consommée (on suppose que l'électrode
est utilisée jusqu'à épuisement complet, sans marge de sécurité supplémentaire).
— On néglige toute variation de la densité de courant nécessaire au cours des 5 années (vieillissement du revêtement, variation de résistivité du sol, etc.) : $j$ est supposé constant sur toute
la durée $\Delta t$.
— La résistivité du sol $\varrho_{sol}$ n'intervient pas dans ce bilan de charge globale : elle serait nécessaire
pour dimensionner la résistance de prise de terre de chaque électrode individuelle (répartition
géométrique fine), question qui n'est pas posée ici.
**Rédaction.** Surface latérale de la conduite (avec $\pi \approx 3$, calculatrices interdites) :

$S_{cond} = \pi D\ell \approx 3 \times 0,30 \times 100 = 90 m^{2}.$

Courant total nécessaire à la protection de la conduite :

$I = j \times S_{cond} = 11 \cdot 10^{-3} \times 90 \approx 1,0 A .$

Sur $\Delta t = 5$ ans $= 5 \times 365 \times 24 h \approx 4,4 \cdot 10^{4} h$, la charge totale à fournir est

$Q_{tot} = I \times \Delta t \approx 1,0 \times 4,4 \cdot 10^{4} = 4,4 \cdot 10^{4} A \cdot h.$

Charge disponible par électrode de magnésium :

$Q_{électrode} = m_{électrode} \times Q_{m} = 5,0 \times 1,1 \cdot 10^{3} = 5,5 \cdot 10^{3} A \cdot h.$

Nombre d'électrodes nécessaires :

$n = = \frac{4,4 \cdot 10^{4}}{5,5 \cdot 10^{3}} \approx 8,0.$
$Q_{tot}$
$Q_{électrode}$

Il faut donc disposer de l'ordre de $n \approx 8$ **blocs de magnésium** le long de la conduite (soit environ
un bloc tous les $100/8 \approx 12 m$), un arrondi à $n = 9$ étant une marge de sécurité raisonnable compte
tenu des approximations faites (en particulier $\pi \approx 3$, qui sous-estime légèrement la surface réelle).

**Commentaire du correcteur.** Une résolution de problème est notée sur la démarche autant que
sur le résultat chiffré : lister explicitement les grandeurs introduites (surface latérale seule retenue,
hypothèse de répartition uniforme du courant, consommation totale de l'électrode) est plus valorisé
qu'une simple application numérique sans justification. Le piège est d'inclure la résistivité du sol
dans un calcul où elle n'intervient pas : mieux vaut le signaler explicitement que de l'utiliser à tort
dans une formule inventée.

**III.2 – Réduction des oxydes de fer par le monoxyde de carbone gazeux**

**Question 37**

**Stratégie.** La réaction cherchée, réduction de $Fe_{2}O_{3}$ en $Fe_{3}O_{4}$ par $CO$, s'obtient en combinant
l'inverse de la réaction [4] (qui produit $Fe_{2}O_{3}$ à partir de $Fe_{3}O_{4}$) avec la réaction [5] (oxydation de
$CO$), de manière à éliminer $O_{2}$, absent de l'équation-bilan recherchée.
de [ **R** 4] **é** e **d** t **a** [ **c** 5 **t**] **i**: **on.** La réaction $3Fe_{2}O_{3(s)}+CO_{(g)} \leftrightharpoons 2Fe_{3}O_{4(s)}+CO_{2(g)}$ s'obtient en sommant l'inverse

$\Delta_{r}G^{\circ}(T) = \Delta_{r}G_{5}^{\circ}(T) - \Delta_{r}G_{4}^{\circ}(T) = \bigl( - 282,1 + 86,70 \cdot 10^{-3}T\bigr) - \bigl( - 250,0 + 140,50 \cdot 10^{-3}T\bigr)$

$\Delta_{r}G^{\circ}(T) = -32,1 - 53,80 \cdot 10^{-3} T ($ en $kJ \cdot mol^{-1}).$

Sur $T \in [500 K,1500 K]$, les deux termes sont négatifs, donc $\Delta_{r}G^{\circ}(T)$ est une fonction strictement
décroissante de $T$, négative sur tout l'intervalle :

$\Delta_{r}G^{\circ}(500) = -32,1 - 26,9 = -59,0 kJ \cdot mol^{-1} < 0,$
$\Delta_{r}G^{\circ}(1500) = -32,1 - 80,7 = -112,8 kJ \cdot mol^{-1} < 0.$

$\Delta_{r}G^{\circ}(T) < 0$ **sur tout le domaine** $[500 K,1500 K]$ **: la réduction de** $Fe_{2}O_{3}$ **en** $Fe_{3}O_{4}$ **par le**
**monoxyde de carbone est thermodynamiquement favorisée dans tout ce domaine.**
**Commentaire du correcteur.** Il faut combiner les réactions [4] et [5] de façon à faire disparaître
$O_{2}$, qui n'apparaît pas dans la réaction visée : le repérer par un bilan des espèces (et non par
tâtonnement numérique) évite l'erreur de signe la plus fréquente sur ce type de combinaison linéaire
de réactions.

**Question 38**

**Stratégie.** On identifie les degrés d'oxydation du fer et du carbone de part et d'autre de la réaction $[a]$, puis on dénombre les paramètres intensifs indépendants du système à l'équilibre (variance).
**Rédaction.** Dans $Fe_{3}O_{4}$ (oxyde mixte $FeO\cdot Fe_{2}O_{3}$), le degré d'oxydation moyen du fer est $+8/3$;
dans $Fe_{(s)}$, il est $0$ : le fer est donc **réduit** (gain d'électrons). Dans $CO$, le carbone est au degré $+II$;
dans $CO_{2}$, au degré $+IV$ : le carbone est **oxydé**. **Il s'agit bien d'une réduction de l'oxyde**
$Fe_{3}O_{4}$ **par le monoxyde de carbone**, qui joue le rôle de réducteur (lui-même oxydé en $CO_{2}$).
Le système physico-chimique comporte $4$ constituants ( $Fe_{3}O_{4(s)}$, $CO_{(g)}$, $Fe_{(s)}$, $CO_{2(g)}$) répartis
en $3$ phases (deux solides purs distincts, une phase gazeuse), liés par une unique relation chimique
indépendante à l'équilibre. Le nombre de constituants indépendants est donc $C = 4 - 1 = 3$, et la
règle des phases de Gibbs donne la variance

$v = C + 2 - \varphi = 3 + 2 - 3 = 2 .$

**Le système possède au maximum** $2$ **degrés de liberté** (par exemple $T$ et $P$, les fractions
molaires en phase gazeuse à l'équilibre en étant alors déterminées).
**Commentaire du correcteur.** Chaque solide pur constitue une phase à lui seul et ne contribue
aucun paramètre de composition (activité imposée égale à 1) : c'est ce qui limite les paramètres intensifs indépendants à $T$, $P$ et une seule fraction molaire gazeuse, sans qu'il faille en outre décompter
séparément les deux solides comme des degrés de liberté compositionnels.

**Question 39**

**Stratégie.** La réaction $[a]$ s'obtient en combinant [5] et [2] pour éliminer $O_{2}$ ; on relie ensuite
$\Delta_{r}G_{a}^{\circ}(T)$ à $K_{a}^{\circ}(T)$ par $\Delta_{r}G^{\circ} = -RT lnK^{\circ}$.
à [5 **R**] : **édaction.** La réaction [a], $\frac{1}{4}Fe_{3}O_{4(s)} + CO_{(g)} \leftrightharpoons \frac{3}{4}Fe_{(s)} + CO_{2(g)}$, s'obtient en retranchant [2]

$\bigl(CO + \frac{1}{2}O_{2} \leftrightharpoons CO_{2}\bigr) - \bigl(\frac{3}{4}Fe + \frac{1}{2}O_{2} \leftrightharpoons \frac{1}{4}Fe_{3}O_{4}\bigr) : CO + \frac{1}{4}Fe_{3}O_{4} \leftrightharpoons CO_{2} + \frac{3}{4}Fe,$

qui est bien la réaction [a]. Donc

$\Delta_{r}G_{a}^{\circ}(T) = \Delta_{r}G_{5}^{\circ}(T) - \Delta_{r}G_{2}^{\circ}(T) = \bigl( - 282,1 + 86,70 \cdot 10^{-3}T\bigr) - \bigl( - 272,5 + 78,10 \cdot 10^{-3}T\bigr)$

$= -9,6 + 8,60 \cdot 10^{-3} T (kJ \cdot mol^{-1}).$

Avec $\Delta_{r}G_{a}^{\circ}(T) = -RT lnK_{a}^{\circ}(T)$ et $R = 8,3 \cdot 10^{-3} kJ \cdot K^{-1} \cdot mol^{-1}$ :

$\circ \circ$
$lnK_{a}(T) = -\frac{\Delta_{r}G_{a}(T)}{RT} = \frac{9,6 - 8,60 \cdot 10^{-3}T}{8,3 \cdot 10^{-3} T} = \frac{9,6}{8,3 \cdot 10^{-3}} \times \frac{1}{T} - \frac{8,60}{8,3}.$

Numériquement, $9,6/8,3 \cdot 10^{-3} \approx 1,16 \cdot 10^{3}$ et $8,60/8,3 \approx 1,04$, soit

$lnK_{a}^{\circ}(T) \approx \frac{1160}{T} - 1,04 \approx \frac{1155}{T} - 1,03$

aux arrondis près de l'énoncé. $\square$

**Commentaire du correcteur.** La vérification numérique doit être conduite jusqu'au bout
(et non arrêtée à l'expression littérale de $\Delta_{r}G_{a}^{\circ}(T)$) : c'est la concordance des deux coefficients
numériques, $1155$- $1160$ et $1,03$- $1,04$, qui valide la combinaison de réactions choisie.

**Question 40**

**Stratégie.** On examine le signe de $\Delta\nu_{gaz}$ pour l'effet de la pression (loi de Le Chatelier–Van't
Hoff), puis le signe de $\Delta_{r}H_{a}^{\circ}$, identifié par la loi de Van't Hoff à partir de $\Delta_{r}G_{a}^{\circ}(T) = \Delta_{r}H_{a}^{\circ}-T\Delta_{r}S_{a}^{\circ}$,
pour l'effet de la température.
**Rédaction.** Dans la réaction [a], $CO_{(g)}$ est consommé et $CO_{2(g)}$ est produit, dans un rapport
stœchiométrique $1$ pour $1$ (les espèces solides ne contribuent pas à la phase gazeuse) : $\Delta\nu_{gaz} = 1-1 =$
$0$. Une augmentation de pression, à température et composition (fractions molaires gazeuses) fixées,
**ne déplace pas l'équilibre** : le quotient réactionnel $Q_{r} = P_{CO2}/P_{CO} = x_{CO2}/x_{CO}$ ne dépend
pas explicitement de la pression totale $P$ lorsque $\Delta\nu_{gaz} = 0$ (les deux pressions partielles sont
proportionnelles à $P$, leur rapport en est indépendant).
En identifiant $\Delta_{r}G_{a}^{\circ}(T) = \Delta_{r}H_{a}^{\circ} - T\Delta_{r}S_{a}^{\circ}$ avec le résultat de la question 39, $\Delta_{r}G_{a}^{\circ}(T) =$
$-9,6 + 8,60 \cdot 10^{-3}T$, on obtient $\Delta_{r}H_{a}^{\circ} = -9,6 kJ \cdot mol^{-1} < 0$ (réaction **exothermique**) et
$\Delta_{r}S_{a}^{\circ} = -8,60 J \cdot K^{-1} \cdot mol^{-1}$. La loi de Van't Hoff (ou, de façon équivalente, la loi de modération de Le Chatelier) indique qu'une augmentation de température déplace un équilibre dans le sens
**endothermique** : ici, le sens direct (réduction du fer) étant exothermique, **une augmentation de**
**température déplace l'équilibre dans le sens indirect (reformation de** $Fe_{3}O_{4 \circ}$ **et de** $CO$**)**, défavorisant la réduction. Ceci est cohérent avec l'expression de la question 39 : $\frac{dlnK_{a}}{dT} = -\frac{1155}{T^{2}} < 0$,

donc $K_{a}^{\circ}$ décroît quand $T$ augmente.

**Commentaire du correcteur.** L'effet de la pression et l'effet de la température répondent
à deux critères différents ( $\Delta\nu_{gaz}$ pour la pression, $\Delta_{r}H^{\circ}$ pour la température) : les confondre, ou
invoquer Le Chatelier pour la pression sans vérifier au préalable que $\Delta\nu_{gaz} /= 0$, est l'erreur la plus
fréquente sur ce type de question.

**Question 41**

**Stratégie.** À l'équilibre, la loi d'action des masses donne directement $r_{eq}$ en fonction de $K_{a}^{\circ}(T)$
(les activités des solides purs valant 1).
**Rédaction.** La constante d'équilibre de la réaction [a] s'écrit

**eq** $\circ$ **eq**
$K_{a}^{\circ}(T) = \frac{(P_{CO2}/P )}{eq \circ (P /P )} = \frac{P_{CO2}}{eq P} = r_{eq},$

$CO CO$
les activités des phases condensées pures ( $Fe_{3}O_{4(s)}$, $Fe_{(s)}$) valant $1$ et ne contribuant donc pas au
quotient. D'où, avec le résultat de la question 39 :

$r_{eq}(T) = K_{a}^{\circ}(T) = exp\bigl(\frac{1155}{T} - 1,03\bigr).$

Si, à un instant $t$, le rapport des pressions partielles $r = P_{CO2}/P_{CO}$ (quotient réactionnel $Q_{r,a}$)
est **supérieur** à $r_{eq}(T)$, alors $Q_{r,a} > K_{a}^{\circ}(T)$ : d'après le critère d'évolution spontanée (signe de

$-\Delta_{r}G = RT ln(K^{\circ}/Q_{r})$, négatif dans ce cas), le système évolue dans le **sens indirect** (sens $2$,
lreétdroiogxryaddee)d:e $C$ ca $Or_{2}$ boente $F$) $e,_{(}j_{s}u_{)}$ srqéua'gàiscseenqtupeo $r$ urdirmefionrumeeert $C$ r $O$ ejoeitgn $F$ e $e_{3}rO_{4}\left(T_{s)})$ (.réoxydation partielle du fer par
**eq**
**Commentaire du correcteur.** Le critère d'évolution ( $Q_{r}$ comparé à $K^{\circ}$, et non l'inverse) doit
être manié avec la convention de sens cohérente avec l'écriture de la réaction [a] telle que donnée
dans l'énoncé (sens direct = réduction du fer) : une inversion du sens de comparaison conduirait à la
conclusion opposée, physiquement incohérente avec le sens exothermique identifié à la question 40.

**FIN**
