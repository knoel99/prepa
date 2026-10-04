# Corrigé — Physique-chimie 1

Concours Centrale-Supélec, session 2026 — filière TSI
Construction d'un bâtiment

**Avertissement.** Le rapport du jury de la session 2026 n'étant pas publié à la date de rédaction, ce
document s'appuie uniquement sur le sujet et sur le programme officiel de physique-chimie de la voie
TSI (arrêté 2021). Aucune statistique, aucune citation, aucun barème n'est attribué au jury : les
blocs « Commentaire du correcteur » signalent les pièges intrinsèques de chaque question, identifiés
par le rédacteur.

**Thème et fil directeur.** Le problème suit un bâtiment de son sol à ses murs. La partie A ausculte le
terrain par pénétrométrie dynamique : un choc mou, un théorème de l'énergie cinétique, et la lecture
d'un essai réel donnent la profondeur des fondations. La partie B chiffre le coût carbone du ciment :
thermodynamique de la clinkérisation, bilan enthalpique d'un four, puis diagramme potentiel-pH
pour comprendre pourquoi l'acier survit dans le béton — et pourquoi il n'y survit plus quand le
béton se carbonate. La partie C instrumente la structure avec une corde vibrante : modes propres,
loi de Hooke, et la question de la résolution du capteur. La partie D traite la canicule : équation de
la diffusion thermique, ré $\surd$ sistance thermique, puis un mur à changement de phase dont le front de
fusion obéit à une loi en $t$.
Le fil directeur est le même geste répété quatre fois : un bilan. Bilan d'énergie mécanique sous
le mouton, bilan enthalpique dans le four, bilan de puissance sur une corde tendue, bilan thermique
sur une tranche de mur. À chaque fois, la difficulté n'est pas le calcul mais le choix du système et
des instants entre lesquels on écrit le bilan.

**Carte stratégique.** Les quatre parties sont explicitement indépendantes et de longueurs inégales :
A compte 10 questions, B en compte 16, C en compte 12, D en compte 14, pour 52 au total et quatre
heures d'épreuve — soit environ 4,5 minutes par question. Quelques repères de conduite :
— Une seule question porte le soulignement de la prise d'initiative : la **Q8** (ordre de grandeur de
$q_{d}$ dans les remblais). Elle exige de lire la figure 2(a), d'en extraire un nombre de coups, d'en
déduire $e$, puis d'appliquer la formule des Hollandais. Tout le reste de la partie A (Q9, Q10) en
dépend : c'est le nœud de la partie.
— La partie B se scinde en deux blocs sans lien de calcul : Q11 à Q21 (thermochimie, enchaînées —
une erreur sur $\Delta_{r}H^{\circ}$ en Q12 se propage jusqu'en Q21) et Q22 à Q26 (lecture d'un diagramme
potentiel-pH, indépendantes et rapides). Commencer par le second si le temps manque.
— Les questions les plus techniques sont Q19 (ne pas oublier le diazote de l'air, qui sort chaud du
four), Q45 (bilan enthalpique avec chaleur latente sur une couche mobile) et Q50 (existence d'une
position limite du front). Elles valent d'y consacrer du temps.
— Les résultats numériques sont partout demandés : $g$, $R$, $M$, $\lambda$, $\rho$, $c$ sont fournis, la calculatrice
est autorisée. Un résultat sans unité ou sans chiffres significatifs cohérents (deux ou trois ici) est
une réponse incomplète.

## Partie A — Pénétrométrie dynamique

**(a) (b) (c)**

**mouton,** $M$

$H V\vec$
$z$
**enclume+tige,** $m$
$\vec{e}z$

sol
$e$

**Figure 1** – Les trois étapes d'un coup de mouton : chute libre de hauteur $H$, choc mou sur l'enclume,
enfoncement de la tige de $e$. L'axe $(Oz)$ est orienté vers le haut.

**I — La formule des Hollandais**

**Q1**

**Stratégie.** Le mouton est en chute libre (frottements de l'air négligés, seul le poids travaille)
entre le lâcher et le contact. Le théorème de l'énergie cinétique dans le référentiel terrestre supposé
galiléen donne le module; le sens est celui du mouvement.
**Rédaction.** Entre le lâcher (vitesse nulle, altitude $z_{0}+H$) et l'instant précédant le choc (altitude
$z_{0}$), le mouton n'est soumis qu'à son poids. Le théorème de l'énergie cinétique s'écrit

$2 \sqrt{2gH}$
$\frac{1}{2}MV - 0 = MgH =\Rightarrow V = .$

Le mouton descend, donc

$V\vec = - \vec{e}_{z}, V = = = 3,1 m \cdot s .$
$\sqrt{2gH} \sqrt{2gH} \sqrt{2 \times 9,8 \times 0,50} -_{1}$

$\square$

**Commentaire du correcteur.** Question de mise en route. Deux écueils seulement : oublier
le caractère vectoriel demandé par l'énoncé ( $V\vec$ est écrit avec une flèche), et faire intervenir $m$ —
l'enclume ne participe pas à la chute. La masse $M$ disparaît du résultat : c'est la signature d'une
chute libre, et un contrôle de cohérence gratuit.

**Q2**

**Stratégie.** Le choc est mou : les deux solides ont la même vitesse après. L'énoncé donne l'outil,
la conservation de la quantité de mouvement globale pendant le choc, valable parce que le choc est
de durée très brève devant le temps caractéristique d'action du poids et de la réaction du sol.
**Rédaction.** On applique la conservation de la quantité de mouvement au système $\{$ mouton $+$
enclume $+$ tige $\}$ entre juste avant et juste après le choc. Avant : seul le mouton bouge, $\vec{p} = MV\vec$ .
Après : l'ensemble bouge en bloc à la vitesse $\vec{v}$, $\vec{p}^{\prime} = (M + m)\vec{v}$. D'où

$MV\vec = (M + m)\vec{v} =\Rightarrow \vec{v} = \frac{M}{M + m}V\vec = -\frac{M}{M + m} \vec{e}_{z}.$
$\sqrt{2gH}$

Numériquement $v = \frac{64}{88} \times 3,1 = 2,3 m \cdot s^{-1}$. $\square$

**Commentaire du correcteur.** Le facteur $M/(M + m) = 0,73$ est celui qui réapparaît dans la
formule des Hollandais : il chiffre la fraction de quantité de mouvement utile. Piège classique : écrire
une conservation de l'énergie cinétique — un choc mou est le cas le plus dissipatif possible, il n'y a
aucune raison que $E_{c}$ se conserve (elle ne se conserve pas, cf. Q3).

**Q3**

**Stratégie.** L'énoncé demande la variation d'énergie cinétique lors de l'enfoncement, c'est-à-dire
entre l'état juste après le choc (vitesse $v$) et l'arrêt de la tige (vitesse nulle). C'est cette variation
qui alimentera le théorème de l'énergie cinétique en Q5.
**Rédaction.** Le système $\{$ mouton $+$ enclume $+$ tige $\}$, de masse $M + m$, part de la vitesse $v$ et
s'immobilise après un enfoncement $e$ :

$\Delta E_{c} = 0 - \frac{1}{2}(M + m)v^{2} = -\frac{1}{2}(M + m)\bigl(\frac{M}{M + m}\bigr)^{2}\times 2gH,$

soit
$\Delta E_{c} = -\frac{M^{2}gH}{M + m} = -\frac{M}{M + m} MgH = -\frac{64^{2} \times 9,8 \times 0,50}{88} = -2,3 \times 10^{2} J.$

$\square$

**Commentaire du correcteur.** Il faut résister à l'envie de calculer la perte d'énergie du choc :
la question porte sur la phase d'enfoncement, qui commence après. Le résultat s'interprète bien :
sur les $MgH = 314 J$ libérés par la chute, seuls $M/(M + m) = 73 \%$, soit $228 J$, restent disponibles
pour enfoncer la tige; le reste a été dissipé dans le choc mou.

**Q4**

**Stratégie.** Le sol exerce sur la section terminale de la tige une force pressante opposée au
mouvement. On l'exprime à partir de la pression, on intègre sur l'enfoncement, et la définition de $q_{d}$
(pression moyenne) fait le reste.
**Rédaction.** À un instant où la pointe s'est enfoncée de $\zeta \in [0,e]$, le sol exerce sur la section droite
d'aire $S$ une force pressante dirigée vers le haut, $F\vec = p(\zeta)S \vec{e}_{z}$, où $p(\zeta)$ est la pression exercée par le
sol. Le déplacement élémentaire de la pointe est $d\vec{r} = -d\zeta \vec{e}_{z}$ (elle descend). Le travail élémentaire
vaut donc
$\delta W = F\vec \cdot d\vec{r} = -p(\zeta)S d\zeta,$ d'où $W = -S \int_{0}^{e} p(\zeta)d\zeta = -S e \frac{1}{e} \int_{0}^{e} p(\zeta)d\zeta .$

$\{ =\}_{q}\{_{d} \}$

Par définition, $q_{d}$ est la pression moyenne exercée par le sol sur la pointe au cours de l'enfoncement,
c'est-à-dire exactement la moyenne ci-dessus. Donc

$W = -q_{d} S e.$

$\square$

**Commentaire du correcteur.** Le signe est l'enjeu : la force du sol s'oppose au déplacement,
son travail est résistant, donc négatif. Écrire $W = -q_{d}Se$ sans justifier la moyenne est une réponse
tronquée : c'est précisément la définition de $q_{d}$ donnée par l'énoncé qui autorise à sortir $q_{d}$ de
l'intégrale. Noter aussi que $q_{d}S$ est homogène à une force et $q_{d}Se$ à une énergie — vérification
gratuite.

**Q5**

**Stratégie.** On applique le théorème de l'énergie cinétique au système complet pendant la phase
d'enfoncement, en recensant les trois travaux : poids, force du sol sur la pointe, frottements latéraux
(négligés par l'énoncé). Le membre de gauche est le résultat de Q3, le travail de la pointe celui de
Q4.
**Rédaction.** Système : $\{$ mouton $+$ enclume $+$ tige $\}$, référentiel terrestre galiléen, entre l'instant
qui suit le choc et l'arrêt. Les forces qui travaillent sont :
— le poids $(M + m)g$, dirigé vers le bas comme le déplacement $e$ : $W_{poids} = (M + m)ge$;
— la force du sol sur la pointe : $W_{pointe} = -q_{d}Se$ (Q4);
— les frottements sur la surface latérale de la tige, négligés (énoncé).
Le théorème de l'énergie cinétique et le résultat de Q3 donnent

$-\frac{M^{2}gH}{M + m} = (M + m)ge - q_{d}Se =\Rightarrow q_{d}Se = (M + m)ge + \frac{M^{2}gH}{M + m},$

et en divisant par $Se$ :
$q_{d} = \frac{(M + m)g}{S} + \frac{MgH}{Se} \frac{M}{M + m}.$

$\square$

**Commentaire du correcteur.** C'est un « montrer que » : l'expression étant donnée, le correcteur ne lit que le chemin. Trois points sont vérifiés : le bon système (les trois solides, solidaires
après le choc), la bonne phase (après le choc, pas pendant), et le recensement complet des travaux.
Erreur fréquente : compter le travail du poids sur toute la hauteur $H +e$ — non, la chute a déjà été
utilisée en Q1, ici seul le déplacement $e$ compte.

**Q6**

**Stratégie.** Comparer les deux termes de la formule complète. Le premier est « statique » (poids
de l'appareil), le second « dynamique » (énergie de la chute). L'un est un nombre fixe, l'autre dépend
de $e$ : la comparaison doit donc être faite pour les valeurs de $e$ réellement rencontrées.
**Rédaction.** La formule des Hollandais s'obtient en négligeant le terme statique $(M + m)g/S$
devant le terme dynamique. Numériquement,

$\frac{(M + m)g}{S} = \frac{88 \times 9,8}{20 \times 10^{-4}} = 4,3 \times 10^{5} Pa = 0,43 MPa.$

Le terme dynamique vaut $\frac{MgH}{Se} \frac{M}{M + m} = \frac{1,14 \times 10^{5}}{e}$ (en Pa, $e$ en m). Il dépasse $0,43$ MPa dès que

$e < 26 cm$, ce qui est toujours le cas : l'enfoncement par coup mesuré ici va de $5 cm$ (terre meuble,
2 coups pour 10 cm) à $2 mm$ (roche, 50 coups pour 10 cm). L'erreur relative commise vaut

$\frac{(M + m)g/S}{q_{d}} \simeq 19 \%$ dans la terre meuble$, 2,5 \%$ au voisinage du seuil de $40 MPa.$

Approximation : $\frac{(M + m)g}{S} \ll \frac{MgH}{Se} \frac{M}{M + m}$

légitime dans les couches résistantes (erreur $\leq 3 \%)$

Elle est de surcroît conservative : la formule des Hollandais sous-estime $q_{d}$, donc un terrain déclaré
constructible par cette formule l'est a fortiori. En revanche, dans les couches très molles, où $e$ est
grand, l'approximation devient médiocre (près de 20 %) — mais ces couches sont de toute façon
rejetées.

**Commentaire du correcteur.** La question demande deux choses : quelle approximation, et
est-elle légitime. Répondre « on néglige le poids » sans chiffrer ne répond qu'à la moitié. Une
comparaison numérique, avec l'ordre de grandeur de $e$ tiré de la figure 2(a), est ce qui distingue une
réponse complète.

**II — Analyse d'un sol**

$3$

roche
$2.5$

)
m( $2$ terre
ru $\frac{a}{M}$ P
e
dn $1.5 0_{4}$
of $=$
or $r_{emblais} (_{gravats)qd}$
P $1 l_{iu}$
es
$0.5$
terre meuble
$0$
$0 10 20 30 40 50$
Nombre de coups pour 10 cm

**Figure 2** – Relevé de l'essai (figure 2(a) de l'énoncé) avec l'identification des quatre couches et le
seuil de 35 coups pour 10 cm correspondant à $q_{d} = 40$ MPa.

**Q7**

**Stratégie.** La terre meuble est la couche de surface : elle se reconnaît au très faible nombre de
coups. On cherche la profondeur à laquelle ce nombre change brutalement.
**Rédaction.** Sur la figure 2(a), de la surface à $0,5$ m, le nombre de coups pour 10 cm croît
lentement de 2 à 5. Entre $0,5$ m et $0,6$ m il saute brutalement de 5 à 17, soit un facteur plus de 3 :
la tige a changé de matériau. La couche de terre meuble s'étend donc de la surface à $0,5$– $0,6$ m :

épaisseur de la terre meuble $\simeq 0,5 m.$

$\square$

**Commentaire du correcteur.** Une lecture graphique se justifie par le critère utilisé (ici la
rupture de pente) et s'accompagne d'une incertitude honnête : le pas de mesure est de 10 cm, on ne
peut pas prétendre mieux que $0,5 \pm 0,05$ m. Annoncer « $0,52$ m » serait une fausse précision.

**Q8** (question à prise d'initiative)

**Stratégie.** Il faut fabriquer soi-même la chaîne : lire un nombre de coups représentatif de la
couche, en déduire l'enfoncement $e$ par coup, puis appliquer la formule des Hollandais. Comme un
ordre de grandeur est demandé, un seul chiffre significatif suffit, mais la démarche doit être explicite.
**Rédaction.** Lecture. La couche de remblais s'étend de $0,5$ m à environ $1,75$ m (figure ci-dessus).
Le nombre de coups pour 10 cm y oscille entre 10 et 20; on retient la valeur représentative $N \simeq 15$
coups pour 10 cm.

**Enfoncement par coup.** Chaque coup enfonce la tige de

$e = \frac{0,10 m}{N} = \frac{0,10}{15} = 6,7 \times 10^{-3} m \simeq 7 mm.$

**Résistance.** La formule des Hollandais donne

$q_{d} = \frac{MgH}{Se} \frac{M}{M + m} = \frac{64 \times 9,8 \times 0,50}{20 \times 10^{-4} \times 6,7 \times 10^{-3}} \times \frac{64}{88} = \frac{313,6}{1,33 \times 10^{-5}} \times 0,727,$

$7$
$\frac{q_{d} \simeq 1,7 \times 10 Pa \simeq 20 MPa.}{e (N = 10 et N = 20) on trouve 1}$

En prenant les bornes de la couch $1$ et $23$ MPa : l'ordre de grandeur
$2 \times 10^{1}$ MPa est robuste. $\square$

**Commentaire du correcteur.** C'est la seule question soulignée du sujet, et l'énoncé annonce
lui-même en préambule qu'il est « demandé d'expliciter clairement la démarche » et que ces questions
tiennent compte du temps de résolution : c'est donc le raisonnement explicité, et pas le seul nombre,
qui est attendu. Trois choses doivent apparaître sur la copie : la valeur de $N$ lue et **d'où** elle est lue,
pleapralesssavgaele $N$ urs $\rightarrow$ ex $e$ tr(êl'minevserdseiolna $e$ co $=$ uc $0$ h$,$ e $1$. $0$ P$/N$ iègeestd'lu'éntiatpése :qu $S$ e $=$ l'o $2$ n $0$ o $c$ u $mb_{2}$ li $=$ e), $2$ e $0$ t $\times$ un $10e_{-}n_{4}$ ca $md_{2}$ r,emetennotndu $20$ r $\times$ ésu $1$ l $0t_{-}a_{2}$ t

— l'erreur d'un facteur 100 fait passer $q_{d}$ à 0,2 MPa et ruine les trois questions suivantes.

**Q9**

**Stratégie.** Comparer directement au critère donné en tête de partie.
**Rédaction.** Les fondations doivent reposer sur un matériau tel que $q_{d} > 40 MPa$. Dans les
remblais, $q_{d} \simeq 20 MPa$, soit la moitié du seuil.

Non : on ne peut pas fonder dans la couche de remblais.

$\square$

**Commentaire du correcteur.** La conclusion doit être argumentée par la comparaison chiffrée,
pas seulement affirmée. On peut ajouter un argument qualitatif de bon sens : des remblais de
gravats sont un matériau rapporté, hétérogène et susceptible de se tasser dans le temps — même à
$q_{d}$ suffisant, on éviterait d'y fonder.

**Q10**

**Stratégie.** Inverser le critère : à quel nombre de coups pour 10 cm correspond $q_{d} = 40$ MPa?
On compare ensuite ce seuil au relevé.
**Rédaction.** Le seuil $q_{d} = 40 MPa$ correspond à

$e_{seuil} = \frac{MgH}{S q_{d}} \frac{M}{M + m} = \frac{313,6 \times 0,727}{20 \times 10^{-4} \times 4,0 \times 10^{7}} = 2,9 \times 10^{-3} m, N_{seuil} = \frac{0,10}{e_{seuil}} \simeq 35.$

soit 35 coups pour 10 cm. Sur le relevé, un seul point atteint ce seuil : à la profondeur de $3,0$ m, où
50 coups ont été nécessaires pour 10 cm. Pour ce point,

$e = \frac{0,10}{50} = 2,0 mm, q_{d} = \frac{313,6 \times 0,727}{20 \times 10^{-4} \times 2,0 \times 10^{-3}} = 5,7 \times 10^{7} Pa = 57 MPa > 40 MPa.$

Oui : à $3,0 m$ de profondeur, dans la roche, $q_{d} \simeq 57 MPa > 40 MPa.$

Toutes les couches supérieures, y compris le haut de la roche altérée (de $2,3$ à $2,9$ m, où $N$ passe de
10 à 23, soit $q_{d}$ de 11 à 26 MPa), restent insuffisantes. $\square$

**Commentaire du correcteur.** La réponse doit rester nuancée : la profondeur acceptable n'est
mise en évidence que par le dernier point de l'essai, obtenu au refus de l'appareil. Un seul point
ne prouve pas que la roche est saine et continue sous toute l'emprise du bâtiment; en pratique le
géomètre multiplie les sondages. Signaler cette limite est valorisé, affirmer sans réserve « fondations
à 3 m » l'est moins.
## Partie B — La chimie du béton

**I — Empreinte carbone de la fabrication du ciment**

calcaire + argile ensemble calorifugé

$CH4$ +air, 298 K
**Chambre de combustion Four rotatif**
$CH_{4} +$ **air** $\rightarrow CO_{2} + H_{2}O \frac{Q_{1t}}{3}CaCO_{3} + SiO_{2} \rightarrow 3CO_{2} + Ca_{3}SiO_{5}$

$T_{f} = 1700$ **K** $T_{f} = 1700$ **K**

fumées clinker
$CO2 + H2O + N2 + CO2$
à 1700 K

**Figure 3** – Schéma de principe du four : la combustion du méthane cède l'énergie $Q_{1t}$ au four
rotatif; l'ensemble est calorifugé, les fumées sortent à 1700 K.

**Q11**

**Stratégie.** L'entropie standard de réaction se calcule par combinaison linéaire des entropies
molaires standard, avec les coefficients stœchiométriques algébriques. L'énoncé autorise à considérer
les grandeurs standard indépendantes de $T$ : la valeur à 298 K vaut donc à 1700 K.
**Rédaction.** Pour $3CaCO_{3}(s) + SiO_{2}(s) = 3CO_{2}(g) + Ca_{3}SiO_{5}(s)$ :

$\Delta_{r}S^{\circ} = 3S_{m}^{\circ}(CO_{2}) + S_{m}^{\circ}(Ca_{3}SiO_{5}) - 3S_{m}^{\circ}(CaCO_{3}) - S_{m}^{\circ}(SiO_{2})$

$= 3 \times 213,6 + 130,5 - 3 \times 92,3 - 41,3 = 640,8 + 130,5 - 276,9 - 41,3.$

$\Delta_{r}S^{\circ}(1700 K) = 4,53 \times 10^{2} J \cdot K^{-1} \cdot mol^{-1} > 0.$

Le signe s'interprète immédiatement : la réaction crée $3$ mol de gaz à partir de solides uniquement
( $\Delta n_{gaz} = +3$). Le désordre moléculaire augmente fortement, l'état gazeux étant de très loin le plus
entropique. $\square$

**Commentaire du correcteur.** Le commentaire du signe est explicitement demandé : une valeur
numérique nue ne vaut que la moitié de la question. Le réflexe à avoir est « $\Delta_{r}S^{\circ}$ et $\Delta n_{gaz}$ ont le
même signe », et l'ordre de grandeur est prévisible : environ $+150 J \cdot K^{-1} \cdot mol^{-1}$ par mole de gaz
créée, soit $\sim 450$ ici. Attention à ne pas oublier le coefficient 3 devant $CaCO_{3}$.

**Q12**

**Stratégie.** Loi de Hess : $\Delta_{r}H^{\circ}$ est la combinaison des enthalpies standard de formation avec les
mêmes coefficients algébriques.

**Rédaction.**

$\Delta_{r}H^{\circ} = 3\Delta_{f}H^{\circ}(CO_{2}) + \Delta_{f}H^{\circ}(Ca_{3}SiO_{5}) - 3\Delta_{f}H^{\circ}(CaCO_{3}) - \Delta_{f}H^{\circ}(SiO_{2})$

$= 3(-393) + (-2930) - 3(-1206) - (-910) = -1179 - 2930 + 3618 + 910.$

$\circ 2 -1$
$\frac{\Delta_{r}H (1700 K) = +4,19 \times 10 kJ \cdot mol > 0.}{endothermique : elle consomme de l'énergie ther}$

La réaction est fortement mique. Cela se comprend,
il faut rompre les liaisons du carbonate $CaCO_{3}$ (décarbonatation) pour libérer $CO_{2}$. C'est la raison
d'être du four : sans apport de chaleur, la réaction refroidirait le mélange et s'arrêterait. $\square$

**Commentaire du correcteur.** Les signes des enthalpies de formation sont tous négatifs sauf
pour les corps simples : une erreur de signe sur un seul terme change le résultat de plusieurs centaines
de kJ et rend Q16 impossible à retrouver. Vérification : la valeur trouvée doit permettre, en Q16,
de retomber sur les $1,84 \times 10^{9}$ J annoncés — l'énoncé fournit là un garde-fou dont il faut se servir.

**Q13**

**Stratégie.** Écrire $\Delta_{r}G^{\circ} = \Delta_{r}H^{\circ} - T\Delta_{r}S^{\circ}$ et regarder les signes; ou, de façon équivalente,
invoquer la loi de van 't Hoff. Puis confronter au choix industriel de 1700 K.
**Rédaction.** Avec $\Delta_{r}H^{\circ} > 0$ et $\Delta_{r}S^{\circ} > 0$ tous deux supposés indépendants de $T$ :

$\Delta_{r}G^{\circ}(T) = \Delta_{r}H^{\circ} - T\Delta_{r}S^{\circ}$

est une fonction décroissante de $T$. Elle change de signe à

$\circ 2$
$T_{i} = \frac{\Delta_{r}H}{\Delta_{r}S^{\circ}} = \frac{419 \times 10^{3}}{453} = 9,25 \times 10 K.$

Au-delà de $T_{i} \simeq 925$ K, $\Delta_{r}G^{\circ} < 0$ donc $K^{\circ} = exp(-\Delta_{r}G^{\circ}/RT) > 1$ : la réaction est thermodynamiquement favorisée. On retrouve le sens de la loi de van 't Hoff, $dlnK^{\circ}/dT = \Delta_{r}H^{\circ}/(RT^{2}) > 0$
pour une réaction endothermique.

Oui, la haute température favorise la clinkérisation $(T > T_{i} \simeq 925 K).$

Le choix industriel de $1700$ K est donc cohérent, avec une marge considérable sur $T_{i}$. Deux raisons
supplémentaires, non thermodynamiques, le justifient : la réaction met en jeu des solides, dont la
transformation est limitée par la diffusion en phase condensée — il faut une température très élevée
pour que la cinétique soit acceptable, et une fusion partielle du mélange assure le contact intime
entre calcaire et silice qui donne le clinker. $\square$

**Commentaire du correcteur.** « Commenter le choix industriel » appelle à sortir de la thermodynamique : à 950 K la réaction serait déjà favorisée, mais infiniment lente. Le fait que la température
retenue soit près du double de $T_{i}$ est un indice qu'un autre critère — cinétique — pilote le procédé.
Le noter est ce qui distingue une réponse d'ingénieur.

**Q14**

**Stratégie.** $K^{\circ} = exp(-\Delta_{r}G^{\circ}/RT)$. Pour conclure au caractère total, le plus convaincant n'est
pas la seule valeur de $K^{\circ}$ : c'est de calculer la pression de $CO_{2}$ à l'équilibre et de la comparer à la
pression atmosphérique.
**Rédaction.** À $T = 1700$ K :

$\Delta_{r}G^{\circ} = \Delta_{r}H^{\circ} - T\Delta_{r}S^{\circ} = 419 \times 10^{3} - 1700 \times 453,1 = -3,51 \times 10^{5} J \cdot mol^{-1},$

$K^{\circ} = exp\bigl(-\frac{\Delta_{r}G}{RT}^{\circ}\bigr) = exp\bigl(\frac{3,51 \times 10^{5}}{8,31 \times 1700}\bigr) = e^{24,9}, K^{\circ}(1700 K) \simeq 6 \times 10^{10}.$

$\circ \circ 3$
Les trois solides étant purs, d'activité 1, la constante s'écrit $K = (P_{CO2}/P )$ , d'où la pression
d'équilibre
**éq** $\circ \circ 1/3 10 1/3 3$
$P_{CO2} = P (K ) = 1 bar \times (6 \times 10 ) \simeq 4 \times 10 bar.$

Cette pression est inaccessible dans un four ouvert à l'atmosphère : le $CO_{2}$ formé s'échappe, $P_{CO2}$
reste voisine de $1$ bar, très inférieure à la valeur d'équilibre. Le quotient de réaction reste donc en
permanence très inférieur à $K^{\circ}$ et la réaction évolue dans le sens direct jusqu'à disparition du réactif
limitant :
La réaction est totale.
$\square$

**Commentaire du correcteur.** Écrire seulement « $K^{\circ} \gg 10^{4}$ donc totale » est un raccourci que
le contexte permet de raffiner à peu de frais. Le raisonnement en pression est plus juste physiquement
— il explique **pourquoi** un four à ciment est ouvert et balayé par les fumées — et il est directement
exigible : identifier l'expression de $K^{\circ}$ avec des solides d'activité unité est au programme.

**Q15**

**Stratégie.** Le ciment est assimilé à $Ca_{3}SiO_{5}$ pur. Une tonne de ciment donne la quantité de
matière produite; la stœchiométrie donne le $CO_{2}$.
**Rédaction.** Masse molaire du silicate tricalcique :

$M(Ca_{3}SiO_{5}) = 3 \times 40,0 + 28,0 + 5 \times 16,0 = 228 g \cdot mol^{-1}.$

Pour $m = 1,00 \times 10^{6} g$ de ciment,

$n(Ca_{3}SiO_{5}) = \frac{1,00 \times 10^{6}}{228} = 4,39 \times 10^{3} mol (= \xi,$ avancement, la réaction étant totale$).$

La stœchiométrie donne $n(CO_{2}) = 3\xi = 1,32 \times 10^{4} mol$, d'où

$m(CO_{2}) = 3\xi \times M(CO_{2}) = 1,32 \times 10^{4} \times 44,0 = 5,8 \times 10^{5} g = 5,8 \times 10^{2} kg.$

Autrement dit, près de **0,6 tonne de** $CO_{2}$ **par tonne de ciment**, du seul fait de la réaction chimique.
$\square$

**Commentaire du correcteur.** $M(CO_{2}) = 44,0 g \cdot mol^{-1}$ se reconstruit avec le tableau 1
( $12,0+2\times16,0$) : le tableau des masses molaires atomiques est là pour cela. Piège de lecture : « une
tonne de ciment » désigne le produit, pas le réactif — calculer $n$ à partir du calcaire donnerait un
résultat différent et faux.

**Q16**

**Stratégie.** La transformation est monobare : le transfert thermique reçu est égal à la variation
d'enthalpie, $Q = \Delta H = \xi \Delta_{r}H^{\circ}$. L'avancement est celui de Q15.

**Rédaction.** La réaction se déroule à $1700$ K sous pression atmosphérique constante. Pour un
système fermé en transformation monobare sans travail autre que celui des forces de pression, le
premier principe donne $Q = \Delta H$. Ici, à température constante,

$Q_{1t} = \xi \Delta_{r}H^{\circ}(1700 K) = 4,39 \times 10^{3} \times 419 \times 10^{3}$

$Q_{1t} = 1,84 \times 10^{9} J.$

$\square$

**Hypothèse à signaler.** Ce bilan ne compte que l'enthalpie de réaction : il suppose la farine
(calcaire + argile) déjà portée à $1700$ K. C'est cohérent avec les données fournies — aucune capacité
thermique de solide n'est donnée (tableau 3 ne concerne que les gaz de la combustion). En pratique,
le préchauffage des matières premières représente une part comparable de la consommation d'un
cimentier; le calcul ci-dessous minore donc la dépense réelle.
**Commentaire du correcteur.** « Montrer que » : le chemin compte. L'identification $Q = \Delta H$
doit être justifiée par le caractère monobare — c'est la seule justification recevable, et elle est au
programme (partie 5.1). Terminer par une comparaison au résultat imposé est un contrôle : si l'on
ne tombe pas sur $1,84 \times 10^{9}$ J, l'erreur est en amont, en Q12 ou Q15.

**Q17**

**Stratégie.** Combustion complète d'un alcane : les produits imposés sont $CO_{2}$ et $H_{2}O$, ici à l'état
gazeux. On équilibre.
**Rédaction.**
$\frac{CH_{4}(g) + 2O_{2}(g) = CO_{2}(g) + 2H_{2}O(g)}{, hydrogène 4 = 2 \times 2, oxygène 4 = 2 + 2.}$

Vérification : carbone $1 = 1 \square$

**Commentaire du correcteur.** L'énoncé précise « les réactifs et les produits sont à l'état gazeux
» : écrire $H_{2}O(\ell)$ serait une faute lourde, car les données du tableau 2 ne donnent l'enthalpie de
formation que de $H_{2}O(g)$, et l'enthalpie de combustion en dépend de $2 \times 44 = 88 kJ \cdot mol^{-1}$.

**Q18**

**Stratégie.** Loi de Hess, à nouveau, avec les enthalpies de formation du tableau 2.
**Rédaction.**

$\Delta_{r}H_{comb}^{\circ} = \Delta_{f}H^{\circ}(CO_{2}) + 2\Delta_{f}H^{\circ}(H_{2}O,g) - \Delta_{f}H^{\circ}(CH_{4}) - 2\Delta_{f}H^{\circ}(O_{2})$
$\{ =\}\{_{0} \}$
$= -393 + 2(-242) - (-75)$

$\circ 2 -1$
$\frac{\Delta_{r}H_{comb} = -8,02 \times 10 kJ \cdot mol < 0.}{t exothermique : c'est ce qui fait du mé}$

La combustion est fortemen thane un combustible. Une
mole de méthane libère $802$ kJ, à comparer aux $419$ kJ que consomme une mole de clinkérisation :
une mole de $CH_{4}$ suffirait, en principe, à faire réagir près de deux moles de $SiO_{2}$ — nous verrons en
Q19 que le chauffage des fumées réduit fortement ce rendement. $\square$

**Commentaire du correcteur.** L'enthalpie de formation du dioxygène est nulle par convention
(corps simple dans son état standard de référence) : le tableau 2 lui donne bien une entropie molaire
mais aucune enthalpie de formation, ce qui n'est pas un oubli de l'énoncé.

**Q19**

**Stratégie.** Bilan enthalpique sur la chambre de combustion, en transformation monobare : le
transfert thermique cédé au four est égal à la baisse d'enthalpie du mélange réactif. On calcule cette
variation par un chemin de Hess en deux étapes : réaction à 298 K, puis échauffement des produits
— y compris le diazote de l'air, qui traverse la chambre sans réagir mais en ressort à 1700 K.
**Rédaction.** Soit $n$ la quantité de méthane brûlée. L'air étant en proportions stœchiométriques,
il apporte $2n$ moles de $O_{2}$ ; comme l'air contient 20 % de $O_{2}$ et 80 % de $N_{2}$ en proportions molaires,

il apporte aussi
$n(N_{2}) = 4 \times 2n = 8n$ moles de diazote, inerte.

Le contenu de la chambre entre à $T_{i} = 298$ K et en sort à $T_{f} = 1700$ K. La transformation étant monobare, le transfert thermique reçu par la chambre vaut $Q = \Delta H$. Comme l'ensemble est calorifugé
et que les seuls échanges se font avec le four, la chambre cède $Q_{1t}$ au four : $Q = -Q_{1t}$.

L'enthalpie étant une fonction d'état, on décompose (chemin de Hess) :

$\Delta H = \{n\Delta_{r}\}H\{_{comb}^{\circ}\} +\Bigl[nC_{p,m}(CO_{2}) + 2nC_{p,m}(H_{2}O) + 8nC_{p,m}(N_{2})\Bigr](T_{f} - T_{i}).$

réaction totale à $298 K \{ é_{chauffement} d_{es}$ p $\}_{ro}\{_{duits et du diazote} \}$

Numériquement, la somme des capacités thermiques rapportée à une mole de $CH_{4}$ vaut

$\Sigma C_{p} = 37,1 + 2 \times 33,6 + 8 \times 29,1 = 37,1 + 67,2 + 232,8 = 337,1 J \cdot K^{-1} ($ par mol de $CH_{4}),$

$\Sigma C_{p} (T_{f} - T_{i}) = 337,1 \times (1700 - 298) = 4,73 \times 10^{5} J \cdot mol^{-1}.$

D'où
$\Delta H = n\bigl(-802 \times 10^{3} + 4,73 \times 10^{5}\bigr) = -3,29 \times 10^{5} n (J) = -Q_{1t},$

$n = \frac{Q_{1t}}{3,29 \times 10^{5}} = \frac{1,84 \times 10^{9}}{3,29 \times 10^{5}} =\Rightarrow n(CH_{4}) = 5,6 \times 10^{3} mol ($ soit $89 kg de mthane).$

$\square$

**Commentaire du correcteur.** C'est la question la plus discriminante de la partie. Deux pièges,
tous deux fatals :
— Oublier le diazote. Il représente $232,8$ des $337,1 J \cdot K^{-1}$, soit 69 % de la capacité thermique des
fumées. Sans lui on trouverait $n = 4,2 \times 10^{3}$ mol, soit 25 % d'écart. Le tableau 3, qui donne
$C_{p,m}(N_{2})$ alors que le diazote n'apparaît dans aucune équation, est l'indice déposé par l'énoncé.
— Oublier l'échauffement des fumées. Les $4,73\times10^{5} J$ emportés par mole de $CH_{4}$ représentent 59 %
de l'énergie libérée par la combustion : seuls $41$ % servent effectivement à chauffer le four. C'est
physiquement le point clé du problème, et il resservira en Q21.
Le chemin de Hess (réagir à froid puis chauffer) doit être annoncé explicitement, avec l'argument «
$H$ est une fonction d'état ».

**Q20**

**Stratégie.** Additionner les deux sources de $CO_{2}$ : celle de la décarbonatation (Q15) et celle de
la combustion (Q17 et Q19).
**Rédaction.** La combustion produit une mole de $CO_{2}$ par mole de $CH_{4}$, soit $n = 5,6 \times 10^{3} mol$.
Au total, pour une tonne de ciment,

$n_{tot}(CO_{2}) = 1,32 \times 10^{4} + 0,56 \times 10^{4} = 1,87 \times 10^{4} mol,$

$m_{tot}(CO_{2}) = 1,87 \times 10^{4} \times 44,0 = 8,2 \times 10^{5} g \simeq 8,2 \times 10^{2} kg$ par tonne de ciment.

Répartition : $70 \%$ proviennent de la réaction elle-même (décarbonatation), $30 \%$ de la combustion
du combustible. $\square$

**Commentaire du correcteur.** La répartition 70/30 mérite d'être donnée : elle explique pourquoi décarboner le ciment est si difficile — même avec un combustible parfaitement propre (électricité, hydrogène), les deux tiers des émissions subsisteraient, puisqu'elles sont inscrites dans l'équation
de la réaction.

**Q21**

**Stratégie.** Ramener notre résultat au mètre cube de béton grâce à la formulation donnée en
tête de partie (300 kg de ciment par $m^{3}$), puis comparer aux 200 kg annoncés et expliquer l'écart.

**Rédaction.** Un mètre cube de béton contient $300$ kg de ciment, soit $0,300$ t :

$m(CO_{2})$ par $m^{3} = 0,300 \times 8,2 \times 10^{2} = 2,5 \times 10^{2} kg \cdot m^{-3}.$

$2,5 \times 10^{2} kg de CO_{2} par m^{3},$ à comparer aux $2,0 \times 10^{2} kg \cdot m^{-3}$ annoncés$.$

L'accord est bon : même ordre de grandeur, écart de $25 \%$, et notre modèle surestime — ce qui
est cohérent, car il ignore toute récupération d'énergie. Le point critique est identifié en Q19 :
nos fumées sont rejetées à $1700$ K en emportant $59 \%$ de la chaleur de combustion. Un cimentier
récupère cette chaleur (préchauffeurs à cyclones, refroidisseur de clinker). À la limite idéale où les
fumées ressortiraient à $298$ K, il faudrait $n = Q_{1t}/802 \times 10^{3} = 2,3 \times 10^{3}$ mol de $CH_{4}$ et l'empreinte
tomberait à
$(1,32 \times 10^{4} + 0,23 \times 10^{4}) \times 44,0 \times 0,300 = 2,0 \times 10^{2} kg \cdot m^{-3},$

c'est-à-dire exactement la valeur professionnelle citée. Deux autres facteurs jouent dans le même
sens : le ciment réel n'est pas du $Ca_{3}SiO_{5}$ pur (il contient des ajouts — laitiers, cendres — non
décarbonatés) et les combustibles alternatifs peuvent être moins carbonés. $\square$

**Commentaire du correcteur.** La question demande de commenter, donc d'expliquer l'écart,
pas seulement de le constater. Le calcul de contrôle ci-dessus (fumées refroidies) est le genre d'argument quantitatif qui emporte l'adhésion : il montre que l'écart de 25 % n'est pas une erreur mais
la mesure d'un poste technologique identifié. Attention enfin à la conversion demandée : l'énoncé
donne l'empreinte par $m^{3}$, et fournit $2310 kg$ par $m^{3}$ pour qui préférerait raisonner par tonne de
béton ( $200/2,31 = 87 kg$ de $CO_{2}$ par tonne de béton, contre $107$ pour notre modèle).

**II — Corrosion d'un béton armé**

$1$ (A) $Fe^{3+}$

$0.75 O_{2}/H_{2}O$

$0.5$ (B) $Fe2O3(s)$

)
V $0.25 2_{+}$
( (C) $Fe$
$E 0 H_{+/H2} n_{o}$
**té**
$-0.25 b_{u}$
**d**
$-0.5 H_{p}$

$-0.75$
(D) $Fe(s)$
$-1$
$0 2 4 6 8 10 12 14$
pH

**Figure 4** – Diagramme potentiel-pH du fer (figure 4 de l'énoncé), avec l'attribution des domaines
et la bande de pH d'un béton sain (12 à 13).

**Q22**

**Stratégie.** Le nombre d'oxydation de l'oxygène dans un oxyde vaut $-II$; la somme des nombres
d'oxydation est nulle pour une espèce neutre.
**Rédaction.** Dans $Fe_{2}O_{3}(s)$, les deux atomes de fer étant équivalents, ils portent le même nombre
d'oxydation $x$ :

$2x + 3 \times (-II) = 0 =\Rightarrow n.o.(Fe) = +III$ dans $Fe_{2}O_{3}.$

$\square$

**Commentaire du correcteur.** Question de cours à traiter en une ligne. La précision « les deux
atomes sont équivalents » n'est pas décorative : dans $Fe_{3}O_{4}$, par exemple, les fers ne le sont pas et
le nombre d'oxydation moyen $+8/3$ n'est celui d'aucun atome.

**Q23**

**Stratégie.** Deux règles de lecture suffisent : le nombre d'oxydation croît vers le haut du diagramme (potentiels élevés = milieux oxydants), et les espèces solides oxydées/hydroxylées occupent
les pH élevés. On confirme ensuite par les pentes des frontières.
**Rédaction.** Classement des espèces par nombre d'oxydation : $Fe(s)$ ( $0$), $Fe^{2+}$ ( $+II$), puis $Fe^{3+}$
et $Fe_{2}O_{3}$ ( $+III$).
— Le domaine (D), le plus bas en potentiel et s'étendant sur tout l'axe des pH, est celui du métal :
$Fe(s)$.
— Les deux domaines de degré $+III$ sont les plus hauts, (A) et (B); ils sont séparés par une
frontière verticale (pH $\simeq 1,8$), donc par un équilibre sans échange d'électron : $2Fe^{3+} + 3H_{2}O =$
$Fe_{2}O_{3}(s) + 6H^{+}$. La forme dissoute est stable en milieu acide : (A) $= Fe^{3+}$, (B) $= Fe_{2}O_{3}(s)$.
— Il reste (C) $= Fe^{2+}$.
Confirmation par les pentes (avec $\frac{RT}{F} ln10 = 0,06$ V) :

Frontière Demi-équation Pente attendue
(A)/(C) $Fe^{3+} + e^{-} = Fe^{2+} 0$ (horizontale, lue à $0,77$ V)
(B)/(C) $Fe_{2}O_{3} + 6H^{+} + 2e^{-} = 2Fe^{2+} + 3H_{2}O -\frac{6}{2}(0,06) = -0,18$ V/pH
(C)/(D) $Fe^{2+} + 2e^{-} = Fe(s) 0$ (horizontale, lue à $-0,62$ V)
(B)/(D) $Fe_{2}O_{3} + 6H^{+} + 6e^{-} = 2Fe(s) + 3H_{2}O -\frac{6}{6}(0,06) = -0,06$ V/pH

Les pentes mesurées sur la figure — $-0,18$ V/pH entre pH $1,8$ et $9,5$, puis $-0,06$ V/pH au-delà —
confirment exactement cette attribution.

(A) $= Fe^{3+},$ (B) $= Fe_{2}O_{3}(s),$ (C) $= Fe^{2+},$ (D) $= Fe(s).$

$\square$

**Commentaire du correcteur.** L'attribution par le seul classement des nombres d'oxydation
suffit à répondre, mais la vérification par les pentes est ce qui la rend incontestable : elle coûte trois
lignes et sécurise aussi la Q24. Erreur classique : placer $Fe_{2}O_{3}$ en bas parce que c'est un solide — la
position verticale traduit le degré d'oxydation, pas l'état physique.

**Q24**

**Stratégie.** Sur une frontière, les deux espèces du couple coexistent avec les concentrations fixées
par les conventions de tracé. La relation de Nernst, écrite sur la frontière, donne alors $E^{\circ}$. Attention :

les conventions diffèrent selon que la frontière sépare deux espèces dissoutes ou un solide et une espèce
dissoute.
**Rédaction.**
Couple $Fe^{3+}/Fe^{2+}$ — frontière (A)/(C), horizontale à $E_{1} = 0,77$ V. La relation de Nernst s'écrit

$E = E^{\circ}(Fe^{3+}/Fe^{2+}) + 0,06 log \frac{[Fe^{3+}]}{[Fe^{2+}]}.$

La convention est « concentrations égales à la frontière entre deux espèces dissoutes », donc le
logarithme est nul :
$E^{\circ}(Fe^{3+}/Fe^{2+}) = 0,77 V.$

Couple $Fe^{2+}/Fe(s)$ — frontière (C)/(D), horizontale à $E_{2} = -0,62$ V. Pour $Fe^{2+} +2e^{-} = Fe(s)$,
avec le solide d'activité 1 et $n = 2$ électrons échangés :

$E = E^{\circ}(Fe^{2+}/Fe) + \frac{0,06}{2} log \bigl(\frac{[Fe^{2+}]}{c^{\circ}}\bigr).$

Sur cette frontière, tout le fer dissous est sous forme $Fe^{2+}$, donc $[Fe^{2+}] = c_{t} = 1,0 \times 10^{-6} mol \cdot L^{-1}$
et $log(10^{-6}) = -6$ :

$-0,62 = E^{\circ}(Fe^{2+}/Fe) + 0,03 \times (-6) = E^{\circ}(Fe^{2+}/Fe) - 0,18,$

$E^{\circ}(Fe^{2+}/Fe(s)) = -0,62 + 0,18 = -0,44 V.$

$\square$

**Commentaire du correcteur.** Le piège est de traiter les deux frontières de la même façon.
Pour (A)/(C), les deux espèces sont dissoutes : la convention d'égalité des concentrations annule le
terme logarithmique et $E_{frontière} = E^{\circ}$ directement. Pour (C)/(D), il n'y a qu'une espèce dissoute :
c'est la convention $c_{t} = 10^{-6}$ qui s'applique et le décalage $0,03 \times 6 = 0,18$ V est incontournable.
Oublier ce décalage donne $-0,62$ V, valeur qui ne figure dans aucune table — les valeurs tabulées,
$0,77$ V et $-0,44$ V, sont ici un contrôle de cohérence appréciable.

**Q25**

**Stratégie.** « L'eau agit-elle sur le fer? » se traduit par : les domaines de stabilité de $Fe(s)$ et
de $H_{2}O$ ont-ils une partie commune au pH considéré? On lit le diagramme à pH $= 12$– $13$, puis on
identifie le produit formé, ce qui décide de la conséquence mécanique.
**Rédaction.** Lecture. Les deux frontières se croisent au voisinage de pH $= 9,5$. Au-delà, la
frontière $Fe_{2}O_{3}/Fe$ (pente $-0,06$ V/pH) passe sous la droite $H^{+}/H_{2}$ ( $E = -0,06pH$). À pH $= 12$
par exemple, la frontière du fer est à $-0,77$ V tandis que la droite de l'eau est à $-0,72$ V : le domaine
du fer métallique et celui de l'eau sont disjoints.
Conclusion thermodynamique. L'eau oxyde donc le fer, selon

$2Fe(s) + 3H_{2}O -\rightarrow Fe_{2}O_{3}(s) + 3H_{2}(g),$

réaction d'autant plus favorisée si le dioxygène dissous intervient (la droite $O_{2}/H_{2}O$ est très au-dessus
du domaine du fer).
Conséquence mécanique. Le produit d'oxydation est $Fe_{2}O_{3}(s)$, un oxyde solide, compact et adhérent qui recouvre le métal et le sépare de la solution : il y a passivation. La réaction s'arrête
d'elle-même par blocage cinétique dès que la couche est formée.

Oui, l'eau oxyde le fer, mais en $Fe_{2}O_{3}(s) :$ le métal se passive et la structure n'est pas fragilisée.

C'est précisément ce qui rend le béton armé possible : le pH élevé du béton (12–13, dû à la portlandite
$Ca(OH)_{2}$ issue de la prise) maintient l'acier dans son domaine de passivation. $\square$

**Commentaire du correcteur.** La question est double et les deux réponses sont opposées en
apparence : oui l'eau agit, non cela ne fragilise pas. Répondre « non, le fer est immune » est une
erreur de lecture — l'immunité correspondrait à un domaine du fer recouvrant celui de l'eau, ce qui
n'est le cas ni ici ni nulle part sur ce diagramme. Le programme de TSI2 demande explicitement de
savoir distinguer corrosion, passivation et immunité : c'est le vocabulaire attendu.

**Q26**

**Stratégie.** La carbonatation fait baisser le pH. On regarde ce que devient, sur le diagramme, la
nature du produit d'oxydation du fer quand on se déplace vers la gauche.
**Rédaction.** Tant que pH $> 9,5$, le domaine du fer est bordé par celui de $Fe_{2}O_{3}(s)$ : l'oxydation
produit la couche passivante décrite en Q25. Si la carbonatation abaisse le pH en dessous de $9,5$, le
domaine (D) devient contigu au domaine (C) : le produit de l'oxydation du fer est alors l'ion $Fe^{2+}$,
soluble. Rien ne protège plus le métal, qui se dissout continûment : on passe de la passivation à la
**corrosion active** (dépassivation des armatures).

En abaissant le pH sous $\simeq 9,5,$ la carbonatation fait passer le produit
d'oxydation de $Fe_{2}O_{3}(s)$ (protecteur) à $Fe^{2+}$ (soluble) : l'acier se corrode.

Deux conséquences aggravantes : la section des armatures diminue, donc la résistance à la traction
de l'ouvrage; et les produits de corrosion hydratés occupent un volume nettement supérieur à celui
du métal consommé, ce qui met le béton d'enrobage en traction — or il y résiste mal (cf. partie C) :
il se fissure et éclate, ouvrant de nouveaux chemins à l'eau. Le processus s'auto-entretient. $\square$

**Commentaire du correcteur.** La réponse minimale (« le fer sort de son domaine de passivation
») est correcte mais courte; le pH critique de $9,5$, lu sur le diagramme, est ce qui la rend quantitative.
L'argument de gonflement, qui referme la boucle avec l'introduction de la partie (les microfissures
laissent entrer l'eau), est un plus.
## Partie C — Jauge de contrainte à corde vibrante

**I — Modes propres de vibration**

bobine, axe $(Oy)$

fil en acier $i dF\vec$
$x$
$O \vec$
coupelle $B(O)$ coupelle

$y$

**Figure 5** – Géométrie de l'excitation : le champ créé par la bobine en $O$ est porté par son axe
$(Oy)$; la force de Laplace $dF\vec = id\vec\ell \wedge B\vec$ sur le fil parcouru par le courant induit $i$ est portée par $\vec{e}_{z}$
(symbole $\odot$ : sortant du plan de la figure), donc transversale.

**Q27**

**Stratégie.** Utiliser les symétries de la distribution de courant de la bobine pour contraindre la
direction de $B\vec$ en $O$, puis appliquer l'expression de la force de Laplace sur un élément de fil parcouru

par le courant induit.
**Rédaction.** Direction du champ. La bobine est formée de spires circulaires d'axe $(Oy)$ et le point
$O$ appartient à cet axe. Tout plan contenant $(Oy)$ est un plan d'antisymétrie de la distribution de
courant (le courant, orthoradial, y est renversé par la réflexion). Or le champ magnétique, pseudovecteur, appartient aux plans d'antisymétrie. $B\vec(O)$ appartient donc à tous les plans contenant $(Oy)$,
c'est-à-dire à leur intersection :

$B\vec(O) = B\vec{e}_{y}$ (porté par l'axe de la bobine).

Force sur le fil. Le fil, conducteur et rectiligne selon $(Ox)$, est parcouru au voisinage de $O$ par le
courant induit $i$. Un élément $d\vec\ell = dx\vec{e}_{x}$ subit la force de Laplace

$dF\vec = id\vec\ell \wedge B\vec = iB dx (\vec{e}_{x} \wedge \vec{e}_{y}) = iB dx \vec{e}_{z}.$

Force de Laplace, dirigée selon $\vec{e}_{z},$ c'est-à-dire perpendiculairement au fil et à $B\vec.$

Elle est donc transversale : c'est bien elle qui met le fil en vibration transversale, et le mouvement
du fil dans le champ crée en retour la f.é.m. induite qui permet la détection. $\square$

**Commentaire du correcteur.** Trois exigences : nommer l'argument (plan d'antisymétrie, et
non de symétrie — c'est l'erreur la plus fréquente, elle donne un champ perpendiculaire à l'axe,
absurde pour une bobine); nommer la force (force de Laplace); et donner sa direction en justifiant
par le produit vectoriel plutôt qu'en l'affirmant. Le mot « transversale » doit apparaître, car c'est
le lien avec la suite de l'énoncé.

**Q28**

**Stratégie.** Une analyse dimensionnelle directe sur l'équation d'onde fournie, plus sûre que sur
l'expression de $c$.
**Rédaction.** L'équation $\frac{\partial^{2}\xi}{\partial t^{2}} = \frac{4T}{\rho\pi d^{2}} \frac{\partial^{2}\xi}{\partial x^{2}}$ est l'équation de d'Alembert $\partial_{t}^{2}\xi = c^{2} \partial_{x}^{2}\xi$ avec $c^{2} =$

$\surd$
$\frac{4T}{\rho\pi d^{2}}$, c'est-à-dire bien $c = \frac{2}{d} \frac{T}{\pi\rho}$. Dimensionnellement, en notant $L$, $M$, $T$ les dimensions de

longueur, masse et temps : $\bigl[ \bigr]$
$\frac{T_{ension}}{\rho d^{2}} = \frac{M LT^{-2}}{(M L^{-3})L^{2}} = L^{2}T^{-2},$

$[c] = LT^{-1} : c$ est une vitesse, en $m \cdot s^{-1}.$

Physiquement, $c$ est la célérité des ondes transversales le long du fil. $\square$

**Commentaire du correcteur.** Le rapprochement avec l'équation de d'Alembert dispense de
tout calcul : l'homogénéité de $\partial_{t}^{2}\xi = c^{2}\partial_{x}^{2}\xi$ impose que le coefficient soit le carré d'une vitesse.
Attention à ne pas confondre le symbole $T$ de la tension (une force) avec une durée — l'écrire
explicitement évite l'ambiguïté.

**Q29**

**Stratégie.** Substituer la forme proposée dans l'équation d'onde : c'est la méthode exigible (chercher des solutions d'une forme donnée par substitution).
**Rédaction.** Avec $s(x,t) = Acos(\omega t + \varphi)sin(kx + \psi)$ :

$\frac{\partial^{2}s}{\partial t^{2}} = -\omega^{2}s, \frac{\partial^{2}s}{\partial x^{2}} = -k^{2}s.$

En reportant dans $\partial_{t}^{2}s = c^{2}\partial_{x}^{2}s$ : $-\omega^{2}s = -c^{2}k^{2}s$ pour tout $(x,t)$, donc, $s$ n'étant pas identiquement
nulle, $\omega^{2} = c^{2}k^{2}$ :
$k = \frac{\omega}{c} ($ en choisissant $k > 0).$

$\square$

**Commentaire du correcteur.** Le signe est libre : $k$ et $-k$ conviennent, le changement se
compensant par un changement de $\psi$. On prend $k > 0$ par convention, mais il faut le dire plutôt
que de l'ignorer. C'est la relation de dispersion de l'équation de d'Alembert : elle est linéaire, donc
le milieu n'est pas dispersif — les harmoniques du fil sont exactement des multiples entiers du
fondamental, ce que la question suivante confirme.

**Q30**

**Stratégie.** Écrire l'annulation du déplacement aux deux extrémités à tout instant, ce qui impose
deux conditions sur $sin(kx + \psi)$. Leur combinaison quantifie $k$, donc $\omega$. La forme générale s'obtient
ensuite par superposition, l'équation étant linéaire.
**Rédaction.** Conditions aux limites. Le fil est fixé aux coupelles :

$\forall t, \xi\bigl(-\frac{L}{2},t\bigr) = 0$ et $\xi\bigl(\frac{L}{2},t\bigr) = 0.$

Pour la solution $s$, comme $Acos(\omega t + \varphi)$ ne peut être nul pour tout $t$ (sinon $s \equiv 0$), il vient

$sin\bigl(\frac{kL}{2} + \psi\bigr) = 0$ et $sin\bigl(-\frac{kL}{2} + \psi\bigr) = 0,$

soit $\frac{kL}{2} + \psi = n_{1}\pi$ et $-\frac{kL}{2} + \psi = n_{2}\pi$ avec $n_{1},n_{2} \in \mathbb{Z}$. En soustrayant :

$kL = (n_{1} - n_{2})\pi = p\pi, p \in \mathbb{N}^{\ast},$

( $p /= 0$ car $k = 0$ donnerait $s \equiv 0$; $p > 0$ puisque $k > 0$). En additionnant, $\psi$ est déterminé modulo
$\pi$ : $\psi_{p} = p\pi/2$ convient. D'où

$k_{p} = \frac{p\pi}{L}, \omega_{p} = k_{p} c = \frac{p\pi c}{L}, p \in \mathbb{N}^{\ast}, f_{p} = \frac{\omega_{p}}{2\pi} = \frac{pc}{2L}.$

Forme générale. L'équation d'onde étant linéaire, toute combinaison linéaire de solutions est
solution : le régime libre le plus général est la superposition des modes propres,

$\xi(x,t) = \sum_{p=1}^{+\infty}A_{p} cos(\omega_{p}t + \varphi_{p}) sin\bigl(\frac{p\pi}{L} \bigl(x + \frac{L}{2}\bigr)\bigr),$

les amplitudes $A_{p}$ et phases $\varphi_{p}$ étant fixées par les conditions initiales (c'est-à-dire par la façon dont
la bobine a excité le fil). $\square$

$p = 1$ : $f_{1} = c/2L$

$p = 2$ : $f_{2} = 2f_{1}$

$p = 3$ : $f_{3} = 3f_{1}$

$x = -L/2 x = +L/2$

**Figure 6** – Les trois premiers modes propres du fil fixé à ses deux extrémités : $p$ ventres et $p - 1$
nœuds intérieurs, fréquences en progression arithmétique.

**Commentaire du correcteur.** La rigueur se joue sur le « pour tout $t$ » : c'est lui qui permet
de simplifier le facteur temporel. Trois erreurs guettent : oublier d'exclure $p = 0$; conclure $\omega_{p}$ sans
passer par $k_{p}$ ; et surtout répondre à la dernière sous-question par un seul mode alors que le régime
libre général est une somme — la linéarité doit être invoquée nommément. Le résultat $f_{p} = pc/2L$,
avec des harmoniques exactement multiples du fondamental, est ce qui permet à l'analyse spectrale
du capteur d'identifier $f_{1}$ sans ambiguïté.

**Q31**

**Stratégie.** Le fondamental correspond à $p = 1$; on en tire $c$, puis on inverse l'expression de $c$
pour obtenir $T$.
**Rédaction.** Pour $p = 1$, $f_{1} = \frac{c}{2L}$, donc

$c = 2Lf_{1} = 2 \times 0,150 \times 750, c = 2,25 \times 10^{2} m \cdot s^{-1}.$

Puis, de $c = \frac{2}{d} \frac{T}{\pi\rho}$, on tire $T = \frac{\pi\rho c^{2}d^{2}}{4}$ :
$\surd$

$T = \frac{\pi \times 7,80 \times 10^{3} \times (225)^{2} \times (0,75 \times 10^{-3})^{2}}{4}, T = 1,7 \times 10^{2} N.$

$\square$

**Commentaire du correcteur.** Un contrôle de vraisemblance est facile : $174$ N, c'est le poids
d'une masse de $18$ kg suspendue à un fil de $0,75$ mm de diamètre — beaucoup, mais plausible pour un
fil d'acier (la contrainte correspondante, $T/(\pi d^{2}/4) = 3,9\times10^{8}$ Pa, soit $390$ MPa, exige déjà un acier
à haute limite élastique). Piège d'unité : $L = 150$ mm $= 0,150$ m et $d = 0,75$ mm $= 7,5 \times 10^{-4}$ m.

**II — Un fil sous contrainte**

**Q32**

**Stratégie.** La loi de Hooke fournie relie $T$ et $\epsilon$ : on en tire $\epsilon_{0}$ avec la tension de Q31. Pour $\Delta L$,
il faut prendre garde à ce que $\epsilon_{0}$ est défini par rapport à $L_{0}$ alors que la réponse est demandée en
fonction de $L$ : c'est là qu'intervient le développement à l'ordre 1.
**Rédaction.** Allongement relatif. La loi de Hooke $T = E\frac{\pi d^{2}}{4}\epsilon_{0}$ donne

$\epsilon_{0} = \frac{4T}{E\pi d^{2}} = \frac{174,5}{220 \times 10^{9} \times 4,42 \times 10^{-7}}, \epsilon_{0} = 1,8 \times 10^{-3} (0,18 \%).$

Variation absolue. Par définition $\epsilon_{0} = \frac{L - L_{0}}{L_{0}}$, donc $\Delta L = \epsilon_{0}L_{0}$ et $L = L_{0}(1 + \epsilon_{0})$, soit $L_{0} =$

$L(1 + \epsilon_{0})^{-1} = L(1 - \epsilon_{0})$ à l'ordre 1 (formule fournie avec $\alpha = -1$). Ainsi

$\Delta L = \epsilon_{0}L_{0} = \epsilon_{0}L(1 - \epsilon_{0}) = \epsilon_{0}L + O(\epsilon_{0}^{2}),$

$\Delta L \simeq \epsilon_{0}L = 1,795 \times 10^{-3} \times 0,150 = 2,7 \times 10^{-4} m = 0,27 mm.$

$\square$

**Commentaire du correcteur.** La distinction $L$ / $L_{0}$ est le cœur de la question : au premier
ordre elle est sans effet, mais l'énoncé demande explicitement « en fonction de $\epsilon_{0}$ et $L$ à l'ordre 1
», ce qui invite à faire ce raisonnement plutôt qu'à l'escamoter. Ordre de grandeur à retenir : un
allongement de deux dixièmes de millimètre sur 15 cm, obtenu par un simple réglage de longueur
du tube — d'où l'exigence mécanique sur le dispositif.

**Q33**

**Stratégie.** Aucun coefficient de Poisson n'est fourni : la seule hypothèse disponible pour relier $d$
à $L$ est la conservation du volume du fil lors de la déformation élastique. La formule $(1+\epsilon)^{\alpha} \simeq 1+\alpha\epsilon$
est donnée pour $\alpha = -1/2$.

**Rédaction.** Hypothèse. On suppose la déformation à volume constant (aucun coefficient de
Poisson n'étant fourni) :

$\frac{\pi d^{2}}{4}L = \frac{\pi d_{0}}{4}^{2}L_{0} =\Rightarrow \bigl(\frac{d}{d_{0}}\bigr)^{2} = \frac{L_{0}}{L} = \frac{1}{1 + \epsilon_{0}} =\Rightarrow \frac{d}{d_{0}} = (1 + \epsilon_{0})^{-1/2}.$

Au premier ordre, $\frac{d}{d_{0}} = 1 - \frac{\epsilon_{0}}{2}$, donc $d_{0} = d\Bigl(1 + \frac{\epsilon_{0}}{2}\Bigr)$ à cet ordre et

$\Delta d = d - d_{0} = -\frac{\epsilon_{0}}{2} d + O(\epsilon_{0}^{2}), \Delta d \simeq -\frac{\epsilon_{0}d}{2} = -6,7 \times 10^{-7} m = -0,67 \mu m.$

Commentaire physique. Le signe est négatif : en s'allongeant, le fil s'amincit, ce qui est le compclo'oenrsgttuemceeuernqtuouiajtdutuestniddfiiuea.ml'Lèhtayrpevoadtruhiaèfitsielodnaenvrneaolnanttciléveeeu,prs $\vert$ l $\Delta$ uvs $d$ a $\vert$ ll$/$ eou $d$ inrs $=$ pean $\epsilon r^{0}$ l$/$ l'' $2$ aébn $=$ soenn $9$ ccé $\times$ e(d« $1$ e $0o^{-}$ cn $o^{4}$ n,nteérsgatliingitneefét»roi)uetueetr,eveaanruipamtairoitlnilcièudmleieelra,:

le fait de garder $d$ constant dans la loi de Hooke et dans l'expression de $c$. $\square$

**Remarque.** Un acier réel a un coefficient de Poisson $\nu \simeq 0,3$ et non $0,5$ : la contraction transverse
vraie, $\Delta d/d = -\nu\epsilon_{0}$, est un peu plus faible en valeur absolue que celle calculée ici. La conclusion —
variation relative de l'ordre de $10^{-3}$, donc négligeable — est inchangée.

**Commentaire du correcteur.** L'hypothèse doit être écrite : sans elle, il n'existe aucun lien
entre $d$ et $L$ et la question n'a pas de réponse. Ce n'est pas une faute d'invoquer la conservation du
volume, c'est la seule voie ouverte par les données — mais la passer sous silence en serait une. Le
« commenter » attend deux choses : le signe et l'ordre de grandeur relatif, ce dernier justifiant les
approximations de toute la fin de la partie.

**Q34**

$L$ maert **S** q $d$ **t** u **r** ac **a** no **t** tn **é**.s **g** ta **ie** n**.** tsRceopmremnderle'élnaocnhcaéînl'eau $\epsilon$ to $\rightarrow$ ris $T$ e. $\rightarrow$ Le $c$ d $\rightarrow$ iam $fè^{1}$ tarveedcislpaadréafîotremnactoiounrstdotearloeu $\epsilon t^{0}$ e $+$: c $\Delta$'e $\epsilon$ s,telne rgéasrudlatantt

**Rédaction.** Sous contrainte supplémentaire, l'allongement relatif du fil vaut $\epsilon = \epsilon_{0} + \Delta\epsilon$ et la
loi de Hooke donne
$T^{\prime} = E \frac{\pi d^{2}}{4} (\epsilon_{0} + \Delta\epsilon).$

La célérité devient

$\prime \surd \surd \surd \surd$
$c = \frac{2}{d} \frac{T^{\prime}}{\pi\rho} = \frac{2}{d} \frac{E\pi d^{2}(\epsilon_{0} + \Delta\epsilon)}{4\pi\rho} = \frac{2}{d} \times \frac{d}{2} \frac{E(\epsilon_{0} + \Delta\epsilon)}{\rho} = \frac{E(\epsilon_{0} + \Delta\epsilon)}{\rho},$

et la fréquence fondamentale $f_{1}^{\prime} = c^{\prime}/(2L)$ :

$\prime \surd \surd$
$f_{1} = \frac{1}{2L} \frac{E (\epsilon_{0} + \Delta\epsilon)}{\rho} = f_{1} 1 + \frac{\Delta\epsilon}{\epsilon_{0}}$

Vérification : pour $\Delta\epsilon = 0$, $f_{1} = \frac{1}{0,300} = 750$ Hz. On retrouve
$\prime \sqrt{220 \times 10^{9} \times 1,795 \times 10^{-3}/7,80 \times 10^{3}}$
bien la valeur de réglage. $\square$

**Commentaire du correcteur.** La disparition du diamètre est le point à souligner : la fréquence
ne dépend que de $L$, de $\epsilon$ et des constantes du matériau ( $E$, $\rho$), pas de la géométrie de la section.
C'est ce qui fait la robustesse du capteur ertitude sur $d$ n'affecte pas la mesure de la
$\prime \frac{— une inc}{1 + \Delta\epsilon/\epsilon_{0}}$
déformation. Écrire aussi la forme $f_{1} = f_{1}\surd$ prépare les trois questions suivantes et évite
trois calculs complets.

**Q35**

**Stratégie.** Le fil, noyé dans la structure, se déforme comme le béton qui l'entoure. On lit le sens
de variation sur le résultat de Q34, qui est strictement croissant en $\Delta\epsilon$.
**Rédaction.** $f_{1}^{\prime}$ est une fonction croissante de $\Delta\epsilon$.
— **n** du béton : la zone se raccourcit, le fil se détend, $\Delta\epsilon < 0$, donc $T^{\prime}$ diminue et
$\frac{Compressio}{f^{\prime} < 750 Hz}$
: la fréquence baisse.
$\frac{1}{Traction du} \prime$
— béton : la zone s'allonge, le fil est davantage tendu, $\Delta\epsilon > 0$, donc $f_{1} > 750 Hz$ :
la fréquence monte.
$\square$

**Commentaire du correcteur.** Le raisonnement doit passer par la tension : c'est elle que la
fréquence mesure. L'image musicale est fidèle et acceptable sur une copie — on accorde une corde
en la tendant, et une corde plus tendue sonne plus aigu.

**Q36**

**Stratégie.** Appliquer la formule de Q34 avec $\Delta\epsilon = +2,0 \times 10^{-4}$, puis comparer l'écart de
fréquence à la résolution annoncée de 1 Hz.
**Rédaction.** Déformation maximale du béton en traction : $0,02 \% = 2,0 \times 10^{-4}$.

$\prime \sqrt{1,111}\sqrt{f^{\prime} = 7,9 \times 10^{2} Hz (791 Hz).}$
$f_{1} = f_{1} 1 + \frac{\Delta\epsilon}{\epsilon_{0}} = 750 1 + \frac{2,0 \times 10^{-4}}{1,795 \times 10^{-3}} = 750 \times \surd , 1$

L'écart vaut $\Delta f = f_{1}^{\prime} - f_{1} = +41 Hz$, soit 41 fois la résolution de 1 Hz de l'analyse spectrale :

Oui, la variation est très largement mesurable.

$\prime \sqrt{1 + \Delta\epsilon/\epsilon_{0}}$
On peut préciser la résolution en déformation : en différentiant $f_{1} = f_{1}$ autour de
$\Delta\epsilon = 0$, $\frac{\delta f}{f_{1}} = \frac{\delta(\Delta\epsilon)}{2\epsilon_{0}}$, d'où

$\delta(\Delta\epsilon) = \frac{2\epsilon_{0}}{f_{1}} \delta f = \frac{2 \times 1,795 \times 10^{-3}}{750} \times 1 = 4,8 \times 10^{-6} ($ soit $0,0005 \%).$

Le capteur discrimine donc une quarantaine de niveaux entre le repos et la fissuration en traction :
c'est utilisable pour de la surveillance, sans être un instrument de précision. $\square$

**Commentaire du correcteur.** Répondre « oui » sans comparer explicitement les 41 Hz à la
résolution de 1 Hz ne répond pas à la question posée (« la variation est-elle mesurable? »). Le calcul
de la résolution en déformation, qui n'est pas exigé, transforme la réponse en évaluation d'instrument
— c'est le genre de prolongement que valorise un sujet d'ingénierie.

**Q37**

**Stratégie.** Chercher la limite physique du capteur en compression : la corde ne peut pas «
pousser ». La mesure cesse dès que la tension s'annule.
**Rédaction.** Le fil ne peut travailler qu'en traction : il faut $T^{\prime} > 0$, c'est-à-dire

$\epsilon_{0} + \Delta\epsilon > 0 \Leftarrow\Rightarrow \Delta\epsilon > -\epsilon_{0} = -1,8 \times 10^{-3}.$

eAxup-ldoeitlàa,bllee.fil se détend complètement (mou), $f_{1}^{\prime} \rightarrow 0$ et le capteur ne délivre plus aucune fréquence

Compression maximale mesurable : $\vert\Delta\epsilon\vert_{max} = \epsilon_{0} = 1,8 \times 10^{-3} = 0,18 \%.$

Or le béton supporte jusqu'à $0,35 \%$ en compression : **la jauge sature avant le béton**, à la
moitié de son domaine de compression admissible. Pour couvrir toute la plage, il faudrait pré-tendre
davantage le fil ( $\epsilon_{0} \geq 3,5 \times 10^{-3}$, soit $f_{1} \geq 1,05$ kHz), au prix d'une contrainte dans l'acier portée à
$E\epsilon_{0} = 7,7\times10^{2}$ MPa, ce qui impose un acier à très haute limite élastique — c'est un vrai compromis
de conception. $\square$

**Commentaire du correcteur.** La question ne dit pas quelle est la limite : c'est au candidat
de l'identifier. Deux réponses fausses sont tentantes : « $0,35 \%$, la limite du béton » (qui ignore le
capteur) et « aucune limite » (qui ignore que $T^{\prime}$ doit rester positive). La comparaison finale entre
$0,18 \%$ et $0,35 \%$ est l'élément décisif : elle dit que le capteur, tel qu'il est réglé, ne verra pas venir
la ruine en compression.

**Q38**

**Stratégie.** Chiffrer l'allongement relatif d'origine thermique et le comparer aux déformations
mécaniques que l'on veut mesurer. Puis proposer une correction.
**Rédaction.** Amplitude de l'effet. Une variation de température $\Delta\theta$ modifie la longueur au repos
du fil de $\alpha L\Delta\theta$, soit une déformation parasite d'amplitude
$\vert\Delta\epsilon_{th}\vert = \alpha\Delta\theta = 1,2 \times 10^{-5} \times \Delta\theta.$

Pour un écart saisonnier modeste de $\Delta\theta = 10$ K, cela fait $1,2\times10^{-4}$, soit **60 % de la déformation**
**maximale en traction admissible par le béton** ( $2,0\times10^{-4}$) et 25 fois la résolution du capteur.
En fréquence, cela représente environ $25$ Hz, à comparer aux $41$ Hz qui séparent le repos de la
fissuration.

Oui, la dilatation thermique de l'acier n'est pas négligeable : sans correction,
un écart de $10 K$ simule plus de la moitié du domaine de traction du béton.

Solutions. Deux voies, cumulables :

— **Mesurer la température** au niveau du capteur (une thermistance intégrée dans le corps de la
jauge — c'est ce que font les modèles commerciaux) et retrancher le terme $\alpha\Delta\theta$ de la déformation
déduite de la fréquence.
— **Compenser par différence** : placer une seconde jauge identique, montée libre (non solidaire
mécaniquement de la structure) au même endroit, donc à la même température; elle ne voit que
l'effet thermique, que l'on soustrait de la mesure de la jauge active.
On peut ajouter que l'effet réel est atténué : le béton se dilate lui aussi, avec un coefficient très
voisin de celui de l'acier — c'est précisément cette coïncidence qui rend le béton armé possible.
Seule la différence des coefficients subsiste, mais elle n'est ni nulle ni connue a priori : la mesure de
température reste nécessaire. $\square$

**Commentaire du correcteur.** La question attend un chiffre avant une opinion : c'est la comparaison $1,2\times10^{-4}$ contre $2,0\times10^{-4}$ qui tranche. Une réponse du type « oui, il faut en tenir compte
» sans ordre de grandeur ne démontre rien. Pour la solution, la thermistance intégrée est la réponse
industrielle; la jauge de compensation est la réponse « métrologie » — l'une ou l'autre suffit, à
condition d'expliquer comment on s'en sert.
## Partie D — Un mur dans tous ses états

**I — Mur avec ou sans isolation thermique**

**Q39**

**Stratégie.** Bilan d'énergie sur la tranche mésoscopique $[x,x + dx]$ entre $t$ et $t + dt$ : variation
d'énergie interne d'un côté, flux conductifs entrant et sortant de l'autre, la loi de Fourier faisant le
lien.
**Rédaction.** On considère la tranche de mur comprise entre les abscisses $x$ et $x + dx$, de section
$S$, de masse $dm = \rho S dx$. Il n'y a pas de terme de production interne (pas de source), et le solide
est incompressible : sa variation d'énergie interne s'écrit

$dU = dmc\bigl[T(x,t + dt) - T(x,t)\bigr] = \rho Scdx \frac{\partial T}{\partial t} dt.$

Le premier principe, en l'absence de travail, s'écrit $dU = \delta Q$, où $\delta Q$ est l'énergie reçue par conduction : $\bigl[ \bigr]$
$\delta Q = \Phi(x,t) - \Phi(x + dx,t) dt = -\frac{\partial\Phi}{\partial x} dxdt.$

La loi de Fourier donne le flux conductif à travers la section $S$ : $\Phi(x,t) = -\lambda S \frac{\partial T}{\partial x}$, d'où $-\frac{\partial\Phi}{\partial x} =$

$\lambda S\frac{\partial^{2}T}{\partial x^{2}}$. En identifiant :

$\rho c \frac{\partial T}{\partial t} = \lambda\frac{\partial^{2}T}{\partial x^{2}},$ soit $\frac{\partial T}{\partial t} = D \frac{\partial^{2}T}{\partial x^{2}}, D = \frac{\lambda}{\rho c} ($ diffusivité thermique$).$

Numériquement $D = \frac{1,8}{2,3 \times 10^{3} \times 9,0 \times 10^{2}} = 8,7 \times 10^{-7} m^{2} \cdot s^{-1}$. $\square$

**Commentaire du correcteur.** L'établissement de cette équation est explicitement au programme : le correcteur attend le schéma du bilan (tranche, deux flux, deux instants), la loi de
Fourier nommée, et le passage à la dérivée partielle. Deux fautes fréquentes : écrire $\Phi = -\lambda\partial_{x}T$
en oubliant $S$ (l'homogénéité s'effondre), et confondre le flux $\Phi$ (en W) avec la densité de flux (en
$W \cdot m^{-2}$) — mieux vaut choisir une notation et s'y tenir.

**Q40**

**Stratégie.** L'équation de diffusion n'est pas invariante par changement d'échelle indépendant de
$x$ et $t$ : elle impose $t \sim x^{2}/D$. On applique cette relation à l'épaisseur du mur, puis on compare à la
durée de la canicule.
**Rédaction.** L'équation $\partial_{t}T = D \partial_{x}^{2}T$ impose, par analyse dimensionnelle, qu'une longueur $\ell$ et
le temps $\tau$ associé soient liés par $\tau \sim \ell^{2}/D$. Sur l'épaisseur du mur, $\ell = h$ :

$\tau = \frac{h^{2}}{D} = \frac{\rho ch^{2}}{\lambda} = \frac{2,3 \times 10^{3} \times 9,0 \times 10^{2} \times (0,200)^{2}}{1,8} = 4,6 \times 10^{4} s \simeq 13 h.$

La canicule dure « plus de trois jours », soit plus de $72$ h, c'est-à-dire plus de cinq fois $\tau$ :

Oui : le régime stationnaire est atteint en une demi-journée environ.

$\square$

**Commentaire du correcteur.** La rela $\surd$ tion $\tau \sim h^{2}/D$ — et non $h/D$ — est le point de la
question : la diffusion est un phénomène en $t$, doubler l'épaisseur quadruple le temps de mise en
régime. La conclusion doit être quantitative : « 13 h devant 72 h » est une réponse, « c'est rapide »
n'en est pas une. On peut noter que la figure 8(b) (courbe en tirets, mur en béton simple) confirme
l'ordre de grandeur : le plateau y est atteint en quelques heures.

**Q41**

**Stratégie.** En régime stationnaire, l'équation se réduit à $\partial_{x}^{2}T = 0$ : le profil est affine et se
détermine par les deux conditions aux limites. Le flux s'en déduit par Fourier, et la résistance
thermique se définit sur le modèle de la loi d'Ohm.
**Rédaction.** Profil. En régime stationnaire $\partial_{t}T = 0$, donc $\frac{d^{2}T}{dx^{2}} = 0$ : $T(x) = ax + b$. Avec

$T(0) = T_{ext}$ et $T(h) = T_{int}$ :

$T(x) = T_{ext} + (T_{int} - T_{ext}) \frac{x}{h} = 30 - 50x (x$ en m$,T$ en $\circ C).$

$30$
$Text = 30^{\circ}$ C

)
$\circ$ C
( $25$
$T$
$T_{int} = 2_{0}\circ_{C} \Phi_{th0}$

$20$
$T_{ext} R_{th} T_{int}$
$0 50 100 150 200 a_{nalogie} é_{lectrocinétique}$ :
$x$ (mm) $\Delta T \leftrightarrow U$, $\Phi \leftrightarrow I$

**Figure 7** – Profil stationnaire de température dans le mur en béton et schéma électrique équivalent.

Flux. La loi de Fourier donne un flux uniforme (indépendant de $x$, comme il se doit en régime
stationnaire sans source) :

$\Phi_{th0} = -\lambda S\frac{dT}{dx} = \frac{\lambda S (T_{ext} - T_{int})}{h} = \frac{1,8 \times 25 \times 10}{0,200}, \Phi_{th0} = 2,25 \times 10^{3} W = 2,25 kW.$

Le flux est positif : il va bien de l'extérieur (chaud) vers l'intérieur (froid).
Résistance thermique. Par analogie avec la loi d'Ohm $U = RI$, on définit $R_{th} = \frac{T_{ext} - T_{int}}{\Phi_{th0}}$,

l'écart de température jouant le rôle de la tension et le flux celui de l'intensité :

$R_{th} = \frac{h}{\lambda S} = \frac{0,200}{1,8 \times 25} = 4,4 \times 10^{-3} K \cdot W^{-1}.$

$\square$

**Commentaire du correcteur.** Trois demandes en une question : profil, tracé, flux et résistance.
Le tracé (une droite décroissante) doit être fait, il est explicitement demandé. La définition de
$R_{th}$ doit être donnée avant d'être appliquée — l'énoncé dit « définir et calculer ». Vérification
d'unité : $K \cdot W^{-1}$, et non $m^{2} \cdot K \cdot W^{-1}$ qui est la résistance surfacique employée par les thermiciens
du bâtiment.

**Q42**

**Stratégie.** Bilan d'énergie sur la pièce entière, en régime établi : la température y est constante,
donc son énergie interne aussi.
**Rédaction.** Système : l'air et le contenu de la pièce. Les transferts par le plancher, le plafond
et les cloisons intérieures sont négligés (énoncé) : la pièce ne reçoit que le flux $\Phi_{th0}$ traversant le
mur extérieur, et cède la puissance $P$ au climatiseur. La température intérieure étant maintenue
constante, l'énergie interne de la pièce ne varie pas :

$\frac{dU}{dt} = \Phi_{th0} - P = 0 =\Rightarrow P = \Phi_{th0} = 2,25 kW.$

$\square$

**Commentaire du correcteur.** Question courte dont l'enjeu est la formulation : c'est la
constance de la température qui impose $dU/dt = 0$, et donc l'égalité des deux puissances. Répondre
directement « $P = \Phi_{th0}$ » sans ce bilan, c'est donner la conclusion sans l'argument. Ordre de
grandeur à commenter si l'on veut : $2,25$ kW de froid pour une seule pièce, c'est considérable —
d'où l'intérêt de la question suivante.

**Q43**

**Stratégie.** Deux couches en série : les résistances thermiques s'ajoutent, exactement comme des
résistances électriques en série parcourues par le même courant.
**Rédaction.** Le mur et le panneau isolant sont traversés par le même flux (régime stationnaire,
pas d'accumulation) : leurs résistances thermiques s'ajoutent.

$R_{th}^{tot} = \frac{h}{\lambda S}+\frac{h_{i}}{\lambda_{i}S} = 4,44\times10^{-3}+\frac{20 \times 10^{-3}}{3,8 \times 10^{-2} \times 25} = 4,44\times10^{-3}+2,11\times10^{-2} = 2,55\times10^{-2} K \cdot W^{-1}.$

$T_{ext} - T_{int} 2$
$\Phi_{th1} = t_{ot} = \frac{10}{2,55 \times 10^{-2}}, \Phi_{th1} = 3,9 \times 10 W = 0,39 kW \frac{\Phi_{th0}}{\Phi_{th1}} = 5,7.$
$R_{th}$

Deux centimètres d'isolant divisent la puissance transmise par près de 6 : à eux seuls ils apportent
une résistance $4,7$ fois supérieure à celle des 20 cm de béton, parce que leur conductivité est $47$ fois
plus faible. $\square$

**Commentaire du correcteur.** L'additivité des résistances en série doit être justifiée par l'égalité des flux (analogie série). Piège numérique : $h_{i} = 20$ mm $= 0,020$ m, à ne pas confondre avec les
$200$ mm du mur. Le commentaire comparatif est explicitement demandé (« Comparer à $\Phi_{th0}$ ») :
donner le rapport $5,7$, et non seulement les deux valeurs.

**II — Un mur avec changement de phase**

**Q44**

**Stratégie.** Lire la figure 7(a) : deux zones de comportement nettement différents, séparées par
un point anguleux qui se déplace vers la droite avec le temps. On interprète chaque zone par l'état
du MCP, puis on discute la validité de l'hypothèse quasi-stationnaire.
**Rédaction.** Description. Chaque profil est constitué de deux morceaux :
— pour $0 \leq x \leq x_{0}(t)$ : une décroissance affine de $T_{ext} = 30 \circ C$ à $T_{0} = 20 \circ C$;
— pour $x_{0}(t) \leq x \leq h$ : une température uniforme égale à $T_{0} = T_{int} = 20 \circ C$.

Le point anguleux $x_{0}(t)$ recule dans le mur au cours du temps ( $42$ mm à 1 h, $145$ mm à 12 h).
États du MCP. Dans la première zone, $T > T_{0}$ : les billes de MCP ont reçu leur chaleur latente,
elles sont **liquides**. Dans la seconde, $T = T_{0}$ exactement : le matériau n'a pas encore reçu la chaleur
de fusion, il est **solide**. En $x_{0}(t)$ se trouve le front de fusion, où le matériau est en cours de changement
d'état (coexistence des deux phases à la température $T_{0}$).
Régime stationnaire dans chaque zone. Dans la zone liquide, le profil est affine donc $\partial^{2}T/\partial x^{2} = 0$,
ce qui entraîne $\partial T/\partial t = 0$ : la température y est, localement, celle d'un régime stationnaire de
conduction. Dans la zone solide, $T$ est uniforme : le régime y est stationnaire aussi (et le flux y est
nul). Donc

Oui, on peut considérer le régime de diffusion comme stationnaire
dans chaque zone — mais pas globalement, puisque $x_{0}(t)$ se déplace.

C'est l'approximation quasi-stationnaire : le champ de température se rétablit à chaque instant sur
son profil d'équilibre, tout le flux entrant étant consommé par la fusion au front. Elle est acceptable
car l'énergie latente stockée par unité de volume, $\rho\ell_{f} \simeq 6,7\times10^{7} J \cdot m^{-3}$ (cf. Q46), domine l'énergie
sensible moyenne de la zone liquide, $\rho c\Delta T/2 \simeq 1,0 \times 10^{7} J \cdot m^{-3}$ — un facteur $6,5$ qui explique
pourquoi négliger la seconde reste raisonnable. $\square$

**Commentaire du correcteur.** La question comporte trois demandes : forme, état physique,
régime. La troisième est la plus subtile et appelle une réponse nuancée (« stationnaire dans chaque
zone, pas globalement »), qu'un simple « oui » ou « non » manquerait. Le critère de linéarité du
profil — profil affine $\Leftrightarrow \partial_{t}T = 0$ — est l'argument attendu; il se lit directement sur la figure.

**Q45**

**Stratégie.** Premier principe appliqué à la couche qui fond entre $t$ et $t + dt$, en transformation
monobare : sa variation d'enthalpie est la chaleur latente de fusion, et elle est fournie par la différence
des flux conductifs à ses deux faces. Le flux sortant est nul ici, la zone solide étant isotherme.
**Rédaction.** Système. La couche de matériau comprise entre $x_{0}$ et $x_{0} + dx_{0}$, de section $S$, de
masse $dm = \rho S dx_{0}$. Entre $t$ et $t + dt$ elle passe entièrement de l'état solide à l'état liquide, à la
température constante $T_{0}$.
Bilan enthalpique. La transformation est monobare, donc $\Delta H = Q$ :

$\Delta H = dm\ell_{f} = \rho S\ell_{f} dx_{0}.$

Flux échangés.
— Face gauche (en $x_{0}^{-}$, côté liquide) : le profil y est affine de $T_{ext}$ en $x = 0$ à $T_{0}$ en $x_{0}$, donc, par la
loi de Fourier,
$\Phi_{e} = \lambda S \frac{T_{ext} - T_{0}}{x_{0}(t)} ($ entrant$).$

— Face droite (en $x_{0}^{+}$, côté solide) : la zone $[x_{0},h]$ est isotherme à $T_{0} = T_{int} = 20 \circ C$, le gradient y
est nul, donc le flux sortant est nul.
D'où $Q = \Phi_{e} dt$ et

$\rho S\ell_{f} dx_{0} = \lambda S\frac{T_{ext} - T_{0}}{x_{0}} dt =\Rightarrow x_{0} dx_{0} = \frac{\lambda(T_{ext} - T_{0})}{\rho\ell_{f}} dt.$

Comme $x_{0} dx_{0} = \frac{1}{2} d(x_{0}^{2})$ :

$\frac{d}{dt} \bigl(x_{0}^{2}\bigr) = K, K = \frac{2\lambda(T_{ext} - T_{0})}{\rho\ell_{f}}.$

$\sqrt{Kt}$
Avec $x_{0}(0) =\surd0$ (mur initialement entièrement solide), l'intégration donne $x_{0}(t) =$ : le front
progresse en $t$, signature d'un problème de diffusion. $\square$

$30$
liquide
$28$
)
$\circ$ C $26$
( $t = 1_{2}$ h
$T 24$
$t = 1$ h
$22$
solide
$20$
$0 50 100 150 200$
$x$ (mm)
$200$
$h = 200$ mm
) $150$
m
m( $100 x_{0} = \sqrt{Kt}$
$0$
$x$
$50 t_{f} \simeq 21$ h

$0$
$0 4 8 12 16 20 24$
$t$ (h)

**Figure 8** – En haut : profils prévu $\surd$ s par le modèle (à comparer à la figure 7(a) de l'énoncé). En
bas : avancée du front de fusion en $t$ et instant $t_{f}$ de traversée du mur.

**Commentaire du correcteur.** C'est la question charnière de la partie. Quatre points sont
contrôlés : le choix du système (la couche qui fond, pas tout le mur); l'identification $Q = \Delta H$ par
le caractère monobare; l'expression du flux entrant à partir du profil affine de la zone liquide (donc
avec $x_{0}$ au dénominateur, non $h$); et la nullité du flux sortant, qui tient uniquement au fait que
$T_{0} = T_{int}$ ici — ce ne sera plus vrai à partir de la Q50, où l'équation devient non linéaire, et l'énoncé
le confirme. Erreur classique : compter aussi l'énergie sensible pour chauffer la couche, alors qu'elle
reste à $T_{0}$ pendant toute la fusion.

**Q46**

**Stratégie.** Inverser l'expression de $K$ obtenue en Q45, avec la valeur numérique donnée, puis
comparer à la paraffine pure pour en déduire la composition du composite.

**Rédaction.** De $K = \frac{2\lambda(T_{ext} - T_{0})}{\rho\ell_{f}}$ on tire

$\ell_{f} = \frac{2\lambda(T_{ext} - T_{0})}{\rho K} = \frac{2 \times 1,8 \times 10}{2,3 \times 10^{3} \times 5,40 \times 10^{-7}} = \frac{36}{1,242 \times 10^{-3}},$

$\ell_{f} = 2,9 \times 10^{4} J \cdot kg^{-1} = 29 kJ \cdot kg^{-1}.$

Commentaire. C'est environ 7 fois moins que la paraffine pure ( $200 kJ \cdot kg^{-1}$). Rien d'anormal : le
matériau composite n'est pas de la paraffine, c'est du béton dans lequel sont dispersées des billes
de MCP. Seule la fraction de paraffine fond, le béton ne subit aucun changement d'état. La fraction
massique de MCP vaut donc environ

$w = \frac{29}{200} \simeq 0,15,$

soit $15 \%$ de la masse du mur, ce qui est un ordre de grandeur réaliste : au-delà, les propriétés
mécaniques du béton seraient compromises. $\square$

**Commentaire du correcteur.** Le « commenter » attend exactement cette lecture : ne pas
conclure à une erreur parce que $29 /= 200$, mais interpréter l'écart comme une dilution. La conversion
de l'écart en fraction massique est le pas de plus qui montre qu'on a compris la structure du matériau.
Attention à $T_{ext} - T_{0} = 10$ K ici (et non $6$ K, valeur qui ne vaudra qu'à partir de la Q50).

**Q47**

**Stratégie.** Comparer les deux courbes de la figure 7(b) — écart, sens de l'écart, évolution —
puis résoudre $x_{0}(t_{f}) = h$ avec le modèle.
**Rédaction.** Validité. Les deux courbes se superposent parfaitement jusque vers $t \simeq 2$ h, puis
divergent lentement, le modèle (tirets) restant toujours au-dessus de la simulation (trait plein). À
16 h, le modèle donne $x_{0} \simeq 176$ mm contre $170$ mm : l'écart relatif reste de l'ordre de $5 \%$ sur tout
l'intervalle. Le modèle est donc très satisfaisant, avec un biais systématique explicable : en supposant
les profils affines, il néglige l'énergie sensible nécessaire pour porter la zone liquide de $T_{0}$ à son profil
de température ( $\rho c\Delta T/2 \simeq 1,0 \times 10^{7} J \cdot m^{-3}$, contre $\rho\ell_{f} = 6,7 \times 10^{7} J \cdot m^{-3}$ de latent, soit $15 \%$).
Toute cette énergie étant, dans le modèle, affectée à la fusion, le front avance un peu trop vite —
d'où la surestimation observée.
Instant de traversée. Le front atteint la face intérieure quand $x_{0} = h$ :

$t_{f} = \frac{h^{2}}{K} = \frac{(0,200)^{2}}{5,40 \times 10^{-7}} = 7,4 \times 10^{4} s, t_{f} \simeq 21 h.$

Compte tenu du biais du modèle, la simulation donnerait plutôt $22$ à $23$ h; la figure 7(b), qui s'arrête
à 16 h avec $x_{0} = 170$ mm, est cohérente avec cette estimation. $\square$

**Commentaire du correcteur.** La question demande d'abord un jugement sur le modèle : il
faut dire de quel côté il se trompe et pourquoi, pas seulement « le modèle est bon ». La comparaison
chiffrée latent/sensible est l'argument physique décisif, et elle réutilise $\ell_{f}$ trouvé en Q46. Sur $t_{f}$, le
calcul est immédiat mais l'énoncé demande l'instant « à partir duquel le front a traversé tout le mur
» : c'est bien $x_{0} = h$, non $x_{0} = h/2$ ni une lecture graphique extrapolée à vue.

**Q48**
$\sqrt{Kt}$
**Stratégie.** Le flux entrant se lit sur le profil affine de la zone liquide; on y injecte $x_{0} =$ .
Pour $t > t_{f}$, tout le mur est liquide et l'on retombe sur le problème stationnaire de la Q41.

**Rédaction.** Expression. En $x = 0^{+}$, le profil est affine de $T_{ext}$ à $T_{0}$ sur la longueur $x_{0}(t)$ :

$\Phi_{th,e}(t) = \lambda S \frac{T_{ext} - T_{0}}{x_{0}(t)}$

$\sqrt{Kt}$
puis, avec $x_{0} =$ :

$\Phi_{th,e}(t) = \frac{x_{t} -}{Kt} = \frac{450}{5,40 \times 10^{-7} t} (W, t$ en s$).$
$\lambda S (T\sqrt{\surd}_{e}T_{0})$

$\surd$
La puissance entrante décroît en $1/ t$ : $10,2$ kW après 1 h, $4,2$ kW après 6 h, $2,25$ kW à $t_{f}$.
Après $t_{f}$. Tout le MCP est fondu, il n'y a plus de chaleur latente à absorber : le mur est un mur
de béton ordinaire en régime stationnaire, avec les températures imposées $T_{ext}$ et $T_{int}$ sur ses deux
faces :
$\Phi = \frac{\lambda S (T_{ext} - T_{int})}{h} = 2,25 kW = \Phi .$
$\frac{th2 th0}{t_{f}, puisque T_{0} = T_{int} et x_{0}(t_{f}) = h.}$
Le raccord est continu en $\square$

10

) 7.5 $tf$
Wk(

$e,_{h}$ 5
$t \Phi_{th2} = 2,25$ kW
$\Phi$
2.25

0
$0 5 10 15 20 25 30$
$t$ (h)

(réel : raccord progressif)
) 2.25
Wk(
$s,$ modèle : échelon en $t_{f}$
$ht$ 1
$\Phi$
aucun flux vers la pièce
0
$0 5 10 15 20 25 30$
$t$ (h)

**Figure 9** – Puissances thermiques entrant en $x = 0$ (en haut) et sortant en $x = h$ (en bas) pour le
mur composite avec $T_{0} = T_{int} = 20 \circ$ C.

**Commentaire du correcteur.** Le tracé demande d'abord de repérer les deux régimes et le
mlreasoccdroéèrsledistdeaonnncn $te^{f}$ es.udUnengceoranlditmaiecinttteeitdnufipnamir soluadrècluoennmveeéécprtiiatoienssdes'uuêrrtrnleaulsfliaegc.nePaelhéxyetséi:qriu $\Phi$ ee $u^{t}m^{h}r^{,}e^{e}$ e,nq $\rightarrow$ tu, ela $+$ l'p $\infty$ éuniosqnsuacaénncndeee $t$ mst $\rightarrow$ obdoé $0$ rlni,séeceaprpaalser.

Signaler cette divergence est apprécié; l'ignorer n'est pas sanctionné, mais tracer une courbe partant
de zéro le serait.

**Q49**

**Stratégie.** Reprendre le raisonnement de Q45 sur la zone solide : tant qu'elle existe, elle est
isotherme, donc ne transmet rien. Après $t_{f}$, on est en régime stationnaire.

**Rédaction.** Pour $t < t_{f}$. La zone $[x_{0}(t),h]$ est à la température uniforme $T_{0} = T_{int} = 20 \circ C$ : le
gradient y est nul, donc
$\Phi_{th,s}(t) = 0$ pour $t < t_{f}.$

Toute la puissance entrante est absorbée par la fusion : rien ne parvient à la pièce.
Pour $t > t_{f}$. Le mur est entièrement liquide, en régime stationnaire, et le flux est uniforme :

$\Phi_{th,s}(t) = \Phi_{th2} = 2,25 kW$ pour $t > t_{f}.$

Le modèle prévoit donc un échelon en $t_{f}$ (figure ci-dessus, graphe du bas); la simulation lisserait ce
raccord sur quelques heures, la zone solide n'étant pas rigoureusement isotherme en fin de fusion.
Intérêt du MCP. Pendant $t_{f} \simeq 21$ heures, la pièce ne reçoit aucune puissance à travers le mur :
le climatiseur peut rester à l'arrêt. Le matériau à changement de phase agit comme un tampon
thermique — il stocke l'énergie sous forme latente au lieu de la transmettre. Sur un cycle jour/nuit
réel, où la température extérieure redescend la nuit, le front recule (le MCP se resolidifie en restituant
sa chaleur vers l'extérieur) et le mur se « recharge » : le régime de la figure n'est jamais atteint et
la pièce reste durablement protégée.

Intérêt : déphaser et amortir l'onde de chaleur — ici un retard
de près d'une journée avant tout apport de chaleur à la pièce.

$\square$

**Commentaire du correcteur.** La valeur nulle avant $t_{f}$ surprend et doit être justifiée par l'isothermie de la zone solide — c'est une conséquence directe de $T_{0} = T_{int}$, cas particulier favorable que
la partie suivante abandonnera. L'« intérêt principal » demandé n'est pas de « réduire la puissance
» (on verra en Q52 que la valeur finale est inchangée) mais de la retarder : c'est la nuance que la
question cherche, et le cycle jour/nuit est l'argument qui la rend concrète.

**Q50**

**Stratégie.** L'équation différentielle fournie est de la forme $dx_{0}/dt = f(x_{0})$ : on étudie le signe
de $f$ et sa monotonie sur $]0,h[$ pour établir l'existence d'un point d'équilibre, puis on le calcule.
**Rédaction.** Posons, pour $x_{0} \in ]0,h[$,

$\frac{dx_{0}}{dt} = \frac{\lambda}{\rho\ell_{f}} g(x_{0}), g(x_{0}) = \frac{T_{ext} - T_{0}}{x_{0}} - \frac{T_{0} - T_{int}}{h - x_{0}},$

avec $T_{ext} - T_{0} = 6$ K $> 0$ et $T_{0} - T_{int} = 4$ K $> 0$.
Existence. Sur $]0,h[$, le premier terme est strictement décroissant (de $+\infty$ à $(T_{ext} - T_{0})/h$) et le
second, précédé du signe $-$, est également strictement décroissant (de $-(T_{0} - T_{int})/h$ à $-\infty$). Donc
$g$ est continue et strictement décroissante, avec

$lim_{+} g = +\infty > 0$ et $lim_{-} g = -\infty < 0.$
$x0\rightarrow0 x0\rightarrow h$

Par le théorème des valeurs intermédiaires appliqué à une fonction continue strictement monotone,
$g$ s'annule en un unique point $x_{0,max} \in ]0,h[$. Comme $dx_{0}/dt > 0$ pour $x_{0} < x_{0,max}$ et $< 0$ au-delà,
la position $x_{0,max}$ est un équilibre stable : partant de $x_{0}(0) = 0$, le front avance en ralentissant et
tend vers $x_{0,max}$ sans jamais le dépasser.
Valeur. $g(x_{0,max}) = 0$ s'écrit

$\frac{T_{ext} - T_{0}}{x_{0,max}} = \frac{T_{0} - T_{int}}{h - x_{0,max}} =\Rightarrow (T_{ext} - T_{0})(h - x_{0,max}) = (T_{0} - T_{int})x_{0,max},$

$T_{ext} - T_{0}$
$x_{0,max} = h = 0,200 \times \frac{30 - 24}{30 - 20} = 0,120 m = 120 mm.$
$T_{ext} - T_{int}$

Interprétation. L'annulation de $dx_{0}/dt$ signifie que le flux qui arrive au front par la zone liquide
est exactement évacué par la zone solide vers l'intérieur : plus rien n'est disponible pour fondre, la
fusion s'arrête. Le mur atteint un véritable régime stationnaire, avec un profil affine unique sur toute
l'épaisseur — la valeur $x_{0,max}$ n'est d'ailleurs rien d'autre que l'abscisse où ce profil stationnaire
passe par $T_{0} = 24 \circ C$. Une fraction du mur ( $40 \%$ de son épaisseur) reste définitivement solide : la
réserve de chaleur latente n'est jamais épuisée, mais elle n'est plus sollicitée. $\square$

$30$
$t = 1$ h profil final (front arrêté)
$28$
)
$\circ$ C $26$
(
$T 24$

$22$
$x0,max = 120$ mm
$20$
$0 50 100 150 200$
$x$ (mm)

**Figure 10** – Cas $T_{0} = 24 \circ$ C : le front s'arrête à $x_{0,max}$, où le profil stationnaire affine du mur
atteint la température de fusion.

**Commentaire du correcteur.** « Montrer que le front atteint une position limite » demande
un vrai argument d'existence : monotonie de $g$, changement de signe, stabilité. Se contenter de
poser $dx_{0}/dt = 0$ et de résoudre donne le bon nombre mais ne montre pas que le front y tend —
c'est la moitié de la question. L'interprétation par l'égalité des flux est attendue; celle par le profil
stationnaire est un bonus élégant et se vérifie d'un trait : $30 - 50 \times 0,120 = 24 \circ C$.

**Q51**

**Stratégie.** La puissance sortante est $-\lambda S \partial_{x}T$ évaluée en $x = h$, c'est-à-dire au dernier point
de la grille spatiale, d'indice `Nx-1`. On approche la dérivée par une différence finie décentrée avec le
point précédent, pour tous les instants à la fois grâce au découpage $\bigl($ en t $\bigr)$ ranches de `numpy`.
**Rédaction.** En $x = h$, la loi de Fourier donne $\Phi_{th,s}(t) = -\lambda S \frac{\partial T}{\partial x}$ , approchée par

$x=h$
$\bigl(\frac{\partial T}{\partial x}\bigr)_{x=h} \simeq \frac{T(h,t) - T(h - dx,t)}{dx} = \frac{T[Nx-1,k] - T[Nx-2,k]}{dx}.$

La ligne 15 s'écrit donc :
```
Pth = -Lambda*S*(T[Nx-1,:] - T[Nx-2,:])/dx
```
```
Pth = -Lambda*S*(T[Nx-1,:] - T[Nx-2,:])/dx
```
Le tableau `Pth` obtenu a la même longueur que `t` (une valeur par instant), ce qui le rend directement
traçable par `plt.plot(t, Pth)` à la ligne 18. Le signe « moins » assure que `Pth` est positif quand
la chaleur sort effectivement du mur (température décroissante avec $x$).
Vérification. Sur un profil stationnaire affine de $30$ à $20 \circ C$, cette expression rend $\lambda S \times 10/h =$
$2250$ W, en accord avec la Q41. $\square$

**Commentaire du correcteur.** Trois pièges de programmation : indexer le dernier point ( $x = h$
correspond à **Nx-1**, pas à **Nx**, ce qui lèverait une erreur d'indice); respecter la convention d'indexation
**T[i,k]** donnée par l'énoncé — inverser les deux indices donnerait un tableau de mauvaise taille; et
ne pas oublier le signe négatif de la loi de Fourier, ni la surface $S$ (sans elle, on calcule une densité de
flux en $W \cdot m^{-2}$, et le graphe serait 25 fois trop bas). Une boucle **for** sur les instants est acceptable
mais l'écriture vectorielle en tranche est plus proche de l'esprit du code fourni.

**Q52**

**Stratégie.** Décrire les deux courbes (départ, montée, plateau), prévoir la valeur limite par le
raisonnement stationnaire, puis répondre à la question de conception : ce qui agit sur le régime
permanent est la résistance thermique, pas l'inertie.
**Rédaction.** Lecture des deux courbes. Les deux partent de zéro (le mur est initialement isotherme
à $20 \circ C$, donc sans gradient en $x = h$).

— **Béton simple** (tirets) : montée rapide, plateau atteint en 6 à 8 h, cohérent avec le temps
caractéristique $\tau = h^{2}/D \simeq 13$ h de la Q40.
— **Béton composite** (trait plein) : montée beaucoup plus lente; à $22$ h la puissance n'est encore
que de $1,9$ kW et n'a pas atteint son plateau. La chaleur latente absorbée par la fusion progressive
des billes retarde l'établissement du régime.
Valeurs limites. Dans les deux cas, le régime final est un régime stationnaire de conduction à
travers 20 cm de matériau de conductivité $\lambda$, entre les faces à $30 \circ C$ et $20 \circ C$ — l'énoncé précise que
le composite a les mêmes caractéristiques physiques que le béton. Donc

$\Phi_{th,s}(\infty) = \frac{\lambda S (T_{ext} - T_{int})}{h} = 2,25 kW$ dans les deux cas.

On le vérifie sur le mur composite à partir de la Q50 : le flux traversant la zone solide vaut
$\frac{\lambda S(T_{0} - T_{int})}{h - x_{0,max}} = \frac{1,8 \times 25 \times 4}{0,080} = 2,25 kW$, identique.

Conclusion de conception. Le MCP ne change rien au régime permanent : il agit uniquement
sur le transitoire, en déphasant et en amortissant l'onde de chaleur. Pour diminuer la puissance
transmise en régime stationnaire, il faut augmenter la résistance thermique du mur :

Ajouter un isolant $:$ les $2 cm$ de panneau de la Q43 divisent $\Phi_{th}$ par $5,7 (2,25 kW \rightarrow 0,39 kW).$

La solution complète associe les deux : l'isolant abaisse le niveau permanent, le MCP écrête et retarde
les pointes de chaleur au cours du cycle jour/nuit. $\square$

**Commentaire du correcteur.** L'erreur à ne pas commettre est de croire que le mur composite
finit à une puissance plus basse : la figure 8(b) montre bien deux courbes tendant vers la même
asymptote, et la physique l'impose puisque $\lambda$ est inchangé. La question « quelle solution pour diminuer la puissance en régime stationnaire » attend donc l'isolation, avec le renvoi chiffré à la Q43 —
c'est le fil qui referme la partie D et, avec elle, le problème.

Fin du corrigé — 52 questions traitées.
