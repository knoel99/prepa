# Corrigé — Épreuve de Chimie

Concours G2E, session 2026 — filière BCPST

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire du correcteur » s'appuie uniquement sur le programme de la filière BCPST et sur les pièges
intrinsèques de la question, jamais sur une statistique ou une remarque de jury. Aucun programme
officiel n'a par ailleurs été injecté pour cette filière : le périmètre des outils employés est déduit du
sujet lui-même et du niveau attendu en BCPST.

**Thème et fil directeur.** Le sujet est bâti sur deux problèmes indépendants, d'inspiration très
différente mais de longueur comparable.
Le premier, Autour de l'aluminium (questions 1 à 21), est un problème de chimie générale qui
parcourt méthodiquement les quatre chapitres classiques de la filière autour d'un seul élément.
On part de l'atome (isotopie, configuration électronique, position dans la classification, schéma de
**Lewis** et géométrie de $AlCl_{3}$), on passe à la thermodynamique en solution avec le procédé **Bayer**
lu sur une superposition de diagrammes $E$–pH fer/aluminium (attribution des domaines, produit
de solubilité, constantes d'équilibre, fenêtre de pH de travail), puis à l'électrochimie avec la pile
aluminium/air (schéma, équation de fonctionnement, enthalpie libre standard, capacité électrique),
et l'on referme la boucle par un titrage pH-métrique des ions $Al^{3+}$ dont l'exploitation graphique
redonne les concentrations, la masse pesée et — c'est le vrai point d'orgue — la constante de
formation globale du complexe $[Al(OH)_{4}]^{-}$. Le fil conducteur est l'amphotérie de $Al(OH)_{3}$ : elle
explique le procédé **Bayer**, la fenêtre $4 < pH < 10$, la forme à deux paliers de la courbe de titrage.

Le second, Synthèse de la brévétoxine B (questions 22 à 33), est un problème de chimie organique en deux temps. On étudie d'abord la molécule de départ, le D-mannose : centres stéréogènes,
dénombrement des stéréoisomères, descripteurs **Cahn**- **Ingold**- **Prelog**, cyclisation acido-catalysée
en pyranose et stabilité relative des anomères. On suit ensuite, sur neuf étapes, la construction d'un
des trois synthons de la rétrosynthèse de **Nicolaou** : protection sélective d'un alcool primaire, acétonide d'un cis-diol, hydrolyse acide d'acétal, éthérification de Williamson, oxydation chromique,
addition d'un organomagnésien, déprotection au fluorure. C'est une leçon sur les groupes protecteurs
orthogonaux : la question 33 demande explicitement d'en tirer la morale.

**Carte stratégique.**
— Les deux problèmes sont rigoureusement indépendants : rien de la partie 1 ne sert dans la partie
2. Sur trois heures, un partage $\approx 1h40$ / $1h20$ est raisonnable, la partie 1 comptant 21 questions
contre 12.
— Dans la partie 1, les questions 1 à 4 sont du cours pur et se traitent en dix minutes : elles doivent
être acquises avant tout. Les sous-parties 1.2 (questions 5 à 10), 1.3 (questions 11 à 14) et 1.4
(questions 15 à 21) sont quasi indépendantes, à une exception près et elle est majeure : la valeur
de $K_{s,1}$ obtenue à la question 6 est réutilisée aux questions 9 et 21. Une erreur sur la question 6
se propage donc jusqu'à la fin du problème — c'est le verrou du sujet.
— Les questions 6, 8, 18 et 19 sont des lectures graphiques : les faire au crayon sur les figures 1 et 2,
en traçant explicitement les traits de construction, et annoncer les valeurs lues avant tout calcul.
C'est peu coûteux et cela sécurise la suite.
— La question 21 est de loin la plus difficile du problème 1 : elle exige de combiner une lec-

ture de pH sur le palier de redissolution, un bilan de matière avec dilution, et la relation
$\beta = [Al(OH)_{4}^{-}]/(K_{s,1} [HO^{-}])$. La traiter en dernier.
— Dans la partie 2, les questions 22, 23, 29, 32 et 33 sont rapides et rapportent beaucoup; les
questions 24, 27, 28 et 31 (quatre mécanismes) sont les plus coûteuses en temps de tracé. Réserver
une page de brouillon pour les flèches courbes.
— Les questions 25, 26, 30 et 32 se répondent en dessinant : ne jamais décrire une structure en
toutes lettres quand un schéma est demandé, le correcteur attend la formule.
## Partie 1 : Autour de l'aluminium

**Question 1**

**Stratégie.** Définition de cours, puis application numérique immédiate à partir de l'écriture $2_{13}^{7}Al$.

**Rédaction.** Deux nucléides sont dits isotopes lorsqu'ils correspondent au même élément chimique, c'est-à-dire lorsqu'ils possèdent le même numéro atomique $Z$ (même nombre de protons dans
le noyau), mais des nombres de masse $A$ différents, donc des nombres de neutrons $N = A - Z$
différents. L'isotopie est ainsi une propriété du noyau : deux isotopes d'un même élément ont le
même cortège électronique dans l'état neutre, donc des propriétés chimiques quasi identiques, mais
des propriétés nucléaires et des masses distinctes.
Pour l'isotope stable $2_{13}^{7}Al$ : $Z = 13$ et $A = 27$, donc

$N = A - Z = 27 - 13 = 14.$

noyau de $2_{13}^{7}Al : 13$ protons et $14$ neutrons

(l'atome neutre porte en outre $13$ électrons). $\square$

**Commentaire du correcteur.** Trois confusions sont classiques et coûtent cher ici. Isotopes
(même $Z$, $A$ différents) $/=$ isomères (même formule brute, enchaînement différent) $/=$ ions (même
noyau, nombre d'électrons différent). Deuxième piège : écrire « même nombre de nucléons » au lieu
de « même nombre de protons ». Troisième : oublier que la question demande la composition du
noyau — y ajouter les électrons est une imprécision, les mentionner à part comme ci-dessus est en
revanche apprécié.

**Question 2**

**Stratégie.** Remplir les sous-couches par ordre croissant d'énergie (règle de **Klechkowski**), en
respectant le principe d'exclusion de **Pauli** et la règle de **Hund**, puis lire la période sur $n_{max}$ et la
colonne sur la nature et le remplissage de la sous-couche de valence.
**Rédaction.** L'atome d'aluminium possède $Z = 13$ électrons. L'ordre de remplissage
$1s,2s,2p,3s,3p,...$ donne

$Al (Z = 13) : 1s^{2} 2s^{2} 2p^{6} 3s^{2} 3p^{1} = [Ne]3s^{2} 3p^{1}$

Le décompte vérifie $2 + 2 + 6 + 2 + 1 = 13$ électrons.
Cœur et valence. Les électrons de valence sont ceux de la couche de nombre quantique principal
le plus élevé, ici $n = 3$ : ce sont les $3$ électrons $3s^{2} 3p^{1}$. Les $10$ autres, $1s^{2} 2s^{2} 2p^{6}$, constituent le cœur
(configuration du néon, gaz noble).
Position dans la classification. La période est donnée par $n_{max} = 3$ : l'aluminium appartient à
la troisième période. La sous-couche en cours de remplissage est $3p$ : l'élément appartient au bloc
$p$. Dans la numérotation moderne à $18$ colonnes, le bloc $s$ occupe les colonnes $1$ et $2$, le bloc $d$ les

colonnes $3$ à $12$, et le bloc $p$ les colonnes $13$ à $18$; le premier électron $p$ correspond donc à la colonne
$13$ :
période $3,$ colonne $13$ (bloc $p$)
$\square$

**Commentaire du correcteur.** Le mot « en justifiant » porte sur la colonne, pas sur la période : il faut expliciter le comptage $2 + 10 + 1 = 13$ (ou dire « colonne du bore »). L'erreur la
plus fréquente est de répondre « colonne 3 » en confondant la numérotation ancienne (IIIA) et la
moderne; l'annoncer sous la forme « colonne 13, ancienne notation IIIA » lève toute ambiguïté.
Autre maladresse : justifier la période par « il y a trois couches occupées » — c'est vrai ici, mais
faux dès qu'un ion est concerné; la formulation correcte est $n_{max}$ de la configuration de valence.

**Question 3**

**Stratégie.** Comparer la configuration de l'ion obtenu par perte de $3$ électrons à celle du gaz
noble le plus proche, et argumenter par le coût énergétique d'une quatrième ionisation.
**Rédaction.** En perdant ses trois électrons de valence $3s^{2} 3p^{1}$, l'atome d'aluminium conduit à

$Al -\rightarrow Al^{3+} + 3e^{-}, Al^{3+} : 1s^{2} 2s^{2} 2p^{6} = [Ne].$

L'ion $Al^{3+}$ possède donc la configuration électronique du néon : toutes ses sous-couches sont saturées,
la couche externe est complète à huit électrons. C'est la traduction de la règle de l'octet, qui rend
cette structure particulièrement stable.
Deux arguments complémentaires achèvent la justification.
— L'aluminium est un métal de faible électronégativité : ses trois électrons de valence sont faiblement
liés (énergies de première, deuxième et troisième ionisation modérées), il les cède donc facilement
plutôt que d'en capter cinq.
— Une quatrième ionisation devrait arracher un électron $2p$, c'est-à-dire entamer le cœur de gaz
noble : l'énergie requise est plusieurs fois supérieure et n'est jamais compensée par l'énergie libérée
lors de la formation des liaisons chimiques. L'ion $Al^{4+}$ n'existe donc pas en chimie en solution.

$Al^{3+}$ est isoélectronique du néon : couche externe saturée, d'où sa stabilité

$\square$

**Commentaire du correcteur.** Une réponse qui se contente de « pour respecter la règle de
l'octet » est incomplète : elle n'explique pas pourquoi l'aluminium perd trois électrons plutôt qu'il
n'en gagne cinq (ce qui satisferait aussi l'octet). L'argument décisif est le caractère métallique / la
faible électronégativité. Le second argument, sur le saut d'énergie d'ionisation entre la troisième et
la quatrième, est celui qui distingue une très bonne copie.

**Question 4**

**Stratégie.** Compter les électrons de valence, les répartir en doublets liants et non liants, vérifier
le décompte, puis appliquer la méthode VSEPR au type $AX_{n}E_{p}$.
**Rédaction.** Décompte. L'aluminium apporte $3$ électrons de valence, chaque atome de chlore
( $Z = 17$, $[Ne]3s^{2}3p^{5}$) en apporte $7$ :

$n_{e} = 3 + 3 \times 7 = 24$ électrons de valence $= 12$ doublets.

Trois doublets servent aux trois liaisons simples $Al-Cl$; il reste $9$ doublets, soit exactement trois
doublets non liants par atome de chlore. Toutes les charges formelles sont nulles.

Cl Cl

$120^{\circ}$
Al **lacune** Al

Cl Cl Cl Cl

Schéma de **Lewis** de $AlCl_{3}$ Géométrie : $AX_{3}$, triangulaire plane

Géométrie. Autour de l'atome d'aluminium on compte $3$ doublets liants et aucun doublet non
liant : le type VSEPR est $AX_{3}E_{0}$. Les trois directions de liaison se repoussent au maximum dans
l'espace : elles sont coplanaires et font entre elles des angles de $120^{\circ}$.

Autour de Al : type $AX_{3}E_{0} \Rightarrow$ géométrie triangulaire plane, angles $\widehat{ClAlC}l = 120^{\circ}$

$\square$

**Commentaire du correcteur.** L'aluminium ne respecte pas la règle de l'octet dans $AlCl_{3}$ : il
n'est entouré que de $6$ électrons et conserve une orbitale $3p$ vacante. C'est une lacune électronique,
qu'il faut représenter (rectangle vide) — l'oubli est l'erreur la plus fréquente. Cette lacune fait de
$AlCl_{3}$ un acide de **Lewis** puissant, et c'est précisément elle qui explique l'information donnée par
l'énoncé juste après : à l'état solide, deux molécules s'associent en dimère $Al_{2}Cl_{6}$, deux atomes de
chlore pontants cédant chacun un doublet non liant à l'aluminium voisin (liaisons de coordination),
ce qui restaure l'octet et une géométrie tétraédrique autour de chaque aluminium. Ajouter cette
phrase, non demandée mais directement suggérée par l'énoncé, valorise la copie. Piège inverse : ne
pas inventer de double liaison $Al=Cl$ pour « compléter » l'octet, elle créerait des charges formelles
$(-)$ sur Al et $(+)$ sur Cl, très défavorables vu les électronégativités.

**Question 5**

**Stratégie.** Sur un diagramme $E$–pH, le nombre d'oxydation croît vers le haut et le caractère
basique (hydroxylé) croît vers la droite. On classe donc d'abord les espèces par n.o., puis, à n.o. fixé,
du cation acide (gauche) vers l'hydroxyde ou l'anion hydroxylé (droite). Enfin on qualifie chaque
domaine : prédominance pour une espèce dissoute, existence pour une espèce solide (ou gazeuse).
**Rédaction.** Élément fer. Les nombres d'oxydation sont $+III$ pour $Fe_{(aq)}^{3+}$ et $Fe(OH)_{3}(s)$, $+II$
pour $Fe_{(aq)}^{2+}$ et $Fe(OH)_{2}(s)$, et $0$ pour $Fe(s)$. On lit donc, de haut en bas, trois étages; à l'intérieur des
deux premiers, la frontière verticale sépare la forme acide (cation, à gauche) de la forme hydroxylée
(solide, à droite).
Élément aluminium. Deux nombres d'oxydation seulement : $+III$ ( $Al_{(aq)}^{3+}$, $Al(OH)_{3}(s)$,
$[Al(OH)_{4}]_{(aq)}^{-}$) et $0$ ( $Al(s)$). L'étage supérieur est donc coupé par deux verticales, à $pH = 4$ et
$pH = 10$ : le cation à gauche, le solide au centre, l'anion aluminate à droite (amphotérie de
l'hydroxyde). L'étage inférieur, unique, est celui du métal.

$1.5$
A $Fe^{3+}$
$1$
B $Fe(OH)3(s)$
$0.5$
C $Fe^{2+}$
$0$
D $Fe(OH)2(s)$
**V**
**/** $-0.5$
$E$
$-1 3_{+}$ E $Fe(s)$
1 $Al$ 2 $Al(OH)3(s)$
$-1.5$
3 $[Al(OH)4]^{-}$
$-2$
4 $Al(s)$
$-2.50 2 4 6 8 10 12 14$

**pH**

Domaine Espèce n.o. de l'élément Nature du domaine
**A** $Fe^{3}\left(_{aq)}^{+} +III$ prédominance
**B** $Fe OH)_{3}(s) +III$ existence
**C** $Fe^{2}\left(_{aq)}^{+} +II$ prédominance
**D** $Fe OH)_{2}(s) +II$ existence
**E** $Fe(s) 0$ existence
**1** $Al^{3}\left(_{aq)}^{+} +III$ prédominance
**2** $Al OH)_{3}(s) +III$ existence
**3** $[Al(OH)_{4}]_{(aq)}^{-} +III$ prédominance
**4** $Al(s) 0$ existence

$3+ 2+$
$\frac{A = Fe , B = Fe(OH)_{3}(s), C = Fe , D = Fe(OH)_{2}(s), E = Fe(s)}{3+ -}$

$1 = Al , 2 = Al(OH)_{3}(s), 3 = [Al(OH)_{4}] , 4 = Al(s)$
$\square$

**Commentaire du correcteur.** Le mot « en justifiant » interdit de se contenter du tableau : il
faut énoncer les deux règles de lecture (n.o. croissant vers le haut, degré d'hydroxylation croissant
vers la droite) et, pour le fer, remarquer que le domaine **D** est une bande étroite coincée entre les
frontières $Fe(OH)_{3}/Fe(OH)_{2}$ et $Fe(OH)_{2}/Fe$, ce qui explique la flèche de repérage sur la figure. Deux
pièges récurrents : (i) qualifier de « prédominance » le domaine d'un solide — un solide existe ou
n'existe pas, il ne prédomine pas; (ii) intervertir $Fe(OH)_{2}$ et $Fe$ parce que la bande D est étroite.
Enfin, l'aluminium n'a que deux degrés d'oxydation accessibles : toute attribution qui place $Al(s)$
ailleurs qu'en bas du diagramme est immédiatement fausse.

**Question 6**

**Stratégie.** Le produit de solubilité se lit sur la frontière entre le domaine du cation et celui du
solide : sur cette frontière la concentration de l'espèce dissoute vaut la concentration de tracé $C_{T}$,
et le solide est à la limite d'apparition.
**Rédaction.** L'équilibre de dissolution s'écrit

$Al(OH)_{3}(s) = Al_{(aq)}^{3+} + 3HO_{(aq)}^{-}, K_{s,1} = [Al^{3+}][HO^{-}]^{3} ($ concentrations en $mol \cdot L^{-1}).$

La frontière entre les domaines **1** ( $Al^{3+}$) et **2** ( $Al(OH)_{3}(s)$) est la verticale $pH = 4,0$ lue sur la figure
1. Sur cette frontière :

$[Al^{3+}] = C_{T} = 1,0 \cdot 10^{-2} mol \cdot L^{-1}, [HO^{-}] = \frac{K_{e}}{[H_{3}O^{+}]} = \frac{10^{-14}}{10^{-4}} = 10^{-10} mol \cdot L^{-1}.$

D'où
$K_{s,1} = (1,0 \cdot 10^{-2}) \times (10^{-10})^{3} = 1,0 \cdot 10^{-2} \times 10^{-30} = 1,0 \cdot 10^{-32}.$

$K_{s,1} = 1,0 \cdot 10^{-32}$ soit $pK_{s,1} = 32$

$\square$

**Commentaire du correcteur.** Question courte mais stratégique : $K_{s,1}$ est réutilisé aux questions 9 et 21, une erreur ici se propage sur tout le problème. Trois pièges. (i) Oublier l'exposant $3$
sdouuer $[CH[HOO/^{-}3^{-}]$:$]$:s—luerlp'uernroredeuufrirotnldateipèsrluoelsusfébrpiélaqitruéaennetstteu,ndeeélfileensdipoàèncpenaedrit $1$ si $0$ sr $o^{-}$ d $u^{1}e^{2}$ tseaiduo'nulisneudsuodlesido $1$ el $0$ i, $d^{-}$ i $e^{3}$ l$.^{2}$ n.('i(yiiii)a)PUprateisnliddsereerp $\left[$ a $HAr^{3}lt^{3}Oa^{+}g^{+}]$ e$]=$ àau $C$ p $a_{T}$ lir$/$ etu $2$ s

$T$
égales, toute la matière dissoute est encore sous forme de cation, d'où $[Al^{3+}] = C_{T}$. La convention
de tracé est rappelée sous la figure, il faut la citer.

**Question 7**

**Stratégie.** Écrire la dissolution du solide amphotère par l'ion hydroxyde en anion aluminate,
puis vérifier la conservation des éléments et de la charge. La constante s'obtient par combinaison de
$K_{s,1}$ et de $\beta$.
**Rédaction.** L'hydroxyde de sodium apporte les ions $HO^{-}$. La transformation est

$Al(OH)_{3}(s) + HO_{(aq)}^{-} = [Al(OH)_{4}]_{(aq)}^{-}$

Vérification : $1$ Al de chaque côté; oxygène $3 + 1 = 4$; hydrogène $3 + 1 = 4$; charge $-1$ de chaque
c $N$ ô $at_{+}$ é. $+$ (E $[A$ n $l$ t $($ e $O$ rm $H)$ es$]_{-}$ de, lr'éioanctisfosdriéuemlleémtaenntt sinpetrcotadtueiutsr,.)on peut aussi écrire $Al(OH)_{3}(s) + Na^{+} + HO^{-} \rightarrow$

$4$
Constante associée. En combinant $Al(OH)_{3}(s) = Al^{3+} + 3HO^{-}$ ( $K_{s,1}$) et $Al^{3+} + 4HO^{-} =$
$[Al(OH)_{4}]^{-}$ ( $\beta$) :

$\circ - -32 34 2$
$K = \frac{[[Al(OH)_{4}] ]}{[HO^{-}]} = K_{s,1} \times \beta = 10 \times 10 = 10 = 100.$

$\square$

**Commentaire du correcteur.** L'énoncé donne $log \beta = 34$ dans les données générales : c'est
un signal fort, cette valeur va servir. Calculer $K^{\circ} = 100$ ici, même si la question ne le demande
pas explicitement, prépare les questions 8, 9 et 21 et ne coûte que deux lignes. Piège de rédaction :
écrire l'aluminate $AlO_{2}^{-}$ (notation ancienne) alors que l'énoncé impose $[Al(OH)_{4}]^{-}$ — la consigne «
respecter les notations de l'énoncé » figure en tête de sujet et son non-respect est sanctionné. Piège
de fond : oublier que $Al(OH)_{3}(s)$ est un solide, donc d'activité $1$, et le faire figurer au dénominateur
du quotient réactionnel.

**Question 8**

**Stratégie.** Repérer sur la figure 1 la frontière entre le domaine de l'aluminate ( **3**) et celui de
l'hydroxyde ( **2**) : c'est le pH auquel le précipité apparaît quand on abaisse le pH. Puis lire l'autre
frontière pour délimiter la fenêtre de travail.

**Rédaction.** Le filtrat contient les ions $[Al(OH)_{4}]^{-}$ à la concentration $C_{T} = 1,0 \cdot 10^{-2} mol \cdot L^{-1}$
dans un milieu très basique. L'ajout d'acide chlorhydrique fait diminuer le pH : on se déplace
horizontalement, de la droite vers la gauche, sur la figure 1. On quitte le domaine **3** pour entrer dans
le domaine **2** en franchissant la verticale

$pH_{prc} = 10$

C'est donc à $pH = 10$ qu'apparaît le précipité blanc d'hydroxyde d'aluminium.
Nécessité de contrôler le pH. Le domaine d'existence de $Al(OH)_{3}(s)$ est borné des deux côtés : il
s'étend de $pH = 4$ à $pH = 10$. Si l'ajout d'acide est poursuivi au-delà et que le pH descend sous $4$,
on entre dans le domaine **1** : le précipité se redissout sous forme d'ions $Al_{(aq)}^{3+}$ et l'aluminium repart
intégralement en solution — le rendement en alumine s'effondre. Il faut donc maintenir

$4 < pH < 10$

ce qui impose l'ajout de « quelques gouttes » d'acide sous contrôle pH-métrique, comme le précise
le document 2. $\square$

**Commentaire du correcteur.** La question est double et la seconde moitié vaut plus que
la première. Une copie qui se contente de « il faut contrôler le pH pour ne pas être trop acide »
n'obtient rien : il faut nommer le phénomène (redissolution du précipité par excès d'acide), l'attribuer
à l'amphotérie de $Al(OH)_{3}$, et lire la borne inférieure $pH = 4$ sur la figure. Le mot « amphotère »
est ici le mot-clé attendu : $Al(OH)_{3}$ est à la fois attaqué par les acides forts (domaine **1**) et par les
bases fortes (domaine **3**), ce qui n'est pas le cas de $Fe(OH)_{3}$ — et c'est précisément ce contraste que
la question 10 exploitera.

**Question 9**

**Stratégie.** Écrire la réaction effectivement provoquée par l'acide chlorhydrique, puis la construire
comme combinaison linéaire de réactions de constantes connues ( $\beta$, $K_{s,1}$, $K_{e}$).
**Rédaction.** L'acide chlorhydrique apporte des ions $H_{3}O^{+}$, qui détruisent les ions aluminate en
régénérant le précipité :

$[Al(OH)_{4}]_{(aq)}^{-} + H_{3}O_{(aq)}^{+} = Al(OH)_{3}(s) + 2H_{2}O(\ell).$

Décomposons :

$[Al(OH)_{4}]^{-} = Al(OH)_{3}(s) + HO^{-} K_{a}^{\prime} = \frac{1}{K_{s,1}\beta} = 10^{-2}$

$H O^{+} + HO^{-} = 2H O K^{\prime} = \frac{1}{K_{e}} = 10^{14}$
$\frac{3 2 b}{[Al(OH) ]^{-} + H O^{+} = Al(OH) (s) + 2H O K^{\circ} = K^{\prime} K^{\prime}}$

$4 3 3 2 1 a b$

d'où
$K_{1}^{\circ} = \frac{1}{K_{s,1} \beta K_{e}} = \frac{1}{10^{-32} \times 10^{34} \times 10^{-14}} = 10^{-2+14} = 10^{12}.$

$K_{1}^{\circ} = 10^{12}$

Commentaire de la valeur. $K_{1}^{\circ} = 10^{12} \gg 10^{4}$ : la réaction est quantitative (totale). Chaque
goutte d'acide chlorhydrique versée est intégralement consommée et fait précipiter la quantité stœchiométrique d'hydroxyde d'aluminium. C'est exactement pour cela que l'opération est délicate : la
transformation étant totale et instantanée, un excès local d'acide fait chuter le pH sous $4$ et redissout
aussitôt le précipité formé. D'où la nécessité d'ajouter l'acide goutte à goutte, sous agitation et sous
contrôle pH-métrique. $\square$

**Commentaire du correcteur.** La méthode par combinaison de réactions doit être écrite, pas
seulement annoncée : le correcteur cherche les trois lignes du tableau ci-dessus. Piège classique :
oublier $K_{e}$ en écrivant la réaction avec $H^{+}$ au lieu de $H_{3}O^{+}$ et en négligeant les molécules d'eau —
le bilan reste juste mais l'ajustement des $H_{2}O$ est explicitement demandé par la consigne générale
du sujet. Second piège : « commenter » en se contentant de « c'est grand ». Le commentaire attendu
relie la valeur au protocole (goutte à goutte, contrôle du pH); c'est ce lien qui fait la différence entre
une réponse correcte et une réponse complète.

**Question 10**

**Stratégie.** Identifier l'opération unitaire qui réalise la séparation dans le document 2, puis nommer la grandeur physique qui la rend possible.
**Rédaction.** Le document 2 sépare le fer de l'aluminium par une filtration : après attaque de
la bauxite broyée par la soude concentrée, l'hydroxyde de fer (III) $Fe(OH)_{3}(s)$ « demeure insoluble
» et est retenu sur le papier filtre, tandis que l'aluminium est passé en solution sous forme d'ions
aluminate $[Al(OH)_{4}]^{-}$ et traverse le filtre.

La propriété physique exploitée est donc la très grande différence de solubilité des deux hydroxydes en milieu fortement basique, différence qui se traduit par une différence d'état physique
(solide retenu / soluté entraîné) :

la solubilité en milieu basique concentré :
$Al(OH)_{3}$ s'y dissout, $Fe(OH)_{3}$ non $\Rightarrow$ séparation par filtration

L'origine chimique de cet écart est l'amphotérie de $Al(OH)_{3}$ : il réagit avec $HO^{-}$ pour donner
l'aluminate ( $K^{\circ} = 100$, question 7), alors que $Fe(OH)_{3}$, non amphotère, ne possède aucun domaine
de dissolution basique — la figure 1 le montre : le domaine **B** s'étend jusqu'à $pH = 14$ sans être
interrompu par une verticale, contrairement au domaine **2**. $\square$

**Commentaire du correcteur.** La question demande une propriété physique : la réponse attendue est « la solubilité » (ou « la différence de solubilité, exploitée par filtration »), pas « l'amphotérie
», qui est une propriété chimique — mais la meilleure copie donne les deux, dans cet ordre, en montrant que la seconde explique la première. Une réponse du type « la densité » ou « la couleur rouge
de l'oxyde de fer » passe à côté. Le détail qui prouve la lecture attentive de la figure 1 : l'absence de
seconde verticale dans le domaine du fer(III).

**Question 11**

**Stratégie.** Placer les deux compartiments, l'électrolyte assurant la jonction, le circuit extérieur;
identifier les pôles à partir des potentiels standard, puis appliquer les définitions : anode $=$ siège de
l'oxydation, cathode $=$ siège de la réduction.
**Rédaction.** Les potentiels standard à $60 \circ C$ valent $E_{1}^{\circ} = -2,30 V$ pour $Al(OH)_{3}(s)/Al(s)$ et
$E_{2}^{\circ} = +0,39 V$ pour $O_{2}(g)/H_{2}O(\ell)$. L'électrode de plus haut potentiel est le pôle positif : c'est
l'électrode à dioxygène. L'aluminium constitue donc le pôle négatif, conformément à l'énoncé.

$e^{-} e^{-}$

charge $R$

$I$
Al(s) électrode poreuse
**pôle** $-$ à air ( $O2$)
**pôle** $+$

séparateur $O^{2}$

oxydation réduction
**ANODE CATHODE**

électrolyte : mélange $AlCl3$ + dérivé azoté chloré, $60 \circ C$

Anode et cathode en mode générateur. La pile débite : elle fonctionne en générateur. L'aluminium
**p** s' **ô** ox **le** yd **n** e **é** ( **g** $A$ **a** $l$ **t** $\rightarrow$ **if**. $A$ Le $l(I$ d $I$ i $I$ o$)$ x $+$ yg $3$ è $en^{-}$ e),seilrliébdèuriet làesl'éaluectrteroénlsecdtarondsele, qcuiricucaitpetextléersieéulerc:trco'ensst :l'c **a**' **n** es **o** t **d** l **e** a, **c** e **a** t **t** c **h**'e **o** s **d** t **e** le,

et c'est le **pôle positif**.

anode $=$ pôle$- = Al(s) ;$ cathode $=$ pôle $+ =$ électrode à $O_{2}$

$\square$

**Commentaire du correcteur.** Le seul vrai piège de la question est le couple anode/cathode.
« Anode $=$ pôle $+$ » est vrai pour un électrolyseur (récepteur), faux pour une pile (générateur) :
l'énoncé prend soin de préciser « en mode générateur », il attend donc qu'on tranche explicitement.
La règle sûre, indépendante du mode, est anode $=$ oxydation, cathode $=$ réduction ; on en déduit le
signe des pôles. Sur le schéma, trois éléments sont attendus et souvent oubliés : le sens de circulation
des électrons dans le circuit extérieur (du $-$ vers le $+$), le sens du courant $I$ (opposé), et l'arrivée
de dioxygène sur l'électrode poreuse — c'est ce qui fait d'une pile « à air » autre chose qu'une pile
ordinaire, sa cathode consommant un réactif atmosphérique et non un réactif stocké, d'où sa très
grande énergie massique.

**Question 12**

**Stratégie.** Écrire les deux demi-équations en milieu basique (donc avec $HO^{-}$ et $H_{2}O$, jamais
$H^{+}$), les équilibrer en électrons, puis sommer.

**Rédaction.** À l'anode (oxydation, couple $Al(OH)_{3}(s)/Al(s)$) :

$Al(s) + 3HO_{(aq)}^{-} = Al(OH)_{3}(s) + 3e^{-}.$

(vérification : $Al$ conservé; $O$ : $3 = 3$; $H$ : $3 = 3$; charge : $-3 = 0 + (-3)$.)

À la cathode (réduction, couple $O_{2}(g)/H_{2}O(\ell)$ en milieu basique) :

$O_{2}(g) + 2H_{2}O(\ell) + 4e^{-} = 4HO_{(aq)}^{-}.$

(vérification : $O$ : $2 + 2 = 4$; $H$ : $4 = 4$; charge : $-4 = -4$.)

On multiplie la première par $4$, la seconde par $3$ (soit $12$ électrons échangés) et on somme; les
$12HO^{-}$ produits à la cathode compensent exactement les $12HO^{-}$ consommés à l'anode :

$4Al(s) + 3O_{2}(g) + 6H_{2}O(\ell) = 4Al(OH)_{3}(s)$

(bilan : $Al$ : $4 = 4$; $O$ : $6 + 6 = 12$; $H$ : $12 = 12$; charge : $0 = 0$; $n = 12$ électrons échangés.) $\square$

**Commentaire du correcteur.** L'expression « en milieu basique » n'est pas décorative : elle
interdit de faire apparaître $H^{+}$ ou $H_{3}O^{+}$ dans les demi-équations. Le réflexe correct est d'équilibrer
dla'leooxrsysigmqèpunleeifialeevreccloeus $H$ p $H^{2}$ l $O$ e $Oi_{-}$ pmupdisoasnlé'shyelsedtrbo $A$ igla $l$ è $($ nn $O$ e $H$ gal$)$ o $v_{3}$ be$/$ ca $A$ l $H$, $l$ c $O$ (e $l^{-}$'iqo.unDi e $A$ lua $l$ i $x^{3}s^{+}$ seernru'eenuxerissétfqeruépaqatuiseonnatueesxpa:Hcétcedreimrelaa $A$ isp $l$ in $\rightarrow$ leo)n $A$; re $lé^{3}$ t $d^{+}$ uo $+$ uitbe $3$ l.i $e$ e $I^{-}$ rl

est très apprécié de préciser le nombre d'électrons échangés $n = 12$ : la question 13 en a besoin
immédiatement.

**Question 13**

**Stratégie.** Relier l'enthalpie libre standard de réaction à la force électromotrice standard par
$\Delta_{r}G^{\circ} = -nF\Delta E^{\circ}$, puis passer à la constante d'équilibre par $\Delta_{r}G^{\circ} = -RT lnK^{\circ}$. Attention à la
température : $60 \circ C$.

**Rédaction.** Force électromotrice standard. Elle vaut la différence des potentiels standard cathode
$-$ anode :
$\Delta E^{\circ} = E_{2}^{\circ} - E_{1}^{\circ} = 0,39 - (-2,30) = 2,69 V > 0,$

ce qui confirme le sens spontané de la réaction écrite à la question 12.
Enthalpie libre standard. Le travail électrique maximal récupérable à $T$ et $P$ constantes est égal
à la variation d'enthalpie libre; pour $n = 12$ moles d'électrons échangées par équation-bilan :

$\Delta_{r}G^{\circ} = -nF \Delta E^{\circ} = -12 \times 96500 \times 2,69$

$\Delta G^{\circ} = -3,115 \cdot 10^{6} J \cdot mol^{-1}$
$\frac{r}{\Delta G^{\circ} \simeq -3,12 \cdot 10^{3} kJ \cdot mol^{-1}}$

$r$

Constante d'équilibre. À $\theta = 60 \circ C$, $T = 60 + 273 = 333 K$ :

$\circ \circ \circ \circ 3$
$\Delta_{r}G = -RT lnK_{(C)} =\Rightarrow lnK_{(C)} = -\frac{\Delta_{r}G}{RT} = \frac{3,115 \cdot 10^{6}}{8,31 \times 333} = \frac{3,115 \cdot 10^{6}}{2,77 \cdot 10^{3}} = 1,13 \cdot 10 .$

En base $10$ : $log K_{(C)}^{\circ} = 1,13 \cdot 10^{3}/2,303 = 4,89 \cdot 10^{2}$, d'où

$K_{(C)}^{\circ} \simeq 10^{489}$

Commentaire de la valeur. $\Delta_{r}G^{\circ}$ est très fortement négatif et $K_{(C)}^{\circ}$ gigantesque : la réaction
de fonctionnement de la pile est totalement déplacée dans le sens direct. Autrement dit, tant qu'il
reste de l'aluminium métallique et du dioxygène, la pile débite; elle ne s'arrête pas par atteinte
d'un équilibre chimique mais par épuisement de l'aluminium (ou passivation de l'électrode). C'est
cohérent avec la f.é.m. élevée ( $2,69 V$) et avec l'intérêt industriel signalé par l'énoncé pour le stockage
d'énergie embarqué. $\square$

**Commentaire du correcteur.** « En détaillant le raisonnement » : il faut faire apparaître les
deux relations $\Delta_{r}G^{\circ} = -nF\Delta E^{\circ}$ et $\Delta_{r}G^{\circ} = -RT lnK^{\circ}$, et justifier $n = 12$ à partir de la question
12. Les trois erreurs qui reviennent : oublier le facteur $n$ (on trouve alors $-260 kJ \cdot mol^{-1}$); travailler
à $298 K$ alors que l'énoncé insiste deux fois sur $60 \circ C$ et fournit la conversion; confondre $ln$ et $log$
dans le passage à $K^{\circ}$ (facteur $2,303$). Enfin, une valeur aussi énorme que $10^{489}$ n'a pas de sens
« physique » en termes de concentrations à l'équilibre — le commentaire attendu est qualitatif :
réaction totale, la pile est limitée par la matière et non par la thermodynamique. Annoncer une
valeur numérique sans ce commentaire, ou pire s'inquiéter d'une erreur de calcul devant un exposant
à trois chiffres, est un contresens.

**Question 14**

**Stratégie.** Capacité électrique $=$ charge débitée $Q = I \Delta t$; puis $n(e^{-}) = Q/F$ et stœchiométrie
$Al \rightarrow Al(OH)_{3} + 3e^{-}$ pour remonter à la masse.

**Rédaction.** Capacité électrique.

$Q = I \Delta t = 6,0 \times 4,3 \cdot 10^{4} = 2,58 \cdot 10^{5} C.$

$5$
$\frac{Q = 2,6 \cdot 10 C \simeq 72 A \cdot h}{5}$

(la conversion utilise $1 A \cdot h = 3600 C$ : $2,58 \cdot 10 /3600 = 71,7$).

Masse d'aluminium. La quantité d'électrons ayant circulé vaut

$n(e^{-}) = \frac{Q}{F} = \frac{2,58 \cdot 10^{5}}{96500} = 2,67 mol.$

La demi-équation anodique $Al(s) + 3HO^{-} = Al(OH)_{3}(s) + 3e^{-}$ impose $n(Al) = n(e^{-})/3$ :

$n(Al) = \frac{2,67}{3} = 0,891 mol, m_{Al} = n(Al)M(Al) = 0,891 \times 27 = 24,1 g.$

$m_{Al} \simeq 24 g$

Cette masse est un minimum : en pratique on introduit un excès d'aluminium, car l'électrode se
passive et ne peut être consommée intégralement. $\square$

**Commentaire du correcteur.** Le facteur $3$ est le piège numéro un : il vient de la demiéquation, pas de l'équation-bilan globale (où l'on aurait $12e^{-}$ pour $4Al$, soit le même rapport $3$ —
les deux voies doivent donner le même résultat, c'est un bon contrôle). Piège numéro deux : la «
capacité électrique » d'une pile s'exprime en coulombs ou en ampères-heures, pas en farads; donner
les deux unités est le meilleur choix, l'ampère-heure étant l'unité du praticien. Piège numéro trois :
les chiffres significatifs — les données ont deux chiffres significatifs, il serait maladroit d'annoncer
$24,138 g$. Enfin, la remarque finale (excès nécessaire) montre le recul attendu d'un candidat qui a
compris le dispositif; elle n'est pas exigible.

**Question 15**

**Stratégie.** Décrire la préparation d'une solution de concentration connue par dissolution d'un
solide, en listant la verrerie dans l'ordre chronologique du protocole. Point délicat : le solvant n'est
pas de l'eau mais la solution d'acide chlorhydrique de concentration $C_{1}$.
**Rédaction.** L'étape $n^{\circ}$ 1 consiste à préparer $V_{0} = 100 mL$ de solution $S_{0}$ par dissolution d'une
masse $m_{0}$ de $AlCl_{3},6H_{2}O(s)$ dans une solution d'acide chlorhydrique de concentration $C_{1}$. La verrerie
et le matériel sont :
— une **balance de précision** (au milligramme), une **coupelle de pesée** et une **spatule** pour
prélever la masse $m_{0}$ ;
— une **fiole jaugée de** $100,0 mL$ munie de son bouchon : c'est elle, et elle seule, qui fixe le volume
$V_{0}$ avec la précision requise;
— un **entonnoir** à solide pour transvaser la poudre sans perte dans la fiole;
— un **bécher** contenant la solution d'acide chlorhydrique de concentration $C_{1}$, qui sert à la fois
de solvant de dissolution et de liquide de complément — on remplit la fiole aux deux tiers avec
cette solution, on agite jusqu'à dissolution totale, puis on ajuste au trait de jauge avec la même
solution d'acide, jamais avec de l'eau distillée;
— éventuellement une **pipette simple** (compte-gouttes) pour l'ajustement final au trait de jauge,
et un **agitateur** ou l'homogénéisation par retournements successifs de la fiole bouchée.

balance + coupelle + spatule, entonnoir,
fiole jaugée de $100,0 mL,$ bécher de HCl (solvant et complément)

Port de gants et de lunettes : $HCl$ à $3 mol \cdot L^{-1}$ est corrosif. $\square$

**Commentaire du correcteur.** Le piège est unique mais discriminant : le solvant est une
solution d'acide chlorhydrique. Compléter au trait de jauge avec de l'eau distillée diluerait l'acide et
fausserait $C_{1}$ — donc toute l'exploitation des questions 18 à 20. Les autres erreurs sont classiques :
proposer une éprouvette graduée (précision insuffisante pour une solution étalon), oublier la balance
(ce n'est pas de la verrerie, mais la question dit « la verrerie utilisée pour réaliser l'étape », donc le
matériel de pesée est attendu), ou décrire une dilution alors qu'il s'agit d'une dissolution. Mentionner
l'ordre des opérations (dissoudre avant d'ajuster) prouve qu'on a manipulé.

**Question 16**

**Stratégie.** Schéma de montage de titrage pH-métrique : burette, bécher agité, électrode combinée
reliée au pH-mètre. Tout doit être légendé, la verrerie jaugée précisée.
**Rédaction.** On prélève $V_{1} = 10,0 mL$ de $S_{0}$ à la pipette jaugée (avec propipette) que l'on
verse dans un bécher; on ajoute si nécessaire un peu d'eau distillée pour immerger correctement
l'électrode (cela ne modifie ni les quantités de matière ni les volumes équivalents). La solution
titrante d'hydroxyde de sodium à $C_{2} = 0,100 mol \cdot L^{-1}$ est placée dans une burette graduée de
$25 mL$, préalablement rincée avec cette solution.

burette graduée (25 m $L_{-})_{1}$
soude $C2 = 0,100 mol \cdot L$

pH = 3,72
pH-mètre

électrode combinée de pH :
électrode de verre (indicatrice)
+ électrode de référence Ag/AgCl

agitateur magnétique

bécher : $V1 = 10,0$ mL de $S0$
(prélevés à la pipette jaugée de 10 mL)

Le pH-mètre est étalonné avant la manipulation à l'aide d'au moins deux solutions tampon (par
exemple $pH = 4,00$ et $pH = 7,00$), à la température de travail. L'électrode est rincée à l'eau distillée
et essuyée délicatement entre chaque usage. On relève le pH après chaque ajout, en resserrant les
points au voisinage des sauts.

burette (soude) / bécher agité ( $V_{1}$ prélevé à la pipette jaugée)
/ électrode combinée reliée au pH-mètre étalonné

$\square$

**Commentaire du correcteur.** Un schéma de titrage pH-métrique se juge sur cinq légendes :
(1) le contenu de la burette avec sa concentration; (2) le contenu du bécher avec le volume prélevé
et l'instrument de prélèvement (pipette jaugée, pas éprouvette); (3) l'agitation magnétique — indispensable pour homogénéiser, d'autant qu'ici un précipité se forme; (4) l'électrode, en précisant
qu'elle est combinée (verre indicateur $+$ référence) et qu'elle doit tremper sans toucher le barreau
aimanté; (5) le pH-mètre et son étalonnage. Oublier l'agitateur est l'erreur la plus fréquente; oublier
de dire que l'électrode est une électrode de verre est la plus pénalisante, car la question demande
explicitement « les électrodes utilisées ».

**Question 17**

**Stratégie.** Interpréter la courbe de la figure 2 par ordre chronologique des espèces consommées,
de la plus forte acidité à la plus faible : l'acide fort en excès d'abord, puis l'acide « caché » qu'est
l'ion $Al^{3+}$ (précipitation), puis la redissolution amphotère du précipité. Les courbes de pourcentage
se lisent à la lumière de ce découpage.
**Rédaction.** La solution titrée contient deux espèces susceptibles de consommer $HO^{-}$ : les ions
$H_{3}O^{+}$ apportés en excès par l'acide chlorhydrique (concentration $C_{1}$) et les ions $Al^{3+}$ (concentration
$C_{0}$). Elles sont consommées successivement.

— **Portion** $a$ ( $0 < V < 2 mL$, pH de $1,7$ à $\simeq 3,7$) : les ions hydroxyde neutralisent l'acide fort en
excès. Le pH part de la valeur imposée par $C_{1}$ et croît lentement, comme dans tout titrage acide
fort / base forte avant l'équivalence.
— **Point** $b$ ( $V = V_{éq,1} = 2,0 mL$) : c'est la première équivalence. Tout l'acide fort a été consommé.
Le saut de pH y est très atténué (il n'atteint pas $pH = 7$) : dès que le pH approche $4$, l'ion
$Al^{3+}$ commence à précipiter et « bloque » la montée. Le point $b$ marque donc simultanément la
fin de la neutralisation de l'acide fort et l'apparition du précipité blanc $Al(OH)_{3}(s)$ — ce qui est
cohérent avec la figure 1, où la frontière $Al^{3+}/Al(OH)_{3}$ est à $pH = 4$.
— **Portion** $c$ ( $2 < V < 11 mL$, palier à $pH \simeq 3,8$– $4,4$ suivi du saut vertical en $V = 11 mL$) : c'est
pleasHppèercésectsitp $A$ aitm $la^{3}$ p $t^{+}$ ioonentnéd $A$ ea $l($ ul $O$'tho $H$ yud$)r_{3}$ r $($ od $s$ xe$)$ y $4$ cdoeeetxdin'saetleucnmrto,iîntl'iéuqqmuue,ilti $A$ rbè $lr^{3}$ s $e^{+}$ lhe $+$ nétté $3$ erm $H$ oge $O$ n $è^{-}$ nt.e $\rightarrow$ Lime $A$ tpro $l$ o $($ su $O$ eb $H[$ l $H$ e$)O^{3}$ s $($' $a^{-}s)$ c$].^{3}$ ceT $=$ natnu $K$ t $e_{s}q_{,}t_{1}$ ou$/$ ue $[A$ tle $la^{3}$ s $u^{+}$ d$]$ loe:unlxge

de la portion. Le saut brutal en $V = V_{éq,2} = 11 mL$ signale la disparition du dernier ion $Al^{3+}$.
— **Portion** $d$ ( $V > 11 mL$, pH de $\simeq 10$ à $12$) : c'est la redissolution du précipité par excès d'ions
hmsoyildliidreoeuxdysi'dsépec,alarmairîactni.tiAfepusr-todagetrileoàsn,sliadveesmolu'eadnmetpaehjtooutréetrdéieeevediseetnet $A$ nl $l$ i $($ em $O$ xpc $H$ èid$)s^{3}$ eet:vl $A$ eer $l$ sp $(O$ H $1H4$ r$)$ e $m^{3}$ p $($ r $Ls$ e$)$,n $+$ dquu $H$ ann $O$ e $d^{-}$ crl $\rightarrow$ eoisds $[$ ea $A$ rnn $l($ ci $O$ eer $H$ dge$)r^{4}$ ta$]i^{-}$ itnr.aLdgeee

« au-delà de l'équivalence ».

Attribution des courbes O2 et O3 . Ce sont des pourcentages d'espèces en solution :
— la courbe O2 vaut $100 \%$ en $V = 2 mL$ et décroît linéairement jusqu'à $0 \%$ e : elle
$\frac{n V = 11 mL}{O2 = Al^{3+}}$
suit exactement la consommation du cation pendant la portion $c$. C'est donc $(_{aq)}$ ;

— la courbe O3 part de $0 \%$ en $V = 11 mL$ et att $14 mL$ : elle suit la formation
$\frac{eint 100 \% vers V =}{O3 = [Al(OH) ]^{-}}$
du complexe pendant la portion $d$. C'est donc $4 (_{aq)}$ .

$\square$

**Commentaire du correcteur.** Trois exigences. (i) Décrire, c'est nommer la réaction et justifier
l'allure : dire « portion $c$ : précipitation » sans expliquer pourquoi le pH y est bloqué autour de $4$
ne vaut que la moitié des points; l'argument est l'équilibre hétérogène qui fixe $[HO^{-}]$ tant que le
solide coexiste avec le cation. (ii) Le point $b$ est un point, pas une portion : la réponse attendue est
double (fin de la neutralisation de l'acide fort et début de la précipitation), et l'on doit signaler que

le saut y est amorti, ce qui est contre-intuitif pour un titrage acide fort / base forte. (iii) L'énoncé
demande les espèces « en solution » : répondre $Al(OH)_{3}(s)$ pour l'une des deux courbes est exclu —
un solide n'a pas de pourcentage « en solution », et la courbe O2 décroît alors que le solide se forme.
Dernier détail apprécié : signaler les observations visuelles (apparition puis disparition du trouble
blanc), qui sont la traduction expérimentale des deux portions.

**Question 18**

**Stratégie.** Écrire les réactions support dans l'ordre où elles se produisent, vérifier que chacune
est quantitative, puis lire les deux volumes équivalents sur la figure 2.
**Rédaction.** Réactions support de titrage.
( $R_{1}$) $H_{3}O_{(aq)}^{+} + HO_{(aq)}^{-} = 2H_{2}O(\ell) K^{\circ} = 1/K_{e} = 10^{14}$

( $R_{2}$) $Al_{(aq)}^{3+} + 3HO_{(aq)}^{-} = Al(OH)_{3}(s) K^{\circ} = 1/K_{s,1} = 10^{32}$

( $R_{3}$) $Al(OH)_{3}(s) + HO_{(aq)}^{-} = [Al(OH)_{4}]_{(aq)}^{-} K^{\circ} = K_{s,1} \beta = 10^{2}$

Les trois constantes sont supérieures à $10^{4}$ : les trois réactions sont quantitatives et peuvent servir
de support à un titrage. Elles se déroulent successivement, par ordre décroissant de constante —
l'acide le plus fort ( $H_{3}O^{+}$) est titré en premier.

Volumes équivalents. Par lecture graphique sur la figure 2 (repérage des ruptures de pente de la
courbe O1 et des extrémités des courbes O2 et O3 ) :

$\frac{V_{éq,1} = 2,0 mL ; V_{éq,2} = 11,0 mL}{la redissolution (R ), se lit en V = 14,0}$

La troisième rupture, fin de $3 3 mL$ (point où la courbe O3
atteint $100 \%$); elle n'est pas nommée par l'énoncé mais sera utilisée à la question 21.
$V$ **éq**$,1 V$ **éq**$,2 V_{3}$

$14$ courbe 1 : pH
courbe 2 : proportion de $Al^{3+}$
$12$ courbe 3 : proportion de $[Al(OH)4]^{-}$

$10$ redissolution (R $3$)

**H** $8$
**p**
$6$
(R $1$)
$4$
précipitation (R $2$)
$2$

$00 2 4 6 8 10 12 14 16$

$V$ **(soude) / mL**

$\square$

**Commentaire du correcteur.** « En déduire les différentes réactions » : le pluriel impose d'en
écrire au moins deux, et la logique du sujet en appelle trois. Les points se perdent surtout sur
trois détails. (i) Le coefficient $3$ devant $HO^{-}$ dans ( $R_{2}$) : l'oublier fausse toute la question 19. (ii)
La justification du caractère quantitatif : citer $K^{\circ} > 10^{4}$ pour chaque réaction est peu coûteux et
attendu dans un titrage. (iii) L'ordre des réactions : il ne s'invente pas, il se lit sur la courbe et se
justifie par les constantes. Enfin, lire $V_{éq,2}$ sur la courbe O2 (là où elle atteint $0 \%$) plutôt qu'au milieu
du saut de pH est une lecture plus sûre : c'est le genre d'astuce que le sujet suggère en fournissant
les courbes de pourcentage.

**Question 19**

**Stratégie.** Bilan de matière à chaque équivalence. Attention : $V_{éq,2}$ correspond à la **fin** de la
deuxième réaction; la quantité d'hydroxyde consommée par la précipitation est $C_{2}(V_{éq,2} - V_{éq,1})$,
pas $C_{2}V_{éq,2}$.
**Rédaction. Concentration** $C_{1}$ **en ions hydronium.** À la première équivalence, tout l'acide fort
de la prise d'essai a été neutralisé :
$C_{1}V_{1} = C_{2}V_{éq,1} =\Rightarrow C_{1} = \frac{C_{2}V_{éq,1}}{V_{1}} = \frac{0,100 \times 2,0}{10,0} = 2,0 \cdot 10^{-2} mol \cdot L^{-1}.$

$C_{1} = 2,0 \cdot 10^{-2} mol \cdot L^{-1}$

**Concentration** $C_{0}$ **en ions aluminium.** Entre $V_{éq,1}$ et $V_{éq,2}$, l'hydroxyde ajouté sert uniquement à
la précipitation ( $R_{2}$), qui consomme $3$ ions $HO^{-}$ par ion $Al^{3+}$ :

$3C_{0}V_{1} = C_{2} (V_{éq,2} - V_{éq,1}) =\Rightarrow C_{0} = \frac{C_{2} (V_{éq,2} - V_{éq,1})}{3V_{1}} = \frac{0,100 \times (11,0 - 2,0)}{3 \times 10,0} = \frac{0,900}{30,0}.$

$C_{0} = 3,0 \cdot 10^{-2} mol \cdot L^{-1}$

**Contrôle de cohérence.** La redissolution ( $R_{3}$) consomme $1$ ion $HO^{-}$ par ion aluminium, soit
$n(Al) = C_{0}V_{1} = 3,0\cdot10^{-4} mol$, donc un volume $C_{0}V_{1}/C_{2} = 3,0 mL$ : elle doit s'achever en $11,0+3,0 =$
$14,0 mL$. C'est exactement l'abscisse à laquelle la courbe O3 atteint $100 \%$. Les lectures graphiques
sont donc cohérentes entre elles. $\square$

**Commentaire du correcteur.** Deux erreurs coûteuses. La première : écrire $3C_{0}V_{1} = C_{2}V_{éq,2}$ en
oubliant de retrancher $V_{éq,1}$ — on trouve alors $C_{0} = 3,7\cdot10^{-2}$, une valeur fausse mais plausible, donc
difficile à repérer. La seconde : oublier le coefficient stœchiométrique $3$, ce qui triple $C_{0}$. Le contrôle
de cohérence proposé ci-dessus (prédire $V_{3} = 14,0 mL$ et le vérifier sur la figure) est le meilleur gardefou : il coûte trois lignes et sécurise les questions 20 et 21. Notons enfin que $AlCl_{3},6H_{2}O$ dissous dans
l'eau libère aussi des protons par hydrolyse du cation; l'énoncé s'en affranchit en imposant un excès
d'acide fort de concentration $C_{1}$ connue, ce qui rend le premier saut interprétable — le remarquer
est un plus.

**Question 20**

**Stratégie.** Passer de la concentration $C_{0}$ (dans $S_{0}$) à la quantité de matière dans $V_{0} = 100 mL$,
puis à la masse via la masse molaire du solide **hydraté**.
**Rédaction.** Chaque mole de $AlCl_{3},6H_{2}O$ dissoute libère une mole d'ions $Al^{3+}$. La quantité
introduite est donc
$n_{0} = C_{0} V_{0} = 3,0 \cdot 10^{-2} \times 0,100 = 3,0 \cdot 10^{-3} mol.$

Masse molaire du chlorure d'aluminium (III) hexahydraté :
$M(AlCl_{3},6H_{2}O) = 27 + 3 \times 35,5 + 6 \times (2 \times 1,0 + 16) = 27 + 106,5 + 108 = 241,5 g \cdot mol^{-1}.$

D'où
$m_{0} = n_{0} M = -^{3} 1,5 = 0,7245 g.$
$\frac{3,0 \cdot 10 \times 24}{m_{0} \simeq 0,72 g}$

$\square$

**Commentaire du correcteur.** L'unique difficulté est la masse molaire : oublier les six molécules
d'eau donne $M = 133,5 g \cdot mol^{-1}$ et $m_{0} = 0,40 g$, soit une erreur de $45 \%$. L'énoncé insiste pourtant
deux fois sur « hexahydraté » et fournit $M(H)$ et $M(O)$ dans les données — deux indices qui doivent
alerter. Deuxième piège, plus discret : utiliser $V_{1} = 10 mL$ au lieu de $V_{0} = 100 mL$. La question
demande la masse « introduite dans le volume $V_{0}$ », c'est-à-dire dans toute la solution mère, pas
dans la prise d'essai titrée. Troisième point : respecter les deux chiffres significatifs.

**Question 21**

**Stratégie.** Se placer en un point de la portion $d$ où le précipité et le complexe coexistent : le
solide impose $K_{s,1}$, le pH lu donne $[HO^{-}]$, et le bilan de matière (avec dilution) donne $[[Al(OH)_{4}]^{-}]$.
La combinaison des trois fournit $\beta$.
**Rédaction.** Relation de travail. Par définition,

$-$
$\beta = \frac{[[Al(OH)_{4}] ]}{[Al^{3+}][HO^{-}]^{4}}.$

Tant qu'il reste du solide $Al(OH)_{3}$ (c'est le cas sur toute la portion $d$ tant que $V < 14 mL$), l'équilibre
de solubilité impose $[Al^{3+}] = K_{s,1}/[HO^{-}]^{3}$. En reportant :

$-$
$\beta = \frac{[[Al(OH)_{4}] ]}{K_{s,1} [HO^{-}]}$

ce qui n'est rien d'autre que $K_{(R3)}^{\circ} = K_{s,1}\beta = [[Al(OH)_{4}]^{-}]/[HO^{-}]$, la constante de la réaction de
redissolution.
Exploitation numérique. Choisissons le point situé à mi-parcours de la redissolution, c'est-à-dire
$V = 12,5 mL$ (milieu de $[11,0; 14,0]$), où la courbe O3 indique $50 \%$ :

$n([Al(OH)_{4}]^{-}) = 0,50 \times C_{0}V_{1} = 0,50 \times 3,0 \cdot 10^{-4} = 1,5 \cdot 10^{-4} mol,$

$V_{tot} = V_{1} + V = 10,0 + 12,5 = 22,5 mL,$
$[[Al(OH)_{4}]^{-}] = \frac{1,5 \cdot 10^{-4}}{22,5 \cdot 10^{-3}} = 6,7 \cdot 10^{-3} mol \cdot L^{-1}.$

La courbe O1 donne en ce point $pH \simeq 11,0$, soit $[HO^{-}] = 10^{pH-14} = 10^{-3} mol \cdot L^{-1}$. Avec $K_{s,1} =$
$1,0 \cdot 10^{-32}$ (question 6) :
$\beta = \frac{6,7 \cdot 10^{-3}}{1,0 \cdot 10^{-32} \times 1,0 \cdot 10^{-3}} = 6,7 \cdot 10^{32}.$

$\beta \simeq 7 \cdot 10^{32}$ soit $log \beta \simeq 33$

Comparaison à la donnée et honnêteté sur l'écart. L'énoncé fournit $log \beta = 34$. La valeur retrouvée graphiquement, $log \beta \simeq 33$, est du bon ordre de grandeur mais inférieure d'environ une
unité. L'origine de l'écart est entièrement dans la lecture du pH : d'après la relation encadrée,
$log \beta = log[[Al(OH)_{4}]^{-}] + pK_{s,1} + pOH$, de sorte qu'une unité d'erreur sur le pH lu se traduit par
une unité d'erreur sur $log \beta$. Sur la portion $d$, le « palier » de la figure 2 n'est pas horizontal (il monte
de $\simeq 10$ à $\simeq 11,3$ entre $11$ et $14 mL$) : en exploitant le point $V = 11,5 mL$ ( $n = 1/6$ de l'aluminium
dissous, $[[Al(OH)_{4}]^{-}] = 2,3 \cdot 10^{-3}$, $pH \simeq 9,9$), la même relation donne $log \beta \simeq 33,5$. La méthode est
donc correcte et la valeur cohérente à $\pm1$ unité près avec la donnée; je signale honnêtement que la
simple lecture graphique ne permet pas de retrouver $10^{34}$ à mieux qu'un facteur $10$. $\square$

**Commentaire du correcteur.** C'est la question la plus difficile du problème, et elle sépare
trois niveaux. Niveau 1 : écrire la définition de $\beta$ — presque tout le monde y arrive. Niveau 2 :
comprendre qu'il faut éliminer $[Al^{3+}]$, inaccessible expérimentalement, en utilisant le fait que le
solide est encore présent : c'est le pas décisif, et il repose sur la question 6. Niveau 3 : mener le bilan
de matière en tenant compte de la dilution — le volume total est $V_{1}+V$ , pas $V_{1}$ ; l'oubli fait perdre un
facteur $2,25$, soit $0,35$ sur $log \beta$. Deux remarques de méthode. D'abord, il n'existe pas ici de « demiéquivalence » au sens des acides faibles : $Al(OH)_{3}$ étant un solide d'activité $1$, la relation $pH = pK_{a}$
à la demi-équivalence ne s'applique pas ; croire le contraire est l'erreur conceptuelle majeure de cette
question. Ensuite, face à un écart d'une unité entre valeur calculée et donnée, la bonne attitude en
concours est celle adoptée ci-dessus : expliciter la sensibilité du résultat à la grandeur lue, donner
l'encadrement obtenu en variant le point d'exploitation, et conclure sur l'ordre de grandeur — plutôt
que de maquiller le calcul pour tomber sur $10^{34}$.

## Partie 2 : Synthèse de la brévétoxine B, une approche rétrosynthé-
## tique

**Question 22**

**Stratégie.** Un carbone est stéréogène s'il porte quatre substituants différents. On les recense sur
la forme linéaire, on applique la formule $2^{n}$ (aucune symétrie interne n'étant possible ici), puis on
construit l'énantiomère (inversion des quatre centres) et un diastéréoisomère (inversion d'un seul).
**Rédaction.** La forme linéaire du D-mannose est un aldohexose, $OHC-(CHOH)_{4}-CH_{2}OH$.
Recensement. Le carbone $C_{1}$ est le carbone de la fonction aldéhyde ( $sp^{2}$, trois substituants) :
il n'est pas stéréogène. Le carbone $C_{6}$ porte deux atomes d'hydrogène : il ne l'est pas non plus.
En revanche $C_{2}$, $C_{3}$, $C_{4}$ et $C_{5}$ portent chacun un $H$, un $OH$ et deux fragments carbonés distincts
(les deux moitiés de la chaîne, de longueurs et de fonctions différentes) : ce sont quatre carbones
asymétriques.
centres stéréogènes : $C_{2}, C_{3}, C_{4}, C_{5} (n = 4)$

Dénombrement. Les deux extrémités de la chaîne ( $CHO$ et $CH_{2}OH$) étant différentes, aucune
forme méso n'est possible : les $2^{n}$ combinaisons de configurations sont toutes distinctes.

$N = 2^{4} = 16$ stéréoisomères de configuration

(soit $8$ couples d'énantiomères : les $8$ aldohexoses de la série D et leurs $8$ homologues de la série L.)
Énantiomère et diastéréoisomère. L'énantiomère s'obtient en inversant la configuration des quatre
centres : c'est le L-mannose. Un diastéréoisomère s'obtient en n'en inversant qu'un ou deux, par
exemple le seul $C_{2}$ : on obtient alors le D-glucose (épimère en $C_{2}$ du D-mannose).

CHO1 CHO1 CHO1

HO 2 H H 2 OH H 2 OH

HO 3 H H 3 OH HO 3 H

H 4 OH HO 4 H H 4 OH

H 5 OH HO 5 H H 5 OH
$CH2O$ 6 $H CH2O$ 6 $H CH2O$ 6 $H$

**D-mannose L-mannose D-glucose**
$(2S,3S,4R,5R)$ énantiomère $(2R,3R,4S,5S)$ diastéréoisomère (épimère en $C2$)

(représentations de **Fischer** : chaîne verticale, carbone le plus oxydé en haut, liaisons horizontales
vers l'avant.) $\square$

**Commentaire du correcteur.** Trois pièges. (i) Compter $C_{1}$ ou $C_{6}$ parmi les centres stéréogènes : c'est l'erreur la plus fréquente, et elle conduit à $32$ ou $64$ stéréoisomères. (ii) Répondre « $16$
» sans justifier l'absence de forme méso : la formule $2^{n}$ est une borne supérieure, elle n'est exacte
que si aucune symétrie ne rend deux stéréoisomères identiques; une phrase suffit. (iii) Confondre
énantiomère et diastéréoisomère au moment de dessiner : l'énantiomère exige l'inversion de tous
les centres (dans la représentation de **Fischer**, tous les $OH$ changent de côté), le diastéréoisomère
l'inversion d'une partie seulement. Dessiner un « énantiomère » avec un seul $OH$ déplacé est une
faute lourde. Enfin, la représentation de **Fischer** n'est valable que si l'on respecte ses conventions :
chaîne verticale, carbone $n^{\circ}$ 1 en haut; les tourner de $90^{\circ}$ inverse la configuration.

**Question 23**

$2$ ho $\rightarrow$ ri **S** z $3$ o **tr** nd **a** taa **t** nl **é** es **g**,l **i** pa **e** o**.** rienCptlreaéssvseeenrrstallet'soiobqnsuedaretvra **F** ete **i** s **s** uu **c** rb **h**:s **e** tli **r** etus—aenntessnlupna'dorouilbteslaiarlonèrgtslpeêsatsrCeqIuPine,vlpe'hrusyiésd.rliorgeèlnee,sepnlascdéesurortuantieonlia $1$ iso $\rightarrow$ n

**Rédaction.** Carbone $C_{2}$. Substituants : $OH$, $C_{1}$ (le carbone de $CHO$), $C_{3}$, $H$.
— $OH$ : atome $O$ ( $Z = 8$), priorité **1**.
— $C_{1}$ du groupe $CHO$ : la double liaison $C=O$ se duplique, l'ensemble des atomes liés est $(O,O,H)$.
——— C $CHo^{3}$:m:pppraioorrratieitséo $O$ n **4** $H$.:, $(CO^{4},$, $OH,$, $H$ s$)$ oi $>$ t $\left(OO,,CC,,HH\right)$.au deuxième atome. Donc $C_{1}$ est **2** et $C_{3}$ est **3**.

Dans la projection de **Fischer** du D-mannose, $C_{2}$ porte $OH$ à gauche, $H$ à droite, $C_{1}$ en haut et $C_{3}$
mfeanuobnttairnse.v,Lesreosiettrr.uanjet« $ORH$ a(pgpaaurcehnet)» $\rightarrow$. M $Ca^{1}$ is( $H$ ha,ustu)r $\rightarrow$ un $Ce^{3}$ lia(ibsaosn)hseorpizaornctoaulret, desatndsilreigséenvserdsels'oabisgeurivllaetseudr'u:niel

$C_{2} :$ configuration $S$

Carbone $C_{5}$. Substituants : $OH$, $C_{4}$, $C_{6}$, $H$.
— $OH$ : priorité **1**.
— $C_{4}$ : porte $OH$, $C_{3}$, $H$, soit $(O,C,H)$.
— $C_{6}$ ( $CH_{2}OH$) : porte $OH$, $H$, $H$, soit $(O,H,H)$.
— $(O,C,H) > (O,H,H)$ : $C_{4}$ est **2**, $C_{6}$ est **3**, $H$ est **4**.
h $\rightarrow$ Sourr $C$ iz $l_{4}$ aon(phtraaolujdet)cotn $\rightarrow$ iconv $C$, $e_{6}C$ rs $(^{5}$ bl'paasov)ratnseet, $O$ poa $H$ nrcàionuvdrertrosidetae:,ns $H$ leàsgeanuscthreig,o $Cn^{4}$ omenéthraiquute,, $C$ s $o^{6}$ itenunba«s. $S$ Laeptpraarjeetnt $O$ » $H$; ( $H$ dréotiatne)t

$C_{5} :$ configuration $R$

(Le descripteur $R$ en $C_{5}$ — le carbone asymétrique de plus grand indice — est précisément ce qui
définit la série D des oses; toute la configuration du D-mannose s'écrit $(2S,3S,4R,5R)$.) $\square$

**Commentaire du correcteur.** La règle d'inversion propre à **Fischer** est le point où tout se
joue : dans cette représentation, les liaisons horizontales pointent vers l'avant. Si le substituant de
priorité **4** (ici $H$) est horizontal — c'est le cas aux quatre centres d'un ose — le sens lu est l'opposé
du descripteur réel. Oublier cette inversion transforme systématiquement les quatre descripteurs
en leurs contraires; c'est l'erreur la plus coûteuse de la question. Deuxième point de vigilance : la
duplication de la double liaison du groupe $CHO$, qui lui donne $(O,O,H)$ et le fait passer devant
$C_{3}$ ; l'oublier inverse le descripteur de $C_{2}$. Enfin, « Justifier » impose d'écrire les triplets d'atomes
comparés — annoncer $S$ et $R$ sans le classement CIP ne rapporte quasiment rien.

**Question 24**

**Stratégie.** La cyclisation est une addition nucléophile intramoléculaire de l'alcool $C_{5}-OH$ sur
le carbonyle $C_{1}$, catalysée par les ions $H_{3}O^{+}$ : activation électrophile du carbonyle, addition, déprotonation. Le produit est un hémiacétal cyclique à six chaînons (pyranose). Pour la stabilité relative
des anomères, comparer l'encombrement (position axiale/équatoriale) et l'effet anomère.
**Rédaction.** Mécanisme (catalyse acide).

**étape 1 : activation électrophile étape 2 : addition nucléophile intramoléculaire**

$H3O^{+}$
$+$
O $OH$

$C_{1}$ **chaîne** $C3$**–** $C5$
**H H** $C^{5}$

**O–H**

**étape 3 : transfert de proton** $\Rightarrow$ **hémiacétal cyclique**
**OH**

**HO OH**

$C1$

**OH O**

**OH**

$\alpha$**-D-mannopyranose (** $OH$ **anomérique axial)**

(Sur le dernier schéma, la position anomérique — celle qui portait l'aldéhyde — est en bas à gauche :
elle porte désormais un $OH$ dirigé vers l'arrière du plan, c'est-à-dire axial : c'est l'anomère $\alpha$.)
En détail :
(1) l'ion $H_{3}O^{+}$ protone le doublet non liant de l'oxygène du carbonyle : le carbone $C_{1}$ devient
beaucoup plus électrophile;
(2) le doublet non liant de l'oxygène de l'alcool $C_{5}-OH$ attaque $C_{1}$ ; la formation d'un cycle à six
chaînons (attaque $6$-exo-trig) est cinétiquement et thermodynamiquement la plus favorable, d'où
le pyranose plutôt que le furanose;
(3) l'oxonium formé perd un proton (repris par $H_{2}O$), régénérant le catalyseur : on obtient l'hémiacétal cyclique.
Le carbone $C_{1}$, plan et $sp^{2}$ avant l'addition, peut être attaqué par l'une ou l'autre de ses faces : il
devient stéréogène et l'on obtient les deux anomères $\alpha$ et $\beta$, diastéréoisomères l'un de l'autre.
Anomère le plus stable. Deux effets s'opposent.
— Effet stérique : un substituant équatorial (anomère $\beta$ pour le mannose) est en général moins gêné
qu'un substituant axial.
— Effet anomère : un doublet non liant de l'oxygène du cycle se délocalise dans l'orbitale antiliante
$\sigma^{\ast}$ de la liaison $C_{1}-OH$ — interaction stabilisante qui n'est géométriquement possible (recouvrement antipériplanaire) que si le $OH$ anomérique est axial, donc pour l'anomère $\alpha$. S'y ajoute
la répulsion entre les dipôles $C_{1}-O_{1}$ et $C_{5}-O_{cycle}$, minimale en position axiale.

Chez le mannose, l'hydroxyle en $C_{2}$ est lui-même axial : dans l'anomère $\beta$, il se retrouve en relation
cis (1,2) avec l'hydroxyle anomérique équatorial, ce qui déstabilise cette forme. L'effet anomère
l'emporte donc nettement :

l'anomère $\alpha$ est le plus stable ( $\simeq 2/3$ à l'équilibre en solution aqueuse)

C'est une particularité du mannose : pour le glucose, dont tous les substituants peuvent être équatoriaux, c'est au contraire l'anomère $\beta$ qui domine. $\square$

**Commentaire du correcteur.** Le mécanisme doit comporter trois flèches courbes au minimum,
chacune partant d'un doublet (non liant ou liant) et arrivant sur un atome ou au milieu d'une liaison
— jamais l'inverse. Deux erreurs classiques : faire attaquer l'alcool avant la protonation (l'alcool est
un nucléophile trop faible pour un carbonyle non activé : en catalyse acide, on active d'abord); et
oublier l'étape de déprotonation finale, qui restitue le catalyseur — un mécanisme catalytique doit
boucler. Sur la seconde partie, il ne suffit pas d'invoquer « l'effet anomère » comme une formule
magique : il faut dire quel recouvrement orbitalaire il met en jeu et pourquoi il exige la position
axiale. Enfin, répondre « $\beta$, car équatorial donc moins encombré » — le raisonnement valable pour
le glucose — est le piège tendu par la question : le sujet a choisi le mannose précisément parce que
la réponse s'y inverse. Une copie qui compare explicitement les deux oses se distingue.

**Question 25**

**Stratégie.** Identifier la fonction transformée (un seul équivalent de chlorosilane, donc monoprotection), puis justifier le choix de l'alcool par l'argument stérique — c'est toute la raison d'être
du groupement TBDPS.
**Rédaction.** Le composé **A** possède quatre fonctions alcool : trois alcools secondaires portés
par le cycle et un alcool primaire exocyclique ( $CH_{2}OH$). Le chlorure de tert-butyldiphénylsilyle,
employé en quantité stœchiométrique ( $1$ équivalent) en présence d'imidazole, silyle sélectivement
l'alcool primaire :

**Imz**
$R-CH_{2}-OH + TBDPSCl ---\rightarrow R-CH_{2}-O-TBDPS + Imz,HCl$

OH

HO OH

O

OTBDPS

B

**B** $=$ éther silylé de l'alcool primaire de **A** $: CH_{2}OTBDPS,$ les trois $OH$ secondaires restant libres

Justification de la régiosélectivité. La silylation procède par attaque nucléophile de l'oxygène de
l'alcool sur l'atome de silicium, dont l'état de transition est très encombré : le silicium y porte,
outre le nucléophile et le nucléofuge, un groupe tert-butyle et deux groupes phényle. Le réactif
TBDPSCl est donc extrêmement sensible à l'encombrement du site attaquant. Or un alcool primaire
$R-CH_{2}-OH$ est beaucoup plus accessible qu'un alcool secondaire $R_{2}CH-OH$, a fortiori quand ce
dernier est porté par un cycle et flanqué de voisins substitués. La réaction sur l'alcool primaire est
donc bien plus rapide, et un seul équivalent de réactif suffit à la mono-protection.
L'imidazole joue un double rôle : catalyseur nucléophile (il déplace d'abord l'ion chlorure pour
former un $N$-silylimidazolium plus réactif) et base (il capte le chlorure d'hydrogène libéré, évitant
l'acidification du milieu qui dégraderait le produit). $\square$

**Commentaire du correcteur.** La question tient en un mot — encombrement stérique — mais
elle exige qu'on le relie au réactif : c'est parce que le silicium porte un tert-butyle et deux phényles
que la discrimination primaire/secondaire est nette. Une justification par l'acidité (« l'alcool primaire
est plus acide ») est un contresens : la silylation n'est pas une réaction acido-basique et les $pK_{A}$ des

alcools primaires et secondaires sont voisins. Deux autres pertes de points : dessiner **B** en oubliant un
des trois $OH$ restants ou en modifiant la stéréochimie (les liaisons grasses et pointillées de **A** doivent
être recopiées à l'identique, aucun centre n'est touché); et ne pas mentionner le rôle de l'imidazole,
que l'énoncé prend la peine de définir dans la table des abréviations.

**Question 26**

**Stratégie.** Comparer **B** et **C** : deux $OH$ voisins ont été remplacés par un acétal cyclique à
cinq chaînons portant deux méthyles — c'est un acétonide (isopropylidène). Proposer les réactifs
d'acétalisation et justifier le choix du couple d'hydroxyles.
la p **R** ro **é** p **d** a **a** n **c** o **t** n **i** e **on** (d**.** ioLxeoplaansesa $2$ g$,$ e $2$- $\mathbf{B}$ dim $\rightarrow$ ét $\mathbf{C}$ hyelsét),lal'aplrcootoelctsieocnondduadirieolre $Cs^{3}$ ta$-$ n $Ct^{4}$ etsol'uésthfoerrmsielydlé'aéctéatnalt ccyocnlsiqeruveéds.e

**Réactifs et conditions proposés** (deux protocoles équivalents) :
— propanone (acétone) en large excès, jouant à la fois le rôle de réactif et de solvant, avec une
quantité catalytique d'acide (acide $p$-toluènesulfonique APTS, ou $H_{2}SO_{4}$ concentré en traces),
à température ambiante, avec déplacement de l'équilibre par élimination de l'eau formée (tamis
moléculaire $4$ Å, ou $CuSO_{4}$ anhydre, ou distillation azéotropique de type **Dean**- **Stark**);
— ou, mieux, le 2,2-diméthoxypropane (DMP, l'acétal diméthylique de l'acétone), $1$ à $2$ équivalents,
APTS catalytique, dans le DMF ou l'acétone, à température ambiante : le sous-produit est alors
du méthanol, plus facile à éliminer que l'eau, et l'équilibre est déplacé sans montée en température
— condition nécessaire pour préserver l'éther silylé.

propanone (ou 2,2-diméthoxypropane), APTS cat., T.A., élimination de $H_{2}O$ (ou $MeOH)$

O

O OH

O

OTBDPS

C

Justification du choix du diol. Un acétonide se forme sur un diol $1,2$ en donnant un cycle à cinq
chaînons fusionné au cycle pyranose. Cette fusion n'est possible sans tension prohibitive que si les
deux oxygènes sont du même côté du cycle, c'est-à-dire si le diol est cis. Or, sur **A** (et donc **B**), les
hydroxyles portés par $C_{3}$ et $C_{4}$ sont tous deux représentés en liaison grasse : ils sont cis. Celui de
$C_{5}$, en liaison pointillée, est trans par rapport à son voisin : le couple $C_{4}-C_{5}$ ne peut pas donner
de dioxolane cis-fusionné. La régiosélectivité est donc imposée par la stéréochimie du substrat, et
l'hydroxyle de $C_{5}$ reste libre — ce qui est précisément ce dont la suite de la synthèse a besoin (c'est
cette position qui sera désoxygénée lors de la séquence $\mathbf{C} \rightarrow \mathbf{D}$). $\square$

**Commentaire du correcteur.** Il faut reconnaître l'acétonide : sur le schéma, le motif « deux
oxygènes reliés à un carbone portant deux méthyles » est signé. Une fois reconnu, la question
devient du cours (acétalisation, catalyse acide, équilibre déplacé par élimination d'eau). Les erreurs
typiques : proposer une base (l'acétalisation est acido-catalysée), oublier le déplacement d'équilibre

— l'acétalisation est équilibrée et l'eau doit partir, c'est le point le plus souvent omis —, ou proposer
un chauffage vigoureux au reflux qui détruirait l'éther silylé (labile en milieu acide chaud). La
justification stéréochimique (cis-diol) n'est pas explicitement demandée mais elle répond par avance
au « pourquoi ce diol-là », et c'est ce qui distingue une bonne copie.

**Question 27**

**Stratégie.** Comparer **D** et **E** : l'acétonide a disparu, remplacé par le diol libre. C'est l'hydrolyse
acide de l'acétal, réaction inverse de la précédente : on inverse donc les conditions (excès d'eau au
lieu d'élimination d'eau). Le mécanisme est celui, canonique, de l'hydrolyse d'un acétal en catalyse
acide.
**Rédaction.** Réactifs et conditions. Milieu aqueux acide, doux :

$H_{3}O^{+}$ en quantité catalytique, en milieu aqueux :
$AcOH/H_{2}O (4:1), 50$– $60 \circ C$; ou APTS cat. dans $MeOH/H_{2}O$

L'eau, en large excès, déplace l'équilibre dans le sens de l'hydrolyse. L'acidité doit rester modérée et la
température basse : un acide fort concentré à chaud clive également l'éther silylé $OTBDPS$, qui doit
être conservé jusqu'à la dernière étape (rendement observé : $72 \%$, cohérent avec une chimiosélectivité
imparfaite).
de lM'acéécatanli.sme ( $\mathbf{D} \rightarrow \mathbf{E}$). On note $R$ et $R^{\prime}$ les deux carbones du cycle pyranose portant les oxygènes

(1) **protonation d'un oxygène** (2) **rupture** $C-O$ **: ion oxocarbénium**

$R-O-C^{\vert}(CH3)2-O^{+}(H)-R^{\prime} R-O^{+}=C(CH_{3})_{2} + HO-R^{\prime}$
$\vert$
$\leftarrow-^{H}-3^{O}--^{+}- actal$ **(le** $OH$ **de** $R^{\prime}$ **est libéré)**

(3) **addition de** $H2O$ **puis déprotonation** (4) **idem sur la seconde liaison** $C-O$

$R-O-C(CH3)2-OH HO-R + (CH3)2C=O$

**hémiacétal diol** E **+ propanone**

En détail :
(1) un ion $H_{3}O^{+}$ protone l'un des deux oxygènes de l'acétal : la liaison $C-O$ correspondante s'affaiblit et l'alcool devient un bon nucléofuge;
$+$
(2) coupure hétérolytique de cette liaison : il se forme un ion oxocarbénium $R-O=C(CH_{3})_{2}$, stabilisé par mésomérie grâce au doublet de l'oxygène restant (et par les deux méthyles, effet $+I$)
— c'est l'étape cinétiquement déterminante; le premier hydroxyle du diol est libéré;
(3) une molécule d'eau additionne son doublet sur le carbone électrophile de l'oxocarbénium, puis
un transfert de proton donne un hémiacétal ;
(4) la même séquence protonation / rupture / addition, appliquée à la seconde liaison $C-O$, libère
le second hydroxyle et la propanone. Le catalyseur $H_{3}O^{+}$ est régénéré.

Le produit **E** est le diol cis en $C_{3},C_{4}$, la configuration des deux centres étant intégralement conservée
(aucune liaison $C-O$ du cycle carboné n'est rompue, seules le sont les liaisons vers le carbone de
l'acétonide). $\square$

**Commentaire du correcteur.** L'hydrolyse d'un acétal est un mécanisme de cours qui doit sortir
sans hésitation, avec ses deux passages par un oxocarbénium. Fautes classiques : faire attaquer l'eau
avant la protonation; oublier la mésomérie qui stabilise l'oxocarbénium (c'est elle qui explique que
les acétals soient hydrolysés en conditions douces, contrairement aux éthers ordinaires); s'arrêter à
l'hémiacétal, alors que la question demande d'obtenir le diol et l'acétone. Sur les conditions, l'erreur
la plus grave serait de proposer un acide fort concentré à chaud : la copie doit montrer qu'elle a
vu la contrainte de chimiosélectivité imposée par la présence du $OTBDPS$. Enfin, préciser que la
stéréochimie est conservée est un point rarement traité et pourtant essentiel : sans cela, rien ne
garantit que **E** ait bien la configuration dessinée par l'énoncé.

**Question 28**

dbeesn **S** zdy **t** el **r** uiq **a** xu **té** he **g** ypd **i** a **e** rr**.** oxbLyaalseesbfadonerqt **E** euepruédaiesgi $B$ rté $n$ a— $B$ ct $r$ iloa»n.ssCtrf'uoecsuttrunurineeedeseny **G** nttêhtleèesdedietd.esu **W** je **i** t **ll** d **i** o **a** n **m** n **s** e **o** l **n** a. cIllére:st«e aàlcdoéoclid $\rightarrow$ er léetqhueerl

**Rédaction.** Structure de F. Un seul équivalent de LDA et un seul équivalent de $BnBr$ : il y
a mono-benzylation. Le composé **G**, obtenu par oxydation de **F**, porte une cétone en $C_{3}$ (position
voisine du carbone portant le groupe allyle) et un $OBn$ en $C_{4}$. C'est donc l'hydroxyle de $C_{4}$ qui a
été benzylé et celui de $C_{3}$ qui est resté libre :

OBn

HO

O

OTBDPS

F

**F** $:$ éther benzylique en $C_{4},$ alcool secondaire libre en $C_{3}, OTBDPS$ intact

Mécanisme (synthèse de **Williamson**). Deux étapes nettement séparées, ce que traduit la numérotation « 1) ... 2) ... » de l'énoncé.

(1) réaction acido-basique

$R-O-H LDA (iPr2N^{-},Li^{+})$
alcoolate de lithium :
nucléophile bien plus fort
$R-O_{-},Li_{+} + iPr_{2}N-H$ que l'alcool de départ

(2) substitution nucléophile bimoléculaire $SN2$

$R-O^{-} CH2-Br Br^{-}$

$\vert$
$C6H5$
$\Rightarrow R-O-CH2-C6H5 = R-OBn$

(1) Le diisopropylamidure de lithium est une base forte ( $pK_{A}$ du couple $iPr_{2}NH/iPr_{2}N^{-}$ voisin de
$36$, très supérieur à celui d'un alcool, $\simeq 16$) et non nucléophile car très encombrée : elle déprotone
l'alcool quantitativement sans l'attaquer. On obtient l'alcoolate de lithium, nucléophile bien plus
efficace que l'alcool.
(2) L'alcoolate attaque le carbone benzylique du bromure de benzyle selon un mécanisme $S_{N}2$ :
attaque dorsale, état de transition à cinq liaisons partielles, départ simultané de l'ion bromure.
Ce carbone est primaire (donc peu encombré) et benzylique (l'état de transition est stabilisé par
conjugaison avec le noyau aromatique) : la substitution est particulièrement rapide.
Régiosélectivité. L'hydroxyle de $C_{3}$ est encadré par $C_{2}$, qui porte le groupe allyle, tandis que celui
dldeoenp $C$ cl $u^{4}$ lsana'mcacoepisnossuibrelnevcopoismoiunbrrqélaue' $S$ u: nc' $2$ e $C$.st $He^{2}$ ll(e $Cq^{5}$ u,ideésstoxdyépgérontéolnoéres pdaerllaasbéaqsueenvocelu $\mathbf{C}$ min $\rightarrow$ eu $\mathbf{D}$ se),.eLtasopnosailtciooonla $Ct^{4}$ e eess $\square$ tt

$N$
**Commentaire du correcteur.** La banque de réactions placée en page 2 n'est pas décorative :
elle indique explicitement le couple « base forte puis $BnBr$ ». Ne pas s'en servir revient à refuser
$R$ uDne$-$ eu $O$ xai $B$ dd $n$ éetoaesffiltserfatapeu.pxLo,relt'aemnlcétocdoaelnsinspemuoetinrdetsoei:sttjêuutsrnteifinéeucrrcilltéeoecpnahrdialeecuttxèrroteepnmfopanisbn:leuéccelrtéiorl'peiohdniilre $H$ ed $c^{+}$ tuelmLibDeénArtép $R$ daé$-$ rtr $O$ suo $H$ inra $+$ eint $B$ cloa $n$ m $B$ bb $r$ ars $\rightarrow$ ee-.

ment (sinon, pourquoi ne pas prendre $NaOH$?), et signaler que le carbone attaqué est primaire et
benzylique, ce qui favorise doublement la $S_{N}2$. Sur la régiosélectivité, il faut être honnête : l'argument stérique est cohérent mais c'est la structure de G donnée par l'énoncé qui tranche — le dire
ainsi vaut mieux que d'inventer une règle générale.

**Question 29**

**Stratégie.** Une oxydation se démontre par le calcul du nombre d'oxydation du carbone fonctionnel avant et après, ou par le décompte des liaisons $C-O$ / $C-H$.
cleulpo **R** lnus **é** s **d** lée **a** len **c** c **t** ot **i** rm **o** ob **n** nré**.** egLadat'ioftxr(ya $O$ ndsa $>$ ftoior $C$ mn $>$ adtei $H$ ocn)ee $\mathbf{F}$ ctae $\rightarrow$ rnbon $\mathbf{G}$ nee,cchoeanmnpagttetarnli'tbaulrciaoennotlplseoesucoérnleudcnateriroleniaspisodorentéc $C$ hpa$-$ aqr $C$ u $C$ e$:^{3}$ liaeinsocnétàonl'ea.tComale-

liaisons de $C_{3}$ contributions n.o.

dans **F** (alcool) $C-OH$, $C-H$, $2 \times C-C (+1) + (-1) + 0 + 0 0$
dans **G** (cétone) $C=O$, $2 \times C-C (+2) + 0 + 0 +\mathbf{I}\mathbf{I}$

$\Delta($ n.o.$) = +II - 0 = +2 > 0 \Rightarrow C_{3}$ perd deux électrons : c'est une oxydation

Autre formulation, équivalente : on remplace une liaison $C-H$ par une seconde liaison $C-O$; le
carbone gagne une liaison vers un atome plus électronégatif, donc il s'oxyde. Formellement, le bilan
est une déshydrogénation : $R_{2}CH-OH \rightarrow R_{2}C=O + 2H^{+} + 2e^{-}$.
L'oxydant est le trioxyde de chrome $CrO_{3}$, associé à la pyridine (réactif de **Collins**, $CrO_{3}\cdot2py$),
qui opère en milieu anhydre et non acide — condition indispensable ici pour ne pas cliver l'éther
silylé. Le chrome y passe du nombre d'oxydation $+VI$ (dans $CrO_{3}$) à $+III$ : il est réduit, ce qui
confirme le sens de l'échange électronique. Le rendement quantitatif ( $100 \%$) est typique de ce
réactif sur un alcool secondaire non encombré. $\square$

**Commentaire du correcteur.** La démonstration doit être chiffrée : « il y a oxydation car on
passe d'un alcool à une cétone » est une affirmation, pas une justification. Les deux voies acceptées
sont le calcul de n.o. (avec la convention rappelée) et le décompte des liaisons $C-H$ / $C-O$; la
première est plus sûre. Erreur fréquente : oublier que la double liaison $C=O$ compte deux fois $+1$,
ce qui donne un $\Delta$ nul et une conclusion absurde. Signaler la réduction concomitante du chrome
$Cr(VI) \rightarrow Cr(III)$ n'est pas demandé mais complète la démonstration : une oxydation ne va jamais

sans une réduction. Enfin, remarquer que le réactif de **Collins** est choisi pour sa neutralité (par
opposition au réactif de **Jones**, en milieu sulfurique aqueux, qui détruirait le $OTBDPS$) montre
qu'on lit la synthèse comme un tout.

**Question 30**

**Stratégie.** L'organomagnésien apporte un groupe méthyle sur le carbone du carbonyle : la cétone
devient un alcool tertiaire. Le carbone $C_{3}$, jusqu'alors $sp^{2}$, devient stéréogène; l'énoncé impose la
configuration $(S)$, il reste à déterminer de quel côté du cycle placer l'hydroxyle.
**Rédaction.** Détermination des priorités CIP en $C_{3}$. Les quatre substituants sont $OH$, $CH_{3}$, $C_{2}$
et $C_{4}$.
— $OH$ : priorité **1** (oxygène).
— $CH_{3}$ : $(H,H,H)$, priorité **4**.
— $C_{2}$ : porte l'oxygène du cycle, le $CH_{2}$ allylique et un $H$, soit $(O,C,H)$.
— $C_{4}$ : porte l'oxygène du benzyle, $C_{5}$ et un $H$, soit $(O,C,H)$ : il y a égalité, il faut explorer une
sphère de plus. Du côté $C_{2}$, l'oxygène du cycle mène à $C_{6}$, qui porte lui-même $(C,C,H)$; du
côté $C_{4}$, l'oxygène benzylique mène au $CH_{2}$ du benzyle, qui porte $(C,H,H)$. Comme $(C,C,H) >$
$(C,H,H)$, on conclut $C_{2} > C_{4}$ : priorités **2** et **3**.
En plaçant le méthyle (priorité **4**) en arrière du plan du cycle et l'hydroxyle en avant, le trajet
$OH \rightarrow C_{2} \rightarrow C_{4}$ se parcourt dans le sens trigonométrique : la configuration est bien $(S)$.

**OBn**

**HO**

$CH3$

**O**

**OTBDPS**

H **(** $C_{3}$ **de configuration** $S$ **)**

**H** $=$ alcool tertiaire en $C_{3} : OH$ en avant du plan, $CH_{3}$ en arrière $\Rightarrow (S)$

Lecture chimique du résultat. L'hydroxyle se retrouve du même côté que le groupe $OBn$ de $C_{4}$,
ce qui signifie que le méthyle a été délivré par la face opposée à ce substituant volumineux : le
nucléophile attaque la face la moins encombrée du carbonyle, ce qui est le comportement attendu
(approche diastéréosélective de type « attaque par la face convexe / la moins gênée »). $\square$

**Commentaire du correcteur.** La question est piégeuse par sa brièveté : elle ne demande «
que » de représenter **H**, mais l'indication « $(S)$ » signifie qu'il faut démontrer de quel côté placer
$OH$, donc établir le classement CIP entre $C_{2}$ et $C_{4}$ — comparaison délicate, qui exige de descendre
à la troisième sphère. Beaucoup de copies dessinent au hasard l'un des deux diastéréoisomères; une
chance sur deux d'avoir juste, mais aucune justification, donc peu de points. Deux erreurs de structure
guettent par ailleurs : oublier que l'alcool obtenu est tertiaire (le méthyle s'ajoute, il ne remplace
rien), et faire disparaître le $OBn$ ou le $OTBDPS$, qui sont inertes vis-à-vis d'un organomagnésien.
Enfin, la lecture chimique finale (attaque par la face la moins encombrée) n'est pas exigée, mais
elle montre que le résultat imposé par l'énoncé est cohérent, ce qui rassure le correcteur sur la
compréhension.

**Question 31**

**Stratégie.** Mécanisme d'addition nucléophile d'un organomagnésien sur un carbonyle, en deux
temps (addition, puis hydrolyse acide), puis liste raisonnée des précautions — toutes découlant du
même fait : $CH_{3}MgBr$ est à la fois un nucléophile puissant et une base très forte.
**Rédaction.** Mécanisme. La liaison $C-Mg$ est fortement polarisée $C^{\delta-}-Mg^{\delta+}$, l'électronégativité
du magnésium ( $1,3$) étant bien inférieure à celle du carbone ( $2,5$) : le carbone du méthyle porte une
charge partielle négative et se comporte comme un carbanion, donc comme un nucléophile fort.

(1) addition nucléophile alcoolate de bromomagnésium

O $\delta- O^{-},MgBr^{+}$

$\delta+$
$R R^{\prime} R R^{\prime}$

$H3C^{\delta-}-Mg^{\delta+}Br CH3$

(2) hydrolyse acide (traitement)

$- + H2O, H^{+} 2+ -$
$R2C(CH3)-O ,MgBr -------\rightarrow R2C(CH3)-OH + Mg + Br$

alcool tertiaire H

(1) Le doublet de la liaison $H_{3}C-Mg$ attaque le carbone électrophile $C^{\delta+}$ du carbonyle; simultanément le doublet $\pi$ de $C=O$ bascule sur l'oxygène. (On peut représenter un état de transition
cyclique à quatre centres dans lequel le magnésium, acide de **Lewis**, se coordonne à l'oxygène
du carbonyle et l'active.) Il se forme un alcoolate de bromomagnésium.
(2) Le traitement final ( $H_{2}O$, $H^{+}$) protone l'alcoolate et solubilise les sels de magnésium : on isole
l'alcool tertiaire.
Précautions expérimentales.
— **Anhydricité absolue** pendant l'étape 1. L'organomagnésien est une base très forte ( $pK_{A}$ du
c $C$ doi $H$ éu $t_{4}$ ph $\uparrow$ lyel $+$ i $C$ qu $HMe^{4}g/$ a $(CO$ n $H$ h $Hy^{- 3})$ d $B$ r $\simeq$ e $r$.( $5$ Dd $0$ i)'sot:ùillalé: mvseuorrirnesdroirdeeiustérmach/cebéeedn'àezaol'upéhtouéunveodn'eaetl)c,roeaoftlrmoleiodsdipeéhtsrèouruietsisnceoelroutnrea $C$ n( $N$ t $Hd^{3}M$ eoug $g$ a $BA$ z $rr$ s $+$)eoc $H$, $u^{2}$ é $O$ ttuhb $\rightarrow$ eer

$2$
de garde à $CaCl_{2}$ sur le réfrigérant à reflux.
— **Absence de fonction à hydrogène mobile sur le substrat** : c'est précisément pourquoi
tous les hydroxyles ont été protégés (éther benzylique, éther silylé) avant cette étape — sans
quoi l'organomagnésien serait consommé en réaction acido-basique au lieu d'additionner.
— **Contrôle thermique** : l'addition est fortement exothermique; on ajoute le substrat lentement,
goutte à goutte, dans le milieu refroidi, sous agitation, pour éviter l'emballement et les réactions
secondaires (énolisation, réduction).
— **Hydrolyse douce** : on utilise une solution saturée de chlorure d'ammonium plutôt qu'un acide
fort, afin de ne pas cliver l'éther silylé sensible aux acides. Cela explique le rendement modeste
de $61 \%$, qui traduit la difficulté de ce compromis.
— **Stœchiométrie** : un léger excès seulement d'organomagnésien, un excès important pouvant
conduire à des sous-produits : l'attaque de la double liaison $C=C$ terminale est peu probable,
mais l'énolisation de la cétone l'est.
addition nucléophile $C^{\delta-}\rightarrow C^{\delta+}=O,$ puis hydrolyse; milieu strictement anhydre et aprotique

$\square$

**Commentaire du correcteur.** Le mécanisme est du cours et doit être irréprochable : deux
flèches à l'étape d'addition (celle qui part de la liaison $C-Mg$, celle qui bascule le $\pi$ sur l'oxygène)
et une étape d'hydrolyse séparée. Deux fautes récurrentes : dessiner directement l'alcool à l'issue
de l'addition, en oubliant que l'intermédiaire est un alcoolate — la numérotation « 1) ... 2) ... »
de l'énoncé signale pourtant sans ambiguïté deux opérations distinctes; et faire partir la flèche du
magnésium plutôt que du carbone. Sur les précautions, la mention « anhydre » est indispensable
mais insuffisante à elle seule : il faut dire pourquoi (réaction acido-basique parasite, avec l'équation)
et comment (verrerie, solvant, atmosphère). La précaution vraiment discriminante ici est la douceur
de l'hydrolyse finale, imposée par la présence du groupe silylé — c'est le lien avec l'ensemble de la
séquence, et c'est ce que la question 33 va exploiter.

**Question 32**

**Stratégie.** Reconnaître le réactif : l'ion fluorure d'un sel d'ammonium quaternaire soluble en
solvant organique, dans le THF. C'est la déprotection standard d'un éther silylé, donnée dans la
banque de réactions de la page 2.
**Rédaction.** La banque de réactions indique explicitement la transformation

$Bu4N^{+},F^{-}$
$R-O-SiR_{1}R_{2}R_{3} --------\rightarrow R-OH.$

Le fluorure de tétrabutylammonium (TBAF) dans le THF clive donc l'éther silylé de **H** et libère
l'alcool primaire, sans toucher ni à l'éther benzylique, ni à l'alcool tertiaire, ni à la double liaison
terminale.

**OBn**

**HO**

$CH3$

**O**

**OH**

I

**I** $=$ **H** dans lequel $CH_{2}OTBDPS$ est remplacé par $CH_{2}OH ($ diol : $OH$ primaire $+ OH$ tertiaire$)$

Pourquoi le fluorure? Le silicium est fortement oxophile mais plus encore fluorophile : l'énergie
de la liaison $Si-F$ ( $\simeq 565 kJ \cdot mol^{-1}$) dépasse largement celle de la liaison $Si-O$ ( $\simeq 450 kJ \cdot mol^{-1}$).
L'attaque de $F^{-}$ sur le silicium, via un intermédiaire pentacoordiné, est donc thermodynamiquement
très favorable et libère l'alcoolate, protoné lors du traitement. Le contre-ion tétrabutylammonium,
volumineux et lipophile, assure la solubilité du fluorure dans le THF — un fluorure minéral comme
$KF$ y serait insoluble. $\square$

**Commentaire du correcteur.** Question courte et sans piège à condition d'avoir lu la banque
de réactions. Deux erreurs seulement sont à craindre : cliver le mauvais groupe (l'ion fluorure n'a
aucune action sur un éther benzylique, qui se retire par hydrogénolyse $H_{2}$/ $Pd-C$ — l'énoncé le
rappelle en page 2), et « oublier » au passage l'alcool tertiaire créé à l'étape précédente. Justifier par
l'affinité silicium/fluor n'est pas demandé mais coûte deux lignes et prépare directement la question
suivante, dont la réponse repose sur l'orthogonalité des groupes protecteurs.

**Question 33**

**Stratégie.** Relire la séquence complète en se demandant, à chaque étape, ce qui serait arrivé à
l'alcool primaire s'il était resté libre. La réponse tient en un mot — protection — mais elle doit être
argumentée étape par étape, puis reliée à la notion d'orthogonalité.
rôle **R** es **é** t **d** t **a** r **c** ip **ti** le **o**. **n.** L'étape $\mathbf{A} \rightarrow \mathbf{B}$ est une protection sélective et temporaire de l'alcool primaire. Son

(i) Masquer la fonction la plus réactive. L'alcool primaire est, de tous les hydroxyles de **A**, le
plus accessible : il réagirait préférentiellement à presque chaque étape de la suite. Sans protection :
—— ààetll''lééettamappoeein $\mathbf{E}\mathbf{B}$ s $\rightarrow$ e $\rightarrow$ nc $\mathbf{F}\mathbf{C}$ om,,ibillrsépear—artitilcabipemenrzoayniltoé-àbenelanpzfryoilroamrtiiatoétn,iopsnéuldies'cqatuciveétela'ealsnlc(o $C$ moléalsateenragpiertidmpeearridréeugieeos;itsolme pèrluess)n;ucléophile

$4$
— àbolx'éytlaiqpuee $\mathbf{F}$; $\rightarrow \mathbf{G}$, il serait oxydé par $CrO_{3}$ en aldéhyde puis, en présence d'eau, en acide car-

— à l'étape $\mathbf{G} \rightarrow \mathbf{H}$, son hydrogène mobile détruirait l'organomagnésien par réaction acido-basique.

(ii) Différencier des fonctions chimiquement voisines. Le composé **A** porte quatre alcools. En
silylant le seul alcool primaire, on transforme un problème de chimiosélectivité insoluble en une
situation maîtrisable : il ne reste plus que trois alcools secondaires, que la stéréochimie du substrat
suffit ensuite à discriminer (acétonide sur le seul cis-diol, question 26).
cboennd(ziyiitliii)oqnuAesqsu(urireetnri'raélff'oeprcatthreohgnoyindlar'oaligctééé.tnooLnleyidsgeero( $H$ ruep/tei $P$ réT $d$,$-$ BluD $C$ i,P).SeLnseems ritelriteoiuirseappcraiodrteelecastqioiuonensusxs,flounqotureudsroteinoc(néot2ar7tph)eong $\mathbf{H}$ ionl' $\rightarrow$ aéltehs $\mathbf{I}$ e)r,:

$2$
chacune peut être ôtée sans toucher aux autres, ce qui permet de libérer les fonctions dans l'ordre
voulu. C'est exactement ce que fait la fin de la séquence, l'alcool primaire étant régénéré en dernier,
au moment où l'assemblage du synthon **4** l'exige.

groupe protecteur temporaire, chimiosélectif et orthogonal :
il « neutralise » l'alcool primaire de $\mathbf{A}$ à $\mathbf{H}$ et le restitue en $\mathbf{I}$

$\square$

**Commentaire du correcteur.** « Au regard de l'ensemble de la séquence » : la réponse attendue
n'est pas « c'est une protection » (une ligne, peu de points) mais une relecture argumentée de la
synthèse. Le meilleur plan est celui adopté ici : ce qui se passerait sans la protection, étape par
déteapl'eo,rgpauniosmlaagnnoétsioienndp'aorrtuhnog $O$ on $H$ aliltibé.reU)netcal'nédtaidpaet $\mathbf{F}$ qu $\rightarrow$ i ci $\mathbf{G}$ te (asuurmoxoyindsatli'oéntaepne a $\mathbf{G}$ cid $\rightarrow$ e) $\mathbf{H}$ mo(ndtersetrquuc'tiilona

compris la logique d'une synthèse totale. Le mot orthogonal, s'il est employé, doit être défini : trois
groupes protecteurs sont orthogonaux quand les conditions de retrait de chacun laissent les autres
intacts — ici fluorure / acide aqueux / hydrogénolyse, trois familles de conditions sans recouvrement.
C'est la morale du problème, et elle vaut au-delà de ce sujet : dans une synthèse de plus de vingt
étapes comme celle de la brévétoxine B, le choix des groupes protecteurs compte autant que celui
des réactions de construction.

**Bilan de la copie.** Les $33$ questions du sujet sont traitées. Deux points appellent une réserve
explicite, signalée en place :
— question 21 : l'exploitation graphique de la portion de redissolution conduit à $log \beta \simeq 33$ (et $33,5$
selon le point choisi sur le palier), alors que la donnée du sujet est $log \beta = 34$. La méthode et la
relation $\beta = [[Al(OH)_{4}]^{-}]/(K_{s,1}[HO^{-}])$ sont établies rigoureusement; l'écart d'une unité provient
de la précision de la lecture du pH sur la figure 2, à laquelle $log \beta$ est directement proportionnel.
Aucun résultat n'a été ajusté pour retomber sur la valeur annoncée.

— question 28 : la régiosélectivité de la mono-benzylation ( $C_{4}$ plutôt que $C_{3}$) est justifiée par
l'encombrement relatif, argument cohérent mais non décisif à lui seul; c'est en réalité la structure
de G fournie par l'énoncé qui la détermine, ce qui est dit tel quel.
