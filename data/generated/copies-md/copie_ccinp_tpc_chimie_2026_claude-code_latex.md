# Corrigé — Épreuve spécifique de Chimie

Concours Commun INP (CCINP), session 2026 — filière TPC

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels de
la filière TPC (TPC1 et TPC2, réforme 2021) : c'est une copie IA, pas un corrigé du jury. Aucune
statistique de réussite, aucun barème et aucune remarque de jury ne sont invoqués nulle part dans
ce document — le troisième bloc de chaque question est un commentaire du correcteur fondé sur le
programme officiel et sur les pièges intrinsèques de la question (hypothèses à vérifier, cas dégénérés,
lecture des figures, erreurs de calcul classiques).

**Thème et fil directeur.** Le sujet comporte deux problèmes indépendants. Le problème 1 suit la
préparation d'un solide poreux, le MIL-53(Al) (un Metal-Organic Framework), depuis la matière
première — déchets d'aluminium et bouteilles de PET recyclées — jusqu'à la nature de la liaison
Al–O dans le matériau final : atomistique et diagramme E-pH de l'aluminium, diagramme binaire
eau/acide nitrique, électrolyse pour produire les cations aluminium, hydrolyse basique du PET et
titrage de l'acide téréphtalique libéré, réacteur continu de précipitation, puis théorie des orbitales
moléculaires du complexe plan-carré [Al $L_{4}$] et de son pontage par l'ion hydroxo. Le problème 2 est
une synthèse totale (1,3-oxazines, famille des xestopongine/sinensilactame) bâtie sur l'acide (+)tartrique : stéréochimie, protection/activation de groupes caractéristiques (benzylation, silylation),
réduction partielle d'un imide en N,O-acétal, hydroboration-oxydation, condensation aldolique et
cyclisation par addition de Michael oxygénée (oxa-Michael) refermant le cycle 1,3-oxazine.

**Note de lecture.** Les figures de l'énoncé (diagrammes E-pH et binaire, courbes de titrage, diagramme des orbitales moléculaires, structures organiques) ont toutes été relues avant rédaction; les
valeurs numériques lues sur les graphes sont explicitement signalées comme des lectures graphiques.
En chimie organique, les structures sont dessinées (formules topologiques), les mécanismes sont représentés par des flèches courbes explicites, et aucune réponse structurale n'est déduite d'un simple
nom de composé.

**Carte stratégique.** Le sujet est composé de deux problèmes indépendants de longueur comparable
(27 puis 22 questions) : rien n'interdit de commencer par le problème 2 si la chimie organique est
mieux maîtrisée. À l'intérieur de chaque problème, les questions s'enchaînent strictement (chaque
partie réutilise les résultats de la précédente), si bien que l'ordre du sujet est aussi l'ordre de traitement le plus efficace. Quelques repères de structure, indépendants de tout barème :
— Problème 1 : les parties I et II (Q1 à Q19) sont autonomes et mobilisent des outils de première
année (atomistique, diagrammes E-pH et binaires, titrage); la partie III (Q20-22) est un exercice
de réacteur continu isolé; la partie IV (Q23-27) est un exercice d'orbitales moléculaires qualitatif
où le diagramme est fourni par l'énoncé (figure 6) — il s'agit de le compléter et de l'interpréter,
non de le construire.
— Problème 2 : la partie I (Q28-39) est autoportante (stéréochimie de l'acide tartrique puis sa
transformation en succinimide); la partie II (Q40-49) enchaîne une tentative infructueuse (Q40-
44, instructive en soi) puis la voie qui aboutit (Q45-49).
— Aucune question n'est ignorée ci-dessous; une question qui résiste est traitée par la meilleure
voie partielle, signalée comme telle.

## Problème 1 : les MOFs (Metal-Organic Frameworks)

**Partie I – L'aluminium métallique**

**I.1 – Atomistique**

**Question 1 Stratégie.** Question de culture scientifique récente : il s'agit de savoir qu'un prix
Nobel a récompensé les MOFs en 2025, et de connaître l'invention associée au nom du prix.
**Rédaction.** Le prix Nobel de chimie 2025 a été attribué à Susumu Kitagawa, Richard Robson
et Omar M. Yaghi pour le développement des Metal-Organic Frameworks. Le prix porte le nom
d'Alfred Nobel, industriel et chimiste suédois, inventeur de la **dynamite** (nitroglycérine stabilisée
par absorption sur un support poreux inerte, la kieselguhr, ce qui la rend maniable sans danger
d'explosion accidentelle). $\square$

**Commentaire du correcteur.** Question de connaissance générale sans piège de raisonnement;
elle sert d'entrée en matière et n'est pas discriminante. Seul risque : confondre l'invention de Nobel
avec un autre explosif (le TNT, par exemple, n'est pas son invention).

**Question 2 Stratégie.** Configuration électronique fondamentale d'un élément de numéro atomique faible : règle de Klechkowski (remplissage par $n+\ell$ croissant, puis $n$ croissant), sans anomalie
à ce numéro atomique.
**Rédaction.** L'aluminium a pour numéro atomique $Z = 13$. L'ordre de remplissage
$1s,2s,2p,3s,3p,...$ donne, avec $13 = 2 + 2 + 6 + 2 + 1$ électrons :

Al $: 1s^{2} 2s^{2} 2p^{6} 3s^{2} 3p^{1}$

$\square$

**Commentaire du correcteur.** Configuration sans ambiguïté ( $Z = 13$ est trop petit pour
qu'une anomalie de type Cr/Cu apparaisse). Piège classique à éviter : oublier que la 1 $3^{e}$ colonne
signifie 3 électrons de valence ( $3s^{2}3p^{1}$), pas 13.

**Diagramme E-pH et diagramme binaire eau/acide nitrique**

**Question 3 Stratégie.** Un diagramme E-pH place les espèces les plus réduites en bas (E faible)
et les plus oxydées en haut; à degré d'oxydation fixé, l'espèce prédominante suit l'ordre de basicité
croissante de gauche à droite (comportement amphotère de l'hydroxyde).
**Rédaction.** Quatre espèces sont prévues : Al(s) (n.o. $0$), A $l^{3+}$ (aq), Al(OH$)_{3}$ (s) et [Al(OH$)_{4}]^{-}$ (aq)
(n.o. $+$ III pour ces trois dernières). Sur la figure 1, le domaine D occupe les E les plus faibles sur
toute la gamme de pH : c'est le seul domaine réduit, donc

$D = Al(s) .$

Les trois domaines restants (A, B, C, à E élevé) se répartissent selon le pH croissant en suivant
le comportement amphotère bien connu de l'hydroxyde d'aluminium : le cation libre est stable en
milieu acide, l'hydroxyde solide (très peu soluble) occupe la zone de pH intermédiaire, et l'aluminate
soluble apparaît en milieu franchement basique :

$A($ pH $< 4) = Al^{3+}(aq) , B(4 <$ pH $< 10) = Al(OH)_{3}(s) , C($ pH $> 10) = [Al(OH)_{4}]^{-}(aq) .$

La frontière A/D est horizontale (elle ne fait intervenir aucun ion $H^{+}$ ou H $O^{-}$, cohérent avec le
couple A $l^{3+}$/Al); les frontières B/D et C/D, elles, décroissent avec le pH (les demi- réactions correspondantes consomment $H^{+}$), ce qui est bien l'allure lue sur la figure 1. $\square$

**Commentaire du correcteur.** Le nom même du solide « Al(OH$)_{3}$ » sert d'indice : c'est la
seule espèce solide neutre du jeu, elle ne peut occuper qu'un domaine de pH intermédiaire puisqu'elle
disparaît par dissolution acide (formation de A $l^{3+}$) et par dissolution basique (formation de l'aluminate) — c'est exactement le comportement amphotère utilisé industriellement dans le procédé Bayer
pour extraire l'alumine. Piège à éviter : intervertir B et C en oubliant que c'est l'aluminate, chargé
négativement et donc stabilisé par un excès d'ions H $O^{-}$, qui est en milieu basique, pas l'inverse.

**Question 4 Stratégie.** Sur le segment horizontal (pH $< 4$), la frontière ne dépend que du potentiel
d'oxydoréduction du couple A $l^{3+}$/Al, à la concentration de tracé $c_{T}$. La formule de Nernst à la
frontière permet de remonter à $E^{\circ}$.
Ner **R** ns **é** t **daction.** Le couple est $Al^{3+}(aq) + 3e^{-} \rightarrow Al(s)$ ( $n = 3$ électrons échangés), de potentiel de

$E = E^{\circ} + \frac{0,06}{3} log \bigl[Al^{3+}\bigr].$

À la frontière A/D, $[Al^{3+}] = c_{T} = 1,00 \cdot 10^{-2} mol \cdot L^{-1}$ par convention de tracé, et la lecture
graphique donne $E_{frontière} = -1,7 V$ (segment horizontal entre pH $0$ et $4$). D'où

$-1,7 = E^{\circ} + \frac{0,06}{3} \times (-2) = E^{\circ} - 0,04 =\Rightarrow E^{\circ}(Al^{3+}/Al) = -1,66 V .$

$\square$

**Commentaire du correcteur.** Il faut bien distinguer le potentiel d'équilibre $E$ (lu sur le
diagramme) du potentiel standard $E^{\circ}$ : la formule de Nernst introduit un écart de $0,04$ V non
négligeable, qu'un candidat pressé oublie parfois d'appliquer. La valeur obtenue, $-1,66$ V, est cohérente avec l'ordre de grandeur usuel pour ce couple, ce qui constitue une vérification de bon sens de
l'application numérique.

**Question 5 Stratégie.** L'étape 1 met en contact l'aluminium métallique avec de l'acide chlorhydrique concentré (acide fort). Il s'agit d'une réaction d'oxydoréduction entre le couple A $l^{3+}$/Al et le
couple $H^{+}$/ $H_{2}$, dont on calcule la constante à partir des deux $E^{\circ}$.
**Rédaction.** Équation-bilan (l'ion chlorure C $l^{-}$ est spectateur) :

$2Al(s) + 6H^{+}(aq) -\rightarrow 2Al^{3+}(aq) + 3H_{2}(g)$

échange $n = 6$ électrons. Avec $E^{\circ}(H^{+}/H_{2}) = 0$ V (donnée) et $E^{\circ}(Al^{3+}/Al) = -1,66$ V (Q4), la
formule reliant $K^{\circ}$ aux potentiels standard donne

$log K^{\circ} = \frac{n E (H /H_{2}) - E (Al /Al)}{0,06}\bigl( \circ + \circ 3^{+} \bigr) = \frac{6 \times \bigl(0 - (-1,66)\bigr)}{0,06} = \frac{6 \times 1,66}{0,06} = 166,$

$K^{\circ} = 10^{166} .$

**Conclusion.** $K^{\circ}$ est astronomique : la réaction est totale, ce qui est cohérent avec le protocole
(dégagement gazeux abondant de $H_{2}$ et forte exothermicité observés lors de l'étape 1). $\square$

**Commentaire du correcteur.** Le signe de $\Delta E^{\circ}$ (positif) doit être vérifié avant de conclure : ici
l'oxydant le plus fort ( $H^{+}$, $E^{\circ} = 0$) est bien plus oxydant que A $l^{3+}$ ( $E^{\circ} = -1,66$), donc la réaction
d'oxydation de Al par $H^{+}$ est thermodynamiquement très favorisée — cohérent avec la vigueur de la
réaction décrite dans l'énoncé (« contrôler la forte exothermicité »). Une erreur fréquente consiste à
intervertir oxydant et réducteur dans la formule de $log K^{\circ}$, ce qui changerait le signe de l'exposant.

**Question 6 Stratégie.** Le diagramme binaire eau/HN $O_{3}$ (figure 2) présente un maximum de
température au point A (azéotrope) : les deux courbes (liquidus et vaporus) se rejoignent aux trois
points $w = 0$, $w = 0,67$ (point A) et $w = 1$, délimitant deux « lentilles » biphasées de part et d'autre
de l'azéotrope.
**Rédaction.** La courbe intérieure (la plus basse entre $w = 0$ et l'azéotrope, la plus basse aussi
entre l'azéotrope et $w = 1$) est le **liquidus** (courbe d'ébullition); la courbe extérieure (la plus haute)
est le **vaporus** (courbe de rosée) : les deux se rejoignent aux trois points où un seul corps (pur ou
azéotrope) est présent. D'où :
— **Domaine I** (sous le liquidus, toute composition) : **liquide** homogène, seule phase liquide de
composition égale à la composition globale;
— **Domaine II** ( $0 < w < 0,67$, entre les deux courbes) : **liquide + vapeur**, lentille côté eau;
— **Domaine III** ( $0,67 < w < 1$, entre les deux courbes) : **liquide + vapeur**, lentille côté acide
nitrique;
— **Domaine IV** (au-dessus du vaporus, toute composition) : **vapeur** homogène.

$(a) =$ courbe d'ébullition (liquidus) $, (b) =$ courbe de rosée (vaporus)
$\square$

$125$
A
$120$ IV (vapeur)

$115$ (b)
$110$ (a)
) III (L+V)
C $105$ II (L+V)
ř (
$\theta 100$ I (liquide)

$95$
$90$
$85$
$80$
$0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1$
$w_{HNO3}$

**Figure 1** – Reconstruction schématique du diagramme binaire eau/HN $O_{3}$ (trait plein = vaporus
(b), tirets = liquidus (a)) : domaines I (liquide), II et III (biphasés), IV (vapeur), azéotrope en A.

**Commentaire du correcteur.** Le piège de cette question est de croire que le liquidus et
le vaporus sont deux courbes distinctes sur toute la largeur du diagramme : en réalité, pour un
azéotrope, elles ne forment qu'une seule frontière topologique qui se referme sur elle-même trois fois
(aux deux corps purs et à l'azéotrope). Un tracé qui laisserait un « trou » entre les deux courbes au
niveau de $w = 0$ ou $w = 1$ serait incohérent avec l'existence de corps purs à ces compositions (une
seule température d'ébullition possible pour un corps pur).

**Question 7 Stratégie.** Une courbe d'analyse thermique isobare (température en fonction du
temps, à puissance de chauffe constante) montre une rupture de pente à chaque changement du
nombre de phases. Il faut distinguer le cas d'une composition quelconque (rupture en deux points,
pente non nulle entre les deux) du cas de l'azéotrope (plateau).
**Rédaction.** Pour $w_{HNO3} = 0,30$ : lecture graphique, liquidus $\approx 105^{\circ}C$ et vaporus $\approx 118^{\circ}C$ à
cette composition. La courbe d'échauffement isobare montre :
— une montée linéaire (liquide seul, chauffage sensible) jusqu'à $105^{\circ}C$ (début d'ébullition, bulle) :
première rupture de pente, la pente diminue car une partie de la puissance est désormais consom-

mée par la vaporisation (chaleur latente);
— une montée continue mais plus lente de $105$ à $118^{\circ}C$ : au fur et à mesure que le liquide s'appauvrit
en eau (composant le plus volatil de ce côté du diagramme), sa température d'ébullition — donc
celle du système — s'élève en suivant le liquidus vers l'azéotrope;
— une seconde rupture de pente à $118^{\circ}C$ (disparition de la dernière goutte de liquide, point de
rosée) : la pente redevient forte (vapeur seule, chauffage sensible).
Pour $w_{HNO3} = 0,67$ (point A, azéotrope) : la montée linéaire s'arrête à $122^{\circ}C$, où apparaît un
**plateau** de température constante (ébullition à température fixe, comme un corps pur, cf. Q8)
jusqu'à disparition complète du liquide, puis reprise d'une montée linéaire (vapeur seule). $\square$

$w = 0,67$ **(plateau à** $122^{\circ}C$**)**
$122$
$118$

)
ř C( $105 w = 0_{,30}$

$\theta 100$

temps

**Figure 2** – Allure comparée des courbes d'échauffement isobare : $w = 0,30$ (trait plein, deux
ruptures de pente sans plateau) et $w = 0,67$ (tirets, plateau à l'azéotrope).

**Commentaire du correcteur.** Le piège classique est de tracer, pour $w = 0,30$, un plateau entre
les deux ruptures : ce n'est correct que pour un corps pur ou un azéotrope. Pour une composition
quelconque, la température continue de varier pendant toute l'ébullition (variance non nulle, cf. Q8),
avec seulement un changement de pente aux deux extrémités.

**Question 8 Stratégie.** Point A = maximum de température du diagramme = azéotrope. La
question sur le nombre de degrés de liberté est le cœur pédagogique de cette partie : il faut appliquer
la règle des phases à pression fixée puis reconnaître la contrainte supplémentaire propre à l'azéotrope.
**Rédaction.** Le point A est un **azéotrope à maximum** (azéotrope positif) : à cette composition, liquide et vapeur ont exactement la même composition ( $w = 0,67$), si bien que le mélange se
comporte, pour la vaporisation, comme un corps pur : il bout à température constante $122^{\circ}C$ sans
changement de composition globale (vaporisation congruente).
Variance à $P$ fixée pour un système binaire ( $c = 2$) diphasé ( $\varphi = 2$) : $v^{\ast} = c+1-\varphi = 2+1-2 = 1$ :
en général, pour une composition globale quelconque, la température peut varier de façon continue
pendant l'ébullition (c'est ce qui se passe en Q7 pour $w = 0,30$). Mais à l'azéotrope, la contrainte
supplémentaire $x_{liq} = x_{vap}$ (au lieu de deux compositions a priori indépendantes) consomme le degré
de liberté restant :
$v_{azéotrope}^{\ast} = v^{\ast} - 1 = 0 .$

**Interprétation.** Le système est invariant à pression fixée : comme pour un corps pur ( $c = 1$,
$\varphi = 2 \Rightarrow v^{\ast} = 0$), la température d'ébullition ne peut prendre qu'une seule valeur, $122^{\circ}C$, tant que
les deux phases coexistent — d'où le plateau observé en Q7, alors même que le système contient
réellement deux espèces chimiques. $\square$

**Commentaire du correcteur.** L'erreur la plus fréquente est d'appliquer mécaniquement $v^{\ast} =$
$c + 1 - \varphi = 1$ sans revenir sur la spécificité de l'azéotrope, ce qui prédirait à tort une variation de

température pendant l'ébullition de A — en contradiction directe avec l'observation expérimentale
(et avec la définition même d'un azéotrope, qui est défini par $x_{liq} = x_{vap}$).

**Question 9 Stratégie.** À une température fixée dans le fuseau biphasé, les compositions des deux
phases sont données par les intersections de l'horizontale $\theta = 105^{\circ}C$ avec le liquidus et le vaporus;
les masses de chaque phase se calculent par le théorème des moments (conservation de la masse
totale d'acide nitrique).
**Rédaction.** Le mélange global a pour composition $w_{HNO3} = 0,20$, situé dans le domaine II
(biphasé) puisque $105^{\circ}C$ est compris entre le liquidus ( $\approx 103^{\circ}C$ en $w = 0,20$) et le vaporus. Lecture
graphique de l'horizontale à $105^{\circ}C$ :

$x_{liq} \approx 0,30 , x_{vap} \approx 0,05.$

Bilan de matière sur l'acide nitrique, pour une masse totale $m = 1,0 kg$ :

$mw_{HNO3} = m_{liq} x_{liq} + m_{vap} x_{vap}, m_{liq} + m_{vap} = m.$

En posant $m_{vap} = m - m_{liq}$ :

$0,20 = 0,30 \frac{m_{liq}}{m} + 0,05\Bigl(1 - \frac{m_{liq}}{m}\Bigr) =\Rightarrow 0,25 \frac{m_{liq}}{m} = 0,15 =\Rightarrow \frac{m_{liq}}{m} = 0,60.$

$m_{liq} = 0,60 kg , m_{vap} = 0,40 kg$

$\square$

**Commentaire du correcteur.** Les valeurs $x_{liq}$ et $x_{vap}$ sont des lectures graphiques : la méthode
(théorème des moments, appui sur la conservation de la masse d'acide nitrique) est ce qui est
évalué, pas la troisième décimale d'une lecture de graphe millimétré. Un contrôle de cohérence utile :
$x_{vap} < w_{global} < x_{liq}$ doit toujours être vérifié (le point global est nécessairement entre les deux
branches de la lentille).

**Question 10 Stratégie.** La distillation « jusqu'à séparation complète » d'un mélange dont la
composition est du côté eau de l'azéotrope ( $0,40 < 0,67$) ne peut pas franchir l'azéotrope : c'est une
conséquence directe de la forme du diagramme (Q6), pas un résultat supplémentaire à démontrer.
**Rédaction.** Puisque le liquidus et le vaporus se rejoignent exactement en A ( $w = 0,67$), aucune
distillation, même parfaite (colonne à plateaux théoriques infinis), ne peut produire de distillat plus
riche que l'eau pure ni de résidu plus riche que l'azéotrope : l'azéotrope agit comme une « cloison »
infranchissable par simple distillation. Comme $w = 0,40 < 0,67$, le côté « eau » du diagramme est
concerné :

distillat : eau pure $(w = 0) ,$ résidu : mélange azéotropique $(w = 0,67, \theta = 122^{\circ}C) .$

Bilan de matière sur l'acide nitrique ( $m = 1,0$ kg, $w_{global} = 0,40$), avec $x_{distillat} = 0$ :

$mw_{global} = m_{résidu} x_{azéotrope} =\Rightarrow m_{résidu} = \frac{mw_{global}}{x_{azéotrope}} = \frac{1,0 \times 0,40}{0,67} \approx 0,40 \times \frac{3}{2},$

$m_{résidu} \approx 0,60 kg , m_{distillat} \approx 0,40 kg .$
$\square$

**Commentaire du correcteur.** C'est très exactement la raison pour laquelle l'acide nitrique
commercial « concentré » du commerce est vendu à $\approx 68\%$ en masse (proche de l'azéotrope) :
au-delà, une distillation simple ne permet plus de le concentrer. Le piège est de répondre « eau +
acide nitrique pur » en oubliant la limitation par l'azéotrope, ce qui contredirait le tracé même du
diagramme fourni en figure 2.

**I.3 – Obtention de sels d'aluminium par électrolyse**

**Question 11 Stratégie.** Il s'agit de représenter le montage : deux électrodes d'aluminium immergées dans une solution basique contenant l'acide téréphtalique, reliées à un générateur, avec le sens
conventionnel des porteurs de charge (électrons dans les fils, ions dans la solution).
**Rédaction.**

$e^{-}$ (fil ext.)
générateur
Al (anode, +Al) (cathode, –)

H $O^{-}$
NaOH (pH 14)
+ acide téréphtalique
N $a^{+}$, [Al(OH) $4]^{-}$

**Figure 3** – Cellule d'électrolyse : anode (Al, oxydation, dissolution) à gauche, cathode (Al, réduction, dégagement de $H_{2}$) à droite; les cations migrent vers la cathode, les anions vers l'anode
(flèches dans l'électrolyte), les électrons circulent de l'anode vers la cathode par le circuit extérieur
en passant par le générateur.

**Rôle de la soude.** La soude fixe le pH à 14, ce qui (i) déprotone l'acide téréphtalique (pK $a_{1} =$
$3,5$, pK $a_{2} = 4,5 \ll 14$) en dibase téréphtalate BD $C^{2-}$, très soluble, alors que l'acide neutre BDC $H_{2}$
est peu soluble ( $s = 1,02 \cdot 10^{-4} mol \cdot L^{-1}$, donnée) : la soude **augmente donc fortement la**
**solubilité** de l'acide téréphtalique en le déplaçant vers sa forme totalement déprotonée; (ii) assure
une conductivité suffisante de l'électrolyte (ions N $a^{+}$/H $O^{-}$, bons porteurs de charge, cf. table des
conductivités ioniques molaires). $\square$

**Commentaire du correcteur.** Le sens des flèches est le point à ne pas manquer : dans l'électrolyte, les cations migrent vers la cathode et les anions vers l'anode (sens opposé au sens conventionnel
du courant dans les fils métalliques). Une confusion fréquente est de faire circuler les électrons dans
la solution.

**Question 12 Stratégie.** Seuls Al et l'eau sont électroactifs (donnée) : il faut lister, sans encore
trancher, toutes les demi-réactions envisageables à chaque électrode compte tenu du pH imposé (14).
**Rédaction.** À l' **anode** (oxydation), deux réactions envisageables :

$Al(s) + 4HO^{-}(aq) -\rightarrow [Al(OH)_{4}]^{-}(aq) + 3e^{-}$ ou $4HO^{-}(aq) -\rightarrow O_{2}(g) + 2H_{2}O(\ell) + 4e^{-} .$

À la **cathode** (réduction), deux réactions envisageables :

$2H_{2}O(\ell) + 2e^{-} -\rightarrow H_{2}(g) + 2HO^{-}(aq)$ ou $[Al(OH)_{4}]^{-}(aq) + 3e^{-} -\rightarrow Al(s) + 4HO^{-}(aq) .$

$\square$

**Commentaire du correcteur.** Écrire les équations en milieu basique avec H $O^{-}$ (et non $H^{+}$) est
indispensable ici (pH=14) : une écriture avec $H^{+}$ serait dimensionnellement correcte mais contraire
à l'esprit de la question, qui précise « en tenant compte des conditions de l'électrolyse ».

**Question 13 Stratégie.** Il faut transposer les $E^{\circ}$ (donnés à pH=0) au pH réel de travail (14)
par Nernst, puis comparer les couples en présence pour trancher laquelle des deux oxydations (resp.
réductions) l'emporte.

**Rédaction.** Couple $[Al(OH)_{4}]^{-}/Al$ : en écrivant la demi-réaction avec $H^{+}$, $[Al(OH)_{4}]^{-} +4H^{+} +$
$3e^{-} \rightarrow Al(s) + 4H_{2}O$,

$E = E^{\circ}(pH0) + \frac{0,06}{3} log\bigl([H^{+}]^{4}\bigr) = E^{\circ}(pH0) - \frac{4 \times 0,06}{3} pH = -1,18 - 0,08 \times 14 = -2,30 V .$

Couple $O_{2}$/ $H_{2}$ O ( $n = 4$, 4 $H^{+}$ échangés) : $E \circ ) - 0,06pH = 1,23 - 0,84 = 0,39 V$ . Couple
$+ + \frac{= E (pH0}{-0,84 V}$
H / $H_{2}$ ( $n = 2$, 2 H ) : $E = 0 - 0,06 \times 14 =$ .

En ajoutant les surpotentiels donnés à pH=14 sur Al(s), le potentiel de seuil (onset) auquel
chaque réaction devient effective vaut :

$E_{anode}(Al \rightarrow [Al(OH)_{4}]^{-}) = -2,30+\eta^{a} = -2,30+0,5 = -1,80 V, E_{anode}(O_{2}) = 0,39+1,0 = 1,39 V.$

$E_{cathode}(H_{2}) = -0,84 + \eta^{c} = -0,84 - 1,0 = -1,84 V.$

Puisque $-1,80 V \ll 1,39 V$, la dissolution de l'aluminium démarre pour un potentiel d'anode bien
plus facile à atteindre que le dégagement de dioxygène : c'est donc **l'oxydation de Al(s)** qui l'emporte à l'anode. Aucun surpotentiel n'est fourni pour la réduction de l'aluminate en Al(s) (réaction
par ailleurs peu vraisemblable sur une électrode d'aluminium neuf, en aluminate dilué) : c'est donc
**la réduction de l'eau** qui opère à la cathode.

Anode : Al(s) $+ 4HO^{-} \rightarrow [Al(OH)_{4}]^{-} + 3e^{-}$ Cathode : $2H_{2}O + 2e^{-} \rightarrow H_{2} + 2HO^{-}$

$\square$

**Commentaire du correcteur.** Le point délicat est le transfert de $E^{\circ}$ de pH $= 0$ à pH $= 14$ :
le coefficient devant pH dépend du nombre de $H^{+}$ échangés rapporté au nombre d'électrons ( $4H^{+}$
pour $3e^{-}$ dans le couple de l'aluminate, soit un coefficient $4/3 \times 0,06$ et non $0,06$ tout court) — une
erreur ici change complètement la conclusion.

**Question 14 Stratégie.** Sur un diagramme intensité-potentiel, la tension minimale d'électrolyse
est l'écart entre le potentiel de « départ » (seuil) de la branche anodique retenue et celui de la branche
cathodique retenue (Q13), les deux étant atteintes au même courant.
**Rédaction.**

$-_{1,80}$ **V** $i 1_{,39}$ **V**

**O** $2$**/H** $2$ **O**
**anode : Al/[Al(OH)** $4]^{-}$ **(jamais atteinte)**

$E$

**cathode**
**H** $2$ **O/H** $2$

$-1,84$ **V**

**Figure 4** – Courbes intensité-potentiel schématiques (allure qualitative, échelle non respectée) sur
les deux électrodes d'aluminium : la branche cathodique ( $H_{2}$ O/ $H_{2}$) démarre à $-1,84$ V, la branche
anodique retenue (Al/[Al(OH$)_{4}]^{-}$) démarre à $-1,80$ V, bien avant la branche $O_{2}$/ $H_{2}$ O ( $1,39$ V).

$U_{min} = E_{anode} - E_{cathode} = -1,80 - (-1,84) = 0,04 V .$

**Équation de l'électrolyse.** En égalant les électrons échangés (ppcm $(3,2) = 6$) :

$2 \times \bigl[Al + 4HO^{-} \rightarrow [Al(OH)_{4}]^{-} + 3e^{-}\bigr] + 3 \times \bigl[2H_{2}O + 2e^{-} \rightarrow H_{2} + 2HO^{-}\bigr]$

donne, après simplification des $HO^{-}$ ( $8 - 6 = 2$ restants) et division par 2 :

$Al(s) + HO^{-}(aq) + 3H_{2}O(\ell) -\rightarrow [Al(OH)_{4}]^{-}(aq) + \frac{3}{2} H_{2}(g) .$

$\square$

**Commentaire du correcteur.** L'écart théorique trouvé ( $0,04$ V) est faible : c'est la conséquence
directe des surpotentiels donnés, qui rapprochent les deux seuils. Il ne faut pas s'en étonner ni
tenter de le « corriger » : c'est cette faible valeur qui rend cohérente l'interprétation demandée
en Q15 (l'essentiel de la tension appliquée, $1,0$ V, sert alors à autre chose que vaincre les seuils
thermodynamique et cinétique des réactions).

**Question 15 Stratégie.** Comparer la tension appliquée ( $1,0$ V) à la tension minimale calculée
( $0,04$ V, Q14) : l'écart doit être attribué à un phénomène physique identifiable.
**Rédaction.** L'écart $1,0-0,04 = 0,96 V$ est très supérieur à la tension minimale nécessaire pour
amorcer les réactions électrochimiques : il correspond très majoritairement à la **chute ohmique** $RI$
dans l'électrolyte, c'est-à-dire à la résistance de la solution elle-même (loi d'Ohm généralisée pour un
conducteur ionique). Cette résistance est d'autant plus importante que la solution est peu concentrée
en porteurs de charge mobiles (ions N $a^{+}$, H $O^{-}$, BD $C^{2-}$/BDC $H^{-}$), ce qui est cohérent avec le très
faible courant obtenu ( $50$ mA) malgré une tension appliquée dix fois supérieure à la tension seuil. $\square$

**Commentaire du correcteur.** Il ne faut pas invoquer un phénomène supplémentaire non prévu
par les données (aucune autre demi-réaction n'a de seuil proche de $1,0$ V) : la chute ohmique est
la seule explication cohérente avec l'ensemble des données fournies (conductivités ioniques molaires
modestes, intensité imposée très faible).

**Question 16 Stratégie.** Calculer la masse d'aluminium théoriquement consommée par la loi de
Faraday (à partir de $I$, $t$ et $n = 3$ électrons par Al), puis comparer à la masse réellement mesurée.
**Rédaction.** Charge électrique transférée pendant $t = 3600$ s à $I = 50$ mA :

$Q = I t = 0,050 \times 3600 = 180 C.$

Quantité de matière théorique d'aluminium consommée ( $n = 3$ électrons par atome d'Al oxydé) :

$n(Al)_{théo} = \frac{Q}{3F} = \frac{180}{3 \times 10^{5}} = 6,0 \cdot 10^{-4} mol, m_{théo} = 6,0 \cdot 10^{-4} \times 27 \approx 16,2 mg (\approx 16 mg).$

Rendement faradique :
$m_{réelle}$
$\eta_{F} = = \frac{14}{16} = \frac{7}{8} \approx 0,88 (88\%) .$
$m_{théo}$
$\square$

**Commentaire du correcteur.** Un rendement faradique inférieur à $100\%$ indique qu'une fraction de la charge électrique transférée ne contribue pas à la dissolution nette de l'aluminium : formation partielle d'une pellicule d'oxyde/hydroxyde passivante consommant du courant sans dissolution
utile, et/ou dégagement mineur concurrent de dioxygène à l'anode. La conclusion attendue est que
l'électrolyse, bien que fonctionnelle, n'est pas parfaitement efficace — cohérent avec la faible tension
de fonctionnement (Q14-15) qui laisse la porte ouverte à des réactions secondaires marginales.

**Partie II – L'acide téréphtalique**

**Question 17 Stratégie.** Le PET est un polyester : le groupe fonctionnel formé lors de sa synthèse
est donc l'ester, obtenu par polycondensation d'un diacide et d'un diol.
**Rédaction.** Le groupe fonctionnel à l'origine de la formation du PET est la fonction **ester**
(polyestérification d'un diacide et d'un diol, avec élimination d'eau).

$O O$

acide téréphtalique BDC $H_{2} : HO OH$

éthylène glycol (autre monomère) : $HO CH_{2} CH_{2} OH$
$\square$

**Commentaire du correcteur.** Le nom « téréphtalique » (para) impose la substitution $1,4$ du
cycle benzénique : une formule en position $1,2$ (phtalique) ou $1,3$ (isophtalique) serait une erreur de
lecture du nom, pas seulement un détail graphique.

**Question 18 Stratégie.** La solution titrée contient deux acides : l'acide sulfurique en excès (fort,
diacide) et l'acide téréphtalique libéré (faible, diacide, pK $a_{1} = 3,5$ et pK $a_{2} = 4,5$ très proches). Il
faut relier les deux équivalences observées aux deux populations d'acidité.
**Rédaction.** Comme pK $a_{2}(H_{2}SO_{4}) \approx 2 \ll$ pK $a_{1}(BDCH_{2}) = 3,5$, les deux protons de $H_{2}$ S $O_{4}$
sont neutralisés **avant** que BDC $H_{2}$ ne commence à perdre le sien : le premier saut, à $V_{e1} = 16$ mL,
correspond donc à la neutralisation complète (deux protons) de l'acide sulfurique en excès. Comme
$\Delta$ pKa $= 4,5 - 3,5 = 1$ est trop faible pour séparer deux sauts distincts, les deux acidités de BDC $H_{2}$
sont neutralisées en un seul saut global, à $V_{e2} = 29$ mL. Équations support du titrage :

$H_{3}O^{+} + HO^{-} -\rightarrow 2H_{2}O (0 \leq V \leq V_{e1})$

$BDCH_{2} + 2HO^{-} -\rightarrow BDC^{2-} + 2H_{2}O (V_{e1} \leq V \leq V_{e2}).$

Cette lecture explique l'allure des courbes (figure 4) : un premier saut de pH modeste (tamponné
juste après par la présence de BDC $H_{2}$ non encore attaqué) puis un saut net et ample vers $V_{e2} = 29$
mL; sur la conductimétrie, un minimum marqué peu après $V_{e1}$ (la neutralisation de $H_{2}$ S $O_{4}$ remplace
$H_{3}O^{+}$, très conducteur, par N $a^{+}$, l'ion BDC $H^{-}$ formé étant lui-même peu conducteur) suivi d'une
remontée régulière (accumulation de N $a^{+}$ et BD $C^{2-}$) après $V_{e2}$. $\square$

**Commentaire du correcteur.** Le piège est de chercher **deux** sauts distincts pour les deux
acidités de BDC $H_{2}$ (pK $a_{1}$ et pK $a_{2}$) : avec $\Delta$ pKa $= 1$, les deux équivalences successives ne sont pas
résolues expérimentalement (il faudrait $\Delta$ pKa $\gtrsim 4$) — c'est un point de méthode général sur les
titrages polyacides à relire attentivement sur toute épreuve de chimie analytique.

**Question 19 Stratégie.** Le saut $V_{e2} - V_{e1}$ correspond exactement aux deux protons acides de
BDC $H_{2}$ (Q18) : on en déduit $n(BDCH_{2})$, à comparer à la quantité théorique attendue à partir de
la masse de PET hydrolysé.
**Rédaction.**

$n(BDCH_{2})_{obtenu} = \frac{C_{b} (V_{e2} - V_{e1})}{2} = \frac{2,0 \cdot 10^{-2} \times (29 - 16) \cdot 10^{-3}}{2} = 1,3 \cdot 10^{-4} mol.$

$n(BDCH_{2})_{théo} = \frac{m(PET)}{M(motif)} = \frac{40 \cdot 10^{-3}}{192} = 2,08 \cdot 10^{-4} mol$

(chaque motif du PET fournit exactement un équivalent d'acide téréphtalique par hydrolyse totale).

$\eta = \frac{1,3 \cdot 10^{-4}}{2,08 \cdot 10^{-4}} \approx 0,62 (62\%) .$

$\square$

**Commentaire du correcteur.** Le facteur $2$ au dénominateur (BDC $H_{2}$ est un diacide) est
l'écueil principal : l'oublier double artificiellement le rendement calculé. Un rendement de $62\%$, inférieur à $100\%$, est cohérent avec les nombreuses étapes de manipulation (filtration, lavages, transferts)
qui entraînent chacune une perte de matière.

**Partie III – Formation du MIL-53(Al) en mode continu**

**Question 20 Stratégie.** Bilan de matière en régime permanent sur un réacteur parfaitement agité
continu (RPAC) : la concentration de sortie se déduit directement du taux de conversion.
**Rédaction.** Par définition du taux de conversion $X = 0,80$ appliqué à $Al^{3+}$ :

$c(Al^{3+})_{sortie} = c_{0} (1 - X) = 1,0 \times (1 - 0,80) = 0,20 mol \cdot L^{-1} .$

$\square$

**Commentaire du correcteur.** Question de mise en jambe sur le RPAC, sans piège : elle prépare
directement Q21.

**Question 21 Stratégie.** Pour un RPAC en régime permanent avec une cinétique d'ordre 1 (réactif
limitant A $l^{3+}$, les deux autres réactifs en large excès), l'équation de bilan de matière relie directement
$\tau$, $k$ et $X$.
**Rédaction.** Bilan de matière sur A $l^{3+}$ en régime permanent dans le RPAC (vitesse évaluée aux
conditions de sortie, car réacteur parfaitement agité) :

$c_{0}X = k c_{0}(1 - X)\tau =\Rightarrow \tau = \frac{X}{k(1 - X)} = \frac{0,80}{5,0 \times 0,20} = \frac{0,80}{1,0} = 0,80 min .$

$\mathcal{V} = \tau Q = 0,80 \times 300 = 240 L .$
$\square$

**Commentaire du correcteur.** L'équation de bilan d'un RPAC (vitesse évaluée à la sortie,
contrairement à un réacteur piston où elle varie le long du réacteur) est le point de méthode à ne pas
confondre; c'est elle qui explique que $\tau$ ne s'obtienne pas par simple intégration de la loi de vitesse
comme en réacteur fermé.

**Question 22 Stratégie.** Bilan enthalpique sur le RPAC adiabatique en régime permanent : la
puissance thermique libérée par la réaction est intégralement absorbée par l'échauffement sensible
du flux sortant.
**Rédaction.** Puissance chimique libérée (réaction exothermique, $\Delta_{r}H^{\circ} < 0$), pour un débit
molaire réagi $Qc_{0} X$ :

$\mathcal{P}_{chimique} = -\Delta_{r}H^{\circ}\times Qc_{0} X = 65 kJ \cdot mol^{-1}\times300 L \cdot min^{-1}\times1,0 mol \cdot L^{-1}\times0,80 = 15600 kJ \cdot min^{-1}.$

Puissance thermique absorbée par le débit massique $m\dot = \rho Q = 300 kg \cdot min^{-1}$ :

$\mathcal{P}_{sensible} = m\dot C_{moy} \Delta T = 300 \times 5 \times \Delta T = 1500\Delta T (kJ \cdot min^{-1}).$

Bilan adiabatique ( $\mathcal{P}_{chimique} = \mathcal{P}_{sensible}$) :

$\Delta T = \frac{15600}{1500} = 10,4 K .$

**Commentaire.** L'échauffement, positif, est cohérent avec le caractère exothermique de la réaction;
un $\Delta T$ de l'ordre de $10 K$ reste modéré (pas d'emballement thermique à ce régime), ce qui valide
a posteriori l'hypothèse de fonctionnement adiabatique sans danger particulier pour l'intégrité du
solide formé. $\square$

**Commentaire du correcteur.** Attention au signe : $\Delta_{r}H^{\circ} < 0$ (exothermique) donne bien
$\Delta T > 0$ (échauffement), pas un refroidissement. Une manière rapide de vérifier l'ordre de grandeur :
$65 kJ \cdot mol^{-1} \times0,80 mol \cdot L^{-1} = 52 kJ$ par litre traité, à comparer à $5 kJ \cdot K^{-1}$ par kilogramme (soit
par litre, $\rho \approx 1 kg \cdot L^{-1}$) : $52/5 = 10,4$ K, cohérent.

**Partie IV – Étude de la liaison aluminium-oxygène dans le MIL-53(Al)**

**IV.1 – Diagramme des OM du complexe d'aluminium plan-carré**

**Question 23 Stratégie.** Le diagramme énergétique complet (figure 6) est fourni par l'énoncé :
il s'agit seulement d'identifier, parmi les 8 OM du complexe, les 4 les plus basses en énergie, et de
représenter leur allure conventionnelle (comme celle donnée pour les 4 SALC du fragment $L_{4}$), en
s'appuyant sur les symétries en présence. Le fragment $L_{4}$ (4 ligands $\sigma$-donneurs sur les axes $Ox$ et
$Oy$) forme 4 combinaisons linéaires (SALC) de symétries $a_{1g}$ (totalement symétrique), $b_{1g}$ (alternée)
et $e_{u}$ (paire dégénérée); l'aluminium n'apporte que ses orbitales de valence $3s$ ( $a_{1g}$), $3p_{x},3p_{y}$ ( $e_{u}$) et
$3p_{z}$ ( $a_{2u}$, perpendiculaire au plan des ligands) — **aucune orbitale** $d$ n'est disponible sur un élément
principal comme Al, ce qui interdit toute interaction avec la SALC $b_{1g}$.
**Rédaction.** Les recouvrements symétrie-compatibles donnent :
— $\Phi_{1}$ (la plus basse, non dégénérée) : combinaison liante de $3s(Al)$ avec la SALC totalement symétrique $a_{1g}$ des 4 ligands (tous en phase);
— $\Phi_{2},\Phi_{3}$ (paire dégénérée) : combinaisons liantes de $3p_{x},3p_{y}(Al)$ avec la SALC $e_{u}$ (chaque orbitale
$p$ recouvre 2 ligands en phase, 2 en opposition de phase, les deux combinaisons étant orthogonales
entre elles);
— $\Phi_{4}$ (non dégénérée) : la SALC $b_{1g}$ (alternance de phase sur les 4 ligands) n'a aucun partenaire
de symétrie compatible sur Al (il faudrait une orbitale $d_{x}2_{-y}2$, absente) : elle reste **non liante**,
portée essentiellement par les ligands, à une énergie proche de leur énergie propre.

$\Phi_{1} :$ liante $(a_{1g}) , \Phi_{2},\Phi_{3} :$ liantes (dégénérées) $(e_{u}) , \Phi_{4} :$ non liante $(b_{1g},$ portée par $L_{4})$

énergie

$\Phi_{8}$ ( $a_{1g}^{\ast}$, antiliante)

$\Phi_{7}$ ( $e_{\ast u}^{\ast}$, antiliante)
$\Phi_{6}$ ( $e_{u}$, antiliante)

$\Phi_{5}$ ( $a_{2u}$, non liante, $3p_{z}$ pur)

$\Phi_{4}$ ( $b_{1g}$, non liante)

$\Phi_{3}$ ( $e_{u}$, liante)
$\Phi_{2}$ ( $e_{u}$, liante)

$\Phi_{1}$ ( $a_{1g}$, liante)

**Figure 5** – Diagramme énergétique qualitatif des 8 OM du complexe [Al $L_{4}$] plan-carré (les flèches
figurent le remplissage à 8 électrons de valence, Q24) : $\Phi_{1}$ à $\Phi_{3}$ liantes, $\Phi_{4}$ et $\Phi_{5}$ non liantes, $\Phi_{6}$ à
$\Phi_{8}$ antiliantes.

$\square$

**Commentaire du correcteur.** Le piège principal est d'oublier qu'un élément principal comme
l'aluminium ne dispose pas d'orbitales $d$ : c'est cette absence, et elle seule, qui rend $\Phi_{4}$ non liante
plutôt que liante — un raisonnement calqué sans réflexion sur un complexe de métal de transition
(où la symétrie $b_{1g}$ trouverait un partenaire $d_{x}2_{-y}2$) serait donc hors de propos ici.

**Question 24 Stratégie.** Remplir les 8 OM par les 8 électrons de valence du complexe en respectant
le principe de Pauli et la règle de Hund, puis identifier HO et BV.
**Rédaction.** En remplissant par énergie croissante : $\Phi_{1}$ (2 $e^{-}$), $\Phi_{2},\Phi_{3}$ (4 $e^{-}$), il reste $8 - 6 = 2$
électrons pour $\Phi_{4}$ (non dégénérée) : ils s'y placent tous les deux (appariés).

HO $= \Phi_{4} ($ non liante$, b_{1g}) ,$ BV $= \Phi_{5} ($ non liante$, a_{2u},$ essentiellement $3p_{z}(Al)$ vide$)$

$\square$

**Commentaire du correcteur.** Le résultat clé, réutilisé en Q25-27, est que la BV du complexe
est une orbitale vide, essentiellement localisée sur l'orbitale $3p_{z}$ de l'aluminium, **orientée perpen-**diculairement au plan du complexe : c'est cette direction $Oz$ libre qui va permettre l'approche
axiale du ligand pontant hydroxo (Q25-27).

**IV.2 – Interactions avec le ligand hydroxo H** $O^{-}$

**Question 25 Stratégie.** Construire qualitativement les OM de H $O^{-}$ à partir des orbitales de
valence $2s(O)$, $2p(O)$ et $1s(H)$, en ne retenant que les interactions dont l'écart énergétique est
inférieur à $10$ eV (consigne de l'énoncé).
e $\vert$ V$-$, $1$ **R** i $7$ n **é**$,$ t $6$ **d** e$-$ r **a** a **c** c $($ **t**$-$ t **i** i **o** o $1$ **n** n $3,$**.** $6$ nÉ$)$ é $\vert$ gc $=$ alirgt $4$ és$,$ e $0$ d:eiVs $2$ p $s$ o( $(<$ n $O$ ib $1)$ l $0$ erseeVs:t,e $\vert E$ inn $($ to $2$ enr $sa^{O}$ lci$)$ tai$-$ notne $E$,r $($ ed $1$ toe $sn^{H}$ uub$)$ el $\vert$ e)t. $=$ Slie $\vert$ bu$-$ rlee $3$ lp $3$'or$,9$ orbf$-$ oitna $($ dl$-$)e; $123p\vert,E6$ d$)($ e $\vert2p$ l $='_{O}$ ox$)2$ y$-0$ g$,$ è $3E$ nee $($ V $1$ o $sr_{H}$ (ie $>)$ n $\vert$ t $1$ é $=0$ e

le long de la liaison O–H (disons $2p_{z}^{O}$) interagit avec $1s_{H}$ : elle donne une combinaison liante $\sigma_{OH}$
(basse) et antiliante $\sigma_{OH}^{\ast}$ (haute, vide). Les deux autres orbitales $2p$ de l'oxygène, perpendiculaires à
l'axe O–H, n'ont pas de partenaire sur H (orbitale $1s$, non directionnelle) : elles restent **non liantes**,
dégénérées, portant chacune un doublet libre.

Remplissage (H $O^{-}$ : 8 électrons de valence — 6 de O, 1 de H, 1 pour la charge) : $2s_{O}$ non liante
(2 $e^{-}$), $\sigma_{OH}$ liante (2 $e^{-}$), les deux doublets non liants perpendiculaires (4 $e^{-}$). $\sigma_{OH}^{\ast}$ reste vide.

OF de H $O^{-} :$ HO $=$ doublets non liants sur O (dégénérés) $,$ BV $= \sigma_{OH}^{\ast} ($ vide, non pertinente ici$)$

énergie

$\sigma_{OH}^{\ast}$ (antiliante, vide)

doublets non liants sur O (dégénérés, **HO**)

$\sigma_{OH}$ (liante)

$2s_{O}$ (non liante, profonde)

**Figure 6** – Diagramme énergétique qualitatif de H $O^{-}$ : deux doublets non liants perpendiculaires
à l'axe O–H forment la HO (orbitales frontalières).

$\square$

**Commentaire du correcteur.** Le critère numérique donné (écart $< 10$ eV) est décisif : il
élimine explicitement l'interaction $2s_{O}$– $1s_{H}$ ( $20,3$ eV) tout en conservant $2p_{O}$– $1s_{H}$ ( $4,0$ eV). Oublier
de vérifier ce critère pour chaque paire d'orbitales conduirait à un diagramme erroné (typiquement
en incluant à tort $2s_{O}$).

**Question 26 Stratégie.** H $O^{-}$, nucléophile, apporte un doublet (HO, non liante); le complexe
[Al $L_{4}$], électrophile sur son axe $Oz$, offre sa BV vide (Q24). L'approche selon $Oz$ (donnée de l'énoncé)
aligne exactement ces deux orbitales frontalières.
**Rédaction.** L'interaction dominante est un recouvrement **donneur-accepteur** de type $\sigma$ :
le doublet non liant de H $O^{-}$ orienté selon $Oz$ (une des deux orbitales non liantes de la question
précédente) se recouvre frontalement avec la BV du complexe ( $\Phi_{5}$, essentiellement $3p_{z}(Al)$ vide),
formant une nouvelle liaison de coordination Al–O.

HO $(HO^{-},$ doublet non liant selon $Oz) -\rightarrow$ BV $([AlL_{4}], \Phi_{5} \approx 3p_{z}(Al))$

H

O

recouvrement $\sigma$

[Al $L_{4}$]

**Figure 7** – Recouvrement frontalier : doublet non liant de H $O^{-}$ (orienté selon $Oz$) donnant dans
la BV vide, orientée selon $Oz$, du complexe [Al $L_{4}$].

$\square$

**Commentaire du correcteur.** L'identification correcte du doublet non liant de H $O^{-}$ comme
HO (et non $\sigma_{OH}$, plus basse en énergie et engagée dans la liaison O–H) est essentielle : c'est un
doublet non-liant, disponible et non engagé, qui joue le rôle de nucléophile — exactement comme
pour N $H_{3}$ ou $H_{2}$ O en tant que ligands classiques.

**Question 27 Stratégie.** H $O^{-}$ possède, d'après Q25, deux doublets non liants disponibles (les deux
orbitales $2p$ perpendiculaires à O–H), et non un seul : la géométrie coudée de l'oxygène (hybridation
de type s $p^{3}$) place ces deux doublets de part et d'autre de l'axe O–H, ce qui permet une double
coordination.
**Rédaction.** Puisque H $O^{-}$ dispose de **deux** doublets non liants orientés dans des directions
différentes (non colinéaires), chacun peut se recouvrir avec la BV vide (orbitale $3p_{z}$) d'un complexe
[Al $L_{4}$] différent, situé de chaque côté de l'oxygène. C'est exactement la géométrie observée dans le
MIL-53(Al) (figure 5, ligands hydroxo « OH trans » reliant deux octaèdres successifs) : le ligand
hydroxo agit comme un **pont** ( $\mu_{2}$-OH) entre deux unités [Al $L_{4}$], chaque doublet servant à une des
deux liaisons de coordination.

H $O^{-}$ ponte deux complexes plan carré car il possède deux doublets non liants disponibles, chacun donnant dans la BV ( $3p_{z}$) d'un complexe différent.

$\square$

**Commentaire du correcteur.** C'est la conclusion la plus importante de toute la partie IV, car
elle explique directement, à l'échelle orbitalaire, l'architecture en chaînes du MIL-53(Al) décrite en
introduction de la partie (figure 5) : sans ce second doublet disponible, le matériau ne pourrait pas
former de chaînes infinies d'octaèdres reliés par des ponts hydroxo.

## Problème 2 : synthèse de 1,3-oxazines

**Partie I – Formation d'un succinimide à partir de l'acide (+)-tartrique**

**I.1 – Étude stéréochimique de l'acide (+)-tartrique**

**Question 28 Stratégie.** Il faut attribuer le descripteur R/S à chacun des deux carbones stéréogènes en appliquant les règles de priorité de Cahn-Ingold-Prelog (CIP) à partir de la représentation
topologique spatiale donnée (figure 8), en respectant scrupuleusement les liaisons en avant (triangle
plein) et en arrière (non représentées ici, déduites par défaut) de la figure.
**Rédaction.** La molécule HOOC–CH(OH)–CH(OH)–COOH possède deux carbones stéréogènes,
C2 et C3. Sur chacun, les quatre substituants sont : OH, H, COOH (carbone voisin de type carbonyle
$(O,O,O)$ en duplication CIP) et l'autre CH(OH)COOH (sous-ensemble $(O,C,H)$). Comparaison :
OH (priorité 1, atome O directement lié) $>$ COOH voisin, dont l'atome de carbone porte $(O,O,O)$
(priorité 2) $>$ l'autre CH(OH)(COOH), dont le carbone porte $(O,C,H)$ (priorité 3) $>$ H (priorité
4).
Sur la figure 8 (chaîne en zigzag), l'hydrogène implicite de chaque stéréocentre est représenté
en arrière (convention de la figure, OH en triangle plein vers l'avant) : on regarde donc directement la figure, H étant déjà placé à l'opposé de l'observateur. Sur C2 (sommet bas du zigzag, OH
pCzioHgizn(aOtgaH,nOt)CHvOerpOsoHlienetbananhst-aavuvetar-nsdtrl)eoi:theea)nu,tlp-eaasvreacnnosut)dr,aeunrtnot $1$ raat $\rightarrow$ iisoonn $2$ ne $\rightarrow$ setm **h** $3$ e **o** n( **r** tO **a** i **i** dH **r** e **e** net:ni **C** qbu **2** aes **=** ( $\rightarrow$ O **R** HC.eSOnuOrhH **C** au **3** etn( $\rightarrow$ shomaCumOt-eOgtaHhuacvhuoetisd $\rightarrow$ iun

en bas-droite $\rightarrow$ CH(OH)COOH en bas-gauche) donne également le sens **horaire** : **C3 = R**.

$(2R,3R)$

**Nom officiel :** acide $(2R,3R)$-2,3-dihydroxybutanedioïque. $\square$

**Commentaire du correcteur.** Le piège classique est d'oublier de comparer correctement les
deux substituants carbonés (les deux groupes CH(OH)COOH voisins) : c'est bien le carbone carboxylique (ensemble $(O,O,O)$ par duplication de la double liaison) qui l'emporte sur le carbone méthine
voisin (ensemble $(O,C,H)$), et non l'inverse — une confusion fréquente vient du fait que les deux
substituants « ont l'air » similaires à première vue.

**Question 29 Stratégie.** Une molécule à deux stéréocentres possède en général $2^{2} = 4$ stéréoisomères de configuration, sauf en cas de symétrie interne (élément de symétrie $S_{n}$) faisant coïncider
deux d'entre eux : c'est le cas ici, la molécule étant symétrique (mêmes substituants aux deux
extrémités), ce qui produit une forme méso.
**Rédaction.** Les quatre combinaisons $(2R,3R)$, $(2S,3S)$, $(2R,3S)$ et $(2S,3R)$ ne donnent que
**trois** entités distinctes, car $(2R,3S)$ et $(2S,3R)$ décrivent la même molécule achirale (superposable
à son image miroir grâce au plan de symétrie interne qui échange C2 et C3) : c'est la forme méso.

$3$ stéréoisomères de configuration

——— m $\left(22$ é $RS$ s$,,$ o $33S(R2\right)R$,,n$,$ n $3$ oo $S$ tté$)$ é« $\equiv$ «(( $($–+ $2$) $S$)»$,$ » $3$: $R$ (él$)$ n'aa:cnaitdciehominraaèltr.uerdeul);précédent;

Les deux premiers sont énantiomères l'un de l'autre; chacun est diastéréoisomère du méso. $\square$

**Commentaire du correcteur.** L'erreur la plus fréquente est de compter $4$ stéréoisomères en
manquant la coïncidence $(2R,3S) \equiv (2S,3R)$ : c'est justement l'existence de cette forme méso, structuralement identique aux deux ordres d'écriture, qui fait de l'acide tartrique l'exemple pédagogique
classique du couple diastéréoisomères/énantiomères — le même concept est directement réutilisé en
Q49 (stéréochimie du produit 13).

**Question 30 Stratégie.** Le signe « $(+)$ » désigne le pouvoir rotatoire, une grandeur mesurée
expérimentalement, non déductible de la seule configuration R/S.
**Rédaction.** L'adjectif associé à « $(+)$ » est **dextrogyre** : un composé dextrogyre dévie le plan de
polarisation de la lumière polarisée rectiligne vers la droite, pour un observateur regardant la source
venir vers lui (mesure au polarimètre, à une longueur d'onde et une concentration données). C'est
une propriété physique mesurée, non prévisible a priori à partir de la seule configuration absolue.

$(2S,3S)$ : lévogyre « (–) » méso $(2R,3S) :$ aucune activité optique (composé achiral, optiquement inactif)

$\square$

**Commentaire du correcteur.** Il faut résister à la tentation d'associer systématiquement « R »
à dextrogyre : la relation entre configuration absolue (R/S, une convention de nomenclature) et sens
de rotation (+/–, une mesure physique) n'est pas universelle — ce n'est qu'une coïncidence si l'énantiomère (2R,3R) de l'acide tartrique est effectivement le dextrogyre naturel, un fait expérimental et
non un théorème général.

**I.2 – Transformation de l'acide (+)-tartrique**

**Question 31 Stratégie.** La formation du tartrate de diéthyle à partir du diacide est une estérification de Fischer, réaction équilibrée, limitée par la présence d'eau.
**Rédaction. Conditions opératoires :** chauffage à reflux de l'acide (+)-tartrique dans un
large excès d' **éthanol** (réactif en excès, déplace l'équilibre), en présence d'une quantité catalytique
d'acide fort (acide sulfurique concentré, catalyseur de l'estérification de Fischer). **Rôle du mon-**tage Dean-Stark : l'estérification de Fischer étant une réaction équilibrée (rendement limité à
$\sim 67\%$ sans précaution particulière), l'élimination continue de l'eau formée déplace l'équilibre vers
la formation de l'ester (loi de Le Chatelier). Un montage Dean-Stark n'est efficace que s'il permet
de séparer physiquement l'eau formée du milieu réactionnel : ceci suppose l'ajout d'un **co-solvant**
**non miscible à l'eau** formant avec elle un azéotrope de point d'ébullition inférieur à celui du
mélange réactionnel (typiquement le toluène) — l'éthanol seul, miscible à l'eau, ne permettrait pas
la décantation nécessaire au fonctionnement du Dean-Stark. $\square$

**Commentaire du correcteur.** Le piège est de proposer un Dean-Stark « avec l'éthanol comme
solvant » sans remarquer que l'éthanol et l'eau sont totalement miscibles : sans co-solvant apolaire
séparable, le montage ne peut physiquement pas fonctionner (pas de décantation possible dans le
séparateur du Dean-Stark).

**Question 32 Stratégie.** La transformation du tartrate de diéthyle en composé **1** remplace les
deux OH par des OBn : c'est une double étherification de Williamson (NaH puis BnBr).
**Rédaction.** Fonctions créées : deux fonctions **éther** (benzyliques), une sur chacun des deux
carbones porteurs d'OH. **Rôle du NaH** : base forte, non nucléophile en pratique (l'hydrure attaque
le proton très acide de l'alcool, pKa $\approx 16$– $18$, libérant $H_{2}$ gazeux et formant l'alcoolate) — NaH
déprotone les deux fonctions alcool pour générer le nucléophile (alcoolate) nécessaire à la substitution
nucléophile ultérieure sur BnBr. $\square$

**Commentaire du correcteur.** Attention à ne pas confondre le rôle de NaH (base, formation
de l'alcoolate) avec celui d'un nucléophile carboné : ici l'hydrure ne s'additionne sur rien, il arrache
uniquement le proton acide de l'OH.

**Question 33 Stratégie.** Le DMF est un solvant classique des réactions de Williamson : sa polarité
et son caractère aprotique en font le choix approprié.
**Rédaction.** Le **DMF (N,N-diméthylformamide)** est un solvant **polaire aprotique**, de
moment dipolaire élevé ( $3,85$ D) et de forte permittivité relative ( $\epsilon_{r} = 38$) : il solubilise efficacement

à la fois l'alcoolate (espèce ionique, stabilisée par les interactions dipôle-ion avec le DMF) et le
substrat organique BnBr. Étant **aprotique** (pas de liaison O–H ou N–H), il ne peut pas former
de liaisons hydrogène qui solvateraient et désactiveraient l'alcoolate (contrairement à un solvant
protique comme l'eau ou l'éthanol) : l'alcoolate reste « nu », donc très nucléophile, ce qui accélère
la substitution nucléophile de type SN2 sur BnBr. $\square$

**Commentaire du correcteur.** La justification attendue combine deux propriétés distinctes du
DMF (bonne solvatation des espèces polaires et caractère aprotique) : ne retenir que l'une des deux
serait incomplet, car c'est précisément la combinaison des deux qui rend les solvants de la famille
DMF/DMSO/NMP privilégiés pour les substitutions nucléophiles sur alcoolate.

**Question 34 Stratégie.** La formation du composé 1 est une double substitution nucléophile de
type SN2 de l'alcoolate sur le carbone benzylique de BnBr.
**Rédaction.** Mécanisme (représenté pour l'une des deux fonctions, l'autre étant identique par
symétrie) :

arrière (SN2, attaque à $180^{\circ}$ de Br)

$R-O^{-} CH2 Br$

$Ph$

**Figure 8** – SN2 : le doublet de l'alcoolate attaque le carbone benzylique par l'arrière, tandis que
la liaison C–Br se rompt hétérolytiquement (B $r^{-}$ part).

**Activité optique du composé 1.** La substitution a lieu sur un carbone benzylique primaire
(celui de BnBr), qui n'est pas un centre stéréogène; les deux stéréocentres C2 et C3 de la chaîne
tartrique ne sont pas impliqués dans cette étape et **conservent leur configuration** $(2R,3R)$ d'origine.

Le composé 1 est optiquement actif (chiral, configuration $(2R,3R)$ conservée).

$\square$

**Commentaire du correcteur.** Le piège serait de croire que la double benzylation, en « masquant » les OH d'origine, efface l'information stéréochimique : ce n'est pas le cas, puisque aucune
liaison portée par C2 ou C3 n'est rompue lors de cette étape (seule la liaison O–H, remplacée par
O–Bn, est concernée, sans toucher aux quatre liaisons du centre stéréogène lui-même).

**Question 35 Stratégie.** Le composé 1 possède un axe de symétrie $C_{2}$ (les deux moitiés OEt/OBn
sont équivalentes) : chaque signal RMN correspond donc à deux groupes équivalents, ce qui explique
les intégrations doublées par rapport à une seule fonction.
**Rédaction.** Compte d'atomes d'hydrogène : $6 + 4 + 2 + 4 + 10 = 26$ H, cohérent avec la formule
du composé 1, $C_{22}H_{26}O_{6}$ ( $M = 386 g \cdot mol^{-1}$, en accord avec la donnée du protocole ultérieur, $5 g$
pour $13 mmol$, soit $M \approx 385 g \cdot mol^{-1}$).

— $\delta = 1,16$ ppm ( $6$ H, triplet, $J = 7,2$ Hz) : les deux C $H_{3}$ équivalents des deux groupes ester
éthylique (–OC $H_{2}$ **C** $H_{3}$); triplet par couplage $3J$ avec le C $H_{2}$ voisin.
— $\delta = 4,12$ ppm ( $4$ H, quadruplet, $J = 7,2$ Hz, même $J$ que le triplet précédent) : les deux C $H_{2}$
équivalents des groupes ester éthylique (–O **C** $H_{2}$ C $H_{3}$), déblindés par l'ester voisin.
— $\delta = 4,37$ ppm ( $2$ H, singulet) : les deux protons méthine équivalents de la chaîne tartrique (C2–
H et C3–H) : bien qu'adjacents (couplage vicinal a priori possible), ils sont **magnétiquement**
**équivalents** par la symétrie $C_{2}$ de la molécule — le couplage entre deux noyaux strictement
équivalents ne produit aucune séparation observable : d'où le singulet.

— $\delta = 4,60$ ppm ( $4$ H, singulet) : les deux C $H_{2}$ benzyliques équivalents (–O **C** $H_{2}$ Ph); aucun proton
voisin sur le carbone benzylique lui-même, d'où l'absence de couplage.
— $\delta = 7,30$ ppm ( $10$ H, multiplet) : les $10$ protons aromatiques des deux groupes phényle équivalents.
$\square$

**Commentaire du correcteur.** Le point le plus subtil est la justification du singulet à $4,37$ ppm :
des protons portés par des carbones adjacents peuvent tout de même apparaître en singulet s'ils sont
chimiquement (et donc magnétiquement) équivalents — un piège classique consiste à s'attendre à
un doublet par simple examen de la connectivité sans vérifier l'équivalence par symétrie.

**I.3 – Formation du succinimide 4**

**Question 36 Stratégie.** La lithine (LiOH) en large excès (4 équiv.) hydrolyse les DEUX esters du
pcoemrtpeodseé $C$ 1 e $H$ n m, siloieitu $2$ b $\times$ asi $C$ qu $H$ e :)c'ceosntfiurnmeesalapopneirfitceadtieosnd.eLuexbgilraonupdeesfoétrhmyulele. ( $C_{22}H_{26}O_{6} \rightarrow C_{18}H_{18}O_{6}$,
$4 8 2 4$
**Rédaction.** Réaction : **saponification** (hydrolyse basique des deux fonctions ester en acides
carboxyliques, après acidification finale).
$Ph$

$CH_{2}$
$O$
$O OH$

composé 2 : $HO O$
$O$
$CH_{2}$

$Ph$
La stéréochimie $(2R,3R)$ est conservée (aucune liaison sur C2/C3 n'est rompue par la saponification,
qui n'agit que sur les esters). $\square$

**Commentaire du correcteur.** Vérification de cohérence utile (et rassurante) : la formule brute
du composé 2 ( $C_{18}H_{18}O_{6}$, $M = 330 g \cdot mol^{-1}$) est bien compatible avec les $4,27 g$ pour $13 mmol$
donnés dans l'énoncé ( $M \approx 328 g \cdot mol^{-1}$) : un tel contrôle numérique, systématique, permet de
détecter immédiatement une erreur de structure.

**Question 37 Stratégie.** Il faut analyser séparément le rôle du solvant mixte (avant acidification)
et la raison de retirer l'éthanol avant l'étape suivante.
**Rédaction.** Le mélange éthanol/eau sert de **co-solvant** : l'eau est nécessaire pour dissoudre
LiOH (base minérale, ionique) et fournir le nucléophile H $O^{-}$ de la saponification; l'éthanol améliore
la solubilité du composé organique 1 (peu polaire, deux groupes benzyle), peu soluble dans l'eau
seule, assurant l'homogénéité du milieu réactionnel. **Nécessité d'éliminer l'éthanol avant acidi-**fication : en présence d'éthanol et d'un large excès d'acide fort (HCl concentré), le milieu redevient
propice à une **ré-estérification de Fischer** (catalyse acide, équilibre) des fonctions acide carboxylique tout juste libérées par la saponification — ce qui reformerait en partie les esters éthyliques
de départ et diminuerait le rendement en diacide 2. Éliminer l'éthanol sous pression réduite avant
d'acidifier supprime ce risque. $\square$

**Commentaire du correcteur.** Ce résultat illustre un principe général de synthèse organique :
une transformation acido-catalysée réversible (ici l'estérification de Fischer) peut se reproduire à

l'envers d'une saponification si les mêmes conditions (alcool + catalyseur acide) sont réunies à
nouveau — un réflexe de vigilance à conserver sur toute séquence protection/déprotection.

**Question 38 Stratégie.** L'acidification protone le diacide (sous forme dicarboxylate après saponification) pour le rendre extractible; le choix de plusieurs petites extractions plutôt qu'une seule
grande relève du calcul d'efficacité d'extraction liquide-liquide.
**Rédaction. Nécessité d'acidifier :** après saponification, le composé 2 est présent sous forme
de **dicarboxylate** (di-lithié), espèce ionique très soluble dans l'eau et non extractible par un solvant
organique peu polaire. L'acidification à pH $= 2$ (très inférieur aux pKa des acides carboxyliques, $3$– $5$)
protone intégralement les deux fonctions carboxylate en acide carboxylique neutre, moins polaire,
donc extractible par l'éthanoate d'éthyle.
**Choix de 4 extractions de** $100$ **mL plutôt qu'une seule de** $400$ **mL :** à volume total de
solvant fixé, la fraction de soluté non $\bigl($ extraite ap $\bigr)r_{n}$ ès $n$ extractions successives de volume $v$ chacune
(loi de partage, coefficient $K$) vaut $\frac{V_{aq}}{V_{aq} + Kv}$ , une fonction décroissante de $n$ à volume total

$nv$ fixé : **fractionner l'extraction en plusieurs petits volumes est toujours plus efficace**
qu'une seule extraction de même volume total, car la fraction restante décroît de façon multiplicative
(chaque nouvelle extraction agit sur ce qu'il reste, et non sur la quantité initiale). $\square$

**Commentaire du correcteur.** C'est un résultat quantitatif classique de chimie analytique
(souvent démontré par le calcul en TP) : il ne s'agit pas d'une habitude arbitraire de laboratoire
mais d'une conséquence directe de la loi de partage, à retenir pour toute épreuve pratique d'extraction
liquide-liquide.

**Question 39 Stratégie.** Le lavage à la saumure saturée (NaCl) a deux fonctions classiques :
élimination des traces aqueuses/ioniques et limitation de la perte de produit par solubilité résiduelle
dans l'eau.
**Rédaction.** Le lavage par une solution **saturée** de NaCl élimine les traces d'ions (C $l^{-}$, L $i^{+}$,
$H_{3}O^{+}$ résiduels) entraînées dans la phase organique, et surtout **abaisse l'activité de l'eau** dans
la phase aqueuse (effet de « relargage ») : cela **diminue la solubilité résiduelle** du composé
organique (encore partiellement soluble dans l'eau via ses deux fonctions acide carboxylique) dans la
phase aqueuse de lavage, limitant ainsi la perte de produit. Un lavage à l'eau pure, moins concentrée
en sel, laisserait dissoudre une fraction non négligeable du produit organique dans l'eau de lavage
— d'où la consigne d'éviter l'eau seule ici. $\square$

**Commentaire du correcteur.** Le composé 2 possède encore deux fonctions acide carboxylique polaires (pas encore protégées davantage) : il conserve une solubilité aqueuse non négligeable,
contrairement à un produit purement hydrophobe pour lequel ce choix de lavage serait moins critique
— la justification doit donc s'appuyer sur la structure réelle du composé isolé à cette étape.

**Partie II – Formation de 1,3-oxazines**

**II.1 – Tentative de transformation du succinimide 4 en composé 7**

**Question 40 Stratégie.** Le succinimide 4 possède un N–H imide, notablement acide (flanqué de
deux carbonyles) : il faut une **base** suffisamment forte pour le déprotoner sans réagir sur d'autres
sites (pas de fonction électrophile exposée hormis les deux carbonyles de l'imide lui-même).
**Rédaction.** Parmi les six réactifs proposés :
— $H_{2}$ S $O_{4}$, APTS : acides, écartés (il faut déprotoner, pas protoner);
— pyridine (pK $a_{H} \approx 5,2$) : base trop faible pour déprotoner efficacement un N–H d'imide (pKa $\approx 9$–
$10$), équilibre trop défavorable;

— NaOH : base forte mais utilisée usuellement en milieu aqueux/protique, moins adaptée à une
séquence anhydre de N-alkylation ultérieure;
— C $H_{3}$ MgBr : base forte, mais aussi **nucléophile carboné puissant**, susceptible d'attaquer directement l'un des deux carbonyles de l'imide (addition 1,2) plutôt que de se contenter d'arracher
le proton N–H : réactif peu sélectif, à écarter;
— **NaH** : hydrure, base forte, non nucléophile vis-à-vis des carbonyles (réagit préférentiellement, et
rapidement, avec le proton très acide N–H, libérant $H_{2}$ gazeux de façon irréversible) — exactement
le même rôle que NaH en Q32.
$R_{1} = NaH$
$\square$

**Commentaire du correcteur.** Le raisonnement à privilégier est celui de la **compétition**
**cinétique** entre déprotonation (rapide, transfert de proton) et addition nucléophile sur un carbonyle
(plus lente) : NaH, non nucléophile, ne peut réagir que par déprotonation, tandis que C $H_{3}$ MgBr
pourrait faire l'un ou l'autre, ce qui le disqualifie pour une activation propre et sélective.

**Question 41 Stratégie.** L'ion 4bis est l'anion imide obtenu après déprotonation : sa stabilité
relative s'explique par la délocalisation de la charge négative sur les deux oxygènes des carbonyles
flanquants (résonance).
**Rédaction.** L'anion imide 4bis, obtenu après arrachement du proton N–H de 4 par NaH, possède
trois formes mésomères limites : la charge négative peut rester localisée sur l'azote (forme non
délocalisée), ou se délocaliser par conjugaison sur l'oxygène du carbonyle de gauche (avec formation
d'une double liaison partielle N=C), ou de façon équivalente sur l'oxygène du carbonyle de droite.
Cette délocalisation sur **deux** atomes d'oxygène distincts (contre un seul pour un simple amide)
confère à 4bis une stabilisation renforcée, ce qui explique l'acidité notable du N–H imidique de
départ (analogue au phtalimide, pKa $\approx 8$– $9$, bien plus acide qu'un amide simple, pKa $\approx 25$).

$N^{-} \leftarrow\rightarrow N=C-O^{-} ($ côté gauche$) \leftarrow\rightarrow N=C-O^{-} ($ côté droit$)$

$\square$

**Commentaire du correcteur.** Le point à ne pas manquer est que la stabilisation est doublée
par rapport à un simple amide (un seul carbonyle) : c'est cette délocalisation sur les deux carbonyles
flanquants qui rend le N–H d'un imide bien plus acide que celui d'un amide isolé — c'est le même
principe de stabilisation qui rend, par ailleurs, les imides utiles comme groupes protecteurs de l'azote
en synthèse.

**Question 42 Stratégie.** L'ion imide, nucléophile sur N, réagit par SN2 avec un halogénure d'allyle
pour former le produit N-allylé attendu (figure 11, composé 5).
**Rédaction.**
$R_{2} =$ bromure d'allyle $CH_{2}=CH-CH_{2}-Br$

(SN2 de l'azote nucléophile sur le carbone allylique primaire, déplaçant B $r^{-}$ ; le produit 5, N-allylé,
est bien celui représenté sur la figure 11). $\square$

**Commentaire du correcteur.** Le carbone électrophile de l'allyle est primaire et non encombré :
la SN2 y est particulièrement favorable, cohérent avec l'usage classique du bromure d'allyle comme
agent alkylant doux en synthèse (introduction d'un groupe fonctionnalisable, ici transformé plus loin
en chaîne à trois carbones par hydroboration, Q46).

**Question 43 Stratégie.** Le composé 6 résulte de la réduction partielle d'un des deux carbonyles
de l'imide 5 par NaB $H_{4}$ : il porte une fonction hémiaminal (OH porté par un carbone lié à N) et
conserve l'autre carbonyle (amide).

**Rédaction.** Bande large à $3340 cm^{-1}$ : élongation **O–H** (intervalle $3300$– $3600 cm^{-1}$ donné),
attribuable à la fonction hydroxyle nouvellement formée par réduction partielle d'un des carbonyles
de l'imide. Bande intense vers $1675 cm^{-1}$ : élongation **C=O**, attribuée au carbonyle **amide** (lactame)
restant, non réduit — cette valeur se situe en bas de la plage $1675$– $1750 cm^{-1}$ donnée, ce qui est
cohérent avec un carbonyle d'amide (affaibli par la donation du doublet de l'azote dans le système
$\pi$, donc de nombre d'onde plus faible qu'un ester ou une cétone isolés, qui occuperaient plutôt le
haut de cette plage). $\square$

**Commentaire du correcteur.** Justifier la position basse (et non seulement l'appartenance à
ulaneplraégpeo)ndseu cCo=mOplèàte $1$ d $6$' $7$ u $5$ ne $cm$ r $é^{-}p^{1}$ onpsaerqlauicsoenjcuognatiesnotne adme irdeeco $n$ p $($ ie $N$ r$)$ la $\rightarrow$ do $\pi n^{\ast}$ n $(C$ ée $=$. $O)$ est ce qui distingue

**Question 44 Stratégie.** La séquence NaB $H_{4}$/MeOH puis APTS/EtOH transforme un imide symétrique en éther d'énamide (N,O-acétal) : réduction partielle d'un carbonyle en hémiaminal, puis
substitution de l'OH par l'éthanol via un ion N-acyliminium, catalysée en milieu acide.
**Rédaction. Étape 1 (NaB** $H_{4}$**, MeOH) :** l'hydrure $H^{-}$ s'additionne sur l'un des deux carbonyles équivalents de l'imide 8, formant un alcoolate tétraédrique; l'hydrolyse (protonation par le
méthanol/traitement aqueux) donne l'hémiaminal (N,O-acétal-ol) neutre.
**Étape 2 (APTS, EtOH) :** protonation de l'OH par l'acide (APTS), départ d'une molécule
d'eau avec formation d'un **ion N-acyliminium** (cation stabilisé par le doublet de l'azote, conjugué
avec le carbonyle restant); l' **éthanol**, nucléophile, additionne sur ce carbone électrophile, formant
l'éther protoné; une hydrolyse finale (déprotonation) restitue le composé 9 neutre et régénère le
catalyseur APTS.

hémiaminal $-^{H}2^{O} (^{APTS)}$ ion N-acyliminium $+EtOH$ composé 9
(après étape 1) (stabilisé par conjugaison)(éther, après piégeage par EtOH)

**F** ancu **i** y **g** cll **u** iémo **r** pi **e** nhiiu **9** lem.– (Mstaécbailnisisémpearsilme pdloifiuéble $8$ t $\rightarrow$ de l $9$'a:zoitoeniestatlieoncarabciodnoy-lceatvaoliyssinée), dpeuils'hpéimégieaamgienaplarenl'éitohnanNo-l

$\square$

**Commentaire du correcteur.** La clé de ce mécanisme, souvent mal identifiée, est que le cation
intermédiaire n'est pas un simple carbocation isolé mais un ion **iminium conjugué au carbonyle**
(« N-acyliminium »), stabilisé par le doublet de l'azote : c'est cette stabilisation qui rend l'ionisation
possible dans des conditions douces (APTS catalytique, température ambiante).

**II.2 – Formation du précurseur de l'oxa-Michael**

**Question 45 Stratégie.** L'imidazole, utilisé avec TBSCl, est le catalyseur classique de la silylation
des alcools : il faut identifier son site actif (azote basique de type pyridinique) et son mode d'action
(catalyse nucléophile).
**Rédaction.** L'imidazole possède deux azotes de nature différente : l'un porte un H (azote «
pyrrolique », engagé dans l'aromaticité, peu disponible) et l'autre porte un doublet non engagé
dans l'aromaticité (azote « pyridinique », basique et nucléophile). C'est ce **second azote (=N–,**
**non protoné)** qui attaque le silicium électrophile de TBSCl, déplaçant C $l^{-}$ et formant un intermédiaire N-silylimidazolium plus réactif que TBSCl lui-même; cet intermédiaire réagit ensuite plus
rapidement avec l'alcool pour former l'éther silylé ROTBS. L'imidazole joue ainsi un double rôle
de **catalyseur nucléophile** (accélère la silylation) et de **base** (neutralise le HCl formé, sous forme
d'imidazolium). $\square$

**Commentaire du correcteur.** Le site actif est précisément l'azote non protoné, de type pyri-

dinique : confondre les deux azotes de l'imidazole (l'un aromatique engagé dans le sextet $\pi$, l'autre
porteur du doublet basique disponible) est l'erreur la plus fréquente sur ce réactif classique de la
protection des alcools.

**Question 46 Stratégie.** 9-BBN, borane encombré, favorise la régiosélectivité anti-Markovnikov
de l'hydroboration sur l'alcène terminal, tout en limitant les réactions secondaires que B $H_{3}$, petit et
très réactif, pourrait donner.
**Rédaction.** Le 9-BBN, plus **encombré** que B $H_{3}$, additionne le bore préférentiellement sur le
carbone **le moins substitué** de l'alcène terminal (anti-Markovnikov, avec une régiosélectivité encore renforcée par l'encombrement stérique par rapport à B $H_{3}$), tout en étant suffisamment peu
réactif pour ne pas interférer avec les autres fonctions de la molécule (carbonyle du lactame, éthers
silylé/benzyliques) — contrairement à B $H_{3}$, plus petit et plus réactif, susceptible de réagir de façon moins sélective. Après oxydation ( $H_{2}O_{2}$/NaOH, avec rétention de configuration), le composé
11 est l'alcool primaire issu de l'hydroboration-oxydation anti-Markovnikov de la double liaison
terminale : la chaîne allylique $N-CH_{2}-CH=CH_{2}$ devient $N-CH_{2}-CH_{2}-CH_{2}-OH$ (le squelette
bicyclique benzyloxy-lactame, inchangé, n'est pas reproduit ici). $\square$

**Commentaire du correcteur.** Deux arguments distincts sont attendus, pas un seul : la régiosélectivité (renforcée par l'encombrement) et la chimiosélectivité (tolérance des autres fonctions, un
simple B $H_{3}$ étant moins discriminant) — se limiter à l'un des deux serait une réponse incomplète.

**Question 47 Stratégie.** La transformation de l'alcool primaire 11 en énone 12 nécessite d'abord
une oxydation ménagée en aldéhyde, puis une condensation aldolique croisée avec l'acétone suivie
de déshydratation (crotonisation), comme l'indique explicitement l'énoncé.
**Rédaction. Étape 1 :** oxydation ménagée de l'alcool primaire 11 en aldéhyde par $CrO_{3}$/pyridine
(réactif de Collins/Sarrett, donné dans les données du problème, qui s'arrête au stade aldéhyde sans
sur-oxyder en acide carboxylique). **Étape 2 : aldolisation** croisée de cet aldéhyde avec l' **acétone**
(utilisée en excès comme co-réactif/solvant), en présence d'une base (par exemple NaOH ou KOH
dilué) : l'énolate d'acétone, plus nucléophile et non auto-condensable de façon compétitive vu son
excès, attaque l'aldéhyde (carbonyle plus électrophile, sans encombrement en $\alpha$) pour former un aldol
( $\beta$-hydroxycétone), qui subit ensuite une **crotonisation** (déshydratation, E1cb en milieu basique
ou catalysée par un acide faible) donnant l'énone conjuguée $\alpha,\beta$-insaturée attendue (composé 12).

**Cr** $O_{3},$ **pyridine** $1)$ **acétone, NaOH**
$11 ---------\rightarrow$ aldéhyde $---_{2}-_{)}-_{\Delta}-_{,}-_{-}-_{H}-_{2}-_{O}-\rightarrow 12$

$\square$

**Commentaire du correcteur.** Le choix de l'oxydant est ici contraint par les données explicitement fournies en fin de sujet (tableau des oxydants usuels) : utiliser un oxydant plus fort (Jones,
$H_{2}CrO_{4}/H_{2}SO_{4}$) sur-oxyderait l'alcool primaire jusqu'à l'acide carboxylique, ce qui empêcherait la
condensation aldolique voulue — le choix du réactif de Collins n'est donc pas arbitraire.

**II.3 – Réaction de formation de 1,3-oxazine selon une oxa-Michael**

**Question 48 Stratégie.** La cyclopenta-1,3-dione, très acide (pKa $= 8,9$, donnée), est facilement
déprotonée par une base même modeste; l'énolate résultant, très stabilisé (délocalisation sur les deux
carbonyles), additionne en conjugué sur la buténone (Michael classique).
**Rédaction. Conditions :** base modérée (par exemple NaOH ou une amine tertiaire, E $t_{3}$ N), en
solvant protique (éthanol) ou aqueux, à température ambiante — la faible valeur du pKa ( $8,9$) rend
inutile une base plus forte, qui favoriserait au contraire des réactions secondaires sur la buténone
elle-même (auto-aldolisation).

**Mécanisme :** déprotonation du C $H_{2}$ acide de la cyclopentane-1,3-dione (formation d'un énolate
doublement stabilisé par les deux carbonyles), puis addition conjuguée (1,4) de ce carbanion sur le
carbone $\beta$ de la buténone (accepteur de Michael), formant un nouvel énolate côté cétone, protoné
en fin de réaction (produit thermodynamique, saturé).

O
C $H_{3}$

O O

**Figure 10** – 2-(3-oxobutyl)cyclopentane-1,3-dione, produit de l'addition de Michael de la
cyclopentane-1,3-dione sur la buténone.

$\square$

**Commentaire du correcteur.** Le point de méthode à retenir est que le choix de la base doit
être proportionné à l'acidité du substrat : une base forte n'est pas nécessairement « meilleure », elle
peut au contraire dégrader la sélectivité en activant des positions moins acides ou en favorisant des
réactions parasites sur l'accepteur de Michael.

**Question 49 Stratégie.** La cyclisation oxa-Michael intramoléculaire de 12 forme un nouveau cycle
à 6 chaînons et un nouveau centre stéréogène (le carbone qui porte désormais le groupe acétonyle);
la sélectivité s'explique par un état de transition de type chaise, et la question de séparabilité relève
de la distinction diastéréoisomères/énantiomères (déjà rencontrée en Q29).
**Rédaction.** Après déprotection de l'éther silylé par TBAF, l'alcoolate intramoléculaire s'additionne en conjugué sur l'énone terminale à travers un état de transition de type chaise, plaçant
préférentiellement le nouveau substituant (–C $H_{2}$ COC $H_{3}$) en position **équatoriale** (minimisation
des interactions 1,3-diaxiales) : c'est ce diastéréoisomère, représenté sur la figure 14 (avec H et le
substituant acétonyle en relation cis au niveau de la jonction de cycle), qui se forme majoritairement.
**Séparabilité.** Contrairement à un couple d' **énantiomères** (propriétés physiques strictement
identiques hors milieu chiral, non séparables par des techniques physiques ordinaires), le stéréoisomère alternatif possible en ce nouveau centre serait un véritable diastéréoisomère de 13 (les autres
centres stéréogènes, hérités de l'acide tartrique, sont inchangés) : deux diastéréoisomères possèdent,
par définition, des propriétés physiques différentes (solubilité, point de fusion, $R_{f}$ en chromatographie, déplacements RMN).

Oui : un tel stéréoisomère, diastéréoisomère de 13 (et non énantiomère), serait en principe séparable par des techniques physiques usuelles (chromatographie, cristallisation).

$\square$

**Commentaire du correcteur.** La question reprend, en synthèse, la distinction fondamentale
travaillée dès la question 29 sur l'acide tartrique : diastéréoisomères et énantiomères ne se comportent
pas de la même façon vis-à-vis de la séparation physique — c'est ce fil directeur stéréochimique qui
relie les deux parties du problème 2, de l'acide tartrique de départ jusqu'à la 1,3-oxazine finale.
