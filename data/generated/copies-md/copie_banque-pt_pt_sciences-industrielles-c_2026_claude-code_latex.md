# Corrigé — Épreuve de Sciences Industrielles C

Banque PT, concours d'admission 2026 — filière PT

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le programme officiel de S2I des filières PTSI/PT et sur
les pièges intrinsèques de la question, jamais sur une statistique ou une remarque de jury. Les tracés
demandés « aux instruments » sur le cahier réponse et sur le dessin réponse A3 sont ici restitués
sous forme de schémas cotés et commentés : ils indiquent sans ambiguïté ce qu'il fallait dessiner,
mais ne remplacent pas le tracé à la règle attendu le jour de l'épreuve.

**Thème et fil directeur.** Le sujet étudie **Pathfinder**, robot d'inspection autonome des canalisations d'eau potable de la société ACWA Robotics. Le robot est fait de deux modules identiques
( **Master** et **Slave**) reliés par une **Vertèbre** portant quatre vérins électriques; chaque module
s'ancre sur la paroi de la conduite par trois bras déployés en pantographe. L'épreuve est un sujet de
conception au sens plein du terme, et elle balaie les trois familles d'activité de la S2I de PT dans un
ordre volontaire :
— **Partie 1 — vérifier les performances** : de la chaîne d'information (codeurs incrémentaux,
effet Hall, quadrature) à la chaîne d'énergie (motoréducteur, vis-écrou, train à deux étages), puis
à la cinématique (mobilités, hyperstatisme, choix de liaisons);
— **Partie 2 — industrialiser** : lecture de spécifications GPS sur le dessin de définition de la couronne, choix de matériau par indice de performance d'Ashby, comparaison usinage / fabrication
additive, orientation sur plateau, gamme sur tour 3 axes;
— **Partie 3 — concevoir** : un unique dessin de conception à l'échelle 2 :1 qui demande six solutions
constructives (accouplement, guidage en rotation, deux encastrements, une glissière avec arrêt
en rotation, un encastrement goupillé).
Le fil rouge est toujours le même : une performance annoncée (diamètre franchissable, vitesse, résolution) doit être retrouvée par le calcul à partir des documents ressources, puis une solution technique
doit être justifiée par cette performance.

**Carte stratégique.** Le sujet impose lui-même sa répartition horaire (30 % / 30 % / 40 % sur 6 h,
après 15 min de lecture). Sur cette base :
— Les trois parties sont indépendantes : rien de la partie 2 ou 3 n'a besoin d'un résultat de la partie
1. En cas de blocage, on change de partie sans dommage — c'est la première consigne de gestion
du temps.
— À l'intérieur de la partie 1, deux blocs seulement sont chaînés : Q1.4 utilise le même train
dosuberliftgaracaetnossimrdeeis(smmioionsbeqileuinteéspQo $\rightarrow$ 1s.i5th–ioQynp1)e..6rsQt(1ac.to1ids2meuàerQ $\rightarrow\rightarrow$ 1.l1ri4éadisfuoocnrtmeàuernmt $\rightarrow$ oudnivfiisese)rc;o $\rightarrow$ Qnd1c.o8bnloàsécQqau1ue.nt1o1cnefoosmrumer elaneuttdoueunsrseindseudietlaes

cassette de bras.
— Les questions les plus coûteuses sont, dans l'ordre : **Q3.1** (à elle seule 40 % du temps, soit environ
2 h 15 : c'est un dessin d'ensemble complet), **Q2.17** (trois opérations à représenter proprement),
**Q1.11** (deux vues en coupe à compléter), **Q1.13** (train à deux étages dont un engrènement est
hors du plan de la figure).
— Les questions de cours à rendement immédiat, à ne surtout pas sacrifier : Q1.1, Q1.2, Q1.3, Q2.1

à Q2.3, Q2.10, Q2.15. Elles représentent une part considérable du barème pour un coût en temps
très faible.
— Conseil de rédaction propre au sujet : l'énoncé prévient que « les résultats non justifiés ne seront
pas pris en compte » et demande d'encadrer les résultats. Toute valeur numérique doit donc être
précédée de sa formule littérale et suivie de son unité.
## Données numériques utilisées

Rassemblées ici une fois pour toutes, à partir des documents ressources I à XIV.

Grandeur Symbole Valeur Source

Vitesse de rotation moteur $N_{m} 1000$ tr/min énoncé, partie 1
Rapport du réducteur 22GPT $k 30$ DR III
Impulsions par tour du codeur IEF3-64 $N 64$ imp/tr DR IV
Pas de la vis IGUS DST-LS-10X12 $p 12$ mm/tr DR III
Diamètre nominal de la vis $d_{v} 10$ mm DR III
Course d'un vérin $c 100$ mm énoncé, partie 1
Épaisseur d'un patin $\delta 27$ mm énoncé, partie 1
Loi E/S du pantographe $\rho(\alpha)$ de $114,806$ à $54,1587$ mm DR VIII
Dentures du train $Z_{1},Z_{2},Z_{3} 15, 30, 75$ DR IX
$Z_{4},Z_{5},Z_{6},Z_{7} 9, 9, 30, 75$ DR IX
Vitesse en sortie de motoréducteur $N_{e} 2$ tr/min énoncé, Q1.14
Plateau de fabrication additive — $200 \times 200 \times 200$ mm énoncé, Q2.14
## Partie 1 : Vérification des performances du robot

**Question 1.1**

**Stratégie.** Trancher entre codeur absolu et codeur incrémental à partir de la nature des signaux
listés au document ressource IV, puis donner la fonction du canal Index en raisonnant sur ce qui
manque à un codeur incrémental : une origine.
**Rédaction.** Le document ressource IV décrit l'IEF3-64 comme un « codeur magnétique, sorties
digitales, 3 canaux, 16 à 4096 impulsions par tour », dont les signaux de sortie sont deux voies carrées
$A$ et $B$ plus un Index $I$. Un codeur absolu délivrerait, à chaque position angulaire, un mot codé
(typiquement en code Gray) sur autant de pistes que de bits de résolution, disponible dès la mise
sous tension et indépendant de l'historique. Ici il n'y a que deux voies utiles, qui ne portent aucun
code de position : l'information n'existe que dans les fronts, et la position s'obtient en comptant ces
fronts depuis un point de départ arbitraire.

Les codeurs IEF3-64 sont des codeurs incrémentaux (relatifs).

Conséquence directe : à la mise sous tension, la position du vérin est inconnue, et toute impulsion
manquée (parasite, dépassement de la fréquence maximale de 20 kHz pour la version 64) introduit
une erreur qui se cumule indéfiniment.
Le canal $I$ délivre une impulsion par tour, à une position angulaire fixe du rotor. Il sert donc à :
— réaliser la **prise d'origine** (« POM ») du système : au démarrage, on tourne le moteur jusqu'à
voir l'impulsion d'index, ce qui donne un repère matériel unique par tour à partir duquel le
comptage devient une position;

— **contrôler et corriger le comptage** en fonctionnement : entre deux index successifs, le compteur
doit avoir exactement $4N = 256$ fronts; tout écart signale une perte d'impulsions et permet de
resynchroniser le compteur au lieu de laisser dériver l'erreur.
$\square$

**Commentaire du correcteur.** Deux erreurs classiques. La première consiste à répondre «
absolu » parce que le codeur possède trois canaux : le nombre de canaux ne fait pas l'absolu, c'est
le codage qui le fait. La seconde consiste à écrire que l'index « donne la position absolue » : il ne la
donne qu'à un tour près, ce qui, derrière un réducteur 30 :1 et une vis au pas de 12 mm, laisse une
indétermination de $12/30 = 0,4$ mm sur la position du vérin. La bonne formulation est « origine
angulaire une fois par tour moteur », et le vrai zéro machine du vérin exige en plus un capteur de
fin de course.

**Question 1.2**

**Stratégie.** Exploiter le déphasage de $90^{\circ}$ électriques entre $A$ et $B$ (donné au DR IV) : c'est le
signe de ce déphasage, et lui seul, qui porte l'information de sens.
**Rédaction.** Les deux voies délivrent le même signal carré de rapport cyclique 1/2 et de même
fréquence, décalé d'un quart de période : $\Phi = 90 \pm 45 \circ e$ pour la version 64. Ce décalage est obtenu
mécaniquement en plaçant les deux capteurs à effet Hall décalés d'un quart de pas polaire. Selon le
sens de rotation, c'est $A$ qui est en avance sur $B$ ou l'inverse.

$B = 0$ au front montant de $A B = 1$ au front montant de $A$
$A A$

$B B$

$I I$
sens horaire : $A$ en avance de $90^{\circ}$ sur $B$ sens antihoraire : $A$ en retard de $90^{\circ}$ sur $B$

Le décodage se fait donc ainsi : on échantillonne $B$ sur le front montant de $A$.

$B = 0$ au front montant de $A \Rightarrow$ un sens$; B = 1$ au front montant de $A \Rightarrow$ l'autre sens$.$

dDaenfsaçuonnséeqnusiveatle $0$ n $0$ te $\rightarrow$, le $1$ c $0$ o $\rightarrow$ uple $11(A\rightarrow,B0)1$ p $\rightarrow$ arc $0$ o $0$ urdtalnescyl'caluetdrees: quunatcroeméptatetsur $00$ ré $\rightarrow$ ver $0$ s $1$ ib $\rightarrow$ le i $1$ n $1$ cr $\rightarrow$ ém $1$ e $0$ nt $\rightarrow$ e o $0$ u $0$

décrémente selon la transition observée. C'est ce décodage en quadrature qui est câblé dans le module
« encodeur » des microcontrôleurs STM32 embarqués. $\square$

**Commentaire du correcteur.** L'erreur classique est de répondre « on compare $A$ et $B$ » sans
dire quand. Sans instant d'échantillonnage, la comparaison ne veut rien dire : $A$ et $B$ prennent les
quatre combinaisons dans les deux sens de rotation. Ce qui distingue une réponse complète, c'est :
(i) l'instant de mesure (front montant de $A$, ou transition entre états), (ii) le fait qu'un seul des
deux signaux ne suffit pas — avec $A$ seul on compte, mais on ne sait pas dans quel sens, ce qui
est rédhibitoire pour un asservissement de position. Un chronogramme, même à main levée, vaut ici
plusieurs lignes de texte.

**Question 1.3**

**Stratégie.** Décrire d'abord la physique (force de Lorentz sur les porteurs, tension de Hall transverse), puis la mise en œuvre capteur : aimant multipolaire solidaire de l'arbre, comparateur à
hystérésis en sortie.

**Rédaction.** Principe physique. On considère une plaquette conductrice ou semi-conductrice,
d'épaisseur $e$ suivant $\vec{z}$ et de largeur $\ell$ suivant $\vec{y}$, parcourue par un courant $I$ dirigé suivant $\vec{x}$, et
plongée dans un champ magnétique $B\vec = B \vec{z}$ perpendiculaire à la plaquette. Les porteurs de charge
(densité volumique $n$, charge $q$) se déplacent à la vitesse d'ensemble $\vec{v} = v \vec{x}$ et subissent la force de
Lorentz magnétique
$F\vec = q\vec{v} \wedge B\vec = q v B (\vec{x} \wedge \vec{z}) = -q v B \vec{y}.$

Ils sont donc déviés vers l'une des faces latérales, où ils s'accumulent; la face opposée se charge du
signe contraire. Cette séparation crée un champ électrique transverse $E\vec_{H} = E_{H} \vec{y}$ qui croît jusqu'à
équilibrer la force magnétique. Le régime permanent est atteint quand $qE_{H} = qvB$, soit $E_{H} = vB$,
d'où une différence de potentiel mesurable entre les deux faces, la tension de Hall :

$U_{H} = \ell E_{H} = \ell v B = \frac{I B}{nq e} = R_{H} \frac{I B}{e}$

en utilisant $I = nq v \ell e$ et en posant $R_{H} = 1/(nq)$ (constante de Hall). Cette tension est proportionnelle au champ magnétique appliqué, à courant d'alimentation constant : le capteur est un capteur
de champ, linéaire et sans contact.

$B\vec$ entrant ( $\otimes$), perpendiculaire à la plaquette
$+++$

$I I$
$U_{H}$
$\vec{y}$
$- - -$

$\vec{x} F\vec = q\vec{v} \wedge B\vec$ dévie les porteurs vers une face

Détection du passage d'un aimant. Le rotor du codeur porte un disque aimanté multipolaire :
$N = 64$ paires de pôles Nord/Sud réparties régulièrement sur la circonférence. Le capteur, fixe,
voit donc, lorsque l'arbre tourne, un champ axial dont le signe alterne à chaque passage de pôle :
$B(t)$ est une fonction quasi sinusoïdale de période angulaire $360^{\circ}/64$. La tension de Hall reproduit
cette alternance. Un étage électronique intégré (amplificateur + comparateur à hystérésis, de type
trigger de Schmitt) transforme ce signal analogique en un créneau logique compatible TTL/CMOS :
niveau haut tant que le pôle Nord est en face, niveau bas pour le pôle Sud. On obtient bien $N = 64$
impulsions carrées par tour. Deux capteurs décalés d'un quart de pas polaire fournissent $A$ et $B$ en
quadrature; un troisième capteur, en regard d'un aimant unique de repérage, fournit l'Index. $\square$

**Commentaire du correcteur.** Le piège est de confondre effet Hall et induction (loi de Faraday).
Un capteur inductif ne délivre un signal que si le champ varie : sa sortie s'annule à l'arrêt et son
amplitude dépend de la vitesse. L'effet Hall, lui, mesure le champ lui-même : le capteur fonctionne
encore à vitesse nulle, ce qui est indispensable pour un asservissement de position qui doit tenir une
consigne à l'arrêt. Mentionner cet avantage, et la nécessité du trigger de Schmitt (sans lui, le bruit
produit des fronts parasites au voisinage du basculement), est ce qui distingue une réponse complète
d'une réponse simplement correcte.

**Question 1.4**

rcéodmu **S** pc **t** tt **r** ae **a** ug **t** er **é**. **g** ( $\div$ **ie** $3$**.** $0$)R,evmiso-nétcerroula( $\times$ ch $p$ a)î.neLacinréésmolauttiqioune edsatnsleledéspelnascecmodeneutrco $\rightarrow$ rrevséproinnd:anqtuaàdruanturfreon( $\times$ t $4$ d)e,

**Rédaction.** Le codeur IEF3-64 délivre $N = 64$ impulsions par tour sur chaque voie. Les voies
$A$ et $B$ étant en quadrature, une période comporte quatre fronts distincts (montant de $A$, montant

de $B$, descendant de $A$, descendant de $B$), tous exploitables par un décodeur $\times4$. Le nombre de
positions discernables par tour moteur vaut donc
$n_{pos} = 4N = 4 \times 64 = 256$ fronts/tour moteur$, \Delta\theta_{m} = \frac{360^{\circ}}{256} = 1,406^{\circ}.$

Le codeur est monté en amont du réducteur, sur l'arbre moteur : un tour de vis correspond à $k = 30$
tours moteur, soit $30 \times 256 = 7680$ fronts. Enfin, la vis IGUS DST-LS-10X12 a un pas $p = 12$
mm : un tour de vis fait avancer l'écrou — donc la tige du vérin — de 12 mm. La résolution en
déplacement s'écrit

$\Delta x = \frac{p}{4N k} = \frac{12}{4 \times 64 \times 30} = \frac{12}{7680} = 1,5625 \times 10^{-3}$ mm$,$

$\frac{\Delta x = 1,5625 \mu m \approx 1,6 \mu m}{m, 64000 points de mesure su}$
soit, rapporté à la course de 100 m r la course complète. $\square$

**Commentaire du correcteur.** Trois pièges se cumulent ici, et chacun fait perdre un facteur.
— Oublier la quadrature : l'énoncé la rappelle explicitement (« sachant que les canaux A et B sont
en quadrature de phase »), c'est donc que le facteur 4 est attendu. Sans lui on trouve $6,25 \mu$ m.
— Oublier le réducteur : le codeur est solidaire du moteur, pas de la vis; sans le facteur 30 on trouve
$46,9 \mu$ m.
— Confondre pas et diamètre : dans la référence DST-LS-10X12, 10 est le diamètre et 12 le pas —
c'est une vis à filet à grand pas (technologie dryspin), donc $p > d$, ce qui surprend et fait parfois
écrire $p = 10$.
Enfin, la nuance qui distingue une excellente copie : résolution $/=$ précision. La résolution calculée
est un pas de quantification; la précision réelle est limitée par le jeu angulaire du réducteur, par le
jeu axial de l'écrou et par la précision typique du codeur ( $0,5^{\circ}$ mécaniques d'après le DR IV, soit
$0,5/360\times12/30 \approx 0,55 \mu$ m ramenés au vérin). Annoncer $1,6 \mu$ m comme précision de positionnement
serait abusif.

**Question 1.5**

**Stratégie.** Calculer la vitesse de sortie du réducteur, en déduire la vitesse de translation par le
pas de la vis, puis diviser la course par cette vitesse.
**Rédaction.** La vitesse de rotation en sortie du réducteur vaut
$N_{v} = \frac{N_{m}}{k} = \frac{1000}{30} = 33,33$ tr/min$.$

La vis étant en liaison hélicoïdale avec l'écrou, un tour de vis produit une translation relative égale
au pas $p$, d'où la vitesse de sortie de tige

$V = N_{v} \times p = 33,33 \times 12 = 400$ mm/min $= 6,67$ mm/s$.$

Pour une course $c = 100$ mm parcourue à vitesse constante (on néglige les phases d'accélération et
de décélération, très brèves devant la durée totale) :

$t_{v} = \frac{c}{V} = \frac{100}{6,67} =\Rightarrow t_{v} = 15$ s

$\square$

**Commentaire du correcteur.** La question paraît triviale et l'est presque : le seul piège est
l'homogénéité des unités (mm/min contre mm/s). Il faut toutefois écrire l'hypothèse de vitesse
constante : un moteur brushless piloté en position suit un profil trapézoïdal de vitesse, et négliger
les rampes est une approximation, pas une évidence. La copie qui pose $t_{v} = c/V$ sans un mot
d'hypothèse répond juste; celle qui justifie que les rampes sont négligeables devant 15 s répond bien.

**Question 1.6**

**Stratégie.** Reconstituer la durée d'un cycle complet à partir du diagramme d'états du document
ressource V, en tenant compte du parallélisme (barres de synchronisation) qui impose de prendre le
maximum des branches et non leur somme, puis compter le nombre de cycles par heure.
**Rédaction.** Le diagramme d'états du DR V décrit une avance élémentaire. En notant $t_{v} = 15$
s (Q1.5) la durée d'une manœuvre des vérins de vertèbre, la séquence est :

Étape Nature Durée

Repliement des bras AV séquentiel $3$ s
Déploiement des vérins de vertèbre séquentiel $t_{v} = 15$ s
Déploiement des bras AV séquentiel $7$ s

fourche : branche 1 « contrôle d'appui des bras AV » $\Vert$ branche 2 :
Repliement des bras AR branche 2 $3$ s
Repliement des vérins de vertèbre branche 2 $t_{v} = 15$ s
Déploiement des bras AR branche 2 $7$ s
durée de la fourche $= max($ contrôle$, 3 + 15 + 7) 25$ s

fourche : « contrôle d'appui des bras AR » $\Vert$ « prise de vues » $10$ s

**Total** $60$ **s**

Le contrôle d'appui des bras, exécuté en parallèle et non chiffré au DR V, est supposé plus court
que la branche avec laquelle il est synchronisé : il n'intervient donc pas dans le chemin critique.
Pendant un cycle, la vertèbre s'allonge de 100 mm en poussant le module avant, puis se raccourcit
de 100 mm en tirant le module arrière : le robot progresse donc de $c = 100$ mm par cycle. En une
heure :

$n_{cycles} = \frac{3600}{60} = 60, D = 60 \times 100 = 6000$ mm $=\Rightarrow D = 6$ m/h

$\square$

**Commentaire du correcteur.** Deux pièges, l'un de méthode, l'autre d'interprétation. De méthode : le diagramme d'états comporte deux barres de synchronisation (fourche / jonction); sommer
les neuf activités donne 60 s + le contrôle d'appui et fausse le résultat dès que le contrôle d'appui est
chiffré. Il faut lire le diagramme comme un graphe et prendre le chemin critique. D'interprétation :
le document ressource I annonce « 0,1 m/s, soit 360 m/h ». Le rapprochement s'impose et vaut des
points : 6 m/h, c'est 60 fois moins. Il n'y a pas d'erreur — les 360 m/h correspondent à la locomotion
hybride « porté par le courant » avec un flux à 0,3 m/s, tandis que 6 m/h est la performance en
mode automoteur pur, à contre-courant ou à l'arrêt du flux. Signaler cet écart, et l'expliquer, est
exactement le genre de recul attendu d'un candidat de PT. On peut ajouter que les durées du DR
V sont données « pour une canalisation de 300 mm » : en conduite plus étroite, le déploiement des
bras est plus court et le cycle légèrement plus rapide.

**Question 1.7**

**Stratégie.** Faire un raisonnement géométrique de fermeture, en déplacement fini et non en vitesse : si les deux points d'attache sur la platine sont guidés en translation sur deux droites parallèles
distantes de $e$, et si la platine est rigide, la distance entre ces deux points est simultanément imposée
à $e$ par le guidage et à $P_{1}P_{2}$ par la platine.
**Rédaction.** Supposons les deux vérins reliés directement à la platine par deux liaisons pivot
d'axes parallèles à $\vec{z}$, aux points $P_{1}$ et $P_{2}$. Chaque vérin ne possède, par rapport à la vertèbre,
qu'une translation suivant $\vec{x}$ : le point $P_{i}$ décrit donc la droite $\mathcal{D}_{i}$ parallèle à $\vec{x}$ et d'ordonnée $y_{i}$ fixe.

Nd'oattotancsh $e$ e, $=$ im $y_{2}$ p$-$ os $yé_{1}$ e lp'eanrtlraaxpel,atiminpeo(scéorppasr rlaigvideer)t.èbre, et $L = \Vert-P-_{1}-P\rightarrow_{2}\Vert$ la distance entre les deux points

projSeictlaiopnlaetsitniedetonutirqnueemd'eunntaénggallee $\theta$ à a $e$ u. tOonuradbeou $\vec{z}$ t,itlaàprojection de $-P-_{1}-P\rightarrow_{2}$ sur $\vec{y}$ vaut $Lcos\theta$. Or cette

$Lcos\theta = e = L ($ car $\theta = 0$ est possible$) =\Rightarrow cos\theta = 1 =\Rightarrow \theta = 0.$

Avec deux pivots directs, la platine ne peut plus tourner : la mobilité d'orientation
est perdue, le mécanisme est bloqué en rotation.

Autrement dit, les deux vérins ne peuvent plus être pilotés indépendamment : imposer $x_{1} /= x_{2}$
revient à imposer un allongement de la platine, ce qui est impossible. Le mécanisme est arc-bouté;
en pratique il se met en contrainte et détériore les liaisons.

$Lcos\theta /= e$ : impossible $\Delta y$ absorbé par le coulisseau
$P_{2} P\prime P_{2}$
$2\mathcal{D}2$ rail $\mathcal{D}2$

$e$ platine

$\prime \mathcal{D}_{1} \mathcal{D}_{1}$
$P_{1} P_{1} P_{1}$

(a) deux pivots directs $\Rightarrow$ rotation impossible (b) avec coulisseau en glissière $\Rightarrow$ rotation possible

La solution retenue consiste donc à interposer, entre le vérin 2 et la platine, un coulisseau en
liaison glissière de direction $\vec{y}$ avec la platine (rails et patins IGUS) : le point d'attache du vérin 2 peut
alors se déplacer suivant $\vec{y}$ dans le repère de la platine, exactement de la quantité $\Delta y = e - Lcos\theta$
nécessaire pour que la fermeture géométrique soit satisfaite quel que soit $\theta$. Les deux courses $x_{1}$ et
$x_{2}$ redeviennent indépendantes et pilotent respectivement la translation et l'orientation du module.
$\square$

**Commentaire du correcteur.** La question demande explicitement un schéma : une réponse
purement verbale est plafonnée. L'erreur de raisonnement la plus fréquente consiste à faire une étude
en vitesses (torseurs cinématiques au premier ordre) : elle conclut à tort qu'une mobilité de rotation
subsiste, car la configuration $\theta = 0$ est une singularité du mécanisme, où la mobilité apparente du
premier ordre n'est pas une mobilité finie. C'est un beau contre-exemple à connaître. La deuxième
erreur est de répondre « parce que ce serait hyperstatique » : l'hyperstatisme n'interdit pas le
mouvement, il impose des efforts internes; ici, c'est bien le mouvement qui est interdit. Le mot-clé
attendu est fermeture géométrique.

**Question 1.8**

**Stratégie.** Établir d'abord le graphe de structure du schéma cinématique (DR VI), puis identifier
les mobilités comme les mouvements indépendants effectivement réalisables, en séparant mobilités
utiles et mobilités internes.
**Rédaction.** Le schéma cinématique du DR VI, complété par le dispositif de rotation axiale, fait
intervenir six classes d'équivalence :

**1 : vérin 1 4 : platine**

**pivot** $\vec{z}$
$1 4$
**ière** $\vec{x}$ **pivot**
**gliss** $\vec{x}$

$0$ **glissière** $\vec{y} 5$

**0 : vertèbre glissi 5 : module**
**ère** $\vec{x}$
**(bâti de l'étude) (bloc de rotation)**
$2 p_{ivot} \vec{z} 3$

**2 : vérin 2 3 : coulisseau**

Le graphe possède $L = 6$ liaisons et $N = 6$ classes, donc $\gamma = L - N + 1 = 1$ cycle indépendant
(la boucle $0-1-4-3-2-0$; la liaison $4-5$ est une branche pendante). Les trois mobilités s'identifient
alors sans calcul, en les associant à leurs actionneurs :

$m_{1} :$ translation de la platine 4 (et du module 5) suivant $\vec{x}$ par rapport à la vertèbre
— obtenue par sortie identique des deux vérins ( $x_{1} = x_{2}$);
$m_{2} :$ rotation de la platine 4 autour de $\vec{z}$ par rapport à la vertèbre
— obtenue par sortie différentielle des deux vérins ( $x_{1} /= x_{2}$);
$m_{3} :$ rotation du module 5 autour de $\vec{x}$ par rapport à la platine 4
— pilotée par le moteur brushless du dispositif de rotation axiale.

Ces trois mobilités sont **utiles** : chacune est associée à un actionneur (vérin 1, vérin 2, moteur
de rotation axiale) et à une fonction du cahier des charges — respectivement avancer, orienter le
module dans le plan de la courbure, changer le plan de courbure. Il n'y a aucune mobilité interne :
le déplacement du coulisseau suivant $\vec{y}$ n'est pas libre, il est entièrement déterminé par $x_{1}$ et $x_{2}$ via
la fermeture géométrique établie en Q1.7. $\square$

**Commentaire du correcteur.** La question ne demande pas de calculer $m$ — l'énoncé le donne
— mais de l'identifier, c'est-à-dire de nommer physiquement chaque degré de liberté et de dire par
quoi il est piloté. Le piège consiste à compter la translation du coulisseau comme une quatrième
mobilité, ou à la présenter comme une mobilité interne : elle n'est ni l'une ni l'autre, puisqu'elle est
liée aux autres paramètres. Le second piège est d'oublier la rotation autour de $\vec{x}$, qui n'apparaît que
sur la partie droite du schéma du DR VI (le petit cylindre rouge vers le module) et dont le DR II
rappelle l'existence (« les deux modules sont équipés chacun d'un dispositif de rotation axiale »).
Sans elle on ne trouve que deux mobilités et l'énoncé devient incohérent — ce qui est justement le
signal qu'il ne faut pas ignorer.

**Question 1.9**

**Stratégie.** Appliquer la relation de mobilité et d'hyperstatisme sur l'unique cycle indépendant :
$m - h = I_{c} - E_{c}$ avec $E_{c} = 6\gamma$ et $I_{c}$ le nombre d'inconnues cinématiques. Vérifier ensuite le résultat
en écrivant la fermeture cinématique, ce qui identifie quelles composantes sont hyperstatiques —
information indispensable pour Q1.10.
**Rédaction.** Bilan global. Le nombre d'inconnues cinématiques est la somme des degrés de liberté
des liaisons : cinq liaisons à 1 degré de liberté dans le cycle, plus la liaison pivot pendante, soit

$I_{c} = 1 + 1 + 1 + 1 + 1 + 1 = 6, E_{c} = 6\gamma = 6 \times 1 = 6.$

La relation générale $m - h = I_{c} - E_{c}$ donne, avec $m = 3$ :

$h = m - I_{c} + E_{c} = 3 - 6 + 6 =\Rightarrow h = 3$

Vérification et identification des inconnues hyperstatiques. Écrivons la fermeture cinématique sur la
boucle $0 \rightarrow 1 \rightarrow 4 \rightarrow 3 \rightarrow 2 \rightarrow 0$, en un point $O$ quelconque :

$\{\mathcal{V}_{1/0}\}+\{\mathcal{V}_{4/1}\}+\{\mathcal{V}_{3/4}\}+\{\mathcal{V}_{2/3}\}+\{\mathcal{V}_{0/2}\} = \{0\}.$
$\{_{u}\}_{1}\{_{\vec{x}} \} \{_{\omega}\}_{1}\{_{\vec{z}} \} \{ v\}\{_{\vec{y}} \} \{_{\omega}\}_{2}\{_{\vec{z}} \} \{_{-}\}_{u}\{_{2 \vec{x}}\}$

— Composantes de rotation : suivant $\vec{x}$ et $\vec{y}$, tous les termes sont nuls — les équations $0 = 0$ ne
renseignent rien. Suivant $\vec{z}$ : $\omega_{1} + \omega_{2} = 0$ (1 équation utile).
— Cdoonmcpdoesuaxntéeqsudaetiotrnasnusltailteiosn(su: ilveasnptr $\vec{x}$ odeuti $\vec{y}$ ts) $\omega$ et $\vec{z}$, s $\wedge$ ui$-O$ v$-$ a $\rightarrow P$ nta $\vec{z}$ p,pla'érqtiueantnioennt $0$ a $=$ u $0$ p.lan $(\vec{x},\vec{y})$. On obtient

cycle
Le rang du système est donc $r_{c} = 3$, d'où $m = Ic - r_{c} = 5 - 3 = 2$ pour le cycle, plus la mobilité
de la branche pendante : $m = 3 \checkmark$; et $h = E_{c} - r_{c} = 6 - 3 = 3 \checkmark$.

Les trois inconnues statiques surabondantes sont donc portées par les trois équations inutilisées :

hyperstatisme de degré $3 :$ rotations autour de $\vec{x}$ et $\vec{y},$ et translation suivant $\vec{z}.$

Physiquement : le mécanisme est un mécanisme plan $(\vec{x},\vec{y})$ réalisé avec des liaisons spatiales; les
cinq liaisons imposent chacune l'orientation autour de $\vec{x}$ et $\vec{y}$ et la position suivant $\vec{z}$, alors qu'une
seule suffirait. Cela exige un parallélisme rigoureux des axes des deux pivots et des directions de
glissement, faute de quoi des efforts internes apparaissent et le mécanisme se coince. $\square$

**Commentaire du correcteur.** L'erreur la plus coûteuse est de se tromper sur le nombre de
cycles : compter $\gamma = 2$ (en croyant que la branche vers le module ferme une boucle) donne $E_{c} = 12$
et $h = 9$, absurde. La règle est mécanique : $\gamma = L-N +1$ avec $N$ le nombre de classes d'équivalence
y compris le bâti. Second point : la question dit « en déduire », donc le calcul littéral suffit; mais
faire en plus la fermeture cinématique n'est pas du zèle — c'est ce qui permet de répondre à Q1.10,
qui demande précisément quels degrés de liberté ajouter. Une copie qui donne $h = 3$ sans dire de
quoi est hyperstatique se retrouvera bloquée à la question suivante.

**Question 1.10**

**Stratégie.** Rendre isostatique en libérant, sur une seule liaison, exactement les trois composantes
surabondantes identifiées en Q1.9, puis reconnaître la liaison normalisée correspondante.
**Rédaction.** La liaison à modifier est la glissière de direction $\vec{y}$ qui relie le coulisseau à la platine
— c'est-à-dire la liaison du sous-ensemble « coulisseau + vérin 2 » avec la platine, réalisée par les
deux rails et les deux patins IGUS. Son unique degré de liberté est actuellement $T_{y}$. D'après Q1.9,
il faut lui ajouter :

$T_{z}$ (translation suivant $\vec{z}), R_{x}$ (rotation autour de $\vec{x}), R_{y}$ (rotation autour de $\vec{y})$

La liaison recherchée possède donc les quatre degrés de liberté $\{T_{y}, T_{z}, R_{x}, R_{y}\}$ : deux translations
dans le plan $(\vec{y},\vec{z})$ et deux rotations, l'une autour de la normale $\vec{x}$ à ce plan, l'autre autour de la
direction $\vec{y}$. C'est exactement la définition de la

liaison linéaire rectiligne (contact cylindre-plan), à 4 degrés de liberté.

Ses caractéristiques :
— **normale de contact** : $\vec{x}$ (direction du seul effort transmissible en translation);
— **direction de la ligne de contact** : $\vec{y}$, confondue avec la direction de glissement;
— **degrés de liberté** : $T_{y}$, $T_{z}$, $R_{x}$, $R_{y}$ — soit 4;
— **degrés de liaison** : $T_{x}$ et $R_{z}$ — soit 2 : la liaison transmet une résultante suivant $\vec{x}$ et un
moment suivant $\vec{z}$ ;

— **réalisation** : le contact doit se réduire à une ligne et non à deux plans. Concrètement, on
conserve un seul rail complet (ou l'on restreint le contact du second à une portée linéique) : c'est
précisément ce que demande la question 1.11.
Vérification : le nouveau bilan donne $I_{c} = 1+1+1+1+4+1 = 9$, $E_{c} = 6$, donc $m-h = 9-6 = 3$;
comme $m = 3$ (les mobilités physiques sont inchangées), on obtient bien $h = 0$. $\square$

**Commentaire du correcteur.** Deux difficultés. D'abord, l'énoncé écrit « la liaison glissière
entre le coulisseau et le vérin 2 », alors que le DR VI place une liaison pivot entre le vérin 2 et le
coulisseau, et la glissière entre le coulisseau et la platine ; c'est cette dernière qu'il faut modifier. Un
candidat rigoureux signale l'ambiguïté sur sa copie (l'énoncé l'y invite d'ailleurs explicitement en
préambule) et poursuit — c'est ce qui est fait ici. Ensuite, le piège classique consiste à répondre «
pivot glissant » (qui n'ajoute que $R_{x}$, insuffisant, $h$ reste égal à 2) ou « appui plan » (dont les degrés
de liberté $T_{y},T_{z},R_{x}$ ne comprennent pas $R_{y}$ et qui laisse $h = 1$). La seule façon de ne pas se tromper
est de partir des équations non utilisées de la fermeture cinématique, pas d'essayer les liaisons du
formulaire au hasard. Enfin, il faut « préciser ses caractéristiques » : une liaison linéaire rectiligne
n'est définie que par la donnée de sa normale et de la direction de sa ligne de contact.

**Question 1.11**

**Stratégie.** Traduire le résultat de Q1.10 en géométrie : dessiner, dans les deux coupes, des
portées de mise en position restreintes de façon que l'ensemble rail/patin réalise une mise en position
isostatique, et non deux appuis plans redondants.
**Rédaction.** Le sous-ensemble comporte deux rails vissés sur la platine et deux patins vissés sur
le coulisseau. Si les quatre pièces portaient sur des surfaces planes larges, la mise en position serait
quadruplement redondante (deux appuis plans + deux orientations latérales). On applique donc la
règle : une surface, une fonction.
Mise en position des rails sur la platine (coupe B-B, plan contenant les deux rails) :
— la platine reçoit **deux bossages usinés coplanaires** (appui plan de normale $\vec{x}$), de largeur
réduite à celle de la semelle du rail : ils constituent la référence primaire;
— **un seul** des deux bossages porte un **épaulement latéral** (butée suivant $\vec{y}$ ou $\vec{z}$ selon le repérage
choisi), qui oriente le premier rail : référence secondaire (contact linéique);
— le second rail n'est positionné latéralement que par ses vis (trous de passage avec jeu), voire par
une butée ponctuelle : référence tertiaire. Son alignement est réalisé au montage, rail no 1 servant
de gabarit.
Mise en position des patins sur le coulisseau (coupe A-A) : même logique, symétrique. Le coulisseau reçoit deux plans usinés (appui plan de normale $\vec{x}$), un seul épaulement d'orientation, et des
trous taraudés pour les vis CHC à tête courte. Tout le reste de la matière est dégagé (retrait de 0,5
à 1 mm) afin de garantir qu'aucun contact parasite ne vienne surcontraindre l'assemblage.

**Coupe A-A** — coulisseau / patins **Coupe B-B** — rails / platine

rail 2 : trous de passage avec jeu,
aucune butée latérale $\Rightarrow$ contact linéique
coulisseau
butée dégagement
rail 1 rail 2
patin patin butée latérale (1 seule)
rail rail

platine platine

(Les traits forts rouges figurent les surfaces fonctionnelles de mise en position à surligner sur le
cahier réponse.) $\square$

**Commentaire du correcteur.** La question est graphique et se joue sur trois points. Un : ne
pas dessiner des surfaces de contact continues sur toute la largeur de la platine et du coulisseau —
c'est précisément ce que l'énoncé interdit (« les surfaces de mise en position doivent être restreintes
afin de prendre en considération l'hyperstatisme »). Deux : ne surligner que les surfaces de mise
en position, pas les surfaces de serrage (portées de tête de vis) ni les surfaces libres; confondre les
deux est l'erreur la plus répandue. Trois : respecter la règle du tracé — un bossage doit émerger
de la matière avec un rayon de raccordement ou un dégagement d'usinage, faute de quoi la surface
n'est pas réalisable proprement en fraisage. Les vis CHC à tête courte, mentionnées par l'énoncé,
imposent en outre un lamage suffisant : leur hauteur de tête réduite est justement ce qui permet de
loger la vis dans l'épaisseur du rail.

**Question 1.12**

**Stratégie.** Lire les deux points extrêmes de la loi entrée-sortie du DR VIII, ajouter l'épaisseur
du patin, doubler pour passer du rayon au diamètre, puis comparer aux trois diamètres proposés.
**Rédaction.** Le document ressource VIII définit $\rho$ comme la distance entre le support du patin
et le centre des couronnes; le patin, d'épaisseur $\delta = 27$ mm, vient s'ajouter radialement à l'extérieur.
Le diamètre hors-tout de la cassette de bras vaut donc

$D = 2(\rho + \delta).$

La loi $\rho(\alpha)$ est décroissante : le rayon est maximal pour $\alpha = 7,5^{\circ}$ ( $\rho = 114,806$ mm, bras déployés)
et minimal pour $\alpha = 42^{\circ}$ ( $\rho = 54,1587$ mm, bras repliés). D'où

$D_{min} = 2(54,1587 + 27) = 162,3$ mm$, D_{max} = 2(114,806 + 27) = 283,6$ mm$.$

$D_{min} = 162,3$ mm $; D_{max} = 283,6$ mm

cassette de bras (3 bras à $120^{\circ}$)

$\delta = 27$

$\rho$

$D = 2(\rho + \delta)$

Compatibilité avec les canalisations.
— **150 mm** : impossible. Même bras entièrement repliés, l'encombrement $D_{min} = 162,3$ mm dépasse
le diamètre intérieur de la conduite : le robot ne peut matériellement pas y être introduit.
— **200 mm** : possible, car $D_{min} = 162,3 \leq 200 \leq D_{max} = 283,6$. Les bras se déploient jusqu'à
$\rho = 100 - 27 = 73$ mm, soit $\alpha \approx 34^{\circ}$ d'après la loi E/S : on reste dans la plage de la courbe.
— **250 mm** : possible, avec $\rho = 125-27 = 98$ mm, soit $\alpha \approx 21^{\circ}$ ; l'appui est obtenu confortablement,
loin des deux butées de la loi E/S.

Cette version : non pour $150$ mm$,$ oui pour $200$ et $250$ mm$.$
$\square$

**Commentaire du correcteur.** Le piège numéro un est d'oublier l'épaisseur du patin, ou de ne
l'ajouter qu'une fois : on trouve alors $D_{min} = 108$ mm et $D_{max} = 230$ mm et l'on conclut, à tort, que
le robot passe en 150 mm et ne passe pas en 250 mm — c'est-à-dire l'inverse de la réalité. Le second
piège est de croire que $\alpha$ croissant déploie les bras : la loi est décroissante, $\alpha = 42^{\circ}$ correspond aux
bras repliés. Il faut le dire explicitement, car toute la question 1.14 en dépend. Enfin, la formulation
de l'énoncé — « cette version du robot » — est un indice à relever : le DR I annonce des conduites
de 250 et 300 mm, or $D_{max} = 283,6 < 300$ mm; il existe donc une autre version de cassette pour le
300 mm. Signaler cette limite est un vrai plus, et non une contradiction à dénoncer.

**Question 1.13**

**Stratégie.** Repérer que tous les arbres intermédiaires sont en liaison pivot avec le bâti (symboles
de liaison au bâti sur le DR IX) : le train n'a pas de porte-satellite mobile, c'est donc un train à
axes fixes, dont on obtient le rapport par la règle du produit des $-Z_{menante}/Z_{menée}$, avec un signe $+$
pour chaque engrènement intérieur.
**Rédaction.** La lecture du DR IX conduit à la structure suivante :

$t_{.} Z3$ **couronne 1**
**in**

$t_{.} Z_{2}$
**ex**
**arbre d'entrée** $Z1$ **même arbre**
$Z_{7}$
$Z_{4}$
**ext int.**
**.**
$Z_{5 même} a_{rbre}Z_{6}$
**couronne 2**

Les roues $Z_{3}$ et $Z_{7}$ sont les dentures intérieures des deux couronnes; on vérifie la cohérence géométrique du montage : $Z_{3} = Z_{1} + 2Z_{2} = 15 + 60 = 75 \checkmark$, et l'entraxe de l'arbre porte- $Z_{2}/Z_{4}$ vaut
$(Z_{1} + Z_{2})/2 = 22,5$ modules, égal à $(Z_{7} - Z_{6})/2 = (75 - 30)/2 = 22,5$ modules, entraxe de l'arbre
porte- $Z_{5}/Z_{6}$ — ce qui confirme la remarque de l'énoncé selon laquelle les axes de 5 et 6 ne sont pas
dans le plan de la figure 1.
Couronne 1 (premier étage). Deux engrènements en série, l'un extérieur, l'autre intérieur :

$\frac{\omega_{2}}{\omega_{e}} = -\frac{Z_{1}}{Z_{2}} = -\frac{15}{30} = -\frac{1}{2}, \frac{\omega_{c1}}{\omega_{2}} = +\frac{Z_{2}}{Z_{3}} = +\frac{30}{75} = +\frac{2}{5},$

$r_{1} = \frac{\omega_{c1}}{\omega_{e}} = \bigl(-\frac{1}{2}\bigr) \times \frac{2}{5} = -\frac{1}{5} = -\frac{Z_{1}}{Z_{3}}.$

Couronne 2 (second étage). Trois engrènements, dont un seul intérieur :

$r_{2} = \frac{\omega_{c2}}{\omega_{e}} = \bigl(-\frac{Z_{1}}{Z_{2}}\bigr)\times \bigl(-\frac{Z_{4}}{Z_{5}}\bigr) \times \bigl(+\frac{Z_{6}}{Z_{7}}\bigr) = +\frac{1}{5}.$

$\{ -\}_{1}\{_{/2} \} -\{_{9/}\}_{9}\{_{=-}\}_{1} +_{3}\{_{0/7}\}_{5}\{_{=+}\}_{2/5}$

$r_{1} = \frac{\omega_{c1}}{\omega_{e}} = -\frac{1}{5} = -0,2 ; r_{2} = \frac{\omega_{c2}}{\omega_{e}} = +\frac{1}{5} = +0,2$

Interprétation. Les deux rapports ont le même module et des signes opposés : les deux couronnes
tournent à la même vitesse angulaire, en sens contraires. C'est exactement la condition annoncée
par l'énoncé (« la mise en rotation des couronnes dans des sens opposés permet le mouvement
de translation du patin »). Le résultat garantit donc bien le déploiement des bras, et l'égalité des
modules garantit en outre la symétrie du pantographe : le patin se déplace radialement, sans dérive
angulaire, et reste parallèle à la paroi. Enfin, la roue $Z_{5} = Z_{4} = 9$ n'est qu'une roue « folle » : elle
ne modifie pas le module du rapport, elle sert uniquement à inverser le sens — c'est elle qui crée
l'opposition des deux couronnes. $\square$

**Commentaire du correcteur.** Trois pièges de niveau croissant. Un : traiter le mécanisme
comme un train épicycloïdal avec la formule de Willis alors que tous les axes sont fixes (les symboles
de liaison au bâti sont dessinés sous chaque arbre du DR IX); la formule de Willis appliquée sans
porte-satellite conduit à des rapports faux. Le mot « épicycloïdal » de l'énoncé désigne ici l'architecture concentrique, pas un train à porte-satellite mobile. Deux : oublier que les engrènements avec $Z_{3}$
et $Z_{7}$ sont intérieurs, donc sans changement de signe; en les comptant comme extérieurs on trouve
$r_{1} = r_{2}$, les deux couronnes tournent dans le même sens et l'on conclut à tort que les bras ne se
déploient pas. Trois : oublier de conclure. La question comporte deux volets, « calculer » et « les
résultats permettent-ils d'assurer le déploiement? ». Répondre « oui, car les signes sont opposés »
psueffiutt,emnfianisvaéjroiufiteerrl'lo'arrdgruemdeengtrdaendsyemurét:rlieer(a $\vert rp_{1}$ p $\vert$ o $=$ rt $\vert rd_{2}$ e $\vert$)réedstuccetioqnuigdloisbtainlgvuaeuutn $1$ e $96$ ré $\times$ po $5$ n $=$ se $9$ co $8$ m $0$,pcloèhteé.reOnnt

avec un déploiement lent et fortement démultiplié, capable de plaquer les patins contre la paroi sous
20 bars.

**Question 1.14**

**Stratégie.** Trois étapes : (i) déterminer la rotation $\Delta\alpha$ à réaliser à partir de la loi E/S pour une
conduite de 250 mm, (ii) en déduire la rotation $\Delta\theta$ de chaque couronne, (iii) diviser par la vitesse
angulaire des couronnes issue de Q1.13.
**Rédaction.** (i) Angles extrêmes. Bras repliés : $\alpha_{i} = 42^{\circ}$ ( $\rho = 54,16$ mm). En appui dans une
conduite de 250 mm, il faut $\rho_{f} = \frac{250}{2} - \delta = 125 - 27 = 98$ mm. La lecture de la courbe du DR VIII
pour $\rho = 98$ mm donne
$\alpha_{f} \approx 21^{\circ}.$

La rotation à effectuer sur l'angle d'ouverture est donc $\Delta\alpha = 42 - 21 = 21^{\circ}$.

(ii) Rotation de chaque couronne. $\alpha$ est l'angle du « V » formé par les deux biellettes inférieures
du pantographe, chacune articulée sur une des deux couronnes. Les couronnes tournant de $+\Delta\theta$ et
$-\Delta\theta$ (Q1.13), l'angle d'ouverture varie de $\Delta\alpha = 2\Delta\theta$, d'où

$\Delta\theta = \frac{\Delta\alpha}{2} = \frac{21}{2} = 10,5^{\circ}.$

(iii) Vitesse des couronnes et durée. Avec $N_{e} = 2$ tr/min en sortie de motoréducteur et $\vert r\vert = 1/5$ :

$N_{c} = \vert r\vert N_{e} = \frac{2}{5} = 0,4$ tr/min $= 0,4 \times 360 = 144 \circ/$ min $= 2,4 \circ/$ s$.$

$t_{d} = \frac{\Delta\theta}{N_{c}} = \frac{10,5}{2,4} =\Rightarrow t_{d} \approx 4,4$ s

Contrôle de vraisemblance. Le DR V annonce 7 s pour le déploiement des bras dans une conduite
de 300 mm : un déploiement moindre (250 mm) doit prendre moins de 7 s, ce que confirme le
résultat. Avec l'autre lecture possible de l'énoncé ( $\alpha$ interprété comme la rotation d'une couronne,
soit $\Delta\theta = 21^{\circ}$), on obtiendrait $t_{d} = 8,8$ s, supérieur aux 7 s d'un déploiement plus ample : cette
seconde lecture est donc à écarter. $\square$

**Commentaire du correcteur.** La question concentre les difficultés du sujet : elle exige une
lecture graphique, une hypothèse cinématique explicite et l'exploitation du résultat précédent. Le
piège principal est l'oubli du facteur 2 entre $\Delta\alpha$ et $\Delta\theta$ — le sujet est ambigu sur ce point, il faut
donc écrire son hypothèse et, mieux, la valider par un contrôle de vraisemblance comme ci-dessus.
Le piège secondaire est l'oubli du rapport $1/5$ : appliquer directement 2 tr/min aux couronnes donne
$t_{d} \approx 0,9$ s, incompatible avec le DR V. Enfin, toute réponse doit préciser la valeur de $\alpha_{f}$ lue sur la
courbe, avec une incertitude honnête ( $\pm1^{\circ}$ donne $\pm0,2$ s) : une lecture graphique annoncée à trois
décimales serait un contresens métrologique.
## Partie 2 : Industrialisation de la couronne

**Question 2.1**

**Stratégie.** Pour chacune des trois spécifications, remplir mentalement la « fiche GPS » du
cahier réponse dans l'ordre imposé : type de spécification, élément(s) tolérancé(s) extrait(s) du skin
model, élément(s) de référence, référence spécifiée, éléments idéaux, zone de tolérance, contraintes
d'orientation et de position.
**Rédaction.** Les trois cadres à expliciter sont, dans l'ordre : le symbole de cylindricité associé à
0,005; le symbole de battement simple (flèche inclinée) associé à 0,02 et à la référence C; le symbole
de localisation associé à $\varnothing0,02$ et au système de références A puis B.

**(a) Cylindricité 0,005 — spécification de forme.**

Type Forme (aucune référence)
Élément tolérancé unique : la surface cylindrique réelle (extraite du skin model) désignée
par la flèche
Élément(s) de référence aucun
Référence spécifiée aucune
Élément idéal composé : deux cylindres coaxiaux, de position, d'orientation et de
diamètre libres
Zone de tolérance volume compris entre ces deux cylindres coaxiaux, distants radialement de $0,005$ mm
Contraintes aucune contrainte d'orientation ni de position (la zone flotte)
Conformité la surface extraite doit être entièrement contenue dans la zone

La cylindricité englobe simultanément les défauts de circularité (ovalisation, polygonation), de rectitude de l'axe (banane) et de conicité de la surface : c'est la spécification de forme la plus sévère
applicable à un cylindre.

**(b) Battement simple 0,02 par rapport à C — spécification de battement.**

Type Battement simple (circulaire)
Élément tolérancé groupe : chaque ligne (cercle) extraite dans un plan de coupe perpendiculaire à la référence — la condition est vérifiée cercle par cercle,
pas globalement
Élément de référence unique : la surface désignée par la lettre C
Référence spécifiée simple : la droite (axe) associée à l'élément de référence C par le
critère des moindres carrés ou du cylindre circonscrit
Élément idéal composé : dans chaque plan de coupe, deux cercles concentriques,
centrés sur C
Zone de tolérance couronne circulaire de largeur radiale $0,02$ mm, dans chaque plan
perpendiculaire à C
Contraintes la zone est centrée sur la référence spécifiée C : contrainte de position
et d'orientation
Conformité en faisant tourner la pièce autour de C, l'aiguille du comparateur ne
doit pas battre de plus de $0,02$ mm pour chaque position axiale du
palpeur

Le battement simple cumule les défauts de forme (circularité) et de position (excentration) dans un
plan donné, mais n'impose rien d'un plan à l'autre : deux cercles peuvent être excentrés en sens
opposés sans violer la spécification. C'est ce qui le distingue du battement total, dont la zone est
unique pour toute la surface.

**(c) Localisation** $\varnothing0,02$ **A B — spécification de position.**

Type Position (localisation)
Élément tolérancé unique : la ligne médiane extraite (l'axe) du cylindre désigné
Éléments de référence multiples : la surface A et la surface B
Référence spécifiée système de références ordonné : A primaire, B secondaire
Élément idéal simple : un cylindre de $\varnothing0,02$ mm dont l'axe occupe la position théo-
rique exacte définie par les cotes encadrées, par rapport à A puis B
Zone de tolérance l'intérieur de ce cylindre de diamètre $0,02$ mm
Contraintes orientation et position bloquées par rapport au système A–B; l'ordre
compte : A oriente d'abord, B oriente ensuite ce qui reste libre
Conformité l'axe extrait doit être entièrement contenu dans le cylindre de tolérance

Le symbole $\varnothing$ devant la valeur est essentiel : sans lui, la zone serait une bande de largeur 0,02 mm
(tolérance dans une seule direction) et non un cylindre. $\square$

**Commentaire du correcteur.** La fiche GPS est un formulaire : chaque case non remplie est un
point perdu, et les cases les plus souvent oubliées sont « éléments idéaux » (simple / composée) et
« contraintes ». Trois pièges d'identification. Un : confondre cylindricité et circularité — le symbole
de circularité est un cercle simple, celui de cylindricité comporte les deux génératrices obliques; une
spécification de circularité n'imposerait rien à l'axe. Deux : lire le battement comme une coaxialité
— la coaxialité porte sur l'axe extrait, le battement sur la surface ; ils ne se contrôlent ni ne se
mesurent de la même façon. Trois : oublier que A et B forment un système ordonné et écrire « par
rapport à A et B » comme si les deux jouaient le même rôle. Enfin, il faut noter que la cylindricité,
spécification de forme, ne possède jamais de référence : y en ajouter une est une faute de principe.

**Question 2.2**

**Stratégie.** Décoder la cote tolérancée, puis énoncer ce que signifie l'opérateur de taille par défaut
au sens de l'ISO 14405-1, et surtout ce qu'il n'impose pas.

$+0,012$
**Rédaction.** La spécification $\varnothing63,5 -_{0,007}$ se lit :

écart supérieur $ES = +0,012$ mm$,$ écart inférieur $EI = -0,007$ mm$,$

$D_{max} = 63,5 + 0,012 = 63,512$ mm$, D_{min} = 63,5 - 0,007 = 63,493$ mm$,$

$IT = D_{max} - D_{min} = 0,019$ mm $= 19 \mu$ m$.$

L'opérateur de taille par défaut est la **taille locale à deux points** : la grandeur contrôlée est la
distance entre deux points diamétralement opposés de la surface extraite. La condition de conformité
s'écrit donc

$\forall$ couple de points diamétralement opposés $: 63,493 \leq d_{2 points} \leq 63,512$ mm

Il s'agit d'une infinité de mesures locales indépendantes, et non d'une caractéristique globale : la
spécification n'impose aucune contrainte de forme. Une pièce ovale dont tous les diamètres à deux
points restent dans l'intervalle est conforme, de même qu'une pièce en « banane ». C'est le principe d'indépendance (ISO 8015). Si l'on avait voulu lier taille et forme, il aurait fallu ajouter le
modificateur d'enveloppe OE (exigence de l'enveloppe : le cylindre au maximum de matière $\varnothing63,512$
doit rester le cylindre enveloppe), ou un modificateur de taille globale (GG, moindres carrés; GX,
maximum; GN, minimum). $\square$

**Commentaire du correcteur.** Deux erreurs guettent. La première consiste à traiter la cote
comme un ajustement normalisé (H7, g6...) : ici les écarts sont donnés directement, il n'y a rien à
chercher dans un tableau. La seconde, plus subtile et plus grave, consiste à écrire que « le diamètre
de la pièce doit être compris entre 63,493 et 63,512 » : la pièce réelle n'a pas un diamètre, elle a une
infinité de tailles locales. Cette nuance est exactement l'objet de la question (« en considérant l'opérateur de taille par défaut »), et la copie qui ne cite ni les deux points, ni le principe d'indépendance,
ne répond pas à la question posée. Ajouter que la cylindricité 0,005 vue en Q2.1 vient précisément
compléter cette cote en bornant le défaut de forme montre que l'on a compris l'articulation du dessin
de définition.

**Question 2.3**

**Stratégie.** Décomposer le symbole (état de surface avec obligation d'enlèvement de matière)
puis donner la définition intégrale de $Ra$ et les conditions par défaut de son évaluation.
**Rédaction.** Le symbole comporte le « V » de base complété par une barre horizontale : l'enlèvement de matière est obligatoire. La surface doit donc être obtenue par usinage — elle ne peut
pas être laissée brute de fonderie, de forgeage ou de fabrication additive. L'inscription « Ra 0,8 »
signifie que l'écart moyen arithmétique du profil évalué ne doit pas dépasser $0,8 \mu$ m.
Définition du paramètre : sur une longueur de base $\ell$ du profil de rugosité $z(x)$ (obtenu après
filtrage passe-haut du profil primaire à la longueur d'onde de coupure $\lambda_{c}$, et de moyenne nulle),

$Ra = \frac{1}{\ell} \int_{0}^{\ell}\vert z(x)\vert dx$

$Ra$ est donc la moyenne des valeurs absolues des ordonnées du profil par rapport à la ligne moyenne.
En pratique, la mesure est discrétisée : $Ra \simeq \frac{1}{n} \sum_{i=1}^{n} \vert z_{i}\vert$.

Conditions par défaut à préciser :
— l'absence de limite indiquée (« max ») signifie que s'applique la **règle des 16 %** : au plus 16 %
des valeurs mesurées peuvent dépasser $0,8 \mu$ m;
— pour $0,1 < Ra \leq 2 \mu$ m, la coupure par défaut est $\lambda_{c} = 0,8$ mm et la longueur d'évaluation vaut
$\ell_{n} = 5\lambda_{c} = 4$ mm;
— le filtre par défaut est le filtre gaussien (ISO 16610-21).

$z$
$Ra$ **= aire hachurée**
**ligne moyenne (en valeur absolue) /** $\ell$
$x$

**longueur de base** $\ell$

$\square$

**Commentaire du correcteur.** Le piège classique est d'oublier la valeur absolue : sans elle
l'intégrale est nulle par définition de la ligne moyenne. Le deuxième est d'oublier de commenter le
symbole lui-même : la question dit « expliciter la spécification », donc dire que la barre impose
l'enlèvement de matière — information essentielle ici, puisque la partie 2 compare justement un
processus tout-usinage à un processus fabrication additive + reprise. Le troisième est de confondre
$Ra$ avec $Rz$ (hauteur maximale du profil, moyenne des cinq plus grandes amplitudes) ou avec $Rt$.
Enfin, un bon réflexe d'ingénieur : $Ra = 0,8 \mu$ m correspond typiquement à un tournage de finition
soigné ou à une rectification — c'est cohérent avec un ajustement à 19 $\mu$ m d'intervalle de tolérance
sur le même dessin.

**Question 2.4**

**Stratégie.** Balayer les fonctions que remplit la couronne — pièce dentée, immergée, en contact
avec l'eau potable, embarquée sur un robot à flottabilité neutre, produite à quelques exemplaires —
et associer à chacune un critère de choix mesurable.
**Rédaction.** On propose six critères, classés du plus contraignant au moins contraignant.
1. **Aptitude au contact avec l'eau potable (conformité sanitaire, ACS).** C'est un critère
éliminatoire, pas d'optimisation : l'énoncé rappelle que « les matériaux constitutifs doivent se
conformer aux normes et référentiels pour le contact alimentaire ». Le matériau ne doit relarguer
ni métaux lourds, ni monomères, ni additifs, et ne doit pas favoriser le développement microbien.
2. **Résistance à la corrosion en milieu aqueux.** Le robot séjourne dans une eau chlorée, à 20
bars, éventuellement chargée en particules. Toute corrosion (généralisée, par piqûres, galvanique
avec les pièces voisines) altérerait les dentures et les portées de roulement. On exclut de fait les
alliages de magnésium et les aciers non alliés.
3. **Résistance mécanique — limite d'élasticité** $\sigma_{max}$**.** Les oreilles travaillent en flexion sous
l'effort de plaquage des patins; les dentures travaillent en pression de contact et en flexion en
pied de dent. C'est le critère quantifié dans la suite du sujet.
4. **Faible masse volumique** $\rho$**.** Le DR I impose une flottabilité neutre et l'énergie est embarquée :
toute masse gagnée sur la structure est du lest en moins et de l'autonomie en plus. Combiné au
$2/3$
critère précédent, il conduit à l'indice de performance $I_{p} = \sigma max/\rho$ des questions 2.5 à 2.7.
5. **Aptitude à la mise en œuvre (usinabilité et/ou imprimabilité).** La couronne comporte
une denture intérieure, des portées de roulement à 19 $\mu$ m d'IT et un état de surface $Ra 0,8$ :
le matériau doit être usinable en finition, et compatible avec l'un des deux procédés additifs
envisagés (fusion laser sur lit de poudre, dépôt de fil fondu).
6. **Coût global rapporté à la très petite série** (quelques unités par an), incluant le prix de la
matière, celui des consommables et l'amortissement de l'outillage. Un critère secondaire mais réel
s'y ajoute : le caractère amagnétique du matériau, souhaitable au voisinage des capteurs à effet
Hall et des centrales inertielles.
4 critères suffisants : conformité sanitaire, tenue à la corrosion, $\sigma_{max}$ élevé, $\rho$ faible.
$\square$

**Commentaire du correcteur.** L'énoncé dit « en justifiant » : un critère listé sans sa raison
d'être ne vaut rien. L'erreur la plus fréquente est de citer des critères génériques (« résistance », «
coût », « disponibilité ») sans les rattacher au contexte du robot; la copie qui écrit « faible masse
volumique parce que la flottabilité doit rester neutre » se distingue immédiatement. Second point :
il faut distinguer les critères éliminatoires (contact alimentaire, corrosion : on trie) des critères
d'optimisation (indice de performance : on classe). Cette distinction est la base de la méthode
d'Ashby, et elle sera réutilisée telle quelle en Q2.7.

**Question 2.5**

**Stratégie.** Appliquer les définitions élémentaires au modèle poutre cylindrique de rayon $r$ et de
longueur $L$ proposé au DR XI.
**Rédaction.** Masse. L'oreille est modélisée par un cylindre plein de section circulaire de rayon $r$
et de longueur $L$, de masse volumique $\rho$ :

$m = \rho V = \rho \times (\pi r^{2}) \times L =\Rightarrow m = \rho\pi r^{2} L$

(pour les trois oreilles de la couronne, il suffirait de multiplier par 3, facteur constant qui ne modifiera
pas l'optimisation).
Moment quadratique. Pour une section circulaire pleine de rayon $r$, par rapport à un axe $(G,\vec{z})$
diamétral :

$I_{Gz} = \int_{S}\int y^{2} dS = \int_{0}^{r}\int_{0}^{2\pi}(ssin\varphi)^{2} sd\varphi ds = \int_{0}^{r} s^{3}ds\int_{0}^{2\pi} sin^{2} \varphi d\varphi = \frac{r^{4}}{4} \times \pi$

$I_{Gz} = \frac{\pi r^{4}}{4}$

$\vec{y}$

$\vec{x}$
$F\vec$
$2r$ section circulaire : $IGz = \frac{\pi r^{4}}{4}$

$L F\vec$ (direction $y$)

oreille encastrée dans la couronne, sollicitée en flexion

$\square$

**Commentaire du correcteur.** Question de cours, à traiter vite et sans faute. Deux confusions à éviter : $I_{Gz} = \pi r^{4}/4$ est le moment quadratique diamétral (celui de la flexion); le moment
quadratique polaire $I_{0} = \pi r^{4}/2$ (celui de la torsion) en est le double. Écrire $\pi d^{4}/64$ est équivalent
et parfaitement admis, à condition de rester cohérent ensuite : c'est $r$, et non $d$, qui apparaît au
dénominateur de la formule de $F$ donnée par l'énoncé. Enfin, il faut prendre garde à ce que « les
données du problème » désignent bien $\rho$, $r$ et $L$ : introduire une masse volumique numérique à ce
stade serait hors sujet.

**Question 2.6**

**Stratégie.** Éliminer le paramètre libre $r$ entre l'expression de $m$ et la contrainte de résistance,
puis regrouper les facteurs selon leur nature (matériau, géométrie, chargement).

**Rédaction.** La contrainte de résistance donnée par l'énoncé s'écrit, en y injectant $I_{Gz}$ :

$F = \frac{\sigma_{max}I_{Gz}}{Lr} = \frac{\sigma_{max}}{Lr}\times\frac{\pi r^{4}}{4} = \frac{\pi \sigma_{max} r}{4L}^{3} =\Rightarrow r^{3} = \frac{4F L}{\pi \sigma_{max}} =\Rightarrow r = \bigl(\frac{4FL}{\pi \sigma_{max}}\bigr)^{1/3} .$

On reporte dans la masse :

$m = \rho\pi Lr^{2} = \rho\pi L\bigl(\frac{4FL}{\pi \sigma_{max}}\bigr)^{2/3} = \rho\pi L \frac{4^{2/3}L^{2/3}}{\pi^{2/3}} \frac{F^{2/3}}{2/3}\sigma_{max}.$

En regroupant :
$m = \frac{\rho}{2/3} \times\pi^{1/3} 4^{2/3} L^{5/3} \times F^{2/3}$
$\sigma_{max} \{_{f2} (_{gé}\}_{o}\{_{métrie)}\} f_{3} (_{ch}\{_{a}\}_{r}\{_{ge}\}_{ment)}$
$\{ \}\{ \}$
$\frac{f1 (matériau)}{3 2/3}$

avec numériquement $\pi^{1/} 4 = 1,4646 \times 2,5198 = 3,690$.

Conséquence. Le chargement $F$ et la longueur $L$ étant imposés par le mécanisme, minimiser $m$
revient à minimiser $f_{1}$, c'est-à-dire à maximiser son inverse :

$2/3$
$I_{p} = \frac{1}{f_{1}} = \frac{\sigma max}{\rho}$ soit $n = \frac{2}{3}$

On retrouve exactement la ligne guide (b) du diagramme d'Ashby du DR XI, annoncée comme celle
du « minimum weight design of strong beams and shafts ». $\square$

**Commentaire du correcteur.** C'est la question charnière de la partie 2 : elle détermine l'exposant $n$ laissé volontairement en blanc dans l'énoncé, et donc la pente de la droite à tracer en Q2.7.
Trois pièges. Un : ne pas éliminer $r$ — on ne peut pas comparer des matériaux à $r$ fixé, puisque c'est
précisément $r$ qui s'adapte à la résistance du matériau. Deux : se tromper d'exposant en manipulant
la puissance $1/3$ (l'erreur classique donne $n = 1/2$, qui est l'indice des plaques, ou $n = 1$, qui est
celui des tirants). Trois : oublier de conclure sur $I_{p}$ ; l'énoncé ne le demande pas explicitement à
cette question, mais sans cette conclusion la question 2.7 est inabordable. Une copie soignée écrit la
séparation en trois facteurs et l'expression de $I_{p}$.

**Question 2.7**

**Stratégie.** Méthode d'Ashby en trois temps : (1) traduire l'indice en une droite dans le plan
log-log, (2) translater cette droite vers le haut à gauche pour ne conserver que les meilleurs candidats,
(3) appliquer les critères éliminatoires de la question 2.4 pour trancher entre eux.
$2/3$
**Rédaction.** (1) Tracé de la ligne guide. À indice constant, $\sigma max/\rho = C$, soit en passant au
logarithme
$log \sigma_{max} = \frac{3}{2} log \rho + \frac{3}{2} log C.$

Dans le diagramme log-log $(\rho,\sigma_{f})$ du DR XI, les iso-performances sont donc des **droites de pente**
$2/3$
$3/2$ — c'est bien la ligne guide notée $\sigma_{f} /\rho$ sur le document. Le constant $C$ croît lorsque la droite
est translatée vers le haut à gauche : les meilleurs matériaux sont ceux du coin supérieur gauche des
enveloppes.

$\sigma_{f}^{2/3}/\rho = C$ (pente $3/2$)
$3 C$ plus faible
) $10$ CFRP Ti matériaux repérés
a
P $a_{ciers}$
M( $A^{l}$
$f$ Mg Cu
$\sigma$
ec $2 P_{EEK} G_{FRP}$
na $10$
tsi
sé
R
Pb
$10^{1}$
$10^{0} 10^{1}$
Masse volumique $\rho$ (Mg $m^{-3}$)

(2) Classement par l'indice. Avec des valeurs typiques lues sur la table d'Ashby :

$2/3$
Famille / matériau $\sigma_{f} \rho I_{p} = \sigma_{f} /\rho$ Verdict
(MPa) (Mg $m^{-3}$)

Composites CFRP 700 1,6 $49$ indice record, mais éliminé (3)
Alliages de titane 900 4,5 $20,7$ **retenu**
Alliages de magnésium 200 1,8 $19$ éliminé (corrosion)
Polymères techniques (PEEK) 100 1,3 $16,6$ **retenu**
Alliages d'aluminium 300 2,7 $16,6$ réservé (corrosion, ACS)
Aciers inoxydables 500 7,8 $8,1$ indice faible
Céramiques techniques 1000 3,2 $31$ éliminé (fragilité)

(3) Filtres éliminatoires et sélection finale. On applique les critères de la question 2.4 :
— les céramiques sont écartées malgré leur indice : leur résistance est une résistance en compression,
elles sont fragiles (pas de plastification avant rupture) et inaptes à une denture soumise à des
chocs;
— les composites CFRP, meilleurs sur le papier, sont écartés pour trois raisons : anisotropie incompatible avec une denture usinée dans la masse, matrice organique dont la conformité au contact
avec l'eau potable n'est pas acquise, et incompatibilité avec les deux procédés additifs retenus
par l'énoncé;
— les alliages de magnésium sont écartés pour leur corrosion en milieu aqueux;
— les aciers inoxydables, sûrs et alimentaires, sont pénalisés par un indice deux à trois fois plus
faible.

Famille métaux $:$ alliage de titane, type TA6V (Ti-6Al-4V)
Famille polymères $:$ polymère technique haute performance, type PEEK

Justification finale : le titane cumule l'indice le plus élevé parmi les matériaux utilisables, une passivité remarquable en eau chlorée, une neutralité sanitaire reconnue, et il se met en œuvre en fusion
laser sur lit de poudre; le PEEK offre un indice comparable à celui de l'aluminium pour une masse
volumique trois fois moindre, il est disponible en qualité contact alimentaire, insensible à la corrosion, amagnétique, et il se met en œuvre par dépôt de fil fondu. Ce couple recouvre exactement les
deux procédés additifs comparés à partir de la question 2.9. $\square$

**Commentaire du correcteur.** L'énoncé demande de « justifier la méthodologie » : la note
se joue autant sur la démarche que sur les deux noms cités. Il faut donc écrire les trois étapes —
droite de pente $3/2$, translation vers le haut à gauche, filtres éliminatoires — et non se contenter

de désigner le coin du diagramme. Deux pièges. Un : proposer deux matériaux de la même famille
(par exemple titane et aluminium, tous deux « métaux ») alors que l'énoncé impose deux familles
différentes. Deux : choisir le CFRP au seul motif qu'il est le mieux placé, sans confronter ce choix
aux exigences fonctionnelles — l'énoncé dit « les plus appropriés et compatibles avec les exigences
fonctionnelles ». Le point non tranché à signaler honnêtement : la conformité au contact alimentaire
dépend de la nuance et du traitement de surface exacts, pas seulement de la famille; une copie qui
l'indique montre qu'elle connaît la limite de la méthode d'Ashby, qui classe des familles et non des
nuances.

**Question 2.8**

**Stratégie.** Croiser deux données : la taille de série (quelques unités par an) et la nature des
matériaux retenus. Un procédé n'est pas viable si son coût d'outillage, réparti sur quelques pièces,
écrase le coût unitaire.
**Rédaction.** Le coût unitaire d'un procédé s'écrit schématiquement

$C_{outillage}$
$C_{u} = + c_{matière} + c_{opératoire},$
$n$

où $n$ est la taille de la série. Avec $n$ de l'ordre de quelques unités, le premier terme domine tout :
tout procédé nécessitant un outillage dédié est éliminé.
Sont donc **économiquement non viables** :
— le **moulage par injection** (polymères) : le moule acier, avec noyaux et système d'éjection pour
une denture intérieure, coûte plusieurs dizaines de milliers d'euros; il n'est rentable qu'à partir
de plusieurs milliers de pièces;
— la **fonderie sous pression** et la **fonderie en coquille** : mêmes ordres de grandeur pour les
moules métalliques; à quoi s'ajoute, pour le titane, la difficulté de couler un métal très réactif à
haute température;
— le **forgeage / matriçage / estampage** : matrices dédiées coûteuses, et inadaptées à l'obtention
directe d'une denture intérieure de précision;
— le **frittage de poudres** classique et le **moulage par injection de poudres métalliques**
**(MIM)** : outillages dédiés, plus la mise au point d'un cycle de déliantage-frittage, rentables
seulement en grande série;
— l' **extrusion** et le **découpage-emboutissage** : outillages dédiés, et géométrie de la couronne
(dentures, oreilles, portées de roulement) inaccessible.
Restent viables : l' **usinage dans la masse** à partir d'un brut débité (aucun outillage spécifique,
seulement des porte-pièces standard et des outils du commerce) et la **fabrication additive** (aucun
outillage du tout : on passe du fichier CAO à la pièce). Ce sont précisément les deux processus que
l'énoncé propose de comparer ensuite.

Non viables : tous les procédés à outillage dédié (injection, fonderie sous pression,
forgeage, MIM, emboutissage).

$\square$

**Commentaire du correcteur.** Le mot clé attendu est amortissement de l'outillage. Une copie
qui se contente d'énumérer des procédés sans écrire pourquoi ils sont disqualifiés ne répond pas à la
consigne (« justifier »). Deuxième attente : tenir compte des matériaux retenus en Q2.7, comme le
demande l'énoncé — pour le titane, il faut mentionner la réactivité à chaud qui complique fonderie
et forgeage; pour le PEEK, la température de mise en œuvre élevée (plus de 380 řC) qui exige des
moules et des presses spécifiques. Enfin, une erreur de raisonnement à éviter : conclure que l'usinage
n'est pas viable « parce qu'il gaspille de la matière ». Le gaspillage est un inconvénient (question
suivante), pas un obstacle économique rédhibitoire en très petite série.

**Question 2.9**

**Stratégie.** Construire un tableau à quatre cases (deux processus $\times$ avantages / inconvénients)
et veiller à couvrir les trois axes demandés : technique, économique, environnemental.

**Rédaction.**

**Processus 1 — usinage complet à partir d'un brut débité dans une barre.**

**Avantages Inconvénients**

Matériau corroyé, sain, homogène et isotrope, Perte de matière considérable : la couronne est
aux caractéristiques garanties et certifiées un anneau mince obtenu d'une barre pleine de
(traçabilité ACS immédiate). $\varnothing$ 70 environ, soit un rapport masse achetée /
masse finale très supérieur à 5.
Précision et état de surface obtenus directe- Temps d'usinage long : beaucoup de matière à
ment ( $IT \approx 19 \mu$ m et $Ra 0,8$ accessibles en enlever, denture intérieure à générer, plusieurs
finition), sans reprise. prises de pièce.
Procédé parfaitement maîtrisé, machines dis- Usure d'outils importante sur le titane (faible
ponibles, personnel formé, pas d'investisse- conductivité thermique, réactivité chimique) :
ment. consommation de plaquettes et de lubrifiant.
Aucun post-traitement : pas de détensionne- Bridage délicat d'une pièce mince : risque de
ment, pas de retrait de supports. déformation, nécessité de montages spécifiques.
Recyclage aisé des copeaux (filière métal éta- Impact environnemental : énergie d'élaboration
blie). de la matière perdue, fluides de coupe à traiter,
transport de la matière.

**Processus 2 — fabrication additive puis usinage des surfaces fonctionnelles.**

**Avantages Inconvénients**

Forme proche du net : très peu de matière à Coût horaire machine élevé et productivité
enlever ensuite, la poudre non fusionnée est faible : plusieurs heures, voire une journée, pour
tamisée et réemployée. un plateau.
Liberté de forme : allègement topologique, évi- Anisotropie et contraintes résiduelles de fabridements, canaux internes, oreilles profilées — cation : un traitement thermique de détensionla masse peut être réduite bien au-delà de ce nement est presque toujours nécessaire.
que permet l'usinage.
Aucun outillage : passage direct du modèle Porosité résiduelle possible, qualification du
CAO à la pièce, itérations de conception ra- matériau et contrôle non destructif à prévoir
pides sur un robot encore en développement. pour un usage sanitaire.
Regroupement des quatre couronnes sur un État de surface brut médiocre ( $Ra$ de l'ordre de
même plateau : une seule production annuelle. 10 à 20 $\mu$ m) : reprise obligatoire des dentures,
des portées de roulement et des surfaces de guidage.
Empreinte matière très réduite, pas de fluide Consommation énergétique élevée par kilode coupe pour l'étape additive. gramme déposé, atmosphère inerte (argon), et
risques liés à la manipulation des poudres métalliques fines.
Supports à retirer manuellement, opération
longue et risquée sur des pièces minces.

Arbitrage : l'additif gagne sur la matière et la liberté de forme, l'usinage gagne sur la
précision, la maîtrise et la certification.

$\square$

**Commentaire du correcteur.** La consigne comporte trois adjectifs — technique, économique,
environnemental — et le cahier réponse propose quatre cases : c'est un barème déguisé. La copie
qui n'aligne que des arguments techniques laisse un tiers des points. Deux pièges. Un : oublier que
le processus 2 comporte aussi de l'usinage (« puis usinage des surfaces fonctionnelles »); il ne s'agit
pas d'opposer additif et usinage, mais un processus tout-usinage à un processus hybride. Deux :
croire que l'additif est toujours plus vertueux écologiquement. Rapporté au kilogramme de pièce, le
procédé LPBF consomme beaucoup plus d'énergie que la coupe; son avantage vient de la matière
économisée et de l'allègement en service, pas du procédé lui-même. Nuancer ce point est fortement
valorisant.

**Question 2.10**

**Stratégie.** Décrire chaque procédé par sa boucle élémentaire : matière première, apport d'énergie, mécanisme de liaison entre couches, incrément vertical. Un schéma légendé tient lieu de la moitié
de la réponse.

**Rédaction.**

**(1) Fusion laser sur lit de poudre métallique (LPBF / SLM).** Le procédé se déroule dans
une enceinte sous atmosphère inerte (argon ou azote) afin d'éviter l'oxydation du métal fondu. Le
cycle élémentaire, répété pour chaque couche, est :
a) un racleur (ou un rouleau) étale une couche de poudre métallique d'épaisseur calibrée, typiquement 20 à 60 $\mu$ m, prélevée dans un bac d'alimentation;
b) un laser de puissance (fibre ytterbium, quelques centaines de watts), dirigé par un miroir galvanométrique, balaie la section courante de la pièce issue du tranchage du modèle CAO; la poudre
est portée localement au-delà de sa température de fusion et forme un bain liquide qui, en se
solidifiant, se soude à la couche précédente;
c) le plateau descend d'une épaisseur de couche, et le cycle recommence.
En fin de fabrication, la pièce est soudée au plateau; on dépoudre, on détensionne, puis on sépare
la pièce du plateau (scie à ruban ou électroérosion à fil) et on retire les supports. La poudre non
fusionnée est tamisée et réutilisée.

**(2) Dépôt de fil polymère fondu (FDM / FFF).** La matière première est un fil de thermoplastique enroulé sur une bobine. Le cycle est continu :
a) deux galets d'entraînement poussent le fil dans un bloc chauffé (liquéfacteur) porté au-dessus
de la température de transition vitreuse ou de fusion du polymère; le fil solide joue le rôle de
piston;
b) la matière pâteuse est extrudée par une buse calibrée (0,2 à 0,8 mm) et déposée en cordons
juxtaposés sur le plateau (chauffé, pour limiter le gauchissement); la chaleur résiduelle du cordon refond superficiellement le cordon voisin et la couche inférieure, ce qui assure la soudure
interfaciale ;
c) la tête (ou le plateau) se déplace en $x$ et $y$ pour tracer le contour puis le remplissage; on
incrémente ensuite $z$ d'une épaisseur de couche (0,1 à 0,3 mm).
Une seconde buse peut déposer un matériau de support, éventuellement soluble dans l'eau ou dans
un bain alcalin.

**Fusion laser sur lit de poudre Dépôt de fil polymère fondu**

miroir
laser
argon bobine

racleur galets d'entraînement

$x,y$
lit de poudre liquéfacteur chauffé

pièce buse
$z$ cordons déposés
plateau plateau chauffé

$\square$

**Commentaire du correcteur.** L'énoncé invite explicitement à illustrer par un schéma : il faut
le faire, et le légender. La différence entre une réponse correcte et une réponse complète tient à trois
précisions souvent omises. Un : le mécanisme de liaison entre couches — fusion et solidification pour
le LPBF, soudure par interdiffusion des chaînes au-dessus de $T_{g}$ pour le FDM; c'est ce qui explique
l'anisotropie des pièces FDM, beaucoup plus marquée. Deux : l'atmosphère inerte du LPBF, sans
laquelle le titane s'oxyde et la poudre fine devient explosive. Trois : le fait que la pièce LPBF est
fabriquée soudée au plateau et doit en être séparée, ce qui n'a pas d'équivalent en FDM. Écrire « un
laser fond de la poudre couche par couche » est une phrase vraie mais qui ne rapporte presque rien.

**Question 2.11**

**Stratégie.** Distinguer les deux fonctions du support : une fonction mécanique commune aux
deux procédés (soutenir ce qui n'a rien en dessous) et une fonction thermique propre au LPBF.
**Rédaction.** Cause commune : les surfaces en contre-dépouille. Les deux procédés construisent
la pièce couche par couche, de bas en haut. Une couche ne peut être déposée que sur un support
solide. Or dès qu'une surface est inclinée d'un angle inférieur à environ $45^{\circ}$ par rapport au plateau,
une partie de la couche courante se retrouve en porte-à-faux au-dessus du vide (FDM) ou au-dessus
de poudre non consolidée (LPBF).
— En **FDM**, le cordon extrudé est visqueux; sans appui il s'affaisse sous son propre poids, se
déforme et « file »; les îlots commençant en l'air sont purement et simplement impossibles.
— En **LPBF**, la poudre n'est pas un support : sa conductivité thermique est très faible (de l'ordre
du centième de celle du massif) et sa densité apparente est de moitié. Le bain de fusion, plus
dense que la poudre, s'enfonce; la chaleur ne s'évacue pas, le bain surchauffe, la couche gondole
(dross, effet « peau d'orange »), et la couche suivante n'est plus plane, ce qui peut faire heurter
le racleur et interrompre la fabrication.

Causes supplémentaires, propres au LPBF.
— **Ancrage mécanique** : le refroidissement très rapide du bain crée des contraintes résiduelles
de traction importantes; sans supports solidement liés au plateau, la pièce s'incurve et peut se
décoller en cours de fabrication.
— **Drain thermique** : les supports constituent un chemin de conduction vers le plateau, régulant
la température des zones massives et limitant les déformations.

Supports = maintien mécanique des porte-à-faux (les deux procédés) $+$ ancrage et
drainage thermique (LPBF seul).

$\square$

**Commentaire du correcteur.** La réponse « parce que la matière ne peut pas être déposée
dans le vide » est vraie mais insuffisante pour le LPBF, où il y a précisément de la matière sous la

couche : de la poudre. Expliquer pourquoi cette poudre ne fait pas office de support — conductivité
thermique et densité — est ce que la question attend vraiment, et c'est ce qui prépare la réponse à
la question 2.13. Un second point valorisant : citer la règle des $45^{\circ}$ et rappeler qu'elle est un critère
de conception (design for additive manufacturing), pas une fatalité — on peut souvent supprimer
les supports en réorientant la pièce, ce qui est exactement l'objet des questions 2.12 à 2.14.

**Question 2.12**

**Stratégie.** Pour chacun des quatre critères, écrire ce qu'il pilote dans le coût ou la qualité,
séparément pour le LPBF et pour le FDM. C'est la comparaison, et non la description, qui est
demandée.

**Rédaction.**

**1. Hauteur de la pièce sur le plateau.** Le temps de fabrication s'écrit $T = n_{couches} t_{couche} +$
$t_{balayage}$, avec $n_{couches} = h/e$. La hauteur pilote donc directement le nombre de couches, donc le
temps machine, donc le coût.
— LPBF : le temps de réétalement de la poudre (5 à 15 s par couche) est payé à chaque couche,
quel que soit le nombre de pièces sur le plateau; il représente souvent la moitié du temps total.
La hauteur est le premier levier de coût.
— FDM : le temps est dominé par la longueur de trajectoire, donc par le volume à déposer; la
hauteur intervient surtout par le nombre de changements de couche. Le levier existe mais est
moins marqué.

**2. Aire des surfaces de la pièce à supporter.** C'est l'aire des faces orientées vers le bas qui
reçoivent des supports.
— LPBF : elle conditionne (i) le temps de retrait manuel des supports en titane, opération longue,
coûteuse et risquée, (ii) la qualité des surfaces inférieures, toujours dégradées, donc la quantité
de reprise d'usinage, (iii) la capacité d'ancrage et d'évacuation thermique — une aire trop faible
met en péril la fabrication elle-même.
— FDM : elle conditionne le temps de retrait, mais les supports sont en polymère, souvent solubles
ou détachables à la main; la conséquence économique est bien moindre.

**3. Emprise de la pièce sur le plateau.** C'est la surface projetée occupée.
— LPBF : le plateau est balayé entièrement à chaque couche. Deux pièces de même hauteur posées
côte à côte se fabriquent donc en un temps à peine supérieur à celui d'une seule. Minimiser l'emprise, c'est augmenter le nombre de pièces par lancement, donc diviser le coût fixe de production
(mise en route, inertage, dépoudrage, détensionnement) par ce nombre. Le levier économique est
majeur.
— FDM : le temps est proportionnel à la matière déposée; imprimer quatre pièces côte à côte coûte
quatre fois plus de temps qu'une seule. L'emprise ne joue donc que comme limite géométrique
du volume de travail, sans effet d'échelle.

**4. Volume de support.**
— LPBF : chaque centimètre cube de support est du titane fondu par le laser (temps de balayage),
non récupérable après découpe, puis à évacuer. Il pèse à la fois sur le temps, sur la matière et
sur le post-traitement.
— FDM : le support consomme du fil (bon marché) et du temps de dépôt; s'il est soluble, il coûte
en outre un temps de bain. L'impact reste modeste.
$\square$

**Commentaire du correcteur.** Le cahier réponse ménage quatre encadrés : la structure de la
réponse est imposée, il ne faut ni fusionner les critères, ni en traiter trois. Le piège de fond est de

décrire les critères dans l'absolu (« la hauteur, c'est le temps ») au lieu de les comparer entre les deux
procédés, alors que l'énoncé précise « pour les deux procédés de fabrication additive considérés ».
C'est cette comparaison, et elle seule, qui permet de répondre à la question suivante. Le second piège
est d'oublier que les critères sont partiellement antagonistes : coucher la pièce diminue la hauteur
mais augmente l'emprise et l'aire supportée. Le signaler prépare l'arbitrage de la question 2.14.

**Question 2.13**

**Stratégie.** Chercher le critère dont le sens économique est créé par l'architecture du procédé, et
non simplement amplifié par elle.
**Rédaction.** La comparaison menée en Q2.12 fait apparaître un critère dont le comportement
est qualitativement différent d'un procédé à l'autre : l'emprise sur le plateau.
— En FDM, le temps de fabrication est proportionnel à la matière déposée : fabriquer $n$ pièces
coûte $n$ fois le temps d'une pièce, quelle que soit la disposition. L'emprise n'est qu'une limite
géométrique.
— En LPBF, le racleur balaie toute la surface du plateau à chaque couche : le terme dominant du
temps de fabrication ne dépend pas du nombre de pièces mais seulement de la hauteur. Ajouter
une pièce sur un plateau déjà lancé ne coûte que son temps de balayage laser. Réduire l'emprise,
c'est donc augmenter directement le nombre de pièces par fabrication et diviser d'autant les coûts
fixes (inertage, montée en température, dépoudrage, détensionnement, découpe du plateau).

Critère le plus spécifique au LPBF : l'emprise de la pièce sur le plateau de fabrication.

C'est d'ailleurs ce critère qui donne son sens à la question suivante, où l'on demande de loger les
quatre couronnes sur un même plateau, en une seule production. $\square$

**Commentaire du correcteur.** La question n'a pas une réponse mécaniquement unique, et
c'est l'argumentation qui est notée. Une seconde réponse est parfaitement défendable : l'aire des
surfaces à supporter, au motif que le support LPBF assure une fonction thermique et d'ancrage qui
n'existe pas en FDM (Q2.11) — le critère change alors de nature, il ne mesure plus un coût mais une
faisabilité. Ce qui serait fautif, en revanche, c'est de désigner « la hauteur » : elle gouverne le temps
dans les deux procédés, c'est donc le critère le moins discriminant. La copie idéale annonce son choix,
le justifie quantitativement, et mentionne l'alternative en expliquant pourquoi elle la classe seconde.

**Question 2.14**

**Stratégie.** Vérifier d'abord la faisabilité géométrique des trois orientations (4 pièces sur $200\times200$,
hauteur $\leq 200$), puis les classer sur les critères de coût, en pondérant par le contexte : très petite
série, surfaces fonctionnelles reprises en usinage, matériau titane.

**Rédaction.** Bilan pour quatre couronnes.

Hauteur Emprise $\times4$ Aire supportée $\times4$ Volume support $\times4$
(mm) (c $m^{2}$) (c $m^{2}$) (c $m^{3}$)

Orientation 1 87,14 80,8 (20 %) 64,8 97,6
Orientation 2 **23,7** 290 (73 %) 96,4 88,4
Orientation 3 87,97 159,2 (40 %) **1,2 3,6**

Le plateau offre $200 \times 200 = 400$ c $m^{2}$ et 200 mm de hauteur utile : les trois orientations sont
géométriquement admissibles pour quatre pièces, l'orientation 2 laissant toutefois peu de marge
d'espacement entre pièces (73 % d'occupation, alors qu'un jeu d'au moins 5 mm entre pièces est
recommandé pour le dépoudrage).

Analyse.

— L' **orientation 1** est dominée : elle est aussi haute que l'orientation 3 et génère 27 fois plus de
support. Elle est éliminée sans discussion.
— L' **orientation 2** minimise la hauteur (23,7 mm, soit environ 790 couches à 30 $\mu$ m contre 2930
pour l'orientation 3) : c'est un gain de l'ordre de 2100 réétalements, soit plusieurs heures de
machine. Mais elle exige 88 c $m^{3}$ de supports en titane à fabriquer puis à retirer, et laisse 96 c $m^{2}$
de surfaces inférieures dégradées.
— L' **orientation 3** est quasi auto-portante : 0,9 c $m^{3}$ de support par pièce, soit 3,6 c $m^{3}$ au total
— c'est-à-dire pratiquement rien. Le post-traitement se réduit à la séparation du plateau. Son
inconvénient est la hauteur, donc le temps machine.

Proposition retenue.

Orientation 3, les quatre couronnes disposées en carré (2 $\times$ 2) sur le plateau de $200 \times 200$ mm$.$

Justification : dans le contexte imposé — quelques unités par an, donc un seul lancement annuel
— le temps machine est un coût ponctuel et prévisible, tandis que le retrait manuel de 88 c $m^{3}$ de
supports en titane sur quatre pièces minces représente plusieurs heures de main-d'œuvre qualifiée,
avec un risque réel de déformation ou de marquage. L'orientation 3 divise ce poste par 25 et supprime
la dégradation des surfaces inférieures. Elle laisse en outre 60 % du plateau libre, ce qui permet d'y
ajouter des éprouvettes de contrôle (traction, densité) exigées pour la qualification sanitaire du lot.

**plateau** $200 \times 200$ **mm**

**couronne couronne**

**emprise unitaire 39,8 c** $m^{2}$ **;** $4 \times 39,8 = 159$ **c** $m^{2}$
**soit 40 % du plateau, jeu de dépoudrage** $> 5$ **mm**
**m hauteur 87,97 mm** $<$ **200 mm : compatible**
$6$ **m couronne couronne**
$7$
$\approx$

$\approx 76$ **mm**

Réserve à formuler. Avec seulement $0,3$ c $m^{2}$ de surface supportée par pièce, l'ancrage au plateau
est très réduit; il faut vérifier qu'il suffit à s'opposer aux contraintes résiduelles, faute de quoi il
conviendra d'ajouter volontairement quelques supports d'ancrage — le gain resterait très supérieur
aux 22 c $m^{3}$ de l'orientation 2. $\square$

**Commentaire du correcteur.** L'énoncé demande de « proposer et justifier » : une orientation
annoncée sans comparaison chiffrée ne vaut presque rien, et à l'inverse un tableau sans conclusion
non plus. Le point de méthode qui distingue les copies est la vérification systématique de la faisabilité avant l'optimisation : $4\times$ emprise $\leq 400$ c $m^{2}$ et hauteur $\leq 200$ mm. Le piège est de choisir
mécaniquement la hauteur la plus faible (orientation 2) sans voir que l'énoncé a préparé le terrain :
il précise que « les surfaces fonctionnelles seront reprises en usinage de finition » — donc l'état de
surface brut importe peu — mais il rappelle aussi que la série est de quelques unités par an — donc
le temps machine est un coût unique. L'orientation 2 reste défendable si l'on argumente sur le coût
horaire machine; ce qui ne l'est pas, c'est de choisir sans arbitrer.

**Question 2.15**

**Stratégie.** Décrire la machine par ses axes, puis par ses moyens technologiques, et enfin confronter cette description à la liste des entités du DR XIII, entité par entité.

**Rédaction.** Caractéristiques cinématiques. Un tour à commande numérique dit « 3 axes »
possède :
— l'axe **Z**, translation du chariot parallèlement à l'axe de la broche;
— l'axe **X**, translation radiale (transversale) du chariot;
— l'axe **C**, rotation asservie en position de la broche, interpolable avec X et Z ou simplement
indexable; c'est lui qui constitue le troisième axe et qui distingue la machine d'un tour CN
classique à deux axes.
Le mouvement de coupe est porté par la pièce lorsqu'on tourne (broche en rotation continue), et par
l'outil lorsqu'on perce ou fraise (outil tournant, broche bloquée ou indexée en C).

Caractéristiques technologiques.
— mandrin de serrage (à mors durs ou doux, à commande hydraulique ou pneumatique) et contrepointe éventuelle;
— tourelle porte-outils à $n$ postes (typiquement 8 à 12) à changement automatique, dont plusieurs
postes sont équipés d' **outils tournants** entraînés (axes de rotation parallèles à Z pour l'axial,
perpendiculaires pour le radial);
— CN capable d'interpolation continue X/Z (cônes, congés, gorges, profils) et d'interpolation
C/X/Z;
— fonctions technologiques usuelles : vitesse de coupe constante, arrosage haute pression, correcteurs
d'outils, cycles de perçage et de filetage.
Justification pour la couronne. Les entités du DR XIII se répartissent en deux familles, exactement
couvertes par les deux modes de la machine :

Entité (DR XIII) Nature Moyen sur le tour 3 axes

Surfaces internes révolution tournage intérieur (broche en rotation, X/Z)
Interfaces roulement révolution, IT serré tournage de finition (X/Z, vitesse constante)
Surfaces de guidage des révolution tournage (X/Z)
biellettes
Dentures réparties angulaire- outil tournant + interpolation C/X/Z
ment
3 trous axiaux $\varnothing5$ répartis à $120^{\circ}$ perçage, outil tournant axial, indexation C
3 trous radiaux des oreilles répartis à $120^{\circ}$ perçage, outil tournant radial, indexation C
3 trous taraudés M3 répartis à $120^{\circ}$ taraudage, outil tournant, indexation C

Toutes les entités sont ainsi réalisables sur une seule machine, en deux phases seulement. L'intérêt
est décisif : chaque entité usinée dans la même phase est référencée sur la même mise en position,
ce qui garantit sans dispersion de reprise les tolérances de localisation $\varnothing0,02$ A B et de battement
0,02 par rapport à C relevées au DR X.

Tour 3 axes CN (X, Z, C) + outils tournants : toutes les entités en 2 phases, avec les
références conservées.

$\square$

**Commentaire du correcteur.** La question comporte deux volets, « rappeler » et « justifier
»; répondre uniquement au premier plafonne la note. Le piège d'identification est de croire que le
troisième axe est un axe linéaire (Y) : sur un tour, le troisième axe est l'axe C de la broche, et
c'est lui qui, associé aux outils tournants, autorise le perçage hors axe. Le second piège est d'oublier
l'argument de cotation de fabrication : regrouper les entités liées par une spécification géométrique
dans la même phase supprime les dispersions de reprise. C'est l'argument le plus fort et il exige
d'avoir relu le dessin de définition du DR X — ce qui montre que la partie 2 est bien un tout, et
non une suite de questions indépendantes.

**Question 2.16**

**Stratégie.** Placer les repères normalisés : Z suivant l'axe du mandrin, orienté positivement en
s'éloignant de la pièce; X radial, dans le plan de travail de la tourelle; puis, sur chaque schéma, les
axes de rotation des outils tournants.
**Rédaction.** Les conventions ISO à respecter sont :
— **axe du mandrin** : horizontal, confondu avec l'axe de révolution de la pièce et avec l'axe Z de
la machine;
— **Z** : positif dans le sens qui éloigne l'outil de la pièce, c'est-à-dire vers la contre-pointe (à l'opposé
du mandrin);
— **X** : perpendiculaire à Z, positif en s'éloignant radialement de l'axe;
— **outils tournants** : axe de rotation parallèle à Z pour les entités axiales (trous $\varnothing5$, taraudages
M3), perpendiculaire à Z (donc parallèle à X) pour les entités radiales (trous des oreilles).

$o_{util} t_{ournant} r_{adia}P_{l}h_{(\Vert}a_{X}$ **s** $e_{)}$ **10 Phase 20**

**outil tournant axial (** $\Vert Z$**)**
$X X$
**outil de tournage (X, Z)**

**ni ni**
$\frac{r_{d} Z}{na}^{couronne} \frac{r_{d} Z}{na}^{couronne}$

**m axe du mandrin m**

**(retournée)**

$\square$

**Commentaire du correcteur.** Question graphique à faible coût et à rendement élevé : il suffit
de ne pas se tromper de convention. Les deux erreurs sanctionnées sont l'orientation de Z (dirigé vers
le mandrin au lieu de s'en éloigner) et l'omission des axes de rotation des outils tournants, pourtant
explicitement demandés. Troisième point souvent oublié : entre la phase 10 et la phase 20 la pièce
est retournée, donc les axes X et Z de la machine ne changent pas, mais leur position relative à la
pièce s'inverse. Le signaler par une note sur le schéma évite l'incohérence entre les deux vues.

**Question 2.17**

**Stratégie.** Pour chaque opération, décrire quatre choses et pas une de moins : silhouette et nom
de l'outil, trajectoire, mouvement de coupe (qui le porte?), mouvement d'avance (qui le porte?).

**Rédaction.**

**(a) Phase 10 — usinage des surfaces internes.**
— Outil : outil à charioter-dresser intérieur (barre d'alésage) équipé d'une plaquette carbure, angle
de direction d'arête $\kappa_{r} = 93^{\circ}$ pour dégager les épaulements.
— Mouvement de coupe $M_{c}$ : **rotation de la pièce** autour de l'axe de broche (Z).
— Mouvement d'avance $M_{a}$ : **translation de l'outil** suivant Z (chariotage intérieur) puis suivant
X (dressage des épaulements internes).
— Trajectoire : entrée axiale dans l'alésage, chariotage de la génératrice intérieure jusqu'au fond,
dégagement radial suivant $-X$, sortie suivant $+Z$.

**(b) Phase 10 — trous radiaux des oreilles.**

— Outil : foret hélicoïdal monté sur un poste d' **outil tournant radial** (axe de rotation parallèle à
X), précédé si nécessaire d'une fraise à surfacer pour créer une portée plane d'attaque.
— Mouvement de coupe : **rotation du foret** autour de son axe; la broche est bloquée.
— Mouvement d'avance : **translation de l'outil suivant X**, jusqu'à débouchage.
— Trajectoire : approche rapide, perçage suivant $-X$, dégagement suivant $+X$, puis **indexation**
**de la broche de** $120^{\circ}$ **(axe C)** et répétition, trois fois au total.

**(c) Phase 10 — trous axiaux des oreilles (** $3 \times \varnothing5 \pm 0,05$**).**

— Outil : foret hélicoïdal sur **outil tournant axial** (axe parallèle à Z), avec pointage préalable au
foret à centrer pour tenir la localisation $\varnothing0,2$ A B.
— Mouvement de coupe : rotation du foret; broche bloquée.
— Mouvement d'avance : translation de l'outil suivant $-Z$ (cycle de perçage avec débourrage).
— Trajectoire : positionnement au rayon voulu par l'axe X, perçage suivant $-Z$, dégagement, indexation C de $120^{\circ}$, répétition.

**(d) Phase 20 — interfaces roulement.**
— Outil : outil à charioter-dresser extérieur de finition, plaquette losange $35^{\circ}$ (ou $55^{\circ}$) à petit rayon
$+0,012$
de bec, permettant d'atteindre $Ra 0,8 \mu$ m et l'IT de 19 $\mu$ m de la cote $\varnothing63,5 -_{0,007}$.
— Mouvement de coupe : rotation de la pièce, à vitesse de coupe constante.
— Mouvement d'avance : translation de l'outil suivant Z pour la portée cylindrique, puis suivant X
pour l'épaulement d'appui du roulement.
— élTaprraaitujeélcedtmoeiesrnedte,:usuxannessusrrefeuaplcreeissp.eadss'eoudteil,finafiitniodnecognartainnuteirpeonrtuéneecsyeliunlderfioqiusela $\rightarrow$ cocaoxnigaélitdéeertalcacopredrepmenendtic $\rightarrow$ u-

$M_{c} Mc$ outil

pièce pièce pièce

(a) barre d'alésage — $Mc$ pièce, $Ma$ outil X et Z (b) foret radial — broche indexée C (d) outil extérieur de finition — $Ma$ Z puis X

$\square$

**Commentaire du correcteur.** L'énoncé prévient : « les schémas non soignés, ambigus ou
illisibles ne seront pas évalués ». Le premier critère est donc la lisibilité, et l'usage de la couleur
(autorisé) est un vrai atout : un jeu de couleurs distinguant l'outil, sa trajectoire et les mouvements
évite toute ambiguïté. Sur le fond, l'erreur récurrente est de mal attribuer le mouvement de coupe :
en tournage il est porté par la pièce, en perçage avec outil tournant il est porté par l'outil et la
broche est bloquée. Écrire « rotation » sans dire de quoi ne rapporte rien. Seconde erreur : oublier
l'indexation de l'axe C entre deux trous, alors que c'est précisément ce qui justifie le tour 3 axes
de la question précédente. Enfin, la silhouette de l'outil doit être dessinée en orientation d'usinage,
c'est-à-dire avec la plaquette du bon côté et l'angle de dégagement visible : un outil dessiné à l'envers
ne peut pas usiner l'entité.
## Partie 3 : Conception de la « VERTEBRE »

**Question 3.1**

**Stratégie.** Il s'agit d'un unique dessin de conception à l'échelle 2 :1, mais de six fonctions
techniques indépendantes. La méthode est toujours la même pour chacune : (i) identifier la mise en

position (combien de degrés de liberté à supprimer, par quelles surfaces), (ii) choisir le maintien en
position (obstacle ou adhérence, selon ce qu'impose l'énoncé), (iii) vérifier la faisabilité en usinage
(tournage, fraisage, perçage, rectification, mortaisage) et le montage-démontage. On traite les six
f $\rightarrow$ onfcotuiornresadua $\rightarrow$ ns cl'hoardpree. de la chaîne d'énergie : arbre réducteur $\rightarrow$ manchon $\rightarrow$ vis $\rightarrow$ écrou $\rightarrow$ tige

**Rédaction.** La solution proposée est représentée sur la coupe longitudinale ci-dessous, puis
détaillée fonction par fonction. La chaîne d'énergie est la suivante : le moteur entraîne, à travers le
réducteur, le manchon puis la vis; l'écrou, immobilisé en rotation par la tige elle-même arrêtée en
rotation dans le fourreau, se translate; la tige transmet ce mouvement à la chape de liaison.

**11 13 12**

**9**
**6**
**2 4 5**

**r 3 8**
**u**
$\frac{et}{ud}$ **c 1 16**
**ér**
**M8**
**7 10**

**14**
**15**

1 arbre de sortie du réducteur $\varnothing6$ • 2 goupille élastique $\varnothing2$ • 3 manchon • 4 roulement W 61902 ( $15 \times 28 \times 7$) • 5
circlips (4 arrêts axiaux) • 6 pièce de jonction (bâti) • 7 vis IGUS DST-LS-10X12 ( $p = 12$ mm), centrage $\varnothing10H7/h6$
et filetage M8 • 8 écrou dryspin à collerette • 9 3 vis CHC M3 à $120^{\circ}$ • 10 tige • 11 palier lisse solidaire de la tige •
12 palier lisse solidaire du fourreau • 13 clavette d'arrêt en rotation • 14 fourreau (rainure mortaisée) • 15 goupille
élastique $\varnothing3$ • 16 chape de liaison.

**Fonction 1 — Accouplement du manchon avec l'arbre de sortie du réducteur.**
— Centrage : alésage cylindrique $\varnothing6H7$ dans le manchon, ajusté sur l'arbre du réducteur $\varnothing6h6$ (jeu
de 0 à 21 $\mu$ m : glissant juste, montage à la main, centrage garanti). Longueur d'emmanchement
au moins égale à $1,5d$, soit 9 mm, pour assurer l'orientation en plus du centrage.
— Transmission par obstacle : **goupille élastique** $\varnothing2$ traversant diamétralement le manchon et
l'arbre, logée dans un perçage réalisé en montage (perçage simultané des deux pièces, gage de
coaxialité). La goupille transmet le couple par cisaillement double et assure en même temps
l'arrêt axial.
— Variante acceptable : clavette parallèle forme A avec rainure mortaisée, ou méplat sur l'arbre et
vis de pression à bout plat. La goupille est préférée ici pour un arbre de $\varnothing6$, où une rainure de
clavette réduirait dangereusement la section résistante.
— Règle de tracé : prévoir un dégagement en fond d'alésage et un chanfrein d'entrée $1 \times 45^{\circ}$ ; le
perçage de goupille doit être accessible à la perceuse une fois le sous-ensemble monté.

**Fonction 2 — Liaison rotule entre le manchon et le bâti, via la pièce de jonction.**
— Choix du roulement : un **unique** roulement rigide à billes en acier inoxydable réalise, à lui seul,
un guidage qui se modélise en rotule — il supporte les charges radiales et les charges axiales
dans les deux sens (DR XIV) et tolère un léger rotulage. On retient la référence **W 61902**, de
dimensions $15 \times 28 \times 7$ : l'alésage $\varnothing15$ laisse au manchon une épaisseur de paroi de 2,5 mm
au droit de la portée $\varnothing10$ de la vis, tandis que le diamètre extérieur $\varnothing28$ reste compatible avec
l'encombrement de la pièce de jonction. L'inox est imposé par le milieu (eau potable, 20 bars).
— Aexjtuésrtieemureentfisx:eb $\rightarrow$ agumeoinnttaégrieeuglriesstaonutrndaanntse l $\rightarrow$ a pmièocnetadgeejosenrcrtéiosnu,ralleémsaagnec $\varnothing$ ho $2$ n $8$, $H$ po $7$ r.tée $\varnothing15k6$; bague

— Arrêts axiaux : côté bague intérieure, épaulement usiné sur le manchon d'un côté et anneau
élastique (circlips d'arbre) de l'autre; côté bague extérieure, épaulement dans l'alésage de la pièce
de jonction d'un côté et circlips d'alésage de l'autre. Les quatre arrêts sont nécessaires puisque le
roulement doit encaisser l'effort axial de la vis dans les deux sens (poussée en extension comme
en rétraction du vérin).
— Règle de tracé : les hauteurs d'épaulement doivent rester inférieures à la hauteur de la bague
pour permettre le démontage à l'extracteur; les rayons de raccordement en fond d'épaulement
doivent être plus petits que les chanfreins du roulement.

**Fonction 3 — Encastrement du manchon et de la vis.**
— Centrage : l'extrémité de la vis est usinée en portée cylindrique lisse $\varnothing10h6$, engagée dans un
alésage $\varnothing10H7$ du manchon, sur une longueur d'au moins 12 mm.
— Mise en position axiale : un appui plan, obtenu par un épaulement de la vis venant en contact
avec la face frontale du manchon, fixe la position axiale et impose la perpendicularité de l'appui
— donc l'absence de battement de la vis.
— Immobilisation par vissage (imposée par l'énoncé) : au-delà de la portée de centrage, la vis
se termine par un tronçon fileté **M8** vissé dans un taraudage du manchon. Le serrage plaque
l'épaulement contre la face du manchon.
— Précaution de conception : le sens du filetage de liaison doit être choisi tel que le couple moteur
dominant serre l'assemblage. La vis IGUS étant à filet à droite (référence ...-R-...), le filetage
de liaison sera pris à droite lui aussi si le couple de déploiement, le plus élevé, correspond à une
rotation dans le sens du serrage; dans le cas contraire il faut un filet à gauche. À défaut de
connaître ce sens, on sécurise par un frein-filet de résistance moyenne ou par un contre-écrou.
— Règle de tracé : gorge de dégagement de filetage entre la portée $h6$ et le filetage, chanfrein d'entrée
sur le taraudage.

**Fonction 4 — Encastrement de l'écrou et de la tige.**
— Choix de la géométrie : parmi les formes d'écrous dryspin du DR III, on retient l'écrou à collerette
percée de trous de fixation, dont la géométrie peut être reprise par usinage.
— Centrage : la collerette est centrée par son diamètre extérieur $\varnothing D_{c}$ dans un alésage $H7$ usiné à
l'extrémité de la tige, avec un ajustement glissant juste ( $h6/H7$); le fond de l'alésage constitue
l'appui plan qui bloque la translation et l'orientation.
— Immobilisation : **trois vis CHC M3** réparties à $120^{\circ}$, traversant la collerette (trous de passage
$\varnothing3,4$) et vissées dans des taraudages M3 de la tige. La répartition à $120^{\circ}$ équilibre le serrage et
transmet le couple résiduel par adhérence, l'obstacle étant assuré par le centrage.
— Justification : l'écrou est la pièce d'usure du mécanisme (polymère autolubrifiant frottant sur
une vis aluminium); l'assemblage doit donc être démontable sans détérioration, ce qu'interdirait
un collage ou un emmanchement fretté.

**Fonction 5 — Liaison glissière entre la tige et le fourreau.**
— Guidage principal : une **paire de paliers lisses** (bagues autolubrifiantes polymère type iglidur,
insensibles à l'eau et sans graisse — impératif en réseau d'eau potable), disposée en montage
télescopique :
— un palier solidaire du fourreau, emmanché dans l'alésage d'extrémité du fourreau, guidant le
diamètre extérieur de la tige;
— un palier solidaire de la tige, emmanché sur la tige à son extrémité intérieure, glissant dans
l'alésage du fourreau.
Cette disposition maintient une longueur de guidage constante et maximale quelle que soit la
sortie de tige : le rapport longueur guidée / diamètre reste supérieur à 1,5, ce qui évite l'arcboutement. C'est très exactement la fonction demandée par l'énoncé (« un palier solidaire du
fourreau et un palier solidaire de la tige »).
— Ajustements : emmanchement des bagues à la presse ( $H7/r6$ côté logement), et jeu de glissement
$H8/f7$ sur les portées mobiles; rectification des portées de glissement pour tenir l'état de surface.

— Arrêt en rotation par obstacle : le fourreau reçoit, sur toute sa longueur, une **rainure longitudi-**nale obtenue par mortaisage (procédé explicitement cité par l'énoncé); une clavette vissée
sur la tige coulisse dans cette rainure. La liaison transmet ainsi le couple résistant de l'écrou et
supprime la rotation, sans gêner la translation. Un jeu latéral de quelques centièmes suffit; la
clavette est en polymère ou en inox selon le couple à reprendre.
— Variante : tige de section non circulaire (méplat, section carrée) guidée dans un fourreau de forme
complémentaire; solution plus coûteuse à usiner et moins tolérante aux défauts, donc écartée.

**Fonction 6 — Encastrement de la tige et de la chape de liaison.**
— Mise en position : centrage court cylindrique $\varnothing d H7/h6$ de la tige dans l'alésage de la chape,
complété par un appui plan (face frontale de la chape contre l'épaulement de la tige) : les cinq
degrés de liberté autres que la rotation propre sont ainsi supprimés, avec une prépondérance
donnée à l'appui plan (surface la plus étendue) pour garantir la perpendicularité de la chape.
— Immobilisation par goupille (imposée par l'énoncé) : une **goupille élastique (ou cannelée)** $\varnothing3$,
montée transversalement à travers la chape et la tige, dans un perçage réalisé en montage après
mise en position. Elle supprime la dernière rotation et transmet l'effort de traction/compression
du vérin par cisaillement double.
— Justification : l'effort transitant par la chape est axial et alterné (le vérin pousse puis tire); une
goupille travaillant en cisaillement double est la solution la plus compacte et la plus fiable pour
cette gamme d'effort, et elle reste démontable.
— Règle de tracé : chanfrein d'entrée de la goupille, dégagement en fond de centrage, et positionnement du perçage à une distance du bord supérieure à $1,5d$ pour éviter la rupture par matage.

**Récapitulatif des ajustements et composants normalisés.**

Fonction Surfaces de mise en posi- Ajustement Maintien en position
tion
Accouplement cylindre $\varnothing6$ long $H7/h6$ goupille élastique $\varnothing2$
arbre/manchon
Guidage man- portée $\varnothing15$ + alésage $\varnothing28 k6$ / $H7$ roulement W 61902 + 2 circlips
chon/jonction
Manchon/vis cylindre $\varnothing10$ + appui plan $H7/h6$ filetage M8 + frein filet
Écrou/tige collerette centrée + appui $H7/h6$ 3 vis CHC M3 à $120^{\circ}$
plan
Tige/fourreau 2 paliers lisses $H8/f7$ clavette dans rainure mortaisée
(glissant)
Tige/chape cylindre court + appui plan $H7/h6$ goupille élastique $\varnothing3$

**Vérification de la cohérence d'ensemble.** La chaîne fonctionne bien comme un vérin électrique :
le manchon, guidé en rotation par l'unique roulement et encastré sur la vis, tourne à la vitesse de
sortie du réducteur (33,3 tr/min d'après Q1.5); l'écrou, bloqué en rotation par la tige elle-même
arrêtée dans le fourreau, se translate de 12 mm par tour de vis; la chape transmet cette translation
au module. L'effort axial remonte de la chape à la tige (goupille), de la tige à l'écrou (vis M3 et
centrage), de l'écrou à la vis (filets), de la vis au manchon (épaulement et filetage M8) et du manchon
au bâti (roulement et ses quatre arrêts axiaux) : la boucle d'effort est bien fermée, sans passer par
le réducteur, ce qui protège ce dernier — point de conception essentiel qu'il faut faire apparaître sur
le dessin par la position des épaulements. $\square$

**Commentaire du correcteur.** Cette unique question vaut 40 % du temps de l'épreuve : la
stratégie de rédaction compte autant que les solutions. Cinq remarques.
1. Traiter les six fonctions, même imparfaitement, plutôt que trois parfaitement. Les fonctions sont
indépendantes et notées séparément; laisser deux zones vierges coûte mécaniquement un tiers de
la question.

2. Ne pas oublier les arrêts axiaux. C'est l'oubli le plus fréquent et le plus sanctionné : un roulement
dessiné sans ses quatre arrêts ne réalise pas la liaison demandée. L'énoncé les mentionne d'ailleurs
explicitement (« les arrêts axiaux correspondants »).
3. Respecter la contrainte imposée pour chaque maintien. L'énoncé impose « par obstacle » pour
l'accouplement, « par vissage » pour le manchon/vis, « par goupille » pour la tige/chape :
proposer un collage ou un serrage par adhérence là où un obstacle est demandé est hors sujet,
quelle que soit la qualité du dessin.
4. Respecter la relation produit/procédé. Toutes les surfaces fonctionnelles doivent être accessibles aux
procédés listés. Un fond d'alésage à angle vif, une portée sans dégagement d'usinage, une rainure
intérieure sans sortie d'outil : autant de tracés qui signalent qu'on n'a pas pensé la fabrication. Le
mot « mortaisage » dans la liste des procédés autorisés est un indice fort — il désigne l'usinage
de rainures intérieures, donc l'arrêt en rotation.
5. Coter et légender. À l'échelle 2 :1, les diamètres se lisent à la règle : les composants normalisés
choisis (roulement, goupilles, vis) doivent être annotés par leur référence, et les ajustements
portés sur les surfaces concernées. C'est ce qui permet au correcteur « d'évaluer la pertinence des
solutions proposées », selon les termes de l'énoncé.
Point non tranché, à signaler honnêtement : le dimensionnement du roulement n'est pas demandé,
et l'énoncé ne fournit ni les efforts ni la durée de vie souhaitée. Le choix de la référence W 61902
est donc justifié par l'encombrement et par la compatibilité des diamètres avec la vis $\varnothing10$, non par
un calcul de charge dynamique équivalente; une copie qui l'indique montre qu'elle sait distinguer un
choix de conception d'un choix vérifié.
## Bilan méthodologique

Ce que le sujet évalue, au-delà des connaissances :
— **la capacité à extraire une donnée d'un document ressource** et à la confronter à une
performance annoncée. Trois questions au moins (Q1.6 contre le DR I, Q1.12 contre le DR I,
Q1.14 contre le DR V) ne prennent leur sens que par cette confrontation;
— **la rigueur du vocabulaire normalisé** : incrémental / absolu, forme / orientation / position
/ battement, taille locale à deux points, mise en position / maintien en position, mouvement de
coupe / mouvement d'avance. Chaque terme mal employé est une information fausse transmise
au correcteur;
— **le passage du modèle au réel** : la fermeture géométrique de Q1.7 (et non une étude en
vitesses), l'hyperstatisme de Q1.9 traduit en surfaces restreintes en Q1.11, l'indice d'Ashby de
Q2.6 traduit en pente de droite en Q2.7, l'analyse de coût de Q2.12 traduite en une orientation
de plateau en Q2.14. À chaque fois, la question suivante utilise le résultat de la précédente;
— **l'aptitude à trancher** : Q2.7, Q2.13 et Q2.14 n'ont pas de réponse unique. Ce qui est noté,
c'est l'existence d'un critère explicite, d'une comparaison chiffrée et d'une conclusion assumée —
la copie qui expose les deux options sans choisir perd autant que celle qui choisit sans justifier.
