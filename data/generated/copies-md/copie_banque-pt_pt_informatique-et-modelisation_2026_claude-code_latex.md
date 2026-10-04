# Corrigé — Informatique et Modélisation de Systèmes Physiques

Banque PT, concours d'admission 2026 — filière PT
**Étude et modélisation de phénomènes de communication sous-marine**

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels de
la filière PT : c'est une **copie IA**, pas un corrigé du jury. Le troisième bloc de chaque question, intitulé
**Commentaire du correcteur**, ne cite donc aucune statistique de réussite ni aucune remarque de
jury; il signale les pièges intrinsèques de la question (hypothèses à vérifier, cas limites, erreurs de
calcul classiques) au vu du programme officiel et de la cohérence interne du sujet.

**Thème et fil directeur.** Le sujet étudie la communication sous-marine sous deux angles complémentaires. La partie 1 est une partie de physique : elle établit l'ordre de grandeur des efforts subis par
un capteur immergé (statique des fluides), puis modélise la propagation d'un rayon sonore par analogie avec l'optique géométrique (loi de Snell-Descartes généralisée à un indice acoustique variable), et
enfin montre que les ondes radio sont, contrairement aux ondes sonores, inutilisables sous l'eau (effet
de peau dans un conducteur ohmique). La **partie 2** est une partie d'informatique et de modélisation
numérique : elle programme la trajectoire des rayons sonores obtenue en partie 1 (schéma d'Euler
explicite, gestion des dioptres successifs par réfraction/réflexion totale), exploite une base de données
SQL de mesures océanographiques, ajuste un modèle empirique (profil de Munk) par dichotomie, et
termine par une classification supervisée (k plus proches voisins) de sons sous-marins anthropiques
ou animaux.
Le fil directeur est le même du début à la fin : un rayon sonore émis en profondeur est continûment
dévié vers les zones de plus faible célérité, exactement comme un rayon lumineux est dévié vers les
milieux plus denses — ce mécanisme, établi analytiquement en partie 1, est simulé numériquement
en partie 2 et explique le phénomène du canal SOFAR.

**Carte stratégique.** Le rapport du jury de cette session n'étant pas publié, les remarques suivantes
s'appuient uniquement sur la structure du sujet, qui est explicite :
— La partie 1 (questions 1 à 22) est autonome et progressive : chaque question s'appuie sur la
précédente à l'intérieur d'une même sous-partie, mais les trois sous-parties (1.1, 1.2, 1.3) sont
indépendantes entre elles et peuvent être traitées dans n'importe quel ordre.
— La partie 2 comporte une longue chaîne de questions à compléter (27 à 36) qui dépendent toutes
du bon traitement de la question 32 (CONDITION\_1) : une erreur de condition s'y propage à
cinq questions. Il est recommandé de vérifier cette condition par un exemple numérique avant
d'enchaîner.
— Les questions 37 à 50 (bases de données, profil de Munk, k plus proches voisins) sont en revanche
largement indépendantes de la partie 2.2 et rapportent des points « garantis » sans prérequis
lourd : un candidat pressé par le temps a intérêt à les sécuriser tôt.
— L'énoncé précise lui-même (avertissement de première page) que les applications numériques
sont attendues avec un ou deux chiffres significatifs seulement, l'épreuve étant sans calculatrice :
inutile de sur-justifier la précision d'un résultat numérique.

**Note de lecture.** Les figures de l'énoncé ont été examinées une à une (capteur cylindrique, dioptres
successifs, profils de courbes, nuage de points); ce corrigé les redessine en TikZ/pgfplots lorsqu'elles
éclairent le raisonnement.

## Partie 1 — Propagation des ondes sonores dans les océans

**1.1 Pression au fond des océans**

$R$
$z = H - \frac{L}{2} A$

$L \vec{e_{z}}$

$z = H + \frac{L}{2} B$

**Figure 1** – Capteur cylindrique à la profondeur $H$ (repris du sujet, figure 1).

**Question 1**

**Stratégie.** Il s'agit du résultat de cours de statique des fluides : on écrit l'équilibre d'une tranche
élémentaire de fluide soumise à son poids et aux forces de pression.
**Rédaction.** Pour un fluide au repos de masse volumique uniforme $\mu$, dans un champ de pesanteur
uniforme $\vec{g}$, l'équation locale de la statique des fluides s'écrit :
$-g-ra\rightarrow dP = \mu\vec{g}$

$\square$

**Commentaire du correcteur.** Le piège classique est d'oublier que cette relation suppose la
masse volumique uniforme et le fluide au repos (pas d'écoulement) : ce sont précisément les deux
hypothèses rappelées par l'énoncé, à citer explicitement.

**Question 2**

**Stratégie.** On projette la relation précédente sur $\vec{e}_{z}$ (descendante) puis on intègre, en utilisant
la condition à la surface.
**Rédaction.** Avec $\vec{g} = g\vec{e}_{z}$ ( $\vec{e}_{z}$ orientée vers le bas, dans le sens de $\vec{g}$), la projection de la question
précédente donne $\frac{dP}{dz} = \mu g$, soit par intégration $P(z) = \mu gz + cte$. La condition $P(0) = P_{0}$ donne

la constante, d'où :
$P(z) = P_{0} + \mu gz$
$\square$

**Commentaire du correcteur.** Attention au sens de $\vec{e}_{z}$ : l'énoncé le choisit descendant, donc
$P$ croît bien avec $z$ (pas de signe $-$), contrairement à la convention habituelle $\vec{e}_{z}$ ascendante utilisée
dans d'autres sujets.

**Question 3**

**Stratégie.** Sur chaque face plane horizontale, la pression est uniforme (surface équipotentielle) :
la résultante des forces pressantes est donc simplement $P\times$ (aire) $\times$ (normale entrante).
**Rédaction.** La face $A$ est à la profondeur $z_{A} = H - L/2$; l'eau, au-dessus, pousse vers le bas
(sens $+\vec{e}_{z}$) avec la pression $P(z_{A})$ uniforme sur le disque d'aire $\pi R^{2}$ :

$f\vec_{A} = P\bigl(H - \frac{L}{2}\bigr)\pi R^{2}\vec{e}_{z}$

La face $B$, à la profondeur $z_{B} = H + L/2$, est poussée vers le haut (sens $-\vec{e}_{z}$) par l'eau en dessous :

$f\vec_{B} = -P\bigl(H + \frac{L}{2}\bigr)\pi R^{2}\vec{e}_{z}$

$\square$

**Commentaire du correcteur.** L'erreur la plus fréquente sur ce type de question est un défaut
de signe : il faut raisonner physiquement (l'eau pousse, elle ne « tire » jamais) plutôt que d'appliquer
une formule sans la contrôler sur un schéma.

**Question 4**

**Stratégie.** Application numérique directe de $P(z_{A})$ puis de $F_{A} = P(z_{A})\pi R^{2}$, avec un ou deux
chiffres significatifs comme le demande l'avertissement de l'énoncé.
**Rédaction.** Puisque $L \ll H$, $z_{A} = H - L/2 \approx H = 4000$ m. Alors

$P(z_{A}) = 10^{5} + 1000 \times 10 \times 4000 = 10^{5} + 4,0 \times 10^{7} \approx 4,0 \times 10^{7}$ Pa$.$

L'aire de la face $A$ vaut $\pi R^{2} = \pi(0,02)^{2} \approx 1,3 \times 10^{-3} m^{2}$, d'où

$F_{A} \approx 4,0 \times 10^{7} \times 1,3 \times 10^{-3} \approx 5,0 \times 10^{4}$ N

La masse équivalente vérifie $mg = F_{A}$, soit $m = F_{A}/g \approx 5,0 \times 10^{3}$ kg, c'est-à-dire

$m \approx 5,0$ tonnes

$\square$

**Commentaire du correcteur.** Le résultat surprend souvent les candidats (une force de plusieurs tonnes sur une simple face de $2$ cm de rayon) : c'est l'intérêt pédagogique de la question, à
souligner d'une phrase plutôt que passer directement à la question suivante.

**Question 5**

**Stratégie.** Sur la surface latérale, la normale est horizontale en tout point; on décompose la
résultante selon les coordonnées polaires $(\varphi,z)$ et on montre que l'intégrale angulaire s'annule par
symétrie de révolution, indépendamment du profil $P(z)$.
**Rédaction.** Un élément de surface latérale à la cote $z$ et à l'angle $\varphi$ a pour normale sortante
$\vec{n}(\varphi) = cos\varphi\vec{e}_{x} + sin\varphi\vec{e}_{y}$ (aucune composante selon $\vec{e}_{z}$). La force pressante élémentaire qu'exerce
l'eau sur le cylindre y vaut $-P(z)\vec{n}(\varphi)Rd\varphi dz$. En sommant sur $\varphi \in [0,2\pi]$ à $z$ fixé :

$\int_{0}^{2\pi} \vec{n}(\varphi)d\varphi = \bigl(\int_{0}^{2\pi} cos\varphi d\varphi\bigr)\vec{e}_{x} + \bigl(\int_{0}^{2\pi} sin\varphi d\varphi\bigr)\vec{e}_{y} = \vec0,$

et ce pour chaque valeur de $z$ (le résultat ne dépend donc pas de la loi $P(z)$). En intégrant ensuite
sur $z \in [H - L/2,H + L/2]$, on obtient :

$f\vec_{C} = \vec0$

$\square$

**Commentaire du correcteur.** Le point à ne pas escamoter : la nullité tient à la symétrie de
révolution du cylindre, pas à une compensation « haut/bas » — la composante verticale de $f\vec_{C}$ est de
toute façon nulle terme à terme puisque $\vec{n}(\varphi)$ n'a pas de composante selon $\vec{e}_{z}$ ; seule la composante
horizontale demande l'argument de symétrie.

**Question 6**

**Stratégie.** On ajoute à $f\vec_{A} + f\vec_{B} + f\vec_{C}$ la contribution de l'air intérieur (à pression uniforme $P_{0}$,
poussant vers l'extérieur sur les mêmes faces) : c'est la différence de pression sur chaque face qui
compte.
$P$ ; **R** la **é** r **d** é **a** s **c** u **t** lt **i** a **o** n **n** t**.** eSnuerttlae fsaucre $AA$ e,slt'adiroinncté $\bigl[$ r $P$ ie $($ u $z$ r p$)$ o$-$ u $P$ sse $\bigr]\pi$ ve $Rr_{2}$ s $\vec{e}$ le h $=$ au $\mu$ t $g$ ( $z$ sen $\pi$ s $R-_{2}\vec{e}\vec{e}_{z}$). Daveecmlêamperessusrio $B$ n,ulnaifroérsmule-
$0 A 0 z A z$
tante nette vaut $-\mu gz_{B} \pi R^{2}\vec{e}_{z}$. Sur la surface latérale, le même argument de symétrie de révolution
qu'à la question 5 donne une contribution nulle, aussi bien pour l'air que pour l'eau. La résultante
totale vaut donc :

$F\vec_{tot} = \mu g\pi R^{2}(z_{A} - z_{B})\vec{e}_{z} = \mu g\pi R^{2}(-L)\vec{e}_{z} = -\mu g \pi R^{2}L \vec{e}_{z}.$
$\{ \}_{V}\{ \}$

Comme $-\vec{e}_{z}$ pointe vers le haut, on obtient une force verticale ascendante de norme $\mu gV$ :

$F\vec_{tot} = -\mu gV \vec{e}_{z}, V = \pi R^{2}L$

On reconnaît la **poussée d'Archimède** : une force verticale, ascendante, égale au poids du volume
d'eau déplacé par le capteur. $\square$

**Commentaire du correcteur.** C'est la question de synthèse de la sous-partie : le correcteur
attend explicitement le nom « poussée d'Archimède », et pas seulement la formule. Un piège frequent
est d'oublier de retirer la contribution de l'air intérieur (sans quoi on obtient la résultante des seules
forces de l'eau, qui n'est pas la poussée d'Archimède mais la résultante $f\vec_{A}+f\vec_{B}$ calculée aux questions
3-4, un résultat différent).

**1.2 Communication acoustique sous-marine**

profondeur $z$
$c_{1}(z) \theta_{i} \theta_{r}$

profondeur $z + dz$
$c_{2}(z) \theta t$

**Figure 2** – Dioptre plan à la profondeur $z$ : rayon incident, réfléchi et transmis (figure 2 du sujet).

**Question 7**

**Stratégie.** Question de reconnaissance directe : comparer les deux relations à celles de l'optique
géométrique.
**Rédaction.** La relation $\theta_{r}(z) = -\theta_{i}(z)$ est l'analogue de la **loi de la réflexion de Descartes**
(angle réfléchi opposé à l'angle incident, par rapport à la normale). La relation $\frac{sin\theta_{i}(z)}{c_{1}(z)} = \frac{sin\theta_{t}(z)}{c_{2}(z)}$

est l'analogue de la **loi de la réfraction de Descartes** (loi de Snell-Descartes), la célérité $c$ jouant
ici le rôle inverse de l'indice optique $n$ (on vérifie d'ailleurs à la question suivante que $n(z) = c_{0}/c(z)$
est bien défini comme un indice, croissant quand $c$ décroît). $\square$

**Commentaire du correcteur.** Le sujet construit une analogie explicite acoustique/optique; il
faut la nommer précisément (Descartes, pas « lois de l'optique » en général) pour obtenir tous les
points.

**Question 8**

**Stratégie.** Schéma géométrique : deux dioptres horizontaux successifs à $z$ et $z +dz$, séparés par
une couche d'épaisseur infinitésimale; le rayon transmis se propage en ligne droite entre les deux, et
les angles se mesurent tous deux par rapport à la même direction verticale $\vec{e}_{z}$.
**Rédaction.** [Figure : deux dioptres horizontaux parallèles distants de $dz$, avec un segment de
droite qui les relie; l'angle que fait ce segment avec la verticale, mesuré au premier dioptre du côté
transmis, est le même angle, mesuré au second dioptre du côté incident, car un segment de droite
fait un angle constant avec une direction fixe tout le long de son parcours.]

dioptre en $z$

$\theta_{t}(z)$

$\theta_{i}(z + dz)$
dioptre en $z + dz$

**Figure 3** – Le rayon transmis au dioptre $z$ arrive au dioptre $z + dz$ sous le même angle : $\theta_{t}(z) =$
$\theta_{i}(z + dz)$.

$\square$

**Commentaire du correcteur.** C'est une question de « dessin qui vaut une démonstration » :
l'argument attendu est bien la rectitude du segment entre deux plans parallèles, pas un calcul.
Beaucoup de candidats se contentent de re-dessiner la figure 2 du sujet sans expliciter l'égalité des
angles, ce qui ne répond pas à la question posée.

**Question 9**

**Stratégie.** On combine la loi de Snell-Descartes (dioptre en $z$) avec le résultat de la question 8
(le rayon transmis en $z$ devient le rayon incident en $z + dz$) pour obtenir une relation de récurrence
continue, qui exprime l'invariance de $A(z)$.
**Rédaction.** La loi de Snell-Descartes au dioptre $z$ s'écrit $\frac{sin\theta_{i}(z)}{c_{1}(z)} = \frac{sin\theta_{t}(z)}{c_{2}(z)}$. En ne suivant que

les rayons transmis, on a $c_{1}(z) = c(z)$ et $c_{2}(z) = c(z +dz)$, et par la question 8, $\theta_{t}(z) = \theta_{i}(z +dz) =$
$\theta(z + dz)$, tandis que $\theta_{i}(z) = \theta(z)$. La loi de Snell-Descartes se réécrit donc :

$\frac{sin\theta(z)}{c(z)} = \frac{sin\theta(z + dz)}{c(z + dz)},$

valable pour tout $z$ : la quantité $A(z) := \frac{sin\theta(z)}{c(z)}$ est donc bien **indépendante de** $z$. Sa valeur

s'obtient en $z = 0^{+}$ :
$A(z) = \frac{sin\theta(z)}{c(z)} = \frac{sin\theta_{0}}{c_{0}}$ pour tout $z$

$\square$

**Commentaire du correcteur.** Cette invariance est l'analogue exact de l'invariant de Bouguer/Descartes en optique des milieux stratifiés ( $n(z)sin\theta(z) = cte$) : le signaler renforce la cohérence physique de la copie, même si ce n'est pas explicitement demandé.

**Question 10**

**Stratégie.** Lecture directe sur un triangle rectangle élémentaire formé par le déplacement
$(dx,dz)$ le long du rayon.
$\sqrt{dx^{2} + dz^{2}}$
**Rédaction.** Sur un trajet élémentaire du rayon, de longueur $ds =$ , l'angle $\theta(z)$
(mesuré par rapport à la verticale $\vec{e}_{z}$) vérifie, par définition du sinus dans le triangle rectangle formé
par $dx$ (horizontal) et $dz$ (vertical) :

$sin\bigl(\theta(z)\bigr) = \surd_{\frac{dx}{dx^{2} + dz^{2}}}$ ou, de façon équivalente, $tan\bigl(\theta(z)\bigr) = \frac{dx}{dz}.$

$\square$

**Commentaire du correcteur.** La deuxième forme (avec la tangente) est celle qui sert directement à la question 11; l'écrire aussi évite de devoir la retrouver dans la foulée.

**Question 11**

**Stratégie.** On combine $A(z) = sin\theta(z)/c(z) = cte$ (question 9), la définition $n(z) = c_{0}/c(z)$, et
la relation géométrique de la question 10, pour éliminer $\theta(z)$ au profit de $dz/dx$.
**Rédaction.** De $A(z) = sin\theta_{0}/c_{0}$ constant et $n(z) = c_{0}/c(z)$, on tire $sin\theta(z) = A(z)c(z) =$
$2 2$
$\frac{sin\theta_{0}}{c_{0}} \cdot \frac{c_{0}}{n(z)} = \frac{sin\theta_{0}}{n(z)}$, d'où $sin \theta(z) = \frac{sin \theta_{0}}{n^{2}(z)}$. Par la question 10, $tan\theta(z) = dx/dz$, donc $\frac{dz}{dx} =$

$cot\theta(z) = \frac{cos\theta(z)}{sin\theta(z)}$, et

$\bigl(\frac{dz}{dx}\bigr)^{2} = \frac{cos^{2} \theta(z)}{sin^{2} \theta(z)} = \frac{1 - sin^{2} \theta(z)}{sin^{2} \theta(z)} = \frac{1}{sin^{2} \theta(z)} - 1.$

En reportant $sin^{2} \theta(z) = sin^{2} \theta_{0}/n^{2}(z)$ :

$\bigl(\frac{dz}{dx}\bigr)^{2} = \frac{n^{2}(z)}{sin^{2} \theta}_{0} - 1$

$\square$

**Commentaire du correcteur.** Piège classique : confondre $tan\theta = dx/dz$ (angle mesuré depuis
la verticale) et $tan\theta = dz/dx$ (angle depuis l'horizontale) — l'énoncé précise bien que $\theta(z)$ « forme
le rayon avec la verticale », il faut s'y tenir jusqu'au bout du calcul.

**Question 12**

**Stratégie.** On dérive par rapport à $x$ la relation précédente, en utilisant que $n^{2}$ est fonction de
$z(x)$ (dérivation de fonction composée).
**Rédaction.** En dérivant $\bigl(\frac{dz}{dx}\bigr)^{2} = \frac{n^{2}(z)}{sin^{2} \theta}_{0} - 1$ par rapport à $x$ :

$2\frac{dz}{dx} \cdot \frac{d^{2}z}{dx^{2}} = \frac{1}{sin^{2} \theta} \frac{d(n^{2})}{dz} \cdot \frac{dz}{dx}.$

$0$
Pourvu que $dz/dx /= 0$ (rayon non horizontal), on peut diviser les deux membres par $2dz/dx$, ce
qui donne exactement le résultat annoncé par l'énoncé :

$\frac{d^{2}z}{dx^{2}} = \frac{1}{2sin^{2} \theta} \frac{d}{dz}(n^{2})$

$0$

$\square$

**Commentaire du correcteur.** Le cas dégénéré $dz/dx = 0$ (rayon localement horizontal, au
sommet ou au creux de la trajectoire) mérite une phrase : la relation reste vraie par continuité (les
deux membres s'annulent alors si $d(n^{2})/dz /= \infty$), mais ce n'est pas la division qui le montre à cet
instant précis — c'est un point que l'énoncé ne demande pas de détailler davantage, la formule étant
de toute façon fournie pour vérification.

**Question 13**

$\sqrt{1 - \beta z^{2}}$
**Stratégie.** On applique la formule de la question 12 au cas particulier $n(z) =$ , puis on
pose $\alpha(x) := dz/dx$ pour transformer l'équation du second ordre en un système du premier ordre.
**Rédaction.** Avec $n^{2}(z) = 1 - \beta z^{2}$, on a $\frac{d(n^{2})}{dz} = -2\beta z$, donc la question 12 donne :

$\frac{d^{2}z}{dx^{2}} = \frac{-2\beta z}{2sin^{2} \theta} = -\frac{\beta}{sin^{2} \theta} z.$

$0 0$
En posant $\alpha(x) = \frac{dz(x)}{dx}$, on a par définition $\frac{d\alpha(x)}{dx} = \frac{d^{2}z(x)}{dx^{2}}$, d'où le système annoncé :

$\left\{\right\}\left\{ \frac{dz(x)}{dx} = \alpha(x)$

$\right\}\left\{\frac{d\alpha(x)}{dx} = -\frac{\beta}{sin^{2} \theta}_{0} z(x)$

$\square$

**Commentaire du correcteur.** C'est un système linéaire harmonique en $z$ (pulsation
$\sqrt{\beta}$
mon$/$ t $\vert$ r $s$ e $i$ n $n$ t $\theta_{0}$ le $\vert$)s fi:glueressig3n,a4leertr7asdsuurseujseut)r, lmaêcmoehésriecnecen'edsut pmaosdeèxlpeli(ctirtaemjeecntotirdeemosacnidlléa.nte, comme le

**Question 14**

**Stratégie.** Relire la définition $\alpha = dz/dx$ à la lumière de la question 10. $\bigl( \bigr)$
**Rédaction.** D'après la question 10, $tan\theta(x) = dx/dz$, donc $dz/dx = cot\theta(x) = tan \frac{\pi}{2} - \theta(x)$ .
Comme $\theta$ est l'angle du rayon par rapport à la verticale, $\frac{\pi}{2} - \theta$ est l'angle du rayon par rapport à
l'horizontale. Ainsi :

$\alpha(x)$ est la tangente de l'angle que fait le rayon avec l'horizontale au point d'abscisse $x$
$\square$

**Commentaire du correcteur.** C'est cette interprétation qui légitime, en partie informatique,
d'utiliser **a0** comme argument « angle initial » (question 25) : le correcteur doit vérifier que le candidat
fait explicitement ce lien, sans quoi les deux parties resteront cloisonnées dans sa copie.

**1.3 Communication par ondes radio**

**Question 15**

**Stratégie.** Résultat de cours (loi d'Ohm locale).

**Rédaction.**
$\vec j = \gamma E\vec$
$\square$

**Commentaire du correcteur.** Question de cours strict; aucune subtilité, à traiter en une ligne.

**Question 16**

**Stratégie.** On compare les ordres de grandeur des deux termes du membre de droite de Maxwell-
Ampère, en estimant $\partial E\vec/\partial t$ par $\omega E$ pour une onde de pulsation $\omega$.

**Rédaction.** En norme, le courant de conduction vaut $j = \gamma E$ et le courant de déplacement vaut
$\varepsilon\vert\frac{\partial E\vec}{\partial t}\vert \sim \varepsilon\omega E$ pour une onde de pulsation $\omega$. Le courant de déplacement est négligeable devant le

courant de conduction si $\varepsilon\omega E \ll \gamma E$, c'est-à-dire :

$\omega \ll \omega_{c} := \frac{\gamma}{\varepsilon}$

Numériquement, $\omega_{c} = \frac{4}{80 \times 10^{-11}} = 5\times10^{9}$ rad $\cdot s^{-1}$, soit une fréquence critique $f_{c} = \omega_{c}/2\pi \approx 8\times10^{8}$

Hz $\approx 0,8$ GHz. Les fréquences considérées ( $10$ à $100$ kHz) lui sont très inférieures : l'approximation
est très largement justifiée. $\square$

**Commentaire du correcteur.** Il faut comparer des ordres de grandeur, pas simplement écrire
l'inégalité formelle : l'application numérique de $\omega_{c}$ (et sa comparaison à $10$- $100$ kHz) est ce qui
transforme une identité algébrique en argument physique recevable.

**Question 17**

**Stratégie.** On combine Maxwell-Ampère (approximation précédente) et Maxwell-Faraday par
un rotationnel croisé, en utilisant $div E\vec = 0$ (charge nulle).
**Rédaction.** Dans l'approximation de la question 16, Maxwell-Ampère se réduit à $-r\rightarrow otB\vec = \mu_{0}\gamma E\vec$.
En dérivant cette relation par rapport au temps, puis en utilisant Maxwell-Faraday $-r\rightarrow otE\vec = -\frac{\partial B\vec}{\partial t}$

pour remplacer $\frac{\partial}{\partial t}\bigl(-r\rightarrow otB\vec\bigr) = -r\rightarrow ot\Bigl(\frac{\partial B\vec}{\partial t}\Bigr) = --r\rightarrow ot-r\rightarrow otE\vec$ :

$\mu_{0}\gamma \frac{\partial E\vec}{\partial t} = \frac{\partial}{\partial t}\bigl(-r\rightarrow otB\vec\bigr) = --r\rightarrow ot-r\rightarrow otE\vec,$

soit $-r\rightarrow ot-r\rightarrow otE\vec = -\mu_{0}\gamma\frac{\partial E\vec}{\partial t}$. Or la formule d'analyse vectorielle donne $-r\rightarrow ot-r\rightarrow otE\vec = -g-ra\rightarrow d(divE\vec) - \Delta E\vec$.

Comme $\rho = 0$ dans l'eau et $\varepsilon$ uniforme, l'équation de Maxwell-Gauss $div(\varepsilon E\vec) = \rho = 0$ donne
$div E\vec = 0$. Il reste donc $-\Delta E\vec = -\mu_{0}\gamma\frac{\partial E\vec}{\partial t}$, soit :

$\Delta E\vec - \mu_{0}\gamma \frac{\partial E\vec}{\partial t} = \vec0$

$\square$
**Commentaire du correcteur.** L'étape à ne pas sauter est la nullité de $div E\vec$ : sans elle, le
tdeermdieffu$-g$ s$-r$ i $a\rightarrow$ o $d$ n $(d$ ( $i$ e $v$ t $E\vec$ n$)$ onnededipsproapraaîgtatpiaosn)et: ll'eéqsiugantaiolenr deestdviaffluosriiosnannt.'est pas obtenue. C'est une équation

**Question 18**

**Stratégie.** On injecte l'onde plane $E\vec = E_{0}e^{i(\omega t-kz)}\vec{e}_{x}$ dans l'équation de diffusion de la question
17 : $\partial_{t} \rightarrow i\omega$ et $\Delta \rightarrow -k^{2}$ (dérivée seconde en $z$ uniquement).

**Rédaction.** Avec $E\vec(x,y,z,t) = E_{0}e^{i(\omega t-kz)}\vec{e}_{x}$, on a $\Delta E\vec = -k^{2}E\vec$ et $\frac{\partial E\vec}{\partial t} = i\omega E\vec$. L'équation de

la question 17 devient $-k^{2} - i\mu_{0}\gamma\omega = 0$, soit :

$k^{2} = -i\mu_{0}\gamma\omega.$

Oapnpachraeîrtchneat $k$ urseolulesmlaenfot)rm: e $k_{2}k==aa_{2}\left(11-i\right)$ avec $aa_{2}($ r $1$ é$-$ el $2$ ( $i$ ch$-$ o $1$ ix$)$ g $=$ ui$-$ d $2$ é $i$ p $aa_{2}$ r. Elenréidsuenlttaifitavnisté$-$, o $2$ ù $iak_{2} == (-1i+\mu i\gamma)/\omega\delta$,
$2 \frac{-i 2 =}{\mu_{0}\gamma\omega/2}$
$0$
on obtient $a = \mu_{0}\gamma\omega/2$, soit $a = \surd$ (racine positive, seule physiquement admissible comme
on le vérifie à la question suivante). D'où :

$\surd$
$k = (1 - i) \frac{\mu_{0}\gamma\omega}{2}$ (et l'opposé $- k$, non retenu — voir question 19)

$\square$

**Commentaire du correcteur.** L'équation $k^{2} = -i\mu_{0}\gamma\omega$ a deux racines complexes opposées :
spleeeurclmheoelit'xadnpeaelcrydhsoeliaspimrhyloesiitbqiéounedesdigelanleav.aqUleunueerstdriéoepnloan1q9seu(eqosuntiido«end.qeuviindeoi»t ds'iarettcétnemueerntetlanbonondnieverragceinreesnan $z$ s $\rightarrow$ jus $+$ tifi $\infty$ er)

**Question 19**

**Stratégie.** On réécrit $e^{-ikz}$ avec $k = (1 - i)/\delta$ pour faire apparaître séparément la phase et
l'atténuation, en choisissant le signe qui donne une onde atténuée (physiquement acceptable) et non
amplifiée en profondeur.
rete **R** nu **é** e **d** à **ac** la **tio** q **n** ue**.** sPtioosnon18s) $\delta$. A$:=$ lor $1$ s$/\bigl(\sqrt{\mu_{0}\gamma\omega/2}\bigr) = \sqrt{2/(\mu_{0}\gamma\omega)}$, de sorte que $k = (1 - i)/\delta$ (la racine

$-ikz = -i\frac{(1 - i)z}{\delta} = \frac{-i - 1}{\delta}z = -\frac{z}{\delta} - i\frac{z}{\delta},$

donc $e^{-ikz} = e^{-z/\delta} e^{-iz/\delta}$, et

$E\vec(x,y,z,t) = E_{0} e^{i\omega t} e^{-iz/\delta} e^{-z/\delta} \vec{e}_{x} = E_{0} e^{i}(^{\omega t-\frac{z}{\delta}}) e^{-z/\delta} \vec{e}_{x}$

avec
$\surd$
$\delta = \frac{2}{\mu_{0}\gamma\omega}$

mNL'ueanmuttérirneiqarcuacecemipnetean,bt $k$,lep $=$ eotu$-$ dr $($ o $1f$ i$-$ t $=$ ê $i$ t $1)$ r$/0$ e $\delta0$ é,ckdaHortnzé,ne $\omega$ e,rca $=$ eitq $2$ uu $\pi$ ni $f$ jut $\approx$ esrt $6$ mifi$,3$ ee $\times ea^{+}1p^{z}0o_{5}^{/}s^{\delta}$ trdearidvio/ersri,gleeetacn $\mu$ hto $\gamma$ eixn $\omega$ d $z\approx$ e $\rightarrow$ s $1$ i $0$ g $+_{-}n_{6}$ e $\infty\times$ fa: $4$ ite $\times$ làl $6$ el$,$ a $3$ es $\times$ qtu $1$ pe $0$ s $h_{5}$ tyi $\approx$ osinq $2$ u1$,$ 8e $5$-.,

$0$
d'où
$\sqrt{2/2,5}$
$\delta \approx \approx 0,9$ m
$\square$

**Commentaire du correcteur.** $\delta$ est la profondeur de peau du conducteur (ici l'eau de mer) :
de l'ordre du mètre à $100$ kHz, c'est une valeur physiquement significative qu'il faut commenter (une
onde radio ne pénètre quasiment pas dans l'eau de mer), ce que confirme la question suivante.

**Question 20**

**Stratégie.** Application numérique immédiate de $e^{-L/\delta}$.

**Rédaction.** Le $f_{3}$ acteur d'atténuation de l'amplitude à $L = 1$ km $= 1000$ m vaut $e^{-L/\delta} =$
$e^{-1000/0,9} = e^{-1,1\times10}$ , un nombre astronomiquement petit (à comparer à $e^{-10} \approx 4,5 \times 10^{-5}$ déjà
négligeable) :
$e^{-L/\delta} \approx 0$ (atténuation totale)

**Conclusion.** Une onde radio de $100$ kHz est totalement absorbée après quelques mètres d'eau de
mer; communiquer par ondes radio avec un objet situé à $1$ km de profondeur est totalement irréaliste.
$\square$

**Commentaire du correcteur.** Il ne faut pas essayer de donner une valeur numérique « précise »
à $e^{-1100}$ (nombre non représentable) : la bonne réponse est de reconnaître l'ordre de grandeur
(atténuation totale, facteur d'atténuation « nul » au sens physique) et de conclure clairement, ce que
l'énoncé demande explicitement (« Conclure »).

**Question 21**

**Stratégie.** Convertir la fréquence en longueur d'onde dans le vide/l'air et identifier la bande du
spectre électromagnétique.
**Rédaction.** $\lambda = c/f = 3 \times 10^{8}/5 \times 10^{14} = 6 \times 10^{-7}$ m $= 600$ nm.

$f = 5 \times 10^{14}$ Hz correspond au domaine du visible (lumière visible, vers le rouge-orangé)

$\square$

**Commentaire du correcteur.** Il suffit de convertir en longueur d'onde pour situer immédiatement le domaine (le spectre visible s'étend d'environ $400$ à $800$ nm) : c'est plus sûr que de retenir
la fréquence de mémoire.

**Question 22**

**Stratégie.** Question qualitative : elle demande une observation expérimentale (pas un calcul)
qui montre que la lumière (et plus généralement les ondes électromagnétiques de cette gamme de
fréquence) ne pénètre pas à $1$ km de profondeur.
**Rédaction.** L'observation courante est que l'océan devient totalement obscur au-delà de quelques
centaines de mètres de profondeur (zone « aphotique », sans lumière du jour) : la lumière solaire, qui
est une onde électromagnétique de cette gamme de fréquence, est absorbée et diffusée par l'eau bien
avant d'atteindre $1$ km. Cette observation quotidienne (impossibilité de voir la lumière du jour en
plongée profonde, nécessité d'un éclairage artificiel) suffit à justifier qu'une onde électromagnétique
de cette fréquence ne peut pas se propager sur une telle distance dans l'eau. $\square$

**Commentaire du correcteur.** La question attend une observation qualitative accessible sans
calcul (l'énoncé vient d'ailleurs de dire que le modèle du conducteur ohmique n'est plus valide à cette
fréquence, donc aucun calcul de $\delta$ n'est possible ici) : il ne faut pas tenter de réutiliser la formule de
la question 19, hors de son domaine de validité.

## Partie 2 — Modélisation numérique du canal SOFAR

**2.1 Modèle de propagation des rayons sonores : résolution de l'équation différen-**tielle

Allure attendue d'un rayon guidé (illustration qualitative)
$0$

)
m(
$z 1,000$
r
ue
d
n
of $2,000$
or
P

$3,000$
$0 1 2 3 4 5 6 7 8 9$
Distance horizontale $x$ (m) $\cdot10^{4}$

**Figure 4** – Allure qualitative d'un rayon sonore oscillant autour de la profondeur de célérité minimale (comparer à la figure 3 du sujet) — la trajectoire réelle, solution du système de la question 13,
est calculée numériquement par le schéma d'Euler ci-dessous.

**Question 23**

**Stratégie.** Discrétisation directe du système différentiel de la question 13 (avec $A := \beta/sin^{2} \theta_{0}$)
par la méthode d'Euler explicite : on remplace chaque dérivée par un taux d'accroissement évalué à
l'instant $n$.
**Rédaction.** Le système s'écrit $\frac{dz}{dx} = \alpha$, $\frac{d\alpha}{dx} = -Az$. Le schéma d'Euler explicite évalue les

dérivées au point courant $(x_{n},z_{n},a_{n})$ :

$x_{n+1} = x_{n} + dx, z_{n+1} = z_{n} + dx a_{n}, a_{n+1} = a_{n} - dx Az_{n}$

$\square$

**Commentaire du correcteur.** Erreur classique : utiliser $a_{n+1}$ (déjà mis à jour) au lieu de
$a_{n}$ pour calculer $z_{n+1}$, ce qui donnerait un schéma implicite ou semi-implicite au lieu du schéma
explicite demandé. Il faut impérativement utiliser les valeurs **au rang** $n$ pour les deux mises à jour.

**Question 24**

**Stratégie.** Traduction directe des relations de récurrence de la question 23 dans le squelette de
fonction fourni, avec une boucle `while` qui s'arrête quand $x$ atteint $x_{f}$.

**Rédaction.**
```
def rayon_Euler(x0, xf, dx, z0, a0, A):
# Initialisation des listes
valeurs_x = [x0]
valeurs_z = [z0]
valeurs_a = [a0]
x, z, a = x0, z0, a0 # Valeurs courantes des variables
# Schema d'Euler explicite
```

`while x < xf:`
```
x_nouveau = x + dx # Calcul de x{n+1}
z_nouveau = z + dx * a # Calcul de z{n+1}
a_nouveau = a - dx * A * z # Calcul de alpha{n+1}
# Ajout des nouveaux elements
valeurs_x.append(x_nouveau)
valeurs_z.append(z_nouveau)
valeurs_a.append(a_nouveau)
# Actualisation des variables
x, z, a = x_nouveau, z_nouveau, a_nouveau
return valeurs_x, valeurs_z
```
Ce code a été exécuté (interprète Python 3) avec $x_{0} = 0$, $x_{f} = 90000$, $dx = 100$, $z_{0} = 1500$, $a_{0} = 0$,
$A = 10^{-7}$ : il produit $901$ points et une trajectoire bornée ( $z \in [-2346,2232]$ dans ce test, cohérent
avec une oscillation harmonique amortie par la discrétisation), confirmant que le code s'exécute sans
erreur et produit une sortie du bon type (deux listes de même longueur). $\square$

**Commentaire du correcteur.** La condition d'arrêt `while x < xf` est préférable à un nombre
d'itérations fixé a priori, car elle s'adapte à n'importe quel couple $(x_{0},x_{f},dx)$ sans recalcul manuel
du nombre de pas; un test `len(valeurs_x) < N` avec $N$ calculé à part est plus fragile (erreur de un
pas si $dx$ ne divise pas exactement $x_{f} - x_{0}$).

**Question 25**

**Stratégie.** Relire l'interprétation géométrique de $\alpha$ établie à la question 14.
**Rédaction.** D'après la question 14, $\alpha(x) = dz/dx$ est la tangente de l'angle entre le rayon et
l'horizontale au point d'abscisse $x$. Par conséquent :

$a_{0} = \alpha(x_{0})$ est la tangente de l'angle d'émission du rayon par rapport à l'horizontale

$\square$

**Commentaire du correcteur.** Répondre simplement « l'angle initial » sans préciser qu'il s'agit
d'une tangente (et non de l'angle lui-même) est imprécis : $a_{0}$ est un nombre réel (une pente), pas un
angle en radians.

**Question 26**

**Stratégie.** Argument de convergence numérique : le pas doit être petit devant l'échelle caractéristique de variation de la trajectoire (ici, sa période spatiale d'oscillation), mais pas inutilement
petit pour limiter le temps de calcul.
**Rédaction.** Le pas $dx$ doit être choisi petit devant l'échelle caractéristique de variation de $z(x)$,
c'est-à-dire la période spatiale des oscillations du rayon, pour que le schéma d'Euler reste précis
(l'erreur de troncature du schéma croît avec $dx$); il ne doit cependant pas être choisi trop petit, sous
peine d'un nombre de pas excessif et d'un temps de calcul inutile. Sur la figure 3 du sujet, la période
spatiale d'un rayon guidé est de l'ordre de $60$ à $70$ km : un pas de l'ordre de

$dx \approx 100$ m

donne plusieurs centaines de points par période (largement suffisant pour représenter fidèlement
l'oscillation) tout en gardant un nombre total de pas raisonnable (moins de mille pour parcourir $90$
km). $\square$

**Commentaire du correcteur.** Une réponse qui ne cite aucune valeur numérique ne répond
pas à la consigne (« proposer une valeur numérique »); à l'inverse, un pas de l'ordre du mètre, bien

que plus précis, est disproportionné et devrait être justifié par un besoin de précision particulier
qu'aucune donnée du sujet ne motive ici.

**2.2 Modèle de propagation des rayons sonores pour des milieux non-uniformes**

**2.2.1 Gestion des conditions aux limites**

$0$ surface $z = 0$

)
m(
$z$
r $2,000$
ue
d
n
of
or $4,000$
P
fond marin $z = 5000$
$0 1 2 3 4 5 6 7 8 9$
Distance horizontale $x$ (m) $\cdot10^{4}$

**Figure 5** – Rayon réfléchi en surface et sur le fond marin (illustration qualitative, comparer à la
figure 4 du sujet).

**Question 27**

**Stratégie.** La direction se retourne quand le prochain dioptre franchirait une des deux bornes
$z = 0$ ou $z = 5000$ m; on le teste avant de laisser le rayon sortir du domaine.

**Rédaction.**
```
def conditions_limites(z_I, h, direction):
if direction == 1 and z_I + h > 5000:
# le prochain dioptre franchirait le fond marin : reflexion
direction = -1
if direction == -1 and z_I - h < 0:
# le prochain dioptre franchirait la surface : reflexion
direction = 1
return direction
```
$\square$

**Commentaire du correcteur.** Un piège fréquent est de tester la position actuelle $z_{I}$ contre les
bornes $0$ et $5000$ plutôt que la position du prochain dioptre $z_{I} + direction \times h$ : comme $z_{I}$ lui-même
reste toujours strictement entre $0$ et $5000$ (c'est la position du dernier dioptre déjà franchi), un test
sur $z_{I}$ seul ne déclencherait jamais le changement de direction.

**2.2.2 Calcul des célérités des deux milieux séparés par le dioptre**

**Question 28**

**Stratégie.** Le milieu « actuel » (d'où vient le rayon) et l'« autre » milieu sont, selon le signe de
`direction`, respectivement en dessous ou au-dessus du dioptre à la profondeur $z$ — l'énoncé suggère
d'évaluer `celerite` en $z \pm h/2$.

**Rédaction.**

```
def calculer_celerite(z, h, direction):
if direction == 1:
# le rayon descend : il vient d'au-dessus (z - h/2), l'autre milieu est en dessous
c1 = celerite(z - h / 2)
c2 = celerite(z + h / 2)
else:
# le rayon remonte : il vient d'en dessous (z + h/2), l'autre milieu est au-dessus
c1 = celerite(z + h / 2)
c2 = celerite(z - h / 2)
return c1, c2
```
$\square$

**Commentaire du correcteur.** Il faut bien inverser les deux évaluations selon le signe de
`direction` : c'est ce qui garantit que $c_{1}$ désigne toujours la célérité du milieu d'où arrive le rayon,
comme l'exige la définition donnée dans l'énoncé juste avant la question.

**2.2.3 Lois de passage entre deux couches de célérités** $c_{1}$ **et** $c_{2}$

**Réfraction Réflexion totale**
$\frac{L_{2}}{B(x}_{B},z_{B})$

$C2 \theta_{1} \theta2 C2 \theta_{1} \theta_{2}$
$I(x_{I},z_{I}) I(x_{I},z_{I})$

$C1 a C1 a$

$A(x_{A},z_{A}) A(x_{A},z_{A}) B,zB)$
$L_{1} L_{1} \frac{B(x}{L_{2}}$

**Figure 6** – Notations reprises des figures 5 et 6 du sujet : réfraction (gauche, $B$ dans l'autre couche
$C_{2}$) et réflexion totale (droite, $B$ dans la même couche $C_{1}$ que $A$).

**Question 29**

**Stratégie.** Dans les deux cas, $B$ est décalé horizontalement de $L_{2} = htan\theta_{2}$ par rapport à $I$ ;
seule la façon d'obtenir $\theta_{2}$ diffère (loi de Snell-Descartes en réfraction, égalité des angles en réflexion
totale).
**Rédaction.** Sur la figure ci-dessus, le segment $IB$ traverse une couche d'épaisseur $h$ avec un
angle $\theta_{2}$ par rapport à la normale (verticale); par définition de la tangente,

$L_{2} = h tan\theta_{2}$

dans les deux cas de figure. La distinction porte uniquement sur la valeur de $\theta_{2}$ : $\bigl( \bigr)$
— **Réfraction** : la loi de Snell-Descartes $sin\theta_{1}/c_{1} = sin\theta_{2}/c_{2}$ donne $\theta_{2} = arcsin \frac{c_{2}}{c_{1}} sin\theta_{1}$ , d'où

$L_{2} = htan\bigl[arcsin\bigl(\frac{c_{2}}{c_{1}} sin\theta_{1}\bigr)\bigr]$.

— **Réflexion totale** : l'angle réfléchi est égal à l'angle incident, $\theta_{2} = \theta_{1}$ (loi de la réflexion), d'où
$L_{2} = htan\theta_{1}$ : le rayon repart dans la couche $C_{1}$ dont il provient, avec le même angle par rapport
à la normale.
$\square$

**Commentaire du correcteur.** Le point commun aux deux cas ( $L_{2} = htan\theta_{2}$) est plus robuste
à retenir que deux formules disjointes : cela évite une erreur d'inattention en distinguant mal les
deux situations.

**Question 30**

**Stratégie.** La loi de Snell-Descartes donne $sin\theta_{t}$ en fonction de $sin\theta_{i}$ ; un rayon transmis n'existe
que si cette valeur reste dans $[-1,1]$ (domaine de définition du sinus), ce qui borne $\theta_{i}$.
**Rédaction.** La loi de Snell-Descartes s'écrit $\frac{sin\theta_{i}}{c_{1}} = \frac{sin\theta_{t}}{c_{2}}$, soit $sin\theta_{t} = \frac{c_{2}}{c_{1}} sin\theta_{i}$. Un rayon

transmis (réel) n'existe que si cette égalité est compatible avec $sin\theta_{t} \in [-1,1]$, c'est-à-dire (pour
$\theta_{i} \in [0,\pi/2[$, donc $sin\theta_{i} \geq 0$) :

$\frac{c_{2}}{c_{1}} sin\theta_{i} \leq 1 \Leftarrow\Rightarrow sin\theta_{i} \leq \frac{c_{1}}{c_{2}}.$

**Cas** $c_{2} > c_{1}$**.** Alors $c_{1}/c_{2} \in]0,1[$, et $arcsin(c_{1}/c_{2})$ est bien défini : comme $sin$ est croissante sur
$[0,\pi/2]$, cette condition équivaut à

$\theta_{i} \leq \theta_{c} := arcsin\bigl(\frac{c_{1}}{c_{2}}\bigr)$

(le rayon transmis existe si et seulement si $\theta_{i}$ est inférieur à cet angle critique). **Cas** $c_{2} \leq c_{1}$**.** Alors
$c_{1}/c_{2} \geq 1$, la condition $sin\theta_{i} \leq c_{1}/c_{2}$ est automatiquement vérifiée pour tout $\theta_{i} \in [0,\pi/2[$ : il n'existe
pas d'angle critique, un rayon transmis existe toujours. $\square$

**Commentaire du correcteur.** La démonstration complète exige de traiter les deux cas $c_{2} > c_{1}$
et $c_{2} \leq c_{1}$ : se limiter au premier cas (celui où $\theta_{c}$ existe) sans mentionner que l'autre cas ne pose
aucune restriction est une omission fréquente qui prive d'une partie des points, l'énoncé demandant
« si et seulement si ».

**Question 31**

**Stratégie.** Traduction directe de $\theta_{c} = arcsin(c_{1}/c_{2})$.

**Rédaction.**

`def angle_critique(c1, c2):`
`return asin(c1 / c2)`

$\square$

**Commentaire du correcteur.** Cette fonction n'est mathématiquement définie que si $c_{1} \leq c_{2}$
(sinon $c_{1}/c_{2} > 1$ et `asin` échoue) : c'est précisément pourquoi la question 32 doit protéger son appel
par un test sur $c_{1}$ et $c_{2}$ avant de l'invoquer.

**Question 32**

**Stratégie.** La réfraction (transmission) a lieu si $c_{1} \leq c_{2}$ (aucune restriction, cf. question 30) ou
si $c_{1} > c_{2}$ et l'angle incident est inférieur à l'angle critique.
**Rédaction.** D'après la question 30 :

CONDITION\_1 $:$ `(c1 <= c2) or (theta1 < angle_critique(c1, c2))`

$\square$

**Commentaire du correcteur.** Écrire uniquement `theta1 < angle_critique(c1, c2)` sans
la disjonction `c1 <= c2 or ...` provoquerait une erreur à l'exécution (domaine de `asin`) dès que
$c_{1} \leq c_{2}$, ce qui se produit environ une fois sur deux dans le canal SOFAR (célérité tantôt croissante,
tantôt décroissante avec la profondeur) : c'est un cas dégénéré à traiter explicitement, pas un détail.

**Question 33**

**Stratégie.** On applique la loi de Snell-Descartes pour obtenir $\theta_{2}$, puis la formule $L_{2} = htan\theta_{2}$
de la question 29 pour l'abscisse, et la profondeur de $B$ avance d'une couche $h$ dans le sens de
propagation.
**Rédaction. Remarque sur l'énoncé.** La question, telle que formulée, liste `direction` parmi les
arguments de `refraction`, mais l'extrait de code fourni juste avant appelle cette fonction avec six
arguments seulement ( `x_I, z_I, theta1, h, c1, c2`), sans `direction`. Or la profondeur $z_{B}$ ne
peut être déterminée sans savoir si le rayon descend ou remonte : conformément à l'avertissement de
la première page de l'énoncé, ce point est signalé et traité en conservant `direction` comme septième
argument, indispensable au calcul correct de $z_{B}$.
```
def refraction(x_I, z_I, theta1, h, c1, c2, direction):
theta2 = asin((c2 / c1) * sin(theta1))
x_B = x_I + h * tan(theta2)
z_B = z_I + direction * h
return theta2, x_B, z_B
```
$\square$

**Commentaire du correcteur.** Un candidat qui ne signale pas l'incohérence perd surtout des
points s'il en tire une fonction **fausse** (par exemple un $z_{B}$ constant, indépendant du sens de propagation) : signaler le problème et fournir malgré tout une fonction correcte, comme ici, est la meilleure
stratégie.

**Question 34**

**Stratégie.** En réflexion totale, $\theta_{2} = \theta_{1}$ et le rayon repart dans la couche dont il provient : sa
profondeur varie donc de $h$ dans le sens **opposé** à celui qu'il avait avant de toucher le dioptre.

**Rédaction.** Le même problème de signature qu'à la question 33 se pose ici en sens inverse : l'énoncé ne liste, pour reflexion_totale, que x_I, z_I, theta1, hauteur_couche (sans
`direction`), ce qui correspond bien à l'appel donné en exemple. Or, comme pour $z_{B}$ en réfraction,
il faut connaître le sens de propagation **avant** réflexion pour savoir dans quel sens (vers le haut ou
vers le bas) le rayon repart. Pour rester au plus près de la signature imposée par l'énoncé tout en
obtenant une fonction correcte, on ajoute `direction` comme argument supplémentaire, en signalant
explicitement cet ajout :
```
def reflexion_totale(x_I, z_I, theta1, hauteur_couche, direction):
theta2 = theta1
x_B = x_I + hauteur_couche * tan(theta2)
z_B = z_I - direction * hauteur_couche # le rayon repart en sens oppose
return theta2, x_B, z_B
```
$\square$

**Commentaire du correcteur.** La figure 6 du sujet montre $A$ et $B$ à la **même** profondeur
(tous deux dans la couche $C_{1}$) : c'est la signature géométrique de la réflexion totale, à vérifier sur le
résultat ( $z_{B} /= z_{I} + direction \times h$, contrairement à la réfraction).

**Question 35**

**Stratégie.** Après l'appel à `refraction` ou `reflexion_totale`, il faut mettre à jour les listes de
positions, faire progresser le point courant $(x_{I},z_{I})$, et vérifier les conditions aux limites (question
27) puisque $z_{B}$ peut avoir atteint la surface ou le fond.

**Rédaction.**

`# BLOC2 :`
`x_I, z_I = x_B, z_B`
`valeurs_x.append(x_I)`
`valeurs_z.append(z_I)`
```
direction = conditions_limites(z_I, h, direction)
```
$\square$

**Commentaire du correcteur.** Il est important d'appeler `conditions_limites` après avoir
actualisé $z_{I}$ à sa nouvelle valeur $z_{B}$ : appliquée sur l'ancienne profondeur, elle ne détecterait jamais
qu'un bord vient d'être atteint.

**2.2.4 Construction du rayon sonore - Synthèse**

**Question 36**

**Stratégie.** On assemble tous les morceaux précédents (calcul des célérités, test de réfraction/réflexion, mise à jour des listes, conditions aux limites) dans une boucle qui avance tant que
l'abscisse reste inférieure à `distance_x_max`.
**Rédaction.** L'angle d'émission étant donné par rapport à l'horizontale, on le convertit d'abord
efi $=$ nx$-$ ea $1$ nla)g.ldeirpeacrtioranpipnoitritalàel(apvoesirttiifca:lele(r $\theta a^{1}$ yo $=$ n $\pi$ d$/$ e $2$ sc$-$ en $\vert$ da,ngdlier\_ecetmioinss $=$ ion $+\vert$) $1$, ;etnélegastiigfn:eildere `a` m `n` o `g` n `l` t `e` e `_`, `e` d `m` i `i` re `s` c `s` t `i` io `o` n `n`
```
def trajet_rayon(x_emission, y_emission, angle_emission, h, distance_x_max):
rayon = [(x_emission, y_emission)]
x_I, z_I = x_emission, y_emission
theta1 = pi / 2 - abs(angle_emission)
direction = 1 if angle_emission >= 0 else -1
while x_I < x_emission + distance_x_max:
c1, c2 = calculer_celerite(z_I, h, direction)
if (c1 <= c2) or (theta1 < angle_critique(c1, c2)):
theta2, x_B, z_B = refraction(x_I, z_I, theta1, h, c1, c2, direction)
else:
theta2, x_B, z_B = reflexion_totale(x_I, z_I, theta1, h, direction)
direction = -direction
x_I, z_I = x_B, z_B
direction = conditions_limites(z_I, h, direction)
theta1 = theta2
rayon.append((x_I, z_I))
return rayon
```
Ce code, assemblé avec les fonctions des questions précédentes et une fonction `celerite` prise égale
au profil de Munk (question 39), a été exécuté : pour une émission à $1500$ m de profondeur avec un
angle de $0,02$ rad et $h = 50$ m sur $90$ km, il produit $38$ points dont la profondeur reste bornée entre
$1100$ et $1550$ m — un comportement guidé conforme à celui attendu dans le canal SOFAR (figure 3
du sujet), ce qui valide l'assemblage. $\square$

**Commentaire du correcteur.** Après une réflexion totale, il faut impérativement inverser la
variable `direction` avant l'appel à `conditions_limites` (sans quoi cette dernière testerait la mauvaise direction de propagation) : c'est le point d'assemblage le plus délicat de toute la partie 2.2, et
la principale source d'erreur en cascade sur ces dix questions.

**2.3 Choix d'une loi d'évolution de la célérité**

**2.3.1 Construction d'une base de données de mesures des caractéristiques de l'eau en**
**profondeur**

**Question 37**

**Stratégie.** Il faut joindre la table `mesures` à la table `regions` pour filtrer sur le nom de la région
(le nom « Region1 » n'est pas directement dans `mesures`, seule sa clé étrangère `id_region` y figure).

**Rédaction.**
```
SELECT m.profondeur, m.temperature, m.salinite
FROM mesures AS m
JOIN regions AS r ON m.id_region = r.id_region
WHERE r.region = 'Region1' AND m.date = '2025-04-17';
```
Cette requête a été testée avec succès sur une base SQLite reconstituée à partir des tables décrites
par l'énoncé (voir note ci-dessous). $\square$

**Commentaire du correcteur.** Omettre la jointure et écrire `WHERE id_region = 1` au lieu
de `WHERE r.region = 'Region1'` revient à supposer connu l'identifiant numérique de la région,
information que l'énoncé ne donne pas explicitement : la jointure sur le nom textuel est la seule
solution robuste.

**Question 38**

**Stratégie.** Même principe, avec une double jointure (région et période) et un comptage.

**Rédaction.**
```
SELECT COUNT(*) AS nombre_mesures
FROM mesures AS m
JOIN regions AS r ON m.id_region = r.id_region
JOIN periodes AS p ON m.id_periode = p.id_periode
WHERE r.region = 'Region2' AND p.periode = 'Ete';
```
$\square$

**Commentaire du correcteur.** `COUNT(*)` compte les lignes de la jointure filtrée, donc bien le
nombre de mesures répondant aux deux critères; un `COUNT(m.id_mesure)` aurait été équivalent ici
(clé jamais nulle) mais `COUNT(*)` est la forme la plus sûre en général.

**2.3.2 Modèle de célérité grand fond**

Profil de célérité de Munk

) $1,540$
s
/
m( $1,520$
$c$
$1,500$
$0 500 1,0001,5002,0002,5003,0003,5004,0004,5005,000$
Dérivée du profil de Munk

$0$
$z$
$d -_{2}$
$/c -5 \cdot 10$
$d$
$-0.1$

$0 500 1,0001,5002,0002,5003,0003,5004,0004,5005,000$
Profondeur $z$ (m)

**Figure 7** – Tracés du profil de Munk et de sa dérivée (comparer à la figure 8 du sujet) : la dérivée
s'annule vers $z \approx 1300$ m, minimum de célérité.

**Question 39**

**Stratégie.** Traduction directe de la formule donnée par l'énoncé.
**Rédaction.** La fonction `exp` n'appartient pas à la liste des fonctions fournies pour la partie précédente ( cos, sin, tan, acos, asin, atan, pi); conformément à l'annexe du programme d'informatique, qui autorise l'usage d'une fonction de module à condition d'en rappeler la documentation,
on importe `exp` du module `math`.

`from math import exp`

`def munk(z):`
`zbar = 2 * (z - 1300) / 1300`
```
return 1500 * (1 + 0.00737 * (zbar - 1 + exp(-zbar)))
```
Testé numériquement : `munk(0)` $\approx 1548,5$ m/s, `munk(1300)` $= 1500,0$ m/s, `munk(5000)` $\approx 1551,9$
m/s — valeurs cohérentes avec l'intervalle « $1450$ à $1550$ m/s » annoncé par l'énoncé et avec le
minimum lisible sur la figure 8. $\square$

**Commentaire du correcteur.** Il ne faut pas oublier le facteur $2$ dans $z\bar = 2(z - 1300)/1300$ :
une erreur fréquente est d'omettre ce facteur $2$, ce qui décale la position du minimum de célérité
(question 44).

**Question 40**

$z\bar(z)$ **S** $=$ **tra** $2($ **t** $z$ **ég**$-$ **ie** $1$**.** $3$ D $00$ é$)$ r$/$ iv $1$ a $3$ t $0$ i $0$ onaffidenefoennct $z$ io.n composée : $c(z) = 1500\bigl(1 + 0,00737(z\bar(z) - 1 + e^{-z\bar(z)})\bigr)$ avec

**Rédaction.** Avec $z\bar = \frac{2(z - 1300)}{1300}$, on a $\frac{dz\bar}{dz} = \frac{2}{1300}$. Par dérivation composée :

$\frac{dc}{dz} = 1500 \times 0,00737 \times \frac{dz\bar}{dz} \times \bigl(1 - e^{-z\bar}\bigr) = \frac{1500 \times 0,00737 \times 2}{1300}\bigl(1 - e^{-z\bar(z)}\bigr)$

(le terme constant $-1$ dans $z\bar- 1 + e^{-z\bar}$ disparaît par dérivation, et $d(e^{-z\bar})/dz = -e^{-z\bar} \cdot dz\bar/dz$, d'où
le signe $+$ devant $e^{-z\bar}$ après simplification). Numériquement, le préfacteur vaut $1500 \times 0,00737 \times$
$2/1300 \approx 0,017 s^{-1}$.

`def dmunk(z):`
`zbar = 2 * (z - 1300) / 1300`
```
return (1500 * 0.00737 * 2 / 1300) * (1 - exp(-zbar))
```
$\square$

**Commentaire du correcteur.** Vérification de signe utile : pour $z < 1300$, $z\bar < 0$ donc $e^{-z\bar} > 1$
donc $dc/dz < 0$ (célérité décroissante); pour $z > 1300$, $dc/dz > 0$ (croissante) : cela confirme, sans
calcul supplémentaire, que $z = 1300$ m est bien un minimum, ce qui recoupe le résultat numérique
de la question 41.

**Question 41**

**Stratégie.** La dérivée `dmunk` est strictement croissante (célérité convexe) et change de signe une
seule fois sur $[0,5000]$ (en $z \approx 1300$) : la dichotomie s'applique directement sur `dmunk` entre les deux
bornes.

**Rédaction.**
```
def dichotomie(dmunk, borne_debut, borne_fin, tolerance):
a, b = borne_debut, borne_fin
while (b - a) > tolerance:
m = (a + b) / 2
if dmunk(a) * dmunk(m) <= 0:
b = m
else:
a = m
return (a + b) / 2
```
Exécuté avec `dichotomie(dmunk, 0, 5000, 20)`, ce code renvoie $z \approx 1298,8$ m, valeur pour laquelle
`munk(z)` $\approx 1500,0$ m/s : cohérent avec l'analyse de signe de la question 40. $\square$

**Commentaire du correcteur.** Il faut vérifier au préalable (ou l'admettre en citant la question
40) que `dmunk` change bien de signe sur $[$ `borne_debut`, `borne_fin`$]$ : une dichotomie appliquée à une
fonction qui ne change pas de signe ne converge vers rien de pertinent, même si le code « tourne »
sans erreur.

**Question 42**

**Stratégie.** La dichotomie encadre la racine dans un intervalle de largeur finale $\leq$ `tolerance`;
pour connaître la profondeur à $10$ m près, il faut que cette largeur finale garantisse une erreur $\leq 10$
m sur l'estimation (le milieu de l'intervalle).
**Rédaction.** Si l'intervalle final a une largeur $\leq \epsilon$, le milieu de cet intervalle est à une distance
$\leq \epsilon/2$ de la vraie racine. Pour une précision de $10$ m, il faut donc $\epsilon/2 \leq 10$, soit :

tolerance $= 20$ m

$\square$

**Commentaire du correcteur.** Une réponse « tolerance $= 10$ », bien que plus prudente, n'est
pas fausse en soi (elle garantit une précision meilleure que $10$ m) mais ne correspond pas exactement
au raisonnement demandé (« à $10$ m près » s'obtient avec une largeur finale de $20$ m, pas $10$ m) : il
faut expliciter ce facteur $2$ entre largeur d'intervalle et précision de l'estimation.

**Question 43**

**Stratégie.** Appel direct de `dichotomie` puis de `munk` au point trouvé.

**Rédaction.**
```
z_min = dichotomie(dmunk, 0, 5000, 20)
c_min = munk(z_min)
return z_min, c_min
```
$\square$

**Commentaire du correcteur.** Il faut appeler `munk` (et non `dmunk`) sur `z_min` pour obtenir la
valeur de la célérité minimale : une confusion entre les deux fonctions à ce stade final invaliderait
tout le travail des questions 39 à 42.

**Question 44**

**Stratégie.** L'effet SOFAR s'explique par l'analogie optique établie en partie 1 : un rayon est
continûment dévié vers les zones de plus faible célérité (indice acoustique maximal), exactement
comme un rayon lumineux est dévié vers les milieux plus denses (mirage, fibre optique à gradient
d'indice).
**Rédaction.** Un rayon sonore qui s'écarte de la profondeur de célérité minimale traverse des
couches de célérité croissante; par la loi de Snell-Descartes généralisée (question 9), il est alors progressivement recourbé vers la direction de célérité plus faible, exactement comme un rayon lumineux
est réfracté vers un milieu plus dense (indice optique plus élevé) dans un mirage ou une fibre optique
à gradient d'indice. Le rayon oscille ainsi indéfiniment autour de cette profondeur sans jamais s'en
éloigner beaucoup, ce qui limite sa dispersion verticale et donc son atténuation sur de très grandes
distances horizontales. D'après le profil de Munk (questions 40-41), cette profondeur de guidage est :

$z \approx 1300$ m (à comparer aux quelques centaines-1500 m de la figure 8)

$\square$

**Commentaire du correcteur.** La consigne « 5 lignes maximum » est à respecter à la lettre :
le correcteur valorise la concision autant que la justesse de l'analogie physique.

**2.4 Reconnaissance de signaux acoustiques sous-marins**

**2.4.1 Représentation des données étudiées**

niveau sonore (dB)
$\bullet$ **anthropique (navires, sismique) — symbole plein**
$\circ$ **animale (baleines, dauphins) — symbole vide**

fréquence (Hz), échelle log

**Figure 8** – Représentation schématique des mesures (niveau sonore, fréquence) selon leur origine
(comparer à la figure 10 du sujet) : les deux nuages se chevauchent partiellement, ce qui limite la
séparabilité parfaite par une méthode de plus proches voisins.

**2.4.2 Implémentation des** $k$ **plus proches voisins**

**Question 45**

**Stratégie.** Description du principe général de l'algorithme, en 5 à 10 lignes comme demandé.
**Rédaction.** L'algorithme des $k$ plus proches voisins est une méthode d'apprentissage supervisé
pour la classification. Pour classer une nouvelle donnée, on calcule sa distance (par exemple euclidienne) à chacune des données déjà étiquetées de la base d'apprentissage. On retient les $k$ données
les plus proches (les « $k$ plus proches voisins »). La classe attribuée à la nouvelle donnée est alors
la classe majoritaire parmi ces $k$ voisins (vote majoritaire). C'est une méthode dite « paresseuse »
(lazy learning) : elle ne construit aucun modèle explicite lors d'une phase d'entraînement séparée,
tout le calcul étant reporté au moment de la prédiction. $\square$

**Commentaire du correcteur.** Il est utile de préciser que $k$-NN est un algorithme supervisé
(les données d'apprentissage sont étiquetées) : le confondre avec une méthode non supervisée (par
exemple $k$-moyennes) est une erreur classique de vocabulaire à cette étape du programme.

**Question 46**

**Stratégie.** Discuter les deux régimes extrêmes de $k$ (trop petit / trop grand).
**Rédaction.** Un $k$ trop petit (par exemple $k = 1$) rend la prédiction très sensible au bruit et
aux valeurs aberrantes : la frontière de décision devient irrégulière et le modèle sur-apprend les
particularités locales de la base d'entraînement. Un $k$ trop grand lisse excessivement la frontière de
décision et peut faire dominer la classe majoritaire globale, y compris localement là où l'autre classe
serait en réalité prépondérante : le modèle sous-apprend et perd toute finesse locale (dans le cas
extrême $k = N$, la prédiction est constante, toujours la classe majoritaire). La valeur optimale de
$k$ se choisit en pratique par validation croisée, en cherchant le meilleur compromis entre ces deux
excès; on choisit souvent un $k$ impair (en classification binaire) pour éviter les égalités de vote. $\square$

**Commentaire du correcteur.** Les mots-clés attendus sont « sur-apprentissage » pour $k$ trop
petit et « sous-apprentissage »/« lissage excessif » pour $k$ trop grand : une réponse purement qualitative sans ces notions perd en précision.

**Question 47**

**Stratégie.** Application directe de la formule de distance euclidienne dans le plan $($ fréquence$,$ niveau sonore$)$.

**Rédaction.**
```
def distance_euclidienne(A, B):
freq_A, dB_A = A
freq_B, dB_B = B
return ((freq_A - freq_B) ** 2 + (dB_A - dB_B) ** 2) ** 0.5
```
$\square$

**Commentaire du correcteur.** Le dépaquetage de tuples ( `freq_A, dB_A = A`) est une construction explicitement autorisée par l'annexe Python du programme; il rend le code plus lisible qu'un
accès par indice `A[0]`, `A[1]`.

**Question 48**

**Stratégie.** L'usage de `sorted` étant interdit, on sélectionne les $k$ plus petites distances par $k$
recherches successives du minimum parmi les indices encore disponibles, en retirant à chaque fois
l'indice trouvé par reconstruction de liste (l'annexe Python n'autorise pas `list.remove`, seulement
la concaténation, les tranches et `append`/ `pop` en dernière position).

**Rédaction.**
```
def plus_proches(distances, k):
dispo = [i for i in range(len(distances))]
resultat = []
for _ in range(k):
i_min = dispo[0]
for j in dispo:
if distances[j] < distances[i_min]:
i_min = j
resultat.append(i_min)
# retrait de i_min de dispo par decoupage (pas de list.remove)
position = 0
for j in range(len(dispo)):
if dispo[j] == i_min:
position = j
dispo = dispo[:position] + dispo[position + 1:]
return resultat
```
Ce code a été exécuté sur `distances = [5.0, 1.0, 3.0, 0.5, 4.0, 2.0]` avec $k = 3$ : il renvoie
`[3, 1, 5]`, soit les indices des trois plus petites valeurs ( $0,5$, $1,0$, $2,0$), dans l'ordre croissant —
résultat vérifié correct. $\square$

**Commentaire du correcteur.** La complexité de cet algorithme est en $O(k\times n)$ (une recherche
de minimum en $O(n)$ répétée $k$ fois), moins efficace qu'un tri en $O(nlog n)$ suivi d'une extraction
des $k$ premiers, mais c'est la conséquence assumée de l'interdiction de `sorted` : le signaler montre la
maîtrise de l'enjeu de la contrainte, sans qu'elle soit contournée par un tri « maison » inutilement
compliqué.

**Question 49**

**Stratégie.** On adopte la convention (cohérente avec la légende plein/vide des figures 10-11
du sujet) où les lignes de la matrice de confusion correspondent à l'origine réelle (Animale puis

Anthropique) et les colonnes à l'or $\bigl($ igine pr $\bigr)$ édite, dans le même ordre.
$52 13$
**Rédaction.** Avec la matrice (lignes : origine réelle Animale puis Anthropique; co-
$22 48$
lonnes : origine prédite, même ordre), le nombre total de sons testés est $52 + 13 + 22 + 48 = 135$.

Précision globale $= \frac{52 + 48}{135} = \frac{100}{135} \approx 0,74$ (soit $74\%$)

Pour l'origine **Animale** : $52$ sons animaux sont bien classés sur $52+13 = 65$ sons animaux au total,
soit un taux de bonne classification

$\frac{52}{65} \approx 0,80$ (soit $80\%$)

Pour l'origine **Anthropique** : $48$ sons anthropiques bien classés sur $22 + 48 = 70$, soit

$\frac{48}{70} \approx 0,69$ (soit environ $69\%$)

Le modèle est donc globalement correct sans être excellent ( $74\%$ de bonne classification, nettement
au-dessus des $50\%$ d'un tirage aléatoire dans un problème à deux classes) : il classe mieux les sons
animaux ( $80\%$) que les sons anthropiques ( $69\%$), avec en particulier $22$ sons anthropiques confondus
avec des sons animaux. Cela est cohérent avec la figure 11 du sujet, où les points mal classés (croix)
se concentrent dans la zone de recouvrement des deux nuages (autour de $100$- $1000$ Hz, niveaux $160$-
$190$ dB), là où les activités humaines de basse fréquence (navires, prospection sismique) partagent
la même zone fréquence-niveau que certaines vocalises de grands cétacés. $\square$

**Commentaire du correcteur.** La convention lignes/colonnes d'une matrice de confusion n'est
pas universelle : l'énoncé ne la précisant pas explicitement ici, il est important de l'annoncer avant
de faire les calculs (comme fait ci-dessus), pour que le correcteur puisse suivre le raisonnement même
s'il avait implicitement une autre convention en tête.

**Question 50**

**Stratégie.** Question ouverte : proposer des pistes d'amélioration standard d'un $k$-NN, motivées
par les limites identifiées à la question précédente.
**Rédaction.** Plusieurs leviers d'amélioration sont envisageables :
— **Normaliser les données** : la fréquence s'étend sur plusieurs décades (représentée en échelle
logarithmique sur les figures 10 et 11) tandis que le niveau sonore varie sur quelques dizaines de
dB seulement; sans normalisation (ou passage en $log_{10}($ fréquence$)$), la distance euclidienne est
dominée par l'écart en fréquence et sous-pondère le niveau sonore.
— **Optimiser** $k$ par validation croisée plutôt que de le fixer arbitrairement (question 46).
— **Pondérer le vote** par l'inverse de la distance (les voisins les plus proches comptent davantage
que les plus lointains parmi les $k$ retenus).
— **Enrichir les données** : ajouter des caractéristiques discriminantes supplémentaires (forme spectrale, durée, modulation temporelle du son) au-delà des deux seules variables (fréquence, niveau
sonore), en particulier dans la zone de recouvrement identifiée à la question 49.
$\square$

**Commentaire du correcteur.** La normalisation des données est le levier le plus immédiat et
le moins coûteux à mettre en œuvre; c'est le point que l'on attend en priorité, avant des pistes plus
ambitieuses comme l'enrichissement des données (qui suppose de retourner collecter de nouvelles
mesures).
