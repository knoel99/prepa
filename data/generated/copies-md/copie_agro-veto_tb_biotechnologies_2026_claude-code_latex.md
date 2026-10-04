# Corrigé — Épreuve de Biotechnologies

Banque Agro-Véto, concours d'admission 2026 — filière TB
« Le système bactérien CBASS, à l'origine d'un mécanisme immunitaire anti-phagique »

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le niveau attendu en filière TB et sur les pièges intrinsèques
de la question, jamais sur une statistique ou une remarque de jury. Aucun programme officiel n'étant
injecté ici, le périmètre retenu est celui que le sujet lui-même délimite : microbiologie et virologie,
génie génétique, biochimie structurale des protéines et des acides nucléiques, techniques séparatives
et spectrales, analyse de résultats expérimentaux.

**Thème et fil directeur.** Le sujet raconte une seule histoire, celle d'un système immunitaire bactérien découvert récemment, le CBASS (Cyclic oligonucleotide Based Antiphagic Signal System),
et il la raconte dans l'ordre où un laboratoire la construit réellement. La **partie 1** est une partie d'outillage : on y caractérise le virus modèle, le bactériophage $\Phi80\alpha$ de Staphylococcus aureus
(document 1), on le produit et on le titre (document 2), on en fabrique une version rapporteuse
strictement lytique $\Phi80\alpha$-vi $r^{GFP}$ par recombinaison homologue puis contre-sélection CRISPR-Cas9
(document 3), et on construit les souches bactériennes OGM porteuses de l'opéron CBASS entier
ou de la seule cyclase (document 4). Rien de ce qui est demandé là n'est encore de la biologie du
CBASS : ce sont des compétences de technicien supérieur — dilutions, dénombrement, purification,
analyse fonctionnelle d'un milieu, choix chromosome versus plasmide — greffées sur un support de
recherche.
La **partie 2** exploite ces outils pour démonter le mécanisme, en quatre temps qui suivent la
chaîne de causalité moléculaire. Amont : comment le système détecte l'infection — structure électrostatique de la cyclase Ssc-CdnE03 (documents 5 et 6), puis identification par chromatographie
d'affinité et électrophorèse de l'ARN viral qui l'active (document 7). Outils de lecture : la GFP
comme rapporteur de l'infection (document 8, structure, chromophore, spectres) et l'iodure de propidium comme rapporteur de la perte d'intégrité membranaire (document 9). Aval : la comparaison
des deux souches OGM en microscopie de fluorescence en temps réel (document 10) révèle que la
protection ne fonctionne qu'en présence de l'effecteur CAP15, et qu'elle passe par la mort de la
cellule infectée. Conclusion : un logigramme de la cascade (Q28) et une mise en perspective avec
l $\rightarrow$'apeoxpéctousteerde $\rightarrow$ s cseallcurliefisehrulamaceinlleusle(Qpo2u9r).sLaeuvfielreslat dpoonpucl:atdiéotne.cter $\rightarrow$ amplifier par un second messager

**Carte stratégique.**
— **Le sujet est très largement à questions indépendantes** — l'énoncé le dit explicitement.
On peut donc rentrer par n'importe quelle porte, et il est même conseillé de ne pas commencer
par Q1 : la question 1 est une question de lecture de document lourde (annoter un génome entier)
qui consomme beaucoup de temps pour un rendement moyen.
— **Ordre de traitement conseillé** : (i) le bloc technique Q2–Q4 et Q8–Q9, qui se traite vite
et rapporte des points sûrs (calculs de dilution, tableau d'analyse fonctionnelle, ajout de chloramphénicol); (ii) le bloc biochimie Q13–Q14 et Q19–Q23, également très rentable car il ne
demande que de la connaissance de cours appliquée aux documents; (iii) le bloc analyse de résultats Q16–Q18 et Q24–Q26, cœur scientifique du sujet; (iv) Q1, Q5–Q7, Q10–Q11, plus coûteux

en réflexion; (v) Q27–Q29 qui synthétisent; (vi) **la question rédactionnelle Q12 en dernier**,
en lui réservant impérativement **40 minutes sur les 180**.
— **Dépendances réelles** (peu nombreuses, mais à connaître) : Q5 réutilise le document 1 et prépare
Q6; Q6 prépare Q7; Q9 dépend de la lecture du génotype **cmR** du document 4; Q22 (choix des
longueurs d'onde) et Q23 (iodure de propidium) conditionnent la lecture correcte de Q25; Q24 à
Q26 s'enchaînent strictement; Q28 récapitule tout ce qui précède et ne peut pas être traité avant
Q26.
— **Questions les plus coûteuses** : Q12 (rédactionnelle, note importante), Q1 (analyse exhaustive
du document 1), Q15 (schéma légendé complet d'une chromatographie d'affinité), Q28 (logigramme imposant sept termes). Les questions les plus rentables au temps investi sont Q3, Q9,
Q13, Q16, Q19, Q20.
— **Piège de forme récurrent** : plusieurs questions imposent une forme (« sous forme d'un tableau
» en Q8, « schéma légendé et explicité » en Q15, « logigramme » en Q28, « schéma simple » en
Q5). Répondre en prose à ces questions coûte des points indépendamment de la justesse du fond.
## Partie 1. Préparation d'outils pour l'étude du système immunitaire
## via le système CBASS

**Question 1**

**Stratégie.** La question demande deux choses distinctes, qu'il faut traiter séparément : (a) des
caractéristiques structurales du virion, (b) son mode de multiplication. Les deux se lisent dans la
seule carte génétique du document 1, en raisonnant par modules fonctionnels : chaque module de
gènes trahit une structure ou une étape du cycle. On ne cherche pas à interpréter chaque gène, mais
à faire parler l'organisation d'ensemble.
**Rédaction.** Le document 1 montre un génome **linéaire**, représenté par une seule ligne continue
de gènes numérotés de 1 à 73, tous orientés dans le même sens à quelques exceptions près, et regroupés
en **six modules contigus** : lysogénie, réplication, encapsidation (packaging), tête (head), queue
(tail) et lyse. Cette organisation modulaire, ainsi que la nature de l'information codée (gènes de
réplication de type DnaC, initiator, SSB = protéine de liaison à l'ADN simple brin), établit qu'il
s'agit d'un génome à **ADN double brin**, de taille compatible avec les $\approx 43$–45 kpb des phages de
S. aureus de ce type.

**gènes 1 à 73 — génome linéaire d'ADN double brin e**
**nis**
**C la P reb ni ylo**
**t si I or B HN an i us Sre Lre tro fa PC CT PM pi iF llo dn**
**nI X C C SS H D rS R T T p cS M H T L T H E**

Lysogénie Réplication Encapsidation Tête Queue Lyse
$\approx$ **43–45 kpb**

**Figure 1 — Lecture modulaire du génome de** $\Phi80\alpha$ **(reconstruction schématique du document 1).**

(a) Caractéristiques structurales déduites. La présence simultanée d'un module « tête » (protéine
d'échafaudage Scaf, protéine majeure de capside, protéase de maturation) et d'un module « queue
» très développé (une douzaine de gènes dont TMP pour Tape Measure Protein, STP, protéines
de fibres TFiber, hydrolase associée à la queue) impose un virion **à symétrie mixte, de type «**
**têtard »** : une **capside icosaédrique** contenant l'ADN, prolongée par une **queue**. La présence
d'une tape measure protein, dont la longueur du gène fixe la longueur de la queue, signe une **queue**
**longue et non contractile** (morphotype siphovirus, ordre historique des Caudovirales), et les

fibres terminales assurent la reconnaissance du récepteur pariétal de S. aureus (acide teichoïque de
paroi). Aucun gène d'enveloppe ni de glycoprotéine membranaire n'apparaît : le phage est **nu** (non
enveloppé), ce qui est cohérent avec sa résistance au stockage à 4 $\circ$ C et à la filtration. Le module «
encapsidation » (terminases petite et grande sous-unités TerS/TerL, protéine du portal) indique un
encapsidation de l'ADN par translocation active dans une procapside préformée.
(b) Mode de multiplication déduit. Le point décisif est le **module de lysogénie** placé en tête
de génome : il contient une **intégrase** (Int), une **excisionase** (Xis), un **répresseur CI** et son
antagoniste **Cro**. Ce quatuor est la signature d'un **phage tempéré** : capable, après injection de
son ADN, soit d'entrer en cycle lysogénique (intégration site-spécifique par Int dans le chromosome
de l'hôte à l'état de prophage, maintien de la répression des gènes lytiques par CI, immunité de
superinfection), soit d'entrer en cycle lytique (bascule CI/Cro, réplication de l'ADN par le module
de réplication, expression tardive des gènes de morphogenèse, encapsidation, puis lyse). Le **module**
**de lyse** terminal, avec une **holine** (Hollin sur le document, perméabilisant la membrane plasmique
et donnant l'accès à la paroi) et une **endolysine** (hydrolysant le peptidoglycane), confirme une
libération par **lyse explosive** de la bactérie hôte en fin de cycle lytique, et non par bourgeonnement.

$\Phi80\alpha$ : virus nu à ADN double brin linéaire, capside icosaédrique + queue longue non
contractile; phage **tempéré** (cycles lytique et lysogénique), libération par lyse
holine/endolysine.

$\square$
**Commentaire du correcteur.** Le piège majeur est de se contenter de « c'est un bactériophage à
ADN » : la question demande de dégager les caractéristiques « à l'aide de l'analyse du génome », c'està-dire d'associer explicitement chaque conclusion au module qui la fonde. Une réponse qui affirme le
morphotype sans citer TMP et les fibres, ou qui affirme le caractère tempéré sans citer Int/Xis/CI,
n'est qu'une récitation. Deuxième piège, plus sournois : conclure au caractère strictement lytique
parce que le document 2 décrit une lyse totale de la culture. La lyse observée à 3–4 h ne prouve pas
l'absence de voie lysogénique — c'est justement pour cela que les auteurs devront construire un dérivé
vir (Q7). Enfin, l'énoncé précise que « le détail de la signification des gènes n'est volontairement pas
fourni » : c'est une invitation explicite à raisonner sur les modules et non à décoder les sigles un à
un; s'obstiner sur YopX ou RinA est une perte de temps pure.

**Question 2**

**Stratégie.** Extraire du document 2 les seules opérations qui séparent le phage de ce qui l'entoure,
puis, pour chacune, dire ce qu'elle élimine et pourquoi elle fonctionne, en s'appuyant sur une propriété
physique différentielle entre le virion et le contaminant.
**Rédaction.** Après lyse totale de la culture, le lysat contient : les virions recherchés, des bactéries non
lysées, des débris de paroi et de membrane, des macromolécules solubles (protéines, ADN génomique
bactérien) et le milieu de culture. Trois étapes successives assurent la purification.
Étape 1 — Centrifugation à 4300 $g$, 10 min. Elle exploite la différence de **coefficient de sédimen-**tation. Une bactérie entière ( $\approx 1 \mu$ m, masse volumique $\approx 1,1$ g $\cdot$ m $L^{-1}$) et les gros débris sédimentent
à cette accélération relativement modérée, tandis qu'un virion ( $\approx 50$–200 nm) reste en suspension : il
faudrait une ultracentrifugation ( $\geq 25000$– $100000 g$) pour le culotter. Le **surnageant** est donc enrichi en phages et appauvri en cellules entières et en débris grossiers. L'accélération est volontairement
basse : plus élevée, elle entraînerait une perte de phages dans le culot.
Étape 2 — Filtration stérilisante sur membrane 0,45 $\mu$ m. Elle exploite la différence de **taille**. Le
seuil de 0,45 $\mu$ m est inférieur au diamètre d'un coque de S. aureus ( $0,8$– $1,0 \mu$ m) et très supérieur
à la taille du virion : les bactéries résiduelles ayant échappé à la centrifugation sont retenues, les
phages traversent. Le filtrat est donc une **suspension phagique stérile** du point de vue bactérien.
On préfère ici 0,45 $\mu$ m à 0,22 $\mu$ m pour deux raisons : le colmatage est moindre sur un lysat chargé,
et surtout la rétention non spécifique des phages à longue queue (adsorption sur la membrane,
cisaillement) est plus faible.

Étape 3 — Conservation à 4 $\circ$ C. Ce n'est pas une étape de séparation mais une étape de **sta-**bilisation, indissociable des précédentes : le froid ralentit l'activité des protéases et des nucléases
résiduelles du lysat et limite la dénaturation des protéines de capside, donc la perte de titre infectieux.
La congélation est évitée car les cycles gel/dégel décrochent les queues des capsides.
On notera que cette purification est **fonctionnelle et non absolue** : elle élimine les cellules et les
débris, mais pas les macromolécules solubles ni les endotoxines. Une purification poussée exigerait
une ultracentrifugation sur gradient de densité de chlorure de césium, où les virions s'isolent à leur
densité d'équilibre.

Centrifugatrioénsid $4$ u $3$ e $0$ ll $0$ es $g)(\rightarrow$ ceslltuolceksa,gdeéb $4r_{\circ}$ isC$) \rightarrow($ stfialbtrialittiéondu $0,$ t $4$ it $5$ re $\mu)$ m$. ($ bactéries

$\square$
**Commentaire du correcteur.** « Identifier et argumenter » : la moitié des points est dans l'argumentation, c'est-à-dire dans la propriété différentielle invoquée (sédimentation pour la centrifugation,
taille pour la filtration). Écrire « on centrifuge pour éliminer les bactéries » sans justifier pourquoi les
phages, eux, ne sédimentent pas, ne vaut qu'un demi-point. L'erreur classique consiste à inverser la
logique et à dire qu'on récupère le culot : ici le produit recherché est le surnageant, et le candidat qui
se trompe de fraction perd l'ensemble de la question. Signaler que la conservation à 4 $\circ$ C n'est pas
une étape de purification stricto sensu, tout en la commentant, est le genre de nuance qui distingue
une bonne copie.

**Question 3**

**Stratégie.** C'est un problème de dénombrement classique inversé : on connaît la fenêtre de comptage
imposée par le support (au plus 50 PFU par spot de 5 $\mu$ L) et le nombre de spots disponibles (12); on
en déduit la concentration maximale acceptable dans le spot, donc le facteur de dilution nécessaire,
donc le plan de dilution.
**Rédaction.** Fenêtre de comptage. Chaque spot dépose un volume $V = 5 \mu$ L $= 5 \times 10^{-3}$ mL. Si $C$
désigne la concentration en phages infectieux (en PFU $\cdot$ m $L^{-1}$) de la suspension déposée, le nombre
de plages de lyse attendues vaut $N = C \times V$ . La contrainte « au plus 50 PFU comptables par spot
» s'écrit :
$N \leq 50 \Leftarrow\Rightarrow C \leq \frac{50}{5 \times 10^{-3}} = 1,0 \times 10^{4}$ PFU $\cdot$ m $L^{-1}.$

Symétriquement, un comptage n'est statistiquement $\surd$ fiable qu'au-dessus d'une dizaine d'unités (l'incertitude relative d'un comptage poissonien vaut $1/ N$ : $\pm45\%$ pour $N = 5$, $\pm14\%$ pour $N = 50$).
On retiendra donc la fenêtre pratique $10 \leq N \leq 50$, soit

$2 \times 10^{3}$ PFU $\cdot$ m $L^{-1} \leq C_{spot} \leq 1,0 \times 10^{4}$ PFU $\cdot$ m $L^{-1}$

c'est-à-dire une fenêtre **étroite, inférieure à une unité logarithmique**. Comme les dilutions
sont décimales, une seule dilution de la gamme tombera dans la fenêtre : il est donc impératif d'en
encadrer largement la position.
Facteur de dilution requis. Notons $T$ le titre inconnu de la suspension phagique initiale et $10^{-n}$ la
dilution recherchée. Il faut $T \times 10^{-n} \leq 10^{4}$, soit

$n \geq log_{10}\bigl(\frac{T}{10^{4}}\bigr) = log_{10}(T) - 4.$

Deux applications numériques encadrent le problème.
— Si l'on vérifie la **suspension de travail** utilisée pour infecter à MOI $= 0,1$, dont le document 2
annonce $T \approx 1 \times 10^{7}$ PFU $\cdot$ m $L^{-1}$ : $n \geq 7 - 4 = 3$. La dilution $10^{-3}$ donne $C = 10^{4}$ PFU $\cdot$ m $L^{-1}$,
soit $N = 50$ plages; la dilution $10^{-4}$ donne $N = 5$ plages. Les deux dilutions $10^{-3}$ **et** $10^{-4}$
encadrent donc la fenêtre.

— Si l'on vérifie le **stock brut** issu du lysat, dont le titre attendu est de l'ordre de $10^{9}$–
$10^{10}$ PFU $\cdot$ m $L^{-1}$ : $n \geq 5$ à $6$, et l'on devra descendre jusqu'à $10^{-6}$, voire $10^{-7}$.
Plan de dilution retenu (12 spots). Le titre exact étant a priori inconnu — c'est précisément ce que
l'on cherche à vérifier — on n'a pas le droit de parier sur une seule dilution. On exploite les 12 spots
disponibles comme suit :

**Spots Contenu Rôle**

1 Diluant seul (bouillon BHI + 5 mM CaC $l_{2}$) Témoin négatif : stérilité du diluant
2 Suspension pure ( $10^{0}$) Témoin positif : lyse confluente attendue
3 à 12 Dilutions $10^{-1}$ à $10^{-10}$ Gamme couvrant 10 décades

Cette gamme de dix décades garantit qu'au moins une dilution tombe dans la fenêtre $[2 \times$
$10^{3};10^{4}]$ PFU $\cdot$ m $L^{-1}$ quel que soit $T$ entre $10^{4}$ et $10^{13}$ PFU $\cdot$ m $L^{-1}$. Si une estimation préalable du
titre est disponible (par exemple $10^{7}$), on préférera resse $\surd$ r r la gamme sur $10^{-1}$ à $10^{-6}$ **en duplicat**
$\frac{re}{2}$
(2 spots par dilution, $6 \times 2 = 12$), ce qui divise par l'incertitude de comptage et permet de
détecter une erreur de pipetage.
Préparation matérielle de la gamme. Chaque dilution décimale se prépare en portant $100 \mu$ L de la
dilution précédente dans $900 \mu$ L de diluant (facteur $1,0/0,1 = 10$), soit un volume final de 1 mL par
tube, très supérieur aux $5 \mu$ L prélevés : le prélèvement ne perturbe pas la dilution suivante.

Gamme de dilutions décimales $10^{0}$ à $10^{-10}+$ témoin diluant, 5 $\mu$ L par spot; lecture sur la
dilution donnant $10 \leq N \leq 50.$

$\square$
**Commentaire du correcteur.** L'erreur numérique la plus fréquente est l'oubli de la conversion
$5 \mu$ L $= 5 \times 10^{-3}$ mL, qui décale le résultat de trois décades : une copie qui annonce une dilution
$10^{-6}$ pour une suspension à $10^{7}$ a très probablement commis cette faute. Deuxième piège : oublier
que la borne haute (50 PFU) n'est pas la seule contrainte — un spot à 2 PFU se compte a $\surd$ ussi, mais
il ne signifie rien statistiquement; expliciter la borne basse par l'argument poissonien $1/ N$ est ce
qui transforme une réponse correcte en une réponse complète. Troisième piège, plus conceptuel : la
question dit « argumenter par le calcul », donc une réponse purement descriptive (« on fait des dilutions en cascade jusqu'à pouvoir compter ») ne rapporte presque rien. Enfin, prévoir explicitement
un témoin diluant et un spot de suspension pure n'est pas du zèle : c'est ce qui permet, en cas de
résultat aberrant, de distinguer une contamination d'une erreur de gamme.

**Question 4**

**Stratégie.** La question ne demande pas de recopier un protocole : elle demande de présenter des
choix et de les justifier. On organise donc la réponse en séquence opératoire, en signalant à chaque
geste l'alternative écartée et la raison de l'écarter.
**Rédaction.** 1. Préparation du tapis bactérien. On coule dans une boîte de Petri de $\varnothing = 90$ mm
une gélose nutritive BHI, sur laquelle on dépose une couche de **gélose molle** (0,5 à 0,7 % d'agar)
BHI additionnée de **5 mM CaC** $l_{2}$ et préalablement ensemencée avec la souche S. aureus RN4220
en phase exponentielle ( $\approx 10^{8}$ UFC $\cdot$ m $L^{-1}$). Trois choix sont ici décisifs :
— gélose molle : sa faible concentration en agar autorise la diffusion latérale des virions libérés, sans
laquelle les plages de lyse resteraient invisibles;
— CaC $l_{2}$ : les ions C $a^{2+}$ sont indispensables à l' **adsorption** du phage sur son récepteur pariétal;
les omettre effondre le titre apparent;
— hôte en phase exponentielle : les bactéries en croissance active sont permissives, alors que des
cellules en phase stationnaire supportent mal l'infection productive.
La boîte est **séchée** 15 à 20 min sous hotte, couvercle entrouvert : c'est la condition pour que la
goutte de 5 $\mu$ L pénètre sans s'étaler, faute de quoi les spots fusionnent.
2. Repérage. On trace au marqueur, sous la boîte, une grille de 12 secteurs identifiés (par exemple
3 lignes de 4). Avec $\varnothing = 90$ mm, la surface utile est $S = \pi(45)^{2} \approx 6,4 \times 10^{3}$ m $m^{2}$, soit environ

$530$ m $m^{2}$ par secteur : un disque de $\approx 25$ mm de diamètre, largement suffisant pour une goutte de
5 $\mu$ L qui s'étale sur 4 à 6 mm et pour la couronne de plages qui l'entoure.
3. Réalisation de la gamme. Douze tubes stériles contenant $900 \mu$ L de diluant (BHI + 5 mM CaC $l_{2}$)
sont alignés et identifiés. On porte $100 \mu$ L de la suspension mère dans le premier, on **homogénéise**
**au vortex** 5 s, puis on reporte $100 \mu$ L dans le suivant, et ainsi de suite. **On change de cône**
**à chaque transfert** : conserver le même cône reporte mécaniquement des virions adsorbés sur sa
paroi et fausse toute la gamme par le haut.
4. Dépôt. En commençant **par la dilution la plus forte** (la plus diluée) pour minimiser les conséquences d'un report accidentel, on dépose $5 \mu$ L au centre de chaque secteur, en tenant le cône à
quelques millimètres de la gélose sans la toucher (une piqûre créerait un puits et une plage aberrante). On laisse la boîte à plat, couvercle entrouvert, 10 à 15 min, jusqu'à absorption complète des
gouttes.
5. Incubation. 18 h à 37 $\circ$ C, **boîte non retournée** tant que les spots n'ont pas été absorbés — c'est
l'exception à la règle générale de l'incubation en position inversée, qui vise ici à éviter la coulure des
gouttes.
6. Lecture et calcul du titre. On repère le secteur présentant entre 10 et 50 plages individualisées et
dénombrables. Si $N$ est le nombre de plages comptées à la dilution $10^{-n}$ :

$T = \frac{N}{V \times 10^{-n}} = \frac{N}{5 \times 10^{-3} \times 10^{-n}} = N \times 2 \times 10^{2} \times 10^{n}$ PFU $\cdot$ m $L^{-1}.$

Exemple : $N = 35$ plages à la dilution $10^{-6}$ donne $T = 35 \times 2 \times 10^{2} \times 10^{6} = 7,0 \times 10^{9}$ PFU $\cdot$ m $L^{-1}$.

$T = \frac{N}{V \cdot 10^{-n}} ;$ ex. $N = 35, n = 6 \Rightarrow T = 7,0 \times 10^{9}$ PFU $\cdot$ m $L^{-1}$

$\square$
**Commentaire du correcteur.** « Présenter de manière détaillée les choix réalisés » est une consigne
de justification, pas de description : chaque geste doit être accompagné de son « pourquoi ». Les
trois justifications qui font la différence sont la gélose molle (diffusion), le calcium (adsorption) et le
séchage préalable (non-fusion des spots) — c'est cette dernière que les copies oublient le plus. Piège
de raisonnement : écrire qu'on incube « boîte retournée comme toujours » alors que la technique
des spots l'interdit tant que les gouttes ne sont pas absorbées. Piège de calcul : exprimer le titre
en PFU $\cdot\mu L^{-1}$ ou oublier le facteur $1/V$ , ce qui décale le résultat de deux décades. Enfin, l'asepsie
(travail à proximité du bec Bunsen ou sous PSM, cônes à filtre, gestion des déchets contaminés en
sac d'autoclavage) doit être mentionnée : elle est attendue dans toute épreuve de biotechnologies.

**Question 5**

**Stratégie.** Le plasmide pDVB434 est décrit par trois éléments : une séquence RBS, une séquence
codante gfp, et deux bras de 500 nt homologues à gp18 et gp19. Chacun a une fonction précise dans
une stratégie de **recombinaison homologue**. On les traite un par un, puis on répercute le résultat
sur la carte génétique du document 1.
**Rédaction.** Rôle des éléments apportés par pDVB434.
— **Les deux bras d'homologie de 500 nt** (correspondant respectivement aux séquences gp18
et gp19 du phage) sont les adresses de la construction. Lorsqu'une bactérie transformée par
pDVB434 est infectée par $\Phi80\alpha$-vir (étape 2 du protocole), le génome phagique et le plasmide coexistent dans le cytoplasme : la machinerie de recombinaison homologue de l'hôte (voie
RecA) apparie ces bras avec les régions correspondantes du génome viral et catalyse un **double**
**crossing-over**. Une longueur de 500 nt de part et d'autre est le compromis usuel : assez longue
pour que la recombinaison soit efficace, assez courte pour que le plasmide reste maniable.
— **La séquence codante gfp** est le cargo : c'est elle qui est transférée dans le génome viral, entre
gp18 et gp19, lors du double crossing-over. Elle constitue le **gène rapporteur**, dont l'expression
signalera l'infection d'une bactérie par le phage.

— **La séquence RBS** (Ribosome Binding Site, séquence de Shine-Dalgarno) est indispensable à
la **traduction** : elle recrute la petite sous-unité du ribosome bactérien en amont du codon
d'initiation AUG. Sans elle, l'ARN messager contenant gfp serait bien transcrit mais non traduit,
et aucune fluorescence n'apparaîtrait.
Un point mérite d'être souligné : **pDVB434 n'apporte pas de promoteur**. La construction est
donc insérée en fusion transcriptionnelle : gfp sera transcrit sous le contrôle du promoteur phagique
qui gouverne déjà l'opéron gp18–gp19. La conséquence est fonctionnelle et voulue : la GFP n'est
produite que lorsque le phage exprime cette région de son génome, c'est-à-dire uniquement dans une
cellule réellement infectée et engagée dans le cycle. Sur le document 1, les gènes 18 et 19 se situent
dans le module de **réplication**, exprimé précocement : la fluorescence verte apparaîtra donc tôt
après l'infection, ce qui en fait un excellent marqueur temporel de l'entrée en cycle.
Schéma du génome de $\Phi80\alpha$-vi $r^{GFP}$.

$\Phi80\alpha \frac{lysogénie}{gp18 gp19}$

**r(ebcroams bdien5a0is0onnth)o+momlougtuateion vir**
**cI inactivé (vir)**
$\Phi80\alpha$-vi $r^{GFP} R^{BS-gfp}$
**gp18 gp19**

Figure 2 — Organisation du génome de $\Phi80\alpha$-vi $r^{GFP}$ : la cassette RBS-gfp est insérée entre gp18 et gp19 (module de
réplication, expression précoce); le module de lysogénie est rendu non fonctionnel par la mutation vir, d'où un phage
strictement lytique.
pDVB434 = matrice de recombinaison : 2 bras de 500 nt (adressage) $+$ RBS
(traduction) $+$ gfp (rapporteur), sans promoteur propre.

$\square$
**Commentaire du correcteur.** Le point que distingue une copie complète est l'absence de promoteur sur la cassette : beaucoup de candidats, habitués aux vecteurs d'expression, inventent un
promoteur qui n'est pas dans l'énoncé. Or c'est précisément l'absence de promoteur qui explique que
la GFP soit un rapporteur de l'infection et non un simple marqueur constitutif. Deuxième piège :
confondre RBS et promoteur — le premier est un site traductionnel sur l'ARNm, le second un
site transcriptionnel sur l'ADN; l'erreur est fréquente et coûteuse. Troisième piège : oublier, sur le
schéma demandé, la mutation vir — l'énoncé dit que $\Phi80\alpha$-vi $r^{GFP}$ est « exclusivement lytique », le
schéma doit donc montrer un module de lysogénie inactivé, faute de quoi le dessin contredit le texte.
Enfin, la question demande un schéma « simple » : un dessin surchargé de 73 gènes n'est pas ce qui
est attendu, mais un dessin sans les bornes gp18/gp19 ne répond pas non plus.

**Question 6**

**Stratégie.** Deux temps clairement séparés : (a) un exposé de cours succinct mais exact sur CRISPR-
Cas9 (les trois acteurs, le PAM, la coupure double brin); (b) l'application au protocole, qui repose
sur une idée unique — le site cible n'existe plus dans le génome recombinant.
**Rédaction.** (a) Fonctionnement du système CRISPR-Cas9. Le système CRISPR-Cas de type II
est, dans son contexte naturel, un **système immunitaire adaptatif bactérien** dirigé contre les
acides nucléiques étrangers, phages compris. Il repose sur deux composants :
— une **endonucléase Cas9**, protéine bilobée possédant deux domaines catalytiques (RuvC et
HNH), chacun coupant un brin;
— un **ARN guide** (ARNg ou sgRNA), chimère de l'ARN CRISPR (crRNA), dont une séquence
d'environ 20 nucléotides est complémentaire de la cible, et du trans-activating crRNA (tracrRNA)
qui assure le repliement et l'ancrage sur Cas9.

Le complexe Cas9–ARNg balaie l'ADN à la recherche d'un motif court appelé **PAM** (Protospacer
Adjacent Motif, $5^{\prime}$-NGG- $3^{\prime}$ pour Cas9 de Streptococcus pyogenes). En présence d'un PAM, l'ADN
est localement déroulé et les 20 nt du guide sont appariés au brin complémentaire; si l'appariement
est correct, les deux domaines catalytiques coupent, produisant une **cassure double brin à bouts**
**francs**, 3 paires de bases en amont du PAM. Cette coupure est létale pour un réplicon dépourvu de
système de réparation efficace.

Cas9

**ARN guide coupure**
$5^{\prime}$
$\prime$ **protospacer (20 nt) PAM**
**3**

**Figure 3 — Reconnaissance PAM-dépendante et coupure double brin par Cas9.**
(b) Application à l'étape 4 du protocole. À l'étape 3, les phages récupérés de l'étape 2 constituent
une population **mixte** : une minorité de phages recombinants $\Phi80\alpha$-vi $r^{GFP}$, ayant intégré la cassette
RBS-gfp entre gp18 et gp19, et une écrasante majorité de phages parentaux $\Phi80\alpha$-vir n'ayant pas
recombiné (la recombinaison homologue est un événement rare, de l'ordre de $10^{-4}$ à $10^{-6}$). Un
criblage par fluorescence serait ici hors de portée.
Le plasmide pDVB435 apporte la solution : il porte un système CRISPR-Cas9 « ciblant uniquement une séquence spécifique du bactériophage $\Phi80\alpha$ », en l'occurrence la séquence située au point
d'insertion, entre gp18 et gp19. Lorsque les phages de l'étape 2 infectent S. aureus-pDVB435 :
— chez un **phage non recombinant**, la séquence cible est intacte : le complexe Cas9–ARNg la
reconnaît, coupe le génome viral en double brin, et le cycle lytique avorte. Le phage ne se multiplie
pas et ne forme pas de plage;
— chez un **phage recombinant**, l'insertion de la cassette RBS-gfp a détruit ou déplacé la séquence
cible (et/ou son PAM) : le guide ne trouve plus d'appariement, Cas9 ne coupe pas, le génome
est répliqué et encapsidé normalement.
Le système réalise donc une **contre-sélection négative** : il n'enrichit pas les recombinants en les
favorisant, il élimine tout le reste. Le rendement d'un événement rare ( $10^{-5}$) est ainsi porté à une
population quasiment pure, sans criblage individuel.

Cas9 coupe le génome des phages ayant conservé la cible; seuls les recombinants, dont la
cible est remplacée par RBS-gfp, échappent à la coupure et se multiplient.

$\square$
**Commentaire du correcteur.** Le PAM est le détail qui sépare une réponse récitée d'une réponse
comprise : sans PAM, Cas9 ne coupe pas, et c'est parfois la destruction du PAM seule qui suffit à
faire échapper un recombinant. L'erreur de fond la plus grave consiste à présenter CRISPR-Cas9
comme un outil qui insère la GFP : ici il ne fait rien de tel, c'est la recombinaison homologue guidée
par pDVB434 qui insère (étape 2) et CRISPR qui trie (étape 3–4). Confondre les deux rôles, c'est
manquer toute l'architecture du protocole. Autre erreur classique : parler de réparation par NHEJ
ou HDR — ces voies sont eucaryotes, la bactérie et son phage ne disposent pas d'un NHEJ efficace,
et c'est précisément pourquoi la coupure est ici létale et non mutagène. Enfin, une bonne copie
justifie l'existence même de l'étape 4 par la rareté de la recombinaison homologue : c'est cet ordre
de grandeur qui rend la contre-sélection indispensable.

**Question 7**

**Stratégie.** La question demande la production d'un phage vir, c'est-à-dire strictement lytique,
à partir d'un phage tempéré. Il faut donc identifier ce qui, dans le génome, permet la lysogénie
(question 1) et proposer une méthode pour le détruire, en transposant la stratégie déjà décrite dans
le document 3.

**Rédaction.** Cible moléculaire. Le caractère tempéré de $\Phi80\alpha$ repose sur le module de lysogénie
identifié en Q1. La bascule lyse/lysogénie est gouvernée par le **répresseur CI** : tant que CI est
présent et actif, il occupe les opérateurs $O_{R}$/ $O_{L}$ et réprime la transcription des gènes lytiques
précoces, maintenant le prophage silencieux et conférant l'immunité de superinfection. Un mutant
vir (« virulent ») est, historiquement et mécanistiquement, un mutant **incapable d'être réprimé** :
soit par inactivation du gène cI, soit par mutation des sites opérateurs. Rendre le phage strictement
lytique revient donc à **supprimer la fonction CI** — et, pour être complet, à supprimer aussi
l' **intégrase** int, ce qui interdit physiquement l'intégration au chromosome.
Méthode proposée — remplacement allélique par recombinaison homologue avec contre-sélection
CRISPR. On transpose exactement la stratégie du document 3 :
1. **Construction d'un plasmide de recombinaison** pXX- $\Delta$ cI portant, de part et d'autre, deux
bras d'homologie de $\approx 500$ nt correspondant aux séquences flanquant cI–int sur le génome de
$\Phi80\alpha$, encadrant soit une simple délétion, soit une courte séquence de substitution (par exemple
un marqueur ou une série de codons stop dans les trois cadres).
2. **Transformation** de S. aureus RN4220 par ce plasmide.
3. **Infection** de cette souche par $\Phi80\alpha$ sauvage. Pendant le cycle lytique, une fraction rare des
génomes viraux subit un double crossing-over avec le plasmide et perd cI (et int).
4. **Récupération de la descendance** phagique et **infection d'une seconde souche** transformée
par un plasmide CRISPR-Cas9 dont l'ARN guide cible spécifiquement la séquence cI sauvage.
Les phages ayant conservé cI voient leur génome coupé et sont éliminés; seuls les phages $\Delta$ cI,
dont la cible a disparu, se multiplient.
5. **Vérification** : les phages obtenus doivent former des **plages de lyse claires** (et non troubles),
ne plus former de lysogènes sur boîte, et infecter avec succès une souche lysogène pour $\Phi80\alpha$ —
trois critères indépendants du phénotype vir.
Méthode alternative, plus simple. Historiquement, les mutants vir s'obtiennent par **sélection de**
**mutants spontanés** : on étale une forte quantité de phages sauvages sur un tapis d'une souche
**lysogène** pour $\Phi80\alpha$. Cette souche est immunisée par le répresseur CI qu'elle produit : elle bloque
les phages sauvages. Seuls les rares mutants insensibles à CI (mutations des opérateurs) forment
des plages, que l'on repique. Le rendement est faible et la mutation non contrôlée, mais la méthode
ne demande aucun outil de génie génétique; on peut aussi augmenter la fréquence par mutagenèse
préalable (UV, agent alkylant), au prix de mutations secondaires indésirables.

Inactiver cI (et int) par recombinaison homologue plasmidique, puis contre-sélectionner
les phages non modifiés par CRISPR-Cas9 ciblant cI.

$\square$
**Commentaire du correcteur.** La question est ouverte (« proposer une méthode »), donc toute
stratégie cohérente est recevable — mais elle doit désigner une **cible moléculaire précise**. Une
réponse du type « on modifie génétiquement le phage pour le rendre lytique » ne vaut rien : il faut
nommer cI ou le module de lysogénie. Le second critère de qualité est la **vérifiabilité** : proposer une
modification sans dire comment on contrôle qu'elle a réussi (plages claires versus troubles) laisse la
démarche incomplète. Piège fréquent : proposer d'utiliser directement CRISPR-Cas9 « pour couper
cI » — chez le phage, la coupure double brin n'est pas réparée, elle tue le phage; CRISPR trie, il
ne modifie pas. Enfin, l'énoncé signale en note que la procédure d'obtention de $\Phi80\alpha$-vir n'est pas
décrite dans le document 3 : c'est un indice explicite que la réponse attendue est la transposition de
la stratégie voisine, pas l'invention d'une technique nouvelle.

**Question 8**

**Stratégie.** La forme est imposée : un tableau. On adopte trois colonnes — constituant, apport
chimique, rôle fonctionnel pour la croissance de S. aureus — et l'on n'oublie ni l'eau ni le pH final,
qui sont des constituants à part entière. On conclut par une caractérisation du type de milieu.
**Rédaction.** Le bouillon BHI (Brain Heart Infusion) est un milieu **liquide, complexe (non syn-**thétique), riche et non sélectif, dont voici l'analyse fonctionnelle.

**Constituant (pour Nature / apport chi- Rôle fonctionnel**
**1 L) mique**

Peptone — 10,0 g Hydrolysat enzymatique de Source d' **azote** organique et de **car-**protéines : peptides courts, bone, directement assimilable; fournit
acides aminés libres les acides aminés que **S. aureus**, auxotrophe pour plusieurs d'entre eux, ne
sait pas synthétiser

Infusion de cervelle de Extrait tissulaire : peptides, Apport de **facteurs de croissance**
veau — 12,5 g acides aminés, lipides, vita- non substituables; enrichit le milieu
mines du groupe B, bases et permet la culture de bactéries exiazotées, oligo-éléments geantes

Infusion de cœur de bœuf Idem, complémentaire Même rôle; la combinaison des deux
— 5,0 g (myoglobine, nucléotides, infusions élargit le spectre des facteurs
minéraux) apportés
Chlorure de sodium — Sels minéraux : N $a^{+}$, C $l^{-}$ Maintien de la **pression osmotique**
5,0 g ( $\approx 86$ mmol $\cdot L^{-1}$) et de l' **équilibre ionique** du cytoplasme; S. aureus est halotolérant,
cette concentration lui est très favorable

Hydrogénophosphate di- Couple tampon **Pouvoir tampon** : limite l'acidificasodique anhydre — 2,5 g HP $O_{4}^{2-}$/ $H_{2}$ P $O_{4}^{-}$ tion du milieu due à la fermentation
(p $K_{a2} \approx 7,2$) du glucose; source de **phosphore** pour
les acides nucléiques, l'ATP et les phospholipides
Glucose — 2,0 g Ose simple, $\approx 11$ mmol $\cdot L^{-1}$ **Source de carbone et d'énergie**
rapidement métabolisable (glycolyse);
soutient une croissance exponentielle
rapide, indispensable pour amener la
culture en phase exponentielle en $\approx$
$90$ min

Eau distillée — q.s.p. Solvant purifié, exempt **Solvant** de tous les constituants; as-
1000 mL d'ions parasites sure l'activité de l'eau ( $a_{w}$) et le transport des solutés

pH final $= 7,4 \pm 0,2$ à Paramètre physico- pH **neutre à légèrement alcalin**, op-
25 $\circ$ C chimique timal pour **S. aureus** (neutrophile) et
compatible avec la stabilité des virions

**Conclusion.** Aucun constituant n'est inhibiteur ni indicateur : le BHI est un milieu **d'enrichisse-**ment non sélectif et non différentiel, adapté à la production de grandes quantités de biomasse
en phase exponentielle — exactement ce qu'exige la production de phages, qui requiert des cellules hôtes métaboliquement actives. Le complément de 5 mM CaC $l_{2}$ ajouté dans le document 2
n'appartient pas à la formule de base : il n'a pas de rôle nutritionnel mais un rôle **d'adsorption**
**phagique**.

BHI = milieu liquide complexe, riche, non sélectif, tamponné à pH 7,4; C et N organiques
(peptone, infusions), énergie (glucose), osmolarité (NaCl), tampon et P (N $a_{2}$ HP $O_{4}$).

$\square$
**Commentaire du correcteur.** Le tableau est imposé : une réponse en prose, même juste, perd la
moitié des points. Les deux erreurs de fond les plus fréquentes sont (i) attribuer au NaCl un rôle

sélectif — c'est vrai à 7,5 % dans le milieu Chapman, faux ici où il n'est qu'à 0,5 % — et (ii) oublier
le **double rôle** de N $a_{2}$ HP $O_{4}$ (tampon et source de phosphore). Une copie fine remarque en outre que
la présence de glucose dans un milieu tamponné n'est pas anodine : sans tampon, la fermentation
du glucose ferait chuter le pH et bloquerait la croissance bien avant l'épuisement des nutriments. Ne
pas oublier l'eau et le pH : ce sont des lignes du document, donc des lignes attendues du tableau.

**Question 9**

**Stratégie.** Lire le génotype des souches OGM du document 4 : toutes portent `cmR`. Le marqueur
de sélection est donc donné par l'énoncé; il ne reste qu'à en tirer la modification du milieu et à en
vérifier la logique dans les deux sens (la souche sauvage ne pousse pas, les OGM poussent).
**Rédaction.** Le document 4 indique que les deux souches modifiées, RN4220 : :Ssc-CBASS- `cmR` et
RN4220 : :Ssc-CdnE03- `cmR`, portent toutes deux, intégrée au chromosome, une séquence `cmR` codant
la **résistance au chloramphénicol**. La souche sauvage RN4220 en est dépourvue.
Adaptation proposée. Il suffit d'ajouter au bouillon BHI du **chloramphénicol** à une concentration sélective, soit environ 10 $\mu$ g $\cdot$ m $L^{-1}$ pour S. aureus (les valeurs usuelles s'échelonnent de 5 à
15 $\mu$ g $\cdot$ m $L^{-1}$). L'antibiotique, thermolabile et sensible à l'autoclavage, doit être préparé en solution
mère concentrée dans l'éthanol, **stérilisé par filtration à 0,22** $\mu$ **m**, et ajouté au milieu après
autoclavage et refroidissement en dessous de 50 $\circ$ C.
Justification du couple mécanisme/sélection. Le chloramphénicol est un inhibiteur de la **traduction** :
il se fixe sur le centre peptidyl-transférase de la sous-unité 50S du ribosome bactérien et bloque
la formation de la liaison peptidique. Il est **bactériostatique** à large spectre. Le gène `cmR` code
une **chloramphénicol acétyltransférase** (CAT), qui acétyle les hydroxyles de l'antibiotique et
l'empêche de se fixer au ribosome.
— **Souches OGM** : elles produisent la CAT, inactivent l'antibiotique et **croissent normalement**.
— **Souche sauvage** : dépourvue de `cmR`, sa traduction est bloquée et sa croissance **est empêchée**.
L'exigence de l'énoncé — « garantir l'absence de culture de la souche sauvage » — est satisfaite.
BHI Broth $+$ chloramphénicol $\approx 10 \mu$ g $\cdot$ m $L^{-1},$ ajouté après autoclavage, stérilisé par
filtration 0,22 $\mu$ m.

Réserve importante. Le chloramphénicol étant **bactériostatique** et non bactéricide, il inhibe la
croissance de la souche sauvage sans la tuer : des cellules sauvages viables peuvent persister dans le
milieu. Si l'on exige une élimination stricte, il faut soit augmenter la concentration, soit combiner
avec un repiquage successif, soit préférer un système à marqueur bactéricide. Par ailleurs, ce milieu
n'est utilisable que pour la **culture des souches**, pas pour les expériences d'infection phagique :
le chloramphénicol bloquerait aussi la traduction des protéines virales et fausserait toute l'étude du
CBASS. Il faut donc cultiver les OGM en BHI + chloramphénicol, puis les **laver et transférer** en
BHI sans antibiotique avant l'infection — ce que fait d'ailleurs le protocole du document 10, où seul
du BHI + CaC $l_{2}$ est ajouté.
$\square$
**Commentaire du correcteur.** La réponse tient en une ligne (« ajouter du chloramphénicol »),
mais la question porte sur ce qui l'entoure : le mécanisme de résistance (CAT), le mode d'action de
l'antibiotique (50S, peptidyl-transférase), la contrainte technique (thermolabile, filtration à 0,22 $\mu$ m),
l'ordre de grandeur de la concentration. Une copie qui écrit seulement « on met un antibiotique »
n'utilise même pas le document 4. Piège discriminant : le caractère bactériostatique du chloramphénicol, qui met en tension avec le verbe « garantir » de l'énoncé — le signaler est un vrai plus. Piège
de cohérence expérimentale : proposer d'ajouter le chloramphénicol au milieu d'infection lui-même
détruirait l'expérience; distinguer milieu de culture et milieu d'expérience est attendu d'un candidat
de niveau BTS/TB.

**Question 10**

**Stratégie.** Trois courbes à décrire et à argumenter, la difficulté étant la différence entre les cas 2
et 3, qui ne s'explique que par la nature tempérée de $\Phi80\alpha$ (Q1) opposée au caractère strictement

lytique de $\Phi80\alpha$-vi $r^{GFP}$. On trace, puis on argumente phase par phase.
**Rédaction.**

)s $0.5$
eri
art
ib
ra $0$
sé
ti
nu
($) -0.5$
$006$
$OD$
$(_{0} -1$ RN4220 seule (témoin)
$g^{1}$ RN4220 + $\Phi80\alpha$ (tempéré)
$ol G_{FP}$
$-1.5$ RN4220 + $\Phi80\alpha$-vir (strictement lytique)

$0 1 2 3 4 5 6 7 8$
Temps (h)

Figure 4 — Allures attendues des courbes de croissance en BHI Broth (échelle logarithmique de la densité optique).
Cas 1 — RN4220 sauvage seule. On observe la courbe de croissance canonique en milieu non renouvelé : une phase de latence courte (le milieu BHI est riche et l'inoculum provient d'une préculture,
l'adaptation enzymatique est minimale), une **phase exponentielle** de pente maximale $\mu_{max}$ (temps
de génération de S. aureus en BHI à 37 $\circ$ C : $\approx 25$–30 min), puis un **ralentissement** et une **phase**
**stationnaire** lorsque le glucose s'épuise et que les déchets acides s'accumulent, enfin une phase de
déclin lente. C'est le témoin de croissance.
Cas 2 — RN4220 + $\Phi80\alpha$. Jusqu'à $\approx 2$ h, la courbe est superposable au témoin : l'infection à MOI
$= 0,1$ ne touche initialement qu'une bactérie sur dix, et la croissance des non-infectées masque la
lyse. Puis, après quelques cycles infectieux successifs (cycle de $\approx 30$–45 min : adsorption, injection,
réplication, morphogenèse, lyse), la libération exponentielle de virions ( $\approx 100$ par cellule lysée) sature
la population : la **densité optique s'effondre** — c'est la « perte totale de turbidité » observée à 3–
4 h dans le document 2. **Mais la chute n'est pas définitive** : $\Phi80\alpha$ étant **tempéré**, une fraction
des cellules infectées est entrée en lysogénie plutôt qu'en cycle lytique. Ces lysogènes portent le
prophage, expriment CI et bénéficient de l' **immunité de superinfection** : ils sont insensibles aux
virions libres qui saturent le milieu. Ils repartent en croissance et la **DO remonte** après quelques
heures. S'y ajoutent les mutants de résistance à l'adsorption (altération du récepteur pariétal),
sélectionnés par la forte pression phagique.
Cas 3 — RN4220 + $\Phi80\alpha$-vi $r^{GFP}$. Le début est identique (même MOI, même hôte, même cycle
lytique). L'effondrement de la DO survient au même moment. **La différence est en aval** : ce
phage étant **exclusivement lytique** (module de lysogénie inactivé, Q5 et Q7), aucun lysogène ne
peut se former. Aucune sous-population immunisée ne subsiste, et la **DO reste basse** durablement.
Seule une éventuelle repousse tardive de mutants d'adsorption pourrait apparaître, mais elle est plus
lente et plus rare.
Synthèse comparative.

**RN4220 seule +** $\Phi80\alpha$ **+** $\Phi80\alpha$**-vi** $r^{GFP}$

Croissance initiale (0–2 h) normale normale normale
Chute de DO absente marquée, vers 3–4 h marquée, vers 3–4 h
Reprise ultérieure — **oui** (lysogènes immunisés) **non**
DO finale maximale intermédiaire minimale

Témoin : croissance complète. $\Phi80\alpha$ : lyse puis **reprise** par les lysogènes (phage
tempéré). $\Phi80\alpha$-vi $r^{GFP}$ : lyse **sans reprise** (phage vir).

$\square$
**Commentaire du correcteur.** Toute la question tient dans la distinction entre les cas 2 et 3, et
cette distinction ne s'obtient qu'en réinvestissant la conclusion de Q1 ( $\Phi80\alpha$ tempéré) et celle de
Q5/Q7 ( $\Phi80\alpha$-vi $r^{GFP}$ vir). Une copie qui trace deux courbes identiques pour les deux phages n'a
rien compris à l'architecture du sujet. Le second attendu est de justifier le **délai** avant la chute : à
MOI $= 0,1$, il faut deux à trois cycles infectieux pour que la majorité des cellules soit infectée, ce qui
explique qu'on ne voie rien pendant deux heures. Piège d'interprétation : la densité optique mesure
la turbidité, donc la biomasse totale (cellules vivantes et mortes non lysées); une cellule tuée mais
non lysée continue de diffuser la lumière. Le préciser évite le contresens fréquent « DO $=$ nombre
de bactéries vivantes ». Enfin, penser à annoter les axes et à préciser l'échelle (logarithmique) : une
courbe non légendée ne vaut rien.

**Question 11**

**Stratégie.** Comparaison structurée : au moins un avantage et un inconvénient, mais la qualité vient
de la mise en regard systématique des deux supports sur les mêmes critères. On termine en justifiant
le choix des auteurs dans ce contexte précis.
**Rédaction.** Les souches du document 4 portent la mention « chromosomal integration » : les
séquences Ssc-CdnE03 ou Ssc-CBASS entières ont été insérées dans le chromosome bactérien, et
non apportées sur un plasmide recombiné.
Avantages de l'intégration chromosomique.
— **Stabilité génétique.** Le chromosome est répliqué et ségrégé fidèlement à chaque division. Un
plasmide, lui, se perd par ségrégation aléatoire en l'absence de pression de sélection : au bout de
quelques dizaines de générations sans antibiotique, une fraction non négligeable de la population
devient plasmide-libre. C'est **l'argument décisif ici** : les expériences du document 10 durent
12 à 14 h, sans antibiotique dans le milieu (qui perturberait l'infection), donc l'intégration chromosomique est la seule manière de garantir que toutes les bactéries observées portent bien le
système.
— **Nombre de copies unique et défini.** Une copie par chromosome donne un niveau d'expression
**physiologique**, comparable à celui du système natif. Un plasmide, à 5, 20 ou 200 copies selon
son origine de réplication, surexprime le système d'un facteur équivalent : on risquerait alors de
créer artificiellement une immunité que la bactérie sauvage n'a pas, et d'observer un phénotype
qui n'est qu'un artefact de dosage génique.
— **Absence de charge métabolique et de risque de dissémination.** Pas de réplication plasmidique à financer, donc pas de ralentissement de croissance biaisant les courbes; et pas de
transfert horizontal possible du système ou de la résistance vers d'autres souches.
Inconvénients de l'intégration chromosomique.
— **Construction lourde et lente.** Il faut passer par un vecteur suicide ou un système de recombinaison site-spécifique, sélectionner les intégrants, vérifier le site par PCR et séquençage. Une
transformation plasmidique est affaire de quelques heures.
— **Faible niveau d'expression.** La copie unique peut rendre difficile la détection biochimique de
la protéine (western blot, purification), là où un plasmide multicopie facilite les études in vitro.
— **Modification difficilement réversible et non transférable.** On ne peut pas « retirer »
simplement la construction, ni la transférer telle quelle vers une autre souche, alors qu'un plasmide
se cure par repiquages ou se transfère par transformation.
— **Effet de position.** L'insertion peut interrompre un gène ou perturber l'expression des gènes
voisins; il faut vérifier que le phénotype observé provient bien de la construction et non de la
lésion créée.
Intégration chromosomique : stabilité sans antibiotique + copie unique (expression
physiologique); mais construction lourde, expression faible, effet de position.

$\square$
**Commentaire du correcteur.** L'énoncé demande « au moins un avantage et un inconvénient » :
c'est un plancher, pas un plafond, et une copie qui s'y tient exactement reste au milieu du barème. Ce

qui fait la différence, c'est de **relier l'argument au protocole du sujet** — les 12 h d'expérience du
document 10 sans antibiotique rendent la stabilité non pas préférable mais indispensable. L'argument
du nombre de copies est le second qui distingue : beaucoup de candidats le citent comme un avantage
du plasmide (plus d'expression) sans voir qu'ici il constitue un biais, puisque l'objet de l'étude est
un mécanisme physiologique de défense. Piège classique : confondre « intégration chromosomique »
et « transgenèse stable eucaryote » et parler de lignée germinale, hors sujet chez une bactérie.

**Question 12 — question rédactionnelle**

**Stratégie.** L'énoncé impose trois blocs et il faut les traiter tous les trois, dans l'ordre, avec un
équilibre à peu près égal : (1) montrer la diversité structurale des virus « à l'aide d'exemples choisis
» — donc en organisant les exemples autour de critères explicites, jamais en catalogue; (2) présenter
les grandes étapes d'un cycle viral ; (3) proposer une méthode spécifique de mise en évidence et de
quantification. Le mot « spécifique » du troisième bloc est le mot-clé : il exclut les méthodes globales
(microscopie électronique, mesure de DO) et appelle une méthode reposant sur une reconnaissance
moléculaire. Prévoir une introduction courte qui définit le virus, des transitions, et une conclusion
qui relie les trois blocs au sujet.

**Rédaction.**

Introduction. Un virus est une **entité biologique acellulaire**, un **parasite intracellulaire obli-**gatoire dépourvu de métabolisme propre et de machinerie de traduction. Il se réduit à un génome —
un seul type d'acide nucléique, ADN ou ARN — protégé par une coque protéique appelée capside,
l'ensemble formant la **nucléocapside**, parfois entourée d'une enveloppe lipidique empruntée aux
membranes de la cellule hôte. Le bactériophage $\Phi80\alpha$ étudié dans ce sujet en est un représentant,
mais il n'illustre qu'une des morphologies possibles. Nous montrerons d'abord l'ampleur de la diversité structurale des virus, avant d'établir que cette diversité recouvre un schéma fonctionnel commun,
le cycle viral, puis de proposer une méthode permettant de détecter et de quantifier spécifiquement
un virus au cours d'une infection.

**I. Une très grande diversité structurale, organisée par quelques critères**

1. La nature et la topologie du génome. C'est le critère fondateur de la classification de Baltimore. Le
génome peut être de l' **ADN double brin** (phage $\Phi80\alpha$, Adénovirus, virus de l'herpès), de l' **ADN**
**simple brin** (Parvovirus B19, phage M13), de l' **ARN double brin** (Rotavirus), de l' **ARN simple**
**brin de polarité positive**, directement traduisible comme un ARN messager (Poliovirus, SARS-
CoV-2), ou de l' **ARN simple brin de polarité négative**, qui impose au virus d'emporter sa
propre ARN polymérase ARN-dépendante dans le virion (virus de la grippe, virus de la rage, virus
Ebola). Certains enfin sont des **rétrovirus** à ARN $+$ rétrotranscrit en ADN par une transcriptase
inverse (VIH). La topologie varie aussi : génome linéaire ( $\Phi80\alpha$, Adénovirus), circulaire (virus de
l'hépatite B, phage $\varphi$ X174), monopartite ou segmenté — les huit segments du virus de la grippe A
autorisent des réassortiments génétiques entre souches, à l'origine des pandémies.

2. La symétrie de la capside. Trois grands types se dégagent.
— **Symétrie icosaédrique** (ou cubique) : la capside est un polyèdre régulier à 20 faces triangulaires,
construit par autoassemblage de capsomères identiques. C'est l'architecture la plus économe en
information génétique. Exemples : Adénovirus, Poliovirus, Papillomavirus.
— **Symétrie hélicoïdale** : les protomères s'enroulent autour du génome en une hélice régulière,
dont la longueur est fixée par celle de l'acide nucléique. Exemple canonique : le virus de la
mosaïque du tabac (TMV), bâtonnet rigide de 300 nm; les virus de la grippe et de la rage
possèdent également une nucléocapside hélicoïdale, mais souple et repliée dans une enveloppe.
— **Symétrie complexe ou mixte** : c'est le cas des **phages caudés** comme $\Phi80\alpha$, qui associent une
tête icosaédrique et une queue hélicoïdale munie de fibres — le document 1 en donne le programme
génétique complet. C'est aussi le cas des Poxvirus (variole), briques de 300 nm dépourvues de
symétrie régulière.

3. La présence ou l'absence d'enveloppe. Les virus **nus** ( $\Phi80\alpha$, Poliovirus, Adénovirus, Norovirus)
n'ont pas de bicouche lipidique : ils sont résistants à la dessiccation, aux solvants organiques et aux
détergents, ce qui explique leur transmission par voie féco-orale et leur persistance dans l'environnement — et, dans notre sujet, la possibilité de conserver le lysat à 4 $\circ$ C. Les virus enveloppés (VIH,
grippe, SARS-CoV-2, herpès) portent une membrane dérivée de l'hôte, hérissée de glycoprotéines de
surface; ils sont fragiles hors de l'organisme mais bénéficient d'une entrée par fusion membranaire
et d'un camouflage immunitaire partiel.

4. La taille. Elle s'étale sur plus d'un ordre de grandeur et demi : environ 20 nm pour un Parvovirus,
30 nm pour un Poliovirus, 60–200 nm pour un phage caudé, 100 nm pour le VIH, 300 nm pour
un Poxvirus, et jusqu'à 700 nm pour le Mimivirus, plus gros qu'une petite bactérie. Tous restent
cependant en deçà du pouvoir de résolution du microscope optique, d'où le recours obligatoire à la
microscopie électronique pour les observer directement.

**ic(oAsadéédnroivqiuruesn)u hél(icToMïdVal) nu enveloppé**
**(SARS-CoV-2)**

**(phcoamgep** $\Phi$ **le** $8$ **x** $0$ **e** $\alpha$**)**

Figure 5 — Quatre morphotypes viraux, à des échelles différentes.
**II. Une unité fonctionnelle : les grandes étapes du cycle viral**

Quelle que soit sa structure, tout virus, parce qu'il est incapable de produire son ATP et de traduire
ses ARN, doit détourner une cellule. Le cycle infectieux se décompose universellement en six étapes.

1. Attachement (adsorption). Une protéine de surface du virion — fibres caudales chez $\Phi80\alpha$, protéine
Spike chez le SARS-CoV-2, gp120 chez le VIH — reconnaît spécifiquement un **récepteur** de la
cellule cible : acide teichoïque de la paroi staphylococcique, enzyme de conversion de l'angiotensine
2 (ACE2), molécule CD4. Cette reconnaissance détermine le **tropisme** du virus, c'est-à-dire les
espèces et les tissus qu'il peut infecter. Chez les phages, l'adsorption exige souvent des cations
divalents — d'où les 5 mM de CaC $l_{2}$ ajoutés dans tout le protocole du document 2.

2. Pénétration et décapsidation. Les modalités diffèrent radicalement : un phage caudé **injecte** son
seul ADN à travers la paroi et la membrane, la capside vide restant à l'extérieur (« fantôme »); un
virus nu animal entre par **endocytose**; un virus enveloppé entre par **fusion** de son enveloppe avec
la membrane plasmique ou endosomale. Dans les deux derniers cas, une étape de **décapsidation**
libère ensuite le génome dans le cytoplasme.

3. Expression du génome viral et détournement de la cellule. Une **expression précoce** produit les
protéines non structurales : polymérases, protéines de réplication, protéines d'inhibition des défenses
de l'hôte. Chez $\Phi80\alpha$, c'est le moment de la bascule CI/Cro qui décide de la lyse ou de la lysogénie,
et c'est aussi le moment où s'exprimerait la cassette gfp insérée entre gp18 et gp19.

4. Réplication du génome. Elle emploie une stratégie propre à chaque classe de Baltimore : réplication
semi-conservative pour les virus à ADN, ARN polymérase ARN-dépendante virale pour les virus à
ARN, transcription inverse puis intégration pour les rétrovirus. Elle est massivement amplificatrice :
des centaines de copies par cellule.

5. Assemblage et maturation. Une **expression tardive** fournit les protéines de structure. Les capsides s'autoassemblent, puis le génome y est encapsidé — chez $\Phi80\alpha$, par translocation active à
travers le portail sous l'action de la terminase TerS/TerL, puis fixation de la queue préassemblée.
Des **clivages protéolytiques** de maturation rendent enfin le virion infectieux (protéase du VIH,
protéase de maturation de la capside phagique).

6. Libération. Deux modalités : la **lyse**, brutale et létale — chez $\Phi80\alpha$, l'holine perméabilise la
membrane et l'endolysine hydrolyse le peptidoglycane, libérant en une fois une centaine de virions;
ou le **bourgeonnement**, progressif, qui permet à la cellule de survivre un temps tout en produisant
du virus (VIH, grippe). Une voie particulière est celle du **cycle lysogénique** des phages tempérés,
où le génome viral s'intègre au chromosome et se transmet verticalement sans production de virions,
jusqu'à une induction ultérieure.

**1. Attachement 2. Pénétration 3. Expression**
**(récepteur) décapsidation précoce**

**induction**
**6. Libération Cy5c.leAlsysseomgébnlaiqguee : 4. Réplication**
**(lyse / bourgeonnement) intégrmataiotnur(aptrioonphage) du génome**

Figure 6 — Étapes universelles du cycle viral et embranchement lysogénique.

**III. Détecter et quantifier spécifiquement un virus : la RT-qPCR**

Deux logiques coexistent. La **quantification du pouvoir infectieux** repose sur des méthodes
biologiques : titrage en plages de lyse pour un phage (PFU $\cdot$ m $L^{-1}$, cf. Q3–Q4), dose infectieuse 50 %
en culture cellulaire (TCI $D_{50}$) pour un virus animal. Elles sont spécifiques d'une activité, mais lentes
(18 h à plusieurs jours) et incapables de détecter un virus non cultivable. La **quantification des**
**particules** repose sur des méthodes moléculaires ou immunologiques, plus rapides et plus sensibles.
C'est cette seconde famille que nous détaillons, avec la méthode de référence en diagnostic viral.

Principe. La **RT-qPCR** (transcription inverse suivie d'une PCR quantitative en temps réel) détecte
et dénombre les génomes viraux. Sa spécificité repose sur trois niveaux de reconnaissance moléculaire
indépendants : le couple d' **amorces**, choisi dans une région du génome propre au virus recherché
et absente de l'hôte; la **sonde d'hydrolyse** (type TaqMan), oligonucléotide interne marqué par un
fluorochrome émetteur en $5^{\prime}$ et un extincteur (quencher) en $3^{\prime}$ ; et la **température d'hybridation**,
ajustée au $T_{m}$ des amorces.

Déroulement. (i) Extraction des acides nucléiques de l'échantillon (prélèvement nasopharyngé, lysat
bactérien, eau usée). (ii) **Transcription inverse** de l'ARN viral en ADN complémentaire par une
transcriptase inverse — étape omise si le virus est à ADN, on parle alors simplement de qPCR.
(iii) **Amplification** : 40 cycles de dénaturation (95 $\circ$ C), hybridation des amorces et de la sonde
(dc6reo0lîa $t^{\circ}$ Cdpo)o,nlycémlpoénrrogapasoteirohtniyodnprnaoerllyllesaemTleaanqtsoapnuodlenyom:mlé'ébrmareseetd.t'eÀaumrcphelasictqousnéespéafloroérnmdgéeast.li'oenx,tiln'actcetuivriteét 5 $é^{\prime}$ **m** $\rightarrow$ **et** 3$.^{\prime}$ Leaxoflnuuocrleésacseiqnucee

Quantification. On définit le $C_{t}$ (cycle threshold), numéro du cycle auquel la fluorescence franchit
un seuil fixé au-dessus du bruit de fond. En régime d'amplification exponentielle, la quantité après
$n$ cycles vaut $Q_{n} = Q_{0}(1 + E)^{n}$ avec $E$ l'efficacité ( $E \approx 1$ pour une réaction optimale), d'où une
relation **affine entre** $C_{t}$ **et** $log_{10}(Q_{0})$ :

$C_{t} = -\frac{1}{log_{10}(1 + E)} log_{10}(Q_{0}) +$ constante$.$

La quantification est **absolue** si l'on établit une **gamme d'étalonnage** à partir de dilutions
décimales d'un standard de concentration connue (plasmide, ARN transcrit in vitro) : on trace
$C_{t} = f(log_{10} Q_{0})$, droite dont la pente vaut $-3,32$ pour $E = 1$ (puisque $log_{2} 10 \approx 3,32$ cycles
par décade), et l'on y reporte le $C_{t}$ de l'échantillon. Elle est **relative** si l'on compare simplement
l'échantillon à un calibrateur par la méthode des $\Delta\Delta C_{t}$.

$1 10^{6}$ **copies**
**).a** $104$ **copies pente** $= -3,32 \Rightarrow E = 100 \%$
**.u(** $10^{2}$ **copies** $30$
**ecn** $t$
**ecs** $0.5 C$
**ero**
**ulF** $20$
**seuil**
$0 0 10 20 30 40 2 4 6$
**Nombre de cycles** $log_{10}$ **(nombre de copies)**

Figure 7 — Courbes d'amplification en temps réel (gauche) et droite d'étalonnage $Ct = f(log_{10} Q0)$ (droite).

Témoins obligatoires. Un témoin négatif d'extraction et un témoin sans matrice (contrôle de contamination), un témoin positif (souche de référence), et un contrôle interne d'amplification —
souvent un gène de ménage de l'hôte — qui valide l'absence d'inhibiteurs de PCR dans l'échantillon.

Limites, et méthodes complémentaires. La RT-qPCR quantifie des génomes, pas des virions infectieux : elle reste positive plusieurs semaines après la guérison, lorsqu'il ne subsiste que des débris
génomiques. Pour conclure à une infection productive, on l'associe à une méthode fonctionnelle
(culture, plages de lyse) ou à la détection de protéines virales par **ELISA** ou test immunochromatographique. À l'inverse, la sérologie (recherche d'anticorps anti-viraux) témoigne d'un contact avec
le virus, présent ou passé, mais ne quantifie pas le virus lui-même.

Conclusion. Les virus forment le groupe biologique le plus divers qui soit sur le plan
structural — nature du génome, symétrie, enveloppe, taille — mais cette diversité de
forme masque une remarquable unité de fonction : tous suivent la même séquence attachement–pénétration–expression–réplication–assemblage–libération, et tous imposent à l'hôte de fournir
énergie et ribosomes. C'est cette unité qui rend possible des méthodes de détection transposables
d'un virus à l'autre, comme la RT-qPCR, et c'est aussi elle qui explique que les hôtes aient développé
des défenses ciblant des étapes communes du cycle — le système CBASS étudié dans ce sujet en est
un exemple, qui interrompt le cycle entre la réplication et la libération.
$\square$
**Commentaire du correcteur.** La question rédactionnelle se juge autant sur la forme que sur le
fond. Trois exigences structurent la note : une introduction qui définit l'objet (« virus ») et annonce
le plan; un plan visible qui suit les trois demandes de l'énoncé, sans en escamoter une — l'oubli
du troisième bloc, la méthode de détection, est l'accident le plus courant et le plus coûteux; une
conclusion qui relie au sujet. Sur le fond, l'erreur récurrente est de traiter la diversité structurale en
catalogue d'exemples juxtaposés : il faut des critères (génome, symétrie, enveloppe, taille) et, sous
chacun, deux ou trois exemples contrastés. Deuxième erreur : décrire un cycle particulier (celui du
phage, ou celui du VIH) au lieu des étapes générales illustrées par des exemples variés. Troisième
erreur : proposer, pour le dernier bloc, une méthode non spécifique — la microscopie électronique
montre des virus, elle n'identifie pas lequel; la mesure de DO ne voit rien. Le mot « spécifique »
impose une reconnaissance moléculaire (hybridation d'amorces, sonde, anticorps). Enfin, l'utilisation
du sujet lui-même comme réservoir d'exemples (le CaC $l_{2}$ pour l'adsorption, l'holine et l'endolysine
pour la libération, la lysogénie pour l'embranchement) est très valorisée : elle prouve que le candidat
a lu les documents et n'a pas plaqué un cours.
## Partie 2. Étude du système immunitaire CBASS

**Question 13**

**Stratégie.** Décoder la nomenclature : lettre = code à une lettre de l'acide aminé, nombre = position
dans la chaîne polypeptidique. Puis, à l'aide du document 6, donner la formule de la chaîne latérale,
le p $K_{a}$ du groupement ionisable et l'état de charge au pH physiologique.

**Rédaction.** La nomenclature « K9 » désigne l'acide aminé occupant la position 9 de la séquence,
codé K, etc.
— **K9 et K13 : deux lysines** (code à trois lettres Lys). Chaîne latérale $-(CH_{2})_{4} - NH_{3}^{+}$ : une
chaîne aliphatique de quatre carbones terminée par un groupement **amine primaire** en position
$\epsilon$.
— **R83 : une arginine** (Arg). Chaîne latérale $-(CH_{2})_{3} -NH-C(NH_{2})_{2}^{+}$ : trois carbones terminés
par un groupement **guanidinium**.
Caractéristiques ioniques. Ces trois résidus appartiennent à la famille des acides aminés **basiques**
(ou « à chaîne latérale chargée positivement ») :

**Résidu Code 3 L. Groupement ionisable p** $K_{R}$ **Charge à pH 7,4 pH isoélectrique**
**Lysine (K9, K13) Lys** $\epsilon$**-ammonium** $-NH_{3}^{+} \approx 10,5 +1 \approx 9,7$
**Arginine (R83) Arg guanidinium** $\approx 12,5 +1 \approx 10,8$

JduonstnifiecpaotiuornlaqulyasnitnietaàtivpeH. L7,a4 r:elation de Henderson-Hasselbalch, $pH = pK_{a} + log_{10}\bigl([A^{-}]/[AH]\bigr)$,

$+ 3$
$log_{10} \frac{[NH_{2}]}{[NH^{+}]} = 7,4 - 10,5 = -3,1 =\Rightarrow \frac{[NH_{3} ]}{[NH_{2}]} \approx 1,3 \times 10 ,$

$3$
soit **plus de 99,9 % de forme protonée**. Pour l'arginine, l'écart de 5,1 unités de pH porte ce
rapport à $\approx 10^{5}$ : la protonation est totale. Le guanidinium de l'arginine est en outre exceptionnellement stable car sa charge positive est délocalisée par résonance sur les trois atomes d'azote, ce
qui explique son p $K_{a}$ très élevé et le fait qu'il reste chargé dans pratiquement toutes les conditions
physiologiques.

K9 et K13 = lysines ( $\epsilon$-N $H_{3}^{+}, pK_{R} \approx 10,5) ;$ R83 = arginine (guanidinium,
$pK_{R} \approx 12,5) ;$ charge $+1$ chacun à pH 7,4.

$\square$
**Commentaire du correcteur.** Question de connaissance pure, à condition de savoir lire le code à
une lettre — et c'est précisément là que se joue le piège, car K pour lysine et R pour arginine sont
deux des codes les moins intuitifs (ni la lettre initiale ni la seconde). Le document 6 fournit la table :
ne pas s'en servir est une faute de méthode. Deuxième attendu, souvent négligé : la question dit «
caractéristiques ioniques », donc la réponse doit comporter des p $K_{a}$ et un état de charge à un pH
précisé, pas seulement l'étiquette « basique ». Citer le pH physiologique ( $\approx 7,4$) est indispensable :
une charge n'a de sens que rapportée à un pH. Enfin, l'argument de résonance du guanidinium, s'il
n'est pas exigible, distingue nettement une copie.

**Question 14**

**Stratégie.** La question demande d'argumenter une interaction en s'appuyant sur les propriétés
physico-chimiques des acides nucléiques. Le raisonnement est donc en deux temps : caractériser
électriquement l'ARN, caractériser électriquement la zone d'interaction du document 5, puis conclure
à la complémentarité.
**Rédaction.** Propriétés physico-chimiques de l'ARN. Un ARN est un polymère de ribonucléotides
reliés par des **liaisons phosphodiester** $3^{\prime}$– $5^{\prime}$. Chaque groupement phosphate intercalé entre deux
riboses porte une fonction acide dont le p $K_{a1} \approx 1$ : à pH physiologique (7,4), il est donc **totalement**
**déprotoné** et porte une **charge négative**. Un ARN de $n$ nucléotides porte ainsi environ $n$ charges
négatives réparties régulièrement le long de son squelette : c'est un **polyanion linéaire de forte**
**densité de charge**, et cette charge est **indépendante de la séquence**. Les bases azotées, elles, sont
apolaires, aromatiques et globalement non chargées à ce pH; elles portent en revanche des accepteurs
et donneurs de liaison hydrogène et peuvent participer à des empilements $\pi$ (stacking). Le ribose

apporte un hydroxyle $2^{\prime}$ supplémentaire, absent de l'ADN, qui offre un point de reconnaissance
spécifique de l'ARN et impose la conformation A de l'hélice lorsque l'ARN se replie.
Propriétés de la zone d'interaction (document 5). La cartographie du potentiel électrostatique de
surface de la cyclase Ssc-CdnE03 révèle une protéine globalement **acide** — les zones rouges (potentiel négatif) dominent la surface — à l'exception d'une poche nettement bleue, donc de potentiel
**positif**, encadrée sur le document et identifiée comme la « zone d'interaction ARN-cyclase ». L'agrandissement montre que ce potentiel positif est produit par la convergence spatiale des chaînes latérales
de **K9, K13 et R83** — trois résidus basiques éloignés dans la séquence primaire mais rapprochés
par le repliement tridimensionnel, ce qui définit un **site actif discontinu**.
Argumentation de la liaison. L'interaction repose sur une **complémentarité électrostatique** :
— **Liaisons ioniques (ponts salins)** entre les groupements ammonium $-NH_{3}^{+}$ des lysines, le
guanidinium de l'arginine, et les oxygènes $PO_{4}^{-}$ du squelette de l'ARN. Ce sont les interactions
non covalentes les plus énergétiques après la liaison covalente ( $\approx 20$ kJ $\cdot$ mo $l^{-1}$ chacune), et leur
multiplicité assure une forte affinité globale (avidité).
— **Liaisons hydrogène** : le guanidinium de l'arginine est un donneur bidentate, capable de former
deux liaisons hydrogène simultanées avec les deux oxygènes non pontants d'un même phosphate
— géométrie idéale, qui explique la surreprésentation des arginines dans les sites de liaison aux
acides nucléiques.
— **Effet entropique** : la formation de chaque pont salin libère des molécules d'eau et des contreions (N $a^{+}$, M $g^{2+}$) jusqu'alors ordonnés autour des deux partenaires, ce qui augmente l'entropie
du système et stabilise le complexe.
Le corollaire important est que ces interactions portent sur le **squelette** et sont donc a priori **non**
**spécifiques de séquence**. La spécificité observée en Q18 ne peut donc pas venir de ce seul contact
électrostatique : elle vient nécessairement de la **structure secondaire et tertiaire** de l'ARN ligand
(tiges-boucles, hélices en conformation A) qui doit s'adapter géométriquement à la poche. On peut
également prévoir que la liaison est **sensible à la force ionique** : une forte concentration en sel
écrante les charges et dissocie le complexe — propriété que l'on exploitera précisément pour éluer
l'ARN de la colonne d'affinité (Q15).

ARN polyanionique s(aplhinossp+haltiaeissodnésprHo,tonnoéns)sp $\leftarrow$ é $\rightarrow$ cifipquocehsedebasséiqquueen(cKe.9, K13, R83) : ponts

$\square$
**Commentaire du correcteur.** Le raisonnement attendu est symétrique : charge de l'ARN et
charge de la protéine. Une copie qui ne parle que de la protéine, ou que de l'ARN, ne démontre rien.
Le p $K_{a}$ du phosphate ( $\approx 1$) est l'argument quantitatif qui fonde tout le reste : sans lui, l'affirmation
« l'ARN est négatif » reste un slogan. Piège d'interprétation du document : les couleurs sont celles
du potentiel électrostatique — rouge = négatif, bleu = positif, convention explicitée par l'énoncé —
et il faut résister à l'automatisme « rouge = chaud = positif », inversion qui ruine la question. Le
point qui distingue une très bonne copie est la remarque finale sur la **non-spécificité de séquence**
d'une interaction purement électrostatique : elle anticipe Q17 et Q18, où l'on découvrira que seule
une espèce d'ARN se fixe, ce qui exige une explication structurale et non seulement ionique.

**Question 15**

**Stratégie.** Le format est imposé : un schéma légendé et explicité. On dessine donc les cinq étapes
canoniques d'une chromatographie d'affinité, puis on précise pour chacune ce qui est présent dans la
colonne dans le cas particulier de l'étude — c'est le « en explicitant celles qui permettent l'obtention
des ARN liés » de l'énoncé.
**Rédaction.** La chromatographie d'affinité est une méthode séparative reposant sur une **interaction**
**biospécifique et réversible** entre un **ligand** greffé sur la phase stationnaire et l'espèce à purifier.
Ici, l'objet purifié n'est pas la protéine mais son partenaire : le ligand immobilisé est la **cyclase**
**Ssc-CdnE03**, et l'on recherche les **ARN** capables de s'y fixer.

**m+actyrciclaes(eaggraerffoséee) eAxRtrNaiatffid'nAsR+NAtRotNalnon affinstampon d'élution**
**(imNiadCalzo1leM) ou**

**1. Équilibration 2. Dépôt 3. Lavage 4. Élution 5. Éluat**

**éliminés**
$\rightarrow$ **éAleRcNtroapffihonrsèpseur(idfioécs. 7)**

Figure 8 — Les cinq étapes de la chromatographie d'affinité appliquée à la capture des ARN liant la cyclase Ssc-
CdnE03.
Explicitation étape par étape.
1. **Préparation et équilibration.** La cyclase Ssc-CdnE03, produite par voie recombinante avec
une étiquette (tag) polyhistidine, est immobilisée sur la matrice — soit par couplage covalent
sur une résine activée (Sépharose-CNBr), soit par chélation N $i^{2+}$-NTA qui retient l'étiquette. La
colonne est ensuite rincée par le **tampon d'équilibration**, de pH et de force ionique choisis pour
rendre l'interaction possible : pH $\approx 7,5$ (les lysines et l'arginine y sont bien protonées, cf. Q13) et
force ionique **faible** (typiquement 50–150 mM NaCl), car un excès de sel écranterait les charges
et empêcherait la fixation.
2. **Dépôt de l'échantillon.** On charge sur la colonne l' **extrait d'ARN total** correspondant à la
condition testée (« $-$ », « RN4220 » ou « $\Phi80\alpha$ »). Le débit est lent, pour laisser au système le
temps d'atteindre l'équilibre de liaison. Les ARN possédant la structure reconnue par la poche
basique s'y fixent; tous les autres traversent.
3. **Lavage.** On fait passer plusieurs volumes de colonne de tampon d'équilibration. Cette étape
**élimine les ARN non retenus et les interactions faibles ou non spécifiques** ; elle conditionne toute la pureté du résultat final. Un lavage insuffisant laisserait des ARN adsorbés non
spécifiquement et produirait un faux positif sur le gel du document 7; un lavage trop agressif
décrocherait le ligand recherché.
4. **Élution.** On rompt volontairement l'interaction. Trois voies sont possibles : (i) **augmentation**
**de la force ionique** (NaCl 0,5 à 1 M), qui écrante les interactions électrostatiques — la voie
la plus logique ici, compte tenu de la nature ionique de la liaison établie en Q14; (ii) **élution**
**compétitive** par un excès de ligand libre; (iii) **élution de l'ensemble complexe** par l'imidazole
si le système repose sur une étiquette histidine, la protéine et son ARN sortant alors ensemble.
**C'est cette étape, et elle seule, qui fournit les ARN liés à la cyclase** recherchés par
l'énoncé.
5. **Récupération de l'éluat et analyse.** Les fractions d'élution sont collectées, éventuellement
déprotéinisées et concentrées, puis déposées sur gel d'agarose — c'est exactement le contenu du
document 7.
Équilibration $\rightarrow$ dépôt $\rightarrow$ lavage $\rightarrow$ **éluti** c **o** y **n** cl **(** a **f** s **o** e **r**. **ce ionique)** $\rightarrow$ éluat = ARN liés à la

$\square$
**Commentaire du correcteur.** L'énoncé impose un schéma : une réponse en prose, même exhaustive, est amputée. Le schéma doit être légendé (colonne, matrice, ligand, tampons, fractions) et
**explicité** (une phrase par étape). Le piège de fond est l'inversion du couple ligand/analyte : dans
l'usage courant de la chromatographie d'affinité, on greffe un petit ligand pour purifier une protéine;

ici on greffe la protéine pour purifier ses ARN partenaires. Le candidat qui décrit une purification
de la cyclase répond à côté. Deuxième piège : oublier de préciser quelle étape donne le produit recherché, alors que l'énoncé le demande explicitement — c'est l'élution, pas le lavage. Troisième point
discriminant : justifier le mode d'élution par la nature de l'interaction établie en Q14 (électrostatique
$\Rightarrow$ élution saline), ce qui relie les deux questions au lieu de réciter un protocole standard.

**Question 16**

**Stratégie.** Deux données suffisent : la charge des acides nucléiques en conditions d'électrophorèse,
et le sens de migration lisible sur le gel (les grands fragments en haut, les petits en bas).
**Rédaction.** Charge de l'échantillon. Comme établi en Q14, un ARN est un **polyanion** : à pH neutre
ou alcalin (le tampon TAE ou TBE d'une électrophorèse d'acides nucléiques est à pH $\approx 8$), tous ses
phosphates sont déprotonés. La charge portée est en outre **proportionnelle à la longueur** de la
molécule, donc le rapport charge/masse est **constant** : la migration ne dépend alors que de l'effet
tamis de la matrice d'agarose, et les molécules **courtes migrent plus loin** que les longues.
Sens de migration. Sous l'effet du champ électrique, un ion migre vers l'électrode de signe opposé
au sien. Les ARN, chargés négativement, migrent donc vers l' **anode**, pôle **positif**. C'est la règle
mnémotechnique : les acides nucléiques vont toujours vers le +.
Lecture du document 7. L'échelle de tailles portée à droite du gel décroît du haut vers le bas (2000,
1000, 500, 400, 200, 100, 50 nt) : les molécules les plus courtes sont donc les plus basses, ce qui
signifie que la migration s'est faite **du haut vers le bas**. Les puits de dépôt sont en haut, du côté
de E1, et le front de migration en bas, du côté de E2. Par conséquent :

$\frac{Électrode Position Polarité Nom}{E1 haut (côté des puits) \ominus (négatif) cathode}$

E2 bas (côté du front) $\oplus$ (positif) **anode**

**» 022**
$-$ **4N** $\alpha08$
**« R** $\Phi$

**E1**
**cath(o** $\ominus$ **de)**
**2 000 nt**

**NR**
**As 1 000 nt**
**ed**
**noi**
**tar 500 nt**
**gi 400 nt**
**me**
**ds 200 nt**
**nes**
**100 nt**
**an(o** $\oplus$ **de)**
**50 nt**
**E2**

Figure 9 — Relecture annotée de l'électrophorégramme du document 7.
E1 = cathode, pôle négatif $(\ominus) ;$ E2 = anode, pôle positif $(\oplus).$
$\square$
**Commentaire du correcteur.** Question courte et très rentable, à condition de ne pas inverser
les noms : cathode et anode sont définies par la réaction électrochimique (réduction à la cathode,
oxydation à l'anode) et non par le signe, et le signe s'inverse justement entre électrolyse et pile —

d'où les inversions fréquentes. En électrophorèse, on est en régime imposé (électrolyse) : l'anode est
le pôle $+$. Le second attendu est la justification : donner les noms sans dire pourquoi (charge négative
des phosphates, position des puits déduite de l'échelle de tailles) ne vaut que la moitié des points.
Enfin, l'erreur la plus grossière consisterait à placer les puits en bas : il suffit de regarder l'échelle de
tailles pour trancher, c'est un réflexe de lecture de document à acquérir.

**Question 17**

**Stratégie.** Question de méthodologie expérimentale : identifier la nature du témoin et l'hypothèse
qu'il permet d'écarter. On raisonne en se demandant « que conclurait-on si ce témoin manquait? ».
**Rédaction.** L'échantillon « RN4220 » contient l'ARN total de bactéries **non infectées** : ARN
ribosomiques (qui représentent 80 à 85 % de l'ARN total), ARN de transfert, ARN messagers
bactériens, petits ARN régulateurs. Il constitue un **témoin négatif biologique**, à ne pas confondre
avec le témoin « $-$ » qui, lui, est un témoin technique sans aucun ARN.
Cet échantillon permet de tester une hypothèse alternative précise : la cyclase retient-elle n'importe
quel ARN? La question est légitime, et même attendue, puisque l'interaction établie en Q14 est de
nature **électrostatique** et porte sur le squelette phosphate, commun à tous les ARN. Si la fixation
n'était due qu'à la charge, tout ARN bactérien abondant — à commencer par les ARN ribosomiques
16S (1540 nt) et 23S (2900 nt) — serait retenu et apparaîtrait sur le gel. Le témoin RN4220 tranche
donc entre deux interprétations :
— **si une bande apparaissait** dans la piste RN4220 : la fixation serait **non spécifique**, la colonne
se comporterait comme un simple échangeur de cations, et la bande observée dans la piste $\Phi80\alpha$
n'aurait aucune signification biologique;
— **si aucune bande n'apparaît** : la cyclase ne retient pas les ARN de l'hôte non infecté; toute
bande observée dans la piste $\Phi80\alpha$ est alors nécessairement liée à l' **infection**, ce qui valide
l'expérience.
Ce témoin remplit donc simultanément trois fonctions : il contrôle la **spécificité** du ligand, il valide
la **qualité du lavage** (un lavage insuffisant se traduirait par un bruit de fond dans cette piste),
et il fournit la **ligne de base biologique** à laquelle comparer la piste infectée. Accessoirement, il
vérifie aussi que la cyclase ne retient pas les ARN de la bactérie qui l'héberge — ce qui, du point
de vue physiologique, serait catastrophique pour la cellule, puisque le système déclencherait alors
sa propre mort en permanence : le témoin documente donc aussi l'absence d' **auto-immunité** du
système CBASS.

Témoin négatif biologique : il vérifie que la cyclase ne fixe pas les ARN de l'hôte, donc
que toute fixation observée est spécifique de l'infection.

$\square$
**Commentaire du correcteur.** Une réponse du type « c'est un témoin négatif » est vraie mais
insuffisante : la question demande l'intérêt, c'est-à-dire l'hypothèse que le témoin permet de rejeter.
Il faut donc formuler explicitement le contrefactuel (« si une bande apparaissait ici, alors... »). Le
point qui distingue est de rappeler pourquoi ce contrôle est particulièrement nécessaire ici : parce
que la liaison démontrée en Q14 est électrostatique et donc a priori non spécifique de séquence, ce
qui rend l'hypothèse de la rétention aveugle parfaitement plausible. Autre distinction possible : ne
pas confondre les deux témoins du document 7 — le « $-$ » contrôle la colonne elle-même (absence
de contamination, absence d'ARN endogène coélué avec la cyclase recombinante), le « RN4220 »
contrôle la spécificité biologique. Enfin, l'argument d'auto-immunité est un vrai bonus de réflexion :
un système qui se déclencherait sur les ARN de son propre hôte serait contre-sélectionné.

**Question 18**

**Stratégie.** Analyser d'abord (décrire piste par piste, en donnant la taille estimée de la bande par
rapport à l'échelle), puis conclure — c'est-à-dire remonter du résultat au mécanisme d'activation.
Ne pas mélanger les deux temps.

**Rédaction.** Analyse. Le gel comporte trois pistes correspondant aux trois éluats de chromatographie
d'affinité.
— **Piste «** $-$ **» (sans ARN)** : aucune bande. La colonne ne libère par elle-même aucun acide
nucléique; il n'y a ni contamination ni ARN coélué avec la protéine recombinante. Le contrôle
technique est validé.
— **Piste « RN4220 » (ARN de cellules non infectées)** : aucune bande visible. Bien que
l'échantillon déposé sur la colonne contînt la totalité des ARN d'une bactérie — donc une immense
majorité d'ARN ribosomiques — **aucun** n'a été retenu de façon assez stable pour se retrouver
dans l'éluat. La cyclase ne se comporte donc pas comme un échangeur d'anions généraliste.
— **Piste «** $\Phi80\alpha$ **» (ARN de cellules infectées)** : une bande **unique, fine et bien définie**,
située entre les repères 500 et 1000 nt et nettement plus proche du repère 1000 : sa taille est de
l'ordre de **700 à 900 nucléotides**. Le caractère unique et net de la bande est aussi informatif
que sa présence : il exclut un mélange hétérogène et désigne **une seule espèce d'ARN**.
Interprétation. La comparaison des pistes 2 et 3 est le cœur du résultat : les deux échantillons ont
subi le même traitement, ont été chargés sur la même colonne et diffèrent par un seul paramètre, la
présence ou l'absence d'infection phagique. La bande n'apparaît qu'en présence d'infection : l'ARN
retenu est donc **apparu avec l'infection**. Deux origines sont possibles, et le document ne permet
pas à lui seul de trancher — il faudrait séquencer la bande :
1. un **ARN d'origine virale** (transcrit du phage), hypothèse la plus directe et celle que retiennent
les auteurs de l'étude d'origine;
2. un ARN bactérien dont la transcription serait **induite** par l'infection, ou un ARN bactérien
modifié par le phage.
Dans les deux cas, la conclusion sur le mécanisme est la même.
Conclusion sur l'activation de la cyclase. La cyclase Ssc-CdnE03 est une enzyme **allostérique dont**
**l'activateur est un ARN spécifique produit lors de l'infection**. Elle fonctionne donc comme
un **senseur moléculaire de l'infection** : en absence de phage, l'ARN activateur n'existe pas, la
poche basique reste vide, l'enzyme est inactive et la bactérie ne synthétise pas de nucléotides cycliques. Dès l'infection, l'ARN viral s'accumule, se fixe dans la poche K9/K13/R83, provoque un
changement conformationnel qui organise le site catalytique, et la cyclase produit alors les oligonucléotides cycliques seconds messagers. On tient ici le premier maillon de la cascade CBASS, celui
de la **détection du non-soi**.
La spécificité observée impose enfin une précision sur la nature de la reconnaissance : puisque le
contact électrostatique établi en Q14 n'est pas spécifique de séquence, la sélectivité provient nécessairement de la structure secondaire/tertiaire de cet ARN — une conformation particulière
(tige-boucle, hélice A d'une longueur donnée) que seul l'ARN viral adopte et qui s'ajuste à la géométrie de la poche. Charge et forme se combinent : la charge fournit l'énergie de liaison, la forme
fournit la sélectivité.

Un seul ARN, de $\approx 700$– $900$ nt, présent uniquement lors de l'infection, se fixe à la
cyclase : la cyclase est activée par la reconnaissance **spécifique** d'un ARN viral.

$\square$
**Commentaire du correcteur.** Deux verbes, donc deux paragraphes : « analyser » (ce que je vois,
piste par piste, avec estimation de taille) puis « conclure » (ce que j'en déduis sur le mécanisme).
Fusionner les deux fait perdre la structure et donc des points. L'erreur la plus fréquente est de ne pas
exploiter l' **absence** de bande dans la piste RN4220 : c'est pourtant elle, et non la présence de la bande
dans la piste $\Phi80\alpha$, qui démontre la spécificité — un résultat négatif informatif vaut autant qu'un
résultat positif. Deuxième attendu : estimer la taille par rapport aux repères plutôt que de dire «
une bande apparaît »; le sujet fournit une échelle, il faut s'en servir. Piège d'honnêteté scientifique :
affirmer que la bande est un ARN viral est une extrapolation — le gel prouve seulement qu'elle
est liée à l'infection; signaler qu'un séquençage serait nécessaire pour trancher est exactement le
genre de prudence attendue. Enfin, la conclusion doit employer le mot senseur ou l'idée d'activation
allostérique : la question porte sur « les mécanismes d'activation », pas seulement sur la description
du gel.

**Question 19**

**Stratégie.** Lecture directe du document 8a, en associant chaque code couleur du modèle en rubans
à un type de structure secondaire, puis en nommant l'architecture d'ensemble.
**Rédaction.** Le modèle tridimensionnel du document 8a, présenté en représentation « rubans »
(ribbon) sous deux angles de vue, permet d'identifier trois éléments.
— **Des feuillets** $\beta$ **(jaunes)**, figurés par de larges flèches plates : ils sont **très majoritaires** et
constituent l'ossature de la protéine. Ils sont **antiparallèles** — les flèches voisines pointent en
sens opposés — et, fait remarquable, **enroulés en cylindre fermé**. Cette structure porte un
nom : le **tonneau** $\beta$ ( $\beta$-barrel, ou « $\beta$-can »), constitué de **11 brins** $\beta$ antiparallèles chez la GFP.
Rappelons qu'un feuillet $\beta$ est stabilisé par des liaisons hydrogène inter-brins entre le C=O d'un
résidu et le N–H d'un résidu du brin voisin, la chaîne y étant en conformation étendue (translation
$\approx 0,34$ nm par résidu).
— **Des hélices** $\alpha$ **(violettes)**, figurées par des rubans en spirale : elles sont peu nombreuses et
courtes. L'une d'elles, essentielle, traverse **l'axe central du tonneau** et **porte le chromo-**phore, que l'on aperçoit au centre en représentation « boules et bâtonnets » (bleu clair). Les
autres, en position terminale, referment les extrémités du cylindre. Une hélice $\alpha$ est stabilisée
par des liaisons hydrogène intra-chaîne entre le C=O du résidu $i$ et le N–H du résidu $i + 4$, avec
un pas de 0,54 nm pour 3,6 résidus par tour.
— **Des coudes et boucles (verts)**, structures non répétitives assurant les changements de direction entre brins consécutifs; ils ne constituent pas à proprement parler une structure secondaire
régulière, mais leur mention montre une lecture complète du document.

**11 brins** $\beta$ **antiparallèles**

**hélice** $\alpha$ **axiale**
**chromophore (centre)**

**« tonneau** $\beta$ **» (** $\beta$**-can),** $\approx 4,2$ **nm** $\times$ **2,4 nm**

Figure 10 — Architecture en tonneau $\beta$ de la GFP.
Signification fonctionnelle. Cette architecture n'est pas anecdotique : le tonneau constitue une **cage**
**rigide et étanche** qui isole le chromophore du solvant. C'est elle qui empêche la dissipation non
radiative de l'énergie d'excitation par collision avec les molécules d'eau, et qui confère à la GFP son
rendement quantique de fluorescence élevé ( $\approx 0,8$) ainsi que sa remarquable stabilité (résistance au
pH, à la température, aux protéases).

Structures secondaires : feuillets $\beta$ antiparallèles (11 brins, tonneau $\beta)$ et hélices $\alpha$, dont
une axiale portant le chromophore.

$\square$
**Commentaire du correcteur.** La question dit « la ou les structure(s) secondaire(s) » : le pluriel
entre parenthèses est un indice, il y en a bien deux. Répondre « un tonneau $\beta$ » seul est incomplet
— l'hélice axiale est visible et fonctionnellement décisive. Piège de vocabulaire : le tonneau $\beta$ n'est
pas une structure secondaire mais un motif de structure **tertiaire**, résultant de l'agencement dans
l'espace de structures secondaires (les brins $\beta$). Une copie rigoureuse le précise. Autre exigence :
qualifier les feuillets d' **antiparallèles**, information directement lisible sur l'orientation des flèches
et qui prouve qu'on a réellement examiné le modèle. Enfin, ajouter la conséquence fonctionnelle
(protection du chromophore) n'est pas demandé mais valorise, et prépare la question 21.

**Question 20**

**Stratégie.** L'énoncé insiste : « la nature et le nombre précis ». Il faut donc compter, et nommer. Le
document 8b donne directement les trois résidus impliqués.
**Rédaction.** Le document 8b montre l'état « pré-cyclisation » du chromophore et identifie explicitement les trois résidus qui le constituent : Ser65, Tyr66 et Gly67.
Nombre. Le chromophore est formé de **trois acides aminés**, et de trois seulement — un **tripeptide**
contigu de la chaîne polypeptidique, aux positions 65, 66 et 67. C'est là le fait remarquable de la
GFP : le chromophore n'est pas un cofacteur importé (contrairement à l'hème d'une hémoglobine
ou au rétinal d'une rhodopsine), il est **intrinsèque à la séquence protéique** et se forme tout seul.
Nature des trois résidus.

**Position Résidu Chaîne latérale Rôle dans le chromophore**
65 Sérine (Ser, S) $-CH_{2}OH$, polaire non chargée Fournit le carbonyle attaqué lors de la
cyclisation
66 Tyrosine (Tyr, Y) $-CH_{2} - C_{6}H_{4} - OH$, aroma- Apporte le **cycle phénolique**, cœur du
tique polaire système conjugué
67 Glycine (Gly, G) $-H$, la plus petite, achirale Fournit l'azote nucléophile; sa petitesse
rend la cyclisation possible

Nature chimique du chromophore mature. Après maturation (Q21), ces trois résidus forment le **4-**
**(p-hydroxybenzylidène)-5-imidazolinone** : un cycle **imidazolinone** à 5 sommets (issu de la
cyclisation Ser65–Gly67) relié par un **pont méthylidène** $= CH-$ au **cycle phénolique** de la
tyrosine. L'ensemble constitue un système de **doubles liaisons conjuguées** étendu sur les deux
cycles, seul responsable de l'absorption dans le visible et donc de la couleur.

Trois acides aminés contigus : Ser65 – Tyr66 – Gly67, formant après maturation le
p-hydroxybenzylidène-imidazolinone.

$\square$
**Commentaire du correcteur.** « Le nombre précis » est un avertissement : la réponse attendue est
le chiffre **3**, et une copie qui décrit qualitativement sans compter rate la consigne. Deuxième piège :
identifier les résidus par leur code à une lettre plutôt que par leur nom complet — Ser, Tyr, Gly
doivent être nommés en toutes lettres au moins une fois. Troisième point, souvent omis : dire que
ces trois résidus sont contigus dans la séquence primaire, ce qui est le fait remarquable de la GFP
et explique qu'un simple transfert du gène suffise à rendre n'importe quel organisme fluorescent,
sans avoir à lui apporter d'enzyme ni de cofacteur. Enfin, préciser que la tyrosine apporte le noyau
aromatique du système conjugué prépare la question 22 sur les spectres.

**Question 21**

**Stratégie.** Le document 8b est un schéma réactionnel en trois états (pré-cyclisation, intermédiaire,
chromophore mature) avec, sur la flèche, $O_{2}$ consommé et $H_{2}O_{2}$ produit. Il faut nommer les types
de réaction et expliquer ce qui, chimiquement, crée le chromophore.
**Rédaction.** Le tripeptide Ser65-Tyr66-Gly67, une fois la protéine repliée en tonneau, subit une
**maturation post-traductionnelle autocatalytique** en trois modifications successives.

**n** 2. **déshydratatnion**
Ser65-Tyr66-Gly67 $\frac{1. cyclisatio}{aque N de G}$ Intermédiaire $\frac{3. oxydatio}{O ; +O_{2} \rightarrow}$ Chromophore
(état pré-cyclisatio $n_{a})_{tt} l_{y67}$ cyclisé (hémiamin $a_{-}$ l$)_{H_{2}} H_{2O_{2}}$ mature conjugué

**Figure 11 — Les trois modifications de la maturation du chromophore de la GFP (d'après le document 8b).**
1. Cyclisation intramoléculaire. L' **azote de la fonction amide de Gly67**, nucléophile, attaque
le **carbone du carbonyle de Ser65**, électrophile. Il se forme un **hétérocycle à cinq sommets**
de type imidazolinone, à l'état d'hémiaminal (le document 8b montre bien un carbone portant

simultanément $-$ OH et $-$ NH dans l'intermédiaire). Cette réaction n'est possible que parce que le
repliement en tonneau a préalablement rapproché et contraint les trois résidus dans une géométrie
favorable : c'est la structure tertiaire qui rend la chimie possible.
2. Déshydratation. L'élimination d'une molécule d'eau ($-H_{2}O$) à partir de l'hémiaminal aromatise
partiellement le cycle et installe une première double liaison C=N dans l'imidazolinone.
3. Oxydation par le dioxygène. C'est l'étape décisive et la seule qui exige un réactif extérieur. Le
**dioxygène** $O_{2}$ oxyde la liaison $C_{\alpha}-C_{\beta}$ de la **tyrosine 66**, créant une **double liaison exocyclique**
$= CH-$ entre le cycle imidazolinone et le cycle phénolique. Le document 8b indique la production
concomitante de **peroxyde d'hydrogène** $H_{2}O_{2}$ (et d'eau). C'est cette double liaison qui **met en**
**conjugaison** les deux cycles : le système $\pi$ délocalisé s'étend alors sur l'ensemble du chromophore,
l'écart énergétique entre orbitales HOMO et LUMO diminue, et l'absorption passe de l'ultraviolet
lointain au proche UV/visible. **Avant cette oxydation, la protéine n'est pas fluorescente ;**
**après, elle l'est.**
Conséquences pratiques.
— La maturation est **autocatalytique** : aucune enzyme accessoire, aucun cofacteur n'est requis, ce
qui explique que le seul gène gfp suffise à rendre fluorescent n'importe quel organisme — bactérie,
levure, plante, animal.
— Elle exige en revanche **de l'oxygène** : en anaérobiose stricte, la GFP est produite mais reste
noire. C'est une limite réelle pour l'étude des bactéries anaérobies.
— Elle est **lente** : de quelques minutes à quelques dizaines de minutes selon les variantes. Il existe
donc un **délai** entre la traduction de la protéine et l'apparition du signal, dont il faudra tenir
compte dans l'interprétation cinétique du document 10.
— Le chromophore mature existe enfin sous deux formes en équilibre acido-basique, **phénol** (neutre)
et **phénolate** (anionique), visibles toutes deux sur le document 8b — ce qui expliquera les deux
maxima d'excitation observés en Q22.
(1) Cyclisation $(N de Gly$ p $6$ a $7$ r $\rightarrow$ O $C($ a $=$ ve $O$ c p $d$ r $e$ o $S$ d $e$ u $r$ c $6$ t $5$ io$)$ n $\rightarrow$ d(e2)Hd $O$ ésh$)$ y$.$ dratation $\rightarrow$ (3) oxydation
$2 2 2$
$\square$
**Commentaire du correcteur.** L'énoncé demande « le type de modifications » : il faut donc nommer les réactions (cyclisation, déshydratation, oxydation) et pas seulement paraphraser le schéma. La
modification la plus souvent oubliée est la déshydratation, coincée entre deux étapes plus spectaculaires. Le point qui distingue est d'expliquer pourquoi ces réactions créent la fluorescence, c'est-à-dire
d'invoquer la **conjugaison** du système $\pi$ et la diminution de l'écart HOMO–LUMO : sans cette explication, on décrit sans comprendre. Piège de lecture du document : le $O_{2}$ et le $H_{2}O_{2}$ sont écrits
sur la flèche — les ignorer, c'est manquer l'étape d'oxydation, et donc l'essentiel. Enfin, signaler la
dépendance à l'oxygène et le délai de maturation montre qu'on anticipe les limites d'interprétation
du document 10, ce qui est très valorisé en fin de sujet.

**Question 22**

**Stratégie.** Lire les maxima sur le document 8c, choisir en conséquence, puis relier au mécanisme de
la fluorescence (diagramme de Perrin-Jablonski simplifié et déplacement de Stokes). Ne pas oublier
de justifier le choix en termes de séparation spectrale.
**Rédaction.** Lecture des spectres. Le document 8c superpose deux courbes.
— Le **spectre d'excitation** (bleu, axe des absorbances) présente un **maximum principal vers**
**395 nm** et un **épaulement secondaire, d'amplitude** $\approx 0,25$**, vers 475 nm**. Ces deux bandes
correspondent aux deux formes du chromophore en équilibre (Q21) : la forme **phénol** neutre
absorbe vers 395 nm, la forme **phénolate** anionique, plus conjuguée donc plus basse en énergie,
absorbe vers 475 nm.
— Le **spectre d'émission** (vert) présente un **maximum unique vers 508 nm**, avec une décroissance étalée vers 550–570 nm. Le fait qu'une seule bande d'émission réponde à deux bandes
d'excitation traduit une déprotonation de l'état excité : quelle que soit la forme excitée, l'émission
part du même état.

Choix des longueurs d'onde.
— **Excitation :** $\lambda_{exc} = 395$ nm (proche UV/violet), qui donne le signal maximal. En pratique,
sur un microscope à épifluorescence ou un cytomètre, on utilise souvent le pic secondaire à **475–**
**488 nm** (raie 488 nm du laser argon, ou LED bleue) : le rendement est plus faible mais l'excitation
bleue est bien moins phototoxique pour les cellules vivantes et provoque moins d'autofluorescence
cellulaire — argument décisif ici, puisque l'on observe des bactéries vivantes pendant 12 h.
— **Émission :** on collecte autour de $\lambda_{em} = 508$ nm, en pratique au moyen d'un filtre passe-bande
centré sur 510 nm et large de $\approx 30$ nm (500–530 nm), qui recueille le maximum du signal en
excluant la lumière d'excitation.
Lien avec le mécanisme de fluorescence. Le phénomène s'explique par le diagramme de Perrin-
Jablonski, en trois temps :
1. **Absorption** ( $\approx 10^{-15}$ s) : le chromophore absorbe un photon d'énergie $E = hc/\lambda_{exc}$ et passe de
l'état fondamental $S_{0}$ à un niveau vibrationnel excité de l'état $S_{1}$.
2. **Relaxation vibrationnelle et conversion interne** ( $10^{-12}$– $10^{-10}$ s) : l'énergie excédentaire est
dissipée **sans émission de lumière**, sous forme de chaleur, jusqu'au niveau vibrationnel le plus
bas de $S_{1}$.
3. **Émission de fluorescence** ( $\approx 10^{-9}$ s) : le retour à $S_{0}$ s'accompagne de l'émission d'un photon
d'énergie $E^{\prime} = hc/\lambda_{em} < E$.
Comme $E^{\prime} < E$, on a nécessairement $\lambda_{em} > \lambda_{exc}$ : c'est le **déplacement de Stokes**. Ici :

$\Delta\lambda_{Stokes} = 508 - 395 = 113$ nm

Vérifions énergétiquement, avec $hc = 1240$ eV $\cdot$ nm :

$E = \frac{1240}{395} = 3,14$ eV$, E^{\prime} = \frac{1240}{508} = 2,44$ eV$, E - E^{\prime} = 0,70$ eV$,$

soit environ 22 % de l'énergie du photon incident dissipée sous forme non radiative — le reste étant
réémis, d'où le rendement quantique élevé de la GFP.

**Stokes = 113 nm relaxation**
**eé** $1 S_{1}$
**sil**
**am Excitation m**
**ro n8**
**né Émission 05**
**sti** $0.5$ **on**
**net mn iss**
**nI 5 im**
**93 é**
$0 3_{50} 4_{00} 4_{50} 5_{00} 5_{50} 6_{00} \frac{n}{p}_{\frac{oit}{r}}$

$L_{ongueur} d_{'onde} (_{nm)}$ **S** $0 \frac{os}{ba}$

Figure 12 — Spectres d'excitation et d'émission de la GFP (reconstruction du document 8c) et diagramme de Perrin-
Jablonski associé.
$\lambda_{exc} \approx 395$ nm$, \lambda_{em} \approx 508$ nm$, \Delta\lambda_{Stokes} \approx 113$ nm
$\square$
**Commentaire du correcteur.** La question comporte deux volets, « choisir » et « faire le lien avec
le mécanisme » : les copies traitent souvent le premier et bâclent le second. Le mécanisme attendu
tient en une phrase clé — une partie de l'énergie absorbée est dissipée non radiativement, donc le
photon réémis est moins énergétique, donc de plus grande longueur d'onde — mais il faut la dire.
Piège de lecture : le double pic d'excitation n'est pas un artefact, il correspond aux formes phénol et
phénolate; l'expliquer relie la question 21 à la question 22 et distingue nettement. Piège pratique :
oublier de justifier le choix d'excitation à 488 nm plutôt qu'à 395 nm dans un contexte d'imagerie
de cellules vivantes (photo-toxicité, autofluorescence). Enfin, il ne faut jamais choisir une longueur
d'onde d'excitation qui empiète sur le domaine d'émission, ni un filtre d'émission qui laisserait passer

l'excitation : le déplacement de Stokes est précisément ce qui rend la séparation possible, et c'est
aussi ce qui permettra de distinguer la GFP (verte, 508 nm) de l'iodure de propidium (rouge, 617 nm)
dans la même cellule.

**Question 23**

**Stratégie.** Deux propriétés à croiser : la structure chimique du document 9 (donc les charges) et
la donnée d'usage (« membrane impermeant », intercalant de l'ADN, fluorescent). On construit le
raisonnement en trois temps : cellule intacte, cellule lésée, exploitation.
**Rédaction.** Structure et propriétés de l'iodure de propidium (IP). Le document 9 montre un noyau
**phénanthridinium** plan et aromatique, portant deux fonctions amine primaire ($-NH_{2}$) et un
substituant phényle, relié par une chaîne propylène à un **ammonium quaternaire triéthylé**. Les
charges sont décisives :
— l'azote du cycle phénanthridinium porte une **charge positive permanente**;
— l'ammonium quaternaire porte une **seconde charge positive permanente**, non titrable, indépendante du pH (contrairement à une amine ordinaire, un azote quaternaire n'a pas de doublet
libre à protoner ou déprotoner).
L'IP est donc un **dication permanent**, associé à deux iodures. C'est une molécule **très polaire,**
**hydrosoluble, et de masse molaire élevée** ( $M \approx 668$ g $\cdot$ mo $l^{-1}$).
Cellule à membrane intacte : exclusion. La membrane plasmique est une bicouche lipidique dont
le cœur est un milieu **hydrophobe** de très faible constante diélectrique. Le coefficient de partage
d'une espèce doublement chargée entre l'eau et ce cœur est extrêmement défavorable : traverser
coûterait une énergie de désolvatation considérable. L'IP ne diffuse donc pas passivement, et aucun
transporteur bactérien ne le prend en charge. Il reste **intégralement à l'extérieur** d'une cellule
vivante à membrane intacte. Or l'IP libre en solution est **très peu fluorescent**. Conclusion : une
cellule vivante **n'émet pas de signal rouge**.
Cellule à membrane lésée : entrée et exaltation. Si l'intégrité de la membrane est compromise —
pores, perte de la barrière de perméabilité, lyse — l'IP diffuse dans le cytoplasme selon son gradient.
Il y rencontre les acides nucléiques et **s'intercale** entre les paires de bases empilées de l'ADN
double brin (et des régions structurées de l'ARN), ce que permet précisément la **planéité** de son
noyau phénanthridinium, tandis que ses charges positives sont attirées par les phosphates anioniques
du squelette. Une fois intercalé, le fluorophore est **rigidifié et soustrait au solvant** : les voies de
désexcitation non radiative (rotations, collisions avec l'eau) sont bloquées, et le rendement quantique
de fluorescence est **exalté d'un facteur 20 à 30**. La cellule devient donc **intensément rouge**
( $\lambda_{exc} = 535$ nm, $\lambda_{em} = 617$ nm d'après le document 9).
Exploitation. L'IP est ainsi un **marqueur d'exclusion** : la fluorescence rouge est un rapporteur
direct, en temps réel et à l'échelle de la cellule unique, de la **perte d'intégrité de la membrane**
**plasmique**, c'est-à-dire d'une mort cellulaire ou d'une perméabilisation. Le test est

**Membrane intacte Membrane lésée**

Entrée de l'IP non (dication exclu) oui
Intercalation à l'ADN — oui
Fluorescence rouge (617 nm) **nulle intense**
Interprétation cellule vivante cellule morte ou perméabilisée

L'ajout de l'IP avant l'infection (document 10 : IP à 10 $\mu$ M dès le début, avant l'ajout des phages)
est un choix expérimental judicieux : il permet de dater précisément le moment où chaque cellule
perd son étanchéité, sans avoir à manipuler l'échantillon en cours d'expérience.

IP = dication permanent, imperméant; il n'entre que si la membrane est lésée, s'intercale
à l'ADN et devient alors fortement fluorescent (rouge, 617 nm).

$\square$

**Commentaire du correcteur.** Le mot-clé est **charge**, et plus précisément charge permanente :
c'est la double cationicité qui interdit le passage de la bicouche. Une copie qui explique l'exclusion par
la seule taille de la molécule est incomplète — de petites molécules chargées ne passent pas davantage.
Deuxième attendu, souvent oublié : l' **exaltation** de fluorescence lors de l'intercalation. Sans elle,
on ne comprendrait pas pourquoi le milieu extérieur, qui contient pourtant 10 $\mu$ M d'IP, n'est pas
rouge lui aussi; c'est le rapport signal/bruit du marquage qui est en jeu. Troisième piège : conclure
que l'IP « colore les cellules mortes » sans préciser que le critère réel est **l'intégrité membranaire**
— une cellule peut être métaboliquement morte tout en conservant une membrane étanche, et sera
alors IP-négative. Cette nuance devient indispensable en Q25.

**Question 24**

**Stratégie.** Décrire quantitativement les deux courbes du document 10a en relevant des points chiffrés, comparer, puis conclure sur le rôle de l'effecteur — sans encore mobiliser le document 10b, qui
fait l'objet de la question suivante.
**Rédaction.** Rappel des deux souches comparées. Elles ne diffèrent que par un gène : la souche «
Ssc-CBASS » possède l'opéron complet (cyclase Ssc-CdnE03 **et** effecteur CAP15), la souche « Ssc-
CdnE03 » ne possède que la cyclase. La comparaison est donc une expérience de **perte de fonction**
ciblée sur l'effecteur : tout écart entre les deux courbes est imputable à CAP15 et à lui seul.

$100$

**en** $80$
**nei**
**rét**
**ca** $60$ Ssc**-CdnE03 (cyclase seule)**
**be** $\times_{18}$ **à** $1_{2}$ **h**
**iv** Ssc**-CBASS (cyclase + CAP15)**
**ru** $40$
**se**
**d** $é_{cart} \approx_{48} p_{oints}$ **à 6 h**
**%** $20$

$00 2 4 6 8 10 12 14$

**Temps (heures)**

**Figure 13 — Reconstruction du document 10a : survie des deux souches OGM en présence de** $\Phi80\alpha$**-vi** $r^{GFP}$**.**
Description quantitative.
— **Souche Ssc-CdnE03 (cyclase seule)** : la survie reste voisine de 100 % jusqu'à 2 h ( $\approx 97 \%$),
puis chute régulièrement — $\approx 50 \%$ à 6 h, $\approx 5 \%$ à 12 h. La population est donc **presque**
**intégralement détruite** en douze heures, avec un « temps de demi-survie » d'environ 6 h. La
décroissance est approximativement linéaire entre 2 et 12 h, à raison de $\approx 9$ points de pourcentage
par heure.
— **Souche Ssc-CBASS (cyclase + CAP15)** : la survie reste **quasi constante** sur toute la
durée — 100 % à 2 h, $\approx 98 \%$ à 6 h, $\approx 92 \%$ à 12 h, soit une perte totale inférieure à 10 points
en douze heures. La population est **protégée**.
Comparaison et conclusion. L'écart entre les deux courbes s'ouvre à partir de 2 h, atteint $\approx 48$ points
à 6 h et $\approx 87$ points à 12 h : à 12 h, la souche complète survit **18 fois mieux** que la souche à cyclase
seule. La conclusion s'impose :
1. la **cyclase seule ne confère aucune protection** — la souche Ssc-CdnE03 se comporte comme
une souche sensible, détruite par le phage;
2. l' **opéron CBASS complet confère une immunité quasi totale** au niveau de la population;
3. par différence, l' **effecteur CAP15 est nécessaire** à l'immunité. La production de nucléotides
cycliques n'est donc pas une fin en soi : c'est un **signal**, et sans l'effecteur qui le lit et l'exécute,
le signal reste sans effet. La cyclase détecte, l'effecteur agit.

On notera enfin que la protection est **populationnelle** : le document 10a mesure un pourcentage de
survie de la population, et non le devenir d'une cellule infectée. Une protection de 92 % est compatible
avec la mort des quelques pour cent de cellules effectivement infectées — nuance essentielle pour la
question suivante.

Cyclase seule : survie $1$ C $00$ A $\rightarrow$ P15 $5$ e $\%$ steinnd1i2sphe.nOsapbélreoàn lcaomprpolteetct:isounr.vie $\geq 92 \%.$ L'effecteur

$\square$
**Commentaire du correcteur.** « Discuter » impose de chiffrer : relever au moins trois couples
(temps, survie) par courbe et calculer un écart. Une description purement qualitative (« une courbe
descend, l'autre pas ») ne vaut qu'une fraction des points. L'attendu logique est le raisonnement
par **différence expérimentale** : les deux souches ne diffèrent que par CAP15, donc l'écart lui est
imputable — c'est la structure même d'un contrôle génétique, et il faut l'expliciter. Piège d'anticipation : conclure dès ici que CAP15 tue les cellules infectées, alors que le document 10a seul ne le
montre pas; on doit attendre 10b. Piège de vocabulaire, plus subtil et très discriminant : la survie
de 92 % est un chiffre de population, il ne dit rien du sort d'une cellule individuelle infectée. Les
candidats qui ne font pas cette distinction se contredisent en Q25, où ils devront expliquer pourquoi
les cellules CBASS observées deviennent rouges alors que « 92 % survivent ».

**Question 25**

**Stratégie.** Décrire l'imagerie condition par condition et temps par temps, en traduisant chaque couleur par son sens biologique (vert = GFP = phage exprimé; rouge = IP = membrane perméabilisée),
puis discuter spécifiquement la cinétique de l'IP dans la souche CBASS.
**Rédaction.** Grille de lecture. Chaque image superpose le contraste de phase (cellules), le canal vert
(GFP portée par $\Phi80\alpha$-vi $r^{GFP}$, donc **marqueur d'infection productive**) et le canal rouge (IP,
donc **marqueur de perte d'intégrité membranaire**). Une cellule jaune/orange est une cellule
où les deux signaux coexistent.

**Souche 2 h 6 h 12 h**
Ssc-CBASS Amas de cellules **vertes** in- Cellules individualisées, Cellules **rouges**, vert quasi
(cyclase + tenses; pas de rouge **vert diminué**, **rouge** éteint; **cellules toujours**
CAP15) **apparaissant** (teintes **présentes et individuali-**orangées) sées
Ssc-CdnE03 Cellules **vertes**; pas de Cellules **vertes**, signal **Plus de cellules** : champ
(cyclase seule) rouge maintenu voire renforcé; vide, mention « lyse des
pas de rouge notable bactéries »

Analyse de la souche Ssc-CdnE03. L'infection est productive : la GFP, exprimée à partir du génome
viral, s'accumule et le signal vert persiste de 2 à 6 h. L'IP n'entre pas tant que la membrane reste
intacte. À 12 h, il n'y a plus de cellules du tout : elles ont été **lysées** par le cycle lytique, libérant
leur contenu — et avec lui la GFP et l'ADN, ce qui explique la disparition simultanée des deux
signaux. C'est le scénario d'une infection non contrariée : réplication, morphogenèse, lyse. Cohérent
avec les 5 % de survie du document 10a.
Analyse de la souche Ssc-CBASS, et discussion de l'IP. La cinétique est radicalement différente.
— **À 2 h** : le signal vert est intense et le signal IP est **nul**. Le phage a donc bien infecté ces cellules
et a exprimé son génome — le CBASS ne bloque pas l'entrée du phage ni l'expression précoce.
La membrane est encore parfaitement étanche : les cellules sont **vivantes et infectées**.
— **À 6 h** : l'IP commence à pénétrer, les cellules virent à l'orangé, tandis que le signal vert plafonne
puis décline. La membrane a donc **perdu son étanchéité** entre 2 et 6 h. Simultanément, la
production de nouvelles protéines virales s'interrompt : le cycle viral est **avorté**.
— **À 12 h** : l'IP a envahi toutes les cellules observées, qui sont franchement rouges, et la GFP a disparu. Mais les cellules sont toujours là, individualisées, morphologiquement reconnaissables :
**il n'y a pas eu de lyse**.

Discussion de l'évolution de l'IP. L'entrée progressive de l'IP dans les cellules Ssc-CBASS est le
résultat central de ce document. Elle démontre que, dans la souche protégée, **la membrane plas-**mique des cellules infectées est activement perméabilisée — et ce n'est pas la conséquence
de la lyse virale, puisque justement les cellules ne sont pas lysées et que la souche dépourvue de
CAP15, elle, ne devient jamais rouge avant de disparaître. La perméabilisation est donc l'œuvre de
la bactérie elle-même, via l'effecteur CAP15 dont l'énoncé précise qu'il « perturbe l'intégrité de la
membrane plasmique ».
La nuance à ne pas manquer. Il y a une tension apparente entre ce document et le document 10a : ici
toutes les cellules observées deviennent IP-positives, donc mortes; là, 92 % de la population survit.
La résolution est dans l'échantillonnage : le document 10b montre **les cellules infectées**, celles qui
ont capté un phage et exprimé la GFP; le document 10a mesure **l'ensemble de la population**, dont
l'immense majorité n'a jamais été infectée. **Le CBASS sacrifie la cellule infectée et préserve la**
**population** : les deux documents sont parfaitement cohérents dès qu'on distingue ces deux échelles.

Ssc-CBASS : GFP (2 h) puis entrée de l'IP (6 h) et mort sans lyse (12 h). Ssc-CdnE03 :
GFP croissante puis lyse. CAP15 perméabilise la membrane de la cellule infectée.

$\square$
**Commentaire du correcteur.** Il faut décrire les deux canaux et les deux souches aux trois temps :
c'est un tableau à six cases, et une copie qui n'en renseigne que deux ou trois ne peut pas conclure.
La faute d'interprétation la plus fréquente est de lire le rouge comme « le phage a tué la bactérie » :
c'est exactement l'inverse, c'est la bactérie qui se tue elle-même, et la preuve en est que la souche
sans CAP15 ne rougit pas. Le second détail décisif est l' **absence de lyse** à 12 h dans la souche
CBASS, à opposer à la mention « lyse des bactéries » de l'autre souche : une mort sans lyse signifie
aucun virion libéré, ce qui est tout l'intérêt du système. Le troisième point, le plus discriminant, est
la résolution de la contradiction apparente avec le document 10a par la distinction cellule infectée /
population : les copies qui ne la font pas écrivent des conclusions incohérentes. Enfin, la disparition
de la GFP à 12 h doit être commentée prudemment : elle peut résulter de l'arrêt de la synthèse, du
photoblanchiment ou de la fuite de la protéine par une membrane devenue poreuse — on ne peut
pas trancher avec ce seul document.

**Question 26**

**Stratégie.** Une hypothèse se formule, elle ne se décrit pas : il faut un énoncé mécanistique explicite,
appuyé sur chaque résultat obtenu, et si possible assorti d'une prédiction testable.
**Rédaction.** Hypothèse. Le système CBASS est un système d' **infection avortée** (abortive infection)
fonctionnant par **suicide altruiste** de la cellule infectée. Il se décompose en trois modules —
détection, signalisation, exécution — articulés comme suit.
1. Détection (senseur). Le bactériophage infecte la cellule et exprime son génome (GFP visible dès
2 h, Q25). Parmi les produits de cette expression figure un **ARN viral spécifique** de $\approx 700$–
900 nt (Q18), qui n'existe pas dans une bactérie non infectée (Q17). Cet ARN se fixe dans la
**poche basique K9/K13/R83** de la cyclase Ssc-CdnE03 (Q13, Q14) — la reconnaissance combine
l'attraction électrostatique du squelette phosphate et la complémentarité de forme avec la structure
repliée de l'ARN.
2. Signalisation (amplification). La fixation de l'ARN provoque un **changement de conformation**
**allostérique** qui active le site catalytique de la cyclase. Celle-ci, nucléotidyl transférase cyclique,
polymérise des nucléotides triphosphates en **oligonucléotides cycliques** (di- ou tri-nucléotides cycliques, de type cGAMP ou cAAG). Ce sont des seconds messagers : une seule molécule d'ARN
activatrice permet la production catalytique de nombreuses molécules de signal, d'où une **amplifi-**cation du signal d'alerte, indispensable pour que la réponse soit plus rapide que le cycle viral.
3. Exécution (effecteur). Les oligonucléotides cycliques se lient à un domaine récepteur de **CAP15**,
ce qui active l'effecteur — vraisemblablement par **oligomérisation** et insertion dans la membrane
plasmique, à la manière des effecteurs formeurs de pores. Il en résulte une **perte d'intégrité de la**

**membrane**, attestée par l'entrée de l'iodure de propidium dès 6 h (Q25). Cette perméabilisation
entraîne :
— la **dissipation de la force proton-motrice** et l'effondrement du potentiel de membrane, donc
l'arrêt de la synthèse d'ATP;
— la fuite des métabolites et des ions, donc l' **arrêt du métabolisme** et de toute biosynthèse;
— par conséquent, l' **arrêt de la réplication et de la morphogenèse virales** avant que des
virions matures n'aient été assemblés et libérés.
4. Conséquence populationnelle. La cellule infectée meurt, mais elle meurt **sans lyse** et **sans pro-**duire de descendance virale (Q25 : cellules rouges intactes à 12 h). Le phage se trouve piégé dans
un cul-de-sac : il ne peut pas se propager aux cellules voisines. À l'échelle de la population, la perte
de quelques cellules infectées préserve les $\approx 92 \%$ restants (Q24). C'est un mécanisme **altruiste**,
sélectionné au niveau du clone ou de la population et non de l'individu.

**phage**
**ARN viral**

**cyclase ncyucclliéqouteidses**

**CAP15 cellule infectée**

**pores membranaires** $\rightarrow$ **mort sans lyse**

Prédictions testables (ce qui rend l'hypothèse scientifique).
— Un mutant catalytique de la cyclase (site actif inactivé) doit se comporter comme la souche
dépourvue de CAP15 : pas d'IP, lyse à 12 h.
— L'ajout exogène du nucléotide cyclique purifié à une souche exprimant CAP15 seule, **sans phage**,
doit suffire à perméabiliser les cellules.
— Le titre en phages produit par la souche Ssc-CBASS doit être effondré par rapport à celui de la
souche Ssc-CdnE03 — mesurable en PFU par la technique des spots (Q3–Q4).
cycliques $\rightarrow$ CCBAAPS1S5 $\rightarrow$ =pienrfmecétaiobniliasvaotliriobtnééerma:teAimoRnbNrvairnvaailriear.el $\rightarrow\rightarrow$ cmyoclratsde $\rightarrow$ e lnauccelélloutliedeinsfectée sans

$\square$
**Commentaire du correcteur.** Le mot attendu, explicitement ou en substance, est **infection**
**avortée** (ou suicide cellulaire altruiste). Une copie qui décrit la cascade sans énoncer ce principe
décrit sans expliquer : le paradoxe apparent — un système immunitaire qui tue la cellule qu'il protège
— doit être formulé et résolu par l'argument populationnel. Deuxième attendu : chaque maillon de
l'hypothèse doit être **adossé à un résultat** du sujet (Q18 pour la détection, l'énoncé pour la nature
de CAP15, Q25 pour la perméabilisation, Q24 pour la survie populationnelle); une hypothèse non
étayée n'est qu'une opinion. Le troisième niveau, qui distingue une excellente copie, est la mention
du rôle amplificateur du second messager : pourquoi passer par un nucléotide cyclique plutôt que
d'activer directement l'effecteur? Parce qu'un signal catalytique amplifie et permet à la réponse
de devancer le cycle viral. Enfin, proposer des prédictions testables est toujours valorisé dans une
question ouverte de ce type.

**Question 27**

**Stratégie.** Un témoin se définit par trois éléments : sa composition exacte, ce qu'on en attend,
et l'hypothèse alternative qu'il élimine. On en propose un principal, détaillé, puis quelques autres
brièvement pour montrer la vue d'ensemble.
**Rédaction.** Témoin retenu — souche sauvage RN4220 (dépourvue de tout système CBASS) infectée
par $\Phi80\alpha$-vi $r^{GFP}$ dans les mêmes conditions.

Composition. Chambre de dispositif à faible volume identique; bactéries S. aureus RN4220 **sauvages**
piégées dans la chambre; milieu BHI + 5 mM CaC $l_{2}$ + 10 $\mu$ M d'iodure de propidium; incubation
1 h; ajout de $\Phi80\alpha$-vi $r^{GFP}$ à la même MOI; incubation 60 min; ajout de BHI stérile; incubation
1 h; acquisition aux mêmes temps (2, 6, 12 h) avec les mêmes réglages d'excitation, d'exposition et
de gain.
Résultat attendu. Infection productive, GFP intense dès 2 h, croissante à 6 h, puis lyse complète à
12 h, sans entrée notable d'IP avant la lyse — donc un comportement superposable à celui de la
souche Ssc-CdnE03.
Objectifs (ce que ce témoin démontre).
1. Il établit la **référence de sensibilité** : il prouve que, dans ce dispositif précis et à cette MOI, le
phage $\Phi80\alpha$-vi $r^{GFP}$ est bien infectieux et létal. Sans lui, une absence de mortalité chez la souche
CBASS pourrait tout aussi bien signifier que le phage était inactif.
2. Il vérifie que le comportement de la souche Ssc-CdnE03 n'est **pas dû à l'insertion chromoso-**mique elle-même (effet de position, charge métabolique) mais bien à l'absence de l'effecteur :
la souche à cyclase seule doit se comporter comme la sauvage.
3. Il fournit la **cinétique de référence** de l'infection non contrariée, à laquelle comparer le décrochage observé chez Ssc-CBASS.
Autres témoins nécessaires, plus brièvement.

**Témoin Objectif**

Chaque souche **sans phage**, avec Vérifier que l'IP n'entre pas spontanément (viabilité,
IP absence de toxicité de l'IP) et mesurer l'autofluorescence de fond dans le canal vert

Souche Ssc-CBASS + phage **sans** Vérifier que le signal vert observé provient bien de la
**GFP** ( $\Phi80\alpha$-vir) GFP virale et non d'une autofluorescence induite par
l'infection

Cellules tuées à l'éthanol ou à la **Témoin positif** du marquage : valider que l'IP entre
chaleur, + IP et fluoresce quand la membrane est détruite, donc que
l'absence de rouge est une information et non une panne

Souche exprimant la GFP de fa- Étalonner l'intensité du canal vert et le photoblanchiçon constitutive ment au cours des 12 h d'acquisition

Témoin principal : RN4220 sauvage $+\Phi80\alpha$-vi $r^{GFP}$ — référence de sensibilité et contrôle
de l'effet de l'insertion chromosomique.
$\square$
**Commentaire du correcteur.** La question est ouverte (« un témoin de votre choix ») : n'importe quel témoin pertinent est accepté, mais il doit être décrit intégralement — composition,
conditions, résultat attendu — et pas seulement nommé. Le critère de qualité est la formulation
de l' **hypothèse alternative éliminée** : un témoin qui ne permet d'écarter aucune interprétation
concurrente n'est pas un témoin. Deux oublis fréquents : le témoin positif d'entrée de l'IP (cellules
tuées), qui seul autorise à interpréter une absence de rouge comme une membrane intacte plutôt que
comme un marquage défaillant; et l'exigence d' **identité des conditions d'acquisition** (mêmes
réglages du microscope), sans laquelle aucune comparaison d'intensité de fluorescence n'a de sens.
Attention enfin à ne pas proposer comme « témoin » la souche Ssc-CdnE03 : elle n'est pas un témoin
mais l'une des deux conditions expérimentales comparées.

**Question 28**

**Stratégie.** Un logigramme est une suite d'étapes reliées par des flèches orientées : la forme est
imposée, le fond aussi puisque sept termes sont obligatoires. On les place tous, dans l'ordre causal,
et on ajoute les maillons intermédiaires qui rendent la chaîne compréhensible.

**Rédaction.** Les sept termes imposés sont : bactériophage, infection, cyclase Ssc-CdnE03, nucléotides
cycliques, CAP15, membrane plasmique, multiplication virale. Ils sont tous présents ci-dessous, en
gras.

**Bactériophage** $\Phi80\alpha$
adsorption sur S. aureus

**Infection** : injection du génome viral
et expression des gènes précoces

Production d'un **ARN viral** spécifique
( $\approx$ 700–900 nt)

Fixation de l'ARN sur la poche basique **Module de détection**
(K9, K13, R83) de la **cyclase Ssc-CdnE03** (senseur du non-soi)

$\rightarrow$ Ascytnivtahtèisoendaello **n** s **u** t **c** ér **lé** iq **o** u **t** e **id** d **e** e **s** la **cy** c **c** y **l** c **i** l **q** a **u** se **es**

**inhibition**
Liaison des nucléotides cycliques **Module d'exécution**
à l'effecteur **CAP15** $\rightarrow$ activation (effecteur)

Oligomérisation de CAP15 et perte d'intégrité
de la **membrane plasmique** bactérienne

Entrée de l'iodure de propidium; dissipation
de la force proton-motrice; arrêt du métabolisme

**Arrêt de la multiplication virale Issue**
et mort de la cellule infectée, sans lyse (infection avortée)

$\rightarrow$ **protection** A **d** u **e** cu **l** n **a** v **p** i **o** ri **p** on **ul** l **a** ib **ti** é **o** ré **n bactérienne**

Figure 14 — Logigramme de la cascade moléculaire du système CBASS.
**nucblaécottéidrieospchyacgleiq** $\rightarrow$ **ueisn** $\rightarrow$ **fecmCtiuAolntPip** $\rightarrow$ **1l5i** A **c** $\rightarrow$ R **at** N **mio** v **ne** i **m** r **v** a **b** l **i** $\rightarrow$ **rraalcneyecplalsaesmSisqcu-Ced** $\rightarrow$ **n** a **E** r **0** rê **3** t $\rightarrow$ de la

$\square$
**Commentaire du correcteur.** L'énoncé fournit la liste des sept termes obligatoires : il faut les
employer tous et, pour se prémunir d'un oubli, les souligner ou les mettre en évidence dans le schéma
— un terme manquant est un point perdu de façon mécanique. Deuxième exigence, de forme : un
logigramme se lit dans un sens, ses flèches sont orientées et chaque case contient une action ou un
état, jamais une phrase de commentaire. Un simple paragraphe de prose, même juste, ne répond pas à
la question. Piège d'ordre : placer la multiplication virale avant l'action de CAP15 inverse la logique
du système — c'est justement parce que CAP15 agit avant que la multiplication n'aboutisse que le
phage est bloqué. Enfin, l'ajout des maillons non imposés mais nécessaires (ARN viral activateur,
poche K9/K13/R83, dissipation de la force proton-motrice) montre que la cascade est comprise et
non recopiée; regrouper les étapes en modules détection / signalisation / exécution est un plus de
lisibilité.

**Question 29**

**Stratégie.** Question d'ouverture. Elle attend un parallèle argumenté, avec des points de convergence précis et, pour rester rigoureux, la mention des limites de l'analogie. On structure : analogies
fonctionnelles, homologies moléculaires réelles, différences.
**Rédaction.** 1. Une même logique fonctionnelle : la mort cellulaire programmée au service de l'ensemble. L'apoptose est une mort cellulaire programmée, génétiquement encodée, déclenchée par
la cellule elle-même lorsqu'elle détecte une anomalie irréparable — lésion de l'ADN, stress du réticulum, et notamment infection virale. Comme le CBASS, c'est un sacrifice individuel au bénéfice
**de l'ensemble** : une cellule infectée qui s'autodétruit avant la fin du cycle viral n'engendre pas de
descendance virale et protège l'organisme entier, exactement comme la bactérie Ssc-CBASS protège
sa population. Dans les deux cas, le principe est celui de l' **infection avortée**.
2.
$\frac{Une même architecture en trois modules.}{Module CBASS bactérien Immunité innée / apoptose hu-}$

**maine**

Détection du non- Cyclase Ssc-CdnE03 liant un **cGAS** liant l'ADN cytosolique;
soi **ARN viral** RIG-I et MDA5 liant l'ARN viral;
TLR
Second messager **Oligonucléotides cycliques** $2^{\prime}3^{\prime}$**-cGAMP** produit par cGAS, re-
(cGAMP-like) connu par **STING**

Exécution **CAP15**, perméabilise la mem- **BAX/BAK** perméabilisent la
brane plasmique membrane mitochondriale externe
(pmMaesmOesMb;rPa **g** n)e **a** $\rightarrow$ **s** p **d** la **e** cs **r** my **m** tio **i** q **n** cuh **e** er **s** o(mppyeeror $c$ fpotr $\rightarrow$ oesnet)calsa-

3. Une parenté évolutive, et non une simple ressemblance. Le parallèle est plus fort qu'une analogie : il s'agit d'une homologie. Les cyclases bactériennes du type Ssc-CdnE03 appartiennent à la
famille des **CD-NTases**, dont la cGAS humaine est un membre — même repliement, même chimie, même produit (un dinucléotide cyclique). Des domaines STING et des domaines TIR ont été
identifiés dans des opérons de défense bactériens, et des **gasdermines** bactériennes ont été décrites.
L'interprétation communément admise est que le système cGAS–STING des animaux **descend** de
systèmes de défense antiphagiques procaryotes, transmis puis complexifiés au cours de l'évolution.
C'est d'ailleurs ce que dit le titre de l'article source de l'étude : « Bacterial cGAS senses a viral
RNA to initiate immunity ».
4. Les limites du parallèle — ce qu'il ne faut pas confondre.
— L'apoptose stricto sensu est une mort **non inflammatoire** qui **préserve l'intégrité de la**
**membrane plasmique** jusqu'aux stades tardifs : la cellule apoptotique se fragmente en corps
apoptotiques phagocytés, et elle est **IP-négative** au début. Or ici, l'entrée précoce de l'iodure
de propidium signale justement une perte d'étanchéité de la membrane plasmique. Le phénotype
observé s'apparente donc davantage à la **pyroptose** (perforation par les gasdermines) ou à la
**nécroptose** qu'à l'apoptose canonique.
— L'apoptose repose sur une cascade de **caspases** (protéases à cystéine spécifiques de l'aspartate)
dont aucun équivalent n'apparaît dans le CBASS étudié.
— Une bactérie est unicellulaire : le « bénéficiaire » du sacrifice n'est pas un organisme mais un
**clone**, ce qui pose la question évolutive de la sélection de parentèle, absente du cas métazoaire.
— Enfin, l'apoptose intervient dans le **développement** (morphogenèse, sculpture des tissus, sélection des lymphocytes), fonction sans équivalent bactérien.
Même logique de suicide altruiste face à l'infection, et même architecture
senseur $\rightarrow$ nucléotidesetcly'hcléirqiutiee $\rightarrow$ r éevffoelcutteiuf rdepsersmysétaèbmileissaCntB:AlSeScobuapctleércieGnAs.S–STING humain

$\square$

**Commentaire du correcteur.** Question d'ouverture, donc généreusement notée si le parallèle est
construit et non asséné. Le niveau minimal attendu est le rapprochement fonctionnel : mort programmée de la cellule infectée au bénéfice de l'ensemble. Le niveau supérieur mobilise l'axe cGAS–
**STING** et le nucléotide cyclique comme second messager commun — connaissance de culture
scientifique, pas de cours, mais fortement valorisée. Le niveau d'excellence consiste à **nuancer** :
le marquage précoce à l'iodure de propidium est incompatible avec une apoptose canonique, qui
conserve longtemps une membrane étanche, et oriente vers la pyroptose. Cette nuance montre que le
candidat maîtrise réellement les critères de distinction entre morts cellulaires, au lieu d'employer «
apoptose » comme synonyme vague de « mort cellulaire ». Piège à éviter : affirmer que les bactéries
« font de l'apoptose » — elles réalisent une mort cellulaire programmée, qui n'est pas l'apoptose; le
vocabulaire doit rester exact.

Fin du corrigé — 29 questions traitées. Les figures 1 à 14 sont des reconstructions schématiques des documents 1 à
10 du sujet ; les valeurs numériques relevées sur les graphiques (documents 8c et 10a) sont des lectures approchées,
données avec la précision que permet la figure d'origine.
