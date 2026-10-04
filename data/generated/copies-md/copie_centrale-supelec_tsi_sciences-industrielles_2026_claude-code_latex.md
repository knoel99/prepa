# Copie — Sciences industrielles de l'ingénieur (S2I)

Concours Centrale-Supélec, session 2026 — filière TSI
Le télésiège « Vologne Express » (La Bresse - Hohneck)

Avertissement. Le rapport du jury de la session 2026 n'est pas publié au moment de la rédaction
(parution attendue à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du
programme officiel de SII de la filière TSI (arrêté 2021) : c'est une copie, pas un corrigé officiel. Aucun
taux de réussite, aucune remarque de jury, aucun barème chiffré n'y est cité, car aucun n'existe.
Les blocs « Commentaire du correcteur » signalent les pièges intrinsèques de chaque question —
hypothèses oubliées, cas dégénérés, erreurs de calcul classiques — identifiés par le rédacteur.

Thème et fil directeur. Le sujet suit une seule grandeur, la puissance mécanique nécessaire pour
hisser des skieurs, depuis son expression cinématique jusqu'au choix d'un moteur sur catalogue. On
établit d'abord le rapport de transmission $k_{tp}$ entre la vitesse du câble et celle du moteur (partie
A), puis on ramène à l'axe moteur toute l'inertie du télésiège et la puissance de la pesanteur, ce
qui donne la puissance utile et le facteur de sécurité du moteur implanté (partie B). La partie C
identifie les paramètres électriques de la machine à courant continu par deux essais en charge et un
arrêt en roue libre, traite le filtrage numérique de la mesure de vitesse, puis dimensionne le variateur
en courant. La partie D règle le correcteur de la boucle de vitesse à partir d'un diagramme de Bode
fourni. La partie E convertit tous ces résultats en un choix de moteur asynchrone sur catalogue.
Le fil directeur est donc une chaîne numérique unique :

$k_{tp} -\rightarrow J_{éq}$ et $C -\rightarrow P_{mutile} -\rightarrow s -\rightarrow$ référence catalogue$.$

Une erreur sur $k_{tp}$ (question Q2/Q4) contamine tout le reste : c'est la valeur à vérifier deux fois.

Carte stratégique (déduite de la seule structure du sujet, aucun barème n'étant connu). Le sujet
compte 37 questions réparties en cinq parties largement indépendantes; l'énoncé signale lui-même que
Q30 et Q37 sont « peu guidées » et valorisent la prise d'initiative. Trois remarques d'organisation.

— Les parties sont redémarrables. Les valeurs utiles sont redonnées quand elles servent : Q26 impose
« indépendamment de ce qui a été obtenu précédemment, $k_{tp} = 40mm \cdot rad^{-1}$ », Q14 impose
$C \simeq -900N \cdot m$, Q19 fournit $R = 15m\Omega$ et $k = 3N \cdot m \cdot A^{-1}$. On peut donc traiter D et E sans
avoir fini B.

— Les questions rentables d'abord. Q1, Q2, Q4, Q5, Q6 à Q9, Q20, Q22, Q24, Q25, Q36 sont des
questions courtes qui ne demandent qu'un raisonnement. Les questions longues sont Q10 (inertie
équivalente complète), Q16 (mise en équation matricielle), Q23 (équation de récurrence) et Q37
(choix catalogue en quatre volets).

— Les questions charnières. Q4 valide Q2 (double détermination de $k_{tp}$); Q19 valide Q10 (deux
déterminations indépendantes de $J_{éq}$, l'une par bilan d'inertie, l'autre par mesure d'arrêt : elles
doivent se recouper, et elles se recoupent); Q35 valide la cohérence du modèle de la partie C avec
le diagramme de Bode fourni. Signaler ces recoupements sur la copie, c'est montrer qu'on maîtrise
le fil du sujet.

Récapitulatif des résultats numériques établis.

Question Grandeur Valeur
Q1 temps de montée $t_{m}$ ; débits $q_{nmax}$, $q_{r max} 4,0$ min; $2975$ et $2062 u \cdot h^{-1}$
Q2/Q4 rapport de transmission $k_{tp} 38,3 mm \cdot rad^{-1}$
Q5 vitesse du moteur diesel $N_{s} 2195 tr \cdot min^{-1}$
Q10 inertie équivalente $J_{éq} 106 kg \cdot m^{2}$
Q12 constante de pesanteur $C$ (charge maximale) $-1,80 kN \cdot m$
Q14 puissance utile; facteur de sécurité $s 119 kW$ ; $3,5$
Q19 couples résistants; inerties mesurées $-1080$ et $-1560 N \cdot m$; $84$ et $105 kg \cdot m^{2}$
Q21 fluctuation relative de vitesse (signal brut) $17 \%$
Q25/Q26 $t_{acc}$ ; courant maximal $10,16$ s; $1033$ A
Q27 retard à l'amorçage $\psi 0,71 rad$ ( $41^{\circ}$)
Q35 gain du correcteur $K_{p} 2,2$
Q37 moteur asynchrone retenu GMM2E 355 L 4d, 400 kW, 1490 tr/min

poulie motrice $D_{h}$

brin montant (chargé) $v$

$v$
brin descendant (vide)
$\vec{g}$

$\alpha$
poulie folle $D_{b}$ pylônes $(P_{i})$
gare basse gare haute
$h_{b} = 910$ m $h = 1181$ m
$\frac{h}{L_{p} = 1217 m}$

**Figure 1** – Synoptique du télésiège : le câble, fermé sur les deux poulies, porte simultanément un
brin montant chargé et un brin descendant vide. Toute la motorisation est en gare haute; la mise
en tension par ressort est en gare basse.

## Partie A — Caractéristiques du télésiège « Vologne Express »
### Q1

**Stratégie.** Le temps de montée est une simple division; le débit se calcule en comptant les usagers
présents sur le brin montant et en les divisant par leur temps de transit, ou de façon équivalente
en comptant les nacelles qui franchissent la gare haute par heure. Les deux voies doivent donner le
même nombre : on les mène toutes les deux, c'est le contrôle le plus rapide.
**Rédaction.** Le trajet mesure $L_{p} = 1217 m$ et les nacelles avancent à vitesse constante hors des
gares.

Temps de montée.

$t_{m} = \frac{L_{p}}{v_{n}} = \frac{1217}{5,08} = 239,6 s = 4,0 min$ et $t_{r} = \frac{L_{p}}{v_{r}} = \frac{1217}{3,52} = 345,7 s = 5,8 min.$

Débits. À chaque instant $33$ nacelles sont en montée, chacune chargée de $6$ skieurs, soit $33\times6 =$
$198$ usagers présents sur le brin montant. Chacun y séjourne $t_{m}$ ; en régime établi, le nombre d'usagers
déposés au sommet pendant une heure vaut donc

$q_{nmax} = \frac{198}{t_{m}} = \frac{198 \times 3600}{239,6} = 2975 u \cdot h^{-1} , q_{r max} = \frac{198 \times 3600}{345,7} = 2062 u \cdot h^{-1} .$

Contrôle par le pas des nacelles. Les $33$ nacelles montantes sont régulièrement réparties sur $L_{p}$,
soit un pas $p = 1217/33 = 36,9 m$; l'intervalle entre deux nacelles successives en gare haute vaut
$p/v_{n} = 7,26 s$, d'où $3600/7,26 = 496$ nacelles par heure et $496 \times 6 = 2975 u \cdot h^{-1}$ : identique.
Confrontation aux exigences (id = « 1 », figure 2) : $t_{m} = 4,0 min < 5 min \checkmark$; $q_{nmax} = 2975 >$
$2800 u \cdot h^{-1} \checkmark$; $q_{r max} = 2062 > 1500 u \cdot h^{-1} \checkmark$. Les trois exigences de l'exigence id = « 1 » relatives
au débit et au temps de montée sont donc vérifiées. $\square$

**Commentaire du correcteur.** Trois pièges. (i) Compter $72$ nacelles, ou $66$, au lieu des $33$
effectivement en montée : le débit est celui d'un seul sens, l'énoncé le dit explicitement. (ii) Oublier
la conversion en heures, et annoncer un débit « par seconde ». (iii) Conclure que l'exigence $t_{m} < 5$
min n'est pas tenue parce que la montée en vitesse réduite dure $5,8$ min : la vitesse réduite est un
mode dégradé (vent trop fort), l'exigence de temps de montée s'entend en fonctionnement normal
— il faut le dire plutôt que le sous-entendre. Le contrôle par le pas des nacelles ne coûte que deux
lignes et sécurise toute la question.
### Q2

**Stratégie.** Le rapport $k_{tp}$ est par définition $v/\omega_{m}$ ; il suffit d'appliquer cette définition au point
de fonctionnement nominal, en convertissant la vitesse nominale du moteur, donnée en tours par
minute, en radians par seconde.
**Rédaction.** Le régime nominal du moteur correspond à la vitesse normale d'évolution : $N_{mnom} =$
$1267 tr \cdot min^{-1}$ et $v_{n} = 5,08 m \cdot s^{-1}$. La conversion s'écrit

$\omega_{mnom} = \frac{2\pi}{60} N_{mnom} = \frac{\pi}{30} \times 1267 = 132,7 rad \cdot s^{-1}.$

Le non-glissement du câble sur les poulies assure la proportionnalité $v = k_{tp} \omega_{m}$ (hypothèse posée
en tête de sujet), d'où

$k_{tp} = \frac{v_{n}}{\omega_{mnom}} = \frac{5,08}{132,7} = 3,83 \times 10^{-2} m \cdot rad^{-1} = 38,3 mm \cdot rad^{-1} .$

$\square$

f $k$ acti **C** enut **o** re **m** revs **m** ite $\pi$ n **e** t **n**$/3$ **t** a $0$ **a** u **i** $\simeq$ **r** c **e** a $0$ rr **d**$,1$ é **u** $0$ d $4$ a **c** $7$ n **o**,s **r** p **r** ta **e** os **c** u $1$ **t** t$/$ **e** e $6$ s **u** $0$ **r** le**.** nsiLi $2$ n'u $\pi$ enr.tiUqieunseeéeqdruirffiievucaurlelitncétieseses.tpLlreaoprcéaosgnuevltejaurstsiqoeusnt'à $t$ h $r$ loa $\cdot$ m $m$ qou $i$ g $n$ eè $s^{-}$ n $t^{1}$ ieo $\rightarrow$ nà uQ $r$ n $a$ 3e $d$ 7,l $\cdot$ op $s$ n $u^{-}$ g $i^{1}$ usqe:uuleer

$tp$
par radian, c'est-à-dire à une longueur : l'ordre de grandeur attendu est celui du rayon de poulie
divisé par le rapport de réduction, soit quelques centimètres par radian.
### Q3

**Stratégie.** La description en chaînes fonctionnelles associe à chaque fonction technique (distribuer, moduler, convertir, adapter, transmettre pour la chaîne de puissance; acquérir, traiter,
communiquer pour la chaîne d'information) le constituant matériel qui la réalise. Les constituants
disponibles sont exactement ceux du diagramme de définition de blocs fourni sur le même document
réponse : il suffit de les apparier.

**Rédaction (report sur DR1).**

Chaîne Fonction Constituant
Puissance Distribuer la puissance Armoire électrique de puissance `(donné)`
Puissance Moduler la puissance Variateur à thyristors `(donné)`
Puissance **Convertir** la puissance **Moteur électrique** (machine à courant continu)
Puissance **Adapter** la puissance **Réducteur à engrenages**
Puissance **Transmettre** la puissance **Poulie motrice** (gare haute)
PIInnuffooisrrsmmanaactteiioonn TE **A** rff **c** ae **q** ict **u** tee **é** ru **r** lr **i**' **r** inlf'oirnmfoartmioantion UC **G** ân **é** bi **n** tlée **ér** d+ **a** e **t** nt **r** ra **i** a **c** ci **e** etlel **(** em **d** se **y** `(` n **n** `d` t `o` **a** `(n` **m** `dno` **o** `én)`**)** `n`: **t** `é` **a**`)` al **c** t **h** it **y** u **m** de **ét** $yr^{1}$ **iq** $\rightarrow$ **ue** $y^{2}$

Information Communiquer Interface homme-machine `(donné)`

La grandeur d'entrée de la chaîne de puissance est la source d'énergie électrique triphasée; la
grandeur de sortie est l'élévation des usagers de l'altitude $y_{1}$ à l'altitude $y_{2}$. La chaîne d'information
se referme sur la chaîne de puissance : la génératrice tachymétrique prélève la vitesse de rotation sur
l'arbre moteur (entre « convertir » et « adapter ») et la transmet à l'unité de traitement, qui pilote
le variateur — c'est cette boucle qui fait de l'ensemble un asservissement de vitesse. $\square$

Communiquer Traiter Acquérir
Interface Unité de Génératrice
homme- traitement tachymétrique
machine

énergie altitude $y1 \rightarrow y2$
triphasée Armoire Variateur à Moteur Réducteur à Poulie Câble +
électrique thyristors électrique engrenages motrice nacelles
Distribuer Moduler Convertir Adapter Transmettre

**Figure 2** – Document réponse DR1 complété : en grisé, les trois constituants de la chaîne de
$\rightarrow$ puimssoatnecuere $\rightarrow$ t legcéanpétreautrridcee l $\rightarrow$ a cuhnaîintée dde'intrfoaritmemateionnt àesptlal'caesrs.erLvaisbsoemucelnetudneitévidteestsrea.itement $\rightarrow$ variateur

**Commentaire du correcteur.** L'erreur la plus fréquente sur ce type de document est d'échanger « adapter » et « transmettre » : adapter désigne la modification du couple et de la vitesse (le
réducteur), transmettre le report du mouvement jusqu'à l'effecteur (la poulie motrice, puis le câble).
Autre écueil : placer le capteur sur la poulie ou sur le câble alors que l'énoncé précise à la question
Q20 que la dynamo tachymétrique est « montée directement sur l'arbre moteur »; le prélèvement se
fait donc en amont du réducteur, ce qui a une conséquence directe sur les questions Q32 et Q33.

### Q4

**Stratégie.** On refait le chemin cinématique dans l'autre sens : le réducteur impose $\omega_{h} = k_{réd} \omega_{m}$,
puis le non-glissement du câble sur la poulie motrice impose $v = \omega_{h} D_{h}/2$. La composition des deux
relations donne $k_{tp}$ en fonction des seules données constructeur.
**Rédaction.** Le câble ne glisse pas sur la poulie de gare haute : le point du câble en contact avec
la poulie a la même vitesse que le point coïncident de la poulie, situé à la distance $D_{h}/2$ de l'axe.
La poulie étant en rotation autour d'un axe fixe à la vitesse $\omega_{h}$,

$v = \frac{D_{h}}{2} \omega_{h}, \omega_{h} = k_{réd} \omega_{m} =\Rightarrow v = k_{réd}\frac{D_{h}}{2} \omega_{m}, k_{tp} = k_{réd} \frac{D_{h}}{2} .$

$\{ k\}_{t}\{_{p} \}$

Application numérique, avec $k_{réd} = 1/60,07$ et $D_{h} = 4,6 m$ :

$k_{tp} = \frac{1}{60,07} \times \frac{4,6}{2} = \frac{2,3}{60,07} = 3,829 \times 10^{-2} m \cdot rad^{-1} .$

Les deux déterminations coïncident : $3,8288 \times 10^{-2}$ (méthode externe, Q2) contre $3,8289 \times 10^{-2}$
(méthode interne), soit un écart relatif de $3 \times 10^{-5}$. La valeur mesurée sur site et la valeur issue de
la documentation technique se valident mutuellement. $\square$

**Commentaire du correcteur.** Deux pièges. (i) Utiliser le diamètre au lieu du rayon : $v = \omega_{h}D_{h}$
donnerait $76,6 mm \cdot rad^{-1}$, soit le double, et l'incohérence avec Q2 devrait alerter. (ii) Inverser le
rapport de réduction : $k_{réd}$ vaut $1/60,07$ et non $60,07$ — un réducteur réduit la vitesse. La question
demande explicitement de « valider la valeur trouvée précédemment » : il faut écrire la comparaison
chiffrée, pas se contenter de deux résultats voisins posés côte à côte.
### Q5

**Stratégie.** La chaîne de secours ajoute un réducteur dédié et un coupleur de rapport $1$ en amont
du réducteur principal. Le rapport global entre vitesse du câble et vitesse du moteur thermique est
donc le produit des rapports, et l'on remonte à $N_{s}$ par la vitesse imposée $v_{s}$.
$k \rightarrow$ **Ré** c **d** o **a** u **c** p **t** le **io** u **n** r **.** dEenracpopnofirgtu $1$ ra $\rightarrow$ tionréddeucsteecuorurpsr,inlacipchaalîdnee reastpp:omrtot $k$ eur d $\rightarrow$ iespeolu $\rightarrow$ liermédoutcrticeeurddeedriaamppèotrret
$r$ **réd**
$D_{h}$. La vitesse du câble vaut donc

$v_{s} = k_{r} k_{réd} \frac{D_{h}}{2} \omega_{s} = k_{r} k_{tp} \omega_{s} =\Rightarrow \omega_{s} = \frac{v_{s}}{k_{r} k_{tp}}.$

Application numérique : $k_{r} k_{tp} = \frac{1}{7,04} \times 3,829 \times 10^{-2} = 5,439 \times 10^{-3} m \cdot rad^{-1}$, d'où

$\omega_{s} = \frac{1,25}{5,439 \times 10^{-3}} = 229,8 rad \cdot s^{-1}, N_{s} = \frac{30}{\pi} \omega_{s} = 2195 tr \cdot min^{-1} .$

Cette valeur est inférieure à la vitesse maximale possible du moteur thermique, $N_{smax} =$
$3000 tr \cdot min^{-1}$ : la configuration de secours est donc **compatible** avec le moteur diesel installé,
avec une marge de $27 \%$. $\square$

**Commentaire du correcteur.** Le coupleur de « gain unitaire » est là pour être oublié : il
ne modifie pas le rapport, mais il faut dire qu'on l'a pris en compte. Piège symétrique de Q4 :
multiplier par $7,04$ au lieu de diviser donnerait $44 tr \cdot min^{-1}$, une valeur absurde pour un moteur
thermique — l'ordre de grandeur attendu (quelques milliers de tours par minute) permet de trancher
immédiatement. La question pose une exigence de compatibilité : il faut conclure, pas seulement
calculer.

## Partie B — Étude de l'exigence Id = « 1.1 »
### Q6

**Stratégie.** Le rotor est un solide indéformable en rotation autour d'un axe fixe du référentiel
galiléen : l'énergie cinétique est donnée directement par la formule du cours pour un mouvement de
rotation.
**Rédaction.** Le rotor du moteur, noté $mot$, est en rotation autour d'un axe fixe par rapport au
bâti $0$ supposé galiléen, à la vitesse angulaire $\omega_{m}$, et $J_{m}$ est son moment d'inertie autour de cet axe.
D'où
$E_{c}(mot/0) = \frac{1}{2} J_{m} \omega_{m}^{2} .$

$\square$

**Commentaire du correcteur.** Question de prise en main : deux lignes suffisent, mais elles
doivent nommer l'hypothèse (rotation autour d'un axe fixe du référentiel galiléen, moment d'inertie
pris autour de cet axe). Le facteur $1/2$ s'oublie plus souvent qu'on ne le croit, et il change ensuite
toutes les inerties équivalentes d'un facteur $2$.
### Q7

**Stratégie.** Même formule pour les deux poulies. Pour l'inertie équivalente rapportée à l'axe
moteur, on applique la définition : $J_{éq}$ est le moment d'inertie fictif qui, animé de $\omega_{m}$, aurait la
même énergie cinétique que l'ensemble réel. Il faut donc exprimer $\omega_{b}$ et $\omega_{h}$ en fonction de $\omega_{m}$.
**Rédaction.** Les deux poulies tournent autour d'axes fixes :

$E_{c}(bas/0) = \frac{1}{2} J_{b} \omega_{b}^{2}, E_{c}(haut/0) = \frac{1}{2} J_{h} \omega_{h}^{2}.$

Les relations cinématiques rappelées par l'énoncé sont $\omega_{h} = k_{réd} \omega_{m}$ (réducteur) et $D_{b} \omega_{b} = D_{h} \omega_{h}$
(non-glissement du câble : les deux poulies sont reliées par le même câble inextensible, la vitesse du
câble est commune), soit
$\omega_{b} = \frac{D_{h}}{D_{b}} \omega_{h} = \frac{D_{h}}{D_{b}} k_{réd} \omega_{m}.$

La somme des deux énergies cinétiques s'écrit alors

$E_{c}(bas/0) + E_{c}(haut/0) = \frac{1}{2} k_{réd}^{2} \bigl[J_{h} + \Bigl(\frac{D_{h}}{D_{b}}\Bigr)^{2} J_{b}\bigr]\omega_{m}^{2} \equiv \frac{1}{2} J_{éq-poulies} \omega_{m}^{2},$

d'où, par identification, $\Bigl[ 2 \Bigr]$
$J_{éq-poulies} = k_{réd}^{2} J_{h} + \bigl(\frac{D_{h}}{D_{b}}\bigr) J_{b} .$

Application numérique : $k_{réd}^{2} = 2,771 \times 10^{-4}$, $(D_{h}/D_{b})^{2} = (4,6/4,1)^{2} = 1,259$, donc $J_{éq-poulies} =$
$2,771 \times 10^{-4} \times [25700 + 1,259 \times 16200] = 2,771 \times 10^{-4} \times 46092 = 12,8 kg \cdot m^{2}$. $\square$

**Commentaire du correcteur.** Le piège est la poulie basse : elle ne tourne pas à la même
vitesse que la poulie haute, puisque leurs diamètres diffèrent ( $4,1$ contre $4,6$ m). Ne pas tenir compte
du rapport $D_{h}/D_{b}$ coûte $26 \%$ sur ce terme. Piège plus grave : oublier d'élever au carré les rapports
cinématiques. La règle vaut pour toute la partie B — une inertie se ramène toujours au carré du
rapport de vitesses, parce que l'énergie cinétique est quadratique en vitesse. Enfin, la contribution
des poulies, énorme en valeur absolue ( $42000 kg \cdot m^{2}$ cumulés), devient modeste ( $12,8 kg \cdot m^{2}$) une
fois ramenée à l'axe moteur : c'est tout l'intérêt du réducteur.

### Q8

**Stratégie.** L'énoncé autorise à traiter chaque brin comme un solide en translation rectiligne de
vitesse $v$. L'énergie cinétique d'un solide en translation ne fait intervenir que sa masse et la vitesse
commune de ses points; on somme les deux brins puis on identifie.
**Rédaction.** Chaque brin, de longueur $L_{p}$ et de masse linéique $\lambda$, a pour masse $\lambda L_{p}$. En translation rectiligne à la vitesse $v$ (les portions enroulées sur les poulies sont négligées, conformément à
l'énoncé) :
$E_{c}(mont/0) = \frac{1}{2} \lambda L_{p} v^{2}, E_{c}(desc/0) = \frac{1}{2} \lambda L_{p} v^{2}.$

Les deux brins vont en sens contraires, mais l'énergie cinétique est quadratique en vitesse : les deux
contributions s'ajoutent. Avec $v = k_{tp} \omega_{m}$,

$E_{c}(cble/0) = \lambda L_{p} v^{2} = \lambda L_{p} k_{tp}^{2} \omega_{m}^{2} \equiv \frac{1}{2} J_{éq-câble} \omega_{m}^{2} =\Rightarrow J_{éq-câble} = 2\lambda L_{p} k_{tp}^{2} .$

Application numérique : $\lambda L_{p} = 7,81 \times 1217 = 9505 kg$ et $k_{tp}^{2} = 1,466 \times 10^{-3} m^{2} \cdot rad^{-2}$, d'où
$J_{éq-câble} = 2 \times 9505 \times 1,466 \times 10^{-3} = 27,9 kg \cdot m^{2}$. $\square$

**Commentaire du correcteur.** Le facteur $2$ est le point noté : il traduit la présence de deux
brins, et il disparaît si l'on croit que les vitesses opposées se compensent. Elles ne se compensent pas
en énergie; elles se compensent en puissance de pesanteur, ce qui est exactement l'objet de Q11 —
deux questions qui se répondent et qu'il ne faut pas confondre. Erreur de lecture possible : prendre
$2L_{p}$ comme longueur d'un brin, ou $\lambda$ comme masse totale. $\lambda$ est une masse linéique, en $kg \cdot m^{-1}$.
### Q9

**Stratégie.** Chaque nacelle est en translation rectiligne à la vitesse $v$ le long de la pente; on la
traite comme un point matériel de masse $M_{n}$ (à vide) ou $M_{n}+M_{c}$ (chargée). On compte les nacelles
selon l'énoncé — $N/2 - 3$ dans chaque sens — puis on identifie l'inertie équivalente.

**Rédaction.** Sur les $N = 72$ nacelles, $6$ sont débrayées en gare ( $3$ par gare) et ne sont pas
entraînées; les $N - 6 = 66$ restantes se répartissent également, soit $N/2 - 3 = 33$ en montée et
$N/2 - 3 = 33$ en descente. Dans le cas de référence, les montantes sont à pleine charge et les
descendantes sont vides. Chaque nacelle est en translation à la vitesse $v$ :

$E_{c}(mont/0) = \frac{1}{2} \bigl(\frac{N}{2} - 3\bigr)(M_{n} + M_{c})v^{2} , E_{c}(desc/0) = \frac{1}{2} \bigl(\frac{N}{2} - 3\bigr)M_{n} v^{2} .$

En sommant et en substituant $v = k_{tp} \omega_{m}$ :

$E_{c}(nacelles/0) = \frac{1}{2} \bigl(\frac{N}{2} - 3\bigr)(2M_{n} + M_{c})k_{tp}^{2} \omega_{m}^{2} \equiv \frac{1}{2} J_{éq-nacelles} \omega_{m}^{2},$

$J_{éq-nacelles} = \bigl(\frac{N}{2} - 3\bigr)(2M_{n} + M_{c})k_{tp}^{2} .$

Application numérique : $33\times(2\times110+650)\times1,466\times10^{-3} = 33\times870\times1,466\times10^{-3} = 42,1 kg \cdot m^{2}$,
dont $10,6 kg \cdot m^{2}$ pour les nacelles nues et $31,4 kg \cdot m^{2}$ pour la charge. $\square$

**Commentaire du correcteur.** La faute qui coûte le plus cher est de compter $N/2 = 36$
nacelles par sens au lieu de $N/2 - 3 = 33$ : l'énoncé insiste deux fois sur les $3$ nacelles débrayées
par gare, c'est donc un point de vigilance délibéré. Deuxième piège : mettre $M_{c}$ dans les deux sens.
Les nacelles descendantes sont vides — mais leur masse propre $M_{n}$, elle, compte toujours, d'où le
$2M_{n}$ du résultat. Troisième piège : les nacelles montent sur une pente inclinée, mais elles restent en
translation rectiligne à la vitesse $v$ ; l'angle $\alpha$ n'intervient pas dans l'énergie cinétique (il n'apparaîtra
qu'en Q12, dans la puissance de pesanteur).

### Q10

**Stratégie.** On additionne les quatre contributions établies aux questions Q6 à Q9, puis on force
la mise en facteur demandée par l'énoncé, en remplaçant $k_{tp}$ par $k_{réd}D_{h}/2$ pour faire apparaître $k_{réd}^{2}$
partout.
**Rédaction.** Remarque de lecture : dans la forme imposée, la masse notée $M_{p}$ est la masse de
la charge transportée, notée $M_{c}$ dans tout le reste de l'énoncé; c'est elle qui ne figure que sur les
nacelles montantes. Nous la notons $M_{c}$.
L'énergie cinétique galiléenne de l'ensemble mobile est la somme de celles de ses parties (rotor,
poulies, câble, nacelles), toutes ramenées à $\omega_{m}$ :

$J_{éq} = J_{m} + J_{éq-poulies} + J_{éq-câble} + J_{éq-nacelles}.$

En reportant Q7, Q8, Q9 et en substituant $k_{tp}^{2} = k_{réd}^{2} D_{h}^{2}/4$ :

$J_{éq} = J_{m} + k_{réd}^{2} \Bigl[J_{h} + \bigl(\frac{D_{h}}{D_{b}}\bigr)^{2}J_{b} + \frac{D_{h}}{2}^{2} \lambda L_{p} + (N - 6)\frac{D_{h}}{4}^{2} M_{n} + (N - 6)\frac{D_{h}}{8}^{2} M_{c}\Bigr].$

Par identification avec la forme $J_{éq} = J_{m} + \beta_{1}(J_{h} + \beta_{2}J_{b} + \mu_{1}\lambda L_{p} + \mu_{2}M_{n} + \mu_{3}M_{c})$ :

$\beta_{1} = k_{réd}^{2} , \beta_{2} = \bigl(\frac{D_{h}}{D_{b}}\bigr)^{2} , \mu_{1} = \frac{D_{h}}{2}^{2} , \mu_{2} = (N - 6) \frac{D_{h}}{4}^{2} , \mu_{3} = (N - 6) \frac{D_{h}}{8}^{2} .$

Application numérique : $\beta_{1} = 2,771 \times 10^{-4}$, $\beta_{2} = 1,2588$, $\mu_{1} = 10,58 m^{2}$, $\mu_{2} = 349,1 m^{2}$, $\mu_{3} =$
$174,6 m^{2}$. Le crochet vaut

$25700 + 20392 + 100561 + 38405 + 113471 = 298529 kg \cdot m^{2},$

d'où
$J_{éq} = 23 + 2,771 \times 10^{-4} \times 298529 = 23 + 82,7 = 1,06 \times 10^{2} kg \cdot m^{2} .$

Répartition : rotor $23$; poulies $12,8$; câble $27,9$; nacelles nues $10,6$; charge transportée $31,4 kg \cdot m^{2}$.
$\square$

**Commentaire du correcteur.** Trois points de vigilance. (i) L'inertie du rotor est hors du
crochet : elle n'est pas affectée de $k_{réd}^{2}$ puisqu'elle est déjà sur l'axe moteur. (ii) $\mu_{2}$ porte sur $M_{n}$,
présente sur les $N - 6$ nacelles, alors que $\mu_{3}$ porte sur $M_{c}$, présente sur les $(N - 6)/2$ montantes
seulement : d'où le rapport $2$ entre $\mu_{2}$ et $\mu_{3}$, qui est le meilleur contrôle de cohérence de la question.
(iii) L'application numérique doit être conduite jusqu'au bout : le résultat, environ $106 kg \cdot m^{2}$, sera
confirmé indépendamment par la mesure d'arrêt en roue libre à la question Q19 ( $105 kg \cdot m^{2}$ en
charge). C'est un recoupement remarquable qu'il faut signaler sur la copie le moment venu. Ordre
de grandeur : le rotor seul, $23 kg \cdot m^{2}$, ne représente qu'un cinquième du total — le télésiège est bien
une charge inertielle dominante.
### Q11

**Stratégie.** Aucun calcul n'est demandé : il faut un argument de symétrie. Deux formulations
équivalentes existent — la compensation brin à brin, ou l'invariance de l'altitude du centre d'inertie
du câble.
**Rédaction.** Le câble est une boucle fermée, inextensible, de masse linéique uniforme $\lambda$. Lorsqu'il
se déroule, la matière change de place mais la répartition des masses dans l'espace reste identique à
elle-même : la géométrie occupée par le câble est invariante au cours du mouvement. L'altitude de

son centre d'inertie est donc constante, si bien que son énergie potentielle de pesanteur ne varie pas.
Or la puissance des actions de pesanteur est l'opposé de la dérivée de cette énergie potentielle :

$\mathcal{P}(pes \rightarrow cble/0) = -\frac{dE_{p}}{dt} = 0.$

Formulation équivalente, brin par brin : le brin montant et le brin descendant ont la même masse $\lambda L_{p}$
et des vitesses opposées; la puissance de pesanteur sur l'un, $-\lambda L_{p} g v sin\alpha$, est exactement l'opposée
de celle sur l'autre, $+\lambda L_{p} g v sin\alpha$. Leur somme est nulle. $\square$

**Commentaire du correcteur.** La question dit « justifier sans calcul » : la réponse attendue
tient en deux phrases, mais elle doit contenir l'argument, pas seulement la conclusion. Écrire « la
pesanteur ne travaille pas car le câble est fermé » sans dire pourquoi ne vaut rien; écrire « les vitesses
sont opposées » sans rappeler que les masses des deux brins sont égales non plus — c'est précisément
cette égalité des masses qui manquera aux nacelles à la question suivante, et qui y fait apparaître
$M_{c}$ seule.
### Q12

**Stratégie.** On calcule la puissance de la pesanteur sur chaque groupe de nacelles comme le
produit scalaire du poids par la vitesse. La vitesse est portée par la ligne de plus grande pente,
inclinée de $\alpha$ : sa composante verticale vaut $v sin\alpha$, ascendante pour les montantes, descendante
pour les descendantes. Le bilan reprend l'argument de Q11, mais il ne s'annule pas puisque les
masses ne sont plus égales.
**Rédaction.** Notons $\vec{g} = -g \vec{y}_{0}$. Pour une nacelle montante, de masse $M_{n} + M_{c}$, la vitesse est
$\vec{v} = v(cos\alpha\vec{x}_{0} + sin\alpha\vec{y}_{0})$ et

$\mathcal{P} = (-(M_{n} + M_{c})g \vec{y}_{0}) \cdot \vec{v} = -(M_{n} + M_{c})g v sin\alpha.$

Pour une nacelle descendante, de masse $M_{n}$, la vitesse est $-v(cos\alpha\vec{x}_{0} + sin\alpha\vec{y}_{0})$ et $\mathcal{P} =$
$+M_{n} g v sin\alpha$. En sommant sur les $N/2 - 3$ nacelles de chaque sens :

$\mathcal{P}(pes \rightarrow nacelles/0) = \bigl(\frac{N}{2} - 3\bigr)g v sin\alpha\Bigl[ - (M_{n} + M_{c}) + M_{n}\Bigr] = -\bigl(\frac{N}{2} - 3\bigr)M_{c} g v sin\alpha.$

La masse à vide $M_{n}$ disparaît, exactement comme la masse du câble en Q11 : seule la dissymétrie
de charge entre les deux brins consomme de la puissance. Avec $v = k_{tp} \omega_{m}$ :

$\mathcal{P}(pes \rightarrow nacelles/0) = C \omega_{m}, C = -\bigl(\frac{N}{2} - 3\bigr)M_{c} g k_{tp} sin\alpha .$

Application numérique, avec $sin(12,9^{\circ}) = 0,2233$ :

$C = -33 \times 650 \times 9,81 \times 3,829 \times 10^{-2} \times 0,2233 = -1,80 \times 10^{3} N \cdot m .$

$\square$

**Commentaire du correcteur.** Le signe est la réponse. $C$ est négatif : la pesanteur s'oppose au
mouvement d'ensemble, c'est un couple résistant ramené à l'axe moteur, et c'est lui que le moteur
devra vaincre en Q13. Une valeur positive signalerait une erreur d'orientation. Deuxième piège :
écrire $cos\alpha$ au lieu de $sin\alpha$ — c'est la composante verticale du déplacement qui travaille contre le
poids, donc $sin\alpha$; on peut le vérifier sur le cas limite $\alpha = 0$ (télésiège horizontal), où la pesanteur ne
doit rien coûter, ce que donne bien $sin0 = 0$. Troisième piège : conserver $M_{n}$ dans le résultat. Enfin,
l'homogénéité se contrôle : $M_{c} g$ est une force, $k_{tp}$ une longueur par radian, le produit est bien un
couple.

nacelle montante (chargée)
$\vec{v}$

$(M_{n} + M_{c})\vec{g} -\vec{v} Mn\vec{g}$

nacelle descenda $\vec{yn}_{0}$ te (vide)

$\vec{x}_{0}$
$\alpha$

**Figure 3** – Bilan de puissance de pesanteur (Q11–Q12) : les deux brins de câble se compensent
exactement (masses égales, vitesses opposées); pour les nacelles, seule la charge $M_{c}$, présente d'un
seul côté, subsiste. La composante utile de la vitesse est $v sin\alpha$.
### Q13

**Stratégie.** Le théorème de l'énergie cinétique appliqué à un ensemble de solides fait intervenir,
outre les actions extérieures, la puissance des inter-efforts. Ici toutes les liaisons sont parfaites et le
roulement se fait sans glissement : seule subsiste la puissance de la motorisation. En régime stabilisé
le membre de gauche s'annule.
**Rédaction.** On isole $(\Sigma)$ : les $N - 6$ nacelles entraînées, le câble, les deux poulies, le réducteur
et le rotor du moteur. Le théorème de l'énergie cinétique dans le référentiel galiléen lié au sol s'écrit

$\frac{dE_{c}(\Sigma/0)}{dt} = \mathcal{P}(\Sigma \rightarrow \Sigma/0) + \mathcal{P}_{int}(\Sigma).$

Membre de gauche. $E_{c}(\Sigma/0) = \frac{1}{2}J_{éq} \omega_{m}^{2}$ (questions Q6 à Q10). En régime stabilisé, $\omega_{m}$ est constante,
donc $dE_{c}/dt = 0$.
Actions extérieures. La pesanteur : nulle sur le câble (Q11), nulle sur les poulies, le réducteur
et le rotor (leurs centres d'inertie sont fixes), et égale à $C \omega_{m}$ sur les nacelles (Q12). Les liaisons au
bâti (pivots) sont supposées parfaites, donc de puissance nulle.
Inter-efforts. Les liaisons internes sont parfaites, et le câble ne glisse ni sur les poulies ni sur
les galets des pylônes : leur puissance est nulle. Seule subsiste la puissance de la motorisation,
$\mathcal{P}(moteur \rightarrow poulie motrice/0) = P_{mutile}$.

Il vient donc $0 = C \omega_{m} + P_{mutile}$, soit

$P_{mutile} = -C \omega_{m} .$

$C$ étant négatif, $P_{mutile}$ est bien positive : le moteur fournit de la puissance. $\square$

**Commentaire du correcteur.** Il faut écrire le théorème avec ses deux termes de puissance —
extérieure et intérieure — et justifier l'annulation de chacun de ceux qu'on écarte, sinon la question
devient une simple affirmation. Le piège de fond : croire que $P_{mutile}$ est une puissance extérieure.
Le moteur est dans $(\Sigma)$; l'action du stator sur le rotor, puis du rotor sur la poulie via le réducteur,
sont des inter-efforts. Le signe est le second piège : écrire $P_{mutile} = C \omega_{m}$ donnerait une puissance
négative, c'est-à-dire un télésiège qui produit de l'énergie en montant des skieurs.
### Q14

**Stratégie.** On applique Q13 à la valeur limite de $C$ donnée par l'énoncé et à la vitesse nominale,
puis on compare le rapport obtenu au seuil $s > 3$ de l'exigence id = « 1.1 ».

**Rédaction.** L'énoncé impose la valeur pratique $C \simeq -900 N \cdot m$ (la charge de six skieurs de
$108 kg$ par nacelle montante, qui donnerait $C = -1800 N \cdot m$, n'étant jamais atteinte en exploitation). À la vitesse nominale $\omega_{mnom} = 132,7 rad \cdot s^{-1}$ :

$P_{mutile} = -C \omega_{mnom} = 900 \times 132,7 = 1,194 \times 10^{5} W = 119 kW.$

Le moteur implanté a pour puissance nominale $P_{mnom} = 415 kW$, d'où

$s = \frac{P_{mnom}}{P_{mutile}} = \frac{415}{119,4} = 3,5 .$

L'exigence id = « 1.1 » réclame $s > 3$ : elle est **vérifiée**, avec une marge confortable. $\square$

**Commentaire du correcteur.** Il faut utiliser la valeur $C = -900 N \cdot m$ que l'énoncé impose,
et non le $-1800 N \cdot m$ de Q12 : avec ce dernier on trouverait $P_{mutile} = 239 kW$ et $s = 1,7 < 3$, donc
une exigence non tenue — conclusion opposée, obtenue en ne lisant pas le paragraphe qui précède
la question. C'est le type même de la question où la lecture vaut plus que le calcul. Le second piège
est l'oubli de conversion : $415$ est en kilowatts, $P_{mutile}$ sort en watts. Enfin, $s$ est un rapport de
puissances, donc sans dimension : annoncer « $s = 3,5$ kW » est une faute d'homogénéité.

## Partie C — Étude de l'exigence Id = « 1.2 »
### Q15

**Stratégie.** On écrit les quatre équations simplifiées dans le domaine de Laplace à conditions
initiales nulles, on les traduit en blocs sur le document réponse, puis on résout le système linéaire
en $\Omega_{m}$ pour obtenir les deux fonctions de transfert. Le théorème de superposition permet de traiter
séparément $U_{m}$ et $C_{r}$, le système étant linéaire.
**Rédaction.** Avec $Ldi/dt$ et $f_{éq} \omega_{m}$ négligés, les quatre équations deviennent

$(E_{1}) u_{m} = Ri + e, (E_{2}) J_{éq}\frac{d\omega_{m}}{dt} = c_{m} + c_{r}, (E_{3}) e = k \omega_{m}, (E_{4}) c_{m} = k i.$

Dans le domaine de Laplace, à conditions initiales nulles :

$I(p) = \frac{1}{R}\bigl(U_{m}(p) - E(p)\bigr), C_{m}(p) = k I(p), \Omega_{m}(p) = \frac{1}{J_{éq} p}\bigl(C_{m}(p) + C_{r}(p)\bigr), E(p) = k \Omega_{m}(p).$

Le schéma-bloc du document réponse se complète donc ainsi : premier sommateur $U_{m}(p) - E(p)$
(signe $-$ sur la voie de retour), bloc $1/R$, bloc $k$, second sommateur $C_{m}(p)+C_{r}(p)$ (deux signes $+$),
bloc $1/(J_{éq}p)$, et bloc $k$ sur la voie de retour.
Résolution. En substituant,

$J_{éq} p\Omega_{m} = \frac{k}{R}\bigl(U_{m} - k \Omega_{m}\bigr) + C_{r} =\Rightarrow \bigl(J_{éq} p + \frac{k^{2}}{R}\bigr)\Omega_{m} = \frac{k}{R} U_{m} + C_{r}.$

D'où, par identification avec $\Omega_{m}(p) = H_{m}(p)U_{m}(p) + H_{r}(p)C_{r}(p)$ et mise sous forme canonique :

$H_{m}(p) = \frac{K_{m}}{1 + T_{m} p}$ avec $K_{m} = \frac{1}{k}, T_{m} = \frac{RJ_{éq}}{k^{2}} , H_{r}(p) = \frac{K_{r}}{1 + T_{m} p}$ avec $K_{r} = \frac{R}{k^{2}} .$

Ce sont deux premiers ordres de même constante de temps $T_{m}$ — c'est le même système physique
vu depuis deux entrées différentes.
Unités. $K_{m}$ en $rad \cdot s^{-1} \cdot V^{-1}$ (une vitesse par volt); $K_{r}$ en $rad \cdot s^{-1} \cdot N^{-1} \cdot m^{-1}$ (une vitesse par
newton-mètre); $T_{m}$ en secondes.
Valeurs numériques avec $R = 15 m\Omega$, $k = 3 N \cdot m \cdot A^{-1}$ et $J_{éq} \simeq 106 kg \cdot m^{2}$ : $K_{m} =$
$0,33 rad \cdot s^{-1} \cdot V^{-1}$, $K_{r} = 1,7 \times 10^{-3} rad \cdot s^{-1} \cdot N^{-1} \cdot m^{-1}$, $T_{m} = 0,18 s$. $\square$

$C_{r}(p)$
$U_{m}(p+) I(p) C_{m}(+p) +$
$\frac{1}{R} k \frac{1}{J_{éq} p} \Omega_{m}(p)$

$-$

$E(p)$
$k$

**Figure 4** – Document réponse DR2 complété : modèle de la machine à courant continu avec $Ldi/dt$
et $f_{éq} \omega_{m}$ négligés. La boucle de retour porte la force contre-électromotrice $E(p) = k \Omega_{m}(p)$, qui est
un retour naturel, non un asservissement.

**Commentaire du correcteur.** Le signe du premier sommateur est un point noté : la force
contre-électromotrice se retranche de la tension d'alimentation, alors que le couple résistant s'ajoute

algébriquement au couple moteur dans $(E_{2})$ telle qu'elle est écrite (c'est pourquoi $c_{r}$ sera trouvé négatif en Q19). Recopier l'équation de l'énoncé sans en changer les signes évite toute erreur. Deuxième
exigence : la forme canonique est demandée, donc un numérateur réduit au gain statique et un dénominateur commençant par $1$; écrire $H_{m} = k/(RJ_{éq}p+k^{2})$ est juste mais ne répond pas à la question.
Troisième point : les unités sont explicitement demandées; $K_{m} = 1/k$ s'exprime en $rad \cdot s^{-1} \cdot V^{-1}$
parce que $k$ vaut aussi bien $N \cdot m \cdot A^{-1}$ que $V \cdot s \cdot rad^{-1}$, comme le rappelle l'énoncé.
### Q16

**Stratégie.** Chaque essai en régime permanent fournit une équation linéaire en les deux inconnues
$R$ et $k$ : c'est un système $2 \times 2$ que l'on met sous forme matricielle, la seule précaution étant de
convertir les vitesses en $rad \cdot s^{-1}$ pour rester cohérent avec l'unité de $k$.

**Rédaction.** En régime permanent, $di/dt = 0$ et $(E_{1})$, $(E_{3})$ donnent $u_{m} = Ri + k \omega_{m}$. Les deux
essais fournissent
$\Bigl\{422894,,79RR ++ \omega\omega_{2}^{1} kk == 246050,,20$ avec $\omega_{1} = \frac{\pi}{30}\times840 = 87,96 rad \cdot s^{-1}, \omega_{2} = \frac{\pi}{30}\times1267 = 132,68 rad \cdot s^{-1}.$

D'où, sous la forme $AX = B$ demandée :

$A = \bigl(248249,,97 18372,,9668\bigr), X = \bigl(Rk\bigr), B = \bigl(246050,,20\bigr)$

soit $a_{11} = 284,9$, $a_{12} = 87,96$, $a_{21} = 429,7$, $a_{22} = 132,68$, $b_{1} = 265,2$ et $b_{2} = 400,0$.

Report sur le document réponse DR3.

`import numpy as np`
```
A = np.array([[284.9, 840*np.pi/30], [429.7, 1267*np.pi/30]])
B = np.array([265.2, 400.0])
X = np.linalg.solve(A, B)
```
L'exécution donne $X \simeq (0,41 ; 1,67)$, soit $R \simeq 0,4 \Omega$ et $k \simeq 1,7 N \cdot m \cdot A^{-1}$ : c'est bien, comme
l'annonce l'énoncé, un ordre de grandeur et non une mesure. $\square$

**Commentaire du correcteur.** Trois remarques.
(i) L'unité de $\omega$ n'est pas négociable : si l'on garde les vitesses en $tr \cdot min^{-1}$, le $k$ obtenu est
exprimé en $V \cdot min \cdot tr^{-1}$ et n'est plus comparable au $3 N \cdot m \cdot A^{-1}$ de la suite.

(ii) La bibliothèque attendue est `numpy` et la fonction `numpy.linalg.solve`; écrire `X =`
`A**(-1)*B` ne fonctionne pas avec des tableaux `numpy` ( `**` y est l'élévation à la puissance terme à
terme). `np.linalg.inv(A) @ B` serait accepté mais est numériquement moins bon.
(iii) Le point le plus intéressant est ailleurs. Les deux essais sont presque proportionnels :

$\frac{265,2}{400,0} = 0,6630, \frac{284,9}{429,7} = 0,6630, \frac{840}{1267} = 0,6630.$

Le déterminant de $A$ vaut $2,1$ pour des coefficients de l'ordre de $10^{2}$ : le système est très mal
conditionné. Concrètement, arrondir $\omega_{1}$ et $\omega_{2}$ à quatre chiffres significatifs ( $87,96$ et $132,68$) donne
encore $R = 0,41$ et $k = 1,67$, mais les arrondir à $88,0$ et $132,7$ donne $R = 1,08$ et $k = -0,48$ —
un $k$ négatif, physiquement absurde. C'est pourquoi l'énoncé ne retient de ce calcul qu'un ordre
de grandeur et fournit ensuite les valeurs moyennes issues d'une série de mesures, $R = 15 m\Omega$ et
$k = 3 N \cdot m \cdot A^{-1}$. On vérifie d'ailleurs que ces valeurs restituent les mesures à $1 \%$ près ( $0,015 \times$
$284,9 + 3 \times 87,96 = 268 V$ pour $265,2$ mesurés) : ce sont donc bien les bonnes, et ce sont les $1 \%$
d'écart de mesure qui, amplifiés par le mauvais conditionnement, ruinent l'identification à deux
points. Signaler cela sur la copie est un bon réflexe d'ingénieur; il n'est pas exigible, l'étude du
conditionnement étant explicitement hors programme.

### Q17

**Stratégie.** La figure 4 montre une droite : la décélération est donc constante, et sa valeur se
lit sur les deux points extrêmes. La constance même de cette pente est l'argument qui valide la
simplification de $(E_{2})$.
**Rédaction.** Sur $[0;t_{f}]$, la courbe de la figure 4 est un segment de droite joignant $(0;N_{0})$ à
$(t_{f} ;0)$. La vitesse angulaire décroît donc linéairement :

$\omega_{m}(t) = \omega_{0} \bigl(1 - \frac{t}{t_{f}}\bigr)$ avec $\omega_{0} = \frac{\pi}{30}N_{0},$

d'où
$\frac{d\omega_{m}}{dt} = -\frac{\omega_{0}}{t_{f}} = -\frac{\pi N_{0}}{30t_{f}}$ (constante sur $[0;t_{f}]) .$

Validation de l'hypothèse simplificatrice. L'alimentation étant coupée, $i = 0$ donc $c_{m} = 0$, et $(E_{2})$
complète s'écrirait
$J_{éq}\frac{d\omega_{m}}{dt} = c_{r0} - f_{éq} \omega_{m}.$

Si $f_{éq}$ n'était pas négligeable, le second membre dépendrait de $\omega_{m}$ donc du temps : la décélération
varierait au cours du ralentissement et la courbe serait une exponentielle (concave), pas une droite.
Or la décélération relevée est constante sur tout l'intervalle : le terme $f_{éq} \omega_{m}$ est donc négligeable
devant $c_{r0}$, ce qui **confirme** l'hypothèse simplificatrice faite sur $(E_{2})$. $\square$

nacelles chargées, $t_{f} = 8,9$ s
$1$) nacelles vides, $tf = 10,3$ s
$- 1,000$
ni
$\cdot$ mr
t( $500$
$m$
$N$

$0$
$0 2 4 6 8 10 12$
$t$ (s)

**Figure 5** – Arrêt sans freinage (figure 4 de l'énoncé) : la décroissance est linéaire, ce qui impose une
décélération constante et valide la suppression du terme $f_{éq} \omega_{m}$. La pente est plus raide en charge,
le couple résistant y étant plus grand.

**Commentaire du correcteur.** La question comporte deux volets et le second, la justification,
est celui qui distingue les copies. Le raisonnement doit être fait dans le bon sens : c'est la forme
observée (droite) qui valide l'hypothèse, et non l'inverse. Erreur de signe classique : annoncer une
décélération positive; il s'agit d'un ralentissement, la dérivée est négative. Erreur d'unité : la question
demande le résultat en $rad \cdot s^{-2}$, ce qui impose de convertir $N_{0}$ par le facteur $\pi/30$.
### Q18

**Stratégie.** Intégration directe de $(E_{2})$ simplifiée avec $c_{r}$ constant et $c_{m} = 0$, puis conversion en
tours par minute.
**Rédaction.** Alimentation coupée : $i = 0$ donc $c_{m} = k i = 0$. Avec $f_{éq}$ négligé et $c_{r}(t) = c_{r0}$
constant, $(E_{2})$ devient

$J_{éq}\frac{d\omega_{m}}{dt} = c_{r0} =\Rightarrow \frac{d\omega_{m}}{dt} = \frac{c_{r0}}{J_{éq}}$ (constante)$.$

En intégrant entre $0$ et $t$, avec $\omega_{m}(0) = \omega_{0}$ :
$\omega_{m}(t) = \frac{c_{r0}}{J_{éq}} t + \omega_{0}.$

On passe en tours par minute par $N_{m} = \frac{30}{\pi} \omega_{m}$, d'où $N_{0} = \frac{30}{\pi} \omega_{0}$ et

$N_{m}(t) = \frac{30c_{r0}}{\pi J_{éq}} t + N_{0} .$

La forme obtenue est bien affine, en accord avec la figure 4; comme $c_{r0} < 0$ (couple résistant), la
pente est négative. $\square$

**Commentaire du correcteur.** La question dit « en déduire » : elle attend qu'on parte de
$(E_{2})$ et qu'on justifie explicitement $c_{m} = 0$ (alimentation coupée $\Rightarrow i = 0 \Rightarrow c_{m} = k i = 0$). Le
facteur $30/\pi$ de l'énoncé est le contrôle : s'il ne sort pas, c'est que la conversion a été faite dans le
mauvais sens. Attention aussi à ne pas confondre $c_{r0}$, couple résistant algébrique et négatif, avec sa
valeur absolue : la formule de l'énoncé est écrite avec $c_{r0}$ signé, et c'est ce signe qui rend la droite
décroissante.
### Q19

**Stratégie.** Deux temps. Avant $t = 0$ le régime est stabilisé : la dérivée s'annule dans $(E_{2})$, ce
qui donne $c_{r0}$ à partir du courant mesuré. Puis on écrit que la droite de Q18 atteint zéro en $t = t_{f}$,
ce qui donne $J_{éq}$.
**Rédaction.** Couple résistant. En phase stabilisée avant $t = 0$, $d\omega_{m}/dt = 0$, donc $(E_{2})$ s'écrit

$0 = c_{m} + c_{r0} = k I(0^{-}) + c_{r0} =\Rightarrow c_{r0} = -k I(0^{-}) .$

Applications numériques avec $k = 3 N \cdot m \cdot A^{-1}$ :

$c_{r0-v} = -3 \times 360 = -1,08 \times 10^{3} N \cdot m , c_{r0-c} = -3 \times 520 = -1,56 \times 10^{3} N \cdot m .$

Inertie équivalente. La droite de Q18 s'annule en $t = t_{f}$ :

$0 = \frac{30c_{r0}}{\pi J_{éq}} t_{f} + N_{0} =\Rightarrow J_{éq} = -\frac{30c_{r0} t_{f}}{\pi N_{0}} = -\frac{c_{r0} t_{f}}{\omega_{0}} .$

Avec $N_{0} = 1267 tr \cdot min^{-1}$, soit $\omega_{0} = 132,7 rad \cdot s^{-1}$ :

$J_{éq-v} = \frac{1080 \times 10,3}{132,7} = 84 kg \cdot m^{2} , J_{éq-c} = \frac{1560 \times 8,9}{132,7} = 1,05 \times 10^{2} kg \cdot m^{2} .$

Recoupement avec la partie B. La question Q10 donnait, par bilan d'inertie et en configuration
chargée, $J_{éq} = 106 kg \cdot m^{2}$ ; la mesure d'arrêt donne ici $105 kg \cdot m^{2}$, soit un écart de $1 \%$. Deux
méthodes totalement indépendantes, l'une théorique, l'autre expérimentale, convergent : le modèle
est validé. De même l'écart $J_{éq-c} - J_{éq-v} = 21 kg \cdot m^{2}$ est à comparer à la contribution de la charge
calculée en Q10, soit $31 kg \cdot m^{2}$ pour des nacelles pleines : l'essai « en charge » correspond donc
à environ deux tiers de la charge maximale, ce qui est cohérent avec l'indication de l'énoncé selon
laquelle la charge limite n'est jamais atteinte en exploitation. $\square$

**Commentaire du correcteur.** Le signe de $c_{r0}$ est le point délicat : l'équation $(E_{2})$ telle qu'elle
est écrite additionne $c_{m}$ et $c_{r}$, donc un couple qui freine est négatif. Beaucoup de copies écrivent
$c_{r0} = +k I$ puis obtiennent une inertie négative sans réagir. Deuxième piège : oublier de convertir
$N_{0}$ en $rad \cdot s^{-1}$ dans $J_{éq} = -c_{r0}t_{f}/\omega_{0}$, ce qui donne une inertie environ dix fois trop petite. Le
recoupement avec Q10 n'est pas demandé mais il est décisif : il transforme une application numérique
en validation de modèle, et c'est l'objet même d'une épreuve de sciences de l'ingénieur.

### Q20

**Stratégie.** Question de cours, à traiter en quelques lignes : une dynamo tachymétrique est une
génératrice à courant continu à flux inducteur constant, exploitée en capteur.
**Rédaction.** Une dynamo tachymétrique est une petite machine à courant continu à excitation
constante (aimants permanents), dont l'induit est entraîné par l'arbre dont on veut mesurer la
vitesse. Les conducteurs de l'induit balaient le champ inducteur fixe; par la loi de Faraday-Lenz, il
y apparaît une force électromotrice induite proportionnelle à la vitesse de rotation, le flux inducteur
étant constant :
$u(t) = k_{dt} \omega_{m}(t).$

Le collecteur redresse cette f.é.m. de sorte que la tension délivrée est continue et de signe donné par
le sens de rotation. La machine fonctionne à vide (courant débité quasi nul dans l'électronique de
mesure), si bien que la chute ohmique interne est négligeable et que la tension aux bornes est bien
l'image de la vitesse. $\square$

**Commentaire du correcteur.** Il faut dire pourquoi la tension est proportionnelle à la vitesse :
c'est le flux inducteur constant qui l'assure. Une réponse qui se contente de « elle délivre une tension
proportionnelle à la vitesse » décrit la caractéristique sans expliquer le principe, ce que la question
demande. Ne pas confondre avec un codeur incrémental (capteur numérique de position, qui exigerait
une dérivation) : c'est précisément la distinction que le sujet exploite ensuite, puisque la sortie
analogique de la dynamo est bruitée et doit être filtrée.
### Q21

**Stratégie.** On lit l'amplitude crête à crête du signal brut sur le graphe supérieur de la figure 5, on
la convertit en vitesse par le gain $k_{dt}$, puis on la rapporte à la vitesse nominale. La proportionnalité
$v \propto N_{m}$ transporte le résultat relatif au câble.

**Rédaction.** Lecture du graphe. Le signal brut oscille autour d'une valeur moyenne de $76 V$, ce
qui est cohérent : $k_{dt} N_{m} = 0,06 \times 1267 = 76,0 V$. Ses extrêmes sont $u_{max} \simeq 82 V$ et $u_{min} \simeq 69 V$,
soit une amplitude crête à crête
$\Delta u \simeq 13 V.$

Conversion en vitesse. Le gain de la dynamo étant $k_{dt} = 0,06 V \cdot min \cdot tr^{-1}$,

$\Delta N_{m} = \frac{\Delta u}{k_{dt}} = \frac{13}{0,06} = 2,2 \times 10^{2} tr \cdot min^{-1} .$

Fluctuation relative. La chaîne cinématique étant de gain constant, $v = k_{tp}\omega_{m}$ est proportionnelle
à $N_{m}$, donc les fluctuations relatives sont identiques :

$\vert\frac{\Delta v}{v}\vert = \frac{\Delta N_{m}}{N_{m}} = \frac{217}{1267} = 17 \% .$

bcârubtlCeeoqenusftirofl **t** nu **r** t **è** cat **s** tuio **l** e **o** nà **in** àcedl'peeoxliiagnetsna:ctueisn.faLciâ'rebexlie—gdenedc' $9$ eu$,$ n $5$ idtfoa=nctn«eeus1r.e2 $3$ n»ternaimvînipraoonnste. $1$ C $\vert0\Delta6$ e $vk$ n$/g$' $v$ e $\vert\cdot$ st $m<c_{2}5$ erpa $\%$ emn:deanavnéestcàp $1$ al $7$'sax $\%$ lae,mvlaiotemtseseuesrudnruee

peut pas varier de $17 \%$ en quelques dixièmes de seconde. Ce qui fluctue, c'est la mesure : le signal
est bruité (commutation du collecteur de la dynamo, parasites électromagnétiques de l'armoire de
puissance voisine, quantification de l'oscilloscope). C'est pourquoi l'énoncé enchaîne sur un filtrage :
la trace filtrée du graphe inférieur reste contenue dans une bande d'environ $1,3 V$, soit $22 tr \cdot min^{-1}$
et $1,7 \%$ — cette fois conforme à l'exigence. $\square$

**Commentaire du correcteur.** Trois écueils. (i) L'axe des ordonnées de la figure 5 est en volts,
pas en tours par minute : sans division par $k_{dt}$, on annonce « $13 tr \cdot min^{-1}$ », soit $1 \%$, et on conclut

à tort que l'exigence est tenue. (ii) Le gain $k_{dt}$ est donné en $V \cdot min \cdot tr^{-1}$ : ici on ne convertit pas,
puisque le résultat est demandé en $tr \cdot min^{-1}$. (iii) La lecture graphique doit être annoncée comme
telle, avec ses extrêmes; donner $\Delta u$ à trois chiffres significatifs à partir d'un tracé bruité serait
une fausse précision. Enfin, la question de fond mérite une phrase : distinguer la fluctuation de la
grandeur et la fluctuation de sa mesure est exactement ce que le filtrage vient corriger.
### Q22

**Stratégie.** On repasse de la fonction de transfert à l'équation différentielle en développant le
dénominateur et en remplaçant $p$ par l'opérateur de dérivation, ce qui est licite à conditions initiales
nulles pour un système linéaire à coefficients constants.
**Rédaction.** Par définition, $U^{\ast}(p)(1 + \tau p)^{2} = U(p)$, soit en développant

$U^{\ast}(p)\bigl(1 + 2\tau p + \tau^{2}p^{2}\bigr) = U(p).$

$p$ correspondant à la dérivation temporelle (conditions initiales nulles), il vient

$\tau^{2} u\ddot^{\ast}(t) + 2\tau u\dot^{\ast}(t) + u^{\ast}(t) = u(t) .$

On reconnaît un second ordre de pulsation propre $\omega_{0} = 1/\tau$ et de coefficient d'amortissement $\xi = 1$,
c'est-à-dire le régime critique annoncé (double pôle réel en $p = -1/\tau$) : le filtre est le plus rapide
possible sans dépassement. $\square$

**Commentaire du correcteur.** L'oubli du double produit $2\tau p$ dans le développement de $(1 +$
$\tau p)^{2}$ est l'erreur la plus fréquente et elle est fatale pour Q23. Vérification immédiate : en régime
permanent constant, toutes les dérivées s'annulent et il reste $u^{\ast} = u$, ce qui traduit bien le gain
unitaire annoncé par l'énoncé. Rattacher la forme obtenue à $u\ddot^{\ast}/\omega_{0}^{2} + 2\xi u\dot^{\ast}/\omega_{0} + u^{\ast} = u$ et constater
$\xi = 1$ n'est pas exigé mais justifie l'appellation « régime critique ».
### Q23

**Stratégie.** On discrétise l'équation différentielle de Q22 avec le schéma « à gauche » imposé,
appliqué deux fois pour la dérivée seconde, puis on isole $u_{i}^{\ast}$ et l'on introduit $x = \tau/T_{e}$.
**Rédaction.** Le schéma arrière appliqué à $u^{\ast}$ donne

$\ast \ast \ast \ast \ast \ast \ast \ast \ast$
$u\dot (t_{i}) = \frac{u_{i} - u_{i-1}}{T_{e}}, u\ddot (t_{i}) = \frac{u\dot (t_{i}) - u\dot (t_{i-1})}{T_{e}} = \frac{u_{i} - 2u_{i-1} + u_{i-2}}{T^{2}}.$

$e$
En reportant dans l'équation de Q22 écrite à l'instant $t_{i}$ :

$2 \ast \ast \ast \ast \ast \ast$
$\tau \frac{u_{i} - 2u_{i-1} + u_{i-2}}{T^{2}} + 2\tau \frac{u_{i} - u_{i-1}}{T_{e}} + u_{i} = u_{i}.$

$e$
Tous les termes du membre de gauche font apparaître le rapport $\tau/T_{e}$ : en posant $x = \tau/T_{e}$, on a
$\tau^{2}/T_{e}^{2} = x^{2}$ et $\tau/T_{e} = x$, et l'équation s'écrit sans aucune manipulation supplémentaire

$x^{2} \bigl(u_{i}^{\ast} - 2u_{i-1}^{\ast} + u_{i-2}^{\ast}\bigr) + 2x\bigl(u_{i}^{\ast} - u_{i-1}^{\ast}\bigr) + u_{i}^{\ast} = u_{i}.$

On regroupe les termes en $u_{i}^{\ast}$ :

$\bigl(x^{2} + 2x + 1\bigr)u_{i}^{\ast} = u_{i} + \bigl(2x^{2} + 2x\bigr)u_{i-1}^{\ast} - x^{2} u_{i-2}^{\ast},$

soit, puisque $x^{2} + 2x + 1 = (1 + x)^{2}$ et $2x^{2} + 2x = 2x(1 + x)$ :

$u_{i}^{\ast} = a_{0} u_{i} + a_{1} u_{i-1}^{\ast} + a_{2} u_{i-2}^{\ast}$ avec $a_{0} = \frac{1}{(1 + x)^{2}}, a_{1} = \frac{2x}{1 + x}, a_{2} = -\frac{x^{2}}{(1 + x)^{2}} .$

Contrôle. La somme des trois coefficients doit valoir $1$ pour que le filtre laisse passer une entrée
constante sans l'atténuer (gain statique unitaire) :

$a_{0} + a_{1} + a_{2} = \frac{1 + 2x(1 + x) - x^{2}}{(1 + x)^{2}} = \frac{1 + 2x + x^{2}}{(1 + x)^{2}} = 1. \checkmark$

ssOoérlredtcireteifed.set gdroamndineéuerp:a $Tr^{e}$ s $=$ on $1$ p $0$ r $0$ op $\mu$ r $s$ eepta $T$ s $s^{e}$ é $\ll$, ce $\tau$ qduoinensetnbti $x$ en $\gg$ le $1$ c,odmopnocrt $ae^{0}$ m $\rightarrow$ ent $0$,d $a$' $u^{1}$ n $\rightarrow$ fil $2$ treetp $aa^{2}$ ss $\rightarrow$ e-b$-$ as $1$ t:rè $\square$ las

**Commentaire du correcteur.** Deux pièges de calcul. (i) La dérivée seconde s'obtient en appliquant deux fois le schéma arrière, ce qui fait apparaître $u_{i-2}^{\ast}$ ; utiliser un schéma centré donnerait
$u_{i+1}^{\ast}$, c'est-à-dire un filtre non causal, irréalisable en temps réel — l'énoncé impose d'ailleurs l'écriture « à gauche ». (ii) Le signe de $a_{2}$ est négatif; l'annoncer positif casse le contrôle de somme. Ce
contrôle de somme est le meilleur outil de vérification de la question et coûte deux lignes : il faut le
faire figurer.
### Q24

**Stratégie.** Une phrase, mais la bonne : il s'agit de citer l'avantage principal, donc celui qui
distingue structurellement le numérique de l'analogique.
**Rédaction.** L'avantage principal est la **souplesse de réglage** : les coefficients $a_{0}$, $a_{1}$, $a_{2}$ ne
sont que des nombres en mémoire du calculateur. Modifier la constante de temps $\tau$ du filtre — pour
l'adapter à une nouvelle vitesse d'exploitation, à un nouveau niveau de bruit ou à un remplacement
de capteur — se fait par une simple mise à jour logicielle, sans aucune intervention matérielle, alors
qu'un filtre analogique du second ordre exigerait de changer des résistances et des condensateurs.
Deux avantages complémentaires en découlent : l'absence de dérive des caractéristiques dans le
temps et avec la température (contrairement aux composants passifs), et la reproductibilité exacte
d'un exemplaire à l'autre (pas de dispersion de tolérance). $\square$

**Commentaire du correcteur.** La question demande l'avantage principal, au singulier : il faut
donc hiérarchiser et non dresser une liste. Répondre « c'est moins cher » est discutable et hors
sujet; répondre « c'est plus précis » est faux en toute généralité, puisque la quantification et la
période d'échantillonnage introduisent leurs propres limitations — ce que le programme demande
précisément de savoir nuancer.
### Q25

**Stratégie.** Le profil de vitesse imposé est trapézoïdal : rampe à accélération constante puis
palier. Le temps d'accélération se déduit de la définition de l'accélération moyenne, puis se compare
au seuil de l'exigence.
**Rédaction.** Pour $t \in [0;t_{acc}]$, l'accélération est constante et égale à $\gamma_{max}$, donc la vitesse croît
linéairement depuis $0$ : $v(t) = \gamma_{max} t$. Pour $t \geqslant t_{acc}$, la vitesse reste constante à $v_{n}$. La continuité en
$t_{acc}$ donne $v_{n} = \gamma_{max} t_{acc}$, soit

$t_{acc} = \frac{v_{n}}{\gamma_{max}} = \frac{5,08}{0,5} = 10,16 s .$

La distance parcourue pendant la phase d'accélération vaut $\frac{1}{2}\gamma_{max}t_{acc}^{2} = 25,8 m$, soit $2 \%$ du parcours : la mise en vitesse ne pénalise pas le débit calculé en Q1.
Confrontation à l'exigence. La sous-exigence « accélération douce » impose $t_{acc} > 10 s$. Avec
$t_{acc} = 10,16 s$, l'exigence est **vérifiée**, mais de justesse ( $1,6 \%$ de marge) : le démarrage le plus
rapide autorisé par le constructeur est calé au plus près du confort des usagers. $\square$

$v_{n}$
$1$)
$-\cdot$ s $4$
m(
$v 2$

$0$
$0 5 tacc 15 20$
$t$ (s)

**Figure 6** – Profil de vitesse du câble imposé par le démarrage le plus rapide autorisé : rampe de
pente $\gamma_{max} = 0,5 m \cdot s^{-2}$ jusqu'à $t_{acc} = 10,16$ s, puis palier à $v_{n} = 5,08 m \cdot s^{-1}$.

**Commentaire du correcteur.** L'énoncé renvoie ici à l'exigence id = « 1.2 »; en réalité la
sous-exigence « accélération douce : $t_{acc} > 10 s$ » figure dans l'exigence id = « 1.1 » de la figure 2.
C'est un lapsus de l'énoncé sans conséquence, mais il vaut mieux le signaler et comparer à la bonne
exigence que d'inventer un seuil dans l'exigence 1.2. Autre point : le tracé demandé doit comporter
les deux phases, la rampe et le palier, avec le raccord continu en $t_{acc}$ ; une courbe qui dépasserait $v_{n}$
puis redescendrait contredirait l'énoncé (« puis reste à cette vitesse constante »).
### Q26

**Stratégie.** La loi dynamique fournie donne directement le courant à partir de l'accélération.
Il n'y a que deux phases, à accélération constante puis nulle : le courant est donc constant par
morceaux. On compare son maximum au courant nominal du variateur.
**Rédaction.** La loi d'évolution dynamique fournie s'écrit $M_{éq} k_{tp} \gamma = k i - c_{r}$, d'où

$i = \frac{M_{éq} k_{tp} \gamma + c_{r}}{k}.$

Phase 1 ( $0 \leqslant t \leqslant t_{acc}$), avec $\gamma = \gamma_{max} = 0,5 m \cdot s^{-2}$, $M_{éq} = 65 \times 10^{3} kg$, $k_{tp} = 40 \times 10^{-3} m \cdot rad^{-1}$,
$c_{r} = 1800 N \cdot m$ et $k = 3 N \cdot m \cdot A^{-1}$ :

$M_{éq} k_{tp} \gamma_{max} = 65000 \times 0,040 \times 0,5 = 1300 N \cdot m, i_{1} = \frac{1300 + 1800}{3} = 1033 A .$

Phase 2 ( $t \geqslant t_{acc}$), avec $\gamma = 0$ (vitesse constante) :

$i_{2} = \frac{0 + 1800}{3} = 600 A .$

Vérification. Le courant maximal appelé est celui de la phase d'accélération, $i_{max} = 1033 A$, à
comparer au courant nominal $i_{nom} = 1064 A$ :

$\frac{i_{max}}{i_{nom}} = \frac{1033}{1064} = 0,971 < 1.$

L'intensité nominale n'est donc **jamais atteinte**, même dans ce pilotage volontairement contraignant (charge maximale et démarrage le plus rapide autorisé) — mais la marge n'est que de $3 \%$ :
le variateur est calibré au plus juste, ce qui confirme que $\gamma_{max} = 0,5 m \cdot s^{-2}$ est bien la limite
constructeur. $\square$

$1i^{n}0^{o}3^{m}3$
**marge** $3 \%$
)
A( $600$
$i$

$0$
$0 5 tacc 15 20$
$t$ (s)

**Figure 7** – Intensité appelée dans l'induit lors du démarrage le plus rapide autorisé : palier à $1033$
A pendant l'accélération, puis $600$ A en régime établi. Le seuil nominal $i_{nom} = 1064$ A (tireté) n'est
jamais franchi.

**Commentaire du correcteur.** Trois précautions. (i) L'énoncé impose $k_{tp} = 40 mm \cdot rad^{-1}$
« indépendamment de ce qui a été obtenu précédemment » : utiliser le $38,3 mm \cdot rad^{-1}$ de Q2/Q4
donnerait $i_{1} = 1015 A$, valeur proche mais non conforme à la consigne. (ii) Le couple résistant est ici
donné positif ( $c_{r} = 1800 N \cdot m$) et la loi fournie s'écrit avec un signe $-$ devant $c_{r}$ : il faut suivre la
convention de l'énoncé, différente de celle de $(E_{2})$ en Q19, sous peine d'obtenir $i_{1} = -167 A$. (iii) La
courbe doit montrer le saut de courant en $t_{acc}$ : la consigne d'accélération est discontinue, donc le
courant l'est aussi (le modèle néglige $L$, qui lisserait la transition en réalité). Il faut enfin conclure
explicitement sur la vérification demandée.
### Q27

**Stratégie.** Application directe de la formule du redresseur commandé fournie $\surd$, seule difficulté
$\frac{la}{2}$
étant d'identifier $U_{max}$ : c'est la valeur maximale de la tension composée, donc fois la tension
composée efficace du réseau, soit $391 V$ et non $226 V$.
**Rédac** $\surd$ **t n.** Le réseau est donné sous la forme $226 V/391 V$ : $226$ V est la tension simple efficace,
$\frac{io}{3}$
$391 = 226$ V la tension composée efficace. La formule fournie fait intervenir la tension composée
maximale : $\sqrt{2}$
$U_{max} = \times 391 = 553,0 V.$

La tension nominale d'induit du moteur est $u_{mnom} = 400 V$, d'où

$\langle U_{m}\rangle = \frac{3}{\pi} U_{max} cos\psi = 400 =\Rightarrow cos\psi = \frac{400\pi}{3 \times 553,0} = \frac{400}{528,0} = 0,7575,$

$\psi = arccos(0,7575) = 0,71 rad = 41^{\circ} .$

La valeur est bien dans $[0;\pi/2]$, domaine du fonctionnement redresseur (tension moyenne positive);
la tension maximale disponible, obtenue pour $\psi = 0$, serait $528 V$, ce qui laisse une réserve de $32 \%$
au-dessus du nominal. $\square$

**Commentaire** $\surd$ **correcteur.** Le piège unique mais redoutable est le choix de $U_{max}$. Avec
$\frac{du}{2}$
la tension simple ( $\times 226 = 320 V$) on obtiendrait $cos\psi = 400/305 = 1,31 > 1$, donc aucune
solution : l'absurdité même du résultat indique l'erreur et doit conduire à changer de tension. Second
point : $\psi$ est demandé en radians par l'énoncé (« $\psi$ (en rad) »); donner uniquement $41^{\circ}$ répond à
côté. Troisième point : la calculatrice doit être en mode radian ou la conversion faite explicitement.
### Q28

**Stratégie.** On combine l'équation de la machine en régime permanent, établie en Q16, avec
l'expression de la tension moyenne délivrée par le variateur, puis on convertit en tours par minute.

**Rédaction.** En régime permanent, $(E_{1})$ et $(E_{3})$ simplifiées donnent $\langle U_{m}\rangle = RI + k \Omega_{m}$, d'où

$\frac{3}{\pi}U cos\psi - RI$
$\Omega_{m-rp} = \frac{\langle U_{m}\rangle - RI}{k} = \frac{max}{k}.$

En passant en tours par minute, $N = \frac{30}{\pi}\Omega$ :

$N_{m-rp} = \frac{30}{\pi k} \bigl(\frac{3}{\pi} U_{max} cos\psi - RI\bigr) .$

Lecture physique. La vitesse est réglée par $\psi$ (terme dominant) et chute légèrement avec la charge
à travers $RI$ : c'est la caractéristique classique d'une machine à courant continu à excitation indépendante. La chute de vitesse en charge reste faible ici : pour $I = 600 A$, $RI = 9 V$, soit $2,3 \%$ de
$400 V$. $\square$

**Commentaire du correcteur.** La question demande une expression « en fonction des grandeurs
$\psi$, $U_{max}$, $R$, $I$ et $k$ » : il ne faut donc pas y laisser $\langle U_{m}\rangle$, qui doit être remplacé par son expression.
Le facteur de conversion $30/\pi$ est le second point noté. Enfin, la chute ohmique se retranche : un
signe $+$ décrirait une machine dont la vitesse augmente avec la charge.
### Q29

**Stratégie.** Trois critères permettent de trancher sans ambiguïté entre les trois courbes : le signe
de la tension (un pont de diodes ne peut pas délivrer de tension négative sur cette charge), la
période de l'ondulation (fixée par le nombre de phases et le type de redressement) et la forme des
raccords (arches de sinusoïde pour des diodes, fronts verticaux pour un convertisseur à découpage).
On identifie ensuite les deux autres courbes par les mêmes critères.
**Rédaction.** Analyse des trois courbes (abscisses en millisecondes, réseau à $50 Hz$ donc de période
$T = 20 ms$).
Courbe A. Suite d'arches de sinusoïde toutes positives, s'annulant périodiquement, de valeur crête
voisine de $340 V$; on compte huit arches sur $80 ms$, soit une période d'ondulation de $10 ms = T/2$.
Une tension toujours positive, formée d'arcs de la sinusoïde du réseau, sans aucun retard entre le
passage par zéro et le début de conduction, caractérise un **redressement monophasé double**
**a** pte **l** é **t** r **e** ioi **r** od **n** ne **an** a $T$ l **c** t$/$ **e** e $2$ r.n **n** aL **o** ta **n** ivve **c** a **o** dle **m**'uenr **m** vc **a** irr **n** oêtn **d** e **é**, $24$ d(p $0$ eo $V$ ln'otreddffierecGadcreease, $3$ t $4$ zl' $0$ oPr $V$ dDr,2ecàdoerdriegosrdpaeonsnd)de:ubrlaiednteenàlasiloatnenvdsaieloenusorsritmmieapxeliesmtda $\vert$ u $v$ le $($ r $t$ d$)$ é $\vert$ s',ueanduee

$\surd\frac{ns}{2}$
( $\times 226 = 320 V$).

Courbe C. Ondulation résiduelle faible autour d'une valeur moyenne élevée : la tension oscille
entre $478 V$ et $553 V$, avec vingt-quatre ondulations sur $80 ms$, soit une période de $3,33 ms = T/6$
( $300 Hz$). Ce sont exactement les valeurs d'un **redressement triphasé non commandé** (pont
PD3 à diodes) alimenté par le réseau $391 V$ :

$\sqrt{2}$
$u_{max} = \times 391 = 553 V, u_{min} = u_{max} cos \frac{\pi}{6} = 479 V, \langle u\rangle = \frac{3}{\pi} u_{max} = 528 V,$

et six commutations par période réseau donnent bien une ondulation à $300 Hz$. C'est la structure
du variateur d'induit, à ceci près que celui-ci est commandé (thyristors) : pour $\psi = 0$, la formule de
Q27 redonne précisément $528 V$.
Courbe B. Créneaux à fronts verticaux alternant entre $+337 V$ et $-335 V$, de période $10 ms$, la
portion positive occupant $8,5 ms$ sur $10$. Aucun montage à diodes ne peut produire ni des fronts verticaux ni une tension négative sur une charge de ce type : il s'agit d'un convertisseur à découpage,
plus précisément d'un hacheur réversible en pont en H (hacheur quatre quadrants), dont la valeur

moyenne $(2\alpha-1)E$ se règle par le rapport cyclique $\alpha \simeq 0,85$ — soit ici $\langle u\rangle \simeq 0,7\times336 = 235 V$. Le
même pont, commandé en pleine onde symétrique ( $\alpha = 0,5$), constituerait un onduleur monophasé.
**Conclusion (report sur DR4).** L'inducteur de la machine à courant continu est alimenté par un
redresseur monophasé non commandé : la courbe correspondante est la courbe A . La courbe C est
celle d'un redresseur triphasé (pont PD3) à diodes, la courbe B celle d'un convertisseur à découpage
(hacheur en pont, ou onduleur si la commande est symétrique). $\square$

A — redresseur monophasé PD2 à diodes ( $T/2 = 10$ ms)
$400$
)
V( $200$
$u$
$0$
$0 10 20 30 40 50 60 70 80$
B — hacheur en pont (découpage, $\alpha = 0,85$)
$400$
) $200$
V( $0$
$u -200$
$-400$
$0 10 20 30 40 50 60 70 80$
C — redresseur triphasé PD3 à diodes ( $T/6 = 3,33$ ms)
$600$
)V $400$
(
$u 200$
$0$
$0 10 20 30 40 50 60 70 80$
$t$ (ms)

**Figure 8** – Reconstruction des trois courbes du document réponse DR4. Les trois critères de discrimination sont le signe de la tension, la période de l'ondulation rapportée à la période réseau $T = 20$
ms, et la nature des raccords (arcs de sinusoïde contre fronts verticaux).

**Commentaire du correcteur.** La question demande une justification « rigoureuse » : il ne suffit
pas de désigner A, il faut donner les trois critères. Le critère le plus sûr est la **période de l'ondulation**
— $T/2$ pour un pont monophasé, $T/6$ pour un pont triphasé — car il ne dépend d'aucune lecture
d'amplitude. Le piège est de choisir C, dont l'allure « bien continue » évoque une alimentation
d'inducteur de qualité : mais C est triphasée, ce que l'énoncé exclut en précisant « monophasé ».
Piège symétrique : rejeter A parce que la tension s'y annule périodiquement — c'est justement la
signature d'un redressement à diodes non filtré, et l'inductance propre de l'enroulement inducteur
suffit à lisser le **courant**. Enfin, ne pas confondre « non commandé » (diodes, conduction dès que la
tension est favorable) et « commandé » (thyristors, conduction retardée de $\psi$) : c'est précisément la
différence entre le montage de l'inducteur et celui de l'induit étudié en Q27.
### Q30

**Stratégie.** Question peu guidée : on attend une démarche explicite. Il faut relier le paramètre
de réglage à l'équation de la vitesse pour chaque technologie de machine, puis conclure sur la conséquence matérielle du changement.

**Rédaction.** Cas de la machine à courant continu. La relation établie en Q28,

$\Omega_{m} = \frac{\langle U_{m}\rangle - RI}{k}$ avec $\langle U_{m}\rangle = \frac{3}{\pi} U_{max} cos\psi,$

montre que la vitesse est fixée, à charge et flux inducteur donnés, par la valeur moyenne de la tension
d'induit. Comme le réseau impose $U_{max}$, le seul paramètre réglable du variateur est

l'angle de retard à l'amorçage $\psi$ des thyristors,

qui commande $\langle U_{m}\rangle$ et donc la vitesse. C'est un réglage par la tension d'induit, l'inducteur restant
sous tension fixe (donc à flux constant), comme l'indique l'énoncé.
Cas de la machine asynchrone : non, ce n'est pas le même paramètre. Dans une machine asynchrone alimentée par un stator triphasé de fréquence $f$, le champ statorique tourne à la vitesse de
synchronisme
$\Omega_{s} = \frac{2\pi f}{p} (p$ : nombre de paires de pôles$),$

et le rotor tourne à $\Omega = (1 - g)\Omega_{s}$ avec un glissement $g$ faible en régime nominal (quelques pour
cent) et imposé par la charge. La vitesse est donc essentiellement fixée par $\Omega_{s}$, c'est-à-dire par la
fréquence des tensions statoriques : agir sur la seule amplitude de la tension ne déplacerait la vitesse
que de la faible plage du glissement, tout en dégradant le couple maximal (proportionnel au carré
de la tension). Le paramètre de réglage devient donc

la fréquence $f$ des tensions statoriques, à rapport $U/f$ maintenu constant.

Maintenir $U/f$ constant est indispensable : le flux dans la machine étant proportionnel à $U/f$,
le laisser varier saturerait le circuit magnétique à basse fréquence et affaiblirait le couple à haute
fréquence.
Conséquence matérielle. Le redresseur commandé actuel, qui ne sait délivrer qu'une tension
continue réglable, devient inutilisable seul : il faut le remplacer par un **variateur de fréquence**,
c'est-à-dire un redresseur (à diodes) suivi d'un bus continu à condensateur, puis d'un **onduleur**
**triphasé à modulation de largeur d'impulsion** délivrant un système triphasé de tensions d'amplitude et de fréquence réglables. $\square$

**Commentaire du correcteur.** La question, soulignée dans l'énoncé, valorise la démarche : il
faut donc écrire les deux relations $\Omega_{m} = (\langle U_{m}\rangle - RI)/k$ et $\Omega = (1 - g)2\pi f/p$, sinon la réponse se
réduit à deux mots juxtaposés. Deux erreurs de fond à éviter. (i) Répondre « la tension » pour la
machine asynchrone : c'est faux comme moyen de réglage de vitesse, la vitesse de synchronisme n'en
dépend pas. (ii) Répondre « le glissement » : le glissement est imposé par la charge, ce n'est pas une
grandeur de commande. Enfin, dire que le rapport $U/f$ doit rester constant n'est pas un ornement :
c'est la commande scalaire, seule commande de la machine asynchrone au programme de la filière,
et elle sera réutilisée telle quelle en Q31.
### Q31

**Stratégie.** On relie le couple maximal de la machine asynchrone au flux, donc au rapport $U/f$,
puis on en déduit la stratégie de démarrage.
**Rédaction.** Sur le modèle statique de la machine asynchrone, le couple maximal (couple de
décrochage) ne dépend pas de la fréquence tant que le rapport $U/f$ est maintenu constant : il est
proportionnel au carré du flux, lui-même proportionnel à $U/f$. En revanche le glissement au couple
maximal, $g_{max}$, est d'autant plus grand, ramené à la fréquence statorique, que celle-ci est faible.
La stratégie de commande est donc la **commande scalaire à** $U/f$ **constant** :

— démarrer à faible fréquence statorique, avec une tension réduite dans le même rapport, de sorte
que le flux reste égal à sa valeur nominale; le rotor, initialement à l'arrêt, se trouve alors d'emblée
au voisinage du glissement de couple maximal, et la machine développe son couple maximal dès
le démarrage;

— augmenter ensuite progressivement la fréquence (et la tension avec elle) : la caractéristique couplevitesse se translate vers les vitesses croissantes, la machine restant en permanence près de son
point de couple maximal;

— ajouter à basse fréquence une légère surtension (boost) pour compenser la chute ohmique dans
la résistance statorique, qui n'est plus négligeable devant la tension appliquée lorsque celle-ci est
faible, et qui sinon ferait chuter le flux donc le couple.
Avantage supplémentaire décisif pour un télésiège : à couple maximal, le courant appelé reste proche
du courant nominal, alors qu'un démarrage direct sur le réseau à $50 Hz$ appellerait cinq à sept fois
le courant nominal pour un couple médiocre. $\square$

**Commentaire du correcteur.** Le mot attendu est « $U/f$ constant » : c'est explicitement la
seule commande de machine asynchrone au programme de la filière. Il faut l'accompagner de sa
raison — conserver le flux, donc le couple maximal — sinon la réponse reste une formule apprise.
Deux réponses à écarter : « démarrage étoile-triangle » (procédé de limitation du courant qui divise
le couple de démarrage par trois, donc à l'opposé de ce qui est demandé) et « augmenter la tension »
(qui saturerait le circuit magnétique sans augmenter durablement le couple).

## Partie D — Maintenir la vitesse des nacelles régulière
### Q32

**Stratégie.** L'adaptateur de consigne convertit une consigne exprimée en vitesse de câble en une
tension homogène à celle que délivre le capteur. On écrit donc que l'écart $\epsilon$ s'annule lorsque $v = v_{c}$,
en exprimant la sortie du capteur en fonction de $v$.
**Rédaction.** D'après le schéma-bloc de la figure 7, l'écart vaut

$\epsilon = k_{ad} V_{c} - k_{dt} \Omega_{m}$

(le filtre étant assimilé à un gain unitaire). La chaîne d'action aval donne par ailleurs

$V = \frac{D_{h}}{2} \Omega_{r} = \frac{D_{h}}{2} k_{réd} \Omega_{m} = k_{tp} \Omega_{m} =\Rightarrow \Omega_{m} = \frac{V}{k_{tp}}.$

La condition imposée est : $\epsilon = 0$ lorsque $v = v_{c}$. En reportant,

$0 = k_{ad} V_{c} - k_{dt} \frac{V_{c}}{k_{tp}} =\Rightarrow k_{ad} = \frac{k_{dt}}{k_{tp}} = \frac{k_{dt}}{k_{réd} D_{h}/2} = \frac{2k_{dt}}{k_{réd} D_{h}} .$

**Application numérique.** Le gain de la dynamo doit être exprimé en unités du système international
pour être compatible avec $\Omega_{m}$ en $rad \cdot s^{-1}$ :

$k_{dt} = 0,06 V \cdot min \cdot tr^{-1} = 0,06\times\frac{30}{\pi} = 0,573 V \cdot s \cdot rad^{-1}, k_{ad} = \frac{0,573}{3,829 \times 10^{-2}} = 15,0 V \cdot s \cdot m^{-1}.$

Une consigne de $v_{c} = 5,08 m \cdot s^{-1}$ correspond donc à une tension de consigne de $76 V$, ce qui est
bien la tension délivrée par la dynamo à la vitesse nominale (cf. Q21) : l'écart est nul, comme voulu.
$\square$

**Commentaire du correcteur.** Une conséquence importante de la structure du schéma est
souvent manquée : le capteur est placé **avant** le réducteur (il mesure $\Omega_{m}$), alors que la grandeur
asservie est **après** la transmission (c'est $V$ ). C'est cette dissymétrie qui fait apparaître $k_{tp} = k_{réd}D_{h}/2$
dans $k_{ad}$ : une boucle à retour non unitaire exige un adaptateur, et cet adaptateur porte tout le
rapport de transmission. Second point : la conversion d'unité de $k_{dt}$ est indispensable pour toute
application numérique, sans quoi $k_{ad}$ sort $9,55$ fois trop petit. Enfin, le contrôle final — la tension
de consigne à vitesse nominale vaut bien $76 V$ — ferme la question proprement.
### Q33

**Stratégie.** La fonction de transfert en boucle ouverte est le produit de tous les blocs rencontrés
en parcourant la boucle une fois, de l'écart jusqu'au retour au comparateur; ni l'adaptateur de
consigne (hors boucle) ni les blocs situés en aval du point de prélèvement ( $k_{réd}$ et $D_{h}/2$) n'en font
partie.
**Rédaction.** En parcourant la boucle depuis $\epsilon$ : correcteur $C(p) = 1$, variateur $H_{var}(p)$, moteur
$H_{m}(p)$, prélèvement de $\Omega_{m}$, dynamo $k_{dt}$, filtre $= 1$, retour au comparateur. D'où

$H_{bo}(p) = H_{var}(p)H_{m}(p)k_{dt} = \frac{K_{v} k_{dt}}{k} \frac{1}{\bigl( \bigr)} , T_{m} = \frac{RJ_{éq}}{k^{2}}.$
$1 + \frac{T_{v}}{2}p (1 + T_{m} p)$

C'est un produit de deux premiers ordres, sans pôle à l'origine :

$H_{bo}$ est de classe $0$ (aucun intégrateur) $.$

Conséquence immédiate, qui prépare Q34 : à consigne en échelon, l'écart statique d'un système de
classe $0$ est non nul (il vaut $1/(1+K_{bo})$ en boucle fermée à retour unitaire), et la boucle est sensible
aux perturbations constantes. Une correction est donc indispensable. $\square$

**Commentaire du correcteur.** Deux erreurs de périmètre. (i) Inclure $k_{réd}$ et $D_{h}/2$ dans $H_{bo}$ :
ces blocs sont en aval du point où la boucle se referme, ils appartiennent à la chaîne directe de $V$
mais pas à la boucle. (ii) Inclure $k_{ad}$ : l'adaptateur est en amont du comparateur, il n'est pas dans
la boucle. Troisième point : la classe se définit comme le nombre de pôles à l'origine de $H_{bo}$, et non
le degré du dénominateur; répondre « classe 2 » parce que le dénominateur est du second degré est
une confusion fréquente.
### Q34

**Stratégie.** On raisonne sur la classe de la boucle ouverte, seul critère de précision en régime
permanent, en distinguant les deux exigences : la précision vis-à-vis de la consigne (qui dépend de
la classe totale et de la nature de l'entrée) et l'insensibilité à la perturbation (qui dépend du nombre
d'intégrateurs situés en amont du point d'injection de la perturbation). On applique le théorème de
la valeur finale à chaque correcteur.
**Rédaction.** Notons $\zeta = v_{c} - v$ l'erreur en vitesse. Comme $k_{ad} = k_{dt}/k_{tp}$ (Q32), on a $\epsilon = k_{ad} \zeta$
et
$\zeta(p) = \frac{V_{c}(p)}{1 + H_{bo}(p)}\vert_{Cr=0}, V (p)\vert_{Vc=0} = \frac{k_{tp} H_{r}(p)}{1 + H_{bo}(p)} C_{r}(p), H_{bo} = C H_{var} H_{m} k_{dt}.$

Classe des trois candidats. $H_{bo}$ sans correction est de classe $0$ (Q33), donc

$C_{1} = K_{p} \Rightarrow$ classe $0; C_{2} = K_{p}\frac{1 + T_{i}p}{T_{i} p} \Rightarrow$ classe $1; C_{3} = \frac{K_{p}}{p} \bigl(1 + \frac{T_{d}p}{1 + T_{f}p}\bigr) \Rightarrow$ classe $1.$

Insensibilité à une perturbation constante $C_{r}(p) = c_{0}/p$. Le théorème de la valeur finale donne

$tl_{\rightarrow}im_{\infty}v(t)\vert_{Vc=0} =_{p}li_{\rightarrow}m_{0} p \frac{k_{tp}H_{r}(p)}{1 + H_{bo}(p)} \frac{c_{0}}{p} =_{p}li_{\rightarrow}m_{0} \frac{k_{tp}K_{r} c_{0}}{1 + H_{bo}(p)}.$

Le point d'injection de $C_{r}$ est situé en aval du correcteur : si $H_{bo}$ possède au moins un intégrateur,
$H_{bo}(p) \rightarrow \infty$ quand $p \rightarrow 0$ et la limite est nulle.

$C_{1} : \frac{k_{tp}K_{r}c_{0}}{1 + K_{p}K_{v}k_{dt}/k} /= 0$ (sensible)$; C_{2}$ et $C_{3} : 0$ (insensibles)$. \checkmark$

$H$ c' $e_{b}s_{o}$ tP$)$-,ràné-cudilisrdieoènsunlvaeiscr-laàam-svspiese $1$ d;de $C$ el $a_{1}$ viéctcoehnsosseuige $V$ n,e $C$. $=_{2}$ Pe $a$ ot$/$ u $Cpr_{3 2}$ ucanoveneccvoi $a$ enns $=$ ingen $\gamma$ net:.ePnoéucrheulnoenc $Vo^{c}$ ns $=$ ig $vn^{0}$ e$/$ à $p$ a:c $\zeta c^{\infty}$ élé $=$ ra $l$ t $i$ i $m$ o $n^{p\rightarrow}$ c $o^{0}$ n $vs^{0}$ t$/$ a $($ n $1$ t $+$ e,

$c$
$\zeta_{\infty} =_{p}li_{\rightarrow}m_{0} p \frac{a/p^{2}}{1 + H_{bo}(p)} =_{p}li_{\rightarrow}m_{0} \frac{a}{pH_{bo}(p)}.$

Pnoroonu $C$ rnuucnlo.emAbmnouneuc $C$ lleeronuce'vetenrétcaeapdrpteoecrxltaeigsnseteraq $1$ iu,t' $p$ uu $H$ nn $e^{b}s^{o}$ eb $($ u $p$ ol$)$ u,c $\rightarrow$ elte $HK$ ouvfiennrioteentdnceoorncrliangsuéslee:n $2$ l'',éeccn'aerastpt-dpàeo-rdttrieraeîanduaecguuexnv.ainuttég $\zeta^{\infty}$ rat $=$ eu $a$ rs$/K$—,

$2 3 bo$
Conclusion. Aucun des trois correcteurs proposés ne rend l'écart rigoureusement nul pour une
consigne à accélération constante; il faudrait pour cela un double intégrateur, dont aucun candidat
ne dispose. En revanche, au regard des deux exigences effectivement écrites au cahier des charges
de la figure 2 — « erreur de vitesse nulle à une consigne en échelon » et « sensibilité nulle aux
perturbations constantes » —

$C_{2}$ et $C_{3}$ conviennent, $C_{1}$ est à rejeter,

e $3$ t$,5$ l)'éectarutndeeatcrcaéîlnéaragteiornési $a$ du $=$ el $0$ d$,5$ e $mC_{2}\cdot so_{-}u_{2}C$, $i_{3}$ l rveasutet f $\zeta$ aib $=$ le $0$: $,$ a $5$ v$/$ e $3$ c$,5$ le $=$ ré $0$ g$,$ l $1$ a $4$ ge $m$ re $\cdot$ t $se_{-}n_{1}$ u, esonitQ $2$ 3$,$ 5 $8$ ( $\%K$ d $=$ e $pvH—_{bo}\rightarrow$ et
$\infty n$
il ne subsiste que pendant les dix secondes de la phase d'accélération. La suite de l'énoncé retient
$C_{2}$. $\square$

**Commentaire du correcteur.** La question exige une justification « rigoureuse », donc le théorème de la valeur finale écrit, pas seulement invoqué. Trois pièges. (i) Confondre les deux exigences :
la précision en poursuite dépend de la classe totale de $H_{bo}$, l'insensibilité aux perturbations dépend
du nombre d'intégrateurs situés en amont du point d'injection — ici le correcteur est en amont,
donc un seul intégrateur suffit; si la perturbation était injectée avant le correcteur, la conclusion
changerait. (ii) Croire que $C_{3}$ est de classe $2$ à cause de son terme dérivé : $K_{p}/p$ n'apporte qu'un
intégrateur, et le terme $T_{d}p/(1 + T_{f}p)$ est une avance de phase, qui améliore la marge de phase sans
toucher à la classe. (iii) Ne pas voir que l'exigence « accélération constante » est hors de portée des
trois candidats : le dire est une preuve de rigueur, à condition d'enchaîner sur le classement effectif
des trois correcteurs et sur l'ordre de grandeur de l'écart résiduel, plutôt que de laisser la question
sans conclusion.
### Q35

**Stratégie.** On lit les marges directement sur le diagramme de Bode fourni pour $K_{p} = 1$. Augmenter $K_{p}$ translate la courbe de gain de $20log_{10} K_{p}$ vers le haut sans modifier la phase : la pulsation
de coupure à $0 dB$ se déplace vers les hautes fréquences, où la phase est plus négative, donc la marge
de phase diminue. On cherche donc la pulsation où la phase vaut $-120^{\circ}$, on y lit le gain, et l'on en
déduit le $K_{p}$ qui y amène la coupure.
**Rédaction.** Identification préalable du diagramme fourni. Avec $C_{2}(p) = K_{p}\frac{1 + T_{i}p}{T_{i}p}$ et $T_{i} =$

$T_{v}/2 = 5 s$, le zéro du correcteur compense exactement le pôle du variateur :

$H_{bo}(p) = K_{p} \frac{1 + T_{i}p}{T_{i}p} \cdot \frac{K_{v}}{1 + p} \cdot \frac{1/k}{1 + T_{m}p} \cdot k_{dt} = \frac{K_{p} K_{v} k_{dt}}{kT_{i}} \frac{1}{p(1 + T_{m}p)}.$
$\frac{Tv}{2}$

Le diagramme fourni est bien celui d'une classe $1$ à un pôle supplémentaire : gain à $-20 dB/dec$ puis
$-40 dB/dec$, phase partant de $-90^{\circ}$ et tendant vers $-180^{\circ}$. Deux lectures suffisent à l'identifier.
En $\omega = 0,1 rad \cdot s^{-1}$, où le pôle $T_{m}$ n'agit pas encore, le gain vaut $+24 dB$, soit un rapport $15,8$ et
donc un gain de boucle $K = 15,8 \times 0,1 = 1,58$. Sur la courbe de phase, $\varphi = -135^{\circ}$ au voisinage de
$\omega = 5 rad \cdot s^{-1}$, ce qui place le pôle en $1/T_{m} \simeq 5 rad \cdot s^{-1}$. D'où

$H_{bo}(p) \simeq \frac{1,58}{p(1 + 0,19p)} (K_{p} = 1).$

La constante de temps résiduelle, $T_{m} \simeq 0,19 s$, est cohérente avec la valeur calculée en Q15
( $RJ_{éq}/k^{2} = 0,18 s$) : le modèle de la partie C et le diagramme fourni décrivent bien le même
système.
Marge de gain. La phase tend vers $-180^{\circ}$ par valeurs supérieures sans jamais l'atteindre (deux
pôles seulement, dont un à l'origine) : il n'existe pas de pulsation $\omega_{-180}$, donc

$M_{G} = +\infty$ : l'exigence $M_{G} \geqslant 12 dB$ est vérifiée quel que soit $K_{p} > 0.$

Marge de phase. Elle est donc seule contraignante. On veut $M_{\varphi} = 180^{\circ} + \varphi(\omega_{c0}) \geqslant 60^{\circ}$, c'est-àdire $\varphi(\omega_{c0}) \geqslant -120^{\circ}$. Sur le diagramme de phase, la lecture donne

$\varphi(\omega) = -120^{\circ}$ pour $\omega_{60} \simeq 3,0 rad \cdot s^{-1}.$

Sur le diagramme de gain, à cette même pulsation, on lit pour $K_{p} = 1$ : $G_{dB}(\omega_{60}) \simeq -6,8 dB$. Pour
que $\omega_{60}$ devienne la pulsation de coupure à $0 dB$, il faut relever toute la courbe de gain de $+6,8 dB$,
soit
$20log_{10} K_{p} = 6,8 dB =\Rightarrow K_{p} \simeq 2,2 .$

Sens de la contrainte. La phase étant décroissante, tout $K_{p}$ supérieur à $2,2$ repousserait la
coupure au-delà de $3,0 rad \cdot s^{-1}$ et ferait tomber la marge de phase sous $60^{\circ}$. Les marges de stabilité
imposent donc un plafond : $0 < K_{p} \leqslant 2,2$. Pour $K_{p} = 1$ la coupure est à $1,5 rad \cdot s^{-1}$ et la marge de
phase vaut déjà $74^{\circ}$ ; toutes les valeurs jusqu'à $2,2$ conviennent. On retient $K_{p} = 2,2$, la plus grande
valeur admissible, car elle maximise le gain de boucle donc la rapidité et la précision — c'est cette
valeur qui rend minimal l'écart de traînage évalué en Q34 — tout en saturant exactement l'exigence
d'amortissement. $\square$

$20$
)
B $0$
d(
$B_{d} -20$
$\omega60 = 3,0$
$G -40 K = 2_{,2} (_{relèvement}^{Kp = 1} d_{e} +_{6,8} d_{B)}$
$p$
$-60 -_{1} 0 1 2$
$10 10 10 10$
$-60$

) $-90 \circ$
ge $\varphi = -120$
d( $-120$
$\varphi -150$

$-180 -_{1} 0 1 2$
$10 10 10 10$
$\omega$ (rad $\cdot s^{-1}$)

**Figure 9** – Réglage du gain (document réponse DR5). On repère d'abord sur la phase la pulsation
$\omega_{60} = 3,0 rad \cdot s^{-1}$ où $\varphi = -120^{\circ}$, puis on lit le gain correspondant sur le diagramme supérieur
($-6,8$ dB) : relever la courbe de $+6,8$ dB place la coupure exactement en $\omega_{60}$ et fixe $M_{\varphi} = 60^{\circ}$.

**Commentaire du correcteur.** La démarche graphique doit apparaître sur le document réponse
— trait vertical en $\omega_{60}$, lecture du gain, translation de la courbe : c'est ce que l'énoncé appelle « laisser
les tracés nécessaires ». Trois remarques.
(i) Le sens de la contrainte est le point de fond. La marge de phase d'un système de ce type décroît
quand $K_{p}$ croît : les marges de stabilité fixent donc une borne supérieure à $K_{p}$, et non une borne
inférieure. L'énoncé demande « la valeur minimale »; comme toute valeur inférieure à $2,2$ satisfait
aussi les deux marges (et même mieux), la seule valeur remarquable que la question puisse viser
est la valeur limite $K_{p} = 2,2$, qui sature l'exigence. Le dire explicitement, plutôt que d'annoncer un
nombre sans discuter le sens de l'inégalité, est ce qui distingue une lecture comprise d'une recette.
(ii) La marge de gain est infinie ici, ce qui rend l'exigence $M_{G} \geqslant 12 dB$ automatiquement
satisfaite. Il faut le justifier (la phase n'atteint $-180^{\circ}$ qu'à l'infini) et non l'affirmer.

(iii) Ne pas oublier que $20log_{10} K_{p}$ est un gain en décibels : lire $-6,8$ dB et répondre $K_{p} = 6,8$
confond l'échelle logarithmique et l'échelle linéaire.

## Partie E — Synthèse
### Q36

**Stratégie.** Comparer les deux technologies sur le seul critère demandé — la maintenance — en
remontant à la différence structurelle qui la cause.
**Rédaction.** La machine à courant continu doit acheminer le courant vers un induit tournant :
elle comporte pour cela un **collecteur** et des **balais** frottants. Ce contact glissant s'use, produit des
poussières de charbon conductrices, exige un remplacement périodique des balais et un rectifiage
régulier du collecteur, chaque intervention imposant l'arrêt de l'exploitation.
La machine asynchrone à cage d'écureuil n'a aucun contact électrique glissant : le rotor est une
simple cage massive, alimentée par induction depuis le stator, et il ne comporte ni enroulement
bobiné accessible, ni bague, ni balai. Le seul organe d'usure restant est le roulement.

Avantage principal : la suppression du collecteur et des balais, donc une maintenance quasi nulle.

Bénéfices dérivés, décisifs pour une remontée mécanique : disponibilité accrue (moins d'arrêts programmés en pleine saison), robustesse en ambiance froide et humide, indice de protection élevé
possible (machine fermée), et coût d'achat comme d'exploitation inférieur à puissance égale. $\square$

**Commentaire du correcteur.** La question porte sur la maintenance : répondre « meilleur
rendement » ou « moins cher » est hors sujet, même si c'est vrai. Il faut nommer l'organe — le
collecteur et les balais — et non se contenter de « il y a moins de pièces d'usure ». Préciser « à cage
d'écureuil » est un plus : une machine asynchrone à rotor bobiné possède des bagues et des balais,
et l'argument tomberait.
### Q37

**Stratégie.** Question peu guidée : la démarche doit être explicite et les critères hiérarchisés.
Quatre volets successifs. (a) On sélectionne d'abord la famille de vitesse compatible avec la chaîne
cinématique, puis la puissance minimale respectant le facteur de sécurité $s > 3$ défini en Q14 avec
$P_{mutile} = 119 kW$. (b) Le couplage se déduit de la comparaison entre la tension nominale d'enroulement du catalogue et la tension du réseau disponible. (c) On recalcule $s$ et l'on conclut. (d) On
cherche la modification qui amène le point de fonctionnement nominal du câble sur la vitesse nominale du moteur.

**(a) Choix du moteur asynchrone.**
**Rédaction.** Critère 1 — la vitesse. La puissance mécanique à fournir est fixée par la charge,
non par le moteur : $P_{mutile} = F v = 119 kW$ (Q14). C'est donc la vitesse qui commande le choix de
la famille, puisqu'elle doit rester compatible avec le réducteur. Le catalogue propose trois familles :
— deux pôles, $2980 tr \cdot min^{-1}$ : $2,4$ fois la vitesse actuelle ( $1267 tr \cdot min^{-1}$);

— quatre pôles, $1490 tr \cdot min^{-1}$ : $1,18$ fois la vitesse actuelle;

— six pôles, $960$ à $995 tr \cdot min^{-1}$ : $0,77$ fois la vitesse actuelle.
La famille **quatre pôles** est de loin la plus proche du point de fonctionnement actuel : c'est elle qui
minimise la modification de la chaîne cinématique (voir le volet (d)).
Critère 2 — la puissance. L'exigence id = « 1.1 » impose un facteur de sécurité $s > 3$ sur le
dimensionnement, avec $s = P_{nom}/P_{mutile}$ et $P_{mutile} = 119,4 kW$ (question Q14, valeur inchangée
puisque la charge et la vitesse du câble ne changent pas). Il faut donc

$P_{nom} > 3 \times 119,4 = 358 kW.$

Dans la famille quatre pôles :

Référence $P_{nom}$ (kW) $s$ Verdict
GMM2E 355 M 4b 315 $2,64$ rejeté ( $s < 3$)
GMM2E 355 M 4c 355 $2,97$ rejeté ( $s < 3$, de peu)
**GMM2E 355 L 4d 400** $3,35$ **retenu**
GMM 355 L 4e 450 $3,77$ convient mais surdimensionné
GMM 355 L 4f 500 $4,19$ convient mais surdimensionné

Le premier moteur satisfaisant l'exigence est donc le **GMM2E 355 L 4d** : $400 kW$, $1490 tr \cdot min^{-1}$,
$710 A$, $2563,8 N \cdot m$, $cos\varphi = 0,86$, rendement $95,1 \%$, inertie rotor $7,2 kg \cdot m^{2}$, masse $1639 kg$. Retenir
$450$ ou $500 kW$ serait payer $100$ à $200 kg$ de masse et un surcoût pour une marge déjà acquise.
Vérification en couple. À $1490 tr \cdot min^{-1}$, soit $156,0 rad \cdot s^{-1}$, le couple utile demandé vaut
$119400/156,0 = 765 N \cdot m$, à comparer au couple nominal du moteur retenu, $2564 N \cdot m$ : le rapport
vaut $3,35$, identique au rapport des puissances puisque la vitesse est la même. Les deux critères,
puissance et couple, sont donc cohérents.

Moteur retenu : GMM2E 355 L 4d — $400 kW, 1490 tr \cdot min^{-1}, 4$ pôles

**(b) Couplage.**
**Rédaction.** Le catalogue est $\surd$ c ui de moteurs « $400 V/690 V$ » : chaque enroulement est prévu
$\frac{el}{3}$
pour $400 V$ (on vérifie $690 = 400$ ). Le réseau disponible est le $226 V/391 V$ de la question Q27,
de tension composée $U = 391 V$.
$\sqrt{3}$
— Couplage étoile : chaque enroulement verrait $U/ = 391/1,732 = 226 V$, soit $56 \%$ de sa tension
nominale. Le flux serait divisé par $1,8$ et le couple maximal par $3$ : inutilisable.

— Couplage triangle : chaque enroulement voit la tension composée $U = 391 V$, c'est-à-dire $98 \%$
de sa tension nominale $400 V$.
Couplage triangle $(\Delta) .$
$\sqrt{3}$
Le courant de ligne annoncé, $710 A$, correspond alors à un courant par enroulement de $710/ =$
$410 A$.

**(c) Facteur de sécurité et conclusion.**
**Rédaction.** Avec le moteur retenu,

$s = \frac{P_{nom}}{P_{mutile}} = \frac{400}{119,4} = 3,35 > 3 :$

l'exigence id = « 1.1 » est **respectée**, avec une marge comparable à celle du moteur à courant
continu actuel ( $s = 3,5$, question Q14). L'évolution technologique est donc **pertinente** pour le
télésiège Vologne Express :
— le niveau de sécurité de dimensionnement est conservé ( $3,35$ contre $3,5$) alors que la puissance
installée diminue de $415$ à $400 kW$;

— la maintenance chute (Q36 : ni collecteur ni balais), ce qui est l'argument déterminant pour une
remontée mécanique exploitée en saison, où toute immobilisation coûte cher;

— le rendement nominal annoncé, $95,1 \%$, et le facteur de puissance $0,86$ sont des valeurs élevées;
la variation de vitesse, exigée par le débrayage en gare et le mode à vitesse réduite, reste possible
avec un variateur de fréquence (Q30);
— enfin, l'inertie du rotor tombe de $23$ à $7,2 kg \cdot m^{2}$, ce qui allège d'autant l'inertie équivalente et
facilite les phases d'accélération et de freinage d'urgence.
La réserve à mentionner est l'encombrement et la masse ( $1639 kg$), l'énoncé demandant toutefois de
supposer l'absence de contrainte technique d'implantation.

**(d) Modification de la chaîne de puissance pour un glissement minimal.**
**Rédaction.** Le glissement est minimal lorsque la machine fonctionne à sa vitesse nominale, ici
$1490 tr \cdot min^{-1}$, soit un glissement $g = (1500 - 1490)/1500 = 0,67 \%$ pour une machine à quatre
pôles alimentée à $50 Hz$ (vitesse de synchronisme $1500 tr \cdot min^{-1}$).
Or, avec le réducteur actuel $k_{réd} = 1/60,07$, faire tourner le moteur à $1490 tr \cdot min^{-1}$ donnerait
une vitesse de câble
$v = k_{tp} \omega_{m} = 3,829 \times 10^{-2} \times 156,0 = 5,97 m \cdot s^{-1},$

soit $18 \%$ de trop, incompatible avec l'exigence de vitesse nominale $v_{n} = 5,08 m \cdot s^{-1}$. Ramener
le câble à $5,08 m \cdot s^{-1}$ en laissant le réducteur en place obligerait à alimenter le moteur à $f =$
$50 \times 1267/1490 = 42,5 Hz$ : le moteur fonctionnerait en permanence hors de son point nominal.

Il faut donc **remplacer le réducteur principal** par un réducteur de rapport tel que la vitesse
nominale du moteur donne exactement la vitesse nominale du câble :

$v_{n} = k_{réd}^{\prime} \frac{D_{h}}{2} \omega_{mnom} =\Rightarrow k_{réd}^{\prime} = \frac{2v_{n}}{D_{h} \omega_{mnom}} = \frac{5,08}{2,3 \times 156,0} = 1,42 \times 10^{-2} = \frac{1}{70,7} ,$

au lieu de $1/60,07$. Le nouveau rapport de transmission devient $k_{tp}^{\prime} = k_{réd}^{\prime}D_{h}/2 = 3,256 \times$
$10^{-2} m \cdot rad^{-1}$.

Avec cette modification, la machine tourne à sa vitesse nominale — donc à son glissement nominal
minimal, à rendement et facteur de puissance maximaux — lorsque le télésiège est à sa vitesse
d'exploitation, le variateur de fréquence ne servant plus qu'aux phases transitoires (accélération,
freinage) et au mode à vitesse réduite. $\square$

réseau poulie $D_{h}$
$226/391$ V $vn = 5,08$ m/s
Redresseur Bus continu Onduleur MAS 400 kW Réducteur
triphasé (condensateur) triphasé MLI 1490 tr/min $k_{réd}^{\prime} = 1/70,7$
à diodes couplage $\Delta$

commande scalaire
$U/f$ constant

**Figure 10** – Chaîne de puissance après évolution (Q30, Q31, Q37) : le redresseur commandé à
thyristors est remplacé par un variateur de fréquence, et le réducteur principal est remplacé pour
que la vitesse nominale du moteur asynchrone corresponde à la vitesse nominale du câble. En grisé,
les organes modifiés ou nouveaux.

**Commentaire du correcteur.** C'est la question longue du sujet, explicitement signalée comme
peu guidée : la notation valorise la démarche autant que le résultat. Cinq points de vigilance.
(i) Ne pas dimensionner sur les $415 kW$ du moteur actuel. Le critère est l'exigence $s > 3$ appliquée
à la puissance utile $119 kW$ calculée en Q14; choisir « le moteur de puissance la plus proche de
$415 kW$ » donnerait certes $400 kW$, mais par hasard et sans justification recevable.
(ii) Le critère de vitesse doit être posé avant celui de puissance. Un moteur deux pôles à
$2980 tr \cdot min^{-1}$ de $400 kW$ existe au catalogue et satisfait $s > 3$ : c'est le critère cinématique qui
l'écarte, et il faut donc l'énoncer.
(iii) Le couplage se lit sur la tension d'enroulement, pas sur la tension de ligne du catalogue
prise au hasard. Répondre « étoile » parce que « $690 V$ est plus proche de $400 V$ que $391$ » inverse
le raisonnement : c'est l'enroulement qui doit recevoir sa tension nominale, soit $400 V$, et $391 V$
composée en triangle la lui donne à $2 \%$ près.
(iv) La puissance utile ne change pas avec le moteur. $P_{mutile} = F v$ ne dépend que de la charge
et de la vitesse du câble : la recalculer différemment pour le moteur asynchrone est une erreur de
principe.

(v) Le volet (d) porte sur la chaîne de puissance, pas sur la commande. Répondre « il suffit
d'alimenter à $42,5 Hz$ » annule certes le problème de vitesse mais place le moteur hors de son point
nominal, ce que la question exclut en demandant un glissement minimal « autour de sa vitesse
nominale » : c'est le rapport du réducteur qu'il faut changer.
