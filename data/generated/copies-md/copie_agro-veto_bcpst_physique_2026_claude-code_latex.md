# Corrigé — Épreuve de Physique

Banque « Agro-Véto », concours d'admission 2026 — filière BCPST
Les cheveux de Pélé

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le programme de la filière, sur la structure interne du sujet et
sur les pièges intrinsèques de la question, jamais sur une statistique, une remarque ou un pourcentage
de jury.

**Thème et fil directeur.** Le sujet suit la vie complète d'un cheveu de Pélé — ce filament de verre
volcanique produit lorsqu'une goutte de lave projetée en l'air est étirée par le vent, puis figée par
le refroidissement. Les trois parties reprennent les trois étapes de cette histoire, et chacune mobilise
un pan différent du programme. La **partie I** est de la mécanique des fluides « à la BCPST », c'està-dire de l'analyse dimensionnelle et des lois d'échelle : on y fabrique un rayon de goutte à partir
de $\gamma$, $\rho_{a}$ et $u$ (nombre de Weber implicite), on établit par un calcul intégral la relation $ma = \frac{\rho V0}{2}\ddot{L}$,
puis on lit dans une équation différentielle non linéaire — qu'on ne résout jamais — deux temps
caractéristiques concurrents $\tau_{a}$ (inertie du vent) et $\tau_{c}$ (capillarité) ainsi qu'une longueur d'équilibre
$L_{eq}$. Elle se termine par une question purement qualitative sur le rôle de la viscosité, à traiter en
s'appuyant sur des documents expérimentaux. La **partie II** est de la thermodynamique scolaire,
dans sa forme la plus canonique : bilan enthalpique sur un système fermé, flux conducto-convectif,
équation différentielle du premier ordre à coefficients constants, temps caractéristique, puis palier de
changement d'état à température fixée. C'est la partie la plus « rentable » du sujet. La **partie III** est
de la mécanique du point : d'abord la chute libre balistique (résolution complète, trajectoire, portée,
temps de vol), puis le même tir avec un frottement quadratique et un vent, traité numériquement
par la méthode d'Euler (question de code) et analysé par un raisonnement de régime asymptotique.
La chute se termine sur une exploitation de document topographique : le cheveu voyage loin si et
seulement si la pente de sa trajectoire asymptotique est plus faible que la pente du flanc du volcan.

**Carte stratégique.**
— Les trois parties sont réellement indépendantes — l'énoncé le dit et c'est vrai : aucune formule
de la partie I n'est réutilisée en II ou en III, à l'exception des seuls résultats numériques $\tau_{a}$ et
$\tau_{c}$, rappelés dans l'énoncé, qui servent de point de comparaison en Q19. Avec trois heures pour
$33$ questions, l'énoncé conseille lui-même de répartir le temps : viser une heure par partie, sans
laisser la partie I dévorer le reste.
— Commencer par la partie II est le choix le plus sûr : Q11 à Q18 forment une chaîne rectiligne et
sans piège (flux, bilan, équation, $\tau$, solution, durée, palier) qui sécurise huit questions en peu de
temps. Enchaîner sur la partie III.A (Q22–Q25), qui est du cours de terminale/première année
et se rédige vite.
— La partie I est la plus coûteuse : Q4–Q5 demandent un calcul intégral propre, Q6 une loi d'échelle
rigoureuse, Q8–Q9 une discussion critique. Q10 vaut cher pour un coût faible (question qualitative) : ne pas la sauter même si Q6–Q9 ont mal tourné.
— Points de non-retour : aucun. Toutes les valeurs bloquantes sont fournies ( $\tau_{a} \simeq 4\times10^{-3}$ s en Q7,
$t_{tot} \simeq 11,2$ s en Q19, $k \simeq 1m^{-1}$ en Q28, $Re_{c} \simeq 100$ en Q27). Une erreur numérique en amont ne
condamne donc jamais la suite : il faut impérativement continuer.

— Questions les plus discriminantes : Q6 (loi d'échelle correctement conduite), Q9 (esprit critique
quantitatif sur $L_{eq}$), Q21 (critiques du modèle thermique — le rayonnement y est décisif), Q31
(passage à la limite rigoureux sur un système non linéaire) et Q33 (lecture de document et
fermeture du problème).
— Applications numériques : elles sont partout et fournissent une grande part du barème. Une seule
règle — deux chiffres significatifs, unité systématique, et un mot de commentaire sur l'ordre de
grandeur.

**Récapitulatif des données** (utilisé tel quel dans toute la copie) :

**Lave Air**

Température initiale $T_{i} = 1450^{\circ}$ C Vitesse du vent $u = 20$ m $\cdot s^{-1}$
Température de solidification $T_{s} = 700^{\circ}$ C Température extérieure $T_{a} = 40^{\circ}$ C
Viscosité dynamique $\eta = 2,5$ Pa $\cdot$ s Masse volumique $\rho_{a} = 1,3$ kg $\cdot m^{-3}$
Tension de surface $\gamma = 0,5$ N $\cdot m^{-1}$ Coefficient de traînée $C_{D} \simeq 1$
Masse volumique $\rho = 2,3 \times 10^{3}$ kg $\cdot m^{-3}$ Coefficient conducto- $h = 100$ W $\cdot m^{-2}\cdot K^{-1}$
convectif
Enthalpie massique de fusion $\ell_{fus} = 4,0 \times 10^{5}$ J $\cdot$ k $g^{-1}$ Viscosité dynamique $\eta_{a} = 2 \times 10^{-5}$ Pa $\cdot$ s
Capacité thermique massique $c = 1,5 \times 10^{3}$ J $\cdot$ k $g^{-1}\cdot K^{-1}$
Diffusivité thermique $D_{th} = 3 \times 10^{-6} m^{2}\cdot s^{-1}$
## Partie I — Formation d'un cheveu

**I.A. Volume des gouttes**

**Question 1**

$\alpha \beta \delta$
**Stratégie.** Chercher les exposants $\alpha,\beta,\delta$ tels que $r_{0} = \gamma \rho au$ soit homogène à une longueur, en
écrivant les trois équations de dimension (masse, longueur, temps). Vérifier ensuite que la solution
est unique — c'est ce qui donne sa force à l'argument.
**Rédaction.** La tension de surface est une énergie par unité d'aire, ou une force par unité de
longueur : $[\gamma] = MT^{-2}$. Par ailleurs $[\rho_{a}] = ML^{-3}$ et $[u] = LT^{-1}$. On cherche $\alpha,\beta,\delta$ tels que

$[\gamma^{\alpha}\rho_{a}^{\beta}u^{\delta}] = M^{\alpha+\beta} L^{-3\beta+\delta} T^{-2\alpha-\delta} = L.$

L'identification donne le système

$\left\{\right\} \alpha + \beta = 0 ($ masse$)$
$\right\}-3\beta + \delta = 1 ($ longueur$)$
$\left\{-2\alpha - \delta = 0 ($ temps$)$

La première ligne donne $\beta = -\alpha$, la troisième $\delta = -2\alpha$; en reportant dans la deuxième : $3\alpha-2\alpha = 1$,
donc $\alpha = 1$, puis $\beta = -1$ et $\delta = -2$. La solution est unique : à une constante sans dimension près,
la seule longueur constructible sur $(\gamma,\rho_{a},u)$ est

$r_{0} = \frac{\gamma}{\rho_{a}u^{2}}$

$\square$

On peut lire ce résultat physiquement : $\rho_{a}u^{2}$ est la pression dynamique exercée par le vent sur
la goutte, et $\gamma/r$ la pression de Laplace (surpression capillaire) qui la maintient cohésive. Poser
$r_{0} = \gamma/(\rho_{a}u^{2})$ revient exactement à écrire l'égalité de ces deux pressions, c'est-à-dire à annuler le
nombre de Weber diminué de l'unité :
$2$
$We = \frac{\rho_{a}u r_{0}}{\gamma} = 1.$

Les gouttes plus grosses que $r_{0}$ ( $We > 1$) sont déchirées par le vent, les gouttes plus petites ( $We < 1$)
sont stabilisées par la capillarité : $r_{0}$ est bien la taille d'arrêt du processus de fragmentation.
**Commentaire du correcteur.** Le mot « vérifier » de l'énoncé autorise une simple vérification
d'homogénéité de la formule donnée; mais la recherche des exposants, qui prouve en plus l'unicité,
est nettement mieux valorisée et ne coûte que quatre lignes. Piège classique : écrire $[\gamma] = N \cdot m^{-1}$
et s'arrêter là — il faut redescendre aux dimensions de base M, L, T, sans quoi l'identification est
impossible. Second piège : oublier que $\rho_{a}$ est la masse volumique de l'air et non de la lave; l'énoncé
le précise, et le sens physique (c'est le vent qui déchire) le confirme. Enfin, une copie complète
mentionne que l'analyse dimensionnelle ne fixe jamais le préfacteur numérique — d'où le mot «
typique » de l'énoncé.

**Question 2**

**Stratégie.** Application numérique de $r_{0}$, puis volume d'une sphère.
**Rédaction.** Avec $\gamma = 0,5$ N $\cdot m^{-1}$, $\rho_{a} = 1,3$ kg $\cdot m^{-3}$ et $u = 20$ m $\cdot s^{-1}$ :

$r_{0} = \frac{0,5}{1,3 \times (20)^{2}} = \frac{0,5}{520} = 9,6 \times 10^{-4} m \simeq 0,96 mm.$

La goutte étant supposée sphérique,

$V_{0} = \frac{4}{3}\pi r_{0}^{3} = \frac{4}{3}\pi (9,6 \times 10^{-4})^{3} = \frac{4}{3}\pi \times 8,9 \times 10^{-10} m^{3},$

$V_{0} \simeq 3,7 \times 10^{-9} m^{3} = 3,7 mm^{3}$

$\square$

Le rayon obtenu, de l'ordre du millimètre, est bien cohérent avec l'introduction : les cheveux
de Pélé « mesurent une fraction de millimètre en largeur », et les larmes de Pélé sont des gouttes
millimétriques. Le volume calculé ( $3,7$ m $m^{3}$) est effectivement « légèrement trop faible » devant la
valeur $V_{0} = 10$ m $m^{3}$ retenue pour la suite, d'un facteur $2,7$ seulement, soit un facteur $1,4$ sur le
rayon : l'accord est excellent pour une analyse dimensionnelle.
**Commentaire du correcteur.** Deux chiffres significatifs suffisent et sont même souhaitables :
les données en comportent deux. L'erreur la plus fréquente est le cube mal propagé ( $10^{-4}$ au cube
donne $10^{-12}$, pas $10^{-8}$); il est prudent de convertir en millimètres avant de cuber, $r_{0} = 0,96$ mm
donne $V_{0} = \frac{4}{3}\pi(0,96)^{3} \simeq 3,7$ m $m^{3}$ directement. Une copie soignée conclut sur la cohérence avec les
$10$ m $m^{3}$ imposés ensuite, plutôt que d'abandonner son résultat sans commentaire.

**I.B. Accélération d'un cylindre qui s'étire**

**Question 3**

**Stratégie.** Deux hypothèses de l'énoncé suffisent : masse volumique constante et absence
d'échange de matière.
**Rédaction.** Le système étudié est le cylindre de lave, considéré comme un système fermé :
l'énoncé précise qu'« il n'y a pas d'échange de matière avec l'extérieur », donc sa masse $m$ est
constante au cours de l'étirement. Par ailleurs la lave est supposée de masse volumique $\rho$ constante
(fluide incompressible et de température supposée uniforme dans cette partie). Le volume total s'écrit
donc à tout instant
$V (t) = \frac{m}{\rho} = cte.$

Comme à $t = 0$ le fluide occupait la goutte de volume $V_{0}$, on a pour tout $t$

$V (t) = S(t)L(t) = V_{0}$

$\square$

**Commentaire du correcteur.** Question courte mais qui doit être justifiée en deux temps :
conservation de la masse (système fermé) et incompressibilité ( $\rho$ constant). Invoquer seulement l'un
des deux ne suffit pas — un gaz fermé ne conserve pas son volume. Le piège d'inattention est d'écrire
$V = SL$ sans dire que $S$ est l'aire de la section droite, alors même que l'énoncé la définit : c'est cette
relation $S = V_{0}/L$ qui sera utilisée sans arrêt dans toute la partie I, y compris dans l'équation (1).

**Question 4**

**Stratégie.** Découper le cylindre en tranches d'épaisseur $dx$, exprimer $dm$ grâce à $S = V_{0}/L$,
puis intégrer $v(x)dm$ sur $[0,L]$.
**Rédaction.** La tranche comprise entre $x$ et $x+dx$ a pour volume $dV = S dx$; d'après la question
3, $S = V_{0}/L$, d'où
$dm = \rho S dx = \frac{\rho V_{0}}{L} dx$

Cette masse linéique $\rho V_{0}/L$ est uniforme le long du cylindre : elle ne dépend pas de $x$, seulement du
temps par l'intermédiaire de $L(t)$. On peut donc sortir toutes les constantes de l'intégrale :

$p = \int_{0}^{L} v(x)dm = \int_{0}^{L} \frac{x}{L} v(L) \frac{\rho V_{0}}{L} dx = \frac{\rho V_{0} v(L)}{L^{2}} \int_{0}^{L} xdx = \frac{\rho V_{0} v(L)}{L^{2}} \times \frac{L^{2}}{2},$

soit
$p = \frac{\rho V_{0}}{2} v(L)$

$\square$

section droite $S = V_{0}/L$, masse linéique $\rho V_{0}/L$
$v(0) = 0$

$v(L) = \frac{dL}{dt}$

$0 x x + dx L x$

**Figure 1** – Le cylindre de lave à l'instant $t$ : la face gauche est fixée en $x = 0$, le champ de vitesse
est affine en $x$, et l'extrémité libre se déplace à la vitesse $v(L) = dL/dt$.

**Commentaire du correcteur.** Le point délicat est que $L$ dépend du temps mais pas de $x$ : c'est
ce qui autorise à le traiter comme une constante dans l'intégration sur $x$, à $t$ fixé. Erreur classique :
écrire $dm = \rho dV$ avec $dV = dxdy dz$ et se lancer dans une intégrale triple inutile. Autre erreur :
oublier le facteur $1/L$ venant de $S = V_{0}/L$ et obtenir $p = \rho Sv(L)L/2$, expression correcte mais
non exprimée dans les variables demandées. Une lecture de contrôle utile : $p = \frac{\rho V0}{2}v(L) = m \frac{v(L)}{2}$,
c'est-à-dire $p = mv_{G}$ où $v_{G} = v(L/2)$ est la vitesse du centre de masse (situé en $L/2$ par symétrie
du profil affine). Le résultat est donc bien la quantité de mouvement usuelle.

**Question 5**

**Stratégie.** Identifier $v(L)$ à $dL/dt$, puis dériver l'expression de $p$ obtenue en Q4, en se souvenant
que $\rho$ et $V_{0}$ sont constants.
**Rédaction.** L'extrémité droite du cylindre est située à l'abscisse $x = L(t)$; sa vitesse est donc,
par définition,
$v(L) = \frac{dL}{dt}(t).$

D'après la question 4, $p(t) = \frac{\rho V_{0}}{2} \frac{dL}{dt}(t)$. Comme $\rho$ est constante (Q3) et $V_{0}$ également, la dérivation

par rapport au temps donne immédiatement

$ma(t) = \frac{dp}{dt}(t) = \frac{\rho V_{0}}{2} \frac{d}{dt}\bigl(\frac{dL}{dt}\bigr),$

soit
$ma(t) = \frac{\rho V_{0}}{2} \frac{d^{2}L}{dt^{2}}(t)$

$\square$

**Remarque.** Comme $m = \rho V_{0}$, cette relation se lit aussi $a = \frac{1}{2} \ddot{L}$ : l'accélération du centre de masse
vaut la moitié de l'accélération de l'extrémité libre, ce qui est cohérent avec $x_{G} = L/2$.

**Commentaire du correcteur.** Tout tient dans l'identification $v(L) = dL/dt$, qui n'est **pas**
donnée par l'énoncé et qu'il faut justifier en une phrase (la face droite est matérielle et se trouve
en $x = L(t)$). Une copie qui écrit la dérivation sans ce mot perd le point de raisonnement. Piège
plus subtil : $L$ dépendant du temps, on pourrait croire qu'il faut dériver la borne de l'intégrale —
c'est inutile ici puisque l'intégrale a déjà été calculée en Q4 et que $L$ a disparu du résultat; c'est
précisément l'intérêt d'intégrer **avant** de dériver, et non l'inverse.

**I.C. Équation différentielle et temps caractéristiques**

**Question 6**

**Stratégie.** Dans l'équation (1), ne garder que le terme de vent (on néglige la capillarité), puis
r $\tau$ em. placer chaque grandeur par son ordre de grandeur : $L \rightarrow 2r_{0}$ et $d^{2}L/dt^{2} \rightarrow 2r_{0}/\tau_{a}^{2}$. Résoudre en

$a$
**Rédaction.** À temps courts, l'énoncé invite à négliger le terme capillaire dans (1), qui se réduit
à
$\frac{\rho V_{0}}{2} \frac{d^{2}L}{dt^{2}} \simeq \frac{1}{2}\rho_{a}C_{D} \frac{V_{0}}{L} u^{2}.$

Raisonnons en loi d'échelle : la longueur caractéristique du problème à temps courts est $L \sim 2r_{0}$, et
le temps caractéristique recherché $\tau_{a}$ est tel que la dérivée seconde s'estime par

$\frac{d^{2}L}{dt^{2}} \sim \frac{2r_{0}}{\tau^{2}}.$

$a$
En reportant, avec $C_{D} \simeq 1$ :

$2 2$
$\frac{\rho V_{0}}{2} \times \frac{2r_{0}}{\tau^{2}} \sim \frac{1}{2}\rho_{a} \frac{V_{0}}{2r_{0}} u =\Rightarrow \frac{\rho r_{0}}{\tau^{2}} \sim \frac{\rho_{a}u}{4r_{0}}.$

$a a$
Le volume $V_{0}$ se simplifie de part et d'autre. Il vient

$2$
$\tau_{a} \sim \frac{4\rho r_{0}}{\rho_{a}u^{2}} =\Rightarrow \tau_{a} = \frac{2r_{0}}{u} \frac{\rho}{\rho_{a}}$
$2 \surd$

$\square$
Vérification numérique : $\frac{2r_{0}}{u} = \frac{2 \times 9,6 \times 10^{-4}}{20} = 9,6 \times 10$ s et $= =$
$-_{5} \sqrt{\rho/\rho_{a}} \sqrt{2300/1,3}$

$\sqrt{1,77 \times 10^{3}} -_{3}$
$\simeq 42$, d'où $\tau_{a} \simeq 4,0 \times 10$ s, conforme à la valeur annoncée par l'énoncé.

terprétation est éclairante : $2r_{0}/u$ est le temps que met le vent pour balayer la goutte, et
$\frac{L'in}{\rho/\rho_{a}}$
$\surd \simeq 42$ est le facteur d'inertie qui traduit qu'il faut mettre en mouvement un fluide $1770$ fois

plus dense que celui qui pousse. Le vent doit donc « insister » $42$ fois plus longtemps que son temps
de balayage pour déplacer la lave.
**Commentaire du correcteur.** Le raisonnement par loi d'échelle est une technique attendue en
B $\ddot{L}$ C $\rightarrow$ PS $2$ T $r$,$/$ m $\tau_{2}$ a)isaivlaenxtigdeedceallcaurleigru, esuinrofnorlme eclolerr:eciltefuaurtnéecprieruetexppalsicsiuteivmree.ntLelespisèugbestleituptluiosnfsré(q $L$ ue $\rightarrow$ nt $2$ e $rs_{0}$ t,
$0 a$
d'écrire $\ddot{L} \sim L/\tau^{2}$ avec $L$ et $2r_{0}$ mélangés, ce qui fait perdre le facteur $2$ et empêche de retrouver
exactement la formule imposée : ici, remplacer les deux occurrences de $L$ par $2r_{0}$ est indispensable.
Notez que le résultat est imposé par l'énoncé : une copie qui n'y arrive pas doit écrire honnêtement
le point de blocage et poursuivre, car $\tau_{a}$ est de toute façon redonné en Q7.

**Question 7**

$\sqrt{\rho V_{0}/\gamma} 3 -_{8} 3$
**Stratégie.** Application numérique directe de $\tau_{c} =$ avec $V_{0} = 10$ mm $= 10$ m , puis
comparaison au $\tau_{a}$ fourni.
**Rédaction.** Attention à la conversion : $V_{0} = 10 mm^{3} = 10 \times (10^{-3})^{3} = 10^{-8} m^{3}$. Alors

$\sqrt{4,6 \times 10^{-5}}\surd \surd$
$\tau_{c} = \frac{\rho V_{0}}{\gamma} = \frac{2,3 \times 10^{3} \times 10^{-8}}{0,5} = \frac{2,3 \times 10^{-5}}{0,5} = \surd s,$

$\tau_{c} \simeq 6,8 \times 10^{-3} s$

$\square$

**Commentaire.** Avec $\tau_{a} \simeq 4 \times 10^{-3}$ s, le rapport vaut

$\frac{\tau_{c}}{\tau_{a}} \simeq \frac{6,8 \times 10^{-3}}{4,0 \times 10^{-3}} \simeq 1,7.$

Les deux temps sont du même ordre de grandeur : aucun des deux phénomènes ne domine l'autre.
C'est exactement la situation d'une compétition équilibrée, et c'est ce qui rend le problème intéressant
— si $\tau_{a} \ll \tau_{c}$, le vent étirerait la goutte sans résistance et produirait des filaments infiniment longs;
si $\tau_{a} \gg \tau_{c}$, la capillarité rétracterait la goutte en sphère avant tout étirement et aucun cheveu ne se
formerait. Le fait que $\tau_{a}$ soit légèrement inférieur à $\tau_{c}$ est favorable à la formation des cheveux : le
vent agit un peu plus vite que la capillarité, l'étirement démarre avant que la tension de surface n'ait
le temps de refermer la goutte. On retiendra enfin que ces deux temps sont très courts, de l'ordre de
quelques millisecondes : la mise en forme du cheveu est un phénomène quasi instantané à l'échelle
humaine.
**Commentaire du correcteur.** La conversion $10 mm^{3} = 10^{-8} m^{3}$ est le piège numéro un de la
question : beaucoup écrivent $10^{-3} \times 10 = 10^{-2}$ ou $10^{-6}$. Rappel de méthode : $1 mm^{3} = 10^{-9} m^{3}$.
Le mot « commenter » attend explicitement une comparaison chiffrée à $\tau_{a}$ et une interprétation
physique; se contenter d'écrire « les deux temps sont proches » sans dire ce que cela implique pour
la formation du cheveu ne vaut qu'une fraction des points.

**Question 8**

**Stratégie.** L'équilibre correspond à $d^{2}L/dt^{2} = 0$ dans (1), c'est-à-dire à l'égalité des deux forces.
Poser $X = V_{0}/L$ pour résoudre proprement l'équation en puissances fractionnaires.
**Rédaction.** À l'équilibre, l'accélération est nulle et (1) devient

$\frac{1}{2}\rho_{a}C_{D} \frac{V_{0}}{L_{eq}} u^{2} = \gamma \bigl(\frac{V_{0}}{L_{eq}}\bigr)^{1/2} .$

Posons $X = V_{0}/L_{eq} > 0$ (c'est l'aire de la section droite à l'équilibre). L'équation s'écrit

$\frac{1}{2}\rho_{a}C_{D}u^{2} X = \gamma X^{1/2} =\Rightarrow X^{1/2} = \frac{2\gamma}{\rho_{a}C_{D}u^{2}} =\Rightarrow X = \frac{4\gamma^{2}}{\rho^{2}C^{2} u^{4}}.$

$a D$

On en déduit $L_{eq} = V_{0}/X$ :
$2 2 4$
$L_{eq} = \frac{\rho_{a} C_{D} u V_{0}}{4\gamma^{2}}$

Application numérique, avec $C_{D} = 1$ :

$L_{eq} = \frac{(1,3)^{2} \times (20)^{4} \times 10^{-8}}{4 \times (0,5)^{2}} = \frac{1,69 \times 1,6 \times 10^{5} \times 10^{-8}}{1} = 2,7 \times 10^{-3} m,$

$L_{eq} \simeq 2,7 mm$

$\square$

Une écriture équivalente et beaucoup plus parlante s'obtient en réutilisant $r_{0} = \gamma/(\rho_{a}u^{2})$, c'està-dire $\rho_{a}u^{2} = \gamma/r_{0}$ :
$L_{eq} = \frac{V_{0}}{4} \bigl(\frac{\rho_{a}u}{\gamma}^{2}\bigr)^{2} = \frac{V_{0}}{4r^{2}}_{0}.$

Autrement dit, la section droite d'équilibre vaut $S_{eq} = V_{0}/L_{eq} = 4r_{0}^{2} = (2r_{0})^{2}$ : le filament cesse
de s'affiner lorsque sa section atteint le carré du diamètre initial de la goutte. Numériquement
$4r_{0}^{2} = 3,7 \times 10^{-6} m^{2}$ et $V_{0}/(4r_{0}^{2}) = 2,7$ mm, ce qui confirme le calcul direct.

**Commentaire du correcteur.** Le mot « équilibre » désigne ici l'équilibre des forces (accélération nulle), pas un état de repos. La difficulté technique est la résolution d'une équation du type
$aX = bX^{1/2}$ : il faut simplifier par $X^{1/2}$ (licite car $X > 0$) avant d'élever au carré, sous peine de
manipuler des racines mal contrôlées. Erreur numérique la plus fréquente : $u^{4} = (20)^{4} = 1,6 \times 10^{5}$
et non $10^{4}$ ni $4 \times 10^{3}$. Enfin, la forme compacte $L_{eq} = V_{0}/(4r_{0}^{2})$ n'est pas exigée, mais elle prépare
directement la critique demandée en Q9 : la mettre en évidence est un vrai plus.

**Question 9**

**Stratégie.** Comparer $L_{eq}$ (i) aux dimensions réelles d'un cheveu de Pélé données en introduction,
(ii) à la taille initiale de la goutte $2r_{0}$, et (iii) discuter la structure mathématique du modèle (absence
de dissipation, dépendance en $u^{4}$).

**Rédaction.** (i) Comparaison à la réalité. L'introduction indique que les cheveux de Pélé «
peuvent atteindre des longueurs de plusieurs centimètres », et la partie II travaillera avec $L = 1$ cm.
Le modèle prédit $L_{eq} \simeq 2,7$ mm, soit un facteur $4$ à $40$ de moins que les longueurs observées. Le
modèle sous-estime donc nettement l'élongation.
(ii) Comparaison à la goutte initiale. Le diamètre initial vaut $2r_{0} \simeq 1,9$ mm. Ainsi $L_{eq}/(2r_{0}) \simeq$
$1,4$ : le modèle prédit que le cylindre s'allonge d'à peine $40\%$ de son diamètre d'origine, ce qui n'est
plus du tout un « filament ». Pire : si l'on avait gardé le volume auto-cohérent $V_{0} = \frac{4}{3}\pi r_{0}^{3}$ de la
question 2 au lieu des $10$ m $m^{3}$ imposés, on aurait

$\frac{4}{3} 3$
$L_{eq} = \frac{V_{0}}{4r^{2}} = \frac{\pi r_{0}}{4r^{2}} = \frac{\pi}{3} r_{0} \simeq 1,0 mm < 2r_{0} \simeq 1,9 mm.$

$0 0$
La longueur d'équilibre serait alors inférieure à la taille de la goutte de départ, c'est-à-dire que le
modèle prédirait une absence totale d'élongation. Le modèle n'est donc pas seulement imprécis, il
est en défaut qualitatif.
(iii) Structure du modèle. Trois faiblesses expliquent cet échec.

— **Aucune dissipation.** L'équation (1) est du second ordre sans terme en $dL/dt$. Un système
mécanique sans frottement ne s'arrête jamais à sa position d'équilibre : il l'atteint avec une
vitesse non nulle et la dépasse. La « longueur d'équilibre » n'est donc pas la longueur finale du
cheveu, mais tout au plus la longueur autour de laquelle le système oscillerait. Le vrai mécanisme
d'arrêt est la viscosité (objet de la partie I.D) et la solidification (partie II), aucune des deux
n'étant présente dans (1).
— **Sensibilité extrême au vent.** $L_{eq} \propto u^{4}$ : passer de $u = 20$ à $u = 40$ m $\cdot s^{-1}$ multiplie $L_{eq}$ par $16$
et donne $4,3$ cm, en plein dans la gamme observée. Une rafale, ou simplement une vitesse locale
supérieure à la vitesse moyenne, suffit à réconcilier le modèle et l'observation : le résultat est
donc surtout peu robuste, plus que faux.
— **Forces mal modélisées.** La force notée $F_{c} = -\gamma S^{1/2}$ est appelée « force de viscosité » par
l'énoncé, mais elle ne fait intervenir que la tension de surface $\gamma$ : c'est en réalité une force
capillaire. La viscosité $\eta$, pourtant donnée dans les data et très élevée ( $2,5$ Pa $\cdot$ s, soit $2500$ fois
celle de l'eau), n'apparaît nulle part dans (1) — c'est l'omission la plus grave, et c'est précisément
l'objet de la partie I.D. De plus $C_{D} \simeq 1$ est le coefficient de traînée d'un cylindre en écoulement
transverse établi, ce qui est douteux pour un objet qui se déforme à l'échelle de la milliseconde.
**Conclusion.** Le modèle donne le bon ordre de grandeur (le millimètre) et la bonne tendance
(croissance avec $u$, décroissance avec $\gamma$), mais il n'explique pas les longueurs centimétriques observées et ne contient aucun mécanisme d'arrêt physique. Il est crédible comme estimation d'ordre de
grandeur, non comme prédiction quantitative.
**Commentaire du correcteur.** Les questions « commenter et discuter de la crédibilité » sont
largement rémunérées et souvent bâclées. La règle : un commentaire vaut par ses chiffres. Écrire
« $2,7$ mm, c'est peu » ne vaut rien; écrire « $2,7$ mm contre plusieurs centimètres annoncés, soit un
facteur $10$, et à peine $1,4$ fois le diamètre initial » vaut tous les points. L'argument le plus fort —
et le plus rarement donné — est l'absence de terme dissipatif : un modèle inertiel pur ne peut pas
prédire une longueur finale. Le second argument fort est de repérer que $\eta$ figure dans les données
mais n'intervient dans aucune formule de la partie : c'est un signal que l'énoncé lui-même donne.

I.D. Viscosité

Question 10

**Stratégie.** Comparer terme à terme les deux séries de photographies (figures 3 et 4), qui ne diffèrent que par la viscosité, puis convertir cette observation en un argument de temps caractéristiques :
la viscosité retarde la rupture capillaire et laisse au vent le temps d'étirer.
**Rédaction.** Lecture des documents. Les figures 3 et 4 décrivent la même expérience — un volume
de liquide étiré entre deux disques de $8$ mm — avec deux fluides de même tension de surface mais
de viscosités dans un rapport $100$.
— **Eau (figure 3,** $\eta \simeq 10^{-3}$ **Pa** $\cdot$ **s).** Le pont liquide développe très vite un étranglement (un « cou
») qui s'affine, puis se rompt. Les photographies étant espacées de $25/3000 \simeq 8$ ms, la rupture
complète est atteinte en quelques dizaines de millisecondes. Le liquide se rétracte ensuite en
gouttes sous l'effet de la tension de surface : c'est l'instabilité capillaire de Rayleigh–Plateau, qui
rend un filament énergétiquement instable dès que sa longueur dépasse son périmètre.
— **Huile siliconée (figure 4,** $\eta \simeq 10^{-1}$ **Pa** $\cdot$ **s).** L'étranglement se forme aussi, mais il s'affine
beaucoup plus lentement : le temps typique de rupture est de l'ordre de $1$ s, soit environ $100$ fois
plus long — exactement le rapport des viscosités. Le fluide ne se détache pas des rondins et forme
un filament long, fin et persistant.
Interprétation. La tension de surface est le moteur de la rupture : elle cherche à minimiser l'aire
de l'interface, donc à transformer le filament en gouttes sphériques. La viscosité en est le frein : elle
s'oppose aux déformations rapides du fluide, donc au drainage du liquide hors de l'étranglement. Le
temps de rupture est fixé par la compétition entre les deux. Pour un filament visqueux, le temps

visco-capillaire s'écrit
$\tau_{v} \sim \frac{\eta R}{\gamma},$

proportionnel à $\eta$ : c'est bien ce que montre le rapport $10$ les deux expériences. Plus géné-
$\frac{0 entre}{\rho R^{3}/\gamma}$
ralement, on comp $v$ au temps inertio-capillaire $\tau_{c} = \surd$ à travers le nombre d'Ohnesorge
$Oh = \tau_{v}/\tau_{c} = \eta/\surd^{\frac{are \tau}{\rho\gamma R}}$: pour $Oh \ll 1$ la rupture est rapide et le filament se fragmente; pour $Oh \gtrsim 1$

elle est freinée et le filament survit.
Application à la lave. Avec $\eta = 2,5$ Pa $\cdot$ s, $\rho = 2,3 \times 10^{3}$ kg $\cdot m^{-3}$, $\gamma = 0,5$ N $\cdot m^{-1}$ et un rayon
$R \simeq 0,56$ mm :

$Oh = \sqrt{\surd}_{\frac{\eta}{\rho\gamma R}}= \frac{2,5}{2,3 \times 10^{3} \times 0,5 \times 5,6 \times 10^{-4}} = \surd_{\frac{2,5}{0,64}} \simeq 3,1 \gtrsim 1,$

alors que pour l'eau de la figure 3 on trouverait $Oh \sim 10^{-3}$. **La lave se trouve donc dans le**
**régime visqueux**, celui de l'huile siliconée : la rupture capillaire y est si lente que le vent a tout le
temps d'étirer la goutte en un long filament avant qu'elle ne se fragmente.

La viscosité ne crée pas le cheveu : c'est le vent qui étire. Mais elle retarde
la rupture capillaire, d'un facteur $\propto \eta$, et laisse ainsi au vent le temps
d'allonger le filament jusqu'à plusieurs centimètres avant qu'il ne casse.

$\square$

Effet supplémentaire, décisif ici. La viscosité d'un silicate fondu augmente très fortement quand
la température baisse (elle diverge à l'approche de la transition vitreuse). Or le cheveu se refroidit
pendant qu'il s'étire : $\eta$ croît, $Oh$ croît, la rupture est de plus en plus freinée, et la solidification finit
par figer définitivement la forme. C'est ce gel progressif qui explique que les cheveux de Pélé soient
des fibres de verre — un solide amorphe, c'est-à-dire un liquide dont la viscosité est devenue infinie
— et non des chapelets de gouttelettes. Les « larmes de Pélé » de la figure 1, gouttes solidifiées
restées attachées à la base du filament, sont précisément la partie qui n'a pas eu le temps d'être
étirée avant de figer, ce que confirme la figure 5.

**Eau** ( $Oh \ll 1$)

rupture
$t$ (rupture en $\sim 10$ ms)

**Huile** ( $Oh \gtrsim 1$)

filament persistant
$t$ (rupture en $\sim 1$ s)

**Figure 2** – Interprétation schématique des figures 3 et 4. À tension de surface égale, multiplier la
viscosité par $100$ multiplie par $100$ le temps de rupture : l'étranglement s'affine lentement, le filament
survit et peut être étiré très loin. La lave ( $Oh \simeq 3$) se comporte comme l'huile, pas comme l'eau.

**Commentaire du correcteur.** Question qualitative, donc rédaction structurée exigée : d'abord
ce que l'on observe (fait), puis pourquoi (mécanisme), puis ce que l'on en conclut pour la lave (transposition). Le piège central est l'inversion causale : la viscosité n'allonge pas le filament, c'est le vent
qui l'allonge; la viscosité ne fait qu'empêcher qu'il casse pendant l'allongement. Une copie qui écrit

« la viscosité étire le cheveu » se trompe de physique. Deuxième attendu implicite : l'énoncé souligne
que les deux fluides ont « une tension de surface avec l'air comparable » — c'est une invitation
explicite à isoler la viscosité comme seul paramètre variable, protocole de comparaison qu'il faut
citer. Le nombre d'Ohnesorge n'est pas exigible, mais tout raisonnement en temps caractéristiques
( $\tau_{v} \propto \eta$ contre $\tau_{c}$) est valorisé et suffit à conclure.
## Partie II — Solidification des cheveux de Pélé

Données géométriques de la partie : $L = 1$ cm $= 10^{-2}$ m, $R = 0,56$ mm $= 5,6 \times 10^{-4}$ m. On vérifie la
cohérence annoncée : $\pi R^{2}L = \pi \times(5,6\times10^{-4})^{2} \times10^{-2} = 9,9\times10^{-9} m^{3} \simeq V_{0} = 10^{-8} m^{3}$, et la masse
vaut $m = \rho V_{0} = 2,3 \times 10^{3} \times 10^{-8} = 2,3 \times 10^{-5}$ kg — c'est bien la valeur réutilisée en partie III.

**II.A. Étape de refroidissement**

**Question 11**

**Stratégie.** Écrire la loi de Newton du refroidissement en soignant le signe, puisque l'énoncé
demande le flux algébriquement reçu par le cylindre.
**Rédaction.** La loi de Newton (transfert conducto-convectif) donne pour le flux thermique algébriquement reçu par le solide, à travers sa surface totale $S$ :
$\frac{tot}{\phi = hS \bigl(T - T\bigr)}$

$tot a$
$\square$

Vérification du signe. Tant que la lave est plus chaude que l'air ( $T > T_{a}$), on a $\phi < 0$ : le
cylindre cède de l'énergie à l'air, donc il refroidit — ce qui est bien le phénomène décrit. Si l'on
avait $T < T_{a}$, $\phi$ serait positif et le cylindre se réchaufferait : la formule est cohérente dans les
deux cas, ce qui est la marque d'une écriture algébrique correcte. Dimensionnellement, $[hS \Delta T] =$
$W \cdot m^{-2} \cdot K^{-1} \times m^{2} \times K = W$ : $\phi$ est bien une puissance.

**Commentaire du correcteur.** Le seul enjeu est le signe, et c'est là que se joue toute la suite :
écrire $\phi = hS_{tot}(T - T_{a})$ conduit en Q13 à une exponentielle croissante et à une lave qui chauffe
indéfiniment. La parade est de toujours vérifier le signe sur un cas particulier, comme ci-dessus.
Second point : $\Delta T$ étant une différence de températures, il est parfaitement licite de la calculer en
degrés Celsius sans convertir en kelvins ( $1^{\circ}$ C d'écart $= 1$ K d'écart); le préciser évite une conversion
inutile et une source d'erreur.

**Question 12**

**Stratégie.** Calculer le rapport $S_{lat}/S = 2L/R$ numériquement et conclure que les deux disques
d'extrémité sont négligeables devant la surface latérale.
**Rédaction.** Pour un cylindre de rayon $R$ et de longueur $L$ :
$S_{lat} = 2\pi RL, S = \pi R^{2}, \frac{S_{lat}}{S} = \frac{2\pi RL}{\pi R^{2}} = \frac{2L}{R} = \frac{2 \times 10^{-2}}{5,6 \times 10^{-4}} \simeq 36.$

La surface totale exacte vaut $S_{tot} = S_{lat} + 2S$, donc

$S_{tot} = S_{lat} \bigl(1 + \frac{2S}{S_{lat}}\bigr) = S_{lat} \bigl(1 + \frac{R}{L}\bigr) = S_{lat} \times (1 + 0,056),$

soit une correction de $5,6\%$, inférieure à la précision des données (deux chiffres significatifs). On
néglige donc les deux faces terminales :

$S_{tot} \simeq S_{lat} = 2\pi RL =\Rightarrow \phi \simeq 2\pi RLh(T_{a} - T)$

$\square$

$\phi$ : flux cédé par la surface latérale $S_{lat} = 2\pi RL$

$S = \pi R^{2}$

$2R = 1,12 mm$

$L = 1 cm$

$S_{lat}/S = 2L/R \simeq 36$ : les deux disques d'extrémité sont négligeables

**Figure 3** – Géométrie du cylindre de lave et surface d'échange effective.

**Commentaire du correcteur.** L'énoncé demande une évaluation numérique du rapport : donner seulement l'expression littérale $2L/R$ ne répond pas à la question. Le piège de calcul est de
comparer $S_{lat}$ à $2S$ (les deux faces) et non à $S$ comme demandé; le chiffre $36$ est celui attendu,
la conclusion étant la même. Il est bon de quantifier l'erreur commise ( $5,6\%$) plutôt que d'écrire
« on néglige » sans justification : c'est exactement ce que signifie « simplifier » ici. Notons que ce
rapport $2L/R$ est le double de l'élancement du cylindre : c'est parce que le cheveu est très allongé
que l'approximation est excellente.

**Question 13**

**Stratégie.** Système fermé, incompressible, de température uniforme : le premier principe se
réduit à $dU = \delta Q = \phi dt$, avec $dU = mcdT$. Remplacer $m = \rho\pi R^{2}L$ et $\phi = 2\pi RLh(T_{a} - T)$ et
simplifier.
**Rédaction.** Système : le cylindre de lave, fermé (pas d'échange de matière), de masse $m =$
$\rho\pi R^{2}L$ constante, de température $T(t)$ uniforme, de volume constant.

Premier principe entre $t$ et $t + dt$. Le système est une phase condensée incompressible et indilatable, il ne reçoit aucun travail utile; sa variation d'énergie interne se réduit à

$dU = mcdT.$

Le seul transfert est thermique et vaut $\delta Q = \phi dt$. Le premier principe s'écrit donc

$mcdT = \phi dt = 2\pi RLh(T_{a} - T)dt.$

En remplaçant $m = \rho\pi R^{2}L$ :

$\rho\pi R^{2}Lc \frac{dT}{dt} = 2\pi RLh(T_{a} - T).$

On simplifie par $\pi RL /= 0$ :

$\rho Rc \frac{dT}{dt} = 2h(T_{a} - T) =\Rightarrow \frac{\rho Rc}{2h} \frac{dT}{dt}(t) + T(t) = T_{a}$

$\square$

**Commentaire du correcteur.** Trois exigences de rédaction, chacune valant des points : définir
le système, le déclarer fermé, et justifier $dU = mcdT$ (phase condensée incompressible, pour laquelle
$c_{p} \simeq c_{v} \simeq c$). Le piège de calcul est la simplification finale : il faut que $L$ et un facteur $R$ disparaissent,
ce qui est le signe que l'on a bien utilisé $S_{lat} = 2\pi RL$ et $m = \rho\pi R^{2}L$; si $L$ subsiste, c'est qu'une
des deux expressions est fausse. Remarquer que la longueur du cheveu n'intervient pas dans le
refroidissement est physiquement instructif : seul compte le rapport volume/surface, c'est-à-dire ici
$R/2$. Un cheveu deux fois plus fin refroidit deux fois plus vite, quelle que soit sa longueur.

**Question 14**

**Stratégie.** Identification directe sur la forme canonique $\tau \dot{T} + T = T_{a}$.
**Rédaction.** L'équation (2) est de la forme canonique $\tau \frac{dT}{dt} +T = T_{a}$, dont on lit immédiatement

$\tau = \frac{\rho Rc}{2h}$

Vérification dimensionnelle : $\bigl[\frac{\rho Rc}{h}\bigr] = \frac{kg \cdot m^{-3} \times m \times J \cdot kg^{-1} \cdot K^{-1}}{W \cdot m^{-2} \cdot K^{-1}} = \frac{J \cdot m^{-2} \cdot K^{-1}}{W \cdot m^{-2} \cdot K^{-1}} = s$.

Application numérique :

$\tau = \frac{2,3 \times 10^{3} \times 5,6 \times 10^{-4} \times 1,5 \times 10^{3}}{2 \times 100} = \frac{1,93 \times 10^{3}}{2,0 \times 10^{2}}, \tau \simeq 9,7 s$

$\square$

**Commentaire du correcteur.** L'application numérique n'est pas explicitement demandée ici,
mais elle est indispensable en Q16 : la faire dès maintenant et la vérifier dimensionnellement est un
investissement rentable. Le seul piège est de croire que $\tau$ dépend de $L$ (il n'en dépend pas, cf. Q13).
Interprétation physique à donner en une ligne : $\tau = \frac{\rho Rc/2}{h}$ est le rapport de la capacité thermique

surfacique du cylindre au coefficient d'échange — beaucoup d'inertie thermique ou peu d'échange
donnent un refroidissement lent.

**Question 15**

**Stratégie.** Solution générale de l'équation homogène plus solution particulière constante, puis
détermination de la constante par la condition initiale $T(0) = T_{i}$.
**Rédaction.** L'équation (2) est linéaire du premier ordre à coefficients constants avec second
membre constant.
— Solution particulière évidente : le régime permanent $T_{p} = T_{a}$ (constante, qui annule bien $\tau\dot{T} +$
$T - T_{a}$).
— Solution générale de l'homogène : $\tau\dot{T} + T = 0$ donne $T_{h}(t) = Ae^{-t/\tau}$, $A \in \mathbb{R}$.

Donc $T(t) = T_{a} + Ae^{-t/\tau}$. La condition initiale est $T(0) = T_{i}$ (la lave est projetée à sa température
d'éruption), d'où $A = T_{i} - T_{a}$ et

$T(t) = T_{a} + (T_{i} - T_{a})e^{-t/\tau}, \tau = \frac{\rho Rc}{2h}$

$\square$
Contrôles : $T(0) = T_{a} + (T_{i} - T_{a}) = T_{i} \checkmark$; $T(t) -_{t}-_{\rightarrow}-_{+}-_{\infty}\rightarrow T_{a} \checkmark$; comme $T_{i} > T_{a}$, la fonction est

strictement décroissante — la lave refroidit $\checkmark$. Numériquement, $T(t) = 40 + 1410e^{-t/9,7}$ (en $\circ$ C).

**Commentaire du correcteur.** Question de cours, donc aucune tolérance sur la méthode : il
faut faire apparaître les deux briques (particulière + homogène) et écrire la condition initiale utilisée.
Erreur classique : $T(t) = T_{i} e^{-t/\tau}$, qui oublie que la température ne tend pas vers zéro mais vers $T_{a}$
— l'exponentielle porte sur l'écart $T - T_{a}$, jamais sur $T$. Les trois contrôles ci-dessus coûtent une
ligne et sécurisent toute la fin de la partie.

**Question 16**

**Stratégie.** Résoudre $T(t_{1}) = T_{s}$ en isolant l'exponentielle puis en passant au logarithme.

**Rédaction.** Par définition, $t_{1}$ est l'instant où la lave atteint la température de solidification :

$T(t_{1}) = T_{s} \Leftarrow\Rightarrow T_{a} + (T_{i} - T_{a})e^{-t1/\tau} = T_{s} \Leftarrow\Rightarrow e^{-t1/\tau} = \frac{T_{s} - T_{a}}{T_{i} - T_{a}}.$

Comme $T_{i} > T_{s} > T_{a}$, le membre de droite est dans $]0,1[$ et le logarithme est bien défini :

$t_{1} = \tau ln\bigl(\frac{T_{i} - T_{a}}{T_{s} - T_{a}}\bigr) = \frac{\rho Rc}{2h} ln\bigl(\frac{T_{i} - T_{a}}{T_{s} - T_{a}}\bigr)$

Application numérique. Les écarts de température se calculent indifféremment en $\circ$ C ou en K :
$T_{i} - T_{a} = 1450 - 40 = 1410$ et $T_{s} - T_{a} = 700 - 40 = 660$, donc

$t_{1} = 9,7 \times ln\bigl(\frac{1410}{660}\bigr) = 9,7 \times ln(2,14) = 9,7 \times 0,759,$

$t_{1} \simeq 7,3 s$
$\square$

u $ln$ n $\bigl(\frac{Ts-Ta}{T_{i}-Ta}t$ **Co** n **m** ég $\bigr)$ **m** a,t **e** qif **n** una **ta** n'a **i** t **r** ipt **e** éasn **d** ér **u** eglau **c** t. **o** ivD **r** e **r**,e **e** ue **c** xt **t** i **e** ièl **u** mf **r** ae**.** uptLoieinnvpteidrèsgeeermdléaethfrsoaigdcnetieo:nenseetnpiacpsiascmsoaénncvatenràitqi $+$ rue $te_{1}$ n$/$: $\tau$ ko.enlUvnoinbestcieeosnpttieic$-$ qi $t$ u $c^{1}$ io$/$ rr $\tau$ reenc $=$ dt

$1$
et il faut le dire explicitement — sinon le correcteur ne peut pas distinguer la maîtrise de l'oubli.
Enfin $t_{1} \simeq 0,76\tau$ : le refroidissement de $1450$ à $700^{\circ}$ C ne prend même pas un temps caractéristique,
ce qui est logique puisque l'on est encore très loin de l'asymptote $T_{a} = 40^{\circ}$ C.

**II.B. Étape de changement d'état**

**Question 17**

**Stratégie.** Pendant la solidification la température reste bloquée à $T_{s}$, donc le flux thermique
est constant. La durée s'obtient en divisant l'énergie totale à évacuer ( $m\ell_{fus}$) par cette puissance
constante.
**Rédaction.** Pendant le palier, $T = T_{s}$ est constante : le flux algébriquement reçu vaut donc,
d'après Q11–Q12,
$\phi = 2\pi RLh(T_{a} - T_{s}) < 0,$

et il est constant au cours du temps. L'énergie que le cylindre doit céder pour se solidifier entièrement
est l'opposé de son enthalpie de fusion :

$\Delta H = -m\ell_{fus} = -\rho\pi R^{2}L\ell_{fus}$

(la solidification est exothermique : le système libère la chaleur latente qu'il avait absorbée à la
fusion). À pression constante, $\Delta H = Q = \phi t_{2}$, d'où

$-\rho\pi R^{2}L\ell_{fus} = -2\pi RLh(T_{s} - T_{a})t_{2} =\Rightarrow t_{2} = \frac{\rho R\ell_{fus}}{2h(T_{s} - T_{a})}$

Application numérique :

$t_{2} = \frac{2,3 \times 10^{3} \times 5,6 \times 10^{-4} \times 4,0 \times 10^{5}}{2 \times 100 \times 660} = \frac{5,15 \times 10^{5}}{1,32 \times 10^{5}}, t_{2} \simeq 3,9 s$

$\square$

On retrouve bien $t_{tot} = t_{1} + t_{2} \simeq 7,3 + 3,9 = 11,2$ s, valeur annoncée en Q19.

**Remarque.** Écriture compacte : en introduisant $\tau = \rho Rc/(2h)$, on a $t_{2} = \tau \frac{\ell_{fus}}{c(T_{s} - T_{a})} = 9,7 \times$

$\frac{4,0 \times 10^{5}}{1,5 \times 10^{3} \times 660} = 9,7 \times 0,40 = 3,9$ s. Le rapport $\ell_{fus}/\bigl(c(T_{s} - T_{a})\bigr) \simeq 0,40$ mesure le « poids » de la

chaleur latente devant la chaleur sensible restante : la solidification représente environ un tiers du
temps total.

**Commentaire du correcteur.** Deux fautes de raisonnement guettent. La première : réutiliser
l'équation différentielle (2), qui n'est plus valable pendant le palier — l'énoncé prend d'ailleurs soin
de préciser en Q13 « avant que celui-ci ne change d'état ». Pendant un changement d'état à pression
constante, $T$ est bloquée et le bilan est algébrique, pas différentiel. La seconde : le signe de la chaleur
latente. Il faut dire que la solidification libère $m\ell_{fus}$ ; l'énoncé ne donne que l'enthalpie massique
ddeessfuussi.oUn,neilcfoapuite dqouni cécernit pdrireencdtreemle'onptp $t$ os $=$ é, $m$ ce $\ell$ qu$/$ e $\bigl($ t $h$ r $S$ adu $($ i $T$ t l'$-$ ég $T$ ali$)$ t $\bigr)$ é ednesjudsteiufixanvtaleenurusneabpshorluasees ecsit-
$2 fus lat s a$
parfaitement acceptable.

**Question 18**

**Stratégie.** Deux morceaux : une décroissance exponentielle de $T_{i}$ à $T_{s}$ sur $[0,t_{1}]$, puis un palier
horizontal à $T_{s}$ sur $[t_{1},t_{tot}]$. Faire apparaître $\tau$ par la construction de la tangente à l'origine, qui
coupe l'asymptote $T = T_{a}$ à l'abscisse $\tau$.
**Rédaction.** Sur $[0,t_{1}]$, $T(t) = T_{a} + (T_{i} - T_{a})e^{-t/\tau}$ : courbe décroissante, convexe, partant de
$T_{i} = 1450^{\circ}$ C, tendant vers l'asymptote horizontale $T = T_{a}$ qu'elle n'atteint pas. La tangente à
l'origine a pour pente $-(T_{i} - T_{a})/\tau$ et coupe la droite $T = T_{a}$ exactement en $t = \tau \simeq 9,7$ s : c'est la
construction géométrique qui matérialise $\tau$ sur le graphe. Comme $t_{1} \simeq 7,3$ s $< \tau$, cette intersection
se situe au-delà de la fin de la phase de refroidissement; on la trace donc en pointillés prolongés.
Sur $[t_{1},t_{tot}]$, la température est bloquée à $T_{s} = 700^{\circ}$ C : segment horizontal de longueur $t_{2} \simeq 3,9$ s.
La courbe présente une rupture de pente en $t_{1}$ (la dérivée passe de $-(T_{s} -T_{a})/\tau \simeq -68^{\circ}$ C $\cdot s^{-1}$ à $0$).

$T (^{\circ}$ C)

$T_{i}$

tangente à l'origine

refroidissement palier de solidification
solide
$T_{s}$

$t_{2} \simeq 3,9$ s

$t_{1} \simeq 7,3$ s
asymptote $T = T_{a}$
$T^{a} t$ (s)
$t_{1} \tau t_{tot}$

**Figure 4** – Allure de $T(t)$ sur $[0;t_{tot}]$ : décroissance exponentielle de $T_{i}$ vers l'asymptote $T_{a}$, interrompue en $t_{1}$ par le palier de solidification à $T_{s}$, de durée $t_{2}$. Le temps caractéristique $\tau$ se lit à
l'intersection de la tangente à l'origine avec l'asymptote $T = T_{a}$.

**Commentaire du correcteur.** L'énoncé impose de faire apparaître explicitement $\tau$, $T_{i}$, $T_{a}$
et $T_{s}$ : quatre grandeurs, donc quatre annotations à porter sur le graphe, sous peine de perdre

mécaniquement des points. Le piège spécifique de cette figure est que $\tau > t_{1}$ : la construction de la
tangente déborde de la partie exponentielle, il faut la prolonger en pointillés et non tronquer le graphe.
Deuxième piège : dessiner le palier comme une décroissance lente, alors qu'il est rigoureusement
horizontal (température de changement d'état imposée). Troisième : ne pas oublier que la courbe
présente un point anguleux en $t_{1}$ — la dérivée est discontinue, ce n'est pas un raccordement lisse.

**II.C. Résultats et discussion sur le modèle**

**Question 19**

**Stratégie.** Comparer $t_{tot}$ à $\tau_{a}$ et $\tau_{c}$ en formant les rapports, puis en tirer une conséquence sur
la séparation des échelles de temps entre mise en forme mécanique et solidification.
**Rédaction.** Les rapports valent

$\frac{t_{tot}}{\tau_{a}} = \frac{11,2}{4,0 \times 10^{-3}} \simeq 2,8 \times 10^{3}, \frac{t_{tot}}{\tau_{c}} = \frac{11,2}{6,8 \times 10^{-3}} \simeq 1,6 \times 10^{3}.$

La solidification est donc environ **mille à trois mille fois plus lente** que les phénomènes mécaniques de la partie I :
$\tau_{a} \sim \tau_{c} \sim 10^{-3} s \ll t_{tot} \simeq 11s$

$\square$

Conséquences.
— **Séparation des échelles, donc découplage.** La mise en forme du cheveu (étirement par le
vent, compétition avec la capillarité) est entièrement terminée quand la solidification commence
à peine. On peut donc traiter les deux problèmes séparément — ce que fait le sujet en consacrant
une partie à chacun — et considérer, comme le fait la partie II, que la géométrie est « fixée et
constante » pendant le refroidissement. L'hypothèse de l'énoncé est ainsi a posteriori justifiée
par ce calcul.
— **Mais une difficulté physique apparaît.** Puisque $\tau_{c} \ll t_{tot}$, la capillarité dispose de plus de
mille temps caractéristiques pour rompre le filament avant qu'il ne fige. Le cheveu devrait donc
se fragmenter en gouttelettes bien avant de se solidifier. Si ce n'est pas le cas, c'est grâce à la
viscosité (question 10), qui multiplie le temps de rupture par un facteur considérable et qui, de
surcroît, augmente très vite lorsque la température baisse. C'est cette course entre la rupture
capillaire freinée par la viscosité et le gel thermique qui décide de la longueur finale du cheveu
— et aucun des deux modèles du sujet, pris isolément, ne la contient.
— **Cohérence avec la partie III.** On verra en Q25 que le temps de vol balistique sans vent vaut
$\tau_{vol} \simeq 1,4$ s, soit huit fois moins que $t_{tot}$ : dans ce scénario, le cheveu retomberait encore liquide. Il
faut donc que le vent prolonge très fortement le vol pour que l'hypothèse « cylindre déjà solidifié
» de la partie III soit tenable.
**Commentaire du correcteur.** « Commenter en comparant » veut dire : calculer les rapports,
puis en tirer une conséquence physique. La conséquence attendue est le découplage des deux problèmes, qui légitime la structure même du sujet. Le raisonnement en échelles de temps — identifier
le processus lent et le processus rapide, puis figer le rapide — est un réflexe central en physique et
il est ici explicitement récompensé. Une copie excellente ajoute la remarque paradoxale (le cheveu «
devrait » casser) : c'est le genre de lecture critique qui distingue une très bonne copie d'une copie
correcte.

**Question 20**

**Stratégie.** La loi d'échelle de la diffusion thermique est $\ell^{2} \sim D_{th}\tau_{diff}$. Choisir la distance
pertinente : celle que la chaleur doit parcourir depuis le cœur jusqu'à la surface, c'est-à-dire le rayon
$R$ (et non la longueur $L$). Comparer ensuite $\tau_{diff}$ à $\tau$.

**Rédaction.** L'équation de la diffusion thermique relie une longueur à un temps par $\ell^{2} \sim D_{th} t$
(la diffusion est un processus non balistique : la distance parcourue croît comme la racine du temps).
Le trajet que la chaleur doit effectuer pour homogénéiser la température est le trajet le plus court
entre le cœur et la surface d'échange, c'est-à-dire le rayon $R$ — la surface latérale étant, d'après Q12,
la seule qui compte. D'où
$\tau_{diff} \sim \frac{R^{2}}{D_{th}}$

Application numérique :

$\tau_{diff} = \frac{(5,6 \times 10^{-4})^{2}}{3 \times 10^{-6}} = \frac{3,14 \times 10^{-7}}{3 \times 10^{-6}}, \tau_{diff} \simeq 0,10 s$

$\square$

Conclusion. On compare au temps caractéristique du refroidissement :

$\frac{\tau_{diff}}{\tau} = \frac{0,10}{9,7} \simeq 1,1 \times 10^{-2} \ll 1.$

La chaleur s'homogénéise dans le cylindre environ **cent fois plus vite** que la surface ne parvient
à l'évacuer. À chaque instant, le cylindre a donc le temps de « se remettre à l'équilibre thermique
interne » entre deux pertes surfaciques : **l'hypothèse de température uniforme est pleinement**
**justifiée**.
Formulation équivalente (nombre de Biot). La conductivité thermique de la lave se déduit de
$D_{th} = \lambda/(\rho c)$, soit $\lambda = \rho cD_{th} = 2,3 \times 10^{3} \times 1,5 \times 10^{3} \times 3 \times 10^{-6} \simeq 10$ W $\cdot m^{-1}\cdot K^{-1}$. Le nombre de
Biot vaut alors
$Bi = \frac{hR}{\lambda} = \frac{100 \times 5,6 \times 10^{-4}}{10} \simeq 5,5 \times 10^{-3} \ll 1,$

et l'on vérifie l'identité $\tau/\tau_{diff} = \lambda/(2hR) = 1/(2Bi) \simeq 91$, cohérente avec le rapport calculé cidessus. Un Biot très petit signifie que la résistance thermique interne (conduction dans la lave) est
négligeable devant la résistance externe (échange avec l'air) : c'est exactement la condition de validité
du modèle à température uniforme, dit « à capacité concentrée ».
**Commentaire du correcteur.** Le choix de la distance géométrique est le point de la question :
prendre $L = 1$ cm au lieu de $R = 0,56$ mm donnerait $\tau_{diff} = 33$ s $> \tau$ et conduirait à la conclusion
inverse. Il faut donc justifier ce choix en une phrase (la chaleur sort par la surface latérale, elle
traverse au plus un rayon). Deuxième exigence : le mot « conclure » impose un rapport chiffré et
une phrase de validation — écrire $\tau_{diff} = 0,1$ s sans le comparer à $\tau$ ne conclut rien. Le nombre
de Biot n'est pas au programme de la filière et n'est nullement exigé; le raisonnement en temps
caractéristiques est parfaitement suffisant et c'est lui qui est attendu.

**Question 21**

**Stratégie.** Passer en revue systématiquement les hypothèses : géométrie, mode d'échange, propriétés du matériau, nature du changement d'état, environnement. Quantifier au moins une critique
— c'est ce qui distingue une liste d'une analyse.
**Rédaction.** Le modèle repose sur six hypothèses fortes, dont plusieurs sont discutables.
1. Le rayonnement est totalement négligé — et c'est la critique la plus grave. À $T_{i} = 1450^{\circ}$ C $=$
$1723$ K, la densité de flux radiatif émise par un corps quasi noir vaut, d'après la loi de Stefan,

$\varphi_{ray} = \epsilon\sigma \bigl(T_{i}^{4} - T_{a}^{4}\bigr) \simeq 0,9 \times 5,67 \times 10^{-8} \times (1723)^{4} \simeq 4,5 \times 10^{5} W \cdot m^{-2},$

à comparer à la densité de flux conducto-convective $h(T_{i} -T_{a}) = 100\times1410 = 1,4\times10^{5}$ W $\cdot m^{-2}$. Le
rayonnement est donc **trois fois plus intense** que la convection : le négliger est illégitime. En le

prenant en compte, on définirait un coefficient d'échange radiatif équivalent $h_{ray} \simeq \varphi_{ray}/(T_{i}-T_{a}) \simeq$
$3,2\times10^{2}$ W $\cdot m^{-2}\cdot K^{-1}$, soit un $h$ effectif de l'ordre de $4\times10^{2}$ et un $t_{tot}$ réel de l'ordre de $3$ s seulement.
Cette critique est d'autant plus légitime que la lave incandescente est justement visible de loin, ce
qui est la manifestation directe de ce rayonnement. Notons que la loi de Stefan n'est pas exigible
dans cette filière : l'argument qualitatif (« la lave rayonne dans le visible, c'est un mode de transfert
qui manque ») suffit.
2. La géométrie est supposée fixée et constante. C'est en contradiction avec la partie I, où le
cylindre s'allonge et s'affine continûment. Or $\tau \propto R$ : si le rayon diminue pendant le refroidissement,
$\tau$ diminue aussi et le refroidissement s'accélère. Le modèle surestime donc $t_{tot}$. Cela dit, la séparation
des échelles établie en Q19 rend cette approximation raisonnable pour un cheveu déjà formé.
3. $h$ est pris constant et égal à $100$ SI. Le coefficient conducto-convectif dépend en réalité du
régime d'écoulement autour du cylindre, donc de la vitesse relative $\Vert\vec{v} - \vec{u}\Vert$ et du rayon (via le
nombre de Reynolds et une corrélation du type $Nu \propto Re^{1/2}$). Comme la vitesse relative varie
fortement pendant le vol (partie III), $h$ ne peut pas être constant.
4. La lave n'est pas un corps pur. C'est un mélange de silicates : elle n'a pas de température de
solidification unique mais un intervalle de solidification (solidus / liquidus) de plusieurs centaines de
degrés. L'idée d'un palier net à $T_{s} = 700^{\circ}$ C est une idéalisation. De plus, l'introduction indique que
les cheveux sont des fibres de verre : il ne s'agit donc pas d'une cristallisation mais d'une transition
vitreuse, qui ne libère pas de chaleur latente franche — le terme $m\ell_{fus}$ est alors surestimé.
5. Les propriétés thermophysiques sont supposées constantes. $c$, $\rho$, $\ell_{fus}$ et $D_{th}$ sont pris indépendsoalnidtse.dLealavistceomspitéér,aetluler,evaalroiresdqeupelul'soineuprsarocrodurrets $7$ d $5$ e $0g^{\circ}$ rCan;d $\rho$ eucrhsaunrgeceetninotuertvreallaeu. passage liquide $\rightarrow$

6. La solidification est supposée homogène. En pratique, elle démarre à la surface et progresse
vers le cœur : il se forme une croûte solide qui isole thermiquement le cœur encore liquide (problème
de Stefan à front mobile). Cela contredit l'idée que tout le cylindre change d'état simultanément
à température uniforme — même si le très faible nombre de Biot ( $5,5 \times 10^{-3}$) limite l'ampleur de
l'écart.
7. L'environnement est idéalisé. La température de l'air est prise à $T_{a} = 40^{\circ}$ C alors que le
cheveu naît au sein d'une gerbe de lave, dans un panache de gaz volcaniques extrêmement chauds :
localement, $T_{a}$ est bien supérieure et le refroidissement initial est plus lent que prévu. Le cheveu est
de plus en mouvement, ce que le modèle ignore.
**Commentaire du correcteur.** Une question « formuler des critiques » se note sur la pertinence
et sur la hiérarchisation : mieux vaut trois critiques argumentées et classées par importance qu'une
liste de dix banalités. La critique attendue en priorité est l'oubli du rayonnement, car elle est chiffrable
avec les seules données de l'énoncé (la température est élevée, et le rayonnement varie en $T^{4}$); la
seconde est la constance de la géométrie, en contradiction directe avec la partie I. Piège à éviter :
critiquer l'hypothèse de température uniforme, qui vient au contraire d'être validée en Q20 — c'est
le signe d'une copie qui n'a pas relu la question précédente. Une critique n'a de valeur que si l'on
indique le sens de l'erreur commise (ici : le modèle surestime $t_{tot}$).
## Partie III — Mécanique : transport des cheveux de Pélé

Données de la partie : $m = 2,3 \times 10^{-5}$ kg, $L = 1$ cm, $R = 0,56$ mm, $g = 10$ m $\cdot s^{-2}$, $\Vert\vec{v}_{0}\Vert = v_{0} =$
$10$ m $\cdot s^{-1}$, $u = 20$ m $\cdot s^{-1}$, $k \simeq 1m^{-1}$.

**III.A. Vent et frottements négligés**

**Question 22**

**Stratégie.** PFD dans le référentiel terrestre galiléen avec la seule pesanteur, projection sur les
deux axes, double intégration avec les conditions initiales sur la position et la vitesse.
**Rédaction.** Système : le cheveu de Pélé solidifié, assimilé à un point matériel de masse $m$. Référentiel : terrestre, supposé galiléen. Bilan des forces : le poids $P\vec = -mg\vec{e}_{y}$ seul (vent et frottements
négligés par hypothèse).
Le principe fondamental de la dynamique donne $m\vec{a} = P\vec$, soit $\vec{a} = -g\vec{e}_{y}$. En projection :

$\left\{\right\}\left\{\frac{d^{2}x}{dt^{2}} = 0$

$\right\}\left\{\frac{d^{2}y}{dt^{2}} = -g$

Conditions initiales : $x(0) = y(0) = 0$ (origine au sommet du volcan) et $\vec{v}(0) = v_{0} cos\alpha\vec{e}_{x} +$
$v_{0} sin\alpha\vec{e}_{y}$.
Première intégration :

$\frac{dx}{dt} = v_{0} cos\alpha, \frac{dy}{dt} = -g t + v_{0} sin\alpha.$

Seconde intégration :
$\left\{x(t) = v_{0} cos\alpha t$
$\left\{y(t) = -\frac{1}{2}g t^{2} + v_{0} sin\alpha t$

$\square$

Le mouvement est donc uniforme selon $\vec{e}_{x}$ et uniformément accéléré selon $\vec{e}_{y}$.

$y 2 2$
flèche $h = \frac{v_{0} sin \alpha}{2g}$

$\vec{v}_{0}$

$\alpha$
$O$ portée $D x$

volcan

**Figure 5** – Tir balistique sans vent ni frottement : trajectoire parabolique, portée $D$ et flèche.
L'origine est au sommet du volcan et le « sol » est le plan horizontal $y = 0$.

**Commentaire du correcteur.** Question de cours, mais qui doit être rédigée complètement :
système, référentiel, bilan des forces, PFD, projection, intégrations avec constantes justifiées. C'est
la question la plus rentable du sujet et la moins bien rédigée en général — beaucoup de copies
écrivent les résultats de mémoire sans les constantes d'intégration. Piège de signe : $-g$ car l'axe $\vec{e}_{y}$
est ascendant (voir figure 6). Piège d'oubli : la poussée d'Archimède de l'air n'est pas mentionnée
par l'énoncé; on peut la citer et la négliger d'un mot ( $\rho_{a}/\rho \simeq 6 \times 10^{-4}$).

**Question 23**

**Stratégie.** Éliminer le temps entre $x(t)$ et $y(t)$.
**Rédaction.** Pour $\alpha /= \pi/2$, $cos\alpha /= 0$ et la première équation s'inverse : $t = \frac{x}{v_{0} cos\alpha}$. En

reportant dans $y(t)$ :
$y = -\frac{1}{2}g \frac{x^{2}}{v^{2} cos^{2} \alpha} + v_{0} sin\alpha \frac{x}{v_{0} cos\alpha},$

$0$
$y(x) = xtan\alpha - \frac{g x^{2}}{2v^{2} cos^{2} \alpha}$

$0$
$\square$

C'est l'équation d'une **parabole** de concavité tournée vers le bas (le coefficient de $x^{2}$ est négatif).
Numériquement, pour $\alpha = \pi/4$, $v_{0} = 10$ m $\cdot s^{-1}$ et $g = 10$ m $\cdot s^{-2}$ : $y = x - 0,1x^{2}$ (en mètres).

**Commentaire du correcteur.** Deux détails de rigueur distinguent une bonne copie : préciser
la restriction $\alpha /= \pi/2$ qui autorise la division par $cos\alpha$, et nommer la courbe obtenue (parabole).
L'erreur de calcul la plus fréquente est d'oublier le carré au dénominateur : $cos^{2} \alpha$, pas $cos\alpha$, car $x^{2}$
apporte deux facteurs. Un contrôle rapide : $y(x)$ doit s'annuler en $x = 0$, ce qui est bien le cas.

**Question 24**

**Stratégie.** La portée est la racine non nulle de $y(x) = 0$; la maximiser revient à maximiser $sin2\alpha$.
Terminer par l'application numérique et par la réponse à la question sanitaire, qui est explicitement
posée.
**Rédaction.** Portée. On résout $y(D) = 0$ avec $D /= 0$ :

$2 2 2$
$D tan\alpha = \frac{gD^{2}}{2v^{2} cos^{2} \alpha} =\Rightarrow D = \frac{2v_{0} cos \alpha tan\alpha}{g} = \frac{2v_{0} sin\alpha cos\alpha}{g},$

$0$
soit, en utilisant $2sin\alpha cos\alpha = sin(2\alpha)$ :

$2$
$D = \frac{v_{0} sin(2\alpha)}{g}$

Maximisation. $v_{0}^{2}/g$ est fixé; $D$ est donc maximale quand $sin(2\alpha)$ l'est, c'est-à-dire quand
$sin(2\alpha) = 1$, soit $2\alpha = \pi/2$ :

$\circ 2$
$\alpha_{max} = \frac{\pi}{4} = 45 , D_{max} = \frac{v_{0}}{g} = \frac{(10)^{2}}{10} = 10 m$

$\square$

Risque sanitaire. $D_{max} = 10$ m est **dérisoire**. Les cheveux retomberaient tous sur les flancs
immédiats du cratère, c'est-à-dire dans une zone déjà interdite au public et évidemment dépourvue
de cultures et de bétail. **Aucun risque sanitaire** n'existerait dans ce modèle. Or l'introduction
du sujet affirme que les cheveux sont retrouvés « à des kilomètres du lieu de leur formation jusqu'à
des zones agricoles », soit deux à trois ordres de grandeur de plus. Le modèle sans vent est donc en
contradiction flagrante avec l'observation : c'est précisément ce qui motive la partie III.B et prouve
que le vent n'est pas une correction, mais le mécanisme dominant du transport.
**Commentaire du correcteur.** La question comporte quatre demandes distinctes (expression
littérale, angle optimal, application numérique, discussion sanitaire) : il faut répondre aux quatre,
la dernière étant la plus souvent oubliée alors qu'elle est la plus facile. Erreur classique sur la

maximisation : dériver $D$ par rapport à $\alpha$ est parfaitement licite mais inutilement long; reconnaître
$sin(2\alpha)$ va cinq fois plus vite. Autre piège : conclure « la portée maximale est $\pi/4$ » — l'angle et la
portée sont deux réponses différentes. Enfin, la discussion sanitaire attend une comparaison chiffrée
aux kilomètres annoncés en introduction, pas un simple « c'est peu ».

**Question 25**

**Stratégie.** Le temps de vol est la racine non nulle de $y(t) = 0$; application numérique pour
$\alpha = \pi/4$, puis comparaison à $t_{tot}$ (partie II) et au temps caractéristique des frottements que l'on
s'apprête à introduire.
**Rédaction.** On résout $y(\tau_{vol}) = 0$ avec $\tau_{vol} /= 0$ :

$-\frac{1}{2}g \tau_{vol}^{2} + v_{0} sin\alpha \tau_{vol} = 0 =\Rightarrow \tau_{vol} = \frac{2v_{0} sin\alpha}{g}$

$\sqrt{2}$
Pour $\alpha = \pi/4$, $sin\alpha =$ :
$2$
$\sqrt{2}$
$\sqrt{2}$
$\tau_{vol} = \frac{2 \times 10 \times 2}{10} = , \tau_{vol} \simeq 1,4 s$

$\square$

Commentaire. Ce temps de vol appelle trois remarques, toutes défavorables au modèle.
— **Contre** $t_{tot}$ **:** $\tau_{vol} \simeq 1,4$ s $\ll t_{tot} \simeq 11,2$ s. Le cheveu retomberait au sol avant même d'être
solidifié, ce qui ruine l'hypothèse de départ de la partie III (« cylindre de lave indéformable,
supposé déjà solidifié »). Le modèle est donc internement incohérent tant que le vol reste aussi
court.
— **Contre le temps de freinage :** avec $k \simeq 1m^{-1}$ et une vitesse caractéristique $v \sim 10$ m $\cdot s^{-1}$, le
temps caractéristique du frottement quadratique vaut $\tau_{frott} \sim \frac{1}{kv} \simeq \frac{1}{1 \times 10} = 0,1$ s, soit quatorze

fois plus court que $\tau_{vol}$. Négliger les frottements est donc totalement illégitime : ils agissent sur
toute la durée du vol et le modifient qualitativement. C'est exactement ce que la partie III.B va
corriger.
— **Contre l'observation :** un vol de $1,4$ s ne peut évidemment pas emmener un objet à plusieurs
kilomètres. Il faut un mécanisme qui prolonge considérablement le vol : ce sera le vent, qui
maintient le cheveu quasiment en suspension (Q31).
**Commentaire du correcteur.** Le calcul est immédiat; c'est le commentaire qui est noté. Le
réflexe attendu est de comparer $\tau_{vol}$ à un autre temps du sujet — et le sujet en fournit deux excellents,
$t_{tot}$ de la partie II et le temps de freinage déducti $\surd$ b de $k$. Une copie qui se contente d'écrire « $1,4$ s,
$\frac{le}{2}$
c'est court » ne dit rien. Petit piège de calcul : $\simeq 1,41$, et non $2$; et $\tau_{vol}$ est bien le double du
temps de montée $v_{0} sin\alpha/g$, par symétrie de la parabole.

**III.B. En présence de vent**

**Question 26**

**Stratégie.** Écrire $Re = \rho_{a} V D_{c}/\eta_{a}$ en choisissant la longueur caractéristique pertinente pour
l'écoulement autour du cylindre : son diamètre transverse $2R$, et non sa longueur.
**Rédaction.** Le nombre de Reynolds compare le transport convectif de quantité de mouvement
à sa diffusion visqueuse :
$Re = \frac{\rho_{a} V D_{c}}{\eta_{a}},$

où $\rho_{a}$ et $\eta_{a}$ sont la masse volumique et la viscosité du fluide (l'air), $V$ la vitesse relative caractéristique
entre l'objet et le fluide, et $D_{c}$ la dimension caractéristique transverse à l'écoulement.
Ici l'écoulement contourne le cylindre perpendiculairement à son axe : la dimension pertinente est
le diamètre $D_{c} = 2R = 1,12\times10^{-3}$ m. La vitesse caractéristique est celle du vent, $V = u = 20$ m $\cdot s^{-1}$.
D'où
$Re = \frac{1,3 \times 20 \times 1,12 \times 10^{-3}}{2 \times 10^{-5}} = \frac{2,91 \times 10^{-2}}{2 \times 10^{-5}}, Re \simeq 1,5 \times 10^{3}$

$\square$

**Commentaire du correcteur.** Le choix de $D_{c}$ est le seul vrai enjeu : prendre $L = 1$ cm
donnerait $Re \simeq 1,3 \times 10^{4}$, valeur qui conduit heureusement à la même conclusion en Q27, mais qui
n'est pas la bonne dimension physique — l'écoulement « voit » la section transverse. Il faut donc
justifier ce choix en une phrase. Deuxième piège, plus grave : utiliser $\rho$ et $\eta$ de la lave au lieu de
ceux de l'air. Le nombre de Reynolds caractérise l'écoulement du fluide environnant, jamais le solide.
Vérification de bon sens : $Re$ est sans dimension, on doit obtenir un nombre pur.

**Question 27**

**Stratégie.** Comparer $Re$ à $Re_{c} \simeq 100$ et appliquer la règle rappelée par l'énoncé.
**Rédaction.** On a $Re \simeq 1,5 \times 10^{3}$ et $Re_{c} \simeq 100$, donc

$\frac{Re}{Re_{c}} \simeq 15 \gg 1.$

Le nombre de Reynolds étant très supérieur au Reynolds critique, la **convection (l'inertie du**
**fluide) l'emporte largement sur la viscosité**. D'après la règle rappelée par l'énoncé, les forces
de frottement sont alors **quadratiques** en vitesse relative :

$F\vec = - \frac{1}{2}\rho_{a}C_{D}S_{ref} \Vert\vec{v} - \vec{u}\Vert(\vec{v} - \vec{u})$ (frottement quadratique)

$\square$

C'est bien la forme des équations (3) fournies par l'énoncé, où l'accélération de frottement s'écrit
$-k\Vert\vec{v}-\vec{u}\Vert(\vec{v}-\vec{u})$ : la norme de la vitesse relative multiplie le vecteur vitesse relative, ce qui donne bien
un module proportionnel au carré et une direction opposée au mouvement relatif. C'est également
cohérent avec la partie I, où la force du vent sur le cylindre était déjà écrite $F_{v} = \frac{1}{2}\rho_{a}C_{D}Su^{2}$.

Contrôle du coefficient $k$. Avec $S_{ref} = 2RL$ (aire projetée du cylindre vu de côté) et $m = \rho\pi R^{2}L$,
l'accélération de frottement vaut

$\frac{1}{2}$
$\frac{F}{m} = \frac{\rho_{a}C_{D} (2RL)}{\rho\pi R^{2}L}\Vert\vec{v}_{r}\Vert v_{r} = \frac{\rho_{a}C_{D}}{\pi\rho R}\Vert\vec{v}_{r}\Vert v_{r},$

soit $k = \frac{\rho_{a}C_{D}}{\pi\rho R} \simeq 0,32m^{-1}$. L'énoncé retient $k = \frac{\rho_{a}C_{D}}{\rho R} \simeq 1m^{-1}$ : les deux expressions ne diffèrent

que par le facteur géométrique $\pi$, absorbé dans le caractère « d'ordre $1$ » du coefficient de traînée
et dans l'imprécision du modèle. On adoptera dans toute la suite la valeur de l'énoncé, $k \simeq 1m^{-1}$,
comme demandé.
**Commentaire du correcteur.** La réponse tient en une ligne, mais il faut la justifier par la
comparaison numérique à $Re_{c}$ et non par une affirmation. Piège de raisonnement fréquent : croire
que $Re$ grand signifie « fluide très visqueux » — c'est l'inverse, un grand Reynolds signifie que
la viscosité est négligeable devant l'inertie. Le lien à faire ensuite avec la forme des équations (3)
données juste après est un bonus qui montre que l'on a lu l'énoncé jusqu'au bout. Le contrôle du
facteur $\pi$ n'est pas attendu, mais signaler honnêtement un écart de facteur numérique avec l'énoncé,
plutôt que de le passer sous silence, est toujours bien vu.

Question 28

Stratégie. Identifier le schéma d'Euler explicite : chaque ligne est de la forme $X_{n+1} = X_{n}+\dot{X}_{n} dt$.
La ligne 8 met à jour $y$ (dont la dérivée est $v_{y}$), la ligne 10 met à jour $v_{y}$ (dont la dérivée est donnée
par la deuxième équation (3)). Vérifier la cohérence avec les lignes 7 et 9 déjà écrites.
Rédaction. La méthode d'Euler explicite consiste à approcher, sur un pas de temps $dt$ petit,

$X(t + dt) \simeq X(t) + \frac{dX}{dt}(t) \times dt.$

Ligne 8 — mise à jour de l'ordonnée. On a $\frac{dy}{dt} = v_{y}$, donc $y_{new} = y + v_{y} dt$, par analogie exacte

avec la ligne 7 ( `x_new = x+vx*dt`). D'où :

`y_new = y+vy*dt`

Ligne 10 — mise à jour de la vitesse verticale. La seconde équation (3) donne

$\frac{dv_{y}}{dt} = -g - k \Vert\vec{v} - \vec{u}\Vert v_{y},$ avec $\Vert\vec{v} - \vec{u}\Vert = y.$
$\sqrt{(v_{x} - u)^{2} + v^{2}}$

La ligne 9 fournit le modèle d'écriture de cette norme ( `np.sqrt((vx-u)**2+vy**2)`), qu'il suffit de
reprendre. D'où :
```
vy_new = vy-(g+k*np.sqrt((vx-u)**2+vy**2)*vy)*dt
```
ligne 8 : `y_new = y+vy*dt`
ligne 10 : `vy_new = vy-(g+k*np.sqrt((vx-u)**2+vy**2)*vy)*dt`

$\square$

Programme complet, exécutable tel quel :

`import numpy as np`
```
import matplotlib.pyplot as plt
```
```
"""Fonction qui calcule les grandeurs mecaniques selon la methode d'Euler"""
def euler_step(t,x,y,vx,vy,k,g,dt,u):
t_new = t+dt
x_new = x+vx*dt
y_new = y+vy*dt
vx_new = vx-k*np.sqrt((vx-u)**2+vy**2)*(vx-u)*dt
vy_new = vy-(g+k*np.sqrt((vx-u)**2+vy**2)*vy)*dt
return(t_new,x_new,y_new,vx_new,vy_new)
```
```
"""Introduction des valeurs des parametres utiles au probleme"""
u,g,k,alpha,V0 = 20,10,1,0.25*np.pi,10
```
```
"""Valeur du pas de temps dt"""
dt = 1e-2
```
```
"""Introduction des valeurs initiales des grandeurs mecaniques"""
t,x,y,vx,vy = 0,0,0,V0*np.cos(alpha),V0*np.sin(alpha)
```
```
"""Creation des vecteurs pour stocker les valeurs des grandeurs mecaniques"""
```

`t_arr = [t]`
`x_arr = [x]`
`y_arr = [y]`
`vx_arr = [vx]`
`vy_arr = [vy]`

`"""Remplissage des vecteurs"""`
```
""" la commande np.append(V,e) ajoute l'element e au bout de la liste V """
while y >= 0 :
(t,x,y,vx,vy) = euler_step(t,x,y,vx,vy,k,g,dt,u)
t_arr = np.append(t_arr,t)
x_arr = np.append(x_arr,x)
y_arr = np.append(y_arr,y)
vx_arr = np.append(vx_arr,vx)
vy_arr = np.append(vy_arr,vy)
```
```
"""Affichage de la trajectoire"""
plt.plot(x_arr,y_arr,"-")
plt.show()
```
**Commentaire du correcteur.** Trois pièges d'écriture. Premier : le signe du terme de pesanteur.
L'équation contient $-g$, donc soit on écrit `vy_new = vy+(-g-k*...*vy)*dt`, soit on factorise le
signe comme ci-dessus; écrire `vy_new = vy-g*dt-k*...*vy` en oubliant le `*dt` sur le second terme
est l'erreur la plus fréquente. Deuxième : c'est bien $v_{y}$ (et non $v_{y} - u$) qui apparaît en facteur
dans l'équation verticale, puisque le vent est purement horizontal — la norme, elle, contient $v_{x} - u$.
Troisième : le schéma est explicite, donc toutes les valeurs du membre de droite sont prises à l'instant
$t$ (variables `vx`, `vy` sans indice `_new`); utiliser `vx_new` dans le calcul de `vy_new` transformerait le
schéma en méthode semi-implicite, ce que la structure de la fonction interdit d'ailleurs (l'ordre des
lignes importe). Enfin, l'énoncé demande de « recopier la ligne en entier » : rendre uniquement le
membre de droite fait perdre des points de forme.

**Question 29**

**Stratégie.** Traduire la condition `while y >= 0` en langage physique, puis confronter cette
convention à la géométrie réelle d'un volcan.
**Rédaction.** Interprétation. La boucle `while y >= 0` est exécutée tant que l'altitude du cheveu
reste supérieure ou égale à zéro. Comme l'origine du repère est placée au sommet du volcan, d'où le
cheveu est projeté, la condition d'arrêt signifie :

« on arrête la simulation dès que le cheveu redescend en dessous de l'altitude de son point de
lancement »,

c'est-à-dire dès qu'il franchit le plan horizontal passant par le sommet. Le sol est donc modélisé
par ce plan izontal $y = 0$. La boucle termine bien : la vitesse verticale devient négative (Q31 :
$\frac{hor}{g/k}$
$v_{y,\infty} = -\surd$ ), donc $y$ décroît sans borne et la condition finit nécessairement par être violée.

Critique du choix de modélisation. Ce choix est physiquement très discutable.
— Un volcan n'est pas un plateau mais un **cône** : autour du sommet, le sol descend. Un cheveu qui
passe sous $y = 0$ n'a donc nullement atterri — il survole encore le flanc du volcan, à des centaines
de mètres au-dessus du sol réel. La simulation s'arrête bien trop tôt.
— La portée en est **dramatiquement sous-estimée**. C'est d'ailleurs pourquoi l'énoncé précise,
juste après, que « si on poursuit la résolution numérique au-delà de $y = 0$ », on obtient les
trajectoires du document 2, qui descendent jusqu'à $y = -2,5$ m — et c'est tout l'objet des
questions 30 à 33 que d'aller chercher le vrai point d'impact sur le flanc.

— Le **critère correct** serait de comparer l'altitude du cheveu à l'altitude du terrain au même
abscisse : il faudrait remplacer `while y >= 0` par `while y >= profil(x)`, où `profil` décrit la
ligne de crête du document 3. La condition d'arrêt deviendrait alors l'intersection de la trajectoire
et du relief — exactement la construction géométrique de la question 33.
— Enfin, ce critère n'a de sens que pour un tir vers l'aval. Le vent étant orienté selon $+\vec{e}_{x}$ et la
trajectoire partant vers les $x > 0$, c'est bien le cas ici.
Autres remarques numériques. La méthode d'Euler explicite est d'ordre $1$ : l'erreur glob $\surd$ ale est
$-_{2} \surd$
proportionnelle à $dt$. Avec $dt = 10$ s et un temps caractéristique de freinage $1/ gk = 1/ 10 \simeq$
$0,32$ s, on a $dt \simeq 0,03\times$ ce temps : la discrétisation est acceptable, mais un pas dix fois plus petit
serait plus sûr. Notons enfin que le test étant effectué avant l'incrémentation, la dernière valeur
stockée est toujours celle du premier point d'altitude négative : le point d'impact exact demande
une interpolation entre les deux derniers points.
**Commentaire du correcteur.** La question est en deux temps — « interpréter » puis « commenter le choix » — et la deuxième partie vaut plus que la première. L'attendu central est de repérer
que $y = 0$ est l'altitude du sommet, pas celle du sol, ce que l'énoncé a soigneusement installé en III.A
(« l'origine du repère correspond au sommet du volcan »). Une copie qui écrit « la boucle s'arrête
quand l'objet touche le sol » a manqué le point. Proposer le critère corrigé `y >= profil(x)` est le
meilleur moyen de montrer que l'on a compris, et cela prépare directement la question 33.

**Question 30**

**Stratégie.** Décrire l'allure des courbes (phase parabolique puis droite), relier la pente asymptotique à $u$, puis en déduire les deux conséquences demandées : transport kilométrique et dispersion
spatiale.
**Rédaction.** Lecture du document 2. Les quatre trajectoires partent toutes de l'origine avec la
même vitesse initiale ( $v_{0} = 10$ m $\cdot s^{-1}$, $\alpha = \pi/4$) et ne diffèrent que par $u$. Chacune se décompose en
deux phases nettement distinctes.
— **Une phase transitoire courte** ( $x \lesssim 5$ à $10$ m) : le cheveu monte, atteint un maximum d'altitude
inférieur à $1$ m — bien plus bas que la flèche de $2,5$ m du tir balistique sans frottement (Q22)
— puis redescend. Le frottement dissipe très vite l'énergie cinétique initiale : c'est cohérent avec
$\tau_{frott} \simeq 0,1$ s $\ll \tau_{vol}$ (Q25).
— **Une phase asymptotique rectiligne** : au-delà, chaque courbe devient une droite de pente
négative constante. Le cheveu a oublié ses conditions initiales et est entré dans le régime limite
étudié en Q31 : il est entraîné horizontalement à la vitesse du vent et tombe à vitesse verticale
constante.
— **Effet de** $u$ **:** plus le vent est fort, plus la pente de cette droite est faible en valeur absolue, et
plus la trajectoire s'étire loin. Pour une même descente de $2,5$ m, le cheveu parcourt environ $21$ m
à $u = 15$ m $\cdot s^{-1}$ et près de $38$ m à $u = 30$ m $\cdot s^{-1}$.

$1$

$0$
)
m(
$y$
e
du $-1 \sqrt{g/k}$
tit
la $-_{1}$ pente $-$
$u = 15 m \cdot s u$
$u = 20 m \cdot s^{-1}$
$-2 -_{1}$
$u = 25 m \cdot s$
$u = 30 m \cdot s^{-1}$

$0 5 10 15 20 25 30 35 40$
abscisse $x$ (m)

**Figure 6** – Reconstruction des trajectoires du document 2 (intégration du système (3) par la
méthode d'Euler, $dt = 10^{-3}$ s, $\alpha = \pi/4$, $v_{0} = 10$ m $\cdot s^{-1}$, $k = 1m^{-1}$, $g = 10$ m $\cdot s^{-2}$). Après un
transitoire de quelques mètres, chaque trajectoire devient une droite dont la pente ne dépend que
de $u$.

$\sqrt{g/k}$
Pourquoi un transport kilométrique? La pente asymptotique vaut (Q32) $\frac{dy}{dx} = -$ , soit
$-_{1} u$
$-0,16$ pour $u = 20$ m $\cdot$ s : le cheveu ne perd que $160$ m d'altitude par kilomètre parcouru horizontalement. Or le sommet du Piton de la Fournaise culmine à $2632$ m. Si le cheveu était lâché au-dessus
d'une plaine, il pourrait donc voler $2632/0,16 \simeq 16$ km avant de toucher le sol. Mieux encore : le flanc
du volcan descend lui aussi, et plus vite que la trajectoire (Q33), de sorte que le cheveu ne rattrape
jamais le relief et poursuit sa course jusqu'à la plaine côtière. La cause physique profonde est la
très faible **vitesse limite de chute** $\surd g/k = 3,2$ m $\cdot s^{-1}$, conséquence directe du très grand rapport
surface/masse d'une fibre : le cheveu se comporte comme une plume, quasiment en suspension dans
l'air, entraîné à la vitesse du vent.
Pourquoi une dispersion sur de grandes surfaces? Parce que la distance parcourue est extraordinairement sensible à des paramètres qui varient tous d'un cheveu à l'autre et d'un instant à
l'autre :
— la portée est proportionnelle à $u$, or le vent fluctue en intensité (rafales, turbulence) — un facteur
$2$ sur $u$ double la distance;
— le vent fluctue aussi en direction, ce qui étale les points de chute en azimut et transforme une
ligne en un secteur, donc u $\surd$ distance en une surface ;
$\frac{ne}{k}$
— la portée varie comme $1/$ et $k \propto 1/R$ : les cheveux les plus fins ont un $k$ plus grand, donc
une vitesse limite plus faible... et volent encore plus loin. La dispersion naturelle des diamètres
(« une fraction de millimètre ») engendre donc une large dispersion des portées;
— les conditions initiales ( $v_{0}$, $\alpha$) varient d'une projection à l'autre, même si le document 2 montre
que leur influence s'efface rapidement dans le régime asymptotique;
— enfin, l'altitude de départ et le relief varient selon le point d'émission de la gerbe.
Le résultat est un **panache de retombée** très étalé, ce qui explique que des zones agricoles entières
puissent être contaminées.
**Commentaire du correcteur.** La question comporte trois demandes explicites : allure, transport kilométrique, dispersion. Il faut y répondre en trois blocs identifiables. Le point de raisonnement
décisif est de reconnaître la droite asymptotique et de la relier au régime de vitesse limite — beaucoup de copies décrivent les courbes comme « des paraboles plus ou moins étalées », ce qui est
faux et ferme la porte aux questions 31 à 33. Pour la dispersion, l'attendu minimal est la variabilité

du vent; mentionner en plus la dispersion des tailles de cheveux (donc de $k$) et la variabilité de la
direction du vent est ce qui fait la différence. Attention à ne pas confondre les deux questions : la
première porte sur la distance parcourue, la seconde sur l'étalement des points de chute.

**Question 31**

**Stratégie.** Supposer que les vitesses tendent vers des limites finies, donc que les dérivées tendent
vers zéro, puis résoudre le système algébrique obtenu en discutant soigneusement le cas $\Vert\vec{v} -\vec{u}\Vert = 0$.
fi $\surd$ nie **R** s. **é** A **d** l **a** o **c** r **t** s **i** l $o_{2}$ e **n** s**.** déS $r_{2}$ uivpépeosstoennsdqeunte,vperosu $0$ r e $t$ tslueffisysastmèmmeen(t3)gdraonndn,e $và^{x}$ l $($ a $t)$ li $\rightarrow$ mit $ve^{x},^{,\infty}$ eneptos $va^{y}$ n $(t$ t$)N\rightarrow=v^{y}\Vert^{,}\vec{v}_{\infty}^{\infty}$, $-$ lim $\vec{u}\Vert$ ite $=$ s

$(v_{x,\infty} - u) + v_{y,\infty}$ : $\Bigl\{$

$0 = -k N (v_{x,\infty} - u) (i)$
$0 = -g - k N v_{y,\infty} (ii)$

Exploitation de (ii). Elle impose $k N v_{y,\infty} = -g /= 0$, donc en particulier $N /= 0$ et $v_{y,\infty} /= 0$.
Plus précisément, $k > 0$ et $N > 0$ imposent $v_{y,\infty} < 0$ : le cheveu descend, ce qui est bien conforme
à l'intuition.
Exploitation de (i). Puisque $k /= 0$ et $N /= 0$, on peut simplifier :

$v_{x,\infty} - u = 0 =\Rightarrow v_{x,\infty} = u$

$\sqrt{0 + v^{2}}$
Retour dans (ii). La vitesse relative se réduit alors à sa composante verticale : $N = y_{,\infty} =$
$\vert v_{y,\infty}\vert = -v_{y,\infty}$ (car $v_{y,\infty} < 0$). L'équation (ii) devient

$2 \surd$
$-g - k (-v_{y,\infty})v_{y,\infty} = 0 =\Rightarrow k v_{y,\infty} = g =\Rightarrow \vert v_{y,\infty}\vert = \frac{g}{k},$

et comme $v_{y,\infty} < 0$ :
$\surd$
$v_{y,\infty} = - \frac{g}{k}$

$\square$

Nom du régime. C'est un **régime permanent de chute à vitesse limite dans le vent** —
on parle aussi de régime asymptotique, de régime stationnaire, ou, en sciences de l'atmosphère, de
régime de sédimentation : le cheveu est intégralement entraîné par le vent horizontalement (il ne
subit plus aucune force horizontale car il n'a plus de vitesse relative dans cette direction) et tombe
verticalement à sa vitesse limite, pour laquelle le poids compense exactement la traînée.
$-_{1} \sqrt{10/1} -_{1}$
Valeurs numériques. $v_{x,\infty} = u = 20$ m $\cdot$ s et $v_{y,\infty} = - = -3,2$ m $\cdot$ s , soit environ
$11$ km $\cdot h^{-1}$ de vitesse de chute — la vitesse de descente d'un parachutiste sous voile, ur un objet
de $23$ mg. Le temps caractéristique d'établissement de ce régime est $1/(kN) = 1/\surd^{\frac{po}{gk}}\simeq 0,32$ s, ce

qui explique que le transitoire du document 2 soit si court.
**Commentaire du correcteur.** La difficulté est de mener rigoureusement un passage à la limite
sur un système non linéaire. Deux fautes fréquentes. Première : lire directement sur (i) que « soit
$N = 0$, soit $v_{x} = u$ » et choisir la seconde branche sans justification — il faut établir $N /= 0$, ce qui
se lit sur (ii) et non sur (i), donc traiter les équations dans le bon ordre. Seconde : oublier la valeur
aLpbreosppoalousseseardguaenn $N$ sn $N$ o $=$ m $=-$ » $v\vert_{y}va_{,}^{y}t_{\infty}^{,}t^{\infty}$ e,nj $\vert$ udestutinofibéntpoemnarirple $vh^{y}$ y $s^{,}$ i $s^{\infty}$ giqnu $=$ eed $+$ éaj $\surd$ càco $g$ émt$/$ a $k$ pb,alicg,'neeéssttd-àl'eu-dnpieoreipnuhtnrtaesccehhendvi'qeeuxupeqldiuceiamltaiooqnnu,teepsatinisodunén.fieEnnsimifimnepn,lt«e.

étiquette.

**Question 32**

**Stratégie.** La pente d'une trajectoire est $dy/dx = v_{y}/v_{x}$ ; il suffit d'y porter les limites de la
question 31.
**Rédaction.** La trajectoire est paramétrée par le temps; sa pente s'obtient par composition :

$\frac{dy}{dx} = \frac{dy/dt}{dx/dt} = \frac{v_{y}}{v_{x}},$

lleicsitreéstualnttatqsudee $vl_{x}$ a$/=$ qu $0$ e,sctieonqu3i1es:t le cas ici puisque $v_{x} \rightarrow u > 0$. En passant à la limite $t \rightarrow +\infty$ avec

$\bigl(\frac{dy}{dx}\bigr)_{\infty} = \frac{v_{y,\infty}}{v_{x,\infty}} = -\frac{1}{u}\surd\frac{g}{k}$

$\square$

La pente est constante : la trajectoire tend bien vers une droite, comme observé sur le document
2. Elle est négative (descente) et valeur absolue décroît en $1/u$. Application numérique avec
$-_{2} -_{1} \frac{sa}{g/k} -_{1}$
$g = 10$ m $\cdot$ s et $k = 1$ m , soit $\surd = 3,2$ m $\cdot$ s :

$-1$
$\frac{u (m\cdot s ) 15 20 25 30}{pente asymptotique - /u -0,21 -0,16 -0,13 -0,11}\sqrt{g/k}$

angle de descente $12^{\circ} 9,0^{\circ} 7,2^{\circ} 6,0^{\circ}$
descente par km parcouru (m) $211 158 126 105$

**Table 1** – Pente asymptotique des trajectoires en fonction de la vitesse du vent. Ces valeurs sont
exactement celles que l'on mesure sur les parties rectilignes du document 2.

**Commentaire du correcteur.** Écrire $dy/dx = v_{y}/v_{x}$ n'est pas une évidence à passer sous
silence : c'est une dérivation de fonction composée qu'il faut justifier en une ligne, avec la condition
$v_{x} /= 0$. Erreur d'inattention classique : inverser le rapport et écrire $v_{x}/v_{y}$. Autre point : la pente
est négative, il faut conserver le signe jusqu'au bout — c'est lui qui portera tout le raisonnement de
la question 33, où l'on compare une pente de trajectoire à une pente de terrain. Enfin, vérifier la
cohérence avec le document 2 (la courbe la plus pentue est bien celle du vent le plus faible) coûte
une ligne et vaut la peine.

**Question 33**

**Stratégie.** Lire sur le document 3 la dénivelée et la distance horizontale pour en déduire la
pente moyenne $p$ du flanc, puis écrire la condition géométrique : le cheveu s'éloigne durablement si
sa trajectoire descend moins vite que le terrain.
**Rédaction.** Lecture du document 3. Le profil de la ligne de crête part du sommet, à une altitude
de l'ordre de $2,6$ km (l'énoncé précise que le point culminant est à $2632$ m), et rejoint le niveau de la
mer ( $y = 0$) après une distance horizontale d'environ $13$ km. La pente moyenne du flanc est donc

$p = \vert\frac{\Delta y}{\Delta x}\vert \simeq \frac{2,6 km}{13 km} \simeq 0,20,$

soit une pente de $20\%$, correspondant à un angle $arctan(0,20) \simeq 11^{\circ}$.

Condition de transport lointain. Le cheveu reste en l'air tant que son altitude est supérieure à celle
du terrain. Partant du même point (le sommet), il s'éloigne durablement du sol si et seulement si sa

trajectoire descend moins vite que le flanc, c'est-à-dire si la valeur absolue de sa pente asymptotique
est inférieure à celle du terrain :

$\vert\frac{dy}{dx}\vert_{\infty} < p \Leftarrow\Rightarrow \frac{1}{u}\surd\frac{g}{k} < p \Leftarrow\Rightarrow u > u_{min} = \frac{1}{p}\surd\frac{g}{k}$

Application numérique :

$\sqrt{u \simeq 16 m \cdot s^{-1} \simeq 57 km \cdot h^{-1}}$
$u_{min} = \frac{1}{0,20} \times \frac{10}{1} = 5 \times 3,16, m_{in}$

$\square$

$4$
ligne de crête (document 3)
sommet à $2632$ m ; mer en $x \simeq 13$ km pente moyenne $p \simeq 0,20$
cheveu, $u = 20 m \cdot s^{-1}$ (pente $0,16$)
) $3$ cheveu, $u = 10 m \cdot s^{-1}$ (pente $0,32$)
m
k(
$y$
ed $2$
uti
tl survole le flanc, atteint la côte
a
$1$ impact sur le flanc

$0$
$0 1 2 3 4 5 6 7 8 9 10 11 12 13 14$
abscisse $x$ (km)

**Figure 7** – Condition de transport lointain. Si la pente de la trajectoire asymptotique est plus forte
que celle du flanc (cas $u = 10$ m $\cdot s^{-1}$), le cheveu percute le relief à quelques kilomètres. Si elle est
plus faible ( $u = 20$ m $\cdot s^{-1}$), l'écart au sol se creuse et le cheveu atteint la plaine côtière, à plus de
$13$ km.

Discussion. Le résultat est remarquablement cohérent avec le reste du sujet.
— La valeur du vent retenue dans toutes les données, $u = 20$ m $\cdot s^{-1}$, est supérieure à $u_{min} \simeq$
$16$ m $\cdot s^{-1}$ : le transport lointain est bien possible dans les conditions de l'énoncé.
— C'est aussi ce que suggère le document 2, où la trajectoire $u = 15$ m $\cdot s^{-1}$ (pente $0,21$) est celle qui
plonge le plus vite, tout juste plus raide que le flanc, tandis que les vents plus forts s'aplatissent
nettement. La valeur $u = 15$ est exactement le cas marginal.
— Le profil réel étant concave (raide près du sommet, doux près de la côte), la condition sur la pente
moyenne est en réalité un peu optimiste : le cheveu doit d'abord survivre au tronçon sommital,
plus pentu que la moyenne. Mais c'est justement là que sa trajectoire est encore quasi horizontale
(fin du transitoire), donc l'écart au sol se creuse très vite dès les premières centaines de mètres.
— Conclusion pratique : **à partir d'environ** $60$ **km** $\cdot h^{-1}$ **de vent**, les cheveux de Pélé quittent le
massif et atteignent les zones habitées et cultivées du littoral, à plus de $13$ km du cratère — ce qui
correspond bien à la « catastrophe naturelle » décrite en introduction. En dessous, ils retombent
sur les pentes désertes du volcan et ne présentent pas de risque sanitaire.
**Commentaire du correcteur.** C'est la question de synthèse du sujet : elle exige de combiner une lecture graphique, un résultat théorique (Q32) et un raisonnement géométrique. Le piège
principal est de comparer les mauvaises grandeurs : il faut confronter deux pentes, sans quoi le raisonnement n'a pas de sens. Le sens de l'inégalité la seconde difficulté : le cheveu va loin si sa
$\frac{est}{g/k}$
trajectoire est moins pentue que le sol, donc si $\surd /u < p$, donc si $u$ est grand — une copie qui

obtient $u < u_{min}$ doit s'alarmer, puisque cela contredirait le document 2 et le bon sens. Enfin, une
lecture graphique doit toujours être accompagnée de la précision revendiquée : ici, $p$ est connue à
$10$– $20\%$ près, donc $u_{min}$ aussi, et il serait absurde d'annoncer $u_{min} = 15,8$ m $\cdot s^{-1}$ avec trois chiffres
significatifs.
## Synthèse : les temps caractéristiques du problème

Le sujet se laisse entièrement résumer par la hiérarchie des temps qu'il construit, partie après
partie. C'est un bon réflexe de fin d'épreuve que de rassembler ces valeurs : elles se recoupent et
permettent de détecter une erreur de calcul.

$\frac{Temps Signification Expression Valeur}{-3}\sqrt{\rho/\rho_{a}}$
$\tau_{a}$ inertie du vent (étirement) $\frac{2r_{0}}{u} 4,0 \times 10$ s

$\sqrt{\rho V_{0}/\gamma} -_{3}$
$\tau_{c}$ capillarité (rupture) $6,8 \times 10$ s
$\tau_{diff}$ diffusion thermique interne $R^{2}/D 0,10$ s
$\tau_{frott}$ freinage aérodynamique $1/\surd^{\frac{th}{gk}} 0,32$ s

$\tau_{vol}$ vol balistique sans vent $2v_{0} sin\alpha/g 1,4$ s
$t_{2}$ solidification (palier) $\frac{\rho R\ell_{fus}}{2h(T_{s} - T_{a})} 3,9$ s

$t_{1}$ refroidissement $T_{i} \rightarrow T_{s} \tau ln\frac{T_{i} - T_{a}}{T_{s} - T_{a}} 7,3$ s

$\tau$ refroidissement conducto-convectif $\frac{\rho Rc}{2h} 9,7$ s

$t_{tot}$ mise en solide complète $t_{1} + t_{2} 11,2$ s

**Table 2** – Hiérarchie des temps caractéristiques. Trois familles se dégagent : la mise en forme
mécanique ( $\sim$ ms), les transitoires du vol ( $\sim 0,1$– $1$ s) et la thermodynamique ( $\sim 10$ s). Ce sont ces
séparations d'échelles qui autorisent à traiter les trois parties indépendamment.

$\tau^{a} \tau^{c} \tau^{diff} \tau^{ott fr} \tau^{vol} t2 t^{1}$, $\tau tt^{ot}$

$10^{-3} 10^{-2} 10^{-1} 1 10 10^{2} t$ (s)
mécanique des fluides (I) vol (III) thermique (II)

**Figure 8** – Échelle logarithmique des temps du problème. Les trois groupes sont séparés par plusieurs décades : le cheveu est mis en forme en quelques millisecondes, vole pendant des secondes, et
se solidifie en une dizaine de secondes.

**Bilan méthodologique de l'épreuve.** Trois compétences dominent ce sujet et suffisent à le traiter
presque entièrement.
1. **L'analyse dimensionnelle et les lois d'échelle** (Q1, Q6, Q20) : identifier les grandeurs pertinentes, construire un temps ou une longueur, ne jamais s'inquiéter du préfacteur. C'est l'outil
qui remplace, dans cette filière, la résolution d'équations aux dérivées partielles.
2. **Le bilan sur un système fermé** (Q4, Q13, Q17) : définir le système, l'isoler, écrire la conservation ou le premier principe entre $t$ et $t + dt$, simplifier. Trois questions dont la rédaction se
ressemble.

3. **La comparaison de temps caractéristiques** (Q7, Q19, Q20, Q25, Q29) : c'est littéralement le
fil rouge du sujet, et c'est là que sont placés la plupart des points de « commentaire ». Le réflexe
à avoir : dès qu'un temps est calculé, le comparer à un autre temps déjà connu et en tirer une
conséquence physique.
S'y ajoutent deux savoir-faire techniques bien identifiés : la résolution d'une équation différentielle
linéaire du premier ordre (Q15–Q16) et la lecture critique d'un schéma d'Euler (Q28–Q29). Aucune
question n'exige de connaissance exotique : la difficulté du sujet est entièrement dans la modélisation
et dans la discussion des résultats, jamais dans la technicité du calcul.
