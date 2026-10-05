# Corrigé — Épreuve spécifique de physique

Concours commun INP (CCINP), session 2026 — filière TPC, épreuve TPC2P
Physique du pop-corn $\bullet$ Circulations électriques dans l'atmosphère

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de physique de la filière TPC (millésime 2021) : c'est une copie IA, pas un corrigé du jury. Aucune
statistique de réussite, aucune remarque de jury, aucun barème ne peut être invoqué ici; les blocs «
Commentaire du correcteur » ne signalent que les pièges intrinsèques de chaque question, identifiés
par le rédacteur.

**Thème et fil directeur.** Le sujet est composé de deux problèmes indépendants et de longueur
comparable, tous deux construits sur le même geste : modéliser un phénomène familier par un
dispositif de cours, puis confronter le modèle à des mesures réelles lues sur des figures.
Le problème I suit un grain de maïs de la casserole au plafond : diffusion thermique dans une
sphère stratifiée et résistance thermique d'une coquille (partie I), équilibre liquide–vapeur, premier
principe et détente de la vapeur au moment de l'éclatement (partie II), puis établissement de l'équation de d'Alembert acoustique et analyse spectrale du « pop » enregistré (partie III).
Le problème II traite le circuit électrique global de l'atmosphère : théorème de Gauss dans un
condensateur sphérique et estimation de la charge de la Terre (partie I), conduction ionique et
loi d'Ohm locale (partie II), temps de décharge (partie III), magnétostatique et induction pour la
détection des éclairs (partie IV), bilan global (partie V). Le problème II est construit comme une
seule enquête : on estime une charge, on mesure un courant de fuite, on en déduit un temps de
décharge absurdement court, et l'on va chercher le générateur qui recharge le condensateur.

**Carte stratégique** (fondée sur la structure du sujet, aucun barème n'étant connu). Cinquantetrois questions en quatre heures, sans calculatrice : environ quatre minutes et demie par question en
moyenne, ce qui interdit toute digression.
— Deux problèmes indépendants : rien n'oblige à commencer par le premier. Le problème II est plus
proche du cours (Gauss, Ampère, Faraday, filtres du premier ordre) et contient davantage de
questions courtes; c'est un point d'entrée sûr.
— Trois chaînes de calcul à ne pas casser. (i) Q5–Q9 : toute la résistance thermique découle du
signe choisi en Q5; (ii) Q19–Q22 : les trois équations (1), (2), (3) se combinent en une ligne, mais
une erreur de signe en Q20 ou Q21 détruit l'équation d'onde; (iii) Q32 $\rightarrow$ Q41 $\rightarrow$ Q42 $\rightarrow$ Q43 :
la valeur $\tau \simeq 4\cdot10^{2}$ s donnée par l'énoncé en Q43 vérifie a posteriori la lecture graphique de Q32
— il faut s'en servir comme d'un contrôle.
— Neuf questions sont des lectures de figures (Q13, Q14, Q24, Q25, Q31, Q32, Q33, Q39, Q40, Q49,
Q52). Elles ne demandent aucun calcul mais exigent des valeurs relevées avec leur unité et leur
précision, et une phrase de commentaire. Ce sont les questions les plus rentables du sujet et les
plus souvent bâclées.
— Questions de cours pur, à expédier : Q1, Q8, Q10, Q18, Q23 (nom de l'équation), Q29, Q30,
Q34, Q35, Q36, Q44, Q45, Q47.
— Questions les plus techniques : Q7 et Q9 (intégration en sphérique et développement limité), Q17
(bilan énergétique à commenter), Q22 (combinaison des trois équations), Q31 (développement
limité en $z/R_{T}$ dans un graphe semi-logarithmique), Q46 (loi de Faraday avec double dépendance

en $t$).
— Les applications numériques sont toutes faisables de tête : le sujet impose un seul chiffre significatif
dans le problème II et n'utilise que des puissances de dix rondes. Une AN dont le résultat n'est
pas rond signale presque toujours une erreur d'exposant.
## Problème I — Physique du pop-corn

**Partie I — Diffusion thermique dans un grain de maïs**

**Question 1**

**Rédaction.** La conductivité thermique s'exprime en $W \cdot K^{-1} \cdot m^{-1}$ et le produit $\rho c$ en
$J \cdot K^{-1} \cdot m^{-3}$. Donc

$[D_{th}] = \frac{W \cdot K^{-1} \cdot m^{-1}}{J \cdot K^{-1} \cdot m^{-3}} = \frac{J \cdot s^{-1} \cdot K^{-1} \cdot m^{-1}}{J \cdot K^{-1} \cdot m^{-3}} =\Rightarrow D_{th}$ s'exprime en $m^{2} \cdot s^{-1}$

$\square$

**Commentaire du correcteur.** C'est l'unité de tous les coefficients de diffusion (matière, quantité de mouvement, chaleur) : $m^{2} \cdot s^{-1}$, et non $m \cdot s^{-1}$. La retenir dispense de refaire l'analyse et
permet de contrôler la question suivante.

**Question 2**

**Stratégie.** La diffusion thermique dans le grain met en jeu exactement deux paramètres : une
longueur, le rayon $a$, et un coefficient de transport, $D_{th}$. La température extérieure $T_{ext}$ n'intervient
pas dans la durée cherchée : l'équation de la chaleur étant linéaire, changer l'écart de température
multiplie le champ de température par une constante mais ne change pas l'échelle de temps. On
$\alpha \beta$
cherche donc le seul monôme $a D_{th}$ homogène à un temps.
$\alpha \beta 2 -1$
**Rédaction.** Posons $\tau_{diff} = a D_{th}$ avec $\alpha,\beta$ réels. En dimensions, avec $[a] = L$ et $[D_{th}] = L T$ :

$T = L^{\alpha} \bigl(L^{2}T^{-1}\bigr)^{\beta} = L^{\alpha+2\beta} T^{-\beta}.$

L'identification des exposants de $T$ puis de $L$ donne $-\beta = 1$, soit $\beta = -1$, puis $\alpha + 2\beta = 0$, soit
$\alpha = 2$. Le monôme est donc unique et vaut $a^{2}/D_{th}$ :

$\tau_{diff} = \frac{a^{2}}{D_{th}}$ (à un facteur numérique sans dimension près, pris égal à 1)

$\square$

**Commentaire du correcteur.** L'analyse dimensionnelle ne peut jamais fournir le préfacteur
numérique : il faut l'écrire. Le point de méthode à retenir est la loi d'échelle $\tau \propto a^{2}/D$, quadratique
en la taille : diviser l'épaisseur par deux divise la durée par quatre. C'est elle qui explique le tableau 1,
où l'enveloppe (0,1 mm) diffuse en 0,1 s tandis que le germe (3 mm, trente fois plus épais) demande
90 s, soit environ $30^{2} = 900$ fois plus.

**Question 3**

**Rédaction.** Numériquement,

$D_{th} = \frac{\lambda}{\rho c} = \frac{0,2}{1 \cdot 10^{3} \times 2 \cdot 10^{3}} = \frac{0,2}{2 \cdot 10^{6}} = 1 \cdot 10^{-7} m^{2} \cdot s^{-1},$

puis
$\tau_{diff} = \frac{a^{2}}{D_{th}} = \frac{(3 \cdot 10^{-3})^{2}}{1 \cdot 10^{-7}} = \frac{9 \cdot 10^{-6}}{1 \cdot 10^{-7}} =\Rightarrow \tau_{diff} \simeq 90 s$

Cette valeur coïncide avec la durée donnée pour le germe dans le tableau 1, ce qui est cohérent : le
germe est atteint après traversée de tout le rayon du grain.
Le temps de cuisson $t_{cuisson} \sim 60$ s est **du même ordre de grandeur** que $\tau_{diff} \simeq 90$ s. Le régime
permanent n'est donc pas atteint pendant la cuisson :

$t_{cuisson} \lesssim \tau_{diff} :$ le régime de diffusion thermique dans le grain entier n'est **pas** permanent

$\square$

**Commentaire du correcteur.** Le critère est un rapport de durées, pas une impression : le
régime peut être tenu pour permanent si $\tau_{diff} \ll t_{obs}$, ici c'est l'inverse. Répondre « oui » parce
que 90 s « c'est court » est le contresens de la question; toute la partie II du problème repose au
contraire sur le fait que le cœur du grain est encore en train de chauffer quand l'éclatement survient.

**Question 4**

**Rédaction.** Pour l'enveloppe seule, le tableau 1 donne $\tau_{env} = 0,1$ s. Les conditions aux limites
que subit l'enveloppe (température de l'huile, température de l'amande vitreuse sous-jacente) évoluent, elles, sur les durées caractéristiques des zones internes, soit de 7 s à 90 s, et sur la durée de
cuisson $\sim 10^{2}$ s. Le rapport vaut

$\frac{\tau_{env}}{\tau_{grain}} \simeq \frac{0,1}{90} \simeq 10^{-3} \ll 1.$

L'enveloppe rétablit donc son profil stationnaire mille fois plus vite que ses conditions aux limites
ne se déforment : à chaque instant, le champ de température dans l'enveloppe est celui du régime
**stationnaire** correspondant aux températures de bord prises à cet instant.

$\tau_{env} \ll \tau_{grain} =\Rightarrow$ régime quasi-stationnaire dans l'enveloppe

$\square$

**Commentaire du correcteur.** « Quasi-stationnaire » ne signifie pas « stationnaire » : les
températures de bord dépendent encore du temps, c'est seulement le **profil** interne qui suit instantanément. La justification doit comparer deux durées explicitement nommées; invoquer la finesse de
l'enveloppe sans la traduire en durée ne démontre rien.

**Question 5**

**Stratégie.** On raisonne sur le modèle de l'énoncé : une calotte homogène comprise entre deux
sphères concentriques, chauffée par un bain qui l'entoure de manière isotrope. On identifie les invariances de ce problème, on en déduit les variables dont $T$ dépend, puis on applique la loi de Fourier
avec le gradient en sphériques fourni.
**Rédaction.** La géométrie (deux sphères concentriques de centre $O$), le matériau (homogène)
et les conditions aux limites (huile thermostatée entourant le grain, cœur du grain) sont invariants
par toute rotation autour de $O$. Le champ de température, qui est un champ scalaire, possède les
invariances de sa source : $T$ ne dépend donc ni de $\theta$ ni de $\varphi$, et $T = T(r)$ (au sens quasi-stationnaire
de la question 4, $T = T(r,t)$, le temps n'étant qu'un paramètre). Le gradient en sphériques donné
en fin d'énoncé se réduit alors à son terme radial :

$--\rightarrow$
$gradT = \frac{\partial T}{\partial r}\vec{e}_{r} + \frac{1}{r} \frac{\partial T}{\partial\theta}\vec{e}_{\theta} + \frac{1}{rsin\theta} \frac{\partial T}{\partial\varphi}\vec{e}_{\varphi} = \frac{dT}{dr} \vec{e}_{r},$

d'où, par la loi de Fourier,
$\vec{\jmath_{t}}_{h}(M) = -\lambda\frac{dT}{dr} \vec{e}_{r} = j_{th}(r)\vec{e}_{r}$

**Signe.** Le grain est plongé dans une huile plus chaude que lui ( $T_{ext} = 200 \circ$ C, grain initialement
à température ambiante) : la chaleur se propage de l'extérieur vers le cœur, c'est-à-dire vers les $r$
décroissants. Le vecteur densité de courant thermique est donc dirigé selon $-\vec{e}_{r}$ :

$j_{th}(r) < 0$

$\square$

$\Phi_{th} > 0 \vec{e}_{r}$
$M$

intérieur
du grain $r$

$R_{2}$

$R_{1}$

$\vec{\jmath_{t}}_{h}$ enveloppe

**Figure 1** – Modélisation de l'enveloppe (figure 3 de l'énoncé) : coquille homogène entre les rayons
$R_{1}$ (intérieur) et $R_{2}$ (extérieur, $R_{2} = a$). Le flux thermique $\Phi_{th}$ est compté positivement vers le
centre, donc $\vec{\jmath_{t}}_{h}$ est dirigé selon $-\vec{e}_{r}$ et $j_{th}(r) < 0$.

**Commentaire du correcteur.** Deux pièges. D'abord, $\vec{\jmath_{t}}_{h}$ est un vecteur polaire : contrairement au champ magnétique, il appartient aux plans de symétrie, et l'argument correct est celui des
invariances (la symétrie sphérique impose $T = T(r)$), pas un argument de « plan d'antisymétrie ».
Ensuite, le signe demandé n'est pas une convention : il est imposé par la physique (l'huile est plus
chaude que le grain) et il doit rester cohérent avec le sens de $\Phi_{th}$ choisi en Q6 — sans quoi la question
7 donnera un signe faux.

**Question 6**

**Stratégie.** Bilan d'énergie sur la coquille élémentaire comprise entre $r$ et $r+dr$, en régime quasistationnaire et sans terme de source (aucune réaction, aucun chauffage volumique dans l'enveloppe).
**Rédaction.** Notons $\Phi_{th}(r)$ la puissance thermique traversant la sphère de rayon $r$ comptée
positivement vers le centre :

$\Phi_{th}(r) = -\vec{\jmath_{t}}_{h}(r) \cdot \vec{e}_{r} \times 4\pi r^{2} = -4\pi r^{2}j_{th}(r) > 0.$

Appliquons le premier principe au système fermé constitué de la coquille $[r,r + dr]$, de capacité
thermique $dC$, entre $t$ et $t + dt$. Sans travail ni source interne :

$dC \frac{\partial T}{\partial t} = \Phi_{th}(r + dr) - \Phi_{th}(r).$

En régime quasi-stationnaire (question 4), $\partial T/\partial t$ est négligeable dans l'enveloppe : le membre de
gauche est nul au premier ordre. Il reste $\Phi_{th}(r + dr) = \Phi_{th}(r)$ pour tout $r \in [R_{1},R_{2}]$, c'est-à-dire

$\frac{d\Phi_{th}}{dr} = 0 : \Phi_{th}$ est indépendant de $r$

$\square$

**Commentaire du correcteur.** C'est la conservation de l'énergie, et non une propriété de la
géométrie sphérique : ce qui est constant est le flux $\Phi_{th}$, pas la densité de courant $j_{th}$, qui décroît
en $1/r^{2}$. Confondre les deux fait perdre les questions 7 à 9. Le raisonnement échouerait s'il existait
une source volumique dans l'enveloppe; il faut donc dire qu'il n'y en a pas.

**Question 7**

**Rédaction.** D'après la question 6, $\Phi_{th}$ est une constante, donc

$j_{th}(r) = -\frac{\Phi_{th}}{4\pi r^{2}}.$

D'après la question 5, la loi de Fourier s'écrit $j_{th}(r) = -\lambda dT/dr$. En égalant :

$-\lambda\frac{dT}{dr} = -\frac{\Phi_{th}}{4\pi r^{2}} \Leftarrow\Rightarrow \frac{dT}{dr} = \frac{\Phi_{th}}{4\pi\lambda r^{2}}.$

Une primitive de $r \mapsto r^{-2}$ étant $r \mapsto -1/r$, l'intégration entre deux rayons de la calotte donne, avec
$K$ constante d'intégration :
$T(r) = -\frac{\Phi_{th}}{4\pi\lambda} \frac{1}{r} + K$

On retrouve bien la forme imposée par l'énoncé. $\square$

**Commentaire du correcteur.** Contrôle de cohérence indispensable : $dT/dr > 0$ puisque $\Phi_{th} >$
$0$, donc $T$ croît avec $r$ — l'extérieur (l'huile à $200 \circ$ C) est plus chaud que l'intérieur, ce qui est bien
la situation physique. Un candidat qui obtient un signe opposé a inversé la convention de $\Phi_{th}$ en
Q6; il faut le détecter ici, pas trois questions plus loin. Noter aussi que $T$ n'est pas affine en $r$,
contrairement au cas d'un mur plan : c'est la géométrie sphérique qui produit le $1/r$.

**Question 8**

**Rédaction.** Par définition de la résistance thermique, l'écart de température aux bornes de la
calotte est proportionnel au flux qui la traverse :

$\Delta T = T(R_{2}) - T(R_{1}) = R_{th} \Phi_{th} =\Rightarrow R_{th} = \frac{\Delta T}{\Phi_{th}} = \frac{T(R_{2}) - T(R_{1})}{\Phi_{th}}$

Les correspondances électrocinétiques sont :

grandeur thermique analogue électrique relation

écart de température $\Delta T$ (K) tension $U$ (V)
flux thermique $\Phi_{th}$ (W) intensité $I$ (A)
résistance thermique $R_{th}$ ( $K \cdot W^{-1}$) résistance $R$ ( $\Omega$)

$\Delta T = R_{th} \Phi_{th} \leftarrow\rightarrow U = RI$ (loi d'Ohm)

$\square$

**Commentaire du correcteur.** L'analogie n'est pas décorative : c'est elle qui autorise, en Q11,
à associer deux résistances en série. Elle repose sur deux faits, à citer : le flux thermique se conserve
comme l'intensité (Q6), et l'écart de température s'additionne comme la tension. Unité à ne pas
oublier : $K \cdot W^{-1}$.

**Question 9**

**Stratégie.** On évalue $\Delta T$ avec l'expression de $T(r)$ obtenue en Q7, puis on met le résultat sous
la forme d'une résistance de mur plan grâce au fait que l'épaisseur de l'enveloppe est très petite
devant le rayon du grain.
**Rédaction.** D'après la question 7,

$\bigl( \bigr) \bigl( \bigr)$
$\Delta T = T(R_{2}) - T(R_{1}) = -\frac{\Phi_{th}}{4\pi\lambda} \frac{1}{R_{2}} - \frac{1}{R_{1}} = \frac{\Phi_{th}}{4\pi\lambda} \frac{1}{R_{1}} - \frac{1}{R_{2}} ,$

d'où, avec la définition de la question 8 :

$\bigl( \bigr)$
$Rth = \frac{1}{4\pi\lambda} \frac{1}{R_{1}} - \frac{1}{R_{2}} = \frac{R_{2} - R_{1}}{4\pi\lambda R_{1}R_{2}}$

Cette quantité est positive puisque $R_{1} < R_{2}$, ce qui est cohérent avec $\Delta T > 0$ et $\Phi_{th} > 0$.
Le tableau 1 donne l'épaisseur de l'enveloppe, $e = R_{2} - R_{1} = 0,1$ mm, pour un grain de rayon
$R_{2} = a = 3,0$ mm; donc $R_{1} = 2,9$ mm et

$\frac{e}{a} = \frac{0,1}{3,0} \simeq 3 \cdot 10^{-2} \ll 1.$

Au premier ordre en $e/a$ on peut alors confondre $R_{1}R_{2} = 2,9 \times 3,0 = 8,7 mm^{2}$ avec $a^{2} = 9,0 mm^{2}$
(écart de 3 %), et il vient

$R_{th} \simeq \frac{e}{\lambda S}$ avec $e = R_{2} - R_{1}$ et $S = 4\pi R_{1}R_{2} \simeq 4\pi a^{2}$

Numériquement, $S \simeq 4\pi(3 \cdot 10^{-3})^{2} \simeq 1,1 \cdot 10^{-4} m^{2}$ et

$R_{th} \simeq \frac{1 \cdot 10^{-4}}{0,2 \times 1,1 \cdot 10^{-4}} \simeq 5 K \cdot W^{-1}.$

$\square$

**Commentaire du correcteur.** Commenter était demandé : $e/a \simeq 3\%$, la courbure de l'enveloppe est négligeable et l'on retrouve exactement la résistance d'un mur plan d'épaisseur $e$ et de
section $S$ égale à la surface du grain. C'est le point de la question. Deux pièges : $S = 4\pi R_{1}R_{2}$ est
une moyenne géométrique des deux surfaces, pas leur moyenne arithmétique (l'approximation les
confond, mais l'expression exacte doit être écrite); et l'application numérique doit être faite avec $\lambda$
en $W \cdot K^{-1} \cdot m^{-1}$ et les longueurs en mètres, faute de quoi le résultat est faux d'un facteur $10^{3}$.

**Question 10**

**Rédaction.** La loi de Newton s'écrit $\Phi_{th} = h[T_{ext} -T_{S}]S_{S}$, c'est-à-dire $T_{ext} -T_{S} = \Phi_{th}/(hS_{S})$ :
l'écart de température entre le bain et la surface du grain est proportionnel au flux échangé. Par
identification avec $\Delta T = R\Phi_{th}$ :
$R_{cc} = \frac{1}{hS_{S}}$

$\square$

**Commentaire du correcteur.** Le coefficient $h$ s'exprime en $W \cdot K^{-1} \cdot m^{-2}$, donc $R_{cc}$ bien en
$K \cdot W^{-1}$ : le contrôle d'homogénéité prend une ligne et sécurise la question suivante. Attention, $S_{S}$
est la surface d'échange, pas un volume : l'oubli de $S_{S}$ est l'erreur la plus fréquente sur cette formule.

**Question 11**

**Stratégie.** On identifie la topologie de l'association en repérant ce qui est commun aux deux «
dipôles » thermiques : si c'est le flux, ils sont en série; si c'est l'écart de température, ils sont en
dérivation.
**Rédaction.** Le même flux $\Phi_{th}$ traverse successivement l'interface huile/grain, puis l'épaisseur de
l'enveloppe : il n'y a ni accumulation ni dérivation entre les deux (régime quasi-stationnaire, Q6).
Les deux écarts de température s'additionnent :

$T_{ext} - T(R_{1}) = \{[T_{ext}\}-\{ T_{S}\}]+\{[T_{S} -\}T\{(R_{1})\}] = (R_{cc} + R_{th})\Phi_{th}.$

$Rcc\Phi_{th} R_{th}\Phi_{th}$
Les deux résistances sont donc en série, exactement comme deux résistors parcourus par la même
intensité. Avec $S \simeq S_{S} = 4\pi a^{2}$ (question 9, l'enveloppe étant mince) :

$\bigl( \bigr)$
$R_{eq} = R_{cc} + R_{th} \simeq \frac{1}{hS_{S}} + \frac{e}{\lambda S_{S}} = \frac{1}{S_{S}} \frac{1}{h} + \frac{e}{\lambda}$

$\square$

$\Phi_{th}$ (identique dans les deux résistances)
$R_{cc} = \frac{1}{hS_{S}} Rth = \frac{e}{\lambda S_{S}}$

$Text TS T(R_{1})$

**Figure 2** – Schéma électrique équivalent de l'échange huile $\rightarrow$ intérieur du grain : convection à la
surface puis conduction dans l'enveloppe, traversées par le même flux, donc en série.

**Commentaire du correcteur.** La justification série/dérivation est la moitié de la question : il
faut dire pourquoi (même flux, écarts de température qui s'ajoutent), pas seulement « c'est en série
». L'approximation « approchée » annoncée par l'énoncé est le remplacement de $S = 4\pi R_{1}R_{2}$ par
$S_{S} = 4\pi a^{2}$, légitime au vu de $e/a \simeq 3\%$; il faut la signaler.

**Question 12**

**Stratégie.** Le grain se comporte, à l'échelle globale, comme un système du premier ordre : une
capacité thermique $C = mc$ chargée à travers la résistance $R_{eq}$, de constante de temps $\tau = R_{eq}C$. Il
suffit alors de montrer que $R_{eq}$ n'est pas la même d'un grain à l'autre.
**Rédaction.** D'après la question 11,

$\bigl( \bigr)$
$R_{eq} \simeq \frac{1}{S_{S}} \frac{1}{h} + \frac{e}{\lambda} .$

Cette résistance dépend de deux grandeurs individuelles du grain : l'épaisseur $e$ de son enveloppe et
sa surface $S_{S} = 4\pi a^{2}$. Or ces deux grandeurs sont des caractéristiques biologiques, dispersées d'un
grain à l'autre : les valeurs de l'énoncé sont d'ailleurs présentées comme des « valeurs arrondies »
pour un rayon « moyen ». Une variation relative $\delta e/e$ de l'épaisseur entraîne

$\frac{\delta R_{eq}}{R_{eq}} = \frac{e/\lambda}{+} \frac{\delta e}{e},$ et une variation $\frac{\delta R_{eq}}{R_{eq}} = -2 \frac{\delta a}{a}$ pour le rayon.
$\frac{1}{h} \frac{e}{\lambda}$

Le flux reçu $\Phi_{th} = (T_{ext} -T)/R_{eq}$ et la constante de temps $\tau = R_{eq} mc$ de la montée en température
varient donc de grain à grain. La température de l'amande farineuse atteint donc le seuil de $175 \circ$ C
(question 13) à des instants différents :

$e$ et $a$ varient d'un grain à l'autre, donc $R_{eq}$ et la date d'éclatement aussi

$\square$

**Commentaire du correcteur.** L'énoncé impose de raisonner « en étudiant seulement l'enveloppe » : la réponse doit donc porter sur $e$ (et accessoirement sur $a$ via $S_{S}$), et non sur la teneur
en eau ou sur la position dans la casserole, qui sont hors du cadre demandé. Une réponse purement
littéraire (« les grains sont tous différents ») ne vaut rien; il faut désigner la grandeur du modèle
qui varie et le mécanisme par lequel elle décale la date d'éclatement.

**Partie II — Éclatement et saut du grain de maïs**

**Question 13**

**Stratégie.** Deux lectures graphiques enchaînées. La figure 4 convertit le seuil de pression en
seuil de température; la figure 5 convertit ce seuil de température en date, en suivant la courbe de
la zone où se trouve l'eau, c'est-à-dire l'amande farineuse (« riche en eau » selon l'énoncé).
**Rédaction.** Première lecture (figure 4). La rupture est déclenchée lorsque la pression de vapeur
atteint $P_{r} = 9$ bar. L'ordonnée $9$ bar coupe la courbe $P_{sat}(T)$ à

$T_{r} \simeq 175 \circ C ($ soit $T_{r} \simeq 448 K).$

Seconde lecture (figure 5). L'eau liquide est confinée dans l'amande farineuse. La courbe « amande
farineuse » atteint $175 \circ$ C à
$t_{éclatement} \simeq 1,3 \cdot 10^{2} s \simeq 2$ min

$\square$

$15 200$
$175$
) $12$
ra $Pr = 9$ bar ) $140$
b( $9 \circ$ C
$t$ (
$a 100$
$P^{s} 6 Tr \simeq 175^{\circ}$ C $T e_{nveloppe}$
$3 60 a_{mande farineuse}^{amande vitreuse}$
$t \simeq 125$ s $g_{erme}$ **/** $c_{œur}$
$0 20$
$0 50 100 150 200 0 50 100 150 200$
$T (^{\circ}$ C) $t$ (s)

**Figure 3** – Construction de la question 13, reconstruite à partir des figures 4 et 5 de l'énoncé. À
gauche : le seuil $P_{r} = 9$ bar fixe $T_{r} \simeq 175^{\circ}$ C. À droite : l'amande farineuse atteint cette température
vers $t \simeq 125$ s. Les plateaux valent respectivement $195$, $190$, $\simeq 185$ et $\simeq 175 \circ$ C.

**Commentaire du correcteur.** Commenter était demandé. Deux remarques s'imposent.
D'abord la cohérence : $t_{éclatement} \simeq 125$ s vaut environ trois fois la durée caractéristique de diffusion
dans l'amande farineuse ( $\tau_{diff} = 45$ s), ce qui est bien l'ordre de grandeur attendu pour approcher
un régime établi, et l'ordre de grandeur des temps de cuisson observés (une à deux minutes). Ensuite
le choix de la courbe : lire la date sur l'enveloppe (qui atteint $175 \circ$ C en une fraction de seconde)
donnerait $t \simeq 0,1$ s, absurde; c'est bien la zone où se trouve l'eau qui commande l'éclatement, et
l'énoncé le précise. Enfin, une lecture graphique se donne avec sa précision : $t = (1,3 \pm 0,1) \cdot 10^{2}$ s.

**Question 14**

**Rédaction.** Première question. Comparons, à l'instant $t \simeq 125$ s, chaque courbe de la figure 5
à son plateau :

— enveloppe ( $\tau_{diff} = 0,1$ s $\ll t$) : $T \simeq 195 \circ$ C, plateau atteint depuis longtemps — régime permanent;
— amande vitreuse ( $\tau_{diff} = 7$ s, soit $t \simeq 18\tau$) : $T \simeq 190 \circ$ C, plateau atteint — régime permanent;
— amande farineuse ( $\tau_{diff} = 45$ s, soit $t \simeq 2,8\tau$) : $T \simeq 175 \circ$ C alors que le plateau vaut $\simeq 185 \circ$ C
— encore en régime transitoire;
— germe ( $\tau_{diff} = 90$ s, soit $t \simeq 1,4\tau$) : $T \simeq 138 \circ$ C pour un plateau $\simeq 175 \circ$ C — nettement en
régime transitoire.
Non : seules l'enveloppe et l'amande vitreuse ont atteint le régime permanent

**Seconde question.** Modélisons la montée en température d'une zone par la réponse d'un système
du premier ordre, $T(t) = T_{\infty} - (T_{\infty} - T_{0})e^{-t/\tau_{diff}}$, où $T_{0}$ est la température initiale et où $T_{\infty}$ croît
avec la température du bain. La date $t_{r}$ à laquelle le seuil $T_{r}$ est franchi vérifie

$\bigl( \bigr)$
$t_{r} = \tau_{diff} ln \frac{T_{\infty} - T_{0}}{T_{\infty} - T_{r}} .$

La durée $\tau_{diff} = \ell^{2}/D_{th}$ (où $\ell$ est l'épaisseur de la zone considérée) ne dépend pas de la température
du bain : élever $T_{ext}$ élève seulement $T_{\infty}$. Or

$\bigl( \bigr)$
$\frac{dt_{r}}{dT_{\infty}} = \tau_{diff} \frac{1}{T_{\infty} - T_{0}} - \frac{1}{T_{\infty} - T_{r}} < 0$ car $T_{r} > T_{0} =\Rightarrow T_{\infty} - T_{r} < T_{\infty} - T_{0}.$

La date d'éclatement est donc une fonction **décroissante** de la température de l'huile :

Oui : augmenter $T_{ext}$ raccourcit la durée nécessaire à l'éclatement

$\square$

**Commentaire du correcteur.** Le piège de la seconde question est de croire qu'augmenter $T_{ext}$
« accélère la diffusion » : c'est faux, la diffusivité $D_{th}$ et donc $\tau_{diff}$ sont inchangés (aux variations
près de $\lambda$, $\rho$, $c$ avec la température, hors du modèle). Ce qui change, c'est l' **amplitude** de la montée :
le seuil est franchi plus tôt sur une courbe plus haute. La justification par la dérivée ci-dessus est
courte et décisive. En pratique, la température du bain est limitée par la dégradation de l'huile et
par le brûlage du grain, dont le modèle ne rend pas compte.

**Question 15**

**Rédaction.** La vapeur est traitée comme un gaz parfait occupant $V_{0}$ à la température $T_{r}$ et à
la pression $P_{r}$ :
$n = \frac{P_{r}V_{0}}{RT_{r}} = \frac{9 \cdot 10^{5} \times 1 \cdot 10^{-7}}{4 \cdot 10^{3}} = \frac{9 \cdot 10^{-2}}{4 \cdot 10^{3}} = 2,25 \cdot 10^{-5} mol,$

puis

$m_{vap} = nM_{H2O} = 2,25 \cdot 10^{-5} \times 18 \cdot 10^{-3} =\Rightarrow m_{vap} \simeq 4 \cdot 10^{-7} kg = 0,4 mg$

**Comparaison.** Le grain, de masse $m = 100$ mg, contient initialement $0,10 \times 100 = 10$ mg d'eau
liquide. Le rapport vaut
$\frac{m_{vap}}{m_{eau}} = \frac{0,4}{10} = 4 \cdot 10^{-2} = 4 \%.$

$\square$

**Commentaire du correcteur.** Le commentaire attendu est physique, pas arithmétique : seuls
quelques pour cent de l'eau du grain sont vaporisés au moment de l'éclatement, l'essentiel reste
liquide. C'est précisément ce qui permet à la pression de suivre la courbe de vapeur saturante de
la figure 4 : tant qu'il reste du liquide, l'équilibre liquide–vapeur impose $P = P_{sat}(T)$, et c'est
le liquide restant qui alimentera la détente. Piège de calcul : $RT_{r}$ est fourni comme un **produit**
( $4\cdot10^{3} Pa \cdot m^{3} \cdot mol^{-1}$), il ne faut pas chercher à en extraire $T_{r}$ ; et $9$ bar valent $9\cdot10^{5}$ Pa, pas $9\cdot10^{3}$.

**Question 16**

**Stratégie.** Le travail des forces de pression reçu par un système fermé dont le volume varie s'écrit
$W = -\int P_{ext} dV$ . Le sujet ne fournit ni la pression extérieure, ni le coefficient $\gamma$ de la vapeur : le
seul modèle chiffrable avec les données est celui d'une détente pour laquelle la vapeur reste décrite
par l'équation d'état à la température $T_{r}$. On calcule alors le travail correspondant, qui majore en
valeur absolue le travail réellement fourni par la vapeur (une détente brutale fournit toujours moins
que la détente réversible correspondante).
**Rédaction.** Le système $\{$ vapeur d'eau $\}$ est fermé (l'énoncé précise que la vapeur n'a pas le
temps de s'échapper) et sa quantité de matière $n$ est celle de la question 15. En modélisant la
détente comme quasi-statique et isotherme à $T_{r}$ (la vapeur reste au contact de l'eau liquide et de
l'amidon, qui jouent le rôle de thermostat pendant la détente), la pression du gaz vaut $P = nRT_{r}/V$
à chaque instant, et

$W = -\int_{V0}^{5V0} P dV = -\int_{V0}^{5V0} \frac{nRT_{r}}{V} dV = -nRT_{r} ln \frac{5V_{0}}{V_{0}} =\Rightarrow W = -P_{r}V_{0} ln5$
$\bigl( \bigr)$

en utilisant $nRT_{r} = P_{r}V_{0}$. Numériquement, avec $ln5 = ln10 - ln2 \simeq 2,30 - 0,69 = 1,61$ :

$W = -9 \cdot 10^{5} \times 1 \cdot 10^{-7} \times 1,61 = -9 \cdot 10^{-2} \times 1,61 =\Rightarrow W \simeq -1,4 \cdot 10^{-1} J$

Le signe est négatif : le système fournit du travail au milieu extérieur en se détendant, ce qui est
bien le sens physique de l'éclatement. $\square$

**Commentaire du correcteur.** Trois points de vigilance. (i) Le signe : « travail reçu par la
vapeur » lors d'une détente est négatif; encadrer une valeur positive est une faute de convention,
même si c'est la valeur absolue qui servira en Q17. (ii) Le modèle doit être annoncé. Une détente
réellement brutale contre la seule atmosphère donnerait $\vert W\vert = P_{atm} \times 4V_{0} \simeq 4 \cdot 10^{-2}$ J : trois
fois moins, mais le même ordre de grandeur et la même conclusion en Q17. En revanche, écrire
$\vert W\vert = P_{r} \times 4V_{0} = 3,6 \cdot 10^{-1}$ J serait thermodynamiquement inconsistant, car cela ferait fournir
au gaz plus que le travail réversible, ce qui est impossible. (iii) $ln5$ se calcule sans calculatrice par
$ln10 - ln2$.

**Question 17**

**Rédaction.** Si tout le travail fourni par la vapeur était converti en énergie mécanique du grain,
l'énergie cinétique communiquée serait entièrement convertie en énergie potentielle de pesanteur au
sommet de la trajectoire :

$\vert W\vert = mg h =\Rightarrow h = \frac{\vert W\vert}{mg} = \frac{1,4 \cdot 10^{-1}}{100 \cdot 10^{-6} \times 10} = \frac{1,4 \cdot 10^{-1}}{1,0 \cdot 10^{-3}}$

$h \simeq 1,4 \cdot 10^{2} m$

Commentaire. Un pop-corn réel saute de quelques centimètres à quelques dizaines de centimètres,
soit $10^{-1}$ m environ : l'estimation surestime la hauteur de trois ordres de grandeur. L'hypothèse «
tout le travail est converti en énergie mécanique du grain » est donc massivement fausse; elle fournit
une borne supérieure, rien de plus. (Le modèle le plus défavorable de la question 16, $\vert W\vert \simeq 4\cdot10^{-2}$ J,
donnerait encore $h \simeq 40$ m : la conclusion ne dépend pas du modèle choisi.)

Autres formes d'énergie. Le travail fourni par la vapeur se répartit essentiellement en :
— énergie cinétique de la vapeur elle-même, éjectée à grande vitesse par la brèche — c'est le poste
dominant, et il ne contribue au saut que par la petite fraction correspondant à la « poussée »
sur le grain;
— énergie acoustique rayonnée dans l'air : c'est exactement le « pop » étudié en partie III;

— travail de rupture de l'enveloppe et travail de déformation irréversible de l'amidon, qui se dilate
en mousse (le volume est multiplié par 5) : déformation plastique, pas élastique;
— énergie interne : la vapeur se refroidit en se détendant, et l'énergie dissipée par les frottements
visqueux (dans l'huile, dans l'air) finit en chaleur.
$\square$

**Commentaire du correcteur.** La question demande trois choses — l'expression, la valeur, le
commentaire — et la troisième est celle qui distingue les copies : un résultat de $10^{2}$ m doit être signalé
comme aberrant et confronté à l'observation courante. Attention à l'AN : $m = 100$ mg $= 1\cdot10^{-4}$ kg.
Une erreur de conversion (mg $\rightarrow$ kg) déplace le résultat de trois décades et rend le commentaire
incohérent.

**Partie III — Étude du « pop » du pop-corn**

**Question 18**

**Rédaction.** L'approximation acoustique consiste à traiter l'onde sonore comme une petite perturbation d'un fluide au repos, et à linéariser les équations autour de cet état. Concrètement, on
suppose que les champs perturbés sont des infiniment petits d'ordre 1 :
$\vert p_{1}(x,t)\vert \ll P_{0}, \vert\mu_{1}(x,t)\vert \ll \mu_{0}, \vert\frac{\partial\xi}{\partial t}\vert \ll c, \vert\frac{\partial\xi}{\partial x}\vert \ll 1,$

et l'on ne conserve, dans toutes les équations, que les termes du premier ordre en ces quantités :
tout produit de deux perturbations est négligé. On admet en outre que l'évolution du fluide est
isentropique (pas de dissipation ni de conduction thermique à l'échelle d'une période), ce qui donne
la relation (3), et le poids est négligé devant les forces de pression.

perturbations du premier ordre autour du repos, équations linéarisées

$\square$

**Commentaire du correcteur.** C'est une question de cours en une réponse en trois points :
petitesse relative des perturbations, linéarisation, caractère isentropique. Se contenter de « l'amplitude est faible » est insuffisant : c'est la linéarisation qui est l'objet de l'approximation, et c'est elle
qui autorise, en Q19 à Q22, à jeter systématiquement les termes croisés.

**Question 19**

**Rédaction.** À l'instant $t$, la tranche qui occupait $[x,x + dx]$ au repos est limitée par les deux
abscisses
$x + \xi(x,t)$ et $x + dx + \xi(x + dx,t).$

Sa longueur est donc
$\ell(t) = \bigl[x + dx + \xi(x + dx,t)\bigr] - \bigl[x + \xi(x,t)\bigr] = dx + \bigl[\xi(x + dx,t) - \xi(x,t)\bigr] = dx + \frac{\partial\xi}{\partial x} dx + o(dx),$

par développement de Taylor au premier ordre en $dx$. La section $S$ étant inchangée (mouvement
purement unidimensionnel) :
$\bigl( \bigr)$
$d\tau = S \ell(t) \simeq S dx 1 + \frac{\partial\xi}{\partial x}$

$\square$

**Commentaire du correcteur.** La dilatation locale du fluide, $\partial\xi/\partial x$, est la grandeur centrale
de toute la partie : c'est elle qui pilote la variation de masse volumique (Q20) et donc la surpression.
Il faut écrire le développement de Taylor, pas seulement en donner le résultat; et remarquer que
$d\tau <> Sdx$ selon le signe de $\partial\xi/\partial x$ : le fluide est localement dilaté ou comprimé.

**Question 20**

**Rédaction.** La tranche de fluide est un système fermé : la masse qu'elle contient est la même
au repos et en mouvement. Au repos, $dm = \mu_{0} S dx$; en mouvement, $dm = \mu(x,t)d\tau$. En utilisant
la question 19 :

$\bigl( \bigr)$
$\mu_{0} S dx = \bigl(\mu_{0} + \mu_{1}\bigr)S dx 1 + \frac{\partial\xi}{\partial x} \Leftarrow\Rightarrow \mu_{0} = \mu_{0} + \mu_{1} + \mu_{0}\frac{\partial\xi}{\partial x} + \mu_{1}\frac{\partial\xi}{\partial x} .$

o $\{_{rd}\}_{r}\{_{e} \}_{2}$

Le dernier terme est un produit de deux quantités du premier ordre : il est négligeable dans le cadre
de l'approximation acoustique (Q18). Il reste

$\mu_{1}(x,t) \simeq -\mu_{0} \frac{\partial\xi}{\partial x}$ (1)

$\square$

**Commentaire du correcteur.** Le signe est le point sensible : une dilatation ( $\partial\xi/\partial x > 0$)
diminue la masse volumique. Un signe faux ici se propage jusqu'à Q22 et donne une équation sans
solution propagative. Il faut aussi dire explicitement que le système est fermé — c'est ce qui autorise
à écrire la conservation de la masse sous cette forme.

**Question 21**

**Stratégie.** On applique le théorème de la quantité de mouvement à la tranche de fluide, système
fermé de masse constante $dm = \mu_{0}S dx$, dans le référentiel terrestre supposé galiléen. Les seules forces
retenues sont les forces de pression exercées sur les deux faces (le poids est négligé par hypothèse; il
n'y a pas de viscosité dans ce modèle).
**Rédaction.** L'accélération de la particule de fluide, repérée par son étiquette $x$, est $\partial^{2}\xi/\partial t^{2}$. Les
faces de gauche et de droite sont respectivement situées en $x + \xi(x,t)$ et $x + dx + \xi(x + dx,t)$; les
forces de pression qui s'y exercent valent $+P\bigl(x + \xi,t\bigr)S \vec{e}_{x}$ et $-P\bigl(x + dx + \xi,t\bigr)S \vec{e}_{x}$. Le théorème
de la quantité de mouvement projeté sur $\vec{e}_{x}$ donne

$\mu_{0}S dx \frac{\partial^{2}\xi}{\partial t^{2}} = S\Bigl[P\bigl(x + \xi,t\bigr) - P\bigl(x + dx + \xi,t\bigr)\Bigr] = -S \frac{\partial P}{\partial x} dx + o(dx).$

Or $P(x,t) = P_{0} + p_{1}(x,t)$ avec $P_{0}$ uniforme, donc $\partial P/\partial x = \partial p_{1}/\partial x$, qui est déjà du premier
ordre : évaluer cette dérivée en $x + \xi$ plutôt qu'en $x$ n'introduit qu'une correction du second ordre,
négligeable. Après simplification par $S dx$ :

$\mu_{0} \frac{\partial^{2}\xi}{\partial t^{2}} \simeq - \frac{\partial p_{1}}{\partial x}$ (2)

$\square$

$\frac{\xi(x,t)}{)S}$

$P(x+\xi,t \xi(x + dx,t) P(x+dx+\xi,t)S$

$x x + dx x$

**Figure 4** – Tranche de fluide (figure 7 de l'énoncé) et bilan des forces de pression de la question
21 : la résultante, dirigée vers les pressions décroissantes, vaut $-S (\partial p_{1}/\partial x)dx$.

**Commentaire du correcteur.** Trois exigences : préciser le système et sa masse (constante,
$\mu_{0}Sdx$ — utiliser $\mu d\tau$ compliquerait inutilement, et c'est le même au premier ordre); faire apparaître
la différence des forces de pression sur les deux faces, seule responsable de l'accélération; justifier
que la position réelle des faces ( $x+\xi$ au lieu de $x$) ne change rien au premier ordre. C'est ce dernier
point que l'énoncé souligne en rappelant que $x$ n'est qu'une étiquette.

**Question 22**

**Stratégie.** Les trois relations lient trois inconnues $\xi$, $\mu_{1}$, $p_{1}$. On élimine $\xi$ et $\mu_{1}$ pour ne garder
que $p_{1}$ : (1) et (3) donnent $\partial\xi/\partial x$ en fonction de $p_{1}$, et (2) dérivée par rapport à $x$ fait apparaître
exactement cette quantité.
**Rédaction.** En égalant (1) et (3) :

$-\mu_{0}\frac{\partial\xi}{\partial x} = \mu_{0}\chi_{s} p_{1} \Leftarrow\Rightarrow \frac{\partial\xi}{\partial x} = -\chi_{s} p_{1}.$

Dérivons (2) par rapport à $x$. Les fonctions étant supposées de classe $\mathcal{C}^{2}$, le théorème de Schwarz
permet d'intervertir les dérivations $\partial^{2}/\partial t^{2}$ et $\partial/\partial x$ :

$\mu_{0} \frac{\partial^{2}}{\partial t^{2}} \frac{\partial\xi}{\partial x} = -\frac{\partial p_{1}}{\partial x^{2}}.$
$\bigl( \bigr) 2$

En y reportant $\partial\xi/\partial x = -\chi_{s}p_{1}$, avec $\chi_{s}$ et $\mu_{0}$ constants :

$2 2 2 2$
$-\mu_{0}\chi_{s} \frac{\partial p_{1}}{\partial t^{2}} = -\frac{\partial p_{1}}{\partial x^{2}} \Leftarrow\Rightarrow \frac{\partial p_{1}}{\partial x^{2}} - \mu_{0}\chi_{s} \frac{\partial p_{1}}{\partial t^{2}} = 0.$

$2 2$
En identifiant avec la forme imposée $\frac{\partial p_{1}}{\partial x^{2}} - \frac{1}{c^{2}} \frac{\partial p_{1}}{\partial t^{2}} = 0$ :

$\frac{1}{c^{2}} = \mu_{0}\chi_{s}$ soit $c = \sqrt{0 s}\frac{1}{\mu \chi}$

$\square$

**Commentaire du correcteur.** L'interversion des dérivées doit être justifiée (théorème de
Schwarz, fonctions supposées suffisamment régulières) : c'est le seul point technique de la question. Il faut aussi remarquer que $\mu_{0}$ et $\chi_{s}$ sont des constantes de l'état de repos — les sortir des
dérivées est légitime, ce qui ne serait pas le cas de $\mu(x,t)$. Enfin, $c$ est bien définie car $\chi_{s} > 0$ (un
fluide se comprime quand on le comprime) et $\mu_{0} > 0$.

**Question 23**

**Rédaction.** Nom. Il s'agit de l'équation de d'Alembert (équation d'onde) à une dimension, sans
dispersion ni atténuation; ses solutions sont les superpositions d'ondes progressives $f(t - x/c)$ et
$g(t + x/c)$.
Homogénéité. La relation (3), $\mu_{1} = \mu_{0}\chi_{s}p_{1}$, montre que $\chi_{s}$ est l'inverse d'une pression, puisque
$\mu_{1}/\mu_{0}$ est sans dimension : $[\chi_{s}] = Pa^{-1} = kg^{-1} \cdot m \cdot s^{2}$. Alors

$-_{3} -_{1} 2 2 -_{2} \bigl[ \bigr] -_{1}$
$[\mu_{0}\chi_{s}] = kg \cdot m \times kg \cdot m \cdot s = s \cdot m =\Rightarrow \sqrt{0 s}\frac{1}{\mu \chi} = m \cdot s .$

$c$ est bien homogène à une vitesse.
Valeur. Dans l'air, dans les conditions usuelles (1 bar, $20 \circ$ C) :

$c \simeq 3,4 \cdot 10^{2} m \cdot s^{-1}$

Durée de propagation. Pour $d = 34$ cm :
$\Delta t_{prop} = \frac{d}{c} = \frac{0,34}{340} =\Rightarrow \Delta t_{prop} \simeq 1,0 \cdot 10^{-3} s = 1 ms$

Commentaire. Cette durée est cinquante fois plus courte que la durée du « pop » elle-même ( $\Delta t \simeq$
$50$ ms, question 24) : le retard de propagation est négligeable devant la durée du signal, et le
microphone placé à quelques dizaines de centimètres enregistre le son sans décalage notable ni
déformation. La synchronisation avec la caméra rapide (figure 8) reste donc valable. On peut ajouter
que $34$ cm est précisément la longueur d'onde $\lambda = c/f_{0} = 340/1000$ m associée à la fréquence centrale
$f_{0} = 1$ kHz : le microphone est placé à une longueur d'onde de la source, donc déjà en champ lointain
à cette fréquence. $\square$

**Commentaire du correcteur.** La question en contient quatre : nom, homogénéité, valeur,
estimation chiffrée avec commentaire — les quatre doivent apparaître. Le contrôle d'homogénéité
doit partir de la définition de $\chi_{s}$ donnée par (3) et non d'une formule apprise. Enfin, « commenter
» signifie ici comparer $1$ ms à une autre durée du problème; donner la valeur sans la comparer ne
répond pas.

**Question 24**

**Rédaction.** Sur la figure 8, la double flèche notée « pop » délimite la bouffée sonore : elle s'étend
d'environ $t_{1} \simeq 105$ ms à $t_{2} \simeq 155$ ms. D'où

$\Delta t = t_{2} - t_{1} \simeq 50 ms = 5,0 \cdot 10^{-2} s.$

La lecture des deux bornes sur ce graphe, sur lequel le signal se fond progressivement dans le bruit
de fond, est incertaine; on est certain de trouver la durée dans l'intervalle $[40; 60]$ ms, soit une
demi-largeur $\Delta = 10$ ms. La règle rappelée en fin d'énoncé donne alors
$\Delta$
$u(\Delta t) = \sqrt{3} \simeq 0,6\Delta = 0,6 \times 10 ms =\Rightarrow \Delta t = (50 \pm 6) ms , u(\Delta t) \simeq 6 ms$

$\square$

**Commentaire du correcteur.** L'incertitude ne se devine pas : il faut annoncer $\surd$ l plage de
$\frac{a}{3}$
lecture $[\Delta t-\Delta, \Delta t+\Delta]$ que l'on estime sûre, puis appliquer la formule fo $\surd$ u nie $u = \Delta/$ . Donner
$\frac{r}{3}$
« $\Delta t = 50$ ms » sans incertitude, ou écrire $u(\Delta t) = \Delta$ (en oubliant le ), sont les deux fautes
classiques. Le résultat doit être présenté avec un seul chiffre significatif sur l'incertitude et un arrondi
cohérent de la valeur.

**Question 25**

**Rédaction.** La relation temps–fréquence $\Delta f \cdot \Delta t \simeq 1$ donne
$\Delta f = \frac{1}{\Delta t} = \frac{1}{5,0 \cdot 10^{-2}} =\Rightarrow \Delta f \simeq 20 Hz$

$\Delta f$ est un quotient : la formule d'incertitude composée rappelée en fin d'énoncé s'applique, le numérateur $1$ étant exact ( $u(1) = 0$) :

$\frac{u(\Delta f)}{\Delta f} = \frac{u(\Delta t)}{\Delta t} = \frac{6}{50} = 0,12 =\Rightarrow u(\Delta f) = 20 \times 0,12 = 2,4 Hz$

$\Delta f = (20 \pm 2) Hz$
$\square$

**Commentaire du correcteur.** Le point de méthode est que les incertitudes relatives se
conservent par passage à l'inverse : $\Delta f$ et $\Delta t$ ont la même incertitude relative, 12 %. Attention à
ne pas écrire $u(\Delta f) = 1/u(\Delta t)$, qui n'a aucun sens dimensionnel.

**Question 26**

**Rédaction.** Le critère de Nyquist–Shannon impose une fréquence d'échantillonnage strictement
supérieure au double de la plus haute fréquence présente dans le signal : $F_{E} > 2f_{max}$. Le spectre du
« pop » est centré sur $f_{0} = 1$ kHz et large de $\Delta f \simeq 20$ Hz seulement, donc

$f_{max} \simeq f_{0} + \frac{\Delta f}{2} \simeq 1,0 \cdot 10^{3} + 10 \simeq 1,0 kHz,$

la largeur étant négligeable devant la fréquence centrale ( $\Delta f/f_{0} = 2\%$). D'où

$F_{E,min} = 2f_{max} \simeq 2,0 kHz$

$\square$

**Commentaire du correcteur.** Il faut justifier le passage de $f_{0}$ à $f_{max}$ : c'est la fréquence
maximale du spectre, pas la fréquence centrale, qui entre dans le critère — ici les deux coïncident à
1 % près, mais l'argument doit être écrit. En pratique on prend une marge confortable ( $F_{E} \sim 10f_{0}$)
pour ne pas travailler à la limite du repliement.

**Question 27**

**Rédaction.** Le nombre de points acquis est le produit de la fréquence d'échantillonnage par la
durée d'acquisition :

$N_{min} = F_{E,min} \times T_{aq} = F_{E,min} \times 2\Delta t = 2,0 \cdot 10^{3} \times 2 \times 5,0 \cdot 10^{-2} = 2,0 \cdot 10^{3} \times 0,10$

$N_{min} \simeq 2,0 \cdot 10^{2}$ points

$\square$

**Commentaire du correcteur.** Deux cents points seulement : l'enregistrement complet du « pop
» tient dans un fichier minuscule, ce qui justifie la remarque de l'énoncé sur la quantité d'information.
Piège d'énoncé : $T_{aq} = 2\Delta t$, soit $0,10$ s et non $0,05$ s; oublier le facteur 2 divise le résultat par deux.

**Question 28**

**Rédaction.** L'analyse spectrale d'un signal acquis pendant une durée $T_{aq}$ ne peut pas distinguer
deux fréquences séparées de moins de
$\delta f = \frac{1}{T_{aq}} :$

c'est la résolution fréquentielle du spectre, c'est-à-dire l'écart entre deux points successifs de l'axe
des fréquences. Avec $T_{aq} = 2\Delta t = 0,10$ s, on a déjà $\delta f = 10$ Hz, à comparer à la largeur à mesurer
$\Delta f \simeq 20$ Hz : le pic n'est décrit que par deux ou trois points. Diminuer $T_{aq}$ augmente $\delta f$ et

la résolution $\delta f = 1/T_{aq}$ se dégrade : $\Delta f$ n'est plus mesurable

$\square$

**Commentaire du correcteur.** Il faut bien séparer les deux paramètres de l'acquisition, que la
succession Q26–Q28 met précisément en regard : $F_{E}$ fixe la fréquence maximale observable (critère
de Shannon, repliement), $T_{aq}$ fixe la résolution $\delta f = 1/T_{aq}$. Répondre « on risque le repliement de
spectre » est un contresens : le repliement dépend de $F_{E}$, que la question ne modifie pas.

## Problème II — Circulations électriques dans l'atmosphère

**Partie I — Modélisation du condensateur terrestre**

**Question 29**

**Stratégie.** On applique le principe de Curie : le champ possède les invariances de la distribution,
et il appartient aux plans de symétrie de celle-ci (le champ électrique est un vecteur polaire, ou «
vrai vecteur »).
**Rédaction.** Invariances. La distribution est constituée de deux sphères concentriques uniformément chargées, de centre $O$. Elle est donc invariante par toute rotation autour de $O$. En coordonnées
sphériques, aucune des composantes du champ ne peut dépendre de $\theta$ ni de $\varphi$ :

$\vec{E}(M) = \vec{E}(r).$

Symétries. Soit $\Pi$ un plan quelconque contenant $O$ et $M$. C'est un plan de symétrie de la distribution
de charges (une sphère uniformément chargée est symétrique par rapport à tout plan diamétral). Le
champ électrique étant un vecteur polaire, $\vec{E}(M)$ appartient à tout plan de symétrie passant par
$M$ : $\vec{E}(M)$ appartient donc à l'intersection de tous les plans contenant la droite $(OM)$, c'est-à-dire
à la droite $(OM)$ elle-même. D'où
$\vec$
$\frac{E(M) = E(r)\vec e_{r}}{e rayon r (R \leq r \leq}$

Signe. La charge intérieure à la sphère d $T R_{T} +h$) est la seule charge de la Terre,
soit $-Q$ avec $Q > 0$ : le champ est dirigé vers les charges négatives, donc vers le centre, selon $-\vec{e}_{r}$ :

$E(r) < 0$

$\square$

**Commentaire du correcteur.** La rédaction attendue distingue nettement les deux arguments :
les invariances disent de quelles variables le champ dépend, les symétries disent quelle est sa direction.
Les mélanger est l'erreur la plus fréquente. Il faut aussi préciser que $\vec{E}$ est un vrai vecteur (il
appartient aux plans de symétrie) — le raisonnement sera exactement inverse en Q44 pour $\vec{B}$, qui
est un pseudo-vecteur.

**Question 30**

**Rédaction.** Surface de Gauss. On choisit la sphère $\Sigma$ de centre $O$ et de rayon $r$, avec $R_{T} \leq$
$r \leq R_{T} + h$, orientée vers l'extérieur. Ce choix est dicté par la question 29 : sur $\Sigma$, $\vec{E} = E(r)\vec{e}_{r}$ est
normal à la surface et de norme constante.
Flux. $\int_{\Sigma}\int \vec{E} \cdot d\vec{S} = E(r) \times 4\pi r^{2}$ (surface fermée).

Charge intérieure. $\Sigma$ n'englobe que la Terre : $Q_{int} = -Q$.

Théorème de Gauss.

$E(r)4\pi r^{2} = \frac{Q_{int}}{\epsilon_{0}} = \frac{-Q}{\epsilon_{0}} =\Rightarrow E(r) = -\frac{Q}{4\pi\epsilon_{0}r^{2}}$

On retrouve bien $E(r) < 0$, conformément à la question 29. $\square$

ionosphère $+Q$

$\vec{E}$

Terre
$-Q$

$R_{T}$

$\Sigma$ (rayon $r$)

**Figure 5** – Surface de Gauss de la question 30 : sphère $\Sigma$ concentrique, de rayon $r$ compris entre $R_{T}$
et $R_{T}+h$. Le champ, radial et de norme uniforme sur $\Sigma$, est dirigé vers la Terre chargée négativement :
$E(r) < 0$.

**Commentaire du correcteur.** Trois éléments sont exigibles et souvent escamotés : le choix
motivé de la surface, le calcul du flux utilisant le résultat de Q29 (sinon le flux ne se factorise pas), et
l'identification de la charge intérieure — c'est ici que le signe se joue. La charge $+Q$ de l'ionosphère
est extérieure à $\Sigma$ : elle ne contribue pas au flux (mais elle contribue bien au champ à l'extérieur du
condensateur, où le champ total est nul).

**Question 31**

**Stratégie.** La figure 11a porte l'altitude $z$ en ordonnée et $log(-E)$ en abscisse. On exprime donc
$log(-E)$ en fonction de $z$ à partir du résultat de Q30, puis on développe au premier ordre en $z/R_{T}$
pour obtenir la relation entre les deux grandeurs effectivement portées sur le graphe.
**Rédaction.** Au point d'altitude $z$, $r = R_{T} + z$ et, d'après la question 30,

$\bigl( \bigr)^{-2}$
$-E = \frac{Q}{4\pi\epsilon_{0}(R_{T} + z)^{2}} = \frac{Q}{4\pi\epsilon_{0}R^{2}} 1 + \frac{z}{R_{T}} ,$

$\{_{= -}\}_{E}\{_{0 >}^{T}\}_{0}$

où $-E_{0}$ est la valeur au sol. En prenant le logarithme décimal :

$\bigl( \bigr) \bigl( \bigr)$
$log(-E) = log(-E_{0}) - 2log 1 + \frac{z}{R_{T}} = log(-E_{0}) - \frac{2}{ln10} ln 1 + \frac{z}{R_{T}} .$

Le développement limité fourni, $ln(1 + x) = x + o(x)$, donne au premier ordre en $z/R_{T}$ :

$log(-E) \simeq log(-E_{0}) - \frac{2}{ln10} \frac{z}{R_{T}} \Leftarrow\Rightarrow z \simeq \frac{R_{T} ln10}{2} log(-E_{0}) - log(-E)$
$\Bigl[ \Bigr]$

Le modèle prévoit donc que $z$ est une fonction affine et décroissante de $log(-E)$ : dans le plan semilogarithmique de la figure 11a, les points doivent se répartir le long d'une droite de pente négative,
autrement dit $\vert E\vert$ doit diminuer quand l'altitude augmente. C'est bien ce que montre le nuage de
mesures, qui passe de $-E \simeq 40 V \cdot m^{-1}$ vers $z = 1,5$ km à $-E \simeq 5 V \cdot m^{-1}$ vers $z = 10$ km, de façon
globalement monotone et alignée. Le modèle est donc globalement compatible avec l'allure observée.
$\square$

**Commentaire du correcteur.** L'énoncé écrit « globalement compatible », et le mot est choisi :
la compatibilité porte sur le sens de variation et sur le caractère affine, pas sur la pente. Un candidat

attentif remarquera d'ailleurs que la pente prédite, $R_{T} ln10/2 \simeq 7 \cdot 10^{3}$ km par décade, est gigantesque : le modèle purement géométrique prévoit une variation relative de $\vert E\vert$ de $2z/R_{T} \simeq 3 \cdot 10^{-3}$,
soit $0,3\%$ sur 10 km, alors que la mesure montre une décroissance d'un facteur 8. La géométrie
sphérique n'explique donc pas l'amplitude de la décroissance. La partie II du problème en donne la
vraie cause : l'atmosphère est conductrice et traversée par une densité de courant $j$ pratiquement
indépendante de l'altitude, si bien que $\vert E\vert = j/\gamma$ décroît exactement comme la conductivité $\gamma$ croît
(figure 12a). C'est aussi ce qui réconcilie les $2 \cdot 10^{2} V \cdot m^{-1}$ mesurés au sol (question 32) avec les
$40 V \cdot m^{-1}$ relevés dès $1,5$ km d'altitude : la décroissance est réelle, mais elle n'est pas d'origine
géométrique. Signaler cet écart est un plus; l'ignorer n'est pas sanctionnable puisque la question ne
demande qu'une compatibilité d'allure.

**Question 32**

**Rédaction.** Lecture. Dans la zone O1 de la figure 11b (temps calme, $0 \leq t \leq 2$ min), la courbe
donne $-E$ compris entre $0,13$ et $0,19 kV/m$, soit avec un seul chiffre significatif :

$-E(R_{T}) \simeq 0,2 kV \cdot m^{-1} = 2 \cdot 10^{2} V \cdot m^{-1}$ soit $E(R_{T}) \simeq -2 \cdot 10^{2} V \cdot m^{-1}$

Le champ est dirigé vers le sol, conformément à la question 29.
Charge de la Terre. La question 30 appliquée en $r = R_{T}$ donne $\vert E(R_{T})\vert = Q/(4\pi\epsilon_{0}R_{T}^{2})$, soit

$2 R_{T}^{2} \vert E(R_{T})\vert$
$Q = 4\pi\epsilon_{0}R_{T} \vert E(R_{T})\vert = = \frac{(6 \cdot 10^{6})^{2} \times 2 \cdot 10^{2}}{9 \cdot 10^{9}} = \frac{3,6 \cdot 10^{13} \times 2 \cdot 10^{2}}{9 \cdot 10^{9}} = \frac{7,2 \cdot 10^{15}}{9 \cdot 10^{9}},$
$\frac{1}{4\pi\epsilon_{0}}$

$Q \simeq 8 \cdot 10^{5} C$ soit une charge de la Terre $- Q \simeq -8 \cdot 10^{5} C$
$\square$

**Commentaire du correcteur.** Deux vérifications s'imposent. L'unité d'abord : la figure 11b est
graduée en $kV/m$, un facteur $10^{3}$ que l'on perd facilement — et qui se paierait d'un facteur $10^{3}$ sur
$Q$. La cohérence ensuite : la question 43 donne $\tau \simeq 4\cdot10^{2}$ s, et la question 41 donnera $I \simeq 2\cdot10^{3}$ A;
comme $\tau = Q/I$, la valeur attendue est $Q = \tau I = 4\cdot10^{2}\times2\cdot10^{3} = 8\cdot10^{5}$ C. La lecture graphique est
donc validée a posteriori par l'énoncé lui-même : c'est le seul contrôle disponible et il faut y penser.
Enfin, le signe : la Terre porte $-Q$, la valeur encadrée pour $Q$ est positive.

**Question 33**

**Rédaction.** La figure 11b porte en ordonnée la quantité $-E$. En temps calme (zone O1 ), $-E \simeq$
$+0,2 kV/m > 0$, donc $E < 0$ : le champ est dirigé vers le sol ($-\vec{e}_{r}$), comme le prévoit le modèle du
condensateur chargé négativement en surface.
À partir de $t \simeq 2$ min la courbe décroît régulièrement, s'annule vers $t \simeq 4$ min, puis devient
négative et le reste, atteignant $-E \simeq -2,5 kV/m$ pendant l'orage. Or
$-E < 0 \Leftarrow\Rightarrow E > 0 \Leftarrow\Rightarrow \vec{E}$ dirigé selon $+ \vec{e}_{r},$ c'est-à-dire vers le haut.

Le vecteur champ électrique a donc bien changé de sens :

le champ s'inverse vers $t \simeq 4$ min, quand $- E$ passe par zéro (zone O2 )
$\square$

**Commentaire du correcteur.** Le piège est l'ordonnée : c'est $-E$ qui est tracé, si bien qu'une
ordonnée positive correspond à un champ dirigé vers le bas. Répondre « le champ s'inverse au début
de l'orage (zone O3 ) » est une erreur de lecture : l'annulation se produit nettement plus tôt, dès
la zone O2 . Physiquement, cette inversion signale que la base du nuage, chargée négativement, est
passée au-dessus du capteur et domine localement la charge de la Terre — c'est le même mécanisme
qui, à l'échelle globale, va recharger le condensateur (parties IV et V).

**Partie II — Courant ionique atmosphérique par beau temps**

**Question 34**

**Rédaction.** La force de frottement fluide $\vec{F}_{f} = -\lambda\vec{v}$ est une force, donc

$[\lambda] = \frac{[F]}{[v]} = \frac{N}{m \cdot s^{-1}} = \frac{kg \cdot m \cdot s^{-2}}{m \cdot s^{-1}} =\Rightarrow \lambda$ s'exprime en $kg \cdot s^{-1}$

$\square$

**Commentaire du correcteur.** L'unité peut aussi s'écrire $N \cdot s \cdot m^{-1}$, mais l'énoncé demande
l'unité SI, donc en unités de base : $kg \cdot s^{-1}$. On notera que $m/\lambda$ est homogène à un temps : c'est la
constante de temps de la question 35.

**Question 35**

**Rédaction.** Système : un ion de masse $m$ et de charge $+e$. Référentiel : terrestre, supposé
galiléen. Forces : la force électrique $e\vec{E}$ et le frottement $-\lambda\vec{v}$ (le poids et la force magnétique sont
négligés par hypothèse). La deuxième loi de Newton s'écrit

$m\frac{d\vec v}{dt} = e\vec{E} - \lambda\vec{v} =\Rightarrow \frac{d\vec v}{dt} + \frac{\lambda}{m}\vec{v} = \frac{e}{m}\vec{E}$

C'est une équation différentielle linéaire du premier ordre, de constante de temps $\tau_{ion} = m/\lambda$. $\square$

**Commentaire du correcteur.** Le référentiel et le bilan des forces doivent être écrits : ce sont
eux qui justifient l'équation, et l'énoncé prend soin de préciser ce qu'on néglige. Attention à la
charge : l'énoncé étudie ici un ion positif ( $+e$); le cas de l'anion sera traité à la question 38.

**Question 36**

**Rédaction.** Le champ $\vec{E}$ étant supposé stationnaire, la solution générale est la somme d'une
exponentielle décroissante $\propto e^{-t/\tau_{ion}}$ et de la solution particulière constante. Après quelques $\tau_{ion} =$
$m/\lambda$, le régime permanent est atteint : $d\vec{v}/dt = \vec{0}$, d'où

$\vec{v}_{\ell} = \frac{e}{\lambda} \vec{E}$

La vitesse limite est colinéaire au champ et de même sens (l'ion est positif). $\square$

**Commentaire du correcteur.** Dire que la vitesse limite s'obtient en annulant la dérivée est
correct, mais il faut préciser pourquoi elle est atteinte : le régime transitoire s'amortit exponentiellement avec la constante de temps $m/\lambda$, extrêmement courte pour un ion dans l'air. C'est cette
hypothèse que l'énoncé formule ensuite (« on suppose que les ions se déplacent à la vitesse limite »).

**Question 37**

**Rédaction.** Les cations, de densité particulaire $n$ et de charge $+e$, transportent une densité
volumique de courant $\vec{\jmath_{c}} = n(+e)\vec{v}_{\ell}$. Avec la question 36 :

$\vec{\jmath_{c}} = ne \frac{e}{\lambda}\vec{E} = \frac{ne^{2}}{\lambda} \vec{E}$

$\square$
**Commentaire du correcteur.** On reconnaît la loi d'Ohm locale $\vec{\jmath} = \gamma\vec{E}$ avec la conductivité
cationique $\gamma_{c} = ne^{2}/\lambda$ : c'est cette identification qui servira aux questions 39 et 40, et il vaut la
peine de l'écrire dès maintenant.

**Question 38**

**Rédaction.** Pour un anion, de charge $-e$ et de même coefficient de frottement, la question 36
donne la vitesse limite
$\vec{v}_{\ell,a} = \frac{-e}{\lambda} \vec{E},$

opposée à celle des cations : les anions montent quand les cations descendent. La densité de courant
associée vaut
$\vec{\jmath}_{a} = n(-e)\vec{v}_{\ell,a} = n(-e) \times \frac{-e}{\lambda}\vec{E} = \frac{ne^{2}}{\lambda} \vec{E} = \vec{\jmath_{c}}.$

Les deux contributions sont donc identiques, et non opposées : charge et vitesse changent toutes
deux de signe. En sommant :
$\vec{\jmath} = \vec{\jmath}_{a} +\vec{\jmath_{c}} = 2 \frac{ne^{2}}{\lambda} \vec{E}$

$\square$

**Commentaire du correcteur.** C'est le point de physique de la question : deux porteurs de
charges opposées se déplaçant en sens opposés produisent des courants de même sens. Écrire $\vec{\jmath} = \vec{0}$
est l'erreur attendue. Le résultat s'interprète comme une loi d'Ohm locale de conductivité totale
$\gamma = \gamma_{a} + \gamma_{c} = 2ne^{2}/\lambda$. Comme $\vec{E}$ est descendant ( $E(z) < 0$ selon $\vec{e}_{z}$), le courant l'est aussi : c'est
bien le « courant descendant de l'ionosphère vers la Terre par beau temps » annoncé en introduction.

**Question 39**

**Rédaction.** La question 38 montre que chaque famille d'ions obéit à la loi d'Ohm locale :

$\vec{\jmath}_{a} = \gamma_{a}\vec{E}, \vec{\jmath_{c}} = \gamma_{c}\vec{E},$ avec $\gamma_{a} = \gamma_{c} = \frac{ne^{2}}{\lambda}.$

Les auteurs ont donc, à chaque altitude, multiplié la conductivité mesurée par la valeur du champ
mesurée à la même altitude, toutes deux portées sur la figure 12a :

$j_{a}(z) = \gamma_{a}(z)\vert E(z)\vert$ et $j_{c}(z) = \gamma_{c}(z)\vert E(z)\vert$

Vérification sur deux altitudes (figure 12a, échelles logarithmiques, $\gamma$ en unités de $10^{-14} S \cdot m^{-1}$) :
— $z = 3$ km : $\gamma_{a} \simeq 8 \cdot 10^{-14} S \cdot m^{-1}$ et $\vert E\vert \simeq 25 V \cdot m^{-1}$, d'où $j_{a} \simeq 2 \cdot 10^{-12} A \cdot m^{-2}$ ;
— $z = 10$ km : $\gamma_{a} \simeq 4 \cdot 10^{-13} S \cdot m^{-1}$ et $\vert E\vert \simeq 5 V \cdot m^{-1}$, d'où $j_{a} \simeq 2 \cdot 10^{-12} A \cdot m^{-2}$.
On retrouve dans les deux cas la valeur de la figure 12b. $\square$

**Commentaire du correcteur.** La question demande d'expliquer comment, donc de nommer la
loi utilisée (loi d'Ohm locale) et de dire que le produit est fait altitude par altitude. La vérification
chiffrée sur deux points n'est pas exigée mais elle est décisive : elle montre que $\gamma$ est multipliée par 5
quand $\vert E\vert$ est divisé par 5, de sorte que le produit $j$ reste constant — c'est exactement pourquoi les
points de la figure 12b s'alignent sur une verticale. Ce n'est pas un hasard : en régime stationnaire,
le courant qui traverse l'atmosphère se conserve.

**Question 40**

**Rédaction.** La figure 12b donne, pour toutes les altitudes, des points dispersés autour de la
droite verticale « densité $j$ moyenne », située à

$j_{a} \simeq j_{c} \simeq 2 \cdot 10^{-12} A \cdot m^{-2}.$

La densité totale mesurée vaut donc

$j_{mes} = j_{a} + j_{c} \simeq 2 \cdot 10^{-12} + 2 \cdot 10^{-12} = 4 \cdot 10^{-12} A \cdot m^{-2}.$

$j_{mes} \simeq 4 \cdot 10^{-12} A \cdot m^{-2} = j :$ la valeur annoncée est compatible avec la mesure

$\square$

**Commentaire du correcteur.** Le seul piège est d'oublier que la figure porte $j_{a}$ et $j_{c}$ séparément : la densité totale est leur somme, conformément à la question 38. Lire « $4\cdot10^{-12}$ » directement
sur le graphe, où rien n'est tracé à cette valeur, serait une lecture fausse. On peut ajouter que la
dispersion des points ( $\pm25 \%$ environ) rend l'accord tout à fait satisfaisant à un chiffre significatif.

**Partie III — Décharge du condensateur terrestre**

**Question 41**

**Rédaction.** La densité de courant est supposée uniforme sur toute la surface terrestre et normale
à celle-ci. L'intensité qui atteint le sol est donc le flux de $\vec{\jmath}$ à travers $S_{T}$ :

$I = j S_{T} = 4 \cdot 10^{-12} \times 5 \cdot 10^{14} =\Rightarrow I = 2 \cdot 10^{3} A = 2 kA$

$\square$

**Commentaire du correcteur.** L'AN doit être menée en puissances de dix : $4 \times 5 = 20$ et
$10^{-12} \times 10^{14} = 10^{2}$, donc $I = 20 \cdot 10^{2} = 2 \cdot 10^{3}$ A. Deux kiloampères en permanence à l'échelle de
la planète : l'ordre de grandeur mérite d'être souligné, il est comparable au courant d'un poste de
soudage industriel — mais réparti sur toute la surface du globe.

**Question 42**

**Rédaction.** Par définition, l'intensité est le débit de charge à travers la surface : $I = \vert\frac{dq}{dt}\vert$. En

supposant $I$ constant pendant toute la décharge, la charge $Q$ initialement portée par la Terre est
neutralisée au bout de la durée $\tau$ telle que

$Q = \int_{0}^{\tau} I dt = I \tau =\Rightarrow \tau = \frac{Q}{I}$

$\square$

**Commentaire du correcteur.** Il s'agit d'un modèle à courant constant, pas d'une décharge
exponentielle de type $RC$ : la durée obtenue est le temps qu'il faudrait pour évacuer toute la charge
au débit actuel, ce qui en fournit un ordre de grandeur (une décharge $RC$ réelle aurait d'ailleurs la
même constante de temps $\tau = Q/I$ à l'instant initial). Il faut préciser cette hypothèse.

**Question 43**

**Rédaction.** Avec $Q \simeq 8 \cdot 10^{5}$ C (question 32) et $I \simeq 2 \cdot 10^{3}$ A (question 41) :

$\tau = \frac{Q}{I} = \frac{8 \cdot 10^{5}}{2 \cdot 10^{3}} = 4 \cdot 10^{2} s,$

en accord avec la valeur annoncée par l'énoncé, ce qui valide la lecture graphique de la question 32.

$\tau \simeq 4 \cdot 10^{2} s \simeq 7 min$

Conclusion sur la modélisation. Sept minutes : le condensateur terrestre devrait être entièrement
déchargé en quelques minutes. Or le champ électrique de beau temps est observé en permanence,

partout sur le globe, et l'énoncé précise dès l'introduction que la différence de potentiel entre les
armatures reste constante.

le modèle du condensateur isolé est incomplet : il manque une recharge permanente

Le modèle n'est pas faux pour autant : il fournit les bons ordres de grandeur de $Q$, de $I$ et de $\tau$. Il
est simplement ouvert — le condensateur est alimenté par un générateur, et la partie IV va montrer
que ce générateur, ce sont les orages. $\square$

**Commentaire du correcteur.** La question ne demande pas de recalculer $\tau$ (l'énoncé le donne)
mais d'en tirer une conclusion sur la modélisation. Répondre « le modèle est faux » est insuffisant
et même inexact : il faut dire ce qui manque, et pourquoi l'observation le prouve (permanence du
champ $\gg \tau$). Refaire le calcul reste utile : il constitue le seul contrôle de la lecture graphique de
Q32.

**Partie IV — Recharge du condensateur terrestre**

**Question 44**

**Stratégie.** Même méthode qu'en Q29, avec une différence essentielle : le champ magnétique
est un pseudo-vecteur, il est donc orthogonal aux plans de symétrie de la distribution de courants.
L'ARQS, invoquée par l'énoncé, permet d'appliquer à chaque instant les résultats de la magnétostatique, le temps n'intervenant que comme un paramètre.
**Rédaction.** Invariances. La distribution est un fil rectiligne infini d'axe $Oz$ parcouru par $i(t)$ :
elle est invariante par translation le long de $Oz$ et par rotation autour de $Oz$. En coordonnées
cylindriques, les composantes de $\vec{B}$ ne dépendent donc ni de $z$ ni de $\theta$ :

$\vec{B} = \vec{B}(d,t).$

Symétries. Soit $\Pi$ le plan contenant le point $M$ et l'axe $Oz$, c'est-à-dire le plan $(M,\vec{e}_{r},\vec{e}_{z})$. Le courant
est entièrement contenu dans $\Pi$ : c'est un plan de symétrie de la distribution de courants. Le champ
magnétique étant un pseudo-vecteur, il est orthogonal en tout point de $\Pi$ à ce plan de symétrie.
Donc $\vec{B}(M)$ est porté par $\vec{e}_{\theta}$ :
$\vec{B} = B(d,t)\vec{e}_{\theta}$

$\square$

**Commentaire du correcteur.** Il faut dire explicitement « le champ magnétique est un pseudovecteur, donc orthogonal aux plans de symétrie » : c'est la règle inverse de celle de la question 29,
et l'appliquer à l'envers donne un champ radial, ce qui est faux. Deuxième point, propre à cette
question : l'ARQS. Le courant dépend du temps; l'analyse ci-dessus est celle de la magnétostatique
et n'est légitime que parce que l'énoncé précise que l'ARQS est vérifiée (propagation instantanée à
l'échelle du dispositif).

**Question 45**

**Rédaction.** On applique le théorème d'Ampère, valable dans l'ARQS, au contour $\mathcal{C}$ circulaire
de rayon $d$, centré sur le fil, contenu dans un plan perpendiculaire à $Oz$, orienté selon $+\vec{e}_{\theta}$ (le vecteur
normal associé par la règle de la main droite est alors $+\vec{e}_{z}$, dans le sens du courant ascendant).
D'après la question 44, $\vec{B}$ est tangent à $\mathcal{C}$ et de norme constante sur $\mathcal{C}$ :

$\oint_{\mathcal{C}}$
$\vec{B} \cdot d\vec{\ell} = B(d,t) \times 2\pi d = \mu_{0} I_{enlacé} = \mu_{0} i(t),$

d'où
$\vec{B} = \frac{\mu_{0} i(t)}{2\pi d} \vec{e}_{\theta}$

$\square$

**Commentaire du correcteur.** Trois éléments indispensables : le choix du contour justifié par
la question 44 (sinon la circulation ne se factorise pas), l'orientation du contour cohérente avec le
sens du courant (elle fixe le signe), et la mention de l'ARQS, sans laquelle le théorème d'Ampère
sous cette forme ne s'applique pas à un courant variable. Noter que $B$ décroît en $1/d$ : c'est ce qui
empêchera, en Q50, de séparer la distance de l'intensité.

**Question 46**

**Stratégie.** Le flux à travers la bobine dépend du temps par $i(t)$ seulement, la géométrie ( $N$, $S_{1}$,
$\alpha$, $d$) étant fixe. On calcule le flux, puis on applique la loi de Faraday-Lenz.
**Rédaction.** Le champ étant supposé uniforme sur la (petite) surface du détecteur, le flux à
travers les $N$ spires vaut

$\Phi(t) = N \vec{B} \cdot \vec{S}_{1} = N B(d,t)S_{1} cos\alpha = N S_{1} \frac{\mu_{0} i(t)}{2\pi d} cos\alpha,$

$\alpha$ étant l'angle entre $\vec{S}_{1}$ et $\vec{B}$ (porté par $\vec{e}_{\theta}$). La loi de Faraday-Lenz donne alors, $N$, $S_{1}$, $d$ et $\alpha$ étant
constants :
$e_{1}(t) = -\frac{d\Phi}{dt} = -N S_{1} \frac{\mu_{0}}{2\pi d} cos\alpha \frac{di(t)}{dt}$

$e_{1}(t) = -NS_{1}\frac{\mu_{0}}{2\pi d} \frac{di(t)}{dt} f(\alpha)$ avec $f(\alpha) = cos\alpha$

$\square$

**Commentaire du correcteur.** La seule dépendance temporelle est celle de $i$ : il faut le dire
avant de dériver, sinon on est tenté de dériver aussi $d$ ou $\alpha$. Le facteur $N$ ne doit pas être oublié (flux
total à travers les $N$ spires), non plus que le signe $-$ de la loi de Faraday. Le résultat est essentiel
pour la suite : la tension mesurée est proportionnelle à $di/dt$, et non à $i$ — d'où la nécessité d'un
intégrateur (Q47–Q48).

**Question 47**

**Stratégie.** On compare les comportements asymptotiques des deux circuits (le condensateur
est équivalent à un interrupteur ouvert en très basse fréquence, à un fil en très haute fréquence) et
ceux des deux fonctions de transfert. On peut aussi conclure directement par diviseur de tension, les
fonctions de transfert du premier ordre étant exigibles.
**Rédaction.** Filtre $A$ (résistance en série, condensateur en dérivation, sortie aux bornes de $C$).
Diviseur de tension :
$\frac{1}{jC\omega}$
$H_{A} = \frac{C}{R Z_{C}}\frac{Z}{+} = = \frac{1}{1 + jRC\omega}.$
$R + \frac{1}{jC\omega}$

Asymptotiquement : à basse fréquence$,_{\frac{Z}{éq}^{C}} \rightarrow \infty$, aucun courant ne circule, aucune tension ne chute
dans $R$ et $v_{s} = v_{e}$ (gain $1$); à haute fr uence, $Z_{C} \rightarrow 0$, le condensateur court-circuite la sortie et
$v_{s} \rightarrow 0$. C'est un passe-bas.

Filtre $B$ (condensateur en série, résistance en dérivation, sortie aux bornes de $R$) :

$H_{B} = \frac{R}{R +} = \frac{jRC\omega}{1 + jRC\omega}.$
$\frac{1}{jC\omega}$

À basse fréquence le condensateur bloque le courant continu, $v_{s} \rightarrow 0$; à haute fréquence il se comporte
comme un fil et $v_{s} \rightarrow v_{e}$. C'est un passe-haut.

Comme $\vert H_{1}\vert \rightarrow 1$ en $\omega \rightarrow 0$ et $\rightarrow 0$ en $\omega \rightarrow \infty$, tandis que $\vert H_{2}\vert \rightarrow 0$ en $\omega \rightarrow 0$ et $\rightarrow 1$ en
$\omega \rightarrow \infty$ :
$H_{1} = \frac{1}{1 + jRC\omega} \leftarrow\rightarrow$ filtre $A ; H_{2} = \frac{jRC\omega}{1 + jRC\omega} \leftarrow\rightarrow$ filtre $B$

$\square$

$R C$

$v_{e} C v_{s} v_{e} R v_{s}$

Filtre $A$ : passe-bas, $H_{1}$ Filtre $B$ : passe-haut, $H_{2}$

**Figure 6** – Les deux filtres de la figure 14 et leur identification. À gauche, la sortie est prise aux
bornes du condensateur (court-circuit en haute fréquence) : passe-bas. À droite, elle est prise aux
bornes de la résistance, le condensateur bloquant le continu : passe-haut.

**Commentaire du correcteur.** L'énoncé demande explicitement un raisonnement asymptotique : il faut donc énoncer les deux comportements limites du condensateur et les gains correspondants, et non se contenter du calcul du diviseur de tension (même s'il est plus rapide et parfaitement
recevable). Attention à ne pas raisonner sur les déphasages : les deux fonctions de transfert se distinguent d'abord par leur gain en $\omega = 0$.

**Question 48**

**Rédaction.** Un intégrateur est un système dont la sortie est proportionnelle à la primitive de
l'entrée : $v_{s} = \frac{1}{K} \int v_{e} dt$, ce qui, en régime sinusoïdal forcé, correspond à une fonction de transfert

$H = \frac{1}{jK\omega}$ (l'intégration divise par $j\omega$).

Or, pour $RC\omega \gg 1$,
$H_{1} = \frac{1}{1 + jRC\omega} R_{C}\simeq_{\omega\gg1} \frac{1}{jRC\omega},$

tandis que $\frac{H}{H}_{2} \rightarrow 1$ (le filtre $B$ est alors un simple suiveur; c'est en basse fréquence qu'il devient
dérivateur, $2 \simeq jRC\omega$).

Le filtre $A ($ passe-bas$, H_{1})$ est intégrateur pour $\omega \gg \frac{1}{RC},$ c'est-à-dire $f \gg f_{c} = \frac{1}{2\pi RC}$

Usage. La tension $e_{1}(t)$ mesurée est proportionnelle à $di/dt$ (question 46) : en la faisant passer dans
ce filtre, on récupère un signal proportionnel à $i(t)$, ce qui est bien le but annoncé par l'énoncé. $\square$

**Commentaire du correcteur.** Deux exigences : caractériser l'intégrateur par $H \propto 1/(j\omega)$
avant de comparer, et préciser le domaine de fréquence — une réponse « le passe-bas » sans le
domaine ne répond qu'à moitié. Le prix à payer est visible sur l'expression : dans ce domaine le
gain vaut $1/(RC\omega) \ll 1$, le signal intégré est fortement atténué. C'est le compromis classique de
l'intégrateur passif.

**Question 49**

**Stratégie.** Les deux bobines sont perpendiculaires; le rapport de leurs tensions élimine tous les
facteurs communs ( $N$, $S_{1}$, $d$, $di/dt$) et ne dépend plus que de l'orientation du champ, via la relation
admise $tan\alpha = e_{2}/e_{1}$. Il suffit donc de relever les deux amplitudes.

**Rédaction.** Sur la figure 15b (calibre $1$ V/div), les deux tensions ont la même forme et sont
presque superposées; au sommet du pic principal on relève

$e_{1} \simeq 2,3 V$ et $e_{2} \simeq 2,1 V,$

d'où
$tan\alpha = \frac{e_{2}}{e_{1}} \simeq \frac{2,1}{2,3} \simeq 0,9 =\Rightarrow \alpha \simeq 42^{\circ} \simeq 45^{\circ}$

(l'incertitude de lecture, de l'ordre de $0,1$ V sur chaque amplitude, se traduit par quelques degrés
sur $\alpha$).
Direction du champ. Par définition, $\alpha$ est l'angle entre le vecteur surface $\vec{S}_{1}$ de la première bobine
— dont l'orientation dans le repère du sol est connue, le détecteur étant fixe — et le champ $\vec{B}$ :

$\vec{B}$ est dans le plan $(\vec{S}_{1},\vec{S}_{2})$ et fait un angle $\alpha \simeq 42^{\circ}$ avec $\vec{S}_{1}$

c'est-à-dire, à quelques degrés près, la bissectrice des deux bobines. Comme $\vec{B}$ est porté par $\vec{e}_{\theta}$
(question 44), la direction de l'éclair, portée par $\vec{e}_{r}$, est perpendiculaire à $\vec{B}$ : le détecteur fournit
ainsi l'azimut de l'éclair, à $180^{\circ}$ près. $\square$

**Commentaire du correcteur.** Le rapport $e_{2}/e_{1}$ est indépendant de $d$ et de $di/dt$ : c'est
précisément ce qui rend la mesure de direction possible, et c'est cette remarque qui prépare la
question 50. Deux erreurs à éviter : conclure $\alpha = 45^{\circ}$ exactement sans relever les amplitudes (les
deux courbes ne sont pas confondues, $e_{1} > e_{2}$), et confondre la direction de $\vec{B}$ avec celle de l'éclair
— elles sont perpendiculaires.

**Question 50**

**Rédaction.** D'après la question 46, l'amplitude mesurée vaut

$\vert e_{1}(t)\vert = NS_{1}\frac{\mu_{0}}{2\pi} cos\alpha \frac{1}{d} \vert\frac{di}{dt}\vert.$

La distance $d$ n'y apparaît que dans le produit $\frac{1}{d} \vert\frac{di}{dt}\vert$. Or l'intensité de l'éclair est inconnue et

extrêmement variable d'un éclair à l'autre : un éclair faible et proche produit exactement le même
signal qu'un éclair violent et lointain. Un seul détecteur ne permet donc pas de séparer les deux
facteurs.
une mesure ne donne que le produit $\frac{1}{d} \vert di/dt\vert :$ ni $d$ ni $i$ séparément

$\square$

**Commentaire du correcteur.** La réponse doit s'appuyer sur l'expression de Q46, pas sur une
impression : c'est la structure « une équation, deux inconnues » qui bloque. On peut ajouter que le
rapport $e_{2}/e_{1}$, lui, est indépendant de $d$ : le détecteur est un goniomètre, pas un télémètre.

**Question 51**

**Rédaction.** Chaque détecteur fournit la direction de l'éclair vue depuis sa position, donc une
droite du plan (la droite passant par le détecteur et de direction connue à $180^{\circ}$ près, d'après la
question 49). Deux droites non parallèles du plan se coupent en un point et un seul : deux détecteurs,
placés en des lieux différents et fournissant deux directions distinctes, déterminent donc le point
d'impact par triangulation.
Nombre minimal : $2$ détecteurs

Deux réserves pratiques : la construction est dégénérée si l'éclair est situé sur la droite joignant
les deux détecteurs (les deux droites sont alors confondues), et la précision est d'autant plus mauvaise que l'intersection est rasante. C'est pourquoi les réseaux réels en utilisent un troisième (voire
davantage), qui lève l'ambiguïté et réduit l'incertitude. $\square$

$\vec{e}_{\theta} \Vert \vec{B}$
éclair
$\vec{S}_{2} \vec{S}1$
$\alpha$

$\vec{e}_{r}$
vers l'éclair $M$
$\circ D_{1} D_{2}$
(a) repère du détecteur, $\alpha \simeq 42$ (b) triangulation : 2 droites, 1 point

**Figure 7** – À gauche : orientation relative des bobines et du champ au niveau du détecteur (question
49); l'éclair est vu dans la direction $\vec{e}_{r}$, perpendiculaire à $\vec{B}$. À droite : deux détecteurs fournissent
deux droites de visée dont l'intersection localise le point d'impact (question 51).

**Commentaire du correcteur.** L'énoncé suggère une figure : elle vaut mieux qu'un paragraphe.
Le point clé est de bien identifier ce que fournit **un** détecteur : une droite complète (et non une demidroite), puisque le rapport $e_{2}/e_{1}$ ne détermine $\alpha$ qu'à $\pi$ près; deux droites distinctes se coupent
néanmoins en un unique point, d'où la réponse 2. Répondre « 3 » n'est pas absurde si l'on justifie
par la levée des cas dégénérés ou par la précision, mais le **minimum** demandé est bien 2.

**Partie V — Intensité déplacée par les orages**

**Question 52**

**Rédaction.** La figure 16 donne l'intensité moyenne transportée par l' **ensemble** des orages du
globe, saison par saison :

$\simeq 1,7 kA$ (déc.–fév.)$, 2,2 kA$ (mars–mai)$, 2,4 kA$ (juin–août)$, 2,0 kA$ (sept.–nov.)$.$

La moyenne annuelle vaut donc, avec un seul chiffre significatif comme l'impose l'énoncé,

$I_{orages} \simeq 2 kA = 2 \cdot 10^{3} A$

$\square$

**Commentaire du correcteur.** L'énoncé introduit la figure 16 comme donnant « l'intensité
moyenne de l'ensemble des orages » : c'est bien un courant global, cumulé sur tous les orages
simultanément actifs sur Terre, et non le courant d'un unique coup de foudre (qui atteint, lui, des
dizaines de kiloampères pendant quelques dizaines de microsecondes). C'est cette grandeur globale,
et elle seule, qui peut être comparée au courant de fuite de la question 41. On peut relever au passage
la modulation saisonnière : le maximum d'été boréal correspond au maximum de surface continentale
chauffée, l'essentiel des terres émergées étant dans l'hémisphère nord.

**Question 53**

**Rédaction.** Comparons les deux intensités établies indépendamment :

$I_{décharge} = j S_{T} \simeq 2 \cdot 10^{3} A ($ question 41$), I_{orages} \simeq 2 \cdot 10^{3} A ($ question 52$).$

Elles sont égales à la précision des lectures (un chiffre significatif), et l'énoncé précise que les orages
font circuler les charges en sens opposé au courant de beau temps. Le bilan de charge de la Terre
s'écrit alors
$\frac{dQ_{Terre}}{dt} = I_{orages} - I_{décharge} \simeq 0.$

oui : les orages compensent la décharge; le condensateur reste en régime stationnaire

C'est la conclusion du problème : le « circuit électrique global » de l'atmosphère est bouclé, les
orages jouant le rôle du générateur qui manquait à la question 43 et compensant, en permanence, la
fuite ionique de beau temps. $\square$

**Commentaire du correcteur.** La comparaison doit être quantitative et signée : même ordre
de grandeur et sens opposé, sinon la conclusion n'est pas établie. Il serait imprudent d'écrire que
la compensation est exacte à mieux qu'un chiffre significatif : les deux estimations reposent sur des
lectures graphiques à $\pm25 \%$. Ce que l'on peut affirmer, c'est qu'aucun terme supplémentaire n'est
nécessaire pour équilibrer le bilan.

**FIN**
