# Corrigé — Sciences industrielles de l'ingénieur (S2I)

Concours Centrale-Supélec, session 2026 — filière MP — durée 4 heures
Tour d'observation British Airways i360 (Brighton)

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels
de S2I des filières MPSI et MP (arrêté 2021) : c'est une copie IA, pas un corrigé du jury. Les blocs «
Commentaire du correcteur » signalent les pièges intrinsèques de chaque question (hypothèse oubliée,
cas dégénéré, erreur de calcul classique) ; ils n'attribuent aucune statistique ni aucune remarque à
un jury.

**Thème et fil directeur.** La tour i360 hisse une nacelle torique de 200 passagers à 130 m le
long d'un mât de 160 m. Le mouvement est obtenu par un unique moteur qui enroule un câble
tracteur sur un tambour ; ce câble n'agit pas directement sur la nacelle mais sur un contrepoids
monté sur poulie mobile, lequel est relié à la nacelle par un second câble dit d'équilibrage. Le sujet
parcourt la chaîne complète de l'ingénieur : décrire le mouvement voulu (partie A), établir la loi
entrée-sortie cinématique de cette machinerie (partie B), en déduire par le théorème de l'énergie
cinétique l'équation de mouvement puis invalider ce premier modèle par confrontation à la mesure
(partie C), synthétiser une loi de commande à deux boucles qui stabilise un système naturellement
instable (partie D), et enfin faire le bilan énergétique du cycle avec un préactionneur de rendement
dissymétrique (partie E).
Le fil rouge est le contrepoids. C'est lui qui rend la machine économe — il ne reste à lever que
la différence des masses, $M_{Np} - M_{cp} = 38000$ kg au lieu de $110000$ kg — mais c'est aussi lui qui,
associé au mouflage, divise par deux la vitesse et introduit tout le jeu de coefficients $\frac{1}{2}$ de la partie
B.

**Carte stratégique.** Trente-trois questions, cinq parties, quatre heures. La structure du sujet est
très linéaire, mais l'énoncé fournit méthodiquement les résultats intermédiaires (« indépendamment
des résultats précédents », relations cinématiques données en tête de partie C, valeurs numériques
de $J_{0}$, $k_{cin}$, $k_{crz}$, forme factorisée de $H_{stab}$) : aucune question n'est bloquée par la précédente. Il ne
faut donc jamais abandonner une partie parce qu'on a échoué sur la précédente.
• **Socle à expédier sans faute** (environ la moitié du sujet) : Q1–Q2, Q3–Q7, Q11–Q12, Q15,
Q19, Q21, Q26. Ce sont des applications directes du cours.
• **Questions charnières**, à traiter avec soin car elles conditionnent la suite et se présentent sous
la forme « montrer que » : Q9 (loi entrée-sortie), Q13 (inertie équivalente), Q18 (équation de
mouvement par le TEC), Q22–Q23 (synthèse de la boucle de stabilisation).
• **Questions d'analyse**, les plus rentables et les plus souvent bâclées faute de temps : Q20
(invalidation du modèle par la mesure), Q29–Q31 (confrontation au cahier des charges), Q33
(question ouverte).
• **Ordre conseillé** : A puis B puis C dans l'ordre ; si le temps manque, sauter Q16–Q17 (rédaction
longue) pour aller directement à Q18 en admettant le bilan de puissances, puis traiter D et E qui
sont indépendantes et courtes.
• **Pièges de lecture** : les instants $t_{0} ...t_{7}$ ne sont pas donnés numériquement, il faut les reconstruire
(Q2) ; $k_{cin}$ vaut $1/204$ alors que $k_{red} = 1/153$ — le facteur $2$ vient du mouflage et non du réducteur
; $E_{pa}$ est algébrique et les deux rendements ne se définissent pas dans le même sens (partie E).

**Données numériques reconstruites**, utilisées dans tout le corrigé et justifiées à la question
indiquée :

Grandeur Valeur Origine

$t_{1}$ ; $t_{2}$ ; $t_{3} 40$ s ; $260$ s ; $300$ s Q2
$t_{4}$ ; $t_{5}$ ; $t_{6}$ ; $t_{7} 900$ s ; $940$ s ; $1160$ s ; $1200$ s Q1 (palier de 10 min)
$a_{1} 0,0125$ m $\cdot s^{-2}$ Q2
$k_{cin} = k_{red}R_{ta}/2 1/204 = 4,90 \times 10^{-3}$ m $\cdot$ ra $d^{-1}$ Q9
$C_{0} = (M_{Np} - M_{cp})g k_{cin} 1,83 \times 10^{3}$ N $\cdot$ m Q18
$T_{i}$ ; $K_{i} 1,24$ s ; $\simeq 2,5$ Q26 ; Q27

## Partie A — Étude du mouvement souhaité de la nacelle

**Question 1**

**Stratégie.** La position est la primitive de la vitesse : $z_{s}$ se déduit de $v_{s}$ par intégration, donc son
allure est imposée par le signe et la monotonie de $v_{s}$. Sur chaque sous-phase à accélération constante
$v_{s}$ est affine, donc $z_{s}$ est un arc de parabole ; sur chaque palier de vitesse $z_{s}$ est affine. Il reste à
raccorder les arcs en respectant la continuité de $z_{s}$ et de $z_{s}^{\prime} = v_{s}$ (l'accélération est bornée, la vitesse
est donc continue).
**Rédaction.** Sur $[t_{0},t_{1}]$, $a_{s} = a_{1} > 0$ donc $z_{s}(t) = \frac{1}{2}a_{1}t^{2}$ : arc de parabole de tangente horizontale
en $t_{0}$, à concavité tournée vers le haut. Sur $[t_{1},t_{2}]$, $v_{s} = v_{nom}$ : segment de droite de pente $v_{nom} > 0$.
Sur $[t_{2},t_{3}]$, $a_{s} = -a_{1}$ : arc de parabole à concavité vers le bas, de tangente horizontale en $t_{3}$. Le
raccord est $C^{1}$ en $t_{1}$ et $t_{2}$ puisque $v_{s}$ y est continue.

Entre $t_{3}$ et $t_{4}$ la nacelle est immobile au niveau supérieur : $z_{s}$ est constante, égale à $130$ m, pendant
les $10$ min de panorama. La phase descensionnelle est le symétrique de la phase ascensionnelle
(vitesses et accélérations opposées) : parabole vers le bas sur $[t_{4},t_{5}]$, segment de pente $-v_{nom}$ sur
$[t_{5},t_{6}]$, parabole vers le haut sur $[t_{6},t_{7}]$, avec tangente horizontale en $t_{4}$ et en $t_{7}$.
Les ordonnées caractéristiques demandées sont données par l'énoncé :

$z_{s}(t_{3}) = 130$ m et $z_{s}(t_{7}) = 0$ m

Le mouvement est donc bien un aller-retour complet : la nacelle revient à son niveau
d'embarquement. $\square$

$z_{s}(t)$ [m]

**palier panorama (10 min)**
$130$

**pente** $v_{nom}$

**pente** $-v_{nom}$

**parabole**

$0$
$t0 t1 t2 t3 t4 t5 t6 t7 t$ [s]

Figure 1: Allure de la position souhaitée $z_{s}(t)$ sur un cycle complet. Les raccords en $t_{1},t_{2},t_{5},t_{6}$ sont
à tangente continue (vitesse continue) ; les tangentes sont horizontales en $t_{0},t_{3},t_{4},t_{7}$ (vitesse nulle).

**Commentaire du correcteur.** Trois fautes guettent sur ce tracé, toutes visibles au premier
coup d'œil par un correcteur : (i) oublier le palier de 10 minutes au niveau supérieur, qui figure
pourtant en toutes lettres dans l'énoncé et occupe la moitié du cycle ; (ii) dessiner des paraboles de
mauvaise concavité — sur $[t_{2},t_{3}]$ l'accélération vaut $-a_{1}$, donc la courbure est négative ; (iii) casser
la tangente en $t_{1}$ ou $t_{2}$, ce qui reviendrait à une accélération infinie. Le tracé doit être qualitatif mais
coté : sans les deux ordonnées $130$ et $0$ explicitement demandées, la question n'est pas répondue.

**Question 2**

**Stratégie.** L'aire sous la courbe de vitesse est la distance parcourue : on écrit $z_{s}(t_{3})$ comme l'aire
du trapèze de la figure 2, ce qui donne $t_{3}$. On compare ensuite $t_{3}$ à $6$ min, puis l'accélération
$a_{1} = v_{nom}/t_{1}$ au niveau exigé au Tableau 2.
**Rédaction.** Durée. Par définition $v_{s} = z\dot_{s}$ et $z_{s}(t_{0}) = 0$, donc

$z_{s}(t_{3}) = \int_{t0}^{t3} v_{s}(t)dt.$

Le profil de vitesse est le trapèze de bases $t_{3} - t_{0} = t_{3}$ et $t_{2} - t_{1}$, de hauteur $v_{nom}$ :

$z_{s}(t_{3}) = \frac{v_{nom}}{2}\Bigl[(t_{3} - t_{0}) + (t_{2} - t_{1})\Bigr] = v_{nom}\Bigl[t_{3} - \frac{t_{1}}{2} - \frac{t_{3} - t_{2}}{2}\Bigr].$

Avec $t_{1} = 40$ s, $t_{3} - t_{2} = 40$ s et $v_{nom} = 0,5$ m $\cdot s^{-1}$ :

$130 = 0,5\bigl[t_{3} - 20 - 20\bigr] =\Rightarrow t_{3} = \frac{130}{0,5} + 40 = 300$ s$.$

$t_{3} = 300$ s $= 5$ min $\leqslant 6$ min

L'altitude de $130$ m est donc atteinte en $5$ min, avec une marge de $1$ min sur la durée maximale
imposée. On en déduit au passage $t_{2} = t_{3} - 40 = 260$ s, et $z_{s}(t_{1}) = \frac{1}{2}a_{1}t_{1}^{2} = 10$ m, $z_{s}(t_{2}) = 120$ m.

Confort. Sur $[t_{0},t_{1}]$ l'accélération est constante et la vitesse passe de $0$ à $v_{nom}$ :

$a_{1} = \frac{v_{nom}}{t_{1}} = \frac{0,5}{40} = 1,25 \times 10^{-2}$ m $\cdot s^{-2}.$

Sur $[t_{2},t_{3}]$ l'accélération vaut $-a_{1}$ et la vitesse passe de $v_{nom}$ à $0$ en $t_{3} - t_{2} = 40$ s : la valeur
$\vert t--a_{1}t\vert ==v_{n}t_{o}._{m}$ L$/($'a $t_{3}$ cc$-$ él $té_{2}$ r$)$ a $=$ tio $1$ n$,2$ s $5$ ou $\times$ h $1$ a $0$ i $t^{-}é^{2}$ emne $\cdot s^{-}$ p $r^{2}$ eensdt dcoohnécreqnuteelaevsevcallaeuprrséc $0$ éedten $\pm$ t $a$ e, ,ced'qouùi valide la donnée

$3 2 1 1$

$\vert a_{s}\vert_{max} = a_{1} = 1,25 \times 10^{-2}$ m $\cdot s^{-2} \leqslant a_{max} = 1,5 \times 10^{-2}$ m $\cdot s^{-2}$

soit une marge de $17 \%$ : l'exigence de confort du Tableau 2 est respectée. On vérifie enfin le critère
de sécurité : $\vert v_{s}\vert_{max} = v_{nom} = 0,5 \leqslant v_{max} = 0,6$ m $\cdot s^{-1}$. $\square$

**Commentaire du correcteur.** L'erreur de calcul classique est de traiter le trapèze comme un
rectangle ( $z_{s}(t_{3}) = v_{nom} t_{3}$, d'où $t_{3} = 260$ s) : on perd alors les deux demi- triangles d'accélération
et de décélération, soit $20$ m. La formule sûre est celle de l'aire d'un trapèze, $\frac{1}{2}($ grande base $+$
petite base$) \times$ hauteur. Deuxième piège : la question demande deux vérifications (durée et confort)
et le mot « confort » renvoie précisément à la ligne accélération du Tableau 2 — répondre sur la
seule vitesse maximale ne répond pas à la question posée. Enfin, la cohérence $t_{3} - t_{2} = t_{1}$ n'est
pas fortuite : c'est elle qui garantit que la décélération vaut exactement $-a_{1}$, comme le suppose la
figure 2 ; le signaler est une vérification gratuite.

## Partie B — Modélisation du mécanisme de transmission du
## mouvement

$peq$

$I_{peq1} I_{peq2}$

contrepoids $cp$
$I_{pcp1} I_{pcp2}$
$O_{pcp}$
nacelle $N$ ( $G$)

$z(\vec{tz)}$

$\vec{y}$
ancrage au sol
$O0 z = 0$

$pr$
$I_{pr2}$
$I_{ta}$
$Rta I_{pr1}$
tambour $ta$

actionneur $+$ réducteur ( $\omega_{m}$, $k_{red}$)

Figure 2: Schéma de principe du mécanisme (figure 5 de l'énoncé, redessinée). Le câble tracteur
$ct$ est ancré au sol, passe sous la poulie **mobile** $pcp$ qui porte le contrepoids, puis descend vers la
poulie de renvoi $pr$ et s'enroule sur le tambour $ta$. Le câble d'équilibrage $ceq$ relie le contrepoids à
la nacelle en passant sur la poulie fixe $peq$. Le montage de $pcp$ est un **mouflage** : le contrepoids se
déplace deux fois moins vite que le brin de câble tracteur.

**Question 3**

**Stratégie.** Le non-glissement entre le câble et le tambour au point $I_{ta}$ signifie que les points
coïncidents de $ct$ et de $ta$ ont la même vitesse. On calcule donc la vitesse du point $I_{ta}$ **appartenant**
**au tambour**, solide en rotation autour d'un axe fixe, par la formule du champ des vitesses (torseur
cinématique).
**Rédaction.** Le tambour $ta$ est en liaison pivot d'axe $(O_{ta},\vec{x})$ avec le sol $0$, supposé galiléen ; son
torseur cinématique en $O_{ta}$ est $\{\mathcal{V}_{ta/0}\} = \{\omega_{ta}\vec{x}; \vec0\}_{Ota}$ puisque $O_{ta}$ est fixe. Le point de tangence
dpuoinbtridnonhnoreizontal est au sommet du tambour, soit $-O-_{t}-_{a}-I\rightarrow_{ta} = R_{ta}\vec{z}$. La formule de changement de

$V\vec_{Ita,ta/0} = V\vec_{Ota,ta/0} + \Omega\vec_{ta/0} \wedge -O-_{t}-_{a}-I\rightarrow_{ta} = \vec0 + \omega_{ta}(t)\vec{x} \wedge R_{ta}\vec{z} = -R_{ta} \omega_{ta}(t)\vec{y},$

car $\vec{x} \wedge \vec{z} = -\vec{y}$. Le réducteur impose $\omega_{ta}(t) = k_{red} \omega_{m}(t)$. L'hypothèse de non-glissement du câble
sur le tambour s'écrit $V\vec_{Ita,ct/ta} = \vec0$, c'est-à-dire $V\vec_{Ita,ct/0} = V\vec_{Ita,ta/0}$. D'où

$V\vec_{Ita,ct/0} = -R_{ta} k_{red} \omega_{m}(t)\vec{y}$

Le signe traduit le choix d'orientation : pour $\omega_{m} > 0$ le tambour enroule le câble, et le brin horizontal
se déplace vers le tambour, dans le sens $-\vec{y}$. $\square$

**Commentaire du correcteur.** Deux points valent des points. D'abord écrire le vecteur vitesse,
pas seulement sa norme : la question demande $V\vec_{Ita,ct/0}$, et c'est l'orientation qui permettra ensuite de
propager les signes jusqu'à $v(t)$. Ensuite énoncer la relation de non-glissement sous sa vraie forme
(égalité des vitesses des points coïncidents des deux solides, autrement dit vitesse de glissement
nulle), et non « le câble va à la vitesse du tambour » : c'est l'hypothèse qui autorise le transfert,
elle doit être écrite. Piège de calcul : $R_{ta} = 1,5$ m est un rayon — l'énoncé donne par ailleurs un
diamètre de mât de $4$ m, ne pas confondre.

**Question 4**

**Stratégie.** Il s'agit d'identifier les hypothèses de l'énoncé qui garantissent que la « vitesse de
défilement » du câble est la même en tout point de celui-ci, la poulie de renvoi ne faisant que
réorienter le brin de $\vec{y}$ vers $\vec{z}$.
**Rédaction.** Trois hypothèses interviennent, toutes énoncées dans la partie B :
(i) le câble tracteur est inextensible et constamment tendu : la distance entre deux points matériels
du câble mesurée le long de celui-ci est constante, donc la composante de la vitesse le long de
la tangente au câble est la même en tout point ;
(ii) il n'y a pas de glissement entre $ct$ et la poulie de renvoi $pr$ : le câble ne défile pas par rapport
à la poulie, celle-ci ne fait que réorienter la tangente sans modifier la vitesse de défilement ;
(iii) le diamètre du câble est négligeable devant celui des poulies : le rayon d'enroulement se confond
avec le rayon de la poulie, et les points de tangence $I_{pr1}$, $I_{pr2}$ sont bien sur le cercle de rayon
$R_{pr}$.
Le brin $I_{ta}I_{pr1}$ est dirigé par $\vec{y}$ et le brin $I_{pr2}I_{pcp2}$ par $\vec{z}$ ; en suivant le câble depuis l'ancrage
jusqu'au tambour, la tangente orientée vaut $-\vec{z}$ en $I_{pcp2}$ (le câble descend vers $I_{pr2}$) et $-\vec{y}$ en $I_{ta}$
(le brin part vers le tambour, situé à gauche). L'égalité des composantes tangentielles s'écrit donc
$V\vec_{Ita,ct/0} \cdot (-\vec{y}) = V\vec_{Ipcp2,ct/0} \cdot (-\vec{z})$, soit

$V\vec_{Ita,ct/0} \cdot \vec{y} = V\vec_{Ipcp2,ct/0} \cdot \vec{z}$

$\square$

**Commentaire du correcteur.** La question est courte mais elle n'admet pas de réponse vague.
« Le câble est inextensible » seul ne suffit pas : sans l'hypothèse de tension permanente, un câble
mou peut se raccourcir géométriquement entre deux points sans que ses points matériels se déplacent
; et sans l'hypothèse de non-glissement sur la poulie de renvoi, le brin amont et le brin aval pourraient
défiler à des vitesses différentes. Citer les trois hypothèses, dans les termes de l'énoncé, est ce qui est
attendu. Attention aussi à ne pas écrire l'égalité des vecteurs $V\vec_{Ita,ct/0} = V\vec_{Ipcp2,ct/0}$ : ils n'ont même
pas la même direction, seule l'égalité des composantes tangentielles a un sens.

**Question 5**

**Stratégie.** On applique une seconde fois la relation de non-glissement, cette fois entre le câble et
la poulie de contrepoids, puis on injecte le résultat de Q3 via Q4.
**Rédaction.** Le non-glissement entre $ct$ et $pcp$ au point $I_{pcp2}$ s'écrit $V\vec_{Ipcp2,ct/pcp} = \vec0$, donc
$V\vec_{Ipcp2,pcp/0} = V\vec_{Ipcp2,ct/0}$. Ce vecteur est porté par $\vec{z}$ (le brin y est vertical) et la relation de Q4 donne
sa composante :
$V\vec_{Ipcp2,pcp/0} \cdot \vec{z} = V\vec_{Ita,ct/0} \cdot \vec{y} = -R_{ta} k_{red} \omega_{m}(t).$

Ainsi
$V\vec_{Ipcp2,pcp/0} = -R_{ta} k_{red} \omega_{m}(t)\vec{z}$

On reconnaît la grandeur notée $v_{ct}(t)$ en partie C : $v_{ct}(t) = -R_{ta}k_{red}\omega_{m}(t)$. $\square$

**Commentaire du correcteur.** Le risque est de perdre un facteur ou un signe en recopiant
: la relation demandée fait intervenir $R_{ta}$ et $k_{red}$, pas $R_{pcp}$. Le rayon de la poulie de contrepoids
n'intervient jamais dans la loi entrée-sortie — c'est un résultat qu'il faut oser afficher, il sera confirmé
en Q9. Vérification de cohérence disponible immédiatement : l'énoncé de la partie C donne $v_{ct} = -2v$
et $v = k_{cin}\omega_{m}$ avec $k_{cin} = 1/204$, donc $v_{ct} = -\omega_{m}/102 = -R_{ta}k_{red}\omega_{m}$ avec $R_{ta}k_{red} = 1,5/153 =$
$1/102$ : l'accord est exact.

**Question 6**

**Stratégie.** Deux arguments indépendants se combinent : $O_{pcp}$ est sur l'axe de la liaison pivot entre
$pcp$ et $cp$, et le câble d'équilibrage est fixé au contrepoids, solide en translation.
**Rédaction.** La poulie $pcp$ est en liaison pivot d'axe $(O_{pcp},\vec{x})$ avec le contrepoids $cp$. Le point
$O_{pcp}$ appartient à cet axe, donc il est fixe dans le mouvement de $pcp$ par rapport à $cp$ :

$V\vec_{Opcp,pcp/cp} = \vec0 =\Rightarrow V\vec_{Opcp,pcp/0} = V\vec_{Opcp,cp/0}.$

Par ailleurs le contrepoids $cp$ est en translation rectiligne verticale par rapport au sol : tous ses points
ont la même vitesse $v_{cp}(t)\vec{z}$. Le câble d'équilibrage $ceq$ a l'une de ses extrémités fixée au contrepoids,
et son brin inférieur est rectiligne, vertical, inextensible et tendu : le point de $ceq$ coïncidant avec
$O_{pcp}$ a donc la même vitesse que le contrepoids, $V\vec_{Opcp,ceq/0} = V\vec_{Opcp,cp/0}$. En combinant :

$V\vec_{Opcp,pcp/0} = V\vec_{Opcp,ceq/0} \bigl( = v_{cp}(t)\vec{z}\bigr)$

$\square$

**Commentaire du correcteur.** La justification tient en deux maillons et il faut les deux : «
$O_{pcp}$ est sur l'axe de la pivot » relie $pcp$ à $cp$, « le câble est fixé au contrepoids » relie $cp$ à $ceq$.
Beaucoup de copies n'écrivent que le second et affirment l'égalité sans passer par le contrepoids. Le
point délicat, qu'il faut savoir formuler proprement, est qu'on parle ici du point géométrique $O_{pcp}$
« appartenant » au câble au sens usuel de la cinématique du solide : c'est licite parce que le brin
considéré est rectiligne, inextensible et tendu, donc se comporte comme un solide en translation.

**Question 7**

**Stratégie.** L'énoncé fournit le résultat clé : $V\vec_{Ipcp1,pcp/0} = \vec0$. Le point $I_{pcp1}$ est donc le centre
instantané de rotation du mouvement plan de $pcp$ par rapport à $0$. Comme $O_{pcp}$ est le milieu de
$[I_{pcp1}I_{pcp2}]$, sa vitesse est la moitié de celle de $I_{pcp2}$ : c'est l'effet de mouflage.
**Rédaction.** Les deux brins du câble tracteur tangents à $pcp$ sont verticaux ; les points de
tangence sont donc diamétralement opposés horizontalement :
$-I-_{pc}-_{p}-_{1}O--_{p}\rightarrow_{cp} = R_{pcp} \vec{y}, -I-_{pc}-_{p}-_{1}I-_{p}-_{c}\rightarrow_{p2} = 2R_{pcp} \vec{y}.$

En notant $\Omega\vec_{pcp/0} = \omega_{pcp}\vec{x}$ et en partant de $V\vec_{Ipcp1,pcp/0} = \vec0$ :

$V\vec_{Opcp,pcp/0} = V\vec_{Ipcp1,pcp/0} + \Omega\vec_{pcp/0} \wedge -I---_{pc}--_{p}--_{1}O----_{p}\rightarrow\rightarrow_{cp} = \omega_{pcp} R_{pcp} \vec{z},$

$V\vec_{Ipcp2,pcp/0} = V\vec_{Ipcp1,pcp/0} + \Omega\vec_{pcp/0} \wedge I_{pcp1}I_{pcp2} = 2\omega_{pcp} R_{pcp} \vec{z}.$

D'où, en éliminant $\omega_{pcp}R_{pcp}$ et en utilisant Q6 :

$V\vec_{Opcp,ceq/0} = V\vec_{Opcp,pcp/0} = \frac{1}{2} V\vec_{Ipcp2,pcp/0}$

puis, avec le résultat de Q5 :

$V\vec_{Opcp,ceq/0} = -\frac{1}{2} R_{ta} k_{red} \omega_{m}(t)\vec{z}$

$\square$

vers l'ancrage vers $pr$ (tambour)

$v_{ct} = 2v_{cp}$

$v_{cp}$
$V\vec = \vec0$ (C.I.R.)

$I_{pcp1} O_{pcp} I_{pcp2}$
$\vec{z}$
$cp \vec{y}$

Figure 3: Le mouflage de la poulie de contrepoids. Le brin de gauche étant relié à l'ancrage fixe,
$I_{pcp1}$ est de vitesse nulle : c'est le centre instantané de rotation de $pcp/0$. Le champ des vitesses
étant affine, la vitesse croît linéairement de $I_{pcp1}$ à $I_{pcp2}$ et $O_{pcp}$, milieu, va deux fois moins vite que
le brin mobile. C'est l'origine du facteur $\frac{1}{2}$ dans $k_{cin} = k_{red}R_{ta}/2$.

**Commentaire du correcteur.** C'est la question qui produit le facteur $2$ de tout le sujet,
et l'erreur la plus fréquente est de l'oublier en écrivant $V\vec_{Opcp} = V\vec_{Ipcp2}$. Le garde-fou est de citer
explicitement $V\vec_{Ipcp1,pcp/0} = \vec0$, que l'énoncé prend soin de donner, et de reconnaître un centre
instantané de rotation : la vitesse est alors proportionnelle à la distance au C.I.R., et $O_{pcp}$ est
à mi-distance. Deuxième piège : $R_{pcp}$ se simplifie, il ne doit pas figurer dans le résultat final ; s'il y
reste, c'est le signe qu'on a utilisé une seule des deux relations.

**Question 8**

**Stratégie.** Même raisonnement qu'en Q4, appliqué cette fois au câble d'équilibrage $ceq$ : ce câble
relie directement le contrepoids à la nacelle en passant sur la poulie fixe $peq$. La démarche demandée
est donc : identifier les hypothèses, orienter le câble, écrire la conservation de la vitesse de défilement.
**Rédaction.** Démarche. Le câble $ceq$ est inextensible et constamment tendu ; il ne glisse pas sur
la poulie $peq$, elle-même en liaison pivot d'axe fixe $(O_{peq},\vec{x})$ avec le sol. La composante de la vitesse
selon la tangente orientée au câble est donc la même en tout point de $ceq$.
Orientons le câble depuis son extrémité fixée au contrepoids vers son extrémité fixée à la nacelle.
Du côté du contrepoids le câble monte vers $I_{peq1}$ : la tangente orientée est $+\vec{z}$. Après le passage sur
$peq$, le câble redescend vers la nacelle : la tangente orientée est $-\vec{z}$. La conservation de la vitesse de
défilement donne
$V\vec_{Opcp,ceq/0} \cdot \vec{z} = V\vec_{G,N/0} \cdot (-\vec{z}),$

c'est-à-dire
$V\vec_{Opcp,ceq/0} = -V\vec_{G,N/0}$ soit $v_{cp}(t) = -v(t).$

Interprétation : le contrepoids descend exactement à la vitesse à laquelle la nacelle monte — c'est
la fonction même du contrepoids, et c'est bien la relation $v_{cp} = -v$ que l'énoncé adopte en partie C.
$\square$

**Commentaire du correcteur.** La consigne « présenter clairement la démarche mise en œuvre
» signifie que le résultat seul ne vaut rien : il faut nommer les hypothèses (inextensibilité, tension,
non-glissement sur $peq$) et dire pourquoi le passage sur la poulie change le signe de la composante
selon $\vec{z}$ sans changer la vitesse de défilement. Le signe « moins » est le point sensible : une copie

qui écrit $v_{cp} = +v$ obtiendra en Q9 un $k_{cin}$ correct en valeur absolue mais rendra incohérente
toute la partie C (le contrepoids n'aiderait plus, il s'opposerait, et $C_{0}$ ferait intervenir $M_{Np} + M_{cp}$).
Vérification physique immédiate à faire figurer : la nacelle et le contrepoids sont aux deux extrémités
du même câble passant sur une poulie fixe, ils vont donc en sens opposés.

**Question 9**

; **S** i **t** l **r** n **a** e **té** r **g** e **i** s **e** te**.** qOun'àencochmapînoeselre.s résultats Q3 $\rightarrow$ Q5 $\rightarrow$ Q7 $\rightarrow$ Q8, chaque maillon ayant déjà été justifié

**Rédaction.** D'après la question 8, $V\vec_{G,N/0} = -V\vec_{Opcp,ceq/0}$, et d'après la question 7, $V\vec_{Opcp,ceq/0} =$
$-\frac{1}{2}R_{ta}k_{red}\omega_{m}(t)\vec{z}$. Donc
$v(t)\vec{z} = V\vec_{G,N/0} = +\frac{1}{2} R_{ta} k_{red} \omega_{m}(t)\vec{z}.$

La loi entrée-sortie cinématique est donc bien de la forme $v(t) = k_{cin} \omega_{m}(t)$ avec

$k_{cin} = \frac{k_{red} R_{ta}}{2}$ soit $k_{cin} = \frac{1}{153} \times \frac{1,5}{2} = \frac{1,5}{306} = \frac{1}{204} = 4,90 \times 10^{-3}$ m $\cdot$ ra $d^{-1},$

en parfait accord avec la valeur $k_{cin} = 1/204$ donnée en partie C. La chaîne cinématique est ainsi
entièrement linéaire, ce qui était indispensable pour la suite : sans cette linéarité, aucune fonction
de transfert n'aurait de sens. $\square$

**Commentaire du correcteur.** Le sujet donne la valeur $1/204$ vingt lignes plus loin : c'est
une invitation à vérifier, et il faut le faire explicitement — une réponse littérale non confrontée à la
donnée numérique laisse passer une erreur de facteur $2$ ou une confusion rayon/diamètre. Le piège
conceptuel est de croire que $k_{cin} = k_{red}R_{ta}$ (comme pour un simple treuil) : le mouflage divise encore
par deux. On remarquera que $1/204 = \frac{1}{2} \times 1/102$ et que $102 = 153/1,5$, ce qui donne un moyen
mnémotechnique de contrôle.

**Question 10**

**Stratégie.** Convertir la vitesse nominale de rotation en rad $\cdot s^{-1}$, appliquer la loi entrée-sortie,
comparer à $v_{nom}$ et quantifier la marge.
**Rédaction.** La conversion donne
$\omega_{mnom} = 980$ tr $\cdot$ mi $n^{-1} = 980 \times \frac{2\pi}{60} = 102,6$ rad $\cdot s^{-1}.$

La vitesse linéaire maximale accessible à la nacelle vaut donc
$v_{max}^{act} = k_{cin} \omega_{mnom} = \frac{102,6}{204} = 0,503$ m $\cdot s^{-1}.$

$v_{max}^{act} = 0,503$ m $\cdot s^{-1} \geqslant v_{nom} = 0,500$ m $\cdot s^{-1}$

L'actionneur est donc capable d'assurer la vitesse nominale de la nacelle. Réciproquement, atteindre
$v_{nom} = 0,5$ m $\cdot s^{-1}$ demande $\omega_{m} = v_{nom}/k_{cin} = 0,5 \times 204 = 102$ rad $\cdot s^{-1}$, soit $974$ tr $\cdot$ mi $n^{-1}$ : le
moteur travaille à $99,4 \%$ de sa vitesse nominale. La marge est donc de $0,6 \%$ seulement — le
dimensionnement est au plus juste, et tout glissement résiduel du câble ou toute erreur sur $R_{ta}$
ferait perdre le critère. On note aussi que le critère de sécurité $v_{max} = 0,6$ m $\cdot s^{-1}$ ne peut de toute
façon pas être dépassé par l'actionneur en régime nominal, ce qui constitue une sécurité intrinsèque.
$\square$

**Commentaire du correcteur.** L'erreur mécanique est la conversion : $980$ tr $\cdot$ mi $n^{-1}$ n'est pas
$980/60$ rad $\cdot s^{-1}$, il manque le $2\pi$. Le mot « conclure » impose une phrase de conclusion explicite,
et la valeur de la marge donne du relief à la réponse : dire « l'actionneur convient, avec $0,6 \%$ de
marge » vaut mieux que « $0,503 > 0,5$ donc oui ». Rappelons enfin que ce calcul ne dit rien du
couple disponible : la capacité en vitesse et la capacité en couple sont deux vérifications distinctes,
la seconde sera faite en Q19 et Q21 ( $186$ kW à comparer aux $200$ kW de l'actionneur).

## Partie C — Modélisation de la dynamique de la nacelle

**Question 11**

**Stratégie.** Application directe des deux formules du cours : énergie cinétique d'un solide en
translation, énergie cinétique d'un solide en rotation autour d'un axe fixe.
**Rédaction.** Sous-ensemble $Np$. La nacelle et ses passagers sont animés d'un mouvement de
translation rectiligne verticale par rapport à $R$ ; tous les points ont la vitesse $v(t)\vec{z}$. Donc
$\frac{0}{E = M v^{2}(t)}$

$c_{,Np/0} \frac{1}{2} N_{p}$

Rotor de l'actionneur $+$ réducteur. Cet ensemble est en rotation autour de l'axe fixe de
l'actionneur, de moment d'inertie $J_{m}$ rapporté à cet axe, à la vitesse angulaire $\omega_{m}(t)$. Donc
$\frac{r}{E = J \omega^{2} (t)}$

$c_{,mr/0} \frac{1}{2} m_{r} m$

Tambour $ta$. Solide en rotation autour de l'axe fixe $(O_{ta},\vec{x})$, de moment d'inertie $J_{ta}$ autour de
cet axe :
$E_{c,ta/0} = \frac{1}{2} J_{ta} \omega_{ta}^{2}(t)$

$\square$

**Commentaire du correcteur.** Question de prise en main : quelques lignes suffisent, mais il
faut justifier la nature du mouvement avant d'appliquer la formule (translation pour $Np$, rotation
autour d'un axe fixe pour $mr$ et $ta$) — c'est ce qui distingue l'application d'une formule apprise
d'une modélisation. Piège d'énoncé : l'inertie $J_{mr}$ est déjà celle de l'ensemble « rotor $+$ réducteur »
rapportée à l'axe de l'actionneur ; il ne faut donc ni la multiplier par $k_{red}^{2}$ ni ajouter un terme pour
le réducteur.

**Question 12**

**Stratégie.** Passer en revue tous les constituants de $\Sigma$ et statuer sur chacun, y compris ceux dont
l'énergie cinétique est nulle : c'est un inventaire, il doit être exhaustif.
**Rédaction.** L'ensemble $\Sigma$ contient, outre $Np$, $\{mr\}$ et $ta$ déjà traités :
• **le contrepoids** $cp$, en translation rectiligne verticale à la vitesse $v_{cp}(t)\vec{z}$, de masse $M_{cp}$ et de
centre de gravité $O_{pcp}$ :
$\frac{1}{2} 2$
$\frac{E_{c,cp/0} = M_{cp} v_{cp}(t)}{nte peq, en rotation auto}$
• **la poulie d'équilibrage équivale** ur de l'axe fixe $(O_{peq},\vec{x})$, de moment
d'inertie $J_{peq}$ :
$\frac{1}{2} 2$
$\frac{E_{c,peq/0} = J_{peq} \omega_{peq}(t)}{ulie de contrepoids pcp}$
• **la poulie de renvoi** $pr$ et **la po** : le Tableau 3 précise « poids et
inertie négligés », c'est-à-dire masse et moment d'inertie nuls ; leur énergie cinétique est donc
nulle, $E_{c,pr/0} = E_{c,pcp/0} = 0$ ;
• **les câbles** $ct$ **et** $ceq$ : poids négligés, donc masse négligée, donc $E_{c,ct/0} = E_{c,ceq/0} = 0$.

$\square$

**Commentaire du correcteur.** Le mot « l'ensemble » de l'énoncé appelle un inventaire complet
: oublier le contrepoids (le plus lourd des solides, $72$ t !) fausse $J_{eq\Sigma}$ de $26 \%$. Inversement, il faut
dire que les poulies $pr$ et $pcp$ et les câbles contribuent pour zéro et pourquoi — une énergie nulle
qui n'est pas justifiée ressemble à un oubli. Attention enfin à ne pas écrire $E_{c,cp/0} = \frac{1}{2}M_{cp}v^{2}$ : c'est
dnuemleéurrisquveitmesesnetsidreesnpteiqctuievepsu»is,qduoen $\vert$ c $v_{c}v_{p}\vert =$. $\vert v\vert$, mais la question demande une expression « en fonction
$cp$

**Question 13**

**Stratégie.** Sommer les cinq contributions, puis tout ramener à la seule variable $\omega_{m}$ à l'aide des cinq
relations cinématiques fournies en tête de partie C. Le carré des rapports de transmission apparaît
naturellement : c'est la notion d'inertie équivalente.
**Rédaction.** L'énergie cinétique d'un ensemble de solides est la somme des énergies cinétiques
de ses constituants :

$E_{c,\Sigma/0} = \frac{1}{2}M_{Np}v^{2} + \frac{1}{2}M_{cp}v_{cp}^{2} + \frac{1}{2}J_{mr}\omega_{m}^{2} + \frac{1}{2}J_{ta}\omega_{ta}^{2} + \frac{1}{2}J_{peq}\omega_{peq}^{2}.$

Les relations cinématiques de l'énoncé donnent

$v = k_{cin}\omega_{m}, v_{cp} = -v = -k_{cin}\omega_{m}, \omega_{ta} = k_{red}\omega_{m}, \omega_{peq} = \frac{v}{R_{peq}} = \frac{k_{cin}}{R_{peq}}\omega_{m}.$

En reportant et en factorisant $\frac{1}{2}\omega_{m}^{2}(t)$ :

$E_{c,\Sigma/0} = \frac{1}{2}\Bigl[M_{Np}k_{cin}^{2} + M_{cp}k_{cin}^{2} + J_{mr} + J_{ta}k_{red}^{2} + J_{peq} \frac{k_{cin}}{R^{2}}_{peq}^{2}\Bigr]\omega_{m}^{2}(t) = \frac{1}{2} J_{eq\Sigma} \omega_{m}^{2}(t),$

avec $\Bigl( \Bigr)$
$J_{eq\Sigma} = J_{mr} + J_{ta} k_{red}^{2} + M_{Np} + M_{cp} + \frac{J_{peq}}{R^{2}} k_{cin}^{2}$

$\frac{peq}{2 2 2 2}$
Contrôle numérique. $J_{mr} = 11$ kg $\cdot$ m ; $J_{ta}k_{red} = 24120/153 = 1,03$ kg $\cdot$ m ; $(M_{Np} + M_{cp})k_{cin}^{2} =$
$182000/204^{2} = 4,37$ kg $\cdot m^{2}$. La somme partielle vaut $16,40$ kg $\cdot m^{2}$, et l'énoncé annonce $J_{eq\Sigma} =$
$16,8$ kg $\cdot m^{2}$ : le terme restant, $J_{peq}k_{cin}^{2}/R_{peq}^{2} \simeq 0,40$ kg $\cdot m^{2}$, correspond à $R_{peq} \simeq 1,1$ m, valeur tout
à fait plausible pour une poulie de tête de mât. Le modèle est donc cohérent. $\square$

**Commentaire du correcteur.** Trois vérifications à ne pas manquer. D'abord le carré : une
inertie se ramène avec le carré du rapport de transmission, une erreur ici change $J_{eq\Sigma}$ d'un facteur
$153$. Ensuite le contrepoids apparaît en $+M_{cp}k_{cin}^{2}$ et non $-M_{cp}k_{cin}^{2}$ : c'est $v_{cp}^{2} = v^{2}$ qui est en jeu,
le signe de $v_{cp}$ disparaît au carré — c'est le piège classique de cette question, et il est immédiat à
détecter puisqu'une énergie cinétique est toujours positive. Enfin l'homogénéité : $Mk_{cin}^{2}$ est bien
en kg $\cdot m^{2}$ puisque $k_{cin}$ est en m $\cdot$ ra $d^{-1}$ et le radian sans dimension. Le contrôle numérique, gratuit,
sécurise toute la suite du problème.

**Question 14**

**Stratégie.** Seul le terme $M_{Np}k_{cin}^{2}$ dépend du nombre de passagers. On calcule donc directement
$\Delta J_{eq\Sigma}$ puis on le rapporte à $16,8$ kg $\cdot m^{2}$.

**Rédaction.** Dans $J_{eq\Sigma}$, la seule grandeur qui varie avec $n$ est $M_{Np}$ : d'après le Tableau 3 la
masse des passagers vaut $m_{p} = 80n$, plafonnée à $16000$ kg pour $n = 200$. Le passage de $n = 200$ à
$n = 0$ retire donc $16000$ kg :

$\Delta J_{eq\Sigma} = -m_{p,max} k_{cin}^{2} = -\frac{16000}{204^{2}} = -\frac{16000}{41616} = -0,384$ kg $\cdot m^{2}.$

La variation relative vaut donc

$\vert\frac{\Delta J_{eq\Sigma}}{J_{eq\Sigma}}\vert = \frac{0,384}{16,8} = 2,3 \times 10^{-2}$

$\vert\frac{\Delta J_{eq\Sigma}}{J_{eq\Sigma}}\vert = 2,3 \% \ll 1 \bigl(J_{eq\Sigma}(n = 0) = 16,4$ kg $\cdot m^{2}\bigr)$

Cette variation est négligeable : on pourra dans toute la suite adopter une inertie équivalente
constante, indépendante du chargement, ce qui est exactement ce que fait la partie D en posant
$J_{0} = 16,8$ kg $\cdot m^{2}$ quel que soit $n$. $\square$

**Commentaire du correcteur.** La raison profonde de ce résultat contre-intuitif — $16$ tonnes de
passagers ne pèsent que $2 \%$ de l'inertie ! — mérite une phrase : la masse de la nacelle est ramenée
sur l'axe moteur avec le facteur $k_{cin}^{2} \approx 2,4 \times 10^{-5}$, si bien que $110$ t ne « pèsent » que $2,6$ kg $\cdot m^{2}$
face aux $11$ kg $\cdot m^{2}$ du rotor. C'est l'inertie du rotor qui domine, phénomène classique des chaînes
très réductrices. Piège : la question porte sur l'inertie, pas sur le couple — les passagers auront en
revanche un effet de premier ordre sur les efforts (Q25, Q31), et il ne faut pas conclure hâtivement
que « les passagers ne changent rien ».

**Question 15**

**Stratégie.** La puissance galiléenne d'une action mécanique modélisée par un glisseur au centre de
gravité vaut le produit scalaire de la résultante par la vitesse du centre de gravité.
**Rédaction.** L'action de la pesanteur sur un solide de masse $M$ est un glisseur de résultante
$-Mg\vec{z}$ appliqué en son centre de gravité. Sa puissance galiléenne est donc $\mathcal{P} = -Mg\vec{z} \cdot V\vec_{G,solide/0}$.

Sur $Np$, de centre de gravité $G$ animé de $v(t)\vec{z}$ :

$\mathcal{P}_{pes\rightarrow Np/0} = -M_{Np} g v(t) \bigl( = -1,08 \times 10^{6} v(t)$ W avec $v$ en m $\cdot s^{-1}\bigr)$

Sur $cp$, de centre de gravité $O_{pcp}$ animé de $v_{cp}(t)\vec{z} = -v(t)\vec{z}$ :

$\mathcal{P}_{pes\rightarrow cp/0} = -M_{cp} g v_{cp}(t)$

$\mathcal{P}_{pes\rightarrow cp/0} = +M_{cp} g v(t) \bigl( = +7,06 \times 10^{5} v(t)$ W $\bigr)$

Les deux puissances sont de signes opposés : à la montée ( $v > 0$) la pesanteur est résistante pour la
nacelle et motrice pour le contrepoids qui descend. Leur somme, $-(M_{Np}-M_{cp})gv$, ne fait intervenir
que la différence des masses — c'est tout l'intérêt du contrepoids. $\square$

**Commentaire du correcteur.** L'erreur de signe est ici la seule faute possible, et elle est fatale
pour la suite : il faut passer par $v_{cp} = -v$ (question 8) et non écrire directement $-M_{cp}gv$. Le contrôle
physique est immédiat et doit figurer sur la copie : à la montée le contrepoids descend, la pesanteur
travaille positivement sur lui. L'énoncé demande « notamment en fonction de $v(t)$ » : c'est une
invitation à exprimer les deux puissances avec la même variable $v$, ce qui prépare la factorisation de
Q18.

**Question 16**

**Stratégie.** Isoler $\Sigma$, tracer mentalement la frontière, et recenser tout ce qui la traverse : actions
à distance (pesanteur sur les solides restants) et actions de contact avec l'extérieur (stator, liaisons
avec le sol, ancrage du câble). Pour chacune, on calcule ou on justifie la nullité.
**Rédaction.** L'ensemble isolé est $\Sigma = \{Np, mr, ta, pr, pcp, peq, ct, ceq, cp\}$. Son extérieur
comprend le sol $0$ et le mât (qui lui est encastré), ainsi que le stator de l'actionneur. Les actions
extérieures autres que celles de la question 15 sont les suivantes.
(a) Pesanteur sur les solides restants. Le tambour $ta$, l'ensemble $\{$ rotor $+$ réducteur $\}$ et la poulie
$peq$ sont en rotation autour d'axes fixes passant par leur centre de gravité : la vitesse de leur centre
de gravité est nulle, donc leur puissance pesanteur est nulle. Les poulies $pr$ et $pcp$ et les deux câbles
ont un poids négligé (Tableau 3), donc une puissance nulle. Au total $\mathcal{P}_{pes\rightarrow\Sigma\backslash\{Np,cp\}/0} = 0$.

(b) Action du stator sur le rotor. Le stator est solidaire du bâti, donc extérieur à $\Sigma$. Son action
est un torseur couple de moment $c_{em}(t)\vec{x}$, et le rotor a pour torseur cinématique $\{\omega_{m}\vec{x}; V\vec \}$ ; la
puissance d'un torseur couple est le produit du moment par le vecteur taux de rotation :

$\mathcal{P}_{stator\rightarrow mr/0} = c_{em}(t)\vec{x} \cdot \omega_{m}(t)\vec{x} = c_{em}(t)\omega_{m}(t)$

(c) Liaisons pivots avec le sol. Les liaisons $ta/0$, $pr/0$ et $peq/0$ sont des pivots d'axes fixes,
s $0$ u.pOprosléeessopla $0$ rfaeisttesim. Pmooubriluendealniasis $R$ on,pdaornfacit $\mathcal{P}$ e, la puis $=$ sa $0$ n,cde'doeùs $\mathcal{P}$ inter-effo $=$ rt $0$ s epsotunrucllhea:cu $\mathcal{P}n_{0}e_{\rightarrow}d_{S}$ e $+$ c $\mathcal{P}e_{S}s_{\rightarrow}$ t $r_{0}$ o $=$ is
liaisons. $0 S^{\rightarrow0/0} 0^{\rightarrow S/0}$

(d) Ancrage du câble tracteur au sol. L'extrémité de $ct$ est fixée au sol : le point d'application de
l'action du sol sur le câble a une vitesse nulle dans $R_{0}$, donc la puissance de cette action est nulle.
(e) Guidage de la nacelle par le mât. Il est modélisé par une liaison parfaite avec le bâti fixe ; par
le même argument qu'en (c), sa puissance est nulle. Les actions aérodynamiques et les perturbations
de vent sont négligées par hypothèse.
Au total, en ajoutant les résultats de la question 15 :

$\mathcal{P}_{ext\rightarrow\Sigma/0} = c_{em}(t)\omega_{m}(t) - \bigl(M_{Np} - M_{cp}\bigr)g v(t)$

$\square$

**Commentaire du correcteur.** La question demande deux choses — lister puis calculer ou
justifier — et l'oubli le plus coûteux est celui du couple moteur, qui est la seule puissance motrice
du système : sans lui, l'équation de mouvement de Q18 n'existe pas. Le deuxième oubli fréquent est
l'ancrage au sol du câble tracteur, action bien extérieure à $\Sigma$ ; sa puissance est nulle, mais parce que
le point d'application est fixe, pas parce que « la liaison est parfaite ». Attention à la formulation
de l'argument (c) : dire « la liaison est parfaite donc sa puissance est nulle » est incomplet — une
liaison parfaite annule la puissance des inter-efforts, et c'est l'immobilité du sol qui permet d'en
déduire la nullité de la puissance de $0$ sur $S$.

**Question 17**

**Stratégie.** Recenser les sources possibles de puissance intérieure — liaisons internes, contacts avec
frottement, déformations — et montrer que chacune est annulée par une hypothèse de l'énoncé.
**Rédaction.** La puissance des inter-efforts intérieurs à $\Sigma$ est nulle en vertu de trois hypothèses
cumulées.
(i) « Toutes les liaisons sont supposées parfaites » (hypothèse de la partie C) : par définition, la
puissance des inter-efforts transmis par une liaison parfaite est nulle. Cela couvre les liaisons
$ta/0$ et $pcp/cp$ ainsi que le réducteur, supposé lui aussi parfait.
(ii) Les contacts câble/poulie et câble/tambour sont sans glissement relatif : la vitesse de glissement
y est nulle, donc la puissance des actions de contact (y compris leur éventuelle composante
tangentielle) est nulle. C'est ce qui autorise à ne pas modéliser d'adhérence dissipative.
(iii) Les câbles sont inextensibles et constamment tendus, et les solides sont indéformables : aucune
énergie n'est stockée élastiquement ni dissipée par déformation interne ; la puissance des efforts
de cohésion interne d'un solide indéformable est nulle.
$\mathcal{P}_{int,\Sigma} = 0$

$\square$

**Commentaire du correcteur.** L'hypothèse la plus souvent oubliée est la deuxième : sans
le non-glissement, un contact peut être parfaitement « lisse » au sens de la liaison et néanmoins
dissiper par frottement de glissement. Les trois arguments couvrent trois familles distinctes d'efforts

intérieurs (liaisons, contacts, cohésion) et c'est cette exhaustivité qui est attendue. Signalons que ces
hypothèses seront précisément celles qu'il faudra remettre en cause en Q31 pour rendre le modèle
énergétique réaliste : il est habile de le mentionner ici en une phrase.

**Question 18**

**Stratégie.** Le théorème de l'énergie cinétique appliqué à l'ensemble $\Sigma$ dans le référentiel galiléen
$R_{0}$ : la dérivée de l'énergie cinétique égale la somme des puissances extérieures et intérieures. On
dérive $E_{c,\Sigma/0}$ obtenue en Q13, on reporte les puissances de Q15–Q17, puis on simplifie par $\omega_{m}$.
**Rédaction.** Le référentiel $R_{0}$ est galiléen (hypothèse du Tableau 3) et $\Sigma$ est un ensemble de
solides de masse constante. Le théorème de l'énergie cinétique s'écrit

$\frac{dE_{c,\Sigma/0}}{dt} = \mathcal{P}_{ext\rightarrow\Sigma/0} + \mathcal{P}_{int,\Sigma}.$

D'après la question 17, $\mathcal{P}_{int,\Sigma} = 0$. D'après la question 13, $E_{c,\Sigma/0} = \frac{1}{2}J_{eq\Sigma} \omega_{m}^{2}(t)$ avec $J_{eq\Sigma}$ constant
(question 14), donc
$\frac{dE_{c,\Sigma/0}}{dt} = J_{eq\Sigma} \omega_{m}(t) \frac{d\omega_{m}(t)}{dt}.$

D'après les questions 15 et 16, et en utilisant $v(t) = k_{cin}\omega_{m}(t)$ :

$\mathcal{P}_{ext\rightarrow\Sigma/0} = c_{em}(t)\omega_{m}(t) - (M_{Np} - M_{cp})g k_{cin} \omega_{m}(t).$

Le théorème donne donc, pour tout $t$,

$J_{eq\Sigma} \omega_{m}(t)\omega\dot_{m}(t) = \Bigl[c_{em}(t) - (M_{Np} - M_{cp})g k_{cin}\Bigr]\omega_{m}(t).$

Sur tout intervalle où $\omega_{m}(t) /= 0$ on peut simplifier par $\omega_{m}(t)$ ; les deux membres étant continus,
l'égalité obtenue se prolonge par continuité aux instants isolés où $\omega_{m}$ s'annule. D'où l'équation de
mouvement

$J_{eq\Sigma} \frac{d\omega_{m}(t)}{dt} = c_{em}(t) - C_{0}$ avec $C_{0} = \bigl(M_{Np} - M_{cp}\bigr)g k_{cin}$

Numériquement :

$C_{0} = (110000 - 72000) \times 9,81 \times \frac{1}{204} = \frac{372780}{204} = 1,83 \times 10^{3}$ N $\cdot$ m$.$

$\square$

**Commentaire du correcteur.** La simplification par $\omega_{m}$ n'est pas anodine : il faut dire qu'elle
n'est licite que pour $\omega_{m} /= 0$ et invoquer la continuité pour conclure partout — c'est exactement le
genre de rigueur que la question « montrer que » appelle. Deux autres exigences : rappeler que $R_{0}$
est galiléen (hypothèse explicite du Tableau 3) et que $J_{eq\Sigma}$ est constant, faute de quoi la dérivation
de $\frac{1}{2}J\omega^{2}$ ferait apparaître un terme $\frac{1}{2}\dot{J}\omega^{2}$. Enfin, $C_{0}$ est un couple résistant constant : il ne dépend
pas de $\omega_{m}$ et représente le poids apparent $(M_{Np} - M_{cp})g = 373$ kN ramené sur l'axe moteur par le
facteur $k_{cin}$. Vérifier l'homogénéité (N $\times$ m $\cdot$ ra $d^{-1} =$ N $\cdot$ m) coûte une ligne.

**Question 19**

**Stratégie.** À vitesse constante l'accélération angulaire est nulle : l'équation de mouvement dégénère
en une égalité de couples, dont on déduit la puissance.
**Rédaction.** Entre $t_{1}$ et $t_{2}$ la vitesse linéaire de la nacelle est constante et vaut $v_{nom}$, donc
$\omega_{m}(t) = v_{nom}/k_{cin}$ est constante et $d\omega_{m}/dt = 0$. L'équation Eq. 1 se réduit à

$0 = c_{em}(t) - C_{0} =\Rightarrow c_{em}(t) = C_{0}.$

La puissance électromagnétique délivrée par l'actionneur vaut alors
$p_{em}(t) = c_{em}(t)\omega_{m}(t) = C_{0} \frac{v_{nom}}{k_{cin}}$

$p_{em} = \frac{C_{0} v_{nom}}{k_{cin}} =$ constante

Numériquement, $p_{em} = 1,83 \times 10^{3} \times 0,5 \times 204 = 1,86 \times 10^{5}$ W, soit

$p_{em} \simeq 186$ kW

On peut le retrouver directement, sans passer par l'axe moteur : $p_{em} = (M_{Np} - M_{cp})g v_{nom} =$
$38000 \times 9,81 \times 0,5 = 186$ kW — c'est simplement la puissance nécessaire pour élever la masse
apparente $38$ t à $0,5$ m $\cdot s^{-1}$. À la descente ( $\omega_{m} < 0$, $c_{em} = C_{0} > 0$) le modèle prédit $p_{em} = -186$ kW
: l'actionneur fonctionne en génératrice. $\square$

**Commentaire du correcteur.** Le point à retenir est que le modèle prédit une puissance
constante pendant toute la phase à vitesse constante : c'est ce caractère constant, plus que la valeur,
qui sera confronté à la mesure en Q20. La vérification par la voie « $(M_{Np} - M_{cp})gv_{nom}$ » est un
excellent garde-fou et doit figurer sur la copie : elle détecte instantanément une erreur sur $k_{cin}$ ou sur
$C_{0}$. On notera enfin que $186$ kW est à comparer aux $200$ kW de puissance maximale de l'actionneur
: le modèle place le point de fonctionnement à $93 \%$ de la capacité, ce qui est inquiétant et annonce
que le modèle surestime la charge.

**Question 20**

**Stratégie.** Comparer sur deux plans — la valeur et l'allure — puis remonter de l'écart observé
à l'hypothèse fautive. La signature de l'écart (une décroissance avec l'altitude) désigne un effet
dépendant de $z$.
**Rédaction.** Comparaison. Le modèle prévoit $p_{em} = 186$ kW constante entre $t_{1}$ et $t_{2}$, et $-186$ kW
constante entre $t_{5}$ et $t_{6}$. La mesure (figure 6) donne :
• à la montée, une décroissance affine de $150$ kW en $t_{1}$ à $100$ kW en $t_{2}$ ;
• à la descente, une évolution de $-100$ kW en $t_{5}$ à $-150$ kW en $t_{6}$.

Deux écarts, donc : un écart de niveau (la mesure est inférieure de $20$ à $46 \%$ en valeur absolue), et
surtout un écart de nature — la puissance mesurée n'est pas constante. La conclusion s'impose : **le**
**modèle établi n'est pas valide**, il faut l'enrichir.
Diagnostic. Puisque $\omega_{m}$ est constante sur ces phases, la variation de $p_{em}$ est celle du couple
$c_{em}$. Or, à la montée, $z$ croît de $z(t_{1}) = 10$ m à $z(t_{2}) = 120$ m et le couple décroît ; à la descente
$z$ décroît de $120$ à $10$ m et le couple croît en valeur absolue. Dans les deux cas le couple résistant
décroît quand l'altitude croît : il existe un terme de couple proportionnel à $z(t)$, de signe positif dans
l'équation de mouvement. C'est exactement le terme $+k_{crz} z(t)$ de Eq. 2, avec $k_{crz} > 0$.
Hypothèse à remettre en cause. Dans le Tableau 3, la seule hypothèse capable de produire une
dépendance en altitude est : **« Câbles tracteur** $ct$ **et équivalent** $ceq$ **: poids négligés »**. Les
câbles courent sur près de $160$ m de mât ; lorsque la nacelle monte, la longueur de câble suspendue
de son côté diminue tandis que celle du côté du contrepoids augmente, et le déséquilibre de poids
des brins — donc le couple résistant ramené sur l'axe moteur — varie linéairement avec $z$.

Hypothèse invalidée : le poids des câbles n'est pas négligeable

Vérification quantitative. La pente mesurée vaut $\Delta p_{em}/\Delta z = (100 - 150) \times 10^{3}/(120 - 10) =$
$-455$ W $\cdot m^{-1}$. Comme $p_{em} = c_{em}\omega_{m}$ avec $\omega_{m} = 102$ rad $\cdot s^{-1}$, cela correspond à

$\vert\frac{\Delta c_{em}}{\Delta z}\vert = \frac{455}{102} = 4,5$ N$,$

soit très exactement la valeur $k_{crz} = 4,5$ N donnée en partie D. L'interprétation est donc confirmée
par la mesure. $\square$

modèle : $186$ kW
$p_{em}$ [kW]
150 écart : $-k_{crz}z(t)\omega_{m}$
mesure

100

$0$
$t1 t2 t5 t6 t$

-100

-150

modèle : $-186$ kW

Figure 4: Confrontation du modèle (Eq. 1, pointillés) et de la mesure in situ (figure 6, trait plein)
pendant les phases à vitesse constante. Le modèle prédit une puissance constante ; la mesure décroît
avec l'altitude, ce qui trahit un couple résistant fonction de $z$ — le poids des câbles.

**Commentaire du correcteur.** La question comporte trois consignes (comparer, conclure sur
la validité, désigner l'hypothèse) et chacune vaut des points ; se contenter de « le modèle ne colle
pas » n'en rapporte qu'un tiers. Le raisonnement décisif est celui de la signature : puisque $\omega_{m}$ est
constant, toute variation de $p_{em}$ vient du couple, et la seule variable qui évolue pendant la phase est
l'altitude. Deux fausses pistes fréquentes et à écarter explicitement : les frottements (ils donneraient
un couple résistant dépendant de $\omega_{m}$, donc constant à vitesse constante, sans expliquer la pente) et
la variation d'inertie due aux passagers (elle n'intervient pas à accélération nulle). Enfin, l'accord
numérique avec $k_{crz} = 4,5$ N est un cadeau de l'énoncé, à saisir : il transforme une intuition en
démonstration.

**Question 21**

**Stratégie.** Passer Eq. 2 dans le domaine de Laplace en éliminant $Z(p)$ au profit de $\Omega_{m}(p)$ grâce à
$z = k_{cin}\theta_{m}$ et $\theta_{m}$ primitive de $\omega_{m}$. La stabilité se lit ensuite sur la position des pôles.
**Rédaction.** Les conditions de Heaviside étant vérifiées ( $z(0) = 0$, $\theta_{m}(0) = 0$, $\omega_{m}(0) = 0$,
$\Delta c_{em}(0) = 0$), la transformée de Laplace de Eq. 2 donne

$J_{0} p\Omega_{m}(p) = \Delta C_{em}(p) - C_{R}(p) + k_{crz} Z(p).$

Or $z(t) = k_{cin}\theta_{m}(t)$ et $\omega_{m} = \dot{\theta}_{m}$, donc $\Theta_{m}(p) = \Omega_{m}(p)/p$ et $Z(p) = k_{cin}\Omega_{m}(p)/p$. En reportant :

$J_{0} p\Omega_{m}(p) - \frac{k_{crz}k_{cin}}{p} \Omega_{m}(p) = \Delta C_{em}(p) - C_{R}(p).$

En multipliant par $p$ et en factorisant :

$\bigl(J_{0} p^{2} - k_{crz}k_{cin}\bigr)\Omega_{m}(p) = p\bigl[\Delta C_{em}(p) - C_{R}(p)\bigr],$

$H_{1}(p) = \frac{p}{J_{0} p^{2} - k_{crz} k_{cin}}$

Instabilité. Le dénominateur s'annule pour

$\surd \surd -_{2} -_{1}$
$p = \pm \frac{k_{crz} k_{cin}}{J_{0}} = \pm \frac{4,5}{204 \times 16,8} = \pm3,62 \times 10$ rad $\cdot$ s $.$

$H_{1}$ possède donc un pôle réel strictement positif, $p_{+} = +3,62\times10^{-2}$ rad $\cdot s^{-1}$. Or un système linéaire
continu invariant est stable si et seulement si tous les pôles de sa fonction de transfert sont à partie
réelle strictement négative : ici la réponse libre contient un terme en $e^{+p+t}$, de constante de temps
$1/p_{+} = 27,6$ s, qui diverge.

Le modèle est instable : pôle $p_{+} = +3,6 \times 10^{-2}$ rad $\cdot s^{-1} (\tau = 28$ s$)$

Interprétation physique. Le terme $+k_{crz}z$ est une réaction déstabilisante : si la nacelle monte un
peu, le couple résistant diminue, elle accélère, elle monte davantage. Un tel système ne peut pas être
commandé en couple en boucle ouverte, d'où la nécessité de la boucle de stabilisation de la partie
D. $\square$

$Im(p)$
demi-plan stable zéro en $p$ d $=$ em $0$ i-plan instable

$-0,036 +0,036 Re(p)$

Figure 5: Pôles de $H_{1}(p) = p/(J_{0}p^{2} -k_{crz}k_{cin})$ dans le plan complexe. Le pôle de droite est à partie
réelle positive : la commande en couple en boucle ouverte est instable.

**Commentaire du correcteur.** Trois erreurs classiques. La première est d'oublier le lien
$Z(p) = k_{cin}\Omega_{m}(p)/p$ et d'écrire $H_{1}(p) = 1/(J_{0}p)$ : le terme en $z$ disparaît et l'instabilité avec lui,
alors que c'est précisément ce que la question demande de montrer. La deuxième est de conclure
à l'instabilité « parce qu'il y a un pôle nul » : le zéro est en $p = 0$, pas le pôle, et un pôle
nul caractériserait un intégrateur, système juste non asymptotiquement stable, pas divergent. La
troisième est d'invoquer un critère hors programme (Routh, Nyquist) : le programme de MP écarte
explicitement ces critères, il faut argumenter par la position des pôles dans le plan complexe, ce qui
est ici immédiat puisque les pôles sont réels et calculables.
## Partie D — Synthèse d'une loi de commande de l'actionneur

**Question 22**

**Stratégie.** Transformer Eq. 3 dans le domaine de Laplace, l'injecter dans Eq. 2 privée de sa
perturbation, et résoudre en $\Omega_{m}(p)$.
**Rédaction.** Les conditions de Heaviside étant vérifiées, la transformée de Laplace de la loi de
commande Eq. 3 (l'intégrale de $0$ à $t$ se transforme en division par $p$) s'écrit

$\Delta C_{em}(p) = -K_{1} \Omega_{m}(p) - \frac{K_{2}}{p}\Bigl(\Omega_{m}(p) - K_{3} \Omega_{mc}(p)\Bigr).$

Eq. 2 avec $C_{R}(p) = 0$ et $Z(p) = k_{cin}\Omega_{m}(p)/p$ donne

$J_{0} p\Omega_{m}(p) = \Delta C_{em}(p) + \frac{k_{crz}k_{cin}}{p} \Omega_{m}(p).$

En substituant puis en multipliant les deux membres par $p$ :

$J_{0} p^{2} \Omega_{m} = -K_{1} p\Omega_{m} - K_{2} \Omega_{m} + K_{2}K_{3} \Omega_{mc} + k_{crz}k_{cin} \Omega_{m},$

soit, en regroupant,

$\Bigl(J_{0} p^{2} + K_{1} p + K_{2} - k_{crz}k_{cin}\Bigr)\Omega_{m}(p) = K_{2}K_{3} \Omega_{mc}(p).$

$H_{stab}(p) = \frac{\Omega_{m}(p)}{\Omega_{mc}(p)} = \frac{K_{2}K_{3}}{J p^{2} + K p + \bigl(K - k k \bigr)}$

$0 1 2 crz cin$

La boucle a bien transformé le système : le coefficient constant du dénominateur, négatif en boucle
ouverte ($-k_{crz}k_{cin}$), devient $K_{2} - k_{crz}k_{cin}$, que l'on pourra rendre positif en choisissant $K_{2}$ assez
grand. $\square$

**Commentaire du correcteur.** L'oubli du terme $k_{crz}k_{cin}$ est ici la faute structurante : il
donnerait $H_{stab} = K_{2}K_{3}/(J_{0}p^{2} + K_{1}p + K_{2})$, un système toujours stable pour $K_{1},K_{2} > 0$, et ferait
disparaître l'intérêt même de la question 24. Attention aussi à ne pas confondre le retour en vitesse
($-K_{1}\omega_{m}$, terme proportionnel) et le terme intégral, qui porte sur l'écart $\omega_{m} - K_{3}\omega_{mc}$ : c'est ce
dernier, et lui seul, qui fait entrer la consigne. Enfin la variable muette $x$ de l'intégrale n'a pas à
survivre dans la transformée : $\int_{0}^{t} f(x)dx \mapstochar-\rightarrow F(p)/p$.

**Question 23**

**Stratégie.** Mettre $H_{stab}$ sous forme canonique, puis identifier terme à terme avec la forme imposée.
Trois équations, trois inconnues.
**Rédaction.** En divisant numérateur et dénominateur par $(K_{2} - k_{crz}k_{cin})$, supposé non nul :

$\frac{K_{2}K_{3}}{K_{2} - k_{crz}k_{cin}}$

$H_{stab}(p) = .$
$1 + \frac{K_{1}}{K_{2} - k_{crz}k_{cin}} p + \frac{J_{0}}{K_{2} - k_{crz}k_{cin}} p^{2}$

L'identification avec $H_{stab}(p) = 1/\bigl(1 + \frac{2\xi s}{\omega0s}p + \frac{p^{2}}{\omega_{0s}^{2}}\bigr)$ impose trois conditions.

(i) Gain statique unitaire : $K_{2}K_{3} = K_{2} - k_{crz}k_{cin}$.
(ii) Terme en $p^{2}$ : $\frac{J_{0}}{K_{2} - k_{crz}k_{cin}} = \frac{1}{\omega^{2}}$, d'où $K_{2} - k_{crz}k_{cin} = J_{0} \omega_{0s}^{2}$.

$0s$
(iii) Terme en $p$ : $\frac{K_{1}}{K_{2} - k_{crz}k_{cin}} = \frac{2\xi_{s}}{\omega_{0s}}$, d'où $K_{1} = \frac{2\xi_{s}}{\omega_{0s}} J_{0} \omega_{0s}^{2}$.

On en déduit

$2 2$
$K_{1} = 2\xi_{s} \omega_{0s} J_{0} K_{2} = J_{0} \omega_{0s} + k_{crz} k_{cin} K_{3} = \frac{J_{0} \omega_{0s}}{J_{0} \omega^{2} + k_{crz} k_{cin}} = 1 - \frac{k_{crz}k_{cin}}{K_{2}}$

$0s$

Ces trois constantes sont bien positives, comme l'exige l'énoncé, dès que $\xi_{s} > 0$ ; et $K_{3} < 1$
strictement. $\square$

**Commentaire du correcteur.** La forme canonique imposée a un gain statique égal à $1$ : c'est
cette condition, souvent négligée, qui détermine $K_{3}$ — sans elle le système ne suivrait pas la consigne.
Le rôle de $K_{3}$ mérite une phrase d'interprétation : il corrige exactement le biais introduit par le terme
:délisrteab $K$ ilis $=$ an $2$ t $\xi k_{c}\omega_{rz}k_{c}(_{in}$ en, doeusbolriatentqu $J$ e) $\omega o_{m}$ u $\rightarrow K\omega=_{mc}J$ en $\omega r_{2}$ ég(iemneopuebrlmiaannte $k$ nt. E $k$ rre)u;rld'h'iodmenotgifiéncaéittiéontrfarénqcuheen—te
$1 s 0s 0 2 0 0s crz cin$
$K_{1}$ multiplie une vitesse angulaire pour donner un couple, il est donc en N $\cdot$ m $\cdot$ s $\cdot$ ra $d^{-1}$.

**Question 24**

**Stratégie.** Traduire les deux lignes du Tableau 4 : $\omega_{0s} = 3$ rad $\cdot s^{-1}$ est une égalité, qui fixe $K_{2}$ ;
$\xi_{s} \geqslant 1$ est une inégalité, qui donne une condition sur $K_{1}$.

**Rédaction.** Avec $J_{0} = 16,8$ kg $\cdot m^{2}$, $k_{cin} = 1/204$ m $\cdot$ ra $d^{-1}$ et $k_{crz} = 4,5$ N, on calcule d'abord le
terme correctif :
$k_{crz} k_{cin} = \frac{4,5}{204} = 2,21 \times 10^{-2}$ N $\cdot$ m $\cdot$ ra $d^{-1}.$

Pulsation propre. Le critère $\omega_{0s} = 3$ rad $\cdot s^{-1}$ fixe $K_{2}$ :

$K_{2} = J_{0} \omega_{0s}^{2} + k_{crz}k_{cin} = 16,8 \times 9 + 0,0221 = 151,2 + 0,02$

$2 -1$
$\frac{K_{2} = 1,512 \times 10 N \cdot m \cdot rad}{-4}$

Le terme $k_{crz}k_{cin}$ ne pèse que $1,5 \times 10$ de $K_{2}$ : il est numériquement négligeable, mais c'est lui
qui portait toute l'instabilité — il ne doit surtout pas être omis dans le raisonnement.
Amortissement. Le critère $\xi_{s} \geqslant 1$ donne

$K_{1} = 2\xi_{s} \omega_{0s} J_{0} = 2 \times \xi_{s} \times 3 \times 16,8 = 100,8\xi_{s}$

$\geqslant 2 -^{1}$
$\frac{K_{1} 1,008 \times 10 N \cdot m \cdot s \cdot rad}{22 = 0,99985 \simeq 1.}$

On note enfin $K_{3} = 151,2/151,$
Contrôle a posteriori. L'énoncé de la question suivante fournit la forme factorisée $H =$
$\xi12/,9\bigl[\simeq9(1$ r $2$ a $+$,dc $\cdot$' $1$ se$,^{-}$ s $2t^{1}4$-à $p$ e-$)$ td $(1$ i $2$ r $\xi$ e $+_{s}/K0\omega,_{0}0_{s}\simeq9p=2)\bigr]\times1$.$,233\times$ E,n $3$ s $\times$ odité $1$ v $6\xi$ e$,_{s}8$ lo $==$ pp $12$ a$,,$ n $90$ t $9\times$,. $11$ L $0+e_{2}$ Nr $1$ é $\cdot,$ gm $3$ l $3$ a $\cdot p$ sg $\cdot$ er $+$ aedff $0_{-},$ e $1_{1}$ c $1$ t:i $1$ vl $6$ ae $pm^{2}$ v,aenloetunrreleittsetn $\omega$ b $u^{0}i^{s}$ ecno $=$ rdrae $1$ snp$/$ s $\surd$ oln $e^{\frac{s_{tab}(p)}{0,1116}}$ ddodmonacin $=$ àe

$s 1$
autorisé, et l'ensemble du dimensionnement est cohérent. $\square$

**Commentaire du correcteur.** La subtilité de la question est la différence de statut des deux
critères : « $\omega_{0s} = 3$ » est une égalité (donc $K_{2}$ est déterminé), tandis que « $\xi_{s} \geqslant 1$ » est une inégalité
(donc $K_{1}$ est seulement minoré). Répondre par deux valeurs numériques uniques, ou par deux
inégalités, manque la moitié de la question. Deuxième point : il est tentant de négliger $k_{crz}k_{cin}$ dès
l'expression littérale ; il faut au contraire l'écrire, puis constater qu'il est négligeable devant $151,2$ —
la différence entre « je le néglige après l'avoir évalué » et « je l'ai oublié » est visible sur une copie.
Le contrôle par la forme factorisée donnée plus loin est un luxe que le sujet offre gratuitement.

**Question 25**

**Stratégie.** Appliquer le théorème de la valeur finale, d'abord à $\omega_{m}$, puis à $\theta_{m}$ dont la transformée
est $\Omega_{m}(p)/p$. C'est la présence du pôle en $p = 0$ apporté par l'intégration qui fait apparaître l'erreur
de position.
**Rédaction.** Pour une perturbation en échelon $c_{R}(t) = C_{R0}(n)$ constante, $C_{R}(p) = C_{R0}(n)/p$.
Avec la fonction de transfert fournie,

$\Omega_{m}(p) = G_{s}(p)C_{R}(p) = -H_{stab}(p) \frac{p}{J_{0}\omega^{2}} \times \frac{C_{R0}(n)}{p} = -\frac{H_{stab}(p)C_{R0}(n)}{J_{0} \omega^{2}}.$

$0s 0s$

Effet sur la vitesse. Les pôles de $H_{stab}$ sont à partie réelle strictement négative (question 26 :
$-0,806$ et $-11,1$ rad $\cdot s^{-1}$), donc $p\Omega_{m}(p)$ n'a que des pôles à partie réelle négative et le théorème de
la valeur finale s'applique :

$\omega_{m}(+\infty) =_{p}li_{\rightarrow}m_{0}p\Omega_{m}(p) =_{p}li_{\rightarrow}m_{0} -\frac{pH_{stab}(p)C_{R0}(n)}{J_{0}\omega^{2}}_{0s} = 0.$

La perturbation n'a donc aucun effet sur la vitesse en régime permanent.
Effet sur la position. En revanche $\Theta_{m}(p) = \Omega_{m}(p)/p$, et

$\theta_{m}(+\infty) =_{p}li_{\rightarrow}m_{0}p\Theta_{m}(p) =_{p}li_{\rightarrow}m_{0}\Omega_{m}(p) = -\frac{H_{stab}(0)C_{R0}(n)}{J_{0} \omega^{2}}_{0s} = -\frac{C_{R0}(n)}{J_{0} \omega^{2}}_{0s},$

puisque $H_{stab}(0) = 1$. D'où

$\theta_{m}(+\infty) = -\frac{C_{R0}(n)}{J_{0} \omega^{2}} /= 0$ et $\Delta z(+\infty) = k_{cin} \theta_{m}(+\infty) = -\frac{k_{cin} C_{R0}(n)}{J_{0} \omega^{2}}$

$0s 0s$

Comme $C_{R0}$ dépend du nombre $n$ de passagers (l'énoncé précise que $c_{R}$ prend « notamment » en
compte la présence ou non de passagers), la position angulaire finale du moteur, et donc l'altitude
finale de la nacelle, dépendent de $n$ : **la masse des passagers décale définitivement la position**
**de la nacelle**.
Ordre de grandeur. $J_{0}\omega_{0s}^{2} = 151,2$ N $\cdot$ m $\cdot$ ra $d^{-1}$, donc $\Delta z = -C_{R0}(n)/(204 \times 151,2) =$
$-C_{R0}(n)/3,08 \times 10^{4}$ mètres. Si l'on modélise $C_{R0}(n)$ comme le poids des passagers ramené sur
l'axe moteur, $C_{R0}(200) = 80 \times 200 \times 9,81 \times k_{cin} = 769$ N $\cdot$ m, on obtient $\Delta z \simeq -2,5 \times 10^{-2}$ m, soit
$-25$ mm : cinq fois la tolérance $\Delta z \leqslant 5$ mm du Tableau 2. La seule boucle de stabilisation ne suffit
donc pas, ce qui motive l'asservissement de la partie D-II. $\square$

**Commentaire du correcteur.** Le cœur de la question est la distinction entre la vitesse
(insensible) et la position (sensible) : c'est le même signal $\Omega_{m}(p)$, mais l'intégration ajoute un
pôle en $0$ qui change le résultat du théorème de la valeur finale. Beaucoup de copies s'arrêtent à
$\omega_{m}(\infty) = 0$ et concluent — à tort — que la perturbation est sans effet. Deuxième exigence : vérifier
que le théorème de la valeur finale est applicable, c'est-à-dire que $pF(p)$ n'a que des pôles à partie
réelle strictement négative ; l'appliquer à un système instable donnerait n'importe quoi. Enfin, le
zéro en $p$ de $G_{s}$ n'est pas décoratif : c'est lui qui annule l'effet sur la vitesse, et le signaler montre
qu'on a compris la structure.

**Question 26**

**Stratégie.** Les pôles se lisent directement sur la forme factorisée. Le pôle dominant est celui dont
la constante de temps est la plus grande, c'est-à-dire celui qui est le plus proche de l'axe imaginaire.
La compensation consiste à placer le zéro du correcteur sur ce pôle.
**Rédaction.** Avec $H_{stab}(p) = \frac{1}{(1 + 1,24p)(1 + 0,09p)}$, les pôles annulent le dénominateur :

$p_{1} = -\frac{1}{1,24} = -0,806$ rad $\cdot s^{-1}, p_{2} = -\frac{1}{0,09} = -11,1$ rad $\cdot s^{-1}$

Ce sont deux pôles réels négatifs : la boucle de stabilisation est bien stable et apériodique ( $\xi_{s} \geqslant 1$),
conformément au Tableau 4.
Pôle dominant. Les constantes de temps associées valent $\tau_{1} = 1,24$ s et $\tau_{2} = 0,09$ s. Le mode
associé à $p_{2}$ s'éteint en $\tau_{2} \ll \tau_{1}$ : c'est le mode lent, associé au pôle le plus proche de l'axe imaginaire,
qui impose la dynamique de la réponse. Le rapport $\tau_{1}/\tau_{2} = 13,8 > 10$ justifie que la domination soit
franche et que la réduction d'ordre soit légitime.

Pôle dominant : $p_{1} = -0,806$ rad $\cdot s^{-1} (\tau_{1} = 1,24$ s$)$

Réglage de $T_{i}$. Le correcteur $C(p) = K_{i}\frac{1 + T_{i}p}{T_{i}p}$ possède un zéro en $p = -1/T_{i}$. Le compenser

avec le pôle dominant impose $1/T_{i} = 1/1,24$ :

$T_{i} = 1,24$ s

La fonction de transfert en boucle ouverte corrigée devient alors

$FTBO(p) = C(p)H_{stab}(p) = \frac{K_{i}}{1,24p(1 + 0,09p)}.$

$\square$

**Commentaire du correcteur.** Deux confusions à éviter. La première : « dominant » ne veut
pas dire « de plus grand module » mais « de plus petit module », c'est-à-dire le plus proche de l'axe
imaginaire, donc le plus lent — c'est le mode qui persiste le plus longtemps. La seconde : le rapport
de $10$ entre constantes de temps n'est pas une règle arbitraire, c'est le seuil au-delà duquel négliger
le mode rapide fausse peu la réponse ; le citer justifie la démarche. Enfin, il faut expliciter la FTBO
obtenue après compensation : elle sera l'objet des questions 27 et 29, et sa forme (un intégrateur et
un pôle) explique à elle seule tous les résultats qui suivent.

**Question 27**

**Stratégie.** Étudier séparément les deux marges sur la FTBO corrigée. Pour la marge de gain, on
cherche la pulsation où la phase vaut $-180^{\circ}$ ; pour la marge de phase, on cherche la pulsation où la
phase vaut $-100^{\circ}$ et on lit le gain à corriger sur la figure 8.
**Rédaction.** Après compensation, $FTBO(p) = \frac{K_{i}}{1,24p(1 + 0,09p)}$, dont le comportement

fréquentiel est

$\vert FTBO(j\omega)\vert = 1,24\omega\surd_{\frac{K_{i}}{1 + (0,09\omega)^{2}}}, arg FTBO(j\omega) = -90^{\circ} - arctan(0,09\omega).$

Marge de gain. Pour tout $\omega$ fini, $arctan(0,09\omega) < 90^{\circ}$, donc la phase reste strictement supérieure
às'a$-$ p $1$ p $8$ r $0o^{\circ}$ ch:aenltlednee$-$ te $1$ n $8$ d $0^{\circ}$ vsearnss$-$ l $1$'a $8$ t $0t^{\circ}$ eiqnuderel.orIslqnu'eex $\omega$ is $\rightarrow$ te d $+$ o $\infty$ nc. aLuacufingeurpeu8lsaleticoonndfiermpeh,alsaec$-$ ou $18$ rb $0e^{\circ}$ d: e phase

la marge de gain est infinie, quel que soit $K_{i} > 0$

et le critère $M_{G} \geqslant 50$ dB est satisfait sans condition. On remarque que le gain de la FTBO ne
dépend de $K_{i}$ que par un décalage vertical de la courbe de gain, sans effet sur la phase : changer $K_{i}$
ne peut pas créer de pulsation de phase $-180^{\circ}$.
Marge de phase. La marge de phase vaut $M_{\varphi} = 180^{\circ} +arg FTBO(j\omega_{c})$ où $\omega_{c}$ est la pulsation de
coupure à $0$ dB. Imposer $M_{\varphi} = 80^{\circ}$ revient à $arg FTBO(j\omega_{c}) = -100^{\circ}$, soit

$arctan(0,09\omega_{c}) = 10^{\circ} =\Rightarrow \omega_{c} = \frac{tan10^{\circ}}{0,09} = \frac{0,176}{0,09} = 1,96$ rad $\cdot s^{-1}.$

Sduonrnlae fi $20$ gu $lo$ re $g \bigl[$ 8 $1$,$/$ t $($ r $1$ a$,$ c $2$ é $4$ e $\times$ po $1$ u$,9$ r $6K\times_{i} 1=,011$, $5$ o$)\bigr]$ n $=$ lit$-$ à $7$ c$,8$ etdteBp).uIllsaftaiuotnduonncgarienmdo'netnevrirloanco$-$ u $8$ rbdeBd(elegcaainlcudlee $8$ xadcBt

pour amener la coupure à $0$ dB en $\omega_{c}$ :

$20log_{10} K_{i} = +7,8$ dB $=\Rightarrow K_{i} = 10^{7,8/20}$

$K_{i} \simeq 2,5 ($ valeur exacte $2,47)$

Lfreéqguaeinnc $\vert$ e $F$ s $T$ e $B$ t $O$ d $\vert$ imétiannutestlaricmteamrgeentdceropihsasasen.t aLvaecco $Kn_{i}$ dàit $\omega$ ionfix«é,mauarggmeedneteprh $Ka_{i}$ sedéapulamceo $\omega$ i $n_{c}$ svéegraslleesàh $8$ a $0u_{\circ}$ te»s

s'écrit donc $0 < K_{i} \leqslant 2,5$, et le réglage nominal, qui réalise l'égalité, est $K_{i} = 2,5$. $\square$

$20$
)B $\omega c = 1,96$
d( $0$
ni
a $-20 Ki = 1$ (figure 8)
G
$K_{i} = 2,47$ (réglage retenu)
$-40$
$10^{-1} 10^{0} 10^{1} 10^{2}$
) $-90$
ge
d( $-120$
es $M\varphi = 80^{\circ}$
a $-150$
h
P
$-180 -_{1} 0$ asymptote $-180_{1}^{\circ}$ jamais atteinte $2$
$10 10 10 10$
Pulsation (rad $\cdot s^{-1}$)

Figure 6: Diagramme de Bode de la FTBO corrigée. La phase reste strictement au-dessus de $-180^{\circ}$
: la marge de gain est infinie. Le réglage $K_{i} = 2,47$ amène la coupure à $0$ dB en $\omega_{c} = 1,96$ rad $\cdot s^{-1}$,
où la phase vaut $-100^{\circ}$, soit une marge de phase de $80^{\circ}$.

**Commentaire du correcteur.** La marge de gain infinie déroute et beaucoup de copies
inventent une valeur. Le raisonnement correct tient en une ligne : la phase d'un intégrateur suivi
d'un unique pôle du premier ordre est comprise dans $]-180^{\circ},-90^{\circ}]$, donc elle n'atteint jamais $-180^{\circ}$
; il n'existe pas de pulsation de phase $-180^{\circ}$, donc pas de marge de gain finie. Il faut le dire, pas le
contourner. Sur la marge de phase, l'erreur d'orientation est fréquente : on cherche la pulsation où
la phase vaut $-100^{\circ}$, puis on lit le gain — et non l'inverse. Enfin il faut conclure sur le sens de la
condition : $K_{i}$ trop grand dégrade la marge de phase, la condition est donc un majorant.

**Question 28**

**Stratégie.** Même méthode qu'en Q25, mais la structure de $G(p)$ a changé : elle possède maintenant
un zéro double en $p = 0$. On applique deux fois le théorème de la valeur finale, à $\Omega_{m}$ puis à $\Theta_{m}$.
**Rédaction.** Pour $c_{R}(t) = C_{R0}(n)$ constante, $C_{R}(p) = C_{R0}(n)/p$ et

$2 2 3$
$\Omega_{m}(p) = G(p)C_{R}(p) = \frac{a_{0} p}{D(p)} \times \frac{C_{R0}(n)}{p} = \frac{a_{0} pC_{R0}(n)}{D(p)}, D(p) = b_{0} + b_{1}p + b_{2}p + b_{3}p .$

Le réglage du correcteur (question 27) assure la stabilité de la boucle fermée : toutes les racines
de $D$ sont à partie réelle strictement négative, et en particulier $D(0) = b_{0} /= 0$. Le théorème de la
valeur finale est donc applicable.

Vitesse. $2$
$\omega_{m}(+\infty) =_{p}li_{\rightarrow}m_{0}p\Omega_{m}(p) =_{p}li_{\rightarrow}m_{0} \frac{a_{0} p C_{R0}(n)}{D(p)} = \frac{0}{b_{0}} = 0.$

Position. Comme $\Theta_{m}(p) = \Omega_{m}(p)/p$ :

$\theta_{m}(+\infty) =_{p}li_{\rightarrow}m_{0}p\Theta_{m}(p) =_{p}li_{\rightarrow}m_{0}\Omega_{m}(p) =_{p}li_{\rightarrow}m_{0} \frac{a_{0} pC_{R0}(n)}{D(p)} = \frac{0}{b_{0}} = 0.$

Et donc $z(+\infty) = k_{cin}\theta_{m}(+\infty) = 0$.

$\forall n, \omega_{m}(+\infty) = 0$ et $\theta_{m}(+\infty) = 0 =\Rightarrow$ aucune influence sur la vitesse ni sur la position

Origine du résultat. C'est le double zéro en $p = 0$ de $G(p)$ qui fait la différence avec la question
25, où $G_{s}$ n'en possédait qu'un seul. L'un de ces zéros vient de la boucle de stabilisation, l'autre de
l'action intégrale du correcteur PI : c'est elle qui rejette complètement la perturbation constante. La
classe de la FTBO ayant été portée à $1$ par le correcteur, l'écart statique vis-à-vis d'une perturbation
en échelon est nul, en vitesse comme en position. $\square$

Commentaire du correcteur. La comparaison explicite avec la question 25 est la clé de la
réponse : c'est le même système physique, la même perturbation, et pourtant la conclusion s'inverse
— parce qu'on a ajouté un intégrateur. Une copie qui traite Q28 sans faire ce lien répond juste
mais passe à côté du sens de la question. Deux précautions de rédaction : vérifier l'applicabilité du
théorème de la valeur finale (stabilité de la boucle fermée, $b_{0} /= 0$), et traiter les deux grandeurs
demandées — l'énoncé dit « la vitesse et la position », et c'est précisément la position qui posait
problème en Q25.

**Question 29**

Stratégie. Reprendre le Tableau 5 ligne par ligne et confronter chaque critère à ce qui a été établi
: marges (Q27), dépassement (nature des pôles de la FTBF), précision (gain statique lu sur la
figure 9), insensibilité (Q28).
Rédaction. Avec $T_{i} = 1,24$ s et $K_{i} = 2,47$, la fonction de transfert en boucle fermée s'écrit

$FTBF(p) = \frac{FTBO(p)}{1 + FTBO(p)} = \frac{K_{i}}{0,1116p^{2} + 1,24p + K_{i}} = \frac{1}{1 + p + p^{2}}.$
$\frac{1,24}{K_{i}} \frac{0,1116}{K_{i}}$

$\sqrt{K_{i}/0,1116} -_{1}$
C'est un second ordre de gain statique $1$, de pulsation propre $\omega_{0} = = 4,70$ rad $\cdot$ s et
d'amortissement
$\xi = \surd_{\frac{1,24}{0,1116K_{i}}} = \frac{1}{2}\surd_{\frac{,24}{0,276}} = 1,18.$
$2$

Performance Critère Niveau exigé Résultat
Stabilité $D\%_{k} = 0 \forall k \xi = 1,18 \geqslant 1$ : satisfait
Stabilité $M_{\varphi} = 80^{\circ} 80^{\circ}$ par construction (Q27) : satisfait
Stabilité $M_{G} \geqslant 50$ dB infinie (Q27) : satisfait
Précision $\mu_{v}$ (échelon de consigne) $= 0$ gain statique $0$ dB : satisfait
Précision perturbation en échelon insensible Q28 : satisfait

Justifications.
• Dépassements. $\xi = 1,18 \geqslant 1$ : les pôles de la FTBF sont réels, $p = -2,60$ et $-8,51$ rad $\cdot s^{-1}$, et
la réponse indicielle d'un second ordre apériodique est monotone croissante. Aucun dépassement,
quel que soit son rang : $D\%_{k} = 0 \forall k$. La figure 9 corrobore : la courbe de gain est m $\surd$ o tone
$\frac{no}{2}$
décroissante, sans aucune surtension (pas de pic de résonance), ce qui exclut déjà $\xi < 1/$ .
• Précision en consigne. La figure 9 montre un gain de $0$ dB en basse fréquence, c'est-à-dire
$FTBF(0) = 1$ : pour une consigne en échelon $\omega_{mc}$, $\omega_{m}(+\infty) = \omega_{mc}$ et l'écart en régime permanent
est nul, $\mu_{v} = 0$. C'est l'effet de l'intégrateur du correcteur PI, qui porte la classe de la FTBO à $1$.
• Bande passante. On lit sur la figure 9 une bande passante à $-3$ dB de l'ordre de $2,4$ rad $\cdot s^{-1}$,
cohérente avec le calcul : la boucle est assez rapide devant les rampes de la loi de vitesse (dont la
durée caractéristique est $t_{1} = 40$ s), ce qui laisse présager un bon suivi de consigne — vérifié à la
question 30.
L'intégralité des performances du Tableau 5 est satisfaite
$\square$

**Commentaire du correcteur.** Une nuance de ri $\surd$ g eur mérite d'être écrite : l'absence de pic
$\frac{u}{2}$
de résonance sur la figure 9 prouve seulement $\xi \geqslant 1/ \simeq 0,707$, ce qui n'exclut pas un premier
dépassement de quelques pour cent. Pour conclure $D\%_{k} = 0$ il faut l'amortissement, obtenu par
le calcul de la FTBF ( $\xi = 1,18$) ou, de façon équivalente, en constatant que les pôles sont réels.
S'appuyer sur la seule lecture graphique laisserait un trou dans la démonstration. Deuxième exigence
: le mot « intégralité » de l'énoncé impose de balayer les cinq lignes du Tableau 5, y compris
l'insensibilité à la perturbation, qui n'est pas lisible sur la figure 9 et renvoie à la question 28.

**Question 30**

**Stratégie.** Confronter les figures 10 et 11 aux deux critères du Tableau 2 qui relèvent de cette section
— accélération maximale (confort) et vitesse maximale (sécurité) — et vérifier que la conclusion vaut
pour les deux chargements tracés.
**Rédaction.** Confort (figure 10). L'accélération simulée forme deux paliers, à $+1,25\times10^{-2}$ m $\cdot s^{-2}$
entre $t \simeq 0$ et $40$ s puis à $-1,25\times10^{-2}$ m $\cdot s^{-2}$ entre $260$ s et $300$ s, sans aucun dépassement au-dessus
de ces paliers. La valeur maximale relevée est donc
$\vert a\vert_{max} \simeq 1,25 \times 10^{-2}$ m $\cdot s^{-2} \leqslant a_{max} = 1,5 \times 10^{-2}$ m $\cdot s^{-2},$

avec une marge de $17 \%$. Les courbes $n = 0$ et $n = 200$ sont pratiquement confondues ; seul subsiste
un bref transitoire au démarrage (l'accélération met environ $3$ s à rejoindre son palier), d'amplitude
inférieure à $10^{-3}$ m $\cdot s^{-2}$ et sans dépassement. Le critère de confort est **satisfait quel que soit** $n$.
Sécurité (figure 11). La vitesse simulée suit le profil souhaité $v_{s}(t)$, atteint le palier $0,5$ m $\cdot s^{-1}$ et
n'y présente aucun dépassement :
$\vert v\vert_{max} \simeq 0,50$ m $\cdot s^{-1} \leqslant v_{max} = 0,6$ m $\cdot s^{-1},$

soit $17 \%$ de marge également. Là encore les tracés $n = 0$ et $n = 200$ se superposent au trait près.
Le critère de sécurité est **satisfait quel que soit** $n$.
Indépendance vis-à-vis de $n$. Elle a deux causes, toutes deux établies plus haut : la variation
d'inertie due aux passagers est de $2,3 \%$ seulement (question 14), et le correcteur PI rejette
intégralement la perturbation de couple qu'ils introduisent (question 28).

Exigences de sécurité et de confort du Tableau 2 : satisfaites $\forall n \in [0,200]$

Réserve. Les critères d'accessibilité et de panorama ( $\Delta z \leqslant 5$ mm) sont explicitement hors du
champ de cette section, et les figures 10 et 11 ne permettent pas de conclure à leur sujet : on observe
en effet sur la figure 11 un léger retard de la vitesse simulée sur la consigne pendant les rampes,
retard dont l'intégrale constitue une erreur de position résiduelle. Le suivi précis de la position,
annoncé dès la partie A-I, reste donc nécessaire. $\square$

**Commentaire du correcteur.** « Conclure » suppose ici de relever des valeurs sur les figures,
pas de commenter des allures : les deux nombres $0,0125$ et $0,50$, comparés aux deux niveaux du
Tableau 2, sont la réponse. La mention « quel que soit le nombre de passagers » est une consigne
explicite : il faut dire que les deux jeux de courbes sont confondus et expliquer pourquoi. Enfin,
la réserve sur les $5$ mm est ce qui distingue une lecture attentive de l'énoncé (« hors critères
d'accessibilité de la nacelle et de panorama ») d'une conclusion trop générale affirmant que tout
le Tableau 2 est validé.
## Partie E — Consommation d'énergie et évolution structurelle

**Question 31**

**Stratégie.** Lire la valeur finale sur la figure 12, l'interpréter par un bilan énergétique sur le cycle
complet, puis identifier les hypothèses qui rendent le modèle conservatif.

**Rédaction.** Lecture. Pour $n = 200$, la courbe $E_{m}(t)$ croît jusqu'à $4,6 \times 10^{7}$ J à $t = t_{3} = 300$ s,
reste constante pendant le palier panorama, puis décroît symétriquement pour revenir à

$E_{m}(t = 1200$ s$) \simeq 0$ J

Interprétation. $E_{m}(t) = \int_{0}^{t} p_{em} dt$ est le travail fourni par l'actionneur depuis le début du cycle.
À $t = 1200$ s, la nacelle et le contrepoids sont revenus à leur position initiale et sont immobiles :
l'énergie cinétique et l'énergie potentielle de pesanteur de $\Sigma$ ont retrouvé leurs valeurs de départ.
Or, dans le modèle construit, toutes les liaisons sont parfaites, tous les contacts sans glissement,
les câbles inextensibles et les actions aérodynamiques négligées : aucun mécanisme de dissipation
mécanique n'y figure. Le théorème de l'énergie cinétique appliqué sur le cycle complet impose alors
$E_{m}(t_{7}) = \Delta E_{c} +\Delta E_{p} = 0$. La valeur nulle lue sur la figure n'est donc pas une coïncidence : c'est la
signature d'un **modèle purement conservatif**, dans lequel toute l'énergie dépensée à la montée
est intégralement restituée à la descente.
Ce résultat n'est évidemment pas réaliste : aucune machine ne restitue $100 \%$ de l'énergie
mécanique qu'elle a fournie. Il faudrait remettre en cause au minimum les deux hypothèses suivantes.
1. **« Toutes les liaisons sont supposées parfaites »** : les paliers du tambour et des poulies, les
guidages de la nacelle dans les rainures du mât et surtout le réducteur de rapport $1/153$ dissipent
en réalité par frottement. Un réducteur de ce type a un rendement de l'ordre de $0,90$ à $0,95$ ; à
lui seul il transformerait quelques pour cent de $4,6 \times 10^{7}$ J en chaleur, soit plusieurs mégajoules
par cycle.
2. **« Les forces aérodynamiques agissant sur la nacelle et les perturbations liées au vent**
**sont négligées »** : la nacelle est un tore de plusieurs mètres de diamètre qui balaie $130$ m
d'altitude sur un site côtier et venté ; la traînée est résistante à la montée comme à la descente,
donc toujours dissipative.
On pourrait ajouter, à un ordre inférieur, l'hystérésis de flexion des câbles sur les poulies et leur
inextensibilité idéale, ainsi que les pertes fer et par hystérésis de l'actionneur, explicitement négligées
en tête de partie E. Avec ces enrichissements, on obtiendrait $E_{m}(1200) > 0$, l'écart mesurant
exactement le travail des actions dissipatives sur le cycle. $\square$

**Commentaire du correcteur.** L'énoncé demande de « commenter la valeur numérique » :
répondre « $E_{m}(1200) = 0$ » sans expliquer pourquoi ce zéro est structurel ne rapporte rien. Le
raisonnement attendu est le bilan sur le cycle fermé, qui relie la nullité de $E_{m}$ à l'absence de terme
dissipatif dans le modèle. Attention à ne pas invoquer les pertes Joule $E_{J}$ pour expliquer ce zéro :
elles existent bien dans le modèle (courbe du bas, $1,5\times10^{6}$ J sur le cycle), mais elles sont électriques
et n'apparaissent pas dans $E_{m}$ ; c'est précisément pour cela que $E_{e} = E_{m} + E_{J}$ est distinguée de
$E_{m}$. Enfin l'énoncé exige « au moins 2 » hypothèses : en donner une seule, même juste, coûte la
moitié de la question.

**Question 32**

**Stratégie.** Remonter la chaîne énergétique de la figure 13 en respectant deux subtilités : $E_{e} =$
$E_{m} + E_{J}$ avec $E_{J}$ toujours positive, et les deux rendements du préactionneur qui ne se définissent
pas dans le même sens.
**Rédaction.** Lectures sur la figure 12 ( $n = 200$, courbes bleues) :

$E_{m}(t_{3}) - E_{m}(t_{0}) = +4,6 \times 10^{7}$ J$, E_{m}(t_{7}) - E_{m}(t_{4}) = 0 - 4,6 \times 10^{7} = -4,6 \times 10^{7}$ J$,$

$E_{J}(t_{3}) - E_{J}(t_{0}) = 7,3 \times 10^{5}$ J$, E_{J}(t_{7}) - E_{J}(t_{4}) = (14,6 - 7,3) \times 10^{5} = 7,3 \times 10^{5}$ J$.$

(Le palier de $E_{J}$ entre $t_{3}$ et $t_{4}$ traduit l'immobilité de la nacelle, tenue par le frein mécanique : aucun
courant, donc aucune perte Joule pendant le panorama.)

Cycle ascensionnel. L'actionneur est en mode moteur ( $p_{em} > 0$). L'énergie électrique qu'il
consomme est
$E_{e,a} = E_{m,a} + E_{J,a} = 4,60 \times 10^{7} + 0,073 \times 10^{7} = 4,67 \times 10^{7}$ J$.$

Le rendement du préactionneur dans ce sens est $\eta_{e\rightarrow m} = E_{e}/E_{pa} = 0,93$, d'où

$E_{pa,a} = \frac{E_{e,a}}{\eta_{e\rightarrow m}} = \frac{4,67 \times 10^{7}}{0,93} = 5,03 \times 10^{7}$ J

Cycle descensionnel. L'actionneur est en mode générateur ( $p_{em} < 0$). Les pertes Joule restent
dissipées, donc comptées positivement, tandis que $E_{m}$ est négative :

$E_{e,d} = E_{m,d} + E_{J,d} = -4,60 \times 10^{7} + 0,073 \times 10^{7} = -4,53 \times 10^{7}$ J $< 0.$

Le rendement dans ce sens est $\eta_{m\rightarrow e} = E_{pa}/E_{e} = 0,6$, d'où

$E_{pa,d} = \eta_{m\rightarrow e} E_{e,d} = 0,6 \times (-4,53 \times 10^{7}) = -2,72 \times 10^{7}$ J

La valeur est bien négative : l'énergie est renvoyée au réseau.
Confrontation à l'exigence Id 3. Le commanditaire exige que la récupération à la descente dépasse
la moitié de l'énergie consommée à la montée :

$\frac{\vert E_{pa,d}\vert}{E_{pa,a}} = \frac{2,72 \times 10^{7}}{5,03 \times 10^{7}} = 0,541.$

$\vert E_{pa,d}\vert = 0,54 E_{pa,a} > 0,50 E_{pa,a} =\Rightarrow$ exigence Id 3 satisfaite

La marge est cependant faible ( $54 \%$ contre $50 \%$ exigés), et le modèle est optimiste puisqu'il ignore
t $E$ oute,s ldeosndcissfiepraatieionntsbmaéiscsaenriqcueesrarpecpeonrsté.esLeen Qfa3c1te:ucrellliems-ictai ndtimeisntuelerarieenntde $\vert Em_{p}e_{a}n_{,d}$ t $\vert$ edtisasuygmméetnritqeuraeiednut
$pa,a$
prércéuapctéiroén,nteruèsr p:rolechperoddesui $5$ t $4\eta\%_{e\rightarrow}o_{m}$ b $\eta$ t $e_{m}n_{\rightarrow}$ u $s_{e}$. $= 0,93 \times 0,6 = 0,56$ fixe à lui seul le plafond du rappor $\square$ t

$Ee = 4,67 \cdot 10^{7} E = 4,60 \cdot 10^{7}$
réseau préaction. $m$
**Montée** $5,03 \cdot 107$ J $\eta = 0,93$ actionneur $E_{J} = 0_{,073 \cdot 10^{7}}$

$Ee = -4,53 \cdot 10^{7} E = -4,60 \cdot 10^{7}$
réseau préaction. $m$
**Descente** $-2,72 \cdot 107$ J $\eta = 0,60$ actionneur $E_{J} = 0_{,073 \cdot 10^{7}}$

Figure 7: Bilan énergétique du cycle pour $n = 200$. Le sens des flèches épaisses indique le sens de
transfert de l'énergie ; les flèches rouges, toujours sortantes, sont les pertes Joule, qui se retranchent
areundbeilmanendtas,n $0$ s$,9$ le $3$ s $\times$ de $0$ u$,6$ x $0$ s $=$ en $5$ s. $6$ L $\%$ e. rapport $\vert E_{pa,d}\vert/E_{pa,a} = 54 \%$ est majoré par le produit des deux

**Commentaire du correcteur.** Deux pièges de signe font toute la difficulté de cette question.
D'abord $E_{J}$ : elle est dissipée dans les deux sens, donc s'ajoute algébriquement à $E_{m}$ ; à la descente
cela réduit l'énergie récupérée, et écrire $E_{e,d} = -(E_{m,d} + E_{J,d})$ ou $E_{e,d} = E_{m,d} - E_{J,d}$ conduit à
une erreur de plusieurs pour cent sur la conclusion finale. Ensuite les rendements : ils sont définis
en sens inverses l'un de l'autre ( $E_{e}/E_{pa}$ à la montée, $E_{pa}/E_{e}$ à la descente) — diviser au lieu de
multiplier donne $-7,5 \times 10^{7}$ J, énergie récupérée supérieure à l'énergie consommée, ce qui devrait
alerter. Enfin la conclusion doit être formulée en termes du cahier des charges : le critère porte sur
la moitié, il faut donc comparer un rapport à $0,5$, pas commenter des valeurs absolues.

**Question 33**

**Stratégie.** Question ouverte : il faut poser un modèle simple, annoncer ses hypothèses, calculer
les deux bilans (structure actuelle, structure proposée) et conclure sur la pertinence. Le seul effet
de l'évolution est de remplacer $4$ m de montée chargée par $4$ m de montée à vide ; tout le reste est
inchangé.

**Rédaction.** Hypothèses simplificatrices adoptées.
(H1) Chaque trajet commence et se termine à l'arrêt : la variation d'énergie cinétique est nulle,
l'énergie mécanique fournie se réduit à la variation d'énergie potentielle de pesanteur de
l'ensemble $\{$ nacelle chargée $+$ contrepoids $\}$.
(H2) Le poids des câbles est réintroduit dans le modèle de la partie C-III, mais son effet est
conservatif sur un trajet aller-retour complet ; comme les deux structures comparées
parcourent les mêmes altitudes extrêmes, on le néglige dans la différence et on prend
$E_{m} = (M - M_{cp})g \Delta z$, où $M$ est la masse de la nacelle chargée ou vide.
(H3) LdeeusxpsetrrtuesctJuoruesledseolnatmnéêgmliegéfaesço:n.la figure 12 montre $E_{J}/\vert E_{m}\vert \simeq 1,6 \%$, et elles affectent les

(H4) Lenesmreonddeegméennétrsatdeuurp.réactionneur sont inchangés : $\eta_{e\rightarrow m} = 0,93$ en mode moteur, $\eta_{m\rightarrow e} = 0,60$

(H5) Masse de la nacelle vide : $M_{N} = M_{Np} - m_{p,max} = 110000 - 16000 = 94000$ kg.
On pose $\Delta M_{ch} = M_{Np} - M_{cp} = 38000$ kg (nacelle chargée) et $\Delta M_{v} = M_{N} - M_{cp} = 22000$ kg
(nacelle vide) ; toutes deux sont positives, donc une montée est toujours en mode moteur et une
descente toujours en mode générateur.
Structure actuelle (montée chargée $130$ m, descente chargée $130$ m) :

$E_{pa,a} = \frac{\Delta M_{ch} g \times 130}{0,93} = \frac{38000 \times 9,81 \times 130}{0,93} = 5,211 \times 10^{7}$ J$,$

$E_{pa,d} = 0,6 \times \bigl( - \Delta M_{ch} g \times 130\bigr) = -2,908 \times 10^{7}$ J$,$

$E_{pa}^{act} = 5,211 \times 10^{7} - 2,908 \times 10^{7} = 2,303 \times 10^{7}$ J par cycle

Structure proposée (montée chargée $126$ m, descente chargée $130$ m, remontée à vide $4$ m) :

$E_{pa,1} = \frac{38000 \times 9,81 \times 126}{0,93} = 5,051 \times 10^{7}$ J$,$

$E_{pa,2} = 0,6 \times \bigl( - 38000 \times 9,81 \times 130\bigr) = -2,908 \times 10^{7}$ J$,$
$E_{pa,3} = \frac{22000 \times 9,81 \times 4}{0,93} = 0,0928 \times 10^{7}$ J$,$

$E_{pa}^{prop} = 5,051 \times 10^{7} - 2,908 \times 10^{7} + 0,093 \times 10^{7} = 2,236 \times 10^{7}$ J par cycle

Gain. $a_{ct} p_{rop}$
gain $= \frac{E_{pa} - Epa}{E^{act}} = \frac{2,303 - 2,236}{2,303} = \frac{6,75 \times 10^{5}}{2,303 \times 10^{7}}$

$pa$
gain $\simeq 2,9 \%$ soit $6,8 \times 10^{5}$ J par cycle

On retrouve ce résultat directement : le gain est le coût de $4$ m de montée chargée moins le coût
de $4$ m de montée à vide, soit $4g(\Delta M_{ch} - \Delta M_{v})/0,93 = 4 \times 9,81 \times 16000/0,93 = 6,8 \times 10^{5}$ J —
autrement dit, on évite de lever les $16$ tonnes de passagers sur les $4$ premiers mètres.
Vérification de l'exigence Id 3. Dans la structure proposée, la consommation totale à la montée
vaut $5,051 + 0,093 = 5,144 \times 10^{7}$ J et la récupération $2,908 \times 10^{7}$ J, soit un rapport de $56,5 \%$ :
l'exigence n'est pas dégradée, elle est même légèrement améliorée puisque la descente reste sur $130$ m
alors que la montée chargée est raccourcie.

Conclusion. Le gain est réel mais modeste. Rapporté à l'exploitation ( $4000$ visiteurs par jour,
soit $20$ cycles de $200$ passagers), il représente $20\times6,8\times10^{5} = 1,4\times10^{7}$ J par jour, soit environ $3,8$ kWh
par jour et $1,4$ MWh par an, à comparer aux $47$ MWh consommés annuellement par le dispositif.
Il ne nécessite aucune modification de la machinerie — seulement un quai d'embarquement surélevé
de $4$ m — et ne dégrade aucune autre exigence. Il ne se justifie cependant pas par la seule économie
d'énergie : $2,9 \%$ est de l'ordre de grandeur des incertitudes du modèle (rendements supposés
constants, pertes mécaniques négligées). L'évolution est donc pertinente si le quai est construit pour
d'autres raisons — accessibilité, séparation des flux d'embarquement et de débarquement, gain de
temps de cycle — l'économie d'énergie venant alors en bénéfice secondaire. $\square$

$E_{pa}$ [ $10^{7}$ J] $+^{5,21} +5,05$
**5**

**4**

**3**
$b_{ilan} 2_{,30} -2,9 \% 2_{,24}$

**2** $\frac{)}{ed}_{i}$
**v**
**1** $\frac{à(}{90}_{,}$

$0+$
**0**

$-2,91 -2,91$
structure actuelle structure proposée

Figure 8: Comparaison des bilans réseau par cycle. Barres bleues : énergie prélevée en montée ;
barre verte : énergie restituée en descente (comptée négativement) ; barre grise : bilan net. Le
raccourcissement de $4$ m de la montée chargée, partiellement compensé par une remontée à vide,
fait passer le bilan de $2,30$ à $2,24 \times 10^{7}$ J.

**Commentaire du correcteur.** La consigne « les hypothèses simplificatrices doivent être
clairement précisées » est une part notable de la question : un calcul juste sans hypothèses annoncées
ne vaut pas un calcul approché correctement encadré. Le piège de raisonnement est de croire que
raccourcir la montée de $4$ m économise $4$ m d'énergie : il faut retrancher le coût de la remontée à
vide, sans quoi on annonce un gain de $6,9 \%$ au lieu de $2,9 \%$. Autre erreur fréquente : appliquer
le rendement $0,6$ à la remontée à vide — c'est une montée, donc un fonctionnement moteur, il faut
$0,93$ au dénominateur. Enfin, « conclure quant à la pertinence » appelle un jugement argumenté et
nuancé : donner le gain en pourcentage, le rapporter à l'exploitation réelle, et dire à quelle condition
l'investissement se justifie. Un « oui, c'est pertinent » sec ne répond pas à la question posée.

**Récapitulatif des conclusions par rapport au cahier des charges.**

Exigence Critère Verdict du modèle

Id 1 – accueillir $4000$ visiteurs/jour $20$ cycles de $20$ min : compatible
Id 2 – sécurité $v_{max} = 0,6$ m $\cdot s^{-1} 0,50$ m $\cdot s^{-1}$ : satisfait (Q30)
Id 2 – confort $a_{max} = 0,015$ m $\cdot s^{-2} 0,0125$ m $\cdot s^{-2}$ : satisfait (Q30)
Id 2 – accessibilité/panorama $\Delta z \leqslant 5$ mm hors du champ des figures 10–11 (Q30)
Id 3 – énergie récupération $> 50 \% 54 \%$ : satisfait (Q32)
