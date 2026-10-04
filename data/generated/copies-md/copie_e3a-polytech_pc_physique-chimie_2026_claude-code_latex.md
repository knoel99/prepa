# Corrigé — Physique et Chimie

e3a Polytech, session 2026 — filière PC
Physique en Scandinavie; composition et synthèse de deux molécules du vivant

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document est donc une copie IA rédigée à partir du seul sujet et des programmes
officiels de physique et de chimie de la filière PC (et, pour les prérequis de première année, PCSI) :
ce n'est pas un corrigé du jury. Le troisième bloc de chaque question, « Commentaire du correcteur
», signale les pièges intrinsèques à la question — hypothèse à ne pas oublier, cas particulier, erreur
de calcul classique — sans jamais invoquer une statistique ou une remarque de jury qui n'existe pas
encore.

**Thème et fil directeur.** Le sujet associe une partie de physique et une partie de chimie, tramées
par un fil culturel scandinave. En physique, trois parties suivent une même démarche à trois échelles
de longueur : les lignes de champ du noyau terrestre (partie I), un modèle atomique historique pour
expliquer une couleur d'aurore (partie II, modèle de Bohr), puis les vagues d'un fjord (partie III,
mécanique des fluides et ondes de gravité) — dans chaque partie on écrit une loi ou une équation
locale puis on en tire une conséquence quantifiée, comparée à une donnée numérique fournie par
l'énoncé. En chimie, le problème 1 étudie la matière organique du vin rouge (synthèse du resvératrol
par couplage de Heck, puis dosage colorimétrique des polyphénols totaux); le problème 2 synthétise
l'acide aspartique par la voie classique du malonate, puis étudie la cinétique de sa racémisation
post-mortem, utilisée en datation biochimique.

**Carte stratégique.** Le rapport du jury n'existant pas, cette carte s'appuie uniquement sur la
structure du sujet.
— **Physique, partie I** (Q1 à Q8) : les questions 1 à 3 sont du cours pur (Maxwell, lignes de champ,
théorème d'Ampère) et doivent être expédiées sans hésitation. Les questions 4 et 5 (projection
dans la base sphérique, analyse dimensionnelle) sont le cœur technique de la partie : une erreur
de projection de $M\vec$ s'y propage jusqu'à la question 8. Les questions 7 et 8 réutilisent le résultat
de la question 4 : la valeur numérique fournie ( $B(A) = 1,4 \cdot 10^{-7}$ T) permet de valider sa propre
expression avant de poursuivre.
— **Physique, partie II** (Q9 à Q14) : enchaînement classique (moment cinétique, PFD, quantification) qui se déroule sans accroc jusqu'à la question 13; la question 14 est une question de
synthèse et de recul critique qui ne demande aucun calcul supplémentaire.
— **Physique, partie III** (Q15 à Q21) : la difficulté est concentrée dans l'enchaînement Q18–Q20
(linéarisation, notation complexe, condition à la limite en $z = 0$); une erreur de signe y fausse la
relation de dispersion finale. Les questions 15, 16, 17, 21 sont plus courtes et sécurisables d'abord.
— **Chimie, problème 1** : la partie I (Q22 à Q26) est un problème de mécanisme organométallique
guidé pas à pas par le document 1 — le cycle catalytique se lit littéralement, aucune connaissance
hors énoncé n'est nécessaire. La partie II (Q27 à Q30) est un dosage classique; la question 29
(lecture de droite d'étalonnage) est la question la plus productrice de points du problème 1 et
exige la plus grande rigueur sur les facteurs de dilution et les unités.
— **Chimie, problème 2** : la partie I (Q31 à Q36) est une synthèse multi-étapes exigeante (dix
étapes) mais chaque question ne porte que sur une ou deux étapes voisines : il n'est pas nécessaire
d'avoir élucidé toute la synthèse pour répondre à une question donnée. La partie II (Q37 à Q43)

est un problème de cinétique autonome : les questions 38 à 41 se traitent comme un exercice de
cinétique classique, indépendamment du contexte biochimique.
Compte tenu de la longueur du sujet (43 questions, deux disciplines, 4 heures), le rythme est le
facteur limitant : mieux vaut traiter complètement les trois quarts du sujet que bâcler l'ensemble.
## Physique — Physique en Scandinavie

Partie I — Magnétisme terrestre et aurores polaires

**Question 1**

**Stratégie.** Question de restitution : les quatre équations de Maxwell sous forme locale, avec leur
nom.
**Rédaction.**
Maxwell–Gauss : $div E\vec = \frac{\rho}{\epsilon_{0}}$

Maxwell–flux (Maxwell–Thomson) : $div B\vec = 0$

Maxwell–Faraday : $-r\rightarrow otE\vec = -\frac{\partial B\vec}{\partial t}$

Maxwell–Ampère : $-r\rightarrow otB\vec = \mu_{0}\vec{\jmath}+ \mu_{0}\epsilon_{0}\frac{\partial E\vec}{\partial t}$

$\square$

**Commentaire du correcteur.** Question de cours strict : les quatre équations doivent être sues
avec leur nom, comme le demande l'énoncé — une équation juste mais non nommée est incomplète.
Piège classique : oublier le courant de déplacement $\mu_{0}\epsilon_{0} \partial E\vec/\partial t$ dans Maxwell–Ampère, seul terme
qui distingue le régime variable du régime stationnaire.

**Question 2**

**Stratégie.** Rappeler la définition d'une ligne de champ, puis appliquer la règle de la main droite
aux trois géométries classiques de première année.
**Rédaction.** Une ligne de champ magnétique est une courbe orientée telle qu'en chacun de ses
points $M$, le champ $B\vec(M)$ lui soit tangent : si $d\vec\ell$ désigne un déplacement élémentaire le long de la
courbe, $d\vec\ell \wedge B\vec(M) = \vec0$.

$I$

$I$ axe

solénoïde long

fil rectiligne infini spire circulaire

**Figure 1** – Allure des lignes de champ magnétique : fil rectiligne infini (deux cercles à des distances
différentes du fil), spire circulaire (deux lignes se refermant en dehors du plan de la spire, cas
particulier d'un dipôle) et solénoïde long (lignes parallèles et serrées à l'intérieur, rares et évasées à
l'extérieur). Le sens de $I$ est choisi arbitrairement comme indiqué par les flèches sur le conducteur;
le sens des lignes de champ s'en déduit par la règle de la main droite.

— Fil infini : lignes de champ circulaires, centrées sur le fil, contenues dans des plans perpendiculaires à celui-ci.
— Spire circulaire : les lignes traversent la spire perpendiculairement à son plan (sens donné par la
règle de la main droite appliquée à $I$), puis se referment largement à l'extérieur — topologie de
dipôle magnétique.
— Solénoïde long : à l'intérieur, lignes parallèles à l'axe, resserrées, pratiquement uniformes loin
des bords; à l'extérieur, champ quasi nul, lignes rares et très évasées, comme pour un barreau
aimanté.
$\square$

**Commentaire du correcteur.** Piège usuel : oublier que les lignes de champ magnétique sont
toujours fermées (conséquence de $div B\vec = 0$, absence de charge magnétique) — contrairement aux
lignes de champ électrique, qui partent des charges positives et n'ont pas besoin de se refermer.
Deuxième piège : appliquer la règle de la main droite au mauvais vecteur directeur (c'est le sens de
$I$ le long du conducteur, jamais le sens de circulation dans un plan arbitraire, qui oriente le pouce).

**Question 3**

**Stratégie.** Invariances et symétries du problème, puis théorème d'Ampère sur un contour circulaire entourant le fil.
**Rédaction.** Le système « fil infini parcouru par $I$ » est invariant par translation selon $(Oz)$
et par rotation autour de $(Oz)$ : $B\vec$ ne dépend donc que de $r$. Le plan contenant $M$ et le fil (plan
$(M,\vec{e}_{r},\vec{e}_{z})$) est plan de symétrie des courants, donc $B\vec(M)$, qui est un pseudovecteur (champ créé
par des courants), lui est perpendiculaire : $B\vec(M) = B(r)\vec{e}_{\theta}$.

On applique le théorème d'Ampère sur un cercle $\mathcal{C}$ de rayon $r$, centré sur le fil, dans un plan
perpendiculaire à $(Oz)$, orienté par $\vec{e}_{\theta}$ (cohérent avec $\vec{e}_{z}$ via la règle de la main droite) :

$\oint_{\mathcal{C}} B\vec \cdot d\vec\ell = B(r) \times 2\pi r = \mu_{0}I_{enlacé} = \mu_{0}I.$

D'où, en tout point de l'espace (hors du fil) :

$B\vec(M) = \frac{\mu_{0}I}{2\pi r} \vec{e}_{\theta}$

$\square$

**Commentaire du correcteur.** L'étape qui rapporte le plus de points est la justification de la
direction de $B\vec$ par argument de symétrie avant d'invoquer Ampère : citer Ampère sans avoir établi

que $B\vec = B(r)\vec{e}_{\theta}$ ne permet pas de sortir $B(r)$ de l'intégrale. Piège classique : oublier de vérifier que
le contour d'Ampère enlace bien tout le courant $I$ (ici trivial, un seul fil, mais le réflexe doit être
systématique).

**Question 4**

**Stratégie.** Projeter $M\vec = -M\vec{e}_{z}$ dans la base sphérique locale $(\vec{e}_{r},\vec{e}_{\theta},\vec{e}_{\varphi})$, l'injecter dans la
formule du dipôle fournie, puis identifier le préfacteur numérique à $\theta = 0$ (pôle Nord géographique)
pour retrouver $M$.
**Rédaction.** Dans la base sphérique, $\vec{e}_{z} = cos\theta\vec{e}_{r} - sin\theta\vec{e}_{\theta}$, donc $M\vec = -M\vec{e}_{z} = -M cos\theta\vec{e}_{r} +$
$M sin\theta\vec{e}_{\theta}$, et $M\vec \cdot \vec{e}_{r} = -M cos\theta$. En reportant dans la formule fournie, au point $P$ de la surface
terrestre ( $r = R_{T}$) :

$B\vec(P) = \frac{\mu_{0}}{4\pi R^{3}}_{T}\Bigl[3(-M cos\theta)\vec{e}_{r} - (-M cos\theta\vec{e}_{r} + M sin\theta\vec{e}_{\theta})\Bigr] = \frac{\mu_{0}}{4\pi R^{3}}_{T}\Bigl[ - 2M cos\theta\vec{e}_{r} - M sin\theta\vec{e}_{\theta}\Bigr].$

$B_{r}(P) = -\frac{\mu_{0}M cos\theta}{2\pi R^{3}}, B_{\theta}(P) = -\frac{\mu_{0}M sin\theta}{4\pi R^{3}}, B_{\varphi}(P) = 0$

$T T$
Au pôle Nord géographique, $\theta = 0$ : $B_{\theta} = 0$ et $\vert B_{r}(\theta = 0)\vert = \frac{\mu_{0}M}{2\pi R^{3}}_{T} = B_{0}$, d'où

$3 22 2$
$M = \frac{2\pi R_{T}B_{0}}{\mu_{0}} = \frac{2\pi \times (6,4 \cdot 10^{6})^{3} \times 6,0 \cdot 10^{-5}}{4\pi \cdot 10^{-7}} \approx 7,9 \cdot 10$ A $\cdot$ m $,$

valeur bien conforme à celle du tableau 1. $\square$

**Commentaire du correcteur.** Le point technique décisif est la décomposition de $\vec{e}_{z}$ dans la base
sphérique locale (elle-même fonction de $\theta$ et $\varphi$, mais $\vec{e}_{\varphi}$ n'intervient pas ici par symétrie azimutale) :
une erreur de signe dans $\vec{e}_{z} = cos\theta\vec{e}_{r} - sin\theta\vec{e}_{\theta}$ change le signe de $B_{\theta}$ et rend incohérente la suite
(Q6, Q7). Deuxième piège : oublier que $M$ dans l'énoncé du tableau 1 est une valeur positive, alors
que le vecteur $M\vec$ pointe vers le Sud — il faut raisonner sur les normes à l'instant de l'application
numérique.

**Question 5**

$\alpha \beta$
**Stratégie.** Analyse dimensionnelle sur $M = j R_{N}$, puis calcul de $j$ et comparaison à un courant
filaire usuel.
**Rédaction.** $[M] =$ A $\cdot m^{2}$ ; $j$ est une densité volumique de courant, $[j] =$ A $\cdot m^{-2}$ ; $[R_{N}] =$ m.
En écrivant $[M] = [j]^{\alpha}[R_{N}]^{\beta}$ :

A $\cdot m^{2} = A^{\alpha} \cdot m^{-2\alpha+\beta} =\Rightarrow \alpha = 1, -2 + \beta = 2 =\Rightarrow \beta = 4.$

$M = j R_{N}^{4}$

(Cohérent avec le résultat classique $\vec{m} = \frac{1}{2} \int\int\int \vec{r} \wedge \vec{\jmath}d\tau$ : le bras de levier $r$ apporte un facteur de
longueur supplémentaire au volume $R_{N}^{3}$.)

D'où
$j = \frac{M}{R^{4}} = \frac{7,9 \cdot 10^{22}}{(5,0 \cdot 10^{5})^{4}} = \frac{7,9 \cdot 10^{22}}{6,25 \cdot 10^{22}} \approx 1$ A $\cdot m^{-2}.$

$N$
Pour le fil conducteur, $j_{fil} = i/s = 10 \cdot 10^{-3}/10^{-6} = 10^{4}$ A $\cdot m^{-2}$.

$j_{noyau} \approx 1$ A $\cdot m^{-2} \ll j_{fil} = 10^{4}$ A $\cdot m^{-2}$

$\square$

**Commentaire du correcteur.** Les courants géomagnétiques sont environ dix mille fois plus
faibles, par unité de surface, qu'un courant de quelques milliampères dans un fil de laboratoire : le
noyau terrestre compense cette faible densité par un volume gigantesque ( $R_{N}^{4}$ et non $R_{N}$ dans la
formule). Piège : se tromper d'exposant en oubliant le facteur de bras de levier (croire $\beta = 3$, volume
seul) — l'analyse dimensionnelle rigoureuse est la seule protection contre cette erreur.

**Question 6**

**Stratégie.** Dessiner le dipôle géomagnétique dans le plan méridien $(yOz)$ à partir de $M\vec = -M\vec{e}_{z}$,
puis comparer à la figure 2 (magnétosphère réelle, déformée par le vent solaire).
**Rédaction.**

$z$ (Nord)

$M\vec$
$y$

Terre

**Figure 2** – Lignes de champ du dipôle géomagnétique dans le plan méridien $(yOz)$. Comme $M\vec =$
$-M\vec{e}_{z}$, les lignes émergent au voisinage du pôle Sud géographique (là où pointe $M\vec$ ) et entrent au
voisinage du pôle Nord géographique — orientation opposée à celle d'un barreau aimanté dont le
pôle nord magnétique serait au nord géographique.

Deux différences essentielles avec les lignes de la figure 2 :
— Le dipôle pur est symétrique par rotation autour de $(Oz)$ et par renversement gauche-droite
(aucune direction privilégiée dans le plan équatorial) : les lignes s'étendent à l'infini de façon
identique de tous côtés. La figure 2 montre au contraire une dissymétrie jour/nuit très marquée :
les lignes sont comprimées côté vent solaire (magnétopause proche) et étirées en une longue queue
magnétosphérique du côté opposé.
— Le dipôle pur ne présente aucune frontière : les lignes fermées s'étendent sans limite. La figure 2
fait apparaître une frontière physique, la magnétopause, au-delà de laquelle le champ n'est plus
dominé par la Terre mais par le vent solaire; certaines lignes y sont « ouvertes » (reconnexion
aux cornets polaires) alors qu'aucune ligne du modèle dipolaire pur ne l'est.
$\square$

**Commentaire du correcteur.** Le modèle dipolaire statique de cette partie est une idéalisation
utile pour un calcul de champ, mais ne rend absolument pas compte de la dynamique du vent solaire :
le confondre avec la réalité observée en figure 2 est l'erreur conceptuelle principale de la partie I.
Piège de dessin : plusieurs candidats orientent les lignes en sens inverse en oubliant que $M\vec$ pointe
vers le Sud et non vers le Nord.

**Question 7**

**Stratégie.** Point A dans le plan équatorial : $\theta = \pi/2$. Réutiliser les expressions de la question 4
avec $r = d = 6R_{T}$.
**Rédaction.** Le plan équatorial est le plan $\theta = \pi/2$, donc

$\theta = \frac{\pi}{2}$

D'après la question 4, avec $cos\theta = 0$ et $sin\theta = 1$ :

$B\vec(A) = -\frac{\mu_{0}M}{4\pi d^{3}} \vec{e}_{\theta}, B_{r} = B_{\varphi} = 0$

Numériquement, en réutilisant $B_{0} = \mu_{0}M/(2\pi R_{T}^{3})$ :

$B(A) = \frac{\mu_{0}M}{4\pi(6R_{T})^{3}} = \frac{B_{0}}{2 \times 216} = \frac{6,0 \cdot 10^{-5}}{432} \approx 1,4 \cdot 10^{-7}$ T$,$

en accord avec la valeur fournie. $\square$

**Commentaire du correcteur.** Ce champ est environ 400 fois plus faible que $B_{0}$ au sol : à
$6R_{T}$, le champ dipolaire terrestre est déjà très ténu, du même ordre de grandeur que le champ
interplanétaire résiduel — ce qui rend plausible qu'un équilibre de pression avec le vent solaire
s'établisse précisément dans cette région (la magnétopause). Vérifier la valeur numérique fournie par
l'énoncé avant de poursuivre est le meilleur moyen de détecter une erreur de projection commise en
question 4.

**Question 8**

**Stratégie.** Mouvement d'une particule chargée dans un champ uniforme $B\vec = B\vec{e}_{z}$ : force de
Lorentz purement magnétique, trajectoire circulaire dans le plan perpendiculaire à $B\vec$ ; déterminer
le sens de rotation pour proton et électron par la loi de la quantité de mouvement, puis le rayon par
le PFD.
**Rédaction.** Le poids est négligeable devant la force magnétique (particule chargée, vitesse élevée) : $m\frac{d\vec v}{dt} = q\vec{v} \wedge B\vec$. Pour $B\vec = B\vec{e}_{z}$ et un mouvement initial dans le plan $(xOy)$, la trajectoire

reste dans ce plan (force toujours perpendiculaire à $B\vec$) et est circulaire uniforme (force purement
centripète, de norme constante puisque $v$ est constante : le champ magnétique ne travaille pas). En
projetant sur la base cylindrique locale $(\vec{e}_{r},\vec{e}_{\theta},\vec{e}_{z})$ associée à la trajectoire circulaire de rayon $r_{c}$,
l'accélération centripète $-\frac{v^{2}}{r_{c}}\vec{e}_{r}$ est fournie par $q\vec{v} \wedge B\vec$ :

$-m\frac{v^{2}}{r_{c}} = q v B ($ projection radiale, avec $\vec{v} = v\vec{e}_{\theta}) =\Rightarrow r_{c} = \frac{mv}{\vert q\vert B}.$

Le sens de rotation dépend du signe de $q$ : pour le proton ( $q = +e$), $F\vec = q\vec{v}\wedge B\vec$ courbe la trajectoire
dans le sens horaire vu depuis $+\vec{e}_{z}$ ; pour l'électron ( $q = -e$), c'est le sens antihoraire. Sur la figure 5,
les deux particules incidentes, arrivant avec des vitesses obliques dans le plan $(xOy)$ depuis la région
de vent solaire, sont donc déviées en sens opposés dès qu'elles pénètrent dans la magnétosphère :
elles décrivent un arc de cercle qui les ramène rapidement vers la région de champ quasi nul, sans
pénétrer profondément — c'est ce mécanisme de rebroussement systématique, pour toute particule
incidente, qui constitue le « bouclier » magnétique.

**magnétopause**

**vent solaire** $B\vec = B\vec{e}_{z}$ **(magnétosphère)**
$\vec{v}^{i}(p)$ **proton**

$\vec{v}_{i}(e^{-})$

**électron**

**Figure 3** – Trajectoires (sans souci d'échelle réel des rayons) : le proton tourne dans le sens horaire,
l'électron dans le sens antihoraire vus depuis $+\vec{e}_{z}$ ; les deux particules rebroussent chemin vers la
région de vent solaire.

Rayons numériques, avec $B = B(A) = 1,4 \cdot 10^{-7}$ T et $v = 7,0 \cdot 10^{5}$ m $\cdot s^{-1}$ :

$r_{c}(p) = \frac{m_{p}v}{eB} = \frac{2000 \times 9,1 \cdot 10^{-31} \times 7,0 \cdot 10^{5}}{1,6 \cdot 10^{-19} \times 1,4 \cdot 10^{-7}} \approx 6 \cdot 10^{4}$ m $= 60$ km$,$

$r_{c}(e^{-}) = \frac{m_{e}v}{eB} = \frac{9,1 \cdot 10^{-31} \times 7,0 \cdot 10^{5}}{1,6 \cdot 10^{-19} \times 1,4 \cdot 10^{-7}} \approx 3 \cdot 10^{1}$ m $= 30$ m$.$

$r_{c}(p) \approx 60$ km$, r_{c}(e^{-}) \approx 30$ m

$\square$

**Commentaire du correcteur.** Le rapport $r_{c}(p)/r_{c}(e^{-}) = m_{p}/m_{e} = 2000$ est immédiat une
fois la formule établie : c'est un bon moyen de vérifier l'application numérique sans la refaire deux
fois. Le point physique important est que ces deux rayons, même celui du proton, restent très petits
devant les distances caractéristiques de la magnétosphère (le rayon terrestre $R_{T} = 6400$ km, et a
fortiori la distance $6R_{T}$ à la magnétopause) : les particules rebroussent donc bien avant d'avoir pu
s'enfoncer significativement, ce qui justifie a posteriori l'image du « bouclier ». Piège : oublier de
préciser le sens de rotation opposé des deux particules, qui est la clef qualitative de la question.

**Partie II — Ångström, Rydberg... et Bohr**

**Question 9**

**Stratégie.** Utiliser la conservation du moment cinétique (force centrale) pour montrer la planéité,
puis le théorème du moment cinétique projeté pour l'uniformité du mouvement circulaire.
**Rédaction.** La seule force subie par l'électron est la force de Coulomb exercée par le proton
fixe en $O$ : $F\vec = -\frac{e^{2}}{4\pi\epsilon_{0}r^{2}}\vec{e}_{r}$, une force centrale (toujours dirigée vers $O$). Le moment cinétique en $O$

vérifie
$\frac{dL\vec_{O}}{dt} = -O-M\rightarrow \wedge F\vec = -\frac{e^{2}}{4\pi\epsilon_{0}r^{2}} \vec{r} \wedge \vec{e}_{r} = \vec0$

(puisque $\vec{r} = r\vec{e}_{r}$ est colinéaire à $\vec{e}_{r}$) : $L\vec_{O}$ est donc un vecteur constant, en norme et en direction.
Sc$--$ oi $\rightarrow$ làiné $t$ a $=$ ire $0\vec$,à$-O\vec{e}-_{z}M\rightarrow$; $($ p $0$ a$)$ r$--$ ec $\rightarrow$ ton $\vec{v}$ s $($ e $0$ r$)$ vas $\bigl($ ot$-$ in$-$ o $\rightarrow$ tnt,o $L\vec u_{O}$ s $($ d $t)$ eu $=$ x $Ld_{0}$ a $\bigr)$ n $\vec{e}_{z}$ s pleouprlatnou $(x$ t $Ot$. $y$ O$)$,r,alpoarrs d $L\vec é^{O}$ fi $($ n $0$ i$)$ tio $=$ n $m$ d $u^{e}-O$ p$-$ r $M\rightarrow$ od $($ u $0)$ it $\wedge$ ve $\vec{v}$ c $($ t $0$ o$)$ rieeslt,

$OM(t) \cdot L_{O}(t) = OM(t) \cdot OM(t) \wedge m_{e}\vec{v}(t) = 0$ (produit mixte avec un vecteur répété) : donc
$-O-M\rightarrow(t) \cdot \vec{e}_{z} = 0$ à tout instant, c'est-à-dire $z(t) = 0$ : la trajectoire reste dans le plan $(xOy)$. $\square$

Pour l'uniformité, on décompose l'accélération en coordonnées polaires dans ce plan : la composante orthoradiale du PFD s'écrit $m_{e}(r\ddot{\theta}+ 2r\dot\dot{\theta}) = F_{\theta} = 0$ (la force est purement radiale). Sur une

orbite circulaire, $r = r_{n}$ est constant donc $r\dot = 0$, d'où $m_{e}r_{n}\ddot{\theta} = 0$, soit $\ddot{\theta} = 0$ : la vitesse angulaire $\dot{\theta}$
est constante, donc $v = r_{n}\dot{\theta}$ aussi. Le mouvement circulaire est bien uniforme. $\square$

**Commentaire du correcteur.** L'argument le plus solide (et le plus rapide) pour la planéité
est la conservation vectorielle de $L\vec_{O}$, pas un argument de symétrie vague : il faut explicitement
écrire le produit mixte nul $\vec{r} \cdot (\vec{r} \wedge \vec{v}) = 0$. Piège classique : confondre « la force est centrale donc
le mouvement est plan » (vrai mais non justifié) avec la démonstration rigoureuse demandée par
l'énoncé (« montrer que »).

**Question 10**

**Stratégie.** PFD projeté sur $\vec{e}_{r}$ pour une trajectoire circulaire uniforme : la seule accélération est
centripète.
$2$
**Rédaction.** Sur l'orbite circulaire de rayon $r_{n}$, $\vec{a} = -\frac{v_{n}}{r_{n}}\vec{e}_{r}$. Le PFD projeté radialement donne

$-m_{e}\frac{v_{n}}{r_{n}} = -\frac{e^{2}}{4\pi\epsilon_{0}r^{2}} =\Rightarrow v_{n} = \surd_{\frac{e}{4\pi\epsilon_{0}m_{e}r_{n}}}$
$2$

$n$
$\square$

**Commentaire du correcteur.** Question de calcul direct; le seul piège est un facteur 2 oublié
dans $4\pi\epsilon_{0}$ si l'on part de $F = \frac{1}{4\pi\epsilon_{0}} \frac{e^{2}}{r^{2}}$ sans vérifier la formule de Coulomb au préalable.

**Question 11**

**Stratégie.** Combiner $v_{n}$ (Q10) avec les définitions usuelles de $E_{c}$ et $E_{p}$.
**Rédaction.**
$E_{c} = \frac{1}{2}m_{e}v_{n}^{2} = \frac{e^{2}}{8\pi\epsilon_{0}r_{n}}, E_{p} = -\frac{e^{2}}{4\pi\epsilon_{0}r_{n}} ($ potentiel nul à l'infini$),$

$E_{n} = E_{c} + E_{p} = \frac{e^{2}}{8\pi\epsilon_{0}r_{n}} - \frac{e^{2}}{4\pi\epsilon_{0}r_{n}} = -\frac{e^{2}}{8\pi\epsilon_{0}r_{n}}$

$\square$

**Commentaire du correcteur.** On retrouve la relation générale du problème de Kepler/Coulomb attractif, $E_{p} = 2E_{c}$ en valeur absolue et $E_{méc} = -E_{c}$ (théorème du viriel pour un
potentiel en $1/r$) : vérifier cette relation est un moyen rapide de contrôler le résultat sans recalculer.

**Question 12**

**Stratégie.** Combiner la quantification $L_{O} = n\hslash$ avec l'expression de $v_{n}$ (Q10) pour isoler $r_{n}$,
puis reporter dans $E_{n}$.
**Rédaction.** La quantification donne $L_{O} = m_{e}v_{n}r_{n} = n\hslash$, soit $v_{n} = \frac{n\hslash}{m_{e}r_{n}}$. En égalant avec

l'expression de la question 10 et en élevant au carré :

$\frac{n^{2}\hslash^{2}}{m^{2}r^{2}} = \frac{e^{2}}{4\pi\epsilon_{0}m_{e}r_{n}} =\Rightarrow n \hslash \cdot 4\pi\epsilon_{0} = e m_{e}r_{n} =\Rightarrow r_{n} = a_{0} n , a_{0} = \frac{4\pi\epsilon_{0}\hslash}{m_{e}e^{2}}$
$2 2 2 2 2$

$e n$
En reportant dans $E_{n} = -\frac{e^{2}}{8\pi\epsilon_{0}r_{n}}$ :

$4$
$E_{n} = -\frac{e^{2}}{8\pi\epsilon_{0}a_{0}n^{2}} = -\frac{E_{0}}{n^{2}}, E_{0} = \frac{e^{2}}{8\pi\epsilon_{0}a_{0}} = \frac{m_{e}e}{32\pi^{2}\epsilon^{2}\hslash^{2}}$

$0$

$\square$

Deux conséquences physiques :
— Les rayons d'orbite ne forment pas un continuum mais une suite discrète $a_{0}n^{2}$ : l'atome ne peut
pas s'effondrer continûment (contrairement à la prédiction de l'électromagnétisme classique, qui
imposerait un rayonnement continu et une chute en spirale vers le noyau) — la distance minimale
est $a_{0}$ (rayon de Bohr, $n = 1$).
— Ldp'leiusotnônitisvaqetuaiou'unxn)d:s'pcéenecceitrrgeeixepcoslionqntuitnequlu'.eaxnisttifienésc,endé'guantisfpse(céttraetsdeliérsa)ieestdtiesncrdeetnetnvéemrsis $0$ siqounaentde $n$ n $\rightarrow$ abs $\infty$ orp(tsieouni,l

$\square$

**Commentaire du correcteur.** Le piège de calcul le plus fréquent est de perdre un facteur lors
de l'élévation au carré de l'égalité des deux expressions de $v_{n}$ : il faut prendre soin de bien isoler
$r_{n}$ avant de reporter dans $E_{n}$, plutôt que de mélanger les deux relations. Les deux conséquences
physiques demandées ne sont pas de simples redites du calcul : elles doivent expliciter en mots ce
que le calcul apporte (stabilité de l'atome, spectre discret).

**Question 13**

$E -$ **St** $E$ **ra**, **té** à **g** r **i** é **e** e**.** xPphriomtoenr eénm $1$ is$/\lambda$ lo.rs de la transition $p \rightarrow n$ ( $p > n$) : conservation de l'énergie, $h\nu =$
$p n$
**Rédaction.** Lors du passage du niveau $p$ (moins lié) au niveau $n$ ( $n < p$, plus lié), le photon
émis emporte l'énergie

$h\nu = E_{p} - E_{n} = -\frac{E_{0}}{p^{2}} - \Bigl( - \frac{E_{0}}{n^{2}}\Bigr) = E_{0} \bigl(\frac{1}{n^{2}} - \frac{1}{p^{2}}\bigr) > 0 ($ car $p > n).$

Avec $\nu = c/\lambda_{p\rightarrow n}$ : $\bigl( \bigr)$
$\frac{1}{\lambda_{p\rightarrow n}} = \frac{E_{0}}{hc} \frac{1}{n^{2}} - \frac{1}{p^{2}} =\Rightarrow R_{\infty} = \frac{E_{0}}{hc}$

$\square$

**Commentaire du correcteur.** Bien vérifier le sens physique de la transition : le photon est
émis quand l'électron descend d'un niveau moins lié ( $p$, plus grand) vers un niveau plus lié ( $n$, plus
petit), pas l'inverse — une inversion de $n$ et $p$ dans la formule donnerait une énergie négative, signe
d'une erreur.

**Question 14**

**Stratégie.** Comparer 557,7 nm aux deux raies de Balmer données; discuter les limites du modèle
de Bohr; interpréter $\psi(x,t)$.
rlaiqsué **R** ermi **é** e **d** edn **a** et **ct** B5 **i** 5 **o** a7l **n** m,7**.** eLnremess,tdmeuuanxiesrsaauuiietcseunfdoeiuscrtnrraèietness,idt $\lambda$ ie $o^{3}n^{\rightarrow}$ l $o^{2}$ ndge $=$ uBe $6$ ua $5$ rl $6$ ms$,3$ der'on(nm $p$ de $\rightarrow$ etqu $\lambda ni^{4\rightarrow}$ d $=é^{2}$ c $2$ r $=$)oînt $4$ e $8$ d $6$ et$,$ o $2$ fmançbmoen,smeunrocnacoedttroteennetvaanlvueeumcré $p$-:

(656,3 nm pour $p = 3$, 486,2 nm pour $p = 4$, puis des valeurs de plus en plus rapprochées et toutes
inférieures à 486,2 nm pour $p \geqslant 5$) : il n'existe donc aucune valeur entière de $p$ donnant $\lambda = 557,7$
nm dans cet intervalle.

La raie verte d'Ångström (557,7 nm) ne peut pas être attribuée à l'hydrogène atomique.

(Elle est en réalité due à une transition de l'oxygène atomique, hors du cadre de ce modèle.) $\square$

Deux défauts du modèle de Bohr :

— Il ne s'applique qu'aux systèmes hydrogénoïdes à un seul électron; il est incapable de rendre
compte des atomes polyélectroniques, des structures fines, ou du couplage spin-orbite.
— La quantification $L_{O} = n\hslash$ est un postulat **ad hoc**, sans justification théorique : le modèle impose
des trajectoires classiques parfaitement définies (position et vitesse connues simultanément), ce
qui contredit l'inégalité de Heisenberg spatiale.
$\square$

$\psi(x,t)$ est la **fonction d'onde** associée à la particule : $\vert\psi(x,t)\vert^{2} dx$ est la probabilité de trouver
la particule entre $x$ et $x + dx$ à l'instant $t$. Comme $\int_{-\infty}^{+\infty} \vert\psi(x,t)\vert^{2} dx = 1$ (normalisation, sans

dimension), la dimension de $\psi$ en une dimension d'espace est

$[\psi] = L^{-1/2} ($ soit $m^{-1/2})$

$\square$

**Commentaire du correcteur.** La conclusion « pas de Balmer possible » doit être justifiée par
la **monotonie décroissante** de la série (les raies se resserrent en dessous de 486,2 nm sans jamais
remonter), pas seulement par le constat numérique brut que 557,7 diffère des deux valeurs fournies.
Sduenrsliatéddiempenrosbioanbidlieté $\psi$—: dle'opùièlg'eexpesotsadn'tou$-$ b $1$ li$/$ e $2$ r eqtuneocn'e$-$ st $1$. $\vert\psi\vert^{2}$, et non $\psi$, qui a la dimension d'une

**Partie III — Ondes de gravité dans un fjord norvégien**

**Question 15**

**Stratégie.** Comparer, dans l'équation de Navier-Stokes, le terme convectif (inertiel) au terme
visqueux par analyse d'ordres de grandeur.
**Rédaction.** Avec une vitesse caractéristique $U$ et une longueur caractéristique $L$ :

$\Vert\rho(\vec{v} \cdot -$ g$-$ ra $\rightarrow$ d$)\vec{v}\Vert \sim \rho\frac{U^{2}}{L}, \Vert\eta\Delta\vec{v}\Vert \sim \eta\frac{U}{L^{2}}.$

Le nombre de Reynolds est le rapport de ces deux ordres de grandeur :

$R_{e} = \frac{\rho U^{2}/L}{\eta U/L^{2}} = \frac{\rho UL}{\eta}$

$\square$

Ce nombre sans dimension compare l'importance des forces d'inertie à celle des forces visqueuses :
$R_{e} \ll 1$ signale un écoulement dominé par la viscosité (laminaire, réversible), $R_{e} \gg 1$ un écoulement
dominé par l'inertie (généralement turbulent).
**Commentaire du correcteur.** L'erreur la plus fréquente est de comparer le terme instationnaire $\rho\partial\vec{v}/\partial t$ (qui donne un autre nombre sans dimension, le nombre de Strouhal, hors de propos ici)
apuoulrieoubdteuntirer $R$ me. convectif $\rho(\vec{v} \cdot -$ g$-$ ra $\rightarrow$ d$)\vec{v}$ : c'est bien ce dernier qu'il faut comparer au terme visqueux

$e$

**Question 16**

**Stratégie.** Écoulement parfait $\Leftrightarrow$ viscosité négligée : $\eta \rightarrow 0$ dans l'équation (1).

**Rédaction.**

$\rho\bigl(\frac{\partial\vec v}{\partial t} + (\vec{v} \cdot -$ g$-$ ra $\rightarrow$ d$)\vec{v}\bigr) = \rho\vec{g} - -$ g$-$ ra $\rightarrow$ d $P$ (équation d'Euler)

$\square$

**Commentaire du correcteur.** Point de vocabulaire à ne pas manquer : un fluide « parfait »
signifie non visqueux ( $\eta = 0$), pas incompressible — les deux hypothèses sont indépendantes, même
si l'énoncé les combine toutes deux dans la suite du problème.

**Question 17**

**Stratégie.** Écoulement à l'équilibre : vitesse nulle et stationnaire, l'équation d'Euler se réduit à
l'équilibre hydrostatique.
**Rédaction.** À l'équilibre, $\vec{v} = \vec0$ (donc les deux termes du membre de gauche de l'équation
d'Euler s'annulent) :

$\vec0 = \rho\vec{g} - -$ g$-$ ra $\rightarrow$ d $P_{e} =\Rightarrow -$ g$-$ ra $\rightarrow$ d $P_{e} = \rho\vec{g} = -\rho g\vec{e}_{z} =\Rightarrow \frac{dP_{e}}{dz} = -\rho g.$

En intégrant, avec $P_{e}(0) = P_{0}$ (pression atmosphérique à la surface non perturbée) :

$P_{e}(z) = P_{0} - \rho gz$

$\square$

**Commentaire du correcteur.** On retrouve la loi de la statique des fluides de PCSI : la pression
augmente quand on descend ( $z < 0$ sous la surface, donc $-\rho gz > 0$). Bien vérifier le signe : une
erreur de signe ici se propage jusqu'à la relation de dispersion finale (Q20).

**Question 18**

**Stratégie.** Linéariser l'équation d'Euler autour de l'équilibre en négligeant le terme convectif
(hypothèse de l'énoncé), et utiliser le résultat de Q17 pour simplifier le terme de pression.
**Rédaction.** On écrit $P = P_{e}(z) + p(x,z,t)$ et $\vec{v}$ la perturbation de vitesse (nulle à l'équilibre).
En négligeant $(\vec{v} \cdot -$ g$-$ ra $\rightarrow$ d$)\vec{v}$ dans l'équation d'Euler :

$\rho\frac{\partial\vec v}{\partial t} = \rho\vec{g} - -$ g$-$ ra $\rightarrow$ d $P = \rho\vec{g} - -$ g$-$ ra $\rightarrow$ d $P_{e} - -$ g$-$ ra $\rightarrow$ d $p.$

Or $-$ g$-$ ra $\rightarrow$ d $P_{e} = \rho\vec{g}$ (question 17), donc les deux premiers termes se compensent exactement :

$\rho\frac{\partial\vec v}{\partial t} = --$ g$-$ ra $\rightarrow$ d $p (2)$

$\square$

**Rédaction (suite).** Les formes sinusoïdales proposées sont justifiées par la linéarité de l'équation
(2) et de l'équation de continuité (l'incompressibilité) : toute solution physique peut se décomposer
en somme (série ou intégrale) de Fourier de telles ondes planes harmoniques, et il suffit d'étudier
une composante de Fourier générique $e^{j(\omega t-kx)}$.

En notation complexe, (2) projetée sur $\vec{e}_{x}$ et $\vec{e}_{z}$ donne, avec $\partial/\partial t \rightarrow j\omega$ et $\partial/\partial x \rightarrow -jk$ :

$\rho j\omega V_{x}(z) = jk f(z), \rho j\omega V_{z}(z) = -f^{\prime}(z).$

L'incompressibilité de l'écoulement s'écrit, sans démonstration :

$div\vec{v} = 0$

soit, en notation complexe et en 2D (pas de dépendance en $y$) : $-jk V_{x}(z) + V_{z}^{\prime}(z) = 0$, c'est-à-dire
$V_{x}(z) = \frac{1}{jk}V_{z}^{\prime}(z)$.

En combinant les deux relations issues de (2) avec cette dernière : de la première, $V_{x}(z) =$
$\frac{jk}{j\omega\rho}f(z) = \frac{k}{\omega\rho}f(z)$; en dérivant et en utilisant l'incompressibilité :

$V_{z}^{\prime}(z) = jk V_{x}(z) = \frac{jk^{2}}{\omega\rho}f(z).$

Par ailleurs, de la seconde relation, $V_{z}(z) = -\frac{f^{\prime}(z)}{j\omega\rho}$, donc $V_{z}^{\prime}(z) = -\frac{f^{\prime\prime}(z)}{j\omega\rho}$. En égalant les deux

expressions de $V_{z}^{\prime}(z)$ :

$-\frac{f^{\prime\prime}(z)}{j\omega\rho} = \frac{jk^{2}}{\omega\rho}f(z) =\Rightarrow -f^{\prime\prime}(z) = j^{2}k^{2}f(z) = -k^{2}f(z) =\Rightarrow \frac{d^{2}f(z)}{dz^{2}} - k^{2}f(z) = 0$

$\square$

$f$ fin $(z$ a$)$ **C** lee **o** s— **m** t l **m** roent **e** go **n** me **t** t **a** bi **i** el **r** re **e** sstu **d** rf **u** auc **c** ni **o** lee **r** é **r** dq **e** eu **c** pa **t** e **e** tri **u** od **r** nr**.** erLéue'nelnlfecahcetaneînu $f$ er,m $j$ sae(nnrstapc $j$ pormeélsp $j$ id $l^{2}$ eut $=$ e(l2$-$—) $1\rightarrow$)eseitnnucconomutrepssrtdesedseirbociuolithteéér: $\rightarrow$ elnacéveqéurriaafiptciioadnteioeennt

fiable.

**Question 19**

**Stratégie.** Résoudre l'équation différentielle linéaire d'ordre 2 en imposant le caractère borné
en profondeur ( $H \gg \lambda$, fjord profond), puis utiliser la continuité de la pression en $z = 0$ pour fixer
la constante, et enfin exploiter (2) pour obtenir $\psi(z)$.
**Rédaction.** La solution générale de $f^{\prime\prime} - k^{2}f = 0$ est $f(z) = C_{1}e^{kz} + C_{2}e^{-kz}$. Le fjord étant
tprrèosfopnrdoefounrd: (le $H$ te $\gg$ rm $\lambda$ e, $eo_{-}n_{kz}$ p,equuticdoinvseirdgéereqru $z$ an $\rightarrow$ d $z-\rightarrow\infty$)$-$, $\infty$ la p(ceartru $k$ rb $>$ at $0$ io)n, ddoeitpêrtersesieoxnclduo,itdorenscte $C$ r fi $=$ nie $0$.eInl
$2$
reste $f(z) = Ae^{kz}$ (avec $A = C_{1}$), et la perturbation réelle de pression s'écrit

$p(x,z,t) = Ae^{kz} cos(\omega t - kx)$

$\square$

Comme $a \ll \lambda$ et $k = 2\pi/\lambda$, on a $ka = 2\pi a/\lambda \ll 1$, donc

$e^{ka} \approx 1 + ka \approx 1$

La pression totale doit être continue à la surface libre réelle $z = h(x,t)$ : en développant $P_{e}(h) +$
$p(x,h,t)$ au premier ordre en $h$ (petit, car $a \ll \lambda$) autour de $z = 0$, et en utilisant $P_{e}(h) \approx P_{0} - \rho gh$
(Q17) ainsi que $p(x,h,t) \approx p(x,0,t)$ (car $e^{kh} \approx e^{ka} \approx 1$, l'écart entre évaluer en $z = 0$ ou $z = h$ est
négligeable à cet ordre), la pression côté air valant $P_{0}$ (vent nul, air non perturbé) :

$P_{0} - \rho gh(x,t) + p(x,0,t) = P_{0} =\Rightarrow p(x,0,t) = \rho g h(x,t).$

Avec $p(x,0,t) = Ae^{j(\omega t-kx)}$ et $h(x,t) = ae^{j(\omega t-kx)}$ (en notation complexe, $f(0) = A$) :

$A = a\rho g$

$\square$

Enfin, d'après (2) projetée sur $\vec{e}_{z}$ en notation complexe, $\rho j\omega V_{z}(z) = -f^{\prime}(z) = -Ak e^{kz}$, soit

$v(x,z,t) \cdot \vec{e}_{z} = V_{z}(z)e^{j(\omega t-kx)} = -\frac{Ak}{j\omega\rho}e^{kz} e^{j(\omega t-kx)} = -\frac{1}{j\omega\rho}\Bigl(Ak e^{kz}\Bigr)e^{j(\omega t-kx)},$

ce qui, comparé à la forme demandée $v \cdot \vec{e}_{z} = -\frac{1}{j\omega\rho}\psi(z)e^{j(\omega t-kx)}$, identifie

$\psi(z) = Ak e^{kz} = a\rho gk e^{kz}$

$\square$

$z_{k} 1 k = 1 (_{m^{-1})}$
$e -_{1}$
e $k = 2$ **(m )**
vit
ale
r
e $0.5$
d
uti
l
p
m
a
$0$
$-3 -2.5 -2 -1.5 -1 -0.5 0$
$z$ (profondeur, $z \leq 0$)

**F** $\vert z$ **i** $\vert$ **g**: **u** p **r** l **e** us **4** $k$– Desétcrgoriassnadnc(eloenxgpuoenuerntdi'eollneddeeclo'aumrtpel)i,tupdluesdelalahpoeurlteurebstatcioonnfi(n $p$ éeet $vp_{z}$ r)èsavdeec llaa psruorffoancdee—ur

comportement caractéristique de l'eau profonde ( $H \gg \lambda$).

**Commentaire du correcteur.** Le point le plus subtil de cette question est le rôle de $e^{ka} \approx 1$ :
il ne sert pas seulement d'approximation numérique isolée, il justifie que l'on puisse évaluer $p$ et $\vec{v}$
en $z = 0$ plutôt qu'en $z = h(x,t)$ dans la condition à la limite — c'est la linéarisation complète du
problème aux limites en surface libre. Piège classique : garder le terme $e^{-kz}$ (croissant en profondeur)
par erreur de signe dans la condition de finitude.

**Question 20**

**Stratégie.** Traduire la condition cinématique à l'interface, puis en déduire la relation de dispersion en identifiant les deux expressions de $v_{z}$ en $z = 0$.
**Rédaction.** La relation $\vec{v}(x,z,t) \cdot \vec{e}_{z} = \partial h/\partial t$ (en $z = 0$) traduit le fait que la surface libre est
une frontière matérielle : les particules de fluide qui s'y trouvent restent sur cette surface au cours
du temps (aucun fluide ne la traverse), donc la composante verticale de leur vitesse est exactement
la vitesse de déplacement de la surface.
En notation complexe : $v(x,0,t) \cdot \vec{e}_{z} = -\frac{1}{j\omega\rho}\psi(0)e^{j(\omega t-kx)} = -\frac{a\rho gk}{j\omega\rho}e^{j(\omega t-kx)} = \frac{j agk}{\omega}e^{j(\omega t-kx)}$

(en utilisant $-1/j = j$), tandis que $\partial h/\partial t = j\omega ae^{j(\omega t-kx)}$. En égalant :

$\frac{jagk}{\omega} = j\omega a =\Rightarrow \frac{gk}{\omega} = \omega =\Rightarrow \omega^{2} = gk =\Rightarrow \omega = (gk)^{1/2}, \beta = \frac{1}{2}$

$-_{2} -_{1} -_{2} \sqrt{gk} -_{1}$
Homogénéité : $[g] =$ m $\cdot$ s , $[k] =$ m , donc $[gk] =$ s et $[ ] =$ s $= [\omega]$ : la relation est bien
homogène.
On appelle une telle relation, liant $\omega$ à $k$, une **relation de dispersion**. $\square$

**Commentaire du correcteur.** Le facteur $j$ apparaissant des deux côtés doit se simplifier
exactement : s'il en reste un après identification, c'est le signe d'une erreur de calcul en amont (Q18
ou Q19), pas d'un résultat physique. Le terme « relation de dispersion » doit être cité explicitement :
c'est lui qui annonce, en question 21, que le milieu est dispersif (vitesse de phase dépendant de $k$).

**Question 21**

**Stratégie.** Définitions usuelles de $v_{\varphi} = \omega/k$ et $v_{g} = d\omega/dk$, appliquées à $\omega = (gk)^{1/2}$.

**Rédaction.** La vitesse de phase est la vitesse de déplacement d'un plan de phase constante
( $\omega t - kx =$ cste); la vitesse de groupe est la vitesse de déplacement de l'enveloppe d'un paquet
d'ondes (la vitesse à laquelle se propage l'énergie). Avec $\omega = (gk)^{1/2}$ :

$\surd -_{1/2} \surd$
$v_{\varphi} = \frac{\omega}{k} = \frac{g}{k} , v_{g} = \frac{d\omega}{dk} = \frac{1}{2}g (gk) = \frac{1}{2} \frac{g}{k}$

$v_{g} = \frac{v_{\varphi}}{2}$

$\square$

**Commentaire du correcteur.** Résultat classique des ondes de gravité en eau profonde : la
vitesse de groupe vaut exactement la moitié de la vitesse de phase (contrairement à une onde non
dispersive, où $v_{g} = v_{\varphi}$) — c'est la manifestation directe du caractère dispersif mis en évidence à la
question précédente. Piège : dériver $\omega$ par rapport à $\omega$ au lieu de $k$, ou oublier le facteur $1/2$ venant
de l'exposant $1/2$ dans $\omega = (gk)^{1/2}$.
## Chimie

**Problème 1 — Composition et propriétés des vins rouges**

**Partie I — Synthèse du resvératrol**

**Question 22**

**Stratégie.** Le cycle catalytique du document 1 décrit littéralement le mécanisme du couplage
de Heck; l'équation-bilan s'obtient en identifiant le réactif aryl-iodé et l'alcène en tête de cycle, et
le produit en sortie (avant déprotection).
**Rédaction.** D'après le document 1, le réactif aryl-iodé est l'acétate de 4-iodophénylène (para)
et l'alcène le 3,5-diacétoxystyrène. Le couplage de Heck, catalysé par Pd(0) et en présence de E $t_{3}$ N
(base qui piège l'iodure d'hydrogène formé sous forme de sel d'ammonium E $t_{3}$ N $H^{+}I^{-}$), conduit au
stilbène triacétylé (produit encore protégé, avant déprotection en resvératrol) :

$AcO$- $C_{6}H_{4}$- $I + CH_{2}=CH$- $C_{6}H_{3}(OAc)_{2}$
$Pd(0), cat. + -$
$----_{E}-_{t3}-_{N}--\rightarrow AcO$- $C_{6}H_{4}$- $CH=CH$- $C_{6}H_{3}(OAc)_{2} (E) + Et_{3}NH I$

$\square$

**Commentaire du correcteur.** La sélectivité $E$ (trans) de la double liaison formée est une
conséquence directe du mécanisme (insertion migratoire syn, puis $\beta$-élimination également syn, qui
inverse la géométrie relative et conduit spécifiquement à l'alcène trans le plus stable) : ce point
mérite d'être signalé même si l'énoncé ne le demande pas explicitement, car c'est une caractéristique
distinctive du couplage de Heck par rapport à une simple addition. Piège : écrire un produit non
protégé (avec des OH libres) alors que tous les groupes phénol sont encore sous forme d'acétates à
ce stade — la déprotection n'intervient qu'à la question 26.

**Question 23**

**Stratégie.** Étape 1 = addition oxydante : identifier les degrés d'oxydation du palladium avant
et après.

**Rédaction.** Avant l'étape 1, le palladium est au degré $0$ (complexe Pd(0)). Après l'addition
oxydante sur la liaison C–I de l'aryl iodure, le palladium est lié à un aryle et à un iodure : $Pd(0) +$
$Ar$- $I \rightarrow Ar$- $Pd(II)$- $I$, degré $+$ II.

$\Delta(n.o. Pd) = +2 ($ de $0$ à $+ II)$

$\square$

**Commentaire du correcteur.** Le nom « addition oxydante » est parfois source de confusion :
c'est bien le métal qui est oxydé (son nombre d'oxydation augmente), alors que le mot « addition »
se réfère au fait que le substrat organique s'ajoute à sa sphère de coordination.

**Question 24**

**Stratégie.** Repérer, dans le cycle catalytique, l'espèce formée par $\beta$-élimination (étape 4) et
consommée par la base à l'étape 5 pour régénérer Pd(0).
**Rédaction.** À l'étape 4, la $\beta$-élimination d'hydrure libère le produit de couplage (alcène) et
laisse un complexe hydrure-halogénure de palladium(II). C'est cette espèce qui réagit avec E $t_{3}$ N à
l'étape 5 pour régénérer Pd(0) (en formant E $t_{3}$ N $H^{+}I^{-}$) :

$\mathbf{A} = H$- $Pd(II)$- $I ($ complexe hydruro-iodo de palladium(II)$)$

$\square$

**Commentaire du correcteur.** A n'apparaît dans aucun des produits organiques isolés : c'est un
intermédiaire purement organométallique, dont le rôle est de refermer le cycle catalytique. L'identifier
correctement suppose d'avoir bien suivi que l'étape 4 (contrairement aux étapes 1 à 3, qui construisent
progressivement la liaison C–C) est celle qui libère le produit organique.

**Question 25**

**Stratégie.** Nommer chacune des cinq étapes du cycle catalytique de Heck, dans l'ordre.
**Rédaction.**
— **Étape 1** : addition oxydante (insertion de Pd(0) dans la liaison C–I de l'aryl iodure).
— **Étape 2** : coordination (complexation $\pi$) de l'alcène sur le palladium.
— **Étape 3** : insertion migratoire (carbopalladation syn de l'alcène coordonné).
— **Étape 4** : $\beta$-élimination d'hydrure (syn), qui libère le produit de couplage et forme le complexe
hydrure $\mathbf{A}$.
— **Étape 5** : régénération du catalyseur par action de la base E $t_{3}$ N sur $\mathbf{A}$ (élimination assistée par
la base), qui redonne Pd(0).
$\square$

**Commentaire du correcteur.** Le nom précis « insertion migratoire » (étape 3) est souvent
confondu avec une simple « addition » : il faut préciser qu'il s'agit du déplacement concerté du
groupe aryle du palladium vers un carbone de l'alcène coordonné, avec migration simultanée du
métal sur le carbone voisin.

**Question 26**

**Stratégie.** Les trois fonctions phénol sont protégées sous forme d'esters acétate : il s'agit de les
déprotéger par hydrolyse basique (saponification) des esters, suivie d'une acidification.
**Rédaction.** Conditions proposées : traitement par la soude (NaOH, excès, milieu aqueux ou
hydroalcoolique), puis acidification ( $H_{3}O^{+}$). Réaction : **hydrolyse basique des esters (saponifi-**cation).

Mécanisme (addition-élimination sur le carbonyle, $B_{AC}2$), pour chaque fonction acétate Ar–O–
CO–C $H_{3}$ :
1. Addition nucléophile de H $O^{-}$ sur le carbone du carbonyle : formation d'un intermédiaire tétraédrique alcoolate, $Ar$- $O$- $C(O^{-})(OH)$- $CH_{3}$.
2. Effondrement de l'intermédiaire tétraédrique : le doublet de l'alcoolate reforme la double liaison
C=O et expulse le meilleur groupe partant, le phénolate $ArO^{-}$ (stabilisé par délocalisation sur
le noyau aromatique), en libérant l'acide acétique déprotoné $CH_{3}COO^{-}$.
3. La formation de l'ion carboxylate stable rend la réaction quasi totale (force motrice thermodynamique) : c'est pourquoi la saponification, contrairement à l'estérification de Fischer, n'est pas
un équilibre limité.
4. Traitement acide final ( $H_{3}O^{+}$) : protonation du phénolate $ArO^{-}$ en phénol $ArOH$ — ce sont ces
trois protonations qui révèlent le resvératrol.
$\square$

**Commentaire du correcteur.** Piège classique : proposer une hydrolyse acide ( $H_{3}O^{+}$ seul)
plutôt que basique — elle fonctionnerait en principe mais serait beaucoup plus lente et équilibrée
(donc incomplète) pour un ester de phénol, alors que la saponification est rendue irréversible par la
stabilité du carboxylate formé. Deuxième piège : oublier l'étape finale d'acidification, sans laquelle
on isole le triphénolate et non le resvératrol neutre.

**Partie II — Dosage des polyphénols par la méthode de Folin-Ciocalteu**

**Question 27**

**Stratégie.** Relation de dilution $C_{1}V_{1} = C_{2}V_{2}$ appliquée à un facteur de dilution 10.
**Rédaction.** La solution (S) est le vin dilué au dixième dans une fiole de $10,0$ mL. Si $V_{0}$ est le
volume de vin prélevé,
$V_{0} \times C_{vin} = 10,0$ mL $\times \frac{C_{vin}}{10} =\Rightarrow V_{0} = \frac{10,0}{10}$

$V_{0} = 1,0$ mL
$\square$

**Commentaire du correcteur.** Question courte mais à valeur sûre : l'erreur la plus fréquente
consiste à confondre le facteur de dilution (10) avec le volume final (10,0 mL), ce qui donnerait un
résultat sans unité cohérente — l'énoncé rappelle explicitement que les résultats numériques sans
unité correcte ne sont pas comptabilisés.

**Question 28**

**Stratégie.** Comparer la couleur des espèces formées (oxydes bleus) et les spectres du document
3 pour justifier le choix de 760 nm.
**Rédaction.** Le réactif de Folin-Ciocalteu, réduit par les polyphénols, forme un mélange d'oxydes
bleus de tungstène et de molybdène ( $W_{8}O_{23}$, $Mo_{8}O_{23}$) : une espèce perçue bleue absorbe préférentiellement dans le rouge/proche infrarouge du spectre visible (couleurs complémentaires), c'est-à-dire au
voisinage de 700–800 nm, où se situe précisément le maximum d'absorption de ce mélange d'oxydes.
Par ailleurs, le document 3 montre que l'absorbance propre des vins rouges (due aux anthocyanes
et autres pigments) est déjà quasiment nulle au-delà de $600$– $700$ nm (le spectre principal comme
l'encart y sont pratiquement plats) : mesurer à $760$ nm permet donc de s'affranchir de toute contribution de la couleur propre du vin et de ne mesurer que l'absorbance due au complexe bleu formé
par la réaction de Folin-Ciocalteu.

$\lambda = 760$ nm : maximum d'absorption du complexe bleu, et zone où le vin lui-même n'absorbe
(quasiment) plus.

$\square$

**Commentaire du correcteur.** La justification attendue combine **deux** arguments (maximum
d'absorption du chromophore formé, et absence d'interférence de la couleur propre de l'échantillon) :
n'en donner qu'un seul (par exemple la seule complémentarité des couleurs, sans exploiter le document 3) laisse la réponse incomplète au regard des documents fournis.

**Question 29**

**Stratégie.** Modéliser la droite d'étalonnage $A = aC + b$ à partir des dix points du document
4, lire $C$ pour $A = 0,52$, puis remonter à la concentration du vin via les deux facteurs de dilution
(Q27, puis dilution de l'échantillon dans le tube de dosage).
**Rédaction.** En traçant la droite qui ajuste au mieux les dix couples $(C,A)$ du document 4 (passant sensiblement par l'origine, comme attendu pour une loi de Beer-Lambert sans terme constant),
on lit une pente
$a \approx \frac{A(0,300) - A(0)}{0,300 - 0} \approx \frac{1,03}{0,300} \approx 3,3$ L $\cdot g^{-1}.$

$1 p^{oints} e^{xpérimentaux}$
$A = 3,3C + 0,01$

$A$
$0.5$

$0 -_{2}$
$0 5 \cdot 10 0.1 0.15 0.2 0.25 0.3$
$C$ (g $\cdot L^{-1}$)

**Figure 5** – Droite d'étalonnage (méthode des moindres carrés sur les dix points du document 4) et
lecture graphique pour $A = 0,52$ : $C \approx 0,15$ g $\cdot L^{-1}$.

Pour $A = 0,52$ :
$C_{tube} = \frac{A - b}{a} \approx \frac{0,52}{3,3} \approx 0,15$- $0,16$ g $\cdot L^{-1}$

Cette concentration est celle de la solution (S) diluée au dixième (Q27) et directement introduite
dans le tube de dosage exactement comme les étalons (mêmes volumes de solution, de réactif et
de carbonate de sodium) : il n'y a donc **pas** de facteur supplémentaire lié au protocole de dosage
lui-même, seule la dilution au dixième de Q27 doit être compensée :

$C_{vin} = 10 \times C_{tube} \approx 10 \times 0,15 \approx 1,5$ g $\cdot L^{-1}.$

$C_{vin} \approx 1,5$ g $\cdot L^{-1}$ (équivalent acide gallique) $,$ soit $\approx 1500$ mg $\cdot L^{-1}$

$\square$

**Commentaire du correcteur.** Cette valeur ( $\approx 1500$ mg $\cdot L^{-1}$) tombe exactement dans la
fourchette des concentrations en polyphénols totaux données au document 5 pour des vins rouges

usuels (1473 à 2578 mg $\cdot L^{-1}$) : ce recoupement avec les données fournies est le meilleur test d'autovérification disponible ici, et son absence (un résultat de l'ordre de $10^{-2}$ ou $10^{2}$ g $\cdot L^{-1}$, par exemple)
doit alerter sur un facteur de dilution oublié ou doublé.

**Question 30**

**Stratégie.** Comparer la concentration trouvée au seuil d'astringence donné par le document 5.
**Rédaction.** Le document 5 fixe le seuil d'astringence à $2$ g $\cdot L^{-1}$. Ici, $C_{vin} \approx 1,5$ g $\cdot L^{-1} < 2$ g $\cdot L^{-1}$.

Le vin analysé n'est pas astringent (concentration inférieure au seuil).

$\square$

**Commentaire du correcteur.** La concentration trouvée est proche de celle du Merlot ou de la
Feteasca Neagra (document 5), tous deux sous le seuil : la conclusion est cohérente avec les ordres de
grandeur fournis, mais reste sensible à l'incertitude de lecture graphique — une copie rigoureuse doit
signaler que la marge par rapport au seuil (0,5 g $\cdot L^{-1}$) est plus grande que l'incertitude de lecture
de la droite d'étalonnage, ce qui rend la conclusion robuste.

**Problème 2 — Synthèse et racémisation de l'acide aspartique**

**Partie I — Synthèse de l'acide aspartique**

**Question 31**

**Stratégie.** L'étape 1 est une substitution nucléophile du chlore de l'acide 2-chloroéthanoïque
par l'ion cyanure; NaHC $O_{3}$ maintient l'acide carboxylique sous forme déprotonée.
**Rédaction.** $B$ est l'acide cyanoacétique (2-cyanoacétique) :

$\mathbf{B} = N\equiv C$- $CH_{2}$- $COOH$ (isolé sous forme de carboxylate en milieu NaHC $O_{3}$, puis protoné
au traitement)

Mécanisme (substitution nucléophile bimoléculaire, $S_{N}2$) : l'ion cyanure $CN^{-}$ (nucléophile, issu de
KCN) attaque en dos, sur le carbone primaire porteur du chlore (peu encombré, bon électrophile car
le chlore est un bon groupe partant); le doublet de $CN^{-}$ forme la nouvelle liaison C–C tandis que
le doublet de la liaison C–Cl part avec l'ion chlorure, dans un état de transition unique (mécanisme
concerté, un seul état de transition, inversion de Walden au carbone électrophile — sans conséquence
stéréochimique ici car ce carbone n'est pas stéréogène, porteur de deux hydrogènes).
Le rôle de NaHC $O_{3}$ est de déprotoner l'acide carboxylique : comme $pKa(RCOOH) \approx 5$ est
inférieur à $pKa(H_{2}CO_{3}/HCO_{3}^{-}) = 6,4$, l'ion $HCO_{3}^{-}$ déprotone quantitativement RCOOH. L'acide
reste ainsi sous forme de carboxylate tout au long de la réaction, ce qui évite qu'il ne protone le
cyanure en HCN (volatil et toxique), préservant la nucléophilie du milieu. $\square$

**Commentaire du correcteur.** Le rôle de NaHC $O_{3}$ n'est pas anodin et sera redemandé, par
analogie, à la question 36 pour l'étape 6 : il faut comprendre le principe général (un carbonate acide
est une base assez faible pour ne pas perturber les fonctions sensibles du substrat, mais suffisamment
forte pour déprotoner un acide carboxylique) plutôt que de le mémoriser pour cette seule étape.

**Question 32**

**Stratégie.** L'énol du document 7 se forme par tautomérie céto-énolique à partir du diacide
malonique C; en identifier le mécanisme (acido- ou basocatalysé) et son nom.
**Rédaction.**

O (3) OH (7)

(2) (5)

HO (1) H (4) OH (6)

**Figure 6** – Numérotation des atomes de la forme énol de l'acide malonique (document 7) : atome
4 = carbone $\alpha$ central, commun aux deux fonctions acide/énol.

L'acide malonique C ( $HOOC$- $CH_{2}$- $COOH$) possède un C $H_{2}$ en position $\alpha$ de deux groupes carbonyles, ce qui le rend nettement plus acide qu'un C $H_{2}$ ordinaire. Mécanisme, en catalyse acide
(traces de $H_{3}O^{+}$ toujours présentes) :
1. Protonation de l'un des oxygènes carbonyle par $H_{3}O^{+}$ : le carbocation formé est stabilisé par
résonance (charge positive délocalisée sur l'oxygène protoné et sur le carbone), ce qui accroît
fortement l'acidité du C $H_{2}$ voisin.
2. Une molécule d'eau (base) arrache un proton du carbone $\alpha$; le doublet libéré forme la double
liaison C=C tandis que le doublet $\pi$ C=O $H^{+}$ devient une liaison simple C–OH (énol), régénérant
$H_{3}O^{+}$ (catalyseur).

On obtient ainsi l'énol représenté au document 7, en équilibre avec la forme dicétonique (diacide)
de départ.
Cet équilibre est la tautomérie céto-énolique.
$\square$

**Commentaire du correcteur.** Le tableau 3 fournit un pKa $\approx 13$ pour le couple diester/énolate
correspondant : cette donnée sert surtout à situer, en ordre de grandeur, l'acidité inhabituelle du
C $H_{2}$ malonique (comparable à celle d'un $\beta$-cétoester), mais elle concerne la forme diester, pas le
diacide C étudié ici — ne pas confondre les deux pKa fournis dans le tableau 3, qui ne s'appliquent
pas à la même espèce.

**Question 33**

**Stratégie.** Sous contrôle frontalier, l'électrophile B $r_{2}$ réagit préférentiellement là où le coefficient
de la HO (nucléophile, l'énol) est le plus grand en valeur absolue.
**Rédaction.** Sous contrôle cinétique frontalier, l'interaction dominante est HO(énol,
nucléophile)–BV(B $r_{2}$, électrophile) : le site d'attaque privilégié est celui qui porte le plus
grand coefficient de la HO en valeur absolue, car c'est lui qui assure le meilleur recouvrement et
donc l'interaction stabilisante la plus forte.
D'après le tableau du document 7, les coefficients de la HO valent en valeur absolue $0,08$; $0,13$;
$0,51$; $0,67$; $0,38$; $0,24$; $0,24$ pour les atomes 1 à 7 respectivement : le maximum est atteint sur
al'c **a** i **t** d **o** e **m**. **e 4** ( $\vert c\vert = 0,67$), c'est-à-dire précisément le carbone $\alpha$ central, commun aux deux fonctions

L'attaque électrophile de B $r_{2}$ a lieu préférentiellement sur l'atome 4 (le carbone $\alpha$), en accord
avec la monobromation observée en position $\alpha$.

$\square$

**Commentaire du correcteur.** La question est bien de justifier la régiosélectivité à partir des
données fournies, pas de la recopier depuis le résultat déjà annoncé par l'énoncé (« monobromation
de l'atome de carbone en $\alpha$ ») : la valeur du commentaire tient à la comparaison explicite des sept
coefficients, pas au constat final seul.

**Question 34**

**Stratégie.** Situer chaque étape dans la logique d'ensemble de la synthèse malonique d'un acide
aminé (protection/activation avant alkylation, puis saponification avant décarboxylation finale).
**Rédaction.**
— **É** F **pr** i **t** s **oa** c **tp** h **é** e **eg** r **é5** p **e** a **s** (rEslo'é $\rightarrow$ utshaFfon)roml: (er2éd-éa'qecusidtiveifiarslceanétttihso,ynulindquupeadsr,iaffoconirdcmetieoanmnéaicnceoisdmsea)ailr:oelnepisqoduueeru(xgHéfn $o^{3}$ Onér $c^{+}$ etri)oenpnsusicusairtebestouéxrnyifilcicqaaurtbeisoannsoiodnnet

stabilisé (alkylation malonique) sans que les acides libres n'interfèrent.
— **Ététgaépee** s **6** ou(sFf $\rightarrow$ ormGe)d:eaccyalrabtaiomnadtee l('NamHi–nCeOpaEr tle),ccheloqruofiolr'memapteêcdh'éetdhy'ilnete:rlaféfroenrc(tcioomn mameinnuecelsétop **p** h **r** i **o** le**-**
$2$
ou comme base) lors de l'alkylation basique de l'étape 7.
— **É** rfien **t** sa **a** tla **p** en **e** tdse **9** (le'(étItan $\rightarrow$ peeuJt1r)0a.:lis **s** a **a** t **p** io **o** n **ni** d **fi** e **ca** l' **t** a **i** c **o** id **n** ebliabsriqeuiess(uNdaeOHl'o,z3onéoqluyisvea),leqnutsi)pdreéspadreeuxlaedsétecrasrbéotxhyyllaiqtuioens

$\square$

**Commentaire du correcteur.** Cette synthèse est une variante de la synthèse malonique classique des acides aminés (habituellement via le malonate d'acétamido) : reconnaître ce schéma général
— protection de l'amine et des acides, alkylation du carbone central acidifié, puis déprotection et
décarboxylation — permet de répondre aux questions 34 à 36 sans avoir à redécouvrir chaque étape
isolément.

**Question 35**

**Stratégie.** Étape 5 = estérification de Fischer (catalyse acide) de chacune des deux fonctions
acide de l'aminomalonate; dérouler le mécanisme classique en 5 étapes pour l'une des deux fonctions
(l'autre étant identique par symétrie).
**Rédaction.** Après protonation des deux carboxylates par $H_{3}O^{+}$ (acide-base rapide, non détaillée), le composé se présente sous forme du diacide neutre $HOOC$- $CH(NH_{2})$- $COOH$. Pour chaque
fonction $-COOH$ (mécanisme identique, répété deux fois avec les 2 équivalents d'EtOH) :
1. Protonation de l'oxygène du carbonyle par $H_{3}O^{+}$ : le carbocation résultant est stabilisé par
résonance sur les deux oxygènes.
2. Addition nucléophile de l'oxygène de l'éthanol (doublet non liant) sur le carbone du carbonyle
activé : formation d'un intermédiaire tétraédrique portant un groupe $-OEt$ protoné (oxonium)
et deux groupes OH.
3. Transfert de proton (intermoléculaire, assisté par le solvant) de l'oxonium $-O^{+}HEt$ vers un autre
oxygène de l'intermédiaire, transformant l'un des groupes OH en un bon groupe partant potentiel
(eau) tout en libérant l'oxygène éthylique neutre.
4. Élimination d'une molécule d'eau à partir de l'oxygène protoné restant, régénérant la double
liaison C=O sous forme d'un oxocarbénium (ester protoné).
5. Déprotonation finale de l'oxocarbénium par une base (eau) : formation de l'ester $-CO_{2}Et$ neutre,
catalyseur $H_{3}O^{+}$ régénéré.

En répétant ce cycle sur la seconde fonction acide, on obtient

$\mathbf{F} = EtO_{2}C$- $CH(NH_{2})$- $CO_{2}Et$

$\square$

**Commentaire du correcteur.** L'estérification de Fischer est un équilibre (chaque étape est
réversible) : c'est l'utilisation d'un excès d'éthanol (ici 2 équivalents par fonction, donc largement
en excès si le solvant est l'éthanol lui-même) qui déplace l'équilibre vers les esters, par la loi de Le

Chatelier — à la différence de la saponification (Q26), qui est rendue irréversible par la stabilité du
carboxylate formé.

**Question 36**

**Stratégie.** Justifier pourquoi l'étape 6 utilise un chloroformiate (très électrophile) et une base
faible (NaHC $O_{3}$) plutôt qu'un autre couple réactif/base.
**Rédaction.** Le chloroformiate d'éthyle $Cl$- $CO$- $OEt$ est un dérivé d'acide très électrophile (le
chlore, bon groupe partant, active fortement le carbonyle) : il réagit rapidement et efficacement avec
l'amine nucléophile de F, même à basse température, sans nécessiter d'activation supplémentaire
— un choix classique pour acyler une amine dans des conditions douces (chimie de type Schotten-
Baumann). NaHC $O_{3}$ joue le rôle de **base faible** : elle neutralise l'acide chlorhydrique libéré au
cntrououcprlésfoadpiebhlli'elaepclyoilbuarrteisoa(nnpo(o $R$ nn-ipfi $N$ re $H$ or $t^{2}$ loe $+$ nsée $C$ es) $l$ t $C$ eer $O$ t $s^{2}$ dé $E$ éthp $t$ yl $\rightarrow$ alicqe $R$ ule-as $N$ rd $H$ ééa $C$ jcà $O$ tp $i^{2}$ or $E$ né $t$ sve $+$ nert $H$ ss $C$ dlaa $l$)nf,oscreFmq,auctioiomnntaradiniurteiepmnreotndl'tuaiàmt;uinnmeeasboisausseelfloeformertseet

comme NaOH qui les hydrolyserait également.

$ClCO_{2}Et$ : électrophile puissant, réagit sans activation; NaHC $O_{3}$ : neutralise HCl sans attaquer les esters de F.

$\square$

**Commentaire du correcteur.** La sélectivité de NaHC $O_{3}$ (assez basique pour neutraliser HCl
et déprotoner un acide carboxylique, pas assez pour saponifier un ester) est le point commun avec la
question 31 : cette « fenêtre » de basicité (entre pKa( $H_{2}$ C $O_{3}$/HC $O_{3}^{-}$) $= 6,4$ et la stabilité cinétique
des esters en milieu doux) est un réflexe de chimie organique de synthèse à retenir au-delà de ce
problème.

**Partie II — Cinétique de racémisation de l'acide aspartique**

**Question 37**

**Stratégie.** Classer par priorité de Cram-Ingold-Prelog (CIP) les quatre substituants du carbone
asymétrique de l'acide L-aspartique.
**Rédaction.** Le carbone asymétrique porte : $NH_{2}$, $COOH$ (fonction $\alpha$), $CH_{2}COOH$ (chaîne
latérale) et H. Priorités CIP :
— $NH_{2}$ : premier atome N — priorité **1**.
— $COOH$ ( $\alpha$) : premier atome C, dupliqué en $(O,O,O)$ par la règle de duplication de la double
liaison C=O — priorité **2**.
— $CH_{2}COOH$ : premier atome C, substituants $(C,H,H)$, moins prioritaire que $(O,O,O)$ — priorité
**3**.
— H — priorité **4**.

N $H_{2}$ (1)

HOOC (2) C $H_{2}$ COOH (3)
$\bullet$

H (4)

**Figure 7** – Carbone asymétrique de l'acide L-aspartique et priorités CIP (H en arrière, sur le
pointillé).

pnootuaErbnllaepdlcaoeçnalfiangtLuH-rcay(tpsitoréinoinrLiet)é,(n4ca)etàsuelr'neaslrlerdi)èeruleesceutteulelrneeldeisesatntaotnuletsihsleoensrasai $1$ rcei $\rightarrow$.des $2$ a $\rightarrow$ mi $3$ n(éNs Hp $r^{2}$ o $\rightarrow$ téiCnOogOènHe $\rightarrow$ s (CàHl$'^{2}$ eCxOceOptHio)n:

L'acide (L)-aspartique est de configuration $(S).$

$\square$

**Commentaire du correcteur.** Piège classique et bien identifié : la lettre « L » est un descripteur
relatif (par comparaison au glycéraldéhyde de référence, convention de Fischer), tandis que $(R)/(S)$
est un descripteur absolu (CIP) — les deux ne coïncident pas systématiquement, et il faut refaire
l'analyse CIP à chaque acide aminé plutôt que d'affirmer par réflexe « L = S » sans justification
(règle qui souffre d'ailleurs l'exception de la cystéine, où le soufre change l'ordre de priorité et donne
L-cystéine = $(R)$).

**Question 38**

**Stratégie.** Écrire les vitesses des réactions directe et inverse (ordre 1 chacune) et la loi de vitesse
résultante pour [L].
**Rédaction.** La disparition de L par la réaction directe ( $k_{1}$) et sa formation par la réaction
inverse ( $k_{-1}$) donnent :
$\frac{d[L]}{dt} = -k_{1}[L] + k_{-1}[D]$

$\square$

**Commentaire du correcteur.** Question d'application directe des lois de vitesse d'ordre 1 pour
une réaction opposée (« réversible ») : le piège usuel est d'oublier le terme de formation ( $+k_{-1}[D]$),
en ne gardant que la disparition, ce qui décrirait une réaction irréversible.

**Question 39**

**Stratégie.** Définir un mélange racémique, puis traduire cette définition en relation entre concentrations à temps long.
**Rédaction.** Un mélange racémique est un mélange contenant les deux énantiomères en proportions égales (50/50), optiquement inactif par compensation des pouvoirs rotatoires opposés. À
temps suffisamment long, la racémisation étant totale, le mélange devient racémique :

$[D]_{\infty} = [L]_{\infty}$

$\square$

**Commentaire du correcteur.** Bien préciser que cette égalité n'est vraie qu'à l'équilibre thermodynamique de la racémisation (temps infini), pas à un instant intermédiaire quelconque — la
suite du problème (Q41) exploite précisément l'écart entre $[L](t)$ et $[L]_{\infty}$.

**Question 40**

de l **S** a **t** q **r** u **a** e **t** s **é** t **g** io **i** n **e.** 3É9.crire la condition d'équilibre ( $d[L]/dt = 0$ à $t \rightarrow \infty$) et l'exploiter avec le résultat

**Rédaction.** À l'équilibre, $d[L]/dt = 0$, donc d'après la question 38 :

$-k_{1}[L]_{\infty} + k_{-1}[D]_{\infty} = 0 =\Rightarrow k_{1}[L]_{\infty} = k_{-1}[D]_{\infty}.$

Or $[D]_{\infty} = [L]_{\infty}$ (question 39, tous deux non nuls), donc :

$k_{1} = k_{-1} \equiv k$

$\square$

**Commentaire du correcteur.** Ce résultat n'est pas une propriété générale des réactions opposées : il découle spécifiquement du fait que les deux énantiomères ont, par symétrie (énantiomères =
mêmes propriétés thermodynamiques scalaires), la **même** concentration d'équilibre — une réaction
opposée entre espèces non énantiomères n'aurait pas $k_{1} = k_{-1}$ en général.

**Question 41**

**Stratégie.** Utiliser la conservation de la matière ( $[D] + [L] =$ cste $= 2[L]_{\infty}$) pour éliminer $[D]$
dans l'équation de la question 38, avec $k_{1} = k_{-1} = k$.
**Rédaction.** La quantité totale d'acide aspartique (D + L) est conservée au cours de la racémisation (isomérisation pure, sans autre réaction) : $[D](t) + [L](t) = [D]_{0} + [L]_{0} = [D]_{\infty} + [L]_{\infty} =$
$2[L]_{\infty}$ (question 39), d'où $[D] = 2[L]_{\infty} - [L]$. En reportant dans l'équation de la question 38 avec
$k_{1} = k_{-1} = k$ :
$\frac{d[L]}{dt} = -k[L] + k\bigl(2[L]_{\infty} - [L]\bigr) = -2k[L] + 2k[L]_{\infty}$

$\frac{d[L]}{dt} + 2k[L] = 2k[L]_{\infty}$

$\square$

**Commentaire du correcteur.** Cette équation retombe bien sur celle fournie par l'énoncé :
c'est le signal qu'aucune erreur ne s'est glissée dans les questions 38 à 41, enchaînement entièrement
guidé qui ne laisse place à aucune ambiguïté de méthode — seule la substitution algébrique doit être
menée sans erreur de signe.

**Question 42**

l4'1a.id **S** e **t** d **ra** e **t** l **é**'a **g** n **i** n **e.** exCea1lc)ueltervé $y$ ri $=$ fie $l$ r $n\bigl($ l$'^{\frac{1-r}{1+r}}$ alig $\bigr)$ nepmouenrtc,hcaoqnufeorpmoeinàt ldauredloactuiomne $y$ nt $=$ 8 $y,_{0}$ tr$-$ ac $2$ e $k$ r $ty$ éteanblfioenàctliaonqudeest $t$ io(nà

qcouueps **R** tlie **é** o **d** n $(t$ **a** 4 **c**$,$ 1 $r$ **ti** s$)$ **o**' **n** édc**.** uriAdtvo $y$ ec $($ cu $t)$ m $r^{0}=$ en $=$ t$-$ 8 $20k$ (( $t$ vaa(cldiedruoeristpeluupreasLsssuaànrt $t$ lep $=$ garr $0$ a,lp'oharveiagdninetelm)'.aonCrntaelxdcueel1ld',oeirng $y$ t $a_{i}$ enr $=$ visam $l$ l $n$ lee $\bigl($) $\frac{1-r_{i}}{1+r_{i}}]$, $0$ l$;$ a $2\bigr)]$ r)ep:laotuironchdaequlae

$i i$

$t$ (h) 24 48 108 240 432 672 864 936
$r$ 0,052 0,063 0,088 0,184 0,165 0,255 0,267 0,348
$y -0,10 -0,13 -0,18 -0,37 -0,33 -0,52 -0,55 -0,73$

(et $t = 1272$ h, $r = 0,333$ : $y \approx -0,69$).

$0$

$\Bigr)_{rr} -0.2$

$\Bigl(^{-1}nl^{+1} -0.4$

$=$
$y$
$-0.6$
**points expérimentaux**
$y = -2k t$
$-0.8 \frac{ajustement}{0 200 400 600 800 1,000 1,200}$

$t$ (h)

**F** rdae **i** in **g** sto **u** sn **r** nf **e** oasbs **8** liele–ms)eV,néctresifiuqcruaiutnvioaenldidrdeoeilt'leh'oyprpadosrsteahnè1tse:pad $y$ r'o $=$ lr'odrr $l$ i $n$ eg $\bigl($ i1 $n^{\frac{1-r}{1+r}}$.e (d $\bigr)$ isepnerfsoinonctnioonrmdauletpemouprs.deLsedsopnoniénetssdse'atleigrrnaeinnt,

L'alignement des points sur une droite passant par l'origine, malgré la dispersion expérimentale
attendue pour des mesures anciennes sur dents fossiles, confirme la compatibilité avec un ordre 1.
La pente de l'ajustement donne $-2k \approx -5,0 \cdot 10^{-4} h^{-1}$, soit

$k_{65} \approx 2,5 \cdot 10^{-4} h^{-1}$

$\square$

**Commentaire du correcteur.** La dispersion des points (par exemple l'inversion apparente
entre $t = 240$ et $t = 432$ h, où $r$ diminue légèrement) est un trait réaliste d'une mesure expérimentale
ancienne et ne doit pas être gommée ni ignorée : le rôle de la régression est justement de faire
ressortir la tendance linéaire malgré ce bruit. Piège : conclure à un ordre différent de 1 à partir du
seul examen visuel des valeurs brutes de $r$ (qui ne sont pas elles-mêmes linéaires en $t$) sans être passé
par le changement de variable $y = ln \frac{1-r}{1+r}$ imposé par la question 41.

**Question 43**

**Stratégie.** Utiliser $y(t) = -2kt$ (avec $r_{0} = 0$) pour le taux de racémisation $r = 0,99$ (rapport D/L
proche de sa valeur d'équilibre $r_{\infty} = 1$), et l'annexe 1 pour évaluer le logarithme sans calculatrice.
**Rédaction.** « Racémisé à 99 % » signifie que le rapport $r = [D]/[L]$ a atteint 99 % de sa valeur
d'équilibre $r_{\infty} = 1$ (question 39), soit $r = 0,99$. D'après la relation de la question 41 (avec $r_{0} = 0$) :

$ln\bigl(\frac{1 - r}{1 + r}\bigr) = -2kt =\Rightarrow t = -\frac{1}{2k} ln\bigl(\frac{1 - 0,99}{1 + 0,99}\bigr) = -\frac{1}{2k} ln\bigl(\frac{0,01}{1,99}\bigr) \approx -\frac{1}{2k} ln(0,005).$

Sur le graphe de l'annexe 1 (intervalle $]0;0,1]$), on lit $ln(0,005) \approx -5,3$. Avec $k = k_{65} \approx 2,5 \cdot 10^{-4}$
$h^{-1}$ :
$t_{99\%} \approx \frac{5,3}{2 \times 2,5 \cdot 10^{-4}} \approx 1,1 \cdot 10^{4}$ h $\approx 440$ jours $\approx 1,2$ an$.$

$t_{99\%} \approx 1,1 \cdot 10^{4}$ h $\approx$ un peu plus d'un an, à $65 \circ$ C

$\square$

**Commentaire du correcteur.** Ce temps, de l'ordre de l'année, correspond à des conditions
accélérées de laboratoire à $65^{\circ}$ C : la racémisation post-mortem utilisée en datation réelle se fait à

température corporelle (bien plus basse), avec une constante $k$ beaucoup plus petite (loi d'Arrhenius),
donc des temps caractéristiques de plusieurs siècles à quelques millénaires — cohérent avec l'usage
de cette méthode en datation de restes anciens. Piège numérique : ne pas confondre le taux de
racémisation ( $r/r_{\infty}$) avec le rapport $r$ lui-même lorsque $r_{\infty} /= 1$ dans d'autres contextes; ici, comme
$r_{\infty} = 1$ exactement, les deux coïncident, simplification propre à ce problème.
