# Concours Commun Mines-Ponts 2026 — Chimie — filière MP

« La chimie et le traitement des eaux »

Copie rédigée par une IA — La Belle Copie

Épreuve de 1h30 — session 2026
## Avertissement

**Le rapport du jury de la session 2026 n'est pas paru** (les rapports du Concours Commun
Mines-Ponts sont publiés à l'automne suivant les épreuves). Cette copie ne dispose donc d'aucune
source d'autorité sur les attentes réelles du jury pour cette épreuve : elle ne contient, en conséquence,
**aucune statistique de réussite, aucun barème et aucune citation de rapport**. Les blocs
« Commentaire du correcteur » n'énoncent que les pièges, les erreurs probables et les points de
vigilance que j'identifie à la lecture du sujet et de ma propre résolution. Ils doivent être lus comme
une relecture argumentée, non comme la parole du jury.
## Thème et fil directeur

Le sujet traite de la dépollution des eaux usées et se compose de deux parties totalement indépendantes.
La première, la plus longue (Q1 à Q20), suit le procédé électro-Fenton : les deux réactifs du réactif
de Fenton, $Fe_{(aq)}^{2+}$ et $H_{2}O_{2(aq)}$, sont produits in situ par électrolyse d'une solution aérée, et engendrent
le radical hydroxyle $HO^{\bullet}$, oxydant très puissant qui minéralise les polluants organiques. On y balaie
quatre chapitres : l'électrochimie thermodynamique (potentiels standard, diagramme potentiel-pH),
l'électrochimie cinétique (courbes courant-potentiel, surpotentiels, tension d'électrolyse), la structure
de la matière (électrons de valence, schémas de Lewis) et enfin la cinétique chimique suivie par
spectrophotométrie, puis la cristallographie du platine.
La seconde partie (Q21 à Q26) traite du même problème par voie biologique : des bactéries
hétérotrophes oxydent la matière organique (modélisée par l'éthanol) par le dioxygène en milieu
aérobie, puis par les ions nitrate en milieu anaérobie — ce qui élimine du même coup les nitrates. Elle
mobilise la thermodynamique chimique de deuxième année ( $\Delta_{r}H^{\circ}$, $\Delta_{r}S^{\circ}$, $\Delta_{r}G^{\circ}$, $K^{\circ}$) et l'écriture
de demi-équations et de potentiels de Nernst.
Le fil directeur est donc double : une même dépollution, deux moteurs — un moteur électrochimique forcé (on impose la tension) et un moteur biologique spontané (la thermodynamique fait tout,
la bactérie n'apporte que la cinétique).
## Carte stratégique

**Format et contraintes.** 1h30 pour 26 questions, calculatrice interdite : cela fait de l'ordre de **3**
**minutes par question**, et toutes $\surd$ s applications numériques sont conçues pour tomber juste avec
$\frac{le}{2} 2_{3}$
les approximations de l'annexe 1 ( $\approx 10/7$, $\frac{RT}{\mathcal{F}} lnx \approx 0,06logx$, $ln10 \approx 2,3$, $R \approx 8$, $\mathcal{N}_{A} \approx 6\cdot10$ ).
Toute application numérique qui ne « tombe pas rond » doit faire relire le calcul.

**Ordre de traitement conseillé.**

1. **Le bloc « cours immédiat » d'abord** (Q1, Q2, Q7, Q9, Q14, Q18, Q21, Q23) : ces huit questions se traitent en deux ou trois lignes chacune et ne dépendent d'aucune autre. Elles sécurisent
le socle en moins d'un quart d'heure.
2. **Puis le bloc calculatoire court** (Q10, Q11, Q13, Q16, Q17, Q19, Q20, Q22) : applications
numériques indépendantes, entièrement guidées par les annexes.
3. **Puis les schémas** (Q3, Q4, Q5, Q8, Q12) : ils demandent du soin plus que de l'idée. Les faire
au propre, grands, légendés; un schéma illisible ne rapporte rien.
4. **Enfin les questions de raisonnement** (Q6, Q15, Q24, Q25, Q26), qui sont les seules où l'on
peut réellement se perdre.
**Questions que j'identifie comme discriminantes** (au sens : celles où une copie moyenne
perd des points sans s'en apercevoir) :
— $\rightarrow$ **Q5** e **e** n **t** d **Q** éd **6** u—irel $U$'encha»îneestmleenctœ«uarttérliebcutreorcchhiamqiuqeuevadguuesu $\rightarrow$ jetp.lLaceeprilèegsesuesrtpoletesnigtineelsdduansusrlpeobtoenntsieenl s:
$min$
cathodique négatif, anodique positif.
— **Q9 et Q11** — le diagramme potentiel-pH n'est correctement lu que si l'on relie la lecture (nombre
d'oxydation croissant vers le haut, hydroxydes à droite) au calcul de la frontière; la question Q11
redémontre précisément une frontière du diagramme.
— **Q15** — il faut relier trois choses : loi de vitesse d'ordre 1, intégration, et proportionnalité $A \propto c$.
Beaucoup de copies écrivent le résultat sans jamais justifier que $A$ ne mesure que le bleu de
méthylène (les produits sont incolores).
— **Q24 à Q26** — les demi-équations à $10$ et $12$ électrons, puis leur combinaison à $60$ électrons, sont
un exercice d'endurance; l'erreur de stœchiométrie y coûte deux questions d'affilée.
**Pièges transversaux.** (i) Les potentiels standard sont donnés « en milieu acide sulfurique »
pour le couple du fer ( $0,68$ V, et non $0,77$ V) : c'est cette valeur qu'il faut utiliser. (ii) Le sujet
impose $\frac{RT}{\mathcal{F}} lnx \approx 0,06logx$ : tous les potentiels de Nernst s'écrivent en $log$ décimal, pas en $ln$. (iii)
Les volumes s'additionnent (Q10) : $170 + 10 = 180$ mL, jamais $170$ mL. (iv) Les gaz interviennent
par $P/P^{\circ}$ et les solutés par $c/c^{\circ}$ dans les quotients de réaction : l'omission des états standard est
une faute de rédaction, pas de calcul.
## Partie I — Traitement des eaux par le procédé électro-Fenton

**Question 1**

**Stratégie.** Comparer deux oxydants, c'est comparer les potentiels standard des deux couples auxquels ils appartiennent : le plus oxydant est celui dont le couple a le potentiel standard le plus élevé.
Les deux couples utiles sont $HO^{\bullet}/H_{2}O$ et $Cl_{2}/Cl^{-}$, tous deux fournis en annexe 3.

**Rédaction.** Les demi-équations électroniques des deux couples s'écrivent

$HO_{(aq)}^{\bullet} + H_{(aq)}^{+} + e^{-} = H_{2}O_{(\ell)}, E^{\circ}(HO^{\bullet}/H_{2}O) = 2,80 V,$

$Cl_{2(g)} + 2e^{-} = 2Cl_{(aq)}^{-}, E^{\circ}(Cl_{2}/Cl^{-}) = 1,36 V.$

Comme $E^{\circ}(HO^{\bullet}/H_{2}O) = 2,80 V > E^{\circ}(Cl_{2}/Cl^{-}) = 1,36 V$, le radical hydroxyle est, dans les
conditions standard, un oxydant plus fort que le dichlore.
Cette conclusion résiste au changement de pH dans les conditions de l'expérience : le couple
$Cl_{2}/Cl^{-}$ n'échange pas de proton, donc son potentiel ne dépend pas du pH, tandis que celui du
couple $HO^{\bullet}/H_{2}O$ vaut, à $[HO^{\bullet}] = c^{\circ}$,

$E(HO^{\bullet}/H_{2}O) = 2,80 - 0,06pH = 2,80 - 0,12 = 2,68 V$ à $pH = 2,$

qui reste très supérieur à $1,36$ V.

**Le radical hydroxyle** $HO^{\bullet}$ **est donc le plus oxydant des deux**, ce qui justifie son emploi pour
minéraliser des polluants organiques réputés difficiles à oxyder. $\square$

**Commentaire du correcteur.** Question de démarrage : quelques lignes suffisent, mais il faut
écrire les deux demi-équations et non seulement citer deux nombres — c'est l'écriture de la demiéquation qui montre que l'on sait de quel couple on parle. Le piège serait de comparer $E^{\circ}(HO^{\bullet}/H_{2}O)$
à $E^{\circ}(O_{2}/H_{2}O)$ (données voisines dans l'annexe) ou d'oublier que $HO^{\bullet}$ est l'oxydant de son couple.
Rappelons que la comparaison des $E^{\circ}$ ne préjuge en rien de la vitesse : c'est justement le thème des
questions Q4 à Q6.

**Question 2**

**Stratégie.** Les définitions d'anode et de cathode sont cinétiques, non électriques : l'anode est
l'électrode siège de l'oxydation, la cathode celle de la réduction. Il suffit donc de lire, sur la figure 1,
le sens des transferts électroniques indiqués à chaque électrode.

**Rédaction.** À l'électrode A, la figure porte la mention $-2e^{-}$ sur la transformation de $H_{2}O$ en
$2H^{+} + \frac{1}{2} O_{2}$ : l'eau y perd des électrons, c'est une oxydation,

$H_{2}O_{(\ell)} -\rightarrow \frac{1}{2} O_{2(aq)} + 2H_{(aq)}^{+} + 2e^{-}.$

À l'électrode B, deux transformations consomment des électrons ( $+2e^{-}$ et $+e^{-}$) :

$O_{2(aq)} + 2H_{(aq)}^{+} + 2e^{-} -\rightarrow H_{2}O_{2(aq)}, Fe_{(aq)}^{3+} + e^{-} -\rightarrow Fe_{(aq)}^{2+},$

ce sont des réductions.

**L'électrode A est donc l'anode** (siège de l'oxydation de l'eau en dioxygène), **et l'électrode B**
**la cathode** (siège de la réduction du dioxygène en peroxyde d'hydrogène et de la régénération du
fer(II)). $\square$

Le dioxygène produit en A diffuse vers B (flèche pointillée de la figure 1), où il est réduit en $H_{2}O_{2}$ ;
lidenitfffrueorsd(euIIàiIt)sqofuno'retmnouéqrupavanerrtsiltaélarcécaaatacthltyiootdinqeudeoe.ù Filenesttonréednuitsoelnut $F$ io $en^{2+}F$: $e^{2}$ l $e^{+}$ f $+$ er $Hn^{2}$' $O$ e $s^{2}$ t $+$ do $Hn^{+}$ c p $\rightarrow$ as $F$ c $eo^{3}n^{+}$ so $+$ m $Hm^{2}$ é $O$, $+$ il n $H$'e $Os^{\bullet}$ t

**Électrode A = anode Électrode B = cathode**

**diffusion de** $O2 +2e_{-}$
$\frac{1}{2} O_{2} + 2H^{+} O_{2} + 2H^{+} H_{2}O_{2}$

$- +e^{-}$
$-^{2e} (^{oxydation)} Fe^{3+} Fe^{2+}$

$+H2O2, H^{+}$
$H_{2}O$
$Fe^{3+} + H_{2}O + HO^{\bullet}$

**oxydation** $\Rightarrow$ **anode réductions** $\Rightarrow$ **cathode**

**Figure 1** – Lecture de la figure 1 de l'énoncé : l'électrode A perd des électrons (oxydation de l'eau)
donc c'est l'anode; l'électrode B en gagne (réduction de $O_{2}$ en $H_{2}O_{2}$ et de $Fe^{3+}$ en $Fe^{2+}$) donc c'est
la cathode. La boucle en pointillés matérialise la régénération catalytique du fer.

**Commentaire du correcteur.** Le piège classique est d'identifier l'anode au pôle « $+$ ». Cette
identification est exacte pour un électrolyseur (c'est le cas ici, cf. Q3), mais elle est fausse pour
une pile, où l'anode est le pôle $-$. La justification sûre, valable dans les deux cas, est toujours la
même : anode = oxydation. Attention aussi à ne pas conclure trop vite à partir de la seule position
gauche/droite sur la figure. Deuxième vigilance : à la cathode il y a deux réductions simultanées, et
l'oublier compromet la compréhension du caractère catalytique du fer, qui resservira à Q10.

**Question 3**

**Stratégie.** Il s'agit d'un schéma à compléter : on ajoute un générateur (le procédé est une électrolyse, donc une transformation forcée : il faut un générateur) et un ampèremètre en série avec
lui, puisqu'il doit mesurer l'intensité qu'il délivre. Les polarités se déduisent de Q2 : l'anode d'un
électrolyseur est reliée au pôle $+$, la cathode au pôle $-$. Le sens des électrons dans les fils s'en déduit :
ils circulent dans le sens opposé au courant conventionnel.

**Rédaction.** D'après la figure 2, la plaque de graphite est l'anode et le feutre de carbone la cathode.
On relie donc :
— la **plaque de graphite (anode)** au **pôle** $+$ du générateur;

— le **feutre de carbone (cathode)** au **pôle** $-$ du générateur;

— l' **ampèremètre en série** dans le circuit extérieur (ici entre le pôle $+$ et l'anode; toute autre
position en série convient).
Dans le circuit extérieur, le courant sort du pôle $+$ du générateur et entre dans l'anode : **les élec-**trons, de charge négative, circulent en sens inverse, c'est-à-dire de l'anode vers le pôle $+$ du
générateur d'une part, et du pôle $-$ du générateur vers la cathode d'autre part. Ils sont produits à
l'anode (oxydation) et consommés à la cathode (réduction), ce qui est cohérent. Dans la solution,
il n'y a aucun électron : le courant y est assuré par la migration des ions ( $H^{+}$, $SO_{4}^{2-}$, $Na^{+}$, $NH_{4}^{+}$,
$Fe^{2+}$). $\square$

générateur
$\frac{e^{-}}{i}$
A
$e^{-} + - e^{-}$

**anode cathode**

**e migration des ions dans la solution**
**tih anions (** $SO^{2-}$**) en**
**pa** $4$ **obr**
**rg cations (** $H^{+}$**,** $Fe^{2+}$**) ac**
**ed ed**
$\frac{e e}{q tu}$ **u r**
**alP agitateur meFagnétique**

**Figure 2** – Dispositif électro-Fenton complété : générateur et ampèremètre en série, plaque de
graphite (anode) au pôle $+$, feutre de carbone (cathode) au pôle $-$. Les flèches épaisses donnent le
sens de déplacement des électrons dans les fils ; dans la solution, seuls les ions se déplacent (anions
vers l'anode, cations vers la cathode).

**Commentaire du correcteur.** Trois fautes me paraissent probables ici. (i) Placer l'ampèremètre
en dérivation : un ampèremètre se monte toujours en série, un voltmètre en dérivation. (ii) Faire
circuler les électrons dans la solution : c'est une erreur de fond, la solution ne conduit que par
migration ionique. (iii) Inverser les polarités, ce qui inverserait les rôles des deux électrodes et rendrait
impossible la production de $H_{2}O_{2}$ sur le feutre de carbone — lequel est justement choisi comme
cathode pour sa très grande surface spécifique, qui favorise la réduction du dioxygène dissous. Un
schéma soigné, grand, avec les deux électrodes nommées et les polarités écrites, est ici plus rentable
qu'un long texte.

**Question 4**

**Stratégie.** Tracer une courbe intensité-potentiel, c'est mesurer l'intensité qui traverse une électrode dont on impose et connaît le potentiel. Or on ne sait mesurer qu'une différence de potentiel :
il faut donc une électrode dont le potentiel est fixe et connu, la référence. Et comme faire circuler
un courant dans la référence modifierait son potentiel, on utilise un montage à trois électrodes.

**Rédaction.** Le montage comporte :
— l' **électrode de travail** (ET) : c'est l'électrode étudiée, ici en carbone/graphite, plongée dans la
solution contenant $O_{2}$ dissous et $Fe_{(aq)}^{2+}$ ; c'est elle qui est le siège des réactions dont on veut la
courbe $i = f(E)$;

— l' **électrode de référence** (ER), de potentiel fixe et connu (électrode au calomel saturé, ou
électrode au chlorure d'argent), par rapport à laquelle on repère le potentiel de l'électrode de
travail; elle est parcourue par un courant nul;

— la **contre-électrode** (ou électrode auxiliaire, CE), par exemple un fil de platine ou une plaque
de graphite, qui ferme le circuit et laisse passer le courant.
Un **potentiostat** impose la différence de potentiel entre ET et ER (donc le potentiel $E$ de l'électrode
de travail), la fait varier lentement, et mesure l'intensité $i$ circulant entre ET et CE : on obtient point
par point la courbe $i = f(E)$. La solution est agitée (ou non) et thermostatée; par convention, le
courant est compté **positivement pour une oxydation** (courant anodique) et **négativement**
**pour une réduction** (courant cathodique). $\square$

Potentiostat courbe
$i = f(E)$
$i E$ **imposé** $i$

CE ER ET
**contre-électrode référence travail**
**(Pt) (ECS) (carbone/graphite)**

solution : $O2$ dissous $+ Fe_{(aq)}^{2+}$, $pH = 2$

**Figure 3** – Montage à trois électrodes pour le tracé d'une courbe intensité-potentiel. Le potentiostat
impose le potentiel de l'électrode de travail par rapport à la référence (traversée par un courant nul)
et mesure l'intensité circulant entre l'électrode de travail et la contre-électrode.

**Commentaire du correcteur.** L'énoncé prévient que « la composition exacte de chaque électrode
n'est pas attendue » : il faut donc surtout nommer les trois électrodes et dire à quoi chacune sert.

Le piège est de proposer un montage à deux électrodes : on mesurerait alors une tension globale,
incluant la chute ohmique et la polarisation de la seconde électrode, et l'on ne connaîtrait pas le
potentiel de l'électrode étudiée — l'axe des abscisses de la figure 3 n'aurait plus de sens. Autre point
de vigilance : le rôle de la référence est double, potentiel connu et courant nul ; ne mentionner que
le premier laisse le lecteur croire qu'un montage à deux électrodes suffirait.

**Question 5**

**Stratégie.** Il faut attribuer chaque vague de la figure 3 à un couple. La méthode est systématique :
(1) recenser les espèces présentes en solution — ici $H_{2}O$, $H^{+}$ ( $pH = 2$), $O_{2}$ dissous et $Fe^{2+}$ ; (2) placer
les potentiels d'équilibre correspondants; (3) les décaler des surpotentiels donnés pour les systèmes
lents; (4) vérifier qu'une espèce absente du milieu ne peut donner qu'une demi-vague. Ce dernier
point est décisif : la solution ne contient pas de $Fe^{3+}$, donc le couple du fer n'apparaît que par sa
branche anodique.

**Rédaction.** (a) Recensement et positions. Les couples susceptibles d'intervenir, avec les potentiels
de l'annexe 3 :

$E^{\circ}(O_{2}/H_{2}O_{2}) = 0,69 V, E^{\circ}(Fe^{3+}/Fe^{2+}) = 0,68 V, E^{\circ}(O_{2}/H_{2}O) = 1,23 V, E^{\circ}(H^{+}/H_{2}) = 0,00 V.$

Les systèmes $O_{2}/H_{2}O_{2}$ et $O_{2}/H_{2}O$ sont lents : leurs vagues sont décalées du surpotentiel indiqué,
respectivement $-0,5$ V (réduction, donc décalage vers les potentiels plus bas) et $+0,5$ V (oxydation,
décalage vers les potentiels plus hauts). Le système $Fe^{3+}/Fe^{2+}$ est rapide : sa vague démarre au
potentiel d'équilibre, sans décalage.
(b) Attribution, dans le sens des potentiels croissants.
— **Branche cathodique de gauche, très négative (mur du solvant)** : réduction du solvant,
c'est-à-dire des ions $H^{+}$ (le milieu est acide) :

$2H_{(aq)}^{+} + 2e^{-} -\rightarrow H_{2(g)}.$

Le courant croît alors en valeur absolue sans limite (l'espèce réduite, $H^{+}$, est en très large excès :
pas de palier de diffusion).

— **Palier cathodique** : réduction du dioxygène dissous en peroxyde d'hydrogène,

$O_{2(aq)} + 2H_{(aq)}^{+} + 2e^{-} -\rightarrow H_{2}O_{2(aq)},$

vague décalée d'environ $-0,5$ V par rapport au potentiel d'équilibre du couple. Elle présente un
**palier de diffusion** car $O_{2}$ dissous est en concentration faible : le courant y est limité par
l'apport de $O_{2}$ à l'électrode. C'est **la réaction utile à la cathode** du procédé électro-Fenton.

— **Vague anodique avec palier** : oxydation des ions fer(II), présents en solution,

$Fe_{(aq)}^{2+} -\rightarrow Fe_{(aq)}^{3+} + e^{-},$

système rapide, donc vague raide démarrant au voisinage de $E^{\circ}(Fe^{3+}/Fe^{2+}) = 0,68$ V, avec un
palier de diffusion limité par la concentration en $Fe^{2+}$.

— **Branche anodique de droite (mur du solvant)** : oxydation de l'eau en dioxygène,

$2H_{2}O_{(\ell)} -\rightarrow O_{2(g)} + 4H_{(aq)}^{+} + 4e^{-},$

décalée d'environ $+0,5$ V; le solvant étant en excès, le courant croît sans palier. C'est **la réaction**
**utile à l'anode**.

Entre le palier cathodique et la vague du fer, aucune réaction n'est possible : le courant y est
pratiquement nul (domaine d'électro-inactivité). $\square$

$i$ (mA)
$2H2O \rightarrow O2 + 4H^{+} + 4e^{-}$
**mur anodique (système lent,** $+0,5$ **V)**
$Fe^{2+} \rightarrow Fe^{3+} + e^{-}$ **: sy** $s_{2}t_{+}$ **ème rapide,**
**palier de diffusion de** $Fe$

$\frac{E^{\circ}(Fe^{3+}/Fe^{2+}) = 0,68 V}{0 0,5 1,0 1,5 2,0}$
$E$ (V)

$O2 + 2H^{+} + 2e^{-} \rightarrow H2O2$
**palier de diffusion de** $O2$ **(système lent,** $-0,5$ **V)**

$2H^{+} + 2e^{-} \rightarrow H2$ **: mur cathodique du solvant**

**Figure 4** – Courbe intensité-potentiel de la solution ( $O_{2}$ dissous et $Fe^{2+}$ sur carbone/graphite,
$pH = 2$) et attribution des branches. Le courant est compté positivement pour une oxydation. Les
deux paliers correspondent à des espèces peu concentrées (diffusion limitante), les deux branches
raides extrêmes au solvant, présent en excès.

**Commentaire du correcteur.** C'est, à mon sens, la question la plus riche de la première partie, et
celle où une copie peut perdre le plus de points sans s'en rendre compte. Trois vigilances. (i) **Le sens**
**des décalages** : un système lent en réduction voit sa vague décalée vers les potentiels plus faibles (il
faut « forcer davantage »), et un système lent en oxydation vers les potentiels plus élevés ; retenir que
le surpotentiel élargit toujours le domaine où il ne se passe rien. (ii) **L'absence de** $Fe^{3+}$ interdit une
branche cathodique du couple du fer : dessiner une vague complète (anodique et cathodique) autour
de $0,68$ V serait une faute de raisonnement, pas seulement de dessin. (iii) **La distinction palier /**
**branche sans palier** : un palier signale une espèce minoritaire dont l'apport par diffusion limite le
courant; le solvant, en excès, ne donne jamais de palier. Enfin, on peut légitimement hésiter sur la
nature exacte du mur cathodique (réduction de $H^{+}$ en $H_{2}$, éventuellement précédée de la réduction
de $H_{2}O_{2}$ formé) : le mieux est de proposer $H^{+}/H_{2}$ en le justifiant par le pH acide, et de signaler
l'alternative en une ligne.

**Question 6**

**Stratégie.** La tension minimale à appliquer à un électrolyseur est la différence des potentiels
auxquels les deux réactions voulues démarrent effectivement — c'est-à-dire les potentiels d'équilibre
corrigés des surpotentiels. On lit donc sur la courbe (ou l'on calcule) le potentiel de début de la
vague cathodique $O_{2} \rightarrow H_{2}O_{2}$ et celui de la vague anodique $H_{2}O \rightarrow O_{2}$, puis on en fait la différence.

**R** po **é** t **d** en **a** t **c** i **t** e **i** l **o** s **n** ta**.** nda(rad) $0$ P$,6$ o $9$ teVn,tiseylstdèemlealecantthdodees.uLrpaotreénatciteiloncatvhooudluiqeueest $\eta_{c}O\approx^{2} -+02,5HV^{+}$ : $+ 2e^{-} \rightarrow H^{2}O^{2}$, de

$E_{cathode} \approx E^{\circ}(O_{2}/H_{2}O_{2}) + \eta_{c} \approx 0,69 - 0,5 \approx 0,19 V.$

$1,23$ (Vb),Psyostteènmtieelldenetl'daenosduer.pLotaernétaiecltiaonnovdoiquuluee $\eta$ est $\approx2+H0_{2},O5$ V $\rightarrow$: $O_{2} + 4H^{+} + 4e^{-}$, de potentiel standard

$a$

$E_{anode} \approx E^{\circ}(O_{2}/H_{2}O) + \eta_{a} \approx 1,23 + 0,5 \approx 1,73 V.$

(c) Tension minimale. Pour un électrolyseur, la tension à imposer est $U = E_{anode}-E_{cathode} > 0$,
d'où
$U_{min} \approx 1,73 - 0,19 \approx 1,5 V$
(soit $1,54$ V avant arrondi). $\square$

**Remarque.** Ce résultat ne dépend pas du pH. En effet les deux couples échangent le même nombre
de protons par électron ( $O_{2} + 2H^{+} + 2e^{-} = H_{2}O_{2}$ et $O_{2} + 4H^{+} + 4e^{-} = 2H_{2}O$) : leurs potentiels de
Nernst contiennent tous deux le terme $-0,06pH$, qui disparaît dans la différence. À $pH = 2$ on
trouverait $E_{cathode} \approx 0,07$ V et $E_{anode} \approx 1,61$ V, et toujours $U_{min} \approx 1,5$ V. Par ailleurs, sans les deux
surpotentiels, la tension minimale ne serait que de $1,23-0,69 = 0,54$ V : la lenteur des deux systèmes
coûte à elle seule 1V, c'est-à-dire les deux tiers de l'énergie électrique dépensée.

$E^{\circ}(O2/H2O2) E^{\circ}(O2/H2O)$
$0,69 1,23$
$\eta c \approx -0,5 \eta a \approx +0,5$

$0_{,0} 0_{,5} 1_{,0} 1_{,5} 2_{,0} E$ (V)
$Umin = E$ **anode** $- E$ **cathode** $\approx 1,5$ **V**

**cathode anode**
$0,19$ **V** $1,73$ **V**

**Figure 5** – Détermination graphique de la tension minimale d'électrolyse : les surpotentiels écartent
les potentiels de fonctionnement de part et d'autre des potentiels d'équilibre, et c'est cet écart total
qu'il faut vaincre.

**Commentaire du correcteur.** Le piège est le signe des surpotentiels, et il est sévère : une copie
qui écrit $0,69+0,5$ et $1,23-0,5$ trouve $U_{min} \approx 0,5$ V, valeur inférieure à la tension thermodynamique
$0,54$ V — une incohérence physique qu'il faut savoir détecter soi-même (le surpotentiel ne peut que
coûter de l'énergie). Deuxième vigilance : $U_{min}$ est une borne inférieure ; en pratique il faut ajouter la
chute ohmique $Ri$ dans l'électrolyte, non négligeable ici avec $i = 60$ mA — c'est d'ailleurs pourquoi
on ajoute $Na_{2}SO_{4}$ au milieu, comme électrolyte support, pour abaisser $R$. Signaler cette troisième
contribution en une phrase montre que l'on a compris la différence entre tension thermodynamique,
surpotentiels et chute ohmique.

**Question 7**

**Stratégie.** Le nombre d'électrons de valence se lit dans la classification périodique : pour un
élément des blocs $s$ et $p$, il est égal au numéro de colonne pour les colonnes 1 et 2, et au numéro de
colonne diminué de 10 pour les colonnes 13 à 18. L'annexe 2 donne les positions.

**Rédaction. Azote** $N$ : $2^{e}$ ligne, 1 $5^{e}$ colonne; sa configuration électronique de valence est $2s^{2} 2p^{3}$,
soit
$5$ électrons de valence pour N $.$

**Oxygène** $O$ : $2^{e}$ ligne, 1 $6^{e}$ colonne; configuration de valence $2s^{2} 2p^{4}$, soit

$6$ électrons de valence pour O $.$

**Soufre** $S$ : situé « juste en dessous » de l'oxygène, il appartient donc à la même colonne (1 $6^{e}$) et à
la $3^{e}$ ligne; configuration de valence $3s^{2} 3p^{4}$, soit

$6$ électrons de valence pour S $.$

Les éléments d'une même colonne ont le même nombre d'électrons de valence : c'est ce qui fonde
l'analogie chimique entre $O$ et $S$. $\square$

**Commentaire du correcteur.** Question de cours, à traiter vite mais sans approximation : donner
la configuration de valence (et non seulement le nombre) coûte une ligne et sécurise la question
suivante, où le décompte des doublets dépend directement de ces nombres. Le piège serait de compter
tous les électrons ( $7$ pour N, $8$ pour O, $16$ pour S) : ce sont les électrons de valence, donc ceux de la
couche externe $n = 2$ pour N et O, $n = 3$ pour S, qui sont demandés. À noter : le soufre étant de la
$3^{e}$ période, il pourra être hypervalent, ce qui servira au schéma de Lewis du sulfate.

**Question 8**

**Stratégie.** On applique la méthode standard : compter le nombre total d'électrons de valence de
l'édifice (en tenant compte de la charge), en déduire le nombre de doublets à répartir, puis les placer
en liants et non liants de façon à satisfaire la règle de l'octet (et du duet pour $H$), enfin calculer les
charges formelles. Le soufre, élément de la $3^{e}$ période, peut être hypervalent : il existe pour le sulfate
deux représentations, toutes deux recevables.

**Rédaction.** (a) Ion sulfate $SO_{4}^{2-}$. Nombre d'électrons de valence : $6(S)+4\times6(O)+2($ charge$) = 32$,
soit $16$ doublets à répartir. Une représentation respectant l'octet sur tous les atomes est celle où $S$
est entouré de quatre liaisons simples : le soufre porte alors la charge formelle $+2$ et chaque oxygène
la charge formelle $-1$ ( $4 \times (-1) + 2 = -2$, cohérent). La représentation usuelle, qui minimise les
charges formelles en exploitant l'hypervalence du soufre, comporte deux liaisons doubles $S=O$ et
deux liaisons simples $S-O^{-}$ : le soufre est alors entouré de $12$ électrons et porte une charge formelle
nulle. Les deux schémas sont acceptables ; ils sont deux formules mésomères d'une même réalité, où
les quatre liaisons $S-O$ sont en fait équivalentes.
(b) Ion ammonium $NH_{4}^{+}$. Nombre d'électrons de valence : $5(N)+4\times1(H)-1($ charge$) = 8$, soit
$4$ doublets, tous liants : l'azote forme quatre liaisons simples $N-H$ et ne porte aucun doublet non
liant. Sa charge formelle vaut $5 - (0 + 4) = +1$ : c'est elle qui porte la charge de l'ion.
(c) Peroxyde d'hydrogène $H_{2}O_{2}$. Nombre d'électrons de valence : $2 \times 6(O) + 2 \times 1(H) = 14$,
soit $7$ doublets. La molécule comporte trois liaisons simples ( $H-O$, $O-O$, $O-H$) et quatre doublets
non liants, deux sur chaque oxygène; toutes les charges formelles sont nulles. La liaison $O-O$, dite
peroxyde, est fragile : c'est sa rupture (homolytique) qui, en présence de $Fe^{2+}$, engendre le radical
$HO^{\bullet}$. $\square$

**Ion sulfate** $SO_{4}^{2-}$ **Ion ammonium** $NH_{4}^{+}$ **Peroxyde d'hydrogène** $H2O2$
$2- +$

$O H$
$H$

$O^{-} S O H N^{+} H O O$

$- H$
$O H$
**aucun doublet liaison peroxyde** $O-O$
**non liant sur N fragile**

**Figure 6** – Schémas de Lewis demandés. Pour le sulfate est représentée la forme hypervalente
(charges formelles minimisées); la forme à quatre liaisons simples, avec $S^{2+}$ et quatre $O^{-}$, respecte
l'octet et est également recevable. Les points figurent les doublets non liants.

**Commentaire du correcteur.** Les erreurs que j'attends ici sont mécaniques : (i) oublier de
retrancher un électron pour $NH_{4}^{+}$ (et lui inventer un doublet non liant, ce qui violerait l'octet de
l'azote); (ii) oublier d'ajouter deux électrons pour $SO_{4}^{2-}$ ; (iii) écrire $H_{2}O_{2}$ avec une double liaison
$O=O$ et deux $H$ sur le même oxygène — structure qui ne respecte ni le décompte des doublets ni la
chimie du peroxyde. Le décompte préalable des électrons de valence, en une ligne par édifice, protège
de ces trois fautes; c'est pourquoi la Q7 précède la Q8. Enfin, la charge globale doit apparaître sur
l'édifice (crochets), et les charges formelles sur les atomes : ce sont deux notations distinctes.

**Question 9**

**Stratégie.** La lecture d'un diagramme potentiel-pH obéit à deux règles : (i) à pH fixé, le nombre
d'oxydation croît quand le potentiel croît (les domaines les plus hauts contiennent les formes les
plus oxydées); (ii) à nombre d'oxydation fixé, les formes solubles (ions) occupent les pH acides et
les hydroxydes précipitent aux pH basiques. On calcule d'abord les nombres d'oxydation, puis on
ordonne.

**Rédaction.** (a) Nombres d'oxydation du fer. On utilise $n.o.(O) = -II$ et $n.o.(H) = +I$ dans les
hydroxydes, et la neutralité (ou la charge) de l'édifice :
— $Fe_{(s)}$ : corps simple, $n.o.(Fe) = 0$;

— $Fe_{(aq)}^{2+}$ : ion monoatomique, $n.o.(Fe) = +II$;

— $Fe(OH)_{2(s)}$ : chaque $HO^{-}$ compte pour $-I$, donc $n.o.(Fe) + 2 \times (-I) = 0$, soit $n.o.(Fe) = +II$;

— $Fe_{(aq)}^{3+}$ : $n.o.(Fe) = +III$;

— $Fe(OH)_{3(s)}$ : $n.o.(Fe) + 3 \times (-I) = 0$, soit $n.o.(Fe) = +III$.
(b) Attribution. On dispose de trois « étages » de potentiel : $+III$ en haut, $+II$ au milieu, $0$ en
bas; et dans chaque étage, l'ion à gauche (pH acide), l'hydroxyde à droite (pH basique).
**A** $($ en haut à gauche$) : Fe\left(_{aq)}^{3+} (n.o. = +III)$

**B** $($ en haut à droite$) : Fe OH)_{3(s)} (n.o. = +III)$
**C** $($ au milieu à gauche$) : Fe\left(_{aq)}^{2+} (n.o. = +II)$

**D** $($ au milieu à droite$) : Fe OH)_{2(s)} (n.o. = +II)$
**E** $($ en bas$) : Fe_{(s)} (n.o. = 0)$

Quatre vérifications confirment cette attribution. Premièrement, la frontière horizontale entre A et
C, indépendante du pH, se situe vers $0,77$ V : c'est bien une frontière entre deux espèces solubles
échangeant un électron sans proton, le couple $Fe^{3+}/Fe^{2+}$. On notera que l'annexe 3 donne $0,68$ V
pour ce couple en milieu acide sulfurique — milieu où le fer(III) est partiellement complexé par les
ions sulfate, ce qui abaisse son pouvoir oxydant; le diagramme de la figure 4, tracé en milieu non
complexant, place donc logiquement la frontière un peu plus haut. C'est la valeur $0,68$ V de l'annexe
qu'il faut employer dans tous les calculs du sujet, la solution y étant acidifiée à l'acide sulfurique.
Deuxièmement, la frontière horizontale basse, vers $-0,45$ V, sépare deux espèces qui n'échangent
pas non plus de proton : c'est le couple $Fe^{2+}/Fe_{(s)}$, de potentiel standard voisin de $-0,44$ V. Troispioètmenetmieelnitn, dlieffsérfreonnt,tièertecselAle $\vert$ BdeetAC $\vert$ B $\vert$ D(vseornst $pH$ ver $\approx$ tic $1$ a$,$ l $7$ es) a:pcpearsaoînttàduens fprHontbiièernespdlues pfaréibcilpeitqauteiocne,llàe

ddfreeonCfte $\vert$ irDè(rIeI(sIv)oe,rbbslieq $p$ au $H$ uecs $\approx$ ousop $7$ n)t,mccooeilnnlefsosrsqmouléu'mibmleepn,otpsàerél $p$ cei $K$ pn $i^{s}$ ot $($ em $Fe$ bd $($ rè $O$ es $H$ dlee$)^{3}$ mp$)$ ri $=$ oliteo $3$ un $8$ sa $\gg$ céicdh $p$ ea $K$.nQ $g^{s}($ éu $F$ sa $e$ pt $($ ra $O$ irè $H$ mé$)$ le $e^{2}$ cm$)$ tr $=$ eonnt $1$,, $5$ cleh:sal'qphueyendtrpeorsxoytdodenes

par électron valant $-0,06$ V par unité de pH :
B $\vert$ C $: Fe(OH)_{3(s)} + 3H_{+}^{+} +_{-}e^{-} = Fe^{2+} + 3H_{2}O$ pente $- 3 \times 0,06 = -0,18 V/pH$
B $\vert$ D $: Fe(OH)_{3(s)} + H ++ e =_{-}Fe(OH)_{2(s)} + H_{2}O$ pente $- 0,06 V/pH$
D $\vert$ E $: Fe(OH)_{2(s)} + 2H + 2e = Fe_{(s)} + 2H_{2}O$ pente $- 0,06 V/pH$

e $\square$ t c'est bien ce que montre la figure : la frontière B $\vert$ C est trois fois plus pentue que les deux autres.

**Remarque.** Les frontières faisant intervenir une espèce dissoute dépendent de la convention de
t $[H$ ra $O$ c $é_{-}$.$]_{3}$ Ici $=$ la $10$ f $r_{-}o_{3}n_{8}$ t$/$ i $1$ èr $0e_{-1}$ A $\vert=$ B $1$ e $0$ s $t_{-3}à_{7} p$ d $H$ on $\approx$ ne $1p,7O$, $H$ ce $=$ qu $3$ i $7$ c$/$ o $3$ rr $\approx$ esp $1$ o $2$ n$,3$ d, àso $[$ i $F$ t $ep^{3+}H]_{t}\approx_{ra} =1,70$.$,1$ La $m$ m $ol$ ê $\cdot$ m $Le^{-1}$ co:nevnenetffioent

$c$ rlaenfdro $=$ cnot $0$ mi$,$ è $1$ rpet $m$ eC $o$ d $\vert l$ Ee $\cdot$, $L$ la $p_{-}u_{1}$ fir,soqcnueteiqèr $E$ ue'il $=$ Cf $\vert$ aD$-$ u $0$ d:$,$ r $4[$ a $H4$ g $O+a^{-}$ r $\frac{0,06}{2}$ d$]^{2}$ er $=l$ e $o$ n $1g0($ t $0^{-}$ ê$,^{1}1t^{5}$ e$)/1$ à $=0l^{-}-a^{1}0$ q $=,$ u $4$ e $71$ sVt $0i^{-}$. $o^{1}$ n $L^{4}$ e,susdoiiviatagn $p$ rta $O$ em, $H$ moù $=$ e lea $7$ stceotdno $p$ cn $H$ ecn $=$ ttrraa $7$ tci;éoneptoedusetr

**tra**
mille fois plus faible.

$E$ (V)

**1,5** A
$Fe_{(aq)}^{3+}$
$+III$ B
**1,0** $Fe(OH)_{3 (s)}$
$+III$
**0,5 tn**
**ass**
C **ior**
$Fe_{(aq)}^{2+} .$ **c**
**0,0** $+II o.n$

**-0,5** D $Fe(OH) +II$
$2 (s)$
E $Fe_{(s)} n.o. = 0$
$\frac{pH \approx 1,7}{0 2 4 6 8 10 12 14}$
**-1,0**
$pH$

**Figure 7** – Diagramme potentiel-pH du fer (figure 4 de l'énoncé) avec l'attribution des cinq domaines. Le nombre d'oxydation croît vers le haut; à nombre d'oxydation fixé, l'ion soluble occupe
les pH acides et l'hydroxyde les pH basiques. Les frontières sont tracées pour une concentration de
tracé $c_{tra} = 0,1 mol \cdot L^{-1}$ (voir la vérification ci-dessous).

**Commentaire du correcteur.** La faute que je redoute le plus est l'inversion haut/bas : le fer
métallique $Fe_{(s)}$, forme la plus réduite, occupe nécessairement le domaine de plus bas potentiel, et
non le domaine central. Deuxième vigilance : l'énoncé demande de justifier en calculant les nombres
d'oxydation — une simple liste d'attributions, même exacte, laisse la moitié du travail de côté;
il faut écrire le calcul pour les hydroxydes, où le résultat n'est pas immédiat. Troisième point : le
diagramme est un diagramme d'existence pour les solides (le solide existe ou non) et de prédominance
pour les ions; parler de « prédominance de $Fe(OH)_{3}$ » est un abus de langage qu'il vaut mieux éviter.
Enfin, l'analyse des pentes n'est pas exigée par l'énoncé, mais elle constitue le meilleur autocontrôle
possible : si l'attribution était inversée, les pentes deviendraient incohérentes avec les demi-équations.
Attention en revanche à ne pas transposer directement une frontière du diagramme au calcul de la
Q11 : ici les frontières sont tracées pour $c_{tra} = 0,1 mol \cdot L^{-1}$, et non pour la concentration de l'énoncé,
mille fois plus faible.

**Question 10**

**Stratégie.** La concentration initiale demandée est celle du fer(II) dans le bécher, c'est-à-dire après
mélange : la quantité de matière apportée est conservée, mais le volume est celui du mélange. On
applique donc $n = C \times V$ pour la solution de sel de Mohr, puis $C_{0} = n/V_{tot}$.

**Rédaction.** La quantité d'ions $Fe_{(aq)}^{2+}$ introduite provient uniquement des $V_{1} = 10$ mL de solution
de sel de Mohr à $C_{1} = 4,5 \cdot 10^{-3} mol \cdot L^{-1}$ :

$n(Fe^{2+}) = C_{1} V_{1} = 4,5 \cdot 10^{-3} \times 10,0 \cdot 10^{-3} = 4,5 \cdot 10^{-5} mol.$

Le volume total du mélange est $V_{tot} = 170 + 10 = 180$ mL $= 0,180$ L, en négligeant la variation de
volume due à la dissolution du sulfate de sodium et à l'ajout de quelques gouttes d'acide sulfurique.
D'où
$C_{0} = \frac{n(Fe^{2+})}{V_{tot}} = \frac{4,5 \cdot 10^{-5}}{0,180} = 2,5 \cdot 10^{-4} mol \cdot L^{-1}.$

$C_{0} = 2,5 \cdot 10^{-4} mol \cdot L^{-1}$

$\square$

**Remarque.** Cette concentration est à comparer à celle du bleu de méthylène dans le bécher :
$0,050 \cdot 10^{-3} \times 0,170/0,180 \approx 4,7 \cdot 10^{-5} mol \cdot L^{-1}$. Il y a donc environ cinq fois plus de fer que de
colorant, alors que le fer n'est qu'un catalyseur : le procédé n'est pas limité par le fer, ce qui justifie
a posteriori l'hypothèse d'une cinétique d'ordre 1 par rapport au seul bleu de méthylène (Q15).

**Commentaire du correcteur.** Le piège est le volume : répondre $4,5 \cdot 10^{-3}$ (concentration de la
solution mère, non diluée) ou diviser par $0,170$ L. Il faut aussi lire le sel de Mohr correctement :
l'énoncé donne la concentration en ions $Fe^{2+}$, il n'y a donc pas de facteur stœchiométrique à appliquer malgré la formule $(NH_{4})_{2}Fe(SO_{4})_{2} \cdot 6H_{2}O$ (qui contient bien un seul fer par motif, mais
deux ammonium et deux sulfate). Enfin, écrire une concentration sans unité, ou avec trois chiffres
significatifs quand les données en portent deux, est une négligence facile à éviter.

**Question 11**

**Stratégie.** Le début de précipitation d'un hydroxyde est l'instant où le quotient de réaction atteint
le produit de solubilité : le solide apparaît dès que $[Fe^{3+}][HO^{-}]^{3} = K_{s}$, la totalité du fer(III) étant
encore en solution. On en tire $[HO^{-}]$, puis le pH via $K_{e}$.

**Rédaction.** L'équilibre de dissolution s'écrit

$Fe(OH)_{3(s)} = Fe_{(aq)}^{3+} + 3HO_{(aq)}^{-}, K_{s} = \frac{[Fe^{3+}]}{c^{\circ}} \bigl(\frac{[HO^{-}]}{c^{\circ}}\bigr)^{3} , pK_{s} = 38.$

Au tout début de la précipitation, le fer(III) est encore intégralement en solution, donc $[Fe^{3+}] =$
$C_{0}^{\prime} = 1,0\cdot10^{-4} mol \cdot L^{-1}$, et la condition d'apparition du solide donne (en omettant $c^{\circ} = 1 mol \cdot L^{-1}$)

$[HO^{-}]^{3} = \frac{K_{s}}{C^{\prime}} = \frac{10^{-38}}{10^{-4}} = 10^{-34},$ soit $[HO^{-}] = 10^{-34/3}.$

$0$
En passant au logarithme : $pOH = \frac{34}{3} \approx 11,3$, d'où

$pH = pK_{e} - pOH = 14 - 11,3 \approx 2,7.$

$pH_{début de précipitation} \approx 2,7$

Cohérence avec l'expérience. Le pH est ajusté à $2$ par l'acide sulfurique, donc $pH = 2 < 2,7$ : **le**
**fer(III) ne précipite pas**, il reste sous forme $Fe_{(aq)}^{3+}$ soluble. C'est bien ce qu'il faut : le fer(III)
formé par la réaction de Fenton doit pouvoir diffuser jusqu'à la cathode pour y être réduit en $Fe^{2+}$
et refermer le cycle catalytique. S'il précipitait en $Fe(OH)_{3(s)}$, le catalyseur serait retiré du milieu et
le procédé s'arrêterait. Le choix d'un pH voisin de $2$ à $3$ est donc une condition de fonctionnement
du procédé électro-Fenton, et non un détail opératoire. $\square$

**R** tu **e** é **m** e v **a** e **r** r **q** s **u** $p$ **e** $H$**.** $\approx$ Ce $1,$ r $7$ és:ucletadtiaegsrtacmohméereensttatrvaeccélapofruorn $c$ tière $=$ v $0$ er$,1$ tic $m$ a $o$ le $l \cdot$ A $L\vert_{-}B_{1}$ d(ucf.dQia9g)r,amsomiteudnee claonficgeunrtera4t,iosin-
tra
$10^{3}$ fois plus grande qu'ici. Or, d'après $[HO^{-}]^{3} = K_{s}/[Fe^{3+}]$, diviser la concentration en fer(III) par
$10^{3}$ multiplie $[HO^{-}]$ par $10$, donc décale la frontière d'exactement **une** unité de pH : $1,7 + 1 = 2,7$.
Les deux lectures concordent, ce qui valide le calcul — et illustre au passage la règle générale : plus
la solution est diluée, plus il faut monter en pH pour faire précipiter l'hydroxyde.

**Commentaire du correcteur.** Trois vigilances. (i) L'exposant $3$ : oublier de prendre la racine
cubique conduit à $pOH = 34$, valeur absurde qu'il faut savoir rejeter d'elle-même (le pOH d'une
solution aqueuse reste dans $[0;14]$ en pratique). (ii) La division $34/3 = 11,33$ doit se faire sans
calculatrice : $3\times11 = 33$, reste $1$, donc $11,3$. (iii) La question demande explicitement de **conclure** sur
la cohérence : une copie qui s'arrête au nombre perd la moitié de la question, car l'intérêt du calcul
est la justification du protocole. Ajouter la comparaison avec $Fe(OH)_{2}$ ( $pK_{s} = 15$, précipitation vers
$pH \approx 8,5$ pour la même concentration) montre que l'on a compris pourquoi seule la précipitation du
fer(III) menace l'expérience.

**Question 12**

**Stratégie.** On règle un spectrophotomètre à la longueur d'onde du **maximum** d'absorption de
l'espèce suivie : c'est là que la sensibilité $dA/dc$ est la plus grande, et là que l'absorbance est la moins
sensible à une petite erreur de réglage puisque la dérivée $dA/d\lambda$ y est nulle. On lit ce maximum sur
le spectre de l'annexe 6.

**Rédaction.** Le spectre d'absorption du bleu de méthylène (annexe 6) présente deux maxima :
un maximum secondaire vers $\lambda \approx 610$ nm ( $A \approx 1,6$) et un maximum principal vers $\lambda \approx 665$ nm
( $A \approx 1,7$). On règle donc le spectrophotomètre sur

$\lambda \approx 665 nm$

Trois raisons le justifient :
— c'est le maximum d'absorption, donc le coefficient $\epsilon(\lambda)$ y est maximal : pour une même variation
de concentration, la variation d'absorbance mesurée est la plus grande possible, d'où la meilleure
sensibilité;

— au voisinage d'un extremum, $dA/d\lambda = 0$ : une petite imprécision sur le réglage du monochromateur ne modifie presque pas l'absorbance mesurée;

— le bleu de méthylène est la seule espèce colorée du milieu (les produits de dégradation sont
incolores, et $Fe^{2+}$, $Fe^{3+}$ sont à ces concentrations pratiquement incolores dans le visible rouge) :
l'absorbance mesurée à $665$ nm ne renseigne donc que sur $[BM]$.
Ce résultat est cohérent avec la couleur observée : absorbant dans l'orange-rouge ( $\approx 665$ nm), la
solution transmet la couleur complémentaire, le bleu. $\square$

$2$
$\lambda max \approx 665$ **nm**
$1.6$ **réglage du spectrophotomètre**

**ec**
**na** $1.2$
**br**
**os**
**bA** $0.8$

$0.4$

$0500 550 600 650 700 750$

$\lambda$ **(nm)**

**Figure 8** – Spectre d'absorption du bleu de méthylène (allure de l'annexe 6). Le maximum principal,
vers $665$ nm dans l'orange-rouge, fixe la longueur d'onde de travail; la couleur bleue perçue en est la
couleur complémentaire.

**Commentaire du correcteur.** L'erreur la plus fréquente sur ce type de question est de choisir
la longueur d'onde correspondant à la couleur de la solution (« elle est bleue, donc $470$ nm ») : c'est
exactement l'inverse, une solution transmet ce qu'elle n'absorbe pas. Deuxième piège, spécifique à
ce spectre : il comporte deux maxima proches, et choisir le secondaire ( $610$ nm) n'est pas absurde
mais réduit la sensibilité et place le point de mesure sur une partie plus pentue du spectre. Troisième
point : la justification « la dérivée est nulle au maximum » est celle qui distingue une bonne copie;
elle vaut d'être écrite en une ligne. On peut enfin remarquer que $A_{0} = 1,873$ est une absorbance
élevée, à la limite du domaine de linéarité usuel des spectrophotomètres ( $A \lesssim 2$) : c'est une limite
expérimentale qu'il est judicieux de signaler.

**Question 13**

**Stratégie.** Le temps de demi-réaction $t_{1/2}$ est la date à laquelle la moitié du réactif limitant a
disparu. Comme l'absorbance est proportionnelle à $[BM]$ et que les produits sont incolores (cf. Q14–
Q15), cela revient à chercher la date à laquelle $A = A_{0}/2$. On l'obtient par interpolation entre les
deux points du tableau qui encadrent cette valeur.

**Rédaction.** L'absorbance initiale vaut $A_{0} = 1,873$, donc on cherche $t$ tel que

$A(t) = \frac{A_{0}}{2} = \frac{1,873}{2} \approx 0,94.$

Le tableau donne $A(240 s) = 0,993$ et $A(300 s) = 0,863$ : la valeur $0,94$ est encadrée par ces deux
mesures. Une interpolation linéaire entre ces deux points donne
$t_{1/2} \approx 240 + 60 \times \frac{0,993 - 0,937}{0,993 - 0,863} = 240 + 60 \times \frac{0,056}{0,130} \approx 240 + 26 \approx 2,7 \cdot 10^{2} s.$

$t_{1/2} \approx 2,7 \cdot 10^{2} s \approx 4,4 min$

$\square$

**Remarque.** On vérifiera en Q16 que, pour un ordre 1, $t_{1/2} = ln2/k$, soit avec $k = 2,23 \cdot 10^{-3} s^{-1}$ :
$t_{1/2} \approx 0,69/2,23 \cdot 10^{-3} \approx 3,1 \cdot 10^{2}$ s. L'écart d'environ $15 \%$ avec la valeur lue dans le tableau n'est
pas une faute de calcul : il traduit le fait que la régression de la figure 5 ne passe pas exactement
ajusté $0,563$
par le premier point (son ordonnée à l'origine, $0,563$, correspond à $A_{0} = e \approx 1,76$ et non à
$1,873$). Le premier point expérimental est donc légèrement au-dessus du modèle, ce qui est courant
en début de manipulation (mise en régime du dispositif, saturation en $O_{2}$ non encore établie).

**Commentaire du correcteur.** L'énoncé impose la méthode : « à partir du tableau », donc
sans utiliser $k$, qui n'est déterminé qu'à la Q16 — utiliser $ln2/k$ ici serait un anachronisme de
raisonnement. Deux vigilances : (i) ne pas confondre temps de demi-réaction et durée totale de
l'expérience; (ii) répondre avec un nombre de chiffres significatifs raisonnable — l'interpolation ne
justifie pas mieux que deux chiffres. Une lecture graphique franche (« entre $240$ et $300$ s, plus près
de $270$ s ») est parfaitement recevable si elle est assumée comme une estimation.

**Question 14**

**Stratégie.** Question de cours : énoncer la loi, expliciter chaque terme avec son unité, et préciser
le domaine de validité — c'est ce dernier point qui distingue une réponse complète.

**Rédaction.** Pour une solution diluée contenant une espèce colorée de concentration $c$, traversée
par un faisceau de lumière monochromatique de longueur d'onde $\lambda$ sur une épaisseur $\ell$, l'absorbance
$A$ vaut
$A(\lambda) = \epsilon(\lambda)\ell c,$

avec
— $A$ pa:r **a** $A$ **b** $=$ **sor** $lo$ **b** $g$ **a** $\bigl($ **n** $I$ **c**$/$ **e** $I$ ( $\bigr)$ oouùd $I$ enseistté lo'ipnttieqnusei)téàlluamloinneguuseeuirndc'iodnendtee $\lambda$ e,tg $I$ raln'idnetuenrs **s** i **a** té **n** t **s** ra **d** n **im** sm **e** i **n** se **si**; **on**, définie
$0 0$
— $\epsilon(\lambda)$ : **coefficient d'absorption molaire** de l'espèce à la longueur d'onde $\lambda$, en $L \cdot mol^{-1} \cdot cm^{-1}$ ;
il dépend de l'espèce, du solvant, de la température et de $\lambda$;

— $\ell$ : **épaisseur de solution traversée** (largeur de la cuve), en $cm$;
— $c$ : **concentration** de l'espèce absorbante, en $mol \cdot L^{-1}$.

Si plusieurs espèces absorbent à la même longueur d'onde, les absorbances s'ajoutent : $A = \ell\sum_{i} \epsilon_{i}(\lambda)c_{i}$
(additivité des absorbances). La loi n'est valable que pour des solutions suffisamment diluées (typiquement $A \lesssim 2$), en lumière monochromatique et en l'absence de réaction chimique ou photochimique
modifiant l'espèce pendant la mesure. $\square$

**Commentaire du correcteur.** Trois pièges d'unités et de vocabulaire. (i) L'unité de $\epsilon$ n'est pas
arbitraire : elle est imposée par le choix de $\ell$ en cm et de $c$ en $mol \cdot L^{-1}$, il faut donc être cohérent. (ii)
L'absorbance n'a pas d'unité — écrire « $A$ en $mol \cdot L^{-1}$ » révèle une confusion avec la concentration.
(iii) Le mot « monochromatique » n'est pas décoratif : $\epsilon$ dépend de $\lambda$, la loi n'a de sens qu'à $\lambda$ fixée,
ce qui relie cette question à la Q12. Mentionner l'additivité est un plus, car c'est elle qui justifie, à
la question suivante, que l'on puisse suivre le seul bleu de méthylène.

**Question 15**

**Stratégie.** Trois maillons à enchaîner : (1) écrire la loi de vitesse d'ordre 1 et l'intégrer; (2)
relier concentration et absorbance par Beer-Lambert; (3) éliminer les concentrations au profit des
absorbances. Le point à ne pas laisser implicite est que $A$ ne mesure que le bleu de méthylène.

**R** aqdu **é** me **d** de **a** te **c** u **t** $[B$ **i** n **o** e $M$ **n** l**.**$]$ o.iEd(n1e)rvéIiantcetétsgeseruardtif'oeonrrmddréeedl1aeelvnooilbudlemeuveidtceeosnsmset.éatLnhatylreèétnaepcateirtofnadiet $B$ ec $M$ moe $n^{(a}$ n $s^{q}$ t $t^{)}$ aa $+$ ngti $H$ eté $Ok$,$,^{\bullet (a}l^{q}a^{)}$ v $\rightarrow$ itepsrsoednueitdséipnecnoldoarnest

$v = -\frac{d[BM]}{dt} = k [BM].$

C'est une équation différentielle linéaire du premier ordre à coefficients constants; en séparant les
variables ( $[BM] > 0$ à tout instant, la division est licite),

$\frac{d[BM]}{[BM]} = -k dt =\Rightarrow ln\bigl(\frac{[BM](t)}{[BM]_{0}}\bigr) = -k t =\Rightarrow [BM](t) = [BM]_{0} e^{-kt}.$

(2) Passage aux absorbances. Le bleu de méthylène est la seule espèce colorée du milieu à $\lambda =$
$665$ nm : les produits de dégradation sont incolores. Par la loi de Beer-Lambert (Q14), appliquée à
la même cuve (même $\ell$) et à la même longueur d'onde (même $\epsilon$),

$A(t) = \epsilon\ell[BM](t)$ et $A_{0} = \epsilon\ell[BM]_{0},$

d'où, en formant le quotient (licite car $A_{0} /= 0$), $\frac{A(t)}{A_{0}} = \frac{[BM](t)}{[BM]_{0}}$.

(3) Conclusion. En reportant dans la loi intégrée :

$A(t) = A_{0} e^{-kt}$ soit $lnA(t) = lnA_{0} - k t$

$\square$

**Remarque.** Le rapport $A/A_{0}$ est indépendant de $\epsilon$ et de $\ell$ : on n'a donc besoin ni de connaître
le coefficient d'absorption molaire du bleu de méthylène, ni d'étalonner le spectrophotomètre en
concentration. C'est tout l'intérêt d'un suivi cinétique par spectrophotométrie relative.

**Commentaire du correcteur.** Question charnière, et à mon sens discriminante. Les points qui
font la différence : (i) écrire $v = -d[BM]/dt$ avec le signe et le nombre stœchiométrique corrects;
(ii) justifier le passage de $c$ à $A$ par le fait que les produits sont incolores — sans cette phrase, la
proportionnalité $A \propto [BM]$ n'est qu'affirmée; (iii) ne pas confondre $ln$ et $log$, car la figure 5 est
tracée en $lnA$ et la pente en dépend d'un facteur $2,3$. Enfin, la mention « la vitesse ne dépend que
de $[BM]$ » de l'énoncé est une hypothèse forte : elle signifie que $[HO^{\bullet}]$ est stationnaire (production
continue par électrolyse), ce qui donne un ordre apparent 1; le signaler en une ligne montre que l'on
ne prend pas la loi de vitesse pour argent comptant.

**Question 16**

**Stratégie.** La relation établie en Q15 prédit que $lnA$ est une fonction affine du temps, de pente
$-k$. Vérifier l'ordre 1 revient donc à constater l'alignement des points expérimentaux; la constante
de vitesse se lit alors directement sur la pente de la modélisation fournie.

**Rédaction.** (a) Validation de l'ordre 1. D'après la question 15, si la réaction est d'ordre 1 en bleu
de méthylène, alors $lnA(t) = lnA_{0} -k t$ : le graphe de $lnA$ en fonction de $t$ doit être une **droite de**
**pente négative**. La figure 5 montre des points expérimentaux effectivement alignés sur une droite,
modélisée par
$y = -2,23 \cdot 10^{-3} x + 0,563.$

**L'allure de la courbe justifie donc bien l'hypothèse d'un ordre 1** (au sens : elle est compatible
avec elle, et le modèle rend compte des mesures sur toute la durée de l'expérience).
(b) Constante de vitesse. Par identification terme à terme entre $lnA = lnA_{0} - k t$ et $y =$
$-2,23 \cdot 10^{-3}x + 0,563$, la pente vaut $-k$, d'où

$k = 2,23 \cdot 10^{-3} s^{-1} \approx 2,2 \cdot 10^{-3} s^{-1}$

L'unité est bien celle d'une constante de vitesse d'ordre 1 : $[k] = s^{-1}$, puisque $k t$ doit être sans
dimension. $\square$

$0.8$
$0.6$
$0.4$
$0.2$
$A 0$
$nl -0.2 ln(A0/2)$ atteint vers $t_{1/2} \approx 270$ s

$-0.4$
$-0.6$ points expérimentaux $lnA$
$-0.8 y = -2,23 \cdot 10^{-3} t + 0,563$
$-10 100 200 300 400 500 600 700$

$t$ (s)

**Figure 9** – Linéarisation $lnA = f(t)$ : l'alignement des points valide l'ordre 1, la pente fournit
$k = 2,23 \cdot 10^{-3} s^{-1}$. Le temps de demi-réaction de la Q13 est repéré en pointillés.

**Commentaire du correcteur.** Deux exigences que je considérerais comme non négociables. (i)
**Répondre à la question posée** : elle commence par « l'allure justifie-t-elle... », il faut donc une
phrase qui dise pourquoi une droite atteste l'ordre 1 (c'est la forme intégrée de la loi de vitesse qui
le prévoit), et non seulement lire une pente. (ii) **Le signe** : $k$ est une constante de vitesse, donc
positive ; c'est la pente qui vaut $-k$. Répondre $k = -2,23 \cdot 10^{-3}$ est une faute de sens physique.
Point de vigilance supplémentaire : rigoureusement, un alignement ne démontre pas l'ordre 1, il est
seulement compatible avec lui; la formulation prudente (« les mesures sont compatibles avec un
ordre 1 ») est plus juste et ne coûte rien. Enfin, l'ordonnée à l'origine ajustée ( $0,563$) diffère un peu
de $lnA_{0} = ln1,873 \approx 0,63$ : le signaler est un bon réflexe expérimental.

**Question 17**

**Stratégie.** « Éliminer $99 \%$ » signifie qu'il ne reste que $1 \%$ du bleu de méthylène, donc $A/A_{0} =$
$10^{-2}$. On inverse la relation de la Q15, en utilisant $ln10 \approx 2,3$ comme l'autorise l'annexe 1.

**Rédaction.** Notons $t_{99}$ la durée cherchée. La condition « il reste $1 \%$ du colorant » s'écrit

$\frac{[BM](t_{99})}{[BM]_{0}} = \frac{A(t_{99})}{A_{0}} = 10^{-2}.$

D'après la Q15, $A(t)/A_{0} = e^{-kt}$, donc

$e^{-k t99} = 10^{-2} =\Rightarrow k t_{99} = ln(10^{2}) = 2ln10 =\Rightarrow t_{99} = \frac{2ln10}{k}.$

Application numérique, avec $ln10 \approx 2,3$ et $k = 2,23 \cdot 10^{-3} s^{-1}$ :

$t_{99} = \frac{2 \times 2,3}{2,23 \cdot 10^{-3}} = \frac{4,6}{2,23 \cdot 10^{-3}} \approx 2,1 \cdot 10^{3} s.$

$t_{99} \approx 2,1 \cdot 10^{3} s \approx 34 min$

$\square$

**Remarque.** La durée est bien supérieure aux $10$ minutes de l'expérience : au bout de $600$ s, il reste
$A/A_{0} = 0,495/1,873 \approx 0,26$, soit encore $26 \%$ du colorant — seulement $74 \%$ ont été dégradés.
On retrouve aussi $t_{99} = \frac{2ln10}{ln2} t_{1/2} \approx 6,6t_{1/2}$ : éliminer $99 \%$ demande entre six et sept temps de

demi-réaction, résultat utile à connaître. Ce chiffre a un sens pratique : dimensionner un réacteur
de dépollution, c'est accepter de faire tourner l'électrolyse plus d'une demi-heure par lot.

**Commentaire du correcteur.** Le piège est la lecture de l'énoncé : « éliminer $99 \%$ » porte sur ce
qui a disparu, donc $A/A_{0} = 0,01$ et non $0,99$. Une copie qui écrit $t = ln(0,99)/(-k) \approx 4,5$ s aurait dû
s'alarmer de trouver une durée inférieure au temps de demi-réaction. Deuxième vigilance : le calcul
doit se mener sans calculatrice, en utilisant $ln(10^{-2}) = -2ln10 \approx -4,6$; c'est l'un des rares endroits
où l'approximation fournie en annexe 1 est réellement indispensable. Enfin, convertir en minutes
et commenter par rapport à la durée réelle de l'expérience (10 minutes) est le genre de retour au
concret qui valorise une copie.

**Question 18**

**Stratégie.** Question de cours de cristallographie. La maille cubique à faces centrées se décrit en
plaçant les atomes aux huit sommets et aux centres des six faces du cube; la population se calcule
par partage des atomes entre mailles voisines, la coordinence en comptant les plus proches voisins
d'un atome donné (le calcul est le plus simple pour un atome de centre de face).

**Rédaction.** (a) Description. Dans la structure cubique à faces centrées (CFC), les atomes de
platine occupent les $8$ sommets du cube et les centres des $6$ faces.
(b) Population (nombre d'atomes par maille). Un atome situé à un sommet est partagé entre
$8$ mailles, il compte pour $1/8$; un atome situé au centre d'une face est partagé entre $2$ mailles, il
compte pour $1/2$. D'où
$N = 8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 1 + 3 = 4.$

$N = 4$ atomes par maille

(c) Coordinence. Considérons l'atome situé au centre de la face av $\surd$ a t du cube. Ses plus proches
$\frac{n}{2}$
voisins sont les $4$ atomes des sommets de cette face, à la distance $a /2$. Le même raisonnement
dans les deux autres plans $\surd$ d face contenant cet atome donne $4$ voisins supplémentaires de chaque
$\frac{e}{2}$
côté, à la même distance $a /2$. Au total

coordinence $= 12$

(un atome de centre de face possède $4$ voisins dans son plan, $4$ dans la maille située devant, $4$ dans
la maille située derrière). Tout autre atome joue le même rôle par translation : la coordinence est
bien $12$ pour tous. $\square$

$4R$
$\surd2=$
$a$

centre de face

$a a$
contact des sphères le long
maille conventionnelle CFC : $4$ atomes par maille, coordinence $12$ de la diagonale d'une face

**Figure 10** – À gauche : maille conventionnelle cubique à faces centrées (sommets en noir, centres
de faces en gris; arêtes cachées en pointillés). À $\surd$ roite : coupe selon une face, montrant le contact
$\frac{d}{2}$
des atomes le long de la diagonale, qui donne $a = 4R$ (Q19).

**Commentaire du correcteur.** La maille CFC est, d'après le programme de MPSI, la seule
maille dont la connaissance soit exigible : elle doit être sue parfaitement, et le dessin doit être soigné
(perspective, atomes de sommets et de faces distingués, arêtes cachées en pointillés). Deux erreurs
classiques : compter $14$ atomes (en oubliant le partage) et annoncer une coordinence de $6$ (qui est celle
d'une structure cubique simple) ou de $8$ (cubique centrée). Vigilance de rédaction : la coordinence
se justifie, on ne la récite pas; le raisonnement sur l'atome de centre de face, en trois lignes, est le
plus court.

**Question 19**

**Stratégie.** Dans le modèle des sphères dures, les atomes sont tangents selon la direction de plus
forte compacité. Pour la structure CFC, cette direction est la diagonale d'une face (et non l'arête,
ni la diagonale du cube) : il y a alors quatre rayons atomiques le long de cette diagonale.

**Rédaction.** Le long de la diagonale d'une face, on rencontre successivement : un rayon de l'atome
du sommet, le diamètre de l'atom $\surd$ e u centre de face, puis un rayon de l'autre sommet, soit $4R$ au
$\frac{d}{2}$
total. Cette diagonale mesurant $a$ , la condition de tangence s'écrit

$\sqrt{2}4 \surd$
$a 2 = 4R =\Rightarrow a = \surd_{\frac{R}{2}} = 2 R.$

$\sqrt{2}$
Application numérique avec $R(Pt) \approx 140$ pm et $\approx 1,4$ :

$a = 2 \times 1,4 \times 140 = 392 pm.$

$a \approx 3,9 \cdot 10^{2} pm = 3,9 \cdot 10^{-10} m$

$\square$

**Remarque.** On peut vérifier la cohérence du modèle. Selon l'arête, la distance entre centres vaut
$a = 392$ pm, supérieure à $2R = 280$ pm : les atomes n'y sont pa $\surd$ s ngents. Selon la grande diagonale
$\frac{ta}{3}$
du cube, la distance entre les deux sommets opposés vaut $a \approx 679$ pm, également supérieure
à $4R = 560$ pm : pas de contact non plus. Seule la diagonale d'une face réalise le contact, ce qui
confirme le choix initial; et comme les atomes sont bien disjoints dans les deux autres directions, le
modèle est géométriquement cohérent.

**Commentaire du correcteur.** Le seul vrai piège est le choix de la direction d $\surd$ e angence : écrire
$\frac{t}{3}$
$a = 2R$ (contact selon l'arête, valable pour une structure cubique simple) ou $a = 4R$ (contact
selon la grande diagonale, valable pour la cubique centrée) donne un paramètre faux, et fausse
mécaniquement la Q20. La vérification propos $\surd$ é en remarque coûte deux lignes et sécurise les deux
$\frac{e}{2}$
questions. Vigilance de calcul : l'annexe donne $\approx 10/7$, ce qui permet $a = 4\times140\times7/10 = 392$ pm
de tête — c'est manifestement la voie prévue par l'énoncé pour une épreuve sans calculatrice.

**Question 20**

**Stratégie.** La masse volumique du cristal parfait se calcule sur une maille : masse des atomes
contenus dans la maille, divisée par le volume de la maille. On utilise la population $N = 4$ de la Q18
et le paramètre $a$ de la Q19.

**Rédaction.** La maille contient $N = 4$ atomes de platine, de masse $4M(Pt)/\mathcal{N}_{A}$, dans un volume
$a^{3}$. D'où
$\rho = \frac{N M(Pt)}{\mathcal{N}_{A} a^{3}} = \frac{4 \times 200}{23 -8 3 6 \cdot 10 \times (3,92 \cdot 10 )} g \cdot cm^{-3},$

en exprimant $a = 3,92 \cdot 10^{-10} m = 3,92 \cdot 10^{-8} cm$. Calculons le volume de la maille :

$a^{3} = (3,92)^{3} \cdot 10^{-24} \approx 60 \cdot 10^{-24} = 6,0 \cdot 10^{-23} cm^{3}$

(en effet $3,92^{2} \approx 15,4$ puis $15,4 \times 3,92 \approx 60$). Alors

$\mathcal{N}_{A} a^{3} \approx 6 \cdot 10^{23} \times 6,0 \cdot 10^{-23} = 36 cm^{3} \cdot mol^{-1}, \rho \approx \frac{800 g \cdot mol^{-1}}{36 cm^{3} \cdot mol^{-1}} \approx 22 g \cdot cm^{-3}.$

$\rho \approx 22 g \cdot cm^{-3} = 2,2 \cdot 10^{4} kg \cdot m^{-3}$

$\square$

**Remarque.** La valeur tabulée pour le platine est $21,4 g \cdot cm^{-3}$ : l'accord à quelques pour cent près
valide à la fois le modèle du cristal parfait de sphères dures et les arrondis de l'énoncé. Le léger excès
du modèle était prévisible : supposer les atomes rigoureusement tangents surestime légèrement la
compacité réelle. On peut aussi retenir l'ordre de grandeur : le platine est environ deux fois et demie
plus dense que le fer ( $7,9$) et deux fois plus dense que le plomb ( $11,3$).

**Commentaire du correcteur.** Deux fautes techniques dominent ici. (i) **L'homogénéité des**
**unités** : mélanger des picomètres et des grammes par centimètre cube donne un résultat faux de
plusieurs ordres de grandeur; le plus sûr est de convertir $a$ en centimètres dès le départ, comme
ci-dessus. (ii) **Oublier le facteur** $N = 4$, ce qui divise le résultat par quatre. Point de vigilance :
sans calculatrice, il faut mener le cube « à la main »; poser $3,92 \approx 3,9$ et $3,9^{3} \approx 59$ est parfaitement
acceptable et donne la même réponse à $2 \%$ près. Enfin, une masse volumique d'un métal doit être de
l'ordre de $10$ à $20 g \cdot cm^{-3}$ : trouver $2,2$ ou $220$ doit déclencher une relecture immédiate. Comparer
à la valeur réelle, quand on la connaît, est toujours valorisé — mais ne jamais l'inventer.
## Partie II — Traitement des eaux par des procédés biologiques

**Traitement des eaux en milieu aérobie**

**Question 21**

**Stratégie.** Il s'agit d'équilibrer une combustion en solution. La méthode la plus sûre, et celle qui
prépare la Q25, est de passer par les demi-équations rédox; mais l'équilibrage direct par bilan (C,
puis H, puis O) suffit ici, l'énoncé imposant le nombre stœchiométrique $1$ pour l'éthanol.

**Rédaction.** L'éthanol $C_{2}H_{6}O_{(aq)}$ est oxydé par le dioxygène en dioxyde de carbone gazeux et eau
liquide. On équilibre successivement :
— **carbone** : $2$ atomes à gauche, donc $2 CO_{2}$ à droite;

— **hydrogène** : $6$ atomes à gauche, donc $3 H_{2}O$ à droite;

— **oxygène** : à droite, $2 \times 2 + 3 = 7$ atomes; à gauche, $1$ (éthanol) $+2x$ (dioxygène), d'où $x = 3$.

$C_{2}H_{6}O_{(aq)} + 3 O_{2(aq)} -\rightarrow 2 CO_{2(g)} + 3 H_{2}O_{(\ell)}$

Vérification par les nombres d'oxydation : dans l'éthanol, le carbone est au degré moyen $-II$ (car
$2n.o.(C) + 6 \times (+I) + (-II) = 0$) et passe à $+IV$ dans $CO_{2}$, soit $2 \times 6 = 12$ électrons cédés; le
dioxygène passe de $0$ à $-II$, soit $4$ électrons captés par molécule $O_{2}$, donc $3 \times 4 = 12$ électrons
captés. Le bilan électronique est équilibré. $\square$

**Commentaire du correcteur.** Question facile, à ne pas rater : l'unique piège est l'état physique
demandé, eau liquide et dioxyde de carbone gazeux — ce sont ces états qui fixent les données thermodynamiques à utiliser en Q22, et une copie qui écrit $CO_{2(aq)}$ n'aurait pas de donnée pour poursuivre.
Second point de vigilance : le dioxygène est ici dissous ( $O_{2(aq)}$), conformément au contexte (bactéries en milieu aqueux) et à l'annexe 5. La vérification par le bilan électronique coûte deux lignes et
détecte immédiatement une erreur de coefficient.

**Question 22**

**Stratégie.** On applique la loi de Hess aux grandeurs standard de réaction : $\Delta_{r}H^{\circ}$ à partir des
e $\Delta$ nt $G$ h $a_{\circ}$ lp $=$ ies $\Delta$ st $H$ a $n_{\circ}$ d$-$ ar $T$ d $\Delta$ de $Sf_{\circ}$ o,rmenafitinon $K$, $\circ\Delta=_{r}S^{\circ}ex$ à $p\bigl($ p$-$ art $\Delta$ ir $Gd_{\circ}$ e$/$ s $R$ e $T$ nt $\bigr)$ r,opquiees lm'oonlaeixrepsrimsteanednarpduiasbsasonlcueesd,epduiixs

$r r r r$
comme le demande l'énoncé.

**Rédaction.** (a) Enthalpie standard de réaction. Par la loi de Hess, avec les nombres stœchiométriques algébriques de la réaction de la Q21 :

$\Delta_{r}H^{\circ} = 2\Delta_{f}H^{\circ}(CO_{2(g)}) + 3\Delta_{f}H^{\circ}(H_{2}O_{(\ell)}) - \Delta_{f}H^{\circ}(C_{2}H_{6}O_{(aq)}) - 3\Delta_{f}H^{\circ}(O_{2(aq)})$

$= 2 \times (-400) + 3 \times (-300) - (-300) - 3 \times (-10)$
$= -800 - 900 + 300 + 30 = -1370 kJ \cdot mol^{-1}.$

La réaction est fortement **exothermique**, ce qui est attendu pour une combustion.
(b) Entropie standard de réaction.

$\Delta_{r}S^{\circ} = 2S_{m}^{\circ}(CO_{2(g)}) + 3S_{m}^{\circ}(H_{2}O_{(\ell)}) - S_{m}^{\circ}(C_{2}H_{6}O_{(aq)}) - 3S_{m}^{\circ}(O_{2(aq)})$

$= 2 \times 200 + 3 \times 50 - 150 - 3 \times 100$
$= 400 + 150 - 150 - 300 = +100 J \cdot K^{-1} \cdot mol^{-1}.$

Elle est **positive**, ce qui s'interprète : la réaction crée deux moles de gaz à partir d'espèces toutes
dissoutes, et le désordre augmente donc nettement.
(c) Enthalpie libre standard. À $T = 298$ K, en convertissant $\Delta_{r}S^{\circ}$ en $kJ \cdot K^{-1} \cdot mol^{-1}$ :

$\Delta_{r}G^{\circ} = \Delta_{r}H^{\circ} - T \Delta_{r}S^{\circ} = -1370 - 298 \times 0,100 = -1370 - 29,8 \approx -1,40 \cdot 10^{3} kJ \cdot mol^{-1}.$

$\circ 3 -1$
$\frac{\Delta_{r}G \approx -1,40 \cdot 10 kJ \cdot mol}{-1}$

Le terme entropique ($-29,8 kJ \cdot mol$ ) est ici négligeable devant le terme enthalpique : la réaction
est pilotée par l'enthalpie.
(d) Constante d'équilibre. La relation entre enthalpie libre standard et constante d'équilibre s'écrit
$\Delta_{r}G^{\circ} = -RT lnK_{1}^{\circ}$, soit

$\circ \circ 2$
$lnK_{1} = -\frac{\Delta_{r}G}{RT} = \frac{1,40 \cdot 10^{6}}{8 \times 298} = \frac{1,40 \cdot 10^{6}}{2384} \approx 5,9 \cdot 10 .$

En passant en logarithme décimal avec $ln10 \approx 2,3$ :

$\circ \circ$
$log K_{1} = \frac{lnK_{1}}{ln10} \approx \frac{587}{2,3} \approx 255.$

$K_{1}^{\circ} \approx 10^{255}$

Compte ten $u_{2}$ des arrondis de l'énoncé, seul l'ordre de grandeur de l'exposant a un sens : on retiendra
$K_{1}^{\circ} \sim 10^{2,5\cdot10}$ .

(e) Conclusion. La constante d'équilibre est colossale : à l'équilibre, il ne resterait plus aucune
trace mesurable d'éthanol tant qu'il reste du dioxygène. La réaction est donc **thermodynamique-**ment totale (quantitative dans le sens direct). Cela signifie que rien, du point de vue thermodynamique, ne s'oppose à l'oxydation des polluants organiques par le dioxygène dissous. Le seul
**obstacle est cinétique** : à température ambiante, l'oxydation directe de l'éthanol par $O_{2}$ est extrêmement lente. Le rôle des bactéries hétérotrophes est précisément d'apporter, via leurs enzymes,
un chemin réactionnel de plus faible énergie d'activation — elles jouent le rôle de catalyseurs et ne
modifient pas $K_{1}^{\circ}$. $\square$

**Remarque.** Un ordre de grandeur mérite d'être signalé : $\Delta_{r}G^{\circ} \approx -1400 kJ \cdot mol^{-1}$ pour $12$ électrons échangés, soit environ $-117 kJ$ par mole d'électrons; c'est cette énergie que la bactérie récupère
pour son métabolisme. La comparaison avec la voie nitrate sera faite en Q26.

$G$

$C2H6O_{(aq)} + 3O_{2 (aq)}$
$\Delta rG^{\circ} \approx -1,4 \cdot 10^{3}$
$kJ \cdot mol^{-1}$
identique
sans bactérie : $Ea$ élevée (très lent) sur les deux
chemins
avec bactérie : $Ea$ abaissée (rapide)

$2CO_{2 (g)} + 3H2O_{(\ell)}$

coordonnée de réaction

**Figure 11** – Ce que dit — et ce que ne dit pas — la valeur de $K_{1}^{\circ}$. L'écart $\Delta_{r}G^{\circ}$ entre réactifs et
produits, seul responsable de $K_{1}^{\circ} \approx 10^{255}$, est le même sur les deux chemins : la bactérie ne modifie ni
$\Delta_{r}G^{\circ}$ ni $K_{1}^{\circ}$. Elle n'agit que sur la barrière d'activation, c'est-à-dire sur la vitesse. C'est exactement
la conclusion attendue à cette question, et elle se retrouvera à la Q26.

**Commentaire du correcteur.** Quatre vigilances, toutes techniques. (i) **L'homogénéité** : $\Delta_{r}H^{\circ}$
est en $kJ \cdot mol^{-1}$ et $\Delta_{r}S^{\circ}$ en $J \cdot K^{-1} \cdot mol^{-1}$ ; oublier le facteur $10^{3}$ dans $\Delta_{r}G^{\circ}$ donne $-31000 kJ \cdot mol^{-1}$
ou $-1400 J$, deux absurdités. (ii) **Les entropies molaires standard sont absolues** : contrairement
aux enthalpies de formation, elles ne valent pas zéro pour les corps simples — ici $S_{m}^{\circ}(O_{2}) = 100$ et il
faut bien le retrancher. (iii) **Le signe** de $\Delta_{r}G^{\circ}$ dans $lnK^{\circ} = -\Delta_{r}G^{\circ}/RT$ : une constante d'équilibre
est positive et, ici, très grande; trouver $10^{-255}$ signale une erreur de signe. (iv) **La conclusion de-**mandée porte sur l'opposition thermodynamique/cinétique : c'est elle qui donne son sens biologique
à la question, et une copie qui s'arrête au nombre laisse le meilleur de côté.

**Traitement des eaux en milieu anaérobie (dépourvu d'oxygène)**

**Question 23**

**Stratégie.** Application directe des règles de calcul des nombres d'oxydation : l'oxygène est au
degré $-II$ dans les oxoanions usuels, et la somme des nombres d'oxydation est égale à la charge de
l'ion.

**Rédaction.** Dans l'ion nitrate $NO_{3}^{-}$, l'oxygène est au nombre d'oxydation $-II$ (il n'y a ici ni liaison
$O-O$ ni liaison $O-F$, les deux exceptions usuelles). En notant $x$ le nombre d'oxydation de l'azote,
la somme des nombres d'oxydation est égale à la charge de l'ion :

$x + 3 \times (-II) = -I =\Rightarrow x = -I + VI = +V.$

$n.o.(N) = +V$ dans $NO_{3}^{-}$

C'est le nombre d'oxydation maximal de l'azote, qui possède $5$ électrons de valence (Q7) : l'ion
nitrate est donc, comme attendu, un oxydant. $\square$

**Commentaire du correcteur.** Question de cours immédiate; le seul risque est l'erreur de signe
sur la charge de l'ion ($-I$ et non $+I$), qui donnerait $+VII$, valeur impossible pour l'azote puisqu'elle
dépasserait son nombre d'électrons de valence. Ce dernier argument est un bon garde-fou : le nombre
d'oxydation d'un élément ne peut pas dépasser son nombre d'électrons de valence. La notation en
chiffres romains est la convention attendue.

**Question 24**

**Stratégie.** On équilibre la demi-équation en milieu acide dans l'ordre canonique : élément principal, puis oxygène avec $H_{2}O$, puis hydrogène avec $H^{+}$, puis charges avec les électrons — le nombre
d'électrons trouvé doit coïncider avec la variation des nombres d'oxydation, ce qui fournit une vérification indépendante. On écrit ensuite la relation de Nernst avec la convention $\frac{RT}{\mathcal{F}} lnx \approx 0,06log x$
de l'annexe 1.

**Rédaction.** (a) Demi-équation. Le couple est $NO_{3(aq)}^{-}/N_{2(g)}$ ; l'azote passe de $+V$ (Q23) à $0$ dans
$N_{2}$, soit $5$ électrons par atome d'azote, donc $10$ électrons pour former une molécule $N_{2}$ à partir de
deux ions nitrate.
— azote : $2NO_{3}^{-} \rightarrow N_{2}$ ;

— oxygène : $6$ atomes à gauche, on ajoute $6H_{2}O$ à droite;
— hydrogène : $12$ atomes à droite, on ajoute $12H^{+}$ à gauche;

— charges : à gauche $- -$ he.
$\frac{2 + 12 = +10, à droite 0; il faut donc 10 e à gauc}{2NO^{-} + 12H^{+} + 10e^{-} = N + 6H O}$

$3(aq) (aq) 2(g) 2 (\ell)$

Les $10$ électrons trouvés par le bilan de charge coïncident avec les $2 \times 5$ électrons attendus par la
variation des nombres d'oxydation : la demi-équation est correcte.
(b) Potentiel de Nernst. Pour une demi-équation $\alpha Ox + ne^{-} = \beta Red$, le potentiel s'écrit $E =$
$E^{\circ} + \frac{0,06}{n} log Q_{ox}$, où $Q_{ox}$ est le quotient formé des activités des oxydants sur celles des réducteurs.
Les solutés interviennent par $c/c^{\circ}$ (avec $c^{\circ} = 1 mol \cdot L^{-1}$), les gaz par $P/P^{\circ}$ (avec $P^{\circ} = 1 bar$), et
l'eau liquide, solvant, par une activité égale à $1$. Avec $n = 10$ et $E^{\circ}(NO_{3}^{-}/N_{2}) = 1,25$ V :

$\left(\bigl(_{\frac{[NO_{3} ]}{c^{\circ}}}- \bigr)^{2} \bigl(_{\frac{[H^{+}]}{c^{\circ}}}\bigr)^{12}\right)$

$E_{1} = 1,25 + \frac{0,06}{10} log\left(\left( \right)\right)$
$\frac{P_{N2}}{P^{\circ}}$

soit, en développant et en faisant apparaître le pH,

$-$
$E_{1} = 1,25 + 0,012 log \frac{[NO_{3} ]}{c^{\circ}} - 0,072pH - 0,006 log \frac{P_{N2}}{P^{\circ}}.$

$\square$

**Remarque.** Le coefficient $-0,072 V$ par unité de pH est important : il vaut $-0,06 \times 12/10$, c'està-dire $-0,06$ multiplié par le nombre de protons échangés par électron. Ce couple perd donc son
pouvoir oxydant plus vite que le couple $O_{2}/H_{2}O$ (pente $-0,06$) quand le pH augmente : nous nous
en servirons en Q26.

**Commentaire du correcteur.** Trois vigilances. (i) **Le coefficient stœchiométrique** $2$ **devant**
$NO_{3}^{-}$ est imposé par la formation d'une molécule $N_{2}$ diatomique; l'oublier conduit à une demiéquation impossible à équilibrer en azote. (ii) La puissance $2$ sur $[NO_{3}^{-}]$ et la puissance $12$ sur
$[H^{+}]$ dans le quotient : les exposants sont les nombres stœchiométriques, et c'est là que se perdent
la plupart des points sur ce type de question. (iii) **Les états de référence** : écrire $log[NO_{3}^{-}]^{2}$ sans
mentionner $c^{\circ}$ est une approximation d'écriture tolérée, mais le dioxygène ou le diazote doivent, eux,
apparaître en pression relative $P/P^{\circ}$ — un logarithme ne prend qu'un argument sans dimension.
Enfin, l'énoncé demande le potentiel « en fonction des concentrations et des pressions partielles » :
il faut donc laisser la formule littérale, sans introduire de valeurs numériques.

**Question 25**

**Stratégie.** Même méthode qu'en Q24. La difficulté supplémentaire est le décompte des électrons :
il faut passer par les nombres d'oxydation du carbone, déjà calculés en Q21 ($-II$ dans l'éthanol, $+IV$
dans $CO_{2}$).

**Rédaction.** (a) Demi-équation. Dans le couple $CO_{2(g)}/C_{2}H_{6}O_{(aq)}$, le carbone passe de $+IV$ (oxydant) à $-II$ (réducteur), soit $6$ électrons par atome de carbone, donc $12$ électrons pour les deux
carbones de l'éthanol.
— carbone : $2CO_{2} \rightarrow C_{2}H_{6}O$;

— oxygène : $4$ atomes à gauche, $1$ dans l'éthanol : on ajoute $3H_{2}O$ à droite;
— hydrogène : $6 + 6 = 12$ atomes à droite, on ajoute $12H^{+}$ à gauche;

— charges : à gauche $+12$, à droite $0$ : il faut $12 e^{-}$ à gauche — ce qui confirme le décompte par
les nombres d'oxy
$\frac{dation.}{2CO + 12H^{+} + 12e^{-} = C H O + 3H O}$

$2(g) (aq) 2 6 (aq) 2 (\ell)$

(b) Potentiel de Nernst. Avec $n = 12$ et $E^{\circ}(CO_{2}/C_{2}H_{6}O) = -0,33$ V :

$\left(\bigl(_{\frac{P_{CO2}}{P^{\circ}}}\bigr)^{2} \bigl(_{\frac{[H^{+}]}{c^{\circ}}}\bigr)^{12}\right)$
$E_{2} = -0,33 + \frac{0,06}{12} log\left(\left( \right)\right)$
$\frac{[C_{2}H_{6}O]}{c^{\circ}}$

soit, en développant,

$E_{2} = -0,33 + 0,010 log \frac{P_{CO2}}{P^{\circ}} - 0,06pH - 0,005 log \frac{[C_{2}H_{6}O]}{c^{\circ}}.$

$\square$

**Commentaire du correcteur.** Le point délicat est le nombre d'électrons : $12$, et non $6$ (on oublie
alors le second carbone) ni $4$ (on raisonne à tort sur le seul oxygène). La vérification croisée — bilan
de charge et variation des nombres d'oxydation — est ici indispensable et doit figurer sur la copie.
Deuxième vigilance : le $CO_{2}$ est gazeux, il apparaît donc par sa pression partielle, alors que l'éthanol
est dissous et apparaît par sa concentration : mélanger les deux conventions dans le même quotient

est une faute de rédaction fréquente. Enfin, on notera que le pouvoir oxydant du couple $CO_{2}/C_{2}H_{6}O$
( $E^{\circ} = -0,33$ V) est très faible, ce qui en fait un bon réducteur — c'est bien le rôle joué par la matière
organique polluante.

**Question 26**

**Stratégie.** On combine les deux demi-équations des Q24 et Q25 en éliminant les électrons, ce
qui impose de multiplier chacune par le facteur adéquat (ici $6$ et $5$, pour un total de $60$ électrons
échangés, plus petit multiple commun de $10$ et $12$). La constante d'éq $\bigl($ ui $l_{\circ}$ ibre $s_{\circ}$'o $\bigr)$ btient ensuite en
écrivant l'égalité des potentiels à l'équilibre, soit la relation $log K^{\circ} = \frac{n E_{1} - E_{2}}{0,06}$.

**Rédaction.** (a) Équation de la réaction. L'ion nitrate ( $E^{\circ} = 1,25$ V) est l'oxydant le plus fort,
l'éthanol ( $E^{\circ} = -0,33$ V) le réducteur le plus fort : la réaction thermodynamiquement favorisée
est l'oxydation de l'éthanol par les nitrates (règle du gamma). On multiplie la demi-équation de
réduction des nitrates (Q24, $10 e^{-}$) par $6$, celle d'oxydation de l'éthanol (Q25 inversée, $12 e^{-}$) par
$5$ :

$6 \times \bigl[ 2NO_{3}^{-}\bigl[ + 12H^{+} + 10e^{-} -\rightarrow N_{2} + 6H_{2}O \bigr]_{+} - \bigr]$

$5 \times C_{2}H_{6}O + 3H_{2}O -\rightarrow 2CO_{2} + 12H + 12e$

soit, en sommant et en simplifiant $60 e^{-}$, puis $60 H^{+}$ (il en reste $72 - 60 = 12$ à gauche) et $15 H_{2}O$
(il en reste $36 - 15 = 21$ à droite) :

$5C_{2}H_{6}O_{(aq)} + 12NO_{3(aq)}^{-} + 12H_{(aq)}^{+} -\rightarrow 10CO_{2(g)} + 6N_{2(g)} + 21H_{2}O_{(\ell)}$

Vérifications. Carbone : $10 = 10$. Azote : $12 = 12$. Hydrogène : $5\times6+12 = 42$ à gauche, $21\times2 = 42$
à droite. Oxygène : $5 + 36 = 41$ à gauche, $20 + 21 = 41$ à droite. Charges : $-12 + 12 = 0$ à gauche,
$0$ à droite. L'équation est équilibrée.
(b) Constante d'équilibre. À l'équilibre, les potentiels des deux couples présents dans la même
solution sont égaux : $E_{1} = E_{2}$. En écrivant les deux relations de Nernst des Q24 et Q25 et en
éliminant les concentrations au profit du quotient de réaction, on obtient la relation générale

$log K_{2}^{\circ} = \frac{n E (NO_{3} /N_{2}) - E (CO_{2}/C_{2}H_{6}O)}{0,06}\bigl( \circ - \circ \bigr), n = 60$ électrons échangés$.$

Application numérique :

$log K_{2}^{\circ} = \frac{60 \times \bigl(1,25 - (-0,33)\bigr)}{0,06} = \frac{60 \times 1,58}{0,06} = 1000 \times 1,58 = 1580.$

$K_{2}^{\circ} = 10^{1580}$

(c) Conclusion. La constante est encore plus grande que celle de la voie aérobie ( $10^{255}$) : **la**
**réaction est totale**. Thermodynamiquement, rien ne s'oppose à ce que les nitrates oxydent la
matière organique : le procédé de dénitrification est donc viable, et il élimine simultanément deux
polluants — la matière organique et les ions nitrate, transformés en diazote gazeux qui quitte le
milieu (ce dégagement gazeux déplace d'ailleurs encore l'équilibre dans le sens direct, d'après la loi
de modération). Là encore, c'est la cinétique qui commande, et ce sont les bactéries qui l'apportent.
Reste à comprendre pourquoi les bactéries n'utilisent les nitrates qu'en l'absence de dioxygène,
alors que les deux réactions sont totales. La comparaison doit être faite au pH d'une eau naturelle,
$pH \approx 7$, et non dans les conditions standard. En prenant $[NO_{3}^{-}] = c^{\circ}$ et $P_{N2} = P^{\circ}$ pour simplifier,
la Q24 donne
$E_{1}(pH = 7) \approx 1,25 - 0,072 \times 7 \approx 0,75 V,$

tandis que le couple $O_{2}/H_{2}O$, qui n'échange que $4$ protons pour $4$ électrons, descend moins vite :

$E(O_{2}/H_{2}O, pH = 7) \approx 1,23 - 0,06 \times 7 \approx 0,81 V.$

À pH neutre, **le dioxygène reste donc l'oxydant le plus fort** : tant qu'il en reste, c'est lui qui
est utilisé, et les nitrates ne prennent le relais qu'en milieu anaérobie — exactement ce que décrit
l'énoncé. $\square$

**oxydants réducteurs à** $pH = 7$

$- \circ$
$\frac{NO_{3} N2 E = 1,25V}{H O E^{\circ} = 1,23V} \frac{O2/H2O : 0,81V}{NO^{-}/N : 0,75V}$

$O2 2 3 2$

**t** $\Delta E^{\circ} = 1,58$ V l'ordre s'inverse : le couple
**na** $\gamma n = 60$ des nitrates perd $0,072$ V
**ssi ud** $K\circ = 101580$ par unité de pH, celui du
**or el** $2$ dioxygène seulement $0,06$ V
**c gè** $\Rightarrow$ tant qu'il reste du $O_{2}$,
$E$ **r** c'est lui qui est utilisé
$CO_{2} C2H6O E^{\circ} = -0,33$ **V**

$CO2/C2H6O$
échelle qualitative (non proportionnelle)

**Figure 12** – À gauche : échelle qualitative des potentiels standard (les niveaux ne sont pas à l'échelle;
les valeurs sont écrites). La règle du gamma prévoit l'oxydation de l'éthanol par les nitrates, avec
$\Delta E^{\circ} = 1,58$ V et $n = 60$, d'où $K_{2}^{\circ} = 10^{1580}$. À droite : à $pH = 7$, le couple des nitrates chute plus vite
(pente $-0,072$ V par unité de pH) que le couple du dioxygène (pente $-0,06$) : le dioxygène redevient
le meilleur oxydant, ce qui explique que les bactéries ne recourent aux nitrates qu'en anaérobie.

**Commentaire du correcteur.** C'est la question terminale, et la plus exigeante du sujet. Quatre
pièges. (i) **Le nombre d'électrons échangés** dans la formule $log K^{\circ} = n\Delta E^{\circ}/0,06$ est $n = 60$,
celui de l'équation telle qu'elle a été écrite, et non $10$ ni $12$ : c'est l'erreur la plus coûteuse, car elle
change la constante d'un facteur $10^{1000}$. Corollaire : $K^{\circ}$ dépend de l'écriture retenue pour l'équation
— une équation multipliée par deux a une constante élevée au carré. (ii) **Le sens de la réaction** : il
se lit par la règle du gamma, l'oxydant du couple de potentiel le plus élevé réagissant avec le réducteur
du couple de potentiel le plus bas. (iii) **Les simplifications** de $H^{+}$ et $H_{2}O$ lors de la somme : les
oublier laisse une équation fausse; les vérifications élément par élément, écrites en une ligne, sont ici
un investissement rentable. (iv) **Le mot « conclure »** appelle un commentaire chimique, non un
simple constat numérique : dire que la réaction est totale, que la limitation est cinétique, et — si le
temps le permet — expliquer par le pH pourquoi le dioxygène est utilisé en priorité, boucle le sujet
sur son introduction. À l'inverse, une copie qui écrit « $K$ est grand donc tout va bien » sans plus
n'exploite pas la question.
## Bilan de l'épreuve

Le sujet est court (26 questions en 1h30), très guidé, et parcourt presque tout le programme
de chimie des deux années : structure électronique et schémas de Lewis, cristallographie, cinétique
chimique et suivi spectrophotométrique, thermodynamique chimique, oxydoréduction, diagrammes
potentiel-pH, courbes courant-potentiel et électrolyse. Aucune question n'exige d'outil hors programme : tout ce qui est mobilisé ici figure au programme de physique-chimie MPSI 2021 (parties
4.1 à 4.4 : cinétique d'ordre 1, schémas de Lewis, maille CFC, diagrammes potentiel-pH, relation de
Nernst) ou MP 2021 (parties 8 et 9 : $\Delta_{r}G^{\circ}$ et $K^{\circ}$, courbes courant-potentiel, électrolyseurs). J'ai

volontairement écarté deux outils qui auraient pu sembler naturels mais ne sont pas exigibles en
MP : la théorie VSEPR pour discuter la géométrie du sulfate et de l'ammonium (non demandée par
l'énoncé, qui ne réclame que des schémas de Lewis), et les diagrammes d'Evans ou de Tafel pour
l'analyse quantitative des courbes courant-potentiel, explicitement hors programme.
Deux fils méthodologiques traversent l'épreuve et méritent d'être retenus :
— **Thermodynamique et cinétique ne disent pas la même chose.** Les questions Q6 (surpotentiels), Q22 et Q26 (constantes gigantesques mais réactions lentes) racontent toutes la même
histoire : une réaction thermodynamiquement totale peut être infiniment lente, et c'est alors une
électrode, un catalyseur ou une bactérie qui fait la différence. C'est le vrai sujet de cette épreuve.

— **Toute application numérique doit être contrôlée par un ordre de grandeur.** Un pOH
de $34$, une masse volumique métallique de $2 g \cdot cm^{-3}$, une durée d'élimination inférieure au temps
de demi-réaction, une tension d'électrolyse inférieure à la tension thermodynamique : chacune de
ces absurdités est détectable en trois secondes, et chacune vaut une question sauvée.
