# Corrigé — Épreuve de Physique B - Chimie

Banque PT, session 2026 — filière PT

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels de
physique-chimie PTSI et PT : c'est une copie IA, pas un corrigé du jury. Le troisième bloc de chaque
question est un commentaire du correcteur fondé sur le programme et sur les pièges intrinsèques de
la question; aucune statistique de réussite, aucune citation de rapport n'y figure.

**Thème et fil directeur.** Le sujet, entièrement consacré à la chimie malgré son intitulé, étudie les
trois composants d'une cellule solaire à colorant (cellule de Grätzel) : le colorant photosensible à base
de ruthénium (Partie I, autour de l'ion thiocyanate et de la spectrophotométrie UV-visible), l'oxyde
conducteur qui collecte les charges — dioxyde de titane et oxyde de nickel (Partie II, thermodynamique des équilibres entre solides et cristallographie du solide ionique) — et l'électrolyte à médiateur
redox iode/iodure qui referme le circuit (Partie III, diagramme $E$-pH et deux titrages indépendants).
Le fil conducteur est la caractérisation quantitative de chaque brique du dispositif par les outils du
programme de première et seconde années : loi de Beer-Lambert, grandeurs standard de réaction,
cristallographie du solide ionique, prévision thermodynamique par diagramme $E$-pH, titrages redox
et par précipitation.

**Carte stratégique.** Le sujet est composé de $28$ questions réparties en trois parties indépendantes,
de longueur croissante : Partie I ( $5$ questions, mise en jambe sur Lewis et spectrophotométrie), Partie
II ( $15$ questions, la plus longue, elle-même coupée en deux sous-parties II.1 rutile/anatase et II.2
oxyde de nickel) et Partie III ( $8$ questions, diagramme $E$-pH puis deux titrages enchaînés). Quelques
repères pour l'ordre de traitement :
— Les questions Q1, Q2, Q9, Q16 à Q20, Q24 sont du cours strict (Lewis, activité d'un solide seul
dans sa phase, maille CFC, verrerie de titrage) : elles doivent être expédiées sans faute, ce sont
les fondations du barème.
— Le bloc Q10 à Q13 est le cœur thermodynamique de la Partie II : une seule idée (l'activité d'un
solide pur, seul dans sa phase, vaut $1$ quelle que soit la quantité présente) commande les quatre
réponses; s'y tromper une fois invalide toute la suite du raisonnement sur cette page.
— Q19 est le piège classique de cristallographie : la structure de NiO est du type chlorure de sodium,
où le contact anion-cation se fait sur l'arête du cube, non sur la diagonale d'une face comme dans
l'empilement compact d'un métal CFC.
— Q22-Q23 exploitent le diagramme $E$-pH pour remonter à un potentiel standard via Nernst : la
valeur lue sur le graphe (la frontière) n'est pas directement le potentiel standard cherché dès que
les coefficients stœchiométriques des deux espèces diffèrent.
— Q26 et Q28 sont les deux questions de synthèse qui valident, par le calcul d'une constante
d'équilibre ou d'un quotient de réaction, la pertinence d'une méthode expérimentale (caractère
quantitatif d'un titrage, précipitation dès la première goutte) : c'est le type de question qui
distingue une copie qui calcule d'une copie qui comprend.

## Partie I – Autour du colorant

**Q1. Nombre d'électrons de valence de C, N, S**

**Stratégie.** Le nombre d'électrons de valence d'un atome est le nombre d'électrons de sa couche
externe (nombre quantique principal $n$ le plus élevé occupé); il se lit sur la configuration électronique
construite par la règle de Klechkowski.
**Rédaction.** Configurations électroniques dans l'état fondamental :
— Carbone ( $Z = 6$) : $1s^{2} 2s^{2} 2p^{2}$ — couche externe $n = 2$ : $2s^{2} 2p^{2}$, soit $4$ électrons de valence;
— Azote ( $Z = 7$) : $1s^{2} 2s^{2} 2p^{3}$ — couche externe $n = 2$ : $2s^{2} 2p^{3}$, soit électrons valence;
$2 2 6 2 4 \frac{5}{3s}_{2} 4 \frac{de}{6}$
— Soufre ( $Z = 16$) : $1s 2s 2p 3s 3p$ — couche externe $n = 3$ : $3p$ , soit électrons de
valence.
$\square$

**Commentaire du correcteur.** Ces trois valeurs se retrouvent directement par la colonne du
tableau périodique (colonnes 14, 15 et 16 de la classification usuelle donnent respectivement 4, 5 et 6
électrons de valence) : c'est le contrôle rapide à faire avant de rendre la copie. Le piège classique sur
le soufre est d'oublier que la couche $n = 2$ est totalement remplie et ne compte pas dans la valence :
seule la couche $n = 3$ (externe) importe, d'où $6$ et non $6 + 8 = 14$.

**Q2. Schéma de Lewis de l'ion thiocyanate**

**Stratégie.** Le schéma incomplet impose déjà le squelette $S - C\equiv N$; il reste à répartir les doublets
non liants pour que chaque atome respecte la règle de l'octet, en cohérence avec le nombre total
d'électrons de valence disponibles (celui de la charge $-1$ compris), puis à identifier l'atome porteur
de la charge formelle.
**Rédaction.** Nombre total d'électrons de valence de $SCN^{-}$ : $6(S)+4(C)+5(N)+1($ charge$) = 16$
électrons, soit $8$ doublets. Le squelette $S - C\equiv N$ engage déjà $1+3 = 4$ doublets liants (liaison simple
S–C et liaison triple C $\equiv$ N), soit $8$ électrons. Il reste $8$ électrons, soit $4$ doublets non liants, à répartir
de façon à satisfaire l'octet de chaque atome :
— le carbone porte déjà $4$ liaisons (une simple + une triple) : octet complet, aucun doublet non
liant;
— l'azote porte $3$ liaisons (la triple) : il lui manque $1$ doublet non liant pour compléter son octet;
— le soufre ne porte qu'une liaison simple : il lui faut $3$ doublets non liants pour compléter son
octet.
Cela consomme bien $1 + 3 = 4$ doublets non liants, en accord avec le compte ci-dessus. Le calcul
de charge formelle ( $n_{v} - n_{nl} - n_{liaisons}$) donne, pour le soufre : $6 - 6 - 1 = -1$; pour le carbone :
$4 - 0 - 4 = 0$; pour l'azote : $5 - 2 - 3 = 0$. La charge négative est donc entièrement portée par le
soufre.

$-1$

$S C N$

**Figure 1** – Schéma de Lewis complet de l'ion thiocyanate $SCN^{-}$ : trois doublets non liants et la
charge formelle $-1$ portés par le soufre, un doublet non liant sur l'azote, carbone à octet complet
sans doublet non liant.

Squelette $S-C\equiv N : 3$ doublets non liants et charge $- 1$ sur S, $1$ doublet non liant sur N

$\square$

**Commentaire du correcteur.** L'erreur la plus fréquente sur ce type de question est de répartir
les doublets non liants sans vérifier ensuite, par le calcul de charge formelle, que la charge totale de
$-1$ retombe bien sur un seul atome et au bon endroit : ici, c'est parce que le squelette impose une
liaison simple (et non une double liaison) sur le soufre que celui-ci se retrouve sous-lié et porte la
charge négative — un raisonnement uniquement électronégativité aurait pu faire hésiter entre S et
N.

**Q3. Longueur d'onde d'absorption maximale dans le visible**

**Stratégie.** Le spectre (Figure 2) présente trois bandes : une bande intense vers $310$ nm (ultraviolet, hors du domaine visible $\approx 400$– $750$ nm) et deux bandes plus faibles dans le visible, vers $390$ nm
et vers $530$ nm. La plus intense des deux bandes visibles donne $\lambda_{max,vis}$.

$1.5$

**ec** $1$
**na**
**bro**
**s**
**b**
**A** $0.5$

$0$
$250 350 450 5^{3}5^{0}50 650 750$
**Longueur d'onde (nm)**

**Figure 2** – Reconstruction du spectre d'absorption du colorant A (d'après la Figure 2 de l'énoncé);
le maximum visible retenu est marqué en pointillés.

**Rédaction.** La bande la plus intense du domaine visible culmine à

$\lambda_{max,vis} \approx 530$ nm $($ à $10$ nm près$)$

$\square$

**Commentaire du correcteur.** Le piège ici est de confondre le maximum d'absorption tout
court (qui est la bande UV à $310$ nm, hors du visible) avec le maximum dans le domaine visible
explicitement demandé par l'énoncé : une lecture rapide du graphe sans restreindre l'attention à
$400$– $750$ nm conduit à répondre $310$ nm, ce qui est faux au regard de la consigne.

**Q4. Couleur rouge du colorant**

**Stratégie.** La couleur perçue d'une espèce en solution est la couleur complémentaire de celle
qu'elle absorbe majoritairement dans le visible.
**Rédaction.** D'après la question précédente, le colorant A absorbe au maximum vers $530$ nm,
longueur d'onde qui appartient au domaine du vert (bande $\approx 500$– $560$ nm du spectre visible). Sur
le cercle chromatique, la couleur complémentaire du vert est le rouge : le colorant, absorbant le vert
de la lumière blanche incidente, transmet et diffuse majoritairement les autres composantes, perçues
comme du rouge.

Absorption dans le vert $(\approx 530$ nm$) \Rightarrow$ couleur perçue rouge (complémentaire)

$\square$

**Commentaire du correcteur.** Il faut bien raisonner sur la couleur absorbée et non sur la couleur
qu'on s'attendrait naïvement à associer au rouge (qui serait une absorption vers $650$– $700$ nm) : c'est
l'usage du cercle chromatique des couleurs complémentaires, et non une couleur « absorbée = couleur
perçue », qui est le point de méthode exigible ici.

**Q5. Estimation de la constante** $k$

**Stratégie.** La relation de proportionnalité $A = k\times c$ se lit directement sur le spectre à la longueur
d'onde $\lambda_{max,vis}$, pour la concentration $c_{1}$ à laquelle le spectre a été enregistré.
**Rédaction.** À $\lambda_{max,vis} \approx 530$ nm, le graphe donne $A \approx 0,30$. Avec $c_{1} = 2,7 \times 10^{-4}$ mol $\cdot L^{-1}$ :

$k = \frac{A}{c_{1}} = \frac{0,30}{2,7 \times 10^{-4}} \approx 1,1 \times 10^{3}$

$k \approx 1,1 \times 10^{3}$ L $\cdot$ mo $l^{-1}$

( $A$ étant sans dimension, l'unité de $k$ est l'inverse de celle de $c$, soit $L \cdot mol^{-1}$ ; on retrouve ici le
produit $\epsilon \times \ell$ de la loi de Beer-Lambert usuelle, la longueur de cuve $\ell$ n'étant pas isolée dans cet
énoncé). $\square$

**Commentaire du correcteur.** L'erreur la plus fréquente est de lire l'absorbance à une longueur
d'onde quelconque du graphe plutôt qu'à $\lambda_{max,vis}$ explicitement demandée : le résultat numérique
dépend fortement du point de lecture choisi, d'où l'exigence de cohérence avec la réponse à Q3.
## Partie II – Autour de l'oxyde conducteur

**II.1 – Le dioxyde de titane**

**Q6. Expression de** $K_{1}^{\circ}(T)$

**Stratégie.** On relie l'enthalpie libre standard de réaction à la constante d'équilibre thermodynamique par $\Delta_{r}G^{\circ} = -RT lnK^{\circ}$, puis on exprime $\Delta_{r}G^{\circ}$ en fonction de $\Delta_{r}H^{\circ}$ et $\Delta_{r}S^{\circ}$ (grandeurs
supposées indépendantes de la température, comme le précise le programme de seconde année).
**Rédaction.** Par définition de l'enthalpie libre standard de réaction :

$\Delta_{r}G_{1}^{\circ}(T) = \Delta_{r}H_{1}^{\circ} - T \Delta_{r}S_{1}^{\circ}$

et par la relation entre enthalpie libre standard de réaction et constante d'équilibre :

$\Delta_{r}G_{1}^{\circ}(T) = -RT lnK_{1}^{\circ}(T)$

En égalant les deux expressions :

$-RT lnK_{1}^{\circ}(T) = \Delta_{r}H_{1}^{\circ} - T \Delta_{r}S_{1}^{\circ}$

d'où
$lnK_{1}^{\circ}(T) = -\frac{\Delta_{r}H_{1}}{RT}^{\circ} + \frac{\Delta_{r}S_{1}}{R}^{\circ}$ soit $K_{1}^{\circ}(T) = exp\bigl(\frac{\Delta_{r}S_{1}}{R}^{\circ} - \frac{\Delta_{r}H_{1}}{RT}^{\circ}\bigr)$

$\square$

**Commentaire du correcteur.** Cette relation (parfois appelée forme intégrée de la loi de Van't
Hoff) suppose explicitement $\Delta_{r}H^{\circ}$ et $\Delta_{r}S^{\circ}$ indépendantes de $T$ : c'est une hypothèse de travail du
programme de PT, à rappeler, et non une identité thermodynamique générale.

**Q7. Enthalpie standard** $\Delta_{r}H_{1}^{\circ}$

**Stratégie.** La loi de Hess donne l'enthalpie standard de réaction comme combinaison des enthalpies standard de formation des produits moins celles des réactifs.
**Rédaction.** Pour (R1) $R_{(s)} = A_{(s)}$ :

$\Delta_{r}H_{1}^{\circ} = \Delta_{f}H^{\circ}(A_{(s)}) - \Delta_{f}H^{\circ}(R_{(s)}) = (-940,1) - (-945,1) = +5,0$ kJ $\cdot$ mo $l^{-1}$

$\Delta_{r}H_{1}^{\circ} = +5,0$ kJ $\cdot$ mo $l^{-1} ($ réaction endothermique$)$

$\square$

**Commentaire du correcteur.** Le signe est ce qui compte : une inversion de l'ordre produits
moins réactifs est l'erreur la plus commune sur ce type de calcul et change le sens de la réponse
(exo/endothermique), ce qui invaliderait ensuite tout le raisonnement de Q14-Q15 sur le sens de
variation de la température.

**Q8. Entropie standard** $\Delta_{r}S_{1}^{\circ}$

**Stratégie.** Même principe que Q7, appliqué aux entropies molaires standard.
**Rédaction.**

$\Delta_{r}S_{1}^{\circ} = S_{m}^{\circ}(A_{(s)}) - S_{m}^{\circ}(R_{(s)}) = 50 - 50 = 0$ J $\cdot K^{-1} \cdot$ mo $l^{-1}$

$\Delta_{r}S_{1}^{\circ} = 0$ J $\cdot K^{-1} \cdot$ mo $l^{-1}$

$\square$

**Commentaire du correcteur.** Ce résultat est cohérent avec la nature des phases en présence :
(R1) transforme un solide cristallisé en un autre solide cristallisé, sans changement d'état, sans
variation de la quantité de matière gazeuse et sans désordre supplémentaire notable introduit par le
réarrangement du réseau — contrairement à une réaction qui ferait intervenir un gaz ou une mise
en solution, où $\Delta_{r}S^{\circ}$ serait significativement non nulle. Une entropie de réaction quasi nulle entre
deux variétés allotropiques solides d'un même composé est donc un résultat physiquement attendu,
pas une coïncidence numérique.
Vérification numérique (fournie par l'énoncé). Avec $R = 8,314 J \cdot K^{-1} \cdot mol^{-1}$ (constante des
gaz parfaits) :

$lnK_{1}^{\circ}(298) = -\frac{5000}{8,314 \times 298} + 0 = -2,02 \Rightarrow K_{1}^{\circ}(298) = e^{-2,02} \approx 0,13$

ce qui retombe exactement sur la valeur $K_{1}^{\circ} = 0,13$ donnée par l'énoncé : les réponses à Q6-Q7-Q8
sont ainsi validées entre elles avant de poursuivre.

**Q9. Activité d'un solide seul dans sa phase**

**Stratégie.** C'est une convention de la thermodynamique chimique standard, à connaître par
cœur.
**Rédaction.**
$a($ solide seul dans sa phase$) = 1$

indépendamment de la quantité de matière présente, tant qu'il en subsiste. $\square$

**Commentaire du correcteur.** C'est le résultat-clé qui commande l'intégralité du raisonnement
Q10-Q13 : une activité de solide pur ne dépend ni de $n$, ni du volume du système, contrairement à
l'activité d'une espèce en solution ou en phase gazeuse.

**Q10. Quotient réactionnel initial et sens d'évolution**

**Stratégie.** Le quotient réactionnel de (R1) s'écrit avec les activités des deux solides; d'après
Q9, chacune vaut $1$ tant que le solide correspondant est présent, quelle que soit sa quantité — ici
$n_{0} = 1$ mol de chaque.
**Rédaction.**
$Q_{r,i} = \frac{a(A_{(s)})}{a(R_{(s)})} = \frac{1}{1} = 1$

Comparaison au critère d'évolution : $Q_{r,i} = 1 > K_{1}^{\circ} = 0,13$, donc le système évolue dans le sens
indirect (consommation de $A$, formation de $R$).

$Q_{r,i} = 1, Q_{r,i} > K_{1}^{\circ} \Rightarrow$ évolution dans le sens indirect $(A \rightarrow R)$

$\square$

**Commentaire du correcteur.** Le piège serait de croire que, les deux solides étant en quantités
égales ( $n_{0} = 1$ mol chacun), le système est « à l'équilibre par symétrie » : c'est faux, l'égalité des
quantités de matière n'a aucune incidence sur les activités des solides purs, seul compte le rapport
$K_{1}^{\circ}$ auquel on compare $Q_{r,i}$.

**Q11. Invariance du quotient réactionnel**

**Stratégie.** Reprendre l'expression de $Q_{r}$ à un instant quelconque de l'évolution et invoquer à
nouveau Q9.
**Rédaction.** Tant que les deux solides $R_{(s)}$ et $A_{(s)}$ coexistent (chacun « seul dans sa phase »,
quelle que soit la quantité de matière restante), on a $a(R_{(s)}) = a(A_{(s)}) = 1$ à tout instant, donc

$Q_{r}(t) = \frac{a(A_{(s)})}{a(R_{(s)})} = \frac{1}{1} = 1 =$ constante$.$

$Q_{r}$ reste égal à $1$ tant que les deux phases solides coexistent
$\square$

**Commentaire du correcteur.** C'est une conséquence directe, et non un résultat indépendant :
la question teste la capacité à réutiliser Q9 dans un contexte dynamique plutôt qu'à un instant figé,
l'écueil étant de vouloir réintroduire des concentrations ou des quantités de matière qui n'ont pas de
sens pour un solide pur.

**Q12. Quantités de matière à l'état final**

**Stratégie.** Puisque $Q_{r} = 1 /= K_{1}^{\circ} = 0,13$ à chaque instant où les deux phases coexistent (Q11),
l'égalité $Q_{r} = K_{1}^{\circ}$ caractéristique de l'équilibre chimique ne peut jamais être atteinte tant que les
deux solides sont présents : le système évolue donc dans le sens indirect jusqu'à épuisement total de
l'un des deux réactifs.
ndeonv **R** ciej **é** nu **d** ts **a** qj **c** ua **t** m'à **io** ad **n** isis**.** paDrar'rêaittpierorènscecQtot1me0p,élvlè'otélevuodtlieuotnli'oatnnaanstteaqsfaeu.ietPldaearsncdsoelnuesxesresvnoaslitdiionendsicdroeecetlxai(sq $A$ tuen $\rightarrow$ atnt: $R$ itl)éaetrtoé,taadclt'eaiopdnreèssdeiQopx1oy1ud,rersiudeinet

titane ( $n(R) + n(A) = 2n = 2$ mol) :
$\frac{0}{n(A)_{final} = 0 mol, n(R)_{final} = 2n_{0} = 2 mol}$

Cet état final n'est pas un état d'équilibre : il est atteint par épuisement d'un des réactifs (rupture
d'équilibre), et non parce que $Q_{r}$ a rejoint $K_{1}^{\circ}$.

L'état final n'est pas un état d'équilibre chimique

$\square$

**Commentaire du correcteur.** C'est la question la plus discriminante de cette sous-partie :
confondre « état final » et « état d'équilibre » est l'erreur classique — un système chimique évolue
toujours vers un état final, mais celui-ci n'est un état d'équilibre que si le critère $Q_{r} = K^{\circ}$ est satisfait
avant disparition complète d'un réactif ou d'un produit.

**Q13. Condition sur** $K_{1}^{\circ}$ **pour la coexistence**

**Stratégie.** Reprendre le raisonnement de Q11-Q12 à l'envers : pour que l'équilibre soit atteint
avant la disparition d'une des phases (donc pour observer une réelle coexistence à l'équilibre), il faut
que la valeur constante $Q_{r} = 1$ prise pendant la coexistence coïncide avec $K_{1}^{\circ}$.
**Rédaction.** La coexistence à l'équilibre des deux solides exige $Q_{r} = K_{1}^{\circ}$ tant que les deux phases
sont présentes; or $Q_{r} = 1$ dans ce cas (Q11), donc :

$K_{1}^{\circ} = 1$

$\square$

**Commentaire du correcteur.** On retrouve ainsi que la valeur $K_{1}^{\circ} = 0,13$ donnée par l'énoncé,
différente de $1$, est précisément ce qui explique que l'état final de Q12 ne soit pas un état d'équilibre :
c'est la cohérence entre Q10 à Q13 qui doit être vérifiée avant de conclure.

**Q14. Relation de Van't Hoff et sens de variation de** $T$

**Stratégie.** La relation de Van't Hoff donne le sens de variation de $lnK^{\circ}$ avec $T$ en fonction du
signe de $\Delta_{r}H^{\circ}$.

**Rédaction.** La relation de Van't Hoff (loi d'évolution de la constante thermodynamique d'équilibre avec la température) s'écrit, à $\Delta_{r}H^{\circ}$ supposée indépendante de $T$ :

$\circ$
$\frac{dlnK^{\circ}(T)}{dT} = \frac{\Delta_{r}H}{RT^{2}}$

$\circ -1 \circ \circ$
Ici $\Delta_{r}H_{1} = +5,0$ kJ $\cdot$ mol $> 0$ (Q7), donc $\frac{dlnK_{1}}{dT} > 0$ : $K_{1}$ est une fonction croissante de $T$. Pour

rapprocher $K_{1}^{\circ}$ de la valeur $1$ requise en Q13 (à partir de $K_{1}^{\circ}(298) = 0,13 < 1$), il faut donc

augmenter la température à partir de $298$ K

$\square$

**Commentaire du correcteur.** Avec $\Delta_{r}S_{1}^{\circ} = 0$ fixée (Q8), $lnK_{1}^{\circ}(T) = -\Delta_{r}H_{1}^{\circ}/(RT)$ reste
strictement négatif pour toute température finie : $K_{1}^{\circ}(T)$ tend vers $1$ par valeurs inférieures quand
$T$ ifmaç $\rightarrow$ poons $+$ ears $\infty$,ymmsapaitnsosltaijqanumuea,aniescnel'pamrtaétteriiiqtneuderde'àêethxraeaucsttiegemntaeelmnétep.é:Lrlaaatcuqorueee.xsitsitoenncneeddeesmdaeunxdephquaseeslens'eesntsodbetevnaureiaqtuioendàe

**Q15. Température d'élaboration de la cellule à colorant**

**Stratégie.** La cellule à colorant utilise l'anatase (précisé dans l'énoncé). Il faut donc favoriser
thermodynamiquement l'anatase par rapport au rutile, c'est-à-dire favoriser un $K_{1}^{\circ}$ élevé.
**Rédaction.** D'après Q14, $K_{1}^{\circ}$ croît avec la température. Comme la proportion d'anatase à l'équilibre (ou proche de l'équilibre) est d'autant plus grande que $K_{1}^{\circ}$ est élevé, il faut travailler à haute
température pour favoriser la formation de l'anatase recherchée :

La cellule à colorant doit être élaborée à haute température

$\square$

**Commentaire du correcteur.** Le raisonnement s'appuie uniquement sur le sens de variation
de $K_{1}^{\circ}$ établi à la question précédente : c'est un exemple classique d'application du principe de
modération (loi de Le Chatelier) à une transformation endothermique, ici transposé à un équilibre
entre deux phases solides plutôt qu'à un équilibre en solution.

**II.2 – L'oxyde de nickel**

**Q16. Schéma légendé de la maille de NiO**

**Stratégie.** L'énoncé précise la structure : anions oxyde $O^{2-}$ en maille cubique à faces centrées
(CFC), cations $Ni^{2+}$ occupant tous les sites octaédriques d'une CFC. Les sites octaédriques d'une
CFC sont : le centre du cube, et le milieu de chacune des $12$ arêtes.
**Rédaction.**

$O^{2-}$ (sommets et centre du cube, CFC)

$Ni^{2+}$ (milieux d'arêtes + centre, sites octaédriques)

**Figure 3** – Maille conventionnelle de NiO (structure type chlorure de sodium) : anions $O^{2-}$ en CFC
(sommets et centres de faces – ici seul le centre de la face supérieure arrière est visible sur ce tracé
simplifié en profondeur), cations $Ni^{2+}$ occupant tous les sites octaédriques (milieux des $12$ arêtes et
centre du cube).

$\square$

**Commentaire du correcteur.** Le tracé en fausse perspective (deux carrés décalés reliés par
leurs sommets) est la convention usuelle pour représenter une maille cubique sur une copie; l'essentiel
à faire apparaître clairement est la distinction entre les deux espèces (remplissage plein/vide) et la
position des sites octaédriques, qui ne sont pas les sommets mais bien les milieux des arêtes et le
centre du cube.

**Q17. Population de chaque ion dans la maille**

**Stratégie.** Compter chaque site selon sa fraction appartenant à la maille : sommet partagé entre
$8$ mailles ( $\times1/8$), centre de face partagé entre $2$ mailles ( $\times1/2$), milieu d'arête partagé entre $4$ mailles
( $\times1/4$), centre du cube propre à la maille ( $\times1$).
**Rédaction.** Population d'anions $O^{2-}$ (réseau CFC : $8$ sommets $+ 6$ centres de face) :

$\mathcal{Z}(O^{2-}) = 8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 1 + 3 = 4$

Population de cations $Ni^{2+}$ ( $12$ milieux d'arête $+ 1$ centre) :

$\mathcal{Z}(Ni^{2+}) = 12 \times \frac{1}{4} + 1 \times 1 = 3 + 1 = 4$

$\mathcal{Z}(O^{2-}) = 4, \mathcal{Z}(Ni^{2+}) = 4$

$\square$

**Commentaire du correcteur.** Le rapport $4 : 4 = 1 : 1$ est cohérent avec la stœchiométrie de
l'oxyde $NiO$ (un ion nickel pour un ion oxyde) : cette vérification de cohérence formule chimique /
population de maille est le réflexe qui permet de détecter une erreur de comptage de site avant de
poursuivre vers le calcul de masse volumique.

**Q18. Masse volumique du solide**

**Stratégie.** La masse volumique est le rapport de la masse de matière contenue dans une maille
à son volume, avec la masse de la maille exprimée à partir des populations de Q17 et de la constante
d'Avogadro.
**Rédaction.**
$\rho = = \frac{\mathcal{Z}(Ni^{2+})M(Ni) + \mathcal{Z}(O^{2-})M(O)}{N_{A} a^{3}}$
$m_{maille}$
$V_{maille}$

$\rho = \frac{4[M(Ni) + M(O)]}{N_{A} a^{3}}$

Application numérique, avec $a = 418$ pm $= 4,18 \times 10^{-8}$ cm :

$a^{3} = (4,18 \times 10^{-8})^{3} = 73,0 \times 10^{-24}$ c $m^{3} = 7,30 \times 10^{-23}$ c $m^{3}$

$\rho = \frac{4 \times (59 + 16)}{6,02 \times 10^{23} -^{23}} = \frac{300}{43,96}$ g $\cdot$ c $m^{-3}$
$\frac{\times 7,30 \times 10}{\rho \approx 6,8 g \cdot cm^{-3}}$

$\square$

**Commentaire du correcteur.** Le point de vigilance est la conversion d'unités du paramètre
de maille : donné en picomètres, il doit être converti en centimètres (et non en mètres) si l'on veut
une masse volumique directement en $g \cdot cm^{-3}$ homogène avec des masses molaires en $g \cdot mol^{-1}$ ; une
erreur de facteur $10^{6}$ sur $a^{3}$ est l'erreur la plus fréquente sur ce type de calcul. La valeur obtenue,
$\approx 6,8 g \cdot cm^{-3}$, est cohérente avec l'ordre de grandeur réel de l'oxyde de nickel massif.

**Q19. Condition de contact et relation entre** $a$**,** $R_{-}$ **et** $R_{+}$

**Stratégie.** L'énoncé précise que la condition de contact maximise les interactions attractives
entre charges de signe opposé : le contact se fait donc entre un anion et un cation premiers voisins,
et non entre deux anions. Il faut repérer la paire anion-cation la plus proche sur le schéma de Q16.
**Rédaction.** Sur la maille de NiO (structure type NaCl), un anion $O^{2-}$ occupant un sommet du
cube et un cation $Ni^{2+}$ occupant le milieu de l'arête issue de ce sommet sont séparés d'une distance
égale à la moitié de l'arête du cube, $a/2$ : ce sont les plus proches voisins de signes opposés. La
condition de contact impose que cette distance soit égale à la somme des rayons ioniques :
$\frac{a}{2} = R_{-} + R_{+}$

$a = 2(R_{-} + R_{+})$
$\square$

**Commentaire du correcteur.** C'est le piège central de cette question : dans un empilement
compact CFC d'at $\surd$ o es identiques (métal), le contact entre plus proches voisins se fait sur la diago-
$\frac{m}{2}$
nale d'une face, $a = 4R$. Ici, la structure n'est pas un empilement compact d'entités identiques
mais un cristal ionique de type NaCl où anions et cations alternent : le contact pertinent — celui qui
maximise l'attraction entre charges opposées, comme le précise l'énoncé — se fait sur l'arête, entre
un sommet et le milieu de l'arête adjacente, non sur la diagonale de face qui ne relie que des anions
entre eux (contact anion-anion, à écarter puisque non chargé de signe opposé).

**Q20. Coordinence anion-cation**

**Stratégie.** La coordinence anion-cation est le nombre de cations plus proches voisins entourant
un anion donné (et, par symétrie de la structure NaCl, également le nombre d'anions plus proches
voisins entourant un cation).
**Rédaction.** Un anion $O^{2-}$ situé à un sommet du cube est en contact, d'après Q19, avec les
cations $Ni^{2+}$ situés aux milieux des arêtes issues de ce sommet. Un sommet de cube est l'extrémité
de $3$ arêtes qui lui sont propres, mais chaque sommet appartient en réalité à $8$ mailles voisines dans
le cristal complet, ce qui restitue l'environnement octaédrique complet autour de chaque ion : $6$ plus
proches voisins de signe opposé (structure type NaCl, coordinence $(6,6)$).

Coordinence anion-cation $= 6$ (structure $(6,6)$, comme NaCl)

$\square$

**Commentaire du correcteur.** La coordinence $6$ est cohérente avec l'occupation de sites octaédriques annoncée dans l'énoncé (un site octaédrique est par définition entouré de $6$ sites de l'espèce
hôte) : retrouver cette valeur par un argument de cohérence entre la nature du site et sa coordinence
est plus sûr qu'un dénombrement direct sur un schéma en perspective, où les arêtes cachées sont
facilement omises.
## Partie III – Autour de l'électrolyte

**Q21. Attribution des domaines A, B et C**

**Stratégie.** Dans un diagramme $E$-pH, l'espèce la plus oxydée occupe le domaine de plus haut
potentiel, l'espèce la plus réduite le domaine de plus bas potentiel, quel que soit le pH. Il suffit de
comparer les nombres d'oxydation de l'iode dans les trois espèces considérées.
**Rédaction.** Nombres d'oxydation de l'iode : $-I$ dans $I^{-}$, $-I/3$ en moyenne dans $I_{3}^{-}$ (assemblage
d'un $I_{2}$ au degré $0$ et d'un $I^{-}$ au degré $-I$), $+V$ dans $IO_{3}^{-}$. Le domaine A (potentiels les plus élevés,
en haut du diagramme) correspond donc à l'espèce la plus oxydée, $IO_{3}^{-}$ ; le domaine C (potentiels les
plus bas) à l'espèce la plus réduite, $I^{-}$ ; le domaine B (existant seulement à pH inférieur à environ
$8$, en coin entre A et C) à l'espèce de degré intermédiaire, $I^{-}$.
$\frac{3}{A : IO^{-}, B : I^{-}, C : I^{-}}$

$3 3$
$\square$

**Commentaire du correcteur.** Le domaine B se referme en pointe vers $pH \approx 8$ : au-delà, les
domaines A et C se touchent directement. C'est la signature graphique usuelle d'un point triple, ici
obtenu parce que la frontière directe $IO_{3}^{-}/I^{-}$ et la frontière $IO_{3}^{-}/I_{3}^{-}$ se croisent à ce pH avant de
rencontrer la frontière horizontale $I_{3}^{-}/I^{-}$ : au-delà de ce point, le domaine intermédiaire cesse d'être
thermodynamiquement stable sur tout intervalle de $E$.

**Q22. Pente entre les domaines A et C**

**Stratégie.** Pour $pH \gtrsim 8$, les domaines A et C sont directement frontaliers : c'est la frontière
$IO_{3}^{-}/I^{-}$ pure. Il faut écrire la demi-équation redox correspondante, en équilibrant les atomes d'oxygène avec des molécules d'eau et les charges avec des protons, pour en déduire le nombre $h$ de protons
échangés par électron et la pente attendue $-0,06(h/n)$ V par unité de pH.
$-I$, **R** so **é** it **da** $n$ **c** $=$ **tio** $6$ **n** é**.** leDcetmroin-ésqéucahtainongéds,eertéd $3$ uacttoiomnedsedl''oioxnygièondeatàe éevnaicouneriosdouursef(odrmegerédde'o $H$ xy $O$ d,atdioonnc $+hV=\rightarrow6$
$2$
protons) :
$IO_{3}^{-} + 6H^{+} + 6e^{-} \leftrightharpoons I^{-} + 3H_{2}O$

La formule de Nernst associée s'écrit, à concentrations d'espèces dissoutes fixées à $C_{t}$ sur la frontière :

$\circ - - -$
$E = E (IO_{3} /I ) - \frac{0,06 \times 6}{6} pH + \frac{0,06}{6} log \frac{[IO_{3} ]}{[I^{-}]}$

Le dernier terme est nul sur la frontière puisque les deux concentrations y valent $C_{t}$ (le rapport vaut
$1$). Il reste :
$E = E^{\circ}(IO_{3}^{-}/I^{-}) - 0,06pH$

pente $= -0,06$ V par unité de pH

Cette pente est bien celle lue sur le diagramme : entre $pH = 8,3$ ( $E \approx 0,60$ V, point triple) et
$pH = 14$ ( $E \approx 0,26$ V), on trouve $\Delta E/\Delta pH = (0,26-0,60)/(14-8,3) = -0,34/5,7 \approx -0,06$ V/pH,
en accord avec la valeur théorique. $\square$

$1.4$

$1.2$
$1 A$ **:** $IO_{3}^{-}$
**)** $B$ **:** $I_{3}^{-}$
**V** $0.8$
**(**
$E 0.6$

$0.4$
$C$ **:** $I^{-}$
$0.2$

$0 8_{,3}$
$0 2 4 6 8 10 12 14$
**pH**

**Figure 4** – Reconstruction du diagramme $E$-pH des espèces de l'iode (d'après la Figure 3 de
l'énoncé), avec le point triple à $pH \approx 8,3$.

**Commentaire du correcteur.** La difficulté n'est pas calculatoire mais consiste à choisir la
**bonne** frontière (A/C, valable seulement pour $pH \gtrsim 8,3$, où B a disparu) plutôt que la frontière A/B
(qui existe pour $pH \lesssim 8,3$ et fait intervenir un rapport $h/n$ différent, propre au couple $IO_{3}^{-}/I_{3}^{-}$) :
une lecture attentive du diagramme, distinguant bien les deux tronçons de la ligne oblique, est
indispensable avant d'écrire la demi-équation.

**Q23. Potentiel standard du couple** $I_{3}^{-}/I^{-}$

**Stratégie.** La frontière B/C, horizontale à $E = 0,6$ V, correspond au couple $I_{3}^{-}/I^{-}$, dont la
demi-équation ne fait pas intervenir de protons (d'où l'horizontalité) mais dont les coefficients stœchiométriques de $I_{3}^{-}$ et $I^{-}$ sont différents (un $I_{3}^{-}$ pour trois $I^{-}$) : la valeur lue sur le graphe n'est donc
**pas** directement $E^{\circ}$, il faut appliquer Nernst avec les deux concentrations fixées à $C_{t}$.

**Rédaction.** Demi-équation :
$I_{3}^{-} + 2e^{-} \leftrightharpoons 3I^{-}$

$\circ - - -$
$E = E (I_{3} /I ) + \frac{0,06}{2} log \frac{[I_{3} ]}{[I^{-}]^{3}}$

Sur la frontière, $[I_{3}^{-}] = [I^{-}] = C_{t} = 1,0 \times 10^{-1}$ mol $\cdot L^{-1}$ :

$log \frac{C_{t}}{C^{3}} = log \frac{1}{C^{2}} = -2logC_{t} = -2 \times (-1) = 2$

$t t$

$0,6 = E^{\circ}(I_{3}^{-}/I^{-}) + \frac{0,06}{2} \times 2 = E^{\circ}(I_{3}^{-}/I^{-}) + 0,06$

$E^{\circ}(I_{3}^{-}/I^{-}) = 0,6 - 0,06 = 0,54$ V

$\square$

**Commentaire du correcteur.** Le piège de cette question est de répondre directement $E^{\circ} =$
$0,6$ V par simple lecture de la frontière horizontale, en oubliant que la construction du diagramme
place $C_{t}$ sur chaque espèce dissoute présente sur la frontière et non les deux membres de la demiéquation en proportions stœchiométriques égales : dès que les coefficients de l'oxydant et du réducteur
diffèrent (ici $1$ contre $3$), la valeur lue et $E^{\circ}$ ne coïncident pas.

**Q24. Verrerie du titrage**

**Stratégie.** Prélever un volume précis et fixe d'une solution relève de la verrerie de précision
(jaugée); verser un volume variable, mesuré au fur et à mesure, relève de la verrerie graduée adaptée
au titrage.
**Rédaction.**

Prélèvement des $20,0$ mL d'électrolyte : pipette jaugée de $20$ mL (avec propipette)

Versement de la solution titrante : burette graduée
$\square$

**Commentaire du correcteur.** Le choix de la pipette jaugée plutôt que d'une éprouvette
graduée est justifié par la précision requise sur le volume prélevé $V_{0}$, qui intervient directement au
dénominateur du calcul de concentration en Q27 : une éprouvette, bien moins précise, dégraderait
fortement l'incertitude finale.

**Q25. Équation bilan du titrage**

**Stratégie.** Le thiosulfate réduit le triiodure; il faut équilibrer la réaction d'oxydo-réduction entre
les couples $I_{3}^{-}/I^{-}$ (Q23) et $S_{4}O_{6}^{2-}/S_{2}O_{3}^{2-}$ (donné), tous deux échangeant le même nombre d'électrons
une fois les demi-équations écrites avec leurs coefficients usuels.
**Rédaction.** Demi-équations :

$I_{3}^{-} + 2e^{-} \leftrightharpoons 3I^{-} 2S_{2}O_{3}^{2-} \leftrightharpoons S_{4}O_{6}^{2-} + 2e^{-}$

Les deux demi-équations échangent le même nombre d'électrons ( $n = 2$), elles s'additionnent directement :
$I_{3 (aq)}^{-} + 2S_{2}O_{3 (aq)}^{2-} -\rightarrow 3I_{(aq)}^{-} + S_{4}O_{6 (aq)}^{2-}$

Vérification : conservation de l'iode ( $3 = 3$), du soufre ( $4 = 4$) et de la charge ($-1-4 = -5 = -3-2$).
$\square$

**Commentaire du correcteur.** L'erreur classique est d'oublier de vérifier l'équilibrage des
charges après avoir équilibré les atomes : une équation bilan d'oxydoréduction juste sur les éléments
mais fausse en charge trahit un mauvais report des électrons échangés entre les deux demi-équations.

**Q26. Constante d'équilibre du titrage**

**Stratégie.** La constante thermodynamique d'équilibre d'une réaction d'oxydo-réduction se relie
à l'écart des potentiels standard des deux couples mis en jeu par $log K^{\circ} = n\Delta E^{\circ}/0,06$, où $n$ est le
nombre d'électrons échangés dans la réaction bilan.

**Rédaction.** Avec $E^{\circ}(I_{3}^{-}/I^{-}) = 0,54$ V (Q23), $E^{\circ}(S_{4}O_{6}^{2-}/S_{2}O_{3}^{2-}) = 0,08$ V (donné) et $n = 2$
électrons échangés (Q25) :

$log K^{\circ} = \frac{n E (I_{3} /I ) - E (S_{4}O_{6} /S_{2}O_{3} )}{0,06}\bigl[ \circ - - \circ 2^{-} 2^{-} \bigr] = \frac{2 \times (0,54 - 0,08)}{0,06} = \frac{0,92}{0,06} \approx 15,3$

$K^{\circ} \approx 10^{15,3} \approx 2 \times 10^{15}$

$\square$

**Commentaire du correcteur.** La valeur énorme de $K^{\circ}$ (très supérieure au seuil usuel $10^{4}$ retenu pour qu'une réaction soit considérée quantitative) justifie a posteriori l'emploi de cette réaction
comme support de titrage : c'est le lien qu'il faut expliciter dans le commentaire, la question n'ayant
de sens que rattachée à l'usage analytique qui en est fait juste après.

**Q27. Concentration en ions triiodure**

**Stratégie.** À l'équivalence du titrage, les réactifs titrant et titré ont été introduits dans les
proportions stœchiométriques de l'équation bilan (Q25) : $2$ mol de thiosulfate pour $1$ mol de triiodure.
**Rédaction.** À l'équivalence :

$n(S_{2}O_{3}^{2-})_{versé} = 2n(I_{3}^{-})_{initial}$

$n(S_{2}O_{3}^{2-})_{versé} = c_{2} V_{eq} = 1,0 \times 10^{-1} \times 8,1 \times 10^{-3} = 8,1 \times 10^{-4}$ mol

$n(I_{3}^{-})_{initial} = \frac{8,1 \times 10^{-4}}{2} = 4,05 \times 10^{-4}$ mol

$- - -2 -1$
$[I_{3} ] = \frac{n(I_{3} )_{initial}}{V_{0}} = \frac{4,05 \times 10^{-4}}{20,0 \times 10^{-3}} = 2,03 \times 10$ mol $\cdot$ L

$[I_{3}^{-}] \approx 2,0 \times 10^{-2}$ mol $\cdot L^{-1}$

$\square$

**Commentaire du correcteur.** L'erreur la plus commune est d'oublier le facteur $2$ de la stœchiométrie (assimiler l'équivalence à $n(S_{2}O_{3}^{2-}) = n(I_{3}^{-})$) : la relation d'équivalence doit toujours être
relue sur l'équation bilan de Q25, jamais supposée $1 : 1$ par défaut.

**Q28. Précipitation dès la première goutte ?**

**Stratégie.** Il s'agit de comparer le quotient de réaction (produit ionique) $[Ag^{+}][I^{-}]$ juste après
l'ajout de la première goutte de nitrate d'argent (en supposant, pour le test, qu'aucune précipitation
n'a encore eu lieu) à la constante $K_{s}$ de $AgI$ : si ce produit dépasse $K_{s}$, la solution est sursaturée et
le précipité apparaît nécessairement, dès la première goutte.
**Rédaction.** Quantité d'ions $Ag^{+}$ apportée par la première goutte :

$n(Ag^{+})_{goutte} = c_{3} V_{goutte} = 5,0 \times 10^{-1} \times 5,0 \times 10^{-5} = 2,5 \times 10^{-5}$ mol

Volume total après la première goutte (dilution négligeable, $V_{0}^{\prime} = 10,0$ mL $\gg V_{goutte}$) :

$V_{tot} \approx V_{0}^{\prime} + V_{goutte} = 10,05$ mL $\approx 10,0$ mL

Concentration en ions argent, en supposant provisoirement l'absence de toute précipitation :

$[Ag^{+}] \approx \frac{2,5 \times 10^{-5}}{10,05 \times 10^{-3}} \approx 2,5 \times 10^{-3}$ mol $\cdot L^{-1}$

La concentration en ions iodure, quasiment inchangée par cette dilution négligeable, reste $[I^{-}] \approx$
$4,8\times10^{-1}$ mol $\cdot L^{-1}$ (valeur déterminée juste avant l'énoncé de la question). Le produit ionique vaut
alors :
$[Ag^{+}][I^{-}] \approx 2,5 \times 10^{-3} \times 4,8 \times 10^{-1} \approx 1,2 \times 10^{-3}$

À comparer à $K_{s}(AgI) = 8,52 \times 10^{-17}$ :

$[Ag^{+}][I^{-}] \approx 1,2 \times 10^{-3} \gg K_{s} = 8,52 \times 10^{-17}$

Le produit ionique dépasse $K_{s}$ de plus de treize ordres de grandeur : la solution serait donc très largement sursaturée si aucun précipité ne se formait, ce qui est physiquement impossible. Le précipité
$AgI_{(s)}$ se forme donc bien dès l'ajout de la toute première goutte.

$[Ag^{+}][I^{-}] \gg K_{s} \Rightarrow$ précipité formé dès la première goutte

$\square$

**Commentaire du correcteur.** Le raisonnement exige de calculer un produit ionique hypothétique (comme si la précipitation n'avait pas lieu) précisément pour le comparer à $K_{s}$ : c'est la
démarche standard pour statuer sur l'apparition d'un précipité, à ne pas confondre avec le calcul
de la concentration résiduelle une fois le précipité formé (qui n'est pas demandé ici). Le très fort
excès d'iodure dans le milieu ( $4,8\times10^{-1} mol \cdot L^{-1}$, très supérieur aux quantités d'argent introduites
goutte à goutte) explique que la précipitation soit quasi instantanée et quantitative dès le premier
ajout, ce qui est cohérent avec le principe même d'un titrage par précipitation : c'est ce caractère
quantitatif, comme en Q26, qui légitime la méthode.
