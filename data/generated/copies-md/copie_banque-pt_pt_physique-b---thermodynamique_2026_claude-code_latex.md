# Corrigé — Physique B, Thermodynamique

Banque PT, concours d'admission 2026 — filière PT
Le procédé MESMA : propulsion anaérobie des sous-marins

**Avertissement.** Le rapport du jury de la session 2026 de la Banque PT n'existe pas encore (parution
attendue à l'automne 2026). Ce document est donc une copie IA et non un corrigé du jury : il a été
rédigé à partir du seul sujet et des programmes officiels de physique PTSI et PT (arrêté de 2021).
Chaque « Commentaire du correcteur » qui clôt une question s'appuie uniquement sur le programme
et sur les pièges intrinsèques au calcul ou à la lecture de l'énoncé — jamais sur une statistique ou
une remarque de jury.

**Thème et fil directeur.** Le sujet étudie le procédé MESMA (Module d'Énergie Sous-Marin Autonome), un système de propulsion anaérobie équipant certains sous-marins classiques. La Partie 1
modélise le circuit secondaire — un cycle de Rankine classique (pompe, générateur de vapeur, turbine, condenseur) — d'abord par un moteur ditherme de Carnot puis, de façon détaillée, à l'aide du
premier principe industriel et d'un diagramme $(T,s)$ de l'eau. La Partie 2 porte sur l'acheminement
de l'oxygène liquide cryogénique jusqu'au générateur : isolation thermique d'une conduite cylindrique
(résistances thermiques en série), mesure du débit par un tube de Venturi (relation de Bernoulli),
puis étude de l'évolution de la température du fluide le long de la conduite (bilan enthalpique en
écoulement permanent, longueur caractéristique).
Le fil directeur est le même dans les deux parties : on quantifie, par des bilans macroscopiques
d'énergie en régime permanent, l'écart entre un fonctionnement idéal (cycle de Carnot, isolation
parfaite, fluide parfait) et le fonctionnement réel du dispositif, en identifiant à chaque étape l'ordre
de grandeur qui justifie une approximation (pompe quasi sans effet sur la température, isolation
quasi parfaite sur la longueur de la conduite, correction de section négligeable au Venturi).

**Carte stratégique.** Le sujet ne comporte pas de barème publié; l'ordre de traitement conseillé suit
la structure du sujet, qui est elle-même progressive :
— Les questions 1 à 5 sont des questions de cours (moteur ditherme, premier principe industriel) :
elles conditionnent la suite et doivent être rigoureusement rédigées (hypothèses, système, signes)
sans y passer un temps excessif.
— Le cœur technique de la partie 1 est le bloc Q6–Q11 : identifier les quatre états du cycle sur le
diagramme $(T,s)$ et en tirer $h,s,T,P$ est la question la plus discriminante, car une erreur d'état
(2 confondu avec 1, 4 mal placé dans le dôme) fausse tout ce qui suit (Q12 à Q16).
— La partie 2 est modulaire : Q17–Q22 (résistances en série, rayon critique d'isolation) est indépendante de Q23–Q27 (Venturi), elle-même indépendante en amont de Q28–Q30 (qui réutilise
cependant $R_{th-eq}$ et $D_{m}$ des deux blocs précédents) — un candidat en manque de temps peut
isoler l'un des trois blocs sans perdre la cohérence des deux autres.
— Les questions qualitatives ouvertes (Q14, Q21, Q22, Q27) ne demandent aucun calcul : elles se
traitent en quelques phrases argumentées et ne doivent jamais être sacrifiées faute de temps.

## Partie 1 : Description thermodynamique du cycle

**Modèle du moteur ditherme de Carnot**

**Question 1**

**Stratégie.** Il s'agit d'une question de cours : définir précisément le système fermé qui parcourt
le cycle, puis appliquer la convention de signe usuelle (grandeur reçue par le système) aux deux
transferts thermiques.
**Rédaction.** Le système étudié est le **fluide caloporteur** (l'eau) contenu dans le circuit secondaire, suivi au cours d'un cycle complet (système fermé du point de vue thermodynamique, même
s'il s'agit physiquement d'un écoulement). Ce système échange, au cours du cycle, un travail $W$
(algébriquement reçu, ici négatif : le moteur fournit du travail à l'alternateur) et deux transferts
thermiques :
— $Q_{c}$, reçu de la source chaude (le générateur de vapeur, à la température $T_{ch}$) : $Q_{c} > 0$;
— $Q_{f}$, reçu de la source froide (le condenseur, à la température $T_{fr} < T_{ch}$) : $Q_{f} < 0$ (le fluide cède
en réalité de la chaleur à la source froide).

Source chaude $T_{ch}$

$Q_{c} > 0$

$W < 0$ (fourni)
Moteur ditherme

$Q_{f} < 0$

Source froide $T_{fr}$

**Figure 1** – Schéma des échanges d'énergie du moteur ditherme modélisant le circuit secondaire.

**Commentaire du correcteur.** Le piège classique est d'oublier que la convention « reçu par le
système » impose $Q_{f} < 0$ et $W < 0$ pour un moteur : une confusion de signe ici se propage sans se
corriger d'elle-même dans les questions 2 à 4, car les combinaisons de signes y restent formellement
correctes même avec la mauvaise convention — seule l'application numérique finale (Q3, Q15) la
démasque.

**Question 2**

**Stratégie.** Combiner le premier principe (cycle fermé, $\Delta U = 0$) et le second principe appliqué à
un cycle réversible échangeant avec deux sources à température constante (l'entropie créée est nulle,
et l'entropie échangée avec une source à $T$ constante vaut $Q/T$).
**Rédaction.** Sur un cycle, $\Delta U = 0 = W + Q_{c} + Q_{f}$, donc

$W = -(Q_{c} + Q_{f}).$

Le fluide revient à son état initial : $\Delta S_{fluide} = 0$ sur le cycle. Le moteur étant réversible et les deux
sources étant à température constante, l'entropie créée est nulle et l'entropie échangée avec chaque
source vaut le transfert thermique reçu par la source divisé par sa température, soit $-Q_{c}/T_{ch}$ et

$-Q_{f}/T_{fr}$ respectivement pour les sources; par le bilan entropique du fluide,

$0 = \frac{Q_{c}}{T_{ch}} + \frac{Q_{f}}{T_{fr}} =\Rightarrow Q_{f} = -Q_{c} \frac{T_{fr}}{T_{ch}}.$

Le rendement du moteur est $\eta = \frac{\vert W\vert}{Q_{c}}$ (énergie utile sur énergie payante); comme $Q_{c} > 0$ et $W < 0$,

$\vert W\vert = -W = Q_{c} + Q_{f}$, d'où
$\eta = 1 + \frac{Q_{f}}{Q_{c}} = 1 - \frac{T_{fr}}{T_{ch}}.$

$\eta_{Carnot} = 1 - \frac{T_{fr}}{T_{ch}}$

$\square$

**Commentaire du correcteur.** La démonstration doit explicitement invoquer les deux hypothèses qui la rendent valide : réversibilité (entropie créée nulle) et sources à température constante
(ce qui permet d'écrire l'entropie échangée comme $Q/T$ avec un $T$ unique). Omettre l'une des deux
hypothèses rend la formule fausse en général — c'est précisément ce que corrige la question 4.

**Question 3**

**Rédaction.** En kelvins, $T_{ch} = 500 + 273 = 773$ K et $T_{fr} = 100 + 273 = 373$ K. L'énoncé fournit
l'aide de calcul $\frac{373}{773} \approx 0,48$, d'où

$\eta_{Carnot} = 1 - \frac{373}{773} \approx 1 - 0,48$

$\eta_{Carnot} \approx 0,52 (52\%)$
$\square$

**Commentaire du correcteur.** Le piège habituel est d'oublier la conversion en kelvins : appliquer la formule directement aux températures en degrés Celsius donnerait $1 - 100/500 = 0,8$, un
résultat qui n'a pas de sens physique (aucune loi thermodynamique universelle ne s'exprime avec
des températures Celsius) bien qu'il soit numériquement « proche ». Toujours vérifier que la formule
contient des températures thermodynamiques.

**Question 4**

**Stratégie.** Reprendre exactement la démarche de la question 2 en réintroduisant le terme d'entropie créée $S_{créée} \geq 0$ dans le bilan entropique du fluide sur le cycle.

**Rédaction.** Le second principe appliqué au fluide sur un cycle s'écrit maintenant, les sources
restant à température constante mais le moteur n'étant plus supposé réversible :

$\Delta S_{fluide} = 0 = \frac{Q_{c}}{T_{ch}} + \frac{Q_{f}}{T_{fr}} + S_{créée}, S_{créée} \geq 0.$

D'où $Q_{f} = -T_{fr} \bigl(\frac{Q_{c}}{T_{ch}} + S_{créée}\bigr)$, et, comme en Q2, $\vert W\vert = Q_{c} + Q_{f}$ :

$\eta_{réel} = \frac{\vert W\vert}{Q_{c}} = 1 + \frac{Q_{f}}{Q_{c}} = 1 - \frac{T_{fr}}{T_{ch}} - \frac{T_{fr} S_{créée}}{Q_{c}}.$

$\eta_{réel} = 1 - \frac{T_{fr}}{T_{ch}} - \frac{T_{fr} S_{créée}}{Q_{c}}$

$\square$

**Commentaire du correcteur.** Le résultat doit être commenté : puisque $S_{créée} \geq 0$ et $T_{fr},Q_{c} >$
$0$, on a $\eta_{réel} \leq \eta_{Carnot}$, avec égalité si et seulement si le cycle est réversible ( $S_{créée} = 0$). C'est cette
inégalité, retrouvée numériquement en Q15, qui justifie que le rendement réel du cycle de Rankine
(Q15) soit strictement inférieur au rendement de Carnot (Q3).

**Étude détaillée du circuit secondaire**

**Question 5**

**Stratégie.** Rappeler le premier principe industriel (systèmes ouverts en écoulement stationnaire)
en définissant soigneusement le système matériel auquel on l'applique (l'usage le plus fréquent des
erreurs de justification porte sur la définition de ce système).
**Rédaction.** Système : on considère, à l'instant $t$, la masse de fluide comprise entre une section
d'entrée fixe $E$ et une section de sortie fixe $S$ d'un composant du circuit (pompe, générateur, turbine
ou condenseur), à laquelle on ajoute la tranche de fluide qui va entrer entre $t$ et $t + dt$; le système
fermé ainsi défini occupe, à $t+dt$, le volume de contrôle augmenté de la tranche sortante. En régime
stationnaire, le bilan d'énergie de ce système fermé, entre $t$ et $t + dt$, pour une masse élémentaire
$\delta m$ traversant le dispositif, donne le **premier principe industriel** :

$dh + d\bigl(\frac{v^{2}}{2}\bigr) + g dz = \delta w_{utile} + \delta q,$

où $h = u+Pv$ est l'enthalpie massique (le terme $Pv$ absorbe le travail des forces de pression exercées
par le fluide amont et aval, qui n'est donc plus à compter séparément), $\delta w_{utile}$ le travail massique
utile échangé avec une pièce mobile (arbre de turbine ou de pompe) et $\delta q$ le transfert thermique
massique reçu.
En négligeant les variations d'énergie cinétique et de pesanteur devant les échanges thermiques et
mécaniques (hypothèse usuelle pour un fluide caloporteur dense, ce qui sera vérifié a posteriori par
les ordres de grandeur des questions suivantes), il reste, entre l'entrée $e$ et la sortie $s$ d'un composant :

$\Delta h = h_{s} - h_{e} = w_{utile} + q$

$\square$

**Commentaire du correcteur.** Deux applications immédiates, réutilisées dans toute la suite :
dans le générateur et le condenseur, il n'y a pas de pièce mobile, donc $w_{utile} = 0$ et $\Delta h = q$ ; dans la
pompe et la turbine, la transformation est adiabatique (parois calorifugées, temps de séjour court),
donc $q = 0$ et $\Delta h = w_{utile}$.

**Question 6**

**Stratégie.** La compression dans la pompe est isentropique ( $s_{2} = s_{1}$). Pour un liquide, le volume
m $c$ a $d$ s $T$ siq$-$ ue $T$ v $\bigl(a_{\frac{\partial v}{\partial T}}$ rie $\bigr)$ tr $d$ è $P$ s pmeuonatvreecalloarsteqmupeélreasteucroenàd pterremsseio,nprfioxpéoert:iol'nidneenl taiutéctoheeffirmcieondtyndaemdiiqlauteat $T$ io $d$ n $s$ d $=$ u
$p P$
liquide (très petit), est négligeable devant le premier. $\bigl( \bigr)$
**Rédaction.** Pour une transformation isentropique ( $ds = 0$) d'un liquide, $c_{p} d\bigl(T \approx\bigr)T \frac{\partial v}{\partial T} P dP$.
Le volume massique d'un liquide étant quasiment indépendant de la température ( $\frac{\partial v}{\partial T} P$ très petit),
le second membre reste négligeable même pour l'écart de pression important imposé par la pompe
c( $P$ o $m_{1}$ p $=$ res $1$ siboanris $\rightarrow$ ent $P$ r $o_{2}$ p $=$ iqu $5$ e $0$. bar) : la température d'un liquide varie donc très peu au cours d'une

$T_{2} \approx T_{1} = 100^{\circ}$ C

$\square$

**Commentaire du correcteur.** C'est l'approximation clé qui distingue le travail de la pompe
de celui de la turbine (Q13) : la pompe ne fait que comprimer un liquide quasi incompressible
(travail massique de l'ordre de $v_{1}\Delta P$, soit quelques kJ/kg), alors que la turbine détend une vapeur
(travail de l'ordre de la centaine de kJ/kg). Affirmer $T_{2} \approx T_{1}$ sans la justification par l'identité
thermodynamique ne vaudrait qu'une lecture de bon sens, pas une démonstration.

**Question 7**

**Stratégie.** Les deux échangeurs (générateur, condenseur) sont isobares : il suffit d'identifier
quelle pression amont se conserve à travers chacun.
**Rédaction.** Le générateur de vapeur est isobare (échangeur sans pièce mobile) et relie les états
2 et 3, donc $P_{3} = P_{2}$ :
$P_{3} = 50$ bar

Le condenseur est isobare et relie les états 4 et 1, donc $P_{4} = P_{1}$ :

$P_{4} = 1$ bar

La pression $P_{4} = 1$ bar impose, à la sortie du condenseur, l'état 1 (liquide saturé) à $T_{1} = 100^{\circ}$ C :
la température de saturation ne dépendant que de la pression, l'état 4 (mélange liquide-vapeur à la
même pression) est à la même température de saturation :

$T_{4} = T_{1} = 100^{\circ}$ C

$3$
$P_{2} = P_{3} 2$

$P$

$P_{1} = P_{4}$
$1 4$

$v$ (volume massique, échelle qualitative)

id **F** sae **ig** nnst **u** r **r** loe **e** pgiq **2** éun–eérAdaatllenuusrrel;aq $3$ upa $\rightarrow$ olmit $4$ aptedivé(etleiqdnuuteidciyes,celn $\Delta$ etr $v$ doapqniusqaulseei dndiuaalng)sr;alm $2$ a m $\rightarrow$ tuer $3$ bdieénceCh;laa $4$ upff $\rightarrow$ eeymr $1$ oencnot $($ n $P$ pd$,$ ue $v$ ins$)$ sav:at $1$ ipo $\rightarrow$ onrii $2$ ssaoctboiaomrnep.irseosbsaiorne

$\square$

**Commentaire du correcteur.** Le tracé doit impérativement montrer un palier de vaporisation
horizontal sous le dôme entre 2 et 3 (isobare = palier de saturation, propriété caractéristique du
diagramme de Clapeyron pour un corps pur diphasé), et l'écart de volume massique dérisoire entre
1 et 2 comparé à celui, considérable, entre 3 et 4 : c'est un rappel visuel direct de l'approximation
de la question 6.

**Question 8**

**Stratégie.** Partir de l'identité thermodynamique $dh = Tds + vdP$ et du modèle du gaz parfait
( $dh = c_{p}dT$, $v = rT/P$) pour obtenir l'équation différentielle d'une isobare dans le plan $(s,T)$, puis
l'intégrer.
**Rédaction.** Pour un gaz parfait, $dh = c_{p} dT$ (loi de Joule) et l'identité $dh = Tds + vdP$ donne,
à pression constante ( $dP = 0$) :

$c_{p} dT = T ds =\Rightarrow \frac{dT}{T} = \frac{ds}{c_{p}}.$

En intégrant à $c_{p}$ constant depuis un état de référence $(T_{0},s_{0})$ :

$T(s) = T_{0} exp\bigl(\frac{s - s_{0}}{c_{p}}\bigr)$

C'est une exponentielle croissante et convexe : dans le diagramme $(T,s)$, toutes les isobares d'un gaz
parfait ont la même allure (même $c_{p}$), simplement translatées horizontalement les unes par rapport
aux autres — en effet, à $T$ fixée, $ds = -r dP/P$ montre que l'entropie décroît quand la pression
augmente : les isobares de plus haute pression sont translatées vers la gauche (entropies plus faibles
à température donnée).
Une insenthalpe (courbe $h =$ cste) correspond, pour un gaz parfait où $h = h(T)$ uniquement
(seconde loi de Joule), à $T =$ cste : c'est donc une droite **horizontale**. À entropie élevée (loin
du dôme de saturation, à basse pression), le fluide réel se comporte comme un gaz parfait : les
insenthalpes du diagramme, qui sont des courbes quelconques près du dôme (effet Joule-Thomson
non nul), **s'aplatissent et deviennent horizontales** lorsque $s$ augmente. $\square$

**Commentaire du correcteur.** C'est un résultat qualitatif caractéristique, que l'énoncé demande explicitement de « discuter » : il faut nommer le phénomène physique sous-jacent (le fluide
s'éloigne de la coexistence liquide-vapeur et se comporte comme un gaz parfait, pour lequel l'enthalpie ne dépend que de $T$) plutôt que de se contenter de décrire la courbe.

**Question 9**

**Rédaction.** Voir la figure 3 : l'état 1 (liquide saturé, $T_{1} = 100^{\circ}$ C) est placé sur la branche gauche
du dôme de saturation; l'état 2 (liquide comprimé à $50$ bar, $T_{2} \approx 100^{\circ}$ C d'après Q6) est placé juste
au-dessus de l'état 1, quasiment confondu avec lui à l'échelle du diagramme, très légèrement décalé
vers la gauche (compression isentropique d'un liquide : $s_{2} = s_{1}$ mais très légère hausse de $T$); l'état
3 (vapeur surchauffée, $T_{3} = 500^{\circ}$ C, $P_{3} = 50$ bar) est placé loin à droite du dôme, sur l'isobare $50$
bar; l'état 4 (mélange liquide-vapeur, $T_{4} = 100^{\circ}$ C) est placé à l'intérieur du dôme sur l'isotherme
$100^{\circ}$ C, entre les branches liquide et vapeur, à l'aplomb approximatif de l'isentropique issue de 3
(grand titre en vapeur, proche de la branche de vapeur saturée).

$600$

$3$
$500$

$400$
)
$\circ$ C
(
$300$
$T$

$200$

$2$
$100$
$1 4$

$0$
$0 1 2 3 4 5 6 7 8 9$
$s$ (kJ.k $g^{-1}$. $K^{-1}$)

**Figure 3** – Placement qualitatif des quatre états sur le diagramme $(T,s)$ de l'eau et allure du cycle :
$1$ (ve $\rightarrow$ rti $2$ capleo)m, $4$ pe $\rightarrow$ (q $1$ ucaosni dceonnsfeounrdu(iss)o,b $2$ ar $\rightarrow$ e $13$ bagré,nhéroartizeounrta(ilseosboaurse l $5$ e $0$ dbômare)),. $3 \rightarrow 4$ détente isentropique

$\square$

**Commentaire du correcteur.** L'erreur la plus fréquente sur ce type de tracé est de plaider
un écart visible entre 1 et 2 (en écartant les deux points sur le schéma pour « faire propre ») : c'est
trahir le résultat de la question 6. Le second écueil est de placer 4 trop près de la branche liquide du
dôme : le titre élevé obtenu en Q11 ( $x_{4} \approx 0,9$) impose de le placer très près de la courbe de vapeur
saturée.

**Question 10**

**Rédaction.** L'état 2 est un **liquide comprimé** (à $50$ bar, la température de saturation est
très supérieure à $T_{2} \approx 100^{\circ}$ C : le fluide est donc largement sous-refroidi par rapport à l'équilibre
liquide-vapeur à cette pression). L'état 3, à $500^{\circ}$ C sous $50$ bar, est situé loin à droite du dôme sur
le diagramme : c'est une **vapeur surchauffée**.
Valeurs graphiques manquantes (lecture sur le diagramme $(T,s)$, cohérentes avec le bilan analytique des questions suivantes) :

État 1 2 3 4
Pression (bar) 1 50 50 1
Température $(^{\circ}$ C) 100 $\approx 100$ 500 100
Enthalpie massique (kJ.k $g^{-1}$) 440 $\approx 445 \approx 3430$ 2550
Entropie massique (kJ.k $g^{-1}$. $K^{-1}$) 1,3 $\approx 1,3 \approx 7,0 \approx 7,0$
État physique liquide saturé liquide comprimé vapeur surchauffée mélange liquide-vapeur

**Table 1** – Document réponse 1 complété.

$\square$

**Commentaire du correcteur.** La valeur $h_{3} \approx 3430$ kJ.k $g^{-1}$ correspond, sur le diagramme, à
l'intersection de l'isobare $50$ bar et de l'isotherme $500^{\circ}$ C; elle est cohérente avec l'ordre de grandeur
usuel de l'enthalpie de vapeur d'eau très surchauffée à cette pression. Une lecture graphique n'a de
sens qu'à une tolérance de quelques dizaines de kJ.k $g^{-1}$ près : les valeurs numériques qui suivent

(Q11 à Q16) doivent être comprises avec cette même tolérance, ce qui est cohérent avec les deux
méthodes de recoupement proposées en Q11.

**Question 11**

**Stratégie.** Écrire l'entropie massique d'un mélange diphasé comme une moyenne pondérée par
le titre massique en vapeur, puis l'appliquer à l'état 4 en utilisant $s_{4} = s_{3}$ (détente adiabatique
réversible dans la turbine).
**Rédaction.** Pour un mélange liquide-vapeur en équilibre à la température $T$, de titre massique
en vapeur $x$, l'entropie massique du mélange est la moyenne pondérée des entropies massiques des
phases pures en équilibre à cette température :

$s(T) = xs_{V} (T) + (1 - x)s_{l}(T) =\Rightarrow x = \frac{s(T) - s_{l}(T)}{s_{V} (T) - s_{l}(T)}.$

La turbine étant adiabatique et réversible, $s_{4} = s_{3}$. La lecture graphique de la question 10 donne
$s_{3} \approx 7,0$ kJ.k $g^{-1}$. $K^{-1}$, et $T_{4} = T_{1} = 100^{\circ}$ C (Q7), pour laquelle les données fournissent $s_{l}(T_{1}) = 1,3$
et $s_{V} (T_{1}) = 7,3$ kJ.k $g^{-1}$. $K^{-1}$ :

$x_{4} = \frac{s_{4} - s_{l}(T_{1})}{s_{V} (T_{1}) - s_{l}(T_{1})} = \frac{7,0 - 1,3}{7,3 - 1,3} = \frac{5,7}{6,0} \approx 0,95.$

$x_{4} \approx 0,95$

Recoupement par un second calcul. On peut retrouver $x_{4}$ sans passer par l'entropie, à partir
du bilan enthalpique et de la chaleur latente de vaporisation de l'eau à $100^{\circ}$ C, $\ell_{v}(100^{\circ}$ C$) \approx 2257$
kJ.k $g^{-1}$ (valeur usuelle) : $h_{4} = h_{1} + x_{4} \ell_{v}(T_{1})$, soit

$x_{4} = \frac{h_{4} - h_{1}}{\ell_{v}(T_{1})} = \frac{2550 - 440}{2257} \approx 0,94.$

Les deux méthodes, indépendantes, se recoupent à $\pm0,01$ près.
Comparaison avec la lecture graphique directe. Sur le diagramme $(T,s)$, le point $(s_{4} \approx 7,0 ; T_{4} =$
$100^{\circ}$ C$)$ se situe, sur l'isotherme $100^{\circ}$ C, très proche de la courbe de vapeur saturée sèche et légèrement
à gauche de la courbe de titre $q = 0,9$ dessinée sur le document réponse : la lecture directe confirme
un titre élevé, de l'ordre de $0,93$ à $0,95$, en accord avec les deux calculs précédents. $\square$

**Commentaire du correcteur.** La question est délicate non pas par la formule (immédiate)
mais par la précision de la valeur graphique de $s_{3} = s_{4}$, qui n'est lisible qu'à quelques dixièmes près :
recouper le résultat par un second chemin de calcul (ici, le bilan enthalpique avec la chaleur latente)
est la bonne pratique pour valider un titre obtenu par lecture graphique, et c'est exactement ce que
demande l'énoncé en réclamant une comparaison avec la lecture directe.

**Question 12**

**Stratégie.** Le générateur et le condenseur sont isobares, sans pièce mobile : d'après le premier
principe industriel (Q5), le transfert thermique massique reçu par le fluide y est égal à la variation
d'enthalpie massique.
**Rédaction.** Dans le générateur de vapeur (2 $\rightarrow$ 3) :

$q_{gen} = h_{3} - h_{2} \approx 3430 - 445 = 2985$ kJ.k $g^{-1}.$

$q_{gen} \approx 2985$ kJ.k $g^{-1} (> 0)$

Dans le condenseur (4 $\rightarrow$ 1) :

$q_{cond} = h_{1} - h_{4} = 440 - 2550 = -2110$ kJ.k $g^{-1}.$

$q_{cond} \approx -2110$ kJ.k $g^{-1} (< 0)$

$\square$

**Commentaire du correcteur.** Les signes obtenus sont physiquement imposés par le rôle de
chaque échangeur : le générateur réchauffe le fluide (chaleur reçue positive), le condenseur le refroidit
en le liquéfiant (chaleur reçue négative, donc cédée par le fluide au circuit de refroidissement à l'eau
de mer). Un signe inversé sur l'un des deux doit immédiatement alerter, puisqu'il contredirait le rôle
physique du composant décrit dans l'énoncé (document 3).

**Question 13**

**Stratégie.** Sommer les travaux massiques utiles reçus dans les deux composants à pièce mobile
(pompe et turbine, seuls composants échangeant du travail utile); ou, plus rapidement, utiliser la
nullité de la variation d'enthalpie sur le cycle complet.
**Rédaction.** Sur le cycle complet, $\Delta h_{cycle} = 0$, donc, d'après le premier principe industriel
appliqué composant par composant puis sommé :

$0 = w_{pompe} + w_{turbine} + q_{gen} + q_{cond} =\Rightarrow w_{total} = w_{pompe} + w_{turbine} = -(q_{gen} + q_{cond}).$

Avec les valeurs des questions 6 et 12 : $w_{pompe} = h_{2} - h_{1} \approx 445 - 440 = 5$ kJ.k $g^{-1}$ et

$w_{total} = -(2985 + (-2110)) = -875$ kJ.k $g^{-1}.$

$w_{total} \approx -875$ kJ.k $g^{-1}$

(travail massique reçu par le fluide négatif : le fluide fournit $875$ kJ par kilogramme au cours du
cycle, ce qui est cohérent avec le rôle moteur du dispositif).
Dans la turbine seule (3 $\rightarrow$ 4, adiabatique : $w_{turbine} = \Delta h$) :

$w_{turbine} = h_{4} - h_{3} \approx 2550 - 3430 = -880$ kJ.k $g^{-1}.$

$-1$
$\frac{w_{turbine} \approx -880 kJ.kg}{-1}$

Il diffère du travail total du cycle ($-875$ kJ.kg ) car ce dernier inclut aussi le travail reçu dans la
pompe ( $w_{pompe} = +5$ kJ.k $g^{-1}$, positif car la pompe consomme du travail pour comprimer le fluide) :
$w_{total} = w_{turbine} + w_{pompe} = -880 + 5 = -875$ kJ.k $g^{-1}$. La turbine fournit donc légèrement plus
de travail que le cycle n'en restitue au final, l'écart étant précisément celui consommé par la pompe
pour assurer la compression. $\square$

**Commentaire du correcteur.** Le piège est de confondre $w_{total}$ (bilan net du cycle, ce que
« gagne » l'alternateur) et $w_{turbine}$ (ce que la turbine fournit brute, avant que la pompe n'en prélève
une petite part) : la différence, ici seulement $5$ kJ.k $g^{-1}$ sur $880$, illustre numériquement que la pompe
consomme moins de $1\%$ du travail produit par la turbine — un ordre de grandeur qui légitime a
posteriori l'approximation $T_{2} \approx T_{1}$ de la question 6.

**Question 14**

**Rédaction.** À la fin de la détente dans la turbine, le fluide est dans l'état 4, un **mélange liquide-**vapeur de titre $x_{4} \approx 0,94$ (Q11) : environ $6\%$ de la masse est encore sous forme liquide, sous forme
de fines gouttelettes en suspension dans la vapeur. C'est un inconvénient pour les parties mobiles
de la turbine : les gouttelettes liquides, entraînées à très grande vitesse par l'écoulement, viennent

frapper les aubages en rotation et provoquent une **érosion mécanique** (érosion de gouttelettes) qui
use progressivement les derniers étages de la turbine, en plus de dégrader localement le rendement
de la détente (une partie de l'énergie sert à accélérer les gouttelettes plutôt qu'à produire du travail
utile sur l'arbre). $\square$

**Commentaire du correcteur.** Il ne s'agit pas d'une question de calcul mais de culture technologique directement induite par le résultat de la question 11 : la valeur numérique du titre ( $x_{4} < 1$)
est ce qui motive la question, il faut donc explicitement la citer pour justifier la réponse plutôt que
d'énoncer le fait générique « les gouttes érodent les aubes » sans le relier au calcul qui précède.

**Question 15**

**Stratégie.** Le rendement thermodynamique du cycle réel se définit, comme en Q2 pour le cycle
de Carnot, comme le rapport de l'énergie utile récupérée sur l'énergie payante (la chaleur reçue dans
le générateur, seule source d'énergie payante du cycle).
**Rédaction.** Par définition,

$\eta = \vert wq_{gen}^{total}\vert = \frac{875}{2985} \approx 0,293.$

$\eta \approx 0,3 (30\%)$

Ce rendement réel ( $30\%$) est nettement inférieur au rendement de Carnot calculé en Q3 ( $\eta_{Carnot} \approx$
$52\%$), ce qui est conforme à l'inégalité $\eta_{réel} \leq \eta_{Carnot}$ établie en Q4. L'écart considérable ne s'explique pas seulement par une entropie créée : le cycle de Rankine échange en réalité de la chaleur à
température variable (réchauffement puis vaporisation dans le générateur, désurchauffe puis condensation dans le condenseur), alors que le cycle de Carnot de comparaison échange à deux températures
constantes $T_{ch} = 500^{\circ}$ C et $T_{fr} = 100^{\circ}$ C : une bonne partie de l'écart vient de cette différence de
modèle, pas seulement des irréversibilités internes. $\square$

**Commentaire du correcteur.** Le piège serait de s'étonner d'un écart aussi grand et d'y voir
une erreur de calcul : au contraire, c'est un résultat attendu et bien connu (le rendement de Carnot
surestime structurellement celui d'un cycle de Rankine réel), et le commenter en identifiant sa cause
(échange à température variable, non prise en compte par le modèle ditherme) est ce qui distingue
une réponse complète d'une simple application numérique.

**Question 16**

**Stratégie.** Remonter la chaîne énergétique de la puissance de propulsion vers la puissance mécanique de la turbine, en appliquant successivement les deux rendements donnés, puis relier cette
puissance mécanique au débit massique via le travail massique de la turbine (Q13).
**Rédaction.** La puissance électrique produite $P_{élec}$ est telle que $80\%$ de celle-ci assure la propulsion : $P_{méca} = 0,8P_{élec}$, donc
$P_{élec} = \frac{P_{méca}}{0,8} = \frac{200}{0,8} = 250$ kW$.$

L'alternateur convertit la puissance mécanique reçue de la turbine $P_{turbine}$ en puissance électrique
avec un rendement de $95\%$ : $P_{élec} = 0,95P_{turbine}$, donc

$P_{turbine} = \frac{P_{élec}}{0,95} = \frac{250}{0,95} \approx 263$ kW$.$

Cette puissance est fournie par le débit massique $D_{m}$ traversant la turbine, chaque kilogramme y
fournissant $\vert w_{turbine}\vert \approx 880$ kJ (Q13) :

$P_{turbine} -_{1}$
$P_{turbine} = D_{m} \vert w_{turbine}\vert =\Rightarrow D_{m} = \vert w_{turbine}\vert = \frac{263}{880} \approx 0,30$ kg.s $.$

$D_{m} \approx 0,3$ kg. $s^{-1}$

$\square$

**Commentaire du correcteur.** Il faut remonter la chaîne des conversions d'énergie dans le
bldouorncstqoiuor'ndo,rnepre(erpmdroodpneutlel'séilnoanerc $\rightarrow$ ghiaeî)én.leeCcveterdirqséuble'iat $\rightarrow$ m( $\approx$ omn $0$ té$,$ c $3$ (apknugiiq.ssu $q_{-}$ e $u_{1}$ etduc'rehbaaiuqnued)ea,nccsohnalevqeucriesricrouennit,dspeermcisoeenndtdaasienrsep)llaeeçssatenuntnseedngerdaliavnidspeeruuorr-

indépendante du débit d'oxygène liquide calculé en Q26 : il ne faut pas les confondre, ce sont deux
fluides différents du même sous-marin.

## Partie 2 : Utilisation de l'oxygène liquide

**Isolation de la conduite**

**Question 17**

**Stratégie.** Vérifier l'homogénéité de la formule fournie par analyse dimensionnelle, puis étudier
la monotonie de $R_{th1}$ par rapport à chacun des trois paramètres cités, en comparant chaque tendance
à l'intuition physique.
**Rédaction.** Homogénéité. Le logarithme porte sur un rapport de deux longueurs, il est bien
sans dimension. $[\lambda_{a}]$ est une conductivité thermique, en W. $m^{-1}.K^{-1}$, et $[L]$ est une longueur : le
dénominateur $2\pi\lambda_{a}L$ est donc en W. $K^{-1}$. Le rapport $R_{th1}$ est donc en K. $W^{-1}$, unité attendue pour
une résistance thermique (rapport d'un écart de température à un flux). L'expression est **homogène**.
Pertinence physique.
— $R_{th1}$ est **inversement proportionnelle à** $\lambda_{a}$ : un matériau plus conducteur de la chaleur oppose
moins de résistance au flux thermique, ce qui est conforme à l'intuition (un bon conducteur
thermique isole mal).
— $R_{th1}$ est **inversement proportionnelle à** $L$ : une conduite plus longue offre une plus grande
surface d'échange totale, ce qui revient à mettre en parallèle davantage de « tubes de résistance »
élémentaires — la résistance équivalente diminue quand on en ajoute en parallèle, ce qui est
cohérent.
— $R_{th1}$ **croît avec** $r_{2}/r_{1}$ (via le logarithme, fonction croissante) : plus la paroi est épaisse relativement à son rayon intérieur, plus elle s'oppose au passage de la chaleur, ce qui est également
conforme à l'intuition.
Les trois tendances sont physiquement cohérentes : la formule fournie est **pertinente**.
Par le même raisonnement (bilan de conduction radiale en régime stationnaire dans une coquille
cylindrique), la résistance thermique de l'isolant, de rayon intérieur $r_{2}$, de rayon extérieur $r_{2} + e$ et
de conductivité $\lambda_{i}$, s'écrit $\bigl( \bigr)$
$ln \frac{r_{2} + e}{r_{2}}$

$R_{th2} =$
$2\pi\lambda_{i}L$
$\square$

**Commentaire du correcteur.** La vérification d'homogénéité seule ne suffit pas : l'énoncé demande explicitement de discuter aussi la « pertinence », c'est-à-dire de confronter chaque dépendance
fonctionnelle au sens physique attendu. Une formule peut être homogène et fausse (par exemple avec
$\lambda_{a}$ au numérateur); c'est l'étude de sens de variation qui manque le plus souvent dans une copie qui
se contente de l'analyse dimensionnelle.

**Question 18**

**Stratégie.** La loi de Newton donnée relie la puissance thermique cédée par convection à l'écart de
température entre la paroi externe et l'air : c'est formellement l'inverse d'une résistance thermique,
à condition d'identifier correctement la surface d'échange (la surface externe de l'isolant, de rayon
$r_{2} + e$).
**Rédaction.** La loi de Newton fournie s'écrit $P = h_{ext} S (T_{ext}-T_{S})$, où $S$ est la surface d'échange
avec l'air extérieur. Par identification avec la définition d'une résistance thermique ( $P = \Delta T/R$), la
résistance de convection est
$R_{conv} = \frac{1}{h_{ext} S}.$

La surface d'échange est la surface latérale externe de l'isolant, de rayon $r_{2} + e$ et de longueur $L$ :
$S = 2\pi(r_{2} + e)L$, d'où
$R_{conv} = \frac{1}{2\pi h_{ext}(r_{2} + e)L}$

Les trois résistances (conduite, isolant, convection externe) sont traversées successivement par le
même flux thermique $\Phi$ (association en série) : la résistance équivalente est leur somme,

$ln\bigl(\frac{r_{2}}{r_{1}}\bigr) ln\bigl(\frac{r_{2} + e}{r_{2}}\bigr)$
$R_{th-eq} = R_{th1} + R_{th2} + R_{conv} = + + \frac{1}{2\pi h_{ext}(r_{2} + e)L}$
$2\pi\lambda_{a}L 2\pi\lambda_{i}L$

$\theta_{i} R_{th1} R_{th2} R_{conv} \theta_{e}$

$\Phi$

**Figure 4** – Schéma électrique équivalent : les trois résistances thermiques en série entre l'oxygène
liquide ( $\theta_{i}$) et l'air extérieur ( $\theta_{e}$).

$\square$

**Commentaire du correcteur.** L'analogie électrique (résistances en série $\Rightarrow$ addition directe)
est ici légitime car les trois résistances sont traversées par le même flux $\Phi$ en régime permanent (pas
de stockage d'énergie aux interfaces) : c'est cette continuité du flux, et non une règle à invoquer sans
justification, qui autorise la sommation.

**Question 19**

**Rédaction.** Par définition d'une résistance thermique équivalente, le flux thermique traversant
l'ensemble conduite + isolant + couche limite convective est

$\Phi = \frac{\theta_{e} - \theta_{i}}{R_{th-eq}}$

avec $\theta_{e} = 20^{\circ}$ C, $\theta_{i} = -185^{\circ}$ C et $R_{th-eq} = 1,0$ K. $W^{-1}$ (donnée) :

$\Phi = \frac{20 - (-185)}{1,0} = 205$ W$.$

$\square$

**Commentaire du correcteur.** Le signe est important : $\theta_{e} > \theta_{i}$, donc $\Phi > 0$ dans le sens « air
ecxirtcéuriiteucrry $\rightarrow$ ogéonxiyqguèene—liqexuaidcete»m,ecnetqcueiqcuoerrle'sispoolnatdiobniecnheàrcuhneflàuxmidneimchisaelre.ur parasite, entrant dans le

**Question 20**

**Stratégie.** Seule la somme $R_{th2}(e)+R_{conv}(e)$ dépend de $e$ (la résistance de la conduite métallique
$R_{th1}$ est fixée). On étudie le signe de sa dérivée par rapport à $e$, ce qui fait apparaître un rayon critique
classique.

$\left[ln\Bigl(_{\frac{r2+e}{r2}}\Bigr) \right]$
**Rédaction.** Notons $f(e) = R_{th2}(e) + R_{conv}(e) = \frac{1}{2\pi L} \left[ \lambda_{i} + \frac{1}{h_{ext}(r_{2} + e)}\right]$. En dérivant

par rapport à $e$ :

$f^{\prime}(e) = \frac{1}{2\pi L} \bigl[\frac{1}{\lambda_{i}(r_{2} + e)} - \frac{1}{h_{ext}(r_{2} + e)^{2}}\bigr] = \frac{1}{2\pi L(r_{2} + e)} \bigl[\frac{1}{\lambda_{i}} - \frac{1}{h_{ext}(r_{2} + e)}\bigr].$

Le signe de $f^{\prime}(e)$ est celui du crochet, qui s'annule pour $r_{2} + e = \lambda_{i}/h_{ext}$ (rayon critique). En
introduisant $\alpha = \frac{h_{ext} r_{2}}{\lambda_{i}}$ :

— **Si** $\alpha \geq 1$ (c'est-à-dire $r_{2} \geq \lambda_{i}/h_{ext}$) : alors $r_{2} +e \geq r_{2} \geq \lambda_{i}/h_{ext}$ pour tout $e \geq 0$, donc le crochet
est positif pour tout $e \geq 0$ : $f$ est **croissante** sur $[0,+\infty[$. $R_{th-eq}(e)$ croît de façon monotone :
toute épaisseur d'isolant ajoutée réduit le flux de pertes. $\Bigl[ \Bigr]$
— **Si** $\alpha < 1$ (c'est-à-dire $r_{2} < \lambda_{i}/h_{ext}$) : $f$ est d'abord **décroissante** sur $0, \frac{\lambda_{i}}{hext} - r_{2}$ (le crochet y
est négatif), puis **croissante** au-delà : $R_{th-eq}(e)$ présente un **minimum** en $e^{\star} = \frac{\lambda_{i}}{h_{ext}} - r_{2} > 0$.

$3$
$\alpha \geq 1$ **(croissance monotone)**
$\alpha < 1$ **(minimum en** $e^{\star}$**)**

$) 2$
$e(_{q}$
$-e$
$ht$
$R$
$1$

$0 e_{\star}$
$0 0.5 1 1.5 2 2.5 3 3.5 4$
$e$

**Figure 5** – Allure qualitative de $R_{th-eq}(e)$ dans les deux cas $\alpha \geq 1$ et $\alpha < 1$ (rayon critique
d'isolation).

$\square$

**Commentaire du correcteur.** Ce résultat est le classique « rayon critique d'isolation » de la
conduction thermique cylindrique : il faut le retrouver par le calcul (dérivée, signe) plutôt que le
citer de mémoire, car l'énoncé demande explicitement de « distinguer les deux cas », preuve qu'une
démonstration est attendue. L'erreur fréquente est d'oublier que $R_{th1}$ (constante) n'intervient pas
dans la dérivée par rapport à $e$ : elle ne fait que translater la courbe verticalement, sans changer la
position du minimum.

**Question 21**

**Rédaction.** D'après la question 20 :
— Si $\alpha \geq 1$ (rayon $r_{2}$ de la conduite déjà supérieur au rayon critique $\lambda_{i}/h_{ext}$), l'isolant est **toujours**
**utile** : toute épaisseur ajoutée, aussi fine soit-elle, réduit le flux de pertes thermiques. C'est la
situation attendue pour une conduite de diamètre usuel (quelques centimètres à quelques dizaines
de centimètres), le rapport $\lambda_{i}/h_{ext}$ étant typiquement de l'ordre du centimètre pour un isolant
usuel et une convection naturelle ou faiblement forcée.

— Si $\alpha < 1$ (conduite de petit rayon devant $\lambda_{i}/h_{ext}$), ajouter une **fine** couche d'isolant ( $e < e^{\star}$)
est **contre-productif** : l'augmentation de la surface d'échange externe (donc de la convection)
l'emporte sur l'effet isolant, et le flux de pertes augmente. Il faut alors une épaisseur suffisante
( $e > e^{\star}$) pour que l'isolant remplisse effectivement son rôle. Ce cas se rencontre typiquement
pour des conducteurs électriques de faible rayon.
$\square$

**Commentaire du correcteur.** La question demande une discussion, pas seulement la restitution du résultat mathématique : il faut relier explicitement le cas $\alpha < 1$ à une conséquence contreintuitive et concrète (ajouter de l'isolant peut aggraver les pertes) pour montrer que le résultat de
la question 20 est compris et non recopié mécaniquement.

**Question 22**

**Rédaction.** Au-delà du seul risque de réchauffement de l'oxygène liquide traité dans cette partie, la circulation d'oxygène liquide cryogénique ($-185^{\circ}$ C) dans une conduite embarquée expose à
plusieurs autres effets à surveiller :
— **Risque chimique majeur** : le dioxygène est un comburant puissant; tout contact de la conduite
ou de ses joints avec des huiles, graisses ou matériaux combustibles peut déclencher un incendie
voire une explosion, en particulier en cas de fuite.
— **Fragilisation des matériaux à basse température** : à $-185^{\circ}$ C, de nombreux matériaux
métalliques (notamment les aciers ferritiques) subissent une transition ductile-fragile et perdent
leur ténacité : le choix des matériaux de la conduite et de ses soudures doit tenir compte de ce
risque de rupture fragile.
— **Givrage et condensation externe** : la paroi externe très froide peut condenser puis solidifier
l'humidité de l'air ambiant, formant du givre qui alourdit la conduite, dégrade sa tenue mécanique
et peut masquer une fuite naissante.
— **Dilatation thermique différentielle** : le refroidissement de la conduite lors de la mise en froid
provoque une contraction du métal, source de contraintes mécaniques aux brides et supports si
elle n'est pas anticipée par des compensateurs de dilatation.
— **Changement d'état local** : un point chaud local (défaut d'isolation, frottement) peut provoquer un début de vaporisation dans la conduite, modifiant brutalement le régime d'écoulement
(apparition de bulles, cavitation) et les pertes de charge.
$\square$

**Commentaire du correcteur.** Question ouverte de culture scientifique et technique, sans calcul : la valeur d'une réponse tient à la variété des effets cités (chimique, mécanique, thermique)
plutôt qu'à l'approfondissement d'un seul point; il ne faut pas se limiter au risque déjà longuement
traité par le sujet (réchauffement, Q17-21).

**Mesure du débit dans la conduite d'oxygène liquide**

**Question 23**

**Rédaction.** L'écoulement étant stationnaire et le fluide incompressible, la conservation du débit
volumique entre la section $S$ (vitesse $u$) et la section $s$ (vitesse $v$) impose $Su = sv$, d'où

$v = \frac{S}{s} u$

$\square$

**Commentaire du correcteur.** Il s'agit d'une simple conservation de débit volumique pour un
fluide incompressible en écoulement permanent dans une conduite de section variable; le rétrécis-

sement de section impose une accélération du fluide ( $v > u$ puisque $S > s$), ce qui est le principe
même du tube de Venturi.

**Question 24**

**Rédaction.** Relation de Bernoulli (forme utilisée ici, pour un écoulement horizontal) : le long
d'une ligne de courant d'un écoulement stationnaire, incompressible, d'un fluide parfait (non visqueux), en l'absence d'échange de travail utile (pas de machine) entre deux points $A$ et $B$,

$P_{A} + \frac{1}{2}\rho u_{A}^{2} + \rho g z_{A} = P_{B} + \frac{1}{2}\rho u_{B}^{2} + \rho g z_{B}.$

Conditions d'application : écoulement **stationnaire** (permanent), fluide **parfait** (viscosité négligée,
pas de dissipation visqueuse), fluide **incompressible** ( $\rho$ constante), points $A$ et $B$ situés sur une
même **ligne de courant** (ou tube de courant de section suffisamment lentement variable), **aucun**
**échange de travail utile** avec l'extérieur entre $A$ et $B$ (pas de pompe ni de turbine insérée entre
les deux points de mesure).
Dans le débitmètre de Venturi, le dispositif est horizontal ( $z_{A} = z_{B}$), ce qui donne la forme
simplifiée :
$P_{A} + \frac{1}{2}\rho_{d} u^{2} = P_{B} + \frac{1}{2}\rho_{d} v^{2}$

$\square$

**Commentaire du correcteur.** Rappeler les hypothèses n'est pas une formalité : c'est ce qui
justifie, à la question 27, que le passage à un fluide réel (visqueux) invalide la relation et impose de
raisonner en termes de pertes de charge.

**Question 25**

**Stratégie.** Combiner la relation de Bernoulli (Q24) et la relation de continuité (Q23) pour
éliminer $v$ et isoler $u$.
**Rédaction.** D'après la question 24, $P_{A} - P_{B} = \frac{1}{2}\rho_{d}(v^{2} - u^{2})$. En substituant $v = \frac{S}{s}u$ (Q23) :

$P_{A} - P_{B} = \frac{1}{2}\rho_{d} u^{2} \Bigl(\bigl(\frac{S}{s}\bigr)^{2} - 1\Bigr) = \frac{1}{2}\rho_{d} u^{2} \frac{S^{2} - s^{2}}{s^{2}}.$

D'où
$\surd$
$u = \surd_{\frac{s}{S^{2} - s^{2}}} \frac{2(P_{A} - P_{B})}{\rho_{d}}$

$\square$
$\sqrt{S^{2} - s^{2}}$
**Comme u correcteur.** Le facteur $s/$ est parfois oublié au profit de la seule
$\frac{ntaire d}{2\Delta P/\rho_{d}}$
expression $\surd$ (qui correspond en réalité à la vitesse $v$ dans le col lorsque $s \ll S$, voir Q26) :
il faut bien répondre à la question posée, qui porte sur $u$ dans la section large, pas sur $v$ dans le col.

**Question 26**

**Stratégie.** Le débit massique se déduit de $u$ (Q25) via $D_{m} = \rho_{d} S u$; l'application numérique se
simplifie car $s \ll S$.

**Rédaction.**

$\sqrt{2\rho_{d}(P_{A} - P_{B})}\surd$
$D_{m} = \rho_{d} S u = \rho_{d} S \frac{s}{S^{2} - s^{2}} \frac{2(P_{A} - P_{B})}{\rho_{d}} = \surd_{\frac{S s}{S^{2} - s^{2}}}\surd .$

$D_{m} = \frac{S s}{S^{2} - s^{2}}\surd$
$\sqrt{2\rho_{d}(P_{A} - P_{B})}$

Application numérique, avec $\rho_{d} = 1100$ kg. $m^{-3}$, $P_{A} - P_{B} = 0,044$ bar $= 4400$ Pa, $S = 27$ c $m^{2} =$
$27\times10^{-4} m^{2}$, $s = 3$ c $m^{2} = 3\times10^{-4} m^{2}$ : le rapport $s/S = 1/9$ est petit, donc $S^{2} -s^{2} \approx S^{2}$ à mieux
que $1\%$ près, et $\sqrt{2\rho_{d}(P - P )} \sqrt{2 \times 1100 \times 4400}$
$D_{m} \approx s = 3 \times 10^{-4} .$
$6 \frac{A B}{9,68 \times 10^{6}} 3$
Or $2 \times 1100 \times 4400 = 9,68 \times 10$ , et $\surd \approx 3,11 \times 10$ , d'où

$D_{m} \approx 3 \times 10^{-4} \times 3,11 \times 10^{3} \approx 0,93$ kg. $s^{-1}.$

$D_{m} \approx 0,9$ kg. $s^{-1} \approx 1$ kg. $s^{-1}$

$\square$

**Commentaire du correcteur.** L'approximation $S^{2}-s^{2} \approx S^{2}$ est légitime ici (correction relative
de l'ordre de $(s/S)^{2} \approx 1\%$, négligeable devant l'incertitude de lecture des autres données) et permet
de mener le calcul sans calculatrice; elle doit néanmoins être justifiée explicitement (comparaison de
$s/S$ à $1$) plutôt qu'appliquée silencieusement, faute de quoi le « montrer que » implicite de l'énoncé
(« montrer que sa valeur est proche de $1$ kg. $s^{-1}$ ») n'est pas réellement montré.

**Question 27**

**Rédaction.** Si le fluide n'est plus parfait, la viscosité dissipe de l'énergie mécanique en chaleur :
ce dispositif peut alors entraîner deux types de pertes de charge.
— Des **pertes de charge régulières**, réparties le long des parois de la conduite (frottements
visqueux sur toute la longueur du convergent, du col et du divergent), d'autant plus importantes
que l'écoulement est turbulent.
— Des **pertes de charge singulières**, localisées principalement dans la partie **divergente** (sortie)
du Venturi : l'élargissement brutal de la section favorise le **décollement de la couche limite**
et la formation de tourbillons, qui dissipent de l'énergie mécanique. C'est pour limiter cet effet
que la partie divergente d'un Venturi réel est toujours conçue avec un angle d'ouverture faible.
Ces pertes de charge, non prises en compte par la relation de Bernoulli (Q24), rendent le débit réel
légèrement inférieur au débit théorique calculé en Q26; en pratique, on corrige ce dernier par un
coefficient de décharge $C_{d} < 1$, déterminé expérimentalement. $\square$

**Commentaire du correcteur.** Il faut distinguer les deux mécanismes physiques (frottement
pariétal réparti / décollement localisé) plutôt que de parler vaguement de « pertes par frottement » :
c'est cette distinction qui montre la compréhension du phénomène, au-delà de la simple récitation
du vocabulaire « pertes de charge ».

**Évolution de la température le long de la conduite**

**Question 28**

**Stratégie.** Écrire le premier principe industriel (Q5) sur une tranche élémentaire $[x,x+dx]$ de la
conduite, en exprimant le flux thermique élémentaire reçu par cette tranche à l'aide de la résistance
thermique locale, obtenue en répartissant $R_{th-eq}$ (donnée pour toute la longueur $L$) proportionnellement à la longueur de la tranche.
**Rédaction.** Une résistance thermique cylindrique en régime stationnaire est, à géométrie fixée,
**inversement proportionnelle à la longueur** du tronçon considéré (Q17) : puisque $R_{th-eq}$ est
la résistance thermique de la conduite entière de longueur $L$, la résistance thermique d'une tranche

de longueur $dx$ est $R_{th-eq} L/dx$ (plus la tranche est courte, plus sa résistance est grande). Le flux
thermique élémentaire reçu par la tranche de fluide, en provenance de l'air extérieur à $\theta_{e}$, est donc

$\delta\Phi(x) = \frac{\theta_{e} - \theta(x)}{R_{th-eq} L/dx} = \frac{\theta_{e} - \theta(x)}{R_{th-eq} L} dx.$

Le premier principe industriel (Q5), appliqué à la tranche de fluide en régime permanent, sans pièce
mobile ( $w_{utile} = 0$) et en négligeant énergie cinétique et pesanteur, s'écrit $D_{m} dh = \delta\Phi(x)$, soit, pour
un liquide incompressible ( $dh = c_{dio} d\theta$) :

$D_{m} c_{dio} d\theta = \frac{\theta_{e} - \theta(x)}{R_{th-eq} L} dx.$

$\frac{d\theta}{dx} + \frac{\theta(x)}{D_{m} c_{dio} R_{th-eq} L} = \frac{\theta_{e}}{D_{m} c_{dio} R_{th-eq} L}$

$\square$

**Commentaire du correcteur.** Le point délicat, souvent escamoté, est le passage de la résistance
globale $R_{th-eq}$ (donnée pour toute la conduite) à la résistance locale d'une tranche $dx$ : une résistance
thermique cylindrique variant en $1/L$, il faut la multiplier par $L/dx$, et non la diviser, pour l'exprimer
sur une tranche plus courte que $L$ — l'erreur de sens inverse conduirait à une équation différentielle
dimensionnellement fausse.

**Question 29**

**Stratégie.** Mettre l'équation différentielle de la question 28 sous la forme canonique $\frac{d\theta}{dx}+\frac{\theta}{\delta} = \frac{\theta_{e}}{\delta}$

pour identifier la longueur caractéristique $\delta$, puis vérifier son homogénéité et calculer sa valeur
numérique.
**Rédaction.** Par identification directe avec l'équation de la question 28 :

$\delta = D_{m} c_{dio} R_{th-eq} L$

Homogénéité : $[D_{m}] =$ kg. $s^{-1}$, $[c_{dio}] =$ J.k $g^{-1}.K^{-1}$, $[R_{th-eq}] =$ K. $W^{-1} =$ K.s. $J^{-1}$, $[L] =$ m. Le
produit des trois premiers facteurs est sans dimension :

kg. $s^{-1} \times$ J.k $g^{-1}.K^{-1} \times$ K.s. $J^{-1} = 1,$

donc $[\delta] =$ m : $\delta$ est bien homogène à une longueur.
Application numérique, avec $D_{m} = 1$ kg. $s^{-1}$ (valeur conservée de la question 26), $c_{dio} = 1,7\times10^{3}$
J.k $g^{-1}$. $K^{-1}$, $R_{th-eq} = 1,0$ K. $W^{-1}$, $L = 2$ m :

$\delta = 1 \times 1700 \times 1,0 \times 2 = 3400$ m$.$

$\delta \approx 3,4$ km
$\square$

**Commentaire du correcteur.** L'ordre de grandeur obtenu ( $\delta$ de l'ordre du kilomètre) doit
immédiatement être comparé à la longueur réelle de la conduite ( $L = 2$ m, soit environ mille sept
cents fois plus petite) : c'est cette comparaison, préparée dès cette question, qui fonde la conclusion
de la question 30.

**Question 30**

**Stratégie.** Résoudre l'équation différentielle linéaire du premier ordre à coefficients constants de
la question 28, avec la condition initiale $\theta(0) = \theta_{i}$, puis évaluer la variation de température sur la
longueur $L$ dans la limite $L \ll \delta$.
**Rédaction.** L'équation $\frac{d\theta}{dx} + \frac{\theta}{\delta} = \frac{\theta_{e}}{\delta}$ est linéaire, à coefficients constants, avec second membre

constant. Sa solution générale est la somme d'une solution particulière constante ( $\theta = \theta_{e}$) et de la
solution générale de l'équation homogène ( $\theta = K e^{-x/\delta}$) :

$\theta(x) = \theta_{e} + K e^{-x/\delta}.$

La condition initiale $\theta(0) = \theta_{i}$ donne $K = \theta_{i} - \theta_{e}$, d'où

$\theta(x) = \theta_{e} + (\theta_{i} - \theta_{e})e^{-x/\delta}.$

La variation de température sur la longueur $L$ de la conduite est donc

$\Delta\theta = \theta(L) - \theta_{i} = (\theta_{e} - \theta_{i})\Bigl(1 - e^{-L/\delta}\Bigr).$

$\Delta\theta = (\theta_{e} - \theta_{i})\Bigl(1 - e^{-L/\delta}\Bigr)$

$\theta_{e}$
$0$

)
$\circ$ C
(
$)$
$x( -100$
$\theta$

$x = L (\approx 6 \times 10^{-4} \delta)$
$-200$
$0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5$
$x/\delta$

**Figure 6** – Évolution de $\theta(x)$ sur plusieurs longueurs caractéristiques $\delta$ : la conduite réelle, de
longueur $L \approx 6 \times 10^{-4} \delta$, n'explore que la portion initiale, quasi rectiligne, de cette exponentielle.

Numériquement, $L/\delta = 2/3400 \approx 5,9\times10^{-4} \ll 1$ : on peut linéariser l'exponentielle, $1-e^{-L/\delta} \approx$
$L/\delta$, ce qui donne

$\Delta\theta \approx (\theta_{e} - \theta_{i}) \frac{L}{\delta} = \frac{\theta_{e} - \theta_{i}}{D_{m} c_{dio} R_{th-eq}} = \frac{20 - (-185)}{1 \times 1700 \times 1,0} = \frac{205}{1700} \approx 0,12^{\circ}$ C$.$

$\Delta\theta \approx 0,12^{\circ}$ C

Cette variation est négligeable quand $L \ll \delta$, c'est-à-dire lorsque le débit, la capacité thermique du
fluide et la résistance thermique de la conduite sont suffisamment grands devant sa longueur. C'est
très largement le cas ici : la variation de température sur toute la longueur de la conduite ( $0,12^{\circ}$ C)
est totalement négligeable devant l'écart total entre l'oxygène liquide et l'air extérieur ( $205^{\circ}$ C).

**Conclusion.** Les conduites du procédé MESMA sont donc correctement dimensionnées : la résistance thermique équivalente $R_{th-eq} = 1,0$ K. $W^{-1}$, obtenue par un isolant efficace, garantit que

l'oxygène liquide reste à une température quasiment uniforme et égale à sa température de stockage
cryogénique tout au long de son trajet vers le vaporisateur. Cela valide a posteriori l'hypothèse
simplificatrice faite en début de partie 2 (« on considérera que la température du fluide est la même
en tout point d'une même section droite », et plus généralement l'hypothèse d'une température $\theta_{i}$
uniforme utilisée dans l'étude de l'isolation, Q17 à Q21) : le réchauffement parasite le long de la
conduite est si faible qu'il ne remet pas en cause l'analyse conduite en supposant $\theta_{i}$ constante. $\square$

**Commentaire du correcteur.** La question demande explicitement de « conclure concernant les
conduites du procédé MESMA » : il ne suffit pas de calculer $\Delta\theta$, il faut relier ce résultat numérique
à la cohérence de la modélisation de l'ensemble de la partie 2 (l'hypothèse de température uniforme
posée dès l'introduction de la partie 2 n'était pas gratuite, elle est validée ici par le calcul). C'est ce
bouclage entre la fin et le début de la partie qui distingue une réponse complète d'un simple calcul
isolé.
