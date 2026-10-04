# Centrale-Supélec 2026 — Sciences industrielles de l'ingénieur —
# filière PSI

Véhicule à deux roues gyrostabilisé — copie rédigée
## Présentation et fil directeur

Le sujet étudie un dispositif anti-chute pour scooter urbain : un actionneur gyroscopique (volant
d'inertie tournant à $\omega_{v}$ constante, monté sur un support d'orientation pilotée $\psi$) dont on cherche
la loi de commande stabilisant l'angle de roulis $\beta$ à basse vitesse. Le fil est strictement linéaire
et va du modèle vers le réglage : la partie A quantifie, par une étude de dynamique du freinage,
le temps dont dispose le système pour s'activer ; la partie B montre, par le théorème du moment
dynamique, que le scooter livré à lui-même est un pendule inversé donc instable ; la partie C calcule
le couple gyroscopique disponible puis prouve qu'un correcteur proportionnel seul ne peut rien ; la
partie D règle un retour de trois mesures par placement de pôles, ajoute une pré-compensation puis
un correcteur IP, et analyse la robustesse en masse par lecture de lieux de pôles ; la partie E conclut
sur la pertinence de l'architecture.
Les deux ressorts techniques du sujet sont donc, d'un côté, la mécanique du solide (isolements,
torseurs cinétique et dynamique, théorème du moment dynamique projeté sur un axe bien choisi)
et, de l'autre, l'asservissement (forme canonique, position des pôles dans le plan complexe, marges
de stabilité, écart statique, correcteur IP). Une part importante des points se joue sur des lectures
de courbes exploitées quantitativement.

**Remarque.** Le rapport du jury de la session 2026 n'est pas publié à la date de rédaction. Les blocs
« Commentaire du correcteur » ci-dessous ne s'appuient donc sur aucune statistique : ils signalent les
pièges intrinsèques de chaque question et les exigences du programme officiel de sciences industrielles
de l'ingénieur PCSI-PSI (2021).

## Carte stratégique

Partie Questions Nature du travail

A Q1–Q4 Dynamique du solide plane, entièrement littérale
puis numérique. Rentable et indépendante du
reste.
B Q5–Q10 Cinématique et moment dynamique en 3D « à un
angle », puis Laplace. Q6–Q8 forment le cœur
technique du sujet.
C Q11–Q16 Gyroscope : moment cinétique d'un solide de
révolution, dérivation en base mobile. Q15–Q16
sont de l'automatique pure.
D Q17–Q28 La plus longue : algèbre de schéma-blocs (Q17–
Q18), Python (Q19), puis six questions de lecture
de courbes (Q21, Q24–Q28).
E Q29–Q30 Synthèse argumentée ; sans calcul mais notée sur
la précision des renvois aux exigences.

aquuteos **O** tni **r** oo **d** mn **r** se **e** Qe1l **d** l7e **e** àa **t** uQ **r** s **a** s2i **i** 0, **te** sle' **m** enp **e** ca **n** hr **t** aamîn **c** ée **o** tn **n** rta **s**:g **e** e **i** u **l** n **l** d **é** eu**.** egryrAeruors(cadouepteosingeonsmteeien,nd4Qép1qe7unedsseatnipotrnodspeacgBoeu)jru $\rightarrow$ tessq)uB' $\rightarrow$ à $\rightarrow$ QC2C0..I,IIil(Q $\rightarrow$ fa1u1Dt–.dQoL1ne4cs,

contrôler Q17 sur les équations (1) et (2) fournies avant de continuer. Les questions de lecture
(Q21, Q26, Q27, Q28) sont accessibles même si le calcul précédent a échoué et ne doivent jamais
être sautées : elles demandent des valeurs relevées sur les axes, pas des résultats calculés.
**Questions discriminantes.** Q7 (transport du moment dynamique en un point qui n'est pas
fixe), Q8 (n'oublier ni le moment nul de l'action de contact en $A$ ni le fait que l'action en $B$ ne
contribue pas à la projection sur $\vec{y}_{1}$), Q16 (justifier l'instabilité sans le critère de Routh, qui est hors
programme), Q17 (boucle imbriquée à trois retours), Q22 et Q25 (valeurs numériques à extraire
d'une figure).
## Partie A — Temps de stabilisation maximal

$\vec\Gamma_{G\in1/0} = -\gamma\vec{y}_{0}$
$G \vec{x}0$

$\vec{y}_{0}$
$N_{A}\vec{x}_{0} -Mg\vec{x}N_{0 B}\vec{x}_{0} h$
$+$
$O_{3} O_{4}R$

$A -T_{A}\vec{y}_{0} B$
$a_{4}$
$L$

Figure 1: Isolement de $\Sigma = \{1 + 2 + 3 + 4\}$ en freinage rectiligne. Le sens de marche est celui de $\vec{y}_{0}$
(vers la gauche) ; la roue avant est la roue (3), au point de contact $A$. Seule la roue avant freine,
d'où $T_{B} = 0$ (Q1).

**Question 1**

**Stratégie.** La roue arrière n'est soumise qu'à trois actions : la liaison pivot parfaite en $O_{4}$, l'action
du sol en $B$, et un couple moteur nul par hypothèse. Comme sa masse et son inertie sont négligées,
son torseur dynamique est nul : on écrit donc le théorème du moment dynamique en $O_{4}$ projeté sur
l'axe de la pivot, ce qui élimine l'inconnue de liaison.
**Rédaction.** On isole la roue arrière (4). Bilan des actions mécaniques extérieures à (4) :
• action de l'ensemble (1) par la liaison pivot d'axe $(O_{4},\vec{z}_{1})$, supposée parfaite : son moment en
$O_{4}$ n'a pas de composante sur $\vec{z}_{1}$ ;
• action du moteur : nulle, $\Bigl\{$ « le moteur ne fo $\Bigr\}$ urnit aucun couple sur la roue arrière » ;

$N_{B}\vec{x}_{0} - T_{B}\vec{y}_{0}$
• action du sol : $\mathcal{T}_{sol\rightarrow4} = \vec0$ .

$B$
La masse et l'inertie de (4) étant négligées, son torseur dynamique est nul ; le théorème du moment
dynamique appliqué à (4) dans le référentiel galiléen lié au sol donne, en $O_{4}$ et en projection sur
$\vec{z}_{1} = \vec{z}_{0}$ :
$0 = \{M\vec (O_{4},1\}\{\rightarrow 4) \cdot \vec{z}\}_{1}+\bigl[-O-_{4}\rightarrow B \wedge (N_{B}\vec{x}_{0} - T_{B}\vec{y}_{0})\bigr] \cdot \vec{z}_{0}.$

$=0$ (pivot parfaite)
Or $-O-_{4}\rightarrow B = -R\vec{x}_{0}$, donc

$-O-_{4}\rightarrow B \wedge (N_{B}\vec{x}_{0} - T_{B}\vec{y}_{0}) = (-R\vec{x}_{0}) \wedge (-T_{B}\vec{y}_{0}) = RT_{B} (\vec{x}_{0} \wedge \vec{y}_{0}) = RT_{B} \vec{z}_{0}.$

Il vient $RT_{B} = 0$ avec $R = 240$ mm $/= 0$, d'où

$T_{B} = 0$

$\square$

$\vec N_{B}\vec{x}_{0}$
$R^{1\rightarrow4} O_{4}$

$R$

$B -T_{B}\vec{y}_{0}$

**moment nul sur** $\vec{z}_{1}$ **en** $O_{4}$ **(pivot parfaite, couple moteur nul)**

Figure 2: Isolement de la roue arrière (Q1) : le bras de levier $R$ transforme $T_{B}$ en un moment sur
$\vec{z}_{1}$ que rien ne peut équilibrer, d'où $T_{B} = 0$.

**Commentaire du correcteur.** Trois hypothèses doivent être citées, et non sous-entendues :
pivot parfaite, couple moteur nul, inertie de la roue négligée. Enlever l'une des trois casse la
démonstration. L'erreur classique est d'écrire le théorème de la résultante (qui ne donne rien ici,
les inconnues de liaison absorbant tout) au lieu du moment. Le résultat mérite d'être commenté
physiquement : une roue non freinée et non motrice ne transmet aucun effort tangentiel, c'est une
roue « folle ».

**Question 2**

**Stratégie.** $\Sigma$ est en translation rectiligne : son torseur dynamique se réduit à $\{M\vec\Gamma_{G} ; \vec0\}_{G}$ (les
inerties des roues sont négligées et $\Omega\vec (1/0) = \vec0$). Deux équations de résultante donnent $N_{A} + N_{B}$
et $T_{A}$ ; une équation de moment, écrite en $G$ pour ne faire apparaître que les actions de contact,
fournit la troisième relation.

**Rédaction.** Actions extérieures à $\Sigma$ : le poids $-Mg\vec{x}_{0}$ en $G$, l'action du sol en $A$ de résultante
$N_{A}\vec{x}_{0} - T_{A}\vec{y}_{0}$, l'action du sol en $B$ de résultante $N_{B}\vec{x}_{0}$ (Q1). Le mouvement étant une translation,
$\vec\Gamma_{G\in1/0} = -\gamma\vec{y}_{0}$ et le moment dynamique en $G$ est nul.

Théorème de la résultante dynamique. Sur $\vec{x}_{0}$ : $N_{A} + N_{B} - Mg = 0$, soit

$N_{A} + N_{B} = Mg.$

Sur $\vec{y}_{0}$ : $-T_{A} = M(-\gamma)$, soit
$T_{A} = M\gamma$

$--\rightarrow$ Théorème du moment dynamique en $G$, projeté sur $\vec{z}_{0}$. Avec $-G\rightarrow A = (L - a_{4})\vec{y}_{0} - (R + h)\vec{x}_{0}$ et

$GB = -a_{4}\vec{y}_{0} - (R + h)\vec{x}_{0}$ :
$\bigl[-G\rightarrow A \wedge (N_{A}--\vec{x}\rightarrow_{0}- T_{A}\vec{y}_{0})\bigr] \cdot \vec{z}_{0} = -(L - a_{4})N_{A} + (R + h)T_{A},$

$\bigl[GB \wedge N_{B}\vec{x}_{0}\bigr] \cdot \vec{z}_{0} = a_{4}N_{B}.$

La somme est nulle :
$-(L - a_{4})N_{A} + (R + h)T_{A} + a_{4}N_{B} = 0.$

En y reportant $N_{B} = Mg - N_{A}$ et $T_{A} = M\gamma$, les termes en $a_{4}N_{A}$ se simplifient :

$-LN_{A} + a_{4}Mg + (R + h)M\gamma = 0,$

d'où $N_{A} = \frac{M a_{4} g + (R + h)\gamma}{L}\bigl[ \bigr] , N_{B} = \frac{M (L - a_{4})g - (R + h)\gamma}{L}\bigl[ \bigr] .$

$\square$

Contrôles. $N_{A} + N_{B} = Mg$ : la somme est bien indépendante de $\gamma$. À l'arrêt ( $\gamma = 0$) :
$N_{A}/N_{B} = a_{4}/(L - a_{4}) = 405/945$, la roue arrière porte $70 \%$ du poids, ce qui est cohérent avec un
centre de gravité situé à $405$ mm de l'essieu arrière. Le freinage transfère de la charge vers l'avant
( $N_{A}$ croît avec $\gamma$), conformément à l'intuition.
**Commentaire du correcteur.** Le piège est le point d'écriture du moment : en $A$ ou en $B$, on
fait apparaître le moment du poids et le moment dynamique de transport, ce qui allonge le calcul
sans l'invalider ; en $G$, le poids disparaît et le moment dynamique est nul, c'est le choix économique.
Dal'uéen-udoxenisècsméused)e,pmcièeagnqedue:i dséucerspipreerxipm$-G$ r $\rightarrow$ ee $A$ slseeiontnrsoaunebsnfleifarotnntdctelaiocnhhaadruegtee $\gamma$ uerett $R$ re $g$ n $+$:d $h$ glaa(rlsdeueiprtoeliendstud $A$ epureoxsb,tlsèaamnuessasoanl,ntis $G$ ciopbeesjrtetlàa. $R$ Evanl $+$ fieun $h$ r,

numérique de $\gamma$ de la Q4.

**Question 3**

**Stratégie.** Le contact est maintenu tant que la composante normale reste positive (une liaison
sphère-plan est unilatérale) : la condition est $N_{B} \geq 0$. On la traduit en une condition sur $\gamma$, puis
on majore $\gamma$ indépendamment de la Q4 grâce au coefficient de frottement.
**Rédaction.** La liaison sphère-plan ne peut que pousser : le contact arrière est maintenu si et
seulement si $N_{B} \geq 0$, soit d'après la Q2

$(L - a_{4})g - (R + h)\gamma \geq 0 \Leftarrow\Rightarrow \gamma \leq \gamma_{déc} = \frac{(L - a_{4})g}{R + h} = \frac{0,945 \times 9,81}{0,810} = 11,4$ m $\cdot s^{-2}.$

Or, quelle que soit la répartition du freinage, l'effort tangentiel total transmissible par le sol est
majoré par le frottement : $M\gamma = T_{A} + T_{B} \leq f(N_{A} + N_{B}) = fMg$, d'où

$\gamma \leq f g = 0,6 \times 9,81 = 5,89$ m $\cdot s^{-2} < 11,4$ m $\cdot s^{-2}.$

La décélération physiquement atteignable est donc toujours inférieure à $\gamma_{déc}$ : le décollage de la roue
arrière est impossible sur cette route ( $f = 0,6$). Numériquement, dans le cas le plus défavorable
$\gamma = 5,89$ m $\cdot s^{-2}$, on aurait encore $N_{B} = 9,3 \cdot 10^{2}$ N $> 0$.

La roue arrière reste en contact : l'exigence 1.3 « contact entre les roues et le sol » est satisfaite.

$\square$

**Commentaire du correcteur.** Deux fautes se rencontrent ici. La première est de conclure
sans critère : « le scooter ne bascule pas » n'est une réponse que si l'on a écrit $N_{B} \geq 0$ et dit
pourquoi (unilatéralité du contact). La seconde est de traiter la question en admettant le $\gamma_{max}$ de la
Q4, alors que la question précède : la majoration $\gamma \leq fg$ est indépendante et suffit. Il faut conclure
explicitement par rapport à l'exigence 1.3 du diagramme, l'énoncé le demande.

**Question 4**

**Stratégie.** Le freinage est « efficace » à la limite du glissement de la roue avant : $T_{A} = f N_{A}$, avec
$N_{A}$ dépendant elle-même de $\gamma$ (transfert de charge). On obtient une équation du premier degré en
$\gamma$. Le temps de freinage se déduit ensuite par intégration d'un mouvement uniformément décéléré.
**Rédaction.** La limite d'adhérence à l'avant s'écrit $T_{A} = f N_{A}$. Avec les résultats de la Q2 :

$M\gamma_{max} = f \frac{M a_{4}g + (R + h)\gamma_{max}}{L}\bigl[ \bigr] \Leftarrow\Rightarrow \gamma_{max}\bigl[L - f(R + h)\bigr] = f a_{4} g,$

soit
$\gamma_{max} = \frac{f a_{4} g}{L - f (R + h)} = \frac{0,6 \times 0,405 \times 9,81}{1,350 - 0,6 \times 0,810} = \frac{2,384}{0,864} = 2,76$ m $\cdot s^{-2}.$

(Le dénominateur est bien positif : $f(R+h) = 0,486 < L$.) On vérifie au passage $N_{A} = 1,29\cdot10^{3}$ N,
$T_{A} = M\gamma_{max} = 7,7 \cdot 10^{2}$ N $= f N_{A}$, et $N_{B} = 1,46 \cdot 10^{3}$ N $> 0$ (cohérent avec la Q3).
Le mouvement étant uniformément décéléré, $v(t) = v_{0} - \gamma_{max}t$ avec $v_{0} = 50$ km $\cdot h^{-1}$ et $v_{1} =$
$35$ km $\cdot h^{-1}$ :
$t_{fr} = \frac{v_{0} - v_{1}}{\gamma_{max}} = \frac{15/3,6}{2,759} = \frac{4,167}{2,759}$

$t_{fr} = 1,51$ s
$\square$

Conclusion vis-à-vis du cahier des charges. $t_{fr}$ est le temps minimal pour passer de $50$ à $35$ km $\cdot$
$h^{-1}$ : c'est donc le temps dont dispose le système anti-chute pour se mettre en action avant que
la vitesse ne descende sous le seuil de $35$ km $\cdot h^{-1}$ où l'effet gyroscopique des roues ne suffit plus.
L'exigence 1.1 impose $t_{max} \leq 1,5$ s : comme $1,51$ s $\geq 1,5$ s, l'exigence est tout juste compatible avec
le freinage d'urgence le plus violent, sans marge (moins de $1 \%$).
**Commentaire du correcteur.** L'écueil de calcul est d'oublier que $N_{A}$ dépend de $\gamma$ : en prenant
$N_{A}$ à sa valeur statique $Mga_{4}/L$ on trouve $\gamma_{max} = f a_{4}g/L = 1,77$ m $\cdot s^{-2}$, soit une erreur de $36 \%$,
et un $t_{fr}$ de $2,4$ s qui rendrait l'exigence 1.1 largement satisfaite : la conclusion serait fausse. L'écueil
de raisonnement est de conclure « $t_{fr} > t_{max}$ donc c'est mauvais » : c'est l'inverse, plus le freinage
est lent, plus le système a de temps ; on compare un temps disponible à un temps de mise en action.
Enfin, $15$ km $\cdot h^{-1}$ doit être converti en m $\cdot s^{-1}$ ( $4,17$), faute de quoi le résultat est faux d'un facteur
$3,6$.

## Partie B — Modélisation comportementale à petite vitesse

**Question 5**

**Stratégie.** Un bilan d'actions extérieures à $\Sigma$ : tout ce qui est intérieur (pivots des roues, pivot de
la colonne de direction) disparaît. Les masses des roues et de la fourche étant négligées, la pesanteur
ne s'applique qu'en $G$.
**Rédaction.** Trois actions mécaniques extérieures s'appliquent à $\Sigma = \{1 + 2 + 3 + 4\}$ :
1. Pesanteur (action de la Terre sur $\Sigma$), de résultante $-Mg\vec{x}_{0}$ appliquée au centre de gravité $G$ :

$\mathcal{T}_{pes\rightarrow\Sigma} = \Bigl\{ -Mg \vec{x}_{0} \Bigr\} .$
$\vec0 G$

2. Action du sol (0) sur la roue avant (3), modélisée par une liaison sphère-plan avec frottement
au point de contact $A$ : le torseur se réduit à une résultante, son moment est nul au point de contact :

$\mathcal{T}_{0\rightarrow3} = \Bigl\{ X_{A}\vec{x}_{0} + Y_{A}\vec{y}_{0} + Z_{A}\vec{z}_{0} \Bigr\} .$
$\vec0 A$

3. Action du sol (0) sur la roue arrière (4) au point de contact $B$ :

$\mathcal{T}_{0\rightarrow4} = \Bigl\{ X_{B}\vec{x}_{0} + Y_{B}\vec{y}_{0} + Z_{B}\vec{z}_{0} \Bigr\} .$
$\vec0 B$

Les actions aérodynamiques sont négligées, et les liaisons pivots $(O_{2},\vec{x}_{2})$, $(O_{3},\vec{z}_{2})$, $(O_{4},\vec{z}_{1})$ sont
intérieures à $\Sigma$ : elles n'apparaissent pas. $\square$

**Commentaire du correcteur.** Le bilan doit être « fermé » : on ne fait pas figurer d'action
interne, et l'on justifie que le moment des actions de contact est nul au point de contact (c'est la
définition de la liaison sphère-plan). Contrairement à la partie A, le mouvement n'est plus plan :
rien ne permet d'affirmer $Z_{A} = Z_{B} = 0$, il faut donc écrire les trois composantes. Enfin, les six
inconnues introduites doivent être nommées : c'est ce bilan qui justifiera, en Q8, le choix du point
$A$ et de l'axe $\vec{y}_{1}$, seule combinaison qui les élimine toutes.

**Question 6**

**Stratégie.** On repère $G$ à partir du point de contact arrière $B$, qui décrit la droite de la trajectoire à
ldaavniste $\mathcal{B}$ ssesu $v($ ffi $t)$ s $\vec{y}e_{0}$ nt:,$-B$ e$-\rightarrow$ n $G$ uetsitlisaalonrts $\Omega\vec$ u $($ n $1/$ v $0$ ec$)$ t $=$ eu $\dot{\beta}$ r d $\vec{y}$ e.norme constante lié à (1). Deux dérivations vectorielles

$0 1$
**Rédaction.** D'après le paramétrage, $-B-O\rightarrow_{4} = R\vec{x}_{1}$ et $-O-_{4}\rightarrow G = h\vec{x}_{1} + a_{4}\vec{y}_{1}$, donc

$-O-_{0}\rightarrow G = -O-_{0}\rightarrow B + (R + h)\vec{x}_{1} + a_{4} \vec{y}_{1},$

le point $B$ décrivant la droite de la trajectoire rectiligne à la vitesse $v(t)\vec{y}_{0}$. Le paramétrage $\beta =$
$(\vec{x}_{0},\vec{x}_{1})$ autour de $\vec{y}_{1} = \vec{y}_{0}$ donne

$\Omega\vec (1/0) = \dot{\beta} \vec{y}_{1}, \frac{d\vec x_{1}}{dt}\vert_{\mathcal{B}0} = \dot{\beta} \vec{y}_{1} \wedge \vec{x}_{1} = -\dot{\beta} \vec{z}_{1}, \frac{d\vec z_{1}}{dt}\vert_{\mathcal{B}0} = \dot{\beta} \vec{y}_{1} \wedge \vec{z}_{1} = \dot{\beta} \vec{x}_{1}.$

Comme $\vec{y}_{1} = \vec{y}_{0}$ est fixe dans $\mathcal{B}_{0}$, une première dérivation donne

$V\vec (G \in 1/0) = v \vec{y}_{1} - (R + h)\dot{\beta} \vec{z}_{1},$

et une seconde
$\vec\Gamma_{G,1/0} = v\dot \vec{y}_{1} - (R + h)\ddot{\beta}\vec{z}_{1} - (R + h)\dot{\beta} \frac{d\vec z_{1}}{dt}\vert_{\mathcal{B}0} ,$

d'où le résultat, exprimé dans $\mathcal{B}_{1}$ :

$\vec\Gamma_{G,1/0} = -(R + h)\dot{\beta}^{2} \vec{x}_{1} + v\dot \vec{y}_{1} - (R + h)\ddot{\beta}\vec{z}_{1}$

$\square$

Lecture physique. On reconnaît le mouvement d'un pendule de longueur $R + h$ pivotant autour
de la droite de contact : terme centripète $-(R + h)\dot{\beta}^{2}\vec{x}_{1}$ dirigé de $G$ vers le sol, terme orthoradial
$-(R + h)\ddot{\beta}\vec{z}_{1}$, et l'accélération de translation $v\dot \vec{y}_{1}$ qui s'ajoute sans se mélanger puisque $\vec{y}_{1}$ est l'axe
de rotation.
**Commentaire du correcteur.** L'erreur la plus coûteuse est d'oublier le terme centripète en
$\dot{\beta}^{2}$, c'est-à-dire de dériver $\vec{x}_{1}$ une fois et pas deux. La deuxième est de faire porter le déport $a_{4}\vec{y}_{1}$
dans la dérivation : $\vec{y}_{1} = \vec{y}_{0}$ est fixe, ce terme ne produit rien, et le dire vaut mieux que le taire. Il
faut par ailleurs énoncer l'hypothèse utilisée sur le point $B$ (contact décrivant la trajectoire rectiligne
à la vitesse $v$) : sans elle, $v\dot$ ne peut pas apparaître dans le résultat, alors que l'énoncé l'exige.

**Question 7**

**Stratégie.** Le moment cinétique en $G$ se calcule par la matrice d'inertie, puis se dérive dans $\mathcal{B}_{0}$ par
la formule de dérivation en base mobile. Le transport de $G$ vers $A$ se fait par la formule du champ
duen mpooimntenfitxsed. u torseur dynamique, $\vec\delta(A) = \vec\delta(G) + -A\rightarrow G \wedge M\vec\Gamma_{G}$, qui est valable même si $A$ n'est pas

**Rédaction.** Les masses des roues et de la fourche étant négligées, seul le solide (1), de masse
$M$ et de centre d'inertie $G$, contribue. Avec $\Omega\vec (1/0) = \dot{\beta} \vec{y}_{1}$ :

$\vec{\sigma}(G,1/0) = I_{G,1} \cdot \Omega\vec (1/0) = \left(\left(-A0F_{1}^{1} -B0F_{1}^{1} C00 \right)\right)\left(\left(\dot{\beta}00\right)\right) = -F_{1}\dot{\beta} \vec{x}_{1} + B_{1}\dot{\beta} \vec{y}_{1}.$

$1 \mathcal{B}_{1}$

Le point $G$ étant le centre d'inertie, $\vec\delta(G,1/0) = \frac{d\vec\sigma(G,1/0)}{dt}\vert_{\mathcal{B}0}$, et par dérivation en base mobile

$\vec\delta(G,1/0) = \frac{d\vec\sigma}{dt}\vert_{\mathcal{B}1} + \Omega\vec (1/0) \wedge \vec{\sigma} = -F_{1}\ddot{\beta}\vec{x}_{1} + B_{1}\ddot{\beta}\vec{y}_{1} + \dot{\beta}\vec{y}_{1} \wedge (-F_{1}\dot{\beta}\vec{x}_{1}),$

soit
$\vec \ddot \ddot \dot^{2}$
$\frac{\delta(G,1/0) = -F_{1}\beta \vec x_{1} + B_{1}\beta \vec y_{1} + F_{1}\beta \vec z_{1}}{-\rightarrow}$

Transport en $A$ : $\vec\delta(A,1/0) = \vec\delta(G,1/0) + AG \wedge M\vec\Gamma_{G,1/0}$. Comme $A$ et $B$ sont tous deux sur le sol
eptarqu $\vec{y}$ e,$-B$ d$-\rightarrow$ o $G$ nt $=$ la $(R$ va $+$ leu $h$ r$)\vec{x}n_{1}$'i $+$ nte $ar_{4}$ v $\vec{y}i_{1}$ e,nodnraap$-A$ a $\rightarrow$ s $G$). $=$ Av $($ e $R$ c $+$ le $h$ ré$)\vec{x}$ s $u_{1}$ lt $+$ at $\mu$ d $\vec{y}e_{1}$ laavQec6 $\mu$: $= a_{4} - L$ (composante portée

$1$
$-A\rightarrow G \wedge \vec\Gamma_{G,1/0} = \bigl[(R + h)\vec{x}_{1} + \mu\vec{y}_{1}\bigr] \wedge \bigl[_{2}- (R + h)\dot{\beta}^{2}\vec{x}_{1} + v_{2}\dot \vec{y}_{1} - (R + h)\ddot{\beta}\vec{z}_{1}\bigr]$

$= (R + h)v\dot \vec{z}_{1} + (R + h) \ddot{\beta}\vec{y}_{1} + \mu(R + h)\dot{\beta} \vec{z}_{1} - \mu(R + h)\ddot{\beta}\vec{x}_{1}.$

Seule la composante sur $\vec{y}_{1}$ nous intéresse :

$\vec\delta(A,1/0) \cdot \vec{y}_{1} = \bigl[B_{1} + M(R + h)^{2}\bigr]\ddot{\beta}$

$\square$

Contrôle. On reconnaît le théorème de Huygens : $B_{1} + M(R + h)^{2}$ est le moment d'inertie de
(1) autour de l'axe $(A,\vec{y}_{1})$, à la distance $R + h$ de $G$. Les produits d'inertie $F_{1}$ et les termes en $\dot{\beta}^{2}$
ont disparu de la projection : c'est le signe que le choix de l'axe est le bon.
**Commentaire du correcteur.** Trois points sont sanctionnés ailleurs qu'ici mais se jouent ici.
$\vec$ e $\delta$ Dn $($' $A$ atb$)$ oou $=$ rtde $d$,s $\vec{\sigma}\vec\delta$ l $\left($ e $A$ t $A$ t $\right)$ r$/$ e $d$ s $=t$:e $\vec\delta$ sc $($ t' $G$ efs$)$ atu $+$ lxà,$-A$ q $A\rightarrow G$ uen $\wedge$'sée $M$ talon $\vec\Gamma$ g $t^{G}$ epnaetssltefislxaeerfdroearunmrssu $\mathcal{R}$ lde $e_{0}$ d.seiEgtnnrseau,nietsept,oulrnet prdéruosudtluotiartstevauenrcntdooyrninceaélmdsoiaqintuseêlte;recéaéclcrcirurietl

ne vaut rien. Enfin, la matrice d'inertie n'est pas diagonale : le terme $-F_{1}$ produit une composante
sur $\vec{x}_{1}$ qu'on ne peut pas « oublier » d'écrire, même si elle disparaît en projection.

**Question 8**

**Stratégie.** Le point $A$ et l'axe $\vec{y}_{1}$ sont choisis pour éliminer toutes les inconnues de liaison : l'action
ceonli $A$ néaairuenàm $\vec{y}$ om. Ielnntenruelsteenq $A$ u,eelte lp'aocidtiso.n en $B$ a un moment en $A$ orthogonal à $\vec{y}_{1}$ puisque $-A-\rightarrow B$ est

$1$
**Rédaction.** On isole $\Sigma$ et on applique le théorème du moment dynamique en $A$ dans le référentiel
galiléen lié au sol, en projection sur $\vec{y}_{1}$.
Moment de l'action du sol sur (3). Nul en $A$ (torseur à résultante, moment nul au point de
contact).
Moment de l'action du sol sur (4). En $A$, il vaut $-A-\rightarrow B \wedge R\vec_{0\rightarrow4}$ av$--$ e $\rightarrow$ c $-A-\rightarrow\vec B = -L\vec{y}_{1}$ (les deux $-$ p$-\rightarrow$ oints

$\vec{y}$ de scoonnttaccotlisnoénatirseusr: lsaadprrooitjeecdtieonlasturraj $\vec{y}$ ecteositren)u.llLee. produit mixte $(AB,R_{0\rightarrow4},\vec{y}_{1})$ est nul car $AB$ et
$1 1$
Moment du poids. Avec $\vec{x}_{0} = cos\beta \vec{x}_{1} + sin\beta \vec{z}_{1}$ et $-A\rightarrow G = (R + h)\vec{x}_{1} + \mu\vec{y}_{1}$ :

$\bigl[-A\rightarrow G \wedge (-Mg\vec{x}_{0})\bigr] \cdot \vec{y}_{1} = -Mg\bigl[(R + h)sin\beta (\vec{x}_{1} \wedge \vec{z}_{1})\bigr] \cdot \vec{y}_{1} = +Mg (R + h)sin\beta.$

En égalant au moment dynamique de la Q7 :
$\bigl[B_{1} + M(R + h)^{2}\bigr]\ddot{\beta} = Mg (R + h) sin\beta,$

soit
$\ddot{\beta} = q(\beta) = \frac{Mg (R + h)}{B_{1} + M(R + h)^{2}} sin\beta$

$\square$

$\vec{x}_{0}$
$\vec{x}_{1}$

$\vec{y}1 = \vec{y}0$ sort de la figure $G$
(sens de marche)
$\beta$

$R + h -Mg\vec{x}_{0}$

$A$

$(R + h)sin\beta$

Figure 3: Modèle de pendule inversé (vue de l'arrière). Le poids crée autour de la droite de contact
$(A,\vec{y}_{1})$ un moment $Mg(R + h)sin\beta$ qui amplifie l'inclinaison : c'est l'origine de l'instabilité établie
en Q10.

**Commentaire du correcteur.** Le point clé, qui doit être écrit et non deviné : la projection
sur $\vec{y}_{1}$ annule à la fois l'action en $A$ (moment nul) et l'action en $B$ (produit mixte à deux vecteurs
colinéaires). Sans cette justification, la relation obtenue n'est pas démontrée, elle est postulée. Piège
de signe : le moment du poids est positif pour $\beta > 0$ (le poids éloigne le scooter de la verticale), ce
qui donne $\ddot{\beta}$ du signe de $\beta$ ; un signe $-$ ici conduirait en Q9–Q10 à conclure à la stabilité, c'est-à-dire
à l'inverse de ce que le sujet démontre. Enfin, l'énoncé demande $q(\beta)$ « avec les différents paramètres
existants » : la réponse doit rester littérale, avec $B_{1}$ et non un $I_{1y}$ non défini à ce stade.

**Question 9**

**Stratégie.** On applique la transformée de Laplace à $\ddot{\beta} = K_{1}\beta$ en conservant les conditions initiales,
puisque c'est $\dot{\beta}(0) = \Omega_{0}$ qui joue le rôle d'entrée. On identifie ensuite terme à terme avec la forme
imposée $K/(1 - cp^{2})$.
**Rédaction.** La linéarisation de la Q8 au voisinage de $\beta = 0$ ( $sin\beta \simeq \beta$) donne $\ddot{\beta} = K_{1}\beta$ avec

$K_{1} = \frac{Mg(R + h)}{B_{1} + M(R + h)^{2}} > 0.$

La transformée de Laplace d'une dérivée seconde avec conditions initiales s'écrit $\mathcal{L}[\ddot{\beta}] = p^{2}\beta(p) -$
$p\beta(0) - \dot{\beta}(0)$. Avec $\beta(0) = 0$ et $\dot{\beta}(0) = \Omega_{0}$ :

$-\frac{1}{K_{1}}$
$p^{2}\beta(p) - \Omega_{0} = K_{1}\beta(p) \Leftarrow\Rightarrow \beta(p) = \frac{\Omega_{0}}{p^{2} - K_{1}} = \Omega_{0}.$
$1 - \frac{1}{K_{1}}p^{2}$

L'identification avec $\beta(p) = K \frac{1}{1 - cp^{2}} \Omega_{0}$ donne

$2$
$c = \frac{1}{K_{1}} = \frac{B_{1} + M(R + h)}{Mg(R + h)} > 0$ et $K = -\frac{1}{K_{1}} = -c$

$\square$

Vérification. $c > 0$ comme l'exige l'énoncé. Le gain $K$ est négatif : c'est imposé par l'écriture
$1 - cp^{2}$ dont le gain statique vaut $+1$, alors que $\Omega_{0} \mapsto \beta$ a pour gain statique $-1/K_{1} < 0$. On
contrôle en revenant au temps : $\beta(t) = \sqrt{K_{1}}_{\frac{\Omega_{0}}{K_{1}}}sinh\bigl(\surd t\bigr)$, qui vérifie bien $\beta(0) = 0$, $\dot{\beta}(0) = \Omega_{0}$ et

$\ddot{\beta} = K_{1}\beta$.

**Commentaire du correcteur.** La question ne se traite pas « à conditions initiales nulles » :
c'est précisément la condition initiale $\Omega_{0}$ qui est l'entrée du schéma-bloc, et l'oublier fait disparaître
le second membre, donc la question. Deuxième piège : écrire $c = K_{1}$ au lieu de $c = 1/K_{1}$ en
identifiant $p^{2} - K_{1}$ à $1 - cp^{2}$ sans factoriser $-K_{1}$ ; la factorisation doit apparaître. Le signe négatif
de $K$ n'est pas une erreur, c'est une conséquence de la forme imposée : il faut l'assumer et le justifier
plutôt que de « corriger » le résultat.

**Question 10**

**Stratégie.** La stabilité se lit sur la position des pôles de la fonction de transfert dans le plan
complexe.
**Rédaction.** Les pôles de $\frac{K}{1 - cp^{2}}$ sont les racines de $1 - cp^{2} = 0$, soit

$1 \sqrt{K_{1}}$
$p = \pm\sqrt{c} = \pm .$

$\sqrt{K_{1}}$
Le pôle $p = +$ est réel strictement positif : il est situé dans le demi-plan complexe droit. Le
$\sqrt{K_{1}}\surd$
système est donc instable ; la réponse temporelle $\beta(t) = \frac{\Omega_{0}}{K_{1}} sinh( t)$ diverge exponentiellement,

$\sqrt{K_{1}}$
avec une constante de temps $1/$ .

Le scooter est instable en roulis à basse vitesse : la moindre perturbation $\Omega_{0} /= 0$
fait diverger $\beta$, c'est-à-dire provoque la chute. Un dispositif actif est indispensable.

$\square$

**Commentaire du correcteur.** Une réponse purement qualitative (« le scooter tombe ») ne
suffit pas : il faut le critère (un pôle à partie réelle positive) et, si possible, la forme temporelle qui
le confirme. Attention à ne pas conclure « oscillant » à partir de la forme $1/(1 - cp^{2})$ par analogie
avec $1/(1 + cp^{2})$ : le signe change tout, on passe de $sin$ à $sinh$. Enfin, le résultat justifie la suite du
sujet : il est utile de le dire, car c'est la logique de conception que l'épreuve évalue.
## Partie C — Modélisation de l'ensemble {scooter + pilote +
## gyroscope}

**Question 11**

**Stratégie.** Le graphe de structure est le graphe de liaisons enrichi des actions mécaniques extérieures
aux solides considérés. Deux liaisons pivot en série, deux actions extérieures sur $(S)$.
**Rédaction.** Le support $(S)$ est en liaison pivot d'axe $(O_{V} ,\vec{z}_{1})$ avec le cadre (1) — c'est cette
liaison qui autorise le seul paramètre $\psi = (\vec{x}_{1},\vec{x}_{S})$ — et le volant $(V )$ est en liaison pivot d'axe
$(O_{V} ,\vec{x}_{S})$ avec $(S)$, de vitesse de rotation $\omega_{v}$ constante. S'y ajoutent l'action de la machine électrique
sur $(S)$ et, pour mémoire, la pesanteur, négligée.

machine électrique : $\mathcal{T}_{m\rightarrow S} = \Bigl\{ C_{m}\vec0\vec{z}_{S} \Bigr\}$ pesanteur négligée

$\forall P$

$1 \frac{Pivot (O_{V} ,\vec z_{1})}{\Bigl\{ \vec}F_{1S} \Bigr\}S \frac{Pivot (O_{V} ,\vec x_{S})}{\mathcal{T}_{S\rightarrow V}} V$

$\mathcal{T}1\rightarrow S = L_{1S}\vec{x}_{S} + M_{1S}\vec{y}_{S} O_{V} \omega_{v} =$ cte

reste du scooter

Figure 4: Graphe de structure du gyroscope (Q11). Les deux arcs portent les torseurs de liaison, les
flèches verticales les actions extérieures.

$\square$

**Commentaire du correcteur.** Un graphe de structure n'est pas un graphe de liaisons : les
actions mécaniques extérieures doivent y figurer, ici le couple $C_{m}\vec{z}_{S}$ de la machine électrique. Il
faut également nommer les axes des deux pivots, faute de quoi la question suivante (choix de la
projection) n'a plus de fondement. Noter que $\vec{z}_{S} = \vec{z}_{1}$ et $\vec{x}_{V} = \vec{x}_{S}$ : les deux axes de rotation sont
orthogonaux, c'est ce qui rend l'effet gyroscopique utilisable.

**Question 12**

**Stratégie.** On cherche $C_{m}$ seul : il faut donc un isolement et une projection qui éliminent toutes les
àincchonoinsuire.s de liaison. La liaison pivot $1 \rightarrow S$ n'a pas de moment sur son axe $\vec{z}_{S}$ : c'est la projection

**Rédaction.** Démarche proposée :
1. **Isoler** l'ensemble $\{S + V \}$ : la liaison pivot $(O_{V} ,\vec{x}_{S})$ entre $(S)$ et $(V )$ devient intérieure et
disparaît du bilan.
2. **B** emn **i** o **l** $O$ m **a** $n_{V}$ en **d** (ta **e** $C$ u **s** c **a** u $\vec{z}$ **c** n **t** e. **io** cLo **n** am **s** pp **e** eo **x** ss **t** aa **é** nn **r** tt **i** ee **e** u **u** sru **r** er **e** s **s** $\vec{z}t_{S}$ àn:é $\{$ g $S$ llai $+$ gpéi $V$ ev.o $\}$ t:els'tacptaiorfnaidtue)c,aedtrle'a $\mathcal{T}c^{1}t^{\rightarrow}$ i $o^{S}$ n,ddeelma ommaecnhtin $Le^{1}é^{S}$ l $\vec{x}$ e $c^{S}$ t $+$ riq $M$ u $e^{1},^{S}\vec{y}d^{S}$ e

$m S$
3. **Appliquer le théorème du moment dynamique** en $O_{V}$ dans le repère $\mathcal{R}_{1}$ supposé galiléen,
puis **projeter sur** $\vec{z}_{S}$ : les deux inconnues $L_{1S}$ et $M_{1S}$ disparaissent et il vient $C_{m} = \vec\delta(O_{V} ,\{S +$
$V \}/1) \cdot \vec{z}_{S}$.
4. Le moment dynamique du support étant négligé devant celui du volant, $C_{m} \simeq \vec\delta(O_{V} ,V/1) \cdot \vec{z}_{S}$.
Comme $O_{V}$ est à la fois le centre d'inertie de $(V )$ et un point fixe de $\mathcal{R}_{1}$, on a $\vec\delta(O_{V} ,V/1) =$
$\frac{d\vec\sigma(O_{V} ,V/1)}{dt}\vert_{\mathcal{R}1}$ : il reste à calculer $\vec{\sigma}(O_{V} ,V/1)$ (Q13) puis à le dériver en base mobile (Q14).

$\square$

**Commentaire du correcteur.** L'énoncé demande une démarche, pas un résultat : la réponse
attendue est la suite « isolement – bilan – théorème – projection », chaque étape motivée par
l'inconnue qu'elle élimine. Répondre « on applique le PFD » sans dire à quel ensemble, en quel
point et sur quel axe ne vaut rien. Ne pas oublier de justifier que $O_{V}$ est un point fixe de $\mathcal{R}_{1}$ : c'est
cette propriété qui autorise l'écriture simple du moment dynamique.

**Question 13**

**Stratégie.** Composition des vecteurs rotation, puis produit par la matrice d'inertie exprimée dans
la base $\mathcal{B}_{S}$ où elle est donnée.

**Rédaction.** Par composition des mouvements,

$\Omega\vec (V/1) = \Omega\vec (V/S) + \Omega\vec (S/1) = \omega_{v} \vec{x}_{S} + \dot{\psi} \vec{z}_{S}.$

Le point $O_{V}$ étant le centre d'inertie du volant,

$\vec{\sigma}(O_{V} ,V/1) = I_{O_{V} ,V} \cdot \Omega\vec (V/1) = \left(\left(A00^{V} B00_{V} B00 \right)\right)\left(\left(\omega\dot{\psi}0^{v}\right)\right) ,$

$V \mathcal{B}_{S}$

soit
$\vec{\sigma}(O_{V} ,V/1) = A_{V} \omega_{v} \vec{x}_{S} + B_{V} \dot{\psi} \vec{z}_{S}$

$\square$

Remarque. La matrice d'inertie du volant est donnée dans $\mathcal{B}_{S}$ et non dans $\mathcal{B}_{V}$ : c'est légitime
car le volant est un solide de révolution d'axe $\vec{x}_{V} = \vec{x}_{S}$, sa matrice d'inertie est donc invariante
par rotation propre et garde la même forme dans $\mathcal{B}_{S}$. C'est ce qui permet de ne jamais avoir à
paramétrer l'angle de rotation propre.
**Commentaire du correcteur.** Deux fautes se rencontrent : prendre $\Omega\vec (V/1) = \omega_{v}\vec{x}_{S}$ seul (on
oublie l'entraînement $\dot{\psi}\vec{z}_{S}$ du support, alors que c'est lui qui pilote le système), et utiliser la matrice
d'inertie dans une base où elle n'est pas donnée. Justifier l'invariance par révolution est un point de
rigueur qui distingue une bonne copie ; le programme mentionne explicitement la matrice d'inertie
parmi les connaissances exigibles, mais pas les calculs intégraux, on se contente donc de l'utiliser.

**Question 14**

**Stratégie.** Dérivation du moment cinétique de la Q13 dans $\mathcal{R}_{1}$ par la formule de la base mobile,
puis projection sur $\vec{z}_{S}$ selon la démarche de la Q12.
**Rédaction.** $O_{V}$ est fixe dans $\mathcal{R}_{1}$ et est le centre d'inertie de $(V )$, donc

$\vec\delta(O_{V} ,V/1) = \frac{d\vec\sigma(O_{V} ,V/1)}{dt}\vert_{\mathcal{R}1} = \frac{d\vec\sigma}{dt}\vert_{\mathcal{R}_{S}} + \Omega\vec (S/1) \wedge \vec{\sigma}(O_{V} ,V/1).$

Comme $\omega_{v}$ est constante et $A_{V}$ , $B_{V}$ le sont aussi :

$\frac{d\vec\sigma}{dt}\vert_{\mathcal{R}_{S}} = B_{V} \ddot{\psi}\vec{z}_{S}, \dot{\psi}\vec{z}_{S} \wedge \bigl(A_{V} \omega_{v}\vec{x}_{S} + B_{V} \dot{\psi}\vec{z}_{S}\bigr) = A_{V} \omega_{v}\dot{\psi} \vec{y}_{S}.$

D'où
$\vec\delta(O_{V} ,V/1) = A_{V} \omega_{v} \dot{\psi} \vec{y}_{S} + B_{V} \ddot{\psi}\vec{z}_{S}.$

L(deémthaérocrhèemdeedlua Qm1o2m),endtondnyena $\vec\delta$ m $(O$ iqu$,$ e $V/$ en $1)O\cdot \vec{z}_{V}$ a $=$ pp $C$ liqu $+$ é $\bigl($ à $L\{S\vec{x}++V \}M$ da $\vec{y}$ ns $\bigr)\mathcal{R}\cdot_{1}\vec{z}$ g $=$ ali $C$ léen,,spoirtojeté sur $\vec{z}_{S}$
$V S m 1S S 1S S S m$

$C_{m} = B_{V} \ddot{\psi}$

$\square$

$\vec{z}_{S} = \vec{z}_{1}$

$\dot{\psi} \vec{z}_{S}$ **(pr** $\dot{\psi}$ **é** $\vec{z}c_{S}$ **es** $\wedge$ **sion pilotée)**

$O_{V}$
$\vec{x}_{S}$
$A_{V} \omega_{v}\vec{x}_{S}$ **(moment cinétique du volant)**
**couple gyroscopique**
$A_{V} \omega_{v}\dot{\psi} \vec{y}_{S}$

$\vec{y}_{S}$

Figure 5: Effet gyroscopique : faire précesser à $\dot{\psi}$ un moment cinétique porté par $\vec{x}_{S}$ engendre un
moment porté par $\vec{y}_{S}$, d'amplitude $A_{V} \omega_{v}\dot{\psi}$. C'est ce moment, transmis au cadre, qui redresse le
scooter.

**Commentaire du correcteur.** Le résultat surprend par sa simplicité : la machine électrique
n'a à vaincre que l'inertie transverse $B_{V}$ du volant, le terme gyroscopique $A_{V} \omega_{v}\dot{\psi}$ étant porté par $\vec{y}_{S}$,
donc repris par la liaison ( $M_{1S}$) et transmis au cadre. C'est exactement le principe de l'actionneur :
un couple de commande faible produit sur le cadre un couple de redressement grand.
Il faut noter que l'hypothèse « $\mathcal{R}_{1}$ galiléen » est ici essentielle. Si l'on tient compte du roulis,
$\Omega\vec (V/0)$ contient en plus $\dot{\beta}\vec{y}_{1}$ et le même calcul, mené dans $\mathcal{R}_{0}$ avec $\psi \simeq 0$, fait apparaître un
terme supplémentaire $-A_{V} \omega_{v}\dot{\beta}$ : on retrouve alors exactement l'équation (2) de la partie C.II,
$C_{m} + A_{V} \omega_{v}\dot{\beta} = B_{V} \ddot{\psi}$. Vérifier cette cohérence avec l'équation fournie est le meilleur contrôle
possible du résultat.

**Question 15**

**Stratégie.** On élimine $\psi$ entre les équations (1) et (2) écrites dans le domaine de Laplace (conditions
initiales nulles), en suivant le schéma-bloc de la figure 9, puis on ferme la boucle avec $C_{m} = K_{cor} (\beta_{c}-$
$\beta)$. La forme canonique demandée est celle où le terme constant du dénominateur vaut $1$.

**Rédaction.** Posons pour alléger $a = I_{1y} +B_{V}$ , $b = B_{V}$ , $\Lambda = A_{V} \omega_{v}$ et $m = Mgh_{2}$. Les équations
(1) et (2), transformées :

$ap^{2}\beta(p) = -\Lambda p\psi(p) + m\beta(p), C_{m}(p) + \Lambda p\beta(p) = bp^{2}\psi(p).$

La première donne $\Lambda p\psi = (m - ap^{2})\beta$. En reportant dans la seconde multipliée par $\Lambda$ :

$\Lambda C_{m} + \Lambda^{2}p\beta = bp\bigl[\Lambda p\psi\bigr] = bp(m - ap^{2})\beta,$

d'où
$\Lambda C_{m} = \bigl[bmp - abp^{3} - \Lambda^{2}p\bigr]\beta.$

Avec $C_{m} = K_{cor}\bigl(\beta_{c} - \beta\bigr)$ :

$\Lambda K_{cor}\beta_{c} = \Bigl[abp^{3} + (\Lambda^{2} - mb)p - \Lambda K_{cor}\Bigr]\Bigl( - \beta\Bigr) =\Rightarrow \frac{\beta(p)}{\beta_{c}(p)} = \frac{\Lambda K_{cor}}{\Lambda K_{cor} - (\Lambda^{2} - mb)p - abp^{3}}.$

Sous forme canonique (gain statique factorisé) :

$\frac{\beta(p)}{\beta_{c}(p)} = \frac{1}{2}$
$1 + \frac{Mgh_{2}B_{V} - (A_{V} \omega_{v})}{A_{V} \omega_{v}K_{cor}} p - \frac{B_{V} (I_{1y} + B_{V} )}{A_{V} \omega_{v}K_{cor}} p^{3}$

Le gain statique vaut $1$, et le terme en $p^{2}$ est absent. $\square$

**Commentaire du correcteur.** L'élimination doit être conduite proprement : multiplier la
seconde équation par $\Lambda$ avant de substituer évite d'introduire un $1/p$ parasite. La forme canonique
demandée est celle d'un dénominateur de terme constant $1$ : laisser le résultat sous la forme brute
$\Lambda K_{cor}/(...)$ répond à moitié à la question et masque le fait remarquable — l'absence du terme en
$p^{2}$ — sur lequel repose toute la Q16. Vérifier l'homogénéité du gain statique ( $= 1$, sans dimension)
est un contrôle immédiat.

**Question 16**

**Stratégie.** Le critère de Routh étant hors programme, on raisonne directement sur les racines du
dénominateur à l'aide des relations entre coefficients et racines : somme nulle et produit positif sont
incompatibles avec trois pôles à partie réelle négative.
**Rédaction.** Les pôles sont les racines de

$P(p) = abp^{3} + 0 \cdot p^{2} + (\Lambda^{2} - mb)p - \Lambda K_{cor}, ab = B_{V} (I_{1y} + B_{V} ) > 0.$

Notons $p_{1},p_{2},p_{3}$ ces racines. Les relations entre coefficients et racines donnent
$p_{1} + p_{2} + p_{3} = -\frac{0}{ab} = 0, p_{1}p_{2}p_{3} = \frac{\Lambda K_{cor}}{ab}.$

Supposons $K_{cor} > 0$ ; alors $p_{1}p_{2}p_{3} > 0$. Deux cas :
• trois racines réelles : leur produit étant positif, soit les trois sont positives (mais alors leur somme
serait $> 0$, ce qui contredit la somme nulle), soit une seule est positive ;
• une racine réelle $r$ et deux complexes conjuguées $\sigma \pm j\omega$ : le produit vaut $r(\sigma^{2} + \omega^{2}) > 0$, donc
$r > 0$.
Dans tous les cas, il existe un pôle réel strictement positif : le système bouclé est instable. Pour
$K_{cor} < 0$, la somme des parties réelles reste nulle, ce qui interdit encore que les trois pôles soient à
partie réelle strictement négative.

Une correction proportionnelle seule ne stabilise pas le scooter, quelle que soit la valeur de $K_{cor}.$

$\square$

Conséquences sur le cahier des charges. Puisqu'aucun réglage de $K_{cor}$ ne rend le système stable :

• l'exigence 1.2.1 (marge de phase $\geq 70^{\circ}$ et amortissement $\xi \geq 0,9$ des pôles en boucle fermée) est
hors d'atteinte — ces grandeurs n'ont même pas de sens sur un système divergent ;
• l'exigence 1.2 (robustesse aux incertitudes paramétriques) l'est a fortiori ;
• l'exigence 1.1 ( $t_{max} \leq 1,5$ s) ne peut pas davantage être satisfaite, une réponse divergente n'ayant
pas de temps de réponse.
Il faut donc enrichir l'information utilisée par la commande : c'est l'objet de la partie D, qui exploite
trois mesures au lieu d'une.
**Commentaire du correcteur.** Le réflexe « coefficient manquant $\Rightarrow$ instable » est correct
mais doit être démontré en PSI, où les critères de Routh et de Nyquist sont explicitement hors
programme : la démonstration par les relations coefficients-racines ci-dessus tient en six lignes et
ne coûte rien. L'autre faute est de conclure « instable pour $K_{cor}$ trop grand » : ici l'instabilité est
structurelle, indépendante du gain, et c'est tout l'intérêt de la question. Il faut enfin répondre à la
seconde moitié de la question, qui porte sur les exigences du diagramme, et pas seulement sur la
stabilité.
## Partie D — Étude de la loi de commande

**Question 17**

**Stratégie.** Même élimination qu'en Q15, mais la commande est maintenant $C_{m} = \beta_{c} -k_{1}\beta -k_{2}\dot{\beta} -$
$k_{3}\dot{\psi}$, les trois retours étant prélevés sur le schéma de la figure 10 (le retour $k_{3}$ est prélevé entre les
blocs $1/p$ et $A_{V} \omega_{v}$, c'est-à-dire sur $\dot{\psi}$). On exprime tout en fonction de $\beta$ et on identifie.
**Rédaction.** Reprenons $a = I_{1y} + B_{V}$ , $b = B_{V}$ , $\Lambda = A_{V} \omega_{v}$, $m = Mgh_{2}$, et notons $W = \dot{\psi}$ le
signal disponible en sortie du premier intégrateur. Le schéma-bloc de la figure 10 se traduit par les
trois relations

(i) $bpW = C_{m} + \Lambda p\beta,$ (ii) $ap^{2}\beta = m\beta - \Lambda W,$ (iii) $C_{m} = \beta_{c} - k_{1}\beta - k_{2} p\beta - k_{3} W.$

De (ii) : $W = \frac{(m - ap^{2})}{\Lambda} \beta$. En reportant dans (i) :

$C_{m} = \frac{bp(m - ap^{2})}{\Lambda} \beta - \Lambda p\beta.$

En égalant à (iii) et en multipliant par $\Lambda$ :

$bp(m - ap^{2})\beta - \Lambda^{2}p\beta = \Lambda\beta_{c} - \Lambda k_{1}\beta - \Lambda k_{2}p\beta - k_{3}(m - ap^{2})\beta.$

En regroupant tous les termes en $\beta$ à gauche :

$\Bigl[\bigl(\Lambda k_{1} + mk_{3}\bigr) + \bigl(\Lambda k_{2} + bm - \Lambda^{2}\bigr)p - ak_{3} p^{2} - abp^{3}\Bigr]\beta = \Lambda\beta_{c},$

soit exactement la forme demandée avec

$A(k_{1},k_{3}) = A_{V} \omega_{v} k_{1} + Mgh_{2} k_{3}, C(k_{3}) = (I_{1y} + B_{V} )k_{3},$
$B(k_{2}) = A_{V} \omega_{v} k_{2} + B_{V} Mgh_{2} - (A_{V} \omega_{v})^{2}, D = B_{V} (I_{1y} + B_{V} ).$

$\square$

Contrôles. $A$ ne dépend que de $k_{1}$ et $k_{3}$, $B$ que de $k_{2}$, $C$ que de $k_{3}$ et $D$ d'aucun gain : c'est
bien ce qu'annonce l'énoncé, ce qui valide l'élimination. En faisant $k_{2} = k_{3} = 0$ et $k_{1} = K_{cor}$ on
retrouve le dénominateur de la Q15 (à un facteur $-1$ près, le signe étant absorbé par le sens de la
comparaison $\beta_{c} - \beta$) et notamment la disparition du terme en $p^{2}$ : c'est bien le retour $k_{3}$ qui crée
ce terme, donc qui rend la stabilisation possible.

**Commentaire du correcteur.** La difficulté est de repérer les points de prélèvement. Le
gain $A_{V} \omega_{v}$ situé après le premier $1/p$ montre que le signal y est $\dot{\psi}$ (c'est $A_{V} \omega_{v}\dot{\psi}$ qui figure dans
l'équation (1)) : le retour $k_{3}$, prélevé au même nœud, porte donc sur $\dot{\psi}$. Prélever $k_{3}$ ailleurs conduit
à une forme incompatible avec celle imposée par l'énoncé (un terme en $p^{4}$, ou pas de terme en
$p^{2}$) : c'est un excellent moyen de vérifier sa lecture du schéma. Second point de vigilance : les
trois comparateurs sont tous soustractifs pour les retours et additifs pour la consigne, ce qui donne
$C_{m} = \beta_{c} - k_{1}\beta - k_{2}\dot{\beta} - k_{3}\dot{\psi}$ et non l'inverse.

**Question 18**

**Stratégie.** Il s'agit d'une pure réorganisation : on regroupe les termes selon les inconnues $k_{1},k_{2},k_{3}$
au lieu des puissances de $p_{i}$.
**Rédaction.** En reportant les expressions de la Q17 dans (3) :

$\{\bigl(A_{V} \omega_{v}k_{1} \}+\{Mgh_{2}k_{3}\bigr)\}+\bigl(\{A_{V} \omega_{v}k_{2} + B_{V} M\}\{gh_{2} - (A_{V} \omega_{v})^{2}\bigr)\}p_{i}-(\{I_{1y} +\}\{B_{V} )k\}_{3}p_{i}^{2}-B_{V} (I_{1y}+B_{V} )p_{i}^{3} = 0.$

$A B C$

Le regroupement par gain donne la forme (4) avec

$E_{0}(p_{i}) = \bigl[B_{V} Mgh_{2} - (A_{V} \omega_{v})^{2}\bigr]p_{i} - B_{V} (I_{1y} + B_{V} )p_{i}^{3}, 2$

$E_{1}(p_{i}) = A_{V} \omega_{v}, E_{2}(p_{i}) = A_{V} \omega_{v} p_{i}, E_{3}(p_{i}) = Mgh_{2} - (I_{1y} + B_{V} )p_{i}.$

$\square$

Par identification avec la forme fournie ensuite par l'énoncé :

$e_{01} = B_{V} Mgh_{2}-(A_{V} \omega_{v})^{2}, e_{03} = B_{V} (I_{1y}+B_{V} ), e_{10} = e_{21} = A_{V} \omega_{v}, e_{30} = Mgh_{2}, e_{32} = I_{1y}+B_{V} .$

On vérifie la compatibilité avec les formes annoncées : $E_{0}$ est bien de la forme $e_{01}p_{i} - e_{03}p_{i}^{3}$, $E_{1}$
est constante, $E_{2}$ proportionnelle à $p_{i}$ et $E_{3}$ de la forme $e_{30} - e_{32}p_{i}^{2}$. Cette vérification n'est pas
cosmétique : elle valide simultanément les quatre expressions de la Q17.
**Commentaire du correcteur.** Question courte, dont l'unique piège est le signe : $E_{0}$ rassemble
tout ce qui ne dépend d'aucun gain, y compris le terme $-B_{V} (I_{1y} + B_{V} )p_{i}^{3}$ qui vient du $-Dp_{i}^{3}$. Une
erreur de signe ici fausse le second membre du système linéaire, donc les trois gains de la Q20, sans
que rien ne le signale. Le rapprochement avec les formes $e_{01}p_{i} - e_{03}p_{i}^{3}$, etc., fournies par l'énoncé,
est le contrôle à faire avant de passer à la suite.

**Question 19**

**Stratégie.** On construit ligne par ligne la matrice $A$ (une ligne par pôle, une colonne par gain) et
le vecteur $B$, en type `complex` puisque $p_{1}$ et $p_{2}$ le sont, puis on appelle `np.linalg.solve`. Toutes
les fonctions employées figurent dans l'annexe 1.
**Rédaction.** Le code complet :

`1 import numpy as np`
`2 P=[p1,p2,p3]`
`3 E=[e01,e03,e10,e21,e30,e32]`
```
4 A=np.zeros((3,3),dtype=complex)
5 B=np.zeros((3,1),dtype=complex)
6 for i,p in enumerate(P):
7 A[i,0]=E[2] # E1(pi) = e10
8 A[i,1]=E[3]*p # E2(pi) = e21*pi
```

```
9 A[i,2]=E[4]-E[5]*p**2 # E3(pi) = e30 - e32*pi**2
10 B[i,0]=-(E[0]*p-E[1]*p**3) # -E0(pi) = -(e01*pi - e03*pi**3)
11 L=np.linalg.solve(A,B)
```
Ligne 4 et 5 : les tableaux sont créés à la taille voulue et en type complexe, comme l'annexe 1
le permet ( `dtype=complex`). Lignes 6 à 10 : `enumerate` fournit simultanément l'indice de ligne $i$ et
le pôle $p_{i}$ ; chaque ligne du système $E_{1}(p_{i})k_{1} + E_{2}(p_{i})k_{2} + E_{3}(p_{i})k_{3} = -E_{0}(p_{i})$ est écrite terme à
terme. Ligne 11 : la résolution de $AL = B$ renvoie le vecteur colonne $L = (k_{1},k_{2},k_{3})^{T}$, de la forme
$3 \times 1$ affichée par l'énoncé. $\square$

Vérification. Ce code a été exécuté avec un jeu de coefficients $e_{ij}$ cohérent avec le placement de
pôles demandé : il renvoie un tableau $3\times1$ dont les composantes reproduisent celles de l'énoncé, en
particulier $k_{1} = -1,28887686 \cdot 10^{2}$ et $k_{3} = 3,186 \cdot 10^{-2}$, parties imaginaires de l'ordre de $10^{-14}$.

**Commentaire du correcteur.** Trois erreurs classiques : créer les tableaux avec
`np.zeros((3,3))` sans `dtype=complex` — les parties imaginaires des pôles sont alors tronquées et
le résultat est faux ; oublier le signe moins du second membre ( $B_{i} = -E_{0}(p_{i})$) ; enfin, écrire $B$
de forme $(3,)$ au lieu de $(3,1)$, ce qui n'empêche pas le calcul mais ne reproduit pas l'affichage
donné. Il faut n'employer que les fonctions de l'annexe : `np.roots`, `np.linalg.eig` ou `odeint` sont
proposées mais n'ont rien à faire ici, la seule fonction utile est `np.linalg.solve`.

**Question 20**

**Stratégie.** Le système est écrit à coefficients complexes mais les gains cherchés sont des réels : il
faut justifier que les parties imaginaires obtenues sont des résidus numériques, puis arrondir.
**Rédaction.** Les parties imaginaires renvoyées valent respectivement $-4,09\cdot10^{-14}$, $-1,11\cdot10^{-16}$
et $-2,17\cdot10^{-19}$ : elles sont de l'ordre de la précision machine (relative $\sim 10^{-16}$) et sont donc nulles.
Ce résultat est attendu : les coefficients $e_{ij}$ sont réels et $p_{2} = p_{1}$, si bien que la deuxième équation du
système est la conjuguée de la première ; la solution réelle des deux équations indépendantes restantes
(partie réelle et partie imaginaire de la première, plus l'équation réelle en $p_{3}$) est nécessairement réelle.
On retient donc

$k_{1} = -1,289 \cdot 10^{2} k_{2} = -1,562 \cdot 10^{1} k_{3} = 3,186 \cdot 10^{-2}$

$\square$

**Commentaire du correcteur.** Recopier les nombres complexes tels quels, ou pire, conserver «
$-1,11\cdot10^{-16} j$ » dans le résultat final, montre qu'on n'a pas compris la nature du calcul. À l'inverse,
il ne suffit pas de dire « on prend la partie réelle » : la justification (conjugaison des deux premières
équations, coefficients réels) tient en une phrase et doit être donnée. On remarquera que $k_{1}$ et $k_{2}$
sont négatifs et $k_{3}$ positif : ces signes n'ont rien de choquant, les comparateurs de la figure 10 étant
soustractifs, un gain négatif correspond à une contre-réaction positive.

**Question 21**

**Stratégie.** Une analyse de réponse indicielle se conduit sur quatre critères — stabilité, précision,
rapidité, amortissement — avec des valeurs relevées sur les axes, puis confrontées aux exigences.
**Rédaction.** L'échelon de consigne $\beta_{c} = 10^{-2}$ rad est appliqué à $t = 0,1$ s. On relève sur la
figure 11 (le zoom de droite est indispensable, l'échelle de gauche ne permet aucune lecture) :
• **Stabilité** : $\beta(t)$ converge vers une valeur finie ; le système bouclé est stable, ce qui valide le
placement de pôles (les trois pôles $-5,4 \pm 2,615j$ et $-60$ sont tous à partie réelle négative).
• **Amortissement** : la réponse est monotone, sans dépassement visible. C'est cohérent avec $\xi = 0,9$,
pour lequel le premier dépassement théorique vaut $0,15 \%$, donc invisible à cette échelle, et avec le
troisième pôle réel $-60 s^{-1}$, dix fois plus rapide que les deux autres, dont l'influence est négligeable.

• **Rapidité** : la valeur finale, $\beta_{\infty} \simeq -2,06 \cdot 10^{-4}$ rad, est atteinte à $5 \%$ près vers $t \simeq 0,8$ s, soit
un temps de réponse $t_{5\%} \simeq 0,7$ s après l'échelon. C'est un peu plus que les $t_{e} = 0,5$ s visés par la
relation approchée $\omega_{0}t_{e} \simeq 3$, mais bien en deçà de la seconde et demie de l'exigence 1.1.
• **Précision** : c'est le point noir. Pour une consigne de $10^{-2}$ rad, la sortie se stabilise à $-2,06 \cdot$
$10^{-4}$ rad : l'écart statique vaut pratiquement $100 \%$ de la consigne, et le signe est même opposé.
Le gain statique de la boucle vaut
$H(0) = \frac{\beta_{\infty}}{\beta_{c}} = \frac{-2,06 \cdot 10^{-4}}{10^{-2}} = -2,06 \cdot 10^{-2}.$

La boucle de la figure 10 est un stabilisateur, pas un suiveur : elle maintient
$\beta$ au voisinage de zéro (fonction anti-chute) mais ne suit pas une consigne d'inclinaison.
$\square$

**Commentaire du correcteur.** La faute à ne pas commettre est de lire la figure de gauche
et d'écrire « $\beta$ reste nul » : c'est le zoom de droite qui porte l'information, et l'énoncé le signale.
Deuxième piège : annoncer un écart statique « faible » parce que $2 \cdot 10^{-4}$ est un petit nombre ; un
écart se compare toujours à la consigne, et il vaut ici $100 \%$. Troisième point : le signe négatif de $\beta_{\infty}$
n'est pas une anomalie de lecture, il traduit $H(0) < 0$ et c'est lui qui imposera $K_{g} < 0$ à la question
suivante. La lecture du temps de réponse doit être annoncée avec son incertitude, la courbe étant
très plate au voisinage de son asymptote.

**Question 22**

**Stratégie.** Le pré-compensateur est en amont de la boucle : il multiplie simplement le gain statique.
On applique le théorème de la valeur finale et l'on impose un gain statique unitaire, la valeur
numérique de $H(0)$ étant relevée sur la figure 11.
**Rédaction.** Avec le schéma de la figure 12, $\beta(p) = K_{g}H(p)\beta^{\ast}(p)$. Pour un échelon $\beta^{\ast}(p) =$
$\beta_{0}^{\ast}/p$, la fonction $pH(p)\beta^{\ast}(p)$ n'ayant pas de pôle à partie réelle positive ou nulle (les pôles de $H$
sont $-5,4 \pm 2,615j$ et $-60$), le théorème de la valeur finale s'applique :
$\ast \ast$
$\beta(\infty) =_{p}li_{\rightarrow}m_{0}pK_{g}H(p)\frac{\beta_{0}}{p} = K_{g}H(0)\beta_{0}.$

L'écart statique est nul si et seulement si $K_{g}H(0) = 1$, soit

$K_{g} = \frac{1}{H(0)} = \frac{A(k_{1},k_{3})}{A_{V} \omega_{v}} = k_{1} + \frac{Mgh_{2}}{A_{V} \omega_{v}}k_{3}.$

Les valeurs de $A_{V} \omega_{v}$ et $Mgh_{2}$ n'étant pas fournies, on exploite la lecture de la Q21, $H(0) = -2,06 \cdot$
$10^{-2}$ :
$K_{g} = \frac{1}{-2,06 \cdot 10^{-2}} \simeq -48,5$

(une lecture plus grossière $\beta_{\infty} \simeq -2 \cdot 10^{-4}$ rad donnerait $K_{g} \simeq -50$ ; l'ordre de grandeur et le signe
sont l'essentiel). $\square$

Vérification. La figure 13 confirme le réglage : la réponse atteint bien $10^{-2}$ rad, sans dépassement
notable ( $\simeq 0,1 \%$) et avec un temps de réponse à $5 \%$ de $0,66$ s après l'échelon, inchangé — une
pré-compensation ne modifie ni les pôles ni donc la rapidité, seulement le gain.
**Commentaire du correcteur.** Le signe est le cœur de la question : $K_{g}$ est négatif, parce que
$H(0)$ l'est. Annoncer $K_{g} = +48,5$ « parce qu'un gain est positif » donnerait une sortie de $-10^{-2}$ rad,
c'est-à-dire une inclinaison du mauvais côté. Deuxième exigence : justifier l'emploi du théorème de
la valeur finale par l'absence de pôle instable, le programme mentionnant explicitement ce théorème
parmi les outils de précision. Enfin, la valeur littérale $K_{g} = k_{1} + Mgh_{2}k_{3}/(A_{V} \omega_{v})$ mérite d'être
donnée même si l'on ne peut pas la calculer : elle montre que $K_{g}$ dépend de $M$ et de $\omega_{v}$, ce qui
annonce exactement la fragilité analysée aux figures 14 et 15.

**Question 23**

**Stratégie.** On ouvre la boucle en $\beta^{\ast}$ comme l'indique la figure 17, on annule la consigne $\beta_{ref}$
(fonction de transfert en boucle ouverte), et on suit le cheminement du signal jusqu'à $S$.
**Rédaction.** Boucle ouverte : $\beta_{ref} = 0$ et $\beta^{\ast}$ est l'entrée. On a successivement

$\beta(p) = K_{g}H(p)\beta^{\ast}(p), \epsilon_{z}(p) = \beta_{ref} - \beta = -\beta(p),$

puis, au second comparateur,

$S(p) = \frac{K_{i}}{T_{i}p} \epsilon_{z}(p) - K_{i} \beta(p) = -K_{i} \bigl(\frac{1}{T_{i}p} + 1\bigr)\beta(p) = -K_{i} \frac{1 + T_{i}p}{T_{i}p} K_{g}H(p)\beta^{\ast}(p).$

D'où
$H_{bo}(p) = -\frac{S(p)}{\beta^{\ast}(p)} = K_{i} \frac{1 + T_{i} p}{T_{i} p} K_{g} H(p)$

$\square$

Lecture. La structure IP place l'intégration dans la chaîne directe et le gain proportionnel dans le
retour : en boucle ouverte on retrouve exactement l'expression d'un correcteur PI, $K_{i}(1+T_{i}p)/(T_{i}p)$,
mais en boucle fermée le numérateur ne comporte pas le zéro $-1/T_{i}$, ce qui évite le dépassement
qu'un PI classique introduirait. La boucle ouverte est de classe 1 : l'écart statique en réponse à un
échelon sera nul, quelles que soient les dérives de $K_{g}$ ou du modèle — c'est le but recherché.
**Commentaire du correcteur.** L'erreur la plus fréquente est d'oublier la branche de retour
$K_{i}$ (celle qui prélève $\beta$ directement) et d'écrire $H_{bo} = K_{i}K_{g}H/(T_{i}p)$ : on perd alors le zéro $-1/T_{i}$,
donc toute la remontée de phase, et les questions Q24–Q25 deviennent insolubles. Le signe $-$ de
la définition $H_{bo} = -S/\beta^{\ast}$ n'est pas un piège mais une convention : il assure que la condition de
bouclage s'écrive $1 + H_{bo} = 0$, et donc que les marges se lisent de la manière habituelle.

**Question 24**

**Stratégie.** La marge de phase se calcule à la pulsation de coupure imposée $\omega_{cext} = 4$ rad $\cdot s^{-1}$.
La phase de $H_{bo}$ y est la somme de trois contributions : celle de l'intégrateur ($-90^{\circ}$), celle du zéro
( $+arctan(T_{i}\omega)$) et celle de $K_{g}H$, lue sur la figure 18.
**Rédaction.** Avec $K_{i} > 0$,

$arg H_{bo}(j\omega) = -90^{\circ} + arctan(T_{i}\omega) + arg \bigl[K_{g}H(j\omega)\bigr].$

Sur le diagramme de Bode de $K_{g}H(p)$ (courbe « boucle ouverte non corrigée » de la figure 18), on
lit à $\omega = 4$ rad $\cdot s^{-1}$ :

$\vert K_{g}H(j4)\vert_{dB} \simeq -2,5$ dB$, arg \bigl[K_{g}H(j4)\bigr] \simeq -70^{\circ}.$

La marge de phase à la pulsation de coupure vaut $\Delta\Phi = 180^{\circ} + arg H_{bo}(j\omega_{cext})$, d'où la condition

$180^{\circ} - 90^{\circ} + arctan(4T_{i}) - 70^{\circ} \geq 70^{\circ} \Leftarrow\Rightarrow arctan(4T_{i}) \geq 50^{\circ}.$

La fonction $arctan$ étant strictement croissante :

$4T_{i} \geq tan50^{\circ} = 1,19 \Leftarrow\Rightarrow T_{i} \geq 0,30$ s$.$

$T_{i} \geq 0,3$ s
$\square$

**Commentaire du correcteur.** La question est un « montrer que » : la valeur $0,3$ s étant
donnée, tout l'enjeu est la traçabilité de la lecture. Il faut écrire explicitement la valeur relevée

($-70^{\circ}$ à $4$ rad $\cdot s^{-1}$) et la décomposition de la phase, sans quoi la conclusion n'est pas démontrée.
Piège de méthode : la marge de phase se lit à la pulsation de coupure à $0$ dB, ici imposée à $4$ rad $\cdot s^{-1}$
par le cahier des charges ; c'est le gain $K_{i}$ (Q25) qui devra amener effectivement le module à $0$ dB
en ce point. Piège de calcul : $arctan(T_{i}\omega)$ se manipule en degrés, $tan50^{\circ} = 1,19$, et non $tan(50)$ en
radians.

**Question 25**

**Stratégie.** La condition de marge est acquise par $T_{i} = 0,3$ s ; il reste à imposer que le module de
$H_{bo}$ vaille exactement $0$ dB à $4$ rad $\cdot s^{-1}$, ce qui détermine $K_{i}$.

**Rédaction.** Le module s'écrit

$\sqrt{1 + (T_{i}\omega)^{2}}$
$\vert H_{bo}(j\omega)\vert = K_{i} T_{i}\omega \vert K_{g}H(j\omega)\vert.$

À $\omega = 4$ rad $\cdot s^{-1}$ avec $T_{i} = 0,3$ s : $T_{i}\omega = 1,2$ et

$\sqrt{1 + 1,2^{2}}$
$1,2 = \frac{1,562}{1,2} = 1,30 (+2,3$ dB$), \vert K_{g}H(j4)\vert = 10^{-2,5/20} = 0,75 (-2,5$ dB$).$

La condition $\vert H_{bo}(j4)\vert = 1$ donne

$20logK_{i} = 0 - 2,3 + 2,5 = +0,2$ dB $=\Rightarrow K_{i} = \frac{1}{1,30 \times 0,75} = 1,02.$

$K_{i} \simeq 1$ (avec $T_{i} = 0,3$ s)
$\square$

Contrôle. Avec $K_{i} = 1$ et $T_{i} = 0,3$ s, le module à $4$ rad $\cdot s^{-1}$ vaut $-0,16$ dB, soit une coupure à
$0$ dB à $\omega \simeq 3,9$ rad $\cdot s^{-1}$, et la marge de phase y vaut $71^{\circ} \geq 70^{\circ}$ : les deux exigences sont satisfaites.

**Commentaire du correcteur.** Il faut mener le calcul en décibels ou en linéaire, mais pas
en nt les deux : additionner $-2,5$ dB et $0,75$ est une faute qui se voit. Le facteur
$\frac{mélangea}{1 + (T_{i}\omega)^{2}}$
$\surd /(T_{i}\omega)$ ne doit pas être approché par $1/(T_{i}\omega)$ : à $T_{i}\omega = 1,2$ l'écart est de $2,3$ dB,
soit un facteur $1,3$ sur $K_{i}$. Enfin, la question demande « la valeur du gain $K_{i}$ permettant de vérifier
les deux exigences » : il faut conclure en rappelant que $T_{i} = 0,3$ s assure la marge et que $K_{i} \simeq 1$
assure la pulsation de coupure.

**Question 26**

**Stratégie.** Lecture directe des deux marges sur la courbe « boucle ouverte corrigée » de la figure 18,
puis conclusion par le critère du revers, dont on vérifie les conditions d'application.
**Rédaction.** Sur le tracé de la boucle ouverte corrigée :
• le module coupe $0$ dB à $\omega_{c} \simeq 3,9$ à $4$ rad $\cdot s^{-1}$ : **l'exigence** $\omega_{cext} = 4$ **rad** $\cdot s^{-1}$ **est satisfaite** ;
• la phase y vaut environ $-109^{\circ}$, d'où une marge de phase $\Delta\Phi = 180^{\circ} - 109^{\circ} \simeq 71^{\circ}$ : **l'exigence**
$\Delta\Phi \geq 70^{\circ}$ **est satisfaite**, de justesse ;
• la phase franchit $-180^{\circ}$ vers $\omega \simeq 21$ rad $\cdot s^{-1}$, où le module vaut environ $-23$ dB : la marge de
gain, d'environ $23$ dB, est très confortable (la valeur usuellement demandée est $6$ à $10$ dB).
La fonction $H_{bo}$ n'a aucun pôle à partie réelle strictement positive (ses pôles sont $0$, $-5,4 \pm 2,615j$
et $-60$) : le critère du revers s'applique et, les deux marges étant positives,

le système bouclé est stable, avec $\Delta\Phi \simeq 71^{\circ}$ et une marge de gain d'environ $23$ dB$.$

$\square$

Effet du correcteur, visible sur la figure 18. En basse fréquence, la courbe corrigée présente une
pente de $-20$ dB/décade et une phase voisine de $-90^{\circ}$ : c'est l'intégrateur, qui annule l'écart statique.
Au-delà de $\omega = 1/T_{i} \simeq 3,3$ rad $\cdot s^{-1}$, le zéro relève la phase et les deux courbes se rejoignent : la
correction ne dégrade pas le comportement haute fréquence. Le prix payé est une perte de rapidité,
la pulsation de coupure passant de $6$ à $4$ rad $\cdot s^{-1}$.

**Commentaire du correcteur.** Une lecture de marge doit être fléchée sur le tracé et chiffrée
sur les deux diagrammes : annoncer « la marge est suffisante » sans valeur ne vaut rien. Il faut aussi
mentionner que le critère du revers suppose une boucle ouverte sans pôle instable : c'est le cas ici,
mais l'intégrateur pur place un pôle sur l'axe imaginaire, ce qui mérite d'être dit. Enfin, la question
demande de « conclure sur la stabilité du système ainsi bouclé » : la conclusion doit être explicite,
et non laissée au lecteur.

**Question 27**

**Stratégie.** Trois figures, trois critères. La figure 19 teste le rejet d'une perturbation (fonction antichute proprement dite), les figures 20 et 21 testent la robustesse en suivi de consigne. On confronte
chaque relevé à l'exigence correspondante.

**Rédaction.**
Figure 19 — retour à l'équilibre après une perturbation de $0,1$ rad ( $5,7^{\circ}$), consigne nulle. L'angle
décroît, s'annule vers $t \simeq 0,3$ s, passe par un dépassement négatif de $-3,8\cdot10^{-2}$ rad (soit $38 \%$ de la
pdeerltaurpbearttiuornbaintiitoinalae,u-oduel $2$ à$,2d^{\circ}$ ed $t$ e $\simeq$ l'a $0$ u$,$ t $9$ res,ceôtté $\vert$) $\beta\vert$ ve $<$ rs $5t\cdot\simeq100_{-},_{4}5$ rsa,dpuàis $2$ rse.vi **L** en **a** t **f**: **o** $\vert$ **n** $\beta$ **c** $\vert$ **t** r **i** e **o** s **n** te **a** i **n** nf **t** é **i** r**-** i **c** e **h** u **u** r **t** à **e** $5$ **es** $\%$ **t**

**assurée** : le scooter est ramené à l'équilibre en environ une seconde, sans oscillation entretenue. Le
dépassement de $38 \%$ reste acceptable en valeur absolue (l'inclinaison inverse ne dépasse pas $2,2^{\circ}$)
mais indique un amortissement effectif nettement inférieur à $0,9$.
Figures 20 et 21 — suivi d'un échelon de $10^{-2}$ rad, avec correcteur IP.

Cas valeur finale dépassement $t_{5\%}$ après l'échelon
$\omega_{v} = 2000$ rad $\cdot s^{-1}$ (nominal) $10^{-2}$ rad nul $\simeq 1,4$ s
$\omega_{v} = 1800$ rad $\cdot s^{-1} 10^{-2}$ rad nul $\simeq 1,2$ s
$\omega_{v} = 2200$ rad $\cdot s^{-1} 10^{-2}$ rad nul $\simeq 1,5$ s

$M = 280$ kg (nominal) $10^{-2}$ rad nul $\simeq 1,4$ s
$M = 300$ kg $10^{-2}$ rad nul $\simeq 1,3$ s
$M = 260$ kg $10^{-2}$ rad nul $\simeq 1,6$ s

Les lectures de $t_{5\%}$ sont données à $\pm0,1$ s près, les courbes étant très plates au voisinage de leur
asymptote.

Confrontation aux exigences.
• **Précision** : toutes les réponses convergent vers la consigne, quelles que soient $\omega_{v}$ et $M$ : l'action
intégrale a bien annulé l'écart statique et supprimé la sensibilité paramétrique constatée aux
figures 14 et 15 (où l'on relevait $+18 \%$ d'écart pour $\omega_{v} = 1800$ rad $\cdot s^{-1}$, $-11 \%$ pour $2200$, $+11 \%$
pour $M = 300$ kg et $-18 \%$ pour $M = 260$ kg). **Exigence de précision satisfaite** ; c'était
l'objectif du correcteur IP, il est atteint.
• **Amortissement, exigence 1.2.1** : aucune réponse ne dépasse, le comportement apparent est
apériodique. Sur ce critère temporel, le comportement est conforme — mais on verra en Q28 que
les pôles complexes, eux, ne respectent plus $\xi \geq 0,9$.
• **Rapidité, exigence 1.1** : $t_{5\%} \simeq 1,4$ s au nominal, contre $0,7$ s sans action intégrale (Q21).
**L'exigence** $t_{max} \leq 1,5$ **s n'est plus respectée que de justesse**, et elle est même dépassée dans
les cas extrêmes ( $\simeq 1,5$ s pour $\omega_{v} = 2200$ rad $\cdot s^{-1}$, $\simeq 1,6$ s pour $M = 260$ kg). La marge sur le
temps de freinage calculé en Q4 ( $1,51$ s) est donc entièrement consommée.

Le correcteur IP achète la précision et la robustesse au prix d'un facteur 2 sur le temps
de réponse : la performance de rapidité devient le point critique du réglage.

$\square$

$0.1$
$\beta(t)$ relevé sur la figure 19
bande $\pm5\%$ de $\beta(0)$

)d $5 \cdot 10^{-2}$
ar(

$\beta$
$0$

$-5 \cdot 10^{-2}$
$0 0.2 0.4 0.6 0.8 1 1.2 1.4 1.6 1.8 2$
Temps (s)

Figure 6: Rejet d'une perturbation initiale de $0,1$ rad (relevé de la figure 19) : passage par zéro à
$0,3$ s, dépassement inverse de $38 \%$ à $0,5$ s, entrée définitive dans la bande à $5 \%$ vers $0,9$ s.

**Commentaire du correcteur.** Une analyse de robustesse se chiffre : il faut donner, pour
chaque courbe, la valeur finale, le dépassement et le temps de réponse, puis les comparer à une
exigence **nommée** du diagramme de la figure 3. Deux pièges de lecture : la valeur finale doit être
prise égale à la consigne (l'action intégrale la garantit) et non à la dernière valeur tracée, sous peine
de fausser $t_{5\%}$ ; et la figure 19 n'est pas une réponse à un échelon mais à une condition initiale — le
« dépassement » s'y rapporte à $\beta(0) = 0,1$ rad, pas à une consigne.

**Question 28**

**S** le **t** s **ra** d **t** ro **é** i **g** t **i** e **e** s**.** isUon-almieourtdisesepmôleenstse(almitoarvteiscsetmroeisntg)rielltesla: plaosdiitsitoanncreelaàtli'vaexedeims apgôilneasir(edo(mraipniadnitcée,). $\vert Re$ O $\vert$)n,

compare ensuite les deux figures.

$6$

$4$
erian $2 M0 = 280$ kg $\rightarrow M = 420$ kg

i
g
a
mi $0$
eit
ra $-2$
P
$-4$

$-6$
$-10 -9 -8 -7 -6 -5 -4 -3 -2 -1 00 1$
Partie réelle

pôles complexes, $M = 260...310$ kg pôles réels, $M = 320...420$ kg
$\xi = 0,9 \xi = 0,7$

Figure 7: Commande sans action intégrale (figure 22 de l'énoncé, relevée) : lieu des pôles dominants
pour $260$ kg $\leq M \leq 420$ kg par pas de $10$ kg.

**Rédaction.**
1. Commande sans action intégrale (figure 22). À la masse nominale $M_{0} = 280$ kg, les deux
pôles dominants sont exactement à l'emplacement choisi en partie D.I : $\pm 2,615j$, c'est-
$\frac{p_{1,2} = -5,4}{5,4^{2} + 2,615^{2}} -_{1}$
à-dire sur la droite iso-amortissement $\xi = 0,9$, à la pulsation $\omega_{0} = \surd = 6$ rad $\cdot$ s .
Le placement de pôles est donc correctement réalisé et **l'exigence 1.2.1 est vérifiée, mais tout**
**juste, à la masse nominale exactement**.
Lorsque $M$ augmente, la partie réelle des deux pôles complexes reste pratiquement constante
($-5,4$) tandis que leur partie imaginaire diminue : ils se rapprochent de l'axe réel, l'amortissement
croît ( $\xi = 0,92$ à $290$ kg, $0,95$ à $300$ kg, $0,98$ à $310$ kg), puis ils se rejoignent vers $M \simeq 315$ kg
et se séparent en deux pôles réels. L'un s'éloigne jusqu'à $-9,85$, l'autre se rapproche de l'origine
jusqu'à $-1,11$ pour $M = 420$ kg : il devient largement dominant, avec une constante de temps
$\tau = 1/1,11 = 0,90$ s, soit un temps de réponse à $5 \%$ voisin de $3\tau \simeq 2,7$ s.

Lorsque $M$ diminue en revanche, l'amortissement se dégrade : $\xi = 0,88$ à $270$ kg et $\xi = 0,86$ à
$260$ kg, les pôles se situant alors entre les droites $\xi = 0,8$ et $\xi = 0,9$. **L'exigence** $\xi \geq 0,9$ **n'est**
**donc pas tenue sur toute la plage** $260$**–** $300$ **kg du cahier des charges** : elle est violée dès que
$M < 280$ kg.
Enfin, les figures 14 et 15 ont montré que le gain statique dérive de $-18 \%$ à $+11 \%$ sur ces
mêmes plages : sans action intégrale, la précision n'est pas robuste.

$M = 260$ **kg** $\rightarrow$
er $5 \leftarrow M = 420$ **kg**

i
a
ni
g
a
mi $0$
eit
r
a
P

$-5$

$-10 -9 -8 -7 -6 -5 -4 -3 -2 -1 00 1$
Partie réelle

**pôles complexes,** $M = 260...420$ **kg pôle réel,** $M = 260...420$ **kg**
$\xi = 0,9 \xi = 0,5$

Figure 8: Commande avec action intégrale (figure 23 de l'énoncé, relevée) : le pôle réel s'éloigne
quand $M$ croît, tandis que la paire complexe se rapproche de l'axe imaginaire et franchit la droite
$\xi = 0,5$.

2. Apport de l'action intégrale (figure 23). L'ordre du système bouclé augmente d'une unité
(l'intégrateur ajoute un pôle). Le lieu change complètement de nature :
• pour $M = 260$ kg, on relève un pôle réel en $-2,20$ et une paire complexe en $-4,00 \pm 6,31j$
( $\xi = 0,53$) ; le pôle réel, le plus proche de l'axe imaginaire, est dominant et impose une constante
de temps $\tau = 0,45$ s ;
• quand $M$ croît, le pôle réel s'éloigne de l'origine (jusqu'à $-6,20$ à $420$ kg : la réponse s'accélère,
contrairement au cas précédent) tandis que la paire complexe se rapproche de l'axe imaginaire
($-2,04 \pm 3,91j$ à $420$ kg, $\xi = 0,46$) ;
• vers $M \simeq 350$– $380$ kg les deux se croisent : au-delà, c'est la paire complexe, mal amortie, qui
devient dominante.
**Aucun pôle ne franchit l'axe imaginaire sur toute la plage** $260$**–** $420$ **kg : la stabilité est**
**assurée partout**, ce qui n'était pas acquis. En revanche, l'amortissement des pôles complexes
tombe entre $0,46$ et $0,56$ : **l'exigence** $\xi \geq 0,9$ **n'est respectée nulle part** au sens littéral. Les
réponses des figures 20 et 21 restent pourtant sans dépassement parce que, sur la plage du cahier
r$-$ dée $2$ esl$,$. $4$ c $0$ hO,andrgovenéscr,i $t$ ficeesd $\simeq$ p'aôi $3$ lle$/$ lse $2$ u$,$ nr $4$ es $0$ ls $=$ aonc $1$ to$,2$ hp $5$ éarsse,ndàcoemcoeimnntaprneatrsleers: ad $\vert$ u $R$ exu $e$ x $\vert1$ y$,$ l $4$ ecvstauruerteles $3$ v$,$:é $8$ spàsouu $4$ rr$,0$ la $M$ cfiong $=$ utrr $2$ ee $802$ 2$,$ 1 $2$ k.gà, l $2$ e$,6$ pôploeurréelel vpaôulet

$5\%$
3. Performances vis-à-vis du cahier des charges.

Exigence sans action intégrale avec action intégrale

Précision (écart statique nul) non ($-18$ à $+11 \%$) **oui**
1.2.1 — $\xi \geq 0,9$ oui seulement si $M \geq 280$ kg non ( $\xi \simeq 0,5$)
1.2.1 — $\Delta\Phi \geq 70^{\circ}$ sans objet (pas de réglage fréquentiel) oui ( $71^{\circ}$)
1.1 — $t_{max} \leq 1,5$ s oui ( $0,7$ s) de justesse ( $1,4$ à $1,6$ s)
Stabilité sur $260$– $420$ kg oui, mais $t_{5\%} \simeq 2,7$ s à $420$ kg oui

$\square$

**Commentaire du correcteur.** L'analyse doit exploiter les droites iso-amortissement, qui ne
sont pas décoratives : elles permettent de lire $\xi$ sans calcul, et c'est le seul moyen de répondre à la

première question posée (emplacement des pôles à $M_{0} = 280$ kg). Deux erreurs de raisonnement
fréquentes : croire qu'un pôle réel signifie « rapide » (ici le pôle réel de $420$ kg est le plus lent du
lieu), et croire que la seule stabilité suffit — le cahier des charges impose un amortissement et un
temps de réponse, pas seulement des pôles à gauche. Enfin, la comparaison des deux figures doit être
conduite critère par critère : l'action intégrale améliore la précision et la stabilité en masse élevée,
mais dégrade l'amortissement et la rapidité. C'est un compromis, pas un progrès uniforme.
## Partie E — Synthèse

**Question 29**

**Stratégie.** On reprend chaque exigence du diagramme de la figure 3, on lui associe le relevé qui la
valide ou l'invalide, et on sépare les deux domaines de masse demandés.

**Rédaction.**
a) Masse limitée à la plage du cahier des charges ( $260$ kg $\leq M \leq 300$ kg).
• **Exigence 1.3 (contact roues/sol)** : satisfaite, démontrée en Q3 : quelle que soit la décélération
atteignable ( $\gamma \leq fg = 5,9$ m $\cdot s^{-2}$), $N_{B}$ reste strictement positive.
• **Exigence 1.1 (réactivité,** $t_{max} \leq 1,5$ **s)** : le temps disponible calculé en Q4 vaut $t_{fr} = 1,51$ s ;
le temps de réponse de la chaîne asservie complète relevé en Q27 vaut $1,4$ s au nominal et jusqu'à
$1,6$ s pour $M = 260$ kg ou $\omega_{v} = 2200$ rad $\cdot s^{-1}$. **L'exigence est tenue au nominal et dépassée**
**aux extrémités des plages d'incertitude** : il n'y a aucune marge, ce qui est inacceptable pour
une fonction de sécurité.
• **Exigence 1.2.1 (marge de phase** $\geq 70^{\circ}$**)** : satisfaite, $71^{\circ}$ relevés en Q26 — là encore sans
marge.
• **Exigence 1.2.1 (** $\xi \geq 0,9$**)** : **non satisfaite**. Sans action intégrale, $\xi$ tombe à $0,86$ dès $M =$
$260$ kg ; avec l'action intégrale, les pôles complexes ont $\xi \simeq 0,5$. Le critère temporel (absence de
dépassement) reste conforme parce que ces pôles ne sont pas dominants, mais le critère littéral du
cahier des charges ne l'est pas.
• **Exigence de précision (ajoutée en Q22)** : satisfaite grâce à la pré-compensation puis, de
façon robuste, grâce au correcteur IP : écart statique nul sur toutes les courbes des figures 20
et 21.
• **Fonction anti-chute proprement dite** : satisfaite, figure 19 : une perturbation de $0,1$ rad est
rejetée en environ $0,9$ s, avec un dépassement inverse de $38 \%$ jugé acceptable ( $2,2^{\circ}$).
Bilan : l'architecture (retour de trois mesures $\beta$, $\dot{\beta}$, $\dot{\psi}$ + pré-compensation + correcteur IP) **est**
**pertinente** : elle stabilise un système naturellement instable (Q10, Q16), assure la précision et
rejette les perturbations. Mais elle fonctionne sans marge sur les deux exigences dimensionnantes
(rapidité et amortissement), et le correcteur IP, indispensable à la robustesse, coûte un facteur 2 sur
le temps de réponse.
b) Plage étendue ( $260$ kg $\leq M \leq 420$ kg).
• **Stabilité** : conservée dans les deux architectures — tous les pôles restent à partie réelle négative
(figures 22 et 23). C'est le seul point rassurant.
• **Rapidité** : sans action intégrale, le pôle dominant passe de $-5,4$ à $-1,11$ lorsque $M$ atteint
$420$ kg, soit $t_{5\%} \simeq 2,7$ s : **l'exigence 1.1 est violée d'un facteur 2**, et le scooter tombe avant
que l'assistance n'ait fini d'agir. Avec l'action intégrale, le pôle dominant devient la paire complexe
en $-2,04 \pm 3,91j$, soit $t_{5\%} \simeq 1,5$ s : à la limite, et sans aucune marge.
• **Amortissement** : il se dégrade jusqu'à $\xi \simeq 0,46$ à $420$ kg avec action intégrale, soit un
dépassement attendu voisin de $20 \%$. Sur un angle de roulis, un dépassement de $20 \%$ signifie
que le véhicule repart de l'autre côté : le comportement devient inconfortable, voire dangereux à
basse vitesse.

L'architecture reste stable jusqu'à 420 kg mais ne respecte plus le cahier des charges :
le réglage, calculé pour $M_{0} = 280$ kg, n'est pas robuste à une variation de masse de $\pm 50 \%.$

$\square$

**Commentaire du correcteur.** Une synthèse n'est pas un résumé : chaque affirmation doit
renvoyer à un relevé chiffré et à une exigence identifiée par son numéro. La faute la plus répandue
consiste à confondre stabilité et performance : « les pôles sont à gauche donc le cahier des charges
est respecté » est faux, l'exigence porte sur $\xi$ et sur $t_{max}$. Il faut également distinguer les deux plages
de masse, comme l'énoncé le demande explicitement, et ne pas oublier que la réponse de la partie A
(temps disponible $1,51$ s) est la référence à laquelle tout temps de réponse doit être comparé.

**Question 30**

**Stratégie.** L'origine du problème est identifiée : tous les coefficients de la boucle dépendent de $M$
par $Mgh_{2}$ et $I_{1y}$, alors que les gains sont figés. Les évolutions proposées attaquent soit la cause
(adapter les gains), soit l'autorité de l'actionneur, soit l'instabilité elle-même.
**Rédaction.** Trois évolutions, par ordre de pertinence.
1. Séquencement de gains sur une mesure de la masse (solution recommandée). Les coefficients
$A$, $B$, $C$, $D$ de la Q17 dépendent de $M$ uniquement par $m = Mgh_{2}$ et $a = I_{1y} + B_{V}$ . Si la
masse embarquée est connue, les mêmes formules (Q18–Q19) fournissent immédiatement le triplet
$(k_{1},k_{2},k_{3})$ qui replace les pôles en $-5,4 \pm 2,615j$ et $-60$, ainsi que le $K_{g}$ correspondant. Il suffit
donc de :
• mesurer $M$ au démarrage — par exemple par l'enfoncement des suspensions, ou par une
identification en ligne à partir du couple $C_{m}$ nécessaire à l'équilibre statique ;
• tabuler hors ligne $(k_{1},k_{2},k_{3},K_{g})$ pour $M$ de $260$ à $420$ kg par pas de $10$ kg (le calcul de la Q19,
exécuté $17$ fois), et interpoler linéairement.
Avantages : les exigences 1.1 et 1.2.1 sont alors satisfaites sur toute la plage, avec la même marge
qu'au nominal. Coût : un capteur et une table.

$\beta_{ref}$
IP $(K_{i},T_{i}) K_{g}(\hat{M}) k_{1}(\hat{M}),k_{2}(\hat{M}),k_{3}(\hat{M})$ scooter + gyroscope $\beta$

retours $\beta,\dot{\beta},\dot{\psi}$

estimateur de masse $\hat{M}$

Figure 9: Évolution proposée : séquencement de gains piloté par une estimation de la masse
embarquée $\hat{M}$. La structure de commande est inchangée, seuls les coefficients sont recalculés en
ligne.

2. Augmenter l'autorité gyroscopique. Le rapport entre le couple déstabilisant ( $Mgh_{2}\beta$) et le
couple de redressement disponible ( $A_{V} \omega_{v}\dot{\psi}$) se dégrade proportionnellement à $M$. Dimensionner le
volant pour que $A_{V} \omega_{v}$ croisse dans le même rapport ( $420/280 = 1,5$) — volant d'inertie axiale plus
grande, ou vitesse $\omega_{v}$ plus élevée — restaure les performances sans toucher à la commande. Limite :
le cahier des charges borne aujourd'hui $\omega_{v}$ à $2200$ rad $\cdot s^{-1}$, et l'énergie cinétique stockée (donc la
masse et le coût du volant) croît comme $\omega_{v}^{2}$.

3. Réduire l'instabilité à la source. $K_{1} = Mgh_{2}/I_{1y}$ décroît si $h_{2}$ diminue : abaisser le centre
de gravité (batteries en plancher, charge utile placée bas) réduit le couple déstabilisant et l'effort

demandé au gyroscope. C'est la mesure la moins coûteuse, et elle bénéficie aussi à l'exigence 1.3
(moins de transfert de charge au freinage, cf. Q2 où $N_{B}$ décroît en $(R + h)\gamma$).
4. Complément sur le correcteur. Si l'on veut conserver un jeu de gains unique, il faut renoncer à
placer les pôles au nominal et les placer pour le cas le plus défavorable ( $M = 420$ kg), en acceptant un
système sur-amorti à vide ; on peut aussi relever la pulsation de coupure $\omega_{cext}$ au-delà de $4$ rad $\cdot s^{-1}$
en compensant la perte de phase par un correcteur à avance de phase, pour récupérer la rapidité
perdue par l'action intégrale.

Solution retenue : séquencement des gains $(k_{1},k_{2},k_{3},K_{g})$ sur une estimation de la masse,
éventuellement complété par un volant de moment cinétique $A_{V} \omega_{v}$ majoré de 50 %.

$\square$

**Commentaire du correcteur.** Une proposition d'évolution doit être argumentée par le modèle
construit dans le sujet : dire « on met un correcteur plus performant » ne vaut rien ; dire « les
coefficients $A$, $B$, $C$, $D$ dépendent de $M$, donc on recalcule les gains à partir d'une mesure de $M$ »
utilise la Q17 et répond à la question posée. Il faut aussi indiquer quelle exigence chaque proposition
permet de récupérer, et à quel coût : c'est la démarche d'ingénieur que l'épreuve évalue. Enfin, se
souvenir que le cahier des charges borne $\omega_{v}$ entre $1800$ et $2200$ rad $\cdot s^{-1}$ : proposer d'augmenter $\omega_{v}$
suppose de faire évoluer aussi l'exigence, et il faut le dire.
