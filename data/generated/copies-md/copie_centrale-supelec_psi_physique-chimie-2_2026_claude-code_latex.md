# Copie — Physique-Chimie 2

Centrale-Supélec, concours 2026 — filière PSI, 4 heures
Création d'un synthétiseur analogique rudimentaire

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul énoncé et du programme officiel
de la filière PSI : c'est une copie IA, pas un corrigé du jury. Les blocs « Commentaire du correcteur
» signalent les pièges intrinsèques de chaque question ; ils n'attribuent aucune statistique ni aucune
remarque à un jury.

**Thème et fil directeur.** Le sujet construit, morceau par morceau, un synthétiseur analogique. La
partie A est un problème d'électronique : le clavier délivre une tension affine en la note ( $1V$ par
octave), alors que la hauteur perçue est géométrique en fréquence — il faut donc un convertisseur
exponentiel (la jonction base-émetteur d'un transistor), puis le stabiliser en température, puis
fabriquer l'oscillateur lui-même (intégrateur + comparateur à hystérésis). La partie B traite la
thermique de l'ailette de refroidissement qui protège ce transistor : équation de l'ailette, rendement,
choix de géométrie. La partie C est une partie de chimie sur les couches de protection du circuit
imprimé : thermodynamique et cinétique de la nitruration du silicium, puis croissance d'une couche
de $SiO_{2}$ (modèle de Deal-Grove).
Le fil directeur est unique et revient à chaque partie : une exponentielle est un amplificateur
d'erreur. C'est elle qui donne la gamme tempérée (partie A, Q1), c'est elle qui rend la fréquence
hypersensible à la température (Q4, Q7), c'est elle qui gouverne la loi d'Arrhenius (partie C, Q38-
Q39).

**Note de lecture.** Les trois parties sont indépendantes et de longueurs comparables ( $20$, $12$ et $13$
questions). Une seule question porte un numéro souligné, la **Q8** : c'est la question à initiative,
elle demande une proposition de circuit, un choix argumenté dans une table de composants et une
conclusion. Les questions Q3, Q12, Q18, Q22, Q30, Q33, Q35, Q43 sont des « montrer que » : le
résultat est donné, c'est le chemin qui est noté, et il n'y a aucun intérêt à en escamoter une étape.
Enfin, les données numériques ne sont pas décoratives : la partie A ne se conclut qu'en comparant
des variations relatives au seuil $0,0035$ donné avant la Q4.

**Deux remarques sur l'énoncé,** signalées ici une fois pour toutes.
• La masse volumique du dioxyde de silicium est donnée comme $\rho_{SiO2} = 2,20 kg \cdot m^{-3}$ : c'est
une coquille d'unité (ce serait la masse volumique d'un gaz). La valeur physique est $\rho_{SiO2} =$
$2,20 g \cdot cm^{-3} = 2,20 \times 10^{3} kg \cdot m^{-3}$, et c'est elle qui est utilisée en Q42.
• Le texte de la partie C-II renvoie à la « figure 13 » pour les concentrations $C_{g}$, $C_{s}$, $C_{i}$ ; il s'agit
de la figure 12, seule figure de concentration de l'énoncé.

## Partie A — Création d'un synthétiseur analogique

**I.1 — Convertisseur « Linéaire/Exponentiel »**

**Question 1**

**Stratégie.** Deux lois se rencontrent ici : celle du clavier, affine ( $+1V$ par octave), et celle de la
gamme tempérée, géométrique (une octave $=$ un facteur $2$ sur la fréquence). L'OCT étant linéaire
( $f \propto V_{in,1}$), c'est le bloc intermédiaire qui doit porter toute la non-linéarité. On écrit donc $f$ en
fonction de $V_{in,0}$, puis on identifie.
**Rédaction.** Nécessité du bloc. Le clavier code la note par une tension affine en le numéro
d'octave : $V_{in,0} = -5V$ pour le $La_{0}$ et $+1V$ par octave supplémentaire, soit $V_{in,0} = -5+n$ (en volts)
pour le $La_{n}$. Or la hau $\surd$ t r musicale est géométrique en fréquence : une octave est un rapport $2$, un
$12\frac{eu}{2}$
demi-ton un rapport , donc
$f(La_{n}) = f(La_{0})2^{n}.$

Comme l'OCT délivre une fréquence proportionnelle à $V_{in,1}$, une chaîne purement linéaire donnerait
$f$ affine en $V_{in,0}$ : les octaves seraient équidistantes en fréquence et non en rapport, la gamme
serait fausse dès la deuxième octave. Il faut donc intercaler un bloc qui transforme une progression
arithmétique de tension en une progression géométrique de fréquence : c'est exactement une
exponentielle.
Relation. Posons $f = \kappa V_{in,1}$ avec $\kappa > 0$ (linéarité de l'OCT). Avec $n = V_{in,0} + 5$ :

$\kappa V_{in,1} = f(La_{0})2^{V_{in,0}+5} = f(La_{0})2^{5} e^{V_{in,0} ln2},$

soit bien $V_{in,1} = g(V_{in,0}) = V_{ref} exp(\alpha V_{in,0})$ avec

$V_{ref} = \frac{32f(La_{0})}{\kappa}$ et $\alpha = ln2 \simeq 0,693 V^{-1}$

( $V_{ref}$ est la tension qui serait appliquée pour $V_{in,0} = 0$, c'est-à-dire pour le $La_{5}$). La constante $\alpha$ est
bien homogène à l'inverse d'une tension, puisque $\alpha V_{in,0}$ est un argument d'exponentielle. $\square$

$La6$
$2$

$fe_{r} 1.5$
$V$
$/_{1,} L_{a5}$
$n_{i} 1$
$V$
$La4$
$0.5 L_{a3}$

$La0$
$0$
$-5 -4 -3 -2 -1 0 1$
$V_{in,0}$ (V)

Figure 1: Caractéristique attendue du convertisseur : à chaque volt supplémentaire, la tension de
commande de l'OCT — donc la fréquence — est multipliée par $2$.

**Commentaire du correcteur.** Le piège est de répondre « il faut une exponentielle parce
que l'oreille est logarithmique » sans jamais écrire $f(La_{n}) = f_{0} 2^{n}$ : la question demande une
relation, donc un calcul. Deuxième piège, l'unité : $\alpha$ n'est pas « $0,6\surd9$ » mais $0,693 V^{-1}$, l'argument
$12\frac{3}{2}$
d'une exponentielle étant $\surd$ s ns dimension. Enfin, l'énoncé donne pour le demi-ton : c'est une
$12 \frac{a}{2} 1_{2}$
information cohérente ( $( ) = 2$), pas une donnée à utiliser ici.

**Question 2**

**Stratégie.** La fréquence est proportionnelle à $V_{in,1}$, elle-même proportionnelle à $I_{C}$. Monter
d'une octave, c'est donc doubler $I_{C}$ : on écrit le rapport de deux relations d'Ebers-Moll à même
température.
**Rédaction.** Soient $V_{BE}$ et $V_{BE} +\Delta V_{BE}$ les tensions correspondant à deux notes distantes d'une
octave, à température $T$ fixée. Comme $f \propto V_{in,1} \propto I_{C}$ et que l'octave double la fréquence :

$2 = \frac{I_{C}(V_{BE} + \Delta V_{BE})}{I_{C}(V_{BE})} = \frac{I_{S}(T)exp (V_{BE} + \Delta V_{BE})/v(T)}{I (T)exp\bigl(V /v(T)\bigr)}_{S}\bigl( B_{E} \bigr) = exp\Bigl(\frac{\Delta V_{BE}}{v(T)}\Bigr),$

le courant de saturation $I_{S}(T)$ se simplifiant puisque la température est la même. D'où

$\Delta V_{BE} = v(T) ln2$

Application numérique à $T = 20 \circ C = 293,15 K$ :

$v(T) = \frac{k_{B}T}{q} = \frac{1,38 \times 10^{-23} \times 293,15}{1,60 \times 10^{-19}} = 2,53 \times 10^{-2} V = 25,3 mV,$

$\Delta V_{BE} = 25,3 \times 0,693 \simeq 1,75 \times 10^{-2} V = 17,5 mV$

$\square$

**Commentaire du correcteur.** $v(T) \simeq 25 mV$ à température ambiante est un ordre de grandeur
à connaître : il permet de contrôler le résultat. L'erreur classique est d'oublier que $\Delta V_{BE}$ ne dépend
pas de la note jouée — c'est toute la vertu de l'exponentielle, et c'est ce qui rend possible un clavier
à $1V$ par octave. Attention aussi à convertir en kelvins : avec $T = 20$ on trouverait $1,2 mV$, quinze
fois trop petit.

**Question 3**

**Stratégie.** Le courant de base étant nul, $R$ et $R^{\prime}$ forment un diviseur de tension non chargé. Il suffit
de reporter $V_{BE}$ dans la relation d'Ebers-Moll, d'identifier le coefficient de $V_{in,0}$ dans l'exponentielle,
et de vérifier qu'il vaut $ln2$ à la température de travail.
**Rédaction.** Diviseur de tension. Sur la figure 4, $R$ et $R^{\prime}$ sont en série entre le générateur $V_{in,0}$
et la masse, et la base ne prélève aucun courant ( $I_{B} = 0$). La branche $R$– $R^{\prime}$ est donc parcourue par
un courant unique, et le diviseur de tension s'applique : $V_{BE}$, tension aux bornes de $R^{\prime}$, vaut

$V_{BE} = \frac{R^{\prime}}{R + R^{\prime}} V_{in,0}.$

Report dans Ebers-Moll. L'émetteur étant à la masse,

$I_{C} = I_{S}(T)exp\Bigl(\frac{V_{BE}}{v(T)}\Bigr) = I_{S}(T)exp\Bigl(\frac{R^{\prime}}{(R + R^{\prime})v(T)} V_{in,0}\Bigr).$

Comme $V_{in,1} = \mu I_{C}$ avec $\mu$ constante (énoncé), on obtient exactement la forme demandée en Q1 :

$V_{in,1} = V_{ref} exp(\alpha V_{in,0}), V_{ref} = \mu I_{S}(T), \alpha = \frac{R^{\prime}}{(R + R^{\prime})v(T)}$

Vérification numérique à $20 \circ C$. Avec $R = 56,0 k\Omega$ et $R^{\prime} = 1,00 k\Omega$ :

$\frac{R^{\prime}}{R + R^{\prime}} = \frac{1,00}{57,0} = 1,754 \times 10^{-2}, \alpha = \frac{1,754 \times 10^{-2}}{2,528 \times 10^{-2}} = 0,6939 V^{-1}.$

Or $ln2 = 0,6931 V^{-1}$ : l'écart relatif est de $0,1 \%$. Le couple $(R,R^{\prime})$ réalise donc bien, à $20 \circ C$,
la fonction $g$ voulue — de façon équivalente, une octave correspond à $\Delta V_{in,0} = 1V$, soit $\Delta V_{BE} =$
$17,54 mV$, à comparer aux $17,52 mV$ exigés par la Q2. $\square$

**Commentaire du correcteur.** « Montrer que » impose ici deux gestes distincts, et les deux
sont notés : établir la forme exponentielle (le diviseur de tension), puis vérifier la valeur du coefficient
(l'application numérique). S'arrêter à la forme, c'est ne pas répondre à « en considérant une
température de travail de $20 \circ C$ ». Deux pièges de calcul : ne pas confondre $R^{\prime}/(R + R^{\prime})$ avec
$R^{\prime}/R$ (l'écart est de $1,8 \%$, du même ordre que ce qu'on cherche à vérifier), et ne pas oublier que $\alpha$
dépend de $T$ — ce sera précisément le sujet de la Q7.

**I.2 — Compensation de température**

**Question 4**

**Stratégie.** On gèle successivement l'une des deux dépendances. À $V_{BE}$ fixée par le diviseur (elle
ne dépend pas de $T$), le courant $I_{C} = I_{S}(T)exp(V_{BE}/v(T))$ est un produit de deux facteurs : leurs
variations relatives s'ajoutent, et on peut les analyser séparément. Il faut d'abord identifier la tension
associée au $La_{3}$.
**Rédaction.** Le $La_{3}$ est trois octaves au-dessus du $La_{0}$, donc $V_{in,0} = -5 + 3 = -2 V$, et

$V_{BE} = \frac{R^{\prime}}{R + R^{\prime}}V_{in,0} = 1,754 \times 10^{-2} \times (-2) = -3,51 \times 10^{-2} V = -35,1 mV.$

Cvéertitfieet $f$ en $\propto$ sio $I$ n e $=$ st $I$ im $(T$ p$)$ os $e$ é $x$ e $p\bigl($ p $V$ ar le$/$ s $v($ ré $T$ s$)$ is $\bigr)$ t.ances : elle ne dépend pas de la température. La fréquence
$C S BE$
(i) Effet de $I_{S}(T)$ seul. Par hypothèse $I_{S}$ double quand $T$ augmente de $10 \circ C$ ; en passant de $20$
à $30 \circ C$, $I_{S}$ est multiplié par $2$, donc

$\frac{\Delta f}{f}\vert_{I_{S}} = +100 \%$

Le $La_{3}$ à $440 Hz$ devient un son à $880 Hz$ : un $\bigl(La_{4}$. L'erreur $\bigr)$ vaut $286$ fois le seuil audible de $0,0035$.
(ii) Effet de $v(T)$ seul. À $I_{S}$ figé, $f \propto exp V_{BE}q/(k_{B}T)$ , donc

$\frac{f(30^{\circ}C)}{f(20^{\circ}C)} = exp\bigl[\frac{V_{BE}}{v(303,15)} - \frac{V_{BE}}{v(293,15)}\bigr].$

Avec $v(303,15 K) = 26,1 mV$ et $v(293,15 K) = 25,3 mV$ :

$\frac{V_{BE}}{v(303,15)} - \frac{V_{BE}}{v(293,15)} = (-35,1)\bigl(\frac{1}{26,15} - \frac{1}{25,28}\bigr) = +4,58 \times 10^{-2},$

$\frac{\Delta f}{f}\vert_{v} = e^{0,0458} - 1 = +4,7 \%$

$1\sqrt{2}_{2}$
soit $13$ fois le seuil audible — et près d'un demi-ton, puisqu'un demi-ton vaut $- 1 = 5,9 \%$. Le
$La_{3}$ monte à $461 Hz$.
Comparaison. Les deux effets vont dans le même sens (la fréquence monte) et l'effet de $I_{S}$ domine
très largement. Ils ne sont cependant pas de même nature : $I_{S}$ multiplie toutes les notes par le même
facteur $2$ — c'est une transposition globale d'une octave, qui laisse les intervalles justes ; tandis que
l'effet de $v(T)$ dépend de $V_{BE}$, donc de la note, et désaccorde les intervalles entre eux (c'est le «
désaccord progressif entre les notes du clavier » évoqué par l'énoncé). $\square$

**Commentaire du correcteur.** « Analyser séparément » est un ordre : deux calculs, deux
conclusions, et une comparaison au seuil $0,0035$ — sans quoi les nombres ne veulent rien dire. Le
piège de calcul est le signe : $V_{BE} < 0$ pour le $La_{3}$, si bien qu'augmenter $v(T)$ rapproche l'exposant
de zéro et augmente $I_{C}$. Une copie qui écrirait $-4,7 \%$ trahirait un signe perdu. Enfin, la distinction
entre transposition globale et désaccord relatif n'est pas exigée par la lettre de l'énoncé, mais c'est
elle qui donne son sens au seuil « entre deux notes successives ».

**Question 5**

**Stratégie.** Les deux transistors partagent leur émetteur (potentiel commun $V_{E}$) et le même $I_{S}(T)$.
On écrit Ebers-Moll pour chacun et on forme le rapport : $V_{E}$ et $I_{S}(T)$ disparaissent ensemble.
**Rédaction.** Notons $T_{1}$ le transistor de gauche (base au potentiel $V_{B}$, collecteur parcouru par
$I_{C1}$) et $T_{2}$ celui de droite (base à la masse, collecteur parcouru par $I_{C2}$). Les émetteurs sont reliés, au
potentiel commun $V_{E}$. Les tensions base-émetteur valent respectivement $V_{B} -V_{E}$ et $0-V_{E} = -V_{E}$,
d'où $I_{C1} = I_{S}(T)exp\Bigl(\frac{V_{B} - V_{E}}{v(T)}\Bigr), I_{C2} = I_{S}(T)exp\Bigl(\frac{-V_{E}}{v(T)}\Bigr).$

En divisant membre à membre — le même $I_{S}(T)$ figure aux deux numérateurs, puisque les deux
transistors sont à la même température et appariés :

$\frac{I_{C2}}{I_{C1}} = exp\Bigl(\frac{-V_{E} - (V_{B} - V_{E})}{v(T)}\Bigr) = exp\Bigl( - \frac{V_{B}}{v(T)}\Bigr),$

$I_{C2} = I_{C1} exp\Bigl( - \frac{V_{B}}{v(T)}\Bigr)$

$\square$

**Remarque.** Le signe « $-$ » n'est pas une erreur de recopie : sur la figure 5, c'est la base du
transistor de référence (celui qui reçoit le courant imposé $I_{C1}$) qui porte $V_{B}$, tandis que la sortie
$I_{C2}$ est prélevée sur le transistor à base commune. Le montage inverse donc le sens de variation par
rapport à la figure 4 : monter d'une octave demande ici $\Delta V_{B} = -v(T)ln2$. Cela ne change rien
ateunsdiiomnecnlsaivoinenre—meonut,(dsaeunls $\vert$ l $Va_{B}$ c $\vert$ hainînteervcoiemntp)l,èteet dsee lcaorfirgiguereen2,pdraantsiqlueebeloncinsovmermsaantteular dpeollaariQté12d.e la

**Commentaire du correcteur.** Tout est dans le rapport : chercher $V_{E}$ (qui n'est pas imposé,
le générateur de courant l'ajustant de lui-même) est une impasse. Il faut dire explicitement pourquoi
$I_{S}$ se simplifie — émetteurs reliés donc même température, transistors appariés, comme le précise
l'énoncé — sans quoi la question est vidée de son contenu, puisque c'est cette simplification que la
Q6 exploite.

**Question 6**

**Rédaction.** Dans le circuit de la figure 4, $I_{C} = I_{S}(T)exp(V_{BE}/v(T))$ dépend de la température
par deux canaux, dont le plus violent est le préfacteur $I_{S}(T)$ (facteur $2$ tous les $10 \circ C$, soit $+100 \%$
sur la fréquence, cf. Q4).
Dans le circuit de la figure 5, le résultat de la Q5 ne fait plus intervenir $I_{S}(T)$ :

la dérive due à $I_{S}(T)$ est intégralement compensée

Le montage différentiel joue le rôle d'un « rapport de deux mesures identiquement biaisées » : $I_{C1}$,
imposé par le générateur de courant, sert de référence, et seul le rapport $I_{C2}/I_{C1}$ commande l'OCT.
Il ne subsiste plus qu'une dépendance en $v(T) = k_{B}T/q$, c'est-à-dire une dérive proportionnelle à $T$

dans l'exposant — donc beaucoup plus douce, comme la Q7 va le chiffrer. Au passage, la stabilité
de la fréquence n'est plus liée qu'à celle du générateur de courant $I_{C1}$, plus facile à assurer que celle
d'une caractéristique de jonction. $\square$

**Commentaire du correcteur.** Répondre « c'est plus stable » ne vaut rien : il faut nommer
la dérive supprimée ( $I_{S}$), rappeler son ampleur ( $\times2$ pour $10 \circ C$) et dire ce qui reste ( $v(T)$). C'est
précisément cette dernière précision qui prépare la Q7.

**Question 7**

**Stratégie.** On dispose de $f \propto I_{C2} = I_{C1} exp(-V_{B}/v(T))$. Une dérive de fréquence relative se lit le
plus simplement en différentiant $lnf$ par rapport à $T$, puis en imposant $\vert\Delta f/f\vert \leqslant 0,0035$.
**Rédaction.** Avec $V_{B} = \frac{R^{\prime}}{R + R^{\prime}}V_{in,0}$ indépendant de $T$ et $v(T) = k_{B}T/q$ :

$lnf = cste - \frac{V_{B}}{v(T)} = cste - \frac{qV_{B}}{k_{B}T} =\Rightarrow \frac{d(lnf)}{dT} = \frac{qV_{B}}{k_{B}T^{2}} = \frac{1}{T} \cdot \frac{V_{B}}{v(T)}.$

Pour une variation $\Delta T$ petite devant $T$ :

$\vert\frac{\Delta f}{f}\vert = \frac{\vert V_{B}\vert}{v(T)} \cdot \frac{\vert\Delta T\vert}{T} = \alpha\vert V_{in,0}\vert \cdot \frac{\vert\Delta T\vert}{T},$

où l'on a reconnu $\alpha = \frac{R^{\prime}}{(R + R^{\prime})v(T)} = ln2$ (Q3). La condition $\vert\Delta f/f\vert \leqslant 0,0035$ donne donc

$\vert\Delta T\vert \leqslant \frac{0,0035 T_{0}}{ln2 \vert V_{in,0}\vert} = \frac{1,48}{\vert V_{in,0}\vert} K (T_{0} = 293,15 K)$

La contrainte est d'autant plus dure que la note est éloignée du $La_{5}$ ( $V_{in,0} = 0$) :

$\vert\Delta T\vert \leqslant 0,74 K$ pour le $La_{3} (V_{in,0} = -2 V), \vert\Delta T\vert \leqslant 0,30 K$ en bout de clavier $(\vert V_{in,0}\vert = 5 V)$

Commentaire. Le progrès par rapport à la figure 4 est spectaculaire — la même dérive de $10 K$ y
produisait $+109 \%$ (facteur $2\times1,047$) contre $+4,7 \%$ ici — mais reste insuffisant : moins d'un degré
de tolérance. Or un boîtier de synthétiseur s'échauffe de plusieurs dizaines de degrés entre la mise
sous tension et le régime établi, sans compter les variations de la température ambiante d'une salle
de concert. Il faut donc, soit stabiliser la température du transistor (les ailettes de la partie B), soit
compenser l'effet restant dans le circuit lui-même (la Q8). $\square$

mpièogn **C** etsr **o** e **m**:qdu **m** ieff **e** lé **n** ar **t** et **a** not **i** l **r** éie **e** rran **d** $e$ c $x$ **u** e $p($ d **c**$-$ é **o** p $V$ **r** e **r** n **e**$/$ d **c** $v$ **t** d $($ **e** $T$ e **u**$)$ l **r**$)$ a**.** ennoLtoeau, bfcoeliraqmnueti iq $\vert$ n $\Delta$ utee $f$ r$/$ lda $f$ it $\vert$ dué $=$ rniev $\alpha$ ére $\vert$ é $V$ p $d^{i}o^{n}e^{,}n^{0}$ s $1\vert$ e $\vert/\Delta T$ u $T$ nvi $\vert$ qa$/$ uu $T$ et ne$-$ sot $1$ n$/$ lc $T$ e $o_{2}$ mp(omdin'eotnùtcélleeé. $T$: $D_{2}$ eeuallxue

$B$
$d_{\circ}C$ én,ommaiinsalteeu $T$ r)d,uetdréaniosomninnearteeunrddeogirtéêstCreelesniuksedlvainnss. $\vert\Delta T\vert/T$ — un écart $\Delta T$ est le même en $K$ et en

**Question 8**

**Stratégie.** La Q7 montre que l'exposant $-V_{B}/v(T)$ dérive parce que $v(T) \propto T$ alors que $V_{B}$ est
constante. Il suffit donc de rendre $V_{B}$ elle aussi proportionnelle à $T$ : le rapport sera constant et la
fréquence indépendante de la température. Comme $R^{\prime} \ll R$ donne $V_{B} \simeq V_{in,0}R^{\prime}/R$, c'est $R^{\prime}$ qu'il
faut remplacer par une thermistance CTP. On identifie ensuite le coefficient $K$ idéal, on choisit dans
la table, puis on refait le calcul de tolérance de la Q7.
**Rédaction.** Le critère. La fréquence est fixée par l'argument

$u(T) = \frac{V_{B}(T)}{v(T)} = \frac{q}{k_{B}} \cdot \frac{V_{B}(T)}{T}.$

Elle est indépendante de $T$ si et seulement s $i_{\prime}V_{B}(T) \propto T$. $\prime \prime \bigl($
$\bigr)$ La modification proposée. On r $e_{\prime}$ mplace $R$ par une thermistance CTP $R (T) = R_{T0} 1 + K(T -$
$T_{0})$ , en gardant $R$ métallique et $R \ll R$ (le reste du circuit de la figure 5 est inchangé). Alors

$V_{B}(T) = \frac{R^{\prime}(T)}{R + R^{\prime}(T)}V_{in,0} R_{\prime}\simeq_{\ll R} \frac{R_{T0}}{R}^{\prime}\bigl(1 + K(T - T_{0})\bigr)V_{in,0}.$

Or $T = T_{0}\bigl(1 + (T - T_{0})/T_{0}\bigr)$ : la proportionnalité $V_{B} \propto T$ est réalisée si et seulement si

$K = \frac{1}{T_{0}} = \frac{1}{293,15} = 3,41 \times 10^{-3} K^{-1} = 3411 \times 10^{-6} K^{-1}$

Choix dans la datasheet. Les CTP disponibles voisines sont $3300$ et $3600 \times 10^{-6} K^{-1}$ ; l'écart à la
valeur idéale vaut respectivement $111$ et $189 \times 10^{-6} K^{-1}$. On retient donc

$K = 3300 \times 10^{-6} K^{-1} (\pm10 \%), R_{20}^{\prime}\circ_{C} = 500 \Omega (\pm1 \%)$

Comme la thermistance vaut $500 \Omega$ et non $1,00 k\Omega$, il faut diviser $R$ par deux pour conserver $\alpha = ln2$
(Q3) : $R^{\prime}/(R + R^{\prime}) = 1/57$ impose $R = 56R^{\prime} = 28,0 k\Omega$.

Tolérance de température résiduelle. En posant $\theta = T - T_{0}$ et en développant au premier ordre
en $\theta/T_{0}$ : $\Bigl( \Bigr)$
$\frac{u(T)}{u(T_{0})} = \frac{1 + K\theta}{1 + \theta/T_{0}} \simeq 1 + K - \frac{1}{T_{0}} \theta,$

donc, puisque $lnf = cste - u(T)$ et $\vert u(T_{0})\vert = \alpha\vert V_{in,0}\vert = ln2\vert V_{in,0}\vert$ :

$\vert\frac{\Delta f}{f}\vert = ln2 \vert V_{in,0}\vert \vert K - \frac{1}{T0}\vert \vert\theta\vert \leqslant 0,0035 =\Rightarrow \vert\theta\vert \leqslant \frac{0,0035}{ln2\vert V_{in,0}\vert\vert K - 1/T_{0}\vert}.$

Avec $\vert K - 1/T_{0}\vert = 111 \times 10^{-6} K^{-1}$ :

$\vert\Delta T\vert \leqslant 23 K$ pour le $La_{3}, \vert\Delta T\vert \leqslant 9 K$ en bout de clavier

$($ L $1$ a$/T$ for$)$ m$/\vert K$ ule$-$ d $1$ e$/T$ la $\vert$ Q $=$ 7 $3$ e $4$ s $1$ t $1/$ re $1$ t $1$ r $1$ ou $\simeq$ vé $3$ e $1$.en remplaçant $1/T_{0}$ par $\vert K - 1/T_{0}\vert$ : le gain est le rapport
$0 0$
Conclusion. La compensation par thermistance CTP fait passer la tolérance de $0,74 K$ à $23 K$
sur le $La_{3}$, soit un facteur $31$ : le synthétiseur reste accordé sur toute la plage d'échauffement
d'un appareil domestique. Une réserve toutefois : la précision annoncée sur $K$ est de $\pm10 \%$,
soit $\pm330 \times 10^{-6} K^{-1}$, trois fois l'écart résiduel qu'on cherche à maîtriser. Dans le pire cas ( $K =$
$2970\times10^{-6} K^{-1}$), la tolérance retombe à $5,7 K$ sur le $La_{3}$. La compensation électronique ne dispense
donc pas de sélectionner la thermistance à la mesure, ni de la coupler au refroidissement étudié en
partie B. $\square$

**Commentaire du correcteur.** C'est la seule question à numéro souligné : elle attend une
démarche complète — critère physique ( $V_{B} \propto T$), choix du composant modifié (et non « on met une
CTP quelque part »), valeur idéale de $K$, sélection dans la table avec justification chiffrée, tolérance
recalculée, conclusion. Trois pièges. D'abord remplacer $R$ au lieu de $R^{\prime}$ : il faudrait alors $R \propto 1/T$,
or une CTP a un coefficient positif. Ensuite oublier que $R_{20}^{\prime}\circ_{C} = 500 \Omega$ change $\alpha$ : la gamme serait
juste en température mais fausse d'un demi-ton par octave. Enfin conclure « c'est parfait » sans
regarder la colonne « Précision CTP » de la datasheet, alors que c'est elle qui limite le résultat.

**I.3 — Transposition d'octave**

**Question 9**

**Rédaction.** ALI 1 : sa sortie est reliée directement à son entrée inverseuse ($-$). ALI 2 : sa sortie
est reliée à son entrée inverseuse par la résistance $R_{C}$. Dans les deux cas la boucle de rétroaction

ramène le signal sur l'entrée $-$ : c'est une contre-réaction (rétroaction négative), et il n'existe aucune
boucle vers l'entrée $+$. Les deux ALI fonctionnent donc en

régime linéaire

Modèle de l'ALI idéal en régime linéaire, avec les hypothèses de l'énoncé :
• impédance d'entrée infinie : les courants d'entrée sont nuls, $i_{+} = i_{-} = 0$ ;
• impédance de sortie nulle : la tension de sortie ne dépend pas du courant débité ;
• gain différentiel infini et sortie non sat $u_{\frac{s sat}{\epsilon = V_{+} - V_{-} = 0}}$ rée ( $\vert V \vert < V$ ), donc $\epsilon = V_{+} - V_{-} = V_{s}/A \rightarrow 0$ :

$\square$

**Commentaire du correcteur.** Le critère est topologique : on regarde sur quelle entrée revient
la sortie, pas la valeur des résistances. Écrire $\epsilon = 0$ sans signaler que c'est une conséquence du gain
infini et de la non-saturation est une approximation non justifiée — d'autant que la Q13 exhibera
précisément le cas contraire.

**Question 10**

**Stratégie.** Le commutateur ne prélève aucun courant (il alimente l'entrée $+$ d'un ALI idéal, Q9)
: le pont de six résistances entre $-10 V$ et $+10 V$ est donc parcouru par un courant unique $I$. Les
cinq prises sont les nœuds internes ; on écrit que deux prises voisines diffèrent de $1 V$, puis on ferme
le bilan sur la maille complète.
**Rédaction.** Le pont est constitué, de gauche à droite, de $R_{A}$, quatre $R_{B}$, puis $R_{A}$, entre $-10 V$
et $+10 V$ ; les cinq nœuds internes $N_{1},...,N_{5}$ sont les positions du commutateur. Ce dernier étant
relié à une entrée d'ALI idéal, il n'y absorbe aucun courant : le pont est un simple diviseur non
chargé, parcouru par
$I = \frac{10 - (-10)}{2R_{A} + 4R_{B}} = \frac{20}{2R_{A} + 4R_{B}}.$

Pas entre deux positions. $V (N_{k+1}) - V (N_{k}) = R_{B}I$ doit valoir $1 V$ :
$R_{B}I = 1 V =\Rightarrow I = \frac{1,00}{10,0 \times 10^{3}} = 1,00 \times 10^{-4} A = 0,100 mA.$

Fermeture du bilan. En reportant dans l'expression de $I$ :
$2R_{A} + 4R_{B} = \frac{20}{I} = 2,00 \times 10^{5} \Omega =\Rightarrow R_{A} = \frac{2,00 \times 10^{5} - 4 \times 10,0 \times 10^{3}}{2},$

$\frac{R_{A} = 80,0 k\Omega}{10 + 8,00 = -2,0}$

Vérification. $V (N_{1}) = -10 + R_{A}I = - 0 V$, puis $-1$, $0$, $+1$, $V (N_{5}) = +2,00 V$,
et enfin $V (N_{5}) + R_{A}I = +10 V$ : le pont est bien symétrique et les cinq valeurs demandées sont
obtenues. $\square$

$R_{A} R_{B} R_{B} R_{B} R_{B} R_{A}$
$I = 0,100$ **mA**

$-10$ **V** $+10$ **V**
$-2$ **V** $-1$ **V** $0$ **V** $1$ **V** $2$ **V**

$V_{SW}$
**commutateur « Tune »**

Figure 2: Pont diviseur du transposeur d'octave : le courant $I = 0,100$ mA est le même dans les
six résistances (le commutateur ne débite pas), chaque $R_{B}$ produit une chute de $1$ V et les deux $R_{A}$
centrent l'échelle sur $0$ V.

**Commentaire du correcteur.** Le raisonnement tient en une phrase — « le pont n'est pas
chargé » — mais elle doit être écrite : c'est elle qui autorise à traiter les six résistances en série.
L'erreur classique consiste à ne compter que cinq résistances, ou à oublier que les deux $R_{A}$ jouent le
même rôle aux deux extrémités : on trouve alors une échelle décentrée. Le contrôle final (retrouver
$\pm10 V$ aux extrémités) coûte deux lignes et sécurise la question.

**Question 11**

**Rédaction.** L'ALI 1 est monté en suiveur : sortie reliée à l'entrée $-$, entrée $+$ portée au potentiel
$V_{SW}$. Le régime étant linéaire (Q9), $V_{-} = V_{+}$ donne $V_{s1} = V_{SW}$ : le gain vaut $1$, la tension est
recopiée.
Son rôle n'est donc pas d'amplifier mais d'adapter les impédances :

suiveur : impédance d'entrée infinie, impédance de sortie nulle

Sans lui, la résistance $R_{B}$ du sommateur serait branchée directement sur le pont diviseur et y
prélèverait un courant : le pont serait chargé, le courant ne serait plus uniforme et les tensions des
prises ne vaudraient plus $-2,-1,0,+1,+2 V$ — tout le dimensionnement de la Q10 s'effondrerait.
Le suiveur découple l'étage de référence de l'étage sommateur : il fournit le courant demandé par la
suite du montage sans rien prélever en amont. $\square$

**Commentaire du correcteur.** Dire « c'est un suiveur » ne répond pas à « quel est son rôle ».
Il faut expliciter ce qui se passerait sans lui, et c'est cohérent avec la Q10 où l'on a supposé le pont
non chargé : les deux questions se répondent l'une l'autre.

**Question 12**

**Stratégie.** Le montage de l'ALI 2 est non inverseur : les deux sources attaquent l'entrée $+$ à travers
deux résistances égales $R_{B}$, tandis que l'entrée $-$ porte le pont $R_{C}$/ $R_{C}$. On calcule $V_{+}$ (moyenne
des deux entrées, car aucun courant ne part vers l'ALI), puis on applique $V_{-} = V_{+}$ et le diviseur de
tension de la boucle.
**Rédaction.** Entrée non inverseuse. Le nœud $+$ reçoit deux branches : l'une issue de la sortie
du suiveur (potentiel $V_{SW}$, Q11) par $R_{B}$, l'autre issue de $V_{in,0}$ par $R_{B}$. Aucun courant n'entre dans
l'ALI ( $i_{+} = 0$), donc la loi des nœuds donne

$\frac{V_{SW} - V_{+}}{R_{B}} + \frac{V_{in,0} - V_{+}}{R_{B}} = 0 =\Rightarrow V_{+} = \frac{V_{SW} + V_{in,0}}{2}.$

Entrée inverseuse. Le nœud $-$ reçoit $R_{C}$ vers la masse et $R_{C}$ vers la sortie $V_{in,0}^{\prime}$, avec $i_{-} = 0$ :

$\prime$
$\frac{0 - V_{-}}{R_{C}} + \frac{V_{in,0} - V_{-}}{R_{C}} = 0 =\Rightarrow V_{in,0}^{\prime} = 2V_{-}.$

Régime linéaire (Q9) : $V_{-} = V_{+}$, d'où

$V_{in,0}^{\prime} = 2 \times \frac{V_{SW} + V_{in,0}}{2}, V_{in,0}^{\prime} = V_{in,0} + V_{SW}$

La sortie est bien la somme des deux entrées, avec un coefficient $1$ sur chacune : le montage est un
sommateur (non inverseur). Noter que le gain $2$ de l'étage non inverseur compense exactement le
facteur $1/2$ du moyenneur d'entrée — c'est le rôle des deux $R_{C}$ égales.
Transposition effective. D'après la Q10, $V_{SW} \in \{-2,-1,0,+1,+2\} V$, donc $V_{in,0}^{\prime} = V_{in,0}+p$ avec
$p \in \{-2,-1,0,1,2\}$ entier. Or $1 V$ vaut exactement une octave sur la commande de l'OCT (Q1) :
la fréquence émise est multipliée par $2^{p}$,

$f -\rightarrow 2^{p}f, p \in \{-2,-1,0,1,2\}$

Le bouton « Tune » transpose donc la note jouée de $-2$ à $+2$ octaves, sans en modifier l'intervalle
avec les autres touches : un clavier de trois octaves et demie couvre ainsi sept octaves et demie. $\square$

**Commentaire du correcteur.** Deux demandes, deux réponses : « montrer que c'est un
sommateur » (le calcul) et « montrer que le circuit modifie l'octave » (l'interprétation musicale via
la loi $1 V$/octave de la Q1). S'arrêter à la première laisse la moitié de la question. Piège de calcul
: croire que le nœud $+$ est à $V_{SW}$ ou à $V_{in,0}$ ; c'est bien leur moyenne, parce que rien ne s'écoule
vers l'ALI et que le courant traverse les deux $R_{B}$ en série d'une source à l'autre. Piège d'analyse :
ce montage est non inverseur, donc son gain n'est pas $-R_{C}/R_{C}$.

**II — Oscillateur commandé en tension**

**Question 13**

**Rédaction.** La sortie de l'ALI 4 est reliée à son entrée non inverseuse $(+)$ par la résistance $R_{6}$
(l'entrée $+$ étant par ailleurs reliée à la masse par $R_{7}$), tandis que son entrée $-$ ne reçoit que $V_{out,1}$,
sortie de l'ALI 3 : il n'existe aucune boucle de la sortie vers l'entrée $-$. La rétroaction est donc
positive : le montage est instable en régime linéaire et l'ALI fonctionne en

régime saturé (non linéaire)

Conséquences immédiates :
• la sortie ne prend que deux valeurs, $V_{out,2} = \pm V_{sat} = \pm15 V$ ;
• $\epsilon = V_{+} - V_{-} /= 0$ : il n'y a plus de « masse virtuelle », et c'est le signe de $\epsilon$ qui fixe celui de la
sortie ;
• le basculement d'un état à l'autre dépend de l'état précédent (le diviseur $R_{6}/R_{7}$ ramène
$\pm V_{sat}R_{7}/(R_{6} + R_{7})$ sur l'entrée $+$) : le montage est un comparateur à hystérésis, donc une
mémoire — c'est lui qui rendra l'oscillation possible.
$\square$

**Commentaire du correcteur.** La justification demandée est topologique et doit être écrite :
« $R_{6}$ ramène la sortie sur $+$, aucune branche ne revient sur $-$ ». Écrire $\epsilon = 0$ ici est la faute majeure
de la partie : elle donnerait $V_{out,1} = V_{out,2}R_{7}/(R_{6} + R_{7})$, c'est-à-dire un circuit qui n'oscille pas. Il
faut aussi penser à répondre à la deuxième demande — « quelle(s) conséquence(s) » — en citant la
saturation et la perte de la relation $V_{+} = V_{-}$.

**Question 14**

**Stratégie.** L'ALI 3, lui, est contre-réactionné par $C_{1}$ : régime linéaire, donc $V_{A1} = V_{A2}$. On calcule
$V_{A2}$ par diviseur de tension, puis on écrit la loi des nœuds en $A_{1}$ en tenant compte de ce que, le
transistor étant bloqué, $I_{C} = 0$ et donc $R_{4}$ ne conduit pas.
**Rédaction.** Régime de l'ALI 3. Le condensateur $C_{1}$ relie la sortie $V_{out,1}$ à l'entrée $-$ ( $= A_{1}$) :
contre-réaction, régime linéaire, $\epsilon = 0$ et $i_{+} = i_{-} = 0$.
Potentiel de $A_{2}$. Le nœud $A_{2}$ ne porte que $R_{2}$ (vers $V_{in,1}$), $R_{3}$ (vers la masse) et l'entrée $+$ qui
n'absorbe rien : diviseur de tension non chargé,

$V_{A2} = \frac{R_{3}}{R_{2} + R_{3}} V_{in,1} =\Rightarrow V_{A1} = V_{A2} = \frac{R_{3}}{R_{2} + R_{3}}V_{in,1}$ (constant)$.$

Loi des nœuds en $A_{1}$. Le transistor est bloqué, donc $I_{C} = 0$ : aucun courant ne traverse $R_{4}$. Il reste
le courant venant de $V_{in,1}$ par $R_{1}$ et celui qui part dans $C_{1}$ (l'entrée $-$ n'absorbant rien) :

$\frac{V_{in,1} - V_{A1}}{R_{1}} = C_{1}\frac{d(V_{A1} - V_{out,1})}{dt} = -C_{1}\frac{dV_{out,1}}{dt},$

puisque $V_{A1}$ est constant. Or $V_{in,1} - V_{A1} = \frac{R_{2}}{R_{2} + R_{3}}V_{in,1}$, d'où

$\frac{dV_{out,1}}{dt} = -\frac{1}{R_{1}C_{1}} \cdot \frac{R_{2}}{R_{2} + R_{3}} V_{in,1} \equiv -s, s = \frac{R_{2} V_{in,1}}{R_{1}C_{1}(R_{2} + R_{3})} > 0.$

En intégrant :
$V_{out,1}(t) = V_{0} - \frac{R_{2}}{R_{1}C_{1}(R_{2} + R_{3})} V_{in,1} t$

où $V_{0} = V_{out,1}(0)$ est la constante d'intégration, déterminée en Q16. La pente est constante et
négative ( $V_{in,1} > 0$) : la sortie décroît linéairement, l'ALI 3 fonctionne en intégrateur d'une tension
constante. $\square$

**Commentaire du correcteur.** Trois hypothèses à énoncer, faute de quoi le calcul est un
enchaînement de formules : contre-réaction $\Rightarrow \epsilon = 0$ ; $i_{-} = 0 \Rightarrow$ le diviseur $R_{2}/R_{3}$ n'est pas chargé
; transistor bloqué $\Rightarrow R_{4}$ hors circuit. C'est cette dernière qui distingue la Q14 de la Q17 : oublier
$I_{C} = 0$, c'est traiter les deux phases de la même façon et ne plus rien pouvoir dire de la symétrie.
Piège de signe : la tension aux bornes de $C_{1}$ est $V_{A1} -V_{out,1}$, et c'est $V_{A1}$ qui est constant, pas $V_{out,1}$.

**Question 15**

**Stratégie.** En régime saturé, $V_{out,2} = \pm V_{sat}$ et le diviseur $R_{6}$– $R_{7}$ ramène une fraction de cette valeur
sur l'entrée $+$. Le basculement a lieu quand $\epsilon$ change de signe, c'est-à-dire quand $V_{out,1}$ atteint $V_{+}$.
**Rédaction.** L'entrée $+$ est reliée à la sortie par $R_{6}$ et à la masse par $R_{7}$, sans y absorber de
courant : diviseur de tension,
$V_{+} = \frac{R_{7}}{R_{6} + R_{7}} V_{out,2}, V_{-} = V_{out,1}, \epsilon = V_{+} - V_{-}.$

État haut. Si $V_{out,2} = +V_{sat}$, alors $\epsilon = \frac{R7}{R6+R7}V_{sat} - V_{out,1}$ : l'état se maintient tant que $\epsilon > 0$, et
bascule dès que $V_{out,1}$ dépasse
$V_{haut} = \frac{R_{7}}{R_{6} + R_{7}} V_{sat}$

État bas. Si $V_{out,2} = -V_{sat}$, l'état se maintient tant que $V_{out,1} > -\frac{R7}{R6+R7}V_{sat}$, et bascule dès que
$V_{out,1}$ descend sous
$V_{bas} = -\frac{R_{7}}{R_{6} + R_{7}} V_{sat} = -V_{haut}$

La caractéristique $V_{out,2}(V_{out,1})$ est donc un cycle d'hystérésis inverseur, de largeur $V_{haut} - V_{bas} =$
$2R_{7}V_{sat}/(R_{6} + R_{7})$, parcouru dans le sens horaire (on progresse vers la droite sur la branche haute,
on chute en $V_{haut}$, on revient vers la gauche sur la branche basse, on remonte en $V_{bas}$). $\square$

$V_{out,2}$
$+V_{sat}$

$\frac{V_{bas}}{V_{haut}} Vout,1$

$-V_{sat}$

Figure 3: Comparateur à hystérésis inverseur de l'ALI 4 : cycle parcouru dans le sens horaire, seuils
$V_{haut} = -V_{bas} = R_{7}V_{sat}/(R_{6} + R_{7})$.

**Commentaire du correcteur.** Le tracé fait partie de la réponse et doit porter les quatre
valeurs remarquables ( $\pm V_{sat}$ en ordonnée, $V_{haut}$ et $V_{bas}$ en abscisse) ainsi que le sens de parcours
— sans lui, le dessin ne distingue pas un comparateur inverseur d'un non inverseur. L'erreur de
raisonnement classique est d'écrire les seuils sans dire de quel état on part : les deux seuils n'existent
pas simultanément, chacun n'est actif que dans un état.

**Question 16**

**Stratégie.** On part de l'état imposé par l'énoncé (transistor bloqué, donc $V_{BE} < 0$, donc $V_{out,2} =$
$-V_{sat}$), avec $V_{out,1}$ qui décroît à la pente constante de la Q14. Le basculement a lieu quand elle
atteint $V_{bas}$.
**Rédaction.** État initial. Le transistor est bloqué, donc $V_{BE} < 0$ ; comme $V_{BE}$ et $V_{out,2}$ sont
toujours de même signe (énoncé), $V_{out,2} = -V_{sat}$, et le seuil actif est $V_{bas}$ (Q15). La condition initiale
de la Q14 est $V_{0} = V_{out,1}(0) = -V_{bas} = V_{haut} > 0$, ce qui est cohérent : la rampe part du haut du
cycle et descend.
Instant de basculement. D'après la Q14, $V_{out,1}(t) = V_{haut} - st$ avec $s = \frac{R_{2}V_{in,1}}{R_{1}C_{1}(R_{2} + R_{3})}$. Le

basculement a lieu quand $V_{out,1}(t_{1}) = V_{bas} = -V_{haut}$ :

$st_{1} = V_{haut} - V_{bas} = 2V_{haut} = \frac{2R_{7}V_{sat}}{R_{6} + R_{7}},$

$t_{1} = \frac{2R_{7}}{R_{6} + R_{7}} \cdot \frac{R_{1}C_{1}(R_{2} + R_{3})}{R_{2}} \cdot \frac{V_{sat}}{V_{in,1}}$

Ce qui se passe alors. L'ALI 4 bascule à $V_{out,2} = +V_{sat}$ ; $V_{BE}$ devient positive, le transistor passe en
phase active et la jonction $C$– $E$ se comporte comme un fil. Le point $C$ est donc porté au potentiel
de $E$, c'est-à-dire à la masse : la résistance $R_{4}$ se retrouve branchée entre $A_{1}$ et la masse et absorbe
le courant
$I_{C} = \frac{V_{A1}}{R_{4}} = \frac{R_{3} V_{in,1}}{R_{4}(R_{2} + R_{3})} > 0.$

Ce courant est prélevé sur celui qui alimentait $C_{1}$ : si $R_{4}$ est assez petite, le courant dans $C_{1}$ change
de sens et $V_{out,1}$ se met à croître. Le cycle est amorcé. $\square$

**Commentaire du correcteur.** « Que se passe-t-il alors ? » compte autant que le calcul de
$t$ e $m^{1}$ tis:neoilnàfa $V$ lautmsau—sisvereo $\rightarrow$ nlapicnahrvtaeîrdnsuieoncseoudmiulphlsèeatnuest(dbpeaosulcaruarleallmedrepael'u)A.sLPeIuièi $\rightarrow$ lgebsaaisgr.nitehmdeét $V$ i $q^{B}u^{E}$ e $\rightarrow$: latrcahnusitsetotrotpaalesseasntt $2\rightarrow V_{h}R_{aut}^{4}$

$haut$

**Question 17**

**Stratégie.** Même loi des nœuds qu'en Q14, mais avec la branche $R_{4}$ désormais conductrice vers
la masse. La condition de symétrie s'obtient en écrivant que la nouvelle pente est l'opposée de
l'ancienne.
**Rédaction.** Pour $t > t_{1}$, tant que $V_{out,2} = +V_{sat}$, le transistor est passant et $C$ est à la masse.
L'ALI 3 reste en régime linéaire, donc $V_{A1} = V_{A2} = \frac{R3}{R2+R3}V_{in,1}$, toujours constant. La loi des nœuds
en $A_{1}$ comporte maintenant trois branches :

$\frac{V_{in,1} - V_{A1}}{R_{1}} = \frac{V_{A1}}{R_{4}} + \Bigl( - C_{1}\frac{dV_{out,1}}{dt}\Bigr),$

$\{_{arrivée}\}\{_{par R}\}_{1} f_{uit}\{_{e}\}_{p}\{_{a}\}_{r R4} \{ v_{er}\}_{s}\{_{C1} \}$

d'où $\frac{dV_{out,1}}{dt} = \frac{1}{C_{1}} \bigl[\frac{V_{A1}}{R_{4}} - \frac{V_{in,1} - V_{A1}}{R_{1}}\bigr] = \frac{V_{in,1}}{C_{1}(R_{2} + R_{3})} \bigl[\frac{R_{3}}{R_{4}} - \frac{R_{2}}{R_{1}}\bigr] \equiv s^{\prime}.$

Avec $V_{out,1}(t_{1}) = V_{bas}$ :

$V_{out,1}(t) = V_{bas} + \frac{V_{in,1}}{C_{1}(R_{2} + R_{3})} \bigl(\frac{R_{3}}{R_{4}} - \frac{R_{2}}{R_{1}}\bigr)(t - t_{1})$ pour $t > t_{1}$

Condition de symétrie. Les oscillations sont symétriques lorsque la rampe montante a exactement
la pente opposée de la rampe descendante, $s^{\prime} = +s$ :

$\frac{V_{in,1}}{C_{1}(R_{2} + R_{3})} \bigl(\frac{R_{3}}{R_{4}} - \frac{R_{2}}{R_{1}}\bigr) = \frac{R_{2}V_{in,1}}{R_{1}C_{1}(R_{2} + R_{3})} \Leftarrow\Rightarrow \frac{R_{3}}{R_{4}} = \frac{2R_{2}}{R_{1}},$

$R_{4} = \frac{R_{1}R_{3}}{2R_{2}}$

On vérifie au passage que cette valeur rend bien $s^{\prime} > 0$ : la rampe monte, comme annoncé en Q16.
Les deux demi-périodes sont alors égales et le signal $V_{out,1}$ est un triangle symétrique, $V_{out,2}$ un
créneau de rapport cyclique $1/2$. $\square$

**Commentaire du correcteur.** La difficulté est de voir que seule la branche $R_{4}$ change entre
les deux phases : $V_{A1}$, lui, ne bouge pas (il est fixé par $R_{2}$, $R_{3}$ et l'égalité $V_{+} = V_{-}$). Beaucoup
d'erreurs viennent d'un signe dans la loi des nœuds : le courant qui part dans $R_{4}$ vers la masse est
$V_{A1}/R_{4} > 0$, il se retranche de celui qui alimente le condensateur. Enfin « symétrique » signifie
pentes opposées, pas seulement « change de sens » : sans le facteur $2$ dans $R_{4} = R_{1}R_{3}/(2R_{2})$, la
formule de la Q18 tombe à côté.

**Question 18**

**Stratégie.** Avec la condition de symétrie, les deux demi-périodes sont égales et valent chacune le
temps de parcours de l'intervalle $[V_{bas},V_{haut}]$ à la pente $s$.
**Rédaction.** Avec $R_{6} = R_{7}$, la Q15 donne

$V_{haut} = \frac{V_{sat}}{2}, V_{bas} = -\frac{V_{sat}}{2}, V_{haut} - V_{bas} = V_{sat}.$

La condition de la Q17 étant supposée vérifiée, la rampe descendante (pente $-s$) et la rampe
montante (pente $+s$) parcourent le même intervalle : chaque demi-période vaut

$\frac{T}{2} = \frac{V_{haut} - V_{bas}}{s} = \frac{V_{sat}}{s} = V_{sat} \cdot \frac{R_{1}C_{1}(R_{2} + R_{3})}{R_{2}V_{in,1}}.$

D'où $T = 2R_{1}C_{1}\frac{R_{2} + R_{3}}{R_{2}} \frac{V_{sat}}{V_{in,1}}$ et

$f = \frac{1}{T} = \frac{1}{2R_{1}C_{1}} \frac{R_{2}}{R_{2} + R_{3}} \frac{V_{in,1}}{V_{sat}}$

ce qui est bien la relation annoncée. On retrouve la propriété fondatrice de tout le sujet : la fréquence
est proportionnelle à $V_{in,1}$, hypothèse posée dès la Q1. $\square$

**Commentaire du correcteur.** La question est courte à condition d'avoir la Q17 en main :
c'est la symétrie qui permet d'écrire $T = 2 \times (T/2)$ sans recalculer la seconde rampe. Le contrôle
d'homogénéité est immédiat et gratuit : $R_{1}C_{1}$ est un temps, les deux autres facteurs sont sans
dimension.

**Question 19**

**Rédaction.** Sur une période, en partant de $t = 0$ (transistor bloqué) :
• $0 < t < t_{1} = T/2$ : $V_{out,2} = -V_{sat}$, $V_{out,1}$ décroît linéairement de $+V_{sat}/2$ à $-V_{sat}/2$ ;
• $T/2 < t < T$ : $V_{out,2} = +V_{sat}$, $V_{out,1}$ croît linéairement de $-V_{sat}/2$ à $+V_{sat}/2$.

$V_{out,1}$ est donc un signal triangulaire symétrique d'amplitude crête-à-crête $V_{sat}$ (soit $15 V$ ici) et
$V_{out,2}$ un créneau d'amplitude crête-à-crête $2V_{sat}$ ( $30 V$), de rapport cyclique $1/2$, synchrone du
triangle : le créneau est bas quand le triangle descend, haut quand il monte. $\square$

$V_{out,1}$

$+\frac{V_{sat}}{2}$

$t$

$-\frac{V_{sat}}{2}$
$t1 = T/2 T$
$V_{out,2}$

$+Vsat$

$t$

$-Vsat$
$T/2 T$

Figure 4: Chronogrammes de l'OCT : triangle symétrique en sortie de l'intégrateur, créneau de
rapport cyclique $1/2$ en sortie du comparateur. Le créneau bascule exactement quand le triangle
atteint un seuil.

**Commentaire du correcteur.** Un chronogramme sans axes nommés ni valeurs remarquables
ne vaut rien : il faut faire figurer $\pm V_{sat}$, $\pm V_{sat}/2$, $t_{1}$ et $T$, et surtout aligner verticalement les deux
tracés — c'est la simultanéité entre les basculements du créneau et les sommets du triangle qui
prouve qu'on a compris le montage. Erreur fréquente : donner au triangle l'amplitude $V_{sat}$ au lieu
de $V_{sat}/2$ en crête.

**Question 20**

**S** le **t** t **r** r **a** ia **té** n **g** g **i** le **e.** $V$ La v,itdeossnet dlae pbeanlatyeaegsetbporrénciesé $\vert d$ m $Ve_{s}$ n$/$ t $dst\vert=$ en $2$ s $f$ o $V$ rtie (du'AneLaI.mLpelistiugdneal $V$ le ppluasrccoounrturaeigenna $T$ n$/$ t $2$ e)s.t
$out,1 sat sat$
**Rédaction.** Signification. La vitesse de balayage (« slew rate ») $\sigma = 0,3 V \cdot \mu s^{-1}$ est la vitesse
m $\vert d$ a $V$ x$/$ im $dt$ a $\vert$ le $\leqslant$ à $\sigma$ l.aqEulelelletrlaadtueintsuionnedliemsiotrattiieond'duen cAoLurIarnételdpaenustl'véatraigeer :dequsoelrtqieu,eqsuoiitnleepseiguntaclhda'regnetrrésea,
$s$
capacité interne plus vite ; c'est un effet non linéaire qui n'apparaît pas dans le modèle idéal, et qui
déforme les signaux rapides (un triangle voit ses pentes écrêtées, un créneau ses fronts transformés
en rampes).
Borne sur $f$. Sous la condition de symétrie et avec $R_{6} = R_{7}$, la sortie de l'ALI 3 parcourt
$V_{haut} - V_{bas} = V_{sat}$ en une demi-période, donc

$\vert\frac{dV_{out,1}}{dt}\vert = s = \frac{V_{sat}}{T/2} = 2fV_{sat} \leqslant \sigma =\Rightarrow f \leqslant \frac{\sigma}{2V_{sat}}.$

$f \leqslant \frac{0,3 \times 10^{6}}{2 \times 15} = 1,0 \times 10^{4} Hz = 10 kHz$

Commentaire. L'oreille perçoit jusqu'à environ $20 kHz$, et le $La_{0}$ valant $55 Hz$ (trois octaves sous
le $La_{3}$ à $440 Hz$), la limite $10 kHz$ correspond à $log_{2}(10^{4}/55) \simeq 7,5$ octaves au-dessus du $La_{0}$ :
le fondamental de toutes les notes d'un clavier réel (le $Do_{8}$ d'un piano est à $4186 Hz$) reste donc
accessible, et a fortiori les trois octaves et demie du Minimoog. En revanche la limitation est sévère
pour le timbre : un triangle et un créneau sont riches en harmoniques, et celles-ci dépassent $10 kHz$
dès les notes médium. Les fronts du créneau, en particulier, exigeraient $2V_{sat} = 30 V$ en un temps
négligeable : ils seront arrondis, ce qui adoucit le son — défaut auquel les musiciens attribuent une
partie de la « chaleur » des synthétiseurs analogiques. $\square$

**Commentaire du correcteur.** Il faut répondre aux trois demandes : décrire, borner,
commenter. La borne se calcule sur la pente du triangle, pas sur celle du créneau (dont la fiche
technique ne dit rien, la spécification étant donnée « en contre-réaction négative », c'est-à-dire
pour l'ALI 3). Le commentaire doit s'appuyer sur un ordre de grandeur musical — $20 kHz$ pour
l'audition, $55 Hz$ pour le $La_{0}$ — sans quoi il reste creux.
## Partie B — Contrôle de température au sein d'un synthétiseur
## analogique

**Question 21**

**Stratégie.** Le système est la tranche $[x,x + dx]$. Sa surface en contact avec l'air est faite des
deux grandes faces (de largeur $L$) et des deux tranches latérales (de hauteur $e$) ; la loi de Newton
s'applique à chaque élément.
**Rédaction.** La tranche est un pavé de dimensions $dx \times L \times e$. Sa surface latérale en contact
avec l'air comprend :
• les deux faces principales (dessus et dessous), d'aire $Ldx$ chacune ;
• les deux faces de chant, d'aire $edx$ chacune.

(les deux sections droites, en $x$ et $x + dx$, ne sont pas en contact avec l'air : elles sont en contact
avec le reste de l'ailette). Soit une aire totale

$dS = 2(L + e)dx.$

La loi de Newton donne la puissance thermique cédée par le solide (à $T(x,t)$) à l'air (à $T_{a}$) :

$\delta P_{cc} = hdS \bigl(T(x,t) - T_{a}\bigr) = 2h(L + e)\bigl(T(x,t) - T_{a}\bigr)dx$

$e$ Ce $\ll$ tte $L$ p,uoinssal'nacpepreosxtimpoesriativpearp $2$ u $h$ is $L$ q $\bigl($ u $T$ e $(Tx,t>) -T^{a}T_{a}$: $\bigr)d$ le $x$,sycsetèqmuei rceèvdieenbtieànndéeglilg'éenrelregsiechàanl'tasird. evCaonmt mlees

grandes faces (ici $e/L = 0,1$). $\square$

$\lambda$, $\rho$, $c$ ; section $Le 2hLdx(T - T^{a})$ air à $T_{a}$

$\Phi(x) \Phi(x + dx)$
$T_{1}$

$x$
$0 x x + dx \ell$

Figure 5: Bilan sur la tranche $[x,x + dx]$ : conduction longitudinale $\Phi$ à travers les sections droites,
pertes conducto-convectives par les grandes faces.

**Commentaire du correcteur.** L'adverbe « précisément » de l'énoncé vise les chants : la
réponse complète est $2(L + e)dx$, l'approximation $2Ldx$ devant être annoncée comme telle avec sa

justification ( $e \ll L$). Deuxième piège : compter les sections droites dans la surface d'échange avec
l'air — elles ne le sont pas, sauf en $x = \ell$ (ce sera exactement l'objet de l'hypothèse 3 en Q24).

**Question 22**

**Stratégie.** Premier principe appliqué à la tranche, en régime stationnaire : ce qui entre par
conduction en $x$ ressort par conduction en $x + dx$ et par convection sur les faces. On exprime
les flux conductifs par la loi de Fourier et on développe au premier ordre en $dx$.
**Rédaction.** Loi de Fourier. Le flux thermique conductif algébrique traversant la section droite
d'abscisse $x$ (d'aire $Le$), compté selon $+\vec{u}_{x}$, vaut

$\Phi(x,t) = -\lambda Le \frac{\partial T}{\partial x}(x,t).$

Bilan d'énergie sur la tranche. La tranche, de masse $\rho Ledx$, est indéformable et sans terme source
; le premier principe s'écrit

$\rho cLedx \frac{\partial T}{\partial t} = \Phi(x,t) - \Phi(x + dx,t) - 2h(L + e)\bigl(T - T_{a}\bigr)dx.$

En régime stationnaire, $\partial T/\partial t = 0$ (les données $\rho$ et $c$ ne servent alors plus, elles ne fixent que la
durée du transitoire). De plus

$\Phi(x) - \Phi(x + dx) = -\frac{\partial\Phi}{\partial x}dx = \lambda Le \frac{d^{2}T}{dx^{2}} dx.$

En simplifiant par $dx /= 0$ :

$\lambda Le \frac{d^{2}T}{dx^{2}} - 2h(L + e)(T - T_{a}) = 0 \Leftarrow\Rightarrow \frac{d^{2}T}{dx^{2}} - \frac{2h(L + e)}{\lambda Le}(T - T_{a}) = 0,$

c'est-à-dire, en développant, $\frac{d^{2}T}{dx^{2}} -m^{2}T = -m^{2}T_{a}$ avec $m^{2} = \frac{2h(L + e)}{\lambda Le}$. Puisque $e \ll L$, $L+e \simeq L$

et
$\surd$
$m = \frac{2h}{\lambda e}$

(la racine positive est retenue, conformément à l'énoncé). Contrôle d'homogénéité : $[h] =$
$W \cdot m^{-2} \cdot K^{-1}$, $[\lambda] = W \cdot m^{-1} \cdot K^{-1}$, donc $[h/(\lambda e)] = m^{-2}$ et $m$ est bien l'inverse d'une longueur.
Numériquement,

$\sqrt{233}\surd -_{1}$
$m = \frac{2 \times 50}{215 \times 2,0 \times 10^{-3}} = = 15,3 m , \frac{1}{m} = 6,6 cm.$

$\square$

**Commentaire du correcteur.** Trois points sont attendus explicitement : la loi de Fourier avec
l'aire de la section ( $Le$, et non $L$ ou $1$), le développement limité $\Phi(x + dx) - \Phi(x) = (\partial\Phi/\partial x)dx$, et
le fait que l'hypothèse « température uniforme sur une section droite » — posée par l'énoncé — est
ce qui autorise un modèle unidimensionnel malgré des pertes qui, elles, sont transverses. L'erreur
d'inattention classique est d'écrire $m^{2} = 2h/(\lambda e)$ sans passer par $2h(L + e)/(\lambda Le)$, ce qui masque
l'approximation faite : ici $e/L = 0,1$, elle coûte $5 \%$ sur $m$.

**Question 23**

**Rédaction.** La base de l'ailette est en contact parfait avec le transistor, à la température $T_{1}$
supposée constante : la continuité de la température à une interface de résistance thermique de
contact nulle impose
$T(x = 0) = T_{1}$

$\square$

**Commentaire du correcteur.** La justification tient à l'expression « contact thermique parfait
» : sans elle il faudrait écrire une condition sur le flux et une résistance de contact. C'est une
condition de Dirichlet ; la seconde condition, en $x = \ell$, sera au contraire une condition sur le flux,
et c'est cette dissymétrie qui fait tout l'intérêt de la Q24.

**Question 24**

**Rédaction.** La solution générale de l'équation de la Q22 est $T(x) = T_{a} +Ae^{-mx} +B e^{+mx}$ ; il faut
deux conditions aux limites.

• **Hypothèse 1** ( $m\ell \gg 1$). L'ailette se comporte comme un milieu semi-infini : la température y a
le temps de rejoindre celle de l'air avant l'extrémité. La condition s'écrit

$T(x)$ bornée quand $x \rightarrow +\infty,$ soit $T(\ell) \simeq T_{a}$

(ce qui impose $B = 0$).
• **Hypothèse 2** (flux diffusif nul en $x = \ell$). La loi de Fourier donne

$\frac{dT}{dx}(\ell) = 0$

c'est une extrémité calorifugée (« adiabatique »).
• **Hypothèse 3** (conducto-convection en $x = \ell$). Le flux conductif qui arrive sur la section
terminale, d'aire $Le$, y est intégralement évacué par la loi de Newton :

$-\lambda Le \frac{dT}{dx}(\ell) = hLe\bigl(T(\ell) - T_{a}\bigr) \Leftarrow\Rightarrow -\lambda \frac{dT}{dx}(\ell) = h\bigl(T(\ell) - T_{a}\bigr)$

Laquelle est la plus réaliste ? L' **hypothèse 3**. C'est la seule qui décrive la réalité physique : rien
n'isole l'extrémité de l'ailette, qui est baignée par le même air que le reste et échange donc avec lui
par conducto-convection. Les deux autres en sont des cas limites :
• l'hypothèse 1 est ici fausse : avec $m = 15,3 m^{-1}$ et $\ell = 15 mm$, $m\ell = 0,23 \ll 1$, très loin de
$m\ell \gg 1$ ;
• l'hypothèse 2 est une excellente approximation de l'hypothèse 3, car l'aire de l'extrémité ( $Le$) est
petite devant l'aire latérale ( $2L\ell$) : le rapport vaut $e/(2\ell) = 2/30 = 6,7 \%$. C'est d'ailleurs ce que
confirme l'énoncé plus loin, en indiquant que l'hypothèse 3 se ramène à l'hypothèse 2 en allongeant
l'ailette de $e/2$ seulement.
C'est donc l'hypothèse 2 qu'on retient pour calculer, tout en sachant que la réalité est l'hypothèse
3. $\square$

**Commentaire du correcteur.** La question demande d'écrire trois conditions puis d'en choisir
une avec justification : les trois lignes de calcul ne suffisent pas. Le piège est de répondre « hypothèse
2, parce que c'est celle qu'on utilise ensuite » — c'est confondre commodité et réalisme. Il faut aussi
vérifier numériquement l'hypothèse 1 avant de la rejeter : $m\ell = 0,23$ est un argument, « l'ailette est
courte » n'en est pas un.

**Question 25**

**Rédaction.** Sous l'hypothèse 1, $B = 0$ et la condition $T(0) = T_{1}$ donne $A = T_{1} - T_{a}$ :

$T(x) = T_{a} + (T_{1} - T_{a})e^{-mx}$ soit $T(x) = \frac{T(x) - T_{a}}{T_{1} - T_{a}} = e^{-mx}$
$\widetilde$

$T$ décroît de $1$ (en $x = 0$) à $0$ (à l'infini), avec la tangente initiale de pente $-m$ : la longueur
$\widetilde{1/}m = 6,6 cm$ est la profondeur caractéristique de pénétration de la chaleur dans l'ailette. $\square$

**Question 26**

**S** qu **t** i **ra** a **t** n **é** n **g** u **i** l **e** e**.** aMutêommeatéiqquuaetmioenn,tmlaaidsélraivcéoenedniti $x$ on $=$ e $\ell$ n: $\ell$ ce'setst $Te^{\prime}$ l $($ l $\ell$ e$)$ q $=$ u' $0$ o.nLcahefrocrhmeeà $c$ f $o$ a $s$ i $h$ re $\bigl(m$ ap $($ p $\ell$ a$-$ ra $x$ î$)$ t $\bigr)$ ree.st celle

**Rédaction.** Posons $\theta(x) = T(x) - T_{a}$, qui vérifie $\theta^{\prime\prime} = m^{2}\theta$. La solution générale s'écrit aussi
bien $\theta(x) = P cosh\bigl(m(\ell - x)\bigr) + Qsinh\bigl(m(\ell - x)\bigr).$

La condition de l'hypothèse 2, $\theta^{\prime}(\ell) = 0$, donne $\theta^{\prime}(x) = -mP sinh(m(\ell - x)) - mQcosh(m(\ell - x))$,
donc en $x = \ell$ : $-mQ = 0$, soit $Q = 0$. La condition $\theta(0) = T_{1}-T_{a}$ donne alors $P cosh(m\ell) = T_{1}-T_{a}$.
D'où
$T(x) = \frac{T(x) - T_{a}}{T_{1} - T_{a}} = \frac{cosh\bigl(m(\ell - x)\bigr)}{cosh(m\ell)}$
$\widetilde$

On vérifie $T(0) = 1$ et $T^{\prime}(\ell) = 0$ (tangente horizontale à l'extrémité), ainsi que $T(\ell) = 1/cosh(m\ell)$.
Numérique $\widetilde{m}$ ent, $m\ell = \widetilde{0},229$ et $cosh(0,229) = 1,026$ : l'extrémité de l'ailette est $\widetilde{e}$ ncore à $97,4 \%$ de

l'écart de température de la base. L'ailette est presque isotherme — information capitale pour la
Q31. $\square$

$1 h_{ypothèse}$ **1 :** $e_{-mx}$

**hypothèse 2 (** $m\ell = 3$**)**
**hypothèse 2, cas réel (** $m\ell = 0,23$**)**

$\widetilde{T}0.5$

$0$
$0 0.5 1 1.5 2 2.5 3$
$mx$

Figure 6: Profil de température réduit. Sous l'hypothèse 2 la tangente est horizontale en $x = \ell$
(extrémité calorifugée) ; pour l'ailette réelle ( $m\ell = 0,23$) le profil est presque plat, l'ailette est quasi
isotherme.

$sinh$ **C** $\bigl($ **o** $m$ **m** $(\ell$ **m**$-$ **en** $x$ **t**$)\bigr)$ **ai**— **re** c **d** e **u** ntr **c** é **o** e **r** s **r** u **e** r **ct** l' **e** e **u** x **r** tr**.** émÉitcérirleibrlae —soluettionnongésnoéursallea sfoorums ela $e\pm$ fo $m$ r $x$ mdeiv $c$ i $o$ s $s$ e $h$ l $\bigl($ e $m$ c $($ a $\ell$ lc$-$ ul $x$ p$)$ a $\bigr)$ r,

trois. Les deux vérifications finales ( $T(0) = 1$, $T^{\prime}(\ell) = 0$) sont gratuites et éliminent toute erreur de
$\widetilde \widetilde$
constante.

**Question 27**

**Stratégie.** Sous l'hypothèse 2, aucune énergie ne sort par l'extrémité : tout ce qui entre par la base
ressort par les faces latérales. Le flux total évacué est donc le flux conductif en $x = 0$ — un calcul
de dérivée, plus court qu'une intégration.
**Rédaction.** En régime stationnaire, le bilan sur l'ailette entière s'écrit : flux entrant en $x = 0$
$=$ flux sortant en $x = \ell$ (nul, hypothèse 2) $+$ flux évacué latéralement. Donc

$\Phi = \Phi_{cond}(0) = -\lambda Le \frac{dT}{dx}(0).$

Avec $T\widetilde(x) = cosh\bigl(m(\ell - x)\bigr)/cosh(m\ell)$ :

$\frac{dT}{dx}(x) = -(T_{1} - T_{a})m \frac{sinh\bigl(m(\ell - x)\bigr)}{cosh(m\ell)} =\Rightarrow \frac{dT}{dx}(0) = -m(T_{1} - T_{a})tanh(m\ell),$

$\Phi = \lambda Lem(T - T ) tanh(m\ell) = \frac{2hL}{m}(T - T )tanh(m\ell)$
$\frac{1 a 1 a}{2}$

la seconde forme s'obtenant avec $\lambda e = 2h/m$ . Vérification par intégration directe des pertes latérales
:
$\int_{0}^{\ell} 2hL\bigl(T(x) - T_{a}\bigr)dx = \frac{2hL(T_{1} - T_{a})}{cosh(m\ell)} \int_{0}^{\ell} cosh\bigl(m(\ell - x)\bigr)dx = \frac{2hL(T_{1} - T_{a})}{m} tanh(m\ell),$

identique au résultat encadré : les deux voies concordent. Numériquement, avec $m\ell = 0,229$,
$tanh(m\ell) = 0,225$ et $L = 20 mm$ : $\Phi = 2,95 \times 10^{-2} (T_{1} - T_{a})$ avec $\Phi$ en $W$ et $(T_{1} - T_{a})$ en $K$, soit
$0,89 W$ pour $T_{1} - T_{a} = 30 K$ — l'ordre de grandeur de la puissance dissipée par un petit transistor.
$\square$

**Commentaire du correcteur.** Passer par la base plutôt que par l'intégrale des pertes est le
bon réflexe, mais il faut justifier l'équivalence : c'est l'hypothèse 2 (rien ne sort par le bout) et le
régime stationnaire (rien ne s'accumule) qui l'autorisent. Le signe est le piège : $dT/dx(0) < 0$, et le
flux entrant $-\lambda LeT^{\prime}(0)$ est bien positif.

**Question 28**

**Rédaction.** La chaleur qui traverse une portion de surface est proportionnelle à l'écart local $T(x)-$
$T_{a}$ (loi de Newton). Or l'ailette conduit la chaleur depuis sa base vers son extrémité tout en la
perdant en route : sa température décroît le long de $x$ — c'est ce que montre la Q26, $T(x) \leqslant 1$ avec
égalité seulement en $x = 0$. Chaque élément de surface autre que la base échange do $\widetilde{n}$ c moins que

si la tension thermique y valait $T_{1} - T_{a}$. En sommant :

$\Phi < \Phi_{u}$

$\Phi_{u}$ est donc une borne supérieure, jamais atteinte tant que la conductivité est finie ; elle
correspondrait à une ailette parfaitement conductrice ( $\lambda \rightarrow \infty$, soit $m \rightarrow 0$). $\square$

**Commentaire du correcteur.** « Sans calcul » interdit d'écrire $tanh(m\ell) < m\ell$ comme
argument principal : c'est un raisonnement physique qui est demandé (le profil est décroissant,
donc l'écart moteur est partout plus faible). Le lien avec $\lambda \rightarrow \infty$ n'est pas exigé mais éclaire la Q29.

**Question 29**

**Rédaction.** $\eta = \Phi/\Phi_{u}$ est le quotient de deux puissances thermiques, donc un nombre sans
dimension, et il est compris entre $0$ et $1$ d'après la Q28. Il compare ce que l'ailette évacue réellement
à ce qu'elle évacuerait au mieux, à géométrie et à conditions extérieures identiques — c'est-à-dire
au maximum théorique de sa fonction. Ces deux propriétés — grandeur adimensionnée bornée par
$1$, rapport entre performance réelle et performance idéale — sont exactement la définition d'un
rendement.
puissance réellement évacuée
$0 < \eta = < 1$
puissance évacuable au mieux

La « perte » qu'il chiffre n'est pas une dissipation d'énergie mais une limitation par la conduction :
c'est la résistance thermique interne de l'ailette qui empêche l'extrémité de rester à $T_{1}$. $\square$

**Question 30**

**Stratégie.** Calculer $\Phi_{u}$ avec la même surface d'échange que celle qui a servi en Q22 et Q27 (les
deux grandes faces, $2L\ell$), puis former le quotient et éliminer $\lambda e$ grâce à $m^{2} = 2h/(\lambda e)$.

**Rédaction.** Si toute l'ailette était à $T_{1}$, chaque élément des faces latérales échangerait $h(T_{1}-T_{a})$
par unité d'aire ; avec l'aire $2L\ell$ (les deux grandes faces, l'extrémité étant exclue par l'hypothèse 2,
cohérente avec la Q21) :
$\Phi_{u} = 2hL\ell(T_{1} - T_{a}).$

En divisant le résultat de la Q27 :

$\eta = \frac{\Phi}{\Phi_{u}} = \frac{\lambda Lem(T_{1} - T_{a})tanh(m\ell)}{2hL\ell(T_{1} - T_{a})} = \frac{\lambda em}{2h\ell} tanh(m\ell).$

Or $m^{2} = \frac{2h}{\lambda e}$, donc $\lambda e = \frac{2h}{m^{2}}$ et $\frac{\lambda em}{2h} = \frac{1}{m}$ :

$\eta = \frac{tanh(m\ell)}{m\ell}$

Clu'anoienletatritôleeletetsdeteniss'oaltipmhpeiortrmetsee:,pelqluluesaarntidetne $m$ i,nst $\ell$ al $\rightarrow$'pidoéi $0$ anlt(e;aiqéluetatatnnetdcd $m$ oéuj $\ell$ àrt $\rightarrow$ àe, $T\infty$ tr.è,s $\eta$ c $\sim$ on $1$ d$/$ u $($ c $m$ tr $\ell$ i$)$ ce $\rightarrow$), $0ta$— $nh$ r $($ a $u$ ll$)$ on $\sim$ ge $u$ r ientd $\eta$ éfi $\rightarrow$ nim $1$ e—n $\square$ t

$a$
**Commentaire du correcteur.** La seule difficulté est de définir $\Phi_{u}$ avec la même surface
d'échange que $\Phi$ : prendre $2(L + e)\ell + Le$ ici et $2L\ell$ là ferait apparaître un facteur parasite et la
lfeorrmésuuleltante etnomdbeuerxailtigpnaess.. Les deux limites $m\ell \rightarrow 0$ et $m\ell \rightarrow \infty$ ne sont pas demandées mais valident

**Question 31**

**Stratégie.** Les trois rendements ne dépendent que de $m\ell$ (ou $m\ell_{c}$). On calcule $m$, puis $m\ell$, puis
les trois valeurs — celle de l'ailette triangulaire se lit sur le graphe $I_{1}/I_{0}$ du formulaire. Il reste à
comparer les flux, donc à vérifier que les trois géométries offrent bien la même surface d'échange.
**Rédaction.** Paramètre commun. Avec $h = 50 W \cdot m^{-2} \cdot K^{-1}$, $\lambda = 215 W \cdot m^{-1} \cdot K^{-1}$ et
$e = 2,0 mm$ :

$m = \surd\frac{2h}{\lambda e} = 15,3 m^{-1}, m\ell = 15,3 \times 15 \times 10^{-3} = 0,229, m\ell_{c} = m\Bigl(\ell + \frac{e}{2}\Bigr) = 0,244.$

Ailette rectangulaire (hypothèse 3, donc $\ell_{c}$) :

$\eta_{rect} = \frac{tanh(0,244)}{0,244} = \frac{0,2393}{0,244} = 0,981.$

Ailette triangulaire : $2m\ell = 0,457$. Le graphe du formulaire donne $I_{1}(0,457)/I_{0}(0,457) \simeq 0,223$ (la
courbe y est quasi linéaire de pente $1/2$, $0,457/2 = 0,229$, avec une légère concavité). D'où

$\eta_{tri} = \frac{1}{m\ell} \cdot \frac{I_{1}(2m\ell)}{I_{0}(2m\ell)} = \frac{0,223}{0,229} = 0,975.$

Ailette parabolique :

$\eta_{par} = \sqrt{1 +}_{\frac{2}{(2m\ell)^{2} + 1}}= \surd_{\frac{2}{0,209 + 1}} = \frac{2}{2,100} = 0,952.$
$1 +$

Comparaison des flux. $\Phi = \eta \Phi_{u}$ avec $\Phi_{u} = hS (T_{1} - T_{a})$, $S$ étant l'aire mouillée. ois
$\frac{Or les tr}{\ell^{2} + (e/2)^{2}}$
profils ont mêmes $L$, $\ell$ et $e$ : la face inclinée de l'ailette triangulaire a pour aire $2L\surd =$

$\sqrt{1 + (e/2\ell)^{2}}$
$2L\ell$ , soit $2L\ell$ à $0,2 \%$ près, et il en va de même pour le profil parabolique. Les trois
$\Phi_{u}$ sont donc identiques à moins de $1 \%$, et le classement des flux est celui des rendements :

$\Phi_{rect} > \Phi_{tri} > \Phi_{par} :$ l'ailette rectangulaire dissipe le plus $(\eta = 0,98)$

Nuance, et elle est importante. L'écart est faible — $0,6 \%$ entre rectangulaire et triangulaire —
parce que $m\ell = 0,23 \ll 1$ : l'ailette est courte et épaisse, donc quasi isotherme (Q26), et la forme
du profil n'a presque pas d'influence. Or l'ailette triangulaire ne contient que la moitié du volume
d'aluminium de la rectangulaire (la parabolique, moins encore). À performance égale à $0,6 \%$ près,
elle est deux fois plus légère et deux fois moins chère : c'est ce que vise l'énoncé quand il indique
que le dimensionnement est important « pour des raisons techniques mais aussi économiques ». La
réponse à la question posée — la dissipation la plus efficace — reste l'ailette rectangulaire. $\square$

$1 r_{ectangulaire}$ **:** $t_{anh(m\ell)/(m\ell)}$

**parabolique**

**point de fonctionnement** $m\ell = 0,23$
$\eta 0.5$

$0$
$0 0.5 1 1.5 2 2.5 3$
$m\ell$

Figure 7: Rendement des trois géométries. Au point de fonctionnement imposé ( $m\ell = 0,23$, disque
$=$ rectangulaire, carré $=$ triangulaire, triangle $=$ parabolique) les trois valeurs sont resserrées entre
$0,95$ et $0,98$ : l'ailette est quasi isotherme et la forme importe peu.

**Commentaire du correcteur.** La question ne se traite pas sans le graphe du formulaire : c'est
même la seule raison d'être de ce graphe, et l'énoncé y renvoie explicitement (« en vous aidant du
formulaire »). Il faut relever la valeur de $I_{1}/I_{0}$ en $x = 2m\ell = 0,46$ et non en $m\ell$ — l'argument est
doublé dans la formule, c'est le piège de lecture principal, et c'est aussi pourquoi l'axe du graphe
s'arrête à $0,50$. Second piège : conclure sur les rendements sans avoir vérifié que les surfaces d'échange
sont comparables ; un rendement plus élevé sur une surface plus petite ne dissiperait pas plus.

**Question 32**

**Rédaction.** Il faut privilégier une convection forcée à écoulement turbulent, c'est-à-dire un
ventilateur assurant un grand nombre de Reynolds $Re = \frac{\rho_{air}UD}{\mu}$ ( $U$ vitesse de l'air, $D$ dimension

transverse) :
écoulement d'air forcé et turbulent ( $Re$ grand)

Justification. Le coefficient $h$ n'est pas une constante du matériau : il mesure l'efficacité du transport
de la chaleur dans la couche de fluide accolée à la paroi. Dans cette couche limite thermique,
d'épaisseur $\delta$, le transfert se fait par diffusion, si bien que $h \sim \lambda_{air}/\delta$ : plus la couche limite est
mince, plus $h$ est grand. Or le nombre de Reynolds compare le temps caractéristique de diffusion
de quantité de mouvement au temps caractéristique de convection : quand $Re$ croît, la convection
l'emporte, la couche limite s'amincit, et le passage au régime turbulent ajoute un brassage qui
renouvelle en permanence l'air chaud au contact de la paroi et homogénéise la température loin de
celle-ci — donc raidit encore le gradient pariétal. En convection naturelle, au contraire, l'air ne se
meut que sous l'effet d'Archimède, la vitesse est faible, la couche limite épaisse et $h$ petit.

$\sqrt{h}\surd$
Augmenter $h$ n'est pas gratuit du point de vue de l'ailette : $m = 2h/(\lambda e)$ croît comme ,
donc $m\ell$ croît et $\eta$ diminue. Mais le flux $\Phi = \eta h2L\ell(T_{1} - T_{a})$, lui, augmente : à $m\ell$ petit, $\eta$ ne
baisse qu'au second ordre alors que $h$ agit au premier. Le bilan reste donc très favorable. $\square$

**Commentaire du correcteur.** Répondre « turbulent » sans dire pourquoi ne vaut rien : c'est
le mécanisme — couche limite thermique amincie, $h \sim \lambda_{air}/\delta$, brassage — qui est attendu, et le
nombre de Reynolds est l'outil au programme pour le formuler. Attention à ne pas confondre le $\lambda$
de l'aluminium (donné) avec celui de l'air, qui intervient seul dans $h$.
## Partie C — Protection par couches minces de composés du silicium

**I — Thermodynamique et cinétique de formation du nitrure de silicium**

**Question 33**

à **St** p **r** a **a** r **t** t **é** ir **gi** d **e** u**.** tOabnleéaquu,ilpiburies l $\Delta$ a r $G$ é $a_{\circ}$ ct $=$ io $\Delta$ n a $H$ v $e_{\circ}$ c$-$ le $T$ co $\Delta$ effi $Sc_{\circ}$ ieentte $1$ nfiimnp $K$ o $s_{\circ}$ é $=$ su $e$ r $xSpi\bigl(_{3}N-_{4}\Delta$, on $Gc_{\circ}$ a$/$ l $R$ cu $T$ l $\bigr)$ e. $\Delta_{r}H^{\circ}$ et $\Delta_{r}S^{\circ}$

$r r r r$
**Rédaction.** Équation-bilan. Le silicium et le diazote sont les corps simples, $Si_{3}N_{4}$ porte $3$
atomes de silicium et $4$ d'azote :

$3Si(s) + 2N_{2}(g) = Si_{3}N_{4}(s)$

Cette réaction est, par construction, la réaction de formation de $Si_{3}N_{4}(s)$.
Grandeurs standard à $298 K$. Les enthalpies standard de formation des corps simples dans leur
état standard de référence étant nulles,

$\Delta_{r}H^{\circ} = \Delta_{f}H^{\circ}(Si_{3}N_{4}) = -828 kJ \cdot mol^{-1},$

$\Delta_{r}S^{\circ} = S_{m}^{\circ}(Si_{3}N_{4}) - 3S_{m}^{\circ}(Si) - 2S_{m}^{\circ}(N_{2}) = 113 - 3 \times 18,8 - 2 \times 192 = -327,4 J \cdot K^{-1} \cdot mol^{-1}.$

( $\Delta_{r}S^{\circ} < 0$ : deux moles de gaz disparaissent au profit d'un solide, le désordre diminue — cohérent.)

$\Delta_{r}G^{\circ}(298) = \Delta_{r}H^{\circ} - T\Delta_{r}S^{\circ} = -828 \times 10^{3} - 298 \times (-327,4) = -7,30 \times 10^{5} J \cdot mol^{-1}.$

Constante d'équilibre.

$\circ \circ \circ 295 128$
$lnK = -\frac{\Delta_{r}G}{RT} = \frac{7,30 \times 10^{5}}{8,314 \times 298} = 295, K (298 K) = e \simeq 10$

Conclusion. $K^{\circ} \gg 10^{4}$ : à l'équilibre, le quotient réactionnel $Q = 1/(P_{N2}/P^{\circ})^{2}$ (les solides purs ont
une activité $1$) vaut $10^{128}$, ce qui correspond à une pression résiduelle de diazote $P_{N2} = 10^{-64}P^{\circ}$,
absurdement faible. Le réactif limitant est donc intégralement consommé :

la réaction est quantitative à $298 K$

$\square$

**Commentaire du correcteur.** « Montrer que la réaction est quantitative » exige un critère
explicite : $K^{\circ} > 10^{4}$, ou mieux — comme ici — la pression d'équilibre résiduelle, qui donne un sens
physique au nombre. Trois pièges de calcul : oublier que $\Delta_{f}H^{\circ}(Si) = \Delta_{f}H^{\circ}(N_{2}) = 0$ (la colonne
est vide dans le tableau, ce n'est pas un oubli de l'énoncé) ; mélanger $kJ$ et $J$ dans $\Delta_{r}H^{\circ} - T\Delta_{r}S^{\circ}$
; oublier les coefficients stœchiométriques $3$ et $2$ dans $\Delta_{r}S^{\circ}$.

**Question 34**

**Stratégie.** Réacteur calorifugé et isobare : $\Delta H = 0$ pour la transformation globale. On construit
le chemin fictif habituel — réaction totale à $298 K$, puis échauffement des produits — et on écrit
que la somme des deux enthalpies est nulle.
**Rédaction.** Système et principe. Le réacteur est calorifugé ( $Q = 0$) et maintenu à $P = 1 bar$
constante ; en l'absence de travail autre que celui des forces de pression, le premier principe donne
$\Delta H = Q_{P} = 0$. L'enthalpie étant une fonction d'état, on peut la calculer sur un chemin fictif.
Chemin fictif. Les réactifs sont introduits en proportions stœchiométriques et la réaction est
quantitative (Q33) : pour un avancement final $\xi = 1 mol$, il ne reste que $1 mol$ de $Si_{3}N_{4}(s)$.
(1) réaction totale à $T_{i} = 298 K$ : $\Delta H_{1} = \xi \Delta_{r}H^{\circ} = -828 kJ$ ;
(2) échauffement du seul produit de $T_{i}$ à $T_{f}$ : $\Delta H_{2} = \xi C_{pm}(Si_{3}N_{4})(T_{f} - T_{i}) = 99,5(T_{f} - 298)$ en
$J$.
$\Delta H_{1} + \Delta H_{2} = 0$ donne

$T_{f} = 298 + \frac{828 \times 10^{3}}{99,5}, T_{f} \simeq 8,6 \times 10^{3} K$

Conclusion. Ce résultat est physiquement absurde et doit être interprété comme tel : le silicium
fond à $1414 \circ C$ ( $1687 K$) et le nitrure de silicium à $1900 \circ C$ ( $2173 K$), soit quatre fois moins que la
valeur calculée. Le modèle cesse d'être valable bien avant : il ignore les changements d'état (dont
les enthalpies ne sont d'ailleurs pas fournies), suppose $\Delta_{r}H^{\circ}$ et $C_{pm}$ indépendants de $T$ sur $8000 K$,
et néglige la décomposition du nitrure au-delà de sa température de fusion. La conclusion pratique
est claire : la nitruration ne peut pas être conduite en réacteur calorifugé. Elle est si exothermique
qu'elle s'emballerait et détruirait le produit visé ; il faut évacuer la chaleur, ce que fait le « réacteur
isotherme » utilisé dans la suite de l'énoncé, et diluer le diazote. $\square$

**Commentaire du correcteur.** Le calcul est court, la conclusion est la question. Deux pièges
: chauffer les réactifs en excès (il n'y en a pas, les proportions sont stœchiométriques et la réaction
quantitative — seul $Si_{3}N_{4}$ est présent en fin de transformation), et oublier de confronter $T_{f}$ aux
deux températures de fusion données, qui ne figurent au formulaire que pour cela.

**Question 35**

**Stratégie.** La prise de masse mesurée est celle de l'azote fixé ; la masse de silicium consommée
s'en déduit par la stœchiométrie. Il reste à relier $W_{Si}^{0}$ à $W^{0}$ par le titre massique du tableau de
composition.
**Rédaction.** Soit $\xi$ l'avancement (en mol) de $3Si(s) + 2N_{2}(g) = Si_{3}N_{4}(s)$ à l'instant $t$.
• Masse de silicium consommée : $3\xi$ moles de $Si$ ont disparu, soit $\Delta W_{Si} = 3\xi M_{Si}$.
• Prise de masse de l'échantillon : le solide ne perd rien et gagne l'azote fixé, $4\xi$ moles d'atomes $N$
; le gaz n'apportant aucun autre changement de masse (énoncé), $\Delta W = W - W^{0} = 4\xi M_{N}$.
• Masse initiale de silicium : la poudre titre $68,56 \%$ en masse de $Si$, donc $W_{Si}^{0} = 0,6856W^{0}$.

Par définition du taux de nitruration :

$\alpha = \frac{\Delta W_{Si}}{W^{0}} = \frac{3\xi M_{Si}}{0,6856W^{0}} = \frac{3M_{Si}}{4M_{N} \times 0,6856} \cdot \frac{4\xi M_{N}}{W^{0}} = \beta \frac{\Delta W}{W^{0}},$

$Si$

$\beta = \frac{3M_{Si}}{4M_{N} \times 0,6856} = \frac{3 \times 28,1}{4 \times 14,0 \times 0,6856} = 2,20$

$\beta$ est bien sans dimension. Vérification d'ordre de grandeur : à $\alpha = 1$ (nitruration complète),
$\Delta W/W^{0} = 1/2,20 = 0,455$, soit une prise de masse de $45 \%$ — cohérent, puisque $Si_{3}N_{4}$ pèse

$140,3/84,3 = 1,66$ fois le silicium dont il est issu, et que le silicium ne représente que $68,6 \%$ de
l'échantillon : $0,6856 \times 0,66 = 0,45$. $\square$

**Commentaire du correcteur.** Deux conversions se superposent et il faut les séparer : la
stœchiométrie ( $3Si$ pour $4N$) et l'impureté de la poudre ( $68,56 \%$). Oublier la seconde donne
$\beta = 1,51$ ; oublier que la balance ne « voit » que l'azote fixé (et non la masse de $Si_{3}N_{4}$ formé) donne
un facteur faux. Les treize autres colonnes du tableau de composition sont un distracteur : seule la
première sert.

**Question 36**

**Rédaction.** La figure 11-a) montre qu'à $1500 \circ C$ le taux de nitruration plafonne vers $40 \%$, en deçà
des $60 \%$ atteints à $1350$ et $1400 \circ C$ : monter en température finit par dégrader le rendement. Deux
phénomènes peuvent en être responsables.

**(1) Un facteur thermodynamique : la réaction est exot** $h_{\circ}$ **ermique.** D'après la Q33, $\Delta_{r}H^{\circ} =$
$-828 kJ \cdot mol^{-1} < 0$. La loi de van 't Hoff, $\frac{dlnK^{\circ}}{dT} = \frac{\Delta_{r}H}{RT^{2}} < 0$, montre que $K^{\circ}$ décroît quand

$T$ augmente : la formation du nitrure est de moins en moins favorisée, et le nitrure tend à se
décomposer en $Si$ et $N_{2}$ (d'autant que $\Delta_{r}S^{\circ} < 0$ : le terme $-T\Delta_{r}S^{\circ}$ devient dominant et positif
à haute température).

**(2) Un facteur cinétique : la fusion du silicium.** $T_{fus}(Si) = 1414 \circ C$, valeur comprise entre
les températures de la figure. À $1500 \circ C$ la poudre est fondue : les grains coalescent en gouttes,
la surface spécifique de contact solide-gaz s'effondre, et le silicium liquide mouille et recouvre
les grains d'une couche continue de nitrure dense qui passive la surface et bloque la diffusion du
diazote vers le cœur non converti. La réaction, limitée par la diffusion à travers cette couche,
s'arrête avant conversion complète.

(1) van 't Hoff : la réaction est exothermique, $K^{\circ}$ décroît quand $T$ croît ;
(2) fusion du Si à $1414 \circ C$ : perte de surface spécifique et passivation.

$\square$

**Commentaire du correcteur.** La question demande deux phénomènes, donc deux paragraphes
; et l'énoncé fournit exactement les deux données qui les portent ( $\Delta_{r}H^{\circ} < 0$ au tableau, $T_{fus}(Si) =$
$1414 \circ C$ au formulaire). Citer $T_{fus}$ sans remarquer qu'elle tombe entre $1400$ et $1500 \circ C$, c'est passer
à côté de l'argument. Attention enfin à ne pas confondre « la vitesse diminue » (faux : les courbes
montent plus vite au début à $1500 \circ C$) et « le taux final diminue » (vrai).

**Question 37**

**Stratégie.** Un ordre $0$ signifie une vitesse indépendante des concentrations, donc constante ;
l'avancement croît linéairement, et la Q35 relie linéairement $\alpha$ à l'avancement.
**Rédaction.** La vitesse molaire de réaction est $v = \frac{d\xi}{dt}$ ; une loi d'ordre $0$ signifie qu'elle ne

dépend d'aucune concentration :

$\frac{d\xi}{dt} = k ($ constante à $T$ fixée$) =\Rightarrow \xi(t) = k t (\xi(0) = 0).$

Or (Q35) $\alpha = \frac{3M_{Si} \xi}{W^{0}}$, d'où

$Si$

$\alpha(t) = \frac{3M_{Si}}{W^{0}} k t = \frac{3M_{Si}}{0,6856W^{0}} k t$

$Si$

$\alpha$ croît linéairement avec le temps, de pente $a(T) = 3M_{Si}k(T)/W_{Si}^{0}$, ce que confirme la figure 11-b)
: les trois séries de points y sont alignées et passent par l'origine. $k$ s'exprime ici en $mol \cdot min^{-1}$. $\square$

**Remarque.** La vitesse volumique usuelle $v = \frac{1}{V} \frac{d\xi}{dt}$ n'a pas de sens ici : le système est un lit de
poudre solide traversé par un gaz, sans volume réactionnel défini. C'est pourquoi l'énoncé précise «
en considérant la vitesse molaire de réaction ».

**Commentaire du correcteur.** La subtilité est le choix de la définition de la vitesse, que
l'énoncé impose entre parenthèses ; il faut la citer et la justifier, sous peine d'obtenir une constante
$k$ dont l'unité ne veut rien dire. Le contrôle est immédiat : $\alpha$ est sans dimension, $3M_{Si}kt/W_{Si}^{0}$ aussi.

**Question 38**

**Rédaction.** La loi d'Arrhenius décrit la dépendance en température de la constante de vitesse
d'une réaction :

$k(T) = A exp\bigl(-\frac{E_{a}}{RT}\bigr)$ ou, sous forme différentielle, $\frac{dlnk}{dT} = \frac{E_{a}}{RT^{2}}$

avec :
• $k$ : constante de vitesse de la réaction à la température $T$ ; son unité dépend de l'ordre — ici,
avec la vitesse molaire d'une réaction d'ordre $0$, $[k] = mol \cdot s^{-1}$ (ou $mol \cdot min^{-1}$) ;
• $A$ : facteur préexponentiel (ou facteur de fréquence), constante positive indépendante de $T$, de
même unité que $k$ ; c'est la valeur limite de $k$ à très haute température ;
• $E_{a}$ : énergie d'activation, en $J \cdot mol^{-1}$ (souvent $kJ \cdot mol^{-1}$) ; positive, elle mesure la barrière
énergétique à franchir et donc la sensibilité de la réaction à la température ;
• $R = 8,314 J \cdot K^{-1} \cdot mol^{-1}$ : constante des gaz parfaits ;
• $T$ : température thermodynamique, en $K$ — jamais en $\circ C$.

La forme logarithmique $lnk = lnA - \frac{E_{a}}{R} \cdot \frac{1}{T}$ est celle qu'on exploite : $lnk$ est affine en $1/T$. $\square$

**Commentaire du correcteur.** « Définir clairement les grandeurs et préciser leurs unités » est
une consigne littérale : une liste, pas une formule seule. Le point le plus souvent manqué est l'unité
de $A$, qui n'est pas universelle mais recopie celle de $k$, elle-même fixée par l'ordre de la réaction.

**Question 39**

**Stratégie.** La figure 11-b) donne, pour trois températures, des droites passant par l'origine : leurs
pentes $a(T)$ donnent $k(T)$ par la Q37. On porte ensuite $lnk$ en fonction de $1/T$ : la pente vaut
$-E_{a}/R$ et l'ordonnée à l'origine $lnA$.

**Rédaction.** Lecture des pentes. Les trois séries de la figure 11-b) sont alignées et issues de
l'origine ; en relevant le dernier point de chaque série ( $t = 30 min$) :

$\alpha(30 min) = 13,8 \% (1300 \circ C), 20,7 \% (1350 \circ C), 25,2 \% (1400 \circ C),$

d'où les pentes $a = \alpha/t$ en $\% \cdot min^{-1}$ : $0,460$ ; $0,694$ ; $0,840$.
$0 0$
Passage à $k$. D'après la Q37, $k = \frac{W_{Si}}{3M_{Si}} a$ avec $W_{Si} = 0,6856 \times 834 = 571,8 g$ et $3M_{Si} =$

$84,3 g \cdot mol^{-1}$, soit $k = 6,78 \times 10^{-2} a_{[\%/min]}$ en $mol \cdot min^{-1}$.

$\circ 4 -1 -1$
$\frac{T ( C) T (K) 10 /T (K ) k (mol\cdot min ) lnk}{1300 1573 6,357 3,12 \times 10^{-2} -3,47}$

$1350 1623 6,161 4,71 \times 10^{-2} -3,06$
$1400 1673 5,977 5,70 \times 10^{-2} -2,87$

Régression. La régression linéaire de $lnk$ en fonction de $1/T$ sur ces trois points donne une pente
$-E_{a}/R = -1,59 \times 10^{4} K$ et une ordonnée à l'origine $lnA = 6,7$ :

$E_{a} = 1,59 \times 10^{4} \times 8,314 \simeq 1,3 \times 10^{2} kJ \cdot mol^{-1} A \simeq 8 \times 10^{2} mol \cdot min^{-1} \simeq 13 mol \cdot s^{-1}$

Fiabilité. Trois points, sur une plage de $1/T$ de $6 \%$ seulement : l'incertitude est grande, et elle
e $8$ s $6$ t $k$ d $J$ is $\cdot$ sy $m$ m $olé_{-}$ t $r_{1}$ iq(u $1$ e $3$. $50$ Le $\rightarrow$ s p $1$ e $4$ n $0$ t $0$ es) c:allc'ourldéeres ddee pgrroacnhdeeuenr, p $1$ r $0o_{2}$ ch $k$ e $J$ d $\cdot$ o $m$ n $o$ n $le_{-}n_{1}$ t, $E$ e $s_{a}$ t $=$ so $1$ li $7$ d $5$ e,( $1$ m $3$ a $0$ i $0$ s $\rightarrow$ le $1$ ch $35$ iff $0$ r)epdueiss

dizaines ne l'est pas. Quant à $A$, il résulte d'une extrapolation de $1/T = 6\times10^{-4}$ jusqu'à $1/T = 0$ :
une erreur de $10 \%$ sur $E_{a}$ y déplace $lnA$ de $\pm1$, soit un facteur $3$ sur $A$. Seul son ordre de grandeur
a un sens. Enfin, la dispersion elle-même a une cause physique plausible : à $1400 \circ C$ on approche
de la fusion du silicium (Q36) et la loi d'ordre $0$ commence à se dégrader — la série des losanges
s'infléchit d'ailleurs légèrement au-delà de $20 min$. $\square$

$-_{1}\bigr) p_{ln}^{p}e^{o}n_{k}^{i}t^{n}e_{=}^{ts}=_{6,}^{ex}-_{7}^{p}E_{-}^{ér}a_{1}^{i}/_{,}^{m}R_{59 \times 10^{4}/T}^{entaux}$

$ni$
$m -3$
$\cdot$
$l$
$o$
$m$
$/$
$\bigl(knl -3.5$

$5.9 6 6.1 6.2 6.3 6.4$
$10^{4}/T$ ( $K^{-1}$)

Figure 8: Droite d'Arrhenius construite sur les trois pentes de la figure 11-b). La plage de $1/T$ étant
étroite, la pente est mieux déterminée que l'ordonnée à l'origine.

p $a$ e $\rightarrow$ nt **C** e $k$ **o** $a$ **m** d $\rightarrow$ o **m** nn **e** ceo **n** n **t** us **a** nt **i** a **r** $A$ n **e** tef **d** a $k$ **u** ux( **c** ad **o** v' **r** euc **r** n **e** l **c** af **t** ac **e** co **u** tne **r** uv**.** err $1$ Lsi $5$ aonecthdaueînnleae uQcno3im7té)pl $\rightarrow$ ièntceorérdgroerciettsesêi,otrmneê $l$ v $n$ mi $k$ seibcslioen $E$ t:re,lel $1$ cu$/$ tiu $T$, rr.eeSsgtareuatjpuehrsitqle'ué(teuapn $\rightarrow$ ee

$a$
constante multiplicative se translate dans $lnA$ et ne change pas la pente) — le signaler est honnête,
l'ignorer ne l'est pas. Deux pièges numériques : convertir les $\circ C$ en kelvins, et ne pas confondre la
pente $-E_{a}/R$ avec $-E_{a}$.

**II — Formation de dioxyde de silicium sur un circuit imprimé**

**Question 40**

**Rédaction.** Avec le dioxygène :

$Si(s) + O_{2}(g) = SiO_{2}(s)$

Avec la vapeur d'eau — l'énoncé signale un dégagement gazeux, qui ne peut être que du dihydrogène
:
$\frac{Si(s) + 2H_{2}O(g) = SiO_{2}(s) + 2H_{2}(g)}{de chaque côté).}$

(bilan vérifié : $1$ Si, $2$ O, $4$ H
Pourquoi « oxydant ». On établit les nombres d'oxydation. Dans le silicium métal, $n.o.(Si) = 0$
; dans $SiO_{2}$, l'oxygène étant à $-II$, $n.o.(Si) = +IV$. Le silicium perd donc quatre électrons dans les
deux réactions : il est oxydé, ce qui impose que son partenaire soit l'oxydant du couple, c'est-à-dire
l'espèce qui capte ces électrons. Vérification pour chacun :

• $O_{2}$ : l'oxygène passe de $0$ (corps simple) à $-II$ dans $SiO_{2}$ : il gagne des électrons, il est réduit —
c'est bien un oxydant, couple $O_{2}/O^{2-}$ ;
• $H_{2}O$ : l'hydrogène passe de $+I$ dans $H_{2}O$ à $0$ dans $H_{2}$ : il est réduit — l'eau est donc l'oxydant,
couple $H_{2}O/H_{2}$. (L'oxygène de l'eau, lui, reste à $-II$ : il n'est pas acteur du transfert, il ne fait
que suivre le silicium dans l'oxyde.)

Dans les deux cas $Si$ passe de $0$ à $+ IV : O_{2}$ et $H_{2}O$ jouent le rôle d'oxydant
$\square$

**Commentaire du correcteur.** La justification passe obligatoirement par les nombres
d'oxydation : dire « $O_{2}$ est un oxydant, c'est bien connu » ne répond pas, et surtout n'explique
pas le cas de l'eau, où c'est l'hydrogène et non l'oxygène qui est réduit. Le dégagement gazeux
mentionné par l'énoncé est l'indice décisif : sans $H_{2}$ au second membre, l'équation ne s'équilibre
pas.

**Question 41**

**Rédaction.** $J_{g} = h_{g}(C_{g} - C_{s})$, où $J_{g}$ est un flux molaire surfacique, en $mol \cdot m^{-2} \cdot s^{-1}$, et $C$ une
concentration molaire volumique, en $mol \cdot m^{-3}$. Donc

$[h_{g}] = \frac{mol \cdot m^{-2} \cdot s^{-1}}{mol \cdot m^{-3}}, h_{g}$ s'exprime en $m \cdot s^{-1}$

C'est homogène à une vitesse : $h_{g}$ s'interprète comme la vitesse de transfert de l'oxydant vers la
surface. On peut le vérifier sur l'étape 2, où $D/x$ a bien la même dimension ( $m^{2} \cdot s^{-1}$ divisé par $m$),
ainsi que $k_{i}$ à l'étape 3. $\square$

**Question 42**

**Stratégie.** Un volume de $SiO_{2}$ contient $\rho/M$ moles de $SiO_{2}$ par unité de volume ; la stœchiométrie
des réactions de la Q40 donne le nombre de moles d'oxydant par mole de $SiO_{2}$.
**Rédaction.** Densité molaire de l'oxyde. $M(SiO_{2}) = 28,1 + 2 \times 16,0 = 60,1 g \cdot mol^{-1}$ et $\rho_{SiO2} =$
$2,20 g \cdot cm^{-3}$ (cf. la remarque liminaire sur l'unité de l'énoncé) :

$n_{SiO2} = \frac{\rho}{M} = \frac{2,20}{60,1} = 3,66 \times 10^{-2} mol \cdot cm^{-3} = 3,66 \times 10^{4} mol \cdot m^{-3}$

(soit un volume molaire de $27,3 cm^{3} \cdot mol^{-1}$, plausible pour un solide).

Stœchiométrie. D'après la Q40, il faut $1 mol$ de $O_{2}$ ou $2 mol$ de $H_{2}O$ par mole de $SiO_{2}$ formée :

$N_{v}(O_{2}) = \frac{\rho}{M} = 3,66 \times 10^{4} mol \cdot m^{-3}, N_{v}(H_{2}O) = \frac{2\rho}{M} = 7,32 \times 10^{4} mol \cdot m^{-3}$

Pour $1 cm^{3}$ de $SiO_{2}$ :

$n(O_{2}) = 3,66 \times 10^{-2} mol (2,20 \times 10^{22}$ molécules$), n(H_{2}O) = 7,32 \times 10^{-2} mol$

$\square$

**Commentaire du correcteur.** Le facteur $2$ entre les deux oxydants est tout l'enjeu de la
question : il vient de la stœchiométrie de la Q40 et pas d'ailleurs. Deux pièges : la coquille
d'unité de l'énoncé sur $\rho_{SiO2}$, qui doit être relevée et corrigée (sinon $N_{v}$ est mille fois trop petit
Leta $Vc^{m}$ on $=$ sta $2$ n $7$ te $md^{3}$' $\cdot$ A $m$ vo $o$ g $l^{-}$ a $d^{1}$,rocenq'eusitefsoturunniegaqzu)e;peotulralacodnevrenrisèiroenc $c$ o $m$ n $v^{-}e^{3}$ rs $\rightarrow$ ion $m,^{-}$ e $n^{3}$,nqoumi bvareutde $10m^{6}$ oeltécnuolnes. $10^{3}$.

**Question 43**

**Stratégie.** Le régime quasi-stationnaire impose que l'oxydant ne s'accumule nulle part : les trois
flux successifs sont égaux. On en tire $J$ en fonction de $x$, puis on écrit que la croissance de l'oxyde
consomme ce flux, ce qui donne une équation différentielle à variables séparées.
**Rédaction.** Uniformité du flux. Le régime est quasi-stationnaire et les concentrations $C_{g}$, $C_{s}$,
$C_{i}$ sont constantes : dans la couche d'oxyde, aucune espèce ne s'accumule et il n'y a ni source ni
puits de matière (l'oxydant ne réagit qu'à l'interface $Si/SiO_{2}$). Sur un système compris entre deux
plans parallèles à la surface, la conservation de la matière impose donc que le flux molaire surfacique
entrant égale le flux sortant ; la géométrie étant plane et unidirectionnelle (sections identiques), le
flux surfacique lui-même est uniforme :

$J_{g} = J_{d} = J_{r} \equiv J$

Élimination de $C_{s}$ et $C_{i}$. En écrivant les trois relations sous la forme « différence de concentration
$= J\times$ résistance » :
$C_{g} - C_{s} = \frac{J}{h_{g}}, C_{s} - C_{i} = \frac{J x}{D}, C_{i} = \frac{J}{k_{i}}.$

En sommant (les concentrations intermédiaires se télescopent) :

$C_{g} = J \bigl(\frac{1}{h_{g}} + \frac{x}{D} + \frac{1}{k_{i}}\bigr) =\Rightarrow J = \frac{C_{g}}{+ +}_{\frac{1}{h_{g}} \frac{1}{k_{i}} \frac{x}{D}}.$

(Les trois étapes se comportent comme trois résistances en série, exactement comme des résistances
thermiques.)
Croissance de la couche. Par définition de $N_{v}$, former une épaisseur $dx$ sur une aire unité
consomme $N_{v} dx$ moles d'oxydant, apportées par le flux $J$ pendant $dt$ :

$N_{v} \frac{dx}{dt} = J =\Rightarrow N_{v} \bigl(\frac{1}{h_{g}} + \frac{1}{k_{i}} + \frac{x}{D}\bigr)dx = C_{g} dt.$

Intégration de $0$ à $t$, avec $x(0) = x_{0}$ :

$N_{v} \bigl[\bigl(\frac{1}{h_{g}} + \frac{1}{k_{i}}\bigr)(x - x_{0}) + \frac{x - x_{0}}{2D}^{2 2}\bigr] = C_{g} t.$

En multipliant par $2D/N_{v}$ et en regroupant :

$x^{2} + 2D \bigl(\frac{1}{h_{g}} + \frac{1}{k_{i}}\bigr)x = \frac{2DC_{g}}{N_{v}} t + \Bigl(x_{0}^{2} + Ax_{0}\Bigr),$

$\{ \}_{A}\{ \} \{ \}_{B}\{ \}$

soit exactement $x^{2}(t) + Ax(t) = B (t + \tau)$ avec

$A = 2D \bigl(\frac{1}{h_{g}} + \frac{1}{k_{i}}\bigr), B = \frac{2DC_{g}}{N_{v}}, \tau = \frac{x_{0} + Ax_{0}}{B}^{2}$

$\tau$ est le temps qu'il aurait fallu, en partant d'une épaisseur nulle, pour former la couche initiale $x_{0}$ :
il décale l'origine des temps. Contrôle d'homogénéité : $A$ est une longueur, $B$ une longueur au carré
par unité de temps ( $m^{2} \cdot s^{-1}$), $A^{2}/B$ un temps. $\square$

**Commentaire du correcteur.** L'« analogie des résistances en série » est la clé : elle évite
trois substitutions successives et rend le résultat lisible. Trois pièges. Le premier est de justifier
l'uniformité du flux par le seul régime permanent, sans dire que l'oxydant ne réagit qu'à l'interface :
s'il était consommé en volume, le flux ne serait pas uniforme. Le deuxième est d'oublier la condition
initiale $x_{0}$, sans laquelle $\tau$ n'existe pas. Le troisième est le facteur $2$ de $B$ : il vient de l'intégration
de $xdx$, et une erreur ici fausse tout le régime parabolique de la Q44.

**Question 44**

**Stratégie.** Résoudre l'équation du second degré en retenant la racine positive, puis développer la
racine carrée dans les deux limites indiquées.
la ra **R** c **é** in **d** e **a** p **c** o **ti** s **o** it **n** iv**.** e $xa^{2} +$ un $A$ s $x$ en$-$ s $B$ ph $(t$ y $+$ siq $\tau$ u$)$ e $=$: $0$ admet pour racines $x = \frac{1}{2}\bigl(-A\pm\sqrt{A^{2} + 4B(t + \tau)}\bigr)$ ; seule

$x(t) = \frac{A}{2} \Bigl[\surd1 + \frac{4B(t + \tau)}{A^{2}} - 1\Bigr]$

$2 2 \sqrt{1 + u}$
Temps courts ( $t + \tau \ll A /4B$, donc $u \equiv 4B(t + \tau)/A \ll 1$). Le développement limité $=$
$1 + u/2 + O(u^{2})$ donne

$x(t) \simeq \frac{A}{2} \cdot \frac{u}{2} = \frac{B}{A}(t + \tau) = \frac{C_{g}}{N_{v}} \cdot \frac{1}{+} (t + \tau).$
$\frac{1}{h_{g}} \frac{1}{k_{i}}$

régime linéaire : $x \simeq \frac{B}{A}(t + \tau)$

La couche est mince, sa résistance diffusive $x/D$ est négligeable devant $1/h_{g} + 1/k_{i}$ : la croissance
est limitée par l'apport en phase gazeuse et par la réaction d'interface, tous deux indépendants de
$x$ — d'où une vitesse constante.
$2 \sqrt{u}\surd$
Temps longs ( $t + \tau \gg A /4B$, donc $u \gg 1$). Alors $1 + u \simeq$ et

$\sqrt{u} \sqrt{B(t + \tau)} \surd$
$x(t) \simeq \frac{A}{2} = = \frac{2DC_{g}}{N_{v}}(t + \tau).$

$\sqrt{B(t + \tau)}$
régime parabolique : $x \simeq$

La couche est épaisse, $x/D$ domine : la croissance es $\surd$ t limitée par la diffusion de l'oxydant à travers
l'oxyde déjà formé, et elle ralentit — $x$ croît comme $t$, $dx/dt \propto 1/x$. C'est le régime dans lequel la
couche s'auto-limite, ce qui est précisément la propriété recherchée pour une couche de protection.
$\square$

$4 x_{(t)} e_{xa2ct}$
$t + \tau \sim A /4B$
**asymptote linéaire** $x \simeq (B/A)$
$3 a_{symptote} p_{arabolique} x \simeq \surd\frac{(t + \tau)}{B(t + \tau)}$

$A/$
$x 2$
$2$

$1$

$0$
$0 2 4 6 8 10 12 14 16$
$4B(t + \tau)/A^{2}$

Figure 9: Croissance de la couche d'oxyde en variables réduites : linéaire aux temps courts (limitation
par la réaction d'interface), parabolique aux temps longs (limitation par la diffusion à travers
l'oxyde).

**Commentaire du correcteur.** Les deux régimes doivent être nommés (linéaire, parabolique)
et interprétés (quelle étape limite) : le calcul seul ne répond qu'à la moitié de la question. Piège
de tracé : les deux asymptotes doivent se couper au voisinage du temps de transition $A^{2}/4B$, et la
courbe exacte rester sous les deux — ce que montre le graphe ci-dessus.

**Question 45**

**Stratégie.** Deux temps caractéristiques : celui de la diffusion à travers la couche ( $\tau_{D} \sim x^{2}/D$)
et celui de son épaississement ( $\tau_{c} \sim x/x\dot$). Le régime quasi-stationnaire suppose que le profil de
concentration s'établit « instantanément » devant le mouvement de l'interface.
**Rédaction.** Temps de diffusion (étape 2). Sur une épaisseur $x$ et avec le coefficient $D$, l'échelle
de temps de mise en régime du profil de concentration est

$\tau_{D} \sim \frac{x^{2}}{D}.$

Temps de croissance. La couche s'épaissit à la vitesse $x\dot = J/N_{v}$, donc

$\tau_{c} = \frac{x}{x\dot} = \frac{xN_{v}}{J} = \frac{xN_{v}}{C_{g}} \bigl(\frac{1}{h_{g}} + \frac{1}{k_{i}} + \frac{x}{D}\bigr) \geqslant \frac{N_{v}}{C_{g}} \cdot \frac{x^{2}}{D} = \frac{N_{v}}{C_{g}} \tau_{D}.$

Comparaison. Le rapport des deux temps est donc, au mieux,

$\frac{\tau_{c}}{\tau_{D}} \geqslant \frac{N_{v}}{C_{g}}$

et vaut exactement $N_{v}/C_{g}$ dans le régime parabolique (temps longs), le plus défavorable.
L'approximation quasi-stationnaire — le profil de concentration a le temps de s'établir avant que
l'interface n'ait bougé — exige $\tau_{D} \ll \tau_{c}$, c'est-à-dire

$C_{g} \ll N_{v}$

Interprétation et vérification. La condition est très largement satisfaite en pratique : $N_{v} = 3,7 \times$
$10^{4} mol \cdot m^{-3}$ (Q42), alors que l'oxydant est un gaz — sous $1 bar$ à $1000 \circ C$, la loi des gaz parfaits
donne $C_{g} = P/RT = 10^{5}/(8,314\times1273) = 9,5 mol \cdot m^{-3}$. Le rapport $N_{v}/C_{g} \simeq 4\times10^{3}$ : le profil de
concentration s'établit quatre mille fois plus vite que la couche ne s'épaissit. Physiquement, l'oxyde
condensé stocke bien plus d'oxydant par unité de volume que le gaz n'en contient : il faut vider un
très grand volume de gaz pour faire croître un petit volume d'oxyde, ce qui rend la croissance lente
devant la diffusion. $\square$

**Commentaire du correcteur.** La question attend une comparaison chiffrée en symboles, pas
une affirmation : il faut construire les deux temps, en faire le rapport, et en déduire un critère
portant sur des grandeurs de l'énoncé. Le piège est de comparer $\tau_{D}$ au temps total de l'expérience
plutôt qu'au temps caractéristique de déplacement de l'interface : c'est ce dernier qui gouverne la
validité du régime quasi-stationnaire, car c'est le mouvement de l'interface qui rend le problème
instationnaire.

**Bilan.** Les $45$ questions du sujet sont traitées. Trois résultats structurent la copie : $\alpha = ln2 V^{-1}$
(Q1), qui est la constante de tout le clavier et que le couple $(R,R^{\prime})$ réalise à $0,1 \%$ près (Q3) ;
$\eta = tanh(m\ell)/(m\ell)$ (Q30), qui vaut $0,98$ pour l'ailette imposée parce que $m\ell = 0,23 \ll 1$ (Q31)
; et la loi $x^{2} + Ax = B(t + \tau)$ (Q43), dont les deux régimes asymptotiques opposent la limitation
par l'interface à la limitation par la diffusion (Q44). Le fil rouge annoncé en tête se referme sur la
partie C : la même exponentielle qui, en partie A, transforme un volt en une octave transforme ici
cinquante degrés en un facteur deux sur la vitesse de nitruration.
