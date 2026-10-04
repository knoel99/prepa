# Mines-Ponts 2026 — Sciences industrielles — filière PSI

Machine à gravure laser hautes performances (PHLO $X^{ő}$)

Copie rédigée hors session — corrigé complet des 35 questions
## Avertissement

**Le rapport du jury de la session 2026 n'est pas paru** (les rapports Mines-Ponts sont publiés
à l'automne suivant l'épreuve). Aucune statistique de réussite, aucun barème, aucune citation de jury
ne figure donc dans cette copie : les blocs Commentaire du correcteur n'énoncent que les pièges et
points de vigilance que l'auteur de la copie identifie lui-même dans sa propre résolution. Toute phrase
du type « le jury signale que... » serait ici une invention : il n'y en a aucune.
**Le document réponses (cahier de 14 pages) n'est pas reproduit dans l'énoncé.** Or
plusieurs questions s'y appuient explicitement : la Question 1 (schéma cinématique à compléter),
la Question 3 (schémas de défauts à entourer), la Question 5 (graphe des liaisons à compléter),
la Question 10 (modèle cinématique et valeurs numériques de la transmission vis-écrou), la Question 18 (définition de l'écart $e_{i}$ et relevé expérimental), la Question 21 (modèles proposés) et les
Questions 34 et 35 (réponse fréquentielle et réponses temporelles à exploiter). Pour chacune, la copie
reconstruit le document manquant à partir des données du texte et le signale explicitement; les
résultats analytiques, eux, sont complets et indépendants de cette reconstruction.
## Thème et fil directeur

Le sujet étudie une machine de gravure laser deux axes servant à micrograver un guide d'onde
en PMMA : le faisceau, fixe en direction, est renvoyé par un miroir porté par l'axe $X$ sur une plaque
portée par l'axe $Y$ . La qualité optique du « backlight » obtenu tient à deux choses : la précision du
positionnement relatif miroir/plaque, et la constance de la vitesse de balayage dans la zone utile.
Le fil directeur est une descente en cascade depuis l'exigence vers le composant. La partie 2 traite
la précision par la géométrie du montage (hyperstatisme, mise en position par piges). Les parties 4
à 6 traitent la dynamique de l'axe $X$ : loi de mouvement en trapèze, comparaison moteur linéaire
synchrone / vis-écrou, puis dimensionnement du moteur linéaire (MLS) et de son guidage par le
principe fondamental de la dynamique, complété par une identification des frottements aux moindres
carrés. Les parties 7 et 8 traitent la commande : génération de la force par pilotage du courant, puis
asservissement en cascade vitesse/position avec correcteur à avance de phase. La partie 9 conclut
sur les performances.

## Carte stratégique

**Partie Questions Nature et difficulté**

2 1–7 Cours de modélisation des mécanismes.
Rentable, à traiter en premier.
4 8–9 Cinématique élémentaire, une seule vraie
difficulté (le calcul de $N$).
5 10–12 Masse équivalente par l'énergie cinétique.
Q10 dépend du document réponses.
6.1 13–17 Cœur mécanique du sujet. Q16–Q17 sont
les questions discriminantes.
6.2 18–21 Moindres carrés : questions courtes et
sûres, à ne pas manquer.
7 22–26 Électrotechnique guidée, très abordable si
on lit l'Annexe 5.
8 27–34 Automatique classique. Q33–Q34 discriminantes (réglage complet).
9 35 Lecture de courbes, rapide, à faire même si
le temps manque.

**O** 6Q.21 **r**,7 **d**)7 **re** deet **d** m **e** 8a.1n **t** d **r** s **a** eo **i** nu **t** t **e** n **m** icna **e** dl **n** écp **t** uel **c** nd **o** de **n** atn **s** o **e** tre **i** s **l** s **l** e **é** ud**.** rudr2yesn $\rightarrow$ taem4eitq $\rightarrow$ ude'u6sn.o2irg $\rightarrow$ anpép,7oàr $\rightarrow$ tfapi8roe.1inqt $\rightarrow$ usa/nt6ed.m1op $\rightarrow$ ns eé5slte $\rightarrow$ veén;c8ol.a2re $\rightarrow$ pfarra9tii.seLm6e.as1isp(aaQrp1tri6èe–ss

avoir sécurisé les questions courtes. Les questions 10 et 34 sont les seules qui exigent un document
extérieur.

**Questions discriminantes.** Q2 (calcul d'hyperstatisme mené proprement), Q9 (la valeur de $N$,
qui suppose de comprendre la figure 5 de l'énoncé), Q16 (torseur dynamique au point $M$ d'un
ensemble en translation avec porte-à-faux), Q29 (identification de $K_{X}$ et $\tau_{X}$ et choix de $K_{V}$ ), Q34
(réglage numérique complet du correcteur).
## Partie 2 — Analyse géométrique de la machine et précision des gui-
## dages

**Question 1**

**Stratégie.** Le texte impose trois classes d'équivalence cinématique. Il suffit donc d'identifier, entre
ces trois classes, les liaisons réellement présentes. Le texte dit deux choses décisives : l'inducteur n'est
pas en contact avec l'induit (le MLS ne crée donc aucune liaison mécanique, seulement un effort),
et chaque rail assure à lui seul, par contact direct, le guidage en translation de son induit. Chaque
couple (rail, induit) est donc une liaison glissière, et il n'y en a pas d'autre.

**Rédaction.** Les trois classes sont :
—— $\left(01\right)$ EEnnsseemmbbllee C $X$ ar:tienrd:ucitar $X$ ter $+$ mmacirhoinired $+$ e idnédcuocutpeeu;rs et rails $X$, $Y_{1}$, $Y_{2} +$ source laser $+$ périscope;

— $(2)$ Ensemble $Y$ : induits $Y_{1}$ et $Y_{2} +$ plaque guide.

Les liaisons sont : une glissière de direction $X\vec$ entre $(0)$ et $(1)$; deux glissières de direction $Y\vec$ entre
$(0)$ et $(2)$, l'une par le rail $Y_{1}$, l'autre par le rail $Y_{2}$. Il n'existe aucune liaison entre $(1)$ et $(2)$ : le
miroir ne touche pas la plaque, seul le faisceau les relie.

glissière $X\vec$
rail $X$
$(1)$ induit $X$ + miroir
$Z\vec$

glissières $Y\vec$
$Y\vec (2)$ plaque guide

$X\vec$ rail $Y_{1}$

$(0)$ Cartrearil $Y_{2}$

**Figure 1** – Schéma cinématique de la machine réduit aux trois classes d'équivalence : une glissière
de direction $X\vec$ entre $(0)$ et $(1)$, deux glissières de direction $Y\vec$ entre $(0)$ et $(2)$. Le faisceau (en bleu)
est renvoyé par le miroir vers la plaque; il n'y a aucun contact mécanique entre $(1)$ et $(2)$.

**Commentaire du correcteur.** Le piège de la question est la tentation de placer une liaison entre
l'inducteur et l'induit du moteur linéaire : l'énoncé prend soin de répéter deux fois qu'ils ne sont
pas en contact direct. Le MLS n'apporte qu'une action mécanique (elle apparaîtra en partie 6 sous
lduaensefsoigrnmléisesdiadèrnuestsloaarnspseeudrrisrp $\{$ ee $T$ cc $t^{M}$ tio $i^{o}$ v $n^{t}e^{eu}p^{r}$ n $r^{\rightarrow}$ e $é^{1}$ cd $\}$ iso)é,ietjaepmsatsauifsnaieurenréeopuloibanlisiseeornind.ceDomneuopmxlièèmtmee.er lvaigdiliarenccteio:nladedicrheactqiuoen gdluisssicèhreém—a

**Question 2**

**Stratégie.** On construit le graphe des liaisons à partir de la question 1, puis on applique la formule de mobilité/hyperstatisme issue de l'analyse cinématique des chaînes fermées. On compte les
inconnues cinématiques, le nombre de cycles indépendants, on identifie la mobilité par inspection
physique (elle est ici évidente), et on en déduit le rang puis $h$.

**Rédaction.** Le graphe comporte trois sommets $(0)$, $(1)$, $(2)$ et trois arêtes : $L_{1} =$ glissière $X\vec$ entre
$0$ et $1$; $L_{2}$ et $L_{3} =$ glissières $Y\vec$ entre $0$ et $2$.

$0$ glissière $Y\vec$
glissière (rail $Y^{1}$)
de direction $X\vec$

$1$ glissière $Y\vec 2$
(rail $Y_{2}$)

un seul cycle indépendant : $0 \rightarrow 2 \rightarrow 0$

**Figure 2** – Graphe des liaisons du modèle à trois classes. Le seul cycle indépendant est celui formé
par les deux glissières de l'axe $Y$ : c'est lui qui porte tout l'hyperstatisme.

Mobilité. Chaque glissière apporte une inconnue cinématique, donc $I_{c} = 1 + 1 + 1 = 3$. Les
mouvements possibles sont la translation de $(1)$ suivant $X\vec$ et celle de $(2)$ suivant $Y\vec$ : ce sont deux
mobilités utiles, et il n'y a aucune mobilité interne (aucune pièce ne peut bouger sans que la plaque

ou le miroir ne bouge). Donc
$m_{c} = m_{u} + m_{i} = 2 + 0 = 2.$

Hyperstatisme. Le graphe possède $N_{p} = 3$ sommets et $N_{L} = 3$ arêtes, d'où un nombre de cycles
indépendants
$\gamma = N_{L} - N_{p} + 1 = 3 - 3 + 1 = 1,$

et $E_{c} = 6\gamma = 6$ équations scalaires de fermeture cinématique. Le rang $r_{c}$ de ce système vaut
$r_{c} = I_{c} - m_{c} = 3 - 2 = 1$, donc
$h = E_{c} - r_{c} = 6 - 1 = 5 .$

Vérification par la statique. Chaque glissière porte $5$ inconnues statiques, soit $I_{s} = 15$; les deux
ensembles mobiles fournissent $6 \times 2 = 12$ équations, de rang $r_{s} = 12 - m_{s} = 12 - 2 = 10$; d'où
$h = I_{s} - r_{s} = 15 - 10 = 5$. Les deux comptages concordent. $\square$

Commentaire vis-à-vis de l'exigence 1.1.1. Le modèle est hyperstatique de degré 5. Ces cinq
surabondances sont exactement les cinq conditions géométriques que doivent vérifier les deux rails
$Y_{1}$ et $Y_{2}$ pour que le montage soit possible : deux conditions d'angle (parallélisme des axes dans le plan
d'appui et dans le plan vertical), deux conditions de position (entraxe et coplanarité/dénivelé), et une
condition d'orientation des rails autour de leur propre axe. L'hyperstatisme est ici recherché : il fait
travailler les deux guidages en parallèle, ce qui double la raideur transversale de l'axe $Y$ et empêche
le roulis, le tangage et le lacet de la plaque guide — c'est précisément ce que demande l'exigence
1.1.1 (« assurer une raideur $K$ »). Le prix à payer est une exigence de précision de fabrication et de
montage très élevée, objet de l'exigence 1.1.2 et de la suite de la partie 2.

**Commentaire du correcteur.** Trois erreurs sont probables ici. La première est de compter deux
cycles indépendants au lieu d'un : le graphe a bien trois arêtes, mais l'arête $0$– $1$ est pendante et ne
ferme aucune boucle; $\gamma = N_{L} - N_{p} + 1$ le dit sans ambiguïté. La deuxième est d'oublier de justifier
$m_{c}$ : la formule $h = E_{c} - I_{c} + m_{c}$ n'a de valeur que si la mobilité est établie physiquement, sinon
on tourne en rond. La troisième est de conclure que « l'hyperstatisme est un défaut » sans le relier
au cahier des charges : ici il est voulu, et c'est la raideur exigée qui le justifie. On veillera aussi à ne
pas confondre le degré d'hyperstatisme (une propriété du modèle) avec la difficulté de montage (une
conséquence sur le réel).

**Question 3**

**Stratégie.** On raisonne sur ce que chaque liaison glissière interdit. Une glissière de direction $Y\vec$
bloque cinq degrés de liberté et n'en laisse qu'un : la translation suivant $Y\vec$ . Un défaut géométrique
empêche le montage si, et seulement si, il porte sur l'un des cinq paramètres bloqués; il est sans
effet s'il porte sur le degré de liberté restant. Les pièces étant rigides et les guidages réglés en usine
(donc sans jeu exploitable), aucun défaut ne peut être « absorbé » par déformation.

**Rédaction.** Le document réponses n'étant pas reproduit ici, on classe les défauts géométriques
usuels entre les deux rails $Y_{1}$ et $Y_{2}$ montés sur le carter.

(a) parallélisme (plan $XY$ ) (b) entraxe (c) coplanarité
$\delta e$ (vue en bout)

$\delta z$

**montage impossible montage impossible montage impossible**

(d) rectitude d'un rail (e) décalage suivant $Y\vec$
$\delta y$ Une glissière $Y\vec$ ne laisse libre
que la translation suivant
$Y\vec$ : seul le défaut (e) tombe
dans cette direction, tous les
autres tombent dans l'une
des 5 directions bloquées.
**montage impossible** montage **possible**

**Figure 3** – Défauts géométriques entre les rails $Y_{1}$ et $Y_{2}$ (amplifiés). Les quatre premiers rendent
le montage impossible; le cinquième est sans effet.

Rendent le montage impossible : le **défaut de parallélisme** des axes des rails dans le plan
d'appui, le **défaut d'entraxe** (distance entre rails), le **défaut de coplanarité** (dénivelé, ou basculement d'un rail autour de $Y\vec$ ) et le défaut de rectitude d'un rail. En revanche, un décalage des
**rails suivant** $Y\vec$ n'a aucune conséquence : il porte sur le degré de liberté laissé libre par les deux
glissières. $\square$

**Commentaire du correcteur.** Le piège est de raisonner « il y aura du jeu, donc ça passera ».
L'énoncé ferme cette porte : les guidages sont réglés en usine et non modifiables, autrement dit
précontraints et sans jeu utile. Point de vigilance : la réponse doit être justifiée par un décompte
de degrés de liberté, pas par l'intuition; le lien avec $h = 5$ de la question 2 est ce qui transforme
une réponse correcte en une réponse convaincante — les cinq surcontraintes se répartissent sur les
défauts (a) à (d), le défaut de parallélisme en couvrant deux à lui seul (basculement autour de $X\vec$ et
autour de $Z\vec$), tandis que la rectitude est un défaut de forme que le décompte de degrés de liberté
ne capte pas directement.

**Question 4**

**Stratégie.** On modélise un contact surfacique entre deux solides. La nature de la liaison se lit sur
la géométrie de la surface commune : ici une portion de plan, donc un appui plan. On prend garde
à en donner les caractéristiques géométriques, c'est-à-dire ce qu'il faut pour la placer dans l'espace.

**Rédaction.** En l'absence de piges et de brides, le rail $Y_{1}$ repose sur le carter par sa face inférieure,
plane, en contact surfacique avec la face supérieure usinée du carter, elle aussi plane. Le contact est
donc modélisé par une **liaison appui plan**.
Ses caractéristiques géométriques : le plan de contact est la face supérieure du carter machine,
de **normale** $Z\vec$. Une telle liaison possède $3$ degrés de liberté (les deux translations suivant $X\vec$ et $Y\vec$ ,
et la rotation autour de $Z\vec$) et $3$ inconnues statiques ( $Z_{01}$, $L_{01}$, $M_{01}$). Elle n'est définie que par sa
normale : aucun point particulier n'est à préciser. $\square$

**Commentaire du correcteur.** Erreur probable : répondre « glissière » parce que le rail est destiné
à guider. La question porte sur le contact rail/carter, pas sur le contact rail/patin. Point de vigilance :

une liaison n'est pas définie tant qu'on n'a pas donné ses caractéristiques géométriques — pour un
appui plan, la normale; on perd le bénéfice d'une bonne identification en oubliant cette demi-phrase.

**Question 5**

**Stratégie.** On associe en parallèle les trois liaisons agissant entre le rail $Y_{1}$ et l'ensemble (carter
$+$ piges) : l'appui plan de la question 4 et les deux liaisons sphère-plan des piges. On détermine la
liaison équivalente en intersectant les mouvements permis : un mouvement du rail est possible si et
seulement si il est permis par toutes les liaisons simultanément.

**Rédaction.** Normale des contacts. Les piges sont des cylindres montés verticalement dans le carter; elles ne peuvent servir de référence que si elles s'opposent au mouvement du rail dans le plan
d'appui, c'est-à-dire transversalement. Le contact entre une pige et le flanc latéral (plan) du rail $Y_{1}$
a donc pour normale $X\vec$ , perpendiculaire au flanc du rail. Les deux points de contact $M_{1}$ et $M_{3}$ sont
distincts et alignés suivant $Y\vec$ .

**carter machine** $(0)$ **— vue de dessus**
$M3 1 M4 2$
$Y$ **l seule mobilité** $Y$ **l**
**ia** $\vec$ **subsistante :** $Y\vec$ **ia**
$M$ **r** $X M$ **r** $Y\vec$
$1 2$
$X\vec$

$Z\vec$ **: appui plan**

**pige**

**coupe suivant** $(X\vec ,Z\vec)$

**Figure 4** – Mise en position du rail $Y_{1}$ : appui plan de normale $Z\vec$ sur le carter, et deux contacts
sphère-plan de normale $X\vec$ en $M_{1}$ et $M_{3}$ sur les piges.

Association en parallèle. L'appui plan de normale $Z\vec$ laisse $\{T_{X\vec},T_{Y\vec} ,R_{Z\vec}\}$. Chaque sphère-plan de
normale $X\vec$ interdit la translation suivant $X\vec$ au point de contact. Le contact en $M_{1}$ supprime $T_{X\vec}$ ;
le contact en $M_{3}$, situé à une autre abscisse suivant $Y\vec$ , supprime en outre $R_{Z\vec}$ (une rotation autour
de $Z\vec$ déplacerait $M_{3}$ suivant $X\vec$ ). Il ne subsiste que la translation suivant $Y\vec$ :

liaison équivalente rail $Y_{1}/($ carter $+$ piges$) =$ glissière de direction $Y\vec .$

Caractéristique géométrique : la direction $Y\vec$ , portée par la droite $(M_{1}M_{3})$. $\square$

Décompte de cohérence. $3$ inconnues (appui plan) $+1 + 1$ (sphère-plan) $= 5$ inconnues statiques,
soit exactement celles d'une glissière : l'association est isostatique, aucune inconnue n'est surabondante.

**Commentaire du correcteur.** Deux vigilances. D'abord la normale des contacts sur piges : la
répondre suivant $Z\vec$ (comme si la pige portait le rail) conduit à une liaison équivalente fausse et ruine
les questions 6 et 7; c'est bien le flanc du rail qui vient en appui sur la pige. Ensuite, il ne suffit
pas de dire « deux sphère-plan bloquent $T_{X\vec}$ » : c'est leur distance suivant $Y\vec$ qui bloque en plus la
rotation $R_{Z\vec}$, et c'est là tout l'intérêt d'en mettre deux. Une réponse qui ne dit pas pourquoi il en
faut deux — et pas une — est incomplète.

**Question 6**

**Stratégie.** On compare la liste des défauts de la question 3 à ce que le montage par piges impose
réellement. Une pige impose la position du rail dans une direction; ce qu'elle ne touche pas, elle ne
le corrige pas.

**Rédaction.** Les quatre piges sont montées dans quatre perçages du carter, réalisés dans la même
opération d'usinage et donc positionnés avec la précision de la machine-outil, et leur diamètre est « rigoureusement contrôlé ». Elles matérialisent donc dans le carter deux droites de référence parallèles,
distantes de l'entraxe nominal.
Sont ainsi compensés :
— le **défaut de parallélisme** des rails dans le plan d'appui (défaut (a)) : chaque rail est plaqué
contre deux piges alignées suivant $Y\vec$ , ce qui impose son orientation autour de $Z\vec$ ;
— le **défaut d'entraxe** (défaut (b)) : la distance entre les deux droites de référence est fixée par
les perçages, non par le positionnement manuel des rails.
Ne sont pas compensés :
— le **défaut de coplanarité** (défaut (c)) : il est fixé par la planéité de la face supérieure du carter,
sur laquelle les rails viennent en appui plan — les piges n'agissent pas suivant $Z\vec$ ;
— le **défaut de rectitude** des rails (défaut (d)) : deux points de contact ne contraignent que la
droite moyenne, pas la forme du rail entre ces points. Il relève de la qualité de fabrication du rail
lui-même.
Le montage par piges traite donc les deux défauts de montage ; les deux défauts restants sont des
défauts de fabrication, à traiter par les tolérances de planéité du carter et de rectitude des rails. $\square$

**Commentaire du correcteur.** L'erreur probable est de répondre « les piges compensent tous les
défauts ». Un dispositif de mise en position ne compense que ce qu'il contraint : les piges agissent
dans le plan d'appui, donc suivant $X\vec$ uniquement. Point de vigilance : bien distinguer défaut de
montage (que le concepteur peut maîtriser par son architecture de mise en position) et défaut de
fabrication (qu'il ne peut que spécifier par une tolérance). Cette distinction est le cœur de la question.

**Question 7**

**Stratégie.** On sépare les deux fonctions de l'assemblage : mise en position (MiP) et maintien en
position (MaP). La question est de savoir si le maintien en position vient perturber, ou au contraire
consolider, la mise en position déjà réalisée. On examine donc la direction dans laquelle les brides
exercent leur effort.

**Rédaction.** La bride, telle que représentée en Annexe 3, vient coiffer le flanc du rail opposé aux
piges et est serrée par une vis dirigée suivant $Z\vec$. Sa géométrie en biseau transforme le serrage vertical
en deux composantes : un effort suivant $-Z\vec$ qui plaque le rail sur la face du carter (il ferme l'appui
plan), et un effort suivant $+X\vec$ qui pousse le rail contre les piges (il ferme les deux contacts sphère-
plan).
Les brides n'ajoutent donc **aucune contrainte de position** : elles n'imposent aucune direction
que les piges ou l'appui plan n'imposaient déjà, et elles agissent dans le sens qui maintient les contacts
de référence. Il n'y a **pas d'impact sur la mise en position**, à la condition — de nature opératoire
— que le rail soit d'abord mis en contact sur ses piges, puis bridé. Le maintien en position lui-même
est assuré par adhérence sur la surface d'appui, mobilisée par la précontrainte des vis, ce qui bloque
le dernier degré de liberté (translation suivant $Y\vec$ ). $\square$

Conclusion vis-à-vis de l'exigence 1.1.2. L'exigence « permettre le montage précis de la machine
à graver » est satisfaite : la mise en position des rails est isostatique (question 5), donc reproductible
et non déformante, elle est référencée sur des perçages usinés et non sur un réglage d'opérateur
(question 6), et le maintien en position ne la perturbe pas. Le modèle global reste hyperstatique de
degré 5 (question 2), ce qui assure la raideur de l'exigence 1.1.1 : les surcontraintes sont reportées sur
les tolérances de planéité du carter et de rectitude des rails, seules grandeurs qu'il reste à spécifier.

**Commentaire du correcteur.** Piège classique : conclure que « les brides créent une liaison encastrement, donc le montage devient hyperstatique ». C'est confondre le résultat recherché (un encastrement rail/carter, effectivement voulu) avec le processus d'obtention. Point de vigilance : l'ordre
des opérations est ici un élément de réponse à part entière — serrer avant d'avoir plaqué le rail sur les
piges détruirait le bénéfice du montage, et c'est exactement le genre de précision opératoire qu'une
bonne copie mentionne.
## Partie 4 — Étude de la durée d'un cycle de gravure pour l'axe $X$

**Question 8**

**Stratégie.** Il faut comparer deux consignes de vitesse du point de vue de ce qu'elles imposent au
moteur et à la structure. La grandeur discriminante est l'accélération, obtenue par dérivation de la
vitesse : c'est elle qui fixe la force motrice (via le principe fondamental de la dynamique) et qui excite
les modes propres de la structure. Les profils se tracent ensuite par dérivation et par intégration du
trapèze.

**Rédaction.** Un échelon de vitesse impose une discontinuité de $V$ à $t = 0$, donc une accélération
$\frac{dV}{dt}$ infinie (au sens des distributions, une impulsion de Dirac). Par le principe fondamental de la

dynamique appliqué à l'ensemble mobile, cela réclamerait une force motrice infinie : la consigne
est physiquement irréalisable, l'actionneur sature et le mouvement réel s'écarte de la consigne, sans
contrôle. De plus, une sollicitation à front raide possède un spectre fréquentiel très étendu : elle
excite tous les modes propres de la structure et provoque les vibrations que l'énoncé signale comme
dégradant la gravure.
Le trapèze symétrique borne au contraire l'accélération à $a_{max}$, donc la force motrice à une valeur
finie et maîtrisée, et il garantit une phase à vitesse rigoureusement constante $V_{max}$ pendant l'usinage
— condition de qualité imposée en tête de partie 4. La symétrie (mêmes $\pm a_{max}$) rend les phases
aller et retour identiques et le profil de position symétrique. $\square$

$V (t)$
$Vmax$
consigne
imposée

$t1 t2 tf t$

$x\ddot(t)$
$amax$
dérivée :
créneaux
$\frac{t2}{t1} t$

$-amax$
$x(t)$
$d$
intégrale :
parabole,
droite,
parabole

$t1 t2 tf t$

**Figure 5** – Loi de commande en trapèze symétrique : vitesse imposée (haut), accélération obtenue
par dérivation (milieu, créneaux d'amplitude $\pm a_{max}$), position obtenue par intégration (bas, raccordement parabole–droite–parabole, à tangente continue).

Lecture des tracés. L'accélération est constante par morceaux, discontinue aux instants $t_{1}$ et $t_{2}$
(le jerk y est infini : c'est la limite de ce profil, que l'on adoucit en pratique par un profil en S). La
position est continue et à dérivée continue : c'est ce qui garantit qu'aucun choc n'est transmis à la
structure.

**Commentaire du correcteur.** Piège de tracé : dessiner un profil de position composé de deux
paraboles raccordées directement, en oubliant la portion rectiligne centrale — ou, symétriquement,
tracer trois segments de droite. Point de vigilance : la tangente de $x(t)$ doit être continue en $t_{1}$ et
$t_{2}$ (elle vaut $V_{max}$ des deux côtés), un raccordement anguleux serait une faute de cohérence avec le
profil de vitesse. Deuxième vigilance : la justification attendue est quantitative (accélération infinie
$\Rightarrow$ force infinie), pas simplement « c'est plus doux ».

**Question 9**

**Stratégie.** La distance parcourue est l'aire sous la courbe de vitesse. Plutôt que d'intégrer par
morceaux, on exploite la symétrie du trapèze : son aire vaut $V_{max}$ multiplié par la moyenne des
deux bases. On vérifie ensuite a posteriori que le plateau existe bien, c'est-à-dire que la distance
d'accélération n'excède pas $d/2$. La durée totale s'obtient en comptant les $2N$ lignes, $N$ étant déduit
de la géométrie de la plaque et du pas de transfert donnés sur la figure 5 de l'énoncé.

**Rédaction.** Existence du plateau. La phase d'accélération dure $t_{1} = \frac{V_{max}}{a_{max}} = \frac{1}{20} = 0,05 s$ et couvre

la distance $2$
$d_{1} = \frac{V_{max}}{2a_{max}} = \frac{1}{40} = 0,025 m = 25 mm.$

Comme $2d_{1} = 50 mm < d = 520 mm$, la vitesse $V_{max}$ est bien atteinte et le profil est un vrai trapèze
(et non un triangle).
Temps de cycle. Le trapèze a pour petite base $t_{2} -t_{1} = t_{f} -2t_{1}$ et pour grande base $t_{f}$ ; son aire
vaut $\Bigl( \Bigr)$
$d = \frac{(t_{f}) + (t_{f} - 2t_{1})}{2} V_{max} = (t_{f} - t_{1})V_{max} = t_{f} - \frac{V_{max}}{a_{max}} V_{max},$

d'où
$t_{f} = \frac{d}{V_{max}} + \frac{V_{max}}{a_{max}}$ soit $t_{f} = \frac{0,52}{1} + \frac{1}{20} = 0,52 + 0,05 = 0,57 s .$

Durée d'un cycle de plaque. Il y a $N$ lignes horizontales et $N$ lignes verticales, le temps de
transfert entre deux lignes étant négligé :

$T = 2N t_{f} .$

La figure 5 de l'énoncé donne la zone utile ( $50 cm$ de côté, conformément à l'exigence 1.2.2) et le
pas de transfert d'une ligne à la suivante ( $1 mm$), d'où

$N = \frac{500 mm}{1 mm} = 500$ et $T = 2 \times 500 \times 0,57 = 570 s = 9 min 30 s .$

$\square$

Conclusion vis-à-vis des exigences 1.2.1 et 1.2.2. L'exigence 1.2.2 (« la gravure ne peut pas
dépasser $50 \times 50 cm^{2}$ ») est cohérente avec la figure 5 et avec la course $d = 52 cm$. L'exigence
1.2.1 impose un temps de gravure maximal de $10$ minutes : avec $T = 9 min 30 s$, **l'exigence est**
**satisfaite, mais avec une marge de seulement** $5 \%$. Cette marge est faible : elle est intégralement
consommée si l'on tient compte des temps de transfert que l'énoncé propose de négliger ( $2N = 1000$
transferts, même à $10 ms$ pièce, coûteraient $10 s$). Le dimensionnement est donc juste, et toute
augmentation de $N$ (pas de gravure plus fin) ferait sortir la machine du cahier des charges.

$10 10 mm$
plaque guide

$m$ distance réellement
$m$ zone utile $50 \times 50 cm^{2}$ nécessaire pour
$52$ atteindre $Vmax$
$=_{1}$
$d$

$50 cm$ (vitesse constante exigée)
$d = 52 cm$ (course de l'axe)

**Figure 6** – Cycle de gravure d'une plaque : $N = 500$ lignes horizontales puis $500$ lignes verticales, au
pas de $1 mm$. En rouge, la distance d'accélération $d_{1} = 25 mm$ effectivement nécessaire, à comparer
aux $10 mm$ de marge portés sur la figure 5 de l'énoncé.

**Remarque** (Incohérence de l'énoncé, signalée au correcteur)**.** La figure 5 porte une marge de $10 mm$
de chaque côté de la zone utile, ce qui donne bien $d = 500 + 2 \times 10 = 520 mm$. Mais la distance
nécessaire pour atteindre $V_{max} = 1 ms^{-1}$ sous $a_{max} = 20 ms^{-2}$ vaut $d_{1} = 25 mm > 10 mm$ : avec
les valeurs de l'énoncé, la vitesse n'est pas encore constante lorsque le faisceau entre dans la zone
utile, ce qui contredit l'exigence de qualité posée en tête de partie 4. Les trois données $d = 52 cm$,
$V_{max} = 1 ms^{-1}$ et $a_{max} = 20 ms^{-2}$ ne sont donc pas simultanément compatibles avec une vitesse

constante sur toute la zone utile. Conformément à la consigne de la page de garde, on le signale et on
poursuit avec les valeurs de l'énoncé, qui conduisent à $t_{f} = 0,57 s$. La correction de conception serait
d'élargir les marges à $25 mm$ (soit $d = 55 cm$, $t_{f} = 0,60 s$, $T = 10 min$ : l'exigence 1.2.1 devient
alors tout juste limite), ou de porter $a_{max}$ à $50 ms^{-2}$ — mais l'énoncé indique que c'est justement
l'accélération qui génère les vibrations.

**Commentaire du correcteur.** Trois pièges. Le premier est de traiter le profil comme un triangle
sans vérifier que le plateau existe : la vérification $2d_{1} < d$ tient en une ligne et doit y figurer. Le
deuxième est la formule $t_{f}$ : la tentation est de retenir $t_{f} = d/V_{max}$, ce qui oublie le supplément
$V$ rne$'^{m}$ de $s^{a}$ o $t^{x}$ n$/$ én $a$ c $e^{m}$ ri $d^{a}t^{x}$ e$/V$ n $d_{m}$ u $û_{a}$ l $l_{x}$ ea,upcxaerdtqeuduiaxnespsthlearastesessxuttrera,annitls)if.taoLuitreeastlr;loeoirsnilèampceehu,etrectlhaleecropsnulturrsôlalceorfiûgptuearurexu,5neesnctacslarolivimsaalineteutrl(a $ad^{m}$ de $i^{a}$ m $N^{x}$ e $\rightarrow$ n:seio $\infty$ llne

de la zone utile et le pas de transfert de $1 mm$. Une copie qui laisse $T = 2Nt_{f}$ en littéral obtient
l'essentiel, mais ne peut pas conclure sur l'exigence 1.2.1, qui est le but de la question.
## Partie 5 — Comparaison MLS / (moteur rotatif + vis-écrou)

**Question 10**

**Stratégie.** La notion de masse équivalente est définie par l'énergie cinétique : la masse équivalente
ramenée à la pièce $(2)$ est la masse d'un solide fictif, animé de la vitesse de $(2)$, qui aurait la même
énergie cinétique que tout l'ensemble mobile. On écrit donc l'énergie cinétique de l'ensemble, on y
introduit la relation cinématique entrée-sortie du système vis-écrou, et on identifie.

**Rédaction.** Modèle et notations. On note $(1)$ l'ensemble en rotation (rotor du moteur, accouplement et vis à billes), de moment d'inertie $J_{1}$ autour de l'axe de la vis, animé de la vitesse angulaire
$\omega(t)$; $(2)$ l'ensemble en translation (écrou, chariot et miroir de découpe), de masse $m_{2}$, animé de la
vitesse $V (t) = x\dot(t)$. La vis à billes de pas $p$ (déplacement axial par tour, en $m \cdot tour^{-1}$) impose la
relation cinématique
$V = \frac{p}{2\pi} \omega$ soit $\omega = \frac{2\pi}{p} V.$

Énergie cinétique. $(1)$ est en rotation autour d'un axe fixe, $(2)$ en translation; leur énergie cinétique galiléenne totale vaut donc

$E_{c} = \frac{1}{2}J_{1} \omega^{2} + \frac{1}{2}m_{2} V^{2} = \frac{1}{2} \bigl[m_{2} + J_{1}\Bigl(\frac{2\pi}{p}\Bigr)^{2}\bigr]V^{2}.$

Par définition de la masse équivalente ramenée à $(2)$, $E_{c} \equiv \frac{1}{2} m_{eq1} V^{2}$, d'où

$m_{eq1} = m_{2} + J_{1} \bigl(\frac{2\pi}{p}\bigr)^{2} .$

$\square$

Application numérique. Les valeurs numériques de la transmission figurent sur le document réponses, qui n'est pas reproduit dans l'énoncé : on ne peut donc pas prétendre restituer la valeur du
sujet. On mène l'application numérique sur un jeu de valeurs typiques d'un tel axe, explicitement
identifié comme tel : $J_{1} \approx 3 \cdot 10^{-4} kg m^{2}$ (rotor d'un servomoteur de quelques centaines de watts,
plus la vis) et $p = 5 mm$, avec $m_{2} = 6 kg$ (masse à déplacer, exigence 1.3.1) :

$\Bigl(\frac{2\pi}{p}\Bigr)^{2} = \Bigl(\frac{6,283}{5 \cdot 10^{-3}}\Bigr)^{2} = (1257)^{2} = 1,58 \cdot 10^{6} m^{-2}, m_{eq1} \approx 6 + 3 \cdot 10^{-4} \times 1,58 \cdot 10^{6} \approx 480 kg.$

L'ordre de grandeur est le point important, et il est robuste : le terme d'inertie ramenée est deux
ordres de grandeur au-dessus de la masse utile, parce que le rapport de transmission $2\pi/p$ est élevé
et qu'il intervient au carré.

**(a) moteur rotatif + vis-écrou à billes (b) moteur linéaire synchrone**

$\omega, J1$

chariot $(2) V$ miroir $(2) V$
induit $(1)$
M écrou inducteur (aimants) — fixe

$meq1 = m2 + J1^{\bigl(}\frac{2\pi}{p}^{\bigr)^{2}} \approx 480 kg meq2 = m1 + m2 = 10 kg$

**Figure 7** – Les deux architectures comparées. La transmission vis-écrou insère un rapport de réduction $2\pi/p$ entre le moteur et la charge : l'inertie du rotor est ramenée à la translation multipliée
par le carré de ce rapport. Le MLS attaque la charge en prise directe : aucune inertie n'est amplifiée.

**Commentaire du correcteur.** Le piège majeur est le carré : écrire $m_{eq1} = m_{2} + J_{1} (2\pi/p)$ est
faux dimensionnellement — un contrôle d'homogénéité suffit à s'en apercevoir, $J_{1}$ étant en $kg m^{2}$ et
$(2\pi/p)^{2}$ en $m^{-2}$. Deuxième piège : confondre le pas $p$ (en mètres par tour) avec le rayon, ou oublier le
$2\pi$. Point de vigilance : la question demande d'« expliciter la démarche », c'est-à-dire d'énoncer que
l'on égale les énergies cinétiques et de préciser la relation cinématique employée; poser directement
la formule finale, même juste, ne répond pas à la question posée.

**Question 11**

**Stratégie.** Même démarche énergétique, mais la cinématique est ici triviale : $(2)$ est encastré sur
$(1)$, il n'y a plus aucune pièce en rotation, donc plus aucun rapport de transmission.

**Rédaction.** L'induit $(1)$ et le miroir $(2)$ forment un ensemble rigide en translation par rapport au
carter : tous leurs points ont la même vitesse $V\vec = x\dot X\vec$ . L'énergie cinétique de l'ensemble vaut donc

$E_{c} = \frac{1}{2}m_{1}x\dot^{2} + \frac{1}{2}m_{2}x\dot^{2} = \frac{1}{2}(m_{1} + m_{2})x\dot^{2},$

et par identification avec $\frac{1}{2}m_{eq2}x\dot^{2}$ :

$m_{eq2} = m_{1} + m_{2} = 4 + 6 = 10 kg .$

Aucun terme d'inertie de rotation n'intervient : le MLS ne comporte, comme l'indique l'Annexe 2, aucune pièce en mouvement de rotation, donc aucune matrice d'inertie n'est à utiliser — c'est d'ailleurs
pourquoi l'énoncé peut laisser les $[I(G_{i},i)]$ sous forme littérale sans en donner les coefficients. $\square$

**Commentaire du correcteur.** Question courte, mais que l'on peut rater en cherchant compliqué :
les matrices d'inertie données en Annexe 4 sont là pour la partie 6.1 (et, on le verra, elles n'y servent
finalement pas non plus, le mouvement étant une translation). Point de vigilance : justifier que les
deux solides ont la même vitesse parce que $(2)$ est encastré sur $(1)$; c'est cette phrase qui distingue
la réponse démontrée de la réponse devinée.

**Question 12**

**Stratégie.** On compare les deux masses équivalentes à effort moteur donné, en raisonnant sur
l'accélération atteignable, puis on relit les exigences 1.3.1 et 1.3.2.

**Rédaction.** On a $m_{eq1} \approx 480 kg$ contre $m_{eq2} = 10 kg$, soit un rapport de l'ordre de $50$. Trois
conséquences.
Dynamique (exigence 1.3.2 : $a_{max} = 20 ms^{-2}$, $V_{max} = 1 ms^{-1}$). À force motrice donnée,
l'accélération $x\ddot = F/m_{eq}$ est inversement proportionnelle à la masse équivalente : la solution MLS
permet une accélération environ cinquante fois supérieure, ou, ce qui revient au même, d'atteindre
les $20 ms^{-2}$ demandés avec un actionneur cinquante fois moins sollicité. C'est directement l'exigence
1.3.2.
Masse à déplacer (exigence 1.3.1 : $6 kg$ en translation). La masse utile est le miroir, $m_{2} = 6 kg$.
La solution vis-écrou lui ajoute environ $474 kg$ d'inertie fictive : l'actionneur passe l'essentiel de son
effort à accélérer sa propre transmission. La solution MLS n'ajoute que les $4 kg$ de l'induit, soit un
rendement dynamique $m_{2}/m_{eq} = 60 \%$ contre $1,3 \%$.
Autres avantages qualitatifs. L'attaque directe supprime le jeu de la transmission, l'usure, le
glissement, et les modes de torsion de la vis — l'énoncé signale d'ailleurs lui-même le risque vibratoire
du dispositif vis-écrou aux vitesses visées. La précision de positionnement (exigence 1.1) n'est plus
dégradée par une chaîne de transmission entre le moteur et la charge. $\square$

Conclusion. Le choix du moteur linéaire synchrone est pleinement justifié : il minimise la masse
équivalente et supprime les éléments de transmission, ce qui satisfait simultanément les exigences
1.3.1 et 1.3.2.

**Commentaire du correcteur.** La question dit « conclure qualitativement » : c'est une invitation
à comparer, pas à recalculer. Le piège est de se contenter de « $m_{eq2}$ est plus petit, donc c'est mieux »
sans dire en quoi : le lien $x\ddot = F/m_{eq}$ doit être écrit, car c'est lui qui relie la masse équivalente
aux grandeurs du cahier des charges. Point de vigilance : ne pas oublier de citer les deux exigences
nommées dans l'intitulé — une conclusion qui ne renvoie pas au cahier des charges ne répond qu'à
moitié.
## Partie 6 — Modélisation et dimensionnement du MLS

**Question 13**

**Stratégie.** On veut une relation entre la force motrice et l'accélération : on applique le théorème
de la résultante dynamique en projection sur $X\vec$ à l'ensemble mobile. Le choix de l'ensemble isolé
est décisif : en isolant $\Sigma = (1 + 2)$ tout entier, l'action intérieure d'encastrement entre $(1)$ et $(2)$
disparaît du bilan, et la liaison supposée parfaite ne transmet rien suivant $X\vec$ .

**Rédaction.** Système isolé. $\Sigma = \{(1)$ induit $X\}\cup\{(2)$ miroir de découpe $\}$, de masse $m = m_{1}+m_{2}$.
Hypothèses. $R(O,X\vec ,Y\vec ,Z\vec)$ est supposé galiléen (donnée de l'Annexe 4); les solides sont indéfor-
mables et de masse constante; la liaison glissière $0/1$ est supposée parfaite, donc sans frottement, ce
qui annule sa composante d'effort suivant la direction de glissement $X\vec$ ; $(2)$ est encastré sur $(1)$, donc
$\Sigma$ est en **translation rectiligne** de direction $X\vec$ par rapport à $R$ : tous ses points ont l'accélération
$x\ddot(t)X\vec$ , et son centre d'inertie $G$ aussi.

Bilan des actions mécaniques extérieures à $\Sigma$.
— la pesanteur : résultante $-mg Z\vec$ ;
— le guidage : $\{T_{0\rightarrow1}\}$, de résultante $R\vec_{0\rightarrow1} = X_{01}X\vec + Y_{01}Y\vec + Z_{01}Z\vec$ ;

— le moteur : $\{T_{Moteur\rightarrow1}\}$, de résultante $F_{m} X\vec$ .

L'action de $(1)$ sur $(2)$ est intérieure à $\Sigma$ : elle n'apparaît pas.
Théorème de la résultante dynamique appliqué à $\Sigma$ dans $R$ galiléen, projeté sur $X\vec$ :

$mx\ddot(t) = F_{m} + X_{01} - mg (Z\vec \cdot X\vec )$ avec $X_{01} = 0$ (glissière parfaite)$,$
$\{ =\}\{_{0} \}$

d'où la loi de mouvement
$F_{m}(t) = (m_{1} + m_{2}) \frac{d^{2}x}{dt^{2}}(t) .$

$\square$

miroir $(2)$
$\{T \}$ réduit en $M G^{2}$
$0^{\rightarrow1} -G-_{1}-G\rightarrow_{2} = aZ\vec - bY\vec m2 = 6$ kg $Z\vec$

induit $X (1)$, $m1 = 4$ kg $G$
$-mg Z\vec -Y\vec$
$M \frac{G1}{-M--G\rightarrow = -lY\vec} X^{\vec} s^{ortant}$
$1 Fm X\vec$ (sortant)

carter $(0)$, rail $X$
$c = 160$ mm (porte-à-faux de $G$)

**Figure 8** – Paramétrage de l'axe $X$, vu dans le plan vertical $(Y\vec ,Z\vec)$ : $X\vec$ (direction du mouvement
et de $F_{m}$) sort de la feuille, $-Y\vec$ est porté vers la droite et $Z\vec$ vers le haut. $G$, centre d'inertie de
$\Sigma = (1 + 2)$, est en porte-à-faux de $c = 160 mm$ suivant $-Y\vec$ par rapport au point de guidage $M$ :
c'est ce bras de levier qui, avec le poids, produira $L_{01}$ à la question 16.

**C** érics **o** rqi **m** ruee **m** udn **e**'ye **nt** ps **a** eec **i** r **r** od **e** nred **d** eu **u** né **c** qs **o** uig **r** an **r** tei **e** o **c** en **t** s **e** tp **u** roé **r** ue**.** rl. $($ P $2$ L$)$ oe,inpettièdlgeeesvecisogtmildab'niisncoeelre:rl—a $(1$ qc$)$ u'seeessuttilfoa:niisldafebamuleta,namldoaerissexfdapeilruiecxiatfepompisaerpnaltuîtdsr'eelox $\{$ np $T$ g $l^{2}i^{\rightarrow}$ ceit $t^{1}$ e $\}$ ler,

l'ensemble isolé, le théorème utilisé et les hypothèses; la mention « glissière parfaite $\Rightarrow X_{01} = 0$ »
est celle qui rapporte, car c'est elle qui permet de conclure. Ne pas oublier de justifier que $\Sigma$ est en
translation : sans cela, on ne peut pas affirmer que l'accélération de $G$ vaut $x\ddot X\vec$ .

**Question 14**

**Stratégie.** La force est proportionnelle à l'accélération : elle est donc maximale là où l'accélération
l'est, c'est-à-dire pendant les phases transitoires du trapèze. On identifie l'intervalle, on applique la
relation de la question 13, puis on compare à la donnée constructeur.

**Rédaction.** D'après le profil d'accélération tracé à la question 8, $x\ddot$ ne prend que trois valeurs :
$+a_{max}$ sur la phase 1–2, $0$ sur la phase 2–3, et $-a_{max}$ sur la phase 3–4. La force motrice est donc
maximale en valeur absolue sur les phases d'accélération et de décélération, c'est-à-dire sur

$t \in [0, t_{1}]$ avec $t_{1} = \frac{V_{max}}{a_{max}} = 0,05 s$ (et symétriquement $t \in [t_{2},t_{f}]).$

D'après la question 13 :

$F_{m} = (m_{1} + m_{2})a_{max} = 10 \times 20 = 200 N$

(et $F_{m} = -200 N$ en décélération; $F_{m} = 0$ pendant l'usinage à vitesse constante, la liaison étant
supposée parfaite). $\square$

Conclusion vis-à-vis de l'exigence 1.3.2. La documentation constructeur donne $F_{m-max} = 1000 N$.
Le taux d'utilisation est $200/1000 = 20 \%$ : le moteur est capable de produire cet effort avec
un coefficient de sécurité de $5$. L'exigence 1.3.2 est **largement satisfaite** du point de vue de la
force motrice. Le courant correspondant, avec le coefficient de conversion $A = 50 NA^{-1}$, vaut
$i_{2} = F_{m}/A = 200/50 = 4 A$ — valeur qui resservira en partie 7.

**Remarque.** La marge est en réalité un peu moindre que $5$ : le modèle de la question 13 néglige les
frottements du guidage, identifiés en partie 6.2 à $F_{f} = aV +b$ avec $a = 1,2 Nsm^{-1}$ et $b = 1,1 N$. En
fin d'accélération ( $V = V_{max}$), il faudrait $F_{m} = 200 + 1,2 \times 1 + 1,1 = 202,3 N$, soit $1,2 \%$ de plus.
La conclusion est inchangée.

**Commentaire du correcteur.** L'intitulé demande de justifier la phase retenue : répondre « pendd $F$ aonntn $=$ elr'a $m$ cl'c $a$ inéltéerravt $+$ ailol $m$ ne $g$ » $[0$ e$;$ sn $0$ a$,$ n $0$ cs $5$ rody $s$ i$]$ ar,enltapiqosusue'riqlluafaouimt(op«itaivrécaeidneqcruleeale $Fq^{m}$ upeos $\propto$ itdios $x$ n $\ddot$ ».e—Ptoqilnuetemd $\vert x$ o $\ddot$ eu $\vert$ vvyeigmeilseatnntcmeeasx:timnheoarlpi)z,aosenttéacslra,inrlees

$m max$
poids est suivant $-Z\vec$ et n'intervient pas dans la projection sur $X\vec$ . Il interviendra, en revanche, dans
le torseur de guidage (question 16), et c'est justement toute la subtilité de l'enchaînement.

**Question 15**

**Stratégie.** Question de cours : la forme du torseur des actions mécaniques transmissibles par une
liaison parfaite se lit sur le torseur cinématique de cette liaison, par la condition de puissance nulle
(les inconnues d'effort sont « duales » des degrés de liberté bloqués).

**Rédaction.** La liaison $0/1$ est une glissière de direction $X\vec$ . Son seul degré de liberté est la translation suivant $X\vec$ ; son torseur cinématique s'écrit $\{V_{1/0}\} = \{\vec0; x\dot X\vec \}$. La liaison étant supposée
parfaite, la puissance des inter-efforts est nulle pour tout mouvement compatible :

$P = \{T_{0\rightarrow1}\} \otimes \{V_{1/0}\} = R\vec_{0\rightarrow1} \cdot x\dot X\vec = X_{01} x\dot = 0 \forall x\dot =\Rightarrow X_{01} = 0.$

Il reste cinq inconnues statiques :

$\{T_{0\rightarrow1}\} = \Bigl\{ R\vec\vec_{0\rightarrow1} = 0 \cdot X\vec +\vec Y_{01} Y\vec + Z\vec_{01} Z\vec \vec \Bigr\}$

$M_{M,0\rightarrow1} = L_{01} X + M_{01} Y + N_{01} Z M$

$\square$

Contrôle de cohérence. Une liaison parfaite vérifie $($ degrés de liberté$)+($ inconnues statiques$) = 6$ :
ici $1 + 5 = 6$. C'est aussi le décompte utilisé en question 2 pour l'hyperstatisme.

**Commentaire du correcteur.** Erreur probable : annuler $L_{01}$ (le moment autour de $X\vec$ ) en pensant
que « l'axe de la glissière est $X\vec$ donc le moment autour de $X\vec$ est libre ». C'est le raisonnement valable
pour un pivot d'axe $X\vec$ : une glissière bloque au contraire les trois rotations. Point de vigilance :
préciser le point de réduction ( $M$, comme demandé); un torseur écrit sans point de réduction n'a
pas de sens, et la suite (question 16) exploite précisément ce choix.

**Question 16**

**Stratégie.** Cinq inconnues restent : on écrit les cinq équations manquantes du principe fondamental de la dynamique appliqué à $\Sigma = (1+2)$, à savoir les projections de la résultante sur $Y\vec$ et $Z\vec$, et les

trois projections du moment dynamique au point $M$. Le point clé est le calcul du torseur dynamique :
$\Sigma$ étant en translation, son moment dynamique au centre d'inertie est nul, et l'on transporte en $M$
par la formule des torseurs. C'est ce qui rend les matrices d'inertie de l'Annexe 4 inutiles.

**R** $b)$ **é** $Y\vec$ **da** $+$ **c** $a$ **ti** $Z$ **o** $\vec$ **n**, **.** d'oCùepnatrrebadr'iynceernttierede $\Sigma$. Avec $-M--G\rightarrow_{1} = -l Y\vec$ et $-G-_{1}-G\rightarrow_{2} = aZ\vec - bY\vec$ , on a $-M--G\rightarrow_{2} = -(l +$

$--\rightarrow ---\rightarrow ---\rightarrow \vec \vec$
$MG = \frac{m_{1}MG_{1} + m_{2}MG_{2}}{m_{1} + m_{2}} = - \frac{m_{1}l + m_{2}(l + b)}{m} Y + \frac{m_{2}a}{m} Z, m = m_{1} + m_{2}.$

$\{ \}\{ \} \{\}\{\}$
$\equiv c \equiv e$

Torseur dynamique de $\Sigma$ dans $R$. $\Sigma$ est en translation ctiligne : son vecteur rotation est nul,
donc son moment cinétique au centre d'inertie $\vec{\sigma}(G,\Sigma/R) =^{\frac{re}{I}}(G,\Sigma)\cdot\vec0 = \vec0$, et par suite $\vec\delta(G,\Sigma/R) =$

$\frac{d\vec\sigma(G)}{dt} = \vec0$. La résultante dynamique vaut $m\vec{a}(G) = mx\ddot X\vec$ . Par transport du champ de moments

d'un torseur,
$\vec\delta(M,\Sigma/R) = \vec\delta(G,\Sigma/R) + -M-\rightarrow G \wedge m\vec{a}(G) = (-cY\vec + eZ\vec) \wedge mx\ddot X\vec = mx\ddot\bigl(eY\vec + cZ\vec\bigr),$

en utilisant $Y\vec \wedge X\vec = -Z\vec$ et $Z\vec \wedge X\vec = Y\vec$ .

Moments des actions extérieures au point $M$.
pesanteur : $--M--\rightarrow-G\rightarrow\wedge (-mg Z\vec) = (-cY\vec ) \wedge (-mg Z\vec) = cmg X\vec ;$

moteur : $MG_{1} \wedge (F_{m} X\vec ) = (-l Y\vec ) \wedge (F_{m} X\vec ) = l F_{m} Z\vec;$

guidage : $L_{01}X\vec + M_{01}Y\vec + N_{01}Z\vec.$

Théorème de la résultante dynamique sur $Y\vec$ et $Z\vec$ :

$0 = Y_{01} =\Rightarrow Y_{01} = 0 , 0 = Z_{01} - mg =\Rightarrow Z_{01} = (m_{1} + m_{2})g .$

Théorème du moment dynamique en $M$, projeté sur les trois axes :

$X\vec : L_{01} + cmg = 0 =\Rightarrow \frac{L = -g (m + m_{2})l + m_{2} b}{;}\bigl[ \bigr] ;$
$\frac{01 1}{M = m ax\ddot(t)}$
$Y\vec : M_{01} = mx\ddot e =\Rightarrow$
$\frac{01 2}{N_{01} = m_{2} bx\ddot(t)}$
$Z\vec : N_{01} + l F_{m} = mx\ddot c =\Rightarrow .$

Pour la dernière ligne on a utilisé $F_{m} = mx\ddot$ (question 13) et $mc-ml = m_{1}l+m_{2}l+m_{2}b-(m_{1}+m_{2})l =$
$m_{2}b$; de même $mc = (m_{1} + m_{2})l + m_{2}b$ pour $L_{01}$. $\square$

Lecture physique. Les trois résultats non nuls s'interprètent immédiatement : $Z_{01}$ porte le poids
de l'ensemble; $L_{01}$ est le moment de renversement dû au porte-à-faux statique du centre d'inertie
par rapport au guidage (il ne dépend pas du mouvement); $M_{01}$ et $N_{01}$ sont au contraire purement
dynamiques, proportionnels à l'accélération, et ne font intervenir que le miroir : c'est son excentration
$(a,b)$ par rapport à la ligne d'action de la force motrice qui crée ces moments. Un miroir centré sur
$G_{1}$ ( $a = b = 0$) les annulerait.

**Commentaire du correcteur.** C'est la question la plus discriminante du sujet. Trois pièges. (i)
Chercher à utiliser les matrices d'inertie $[I(G_{i},i)]$ de l'Annexe 4 : elles sont fournies pour tester la
maîtrise du cours, mais le mouvement étant une translation, $\vec{\sigma}(G) = \vec0$ et elles ne servent pas — le
dire explicitement est un signe de compréhension. (ii) Écrire le moment dynamique en $M$ comme
$\vec\delta(M) = \vec0$ « puisque le mouvement est une translation » : c'est vrai en $G$ seulement, le transport

ajoute le terme $-M-\rightarrow G\wedge m\vec{a}-(-G\rightarrow)$, qu $\vec$ i est juste$-$ m$-\rightarrow$ ent l' $\vec$ origine de $M_{01}$ et $N_{01}$. (iii) Se tromper de sens dans

la formule de transport ( $MG \wedge R$ et non $GM \wedge R$) ou dans les produits vectoriels de la base. Point
de vigilance : vérifier l'homogénéité de chaque résultat ( $L_{01}$ en $Nm$, indépendant du temps; $M_{01}$,
$N_{01}$ proportionnels à $x\ddot$) et contrôler le cas particulier $x\ddot = 0$, qui doit redonner un simple problème
de statique.

**Question 17**

**Stratégie.** On applique les expressions de la question 16 à la phase la plus sévère du profil. Comme
r $La_{0}t_{1}$ ioent e $Zt_{0}e_{1}$ nsodnétcéilnédraéptieonnd.ants du mouvement, la sévérité ne se joue que sur $\vert x\ddot\vert$, maximal en accélé-

**R** po **é** u **d** r **a** $\vert$ **c** $x\ddot$ **t** $\vert$ **i** $=$ **on** $a$**.** Ph $=$ as $2$ e $0$ la $m$ p $sl_{-}u_{2}$ s,cco'nesttr-aàig-dniarnetseu.r $\vert M$ l $a_{0}p_{1}\vert$ heatse $\vert Nd_{0}$' $a_{1}$ c $\vert$ cséolnétraptrioonpo $t$ r $\in$ tio $[$ n $0;$ n $0$ e$,$ l $0$ s $5$ à $s\vert]x\ddot$ o $\vert$,udsounrclampaxhiamseaudxe
$max$
décélération $t \in [t_{2};t_{f}] = [0,52;0,57 s]$ : les deux sont également sévères en valeur absolue, seuls les
signes changent. On retient $x\ddot = +20 ms^{-2}$. Avec $g = 9,81 ms^{-2}$ :

Composante Expression Valeur Limite constructeur Taux d'utilisation

$Y_{01} 0 0 1 kN 0 \%$
$Z_{01} (m_{1} + m_{2})g 98,1 N 1 kN 9,8 \%$
$L_{01} -g[(m_{1} + m_{2})l + m_{2}b] -15,7 Nm 20 Nm 78 \%$
$M_{01} m_{2} ax\ddot 8,4 Nm 80 Nm 10,5 \%$
$N_{01} m_{2} bx\ddot 12 Nm 80 Nm 15 \%$

Détail des applications numériques :

$Z_{01} = (4 + 6) \times\bigl[9,81 = 98,1 N; \bigr]$
$L_{01} = -9,81 \times 10 \times 0,100 + 6 \times 0,100 = -9,81 \times 1,6 = -15,7 Nm;$
$M_{01} = 6 \times 0,070 \times 20 = 8,4 Nm;$
$N_{01} = 6 \times 0,100 \times 20 = 12 Nm.$

Toutes les composantes respectent les limites du constructeur. $\square$

Conclusion vis-à-vis de l'exigence 1.3.2. Le guidage intégré au moteur supporte les efforts de
l'application : l'exigence 1.3.2 est satisfaite. Mais le dimensionnement n'est pas homogène — le
taux d'utilisation est de $10$ à $15 \%$ sur quatre composantes et de $78 \%$ sur $L_{01}$. Le facteur limitant
n'est donc pas la dynamique (que l'énoncé met en avant) mais le **porte-à-faux statique** : c'est le
poids de l'ensemble, déporté de $c = 160 mm$ du point de guidage, qui consomme la marge. Deux
conséquences de conception : la durée de vie annoncée ( $100000 km$) est celle qui correspond à cette
charge, et toute augmentation de la masse du miroir ou de son déport ferait sortir le guidage de sa
plage admissible bien avant que le moteur ne sature en force. La voie d'amélioration naturelle est de
rapprocher $G$ du guidage (réduire $l$ et $b$), non d'augmenter la puissance du moteur.

**Commentaire du correcteur.** Piège de méthode : chercher la phase la plus contraignante en
regardant la vitesse (le plateau, où $V = V_{max}$) alors que toutes les composantes du torseur dépendent
de l'accélération ou de rien du tout. Piège de calcul : oublier de convertir $l$, $a$, $b$ en mètres ( $100 mm$,
pas $100 m$) — l'erreur d'un facteur $1000$ sur $L_{01}$ est facile à détecter par comparaison à la limite. Point
de vigilance : la conclusion attendue n'est pas « tout passe » mais l'analyse du taux d'utilisation,
seule capable de dire quelle grandeur dimensionne réellement le guidage.

**Question 18**

**Stratégie.** On identifie une méthode d'ajustement de modèle sur des données expérimentales. Le
vocabulaire attendu est celui du programme : régression linéaire, apprentissage supervisé, fonction
coût, conditions d'optimalité du premier ordre.

**Rédaction.** Nom de la méthode. La recherche du couple $(a,b)$ minimisant la somme des carrés des
écarts entre le modèle affine $y(V ) = aV + b$ et les mesures est la **méthode des moindres carrés**,
ici appliquée à une **régression linéaire monovariable** (une seule variable explicative, la vitesse
$V$ ).
Type d'apprentissage. Il s'agit d'un **apprentissage supervisé** : chaque donnée d'entrée $V_{i}$ est
fournie avec la « réponse attendue » $F_{fi}$ mesurée; le modèle est ajusté pour reproduire ces étiquettes.
(Un apprentissage non supervisé travaillerait sur des $V_{i}$ seuls, sans mesure associée, pour en dégager
une structure.)
Nom de $J$. $J(a,b)$ est la **fonction coût** (ou fonction objectif, ou fonction d'erreur quadratique) :
c'est la somme des carrés des résidus, $J(a,b) = \sum_{i=1}^{n} e_{i}^{2}$.

Signification des équations (1) et (2). Ce sont les **conditions d'optimalité du premier ordre** :
elles expriment l'annulation des deux dérivées partielles, c'est-à-dire du gradient de $J$. Elles caractérisent les points critiques de $J$ sur $\mathbb{R}^{2}$, qui est un ouvert. Ici $J$ est une fonction polynomiale du
second degré en $(a,b)$, à partie quadratique positive : elle est convexe et tend vers $+\infty$ à l'infini,
donc l'unique point critique est son **minimum global**. Annuler le gradient revient exactement à
minimiser l'erreur.
Expression de l'écart. L'écart en un point de mesure est la différence entre la valeur mesurée et
la valeur prédite par le modèle :

$e_{i} = F_{fi} - y(V_{i}) = F_{fi} - \bigl(aV_{i} + b\bigr) , i \in \left[1,n\right].$

(Le signe est sans importance puisque $e_{i}$ est élevé au carré : la convention opposée $e_{i} = aV_{i} +b-F_{fi}$
conduit au même système.) $\square$

$Ff (N) n$
$J(a,b) = \sum_{i=1}^{2}e_{i}$ : somme des carrés des segments rouges

$y(V ) = aV + b$
$Ffi$
$ei$

$b$

$Vi V (ms^{-1})$

**Figure 9** – Régression linéaire aux moindres carrés du relevé $(V_{i},F_{fi})$ : on ajuste la droite qui
minimise la somme des carrés des écarts verticaux $e_{i}$ (mesure moins modèle).

**Commentaire du correcteur.** Trois vigilances. D'abord le vocabulaire : « moindres carrés » et
« apprentissage supervisé » sont explicitement au programme de PSI depuis la réforme, et la question
ne demande rien d'autre que de les nommer correctement. Ensuite, dire que (1) et (2) sont « les
dérivées partielles nulles » est exact mais court : ce qui est attendu, c'est de dire que cela caractérise
le minimum, et de justifier que ce point critique est un minimum (convexité) — sans quoi on n'a
montré que la stationnarité. Enfin, l'écart $e_{i}$ se mesure verticalement (erreur sur $F_{f}$ à $V$ donné), et
non orthogonalement à la droite : c'est ce qui rend le système linéaire en $(a,b)$.

**Question 19**

**Stratégie.** On dérive $J$ terme à terme — somme finie, donc aucune justification d'interversion n'est
requise — et l'on range les deux équations obtenues sous forme matricielle en isolant les coefficients
de $a$ et $b$.

**R** de **é** c **d** l **a** as **c** s **t** e **io** $\mathcal{C}n_{\infty}$**.** suArve $\mathbb{R}c_{2}$, $e_{i}$ et $=$ l' $F$ o $n_{fi}$ d$-$ ér $a$ iv $Ve_{i}$ s$-$ ou $b$ selte $J$ si $($ g $a$ n$,$ e $b)$ so $=$ m $\sum_{i=1}^{n}$ me (so $\bigl(Fm_{f}m_{i}-$ e fi $a$ n $Vi_{i}$ e$-$) : $b\bigr)^{2}$, $J$ est polynomiale donc

$\frac{\partial J}{\partial a}(a,b) = \sum_{i=1}^{n}2\bigl(F_{fi} - aV_{i} - b\bigr) \times (-V_{i}) = 0 \Leftarrow\Rightarrow a\sum_{i=1}^{2}^{n}V_{i} + b\sum_{i=1}^{n}V_{i} = \sum_{i=1}^{n}V_{i}F_{fi};$

$\frac{\partial J}{\partial b}(a,b) = \sum_{i=1}^{n}2\bigl(F_{fi} - aV_{i} - b\bigr) \times (-1) = 0 \Leftarrow\Rightarrow a\sum_{i=1}^{n}V_{i} + bn = \sum_{i=1}^{n}F_{fi}.$

Le système s'écrit donc sous la forme demandée avec

$A_{11} = \sum_{i=1}^{2}V_{i} , A_{12} = \sum_{i=1}^{n}V_{i}, C_{1} = \sum_{i=1}^{n}V_{i} F_{fi}, A_{21} = \sum_{i=1}^{n}V_{i}, A_{22} = n, C_{2} = \sum_{i=1}^{n}F_{fi}.$
$n$

**Remarque.** La matrice $\bigl(AA_{21}^{11} AA_{22}^{12}\bigr)$ est symétrique ( $A_{12} = A_{21}$) : ce n'est pas un hasard, c'est l $\square$ a

matrice hessienne de $J$ (à un facteur $2$ près), donc symétrique par le théorème de Schwarz. C'est un
bon contrôle de calcul.

**Commentaire du correcteur.** Le piège est le facteur $2$ issu de la dérivation du carré, et surtout
le signe $(-V_{i})$ et $(-1)$ venant de la dérivation de $e_{i}$ : c'est là qu'un signe se perd le plus facilement,
ce qui inverse les seconds membres. Point de vigilance : le facteur $2$ se simplifie de part et d'autre,
mais il faut l'écrire avant de le simplifier; et l'on gagne à vérifier la symétrie $A_{12} = A_{21}$, qui détecte
immédiatement une erreur.

**Question 20**

**Stratégie.** Système linéaire $2 \times 2$ : on le résout par la règle de Cramer, après avoir vérifié que le
déterminant est non nul — c'est le cas dégénéré à traiter avant tout, et il a ici une interprétation
expérimentale.

**Rédaction.** Cas dégénéré. Le déterminant vaut
$\Delta = A_{11}A_{22} - A_{12}A_{21} = n\sum_{i=1}^{2}^{n}V_{i} - \Bigl(\sum_{i=1}^{n}V_{i}\Bigr)^{2}.$

L'inégalité de Cauchy-Schwarz appliquée aux vecteurs $(V_{1},...,V_{n})$ et $(1,...,1)$ de $\mathbb{R}^{n}$ donne
te $\bigl($ os $\sum$ tus **s** $V$ **t** $l^{i}$ **r** e $\bigr)$ **i** $s^{2}$ **ct** $V\leq e_{i}$ es $n$ ot $\sum$ n $\Delta$ t $V$ é $>^{i}g^{2}$ a, $0$ ua:xv.leecLseéygsrateèllimetvéeéseiesxetptdésereiumClreeamnmteaenlrt,csoliamlseposolurdtteaiuonxnt vepexlcuiststeieeuuresrtsseovsntitteuscnsoieqlsiundeé.iasitriensc,tce'se,stl'-iàn-édgiarelitséi

Résolution. Par les formules de Cramer :
$n\sum^{n}V_{i}F_{fi} - \sum^{n}V_{i} \sum^{n}F_{fi}$

$a = \frac{C_{1}A_{22} - C_{2}A_{12}}{\Delta} = \frac{i=1 i=1 i=1}{n n 2}\Bigl( \Bigr) ,$

$n\sum_{i=1}^{2}V_{i} - \sum_{i=1}V_{i}$

$\sum^{2}V_{i} \sum^{n}F_{fi} - \sum^{n}V_{i} \sum^{n}V_{i}F_{fi}$
$n$

$b = \frac{A_{11}C_{2} - A_{21}C_{1}}{\Delta} = \frac{i=1 i=1 i=1 i=1}{n n 2}\Bigl( \Bigr) .$

$n\sum_{i=1}^{2}V_{i} - \sum_{i=1}V_{i}$

$\square$
Formes équivalentes. En introduisant les moyennes $\bar{V} = \frac{1}{n} \sum V_{i}$ et $\bar{F} = \frac{1}{n} \sum F_{fi}$, on retrouve les
expressions usuelles

$\bar \bar$
$a = \frac{\sum_{i}(V_{i} - V )(F_{fi} - F)}{\sum (V_{i} - V\bar)^{2}} = \frac{cov(V,F_{f})}{var(V )}, b = \bar{F} - a\bar{V},$

$i$
qui montrent que la droite de régression passe par le point moyen $(\bar{V},\bar{F})$ — contrôle graphique
commode. L'estimation numérique fournie par l'énoncé donne $a = 1,2 Nsm^{-1}$ et $b = 1,1 N$.

**Commentaire du correcteur.** Piège principal : résoudre sans vérifier $\Delta /= 0$. La vérification
n'est pas un ornement — c'est elle qui explique pourquoi il faut relever plusieurs vitesses distinctes,
et le rapprochement avec Cauchy-Schwarz est la justification propre. Point de vigilance : ne pas
confondre les indices dans $\sum V_{i} \sum F_{fi}$ (produit de deux sommes) et $\sum V_{i}F_{fi}$ (somme de produits);
la confusion est facile et elle est invisible si l'on n'écrit pas les indices.

**Question 21**

**Stratégie.** Il faut choisir, parmi des modèles de simulation, celui qui est compatible avec le résultat
expérimental $F_{f} = aV + b$. On analyse séparément les deux termes : celui en $V$ (linéaire, donc
intégrable dans la fonction de transfert) et le terme constant $b$ (non linéaire, car il change de signe
avec la vitesse, donc à traiter comme une perturbation).

**Rédaction.** Lecture de l'essai. L'identification n'a été menée que pour $V > 0$. Physiquement, une
force de frottement s'oppose au mouvement : elle change donc de signe avec la vitesse. Le relevé se
prolonge en
$F_{f}(V ) = aV + bsgn(V ),$

somme d'un **frottement visqueux** $aV$ (loi linéaire) et d'un **frottement sec** de Coulomb $bsgn(V )$
(loi discontinue en $V = 0$). Les deux figurent au programme.

$Ff$

pente $a$
$b$ (visqueux)

$V$

$-b$
zone $V > 0$ :
discontinuité $2b$ seule mesurée
(frottement sec)

**Figure 10** – Modèle de frottement retenu dans les deux sens de mouvement : $F_{f} = aV + bsgn(V )$.
La partie grisée ( $V > 0$) est celle qu'a couverte l'essai; la partie $V < 0$ s'en déduit par symétrie
impaire.

Modèle retenu. L'équation de mouvement de l'axe, complétée par les frottements, s'écrit

$m_{eq2} \frac{dV}{dt} = F_{m} - aV - bsgn(V ).$

Le terme $bsgn(V )$ n'est pas linéaire : il ne peut pas figurer dans une fonction de transfert. On retient
donc le modèle qui **intègre le frottement visqueux dans la fonction de transfert** et **traite**
**le frottement sec comme une perturbation d'entrée** :

$H_{me\acute c}(p) = \frac{V (p)}{F_{m}(p)} = \frac{1}{m_{eq2} p + a} = \frac{1/a}{1 + \tau_{me\acute c} p},$ perturbation $F_{pert} = bsgn(V ).$

Justification du choix. Un modèle purement inertiel $1/(m_{eq2}p)$ ignorerait la pente $a$ mesurée,
non nulle; un modèle sans perturbation ignorerait l'ordonnée à l'origine $b$, non nulle non plus, et
conduirait à sous-estimer l'erreur statique de l'asservissement. Seul le modèle « premier ordre $+$
perturbation constante par morceaux » restitue les deux coefficients identifiés.
Identification des paramètres.

$m_{eq2} = 10 kg$ (question 11)$, a = 1,2 Nsm^{-1}, b = 1,1 N,$

gain statique $K_{me\acute c} = \frac{1}{a} = 0,83 ms^{-1} N^{-1}, \tau_{me\acute c} = \frac{m_{eq2}}{a} = \frac{10}{1,2} = 8,3 s.$

$\square$

**Remarque.** La constante de temps mécanique $\tau_{me\acute c} = 8,3 s$ est énorme devant les temps de cycle
( $t_{f} = 0,57 s$) : sans asservissement, l'axe se comporte en pratique comme un intégrateur pur. C'est
cette constante de temps que le correcteur proportionnel intégral de la partie 8 va compenser, et
c'est ce qui explique la valeur $c = A/m_{eq2} = 5 ms^{-2} A^{-1}$ du schéma-bloc simplifié.

**Commentaire du correcteur.** Le piège est de vouloir absolument tout mettre dans la fonction
de transfert, en écrivant par exemple $H = 1/(mp + a)$ avec un gain corrigé pour « tenir compte de
$b$ ». Un terme constant n'est pas linéaire au sens des systèmes : il se modélise comme une entrée
additionnelle, exactement comme la force électromotrice $E_{2}$ dans la boucle de courant de l'Annexe 5.
Point de vigilance : la question demande d'identifier les paramètres du modèle retenu, donc de donner
des valeurs numériques avec leurs unités; c'est aussi l'occasion de vérifier que $\tau_{me\acute c}$ est bien homogène
à un temps ( $kg/(Nsm^{-1}) = s$).
## Partie 7 — Comportement électromécanique du MLS et pilotage en
## couple

**Question 22**

**Stratégie.** Tout est dans l'Annexe 5 : il suffit de reporter les expressions des flux dans celles des
forces, puis de former la différence $F_{m} = F_{2} - F_{1}$. L' hypothèse de pôles lisses ( $L_{1} = L_{2} = L$) est
exactement ce qu'il faut pour que le terme croisé en $i_{1}i_{2}$ se simplifie.

**Rédaction.** D'après l'Annexe 5, avec $L_{1} = L_{2} = L$ :

$\varphi_{1}(t) = Li_{1}(t) + \Phi, \varphi_{2}(t) = Li_{2}(t),$

$F_{1}(t) = K \varphi_{2}(t)i_{1}(t) = KLi_{2}(t)i_{1}(t), F_{2}(t) = K \varphi_{1}(t)i_{2}(t) = K\bigl(Li_{1}(t) + \Phi\bigr)i_{2}(t).$

D'où
$F_{m}(t) = F_{2}(t) - F_{1}(t) = KLi_{1}i_{2} + K\Phi i_{2} - KLi_{1}i_{2} = K \Phi i_{2}(t).$

Le terme croisé complet vaut $K(L_{1}-L_{2})i_{1}i_{2}$ : c'est la force de réluctance, liée à la variation d'inductance avec la position (saillance). Elle s'annule exactement sous l'hypothèse de pôles lisses $L_{1} = L_{2}$,
qui est précisément ce que l'énoncé demande de supposer. On obtient donc

$F_{m}(t) = Ai_{2}(t)$ avec $A = K \Phi$

constante, puisque $K$ est une constante de la machine et $\Phi$ le flux constant des aimants permanents.
Numériquement, la documentation constructeur donne $A = 50 NA^{-1}$. $\square$

Interprétation. La force ne dépend plus que d'un seul courant, $i_{2}$, et elle en dépend linéairement :
le MLS se comporte exactement comme une machine à courant continu à excitation constante,
dont le couple est proportionnel au courant d'induit. C'est tout l'intérêt de la transformation de
Park évoquée par l'énoncé (résultat admis, et hors programme de PSI : on l'utilise sans chercher à
l'établir).

**Commentaire du correcteur.** Le piège est de développer sans ordre et de perdre le terme croisé,
ou d'invoquer une « symétrie » sans l'écrire : la compensation vient conjointement du signe de la
définition $F_{m} = F_{2} - F_{1}$ et de l'égalité $L_{1} = L_{2}$, et les deux doivent apparaître dans le calcul. Point
de vigilance : dire explicitement que $A = K\Phi$ est une constante — la question le demande — et que
c'est le caractère permanent des aimants qui l'assure.

**Question 23**

**Stratégie.** On écrit la puissance dissipée par effet Joule en fonction des deux courants, en imposant
la force à produire. On constate que $i_{1}$ n'intervient pas dans la force mais coûte de la puissance : le
minimum est immédiat.

**Rédaction.** Les deux machines ayant la même résistance $R$, la puissance dissipée par effet Joule
vaut
$P_{J}(t) = Ri_{1}^{2}(t) + Ri_{2}^{2}(t).$

Or, d'après la question 22, la force motrice ne dépend que de $i_{2}$ : $F_{m} = Ai_{2}$, donc produire une force
donnée $F_{m}$ impose $i_{2} = F_{m}/A$ et laisse $i_{1}$ libre. La puissance dissipée s'écrit alors

$2 2 2$
$P_{J} = Ri_{1} + R \frac{F_{m}}{A^{2}} \geq R \frac{F_{m}}{A^{2}},$

avec égalité si et seulement si $i_{1} = 0$. Le courant $i_{1}$ ne produit donc **aucune force utile** mais dissipe
de la puissance; il est pertinent de l'annuler. $\square$

Conséquences pratiques. Imposer $i_{1}(t) = 0$ maximise le rendement de la conversion, minimise
l'échauffement des enroulements (donc préserve les aimants du risque de désaimantation thermique
et le guidage des dilatations différentielles, ce qui rejoint l'exigence de précision), et minimise le
dimensionnement du variateur. C'est la commande dite « à courant direct nul », standard pour une
machine synchrone à aimants à pôles lisses.

**Commentaire du correcteur.** Piège de rédaction : conclure « donc $i_{1} = 0$ » sans avoir dit que
$i_{2}$ est imposé par la force à produire. Sans cette précision, minimiser $P_{J} = R(i_{1}^{2} + i_{2}^{2})$ conduirait
à annuler les deux courants, et donc la force : le raisonnement doit être une minimisation sous
contrainte. Point de vigilance : la question dit « à partir de l'expression de la somme des puissances
dissipées », ce qui signifie qu'il faut l'écrire explicitement avant de conclure.

**Question 24**

**Stratégie.** On écrit l'équation électrique de la machine 2 avec $i_{1} = 0$, on la transpose dans le
domaine de Laplace à conditions initiales nulles, et on identifie la fonction de transfert entre l'entrée
$U_{2} - E_{2}$ (conformément au schéma-bloc de l'Annexe 5) et la sortie $I_{2}$.

**Rédaction.** Pour la machine 2 : $u_{2} = Ri_{2} + \frac{d\varphi_{2}}{dt} + e_{2}$ avec $\varphi_{2} = Li_{2}$, soit

$u_{2}(t) = Ri_{2}(t) + L \frac{di_{2}}{dt}(t) + e_{2}(t).$

Transformée de Laplace, conditions initiales nulles : $U_{2}(p) = (R + Lp)I_{2}(p) + E_{2}(p)$, d'où, conformément au comparateur du schéma-bloc,

$H_{e\acute lec}(p) = \frac{I_{2}(p)}{U_{2}(p) - E_{2}(p)} = \frac{1}{R + Lp}.$

Sous forme canonique (gain statique en facteur, terme constant unité au dénominateur) :

$1/R$
$H_{e\acute lec}(p) = = \frac{K_{e\acute lec}}{1 + \tau_{e}p}$ avec $K_{e\acute lec} = \frac{1}{R}, \tau_{e} = \frac{L}{R}$
$1 + \frac{L}{R} p$

C'est un système du premier ordre, de gain statique $1/R$ (en $AV^{-1}$) et de constante de temps
électrique $\tau_{e} = L/R$. $\square$

Contrôle d'homogénéité. $[L]/[R] = H/\Omega = (VsA^{-1})/(V A^{-1}) = s$ : $\tau_{e}$ est bien un temps.

**Commentaire du correcteur.** Piège classique : oublier $e_{2}$ ou le placer du mauvais côté du
comparateur, ce qui donne un signe faux dans la fonction de transfert. Le schéma-bloc de l'Annexe 5
lève l'ambiguïté : $E_{2}$ entre en perturbation, après le correcteur et avant $H_{e\acute lec}$. Point de vigilance :
la « forme canonique » est demandée explicitement — écrire $1/(R + Lp)$ ne suffit pas, il faut faire
apparaître gain statique et constante de temps, seuls objets sur lesquels on peut raisonner ensuite.

**Question 25**

**Stratégie.** On identifie la structure du correcteur, puis on confronte chacune de ses actions (proportionnelle, intégrale) aux trois critères du cahier des charges de la boucle de courant. On désigne
enfin l'exigence du diagramme des exigences qu'il règle.

**Rédaction.** Le correcteur $C_{I}(p) = K_{I} \bigl(1 + \frac{1}{T_{I} p}\bigr)$ est un **correcteur proportionnel intégral**

(PI).
Justification. La fonction de transfert en boucle ouverte non corrigée, $H_{e\acute lec}(p) = \frac{1/R}{1 + \tau_{e}p}$, est

de **classe 0** : d'après le théorème de la valeur finale, l'erreur statique pour une consigne en échelon
$i_{c}(t) = I_{0} u(t)$ vaut $\epsilon_{\infty} = \frac{I_{0}}{1 + K_{BO}} /= 0$, et une perturbation en échelon (la force électromotrice $E_{2}$,

qui croît avec la vitesse et se comporte comme un échelon à chaque palier) produit elle aussi une
erreur permanente. Une correction purement proportionnelle ne peut donc satisfaire ni le critère de
précision, ni celui de robustesse : augmenter $K_{I}$ réduit l'erreur sans jamais l'annuler, au prix de la
stabilité.
L'action **intégrale** ajoute un pôle à l'origine : la boucle ouverte devient de classe 1, ce qui
**annule l'erreur statique** en réponse à un échelon de consigne et en réponse à une perturbation en

échelon — l'intégrateur étant situé en amont du point d'injection de $E_{2}$. L'action **proportionnelle**
$K_{I}$ règle, elle, la rapidité.
Exigence réglée. Ce choix règle l' **exigence 1.3.3.1** (« précision et robustesse de l'axe $X$ : erreur
statique nulle »). $\square$

**Commentaire du correcteur.** Piège : justifier le PI par la seule précision, en oubliant la robustesse vis-à-vis de la perturbation, alors que le cahier des charges de l'Annexe 5 mentionne les deux
séparément. Le point technique à ne pas manquer est la position de l'intégrateur par rapport au point
d'injection de la perturbation : c'est elle, et non la seule présence d'un intégrateur, qui garantit le
rejet. Point de vigilance : la question demande de « préciser l'exigence réglée par ce choix », donc
de citer un identifiant du diagramme d'exigences (1.3.3.1), pas seulement un mot.

**Question 26**

**Stratégie.** On exploite la compensation de pôle annoncée : le zéro du correcteur est placé sur
le pôle du procédé, ce qui réduit la boucle ouverte à un intégrateur pur. La boucle fermée d'un
intégrateur pur à retour unitaire est un premier ordre, dont on lit immédiatement les paramètres.

**Rédaction.** Compensation. Écrivons le correcteur sous forme factorisée :

$C_{I}(p) = K_{I} \frac{1 + T_{I} p}{T_{I} p}.$

Compenser la constante de temps électrique, c'est choisir $T_{I} = \tau_{e} = \frac{L}{R}$. La fonction de transfert en

boucle ouverte devient alors

$FTBO(p) = C_{I}(p)H_{e\acute lec}(p) = K_{I} \frac{1 + \tau_{e}p}{\tau_{e} p} \times \frac{1/R}{1 + \tau_{e}p} = \frac{K_{I}}{R\tau_{e} p} = \frac{K_{I}}{Lp},$

puisque $R\tau_{e} = R \cdot L/R = L$.

Boucle fermée. Avec $E_{2}(p) = 0$ et un retour unitaire :

$H_{BF}(p)\vert_{E2(p)=0} = \frac{FTBO(p)}{1 + FTBO(p)} = \frac{K_{I}/(Lp)}{1 + K_{I}/(Lp)} = 1 + 1 p.$
$\frac{L}{K_{I}}$

C'est bien un **système du premier ordre**, de paramètres caractéristiques

$K_{BFi} = 1 ($ sans dimension$), \tau_{BFi} = \frac{L}{K_{I}} .$

$\square$
Réglage de la rapidité. Le temps de réponse à $5 \%$ d'un premier ordre vaut $t_{r5\%} = 3\tau_{BFi} = \frac{3L}{K_{I}}$ :

**on règle la rapidité par le gain** $K_{I}$, plus $K_{I}$ est grand, plus la boucle est rapide.
Conclusion vis-à-vis de l'exigence 1.3.3.2. L'exigence demande un « temps de réponse à $5 \%$
optimal sans dépassement de la valeur de consigne». Un système du premier ordre ne présente **jamais**
de dépassement (sa réponse indicielle est monotone croissante) : le critère « sans dépassement » est
satisfait par construction, quelle que soit la valeur de $K_{I}$ — c'est le bénéfice de la compensation de
pôle. Le critère de rapidité se règle ensuite librement par $K_{I}$. L'exigence 1.3.3.2 est donc satisfaite. En
pratique, $K_{I}$ est borné par la tension maximale du variateur (saturation de $u_{2}$) et par l'amplification
du bruit de la mesure de courant, ainsi que par la fréquence de découpage de l'onduleur; c'est ce
qui donne un sens au mot « optimal ». $\square$

**(a)** $E$
$2$

$Ic + U2 + I2$
$- KI\frac{1 + TIp}{TIp} - \frac{1/R}{1 + \tau ep}$

**(b)** $TI = \tau e$
$Ic + I2 \Rightarrow HBF = \frac{1}{1 + p}_{\frac{L}{K_{I}}}$
$- \frac{KI}{Lp}$

premier ordre : aucun dépassement

**Figure 11** – Boucle de courant avant (a) et après (b) compensation de la constante de temps
électrique par le zéro du correcteur PI. La boucle ouverte se réduit à un intégrateur pur, la boucle
fermée à un premier ordre de constante de temps $L/K_{I}$.

**Commentaire du correcteur.** Deux pièges. Le premier est de ne pas factoriser le correcteur :
sous la forme $K_{I}(1+1/(T_{I}p))$, la compensation ne se voit pas; il faut écrire $K_{I}(1+T_{I}p)/(T_{I}p)$ pour
reconnaître le zéro en $-1/T_{I}$. Le second est d'oublier la simplification $R\tau_{e} = L$, qui est justement
ce qui donne à $\tau_{BFi}$ la forme demandée « en fonction de $L$ et $K_{I}$ » : si $R$ subsiste dans le résultat,
c'est que la simplification n'a pas été faite. Point de vigilance : la conclusion sur 1.3.3.2 doit dire
**pourquoi** il n'y a pas de dépassement (ordre 1), pas seulement l'affirmer.
## Partie 8 — Conception de l'asservissement du MLS

**Question 27**

**Stratégie.** On applique le critère de classe : l'erreur statique en réponse à un échelon est nulle si,
et seulement si, la boucle ouverte contient un intégrateur. On calcule donc la classe de la FTBO
avec un correcteur proportionnel, puis l'erreur par le théorème de la valeur finale.

**Rédaction.** D'après la question 21 et l'Annexe 6, la chaîne directe de la boucle de vitesse est

$FTBO_{V} (p) = C_{v}(p)AH_{me\acute c}(p) = K_{V} A \frac{1}{m_{eq2} p + a} = \frac{K_{V} A/a}{1 + \tau_{me\acute c} p}, \tau_{me\acute c} = \frac{m_{eq2}}{a}.$

Elle est de **classe 0** (aucun pôle à l'origine). Pour une consigne $v_{c}(t) = v_{0} u(t)$, le retour étant
unitaire, le théorème de la valeur finale donne

$v_{0}$
$\epsilon_{\infty} =_{p}li_{\rightarrow}m_{0}p \frac{V_{c}(p)}{1 + FTBO_{V} (p)} = 1 + /= 0.$
$\frac{K_{V} A}{a}$

L'erreur statique est non nulle pour toute valeur finie de $K_{V}$ : le critère de précision du cahier
des charges (« erreur statique nulle ») **n'est pas satisfait**. Augmenter $K_{V}$ la réduit sans jamais
l'annuler, au prix d'une amplification du bruit et d'une saturation du courant de commande.
À cela s'ajoute la perturbation de frottement sec, qui s'oppose au mouvement : pour $V >$
$0$ elle vaut $-b$ sur la force appliquée à l'ensemble mobile. L'équation de la boucle s'écrit alors

$\bigl(m_{eq2}p + a + K_{V} A\bigr)V = K_{V} AV_{c} - b$, d'où l'erreur $\epsilon_{V} = V_{c} - V$ en régime permanent

$v_{0}$
$\epsilon_{\infty} = + \frac{b}{a + K_{V} A} /= 0,$
$1 + \frac{K_{V} A}{a} f_{r}\{_{ottem}\}\{_{ent s}\}_{ec}$

$\{ c_{on}\}_{s}\{_{igne} \}$

les deux contributions étant de même signe : l'axe reste en deçà de sa consigne. Le correcteur
proportionnel ne peut annuler ni l'une ni l'autre. $\square$

**Commentaire du correcteur.** Piège : affirmer « classe 0 donc erreur non nulle » sans écrire le
calcul; l'énoncé demande de justifier, ce qui suppose le théorème de la valeur finale et l'expression de
l'erreur. Point de vigilance : ne pas oublier que la présence de frottement sec constitue une seconde
raison, indépendante de la première, et que c'est celle qui compte physiquement — un axe qui s'arrête
à quelques millimètres de sa consigne parce qu'il ne peut plus vaincre le frottement sec est un défaut
bien réel.

**Question 28**

**Stratégie.** Même critère, appliqué au correcteur PI : on recalcule la classe de la boucle ouverte,
et l'on vérifie séparément l'annulation de l'erreur de consigne et celle due à la perturbation.

**Rédaction.** Avec $C_{v}(p) = K_{V} \bigl(1 + \frac{1}{T_{v}p}\bigr) = K_{V} \frac{1 + T_{v}p}{T_{v}p}$, la boucle ouverte devient

$FTBO_{V} (p) = \frac{K_{V} A(1 + T_{v}p)}{T_{v} p(m_{eq2}p + a)},$

de **classe 1**. Le théorème de la valeur finale donne alors, pour une consigne en échelon $v_{c}(t) = v_{0}u(t)$,

$\epsilon_{\infty} =_{p}li_{\rightarrow}m_{0} p \frac{v_{0}/p}{1 + FTBO_{V} (p)} = 0,$

csaatris $F$ fa $T$ it $B$. $O_{V} (p) \rightarrow +\infty$ quand $p \rightarrow 0$. **L'erreur statique est nulle** : le critère de précision est

De plus, l'intégrateur est placé en amont du point d'injection de la perturbation de frottement
(pnquoulsliseè.sd'LaeepupcnlhiqozéuixreodsàuurlP'olIariegfsoitnredc,eo,entdcol **p**'ne **e** rcr **r** e **t** au **i** p **n** rr **e** èps **n** e **t** rl,emeabtnloielcnets $A$ et)dmu:êelmaàefuonnnéecctepisoesnratiudrereb:atrcta'ieonsnstfeelarntsépecuhelreetluosnrtbreuascttitouénrg $\rightarrow$ ealseeimrmreepnuletr

qui annule les deux contributions. $\square$

**Commentaire du correcteur.** Piège : conclure sur la seule consigne. Le mérite propre du PI dans
cette application est le rejet du frottement sec, sans lequel la vitesse de gravure serait entachée d'une
erreur permanente — donc la gravure inhomogène. Point de vigilance : l'argument « l'intégrateur
est en amont de la perturbation » doit être énoncé, car un intégrateur placé en aval ne rejetterait
rien.

**Question 29**

**Stratégie.** On identifie d'abord le choix de $T_{v}$ qui produit le schéma-bloc simplifié de l'énoncé
(compensation du pôle mécanique), ce qui donne au passage la valeur de $c$. On réduit ensuite la
boucle fermée d'un intégrateur pur à retour unitaire, et on règle le gain par le critère de bande
passante.

Rédaction. Choix de $T_{v}$ et identification de $c$. En prenant

$T_{v} = \tau_{me\acute c} = \frac{m_{eq2}}{a} = \frac{10}{1,2} = 8,3 s,$

le zéro du correcteur compense le pôle mécanique :

$FTBO_{V} (p) = K_{V} \frac{1 + T_{v}p}{T_{v}p}\cdot\frac{A}{m_{eq2}p + a} = \frac{K_{V} A}{aT_{v} p} = \frac{K_{V} A}{m_{eq2} p} = \frac{cK_{V}}{p}, c = \frac{A}{m_{eq2}} = \frac{50}{10} = 5 ms^{-2} A^{-1},$

ce qui est exactement la valeur donnée par l'énoncé : la cohérence du modèle est vérifiée.
Boucle fermée. Retour unitaire sur un intégrateur pur :

$\frac{V (p)}{V_{C}(p)} = \frac{cK_{V} /p}{1 + cK_{V} /p} = \frac{1}{1 + p},$
$\frac{1}{cK_{V}}$

d'où, par identification avec $\frac{K_{X}}{1 + \tau_{X}p}$ :

$K_{X} = 1 ($ sans dimension$), \tau_{X} = \frac{1}{cK_{V}} .$

Réglage de $K_{V}$ . Pour un premier ordre, la bande passante à $-3 dB$ en boucle fermée est $\omega_{-3dB} =$
$1/\tau_{X} = cK_{V}$ . Le cahier des charges impose $\omega_{-3dB} = 60 rads^{-1}$, donc

$cK_{V} = 60 =\Rightarrow K_{V} = \frac{60}{c} = \frac{60}{5} = 12 Asm^{-1} , \tau_{X} = \frac{1}{60} = 16,7 ms.$

$\square$

Commentaire du correcteur. Piège d'unité : $K_{V}$ convertit une erreur de vitesse ( $ms^{-1}$) en un
courant de commande ( $A$), il est donc en $Asm^{-1}$ ; une copie qui donne « $K_{V} = 12$ » sans unité
laisse passer l'essentiel mais perd la vérification. Point de vigilance : ne pas confondre la bande
passante à $-3 dB$ en boucle fermée ( $1/\tau_{X}$) avec la pulsation de coupure à $0 dB$ en boucle ouverte
— pour un premier ordre issu d'un intégrateur pur elles coïncident numériquement, ce qui est une
coïncidence de structure et non une règle générale. Enfin, retrouver $c = A/m_{eq2} = 5$ à partir de ses
propres résultats est un excellent contrôle : c'est la seule vérification disponible que $m_{eq2} = 10 kg$ et
$a = 1,2 Nsm^{-1}$ sont les bonnes valeurs.

**Question 30**

Stratégie. On reprend un à un les critères du cahier des charges de la boucle de vitesse (Annexe 6)
et on les confronte au modèle réglé.

Rédaction.
— Précision — erreur statique nulle pour $v_{c}(t) = v_{0}u(t)$ : la boucle ouverte est de classe 1 (question 28) et le gain statique en boucle fermée vaut $K_{X} = 1$. La vitesse suit exactement la consigne
en régime permanent : critère satisfait. Le rejet de la perturbation de frottement sec est assuré
pour la même raison.
— Rapidité — bande passante à $-3 dB$ en boucle fermée égale à $60 rads^{-1}$ : c'est le critère qui a
servi à régler $K_{V} = 12 Asm^{-1}$ : critère satisfait par construction.
— Stabilité (non explicitement listée, mais indispensable) : la boucle fermée est du premier ordre,
son unique pôle vaut $-1/\tau_{X} = -60 < 0$. Le système est stable, sans dépassement, avec une
marge de phase de $90^{\circ}$ sur le modèle simplifié.

**Tous les critères du cahier des charges de la boucle de vitesse sont respectés**, et l'exigence
1.3.4 (« asservissement en vitesse axe $X$ : bande passante à $-3 dB$ en boucle fermée de $60 rads^{-1}$,
erreur statique nulle ») est satisfaite. $\square$

**Remarque** (Limites du modèle, à mentionner)**.** Cette conclusion vaut pour le modèle simplifié. Trois
réserves de bon sens : (i) la compensation exacte du pôle mécanique suppose $m_{eq2}$ et $a$ parfaitement
connus, or $a$ est issu d'une identification expérimentale; une compensation imparfaite laisse un pôle
lent résiduel, faiblement excitable mais présent; (ii) la boucle de courant a été assimilée à un gain
pur, ce qui n'est légitime que si $\tau_{BFi} \ll \tau_{X} = 16,7 ms$ — c'est l'objet du « calage » annoncé par
l'énoncé; (iii) le frottement sec est une non-linéarité : il est rejeté en régime permanent, mais il
produit autour de $V = 0$ un phénomène de stick-slip que le modèle linéaire ne décrit pas.

**Commentaire du correcteur.** Le piège est de traiter la question comme une formalité et de
répondre en une ligne. « Conclure quant au respect de tous les critères » demande une revue systématique, critère par critère, chacun rattaché à l'élément du réglage qui l'assure. Point de vigilance :
ne pas oublier que la précision concerne aussi la perturbation, et que la stabilité, même triviale ici,
mérite d'être justifiée par le signe du pôle.

**Question 31**

**Stratégie.** On écrit la boucle ouverte de la boucle de position et on en détermine la classe. Le
critère de précision comporte ici deux volets — erreur statique et retard de traînage — et le correcteur
intervient différemment sur chacun.

**Rédaction.** D'après le schéma-bloc de l'Annexe 6,

$FTBO_{X}(p) = C_{X}(p) \frac{K_{X}}{1 + \tau_{X}p} \frac{1}{p} = K \frac{1 + aTp}{1 + Tp} \cdot \frac{1}{1 + \tau_{X}p} \cdot \frac{1}{p}, K_{X} = 1, \tau_{X} = \frac{1}{60} s.$

ouveErrtreeudrest **c** a **l** t **a** i **s** q **s** u **e** e. **1** L,aipnrdééspeenncdeadmumbelnoct idnutégcroartreeuctre $1$ u$/$ r $p$. (Ppaarsslaegethvéiotreèsmsee $\rightarrow$ depolasitvioanle)urrenfidnalale,bopuoculer

$x_{c}(t) = x_{0} u(t)$ :
$\epsilon_{\infty} =_{p}li_{\rightarrow}m_{0}p \frac{x_{0}/p}{1 + FTBO_{X}(p)} = 0,$

pnnueeirdseqétugierrea $F$ dde $T$ o $B$ npca $O$ s $n^{X}$ ci $($ en $p$ tt'$)$ aej $\sim$ opur $K$ otep$/$ ra $p$ iéut $\rightarrow$ céun: $\infty$ spo.ônlLeg'eaàrirnle'ouernrigsritnéageti.imqCue'eepsetesrltmenapunoleilnne,tt,ed $C$ t $é_{X}$ cleis $($ i $0$ cf$)$ odr $=$ erelc $K$ ate,queursetsàtfiiaonvniane:tcleanodpneréncpiuhslia,osniel

statique est acquise par la structure du système, pas par le correcteur, et il est donc inutile d'exiger
de ce dernier une action intégrale.
Retard de traînage. Le second volet du critère de précision porte sur la réponse à une rampe :
pendant la phase de gravure, la consigne est un déplacement à vitesse constante $V_{max}$, c'est-à-dire
une rampe. Pour une boucle ouverte de classe 1, l'erreur de traînage vaut

$\epsilon_{tra\hat{i}nage} = \frac{V_{max}}{K_{v}}, K_{v} =_{p}li_{\rightarrow}m_{0}pFTBO_{X}(p) = K \cdot K_{X} = K,$

soit un retard de traînage, exprimé en temps,

$\Delta t = \frac{\epsilon_{tra\hat inage}}{V_{max}} = \frac{1}{K} .$

Le cahier des charges impose $\Delta t < 0,01 s$, donc

$K > 100 s^{-1} .$

C'est ici que le correcteur intervient : **c'est son gain** $K$ **qui règle le retard de traînage**, et le
correcteur à avance de phase permet précisément de monter ce gain sans perdre la stabilité, puisqu'il
restitue de la marge de phase là où on en a besoin. $\square$

**Commentaire du correcteur.** Piège fréquent : croire qu'il faut un intégrateur dans le correcteur
pour la précision, et donc rejeter l'avance de phase. L'intégrateur est déjà là — c'est le bloc $1/p$ de
la cinématique, la vitesse étant la dérivée de la position. Point de vigilance : le « retard de traînage »
du cahier des charges s'exprime en secondes ( $< 0,01 s$), alors que l'« erreur de traînage » s'exprime
en mètres; le lien est $\epsilon = V_{max} \Delta t$, et c'est cette conversion qui donne la condition $K > 100 s^{-1}$,
sans laquelle la question 34 ne peut pas être menée. Noter aussi que l'unité $s^{-1}$ de $K$, donnée par
l'Annexe 7, est l'indice que $K$ est bien un gain de position vers vitesse.

**Question 32**
$\sqrt{a}$
**Stratégie.** Calcul direct du module de $C_{X}(j\omega)$ en $\omega = \omega_{m}$, en exploitant $\omega_{m} = 1/(T )$, qui
simplifie les deux termes.

**Rédaction.** En $\omega = \omega_{m} = \frac{1}{T}\sqrt{a}$ :

$a \sqrt{a} 1$
$aT \omega_{m} = \sqrt{a} = , T \omega_{m} = \sqrt{a}.$

Donc $\sqrt{1 + a}$
$\vert C_{X}(j\omega_{m})\vert = K \sqrt{a}\sqrt{1 +}_{\frac{1 + (aT\omega_{m})}{1 + (T\omega_{m})^{2}}}^{2}= K \surd \frac{1}{a} = K \surd\frac{(1 + a)a}{a + 1} = K\surd .$

Soit, en décibels,
$G_{dB}(\omega_{m}) = 20log_{10}\bigl(K\sqrt{a}\bigr) = 20log_{10} K + 10log_{10} a .$

$\square$

Cohérence avec l'Annexe 7. Le diagramme asymptotique montre un gain qui passe de $20logK$ à
$2$ la $0l$ m $og$ o $($ y $a$ e $K$ nn$)$ e:(àenladpBu)lsadteiocnes $\omega_{m}$ de,umxovyaelnenuersg,ésoomité $t_{\frac{1}{2}}$ r $\bigl($ iq $2$ u $0$ e $lo$ d $g$ e $K1/+(aT20)l$ e $o$ t $g1(a/KT$,$)\bigr)$ le $=$ gai $2$ n $0$ r $lo$ ée $g$ l $K$ va $+$ ut $1$ e $0$ x $l$ a $o$ c $g$ te $a$ m. eOnnt

retrouve le résultat : bon contrôle graphique.

$\sqrt{1 + 1/a}$
**Commentaire du correcteu** Piège de calcul : oublier que vient du dénominateur et
donc s'inverse. Le résultat $K\surd^{\frac{r.}{a}}$ est mémorisable et vérifie deux cas imites : $a = 1$ (pas d'avance
de phase) redonne $K$, et $a$ grand donne un gain qui croît comme $\surd^{\frac{l}{a}}$. Point de vigilance : donner

la réponse en décibels, comme demandé, et non en module — la suite du réglage se fait sur un
diagramme de Bode.

**Question 33**

**Stratégie.** On énonce une méthode de synthèse en la reliant à chaque critère du cahier des charges,
dans l'ordre où les critères contraignent les paramètres : $K$ par le traînage, $\omega_{m}$ par la pulsation de
coupure imposée, $\varphi_{m}$ par la marge de phase visée, puis $a$ et $T$ par les formules de l'Annexe 7.

**Rédaction.** Le correcteur a trois paramètres $(K,a,T)$ et le cahier des charges de la boucle de
position fournit trois contraintes. La démarche est la suivante.

1. **Fixer** $K$ **par le critère de traînage.** D'après la question 31, $\Delta t = 1/K < 0,01 s$, soit $K >$
$100 s^{-1}$. On retient $K \gtrsim 100 s^{-1}$, quitte à l'ajuster à l'étape 5.
2. **Placer** $\omega_{m}$ **à la pulsation de coupure visée.** L'avance de phase maximale doit être apportée là
où l'on veut la marge de phase, c'est-à-dire à la pulsation où le gain de la boucle ouverte corrigée
vaut $0 dB$. Le cahier des charges l'impose : $-^{1}$ .
$\frac{\omega_{m} = \omega_{0dB} = 100 rads}{re \varphi_{m}. On lit sur le diagra}$
3. **Déterminer l'avance de phase nécessai** mme de Bode non corrigé
la phase $\varphi_{nc}(\omega_{m})$ de la boucle ouverte à $100 rads^{-1}$. La marge de phase visée étant $M_{\varphi} = 60^{\circ}$,
il faut que la phase corrigée vaille $-180^{\circ} + 60^{\circ} = -120^{\circ}$, d'où

$\varphi_{m} = -120^{\circ} - \varphi_{nc}(\omega_{m}).$

Avec $FTBO_{nc}(p) = \frac{1}{p(1 + \tau_{X}p)}$ et $\tau_{X} = 1/60 s$ : $\varphi_{nc}(100) = -90^{\circ} - arctan\bigl(100/60\bigr) = -90^{\circ} -$

$59,0^{\circ} = -149,0^{\circ}$, donc
$\varphi_{m} \simeq 30^{\circ} .$

4. **En déduire** $a$ **puis** $T$ par les formules de l'Annexe 7 :
$sin\varphi_{m} = \frac{a - 1}{a + 1} =\Rightarrow a = \frac{1 + sin\varphi_{m}}{1 - sin\varphi_{m}}, T = \frac{1}{\omega_{m}}\sqrt{a}.$

5. **Ajuster** $K$ **pour que la coupure ait bien lieu en** $\omega_{m}$**.** Le correcteur apporte en $\omega_{m}$ le gain
$20logK + 10loga$ (question 32). On impose que le gain total y soit nul :

$20log_{10} K + 10log_{10} a + G_{nc,dB}(\omega_{m}) = 0,$

où $G_{nc,dB}(\omega_{m})$ se lit sur le diagramme non corrigé. On vérifie enfin que le $K$ obtenu respecte bien
$K > 100 s^{-1}$ (sinon on augmente $K$ et on décale légèrement $\omega_{m}$).
6. **Vérifier** a posteriori le temps de réponse à $5 \%$ et le retard de traînage sur les réponses temporelles
(question 35).

$\square$

**Commentaire du correcteur.** Le piège le plus coûteux est l'ordre des étapes : régler $a$ et $T$
avant de savoir où l'on veut la coupure conduit à apporter l'avance de phase à la mauvaise pulsation,
et la marge de phase obtenue n'est alors pas celle visée. Deuxième piège : oublier que le correcteur
augmente aussi le gain (de $10log a$ dB en $\omega_{m}$), ce qui déplace la pulsation de coupure — l'étape 5
n'est pas un raffinement, elle est indispensable. Point de vigilance : la question demande des valeurs
numériques pour $\omega_{m}$ et $\varphi_{m}$ ; $\omega_{m} = 100 rads^{-1}$ se lit directement dans le cahier des charges, $\varphi_{m} \simeq 30^{\circ}$
demande la phase du modèle non corrigé.

**Question 34**

**Stratégie.** On applique numériquement la démarche de la question 33. Le diagramme de Bode de
la boucle ouverte non corrigée n'étant pas reproduit ici, on le recalcule à partir du modèle établi aux
questions 29 et 31 — ce qui revient exactement à le lire, puisque c'est ce modèle qui l'a produit.

**Rédaction.** Modèle non corrigé ( $C_{X}(p) = 1 s^{-1}$) :

$FTBO_{nc}(p) = \frac{1}{\Bigl( \Bigr)}.$
$p 1 + \frac{p}{60}$

Lecture en $\omega_{m} = 100 rads^{-1}$.

$\vert FTBO_{nc}(j100)\vert = 100\surd_{\frac{1}{\bigl( \bigr)^{2}}}1 + \frac{100}{60} = \frac{1}{100 \times 1,944} = 5,14 \cdot 10^{-3} =\Rightarrow G_{nc,dB}(100) = -45,8 dB,$

$\varphi_{nc}(100) = -90^{\circ} - arctan(1,667) = -149,0^{\circ}.$

Étape 3 — avance de phase nécessaire. $\varphi_{m} = -120^{\circ} - (-149,0^{\circ}) = +29,0^{\circ}$, que l'on arrondit à
$\varphi_{m} = 30^{\circ}$.

Étape 4 — paramètres $a$ et $T$.

$a = \frac{1 + sin30^{\circ}}{1 - sin30^{\circ}} = \frac{1 + 0,5}{1 - 0,5} = 3 , T = \frac{1}{\omega_{m} a}\sqrt{3}= \frac{1}{100}\surd = 5,8 \cdot 10^{-3} s .$

Étape 5 — gain $K$. On impose le gain nul en $\omega_{m}$ :

$20log_{10} K + 10log_{10} 3 = +45,8 dB =\Rightarrow 20log_{10} K = 45,8 - 4,8 = 41,0 dB =\Rightarrow K \simeq 112 s^{-1} .$

On vérifie la contrainte de traînage : $K = 112 > 100 s^{-1}$ : compatible. Le retard de traînage vaut
$\Delta t = 1/112 = 8,9 ms < 10 ms$ : critère satisfait.
Vérification de la marge de phase. À $\omega = 100 rads^{-1}$ :

$arg FTBO(j100) = \varphi_{nc}(100) + arctan(aT\omega) - arctan(T\omega)$
$= -149,0^{\circ} + arctan(1,732) - arctan(0,577)$
$= -149,0^{\circ} + 60^{\circ} - 30^{\circ} = -119,0^{\circ},$

$\circ \frac{61^{\circ}}{0 rad} -_{1}$
d'où une marge de phase $M_{\varphi} = 180^{\circ} - 119,0^{\circ} =$ , conforme à l'exigence 1.3.5.2 (« marge de
phase de $60$ environ à une pulsation à $0 dB$ de $10 s$ »). $\square$

Paramètre Valeur retenue Critère qui le fixe
$K 112 s^{-1}$ gain $0 dB$ en $\omega_{m}$ ; et traînage $< 0,01$ s
$a 3$ marge de ph e $60^{\circ}$ ( $\varphi_{m} = 30^{\circ}$)
$T 5,8 ms \omega_{m} = 1/(T\surd^{\frac{as}{a}}) = 100 rads^{-1}$

$50$

**)B** $\omega0dB = 100$
**d(** $0$
**nia**
**g**
$-50$ **avant correction (** $CX = 1$**)**
**après correction**

$10^{0} 10^{1} 10^{2} 10^{3}$
$\omega$ **(rad** $\cdot s^{-1}$**)**

**)** $-100$
**ge**
**d(**
**es**
**ah** $-150 M = 61^{\circ}$
**p** $\varphi$

$10^{0} 10^{1} 10^{2} 10^{3}$
$\omega$ **(rad** $\cdot s^{-1}$**)**

**Figure 12** – Diagrammes de Bode de la boucle ouverte de position, avant correction ( $C_{X} = 1 s^{-1}$,
en bleu) et après correction par l'avance de phase $K = 112 s^{-1}$, $a = 3$, $T = 5,8 ms$ (en rouge). Le
correcteur relève le gain de $45,8 dB$ pour amener la coupure à $100 rads^{-1}$ et y apporte $30^{\circ}$ d'avance,
portant la marge de phase à $61^{\circ}$.

**Commentaire du correcteur.** Piège numérique : arrondir $\varphi_{m}$ à $45^{\circ}$ « pour faire joli » conduit à
$a = 5,83$ et à une marge excédentaire, donc à un système plus lent que nécessaire; l'énoncé demande
$60^{\circ}$ environ, ce qui autorise l'arrondi de $29^{\circ}$ à $30^{\circ}$ mais pas davantage. Deuxième piège : oublier
la vérification finale $K > 100 s^{-1}$ — si l'étape 5 avait donné $K = 80 s^{-1}$, le réglage aurait été
incompatible avec le traînage et il aurait fallu reprendre avec un $a$ plus grand. Point de vigilance :
présenter les tracés attendus (report de $G_{nc}(100)$ et $\varphi_{nc}(100)$ sur le diagramme, puis de la marge
obtenue), car la question précise que « tous les tracés nécessaires devront être reportés ».
## Partie 9 — Synthèse

**Question 35**

**Stratégie.** Deux critères, deux lectures graphiques distinctes. Le temps de réponse à $5 \%$ se lit
sur la réponse indicielle en traçant la bande $\pm5 \%$ autour de la valeur finale; le retard de traînage
se lit sur la réponse au profil de position en mesurant l'écart horizontal entre consigne et réponse
pendant la phase à vitesse constante. On confronte ensuite au cahier des charges.

**Rédaction.** Temps de réponse à $5 \%$ (réponse à un échelon unitaire). Tracés à reporter : l'asymptote $x_{\infty} = 1$ (valeur finale, atteinte puisque l'erreur statique est nulle), les deux droites $0,95$ et $1,05$
délimitant la bande à $\pm5 \%$, et la verticale au dernier instant où la courbe quitte cette bande. Avec
une marge de phase de $61^{\circ}$ à $\omega_{0dB} = 100 rads^{-1}$, le comportement dominant est celui d'un second
ordre d'amortissement $\xi \simeq 0,6$ et de pulsation propre $\omega_{0} \simeq \omega_{0dB}/0,72 \simeq 140 rads^{-1}$, d'où

$t_{r5\%} \simeq \frac{3}{\xi \omega_{0}} = \frac{3}{0,6 \times 140} \simeq 3,6 \cdot 10^{-2} s = 36 ms.$

Le cahier des charges impose $t_{r5\%} < 0,1 s$ : critère largement satisfait (facteur $\simeq 3$ de marge).
Le dépassement associé ( $\simeq 9 \%$ pour $\xi = 0,6$) est admissible : le cahier des charges de la boucle de
position n'en impose aucune limite, contrairement à celui de la boucle de courant.
Retard de traînage (réponse au profil issu du trapèze de vitesse). Tracés à reporter : la consigne
et la réponse superposées, puis, pendant la phase à vitesse constante ( $V_{max} = 1 ms^{-1}$), le segment
horizontal joignant un point de la consigne au point de même ordonnée de la réponse. Sa longueur
est le retard de traînage :
$\Delta t = \frac{1}{K} = \frac{1}{112} = 8,9 ms < 10 ms :$ critère satisfait$,$

ce qui correspond à un écart de position, mesuré verticalement, de $\epsilon = V_{max} \Delta t = 8,9 mm$. $\square$

(a) réponse indicielle (b) suivi du profil de position

bande $\pm5\% 0.3$ consigne $x_{c}$
$1$ réponse $x$
$x0$ ) $0.2$
$/)t$ m(
$(x 0.5 t_{r5\%} \simeq 36$ ms $x$
$0.1 \Delta t = 8,9$ ms

$00 0.02 0.04 0.06 0.08 0.1 0.12 00 0.1 0.2 0.3$

$t$ (s) $t$ (s)

**Figure 13** – (a) Réponse à un échelon unitaire : le temps de réponse à $5 \%$ se lit à l'instant où la
courbe entre définitivement dans la bande $[0,95;1,05]$. (b) Suivi du profil de position issu du trapèze
de vitesse : pendant la phase à vitesse constante, la réponse est la consigne translatée dans le temps
du retard de traînage $\Delta t = 1/K$.

Synthèse générale de l'étude. L'ensemble du cahier des charges est vérifié :

Exigence Critère Valeur obtenue Verdict

1.1.1 raideur de l'axe $Y$ modèle hyperstatique $h = 5$ satisfaite
1.1.2 montage précis MiP isostatique par piges satisfaite
1.2.1 gravure $< 10$ min $T = 9$ min $30$ s satisfaite ( $5 \%$ de marge)
1.2.2 plaque $50 \times 50 cm^{2} d = 52$ cm satisfaite
1.3.1 masse à déplacer $6$ kg (donnée) $m_{eq2} = 10$ kg contre $\simeq 480$ kg (vis-écrou) MLS retenu
1.3.2 $F_{m}$ et efforts de guidage $200$ N / $1000$ N; $L_{01}$ à $78 \%$ satisfaite
1.3.3 boucle de courant $1^{er}$ ordre, sans dépassement satisfaite
1.3.4 boucle de vitesse BP $= 60 rads^{-1}$, $\epsilon_{\infty} = 0$ satisfaite
1.3.5.1 précision en position $\Delta t = 8,9$ ms; $t_{r5\%} = 36$ ms satisfaite
1.3.5.2 stabilité $M_{\varphi} = 61^{\circ}$ à $100 rads^{-1}$ satisfaite

Deux réserves subsistent, identifiées en cours de résolution et qui constituent les vraies conclusions
d'ingénieur de cette étude : la marge de $5 \%$ seulement sur le temps de gravure, et le taux d'utilisation
de $78 \%$ du moment $L_{01}$ admissible dans le guidage, dû au porte-à-faux statique du miroir. Ce sont
ces deux points, et non les performances d'asservissement, qui limiteront une future montée en
performance de la machine.

Commentaire du correcteur. Piège de lecture : mesurer le retard de traînage verticalement (en
mètres) alors que le cahier des charges l'exprime en secondes, donc horizontalement; les deux sont

liés par $V_{max}$, mais l'unité de la réponse doit correspondre à celle du critère. Deuxième piège : lire le
$t_{r5\%}$ comme le premier instant d'entrée dans la bande à $5 \%$ alors qu'il s'agit du dernier instant de
sortie — la distinction compte dès qu'il y a dépassement, ce qui est le cas ici. Point de vigilance : la
question demande de conclure, donc de confronter chaque valeur lue au seuil du cahier des charges,
et non de se contenter de la lire.
