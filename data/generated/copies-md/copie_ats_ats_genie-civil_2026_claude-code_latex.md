# Corrigé — Épreuve de Génie civil

Concours ATS, session 2026 — filière ATS

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le contenu de l'épreuve, sur les règles de l'art du génie civil
et sur les pièges intrinsèques de la question, jamais sur une statistique ou une remarque de jury.
Certaines lectures graphiques (annexes 3, 5, 6, 8, 16, 17) sont par nature entachées d'une incertitude
de lecture : les valeurs retenues sont systématiquement justifiées et les écarts avec les valeurs «
recalées » que l'énoncé impose pour la suite sont signalés explicitement.

**Thème et fil directeur.** L'épreuve est une étude de cas complète, adossée à une opération réelle
— l'extension du campus ESTP de Cachan, bâtiment « La Fabrique ». Elle balaie, en cinq parties
indépendantes, les cinq métiers que doit maîtriser un technicien supérieur du bâtiment : (II) le
bilan thermique d'enveloppe, du degré-jour unifié jusqu'à la déperdition globale du bâtiment; (III)
la physique de la paroi, de la résistance thermique d'un mur multicouche à la diffusivité équivalente
identifiée sur un relevé expérimental, en passant par la résolution de l'équation de la chaleur en
régime stationnaire puis transitoire; (IV) la résistance des matériaux, avec la descente de charge
d'un plancher, le calcul d'une poutre continue hyperstatique par le théorème des trois moments, les
épures $M(x)$ et $V (x)$, la flèche par intégrale de Mohr, puis la vérification au flambement d'un poteau
selon l'Eurocode 2; (V) l'acoustique du bâtiment, avec la détermination normalisée du coefficient
d'absorption pondéré $\alpha_{w}$ (ISO 11654) et le temps de réverbération de Sabine; (VI) la géotechnique,
avec le dimensionnement d'une semelle superficielle à partir d'un sondage pressiométrique. Le fil
rouge est toujours le même : on ne calcule jamais pour calculer, on conclut sur une exigence (label
HQE, Eurocode, objectif réglementaire acoustique, coefficient de sécurité) et l'on tranche sur la
conformité du choix du bureau d'étude.

**Carte stratégique.** L'énoncé annonce que « toutes les parties peuvent être traitées de manière
indépendante »; c'est vrai entre parties, faux à l'intérieur d'une partie. Ordre de traitement conseillé
sur 5 h :
— **Commencer par la partie IV (Q.26 à Q.39)**, la plus rentable : les questions de cours Q.28,
vQe.r2r9o,uQill.é3e0,paQr.3l'5énàonQc.é3,8qsuei ftorauirtneintt $M$ en q $=$ ue$-$ lq $1$ u $2$ e $0$ s$,4$ l $8$ ignkeNs $\cdot$,metetla $p$ chaî $=$ ne $3$ Q $1$ .k3N1/ $\rightarrow$ m :Qm.3ê2m $\rightarrow$ e eQn.r3a3taenstt
$C Elu$
Q.26 et Q.27, on redémarre sans pénalité.
— **Enchaîner sur la partie II (Q.1 à Q.9)** : Q.1 est longue (remplissage du document réponse
$n^{o}$ 1, 12 colonnes) mais mécanique, et la valeur $DJU = 2500$ est imposée ensuite. Les questions
Q.3 à Q.9 forment une cascade d'applications numériques : une erreur en Q.3 se propage jusqu'à
Q.9, donc on vérifie l'homogénéité à chaque ligne.
— **Puis la partie VI (Q.47 à Q.50)**, courte (quatre questions) et bien payée : la seule difficulté
est la lecture du sondage SP18 à la bonne profondeur.
— **Puis la partie V (Q.40 à Q.46)**. La Q.42 est un exercice de méthode normalisée tout à fait
faisable, mais chronophage (trois itérations, deux documents réponses). Les Q.44, Q.45 et Q.46
sont indépendantes de la valeur exacte de $\alpha_{w}$ trouvée en Q.42 : il faut donc les traiter même si
la Q.42 n'aboutit pas.
— **Garder la partie III (Q.10 à Q.25) pour la fin** : c'est la plus longue et la plus technique
(16 questions, deux documents réponses graphiques, une équation aux dérivées partielles). Elle

est fortement chaînée : Q.11 fixe l'épaisseur de l'isolant, donc l'épaisseur totale $e_{mur} = 0,52$ m
qui sert ensuite en Q.17, Q.18, Q.22, Q.23 et Q.24. Rater Q.11 fait tomber huit questions.
— **Questions les plus coûteuses** : Q.1 (tableau 12 mois), Q.31–Q.32 (théorème des trois moments
puis épures), Q.42 (trois itérations ISO 11654), Q.17–Q.18 (deux tracés). **Questions les moins**
**chères** : Q.8, Q.10, Q.12, Q.13, Q.16, Q.19, Q.29, Q.35 à Q.38, Q.40, Q.41, Q.43, Q.47 — soit
**14 questions de cours pur sur 50**. Elles se rédigent en 45 minutes et représentent près de
30 % de l'épreuve : les sacrifier est la faute stratégique la plus coûteuse de ce sujet.
## Partie II — Étude thermique (Q.1 à Q.9)

**Question 1**

**Stratégie.** On lit sur l'annexe 3 les températures mensuelles $T_{max}$ et $T_{min}$ (normales 1991–2020),
on en déduit la température moyenne mensuelle $T_{m} = \frac{Tmax+T_{min}}{2}$, on compare à la température de
consigne $T_{s} = 18 \circ$ C, puis on cumule $\Delta T \times N_{jours}$ sur les seuls mois où $T_{m} < T_{s}$.

**Rédaction.** Hypothèses complémentaires retenues (à justifier explicitement, l'énoncé le
demande) :
— la méthode « météo » est appliquée au mois et non au jour : on remplace la somme des $DJU$
journaliers par $(T_{s} - T_{m}) \times N$ où $T_{m}$ est la moyenne mensuelle et $N$ le nombre de jours du
mois. C'est l'approximation imposée par le format de l'annexe 3, qui ne donne que des normales
mensuelles;
— année non bissextile : février compte 28 jours, total 365 jours;
— chauffage continu à $18 \circ$ C toute l'année (hypothèse de l'énoncé), donc on ne retient que le calcul
de déficits ; les mois où $T_{m} \geq 18 \circ$ C donnent $DJU = 0$ et ne sont pas comptés en climatisation.

Mois $T_{max} (^{\circ}$ C) $T_{min} (^{\circ}$ C) $T_{m} (^{\circ}$ C) $\Delta T = T_{s} - T_{m} N$ (j) DJU $(^{\circ}$ C $\cdot$ j)

Janvier 6,8 1,9 4,35 13,65 31 423,2
Février 8,0 1,8 4,90 13,10 28 366,8
Mars 11,9 3,9 7,90 10,10 31 313,1
Avril 15,4 6,0 10,70 7,30 30 219,0
Mai 18,8 9,4 14,10 3,90 31 120,9
Juin 22,1 12,5 17,30 0,70 30 21,0
Juillet 24,6 14,4 19,50 $-1,50$ 31 0
Août 24,6 14,2 19,40 $-1,40$ 31 0
Septembre 20,7 11,3 16,00 2,00 30 60,0
Octobre 15,8 8,5 12,15 5,85 31 181,4
Novembre 10,4 4,8 7,60 10,40 30 312,0
Décembre 7,2 2,4 4,80 13,20 31 409,2
**TOTAL DJU chauffage 2426,5**

$2.3 2.$
$24 8 90$
)r $._{66} 4$
u $400 3 1_{.}$
$\cdot$ oj $3_{13} 2_{13}$
$\circ$ C
( $9$
le $1_{2} 4_{.1}$
usn $200 9_{.0} 8^{1}$
e $2_{1}$
m
U $0_{6}$
J $1_{2}$
D $0 0$
$0$
J F M A Mai Jn Jl Ao S O N D
Mois

Juillet et août sont les deux seuls mois pour lesquels $T_{m} > T_{s}$ : ils ne contribuent pas au besoin
de chauffage. On obtient donc, sur l'année complète,

$DJU_{chauffage} = \sum_{mois}(T_{s} - T_{m})^{+} N \simeq 2427 \circ C \cdot jours$

$\square$

L'énoncé retient pour la suite $DJU = 2500 \circ$ C $\cdot$ jours, valeur cohérente avec ce calcul (écart de
$3 \%$), l'écart s'expliquant par le passage de la moyenne journalière à la moyenne mensuelle : le calcul
mensuel « écrase » les journées froides des mois de mi-saison et sous-estime légèrement le cumul.
**Commentaire du correcteur.** Trois pièges. Premier : oublier de tester le signe mois par
mois et sommer des DJU négatifs en juillet-août — on obtiendrait $2424$ au lieu de $2427$, l'erreur
est petite ici mais la faute de méthode est lourde, car le DJU est par construction une somme de
déficits et ne peut pas se compenser. Deuxième : confondre les DJU de chauffage et de climatisation;
l'énoncé donne les deux définitions, mais la question ne demande que le chauffage. Troisième : ne pas
expliciter les hypothèses complémentaires, alors que l'énoncé les réclame nommément (« justifierons
les éventuelles hypothèses complémentaires ») — l'approximation « moyenne mensuelle au lieu de
moyenne journalière » et le nombre de jours de février sont exactement ce qui est attendu. Une
réponse qui donne le bon total sans dire d'où viennent les 365 jours est incomplète.

**Question 2**

**Stratégie.** On écrit les dimensions de chaque grandeur, on forme le produit $U_{p} S DJU$, on
cWonhstàakteWqhu.'il manque le facteur de conversion jour $\rightarrow$ heure et le facteur $10^{-3}$ pour passer de

**Rédaction.** Dimensions des trois grandeurs :

$[U_{p}] = W \cdot m^{-2} \cdot K^{-1}, [S] = m^{2}, [DJU] = K \cdot jour.$

Le produit donne

$[U_{p} S DJU] = W \cdot m^{-2} \cdot K^{-1} \times m^{2} \times K \cdot jour = W \cdot jour.$

Une puissance multipliée par une durée est bien une énergie, mais exprimée en $W \cdot jour$. Pour l'obtenir
en $kWh$, il faut convertir le jour en heures ( $1$ jour $= 24 h$) et le watt en kilowatt ( $1 W = 10^{-3} kW$) :

$1 W \cdot jour = \frac{24}{1000} kWh.$

D'où la relation homogène cherchée :

$E_{consommée} (kWh/an) = \frac{24}{1000} U_{p} (W m^{-2}K^{-1}) \times S (m^{2}) \times DJU(^{\circ}C \cdot jours)$

$\square$

Interprétation physique : $U_{p} S$ est le coefficient de déperdition de l'enveloppe en $W/K$; multiplié
par l'écart de température et intégré sur le temps de chauffe, il donne l'énergie que le système de
chauffage doit fournir pour compenser les pertes. Le DJU est précisément cette intégrale $\int (T_{s} -$
$T_{ext})^{+} dt$ exprimée en K $\cdot$ jour.

**Commentaire du correcteur.** L'erreur quasi systématique est l'oubli du facteur 24 : on écrit
$E = U_{p}S DJU/1000$ et l'on annonce $8000$ kWh/an au lieu de $192000$ — un facteur 24 sur une
facture de chauffage. La question dit explicitement « il faudra veiller à respecter l'homogénéité de
la relation » : c'est un avertissement, pas une formule de politesse. Ce qui distingue une réponse
complète : écrire les crochets de dimension, faire apparaître $W \cdot jour$, puis convertir — et non sortir
la formule de mémoire.

**Question 3**

**Stratégie.** Application numérique directe de la relation établie en Q.2.
**Rédaction.** Avec $U_{p} = 0,5 W m^{-2}K^{-1}$, $S = 6400 m^{2}$ et $DJU = 2500 \circ$ C $\cdot$ jours :

$E = \frac{24}{1000} \times 0,5 \times 6400 \times 2500 = \frac{24 \times 8000000}{1000} = 192000 kWh/an.$

$E_{consommée} = 1,92 \times 10^{5} kWh/an = 192 MWh/an$

$\square$

Ordre de grandeur de contrôle : rapporté aux $8920 m^{2}$ de surface utile de l'opération, cela ferait
$21,5 kWh/(m^{2} \cdot an)$ pour le seul poste « parois opaques », ce qui est cohérent avec un bâtiment neuf
performant visant HQE « Excellent » (un bâtiment RT 2012 tourne autour de $50 kWh_{ep}/(m^{2} \cdot an)$
tous usages confondus).
**Commentaire du correcteur.** Question de pure application : la seule façon de la perdre est
d'avoir raté la Q.2. Ce qui distingue une réponse complète, c'est le contrôle d'ordre de grandeur :
un candidat qui annonce $8000$ kWh/an pour chauffer $8920 m^{2}$ (soit moins qu'un appartement) et
ne réagit pas montre qu'il n'a aucun sens physique des chiffres qu'il manipule.

**Question 4**

**Stratégie.** L'énergie est proportionnelle à $U_{p}$ : le gain relatif est immédiat. On repasse ensuite
en euros.
**Rédaction.** Pour $U_{p}^{\prime} = 0,4 W m^{-2}K^{-1}$ :

$E^{\prime} = \frac{24}{1000} \times 0,4 \times 6400 \times 2500 = 153600 kWh/an.$

Le gain énergétique est donc

$\Delta E = E - E^{\prime} = 192000 - 153600 = 38400 kWh/an,$

soit une réduction relative $\Delta E/E = 1 - \frac{0,4}{0,5} = 20 \%$ (cohérent : $E \propto U_{p}$). Au prix de $0,19$ £$/kWh$ :

$\Delta C = 38400 \times 0,19 = 7296$ £$/an.$

$\Delta E = 38400 kWh/an$ soit $\Delta C \simeq 7300$ £$/an (-20 \%)$

$\square$

**Commentaire du correcteur.** Deux réflexes attendus. D'abord la proportionnalité : inutile de
refaire tout le calcul, $\Delta E/E = \Delta U_{p}/U_{p} = 20 \%$ suffit et sécurise le résultat. Ensuite le commentaire
de l'ingénieur : $7300$ £/an d'économie doit être mise en regard du surcoût d'isolation — c'est le
calcul de temps de retour qui décide en phase APD. L'erreur classique est l'inversion du sens : un
$U_{p}$ plus faible signifie une paroi plus isolante, donc une consommation plus faible; annoncer un «
gain » négatif révèle une confusion entre coefficient de transmission et résistance thermique.

**Question 5**

**Stratégie.** La déperdition moyenne est une puissance : on divise l'énergie annuelle par la
durée sur laquelle elle est dissipée. L'énoncé impose l'hypothèse d'homogénéité sur l'année, donc
$8760$ heures.
**Rédaction.** L'hypothèse « déperditions homogènes sur les différents jours de l'année » signifie
que la puissance perdue est constante et vaut la moyenne annuelle :

$D_{tot_bât_opaque} = \frac{E}{\Delta t} = \frac{192000 kWh}{365 \times 24 h} = \frac{192000}{8760} = 21,92 kW.$

$D_{tot_bât_opaque} \simeq 21,9 kW$

$\square$

Vérification directe sans passer par l'énergie : le flux instantané serait $U_{p} S \Delta T = 0,5 \times 6400 \times$
$\Delta T = 3200\Delta T$ W, et $21920/3200 = 6,85 K$ : la déperdition moyenne annuelle correspond à un
écart intérieur/extérieur moyen de $6,9 \circ$ C, ce qui est exactement $DJU/365 = 2500/365 = 6,85$. Les
deux voies concordent.
**Commentaire du correcteur.** Le piège est la durée de division. Beaucoup divisent par la seule
saison de chauffe ( $\sim 5000$ h), ce qui donne $38$ kW : c'est défendable physiquement mais contredit
l'hypothèse explicite de l'énoncé (« homogènes sur les différents jours de l'année »). Ici le sujet
pimarpodsees $8$ h $7$ e $6$ u $0$ rehs,; pilafsapuatrlededsirjeo.uSresc—onddipvoisinert p: alar c3o6h5édreonncneerdaeist u5n26it,éusnkWnohm $\rightarrow$ brekWsanssesfiagintiefincadtiivonis.ant

**Question 6**

**Stratégie.** Application littérale de la formule fournie, laboratoire par laboratoire; on commence
par contrôler l'homogénéité de la constante $0,34$.
**Rédaction.** Contrôle d'homogénéité. Avec $[0,34] = WhK^{-1}m^{-3}$, $[Q_{ventilation}] = m^{3} h^{-1}m^{-2}$,
$[S_{i}] = m^{2}$ et $[\Delta T] = K$ :
$\frac{Wh}{K \cdot m^{3}} \times \frac{m^{3}}{h \cdot m^{2}} \times m^{2} \times K = W \checkmark$

La constante $0,34 Wh/(Km^{3})$ n'est autre que $\rho_{air}c_{p,air}$ exprimé par heure : $1,2 kg/m^{3} \times$
$1006 J/(kg K) = 1207 J/(Km^{3}) = 0,335 Wh/(Km^{3})$.
Application. $0,34 \times Q_{vent} = 0,34 \times 1,7 = 0,578 W/(Km^{2})$, puis $\times\Delta T = \times6 K$ :

Local $S_{i}$ ( $m^{2}$) $0,34QS_{i}$ (W/K) $DP_{vent}$ (W)

Lab\_1 — Labo de recherche 285,4 164,96 989,8
Lab\_2 — Espace expérimental 347,5 200,86 1205,1
Lab\_3 — Labo hydraulique 281,8 162,88 977,3

**Total laboratoires 914,7 528,70 3172,2**

$DP_{vent,1} = 990 W, DP_{vent,2} = 1205 W, DP_{vent,3} = 977 W =\Rightarrow D_{tot_lab_renouv} = 3,17 kW$

$\square$

**Commentaire du correcteur.** Le débit est donné surfacique ( $m^{3}/(h \cdot m^{2})$) : il faut le multiplier
par la surface du local pour obtenir un débit en $m^{3}/h$. L'erreur classique est de traiter $Q_{ventilation}$
comme un débit déjà global et d'oublier $S_{i}$, ou au contraire de multiplier deux fois par la surface.
Le contrôle d'homogénéité, fait avant l'application numérique, élimine les deux fautes en trois lignes
— et c'est aussi lui qui révèle que $0,34$ est la capacité thermique volumique de l'air, ce qu'un bon
candidat mentionne.

**Question 7**

**Stratégie.** Simple règle de trois : les trois laboratoires représentent $6 \%$ du poste « renouvellement d'air » du bâtiment entier.
**Rédaction.** Par hypothèse de l'énoncé, $D_{tot_lab_renouvellement} = 0,06 \times D_{tot_bât_renouvellement}$,
d'où
$D_{tot_bât_renouvellement} = \frac{3172,2}{0,06} = 52870 W.$

$D_{tot_bât_renouvellement} \simeq 52,9 kW$

$\square$

**Remarque.** Ce poste est plus de deux fois supérieur aux déperditions par parois opaques ( $21,9$ kW) :
c'est le résultat marquant de la partie. Sur un bâtiment très isolé, le renouvellement d'air devient le
premier poste de déperdition — d'où l'intérêt d'une ventilation double flux à récupération de chaleur,
exigée par les référentiels HQE « Excellent » et BREEAM « Very Good » visés par l'opération.

**Commentaire du correcteur.** L'unique piège est le sens de la division : les laboratoires sont
6 % du total, donc on divise par $0,06$ (on multiplie par $16,7$). Multiplier par $0,06$ donnerait $190$ W,
valeur absurde à l'échelle d'un bâtiment de $8920 m^{2}$. Ce qui distingue une réponse complète : le
commentaire comparatif avec la Q.5, qui montre que le candidat lit ses résultats au lieu de les
empiler.

**Question 8**

**Stratégie.** Question de cours en trois temps : définir le phénomène, énoncer la classification en
deux familles, illustrer chacune par un exemple de chantier.
**Rédaction.** Définition. Un pont thermique est une zone ponctuelle ou linéaire de l'enveloppe où
la résistance thermique est localement plus faible que dans la partie courante de la paroi, du fait d'une
rupture ou d'un contournement de la couche isolante, ou d'un changement de géométrie. Le flux de
chaleur, qui suit toujours le chemin de moindre résistance, s'y concentre : la densité de flux locale
y est très supérieure à celle de la paroi courante. Conséquences : surconsommation de chauffage,
abaissement de la température de surface intérieure, donc risque de condensation superficielle et de
développement de moisissures.
Les deux familles.
1. **Les ponts thermiques linéiques**, dits « de liaison », caractérisés par un coefficient $\psi$ en
$W/(m \cdot K)$ multiplié par le linéaire concerné. Ils naissent au raccordement de deux parois.
Exemple : la liaison plancher intermédiaire / façade en isolation thermique par l'intérieur — la
dalle en béton armé traverse l'isolant sur toute la longueur de la façade et forme une « ailette »
qui évacue la chaleur vers l'extérieur. Autres exemples courants : liaison mur / refend, acrotère
de toiture-terrasse, plancher bas sur terre-plein.

2. **Les ponts thermiques ponctuels**, dits « intégrés » ou « structurels », caractérisés par un
coefficient $\chi$ en $W/K$ multiplié par le nombre de points. Ils naissent d'un élément traversant
localement l'isolant. Exemple : les fixations métalliques d'un bardage rapporté ou d'une isolation
thermique par l'extérieur (chevilles, équerres de fixation), qui percent l'isolant tous les 50 cm
environ; également les pattes de balcon, les traversées de gaines, les ancrages de garde-corps.
PT linéiques ( $\psi$, W/m/K, liaisons) et PT ponctuels ( $\chi$, W/K, éléments traversants)
$\square$

$e^{xt.} \frac{t}{o a}^{n}$ **n** $i^{nt.} e^{xt.} n_{o} i^{nt.}$
$\frac{té lo}{i}$ **b s** $\frac{tn}{lo}\frac{té}{si}^{a}$ **b**

**dalle BA**
**flux concentré**

**fixations**

**PT linéique (** $\psi$**) PT ponctuel (** $\chi$**)**

**Commentaire du correcteur.** L'erreur la plus fréquente est de proposer comme « deux types
» : « ponts thermiques de liaison » et « ponts thermiques de structure », ce qui est une redite
de la même famille linéique. La bonne partition est linéique / ponctuel, justifiée par la grandeur
qui les caractérise ( $\psi$ en W/(m $\cdot$ K) contre $\chi$ en W/K) — citer les unités est ce qui prouve que
la classification est comprise et non récitée. Second attendu : la question dit « après avoir défini
le phénomène physique en question »; commencer directement par les exemples coûte la moitié
des points. Enfin, mentionner la conséquence sanitaire (condensation, moisissures) et pas seulement
énergétique distingue une bonne copie.

**Question 9**

**Stratégie.** Les quatre postes se somment. Comme le poste « ponts thermiques » est défini en
pourcentage du total, l'équation est implicite : on l'isole.
**Rédaction.** Bilan des quatre postes :

$D_{tot_bât} = D_{opaque} + D_{renouv} + D_{vitrées} + D_{PT}.$

Avec les données : $D_{opaque} = 21,92$ kW (Q.5), $D_{renouv} = 52,87$ kW (Q.7), $D_{vitrées} = D_{opaque} =$
$21,92$ kW (« du même ordre de grandeur, représentent autant ») et $D_{PT} = 0,10D_{tot_bât}$ :

$D_{tot_bât} = 21,92 + 52,87 + 21,92 + 0,10D_{tot_bât} =\Rightarrow 0,90D_{tot_bât} = 96,71 kW,$

$D_{tot_bât} = \frac{96,71}{0,90} = 107,5 kW, D_{PT} = 0,10 \times 107,5 = 10,7 kW.$

$D_{tot_bât} \simeq 107,5 kW ($ dont $D_{PT} \simeq 10,7 kW)$

$\square$

Poste de déperdition Puissance moyenne (kW) Part du total
Parois opaques 21,9 20,4 %
Renouvellement d'air 52,9 49,2 %
Parois vitrées 21,9 20,4 %
Ponts thermiques 10,7 10,0 %
**Total bâtiment 107,5 100 %**

Lecture : la moitié des déperditions provient du renouvellement d'air, ce qui oriente clairement
le levier d'optimisation (double flux avec échangeur à haut rendement), et seulement $10 \%$ des ponts
thermiques — valeur usuelle pour une construction neuve traitée correctement, contre $25$ à $30 \%$ sur
un bâtiment ancien en isolation par l'intérieur.
**Commentaire du correcteur.** Le piège est l'équation implicite : $D_{PT}$ est défini comme $10 \%$
du total, pas $10 \%$ des trois autres postes. Écrire $D_{tot} = 96,71 \times 1,10 = 106,4$ kW est faux (on
obtiendrait un poste PT valant $9,1 \%$ du total et non $10 \%$); il faut résoudre $0,9D = 96,71$. L'écart
est faible en valeur ( $1 \%$) mais la faute de raisonnement est visible et sanctionnée. Second attendu :
ne pas oublier le poste « parois vitrées », que l'énoncé glisse au fil du texte sans lui consacrer de
question — le relever prouve une lecture attentive.
## Partie III — Étude d'une paroi opaque (Q.10 à Q.25)

Le mur étudié est le **MEXT10 — Pavillon Nord R+1**, dont la composition est donnée en
annexe 4, avec l'exigence $R > 5 m^{2} K/W$ :

Composante (de l'extérieur vers l'intérieur) $e$ (cm) $\lambda$ (W/(m $\cdot$ K)) $R_{i} = e/\lambda$ ( $m^{2}$ K/W)

Brique pleine 15 1 0,150
Lame d'air 2 0,025 0,800
Laine de roche $e_{iso}$ 0,036 $e_{iso}/0,036$
Béton plein armé 20 2,5 0,080

**Question 10**

**Stratégie.** Question de cours : les trois modes d'échange sont conduction, convection et rayonnement; l'énoncé retire le rayonnement, il reste conduction et convection. Pour chacun : principe
physique, loi, unités de tous les termes.

**Rédaction.**
1. La conduction. Transfert de chaleur au sein d'un milieu matériel immobile (solide, ou fluide
au repos), de proche en proche, par agitation moléculaire et — dans les métaux — par les électrons
libres : les particules de la zone chaude, plus agitées, transmettent leur énergie cinétique à leurs
voisines sans transport de matière. Elle est gouvernée par la **loi de Fourier** :
$\vec{\varphi} = -\lambda-g-ra\rightarrow dT$ soit, à une dimension, $\varphi = -\lambda\frac{dT}{dx},$

avec $\varphi$ la densité de flux thermique en $W \cdot m^{-2}$, $\lambda$ la conductivité thermique du matériau en
$W \cdot m^{-1} \cdot K^{-1}$, $dT/dx$ le gradient de température en $K \cdot m^{-1}$. Le flux total à travers une surface $S$
vaut $\Phi = \varphi S$ en $W$.
2. La convection. Transfert de chaleur entre une paroi solide et un fluide en mouvement : le
fluide au contact de la paroi se réchauffe (ou se refroidit), sa masse volumique change, il est mis
en mouvement — convection naturelle — ou il est mis en mouvement par un dispositif mécanique
(ventilateur, pompe) — convection forcée. Il y a donc, contrairement à la conduction, transport de
matière. Elle est gouvernée par la **loi de Newton** :

$\varphi = h(T_{paroi} - T_{fluide}),$

avec $\varphi$ la densité de flux en $W \cdot m^{-2}$, $h$ le coefficient d'échange convectif (ou coefficient de film) en
$W \cdot m^{-2} \cdot K^{-1}$, et les températures en $K$ (ou $\circ$ C, seul l'écart intervenant). En bâtiment, on utilise
plutôt les résistances superficielles $R = 1/h \simeq 0,13 m^{2}K/W$ et $R = 1/h \simeq 0,04 m^{2}K/W$.
$\frac{si i se e}{--\rightarrow}$

Conduction : $\vec{\varphi} = -\lambda gradT$ Convection : $\varphi = h\Delta T$
$\square$

$\varphi = -\lambda dT/dx \varphi = h(Tp - T_{f})$
$T1 T2 < T1$
fluide en mouvement

ior
solide ap

**conduction convection**

**Commentaire du correcteur.** La question demande trois choses par mode : le principe physique, la loi, et les unités de chacun des termes. Une réponse qui se contente de « conduction : loi de
Fourier; convection : loi de Newton » récolte le tiers des points. L'erreur de fond la plus fréquente :
présenter la convection comme « la conduction dans un fluide » — non, ce qui la caractérise est le
transport de matière, absent en conduction. Second attendu : préciser que $h$ n'est pas une propriété
du fluide seul mais du couple paroi/écoulement (il dépend de la vitesse, de la géométrie, du régime),
contrairement à $\lambda$ qui est bien une propriété du matériau.

**Question 11**

**Stratégie.** Les couches sont en série : les résistances thermiques s'ajoutent. On écrit $R_{tot} > 5$,
on isole $e_{iso}$, on arrondit à l'entier supérieur en cm.
**Rédaction.** Les résistances superficielles étant négligées, la résistance thermique surfacique du
mur est la somme des résistances de couches en série :

$R_{tot} = \sum_{i} \frac{e_{i}}{\lambda_{i}} = \frac{0,15}{1} + \frac{0,02}{0,025} + \frac{e_{iso}}{0,036} + \frac{0,20}{2,5} = 0,150 + 0,800 + \frac{e_{iso}}{0,036} + 0,080.$

b $\{_{r}\}_{iq}\{_{u}\}_{e} l_{a}\{_{me}\}\{_{d'a}\}_{ir} l_{ain}\{_{e d}\}_{e}\{_{r}\}_{oche} \{_{bé}\}_{t}\{_{on}\}$

Soit $R_{tot} = 1,030 + \frac{e_{iso}}{0,036}$. L'exigence du cahier des charges pour le MEXT10 est $R > 5 m^{2}K/W$ :

$1,030 + \frac{e_{iso}}{0,036} > 5 \Leftarrow\Rightarrow e_{iso} > 0,036 \times 3,970 = 0,1429 m = 14,29 cm.$

En retenant une valeur entière en centimètres, $e_{iso} = 15 cm$, ce qui donne

$R_{tot} = 1,030 + \frac{0,15}{0,036} = 1,030 + 4,167 = 5,197 m^{2}K/W > 5 \checkmark$

$e_{iso} = 15 cm =\Rightarrow R_{tot} = 5,20 m^{2}K/W, e_{mur} = 15 + 2 + 15 + 20 = 52 cm$

$\square$

On retiendra pour toute la suite $e_{mur} = 0,52 m$ et le coefficient de transmission surfacique
$U = 1/R_{tot} = 0,192 W m^{-2}K^{-1}$.

**ext. 51 0 int.**
**5 eh 2é**
$-5^{\circ}$ **C 1e 2 co mr** $19^{\circ}$ **C**
**uq ri re a**
**i a**
$\frac{r d no}{ni 2 éb}^{b e t}$
$\varphi = 4,$ **a** $62$ **W/m**
$\frac{l}{emur = 52 cm}$

**brique air laine béton**
**0.150 0.800 4.167 0.080**

$R$ **tot** $= \sum R_{i} = 5,197 m^{2}$ **K/W (résistances en série)**

**Commentaire du correcteur.** Trois pièges. Le premier est l'oubli d'une couche, typiquement
la lame d'air, qui pèse pourtant $0,80 m^{2}K/W$ — soit 15 % de l'exigence : la négliger conduirait à
$e_{iso} = 18 cm$, donc à un surcoût inutile. Le deuxième est le sens de l'arrondi : l'exigence est une
borne inférieure sur $R$, donc une borne inférieure sur $e$; on arrondit à $15 cm$ (au-dessus) et surtout
pas à $14 cm$, qui donnerait $R = 4,92 < 5$. Le troisième est la confusion de colonne dans l'annexe 4 :
le tableau des exigences liste MEXT09 ( $> 4$), MEXT10 ( $> 5$), MEXT11 ( $> 10$) et MEXT13 ( $> 6$);
le mur étudié est le MEXT10, donc l'exigence est $R > 5$ et non $R > 10$.

**Question 12**

**Stratégie.** Regarder le sens de variation de $R$ avec $e$ et le sens de l'inégalité du cahier des
charges.
**Rédaction.** $R_{tot}(e_{iso}) = 1,030+e_{iso}/0,036$ est une fonction strictement croissante de $e_{iso}$. L'exigence est $R_{tot} > 5$, c'est-à-dire $e_{iso} > 14,29 cm$ : elle définit une demi-droite ouverte vers le haut.
L'épaisseur trouvée est donc une **épaisseur minimale** : toute épaisseur supérieure satisfait a fortiori
l'exigence thermique.

$e_{iso} = 15 cm$ est une épaisseur minimale : $R \nearrow$ avec $e_{iso},$ et le CCTP impose $R > 5$
$\square$

Il faut cependant préciser que ce minimum thermique se heurte à des maxima d'une autre nature,
qui ne sont pas exprimés en $R$ : l'épaisseur totale du mur consomme de la surface utile (à emprise
foncière constante, $+5 cm$ d'isolant sur tout le pourtour d'un bâtiment coûte plusieurs $m^{2}$ de SU),
elle est limitée par la largeur des appuis de baies, par le coût, et par la loi des rendements décroissants
(passer de 15 à 20 cm ne gagne que $1,4 m^{2}K/W$ sur $5,2$, soit une réduction de déperdition de $21 \%$
pour $33 \%$ de matière en plus).
**Commentaire du correcteur.** La réponse attendue tient en une ligne (« minimale, car $R$ croît
avec $e$ »), mais la justification par le sens de variation est indispensable : répondre « minimale »
sans dire pourquoi, c'est répondre au hasard sur une question binaire. Ce qui distingue une bonne
copie : ajouter que le minimum thermique n'est pas le seul critère, et citer au moins une contrainte
antagoniste (surface utile, coût, épaisseur d'appui). Attention à ne pas répondre « maximale » sous
prétexte que l'on cherche le moins d'isolant possible : c'est confondre l'optimum économique avec la
borne réglementaire.

**Question 13**

**Stratégie.** Trois angles à couvrir : thermique, hygrométrique, constructif.
**Rédaction.** La lame d'air de 2 cm présente $R = 0,02/0,025 = 0,80 m^{2}K/W$, soit à elle seule
autant que 2,9 cm de laine de roche et cinq fois plus que les 15 cm de brique. Ses rôles :

— **thermique** : l'air immobile est un excellent isolant ( $\lambda \simeq 0,025 W/(mK)$, du même ordre que les
meilleurs isolants) car il ne conduit presque pas; c'est d'ailleurs le principe de tous les isolants
fibreux ou alvéolaires, qui ne font qu'emprisonner de l'air;
— **hygrométrique** — le rôle décisif en façade : la lame d'air, faiblement ventilée sur l'extérieur,
assure le drainage de l'eau de pluie qui traverse le parement de brique et son évacuation vers
l'extérieur, ainsi que l'évacuation de la vapeur d'eau migrant de l'intérieur; elle constitue une coupure de capillarité qui empêche l'humidité de gagner l'isolant. Un isolant humide perd l'essentiel
de son pouvoir isolant (l'eau a $\lambda \simeq 0,6$, soit 17 fois celui de la laine de roche);
— **constructif** : elle absorbe les tolérances de pose et les mouvements différentiels entre le parement
et le mur porteur, et loge les attaches.

Isolation thermique complémentaire $(R = 0,80 m^{2}K/W)$

$+$ drainage / coupure capillaire protégeant l'isolant

$\square$

**Commentaire du correcteur.** Une réponse purement thermique (« ça isole ») n'est qu'à moitié
juste : sur un mur extérieur, la fonction première d'une lame d'air derrière un parement est hydrique.
Le point qui distingue vraiment : signaler que la performance thermique annoncée n'est acquise que
si la lame reste non ventilée ou faiblement ventilée — une lame fortement ventilée voit sa résistance
chuter à presque zéro, et l'on ne compte alors ni sa résistance ni celle du parement extérieur. Un
candidat qui écrit cette nuance montre qu'il connaît la règle de calcul et pas seulement l'ordre de
grandeur.

**Question 14**

**Stratégie.** Régime stationnaire $\Rightarrow \partial T_{s}/\partial t = 0$; paroi plane $\Rightarrow$ problème unidimensionnel.
L'équation de Fourier dégénère en $T_{s}^{\prime\prime}(x) = 0$, que l'on intègre deux fois et que l'on referme par
les conditions aux limites.
**Rédaction.** Hypothèses. (i) Paroi plane, d'extension latérale grande devant son épaisseur : les
températures ne dépendent que de $x$, direction normale à la paroi; $\partial T/\partial y = \partial T/\partial z = 0$, donc
$2 2$
$\nabla T_{s} = \frac{d T_{s}}{dx^{2}}$. (ii) Régime stationnaire : par définition $\frac{\partial T_{s}}{\partial t} = 0$. (iii) Pas de source interne.

L'équation de la chaleur $\frac{\partial T_{s}}{\partial t} = \alpha\nabla^{2}T_{s}$ devient alors

$2 2$
$0 = \alpha \frac{d T_{s}}{dx^{2}}$ et comme $\alpha /= 0, \frac{d T_{s}}{dx^{2}} = 0.$

Une première intégration donne $\frac{dT_{s}}{dx} = A$ (constante), une seconde $T_{s}(x) = Ax + B$ : le profil de

température est affine dans une couche homogène.
Conditions aux limites — on oriente $x$ de l'extérieur ( $x = 0$) vers l'intérieur ( $x = e$) :

$T_{int} - T_{ext}$
$T_{s}(0) = T_{ext} \Rightarrow B = T_{ext}; T_{s}(e) = T_{int} \Rightarrow Ae + T_{ext} = T_{int} \Rightarrow A = .$
$e$
$T_{s}(x) = T_{ext} + \bigl(T_{int} - T_{ext}\bigr)\frac{x}{e}, x \in [0,e]$

$\square$

**Commentaire du correcteur.** L'énoncé demande de « justifier pas à pas » : les trois hypothèses
(1D, stationnaire, sans source) doivent être écrites avant de simplifier le laplacien, sans quoi la
réponse ressemble à un résultat récité. Deux erreurs classiques : écrire $\nabla^{2}T = \partial^{2}T/\partial x^{2} +\partial^{2}T/\partial y^{2} +$
$\partial^{2}T/\partial z^{2}$ et « oublier » les deux derniers termes sans dire pourquoi; et surtout croire que $\alpha = 0$ en
régime stationnaire — c'est $\partial T/\partial t$ qui est nul, la diffusivité reste une propriété du matériau. Enfin,
il faut annoncer l'orientation de l'axe $x$ : le signe de tous les résultats ultérieurs en dépend.

**Question 15**

**Stratégie.** Injecter le profil affine de la Q.14 dans la loi de Fourier; puis faire apparaître la
résistance thermique.
**Rédaction.** L'énoncé écrit la loi de Fourier $\vec{\varphi} = -\lambda-g-ra\rightarrow dT$. En géométrie plane 1D, $-g-ra\rightarrow dT =$

$\frac{dT_{s}}{dx} \vec{u}_{x}$, donc

$\varphi = -\lambda \frac{dT_{s}}{dx}.$

$T_{int} - T_{ext}$
Or la Q.14 donne $\frac{dT_{s}}{dx} =$ (constante dans l'épaisseur), d'où
$e$

$\varphi = -\lambda T^{int} -e T^{ext} = \frac{\lambda}{e}\bigl(T_{ext} - T_{int}\bigr).$

Comme $T_{int} > T_{ext}$, $\varphi < 0$ : le flux est dirigé selon $-\vec{u}_{x}$, c'est-à-dire de l'intérieur vers l'extérieur
— le bâtiment perd de la chaleur, ce qui est bien le sens physique attendu en hiver. En module, en
faisant apparaître la résistance thermique surfacique $R = e/\lambda$ :

$\vert\varphi\vert = \frac{\lambda}{e} \bigl(T_{int} - T_{ext}\bigr) = T^{int} -RT^{ext} (W \cdot m^{-2})$

$\square$

C'est l'analogue thermique de la loi d'Ohm : $\Delta T$ joue le rôle de la différence de potentiel, $\varphi$ celui
de l'intensité, $R$ celui de la résistance. En multicouche, les $R_{i}$ s'ajoutent comme des résistances en
série — ce qui justifie a posteriori l'addition faite en Q.11. Application au MEXT10 :

$\vert\varphi\vert = \frac{19 - (-5)}{5,197} = \frac{24}{5,197} = 4,62 W/m^{2}.$

On notera que $\varphi$ est le même dans toutes les couches en régime stationnaire : la conservation de
l'énergie impose qu'il ne s'accumule rien dans une couche ( $\partial T/\partial t = 0$), donc ce qui entre sort.
**Commentaire du correcteur.** Le vrai attendu ici n'est pas la formule (connue) mais la continuité du flux : c'est elle qui permet, à la question suivante, de calculer le profil multicouche. Une
copie qui ne l'énonce pas se retrouvera bloquée en Q.17. Erreur classique : confondre $\varphi$ (densité de
flux, $W/m^{2}$) et $\Phi$ (flux, $W$); l'énoncé précise les unités de $\vec{\varphi}$, il faut les respecter. Autre erreur :
oublier le signe et écrire $\varphi = \lambda\Delta T/e$ sans commenter l'orientation.

**Question 16**

**Stratégie.** Relier le signe au second principe de la thermodynamique.
croi **R** ss **é** a **d** nt **a** e **c** s **ti** e **o** t **n** d**.** eLneorgmraediéegnatle$-g-r$ a $a\rightarrow$ u $d$ t $T$ auexstd,epvaarricaotniostnruscptaitoina,leumn avxeicmteaulrddeir $T$ ig.éLveesrisgnlees«te$-$ mp»értaratudrueist

donc le fait que la chaleur se propage spontanément dans le sens opposé au gradient, c'est-à-dire
du chaud vers le froid. C'est l'expression locale du **second principe de la thermodynamique** :
un transfert thermique spontané du froid vers le chaud est impossible (énoncé de Clausius), car il
correspondrait à une création négative d'entropie.

Le signe $-$ traduit le sens spontané du transfert : du chaud vers le froid ( $2^{e}$ principe)

$\square$
poinCteonvseérqsule'inncteérpieruartiqetue $\vec{\varphi}$:vderasnsl'elxetméruieruért—udilée, b $T$ âtcimroeîtntdseelv'eixdteérdieeusravcehraslelu'irn.térieur, donc $-g-ra\rightarrow dT$

**Commentaire du correcteur.** Une réponse du type « c'est une convention » est fausse : ce
n'est pas une convention, c'est une contrainte physique. Ce qui distingue une copie sérieuse est la
mention explicite du second principe (ou, à défaut, de l'irréversibilité du transfert thermique). Erreur
fréquente : dire que le signe « $-$ » vient du choix de l'orientation de l'axe $x$; non, la loi est intrinsèque
(vectorielle) et le signe subsiste quelle que soit l'orientation choisie.

**Question 17**

**Stratégie.** La densité de flux est la même dans les quatre couches. On la calcule une fois avec $R_{tot}$,
puis on avance couche par couche : la chute de température à travers la couche $i$ vaut $\Delta T_{i} = \varphi R_{i}$.
La pente du profil dans chaque couche est $\varphi/\lambda_{i}$ : elle est d'autant plus raide que le matériau est
isolant.
**Rédaction.** Avec $T_{ext} = -5 \circ$ C en $x = 0$, $T_{int} = +19 \circ$ C en $x = e_{mur} = 0,52$ m, et $R_{tot} =$
$5,197 m^{2}K/W$ :
$T_{int} - T_{ext} 2$
$\varphi = = \frac{24}{5,197} = 4,618 W/m .$
$R_{tot}$
On progresse de l'extérieur vers l'intérieur, $T_{i+1} = T_{i} + \varphi R_{i}$ :

Couche Abscisses (m) $R_{i}$ ( $m^{2}$ K/W) $\Delta T_{i} = \varphi R_{i}$ (K) $T$ en fin de couche $(^{\circ}$ C) pente $\varphi/\lambda_{i}$ (K/m)

– $x = 0$ – – $-5,00$ –
LLBaarimiqnueeeddpe'alireroincehe $000,,11\rightarrow57 \rightarrow\rightarrow0,1005,,1372$ 040,,,811065070 $+++1309,,,266499 +--1048,,,663221$ 1182484,,,736

Béton armé $0,32 \rightarrow 0,52$ 0,080 $+0,37 +18,99$ 1,8

$\circ$
$\frac{T(0) = -5,0 ; T(0,15) = -4,3 ; T(0,17) = -0,6 ; T(0,32) = +18,6 ; T(0,52) = +19,0 C}{\square}$

**Document réponse** $n^{o}$ **2 — profil multicouche en régime stationnaire :**

$20 Ts(x)$ multicouche

$15$
`ém`
`eu ri e ra`
) $10$ `q` $i_{rb}$ `a` $h_{co} n_{o}$
$\circ$ C `r` $t_{éb}$
( $e_{d}$
$T 5$ `e` $n_{ia}$
`l`
$0$

$-5$
$0 5 \cdot 10-2 0.1 0.15 0.2 0.25 0.3 0.35 0.4 0.45 0.5 0.55 0.6$
Épaisseur de la paroi (m)

Lecture du tracé. Le profil est affine par morceaux et continu (il n'y a pas de résistance de
contact); sa pente change à chaque interface. L'essentiel de la chute de température ( $19,2 \circ$ C sur $24$,
soit $80 \%$) se produit dans la laine de roche, et $15 \%$ dans la lame d'air : les deux couches isolantes
portent $95 \%$ de l'écart. Le béton armé, côté intérieur, reste presque à la température ambiante
( $+19,0 \circ$ C) — c'est précisément l'effet recherché d'une isolation par l'extérieur de la structure porteuse : l'inertie du béton est mise « du bon côté » de l'isolant, et la température de surface intérieure
reste élevée, ce qui garantit le confort et écarte le risque de condensation.

**Commentaire du correcteur.** Le piège majeur est de tracer une droite entre $-5$ et $+19$ : c'est
le profil **monocouche** (Q.18), pas le multicouche. Le second piège est l'échelle des abscisses : l'énoncé
fournit un graphique gradué jusqu'à $0,60$ m alors que le mur fait $0,52$ m; il faut donc s'arrêter à
$0,52$ et ne pas prolonger. Troisième piège : l'ordre des couches. Si l'on inverse le sens (béton côté
extérieur), le profil est radicalement différent et la conclusion sur la condensation s'inverse. Ce qui
distingue une copie complète : le calcul de $\varphi$ une seule fois, la vérification que la somme des $\Delta T_{i}$
redonne bien $24 \circ$ C ( $0,69 + 3,69 + 19,24 + 0,37 = 23,99$), et le commentaire sur la localisation de la
chute de température.

**Question 18**

**Stratégie.** Reprendre le résultat de la Q.14 avec les mêmes conditions aux limites, mais une
seule couche homogène d'épaisseur $e_{mur}$ : le profil est une droite.
**Rédaction.** Pour la paroi monocouche équivalente, l'équation de Fourier stationnaire donne
$2 \circ \circ$
encore $\frac{d T_{seq}}{dx^{2}} = 0$, avec les mêmes conditions aux limites $T_{seq}(0) = -5$ C et $T_{seq}(e_{mur}) = 19$ C :

$T_{seq}(x) = T_{ext} + \bigl(T_{int} - T_{ext}\bigr)\frac{x}{e_{mur}} = -5 + \frac{24}{0,52} x = -5 + 46,15x (x$ en m$).$

$T_{seq}(x) = -5 + 46,15x (^{\circ}C), x \in [0;0,52] m$

$\square$

Valeurs de contrôle aux abscisses des interfaces du modèle multicouche : $T_{seq}(0) = -5,0$;
$T_{seq}(0,15) = +1,9$; $T_{seq}(0,17) = +2,8$; $T_{seq}(0,32) = +9,8$; $T_{seq}(0,52) = +19,0 \circ$ C — ce sont
exactement les cinq valeurs de la série « Ts $\circ$ C stationnaire éq » de l'annexe 6, ce qui **valide à la**
**fois l'épaisseur** $e_{mur} = 0,52$ **m trouvée en Q.11 et la démarche**.
**Document réponse** $n^{o}$ **3 — les deux profils superposés :**

$20 Ts(x)$ **— multicouche réel**

$Ts$ **eq** $(x)$ **— monocouche équivalente**
$15$

) $10$
$\circ$ C
(
$T 5$

$0$

$-5$
$0 5 \cdot 10-2 0.1 0.15 0.2 0.25 0.3 0.35 0.4 0.45 0.5 0.55 0.6$
Épaisseur de la paroi (m)

**Comparaison.** Les deux modèles coïncident aux bords (mêmes conditions aux limites) mais diffèrent partout ailleurs, et fortement : au droit de l'interface isolant/béton ( $x = 0,32$ m), le modèle
multicouche donne $+18,6 \circ$ C contre $+9,8 \circ$ C pour le modèle équivalent, soit près de $9 \circ$ C d'écart.
Le modèle monocouche **n'a donc aucune valeur prédictive sur le champ de température**
**interne** : il est construit pour reproduire le **comportement transitoire global** de la paroi (une seule
constante de temps, une seule diffusivité $\alpha_{eq}$), pas la répartition détaillée. C'est un modèle « boîte
noire » à un paramètre, dont on va justement identifier $\alpha_{eq}$ dans les questions suivantes.

**Commentaire du correcteur.** La question paraît triviale après la Q.14; ce qui est réellement
évalué, c'est la **comparaison** demandée par le document réponse $n^{o}$ 3 (« en représentant $T_{s}(x)$ et
$T_{seq}(x)$ »). Se contenter de tracer la droite sans commenter l'écart, c'est manquer l'objet de la
question. Piège subsidiaire : reprendre $e = 0,52$ m et non $e_{iso} = 0,15$ m — l'énoncé précise «
d'épaisseur $e_{mur}$ inchangée », il s'agit bien du mur entier.

**Question 19**

**Stratégie.** Lire dans l'exponentielle la constante de temps du mode $n$ et discuter sa dépendance
en $n$.
**Rédaction.** La solution proposée s'écrit

$T(x,t) = T_{seq}(x) + \theta(x,t), \theta(x,t) = \sum_{n=1}^{+\infty}a_{n} exp\bigl(-\alpha_{eq}\Bigl(\frac{n\pi}{e_{mur}}\Bigr)^{2}t\bigr)sin\bigl(\frac{n\pi x}{e_{mur}}\bigr).$

Chaque terme de la somme est un **mode propre** de diffusion : un profil spatial sinusoïdal fixe,
$sin(n\pi x/e_{mur})$, dont l'amplitude décroît exponentiellement avec le temps, à la constante de temps

$\tau_{n} = \frac{1}{\alpha_{eq}} \Bigl(\frac{e_{mur}}{n\pi}\Bigr)^{2} = \frac{\tau_{1}}{n^{2}}.$

Trois conséquences :
(i) **Plus** $n$ **est grand, plus le mode s'éteint vite**, et très vite : $\tau_{n}$ décroît comme $1/n^{2}$. Le
mode 2 s'amortit 4 fois plus rapidement que le mode 1, le mode 3 neuf fois. Physiquement, un
mode d'ordre $n$ élevé correspond à une variation spatiale de température de courte longueur
d'onde ( $\lambda_{n} = 2e_{mur}/n$), donc à des gradients locaux intenses, donc à un flux diffusif intense
qui les gomme rapidement.
(ii) **Le mode 1 domine le régime transitoire** : dès que $t \gtrsim \tau_{2} = \tau_{1}/4$, tous les modes supérieurs
sont devenus négligeables devant lui. L'amplitude initiale $a_{n}$ étant de surcroît décroissante en $n$
(l'énoncé précise « $a_{n}$ dépend de $n$, inversement proportionnelle »), le mode 1 est doublement
prépondérant. C'est ce qui légitime l'étude « au premier mode » demandée en Q.22.
(iii) **A** vdeiff **s** r **y** su **m** ssioo **p** nn **to** tph **t** re **i** o **q** rfim **u** l **e** isq **m** tuae **e** ti **n** oe **t** snt,n $\theta$ ua $($ inr $x$ e$,$ p, $t$ r$)$ olac $\rightarrow$ essos $0$ luusqtuiioranrnédvter $t$ arsn $\rightarrow$ isbilte $+$ oie $\infty$ rte,linsd'soéatnnactn.t $T($ q $x$ u$,$' $t$ u$)$ n $\rightarrow$ « $Té^{s}$ c $a^{eq}$ r $($ t $x$ »$)$ :qluai psa'erffoaicree.laLxae

$\tau_{n} = \tau_{1}/n^{2} :$ les modes élevés s'éteignent en $1/n^{2} ;$

seul le mode 1 survit et fixe la durée du transitoire

$\square$

**Commentaire du correcteur.** La question est qualitative mais attend un raisonnement **quan-**tifié : dire « les grands $n$ décroissent plus vite » sans exhiber le $1/n^{2}$ ne vaut pas grand-chose,
car c'est justement l'exposant carré qui justifie qu'on ne garde qu'un seul mode. Ce qui distingue
une bonne copie : relier la rapidité d'amortissement à la longueur d'onde spatiale du mode (petites
sletrruécgtiumreesst $\rightarrow$ atifoonrtnsaigrrea.dients $\rightarrow$ diffusion rapide), et conclure explicitement sur la convergence vers

**Question 20**

**Stratégie.** Évaluer $\theta$ en $x = 0$ et $x = e_{mur}$ et vérifier que $T$ y prend bien les valeurs imposées.
$t$. E **R** n **é** $x$ **d** $=$ **ac** $e$ **tion**:**.** $s$ E $in$ n $(nx\pi=e 0$ :$/sein(n)\pi=\times s0in/(en_{m}\pi_{ur}))==0si$ p $n$ o $0$ ur $=$ to $0$ upto $n$ ur $\in$ t $\mathbb{N}$ o $u_{\ast}$ t, d $n$ o,ndcon $\theta($ c $e\theta(0,,tt\right) == 00$ qquueell qquuee ssooiitt
**mur mur mur mur**
$t$. Par conséquent

$T(0,t) = T_{seq}(0) + 0 = T_{ext} = -5 \circ C, T(e_{mur},t) = T_{seq}(e_{mur}) + 0 = T_{int} = +19 \circ C.$

$\forall t \geq 0 : T(0,t) = T_{ext}$ et $T(e_{mur},t) = T_{int} :$ les conditions aux limites sont vérifiées
$\square$

C'est précisément ce qui motive le choix de la base de fonctions $sin(n\pi x/e_{mur})$ : ce sont les
fonctions propres du laplacien 1D qui s'annulent aux deux bords, donc celles qui laissent inchangées
des conditions aux limites de Dirichlet imposées. Toute la « charge » des conditions aux limites est
portée par $T_{seq}$, et le correctif $\theta$ ne fait que redistribuer la température à l'intérieur.
**Commentaire du correcteur.** Question courte, mais qui exige la formulation « pour tout $n$ »
et « pour tout $t$ » : c'est parce que chaque terme s'annule aux bords que la somme s'y annule. Erreur
classique : vérifier seulement en $x = 0$, ou vérifier seulement à $t = 0$. Ce qui distingue : expliquer
pourquoi la base sinus a été choisie plutôt que subir le résultat.

**Question 21**

**Stratégie.** Dériver terme à terme : une fois par rapport à $t$, deux fois par rapport à $x$, et
comparer.
**Rédaction.** Il suffit de le vérifier pour un mode $n$ quelconque, la linéarité de l'équation de la chaleur assurant ensuite le résultat pour la somme. Posons $k_{n} = \frac{n\pi}{e_{mur}}$ et $\theta_{n}(x,t) = a_{n} e sin(k_{n}x)$.
$-\alpha$ **eq** $k_{n}^{2}t$

Dérivée temporelle :

$\frac{\partial\theta_{n}}{\partial t} = a_{n} \bigl(-\alpha_{eq}k_{n}^{2}\bigr)e^{-\alpha eqk_{n}^{2}t} sin(k_{n}x) = -\alpha_{eq}k_{n}^{2} \theta_{n}.$

Dérivées spatiales (problème 1D, donc $\nabla^{2} = \partial^{2}/\partial x^{2}$) :

$-\alpha k^{2}t 2 2 2 -\alpha k^{2}t 2$
$\frac{\partial\theta_{n}}{\partial x} = a_{n}k_{n} e e^{q} n cos(k_{n}x), \nabla \theta_{n} = \frac{\partial \theta_{n}}{\partial x^{2}} = -a_{n}k_{n} e e^{q} n sin(k_{n}x) = -k_{n} \theta_{n}.$

Comparaison :
$\alpha_{eq} \nabla^{2}\theta_{n} = -\alpha_{eq}k_{n}^{2} \theta_{n} = \frac{\partial\theta_{n}}{\partial t} \checkmark$

L'équation étant linéaire et homogène, toute combinaison linéaire de solutions est solution : $\theta =$
$\sum_{n} \theta_{n}$ la vérifie donc aussi. Enfin, comme $T = T_{seq}+\theta$ et que $T_{seq}$ vérifie $\partial T_{seq}/\partial t = 0 = \alpha_{eq}\nabla^{2}T_{seq}$
(profil affine, laplacien nul), $T$ est bien solution de l'équation de Fourier complète.

$\frac{\partial\theta}{\partial t} = \alpha_{eq}\nabla^{2}\theta$ pour tout $n =\Rightarrow T = T_{seq} + \theta$ est solution

$\square$

**Commentaire du correcteur.** Le calcul est court; ce qui est évalué, c'est la rigueur d'articulation. Trois points valent des points : (i) travailler sur un mode générique et invoquer la linéarité,
plutôt que d'écrire des sommes indérivables; (ii) vérifier que $T_{seq}$ est aussi solution (de laplacien
nul), sans quoi on n'a démontré le résultat que pour $\theta$ et non pour $T$ ; (iii) identifier $k_{n}^{2}$ des deux côtés
au lieu de « constater » l'égalité. Erreur fréquente : oublier le carré en dérivant deux fois $sin(k_{n}x)$,
ou perdre le signe « $-$ » de la dérivée seconde du sinus — auquel cas on « démontre » l'équation
avec $-\alpha$, c'est-à-dire une diffusion inversée dans le temps, physiquement absurde.

**Question 22**

**Stratégie.** Poser $n = 1$ dans l'expression générale, avec $a_{1} = \frac{2(T_{int} - T_{ext})}{\pi}$ et $e_{mur} = 0,52$ m.

**Rédaction.** L'énoncé donne $a_{n}$ inversement proportionnel à $n$, avec $a_{1} = \frac{2\Delta T}{\pi}$ où $\Delta T =$

$T_{int} - T_{ext} = 24 \circ$ C (c'est le premier coefficient du développement en série de Fourier en sinus de
l'écart initial entre le champ uniforme $T_{ext}$ et le profil affine). Donc

$a_{1} = \frac{2 \times 24}{\pi} = \frac{48}{\pi} = 15,28 \circ C.$

Pour $n = 1$, $k_{1} = \frac{\pi}{e_{mur}} = \frac{\pi}{0,52} = 6,0415 m^{-1}$ et $k_{1}^{2} = 36,50 m^{-2}$, d'où

$\theta(x,t) = \frac{48}{\pi} exp\Bigl(-\alpha_{eq} \bigl(\frac{\pi}{0,52}\bigr)^{2} t\Bigr)sin\bigl(\frac{\pi x}{0,52}\bigr) = 15,28 e^{-36,50\alpha eq t} sin(6,04x) (^{\circ}C)$

$\square$

Interprétation : à $t = 0$, $\theta$ est une arche de sinus d'amplitude $15,3 \circ$ C centrée au milieu du mur
( $x = 0,26$ m). Elle représente l'écart entre l'état initial (mur entièrement à $T_{ext} = -5 \circ$ C, sauf aux
bords) et le profil stationnaire final : c'est bien au cœur du mur que l'écart initial est maximal, tandis
qu'il est nul aux deux faces, dont la température est imposée dès $t = 0^{+}$.

**Commentaire du correcteur.** Deux pièges numériques. Premier : oublier d'élever $\pi/e_{mur}$ au
carré dans l'exponentielle. Second : utiliser $e_{iso} = 0,15$ m au lieu de $e_{mur} = 0,52$ m — la constante de
temps serait alors divisée par $12$, et l'on trouverait à la question suivante une diffusivité fausse d'un
facteur $12$. Le contrôle qui sauve : $sin(\pi x/e_{mur})$ doit s'annuler en $x = 0,52$ m, valeur de l'abscisse
du bord intérieur sur les annexes 5 et 6.

**Question 23**

**Stratégie.** L'annexe 5 trace $ln\theta(t)$ en fonction de $t$ pour le mode 1. Comme $\theta \propto e^{-t/\tau1}$, ce tracé
est une droite de pente $-1/\tau_{1}$. On lit la pente, on en déduit $\alpha_{eq}$.

**Rédaction.** Po $u_{2}$ r le mode 1 pris en un point fixe (le milieu de la paroi, où $sin = 1$), l'amplitude
vaut $\theta(t) = a_{1}e^{-\alpha eqk}1^{t}$, donc
$ln\theta(t) = lna_{1} - \alpha_{eq} k_{1}^{2} t :$

c'est bien une droite, d'ordonnée à l'origine $lna_{1} = ln(15,28) = 2,73$ et de pente $p = -\alpha_{eq}k_{1}^{2}$.

Lecture graphique de l'annexe 5 : la droite passe de $ln\theta \simeq 2,68$ à $t = 0$ s à $ln\theta \simeq 2,51$ à
$t = 6,0 \times 10^{4}$ s; l'ordonnée à l'origine lue ( $2,68$) est cohérente avec $ln(48/\pi) = 2,73$ à la précision de
lecture près. La pente vaut

$p = \frac{2,51 - 2,68}{6,0 \times 10^{4} - 0} = \frac{-0,17}{6,0 \times 10^{4}} = -2,83 \times 10^{-6} s^{-1}.$

On en déduit

$\alpha_{eq} = \frac{\vert p\vert}{k^{2}}_{1} = \vert p\vert\Bigl(\frac{e_{mur}}{\pi}\Bigr)^{2} = 2,83 \times 10^{-6} \times \bigl(\frac{0,52}{\pi}\bigr)^{2} = 2,83 \times 10^{-6} \times 2,740 \times 10^{-2}.$

$\alpha_{eq} \simeq 7,8 \times 10^{-8} m^{2} \cdot s^{-1}$

$\square$

$2.7$
$\Delta_{(ln \theta) = -0,17}$ **relevé annexe 5 (mode 1)**
$2.66$

$)t( 2^{.62}$
$\theta 2_{.58} \Delta_{t = 6 \cdot 10}4$ s
$nl$
$2.54$

$2.5$
$0 10,000 20,000 30,000 40,000 50,000 60,000$
Temps (s)

Contrôle de vraisemblance. Pour comparaison : $\alpha_{béton} \simeq 7 \times 10^{-7} m^{2}/s$, $\alpha_{laine de roche} \simeq 1 \times$
$10^{-6} m^{2}/s$ (faible $\lambda$ mais très faible $\rho c$), $\alpha_{brique} \simeq 5 \times 10^{-7}$. La valeur trouvée, $7,8 \times 10^{-8}$, est
un ordre de grandeur en dessous : c'est cohérent avec l'objectif annoncé au début de la partie («
nous opterons pour un matériau au pouvoir de diffusivité faible »), et traduit qu'à l'échelle du mur
complet, l'association des quatre couches en série se comporte comme un matériau beaucoup plus
« lent » que chacune prise isolément. Une diffusivité faible signifie une paroi qui met longtemps à
transmettre une variation thermique : c'est le déphasage recherché pour amortir les surchauffes d'été
en fin de soirée.
**Commentaire du correcteur.** Le piège central est de lire la pente en oubliant de diviser
i $\theta$ pm.arTmr $k$ éo $d^{2 1}$ is,iaièetmtemedeo:nnltac.pSdreeéccocinsoidnofnpo.nièUdgrneee:l $\vert$ le $p$ irc $\vert$ et(uuernneeà $sp^{-}\pm e^{1}$ n $0$)t$,0$ ea $1$ vseuscurru $\alpha$ u $n^{eq}$ ngr( $\Delta$ aenpdhe $m$ iq $0^{2}$ u$,/1$ e $s7$)edn:o $l$ nl $n$'nacneoadmléymjsàee $\pm$ ds $6$ iiml $\%$'aexnsesuiroétn $\alpha$ anietl;llieannétanraiornneccheener

**eq**
$\alpha_{eq} = 7,763 \times 10^{-8}$ serait une fausse précision, deux chiffres significatifs suffisent et il faut le dire.

**Question 24**

**Stratégie.** Application directe de la définition fournie, puis conversion en jours.
**Rédaction.** Par définition,
$\tau_{1} = \frac{1}{\alpha_{eq}} \Bigl(\frac{e_{mur}}{\pi}\Bigr)^{2} = \frac{2,740 \times 10^{-2}}{7,8 \times 10^{-8}} = 3,52 \times 10^{5} s.$

On retrouve bien $\tau_{1} = 1/\vert p\vert$, cohérence attendue. En jours :

$\tau_{1} = \frac{3,52 \times 10^{5}}{86400} = 4,07 jours.$

$\tau_{1} \simeq 3,5 \times 10^{5} s \simeq 4 jours$
$\square$

Signification : au bout de $4$ jours, l'écart au régime stationnaire a été divisé par $e \simeq 2,72$, soit
une réduction de $63 \%$.
**Commentaire du correcteur.** Deux points de vigilance. Le calcul : ne pas oublier le carré sur
$e_{mur}/\pi$ ; l'énoncé écrit la formule en toutes lettres, la recopier correctement suffit. La conversion :
$1$ jour $= 86400$ s et non $24$ ni $3600$ — l'erreur de facteur $3600$ donnerait $98$ jours, valeur que le bon
slueensendeQvr.2a3it, rceejeqtueri.bCoeucqleuiladicsotihnégrueencuendeebloancnheacînopeiQe .:2v3é–rQifi.e2r4.que $\tau_{1} = 1/\vert p\vert$ redonne bien la pente

**Question 25**

**Stratégie.** Sur l'annexe 6, comparer les profils aux différents temps au profil stationnaire, repérer
à partir de quand ils deviennent confondus, et exprimer cette durée en multiples de $\tau_{1}$.

la p **R** ar **é** o **d** i, **a** p **c** o **t** u **io** r **n** le**.** sRqeuleavtorensinssutranl'tasnntreaxceés6(la'évceacrt $\tau$ m $=$ ax $3$ i$,$ m $52$ al $\times\vert T1(0x_{5},$ s $t$)$)-$: $T_{seq}(x)\vert$, atteint vers le milieu de
$1$

$t$ (s) $10^{4} 5 \times 10^{4} 10^{5} 5 \times 10^{5}$
$t/\tau_{1}$ 0,028 0,14 0,28 1,42
Amplitude de $\theta (^{\circ}$ C) 14,9 13,2 11,5 3,7
$\theta/a_{1}$ 98 % 86 % 75 % 24 %

La décroissance suit bien $\theta/a_{1} = e^{-t/\tau1}$ : $e^{-1,42} = 0,24 \checkmark$. Le graphique montre qu'à $t = 5 \times 10^{5}$ s
( $\simeq 6$ jours, soit $1,4\tau_{1}$) le profil est encore nettement au-dessus du profil stationnaire — l'écart
résiduel atteint $3,7 \circ$ C au cœur de la paroi. Le régime stationnaire n'est donc pas atteint sur la plage
tracée.
Le critère usuel est de considérer le régime établi quand l'écart résiduel tombe sous quelques
pour cent :
$\frac{\theta}{a_{1}} = e^{-t/\tau1} \leq 5 \% =\Rightarrow t \geq 3\tau_{1}; \leq 1 \% =\Rightarrow t \geq 4,6\tau_{1}.$

En ordre de grandeur, on retiendra donc

$t_{stationnaire} \simeq 3$ à $5\tau_{1} \simeq 1$ à $1,8 \times 10^{6} s \simeq 2$ à $3 \mathbf{s}\mathbf{e}\mathbf{m}\mathbf{a}\mathbf{i}\mathbf{n}\mathbf{e}\mathbf{s}$

$\square$

$25 T_{s eq} s_{tationnaire}$
$t = 10^{4}$ s
$20 t_{= 5 \cdot 10}4$ s
$t = 10^{5}$ s
$15 t_{= 5 \cdot 10}5$ s
)
$\circ$ C $1_{0}$
(
$T$
$5$

$0$

$-5$
$0 5 \cdot 10-2 0.1 0.15 0.2 0.25 0.3 0.35 0.4 0.45 0.5 0.55 0.6$
Épaisseur de la paroi (m)

**Commentaire du correcteur.** Le piège de cette question est de répondre « $5 \times 10^{5}$ s »,
c'est-à-dire de confondre « dernier instant tracé » et « régime atteint ». La lecture attentive du
graphique montre au contraire un écart résiduel encore important à cet instant : il faut le dire,
quitte à extrapoler au-delà de la plage tracée. Ce qui distingue une réponse complète : exprimer la
durée en multiples de $\tau_{1}$ comme l'énoncé le demande explicitement, et donner le critère retenu (à
$3\tau_{1}$ il reste $5 \%$, à $5\tau_{1}$ il reste $0,7 \%$) — un ordre de grandeur sans critère n'est pas défendable.
Conséquence pratique à mentionner : une paroi dont la constante de temps est de plusieurs jours
n'atteint jamais son régime stationnaire dans la réalité, puisque les sollicitations climatiques varient
à l'échelle de la journée; le régime stationnaire est un outil de dimensionnement, pas une description
du comportement réel.

## Partie IV — Étude d'une poutre continue (Q.26 à Q.39)

**Question 26**

**Stratégie.** Repérer la « zone d'étude » entourée sur les deux planches de l'annexe 8 (charges
d'exploitation puis charges permanentes), lire la trame de hachures correspondante dans les légendes,
et convertir les $daN/m^{2}$ en $kN/m^{2}$.
**Rédaction.** Conversion : $1 daN = 10 N$, donc $100 daN/m^{2} = 1000 N/m^{2} = 1 kN/m^{2}$.

Charges permanentes (planche CP). La zone d'étude est intégralement couverte par la trame
magenta à triangles, première entrée de la légende : $CP = 100 daN/m^{2}$.

Charges d'exploitation (planche CE). La zone d'étude comporte deux trames : la trame magenta
en hachures diagonales, qui couvre l'essentiel de la surface (bureaux et salles), correspondant à
$CE = 350 daN/m^{2}$, et une bande cyan le long du couloir central ( $CE = 400 daN/m^{2}$, circulations).
La note de l'énoncé demande de retenir « la charge d'exploitation la plus représentative de la zone
concernée » : c'est donc la valeur des locaux, $CE = 350 daN/m^{2}$.

$CP = 100 daN/m^{2} = 1,0 kN/m^{2} CE = 350 daN/m^{2} = 3,5 kN/m^{2}$

$\square$

**Remarque.** $CP = 1,0 kN/m^{2}$ est manifestement une charge permanente complémentaire (revêtements de sol, chape, cloisons de distribution, faux-plafond, réseaux) et n'inclut pas le poids propre
de la dalle, qui pèserait à lui seul $25\times0,20 = 5 kN/m^{2}$ pour une dalle de 20 cm. Le poids propre est
généralement pris en compte par ailleurs dans le modèle de calcul de la structure. Il faut le signaler,
car cela conditionne l'interprétation du résultat.

**Commentaire du correcteur.** Deux pièges. Le premier est la lecture de la légende : les deux
planches ont des trames très proches (magenta dans les deux cas) mais des valeurs différentes; il
faut bien identifier « CP » et « CE » en cartouche avant de lire. Le second est l'unité : le $daN/m^{2}$
est encore d'usage courant sur les plans de charge, alors que les Eurocodes raisonnent en $kN/m^{2}$ ;
un facteur $100$ d'erreur ici ruine toute la partie IV. Ce qui distingue une bonne copie : signaler
l'ambiguïté de $CP = 1 kN/m^{2}$ (poids propre inclus ou non) plutôt que d'avaler le chiffre sans réagir.

**Question 27**

**Stratégie.** Pondérer les charges surfaciques à l'ELU, puis passer de la charge surfacique à la
charge linéique en multipliant par la largeur de reprise (surface tributaire par mètre de poutre), lue
sur l'annexe 7 bis.
**Rédaction.** Combinaison ELU.

$p_{Elu}^{\prime} = 1,35CP + 1,5CE = 1,35 \times 1,0 + 1,5 \times 3,5 = 1,35 + 5,25 = 6,60 kN/m^{2}.$

Largeur de reprise. La poutre étudiée est en file 2. Sur l'annexe 7 bis, les entraxes transversaux
de part et d'autre de la file 2 sont $6,48$ m (vers la file 1) et $2,62$ m (vers la file 3). Le plancher portant
en dalle sur poutres, chaque poutre reprend la moitié des travées adjacentes :

$\ell_{reprise} = \frac{6,48}{2} + \frac{2,62}{2} = 3,24 + 1,31 = 4,55 m.$

Charge linéique.
$p_{Elu} = p^{\prime} \times \ell = 6,60 \times 4,55 = 30,0 kN/m.$
$\frac{Elu reprise}{p^{\prime} = 6,60 kN/m^{2} p \simeq 30 kN/m}$

$Elu Elu$

$\square$

L'énoncé retient $p_{Elu} = 31 kN/m$ pour la suite : l'écart de $3 \%$ avec notre valeur provient de
la précision de lecture des entraxes sur l'annexe 7 bis (une largeur de reprise de $4,70$ m au lieu de
$4,55$ m donne exactement $31$ kN/m) et, éventuellement, de la prise en compte du poids propre de la
retombée de poutre. **Toute la suite est menée avec la valeur imposée** $p = 31 kN/m$**.**

D C B A
file $5$ m1
**8** $5,4$
$4^{,}$ **6** $=$
file $2^{es}$ **i**
poutre continue étudiée (file 2) **2 r** $p_{e}$
**6**$,_{2} \ell^{r}$
file 3

file 4

3,40 7,50 4,30

**Commentaire du correcteur.** Le point qui sépare les copies est la largeur de reprise. Beaucoup
de candidats confondent la charge surfacique et la charge linéique, ou multiplient par la portée de
la poutre au lieu de la largeur tributaire : on obtient alors des kN au lieu de kN/m. Second piège :
appliquer les coefficients $1,35$ et $1,5$ à l'envers ( $1,5$ sur les charges permanentes) — le mnémotechnique
est que la charge la mieux connue, la permanente, reçoit le coefficient le plus faible. Ce qui distingue
une copie sérieuse : justifier la largeur de reprise par un schéma de la trame de poteaux, et comparer
honnêtement le résultat trouvé à la valeur imposée par l'énoncé.

**Question 28**

**Stratégie.** Compter les inconnues de liaison, retrancher le nombre d'équations d'équilibre disponibles.
**Rédaction.** La poutre repose sur quatre appuis A, B, C et D (figure $n^{o}$ 3), avec un chargement
exclusivement vertical dans le plan.
— Inconnues de liaison : $4$ réactions verticales $R_{A}$, $R_{B}$, $R_{C}$, $R_{D}$ (plus une réaction horizontale à
l'appui fixe, sans objet ici puisqu'aucune charge horizontale n'est appliquée).
— Équations de la statique disponibles dans le plan pour un chargement vertical : $\sum F_{y} = 0$ et
$\sum\mathcal{M} = 0$, soit $2$ équations (la troisième, $\sum F_{x} = 0$, ne fait qu'annuler la réaction horizontale).

Le degré d'hyperstaticité extérieure vaut donc

$h = 4 - 2 = 2.$

$h = 2 :$ la poutre continue à 4 appuis est hyperstatique de degré 2
$\square$

Choix des inconnues hyperstatiques. On peut retenir indifféremment :
— les **moments sur appuis intermédiaires** $M_{B}$ et $M_{C}$ — c'est le choix du théorème des trois
moments, celui qui est manifestement attendu ici puisque la question suivante mobilise ce théorème et que l'énoncé fournit $M_{C}$ ; on rend alors le système isostatique en introduisant des rotules
sur les appuis B et C, ce qui décompose la poutre continue en trois poutres isostatiques sur deux
appuis simples;

— ou bien les **réactions d'appuis intermédiaires** $R_{B}$ et $R_{C}$ — on supprime alors les appuis B
et C et l'on retrouve une poutre isostatique de portée $4,3 + 7,5 + 3,4 = 15,2$ m sur deux appuis
A et D.
Règle générale utile : pour une poutre continue sur $N$ appuis simples, $h = N -2$ (ici $N = 4$, $h = 2$),
et les inconnues hyperstatiques naturelles sont les $N - 2$ moments sur appuis intermédiaires.

**Commentaire du correcteur.** L'erreur la plus répandue est de compter trois équations d'équilibre et cinq inconnues (en incluant la réaction horizontale) : on retombe sur $h = 2$, donc le résultat
est bon, mais la justification est plus lourde; l'important est de ne pas mélanger les deux comptages
(4 inconnues et 3 équations donnerait $h = 1$, faux). Second attendu, souvent oublié : la question
demande d'en déduire les inconnues hyperstatiques, c'est-à-dire de les nommer — répondre « $h = 2$
» et s'arrêter, c'est ne répondre qu'à la moitié de la question.

**Question 29**

**Stratégie.** Citer un avantage et l'argumenter dans le cas précis d'une poutre continue de plancher.
**Rédaction.** L'avantage principal est la **redistribution des sollicitations**, qui se traduit par
une réduction des moments en travée et donc une économie de matière et une flèche plus faible.
Comparons, pour la travée BC ( $L = 7,5$ m, $p = 31$ kN/m) :

Poutre isostatique (travées indépendantes) Poutre continue (calcul Q.32)
Moment maxi en travée BC $pL^{2}/8 = 218$ kN $\cdot$ m $94,6$ kN $\cdot$ m ($-57 \%$)
Flèche maxi en travée BC $5pL^{4}/(384EI) = 1277/EI 409/EI$ ($-68 \%$)

La continuité fait naître des moments négatifs sur appuis ( $M_{B} = -126$, $M_{C} = -120$ kN $\cdot$ m) qui «
soulagent » la travée : le diagramme des moments est translaté vers le bas, ce qui divise par plus
de deux le moment de calcul en travée. On peut donc réduire la hauteur de la poutre ou sa section
d'acier.
Deux avantages secondaires méritent d'être cités :
— **la réduction des flèches**, décisive pour un plancher de bureaux (critère d'aptitude au service
$\delta \leq L/500$ ou $L/250$ selon les éléments supportés);
— **la sécurité par redondance** : une structure hyperstatique dispose de chemins de reprise multiples. La formation d'une rotule plastique sur un appui ne provoque pas la ruine mais une
redistribution des efforts vers les autres appuis, ce qui offre une réserve de capacité et un comportement ductile — propriété recherchée vis-à-vis des actions accidentelles.

Redistribution des moments : moment en travée et flèche
fortement réduits; redondance et ductilité

$\square$

Contrepartie honnête à signaler : l'hyperstaticité rend la structure sensible aux déformations
imposées — tassements différentiels d'appui, retrait, dilatation thermique — qui y créent des efforts
parasites, nuls dans une structure isostatique.
**Commentaire du correcteur.** La question est bon marché, mais mérite un chiffre plutôt qu'une
généralité : « les moments en travée sont réduits » vaut moitié moins que « $pL^{2}/8 = 218$ contre
$95$ kN $\cdot$ m, soit $-57 \%$ ». Attention à ne pas répondre « l'hyperstaticité augmente la résistance » :
elle ne change pas la résistance des sections, elle change la répartition des sollicitations. Mentionner
la contrepartie (sensibilité aux tassements d'appui) montre une compréhension d'ingénieur et non
de formulaire.

**Question 30**

**Stratégie.** Écrire l'équilibre d'un tronçon élémentaire $dx$ de poutre chargé par $p(x)$, ou bien
dériver directement les relations de l'annexe 9.
**Rédaction.** Démonstration par l'équilibre d'un tronçon. Isolons un tronçon de longueur $dx$ soumis à la charge répartie $p$; sur ses faces s'exercent $(V,M)$ à gauche et $(V + dV,M + dM)$ à droite.
L'équilibre des moments par rapport au centre du tronçon donne, au premier ordre,

$M + dM - M - V dx + p\frac{(dx)^{2}}{2} = 0 =\Rightarrow \frac{dM}{dx} = V.$

(L'équilibre des forces verticales donne au passage $\frac{dV}{dx} = -p$.)

Vérification sur les formules de l'annexe 9. L'annexe donne, pour la travée $i$ :

$M(x_{i}) = m(x_{i}) + M_{i-1}\bigl(1 - \frac{x_{i}}{L_{i}}\bigr) + M_{i}\frac{x_{i}}{L_{i}}, V (x_{i}) = v(x_{i}) + \frac{M_{i} - M_{i-1}}{L_{i}},$

où $m$ et $v$ sont le moment et l'effort tranchant de la travée isostatique associée (pour lesquels
$dm/dx = v$). En dérivant la première relation :

$\frac{dM}{dx_{i}} = \frac{dm}{dx_{i}} - \frac{M_{i-1}}{L_{i}} + \frac{M_{i}}{L_{i}} = v(x_{i}) + \frac{M_{i} - M_{i-1}}{L_{i}} = V (x_{i}) \checkmark$

$V (x_{i}) = \frac{dM(x_{i})}{dx_{i}}$ et $\frac{dV}{dx} = -p(x)$

$\square$

Conséquences pratiques exploitées en Q.32 : le moment fléchissant est extrémal là où l'effort
tranchant s'annule; sur une travée à charge uniforme, $V$ est affine et $M$ parabolique; le saut de $V$
au droit d'un appui est égal à la réaction d'appui.
**Commentaire du correcteur.** L'énoncé dit « retrouver en vous appuyant sur l'annexe 9 » :
la démonstration attendue est bien la dérivation des formules fournies, pas une simple citation de
la relation. Erreur de signe classique : selon la convention de signes retenue pour $V$ , on obtient
$V = +dM/dx$ ou $V = -dM/dx$; il faut annoncer sa convention et rester cohérent jusqu'au bout —
l'annexe 9 fixe implicitement la convention $V = dM/dx$, c'est celle qu'on adopte. Ce qui distingue
une bonne copie : énoncer la conséquence « $M$ extrémal quand $V = 0$ », qui sera l'outil de la question
suivante.

**Question 31**

**Stratégie.** Écrire l'équation des trois moments (Clapeyron) sur l'appui B, en calculant au préalable les rotations des travées isostatiques associées. On dispose de $M_{A} = 0$ (appui d'extrémité) et
de $M_{C} = -120,48$ kN $\cdot$ m fourni par l'énoncé : une seule équation suffit donc.

**Rédaction.** Rotations des travées isostatiques. Pour une poutre sur deux appuis simples de
portée $L$ soumise à une charge uniformément répartie $p$, la rotation aux extrémités vaut, en module,

$\omega = \frac{pL^{3}}{24EI}.$

(Résultat classique, retrouvé par l'intégrale de Mohr de l'annexe 10 : le produit de la parabole
$m_{max} = pL^{2}/8$ par le triangle unité $m\bar_{max} = 1$ donne $\frac{1}{3}L \cdot \frac{pL^{2}}{8} \cdot 1 \cdot \frac{1}{EI} = \frac{pL^{3}}{24EI}$.) D'où pour les trois
travées, avec $p = 31$ kN/m :

$\omega_{AB} = \frac{31 \times 4,3^{3}}{24EI} = \frac{2464,7}{24EI}, \omega_{BC} = \frac{31 \times 7,5^{3}}{24EI} = \frac{13078}{24EI}, \omega_{CD} = \frac{31 \times 3,4^{3}}{24EI} = \frac{1218,4}{24EI}.$

Équation des trois moments sur l'appui B (annexe 9), avec $L_{1} = L_{AB} = 4,3$ m et $L_{2} = L_{BC} =$
$7,5$ m :
$M_{A}L_{1} + 2M_{B} (L_{1} + L_{2}) + M_{C}L_{2} = -6EI \bigl(\omega_{BC}^{\prime} + \omega_{AB}\bigr) = -\frac{pL_{1}}{4}^{3} - \frac{pL_{2}}{4}^{3}.$

Numériquement, avec $M_{A} = 0$ :

$2M_{B}(4,3 + 7,5) + M_{C} \times 7,5 = -\frac{31}{4} \bigl(4,3^{3} + 7,5^{3}\bigr) = -7,75(79,507 + 421,875) = -3885,7.$

Soit $23,6M_{B} + 7,5M_{C} = -3885,7$. En injectant $M_{C} = -120,48$ kN $\cdot$ m :

$23,6M_{B} = -3885,7 + 7,5 \times 120,48 = -3885,7 + 903,6 = -2982,1,$

$M_{B} = -126,36 kN \cdot m$
$\square$

Contrôle de cohérence par la seconde équation. Écrivons l'équation des trois moments sur l'appui
C, avec $L_{2} = 7,5$, $L_{3} = 3,4$ et $M_{D} = 0$ :

$7,5M_{B} + 2M_{C}(7,5 + 3,4) = -\frac{31}{4}(7,5^{3} + 3,4^{3}) = -7,75(421,875 + 39,304) = -3574,1,$

$M_{C} = \frac{-3574,1 - 7,5 \times (-126,36)}{21,8} = \frac{-3574,1 + 947,7}{21,8} = -120,48 kN \cdot m \checkmark$

On retrouve exactement la valeur imposée par l'énoncé : le système $\{23,6M_{B} + 7,5M_{C} =$
$-3885,7 ; 7,5M_{B} + 21,8M_{C} = -3574,1\}$ est bien vérifié, ce qui valide à la fois $M_{B}$ et l'hypothèse
$p = 31$ kN/m.
**Commentaire du correcteur.** C'est la question charnière de la partie IV, et les erreurs y sont
de trois natures. Signes : les moments sur appuis intermédiaires d'une poutre continue chargée vers
le bas sont négatifs (fibre supérieure tendue); obtenir $M_{B} > 0$ signale une erreur de convention.
Portées : l'équation sur l'appui B fait intervenir les deux travées adjacentes à B, soit $4,3$ et $7,5$ —
jamais $3,4$. Second membre : la forme $-\frac{p}{4}(L_{1}^{3} + L_{2}^{3})$ n'est valable que pour une charge uniformément
répartie de même intensité sur les deux travées; c'est le cas ici, mais il faut le dire. Ce qui distingue
vraiment une copie : effectuer le contrôle par la seconde équation, qui permet de vérifier son propre
résultat au lieu d'espérer.

**Question 32**

**Stratégie.** Appliquer travée par travée les formules de l'annexe 9 : $M(x) = m(x)\bigl(+ M_{i-}\bigr)_{1}(1 -$
$x/L) + M_{i}(x/L)$ avec $m(x) = \frac{p}{2}x(L - x)$, et $V (x) = v(x) + \frac{M_{i}-M_{i-1}}{L}$ avec $v(x) = p \frac{L}{2} - x$ . On
repère ensuite les extrema par $V = 0$.
**Rédaction.** Données : $p = 31$ kN/m, $M_{A} = 0$, $M_{B} = -126,36$, $M_{C} = -120,48$, $M_{D} = 0$ (kN $\cdot$ m).
Dans chaque travée, $x$ est compté depuis l'appui de gauche.

**Travée AB** ( $L = 4,3$ m) :

$M(x) = 15,5x(4,3 - x) + 0 \cdot \Bigl(1 - \frac{x}{4,3}\Bigr) - 126,36 \frac{x}{4,3} = -15,5x^{2} + 37,26x$

$V (x) = 31\Bigl(2,15 - x\Bigr) + \frac{-126,36 - 0}{4,3} = 37,26 - 31x$

$V = 0$ en $x = 1,202$ m, où $M_{max} = +22,4$ kN $\cdot$ m. Bornes : $V (0) = +37,26$ kN, $V (4,3^{-}) = -96,04$ kN;
$M(0) = 0$, $M(4,3) = -126,36$.

**Travée BC** ( $L = 7,5$ m) :

$M(x) = 15,5x(7,5 - x) - 126,36\Bigl(1 - \frac{x}{7,5}\Bigr) - 120,48 \frac{x}{7,5} = -15,5x^{2} + 117,03x - 126,36$

$V (x) = 31\Bigl(3,75 - x\Bigr) + \frac{-120,48 + 126,36}{7,5} = 117,03 - 31x$

$V = 0$ en $x = 3,775$ m, où $M_{max} = +94,6$ kN $\cdot$ m. Bornes : $V (0^{+}) = +117,03$ kN, $V (7,5^{-}) =$
$-115,47$ kN; $M(0) = -126,36$, $M(7,5) = -120,48$. Points d'inflexion (moment nul) en $x = 1,23$ m
et $x = 6,32$ m.

**Travée CD** ( $L = 3,4$ m) :

$M(x) = 15,5x(3,4 - x) - 120,48\Bigl(1 - \frac{x}{3,4}\Bigr) + 0 = -15,5x^{2} + 88,14x - 120,48$

$V (x) = 31\Bigl(1,7 - x\Bigr) + \frac{0 + 120,48}{3,4} = 88,14 - 31x$

$V = 0$ en $x = 2,843$ m, où $M_{max} = +4,8$ kN $\cdot$ m. Bornes : $V (0^{+}) = +88,14$ kN, $V (3,4) = -17,26$ kN;
$M(0) = -120,48$, $M(3,4) = 0$.

$M_{travée}^{max} = +94,6 kN \cdot m ($ travée BC$); M_{appui}^{max} = -126,4 kN \cdot m ($ appui B$);$
$V^{max} = 117,0 kN ($ appui B, à droite$)$

$\square$

$-120 -^{126,4} -^{120,5}$

) $-80$
$\cdot$ m $-_{40}$
N
k( $0$
$) +_{4,8}$
$x( 4_{0} +_{22,4}$
$M$
$80$
$+94,6$
**A B C D**
Abscisse le long de la poutre (m)

Épure du moment fléchissant $M(x)$ (convention du génie civil : moments positifs vers le bas, du côté de la fibre tendue).

$120 1^{17,0}$
$88,1$
$80$
) $4_{0} 3_{7,3}$
N
k( $0$
$)$
$x( -_{40} -17,3$
$V$
$-80$
$-120 -^{96,0} -_{115,5}$
**A B C D**
Abscisse le long de la poutre (m)

Épure de l'effort tranchant $V (x)$ : affine par travée, discontinue aux appuis (le saut vaut la réaction).

**Commentaire du correcteur.** L'énoncé impose l'ordre : $M(x)$ puis $V (x)$ — et demande les
équations explicites par travée, pas seulement des dessins. Erreurs classiques : (i) réinitialiser $x$ à

zéro dans chaque travée mais l'oublier au moment de tracer, ce qui décale les paraboles; (ii) oublier
le terme correctif $(M_{i} -M_{i-1})/L$ dans $V$ , qui vaut ici $-29,4$ kN sur AB et $+35,4$ kN sur CD — sans
lui, l'épure de $V$ n'est pas antisymétrique par travée et les réactions calculées en Q.33 sont fausses;
(iii) faire passer $V$ continûment d'une travée à l'autre, alors que le saut au droit d'un appui vaut
justement la réaction. Le contrôle qui sauve : la parabole de moment doit s'annuler ou prendre les
valeurs $M_{i-1}$ et $M_{i}$ exactement aux bornes de chaque travée. Ce qui distingue une bonne copie : le
repérage des points d'inflexion de $M$ (moment nul), car ce sont eux qui commandent les arrêts de
barres du ferraillage.

**Question 33**

**Stratégie.** La réaction sur un appui est le saut de l'effort tranchant : $R_{i} = v_{i,d} -v_{i,g}$ (annexe 9),
c'est-à-dire la valeur de $V$ juste à droite moins celle juste à gauche.

**Rédaction.**

$R_{A} = V_{AB}(0^{+}) = +37,26 kN$
$R_{B} = V_{BC}(0^{+}) - V_{AB}(L_{AB}^{-}) = 117,03 - (-96,04) = +213,07 kN$
$R_{C} = V_{CD}(0^{+}) - V_{BC}(L_{BC}^{-}) = 88,14 - (-115,47) = +203,61 kN$
$R_{D} = -V_{CD}(L_{CD}^{-}) = +17,26 kN$

$R_{A} = 37,3 kN; R_{B} = 213,1 kN; R_{C} = 203,6 kN; R_{D} = 17,3 kN$
$\square$

Contrôle global (équilibre vertical). La charge totale appliquée vaut $pL_{tot} = 31\times(4,3+7,5+3,4) =$
$31 \times 15,2 = 471,2$ kN. Or

$R_{A} + R_{B} + R_{C} + R_{D} = 37,26 + 213,07 + 203,61 + 17,26 = 471,20 kN \checkmark$

Contrôle des moments par rapport à A : $213,07 \times 4,3 + 203,61 \times 11,8 + 17,26 \times 15,2 = 916,2 +$
$2402,6 + 262,4 = 3581,2$, à comparer à $pL_{tot}^{2}/2 = 31 \times 15,2^{2}/2 = 3580,5 \checkmark$ (écart d'arrondi $0,02 \%$).

$\frac{Appui Réaction (kN) Longueur de travée « équivalente » R_{i}/p (m) Part du total}{A 37,3 1,20 7,9 %}$

**B 213,1 6,87 45,2 %**
**C 203,6 6,57 43,2 %**
$\frac{D 17,3 0,56 3,7 %}{Total 471,2 15,20 100 %}$

Lecture : les deux poteaux intermédiaires reprennent à eux seuls $88 \%$ de la charge, ce qui est
la signature d'une travée centrale longue encadrée de deux travées courtes. C'est $R_{B} = 213$ kN qui
descendra dans le poteau étudié en Q.35–Q.39 puis dans la fondation de la partie VI.
**Commentaire du correcteur.** L'erreur classique est le signe du saut : $R_{B}$ vaut la valeur à
droite moins celle à gauche ; l'inverse donnerait une réaction négative, c'est-à-dire un appui qui tire
la poutre vers le bas — physiquement impossible ici. Second point, décisif : faire la vérification
$\sum R_{i} = pL_{tot}$. Elle coûte deux lignes et valide d'un coup les questions 31, 32 et 33; une copie qui
l'omet laisse le correcteur seul juge de la cohérence. Attention enfin à la réaction $R_{A}$ faible : avec
une travée de rive courte et une travée centrale longue, il arrive qu'une réaction devienne négative
(soulèvement d'appui); ce n'est pas le cas ici, mais il faut savoir que le résultat n'est pas absurde
par principe.

**Question 34**

**Stratégie.** Superposition : la flèche au milieu de la travée BC est la somme de la flèche due à
la charge répartie $P_{flèche}$ sur poutre isostatique et de celle due aux deux moments d'extrémité $M_{b}$ et
$M_{c}$. Chaque terme s'obtient par l'intégrale de Mohr avec le champ virtuel $m\bar$ engendré par une force
unité au milieu de la travée.
**Rédaction.** Champ virtuel. Une force unité appliquée au milieu d'une poutre sur deux appuis
simples de portée $L$ engendre un diagramme de moment triangulaire, de maximum $m\bar_{max} = L/4$ au
milieu.
Terme 1 — charge répartie. $m(x)$ est la parabole de maximum $P_{flèche}L^{2}/8$. L'intégrale de Mohr
« parabole $\times$ triangle centré » (annexe 10, coefficient $X = \frac{5}{12}$) donne

$P_{flèche}L^{2} 4$
$\delta_{1} = \frac{1}{EI_{z}} L \cdot \cdot \frac{L}{4} \cdot \frac{5}{12} = \frac{5P_{flèche} L}{384EI_{z}}.$
$8$

$M(x$ T$)$ er $=$ me $M2_{b}\bigl($— $1 -m_{\frac{x}{L}}$ o $\bigr)$ m $+$ en $M$ t $s_{c}\frac{x}{L}$ d'.eLxt'riénmtéigtréa.leLedediMagorharm«mteridaeng $M$ le $\times$ dûtràia $M$ n $g^{b}$ leetce $M$ n $t^{c}$ rées»t (lceoterffiapcièeznet l $X$ iné $=$ ai $r_{\frac{1}{4}}$ e

pour chacun) donne

$\delta_{2} = \frac{1}{EI_{z}} \bigl[LM_{b} \frac{L}{4} \cdot \frac{1}{4} + LM_{c} \frac{L}{4} \cdot \frac{1}{4}\bigr] = \frac{(M_{b} + M_{c})L}{16EI_{z}}^{2}.$

(Contrôle : pour $M_{b} = M_{c} = M$ — diagramme rectangulaire — on retrouve $\delta_{2} = ML^{2}/(8EI_{z})$,
valeur classique.)
Superposition.

$\delta_{f} = \frac{5P_{flèche} L_{BC}}{384EI_{z}}^{4} + \frac{M_{b} + M_{c} L_{BC}}{16EI_{z}}\bigl( \bigr) 2 = \frac{L_{BC}}{EI_{z}}^{2} \bigl[\frac{5P_{flèche} L_{BC}}{384}^{2} + \frac{M_{b} + M_{c}}{16}\bigr]$

$\square$

Les moments $M_{b}$ et $M_{c}$ étant négatifs, le second terme est négatif : la continuité de la poutre
réduit la flèche, conformément au commentaire de la Q.29. Application numérique avec $P_{flèche} = p =$
$31$ kN/m, $L_{BC} = 7,5$ m, $M_{b} = -126,36$ et $M_{c} = -120,48$ kN $\cdot$ m :

$\delta_{f} = \frac{1}{EI_{z}} \bigl[\frac{5 \times 31 \times 7,5^{4}}{384} + \frac{(-246,84) \times 7,5^{2}}{16}\bigr] = \frac{1277,2 - 867,8}{EI_{z}} = \frac{409,4}{EI_{z}} (kN \cdot m^{3}),$

soit une flèche réduite de $68 \%$ par rapport à la travée isostatique ( $1277/EI_{z}$). À titre indicatif, pour
une poutre $0,30\times0,60$ m en béton ( $I_{z} = 5,4\times10^{-3} m^{4}$, $E = 32$ GPa, donc $EI_{z} = 1,73\times10^{5} kN \cdot m^{2}$) :
$\delta_{f} = 2,4$ mm, soit $L/3100$ — largement dans les clous du critère $L/500$, avant prise en compte du
fluage et de la fissuration.

$P_{flèche}$ (kN/m)

$M_{b} Mc$

$\delta_{f}$

$L_{BC} = 7,5$ m

**Commentaire du correcteur.** Trois pièges. Premier : lire la figure $n^{o}$ 4 comme une charge
ponctuelle au milieu (à cause de la lettre « P ») alors que le dessin montre clairement une charge
répartie — on écrirait alors $PL^{3}/48EI$ au lieu de $5PL^{4}/384EI$. Deuxième : le signe des moments.

IpTlarsorsioshinaètsmaareldgé:lbelr'éibqnouonenscr;ééssudi leotmnatalneicsdie,prmuennaedis eelnxapvfroaerlsmesuiuornleabldisteotvéluireaenletenfeaénucsrfsioevnadcntètiso$-$ nqu $($ d $\vert$' $M$ ue $n^{b}P\vert$ m $+$ o $\vert$ m $M$, $e^{c}$ n $M\vert$ t$)L$ c, $h^{2}/M$ a $1$ n $6$ geoetnde $E$ obs $I$ itgien—net.

**flèche** $b c z$
l'application numérique est un bonus, pas la réponse. Ce qui distingue une bonne copie : le contrôle
du cas particulier $M_{b} = M_{c}$ (encastrement parfait, $\delta = PL^{4}/384EI$) et le commentaire sur l'effet
bénéfique de la continuité.

**Question 35**

**Stratégie.** Définir le flambement comme une instabilité de forme, et non comme une ruine par
dépassement de résistance.
**Rédaction.** Le **flambement** (ou flambage) est un phénomène d'instabilité élastique affectant
les éléments élancés soumis à une compression axiale. Au-delà d'une charge seuil, la configuration
rectiligne de la barre cesse d'être un équilibre stable : la moindre imperfection — défaut de rectitude,
excentrement de la charge, hétérogénéité du matériau — provoque un déplacement latéral $\Delta$ qui ne
se résorbe pas mais s'amplifie.
Le mécanisme. Soit une barre légèrement fléchie sous $P_{v}$. Le déplacement latéral $\Delta$ crée un
moment de flexion parasite $M_{2} = P_{v} \Delta$ (effet « $P$- $\Delta$ », ou effet du second ordre). Ce moment accroît
la courbure, donc $\Delta$, donc $M_{2}$, dans une boucle de rétroaction positive :

$P_{v} -\rightarrow \Delta -\rightarrow M_{2} = P_{v}\Delta -\rightarrow \Delta \nearrow -\rightarrow M_{2} \nearrow ...$

Tant que $P_{v}$ reste faible, la rigidité de flexion $EI$ de la barre ramène celle-ci vers sa position droite :
l'équilibre est stable. Lorsque $P_{v}$ atteint la charge critique, l'effet déstabilisant équilibre exactement
l'effet stabilisant : c'est le point de bifurcation. Au-delà, la ruine est brutale, sans signe annonciateur,
et se produit avant que la contrainte n'atteigne la résistance du matériau.

Instabilité de forme par flexion sous compression axiale :
ruine par perte d'équilibre, non par écrasement

$\square$

$Pv Pv Pv$

$\Delta \Delta$

$P_{v}$ **faible : stable** $P_{v} = P_{cr}$ **: bifurcation** $P_{v} > P_{cr}$ **: ruine**

**Commentaire du correcteur.** La faute majeure est de décrire le flambement comme un «
écrasement » ou une « rupture par compression » : c'est précisément l'inverse, un poteau élancé
périt avant d'atteindre sa résistance en compression. Il faut donc que les mots « instabilité », «
équilibre » et « déplacement latéral » figurent dans la réponse. Ce qui distingue une bonne copie :
décrire explicitement la boucle de rétroaction $P$- $\Delta$ — l'énoncé la met lui-même en scène avec la
figure $n^{o}$ 5, autant s'en servir — et insister sur le caractère brutal de la ruine, qui explique la sévérité
des coefficients réglementaires.

**Question 36**

**Stratégie.** Définir la force critique d'Euler comme charge de bifurcation d'un modèle idéal, puis
expliquer pourquoi le réel n'y parvient jamais.
**Rédaction.** La **force critique d'Euler** $P_{cr}$ est la charge de compression au-delà de laquelle
la position rectiligne d'une barre idéale — parfaitement droite, parfaitement homogène, chargée
exactement au centre de gravité de sa section, de comportement indéfiniment élastique linéaire —
cesse d'être un équilibre stable. C'est la charge de bifurcation du problème : pour $P < P_{cr}$, la seule
position d'équilibre est la position droite; pour $P = P_{cr}$, il existe une infinité de positions fléchies
d'équilibre indifférent.
Peut-on l'atteindre en pratique? Non, pour trois raisons cumulatives :
(i) **les imperfections géométriques et de chargement** : aucun poteau réel n'est parfaitement
rectiligne (tolérance de coffrage), ni chargé parfaitement au centre. Il existe donc dès l'origine
une excentricité $e_{0}$, qui fait apparaître un moment $P e_{0}$ dès les faibles charges. La barre réelle
fléchit progressivement dès le début du chargement, avec une amplification en $1/(1-P/P_{cr})$ :
il n'y a pas de bifurcation nette, mais une divergence asymptotique;
(ii) **la plastification du matériau** : la théorie d'Euler suppose l'élasticité linéaire jusqu'à la
ruine. En réalité, pour les élancements courants ( $\lambda \lesssim 70$ en béton armé), la contrainte atteint
la résistance du matériau bien avant $P_{cr}$ — le béton s'écrase, l'acier plastifie. Le domaine de
validité d'Euler est celui des grands élancements;
(iii) **le comportement différé du béton** : fluage sous charge permanente, fissuration, ce qui
abaisse la rigidité effective $EI$ donc $P_{cr}$ au cours du temps.

$P_{cr}$ est une borne théorique d'un modèle idéal :
la ruine réelle survient toujours avant, par plastification amplifiée par les imperfections

$\square$

C'est précisément pourquoi l'Eurocode 2 ne calcule pas directement avec $P_{cr}$ mais procède en
deux temps, comme l'annonce l'énoncé : d'abord un critère d'élancement ( $\lambda$ contre $\lambda_{lim}$) qui dit
s'il faut ou non tenir compte des effets du second ordre, puis, le cas échéant, un calcul en flexion
composée avec excentricité additionnelle.
**Commentaire du correcteur.** La question précise « l'expression n'est pas demandée » : écrire
$P_{cr} = \pi^{2}EI/L_{cr}^{2}$ ne rapporte rien et fait perdre du temps; ce qui est attendu, c'est le statut de
cette force (charge de bifurcation d'un modèle idéal) et la discussion de son inaccessibilité. Réponse
insuffisante typique : « non, à cause du coefficient de sécurité » — le coefficient de sécurité est
une décision réglementaire, pas la raison physique. Ce qui distingue : citer au moins deux des trois
causes (imperfections, plastification, fluage) et signaler que la ruine réelle est inférieure à $P_{cr}$, pas
supérieure.

**Question 37**

**Stratégie.** Décomposer la charge excentrée en une charge centrée plus un moment, et en tirer
les conséquences sur les sollicitations et sur le flambement.
**Rédaction.** Une charge $P_{v}$ appliquée à une distance $e$ du centre de gravité de la section est
statiquement équivalente à la superposition :

$\{P_{v}$ appliquée à l'excentricité $e\} \equiv \{P_{v}$ centrée $\} + \{$ un moment $M_{0} = P_{v} \cdot e\}.$

Conséquences :
— on passe de la **compression simple** à la **flexi** $\bigl($ **on compo** $\bigr)$ **sée** : la contrainte normale n'est plus
uniforme mais vaut $\sigma(y) = \frac{P_{v}}{S} + \frac{M_{0} y}{I} = \frac{P_{v}}{S} 1 + \frac{ey S}{I}$ , avec un maximum en compression

d'un côté et une réduction — voire une traction — de l'autre. La traction apparaît dès que $e$
dsourtbdétuonnonyoanuacremntér,asligdneifilae sfiescstuiroanti(opno;ur une section carrée de côté $a$ : $\vert e\vert > a/6$), ce qui, pour

— on aggrave le **flambement** : le moment initial $M_{0}$ vient s'ajouter au moment du second ordre
$P_{v}\Delta$, si bien que la déformée croît dès le premier chargement. Le poteau n'a plus de charge
de bifurcation nette : sa capacité portante est réduite et la courbe charge-déplacement est une
divergence continue;
— réglementairement, l'Eurocode 2 impose de toute façon de considérer une excentricité minimale
$e_{0} = max(h/30; 20 mm)$ — autrement dit, aucun poteau n'est jamais calculé en compression
strictement centrée.

Flexion composée : $N = P_{v}$ et $M_{0} = P_{v} e ;$
contraintes non uniformes, traction possible, flambement aggravé

$\square$

**Commentaire du correcteur.** L'attendu tient dans une équivalence statique : il faut l'écrire.
Répondre « il y aura de la flexion en plus » sans produire $M_{0} = P_{v} e$ ni discuter le diagramme de
contraintes est trop léger. La notion de noyau central — au-delà duquel la section se fissure — est
ce qui distingue un candidat qui a compris la flexion composée d'un candidat qui récite. Attention
à ne pas confondre l'excentricité géométrique (du point d'application) avec le déplacement latéral $\Delta$
du second ordre : ce sont deux contributions distinctes, qui s'additionnent.

**Question 38**

**Stratégie.** Rappeler que le flambement se produit dans le plan de moindre rigidité, et que
l'élancement se calcule donc dans deux directions.
**Rédaction.** Un poteau est un objet tridimensionnel : il peut flamber dans deux p principaux,
$\frac{lans}{I_{i}/S}$
selon $y$ ou selon $z$. Dans chaque plan, l'élancement vaut $\lambda_{i} = L_{cr,i}/i_{i}$ avec $i_{i} = \surd$ ; il dépend
donc de deux grandeurs directionnelles :
— la **longueur de flambement** $L_{cr}$, fixée par les conditions d'appui dans ce plan : rotulé-rotulé
$L_{cr} = L$, encastré-libre $L_{cr} = 2L$, encastré-rotulé $L_{cr} = 0,7L$, bi-encastré $L_{cr} = 0,5L$ (annexe 12);
— le **rayon de giration** $i$, fixé par la géométrie de la section dans ce plan.
Dire que « les conditions d'appui sont similaires dans les deux sens » signifie que $L_{cr,y} = L_{cr,z} =$
$L_{0}$ : la barre est articulée aux deux extrémités dans les deux plans principaux. C'est important à
mentionner pour deux raisons :
(i) **sans cette précision, le problème ne serait pas posé** : on ne pourrait pas choisir $L_{cr}$,
donc pas calculer $\lambda$;
(ii) **cela ramène la vérification à un seul calcul**. En effet, la section du poteau P0 est carrée
( $0,5 \times 0,5$ m, annexe 7 bis), donc $I_{y} = I_{z}$ et $i_{y} = i_{z}$. Conditions d'appui identiques et section
carrée $\Rightarrow \lambda_{y} = \lambda_{z}$ : les deux directions sont équivalentes, une seule vérification suffit. Si l'un
des deux ingrédients manquait — par exemple une section rectangulaire $0,25 \times 0,60$, ou un
contreventement présent dans un seul plan — il faudrait mener deux vérifications et retenir la
plus défavorable, c'est-à-dire celle de plus grand élancement.

Le flambement se produit dans le plan le plus élancé : il faut vérifier les deux directions;
ici $L_{cr,y} = L_{cr,z} = L_{0}$ et $i_{y} = i_{z} \Rightarrow$ un seul calcul suffit

$\square$

**Commentaire du correcteur.** La question paraît anodine; elle teste en réalité si le candidat a
compris que le flambement est un phénomène directionnel. La réponse minimale (« ça veut dire que
$L_{cr}$ est le même dans les deux sens ») ne vaut qu'un tiers des points; ce qui est attendu, c'est le «
pourquoi c'est important » : parce qu'un poteau flambe toujours selon son axe de plus faible inertie,

et que l'on doit donc s'assurer d'avoir traité le cas le plus défavorable. Bonus décisif : signaler que
la section carrée rend ici les deux directions équivalentes — c'est le lien à faire avec l'annexe 7 bis.

**Question 39**

**Stratégie.** Calculer successivement $L_{cr}$, $i$, $\lambda$, puis $f_{cd}$, $n$ et $\lambda_{lim}$, et conclure sur le critère de
l'annexe 12.
**Rédaction.** Données. Poteau P0 : section carrée $a = 0,50$ m (annexe 7 bis), hauteur libre
$L_{0} = 6,60$ m (annexe 11; l'annexe 7 bis indique une hauteur sous poutre de $6,62$ m, écart sans
incidence sur la conclusion), $P_{v} = 220$ kN, poids propre négligé.
Longueur de flambement. Poteau bi-articulé dans les deux sens (hypothèse imposée) : d'après le
premier cas de l'abaque de l'annexe 12,

$L_{cr} = L_{0} = 6,60 m.$

Caractéristiques de section.

$S = a^{2} = 0,25 m^{2}, I = \frac{a^{4}}{12} = \frac{0,5^{4}}{12} = 5,208 \times 10^{-3} m^{4},$

$i = \sqrt{2,083 \times 10^{-2}}\frac{I}{S} = \surd\frac{5,208 \times 10^{-3}}{0,25} = \surd = 0,1443 m \bigl(= \surd_{\frac{a}{12}}\bigr).$

Élancement.
$\lambda = \frac{L_{cr}}{i} = \frac{6,60}{0,1443} = 45,7.$

Élancement limite. Résistance de calcul du béton :
$f_{cd} = \frac{f_{ck}}{\gamma_{c}} = \frac{20}{1,5} = 13,33 MPa.$

Effort normal relatif :
$n = \frac{P_{v}}{S f_{cd}} = \frac{220 \times 10^{3} N}{0,25 m^{2} \times 13,33 \times 10^{6} Pa} = \frac{220 \times 10^{3}}{3,333 \times 10^{6}} = 0,066.$

Avec $A = 0,7$, $B = 1,1$, $C = 1$ (annexe 12) :

$20A C 20 \times 0, 1 \times 1$
$\lambda_{lim} = \surd_{\frac{B}{n}} = \surd_{\frac{7 \times 1,}{0,066}} = \frac{15,4}{0,2569} = 59,9.$

Conclusion. $\lambda = 45,7 < \lambda = 59,9$ :
$\frac{lim}{\lambda = 45,7 < \lambda_{lim} = 59,9 =\Rightarrow les effets du second ordre n'ont pas à être pris en compte}$

$\square$

$\frac{Grandeur Valeur Origine}{a (côté du poteau) 0,50 m annexe 7 bis (« Poteau P0 0.5x0.5m »)}$

$L_{0}$ **(hauteur libre) 6,60 m annexe 11**
$L_{cr} = L_{0}$ **6,60 m bi-articulé (annexe 12,** $1^{er}$ **cas)**
$S = a^{2}$ **0,250** $m^{2}$
$I = a^{4}\surd/ 5,21 \times 10^{-3} m^{4}$
$\frac{12}{12}$
$i = a/$ **0,1443 m**
$\lambda = L_{cr}/i$ 45,7
$f_{cd} = f_{ck}/\gamma_{c}$ **13,33 MPa** $f_{ck} = 20$ **MPa,** $\gamma_{c} = 1,5$
$n = P_{v}/(Sf_{cd}) \sqrt{n}$ **0,066** $P_{v} = 220$ **kN**
$\lambda_{lim} = 20ABC/$ 59,9 $A = 0,7$**,** $B = 1,1$**,** $C = 1$

Marge et sensibilité. La marge est de $24 \%$ sur $\lambda$, ce qui n'est pas considérable. Deux remarques
d'ingénieur :
$\sqrt{n}$
— $\lambda_{lim} \propto 1/$ : plus le poteau est peu chargé, plus $\lambda_{lim}$ est grand, donc plus il est tolérant à
l'élancement. Ici $n = 0,066$ est très faible (le poteau n'est comprimé qu'à $6,6 \%$ de sa capacité
en compression centrée) : c'est ce qui sauve la vérification;
— si l'on avait retenu la descente de charge réelle issue de la partie IV ( $R_{B} = 213$ kN sur la
seule poutre de file 2, mais le poteau reçoit aussi les niveaux supérieurs — la partie VI annonce
$Q = 190$ t en pied de poteau, soit $1900$ kN), alors $n = 0,57$, $\lambda_{lim} = 20,4$ et le critère serait
largement dépassé : les effets du second ordre devraient être pris en compte. Le résultat de cette
question est donc strictement lié à la valeur $P_{v} = 220$ kN imposée par l'énoncé, qui correspond
manifestement à la charge du seul niveau considéré et non à la descente de charge complète.
**Commentaire du correcteu** nq pièges numériques, tous classiques. Un : le rayon de gi-
$\frac{r. Ci}{I/S} 3$
ration — beaucoup écrivent $i = \surd$ puis calculent $I$ avec $bh /12$ en mélangeant centimètres et
mètres. Deux : l'homogénéité de $n$, qui est sans dimension ; si l'on trouve un $n$ de l'ordre de $10^{3}$, c'est
qu'on a oublié de convertir $f_{cd}$ en $N/m^{2}$ ou $P_{v}$ en newtons. Trois : la racine carrée au dénominateur
de $\lambda_{lim}$ — l'oublier donne $\lambda_{lim} = 233$ et une conclusion faussement rassurante. Quatre : le sens du
critère — l'annexe le donne explicitement, $\lambda < \lambda_{lim}$ signifie pas de second ordre; l'inverser transforme
une conclusion juste en conclusion fausse. Cinq : la longueur de flambement, à lire sur l'abaque en
cohérence avec l'hypothèse « doublement articulé » de l'énoncé — prendre $L_{cr} = 0,5L$ (bi-encastré,
ce que l'on serait tenté de faire en voyant un poteau de bâtiment monolithique) donnerait $\lambda = 22,9$
et une marge illusoire.
## Partie V — Confort de l'habitat : acoustique (Q.40 à Q.46)

**Question 40**

**Stratégie.** Relier la durée de réverbération à la perception : intelligibilité, niveau sonore, fatigue.
**Rédaction.** La durée de réverbération $T_{rev}$ est le temps que met le niveau sonore à décroître
de $60$ dB après extinction de la source, c'est-à-dire à être divisé par $10^{6}$ en énergie. Elle mesure la
persistance du son dans le local, donc la part d'énergie réverbérée (renvoyée par les parois) devant
l'énergie directe.
Son importance pour l'ambiance tient à trois effets :
— **intelligibilité de la parole.** Si $T_{rev}$ est trop grand, chaque syllabe se prolonge et masque la
suivante (effet de masquage temporel) : dans une salle de cours ou un bureau, le discours devient
confus. Le débit de la parole étant d'environ 4 syllabes/s, une réverbération supérieure à $\sim 1$ s
dégrade nettement la compréhension;
— **niveau sonore et effet « cocktail party ».** Un local réverbérant accumule l'énergie sonore : le
niveau ambiant monte, chacun élève la voix pour se faire entendre, ce qui monte encore le niveau
— une boucle bien connue des open spaces et des cantines. Elle génère fatigue, stress et perte de
concentration;
— **confort et usage.** $T_{rev}$ doit être adapté à la destination du local : court ( $0,4$ à $0,8$ s) pour un
bureau ou une salle de réunion où prime la parole, plus long ( $1,5$ à $2$ s) pour un auditorium
musical où l'on cherche l'enveloppement. Un local trop « mat » (réverbération quasi nulle) est
également désagréable, sensation d'espace étouffant.

$T_{rev}$ conditionne l'intelligibilité, le niveau sonore ambiant et la fatigue :
c'est le principal indicateur de confort acoustique interne

$\square$

**Commentaire du correcteur.** Réponse à ne pas bâcler malgré son apparente banalité : l'attendu est de citer au moins deux effets distincts, dont l'intelligibilité. Erreur fréquente : confondre

$T_{rev}$ (acoustique interne au local) avec l'isolement acoustique $D_{nT,A}$ (transmission entre locaux)
— ce sont deux problématiques indépendantes, traitées par des moyens différents (absorption pour
l'une, masse et désolidarisation pour l'autre). Ce qui distingue : préciser qu'il existe une valeur
optimale et non un « plus c'est bas, mieux c'est ».

**Question 41**

**Stratégie.** Relier le coefficient d'absorption à la longueur d'onde et aux mécanismes de dissipation.
**Rédaction.** Le coefficient $\alpha_{p}$ est le rapport de l'énergie absorbée à l'énergie incidente. Il dépend
de la fréquence parce que les mécanismes d'absorption sont eux-mêmes sélectifs en fréquence, et
parce que la longueur d'onde $\lambda = c/f$ varie de plus d'une décade sur les bandes considérées :
$\lambda(125 Hz) = \frac{340}{125} = 2,7 m, \lambda(4000 Hz) = \frac{340}{4000} = 8,5 cm.$

Phénomène physique principal — l'absorption poreuse par frottement visqueux. Dans un matériau
poreux ou fibreux (laine minérale, dalle de plafond acoustique), l'onde sonore met l'air en mouvement
dans les pores; le frottement visqueux de l'air contre les fibres dissipe l'énergie acoustique en chaleur.
Ce mécanisme n'est efficace que si le matériau se trouve dans une zone de forte vitesse particulaire,
c'est-à-dire à une distance de la paroi rigide de l'ordre de $\lambda/4$. Comme l'épaisseur de la dalle est fixe
(quelques centimètres), le critère $e \gtrsim \lambda/4$ est satisfait aux hautes fréquences et franchement violé
aux basses : d'où un $\alpha_{p}$ croissant avec $f$ ( $0,50 \rightarrow 0,95$ entre 125 et 4000 Hz sur la figure $n^{o}$ 6).

Autres phénomènes mobilisables. La résonance de plaque (le panneau, mis en vibration de flexion
sur son plénum, dissipe autour de sa fréquence propre — c'est le principe des absorbeurs membranaires, efficaces dans le grave); la résonance de Helmholtz (cavité d'air du plénum couplée aux
perforations de la dalle, absorbant sélectivement autour de la fréquence d'accord); et, plus généralement, la diffraction, qui rend une dalle « invisible » pour les ondes de grande longueur d'onde
devant sa dimension.
$\alpha_{p}(f)$ varie car $\lambda = c/f$ varie : l'absorption poreuse exige $e \gtrsim \lambda/4,$

efficace en aigu, inefficace en grave

$\square$

**Commentaire du correcteur.** La question demande explicitement de « citer un phénomène
physique mis en jeu » : le nommer (absorption poreuse par frottement visqueux, résonance de Helmholtz, ou résonance de membrane) est obligatoire. Réponse insuffisante : « parce que les matériaux
réagissent différemment selon les fréquences » — c'est une reformulation de la question. Ce qui distingue : le calcul de $\lambda$ aux deux extrémités du spectre, qui rend le raisonnement quantitatif en deux
lignes, et l'observation que la courbe de la figure $n^{o}$ 6 est bien croissante, signature d'un absorbant
poreux mince.

**Question 42**

**Stratégie.** Appliquer la méthode ISO 11654 de l'annexe 13 : reporter les $\alpha_{p}$ mesurés, calculer
les déviations défavorables par rapport à la courbe de référence, les sommer, translater la courbe de
référence jusqu'à ce que cette somme n'excède plus $0,1$, puis lire $\alpha_{w}$ à $500$ Hz sur la courbe corrigée.
**Rédaction.** Données. Courbe de référence ISO 11654 (document réponse $n^{o}$ 4) et coefficients
mesurés (figure $n^{o}$ 6, arrondis au pas de $0,05$ conformément à la norme) :

Bande d'octave (Hz) 125 250 500 1000 2000 4000
Courbe de référence ISO 11654 0,80 1,00 1,00 1,00 0,90 0,80
$\alpha_{p}$ mesuré (AMF Thermatex Acoustic) 0,50 0,45 0,60 0,85 0,95 0,95

Convention (annexe 13). La déviation est défavorable lorsque la valeur mesurée est inférieure à
la courbe de référence : on compte alors $d = \alpha_{réf} - \alpha_{p} > 0$. Elle est favorable dans le cas contraire
et n'est pas comptabilisée ( $d$ compté $0$).
Document réponse $n^{o}$ 5 — les trois itérations :

Bande d'octave (Hz) 125 250 500 1000 2000 4000 $\sum$ déviations défav.
Courbe de référence ISO 11654 0,80 1,00 1,00 1,00 0,90 0,80
$\alpha_{p}$ mesuré 0,50 0,45 0,60 0,85 0,95 0,95
Différence ( $1^{re}$ itération) 0,30 0,55 0,40 0,15 0 0 1,40

Référence corrigée de $-0,30$ 0,50 0,70 0,70 0,70 0,60 0,50
Différence ( $2^{e}$ itération) 0 0,25 0,10 0 0 0 0,35

Référence corrigée de $-0,35$ supplémentaires 0,15 0,35 0,35 0,35 0,25 0,15
Différence ( $3^{e}$ itération) 0 0 0 0 0 0 0

Après la première itération, $\sum d = 1,40 \gg 0,1$ : non conforme. Après la correction imposée de $-0,30$,
$\sum d = 0,35 > 0,1$ : toujours non conforme. Après la correction supplémentaire de $-0,35$ (translation
cumulée de $-0,65$), $\sum d = 0 \leq 0,1$ : conforme. Le coefficient pondéré se lit alors sur la courbe de
référence corrigée à $500$ Hz :
$\alpha_{w_dalle} = 1,00 - 0,65 = 0,35.$

$\alpha_{w_dalle} = 0,35$ (en suivant les corrections imposées par l'énoncé)

$\square$

$1$ **courbe de référence ISO 11654**
$\alpha_{p}$ **mesuré (courbe « jaune »)**
$0.9$ **référence** $-0,30$ **(** $\sum d = 0,35$**)**
$0.8$ **référence** $-0,65$ **(** $\sum d = 0$**)** $\Rightarrow \alpha_{w} = 0,35$
$\alpha$
t $0.7$
nei $0_{.6}$
c
ffie $0^{.5}$
o $0_{.4}$
C
$0.3$ **lecture à 500 Hz**
$0.2$
$0.1$
$0 500 1,000 1,500 2,000 2,500 3,000 3,500 4,000 4,500$
Bande d'octave (Hz)

**Remarque** (Point non conclu, signalé honnêtement)**.** La procédure normalisée de l'ISO 11654 prescrit de translater la courbe de référence par pas de $0,05$ et de s'arrêter au premier pas pour lequel la
somme des déviations défavorables devient inférieure ou égale à $0,1$. En appliquant strictement cette
règle sur ce jeu de mesures, on trouve : $\sum d = 0,50$ pour un décalage de $0,25$; $0,35$ pour $0,30$; $0,25$
pour $0,35$; $0,15$ pour $0,40$; et enfin $0,10$ pour un décalage de $0,45$, premier pas conforme — d'où
$\alpha_{w} = 1,00 - 0,45 = 0,55$, valeur qui correspond d'ailleurs à celle annoncée par les fabricants pour
ce type de dalle minérale. La valeur $0,35$ obtenue ci-dessus résulte des corrections $-0,30$ puis $-0,35$
imposées par l'énoncé, comprises comme cumulatives (seule lecture qui rende la troisième itération
conforme). Je retiens $\alpha_{w_dalle} = 0,35$ pour rester fidèle au cheminement demandé, en signalant que
la valeur normative est $0,55$; les conclusions des questions 44 et 45 sont, on le verra, inchangées dans
les deux cas.

**Commentaire du correcteur.** Quatre pièges. Un : compter les déviations favorables — la
norme ne comptabilise que les défavorables, donc les cases de 2000 et 4000 Hz valent $0$ et non $-0,05$

et $-0,15$; les compter en négatif ferait chuter la somme artificiellement et donnerait un $\alpha_{w}$ surévalué.
Deux : le sens de la translation — on abaisse la courbe de référence pour l'amener au niveau du
produit, on ne remonte jamais le produit. Trois : la lecture finale se fait à $500$ Hz et à $500$ Hz
seulement, sur la courbe de référence corrigée — et non sur la courbe mesurée, qui vaut $0,60$ à cette
fréquence. Quatre : ne pas confondre $\alpha_{w}$ (indice pondéré, valeur unique, sans dimension, arrondie
au pas de $0,05$) avec $\alpha_{p}(f)$ (valeurs par bande). Ce qui distingue une copie sérieuse : signaler la
divergence entre la règle générale de la norme et les corrections imposées par l'énoncé, plutôt que de
faire semblant qu'elles coïncident.

**Question 43**

**Stratégie.** Interpréter $\alpha = 0,05$ comme la fraction d'énergie absorbée, et en déduire le comportement du linoléum.
**Rédaction.** Par définition, $\alpha_{p}$ est la fraction de l'énergie acoustique incidente qui n'est pas
renvoyée dans le local : $\alpha = 0$ correspond à une paroi parfaitement réfléchissante, $\alpha = 1$ à une paroi
parfaitement absorbante (une fenêtre ouverte, par exemple).
Pour le linoléum, $\alpha_{p_sol} = 0,05$ signifie que **seulement** $5 \%$ **de l'énergie incidente est absor-**bée, et $95 \%$ est réfléchie vers le local. C'est un coefficient très faible : le linoléum est un matériau
dense, lisse et non poreux, posé en pleine adhérence sur une chape rigide. L'onde sonore ne peut
pas y pénétrer (pas de porosité ouverte, donc pas de frottement visqueux possible), le revêtement ne
peut pas non plus vibrer (il est collé sur un support massif, donc pas de dissipation par résonance
de membrane). Il se comporte acoustiquement comme une paroi rigide.
Ordre de grandeur comparatif : béton brut $0,02$; carrelage $0,02$; linoléum $0,05$; moquette épaisse
$0,30$ à $0,50$; dalle acoustique de plafond $0,55$ à $0,90$.

$\alpha_{p_sol} = 0,05 :$ seulement 5 % d'absorption, 95 % de réflexion
— matériau acoustiquement réfléchissant

$\square$

Cela justifie a posteriori l'hypothèse simplificatrice de l'énoncé (« nous négligerons l'absorption
du sol ») : $\alpha_{p_sol}S_{sol} = 0,05 \times 16,1 = 0,81 m^{2}$, contre $\alpha_{w_dalle}S_{dalle} = 5,64 m^{2}$ pour le plafond —
le sol pèse $13 \%$ de l'aire d'absorption équivalente, ce qui n'est pas rien mais reste du second ordre.
Cela justifie aussi la Q.46 : remplacer le linoléum est le levier le plus évident si l'on veut gagner de
l'absorption sans toucher au plafond.
**Commentaire du correcteur.** L'attendu est double : la valeur numérique interprétée ( $5 \%$
absorbé, $95 \%$ réfléchi) et le pourquoi matériau (dense, non poreux, collé). Une réponse « c'est faible
» sans le complément à $1$ ni la justification physique n'est pas une interprétation. Ce qui distingue :
la mise en perspective avec d'autres revêtements et le lien explicite avec l'hypothèse de calcul de
l'énoncé.

**Question 44**

**Stratégie.** Écrire la formule de Sabine avec la seule absorption du plafond, la comparer à l'objectif réglementaire de l'annexe 14 pour le local considéré, et en tirer une inégalité sur $\alpha_{w_dalle}$.
**Rédaction.** Caractéristiques du local (annexe 15) : bureau des enseignants FI05-1M, surface au
sol $S = 16,1 m^{2}$, hauteur sous faux plafond $HSFP = 3,1$ m, d'où

$V = 16,1 \times 3,1 = 49,91 m^{3}, S_{dalle} = 16,1 m^{2}.$

Objectif réglementaire (annexe 14, bâtiment 2 « La Fabrique », ligne « Bureaux collectifs : bureaux

des enseignants permanents ») : l'objectif retenu est

$T_{rev} \leq 0,6 s$ (local meublé non occupé)$.$

Critère. L'énoncé impose de négliger l'absorption du sol et des murs/plafond hors dalle, et de
considérer la salle vide :

$T_{rev} = \frac{0,16V}{\sum\alpha_{i}S_{i}} = \leq 0,6 s \Leftarrow\Rightarrow \alpha_{w_dalle} \geq \frac{0,16V}{0,6 \times S_{dalle}}.$
$0,16V$
$\alpha_{w_dalle} S_{dalle}$

Numériquement :
$\alpha_{w_dalle} \geq \frac{0,16 \times 49,91}{0,6 \times 16,1} = \frac{7,986}{9,66} = 0,827.$

Critère : $\alpha_{w_dalle} \geq 0,83$ (soit $\alpha_{w} \geq 0,85$ au pas de $0,05)$

$\square$

Conclusion sur le choix du bureau d'étude. La dalle AMF Thermatex Acoustic retenue présente
$\alpha_{w_dalle} = 0,35$ (Q.42, cheminement de l'énoncé) — ou $0,55$ selon la lecture stricte de l'ISO 11654,
ou encore $0,60$ si l'on prenait directement la valeur mesurée à $500$ Hz. Dans les trois cas, on est très
en dessous du critère $0,83$ :

$T_{rev} = \frac{7,986}{0,35 \times 16,1} = 1,42 s ($ ou $0,90 s avec \alpha_{w} = 0,55),$

contre $0,6$ s exigées. **Le choix du bureau d'étude ne permet pas, à lui seul, de satisfaire**
**l'objectif** : il faudrait soit une dalle nettement plus performante ( $\alpha_{w} \geq 0,85$, ce qui existe : dalles
à haute absorption, plénum accru), soit compléter par d'autres surfaces absorbantes (traitement
mural, sol souple absorbant, mobilier). C'est précisément la piste ouverte par la Q.46.

**Remarque.** Ce résultat est cependant à relativiser : l'hypothèse de l'énoncé — négliger toute absorption autre que celle du plafond, murs, sol, mobilier compris — est très conservatrice. Dans un
calcul réel, les murs ( $\alpha \simeq 0,05$ sur $\sim 37 m^{2}$), le sol ( $0,05$ sur $16,1 m^{2}$) et le mobilier apportent
$2$ à $3 m^{2}$ d'absorption équivalente supplémentaires, ce qui ramènerait $T_{rev}$ à environ $1,0$ s avec
$\alpha_{w} = 0,35$ et $0,72$ s avec $\alpha_{w} = 0,55$. La conclusion de non-conformité reste valable, mais l'écart est
moins spectaculaire.

**Commentaire du correcteur.** Trois pièges. Un : le choix de la ligne dans l'annexe 14. Le
local est un « bureau des enseignants », donc la ligne « bureaux collectifs : bureaux des enseignants
permanents » ( $T_{r} \leq 0,6$ s) et non « bureaux individuels » ( $T_{r} \leq 0,8$ s) — l'écart de conclusion n'est
pas anodin puisqu'il change le critère de $0,83$ à $0,62$. Deux : le volume, à calculer avec la hauteur
sous faux plafond $3,1$ m indiquée sur la coupe, et non avec une hauteur d'étage supposée. Trois :
le sens de l'inégalité — $T_{rev}$ est inversement proportionnel à $\alpha$, donc « $T_{rev}$ plus petit » signifie «
$\alpha$ plus grand »; inverser donne un critère $\alpha \leq 0,83$, satisfait par n'importe quoi, et une conclusion
diamétralement fausse. Ce qui distingue : conclure explicitement sur le choix du BE, comme l'énoncé
le demande, au lieu de s'arrêter à l'inégalité.

**Question 45**

**Stratégie.** Ajouter l'aire d'absorption équivalente des occupants à celle du plafond, et réappliquer Sabine.
**Rédaction.** Chaque personne apporte une aire d'absorption équivalente $\alpha_{per}\times S_{per} = 0,7\times0,5 =$
$0,35 m^{2}$. Pour $30$ personnes :

$A_{personnes} = 30 \times 0,35 = 10,50 m^{2}.$

Aire d'absorption équivalente totale de la salle comble :

$\sum\alpha_{i}S_{i} = \alpha_{w_dalle} S_{dalle} +A_{personnes} = 16,135 m^{2}.$
$\{_{0,35\times16}\}_{,}\{_{1=5,635}\} \{ 1_{0}\}_{,}\{_{50} \}$

D'où
$T_{rev}^{comble} = \frac{0,16 \times 49,91}{16,135} = \frac{7,986}{16,135} = 0,495 s.$

$T_{rev}^{comble} \simeq 0,50 s ($ contre $1,42 s$ à vide$)$

$\square$

Configuration $\sum\alpha_{i}S_{i}$ ( $m^{2}$) $T_{rev}$ (s) Objectif $0,6$ s

Salle vide, $\alpha_{w} = 0,35$ 5,64 1,42 non satisfait
Salle comble (30 pers.), $\alpha_{w} = 0,35$ 16,14 0,50 satisfait
Salle vide, $\alpha_{w} = 0,55$ (lecture ISO stricte) 8,86 0,90 non satisfait
Salle comble, $\alpha_{w} = 0,55$ 19,36 0,41 satisfait

Lecture. Les occupants apportent à eux seuls $10,5 m^{2}$ d'absorption, soit presque le double du
plafond : ils divisent le temps de réverbération par $2,9$. Ce résultat est physiquement juste (les
vêtements et les cheveux sont d'excellents absorbants poreux) mais il ne doit pas servir à conclure
à la conformité : l'annexe 14 précise en titre de colonne « **Locaux meublés non occupés** ». La
réglementation impose délibérément de vérifier le cas le plus défavorable, salle vide, car un local
ne doit pas dépendre de son taux d'occupation pour être confortable. **La conclusion de la Q.44**
**reste donc valable : le plafond seul est insuffisant.**

**Remarque.** $30$ personnes dans $16,1 m^{2}$ représentent $0,54 m^{2}$ par personne, soit une densité d'entassement irréaliste pour un bureau (les $0,5 m^{2}$ annoncés comme « surface couverte moyenne par
personne » sont la projection au sol d'un corps, non l'espace de travail). Il faut le signaler : l'hypothèse
est là pour faire calculer, pas pour décrire un usage réel.

**Commentaire du correcteur.** Deux pièges. Le premier : oublier de conserver l'absorption du
plafond en ajoutant celle des personnes — on ne remplace pas, on ajoute. Le second : appliquer $\alpha_{per} =$
$0,7$ comme si c'était une aire, alors que c'est un coefficient qu'il faut multiplier par $0,5 m^{2}$ puis par le
nombre de personnes; l'oubli du $0,5$ donnerait $A = 21 m^{2}$ et $T_{rev} = 0,30$ s. Ce qui distingue une bonne
copie : signaler que ce résultat favorable ne vaut pas conformité, puisque l'objectif réglementaire porte
sur le local non occupé — le correcteur attend cette lucidité, car c'est exactement le raisonnement
qu'un acousticien doit tenir face à un maître d'ouvrage.

**Question 46**

**Stratégie.** Écrire deux fois la formule de Sabine — pour la situation de la Q.45 et pour la
situation optimisée — et éliminer l'aire d'absorption des personnes entre les deux.
**Rédaction.** Situation de référence (Q.45) : salle comble, plafond seul absorbant.

$T_{rev} = =\Rightarrow \alpha_{w_dalle}S_{dalle} + A_{personnes} = \frac{0,16V}{T_{rev}}.$ (1)
$0,16V$
$\alpha_{w_dalle}S_{dalle} + A_{personnes}$

Situation optimisée : on remplace le linoléum (absorption négligée) par un revêtement de coefficient $\alpha_{w_new}$ posé sur $S_{new}$, et l'on vise $T_{optimal} = \beta V^{1/3}$.

$0,16V 1_{/3}$
$T_{optimal} = = \beta V ,$
$\alpha_{w_dalle}S_{dalle} + A_{personnes} + \alpha_{w_new}S_{new}$

d'où
$\alpha_{w_dalle}S_{dalle} + A_{personnes} + \alpha_{w_new}S_{new} = \frac{0,16V}{\beta V^{1/3}} = \frac{0,16V^{2/3}}{\beta}.$ (2)

Élimination. En retranchant (1) de (2) :

$\alpha_{w_new} S_{new} = \frac{0,16V^{2/3}}{\beta} - \frac{0,16V}{T_{rev}} = 0,16V^{2/3} \Bigl(\frac{1}{\beta} - \frac{V^{1/3}}{T_{rev}}\Bigr),$

puisque $V = V^{2/3} \cdot V^{1/3}$. Finalement

$\alpha_{w_new} = \frac{0,16}{S_{new}} V^{2/3} \Bigl(\frac{1}{\beta} - \frac{V^{1/3}}{T_{rev}}\Bigr)$

$\square$

On retrouve exactement la structure de l'expression proposée par l'énoncé, à ceci près que le terme
additif $\alpha_{w_dalle}$ qui y figure n'apparaît pas dans ma démonstration. Deux lectures sont possibles et
je les signale plutôt que de forcer le résultat :
— si $T_{rev}$ désigne, comme en Q.45, le temps de réverbération de la salle comble plafond absorbant
inclus, l'élimination est exacte et le terme $+\alpha_{w_dalle}$ est en trop;
— pour le faire apparaître, il faudrait que $T_{rev}$ désigne le temps de réverbération de la salle comble
sans contribution $2d_{/}u_{3} \Bigl($ plafond ( $0\Bigr),16V/T_{rev} = A_{personnes}$ seul); on obtiendrait alors $\alpha_{w_new} =$
$-\alpha_{w_dalle} + \frac{0,16}{Snew}V \frac{1}{\beta} - \frac{V^{1/3}}{Trev}$ , avec un signe moins, en utilisant $S_{new} = S_{dalle}$.

Aucune des deux lectures ne redonne littéralement le signe « $+$ » de l'énoncé; je conserve la forme
démontrée ci-dessus, dont la vérification dimensionnelle et le cas limite sont corrects (voir ci-dessous),
et je signale l'écart.
Contrôles. (i) Homogénéité : $0,16$ est en $s/m$, $V^{2/3}$ en $m^{2}$, $S_{new}$ en $m^{2}$, $1/\beta$ en $m/s$ (puisque
$\beta = T/V^{1/3}$ est en $s \cdot m^{-1}$), et $V^{1/3}/T_{rev}$ également en $m/s$ : le produit est bien sans dimension. $\checkmark$
(ii) Cas limite : si $\beta V^{1/3} = T_{rev}$, c'est-à-dire si l'objectif est déjà atteint, la parenthèse s'annule et
$\alpha_{w_new} = 0$ — aucun traitement de sol n'est nécessaire. $\checkmark$ (iii) Signe : pour que $\alpha_{w_new} > 0$, il faut
$\beta V^{1/3} < T_{rev}$, c'est-à-dire que l'objectif soit plus exigeant que la situation actuelle — ce qui est bien
le sens d'une optimisation. $\checkmark$

Application indicative. Avec $V = 49,91 m^{3}$ ( $V^{1/3} = 3,68$ m, $V^{2/3} = 13,55 m^{2}$), $S_{new} = S_{dalle} =$
$16,1 m^{2}$, $T_{rev} = 0,495$ s (Q.45), et en visant $T_{optimal} = 0,40$ s (soit $\beta = 0,40/3,68 = 0,1087 s/m$) :

$\alpha_{w_new} = \frac{0,16 \times 13,55}{16,1} \bigl(\frac{1}{0,1087} - \frac{3,68}{0,495}\bigr) = 0,1347(9,20 - 7,43) = 0,238.$

Un sol souple à $\alpha_{w} \simeq 0,25$ (moquette rase, sol textile) suffirait donc à ramener la salle comble de
$0,50$ s à $0,40$ s.
**Commentaire du correcteur.** La question est une pure manipulation algébrique : la seule
méthode fiable est d'écrire deux équations de Sabine et de soustraire, plutôt que de tenter d'assembler
le résultat par reconnaissance de forme. Deux pièges. Un : oublier $A_{personnes}$ dans l'une des deux
écritures, ce qui casse l'élimination. Deux : rater le passage $V = V^{2/3}V^{1/3}$, qui est l'astuce de mise
en forme. Enfin, ce qui distingue une copie honnête : signaler l'écart avec l'expression proposée par
l'énoncé, avec le calcul qui le documente, plutôt que d'ajouter un terme $\alpha_{w_dalle}$ « parce que c'est
écrit dans la question ». Les contrôles d'homogénéité et de cas limite sont ici ce qui permet d'affirmer
que l'expression démontrée est la bonne.

## Partie VI — Étude de fondation (Q.47 à Q.50)

**Question 47**

**Stratégie.** Classer les fondations par profondeur relative $D/B$ et par mode de transmission des
charges, en donnant pour chaque famille les ouvrages types et le domaine d'emploi.
**Rédaction.** On distingue trois familles, selon l'élancement $D/B$ ( $D$ profondeur d'encastrement,
$B$ largeur de la fondation) et selon le mode de reprise des efforts :

1. **Les fondations superficielles** ( $D/B < 4$ à $5$). La charge est transmise au sol uniquement par
la base, en pression, dans les couches de surface. On y trouve :
— la semelle isolée (carrée ou rectangulaire) sous un poteau — c'est le cas étudié ici;
— la semelle filante (continue) sous un mur ou un voile;
— le radier général, dalle épaisse couvrant toute l'emprise, employé quand la somme des semelles
couvrirait déjà plus de la moitié de la surface, ou quand on cherche à uniformiser les tassements,
ou encore comme cuvelage sous nappe.
Domaine d'emploi : bon sol proche de la surface, charges modérées.
2. **Les fondations semi-profondes** ( $4 \lesssim D/B \lesssim 6$ à $10$) : puits, barrettes courtes, semelles sur
gros béton. Elles traversent une couche de mauvaise qualité pour atteindre un horizon porteur
situé à quelques mètres.
3. **Les fondations profondes** ( $D/B > 6$ à $10$). La charge est reprise à la fois par la pointe et par
le frottement latéral sur le fût :
— pieux (forés, battus, vissés, moulés en place, préfabriqués);
— barrettes (pieux de section rectangulaire exécutés à la benne);
— micropieux ( $\varnothing < 250$ mm), employés en reprise en sous-œuvre ou en accès difficile.

Domaine d'emploi : sol de surface médiocre, fortes charges, présence de nappe, reprise d'efforts
de traction ou horizontaux.

Superficielles $(D/B < 5) \cdot$ semi-profondes $(5 < D/B < 10) \cdot$ profondes $(D/B > 10)$
$\square$

**frottement**

**bon sol**

**pointe**
**semelle isolée semelle filante radier puits pieux**

**Commentaire du correcteur.** L'énoncé demande « quelques lignes » : il ne s'agit pas de tout
dire, mais de structurer. Le critère de classement ( $D/B$, et mode de reprise pointe/frottement) est ce
qui est réellement évalué; une liste d'ouvrages sans critère (« semelles, radiers, pieux, micropieux »)
vaut la moitié. Erreur classique : oublier la famille intermédiaire (puits, semi-profondes), ou classer le
radier dans les fondations profondes sous prétexte qu'il « descend bas ». Ce qui distingue : préciser le
domaine d'emploi de chaque famille, c'est-à-dire montrer qu'on sait choisir et pas seulement nommer.

**Question 48**

**Stratégie.** Déterminer la largeur $B$ de la semelle carrée, la profondeur d'encastrement $D$ à partir
des cotes NGF, en déduire la profondeur d'investigation $z_{0} = D+ \frac{2}{3}B$, puis lire $p_{l}^{\ast}$ à cette profondeur

sur le log pressiométrique du sondage SP18.
**Rédaction.** Largeur de la semelle. Semelle carrée de surface $S = 3,24 m^{2}$ :

$\sqrt{3,24}$
$B = = 1,80 m.$

Profondeur d'encastrement. Terrain naturel (tête de sondage) à la cote $62,50$ NGF; assise de
fondation ancrée à $60,66$ NGF :

$D = 62,50 - 60,66 = 1,84 m.$

Contrôle de l'ancrage exigé : les remblais/terre végétale ont une épaisseur moyenne de $0,50$ m, donc
le toit des éboulis de pente est à $62,00$ NGF; l'assise à $60,66$ NGF est donc ancrée de $62,00-60,66 =$
$1,34$ m dans les éboulis, ce qui satisfait largement la préconisation d'un ancrage d'au moins $0,50$ m.
$\checkmark$

Profondeur d'investigation.

$z_{0} = D + \frac{2}{3}B = 1,84 + \frac{2}{3} \times 1,80 = 1,84 + 1,20 = 3,04 m$ sous le terrain naturel$,$

soit la cote $62,50 - 3,04 = 59,46$ NGF.

Lecture du log SP18 (annexe 16). À cette profondeur, on se situe dans l'horizon « sable plus ou
moins argileux gris jaune vert pâle » (de $2,20$ à $5,30$ m). Les mesures pressiométriques encadrantes
de la colonne $p_{l}^{\ast}$ donnent $p_{l}^{\ast} \simeq 0,92$ MPa vers $2,9$ m et $p_{l}^{\ast} \simeq 1,33$ MPa vers $4,7$ m. Une interpolation
linéaire à $z_{0} = 3,04$ m donne $p_{l}^{\ast} \simeq 0,95$ MPa; par prudence (la valeur la plus faible commande, et
le fuseau de mesures est dispersé dans cet horizon), on retient la valeur mesurée la plus proche et la
plus défavorable :
$p_{le}^{\ast} = p_{l}^{\ast}(z_{0}) \simeq 0,92 MPa$

$\square$

$Q = 190$ **t**

**colonne** $p_{l}^{\ast}$ **du SP18**
**62,50 NGF — TN 0 1 2** $p_{l}^{\ast}$ **(MPa)**
**remblais 62,00 — toit éboulis**

**éb** $4$ **moulis**
$8,1$
$\frac{=}{D B = 1,80 m 2 B = 1,20}$ **60,30 — sable arg.**
**sable arg.** $3$
$z_{0} = 3,04$ **m** $\rightarrow p_{le}^{\ast} = 0,92$ **MPa** $\simeq 0,92$**–** $0,95$

$z$ **(m)**

**Commentaire du correcteur.** Quatre pièges, tous de lecture. Un : confondre la surface $S =$
$3,24 m^{2}$ avec la largeur — il faut extraire la racine, $B = 1,80$ m, puisque la semelle est carrée. Deux :
la profondeur $D$ se calcule par différence de cotes NGF; on notera que l'énoncé annonce une tête de
sondage à $62,50$ NGF alors que le cartouche du log SP18 indique $Z = 62,70$ m — l'écart de $20$ cm
déplace $z_{0}$ de $3,04$ à $3,24$ m et ne change pas la valeur lue de $p_{l}^{\ast}$ ; il faut signaler cette incohérence de
l'énoncé plutôt que de l'ignorer. Trois : lire la colonne $p_{l}^{\ast}$ (pression limite nette) et non $p_{f}^{\ast}$ (pression
de fluage), qui figure juste à côté et vaut environ la moitié — l'erreur diviserait $q_{u}$ par deux. Quatre :
appliquer la formule $z_{0} = D + \frac{2}{3}B$ en oubliant $D$, ce qui ramènerait la lecture dans les remblais.
Ce qui distingue une copie sérieuse : vérifier explicitement que la préconisation d'ancrage de $0,50$ m
dans les éboulis est respectée, ce que l'énoncé mentionne sans le demander.

**Question 49**

**Stratégie.** Calculer la pression admissible $q_{u}$, en déduire la charge admissible $Q_{adm} = q_{u}S$,
comparer à la charge réelle via le coefficient de sécurité $F = Q_{adm}/Q$, et conclure sur le respect de
$F = 2$.
**Rédaction.** Pression admissible. Avec $K_{p} = 0,85$, $p_{le}^{\ast} = 0,92$ MPa et $\gamma D$ négligé (hypothèse de
l'énoncé) :
$q_{u} = K_{p} p_{le}^{\ast} + \gamma D \simeq 0,85 \times 0,92 = 0,782 MPa = 782 kPa.$

Charge admissible de la semelle actuelle.

$Q_{adm} = q_{u} S = 0,782 \times 10^{6} Pa \times 3,24 m^{2} = 2,534 \times 10^{6} N = 2534 kN.$

Charge réellement appliquée. $Q = 190$ t. En prenant $g = 9,81 m/s^{2}$, $Q = 190 \times 10^{3} \times 9,81 =$
$1864 kN$; avec l'approximation courante $1 t \simeq 10 kN$, $Q = 1900 kN$. On retient la valeur défavorable
$Q = 1900$ kN.
Coefficient de sécurité obtenu.

$F = \frac{Q_{adm}}{Q} = \frac{2534}{1900} = 1,33.$

$F = 1,33 < 2 =\Rightarrow$ la sécurité vis-à-vis de la rupture du sol n'est **pas** assurée
$\square$

Conclusion. La semelle de $1,80 \times 1,80$ m est **insuffisante**. Elle ne « casse » pas immédiatement
— la contrainte appliquée $q_{appliquée} = Q/S = 1900/3,24 = 586 kPa$ reste inférieure à $q_{u} = 782 kPa$
— mais la marge n'est que de $33 \%$ là où le règlement en exige $100 \%$. Or cette marge doit couvrir :
la dispersion des caractéristiques du sol (le fuseau des $p_{l}^{\ast}$ mesurés sur SP18 varie de $0,92$ à $1,51$ MPa
dans les cinq premiers mètres), l'incertitude sur la descente de charge, les hétérogénéités entre points
de sondage, et le risque de tassement excessif bien avant la rupture. On est donc en situation non
conforme, et il faut redimensionner.
**Commentaire du correcteur.** Trois pièges. Un : les unités. $q_{u}$ est en MPa, $S$ en $m^{2}$ : $1 MPa\times$
$1 m^{2} = 1 MN = 1000$ kN. Une erreur de $10^{6}$ ici est fréquente et rend le résultat ininterprétable.
Deux : la conversion des tonnes en kN — $190$ t n'est pas $190$ kN mais $1900$ kN; l'oubli du facteur
$\simeq 10$ donnerait $F = 13$ et une conclusion euphorique. Trois : le sens du coefficient de sécurité — $F$
est le rapport de la capacité à la sollicitation, il doit être supérieur au seuil; annoncer « $F = 1,33$,
c'est supérieur à 1, donc ça tient » ignore que le règlement exige $2$. Ce qui distingue une copie
d'ingénieur : expliquer à quoi sert la marge de sécurité (dispersion du sol, tassements) plutôt que de
constater mécaniquement l'inégalité.

**Question 50**

**Stratégie.** Inverser la relation $F = q_{u}S/Q$ pour obtenir la surface minimale, en déduire $B$,
puis vérifier que la solution reste cohérente (itération sur $z_{0}$ qui dépend de $B$, contrôle du caractère
superficiel de la fondation).
**Rédaction.** Surface nécessaire. On impose $F \geq 2$ :

$F = \frac{q_{u} S}{Q} \geq 2 =\Rightarrow S \geq \frac{2Q}{q_{u}} = \frac{2 \times 1900 kN}{782 kPa} = 4,86 m^{2},$

soit, pour une semelle carrée, $\sqrt{4,86}$
$B \geq = 2,20 m.$

Itération. Augmenter $B$ déplace la profondeur d'investigation $z_{0} = D+ \frac{2}{3}B$ vers le bas, donc vers
des sols plus résistants : avec $B = 2,30$ m, $z_{0} = 1,84 + 1,53 = 3,37$ m et le log donne $p_{l}^{\ast} \simeq 1,0$ MPa,

d'où $q_{u} = 0,85$ MPa. Le calcul est donc légèrement conservateur, ce qui va dans le sens de la sécurité;
l'itération converge immédiatement.
Solution retenue. On adopte une valeur constructive arrondie au décimètre supérieur :

Semelle carrée $2,30 \times 2,30 m (S = 5,29 m^{2}),$ ancrée à $60,66 NGF (D = 1,84 m)$

$\square$

Vérifications de la solution.

Semelle initiale $1,80 \times 1,80$ Semelle retenue $2,30 \times 2,30$
$S$ ( $m^{2}$) 3,24 5,29
$z_{0} = D + 3^{2}B$ (m) 3,04 3,37
$p_{le}^{\ast}$ lu (MPa) 0,92 0,92 (conservatif)
$q_{u} = K_{p} p_{le}^{\ast}$ (kPa) 782 782
$q_{appliquée} = Q/S$ (kPa) 586 359
$Q_{adm} = q_{u}S$ (kN) 2534 4137
$F = Q_{adm}/Q$ **1,33 2,18**
Conforme à $F \geq 2$? non **oui**

Contrôles complémentaires.
— Caractère superficiel : $D/B = 1,84/2,30 = 0,80 < 5$ : la fondation reste bien une fondation
superficielle, cohérente avec l'hypothèse de départ et avec la formule $q_{u} = K_{p}p_{le}^{\ast} + \gamma D$ utilisée
(méthode pressiométrique pour fondations superficielles). $\checkmark$
— Débord et hauteur : pour un poteau $0,50 \times 0,50$ m, le débord est $(2,30 - 0,50)/2 = 0,90$ m; la
règle de la semelle rigide impose une hauteur utile $d \geq (B - a)/4 = 0,45$ m, soit une hauteur
totale de l'ordre de $0,55$ m.
— Point non traité, signalé : le dimensionnement ci-dessus n'assure que la sécurité vis-à-vis du
poinçonnement du sol. Il resterait à vérifier (i) le **tassement** — critère souvent plus contraignant
que la portance dans les sols sableux, à évaluer par la méthode pressiométrique de Ménard à
partir des modules $E_{m}$ du log ( $E_{m} = 10,8$ à $15,1$ MPa dans l'horizon d'assise, valeurs modestes);
(ii) les **tassements différentiels** avec les fondations voisines; (iii) le **ferraillage** de la semelle
(méthode des bielles). Ces vérifications sortent du périmètre de l'énoncé, mais les passer sous
silence donnerait une fausse impression d'exhaustivité.
**Commentaire du correcteur.** Le piège principal est de conclure sans redimensionner : la
question demande « une solution définitive pour les dimensions », donc un chiffre, pas un constat.
Second piège : oublier que $q_{u}$ dépend elle-même de $B$ à travers $z_{0}$ — une itération, même sommaire,
est ce qui distingue une démarche de projet d'un calcul mécanique. Troisième : proposer $B = 2,204$ m;
une semelle se coffre au centimètre ou au décimètre, il faut arrondir vers le haut à une valeur
constructive. Enfin, mentionner que la portance n'est pas le seul critère (tassement, tassements
différentiels, ferraillage) est exactement le réflexe attendu d'un futur technicien supérieur : dans un
vrai projet, c'est le tassement qui aurait probablement commandé le dimensionnement.

## Synthèse des résultats numériques

Partie Grandeur Valeur
II DJU annuel de chauffage (Q.1) $2427 \circ$ C $\cdot$ j (imposé : 2500)
II Énergie de chauffage, parois opaques (Q.3) $192000$ kWh/an
II Gain pour $U_{p} = 0,4$ (Q.4) $38400$ kWh/an, $7296$ £/an
II Déperdition totale du bâtiment (Q.9) $107,5$ kW
III Épaisseur d'isolant / du mur (Q.11) 15 cm / 52 cm ( $R = 5,20$)
III Densité de flux à travers le mur (Q.17) $4,62$ W/ $m^{2}$
III Diffusivité équivalente (Q.23) $7,8 \times 10^{-8} m^{2}$/s
III Temps caractéristique mode 1 (Q.24) $3,5 \times 10^{5}$ s $= 4$ jours

IV Charge linéique ELU (Q.27) $30$ kN/m (imposé : 31)
IV Moment sur appui B (Q.31) $-126,36$ kN $\cdot$ m
IV Moment maxi en travée BC (Q.32) $+94,6$ kN $\cdot$ m
IV Réactions $R_{A}/R_{B}/R_{C}/R_{D}$ (Q.33) $37,3/213,1/203,6/17,3$ kN
IV Flèche mi-travée BC (Q.34) $409,4/EI_{z}$ (kN $\cdot m^{3}$)
IV Élancement / limite (Q.39) $45,7 < 59,9$ : pas de $2^{d}$ ordre

V Coefficient pondéré de la dalle (Q.42) $0,35$ (ISO strict : $0,55$)
V Critère à respecter (Q.44) $\alpha_{w} \geq 0,83$ : non satisfait
V $T_{rev}$ salle comble (Q.45) $0,50$ s
VI Pression limite sous fondation (Q.48) $p_{le}^{\ast} = 0,92$ MPa
VI Coefficient de sécurité initial (Q.49) $F = 1,33 < 2$ : insuffisant
VI Semelle retenue (Q.50) $2,30 \times 2,30$ m, $F = 2,18$

**Bilan de l'épreuve.** Trois des cinq parties se terminent par un constat de non-conformité ou un
redimensionnement : le choix acoustique du bureau d'étude ne tient pas l'objectif de $0,6$ s (partie
V), la semelle initiale n'offre que la moitié de la sécurité exigée (partie VI), et le poste « renouvellement d'air » représente à lui seul la moitié des déperditions (partie II). C'est la marque d'un sujet
professionnel bien construit : le calcul n'est jamais une fin, il sert à instruire une décision. Les deux
parties qui se concluent favorablement — la poutre continue, dont l'hyperstaticité divise par deux
le moment en travée, et le poteau, dont l'élancement reste sous la limite — le font avec des marges
qu'il faut savoir chiffrer ( $24 \%$ sur $\lambda$) plutôt que se contenter d'un « c'est vérifié ».
