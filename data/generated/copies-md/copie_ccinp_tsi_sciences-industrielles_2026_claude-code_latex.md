# CCINP 2026 — Sciences industrielles de l'ingénieur — Filière TSI

Unité de traitement plasma robotisée

Copie IA — La Belle Copie

Session 2026

**Avertissement.** Le rapport du jury de la session 2026 ne paraîtra qu'à l'automne. Ce document n'a
donc été confronté à aucun rapport : c'est une copie IA, rédigée à partir de l'énoncé et du programme
officiel de sciences industrielles de l'ingénieur de la filière TSI (arrêté 2021). Les blocs « Commentaire
du correcteur » ne rapportent aucune statistique et ne citent aucun jury : ils signalent les pièges
intrinsèques de la question et les exigences du programme.
## Note de lecture

Le système. Une unité de traitement plasma d'ISYTECH dépose une couche mince de carbone
fluoré sur des bouteilles PET. Les bouteilles arrivent quatre par quatre sur un convoyeur, sont
saisies par un préhenseur à quatre ventouses coniques inversées, déposées dans quatre réacteurs, puis
évacuées. L'entraxe de préhension doit passer du diamètre des bouteilles en entrée ( $83$ à $106$ mm,
bouteilles jointives contre une butée) à l'entraxe fixe des réacteurs ( $230$ mm) : c'est le rôle du
**pantographe**, un empilement de parallélogrammes déformables commandé par un vérin électrique. Le
portique initial est remplacé par un robot 6 axes FANUC M20 portant le préhenseur.
Structure du sujet. Sept parties strictement indépendantes, $58$ questions.
— Partie I (Q1–Q4, géométrie) : la relation $D = 5E$ du pantographe, quatre questions courtes
qui ne demandent qu'un raisonnement de proportionnalité et un schéma. C'est l'entrée la plus
rentable du sujet.
— Partie II (Q5–Q10, traitement du signal et Python) : moyenne glissante, recherche de minima,
intégration d'une vitesse. Trois fonctions Python à écrire; seules les constructions élémentaires
(listes, boucles, tests) sont nécessaires.
— Partie III (Q11–Q24, électricité) : la plus longue partie. Trois blocs indépendants : adaptation
d'impédance (Q11–Q14, calcul complexe pur), onduleur et filtre (Q15–Q21, analyse harmonique
et diagramme de Bode), bilan de puissance (Q22–Q24, trois applications numériques enchaînées).
— Partie IV (Q25–Q29, cinématique) : dérivation vectorielle d'un bras à deux pivots. Q25 à Q27
s'enchaînent, Q28–Q29 concluent sur une exigence.
— Partie V (Q30–Q33, dynamique) : torseur dynamique d'un ensemble en translation, transport
de moment, comparaison à une documentation constructeur.
— Partie VI (Q34–Q43, asservissement) : chaîne de mesure, modèle de la MCC, FTBO, marges,
lecture de réponses temporelles. Q34–Q37 sont indépendantes du reste.
— Partie VII (Q44–Q58, énergétique) : quinze questions courtes qui construisent pas à pas une
inertie équivalente, puis le théorème de l'énergie cinétique et le choix d'un moteur sur catalogue.
Conseil d'ordre. Les parties étant indépendantes, on traite d'abord I, puis VII (questions
courtes et très guidées), puis IV et V, puis VI, puis II, et enfin III qui est la plus longue. On ne «
grappille » pas : chaque partie se conclut par une validation d'exigence (annexe 2) qui ne vaut que
si les questions amont ont été traitées.
Fil conducteur des résultats. $D = 5E$ donne $\lambda = 5E-400$ (mm), d'où toute la partie I et, en
partie VII, $V_{b_{i}} = i\dot{\lambda}/5$. Deux exigences ne sont **pas** satisfaites et le sujet le construit délibérément :

l'accélération du robot ( $14,4 m \cdot s^{-2}$ contre $10$ admissibles, Q29) et la capacité du moteur d'axe
linéaire (Q58).
## Partie I — Détermination de la relation entre le déplacement du
## vérin et l'entraxe

$\frac{D = 5E}{E}$

$\lambda$

Extrémité mobile

Extrémité fixe
Châssis

Butée
$b_{1} b_{2} b_{3} b_{4}$
$\vec{X}_{0}$

**Figure 1** – Modélisation du pantographe (figures 11 et 29 de l'énoncé). Les cinq losanges identiques
imposent $D = 5E$ ; les quatre ventouses sont accrochées aux nœuds $1$ à $4$ de l'axe, donc aux abscisses
$E, 2E, 3E, 4E$ à partir de l'extrémité fixe.

**Question 1**

**Stratégie.** Le pantographe est un empilement de parallélogrammes déformables identiques : l'annexe 1 montre que la distance $D$ entre extrémités se partage exactement en cinq entraxes $E$. La
relation $D = 5E$ est donc une identité géométrique, valable dans toute configuration. Il ne reste qu'à
la caler sur le point de fonctionnement donné ( $\lambda = 0 \Rightarrow D = 400$ mm et $E = 80$ mm), ce qui fournit
une relation affine entre $\lambda$ et $E$.

**Rédaction.** L'annexe 1 et la figure 11 montrent cinq losanges identiques alignés entre l'extrémité fixe et l'extrémité mobile, chaque losange avançant l'axe d'un entraxe $E$. Donc, dans toute
configuration,
$D = 5E.$
Ce résultat est cohérent avec le point de référence donné par l'énoncé : pour $\lambda = 0$ on a $D = 400$ mm
et $E = 80$ mm, et $5 \times 80 = 400$.

L'extrémité fixe est immobile par rapport au châssis et le vérin déplace l'extrémité mobile de $\lambda$ :
la distance $D$ vaut donc $D = 400 + \lambda$ (en mm), d'où

$\lambda = 5E - 400$ ( $\lambda$ et $E$ en mm)$.$

Applications numériques :

$\lambda_{bmin} = 5 \times 83 - 400 = 415 - 400 = ,$
$\frac{15 mm}{130 m}$

$\lambda_{bmax} = 5 \times 106 - 400 = 530 - 400 = ,$
$\frac{m}{750 mm}$

$\lambda_{r\acute eac} = 5 \times 230 - 400 = 1150 - 400 = .$

Les trois entraxes à réaliser en fonctionnement sont $83$, $106$ et $230$ mm; les positions extrêmes du
vérin sont donc $\lambda_{bmin} = 15$ mm et $\lambda = 750$ mm. La course minimale est l'amplitude à balayer :
$\frac{r\acute eac}{c_{min} = \lambda_{r\acute eac} - \lambda_{bmin} = 750 - 15 = 735 mm.}$

**Remarque.** La figure 12 repère la course à partir de la position d'entraxe minimal ( $80$ mm, soit
$\lambda = 0$) : si le constructeur retient cette butée basse comme origine mécanique, la course installée
vaut $750$ mm. La course minimale exigée par le fonctionnement reste $735$ mm.

$\square$

**Commentaire du correcteur.** Toute la partie I repose sur $D = 5E$ : cette relation ne se devine
pas, elle se lit sur l'annexe 1 (cinq cotes $E$ sous la cote $D$) et elle se vérifie sur le point de fonctionnement fourni. L'erreur classique consiste à écrire $D = 4E$ (on compte les quatre bouteilles au lieu
des cinq losanges); on obtient alors $\lambda_{r\acute eac} = 520$ mm et toute la partie s'effondre. Seconde erreur :
oublier que $\lambda$ est un déplacement et non la distance $D$, ce qui conduit à annoncer $\lambda_{bmin} = 415$ mm.
Enfin, la course demandée est une amplitude ( $\lambda_{max} - \lambda_{min}$) et non la valeur maximale de $\lambda$.

**Question 2**

**Stratégie.** La relation $\lambda = 5E - 400$ étant affine, l'accroissement se transmet directement : $\Delta\lambda =$
$5\Delta E$.

**Rédaction.** En dérivant la relation affine, ou en soustrayant les deux valeurs obtenues en Q1 :

$\Delta\lambda = \lambda_{bmax} - \lambda_{bmin} = 130 - 15 = 115 mm$ soit $\Delta\lambda = 5\Delta E = 5 \times (106 - 83) = 5 \times 23.$

$\Delta\lambda = 115 mm.$
$\square$

**Commentaire du correcteur.** Question de contrôle : elle vaut surtout par la cohérence avec
Q1. Donner le résultat sous la forme $\Delta\lambda = 5\Delta E$ avant l'application numérique évite l'erreur de
recalculer chaque $\lambda$ avec un $D$ de référence différent.

**Question 3**

**Stratégie.** La question porte sur le déplacement de la première ventouse dû à l'adaptation d'entraxe, c'est-à-dire dans le repère du préhenseur (l'extrémité fixe du pantographe est solidaire du
châssis, donc du robot). La ventouse $1$ est accrochée au premier nœud de l'axe, à l'abscisse $E$ de
l'extrémité fixe (figure 29) : son déplacement vaut donc $\Delta E$. On construit le schéma vu de dessus
qui superpose les deux configurations, butée et robot dans la même position, comme sur la figure 13.

**Rédaction.** On oriente l'axe du pantographe par $\vec{X}_{0}$, dirigé de la butée vers l'extrémité mobile,
et on prend l'extrémité fixe du pantographe pour origine; elle est immobile dans le repère du robot.
La ventouse $i$ est portée par le $i$-ième nœud de l'axe du pantographe, d'abscisse $iE$ (figure 29). En
particulier
$x_{ventouse 1} = E.$

Le passage de $E = 83$ mm à $E = 106$ mm déplace donc la première ventouse, par rapport au
préhenseur, de
$\delta_{ventouse 1} = \Delta E = 106 - 83 = 23 mm \bigl(= \Delta\lambda/5\bigr),$

dans le sens de l'extension du pantographe, c'est-à-dire en s'éloignant de la butée.

**ventouse 1**

**Butée** $\varnothing83$ **:** $E = 83$ **mm**

$\vec{X}_{0}$

$\Delta E = 23$ **mm : déplacement**
**de la ventouse 1**

**Butée** $\varnothing106$ **:** $E = 106$ **mm**

$\Delta_{x} = 11,5$ **mm**

**Figure 2** – Vue de dessus, robot et butée dans la même position sur les deux configurations (schéma
hors échelle). La ligne pointillée sur la rangée $\varnothing106$ marque la position qu'occuperait la ventouse 1
si le robot n'avait pas bougé : elle a reculé de $\Delta E = 23$ mm par rapport au préhenseur, alors que
le centre de la première bouteille ne se déplace que de $\Delta E/2 = 11,5$ mm : il reste $\Delta_{x} = 11,5$ mm
d'écart à corriger sur la trajectoire (question 4).

$\square$

**Commentaire du correcteur.** Le schéma demandé n'est pas décoratif : c'est lui qui permet de
distinguer deux longueurs que le sujet sépare volontairement, le déplacement de la première ventouse
(figure 13, vue de dessous) et le décalage $\Delta_{x}$ à affecter à la trajectoire du robot (figure 13, vue de
dessus). Ici on répond à la première : $23$ mm. Deux précautions : préciser le repère dans lequel on
mesure ce déplacement (celui du préhenseur, l'extrémité fixe étant liée au châssis) et le sens (vers
l'extrémité mobile). Un schéma sans butée ni cotation ne prouve rien.

**Question 4**

**Stratégie.** La condition « la première ventouse au-dessus de la première bouteille » s'écrit comme
une égalité d'abscisses dans le repère fixe lié à la butée. Deux termes évoluent simultanément : la
ventouse recule de $\Delta E$ par rapport au robot (Q3), mais le centre de la première bouteille avance
aussi, car les bouteilles sont jointives et en appui sur la butée : leur centre est à un rayon de la butée.
C'est la compensation de ces deux effets qui donne $\Delta_{x}$.

**Rédaction.** On repère les abscisses sur $\vec{X}_{0}$, origine sur la butée.

Position de la première bouteille. Les bouteilles sont cylindriques, jointives (énoncé de la partie II :
« il n'y a pas d'espace entre les bouteilles ») et la première est en appui sur la butée. Le centre de
la première bouteille est donc à un rayon de la butée :

$x_{bouteille 1} = \frac{d}{2},$

où $d$ est le diamètre. Comme les bouteilles sont jointives, l'entraxe de prise vaut exactement $E = d$,
d'où $x_{bouteille 1} = E/2$.
Position de la première ventouse. Si $x_{R}$ désigne l'abscisse de l'extrémité fixe du pantographe
(point lié au robot, image de la trajectoire), la première ventouse est en $x_{R} + E$ d'après la question
3.

Condition de prise. $x_{R} + E = E/2$, soit $x_{R} = -E/2$. En passant aux variations,

$\Delta x_{R} = -\frac{\Delta E}{2} = -\frac{1}{2} \cdot \frac{\Delta\lambda}{5} = -\frac{\Delta\lambda}{10}.$

Le décalage à affecter à la trajectoire, en valeur, est donc

$\Delta_{x} = \frac{\Delta\lambda}{10}$

et il s'effectue vers la butée (dans le sens $-\vec{X}_{0}$) lorsque le vérin sort, c'est-à-dire lorsque le diamètre
des bouteilles augmente.
Application numérique pour le passage de $83$ à $106$ mm :

$\Delta_{x} = \frac{115}{10} = 11,5 mm \bigl(= \Delta E - \frac{\Delta E}{2} = 23 - 11,5\bigr).$

$\square$

**Commentaire du correcteur.** C'est la question discriminante de la partie. Le piège est d'écrire
$\Delta_{x} = \Delta\lambda/5 = 23$ mm, c'est-à-dire de compenser le seul déplacement de la ventouse en oubliant que
le centre de la première bouteille se déplace lui aussi, de $\Delta d/2$, puisque les bouteilles sont plaquées
contre une butée fixe. L'énoncé insiste d'ailleurs : « Position identique de l'ensemble robot-châssis
et de la butée sur les 2 vues », et il distingue explicitement sur la figure 13 le « déplacement de la
première ventouse » (Q3) du « décalage $\Delta_{x}$ à affecter à la trajectoire du robot » (Q4) — deux cotes
différentes, donc deux valeurs différentes. Il faut aussi préciser le sens du décalage : une trajectoire
corrigée du bon module mais dans le mauvais sens double l'erreur ( $23$ mm au lieu de $0$).
## Partie II — Détermination de l'entraxe

**Question 5**

**Stratégie.** La figure 16 montre que le terme filtré de rang $n$ est la moyenne des échantillons
$n-2,...,n+2$ : la fenêtre est centrée sur $n$. Une fenêtre centrée n'existe que si le nombre d'échantillons
est impair.

**Rédaction.** Sur la figure 16, le $n^{ième}$ terme de `mesure_filtree` est la moyenne des cinq échantillons
$y[n - 2],y[n - 1],y[n],y[n + 1],y[n + 2]$ : la fenêtre est symétrique autour de l'indice $n$ et compte
$2q + 1$ points avec $q = 2$. Pour qu'une telle fenêtre existe, il faut donc

$nb$ \_ $ech$ impair

(et $nb$ \_ $ech \geq 3$, sans quoi le filtre recopie l'entrée).

Justification. Si $nb$ \_ $ech$ était pair, la moyenne serait centrée sur un demi-indice : la sortie serait
décalée d'un demi-échantillon par rapport à l'entrée, ce qui introduit un retard et fausse la datation
des minima — or c'est précisément la position temporelle des minima qui sert ensuite à mesurer
l'entraxe (Q7 et Q9).
Contrainte supplémentaire. $nb$ \_ $ech$ doit rester petit devant le nombre d'échantillons séparant
deux bouteilles : la moyenne glissante est un filtre passe-bas, une fenêtre trop large écrête les minimums et peut les faire disparaître, ce qui contredirait l'hypothèse « un seul minimum par passage
de bouteille ». $\square$

**Commentaire du correcteur.** Le programme cite explicitement la « moyenne glissante » parmi
les traitements de données de mesures expérimentales : la réponse attendue est « impair », mais elle
doit être justifiée par la symétrie de la fenêtre, sans quoi elle ressemble à une récitation. Signaler
en outre le compromis bruit/résolution (fenêtre large = bruit réduit mais minima écrasés) montre
qu'on a compris la fonction du filtre.

**Question 6**

**Stratégie.** On parcourt les indices; on recopie l'entrée tant que la fenêtre centrée déborde du
tableau, sinon on calcule la moyenne des $nb$ \_ $ech$ termes centrés sur $i$. Aucune bibliothèque n'est
nécessaire.

**Rédaction.**
```
def moyenne_glissante(mesure, nb_ech):
"""Filtre a moyenne glissante centree. nb_ech est impair (cf. Q5).
Les premiers et derniers termes, pour lesquels la fenetre deborde,
sont recopies tels quels."""
n = len(mesure)
demi = nb_ech // 2 # nb_ech = 2*demi + 1
mesure_filtree = []
for i in range(n):
if i < demi or i > n - 1 - demi:
mesure_filtree.append(mesure[i]) # recopie de l'entree
else:
somme = 0
for k in range(i - demi, i + demi + 1):
somme = somme + mesure[k]
mesure_filtree.append(somme / nb_ech)
return mesure_filtree
```
Vérification. La fonction a été exécutée sur un signal de test de $400$ échantillons ( $T_{e} = 4$ ms)
reproduisant quatre passages de bouteilles bruités; avec $nb$ \_ $ech = 21$ elle renvoie bien une liste
de même longueur, dont les $10$ premiers et $10$ derniers termes sont identiques à l'entrée, et dont
les minima sont datés à $0,096$ s, $0,452$ s, $0,800$ s, $1,148$ s et $1,500$ s, soit un pas régulier de $0,35$ s
conforme au signal construit. $\square$

**Commentaire du correcteur.** Trois fautes coûteuses ici. (1) Renvoyer une liste plus courte que
l'entrée : l'énoncé impose la recopie des termes de bord, précisément pour que `mesure_filtree`
reste synchronisée avec `temps` — sans quoi la datation des minima en Q9 est décalée. (2) Écrire
`range(i-demi, i+demi)`, qui n'additionne que $nb$ \_ $ech-1$ termes. (3) Modifier `mesure` en place, ce
qui détruit la mesure brute demandée à l'affichage (figure 15). On notera que la recopie des bords
laisse subsister le bruit aux extrémités : c'est une source de faux minima dont il faut être conscient
pour Q7.

**Question 7**

**Stratégie.** Un minimum local est un échantillon strictement inférieur à ses deux voisins. On ne
peut tester ni le premier ni le dernier échantillon, faute de voisin.

**Rédaction.**
```
def trouver_minimum(mesure_filtree):
"""Renvoie la liste des indices (echantillons) des minimums locaux."""
echantillons_min = []
for i in range(1, len(mesure_filtree) - 1):
if (mesure_filtree[i] < mesure_filtree[i-1]
and mesure_filtree[i] <= mesure_filtree[i+1]):
echantillons_min.append(i)
return echantillons_min
```
L'inégalité stricte à gauche et large à droite garantit qu'un palier horizontal au fond du creux
ne produit qu'un seul indice retenu (le premier point du palier), conformément à l'hypothèse de
l'énoncé : « un seul minimum est présent par passage de bouteille sur la mesure filtrée ».
Vérification. Sur le signal de test de la question précédente, la fonction renvoie les cinq indices
attendus (plus quelques minima parasites dans les zones de bord recopiées non filtrées, cf. commentaire). $\square$

**Commentaire du correcteur.** La question demande « les échantillons correspondant aux minimums », c'est-à-dire des indices, pas des valeurs : renvoyer mesure_filtree[i] rend la question 9
impossible, car on perd la datation. Deuxième piège : boucler sur `range(len(...))` provoque une erreur d'indice sur mesure_filtree[i+1] au dernier tour. Enfin, sur les zones de bord recopiées telles
quelles (Q6), le bruit subsiste et crée de faux minima : en pratique on restreindrait la recherche à
l'intervalle réellement filtré, ce qu'il est légitime de signaler.

**Question 8**

**Stratégie.** Il s'agit de remonter la chaîne de transmission depuis la tension image de la vitesse moteur jusqu'à la vitesse linéaire de la courroie : génératrice tachymétrique (V $\rightarrow$ tr $\cdot$ mi $n^{-1}$), conversion
en rad $\cdot s^{-1}$, réducteur $k$, puis poulie de rayon $R_{p}$.

**Rédaction.** La génératrice tachymétrique délivre $u = K_{gt} N_{moteur}$ avec $K_{gt}$ en $V \cdot min \cdot tr^{-1}$ et
$N_{moteur}$ en $tr \cdot min^{-1}$, d'où

$N_{moteur} = \frac{u}{K_{gt}} (tr \cdot min^{-1}), \omega_{moteur} = \frac{2\pi}{60} \frac{u}{K_{gt}} (rad \cdot s^{-1}).$

Le réducteur donne $\omega_{convoyeur} = k \omega_{moteur}$, et la poulie de rayon $R_{p}$ entraîne la courroie sans glissement :
$v = R_{p} k \frac{2\pi}{60} \frac{u}{K_{gt}} (m \cdot s^{-1}).$

`from math import pi`
```
def creer_vitesse_chariot(tension_gt, K_gt, k, R_p):
"""K_gt en V.min/tr, k = w_convoyeur / w_moteur, R_p en m.
Renvoie la vitesse du chariot (de la courroie) en m/s."""
vitesse_chariot = []
for u in tension_gt:
omega_moteur = (u / K_gt) * 2 * pi / 60 # rad/s
vitesse_chariot.append(R_p * k * omega_moteur)
return vitesse_chariot
```

Vérification. Avec $K_{gt} = 2 \cdot 10^{-3} V \cdot min \cdot tr^{-1}$, $k = 1/20$, $R_{p} = 50$ mm et une tension constante
correspondant à $\omega_{moteur} = 100$ rad $\cdot s^{-1}$, la fonction renvoie $0,250 m \cdot s^{-1}$, valeur conforme au calcul
direct $R_{p} k \omega = 0,05 \times 0,05 \times 100$. $\square$

**Commentaire du correcteur.** L'unité de $K_{gt}$ est donnée en $V \cdot min \cdot tr^{-1}$ : c'est un piège volontaire. Oublier le facteur $2\pi/60$ introduit une erreur d'un facteur $9,55$ sur toute la partie et rend l'entraxe calculé en Q9 absurde. Un contrôle d'homogénéité en fin de question ( $m \times rad \cdot s^{-1} = m \cdot s^{-1}$,
le radian étant sans dimension) coûte une ligne et sécurise le résultat.

**Question 9**

**Stratégie.** Entre deux minimums consécutifs, le convoyeur avance exactement d'un entraxe. La vitesse n'étant pas supposée constante, on ne peut pas écrire $E = v \Delta t$ : il faut intégrer numériquement
la vitesse entre les deux dates, par la méthode des trapèzes.

**Rédaction.** Si $t_{j}$ et $t_{j+1}$ sont les dates de deux minimums consécutifs, l'entraxe est la distance
parcourue par la bouteille (donc par la courroie) entre ces deux dates :

$E_{j} = \int_{t_{j}}^{t_{j+1}} v(t)dt \simeq \sum_{i=i_{j}}^{i_{j+1}-1} \frac{v_{i} + v_{i+1}}{2} \bigl(t_{i+1} - t_{i}\bigr).$
```
def trouver_entraxe(echantillons_min, vitesse_chariot, temps):
"""Integre la vitesse entre deux minimums consecutifs (methode des trapezes).
Renvoie la liste des entraxes estimes, dans l'unite de vitesse_chariot*temps."""
entraxes = []
for j in range(len(echantillons_min) - 1):
i1 = echantillons_min[j]
i2 = echantillons_min[j+1]
distance = 0
for i in range(i1, i2):
dt = temps[i+1] - temps[i]
distance = distance + 0.5*(vitesse_chariot[i] + vitesse_chariot[i+1])*dt
entraxes.append(distance)
return entraxes
```
Vérification. Sur le jeu de test (vitesse constante $0,250 m \cdot s^{-1}$, minima espacés de $0,350$ s),
la fonction renvoie $[0,089; 0,087; 0,087; 0,088]$ m, à comparer à la valeur exacte $0,250 \times 0,350 =$
$0,0875$ m : l'écart, inférieur à $2 \%$, est celui de la quantification temporelle ( $T_{e} = 4$ ms sur $350$ ms).
$\square$

**Commentaire du correcteur.** Deux fautes fréquentes. (1) Écrire $E_{j} = v \cdot (t_{j+1} - t_{j})$ avec une
seule valeur de vitesse : c'est faux dès que le convoyeur accélère, et l'énoncé fournit délibérément une
liste de vitesses. (2) Confondre indices et dates : `echantillons_min` contient des indices, il faut donc
lire `temps[i]` pour obtenir des secondes. Attention enfin aux unités : si `temps` est en millisecondes
(comme sur la figure 15), le résultat est en millimètres et il faut le dire.

**Question 10**

**Stratégie.** On cherche une solution qui donne directement la période spatiale des bouteilles. Le
plus simple est de remplacer la mesure de distance analogique par une détection tout-ou-rien associée

à une mesure de déplacement de la courroie : l'entraxe devient alors la distance parcourue entre deux
fronts, sans traitement du bruit.

**Rédaction.** Solution proposée : barrière optique (capteur photoélectrique à réflexion) associée à un
codeur incrémental sur l'arbre du convoyeur.
Le faisceau est réglé à mi-hauteur des bouteilles, perpendiculairement au convoyeur. Chaque
bouteille coupe le faisceau : on obtient un signal binaire dont les fronts descendants sont régulièrement
espacés d'un entraxe. Un codeur incrémental monté sur l'arbre du convoyeur délivre $N$ impulsions
par tour; en comptant les impulsions $\Delta n$ entre deux fronts descendants successifs, on obtient

$E = 2\pi R_{p} \frac{\Delta n}{N} ,$

sans aucune hypothèse sur la régularité de la vitesse et sans filtrage.

barrière
optique réflecteur

codeur incrémental
$N$ sur l'arbre du convoyeur
$\Delta n$ impulsions $\Rightarrow E = 2\pi R_{p} \Delta n/N$
signal

$t$

**Figure 3** – Solution alternative : barrière optique + codeur incrémental. L'entraxe se lit directement
en impulsions de codeur entre deux fronts descendants, sans filtrage du signal.

Variantes acceptables. Une caméra de vision industrielle en vue de dessus, éclairée en rétroéclairage, mesure directement le diamètre apparent des bouteilles (donc l'entraxe, puisqu'elles sont
jointives); ou une barrière multifaisceaux (rideau lumineux) qui donne le diamètre par comptage des
faisceaux occultés. $\square$

**Commentaire du correcteur.** La question vaut par la précision technologique : il faut nommer
le composant, dire ce qu'il mesure, et écrire la relation qui donne l'entraxe. Une réponse du type «
on met un capteur » ne vaut rien. Il est également apprécié de dire pourquoi la solution proposée
est meilleure : ici, on supprime le filtrage et la détection de minima (donc les faux minima de Q7),
et on rend la mesure indépendante des variations de vitesse.

## Partie III — Alimentation du réacteur plasma

**III.1 — Adapter la charge pour maximiser le transfert de puissance**

$C_{s}$
**A E C**

$R_{p}$
$A_{B} C_{p}$
$\frac{Z}{50}$
$= \Omega$
$L_{p}$

**B F D**

**Adaptation d'impédancePlasma**

**Figure 4** – Schéma équivalent de l'adaptateur d'impédance et du plasma (figure 18). $C_{p}$ agit sur
la partie réelle vue en A-B, $C_{s}$ uniquement sur la partie imaginaire.

**Question 11**

**Stratégie.** $R_{p}$ et $L_{p}$ sont en série entre C et D : les impédances complexes s'ajoutent.

**Rédaction.** En régime sinusoïdal de pulsation $\omega$, l'impédance complexe d'une résistance vaut $R_{p}$
et celle d'une inductance $jL_{p}\omega$. En série,

$Z_{plasma} = R_{p} + jL_{p}\omega = a_{1} + jb_{1}, a_{1} = R_{p}, b_{1} = L_{p}\omega.$

$\square$

**Commentaire du correcteur.** Question de cours, à traiter en deux lignes. Le seul soin à prendre
est de préciser que l'on travaille en régime sinusoïdal permanent à la pulsation $\omega$ : c'est la seule
hypothèse qui autorise l'écriture en impédances complexes.

**Question 12**

**Stratégie.** $C_{p}$ est en parallèle sur le plasma. Plutôt que la formule $Z_{1}Z_{2}/(Z_{1} + Z_{2})$, on écrit
$E_{F} = p_{lasma}/(1 + jC_{p}\omega p_{lasma})$, puis on multiplie par le conjugué du dénominateur pour séparer
$\frac{Z}{pa} \frac{Z}{ré} \frac{Z}{e.}$
rties elle et imaginair

**Rédaction.** L'admittance de $C_{p}$ vaut $jC_{p}\omega$, donc

$Z_{EF} = \frac{plasma}{1 + p\omega Z_{plasma}}^{\frac{Z}{jC}} = \frac{a_{1} + jb_{1}}{\bigl(1 - C \omega b \bigr) + jC \omega a}.$

$p 1 p 1$
On multiplie haut et bas par le conjugué du dénominateur. En posant
$\Delta = \bigl(1 - C_{p}\omega b_{1}\bigr)^{2} + \bigl(C_{p}\omega a_{1}\bigr)^{2} (> 0),$

le numérateur devient
$\Bigl[ \Bigr] \Bigl[ 2 2 \Bigr]$
$(a_{1} + jb_{1}) (1 - C_{p}\omega b_{1}) - jC_{p}\omega a_{1} = \{a\}\{_{1}\} +j b_{1} - C_{p}\omega (a_{1} + b_{1}) ,$

**partie réelle** $\{ p_{artie}$ **i** $\}_{m}\{_{aginaire} \}$

(le terme réel $-a_{1}C_{p}\omega b_{1} + b_{1}C_{p}\omega a_{1}$ s'annule). Finalement

$2 2 2 2$
$a_{2} = \frac{a_{1}}{\Delta}, b_{2} = \frac{b_{1} - C_{p}\omega (a_{1} + b_{1})}{\Delta}, \Delta = (1 - C_{p}\omega b_{1}) + (C_{p}\omega a_{1}) .$

$\square$

**Commentaire du correcteur.** Le point à ne pas manquer : $a_{2}$ **dépend de** $C_{p}$ (par $\Delta$), et c'est
exactement ce qui rend la question 14 possible. Deux erreurs classiques : additionner les impédances
au lieu des admittances pour un montage parallèle; et « oublier » de rationaliser, ce qui laisse un
$j$ au dénominateur et interdit d'identifier $a_{2}$ et $b_{2}$. La simplification du terme réel du numérateur
mérite d'être écrite : elle n'est pas fortuite, elle traduit que la conductance de la branche parallèle
est nulle (condensateur parfait).

**Question 13**

**Stratégie.** $C_{s}$ est en série : les impédances s'ajoutent, et $1/(jC_{s}\omega) = -j/(C_{s}\omega)$ est un imaginaire
pur.

**Rédaction.**
$Z_{AB} = Z_{EF} + \frac{1}{jC_{s}\omega} = a_{2} + j b_{2} - \frac{1}{C_{s}\omega} ,$
$\Bigl( \Bigr)$

d'où
$a_{3} = a_{2}, b_{3} = b_{2} - \frac{1}{C_{s}\omega}.$

$\square$

**Commentaire du correcteur.** L'erreur de signe sur $1/(jC_{s}\omega)$ est la plus fréquente de la partie :
$1/j = -j$. Elle inverse le sens du réglage de $C_{s}$ en Q14 et fausse toute la conclusion.

**Question 14**

**Stratégie.** On compare les dépendances : $a_{3} = a_{2}$ ne fait intervenir que $C_{p}$, tandis que $b_{3}$ dépend
des deux. Le réglage doit donc se faire dans l'ordre qui évite toute itération : d'abord le paramètre
qui pilote la grandeur qu'un seul condensateur commande.

**Rédaction.** D'après Q12 et Q13 :
— $a_{3} = a_{2} = a_{1}/\Delta$ ne dépend que de $C_{p}$ (et de la charge) : $C_{p}$ **agit sur** $a_{3}$, la partie réelle;
— $b_{3} = b_{2} - 1/(C_{s}\omega)$ : $C_{s}$ n'apparaît que dans ce terme, donc $C_{s}$ **n'agit que sur** $b_{3}$, la partie
imaginaire (tandis que $C_{p}$ agit sur $b_{3}$ aussi, via $b_{2}$).
Il faut imposer $\frac{Z}{0}_{AB} = 50 \Omega$, c'est-à-dire $a_{3} = 50 \Omega$ et $b_{3} = 0$. Comme $C_{s}$ est sans effet sur $a_{3}$,
la condition $a_{3} = 5 \Omega$ ne peut être obtenue que par $C_{p}$ :

$a_{3} = 50 \Omega, b_{3} = 0.$

On règle d'abord $C_{p}$ pour amener $a_{3}$ à $50 \Omega$, puis $C_{s}$ pour annuler $b_{3}$.

Le réglage est ainsi **découplé** et converge en une passe : agir d'abord sur $C_{s}$ obligerait à revenir sur
$b_{3}$ après chaque correction de $C_{p}$. $\square$

**Commentaire du correcteur.** La réponse ne se limite pas à « $C_{p}$ d'abord » : il faut dire pourquoi, en s'appuyant sur les expressions établies. Le raisonnement est exactement celui d'un réglage
découplé; c'est aussi lui qui justifie physiquement le dispositif à deux moteurs de l'énoncé. Affirmer
que « $C_{p}$ n'agit que sur $a_{3}$ » est en revanche faux : $C_{p}$ agit sur les deux, seul $C_{s}$ est sélectif.

**III.2 — Fonctionnement du générateur haute fréquence**

**Question 15**

**Stratégie.** On lit la figure 20 : $v_{MN}$ et $i_{MN}$ changent de signe aux mêmes instants ( $0$, $T/2$, $T$). Le
signe simultané de la tension et du courant impose, pour chaque demi-période, quel bras est fermé
et si le courant traverse le transistor (courant entrant par le drain, sens passant du transistor) ou la
diode (sens inverse).

**Rédaction.** L'onduleur est en pont complet : $K_{1}$ relie le $+V_{e}$ au point $M$, $K_{2}$ relie $M$ au $-V_{e}$, $K_{3}$
relie le $+V_{e}$ à $N$, $K_{4}$ relie $N$ au $-V_{e}$.

Sur $[0,T/2]$ : la figure 20 donne $v_{MN} = +V_{e}$, donc $K_{1}$ et $K_{4}$ sont commandés fermés. Le courant
$i_{MN}$ y est positif : il sort de $M$, traverse la charge et revient en $N$. Il entre donc dans $K_{1}$ par le
$+V_{e}$ et sort de $K_{4}$ vers le $-V_{e}$ : c'est le sens passant des transistors. $T_{1}$ **et** $T_{4}$ **conduisent**, $D_{1}$ et
$D_{4}$ sont bloquées.
Sur $[T/2,T]$ : $v_{MN} = -V_{e}$, donc $K_{2}$ et $K_{3}$ sont commandés fermés, et $i_{MN} < 0$ : le courant sort
de $N$, traverse la charge et revient en $M$. Il traverse $K_{3}$ puis $K_{2}$ dans le sens passant des transistors.
$T_{2}$ **et** $T_{3}$ **conduisent**, $D_{2}$ et $D_{3}$ sont bloquées.
Rôle des diodes. Tension et courant s'annulent au même instant : le courant ne reste jamais de
signe opposé à la tension après une commutation. **Aucune diode ne conduit** (ou seulement de
manière infinitésimale au voisinage des passages par zéro). Cela traduit le fait que, à la pulsation
$\omega_{0}$, le circuit $L_{t}C_{t}$ série est à la résonance : la charge vue par l'onduleur est purement résistive, donc
$i_{MN}$ est en phase avec le fondamental de $v_{MN}$.

$+V_{e} vMN$

$i_{MN}$
$0 t$
$T/2 T 3T/2 2T$

$-V_{e}$
$T_{1}, T_{4} T_{2}, T_{3} T_{1}, T_{4} T_{2}, T_{3}$

**Figure 5** – Chronogrammes de la figure 20 et éléments passants. Les annulations simultanées de
$v_{MN}$ et $i_{MN}$ montrent que la charge est vue résistive à $\omega_{0}$ : seuls les transistors conduisent, les diodes
restent bloquées.

$\square$

**Commentaire du correcteur.** La question exige de nommer les composants individuellement
( $T_{1}$ ou $D_{1}$), donc de raisonner sur le signe du courant et pas seulement sur celui de la tension.
L'erreur classique consiste à répondre « $K_{1}$ et $K_{4}$ » sans trancher, ou à faire conduire les diodes par
habitude (cas d'une charge inductive, où le courant est en retard). Ici, la lecture des chronogrammes
est sans ambiguïté : les deux grandeurs s'annulent ensemble.

**Question 16**

**Stratégie.** On raisonne sur la puissance instantanée dissipée dans l'interrupteur pendant la transition de $V_{DS}$, dont la figure 21 rappelle qu'elle n'est pas instantanée.

**Rédaction.** Pendant une commutation, $V_{DS}$ passe progressivement de $V_{e}$ à $0$ (fermeture) ou de
$0$ à $V_{e}$ (ouverture) sur une durée non nulle (figure 21). La puissance instantanée dissipée dans le
transistor vaut $p(t) = v_{DS}(t)i(t)$ et l'énergie perdue à chaque commutation est $W = \int v_{DS} idt$.

Si la commutation est faite **à courant nul** ( $i \simeq 0$ pendant toute la transition de $v_{DS}$), alors
$p(t) \simeq 0$ et $W \simeq 0$. On en tire trois conséquences :

— les **pertes par commutation sont supprimées** : le rendement du convertisseur augmente et
l'échauffement du MOSFET diminue (dissipateur plus petit);
— comme ces pertes sont proportionnelles à la fréquence de découpage, on peut travailler à **très**
**haute fréquence** — ici $f_{plasma} = \omega_{0}/2\pi = 85,2 \cdot 10^{6}/(2\pi) \simeq 13,6 MHz$, ce qui serait impossible
en commutation « dure »;
— les $di/dt$ commutés étant nuls, les **perturbations électromagnétiques** et les surtensions dues
aux inductances parasites sont fortement réduites.

ZCS : $\int v_{DS} idt \simeq 0.$

Commuter à courant nul annule $\int v_{DS} idt$ : pas de pertes par commutation.

$\square$

**Commentaire du correcteur.** Une réponse purement qualitative (« ça évite les pertes ») ne suffit
pas : c'est l'écriture $W = \int v_{DS} idt$, confrontée à l'allure de la figure 21, qui fait la démonstration.
Le lien avec la fréquence de découpage ( $13,6$ MHz, fréquence ISM classique des générateurs plasma)
est ce qui donne son sens à toute la partie III.2 et prépare la question 21.

**Question 17**

**Stratégie.** Identification terme à terme entre les deux écritures de $H(j\omega)$ fournies par l'énoncé.

**Rédaction.** L'énoncé donne
$j\omega \cdot \frac{2\xi}{\omega_{0}}$
$H(j\omega) = \frac{R_{AB}C_{t} j\omega}{1 + R_{AB}C_{t} j\omega + L_{t}C_{t}(j\omega)^{2}} = 2.$
$1 + j\omega \cdot \frac{2\xi}{\omega_{0}} + j\frac{\omega}{\omega_{0}}$
$\Bigl( \Bigr)$

L'identification des coefficients de $(j\omega)^{2}$ donne $L_{t}C_{t} = 1/\omega_{0}^{2}$, et celle des coefficients de $j\omega$ donne
$R_{AB}C_{t} = 2\xi/\omega_{0}$. D'où

$\surd$
$\omega_{0} = \surd_{\frac{1}{L_{t}C_{t}}}, \xi = \frac{R_{AB}C_{t} \omega_{0}}{2} = \frac{R_{AB}}{2} \frac{C_{t}}{L_{t}}.$

$\sqrt{L_{t}C_{t}} \sqrt{L_{t}/C_{t}}$
**Contrôle d'homogénéité.** est un temps, donc $\omega_{0}$ une pulsation; est une résistance,
donc $\xi$ est sans dimension. $\square$

**Commentaire du correcteur.** Identifier d'abord le terme en $(j\omega)^{2}$ (qui ne contient que $\omega_{0}$) puis
celui en $j\omega$ : l'ordre inverse conduit à manipuler deux inconnues à la fois. Le contrôle d'homogénéité
en deux mots est ce qui distingue une copie sûre d'une copie qui a « recopié une formule ».

**Question 18**

**Stratégie.** $\frac{H}{pt}$ est un passe-bande du second ordre sous forme canonique. On détermine les comportements asym otiques en basse et haute fréquence, on trace les deux asymptotes, puis on discute
la résonance à partir des formules fournies.

**Rédaction.** Posons $u = \omega/\omega_{0}$. Alors

$H = \frac{2\xi ju}{1 - u^{2} + 2\xi ju}, \vert H\vert = \frac{2\xi u}{(1 - u^{2})^{2} + (2\xi u)^{2}}.$
$\surd$

Asymptote basse fréquence ( $u \ll 1$) : $\frac{H}{ha} \simeq 2\xi ju$, soit un gain $G_{dB} \simeq 20log(2\xi) + 20log u$ : une
droite de pente $+20$ dB/décade, et une p se de $+90^{\circ}$.
Asymptote haute fréquence ( $u \gg 1$) : $H \simeq 2\xi ju/(ju)^{2} = 2\xi/(ju)$, soit $G_{dB} \simeq 20log(2\xi)-20log u$ :
pente $-20$ dB/décade, phase $-90^{\circ}$.

Les deux asymptotes se coupent en $u = 1$ (c'est-à-dire $\omega = \omega_{0}$) à l'ordonnée $20log(2\xi) =$
$20log(0,1) = -20$ dB.

$0$ dB
$0$
$-20log(2\xi) = 20$ dB
)
B $-20$
d(
$G$
$-40$

$-60$
$0,01\omega_{0} 0,1\omega_{0} \omega0 10\omega_{0} 100\omega_{0}$

$log_{10}(\omega/\omega_{0})$

**Figure 6** – Diagramme de Bode en gain de $H$ pour $\xi = 0,05$ : asymptotes $\pm20$ dB/décade se
coupant en $(\omega_{0}, 20log 2\xi = -20 dB)$, courbe réelle culminant à $0$ dB en $\omega_{0}$.

$\varphi$ (deg)

$+90$
asymptotique (tirets)
réel (trait plein)
$0 log \omega$

$-90$
$\omega_{0}$

**Figure 7** – Diagramme de Bode en phase : $+90^{\circ}$ en basse fréquence, $0^{\circ}$ en $\omega_{0}$, $-90^{\circ}$ en haute
fréquence. La transition est d'autant plus raide que $\xi$ est petit.

Existence d'une résonance. Le module $\vert \vert$ ci-dessus est toujours maximal en $u = 1$, quelle que
$\frac{H}{nd}$
soit la valeur de $\xi$ : un passe-bande du seco ordre présente donc systématiquement un maximum,
de valeur $1$ (soit $0$ dB, cf. Q19). Ce qui dépend de $\xi$, c'est l'acuité de ce maximum, mesurée par
la surtension par rapport aux asymptotes, $-20log(2\xi) = 20$ dB ici, et par le facteur de qualité
$Q = 1/(2\xi) = 10$.

$\sqrt{1 - \xi^{2}}$
Les formules rappelées par l'énoncé, $\omega_{r} = \omega_{0} 1 - 2\xi^{2}$ et $Q_{dB} = 20log\bigl[1/(2\xi\surd )\bigr]$, sont
celles du passe-bas du second ordre; c'est pour lui que la résonance n'existe que si le radicande
$1 - 2\xi^{2}$ est positif, c'est-à-dire
$\sqrt{2}$
$\xi < \simeq 0,707.$
$2$
Avec $\xi = 0,05$, la condition est très largement vérifiée et la résonance est très marquée. $\square$

**Commentaire du correcteur.** Deux exigences du programme se croisent ici : le diagramme
asymptotique de Bode est explicitement au programme (le diagramme réel n'est qu'« esquissé »),
et les tracés doivent porter axes nommés, échelles et point remarquable — ici l'intersection des
asymptotes en $(\omega_{0}, -20 dB)$, qui est la seule information non triviale du tracé. Le piège de la
seconde partie de la question est l'assimilation implicite entre le passe $\surd$- nde étudié et le passe-bas
$\frac{ba}{2}$
auquel se rapportent les formules données : il faut donner le seuil $\xi < /2$ attendu, mais en disant
de quoi il est le seuil. Répondre « pas de résonance si $\xi$ est grand » sans valeur numérique ne vaut
rien.

**Question 19**

**Stratégie.** Évaluation directe de la forme canonique en $u = 1$ : le terme $1 - u^{2}$ s'annule et le
rapport se simplifie complètement.

**Rédaction.** Pour $\omega = \omega_{0}$, soit $u = 1$ :

$H(j\omega_{0}) = \frac{2\xi j}{1 - 1 + 2\xi j} = \frac{2\xi j}{2\xi j} = 1.$

Donc
$\vert H(j\omega_{0})\vert = 1 (0 dB), arg\bigl(H(j\omega_{0})\bigr) = 0^{\circ}.$

Le diagramme réel (figure ci-dessus, tracé plein) passe donc par $0$ dB en $\omega_{0}$, soit $20$ dB au-dessus
du point d'intersection des asymptotes, et sa phase y vaut $0^{\circ}$. La bande passante à $-3$ dB vaut
$\Delta\omega = 2\xi\omega_{0}$, soit $10 \%$ de $\omega_{0}$ ( $Q = 1/(2\xi) = 10$). $\square$

**Commentaire du correcteur.** Résultat contre-intuitif si l'on a seulement en tête le diagramme
asymptotique : le gain vaut exactement $1$, pas $2\xi$. C'est la remarque à ne pas manquer, car c'est elle
qui justifie que le filtre ne coûte rien sur le fondamental (Q20) et que $v_{R_{AB}}$ est égale au fondamental
de $v_{MN}$, relation utilisée en Q22. La phase nulle est tout aussi importante : c'est elle qui garantit la
commutation à courant nul de Q15 et Q16.

**Question 20**

**Stratégie.** Nommer le filtre à partir des asymptotes de Q18, puis relier ses deux propriétés en $\omega_{0}$
(gain unitaire, phase nulle) à la fonction du convertisseur.

**Rédaction.** Les asymptotes $+20$ dB/décade en basse fréquence et $-20$ dB/décade en haute fréquence caractérisent un filtre passe-bande du second ordre, centré sur $\omega_{0} = 2\pi f_{plasma}$, de facteur
de qualité $Q = 1/(2\xi) = 10$.
Justification de son emploi. L'onduleur délivre un créneau $v_{MN}$, dont la décomposition en série
de Fourier ne contient que des harmoniques impairs :

$v_{MN}(t) = \frac{4V_{e}}{\pi} sin(\omega_{0}t) + \frac{1}{3} sin(3\omega_{0}t) + \frac{1}{5} sin(5\omega_{0}t) + \cdot\cdot\cdot .$
$\Bigl[ \Bigr]$

Le réacteur doit être alimenté par un courant sinusoïdal haute fréquence : il faut donc ne conserver
que le fondamental. Le filtre y parvient :

$\vert H(3j\omega_{0})\vert = \frac{2\xi \cdot 3}{(1 - 9)^{2} + (0,3)^{2}} = \frac{0,3}{8,01} = 3,7 \cdot 10^{-2} (-28 dB),$
$\surd$

si bien que l'harmonique 3 ne représente plus que $\frac{1}{3} \times3,7\cdot10^{-2} \simeq 1,2 \%$ du fondamental aux bornes
de $R_{AB}$ : la tension est quasi sinusoïdale, ce qui légitime l'hypothèse de Q22.
Intérêt de la résonance. Elle est ici recherchée :
— le gain vaut exactement $1$ en $\omega_{0}$ (Q19) : le filtre **n'atténue pas** la composante utile, toute la
puissance du fondamental est transmise;
— la phase est nulle en $\omega_{0}$ : la charge vue par l'onduleur est purement résistive, donc $i_{MN}$ est en
phase avec $v_{MN}$ et l'on commute à courant nul (Q15, Q16);
— la sélectivité $Q = 10$ assure le rejet des harmoniques.
Le seul inconvénient est la sensibilité au désaccord : $R_{p}$ et $L_{p}$ variant en cours de traitement, une
bande passante de $10 \%$ seulement impose l'adaptation d'impédance de la partie III.1 pour maintenir
$Z_{AB} = 50 \Omega$. $\square$

**Commentaire du correcteur.** La question comporte trois demandes (type, utilisation, intérêt
de la résonance) : il faut y répondre séparément, sous peine de perdre des points sur la troisième.
C'est aussi l'occasion de relier explicitement les deux moitiés du sujet : la bande passante étroite
exige l'adaptation d'impédance de III.1.

**Question 21**

**Stratégie.** On compare, à la pulsation de travail $\omega_{0}$, la phase introduite par les deux filtres, et
l'on relie cette phase à la conclusion de Q16.

**Rédaction.** Un filtre passe-bas rejetterait lui aussi les harmoniques; ce n'est donc pas là qu'est la
différence. La différence est de **phase**.
Avec le passe-bande accordé sur $\omega_{0}$, $arg \frac{H}{nd}(j\omega_{0}) = 0$ (Q19) : la réactance de $L_{t}$ compense exactement celle de $C_{t}$, l'impédance vue par l'o uleur se réduit à $R_{AB}$. Le courant $i_{MN}$ est donc en
phase avec le fondamental de $v_{MN}$ et s'annule aux instants de commutation, exactement comme le
montre la figure 20 : on commute à courant nul, sans pertes (Q16), malgré la durée non nulle des
transitions de $V_{DS}$ (figure 21).
Avec un passe-bas, la charge vue par l'onduleur à la fréquence de travail est nécessairement
réactive : pour laisser passer le fondamental à $13,6$ MHz, la coupure devrait être placée au-dessus
de $\omega_{0}$, et le déphasage $\varphi(\omega_{0})$ serait non nul et non maîtrisé. Le courant ne s'annulerait donc plus au
moment des commutations; on commuterait en courant non nul, avec un recouvrement entre $i$ et
la rampe de $V_{DS}$ de la figure 21, donc des pertes par commutation à $13,6$ MHz — rédhibitoires. De
plus un passe-bas laisse passer la composante continue et les basses fréquences, que le réacteur ne
doit pas voir.
$\varphi(\omega_{0}) = 0.$

Le passe-bande accordé impose $\varphi(\omega_{0}) = 0$ : charge résistive, donc commutation à courant
nul.

$\square$

**Commentaire du correcteur.** L'énoncé renvoie explicitement à Q16 et aux figures 20 et 21 :
une réponse qui ne parle que d'atténuation des harmoniques passe à côté. L'argument attendu est
celui de la phase, donc du caractère résistif de la charge à la résonance. Il est utile de remarquer au
passage qu'un passe-bas ne bloque pas la composante continue.

**Question 22**

**Stratégie.** Rappel de cours puis inversion de la relation.

**Rédaction.** Pour une résistance $R$ soumise à une tension de valeur efficace $V$ , la puissance active
vaut
$P = \frac{V^{2}}{R} = RI^{2} = V I$

(le facteur de puissance d'une résistance vaut $1$). Cette expression est valable quelle que soit la forme
d'onde, dès lors que $V$ est la valeur efficace vraie.
D'où la tension efficace nécessaire pour transmettre $P_{R_{AB}} = 2$ kW dans $R_{AB} = 50 \Omega$ :
$\sqrt{10}\sqrt{10^{5}}\sqrt{316 V}\surd$
$V_{R_{AB}} = P_{R_{AB}} R_{AB} = 2000 \times 50 = = 100 \simeq .$

Ordre de grandeur : $2$ kW sous $50 \Omega$ correspond à $I = V/R = 316/50 = 6,3$ A efficaces, valeur
plausible pour un générateur RF. $\square$

**Commentaire du correcteur.** Le mot « efficace » n'est pas décoratif : écrire $P = V_{max}^{2}/R$
conduit à une erreur d $\surd$'un facteur $2$ q $\surd$ ue l'on traîne $\surd$ rait jusqu' $\surd$ à question 24. Les calculatrices étant
$5 \frac{la}{10}$
interdites, on écrira $2000 \times 50 = 10 = 100 10$ avec $\simeq 3,16$, plutôt que de tenter une
extraction de racine à la main.

**Question 23**

**Stratégie.** L'énoncé d $\surd$ o e $v_{R_{AB}}(t)$ sous forme sinusoïdale d'amplitude $4V_{e}/\pi$ : on passe à la valeur
$\frac{nn}{2}$
efficace en divisant par , puis on inverse.

**Rédaction.** Le fondamental étant seul conservé, $v_{R_{AB}}(t) = \frac{4V_{e}}{\pi} sin(\omega_{0}t)$ est sinusoïdal d'amplitude

$4V_{e}/\pi$, donc de valeur efficace

$\sqrt{2}\surd$
$V_{R_{AB}} = \sqrt{2}\frac{1}{2} \cdot \frac{4V_{e}}{\pi} = \frac{2 2}{\pi} V_{e},$ d'où $V_{e} = \frac{\pi}{2}\surd V_{R_{AB}} = \frac{\pi}{4} V_{R_{AB}}.$

$\sqrt{2}$
Application numérique avec $V_{R_{AB}} = 316 V$ et $\pi /4 \simeq 3,1416 \times 1,414/4 \simeq 1,111$ :

$V_{e} \simeq 1,111 \times 316 \simeq 351 V .$

Valeur cohérente avec un bus continu alimenté par un réseau $230$ V à travers un transformateur
élévateur. $\square$

**Commenta** $\surd$ **e du correcteur.** Piège d'unité : $4V_{e}/\pi$ est une amplitude, pas une valeur efficace.
$\frac{ir}{2}$
Le facteur manquant conduit à $V_{e} = 248$ V puis à $m = 1,2$ en Q24. Vérifier la cohérence du
résultat (un bus continu de quelques centaines de volts) est un bon réflexe.

**Question 24**

**Stratégie.** On chaîne les trois relations : $V_{e}$ en fonction de $V_{R_{AB}}$ (Q23), $V_{R_{AB}}$ en fonction de $P_{R_{AB}}$
(Q22), et $V_{e}$ en fonction de $m$ (donné). On résout en $m$.

**Rédaction.** L'énoncé fournit, avec $V_{r2} = mV_{r}$ (valeurs efficaces) :
$\sqrt{2} \sqrt{2}$
$V_{e} = \frac{2V_{r2}}{\pi} = \frac{2}{\pi} mV_{r}.$

$\sqrt{2}$
En égalant à l'expression de Q23, $V_{e} = \frac{\pi}{4}V_{R_{AB}}$ :

$\sqrt{2} \sqrt{2} \sqrt{P_{R_{AB}} R_{AB}}$
$\frac{2}{\pi} mV_{r} = \frac{\pi}{4} V_{R_{AB}} =\Rightarrow m = \frac{\pi^{2}}{8} \cdot \frac{V_{R_{AB}}}{V_{r}} = \frac{\pi^{2}}{8V_{r}}$

$\sqrt{P_{R_{AB}}R_{AB}}$
en utilisant $V_{R_{AB}} =$ (Q22).
Application numérique, avec $P_{R_{AB}} = 2$ kW, $R_{AB} = 50 \Omega$, $V_{r} = 230$ V, $\pi^{2} \simeq 9,87$ :

$m = \frac{9,87 \times 316}{8 \times 230} = \frac{3120}{1840} \simeq 1,70 .$

**Vérification en rem** $\surd$ **o tant la chaîne :** $V_{r2} = 1,70 \times 230 = 391$ V; puis $V_{e} = 2 \times 391 \times 1,414/\pi =$
$\frac{n}{2} 2$
$352$ V; puis $V_{R_{AB}} = 2 \times 352/\pi = 317$ V; enfin $P = 317 /50 = 2,0$ kW. La chaîne est cohérente.
$\square$

**Commentaire du correcteur.** L'énoncé demande $m$ « en fonction de $P_{R_{AB}}$ » : il faut donc
éliminer $V_{R_{AB}}$ et faire apparaître la racine carrée, et non se contenter de $m = \pi^{2}V_{R_{AB}}/(8V_{r})$. Un
transformateur élévateur ( $m > 1$) est attendu ici : trouver $m < 1$ signale une erreur de sens dans
l'une des trois relations. La vérification par remontée de chaîne, qui tient en deux lignes, sécurise les
trois applications numériques enchaînées de Q22 à Q24.
## Partie IV — Limites dynamiques du déplacement

$\vec{Z}_{0}$

$\vec{Z}_{1}$
$\vec{Y}_{1}$
$A \beta2$
$1 B$

$\alpha$
$\vec{Y}_{0}$
$O$

**Figure 8** – Paramétrage plan de la partie IV (figure 22) : bras $1$ en liaison pivot d'axe $(O,\vec{X}_{0})$ repéré
$-\rightarrow$
par $\alpha = (\vec{Y}_{0},\vec{Y}_{1})$, avant-bras $2$ en liaison pivot d'axe $(A,\vec{X}_{0})$ repéré par $\beta = (\vec{Y}_{1},\vec{Y}_{2})$. $OA = L_{1}\vec{Z}_{1}$,
$--\rightarrow$
$AB = L_{2}\vec{Y}_{2}$.

**Convention.** Les bases $(\vec{X}_{i},\vec{Y}_{i},\vec{Z}_{i})$ sont directes : on utilisera systématiquement $\vec{X} \wedge \vec{Y} = \vec{Z}$,
$\vec{Y} \wedge\vec{Z} = \vec{X}$, $\vec{Z} \wedge\vec{X} = \vec{Y}$ (et donc $\vec{X} \wedge\vec{Z} = -\vec{Y}$ ), pour toutes les bases $0$, $1$, $2$. Comme les deux pivots
ont pour axe $\vec{X}_{0}$, on a $\vec{X}_{0} = \vec{X}_{1} = \vec{X}_{2}$ tout au long du mouvement : c'est un problème plan dans
$(\vec{Y}_{0},\vec{Z}_{0})$.

**Question 25**

**Stratégie.** $O$ est un point fixe de $R_{0}$ (sur l'axe du pivot $(O,\vec{X}_{0})$) et $A$ est un point fixe du
solide $1$ : la formule du champ des vitesses d'un solide, avec un point de vitesse nulle, se réduit à
$-\rightarrow$
$\vec{V} (A \in 1/0) = \vec{\Omega}(1/0) \wedge OA$.

**Rédaction.** Le vecteur rotation de $1$ par rapport à $0$ est $\vec{\Omega}(1/0) = \dot{\alpha}\vec{X}_{1}$ (dérivée de l'angle de
$-\rightarrow$
pivot). Avec $OA = L_{1}\vec{Z}_{1}$ :

$\vec{V} (A \in 1/0) = \dot{\alpha}\vec{X}_{1} \wedge L_{1}\vec{Z}_{1} = L_{1}\dot{\alpha}(\vec{X}_{1} \wedge \vec{Z}_{1}) = -L_{1}\dot{\alpha}\vec{Y}_{1},$

puisque $\vec{X}_{1} \wedge \vec{Z}_{1} = -\vec{Y}_{1}$ dans une base directe. D'où

$\vec{V} (A \in 1/0) = -L_{1} \dot{\alpha}\vec{Y}_{1}.$

$\square$

**Commentaire du correcteur.** Deux points de vigilance : vérifier que $O$ est bien un point fixe de
$0$ et de l'axe du pivot (ce qui autorise la formule simplifiée, sans terme de vitesse d'entraînement);
et calculer $\vec{X}_{1} \wedge \vec{Z}_{1}$ à partir du trièdre direct plutôt que de deviner le signe — l'erreur $\vec{X} \wedge \vec{Z} = +\vec{Y}$
est la plus fréquente ici et se propage à toutes les questions suivantes.

**Question 26**

**Stratégie.** $B$ appartient au solide $2$; on compose les vitesses par la relation de Varignon entre
points d'un même solide, à partir du point $A$ dont la vitesse (en tant que point de $2$) est égale à
celle calculée en Q25 (le pivot en $A$ ne permet aucune translation relative).

**Rédaction.** $A$ est situé sur l'axe du pivot $(A,\vec{X}_{0})$ commun à $1$ et $2$ : $\vec{V} (A \in 2/0) = \vec{V} (A \in 1/0) =$
$-L_{1}\dot{\alpha}\vec{Y}_{1}$. Le vecteur rotation de $2$ par rapport à $0$ se compose :

$\vec{\Omega}(2/0) = \vec{\Omega}(2/1) + \vec{\Omega}(1/0) = \dot{\beta} \vec{X}_{2} + \dot{\alpha}\vec{X}_{1} = (\dot{\alpha} + \dot{\beta})\vec{X}_{0}$

$--\rightarrow$
(les deux axes de pivot sont colinéaires, $\vec{X}_{0} = \vec{X}_{1} = \vec{X}_{2}$). Avec $AB = L_{2}\vec{Y}_{2}$ :

$--\rightarrow$
$\vec{V} (B \in 2/0) = \vec{V} (A \in 2/0) + \vec{\Omega}(2/0) \wedge AB = -L_{1}\dot{\alpha}\vec{Y}_{1} + (\dot{\alpha} + \dot{\beta})L_{2} (\vec{X}_{2} \wedge \vec{Y}_{2}).$

Or $\vec{X}_{2} \wedge \vec{Y}_{2} = \vec{Z}_{2}$, d'où
$\vec{V} (B \in 2/0) = -L_{1}\dot{\alpha}\vec{Y}_{1} + L_{2}(\dot{\alpha} + \dot{\beta})\vec{Z}_{2}.$

$\square$

**Commentaire du correcteur.** Le piège est de composer les rotations en oubliant que $\vec{\Omega}(2/0)$
additionne les deux vitesses angulaires ( $\dot{\alpha} + \dot{\beta}$, pas seulement $\dot{\beta}$) : c'est parce que les deux axes de
pivot sont parallèles ( $\vec{X}_{0}$) que cette somme vectorielle se réduit à une somme scalaire. Vérifier aussi
que $A \in 2/0$ et $A \in 1/0$ ont la même vitesse : c'est la définition même d'une liaison pivot (pas de
translation relative en un point de l'axe).

**Question 27**

**Stratégie.** On dérive terme à terme l'expression de Q26 par rapport au temps dans $R_{0}$, en n'oubliant jamais que $\vec{Y}_{1}$ et $\vec{Z}_{2}$ sont des vecteurs mobiles : leur dérivée se calcule par la formule de la
base mobile, $d\vec{u}/dt\vert_{R0} = \vec{\Omega} \wedge \vec{u}$.

**Rédaction.** Pour le premier terme,

$\frac{d}{dt} -L_{1}\dot{\alpha}\vec{Y}_{1} \vert = -L_{1}\ddot{\alpha}\vec{Y}_{1} - L_{1}\dot{\alpha}\vec{\Omega}(1/0) \wedge \vec{Y}_{1} = -L_{1}\ddot{\alpha}\vec{Y}_{1} - L_{1}\dot{\alpha} \vec{Z}_{1},$
$\Bigl( \Bigr) 2$
$R0$

car $\vec{\Omega}(1/0) \wedge \vec{Y}_{1} = \dot{\alpha}\vec{X}_{1} \wedge \vec{Y}_{1} = \dot{\alpha}\vec{Z}_{1}$. Pour le second terme,

$\frac{d}{dt} L_{2}(\dot{\alpha} + \dot{\beta})\vec{Z}_{2} \vert = L_{2}(\ddot{\alpha} + \ddot{\beta})\vec{Z}_{2} + L_{2}(\dot{\alpha} + \dot{\beta})\vec{\Omega}(2/0) \wedge \vec{Z}_{2},$
$\Bigl( \Bigr)$
$R0$

avec $\vec{\Omega}(2/0) \wedge \vec{Z}_{2} = (\dot{\alpha} + \dot{\beta})\vec{X}_{2} \wedge \vec{Z}_{2} = -(\dot{\alpha} + \dot{\beta})\vec{Y}_{2}$. D'où, en sommant,

$\vec{\Gamma}(B \in 2/0) = -L_{1}\ddot{\alpha}\vec{Y}_{1} - L_{1}\dot{\alpha}^{2} \vec{Z}_{1} + L_{2}(\ddot{\alpha} + \ddot{\beta})\vec{Z}_{2} - L_{2}(\dot{\alpha} + \dot{\beta})^{2} \vec{Y}_{2}.$

$\square$

**Commentaire du correcteur.** La faute la plus coûteuse est de dériver $(\dot{\alpha} + \dot{\beta})\vec{Z}_{2}$ comme si $\vec{Z}_{2}$
était fixe (on perdrait le terme d'accélération centripète $-L_{2}(\dot{\alpha} + \dot{\beta})^{2}\vec{Y}_{2}$, qui est pourtant celui qui
pilote toute la suite du problème). Il faut aussi garder les quatre termes séparés (deux « tangentiels
» en $\ddot{\alpha},\ddot{\beta}$, deux « centripètes » en $\dot{\alpha}^{2},(\dot{\alpha} + \dot{\beta})^{2}$) sans les regrouper prématurément : c'est ce qui
permet la projection propre de la question suivante.

**Question 28**

**Stratégie.** On se place dans la configuration $\alpha = 0,\beta = 0$ : les trois bases $0$, $1$, $2$ sont alors
confondues ( $\vec{Y}_{1} = \vec{Y}_{2} = \vec{Y}_{0}$, $\vec{Z}_{1} = \vec{Z}_{2} = \vec{Z}_{0}$), ce qui permet de projeter directement le résultat de Q27
sur $\vec{Y}_{0}$.

**Rédaction.** À $\alpha = 0$ : $\vec{Y}_{1} = \vec{Y}_{0}$, $\vec{Z}_{1} = \vec{Z}_{0}$ (la base $1$ coïncide avec la base $0$). À $\beta = 0$, la base $2$
coïncide alors avec la base $1$, donc avec la base $0$ : $\vec{Y}_{2} = \vec{Y}_{0}$, $\vec{Z}_{2} = \vec{Z}_{0}$. En projetant le résultat de
Q27 sur $\vec{Y}_{0}$, et puisque $\vec{Z}_{0} \cdot \vec{Y}_{0} = 0$ :

$\vec{\Gamma}(B \in 2/0) \cdot \vec{Y}_{0} = -L_{1}\ddot{\alpha} (\{\vec{Y}_{1}\}\cdot\{\vec{Y}_{0}\})-L_{1}\dot{\alpha}^{2} (\{\vec{Z}_{1}\}\cdot\{\vec{Y}_{0}\})+L_{2}(\ddot{\alpha} + \ddot{\beta})\{(\vec{Z}_{2}\}\cdot\{\vec{Y}_{0}\})-L_{2}(\dot{\alpha} + \dot{\beta})^{2} (\{\vec{Y}_{2}\}\cdot\{\vec{Y}_{0}\}),$

$=1 =0 =0 =1$

soit

$\vec{\Gamma}(B \in 2/0) \cdot \vec{Y}_{0} = -L_{1} \ddot{\alpha} - L_{2} (\dot{\alpha} + \dot{\beta})^{2} = a\ddot{\alpha} + b(\dot{\alpha} + \dot{\beta})^{2}, a = -L_{1}, b = -L_{2}.$

$\square$

**Commentaire du correcteur.** La difficulté n'est pas calculatoire mais logique : justifier **pourquoi**
les trois bases coïncident en $\alpha = \beta = 0$ (et pas simplement l'affirmer) avant de projeter terme à
terme. Une erreur fréquente est de ne mettre à zéro que $\alpha$ (en gardant $\vec{Y}_{2} /= \vec{Y}_{0}$), ce qui fait disparaître
à tort le second terme.

**Question 29**

**Stratégie.** Application numérique directe de la formule de Q28 avec les valeurs du tableau 1.

**Rédaction.** Avec $L_{1} = 0,6$ m, $L_{2} = 0,75$ m, $\dot{\alpha} = \dot{\beta} = 2 rad \cdot s^{-1}$, $\ddot{\alpha} = 4 rad \cdot s^{-2}$ :

$\vec{\Gamma}(B \in 2/0) \cdot \vec{Y}_{0} = -0,6 \times 4 - 0,75 \times (2 + 2)^{2} = -2,4 - 0,75 \times 16 = -2,4 - 12 = -14,4 m \cdot s^{-2} .$

En valeur absolue, l'accélération du point $B$ (donc du préhenseur et des bouteilles qu'il porte) atteint
$14,4 m \cdot s^{-2}$ suivant $\vec{Y}_{0}$, à comparer à la limite de $10 m \cdot s^{-2}$ garantissant la bonne saisie. Puisque
$14,4 > 10$,
$14,4 m \cdot s^{-2} > 10 m \cdot s^{-2}.$

L'exigence **1.1.1** (« les bouteilles ne doivent pas tomber ») n'est **pas** respectée dans cette
configuration.

$\square$

**Commentaire du correcteur.** Le calcul ne suffit pas : il faut explicitement relier le nombre trouvé
à l'exigence du diagramme (annexe 2, exigence **1.1.1**) et conclure par un verdict net (respectée /
non respectée), pas seulement énoncer la valeur numérique. Le dépassement est net ( $44 \%$ au-dessus
de la limite) : ce n'est pas un cas limite discutable. Noter que $\ddot{\beta}$ n'intervient pas dans le résultat
de Q28 : le fournir dans le tableau 1 est une donnée de contexte pour d'autres mouvements, pas un
piège de cette question précise.
## Partie V — Validation des contraintes sur l'axe linéaire

$\vec{Z}_{0}$
$B 10 m \cdot s^{-2}$
$\vec{\Gamma}_{B}$

$Z_{G} = 200$ **mm**

$G$
$X_{G} = 100$ **mm**

$\vec{X}_{0}$

**Figure 9** – Repère pour la partie V : $B$ (extrémité fixe du vérin, tableau 2), $G$ le centre de gravité de
$--\rightarrow$
l'ensemble $E$ = 4 bouteilles + pantographe, $BG = X_{G}\vec{X}_{0}-Z_{G}\vec{Z}_{0}$. Tout l'ensemble est en translation
suivant $\vec{Y}_{0}$ (perpendiculaire au plan de la figure), à l'accélération $\Gamma_{B} = 10 m \cdot s^{-2}$.

**Question 30**

**Stratégie.** La bouteille $b_{1}$ est un solide indéformable en pure translation par rapport à 0 (liaison
encastrement avec le pantographe, hypothèse de la partie) : tous ses points ont la même accélération,
celle de son centre de gravité.

**Rédaction.** La résultante dynamique d'un solide vaut, par définition, $\vec{R}_{D}(S/0) = m\vec{\Gamma}(G_{S}/0)$, où
$G_{S}$ est le centre de gravité de $S$. Avec $\vec{\Gamma}(G_{b1}/0) = -\Gamma_{B} \vec{Y}_{0}$ (convention de l'énoncé, hypothèse de la
partie) :
$-----\rightarrow$
$R_{D} b_{1}/0 = -m_{b} \Gamma_{B} \vec{Y}_{0}.$

$\square$

**Commentaire du correcteur.** Ne pas confondre résultante dynamique et poids : ici on demande
l'effet de l'accélération, pas de la pesanteur (qui n'intervient pas dans cette question). La translation
pure est ce qui autorise à remplacer l'accélération de chaque point par celle du centre de gravité : le
rappeler explicitement évite de devoir répéter l'argument plus loin.

**Question 31**

**Stratégie.** $B_{tot}$ (les $4$ bouteilles, rigidement liées entre elles via le pantographe) est, comme $b_{1}$, en
translation pure par rapport à $0$. Le théorème général — non l'argument d'alignement — s'applique :
pour tout solide en translation, le moment cinétique (et donc le moment dynamique) calculé en son
propre centre d'inertie est nul, quelle que soit la répartition géométrique des masses.

$---\rightarrow$
**Rédaction.** Notons $G_{b}$ le centre d'inertie de l'ensemble $B_{tot}$. Par définition, $\sum_{i}G_{b}M_{i} dm_{i} = \vec{0}$.

Le moment cinétique de $B_{tot}$ en $G_{b}$ s'écrit, puisque tous les points ont la même vitesse $\vec{V} (G_{b}/0)$
(translation) :

$---\rightarrow \Bigl( ---\rightarrow \Bigr)$
$\vec{\sigma}_{G_{b}}(B_{tot}/0) = \sum_{i}G_{b}M_{i} \wedge dm_{i} \vec{V} (M_{i}/0) = \sum_{i}G_{b}M_{i} dm_{i} \wedge \vec{V} (G_{b}/0) = \vec{0}.$

Ce résultat est vrai à chaque instant, donc sa dérivée temporelle (le moment dynamique) l'est aussi :

$-------\rightarrow$
$\delta_{G_{b}} B_{tot}/0 = \frac{d}{dt}\vec{\sigma}_{G_{b}}(B_{tot}/0) = \vec{0}.$

$\square$

**Commentaire du correcteur.** L'erreur classique est de croire qu'il faut, comme en Q28, invoquer
un alignement particulier des points avec la direction de l'accélération : ce n'est pas nécessaire ici,
$---\rightarrow$
car $G_{b}$ est le centre d'inertie du système considéré — la nullité de $\sum G_{b}M_{i}dm_{i}$ est une identité, pas
une coïncidence géométrique. C'est ce théorème général (moment nul au centre d'inertie pour un
solide en translation) qui légitime la formule donnée par l'énoncé pour l'ensemble $E$ au point $G$.

**Question 32**

**Stratégie.** On transporte le torseur dynamique de $E$ depuis $G$ (où il est donné, moment nul) vers
$--\rightarrow$
$B$, à l'aide de la formule de transport des torseurs : $\vec{\delta}_{B} = \vec{\delta}_{G} + BG \wedge \vec{R}_{D}$.

$--\rightarrow$
**Rédaction.** D'après le tableau 2, $BG = X_{G} \vec{X}_{0} - Z_{G} \vec{Z}_{0}$ ( $G$ est décalé de $X_{G}$ horizontalement et
situé $Z_{G}$ plus bas que $B$). Avec $\vec{R}_{D}(E/0) = -(4m_{b} + m_{p})\Gamma_{B} \vec{Y}_{0}$ (donné) et $\vec{\delta}_{G}(E/0) = \vec{0}$ (donné) :

$\vec{\delta}_{B}(E/0) = -B-\rightarrow G \wedge \vec{R}_{D}(E/0) = \bigl(X_{G}\vec{X}_{0} - Z_{G}\vec{Z}_{0}\bigr) \wedge \bigl[-(4m_{b} + m_{p})\Gamma_{B} \vec{Y}_{0}\bigr].$

En développant, avec $\vec{X}_{0} \wedge \vec{Y}_{0} = \vec{Z}_{0}$ et $\vec{Z}_{0} \wedge \vec{Y}_{0} = -\vec{X}_{0}$ :

$\Bigl\{ -----\rightarrow \Bigr\}$
$\bigl( \bigr) R_{D} E/0$
$\vec{\delta}_{B}(E/0) = -(4m_{b} + m_{p})\Gamma_{B} Z_{G} \vec{X}_{0} + X_{G} \vec{Z}_{0} ,$ au point $B.$
$\vec{\delta}_{B}(E/0)$

$\square$

**Commentaire du correcteur.** La formule de transport des torseurs s'applique sans restriction
dès que l'on connaît le moment en un point (ici $G$, où il est donné nul) : nul besoin de repartir de
la définition intégrale. L'erreur de signe sur $\vec{Z}_{0} \wedge \vec{Y}_{0} = -\vec{X}_{0}$ (et non $+\vec{X}_{0}$) est le piège principal; elle
inverserait le signe de la composante en $\vec{X}_{0}$ du moment.

**Question 33**

**Stratégie.** Application numérique de Q32, puis comparaison des deux composantes obtenues aux
moments admissibles de l'annexe 4.

**Rédaction.** Avec $m_{b} = 0,1$ kg, $m_{p} = 2$ kg (donc $4m_{b}+m_{p} = 2,4$ kg), $\Gamma_{B} = 10 m \cdot s^{-2}$, $X_{G} = 0,1$ m,
$Z_{G} = 0,2$ m :

$\vec{\delta}_{B}(E/0) = -2,4 \times 10 \times \bigl(0,2\vec{X}_{0} + 0,1\vec{Z}_{0}\bigr) = -4,8\vec{X}_{0} - 2,4\vec{Z}_{0} (N \cdot m).$

Le moment dynamique en $B$ n'a **aucune composante suivant** $\vec{Y}_{0}$ (l'axe du vérin, c'est-à-dire
l'axe de torsion) : la résultante $\vec{R}_{D}(E/0)$, colinéaire à $\vec{Y}_{0}$, ne peut produire de moment que dans le
plan $(\vec{X}_{0},\vec{Z}_{0})$, perpendiculaire à elle. Le moment se répartit donc en deux flexions, l'une de $4,8$ N $\cdot$ m
(suivant $\vec{X}_{0}$), l'autre de $2,4$ N $\cdot$ m (suivant $\vec{Z}_{0}$), et aucune torsion.

L'annexe 4 donne trois moments admissibles : $M_{a} = 4,9$ N $\cdot$ m (torsion autour de l'axe du vérin,
illustrée en enroulement autour de la tige), $M_{b} = 6,8$ N $\cdot$ m et $M_{c} = 11,7$ N $\cdot$ m (flexions dans les deux
plans perpendiculaires à la tige, illustrées par un bras de levier $L$). Ici la torsion est nulle (largement
sous $M_{a}$), et les deux flexions calculées, $4,8$ et $2,4$ N $\cdot$ m, sont **toutes deux inférieures à la plus**
**contraignante des deux limites de flexion**, $M_{b} = 6,8$ N $\cdot$ m — et a fortiori à $M_{c} = 11,7$ N $\cdot$ m. Le
résultat ne dépend donc pas de l'appariement exact entre $\{\vec{X}_{0},\vec{Z}_{0}\}$ et $\{M_{b},M_{c}\}$ :

$4,8 < 6,8 N \cdot m , 2,4 < 6,8 N \cdot m.$

Le vérin supporte les moments dynamiques dus aux accélérations : l'exigence **1.3.4** est
respectée.

$\square$

**Commentaire du correcteur.** La question exige de nommer les trois moments de l'annexe 4 et
de justifier lequel est comparé à quoi (torsion nulle, deux flexions modérées) : un simple « c'est bon
» sans confrontation aux trois valeurs $M_{a},M_{b},M_{c}$ ne convainc pas. Remarquer que la composante
suivant $\vec{Y}_{0}$ est structurellement nulle (résultante et bras de levier dans des directions perpendiculaires)
évite d'avoir à choisir arbitrairement un appariement d'axes : la marge est confortable ( $30$ à $65\%$
sous la limite $M_{b}$) quelle que soit la convention retenue par le constructeur pour $M_{b}$ et $M_{c}$.
## Partie VI — Contrôle de la position de sortie du vérin pour adapter
## l'entraxe

Lecture du schéma-bloc (figure 24). Le point de prélèvement du retour $k_{cod}$ est placé juste après le
bloc $1/p$, donc sur $\Theta_{m}(p)$ : le codeur mesure directement l'angle de l'arbre moteur, avant le réducteur
( $N_{m}(p) = k_{cod} \Theta_{m}(p)$), et non l'angle réduit $\Theta_{r}(p)$. C'est ce choix de branchement qui explique que
$k_{r}$ intervienne dans l'expression de $k_{t}$ (Q34) : sans cette lecture attentive du schéma, on omet $k_{r}$.

**Question 34**

**Stratégie.** $k_{t}$ est un simple gain placé sur l'entrée de référence, avant le comparateur : sa fonction
ne peut être que de convertir $\lambda_{c}(p)$ (en mètres) dans l'unité du retour $N_{m}(p)$ (en points de codeur),
pour que $\epsilon(p) = N_{c}(p) - N_{m}(p)$ soit une différence homogène.

**Rédaction. Fonction de** $k_{t}$**.** C'est un gain de mise à l'échelle de la consigne (parfois appelé «
bloc de retour unitaire ») : il transpose la consigne de position du vérin $\lambda_{c}$ dans l'unité « points de
codeur » du retour $N_{m}$, afin que la comparaison $N_{c} - N_{m}$ soit un écart de même nature de part et
d'autre, et que $\epsilon = 0$ corresponde exactement à $\lambda = \lambda_{c}$ (et non à un décalage constant arbitraire).
Puisque le codeur mesure $\Theta_{m}$ ( $N_{m} = k_{cod} \Theta_{m}$), et que $\lambda = k_{ve} \Theta_{r} = k_{ve} k_{r} \Theta_{m}$ (réducteur puis
vis, cf. Q49), on a $\Theta_{m} = \lambda/(k_{ve}k_{r})$. Pour que $N_{c} = k_{t}\lambda_{c}$ coïncide avec $N_{m}$ lorsque $\lambda = \lambda_{c}$ :

$k_{t}\lambda_{c} = k_{cod} \frac{\lambda_{c}}{k_{ve}k_{r}} =\Rightarrow k_{t} = \frac{k_{cod}}{k_{r} k_{ve}}.$

$\square$

**Commentaire du correcteur.** Une réponse purement qualitative (« il adapte les unités ») ne
suffit pas : il faut établir la relation numérique en repartant du point exact où le codeur prélève sa
mesure. C'est précisément parce que le retour est pris sur $\Theta_{m}$ (et non sur $\Theta_{r}$ ou $\lambda$) que $k_{r}$ apparaît
dans $k_{t}$ : une lecture rapide du schéma, qui placerait le retour après le réducteur, ferait disparaître
$k_{r}$ de la formule et serait sanctionnée par une incohérence avec la question suivante.

**Question 35**

**Stratégie.** Chaque gain se déduit de la définition physique du composant : plage de sortie divisée
par plage d'entrée pour le hacheur, pas de vis divisé par un tour complet pour le système vis-écrou,
résolution angulaire pour le codeur absolu.

**Rédaction.** Hacheur $k_{h}$. La sortie varie de $-U$ à $+U$ (soit une plage $2U$) pour une entrée codée
sur $n_{b} = 10$ bits (soit $2^{n_{b}}$ valeurs distinctes sur toute la plage) :

$k_{h} = \frac{2U}{2^{n_{b}}} (V \cdot pt^{-1}).$

Vis-écrou $k_{ve}$. Un tour complet ( $2\pi$ rad) avance la vis d'un pas $p_{vis}$ :

$k_{ve} = \frac{p_{vis}}{2\pi} (m \cdot rad^{-1}).$

Codeur absolu $k_{cod}$. Un codeur absolu à $n_{p}$ pistes code $2^{np}$ positions distinctes sur un tour complet
( $2\pi$ rad) :
$k_{cod} = \frac{2^{np}}{2\pi} (pt \cdot rad^{-1}).$

$\square$

**Commentaire du correcteur.** Le piège de $k_{h}$ est de diviser par $2^{n_{b}} - 1$ au lieu de $2^{n_{b}}$ (nombre
de valeurs codées sur $n_{b}$ bits) : l'écart est négligeable numériquement mais l'expression littérale
attendue est $2U/2^{n_{b}}$. Pour $k_{cod}$, ne pas confondre « $n_{p}$ pistes » avec « $n_{p}$ bits par piste » : un codeur
absolu à $n_{p}$ pistes binaires code exactement $2^{np}$ positions, pas $n_{p}$.

**Question 36**

**Stratégie.** Un incrément du codeur correspond à une rotation minimale de $1/k_{cod}$ (rad) de l'arbre
moteur; on la propage à travers le réducteur puis le système vis-écrou pour obtenir le déplacement
linéaire correspondant.

**Rédaction.** Un point de codeur correspond à $\Delta\Theta_{m} = 1/k_{cod}$ (rad) sur l'arbre moteur, donc à
$\Delta\Theta_{r} = k_{r} \Delta\Theta_{m} = k_{r}/k_{cod}$ (rad) sur l'arbre de la vis, donc à un déplacement

$p_{\lambda} = k_{ve} \Delta\Theta_{r} = \frac{k_{ve} k_{r}}{k_{cod}} = \frac{p_{vis}}{2\pi} \cdot \frac{k_{r}}{2^{np}/(2\pi)} = \frac{p_{vis} k_{r}}{2^{np}}.$

Application numérique : $p_{vis} = 8 \cdot 10^{-3}$ m, $k_{r} = 1/3$, $n_{p} = 10$ ( $2^{10} = 1024$) :

$\frac{1}{3}$
$p_{\lambda} = \frac{8 \cdot 10^{-3} \times}{1024} = \frac{2,667 \cdot 10^{-3}}{1024} \simeq 2,6 \mu m.$

$\square$

**Commentaire du correcteur.** La précision de mesure théorique combine tous les étages entre le
codeur et le déplacement final ( $k_{r}$ et $k_{ve}$, pas seulement l'un des deux) : c'est un contrôle a posteriori
que $2,6 \mu$ m est cohérent avec la dispersion du vérin donnée en annexe 4 ( $0,1$ mm ou moins) — la
résolution du codeur n'est donc pas le facteur limitant de la précision globale du système.

**Question 37**

**Stratégie.** On compare le comportement d'un codeur absolu à celui d'un codeur incrémental lors
d'une coupure d'alimentation ou d'une remise sous tension.

**Rédaction.** Un codeur incrémental ne délivre que des impulsions de déplacement relatif : il perd
toute information de position à la coupure de l'alimentation, et il faut, à chaque remise en service,
exécuter une phase de « prise d'origine » (recherche d'une butée ou d'un capteur de référence) avant
de pouvoir asservir la position. Un codeur absolu associe un code binaire unique à chaque position
sur un tour : la position réelle du vérin est connue immédiatement à la mise sous tension, sans
mouvement préalable.
position connue dès la mise sous tension.

Le codeur absolu supprime la phase de prise d'origine après coupure secteur : gain de
temps de cycle et sécurité (position toujours connue).

$\square$

**Commentaire du correcteur.** L'argument attendu porte sur la disponibilité immédiate de la
position après coupure, pas seulement sur une plus grande précision (un codeur incrémental de
même résolution serait tout aussi précis). Sur une machine de production en cadence, chaque prise
d'origine évitée est un gain direct de cadence — lien à faire avec l'exigence **1.3** du cahier des charges.

$C_{r}(p)$
$U_{m}(p) I(p) C_{em}$
$- \frac{1}{R} k_{t}^{MCC} - \frac{1}{Jp} \Omega_{m}(p)$

$k_{e}$
$E(p) = k_{e} \Omega_{m}(p)$

**Figure 10** – Question 38 : schéma-bloc développé de la MCC (inductance négligée). Boucle interne
de force contre-électromotrice $E(p) = k_{e}\Omega_{m}(p)$ soustraite à $U_{m}\left(p\right)$; le couple résistant $C_{r}(p\right)$ agit
en soustraction sur le couple électromagnétique $C_{em}(p) = k_{t}^{MCC}I p$ avant l'intégrateur $1/(Jp$ . On
note $k_{t}^{MCC}$ la constante de couple de la MCC pour la distinguer du gain $k_{t}$ de la figure 24 (même
symbole $k_{t}$ dans l'énoncé, deux grandeurs différentes).

**Question 38**

**Stratégie.** On traduit directement les quatre équations données (avec $L = 0$) en un enchaînement
de blocs : loi des mailles électrique, couple électromagnétique proportionnel au courant, force contreélectromotrice proportionnelle à la vitesse, et théorème du moment cinétique sur l'arbre moteur.

**Rédaction.** En transformée de Laplace, conditions initiales nulles, et avec $L = 0$ :

$U_{m}(p) = RI(p) + E(p), C_{em}(p) = k_{t}^{MCC} I(p),$

$E(p) = k_{e} \Omega_{m}(p), Jp\Omega_{m}(p) = C_{em}(p) - C_{r}(p).$

Ces quatre relations se lisent directement comme le schéma-bloc de la figure ci-dessus : la tension
d'entrée $U_{m}(p)$ subit une rétroaction interne de $E(p) = k_{e}\Omega_{m}(p)$ avant le gain $1/R$ (donnant $I(p)$),
puis le gain $k_{t}^{MCC}$ (donnant $C_{em}(p)$), puis une soustraction du couple résistant $C_{r}(p)$, puis l'intégrateur $1/(Jp)$ donnant $\Omega_{m}(p)$. C'est exactement ce schéma qui, une fois réduit, prend la forme imposée
de la figure 25. $\square$

**Commentaire du correcteur.** La seule vraie difficulté est de na pas oublier la boucle interne
de f.c.é.m. : $E(p)$ doit être soustraite à $U_{m}(p)$ (et non ajoutée), sans quoi le système obtenu est
instable en boucle fermée (rétroaction positive). Le symbole $k_{t}$ utilisé par l'énoncé pour la constante
de couple de la MCC est le même symbole que celui du bloc de tête de la figure 24 : il s'agit de deux
grandeurs physiquement distinctes qui portent malencontreusement la même lettre — le signaler
explicitement évite toute confusion dans les questions suivantes.

**Question 39**

**Stratégie.** On réduit algébriquement le schéma de Q38 : on élimine $I(p)$ et $E(p)$ entre les quatre
équations pour faire apparaître $\Omega_{m}(p)$ en fonction de $U_{m}(p)$ et $C_{r}(p)$ seuls, sous la forme imposée
par la figure 25.

**Rédaction.** De $U_{m} = RI +E$ on tire $I = (U_{m} -k_{e}\Omega_{m})/R$, d'où $C_{em} = k_{t}^{MCC}(U_{m} -k_{e}\Omega_{m})/R$. En
reportant dans $Jp\Omega_{m} = C_{em} - C_{r}$ :

$M^{CC} M^{CC} \Bigl( M^{CC} \Bigr) M^{CC}$
$Jp\Omega_{m} = \frac{k_{t}}{R}U_{m} - \frac{k_{t} k_{e}}{R}\Omega_{m} - C_{r} =\Rightarrow Jp + \frac{k_{t} k_{e}}{R} \Omega_{m}(p) = \frac{k_{t}}{R}U_{m}(p) - C_{r}(p).$

En factorisant par $k_{t}^{MCC}k_{e}/R$ :

$1/k_{e} R 1/k_{e}$
$\Omega_{m}(p) = U_{m}(p) - M_{CC} \cdot C_{r}(p),$
$1 + \frac{RJ}{k^{MCC}k e}_{t} p \{_{H}\}_{1}\{_{(p)}\} 1 + \frac{RJ}{k^{MCC}k e}_{t} p$
$k_{t}$

$\{ H\}_{2}\{_{(p)} \} \{ H\}_{2}\{_{(p)} \}$

ce qui correspond bien à $\Omega_{m}(p) = H_{2}(p)\bigl[U_{m}(p) - H_{1}(p)C_{r}(p)\bigr]$ (figure 25), avec

$R$
$H_{1}(p) = M_{CC} , H_{2}(p) = \frac{1/k_{e}}{1 + \tau_{2} p}, \tau_{2} = \tau_{m} = \frac{RJ}{k^{MCC}k e}.$
$k_{t} t$

$\square$

**Commentaire du correcteur.** Le résultat $\tau_{2} = RJ/(k_{t}^{MCC}k_{e})$ est précisément la « constante de
temps mécanique » $\tau_{m}$ donnée dans les tableaux de l'annexe 5 (ligne 15) : c'est un excellent moyen de
vérifier son calcul par cohérence dimensionnelle et par comparaison à un ordre de grandeur catalogue
(quelques ms à quelques dizaines de ms). $H_{1}(p)$ est une constante pure, sans dynamique : le couple
résistant agit instantanément (au sens de ce modèle sans inductance) sur la vitesse, via un simple
gain $R/k_{t}^{MCC}$.

**Question 40**

**Stratégie.** On compte les intégrateurs purs présents dans la chaîne directe hors correcteur : il y
en a un ( $1/p$, intégration de $\Omega_{m}$ en $\Theta_{m}$). Un correcteur P n'en ajoute aucun; un correcteur PI en
ajoute un.

**Rédaction.** Avec le correcteur P ( $C_{P}(p) = K_{p}$) : le système est de classe 1 (un seul intégrateur en
boucle ouverte). L'erreur statique (réponse à un échelon de position) est donc **nulle**, mais l'erreur
de traînage (réponse à une rampe de position) est **non nulle** (finie).
Avec le correcteur PI ( $C_{PI}(p) = K_{c}(1+T_{i}p)/(T_{i}p)$) : le terme $1/(T_{i}p)$ ajoute un second intégrateur, portant le système en classe 2. L'erreur statique et l'erreur de traînage sont alors toutes deux
**nulles**.

P : erreur statique nulle, erreur de traînage non nulle. PI : les deux erreurs sont nulles.

$\square$

**Commentaire du correcteur.** L'énoncé demande explicitement de répondre sans calcul : c'est le
comptage des intégrateurs en boucle ouverte (classe du système) qui donne la réponse, pas le calcul
détaillé du gain d'erreur. C'est ce résultat qui motive le choix du correcteur PI annoncé juste après :
sans lui, l'adaptation d'entraxe présenterait un écart de traînage permanent, contraire à l'exigence
**1.3.2**.

**Question 41**

**Stratégie.** On établit la FTBO en multipliant tous les blocs de la chaîne directe, depuis $\epsilon(p)$
jusqu'au retour $N_{m}(p)$ (donc en incluant $k_{cod}$, prélevé sur $\Theta_{m}(p)$, mais sans $k_{r}$ ni $k_{ve}$ qui sont en
aval du point de mesure).

**Rédaction.** D'après la figure 26,

$H_{BO}(p) = C_{PI}(p)\cdot k_{h}\cdot H_{2}(p)\cdot\frac{1}{p}\cdot k_{cod} = \frac{K_{c}(1 + T_{i}p)}{T_{i}p}\cdot k_{h}\cdot\frac{K_{2}}{1 + \tau_{2}p}\cdot\frac{1}{p}\cdot k_{cod} = \frac{K_{c} k_{h} K_{2} k_{cod}}{T_{i}}\cdot\frac{1 + T_{i}p}{p^{2}(1 + \tau_{2}p)}.$

Par identification avec la forme imposée $H_{BO}(p) = K \frac{1 + Tp}{p^{2}(1 + \tau p)}$ :

$K = \frac{K_{c} k_{h} K_{2} k_{cod}}{T_{i}} , T = T_{i} , \tau = \tau_{2} (= \tau_{m}).$

$\square$

**Commentaire du correcteur.** Il faut justifier que $k_{r}$ et $k_{ve}$ ne figurent pas dans $H_{BO}$ : le retour
$k_{cod}$ est prélevé sur $\Theta_{m}(p)$, avant ces deux blocs (cf. la remarque de lecture en tête de partie), qui
n'interviennent donc que dans la relation $\lambda(p)/\Theta_{m}\left(p)$ finale, hors de la boucle. Le facteur $p^{2}$ (deux
intégrateurs : le $1/p$ physique de la MCC et le $1/ T_{i}p)$ du correcteur PI) est la structure clé de la
question 42.

**Question 42**

**Stratégie.** Sur un diagramme de Bode de $H_{BO}(p) = K(1+Tp)/[p^{2}(1+\tau p)]$, la présence du terme
$p^{2}$ impose une phase de $-180^{\circ}$ et une pente de $-40$ dB/décade en basses fréquences; le zéro ( $1+Tp$)
et le pôle ( $1+\tau p$) modifient ensuite pente et phase à partir de leurs pulsations de coupure respectives
$1/T$ et $1/\tau$. L'ordre dans lequel ces deux coupures apparaissent (donc la comparaison $T$ vs. $\tau$) se lit
directement sur l'allure du diagramme de gain.

**Rédaction.** Méthode de lecture. Si la pente passe de $-40$ à $-20$ dB/décade avant de revenir à
$-40$ dB/décade, la coupure du **zéro** ( $1/T$) est rencontrée **avant** celle du **pôle** ( $1/\tau$) : cela signifie
$1/T < 1/\tau$, donc $T > \tau$ . Dans ce cas seulement, la phase — partie de $-180^{\circ}$ — peut remonter
au-dessus de $-180^{\circ}$ avant le croisement à $0$ dB, ce qui est la condition nécessaire pour qu'une marge
de phase positive existe. Si au contraire la pente passe d'abord à $-60$ dB/décade (pôle avant zéro,
$T < \tau$), la phase s'enfonce sous $-180^{\circ}$ sans possibilité de remonter avant le zéro : la marge de
phase, si le gain a déjà franchi $0$ dB à ce stade, est **non définie** (ou négative). Le cas limite $T = \tau$
correspond à une simplification pôle-zéro : $H_{BO}(p)$ se réduit alors à $K/p^{2}$ (double intégrateur pur),
de phase constante $-180^{\circ}$ à toute fréquence : la marge de phase est alors nulle, situation marginale
à exclure.

$-90 log_{10} \omega$

$-135 \circ$
$T > \tau$ : la phase remonte au-dessus de $-180$

$-180$

$T < \tau$ : la phase reste sous $-180^{\circ}$

**Figure 11** – Allure qualitative de la phase de $H_{BO}$ selon l'ordre des coupures : si le zéro ( $1/T$)
précède le pôle ( $1/\tau$), la phase remonte au-dessus de $-180^{\circ}$ (courbe pleine), ce qui autorise une
marge de phase positive; dans le cas inverse (courbe pointillée), la phase reste sous $-180^{\circ}$.

Le critère de choix, donné par l'exigence **1.3.3** de l'annexe 2, est

marge de phase $\geq 20^{\circ}$ et marge de gain $\geq 10 dB.$

Seules la ou les configurations tracées dans le document réponse qui présentent $T > \tau$ **et** qui
satisfont numériquement ces deux seuils (lus respectivement à la fréquence de croisement à $0$ dB et
à la fréquence de croisement à $-180^{\circ}$) doivent être conservées. $\square$

**Commentaire du correcteur.** Point de méthode, sujet non joint. Le document réponse (24 pages,
non reproduit dans le sujet transmis pour cette copie) porte les diagrammes de Bode numérotés sur
lesquels $T$, $\tau$, marge de phase et marge de gain doivent être lus directement — cette copie ne peut
donc pas désigner la configuration numérotée à retenir, faute de disposer de ces tracés. La méthode
ci-dessus (ordre des ruptures de pente, lecture des marges aux points de croisement, confrontation
aux seuils de l'exigence **1.3.3**) est en revanche celle qu'il faut appliquer sur chacun des diagrammes
fournis : identifier $T$ et $\tau$ par la position des cassures, écarter toute configuration avec $T \leq \tau$, puis
ne garder que celles où les deux marges lues respectent les seuils. Piège fréquent : lire une marge de
phase « à vue » sans repérer précisément la fréquence de croisement à $0$ dB sur l'axe des gains.

**Question 43**

**Stratégie.** On confronte directement les trois exigences aux deux courbes de la figure 28 (réponses
simulées à une consigne trapézoïdale de vitesse, correcteur PI retenu).

**Rédaction.** Précision (1.3.2). La courbe de position converge exactement vers la valeur de
consigne ( $0,70$ m) sans écart résiduel visible en régime permanent : l'écart statique est nul. Comme
la consigne de vitesse revient elle-même à $0$ après le palier (profil trapézoïdal, figure 27), il n'y a pas
de rampe de position pure à suivre indéfiniment sur ce profil précis, mais la structure de classe 2
établie en Q40 garantit, plus généralement, une erreur de traînage nulle sur toute pente de consigne
rencontrée pendant la phase utile.

Précision (1.3.2) : satisfaite.

Rapidité (1.3.1). La courbe de position atteint la bande à $5\%$ autour de $0,70$ m (soit
$[0,665; 0,735]$ m) après un léger dépassement, et s'y stabilise avant $t = 2$ s.

Rapidité (1.3.1) : satisfaite.

Stabilisation dans la bande des $5\%$ avant $2$ s.

Stabilité (1.3.3). La courbe de vitesse présente un dépassement net (pic proche de $0,85 m \cdot s^{-1}$
pour une consigne de $0,70 m \cdot s^{-1}$) suivi d'une oscillation amortie (un dépassement négatif visible
avant retour à $0$) : la réponse est **oscillatoire mais bornée et amortie**, elle converge sans diverger.

Stabilité (1.3.3) : satisfaite.

Oscillations amorties, pas de divergence, malgré un dépassement marqué qui traduit une
marge de phase modeste.

$\square$

**Commentaire du correcteur.** Les trois exigences sont satisfaites par la configuration retenue à
l'issue de Q42, mais le dépassement de vitesse visible sur la figure 28 n'est pas gratuit : il signale que
la marge de phase retenue est proche du seuil minimal de $20^{\circ}$ plutôt que confortablement au-dessus.
Une réponse qui se contenterait de dire « ça converge donc c'est stable » sans commenter l'amplitude
du dépassement passerait à côté de la nuance attendue entre stable (au sens du critère du cahier des
charges) et bien amorti.

## Partie VII — Validation des capacités du moteur d'axe linéaire

$1_{5}\dot{\lambda} 2_{5}\dot{\lambda} 3_{5}\dot{\lambda} 4_{5}\dot{\lambda}$
extr. fixe $\dot{\lambda}$

$b_{1} b_{2} b_{3} b_{4}$

**Figure 12** – Question 44 : le pantographe étant un empilement de $5$ losanges identiques (annexe 1),
chaque nœud $i$ se déplace, par rapport à l'extrémité fixe, à la vitesse $(i/5)\dot{\lambda}$; la bouteille $b_{i}$, encastrée
au nœud $i$, a donc la même vitesse.

**Question 44**

**Stratégie.** Le pantographe est un empilement de $5$ losanges identiques (annexe 1, partie I) : chaque
nœud se déplace proportionnellement à sa position dans la chaîne. L'énoncé donne directement
$V_{b1} = \dot{\lambda}/5$ (nœud $1$) : par la même proportionnalité, le nœud $i$ se déplace à $(i/5)\dot{\lambda}$.

**Rédaction.** Chaque losange du pantographe avance le nœud suivant d'un cran identique lorsque
l'extrémité mobile avance de $\dot{\lambda}$ : la distance parcourue par le nœud $i$ (donc par la bouteille $b_{i}$, en
liaison encastrement avec ce nœud) est une fraction $i/5$ de celle de l'extrémité mobile ( $i = 5$). Avec
$V_{b1} = \dot{\lambda}/5$ donné :

$\dot \dot \dot \dot$
$V_{b1} = \frac{\lambda}{5}, V_{b2} = \frac{2\lambda}{5}, V_{b3} = \frac{3\lambda}{5}, V_{b4} = \frac{4\lambda}{5}.$

$\square$

**Commentaire du correcteur.** Le résultat s'appuie explicitement sur la structure géométrique
du pantographe établie en partie I ( $D = 5E$) : il faut le rappeler, pas seulement généraliser $V_{b1} = \dot{\lambda}/5$
par analogie. Erreur fréquente : affecter la même vitesse $\dot{\lambda}/5$ aux quatre bouteilles, en oubliant que
chaque nœud successif du pantographe cumule une fraction croissante du déplacement total.

**Question 45**

**Stratégie.** $b_{1}$ est en translation pure (encastrement avec le pantographe) : son torseur cinématique
a une résultante nulle et un moment (uniforme sur tout le solide) égal à sa vitesse.

**Rédaction.**
$\left\{ \vec{\Omega}(b_{1}/0) = \vec{0} \right\}$
$\bigl\{V (b_{1}/0)\bigr\}_{G_{b1}} = \dot .$
$\left\{ \vec{V} (G_{b1} \in b_{1}/0) = \frac{\lambda}{5} \vec{Y}_{0} \right\}$

$\square$

**Commentaire du correcteur.** Préciser $\vec{\Omega}(b_{1}/0) = \vec{0}$ n'est pas accessoire : c'est cette nullité
qui autorise, dans les questions suivantes, à considérer le moment cinétique comme nul et l'énergie
cinétique comme un simple terme de translation $\frac{1}{2}mV^{2}$.

**Question 46**

**Stratégie.** Torseur cinétique = masse $\times$ vitesse du centre d'inertie pour la résultante, et $I_{G}(b_{1}) \cdot$
$\vec{\Omega}(b_{1}/0)$ pour le moment — nul ici car $\vec{\Omega} = \vec{0}$.

**Rédaction.**
$\left\{ \dot \right\}$
$\bigl\{ \bigr\} \vec{p}(b_{1}/0) = m_{b} \vec{V} (G_{b1}/0) = \frac{m_{b}\lambda}{5} \vec{Y}_{0}$
$C(b_{1}/0) G_{b1} = .$
$\left\{ \vec{\sigma}_{G_{b1}}(b_{1}/0) = \vec{0} \right\}$

$\square$

**Commentaire du correcteur.** Le moment cinétique est nul quel que soit l'opérateur d'inertie de
la bouteille (forme, répartition de masse) : c'est une conséquence directe de $\vec{\Omega}(b_{1}/0) = \vec{0}$, pas d'une
hypothèse de symétrie de la bouteille.

**Question 47**

**Stratégie.** L'énergie cinétique d'un solide est le comoment (demi-somme des produits croisés) de
ses torseurs cinématique et cinétique; le terme de rotation est nul ici.

**Rédaction.**
$\Bigl[ \Bigr] \Bigl( \dot \Bigr)^{2}$
$E_{c} b_{1}/0 = \frac{1}{2} \vec{p}(b_{1}/0) \cdot \vec{V} (G_{b1}/0) + \vec{\sigma}_{G_{b1}}(b_{1}/0) \cdot \vec{\Omega}(b_{1}/0) = \frac{1}{2} m_{b} \frac{\lambda}{5} + 0,$

soit
$\dot2$
$E_{c} b_{1}/0 = \frac{m_{b} \lambda}{50}.$

$\square$

**Commentaire du correcteur.** On retrouve directement $\frac{1}{2}m_{b}V_{b1}^{2}$ : c'est la formule usuelle de
l'énergie cinétique d'un point matériel (ou d'un solide en translation), à condition de l'avoir justifiée
par le comoment plutôt que de l'admettre sans justification — c'est cette justification qui prépare
la généralisation demandée en Q48.

**Question 48**

**Stratégie.** L'énergie cinétique est additive sur un système de solides disjoints : on somme les
quatre contributions du type de Q47, avec les vitesses de Q44.

**Rédaction.** Par additivité,
$E_{c} B_{tot}/0 = \sum_{i=1}^{4} \frac{1}{2}m_{b}V_{b_{i}} = \frac{1}{2}m_{b} \frac{\lambda}{5} + \frac{2\lambda}{5} + \frac{3\lambda}{5} + \frac{4\lambda}{5} = \frac{1}{2}m_{b} \frac{\lambda^{2}}{25} 1 + 4 + 9 + 16 .$
$2 \Bigl[\Bigl( \dot \Bigr)^{2} \Bigl( \dot \Bigr)^{2} \Bigl( \dot \Bigr)^{2} \Bigl( \dot \Bigr)^{2}\Bigr] \dot \bigl( \bigr)$

Avec $1 + 4 + 9 + 16 = 30$ :
$E_{c} B_{tot}/0 = \frac{1}{2} m_{b} \frac{30}{25} \dot{\lambda} = \frac{1}{2} \frac{6}{5}m_{b} \dot{\lambda} ,$
$2 \Bigl( \Bigr) 2$

d'où
$C = \frac{6}{5} m_{b} = 1,2m_{b}.$

$\square$

**Commentaire du correcteur.** L'erre $u_{2}$ r la plus fréquente est d'oublier d'élever chaque vitesse au
carré **avant** de sommer (calculer $\bigl(\sum i/5\bigr)$ au lieu de $\sum(i/5)^{2}$) : on obtiendrait alors $C = 2m_{b}$ au
lieu de $1,2m_{b}$, un facteur d'erreur significatif qui se propagerait jusqu'au choix du moteur en Q58.

**Question 49**

**Stratégie.** On enchaîne le réducteur ( $\omega_{7} = k_{r}\omega_{m}$) puis le système vis-écrou ( $\dot{\lambda} = (p_{vis}/2\pi)\omega_{7}$, cf.
Q35).

**Rédaction.**
$\dot{\lambda} = \frac{p_{vis}}{2\pi} k_{r} \omega_{m}.$

$\square$

**Commentaire du correcteur.** C'est la même relation vis-écrou qu'en partie VI (Q35), appliquée
ici à la chaîne motoréducteur complète : facteur $k_{r}$ pour le réducteur, facteur $p_{vis}/(2\pi)$ pour la vis.
Un contrôle d'homogénéité (rad $\cdot s^{-1}\times$ m $\cdot$ ra $d^{-1} =$ m $\cdot s^{-1}$) sécurise l'écriture.

**Question 50**

**Stratégie.** On substitue $\dot{\lambda}$ (Q49) dans $E_{c} B_{tot}/0 = \frac{1}{2}C\dot{\lambda}^{2}$ (Q48).

**Rédaction.**
$E_{c} B_{tot}/0 = \frac{1}{2} C \frac{p_{vis} k_{r}}{2\pi} \omega_{m}.$
$\Bigl( \Bigr)^{2} 2$

$\square$

**Commentaire du correcteur.** Question de pure substitution : la difficulté est seulement de ne
pas oublier le carré sur l'ensemble du facteur $p_{vis}k_{r}/(2\pi)$.

**Question 51**

**Stratégie.** L'axe moteur + pignon (solide 6) tourne à la vitesse $\omega_{m}$ de l'arbre moteur lui-même :
énergie cinétique d'un solide en rotation pure autour de son axe.

**Rédaction.**
$E_{c} 6/0 = \frac{1}{2} J_{mot} \omega_{m}^{2}.$

$\square$

**Commentaire du correcteur.** Question de cours directe : l'énergie cinétique d'un solide en
rotation autour d'un axe fixe vaut $\frac{1}{2}J\omega^{2}$ avec $J$ le moment d'inertie par rapport à cet axe — ici
directement donné par le tableau 3.

**Question 52**

**Stratégie.** L'axe réducteur + vis (solide 7) tourne à la vitesse réduite $\omega_{7} = k_{r}\omega_{m}$.

**Rédaction.**
$E_{c} 7/0 = \frac{1}{2} J_{red} \omega_{7}^{2} = \frac{1}{2} J_{red} k_{r}^{2} \omega_{m}^{2}.$

$\square$

**Commentaire du correcteur.** Piège classique : écrire $\frac{1}{2}J_{red}\omega_{m}^{2}$ en oubliant le passage par le
réducteur — l'énergie cinétique d'un arbre situé en aval d'une réduction se ramène à $\omega_{m}$ par le carré
du rapport de réduction, pas par le rapport lui-même.

**Question 53**

**Stratégie.** L'écrou et l'extrémité mobile (solide 5, masse $m_{e}$) sont en translation à la vitesse $\dot{\lambda}$ de
Q49.

**Rédaction.**
$E_{c} 5/0 = \frac{1}{2} m_{e} \dot{\lambda} = \frac{1}{2} m_{e} \frac{p_{vis} k_{r}}{2\pi} \omega_{m}.$
$2 \Bigl( \Bigr)^{2} 2$

$\square$

**Commentaire du correcteur.** Même remarque qu'en Q50 : c'est un terme de translation pure
( $\frac{1}{2}mV^{2}$), avec $V = \dot{\lambda}$ exprimée en fonction de $\omega_{m}$ via Q49.

**Question 54**

**Stratégie.** On additionne les quatre contributions (Q50, Q51, Q52, Q53) — les ventouses étant
négligées — et on factorise par $\omega_{m}^{2}/2$.

**Rédaction.**
$E_{c} tot/0 = E_{c} B_{tot}/0 + E_{c} 6/0 + E_{c} 7/0 + E_{c} 5/0 = \frac{1}{2}\omega_{m} J_{mot} + k_{r}J_{red} + (C + m_{e}) \frac{p_{vis}k_{r}}{2\pi} ,$
$2 \Bigl[ 2 \Bigl( \Bigr)^{2}\Bigr]$

d'où, sous la forme $\frac{1}{2}J_{eq}\omega_{m}^{2}$ demandée,

$J_{eq} = J_{mot} + k_{r} J_{red} + (C + m_{e}) \frac{p_{vis} k_{r}}{2\pi} , C = 1,2m_{b} ($ Q48$).$
$2 \Bigl( \Bigr)^{2}$

$\square$

**Commentaire du correcteur.** $J_{eq}$ rassemble, ramenées à l'arbre moteur, les quatre inerties du
système : celle du moteur directement, celles du réducteur et de la charge linéaire (bouteilles + écrou)
toutes deux atténuées par $k_{r}^{2}$ ou $(p_{vis}k_{r}/2\pi)^{2}$ — c'est le mécanisme même par lequel un réducteur
et une vis « allègent » l'inertie vue par le moteur. L'énoncé donne ensuite une valeur numérique
fixée ( $J_{eq} = 15\cdot10^{-6} kg \cdot m^{2}$) pour la suite : elle n'a pas besoin d'être retrouvée à partir des masses,
seulement utilisée.

$\omega_{m} \omega_{7} = k_{r}\omega_{m} \dot{\lambda}$
Moteur $6$ réducteur $k_{r} 7$ vis $pvis 5$ ( $me$) vers $B_{tot}$

**Figure 13** – Chaîne cinématique de la partie VII (figure 30) : moteur (arbre $6$, inertie $J_{mot}$) $\rightarrow$
réducteur $k_{r} = 1/3 \rightarrow$ vis (arbre $7$, inertie $J_{red}$) $\rightarrow$ écrou/extrémité mobile (solide $5$, masse $m_{e}$) $\rightarrow$
pantographe et bouteilles $B_{tot}$.

**Question 55**

**Stratégie.** La force de frottement $f$ (direction $\vec{X}_{0}$, l'axe du vérin dans cette partie) s'oppose au
mouvement de l'extrémité mobile; la puissance du moteur est le produit de son couple par sa vitesse
de rotation.

**Rédaction.**
$P_{f} = -f \dot{\lambda} , P_{m} = C_{m} \omega_{m}.$

$\square$

**Commentaire du correcteur.** Le signe négatif de $P_{f}$ n'est pas optionnel : une force de frottement, par nature résistante, développe une puissance négative dès que le mouvement a lieu dans
le sens qu'elle contrarie — c'est ce signe qui, dans le théorème de l'énergie cinétique (Q56), fait
apparaître un terme additif positif au couple moteur nécessaire.

**Question 56**

**Stratégie.** On applique le théorème de l'énergie cinétique à l'ensemble des pièces en mouvement
(solides $5,6,7,B_{tot}$, ventouses négligées) : la dérivée de l'énergie cinétique totale égale la somme des
puissances des actions mécaniques extérieures et de liaison non parfaites (ici seulement le moteur et
le frottement, les liaisons étant par ailleurs parfaites).

**Rédaction.** D'après Q54, $E_{c} tot/0 = \frac{1}{2}J_{eq} \omega_{m}^{2}$. Le théorème de l'énergie cinétique donne

$\frac{d}{dt} \frac{1}{2}J_{eq} \omega_{m} = P_{m} + P_{f} =\Rightarrow J_{eq} \omega_{m} \dot{\omega}_{m} = C_{m} \omega_{m} - f \dot{\lambda}.$
$\Bigl( 2 \Bigr)$

En substituant $\dot{\lambda} = (p_{vis}k_{r}/2\pi)\omega_{m}$ (Q49) puis en divisant par $\omega_{m} /= 0$ :

$J_{eq} \dot{\omega}_{m} = C_{m} - f \cdot \frac{p_{vis} k_{r}}{2\pi} =\Rightarrow C_{m} = J_{eq} \dot{\omega}_{m} + f k_{r} \frac{p_{vis}}{2\pi}.$

$\square$

**Commentaire du correcteur.** La division par $\omega_{m}$ n'est licite que parce que l'on cherche une
relation valable en régime de mouvement établi ( $\omega_{m} /= 0$) : au repos strict ( $\omega_{m} = 0$, $\dot{\omega}_{m} /= 0$ à
l'instant initial du démarrage), il faudrait revenir à la forme non divisée. C'est un point que les
meilleures copies signalent explicitement, même si la formule finale — celle que l'énoncé donne
d'ailleurs directement — reste identique en pratique.

**Question 57**

**Stratégie.** La loi de vitesse en trapèze (figure 31) impose une accélération constante $\dot{\lambda}$ pendant
les phases de rampe; on en déduit $\dot{\omega}_{m}$ via Q49, puis $C_{m}$ via Q56.

**Rédaction.** Sur la figure 31, la vitesse $V_{em} = \dot{\lambda}$ croît linéairement de $0$ à $0,7 m \cdot s^{-1}$ entre $t = 0$
et $t = 0,5$ s :
$\ddot{\lambda} = \frac{0,7}{0,5} = 1,4 m \cdot s^{-2}$

(valeur identique en grandeur pour la décélération finale, $t \in [0,9; 1,4]$ s). D'après Q49, $\dot{\lambda} =$
$(p_{vis}k_{r}/2\pi)\omega_{m}$, donc en dérivant :
$\dot{\omega}_{m} = \frac{2\pi}{p_{vis} k_{r}} \ddot{\lambda} = \frac{2\pi \times 1,4}{8 \cdot 10^{-3} \times} = \frac{8,80}{2,667 \cdot 10^{-3}} \simeq 3,30 \cdot 10^{3} rad \cdot s^{-2}.$
$\frac{1}{3}$

D'où, avec $J_{eq} = 15 \cdot 10^{-6} kg \cdot m^{2}$ et $f = 10$ N :

$C_{m} = J_{eq} \dot{\omega}_{m} + f k_{r} \frac{p_{vis}}{2\pi} = 15 \cdot 10^{-6} \times 3,30 \cdot 10^{3} + 10 \times \frac{1}{3} \times \frac{8 \cdot 10^{-3}}{2\pi}$

$= 0,0495 + 0,00424 \simeq 0,0537 N \cdot m = 53,7 mN \cdot m.$
$\square$

**Commentaire du correcteur.** Le terme d'inertie ( $49,5$ mN $\cdot$ m) domine largement le terme de
frottement ( $4,2$ mN $\cdot$ m, environ $8\%$ du total) : c'est la forte accélération angulaire imposée par le
rapport de réduction serré ( $k_{r} = 1/3$) combinée au pas fin de la vis ( $8$ mm) qui explique cette
exigence de couple, pas le frottement. Une application numérique qui ne ferait apparaître qu'un seul
des deux termes serait incomplète; ne pas confondre non plus la rampe de $0,5$ s (figure 31) avec la
durée totale du cycle ( $1,4$ s).

**Question 58**

**Stratégie.** Deux conditions cumulatives doivent être vérifiées pour chacun des trois moteurs proposés : atteindre la vitesse maximale requise (palier à $0,7 m \cdot s^{-1}$), et délivrer, à cette vitesse, un
couple au moins égal à celui de Q57. On calcule d'abord la vitesse moteur requise, puis on compare
aux fiches de l'annexe 5.

**Rédaction.** Vitesse moteur requise. D'après Q49, au palier $\dot{\lambda} = 0,7 m \cdot s^{-1}$ :

$\omega_{m,max} = \frac{2\pi}{p_{vis} k_{r}} \dot{\lambda} = \frac{2\pi \times 0,7}{8 \cdot 10^{-3} \times} \simeq 1649 rad \cdot s^{-1} = 1649 \times \frac{60}{2\pi} \simeq 15750 tr \cdot min^{-1}.$
$\frac{1}{3}$

Critère de vitesse ( $n_{0}$, annexe 5). La série **3056** plafonne à $n_{0} \simeq 8800$– $8900 tr \cdot min^{-1}$ selon la
référence : **toutes ses déclinaisons sont éliminées**, incapables même d'atteindre à vide la vitesse
requise. Les séries **0824** ( $n_{0} = 35100$ ou $37500 tr \cdot min^{-1}$) et **1628** ( $n_{0} = 30800$ ou $31600 tr \cdot min^{-1}$)
dépassent largement $15750 tr \cdot min^{-1}$ et restent en lice à ce stade.

Critère de couple ( $M_{H}$, annexe 5). Le couple de démarrage (valeur maximale théorique, à vitesse
nulle) de chaque référence restante est :
— série 0824 : $M_{H} = 3,28$ ou $3,34 mN \cdot m$;
— série 1628 : $M_{H} = 9,79$ ou $11 mN \cdot m$.
Le couple requis (Q57) est $C_{m} \simeq 53,7 mN \cdot m$ : **aucune des quatre références des séries 0824**
**et 1628 n'atteint, même à l'arrêt (couple maximal disponible), le tiers de ce couple.** Le
déficit est massif (facteur $5$ à $16$) et ne peut pas être comblé par un choix de tension d'alimentation
à l'intérieur d'une même série.
Conclusion croisée. La série 3056, seule à disposer d'un couple de démarrage compatible ( $102$
à $111 mN \cdot m > 53,7 mN \cdot m$), est éliminée par la vitesse; les séries 0824 et 1628, seules capables
d'atteindre la vitesse requise, sont éliminées par le couple.

Aucun des trois moteurs proposés en annexe 5 ne satisfait simultanément le critère de vitesse
et le critère de couple : avec $k_{r} = 1/3$ et $p_{vis} = 8$ mm, l'exigence **1.3.1** (cadence de
production) ne peut pas être respectée par l'un de ces trois moteurs.

$\square$

**Commentaire du correcteur.** La question demande de « choisir » un moteur : encore faut-il être
prêt à conclure qu'aucun des trois ne convient si les calculs y mènent — un correcteur valorise ici
la conclusion honnête plus qu'une réponse qui forcerait un choix. Le point clé est de croiser les deux
critères (vitesse et couple) pour chaque référence, et non de s'arrêter au premier qui semble favorable
(la série 3056, qui a le couple mais pas la vitesse, est le piège le plus tentant). La cause profonde est
la combinaison $k_{r} = 1/3$ (réduction modeste) et $p_{vis} = 8$ mm (pas fin) : elle impose simultanément
une vitesse moteur élevée et, via $J_{eq}\dot{\omega}_{m}$, un couple élevé — deux exigences contradictoires pour
un micromoteur de cette gamme, dont les courbes couple-vitesse (pente $\Delta n/\Delta M$ très raide pour
les séries rapides) ne peuvent satisfaire les deux à la fois. Une révision du réducteur (rapport plus
important) ou du pas de vis serait la piste de reconception naturelle, mais elle sort du périmètre de
la question posée.

**Bilan.** Sur les $58$ questions du sujet, le fil conducteur tient en une poignée de résultats : $D = 5E$
(partie I), l'intégration numérique d'une vitesse mesurée (partie II), un filtre passe-bande accordé
pour commuter à courant nul (partie III), la cinématique d'un bras à deux pivots (partie IV), le
moment dynamique nul au centre d'inertie d'un système en translation (partie V), un correcteur
PI pour annuler l'écart de traînage (partie VI), et une inertie équivalente ramenée à l'arbre moteur
(partie VII). Deux exigences du cahier des charges, et deux seulement, ne sont pas respectées par la
conception étudiée — et le sujet les fait toutes deux apparaître par le calcul, pas par une affirmation :
l'accélération du robot en configuration $\alpha = \beta = 0$ dépasse de $44\%$ la limite de tenue des ventouses
(Q29, exigence **1.1.1**), et aucun des trois moteurs proposés pour l'axe linéaire ne peut fournir le
couple requis à la vitesse requise (Q58, exigence **1.3.1**). Toutes les autres exigences explicitement
testées par le sujet — entraxe (Q1–Q4), précision de mesure (Q36), marges de l'asservissement (Q42–
Q43), tenue en moment du vérin électrique (Q33) — sont satisfaites par la conception proposée.
