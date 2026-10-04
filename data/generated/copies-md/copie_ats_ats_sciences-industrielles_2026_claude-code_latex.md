# Corrigé — Épreuve de Sciences Industrielles

Concours ATS, session 2026 — filière ATS

Avertissement. Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le niveau attendu en filière ATS et sur les pièges intrinsèques
de la question, jamais sur une statistique ou une remarque de jury. Les lectures graphiques (figures
8, 13, 18, 23) sont faites sur le document original; elles supportent une tolérance de quelques pour
cent, et c'est la cohérence de la conclusion qui compte, pas la troisième décimale.

Thème et fil directeur. Le support est une presse à injection plastique : un ensemble de plastification/injection (fourreau chauffé, vis sans fin poussée par un vérin) et un ensemble de fermeture du
moule à genouillère entraîné par un moteur via poulies-courroie et un système vis/écrou. Le sujet
est un balayage pluritechnique classique de la filière ATS, structuré en huit études indépendantes
qui valident chacune une exigence du diagramme des exigences de l'annexe 1 :
— Partie 2 (Q1–Q8) — cadence : lois horaires élémentaires, loi de mouvement en trapèze, bilan
de temps de cycle, validation de l'exigence « 112 » (6000 pièces/h).
— Partie 3 (Q9–Q18) — géométrie et cinématique : fermeture géométrique du mécanisme à genouillère, résolution d'une équation $P cos\theta + Qsin\theta = R$, chaîne de transmission poulies +
vis/écrou, amplitude d'ouverture (exigence « 1211 »).
— Partie 4 (Q19–Q21) — liaisons : graphe de structure, torseurs, liaison équivalente de deux pivots
glissants en parallèle.
— Partie 5 (Q22–Q28) — dimensionnement en couple : inertie équivalente ramenée à l'arbre moteur, théorème de l'énergie cinétique, choix sur catalogue.
— Partie 6 (Q29–Q33) — coussinets : pression sur surface projetée et vitesse de glissement.
— Partie 7 (Q34–Q48) — asservissement : analogie électrique-thermique, fonction de transfert du
premier ordre, correcteur proportionnel, erreur statique, temps de réponse, effet de la saturation
de puissance (exigences « 111 », « 141 », « 142 »).
— Partie 8 (Q49–Q54) — électrotechnique : pont de diodes, filtre, onduleur triphasé pleine onde
et construction des tensions simples.
— Partie 9 (Q55–Q64) — communication : liaison série RS232, décodage d'une trame à l'oscilloscope, quantification d'un capteur 16 bits, algorithme d'alarme.

Carte stratégique. L'énoncé insiste lui-même sur l'indépendance des parties; en cinq heures, la
répartition du temps est le premier critère de réussite :
— Commencer par la partie 2 : huit questions courtes, purement numériques, qui se traitent en 25
minutes et donnent une avance immédiate. Idem pour la partie 6 (Q29–Q33, cinq questions, 15
minutes) et la partie 9 (Q55–Q59, questions de cours sur RS232).
— La partie 3 est la plus coûteuse en temps (fermeture géométrique, élimination d'un angle, lecture
de courbe, chaîne cinématique) mais elle est très rentable : Q13 à Q18 ne dépendent que d'une
lecture graphique et de la relation vis/écrou, et se traitent même si Q10–Q12 n'ont pas abouti.
Ne jamais bloquer sur Q11–Q12.
— La partie 5 dépend de la partie 3 pour le sens physique mais pas pour les calculs : $k$ et $J_{eq}$ sont
fournis numériquement. Elle est donc traitable de façon autonome.
— La partie 7 est la plus longue en nombre de questions (Q34–Q48, quinze questions) mais la plus

« mécanique » : un premier ordre, une boucle à retour unitaire, un correcteur proportionnel.
C'est là que se joue une grosse part du barème; y consacrer une heure pleine.
— Les questions coûteuses en attention plutôt qu'en technique sont Q54 (tracé des trois tensions
simples sur le document réponse : une erreur de signe se propage) et Q61 (décodage bit à bit de
deux trames à l'oscilloscope : il faut compter les largeurs de créneau en multiples du bit, pas «
à l'œil »).
— Les trois documents réponses (DR1, DR2, DR3) sont à joindre à la copie : les préparer au
brouillon puis les recopier proprement, et ne pas oublier de les rendre.
## Partie 2 : étude de la cadence de fabrication

Le cycle est décomposé en quatre étapes strictement successives : fermeture du moule, injection,
ouverture du moule, éjection. Le moule est un moule à **10 empreintes** : un cycle produit 10 pièces.

**Question 1**

**Stratégie.** Traduire l'exigence « 112 » (cadence maximale de 6000 pièces par heure) en une
durée de cycle, sans oublier que le moule produit 10 pièces à la fois.
**Rédaction.** L'exigence « 112 » impose une cadence $C_{max} = 6000$ pièces par heure. Comme un
cycle produit $n = 10$ pièces, le nombre de cycles à réaliser par heure vaut

$N_{cycles} = \frac{C_{max}}{n} = \frac{6000}{10} = 600$ cycles/h$.$

La durée moyenne d'un cycle est donc

$3600$
$t_{moy} = = \frac{3600}{600}$
$N_{cycles}$

$t_{moy} = \frac{3600n}{C_{max}} = 6,0$ s

$\square$

**Commentaire du correcteur.** Le piège est unique et il est massif : oublier le facteur 10. Un
candidat qui écrit $t_{moy} = 3600/6000 = 0,6$ s obtient une durée de cycle irréaliste et, huit questions
plus loin, conclut que le système ne respecte pas la cadence — toute la partie 2 s'effondre alors
sur une erreur d'énoncé mal lue. Deuxième détail : l'énoncé demande explicitement le résultat « en
secondes », donc la conversion 1 h $= 3600$ s doit apparaître. Enfin, il s'agit d'une durée maximale
admissible : le système sera conforme si sa durée de cycle réelle est inférieure à 6 s.

**Question 2**

**Stratégie.** La vis se comporte comme un piston de diamètre $D_{f}$ : le débit volumique est le
produit de la section balayée par la vitesse de translation.
**Rédaction.** La vis, poussée par le vérin, translate à la vitesse $v_{i}$ dans le fourreau de diamètre
intérieur $D_{f}$. Le volume balayé pendant $dt$ vaut $dV = S v_{i} dt$ avec $S = \pi D_{f}^{2}/4$, d'où

$2$
$Q_{i} = \frac{\pi D_{f}}{4} v_{i}.$

Numériquement, avec $D_{f} = 0,04$ m et $v_{i} = 0,12$ m/s :

$S = \frac{\pi \times (0,04)^{2}}{4} = 1,2566\times10^{-3} m^{2} = 12,566$ c $m^{2}, Q_{i} = 1,2566\times10^{-3}\times0,12 = 1,508\times10^{-4} m^{3}/$ s$.$

Or $1 m^{3} = 10^{6}$ c $m^{3}$, donc

$2$
$Q_{i} = \frac{\pi D_{f}}{4}v_{i} \simeq 1,51 \times 10^{-4} m^{3}/$ s $= 150,8$ c $m^{3}/$ s

$\square$

**Commentaire du correcteur.** Deux erreurs classiques. (i) Utiliser le rayon à la place du
diamètre, ou écrire $\pi D^{2}$ sans le facteur $1/4$ : le résultat est alors faux d'un facteur 4. (ii) Rater la
urcéonsnuvrléetsraustilotianntcmocr $o^{3}$ rre $\rightarrow$ rcetcectmme $e^{3}$ xnp:trlieemxféparcditmaenuésrnelaestmse $1$ ar $0$ a $u^{6}$,vpapaiasssep $1$ ur $0$ ni $s^{2}$ itneénie $1$ sc $0$ t $o^{3}$,m.spLelt'oéenn»ol)na,ccénooinmnsipvgoansleoergli'ésuénn.éirOtaénlednedoustoesrrutaijeeet(nc(fim« $n^{3}$ t$/$ qosuu)et;

l'on néglige ici la fuite au clapet anti-retour, ce que l'énoncé autorise implicitement.

**Question 3**

**Stratégie.** Le temps d'injection est le rapport du volume à injecter au débit d'injection.
**Rédaction.** Le volume $V_{i} = 210$ c $m^{3}$ correspond aux 10 pièces d'un cycle. Le débit étant supposé
constant pendant l'injection,
$t_{i} = \frac{V_{i}}{Q_{i}} = \frac{4V_{i}}{\pi D^{2}v_{i}}.$

$f$
Application numérique :
$t_{i} = \frac{210}{150,8} = 1,393$ s

$t_{i} = \frac{V_{i}}{Q_{i}} \simeq 1,39$ s

$\square$

**Commentaire du correcteur.** La question est immédiate, mais l'énoncé prévient que $t_{i}$ inclut
le maintien en pression, le refroidissement et la solidification. C'est une hypothèse simplificatrice très
forte (sur une presse réelle, le refroidissement domine largement le remplissage) : la signaler en une
phrase montre du recul et ne coûte rien. Le piège de cohérence d'unités est ici évité si l'on a bien
exprimé $Q_{i}$ en c $m^{3}$/s; mélanger $V_{i}$ en c $m^{3}$ et $Q_{i}$ en $m^{3}$/s donne $1,4\times10^{6}$ s, soit seize jours, ce qu'un
regard critique doit détecter immédiatement.

**Question 4**

**Stratégie.** Les éjecteurs décrivent un aller-retour à vitesse constante : la distance parcourue est
le double de la course.
**Rédaction.** La course est $x_{e} = 0,15$ m et la vitesse $v_{e} = 0,3$ m/s, constante sur tout le trajet.
L'énoncé précise que les éjecteurs décrivent un aller-retour avant la fermeture du moule, donc la
longueur parcourue vaut $2x_{e}$ :
$t_{e} = \frac{2x_{e}}{v_{e}} = \frac{2 \times 0,15}{0,3}$

$t_{e} = \frac{2x_{e}}{v_{e}} = 1,0$ s

$\square$

**Commentaire du correcteur.** L'unique piège est le facteur 2 : un candidat pressé écrit $t_{e} =$
$x_{e}/v_{e} = 0,5$ s. L'aller-retour est explicitement mentionné dans l'énoncé, et il est physiquement
nécessaire — les éjecteurs doivent être rentrés avant que le moule ne se referme, sous peine de
collision. Le fait que les 10 pièces soient éjectées simultanément est également une information à
exploiter : le temps d'éjection ne se multiplie pas par 10.

**Question 5**

**Stratégie.** Une loi en trapèze à trois phases : accélération constante $a_{max}$ jusqu'à $v_{max}$, palier
à $v_{max}$, décélération constante $-a_{max}$ jusqu'à l'arrêt, avec égalité des durées d'accélération et de
décélération.
**Rédaction.** La phase 1 dure $t_{1} = v_{max}/a_{max} = 0,6/1 = 0,6$ s; la phase 3 dure la même durée
$t_{3} = t_{1} = 0,6$ s; la phase 2 est à vitesse constante $v_{max} = 0,6$ m/s. La durée du palier, calculée
à la question suivante, vaut $t_{2} = 0,12$ s. L'allure demandée est donc le trapèze suivant (le profil
d'accélération associé est ajouté en pointillé pour montrer les trois phases) :

$vmax = 0,6$ **phase 2 :** $x\ddot = 0$

)s
/ $0_{,4}$
m(
$\dot{x} p_{hase}$ **1 :** $x_{\ddot} = +_{amax} p_{hase}$ **3 :** $x_{\ddot} = -_{amax}$
$0,2$

$00 0,2 0,4 0,6 ,72 1,0 ,32$
$1= 0 =1$
$t t_{f}/^{o}$

$t$ (s)

L'aire sous la courbe vaut la distance parcourue $\Delta x = 0,432$ m.

Profil trapézoïdal : montée linéaire de pente $a_{max}$, palier à $v_{max}$, descente de pente $- a_{max}$

$\square$

**Commentaire du correcteur.** La question demande une allure : il faut donc un tracé propre,
avec les axes nommés et unités, les trois phases repérées, et surtout les grandeurs caractéristiques
( $v_{max}$, $t_{1}$, $t_{f/o}$) portées sur les axes. Un trapèze « flottant », sans valeurs, ne prouve rien. L'erreur
conceptuelle à éviter est de tracer un profil de position (courbe en S) ou d'accélération (créneaux) :
l'énoncé écrit $x\dot = f(t)$. Enfin, la symétrie accélération/décélération est imposée par l'énoncé, elle
n'est pas à démontrer.

**Question 6**

**Stratégie.** Découper la distance $\Delta x$ en trois contributions (accélération, palier, décélération) et
en déduire la durée du palier, puis la durée totale.
**Rédaction.** Phase 1 : partant du repos avec $x\ddot = a_{max}$, la vitesse $v_{max}$ est atteinte au bout de

$2 2$
$t_{1} = \frac{v_{max}}{a_{max}} = \frac{0,6}{1} = 0,6$ s$, d_{1} = \frac{1}{2}a_{max}t_{1} = \frac{v_{max}}{2a_{max}} = \frac{0,36}{2} = 0,18$ m$.$

Phase 3 : par symétrie, $t_{3} = t_{1} = 0,6$ s et $d_{3} = d_{1} = 0,18$ m.
Phase 2 : la distance restante vaut

$d_{2} = \Delta x - d_{1} - d_{3} = 0,432 - 0,18 - 0,18 = 0,072$ m$, t_{2} = \frac{d_{2}}{v_{max}} = \frac{0,072}{0,6} = 0,12$ s$.$

D'où la durée minimale de fermeture (ou d'ouverture) :

$t_{f/o} = t_{1} + t_{2} + t_{3} = \frac{2v_{max}}{a_{max}} + \frac{1}{v_{max}} \bigl(\Delta x - \frac{v_{max}}{a_{max}}^{2}\bigr) = \frac{\Delta x}{v_{max}} + \frac{v_{max}}{a_{max}}$

$t_{f/o} = \frac{\Delta x}{v_{max}} + \frac{v_{max}}{a_{max}} = 0,72 + 0,60 = 1,32$ s

$\square$

**Commentaire du correcteur.** La formule condensée $t = \Delta x/v_{max} + v_{max}/a_{max}$ est élégante
et mérite d'être dégagée : elle montre que la durée totale est celle d'un parcours à vitesse constante
augmentée du temps perdu en accélération. Deux vérifications de bon sens à mener : d'une part
$d_{1} + d_{3} = 0,36$ m $< \Delta x = 0,432$ m, sinon la vitesse $v_{max}$ ne serait jamais atteinte et le profil
serait triangulaire, pas trapézoïdal; d'autre part $t_{f/o} > \Delta x/v_{max} = 0,72$ s. Un candidat qui oublie
purement et simplement les phases d'accélération trouve 0,72 s et, en Q7, une durée de cycle de 3,7 s
— la conclusion de Q8 reste bonne, mais la démarche est fausse. Enfin, on remarquera que 1,32 s est
exactement la durée de la simulation de la figure 13 (partie 6) : cohérence à signaler, elle rassure.

**Question 7**

**Stratégie.** Sommer les quatre étapes du cycle : fermeture, injection, ouverture, éjection, la phase
de plastification/dosage étant en temps masqué.
**Rédaction.** Les quatre étapes se succèdent sans recouvrement, la fermeture et l'ouverture ayant
la même durée $t_{f/o}$ :

$t_{cycl} = t_{f/o} + t_{i} + t_{f/o} + t_{e} = 2t_{f/o} + t_{i} + t_{e}.$
$f_{er}\{_{m}\}_{e}\{_{t}\}_{ure} i_{n}\{_{je}\}_{c}\{_{ti}\}_{on} o_{u}\{_{v}\}_{er}\{_{t}\}_{ure} é_{j}\{_{e}\}_{ct}\{_{i}\}_{on}$

Application numérique :

$t_{cycl} = 2 \times 1,32 + 1,393 + 1,00 = 2,64 + 1,393 + 1,00$

$t_{cycl} = 2t_{f/o} + t_{i} + t_{e} \simeq 5,03$ s

$\square$

**Commentaire du correcteur.** Trois pièges. (i) Oublier que fermeture et ouverture comptent,
donc le facteur 2 sur $t_{f/o}$. (ii) Ajouter un temps de plastification/dosage : l'énoncé précise qu'il est
réalisé « en temps masqué », c'est-à-dire pendant le refroidissement, donc il n'entre pas dans la
somme. (iii) Écrire une formule littérale entièrement développée en fonction de $\Delta x$, $v_{max}$, $D_{f}$... :
l'énoncé demande « la formule littérale de la durée $t_{cycl}$ », et une expression en fonction des quatre
temps intermédiaires est parfaitement recevable et bien plus lisible. Présenter le bilan sous forme de
tableau ou de diagramme de Gantt est un plus.

**Question 8**

**Stratégie.** Comparer $t_{cycl}$ à $t_{moy}$ de la question 1, puis reconvertir en cadence pour quantifier
la marge.
**Rédaction.** On compare la durée réelle du cycle à la durée maximale admissible :

$t_{cycl} = 5,03$ s $< t_{moy} = 6,00$ s$.$

La cadence effectivement atteignable vaut

$C = \frac{3600n}{t_{cycl}} = \frac{3600 \times 10}{5,03} = 7,15 \times 10^{3}$ pièces/h $\geq 6000$ pièces/h$.$

$t_{cycl} \simeq 5,03$ s $< 6,00$ s $\Rightarrow$ l'exigence « 112 » est respectée, avec une marge de $16 \%$

$\square$

**Commentaire du correcteur.** Une question de conclusion vaut autant qu'une question de
calcul : il faut (i) rappeler le critère, (ii) comparer explicitement deux nombres, (iii) conclure par
une phrase affirmative citant l'exigence par son identifiant. Chiffrer la marge (0,97 s, soit 16 %
de cadence en réserve) est ce qui distingue une bonne copie d'une copie moyenne : cette réserve
absorbera l'allongement du temps d'injection sur des pièces plus épaisses. Ne pas écrire « le système
convient » sans citer les deux valeurs comparées.
## Partie 3 : étude géométrique et cinématique

Rappel du paramétrage (figure 7) : $O\vec A = \lambda\vec{x}_{0} + h\vec{y}_{0}$, $O\vec B = e\vec{x}_{3}$, $A\vec B = d\vec{x}_{2}$, $O\vec C = 2e\vec{x}_{3}$,
$C\vec D = L\vec{x}_{4}$, avec $\beta = (\vec{x}_{0},\vec{x}_{2})$, $\theta = (\vec{x}_{0},\vec{x}_{3})$, $\varphi = (\vec{x}_{0},\vec{x}_{4})$. Les solides sont : $0$ bâti, $1$ écrou, $2$
biellette, $3$ manivelle, $4$ bielle, $5$ moule mobile, $6$ vis.

**Question 9**

**Stratégie.** Trois rotations planes indépendantes autour de $\vec{z}_{0}$ : une figure plane par angle, tracée
dans le plan $(\vec{x}_{0},\vec{y}_{0})$, avec $\vec{z}_{0}$ sortant.
**Rédaction.** Les trois bases $\mathcal{B}_{2}$, $\mathcal{B}_{3}$, $\mathcal{B}_{4}$ se déduisent de $\mathcal{B}_{0} = (\vec{x}_{0},\vec{y}_{0},\vec{z}_{0})$ par rotation d'axe $\vec{z}_{0}$ et
d'angle respectivement $\beta$, $\theta$, $\varphi$ (dans les trois cas $\vec{z}_{i} = \vec{z}_{0}$) :

$\vec{y}_{0} \vec{y}_{0} \vec{y}_{0}$
$\vec{y}_{2} \vec{y}4$
$\vec{x}_{3}$
$\vec{y}_{3}$
$\vec{x}_{2}$
$\theta$
$\beta$
$\vec{x}_{0} \vec{x}_{0} \vec{x}_{0}$
$\vec{z}_{0} = \vec{z}_{2} \vec{z}_{0} = \vec{z}_{3} \vec{z}_{0} = \vec{z}_{4} \varphi$
$\vec{x}_{4}$

On en déduit les relations de projection, utilisées dans toute la suite :

$\vec{x}_{2} = cos\beta \vec{x}_{0} + sin\beta \vec{y}_{0}, \vec{x}_{3} = cos\theta \vec{x}_{0} + sin\theta \vec{y}_{0}, \vec{x}_{4} = cos\varphi\vec{x}_{0} + sin\varphi\vec{y}_{0}.$

Trois rotations planes d'axe $\vec{z}_{0}$ d'angles $\beta, \theta, \varphi$
$\square$

**Commentaire du correcteur.** La figure de changement de base est un automatisme attendu,
mais elle est très souvent bâclée : il faut faire apparaître l'axe de rotation sortant (donc le petit cercle
pointé), les quatre vecteurs, et l'arc orienté portant l'angle. Sa vraie utilité est mécanique : c'est elle
qui donne sans erreur de signe les projections $\vec{x}_{i} \cdot \vec{x}_{0} = cos$ et $\vec{x}_{i} \cdot \vec{y}_{0} = sin$, ainsi que $\vec{y}_{i} \cdot \vec{x}_{0} = -sin$.
L'erreur classique consiste à tracer un angle dans le mauvais sens, ce qui inverse un signe et fait
échouer toute la partie suivante. Une figure par angle, et non les trois superposées : la lisibilité est
notée.

**Question 10**

$\vec{x}$ e **S** t **t** $\vec{y}$ **rat** à **é** l **g**'a **ie** id**.** eÉdcerisrerellaatrieolnastidoen ldaeqCuehsatsiloens 9su. r le cycle fermé $O \rightarrow A \rightarrow B \rightarrow O$ puis projeter sur
$0 0$
**Rédaction.** Le cycle $OABO$ est fermé, donc

$O\vec A + A\vec B + B\vec O = \vec0 \Leftarrow\Rightarrow \lambda\vec{x}_{0} + h\vec{y}_{0} + d\vec{x}_{2} - e\vec{x}_{3} = \vec0.$

En projetant sur $\vec{x}_{0}$ puis sur $\vec{y}_{0}$ :

$\Bigl\{\lambda + dcos\beta - ecos\theta = 0$

$h + dsin\beta - esin\theta = 0$

$\square$
**Commentaire du correcteur.** Le point technique est le signe de $B\vec O = -O\vec B$ : l'énoncé donne
$O\vec B$, pas $B\vec O$. Une erreur ici change $P$ et $R$ à la question 11 et rend l'exploitation impossible.
Deuxième point : la fermeture doit être écrite vectoriellement d'abord, puis projetée — l'énoncé
le demande explicitement en deux temps, et un candidat qui écrit directement les deux équations
scalaires perd la moitié des points. On notera que $h$ et $d$ ne sont pas donnés numériquement : c'est
normal, la suite sera menée littéralement puis remplacée par une lecture graphique.

**Question 11**

**Stratégie.** Isoler les termes en $\beta$ dans les deux équations, élever au carré et sommer : $cos^{2} \beta +$
$sin^{2} \beta = 1$ élimine $\beta$.

**Rédaction.** Le système précédent se réécrit

$\Bigl\{dcos\beta = ecos\theta - \lambda$

$dsin\beta = esin\theta - h$

En élevant au carré et en sommant, le terme de gauche vaut $d^{2}(cos^{2} \beta + sin^{2} \beta) = d^{2}$ :

$d^{2} = (ecos\theta - \lambda)^{2} + (esin\theta - h)^{2} = e^{2} cos^{2} \theta - 2e\lambda cos\theta + \lambda^{2} + e^{2} sin^{2} \theta - 2ehsin\theta + h^{2},$

soit, en regroupant et en utilisant $cos^{2} \theta + sin^{2} \theta = 1$ :

$d^{2} = e^{2} + \lambda^{2} + h^{2} - 2e\lambda cos\theta - 2ehsin\theta.$

En isolant les termes trigonométriques :

$2e\lambda cos\theta + 2ehsin\theta = \lambda^{2} + h^{2} + e^{2} - d^{2},$

c'est-à-dire $P cos\theta + Qsin\theta = R$ avec

$P = 2e\lambda, Q = 2eh, R = \lambda^{2} + h^{2} + e^{2} - d^{2}$

$\square$

**Commentaire du correcteur.** C'est la question technique de la partie. La méthode « isoler
l'angle indésirable, élever au carré, sommer » est le réflexe standard d'élimination en fermeture
géométrique : elle doit être annoncée avant d'être menée. Deux fautes fréquentes : oublier les doubles
produits (le $-2e\lambda cos\theta$), ou élever au carré avant d'avoir isolé $\beta$, ce qui produit des termes croisés
$cos\beta cos\theta$ qu'on ne sait plus éliminer. On soulignera aussi que $P$ et $R$ dépendent de $\lambda$ : la relation
obtenue est implicite, ce qui justifie que l'énoncé fournisse ensuite la courbe $\theta = f(\lambda)$ plutôt qu'une
expression explicite.

**Question 12**

**Stratégie.** Utiliser la mise en forme fournie par l'énoncé : le membre de gauche devient $cos(\theta-\psi)$
après normalisation par $\surd P^{2} + Q^{2}$.

$\sqrt{P^{2} + Q^{2}}$
**Rédaction.** En div $os\theta + Qsin\theta$ (jamais nul d'après l'énoncé) et
$\frac{isant P c}{P^{2} + Q^{2}} \frac{= R par}{P^{2} + Q^{2}}$
en posant $cos\psi = P/\surd$ , $sin\psi = Q/\surd$ :

$cos\psi cos\theta + sin\psi sin\theta = \frac{R}{P^{2} + Q^{2}}.$
$\surd$

D'après la formule rappelée $cos(x-y) = cosxcosy+sinxsiny$, le membre de gauche vaut $cos(\theta-\psi)$,
d'où $\Bigl( \Bigr)$
$cos(\theta - \psi) = \sqrt{\surd}_{\frac{R}{P^{2} + Q^{2}}}=\Rightarrow \theta - \psi = \pm arccos \frac{R}{P^{2} + Q^{2}} .$

$\sqrt{P^{2} + Q^{2}} \sqrt{P^{2} + Q^{2}}$
Comme $\psi$ est l'angle tel que $cos\psi = P/$ et $sin\psi = Q/$ , on peut l'écrire $\psi =$
$atan2(Q,P)$ (soit $arctan(Q/P)$ pour $P > 0$), et finalement

$\theta = atan2(Q,P) \pm arccos\Bigl(\surd_{\frac{R}{P^{2} + Q^{2}}}\Bigr) = arctan\frac{2eh}{2e\lambda} \pm arccos\frac{\lambda^{2} + h^{2} 2 d^{2}}{2e}\surd_{\frac{+ e -}{\lambda^{2} + h^{2}}}$

$\square$

**Commentaire du correcteur.** Trois exigences de rigueur. (i) Le $\pm$ n'est pas cosmétique : il
traduit les deux configurations symétriques du mécanisme (coude « en haut » ou « en bas »); c'est la
construction réelle qui tranche, et la courbe de la figure 8 correspond à une seule des deux branches.
(ii) $arctan(Q/P)$ seul est insuffisant car $arctan$ ne distingue pas $\psi$ de $\psi + \pi$ ; comme $\lambda$ change de
signe pendant le mouvement, $P$ aussi, donc la détermination doit être précisée (d'où $atan2$). (iii)
Lseix'gepnxlaoislietterenrec»set:dui'nnuuntveirlaesiodlpueltuciohs.nerLcs'huéepnrpooànscleé'in $\vert$ i $R$ vned $\vert$ ri $\leq$ sqeur $\surd$ e. l $P$ u $i^{2}$-m $+$ ê $Qm^{2}$ e, qcounedciteitotne dexepfreersmsieotnureestdu« mtréocpanciosmmpele—xe làa

**Question 13**

**Stratégie.** Lire sur la figure 8 les deux abscisses $\lambda$ correspondant aux deux positions extrêmes
$\theta = 0^{\circ}$ (moule fermé) et $\theta = 90^{\circ}$ (moule ouvert).

**Rédaction.** Sur le tracé $\theta = f(\lambda)$ de la figure 8, la courbe est strictement décroissante; on lit :

Position du moule $\theta \lambda$ lu sur la figure 8
fermé $0^{\circ} \lambda_{f} \simeq +150$ mm
ouvert $90^{\circ} \lambda_{o} \simeq -150$ mm

L'amplitude du déplacement horizontal de l'écrou $1$ vaut donc

$\Delta\lambda = \vert\lambda_{f} - \lambda_{o}\vert = \vert150 - (-150)\vert$

$\Delta\lambda \simeq 300$ mm $= 0,30$ m
$\square$

**Commentaire du correcteur.** Une lecture graphique se rédige : on annonce les deux points lus,
on donne leurs coordonnées, on prend la différence. Deux erreurs classiques : donner $\lambda_{o} = -150$ mm
comme réponse (c'est une position, pas une amplitude), et oublier que $\lambda$ est algébrique — l'énoncé le
souligne (« peut être $\geq 0$ ou $\leq 0$ ») précisément parce que le passage par zéro est nécessaire pour que
$\Delta\lambda = 300$ mm et non $150$ mm. La valeur d'arrondi importe peu (295 ou 305 mm sont acceptables)
mais elle se propage jusqu'à Q16 : il faut donc annoncer clairement la valeur retenue.

**Question 14**

**Stratégie.** Vitesse moyenne = amplitude / durée, en négligeant les phases d'accélération comme
l'autorise l'énoncé.
**Rédaction.** Sur la durée $\Delta t = 1,2$ s imposée, l'écrou $1$ parcourt $\Delta\lambda = 0,30$ m à vitesse supposée
constante :
$\dot{\lambda}_{moy} = \frac{\Delta\lambda}{\Delta t} = \frac{0,300}{1,2}$

$\dot{\lambda}_{moy} = \frac{\Delta\lambda}{\Delta t} = 0,25$ m/s

$\square$

**Commentaire du correcteur.** Rien de technique, mais deux points de rigueur : la conversion
mtromuv $\rightarrow$ é $t$ m (l $=$'én $1$ o$,3$ n $2$ césipmopuorselel **m** e **o** ré **u** s **l** u **e**.ltLates«deenuxmv/asle»u)r,sentelasecocohnétrreendcieseanvtecpalas :p $\Delta$ ar $t$ ti $=$ e 2 $1$,$,2$ oùs le'sotnicaivauint

$f/o$
cahier des charges de pré-dimensionnement portant sur l' **écrou**, phases d'accélération négligées, alors
que 1,32 s intégrait le trapèze de vitesse du moule. Signaler cette différence de périmètre montre
qu'on ne calcule pas en aveugle.

**Question 15**

**Stratégie.** Un système vis/écrou de pas $p_{v}$ transforme un tour de vis en une translation de $p_{v}$ :
la relation est purement géométrique.
**Rédaction.** Par définition du pas, un tour complet de la vis $6$ par rapport au bâti $0$ fait avancer
l'écrou $1$ (bloqué en rotation, cf. partie 4) de $p_{v}$. Si $N_{6/0}$ est exprimée en tr/min, la vis effectue
$N_{6/0}/60$ tours par seconde, donc

$\dot{\lambda}_{moy} = p_{v} \cdot \frac{N_{6/0}}{60} (\dot{\lambda}$ en m/s$, N_{6/0}$ en tr/min$, p_{v}$ en m/tr$)$

$\square$

**Commentaire du correcteur.** Le facteur 60 est l'unique difficulté, et c'est la faute la plus
fréquente de toute la partie : l'énoncé précise « ces vitesses sont exprimées en tr/min », l'unité du
pas est m/tr, donc $p_{v}N_{6/0}$ est en m/min et il faut diviser par 60. Écrire $\dot{\lambda} = p_{v} \omega/2\pi$ est également
juste, mais alors $\omega$ est en rad/s et il faut le dire. Un candidat qui mélange les deux écritures introduit
un facteur $2\pi/60$ parasite. Noter enfin l'hypothèse implicite : l'écrou ne tourne pas par rapport au
bâti, ce qui n'est vrai que grâce au guidage étudié en partie 4.

**Question 16**

**Stratégie.** Une courroie crantée impose l'égalité des vitesses linéaires en périphérie, donc le
rapport de réduction est l'inverse du rapport des nombres de dents.
**Rédaction.** Pour une transmission poulies-courroie crantées, le rapport de transmission vaut

$\frac{N_{6/0}}{N_{m}} = \frac{Z_{m}}{Z_{6}} =\Rightarrow N_{m} = N_{6/0} \frac{Z_{6}}{Z_{m}}.$

En reportant la relation de la question 15 ( $N_{6/0} = 60\dot{\lambda}_{moy}/p_{v}$) :

$\dot$
$N_{m} = \frac{60\lambda_{moy}}{p_{v}} \cdot \frac{Z_{6}}{Z_{m}}.$

Application numérique avec $\dot{\lambda}_{moy} = 0,25$ m/s, $p_{v} = 0,03$ m/tr, $Z_{6} = 90$, $Z_{m} = 30$ :

$N_{6/0} = \frac{60 \times 0,25}{0,03} = 500$ tr/min$, N_{m} = 500 \times \frac{90}{30} = 500 \times 3$

$\dot$
$N_{m} = \frac{60\lambda_{moy} Z_{6}}{p_{v} Z_{m}} = 1500$ tr/min

$\square$

**Commentaire du correcteur.** Le piège est le sens du rapport : la poulie motrice porte $Z_{m} = 30$
dents, la réceptrice $Z_{6} = 90$ dents, donc la vis tourne trois fois moins vite que le moteur — c'est
un réducteur. Un candidat qui inverse trouve $N_{m} = 167$ tr/min, valeur qu'un regard critique doit
rejeter (un moteur de presse ne tourne pas à 167 tr/min sans réducteur supplémentaire). Ce résultat
est à confronter à l'exigence « 1121 » (vitesse nominale du moteur d'au moins 1800 tr/min) : le
besoin étant de 1500 tr/min, un moteur nominalement à 1900 tr/min (donnée de la partie 5) couvre
le besoin avec de la marge. Signaler cette confrontation est valorisé.

**Question 17**

**Stratégie.** Pour $\theta = 90^{\circ}$, $O\vec C$ est vertical et $O\vec D$ horizontal : le triangle $OCD$ est rectangle en
$O$, Pythagore suffit.
**Rédaction.** Le moule $5$ étant en translation selon $\vec{x}_{0}$, le point $D$ décrit l'axe $(O,\vec{x}_{0})$ : $O\vec D =$
$\Vert O\vec D\Vert\vec{x}_{0}$. Par ailleurs $O\vec D = O\vec C + C\vec D = 2e\vec{x}_{3} + L\vec{x}_{4}$.
Pour $\theta = 90^{\circ}$, $\vec{x}_{3} = \vec{y}_{0}$ donc $O\vec C = 2e\vec{y}_{0}$ est perpendiculaire à $O\vec D$ : le triangle $OCD$ est rectangle
en $O$, d'hypoténuse $CD = L$ :

$2 2 2 \sqrt{L^{2} - 4e^{2}}$
$L = (2e) + \Vert O\vec D\Vert =\Rightarrow \Vert O\vec D\Vert = .$

$\vec{y}_{0}$

$C$
$\theta = 90^{\circ}$ **(moule ouvert)**
$L = 400$
$2e = 300$

$\sqrt{L^{2} - 4e^{2}} \vec{x}0$
$O\Vert O\vec D\Vert = \simeq 265D$

Application numérique avec $e = 150$ mm et $L = 400$ mm :
$\sqrt{70000}_{2 2}\sqrt{160000 - 90000} \surd$
$\Vert O\vec D\Vert = 400 - 300 = =$

$\sqrt{L^{2} - 4e^{2}}$
$\Vert O\vec D\Vert_{\theta=90}\circ = \simeq 264,6$ mm

$\square$

**Commentaire du correcteur.** L'énoncé oriente explicitement vers « l'étude du triangle $OCD$
» : il faut donc tracer ce triangle et justifier l'angle droit, plutôt que de se lancer dans une projection
vectorielle générale (qui marche aussi, via $2esin\theta + Lsin\varphi = 0$, mais coûte trois lignes de plus). Le
piège numérique est $\Vert O\vec C\Vert = 2e = 300$ mm et non $e = 150$ mm : le facteur 2 est dans la donnée
$O\vec C = 2e\vec{x}_{3}$. Avec $e$ au lieu de $2e$ on trouve 371 mm et l'amplitude finale est fausse. Vérification de
bon sens : $2e < L$, sinon le triangle n'existerait pas.

**Question 18**

**Stratégie.** Même méthode pour $\theta = 0^{\circ}$ : les trois points sont alignés sur $\vec{x}_{0}$, puis faire la différence
des deux positions extrêmes.
**Rédaction.** Pour $\theta = 0^{\circ}$, $\vec{x}_{3} = \vec{x}_{0}$, donc $O\vec C = 2e\vec{x}_{0}$ : le point $C$ est sur l'axe $(O,\vec{x}_{0})$, tout
comme $D$. Le triangle $OCD$ est alors aplati, $\varphi = 0$ et $\vec{x}_{4} = \vec{x}_{0}$ :

$\Vert O\vec D\Vert_{\theta=0}\circ = 2e + L = 2 \times 150 + 400 = 700$ mm$.$

L'amplitude d'ouverture du moule $5$, qui est solidaire de $D$, vaut donc

$\Delta x = \Vert O\vec D\Vert_{\theta=0}\circ - \Vert O\vec D\Vert_{\theta=90}\circ = 700 - 264,6$

$\sqrt{L^{2} - 4e^{2}}$
$\Delta x = 2e + L - \simeq 435,4$ mm

L'exigence « 1211 » impose une longueur d'ouverture d'au moins 400 mm : $435,4$ mm $\geq 400$ mm,
l'exigence est **respectée** (marge de 35 mm, soit $+9 \%$). $\square$

**Commentaire du correcteur.** C'est la question « conclure » de la partie, et elle récompense
trois choses : la justification de l'alignement pour $\theta = 0$ (le mécanisme est en position d'alignement,
c'est précisément le principe de la genouillère, qui donne un effort de fermeture théoriquement infini
pour un couple moteur fini — d'où l'exigence « 12 »), le calcul de la différence et non d'une position,
et la confrontation explicite à l'exigence citée par son identifiant. Erreur classique : conclure sur
$\Vert O\vec D\Vert = 700$ mm (« $700 > 400$, c'est bon ») alors que c'est l'amplitude, donc la course disponible
pour extraire la pièce, qui est en jeu.
## Partie 4 : étude des liaisons

**Question 19**

**Stratégie.** Recenser les liaisons de la figure 10 entre $0$, $1$ et $6$, puis distinguer les chemins : deux
liaisons reliant le même couple de solides sont en parallèle.
**Rédaction.** La figure 10 fait apparaître :
— en $J$ et en $K$ : deux liaisons **pivot glissant** (linéaires annulaires longues) d'axes $(J,\vec{x}_{0})$ et $(K,\vec{x}_{0})$,
parallèles et distincts, entre le bâti $0$ et l'écrou $1$;
— en $L$ : une liaison **hélicoïdale** d'axe $(L,\vec{x}_{0})$ et de pas $p_{v}$ entre la vis $6$ et l'écrou $1$;
— en $M$ : une liaison **pivot** d'axe $(M,\vec{x}_{0})$ entre le bâti $0$ et la vis $6$.
D'où le graphe de structure :

**pivot glissant en** $K$**, d'axe** $(K,\vec{x}_{0})$

$0 1$

**pivot glissant en** $J$**, d'axe** $(J,\vec{x}_{0})$

**pivot en** $M$ **hélicoïdale en** $L$
**d'axe** $(M,\vec{x}_{0})$ **d'axe** $(L,\vec{x}_{0})$**, pas** $p_{v}$

$6$

Les liaisons en $J$ et $K$ relient toutes deux $0$ à $1 \Rightarrow$ elles sont en **parallèle**
$\square$

**Commentaire du correcteur.** La confusion série/parallèle est la faute reine de cette question.
Le critère est purement topologique : deux liaisons sont en parallèle si elles relient le même couple
de solides, en série si elles se succèdent par l'intermédiaire d'un solide tiers. Ici $J$ et $K$ joignent $0$ à
$1$ lgar:alppiahairesaodlnloèiléteq.puEoivrnatelreren,vtpaenouc $0$ h$/$ re $1$ ch $0$ uan $\rightarrow$ qeue $6$ boa $\rightarrow$ urêct $1$ lee,(pfleeirvmnootémepu—dise hcla'éellsiictaoicsïedotnatl,ees)obenosutacxuleeneeqtucshioarnîennpedoienlnetsm:éuréinceae,naqirusêmitfeeoérutmtiqieluea.evtLéeeec

seulement « liaison » ne vaut rien.

**Question 20**

**Stratégie.** Un pivot glissant d'axe $(K,\vec{x}_{0})$ laisse libres une rotation et une translation autour
de/le long de $\vec{x}_{0}$ : le torseur cinématique a deux composantes non nulles, le torseur statique en a
quatre (dualité, la somme fait toujours 6).
**Rédaction.** La liaison en $K$ est un pivot glissant d'axe $(K,\vec{x}_{0})$. Les deux mobilités sont $\omega_{1}$
(rotation autour de $\vec{x}_{0}$) et $v_{1}$ (translation selon $\vec{x}_{0}$); les quatre inconnues statiques transmissibles
sont les deux composantes de résultante et les deux composantes de moment perpendiculaires à
l'axe :
$\{\mathcal{T}_{0\rightarrow1}\}_{K} = \left\{\left\{ ZY0_{K} MN0_{K} \right\}\right\} \{\mathcal{V}_{1/0}\}_{K} = \left\{\left\{ \omega00^{1} v00^{1} \right\}\right\}$

$K K K,(\vec{x}0\vec{,y}0\vec{,z}0) K,(\vec{x}0\vec{,y}0\vec{,z}0)$

soit vectoriellement $R\vec_{0\rightarrow1} = Y_{K}\vec{y}_{0}+Z_{K}\vec{z}_{0}$, $M\vec_{K,0\rightarrow1} = M_{K}\vec{y}_{0}+N_{K}\vec{z}_{0}$, et $\Omega\vec_{1/0} = \omega_{1}\vec{x}_{0}$, $V\vec_{K\in1/0} = v_{1}\vec{x}_{0}$.

Pivot glissant d'axe $(K,\vec{x}_{0}) : 2$ mobilités$, 4$ inconnues statiques$, X_{K} = 0$ et $L_{K} = 0$

$\square$

**Commentaire du correcteur.** Le contrôle imparable est le comptage : degrés de liberté +
inconnues statiques $= 6$ pour une liaison usuelle. Ici $2 + 4 = 6$. Le second contrôle est la dualité :
les composantes nulles du torseur statique sont exactement celles qui sont non nulles dans le torseur
cinématique — le produit (comoment) des deux torseurs est nul, c'est la traduction du caractère
parfait de la liaison. Deux fautes fréquentes : oublier d'annuler le moment $L_{K}$ selon $\vec{x}_{0}$ (on obtiendrait
un pivot glissant capable de transmettre un couple, ce qui n'a pas de sens), et ne pas préciser le
point et la base d'écriture, sans lesquels un torseur n'a aucun sens.

**Question 21**

**Stratégie.** Méthode cinématique : le torseur de la liaison équivalente de deux liaisons en parallèle
appartient à l'intersection des deux torseurs cinématiques. On écrit celui de $K$, on le transporte en
$J$ et on impose la forme autorisée en $J$.
**Rédaction.** Les deux liaisons étant en parallèle, on a $\{\mathcal{V}_{1/0}\}_{éq} = \{\mathcal{V}_{1/0}\}_{J} \cap \{\mathcal{V}_{1/0}\}_{K}$.
Partons du torseur écrit en $K$ : $\Omega\vec_{1/0} = \omega_{1}\vec{x}_{0}$ et $V\vec_{K\in1/0} = v_{1}\vec{x}_{0}$. Transportons-le en $J$. La donnée
$K\vec L = L\vec J = a\vec{z}_{0}$ donne $K\vec J = 2a\vec{z}_{0}$, et la formule de changement de point s'écrit

$V\vec_{J\in1/0} = V\vec_{K\in1/0} + \Omega\vec_{1/0} \wedge K\vec J = v_{1}\vec{x}_{0} + \omega_{1}\vec{x}_{0} \wedge 2a\vec{z}_{0} = v_{1}\vec{x}_{0} - 2a\omega_{1} \vec{y}_{0}$

(car $\vec{x}_{0} \wedge \vec{z}_{0} = -\vec{y}_{0}$).
Or la liaison en $J$ est elle aussi un pivot glissant d'axe $(J,\vec{x}_{0})$ : elle impose $V\vec_{J\in1/0}$ colinéaire à
$\vec{x}_{0}$, donc sa composante sur $\vec{y}_{0}$ est nulle :

$-2a\omega_{1} = 0 =\Rightarrow \omega_{1} = 0 (a /= 0).$

Il reste
$\{\mathcal{V}_{1/0}\}_{éq} = \left\{\left\{ 000 v00^{1} \right\}\right\}$

$\forall P,(\vec{x}0\vec{,y}0\vec{,z}0)$
un torseur de résultante nulle et de moment uniforme $v_{1}\vec{x}_{0}$ : c'est un **torseur couple**, donc un
mouvement de translation rectiligne de direction $\vec{x}_{0}$. Dualement, la liaison équivalente transmet 5
inconnues statiques ( $X = 0$ seul est nul).

Liaison équivalente $0/1 :$ **glissière de direction** $\vec{x}_{0} (1$ mobilité$, 5$ inconnues statiques$)$

$\square$

**Commentaire du correcteur.** Le point décisif est que les deux axes sont parallèles mais
distincts : deux pivots glissants coaxiaux redonneraient un simple pivot glissant (liaison hyperstatique
de degré 4), alors que deux axes décalés de $2a$ suppriment la rotation et laissent une glissière. La
démonstration exige donc d'utiliser $K\vec J /= \vec0$; un candidat qui « voit » le résultat sans transporter
le torseur ne prouve rien. Attention aussi au signe du produit vectoriel et au fait que $K\vec J = 2a\vec{z}_{0}$
et non $a\vec{z}_{0}$ (le point $L$ est au milieu). La méthode statique est acceptable mais plus longue : il faut
alors sommer les deux torseurs statiques et réduire au même point. Le résultat est cohérent avec la
fonction attendue : l'écrou doit être guidé en translation pure pour que la liaison hélicoïdale en $L$
transforme la rotation de la vis en translation.
## Partie 5 : dimensionnement du moteur

Données : $J_{m} = 15 \cdot 10^{-4}$ kg $\cdot m^{2}$, $r = \omega_{v}/\omega_{m} = Z_{m}/Z_{6} = 1/3$, $i = \dot{\lambda}/x\dot$, $p_{v} = 0,03$ m/tr,
$g = 9,81$ m/ $s^{2}$ selon $-\vec{y}_{0}$, liaisons parfaites et rendements unitaires, masses et inerties des pièces $1$,
$2$, $2^{\prime}$, $3$, $3^{\prime}$, $4$, $4^{\prime}$ négligées, $M$ masse de la partie mobile du moule $5$.

**Question 22**

**Stratégie.** Assimiler la vis à un cylindre plein, exprimer sa masse par la masse volumique et le
volume, puis appliquer $J = mR^{2}/2$.

**Rédaction.** La vis $6$ est assimilée à un cylindre plein de longueur $L_{v}$, de diamètre moyen $d_{v}$
(donc de rayon $R = d_{v}/2$) et de masse volumique $\rho$. Sa masse vaut

$2$
$m_{v} = \rho V = \rho \frac{\pi d_{v}}{4} L_{v}.$

Le moment d'inertie autour de son axe de révolution s'écrit alors

$J_{v} = \frac{m_{v}R}{2}^{2} = \frac{1}{2} \bigl(\rho\frac{\pi d_{v}L_{v}}{4}^{2}\bigr)\bigl(\frac{d_{v}}{2}\bigr)^{2} = \frac{\rho\pi d_{v} L_{v}}{32}^{4}$

$2 4$
$J_{v} = \frac{m_{v}d_{v}}{8} = \frac{\pi\rho L_{v} d_{v}}{32}$

$\square$

**Commentaire du correcteur.** La formule rappelée par l'énoncé est $J = mR^{2}/2$ avec $R$ le
rayon : substituer $d_{v}$ à la place de $d_{v}/2$ multiplie le résultat par 4. Le second piège est de s'arrêter à
$J_{v} = m_{v}d_{v}^{2}/8$ : l'énoncé demande une expression « en fonction de ses caractéristiques dimensionnelles
et de masse », donc il faut faire apparaître $\rho$, $L_{v}$ et $d_{v}$. On retiendra la dépendance en $d_{v}^{4}$ : doubler
le diamètre de la vis multiplie son inertie par 16, ce qui est l'argument physique pour la garder fine
— argument qu'il est judicieux de mentionner en une phrase.

**Question 23**

**Stratégie.** Remonter la chaîne : moteur $\rightarrow$ courroie ( $r$) $\rightarrow$ vis/écrou ( $p_{v}$) $\rightarrow$ genouillère ( $i$).

**Rédaction.** Chaînons successifs :
— courroie crantée : $\omega_{v} = r \omega_{m}$ avec $r = Z_{m}/Z_{6} = 1/3$;
— système vis/écrou de pas $p_{v}$ : $\dot{\lambda} = \frac{p_{v}}{2\pi} \omega_{v}$ ( $\omega_{v}$ en rad/s);

$\dot \dot$
— genouillère : $i = \frac{\lambda}{x\dot}$, donc $x\dot = \frac{\lambda}{i}$.

En composant :
$x\dot = \frac{p_{v} r}{2\pi i} \omega$
$\frac{m}{-3}$

On pose ensuite $x\dot = k \omega_{m}$ avec $k = \frac{p_{v}r}{2\pi i} = 2,4 \cdot 10$ m (par radian), ce qui correspond à $i \simeq 0,66$

— valeur cohérente avec les parties précédentes puisque $\Delta\lambda/\Delta x = 300/435,4 = 0,69$. $\square$

**Commentaire du correcteur.** Ici les vitesses de rotation sont notées $\omega$ et sont « en rad/s »
d'après l'énoncé : le facteur de conversion du pas est donc $2\pi$ et non 60 (contrairement à la question
15, qui travaillait en tr/min). Passer de l'une à l'autre sans le dire est la faute la plus coûteuse de
la partie. Second piège : le rapport $i$ est défini comme $\dot{\lambda}/x\dot$, donc il apparaît au dénominateur —
l'inverser change $k$ d'un facteur $i^{2} \simeq 0,44$ et fausse $C_{m}$. Vérifier la cohérence numérique de $k$ avec les
données de la partie 3, comme ci-dessus, est exactement le type de contrôle attendu d'un ingénieur.

**Question 24**

**Stratégie.** Sommer les énergies cinétiques des seules pièces non négligées (arbre moteur, vis,
moule), puis tout exprimer en fonction de $\omega_{m}$ et factoriser.
**Rédaction.** Les masses et inerties de $1$, $2$, $2^{\prime}$, $3$, $3^{\prime}$, $4$, $4^{\prime}$ étant négligées, seuls trois termes
subsistent : l'arbre moteur en rotation ( $J_{m}$, $\omega_{m}$), la vis $6$ en rotation ( $J_{v}$, $\omega_{v}$) et le moule $5$ en
translation ( $M$, $x\dot$) :
$E_{c}(S/0) = \frac{1}{2}J_{m}\omega_{m}^{2} + \frac{1}{2}J_{v}\omega_{v}^{2} + \frac{1}{2}Mx\dot^{2}.$

Avec $\omega_{v} = r\omega_{m}$ et $x\dot = k \omega_{m}$ :

$E_{c}(S/0) = \frac{1}{2} \bigl(J_{m} + r^{2}J_{v} + Mk^{2}\bigr)\omega_{m}^{2}$

On identifie l'inertie équivalente ramenée à l'arbre moteur en écrivant $E_{c} = \frac{1}{2}J_{eq}\omega_{m}^{2}$ :

$E_{c}(S/0) = \frac{1}{2} \bigl(J_{m} + r^{2}J_{v} + Mk^{2}\bigr)\omega_{m}^{2}$ et $J_{eq} = J_{m} + r^{2}J_{v} + Mk^{2}$

$\square$

**Commentaire du correcteur.** Le cœur de la question est le carré des rapports de transmission :
une inertie ramenée à l'arbre moteur est multipliée par $r^{2}$, une masse par $k^{2}$. Écrire $rJ_{v}$ ou $kM$
est l'erreur la plus fréquente, et elle est dimensionnellement détectable ( $[Mk^{2}] =$ kg $\cdot m^{2}$, cohérent
avec une inertie; $[Mk]$ ne l'est pas). Deuxième point : le moule $5$ est en translation, donc son
énergie cinétique est $\frac{1}{2}Mx\dot^{2}$ sans terme de rotation — inutile de chercher son inertie. Enfin, l'énoncé
demande l'énergie « en fonction de $\omega_{m}$ » : laisser $\omega_{v}$ ou $x\dot$ dans la réponse ne répond pas à la question.
Numériquement $J_{eq} = 2 \cdot 10^{-2}$ kg $\cdot m^{2}$ est fourni ensuite, soit plus de treize fois $J_{m}$ : c'est la masse
du moule ramenée à l'arbre qui domine.

**Question 25**

**Stratégie.** Recenser les actions extérieures à $S$ et les liaisons internes, et identifier lesquelles
travaillent.

**Rédaction.** L'ensemble isolé est $S = \{$ axe moteur, $1$, $2$, $3$, $4$, $5$, $6\}$.

Puissances extérieures.
— Couple moteur $C_{m}$ appliqué sur l'arbre moteur : $\mathcal{P} = C_{m} \omega_{m} /= 0$.
— Pesanteur : le moule $5$ est en translation selon $\vec{x}_{0}$ horizontal, or $\vec{g} = -g \vec{y}_{0}$ est vertical, donc
$\mathcal{P}_{pes} = M\vec{g} \cdot x\dot \vec{x}_{0} = 0$. Les autres pièces sont de masse négligée.
— Liaisons de $S$ avec le bâti $0$ (pivot en $M$, glissière équivalente $0/1$, guidage du moule $5$) : ces
liaisons sont parfaites et le bâti est fixe, donc leur puissance est nulle.
Puissances intérieures. Toutes les liaisons internes à $S$ (hélicoïdale $6/1$, pivots en $A$, $B$, $C$, $D$)
sont supposées parfaites, et les solides indéformables : $\mathcal{P}_{int} = 0$.

$\mathcal{P}_{ext} = C_{m} \omega_{m}$ et $\mathcal{P}_{int} = 0$

$\square$

**Commentaire du correcteur.** Une question de bilan se rédige en listant les actions, pas en
donnant directement le résultat : on attend la mention explicite de la pesanteur et sa puissance nulle
(avec la justification : mouvement horizontal), ainsi que la mention des liaisons parfaites. C'est là
que l'énoncé rentabilise l'hypothèse « rendements égaux à 1 ». Le piège est d'oublier que le poids
ne travaille pas : un candidat qui ajoute $-Mgx\dot$ obtient un couple moteur surestimé de plusieurs
newton-mètres. À l'inverse, oublier la puissance intérieure nulle fait perdre la moitié des points : la
question demande explicitement les deux.

**Question 26**

**Stratégie.** Appliquer $\frac{dE_{c}(S/0)}{dt} = \mathcal{P}_{ext} + \mathcal{P}_{int}$ et simplifier par $\omega_{m}$.

**Rédaction.** Le repère lié au bâti $0$ étant supposé galiléen, le théorème de l'énergie cinétique
appliqué à $S$ s'écrit
$\frac{dE_{c}(S/0)}{dt} = \mathcal{P}_{ext\rightarrow S} + \mathcal{P}_{int à S}.$

Or $E_{c} = \frac{1}{2}J_{eq}\omega_{m}^{2}$ avec $J_{eq}$ constante, donc $\frac{dE_{c}}{dt} = J_{eq} \omega_{m} \omega\dot_{m}$. En reportant le bilan de la question

25 :
$J_{eq} \omega_{m} \omega\dot_{m} = C_{m} \omega_{m}.$

En simplifiant par $\omega_{m} /= 0$ (le mouvement est effectivement en cours) :

$C_{m} = J_{eq} \omega\dot_{m}$

$\square$

**Commentaire du correcteur.** Trois points de rigueur. (i) $J_{eq}$ n'est constante que parce que
l'énoncé suppose $i$ (donc $k$) constant : en toute rigueur, la genouillère a un rapport variable et
$J_{eq}$ dépendrait de $\theta$, faisant apparaître un terme $\frac{1}{2} \frac{dJeq}{dt}\omega_{m}^{2}$. Le signaler est un vrai plus. (ii) La
simplification par $\omega_{m}$ doit être justifiée. (iii) L'équation obtenue est celle d'un axe équivalent :
le couple moteur ne sert ici qu'à accélérer l'inertie équivalente, puisque aucune action extérieure
résistante ne travaille — la presse est étudiée en phase de déplacement à vide, pas en phase de
verrouillage.

**Question 27**

**Stratégie.** Convertir l'accélération linéaire imposée au moule en accélération angulaire moteur
via $k$, puis appliquer la relation précédente.

**Rédaction.** De $x\dot = k \omega_{m}$ avec $k$ constant, on tire par dérivation $x\ddot = k \omega\dot_{m}$, donc
$\omega\dot_{m} = \frac{x\ddot}{k} = \frac{1}{2,4 \cdot 10^{-3}} = 416,7$ rad/s $.$
$2$

D'où le couple moteur nécessaire :

$C_{m} = J_{eq} \omega\dot_{m} = 2 \cdot 10^{-2} \times 416,7$

$C_{m} = \frac{J_{eq} x\ddot}{k} \simeq 8,3$ N $\cdot$ m

$\square$

**Commentaire du correcteur.** L'application numérique est simple, mais l'ordre de grandeur
mérite un commentaire : 8,3 N $\cdot$ m pour fermer un moule de presse peut sembler faible; c'est le prix
de toutes les hypothèses cumulées (pesanteur qui ne travaille pas, rendements unitaires, frottements
négligés, masses des biellettes négligées, effort d'injection absent car le moule est déjà fermé pendant
l'injection). Un pré-dimensionnement réel majorerait cette valeur d'un facteur de sécurité de 1,5 à 2
— ce qui explique d'ailleurs que l'énoncé retienne ensuite $C_{m} = 9$ N $\cdot$ m. Vérifier l'unité de $k$ (m/rad)
évite l'erreur classique de division par $k^{2}$.

**Question 28**

**Stratégie.** Traduire le point de fonctionnement nominal $(N_{m},C_{m})$ en puissance, puis balayer
l'annexe 4 en cherchant simultanément $N_{n} \geq N_{m}$ et $M_{n} \geq C_{m}$.
**Rédaction.** Le point de fonctionnement nominal visé est $N_{m} = 1900$ tr/min et $C_{m} = 9$ N $\cdot$ m,
soit
$\omega_{m} = \frac{2\pi \times 1900}{60} = 199,0$ rad/s$, P_{n}^{besoin} = C_{m} \omega_{m} = 9 \times 199,0 = 1,79$ kW$.$

Trois critères doivent être satisfaits simultanément : $N_{n} \geq 1900$ tr/min, $M_{n} \geq 9$ N $\cdot$ m, $P_{n} \geq 1,79$ kW.

Famille $N_{n}$ (tr/min) Candidats $M_{n}$ (N $\cdot$ m) $P_{n}$ (kW) Verdict

6 pôles 940–974 — — — $N_{n} < 1900$ : exclu
4 pôles 1400–1474 — — — $N_{n} < 1900$ : exclu
2 pôles 2820–2950 LS 90 L 7,30 2,2 $M_{n} < 9$ : exclu
2 pôles 2860 **LS 100 L 10 3** convient

Seule la famille à 2 pôles atteint la vitesse demandée, et le premier moteur de cette famille dont
le moment nominal dépasse 9 N $\cdot$ m est le **LS 100 L**, 3 kW, $M_{n} = 10$ N $\cdot$ m, $N_{n} = 2860$ tr/min,
$I_{n} = 6,45$ A, $J = 2,2 \cdot 10^{-3}$ kg $\cdot m^{2}$.

Référence proposée : LS 100 L, 2 pôles, $P_{n} = 3$ kW$, M_{n} = 10$ N $\cdot$ m$, N_{n} = 2860$ tr/min

Ce choix satisfait également l'exigence « 1121 » ( $N_{n} \geq 1800$ tr/min). $\square$

**Commentaire du correcteur.** Un choix sur catalogue se justifie par des inégalités, pas par
une valeur approchée : on écrit les trois critères, on élimine les familles, on retient le premier modèle
conforme (surdimensionner davantage coûterait inutilement en masse, en inertie et en prix). Deux
remarques honnêtes s'imposent et sont valorisées. D'une part, l'inertie propre du moteur retenu
( $2,2 \cdot 10^{-3}$ kg $\cdot m^{2}$) est supérieure au $J_{m} = 1,5 \cdot 10^{-3}$ kg $\cdot m^{2}$ de l'énoncé : le calcul du couple devrait
en principe être repris avec cette valeur, ce qui porterait $C_{m}$ à environ 8,6 N $\cdot$ m — toujours inférieur
à $M_{n} = 10$ N $\cdot$ m, le choix reste valide. D'autre part, la vitesse nominale (2860 tr/min) dépasse
largement le besoin (1900 tr/min) : le moteur tournera donc en dessous de son point nominal, ce qui
est acceptable pour une machine alimentée par variateur mais réduit le couple utile disponible en
refroidissement auto-ventilé. Signaler ces deux limites vaut mieux que présenter un choix « parfait
».

## Partie 6 : vérification des coussinets

Coussinets : $d_{int} = 75$ mm, $D_{ext} = 85$ mm, $b = 80$ mm; pressions admissibles $p_{max} = 200$ N/m $m^{2}$
(charge statique) et $140$ N/m $m^{2}$ (rotation, oscillation); vitesse de glissement admissible $v_{max} =$
$200$ mm/s. Effort de fermeture $F = 1000$ kN.

**Question 29**

**Stratégie.** L'effort de fermeture est repris par les quatre bielles, supposé également réparti.
**Rédaction.** L'effort $F = 1000$ kN est supporté par les 4 bielles $4$ (liaisons $A$, $B$, $C$, $D$) et
supposé également réparti :
$F_{R} = \frac{F}{4} = \frac{1000 \cdot 10^{3}}{4}$

$F_{R} = \frac{F}{4} = 250$ kN $= 2,5 \cdot 10^{5}$ N

$\square$

**Commentaire du correcteur.** Question de mise en place, mais l'unité est un piège réel : $F$
est donné en kilonewtons et les pressions admissibles en N/m $m^{2}$, donc il faut passer en newtons dès
maintenant sous peine d'obtenir une pression 1000 fois trop faible à la question 30. L'hypothèse de
répartition égale est fournie par l'énoncé; en pratique elle suppose une symétrie parfaite du moule et
un montage sans jeu, ce qu'il est judicieux de mentionner car un défaut de parallélisme concentrerait
l'effort sur deux coussinets et doublerait la pression.

**Question 30**

**Stratégie.** La pression de matage dans un coussinet se calcule sur la surface projetée $d_{int} \times b$,
et non sur la surface développée du demi-cylindre.
**Rédaction.** Pour une bague de frottement, la pression conventionnelle rapporte l'effort radial à
la surface projetée du contact, c'est-à-dire au rectangle $d_{int} \times b$ (schéma ci-dessous) :

$Dext = 8F5R$ mm

surface projetée
$S = d_{int} \cdot b$

$b = 80$ mm

$d_{int} = 75$ mm

$p = \frac{F_{R}}{d_{int} \cdot b} = \frac{2,5 \cdot 10^{5}}{75 \times 80} = \frac{2,5 \cdot 10^{5}}{6000}$

$p = \frac{F_{R}}{d_{int} b} \simeq 41,7$ N/mm $= 41,7$ MPa
$2$

$\square$

**Commentaire du correcteur.** L'erreur structurante est le choix de la surface : ni $\pi d_{int}b$ (surface
développée du cylindre), ni $\pi d_{int}b/2$ (demi-cylindre chargé), mais bien $d_{int} b$. La convention de la
surface projetée est celle de tous les catalogues de coussinets, et c'est elle qui rend comparable la
pression calculée à la pression admissible tabulée — comparer une pression calculée « autrement » à
$p_{max}$ n'aurait aucun sens. Le schéma de la figure 12 le rappelle explicitement (la mention « surface
projetée » y figure). Second piège : utiliser $D_{ext} = 85$ mm, qui ne sert qu'au montage dans l'alésage
de la bielle.

**Question 31**

**Stratégie.** Comparer $p$ à la pression admissible correspondant au **bon** cas de charge.
**Rédaction.** L'énoncé précise que « la phase étudiée est statique puisque l'injection a lieu lorsque
le moule est immobile en position fermée » : c'est donc la valeur $p_{max} = 200$ N/m $m^{2}$ (charge statique)
qui s'applique.
$2 2$
$p = 41,7$ N/mm $\ll p_{max} = 200$ N/mm $.$

Le coefficient de sécurité vaut $200/41,7 \simeq 4,8$.

$2 2$
$p \simeq 41,7$ N/mm $< 200$ N/mm $\Rightarrow$ les coussinets conviennent (facteur $4,8)$

$\square$

**Commentaire du correcteur.** La question ne coûte rien mais elle piège les distraits : le tableau
donne **deux** pressions admissibles, 200 N/m $m^{2}$ en statique et 140 N/m $m^{2}$ en rotation/oscillation,
et il faut choisir la bonne en argumentant. Comme la marge est ici très large, la conclusion serait
la même avec 140 N/m $m^{2}$ — mais un correcteur attend le raisonnement, pas seulement le verdict.
Quantifier le coefficient de sécurité est un plus, tout comme remarquer qu'un tel facteur suggère que
le dimensionnement des coussinets est piloté par un autre critère (la vitesse de glissement, question
suivante, ou la durée de vie).

**Question 32**

**Stratégie.** La vitesse de glissement est la vitesse tangentielle au rayon de contact, soit $d_{int}/2$.
**Rédaction.** Le contact a lieu sur l'alésage du coussinet, de rayon $R = d_{int}/2$. Si $N_{4/5}$ est la
vitesse de rotation relative en tr/min, la vitesse angulaire vaut $\omega = 2\pi N_{4/5}/60$ et la vitesse de
glissement
$v_{gliss} = \omega R = \frac{2\pi N_{4/5}}{60} \cdot \frac{d_{int}}{2}$

$v_{gliss} = \frac{\pi d_{int} N_{4/5}}{60} (N_{4/5}$ en tr/min$, d_{int}$ en mm$, v_{gliss}$ en mm/s$)$

$\square$

**Commentaire du correcteur.** Deux fautes classiques et symétriques : prendre le diamètre
comme bras de levier ( $v = \pi d^{2}N/60$... erreur dimensionnelle) ou oublier le facteur 60 de la conversion
avtrui/ttemrsesimne ea $\rightarrow$ ndtm.tiIrsl/ssif.baulLetaeésfgtoardlmeomunlenenétempennréémcmiosmteer/cshlens:iquuunneitré $v$ éssu $=$ dltaa $\pi$ nt $d$ se $N$ lnesamqvu/eescllec $N$ somleapnafortérrm/àsul2ees0t0eslmta mvma/lêasmbceloe,nchdpouusiitesqàéuceurintlaee

conclusion inversée.

**Question 33**

**Stratégie.** Lire le maximum sur la figure 13, appliquer la formule, comparer à $v_{max}$.

**Rédaction.** Sur la figure 13, la vitesse de rotation $N_{4/5}$ croît pendant la phase d'accélération,
atteint un palier puis s'annule brutalement en fin de course; le maximum est atteint sur le palier,
entre $t \simeq 1,0$ s et $t \simeq 1,25$ s :
$N_{4/5}^{max} \simeq 9,8$ tr/min$.$

D'où
$v_{gliss}^{max} = \frac{\pi \times 75 \times 9,8}{60} = \frac{2309}{60}$

$v_{gliss}^{max} \simeq 38,5$ mm/s $< v_{max} = 200$ mm/s $\Rightarrow$ les coussinets conviennent

Le coefficient de sécurité vaut ici $200/38,5 \simeq 5,2$. $\square$

**Commentaire du correcteur.** Une lecture graphique doit être située : dire « $N_{4/5}^{max} \simeq$
$9,8$ tr/min sur le palier autour de $t = 1,1$ s » vaut mieux que donner un nombre nu, car cela prouve
qu'on a compris la forme de la courbe (montée en S liée au trapèze de vitesse du moule, chute
brutale à $t \simeq 1,32$ s, valeur qui recoupe exactement le $t_{f/o}$ de la question 6). Un relevé à 9,5 ou
10 tr/min est parfaitement acceptable : la conclusion est robuste. Le vrai piège serait de relever
la valeur en fin de courbe (zéro) ou de confondre l'axe des abscisses (temps) avec une position.
Comme en Q31, les deux critères sont largement satisfaits : les coussinets sont donc dimensionnés
par la durée de vie ou par le produit $p\cdot v$, critère non demandé ici mais qu'il est pertinent de citer
( $p \cdot v = 41,7 \times 38,5 \simeq 1,6 \cdot 10^{3}$ N/(mm $\cdot$ s), à comparer à la limite du matériau).
## Partie 7 : asservissement en température du fourreau

Données : $C_{th} = 158 \cdot 10^{3}$ J $\cdot K^{-1}$, $R_{th} = 17,56 \cdot 10^{-3}$ K $\cdot W^{-1}$, puissance maximale des colliers
chauffants 30 kW. Exigences visées : « 111 » (préchauffage en moins de 30 min), « 141 » (temps de
réponse inférieur à 8 s lors d'un ajout de matière), « 142 » (erreur statique inférieure à 0,1 %).

**Question 34**

**Stratégie.** Écrire la loi des nœuds sur le modèle électrique équivalent : la source de courant $P_{th}$
alimente en parallèle le condensateur $C_{th}$ et la résistance $R_{th}$.
**Rédaction.** Dans l'analogie retenue, la température $\theta$ joue le rôle du potentiel et la puissance
thermique celui du courant. Le modèle équivalent est le suivant :

nœud A

$P_{th}(t) C^{th} Rth \theta(t)$

air ambiant ( $\theta_{amb}$, référence)

La loi des nœuds en A s'écrit : le courant injecté par la source se partage entre le condensateur
et la résistance,
$P_{th}(t) = C_{th}\frac{d\theta(t)}{dt} + \frac{\theta(t)}{R_{th}} .$

$c_{h}\{_{aleu}\}_{r}\{_{stock}\}_{ée} f_{uite}$ à $t_{r}\{_{a}\}_{ve}\{_{r}\}_{s l'isolant}$

$P_{th}(t) = \frac{\theta(t)}{R_{th}} + C_{th}\frac{d\theta(t)}{dt}$

$\square$

**Commentaire du correcteur.** La question est un « montrer que » : il faut donc partir d'un
principe (loi des nœuds) et non de la formule à démontrer. La correspondance des analogues doit
qrêétusr'eiustnaaennnmcoeinssceoéneetn:es $\theta$ né $\leftrightarrow$ rpiear $u$ da,oll $P$ nè $n^{t}l^{h}$ eer $\leftrightarrow$—ait $i$ c,u'e $C$ ns $e^{t}t^{h}$ cs $\leftrightarrow$ oetmt $C$ emte(o $i$ pd $=$ oelso $C$ tgei $d$ em $u$ qp$/$ ué $d$ ir $t$ a)d,tou $R$ nrn $e^{th}$ se $\leftrightarrow$ eutnu $R$ ens(eo $i$ mé $=$ qmu $u$ ea$/$ td $R$ ioe)ns.dtLeoeutaxcloepnmudieesnnstasandtcieffeusé,rreaenltotrleas.

Interprétation physique à donner en une phrase : le terme capacitif est la chaleur accumulée par
l'ensemble fourreau/vis, le terme résistif la fuite vers l'air à travers l'isolant. Noter enfin que $\theta$ est
en fait un écart de température à l'ambiante, ce que l'énoncé confirme plus loin.

**Question 35**

**Stratégie.** Transformer terme à terme, la dérivation devenant une multiplication par $p$ sous
conditions de Heaviside (conditions initiales nulles), puis factoriser.
**Rédaction.** Sous les conditions de Heaviside, $\mathcal{L}[d\theta/dt] = p\theta(p)$, donc

$P_{th}(p) = \frac{\theta(p)}{R_{th}} + C_{th} p\theta(p) = \theta(p)\bigl(\frac{1}{R_{th}} + C_{th} p\bigr) = \theta(p) \frac{1 + R_{th}C_{th} p}{R_{th}}.$

D'où la fonction de transfert
$H(p) = \frac{\theta(p)}{P_{th}(p)} = \frac{R_{th}}{1 + R_{th}C_{th} p}$

$\square$

**Commentaire du correcteur.** « Conditions de Heaviside » signifie conditions initiales nulles :
sans cette hypothèse, la transformée de la dérivée serait $p\theta(p) - \theta(0^{-})$. Il faut le dire, l'énoncé le
suggère. La mise en forme canonique $K/(1 + \tau p)$ n'est pas cosmétique : c'est elle qui permet de
lire directement $K = R_{th} = 17,56 \cdot 10^{-3}$ K/W (gain statique) et $\tau = R_{th}C_{th}$ (constante de temps).
Laisser la réponse sous la forme $1/(1/R_{th} + C_{th}p)$ est mathématiquement juste mais interdit toute
exploitation immédiate. Enfin, on retiendra $\tau = R_{th}C_{th} = 17,56\cdot10^{-3}\times158\cdot10^{3} \simeq 2775$ s $\simeq 46$ min :
c'est une valeur énorme, et elle explique à elle seule tout le reste de la partie.

**Question 36**

**Stratégie.** Ordre = degré du dénominateur; classe = nombre d'intégrateurs, c'est-à-dire multiplicité de la racine $p = 0$ au dénominateur.
**Rédaction.** Le dénominateur $1 + R_{th}C_{th}p$ est de degré 1 : le système est du **premier ordre**. Il
ne comporte aucun terme $p^{\alpha}$ en facteur au dénominateur ( $H(0) = R_{th}$ est fini et non nul) : la **classe**
**est nulle**.

Ordre $1,$ classe $0 ;$ gain statique $K = R_{th},$ constante de temps $\tau = R_{th}C_{th} \simeq 2775$ s

$\square$

**Commentaire du correcteur.** Confondre ordre et classe est une erreur de vocabulaire fréquente
et lourdement sanctionnée, car elle a une conséquence immédiate : un système de classe 0 en boucle
ouverte présentera une erreur statique non nulle en boucle fermée avec un correcteur proportionnel
— c'est exactement ce qui sera exploité aux questions 40 à 42. Répondre « ordre 1, classe 0 » sans en
tirer cette conséquence est correct mais minimal; l'annoncer dès maintenant montre que la lecture
est comprise. Ajouter les deux paramètres caractéristiques ( $K$ et $\tau$) ne coûte rien et sécurise les
questions suivantes.

**Question 37**

**Stratégie.** Boucle à retour unitaire : $FTBF = \frac{FTBO}{1 + FTBO}$ avec $FTBO = K_{p}H(p)$, puis remettre

sous forme canonique.
**Rédaction.** Le schéma-blocs de la figure 16 est :

$+ P_{th}(p)$
$\theta_{c}(p) \frac{\epsilon(p)}{-} Kp H(p) \theta(p)$

La fonction de transfert en boucle ouverte vaut $FTBO(p) = K_{p}H(p) = \frac{K_{p}R_{th}}{1 + R_{th}C_{th}p}$, d'où, pour

un retour unitaire :

$\frac{K_{p}R_{th}}{1 + R_{th}C_{th}p}$
$FTBF_{1}(p) = \frac{K_{p}H(p)}{1 + K_{p}H(p)} = = \frac{K_{p}R_{th}}{1 + R_{th}C_{th}p + K_{p}R_{th}}.$
$1 + \frac{K_{p}R_{th}}{1 + R_{th}C_{th}p}$

Sous forme canonique, en divisant haut et bas par $(1 + K_{p}R_{th})$ :

$FTBF_{1}(p) = \frac{K_{BF}}{1 + \tau_{BF} p}$ avec $K_{BF} = \frac{K_{p}R_{th}}{1 + K_{p}R_{th}}, \tau_{BF} = \frac{R_{th}C_{th}}{1 + K_{p}R_{th}}$

La boucle fermée est donc encore du **premier ordre**, de **classe 0**, de gain statique $K_{BF} < 1$ et de
constante de temps $\tau_{BF} < \tau$ : le bouclage n'a pas changé l'ordre, il a divisé la constante de temps
et rapproché le gain de 1, tous deux par le même facteur $(1 + K_{p}R_{th})$. $\square$

**Commentaire du correcteur.** La formule $FTBF = FTBO/(1 + FTBO)$ n'est valable que
pour un retour unitaire, ce qui est bien le cas ici (la mesure est supposée parfaite) : le préciser
est attendu. L'erreur de méthode la plus fréquente consiste à s'arrêter à la forme non canonique
$K_{p}R_{th}/(1+R_{th}C_{th}p+K_{p}R_{th})$ : on ne peut alors ni lire le gain statique, ni la constante de temps, et
les questions 40 et 43 deviennent inaccessibles. L'énoncé demande explicitement « les caractéristiques
» : il faut donc nommer ordre, classe, gain statique et constante de temps, et commenter le double
effet du gain $K_{p}$ — c'est la clé de la question 41.

**Question 38**

**Stratégie.** Étudier le signe du pôle de la boucle fermée.
**Rédaction.** Le seul pôle de $FTBF_{1}$ est

$p_{1} = -\frac{1}{\tau_{BF}} = -\frac{1 + K_{p}R_{th}}{R_{th}C_{th}}.$

Comme $R_{th} > 0$, $C_{th} > 0$ et $K_{p} > 0$, on a $1 + K_{p}R_{th} > 0$ donc $p_{1} < 0$ : le pôle est réel, strictement
négatif, quelle que soit la valeur de $K_{p} > 0$.

Pôle réel négatif $\forall K_{p} > 0 :$ **aucun problème de stabilité**

$\square$

**Commentaire du correcteur.** La justification doit porter sur le pôle, pas sur une impression.
C'est une propriété structurelle des systèmes du premier ordre à retour unitaire et gain positif : ils
sont inconditionnellement stables, sans dépassement et sans oscillation, et l'on peut donc pousser

$K_{p}$ aussi haut qu'on veut du point de vue de la stabilité — ce qui justifiera la valeur $K_{p} = 60000$
retenue plus loin. Attention : cette conclusion tombe dès qu'un retard, un capteur du premier ordre
ou un actionneur du second ordre s'ajoute dans la boucle, ce qui est le cas de tout système réel. Le
mentionner évite de donner l'impression qu'on croit qu'un gain infini est physiquement acceptable;
d'ailleurs la question 45 montrera que la vraie limite n'est pas la stabilité mais la saturation.

**Question 39**

**Stratégie.** Simple relecture du schéma-blocs : la sortie est la consigne multipliée par la FTBF.
**Rédaction.** Par définition de la boucle fermée,

$\theta(p) = FTBF_{1}(p)\theta_{c}(p) = \frac{K_{p}H(p)}{1 + K_{p}H(p)} \theta_{c}(p) = \frac{K_{p}R_{th}}{1 + K_{p}R_{th} + R_{th}C_{th}p} \theta_{c}(p)$

$\square$

**Commentaire du correcteur.** Question de transition, mais elle doit être écrite : elle formalise
le lien entrée-sortie que la question 40 va exploiter par le théorème de la valeur finale. La rédiger «
en fonction des fonctions de transfert de la boucle » (comme demandé), c'est-à-dire en gardant $H(p)$
et $K_{p}$ apparents avant de substituer, montre qu'on distingue la structure de l'application numérique.
Attention à ne pas confondre $\theta$ (sortie) et $\epsilon = \theta_{c} - \theta$ (écart) : l'inversion des deux est l'erreur qui
ruine la question 44.

**Question 40**

de l **S** a **t** v **r** a **a** l **t** e **é** u **g** r **i** fi **e** n**.** aElerr;elu'errsrteautriqrueela=tivleimeistterdaepp $\epsilon($ o $t$ r$)$ té $=$ e $\theta à_{c}($ l' $t$ a$)$ m$-$ p $\theta$ l $($ i $t$ t$)$ udqeuadnedla $t \rightarrow$ con $\infty$ sig, noeb.tenue par le théorème

**Rédaction.** Avec $\theta_{c}(p) = \theta_{c}/p$ (échelon d'amplitude $\theta_{c}$) :

$\epsilon(p) = \theta_{c}(p) - \theta(p) = \bigl(1 - FTBF_{1}(p)\bigr)\theta_{c}(p) = \frac{1 + R_{th}C_{th}p}{1 + K_{p}R_{th} + R_{th}C_{th}p} \cdot \frac{\theta_{c}}{p}.$

Théorème de la valeur finale (applicable, le système bouclé étant stable) :

$\epsilon_{\infty} =_{p}li_{\rightarrow}m_{0}p\epsilon(p) = \frac{1}{1 + K_{p}R_{th}} \theta_{c},$ d'où $\epsilon_{r} = \frac{\epsilon_{\infty}}{\theta_{c}} = \frac{1}{1 + K_{p}R_{th}}.$

La condition $\epsilon_{r} < 0,1 \% = 10^{-3}$ s'écrit

$\frac{1}{1 + K_{p}R_{th}} < 10^{-3} \Leftarrow\Rightarrow 1 + K_{p}R_{th} > 10^{3} \Leftarrow\Rightarrow K_{p} > \frac{999}{R_{th}} = \frac{999}{17,56 \cdot 10^{-3}}.$

$\epsilon_{r} = \frac{1}{1 + K_{p}R_{th}}$ et $\epsilon_{r} < 0,1 \% \Leftarrow\Rightarrow K_{p} > 5,7 \cdot 10^{4}$

$\square$

**Commentaire du correcteur.** Trois points. (i) L'erreur relative est sans dimension : c'est elle
qu'on compare à 0,1 %, et non l'erreur absolue en kelvins (qui, elle, dépend de la consigne). (ii) Le
résultat $\epsilon_{r} = 1/(1 + K_{BO})$ avec $K_{BO} = K_{p}R_{th}$ gain statique de la boucle ouverte est le résultat de
cours pour un système de classe 0 soumis à un échelon : le retrouver par le théorème de la valeur
finale est la démarche attendue, mais citer le résultat de cours en contrôle est rassurant. (iii) $R_{th}$ est
petit ( $1,756 \cdot 10^{-2}$ K/W), d'où un $K_{p}$ minimal très grand : c'est parce que le gain du procédé, en
K/W, est minuscule — chaque kelvin coûte 57 W en régime permanent. Ne pas s'étonner de trouver
$K_{p} \sim 10^{4}$, mais s'interroger sur l'unité de $K_{p}$ (des W/K) est un excellent réflexe.

**Question 41**

**Stratégie.** Comparer les rôles de $K_{p}$ dans $\epsilon_{r}$ et dans $\tau_{BF}$.
**Rédaction.** On dispose de

$\epsilon_{r} = \frac{1}{1 + K_{p}R_{th}}$ et $\tau_{BF} = \frac{R_{th}C_{th}}{1 + K_{p}R_{th}}.$

Les deux grandeurs sont inversement proportionnelles au même facteur $(1+K_{p}R_{th})$ : augmenter $K_{p}$
diminue simultanément l'erreur statique et la constante de temps de la boucle fermée, donc améliore
à la fois la précision et la rapidité.

Il faut **augmenter** le gain $K_{p} : \epsilon_{r} \downarrow$ et $\tau_{BF} \downarrow$ simultanément

Limite de cette stratégie : la commande $P_{th}$ croît proportionnellement à $K_{p}$, et elle est physiquement
bornée à 30 kW — c'est la saturation, pas la stabilité, qui limitera $K_{p}$ (questions 45 et 46). $\square$

**Commentaire du correcteur.** La réponse « augmenter $K_{p}$ » est attendue, mais elle n'a de
valeur que si elle est justifiée par les deux expressions : c'est le cas particulier heureux d'un système
du premier ordre, où précision et rapidité ne s'opposent pas. Sur un système d'ordre supérieur,
augmenter le gain dégraderait la marge de phase et provoquerait des dépassements : le compromis
stabilité/précision est le cas général, et mentionner que ce sujet en est une exception montre qu'on ne
récite pas. La mention de la saturation comme vraie limite anticipe la fin de partie et sera valorisée.

**Question 42**

**Stratégie.** Annuler l'erreur statique demande d'augmenter la classe de la boucle ouverte : il faut
un intégrateur.
**Rédaction.** L'erreur statique en réponse à un échelon est nulle si et seulement si la boucle
ouverte est de classe $\geq 1$, c'est-à-dire si elle contient un intégrateur $1/p$. Un correcteur **intégral**
$C(p) = K_{i}/p$, ou plus sûrement **proportionnel-intégral**

$C(p) = K_{p} \bigl(1 + \frac{1}{T_{i} p}\bigr) = K_{p} \frac{1 + T_{i}p}{T_{i}p},$

porte la boucle ouverte en classe 1 : l'erreur statique devient nulle, et ce indépendamment de la valeur
d $p$ u $\rightarrow$ ga $0$ i.n proportionnel, puisque $\epsilon_{\infty} = lim_{p\rightarrow0} p\cdot\theta_{c}/(1+C(p)H(p)) = 0$ dès que $C(p)H(p) \rightarrow \infty$ quand

Un correcteur **intégral** (ou proportionnel-intégral, PI)
$\square$

**Commentaire du correcteur.** Répondre « PI » sans expliquer pourquoi l'intégrale annule
l'erreur ne vaut que la moitié des points : l'argument est que l'intégrateur augmente la classe de
la boucle ouverte, et physiquement, qu'il continue d'accumuler la commande tant qu'il subsiste un
écart. Deux compléments valorisés : le PI est préférable à l'intégrateur pur car il conserve une action
proportionnelle donc de la rapidité; et un intégrateur associé à un actionneur saturé exige une
protection anti-emballement (anti-windup), sans quoi l'intégrale se charge pendant les 25 minutes
de saturation trouvées en Q46 et provoque un dépassement massif. C'est directement lié à la suite
du sujet.

**Question 43**

**Stratégie.** Appliquer les expressions de la question 37 avec $K_{p} = 60000$, puis $t_{r5\%} = 3\tau_{BF}$ pour
un premier ordre.

**Rédaction.** Calcul du gain de boucle :

$K_{p}R_{th} = 60000 \times 17,56 \cdot 10^{-3} = 1053,6 \Rightarrow 1 + K_{p}R_{th} = 1054,6.$

Constante de temps en boucle ouverte : $\tau = R_{th}C_{th} = 17,56 \cdot 10^{-3} \times 158 \cdot 10^{3} = 2774,5$ s. D'où

$\tau_{BF} = \frac{\tau}{1 + K_{p}R_{th}} = \frac{2774,5}{1054,6} = 2,631$ s$.$

Pour un système du premier ordre, le temps de réponse à 5 % vaut $t_{r5\%} = 3\tau_{BF}$ :

$t_{r5\%} = 3 \times 2,631$

$\frac{\tau_{BF} \simeq 2,63 s et t_{r5\%} \simeq 7,9 s < 8 s \Rightarrow exigence « 141 » respectée}{assage l'exigence « 142 » : \epsilon = 1/1054,6 = 9,5\cdot10^{-4} = 0,095 \% < 0,1}$

On vérifie au p $r \%$ — conforme,
mais de justesse. $\square$

**Commentaire du correcteur.** Le résultat $t_{r5\%} = 3\tau$ est un résultat de cours à connaître par
cœur pour le premier ordre (il vient de $e^{-3} \simeq 0,05$); utiliser $t_{r5\%} = 3\tau_{BF}$ et non $3\tau$ est le point décisif
— avec $\tau$ on trouverait 8323 s et une conclusion inversée. La marge est ici extrêmement faible (7,9 s
pour un seuil de 8 s, soit 1 %) : le signaler est une marque de lucidité d'ingénieur, car la moindre
imprécision sur $R_{th}$ ou $C_{th}$ fait basculer la conclusion. Il est également pertinent de rappeler que ce
résultat, obtenu sur le modèle linéaire, sera contredit par la simulation de la question 48 à cause de
la saturation : conclure « exigence respectée » ici est correct, mais ce n'est vrai que pour de petites
variations de consigne, ce qui est bien le cas de l'exigence « 141 » (ajout de matière à température
ambiante, perturbation faible).

**Question 44**

**Stratégie.** $P_{th}$ est la sortie du correcteur, donc $P_{th} = K_{p}\epsilon$ avec $\epsilon = \theta_{c} -\theta$ ; il suffit de reprendre
l'expression de $\epsilon(p)$. $\bigl($
$FTB$ **R** $F$ **éd** $(p$ **a**$)$ **c** $\bigr)$ **t**, **io** so **n** i**.** t D'après le schéma-blocs, $P_{th}(p) = K_{p} \epsilon(p)$ et $\epsilon(p) = \theta_{c}(p) - \theta(p) = \theta_{c}(p) 1 -$
$1$
$P_{th}(p) = \frac{K_{p}}{1 + K_{p}H(p)} \theta_{c}(p).$

En explicitant $H(p)$ : $\bigl( \bigr)$
$P_{th}(p) = \frac{K_{p} 1 + R_{th}C_{th} p}{1 + K_{p}R_{th} + R_{th}C_{th} p} \theta_{c}(p)$

$\square$

fonc **C** ti **o** o **m** n **m** de **e** s **n** e **t** n **a** s **i** i **r** b **e** ilit **d** é **u** de **co** l **r** a **re** co **c** m **te** m **ur** a**.** ndCeet»te: feollnecteisotnddeegtariannsstfearttiqcuoens $K$ ign$/$ e $(1\rightarrow+ K$ com $R$ ma$)$ n $\simeq$ de $1$ e$/$ s $R$ t la $=$ «
$p p th th$
$57$ W/K en basse fréquence, mais de gain $K_{p} = 60000$ en haute fréquence, à cause du zéro en $-1/\tau$.
C'est précisément cet écart de quatre décades qui explique le résultat catastrophique de la question
45. Erreur classique : écrire $P_{th} = K_{p}\theta_{c}$ en oubliant le bouclage, ou confondre $\epsilon$ et $\theta$. Le contrôle de
cohérence est le degré : numérateur et dénominateur sont tous deux de degré 1, la fonction ne tend
donc pas vers 0 à l'infini — signe annonciateur d'une commande initiale très grande.

**Question 45**

**Stratégie.** Théorème de la valeur initiale : $P_{th}(0^{+}) = lim_{p\rightarrow\infty} pP_{th}(p)$.

**Rédaction.** Avec $\theta_{c}(p) = 220/p$ :

$pP_{th}(p) = \frac{K_{p}(1 + R_{th}C_{th}p)}{1 + K_{p}R_{th} + R_{th}C_{th}p} \times 220.$

Quand $p \rightarrow +\infty$, le rapport $(1 + \tau p)/(1 + K_{p}R_{th} + \tau p) \rightarrow 1$, donc

$P_{th}(0^{+}) = K_{p} \times 220 = 60000 \times 220$

$P_{th}(0^{+}) = 1,32 \cdot 10^{7}$ W $= 13,2$ MW

Cette valeur est $440$ fois supérieure à la puissance maximale des colliers chauffants (30 kW). $\square$

**Commentaire du correcteur.** Le réflexe attendu est le théorème de la valeur initiale (et non
finale) : « au démarrage » signifie $t = 0^{+}$. On peut aussi raisonner physiquement : à $t = 0^{+}$, la sortie
est encore nulle donc $\epsilon = \theta_{c} = 220$ K et $P_{th} = K_{p}\epsilon = 60000 \times 220$ — raisonnement plus court et
parfaitement valable, qu'il est judicieux de donner en contrôle. Le résultat, absurde physiquement
(13,2 MW pour chauffer un fourreau!), doit être commenté : il ne signifie pas que le calcul est faux,
mais que le modèle linéaire ignore la saturation de l'actionneur. Une copie qui donne 13,2 MW sans
sourciller manque le sens de la question, qui est précisément d'amener la question 46.

**Question 46**

**Stratégie.** Le correcteur demande plus que ce que l'actionneur peut fournir : la commande
sature à 30 kW, la montée devient limitée par la physique et non plus par l'asservissement.
**Rédaction.** Tant que la commande calculée dépasse 30 kW, les colliers délivrent $P_{th} = P_{max} =$
$30$ kW constants : le système fonctionne en **boucle ouverte saturée**, régi par

$30000 = \frac{\theta}{R_{th}} + C_{th}\dot{\theta} =\Rightarrow \theta(t) = R_{th}P_{max} \Bigl(1 - e^{-t/\tau}\Bigr) = 526,8\Bigl(1 - e^{-t/2775}\Bigr)$ řC$.$

La pente initiale vaut $\dot{\theta}(0) = P_{max}/C_{th} = 30000/158000 = 0,19$ K/s : il faut donc au minimum
$220/0,19 \simeq 1160$ s pour atteindre 220 řC, et en tenant compte des pertes, la relation ci-dessus donne
$\theta = 209$ řC (95 % de 220) pour

$t_{r5\%} = -\tau ln\bigl(1 - \frac{209}{526,8}\bigr) = 2775 \times 0,505 \simeq 1,4 \cdot 10^{3}$ s$.$

Le temps de réponse est très fortement **augmenté** : $t_{r5\%} \simeq 1,4 \cdot 10^{3}$ s $\simeq 23$ min$,$ au lieu de $7,9$ s

$\square$

**Commentaire du correcteur.** La réponse minimale (« le temps de réponse va augmenter »)
vaut peu; ce qui est attendu, c'est le mécanisme : la saturation rend le système non linéaire, la boucle
n'agit plus, et la dynamique est imposée par le rapport $P_{max}/C_{th}$. Le chiffrer — même approximativement, par la seule pente initiale $P_{max}/C_{th}$ — transforme la réponse. On notera l'enseignement
de conception : avec $C_{th} = 158$ kJ/K, aucun réglage de correcteur ne pourra jamais préchauffer le
fourreau en quelques secondes; seule une augmentation de la puissance installée le permettrait. Le
correcteur ne crée pas de puissance.

**Question 47**

**Stratégie.** Le bloc « Saturation » borne la commande $P_{th}$ : la borne haute est la puissance
maximale des colliers, la borne basse la puissance minimale physiquement délivrable.
**Rédaction.** Le bloc de saturation est placé en sortie du correcteur, sur le signal $P_{th}(p)$, exprimé
en watts. D'après la fenêtre de paramétrage de la figure 17, $v_{1}$ est la limite haute (« Upper limit »)
et $v_{2}$ la limite basse (« Lower limit ») :
— limite haute : la puissance maximale des colliers chauffants, $v_{1} = 30000$ W;
— limite basse : les colliers ne peuvent que chauffer, jamais refroidir — ils ne peuvent pas absorber
de puissance, donc $v_{2} = 0$ W.

$v_{1} = 30000$ W $(= 30$ kW$)$ et $v_{2} = 0$ W
$\square$

**Commentaire du correcteur.** Le piège est de poser $v_{2} = -30000$ W par symétrie réflexe :
un collier chauffant est un actionneur unidirectionnel. Le système ne peut refroidir qu'en coupant
le chauffage et en laissant les pertes agir à travers l'isolant, avec la constante de temps $\tau = 2775$ s
— c'est d'ailleurs la raison pour laquelle un dépassement de température serait très pénalisant sur
cette machine, et donc un argument de plus contre un correcteur trop agressif. Il faut aussi vérifier
l'unité du signal saturé : c'est bien une puissance en watts, pas une température ni une tension de
commande.

**Question 48**

**Stratégie.** Relever $t_{r5\%}$ sur la figure 18, le comparer aux 7,9 s de la question 43, expliquer par
la saturation, puis confronter à l'exigence « 111 » (30 min).
**Rédaction.** Sur la figure 18, la température part de 0 řC, croît de façon quasi linéaire (pente
$\simeq 0,15$ řC/s) et atteint la consigne de 220 řC vers $t \simeq 1500$ s, puis reste constante. Le seuil des $95 \%$
de 220 řC, soit $209$ řC, est franchi vers

$t_{r5\%}^{simulé} \simeq 1,4 \cdot 10^{3}$ s $\simeq 23$ min$.$

$220$
$200$

) $150$
řC(
$\theta 100 r_{éponse} s_{imulée} (_{commande} s_{aturée}$ à $3_{0} k_{W)}$
seuil $95\%$ : 209 řC

$50 t_{r5\%} \simeq 1_{400}$ s

$0$
$0 500 1,000 1,500 2,000 2,500 3,000$
temps (s)

Comparaison. La valeur calculée à la question 43 était $t_{r5\%} = 7,9$ s, soit un rapport de l'ordre de
180.
Explication de l'écart. Le calcul de la question 43 repose sur le modèle **linéaire** de la boucle,
qui suppose que l'actionneur peut fournir la puissance demandée par le correcteur — or celle-ci
vaut 13,2 MW à l'instant initial (question 45), pour 30 kW disponibles. La commande est donc
saturée pendant la quasi-totalité de la montée : la boucle est ouverte, l'écart n'a plus d'effet, et la
dynamique est imposée par $P_{max}/C_{th} = 0,19$ K/s. Le système ne redevient linéaire qu'au voisinage
de la consigne, lorsque $K_{p}\epsilon < 30$ kW, c'est-à-dire pour $\epsilon < 0,5$ K. C'est aussi ce qui explique l'allure
quasi rectiligne de la montée, très éloignée de l'exponentielle du premier ordre.
Conclusion sur l'exigence « 111 ». L'exigence impose un préchauffage de l'unité de chauffe en
moins de 30 minutes, soit 1800 s.

$t_{r5\%} \simeq 1,4 \cdot 10^{3}$ s $\simeq 23$ min $< 30$ min $\Rightarrow$ exigence « 111 » respectée

$\square$

**Commentaire du correcteur.** C'est la question de synthèse de la partie et elle vaut cher : elle
demande quatre choses (relever, comparer, expliquer, conclure) et une copie qui n'en fait que trois
est amputée. Le point qui distingue une très bonne copie est l'explication : il ne suffit pas de dire « à

cause de la saturation », il faut dire que la saturation rend le système non linéaire, ouvre la boucle,
et remplace la dynamique $\tau_{BF} = 2,6$ s par la dynamique naturelle limitée par la puissance installée.
Second point subtil : les exigences « 141 » (8 s) et « 111 » (30 min) ne sont pas contradictoires,
elles portent sur des sollicitations différentes — « 141 » concerne un petit ajout de matière, donc
un écart faible pour lequel la commande ne sature pas et le modèle linéaire s'applique; « 111 »
concerne la mise en service depuis l'ambiante, donc un grand échelon fortement saturé. Expliciter
cette distinction est le meilleur signe de compréhension du sujet dans toute la partie 7.
## Partie 8 : alimentation de la machine d'entraînement de la vis du
## fourreau

ondCulheauîrnteriépthuadsiééep:lerinéseeaoundaelt $\rightarrow$ ernmataicfh $u$ i $n_{1}($ e $t)$ as $\rightarrow$ yncphornotned.e diodes ( $u_{2}$) $\rightarrow$ filtre ( $u_{3} \simeq E = 200$ V) $\rightarrow$

**Question 49**

**Stratégie.** Associer chaque forme d'onde à sa position dans la chaîne, en raisonnant sur le signe,
la période et le taux d'ondulation.
**Rédaction.** Les trois oscillogrammes du document réponse DR1 se distinguent sans ambiguïté :

Forme d'onde observée Tension Justification

sinusoïde alternative $\pm325$ V, $u_{1}(t)$ tension du réseau, avant redressepériode $20$ ms ment : elle est la seule à changer d $\surd$ e igne; sa valeur efficace vaut
$\frac{s}{2}$
$325/ \simeq 230$ V, sa fréquence $50$ Hz

arirocdhees $1$ p $0$ omsistives $0 \rightarrow 325$ V, pé- $u_{2}(t)$ smoerntite ddouubpleonatltderendaniocdee,sd:onrcedsriegsnsea-l

toujours positif et fréquence doublée
( $100$ Hz)

quasi-continu $\simeq 205$ V, faible $u_{3}(t)$ sortie du filtre : la capacité lisse les
ondulation à $100$ Hz arches, il ne subsiste qu'une ondulation résiduelle autour de la valeur
moyenne

$400$

) $200$
V(
noi $0$
s
net
$-200$

$-400$
$0 1 2 3 4$
$t$ (s) $\cdot10^{-2}$

$u1(t)$ : réseau $u2(t)$ : après pont de diodes $u3(t)$ : après filtre

sinusoïde $\rightarrow u_{1} ;$ double alternance redressée $\rightarrow u_{2} ;$ quasi-continu ondulé $\rightarrow u_{3}$

$\square$

**Commentaire du correcteur.** L'identification doit être justifiée, pas devinée : les trois arguments discriminants sont le signe (seule $u_{1}$ est alternative), la période (10 ms pour $u_{2}$ contre 20 ms
pour $u_{1}$ : le redressement double alternance double la fréquence) et le taux d'ondulation (quasi nul
pour $u_{3}$). Erreur fréquente : confondre redressement simple et double alternance — un pont de diodes
à quatre éléments ( $D_{1}$ à $D_{4}$ sur la figure 20) redresse les deux alternances, la sortie ne comporte
donc jamais de plage nulle. Vérification de cohérence à mentionner : la valeur moyenne théorique des
arches vaut $2\hat{U}/\pi = 2 \times 325/\pi \simeq 207$ V, ce qui recoupe précisément les $\simeq 205$ V lus sur la troisième
courbe et justifie le $E = 200$ V utilisé ensuite.

**Question 50**

**Stratégie.** Classer le convertisseur par la nature des grandeurs d'entrée et de sortie.
**Rédaction.** L'entrée est une tension alternative (réseau monophasé), la sortie une tension continue : il s'agit d'un convertisseur alternatif/continu, c'est-à-dire un redresseur. Comme il n'utilise
que des diodes (composants non commandables), il s'agit plus précisément d'un redresseur non
commandé (à diodes), en pont, double alternance.

Convertisseur alternatif $\rightarrow$ continu : redresseur (pont de diodes, non commandé)

$\square$

**Commentaire du correcteur.** Réponse courte, mais la nomenclature des quatre familles (redresseur AC/DC, onduleur DC/AC, hacheur DC/DC, gradateur ou cycloconvertisseur AC/AC) est
un attendu strict. Préciser « non commandé » distingue le pont de diodes du pont mixte ou toutthyristors, et justifie l'absence de réglage de la tension de sortie — ce qui est cohérent avec l'exigence
« 13 » : la variation de vitesse de la vis n'étant pas nécessaire, un redresseur à diodes suivi d'un onduleur pleine onde suffit, sans variateur. Faire ce lien avec l'exigence est exactement ce que l'objectif
de la partie demande.

**Question 51**

**Stratégie.** Regarder ce que devient la source $E$ si les deux interrupteurs d'un même bras
conduisent en même temps.
**Rédaction.** Sur un bras d'onduleur, $T_{x}$ relie le point milieu $x$ au potentiel haut ( $+E$) et $T_{x}^{\prime}$ le
relie au potentiel bas ( $0$). Si $T_{x}$ et $T_{x}^{\prime}$ étaient fermés simultanément, ils relieraient directement les deux
bornes de la source de tension continue $E$ : celle-ci serait **court-circuitée**. Une source de tension
parfaite en court-circuit impose un courant théoriquement infini (en pratique limité seulement par
les résistances parasites), ce qui détruit immédiatement les composants de puissance.
Formellement, la commande est complémentaire : $T_{x}^{\prime} = T_{x}$. C'est d'ailleurs la convention adoptée
par le document réponse DR2 (« quand $T_{x}$ est indiqué, $T_{x}$ est fermé et $T_{x}^{\prime}$ est ouvert, et vice versa
»).

Fermer $T_{x}$ et $T_{x}^{\prime}$ ensemble court-circuiterait la source $E \Rightarrow$ commandes complémentaires

$\square$

**Commentaire du correcteur.** La justification attendue est électrotechnique, pas logique : c'est
la règle « on ne court-circuite jamais une source de tension, on n'ouvre jamais une source de courant
». Un complément valorisé : sur un onduleur réel, on n'applique pas des commandes strictement
complémentaires mais on insère un temps mort de quelques microsecondes entre l'ouverture de l'un
et la fermeture de l'autre, car les composants ne commutent pas instantanément. Mentionner ce
temps mort montre une culture technologique réelle. À l'inverse, répondre « parce que sinon ça ne
marcherait pas » ne vaut rien.

**Question 52**

**Stratégie.** Pour chaque intervalle de $60^{\circ}$, déterminer le potentiel de chacun des trois points ( $E$
si $T_{x}$ fermé, $0$ si $T_{x}^{\prime}$ fermé), puis en déduire les tensions composées par différence.
**Rédaction.** La loi de commande pleine onde (conduction $180^{\circ}$) donnée par DR2 est : $T_{1}$ fermé
sur $[0,\pi]$; $T_{2}$ fermé sur $[2\pi/3,5\pi/3]$; $T_{3}$ fermé sur $[4\pi/3,2\pi] \cup [0,\pi/3]$. Notons $V_{x}$ le potentiel du
point $x$ ( $V_{x} = E$ si $T_{x}$ fermé, $V_{x} = 0$ si $T_{x}^{\prime}$ fermé). Alors $u_{12} = V_{1} -V_{2}$, $u_{23} = V_{2} -V_{3}$, $u_{31} = V_{3} -V_{1}$.

$\frac{\pi}{3} \frac{\pi}{3} \frac{2\pi}{3} \frac{2\pi}{3} \frac{4\pi}{3} \frac{4\pi}{3} \frac{5\pi}{3} \frac{5\pi}{3}$
$\frac{\omega t [0, ] [ , ] [ ,\pi] [\pi, ] [ , ] [ ,2\pi]}{interrupteurs T T^{\prime}T T T^{\prime}T^{\prime} T T T^{\prime} T^{\prime}T T^{\prime} T^{\prime}T T T^{\prime}T^{\prime}T}$

$1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3$
$V_{1} E E E 0 0 0$
$V_{2} 0 0 E E E 0$
$\frac{V_{3} E 0 0 0 E E}{\mathbf{u}_{12} E E 0 -E -E 0}$

$\mathbf{u}_{23} -E 0 E E 0 -E$
$\mathbf{u}_{31} 0 -E -E 0 E E$

$u_{12}$
$E$

$\omega t$

$-E$
$u_{23}$
$E$

$\omega t$

$-E$
$u_{31}$
$E$

$\omega t$

$-E$
$0 \frac{\pi}{3} \frac{2\pi}{3} \pi \frac{4\pi}{3} \frac{5\pi}{3} 2\pi$

$u_{12},u_{23},u_{31}$ sont des créneaux à trois niveaux $\{+E,0,-E\},$ décalés de $120^{\circ}$
$\square$

**Commentaire du correcteur.** La méthode « potentiels d'abord, tensions composées ensuite
» est la seule qui évite les erreurs; tenter d'écrire directement $u_{12}$ conduit presque toujours à une
faute de signe. Trois contrôles gratuits à effectuer et à écrire : (i) $u_{12} + u_{23} + u_{31} = 0$ dans chaque
colonne; (ii) chaque tension composée est nulle pendant $2 \times 60^{\circ}$ par période et vaut $\pm E$ pendant
$2 \times 120^{\circ}$ ; (iii) les trois tensions se déduisent l'une de l'autre par décalage de $120^{\circ}$. Enfin, l'énoncé
fournit gracieusement la première colonne du DR2 ( $E$, $-E$, $0$) : elle sert de test de validation de la
méthode, et un candidat qui ne la retrouve pas doit s'arrêter et corriger.

**Question 53**

**Stratégie.** Combiner les définitions $u_{12} = v_{1}-v_{2}$, $u_{31} = v_{3}-v_{1}$ avec la relation $v_{1}+v_{2}+v_{3} = 0$.

**Rédaction.** Par définition des tensions composées à partir des tensions simples :

$u_{12} = v_{1} - v_{2}, u_{23} = v_{2} - v_{3}, u_{31} = v_{3} - v_{1}.$

Soustrayons la troisième de la première :

$u_{12} - u_{31} = (v_{1} - v_{2}) - (v_{3} - v_{1}) = 2v_{1} - v_{2} - v_{3}.$

Or la machine étant équilibrée, $v_{1} + v_{2} + v_{3} = 0$, c'est-à-dire $v_{2} + v_{3} = -v_{1}$. En reportant :

$u_{12} - u_{31} = 2v_{1} - (-v_{1}) = 3v_{1} =\Rightarrow v_{1} = \frac{1}{3}\bigl(u_{12} - u_{31}\bigr).$

Les deux autres relations s'obtiennent par permutation circulaire des indices $1 \rightarrow 2 \rightarrow 3 \rightarrow 1$ :

$v_{1} = \frac{1}{3}(u_{12} - u_{31}), v_{2} = \frac{1}{3}(u_{23} - u_{12}), v_{3} = \frac{1}{3}(u_{31} - u_{23})$

$\square$

**Commentaire du correcteur.** Un « montrer que » se démontre : partir des trois définitions,
faire la combinaison, invoquer explicitement l'hypothèse d'équilibre. Faire suivre par « par permutation circulaire » est légitime et économise du temps, à condition de le dire. Le point de vigilance est
l'orientation des tensions composées : le document donne $u_{31} = v_{3} -v_{1}$ et non $v_{1} -v_{3}$ ; inverser cette
cdoensvternotiisonexcphraesnsgieonlse osibgtneenudees $vv_{1}$ auett rbuiienne $\frac{1}{3}$ le $\bigl(($ t $u$ racé$-$ d $u$ e la$) +$ qu $($ e $u$ stio$-$ n 5 $u$ 4. $)$ C $+$ on $($ t $u$ rôle$-$ im $u$ mé$)\bigr)$ dia $=$ t $0$:,lacoshoémremnet
$12 31 23 12 31 23$
avec l'hypothèse.

**Question 54**

**Stratégie.** Appliquer les formules de la question 53 colonne par colonne au tableau de la question
52, puis tracer les trois créneaux à six niveaux.
**Rédaction.** Intervalle par intervalle :

$\frac{\pi}{3} \frac{\pi}{3} \frac{2\pi}{3} \frac{2\pi}{3} \frac{4\pi}{3} \frac{4\pi}{3} \frac{5\pi}{3} \frac{5\pi}{3}$
$\frac{\omega t [0, ] [ , ] [ ,\pi] [\pi, ] [ , ] [ ,2\pi]}{v_{1} = u_{12} - u_{31} E/3 2E/3 E/3 -E/3 -2E/3 -E/3}$
$vv_{3}^{2} == \frac{1}{3 1}_{\frac{1}{3}}^{3}\left((uu_{31}^{23} -- uu_{23}^{12}\right)) -E2E/3/3 --EE//33 -E2E/3/3 -2EE//33 EE//33 -2EE//33$

$\frac{2E}{3} v_{1}$

$\frac{E}{3}$
$\omega t$
$-\frac{E}{3}$
$-\frac{2E}{3}$
$\frac{2E}{3} v_{2}$

$\frac{E}{3}$
$\omega t$
$-\frac{E}{3}$
$-\frac{2E}{3}$
$\frac{2E}{3} v_{3}$

$\frac{E}{3}$
$\omega t$
$-\frac{E}{3}$
$-\frac{2E}{3}$

$0 \frac{\pi}{3} \frac{2\pi}{3} \pi \frac{4\pi}{3} \frac{5\pi}{3} 2\pi$

Avec $E = 200$ V : $E/3 \simeq 66,7$ V et $2E/3 \simeq 133,3$ V.

$v_{1},v_{2},v_{3}$ prennent les valeurs $\pm E/3$ et $\pm 2E/3 :$
« marches d'escalier » caractéristiques de l'onduleur pleine onde

$\square$

**Commentaire du correcteur.** C'est la question la plus longue de la partie et celle où les erreurs
se propagent le plus : une faute dans le tableau de la question 52 rend les trois tracés faux. D'où
l'importance des contrôles : (i) la somme $v_{1} + v_{2} + v_{3}$ doit être nulle dans chaque colonne (vérifier :
$E/3 - 2E/3 + E/3 = 0$, etc.); (ii) chaque tension simple prend quatre valeurs seulement, $\pm E/3$
et $\pm2E/3$, jamais $0$ ni $\pm E$ ; (iii) les trois courbes sont identiques à $120^{\circ}$ près, soit deux intervalles
de décalage; (iv) l'énoncé fournit la première colonne du DR3 ( $E/3$, $-2E/3$, $E/3$), qui doit être
retrouvée. La forme obtenue est le fameux « escalier à six marches », approximation grossière d'une
sinusoïde : c'est acceptable ici parce que la vitesse de la vis n'a pas besoin d'être réglée (exigence
« 13 »), alors qu'une commande MLI serait nécessaire pour un fonctionnement à vitesse variable.
Faire ce commentaire final relie la partie à son objectif annoncé.
## Partie 9 : protocole de communication du robot de déchargement

**Question 55**

**Stratégie.** Définir le full-duplex par opposition au simplex et au half-duplex.
**Rédaction.** Un protocole **full-duplex** permet de transmettre des données simultanément dans
les deux sens, grâce à deux canaux de transmission physiquement distincts. Sur le RS232, ce sont les
broches 3 (TxD, émission) et 2 (RxD, réception), la broche 5 (GND) servant de référence commune :
chaque équipement peut émettre sur son TxD pendant qu'il reçoit sur son RxD.
On distingue :
— simplex : un seul sens, toujours le même;
— half-duplex : les deux sens, mais alternativement (un seul canal partagé);
— full-duplex : les deux sens en même temps (deux canaux).

Full-duplex = émission et réception simultanées sur deux canaux distincts (TxD et RxD)
$\square$

**Commentaire du correcteur.** La réponse attendue tient en une phrase, mais le mot décisif
est « simultanément » : dire « dans les deux sens » ne suffit pas, c'est aussi le cas du half-duplex.
Citer les broches 2, 3 et 5 de l'annexe 5 ancre la réponse dans le document fourni, ce qui est toujours
valorisé. Intérêt pratique à mentionner : la centrale de gestion peut envoyer une consigne au module
de puissance pendant qu'elle reçoit la position du capteur, sans temps de retournement de ligne —
c'est ce qui rend possible une boucle de position rapide, et c'est le sens de l'exigence « 151 ».

**Question 56**

**Stratégie.** « Asynchrone » = pas d'horloge transmise; en déduire le rôle du bit de start et la
nécessité d'un accord préalable sur la vitesse.
**Rédaction.** Asynchrone signifie qu' **aucun signal d'horloge n'est transmis** entre l'émetteur
et le récepteur : la liaison ne comporte que des fils de données et une masse. Chaque équipement
cadence ses bits avec sa propre horloge locale.
Intérêt du bit de start. La ligne au repos est à l'état haut. Le bit de start, imposé à 0, crée un
**front descendant** qui signale au récepteur le début d'une trame : celui-ci resynchronise alors son

horloge locale sur ce front et échantillonne les bits suivants au milieu de chaque intervalle de durée
$T_{bit}$. Sans lui, le récepteur ne saurait pas où commence l'octet.
Réglage préalable. La resynchronisation n'ayant lieu qu'une fois par trame, les deux horloges
doivent avoir la même cadence : il faut donc régler la **même vitesse de transmission** (débit en
bauds) sur la centrale de gestion et sur chaque module d'axe, ainsi que le même **format de trame**
(nombre de bits de données, type de parité, nombre de bits de stop).

Pas d'horloge transmise $\Rightarrow$ le bit de start resynchronise chaque trame
$\Rightarrow$ même débit et même format des deux côtés

$\square$

**Commentaire du correcteur.** La question compte trois sous-questions enchaînées (« expliquer
», « en déduire », « en conséquence ») : il faut donc trois paragraphes, et une copie qui ne répond
qu'à la première perd les deux tiers. Le point souvent oublié est le dernier : le réglage porte sur
le débit et sur le format complet. Précision technique qui distingue une bonne copie : la dérive
tolérable entre les deux horloges est de l'ordre de $\pm2$ % environ, car sur 12 bits une dérive de plus
d'un demi-bit décale l'échantillonnage au-delà de la fenêtre — c'est cette contrainte qui limite la
longueur des trames en asynchrone.

**Question 57**

**Stratégie.** Définir la parité, donner son utilité (détection) et sa limitation (erreurs paires, absence
de correction).
**Rédaction.** Principe. L'émetteur compte le nombre de bits à 1 dans les 8 bits de données et
ajoute un neuvième bit, dit de parité, de façon à rendre le nombre total de bits à 1 pair (parité paire,
cas des trames de la figure 23) ou impair (parité impaire). Le récepteur refait le même comptage
sur les 9 bits reçus; si la parité constatée ne correspond pas à celle attendue, la trame est déclarée
erronée.
Utilité. Détecter une altération d'un bit due à une perturbation électromagnétique — situation
courante dans l'armoire d'une presse, environnement pollué par les commutations de l'onduleur.
Limitations. (i) Elle ne détecte que les erreurs portant sur un nombre **impair** de bits : deux
bits inversés dans le même octet laissent la parité inchangée et l'erreur passe inaperçue. (ii) Elle
ne permet que de détecter, jamais de corriger : elle n'indique pas quel bit est faux; il faut alors
redemander la trame.

Parité : détection d'un nombre impair d'erreurs, sans localisation ni correction

$\square$

**Commentaire du correcteur.** Les trois volets (principe, utilité, limitation) sont explicitement
demandés : les traiter séparément. La limitation la plus souvent citée est « elle ne corrige pas »;
celle qui distingue une bonne copie est « elle ne voit pas un nombre pair d'erreurs ». Pour aller plus
loin sans se tromper, on peut citer les codes plus robustes utilisés en milieu industriel (CRC sur
Modbus, code de Hamming pour la correction) — mais seulement en une phrase, la question ne les
demande pas. Attention enfin à ne pas confondre le bit de parité avec les bits de stop, qui n'ont
aucune fonction de contrôle d'erreur.

**Question 58**

**Stratégie.** Comparer la taille de la donnée (16 bits) à la capacité utile d'une trame RS232 (8
bits de données).

**Rédaction.** Une trame RS232 telle que décrite en annexe 5 transporte **8 bits de données** utiles
(encadrés par 1 bit de start, 1 bit de parité et 2 bits de stop, soit 12 bits au total). La position est
codée sur 16 bits, donc
$n_{trames} = \frac{16}{8} = 2.$

$2$ trames (un octet de poids faible, un octet de poids fort)
$\square$

**Commentaire du correcteur.** La réponse est immédiate mais la justification doit distinguer
les 12 bits transmis des 8 bits utiles : un candidat qui divise 16 par 12 se trompe de nature de
grandeur. Il est bon de préciser dès maintenant la convention d'ordre (octet de poids faible en
premier, cohérente avec l'envoi des bits de poids faible en premier annoncé par l'énoncé), car cette
convention est indispensable en question 61 pour reconstituer le mot de 16 bits.

**Question 59**

**Stratégie.** La résolution (quantum) est la course totale divisée par le nombre de valeurs codables.
**Rédaction.** La course maximale d'un axe est $C = 1500$ mm et la position est codée sur $n = 16$
bits, soit $2^{16} = 65536$ valeurs distinctes. Le quantum de quantification vaut donc

$q = \frac{C}{2^{n}} = \frac{1500}{65536} = 0,022888$ mm$.$

C'est la plus petite variation de déplacement détectable par le capteur. L'exigence « 152 » impose
une précision d'au moins $0,05$ mm :

$q \simeq 0,023$ mm $< 0,05$ mm $\Rightarrow$ exigence « 152 » respectée (marge d'un facteur 2)

$\square$

**Commentaire du correcteur.** Deux conventions coexistent, $C/2^{n}$ et $C/(2^{n}-1)$; elles donnent
ici $0,022888$ et $0,022889$ mm, la différence est indétectable et les deux sont acceptées à condition d'être
annoncées. Le vrai piège est ailleurs : confondre résolution (le quantum, seule grandeur calculable
ici) et précision (qui inclurait aussi la linéarité du capteur, les jeux de la transmission, la répétabilité
du robot). La résolution est une borne inférieure optimiste de l'erreur : la signaler prouve un vrai
recul, car sur un robot cartésien réel, la souplesse des axes dégrade largement les 23 ţm théoriques.
Enfin, ne pas oublier de conclure explicitement sur l'exigence citée par son identifiant.

**Question 60**

**Stratégie.** Utiliser les curseurs de l'oscilloscope, positionnés sur la figure 23 de part et d'autre
du bit de start.
**Rédaction.** Sur les deux oscillogrammes de la figure 23, les curseurs $X_{1}$ et $X_{2}$ encadrent exactement le premier créneau bas (le bit de start) et le bandeau CURSEUR affiche

$\Delta = 52,00 \mu$ s $(f = 19,23$ kHz$).$

La durée d'un bit vaut donc $T_{bit} = 52 \mu$ s, et le débit binaire

$D = \frac{1}{T_{bit}} = \frac{1}{52 \cdot 10^{-6}} = 19231$ bit/s$.$

$T_{bit} = 52 \mu$ s $\Rightarrow D \simeq 19,2$ kbit/s (débit normalisé 19200 bauds)
$\square$

**Commentaire du correcteur.** Exploiter les curseurs plutôt que de compter les carreaux est le
bon réflexe : la base de temps est de 100 ţs/div, et un bit occupe à peine plus d'un demi-carreau,
ce qui rend le comptage manuel imprécis. Le résultat doit ensuite être reconnu : 19 231 bit/s n'est
pas une valeur quelconque, c'est le débit normalisé 19 200 bauds des liaisons série, et l'écart de
0,16 % est la précision de mesure. Identifier la valeur normalisée est ce qui distingue le technicien
du calculateur. Attention enfin à la distinction baud/bit par seconde : elles coïncident ici parce que
la modulation est binaire à deux états, ce qu'il est élégant de préciser.

**Question 61**

**Stratégie.** Découper chaque oscillogramme en intervalles de $T_{bit} = 52 \mu$ s à partir du front
descendant du start, relever l'état de chaque intervalle, puis reconstituer l'octet en tenant compte
de l'envoi LSB en premier.
**Rédaction.** Format d'une trame : 1 bit de start (à 0), 8 bits de données (LSB en premier), 1
bit de parité, 2 bits de stop (à 1), soit 12 bits.
Trame 1. À partir du front descendant, on relève : un intervalle bas (start), un intervalle haut,
cinq intervalles bas, un intervalle haut, deux intervalles bas, puis retour au niveau haut (stop et
repos). D'où :

rang start $b_{0} b_{1} b_{2} b_{3} b_{4} b_{5} b_{6} b_{7}$ parité stop

niveau 0 1 0 0 0 0 0 1 0 0 1 1

En réordonnant du poids fort au poids faible ( $b_{7} ...b_{0}$) : $01000001_{2} = 41_{16} = 65_{10}$. Contrôle de
parité : deux bits à 1 dans la donnée, nombre pair, bit de parité à 0 : cohérent avec une parité paire.
Trame 2. On relève : un intervalle bas (start), deux hauts, trois bas, deux hauts, deux bas, puis
retour au haut.

rang start $b_{0} b_{1} b_{2} b_{3} b_{4} b_{5} b_{6} b_{7}$ parité stop

niveau 0 1 1 0 0 0 1 1 0 0 1 1

En réordonnant : $01100011_{2} = 63_{16} = 99_{10}$. Contrôle de parité : quatre bits à 1, nombre pair, bit
de parité à 0 : cohérent.
Reconstitution du mot de 16 bits. La convention « poids faible d'abord » s'applique aussi aux
octets : la trame 1 porte l'octet de poids faible, la trame 2 celui de poids fort.

Position $= 01100011 01000001 = 6341_{16}$
$t_{ram}\{_{e 2,}\}_{p}\{_{oids}\}_{fort} t_{ram}\{_{e 1,} \}_{p}\{_{oids} \}_{faible}$

$3 2\frac{N = 0110001101000001_{2} = 6341_{16} = 25409_{10}}{+ 4 \times 16 + 1 = 24576 + 768 + 64 + 1 = 25409.}$
En effet $6 \times 16 + 3 \times 16 \square$

**Commentaire du correcteur.** C'est la question la plus technique de la partie et elle se joue
sur la rigueur du découpage. Trois règles à respecter : (i) mesurer les largeurs de créneau en multiples
entiers de $T_{bit}$ (ici $52 \mu$ s $\simeq 0,52$ division) — un créneau de deux divisions vaut donc quatre bits,
pas deux; (ii) ne pas oublier que le niveau haut de repos qui suit la trame se confond avec les bits
de stop, ce qui donne l'impression que la trame est plus courte qu'elle ne l'est; (iii) inverser l'ordre
des bits avant d'écrire le nombre, puisqu'ils arrivent LSB en tête — c'est l'erreur la plus fréquente,
et elle donnerait $10000010_{2} = 130$ au lieu de $65$. Le contrôle de parité est offert par l'énoncé : s'il
ne tombe pas juste, c'est que le décodage est faux, il faut recommencer. On notera au passage que
$65$ et $99$ sont les codes ASCII de « A » et « c », ce qui est ici une coïncidence sans signification.
Enfin, la convention d'ordre des octets (petit-boutiste ici) doit être annoncée : c'est une hypothèse,
et l'ordre inverse donnerait $4163_{16} = 16739$, soit une position de 383 mm au lieu de 582 mm.

**Question 62**

**Stratégie.** Multiplier la valeur numérique décodée par le quantum de la question 59.
**Rédaction.** La position linéaire s'obtient en multipliant le mot de 16 bits par le quantum
$q = 1500/65536$ mm :

$x = N \times q = 25409 \times \frac{1500}{65536} = 25409 \times 0,022888$

$x \simeq 581,6$ mm

Cette valeur est bien comprise dans la course de $0$ à $1500$ mm, et dans la plage autorisée
$[375; 750]$ mm de l'axe $\vec{x}_{0}$ : aucune alarme ne doit être déclenchée. $\square$

**Commentaire du correcteur.** L'énoncé renvoie aux « questions 58 et 60 »; il s'agit manifestement des questions 59 (le quantum) et 61 (la valeur décodée) — le signaler poliment sur la copie,
conformément à la consigne générale du sujet sur les erreurs d'énoncé, est exactement ce qu'un
candidat doit faire. Le calcul est immédiat, mais deux vérifications de vraisemblance s'imposent et
valent des points : $x$ doit appartenir à $[0; 1500]$ mm, et ici $x$ appartient à la plage autorisée de l'axe,
ce qui prépare la question 64 et confirme a posteriori l'ordre des octets retenu en question 61.

**Question 63**

**Stratégie.** Compter le nombre total de bits transmis pour deux trames complètes, sans temps
mort entre elles, et multiplier par $T_{bit}$.
**Rédaction.** Une trame complète comporte

$1 ($ start$) + 8 ($ données$) + 1 ($ parité$) + 2 ($ stop$) = 12$ bits$.$

Une information de position occupe 2 trames (question 58), et l'énoncé autorise l'enchaînement
immédiat de la seconde dès la fin des deux bits de stop de la première : il n'y a donc aucun temps
mort.
$t_{min} = 2 \times 12 \times T = 24 \times 52 \cdot 10^{-6}$
$\frac{bit}{t_{min} = 1248 \mu s \simeq 1,25 ms}$

Cela correspond à une fréquence de rafraîchissement maximale de la position de $1/1,25$ ms $\simeq 800$ Hz.
$\square$

**Commentaire du correcteur.** Le décompte des bits de service est le cœur de la question : sur
24 bits transmis, seuls 16 sont utiles, soit un rendement de $67 \%$ — chiffre qu'il est très pertinent de
calculer et de commenter, car il illustre le coût de l'asynchronisme. Deux erreurs classiques : compter
10 ou 11 bits par trame (en oubliant la parité ou l'un des deux bits de stop), et oublier de multiplier
par 2 pour les deux octets. Convertir le résultat en fréquence de rafraîchissement (800 Hz) rattache
le calcul à sa conséquence système : c'est largement suffisant devant la dynamique mécanique d'un
robot cartésien, dont la bande passante n'excède pas quelques dizaines de hertz.

**Question 64**

**Stratégie.** Convertir les deux bornes en millimètres en valeurs numériques 16 bits avec le quantum de la question 59, puis écrire un test de sortie de plage.
**Rédaction.** Conversion des seuils, avec $q = 1500/65536$ mm :

Limite\_inf $= \frac{375}{1500} \times 65536 = 0,25 \times 65536 = 16384 (= 4000_{16}),$

Limite\_sup $= \frac{750}{1500} \times 65536 = 0,5 \times 65536 = 32768 (= 8000_{16}).$

L'alarme doit se déclencher dès que la position sort de la plage $[$ Limite\_inf$;$ Limite\_sup$]$. Comme
il s'agit d'une surveillance permanente qui doit maintenir l'alarme tant que le défaut persiste, le
mot-clé pertinent est `TANT QUE` :

`--- DEBUT ALGORITHME ---`
```
Limite_inf_x0 = 16384 # 375 mm -> 0x4000
Limite_sup_x0 = 32768 # 750 mm -> 0x8000
```
`Valeur = lire_capteur_x0`
```
TANT QUE (Valeur < Limite_inf_x0) OU (Valeur > Limite_sup_x0)
```
`Allumer_alarme`
`Valeur = lire_capteur_x0`

`--- FIN ALGORITHME ---`

La même logique s'écrit en Python de la façon suivante, en surveillance continue :
```
LIMITE_INF_X0 = 16384 # 375 mm codes sur 16 bits
LIMITE_SUP_X0 = 32768 # 750 mm codes sur 16 bits
COURSE_MM = 1500.0
PLEINE_ECHELLE = 65536
```
`def position_mm(valeur_brute):`
```
"""Convertit la valeur 16 bits du capteur en millimetres."""
return valeur_brute * COURSE_MM / PLEINE_ECHELLE
```
`def surveiller_axe_x0():`
```
"""Declenche l'alarme tant que l'axe est hors de la plage autorisee."""
valeur = lire_capteur_x0()
while valeur < LIMITE_INF_X0 or valeur > LIMITE_SUP_X0:
allumer_alarme()
valeur = lire_capteur_x0()
return position_mm(valeur)
```
```
# Verification sur la trame decodee a la question 61 :
# valeur = 0x6341 = 25409 -> 581.6 mm, comprise entre 375 et 750 mm
# 16384 <= 25409 <= 32768 -> pas d'alarme
```
Limite\_inf $= 16384,$ Limite\_sup $= 32768,$ test : `TANT QUE` Valeur < inf **OU** Valeur > sup
$\square$

**Commentaire du correcteur.** Quatre pièges se cumulent dans cette dernière question. (i)
Les seuils doivent être exprimés en valeurs numériques 16 bits, pas en millimètres : l'énoncé le dit
explicitement, et le fait que $375$ mm et $750$ mm tombent sur $16384$ et $32768$, soit le quart et la
moitié de la pleine échelle, est un contrôle immédiat qu'il faut savoir voir. (ii) Le connecteur logique
est un **OU** et non un ET : la condition d'alarme est la sortie de plage, et un ET serait toujours
faux. (iii) Le sens des inégalités : l'alarme se déclenche en dehors, donc $<$ inf ou $>$ sup; écrire le
test de la plage autorisée et oublier de le nier est l'erreur la plus fréquente. (iv) Le choix `SI`/ `TANT`
`QUE` demandé par l'énoncé : `TANT QUE` est défendable pour une surveillance permanente qui doit
maintenir l'alarme, `SI` l'est aussi si l'algorithme est lui-même appelé cycliquement par la centrale

de gestion — dans les deux cas, il faut justifier son choix en une phrase, c'est ce que la question
attend en écrivant « utiliser le mot-clé utile ». Une remarque système, enfin : cette alarme purement
logicielle ne remplace pas des fins de course matérielles, seules capables d'arrêter l'axe si le capteur
ou la centrale tombe en panne — et c'est bien ce que sous-entend l'exigence « 1511 ».

**Bilan des exigences vérifiées.** Le sujet est construit comme une campagne de validation; il est
judicieux de le rappeler en fin de copie, en une demi-page, pour montrer qu'on a compris la logique
d'ensemble :

Exigence Énoncé Question Verdict
« 112 » cadence $\geq 6000$ pièces/h Q1, Q8 $t_{cycl} = 5,03$ s $< 6$ s : OK
« 1211 » ouverture du moule $\geq 400$ mm Q18 $\Delta x = 435$ mm : OK
« 1121 » moteur $\geq 1800$ tr/min Q16, Q28 besoin 1500 tr/min, LS 100 L : OK
« 142 » erreur statique $< 0,1 \%$ Q40, Q43 $0,095 \%$ : OK (de justesse)
« 141 » temps de réponse $< 8$ s Q43 $7,9$ s (modèle linéaire) : OK
« 111 » préchauffage $< 30$ min Q48 $\simeq 23$ min (avec saturation) : OK
« 13 » pas de variation de vitesse Q50, Q54 redresseur + onduleur pleine onde : OK
« 152 » précision $\leq 0,05$ mm Q59 quantum $0,023$ mm : OK

Deux réserves méritent d'être formulées honnêtement : la marge sur l'exigence « 142 » est de $5 \%$
seulement, et celle sur l'exigence « 141 » de $1 \%$ — l'une comme l'autre reposent sur des valeurs
de $R_{th}$ et $C_{th}$ connues à mieux que le pour cent, hypothèse optimiste pour une capacité thermique
estimée. Un industriel augmenterait $K_{p}$ ou passerait à un correcteur PI (question 42) pour se donner
de l'air.
