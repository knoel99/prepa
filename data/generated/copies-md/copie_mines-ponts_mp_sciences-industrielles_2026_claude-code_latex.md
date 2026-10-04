# Corrigé — Épreuve de Sciences industrielles

Concours commun Mines-Ponts, session 2026 — filière MP
Machine à gravure laser hautes performances (backlight PHLOX)

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a été rédigé à partir du seul sujet et du programme officiel de Sciences
industrielles de l'ingénieur MPSI-MP (2021) : c'est une copie IA, pas un corrigé du jury. Les blocs «
Commentaire du correcteur » signalent les pièges intrinsèques de chaque question; ils n'attribuent
aucune statistique ni aucune remarque à un jury.

**Thème et fil directeur.** Le sujet suit une chaîne de conception complète sur un seul axe d'une
machine de gravure laser : le besoin optique (une gravure régulière exige une vitesse constante dans
la zone utile) impose une loi de mouvement en trapèze de vitesse; cette loi impose une masse et une
accélération, donc un choix de motorisation; ce choix impose une architecture électromagnétique
(moteur linéaire synchrone, MLS); cette architecture impose enfin une commande — autopilotage,
boucle de vitesse, boucle de position. Chaque partie valide une exigence numérotée du diagramme
de l'Annexe 1, si bien que le sujet se lit comme une vérification de cahier des charges, exigence par
exigence.
Le fil directeur est donc une question unique, posée cinq fois : la solution technique retenue
tient-elle la performance annoncée? — 10 minutes de gravure (partie 3), une masse en mouvement
minimale (partie 4), 1000 N et les limites du guidage (partie 5), une poussée constante (partie 6),
60 rad $\cdot s^{-1}$ de bande passante et 6 $0^{\circ}$ de marge de phase (partie 7).

**Carte stratégique.** Le sujet compte 24 questions réparties en 6 parties traitées et une synthèse.
Sa structure, et non un barème (inconnu), suggère l'ordre suivant.
— **Bloc immédiatement rentable** (Q1 à Q3, Q6 à Q8, Q15 à Q19) : cinématique de description,
trapèze de vitesse, théorème de l'énergie cinétique, réduction de schéma-blocs et réglage d'une
boucle du premier ordre. Aucun calcul long; tout se joue sur la rigueur des justifications et sur
les unités.
— **Cœur technique** (Q9 à Q11) : c'est la seule fois où il faut écrire un théorème du moment
dynamique complet, avec des bras de levier dans deux directions. Les produits vectoriels doivent
être posés en toutes lettres; c'est là que les erreurs de signe se paient.
— **Verrou calculatoire** (Q12 à Q14) : la somme trigonométrique triphasée. Elle se franchit avec
une seule identité ( $sinpcosq$) et la nullité de la somme des trois exponentielles déphasées de
$2\pi/3$. Sans cette factorisation, la question s'enlise.
— **Verrou méthodologique** (Q20 à Q24) : la synthèse du correcteur à avance de phase. La démarche est stéréotypée et doit être annoncée avant d'être appliquée; les tracés demandés (lecture
du gain et de la phase à $\omega_{0dB}$, bande à $\pm5\%$, décalage de traînage) font partie de la réponse.

**Note de lecture (importante).** Quatre questions s'appuient sur des documents qui ne figurent
que sur le cahier de réponses, non diffusé avec l'énoncé : les schémas cinématiques proposés au choix
(Q1), les valeurs numériques de la transmission vis-écrou (Q4), la réponse fréquentielle en boucle
ouverte (Q23) et les courbes de réponse temporelle (Q24). Elles sont traitées ainsi :
— Q1 : le schéma correct est construit et justifié point par point, de sorte que le choix parmi les
propositions du cahier soit immédiat;

— Q4 : l'expression analytique est établie complètement, et la conclusion est menée par un raisonnement de seuil (« quelle inertie de vis rendrait la solution rotative compétitive?») qui ne suppose
aucune valeur numérique inventée;
— Q23 et Q24 : la fonction de transfert en boucle ouverte avant correction est entièrement déterminée par les résultats de la Q19 ( $K_{X} = 1$, $\tau_{X} = 1/60$ s); ses diagrammes de Bode et les réponses
temporelles sont donc recalculés et tracés dans ce document, ce qui reproduit exactement les
courbes du cahier de réponses.
## Partie 1 — Présentation et modèle cinématique

**Question 1**

**Stratégie.** Le schéma cinématique se déduit de trois informations de l'énoncé, et de trois seulement : (i) l'inducteur d'un MLS n'est pas en contact avec l'induit, donc le moteur n'apporte aucune
liaison — c'est le rail, lié au carter, qui réalise le guidage; (ii) chaque rail assure un **guidage en**
**translation linéaire**, donc une glissière; (iii) les deux axes agissent **indépendamment** par rapport au
carter, l'axe X portant le miroir et l'axe Y portant la plaque : les deux chaînes sont montées en
parallèle sur le carter, jamais l'une sur l'autre.

**Rédaction.** On identifie d'abord les classes d'équivalence cinématique.
— $0$ = carter machine + source laser + périscope + poutre rigide + inducteur X + rail X +
inducteurs Y1 et Y2 + rails Y1 et Y2 (tous rigidement liés au carter);
— $E_{X}$ = induit X + miroir de découpe;
— $E_{Y}$ = induits Y1 et Y2 + plaque guide (rigidement liés entre eux).
Les liaisons sont alors :
— une **glissière de direction** $X\vec$ entre $0$ et $E_{X}$, réalisée par le rail X;
— **deux glissières de direction** $Y\vec$ , en parallèle, entre $0$ et $E_{Y}$ , réalisées par les rails Y1 et Y2.

Il n'existe **aucune** liaison mécanique entre $E_{X}$ et $E_{Y}$ : le faisceau laser assure un couplage optique,
pas cinématique. Le schéma retenu est celui de la figure 1 : deux branches indépendantes issues du
bâti, l'une à une glissière $X\vec$ , l'autre à deux glissières $Y\vec$ en parallèle. $\square$

$Z\vec$

$X\vec$

$E_{X}$ : induit X $l^{aser} E_{Y}$ : induits Y1 et Y2
+ miroir de découpe + plaque guide

$X\vec Y\vec Y\vec$

$0$ : carter machine (référentiel galiléen)

**Figure 1** – Schéma cinématique retenu : une glissière d'axe $X\vec$ pour l'ensemble (induit X + miroir),
deux glissières d'axe $Y\vec$ en parallèle pour l'ensemble (induits Y1, Y2 + plaque guide), les deux
branches étant montées directement sur le carter. Le faisceau laser (tirets) n'est pas une liaison
mécanique.

**Commentaire du correcteur.** Trois pièges, et un seul est réellement discriminant. Premier
piège : monter l'axe X sur l'axe Y (chaîne en série, comme sur une table croisée classique). L'énoncé
l'interdit explicitement — « la machine permet la mise en mouvement de translation indépendante
par rapport au carter machine selon $X\vec$ et $Y\vec$ » — et l'Annexe 2 le confirme : la poutre rigide portant
l'axe X est encastrée sur le carter, la plaque guide repose sur ses propres rails. Deuxième piège : faire
apparaître une liaison au niveau du moteur. Un MLS travaille par entrefer; il transmet un effort,
pas une liaison. Un schéma qui dessine une glissière « moteur » en plus de la glissière « rail » double
indûment le nombre de liaisons. Troisième piège : ne dessiner qu'une seule glissière pour l'axe Y
alors que l'énoncé insiste sur deux MLS et deux rails rigidement liés à la même plaque. Les deux
glissières parallèles de même direction surdéterminent le mouvement : le montage n'est possible que
si les deux rails sont rigoureusement parallèles — c'est une contrainte de fabrication réelle, et c'est
le prix payé pour la raideur et la symétrie d'effort sur une plaque de $50 \times 50$ c $m^{2}$. (Le calcul d'un
degré d'hyperstatisme n'est pas au programme MPSI-MP : la remarque reste technologique.)
## Partie 3 — Durée d'un cycle de gravure (exigence 1.1)

**Question 2**

**Stratégie.** La loi trapézoïdale est donnée en vitesse; l'accélération s'obtient en dérivant (fonction
en escalier) et la position en intégrant (raccordement parabole–droite–parabole). Le seul point de
rédaction qui compte est la continuité : $x$ et $x\dot$ sont continues, $x\ddot$ ne l'est pas.

**Rédaction.** Sur $[0,t_{1}]$ l'accélération vaut $+a_{max}$, sur $[t_{1},t_{2}]$ elle est nulle, sur $[t_{2},t_{f}]$ elle vaut
$-a_{max}$ (profil en créneaux, discontinu en $t_{1}$ et $t_{2}$). En intégrant, la position est :

$\left\{\right\}\left\{\frac{1}{2}a_{max} t^{2}$ sur $[0,t_{1}],$

$x(t) = \right\}x(t_{1}) + V_{max} (t - t_{1})$ sur $[t_{1},t_{2}],$
$\left\{d - \frac{1}{2}a_{max} (t_{f} - t)^{2}$ sur $[t_{2},t_{f}].$

C'est une parabole croissante à concavité vers le haut, puis un segment de droite de pente $V_{max}$
(raccordement tangentiel en $t_{1}$), puis une parabole à concavité vers le bas, de tangente horizontale
en $t_{f}$. La position est continue et de dérivée continue; l'accélération présente trois discontinuités
(figure 2). $\square$

$x\ddot$ (m $\cdot s^{-2}$)

$20$

$0$

$-20$
$0 t_{1} t_{2} t_{f}$

$x\dot$ (m $\cdot s^{-1}$)

$1$

$0.5$

$0$
$0 t_{1} t_{2} t_{f}$

$x$ (m)

$d$

$d/2$

$0$
$0 t_{1} t_{2} t_{f}$

$t$ (s)

**Figure 2** – Profils d'accélération, de vitesse (donnée de l'énoncé) et de position de l'induit X. Les
valeurs portées sur les axes sont celles de la Q3 ( $t_{1} = 0,05$ s, $t_{2} = 0,52$ s, $t_{f} = 0,57$ s, $d = 0,52$ m).

**Commentaire du correcteur.** Deux fautes classiques sur ce grand classique. La première est de
dessiner la position comme une courbe en « S » dont la partie centrale est courbe : elle est rectiligne, puisque la vitesse y est constante; c'est d'ailleurs tout l'intérêt de la loi (vitesse constante $\Rightarrow$
gravure homogène). La seconde est d'oublier que les raccordements sont tangents : une parabole qui
rejoindrait la droite avec un point anguleux signifierait une vitesse discontinue, donc une accélération
infinie. Enfin, un tracé sans axes nommés ni valeurs repères ne vaut rien : ici $t_{1}$, $t_{2}$, $t_{f}$ et $d$ suffisent,
les valeurs numériques venant à la question suivante.

**Question 3**

**Stratégie.** Le temps de cycle se lit sur l'aire sous la courbe de vitesse : la distance $d$ est l'aire du
trapèze. On l'exprime avec $t_{1} = V_{max}/a_{max}$, ce qui donne $t_{f}$ en une ligne. Le nombre $N$ de lignes
n'est pas donné dans le texte : il se lit sur la figure 5, qui indique un pas de transfert de 1 mm en $Y$
sur une zone utile de 50 cm.

**Rédaction.** Temps de cycle. La phase d'accélération dure $t_{1} = V_{max}/a_{max}$ et couvre
$V_{max}^{2}/(2a_{max})$; la phase de décélération est symétrique et couvre la même distance. L'aire
du trapèze de vitesse vaut donc

$2 2$
$d = \frac{V_{max}}{2a_{max}} +V_{max} (t_{2} - t_{1})+ \frac{V_{max}}{2a_{max}} ,$ avec $t_{f} = t_{2} + t_{1}.$

$\{ p_{a}\}_{l}\{_{ier} \}$
$a_{c}\{_{cél}\}_{ér}\{_{at}\}_{ion} d_{é}\{_{cél}\}_{ér}\{_{at}\}_{ion}$

En éliminant $t_{2}$ il vient
$t_{f} = \frac{d}{V_{max}} + \frac{V_{max}}{a_{max}}$

Cette expression suppose que le palier existe, c'est-à-dire $d \geqslant V_{max}^{2}/a_{max}$ ; ici $V_{max}^{2}/a_{m} 20 =$
$\frac{a_{x} = 1/}{d/a_{max}}$
$0,05$ m $\leqslant 0,52$ m : l'hypothèse est vérifiée (sinon le profil serait triangulaire et $t_{f} = 2\surd$ ).

Application numérique : $t_{f} = \frac{0,52}{1} + \frac{1}{20} = 0,52+0,05 = 0,57$ s (avec $t_{1} = 0,05$ s et $t_{2} = 0,52$ s).

Durée d'un cycle de plaque. Il y a $N$ lignes horizontales et $N$ lignes verticales, chacune parcourue
en $t_{f}$, les transferts étant négligés :
$T = 2N t_{f}$

La figure 5 donne le pas de transfert : « 4-5 : déplacement 1 mm » sur une zone utile de 50 cm de
côté, soit

$N = \frac{500 mm}{1 mm} = 500$ lignes par direction$, T = 2 \times 500 \times 0,57 = 570$ s $= 9$ min $30$ s $.$

Conclusion. L'exigence 1.1.2 fixe la plaque à $50 \times 50$ c $m^{2}$ au maximum : c'est exactement le
cas traité, donc le cas le plus défavorable. L'exigence 1.1.1 impose un temps de gravure inférieur
à 10 min $= 600$ s. Comme $570$ s $< 600$ s, **les deux exigences sont satisfaites**, mais avec une
marge de $30$ s seulement, soit $5\%$ : toute dégradation de $V_{max}$ ou toute prise en compte des temps
de transfert (négligés ici) consommerait cette marge. $\square$

**Remarque.** La figure 5 place les zones d'accélération et de décélération dans les bandes de 10 mm
qui bordent la zone utile. Or, avec $V_{max} = 1$ m $\cdot s^{-1}$ et $a_{max} = 20$ m $\cdot s^{-2}$, l'accélération consomme
$V_{max}^{2}/(2a_{max}) = 25$ mm, soit plus que la bande disponible : la vitesse nominale n'est atteinte
qu'environ 15 mm à l'intérieur de la zone utile. Cette incohérence de l'énoncé ne change rien au
calcul de $t_{f}$ (qui ne dépend que de $d$, $V_{max}$ et $a_{max}$), mais elle mérite d'être signalée : soit la course
$d$ doit être portée à $50 + 2 \times 25 = 55$ cm, soit la qualité de gravure est dégradée sur les 15 premiers
millimètres de chaque ligne.

**Commentaire du correcteur.** Le résultat $t_{f} = d/V_{max} + V_{max}/a_{max}$ est un résultat d'atelier à
connaître : le temps d'un trapèze, c'est le temps à vitesse constante plus le temps de montée. Trois
écueils. Le premier est d'oublier de vérifier l'existence du palier — c'est le cas dégénéré du profil
triangulaire, et il se traite en une ligne. Le deuxième est de compter $N$ lignes au lieu de $2N$ : l'énoncé
dit bien « $N$ lignes horizontales et $N$ lignes verticales ». Le troisième, le plus coûteux, est de ne pas
aller chercher $N$ sur la figure 5 : sans le pas de 1 mm, aucune application numérique n'est possible et
la conclusion sur l'exigence 1.1.1 — qui est l'objet même de la question — reste inaccessible. Enfin,
une conclusion du type « c'est bon » sans citer le seuil de 600 s ne répond pas à la demande.
## Partie 4 — Comparaison MLS / (moteur rotatif + vis-écrou) (exi-
## gences 1.2.1 et 1.2.2)

**Question 4**

**Stratégie.** La masse équivalente se lit sur l'énergie cinétique : on écrit $E_{c}$ de l'ensemble en fonction
des deux paramètres cinématiques (rotation de la vis, translation de l'écrou), puis on élimine la
rotation grâce à la loi entrée-sortie du transmetteur vis-écrou, $V = \frac{p}{2\pi} \omega$ où $p$ est le pas de la vis.

Le facteur $(2\pi/p)^{2}$ qui en résulte est tout le contenu de la question.

**Rédaction.** On note $(1)$ l'ensemble tournant (rotor du moteur + vis), de moment d'inertie $J_{1}$
aduetmouarssdee $m$ son. aLxeemdoeurvoetmateinont,deet $\left(12\right)$ pl'aernsreampbploertenàt $0$ raensstlautnioenr(oétcartoioun+d'cahxaerifiotxep,ocretlaunitdlee m $(2$ i$)$ rouirn)e,
$2$
translation; l'énergie cinétique d'un ensemble étant additive :

$E_{c}(1 + 2/0) = \frac{1}{2}J_{1} \omega^{2} + \frac{1}{2}m_{2} V^{2}.$

La loi entrée-sortie de la liaison hélicoïdale (vis-écrou de pas $p$, une rotation d'un tour avance l'écrou
de $p$) s'écrit $V = \frac{p}{2\pi}\omega$, soit $\omega = \frac{2\pi}{p}V$ (avec $p /= 0$). D'où

$E_{c}(1 + 2/0) = \frac{1}{2} \Bigl[m_{2} + J_{1} \bigl(\frac{2\pi}{p}\bigr)^{2}\Bigr]V^{2}$ c'est-à-dire $m_{eq1} = m_{2} + J_{1} \bigl(\frac{2\pi}{p}\bigr)^{2}$

L'exigence 1.2.1 fixe la masse utile en translation à $m_{2} = 6$ kg. Le second terme est l'inertie de la
partie tournante **ramenée** à la translation; il est d'autant plus grand que le pas est petit. $\square$

**Remarque** (Application numérique)**.** Les valeurs de $J_{1}$ et $p$ figurent sur le cahier de réponses, qui
n'est pas diffusé avec l'énoncé : je ne les invente pas. La conclusion de la Q5 ne les exige pas, car
elle se mène par un raisonnement de seuil (ci-dessous). À titre d'ordre de grandeur seulement :
pour une vis à billes de $16$ mm de diamètre et $1$ m de long ( $J \approx 5 \cdot 10^{-5}$ kg $\cdot m^{2}$) entraînée par un
servomoteur de rotor $J \approx 1 \cdot 10^{-4}$ kg $\cdot m^{2}$, avec un pas $p = 10$ mm, on obtient $(2\pi/p)^{2} \approx 4 \cdot 10^{5} m^{-2}$
et $m_{eq1} \approx 6 + 60 \approx 66$ kg.

**Commentaire du correcteur.** La question est courte mais deux erreurs y sont fréquentes. La
première est d'écrire $\omega = pV$ ou $V = p\omega$ sans le $2\pi$ : le pas est une avance **par tour**, donc par $2\pi$
radians; une vérification d'homogénéité ( $[p] =$ m, $[\omega] =$ rad $\cdot s^{-1}$) tranche immédiatement. La seconde
est d'oublier le carré : la masse équivalente fait intervenir le rapport de transmission **au carré**, parce
qu'elle sort d'une énergie et non d'un effort. Enfin, on n'oublie pas d'exclure $p = 0$ avant de diviser.

**Question 5**

**Stratégie.** Dans un MLS il n'y a aucune pièce en rotation (Annexe 2) : toute la masse en mouvement est en translation, et l'énergie cinétique se réduit à un seul terme. La comparaison avec la Q4
se fait alors sans aucune donnée nouvelle.

**Rédaction.** L'ensemble $(1 + 2)$ = induit X + miroir de découpe est en translation rectiligne de
vitesse $V = x\dot$ par rapport à $0$ : tous ses points ont la même vitesse, donc

$E_{c}(1 + 2/0) = \frac{1}{2}(m_{1} + m_{2})V^{2} =\Rightarrow m_{eq2} = m_{1} + m_{2} = 4 + 6 = 10$ kg

**Conclusion.** Le miroir à déplacer pèse $m_{2} = 6$ kg (exigence 1.2.1). Avec le MLS, la masse effectivement
mise en mouvement est $10$ kg : la motorisation n'ajoute que $4$ kg, soit $+67\%$. Avec la solution rotative,
la masse équivalente vaut $m_{eq1} = 6 + J_{1}(2\pi/p)^{2}$ : pour qu'elle reste inférieure à $10$ kg, il faudrait

$J_{1} \leqslant 4\Bigl(\frac{p}{2\pi}\Bigr)^{2} = 4 \times \bigl(\frac{10 \cdot 10^{-3}}{6,28}\bigr)^{2} \approx 1,0 \cdot 10^{-5}$ kg $\cdot m^{2} ($ pour $p = 10$ mm$),$

c'est-à-dire une vis et un rotor d'inertie inférieure d'un ordre de grandeur à ce que l'on sait fabriquer
pour une course de 50 cm. La solution rotative alourdit donc fortement l'inertie vue par le moteur;
à effort moteur donné, l'accélération $a = F/m_{eq}$ chute dans le même rapport, ce qui compromet
directement l'exigence 1.2.2 ( $a_{max} = 20$ m $\cdot s^{-2}$). S'y ajoutent, en faveur du MLS : l'absence de jeu et
d'usure d'une transmission (précision de positionnement, exigence 1.2.5), l'absence de vitesse critique

de vis (les vibrations mentionnées par l'énoncé) et une raideur d'entraînement directe. **Le MLS est**
**la solution pertinente vis-à-vis des exigences 1.2.1 et 1.2.2.** $\square$

**(b) MLS**
**(a) moteur rotatif + vis-écrou** $V$
miroir $m^{2}$ induit $m_{1}$ + miroir $m_{2}$

M
écrou inducteur (aimants, lié au carter)
$V$
$\omega$, $J_{1}$
$m_{eq1} = m_{2} + J_{1} \Bigl(\frac{2\pi}{p}\Bigr)^{2} m_{eq2} = m_{1} + m_{2} = 10$ kg

**Figure 3** – Les deux architectures comparées. En (a) l'inertie de la partie tournante est ramenée à
la translation avec le facteur $(2\pi/p)^{2}$, très grand; en (b) il n'y a aucune pièce en rotation, la masse
en mouvement est la masse réelle, et l'induit ne touche pas l'inducteur (entrefer).

**Commentaire du correcteur.** La conclusion attendue n'est pas « le MLS est plus moderne »
mais un argument chiffré rattaché à une exigence : à force motrice bornée ( $F_{m-max} = 1000$ N, Annexe 3), l'accélération maximale accessible vaut $F_{m-max}/m_{eq}$ ; diviser $m_{eq}$ par un facteur $k$ multiplie
l'accélération par $k$. Le piège symétrique consiste à oublier que l'induit du MLS se déplace lui aussi :
$m_{eq2}$ vaut $10$ kg et non $6$ kg — c'est d'ailleurs la valeur $M_{eq} = 10$ kg qui sera réutilisée dans le
schéma-blocs de la partie 7, cohérence qu'il vaut mieux vérifier au passage.
## Partie 5 — Dimensionnement du MLS (exigence 1.2.2)

**Question 6**

**Stratégie.** Le bilan se fait sur l'ensemble $E = \{1,2\}$ isolé. Trois actions extérieures agissent sur
O $E$ n(pcaeslcaunlteeucrh,agquuiedapgueiss $0$ an $\rightarrow$ ce $1$ c,ommmoteeuler)ceotmuondeulasenutle(plrioaidsuoint)edstuintotrésreieuurred'(alc'etinocnasptraermleenttor $1$ s–e $2$ u)r.

cinématique correspondant, en exploitant deux faits : le mouvement est une translation de direction
$X\vec$ , et toutes les liaisons sont parfaites.

**Rédaction.** Le mouvement de $1$ (et donc de $2$, encastré sur $1$) par rapport à $0$ est une translation
rectiligne : $\Omega\vec (1/0) = \vec0$ et tout point $P$ de $E$ a la vitesse $V\vec (P \in E/0) = x\dot X\vec$ .

Puissances extérieures (dans le $\Bigl($ mouveme $\Bigr)$ nt de $E\Bigl($ par rapp $\Bigr)$ ort au repère galiléen $R$) :
— **Pesanteur** : $\mathcal{P}($ pes $\rightarrow E/R) = -m_{1}gZ\vec \cdot x\dot X\vec + -m_{2}gZ\vec \cdot x\dot X\vec = 0$, car $Z\vec \cdot X\vec = 0$. La pesanteur

ne travaille pas : le mouvement est horizontal.
— d **G** a **u** n **i** s **d** l **a** e **g** m **e** o $0$ u $\rightarrow$ vem $1$ e:nltarleilaaitsiofndgeli $1$ ssipèarre reastpppoarrtfaàite $0$, edsotnncupllaer:d $\mathcal{P}$ éfi $($ n $0$ it $\rightarrow$ ion $1)$ la $=$ pu $\{$ i $T$ ssanc $\}$ e $\otimes$ qu $\{$' $V$ ell $($ e $1/$ d $0$ is$)$ s $\}$ ip $=$ e
$R\vec_{0\rightarrow1} \cdot x\dot X\vec + M\vec_{M,0\rightarrow1} \cdot\vec0 = X_{0}\vec_{1} x\dot =\vec0$. $\vec \vec 0^{\rightarrow1}$

— **Moteur** : $\mathcal{P}($ mot $\rightarrow E/R) = F_{m} \cdot V (G_{1} \in 1/R) + 0 \cdot \Omega(1/R) = F_{m} x\dot$.

(L'action du moteur est bien extérieure à $E$ : l'inducteur est lié au carter $0$.)
Puissance intérieure : elle se réduit à celle de la liaison encastrement entre $1$ et $2$. Le mouvement
reeffloarttifs dinet $2$ érpieaurrsraàppchoartquàe $1$ soeslitdneuilnd( $\{$ é $V$ fo $($ r $2$ m$/$ a $1$ b$)\}$ le $=$ ne $\{0$ d $\}$ é)v,edloopnpce $\mathcal{P}$ n $t^{in}p^{t}($ a $E$ r $)$ ai $=$ lle $\{$ u $Tr^{2}s^{\rightarrow}a^{1}$ u $\}$ cu $\otimes$ n $\{$ e $V$ p $($ u $2$ i$/$ ss $1$ a$)$ n $\}$ c $=$ e.) $0$. (Les

$\mathcal{P}_{ext}(\bar{E} \rightarrow E/R) = F_{m} x\dot$ et $\mathcal{P}_{int}(E) = 0$

$\square$

**Commentaire du correcteur.** Le mot « bilan » appelle une liste exhaustive : il faut citer les trois
actions extérieures, y compris celles de puissance nulle, en disant **pourquoi** elles sont nulles. Deux
justifications doivent être écrites explicitement : « la pesanteur ne travaille pas car le déplacement
est orthogonal à $Z\vec$ » et « la liaison est parfaite donc sa puissance est nulle » — cette dernière n'est
pas une évidence, c'est la définition même d'une liaison parfaite, et c'est elle qui donnera $X_{01} = 0$
à la Q9. Enfin, la puissance intérieure d'un ensemble de solides ne se confond pas avec la puissance
des actions extérieures : ici elle est nulle parce que le mouvement relatif est nul, pas parce que la
liaison est parfaite.

**Question 7**

**Stratégie.** Le théorème de l'énergie cinétique (dit ici « théorème de l'énergie puissance ») transforme le bilan précédent en équation différentielle du mouvement. Il faut d'abord écrire $E_{c}$ — déjà
obtenue à la Q5 — puis dériver, puis simplifier par $x\dot$ en traitant à part le cas $x\dot = 0$.

**Rédaction. Énoncé du théorème.** Pour un ensemble matériel $E$ de masse conservative, en mouvement par rapport à un référentiel galiléen $R$ :

$\frac{dE_{c}(E/R)}{dt} = \mathcal{P}_{ext}(\bar{E} \rightarrow E/R) + \mathcal{P}_{int}(E).$

Ici $R(O,X\vec ,Y\vec ,Z\vec)$ est supposé galiléen (Annexe 3) et l'ensemble $E = \{1,2\}$ est de masse constante :
le théorème s'applique.
D'après la Q5, $E_{c}(1 + 2/R) = \frac{1}{2}(m_{1} + m_{2})x\dot^{2}$, donc $\frac{dE_{c}}{dt} = (m_{1} + m_{2})x\dot x\ddot$. D'après la Q6, le

second membre vaut $F_{m}x\dot$. Ainsi
$(m_{1} + m_{2})x\dot x\ddot = F_{m} x\dot.$

Pour tout instant où $x\dot /= 0$ on simplifie :

$F_{m} = (m_{1} + m_{2})x\ddot = m_{eq2} x\ddot$

Aux instants isolés où $x\dot = 0$ (départ et arrêt), la relation s'étend par continuité de $t \mapsto x\ddot$ à droite
et à gauche de ces instants; on peut aussi l'obtenir sans restriction par le principe fondamental de
la dynamique projeté sur $X\vec$ , ce que fera la Q10. $\square$

**Commentaire du correcteur.** Trois points de rigueur, dont un est réellement sanctionné : la
division par $x\dot$. Simplifier une égalité par une quantité qui s'annule précisément aux instants intéressants (le départ!) sans le dire est une faute de raisonnement; deux lignes suffisent à la lever. Les
deux autres points : l'énoncé du théorème doit mentionner le caractère galiléen du référentiel et la
présence du terme de puissance **intérieure** (souvent oublié, ici nul mais il faut le dire); et l'expression de $E_{c}$ doit être justifiée par le caractère de translation du mouvement, sinon il faudrait faire
apparaître les matrices d'inertie données en Annexe 3 — qui, remarquons-le, n'interviennent nulle
part dans cette partie, justement parce qu'aucune rotation n'a lieu.

**Question 8**

l **S**'e **t** s **r** t **a**, **t** c **é**' **g** e **i** s **e** t-**.** à-dLiraefoprecnedmanottrliecse peshtaspersopàor $\pm$ ti $a$ onne,lleetànlu'allcecépléernadtaionnt :leelplealeiestr.dLoanccmomaxpiamraailseonlàsoeùfa $\vert x\ddot$ it $\vert$
$max$
ensuite avec la valeur constructeur de l'Annexe 3.

**Rédaction.** D'après la Q7, $F_{m} = m_{eq2}x\ddot$ avec $m_{eq2} = 10$ kg. Le profil de la Q2 donne trois phases :
—— é $tt$ t $\in\in$ an $\left[$ t $0t,_{1}$ s $t,u^{1}t$ p$]_{2}$ p$]=$ o $=$ s $[0$ é $[$ e $0;$ s$,00$ p $5,$ a $0$ r$;5$ fa$]0$ ist$,5$ e( $2$ sa,$]$ cacsué(lcéuursnaitnieaoffgnoe)rtà: n $x\ddot$ v'ie $=$ tsets $+$ sne $aé^{m}$ cc $e^{a}$ o $s^{x}$ nssa $=$ tiar $+$ ent $2$ pe $0$ o)um:r $x\cdot\ddot$ m $s^{-}=a^{2}$ i,n $0$ dt,eondniocrn $F$ lc $a^{m}Fv_{m}$ i $=$ te $+=$ ss $2$ e $00$; $0$—Nl;es liaisons

— $t \in [t_{2},t_{f}] = [0,52 ; 0,57]$ s (décélération) : $x\ddot = -20$ m $\cdot s^{-2}$, donc $F_{m} = -200$ N (le moteur
freine).
La phase dimensionnante est donc l'accélération (ou, au signe près, la décélération) :

$\frac{\vert F_{m}\vert_{max} = m_{eq2} a_{max} = 10 \times 20 = 200 N}{on constructeur annonce F = 1000 N.}$

Conclusion. La documentati $m_{-max}$ Comme $200$ N $< 1000$ N, **le**
**moteur est capable de produire l'effort requis**, avec un facteur 5 de marge. Cette marge n'est
pas superflue : le modèle néglige les frottements de guidage (réintroduits en partie 7 sous la forme
$\mu = 1$ N $\cdot$ s $\cdot m^{-1}$, soit $1$ N seulement à $1$ m $\cdot s^{-1}$) et surtout les surcourses éventuelles. L'exigence 1.2.2
est satisfaite. $\square$

**Commentaire du correcteur.** La question demande de justifier la phase retenue : écrire directement $F = ma = 200$ N sans dire que c'est la phase d'accélération, ni pourquoi $F_{m}$ est nul sur le
palier, laisse la moitié de la réponse de côté. Le piège inverse consiste à ajouter un terme de pesanteur : le mouvement étant horizontal et la liaison parfaite, le poids n'intervient pas dans l'équation
de mouvement selon $X\vec$ (il interviendra en revanche dans le guidage, Q10). Enfin, la conclusion doit
citer la valeur constructeur : « $200$ N $< 1000$ N » est la réponse, « c'est suffisant » ne l'est pas.

**Question 9**

**Stratégie.** Une liaison glissière parfaite de direction $X\vec$ laisse un seul degré de liberté (la translation selon $X\vec$ ). La forme de son torseur d'action transmissible s'obtient par la règle de dualité : la
composante d'effort duale du degré de liberté est nulle, puisque la puissance dissipée est nulle quel
que soit le mouvement relatif autorisé.

**Rédaction.** $\bigl\{$ La $\vec0$ lia $\bigr\}$ ison glissière de direction $X\vec$ entre $0$ et $1$ autorise le seul mouvement relatif

$\{V (1/0)\} = \vec$ . La liaison est parfaite, donc sa puissance est nulle pour tout mouvement
$x\dot X M$
relatif compatible :
$\mathcal{P} = \{T_{0\rightarrow1}\} \otimes \{V (1/0)\} = R\vec_{0\rightarrow1} \cdot x\dot X\vec + M\vec_{M,0\rightarrow1} \cdot\vec0 = X_{01} x\dot = 0 \forall x\dot =\Rightarrow X_{01} = 0.$

D'où la forme du torseur, écrite au point $M$ (et, la glissière n'imposant aucune particularité de
moment, cette forme est la même en tout point) :

$\{T_{0\rightarrow1}\} = \Bigl\{ R\vec\vec_{0\rightarrow1} = Y_{01} Y\vec +\vec Z_{01} Z\vec \vec \vec \Bigr\}$

$M_{M,0\rightarrow1} = L_{01} X + M_{01} Y + N_{01} Z M$

soit cinq inconnues statiques, en accord avec les cinq limites données par le constructeur en Annexe 3
( $\vert Y_{01}\vert$, $\vert Z_{01}\vert$, $\vert L_{01}\vert$, $\vert M_{01}\vert$, $\vert N_{01}\vert$). $\square$

**Commentaire du correcteur.** La règle « une glissière transmet tout sauf l'effort selon son axe
» se retient, mais elle se démontre en deux lignes par la nullité de la puissance — et c'est cette
démonstration qui distingue une copie qui sait d'une copie qui récite. Deux erreurs à éviter : annuler
$L_{01}$ (le moment autour de $X\vec$ est bien transmis : une glissière n'est pas un pivot glissant) et annuler
$M_{01}$ ou $N_{01}$ sous prétexte que le mouvement est selon $X\vec$ . La correspondance avec le tableau de
l'Annexe 3 est un excellent moyen de contrôle : le constructeur borne exactement les cinq composantes
non nulles.

**Question 10**

**Stratégie.** Cinq inconnues de liaison plus $F_{m}$ : il faut les six équations du principe fondamental de
la dynamique appliqué à l'ensemble $(1 + 2)$ isolé. Le torseur dynamique se calcule très simplement
ici, car le mouvement est une translation : le moment dynamique au centre d'inertie $G$ de l'ensemble
est nul, et on le transporte en $M$ par la formule de changement de point des torseurs. Le point
délicat est le calcul de $-M-\rightarrow G$, donc des bras de levier selon $Y\vec$ et $Z\vec$.

**R** (g **é** u **d** id **a** a **c** g **t** e **i**) **o**, **n** $\{$**.** $T$ Isolemen $\}$.t : ensemble $E = \{1,2\}$. Bilan des actions extérieures : pesanteur, $\{T_{0\rightarrow1}\}$
Centre d' $i^{M}$ n $e^{o}r^{te}t^{u}$ i $e^{r}.^{\rightarrow}A^{1}$ vec $-M--G\rightarrow_{1} = -lY\vec$ et $-G-_{1}-G\rightarrow_{2} = aZ\vec - bY\vec$ , on a $-M--G\rightarrow_{2} = -(l + b)Y\vec + aZ\vec$, donc

$--\rightarrow ---\rightarrow ---\rightarrow \bigl[ \bigr]\vec \vec$
$MG = \frac{m_{1}MG_{1} + m_{2}MG_{2}}{m_{1} + m_{2}} = \frac{- m_{1}l + m_{2}(l + b) Y + m_{2}aZ}{m_{1} + m_{2}}.$

Numériquement : $m_{1}l + m_{2}(l + b) = 4 \times 0,1 + 6 \times 0,2 = 1,6$ kg $\cdot$ m et $m_{2}a = 6 \times 0,07 = 0,42$ kg $\cdot$ m,
d'où $-M-\rightarrow G = -0,16Y\vec + 0,042Z\vec$ (en m).

Torseur dynamique. L'ensemble est en translation : $\Omega\vec (E/ ) = \vec0$ et tous les points ont la même
$\Bigl($ vitesse. $-$ L$-$ e $\rightarrow$ m $\Bigr)$ oment cinétique en $G$ vaut alors $\vec{\sigma}(G,E/R) = \sum_{i}\frac{R}{I}(G_{i},i)\Omega\vec (i/R)+\sum_{i} m_{i} -G-G\rightarrow_{i}\wedge V\vec (G_{i}) =$

$\sum_{i} m_{i}GG_{i} \wedge x\dot X\vec = \vec0$ par définition de $G$; donc $\vec\delta(G,E/R) = \frac{d\vec\sigma(G,E/R)}{dt} = \vec0$. La résultante

dynamique vaut $(m_{1} +m_{2})\vec{a}(G,E/R) = (m_{1} +m_{2})x\ddot X\vec$ . Le torseur dynamique étant un torseur, son
moment se transporte :
$\vec\delta(M,E/R) = \vec\delta(G,E/R) + -M-\rightarrow G \wedge (m_{1} + m_{2})x\ddot X\vec = (m_{1} + m_{2})x\ddot -M-\rightarrow G \wedge X\vec .$

Avec $Y\vec \wedge X\vec = -Z\vec$ et $Z\vec \wedge X\vec = Y\vec$ :

$\vec\delta(M,E/R) = x\ddot\Bigl[m_{2}aY\vec + \bigl(m_{1}l + m_{2}(l + b)\bigr)Z\vec\Bigr].$

Moments des actions extérieures en $M$.
$M\vec_{M}($ pes$) = -M---\rightarrow-G\rightarrow\wedge \bigl( - (m_{1} + m_{2})gZ\vec\bigr) = \bigl(m_{1}l + m_{2}(l + b)\bigr)g X\vec (Y\vec \wedge Z\vec = X\vec ),$

$M\vec_{M}($ mot$) = MG_{1} \wedge F_{m}X\vec = (-lY\vec ) \wedge F_{m}X\vec = l F_{m} Z\vec,$

$M\vec_{M}(0 \rightarrow 1) = L_{01}X\vec + M_{01}Y\vec + N_{01}Z\vec.$

écritPraiuncpiopienfto $M$ nda:mental de la dynamique appliqué à $E$ dans $R$ galiléen, $\{\mathcal{D}(E/R)\} = \{T(\bar{E} \rightarrow E)\}$,

$\left\{\right\}X\vec\vec : F_{m} = (m_{1} + m_{2})x\ddot$

résultante : $\right\}Y : Y_{01} = 0$
$\left\{Z\vec : Z_{01} - (m_{1} + m_{2})g = 0$

$\left\{\right\}X\vec\vec : L_{01} + \bigl(m_{1}l + m_{2}(l + b)\bigr)g = 0$

moment en $M : \right\}Y\vec : M_{01} = m_{2} ax\ddot\bigl( \bigr)$
$\left\{Z : N_{01} + l F_{m} = m_{1}l + m_{2}(l + b) x\ddot$

La première équation redonne la loi de mouvement de la Q7 (contrôle de cohérence). En y substituant
$F_{m} = (m_{1} + m_{2})x\ddot$ dans la dernière, les termes en $l$ se simplifient :

$N_{01} = \Bigl[m_{1}l + m_{2}(l + b) - l(m_{1} + m_{2})\Bigr]x\ddot = m_{2} bx\ddot.$

D'où les cinq inconnues :

$Y_{01} = 0, Z_{01} = (m_{1} + m_{2})g, L_{01} = -\bigl(m_{1}l + m_{2}(l + b)\bigr)g,$

$M_{01} = m_{2} ax\ddot, N_{01} = m_{2} bx\ddot.$

$\square$

**Remarque.** La structure du résultat est parlante : $Z_{01}$ et $L_{01}$ sont statiques (ils équilibrent le poids
et son moment de basculement), tandis que $M_{01}$ et $N_{01}$ sont dynamiques et ne font intervenir que
le miroir $(2)$ — via ses deux excentrations $a$ et $b$ par rapport à la ligne d'action du moteur. C'est le
porte-à-faux du miroir qui charge le guidage lors des accélérations.

$(2)$
$l = 100$ mm
$\vec G^{2} Z_{01}Z\vec$
$a = 70$ mm $-m^{2}gZ F\vec_{m}$ (selon $+X\vec$ , sortant) $M$ a $\{$ u $T_{0}p_{\rightarrow}o_{1}$ i $\}$ ntré $M$ duit

$(1)$
$G1 Z\vec$
$-m_{1}gZ\vec$
rail X lié à $0 Y\vec$
$b = 100$ mm (glissière d'axe $X\vec$ )

**Figure 4** – Isolement de l'ensemble $(1 + 2)$, vu dans le plan $(Y\vec ,Z\vec)$ (l'axe $X\vec$ sort de la feuille).
Les bras de levier $l$, $b$ et $a$ sont ceux qui produisent respectivement $N_{01}$, $M_{01}$ et le moment de
basculement $L_{01}$.

**Commentaire du correcteur.** C'est la question la plus longue du sujet et celle où l'on perd
le plus de points, pour trois raisons. Un : le moment dynamique. Écrire $\vec\delta(M) = \vec0$ sous prétexte
que le solide ne tourne pas est faux — c'est $\vec\delta(G)$ qui est nul; en tout autre point il faut ajouter
$-M$ Il$-$ s $\rightarrow G$ do $\wedge$ iv $m$ en $\vec{a}$ t $(G$ êt$)$ r,eetpocs'éesstepnrétcoiusétemselnetttcreest,earmveec qlauibcahsaergdeirelectgeuridaapgpee.léDee(u $X\vec$ x $\wedge$: l $Y$ e $\vec$ s p $=$ ro $Z\vec$ d,ui $Y\vec$ ts $\wedge$ ve $Z\vec$ cto $=$ rie $X\vec$ ls.,

$Z\vec \wedge X\vec = Y\vec$ ); les erreurs de signe s'y logent, et un résultat de signe faux sur $L_{01}$ change la conclusion
de la Q11. Trois : la démarche, explicitement demandée. Il faut annoncer l'isolement, le bilan des
actions extérieures, le référentiel galiléen, le choix du point de réduction ( $M$, imposé par le tableau
du constructeur) et le décompte inconnues/équations : six inconnues ( $F_{m},Y_{01},Z_{01},L_{01},M_{01},N_{01}$)
pour six équations scalaires — le problème est soluble sans hypothèse supplémentaire.

**Question 11**

**Stratégie.** Deux des cinq composantes dépendent de $x\ddot$, les autres non : la phase la plus contraigunnaenatuexeslitmdiotenscdceelll'eAonùne $\vert$ x $x\ddot$ e $\vert$ e3s.t maximal. On évalue les cinq composantes et on les compare une à

**Rédaction.** $Y_{01}$, $Z_{01}$ et $L_{01}$ ne dépendent pas du temps; $M_{01}$ et $N_{01}$ sont proportionnels à $x\ddot$. Le
c(Aaavcseccléel $g$ épr $=$ aluti $9$ so$,$ n $8$ c $1$)onemttr $\cdot$ as $t_{-}$ ig $\in_{2}$ na: $[0$ n$,$ t $52$ es$;$ t $0$ d$,$ o $5$ n $7]$ cs $\vert x\ddot$ ( $\vert$ dé $=$ cél $aé^{m}$ r $a^{a}t^{x}$ io $=$ n) $2$— $0$ mle $\cdot$ s $s^{-}d^{2}$ e,uxc'edsot-nàn-ednirtelelessmpêhmaseessv $t$ al $\in$ eur $[0$ s a$;$ b $0$ so$,0$ lu $5$ e$]$ ss.

Composante Expression Valeur Limite constructeur
$LYZ_{01}^{01 01} -\bigl(m(_{1}ml +^{1}+m0m_{2}(l^{2})+g b)\bigr)g -1,160\times\times99,8,8101=$ N $=-9185,1,7$ NN $\cdot$ m $\vert L\vert\vert ZY_{01}^{0 0}\vert^{1 1}\vert\vert<<<2101$ kNkNN $\cdot$ m $\checkmark\checkmark\checkmark$

$MN_{01} mm_{2}abaa_{max} 00,4,62\times\times2200==182,4$ NN $\cdot$ m $\cdot$ m $\vert\vert MN_{01}\vert\vert << 8800$ NN $\cdot\cdot$ mm $\checkmark\checkmark$

$01 2 max 01$

Conclusion. **Toutes les composantes restent sous les limites du constructeur : le guidage**
**intégré au moteur supporte les efforts du cycle, et l'exigence 1.2.2 est validée du point**
**de vue du guidage.** Le dimensionnement n'est cependant pas uniformément confortable : les efforts
( $98$ N pour $1000$ N admissibles) et les moments dynamiques ( $8,4$ et $12$ N $\cdot$ m pour $80$ N $\cdot$ m) sont très
ecmneamcdheoiçnmàe,eànmtla'eaissrtrlêestt.maCtoi'mqeuseetndt:odinlecvbileuanistcquudlieumpsieleonuttlep $\vert$ l $L$ a $o^{0}$ r $d^{1}$ t $\vert$ ue- $=$ ràé-e $1$ fad $5$ u$,$ e $7$ xvNdieu $\cdot$ mamnonicroocnuicrpéseeo( $7$ u $19$ s $0\%0$ so $0$ nd $0$ e $0$ plrkaompli)rmeeitptelouiddiesq,u $2$ e' $0$ itlNfial $\cdot$ umedx.risaOtietr

réduire — en rapprochant le centre d'inertie du miroir de l'axe du rail — avant toute augmentation
de $a_{max}$. $\square$

**Commentaire du correcteur.** Deux pièges. Le premier est de conclure « tout est largement
vérifié » sans regarder les rapports composante par composante : la composante critique n'est pas
celle qui dépend de l'accélération, contrairement à ce que la question suggère. Le second est de se
tromper de phase : le palier ( $x\ddot = 0$) annule $M_{01}$ et $N_{01}$ mais laisse $L_{01}$ inchangé — il n'est donc pas
« la phase la moins contraignante » pour toutes les composantes. Enfin, une valeur numérique de
moment sans unité, ou un $g$ pris à $10$ sans le dire, coûtent inutilement : ici $g = 9,81$ donne $15,7$ N $\cdot$ m,
$g = 10$ donnerait $16,0$ N $\cdot$ m, et la conclusion est la même — encore faut-il l'écrire.
## Partie 6 — Étude du synchronisme du MLS (exigence 1.2.3)

**Question 12**

**Stratégie.** Il s'agit d'une mise en forme matricielle : on écrit les trois équations de maille, on y
injecte l'expression des flux totalisés, et on sépare ce qui est proportionnel aux courants (matrice
$[R]$), à leurs dérivées (matrice $[L]$, constante) et ce qui ne dépend que de la position de l'induit (le
vecteur $E\vec$). La seule dérivation véritable est celle de $\varphi_{mM}(x(t))$, qui se fait par la règle de dérivation
des fonctions composées et fait apparaître $x\dot$.

**Rédaction.** Pour $m \in \{A,B,C\}$ : $u_{m} = r_{m}i_{m} + \frac{d\varphi_{m}}{dt}$, avec $\varphi_{m} = \sum_{j} \Lambda_{mj}i_{j} + \varphi_{mM}$ où les

coefficients $\Lambda_{mj}$ (inductances propres $L$ et mutuelles $M_{mj}$) sont constants. Donc
$\frac{d\varphi_{m}}{dt}\sum_{j}^{mm}= \Lambda_{mj} \frac{di_{j}}{dt} + \frac{d\varphi_{mM}}{dt},$

ce qui donne, sous forme matricielle, $U\vec = [R]I\vec + [L] \frac{dI\vec}{dt} + E\vec$ avec

$[R] = \left(\left(r00^{A} r00_{B} r00 \right)\right), [L] = \left(\left(MML_{BA}^{AA} MML_{BB}^{AB} MML_{BC}^{AC}\right)\right), E\vec = \left(\left(eee_{B}^{A}\right)\right) = \left(\left(\varphi\varphi\varphi\dot\dot\dot_{BM}^{AM}\right)\right).$

$C CA CB CC C CM$

ODer $\varphi m_{A}ê_{M}$ me $(t)$ po $=$ ur $\varphi l_{V}$ es $co$ d $s$ eu $\bigl(k$ x $x$ a $($ u $t$ t$)$ r $\bigr)$ e,sf,odnécptihoanséceosmdpeo $2$ s $\pi$ ée$/3$ deet $t4$ p $\pi$ a$/$ r $3x$:; sa dérivée vaut $-\varphi_{V} kx\dot(t)sin\bigl(kx(t)\bigr)$.

$\vec \left( \bigl(sin\bigl(kx(t)\bigr) \bigr)\right)$
$E = -k \varphi_{V} \frac{dx}{dt}(t)\left(sin\bigl(kx(t) - 2\pi/3\bigr)\right)$

$sin kx(t) - 4\pi/3$

$E\vec$ est bien un vecteur de forces électromotrices induites par le mouvement : il est proportionnel à $x\dot$
et s'annule à l'arrêt. $\square$

**Commentaire du correcteur.** Le seul vrai risque est de dériver $cos(kx(t))$ en $-k sin(kx(t))$ en
oubliant le facteur $x\dot$ : l'énoncé demande d'exprimer $E\vec$ « en fonction de $dx/dt$, $x$, $k$, $\varphi_{V}$ », ce qui est
déjà un avertissement. Deux autres points : $[L]$ n'est pas diagonale (les mutuelles couplent les trois
phases) et sort de la dérivée parce que les inductances sont constantes — c'est une hypothèse de
l'énoncé qu'il faut citer, sinon un terme $\frac{d[L]}{dt}I\vec$ apparaîtrait; et $[R]$ est diagonale, chaque résistance

étant propre à son enroulement.

**Question 13**

**S** so **t** m **ra** m **té** e **g** s **i** e **e** l**.** inéOarnisecaalvceuclel'ildeepnrtoitdéu $s$ i $i$ t $n$ s $p$ c $c$ a $o$ la $s$ i $q$ re $=E\vec_{\frac{1}{2}}\cdot\bigl[Is\vec in$ e $($ n $p+$ in $q$ je$)$ c $+$ ta $s$ n $in$ t $($ l $p$ e$-$ s d $q)$ e $\bigr]$ ux: leextperremsseioenns $p$ t$-$ ri $q$ phnaesédeésp.eLnda

pas de la phase et se somme trois fois, tandis que le terme en $p + q$ constitue un système triphasé
équilibré, de somme nulle. C'est cette annulation qui rend la poussée indépendante du temps.

**Rédaction.** Notons $\theta_{j} = \theta - \frac{2j\pi}{3}$ et $\psi_{j} = kx - \frac{2j\pi}{3}$ pour $j \in \{0,1,2\}$, de sorte que $i_{j} = I_{m} cos\theta_{j}$

et $e_{j} = -k\varphi_{V} x\dot sin\psi_{j}$. Alors

$E\vec \cdot I\vec = \sum_{j=0}^{2}e_{j}i_{j} = -k\varphi_{V} x\dot I_{m} \sum_{j=0}^{2}sin\psi_{j} cos\theta_{j}.$

Avec $sinpcosq = \frac{1}{2}[sin(p + q) + sin(p - q)]$, et puisque $\psi_{j} - \theta_{j} = kx - \theta$ ne dépend pas de $j$ tandis
que $\psi_{j} + \theta_{j} = kx + \theta - \frac{4j\pi}{3}$ :

$\sum_{j=0}^{2}sin\psi_{j} cos\theta_{j} = \frac{1}{2} \sum_{j=0}^{2}sin\bigl(kx + \theta - \frac{4j\pi}{3}\bigr)+\frac{3}{2} sin(kx - \theta).$

$\{ =\}\{_{0} \}$

La première somme est nulle : c'est la partie imaginaire de $e\sum_{j=0}^{i(kx+\theta) 2} \bigl(e_{3}^{-4i\pi/3}\bigr)^{j}$, et $\omega_{0} = e^{-4i\pi/3} =$

$e$ est une racine cubique de l'unité différente de $1$, donc $\sum_{j=0}^{2} \omega_{0} = \frac{\omega_{0} - 1}{\omega_{0} - 1} = 0$. Ainsi
$2i\pi/3 j$

$E\vec \cdot I\vec = -\frac{3}{2}k\varphi_{V} I_{m} x\dot sin(kx - \theta) = \frac{3}{2}k\varphi_{V} I_{m} x\dot sin(\theta - kx).$

Le bilan de puissance de l'énoncé, $F_{m}x\dot = E\vec \cdot I\vec$, donne alors, pour $x\dot /= 0$ (le régime permanent
considéré est un régime de déplacement) :

$F = K I sin(\theta - k x)$ avec $K = \frac{3}{2} k \varphi$
$\frac{m m V}{-1 -}$

Contrôle d'homogénéité : $[k] =$ m , $[\varphi_{V} ] =$ Wb $=$ V $\cdot$ s, donc $[K] =$ V $\cdot$ s $\cdot$ m $1 =$ N $\cdot A^{-1}$ : $K$ est bien
une constante de force par ampère. $\square$

**Commentaire du correcteur.** Trois remarques. D'abord, la somme triphasée nulle doit être
justifiée, pas affirmée : la somme des trois exponentielles déphasées de $2\pi/3$ est nulle parce que ce
sont les trois racines cubiques de l'unité — une ligne de calcul suffit. Ensuite, le signe : $-sin(kx-\theta) =$
$+sin(\theta - kx)$, et c'est cette dernière forme qu'impose l'énoncé; une copie qui aboutit à $sin(kx - \theta)$
conclura à la Q14 sur un déphasage de $-\pi/2$ au lieu de $+\pi/2$. Enfin, le facteur $3/2$ est caractéristique
du triphasé : il vaut la peine d'être commenté (c'est lui qui rend la poussée indépendante du temps,
alors qu'un moteur monophasé pulserait à $2\omega$).

**Question 14**

**Stratégie.** La poussée de la Q13 dépend de $t$ par deux canaux : $\theta(t)$, imposé par l'électronique,
et $x(t)$, imposé par la mécanique. Rendre $F_{m}$ constante impose donc une relation entre les deux, et
cette relation est la définition du synchronisme.

**Rédaction.** À amplitude $I_{m}$ fixée, $F_{m} = KI_{m} sin(\theta -kx)$ est constante quel que soit l'instant $t$ et
la position $x$ si et seulement si la fonction continue $t \mapsto \theta(t) - k x(t)$ est constante :

$\theta(t) - k x(t) = \psi =$ cte et le choix optimal est $\psi = \frac{\pi}{2} =\Rightarrow F_{m} = K I_{m} ($ maximale$).$

En dérivant cette relation par rapport au temps :

$\omega(t) = \frac{d\theta}{dt} = k \frac{dx}{dt} = k V (t)$ soit $\frac{\omega(t)}{k} = V (t).$

$\omega/k$ est la vitesse de l'onde de courant créée par l'induit et $V$ celle de l'induit lui-même : **les**
**deux grandeurs qui doivent être synchrones sont la pulsation électrique** $\omega$ **des courants**
**d'alimentation et la vitesse mécanique** $V$ **de l'induit**, à travers le nombre d'onde $k$ fixé par le
pas des aimants. Autrement dit, l'onde de force magnétomotrice de l'induit et le réseau d'aimants
de l'inducteur doivent défiler à la même vitesse — d'où le nom de moteur synchrone. Pratiquement,
l'exigence 1.2.3 impose donc de mesurer en permanence la position $x$ (règle ou codeur) et d'en déduire
la phase à imposer, $\theta = kx + \pi/2$ : c'est l'autopilotage. $\square$

$\varphi_{AM} \varphi_{BM} \varphi_{CM}$

défilement à la vitesse $V = \omega/k$

$1$
$V$
$\varphi$
$/$
$M_{m} 0$
$\varphi$
$-1$

$0 \pi 2\pi 3\pi 4\pi$
$k x$ (rad)

**F** po **ig** us **u** s **r** ée **e** e **5** st–cFonlusxtainntdeusciteeutrsseuvluesmpeanrtlseisltersoyissteènmroeudleemceonutrsanetnsf $\bigl($ o $I$ nct $c$ io $o$ n $s(\theta$ de$-$ la $2j$ p $\pi$ o$/$ s $3$ it$)$ i $\bigr)$ ondédfielel'àinldaumit.êmLae

$m$
vitesse que ce réseau, c'est-à-dire si $\theta - kx$ reste constant (autopilotage).

**Commentaire du correcteur.** La réponse « il faut que $\omega = kV$ » est juste mais incomplète :
la question demande quelles grandeurs physiques doivent être synchrones, et la réponse attendue
nomme la pulsation électrique des courants et la vitesse de translation de l'induit (ou, de façon
équivalente, l'onde de courant et le réseau d'aimants). Deux erreurs de fond guettent. La première

est de croire que la condition $\theta - kx =$ cte peut être obtenue en boucle ouverte à vitesse variable :
puisque $V$ change pendant le trapèze, $\omega$ doit changer avec elle, ce qui impose une mesure de position
— c'est tout l'intérêt de la remarque. La seconde est d'oublier le choix $\psi = \pi/2$ : pour un même
courant $I_{m}$, un déphasage mal choisi réduit la poussée (et $\psi = 0$ l'annule), ce qui serait un gaspillage
direct de la capacité $F_{m-max} = 1000$ N.
## Partie 7 — Conception de l'asservissement du MLS (exigences 1.2.4
## et 1.2.5)

**Question 15**

**Stratégie.** Le schéma-blocs est une boucle de retour unitaire élémentaire : on applique la formule
de la boucle fermée, ou l'on écrit directement l'équation du sommateur. On met ensuite le résultat
sous forme canonique (gain statique, constante de temps) pour pouvoir l'interpréter.

**Rédaction.** Le schéma indique $V (p) = \frac{1}{M_{eq}p}\bigl[F_{m}(p) - \mu V (p)\bigr]$ (le retour $\mu$ modélise le frottement

visqueux mesuré). D'où $V (p)\bigl(M_{eq}p + \mu\bigr) = F_{m}(p)$ et

$H_{mec}(p) = \frac{V (p)}{F_{m}(p)} = \frac{1}{M_{eq} p + \mu} = = \frac{1}{1 + 10p}$ (en m $\cdot$ s $\cdot$ N )
$1/\mu -_{1} -_{1}$
$1 + \frac{M_{eq}}{\mu}p$

C'est un premier ordre de gain statique $1/\mu = 1$ m $\cdot s^{-1}\cdot N^{-1}$ et de constante de temps $\tau_{mec} = M_{eq}/\mu =$
$10/1 = 10$ s. $\square$

**Commentaire du correcteur.** La forme $1/(M_{eq}p + \mu)$ est correcte mais ne dit rien; la forme
canonique, elle, révèle deux nombres qu'on réutilisera : le gain statique $1/\mu$ et surtout la constante
de temps de $10$ s. Dix secondes pour un axe qu'on veut piloter à $60$ rad $\cdot s^{-1}$ : c'est cette énormité qui
justifie à la fois la boucle de vitesse et, à la Q18, la compensation de ce pôle par le zéro du correcteur
PI. Vérifier l'homogénéité du gain (des m $\cdot s^{-1}$ par newton) évite par ailleurs de confondre $H_{mec}$ avec
une fonction de transfert en position.

**Question 16**

**Stratégie.** La précision statique se lit sur la classe de la fonction de transfert en boucle ouverte.
On calcule l'écart en régime permanent par le théorème de la valeur finale et l'on constate qu'il ne
peut être nul avec un gain fini.

**Rédaction.** Avec $C_{v}(p) = K_{V}$ , la fonction de transfert en boucle ouverte de la boucle de vitesse
est
$K_{V} A/\mu$
$FTBO_{v}(p) = K_{V} \cdot A \cdot H_{mec}(p) = = \frac{50K_{V}}{1 + 10p},$
$1 + \frac{M_{eq}}{\mu}p$

de classe $0$ (aucun pôle à l'origine). Le retour étant unitaire, l'écart s'écrit $\epsilon_{V} (p) = \frac{V_{c}(p)}{1 + FTBO_{v}(p)}$.

Pour $v_{c}(t) = v_{0}u(t)$, soit $V_{c}(p) = v_{0}/p$, le théorème de la valeur finale s'applique (le système bouclé
est stable : c'est un premier ordre à pôle strictement négatif) et donne

$\epsilon_{V} (\infty) =_{p}li_{\rightarrow}m_{0}p\epsilon_{V} (p) = \frac{v_{0}}{1 + 50K_{V}} /= 0$ pour tout $K_{V}$ fini.

**L'écart statique n'est donc jamais nul** : une correction proportionnelle ne peut pas satisfaire
l'exigence de précision de la boucle de vitesse (exigence 1.2.4). On ne peut que le réduire en augmentant $K_{V}$ , sans jamais l'annuler — et l'augmenter indéfiniment est exclu, ne serait-ce qu'à cause
de la saturation en courant du variateur. $\square$

**Commentaire du correcteur.** Le raisonnement attendu tient en trois mots — classe $0$, donc
écart non nul — mais il doit être adossé au calcul et à la vérification préalable de stabilité, sans
laquelle le théorème de la valeur finale ne s'applique pas. Deux erreurs fréquentes : conclure « l'erreur
tend vers zéro quand $K_{V}$ tend vers l'infini, donc c'est bon » (l'exigence dit nulle, pas petite); et
confondre écart de position et écart de vitesse — ici la grandeur asservie est la vitesse, et l'entrée
canonique correspondante est bien l'échelon.

**Question 17**

**Stratégie.** Le correcteur PI ajoute un pôle à l'origine : la classe passe à $1$. Il reste à vérifier que
la conclusion tient, c'est-à-dire que la boucle fermée reste stable, sans quoi le théorème de la valeur
finale serait inapplicable.

**Rédaction.** Avec $C_{v}(p) = K_{v} \bigl(1 + \frac{1}{T_{v}p}\bigr) = K_{v} \frac{1 + T_{v}p}{T_{v}p}$, la boucle ouverte devient

$A/\mu$
$FTBO_{v}(p) = \frac{K_{v} (1 + T_{v}p)}{T_{v}p} \cdot ,$
$1 + \frac{M_{eq}}{\mu}p$

de classe $1$. L'écart pour un échelon de vitesse vaut alors
$\epsilon_{V} (\infty) =_{p}li_{\rightarrow}m_{0} \frac{p \cdot v_{0}/p}{1 + FTBO_{v}(p)} =_{p}li_{\rightarrow}m_{0} \frac{v_{0}}{1 + FTBO_{v}(p)} = 0,$

rocaaridrsro $\vert$ e $F$ n,n $T$ dao $B$ bnl $O$ e $c^{v}$ di $($ ne $p$ c $K)$ o $\vert n_{v}\rightarrow$ d(ietli $+$ loen $\infty$ sneerqlaluevmaénredinfité $p$ est $\rightarrow$ eaxbal $0$ ce.t)e.Lm **L** ae **e** nstt **c** aà **o** b **r** illa **r** it **e** Qé **c** 1 **t** e8 **e** n, **u** ob **r** ùo **p** ula **r** c **o** lbe **p** ofu **o** ec **r** rl **t** me **io** éfee **n** r **n** me **e** sét **l** ea **i** s **n** ceq **t** r **é** ué **g** ivs **r** èe **a** le **l** pêo **r** tu **é** rer **p** u **o** un **n** n **d** prrée **d** gml **o** a **n** ige **c** er

**à l'exigence de précision** : écart statique nul pour une consigne de vitesse en échelon. $\square$

**Commentaire du correcteur.** Il ne suffit pas d'invoquer « l'intégrateur annule l'erreur statique
» : cette phrase n'est vraie que si la boucle fermée est stable, ce qu'un intégrateur mal réglé peut
précisément détruire. Le prix à payer doit aussi être mentionné : un intégrateur ajoute $-90^{\circ}$ de
phase en basse fréquence et ralentit la réponse si $T_{v}$ est mal choisi. C'est ce qui motive la suite de
l'énoncé, où $T_{v}$ est choisi pour compenser exactement le pôle mécanique.

**Question 18**

**Stratégie.** Le schéma simplifié fourni est un intégrateur pur en boucle ouverte : la boucle fermée
est donc un premier ordre, dont on identifie gain statique et constante de temps. La bande passante
à $-3$ dB d'un premier ordre étant l'inverse de sa constante de temps, le critère de rapidité fixe
directement $K_{v}$. On commence par retrouver la simplification annoncée, ce qui légitime la valeur
$c = 5$ m $\cdot s^{-2}\cdot A^{-1}$.

**Rédaction.** Origine du schéma simplifié. En reportant l'expression canonique de $H_{mec}$ (Q15) dans
la boucle ouverte de la Q17 :
$A/\mu$
$FTBO_{v}(p) = K_{v} \frac{1 + T_{v}p}{T_{v}p} \cdot .$
$1 + \frac{M_{eq}}{\mu}p$

Le choix $T_{v} = \frac{M_{eq}}{\mu} = 10$ s compense exactement le pôle mécanique par le zéro du correcteur, et il

reste
$FTBO_{v}(p) = \frac{A}{\mu T_{v}} \cdot \frac{K_{v}}{p} = \frac{cK_{v}}{p}, c = \frac{A}{\mu T_{v}} = \frac{50}{1 \times 10} = 5$ m $\cdot s^{-2} \cdot A^{-1},$

ce qui est bien la valeur donnée par l'énoncé (contrôle de cohérence).
Boucle fermée. Avec un retour unitaire,

$\frac{cK_{v}}{p}$
$\frac{V (p)}{V_{c}(p)} = = \frac{1}{1 +} =\Rightarrow K_{X} = 1 ($ sans dimension$), \tau_{X} = \frac{1}{cK_{v}}$
$1 + \frac{cK_{v}}{p} \frac{p}{cK_{v}}$

$\sqrt{2}$
Réglage. Pour un premier ordre de constante de temps $\tau_{X}$, le gain vaut $1/$ (soit $-3$ dB) exactement
à $\omega = 1/\tau_{X}$ : la bande passante à $-3$ dB en boucle fermée est donc $\omega_{c} = 1/\tau_{X} = cK_{v}$. Le cahier des
charges impose $\omega_{c} = 60$ rad $\cdot s^{-1}$ :

$cK_{v} = 60 =\Rightarrow K_{v} = \frac{60}{5} = 12$ A $\cdot$ s $\cdot m^{-1} , \tau_{X} = \frac{1}{60} \approx 1,7 \cdot 10^{-2}$ s$.$

$\square$

**Commentaire du correcteur.** Le piège est de traiter $K_{X}$ et $\tau_{X}$ comme deux paramètres libres :
$K_{X}$ vaut exactement $1$ parce que la boucle ouverte est un intégrateur pur et le retour unitaire —
c'est ce $1$ qui donnera l'écart statique nul de la Q19 et simplifiera toute la partie suivante. Deuxième
piège : confondre la bande passante en boucle fermée avec la pulsation de coupure à $0$ dB en boucle
ouverte; ici les deux coïncident numériquement (propriété de l'intégrateur pur), mais ce sont deux
notions distinctes et il vaut mieux le dire. Enfin, les unités de $K_{v}$ (des ampères par mètre par
seconde) méritent d'être écrites : le correcteur de vitesse produit une consigne de courant.

$T_{v} = M_{eq}/\mu = 10$ s : le zéro compense le pôle

$+ \epsilon_{V} I_{c} F_{m}$
$V_{c}(p) Kv \frac{1 + T_{v}p}{T_{v}p} A \frac{1}{M_{eq}p + \mu} V (p)$

$-$

retour unitaire

**Figure 6** – Boucle de vitesse avant simplification. Le choix $T_{v} = M_{eq}/\mu$ annule le pôle mécanique
lent ( $\tau_{mec} = 10$ s) et laisse une boucle ouverte réduite à l'intégrateur $cK_{v}/p$ avec $c = A/(\mu T_{v}) =$
$5$ m $\cdot s^{-2}\cdot A^{-1}$.

**Question 19**

**Stratégie.** Il s'agit de reprendre un à un les deux critères de l'Annexe 5 pour la boucle de vitesse, avec les valeurs de la Q18, puis de vérifier que le réglage ne viole aucune limite physique de
l'actionneur (ce que le cahier des charges ne dit pas mais que le dimensionnement de la partie 5
impose).

**Rédaction.**
— **Précision** — écart statique nul pour $v_{c}(t) = v_{0}u(t)$ : la boucle fermée a pour gain statique
$K_{X} = 1$, donc $v(\infty) = v_{0}$ et $\epsilon_{V} (\infty) = 0$. **Critère satisfait** (c'est l'effet de l'intégrateur du PI,
cf. Q17).

— **Rapidité** — bande passante à $-3$ dB égale à $60$ rad $\cdot s^{-1}$ : avec $K_{v} = 12$ A $\cdot$ s $\cdot m^{-1}$, $1/\tau_{X} = cK_{v} =$
$60$ rad $\cdot s^{-1}$ exactement. **Critère satisfait.**
— **Stabilité** (non exigée explicitement, mais nécessaire) : la boucle fermée est un premier ordre de
pôle $-60 s^{-1}$, donc stable quel que soit $K_{v} > 0$, sans dépassement. La marge de phase de la
boucle ouverte $cK_{v}/p$ vaut $90^{\circ}$.

**Tous les critères du cahier des charges de la boucle de vitesse sont respectés**, et l'exigence
1.2.4 est validée, avec $K_{X} = 1$ et $\tau_{X} = 1/60$ s pour la suite.
Vérification de faisabilité. Un échelon de consigne de $v_{0} = 1$ m $\cdot s^{-1}$ produit à $t = 0^{+}$ un courant
de commande $i_{c} = K_{v} v_{0} = 12$ A, soit une poussée $F_{m} = Ai_{c} = 50 \times 12 = 600$ N : c'est en dessous
de $F_{m-max} = 1000$ N, le réglage est donc physiquement réalisable. En pratique la consigne est le
trapèze de la partie 3 et non un échelon, ce qui sollicite bien moins le moteur ( $200$ N, Q8). $\square$

**Commentaire du correcteur.** « Conclure quant au respect de tous les critères » interdit de n'en
traiter qu'un : il faut reprendre la liste de l'Annexe 5, critère par critère, avec la valeur obtenue
en regard de la valeur exigée. La vérification de saturation n'est pas demandée, mais elle est ce qui
distingue une conclusion d'ingénieur d'une conclusion d'automaticien : un réglage qui exige $600$ N
de pointe sur un moteur qui en délivre $1000$ est acceptable, un réglage qui en exigerait $3000$ ne le
serait pas, quelle que soit la qualité de ses marges.

**Question 20**

**Stratégie.** Même méthode qu'aux Q16-Q17, appliquée cette fois à la boucle de position : on établit
la classe de la boucle ouverte et on applique le théorème de la valeur finale. Le point à souligner est
que l'intégrateur ne vient pas du correcteur, mais du bloc $1/p$ qui relie vitesse et position.

**Rédaction.** La boucle ouverte de position s'écrit, d'après le schéma de la partie 7.3 :

$FTBO_{X}(p) = C_{X}(p) \cdot \frac{K_{X}}{1 + \tau_{X}p} \cdot \frac{1}{p} = K \frac{1 + aTp}{1 + Tp} \cdot \frac{1}{\Bigl( \Bigr)}.$
$p 1 + \frac{p}{60}$

Le correcteur à avance de phase a un gain statique fini et non nul, $C_{X}(0) = K /= 0$ : il n'ajoute ni ne
retire de pôle à l'origine. La boucle ouverte reste donc **de classe 1**, grâce au bloc $1/p$ (l'intégration
de la vitesse en position). Le système bouclé étant stable après réglage (marge de phase de $60^{\circ}$,
Q23), le théorème de la valeur finale s'applique et donne, pour $x_{c}(t) = x_{0}u(t)$ :

$\epsilon_{X}(\infty) =_{p}li_{\rightarrow}m_{0} \frac{p \cdot x_{0}/p}{1 + FTBO_{X}(p)} =_{p}li_{\rightarrow}m_{0} \frac{x_{0}}{1 + FTBO_{X}(p)} = 0,$

p **en** uis **é** q **c** u **h** e **e** $F$ **lo** $T$ **n** $B$**:** $O$ **l**$'_{X}$ **ex** $(p$ **i**$)$ **ge** $\sim$ **nc** $K$ **e**$/p$ **de** $\rightarrow$ **p** $+$ **ré** $\infty$ **ci**. **siLo'néc(a1r.t2.s5t.a1t)iqeuste seantipsfoasiittei.on est nul pour une consigne**

On en déduit au passage le second critère de précision : pour une consigne en rampe $x_{c}(t) = V t$,
soit $X_{c}(p) = V/p^{2}$, l'écart de traînage vaut

$\epsilon_{tr} =_{p}li_{\rightarrow}m_{0}p \cdot \frac{V/p^{2}}{1 + FTBO_{X}(p)} =_{p}li_{\rightarrow}m_{0} \frac{V}{p\bigl(1 + FTBO (p)\bigr)}_{X} = \frac{V}{K K_{X}} = \frac{V}{K},$

pLu'eixsqigueenc $p$ e $F\tau TB<O0_{X},0(p1)$ s $\rightarrow$ im $K$ po $K$ s $e_{X}$ do $=$ nc $K$ quand $p \rightarrow 0$, soit un retard de traînage $\tau_{tr} = \epsilon_{tr}/V = 1/K$.
$tr$
$K > 100 s^{-1}$

ce qui sera la contrainte dimensionnante du réglage de la Q23. $\square$

**Commentaire du correcteur.** Attribuer l'écart statique nul au correcteur est l'erreur type : un
correcteur à avance de phase n'est pas un intégrateur, il ne « rattrape » aucune erreur statique. Ce
que la question demande de justifier, c'est qu'il ne détruit pas la classe 1 déjà présente. Le second
point, souvent négligé, est de relier dès maintenant le critère de traînage au gain $K$ : c'est cette
relation, et non le critère de stabilité, qui fixe le plancher de $K$ — l'anticiper évite de découvrir à la
Q23 qu'un réglage « $60^{\circ}$ de marge » élégant ne tient pas la précision dynamique.

**Question 21**
$\sqrt{a}$
**Stratégie.** On évalue le module de $C_{X}(j\omega)$ à $\omega = \omega_{m}$ en utilisant $\omega_{m} = 1/(T )$, qui rend les
deux quantités $aT\omega_{m}$ et $T\omega_{m}$ inverses l'une de l'autre — d'où une simplification complète.

**Rédaction.** À la pulsation $\omega_{m} = \frac{1}{T}\sqrt{a}$ :

$a \sqrt{a} 1$
$aT\omega_{m} = \sqrt{a} = , T\omega_{m} = \sqrt{a},$

donc $\sqrt{a}$
$\vert C_{X}(j\omega_{m})\vert = K \frac{1 + j}{j}\vert \vert = K \frac{1 + a}{\surd}\sqrt{a}= K \surd\frac{a(1 + a)}{a + 1} = K\surd .$

$1 + \sqrt{a} 1 + \frac{1}{a}$

D'où le gain en décibels :
$C_{XdB}(\omega_{m}) = 20log\bigl(K\sqrt{a}\bigr) = 20log K + 10log a$

C'est bien la moyenne des deux asymptotes $20logK$ et $20log(aK)$ : sur un diagramme de Bode
en gain, $\omega_{m}$ est au milieu de $1/(aT)$ et $1/T$ en échelle logarithmique, ce que confirme la figure de
l'Annexe 6. $\square$

**Commentaire du correcteur.** Le résultat $+10loga$ (et non $+20loga$) est le point de contrôle :
$\omega_{m}$ étant la moyenne géométrique de $1/(aT)$ et $1/T$, le gain y vaut la moyenne arithmétique des deux
niveaux asymptotiques, soit la moitié de l'écart $20loga$. Une copie qui écrit $log(aK)$ a confondu
le gain à $\omega_{m}$ avec le gain haute fréquence, et sous-évaluera $K$ d'un facteur $\surd^{\frac{20}{a}}$ à la Q23 — d'où un

retard de traînage hors cahier des charges.

**Question 22**

**Stratégie.** La démarche de synthèse d'un correcteur à avance de phase est stéréotypée : le correcteur doit apporter son maximum de phase exactement là où on veut fixer la pulsation de coupure
$0$ dB, et son gain doit y amener le module à $0$ dB. Trois paramètres, trois conditions : $\omega_{m}$ fixe $T\surd^{\frac{à}{a}}$,

$\varphi_{m}$ fixe $a$, le gain fixe $K$.

**Rédaction.** Étapes de réglage.
1. **Choisir** $\omega_{m}$ : le maximum de phase du correcteur doit se produire à la pulsation où l'on souhaite
la coupure à $0$ dB de la boucle ouverte corrigée. Le cahier des charges impose $\omega_{0dB} = 100$ rad $\cdot s^{-1}$,
$-_{1} \sqrt{a}$
$\frac{\omega_{m} = 100 rad \cdot s}{ver, sur la réponse}$
donc , ce qui fixe $T = 1/\omega_{m}$.
2. **Rele fréquentielle non corrigée, la phase à** $\omega_{m}$ et en déduire la quantité
$M\varphi_{0} = 180^{\circ} + argFTBO_{0}(j\omega_{m})$, c'est-à-dire la marge de phase qu'aurait la boucle corrigée à
$\omega_{m}$ si le correcteur n'apportait aucune phase. (Ce n'est pas la marge de phase de $FTBO_{0}$, dont
la coupure à $0$ dB se situe ailleurs : c'est bien à $\omega_{m}$, future pulsation de coupure, qu'il faut lire la
phase.)

3. **Choisir** $\varphi_{m}$ : c'est le supplément de phase à apporter, $\varphi_{m} = M\varphi_{visée}-M\varphi_{0}$ (majoré de quelques
degrés de sécurité si la pulsation de coupure risque de se déplacer; ici elle est imposée par l'étape 5,
donc inutile). On en déduit $a$ par $sin\varphi_{m} = \frac{a - 1}{a + 1}$, soit $a = \frac{1 + sin\varphi_{m}}{1 - sin\varphi_{m}}$, puis $T = \frac{1}{\omega_{m}}\sqrt{a}$.

4. **Relever le gain de la boucle ouverte non corrigée à** $\omega_{m}$, $G_{0dB}(\omega_{m})$.
5. **Choisir** $K$ pour que le gain corrigé soit nul à $\omega_{m}$ : $G_{0dB}(\omega_{m}) + 20log K + 10loga = 0$ (Q21).
6. **Vérifier** les critères non utilisés dans la synthèse : retard de traînage ( $\tau_{tr} = 1/K < 0,01$ s, Q20)
et temps de réponse à $5\%$.
Valeurs proposées. La réponse fréquentielle non corrigée est celle de $FTBO_{0}(p) = \frac{1}{p(1 + p/60)}$

(avec $C_{X} = 1 s^{-1}$, $K_{X} = 1$, $\tau_{X} = 1/60$ s d'après la Q19). À $\omega = 100$ rad $\cdot s^{-1}$ :

$arg FTBO_{0}(j100) = -90^{\circ} - arctan \frac{100}{60} = -90^{\circ} - 59^{\circ} = -149^{\circ} =\Rightarrow M\varphi_{0} = 180^{\circ} - 149^{\circ} = 31^{\circ}.$

La marge visée étant de $60^{\circ}$, il faut apporter $60^{\circ} - 31^{\circ} = 29^{\circ}$, d'où le choix

$-1 \circ$
$\frac{\omega_{m} = 100 rad \cdot s , \varphi_{m} = 30}{\circ}$

(valeur ronde immédiatement supérieure, qui laisse $1$ de sécurité et correspond à $a = 3$ exactement).
$\square$

**Commentaire du correcteur.** Deux confusions à éviter. La première : $\varphi_{m}$ n'est pas la marge
de phase visée, c'est l'écart entre la marge visée et la quantité $M\varphi_{0}$ lue à $\omega_{m}$ sur la courbe non
corrigée — proposer $\varphi_{m} = 60^{\circ}$ conduirait à $a = 13,9$ et à une marge finale de $91^{\circ}$, donc à un système
inutilement mou. La seconde : le correcteur remonte le gain de $10loga$ à $\omega_{m}$, ce qui déplacerait $\omega_{0dB}$
vers la droite si l'on ne recalculait pas $K$ ; c'est parce qu'on impose ici le gain total nul à $\omega_{m}$ (étape 5)
que $\omega_{0dB} = \omega_{m}$ et que l'apport de phase est bien utilisé au bon endroit. Enfin, la question demande
un développement succinct : une liste d'étapes numérotées est exactement le format attendu.

**Question 23**

**Stratégie.** On applique la démarche de la Q22 en relevant sur le diagramme de Bode de $FTBO_{0}$
les deux nombres nécessaires : la phase et le gain à $100$ rad $\cdot s^{-1}$. Comme $FTBO_{0}$ est entièrement
connue analytiquement, la lecture graphique se contrôle par le calcul.

**Rédaction.** Relevés à $\omega_{m} = 100$ rad $\cdot s^{-1}$ (figure 7) :

$\vert FTBO_{0}(j100)\vert = 100\surd_{\frac{1}{\bigl( \bigr)^{2}}}1 + \frac{100}{60} = \frac{1}{100 \times 1,94} = 5,1 \cdot 10^{-3} =\Rightarrow G_{0dB}(\omega_{m}) \simeq -45,8$ dB$,$

$arg FTBO_{0}(j100) = -149^{\circ} =\Rightarrow M\varphi_{0} = 31^{\circ}.$

Paramètres du correcteur.
— $\varphi_{m} = 30^{\circ}$ (Q22) donne $a = \frac{1 + sin30^{\circ}}{1 - sin30^{\circ}} = \frac{1 + 0,5}{1 - 0,5} = 3$;

— $T = \frac{1}{\omega_{m} a}\sqrt{3}= \frac{1}{100}\surd = \frac{1}{173} = 5,8 \cdot 10^{-3}$ s;

— $K$ : le gain du correcteur à $\omega_{m}$ doit compenser $-45,8$ dB, donc $20logK + 10log 3 = 45,8$ dB,
soit $20logK = 45,8 - 4,8 = 41,0$ dB, d'où $K = 10^{41,0/20} = 1,1 \cdot 10^{2} s^{-1}$.
$-^{3} -^{1} C_{X}(p) = 112 \frac{1 + 1,73 \cdot 10^{-2}p}{1 + 5,8 \cdot 10^{-3}p}$
$\frac{a = 3, T = 5,8 \cdot 10 s, K = 112 s}{-1}$

(les brisures du correcteur sont $1/(aT) = 58$ rad $\cdot$ s et $1/T = 173$ rad $\cdot s^{-1}$, qui encadrent bien
$\omega_{m} = 100$ rad $\cdot s^{-1}$ en échelle logarithmique).

Vérifications.

— Stabilité : à $\omega = 100$ rad $\cdot s^{-1}$ le gain corrigé vaut $0$ dB par construction, et la phase vaut
$-149^{\circ} +30^{\circ} = -119^{\circ}$, soit une **marge de phase de** $61^{\circ}$ à $\omega_{0dB} = 100$ rad $\cdot s^{-1}$ : exigence 1.2.5.2
satisfaite.
— Précision dynamique : $\tau_{tr} = 1/K = 1/112 = 8,9 \cdot 10^{-3}$ s $< 0,01$ s : exigence 1.2.5.1 satisfaite —
de justesse, ce qui interdit de choisir $\omega_{0dB}$ plus bas.
$\square$

$40 \omega m = \omega0dB = 100$

) $20$
B
d( $0$
nia $-20 +45,8$ dB
g
$-40$
$-60 G (\omega ) = -45,8$ dB
$\frac{0dB m}{0^{0} 10^{1} 10^{2} 10^{3}}$

$1$

$-90 \circ$
$M\varphi = 61$ (corrigée)
$\circ$)
( $-119$
es
a
h $-149$
p
$M\varphi_{0} = 31^{\circ}$
$-180$

$10^{0} 10^{1} 10^{2} 10^{3}$
$\omega$ (rad $\cdot s^{-1}$)

**Figure 7** – Diagrammes de Bode de la boucle ouverte de position avant correction ( $C_{X} = 1 s^{-1}$,
trait plein) et après correction par $C_{X}(p) = 112 \frac{1+1,73\cdot10^{-2}p}{1+5,8\cdot10^{-3}p}$ (tirets). Le correcteur remonte le gain
de $45,8$ dB à $100$ rad $\cdot s^{-1}$ pour y placer la coupure à $0$ dB, et y apporte $30^{\circ}$ de phase, portant la
marge de $31^{\circ}$ à $61^{\circ}$.

**Commentaire du correcteur.** Les tracés demandés font partie de la réponse : sur le diagramme
de gain, la verticale à $\omega_{m}$, le niveau lu $-45,8$ dB et la remontée jusqu'à $0$ dB; sur le diagramme de
phase, la verticale à $\omega_{m}$ et les deux segments matérialisant $M\varphi_{0}$ et $M\varphi$. Trois erreurs coûteuses :
lire le gain de $FTBO_{0}$ sur l'asymptote $-40$ dB/décade au lieu de la courbe réelle (l'écart atteint
ici $3$ dB au voisinage de la brisure à $60$ rad $\cdot s^{-1}$); oublier le terme $10loga$ dans le calcul de $K$ ; et
surtout s'arrêter à la marge de phase sans revenir au critère de traînage — c'est lui qui rend le réglage
juste acceptable, et une copie qui propose $\omega_{0dB} = 50$ rad $\cdot s^{-1}$ « pour plus de marge » obtiendrait
$K \approx 28 s^{-1}$, donc un retard de traînage de $36$ ms, quatre fois hors cahier des charges.
## Partie 8 — Synthèse

**Question 24**

**Stratégie.** Deux critères, deux courbes, deux constructions graphiques : le temps de réponse à $5\%$
se lit sur la réponse indicielle en traçant la bande $[0,95x_{\infty} ; 1,05x_{\infty}]$ et en repérant l'instant après
lequel la courbe n'en sort plus; le retard de traînage se lit sur la réponse au profil trapézoïdal, en
mesurant le décalage horizontal entre la consigne et la réponse pendant la phase à vitesse constante.

**Rédaction.** Temps de réponse à $5\%$ (figure 8a). La réponse indicielle en boucle fermée présente
un premier dépassement d'environ $8\%$ à $t \approx 28$ ms — valeur cohérente avec une marge de phase de
$61^{\circ}$ — puis rentre définitivement dans la bande à $\pm5\%$ :

$t_{r5\%} \approx 3,5 \cdot 10^{-2}$ s $= 35$ ms $< 0,1$ s$.$

**Le critère de rapidité de l'exigence 1.2.5.1 est respecté**, avec un facteur 3 de marge. (Ordre
de grandeur à retenir pour contrôler la lecture : $t_{r5\%} \simeq 3/\omega_{0dB} = 30$ ms.)
Retard de traînage (figure 8b). Pendant la phase à vitesse constante du trapèze ( $t \in [0,05 ; 0,52]$ s,
$V = 1$ m $\cdot s^{-1}$), l'écart de position se stabilise à

$\epsilon_{tr} = 8,9$ mm$,$ soit $\tau_{tr} = \frac{\epsilon_{tr}}{V} = \frac{8,9 \cdot 10^{-3}}{1} = 8,9$ ms $< 10$ ms$.$

On retrouve exactement la prévision $\tau_{tr} = 1/K = 1/112$ de la Q20. **Le critère de retard de**
**traînage est respecté**, mais de justesse ( $11\%$ de marge). Enfin, l'écart revient à zéro après la fin
du profil : l'écart statique est bien nul, ce qui achève de valider l'exigence 1.2.5.1.
Conclusion générale. Le réglage $a = 3$, $T = 5,8$ ms, $K = 112 s^{-1}$ satisfait les quatre critères de la
boucle de position (écart statique nul, $\tau_{tr} = 8,9$ ms $< 10$ ms, $M\varphi = 61^{\circ}$ à $100$ rad $\cdot s^{-1}$, $t_{r5\%} = 35$ ms
$< 100$ ms) et, avec les parties 3 à 6, l'ensemble des exigences étudiées de l'Annexe 1 est validé. Deux
réserves d'ingénieur, cependant, qu'une synthèse honnête doit mentionner : la marge sur le temps
de gravure n'est que de $5\%$ (Q3) et celle sur le moment de basculement du guidage de $21\%$ (Q11)
— ce sont ces deux points, et non l'asservissement, qui limiteraient une montée en performance de
la machine. $\square$

(a) réponse à un échelon de position

$D^{1} \approx 8\%$ bande $\pm5\%$
$1$

$0$
$x$
$/$
$x 0.5 t_{r5\%} \approx 35$ ms

$0$
$0 0,02 0,04 0,06 0,08 0,10 0,12$
$t$ (s)
(b) écart de poursuite sur le profil trapézoïdal (Q2-Q3)

$10 \epsilon tr = 8,9$ mm $\Rightarrow \tau tr = \epsilon tr/V = 8,9$ ms

)
m
m(
$x 5$
$-_{c}$
$x -_{1}$
phase à vitesse constante $V = 1$ m $\cdot$ s
$0$

$0 0,1 0,2 0,3 0,4 0,5 0,6$
$t$ (s)

**Figure 8** – Performances temporelles après réglage. (a) La réponse indicielle entre définitivement
dans la bande $\pm5\%$ à $t \approx 35$ ms, après un dépassement de $8\%$. (b) Sur le profil de position issu du
trapèze de vitesse, l'écart se stabilise à $8,9$ mm pendant la phase à vitesse constante, soit un retard
de traînage de $8,9$ ms, et revient à zéro à l'arrêt.

**Commentaire du correcteur.** La question dit « en reportant les tracés nécessaires » : une
réponse sans la bande à $\pm5\%$ ni le repérage du décalage de traînage ne répond pas à ce qui est
demandé, même si les valeurs annoncées sont justes. Deux pièges de lecture. Le premier : le temps
de réponse à $5\%$ n'est pas l'instant du premier passage dans la bande, mais celui de l'entrée définitive
— avec un dépassement de $8\%$, la courbe traverse la bande, en ressort par le haut, et n'y rentre pour
de bon qu'après le maximum. Le second : le retard de traînage est un temps, pas une distance; il se
déduit de l'écart de position en le divisant par la vitesse de consigne, et se lit directement comme le
décalage horizontal entre les deux rampes. Enfin, il faut se garder de conclure que l'écart de $8,9$ mm
dégrade la gravure : pendant tout le palier c'est un retard constant, donc une simple translation du
motif, sans effet sur la régularité des sillons — l'effet se limite aux extrémités de chaque ligne, là où
l'écart varie.

**Bilan des exigences vérifiées dans ce sujet.**

Exigence Critère Résultat obtenu Statut
1.1.1 gravure $< 10$ min $2 T = 570$ s $= 9$ min 30 s (Q3) satisfaite (marge $5\%$)
1.1.2 plaque $\leqslant 50 \times 50$ cm cas le plus défavorable traité (Q3) satisfaite
1.2.1 masse translat $é_{-}e_{2}6$ kg $meq2 = m1 + m2 = 10$ kg, sans inertie ramenée (Q4-Q5) satisfaite
1.2.2 $amax = 20$ m $\cdot$ s $Fm = 200 < 1000$ N; guidage OK (Q8, Q11) satisfaite
1.2.3 synchronisme $-_{1} \theta - kx = \pi/2$, $\omega = kV$ (Q14) satisfaite
1.2.4 BP $= 60$ rad $\cdot$ s , écart nul $Kv = 12$, $\tau X = 1/60$ s (Q18-Q19) satisfaite
1.2.5.1 $t_{r5\%} < 0,1_{\circ}$ s; $\tau tr < 0,0_{-}1_{1}$ s $35_{\circ}$ ms; $8,9$ ms $(_{-}Q_{1}$ 24) satisfaite
1.2.5.2 $M\varphi \approx 60$ à $100$ rad $\cdot$ s $61$ à $100$ rad $\cdot$ s (Q23) satisfaite
