# Corrigé — Épreuve de Physique

Concours ATS, session 2026 — filière ATS

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le contenu du programme de la filière et sur les pièges
intrinsèques de la question posée, jamais sur une statistique, une remarque ou un pourcentage de
réussite émanant d'un jury.

**Thème et fil directeur.** Le sujet, intitulé Métrologie des masses, suit la chaîne complète qui
relie une masse à mesurer aux grandeurs électriques et temporelles que l'on sait mesurer avec la
meilleure exactitude, depuis la redéfinition du kilogramme de 2019. La partie I recense les deux effets
systématiques qui parasitent la comparaison de deux étalons dans l'air — la poussée d'Archimède et
le gradient de pesanteur — et les chiffre pour décider lesquels corriger : c'est une partie de statique des
fluides et de gravitation, très courte, presque entièrement numérique. La partie II construit la balance
de Kibble : un rail de Laplace utilisé successivement en mode statique (force de Laplace équilibrant
le poids) puis en mode dynamique (induction dans le même circuit), le produit $aB_{0}$, impossible
à mesurer directement, s'éliminant entre les deux modes pour donner $m = Iu_{R}/(gv_{0})$; c'est de
l'électromagnétisme en régime quasi-stationnaire, dans sa version la plus canonique. La partie III,
de très loin la plus longue (questions 12 à 37), construit la balance électrostatique des petites masses :
éfolerccteroensttaretiqaurme adtuurpelsaentisnofinnéicertitduurecéonnedrgenétsiaqtueeur $F\vec$ pl $=$ a $n_{\frac{d}{dz}}$ (t $\bigl(h_{\frac{1}{2}}$ é $C$ or $U$ è $m_{2}\bigr)$ e $\vec{e}$ d,epGuiasudsse,uxtromisétzhoondeess, dceapmaceistuér)e,
$e z$
de capacité — charge d'un circuit $RC$ confrontée à l'expérience (modèle enrichi par la résistance
d'entrée de l'oscilloscope, régression linéaire, incertitudes) et étude en régime sinusoïdal forcé —
avant la pesée elle-même. La partie IV mesure enfin le $g$ dont toutes les balances précédentes ont
besoin, par chute libre d'un aimant devant deux bobines, avec un traitement complet de l'incertitude
par tirage aléatoire (Monte-Carlo) et deux courts scripts Python à compléter. Le fil directeur est
donc unique : toute pesée est une comparaison, et sa qualité se juge à l'aune des incertitudes — d'où
la présence de la notion d'écart normalisé dès la page de données.

**Carte stratégique.** L'énoncé annonce lui-même que les quatre parties sont indépendantes, « tout
comme le sont, dans une certaine mesure, les sous-parties ». Cela ouvre un vrai choix d'ordre de
traitement :
— **Commencer par la partie II** (questions 7 à 11, cinq questions) : c'est la partie la plus courte
et la plus rentable de l'épreuve, un rail de Laplace en deux modes, sans aucune application
numérique. Elle se traite en une vingtaine de minutes et sécurise des points.
— **Enchaîner sur III.1** (questions 12 à 20) : électrostatique de cours pure (symétries, Gauss,
condensateur plan), avec deux schémas explicitement demandés (questions 14 et, plus loin, 8 et
41). Les questions 18 à 20 sont un peu plus fines mais restent guidées.
— **Puis la partie I** (questions 1 à 6), très courte, mais dont les applications numériques doivent
être menées sans calculatrice : réserver un peu de brouillon pour les ordres de grandeur ( $\pi \simeq 3,14$,
$1/1,6\pi \simeq 0,2$).
— **Puis la partie IV** (questions 38 à 46) : la mécanique y est immédiate (chute libre), et les
questions 43 à 46 sont des questions d'informatique et de métrologie qui rapportent vite. Ne pas
la laisser de côté par manque de temps : c'est l'erreur de gestion la plus coûteuse ici.

— **Garder pour la fin III.2** (questions 21 à 35) : c'est le bloc le plus long et le plus technique. Les questions 21 à 23 et 31 à 34 sont classiques; les questions 24 à 30 (confrontation
modèle/expérience, résistance d'entrée de l'oscilloscope, résistance de sortie du générateur, incertitudes) et la question 29, explicitement signalée « résolution de problème », sont les plus
coûteuses de toute l'épreuve.
— **D** pe **é** s **p** ée **en** fi **d** na **a** l **n** e) **c**, **e** $1$ **s** $7$ **ré** $\rightarrow$ **ell** $2$ **e** $0$ **s**, ( $2$ p $1$ e–u $23$ no $\rightarrow$ mb $2$ r $4$ e–u $3$ s $0$ e,s) $31$:– $2304\rightarrow\rightarrow3365$ (,la $40$ fo $\rightarrow$ rm $4$ u $4$ le. éTnoeurtgéletiqruesetedepelautfoêrtcreesaetrttaàqulaé

isolément; en particulier, une question de calcul ratée n'interdit pas la suivante si l'on prend soin
de réécrire le résultat admis.
— **Trois schémas sont explicitement exigés** (questions 8, 14 et 41) et un relevé graphique l'est
trois fois (questions 23, 28 et 42) : ces questions sont rapides et souvent bâclées; les soigner est
le meilleur rapport points/temps du sujet.

**Données reprises de l'énoncé.** $M = 29 g \cdot mol^{-1}$, $R = 8,3 J \cdot mol^{-1} \cdot K^{-1}$, $g = 9,8 m \cdot s^{-2}$,
$R_{T} = 6400 km$, $\epsilon_{0} = 8,9 \times 10^{-12} F \cdot m^{-1}$, et l'écart normalisé entre deux mesures

$E_{N} = \frac{\vert x_{1} - x_{2}\vert}{u(x_{1})^{2} + u(x_{2})^{2}},$
$\surd$

dont on rappelle le critère d'usage : $E_{N} < 2$ vaut compatibilité des deux mesures, $E_{N} > 2$ signale
un désaccord à expliquer. L'usage de la calculatrice est interdit : toutes les applications numériques
ci-dessous sont conduites à la main, en valeur approchée, comme le demande l'énoncé.
## Partie I — Comparaison de masses

L'étalon primaire est un cylindre en alliage platine-iridium, de hauteur $h = 4$ cm et de rayon
$R_{0} = 2$ cm, de masse $m \simeq 1$ kg connue à $u(m) = 20 \mu$ g près.

$2R_{0} = 4$ cm

$m \simeq 1$ kg $h = 4$ cm

Étalon primaire Pt-Ir : $V = \pi R_{0}^{2}h \simeq 50 cm^{3}$

**Question 1**

**Stratégie.** Le volume d'un cylindre est $V = \pi R_{0}^{2}h$; la masse volumique est $\rho = m/V$ . Toute la
difficulté est numérique : il faut mener le calcul sans calculatrice, en gardant $\pi$ symbolique jusqu'au
bout.
**Rédaction.** L'étalon est un cylindre plein de rayon $R_{0}$ et de hauteur $h$, donc de volume $V =$
$\pi R_{0}^{2}h$. Sa masse volumique vaut
$\rho = \frac{m}{V} = \frac{m}{\pi R^{2}h}.$

$0$
Application numérique avec $m = 1,000$ kg, $R_{0} = 2 \times 10^{-2}$ m et $h = 4 \times 10^{-2}$ m :

$V = \pi (2 \times 10^{-2})^{2} \times 4 \times 10^{-2} = \pi \times 4 \times 10^{-4} \times 4 \times 10^{-2} = 1,6\pi \times 10^{-5} \simeq 5,0 \times 10^{-5} m^{3},$

soit $V \simeq 50 cm^{3}$ (une bonne moitié de verre à moutarde), puis

$\rho = \frac{1}{5,0 \times 10^{-5}} = 2,0 \times 10^{4} kg \cdot m^{-3}.$

$\rho = \frac{m}{\pi R^{2}h} \simeq 2,0 \times 10^{4} kg \cdot m^{-3} = 20 g \cdot cm^{-3}$

$0$
$\square$

**Commentaire du correcteur.** Trois écueils. (i) Confondre rayon et diamètre : le sujet donne
$R_{0} = 2$ cm, donc un cylindre de $4$ cm de diamètre et de $4$ cm de haut; utiliser $R_{0} = 4$ cm divise $\rho$ par
quatre. (ii) Rendre un résultat en $g \cdot cm^{-3}$ sans le dire, ou pire mélanger les unités dans le calcul :
convertir d'abord tout en unités SI est le seul réflexe sûr. (iii) Afficher dix chiffres significatifs :
sans calculatrice, et avec des dimensions données comme « environ », deux chiffres significatifs sont
le maximum défendable. Une copie complète ajoute un commentaire de vraisemblance : la valeur
tabulée de l'alliage Pt-Ir à $10\%$ d'iridium est $21,5 g \cdot cm^{-3}$ ; l'écart de quelques pour cent vient
précisément du « environ » de l'énoncé sur $h$ et $R_{0}$. Retenir l'ordre de grandeur : cet alliage est
environ deux fois et demie plus dense que l'acier inoxydable ( $\simeq 8 g \cdot cm^{-3}$), ce qui sera le point clé
de la question 4.

**Question 2**

**Stratégie.** Écrire la loi des gaz parfaits sous la forme « masse volumique », en introduisant la
masse molaire pour passer du nombre de moles à la masse.
**Rédaction.** Soit un volume $V$ d'air, de pression $p$ et de température $T$, contenant $n$ moles. Le
modèle du gaz parfait donne $pV = nRT$. La masse de ce volume d'air est $m_{air} = nM$ où $M$ est la
masse molaire de l'air. D'où

$\rho_{air} = \frac{m_{air}}{V} = \frac{nM}{V} = \frac{M}{V} \cdot \frac{pV}{RT},$ soit $\rho_{air} = \frac{pM}{RT}$

$\square$

Vérification numérique rapide, à $p = 1,0 \times 10^{5}$ Pa et $T = 293$ K :

$\rho_{air} = \frac{10^{5} \times 29 \times 10^{-3}}{8,3 \times 293} = \frac{2,9 \times 10^{3}}{2,43 \times 10^{3}} \simeq 1,2 kg \cdot m^{-3},$

compatible avec la valeur $\rho_{air} \simeq 1 kg \cdot m^{-3}$ que l'énoncé demande d'utiliser dans la suite.

**Commentaire du correcteur.** L'erreur quasi systématique est d'oublier de convertir la masse
molaire : $M = 29 g \cdot mol^{-1} = 29\times10^{-3} kg \cdot mol^{-1}$. Un facteur $1000$ sur $\rho_{air}$ se propage ensuite dans
les questions 3 et 4 et rend le raisonnement de la question 4 absurde (une poussée d'Archimède de
$50$ g sur un étalon de $1$ kg). Une bonne copie contrôle systématiquement son résultat : l'air, c'est
$\sim 1 kg \cdot m^{-3}$, à retenir comme un fait. Deuxième point de méthode : l'énoncé demande $\rho_{air}$ « en
fonction de $p$, $T$ et des données parmi celles de début d'énoncé » — il ne faut donc laisser dans le
résultat que $M$ et $R$, et surtout pas le volume ou le nombre de moles, qui sont des intermédiaires de
calcul.

**Question 3**

**Stratégie.** Le théorème d'Archimède : la poussée est égale au poids du fluide déplacé, donc
$\Pi = \rho_{air}V_{imm} g$, avec ici $V_{imm} = V$ , le volume de l'étalon calculé à la question 1.
**Rédaction.** L'étalon étant complètement immergé dans l'air, le volume de fluide déplacé est le
volume total $V = \pi R_{0}^{2}h$ de l'étalon. La poussée d'Archimède est verticale, dirigée vers le haut, et
d'intensité
$\Pi = \rho_{air} V g = \rho_{air} \pi R_{0}^{2}hg.$

Numériquement, avec $\rho_{air} \simeq 1 kg \cdot m^{-3}$, $V \simeq 5,0 \times 10^{-5} m^{3}$ et $g = 9,8 m \cdot s^{-2}$ :

$\Pi \simeq 1 \times 5,0 \times 10^{-5} \times 9,8 \simeq 4,9 \times 10^{-4} N.$

$\Pi = \rho_{air} \pi R_{0}^{2}hg \simeq 5 \times 10^{-4} N$

$\square$

Il est éclairant de traduire immédiatement cette force en « masse équivalente » : $\Pi/g = \rho_{air}V \simeq$
$5 \times 10^{-5}$ kg, soit $50$ mg.

**Commentaire du correcteur.** Le piège n'est pas dans la formule mais dans le volume : c'est
le volume de l'objet, pas un volume d'air arbitraire, et l'énoncé précise « complètement immergé »
pour lever toute ambiguïté. Deux réflexes distinguent une réponse complète : préciser la direction
de la poussée (verticale ascendante, ce qui décidera du signe à la question 4) et convertir la force en
masse équivalente, puisque tout le sujet raisonne en masses. Écrire $\Pi \simeq 5\times10^{-4}$ N sans commentaire
laisse le lecteur sans échelle; écrire « soit l'équivalent de $50$ mg, à comparer à l'incertitude de $10 \mu$ g
du comparateur » anticipe la question suivante et montre que l'on a compris l'enjeu.

**Question 4**

**Stratégie.** Écrire l'équilibre de l'étalon sur le plateau : la balance mesure la force qu'il exerce
sur le plateau, c'est-à-dire $mg - \Pi$ et non $mg$. Comparer ensuite l'écart de masse ainsi introduit à
l'incertitude-type annoncée du comparateur ( $1$ à $10 \mu$ g).
**Rédaction.** Dans l'air, l'étalon posé sur le plateau est soumis à son poids $m\vec{g}$ (vers le bas), à la
poussée d'Archimède $\Pi\vec$ (vers le haut, intensité $\rho_{air}V g$) et à la réaction $N\vec$ du plateau. À l'équilibre,

$N = mg - \Pi = mg - \rho_{air}V g = \bigl(m - \rho_{air}V \bigr)g.$

Or la balance, étalonnée pour afficher $N/g$, indique donc la masse apparente

$m_{aff=} m - \rho a_{irV}< m .$.

La masse affichée est donc inférieure à $1$ kg, de la quantité

$\delta m = \rho_{air}V \simeq 1 \times 5,0 \times 10^{-5} = 5,0 \times 10^{-5} kg = 50 mg.$

$m_{aff=} m - \rho a_{irV}\simeq 1 k g- 5 0m g$ g

Faut-il en tenir compte dans un comparateur? L'incertitude-type visée par un comparateur est
comprise entre $1$ et $10 \mu$ g. Or

$\frac{\delta m}{u(m)} \sim \frac{5 \times 10^{-5} kg}{10^{-8} kg} = 5 \times 10^{3},$

soit un effet systématique mille à cinquante mille fois plus grand que l'incertitude recherchée : sa
prise en compte est absolument indispensable. On pourrait objecter qu'un comparateur ne mesure
qu'une différence de masses, et que la poussée se compenserait entre les deux étalons comparés :
c'est vrai seulement s'ils ont le même volume. Deux étalons de $1$ kg, l'un en Pt-Ir ( $\rho \simeq 20 g \cdot cm^{-3}$,
$V \simeq 50 cm^{3}$), l'autre en inox ( $\rho \simeq 8 g \cdot cm^{-3}$, $V \simeq 125 cm^{3}$), ont des volumes dans un rapport $2,5$,
d'où une différence de poussée

$\rho_{air} \Delta V \simeq 1 \times (125 - 50) \times 10^{-6} = 7,5 \times 10^{-5} kg \simeq 75 mg,$

elle aussi gigantesque devant le microgramme. $\square$

**Commentaire du correcteur.** Trois niveaux de réponse. Le premier, insuffisant, se contente
d'« inférieure, à cause de la poussée d'Archimède ». Le deuxième chiffre l'écart ( $50$ mg). Le troisième

— le seul complet, et c'est ce que l'énoncé réclame en écrivant « on attend une justification » —
compare l'écart à l'incertitude visée, ce qui est la seule façon de répondre à « est-il nécessaire ». Le
piège fin est celui de la compensation : beaucoup de candidats concluent trop vite que la poussée «
s'annule dans une comparaison ». Elle ne s'annule que pour des volumes égaux; c'est même la raison
pour laquelle la métrologie des masses impose de connaître le volume de chaque étalon (et donc de
mesurer sa masse volumique) et de ramener toutes les pesées à la « masse conventionnelle » définie
dans l'air de référence. Signalons enfin l'erreur de signe : la poussée allège, elle ne peut pas faire lire
davantage.

**Question 5**

**Stratégie.** $F(r) = mgR_{T}^{2}/r^{2}$ ; il s'agit d'un développement limité à l'ordre 1 en $a/R_{T} \ll 1$ de
$F(R_{T} + a)$, à partir de $(1 + x)^{-2} \simeq 1 - 2x$.
**Rédaction.** On a $F(R_{T}) = mgR_{T}^{2}/R_{T}^{2} = mg$ et

$F(R_{T} + a) = \frac{mgR_{T}}{(R_{T} + a)^{2}}^{2} = \frac{mgR_{T}}{\bigl( \bigr)^{2}}_{2}^{2} = mg \bigl(1 + \frac{a}{R_{T}}\bigr)^{-2} .$

$R_{T} 1 + \frac{a}{R_{T}}$

Comme $a \ll R_{T}$, le développement limité au premier ordre $(1 + x)^{-2} = 1 - 2x + o(x)$ donne

$F(R_{T} + a) \simeq mg \bigl(1 - \frac{2a}{R_{T}}\bigr).$

Par différence,
$F(R_{T}) - F(R_{T} + a) \simeq mg - mg + \frac{2mga}{R_{T}},$

$F(R_{T}) - F(R_{T} + a) \simeq \frac{2mga}{R_{T}} > 0$

$\square$

Le signe est cohérent avec l'intuition : plus on s'éloigne du centre de la Terre, plus la force de
gravitation est faible.
**Commentaire du correcteur.** La faute classique consiste à développer $1/(R_{T} + a)^{2}$ sans
factoriser d'abord $R_{T}^{2}$ : on ne développe jamais qu'en fonction d'une quantité sans dimension, ici
$x = a/R_{T}$, et c'est exactement ce que l'hypothèse $a \ll R_{T}$ autorise. Une deuxième maladresse,
moins grave mais fréquente, est de conserver l'ordre 2 « pour être plus précis » : l'énoncé demande
l'ordre 1, et le terme suivant, en $3(a/R_{T})^{2}$, est $10^{-9}$ fois plus petit. Enfin, une copie soignée écrit
explicitement que le résultat est positif et l'interprète : c'est ce qui permettra, à la question 6, de
savoir quel étalon est « avantagé ».

**Question 6**

**Stratégie.** Le seul point de réflexion est l'identification de $a$ : la formule s'applique au centre de
masse de chaque étalon. Pour un cylindre homogène posé sur le plateau, ce centre est à mi-hauteur.
On compare ensuite l'effet, converti en masse, à l'incertitude $1$– $10 \mu$ g du comparateur.
**Rédaction.** L'énoncé précise que $r$ est la distance du centre de la Terre au centre de masse de
l'objet. Les deux étalons sont posés sur le même plateau; leurs centres de masse sont à mi-hauteur,
soit
$z_{Pt} = \frac{h_{Pt}}{2} = \frac{4}{2} = 2,0 cm, z_{inox} = \frac{h_{inox}}{2} = \frac{6,4}{2} = 3,2 cm,$

d'où un écart de hauteur

$a = z_{inox} - z_{Pt} = 1,2 cm = 1,2 \times 10^{-2} m \ll R_{T}.$

La question 5 donne alors, pour $m = 1$ kg :

$\Delta F = \frac{2mga}{R_{T}} = \frac{2 \times 1 \times 9,8 \times 1,2 \times 10^{-2}}{6,4 \times 10^{6}} = \frac{0,235}{6,4 \times 10^{6}} \simeq 3,7 \times 10^{-8} N.$

$\Delta F = \frac{2mga}{R_{T}} \simeq 3,7 \times 10^{-8} N$

Converti en masse équivalente, cet écart vaut

$\delta m = \frac{\Delta F}{g} = m \frac{2a}{R_{T}} \simeq 1 \times \frac{2,4 \times 10^{-2}}{6,4 \times 10^{6}} \simeq 3,8 \times 10^{-9} kg = 3,8 \mu g.$

Faut-il en tenir compte? L'incertitude-type d'un comparateur est de $1$ à $10 \mu$ g : l'effet, $\simeq 4 \mu$ g,
est du même ordre de grandeur. Il s'agit donc d'un effet systématique parfaitement mesurable par
l'appareil, qu'il faut impérativement corriger, sous peine de biaiser toute comparaison entre un étalon
en platine-iridium et un étalon en inox de plusieurs microgrammes — soit bien plus que l'incertitude
annoncée. $\square$

Effet systématique Ordre de grandeur Rapport à $u(m) \sim 10 \mu$ g Conclusion
Archimède (Pt-Ir seul) $50$ mg $\sim 5 \times 10^{3}$ indispensable
Archimède (Pt-Ir / inox) $75$ mg $\sim 7 \times 10^{3}$ indispensable
Gradient de pesanteur ( $a = 1,2$ cm) $3,8 \mu$ g $\sim 0,4$ nécessaire

Les deux effets systématiques de la partie I, ramenés à une masse équivalente. Le premier domine de quatre
ordres de grandeur, mais le second reste au-dessus du seuil de détection du comparateur.

**Commentaire du correcteur.** Tout se joue sur la valeur de $a$. Prendre $a = 6,4 - 4 = 2,4$ cm
(différence des hauteurs, et non des centres de masse) double le résultat; prendre $a = 6,4$ cm le
triple. Le sujet a pris soin d'écrire « la distance entre le centre de la Terre et le centre de masse
de l'objet » : c'est un indice à exploiter, non une précision décorative. La seconde difficulté est la
conclusion. Contrairement à la question 4, où le verdict était massif, on est ici juste au niveau de
l'incertitude : la bonne réponse n'est ni « négligeable » ni « énorme », mais « du même ordre que
l'incertitude visée, donc à corriger ». Une copie qui écrit $3,7\times10^{-8}$ N puis conclut « c'est très petit,
donc négligeable » sans comparer à quoi que ce soit rate entièrement le point : en métrologie, « petit
» n'a de sens que rapporté à l'incertitude. Enfin, l'application numérique se mène très bien sans
calculatrice : $2 \times 9,8 \times 1,2 \times 10^{-2} \simeq 0,24$, puis $0,24/6,4 = 3,75 \times 10^{-2}$, et l'on place la puissance de
dix.
## Partie II — Balance de Kibble : pesée primaire à l'échelle du kilo-
## gramme

**Conventions de la partie.** On travaille dans la base $(\vec{e}_{x},\vec{e}_{y},\vec{e}_{z})$ de l'énoncé : $\vec{e}_{x}$ horizontal (le
long de la tige), $\vec{e}_{y}$ sortant de la feuille (porté par le champ magnétique, symbole $\odot$), $\vec{e}_{z}$ vertical
descendant. Cette base est directe : en effet $\vec{e}_{x} \wedge \vec{e}_{y} = \vec{e}_{z}$, ce que l'on vérifie en pointant les doigts
vers la droite ( $\vec{e}_{x}$) puis en les rabattant vers le lecteur ( $\vec{e}_{y}$), le pouce descendant. Toute la partie
repose sur ce point; le vérifier une fois pour toutes évite trois erreurs de signe.

**Question 7**

**Stratégie.** Appliquer la loi de Laplace $dF\vec = I d\vec\ell\wedge B\vec$ à la tige rectiligne de longueur $a$ parcourue
par le courant $I$ constant et plongée dans le champ uniforme $B\vec = B_{0}\vec{e}_{y}$. Le champ étant uniforme
et la tige rectiligne, l'intégration est immédiate.
**Rédaction.** Orientons le courant dans la tige selon $+\vec{e}_{x}$ (sens indiqué figure II.1). Un élément
de tige s'écrit $d\vec\ell = dx\vec{e}_{x}$ et subit

$dF\vec_{L} = I dx\vec{e}_{x} \wedge B_{0}\vec{e}_{y} = IB_{0} dx (\vec{e}_{x} \wedge \vec{e}_{y}) = IB_{0} dx \vec{e}_{z}.$

Le champ étant uniforme et $I$ constant le long de la tige, la résultante s'obtient en intégrant sur la
longueur $a$ de tige comprise entre les deux rails :

$F\vec_{L} = \int_{0}^{a} IB_{0} dx \vec{e}_{z} = IaB_{0}\vec{e}_{z}.$

$F\vec_{L} = I aB_{0}\vec{e}_{z}, \Vert F\vec_{L}\Vert = \vert I\vert aB_{0}$

$\square$

$a$ (écartement des rails)
$I$ rails fixes
tige
$y \vec F\vec_{L} = IaB_{0}\vec{e}_{z}$
$x B$

$z$

générateur de courant ( $I$ imposé)

**Commentaire du correcteur.** La formule $F\vec = I\vec\ell \wedge B\vec$ n'est licite que parce que le champ est
uniforme et le conducteur rectiligne : l'écrire directement sans le justifier est acceptable, mais partir
de l'élément $dF\vec$ est plus sûr et coûte deux lignes. L'erreur la plus fréquente est le produit vectoriel
$\vec{e}_{x} \wedge \vec{e}_{y}$ : avec un axe $z$ descendant, il vaut bien $+\vec{e}_{z}$, et non $-\vec{e}_{z}$ comme le suggérerait le réflexe
« $z$ vers le haut ». Le contrôle physique est immédiat : sur la figure II.1, la masse pend d'un côté
du fléau et la tige est de l'autre; pour équilibrer, la force de Laplace doit être descendante sur la
tige, c'est-à-dire selon $+\vec{e}_{z}$. Une copie qui trouve $-IaB_{0}\vec{e}_{z}$ et ne s'en émeut pas manque ce contrôle
gratuit. Enfin, il faut résister à la tentation d'écrire déjà $IaB_{0} = mg$ : l'énoncé le donne juste après,
sous la figure.

**Question 8**

**Stratégie.** La question demande un schéma et une convention. Il faut choisir librement un sens
d'orientation du circuit (donc du courant induit $I_{d}$), puis en déduire le vecteur normal par la règle
du tire-bouchon (main droite) : le couple (orientation du contour, normale) doit être direct.
**Rédaction.** On oriente arbitrairement le circuit dans le sens suivant : dans la tige, le courant
induit $I_{d}$ est compté positivement selon $+\vec{e}_{x}$ ; le contour est alors parcouru en descendant le long du
rail de droite, puis selon $-\vec{e}_{x}$ en bas (à travers $R$), puis en remontant le long du rail de gauche.

$\frac{a}{d}I > 0$ rails fixes

tige
$\vec{v} = v_{0}\vec{e}_{z}$
$y x B\vec = B_{0}\vec{e}_{y}$
$L(t) = L_{0} - v_{0}t$
$\vec{n} = -\vec{e}_{y}$ (rentrante)
$z$

$R$

Le contour orienté ci-dessus est parcouru, tel qu'on le voit sur la figure (avec $\vec{e}_{z}$ descendant, donc
la tige « en haut » du dessin), dans le sens horaire. La règle de la main droite associe alors à ce
contour une normale rentrante dans la feuille. Formellement, en notant $A(0,z)$, $B(a,z)$, $C(a,z + L)$
les sommets successifs du contour,
$\vec{n} \Vert -A-\rightarrow B \wedge -B-\rightarrow C = a\vec{e}_{x} \wedge L\vec{e}_{z} = aL(\vec{e}_{x} \wedge \vec{e}_{z}) = -aL\vec{e}_{y}.$

$I_{d}$ orienté selon $+ \vec{e}_{x}$ dans la tige $=\Rightarrow \vec{n} = -\vec{e}_{y}$

$\square$

**Commentaire du correcteur.** Question « facile » où beaucoup de points se perdent, pour deux
raisons. D'abord, l'énoncé dit « préciser l'orientation que vous choisissez » : tout choix est acceptable,
mais il doit être dessiné et tenu jusqu'à la question 10; changer implicitement de convention en cours
de route est la faute qui coûte le plus cher. Ensuite, la normale : elle n'est pas « choisie », elle est
déduite du sens de parcours par la règle de la main droite. Ici, l'axe $z$ descendant inverse l'intuition
habituelle ( $\vec{e}_{x} \wedge \vec{e}_{z} = -\vec{e}_{y}$, alors que le réflexe scolaire donne $\vec{e}_{x} \wedge \vec{e}_{y} = \vec{e}_{z}$). Enfin, un schéma de
concours doit porter : les deux rails, la tige, $R$, le sens de $I_{d}$, le vecteur $B\vec$ (symbole $\odot$), le vecteur
$\vec{v}$, la normale et le repère. Un schéma nu, sans flèches nommées, ne peut pas être noté.

**Question 9**

**Stratégie.** Calculer le flux de $B\vec$ à travers le circuit orienté, dont l'aire varie parce que la tige se
déplace, puis appliquer la loi de Faraday $e = -d\Phi/dt$. La constante $L_{0}$ disparaîtra à la dérivation :
c'est justement pourquoi l'énoncé autorise à l'introduire librement.
**Rédaction.** La tige est initialement en $z = 0$ et se déplace à $\vec{v} = v_{0}\vec{e}_{z}$ ; sa position à l'instant $t$
est donc $z(t) = v_{0}t$. Le bas du circuit (la résistance $R$) est fixe; la hauteur du circuit vaut ainsi

$L(t) = L_{0} - v_{0}t,$

et l'aire du circuit est $S(t) = aL(t)$. Le champ $B\vec = B_{0}\vec{e}_{y}$ étant uniforme, le flux à travers le circuit
orienté par $\vec{n} = -\vec{e}_{y}$ vaut

$\Phi(t) = B\vec \cdot \vec{n} S(t) = B_{0}\vec{e}_{y} \cdot (-\vec{e}_{y})a(L_{0} - v_{0}t) = -aB_{0} (L_{0} - v_{0}t).$

La loi de Faraday donne alors

$e = -\frac{d\Phi}{dt} = -\Bigl( - aB_{0} \times (-v_{0})\Bigr) = -aB_{0} v_{0}.$

$e = -aB_{0} v_{0}, \vert e\vert = aB_{0} v_{0}$
$\square$

Le signe négatif traduit simplement le fait que, avec l'orientation choisie à la question 8, le courant
induit circule dans la tige selon $-\vec{e}_{x}$. On le vérifie par la loi de Lenz : la force de Laplace subie par
ce courant induit vaut alors $I_{d}a(-\vec{e}_{x}) \wedge B_{0}\vec{e}_{y} = -\vert I_{d}\vert aB_{0}\vec{e}_{z}$, dirigée vers le haut, donc opposée au

mouvement descendant de la tige — l'induction freine la cause qui lui donne naissance, comme il se
doit.
**Commentaire du correcteur.** Deux méthodes sont légitimes : le flux (ci-dessus) ou le champ
électromoteur $E\vec_{m} = \vec{v}\wedge B\vec$, avec $e = \int_{tige}(\vec{v}\wedge B\vec)\cdot d\vec\ell$. La seconde donne, avec $\vec{v}\wedge B\vec = v_{0}B_{0}(\vec{e}_{z} \wedge\vec{e}_{y}) =$
$-v_{0}B_{0}\vec{e}_{x}$, la même valeur $e = -av_{0}B_{0}$ ; il est excellent de mentionner cette cohérence. Le piège de
signe est celui de la dérivée : $L(t) = L_{0} - v_{0}t$ décroît (la tige descend vers la résistance), et une
$\vert$ c $e$ o $\vert$ p $=$ ie $a$ q $B$ ui $v$ écr—it $L$ l' $($ é $t$ n$)$ o $=$ nc $L$ é$,_{0} +$ qu $vi_{0}$ d $t$ eombatinednet l $e$ e«sigennefoonpcptoiosén. dBeea $v$ u,co $a$ upets $B$'en »s,orst'eenntceonntdeonntenraantsasneusldemouetnet,
$0 0 0 0$
mais une copie qui justifie son signe par la loi de Lenz se distingue. Dernier point : $L_{0}$ ne doit pas
apparaître dans le résultat final, et c'est normal — une force électromotrice ne dépend que du taux
de variation du flux.

**Question 10**

**Stratégie.** Écrire la loi des mailles du circuit du mode dynamique, qui ne contient qu'une seule
résistance $R$ et la tige (siège de la f.é.m., de résistance négligée), pour relier $u_{R}$ à $e$, donc à $aB_{0}$.
**Rédaction.** En mode dynamique, le générateur est remplacé par la résistance $R$, et « toute
résistance autre que celle-ci » est négligée : le circuit se réduit donc à un générateur de f.é.m. $e$
(la tige) débitant dans $R$. La loi des mailles s'écrit $e = RI_{d}$, et la tension aux bornes de $R$ (en
convention récepteur) vaut $u_{R} = RI_{d} = e$. En valeur absolue,

$\vert u_{R}\vert = \vert e\vert = aB_{0} v_{0} =\Rightarrow aB_{0} = \frac{\vert u_{R}\vert}{v_{0}}$

$\square$

Le produit $aB_{0}$, inaccessible à la mesure directe (il faudrait connaître l'écartement des rails et
le champ avec une exactitude relative de $10^{-8}$), est ainsi ramené au rapport de deux grandeurs
mesurables avec une très grande exactitude : une tension et une vitesse.
**Commentaire du correcteur.** La question paraît triviale, et elle l'est — à condition d'avoir
compris pourquoi on la pose. Le point de physique, et il vaut d'être écrit dans la copie, est que la
mesure de $u_{R}$ à vitesse $v_{0}$ connue remplace l'étalonnage : c'est là toute l'idée de Kibble. Le piège
technique est de traîner la résistance interne de la tige ou des rails : l'énoncé la néglige explicitement,
il n'y a donc pas de diviseur de tension. Le piège de rédaction est de conserver un signe $-$ dans un
résultat que l'on va ensuite injecter dans une masse : $a$, $B_{0}$, $v_{0}$ et $m$ sont des grandeurs positives, il
faut donc raisonner en valeurs absolues et le dire.

**Question 11**

**Stratégie.** Le mode statique donne $mg = IaB_{0}$ ; le mode dynamique donne $aB_{0} = u_{R}/v_{0}$. Il
suffit d'éliminer $aB_{0}$ entre les deux, ce qui est tout le principe de la balance.
**Rédaction.** En mode statique, l'équilibre du fléau impose (énoncé, sous la figure II.1)

$\Vert F\vec_{L}\Vert = mg$ avec $\Vert F\vec_{L}\Vert = I aB_{0} =\Rightarrow mg = I aB_{0}.$

En reportant $aB_{0} = u_{R}/v_{0}$ obtenu en mode dynamique :

$mg = I \frac{u_{R}}{v_{0}} =\Rightarrow m = \frac{I u_{R}}{g v_{0}}$

$\square$

Cette relation admet une lecture énergétique remarquable, qui explique la robustesse du dispositif :
en la réécrivant $mg v_{0} = u_{R} I$, on reconnaît à gauche la puissance mécanique du poids lors du

déplacement à la vitesse $v_{0}$, à droite la puissance électrique dissipée. La balance de Kibble égale
donc un watt mécanique à un watt électrique — d'où son autre nom de balance du watt. Les quatre
grandeurs du membre de droite se mesurent sans aucune masse de référence : $I$ et $u_{R}$ par les effets
Josephson et Hall quantique, $v_{0}$ par interférométrie laser, $g$ par gravimétrie absolue (c'est l'objet de
la partie IV).
**Commentaire du correcteur.** La question est le point de convergence de la partie; elle ne coûte
que deux lignes, à condition d'avoir noté que $I$ et $u_{R}$ ne sont pas mesurés dans la même expérience —
le sujet insiste : « $I$ en phase statique, $v_{0}$ et $u_{R}$ en phase dynamique ». Une copie qui écrit $u_{R} = RI$
(en confondant les deux modes) obtient une formule qui contient $R$ et perd tout l'intérêt du montage.
L'erreur d'homogénéité se détecte instantanément : $[u_{R}I/(gv_{0})] = W/(m \cdot s^{-2} \cdot m \cdot s^{-1}) = kg$. Enfin,
la remarque énergétique $mgv_{0} = u_{R}I$ n'est pas exigée, mais c'est exactement le genre de commentaire
physique qui distingue une copie de tête : elle montre que l'on a compris que la balance ne « pèse »
pas, elle compare deux puissances.
## Partie III — Balance électrostatique : pesées primaires à l'échelle du
## milligramme

**III.1 — Étude du condensateur plan**

**Question 12**

**Stratégie.** Méthode canonique en trois temps : invariances (elles réduisent les variables dont
dépend le champ), puis symétries (elles donnent la direction), puis seulement ensuite le théorème de
Gauss. On raisonne sur la distribution de charges, jamais sur le champ.
**Rédaction.** La distribution est un plan infini $(z = 0)$ uniformément chargé de densité surfacique
$\sigma$.
Invariances. La distribution est invariante par toute translation parallèle au plan, c'est-à-dire
selon $\vec{e}_{x}$ et selon $\vec{e}_{y}$. Le champ ne peut donc dépendre ni de $x$ ni de $y$ :

$E\vec(M) = E\vec(z).$

Symétries. Soit $M$ un point quelconque de coordonnée $z$. Le plan $\Pi_{1} = (M,\vec{e}_{x},\vec{e}_{z})$ contient $M$ et
laisse la distribution invariante : c'est un plan de symétrie. Il en va de même du plan $\Pi_{2} = (M,\vec{e}_{y},\vec{e}_{z})$.
Le champ électrostatique, vrai vecteur (polaire), appartient à tout plan de symétrie passant par le
point considéré : il appartient donc à $\Pi_{1} \cap \Pi_{2} = (M,\vec{e}_{z})$.

$E\vec(M) = E(z)\vec{e}_{z} :$ champ dirigé selon $\vec{e}_{z},$ ne dépendant que de $z$

$\square$

**Commentaire du correcteur.** L'erreur de méthode la plus répandue consiste à annoncer la
direction « par symétrie » sans exhiber les deux plans dont on prend l'intersection : un seul plan de
symétrie ne donne qu'un plan, pas une droite. Deuxième point, souvent oublié : dire que le champ
appartient au plan de symétrie et passant par $M$ — un plan de symétrie qui ne contient pas $M$ ne
dit rien sur $E\vec(M)$. Troisième point : ne pas confondre plan de symétrie (le champ y est contenu)
et plan d'antisymétrie (le champ y est orthogonal); ici le plan $z = 0$ est un plan de symétrie de la
distribution, et l'on en tirera la relation de la question 13, pas la direction. Enfin, l'énoncé demande
« les variables cartésiennes dont il dépend » : répondre « il ne dépend que de $z$ » est indispensable,
et c'est le fruit des invariances, non des symétries.

**Question 13**

**Stratégie.** Utiliser le plan $z = 0$ lui-même, qui est plan de symétrie de la distribution : le champ
au point image se déduit du champ au point source par la symétrie correspondante.
**Rédaction.** Soit $M(x,y,z)$ et $M^{\prime}(x,y,-z)$ son symétrique par rapport au plan chargé $z = 0$.
Ce plan est un plan de symétrie de la distribution de charges (la densité $\sigma$ est uniforme et le plan est
confondu avec lui-même). Le champ électrostatique se transforme donc, pour un plan de symétrie
$\Pi$, selon
$E\vec(M^{\prime}) = sym_{\Pi}\bigl(E\vec(M)\bigr).$

Or $E\vec(M) = E(z)\vec{e}_{z}$ d'après la question 12, et la symétrie par rapport au plan $z = 0$ change $\vec{e}_{z}$ en
$-\vec{e}_{z}$ (composante normale au plan). Il vient donc

$E\vec(-z) = E(z)(-\vec{e}_{z}) = -E\vec(z)$ soit $E(-z) = -E(z).$

$E\vec(-z) = -E\vec(z) : E$ est une fonction impaire de $z$

$\square$

Conséquence directe, utile plus loin : $E(0) = -E(0)$ donc le champ serait nul dans le plan, ce qui
n'est vrai qu'au sens de la moyenne — le champ y est en réalité discontinu (voir la question 15).
**Commentaire du correcteur.** La démonstration doit s'appuyer sur la symétrie de la distribution, pas sur le résultat de la question 15 (« $E = \sigma/2\epsilon_{0}$ d'un côté et $-\sigma/2\epsilon_{0}$ de l'autre, donc c'est
impair ») : ce serait un raisonnement circulaire, puisque le calcul de Gauss de la question 15 utilise
précisément cette imparité pour affirmer que les flux sortants des deux faces du cylindre sont égaux.
C'est le sens de l'ordre choisi par l'énoncé : 12 (direction et variable), 13 (parité), 14 (surface de
Gauss), 15 (calcul). Une copie qui inverse cet ordre perd le fil logique même si elle trouve le bon
résultat.

**Question 14**

**Stratégie.** La surface de Gauss doit être fermée, et choisie de sorte que le champ soit, sur
chaque portion, soit orthogonal à la surface avec une norme constante, soit tangent (flux nul). Ici :
un cylindre d'axe $\vec{e}_{z}$, de section $S_{c}$, fermé par deux disques placés symétriquement en $+z$ et $-z$.

**Rédaction.** On choisit pour surface de Gauss un cylindre droit d'axe parallèle à $\vec{e}_{z}$, de section
droite $S_{c}$, dont les deux bases sont les disques d'altitudes $+z$ et $-z$ ; il est donc « à cheval » sur le
plan chargé et symétrique par rapport à lui.

$E\vec(z) = E(z)\vec{e}_{z}$
$z$
$dS\vec$

$M \sigma$

$O$
$dS\vec \perp E\vec$
section $S_{c}$, hauteur $2z$
$dS\vec$
$E\vec(-z) = -E\vec(z)$

Justification du choix : sur la surface latérale, $E\vec = E(z)\vec{e}_{z}$ est tangent à la surface (la normale y est
radiale, orthogonale à $\vec{e}_{z}$), donc le flux latéral est nul; sur chaque base, $E\vec$ est normal à la surface et
de norme uniforme (puisque $E$ ne dépend que de $z$, constant sur un disque d'altitude fixée). $\square$

**Commentaire du correcteur.** L'énoncé demande explicitement le schéma « sur votre copie
» : une réponse purement textuelle ne peut pas être créditée pleinement. Le schéma doit porter le
plan chargé, le point $M$ en $z > 0$, le cylindre fermé, la normale sortante sur chaque face et l'axe $z$.
Deux fautes classiques : prendre une sphère (le champ n'y est ni normal ni de norme constante, le
calcul est impossible), ou prendre un cylindre non symétrique, entre $z = 0$ et $z = z_{M}$ — c'est licite
mais il faut alors savoir que la charge intérieure est $\sigma S_{c}$ en entier et que le flux à travers la base
située dans le plan demande une discussion. Le cylindre symétrique est le choix rentable : il rend les
deux flux de base égaux grâce à la question 13.

**Question 15**

**Stratégie.** Appliquer le théorème de Gauss à la surface fermée précédente, en utilisant l'imparité
de $E$ pour ajouter les deux flux de base.
**Rédaction.** Notons $\Sigma$ la surface fermée construite à la question 14 (le cylindre symétrique). Le
flux de $E\vec$ à travers $\Sigma$ se décompose en trois termes :

$\int_{\Sigma}\int E\vec \cdot dS\vec = E\{ (\}z\{)S\}_{c}+\bigl(\{ - E(\}-\{ z)\bigr)S\}_{c}+ \{\}0\{\} .$

base $+z$ base $-z$ latéral

Sur la base inférieure, la normale sortante est $-\vec{e}_{z}$ et le champ vaut $E(-z)\vec{e}_{z}$, d'où la contribution
$-E(-z)S_{c}$. Avec $E(-z) = -E(z)$ (question 13), les deux bases contribuent identiquement :

$\int_{\Sigma}\int E\vec \cdot dS\vec = 2E(z)S_{c}.$

La charge intérieure est celle portée par la portion de plan découpée par le cylindre, soit $Q_{int} = \sigma S_{c}$.
Le théorème de Gauss $\int_{\Sigma}\int E\vec \cdot dS\vec = Q_{int}/\epsilon_{0}$ donne

$2E(z)S_{c} = \frac{\sigma S_{c}}{\epsilon_{0}} =\Rightarrow E(z) = \frac{\sigma}{2\epsilon_{0}} (z > 0),$

et par imparité $E(z) = -\sigma/(2\epsilon_{0})$ pour $z < 0$. Finalement :

$E\vec(M) = \frac{\sigma}{2\epsilon_{0}} \vec{e}_{z} (z > 0), E\vec(M) = -\frac{\sigma}{2\epsilon_{0}} \vec{e}_{z} (z < 0)$

$\square$

Deux propriétés à souligner : le champ est uniforme de chaque côté (il ne décroît pas avec la distance,
conséquence du caractère infini du plan), et il subit à la traversée du plan une discontinuité $\sigma/\epsilon_{0}$
selon la normale, conformément à la relation de passage générale.
**Commentaire du correcteur.** Le facteur $2$ est le seul enjeu de la question, et il se perd de
deux façons opposées : oublier que la surface fermée a deux bases (on trouve $\sigma/\epsilon_{0}$), ou compter deux
fois la charge intérieure. Le contrôle est dimensionnel et physique : $\sigma/\epsilon_{0}$ est le champ à l'intérieur
d'un condensateur, $\sigma/2\epsilon_{0}$ celui d'un plan seul, et c'est bien l'addition des deux plans qui redonnera
$\sigma/\epsilon_{0}$ à la question 16. Autre exigence : écrire la réponse « pour tout point $M$ », c'est-à-dire donner
les deux demi-espaces, comme le demande l'énoncé — une copie qui s'arrête à $z > 0$ est incomplète.

**Question 16**

**Stratégie.** Le théorème de superposition : le champ des deux plans est la somme des champs
de chacun, connus par la question 15 (attention aux signes : le plan $z = 0$ porte $-\sigma$, le plan $z = d$
porte $+\sigma$). On distingue les trois zones $z < 0$, $0 < z < d$, $z > d$.

**Rédaction.** Le plan $z = 0$, de densité $-\sigma$, crée

$E\vec_{1}(M) = -\frac{\sigma}{2\epsilon_{0}} sgn(z)\vec{e}_{z},$

et le plan $z = d$, de densité $+\sigma$, crée

$E\vec_{2}(M) = +\frac{\sigma}{2\epsilon_{0}} sgn(z - d)\vec{e}_{z}.$

Par superposition, $E\vec = E\vec_{1} + E\vec_{2}$ :
— Zone 1, $z < 0$ (au-dessus des deux plans) : $E\vec = +\frac{\sigma}{2\epsilon0}\vec{e}_{z} - \frac{\sigma}{2\epsilon0}\vec{e}_{z} = \vec0$.
— Zone 2, $0 < z < d$ (entre les armatures) : $E\vec = -\frac{\sigma}{2\epsilon0}\vec{e}_{z} - \frac{\sigma}{2\epsilon0}\vec{e}_{z} = -\frac{\sigma}{\epsilon_{0}}\vec{e}_{z}$.

— Zone 3, $z > d$ (au-delà) : $E\vec = -\frac{\sigma}{2\epsilon0}\vec{e} + \frac{\sigma}{2\epsilon0}\vec{e} = \vec0$.
$\frac{z z}{E\vec = \vec0 (z < 0 et z > d), E\vec = - \vec e (0 < z < d)}$
$\frac{\sigma}{\epsilon_{0}} z$

$\square$

$E\vec = \vec0$
$z = 0 -\sigma$

**axe descendant** $E\vec = -\frac{\sigma}{\epsilon_{0}}\vec{e}z$

$z = d +\sigma$
$E\vec = \vec0$
$z$

**Commentaire du correcteur.** Le seul obstacle est le signe, et l'énoncé le rend volontairement
piquant : c'est le plan du haut ( $z = 0$) qui porte $-\sigma$. Le champ entre les armatures est donc dirigé
selon $-\vec{e}_{z}$, c'est-à-dire du plan $+\sigma$ vers le plan $-\sigma$ — ce qui est la règle générale (le champ va des
charges positives vers les charges négatives), et fournit un contrôle immédiat. Il faut aussi énoncer
le principe utilisé (« superposition », qui découle de la linéarité de l'équation de Maxwell-Gauss) et
traiter les trois zones explicitement : l'énoncé le demande. Enfin, ne pas s'étonner du champ nul à
l'extérieur : c'est une propriété du condensateur plan infini, et c'est justement son défaut de validité
qui expliquera la question 37.

**Question 17**

$C =$ **S** $Q$ **tr**$/$ **a** $U$ **té** a **g** v **i** e **e** c**.** $Q$ Rellaierch $U$ arg $=$ e d $V$ e $(d$ l'$)$ ar$-$ m $V$ at $($ u $0$ r$)$ eaeun c $z$ h $=$ am $d$ p. par $E\vec = --g-ra\rightarrow dV$ , puis appliquer la définition

**Rédaction.** Entre les armatures, $E\vec = -\frac{\sigma}{\epsilon0}\vec{e}_{z}$ et $E\vec = -\frac{dV}{dz}\vec{e}_{z}$, d'où

$\frac{dV}{dz} = \frac{\sigma}{\epsilon_{0}} =\Rightarrow U = V (d) - V (0) = \int_{0}^{d} \frac{dV}{dz} dz = \frac{\sigma d}{\epsilon_{0}}.$

La charge portée par l'armature située en $z = d$ vaut $Q = \sigma S$. La capacité définie par $CU = Q$
s'écrit donc
$C = \frac{Q}{U} = \frac{\sigma S}{\sigma d/\epsilon_{0}},$ soit $C = \frac{\epsilon_{0}S}{d}$

$\square$

Contrôle : $C > 0$, comme il se doit; la capacité croît avec la surface en regard et diminue quand on
écarte les armatures — c'est cette dépendance en $1/d$ qui rend la force de la question 20 utilisable
comme instrument de pesée.
**Commentaire du correcteur.** Deux erreurs de signe se compensent souvent par chance :
opurobplireermleen$-$ t edtev $E\vec$ éri $=$ fier$-$ à$-g-ra$ l $\rightarrow$ a $dV$ finetqusee t $U$ rometp $Q$ er ssounrtledesigmnêemdeuscighnaemp—. Icl'evsatutcemqieuuixgamraennetirtle $C$ ca $>$ lcu $0$ l.

Autre point : l'énoncé définit $Q$ comme « la charge portée par le plan situé en $z = d$ »; prendre
l'autre armature donne $C < 0$, résultat absurde qu'il faut savoir détecter. Enfin, il est bon de vérifier
l'homogénéité : $[\epsilon_{0}] = F \cdot m^{-1}$, donc $\epsilon_{0}S/d$ est bien en farads. Avec $S \simeq$ quelques $cm^{2}$ et $d \simeq 70 \mu$ m,
on retrouve les quelques dizaines de picofarads de la figure III.12 : c'est ce contrôle que l'on réutilisera
à la question 37.

**Question 18**

**Stratégie.** La force sur un élément de surface chargé est $dF\vec = dq E\vec_{ext}$, où $E\vec_{ext}$ est le champ
créé par tout ce qui n'est pas l'élément lui-même — ici, le champ de la plaque du haut, donné par
l'énoncé.
**Rédaction.** L'élément de surface $dS$ entourant $M$, situé sur la plaque du bas (de densité $+\sigma$),
porte la charge
$dq = \sigma dS.$
Il est plongé dans le champ créé par la plaque du haut, admis par l'énoncé : $E\vec_{haut}(M) = -\frac{\sigma}{2\epsilon_{0}}\vec{e}_{z}$.

La force électrostatique élémentaire subie est donc

$dF\vec = dq E\vec_{haut}(M) = \sigma dS \times \bigl(-\frac{\sigma}{2\epsilon_{0}}\vec{e}_{z}\bigr),$

$dF\vec = -\frac{\sigma^{2}}{2\epsilon_{0}} dS \vec{e}_{z}$

$\square$

Cette force est dirigée selon $-\vec{e}_{z}$, c'est-à-dire vers le haut (l'axe $z$ est descendant) : l'élément de la
plaque du bas est attiré vers la plaque du haut.
**Commentaire du correcteur.** Le piège conceptuel, et il est majeur, est d'utiliser le champ
total $-\sigma/\epsilon_{0}\vec{e}_{z}$ au lieu du champ créé par l'autre plaque : on obtiendrait une force deux fois trop
grande. Une charge ne subit pas son propre champ; c'est pourquoi l'énoncé prend soin d'admettre
l'expression de $E\vec_{haut}$ seule. Second piège, plus discret : la densité de la plaque du bas est $+\sigma$ (c'est
celle en $z = d$), donc $dq = +\sigma dS$ ; utiliser $-\sigma$ inverse le sens de la force et conduit, à la question 19,
à conclure à une répulsion — ce qui contredirait le fonctionnement même de la balance.

**Question 19**

**Stratégie.** Intégrer $dF\vec$ sur toute la plaque du bas; le champ étant uniforme et $\sigma$ aussi, l'inté-
gration se réduit à multiplier par l'aire $S$.
**Rédaction.** La densité $\sigma$ est uniforme et le champ $E\vec_{haut}$ ne dépend pas de la position de $M$ sur
la plaque du bas. Donc

$F\vec_{e} = \int_{plaque}\int dF\vec = -\frac{\sigma^{2}}{2\epsilon_{0}}\vec{e}_{z} \int_{plaque}\int dS = -\frac{\sigma^{2}S}{2\epsilon_{0}} \vec{e}_{z}.$

$F\vec_{e} = -\frac{\sigma^{2}S}{2\epsilon_{0}} \vec{e}_{z}$

Comme $\sigma^{2}S/(2\epsilon_{0}) > 0$, la force est portée par $-\vec{e}_{z}$ : elle est dirigée de la plaque du bas vers la plaque
du haut. La force est donc attractive, ce qui était prévisible puisque les deux armatures portent des
charges opposées ( $+\sigma$ et $-\sigma$). $\square$

**Commentaire du correcteur.** La question comporte deux demandes; oublier de répondre à «
attractive ou répulsive? » coûte des points faciles. Le point remarquable, qu'une bonne copie signale,
est que la force est indépendante de la distance $d$ à charge $\sigma$ fixée — c'est cohérent avec un champ
uniforme entre les armatures. À tension fixée, en revanche, $\sigma = \epsilon_{0}U/z$ dépend de $z$ et la force varie
en $1/z^{2}$ : c'est exactement le contenu de la question 20, et c'est le régime dans lequel fonctionne la
balance (l'énoncé précise « la tension $U$ est maintenue constante »). Confondre ces deux régimes est
l'erreur conceptuelle la plus coûteuse de la sous-partie.

**Question 20**

ques **S** t **t** io **r** n **at** 1 **é** 9 **g**, **ie** p**.** uiEsxcparlcimuleerr $\sigma$ indenépfeonndcatmiomn ednet $U\frac{d}{dz}$ e $\bigl($ t $\frac{1}{2}zC($ v $z$ ia$)UQ^{2}\bigr)=$ à $UC($ c $z$ o$)$ n $U$ s,tarneptoerttecrondsatnastelrel'réégsaullittaét. de la

**Rédaction.** La distance entre les plaques est désormais notée $z$, et $C(z) = \epsilon_{0}S/z$. La charge de
la plaque du bas vaut $Q = \sigma S$ et, par définition de la capacité, $Q = C(z)U$, d'où

$\sigma = \frac{Q}{S} = \frac{C(z)U}{S} = \frac{\epsilon_{0}U}{z}.$

En reportant dans le résultat de la question 19 :

$F\vec_{e} = -\frac{\sigma^{2}S}{2\epsilon_{0}}\vec{e}_{z} = -\frac{S}{2\epsilon_{0}} \bigl(\frac{\epsilon_{0}U}{z}\bigr)^{2}\vec{e}_{z} = -\frac{\epsilon_{0}SU}{2z^{2}}^{2} \vec{e}_{z}.$

Calculons par ailleurs, à $U$ constant,

$\frac{d}{dz} \bigl(\frac{1}{2}C(z)U^{2}\bigr) = \frac{U^{2}}{2} \frac{d}{dz}\bigl(\frac{\epsilon_{0}S}{z}\bigr) = \frac{U^{2}}{2} \times \bigl(-\frac{\epsilon_{0}S}{z^{2}}\bigr) = -\frac{\epsilon_{0}SU}{2z^{2}}^{2}.$

Les deux expressions coïncident, d'où

$F\vec_{e} = \frac{d}{dz} \bigl(\frac{1}{2}C(z)U^{2}\bigr)\vec{e}_{z} = -\frac{\epsilon_{0}SU}{2z^{2}}^{2} \vec{e}_{z}$

$\square$

L'expression $\frac{1}{2}CU^{2}$ est l'énergie emmagasinée dans le condensateur; la relation obtenue est donc
une relation force-énergie. On notera qu'à $U$ constant, la force est $+dW/dz$ et non $-dW/dz$ : le
générateur qui maintient $U$ fournit de l'énergie au système, et l'on montre que la force dérive de
l'enthalpie libre $-\frac{1}{2}CU^{2}$ et non de l'énergie du condensateur seule. C'est un point délicat, dont
l'énoncé fait l'économie en demandant simplement la vérification calculatoire.
**Commentaire du correcteur.** La question dit « montrer que » : le résultat est donné, ce qui
interdit tout bricolage. La seule rédaction acceptable calcule les deux membres séparément et conclut
à leur égalité. Le piège principal est de dériver $\frac{1}{2}CU^{2}$ en oubliant que $U$ est maintenue constante (si
l'on isolait le condensateur, ce serait $Q$ qui serait constante et le signe changerait). Le second piège
est le signe de $dC/dz$ : $C$ décroît quand $z$ croît, donc $dC/dz < 0$ et la force est bien selon $-\vec{e}_{z}$,
attractive, en accord avec la question 19 — ce contrôle croisé est la meilleure façon de valider son
calcul. Enfin, l'énoncé insiste : la formule reste valable « dans les cas plus réalistes où les effets de
bords sont pris en compte », à condition d'y remplacer $\epsilon_{0}S/z^{2}$ par la vraie dérivée $-dC/dz$ mesurée.
C'est précisément ce que l'on fera à la question 36, en lisant $dC/dz$ sur la figure III.12 plutôt qu'en
le calculant.

**III.2 — Mesure de la capacité**

**Question 21**

**Stratégie.** Loi des mailles sur le circuit série $\{E,R,C\}$, puis relation constitutive du condensateur $i = C du/dt$ en convention récepteur.
**Rédaction.** Pour $t \geq 0$, le générateur impose $E = 10$ V. Le circuit est une maille série comportant le générateur, la résistance $R$ et le condensateur. En orientant le courant $i$ dans le sens du
générateur vers le condensateur, la loi des mailles donne

$E = u_{R} + u = Ri + u.$

Le condensateur, en convention récepteur, vérifie $i = C \frac{du}{dt}$. En reportant :

$E = RC \frac{du}{dt} + u.$

En posant $\tau = RC$ (homogène à un temps : $[RC ] = \Omega \cdot F = s$) :

$\frac{du}{dt} + \frac{u}{\tau} = \frac{E}{\tau}, \tau = RC$

$\square$

$i$

$R$

$E C u(t)$

Figure III.5 : circuit $RC$ (premier modèle)

**Commentaire du correcteur.** Rien de subtil, mais trois exigences de forme : préciser que la
relation $i = Cdu/dt$ suppose la convention récepteur pour le condensateur; écrire l'équation sous
forme canonique (coefficient $1$ devant $du/dt$), seule forme qui fait apparaître $\tau$ sans ambiguïté;
vérifier l'homogénéité de $\tau$. Erreur fréquente : écrire $q = Cu$ puis $i = dq/dt$ sans préciser que $C$ est
constant — ici c'est vrai (la distance entre armatures ne varie pas pendant la mesure), mais dans la
partie III.1 le sujet a justement fait varier $C$ avec $z$ : la vigilance est de mise.

**Question 22**

**Stratégie.** Solution générale de l'équation homogène plus solution particulière constante, puis
détermination de la constante par la condition initiale $u(0) = 0$ (condensateur initialement déchargé
et continuité de la tension aux bornes d'un condensateur).
**Rédaction.** L'équation $\frac{du}{dt} + \frac{u}{\tau} = \frac{E}{\tau}$ est linéaire du premier ordre à coefficients constants.

— Solution générale de l'équation homogène : $u_{h}(t) = Ae^{-t/\tau}$, $A \in \mathbb{R}$.
— Solution particulière constante (régime permanent) : $u_{p} = E$, car alors $du_{p}/dt = 0$ et $u_{p}/\tau = E/\tau$.

Donc $u(t) = E + Ae^{-t/\tau}$. La tension aux bornes d'un condensateur est continue (une discontinuité
exigerait un courant infini) et le condensateur est déchargé pour $t < 0$, donc $u(0^{+}) = u(0^{-}) = 0$,
d'où $0 = E + A$ et $A = -E$ :

$u(t) = E \Bigl(1 - e^{-t/\tau}\Bigr), \tau = RC, t \geq 0$

$\square$

$10$

$8$
)
V( $6$
$u(\tau) = 0,63E = 6,3$ V
$u$
$4 u(t) = E(1 - e^{-t/\tau})$, $\tau = 100 \mu$ s
$2 E = 10$ V
$t = \tau$ tangente à l'origine
$0$
$0 100 200 300 400 500$
$t$ ( $\mu$ s)

**Commentaire du correcteur.** La continuité de $u$ doit être invoquée, pas supposée : c'est elle
qui justifie $u(0^{+}) = 0$, et c'est un argument de cours qui rapporte. La faute la plus commune est
d'écrire directement la forme $E(1 - e^{-t/\tau})$ « de tête » : elle est juste, mais une question qui dit «
résoudre cette équation » attend la méthode (homogène + particulière + condition initiale). Enfin, il
est utile de mémoriser les trois repères qui serviront à la question 23 : $u(\tau) = 0,63E$, $u(3\tau) = 0,95E$,
$u(5\tau) = 0,99E$, et le fait que la tangente à l'origine coupe l'asymptote $u = E$ à l'instant $t = \tau$.

**Question 23**

**Stratégie.** Sur l'acquisition, mesurer le temps caractéristique $\tau$ par l'une des méthodes graphiques standard, en convertissant les carreaux à l'aide des calibres, puis en déduire $C = \tau/R$.
L'énoncé exige que la démarche soit détaillée.
**Rédaction.** Lecture des calibres. L'échelle horizontale est de $100 \mu$ s par carreau, les échelles
verticales de $2$ V par carreau. La courbe du haut (voie 1) est la tension délivrée par le générateur :
elle passe brutalement de $0$ à $E = 10$ V, soit une marche de $5$ carreaux, ce qui confirme le calibre.
La courbe croissante est $u(t)$.
Mesure de $\tau$. Deux lectures concordantes :
— Méthode des $63\%$. D'après la question 22, $u(\tau) = 0,63E \simeq 6,3$ V, soit $6,3/2 \simeq 3,2$ carreaux
au-dessus de la ligne de base. La courbe atteint cette ordonnée environ un carreau après le front
de montée, soit $\tau \simeq 1 \times 100 = 100 \mu$ s.
— Méthode des $5\tau$. Le régime permanent ( $u$ à moins de $1\%$ de $E$, donc indiscernable de l'asymptote
à l'écran) est atteint environ $4$ à $5$ carreaux après le front, soit $5\tau \simeq 400$ à $500 \mu$ s, d'où $\tau \simeq 100 \mu$ s.
La tangente à l'origine, tracée à la règle, coupe l'asymptote au même endroit.
Exploitation. Le premier modèle donne $\tau = RC$, donc

$C = \frac{\tau}{R} = \frac{100 \times 10^{-6}}{1 \times 10^{3}} = 1,0 \times 10^{-7} F.$

$\tau \simeq 100 \mu s =\Rightarrow C = \frac{\tau}{R} \simeq 1,0 \times 10^{-7} F = 100 nF$

$\square$

L'incertitude de lecture est ici importante : on lit $\tau$ à un demi-carreau près au mieux, soit une
incertitude relative de l'ordre de $20$ à $50\%$. C'est précisément ce qui motive la suite de la souspartie, où l'on répète la mesure pour de nombreuses valeurs de $R$.
**Commentaire du correcteur.** « On détaillera la démarche » est une consigne, pas une politesse : une copie qui écrit seulement « $C = 100$ nF » ne peut pas obtenir tous les points, même
avec la bonne valeur. Il faut nommer la méthode, dire d'où sortent les carreaux comptés et convertir
explicitement. Deuxième exigence : ne pas donner trois chiffres significatifs sur une lecture d'écran;
$\tau \simeq 100 \mu$ s, donc $C \simeq 0,1 \mu$ F, sans plus. Troisième point, souvent oublié : le front de montée n'est
pas à l'origine du graticule, il faut donc compter les carreaux à partir du front, et non depuis le bord
gauche de l'écran. Enfin, la valeur trouvée est à retenir : c'est elle qui sera confrontée aux $97$ nF de
la régression (question 30) et aux $98,7$ nF de la méthode 2 (question 35).

**Question 24**

**Stratégie.** Confronter deux prédictions du premier modèle aux deux graphiques : $\tau = RC$ est
une fonction linéaire de $R$ (graphique de gauche), et $u \rightarrow E$ aux temps longs (graphique de droite).

**Rédaction.** Graphique de gauche. Le premier modèle prédit $\tau = RC$ avec $C$ constant : le tracé
de $\tau$ en fonction de $R$ devrait être une droite passant par l'origine. Or le nuage de points, rectiligne
jusqu'à $R \simeq 100 k\Omega$, s'infléchit nettement au-delà et sature vers $\tau \simeq 33$ ms. Quantitativement, avec
$C \simeq 100$ nF, le modèle prédirait pour $R = 500 k\Omega$

$\tau = RC = 5 \times 10^{5} \times 10^{-7} = 50 ms,$

alors que la mesure donne $\simeq 33$ ms : l'écart, de $50\%$, est très supérieur aux incertitudes-types («
à peine visibles » selon la légende). La courbure du nuage est donc un désaccord systématique, pas
une dispersion statistique.
rceejlouGiinrddaerpeh $u$ il $($ qe $t$ u$)$ nerivedesetaeudvrdoiseiitbelal.emLteeennsmtiooendnèddlueesgpséronéudésritadte $u$ eu $($ c $t$ re$)$.luO $\rightarrow$ i rdul $E$'agc:éqnuaéiusrxiattietoeunmrmp(dso'neltonrnvegirsdo,enulaxuncpoldauetrmebaeiu-cx $u$ a $($ rd $t$ r$)$ iesatdiune,vcsrtosaiitt:

$\simeq 1$ V pour un calibre de $2$ V/carreau). La tension finale n'est donc pas $E$, ce que le premier modèle
est incapable d'expliquer. $\square$

**Commentaire du correcteur.** La question demande deux désaccords distincts; en donner un
seul, c'est répondre à moitié. Le piège de fond est de qualifier le désaccord de « petites erreurs de
mesure » : la légende précise que les barres d'incertitude sont à peine visibles, et la courbure est
monotone — deux signatures d'un effet systématique, c'est-à-dire d'un modèle incomplet et non
d'une expérience bruitée. Une copie de tête chiffre au moins un des deux écarts (les $50$ ms attendus
contre $33$ ms mesurées, ou le volt manquant sur le plateau) : en physique expérimentale, un désaccord
ne se constate pas, il se mesure.

**Question 25**

**Stratégie.** Identifier ce que traverse chaque courant : $i_{1}$ traverse le condensateur, $i_{2}$ la résistance
d'entrée $R_{e}$ de l'oscilloscope, et $u_{R}$ est la tension aux bornes de $R$, traversée par $i_{1} + i_{2}$ d'après la
loi des nœuds.
**Rédaction.** Sur la figure III.8, $C$ et $R_{e}$ sont en parallèle, tous deux soumis à la même tension
$u(t)$, et l'ensemble est en série avec $R$.
— Le condensateur, en convention récepteur sous la tension $u$ :

$i_{1} = C \frac{du}{dt}$

— La résistance d'entrée de l'oscilloscope, soumise à la même tension $u$, obéit à la loi d'Ohm :

$i_{2} = \frac{u}{R_{e}}$

— La loi des nœuds au point de jonction donne le courant dans $R$ : $i = i_{1} + i_{2}$. La loi d'Ohm aux
bornes de $R$ s'écrit donc $\bigl( \bigr)$
$u_{R} = R(i_{1} + i_{2}) = R C \frac{du}{dt} + \frac{u}{R_{e}}$

$\square$

$u_{R}$
$i_{2}$
$R$ oscilloscope
$i_{1}$

$E C u(t) Re$

Figure III.8 : second modèle, avec la résistance d'entrée $R_{e} = 1 M\Omega$

**Commentaire du correcteur.** La difficulté est purement topologique : voir que $C$ et $R_{e}$ sont
en parallèle (donc soumis à la **même** tension $u$), et que c'est la somme $i_{1}+i_{2}$ qui traverse $R$. L'erreur
classique est d'écrire $u_{R} = Ri_{1}$, ce qui revient à oublier que l'oscilloscope « pompe » du courant.
Autre point : l'énoncé impose les variables autorisées (« en fonction de $u$ et/ou de sa dérivée, et de
grandeurs parmi $R$, $R_{e}$ et $C$ »); faire apparaître $E$, $i$ ou $u_{R}$ dans l'expression de $i_{1}$ est hors consigne.
E—nfic'ne,stunbieranplp'heyl ppohtyhsèiqseueimqpuliicviateutdud'êptrreeméicerritm:oudnèleo,sceitllco'secsotpeelliedqéaul'oanurlèavite $R$ i $c_{e}$ i. $\rightarrow \infty$, donc $i_{2} = 0$

**Question 26**

**Stratégie.** Écrire $E = u_{R} +u$ avec l'expression de $u_{R}$ obtenue en 25, puis mettre l'équation sous
la forme canonique imposée pour identifier $\tau^{\prime}$.

**Rédaction.** La loi des mailles sur la maille $\{E,R,C\}$ donne $E = u_{R} + u$, soit d'après la question 25
$E = RC \frac{du}{dt} + \frac{R}{R_{e}} u + u.$

On divise membre à membre par $RC$ :

$\frac{E}{RC} = \frac{du}{dt} + \frac{u}{R_{e}C} + \frac{u}{RC} = \frac{du}{dt} + u\bigl(\frac{1}{RC} + \frac{1}{R_{e}C}\bigr),$

ce qui est bien la forme annoncée

$\frac{E}{RC} = \frac{du}{dt} + \frac{u}{\tau^{\prime}}$ avec $\frac{1}{\tau^{\prime}} = \frac{1}{RC} + \frac{1}{R_{e}C} = \frac{R + R_{e}}{RR_{e}C}.$

$\tau^{\prime} = \frac{RR_{e}}{R + R_{e}} C = (R \Vert R_{e})C$

$\square$

Interprétation : le condensateur se décharge dans la résistance équivalente vue de ses bornes, c'està-dire l'association parallèle de $R$ et $R_{e}$ (théorème de Thévenin appliqué au dipôle vu par $C$). On
vérifie les deux limites : si $R \ll R_{e}$, $\tau^{\prime} \simeq RC = \tau$ (on retrouve le premier modèle); si $R \gg R_{e}$,
$\tau C$ a $u^{\prime}$ t $\simeq\rightarrow$ ou $1$ r $R0$ d $0^{e}$ e $C$ n $3$,F $3$,comcnesstttaceonvrtraeeles—uprondlid'moùsitimelapvlaseaumttuer $R$ na $t_{e}$ t $C$ iaoun $=$ foa $1$ bit $0s^{6}$ eqr $\times$ uvée $1$ ep $0fi^{-}$ og $u^{7}$ ur $=$ re $R0$ I$,=$ I $1$ I.7s $5$. $0$.( $0$ g. am $k$ u $\Omega$ ach,ise $R$)l.a $\Vert$ Asav $R$ teucr $=$ a $Rt^{e}$ i $3$ o $3$ n $=3$ a $1k$ p $\Omega$ p $M$ a,r $\Omega$ den'oteùet

$e$
$\tau^{\prime} = 333 \times 10^{3} \times 10^{-7} \simeq 33$ ms, en excellent accord avec la mesure.

**Commentaire du correcteur.** La question dit « montrer que » : le point d'arrivée est imposé,
la rédaction doit y conduire sans détour, et surtout sans réécrire l'équation sous une autre forme
équivalente en espérant que le correcteur fasse le lien. Le piège algébrique est de diviser par $RC$ en
oubliant un terme. Le contrôle décisif, et c'est lui qui vaut la question, est numérique : $\tau^{\prime}(500 k\Omega) \simeq$
$33$ ms alors que $\tau = RC = 50$ ms — le nouveau modèle rend compte du point le plus déviant de
la figure III.7. Une copie qui fait cette vérification a compris toute la sous-partie; une copie qui se
contente de $\tau^{\prime} = RR_{e}C/(R + R_{e})$ répond correctement mais sans démontrer qu'elle a saisi l'enjeu.

**Question 27**

ce q **S** u **t** i **r** d **a** o **t** n **é** n **g** e **ie** i**.** mAmuéxditaetmempsenlotnlagsv,alleeurérgliimmeitep.ermanent est atteint : $du/dt \rightarrow 0$ dans l'équation (1),

**Rédaction.** Le régime permanent (temps longs, $t \gg \tau^{\prime}$) est caractérisé par $du/dt = 0$. L'équation
(1) devient alors
$\frac{E}{RC} = \frac{u_{\infty}}{\tau^{\prime}} =\Rightarrow u_{\infty} = \frac{\tau^{\prime} E}{RC} = \frac{E}{RC} \times \frac{RR_{e}C}{R + R_{e}},$

$u_{\infty} = \frac{R_{e}}{R + R_{e}} E$

On reconnaît la formule du pont diviseur de tension : en régime permanent le condensateur est
équivalent à un interrupteur ouvert, et $E$ se répartit entre $R$ et $R_{e}$ en série.
Application numérique pour la figure III.7 (droite), obtenue avec $R = 100 k\Omega$, $R_{e} = 1 M\Omega$ et
$E = 10$ V :
$u_{\infty} = \frac{10^{6}}{10^{5} + 10^{6}} \times 10 = \frac{10}{1,1} \simeq 9,1 V.$

Explication de la figure. La courbe $u(t)$ ne rejoint pas le plateau du générateur : elle sature $0,9$ V
plus bas, soit un peu moins d'un demi-carreau pour un calibre de $2$ V par carreau — exactement ce
que l'on observe. L'écart entre les deux plateaux, inexplicable dans le premier modèle (question 24),
est donc entièrement rendu par la présence de $R_{e}$. $\square$

**Commentaire du correcteur.** Deux voies mènent au résultat : la limite de l'équation différentielle (demandée : « en partant de l'équation (1) ») ou le pont diviseur en régime permanent.
La première est celle qu'exige l'énoncé, la seconde est un excellent contrôle — il est bon de citer
les deux. L'erreur de calcul typique est d'oublier de simplifier $RC$ et de conclure à $u_{\infty} = E$ (ce qui
ndex'eaprdlrirqiovuietereaài(tplaqarufoe $u$ ispol)au.rcLo $R$ e $u^{e}$ rdbi $\rightarrow$ ureree $\infty$ xdpu).ligcSriuaterpmhleieqnfutoeneddn,eulganaeuqcuphehesrta(iopsenarebs $\tau$ o $t^{\prime}$ u)cceelteqlleua'dapétrtfiéeccniétdddelenatpecloa:ntseleiagunseedcuo«ngderxampplhoiqidquèueleer

$\infty$
cette figure ».

**Question 28**

**Stratégie.** Un modèle est compatible avec des mesures si les résidus (mesure moins modèle)
sont, d'une part, compatibles avec zéro compte tenu des incertitudes, et d'autre part dépourvus de
toute structure systématique. C'est très exactement ce que trace la figure III.10 (droite).

**Rédaction.** La figure III.10 (droite) porte les résidus $\tau - (aR + b)$ en fonction de $R$, avec leurs
barres d'incertitude-type (estimées à $2\%$ de $\tau$, soit environ $1$ à $2 \mu$ s sur cette plage où $\tau$ vaut de
$0,03$ à $0,1$ ms). Deux constats :
— Amplitude. Les résidus sont compris entre $-2$ et $+2 \mu$ s, c'est-à-dire du même ordre que les
incertitudes-types; toutes les barres d'erreur, ou presque, coupent l'axe des ordonnées nulles.
Chaque point est donc individuellement compatible avec le modèle.
— Structure. Les résidus se répartissent de part et d'autre de zéro sans tendance monotone ni
courbure : on ne voit pas de dérive systématique avec $R$, contrairement à ce qu'on observait sur
la figure III.7 (gauche).
On conclut :

le modèle $\tau = aR + b$ est compatible avec les mesures sur $0,3 \leq R \leq 1 k\Omega$

$\square$

$4$
)s $3$
$\mu$ ( $2$
$)b$
$1$
$+$
$R 0$
$a( -1$
$- -2$
$\tau$
$-3$
$0.3 0.4 0.5 0.6 0.7 0.8 0.9 1$
$R$ (k $\Omega$)

Allure des résidus de la figure III.10 (droite) : dispersés autour de zéro, à l'échelle de leurs barres
d'incertitude, et sans tendance systématique.
**Commentaire du correcteur.** L'énoncé impose une justification « basée sur la figure III.10 » :
répondre « oui, les points sont alignés sur le graphique de gauche » ne suffit pas — c'est même une
réponse faible, car l'œil est incapable de juger d'un écart de $2 \mu$ s sur une droite qui monte jusqu'à
$100 \mu$ s. C'est pour cela qu'on trace des résidus : le graphique de droite est un zoom d'un facteur
$50$ sur l'écart au modèle. Le raisonnement complet comporte les deux critères (amplitude comparée
aux barres, absence de structure). Enfin, on prendra garde à ne pas surinterpréter le dernier point
( $R = 1 k\Omega$, résidu $+1,7 \mu$ s) : sa barre d'incertitude touche zéro, et un point sur sept légèrement
au-dessus de la barre n'est pas une preuve d'incompatibilité — c'est même statistiquement attendu.

**Question 29 (résolution de problème)**

**Stratégie.** Chercher quelle modification du circuit produirait une ordonnée à l'origine non nulle
dans $\tau(R)$. Comme $\tau$ est le produit de $C$ par la résistance équivalente vue par le condensateur, une
résistance en série supplémentaire, indépendante de $R$, décale $\tau$ d'une constante : c'est la signature
de $b /= 0$.
**Rédaction.** Identification. Pour les faibles valeurs de $R$ ( $R \leq 1 k\Omega \ll R_{e}$), la résistance d'entrée
de l'oscilloscope est sans effet ( $R \Vert R_{e} \simeq R$) et le second modèle prédit $\tau^{\prime} \simeq RC$, donc une droite
passant par l'origine. Or la régression donne $b = 4,8 \mu$ s, avec $u(b) = 0,4 \mu$ s : l'écart normalisé à zéro
vaut
$E_{N} = \frac{\vert4,8 - 0\vert}{0,4} = 12 \gg 2,$

donc $b$ est incompatible avec une valeur nulle. Il manque au modèle une résistance en série, constante,
qui s'ajoute à $R$ dans la constante de temps :

$\tau = (R + r)C = C R + rC .$
$\{\}_{a}\{\} \{\}_{b}\{\}$

L'élément négligé est donc la **résistance de sortie (résistance interne) du générateur** — à
laquelle s'ajoutent, marginalement, les résistances des fils de liaison et la résistance série équivalente
du condensateur.
Valeur. Par identification des deux écritures, $b = rC$ et $a = C$, d'où
$r = \frac{b}{a} = \frac{4,8 \times 10^{-6}}{97 \times 10^{-9}} = \frac{4,8}{97} \times 10^{3} \simeq 49,5 \Omega.$

$r = \frac{b}{a} \simeq 50 \Omega :$ résistance de sortie du générateur

Cette valeur est remarquable : $50 \Omega$ est précisément l'impédance de sortie normalisée des générateurs basse fréquence de laboratoire. La cohérence du résultat avec cette valeur standard confirme
l'identification. Une propagation d'incertitude sur un quotient donne d'ailleurs

$\sqrt{\bigl( \bigr)^{2} \bigl( \bigr)^{2}}$
$\frac{u(r)}{r} = \bigl(\frac{u(b)}{b}\bigr)^{2} + \bigl(\frac{u(a)}{a}\bigr)^{2} = \sqrt{(8,3 \times 10^{-2})^{2} + (1,0 \times 10^{-2})^{2}}\frac{0,4}{4,8} + \frac{1}{97} \simeq \surd ,$

soit $u(r)/r \simeq 8,4 \times 10^{-2}$, c'est-à-dire $u(r) \simeq 4 \Omega$ : le résultat s'écrit $r = (50 \pm 4) \Omega$, parfaitement
compatible avec les $50 \Omega$ attendus. $\square$

**Commentaire du correcteur.** Question de « résolution de problème » : c'est le format où le
cheminement compte autant que la réponse, l'énoncé le dit (« toute piste de recherche pertinente sera
valorisée »). Il faut donc écrire sa démarche, y compris les pistes écartées. Trois candidats plausibles
méritent d'être cités puis discutés : (i) la résistance de sortie du générateur — retenue, car en série
et indépendante de $R$; (ii) la résistance des fils et des contacts — même effet, mais de l'ordre de
quelques dixièmes d'ohm seulement, donc insuffisante à elle seule; (iii) un temps de montée fini du
générateur ou de l'oscilloscope — piste recevable, qui produirait aussi un décalage constant, mais
qui n'expliquerait pas une valeur aussi ronde. En revanche $R_{e}$ est à écarter explicitement : elle est en
parallèle et son effet, déjà pris en compte, est négligeable à faible $R$. Le contrôle final — retrouver
la valeur normalisée de $50 \Omega$ — est ce qui transforme une hypothèse en conclusion.

**Question 30**

**Stratégie.** Dans le modèle affiné $\tau = (R + r)C = CR + rC$, la pente de la régression est
exactement $C$. L'incertitude sur $C$ est donc celle sur $a$, fournie par le tirage aléatoire.
**Rédaction.** L'identification de la question 29 donne $a = C$ (pente) et $b = rC$ (ordonnée à
l'origine). La régression linéaire de la figure III.10 fournit $a = 97$ nF avec $u(a) = 1$ nF, donc

$C = a = 97 nF, u(C) = u(a) = 1 nF, C = (97 \pm 1) nF$

soit une incertitude relative $u(C)/C \simeq 1\%$. $\square$

Le gain par rapport à la question 23 (lecture directe sur une seule acquisition, $C \simeq 100$ nF à
$20$– $50\%$ près) est spectaculaire : la répétition de la mesure sur une plage de résistances, combinée à
une régression linéaire, divise l'incertitude par un facteur $20$ à $50$, et en prime met en évidence la
résistance parasite de $50 \Omega$. C'est l'illustration exacte de ce que l'on appelle une méthode « de pente
» en métrologie.
**Commentaire du correcteur.** L'erreur à ne pas commettre est de croire que $b$ « pollue » la
mesure de $C$ : au contraire, l'intérêt de la régression affine (plutôt que d'un simple $C = \tau/R$ point
par point) est précisément d'absorber la résistance parasite dans l'ordonnée à l'origine et de laisser
la pente inchangée. Une copie qui écrirait $C = \tau/(R + r)$ en un point particulier retrouverait la
même valeur, mais avec une incertitude bien plus grande. Second point : l'énoncé demande $u(C)$,
pas seulement $C$ ; il faut donc citer explicitement la provenance de $u(a) = 1$ nF (le tirage aléatoire
mentionné dans la légende) et présenter le résultat sous la forme $C = (97 \pm 1)$ nF, avec un chiffre
significatif sur l'incertitude et un arrondi cohérent sur la valeur.

**Question 31**

**Stratégie.** Le circuit est un simple diviseur de tension en régime sinusoïdal forcé, avec $Z_{R} = R$
et $Z_{C} = 1/(jC\omega)$.
**Rédaction.** En régime sinusoïdal forcé, l'impédance complexe d'un condensateur idéal est $Z_{C} =$
$\frac{1}{jC\omega}$ et celle de la résistance $Z_{R} = R$. Le condensateur et la résistance sont en série sous la tension

$e$, et $u$ est la tension aux bornes de $C$ : le pont diviseur de tension donne

$\frac{1}{jC\omega}$
$u = \frac{C}{Z_{R} Z_{C}}\frac{Z}{+} e = e.$
$R + \frac{1}{jC\omega}$

En multipliant numérateur et dénominateur par $jC\omega$ :

$u(t) = \frac{(t)}{1 + RC\omega}\frac{e}{j}$

$\square$

On reconnaît la fonction de transfert d'un filtre passe-bas du premier ordre, de pulsation de coupure
$\omega_{c} = 1/(RC)$ et de gain statique unité.
**Commentaire du correcteur.** Le diviseur de tension n'est applicable qu'en l'absence de dérivation de courant entre les deux dipôles : ici le voltmètre est supposé idéal (on notera, en passant,
que le problème de la question 25 — la résistance d'entrée de l'appareil de mesure — se poserait tout
autant ici, et l'énoncé choisit de l'ignorer). Erreur classique : inverser le rôle de $R$ et $C$ et obtenir
un passe-haut $jRC\omega/(1 + jRC\omega)$, ce qui conduirait à des conclusions opposées à la question 33. Le
rceotnrtoruôvlee eàstseismbmoérndeiast, d:oànc $\omega u\rightarrow\rightarrow0$, $e$ l—e cocendqeunesadtoenunreebstieunnlainftoerrmruupleteeunrcaodurvéeer.t et toute la tension se

**Question 32**

**Stratégie.** L'amplitude réelle est le module de l'amplitude complexe; le module d'un quotient
est le quotient des modules.
$j\omega t$
**Rédaction.** On a $u = \frac{E_{0}e}{1 + jRC\omega}$, donc l'amplitude de $u(t)$ vaut

$U_{0} = \vert\frac{E_{0}}{1 + jRC\omega}\vert = \frac{\vert E_{0}\vert}{\vert1 + jRC\omega\vert} = \surd_{\frac{E_{0}}{1^{2} + (RC\omega)^{2}}}.$

$U_{0} = \frac{E_{0}}{1 + (RC\omega)^{2}}$
$\surd$

$\square$

p $U$ as $\rightarrow$ **C** ad **o** $0$ d **m** iàt **m** ihf) **e** au **n** ett **t** e **a** o **i** fu **r** rbé **e** qli **d** uer **u** enq **c** cue **o** e, **r** c **r** $\vert e$ e $e^{j}c^{\omega}$ q $t^{t}$ u $\vert$ **e** i **u** $=$ c **r** o**.** $1$ n.DfiIrelmuexestflaebuoctnaersadrceétcèvuréerrripefinaetrseslsee-:sbéalcismr.iriSteieg $\vert$ sn $1$:a $+$ l $U$ o $j$ n $x_{0}$ s $\vert\rightarrow=$ en $E1$ fin $+_{0}$ àq $x$ ub(elaes $U$ smeodfdrééusqilgeunenen'ecisect,i

$0 0$
une amplitude ; si l'énoncé avait $\surd$ p rlé de la valeur mesurée par un voltmètre en position alternatif, il
$\frac{a}{2}$
aurait fallu discuter du facteur des valeurs efficaces — ici les deux se simplifient dans le rapport
$U_{0}/E_{0}$, ce qui rend la question 34 insensible à ce choix.

**Question 33**

**Stratégie.** Négliger $1$ devant $(RC\omega)^{2}$ sous la racine.
$2 \sqrt{(RC\omega)^{2}}_{2}$
**Rédaction.** Si $RC\omega \gg 1$, alors $(RC\omega) \gg 1$ et $1 + (RC\omega) \simeq \surd = RC\omega$ (positif).
D'où
$U_{0} \simeq \frac{E_{0}}{RC\omega}$ lorsque $RC\omega \gg 1$

$\square$

Dans ce régime, le circuit se comporte en intégrateur : l'amplitude de sortie décroît comme $1/\omega$
(pente $-20$ dB/décade), et le rapport $E_{0}/U_{0}$ mesure directement $RC\omega$.

**Commentaire du correcteur.** L'app $\surd$ roximation doit être justifiée, non assénée : elle introduit
une erreur relative que l'on peut chiffrer, $1 + x^{2}/x = \surd1 + 1/x^{2} \simeq 1 + \frac{1}{2x^{2}}$ avec $x = RC\omega$. On
verra à la question 35 que cette erreur, de $1,3\%$ pour $x \simeq 6,3$, est loin d'être négligeable devant
l'incertitude de $1\%$ obtenue à la question 30 : anticiper ce point ici est le signe d'une copie qui pense
sa mesure au lieu de dérouler des formules.

**Question 34**

**Stratégie.** Inverser la relation approchée pour isoler $C$, puis mener l'application numérique en
exploitant l'indication $1/\pi \simeq 0,3183$, qui est manifestement la clef du calcul sans calculatrice.
**Rédaction.** De $U_{0} \simeq \frac{E_{0}}{RC\omega}$ on tire

$C = \frac{E_{0}}{R\omega U_{0}} = \frac{E_{0}}{2\pi f RU_{0}}$

Application numérique avec $f = 1$ kHz, $R = 10 k\Omega$, $E_{0} = 2,001$ V et $U_{0} = 0,3185$ V. On calcule
d'abord le rapport des tensions :

$\frac{E_{0}}{U_{0}} = \frac{2,001}{0,3185} \simeq 6,283 (\simeq 2\pi !),$

puis
$C = \frac{1}{2\pi fR} \times \frac{E_{0}}{U_{0}} = \frac{6,283}{2\pi \times 10^{3} \times 10^{4}} = \frac{6,283}{6,283} \times \frac{1}{10^{7}} = 1,0 \times 10^{-7} F.$

$C \simeq 1,00 \times 10^{-7} F = 100 nF$

$\square$

Le détour par $1/\pi$ est ici transparent : $2,001/(2\times0,3185) \simeq 3,141$, que l'on multiplie par $1/\pi \simeq 0,3183$
pour obtenir $1,000$, d'où $C = 1,00 \times 10^{-7}$ F. Les valeurs numériques de l'énoncé ont visiblement été
choisies pour tomber juste.
**Commentaire du correcteur.** Le calcul est faisable de tête à condition de ne pas foncer :
on regroupe d'abord les tensions, puis les puissances de dix, et l'on utilise l'indication fournie. Un
candidat qui ignore le « on donne $1/\pi \simeq 0,3183$ » se condamne à une division pénible et, sans
calculatrice, à une erreur. Piège d'unité : $\omega = 2\pi f$ et non $f$ ; oublier le $2\pi$ multiplie $C$ par $6,28$
et donne $628$ nF, valeur incohérente avec la méthode 1 — un contrôle croisé que l'énoncé a rendu
possible à dessein. Enfin, le nombre de chiffres significatifs : les données sont fournies à quatre chiffres,
mais l'approximation de la question 33 introduit un biais bien plus grand; annoncer $C \simeq 100$ nF,
quitte à discuter à la question 35, est la position honnête.

**Question 35**

**Stratégie.** Comparer deux valeurs mesurées, c'est calculer leur écart normalisé avec les incertitudes disponibles. Ici : $C_{1} = (97 \pm 1)$ nF (méthode 1, question 30) et $C_{2} = 98,7$ nF (méthode 2
exacte). Il faut aussi expliquer pourquoi la valeur approchée de la question 34 ( $100$ nF) s'écarte
davantage.
**Rédaction.** Comparaison. La méthode 1 donne $C_{1} = 97$ nF avec $u(C_{1}) = 1$ nF. La méthode 2,
menée sans approximation, donne $C_{2} = 98,7$ nF; l'énoncé ne fournit pas d'incertitude pour cette
seconde valeur, et l'on peut la supposer petite devant $1$ nF (les tensions sont données à quatre chiffres
significatifs, soit $\sim 0,05\%$, et $R$ et $f$ sont supposés bien connus). L'écart normalisé vaut alors

$E_{N} = \frac{\vert C_{1} - C_{2}\vert}{u(C_{1})^{2} + u(C_{2})^{2}} \simeq \frac{\vert97 - 98,7\vert}{1} = 1,7.$
$\surd$

Comme $E_{N} < 2$, les deux mesures sont compatibles : les méthodes 1 et 2 donnent, dans la limite de
leurs incertitudes, la même capacité.

$E_{N} \simeq 1,7 < 2 =\Rightarrow$ compatibilité de $C_{1} = (97 \pm 1) nF$ et $C_{2} = 98,7 nF$

$100\vert$ R$/$ ô $1$ le $=$ de $3$ l' $>$ app $2$ r,oixnicmoamtipoant.ibIllee.nLi'reaxiptlaicuattrieomneensttaqvueacnltaitvaatlievuer. aApvpercoc $C$ hé $\simeq$ e d $1$ e $0l_{-}a_{7}$ qFu,es $R$ tio $=$ n 3 $1$ 4 $0:_{4} \vert\Omega97$ e$-$ t

$\omega = 2\pi \times 10^{3}$,
$RC\omega = 10^{4} \times 10^{-7} \times 6,28 \times 10^{3} \simeq 6,3,$

qui n'est que modérément grand devant $1$. L'approximation de la question 33 sous-estime le dénominateur d'un facteur

$\surd$
$\sqrt{1 + (RC\omega)^{2}}$
$= 1 + \frac{1}{(6,3)^{2}} \simeq 1 + \frac{1}{2 \times 40} \simeq 1,013,$
$RC\omega$

soit un biais de $+1,3\%$ sur $C$ : $100/1,013 \simeq 98,7$ nF, exactement la valeur annoncée par l'énoncé.
Le désaccord de la question 34 n'était donc pas une erreur de mesure mais un biais de modèle,
entièrement expliqué. $\square$

Méthode Traitement $C$ (nF) $E_{N}$ vs méthode 1
1 — charge $RC$, une acquisition (Q23) lecture de $\tau$ à l'écran $\simeq 100$ — (incert. $\gg 1$ nF)
1 — charge $RC$, régression (Q30) $\tau = aR + b$, pente $= C 97 \pm 1$ référence
2 — RSF, formule approchée (Q34) $RC\omega \gg 1\sqrt{1 + (RC\omega)^{2}} 100 3,0$ : incompatible
2 — RSF, formule exacte (Q35) $U_{0} = E_{0}/ 98,7 1,7$ : compatible

Les quatre déterminations de $C$ du sujet. Seule la formule approchée est en désaccord, et l'origine du biais
( $RC\omega \simeq 6,3$ seulement) est identifiée.

**Commentaire du correcteur.** L'énoncé exige « une explication chiffrée qui utilise la notion
d'incertitude » : la réponse doit contenir un écart normalisé et sa comparaison au seuil $2$. Répondre
« $97$ et $98,7$, c'est proche, donc compatible » ne satisfait pas la consigne. Deux subtilités méritent
d'être signalées dans la copie. D'abord, l'absence d'incertitude sur $C_{2}$ : il faut le dire et assumer
l'hypothèse $u(C_{2}) \ll u(C_{1})$, en notant que si $u(C_{2})$ valait $1$ nF, l'écart normalisé tomberait à $1,2$
— la conclusion serait inchangée, ce qui rend le raisonnement robuste. Ensuite, la distinction entre
erreur et biais : l'écart de la question 34 provient d'une approximation mathématique consciente, et
non d'un défaut expérimental; savoir chiffrer un biais de modèle et le retrancher est exactement le
geste de la métrologie de précision, celui-là même qui structure tout le sujet.

**III.3 — Exemple d'utilisation**

**Question 36**

**Stratégie.** Écrire l'équilibre de l'électrode du bas chargée de la masse $m$ : le poids (vers le bas,
$+\vec{e}_{z}$) est compensé par la force électrostatique attractive (vers le haut). L'intensité de cette force est
donnée par la question 20, dans laquelle on lit $dC/dz$ sur la figure III.12 (droite) à $z = d_{0} = 70 \mu$ m,
plutôt que de la calculer avec le modèle du plan infini — l'énoncé a explicitement admis la validité
de la formule dans le cas réel.
**Rédaction.** L'énoncé précise qu'un dispositif compense le poids de l'électrode du bas elle-même;
le bilan des forces sur le système {électrode du bas + masse $m$} se réduit donc au poids $m\vec{g} = mg\vec{e}_{z}$
de la masse à peser et à la force électrostatique

$F\vec_{e} = \frac{d}{dz} \bigl(\frac{1}{2}CU^{2}\bigr)\vec{e}_{z} = \frac{U^{2}}{2} \frac{dC}{dz} \vec{e}_{z}.$

Comme $dC/dz < 0$, cette force est bien dirigée selon $-\vec{e}_{z}$, c'est-à-dire vers le haut : elle est attractive,
conformément à la question 19. L'équilibre s'écrit

$mg\vec{e}_{z} + \frac{U^{2}}{2} \frac{dC}{dz}\vec{e}_{z} = \vec0 =\Rightarrow m = \frac{U^{2}}{2g} \vert\frac{dC}{dz}\vert.$

Lecture graphique. Sur la figure III.12 (droite), à $z = d_{0} = 70 \mu$ m, on lit

$\frac{dC}{dz} \simeq -1,0 pF \cdot \mu m^{-1} = -1,0 \times 10^{-12} F/10^{-6} m = -1,0 \times 10^{-6} F \cdot m^{-1}.$

Application numérique, avec $U = 14,490$ V donc $U^{2} \simeq 14,5^{2} \simeq 210 V^{2}$ et $g = 9,8 m \cdot s^{-2}$ :

$m = \frac{210 \times 1,0 \times 10^{-6}}{2 \times 9,8} = \frac{2,10 \times 10^{-4}}{19,6} \simeq 1,07 \times 10^{-5} kg.$

$m = \frac{U^{2}}{2g} \vert\frac{dC}{dz}\vert \simeq 1,1 \times 10^{-5} kg \simeq 11 mg$

$\square$

L'ordre de grandeur est cohérent avec l'objet annoncé de la balance électrostatique : « pesées primaires à l'échelle du milligramme ». Contrôle de cohérence supplémentaire : le modèle du condensateur plan donnerait $dC/dz = -C/z$, soit avec $C(70 \mu m) \simeq 63$ pF lu sur la figure de gauche,
$-63/70 \simeq -0,9 pF \cdot \mu m^{-1}$ — du même ordre que la valeur lue, l'écart étant précisément l'objet de
la question 37.
**Commentaire du correcteur.** Trois pièges. (i) Utiliser $F\vec_{e} = -\epsilon_{0}SU^{2}/(2z^{2})\vec{e}_{z}$ : c'est impos-
sible, on ne connaît ni $S$ ni la validité du modèle infini — il faut passer par la mesure de $dC/dz$,
et c'est tout le sens de la figure III.12 (droite), qui serait sinon inutile. (ii) L'unité de la pente :
$pF/\mu m$, soit $10^{-12}/10^{-6} = 10^{-6} F \cdot m^{-1}$ ; oublier une des deux conversions donne un résultat faux
d'un facteur $10^{6}$, et une masse de $10$ kg ou de $10$ ng qui devrait alerter. (iii) Le facteur $\frac{1}{2}$, dont
l'oubli double la masse. Enfin, sur la lecture graphique : annoncer « $dC/dz \simeq -1,0 pF/\mu m$ » est
suffisant, et deux chiffres significatifs sur $m$ sont un maximum — donner $m = 10,712$ mg à partir
d'une lecture d'abscisse serait un contresens métrologique, dans un sujet qui martèle le contraire.

**Question 37**

**Stratégie.** Chercher ce que le modèle du plan infini néglige et qui ne peut qu'augmenter la
capacité réelle.

**Rédaction.** Le modèle $C = \epsilon_{0}S/z$ a été établi pour deux plans infinis, en négligeant tout effet
de bord : le champ y est strictement confiné entre les armatures et rigoureusement nul à l'extérieur
(question 16). Les armatures réelles sont finies : au voisinage de leurs bords, les lignes de champ «
débordent » et s'épanouissent dans l'espace extérieur. Cette région périphérique stocke de la charge
supplémentaire à tension donnée, ce qui augmente la capacité :

$C_{exp} = \frac{\epsilon_{0}S}{z} +C_{bords} > \frac{\epsilon_{0}S}{z}$

$\{ >\}\{_{0} \}$
$m_{od}\{_{è}\}_{le}\{\}_{infini}$

La raison principale est donc l'effet de bord (le caractère fini des électrodes), auquel s'ajoutent,
secondairement, les capacités parasites du montage : câbles de liaison, supports isolants, anneau de
garde et pièces métalliques environnantes, toutes en parallèle avec le condensateur et donc additives
elles aussi. $\square$

$-\sigma$

lignes de champ de bord

$+\sigma$

L'épanouissement du champ aux bords ajoute une capacité $C_{bords} > 0$ au modèle infini.

**Commentaire du correcteur.** La question attend une réponse orientée : il ne suffit pas de
dire « le modèle est imparfait », il faut expliquer pourquoi l'imperfection joue dans le sens d'une
augmentation de $C$ — c'est ce que l'énoncé souligne (« les valeurs expérimentales sont supérieures
»). Deux réponses fréquentes sont à écarter : « la présence d'un diélectrique entre les armatures »
(l'air a $\epsilon_{r} \simeq 1,0006$, effet mille fois trop petit) et « une erreur sur $S$ ou $z$ » (une erreur systématique
de mesure existerait, mais l'énoncé oppose deux modèles pour les mêmes données). Il est également
apprécié de remarquer que l'écart relatif croît avec $z$ : le terme $\epsilon_{0}S/z$ décroît tandis que $C_{bords}$ reste
à peu près constant, ce que confirme la figure.
## Partie IV — Mesure de $g$ : gravimètre à chute libre

$0$

$d_{1}$

$d_{1}$ bobine de détection ( $z = d1$, $t1$)

$d2$ aimant, masse $m$
$\vec{v}$

$d_{2}$ bobine de détection ( $z = d2$, $t2$)

$z$
Chute libre sans vitesse initiale : $z(0) = 0$, $z\dot(0) = 0$, frottements négligés.

**Modélisation**

**Question 38**

**Stratégie.** Deuxième loi de Newton dans le référentiel terrestre supposé galiléen, avec le poids
pour seule force, puis double intégration avec les conditions initiales.
**Rédaction.** Le système est l'aimant, de masse $m$, étudié dans le référentiel terrestre supposé
galiléen. Les frottements de l'air étant négligés, la seule force est le poids $m\vec{g} = mg\vec{e}_{z}$ ( $\vec{e}_{z}$ étant
orienté vers le bas, sens de la chute). La deuxième loi de Newton donne

$m\vec{a} = m\vec{g} =\Rightarrow z\ddot(t) = g.$

U $z\dot($ n $t)$ e $=$ pr $g$ e $t$ m. iUèrneeinsetcéognradteioinntdégornanteio $z$ n $\dot($ d $t)$ on $=$ ne $g tz(+t)z\dot=(0)_{\frac{1}{2}}$, $g$ a $t_{2}$ ve $+$ c $zz\dot\left(00\right)$, $=$ ave $0$ c( $z$ lâ $(0$ ch$)$ é $=$ s $0$ an:s vitesse initiale), donc

$z(t) = \frac{1}{2} g t^{2}$

$\square$

**Commentaire du correcteur.** Question de cours, à traiter vite mais proprement : système,
référentiel, bilan des forces, loi de Newton, projection, conditions initiales. Le seul piège est le signe :
l'axe $z$ étant descendant et orienté dans le sens du mouvement, $\vec{g} = +g\vec{e}_{z}$ et il n'y a pas de signe $-$.
Une copie qui écrit $z = -\frac{1}{2}gt^{2}$ obtiendra, à la question 39, une racine carrée de nombre négatif : c'est
le genre d'incohérence qu'il faut savoir détecter et corriger sur-le-champ plutôt que de poursuivre.

**Question 39**

**Stratégie.** Inverser la relation $z(t)$ en chacun des deux points de détection.
**Rédaction.** L'aimant passe en $z = d_{1}$ à l'instant $t_{1}$, donc $d_{1} = \frac{1}{2}gt_{1}^{2}$, d'où $t_{1}^{2} = 2d_{1}/g$ et, $t_{1}$ étant
positif,
$\surd \surd$
$t_{1} = \frac{2d_{1}}{g}$ et de même $t_{2} = \frac{2d_{2}}{g}$

$\square$

**Commentaire du correcteur.** Rien de plus qu'une inversion, mais deux réflexes à avoir :
justifier le choix de la racine positive ( $t_{1} > 0$ puisque le lâcher est à $t = 0$), et vérifier l'homogénéité
( $\surd m/ 2) = s$). Contrôle n ue rapide, utile pour la suite : avec $d_{2} = 0,632$ m et $g \simeq 9,8$,
$t_{2} \simeq \surd^{\frac{(m \cdot s^{-}}{0,129}}\simeq 0,36$ s, et $t_{1} \simeq \surd^{\frac{umériq}{0,0202}} \simeq 0,14$ s, d'où $\Delta t \simeq 0,22$ s — en accord avec la figure IV.2

et avec les valeurs de **liste\_Dt**.

**Question 40**

$\sqrt{2/g}$
**Stratégie.** Former $\Delta t = t_{2} - t_{1}$ à partir de la question 39, factoriser et isoler $g$.

**Rédaction.** Par différence,

$\Delta t = t_{2} - t_{1} = \sqrt{d_{2}}\frac{2d_{2}}{g} - \sqrt{d_{1}}\frac{2d_{1}}{g} = \surd\frac{2}{g} \Bigl(\surd - \surd \Bigr).$

$\sqrt{d_{2}} \sqrt{d_{1}}$
Comme $d_{2} > d_{1}$, le facteur $-$ est positif; on peut élever au carré :

$\sqrt{d_{2}} \sqrt{d_{1}} 2$
$\Delta t^{2} = \frac{2}{g} \Bigl(\sqrt{d_{1}}d_{2} - \surd \Bigr)^{2} =\Rightarrow g = \frac{2\bigl( - \bigr)}{\Delta t^{2}}$

$\square$

Le point remarquable, et c'est tout l'intérêt du dispositif, est que l'instant du lâcher a disparu : $g$ ne
dépend que de deux distances et d'une durée, toutes trois mesurables avec précision, alors qu $t_{2}$
ne le son Vérification numérique avec $d_{1} = 99$ mm, $d_{2} = 632$ mm et $\Delta t = 0,2177$ s : $\surd^{\frac{e t_{1} et}{0,632}} \simeq$
$0,795$, $\surd^{\frac{t pas.}{0,099}}\simeq 0,315$, différence $0,480$, carré $0,2307$, d'où $g = 2 \times 0,2307/0,0474 \simeq 9,73 m \cdot s^{-2}$ —

c'est bien la valeur annoncée par l'énoncé.
$\sqrt{d_{2}} \sqrt{d_{1}} \sqrt{d_{2} - d_{1}}$
**Comment du correcteur.** L'erreur algébrique classique est $- =$ , qui
donnerait ici $\surd^{\frac{aire}{0,533}} = 0,73$ au lieu de $0,48$, soit $g \simeq 22 m \cdot s^{-2}$ : une valeur invraisemblable que tout

candidat attentif doit rejeter. Le second point de méthode est de commenter la disparition de $t_{1}$ et
$t_{2}$ : l'énoncé y insiste (« l'instant du lâché n'étant pas connu précisément »), et c'est la justification
physique de tout le montage à deux bobines. Enfin, cette expression sera reprise telle quelle comme
fonction **g(d1,d2,Dt)** à la question 44 : la garder sous forme factorisée facilite l'écriture du script.

**Expérience : valeur de** $g$

**Question 41**

**Stratégie.** Tracer les lignes de champ d'un aimant droit : elles sortent du pôle Nord et entrent
par le pôle Sud à l'extérieur de l'aimant, se referment à l'intérieur, et l'ensemble a la topologie du
champ d'un dipôle magnétique. Le phénomène en jeu dans les bobines est l'induction.
**Rédaction.** L'aimant est assimilable à un dipôle magnétique, de moment dirigé du pôle Sud
vers le pôle Nord à l'intérieur de l'aimant. Les lignes de champ magnétostatique sont des courbes
fermées : à l'extérieur, elles sortent par le pôle Nord et rentrent par le pôle Sud; à l'intérieur de
l'aimant, elles vont du Sud vers le Nord. Le champ n'a ni source ni puits (le flux magnétique est
conservatif, $divB\vec = 0$).

**N**

$B\vec$
$\vec{v}$ **S**

bobine de détection

N : pôle nord, S : pôle sud. Les lignes de champ sont fermées : elles sortent par le pôle Nord,
rentrent par le pôle Sud, et vont du Sud vers le Nord à l'intérieur de l'aimant.
Le flux de $B\vec$ à travers la bobine varie au passage de l'aimant : une f.é.m. induite apparaît.

Loi invoquée. Lorsque l'aimant tombe, le flux du champ magnétique à travers chaque spire de
la bobine de détection varie au cours du temps. Il apparaît alors aux bornes du bobinage une force
électromotrice induite donnée par la **loi de Faraday** (ou loi de l'induction de Faraday) :

$e = -\frac{d\Phi}{dt}$

Le signe $-$ traduit la loi de Lenz : les effets de l'induction s'opposent à la cause qui leur donne
naissance (ici, la chute de l'aimant est très légèrement freinée). Il s'agit d'un cas d'induction de
Neumann généralisée : c'est la source de champ qui bouge, la bobine étant fixe. $\square$

Cela explique la forme du signal de la figure IV.2 : la tension est nulle tant que l'aimant est loin,
puis présente une oscillation à deux lobes de signes opposés au passage de l'aimant (le flux croît puis
décroît, sa dérivée change de signe quand l'aimant est au centre de la bobine), avant de redevenir
nulle.
**Commentaire du correcteur.** Le schéma doit être orienté : sans flèches sur les lignes de champ
ni indication des pôles, il est ininterprétable — et l'énoncé demande explicitement de faire apparaître
les pôles Nord et Sud. Trois fautes de tracé sont rédhibitoires : des lignes de champ qui s'arrêtent
aux pôles (elles sont fermées, elles se referment dans l'aimant), des lignes qui se croisent (le champ
serait bi-valué en un point), et un champ intérieur dirigé du Nord vers le Sud (c'est l'inverse; à
l'intérieur d'un aimant, $B\vec$ va du Sud vers le Nord). Sur le nom de la loi : « loi de Faraday » est la
réponse attendue; « loi de Lenz » seule est insuffisante puisqu'elle ne donne que le sens de l'effet,
non son existence quantitative; « loi de Lenz-Faraday » est acceptable.

**Question 42**

**Stratégie.** Repérer sur l'oscillogramme deux points homologues des deux signaux (par exemple
les deux maxima, ou les deux passages par zéro entre les lobes), compter les carreaux qui les séparent
et convertir avec le calibre de $36$ ms par carreau.
**Rédaction.** Sur la figure IV.2, chacune des deux bobines produit un signal bref à deux lobes. On
repère les deux maxima (points homologues, donc affectés du même décalage éventuel par rapport
au passage effectif de l'aimant, qui s'élimine dans la différence) :
— premier pic (bobine du haut, $z = d_{1}$) : à environ $2,2$ carreaux du bord gauche;
— second pic (bobine du bas, $z = d_{2}$) : à environ $8,2$ carreaux.
L'écart vaut donc environ $6,0$ carreaux, et le calibre horizontal est de $36$ ms par carreau :

$\Delta t \simeq 6,0 \times 36 = 216 ms.$

$\Delta t \simeq 2,2 \times 10^{-1} s (\simeq 216 ms)$

$\square$

).
a.
u( $\Delta t \simeq 216$ ms
set
i
u
d
ni
s
n
ois
net 0 36 72 108 144 180 216 252 288 324 360

$t$ (ms)

Allure du signal de la figure IV.2 : deux impulsions bipolaires, séparées de six carreaux de $36$ ms. Le second
signal est plus bref et plus intense, l'aimant allant plus vite au passage de la seconde bobine.
**Commentaire du correcteur.** Deux exigences. D'abord, mesurer entre deux points homologues : maximum-maximum, ou zéro central-zéro central, mais jamais maximum du premier et
minimum du second — l'erreur commise serait de la largeur d'un lobe, soit plusieurs millisecondes.
Ensuite, ne pas donner plus de deux chiffres significatifs : la lecture se fait à $0,2$ carreau près au
mieux, soit $\pm7$ ms, donc $\Delta t = 0,22$ s et non $0,2176$ s. Il est d'ailleurs excellent de remarquer que c'est
justement cette imprécision de lecture qui justifie la suite du sujet : les $15$ mesures répétées et leur

traitement statistique donnent $u(\Delta t) \simeq 0,4$ ms, soit vingt fois mieux. Un dernier point d'observation,
valorisé : la seconde impulsion est plus étroite et plus grande que la première, parce que l'aimant y
passe plus vite (la f.é.m. est proportionnelle à $d\Phi/dt$, donc à la vitesse).

**Question 43**

**Stratégie.** L'algorithme est le calcul d'une moyenne par accumulation : dans la boucle, on ajoute
le terme courant à l'accumulateur; après la boucle, on divise par le nombre de termes. Attention à
l'indentation, qui détermine ce qui est dans la boucle et ce qui n'y est pas.
**Rédaction.** Le script complété s'écrit :
```
liste_Dt = [0.2165, 0.2185, 0.219, 0.2185, 0.2165, 0.2165, 0.2175, 0.216,
0.219, 0.218, 0.2175, 0.2175, 0.2185, 0.2185, 0.218]
# valeurs de Delta t en s
N = len(liste_Dt)
somme = 0
for i in range(N):
somme = somme + liste_Dt[i] # instruction 1
```
```
Dt_moy = somme / N # instruction 2
print(Dt_moy) # affiche la moyenne
```
Autrement dit :

`instruction 1 : somme = somme + liste_Dt[i]` $($ dans la boucle$)$

`instruction 2 : Dt_moy = somme / N` $($ après la boucle$)$

L'exécution affiche $\Delta t = 0,21773...$ s, soit $\Delta t \simeq 0,2177$ s, en accord avec la lecture de la question 42.
$\square$

**Commentaire du correcteur.** Trois fautes classiques, toutes fatales à l'exécution. (i) Placer
`Dt_moy = somme/N` dans la boucle : le programme fonctionne encore (la dernière affectation est
la bonne) mais l'algorithme est incorrect au sens strict, et surtout l'instruction 2 est écrite hors
indentation dans l'énoncé — il faut respecter la structure donnée. (ii) Écrire `somme + liste_Dt[i]`
sans réaffecter : en Python, une expression seule ne modifie rien. (iii) Confondre `liste_Dt[i]` et
`liste_Dt(i)` : l'indexation d'une liste se fait avec des crochets. On peut mentionner les écritures
équivalentes plus idiomatiques ( `somme += liste_Dt[i]`, ou `for x in liste_Dt: somme += x`, ou
encore `sum(liste_Dt)/len(liste_Dt)`), mais l'énoncé impose ici le squelette avec `range(N)` : il faut
le compléter tel quel.

**Estimation de l'incertitude**

**Question 44**

**Stratégie.** Le principe de la simulation de Monte-Carlo est de tirer, à chaque itération, une
valeur plausible de chaque grandeur d'entrée dans son intervalle d'incertitude, de calculer la grandeur de sortie, puis de prendre l'écart-type de la population obtenue comme incertitude-type. Les
instructions 1 et 2 doivent donc tirer $d_{1}$ et $d_{2}$ comme l'énoncé le fait déjà pour $\Delta t$, et l'instruction 3
(hors boucle) doit afficher l'écart-type.
**Rédaction.** Le script complété :

`import numpy as np`

`d1 = 99e-3 # d1 en m`
`d2 = 632e-3 # d2 en m`
```
Delta_d = 1e-3 # demi-etendue d'incertitude sur d1 et d2, en m
g_liste = [] # contiendra les valeurs de g calculees
```
```
for k in range(100000): # repetition des tirages au sort et calcul de g
Dt_moy_k = np.random.uniform(Dt_moy - Delta_Dt_moy, Dt_moy + Delta_Dt_moy)
d1_k = np.random.uniform(d1 - Delta_d, d1 + Delta_d) # instruction 1
d2_k = np.random.uniform(d2 - Delta_d, d2 + Delta_d) # instruction 2
g_liste.append(g(d1_k, d2_k, Dt_moy_k))
```
```
print(np.std(g_liste)) # instruction 3 : incertitude-type sur g
```
où la fonction `g` implémente la formule de la question 40 :

`def g(d1, d2, Dt):`
```
return 2 * (d2**0.5 - d1**0.5)**2 / Dt**2
```
```
d1_k = np.random.uniform(d1-Delta_d, d1+Delta_d)
```
```
d2_k = np.random.uniform(d2-Delta_d, d2+Delta_d)
```
`print(np.std(g_liste))` $($ après la boucle$)$
$\square$

**Commentaire du correcteur.** L'erreur d'indentation est ici décisive : les instructions 1 et 2
sont dans la boucle (il faut un tirage neuf à chaque itération — les figer avant la boucle reviendrait
à ignorer l'incertitude sur les distances), tandis que l'instruction 3 est après (l'écart-type se calcule
sur la population complète des $100000$ valeurs). Deuxième point : c'est bien `np.std(g_liste)` —
l'écart-type de la distribution des $g$ simulés — qui est l'incertitude-type sur $g$ ; en écrire la moyenne
( `np.mean`) donnerait la valeur de $g$, pas son incertitude. Troisième point, plus subtil et valorisé :
les trois grandeurs doivent être tirées indépendamment et à chaque itération; tirer un seul `d_k`
commun à $d_{1}$ et $d_{2}$ supposerait leurs erreurs parfaitement corrélées, ce que rien n'indique. Enfin, on
remarquera la cohérence de la démarche avec l'énoncé : les demi-étendues sont converties en tirages
uniformes sur $[x - \Delta x, x + \Delta x]$, ce qui est exactement la traduction probabiliste d'une incertitude
à distribution rectangulaire.

**Question 45**

**Stratégie.** Une incertitude-type a toujours la même unité que la grandeur qu'elle qualifie.
**Rédaction.** La liste `g_liste` contient des valeurs de $g$, exprimées en $m \cdot s^{-2}$ (l'énoncé précise
que la fonction `g` « retourne la valeur de $g$ en $m \cdot s^{-2}$ »). L'écart-type d'un ensemble de valeurs a la
même dimension que ces valeurs. Donc

$u(g) = 0,045949 m \cdot s^{-2} -\rightarrow u(g) \simeq 0,05 m \cdot s^{-2}$

(en ne conservant qu'un seul chiffre significatif, comme le demande l'énoncé). $\square$

**Commentaire du correcteur.** Question à un point, mais qu'il ne faut pas bâcler : une
incertitude-type n'est jamais un pourcentage ni un nombre sans dimension — l'incertitude relative,

elle, le serait ( $u(g)/g \simeq 0,5\%$). Il est bon d'ajouter cette incertitude relative : elle situe immédiatement la qualité de la mesure, à comparer aux $10^{-8} m \cdot s^{-2}$ (soit $10^{-9}$ en relatif) des gravimètres
interférentiels mentionnés en fin d'énoncé — un facteur $10^{6}$ d'écart, qui donne la mesure du chemin
qui sépare une manipulation de travaux pratiques d'un instrument de métrologie primaire.

**Question 46**

**Stratégie.** Règle d'écriture d'un résultat de mesure : arrondir d'abord l'incertitude (ici à un
chiffre significatif), puis arrondir la valeur au même rang décimal.
**Rédaction.** L'incertitude arrondie à un chiffre significatif vaut $u(g) = 0,05 m \cdot s^{-2}$ : le dernier
chiffre significatif porte sur les centièmes. La valeur mesurée $g = 9,73376 m \cdot s^{-2}$ doit donc être
arrondie au centième, soit $9,73 m \cdot s^{-2}$. Il serait absurde d'annoncer les six chiffres du calcul alors
que le doute porte déjà sur le deuxième chiffre après la virgule.

$g = (9,73 \pm 0,05) m \cdot s^{-2}$ ou, de façon équivalente, $g = 9,73 m \cdot s^{-2}, u(g) = 0,05 m \cdot s^{-2}$

$\square$

Contrôle final. La valeur usuelle de la pesanteur en France métropolitaine est $g \simeq 9,81 m \cdot s^{-2}$.
L'écart normalisé entre la mesure et cette valeur de référence vaut

$E_{N} = \frac{\vert9,73 - 9,81\vert}{0,05} \simeq 1,6 < 2 :$

la mesure est compatible avec la valeur attendue, ce qui valide l'ensemble de la chaîne — modèle
de chute libre, lecture des distances, statistique des $15$ mesures et propagation Monte-Carlo. On
notera au passage que l'incertitude est do né ar les distances : une demi-étendue de $1$ mm sur
$\frac{mi}{\Delta t} \frac{e p}{\Delta t}$
$d_{1} = 99$ mm représente $1\%$, alors que $u( )/ \simeq 0,44/218 \simeq 0,2\%$. Améliorer la mesure passe
donc d'abord par un meilleur repérage des bobines, non par davantage de répétitions.
**Commentaire du correcteur.** La faute quasi universelle est de recopier $g = 9,73376 \pm 0,05$,
c'est-à-dire de donner quatre chiffres au-delà du rang où l'on ne sait plus rien. La règle est simple
et doit être appliquée dans cet ordre : arrondir l'incertitude (ici, à un chiffre significatif, comme le
demande l'énoncé), puis aligner la valeur sur le rang de ce chiffre. Deuxième point : préciser l'unité sur
les deux nombres, ou factoriser proprement avec des parenthèses. Enfin, un contrôle final comparant
à $9,81 m \cdot s^{-2}$ n'est pas demandé, mais il couronne le sujet : la partie IV existe parce que les balances
des parties II et III mesurent en réalité un poids, et qu'il leur faut un $g$. Avec $u(g)/g \simeq 5\times10^{-3}$, cette
mesure de travaux pratiques serait bien sûr très insuffisante pour une balance de Kibble, qui exige
$10^{-9}$ en relatif — d'où la dernière phrase de l'énoncé sur les gravimètres à suivi interférométrique,
six ordres de grandeur plus loin.

Fin du corrigé — 46 questions traitées.
