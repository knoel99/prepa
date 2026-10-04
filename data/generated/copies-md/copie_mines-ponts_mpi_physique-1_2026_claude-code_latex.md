# Mines-Ponts 2026 — Physique 1 — filière MPI

Du spectre à la structure de l'hydrogène

Copie rédigée d'après le programme officiel de la filière (millésime 2021)
## En-tête

**Épreuve.** Concours Commun Mines-Ponts, session 2026, filière MPI, épreuve de Physique 1,
intitulée « Du spectre à la structure de l'hydrogène ». Trois parties, 25 questions, 7 pages d'énoncé.
**Avertissement sur les sources.** Le rapport du jury de cette épreuve n'est pas paru (les rapports
de la session sont publiés à l'automne). Aucune statistique de réussite, aucun barème, aucune citation
de jury ne figure donc dans cette copie : les blocs « Commentaire du correcteur » n'engagent que ma
propre relecture du sujet et signalent les pièges, les erreurs probables et les points de vigilance que
j'identifie. Toute affirmation du type « le jury attend » serait ici une invention : il n'y en a aucune.
**Thème et fil directeur.** Le sujet reconstruit, en trois étapes historiques, le passage de la
spectroscopie à la mécanique quantique. La partie I part des seules données expérimentales — cinq
longueurs d'onde visibles — et en extrait, par une lecture graphique, la quantification de l'énergie
de l'atome d'hydrogène ( $E_{n} = -E_{0}/n^{2}$) puis la relation de Rydberg; c'est de la physique expérimentale déguisée en calcul. La partie II reprend le problème en mécanique classique : force centrale
newtonienne, moment cinétique conservé, énergie potentielle effective, orbites circulaires — puis y
greffe la règle de quantification semi-classique de Bohr, qui n'est rien d'autre que la condition d'onde
stationnaire sur le périmètre de l'orbite; on retrouve $E_{0}$ à partir des constantes fondamentales. La
partie III abandonne la trajectoire au profit de l'équation de Schrödinger : états stationnaires, puits
infini, confinement du neutron dans un noyau, diffraction d'électrons par un cristal (Davisson et
Germer), et enfin résolution exacte de l'état fondamental de l'hydrogène en symétrie sphérique. Le
fil rouge est l'impulsion $p$ : c'est elle qui relie $\lambda = h/p$ à toutes les quantifications rencontrées.
## Carte stratégique

**Structure et indépendance des parties.** L'énoncé le dit lui-même : les trois parties sont «
presque totalement indépendantes » sous réserve d'admettre les résultats affirmés. Concrètement :
— la partie I ne demande que la relation $\varepsilon = hc/\lambda_{0}$ et une lecture de graphique; elle est accessible
intégralement dès la première heure;

— la partie II est un exercice classique de mécanique du point à force centrale (programme de
MPII/MP2I, § 2.5 et 2.6); les questions 6 à 9 sont du cours;

— la partie III relève du programme de physique quantique de MPI (§ 6) pour III.A et III.B,
d'optique ondulatoire (interférences, différence de marche) pour III.C, et d'un calcul guidé pour
III.D.
àteQm **O** 1p2s **r**) **d** p $\rightarrow$ **r** a **e** ssIé **d** II; **e**.DI **t** I **r** I(. **a** QA **it**–2 **e** I3 **m** IIà. **e** BQ **nt** 2so5 **c** n) **o** t $\rightarrow$ **n** d **s** u **e** II **i** c **l** I **l**.o **é** Cu**.** r(IsQ(qQ1u81aàsàiQQim252m)) $\rightarrow$.édJiuIasItIt.ipAfiocuaettriIoqInuI.i:Bmla(aQpît1ar3ritsàieeQlIe1ep7s)uti $\rightarrow$ ltas pIinIlu.fiAsnriee;tnIItIIaI.bB.Cle(Qeasu6t

la seule partie qui mêle électrostatique, optique et lecture d'un document historique, donc la plus
coûteuse en temps et la plus risquée; III.D est un calcul long mais entièrement balisé (toutes les

intégrales et le laplacien sont donnés en fin d'énoncé, ce qui est le signe que le sujet veut ce calcul
mené jusqu'au bout).
**Questions que j'estime discriminantes.**
— **Q2–Q3** : « montrer la compatibilité » ne se réduit pas à « c'est affine ». La relation (2) impose
en plus que la pente vaille $-4$ fois l'ordonnée à l'origine; c'est ce test-là qui a du contenu.

— **Q9** : quatre types d'orbites, avec rayons caractéristiques. La question est longue, et le réflexe
naturel est de s'y arrêter à trois cas.

— **Q15** : question de discussion pure, sans calcul; c'est le genre de question où l'on gagne des points
à peu de frais si l'on répond précisément ( $2\pi r_{c} = n\lambda$ contre $\ell = n\lambda/2$).

— **Q18** : raisonnement d'électrostatique élémentaire mais contre-intuitif; l'argument décisif est énergétique, pas « il faut évacuer les charges ».

— **Q22** : exploitation d'un document ancien. Le point à voir est que l'écart entre maxima successifs,
et non leur position absolue, est la grandeur exploitable.

— **Q24–Q25** : le seul vrai calcul du sujet (laplacien, identification terme à terme, intégrales). C'est
là que se sépare le haut du classement.
**Conventions de l'énoncé à ne pas perdre de vue.** $\lambda$ pour les ondes de matière, $\lambda_{0}$ pour les
ondes électromagnétiques; exprimer = littéral, calculer = numérique, deux chiffres significatifs sauf
mention contraire; les complexes sont soulignés. Les données utiles sont regroupées en fin d'énoncé;
en particulier $hc \simeq 1,2$ eV $\cdot \mu$ m, qui évite presque toutes les conversions.
## Partie I — Les raies d'émission de l'hydrogène atomique

**Question 1**

**Stratégie.** L'énoncé fournit deux relations à raccorder : l'énergie emportée par le photon vaut
$\varepsilon = E_{i} - E_{f}$, et cette énergie est reliée à la longueur d'onde par la relation de Planck–Einstein. Il
suffit de les égaler; le seul point à ne pas escamoter est le lien fréquence–longueur d'onde dans le
vide.
**Rédaction.** Le photon émis lors de la transition emporte l'énergie $\varepsilon = E_{i} - E_{f} > 0$ (l'énoncé
précise $E_{f} < E_{i}$). D'après la relation de Planck–Einstein, un photon de fréquence $\nu$ transporte
l'énergie $\varepsilon = h\nu$, et, dans le vide, $\nu = c/\lambda_{0}$. Donc

$E_{i} - E_{f} = h\nu = \frac{hc}{\lambda_{0}} =\Rightarrow \lambda_{0} = \frac{hc}{E_{i} - E_{f}}$

La longueur d'onde est bien définie et positive puisque $E_{i} - E_{f} > 0$. $\square$

**Commentaire du correcteur.** Question de prise en main, à traiter en trois lignes : s'y attarder
est du temps perdu. Deux maladresses guettent tout de même. La première est d'écrire $\varepsilon = h\nu$ sans
jamais faire apparaître $c$, puis de « conclure » en $\lambda_{0}$ : le passage $\nu = c/\lambda_{0}$ n'est valable que dans le
vide, et l'énoncé précise « la célérité $c$ de la lumière dans le vide » précisément pour cela. La seconde
est de confondre $\lambda$ et $\lambda_{0}$ : l'énoncé a réservé deux notations distinctes dès sa page 1, et une copie
qui les mélange se pénalise elle-même dans toute la partie III.

**Question 2**

**Stratégie.** La figure 1 affirme une chose précise : $1/\lambda_{0}$ est une fonction affine de $X = 1/(k+2)^{2}$.
Je pars donc de l'hypothèse (2), je calcule $1/\lambda_{0}$ en fonction de $X$ à l'aide de la question 1, et je

vérifie non seulement que la relation obtenue est affine et décroissante, mais aussi qu'elle satisfait
la contrainte supplémentaire que (2) impose entre la pente et l'ordonnée à l'origine — c'est cette
contrainte qui donne son contenu au mot « compatible ».
**Rédaction.** Supposons (2) : $E_{n} = -E_{0}/n^{2}$ avec $E_{0} > 0$. La transition considérée va de $n_{i} = k+2$
à $n_{f} = 2$, d'où, avec la question 1,

$\frac{1}{\lambda_{0}} = \frac{E_{i} - E_{f}}{hc} = \frac{1}{hc} \bigl(-\frac{E_{0}}{(k + 2)^{2}} + \frac{E_{0}}{2^{2}}\bigr) = \frac{E_{0}}{4hc} - \frac{E_{0}}{hc} \cdot \frac{1}{(k + 2)^{2}}.$

En posant $X = 1/(k + 2)^{2}$, on obtient donc

$\frac{1}{\lambda_{0}} = b - \alpha X$ avec $b = \frac{E_{0}}{4hc} > 0$ et $\alpha = \frac{E_{0}}{hc} > 0.$

C'est bien une fonction affine décroissante de $X$, comme la droite en pointillés de la figure 1. Deux
vérifications rendent l'accord non trivial :
(i) l'énergie du photon étant positive, il faut $b - \alpha X > 0$ pour tout point de mesure, c'est-à-dire
$X < 1/4$ : c'est bien le cas puisque $k \geqslant 1$ donne $X \leqslant 1/9$;

(ii) surtout, (2) impose $\alpha = 4b$ : la pente de la droite doit valoir quatre fois son ordonnée à l'origine.
Sur la figure 1, l'ordonnée à l'origine se lit $b \simeq 2,7\mu m^{-1}$ et la droite passe par le point $k =$
$1$, d'abscisse $X = 1/9 \simeq 0,111$ et d'ordonnée $\simeq 1,5\mu m^{-1}$ ; sa pente vaut donc $\alpha \simeq (2,7 -$
$1,5)/0,111 \simeq 11\mu m^{-1}$, à comparer à $4b \simeq 10,9\mu m^{-1}$. L'accord est excellent.
Le tracé de la figure 1 est donc compatible avec l'expression (2). $\square$

$2,9$
$b - 4bX$ avec $b = E0/4hc$
$2,7 k = 5$ raies $k = 1...5$ (tableau)
$2,5 k = 4$
$1$)
$- 2,3 k = 3$
m
( $\mu 2_{,1} k = 2$

$0 1,9$
$\lambda$
$/$
$1 1_{,7}$
$k = 1$
$1,5$

$0 0,02 0,04 0,06 0,08 0,10 0,12$
$X = 1/(k + 2)^{2}$

**Figure 1** – Reconstruction de la figure 1 à partir du tableau des cinq raies visibles. La droite
tracée est celle que prédit la relation (2) : ordonnée à l'origine $b = E_{0}/4hc$ et pente $-4b$, sans aucun
paramètre ajustable une fois $E_{0}$ fixé.

**Commentaire du correcteur.** Le piège de cette question est sa facilité apparente : il est
tentant de se contenter d'écrire « $1/\lambda_{0}$ est affine en $X$, donc c'est compatible » et de s'arrêter là.
C'est insuffisant, car toute loi de la forme $E_{n} = A + B/n^{2}$ donnerait aussi une droite; ce qui teste
réellement (2), c'est la relation pente $= -4 \times$ ordonnée à l'origine, conséquence directe du choix
$n_{f} = 2$. Deuxième point de vigilance : ne pas confondre les rôles de $n_{i}$ et $n_{f}$. L'état initial est le
plus haut ( $n_{i} = k + 2 \geqslant 3$), l'état final le plus bas ( $n_{f} = 2$), et c'est bien $E_{i} - E_{f} > 0$ qui est émis;
une inversion donne une pente positive et un désaccord immédiat avec la figure. Enfin, l'énoncé écrit
$n \in \mathbb{N}^{\ast}$ dans (2) : il est bon de remarquer au passage que $E_{n} < 0$ pour tout $n$, ce qui traduit le
caractère lié de l'électron — remarque qui resservira en II.

**Question 3**

**Stratégie.** La question 2 donne deux lectures possibles de $E_{0}$ : par l'ordonnée à l'origine ( $E_{0} =$
$4hcb$) ou par la pente ( $E_{0} = hc\alpha$). L'ordonnée à l'origine se lit directement sur l'axe et sans
extrapolation longue : c'est la lecture la plus sûre. La donnée $hc \simeq 1,2$ eV $\cdot \mu$ m dispense de toute
conversion, à condition de garder $1/\lambda_{0}$ en $\mu m^{-1}$.

**Rédaction.** Sur la figure 1, la droite en pointillés coupe l'axe des ordonnées en
$b = \frac{1}{\lambda_{0}}\vert_{X=0} \simeq 2,7\mu m^{-1}.$

D'après la question 2, $b = E_{0}/(4hc)$, d'où $E_{0} = 4hcb$. Avec $hc \simeq 1,2$ eV $\cdot \mu$ m :

$E_{0} \simeq 4 \times 1,2$ eV $\cdot \mu$ m $\times 2,7\mu m^{-1} \simeq 13$ eV$.$

$\frac{E_{0} \simeq 13 eV}{eur : \alpha \simeq 11\mu} -_{1}$
La lecture par la pente donne la même val m et $E_{0} = hc\alpha \simeq 1,2 \times 11 \simeq 13$ eV. $\square$

**Commentaire du correcteur.** Trois pièges, tous d'ordre numérique. Le premier est l'unité de
l'axe : la figure indique « $\lambda$ en micromètres », donc $1/\lambda_{0}$ est en $\mu m^{-1}$ ; une copie qui lit $2,7$ en n $m^{-1}$
ou en $m^{-1}$ se trompe de trois ordres de grandeur. Le deuxième est l'oubli du facteur $4$ : l'ordonnée à
l'origine vaut $E_{0}/4hc$ et non $E_{0}/hc$, et l'erreur donne $E_{0} \simeq 3,3$ eV, valeur qu'il faut savoir rejeter —
l'énergie d'ionisation d'un atome est de l'ordre de la dizaine d'électronvolts, jamais de quelques eV.
Le troisième est la conversion joule/électronvolt faite à la main alors que la donnée $hc \simeq 1,2$ eV $\cdot \mu$ m
la rend inutile : chaque conversion superflue est une occasion d'erreur. Point de vigilance final :
l'énoncé demande deux chiffres significatifs, donc $13$ eV, et non $13,6$ eV recopié de mémoire — ici la
valeur doit être lue, pas connue.

**Question 4**

**Stratégie.** La relation de Rydberg est la même que celle de la question 2, mais sans figer $n_{f} = 2$.
Je refais donc le calcul avec $n_{f}$ quelconque, ce qui fait apparaître $R_{\infty}$ par identification, puis je calcule
$1/R_{\infty}$ en nanomètres à partir de la valeur de $E_{0}$ trouvée en question 3.
**Rédaction.** Pour une transition d'un état initial $n_{i}$ vers un état final $n_{f}$ avec $n_{i} > n_{f}$, la
question 1 et la relation (2) donnent

$\frac{1}{\lambda_{0}} = \frac{E_{n_{i}} - E_{n_{f}}}{hc} = \frac{1}{hc} \Bigl(-\frac{E_{0}}{n^{2}}_{i} + \frac{E_{0}}{n^{2}}_{f}\Bigr) = \frac{E_{0}}{hc} \Bigl(\frac{1}{n^{2}}_{f} - \frac{1}{n^{2}}_{i}\Bigr).$

C'est exactement la forme (3), avec
$R_{\infty} = \frac{E_{0}}{hc}$

La condition $n_{i} > n_{f}$ assure $1/\lambda_{0} > 0$, donc l'existence de la raie d'émission. Numériquement, avec
$E_{0} \simeq 13$ eV et $hc \simeq 1,2$ eV $\cdot \mu$ m :
$R_{\infty} \simeq \frac{13}{1,2} \simeq 11\mu m^{-1} =\Rightarrow \frac{1}{R_{\infty}} \simeq 9,2 \times 10^{-2} \mu$ m $= 92$ nm

$\square$

**Remarque.** Ce résultat se contrôle sur le tableau de l'énoncé. Pour $n_{f} = 2$ et $n_{i} = 3$ (raie $H_{\alpha}$) :
$\lambda_{0} = \frac{1}{R_{\infty}} \bigl(\frac{1}{4} - \frac{1}{9}\bigr)^{-1} = \frac{36}{5} \times 92 \simeq 6,6 \times 10^{2}$ nm, soit $660$ nm : c'est exactement la valeur tabulée.

Pour $n_{i} = 4$ : $\frac{16}{3} \times 92 \simeq 4,9 \times 10^{2}$ nm ( $490$ nm tabulé); pour $n_{i} = 7$ : $\frac{196}{45} \times 92 \simeq 4,0 \times 10^{2}$ nm

( $400$ nm tabulé). Les cinq raies du tableau sont donc reproduites à deux chiffres significatifs par le
seul paramètre $R_{\infty}$.

**Commentaire du correcteur.** L'énoncé demande $1/R_{\infty}$ en nanomètres et non $R_{\infty}$ : c'est une
invitation à ne pas manipuler d'inverse de longueur en unités mixtes, et l'homogénéité doit être
vérifiée ( $R_{\infty}$ est bien l'inverse d'une longueur puisque $E_{0}/hc$ a la dimension de $1/L$). Le piège de
fond est ailleurs : il est tentant de « montrer » la relation (3) en la postulant, alors qu'elle se déduit
de (2) en deux lignes. Il faut donc partir de (2), pas de (3). Point de vigilance : $R_{\infty}$ ne dépend ni de
$n_{i}$ ni de $n_{f}$ — c'est précisément ce qui fait la force de la relation de Rydberg, et ce qui permettra en
Q11 de la relier aux constantes fondamentales. Enfin, le contrôle sur les cinq raies tabulées ci-dessus
coûte deux lignes et sécurise toute la partie I : c'est un investissement rentable.

**Question 5**

**Stratégie** $\Bigl($**.** C $h_{2}$ acune $d_{2}$ e $\Bigr)$ s deux affirmations est un encadrement de $1/\lambda_{0}$ obtenu en majorant
ou minorant $1/n_{f} - 1/n_{i}$ sur l'ensemble des transitions autorisées. Il faut donc, à chaque fois,
identifier l'entier qui rend l'expression extrémale et vérifier que cette valeur est bien atteinte — sans
quoi on obtient une borne mais pas la longueur d'onde annoncée. Le domaine spectral se conclut
par comparaison au visible ( $400$– $800$ nm).
**Rédaction.**
(a) Cas $n_{f} = 1$. Les transitions autorisées sont $n_{i} \geqslant 2$ et

$\frac{1}{\lambda_{0}} = R_{\infty} \bigl(1 - \frac{1}{n^{2}}_{i}\bigr).$

La fonction $n_{i} \mapsto 1-1/n_{i}^{2}$ est strictement croissante sur $\mathbb{N}^{\ast}$ ; son minimum sur $\{2,3,...\}$ est atteint
en $n_{i} = 2$ et vaut $1 - \frac{1}{4} = \frac{3}{4}$. Donc

$\frac{1}{\lambda_{0}} \geqslant \frac{3R_{\infty}}{4} =\Rightarrow \lambda_{0} \leqslant \lambda_{max} = \frac{4}{3R_{\infty}},$

borne atteinte pour la transition $2 \rightarrow 1$. Numériquement, $\lambda_{max} = \frac{4}{3} \times 92 \simeq 1,2 \times 10^{2}$ nm.

$\lambda_{max} \simeq 1,2 \times 10^{2}$ nm

Comme $\lambda_{max} \ll 400$ nm, toutes ces raies sont dans l' **ultraviolet** (et même l'ultraviolet lointain).
(b) Cas $n_{f} > 2$, c'est-à-dire $n_{f} \geqslant 3$. Alors $n_{i} > n_{f} \geqslant 3$ et

$\frac{1}{\lambda_{0}} = R_{\infty} \Bigl(\frac{1}{n^{2}}_{f} - \frac{1}{n^{2}}_{i}\Bigr) < \frac{R_{\infty}}{n^{2}}_{f} \leqslant \frac{R_{\infty}}{9},$

la première majoration venant de $1/n_{i}^{2} > 0$ et la seconde de $n_{f} \geqslant 3$. Donc

$\lambda_{0} > \lambda_{min} = \frac{9}{R_{\infty}} \simeq 9 \times 92 \simeq 8,3 \times 10^{2}$ nm$.$

$\lambda_{min} \simeq 8,3 \times 10^{2}$ nm

Cette borne n'est pas atteinte (c'est une borne supérieure de $1/\lambda_{0}$ non atteinte, approchée quand
$n$ l' $i_{f}$ **nf** $=$ **ra** $3$ **ro** e **u** t **g** $ne_{i}$. $\rightarrow +\infty$), mais elle suffit : $\lambda_{0} > 830$ nm $> 800$ nm, donc toutes ces raies sont dans

(c) Conclusion. Les raies visibles ne peuvent donc provenir ni de $n_{f} = 1$ (UV) ni de $n_{f} \geqslant 3$ (IR) :
seules les raies de la série $n_{f} = 2$ (série de Balmer) sont observables dans le visible. Précisons-les :
pour $n_{f} = 2$ et $n_{i} \geqslant 3$,

$\frac{5R_{\infty}}{36} \leqslant \frac{1}{\lambda_{0}} < \frac{R_{\infty}}{4} =\Rightarrow \frac{4}{R_{\infty}} < \lambda_{0} \leqslant \frac{36}{5R_{\infty}},$ soit $3,7 \times 10^{2}$ nm $< \lambda_{0} \leqslant 6,6 \times 10^{2}$ nm$.$

La série de Balmer est donc entièrement comprise entre $370$ nm et $660$ nm : les raies de longueur
d'onde supérieure à $400$ nm sont visibles, ce sont exactement les cinq raies $H_{\alpha}$ à $H_{\varepsilon}$ du tableau
( $n_{i} = 3$ à $7$); au-delà ( $n_{i} \geqslant 8$), les raies s'accumulent vers la limite $4/R_{\infty} \simeq 370$ nm et passent dans
l'ultraviolet proche. $\square$

$E$
$nnn \rightarrow== 54\infty$ ( $E = 0$)

$-E_{0}/9 n = 3$
séries $n_{f} \geqslant 3$
$-E^{0}/4$ IR : $\lambda_{0} \geqslant 830$ nm $n = 2$

série $n_{f} = 2$ (Balmer)
visible : $370$– $660$ nm

$-E0 n = 1$
série $n_{f} = 1$
UV : $\lambda_{0} \leqslant 120$ nm

**Figure 2** – Diagramme des niveaux $E_{n} = -E_{0}/n^{2}$ (échelle verticale respectée) et des trois familles
de transitions. Le resserrement des niveaux vers $E = 0$ explique que chaque série s'accumule vers
une limite de courte longueur d'onde; seule la série $n_{f} = 2$ tombe dans le visible.

**Commentaire du correcteur.** C'est la question la plus longue de la partie I et celle où les
copies se dispersent le plus. Trois écueils. Premier : croire qu'il suffit de calculer une seule raie.
L'énoncé demande une inégalité valable pour toute la série, donc une étude de monotonie, si brève
soit-elle. Deuxième : le sens des inégalités. $\lambda_{0}$ est l'inverse de la quantité étudiée, donc majorer $1/\lambda_{0}$
revient à minorer $\lambda_{0}$ ; une inversion d'inégalité oubliée transforme l'UV en IR et ruine la conclusion.
Troisième : dans le cas $n_{f} \geqslant 3$, la borne $9/R_{\infty}$ n'est pas atteinte — il faut le dire, sous peine d'écrire
« $\lambda_{0} = \lambda_{min}$ pour $n_{i} = \infty$ », ce qui n'a pas de sens pour une transition réelle. Enfin, un mot sur
la conclusion : elle est historiquement la raison pour laquelle la série de Balmer a été découverte la
première (1885), bien avant Lyman (1906) et Paschen (1908) : c'est la seule accessible à l'œil et aux
spectroscopes de l'époque. Le signaler en une phrase montre que l'on a compris le fil du sujet, sans
coûter de temps.
## Partie II — Le modèle de Bohr pour l'atome d'hydrogène

**II.A — Énergie potentielle effective**

**Question 6**

**Stratégie.** L'interaction est coulombienne entre deux charges ponctuelles $+e$ (fixe en $O$) et $-e$
(en $M$). Je pars de la force, je vérifie qu'elle est conservative en exhibant l'énergie potentielle par
i $r$ n $\rightarrow$ tég $\infty$ rat.ion de $\delta W = -dE_{p}$, et je fixe la constante d'intégration par la condition $E_{p}(r) \rightarrow 0$ quand

**Rédaction.** La force exercée par le noyau ( $+e$ en $O$) sur l'électron ($-e$ en $M$) s'écrit, en notant
$\vec{e}_{r} = \vec{r}/r$ le vecteur unitaire radial (défini pour $r > 0$) :

$F\vec = \frac{(+e)(-e)}{4\pi\epsilon_{0}r^{2}} \vec{e}_{r} = -\frac{e^{2}}{4\pi\epsilon_{0}r^{2}} \vec{e}_{r}.$

Elle est attractive, comme attendu entre charges opposées. Le travail élémentaire vaut, en coordonnées sphériques ( $d\vec{r} = dr\vec{e}_{r} + r d\theta\vec{e}_{\theta} + ...$ et $F\vec$ radiale) :

$\delta W = F\vec \cdot d\vec{r} = -\frac{e^{2}}{4\pi\epsilon_{0}r^{2}} dr.$

Ce travail ne dépend que de $r$ : la force est conservative et, par définition de l'énergie potentielle
$\delta W = -dE_{p}$,
$dE_{p} = \frac{e^{2}}{4\pi\epsilon_{0}r^{2}} dr =\Rightarrow E_{p}(r) = -\frac{e^{2}}{4\pi\epsilon_{0}r} + C.$

La condition $E_{p}(r) -_{r}-_{\rightarrow}-_{\infty}\rightarrow 0$ impose $C = 0$, d'où

$E_{p}(r) = -\frac{e^{2}}{4\pi\epsilon_{0}r} , r > 0.$

$\square$

**Commentaire du correcteur.** Question de cours, à traiter vite mais sans sauter l'étape du
signe : l'erreur la plus fréquente sur ce calcul est d'écrire $E_{p} = +e^{2}/(4\pi\epsilon_{0}r)$, ce qui décrirait une
répulsion et rendrait impossible tout état lié — toute la partie II s'effondrerait. Un garde-fou :
l'électron étant lié, son énergie potentielle doit être négative et croissante avec $r$ (il faut fournir de
l'énergie pour l'éloigner), ce que vérifie bien $-e^{2}/(4\pi\epsilon_{0}r)$. Point de vigilance de rédaction : le domaine
de validité est $r > 0$; $E_{p}$ diverge en $0^{-}$, ce qui sera exploité en Q9. Enfin, on peut se dispenser de
redémontrer que la force newtonienne est conservative si l'on invoque le cours (règle : les résultats de
cours s'invoquent par leur nom), mais l'énoncé disant « établir l'expression », le calcul d'une ligne
est ici attendu.

**Question 7**

**Stratégie.** Le théorème du moment cinétique en un point fixe d'un référentiel galiléen fournit
immédiatement la conservation, la force étant centrale. Pour la planéité, on exploite l'orthogonalité
$\vec{r}\cdot\vec{s} = 0$, valable par construction du produit vectoriel. Le cas dégénéré $\vec{s} = \vec0$ doit être traité à part :
il ne définit pas de plan unique.
**Rédaction.** Le référentiel d'étude est galiléen et $O$ y est fixe. Le moment cinétique de l'électron
en $O$ est $\vec{s} = \vec{r} \wedge \vec{p}$ avec $\vec{p} = m_{e}\vec{v}$, $m_{e}$ constante. Dérivons directement :

$\frac{d\vec s}{dt} = \frac{d\vec r}{dt} \wedge \vec{p} + \vec{r} \wedge \frac{dp\vec}{dt} = \vec{r} \wedge F\vec,$

$=\{_{\vec{v}\wedge m}\}\{_{\vec{v}}\}_{=\vec{0}}$
$e$
où l'on a utilisé le principe fondamental de la dynamique $d\vec{p}/dt = F\vec$ (valable car le référentiel est
galiléen et l'interaction électrostatique est la seule force). Or d'après la question 6, $F\vec = -\frac{e^{2}}{4\pi\epsilon0r^{2}}\vec{e}_{r}$
est colinéaire à $\vec{r} = r\vec{e}_{r}$, donc $\vec{r} \wedge F\vec = \vec0$. Ainsi

$\frac{d\vec s}{dt} = \vec0 : \vec{s}$ est une constante vectorielle du mouvement.

Planéité. Par définition du produit vectoriel, $\vec{r} \cdot \vec{s} = \vec{r} \cdot (\vec{r} \wedge \vec{p}) = 0$ à chaque instant.

— Cas général $\vec{s} /= \vec0$. Le vecteur $\vec{s}$ étant fixe, la relation $\vec{r} \cdot \vec{s} = 0$ signifie que $M$ appartient, à tout
instant, au plan passant par $O$ et de vecteur normal $\vec{s}$ : ce plan est fixe, et il contient $O$ (car
$\vec0 \cdot \vec{s} = 0$). Le mouvement est donc plan, dans un plan contenant le noyau.

— Cas dégénéré $\vec{s} = \vec0$. Alors $\vec{v}$ est colinéaire à $\vec{r}$ à chaque instant : le mouvement est rectiligne, porté
par une droite passant par $O$ (l'électron « tombe » radialement sur le noyau). Le mouvement est
encore « plan », mais le plan n'est pas unique. Ce cas sera écarté dans la suite, puisque l'étude
en coordonnées polaires suppose $s /= 0$.
$\square$

**Commentaire du correcteur.** Le résultat est du cours, mais la question dit « montrer » : il
faut nommer le théorème (ou refaire la dérivation en trois termes) et surtout vérifier ses hypothèses
— référentiel galiléen, point $O$ fixe dans ce référentiel, masse constante. Ce sont exactement les
hypothèses que l'énoncé a pris soin de poser (« noyau ponctuel fixe à l'origine $O$ des coordonnées
d'un référentiel galiléen »); les reprendre montre qu'on les a lues. Deuxième point : la conclusion de
planéité demande que $\vec{s}$ soit constant, pas seulement de norme constante — un vecteur de direction
variable ne définirait aucun plan fixe. La rédaction expéditive est « $\vec{s}$ est conservé donc le mouvement
est plan » sans le justifier; la ligne $\vec{r} \cdot\vec{s} = 0$ coûte cinq secondes. Enfin, le cas $\vec{s} = \vec0$ est typiquement
omis; il ne rapporte peut-être rien, mais il évite la contradiction avec la question 8, où l'on divise
par $s$.

**Question 8**

**Stratégie.** L'énergie mécanique est conservée (seule force en présence, conservative, Q6). Il suffit
de l'exprimer en polaires puis d'y éliminer $\dot{\theta}$ à l'aide de la constante $s$ : c'est précisément le rôle de la
conservation du moment cinétique. Le terme en $\dot{\theta}$ devient alors une fonction de $r$ seule, qu'on agrège
à $E_{p}$.
**Rédaction.** Le mouvement est plan (Q7); en coordonnées polaires $(r,\theta)$ dans ce plan $(Oxy)$,
avec $\vec{r} = r\vec{e}_{r}$ :
$\vec{v} = r\dot\vec{e}_{r} + r\dot{\theta}\vec{e}_{\theta}, v^{2} = r\dot^{2} + r^{2}\dot{\theta}^{2}.$

Le moment cinétique vaut alors

$\vec{s} = r\vec{e}_{r} \wedge m_{e} \Bigl(r\dot\vec{e}_{r} + r\dot{\theta}\vec{e}_{\theta}\Bigr) = m_{e}r^{2}\dot{\theta} \vec{e}_{z},$ donc $s = \Vert\vec{s}\Vert = m_{e}r^{2}\vert\dot{\theta}\vert.$

Supposons $s /= 0$ (cas non dégénéré, Q7); alors $\dot{\theta}$ ne s'annule jamais et $r > 0$ à tout instant, ce qui
autorise à écrire
$\dot{\theta}^{2} = \frac{s^{2}}{m^{2}r^{4}} =\Rightarrow \frac{1}{2}m_{e}r^{2}\dot{\theta}^{2} = \frac{s^{2}}{2m_{e}r^{2}}.$

$e$
L'électron n'est soumis qu'à la force électrostatique, conservative (Q6) : son énergie mécanique $E$
est donc constante et vaut

$E = \frac{1}{2}m_{e}v^{2} + E_{p}(r) = \frac{1}{2}m_{e}r\dot^{2} + \frac{s^{2}}{2m_{e}r^{2}} - \frac{e^{2}}{4\pi\epsilon_{0}r} .$

$\{ \}\{ \}$
$= U(r)$

La fonction cherchée existe donc et vaut

$U(r) = \frac{s^{2}}{2m_{e}r^{2}} - \frac{e^{2}}{4\pi\epsilon_{0}r} , r > 0.$

$\square$

**Remarque.** Le problème à deux degrés de liberté $(r,\theta)$ est ainsi ramené à un problème à un seul
degré de liberté $r$, formellement identique au mouvement rectiligne d'un point de masse $m_{e}$ dans le
potentiel $U$ : c'est tout l'intérêt de l'énergie potentielle effective. Le terme $s^{2}/2m_{e}r^{2}$, toujours positif
et divergent en $0$, est parfois appelé barrière centrifuge; il traduit le coût énergétique de la rotation
à moment cinétique imposé.

**Commentaire du correcteur.** La difficulté n'est pas le calcul mais la justification de l'élimination de $\dot{\theta}$ : on ne peut écrire $\dot{\theta} = s/(m_{e}r^{2})$ qu'en invoquant explicitement la conservation de $\vec{s}$
(Q7) et en excluant $r = 0$. Une copie qui pose $s = m_{e}r^{2}\dot{\theta}$ sans dire d'où vient la constance de $s$
perd le bénéfice de la question précédente; l'énoncé a fait exprès de les enchaîner. Deuxième point
de vigilance : $s$ est une norme, donc positive, alors que $m_{e}r^{2}\dot{\theta}$ a le signe de $\dot{\theta}$ ; écrire $s = m_{e}r^{2}\dot{\theta}$
suppose implicitement un sens de parcours. Comme seul $s^{2}$ intervient dans $U$, l'ambiguïté est sans
conséquence, mais il vaut mieux l'avoir vue. Erreur probable enfin : oublier le facteur $\frac{1}{2}$ ou le carré
dans $\frac{1}{2}m_{e}r^{2}\dot{\theta}^{2} \rightarrow s^{2}/2m_{e}r^{2}$ ; un contrôle d'homogénéité ( $[s^{2}/m_{e}r^{2}] = [m_{e}v^{2}]$) suffit à le détecter.

**Question 9**

**Stratégie.** Tout se lit sur le graphe de $U$. J'établis d'abord ses limites et son sens de variation,
ce qui donne un puits de potentiel unique de minimum $U_{min}$. La condition $\frac{1}{2}m_{e}r\dot^{2} = E - U(r) \geqslant 0$
délimite alors le domaine radial accessible, et la discussion se fait selon la position de $E$ par rapport
aux valeurs remarquables $U_{min}$ et $0$ — d'où quatre types d'orbites. Les caractéristiques de l'orbite
circulaire s'obtiennent en $E = U_{min}$, c'est-à-dire au minimum de $U$.
**Rédaction.** Posons $K = \frac{e^{2}}{4\pi\epsilon_{0}} > 0$, de sorte que $U(r) = \frac{s^{2}}{2m_{e}r^{2}} - \frac{K}{r}$ pour $r > 0$ (on suppose

$s /= 0$).
$U(r$ É$)$ t $\rightarrow$ ude $0^{-}$ de(le $U$ t.erQmueaennd $-r1\rightarrow/r$ d $0o^{+}$ m, ilneeteetrmeset nenég $1$ a$/$ ti $rf^{2}$).lD'eempplourste $U$:e $U$ st $($ d $r)$ éri $\rightarrow$ vab $+$ le $\infty$ su. rQ $\mathbb{R}u_{+}^{\ast}$ anedt $r \rightarrow +\infty$,

$U^{\prime}(r) = -\frac{s^{2}}{m_{e}r^{3}} + \frac{K}{r^{2}} = \frac{1}{r^{3}} \bigl(Kr - \frac{s^{2}}{m_{e}}\bigr),$

qui s'annule en changeant de signe (de $-$ à $+$) en l'unique point

$2$
$r_{c} = \frac{s^{2}}{m_{e}K} = \frac{4\pi\epsilon_{0}s}{m_{e}e^{2}}.$

$U$ est donc strictement décroissante sur $]0,r_{c}[$, strictement croissante sur $]r_{c},+\infty[$, et atteint en $r_{c}$
son minimum

$U_{min} = U(r_{c}) = \frac{s^{2}}{2m_{e}r^{2}} - \frac{K}{r_{c}} = \frac{K}{2r_{c}} - \frac{K}{r_{c}} = -\frac{K}{2r_{c}} = -\frac{m_{e}K}{2s^{2}} < 0,$
$2$

$c$
où l'on a utilisé $s^{2}/m_{e} = Kr_{c}$.

$U/\vert U_{min}\vert$

$0.5 E > 0$ : $h_{yperbole}$

$E = 0$ : parabole
$r/r_{c}$
$1 2 3 4 5$

$Umin < E < 0$ : ellipse
$-0.5$
$rmin \leqslant r \leqslant rmax$
$-1 \frac{E = Umin : cercle}{rc}$

l **F** lee **i** ss **g** qp **u** uo **r** ain **e** ttrse **3** mn–iavÉrenqaeuuréxgsides'oépnnotetrelgenisteipeploloiesnsetisffbeldecest.irvLeebe $U$ rdo $($ ou $r$ ms$)$ sae $=$ im $n^{\frac{s^{2}}{2mer^{2}}}$ eenatcc(e $r\dot-$ s $=$ s $i^{\frac{K}{r}}$ b $0$ l)ee.nesutnl'ieténssermédbuleitedses( $rr^{c}$ t $=$ els $1$,q $\vert$ u $Ue^{m}U^{in}(\vert r=) \leqslant1$) $E$ et;

Les quatre types d'orbites. L'énergie cinétique radiale $\frac{1}{2}m_{e}r\dot^{2} = E - U(r)$ étant positive ou nulle,
le mouvement radial est confiné à $\{r > 0 : U(r) \leqslant E\}$. Comme $U$ décrit un puits de profondeur
$U_{min}$ et de limite $0$ à l'infini, quatre situations se présentent.

(1) $E = U_{min}$ (orbite circulaire). Le domaine accessible se réduit au point $r = r_{c}$ : $r\dot \equiv 0$, le
rayon est constant. La trajectoire est le cercle de centre $O$ et de rayon $r_{c}$, parcouru à vitesse
angulaire constante $\dot{\theta} = s/(m_{e}r_{c}^{2})$ (mouvement circulaire uniforme). C'est l'état lié d'énergie
minimale à moment cinétique $s$ fixé.
(2) $U$ p $o_{m}s_{i}i_{n}$ ti $<$ ves $E$ d $<$ ist $0$ in(cétteast lié). L'équation $U(r) = E$, soit $\vert E\vert r^{2}-Kr+ \frac{s^{2}}{2me} = 0$, admet deux racines

$\surd$
$K \mp K^{2} - \frac{2\vert E\vert s^{2}}{m_{e}}$

$r_{min}, r_{max} = ,$
$2\vert E\vert$
lLeenatdrtiesrca $r$ r $j_{m}$ iem $c_{in}$ tion(iaprneétreicésettnauntrntee)poeesltliit $r$ p $i_{m}$ fs $e_{a}c_{x}$ adr(oa $\vert$ n $E$ pto $\vert$ c $O<$ ene $\vert$ ts $U$ rt $e^{m}$) $u^{in}$:n $\vert$ l' $=$ féolye $m$ ecr $t^{e}$ r $K$ (or $n^{2}$ é$/$ sru $($ e $2$ lst $s$ t $a^{2}$ et$)$.caoLdnemfirnisaéy:àonleunopsercoiclgoleruarpmoénmrnioeed,aiiqffilueresmmteelinléet.

caractère elliptique des trajectoires liées sans en exiger l'étude géométrique).

(3) $E = 0$ (cas limite). L'équation $U(r) = 0$ donne le seul point de rebroussement $r_{min} = \frac{s^{2}}{2m_{e}K} =$

$\frac{r_{c}}{2}$ ; le domaine accessible est $[r_{c}/2,+\infty[$. L'électron vient de l'infini, rebrousse chemin en $r_{c}/2$

leat trreapjaercttoàirl'einefistniu,noeùpsaarvaibtoelsese(atdenmdisv)e.rs $0$ (puisque $E = 0$ et $E_{p} \rightarrow 0$). L'état est de diffusion;

(4) $E > 0$ (état de diffusion). L'unique racine positive de $Er^{2} + Kr - \frac{s^{2}}{2me} = 0$ est $r_{min} =$
$\surd$
$-K + K^{2} + \frac{2Es^{2}}{m_{e}}$

, et le domaine accessible est $[r_{min},+\infty[$. L'électron vient de l'infini avec
$2E \sqrt{2E/m_{e}}$
la vitesse $v_{\infty} = /= 0$, s'approche jusqu'à $r_{min}$ et repart à l'infini avec la même vitesse :
il n'est pas lié. La trajectoire est une hyperbole (admis).

Caractéristiques de la trajectoire circulaire. Elles se lisent au minimum de $U$ :

$2$
$r_{c}(s) = \frac{4\pi\epsilon_{0}s}{m_{e}e^{2}}$

Sur un cercle, $r\dot = 0$ donc $v = r_{c}\vert\dot{\theta}\vert$ et $s = m_{e}r_{c}^{2}\vert\dot{\theta}\vert = r_{c} (m_{e}v) = r_{c} p_{c}$, d'où

$2$
$p_{c}(s) = \frac{s}{r_{c}(s)} = \frac{m_{e}e}{4\pi\epsilon_{0}s}$

et enfin
$E_{c}(s) = U_{min} = -\frac{m_{e}}{2} \bigl(\frac{e^{2}}{4\pi\epsilon_{0}s}\bigr)^{2} = -\frac{m_{e}e}{32\pi^{2}\epsilon^{2}s^{2}}_{0}^{4}$

$\square$

$2$
**Remarque.** On vérifie $E_{c} = -\frac{p_{c}}{2m_{e}} = \frac{1}{2}E_{p}(r_{c})$ : sur une orbite circulaire newtonienne, l'énergie

cinétique vaut la moitié de l'opposé de l'énergie potentielle. Ce résultat (théorème du viriel pour un
potentiel en $1/r$) réapparaîtra à la question 25, où il sera retrouvé par un calcul purement quantique.

**Commentaire du correcteur.** Question longue, à découper : étude de $U$, discussion, puis orbite circulaire. Trois pièges. Premier : l'énoncé demande quatre types d'orbites; le réflexe naturel
est d'en donner trois (liée, libre, circulaire) en oubliant le cas limite $E = 0$, qui est pourtant physiquement distinct (vitesse nulle à l'infini, donc énergie d'ionisation tout juste atteinte). Deuxième :
« en précisant les rayons caractéristiques » est une demande explicite; se contenter de dessiner les
niveaux sans donner $r_{c}$, $r_{min}$, $r_{max}$ ne répond pas à la question. Troisième : la nature géométrique
des trajectoires (ellipse, parabole, hyperbole) n'est pas démontrable avec les outils du programme —
l'équation de la conique et le vecteur de Runge–Lenz sont hors programme, et je les écarte explicitement. Il faut donc l'affirmer comme un résultat admis, ce que le programme autorise pour l'ellipse,
et ne surtout pas prétendre le démontrer. Point de vigilance : le raisonnement graphique repose sur
$\frac{1}{2}m_{e}r\dot^{2} = E-U(r) \geqslant 0$; c'est cette inégalité, et elle seule, qui délimite le domaine accessible. L'écrire
explicitement vaut mieux que dessiner une flèche sur un graphe.

**II.B — L'hypothèse de quantification de Bohr**

**Question 10**

**Stratégie.** La règle de Bohr est une condition géométrique : le périmètre de l'orbite contient un
nombre entier de longueurs d'onde de de Broglie. J'écris cette égalité, j'y injecte $\lambda = h/p_{c}$ et j'utilise
la relation $s = r_{c}p_{c}$ établie en Q9 pour l'orbite circulaire.
**Rédaction.** La condition d'onde stationnaire imposée par Bohr s'écrit

$2\pi r_{c}(s) = n\lambda = n \frac{h}{p_{c}(s)}, n \in \mathbb{N}^{\ast},$

la seconde égalité étant la relation de de Broglie (1). Il vient $r_{c}(s)p_{c}(s) = \frac{nh}{2\pi}$. Or, sur une trajectoire

circulaire, on a établi en question 9 que $s = r_{c} p_{c}$. Donc

$s = \frac{nh}{2\pi} = n\hslash, n \in \mathbb{N}^{\ast}.$

Le moment cinétique de l'électron est quantifié, multiple entier de $\hslash = h/2\pi$. $\square$

**Commentaire du correcteur.** Le calcul tient en deux lignes; ce qui compte est de citer les
deux ingrédients par leur nom (condition de Bohr, relation de de Broglie) et de justifier $s = r_{c}p_{c}$ —
valable uniquement parce que la trajectoire est circulaire, donc $\vec{r} \perp \vec{p}$. Sur une orbite quelconque,
$s = \Vert\vec{r} \wedge \vec{p}\Vert = rpsin\alpha /= rp$. C'est le point de vigilance de la question, et il est facile à manquer
parce que le résultat est « connu ». Erreur probable : confondre $h$ et $\hslash$ dans le résultat final; l'énoncé
demande explicitement le lien avec « la constante de Planck » $h$, donc écrire $s = nh/2\pi$ est plus
fidèle que $s = n\hslash$ seul.

**Question 11**

**Stratégie.** Il suffit de substituer $s = nh/2\pi$ dans les trois expressions de la question 9. La
comparaison avec (2) consiste à identifier $E_{c}(n)$ à $-E_{0}/n^{2}$, ce qui donne $E_{0}$ en fonction des seules
constantes fondamentales : c'est le point culminant du modèle, car $E_{0}$ était jusqu'ici un paramètre
purement expérimental (Q3).
**Rédaction.** Avec $s = \frac{nh}{2\pi}$, donc $s^{2} = \frac{n^{2}h^{2}}{4\pi^{2}}$, les résultats de la question 9 deviennent :

$2 2$
$r_{c}(n) = \frac{4\pi\epsilon_{0}}{m_{e}e^{2}} \cdot \frac{n^{2}h^{2}}{4\pi^{2}} = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}} n$

$2 2$
$p_{c}(n) = \frac{m_{e}e}{4\pi\epsilon_{0}} \cdot \frac{2\pi}{nh} = \frac{m_{e}e}{2\epsilon_{0}h} \cdot \frac{1}{n}$

$4 4$
$E_{c}(n) = -\frac{m_{e}e}{32\pi^{2}\epsilon^{2}} \cdot \frac{4\pi^{2}}{n^{2}h^{2}} = -\frac{m_{e}e}{8\epsilon^{2}h^{2}} \cdot \frac{1}{n^{2}}$

$0 0$

$n = 3$

$n = 2$

$n = 1$

$r_{c}(n) = n^{2} r_{c}(1)$

**Figure 4** – Les trois premières orbites de Bohr, à l'échelle (le noyau, fixe, est au centre) : le rayon
croît comme $n^{2}$, et le périmètre porte exactement $n$ longueurs d'onde de de Broglie (onde figurée en
pointillés, amplitude exagérée). L'écartement très rapide des orbites est la contrepartie géométrique
du resserrement des niveaux $E_{n} = -E_{0}/n^{2}$ vers $E = 0$ (figure de la question 5).

Comparaison à (2). La dernière relation est exactement de la forme $E_{n} = -E_{0}/n^{2}$ postulée en
(2), avec cette fois une expression de $E_{0}$ :

$4$
$E_{0} = \frac{m_{e}e}{8\epsilon^{2}h^{2}}$

$0$

Numériquement :

$E_{0} = \frac{9,1 \times 10^{-31} \times (1,6 \times 10^{-19})^{4}}{8 \times (8,9 \times 10^{-12})^{2} \times (6,6 \times 10^{-34})^{2}} \simeq \frac{9,1 \times 10^{-31} \times 6,6 \times 10^{-76}}{2,8 \times 10^{-88}} \simeq 2,2 \times 10^{-18}$ J $\simeq 13,5$ eV$,$

soit $13$ eV à deux chiffres significatifs : la valeur déduite du modèle coïncide avec celle lue sur le spectre
$4$
expérimental à la question 3 ( $E_{0} \simeq 13$ eV). De même, $R_{\infty} = E_{0}/hc = \frac{m_{e}e}{8\epsilon^{2}h^{3}c}$ : la constante de Ryd-

$0$
berg, purement empirique en 1888, s'exprime désormais à l'aide des seules constantes fondamentales.
$\square$

**Commentaire du correcteur.** C'est la question à ne pas rater de la partie II : elle ferme la
boucle avec la partie I. Deux exigences. D'abord l'application numérique : elle n'est pas demandée
explicitement, mais la comparaison à (2) n'a de sens que si l'on montre que $E_{0}$ calculé et $E_{0}$ mesuré
coïncident; deux lignes suffisent, et l'écart résiduel entre les $13,5$ eV calculés et les $13$ eV lus sur
la figure 1 s'explique par les deux chiffres significatifs des données et par la précision de la lecture
g $8$ raapprhèisqumeu. lEtinpsluiciatetiloanripgaure $4$ u $\pi r_{2}$ a)l,géebtrci'qeuset :l'leensdfraocitteudruss $\pi$ usjeetcooùmupneneseernrteudre dfaeço $4$ n $\pi_{2}$ peeustinlatupiltuivsep(r $3$ o $2$ b $\pi a^{2}$ bl $\rightarrow$ e.

Un contrôle d'homogénéité est ici peu commode; le contrôle numérique, lui, est immédiat et détecte
n'importe quel facteur oublié. Point de vigilance : bien noter les dépendances en $n$ — $r_{c} \propto n^{2}$,
$p_{c} \propto 1/n$, $E_{c} \propto -1/n^{2}$ — car l'énoncé les réutilise en Q12 et Q24.

**Question 12**

**Stratégie.** $r_{c}(n)$ croît comme $n^{2}$ : le rayon minimal correspond donc au plus petit entier autorisé,
$n = 1$. L'énoncé demande un seul chiffre significatif, puis un commentaire : il attend une comparaison
à la taille connue des atomes, et sans doute une remarque sur la stabilité de l'atome, qui est le
problème que le modèle de Bohr entend résoudre.
$2 2 \ast$
**Rédaction.** D'après la question 11, $r_{c}(n) = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}}n$ est strictement croissante en $n \in \mathbb{N}$ ; le

rayon minimal est donc atteint pour $n = 1$ :

$2$
$r_{c,min} = r_{c}(1) = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}}$

Numériquement :

$r_{c,min} = \frac{8,9 \times 10^{-12} \times (6,6 \times 10^{-34})^{2}}{\pi \times 9,1 \times 10^{-31} \times (1,6 \times 10^{-19})^{2}} \simeq \frac{3,9 \times 10^{-78}}{7,3 \times 10^{-68}} \simeq 5 \times 10^{-11}$ m$.$

$r_{c,min} \simeq 5 \times 10^{-11}$ m $= 0,05$ nm

Commentaire physique. Cette longueur, appelée rayon de Bohr, est de l'ordre du dixième de
nanomètre : c'est exactement l'ordre de grandeur mesuré des tailles atomiques et des distances
interatomiques dans la matière condensée (l'ångström, $1$ Å $= 10^{-10}$ m). Le modèle produit donc, à
partir des seules constantes fondamentales $\epsilon_{0}$, $h$, $m_{e}$ et $e$, la bonne échelle de longueur de la matière
— ce qu'aucun modèle classique ne pouvait faire, faute de pouvoir construire une longueur avec $\epsilon_{0}$,
$m_{e}$ et $e$ seuls : c'est la constante de Planck qui fixe la taille des atomes. Surtout, l'existence d'un
rayon minimal non nul répond à l'objection majeure du modèle planétaire classique : une charge
accélérée rayonne, l'électron devrait perdre son énergie et s'effondrer sur le noyau en une fraction de
nanoseconde. La quantification interdit toute orbite de rayon inférieur à $r_{c,min}$ : l'atome est stable.
$\square$

**Commentaire du correcteur.** L'application numérique est simple mais comporte deux
chausse-trappes : le $\pi$ au dénominateur (souvent oublié dans le passage de $4\pi\epsilon_{0}s^{2}$ à la forme en

$n^{2}$) et le carré sur $e$ comme sur $h$. Le contrôle est immédiat : toute valeur qui ne tombe pas entre
$10^{-11}$ et $10^{-10}$ m est fausse. Le commentaire, lui, est la vraie question : répondre « c'est petit »
ne vaut rien. Ce qui est attendu, c'est (i) la comparaison quantitative à la taille des atomes, (ii) le
constat que le modèle prédit cette taille sans l'avoir ajustée, (iii) l'argument de stabilité. Point de
vigilance : ne pas confondre « rayon minimal » et « rayon moyen »; en Q23–Q24 on retrouvera la
même longueur, mais avec un statut tout différent (distance la plus probable, et non rayon d'une
orbite).
## Partie III — Ondes de matière en physique microscopique

**III.A — États quantiques stationnaires**

**Question 13**

**Stratégie.** Quatre demandes indépendantes. L'interprétation de l'intégrale vient de l'interprétdaimtioennspiornob. aLb'éilqisutaetidoen $\vert_{\frac{\Psi}{vé}}\vert r^{2}$ ifi; élae pdaimr enssi'oonbtsi'eennt denédiunijtecetnanétcrliavafonrtmqeuesélp'ianrtééegrdaalnesva(4u)te $1$ t,ednonsicmepsltifisaannts
$\frac{\psi}{'é}$
par l'exponentielle, jamais nulle. L nergie se lit sur le membre de gauche de (4).
**Rédaction.**
(a) Interprétation de l'intégrale. Dans le cylindre d'axe $(Ox)$ et de section $S$, la tranche comprise
ecnetttree t $x$ raentc $x$ he $+$ à $d$ l $x$'inastlaenvto $t$ l.umEne s $S$ o $d$ m $x$ m, aentt $\vert_{\frac{\Psi}{su}}($ r $x,$ t $t$ o$)$ u $\vert^{2}$ t $S$ le $dx$ doemstailnaep $\mathscr{D}$ rob:abilité de trouver la particule dans

$\int_{\mathscr{D}} \vert\Psi(x,t)\vert^{2}S dx =$ probabilité de trouver la particule quelque part dans $\mathscr{D}.$

La particule étant confinée dans $\mathscr{D}$, cette probabilité vaut $1$ : c'est la condition de normalisation de
la fonction d'onde.
(b) Dimension de $\Psi$. Une probabilité étant sans dimension, $[\vert\Psi\vert^{2} ] \cdot L^{2} \cdot L = 1$, d'où

$[\Psi] = L^{-3/2}$

(en unités SI, des $m^{-3/2}$). $\vert\Psi\vert^{2}$ est donc une densité volu $m_{-}i_{i}q_{\omega}u_{t}$ e de probabilité.

(c) Équation vérifiée par $\psi$. On injecte $\Psi(x,t) = \psi(x)e$ dans (4). Le membre de gauche donne

$i\hslash\partial\frac{\Psi}{\partial t} = i\hslash(-i\omega)\psi(x)e^{-i\omega t} = \hslash\omega \Psi,$

tandis que l'énoncé impose que cette quantité vaille $E\Psi$. Le facteur $e^{-i\omega t}$ ne s'annulant jamais, on
peut simplifier; l'égalité centrale de (4) devient alors

$-\frac{\hslash^{2}}{2m} \frac{d}{d}^{2}\frac{\psi}{x^{2}} + V (x)\psi(x) = E \psi(x)$ soit $\frac{d}{d}^{2}\frac{\psi}{x^{2}} + \frac{2m}{\hslash^{2}}\bigl(E - V (x)\bigr)\psi = 0.$

C'est l'équation de Schrödinger stationnaire (indépendante du temps) : une équation différentielle
linéaire du second ordre en $x$ seul.
(d) Énergie de la particule. La comparaison des deux membres ci-dessus donne

$E = \hslash\omega = \frac{h\omega}{2\pi} = h\nu$

avec $\nu = \omega/2\pi$ : c'est la relation de Planck–Einstein, ici appliquée à l'onde de matière. $\square$

**Commentaire du correcteur.** Question de cours en quatre volets, à traiter intégralement :
cuhnaeqpureovboalbeitlietsét»in—dépce'ensdtaunnt,eednesnasuittéerduenpersotbuanbeiliptée,rteetscè'cehset.pPriéècgiseésm. Penretmcieerqu:erélpaoqnuderseti« $o_{\frac{\Psi}{n s}}\vert \vert u^{2}$ relsat

dimension vérifie. Deuxième : la dimension $L^{-3/2}$ surprend (elle est demi-entière), et la tentation est
d'écrire $L^{-1/2}$ en oubliant que le problème est tridimensionnel : c'est le facteur $S$ dans l'intégrale qui
tranche, et l'énoncé l'a mis là pour cela. Troisième : en écrivant l'équation stationnaire, ne pas laisser
de dérivée partielle — ne dépend que de $x$, la notation $d^{2}/dx^{2}$ s'impose. Point de vigilance : le
$\frac{\psi}{ec} -_{i\omega t}$
signe de l'exposant. Av la convention $e$ choisie par l'énoncé, on obtient $E = +\hslash\omega$ ; la convention
opposée donnerait $E = -\hslash\omega$, ce qui est absurde. Il faut donc suivre la convention de l'énoncé et non
celle de son cours.

**Question 14**

**Stratégie.** Avec $V = V_{0}$ constant, l'équation de la question 13 est à coefficients constants : ses
solutions sont exponentielles, et tout dépend du signe de $E -V_{0}$. Je discute donc ce signe, y compris
le cas nul, puis je lis la longueur d'onde sur la solution oscillante et j'en déduis $p$ par de Broglie.
**Rédaction.** Avec $V (x) = V_{0}$ constante, la question 13 donne

$2$
$\frac{d}{d}\frac{\psi}{x^{2}} + \frac{2m}{\hslash^{2}} (E - V_{0})\psi = 0.$

Posons $K = E - V_{0}$ (énergie cinétique). Trois cas.

— $K < 0$ : en posant $\frac{1}{\delta^{2}} = \frac{2m\vert K\vert}{\hslash^{2}} > 0$, l'équation s'écrit $\prime = /\delta^{2}$ et $(x) = Ae^{-x/\delta} +$
$+_{x/\delta} \frac{\psi^{\prime}}{oî} \frac{\psi}{po} \frac{\psi}{le}$

$e$ : l'onde est évanescente, son amplitude décroît (ou cr t) ex nentiel ment; il n'y a pas
$\frac{B}{pr}$
opagation.
— $K = 0$ : $\prime = 0$ donne affine, non bornée sauf si elle est constante; il n'y a pas davantage
$\frac{\psi^{\prime}}{on} \frac{\psi}{ré}$
propagati . Cas dégéné à écarter.
$\sqrt{2mK}$
— $K > 0$ : en posant $k = > 0$, l'équation devient $\psi^{\prime\prime} + k^{2}\psi = 0$, d'où la solution générale
$\hslash$

$\sqrt{2m(E - V_{0})}$
$\psi(x) = Ae^{ikx} + B e^{-ikx}, k =$
$\frac{\hslash}{) -i(kx+\omega t)}$

et $(x,t) = Ae^{i(kx-\omega t} + e$ : superposition de deux ondes planes progressives d'ampli-
$\frac{\Psi}{de} \frac{B}{ea}$
tu constante, se propag nt dans les sens $+x$ et $-x$. Il y a propagation sans atténuation.

Condition cherchée : , c'est-à-dire une énergie cinétique $K = E-V_{0}$ strictement positive.
$\frac{E > V_{0}}{est 2\pi/k-}$
Longueur d'onde. $\psi$ périodique en $x$ :

$\lambda = \frac{2\pi}{k} = \sqrt{\surd}_{\frac{2\pi}{2mK}}\hslash = \frac{h}{2m(E - V_{0})}$

Impulsion. Pour un seul sens de propagation, par exemple $B = 0$ (onde progressive vers les $x$
croissants), la relation de de Broglie (1) donne

$\sqrt{2mK}$
$p = \frac{h}{\lambda} = \hslash k = =\Rightarrow K = \frac{p^{2}}{2m}$

Comparaison au cas classique. La relation $K = p^{2}/2m$ est exactement celle de la mécanique
classique non relativiste. La description ondulatoire ne modifie donc pas le lien entre impulsion et

énergie cinétique; ce qu'elle change est le statut de $p$ : ce n'est plus $m\vec{v}$ le long d'une trajectoire,
mais la grandeur associée à la périodicité spatiale de l'onde par $p = h/\lambda$. $\square$

$Re(\psi)\lambda = 2\pi/k Re(\psi)$

$x x$
$\delta$

$E > V_{0}$ **: propagation sans atténuation** $E < V_{0}$ **: onde évanescente**

**Figure 5** – Les deux régimes selon le signe de $K = E -V_{0}$. À gauche, $k$ réel : sinusoïde d'amplitude
constante, de période sp . À droite, $k$ imaginaire pur : décroissance exponentielle de longueur
$\frac{atiale \lambda}{2m\vert K\vert}$
caractéristique $\delta = \hslash/\surd$ , sans propagation.

**Commentaire du correcteur.** La question est courte mais comporte quatre demandes enchaînées; la dernière (« est-ce la même relation qu'en physique classique? ») est une question de
discussion, et une réponse en un mot (« oui ») est trop peu : il faut dire ce qui est identique (la
relation $K = p^{2}/2m$) et ce qui ne l'est pas (le sens physique de $p$, désormais lié à $\lambda$ et non à une trajectoire). Piège principal : oublier de discuter le signe de $E-V_{0}$ et poser d'emblée $k = \surd2m(E - V_{0})/\hslash$
comme s'il était réel — c'est justement la condition demandée. Erreur probable : confondre $\lambda = 2\pi/k$
et $\lambda = 1/k$, ou écrire $\lambda = h/\hslash k$. Point de vigilance : le cas $/= 0$ (deux sens de propagation) ne
$\frac{B}{ca}$
définit pas une impulsion unique; l'énoncé précise « dans le s d'un sens unique de propagation »
précisément pour lever cette ambiguïté, et il faut le reprendre.

III.B — Ondes stationnaires et états liés

Question 15

**Stratégie.** Il ne s'agit pas de calculer mais de comparer deux conditions aux limites. J'écris
explicitement les deux conditions de quantification, je les mets sous une forme comparable (nombre
de longueurs d'onde tenant sur la longueur disponible), puis je conclus en distinguant la nature
physique de la contrainte : refermeture de l'onde sur elle-même d'un côté, annulation aux bords de
l'autre.
**Rédaction.** Comparons les deux conditions.

— Condition de Bohr (figure 3). L'onde se propage le long d'une courbe fermée (le cercle de périmètre
$2\pi r_{c}$). La contrainte est que l'onde se retrouve en phase avec elle-même après un tour — sans
quoi elle s'annulerait par interférence destructive. Elle s'écrit

$2\pi r_{c} = n\lambda, n \in \mathbb{N}^{\ast} :$

le périmètre contient un nombre entier de longueurs d'onde. Aucun point du cercle n'est imposé
comme nœud; il s'agit d'une condition de périodicité.

— Condition de la figure 4. L'onde est confinée sur un segment de longueur $\ell$, avec la contrainte
$\frac{\Psi}{d'}(0,t) = \frac{\Psi}{e s}(\ell,t) = 0$ : les deux extrémités sont des nœuds imposés. Deux nœuds consécutifs
une ond tationnaire étant distants de $\lambda/2$, et l'onde présentant $n - 1$ nœuds intermédiaires
(soit $n$ intervalles), il vient
$\ell = n \frac{\lambda}{2}, n \in \mathbb{N}^{\ast} :$

le segment contient un nombre entier de demi-longueurs d'onde. C'est une condition d'annulation
aux bords.

Conclusion. Les deux conditions ne sont pas identiques.

$2\pi r_{c} = n\lambda$ (Bohr, périodicité) contre $\ell = n\frac{\lambda}{2}$ (bords fixes).

Si l'on « déroule » le cercle de Bohr en un segment de longueur $\ell = 2\pi r_{c}$, sa condition s'écrit
$\ell = n\lambda = 2n\cdot \frac{\lambda}{2}$ : elle ne retient qu'un nombre pair de demi-longueurs d'onde, alors que la figure 4 les
autorise toutes. La condition de Bohr est donc plus restrictive, et surtout de nature différente : elle
traduit l'uniformité de l'onde sur une boucle fermée (la fonction d'onde doit être univaluée), tandis
que la figure 4 traduit un confinement par des parois qui annulent la fonction d'onde. $\square$

$rc$
$x$
$O 0 \ell$

$\lambda/2$

condition de Bohr condition de la figure 4
$2\pi r_{c} = n\lambda$ (ici $n = 5$) $\ell = n\lambda/2$ (ici $n = 4$)
**périodicité, pas de nœud imposé nœuds imposés aux deux bords**

**Figure 6** – Les deux quantifications comparées. À gauche, l'onde se referme sur elle-même après un
tour; à droite, elle s'annule aux deux extrémités. Les points marqués sur le segment sont les $n + 1$
nœuds (extrémités comprises).

**Commentaire du correcteur.** Question sans calcul, donc rapide, mais où la réponse « oui,
c'est la même chose : dans les deux cas il y a un nombre entier de longueurs d'onde » est fausse —
d'un facteur $2$ exactement. Le point de vigilance est le lien entre nombre de nœuds et nombre de
demi-longueurs d'onde : l'énoncé précise que l'onde s'annule $n-1$ fois entre les extrémités, soit $n+1$
nœuds en tout, ce qui découpe le segment en $n$ intervalles de longueur $\lambda/2$. Compter les nœuds au
lieu des intervalles conduit à $\ell = (n + 1)\lambda/2$ et fausse la question 16. Deuxième piège : croire que
la question porte sur les valeurs de $n$ alors qu'elle porte sur la nature de la condition. Une bonne
réponse nomme les deux mécanismes (périodicité sur une boucle fermée contre annulation sur des
bords); c'est ce qui distingue une copie qui a compris d'une copie qui a mémorisé.

**Question 16**

**Stratégie.** Deux voies mènent au résultat : partir de la question 14 (forme générale de avec
$\frac{\psi}{\lambda}$
$V_{0} = 0$) et imposer les conditions aux limites, ou combiner directement $\lambda = h/p$, $\ell = n /2$ et
$E = p^{2}/2m$. La première est la plus sûre car elle démontre la quantification au lieu de la présupposer;
je la rédige, et je vérifie par la seconde.
**Rédaction.** Ici $V (x) = 0$ sur $[0,\ell]$ et l'on cherche un état lié, donc $E > 0$ (un état d'énergie
$E \leqslant 0$ conduirait, d'après la question 14, à des exponentielles réelles qui ne peuvent s'annuler en
deux points distincts : il faut le vérifier avant de poser $k$ réel). D'après la question 14 avec $V_{0} = 0$,
$\sqrt{2mE}$
$\psi(x) = Ae^{ikx} + B e^{-ikx}, k = > 0,$
$\hslash$

que l'on réécrit $(x) = C sin(kx) + D cos(kx)$.
$\frac{\psi}{au}$
Conditions x limites. $\psi(0) = 0$ impose $\frac{D}{on}= 0$, d'où $(x) = \frac{C}{qu}sin(kx)$. Puis $(\ell) = 0$ impose
$\frac{\psi}{de} \frac{\psi}{au}$
$C sin(k\ell) = 0$. La solution $C = 0$ donnant la f ction d'on identi ement nulle ( cune particule,

à exclure), il reste
$sin(k\ell) = 0 \Leftarrow\Rightarrow k\ell = n\pi, n \in \mathbb{N}^{\ast}$

( $n = 0$ redonnant $\psi \equiv 0$, et $n < 0$ la même solution au signe près).
Énergie. De $k = n\pi/\ell$ et $E = \frac{\hslash^{2}k^{2}}{2m}$ avec $\hslash = h/2\pi$ :

$E_{n} = \frac{\hslash^{2}}{2m} \cdot \frac{n^{2}\pi^{2}}{\ell^{2}} = \frac{h^{2}}{8\pi^{2}m} \cdot \frac{n^{2}\pi^{2}}{\ell^{2}},$

$E_{n} = \frac{n^{2}h^{2}}{8m\ell^{2}}, n \in \mathbb{N}^{\ast}.$

Vérification par la question 15. $\ell = n\lambda/2$ donne $\lambda = 2\ell/n$, donc $p = h/\lambda = nh/2\ell$ et $E =$
$p^{2}/2m = n^{2}h^{2}/8m\ell^{2}$ : même résultat. $\square$

$E$
$E_{4} = 4^{2}E_{1}$

$\psi \infty$
$3 \rightarrow+V E_{3} = 3^{2}E_{1}$

$\infty \psi_{2}$
$\rightarrow+V \psi_{1} E_{2} = 2^{2}E_{1}$

$E_{1} = 1^{2}E_{1}$

$0 V = 0 \ell$

**Figure 7** – Puits de potentiel infini de largeur $\ell$ : niveaux $E_{n} = n^{2}h^{2}/8m\ell^{2}$ (en pointillés, échelle
respectée) et fonctions d'onde stationnaires associées, tracées à partir de leur niveau. L'écart entre
niveaux croît avec $n$, contrairement au cas de l'atome d'hydrogène.

**Commentaire du correcteur.** L'énoncé demande $E_{n}$ en fonction de $n$, $\ell$, $m$ et $h$ : rendre
une réponse en $\hslash$ n'est pas répondre à la question posée, et la conversion $\hslash = h/2\pi$ fait apparaître
le $8$ caractéristique. C'est l'erreur la plus fréquente sur cette formule, avec l'oubli du carré sur $n$.
Deuxième point de vigilance : justifier l'élimination de la solution triviale $\equiv 0$; sans elle, on
$\frac{\psi}{\lambda/}$
n'obtient aucune quantification. Piège de fond : utiliser directement $\ell = n 2$ sans repasser par
l'équation de Schrödinger, alors que l'énoncé dit explicitement « déduire de l'équation (4) ». La voie
« de Broglie » est excellente comme vérification — et je l'utilise à ce titre — mais elle ne démontre
pas, elle suppose la condition d'onde stationnaire. Enfin, remarquer que $E_{1} > 0$ : une particule
confinée ne peut avoir une énergie nulle. Cette « énergie de point zéro » est le point de départ
physique de la question 17.

**Question 17**

**Stratégie.** L'écart entre les deux premiers niveaux se calcule à partir de la question 16, et l'on
inverse la relation pour obtenir $\ell$. La donnée numérique ( $30$ MeV) est colossale à l'échelle atomique :
le commentaire doit comparer la longueur obtenue aux échelles connues et identifier l'interaction
capable d'un tel confinement.

**Rédaction.** D'après la question 16 appliquée au neutron ( $m = m_{n}$) :

$\Delta E = E_{2} - E_{1} = \frac{(2^{2} - 1^{2})h^{2}}{8m_{n}\ell^{2}} = \frac{3h^{2}}{8m_{n}\ell^{2}} =\Rightarrow \ell = h \frac{3}{8m_{n} \Delta E}$
$\surd$

Application numérique, avec $\Delta E = 30$ MeV $= 3,0 \times 10^{7} \times 1,6 \times 10^{-19} = 4,8 \times 10^{-12}$ J :

$-_{34}\surd -_{34}\surd -_{34} 1_{8}$
$\ell = 6,6\times10 \frac{3}{8 \times 1,7 \times 10^{-27} \times 4,8 \times 10^{-12}} = 6,6\times10 \frac{3}{6,5 \times 10^{-38}} = 6,6\times10 \times6,8\times10 ,$

$\ell \simeq 4,5 \times 10^{-15}$ m $\simeq 4,5$ fm

Commentaire physique. Quelques femtomètres : c'est précisément l'ordre de grandeur du rayon
d'un noyau atomique (de $\sim 1,5$ fm pour les plus légers à $\sim 7$ fm pour les plus lourds), soit quatre
ordres de grandeur au-dessous du rayon de Bohr trouvé en question 12 ( $5 \times 10^{-11}$ m, soit $1,1 \times 10^{4}$
fois plus grand). La situation décrite est donc celle d'un **nucléon confiné à l'intérieur d'un**
**noyau**, et non d'une particule dans un atome. L'échelle d'énergie le confirme : les niveaux nucléaires
sont séparés de quelques MeV à quelques dizaines de MeV, alors que le même modèle appliqué à
un électron confiné sur $5 \times 10^{-11}$ m (question 12) donnerait $\Delta E = 3h^{2}/(8m_{e}\ell^{2}) \simeq 4 \times 10^{2}$ eV. Le
rapport des deux, environ $10^{5}$, se retrouve bien sur la formule $\Delta E \propto 1/(m\ell^{2})$ :

$\frac{\Delta E_{noyau}}{\Delta E_{atome}} = \frac{m_{e}}{m_{n}} \bigl(\frac{\ell_{atome}}{\ell_{noyau}}\bigr)^{2} \simeq \frac{1}{1,9 \times 10^{3}} \times \bigl(1,1 \times 10^{4}\bigr)^{2} \simeq 7 \times 10^{4}.$

Le gain considérable dû au confinement ( $\ell$ divisé par $10^{4}$, donc $\ell^{2}$ par $10^{8}$) l'emporte largement sur
la pénalité due à la masse du nucléon, mille fois plus grande que celle de l'électron.
Quant à la nature de l'interaction qui confine le neutron : ce ne peut être ni l'interaction électromagnétique (le neutron est électriquement neutre), ni la gravitation (dont l'intensité entre deux
nucléons est inférieure de plus de trente ordres de grandeur). C'est l' **interaction forte** (nucléaire),
attractive, de très courte portée ( $\sim 1$ fm), qui lie les nucléons entre eux : sa portée finie est précisément ce que modélise, très grossièrement, le puits de largeur $\ell$ de la figure 4. $\square$

**Commentaire du correcteur.** L'application numérique est le point délicat : il faut convertir
les MeV en joules (facteur $1,6 \times 10^{-13}$ pour un MeV) et ne pas oublier le facteur $3 = 2^{2} - 1^{2}$. Une
erreur sur ce $3$ change $\ell$ d'un facteur $1,7$ seulement et ne se voit pas à l'ordre de grandeur : c'est
une erreur « silencieuse », donc d'autant plus à surveiller. Erreur probable plus grave : utiliser $m_{e}$
au lieu de $m_{n}$ — l'énoncé fournit les deux masses précisément pour tester ce point, et le résultat
serait alors $\simeq 190$ fm, valeur sans signification. Point de vigilance sur le commentaire : l'énoncé
demande trois choses (la dimension, la situation physique, la nature de l'interaction); une copie qui
donne le nombre sans nommer le noyau et l'interaction forte laisse les deux tiers des points. Enfin,
il faut rester modeste sur le modèle : un puits unidimensionnel à parois infinies est une caricature
d'un noyau tridimensionnel à parois finies, et l'accord en ordre de grandeur est tout ce qu'on peut
en attendre.

**III.C — Ondes progressives et diffraction**

**Question 18**

**Stratégie.** La question est double. Pour la première partie, je cherche l'effet d'une charge accumulée sur le paramètre de contrôle de l'expérience, qui est l'énergie des électrons donc leur longueur
d'onde. Pour la seconde, l'argument décisif est énergétique : je compare l'énergie cinétique d'arrivée
sur le cristal selon le potentiel auquel il est porté.
**Rédaction.**

(a) Pourquoi la charge du cristal n'est-elle pas souhaitable? Un cristal isolé accumule les électrons
incidents et se charge négativement. Cette charge crée dans l'espace situé entre les grilles AB et
le cristal un champ électrostatique qui n'existait pas dans le dispositif idéal (l'énoncé postule au
contraire que « entre les grilles AB et le cristal, les électrons ne subissent aucune interaction »). Les
conséquences sont rédhibitoires :
— les électrons sont freinés avant d'atteindre le cristal; leur impulsion $p$ à l'impact n'est plus
$\surd$
$2m_{e}eV_{A}$, et donc leur longueur d'onde $\lambda = h/p$ n'est plus celle qu'on croit imposer par $V_{A}$. Le
paramètre de contrôle de l'expérience est perdu;

— cette charge croît au cours du temps : l'expérience n'est plus reproductible, la longueur d'onde
dérive pendant la mesure et, à terme, les électrons sont totalement repoussés;

— le champ créé n'étant pas uniforme, il dévie de surcroît le faisceau, ce qui fausse l'angle $\theta$, lui
aussi supposé fixé.
2B2r)e.f, la charge détruit l'étalonnage $\lambda \leftrightarrow V_{A}$ sur lequel repose toute l'exploitation (questions 19 à

(b) À quoi relier le cristal? **Aux électrodes A et B**, et non à la masse. L'argument est
énergétique. Un électron quitte K (au potentiel nul) avec une vitesse négligeable; entre deux points
de potentiels $V_{1}$ et $V_{2}$, le théorème de l'énergie cinétique donne $\Delta E_{c} = (-e)(V_{1} - V_{2})$.
— Cristal relié aux électrodes A et B (potentiel $V_{A}$) : l'espace entre B et le cristal est équipotentiel,
le champ y est nul, les électrons n'y subissent aucune force — c'est exactement l'hypothèse de
l'énoncé — et ils arrivent avec l'énergie cinétique $eV_{A}$ acquise entre K et A.

— Cristal relié à la masse (potentiel nul, celui de K) : l'électron, parti du potentiel $0$ avec une
vitesse négligeable, arriverait sur un point de potentiel $0$; le travail total de la force électrique
sur le trajet complet serait nul et son énergie cinétique d'arrivée serait nulle. En pratique il serait
accéléré entre K et A, puis intégralement freiné entre B et le cristal, et rebrousserait chemin avant
de l'atteindre. Aucune diffraction ne serait observée.
Il faut relier le cristal aux électrodes A et B, pour maintenir $V_{cristal} = V_{A}.$
$\square$

$E_{p} = -eV (x)$

$E$ tot $= 0 Ec = 0$ !
$x$

cristal à la masse
$Ec = eVA$

$Ep = -eVA$ (cristal relié à A et B)

K A B cristal

**Figure 8** – Énergie potentielle $E_{p} = -eV (x)$ d'un électron le long de son trajet. Trait plein : le
cristal est porté au potentiel $V_{A}$, l'électron conserve son énergie cinétique $eV_{A}$ jusqu'à l'impact. Trait
pointillé : le cristal est à la masse, l'électron restitue toute son énergie cinétique avant d'arriver et
n'atteint jamais la cible.

**Commentaire du correcteur.** Cette question est un test de raisonnement physique, pas de
calcul, et c'est là qu'elle est difficile : la réponse spontanée est « il faut relier à la masse pour
évacuer les charges », qui est exactement l'inverse de la bonne réponse. Le mot « masse » évoque la
sécurité électrique; ici, la contrainte est ailleurs : il faut à la fois évacuer les électrons et préserver
l'équipotentialité de la zone de vol. Point de vigilance : le raisonnement énergétique doit être mené

sppureorrdbleuab,trlcea'ejdseatt-nàcso-dmlairppelerletamKrieèl $\rightarrow$ raeticporanirsettianeltr;:erpaa $V$ irsloenertnde $\lambda$ er,«sqeuruéilpeeumstlselineotncsœdueursrKédlee $\rightarrow$ clt'reAoxnpnséer»piesenarcmnes.edtEipnreafisnced, eoqnutripaeensucthtreénreo.ltlEeemrrrqeeunuetr

$A$
relier le cristal aux grilles n'empêche pas le courant de s'écouler : les électrons captés repartent par
le fil vers le générateur, exactement comme dans une diode à vide.

**Question 19**

**Stratégie.** Le mouvement entre K et A est celui d'une charge dans un champ électrostatique :
le théorème de l'énergie cinétique suffit, et évite toute intégration du mouvement. J'en tire $p$, puis $E$
en précisant la convention d'origine des énergies potentielles, sans quoi la valeur de $E$ est ambiguë.
**Rédaction.** Entre K (potentiel $0$, vitesse négligeable) et A (potentiel $V_{A}$), l'électron n'est soumis
qu'à la force électrique. Le théorème de l'énergie cinétique s'écrit

$\frac{1}{2}m_{e}v_{A}^{2} - 0 = W_{K\rightarrow A} = (-e)\bigl(V_{K} - V_{A}\bigr) = (-e)(0 - V_{A}) = eV_{A}.$

(L'accélération effective impose $V_{A} > 0$, ce que la figure 5 confirme.) L'énergie cinétique acquise est
donc $K = eV_{A}$, et comme $K = p^{2}/2m_{e}$ (question 14) :

$\sqrt{2m_{e} eV_{A}}$
$p =$

Au-delà de A, la région est équipotentielle (question 18) : l'électron n'y subit plus aucune force, son
impulsion reste $p$ jusqu'au cristal. En prenant l'origine des énergies potentielles dans cette région
de vo $=$ l li $\psi$ bre $ex$— $p\bigl[$ c$-$' $e_{\frac{i}{\hslash}}$ st $($- $p$ à $x$-d$-$ ir $E$ e $tV)\bigr](x$ d$)$'u $=$ ne $V_{0}$ on $=$ de $0$ paulanseenlsibdree l—a pla'értnieergIIieI.Ad,e clhaopixarctoichuélreenst'yavreécdul'iétcràitsuorne
$\frac{\Psi}{én}^{inc} 0$
ergie cinétique :
$E = \frac{p^{2}}{2m_{e}} = eV_{A}$

$\square$
$\sqrt{V} 1_{/2}$
**Remarque.** Numériquement, pour le maximum principal de la figure 7, qui se lit en $\simeq 8,0 V$ ,
soit $V_{A} \simeq 64$ V : $E \simeq 64$ eV et

$\lambda = \frac{h}{p} = \surd_{\frac{h}{2m_{e} eV_{A}}} \simeq \frac{6,6 \times 10^{-34}}{5,4 \times 10^{-25} \times 8,0} \simeq 1,5 \times 10^{-10}$ m$.$

On retrouve une longueur d'onde de l'ordre de l'ångström, comparable aux distances interatomiques :
c'est tout l'intérêt d'utiliser des électrons de quelques dizaines d'eV pour sonder un cristal. (Cette
valeur est lue sur la figure 7 et non récitée : elle sert de contrôle d'ordre de grandeur, pas de donnée
de calcul.)

**Commentaire du correcteur.** La difficulté est de signe et de convention. Sur le signe : la
charge de l'électron est $-e$ avec $e > 0$, donc le travail vaut $(-e)(V_{K} - V_{A}) = +eV_{A}$ ; l'erreur
classique est d'obtenir une énergie négative, puis de la « corriger » en valeur absolue sans le dire.
Sur la convention : l'énoncé demande $E$ sans préciser l'origine des énergies potentielles; il faut donc
l'annoncer. Si l'on prenait l'origine en K, l'énergie potentielle dans la zone de vol vaudrait $-eV_{A}$ et
l'on trouverait $E_{totale} = 0$, ce qui est correct mais incompatible avec l'écriture de $\Psi_{inc}$ proposée par
l'énoncé, où $E$ est manifestement l'énergie cinétique de l'onde plane libre. Annoncer sa convention
en une phrase suffit à lever toute ambiguïté; ne pas l'annoncer est le vrai risque. Point de vigilance :
ne pas confondre $V_{A}$ (un potentiel, en volts) et $V (x)$ (une énergie potentielle, en joules) — l'énoncé
emploie hélas la même lettre pour les deux, et c'est une source d'erreur qu'il faut neutraliser en le
signalant.

**Question 20**

**Stratégie.** La dimension de $J\vec$ se déduit de celle de $\Psi$ (question 13); son interprétation s'obtient
en reconnaissant la structure « densité $\times$ vitesse », universelle pour un vecteur densité de courant.
L'identification à $\Phi_{0}$ est alors immédiate. La dernière sous-question porte sur l'invariance de jauge
globale de la fonction d'onde.
**Rédaction.**
(a) Dimension. D'après la question 13, $[\vert\Psi\vert^{2}] = L^{-3}$, et $[\vec{p}/m_{e}] = \vec{[v}] = LT^{-1}$. Donc

$[J\vec] = L^{-3} \times LT^{-1} = L^{-2}T^{-1}$

soit des $m^{-2} \cdot s^{-1}$ en unités SI.
dpeanrts(iibct)uélIevnso.tleuLrmperifléqtuuaxetido(dnee. $J\vec J$ p $\vec$ àro $=$ tbraa $\vert$ bv $\Psi$ eil $\vert$ r $i^{2}$ st $\vec{v}$ éuandeelaspursrétfsraeucncectued,roenounde'uddneonnvocemcltebeurneromddebenrpesaitdréteicdpuealrectsoi)cuuprlaaensrtllaa: tpvrriatovedesusrseitadndte'upcnaeesr

unité de temps :

$\Vert J\vec\Vert$ = nombre d'électrons traversant l'unité de surface par unité de temps
(densité de courant de particules).

$\psi$ n $o_{0}$ mr(ébcer)le)E,dxe'pétrleelecsstcriooounnrsdaeennt $\psi$ v $e^{0}$ os.ytPésdoiu«rrigplé'aorsneudlnoeniitné $+$ cdi $x$ deedsneetcent $i^{\frac{\Psi}{or}}$ o $n^{i}m^{nc}$ de $=$ r $J$ oi $\psi$ t $=e^{0} e$ e $\psi xt_{0}^{2}p$ p $p\bigl[$ a$/-$ r $m^{\frac{i}{\hslash}}u_{e}($ n. $p$ i $x$ tOé$-$ rdle $E$'étn $t$ e$)$ om $\bigr]$ n,pcoésnd»aé: $\vert^{\frac{\Psi}{fin}}$ c$'^{i}$ i $e^{n}$ t $s^{c}$ t $\vert\Phi^{2}e_{0}=$ xcao $\psi$ cm $t^{2 0}$ em(maeevnelect

$J$. Donc $\Phi_{0} = \psi_{0}^{2}p/m_{e}$, soit

$\psi_{0} = \surd\frac{m_{e}\Phi_{0}}{p} = \bigl(\frac{m_{e}\Phi_{0}}{2m_{e} eV_{A}}^{2 2}\bigr)^{1/4}$

en utilisant $p =$ (question 19). On vérifie l'homogénéité : $[m_{e}\Phi_{0}/p] = \frac{M \cdot L^{-2}T^{-1}}{M LT^{-1}} = L$ ,
$\sqrt{2m_{e}eV_{A}} -_{3}$

et $\psi_{0}$ est bien en $L^{-3/2}$.
(d) Perte de généralité? Non. Si $\frac{\psi}{ar}_{0} = \vert\psi_{0}\vert e_{2}^{i\varphi}$ est complexe, le facteur $e^{i\varphi}$ est un facteur de phase
gdleobparlo,bcaobnislittaén,tcoenur $x$ anett $J\vec$ e,nén $t$ e:riglied)i.spAutarîetmdeen $\vert_{\frac{\Psi}{t d}}\vert$ it,,donect $ed_{i}e_{\varphi}\Psi$ toduétecsrivleesntprleédmicêtmioensétpahty. sCiqhuoeissir(d $\psi$ en $>$ sit $0$ é
$\frac{\Psi}{es} 0$
revient simplement à fixer arbitrairement l'origine d phases, ce qui ne restreint en rien la généralité.
$\square$

**Remarque.** La restriction serait en revanche réelle pour une phase relative : dans la somme de deux
ondes, comme à la question 21, le déphasage entre elles est observable et ne peut être choisi. C'est
toute la différence entre phase globale et phase relative.

**Commentaire du correcteur.** La dimension est le point le plus sûr de la question, à condition
d'avoir traité la question 13 : c'est un exemple typique d'enchaînement où une erreur initiale se
propage. L'interprétation de $J\vec$ ne doit pas être vague : dire « c'est un courant » ne suffit pas, il
faut préciser de quoi (des particules, ou de la probabilité) et par unité de quoi (surface et temps).
L'identification à $\Phi_{0}$ est le point subtil : elle exige d'avoir lu attentivement la définition de $\Phi_{0}$ dans
l'énoncé (« par unité de section droite et par unité de temps »), qui est exactement la dimension
trouvée — l'énoncé a construit la cohérence, il faut la voir. Enfin, la question sur $\psi_{0} > 0$ est une
question de cours déguisée; y répondre « oui, on perd de la généralité » est faux, et y répondre «
non » sans mentionner l'invariance par phase globale ne vaut guère mieux.

**Question 21**

**Stratégie.** C'est un calcul de différence de marche entre deux ondes réfléchies sur deux plans
consécutifs. Tout repose sur une lecture exacte de la figure 6 : il faut identifier laquelle des droites
tracées est le plan réticulaire et laquelle est sa normale, car c'est cela qui décide entre un sinus et
un cosinus. Je lis d'abord la figure, je calcule ensuite $\delta$ par projection sur la normale, puis j'écris la
condition d'accord de phase.
**Rédaction.**
Géométrie : lecture de la figure 6. Trois familles de droites y figurent.
— Les alignements d'atomes : ce sont les droites fines portant les points noirs, fortement inclinées
sur la surface. Ce sont les plans réticulaires, et l'énoncé précise qu'ils sont « équidistants de $a$ ».

— La droite en pointillés, peu inclinée, qui porte les deux angles $\theta/2$ : elle partage en deux parties
égales l'angle $\theta$ entre la direction de retour vers la source ($-\vec{u}$) et le faisceau diffracté. C'est donc
la bissectrice de $(-\vec{u},\vec{u}^{\prime})$.

— Les faisceaux eux-mêmes, en trait gras.
Le point décisif est le suivant : sur la figure, la double flèche qui mesure $a$ est tracée parallèlement
aux pointillés, et les alignements d'atomes leur sont perpendiculaires. La droite en pointillés est donc
la **normale** $\vec{n}$ aux plans réticulaires, et non un plan réticulaire. C'est d'ailleurs ce qu'impose la loi
de la réflexion, que l'énoncé invoque : pour une réflexion spéculaire, c'est la normale au plan qui est
bissectrice de $(-\vec{u},\vec{u}^{\prime})$.

Par conséquent, l'angle d'incidence $i$ mesuré par rapport à la normale vaut

$i = \frac{\theta}{2},$

et l'angle de rasance, entre le rayon et le plan réticulaire, vaut $90^{\circ} - \theta/2$.

Différence de marche. Considérons deux rayons parallèles, l'un réfléchi en $I$ sur un plan, l'autre
en $J$ sur le plan consécutif, $I$ et $J$ étant choisis sur une même normale, de sorte que $I\vec J = a\vec{n}$.
Notons $\vec{u}$ le vecteur unitaire de la direction incidente et $\vec{u}^{\prime}$ celui de la direction diffractée. Le milieu
étant le vide (indice $1$), la différence de marche du rayon passant par $J$ par rapport à celui passant
par $I$ vaut
$\delta = I\vec J \cdot \vec{u} - I\vec J \cdot \vec{u}^{\prime} = a\vec{n} \cdot (\vec{u} - \vec{u}^{\prime}) = a\bigl(cosi - (-cosi)\bigr) = 2acosi,$

puisque la réflexion spéculaire retourne la composante normale ( $\vec{n} \cdot \vec{u} = cosi$ et $\vec{n} \cdot \vec{u}^{\prime} = -cosi$).
Géométriquement, $\delta = HJ + JH^{\prime}$ où $H$ et $H^{\prime}$ sont les projetés orthogonaux de $I$ sur les rayons
incident et diffracté passant par $J$, avec $HJ = JH^{\prime} = acosi$. D'où

$\delta = 2acos\bigl(\frac{\theta}{2}\bigr)$

Condition d'interférence constructive. Les ondes issues de tous les plans (il y en a un très grand
nombre) interfèrent constructivement si et seulement si deux plans consécutifs sont en phase, c'està-dire si la différence de marche vaut un nombre entier de longueurs d'onde; aucun déphasage
supplémentaire n'intervient à la réflexion. Avec $\lambda$ la longueur d'onde de de Broglie du faisceau
électronique et $q$ l'ordre d'interférence :

$2acos\bigl(\frac{\theta}{2}\bigr) = q \lambda, q \in \mathbb{N}^{\ast}$

C'est la relation de Bragg, écrite avec l'angle repéré comme le fait l'énoncé. $\square$

$\vec{n}$
$\theta2 \theta2$

$I$
**plan** $P_{1}$

$a H H^{\prime}$
$acos \theta acos \theta$
$\frac{2 2}{J}$ **plan** $P_{2}$

$P_{3}$

**Figure 9** – Calcul de la différence de marche entre deux plans réticulaires consécutifs. La normale $\vec{n}$
aux plans fait l'angle $\theta/2$ avec chacun des deux faisceaux (angle volontairement exagéré sur le dessin
pour la lisibilité). Les deux rayons sont en phase sur le front d'onde passant par $H$ et le redeviennent
après $H^{\prime}$ ; le rayon réfléchi en $J$ parcourt en plus $HJ + JH^{\prime} = 2acos(\theta/2)$.

**Commentaire du correcteur.** Le piège numéro un est l'angle, et il est redoutable parce que les
deux réponses concurrentes se ressemblent. La formule de Bragg apprise en cours s'écrit $2dsin\alpha = q\lambda$
avec $\alpha$ rasant (angle entre le rayon et le plan); appliquée machinalement en posant $\alpha = \theta/2$, elle
donne $2asin(\theta/2)$ — et c'est faux ici. La figure 6 tranche : la double flèche qui mesure $a$ est parallèle
à la droite en pointillés, et les alignements d'atomes lui sont perpendiculaires. Les pointillés sont
donc la normale, l'angle $\theta/2$ est l'angle d'incidence par rapport à la normale, et $\delta = 2acos(\theta/2)$.
Deux contrôles indépendants confirment cette lecture : d'une part la loi de la réflexion, invoquée par
l'énoncé, fait de la normale — et non du plan — la bissectrice de $(-\vec{u},\vec{u}^{\prime})$; d'autre part le résultat
numérique de la question 22, $a \simeq 2 \times 10^{-10}$ m avec le cosinus contre $4 \times 10^{-10}$ m avec le sinus, or
cette seconde valeur dépasse le paramètre de maille du nickel ( $0,35$ nm) et ne peut donc pas être
une distance entre plans d'atomes. Ne pas se contenter d'invoquer « la formule de Bragg du cours
» : il faut établir $\delta$ par une figure et une projection. Deuxième point de vigilance : justifier que
la condition sur deux plans consécutifs suffit — c'est parce que les plans sont équidistants que le
déphasage s'accumule linéairement, et la situation est celle d'un réseau à un grand nombre de traits,
dont les maxima sont donnés par la même condition mais sont d'autant plus fins que le nombre de
plans est grand. Troisième : préciser $q$ entier non nul (l'ordre $q = 0$ correspondrait à $\lambda$ infinie). Enfin,
ne pas confondre $\lambda$ (onde de matière, notation de l'énoncé) et $\lambda_{0}$ : c'est ici la longueur d'onde des
électrons.

**Question 22**

**Stratégie.** L $\surd$ a uestion demande d'abord de justifier un choix d'axe : $\surd$ j montre que l'ordre $q$ est
$\frac{q}{V\surd} \frac{e}{V}$
proportionnel à , qui rend les maxima équidistants sur un axe en . La mesure exploitable
$\frac{ce}{V}$
est alors l'écart $\Delta$ entre maxima consécutifs, qui correspond à $\Delta q = 1$; j'en tire $a$, puis je
commente la valeur obtenue et les limites du modèle.
**Rédaction.**
$\sqrt{V}$
(a) Pourquoi abscisse? D'après la question 19, l'électron accéléré sous la tension $V$ a
$\surd\frac{en}{2m_{e}eV}$
l'impulsion $p =$ , donc la longueur d'onde

$\lambda = \frac{h}{p} = \surd_{\frac{h}{2m_{e}eV}} \propto \surd_{\frac{1}{V}}.$

En reportant dans la relation de Bragg (question 21), l'ordre d'interférence observé à angle $\theta$ fixé

vaut
$\sqrt{V}\surd$
$q = \frac{2acos(\theta/2)}{\lambda} = \frac{2acos(\theta/2) 2m_{e}e}{h} .$

$\sqrt{V}$
$q$ est proportionnel à $.$

Les maxima d'i $\surd$ ntensité correspondant aux valeurs entières $\surd$ d , ils sont donc équidistants sur un
$\frac{e q}{V}$
axe gradué en $V$ — et seulement sur un tel axe. Porter en abscisse rend la périodicité du
phénomène immédiatement visible et directement mesurable; c'est exactement ce que montre la
figure 7.
(b) Estimation de $a$. Sur la figure 7, les maxima successifs se lisent approximativement en
$\sqrt{V} 1_{/2}$
$\simeq 8,0 ; 11,4 ; 14,7 ; 18,2 ; 21,2 ; 24,3 ($ en $V ),$

soit un écart moyen entre maxima consécutifs
$\sqrt{V} 1_{/2}$
$\Delta = \frac{24,3 - 8,0}{5} \simeq 3,3 V .$

Deux maxima consécutifs correspondent à $\Delta q = 1$, d'où
$\sqrt{V}$
$1 = \frac{2acos(\theta/2) 2m_{e}e}{h} \Delta\sqrt{V}=\Rightarrow a = \frac{h}{2cos(\theta/2) \Delta}\sqrt{2m_{e}e} \surd$

Application numérique avec $\theta = 50^{\circ}$, donc $cos(\theta/2) = cos(25^{\circ}) = 0,91$, et
$\sqrt{2m_{e}e} \sqrt{29 \times 10^{-50}}_{-31 -19} -_{25}$
$= 2 \times 9,1 \times 10 \times 1,6 \times 10 = \surd \simeq 5,4 \times 10$ (SI) $:$

$a \simeq \frac{6,6 \times 10^{-34}}{2 \times 0,91 \times 5,4 \times 10^{-25} \times 3,3} \simeq \frac{6,6 \times 10^{-34}}{3,2 \times 10^{-24}} \simeq 2 \times 10^{-10}$ m$.$

$a \simeq 2 \times 10^{-10}$ m $= 0,2$ nm

**maxima** $\surd$ **l (figure 7)**
$25 p_{ente} \Delta \frac{us}{V}_{\simeq 3,3}$

$2$) $o_{rdonnée}$ **à** $l_{'origine} n_{ulle}$
$/_{1} 20$
( $V$
$15$
ul
$V 10$
$\surd$
$5$

$0$
$0 1 2 3 4 5 6$
rang $j$ du maximum (1 = le plus à gauche)

**Figure 10** – Exploitation de la figure 7 $\surd$. s abscisses des maxima sont bien alignées en fonction
$\frac{Le}{V}$
de leur r $\surd$ a — c'est ce que prédit $q \propto$ — mais la droite ne passe pas par l'origine. Seule sa
$\frac{ng}{V}$
pente $\Delta$ est donc exploitable pour obtenir $a$; l'ordonnée à l'origine non nulle signale une limite
du modèle (voir ci-dessous).

(c) Commentaire. Deux dixièmes de nanomètre, soit environ $2$ Å : c'est exactement l'ordre de
grandeur attendu pour une distance entre plans d'atomes dans un métal — le paramètre de maille du
nickel vaut $0,35$ nm, et les distances entre plans denses en sont une fraction. La valeur est également
compatible avec le rayon de Bohr trouvé en question 12 ( $0,05$ nm) : les atomes d'un solide sont
au contact, et leur encombrement est de quelques rayons atomiques. Le résultat est doublement
significatif :

— il confirme que des électrons de quelques dizaines d'eV ont une longueur d'onde de de Broglie de
l'ordre de l'ångström, donc comparable au pas du réseau : c'est la condition pour observer de la
diffraction, et c'est ce qui rend l'expérience possible;

— il valide quantitativement l'hypothès $\surd$ e dulatoire elle-même : une particule classique ne produi-
$\frac{on}{V}$
rait aucun maximum périodique en .
Une réserve honnête $\surd$ doit être formulée : les positions absolues des maxima ne sont pas des multiples
entiers exacts de $\Delta V$ ( $8,0/3,3 \simeq 2,4$ et non $2$ ou $3$). Le modèle est donc incomplet — en toute
rigueur, la longueur d'onde des électrons à l'intérieur du cristal diffère de celle mesurée à l'extérieur,
le potentiel moyen y étant plus bas; c'est un effet de « réfraction » de l'onde de matière, hors du
cadre du sujet. C'est précisément pour cela que j'exploite l'écart entre maxima consécutifs, qui en
est indépendant, et non leur position absolue. $\square$

**Commentaire du correcteur.** La question est la plus exigeante de la partie III.C car elle
demande une exploitation de document, exercice où l'on perd du temps si l'on ne sait pas quoi
mesurer. Le réflexe payant : identifier la grandeur invariante par erreur de lecture systématique,
ici l'écart entre maxima. Piège de calcul : reprendre un facteur $2sin(\theta/2)$ au lieu de $2cos(\theta/2)$,
conséquence directe d'une erreur de lecture de la figure 6 en question 21 — et cette fois l'erreur se
voit, puisqu'elle double la valeur de $a$ ( $4 \times 10^{-10}$ m au lieu de $2 \times 10^{-10}$ m) et la rend incompatible
avec le paramètre de maille du nickel. C'est le contrôle de vraisemblance qui sauve la question.
Deuxième piège : l'énoncé demande un seul chiffre significatif, ce qui est un signal; donner $a =$
$2,03\times10^{-10}$ m serait afficher une précision que la lecture graphique n'autorise pas. Point de vigilance
sur le commentaire : dire « c'est petit » ne vaut rien; ce qui compte est la comparaison au pas d'un
réseau cristallin et le constat que $\lambda \sim a$, condition d'observation de la diffraction. Signaler soi-même
la limite du modèle (positions absolues non multiples entiers) est un signe de lucidité, à condition
de ne pas prétendre la lever.

**III.D — Retour sur l'atome d'hydrogène**

**Question 23**

$r$ et **S** $r$ **tr** $+$ **at** $d$ **é** $r$ **g**; **ie** l**.**'iLntaégdreanlseitaénrgaudliaailreesf'ooubrtnieineteennfisonmdm'éannot $n_{\frac{\Psi}{cé}}\vert \vert d^{2}$ osnunrelalecofqacutielluersp $4$ h $\pi$ é.rLiqauecocnosmtapnritsee $\psi$ entrsee

$0$
détermine ensuite par normalisation, à l'aide de l'intégrale $\int_{0}^{\infty} x^{2}e^{-x}dx = 2$ également fournie —
ces données indiquent clairement le chemin attendu. L'interprétation de $R$ se lit sur le maximum de
$\rho$.
ptieenn **R** dta **é** enn **d** te **a** i **c** nd **t** téu **io** g **n** rtae**.** nmtLpa $\vert$ s fe $\vert o_{2}$ tn $d$ c $V$ dteiossnuardnl'gaolnecsdo.e $q^{\frac{\Psi}{La}}$ uil $($ l $\vec{r}$ ep$,$ r $t$ so$)$ pbha $=$ ébriil $f$ qitu $($ é $r$ e$)$ d $ec^{-}$ eo $r^{i\omega}$ r $t^{t}$ erosdpuoovnnenrdealn' $\vert$ ét $\Psi$ lee, $\vert c^{2}$ tdro $=$ onnt $f$ el $($'n $r$ ét$)$ lr $é^{2}$ em $=$ e $r$ nte $\psi t^{0}d^{2}e$ e $r^{-}$ v $+^{2r}o^{/}$ l $d^{R}$ u $r$ m, iesn'odebsét--

$2 \frac{\Psi}{d\varphi}$
$dV = r sin\theta dr d\theta$ :

$d\mathbb{P} = \int_{\theta=0}^{\pi} \int_{\varphi=0}^{2\pi} \psi_{0}^{2}e^{-2r/R} r^{2} sin\theta d\theta d\varphi dr = \psi_{0}^{2} r^{2}e^{-2r/R} \bigl(\int_{0}^{\pi}\int_{0}^{2\pi} sin\theta d\theta d\varphi\bigr)dr,$

$\{ =\}_{4}\{_{\pi} \}$

soit $\rho(r) = 4\pi\psi_{0}^{2}r^{2}e^{-2r/R}$.
Normalisation. L'électron étant quelque part, $\int_{0}^{\infty} \rho(r)dr = 1$. Le changement de variable $x =$

$2r/R$ (donc $r = Rx/2$, $dr = Rdx/2$) donne

$\int_{0}^{\infty} r^{2}e^{-2r/R}dr = \frac{R^{3}}{8} \int_{0}^{\infty} x^{2}e^{-x}dx = \frac{R^{3}}{8} \times 2 = \frac{R^{3}}{4},$

d'où $4\pi\psi_{0}^{2}\frac{R^{3}}{4} = 1$, c'est-à-dire $\psi_{0}^{2} = \frac{1}{\pi R^{3}}$. Par conséquent

$\rho(r) = \frac{4}{R^{3}} r^{2} e^{-2r/R}, r \geqslant 0.$

Étude et tracé. $\rho$ est positive, nulle en $r = 0$, tend vers $0$ en $+\infty$ (l'exponentielle l'emporte sur
le polynôme), et $\bigl( \bigr) \Bigl( \Bigr)$
$\rho^{\prime}(r) = \frac{4}{R^{3}} e^{-2r/R} 2r - \frac{2r^{2}}{R} = \frac{8r}{R^{3}} e^{-2r/R} 1 - \frac{r}{R} ,$

qui est positive sur $]0,R[$ et négative sur $]R,+\infty[$. La densité radiale croît donc jusqu'en $r = R$, où
elle atteint son maximum $\rho(R) = \frac{4}{R}e^{-2} \simeq \frac{0,54}{R}$, puis décroît.

Interprétation géométrique de $R$.

$R$ est la distance électron–noyau la plus probable

c'est-à-dire le rayon de la coquille sphérique où l'on a le plus de chances de trouver l'électron : c'est
le « rayon » de l'atome dans ce modèle. $\square$

$\frac{4}{e^{2}} \simeq 0,54$ **maximum**

$) 0^{,4}$
$r($
$\rho$
$R$
$0,2$

$R1 2 3 4 5$
$r/R$

**Figure 11** – Densité radiale de probabilité $\rho(r) = \frac{4}{R^{3}}r^{2}e^{-2r/R}$. Le produit du facteur géométrique
c $r$ r $=$ ois $R$ san: tl'é $rl^{2}$ ec(tsruornfance'esdtenlai scuorquleilnleo)yeatud(e $\rho($ l $0$ a$)$ d $=$ éc $0$ ro)inssiaàncl'einefixnpio.nentielle de $\vert f\vert^{2}$ crée un maximum en

**Commentaire du correcteur.** Le piège central est l'oubli du facteur $r^{2}$ : la densité radiale $\rho$
ndco'eens $R$ ctl.upLtaesquflaaectdl'eeéunlersci $r$ t $t_{2}$ réovvnioeelnusttmdlieqeuplealus $\vert$ s $f$ up $\vert r^{2}$ fr,aocqbeuaib $4$, $\pi$ lee $r$ ml $l_{2}$ ee,dneetsltsaumcroalqxeuinmilolaeylae:upe,nluces $r$ qo $=$ uni $0$ se.'ésUtlonfiageuncxeo,peptieluruqsiuinlieyélc'arini«tte $\rho$ drep $\propto$ rpé $e$ lt $a^{-}$ a $c^{2}$ t $e^{r}$ i $o^{/}»^{R}$ n.

Deuxième point de vigilance : la normalisation est indispensable pour exprimer $\rho$ « en fonction de
$R$ et $r$ » seuls, comme l'exige l'énoncé; laisser $\psi_{0}$ dans le résultat, c'est ne pas répondre. Le fait que
l'énoncé fournisse à la fois $\int\int sin\theta d\theta d\varphi = 4\pi$ et $\int_{0}^{\infty} x^{2}e^{-x}dx = 2$ est un indice explicite du chemin
attendu. Erreur de calcul probable : oublier le jacobien du changement de variable et obtenir $R^{3}/2$
au lieu de $R^{3}/4$.

**Question 24**

**Stratégie.** La fonction $f$ proposée doit être solution de l'équation de Schrödinger stationnaire
à trois dimensions, avec le potentiel coulombien de la question 6. Je calcule donc $\Delta f$ à l'aide du
laplacien sphérique fourni (les dérivées angulaires sont nulles par symétrie), je reporte, et j'exploite
le fait que l'équation doit être vérifiée pour tout $r > 0$ : les termes en $1/r$ et les termes constants
doivent s'annuler séparément. C'est cette identification qui fixe à la fois $R$ et $E$.

**Rédaction.** L'équation de Schrödinger stationnaire à trois dimensions s'écrit, en généralisant la
question 13,

$-\frac{\hslash^{2}}{2m_{e}}\Delta f(r) + V (r)f(r) = E f(r), V (r) = -\frac{e^{2}}{4\pi\epsilon_{0}r}$ (question 6).

Calcul du laplacien. $f$ ne dépendant ni de $\theta$ ni de $\varphi$, seuls survivent les termes radiaux du laplacien
fourni : $\bigl( 2 \bigr)$
$\Delta f = \frac{1}{r^{2}} \frac{d}{dr} r \frac{df}{dr} .$

Avec $f(r) = \psi_{0}e^{-r/R}$, on a $\frac{df}{dr} = -\frac{f}{R}$, donc $r^{2}\frac{df}{dr} = -\frac{r^{2}}{R}f$ et

$\frac{d}{dr}\bigl(-\frac{r^{2}}{R}f\bigr) = -\frac{2r}{R}f - \frac{r^{2}}{R} \bigl(-\frac{f}{R}\bigr) = \bigl(-\frac{2r}{R} + \frac{r^{2}}{R^{2}}\bigr)f,$

d'où $\bigl( \bigr)$
$\Delta f = \frac{1}{R^{2}} - \frac{2}{Rr} f.$

Report et identification. L'équation devient, après division par $f(r) /= 0$ (l'exponentielle ne s'annule jamais) : $\bigl( \bigr)$
$-\frac{\hslash^{2}}{2m_{e}} \frac{1}{R^{2}} - \frac{2}{Rr} - \frac{e^{2}}{4\pi\epsilon_{0}r} = E,$

soit, en regroupant :

$\bigl(-\frac{\hslash^{2}}{2m_{e}R^{2}} - E\bigr)+\bigl(\frac{\hslash^{2}}{m_{e}R} - \frac{e^{2}}{4\pi\epsilon_{0}}\bigr)\cdot\frac{1}{r} = 0$ pour tout $r > 0.$

$\{ t_{erme}\}_{c}\{_{onstant} \} \{_{coefficie}\}_{n}\{_{t de 1/r} \}$

Les fonctions $r \mapsto 1$ et $r \mapsto 1/r$ étant linéairement indépendantes sur $\mathbb{R}_{+}^{\ast}$ (on peut aussi le voir en
faisant $r \rightarrow +\infty$ puis $r \rightarrow 0^{+}$), les deux parenthèses sont nulles séparément. La seconde donne

$\frac{\hslash^{2}}{m_{e}R} = \frac{e^{2}}{4\pi\epsilon_{0}} =\Rightarrow R = \frac{4\pi\epsilon_{0}\hslash}{m_{e}e^{2}} = \frac{4\pi\epsilon_{0}}{m_{e}e^{2}} \cdot \frac{h^{2}}{4\pi^{2}},$
$2$

$2$
$R = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}}$

et la première donne
$E = -\frac{\hslash^{2}}{2m_{e}R^{2}} = -\frac{h^{2}}{8\pi^{2}m_{e}} \cdot \frac{\pi m_{e}e}{\epsilon^{2}h^{4}},$
$2 2 4$

$0$
$4$
$E = -\frac{m_{e}e}{8\epsilon^{2}h^{2}} = -E_{0}$

$0$

Comparaison au modèle de Bohr. Ces deux expressions sont exactement celles de la question 11
pour $n = 1$ :

$R = r_{c}(1) = r_{c,min} \simeq 5 \times 10^{-11}$ m$, E = E_{c}(1) = -E_{0} \simeq -13$ eV$.$

Le traitement ondulatoire redonne donc, sans aucune hypothèse ad hoc, l'énergie et la longueur caractéristique du niveau fondamental de Bohr. La différence est d'interprétation, et elle est profonde :
chez Bohr, $r_{c}(1)$ est le rayon d'une orbite, parcourue par l'électron qui s'y trouve à chaque instant;
ici, $R$ n'est que la distance la plus probable (question 23), l'électron étant délocalisé sur tout l'espace
avec une probabilité non nulle d'être à n'importe quelle distance. La quantification, postulée par

Bohr, apparaît maintenant comme une conséquence de l'équation d'onde et des conditions imposées
à $f$ (ici, la décroissance à l'infini qui rend $f$ normalisable). $\square$

**Commentaire du correcteur.** C'est le calcul le plus long du sujet, et le mieux balisé (le
laplacien est donné). Trois points décident de la réussite. Premier : ne pas oublier que le potentiel
est celui de la question 6 — l'énoncé ne le rappelle pas, il faut aller le chercher, et c'est le seul
lien entre les parties II et III.D. Deuxième : l'argument d'identification. L'équation doit être vraie
pour tout $r > 0$, donc les coefficients de $1$ et de $1/r$ s'annulent séparément; c'est cette étape, et elle
seule, qui quantifie le problème. Le raccourci tentant est d'écrire l'équation puis de « trouver » $R$
en posant arbitrairement l'un des termes nul, sans justifier : la justification tient en une proposition
(dienmdéapnednédeaenxcpelicliinteémaireen,topuarpla'ésnsaognecéà(«laelnimfoitnec)t,ioilnfdaeustclo'éncsrtiarne.teTsrpohisyisèimquees: $h$ la, $e$ c,o $m$ nverestio $\epsilon$ n » $\hslash$), $\rightarrow$ ave $h$ c,

$e 0$
les facteurs $4\pi^{2}$ qu'elle traîne. Erreur probable de calcul : dans $\frac{d}{dr}(r^{2}f^{\prime})$, oublier le terme $2rf^{\prime}$ issu de
la dérivée de $r^{2}$. Un contrôle : $\Delta f$ doit être homogène à $f/L^{2}$, ce que vérifient bien les deux termes
$1/R^{2}$ et $2/Rr$.

**Question 25**

**Stratégie.** L'énergie potentielle moyenne est la moyenne de $V (r)$ pondérée par la densité radiale de probabilité de la question 23 : c'est une intégrale de la forme $\int r e^{-2r/R}dr$, que l'intégrale
$\int_{0}^{\infty} xe^{-x}dx = 1$ fournie par l'énoncé permet de calculer. L'énergie cinétique moyenne s'en déduit
par différence avec $E$, qui est l'énergie totale (question 24). Le commentaire portera sur la relation
obtenue entre $\langle K\rangle$, $\langle V \rangle$ et $E$.

**Rédaction.**
(a) Énergie potentielle moyenne. Par définition de la densité radiale de probabilité,

$\langle V \rangle = \int_{0}^{\infty} V (r)\rho(r)dr = -\frac{e^{2}}{4\pi\epsilon_{0}} \int_{0}^{\infty} \frac{1}{r} \cdot \frac{4}{R^{3}}r^{2}e^{-2r/R} dr = -\frac{e^{2}}{4\pi\epsilon_{0}} \cdot \frac{4}{R^{3}} \int_{0}^{\infty} r e^{-2r/R}dr.$

L'intégrale converge (l'intégrande est continue sur $]0,+\infty[$, prolongeable par continuité en $0$, et à
décroissance exponentielle en $+\infty$). Avec $x = 2r/R$ :

$\int_{0}^{\infty} r e^{-2r/R}dr = \frac{R^{2}}{4} \int_{0}^{\infty} xe^{-x}dx = \frac{R^{2}}{4} \times 1 = \frac{R^{2}}{4}.$

D'où
$\langle V \rangle = -\frac{e^{2}}{4\pi\epsilon_{0}} \cdot \frac{4}{R^{3}} \cdot \frac{R^{2}}{4} = -\frac{e^{2}}{4\pi\epsilon_{0}R}.$

En reportant $R = \frac{4\pi\epsilon_{0}\hslash}{m_{e}e^{2}}$ (question 24) :
$2$

$4$
$\langle V \rangle = -\frac{e^{2}}{4\pi\epsilon_{0}R} = -\frac{m_{e}e}{4\epsilon^{2}h^{2}} = -2E_{0} \simeq -27$ eV

$0$
(on a utilisé $\frac{e^{2}}{4\pi\epsilon_{0}} = \frac{\hslash^{2}}{m_{e}R}$, d'où $\langle V \rangle = -\frac{\hslash^{2}}{m_{e}R^{2}} = 2E$.)

(b) Énergie cinétique moyenne. L'énergie totale se décompose en énergie cinétique et énergie
potentielle, et cette décomposition vaut aussi en moyenne : $E = \langle K\rangle + \langle V \rangle$. Comme $E = -E_{0}$
(question 24) et $\langle V \rangle = 2E = -2E_{0}$ :

$4$
$\langle K\rangle = E - \langle V \rangle = E - 2E = -E = +E_{0} = \frac{m_{e}e}{8\epsilon^{2}h^{2}} \simeq 13$ eV

$0$

(c) Commentaire. Trois remarques.

(i) Cohérence. $\langle K\rangle > 0$, comme il se doit pour une énergie cinétique, et $\langle V \rangle < 0$ : l'électron est
lié, son énergie totale $E = -E_{0} < 0$ est négative bien que son énergie cinétique moyenne soit
positive.

(ii) Relation du viriel. On obtient
$\langle K\rangle = -\frac{1}{2}\langle V \rangle = -E,$

c'est-à-dire $2\langle K\rangle + \langle V \rangle = 0$. C'est exactement la relation obtenue à la question 9 pour l'orbite
circulaire classique ( $E_{c} = -p_{c}^{2}/2m_{e} = \frac{1}{2}E_{p}(r_{c})$) : le modèle ondulatoire et le modèle de Bohr
s'accordent non seulement sur les valeurs de $R$ et $E$ (question 24), mais aussi sur la répartition
de l'énergie entre ses deux formes. Cette relation est générale pour un potentiel en $1/r$.

(iii) Énergie d'ionisation et validité du cadre. $\langle K\rangle = E_{0} \simeq 13$ eV est aussi l'énergie qu'il faut fournir
p $13$ o$,$ u $6$ reaVr.racherelu'étleecntfirnonvé(r $E$ ifie $\rightarrow$ r la $0$)lé:gcit'eimstitlé'édnuertgriaeitde'mioennistantioonnrdeelatl'ihvyisdtreo:gèdnee$,_{\frac{1}{2}}m$ bie $\langle$ n $v_{2}$ m $\rangle$ e $\simeq$ su $1$ r $3$ éeeVà
$\frac{On p}{\langle v^{2}\rangle} -_{19} -_{31} 6 -_{1} -_{3}$
$e$
on tire $\surd \simeq \surd2 \times 13 \times 1,6 \times 10 /9,1 \times 10 \simeq 2,2 \times 10$ m $\cdot$ s , soit $v/c \simeq 7 \times 10$ .
La vitesse de l'électron est bien inférieure au centième de $c$ : l'équation de Schrödinger, non
relativiste, est légitime pour l'hydrogène — elle cesserait de l'être pour les atomes lourds, où
$v/c$ croît comme le numéro atomique.
$\square$

**Commentaire du correcteur.** Deux pièges de calcul et un piège de raisonnement. Calcul 1 :
miqnutoerysoetdniounnietr2u3 $V$ n, feaatvcetlce'oulurab $($ dl $R$ iee$/$ nr $2$ sf$)$ ia $t_{2}$ éitprodauidvriea $\int$ rlge $r$ e $e$ r $\rho_{-}($ l $r_{2}'_{r}$ i$)n_{/}d_{R}$ t $r$ é $d$ ge $r$ rta;lnseeo.ntCraoavmlceupcle $\vert$ r $f$ 2d $\vert^{2}$ e: slpeeuucilsh;saacnn'egcseetmdleeonnmtneêdmeuenvaffaariccattbeeuluerr $x2r^{2}$ o $=$ quu $24$' $r$ às$/$ ul $R$ ar

$\langle V \rangle$ et casse la relation du viriel — laquelle sert justement de contrôle. Raisonnement : l'énoncé dit
« en déduire son énergie cinétique moyenne à partir de la valeur de son énergie totale », c'est-à-dire
par la soustraction $\langle K\rangle = E - \langle V \rangle$; il ne demande pas de calculer $\langle K\rangle$ directement (ce qui exigerait
de moyenner un opérateur différentiel, hors programme). Une copie qui part dans cette direction
perd beaucoup de temps pour rien. Point de vigilance final : le « commenter » attend au minimum
la relation $\langle K\rangle = -E = -\frac{1}{2}\langle V \rangle$ et son identité avec le résultat classique de la question 9; c'est le
point d'orgue du sujet, qui referme la boucle entre les trois parties.
## Conclusion — ce que le sujet démontre

En vingt-cinq questions, le sujet reconstruit trois fois la même longueur et la même énergie, par
trois voies indépendantes :

$\frac{Voie Énergie caractéristique Longueur caractéristique}{Spectroscopie (partie I) E_{0} \simeq 13 eV mesuré (Q3) 1/R_{\infty} \simeq 92 nm (Q4)}$

Bohr semi-classique (partie II) $E_{0} = \frac{m_{e}e^{4}}{8\epsilon^{2}h^{2}}$ (Q11) $r_{c}(1) = \frac{\epsilon_{0}h^{2}}{\pi m_{e}e^{2}} \simeq 5 \times 10^{-11}$ m (Q12)

$0$
Schrödinger (partie III.D) $E = -\frac{m_{e}e^{4}}{8\epsilon^{2}h^{2}}$ (Q24) $R = \frac{\epsilon_{0}h^{2}}{\pi m_{e}e^{2}}$ (Q24)

$0$

La coïncidence numérique entre la première ligne et les deux suivantes est le contenu physique du
problème; la différence d'interprétation entre les deux dernières (orbite contre densité de probabilité)
en est le contenu conceptuel. Entre les deux, la partie III.C rappelle que l'onde de matière n'est pas
une commodité de calcul : elle diffracte, et on la mesure.

Rappel : le rapport du jury de la session 2026 n'étant pas publié à la date de rédaction, aucun élément
de cette copie n'est attribué au jury. Les commentaires signalent les pièges et erreurs probables tels
que je les identifie à la lecture du sujet.
