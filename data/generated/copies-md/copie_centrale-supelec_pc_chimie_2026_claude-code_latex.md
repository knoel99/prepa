# Copie de concours — Épreuve de Chimie

Concours Centrale-Supélec 2026 — filière PC — 4 heures
Impact écologique de la production de sucre à partir de betterave

**Avertissement.** Le rapport du jury de la session 2026 n'est pas publié au moment où ce document
est rédigé. Cette copie a donc été écrite à partir du seul énoncé et des programmes officiels de PCSI
et de PC (arrêté de 2021) : rien n'y est attribué à un jury. Les blocs « Commentaire du correcteur
» signalent les pièges intrinsèques de chaque question — hypothèses oubliées, cas dégénérés, erreurs
de calcul classiques — et les exigences que le programme rend explicites.

**Thème et fil directeur.** Le sujet suit une molécule unique, le saccharose, depuis sa structure
jusqu'à son procédé de production, en interrogeant à chaque étape le coût écologique. La partie A est
une partie de chimie moléculaire et de cinétique : structure des oses, cyclisation (thermodynamique
de l'équilibre pyranose/furanose via la théorie du complexe activé), puis hydrolyse suivie par
polarimétrie. La partie B est une partie de génie des procédés : diffusion et osmose dans le
diffuseur, équilibre hétérogène de décomposition du calcaire, bilans de matière et bilans thermiques
sur des évaporateurs, titrage coulométrique de Karl-Fischer. La partie C traite deux voies de lutte
biologique contre le puceron : la synthèse de la (+)-népétalactone (oxydation allylique, oxydation
ménagée, addition de Michael intramoléculaire, CPG chirale) et la trimérisation catalytique de
l'isoprène (orbitales moléculaires par fragments, cycle catalytique organométallique).
Le fil directeur est constant : une même grandeur se lit tantôt à l'échelle moléculaire, tantôt à
l'échelle du réacteur. La pression osmotique de la question 20 est la traduction macroscopique du
potentiel chimique de la question 17 ; le débit de vapeur vive de la question 31 est la traduction
industrielle de l'enthalpie de vaporisation ; la sélectivité de la question 48 est la traduction cinétique
du diagramme d'orbitales de la question 45.

**Carte stratégique.** L'énoncé annonce trois parties indépendantes : on peut les attaquer dans
n'importe quel ordre, et il faut le faire, car elles ne sont pas d'égale difficulté. Trois remarques de
méthode, tirées de la seule lecture du sujet :

• **Trois questions sont soulignées** dans l'énoncé — Q15, Q16 et Q32 — ce qui signifie, d'après
l'avertissement liminaire, qu'elles sont « peu ou pas guidées », qu'elles « demandent de l'initiative
» et que « le barème valorise la prise d'initiative ». Pour Q15 et Q16 la démarche attendue est une
exploitation graphique complète (choix de la grandeur à linéariser, tableau de valeurs, régression,
conclusion chiffrée) ; pour Q32, il faut poser soi-même l'hypothèse énergétique qui relie deux effets
successifs.
• **Les questions à fort rendement** sont celles où une donnée numérique tombe directement :
Q12, Q20, Q23, Q29 à Q31, Q35, Q42, Q43. Elles se traitent en quelques lignes et ne doivent
jamais être sacrifiées.
• **Les questions coûteuses** sont Q5 à Q9 (chaîne de démonstrations formelles où une erreur de
signe se propage), Q19 (démonstration de la loi de van 't Hoff, à mener avec les hypothèses
explicitées), Q41 et Q45 (mécanisme et diagramme d'orbitales, où l'on attend un dessin et non
une description). En chimie organique, on dessine : une structure décrite en français ne rapporte
rien.

**Conventions.** Les nombres d'onde sont en c $m^{-1}$, les pressions en bar avec $P^{\circ} = 1$ bar, les
concentrations rapportées à $c^{\circ} = 1$ mol $\cdot L^{-1}$. On note $R = 8,31$ J $\cdot K^{-1}\cdot$ mo $l^{-1}$ et $F = 96485$ C $\cdot$ mo $l^{-1}$.
Les régressions linéaires ont été conduites par la méthode des moindres carrés sur l'ensemble des
points fournis.
## Partie A — Étude structurale du saccharose

**I — Le saccharose : un disaccharide**
### Q1

**Stratégie.** On lit la figure 1 groupe par groupe, en distinguant les alcools selon leur classe :
c'est cette distinction qui commandera toute la réactivité ultérieure (oxydation ménagée en Q39,
hémiacétalisation en Q3).

**Rédaction.** Les deux hexoses sont des isomères de formule brute $C_{6}H_{12}O_{6}$.
D-glucose : un groupe **aldéhyde** (carbone $n^{\circ}$ 1, $-CHO$) ; quatre groupes **hydroxyle** portés
chacun par un carbone lié à deux autres carbones, soit quatre **alcools secondaires** (C2, C3, C4,
C5) ; un groupe hydroxyle porté par C6, soit un **alcool primaire**. Le D-glucose est donc un
polyhydroxyaldéhyde : c'est un aldose (aldohexose).
D-fructose : un groupe **cétone** (carbone $n^{\circ}$ 2, $C=O$ encadré de deux carbones) ; deux **alcools**
**primaires** (C1 et C6) et trois **alcools secondaires** (C3, C4, C5). Le D-fructose est une
polyhydroxycétone : c'est un cétose (cétohexose).

glucose : aldéhyde $+ 4$ alcools II $+ 1$ alcool I $;$ fructose : cétone $+ 3$ alcools II $+ 2$ alcools I

**Commentaire du correcteur.** Question de prise en main, mais deux fautes s'y logent. La
première est de répondre « alcool » sans préciser la classe : le programme de PCSI exige de «
déterminer le ou les produits d'oxydation d'un alcool selon sa classe », et l'énoncé y reviendra en
Q39. La seconde est d'appeler « acide carboxylique » le motif $-CHO$ voisin d'un $-OH$ : dans une
forme ouverte, l'aldéhyde et l'hydroxyle sont portés par des carbones différents, il n'y a ni acide ni
ester ni hémiacétal. L'hémiacétal n'apparaît qu'après cyclisation (Q3).
### Q2

**Stratégie.** Classement CIP des quatre substituants de C2, puis lecture du sens de rotation sur la
représentation de la figure 1 en tenant compte de la position de l'atome de plus faible priorité — ici
l'hydrogène est sur une liaison en trait gras, donc vers l'observateur : le sens apparent devra être
inversé.

**Rédaction.** Les quatre substituants de C2 sont $OH$, $C1$, $C3$ et $H$.

• $OH$ : l'oxygène ( $Z = 8$) est l'atome de plus fort numéro atomique $\Rightarrow$ priorité **a**.

• $C1$ porte $(O,O,H)$ — la double liaison $C=O$ compte pour deux oxygènes par duplication d'atome.

• $C3$ porte $(O,C,H)$.

• $(O,O,H) > (O,C,H)$ donc $C1 =$ **b**, $C3 =$ **c**, et $H =$ **d**.

Sur la figure 1, C2 est un sommet « haut » du zigzag : C1 part vers le bas à gauche et C3 vers le bas
à droite (tous deux dans le plan de la feuille), $OH$ est en pointillés vers le haut à droite (en arrière)
et $H$ en trait gras vers le haut à gauche (en avant). En projetant sur le plan de la feuille, la séquence
u $O$ n $H$ se $\rightarrow$ ns $C$ a $1$ pp $\rightarrow$ ar $C$ en $3$ ts $S$ e.liCtodmanmsele $H$ s,ednes ptrluigsofnaoibmleétprirqioureit(éh,apuoti-ndtreoivteers $\rightarrow$ l'obbasse-rgvaautcehuer, $\rightarrow$ il fbaaust-dinrovietres)e,rs:oit

C2 est de configuration $R$

Le même raisonnement appliqué à C3, C4 et C5 donne respectivement $S$, $R$ et $R$. La chaîne la plus
longue comporte six carbones et la fonction principale est l'aldéhyde (suffixe -al, carbone $n^{\circ}$ 1) ; les
cinq groupes hydroxyle sont nommés en préfixe :

D-glucose $= (2R,3S,4R,5R)$- $2,3,4,5,6$-pentahydroxyhexanal

**Commentaire du correcteur.** Trois pièges classiques. (i) Oublier la duplication d'atome sur
la double liaison $C=O$ : sans elle, C1 vaudrait $(O,H)$ et le classement serait faussé. (ii) Oublier
l'inversion finale : sur cette représentation c'est l'hydrogène, et non le substituant de plus faible
priorité vu de derrière, qui est en avant. (iii) Nommer le composé « acide » ou « -ol » : la fonction
principale est l'aldéhyde, elle impose le suffixe et la numérotation $C1 = CHO$. Le descripteur « D »
n'est pas un descripteur CIP : il ne remplace jamais $(2R,3S,4R,5R)$.
### Q3

**Stratégie.** La cyclisation est une **hémiacétalisation intramoléculaire** catalysée par les ions
$H^{+}$. Le mécanisme limite en trois actes est au programme de PCSI : activation électrophile du
carbonyle par protonation, addition nucléophile de l'alcool, puis déprotonation. La régiosélectivité
vient du choix de l'hydroxyle : seul celui de C5 conduit à un cycle à six chaînons (peu tendu), d'où
la forme pyranose.

**Rédaction.** Acte 1 — activation électrophile. Un doublet non liant de l'oxygène du carbonyle
capte un proton de $H_{3}O^{+}$ ; l'ion oxonium formé porte une charge délocalisée sur le carbone C1, dont
le caractère électrophile est fortement accru.
Acte 2 — addition nucléophile intramoléculaire. Un doublet non liant de l'oxygène de l'hydroxyle
porté par C5 attaque C1. L'état de transition referme un cycle à six atomes ( $O$, C1, C2, C3, C4,
C5) : c'est la géométrie la plus accessible, d'où la régiosélectivité.
Acte 3 — déprotonation. Une molécule d'eau arrache le proton porté par l'oxygène du cycle,
libérant l'hémiacétal cyclique — le glucopyranose — et régénérant $H_{3}O^{+}$ : le proton est bien un
**catalyseur**.

`Acte 1` **— protonation du carbonyle**
$OH OH$

$H$
$HO C$

$OH OH O$
$H-OH_{2}^{\oplus}$

`Acte 2` **— addition nucléophile intramoléculaire de l'hydroxyle de C5 sur C1**
$OH OH$

$H$
$HO C$

$OH OH \oplus OH$

`Acte 3` **— déprotonation par l'eau, et produit : le glucopyranose**
$OH OH$

$CH_{2}OH OH CH_{2}OH OH$

$\oplus O OH O OH$

$H OH_{2}$

Figure 1: Mécanisme limite de l'hémiacétalisation intramoléculaire du D-glucose en milieu acide. La
régiosélectivité vient de l'acte 2 : l'hydroxyle porté par C5 est le seul dont l'attaque ferme un cycle
à six chaînons. Le carbone anomérique du produit porte un $OH$ et un $OR$ : c'est un hémiacétal.
Chaque acte est renversable.

**Commentaire du correcteur.** Le mécanisme doit être écrit avec le formalisme des flèches
courbes, chaque flèche partant d'un doublet et arrivant sur un site déficitaire — décrire les étapes
en français ne vaut rien ici. Deux erreurs fréquentes : commencer par déprotoner l'alcool (le milieu
est acide : il n'y a pas d'alcoolate) ; et oublier la troisième étape, qui seule régénère le catalyseur
et donne un produit neutre. Enfin, chaque acte est renversable — c'est ce caractère renversable qui
permettra la mutarotation évoquée en note du tableau des pouvoirs rotatoires.
### Q4

**Stratégie.** On raisonne sur une absence de bande : la forme ouverte porte un $C=O$, la forme
cyclique n'en porte pas. Le spectre tranche donc directement.

**Rédaction.** Lecture de la figure 3 :

• bande très intense et très large entre $3600$ et $3100$ c $m^{-1}$ (minimum de transmittance $\approx 22\%$ vers

$3350$ c $m^{-1}$) : vibration d'élongation $O-H$ ( $3300$– $3600$ c $m^{-1}$), élargie par les liaisons hydrogène ;
• bandes intenses entre $2970$ et $2850$ c $m^{-1}$ (transmittance descendant à $\approx 5\%$) : élongations $C-H$
( $2910$– $2970$ c $m^{-1}$) ;
• ligne de base plate, à $\approx 92\%$ de transmittance, sur tout l'intervalle $2500$– $1500$ c $m^{-1}$ ;

• forêt de bandes intenses au-dessous de $1500$ c $m^{-1}$ (empreinte digitale, élongations $C-O$).

Le point décisif est le troisième : **aucune bande n'apparaît dans l'intervalle** $1710$**–** $1750$ **c** $m^{-1}$,
domaine de la vibration d'élongation $C=O$. Or la forme ouverte du D-glucose porte un groupe
aldéhyde, dont l'élongation $C=O$ est l'une des bandes les plus intenses de l'infrarouge. Si cette
forme était présente en proportion notable, elle serait visible. Son absence, à la sensibilité de la
méthode près (quelques pour cent), impose que la forme ouverte soit ultra-minoritaire :

en solution aqueuse, le D-glucose est présent quasi exclusivement sous forme cyclique (hémiacétal)

On note au passage l'absence de bande à $1580$– $1620$ c $m^{-1}$ : il n'y a pas non plus de forme énolique.

**Commentaire du correcteur.** Le raisonnement porte sur une absence, ce qui suppose de citer
la bande attendue et son intervalle : « je ne vois pas de $C=O$ » sans donner $1710$– $1750$ c $m^{-1}$ ne
démontre rien. Attention aussi à ne pas conclure à partir de la bande $O-H$ : elle est présente dans les
deux formes (et le solvant est l'eau), elle ne discrimine pas. Enfin, la conclusion est quantitativement
prudente : l'infrarouge ne prouve pas l'absence totale de forme ouverte, il prouve qu'elle est sous le
seuil de détection — ce qui suffit à justifier l'adjectif « quasi-exclusive » de l'énoncé.
### Q5

**S** pa **t** r **ra** l **t** e **ég** m **i** ê **e** m**.** eLceosmdpeluexxeacatcetsivéélém$/=$ e.ntaIilressuffioptpods'éécsr—ireclyaclrisealattioionn $0$ d $\rightarrow$'Ey $i$ reitngoupvoerutrurceha $i$ c $\rightarrow$ un $0$ e—t dpeasfsaeinret
$i$
le rapport : la différence des deux enthalpies libres d'activation est l'enthalpie libre standard de
réaction.

**Rédaction.** Notons $G^{\circ}(0)$, $G^{\circ}(i)$ et $G^{\circ}(/=_{i})$ les enthalpies libres molaires standard de la forme
ouverte, de la forme cyclique $i$ et du complexe activé qui les relie. Par hypothèse, un unique
complexe activé sépare les deux minima, et il est situé au-dessus des deux (la forme ouverte étant
d'énergie supérieure à celle des formes cycliques, $/=_{i}$ est bien un maximum sur le chemin réactionnel).
La relation d'Eyring, appliquée aux deux actes élémentaires — tous deux unimoléculaires, donc de
même facteur préexponentiel $k_{B}T/(hC^{\circ})$ — donne

$/= /=$
$k_{0i} = \frac{k_{B}T}{hC^{\circ}} e^{-\frac{\Delta G0\rightarrow i}{RT}}, k_{i0} = \frac{k_{B}T}{hC^{\circ}} e^{-\frac{\Delta Gi\rightarrow0}{RT}},$

$/= \circ \circ /= \circ \circ$
apvréeecx $\Delta$ po $Gn_{0}e_{\rightarrow}$ n $t_{i}$ ie $=$ l se $G$ si $($ m$/=p_{i}$ l$)$ ifi$-$ e $G$: $(0)$ et $\Delta G_{i\rightarrow0} = G (/=_{i}) - G (i)$. En faisant le rapport, le facteur

$\frac{k_{i0}}{k_{0i}} = exp\Bigl(-\frac{\Delta G_{i\rightarrow0} - \Delta G_{0\rightarrow i}}{RT}^{/= /=}\Bigr) = exp\bigl(-\frac{G^{\circ}(0) - G^{\circ}(i)}{RT}\bigr) = exp\bigl(\frac{G^{\circ}(i) - G^{\circ}(0)}{RT}\bigr).$

Or $G^{\circ}(i) - G^{\circ}(0) = \Delta_{r}G_{i}^{\circ}$ est précisément l'enthalpie libre standard de la réaction de cyclisation
$0 \rightarrow i$. D'où
$k_{i0} = k_{0i} e^{\frac{\Delta rG\circ i}{RT}}$

L'hypothèse « la forme ouverte est d'énergie supérieure à chacune des formes cycliques » donne
$\Delta_{r}G_{i}^{\circ} < 0$, donc $k_{i0} < k_{0i}$ : l'ouverture du cycle est plus lente que sa fermeture, ce qui est cohérent
avec la prédominance des formes cycliques établie en Q4.

$G^{\circ}$
$/=_{1}$
$/=_{2}$
**forme ouverte** $0 \Delta G^{/= 0\rightarrow1}$

$\Delta_{r}G_{1}^{\circ} < 0 \Delta G^{/= 1\rightarrow0}$

**furanose** $2$
**pyranose** $1$
**coordonnée de réaction**

Figure 2: Profil d'enthalpie libre standard des deux équilibres de cyclisation du D-ribose. Le même
complexe activé $/=_{1}$ contrôle les deux sens ; la différence des deux barrières vaut $-\Delta_{r}G_{1}^{\circ}$. Les hauteurs
relatives des deux formes cycliques sont celles déduites de l'exploitation des mesures (Q8-Q9) : le
pyranose est le plus stable à basse température. L'échelle verticale est qualitative.

**Commentaire du correcteur.** Le point à ne pas escamoter est l'identité du complexe activé
pour les deux sens : c'est elle qui fait disparaître $G^{\circ}(/=_{i})$ dans la différence. Deux erreurs de signe
guettent : écrire $\Delta_{r}G_{i}^{\circ} = G^{\circ}(0) - G^{\circ}(i)$ (la réaction va de la forme ouverte vers la forme cyclique,
donc c'est l'inverse), et oublier le signe moins de l'exponentielle d'Eyring. Un contrôle immédiat :
le résultat doit donner $k_{i0} < k_{0i}$ puisque $\Delta_{r}G_{i}^{\circ} < 0$.
### Q6

**Stratégie.** On inverse la relation de Q5 et on scinde $\Delta_{r}G^{\circ}$ en ses parts enthalpique et entropique.
Le terme entropique, divisé par $R$ seul, ne dépend pas de $T$ : c'est lui qui donne $\eta_{i}$.

**Rédaction.** D'après la question 5, $\frac{k_{0i}}{k_{i0}} = e^{-\frac{\Delta rG\circ i}{RT}}$. En introduisant $\Delta_{r}G_{i}^{\circ} = \Delta_{r}H_{i}^{\circ} - T \Delta_{r}S_{i}^{\circ}$

(grandeurs supposées indépendantes de $T$) :

$\frac{k_{0i}}{k_{i0}} = exp\bigl(-\frac{\Delta_{r}H_{i} - T\Delta_{r}S_{i}}{RT}^{\circ \circ}\bigr) = exp\bigl(\frac{\Delta_{r}S_{i}}{R}^{\circ}\bigr)\times exp\bigl(-\frac{\Delta_{r}H_{i}}{RT}^{\circ}\bigr).$

$\{ \}\eta\{_{i} \} \{ \}\{ \}$
$B_{i}(T)$

$\eta_{i} = e^{\frac{\Delta rSi\circ}{R}}$ (terme entropique, indépendant de $T) B_{i}(T) = e^{-\frac{\Delta rHi\circ}{RT}}$ (terme enthalpique)

**Commentaire du correcteur.** La séparation n'est légitime que parce que $\Delta_{r}H^{\circ}$ et $\Delta_{r}S^{\circ}$ sont
supposées indépendantes de la température (approximation d'Ellingham, explicitement autorisée par
le programme de PC) : il faut le dire. Erreur de signe fréquente : $-\Delta_{r}G^{\circ}/RT = -\Delta_{r}H^{\circ}/RT +$
$\Delta_{r}S^{\circ}/R$, le terme entropique est bien affecté du signe $+$.
### Q7

**Stratégie.** À l'équilibre, chaque couple d'actes élémentaires opposés se compense (principe de
micro-réversibilité) : le rapport des constantes de vitesse est la constante d'équilibre. Il reste à
normaliser les fractions molaires, en écartant la forme ouverte grâce à la conclusion de Q4.

**Rédaction.** Hypothèses. (i) La solution est idéale et suffisamment diluée pour que l'activité de
chaque forme s'écrive $a_{i} = c_{i}/c^{\circ}$. (ii) L'équilibre thermodynamique est atteint pour chacune des
deux cyclisations. (iii) $\Delta_{r}H_{i}^{\circ}$ et $\Delta_{r}S_{i}^{\circ}$ sont indépendantes de $T$. (iv) D'après Q4, la forme ouverte
est ultra-minoritaire : $c_{0} \ll c_{1},c_{2}$, de sorte que la somme des fractions molaires porte sur les seules
formes cycliques, $x_{1} + x_{2} = 1$.
À l'équilibre, les vitesses des deux actes élémentaires opposés sont égales : $k_{0i} c_{0} = k_{i0} c_{i}$, d'où,
avec Q6,
$\frac{c_{i}}{c_{0}} = \frac{k_{0i}}{k_{i0}} = \eta_{i} B_{i}(T) = \eta_{i} e^{-\frac{\Delta rHi\circ}{RT}}.$

Par définition de la fraction molaire au sein des formes cycliques, $x_{i} = \frac{c_{i}}{c_{1} + c_{2}} = \frac{c_{i}/c_{0}}{2 c /c}$, donc
$\sum_{m=1} m 0$

$-\frac{\Delta rHi\circ}{RT}$
$x_{i} = \frac{\eta_{i} e}{2}$

$\sum_{m=1}\eta_{m} e^{-\frac{\Delta rHm\circ}{RT}}$

qui est bien l'expression annoncée.

**Commentaire du correcteur.** L'énoncé demande explicitement d'« expliciter les hypothèses ou
approximations nécessaires » : les quatre ci-dessus doivent apparaître, et l'hypothèse (iv) est la plus
importante — sans elle, le dénominateur contiendrait un terme $c_{0}$ et l'expression proposée serait
fausse. Le passage $k_{0i}c_{0} = k_{i0}c_{i}$ n'est licite que parce que les transformations sont assimilées à des
actes élémentaires (l'énoncé le précise) : sur une réaction non élémentaire, on n'aurait pas le droit
d'écrire les vitesses avec les ordres partiels égaux aux coefficients stœchiométriques.
### Q8

**Stratégie.** Le rapport $x_{2}/x_{1}$ élimine le dénominateur commun ; son logarithme est affine en $1/T$,
ddee pmeenstuer$-$ es $\Delta$ f $o_{r}H$ u $r_{1}^{\circ}n_{\rightarrow}$ i $t_{2}/$ le $R$ s deteudx'orgdraonndneéueràs.l'origine $\Delta_{r}S_{1\rightarrow2}^{\circ}/R$. Une régression linéaire sur les six couples

**Rédaction.** D'après Q7,

$-_{\frac{\Delta rH2\circ-\Delta rH1\circ}{RT}} \circ \circ$
$\frac{x_{2}}{x_{1}} = \frac{\eta_{2}}{\eta_{1}} e =\Rightarrow ln\frac{x_{2}}{x_{1}} = \frac{\Delta_{r}S_{1\rightarrow2}}{R} - \frac{\Delta_{r}H_{1\rightarrow2}}{R} \cdot \frac{1}{T},$

en utilisant $\eta_{2}/\eta_{1} = exp\bigl((\Delta_{r}S_{2}^{\circ} - \Delta_{r}S_{1}^{\circ})/R\bigr) = exp\bigl(\Delta_{r}S_{1\rightarrow2}^{\circ}/R\bigr)$.

$T$ (K) 283 298 313 323 358 363
$10^{3}/T$ ( $K^{-1}$) 3,534 3,356 3,195 3,096 2,793 2,755
$x_{2}/x_{1}$ 0,176 0,250 0,333 0,389 0,587 0,695
$ln(x_{2}/x_{1}) -1,735 -1,386 -1,099 -0,944 -0,532 -0,364$

mesures
$-0.5 y = -1,668x + 4,196$ ( $R^{2} = 0,993$)

$)_{1}$
$x$
$/_{2} -1$
$x($
$nl$

$-1.5$

$2.7 2.8 2.9 3 3.1 3.2 3.3 3.4 3.5 3.6$
$10^{3}/T$ ( $K^{-1}$)

eFxigpurirme é3e: eLnin $1$ é $0a_{3}$ risKa,tilo'onrddoenlanéceomà pl'éotriitgiionnep $\Delta$ yra $Sn_{\circ}$ ose$/$/ $R$ fu.ranose du D-ribose. La pente est $-\Delta_{r}H_{1\rightarrow2}^{\circ}/R$

$r 1\rightarrow2$

La régression par moindres carrés donne une pente $a = -1,668\times10^{3}$ K et une ordonnée à l'origine
$b = 4,196$, avec un coefficient de détermination $R^{2} = 0,993$ : le modèle est validé.

$\Delta_{r}H^{\circ} = -aR = 1,668 \times 10^{3} \times 8,31 \Delta S^{\circ} = bR = 4,196 \times 8,31$
$\frac{1\rightarrow2 r 1\rightarrow2}{\Delta H^{\circ} = +13,9 kJ \cdot mol^{-1} \Delta S^{\circ} = +34,9 J \cdot K^{-1} \cdot mol^{-1}}$

$r 1\rightarrow2 r 1\rightarrow2$
Interprétation : le passage du pyranose au furanose est endothermique (le cycle à cinq chaînons est
moins stable enthalpiquement que le cycle à six, plus tendu et privé d'une conformation chaise) mais
entropiquement favorable (cycle plus petit, chaîne latérale plus libre). Le furanose est donc favorisé
quand $T$ augmente, ce que montre bien le tableau.

**Commentaire du correcteur.** Deux fautes de méthode coûtent cher ici. La première est de
calculer $\Delta_{r}H^{\circ}$ à partir de deux points seulement alors que six sont fournis : l'énoncé demande d'«
exploiter les résultats expérimentaux », c'est-à-dire de faire une régression et d'en donner la qualité.
Lqduoaievsele'ncétonnoêdntreceéepsrtoaspdipteievlceloesndpfo'uaniisdlqlreueuer $\Delta$ s $x^{r}$ e $H/$ n $xt^{\circ 1}r^{\rightarrow}$ e $c^{2}$ proaaîrvteenactvh $\Delta$ eè $c^{r}$ s $H$ e $Ts^{2}.^{\circ}$; C:unocne $\Delta$ trqôu $H$ le $e_{\circ}$ dlaneépvgearantiitfseesmmigbnelsaaulnercreaeiet:stulenusendeeerudreixffugérrrdeanencdseei,guncrees

$2 1 r$
dans la pente.
### Q9

**S** l'a **t** b **ra** sc **t** i **é** s **g** se **ie** o**.** ù lPardorpooirtteiodneslaégfiagleusre $\Leftrightarrow$ pr $ln$ éc $($ é $xd_{2}$ e$/$ n $xt_{1}$ e$)$ c $=$ ou $0$ p $\Leftrightarrow$ e l' $\Delta$ a $x_{r}$ e $G._{1\rightarrow2}^{\circ}(T_{i}) = 0$ : la température cherchée est

$\circ \circ \circ$
**Rédaction.** $x_{1} = x_{2}$ impose $ln(x_{2}/x_{1}) = 0$, soit $\frac{\Delta_{r}S_{1\rightarrow2}}{R} = \frac{\Delta_{r}H_{1\rightarrow2}}{RT_{i}}$, c'est-à-dire $\Delta_{r}G_{1\rightarrow2}(T_{i}) = 0$

: $\circ$
$T_{i} = \frac{\Delta_{r}H_{1\rightarrow2}}{\Delta_{r}S^{\circ}} = \frac{13,86 \times 10^{3}}{34,9}$

$\frac{1\rightarrow2}{T = 3,97 \times 10^{2} K \approx 398 K (125 \circ C)}$

$i$

**Commentaire du correcteur.** Attention à l'homogénéité : $\Delta_{r}H^{\circ}$ en J $\cdot$ mo $l^{-1}$ et $\Delta_{r}S^{\circ}$ en
J $\cdot K^{-1}\cdot$ mo $l^{-1}$, sans quoi on trouve $0,4$ K. Il faut aussi remarquer que $T_{i} = 398$ K est en dehors du
domaine expérimental ( $283$– $363$ K) : la valeur repose sur une extrapolation, et donc sur l'hypothèse
d'indépendance en température de $\Delta_{r}H^{\circ}$ et $\Delta_{r}S^{\circ}$. Le signaler est un réflexe attendu.

### Q10

**Stratégie.** Comparer $298$ K à $T_{i}$ suffit à trancher, à condition d'énoncer l'hypothèse de
transposition.

**Rédaction.** À $298$ K,

$\Delta_{r}G_{1\rightarrow2}^{\circ}(298) = 13,86 \times 10^{3} - 298 \times 34,9 = +3,5 \times 10^{3} J \cdot mol^{-1} > 0,$

soit $x_{2}/x_{1} = exp(-3470/(8,31 \times 298)) = 0,25$ : la forme pyranose est majoritaire à $80\%$, en accord
exact avec la mesure du tableau. Comme $298 K < T_{i} = 398$ K, le terme enthalpique l'emporte sur
le terme entropique. En transposant au D-glucose — qui ne diffère du D-ribose que par un groupe
$CH_{2}OH$ supplémentaire, sans modifier la nature de la compétition entre cycle à cinq et cycle à six
chaînons :

à $298 K,$ le D-glucose se cyclise préférentiellement en forme pyranose (cycle à 6 chaînons)

C'est bien la forme représentée sur la figure 2 de l'énoncé.

**Commentaire du correcteur.** La transposition doit être annoncée comme une hypothèse et non
ad $2$ s $9$'us $8$ énnKoéseàe: $T$ àol,n'anuseutrpreép.pooRsneédpqoupneadslreàes «lsaipgqnyureeassnetoitoselnepspaoorrscdéeere.qsuedec'gesrtanpdluesurstdaebl $\Delta$ e $»^{r}H$ s $a^{\circ 1}n^{\rightarrow}s^{2}$ leetca $\Delta$ l $c^{r}$ u $Sl^{\circ 1},^{\rightarrow}$ o $u^{2}$ ssoannts ccoomnspearvreérs

$i$
### Q11

**Stratégie.** La formation de la liaison osidique est une acétalisation : un carbone anomérique
(hémiacétal) réagit avec un alcool. Il faut donc dénombrer les alcools disponibles et constater
qu'aucun n'est privilégié, d'où un problème de **régiosélectivité** — et, la réaction pouvant se
poursuivre, un problème de **chimiosélectivité** vis-à-vis de l'oligomérisation.

**Rédaction.** Dans le saccharose (figure 5), la liaison osidique unit le carbone anomérique du
glucopyranose (C1) au carbone anomérique du fructofuranose (C2) : c'est une liaison acétal formée
entre les deux hémiacétals, ce qui rend le saccharose non réducteur.
Or, en milieu acide, chacun des deux hexoses cyclisés porte de nombreux hydroxyles nucléophiles
: quatre sur le glucopyranose en plus de l'anomérique (C2, C3, C4, C6), et trois sur le fructofuranose
en plus de l'anomérique (C1, C3, C4, C6). Rien ne distingue a priori l'un de ces alcools des autres
dans une condensation non catalysée par une enzyme. On attend donc :

• des **régioisomères** du saccharose : liaison entre le C1 du glucose et le C1, C3, C4 ou C6 du
fructose (disaccharides réducteurs, car un hémiacétal subsiste) ;
• des produits d' **homocondensation** : glucose + glucose, fructose + fructose ;

• des **oligo- et polysaccharides** : le disaccharide formé possède encore des hydroxyles libres, et
— sauf pour le saccharose lui-même — un carbone anomérique disponible ; la condensation peut
donc se poursuivre ;
• des **isomères de taille de cycle** : chaque hexose peut réagir sous forme pyranose ou furanose
(Q9-Q10), ce qui double encore le nombre de produits.

S'ajoute que l'acétalisation est renversable : dans le milieu acide requis pour la former, la liaison
osidique s'hydrolyse aussi (c'est exactement l'objet de la partie A-II).

Un mélange statistique de régioisomères et d'oligomères se forme :
le rendement en saccharose est faible

D'où la nécessité, au laboratoire, de protéger sélectivement les hydroxyles — ce qui allonge la synthèse
et alourdit son bilan environnemental — alors que les glycosyltransférases de la plante réalisent la
même liaison avec une régiosélectivité totale.

**Commentaire du correcteur.** L'énoncé écarte explicitement la stéréochimie : il ne faut donc pas
remplir la copie de considérations sur les anomères $\alpha$ et $\beta$, mais bien raisonner sur la régiosélectivité.
La réponse doit s'appuyer sur un dénombrement concret des hydroxyles disponibles, et non sur la
formule vague « il y a beaucoup de produits secondaires ». Enfin, il faut penser à l'oligomérisation
: c'est elle qui plafonne réellement le rendement.

**II — Hydrolyse du saccharose : le sucre inverti**
### Q12

**Stratégie.** Loi de Biot, avec une attention particulière aux unités : les pouvoirs rotatoires
spécifiques sont donnés en $\circ\cdot mL\cdot dm^{-1}\cdot g^{-1}$, donc les concentrations doivent être des concentrations
massiques en $g \cdot mL^{-1}$ et la longueur en dm. L'état final s'obtient par un bilan de matière :
l'hydrolyse est quantitative.

**Rédaction.** Définition. Une solution contenant une espèce chirale en excès énantiomérique non
nul fait tourner le plan de polarisation d'une lumière polarisée rectilignement qui la traverse. L'angle
$\alpha$ dont ce plan tourne est le **pouvoir rotatoire** de la solution ; il est compté positivement pour
une rotation vers la droite pour un observateur qui reçoit la lumière (espèce dextrogyre). La loi de
Biot énonce qu'il est proportionnel à la longueur $\ell$ traversée et à la concentration, et additif sur les
espèces présentes :
$\alpha = \sum_{i}[\alpha]_{i} \ell c_{i},$

$[\alpha]_{i}$ étant le pouvoir rotatoire spécifique de l'espèce $i$ (à $T$ et $\lambda$ fixées), $\ell$ en dm et $c_{i}$ la concentration
massique en $g \cdot mL^{-1}$.
Solution initiale. Elle ne contient que du saccharose : $c_{S} = 30 g/100 mL = 0,300 g \cdot mL^{-1}$, d'où

$\alpha_{0} = 66 \times 0,615 \times 0,300 =\Rightarrow \alpha_{0} = +12,2^{\circ}$

Solution à temps infini. L'hydrolyse est quantitative : $n_{0} = 30/342 = 8,77 \times 10^{-2}$ mol de
saccharose donnent autant de glucose que de fructose, soit $m_{G} = m_{F} = 8,77 \times 10^{-2} \times 180 = 15,8$ g
dans $100$ mL, c'est-à-dire $c_{G} = c_{F} = 0,158 g \cdot mL^{-1}$. Alors

$\alpha_{\infty} = 0,615 \times \bigl(52 \times 0,158 + (-92) \times 0,158\bigr) = 0,615 \times 0,158 \times (-40) =\Rightarrow \alpha_{\infty} = -3,9^{\circ}$

Le pouvoir rotatoire change donc de signe au cours de la réaction : c'est ce qui vaut au mélange
équimolaire glucose/fructose le nom de **sucre inverti**.

**Commentaire du correcteur.** L'erreur d'unité est ici la faute majeure : une concentration en
$mol \cdot L^{-1}$ ou en $g \cdot L^{-1}$ donne un résultat faux d'un facteur $1000$. Deuxième piège : oublier que
l'hydrolyse consomme une molécule d'eau, donc que la masse totale de sucres passe de $30$ g à
$30 \times 360/342 = 31,6$ g — c'est bien $2 \times 0,158 = 0,316 g \cdot mL^{-1}$ que l'on obtient. Troisième piège :
utiliser le pouvoir rotatoire spécifique du glucose sans lire la note du tableau, qui précise qu'il s'agit
d'une moyenne sur les stéréoisomères obtenus après mutarotation — c'est bien cette valeur qu'il faut
employer, puisque l'équilibre de mutarotation est atteint au bout d'un temps infini.

### Q13

**Stratégie.** Justifier successivement : le catalyseur, son excès, le solvant, la température, et le choix
de la méthode de suivi.

**Rédaction.**

• **Milieu acide concentré.** L'hydrolyse est « relativement lente à température ambiante » : les
ions $H^{+}$ la catalysent (activation électrophile du carbone anomérique, mécanisme inverse de celui
de Q3) et rendent la cinétique mesurable en quelques heures. L'acide chlorhydrique est un acide
fort, totalement dissocié : $[H^{+}]$ est connue et constante au cours du temps, puisqu'un catalyseur
n'est pas consommé.
• **Eau en très large excès.** L'eau est le solvant : $n(H_{2}O) \approx 5,5$ mol pour $8,8 \times 10^{-2}$ mol de
saccharose. Sa concentration est quasi constante, il y a dégénérescence de l'ordre par rapport à
l'eau, et la loi de vitesse se réduit à $v = k_{obs} [S]^{p}$.
• **Température fixée à** $298$ **K.** La constante de vitesse suit la loi d'Arrhenius : le thermostat
est indispensable, et c'est aussi la température à laquelle sont tabulés les pouvoirs rotatoires
spécifiques.
• **Deux solutions ne différant que par** $[H^{+}]$ ( $0,92$ et $0,53 mol \cdot L^{-1}$), à même concentration
en saccharose : c'est le protocole qui permettra d'isoler l'ordre par rapport à $H^{+}$ (Q16) par
comparaison.
• **Suivi polarimétrique.** Les trois espèces sont chirales et optiquement actives, avec des pouvoirs
rotatoires spécifiques très différents et de signes opposés ( $+66$, $+52$, $-92$) : le pouvoir rotatoire
est une grandeur additive qui varie fortement (de $+12,2^{\circ}$ à $-3,9^{\circ}$). La mesure est de plus non
destructive, continue et sans prélèvement ni trempe.

**Commentaire du correcteur.** La réponse attendue n'est pas une paraphrase du protocole mais
une justification, item par item, avec l'argument cinétique correspondant. L'oubli le plus fréquent :
ne pas mentionner la dégénérescence de l'ordre par rapport à l'eau, alors que c'est elle qui autorise à
parler de « la » constante de vitesse dans la suite. Le second oubli : ne pas voir que la comparaison
des deux solutions n'a de sens que parce que seule la concentration en acide change.
### Q14

**Stratégie.** Écrire l'additivité du pouvoir rotatoire en repassant des quantités de matière aux
concentrations massiques, puis particulariser à $t = 0$ et $t \rightarrow \infty$.

**Rédaction.** Notons $V = 100$ mL le volume de la fiole, $n_{0}$ la quantité initiale de saccharose et $n_{s}$
la quantité hydrolysée à l'instant $t$. Le tableau d'avancement donne

$n(S) = n_{0} - n_{s}, n(G) = n(F) = n_{s}.$

La concentration massique de l'espèce $i$ vaut $c = n M /V$ , d'où, par additivité,
$\frac{i i i}{\Bigl[ \Bigr]}$
$\alpha(t) = \frac{\ell}{V} [\alpha]_{S} (n_{0} - n_{s})M_{S} + [\alpha]_{G} n_{s} M_{G} + [\alpha]_{F} n_{s} M_{F}$

En particulier

$\alpha(0) = \frac{\ell}{V} [\alpha]_{S} n_{0} M_{S}$ et $\alpha(\infty) = \frac{\ell}{V} n_{0}\bigl([\alpha]_{G}M_{G} + [\alpha]_{F}M_{F}\bigr)$

puisque l'hydrolyse est quantitative ( $n_{s} \rightarrow n_{0}$).

**Commentaire du correcteur.** Le passage des quantités de matière aux concentrations massiques
— donc la présence des masses molaires — est le cœur de la question ; l'énoncé le signale en
demandant explicitement « les différentes masses molaires ». Écrire $\alpha = [\alpha]\ell n/V$ est faux
dimensionnellement. Attention aussi à ne pas introduire deux volumes différents : le volume reste
$V$ tout au long (solution diluée, volumes additifs).
### Q15 (question soulignée : prise d'initiative attendue)

**Stratégie.** L'énoncé ne dit pas quoi tracer. La démarche est : `(i)` montrer que $\alpha(t) - \alpha_{\infty}$ est
proportionnel à la quantité de saccharose restante — c'est ce qui transforme le polarimètre en
dosage ; `(ii)` en déduire que l'ordre 1 équivaut à la linéarité de $ln(\alpha - \alpha_{\infty})$ en fonction de $t$ ; `(iii)`
construire le tableau, tracer, régresser, conclure.

**Rédaction.** `(i)` En soustrayant membre à membre les deux expressions de Q14 :

$\alpha(t) - \alpha_{\infty} = \frac{\ell}{V} (n_{0} - n_{s}) \bigl(\{[\alpha]_{S}M_{S} - [\alpha]_{G}\}\{M_{G} - [\alpha]_{F}M_{F}\bigr)\} ,$

$= 66 \times 342 - (52 - 92) \times 180 = 2,98 \times 10^{4} > 0$

donc $\alpha(t) - \alpha_{\infty} = K n(S)$ avec $K > 0$ constante : **le pouvoir rotatoire mesuré, corrigé de sa**
**valeur finale, est proportionnel à la quantité de saccharose restante.**

`(ii)` Compte tenu de la dégénérescence de l'ordre par rapport à l'eau (Q13), l'hypothèse d'un
ordre partiel 1 par rapport au saccharose s'écrit $v = -\frac{1}{V} \frac{dn(S)}{dt} = k_{obs} [S]$, soit après intégration

$[S] = [S]^{0}e^{-k_{obs}t}$ et donc $ln\bigl(\alpha(t) - \alpha_{\infty}\bigr) = ln\bigl(\alpha_{0} - \alpha_{\infty}\bigr) - k_{obs} t.$

Le test est donc l'alignement des points $\bigl(t, ln(\alpha -_{\circ} \alpha_{\infty})\bigr)$.

`(iii)` Avec la valeur non arrondie $\alpha_{\infty} = -3,88$ (Q12), pour la solution A :

$t$ (min) 15 30 45 82 115 177 222 330
$\alpha (^{\circ}$) 10 8,5 6,5 3,5 2 0 $-1 -2,5$
$\alpha - \alpha_{\infty} (^{\circ}$) 13,88 12,38 10,38 7,38 5,88 3,88 2,88 1,38
$ln(\alpha - \alpha_{\infty})$ 2,631 2,516 2,340 1,999 1,772 1,357 1,059 0,325

$3$

$\bigr)\alpha_{\infty} 2$

$-$
$\bigl(\alpha nl 1$ s $o_{A}$ lution A ( $[H^{+}]_{-}=_{3} 0,92_{-}m_{1}$ ol $\cdot L_{2}^{-1}$)

$k_{obs} = 7,27 \times 10$ min ( $R = 0,995$)
solution B ( $[H^{+}] = 0,53$ mol $\cdot L^{-1}$)
$k_{obs}^{B} = 4,42 \times 10^{-3}$ mi $n^{-1}$ ( $R^{2} = 0,990$)
$0$
$0 50 100 150 200 250 300 350$
$t$ (min)

Figure 4: Test de l'ordre 1 par rapport au saccharose sur les deux expériences (la solution B sert
à la question 16). L'alignement des points valide l'hypothèse ; les pentes donnent directement les
constantes de vitesse apparentes.

Les huit points de la solution A s'alignent avec $R^{2} = 0,995$ :

l'ordre partiel par rapport au saccharose vaut bien 1, avec $k_{obs}^{A} = 7,27 \times 10^{-3} min^{-1}$

(soit un temps de demi-réaction $t_{1/2} = ln2/k_{obs} = 95$ min, indépendant de la concentration initiale
— signature de l'ordre 1).
Contrôle. L'ordonnée à l'origine vaut $2,673$, soit $\alpha_{0}-\alpha_{\infty} = 14,5$ et $\alpha_{0} = +10,6^{\circ}$, à comparer aux
$+12,2^{\circ}$ calculés en Q12 ; sur la solution B on obtient $+11,6^{\circ}$, à $5\%$ de la valeur théorique. L'accord
est satisfaisant compte tenu de mesures données à deux chiffres significatifs, et il valide au passage
la valeur retenue pour $\alpha_{\infty}$.

**Commentaire du correcteur.** C'est une question soulignée : le barème valorise la démarche, il
faut donc écrire pourquoi on trace ce qu'on trace. Trois écueils. (i) Tracer $ln\alpha$ au lieu de $ln(\alpha-\alpha_{\infty})$
: $\alpha$ devient négatif, le logarithme n'existe plus — et l'on perd la moitié des points. (ii) Utiliser une
valeur de $\alpha_{\infty}$ lue « à vue » sur la dernière mesure ($-2,5^{\circ}$) au lieu de la valeur calculée en Q12 :
la courbure artificielle qui en résulte fait conclure à tort à un ordre non entier. (iii) Conclure sans
donner ni $R^{2}$ ni la valeur de la constante : « les points sont alignés » n'est pas un résultat.
### Q16 (question soulignée : prise d'initiative attendue)

**Stratégie.** Les deux expériences ne diffèrent que par $[H^{+}]$, constante dans chacune. La constante
apparente contient donc $[H^{+}]^{p}$ : le rapport des deux constantes apparentes donne $p$ sans autre
hypothèse.

**Rédaction.** La loi de vitesse s'écrit, l'eau étant en dégénérescence d'ordre,

$v = k [S][H^{+}]^{p} = k [H^{+}]^{p} [S],$
$\{ \}\{ \}$
$k_{obs}$

$[H^{+}]$ étant constante puisque les ions $H^{+}$ sont catalyseurs et l'acide chlorhydrique fort. Les deux
régressions de la figure précédente donnent

$k_{obs}^{A} = 7,27 \times 10^{-3} min^{-1}$ pour $[H^{+}] = 0,92 mol \cdot L^{-1},$

$k_{obs}^{B} = 4,42 \times 10^{-3} min^{-1}$ pour $[H^{+}] = 0,53 mol \cdot L^{-1},$

d'où $\bigl( A B \bigr)$
$p = \frac{ln k_{obs}/k_{obs}}{ln\bigl(0,92/0,53\bigr)} = \frac{ln1,65}{ln1,74} = \frac{0,500}{0,551} = 0,91.$

$p = 1 :$ la réaction est d'ordre 1 par rapport à $H^{+}$

La constante de vitesse s'en déduit par $k = k_{obs}/[H^{+}]$ :

$k_{A} = \frac{7,27 \times 10^{-3}}{0,92} = 7,90 \times 10^{-3}, k_{B} = \frac{4,42 \times 10^{-3}}{0,53} = 8,33 \times 10^{-3} (L \cdot mol^{-1} \cdot min^{-1}),$

deux valeurs cohérentes à $5\%$ près, ce qui confirme $p = 1$. En moyenne :

$k = 8,1 \times 10^{-3} L \cdot mol^{-1} \cdot min^{-1} = 1,4 \times 10^{-4} L \cdot mol^{-1} \cdot s^{-1}$ à $298 K$

avec $v = k [S][H^{+}]$, l'ordre global étant 2 (3 si l'on compte l'eau, d'ordre inconnu et masqué par sa
dégénérescence).

**Commentaire du correcteur.** Le résultat $p = 0,91$ doit être arrondi à 1 en le justifiant : les
ordres partiels d'un mécanisme sont ici des entiers, et l'écart de $9\%$ est compatible avec des mesures
à deux chiffres significatifs. L'annoncer tel quel comme « ordre $0,91$ » est une faute d'interprétation
; l'arrondir sans commentaire en est une autre. Deux autres pièges : oublier de préciser l'unité
de $k$, qui n'est plus celle de $k_{obs}$ ; et oublier que l'ordre par rapport à l'eau reste inconnu — la
dégénérescence le masque, elle ne le rend pas nul.
## Partie B — Étude du procédé industriel du raffinage du sucre de
## betterave

**I — Étape d'extraction par diffusion**
### Q17

**Stratégie.** Le critère d'évolution spontanée à $T$ et $P$ fixées est $dG \leq 0$ ; appliqué au transfert d'une
quantité $dn$ de saccharose d'un compartiment à l'autre, il s'exprime avec les potentiels chimiques.

**Rédaction.** Le système est constitué de deux compartiments — l'intérieur de la cellule (indice
int) et le jus d'extraction (indice ext) — à la même température et à la même pression. Le potentiel
chimique du saccharose dans chacun s'écrit, en solution idéale diluée,

$\mu_{int} = \mu^{\circ} + RT ln \frac{c_{int}}{c^{\circ}}, \mu_{ext} = \mu^{\circ} + RT ln \frac{c_{ext}}{c^{\circ}}.$

Si une quantité $dn > 0$ de saccharose passe de l'intérieur vers l'extérieur, la variation d'enthalpie
libre du système à $T$ et $P$ fixées vaut

$dG = \bigl(\mu_{ext} - \mu_{int}\bigr)dn = RT ln\bigl(\frac{c_{ext}}{c_{int}}\bigr)dn.$

Au début de l'extraction, le jus ne contient pas de saccharose ( $c_{ext} \ll c_{int}$), donc $dG < 0$ : le transfert
est spontané. Il se poursuit tant que $c_{ext} < c_{int}$ et s'arrête lorsque les deux potentiels chimiques
s'égalisent, c'est-à-dire lorsque les concentrations s'égalisent.

le saccharose diffuse spontanément du potentiel chimique le plus élevé
vers le plus faible, donc du plus concentré vers le plus dilué

Encore faut-il que la membrane laisse passer le saccharose : c'est précisément le rôle de l'eau chaude
à $343$ K, qui dénature thermiquement la paroi et détruit sa perméabilité sélective.

**Commentaire du correcteur.** La question dit « à l'aide de considérations thermodynamiques
» : invoquer « l'agitation thermique » ou « la loi de Fick » n'y répond pas. Il faut écrire $dG =$
$(\mu_{ext} - \mu_{int})dn$ et conclure sur le signe. Deux précautions : préciser que $T$ et $P$ sont fixées (sans
quoi le critère $dG \leq 0$ ne s'applique pas), et préciser l'expression retenue pour l'activité (solution
idéale diluée).
### Q18

**Stratégie.** Définir l'osmose comme un transfert de solvant — c'est la différence avec la question
précédente, qui portait sur le soluté — puis définir $\Pi$ comme la surpression qui rétablit l'équilibre.

**Rédaction.** L'osmose est le transfert spontané de solvant à travers une membrane **semi-**perméable (perméable au solvant, imperméable au soluté) séparant deux solutions de
concentrations différentes : le solvant migre du compartiment le plus dilué vers le compartiment
le plus concentré, car c'est dans ce sens que son potentiel chimique décroît (la présence du soluté
abaisse l'activité, donc le potentiel chimique, du solvant).
La pression osmotique $\Pi$ de la solution est la **surpression qu'il faut exercer sur le**
**compartiment contenant la solution** pour que le potentiel chimique du solvant y soit égal à
celui du solvant pur situé de l'autre côté de la membrane — autrement dit, la surpression qui annule
le flux net de solvant et rétablit l'équilibre.

**membrane semi-perméable**
$P + \Pi$

$\Delta h$
$P$

**solution de saccharose**
**eau pure**
**flux de solvant**

Figure 5: Osmose : le solvant traverse la membrane du compartiment dilué vers le compartiment
concentré. À l'équilibre, la surpression hydrostatique $\rho g\Delta h$ qui s'est établie du côté de la solution
est égale à la pression osmotique $\Pi$.

**Commentaire du correcteur.** La confusion la plus fréquente consiste à faire migrer le soluté :
l'osmose, par définition, concerne le solvant, la membrane étant imperméable au soluté. Deuxième
confusion : présenter $\Pi$ comme « la pression exercée par le soluté », image fausse issue de l'analogie
avec les gaz parfaits ; $\Pi$ est définie par une condition d'équilibre sur le potentiel chimique du solvant.
### Q19

**S** co **t** m **ra** p **t** t **é** e **gi** d **e** e**.** l'eÉffgeatledrelelsapporteesnstiioenls scuhrimuiqnueesphdaesel'ecaounddeenpsaéert(e $\bigl($ t $\partial$ d $\mu$'$/$ a $\partial$ u $P$ tr $\bigr)$ e de $=$ la $Vm_{\ast}$ e)mpburiasneli,neénartiseenranlet

$T$
logarithme pour une solution diluée.

**Rédaction.** Hypothèses. (i) La membrane est strictement semi-perméable et le système est
isotherme ; (ii) la solution est idéale : $a(H_{2}O) = x(H_{2}O)$ ; (iii) l'eau liquide est incompressible
et son volume molaire $V^{\ast}(H_{2}O(l))$ est indépendant de la pression ; (iv) la solution est diluée :
$x($ saccharose$) \ll 1$ ; (v) le volume de la solution est celui de l'eau qu'elle contient.

Côté eau pure, à la pression $P$ :

$\mu^{pur}(H_{2}O) = \mu^{\circ}(H_{2}O(l)) + V^{\ast} (P - P^{\circ}),$

en intégrant $\bigl(\partial\mu/\partial P\bigr)_{T} = V^{\ast}$ à $V^{\ast}$ constant. Côté solution, à la pression $P + \Pi$ :

$\mu^{sol}(H_{2}O) = \mu^{\circ}(H_{2}O(l)) + V^{\ast} (P + \Pi - P^{\circ}) + RT lnx(H_{2}O).$

L'équilibre de transfert du solvant impose l'égalité des deux :

$V^{\ast} \Pi + RT lnx(H_{2}O) = 0 =\Rightarrow \Pi = -\frac{RT}{V^{\ast}} lnx(H_{2}O).$

Solution diluée : $x(H_{2}O) = 1 - x(S)$ avec $x(S) \ll 1$, donc $lnx(H_{2}O) \simeq -x(S) = -\frac{n_{S}}{n_{S} + n_{H2O}} \simeq$

$-\frac{n_{S}}{n_{H2O}}$, d'où

$\Pi \simeq \frac{RT}{V^{\ast}} \cdot \frac{n_{S}}{n_{H2O}} = \frac{RT n_{S}}{n_{H} OV^{\ast}} =$
$RT n_{S}$
$2 V_{solution}$
en identifiant $n_{H2O}V^{\ast}$ au volume de la solution (hypothèse v). Comme $C = n_{S}/V_{solution}$ :

$\Pi = C RT$

**Commentaire du correcteur.** L'énoncé demande de « prendre soin de rappeler » les hypothèses
: les cinq ci-dessus doivent figurer, en particulier l'idéalité et la dilution, qui sont les deux plus
fragiles (Q20 le montrera). L'erreur technique la plus fréquente est d'oublier le terme $V^{\ast}(P - P^{\circ})$
côté eau pure, ce qui fait disparaître $\Pi$ de l'équation ; la seconde est de linéariser $ln(1 - x) \simeq -x$
sans dire qu'on suppose $x \ll 1$. On remarquera que l'expression finale a l'aspect de la loi des gaz
parfaits, mais que rien dans la démonstration ne fait intervenir de gaz : c'est une coïncidence de
forme.
### Q20

**Stratégie.** Convertir les $16\%$ massiques en concentration molaire (la masse volumique de la
solution étant assimilée à celle de l'eau), appliquer la loi, puis comparer aux $34$ bar mesurés pour
discuter chaque approximation — l'écart est instructif.

**Rédaction.** Dans $1 m^{3}$ de liquide intracellulaire de masse volumique $\rho = 1,00 \times 10^{3} kg \cdot m^{-3}$, la
masse de saccharose vaut $0,16 \times 10^{3} kg = 1,60 \times 10^{5} g$, soit
$C = \frac{1,60 \times 10^{5}}{342} = 4,68 \times 10^{2} mol \cdot m^{-3} (= 0,468 mol \cdot L^{-1}).$

À $T = 343$ K,
$\Pi = C RT = 4,68 \times 10^{2} \times 8,31 \times 343 = 1,33 \times 10^{6} Pa =\Rightarrow \Pi = 13,3 bar$

La valeur expérimentale étant de l'ordre de $34$ bar, le modèle sous-estime la pression osmotique d'un
facteur $2,5$. Discussion des approximations :

• Dilution. $x(S) = n_{S}/(n_{S} + n_{H2O})$ avec $n_{S} = 0,468$ mol et $n_{H2O} = 840/18 = 46,7$ mol par litre,
soit $x(S) = 1,0\times10^{-2}$ : l'approximation $ln(1-x) \simeq -x$ est acceptable. En revenant à l'expression
non linéarisée, $\Pi = -\frac{RT}{V^{\ast}} lnx(H_{2}O) = \frac{8,31\times343\times9,97\times10^{-3}}{18\times10^{-6}} = 1,58 \times 10^{6}$ Pa, soit $15,8$ bar : on ne
gagne que $20\%$. **Ce n'est donc pas la dilution qui est en cause.**
• Idéalité. À $16\%$ en masse, la solution est loin d'être idéale : le saccharose est fortement hydraté,
l'activité de l'eau est plus faible que sa fraction molaire, ce qui augmente $\Pi$. L'écart va donc dans
le bon sens.
• Nature du soluté. La pression osmotique est une propriété **colligative** : elle dépend de la quantité
totale de particules dissoutes, pas de leur nature. Or le suc cellulaire ne contient pas que du
saccharose : ions minéraux ( $K^{+}$, N $a^{+}$, C $l^{-}$...), acides organiques, bétaïne, acides aminés — tous
osmotiquement actifs, et les sels comptent pour plusieurs particules chacun. **C'est la principale**
**cause de l'écart.**
• Masse volumique. Assimiler celle de la solution à celle de l'eau pure sous-estime $\rho$ (une solution
sucrée à $16\%$ est plus dense d'environ $6\%$), donc $C$, donc $\Pi$ : effet réel mais mineur.

La loi de van 't Hoff donne donc ici le bon ordre de grandeur (la dizaine de bar) mais pas la valeur
: elle suffit à établir que la pression osmotique est considérable — de l'ordre de la pression d'une
bouteille de gaz — ce qui est le point utile pour la suite.

**Commentaire du correcteur.** Piège d'unités : $C$ doit être en $mol \cdot m^{-3}$ pour obtenir des pascals
; en $mol \cdot L^{-1}$ on trouve $1,3 \times 10^{3}$ Pa, soit $13$ mbar, résultat absurde qu'un contrôle d'ordre de
grandeur doit détecter. Piège de méthode : l'énoncé demande de « discuter la validité des différentes
approximations », c'est-à-dire de les hiérarchiser — les énumérer sans dire laquelle domine ne
répond pas. Il faut oser conclure que l'hypothèse fautive est celle qui n'apparaissait pas dans la
démonstration : le fait que le saccharose soit le seul soluté.
### Q21

**Stratégie.** L'osmose déplace le solvant en sens inverse du soluté : il faut en tirer les conséquences
sur le procédé, pas seulement sur la cellule.

**Rédaction.** Le jus d'extraction est, au début, beaucoup plus dilué que le suc cellulaire. L'eau
du jus traverse donc la paroi **vers l'intérieur** des cellules, en sens opposé au flux de saccharose
recherché. Deux conséquences, toutes deux coûteuses :

• **Dilution du jus et gonflement des cossettes.** L'eau qui entre dans les cellules est autant
d'eau qui ne se retrouve pas dans le jus, mais qui devra être extraite plus loin : les pulpes sortent
gorgées d'eau (d'où les étapes de « pressage » puis « séchage des pulpes » du schéma de procédé,
figure 6), et le jus brut soutiré est plus dilué que prévu. **C'est le problème majeur** : toute
cette eau devra être évaporée à l'étape de concentration (partie B-III), au prix de $2257$ kJ par
kilogramme, ce qui est précisément le poste énergétique le plus lourd du procédé.
• **Turgescence et éclatement cellulaire.** Une pression osmotique de plusieurs dizaines de bar
ne peut pas être équilibrée par la paroi : les cellules gonflent et se rompent, libérant dans le jus
les constituants intracellulaires (protéines, pectines, colloïdes) — exactement les impuretés que
l'étape d'extraction cherche à ne pas transférer, et qu'il faudra éliminer au chaulage.

l'osmose ramène de l'eau dans les cossettes : le jus est dilué et chargé d'impuretés,
au prix d'une surconsommation d'énergie à l'évaporation

C'est la raison pour laquelle le diffuseur industriel fonctionne à contre-courant : on maintient partout
un jus déjà sucré face aux cossettes fraîches, ce qui minimise l'écart de concentration donc le flux
osmotique.

**Commentaire du correcteur.** L'erreur d'orientation est ici décisive : croire que l'eau sort de la
cellule inverse tout le raisonnement. Il faut partir de l'endroit où le saccharose est le plus concentré
(l'intérieur) et faire migrer l'eau vers lui. Une réponse complète relie le phénomène au reste du sujet
— l'évaporation de la partie III — plutôt que de s'arrêter à « les cellules éclatent ».

**II — Étape de purification : chaulage et carbonatation**
### Q22

**Rédaction.** Les deux solides étant totalement non miscibles, ils constituent deux phases distinctes
:
$CaCO_{3}(s) = CaO(s) + CO_{2}(g)$

**Commentaire du correcteur.** Question de cours d'une ligne : la seule faute possible est d'oublier
les états physiques, qui commandent l'écriture de la constante d'équilibre en Q23.

### Q23

**Stratégie.** Calculer $\Delta_{r}H^{\circ}$ et $\Delta_{r}S^{\circ}$ à $298$ K par la loi de Hess, les supposer indépendantes de
$T$ (l'énoncé l'autorise explicitement), puis $K^{\circ}(T) = exp(-\Delta_{r}G^{\circ}/RT)$. Les solides purs ayant une
activité unité, la constante se réduit à la pression partielle réduite du dioxyde de carbone.

**Rédaction.** Approximations. (i) Les solides sont purs et non miscibles : $a(CaCO_{3}) = a(CaO) = 1$.
(ii) $CO_{2}$ est un gaz parfait : $a(CO_{2}) = P(CO_{2})/P^{\circ}$. (iii) Approximation d'Ellingham : $\Delta_{r}H^{\circ}$ et
$\Delta_{r}S^{\circ}$ sont indépendantes de $T$ (l'énoncé le précise pour les données).

$\Delta_{r}H^{\circ} = \Delta_{f}H^{\circ}(CaO) + \Delta_{f}H^{\circ}(CO_{2}) - \Delta_{f}H^{\circ}(CaCO_{3})$
$= -635,1 - 393,5 + 1207,4 = +178,8 kJ \cdot mol^{-1},$
$\Delta_{r}S^{\circ} = S_{m}^{\circ}(CaO) + S_{m}^{\circ}(CO_{2}) - S_{m}^{\circ}(CaCO_{3}) = 38,1 + 213,7 - 92,9 = +158,9 J \cdot K^{-1} \cdot mol^{-1}.$

À $T = 1000$ K :

$\circ 3 4 -1 \circ -\frac{1,99\times104}{8,31\times1000} -2,39 -2$
$\Delta_{r}G = 178,8\times10 -1000\times158,9 = +1,99\times10 J \cdot mol , K = e = e = 9,1\times10 .$

Comme $K^{\circ} = P(CO_{2})_{éq}/P^{\circ}$ :

$P(CO_{2})_{éq} = 9,1 \times 10^{-2} bar = 9,1 kPa$ à $1000 K$

**Commentaire du correcteur.** Deux fautes de signe possibles dans la loi de Hess (le $-1207,4$
devient $+1207,4$ car $CaCO_{3}$ est réactif) ; un contrôle qualitatif les évite : la décomposition d'un
carbonate est nécessairement endothermique et créatrice de gaz, donc $\Delta_{r}H^{\circ} > 0$ et $\Delta_{r}S^{\circ} > 0$. Ne
pas oublier de convertir $\Delta_{r}H^{\circ}$ en $J \cdot mol^{-1}$ avant de la combiner à $T\Delta_{r}S^{\circ}$.
### Q24

**Stratégie.** Loi de van 't Hoff : le signe de $\Delta_{r}H^{\circ}$ commande le sens de variation de $K^{\circ}$ avec $T$. Il
reste à traduire « rendement optimal » en une condition sur la pression du four, puis à mentionner
les limites pratiques.

$\circ \circ -1$
**Rédaction.** La loi de van 't Hoff $\frac{dlnK^{\circ}}{dT} = \frac{\Delta_{r}H}{RT^{2}}$ donne, puisque $\Delta_{r}H = +178,8 kJ \cdot mol > 0$

(réaction endothermique), $K^{\circ}$ croissante avec $T$ : **élever la température déplace l'équilibre**
**dans le sens de la décomposition**.

Quantitativement, la décomposition est totale tant que la pression partielle réelle en $CO_{2}$ dans
le four reste inférieure à $P(CO_{2})_{éq}(T)$. Le seuil naturel est $P_{éq} = P^{\circ} = 1$ bar, atteint pour

$\circ \circ 3 \circ$
$\Delta_{r}G (T) = 0 =\Rightarrow T = \frac{\Delta_{r}H}{\Delta_{r}S^{\circ}} = \frac{178,8 \times 10^{3}}{158,9} = 1,13 \times 10 K (\approx 850 C).$

il faut travailler au-dessus de $1,13 \times 10^{3} K$ pour que la décomposition soit totale sous 1 bar de $CO_{2}$

Trois limites interdisent cependant de monter indéfiniment : le coût énergétique (la réaction
consomme $178,8$ kJ par mole de calcaire, à quoi s'ajoute le chauffage), le frittage de la chaux au-delà
de $\sim 1300 \circ C$ — qui réduit sa surface spécifique et donc sa réactivité à l'hydratation ultérieure —,
et la tenue des matériaux du four. En pratique, un four à chaux travaille vers $900$– $1000 \circ C$, ce que
confirmera l'étude cinétique de Q27.

**Commentaire du correcteur.** Réciter « endothermique donc on chauffe » sans chiffrer la
température de basculement laisse la question à moitié traitée. Attention également à ne pas
invoquer un « déplacement d'équilibre par diminution de pression » sans précaution : ici, le système
est monovariant (deux solides et un gaz, une réaction), la pression d'équilibre est imposée par $T$
seule — abaisser $P(CO_{2})$ ne déplace pas l'équilibre, il le rompt en faisant disparaître totalement le
carbonate. C'est exactement la situation de la question 25.
### Q25

**Stratégie.** Deux régimes sont possibles dans un réacteur fermé de volume fixé : tant que les trois
constituants coexistent, le système est monovariant et $P$ est imposée par $T$ ; dès que le carbonate a
totalement disparu, il ne reste qu'un gaz en quantité fixée et $P$ suit la loi des gaz parfaits.

**Rédaction.** Partie 1 (basses températures, courbe exponentielle). Les trois constituants $CaCO_{3}(s)$,
$CaO(s)$ et $CO_{2}(g)$ coexistent. Le système est à l'équilibre chimique ; il compte $3$ constituants, $1$
relation d'équilibre et $3$ phases, sa variance est $v = (2 + 3 - 1) - 3 = 1$ : la pression est fonction de
la seule température, $\bigl( \circ \circ\bigr)$
$P = P^{\circ}K^{\circ}(T) = P^{\circ} exp -\frac{\Delta_{r}H - T\Delta_{r}S}{RT} ,$

d'où la croissance de type exponentiel observée (de $4 \times 10^{-4}$ bar à $800$ K à $9 \times 10^{-2}$ bar à $1000$ K).

Partie 2 (hautes températures, portion de droite). Le carbonate a été entièrement consommé ; il
ne reste que $CaO(s)$ et la totalité du $CO_{2}$ formé, soit $n = 1$ mol dans $V = 150$ L. L'équilibre est
rompu : la pression n'est plus imposée par $T$ mais par la loi des gaz parfaits,

$P = \frac{nRT}{V} = \frac{8,31T}{0,150} Pa = 5,54 \times 10^{-5} T bar,$

fonction affine de $T$ passant par l'origine, de pente $5,5\times10^{-5}$ bar $\cdot K^{-1}$ — soit $0,67$ bar à $1200$ K, ce
que la figure 7 confirme.
Le point de raccordement correspond à la disparition du dernier grain de carbonate : c'est la
température $T_{chgt}$ pour laquelle la quantité de gaz imposée par l'équilibre atteint exactement $1$ mol,
c'est-à-dire $P^{\circ}K^{\circ}(T) = nRT/V$ .

$T_{chgt} = 1097$ **K ;** $P = 0,61$ **bar**

$0.6$

)r
a
b( $0.4$

$P$

$0.2$

$0$
$800 850 900 950 1,000 1,050 1,100 1,150 1,200$
$T$ (K)
$P = P^{\circ}K^{\circ}(T)$ (équilibre, 3 phases)
$P = nRT/V$ (équilibre rompu, $CaCO_{3}$ épuisé)

Figure 6: Reconstruction de la figure 7 à partir des données thermodynamiques. Les prolongements
en pointillés montrent que la courbe suivie est toujours la plus basse des deux : le système ne peut
pas dépasser la pression d'équilibre tant qu'il reste du carbonate, ni contenir plus d'une mole de
$CO_{2}$ une fois celui-ci épuisé.

**Commentaire du correcteur.** L'erreur d'interprétation classique est de voir dans la seconde
portion « la fin de la réaction par manque de $CO_{2}$ » : c'est l'inverse, le réactif solide est épuisé et
tout le $CO_{2}$ possible a été produit. Il faut nommer le phénomène — rupture d'équilibre — et le
justifier par la variance. Autre exigence : la partie 2 n'est une droite que parce que $n$ et $V$ sont fixés
; il faut le dire.
### Q26

**Stratégie.** `f` est la pression d'équilibre, `g` la pression du gaz parfait, et `h` leur différence, dont
`bisect` cherche le zéro. Les deux fonctions doivent renvoyer la pression dans la même unité — on
choisit le bar, comme la figure.

**Rédaction.**

`import scipy.optimize as op`
`from math import exp`
```
# Definition de la fonction donnant la pression pour T < Tchgt
def f(T):
return exp(-(178.8e3 - 158.9*T)/(8.31*T)) # P = K(T) en bar
```
```
# Definition de la fonction donnant la pression lorsque T > Tchgt
def g(T):
return 8.31*T/(0.150*1e5) # P = nRT/V en bar, n = 1 mol
```
`# Determination de Tchgt`
```
# La fonction bisect permet de determiner la valeur de la racine d'une fonction.
# Le script op.bisect(f,0,1) permet ainsi d'obtenir la valeur de x telle que
# f(x) = 0 dans l'intervalle [0;1].
def h(T):
```

`return f(T) - g(T)`

`print(op.bisect(h,800,1200))`

La méthode de dichotomie exige que `h` change de signe sur l'intervalle, ce qui est bien le cas :
$h(800) = 4 \times 10^{-4} - 0,44 < 0$ et $h(1200) = 3,3 - 0,67 > 0$. L'exécution renvoie

$T_{chgt} = 1,097 \times 10^{3} K,$ soit $P = 0,61 bar$

valeur en accord avec l'abscisse de rupture de pente lue sur la figure 7 ( $\approx 1100$ K pour $\approx 0,61$ bar).

**Commentaire du correcteur.** Trois pièges de programmation. (i) Mélanger les unités : si `f`
rend des bars et `g` des pascals, `h` n'a pas de sens et la racine trouvée est fausse d'un facteur $10^{5}$.
(ii) Écrire $V = 150$ au lieu de $0,150 m^{3}$ dans une expression en unités SI. (iii) Oublier que `bisect`
réclame un changement de signe : donner `op.bisect(h,1200,800)` ou un intervalle où $h$ ne s'annule
pas provoque une erreur d'exécution. Un contrôle immédiat consiste à comparer le résultat à la
figure fournie.
### Q27

**Stratégie.** Lire les deux réseaux de courbes en relevant, pour chaque condition, le temps nécessaire
pour atteindre la conversion totale ; puis vérifier que le ralentissement observé en figure 9 est bien
d'origine cinétique et non thermodynamique, en comparant les pressions imposées à la pression
d'équilibre calculée à $890 \circ C$.

**Rédaction.** Lecture de la figure 8 (à $P(CO_{2}) = 16,71$ kPa) — temps nécessaire pour atteindre un
taux de conversion de $1$ :

$T (^{\circ}$ C) 820 850 860 890 900
$t$ (conversion totale) $> 480$ s (0,92 à 480 s) $\approx 370$ s $\approx 145$ s $\approx 100$ s $\approx 80$ s

Lecture de la figure 9 (à $T = 890 \circ C$) :

$P(CO_{2})$ (kPa) 16,71 27,35 36,47 46,59
$t$ (conversion totale) $\approx 120$ s $\approx 200$ s $\approx 600$ s $> 600$ s (0,96 à 600 s)

Deux tendances nettes :

• **La vitesse croît fortement avec la température** — d'un facteur $\sim 5$ entre $820$ et $900^{\circ}C$, soit
un comportement d'Arrhenius avec une énergie d'activation élevée. Mais le gain sature : passer
de $890$ à $900 \circ C$ ne fait gagner que $20$ s sur $100$.
• **La vitesse décroît fortement quand** $P(CO_{2})$ **augmente** : multiplier la pression partielle
par $2,8$ multiplie par $5$ le temps de décomposition. Le $CO_{2}$ est donc un inhibiteur de sa propre
formation.

Ce ralentissement est-il thermodynamique ? À $890^{\circ}C = 1163$ K, $\Delta_{r}G^{\circ} = 178,8\times10^{3}-1163\times158,9 =$
$-6,0\times10^{3} J \cdot mol^{-1}$, soit $P(CO_{2})_{éq} = e^{6000/(8,31\times1163)} = 1,9$ bar $= 1,9\times10^{2}$ kPa. Toutes les pressions
de la figure 9 (16 à 47 kPa) sont donc très inférieures à la pression d'équilibre : la décomposition
est thermodynamiquement totale dans tous les cas. **Le ralentissement est purement cinétique**
: il traduit la ré-adsorption du $CO_{2}$ sur les sites de surface et la diffusion de plus en plus difficile du
gaz à travers la couche de chaux poreuse qui se forme autour du grain.

Conditions optimales proposées :

$T \approx 900 \circ C$ (au-delà : gain cinétique marginal et frittage)
$P(CO_{2}) \leq 17 kPa,$ maintenue par balayage gazeux ou dépression

c'est-à-dire : chauffer vers $900 \circ C$ — température qui satisfait aussi la condition thermodynamique
de Q24 ( $T > 1130$ K n'étant nécessaire que sous $1$ bar de $CO_{2}$, et $1163$ K y satisfait) — et évacuer
le $CO_{2}$ au fur et à mesure, par un courant gazeux ou une dépression, tout en utilisant des grains
de petite taille pour raccourcir le trajet de diffusion. On notera que le $CO_{2}$ ainsi évacué n'est pas
perdu : le schéma de procédé (figure 6) le renvoie à l'épuration des jus, où il sert à la carbonatation.

**Commentaire du correcteur.** La question demande d'« exploiter ces résultats » : il faut relever
des valeurs sur les axes (et non décrire les courbes qualitativement), en indiquant le critère de lecture
retenu — ici le temps de conversion totale. Le second attendu est de distinguer ce qui relève de
la thermodynamique de ce qui relève de la cinétique : sans le calcul de $P_{éq}$ à $890 \circ C$, on pourrait
croire à tort que le $CO_{2}$ bloque l'équilibre. Enfin, une proposition « le plus chaud possible » est
insuffisante : il faut dire pourquoi on s'arrête vers $900 \circ C$.
### Q28

**Stratégie.** Comparer la quantité d'hydroxyde formée à la solubilité : si elle est supérieure, la
solution est saturée et le pH est imposé par la solubilité, indépendamment de l'excès introduit.

**Rédaction.** L'hydratation étant complète, $2,5$ kg de $CaO$ par mètre cube, soit $2,5 g \cdot L^{-1}$, donnent

$n(Ca(OH)_{2}) = \frac{2,5}{56,1} = 4,46 \times 10^{-2} mol \cdot L^{-1},$ soit $4,46 \times 10^{-2} \times 74,1 = 3,30 g \cdot L^{-1}.$

Or la solubilité de $Ca(OH)_{2}$ à $45 \circ C$ vaut $1,25 g \cdot L^{-1}$, soit $s = 1,25/74,1 = 1,69 \times 10^{-2} mol \cdot L^{-1}$.
Comme $3,30 > 1,25 g \cdot L^{-1}$, **la solution est saturée** et de l'hydroxyde de calcium solide subsiste.
La dissolution $Ca(OH)_{2}(s) = Ca^{2+} + 2HO^{-}$ impose alors

$[HO^{-}] = 2s = 3,37 \times 10^{-2} mol \cdot L^{-1} =\Rightarrow pOH = 1,47.$

Avec $pK_{e} = 14,0$ (valeur à $298$ K, aucune donnée n'étant fournie à $318$ K) :

$pH = 14,0 - 1,47 = 12,5$

en accord avec le pH optimal de précipitation annoncé ( $\approx 12,5$). **Les conditions de chaulage**
**conviennent donc.**

Le point remarquable est que ce pH est imposé : tant que du solide subsiste, ajouter de la chaux ne
change plus rien. C'est ce qui rend le chaulage robuste et permet de le conduire « progressivement »
comme l'indique l'énoncé — la solution est tamponnée par l'équilibre de solubilité. L'excès introduit
( $3,30$ pour $1,25 g \cdot L^{-1}$ soluble) sert par ailleurs à neutraliser les acides du jus et à fournir le calcium
consommé par la carbonatation.

**Commentaire du correcteur.** Deux fautes fréquentes. (i) Supposer tout l'hydroxyde dissous
et calculer $[HO^{-}] = 2 \times 4,46 \times 10^{-2}$ : on trouve $pH = 12,95$, et surtout on manque le fait que la
solution est saturée, qui est le cœur de la question. (ii) Oublier le facteur 2 de stœchiométrie sur
$HO^{-}$ (on trouverait $12,2$). Une remarque d'honnêteté est bienvenue : $K_{e}$ dépend de la température
et vaut environ $10^{-13,4}$ à $45 \circ C$, ce qui abaisserait le pH calculé à $\approx 11,9$ ; en l'absence de donnée
fournie, la comparaison au $pH$ cible se fait à $298$ K, échelle dans laquelle la valeur $12,5$ de l'énoncé
est manifestement exprimée.

**III — Étape d'évaporation**
### Q29

**Stratégie.** Régime permanent : les débits entrants égalent les débits sortants, pour la masse totale
d'une part, pour le saccharose d'autre part (il n'y a pas de réaction chimique et le saccharose ne
s'évapore pas).

**Rédaction.** Bilan de matière global, en régime permanent, sur le volume de contrôle constitué par
l'évaporateur :

$D_{A} = D_{V} + D_{S} =\Rightarrow D_{V} = 1000 - 220 =\Rightarrow D_{V} = 7,80 \times 10^{2} kg \cdot h^{-1}$

Bilan partiel sur le saccharose, qui n'est ni produit, ni consommé, ni entraîné par la vapeur :

$D_{A} x_{A} = D_{S} x_{S} =\Rightarrow x_{S} = \frac{1000 \times 0,15}{220} = 0,68,$

soit $68\%$ en masse — exactement la teneur du sirop annoncée par l'énoncé, ce qui valide le jeu de
débits.

$D_{V} = 780$ **(eau)**

$\frac{D_{A} = 1000}{x_{A} = 0,15}$
**condensats**

**évaporateur (isotherme)**
$D_{C}$ **(vapeur)**
$\frac{D_{S} = 220}{x_{S} = 0,68}$

$\Phi = D_{V} \Delta H_{vap} = 489$ **kW**

Figure 7: Bilans de matière et d'énergie sur l'évaporateur simple effet (débits en kg $\cdot h^{-1}$). La vapeur
de chauffe ne se mélange pas au jus : elle cède son enthalpie de condensation à travers le faisceau
tubulaire.

**Commentaire du correcteur.** La faute à éviter est d'écrire un bilan sur le volume ou sur
les quantités de matière : en génie des procédés, on raisonne sur les débits massiques, seuls
conservatifs ici. Il faut aussi préciser « en régime permanent » : c'est l'hypothèse qui annule le
terme d'accumulation.
### Q30

**Stratégie.** Premier principe pour un système ouvert en régime permanent, à pression constante
et travail utile négligé : le flux thermique reçu est égal à la variation de débit d'enthalpie entre la
sortie et l'entrée. L'évaporateur étant isotherme, seule la vaporisation contribue.

**Rédaction.** Sur le volume de contrôle, en régime permanent, en négligeant les variations d'énergie
cinétique et potentielle ainsi que le travail de l'agitateur :

$\Phi = \sum_{sortie}D_{i} h_{i} - \sum_{entrée}D_{i} h_{i}.$

Comme le fonctionnement est isotherme, il n'y a pas de terme de chauffage sensible : la seule
différence entre l'entrée et la sortie est que $D_{V}$ kilogrammes d'eau par heure sont passés de l'état
liquide à l'état vapeur. Donc

$\Phi = D_{V} \Delta H_{vap} = 780 \times 2257 = 1,76 \times 10^{6} kJ \cdot h^{-1}$

$\Phi = 1,76 \times 10^{6} kJ \cdot h^{-1} = 4,89 \times 10^{2} kW$

**Commentaire du correcteur.** Il faut justifier l'absence de terme sensible par le caractère
i:soutnheflrumxe,thseinrmoniqlueebsil'aenxpersitmienceonmwpalettt.s,Leet pl'aosrsdargeed $k$ e $J$ g $\cdot$ r $ha^{-}n^{1}$ de $\rightarrow$ ur $k$ o $W$ bte(nduiv—isiounnpdaerm $3$ i $6$- $0$ m $0$ é)geaswtaattttepnoduur

une tonne de jus par heure — est le chiffre qui donne tout son sens à la question 32.
### Q31

**Rédaction.** Chaque kilogramme de vapeur de chauffe libère $2740$ kJ en se condensant. En
négligeant les pertes thermiques (l'échangeur est supposé parfait) :

$D_{C} = \frac{\Phi}{2740} = \frac{1,76 \times 10^{6}}{2740} =\Rightarrow D_{C} = 6,4 \times 10^{2} kg \cdot h^{-1}$

Il faut donc $642$ kg de vapeur vive pour évaporer $780$ kg d'eau, soit une « économie de vapeur » de
$780/642 = 1,2$ kg d'eau évaporée par kilogramme de vapeur consommée : le procédé simple effet est
énergétiquement médiocre.

**Commentaire du correcteur.** L'unique difficulté est de ne pas confondre $2740$ kJ (ce que
libère un kilogramme de vapeur de chauffe, condensation puis refroidissement des condensats) avec
$2257 kJ \cdot kg^{-1}$ (ce qu'il faut fournir pour vaporiser l'eau du jus). Le ratio $D_{V} /D_{C}$ mérite d'être
calculé : c'est lui qu'on comparera en Q32.
### Q32 (question soulignée : prise d'initiative attendue)

**Stratégie.** L'énoncé ne fournit pas le lien entre deux effets successifs : il faut le poser. L'idée du
multiple effet est que la vapeur produite par un effet sert de vapeur de chauffe au suivant ; en se
condensant elle libère $\Delta H_{vap}$, ce qui vaporise à peu près la même masse d'eau dans l'effet suivant.
Chaque effet travaille donc à une pression — et une température d'ébullition — plus basse que le
précédent, condition nécessaire au transfert thermique.

**Rédaction.** Vapeur vive du premier effet. Le premier évaporateur évapore $D_{V 1} = 210 kg \cdot h^{-1}$, ce
qui demande

$\Phi_{1} = D_{V 1} \Delta H_{vap} = 210 \times 2257 = 4,74 \times 10^{5} kJ \cdot h^{-1}, D_{C}^{\prime} = \frac{\Phi_{1}}{2740}$

$D_{C}^{\prime} = 1,73 \times 10^{2} kg \cdot h^{-1}$

Composition en sortie du troisième effet. Hypothèses posées : les $210 kg \cdot h^{-1}$ de vapeur
produits par l'effet 1 se condensent intégralement dans l'échangeur de l'effet 2 en libérant $\Delta H_{vap}$ par
kilogramme ; les pertes et les chaleurs sensibles sont négligées ; l'enthalpie de vaporisation est prise
identique dans les trois effets. Alors chaque effet évapore la même masse d'eau que le précédent :

$D_{V 2} = D_{V 3} = D_{V 1} = 210 kg \cdot h^{-1}, D_{V,tot} = 3 \times 210 = 630 kg \cdot h^{-1}.$

Le bilan de matière global sur l'atelier donne $D_{S3} = D_{A} - D_{V,tot} = 1000 - 630 = 370 kg \cdot h^{-1}$, et le
bilan sur le saccharose $D_{A}x_{A} = D_{S3} x_{S3}$ :

$x_{S3} = \frac{1000 \times 0,15}{370} = 0,41$ soit $41 \%$ en masse

$D_{V 3} = 210$
$D_{V 1} = 210 D_{V 2} = 210$

$D_{A} = 1000$ jus jus

$\prime$ effet 1 effet 2 effet 3 $D 3 = 370$
$\frac{S}{x_{S3}}$
$D_{C} = 173$
$= 0,41$

$P_{1} > P_{2} > P_{3}$ (pressions décroissantes)

Figure 8: Atelier à triple effet : la vapeur produite par un effet chauffe le suivant. Les pressions
— donc les températures d'ébullition — décroissent d'un effet au suivant, sans quoi aucun transfert
thermique ne serait possible.

Commentaire du résultat. Deux lectures, contradictoires en apparence :

• **Le gain énergétique est spectaculaire.** Évaporer $630 kg \cdot h^{-1}$ en simple effet exigerait $630 \times$
$2257/2740 = 519 kg \cdot h^{-1}$ de vapeur vive, contre $173$ ici : la consommation est divisée par $3$,
c'est-à-dire par le nombre d'effets. L'économie de vapeur passe de $1,2$ à $630/173 = 3,6$ kg d'eau
évaporée par kilogramme de vapeur vive.
• **Mais l'objectif n'est pas atteint.** Le sirop sort à $41\%$ et non à $68\%$. Pour atteindre $68\%$ il
faudrait évaporer $1000-1000\times0,15/0,68 = 779 kg \cdot h^{-1}$, soit $779/210 = 3,7$ effets : il en faut donc
**au moins quatre**. On comprend ainsi la précision de l'énoncé, « de trois à six » évaporateurs en
série.

Le multiple effet ne crée pas d'énergie : il réutilise la même enthalpie de vaporisation à des niveaux
de température décroissants. Le prix à payer est un investissement plus lourd et des températures
d'ébullition de plus en plus basses, donc des pressions de plus en plus réduites — ce qui est aussi un
avantage ici, le saccharose se caramélisant et s'hydrolysant à chaud (partie A-II).

**Commentaire du correcteur.** Question soulignée : l'hypothèse « un kilogramme de vapeur
condensée évapore un kilogramme d'eau » doit être écrite et justifiée, pas utilisée subrepticement.
Deux erreurs classiques : appliquer le facteur $2740$ à la vapeur secondaire (ce chiffre ne concerne
que la vapeur vive fournie au premier effet) ; et conclure à $x_{S3} = 0,68$ en oubliant de vérifier la
quantité d'eau réellement évaporée — c'est précisément la contradiction que l'énoncé demande de
commenter.

**IV — Analyse de pureté**
### Q33

**Stratégie.** Écrire les deux demi-équations à partir des couples fournis, les combiner, puis calculer
$K^{\circ}$ par la relation entre potentiels standard et constante d'équilibre.

**Rédaction.** Les couples sont $I_{2}(aq)/I^{-}(aq)$ ( $E_{1}^{\circ} = 0,53$ V) et $SO_{4}^{2-}(aq)/SO_{2}(aq)$ ( $E_{2}^{\circ} = 0,17$ V).
En milieu acide :
$I_{2} + 2e^{-} = 2I^{-} SO_{2} + 2H_{2}O = SO_{4}^{2-} + 4H^{+} + 2e^{-}$

Comme $E_{1}^{\circ} > E_{2}^{\circ}$, l'oxydant du couple 1 réagit sur le réducteur du couple 2 :

$I_{2} + SO_{2} + 2H_{2}O -\rightarrow 2I^{-} + SO_{4}^{2-} + 4H^{+}$

Avec $n = 2$ électrons échangés et $\frac{RT ln10}{F} = 0,059$ V à $298$ K :

$\circ \circ \circ \circ 12 12$
$log K = \frac{n(E_{1} - E_{2})}{0,059} = \frac{2 \times 0,36}{0,059} = 12,2 =\Rightarrow K \approx 1,5 \times 10 \sim 10$

La transformation est donc quantitative, ce qui est la condition pour qu'elle serve de réaction support
à un titrage.

**Commentaire du correcteur.** Il faut équilibrer en milieu acide — l'énoncé le précise — donc
faire apparaître $H_{2}O$ et $H^{+}$, et vérifier la conservation des charges ( $0 = -2-2+4$ : correct). Erreur
récurrente : oublier le facteur $n = 2$ dans $log K^{\circ}$, ce qui divise l'exposant par deux. Il est attendu de
conclure sur le caractère quantitatif : c'est ce qui justifie l'emploi de cette réaction pour un dosage.
### Q34

**Stratégie.** Avant l'équivalence, l'eau consomme tout le diiode produit : la solution contient $I^{-}$
mais pas $I_{2}$, le couple n'est pas « complet » et la branche cathodique correspondante n'existe pas.
Après l'équivalence, l'eau est épuisée, $I_{2}$ s'accumule : le couple rapide $I_{2}/I^{-}$ est présent sous ses deux
formes et la courbe traverse l'axe des potentiels au potentiel d'équilibre du couple.

**Rédaction.** Un couple rapide dont les deux formes sont présentes donne une courbe courant-
$2$ po $et_{-}$ en $\rightarrow$ tiel $2$ s $Ia_{-}$ n)ssseurratecncosirodnen:t laaubpraontechnteiealndo'déiqquuielib(r $2$ e $I^{-}E\rightarrow$ d $Iu_{2} +$ co $2$ u $ep^{-}$ le), eotùla $i =$ bra $0$ n.chLeescadtehuoxdipqauleie(r $Is_{2}$ d $+$ e

$eq$
diffusion sont grands devant $20 \mu$ A. Les deux potentiels imposés par le générateur, pour $i = +20 \mu$ A
et $i = -20 \mu$ A, encadrent donc étroitement $E_{eq}$ :

après l'équivalence, $\Delta E$ chute brutalement (quelques dizaines de mV)
: c'est le signal de fin de titrage

$i$ **avant** l'équivalence $i$ **après** l'équivalence
**oxydation du solvant oxydation du solvant**
$2I^{-} \rightarrow I2$
$i = +20\mu$ **A** $E^{eq}(I^{2}/I^{-}) 2I^{-} \rightarrow I^{2} i = +20\mu$ **A**

$E E$
$i = -20\mu$ **A** $I_{2} \rightarrow2I- i = -20\mu$ **A**

$\Delta E$ grand $\Delta E$ faible

**réduction du solvant réduction du solvant**

Figure 9: Courbes courant-potentiel sur électrodes de platine. À gauche, la situation de la figure
13 : sans $I_{2}$ en solution, aucune réduction n'est possible avant celle du solvant, et $\Delta E$ est grand.
À droite, juste après l'équivalence : le diiode s'accumule, le couple rapide $I_{2}/I^{-}$ fournit ses deux
branches de part et d'autre de $E_{eq}$, et $\Delta E$ s'effondre.

**Commentaire du correcteur.** Le tracé doit porter : les deux axes nommés, les deux niveaux
$i = \pm20 \mu$ A, le repérage de $E_{eq}$, l'identification des espèces oxydées et réduites sur chaque branche,
et la mesure $\Delta E$. L'erreur de fond consiste à faire apparaître la branche cathodique du diiode avant
l'équivalence : tant qu'il reste de l'eau, le diiode généré est consommé instantanément et n'existe pas
en solution. L'hypothèse « couple rapide » fournie par l'énoncé sert précisément à justifier l'absence
de surtension, donc le raccordement des deux branches en $E_{eq}$ : il faut l'utiliser explicitement.
### Q35

**Stratégie.** La coulométrie relie la charge au diiode produit, et la stœchiométrie de Karl-Fischer
relie le diiode à l'eau : une mole de $I_{2}$ pour une mole d'eau. Puis propagation des incertitudes-types
relatives et calcul de l'écart normalisé.

d **R** e **é** K **da** a **c** rl **t**- **i** F **o** i **n** sc**.** herLefoduirinodieemesotngtérneéqruéeà $H$ l'a $O$ noedte $I$ selroénag $2$ i $Is^{-}$ sen $\rightarrow$ t m $I_{2}$ o $+$ le $2$ à $e^{-}$ m, odloen. cÀ $n($ l' $Ié_{2}$ q$)$ u $=$ iva $Q$ le$/$ n $(2$ ce $F$,$)$ ; l'équation

$2 2$
$n(H_{2}O) = \frac{Q}{2F} = \frac{0,2175}{2 \times 96485} = 1,127\times10^{-6} mol, m(H_{2}O) = 1,127\times10^{-6}\times18,0 = 2,029\times10^{-5} g.$

$w = \frac{m(H_{2}O)}{m_{éch}} = \frac{2,029 \times 10^{-5}}{0,1000} = 2,03 \times 10^{-4} =\Rightarrow w = 0,0203 \%$ en masse

Incertitude. $w$ est le produit/quotient de grandeurs indépendantes, donc les incertitudes-types
relatives se composent quadratiquement :

$\sqrt{\bigl( \bigr)^{2} \bigl( \bigr)^{2}} \sqrt{\bigl( \bigr)^{2} \bigl( \bigr)^{2}}$
$\frac{u(w)}{w} = \frac{u(Q)}{Q} + \frac{u(m_{éch})}{m_{éch}} = \frac{2,0 \times 10^{-3}}{0,2175} + \frac{1,0 \times 10^{-3}}{0,1000}$

$\sqrt{(9,2 \times 10^{-3})^{2} + (1,0 \times 10^{-2})^{2}} -_{2}$
$= = 1,36 \times 10 ,$

soit $u(w) = 0,0203 \times 1,36 \times 10^{-2} = 2,8 \times 10^{-4} \%$.

Écart normalisé avec la valeur attendue $h = 0,020\%$ et $u(h) = 0,001\%$ :

$E_{N} = \sqrt{\surd}_{\frac{\vert w - h\vert}{u(w)^{2} + u(h)^{2}}}= \frac{\vert0,0203 - 0,0200\vert}{(2,8 \times 10^{-4})^{2} + (1,0 \times 10^{-3})^{2}} = \frac{2,9 \times 10^{-4}}{1,04 \times 10^{-3}}$

$E_{N} = 0,28 < 2 :$ les deux valeurs sont compatibles

La mesure coulométrique confirme donc l'humidité annoncée du sucre blanc. On note que
l'incertitude est dominée par la pesée ( $1\%$ relatif) et non par la mesure de charge ( $0,92\%$) : c'est
sur la balance qu'il faudrait investir pour gagner en précision.

**Commentaire du correcteur.** Trois pièges. (i) Oublier le facteur $2$ dans $n(I_{2}) = Q/(2F)$ : le
résultat serait doublé et $E_{N}$ vaudrait $20$, conduisant à rejeter à tort l'échantillon. (ii) Prendre la
stœchiométrie de la réaction de Q33 (qui fait intervenir $2H_{2}O$ par $I_{2}$) au lieu de celle, réelle, donnée
juste après par l'énoncé : $H_{2}O$ et $I_{2}$ y sont bien en rapport $1:1$. (iii) Additionner les incertitudestypes absolues au lieu de composer les relatives quadratiquement. Le critère $E_{N} < 2$ doit être
énoncé, et la conclusion formulée en termes de compatibilité — non de « preuve d'égalité ».

## Partie C — Les procédés éco-responsables de lutte contre les nuisibles

**I — Synthèse de la (+)-népétalactone**
### Q36

**Rédaction.** Le symbole $(+)$ indique que le composé est **dextrogyre** : placé en solution dans
un polarimètre, il fait tourner le plan de polarisation d'une lumière polarisée rectilignement vers la
droite pour un observateur qui reçoit la lumière, c'est-à-dire que son pouvoir rotatoire spécifique
$[\alpha]_{\lambda}^{T}$ est positif.

$(+) \equiv$ dextrogyre : signe, mesuré expérimentalement, du pouvoir rotatoire

C'est une propriété expérimentale, qui dépend de la longueur d'onde, de la température et du
solvant. Elle n'a aucun lien systématique avec les descripteurs $R/S$, qui relèvent d'une convention
de nomenclature, ni avec les préfixes $D/L$ des sucres : on ne peut pas déduire l'un de l'autre.

**Commentaire du correcteur.** La faute à éviter est d'écrire « $(+)$ signifie $R$ » ou « $(+)$ signifie $D$
». La seule information contenue dans $(+)$ est le sens de rotation mesuré ; c'est d'ailleurs pourquoi
la question 42 doit passer par une chromatographie chirale et non par un simple polarimètre pour
identifier les deux énantiomères.
### Q37

**Stratégie.** Il s'agit de réduire un aldéhyde en alcool primaire sans toucher à la double liaison $C=C$
trisubstituée ni au centre stéréogène. Le réducteur du programme qui possède cette chimiosélectivité
est le tétrahydroborate de sodium ; son mécanisme s'écrit en modélisant $BH_{4}^{-}$ comme une source
d'ion hydrure.

**Rédaction.** Conditions opératoires. $NaBH_{4}$ (environ $0,3$ équivalent suffit en théorie, quatre
hydrures étant disponibles ; on en met usuellement $1$ équivalent) dans le méthanol ou l'éthanol, à
$0 \circ C$ puis retour à température ambiante, suivi d'une hydrolyse acide douce en fin de réaction.

Justification du choix. $NaBH_{4}$ est un donneur d'hydrure peu réactif : il réduit les aldéhydes et les
cétones, mais ni les alcènes non conjugués, ni les esters, ni les acides carboxyliques. La double liaison
$C6=C7$ du citronellal, isolée et non conjuguée au carbonyle, est donc intacte. Le centre stéréogène
C3 n'est pas mis en jeu : la configuration $(S)$ est conservée, ce qui est essentiel puisque toute la
stéréochimie de la (+)-népétalactone en découle (voir Q42). Un hydrure plus dur comme $LiAlH_{4}$
serait inutilement violent et incompatible avec un solvant protique.
Mécanisme (deux actes) :

$CH_{3}O-H$
$R O R \ominus$
$O$
$C$
$\ominus H C$
$H-BH_{3}$
$H$
$H$

1. addition nucléophile de l'hydrure sur le carbone
2. protonation de l'alcoolate par le solvant protique
électrophile du carbonyle

Figure 10: Réduction du (S)-citronellal ( $R =$ chaîne $-CH_{2}CH(CH_{3})CH_{2}CH_{2}CH=C(CH_{3})_{2}$) en (S)citronellol par $NaBH_{4}$/ $CH_{3}OH$. Le carbone du groupe carbonyle, appauvri en électrons par la
polarisation de la liaison $C=O$, est le site électrophile ; le doublet de la liaison $\pi$ se déplace sur
l'oxygène.

**Commentaire du correcteur.** Deux exigences. (i) Le mécanisme doit comporter les deux actes
: s'arrêter à l'alcoolate laisse un produit chargé, qui n'est pas le citronellol. (ii) La flèche part du
doublet de la liaison $B-H$ (assimilée à un hydrure) vers le carbone, jamais vers l'oxygène. Piège
de chimiosélectivité : proposer $H_{2}$/Pd, qui hydrogénerait la double liaison $C=C$ sans toucher au
carbonyle — exactement l'inverse de ce qu'on veut.
### Q38

**Stratégie.** Comparer les structures du réactif et des deux produits de la figure 16, atome par
atome : c'est la seule façon de nommer la transformation sans se tromper.

**Rédaction.** Le (S)-citronellol possède un groupe $C(CH_{3})_{2}$ en bout de chaîne, en position allylique
de la double liaison $C6=C7$. Sur les produits :

• le composé **2** porte, à la place d'un des deux méthyles, un groupe $-CH_{2}OH$ : c'est un alcool
allylique ;
• le composé **1** porte, à la même position, un groupe $-CHO$ conjugué à la double liaison : c'est un
aldéhyde $\alpha,\beta$-insaturé (énal).

L'alcool primaire initial (en C1) est intact dans les deux cas, et la double liaison n'a ni été hydrogénée
ni époxydée ; seule la liaison $C-H$ d'un méthyle allylique a été remplacée par $C-O$.

il s'agit d'une **oxydation allylique** : oxydation ménagée d'une liaison C–H en position allylique

Le $SeO_{2}$, en quantité catalytique ( $5\%$), est le réactif de l'oxydation ; l'hydroperoxyde de tert-butyle
( $3,5$ équivalents) est l'oxydant stœchiométrique qui le régénère, et l'acide salicylique un co-catalyseur.
Le composé **2** (alcool) est l'intermédiaire d'oxydation, le composé **1** (aldéhyde) le produit de la
seconde oxydation : les deux sont isolés côte à côte, ce qui est cohérent avec une oxydation en deux
temps sur le même site.
d'oxByidlaantiofnor$-$ m $I$ e $I$ l $I$ d(me éltahytlrea)nasufornmivaetaiuon $+I$ ci(taroldnéehllyodle) $\rightarrow$, so **1** it :unelepceartrebodnee $4$ aéllleyclitqrounes.passe du niveau

**Commentaire du correcteur.** La faute serait de répondre « oxydation » tout court, sans préciser
quel site est oxydé — l'énoncé demande d'identifier le type de transformation, et la molécule contient
déjà un alcool qui, lui, n'est pas touché. Il faut donc avoir regardé les deux structures dessinées. Ne
pas dire non plus « époxydation » : aucun atome d'oxygène n'est ponté sur la double liaison, qui
est conservée.

### Q39

**Stratégie.** Nombre d'oxydation : on attribue les électrons de chaque liaison à l'atome le plus
électronégatif. L'iode étant très légèrement plus électronégatif que le carbone ( $\chi_{I} = 2,66$ ; $\chi_{C} = 2,55$)
mais beaucoup moins que l'oxygène, le décompte se fait liaison par liaison sur l'atome d'iode de l'IBX.
Pour la seconde partie, il faut se souvenir que l'oxydation d'un alcool primaire s'arrête à l'aldéhyde
seulement si l'oxydant est sélectif.

**Rédaction.** Nombre d'oxydation de l'iode dans l'IBX. D'après la structure fournie au lexique,
l'iode est lié : à un carbone aromatique ($-1$, l'iode étant légèrement plus électronégatif que le
carbone), à un oxygène par une double liaison ( $+2$), à un groupe hydroxyle ( $+1$) et à l'oxygène du
cycle ( $+1$). Au total
$\frac{n.o.(I) = -1 + 2 + 1 + 1 = +III}{5}$

(La littérature désigne l'IBX comme un « iodane $\lambda$ », voire un réactif « de l'iode(V) » : ce décomptelà attribue la liaison $I-C$, très peu polarisée, au carbone. Le choix de convention déplace le résultat
de deux unités mais ne change rien à l'argument.)
Dans les deux conventions, l'iode se trouve à un degré d'oxydation anormalement élevé pour un
halogène, dont les états stables sont $-I$ et $0$. Il peut donc capter des électrons : c'est un oxydant.
Concrètement, l'IBX est réduit en acide 2-iodosobenzoïque $Ar-I=O$, où l'iode est à $+I$ (soit $+III$
dans l'autre convention) : la réduction met en jeu **deux électrons**, exactement ce que demande
l'oxydation alcool primaire $\rightarrow$ aldéhyde.

$R-CH_{2}OH + IBX -\rightarrow R-CHO + IBA + H_{2}O$

(l'IBA précipite dans l'acétonitrile, d'où l'étape « 2) filtration » de la figure 17).
Produit avec un oxydant non sélectif. L'hypochlorite de sodium est un oxydant fort qui ne s'arrête
pas au stade aldéhyde : il oxyde l'alcool primaire jusqu'à l' **acide carboxylique**, et oxyde également
l'aldéhyde déjà présent sur le composé **1** — un aldéhyde s'oxyde encore plus facilement qu'un alcool.
On obtiendrait donc le **diacide** :

$CO_{2}H$
$HO_{2}C$

$CH_{3} CH_{3}$

Figure 11: Produit attendu de l'action d'un oxydant non sélectif ( $Na^{+};ClO^{-}$) sur le composé **1**
: l'acide $(E)$-2,6-diméthyloct-2-ènedioïque. La double liaison trisubstituée et sa géométrie $E$ sont
conservées ; les deux extrémités sont portées au niveau d'oxydation de l'acide carboxylique. Le
carbone stéréogène, non concerné, garde sa configuration.

L'intérêt de l'IBX apparaît alors clairement : c'est sa sélectivité (arrêt au stade aldéhyde) qui
permet d'isoler le dialdéhyde **3**, indispensable à la cyclisation de la question suivante.

**Commentaire du correcteur.** Le nombre d'oxydation doit être calculé, liaison par liaison, en
énonçant la convention d'électronégativité employée — l'affirmer sans justification ne vaut rien, et
la liaison $I-C$ est précisément le point délicat. Sur la seconde partie, la faute classique consiste à ne
transformer que l'alcool en acide en laissant l'aldéhyde intact : un oxydant qualifié de « non sélectif
» ne peut pas épargner la fonction la plus oxydable de la molécule. Il faut dessiner le produit,
comme le demande le verbe « représenter ».

### Q40

**Stratégie.** La DIPEA est une base encombrée et non nucléophile : elle ne s'additionne pas sur
les carbonyles, elle arrache un proton. Le proton le plus acide de la molécule est celui porté par
un carbone en $\alpha$ d'un groupe carbonyle ; l'anion obtenu doit ensuite pouvoir réaliser l'addition de
Michael intramoléculaire annoncée, ce qui désigne sans ambiguïté le site à déprotoner.

**Rédaction.** Numérotons le 8-oxocitronellal **3** de $C1$ (aldéhyde saturé) à $C8$ (aldéhyde conjugué),
comme dans son nom. Deux positions sont énolisables, mais une seule convient :

• $C2$, en $\alpha$ de l'aldéhyde saturé $C1$ : l'anion formé est un **énolate**, stabilisé par délocalisation de la
charge sur l'oxygène (formalisme de la mésomérie) ; il est nucléophile sur $C2$ ;
• $C6$ et $C8$ appartiennent au système conjugué de l'énal : $C6$ est le carbone électrophile (position
$\beta$), il ne peut pas être le nucléophile.

La déprotonation en $C2$ est donc la seule qui produise un nucléophile ; de plus, l'attaque de $C2$
sur $C6$ ferme un cycle à cinq chaînons ( $C2,C3,C4,C5,C6$), c'est-à-dire le cyclopentane du squelette
iridoïde de la népétalactone : la géométrie confirme le choix.

$O^{\ominus} O$

$C H R \leftarrow\rightarrow C H_{\ominus} R$
$C C$

$H H$

Figure 12: Les deux formes limites de l'énolate formé en $C2$ ( $R$ = reste de la chaîne, $C3$ à $C8$). La
charge est délocalisée sur l'oxygène (forme la plus contributive, l'oxygène étant le plus électronégatif)
et sur le carbone $C2$, siège de la nucléophilie. C'est la nucléophilie ambidente de l'énolate.

$O^{\ominus}$
$CH3 CH_{3}$

$C H$
$C$
$C C O$
$C$

$H H$
$H$

Figure 13: Structure complète du premier intermédiaire réactionnel anionique : l'énolate du 8oxocitronellal, déprotoné en $C2$. L'énal conjugué $C6=C7-C8=O$, à droite, est intact : c'est lui qui
jouera le rôle d'accepteur de Michael.

Sur la faisabilité de la déprotonation. La DIPEA est une base faible ( $pK_{a}$ de son acide conjugué
$\approx 11$) devant l'acidité d'un aldéhyde ( $pK_{a} \approx 17$) : l'équilibre de déprotonation est très défavorable,
et l'énolate n'est présent qu'en concentration infime. Cela suffit : l'étape suivante, irréversible et
intramoléculaire, consomme l'énolate au fur et à mesure et déplace l'équilibre. C'est bien pourquoi
la DIPEA est en quantité catalytique ( $20\%$).

**Commentaire du correcteur.** L'énoncé demande de « représenter la structure » : il faut donc
dessiner la molécule entière, et non écrire « l'énolate de **3** ». Deux erreurs de fond. (i) Déprotoner

en $C7$ ou proposer un anion sur le carbone $\beta$ : on obtient un anion qui ne peut pas jouer le rôle de
nucléophile dans une addition de Michael. (ii) Faire intervenir la DIPEA comme nucléophile : une
amine tertiaire très encombrée est choisie précisément pour ne pas s'additionner sur les aldéhydes.
Signaler que la déprotonation est peu avancée mais suffisante est un plus qui montre qu'on a compris
le rôle catalytique de la base.
### Q41

**Stratégie.** Addition de Michael : le nucléophile attaque le carbone $\beta$ du système conjugué, la
double liaison $C=C$ se déplace vers le carbonyle et la charge se retrouve sur l'oxygène. Trois flèches
courbes suffisent, et la cyclisation impose que le nucléophile ( $C2$) et l'électrophile ( $C6$) se rencontrent
en formant un cycle à cinq chaînons.

**Rédaction.** L'accepteur de Michael est l'énal $C6=C7-C8(=O)H$. Sa polarisation, lue sur les
formes mésomères, place le déficit électronique sur le carbone $\beta$, c'est-à-dire $C6$ ; c'est aussi sur $C6$
que le coefficient de la BV du système conjugué est le plus grand, ce qui justifie la régiosélectivité
d'addition $1,4$ (contrôle orbitalaire). Trois mouvements électroniques simultanés :

1. le doublet $\pi$ de l'énolate $C1=C2$ attaque $C6$ : la liaison $C2-C6$ se forme et le cycle à cinq chaînons
se referme ;

2. le doublet $\pi$ de $C6=C7$ se déplace sur la liaison $C7-C8$ ;

3. le doublet $\pi$ de $C8=O$ se replie sur l'oxygène, qui porte la charge négative.

$O^{\ominus}$
$CH3 CH_{3}$

$C H$
$C$
$C C O$
$C$

$H H$
$H$

$\uparrow$
$\uparrow$
$\downarrow$
$O^{\ominus}$

$CH CH_{3}$
$C$

$CHO$

$CH_{3}$

Figure 14: Addition de Michael intramoléculaire. En haut, l'énolate de la question 40 avec les trois
flèches courbes ; en bas, le second intermédiaire réactionnel anionique : le cyclopentane portant
l'aldéhyde (issu de $C1$), le méthyle (issu de $C3$) et un nouvel énolate $C7=C8-O^{-}$. Ce sont bien
les cinq carbones $C2$ à $C6$ qui forment le cycle, et le méthyle porté par $C3$ se retrouve sur le cycle,
comme dans la (+)-népétalactone.

Contrôle de cohérence avec le produit final. Le squelette obtenu est exactement celui de la
népétalactone (figure 14) : un cyclopentane portant un méthyle, fusionné en $C2$ et $C6$ à un cycle à
six chaînons qui se refermera par estérification entre l'oxygène de l'énolate et le carbone $C1$, une fois
celui-ci activé par le catalyseur carbénique NHC et l'oxydant $A$ (étape non demandée). La double
liaison $C7=C8$ de l'énolate devient la double liaison énolique du cycle lactonique, et le méthyle porté
par $C7$ celui qui figure sur la lactone : tout concorde.

**Commentaire du correcteur.** Trois écueils. (i) Faire attaquer le carbone du carbonyle $C8$
(addition $1,2$) au lieu du carbone $\beta$ : on obtiendrait un cycle à sept chaînons et un alcoolate,
incompatible avec la structure finale. (ii) Oublier la troisième flèche et laisser une charge sur un
carbone : l'énoncé précise que le second intermédiaire est anionique, et c'est un énolate. (iii) Ne pas
vérifier la taille du cycle formé : compter les atomes ( $C2$ à $C6$, soit cinq) est le contrôle qui valide
toute la réponse.
### Q42

**Stratégie.** Le mélange racémique sert d'étalonnage : il fixe les deux coefficients $k_{i}$, puisqu'on y
connaît les concentrations. On les applique ensuite au chromatogramme du produit de synthèse.
Les coefficients étant presque égaux, on vérifiera que le résultat est insensible à cette correction.

**Rédaction.** Étalonnage (figure 19). Le mélange est racémique et $C_{tot} = 1 mmol \cdot L^{-1}$, donc
$C_{1} = C_{2} = 0,500 mmol \cdot L^{-1}$. Avec $p_{i} = k_{i}C_{i}$ :

$k_{1} = \frac{50,18}{0,500} = 100,4, k_{2} = \frac{49,82}{0,500} = 99,6 ($ en $\% \cdot L \cdot mmol^{-1}).$

Produit de synthèse (figure 20). Le pic à $t_{R} = 21,98$ min est celui du $(+)$-énantiomère (même temps
de rétention que le pic 1 de la figure 19, à $0,05$ min près), le pic à $25,68$ min celui du $(-)$. Les
concentrations, à un facteur d'échelle commun près qui se simplifiera :

$C_{1} = \frac{98,50}{100,4} = 0,9812, C_{2} = \frac{1,50}{99,6} = 0,01506.$

$ee = \frac{\vert C_{1} - C_{2}\vert}{C_{1} + C_{2}} = \frac{0,9812 - 0,0151}{0,9812 + 0,0151} = 0,9698$

$ee = 97,0 \%$ en faveur de la (+)-népétalactone

soit une composition $98,5\%$ / $1,5\%$. On remarque que le calcul direct sur les pourcentages d'aire,
$(98,50-1,50)/100 = 97,0\%$, donne la même valeur : c'est que $k_{1} \simeq k_{2}$ à $0,8\%$ près. L'étalonnage était
néanmoins nécessaire pour établir cette égalité, que rien ne garantissait a priori — deux énantiomères
ont la même réponse dans un détecteur achiral, mais rien ne le dit dans l'énoncé.

**Commentaire du correcteur.** Deux fautes. (i) Oublier que dans un racémique la concentration
de chaque énantiomère est la moitié de $C_{tot}$ : les $k_{i}$ seraient divisés par deux (sans conséquence sur
$ee$, mais la valeur demandée serait fausse). (ii) Donner $ee$ sans unité de comparaison ni identification
de l'énantiomère majoritaire : la question porte sur la synthèse de la $(+)$-népétalactone, il faut dire
que c'est bien elle qui domine, en s'appuyant sur les temps de rétention.
### Q43

**Rédaction.** Les trois étapes qui séparent le (S)-citronellol de la (+)-népétalactone ont des
rendements de $70\%$ (oxydation allylique, composé **1**), $58\%$ (oxydation par l'IBX, composé **3**) et
$84\%$ (cyclisation catalysée par le NHC). Les rendements se multiplient :

$\rho = 0,70 \times 0,58 \times 0,84 = 0,341 =\Rightarrow \rho_{global} = 34 \%$

**Commentaire du correcteur.** Les rendements se multiplient, ils ne s'additionnent ni ne se
moyennent. Il faut aussi compter les bonnes étapes : la réduction du citronellal en citronellol
(Q37) est antérieure au point de départ imposé par l'énoncé (« à partir du (S)-citronellol ») et
ne doit pas figurer dans le produit. Le rendement de $70\%$ est donné « sur l'ensemble de l'étape
[synthèse-purification] » : il inclut donc déjà les pertes de purification, et le fait que le composé **2**
soit coproduit.

**II — Étude de la phéromone du puceron vert**
### Q44

**Stratégie.** Une unité isoprène est un squelette à cinq carbones : une chaîne de quatre
carbones portant un méthyle (ou un méthylidène) sur le deuxième. Il suffit de repérer les trois
méthyles/méthylidènes du farnésène et de couper la chaîne entre eux.

**Rédaction.** Le trans- $\beta$-farnésène a pour formule $C_{15}H_{24}$ : quinze carbones, soit exactement
trois unités $C_{5}$. En numérotant la chaîne principale de $C1$ (extrémité vinylique) à $C12$, les trois
ramifications sont : le méthylidène sur $C3$, le méthyle sur $C7$, le méthyle sur $C11$. Les coupures se
font donc entre $C4$ et $C5$, puis entre $C8$ et $C9$ :

$CH_{3}$

$CH_{3} CH_{3}$
**unité A**
**unité B unité C**

$CH_{3}$

$C CH_{2}$
$H_{2}C CH$

Figure 15: En haut : les deux coupures (traits obliques) font apparaître les trois unités isoprène du
trans- $\beta$-farnésène. Chacune est une chaîne de quatre carbones portant une ramification $C_{1}$ sur son
deuxième carbone. En bas : l'isoprène, 2-méthylbuta-1,3-diène, dont le squelette est celui de chaque
unité.

L'enchaînement est **tête-à-queue** : le carbone ramifié (« tête ») d'une unité est relié, par un
carbone d'écart, à l'extrémité non ramifiée (« queue ») de la suivante. C'est la règle isoprénique, qui
range le farnésène dans la famille des sesquiterpènes (trois unités isoprène, $C_{15}$) — et, plus largement,
des isoprénoïdes évoqués en tête de partie C, dont fait aussi partie la népétalactone (deux unités,
$C_{10}$ : un iridoïde monoterpénique).

**Commentaire du correcteur.** Le piège est de vouloir retrouver dans le farnésène trois motifs
isoprène intacts, avec leurs deux doubles liaisons : la trimérisation crée des liaisons $\sigma$ et déplace les
doubles liaisons, seul le squelette carboné est conservé. La réponse doit donc porter sur la charpente,
et être dessinée : une phrase ne « fait pas apparaître sur un schéma » les trois unités, comme le
demande l'énoncé.
### Q45

**Stratégie.** Deux orbitales de fragment n'interagissent que si elles ont la même symétrie vis-à-vis
des éléments de symétrie communs aux deux fragments, et des énergies pas trop différentes. Il faut
donc classer $d_{xz}$, $d_{yz}$, HO et BV selon leur comportement dans le plan miroir qui échange les deux
carbones terminaux de l'allyle.

**Rédaction.** Repérage géométrique. Le ligand allyle est dans le plan $xy$ et le métal s'approche
selon $z$. Plaçons les deux carbones terminaux symétriquement de part et d'autre du plan $(xOz)$
(c'est-à-dire le long de $\pm y$), le carbone central étant décalé selon $x$. Le système $\pi$ de l'allyle est bâti
sur les orbitales $2p_{z}$ des trois carbones, perpendiculaires au plan du ligand — comme le montrent les
dessins de la figure 22. L'élément de symétrie commun aux deux fragments est le plan $\sigma = (xOz)$,
qui échange les deux carbones terminaux.
Classement par symétrie.

• **HO du ligand** ( $\psi_{2}$, non liante) : coefficient nul sur le carbone central, coefficients opposés sur
les carbones terminaux $\Rightarrow$ **antisymétrique** par $\sigma$.
• **BV du ligand** ( $\psi_{3}$, antiliante) : coefficients de même signe sur les carbones terminaux, de signe
opposé et de plus grand module sur le carbone central $\Rightarrow$ **symétrique** par $\sigma$.
• $d_{yz} \propto yz$ change de signe quand $y \rightarrow -y \Rightarrow$ **antisymétrique** par $\sigma$.

• $d_{xz} \propto xz$ est inchangée quand $y \rightarrow -y \Rightarrow$ **symétrique** par $\sigma$.

Il n'y a donc que **deux** interactions à deux orbitales possibles, et elles sont indépendantes :

$HO(\psi_{2}) \leftarrow\rightarrow d_{yz}$ et $BV(\psi_{3}) \leftarrow\rightarrow d_{xz}$

Le recouvrement $d_{xz}/\psi_{3}$ est non nul parce que le carbone central est décalé selon $x$ par rapport aux
deux carbones terminaux : il voit un lobe de $d_{xz}$ de signe opposé à celui que voient les carbones
terminaux, ce qui compense exactement l'alternance de signes de $\psi_{3}$ et rend les contributions
additives.
Occupation. Le fragment L est l'anion allyle $C_{3}H_{5}^{-}$ : son système $\pi$ compte $4$ électrons, $\psi_{1}^{2}\psi_{2}^{2}$,
donc la HO est **doublement occupée** et la BV **vacante**. Le fragment M apporte le doublet dessiné
sur $d_{xz}$, $d_{yz}$ étant vacante. Ces quatre électrons se placent, selon le principe de construction, dans
les deux orbitales moléculaires les plus basses du diagramme, qui sont les deux combinaisons liantes
; les deux combinaisons antiliantes restent vacantes.

$E E$
antiliante $d_{xz}/\psi_{3}$

BV $\psi_{3}$
antiliante $d_{yz}/\psi_{2}$

$d_{yz}$

$d_{xz}$
liante $d_{xz}/\psi_{3}$
HO $\psi_{2}$
**rétrodonation donation**
**M** $\rightarrow$ li **L** ante $d_{yz}/\psi_{2}$ **L** $\rightarrow$ **M**

M L

Figure 16: Diagramme d'orbitales moléculaires de l'interaction $M$–allyle, complété. Chaque
interaction est à deux orbitales et deux (ou zéro) électrons ; les quatre électrons disponibles
occupent les deux orbitales liantes, le bilan est donc stabilisant. L'orbitale liante basse est
majoritairement développée sur le ligand (donation), l'orbitale liante haute majoritairement sur
le métal (rétrodonation).

**Commentaire du correcteur.** La justification doit être une justification de symétrie : dire que
« $d_{yz}$ interagit avec la HO parce qu'elles sont proches en énergie » est insuffisant, et se tromper
de plan miroir inverse les deux appariements. Une erreur fréquente consiste à oublier que le ligand
est traité comme l'anion allyle, ce que l'énoncé précise expressément : avec le radical $C_{3}H_{5}^{\bullet}$ on ne
placerait que trois électrons et le bilan serait différent. Enfin, il faut conclure sur l'occupation des
quatre niveaux, y compris pour dire que les antiliantes sont vides — c'est ce qui rend la liaison
stabilisante.

### Q46

**Stratégie.** Lire le diagramme en termes de transferts de densité électronique, puis traduire chaque
transfert en une modification de réactivité du ligand.

**Rédaction.** Deux effets, de sens opposés sur la charge du ligand, mais convergents sur la réactivité
:

• ls **D** iea **o** nr **n** ette **a** r **t** od **i** uo **o** vn **n** etn $\psi$ lt $e^{2}$ sd $\rightarrow$ acones $M$ ffiu**.** cniLeeenostrsdbeistuoanxletélmpeocortltrééocsnusplaaqirrueil,elidsaacnnatsrebldo'aénnleoisocnatelairslmélyeilnesualuribxlre,es,mioèégctceausl.pdaLeiaelnadtce $\psi$ hn $a^{2}$ sir—tgéeéonlreébcgittaratolinevienqou—ne

des carbones terminaux diminue : **le ligand perd son caractère carbanionique**, c'est-à-dire
sa nucléophilie et sa basicité.
• nc **R** aé **é** rcb **t** e **r** sos **o** na **d** eisr **o** e **n** vao **a** ui **t** sx **i** i **o** né **n** sta: $dp^{x}$ le $e^{z}$ ss $\rightarrow$ ldia'i $\psi$ in $s^{3}$ soe**.** nrsLtie $C$ ond$-$.o $C$ ubdleetld'aullmyléetsa'lapffeauibplliesspeanrtt,iecleleqmueinftac $\psi i^{3}$ li,teorlbeitgalliessaenmteilniatn $\eta t^{3}$ e $\rightarrow$ ent $\eta$ r $e^{1}$

De plus, la BV du complexe est l'antiliante $d_{yz}/\psi_{2}$, qui garde une forte composante sur les carbones
terminaux du ligand : ceux-ci deviennent des sites accepteurs.

la coordination inverse la polarité du ligand : d'un carbanion très nucléophile,
l'allyle devient un fragment électrophile sur ses carbones terminaux, transférable

C'est exactement ce qu'il faut pour la catalyse : un carbanion libre réagirait violemment et
sans sélectivité, tandis que l'allyle coordiné est « apprivoisé » — assez stable pour exister, assez
électrophile pour subir une attaque nucléophile ou pour s'insérer dans une chaîne en croissance.

**Commentaire du correcteur.** La question dit « déduire du diagramme précédent » : la réponse
doit s'appuyer explicitement sur les deux interactions identifiées en Q45, et non sur une culture
générale de chimie organométallique. L'erreur est de conclure que le ligand devient plus nucléophile
parce que le métal lui rétrodonne des électrons : la rétrodonation peuple une orbitale antiliante entre
carbones et ne compense pas la perte du doublet $\psi_{2}$, qui est ce qui faisait la nucléophilie.
### Q47

**Stratégie.** Reconnaître dans la figure 23 les étapes élémentaires d'un cycle catalytique
organométallique — le programme précise qu'aucun cycle n'est exigible mais que les étapes d'un
cycle fourni doivent être reconnues. Puis sommer les étapes : tout ce qui apparaît de part et d'autre
du cycle se simplifie, il ne reste que les réactifs et les produits.

**Rédaction.**

**Étape Nom Description**
1 Coordination ( $\eta^{2}$) Une molécule d'éthylène se coordine au nickel par sa
liaison $\pi$ (liaison de type donation/rétrodonation),
sans changement du degré d'oxydation.
2 Insertion migratoire (1,2) L'alcène coordiné s'insère dans la liaison $Ni-H$
: le complexe hydruro devient un complexe
$[Ni]-CH_{2}CH_{3}$ (éthyle).
3 Coordination ( $\eta^{2}$) Une seconde molécule d'éthylène se coordine sur le
site vacant.
4 Insertion migratoire (1,2) L'alcène s'insère cette fois dans la liaison $Ni-C$ :
on obtient $[Ni]-CH_{2}CH_{2}CH_{2}CH_{3}$ (butyle). C'est
l'étape de croissance de chaîne.
5 $\beta$-élimination Un hydrogène porté par le carbone en $\beta$ du nickel
est transféré sur le métal ; il se forme le but-1-ène,
qui se décoordine, et $[Ni]-H$ est régénéré.

Le complexe $[Ni]-H$ apparaît au début et à la fin du cycle : il n'est ni consommé ni produit,
c'est bien un **catalyseur**. En sommant les cinq étapes, tous les intermédiaires se simplifient et il
reste

$[Ni]-H$
$2 CH_{2}=CH_{2} -----\rightarrow CH_{2}=CH-CH_{2}-CH_{3} ($ dimérisation de l'éthylène en but-1-ène$)$

La conservation des éléments se vérifie : $C_{4}H_{8}$ de part et d'autre.

**Commentaire du correcteur.** Il faut nommer les étapes avec le vocabulaire consacré — «
coordination », « insertion migratoire », « $\beta$-élimination » — et non les décrire (« il se passe
ceci »). Deux confusions fréquentes : appeler « addition oxydante » l'étape 1 (le degré d'oxydation
du nickel ne change pas : c'est une simple coordination) et appeler « élimination réductrice » l'étape
5 (une élimination réductrice couplerait deux ligands entre eux ; ici un hydrogène est transféré au
métal, c'est une $\beta$-élimination). Ne pas oublier la question posée en second : l'équation de la réaction
catalysée, qui ne doit contenir ni nickel ni intermédiaire.
### Q48

**Stratégie.** L'éthylène est symétrique : aucune question de régiosélectivité ne se pose. L'isoprène
ne l'est pas — c'est là que la sélectivité se joue. Il faut donc désigner l'étape où le squelette carboné
se construit.

**Rédaction.** L'étape clé est l' **insertion migratoire** (étapes 2 et 4 transposées à l'isoprène).
En effet, l'isoprène $CH_{2}=C(CH_{3})-CH=CH_{2}$ est un diène dissymétrique : il peut se coordiner et
s'insérer par l'une ou l'autre de ses extrémités, et la liaison carbone-carbone se forme donc soit sur
$C1$, soit sur $C4$. Deux enchaînements sont possibles pour chaque nouvelle unité :

• tête-à-queue : l'extrémité non ramifiée du nouveau monomère se lie au carbone en croissance $\Rightarrow$
squelette du trans- $\beta$-farnésène (Q44) ;
• tête-à-tête ou queue-à-queue : $\Rightarrow$ isomères de position, ceux-là mêmes que l'énoncé signale dans
le mélange obtenu.

Or l'insertion d'un diène conjugué dans la liaison $Ni-C$ produit un intermédiaire $\eta^{3}$-allylique —
exactement le motif étudié aux questions 45 et 46. La régiosélectivité de l'insertion suivante est donc

gouvernée par la répartition de la densité électronique dans ce ligand allylique et par l'encombrement
stérique autour du nickel, tous deux ajustés par les ligands spectateurs (l'alcoolate $OR$ à longue
chaîne et la phosphine $PPh(NEt_{2})_{2}$) : c'est ainsi que ce catalyseur particulier « possède les meilleures
sélectivités en trans- $\beta$-farnésène ».

c'est la régiosélectivité de l'étape d'insertion migratoire qui impose
l'enchaînement tête-à-queue, donc le squelette du farnésène

Deux remarques complémentaires : le nombre d'insertions avant la $\beta$-élimination fixe la taille de
lfi'oxleiglaompèorseit(iodneudxeilnasedrotuiobnlse $\rightarrow$ liaidsiomnètreersm, tinroailse $\rightarrow$—tdri'moùèrlee rmecohtiefrc $C$ h $H$ é), $=$ e $C$ t c $H$'e$-$ st $C$ l $($ a $=\beta C$-é $H$ lim$)-$ inacatiroanctfiénriaslteiqquuei
$2 2$
du $\beta$-farnésène. Mais c'est bien l'insertion qui décide de la connectivité du squelette.

**Commentaire du correcteur.** Répondre « la coordination » est le contresens à éviter : la
coordination place le diène sur le métal, elle ne crée aucune liaison carbone-carbone. Répondre « la
$\beta$-élimination » ne vaut que pour la position des insaturations, pas pour l'enchaînement des unités,
qui est l'objet de la question. Il faut relier explicitement la réponse à l'intermédiaire $\eta^{3}$-allylique
étudié aux questions précédentes : le sujet a construit toute cette partie pour cela.

$+$ **B** $1$ **il** $3$ **a**$,$ **n** $9$**.** $kJ$ L $\cdot$ e $m$ s $ol4_{-}8_{1}$ qeute $\Delta$ stio $Sn_{\circ}$ s son $=$ t $+$ tr $3$ a $4$ it$,9$ ées $J$. $\cdot KL_{-}e_{1}$ s $\cdot m$ ré $o$ su $l_{-}$ l $t_{1}$ at(sQ8n)u,m $T$ ériq $=$ ue $3$ s $98$ priKnci(pQa9u)x ;: $\alpha\Delta_{r}=H_{1}^{\circ}+_{\rightarrow}1_{2}2,2=_{\circ}$

(e(QQt 21 $\alpha$ 3 $5^{\infty}$)-Qe1 $=$ t6 $T$)$-$; $3\Pi,9=^{\circ}=$ ( $1$ Q $0193$ 1 $7,$ 2 $3$)K$,^{r}$ boa $(^{1}$ rr $Q^{\rightarrow}$ dc2 $r^{2}$ oe6n)1t;ree $p$ n $H34$ s $=$ abca $1$ crh $2,$ am $5$ roeassueurceéhtsaue(nQla2g $H$ 0e$)^{+}$ (Q;a $P$ 2v8e $($)c $C$; $Ok^{i}D_{2}=)_{éq}=8=,1789\times0,11k\times0g^{-}\cdot1^{3}h0_{-}^{-}L_{1}^{2}\cdot$, $m$ b $\Phi a^{0}o$ r $l=^{-}à^{1}4\cdot18m090i$ k $0nW^{-}K^{1}$,

$chgt V$
$D_{C} = 642 kg \cdot h^{-1}$ (Q29-Q31) et $D_{C}^{\prime} = 173 kg \cdot h^{-1}$ pour $x_{S3} = 0,41$ (Q32) ; $w = 0,0203\%$ d'eau
avec $E_{N} = 0,28$ (Q35) ; $ee = 97\%$ (Q42) et $\rho_{global} = 34\%$ (Q43).
