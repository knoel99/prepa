# Corrigé — Première épreuve de Physique

Concours commun Mines-Ponts, session 2026 — filière MP
Du spectre à la structure de l'hydrogène

**Avertissement.** Ce document n'est pas un corrigé officiel : il a été rédigé à partir du seul énoncé
de l'épreuve et des programmes officiels de MPSI et de MP (millésime 2021). Aucun document
d'évaluation de la session 2026 n'a été utilisé, et les blocs « Commentaire du correcteur » n'avancent
aucune statistique de correction : ce sont des observations de relecture, qui signalent les pièges
intrinsèques de chaque question et les exigences du programme.

**Thème et fil directeur.** Le sujet refait, en trois parties, le chemin historique qui va d'un tableau
de cinq longueurs d'onde à la fonction d'onde de l'électron. La partie **I** part de la mesure : cinq raies
visibles, une régularité numérique (Balmer, Rydberg), et l'hypothèse que l'énergie de l'électron est
quantifiée en $-E_{0}/n^{2}$. La partie **II** donne à cette loi empirique un contenu mécanique : mouvement
à force centrale newtonienne, énergie potentielle effective, orbites circulaires, puis la règle ad hoc de
Bohr — le périmètre de l'orbite contient un nombre entier de longueurs d'onde de **de Broglie** —
qui reconstruit $E_{0}$ à partir de $h$, $e$, $m_{e}$ et $\epsilon_{0}$. La partie **III** abandonne l'orbite pour l'équation de
**Schrödinger** : états stationnaires, confinement dans un segment (le noyau atomique), diffraction
des électrons par un cristal ( **Davisson** et **Germer**), et retour final sur l'hydrogène, dont l'état
fondamental redonne exactement le rayon et l'énergie de Bohr — mais avec une interprétation
probabiliste.
Le fil directeur est donc une seule idée, éprouvée trois fois : une onde confinée a un spectre discret.
Sur un cercle (Bohr), sur un segment (puits infini), dans un cristal (interférences de Bragg), c'est
toujours une condition d'accord de phase qui sélectionne un entier.

**Carte stratégique.** L'énoncé annonce trois parties « presque totalement indépendantes sous réserve
d'admettre les résultats affirmés » : c'est exact, et il faut le prendre au mot. Structure et dépendances
réelles :
— **Partie I (Q1–Q5)**, cinq questions courtes. Tout découle de $\varepsilon = E_{i}-E_{f} = hc/\lambda_{0}$ et de la lecture
de deux nombres sur la figure 1 (ordonnée à l'origine et pente). La Q2 n'est pas une question
de calcul mais de compatibilité : il faut confronter la forme affine prédite au tracé, y compris le
rapport ordonnée à l'origine$/\vert$ pente $\vert = 1/4$. Les valeurs de $E_{0}$ et $R_{\infty}$ obtenues en Q3–Q4 servent
ensuite en Q5.
— **Partie II (Q6–Q12)**, cœur mécanique. Q6 à Q9 forment un bloc : l'énergie potentielle effective
$U(r)$ de la Q8 porte toute la Q9, et $r_{c}\left(s\right)$, $p_{c}(s)$, $E_{c}(s)$ de la Q9 sont réutilisés tels quels en Q11
et Q12. Une erreur de facteur dans $U r$ se propage sur quatre questions : il faut la contrôler
(dimension, signe, limites en $0$ et en $+\infty$) avant d'avancer.
— **Partie III (Q13–Q25)**, la plus longue, mais découpée en quatre sous-parties courtes et faiblement couplées : III.A pose le formalisme (Q13–Q14), III.B le puits infini (Q15–Q17), III.C
l'expérience de **Davisson** et **Germer** (Q18–Q22, la seule sous-partie où une figure doit être lue
quantitativement), III.D le retour sur l'hydrogène (Q23–Q25), qui se traite intégralement avec le
laplacien et les trois intégrales fournies en fin d'énoncé.
— **Applications numériques** : elles sont nombreuses (Q3, Q4, Q5, Q12, Q17, Q22) et la calculatrice est interdite. Toutes les valeurs nécessaires figurent dans le tableau final, y compris
$hc \simeq 1,2 eV\cdot\mu m$ et les racines carrées : les utiliser, plutôt que les recalculer, est la voie la plus

sûre. L'énoncé impose deux chiffres significatifs, sauf en Q12 et Q22 où il en impose un seul —
c'est une consigne, pas un détail.
— **Un piège de notation traverse le sujet** : $\lambda$ désigne les longueurs d'onde de matière, $\lambda_{0}$ celles
de la lumière; et la let $\surd$ tr $V$ sert successivement d'énergie potentielle ( $V (x)$, $\langle V \rangle$) et de tension
$\frac{e}{V}$
accélératrice ( $V_{A}$, puis en abscisse de la figure 7). Confondre les deux en partie III.C conduit
à des équations non homogènes.
## Partie I — Les raies d'émission de l'hydrogène atomique

**Question 1**

**Stratégie.** L'énoncé impose le mécanisme : la transition $E_{i} \rightarrow E_{f}$ émet un photon unique qui
emporte toute l'énergie perdue. On relie l'énergie du photon à sa longueur d'onde par la relation de
**Planck**– **Einstein**, en se rappelant que le photon se propage dans le vide à la célérité $c$.

**Rédaction.** Le photon émis emporte $\varepsilon = E_{i} - E_{f} > 0$. Pour un photon de fréquence $\nu$, la
relation de **Planck**– **Einstein** donne $\varepsilon = h\nu$, et la propagation dans le vide impose $\nu = c/\lambda_{0}$. Donc
$\varepsilon = hc/\lambda_{0}$, d'où
$\lambda_{0} = \frac{hc}{E_{i} - E_{f}}$

expression bien positive puisque $E_{f} < E_{i}$. $\square$

**Commentaire du correcteur.** Question d'ouverture, à expédier en trois lignes. Deux maladresses possibles : écrire $\varepsilon = h\nu$ sans dire que $\nu = c/\lambda_{0}$ (la question demande explicitement $c$ dans
la réponse), et ne pas justifier le signe. Noter dès maintenant que $hc \simeq 1,2 eV\cdot\mu m$ est fourni : c'est
sous cette forme que cette relation servira dans toutes les applications numériques du sujet.

**Question 2**

**Stratégie.** « Montrer la compatibilité » signifie ici : prédire, à partir de (2), la forme de la
courbe $1/\lambda_{0} = f\bigl(1/(k + 2)^{2}\bigr)$, puis vérifier sur la figure 1 que le tracé a bien cette forme — pente négative, ordonnée à l'origine positive, et un rapport numérique entre les deux qui ne dépend d'aucune
constante inconnue.
**Rédaction.** On applique la Q1 avec $E_{i} = E_{n_{i}} = -E_{0}/n_{i}^{2}$ et $E_{f} = E_{n_{f}} = -E_{0}/n_{f}^{2}$, où $n_{f} = 2$ et
$n_{i} = k + 2$ :
$\Bigl( \Bigr)$
$\frac{1}{\lambda_{0}} = \frac{E_{i} - E_{f}}{hc} = \frac{E_{0}}{hc} \frac{1}{n^{2}} - \frac{1}{n^{2}} = \frac{E_{0}}{4hc} - \frac{E_{0}}{hc} \cdot \frac{1}{(k + 2)^{2}}.$

$f i$
En posant $x = 1/(k + 2)^{2}$, la relation (2) prédit donc que $1/\lambda_{0}$ est une fonction affine de $x$,

$\frac{1}{\lambda_{0}} = A - Bx, A = \frac{E_{0}}{4hc} > 0, B = \frac{E_{0}}{hc} > 0,$

de pente négative et d'ordonnée à l'origine positive : c'est exactement ce que montre la droite en
pointillés de la figure 1, sur laquelle les cinq points expérimentaux sont alignés à l'intérieur de leurs
barres d'erreur.
La compatibilité est de plus quantitative : les deux coefficients ne sont pas indépendants, puisque
$A/B = 1/4$, sans aucune constante physique. Or on lit sur la figure 1 l'ordonnée à l'origine $A \simeq$
$2,7 \mu m^{-1}$, et l'on obtient la pente en joignant ce point au point $k = 1$, d'abscisse $1/9 \simeq 0,111$ et
d'ordonnée $1/0,660 \simeq 1,52 \mu m^{-1}$ :

$B = \frac{2,72 - 1,52}{0,111 - 0} \simeq 10,8 \mu m^{-1}, \frac{A}{B} \simeq \frac{2,72}{10,8} \simeq 0,25.$

Le rapport vaut bien $1/4$ : la droite de **Balmer** est compatible avec (2). $\square$

$2.9 A_{- Bx,} A = 2_{,72,} B = 1_{0,8}$
$2.7$ raies $k = 1...5$ du tableau
$1) 2.5$
$-$
$m 2.3$
$\mu($
$0 2.1$
$\lambda$
$/1 1.9$
$1.7$
$1.5$
$0 0.02 0.04 0.06 0.08 0.1 0.12$
$x = 1/(k + 2)^{2}$

**Figure 1** – Reconstruction de la figure 1 de l'énoncé à partir du tableau des cinq raies visibles : $1/\lambda_{0}$
est affine en $1/(k + 2)^{2}$, d'ordonnée à l'origine $A \simeq 2,7 \mu m^{-1}$ et de pente $-B$ avec $B \simeq 10,8 \mu m^{-1}$ ;
on vérifie $A/B = 1/4$.

**Commentaire du correcteur.** Le verbe « montrer » interdit de se contenter de « c'est une
droite décroissante, donc c'est compatible » : la relation (2) contraint le rapport des deux coefficients,
et c'est ce test-là qui a valeur de preuve. Piège de lecture : l'axe des ordonnées de la figure 1 est
gradué en $\mu m^{-1}$ alors que le tableau donne les $\lambda_{0}$ en nm — il faut convertir ( $660 nm = 0,660 \mu m$)
avant toute comparaison. Enfin, l'énoncé fixe $n_{f} = 2$ et $n_{i} = k + 2$ : intervertir les deux donne une
droite croissante, en contradiction avec la figure.

**Question 3**

**Stratégie.** La Q2 fournit deux mesures de $E_{0}$ : par l'ordonnée à l'origine ( $E_{0} = 4hcA$) ou par
la pente ( $E_{0} = hcB$). L'ordonnée à l'origine est la plus fiable ici, car elle se lit directement sur l'axe.
On utilise $hc \simeq 1,2 eV\cdot\mu m$, ce qui évite tout passage par les joules.
**Rédaction.** De $A = E_{0}/(4hc)$ on tire $E_{0} = 4hcA$. Avec $A \simeq 2,7 \mu m^{-1}$ lu sur la figure 1 et
$hc \simeq 1,2 eV\cdot\mu m$ :
$E_{0} \simeq 4 \times 1,2 \times 2,7 eV \simeq 13 eV.$

Le contrôle par la pente donne la même valeur : $E_{0} = hcB \simeq 1,2 \times 10,8 \simeq 13 eV$.

$E_{0} \simeq 13 eV$

soit $E_{0} \simeq 13 \times 1,6 \cdot 10^{-19} \simeq 2,1 \cdot 10^{-18} J$. $\square$

**Commentaire du correcteur.** $E_{0}$ est l'énergie d'ionisation de l'atome d'hydrogène depuis son
état fondamental : trouver autre chose que quelques électronvolts doit alerter immédiatement. Les
deux erreurs de facteur naturelles sont d'oublier le $4$ (on trouve alors $3,2$ eV) et de confondre pente
et ordonnée à l'origine. Contrôle d'homogénéité utile : $A$ est en $\mu m^{-1}$ et $hc$ en $eV\cdot\mu m$, leur produit
est bien une énergie en eV.

**Question 4**

**Stratégie.** La démonstration de la Q2 n'a utilisé $n_{f} = 2$ que dans le calcul du terme constant :
on la reprend en gardant $n_{f}$ quelconque, ce qui donne directement (3) et identifie $R_{\infty}$.

**Rédaction.** Pour une transition $n_{i} \rightarrow n_{f}$ avec $n_{i} > n_{f}$, la Q1 et la relation (2) donnent

$\Bigl( \Bigr) \Bigl( \Bigr)$
$\frac{1}{\lambda_{0}} = \frac{E_{n_{i}} - E_{n_{f}}}{hc} = \frac{1}{hc} -\frac{E_{0}}{n^{2}} + \frac{E_{0}}{n^{2}} = \frac{E_{0}}{hc} \frac{1}{n^{2}} - \frac{1}{n^{2}} ,$

$i f f i$

qui est exactement la relation (3) de **Rydberg** avec

$R_{\infty} = \frac{E_{0}}{hc}$

La quantité $1/\lambda_{0}$ est bien positive puisque $n_{i} > n_{f}$. Numériquement,

$\frac{1}{R_{\infty}} = \frac{hc}{E_{0}} \simeq \frac{1,2 eV\cdot\mu m}{13 eV} \simeq 9,2 \cdot 10^{-2} \mu m, \frac{1}{R_{\infty}} \simeq 92 nm$

soit $R_{\infty} \simeq 1,1 \cdot 10^{7} m^{-1}$. $\square$

**Commentaire du correcteur.** $R_{\infty}$ est homogène à l'inverse d'une longueur : toute réponse en
m ou en J est fausse. La valeur $1/R_{\infty} \simeq 92$ nm se retient comme « la longueur d'onde associée à $E_{0}$
»; elle donne un contrôle immédiat sur la Q5, puisque toutes les longueurs d'onde du spectre s'en
déduisent par un facteur rationnel simple. Attention à ne pas confondre $R_{\infty}$ (constante de Rydberg,
en $m^{-1}$) avec la constante $R$ des gaz parfaits évoquée dans le préambule de l'énoncé à titre d'exemple
dimensionnel.

**Question 5**

**Stratégie.** Dans (3), à $n_{f}$ fixé, $1/\lambda_{0}$ est une fonction croissante de $n_{i}$ : elle est donc minimale
pour $n_{i} = n_{f} + 1$ et majorée par sa limite quand $n_{i} \rightarrow \infty$. Encadrer $1/\lambda_{0}$ revient à encadrer $\lambda_{0}$, en
sens inverse. On applique ce raisonnement deux fois, pour $n_{f} = 1$ puis pour $n_{f} \geq 3$, puis on conclut
par élimination.
**Rédaction.** (a) Cas $n_{f} = 1$. Pour tout $n_{i} \geq 2$, $1/n_{i}^{2} \leq 1/4$, donc

$\bigl( \bigr) \bigl( \bigr)$
$\frac{1}{\lambda_{0}} = R_{\infty} 1 - \frac{1}{n^{2}} \geq R_{\infty} 1 - \frac{1}{4} = \frac{3R_{\infty}}{4} > 0,$

$i$
et en inversant cette inégalité entre nombres strictement positifs :

$\lambda_{0} \leq \lambda_{max} = \frac{4}{3R_{\infty}} \simeq \frac{4}{3} \times 92 nm \simeq 1,2 \cdot 10^{2} nm.$

$\lambda_{max} \simeq 1,2 \cdot 10^{2} nm ($ série de Lyman$)$

Toutes ces raies ont donc une longueur d'onde inférieure à $123$ nm : elles appartiennent à
l' **ultraviolet** (lointain). La borne est atteinte, par la raie $n_{i} = 2 \rightarrow n_{f} = 1$.
(b) Cas $n_{f} > 2$, c'est-à-dire $n_{f} \geq 3$. Pour tout $n_{i} > n_{f}$,

$\Bigl( \Bigr)$
$\frac{1}{\lambda_{0}} = R_{\infty} \frac{1}{n^{2}} - \frac{1}{n^{2}} < \frac{R_{\infty}}{n^{2}} \leq \frac{R_{\infty}}{9},$

$f i f$

d'où, en inversant,
$\lambda_{0} \geq \lambda_{min} = \frac{9}{R_{\infty}} \simeq 9 \times 92 nm \simeq 8,3 \cdot 10^{2} nm.$

$\lambda_{min} \simeq 8,3 \cdot 10^{2} nm (n_{f} \geq 3)$

Toutes ces raies ont donc une longueur d'onde supérieure à $830$ nm : elles appartiennent à
l' **infrarouge**. Cette borne-ci n'est pas atteinte : c'est la limite de la série $n_{f} = 3$ quand $n_{i} \rightarrow \infty$,
d'où le mot « estimation » employé par l'énoncé.
(c) Conclusion. Le domaine visible s'étend approximativement de $400$ à $800$ nm. Les séries $n_{f} = 1$
(au-dessous de $123$ nm) et $n_{f} \geq 3$ (au-dessus de $830$ nm) en sont donc entièrement exclues. Seules
les raies de la série $n_{f} = 2$, celle de **Balmer**, peuvent être observées dans le visible. Pour celle-ci,
$\Bigl[ \Bigl( \Bigr)\Bigr]^{-1} 2$
$\lambda_{0} = R_{\infty} \frac{1}{4} - \frac{1}{n_{i}^{2}}$ décroît de $36/(5R_{\infty}) \simeq 6,6 \cdot 10$ nm (pour $n_{i} = 3$) vers la limite de série
$4/R_{\infty} \simeq 3,7 \cdot 10^{2}$ nm : les raies visibles sont celles de $n_{i} = 3$ à $n_{i} = 7$, c'est-à-dire exactement les
cinq raies $H_{\alpha}$ à $H_{\varepsilon}$ du tableau de l'énoncé ( $n_{i} = 8$ donne déjà $\lambda_{0} \simeq 3,9 \cdot 10^{2}$ nm, hors du visible). $\square$

$E$
$n \rightarrow \infty$ ( $E = 0$)
$n \geq 4$
$n = 3$
Paschen
$-E_{0}/4 \simeq -3,3$ eV IR $n = 2$

Balmer
visible

$-E_{0} \simeq -13$ eV $n = 1$
Lyman
UV

**Figure 2** – Niveaux $E_{n} = -E_{0}/n^{2}$ et transitions d'émission. L'échelle verticale est celle de $E_{n}$ : les
niveaux s'accumulent sous $E = 0$. Seule la série aboutissant à $n_{f} = 2$ tombe dans le visible; $n_{f} = 1$
est dans l'UV, $n_{f} \geq 3$ dans l'IR.

**Commentaire du correcteur.** Trois exigences dans cette question. D'abord le sens des inégalités : passer de $1/\lambda_{0} \geq \alpha$ à $\lambda_{0} \leq 1/\alpha$ n'est licite que parce que les deux membres sont strictement
positifs — le dire. Ensuite, distinguer la borne atteinte ( $\lambda_{max}$, réalisée par la raie $2 \rightarrow 1$) de la borne
non atteinte ( $\lambda_{min}$, limite de série) : l'énoncé demande une « estimation », mais l'affirmer sans vérifier
serait de la chance. Enfin la conclusion ne tient que si l'on a bien exclu toutes les autres séries, et
pas seulement montré que celle de Balmer convient.
## Partie II — Le modèle de Bohr pour l'atome d'hydrogène

**II.A — Énergie potentielle effective**

**Question 6**

**Stratégie.** La force de **Coulomb** est centrale et newtonienne : on calcule le travail élémentaire
et on l'identifie à $-dE_{p}$, la constante étant fixée par la condition $E_{p} \rightarrow 0$ quand $r \rightarrow \infty$.
**Rédaction.** Le noyau, de charge $+e$ fixé en $O$, exerce sur l'électron, de charge $-e$, la force de

**Coulomb**
$\vec{F} = \frac{(+e)(-e)}{4\pi\epsilon_{0}r^{2}} \vec{u}_{r} = -\frac{e^{2}}{4\pi\epsilon_{0}r^{2}} \vec{u}_{r}, \vec{u}_{r} = \frac{\vec r}{r} (r > 0),$

attractive comme il se doit. Son travail élémentaire, avec $dO\vec M = dr \vec{u}_{r} + r d\theta \vec{u}_{\theta}$ (le déplacement
orthoradial ne travaille pas, $\vec{F}$ étant colinéaire à $\vec{u}_{r}$), vaut

$\delta W = \vec{F} \cdot dO\vec M = -\frac{e^{2}}{4\pi\epsilon_{0}r^{2}} dr = -d \frac{e^{2}}{4\pi\epsilon_{0}r} = -dE_{p},$
$\bigl( \bigr)$

d'où $E_{p}(r) = -\frac{e^{2}}{4\pi\epsilon_{0}r} + cte$. La condition $E_{p}(r) \rightarrow 0$ quand $r \rightarrow +\infty$ impose $cte = 0$ :

$E_{p}(r) = -\frac{e^{2}}{4\pi\epsilon_{0}r}$

$\square$

**Commentaire du correcteur.** Le signe est l'unique difficulté, et c'est une faute qui se paie sur
toute la partie : l'interaction entre charges opposées est attractive, donc $E_{p}$ est négative et croissante
avec $r$. Contrôle rapide : une énergie potentielle d'interaction attractive tend vers $-\infty$ quand les
charges se rapprochent. Écrire $E_{p} = +e^{2}/(4\pi\epsilon_{0}r)$ (formule des charges de même signe) rendrait
ensuite impossible l'existence d'états liés — toute la partie II s'effondrerait.

**Question 7**

**Stratégie.** C'est le théorème du moment cinétique appliqué au point fixe $O$ d'un référentiel
galiléen : le moment en $O$ d'une force centrale de centre $O$ y est nul.
**Rédaction.** Le référentiel d'étude est galiléen et $O$ y est fixe : le théorème du moment cinétique
en $O$, appliqué à l'électron soumis à la seule force $\vec{F}$, s'écrit

$\frac{d\vec s}{dt} = \vec{\mathcal{M}}_{O}(\vec{F}) = \vec{r} \wedge \vec{F}.$

Or $\vec{F} = -\frac{e^{2}}{4\pi\epsilon_{0}r^{3}} \vec{r}$ est colinéaire à $\vec{r}$ (force centrale), donc $\vec{r} \wedge \vec{F} = \vec{0}$ et

$-\rightarrow$
$\vec{s} = \vec{r} \wedge \vec{p} = cte$

Conséquence. Par définition du produit vectoriel, $\vec{r} \cdot \vec{s} = \vec{r} \cdot (\vec{r} \wedge \vec{p}) = 0$ à chaque instant. Deux
cas.
$--\rightarrow$
— Cas générique $\vec{s} /= \vec{0}$. Le vecteur $\vec{s}$ étant constant, la relation $OM \cdot \vec{s} = 0$ signifie que $M$
appartient, à tout instant, au plan fixe passant par $O$ et orthogonal à $\vec{s}$. Le mouvement est donc
plan, et ce plan contient $O$.
— Cas dégénéré $\vec{s} = \vec{0}$. Alors $\vec{r}$ et $\vec{p}$ sont colinéaires à chaque instant : le mouvement est rectiligne,
porté par une droite fixe passant par $O$ (l'électron « tombe » sur le noyau). Il reste plan, mais la
trajectoire est dégénérée. Ce cas est exclu dans toute la suite, où l'on suppose $s = \Vert\vec{s}\Vert > 0$ — c'est
nécessaire pour que $U(r)$ de la Q8 possède une barrière centrifuge. $\square$

**Commentaire du correcteur.** Deux justifications sont indispensables et souvent escamotées :
que le référentiel soit galiléen et $O$ fixe (sans quoi le théorème du moment cinétique ne prend pas
cette forme), et que $\vec{s}$ soit constant — c'est cette constance, et non la seule orthogonalité $\vec{r} \perp \vec{s}$, qui
donne un plan fixe. Le cas $\vec{s} = \vec{0}$ mérite une ligne : il est exclu par la suite du sujet, mais l'exclure
sans le nommer, c'est admettre en silence l'existence de la barrière centrifuge.

**Question 8**

**Stratégie.** On écrit l'énergie mécanique en coordonnées polaires dans le plan du mouvement,
puis on élimine $\dot{\theta}$ au profit de la constante $s$ : le terme cinétique orthoradial devient une fonction de
$r$ seul, qu'on regroupe avec $E_{p}$.
**Rédaction.** La force de **Coulomb** est conservative (Q6) et c'est la seule force : l'énergie
mécanique $E$ est une constante du mouvement. Dans le plan $(Oxy)$, en coordonnées polaires,
$\vec{v} = \dot{r} \vec{u}_{r} + r\dot{\theta} \vec{u}_{\theta}$, donc
$E = \frac{1}{2}m_{e} \dot{r} + r \dot{\theta} - \frac{e^{2}}{4\pi\epsilon_{0}r}.$
$\Bigl( 2 2 2\Bigr)$

Par ailleurs $\vec{s} = \vec{r} \wedge m_{e}\vec{v} = r \vec{u}_{r} \wedge m_{e}(\dot{r} \vec{u}_{r} + r\dot{\theta} \vec{u}_{\theta}) = m_{e}r^{2}\dot{\theta} \vec{u}_{z}$, donc $s = \Vert\vec{s}\Vert = m_{e}r^{2}\vert\dot{\theta}\vert$ et, pour
$r > 0$,
$2 2 2 \dot 2$
$r \dot{\theta} = \frac{(m_{e}r \theta)}{m^{2}r^{2}} = \frac{s^{2}}{m^{2}r^{2}}.$

$e e$
En reportant :

$E = \frac{1}{2}m_{e}\dot{r}^{2} + \frac{s^{2}}{2m_{e}r^{2}} - \frac{e^{2}}{4\pi\epsilon_{0}r}, U(r) = \frac{s^{2}}{2m_{e}r^{2}} - \frac{e^{2}}{4\pi\epsilon_{0}r}$

$\{ U\}_{(}\{_{r)} \}$

$U$ ne dépend que de $r$ (et des constantes $s$, $m_{e}$, $e$, $\epsilon_{0}$) : c'est l'énergie potentielle effective. Le problème
est ramené à un mouvement à une dimension, celui d'une particule de masse $m_{e}$ et d'abscisse $r > 0$
dans le potentiel $U$. $\square$
**Commentaire du correcteur.** L'élimination de $\dot{\theta}$ n'est légitime que parce que $s$ est constant
(Q7) : c'est le point à citer explicitement. Deux erreurs de facteur classiques : oublier le $1/2$ devant
$s^{2}/(m_{e}r^{2})$, ou écrire $s = m_{e}r\dot{\theta}$ au lieu de $m_{e}r^{2}\dot{\theta}$. Contrôle d'homogénéité immédiat : $s^{2}/(m_{e}r^{2})$ a la
dimension de $(m_{e}r^{2}\dot{\theta})^{2}/(m_{e}r^{2}) = m_{e}r^{2}\dot{\theta}^{2}$, soit bien une énergie.

**Question 9**

**Stratégie.** Étude de fonction sur $]0,+\infty[$ : limites, dérivée, minimum unique. Le graphe se lit
ensuite comme celui d'un mouvement unidimensionnel : la condition $\frac{1}{2}m_{e}\dot{r}^{2} = E-U(r) \geq 0$ délimite
les valeurs de $r$ accessibles, et la position de $E$ par rapport à $U_{min}$ et à $0$ donne les quatre types de
mouvement. Le cas circulaire est celui où $r$ ne peut pas varier du tout : $E = U_{min}$.
**Rédaction.** Allure de $U$. Sur $]0,+\infty[$, $U$ est de classe $\mathcal{C}^{\infty}$ et

$U(r) \sim_{+} \frac{s^{2}}{2m_{e}r^{2}} \rightarrow +\infty$ (barrière centrifuge, car $s /= 0$)$, U(r)_{r\rightarrow}\sim_{+\infty} -\frac{e^{2}}{4\pi\epsilon_{0}r} \rightarrow 0^{-}.$

$r\rightarrow0$

Sa dérivée vaut
$U (r) = -\frac{s^{2}}{m_{e}r^{3}} + \frac{e^{2}}{4\pi\epsilon_{0}r^{2}} = \frac{1}{r^{3}} \frac{e^{2}r}{4\pi\epsilon_{0}} - \frac{s^{2}}{m_{e}} ,$
$\prime \bigl( \bigr)$

qui s'annule en changeant de signe (de $-$ à $+$) au point unique

$2$
$r_{c}(s) = \frac{4\pi\epsilon_{0}s}{m_{e}e^{2}}$

$U$ décroît donc sur $]0,r_{c}]$ et croît sur $[r_{c},+\infty[$ : elle admet en $r_{c}$ un minimum global, de valeur

$4 4$
$U(r_{c}) = \frac{s^{2}}{2m_{e}r^{2}} - \frac{e^{2}}{4\pi\epsilon_{0}r_{c}} = \frac{m_{e}e}{2(4\pi\epsilon_{0})^{2}s^{2}} - \frac{m_{e}e}{(4\pi\epsilon_{0})^{2}s^{2}},$

$c$

$4 4$
$E_{c}(s) = U(r_{c}) = -\frac{m_{e}e}{2(4\pi\epsilon_{0})^{2}s^{2}} = -\frac{m_{e}e}{32\pi^{2}\epsilon^{2}s^{2}}$

$\frac{0}{/2 (résoudre s^{2}/(2m r) = e^{2}/(4\pi\epsilon )) : elle est}$
Enfin $U$ s'annule en $r = r_{c} e 0$ positive pour $r < r_{c}/2$ et
négative pour $r > r_{c}/2$.
Les quatre types d'orbites. Comme $\frac{1}{2}m_{e}\dot{r}^{2} = E - U(r) \geq 0$, seules sont accessibles les valeurs de
$r$ telles que $U(r) \leq E$, et le mouvement radial rebrousse chemin là où $U(r) = E$.
(a) $E = E_{c} = U_{min}$ : le seul $r$ accessible est $r = r_{c}$, donc $\dot{r} \equiv 0$ et $r = r_{c}$ reste constant : la
trajectoire est le **cercle** de centre $O$ et de rayon $r_{c}$, parcouru à vitesse angulaire constante
$\dot{\theta} = s/(m_{e}r_{c}^{2})$. C'est le cas de la figure 2.
(b) $E_{c} < E < 0$ : l'équation $U(r) = E$ a exactement deux racines $r_{min} < r_{c} < r_{max}$ (stricte
monotonie de $U$ de part et d'autre de $r_{c}$), et $r$ oscille entre elles : l'électron est dans un **état**
**lié**, il ne peut ni tomber sur le noyau ni s'échapper. Le champ étant newtonien, la trajectoire
est une **ellipse** dont $O$ est un foyer (résultat de cours, lois de **Kepler**); $r_{min}$ et $r_{max}$ en sont
le péricentre et l'apocentre.
(c) $E = 0$ : $U(r) \leq 0$ pour $r \geq r_{c}/2$, donc $r$ varie de $r_{min} = r_{c}/2$ à $+\infty$; l'électron s'éloigne
indéfiniment avec une vitesse qui tend vers zéro ( $E = 0$ et $E_{p} \rightarrow 0$). C'est l' **état de diffusion**
**limite**, de trajectoire **parabolique**.
(d) $E > 0$ : $U(r) = E$ admet une unique racine $r_{min} < r_{c}/2$ arie de $r_{min}$ à $+\infty$; l'électron
$\frac{, et r v}{2E/m_{e}}$
repart à l'infini avec une vitesse limite non nulle $v_{\infty} = \surd$ . C'est un **état de diffusion**,
de trajectoire **hyperbolique** : l'atome est ionisé.
Grandeurs de l'orbite circulaire. Pour $r = r_{c}$ constant, $\dot{r} = 0$ et $\vec{p} = m_{e}r_{c}\dot{\theta} \vec{u}_{\theta}$, donc $p_{c} = m_{e}r_{c}\vert\dot{\theta}\vert$
et $s = m_{e}r_{c}^{2}\vert\dot{\theta}\vert = r_{c} p_{c}$. D'où
$2$
$p_{c}(s) = \frac{s}{r_{c}(s)} = \frac{m_{e}e}{4\pi\epsilon_{0}s}$

$2 4 4$
Contrôle : $\frac{p_{c}}{2m_{e}}+E_{p}(r_{c}) = \frac{m_{e}e}{2(4\pi\epsilon_{0})^{2}s^{2}}-\frac{m_{e}e}{(4\pi\epsilon_{0})^{2}s^{2}} = E_{c}(s)$, en accord avec l'expression encadrée plus

haut. On note au passage la relation caractéristique du champ newtonien pour l'orbite circulaire :
$2$
$E_{c} = \frac{1}{2}E_{p}(r_{c}) = -\frac{p_{c}}{2m_{e}}$. $\square$

$U(r)$

(d) hyperbole
$rmin$
$E > 0$

$r_{c}/2$ (c) parabole
$(_{b)} e_{llipse} r$
$Ec<E<0 r_{min} r_{max}$
$E$ (a) cercle
$c rc$

**Figure 3** – Énergie potentielle effective $U(r) = \frac{s^{2}}{2m_{e}r^{2}} - \frac{e^{2}}{4\pi\epsilon_{0}r}$ (échelle qualitative) et les quatre

types d'orbites. La barrière centrifuge interdit $r \rightarrow 0$ tant que $s /= 0$; $U$ s'annule en $r_{c}/2$ et atteint
son minimum $E_{c}$ en $r_{c}$. Pour chaque niveau $E$, les points marqués sont les racines de $U(r) = E$, qui
bornent le mouvement radial.

**Commentaire du correcteur.** C'est la question longue de la partie II, et elle se juge sur trois

points. Primo, la barrière centrifuge : elle n'existe que si $s /= 0$, ce qui doit avoir été dit en Q7;
sans elle, la discussion des quatre cas est fausse. Secundo, la lecture du graphe doit s'appuyer sur
$\frac{1}{2}m_{e}\dot{r}^{2} = E - U(r) \geq 0$, énoncée explicitement — c'est elle qui transforme une courbe en discussion
de trajectoires; l'omettre réduit l'argument à une récitation. Tertio, les rayons caractéristiques sont
demandés : $r_{c}$ pour le cercle, $r_{min}$ et $r_{max}$ pour l'ellipse, $r_{min} = r_{c}/2$ pour la parabole, $r_{min} < r_{c}/2$
pour l'hyperbole. Enfin, le caractère conique des trajectoires est un résultat de cours pour un champ
newtonien : il s'invoque et se nomme, il ne se redémontre pas ici (aucune étude géométrique des
coniques n'est au programme).

**II.B — L'hypothèse de quantification de Bohr**

**Question 10**

**Stratégie.** Traduire littéralement la règle énoncée — « le périmètre représente exactement $n$
longueurs d'onde », avec $\lambda = h/p(s)$ — puis reconnaître $r_{c}p_{c} = s$, établi en Q9.
**Rédaction.** La règle de **Bohr** s'écrit $2\pi r_{c}(s) = n\lambda = n \frac{h}{p_{c}(s)}$, soit $r_{c}(s)p_{c}(s) = \frac{nh}{2\pi}$. Or, pour

une trajectoire circulaire (Q9), $s = r_{c}(s)p_{c}(s)$. Donc

$s = \frac{nh}{2\pi} = n\hslash, n \in \mathbb{N}^{\ast}$

Le moment cinétique est quantifié, par multiples entiers de $h/2\pi$. $\square$

$m_{e}$, $-e$

$r_{c}(s)$

$O$, $+e$

$2\pi r_{c}(s) = n\lambda = n \frac{h}{p_{c}(s)} =\Rightarrow s = r_{c}p_{c} = n\hslash$

**Figure 4** – Règle de **Bohr** (ici $n = 5$, comme sur la figure 3 de l'énoncé) : l'onde de **de Broglie**
associée à l'électron doit se refermer sur elle-même après un tour, donc le périmètre $2\pi r_{c}$ contient un
nombre entier de longueurs d'onde $\lambda = h/p_{c}$. Comme $\vec{r} \perp \vec{p}$ sur un cercle, $s = r_{c}p_{c}$, et la condition
d'accord de phase se traduit immédiatement en quantification du moment cinétique.

**Commentaire du correcteur.** La question tient en deux lignes à condition d'avoir remarqué
en Q9 que $s = r_{c}p_{c}$ — relation vraie uniquement pour l'orbite circulaire, où $\vec{r} \perp \vec{p}$; l'employer
sans cette précaution serait une extrapolation abusive. Contrôle d'homogénéité : $h$ est en $J \cdot s$, soit
$kg \cdot m^{2} \cdot s^{-1}$, exactement la dimension d'un moment cinétique.

**Question 11**

**Stratégie.** Substitution directe de $s = nh/2\pi$ dans les trois résultats de la Q9, puis comparaison
de la forme obtenue pour $E_{c}(n)$ avec la relation (2).

**Rédaction.** Avec $s = nh/(2\pi)$ :

$2 2$
$r_{c}(n) = \frac{4\pi\epsilon_{0}}{m_{e}e^{2}} \cdot \frac{n^{2}h^{2}}{4\pi^{2}} =\Rightarrow r_{c}(n) = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}} n$

$2 2$
$p_{c}(n) = \frac{m_{e}e}{4\pi\epsilon_{0}} \cdot \frac{2\pi}{nh} =\Rightarrow p_{c}(n) = \frac{m_{e}e}{2\epsilon_{0}h} \cdot \frac{1}{n}$

$4 4$
$E_{c}(n) = -\frac{m_{e}e}{2(4\pi\epsilon_{0})^{2}} \cdot \frac{4\pi^{2}}{n^{2}h^{2}} =\Rightarrow E_{c}(n) = -\frac{m_{e}e}{8\epsilon^{2}h^{2}} \cdot \frac{1}{n^{2}}$

$0$

Comparaison avec (2). $E_{c}(n)$ est bien de la forme $-E_{0}/n^{2}$ avec $n \in \mathbb{N}^{\ast}$ : le modèle de **Bohr**
reproduit la loi empirique de **Balmer**, et il fait mieux — il prédit la valeur de la constante $E_{0}$ à
partir des seules constantes fondamentales :

$4$
$E_{0} = \frac{m_{e}e}{8\epsilon^{2}h^{2}}.$

$0$
Application numérique : $e^{4} = (1,6\cdot10^{-19})^{4} = (2,56\cdot10^{-38})^{2} \simeq 6,6\cdot10^{-76}$, donc $m_{e}e^{4} \simeq 9,1\cdot10^{-31}\times6,6\cdot$
$10^{-76} \simeq 6,0\cdot10^{-106}$ ; et $8\epsilon_{0}^{2}h^{2} \simeq 8\times(8,9\cdot10^{-12})^{2}\times(6,6\cdot10^{-34})^{2} \simeq 8\times7,9\cdot10^{-23}\times4,4\cdot10^{-67} \simeq 2,8\cdot10^{-88}$.
D'où
$E_{0} \simeq \frac{6,0 \cdot 10^{-106}}{2,8 \cdot 10^{-88}} \simeq 2,2 \cdot 10^{-18} J \simeq \frac{2,2 \cdot 10^{-18}}{1,6 \cdot 10^{-19}} eV \simeq 14 eV.$

Les arrondis successifs coûtent ici un demi-électronvolt : conduit sans arrondi intermédiaire, le même
calcul donne $E_{0} \simeq 2,16 \cdot 10^{-18} J \simeq 13,5$ eV. Dans les deux cas on retrouve, à la précision de lecture
du graphe près, les $13$ eV obtenus en Q3 sur la figure 1 : le modèle est validé. $\square$

**Commentaire du correcteur.** « Comparer à la relation (2) » attend deux choses : la constatation de la forme $-E_{0}/n^{2}$, et surtout l'identification $E_{0} = m_{e}e^{4}/(8\epsilon_{0}^{2}h^{2})$ suivie de sa confrontation
numérique à la valeur expérimentale de la Q3. S'arrêter à « c'est bien en $1/n^{2}$ » laisse de côté ce
qui fait tout l'intérêt historique du modèle. Attention aux $\pi$ : $s^{2} = n^{2}h^{2}/4\pi^{2}$ fait disparaître les $\pi^{2}$
de $(4\pi\epsilon_{0})^{2}$ dans $E_{c}(n)$, et il en reste un seul dans $r_{c}(n)$ — c'est le principal risque d'erreur de la
question.

**Question 12**

**Stratégie.** $r_{c}(n) \propto n^{2}$ est strictement croissante et $n \geq 1$ : le minimum est atteint pour $n = 1$.
Application numérique à un chiffre significatif, comme demandé.
**Rédaction.** Comme $n \in \mathbb{N}^{\ast}$ et $r_{c}(n) = r_{c}(1)n^{2}$ est croissante, le rayon minimal est celui de
$n = 1$ : $2$
$r_{c,min} = r_{c}(1) = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}}.$

Numériquement, $\epsilon_{0}h^{2} \simeq 8,9\cdot10^{-12}\times4,4\cdot10^{-67} \simeq 3,9\cdot10^{-78}$ et $\pi m_{e}e^{2} \simeq 3,1\times9,1\cdot10^{-31}\times2,56\cdot10^{-38} \simeq$
$7,3 \cdot 10^{-68}$, d'où

$r_{c,min} \simeq \frac{3,9 \cdot 10^{-78}}{7,3 \cdot 10^{-68}} \simeq 5,3 \cdot 10^{-11} m, r_{c,min} \simeq 5 \cdot 10^{-11} m$

Commentaire physique. C'est le rayon de Bohr. Il vaut $0,05$ nm, soit un diamètre atomique de
l'ordre de $0,1$ nm : le modèle rend donc compte, sans aucun paramètre ajustable, de la taille des
atomes telle que la donnent les mesures de distances interatomiques dans les solides (de l'ordre de $0,2$
à $0,3$ nm entre plus proches voisins). Il explique aussi que l'atome ne s'effondre pas : la quantification
de $s$ interdit $s \rightarrow 0$, donc empêche $r_{c} \rightarrow 0$. C'est toutefois une explication postulée, non déduite —
précisément la faiblesse qui conduira à l'équation de **Schrödinger** en partie III. $\square$

**Commentaire du correcteur.** L'énoncé demande un seul chiffre significatif : répondre $5,3 \cdot$
$10^{-11}$ m sans donner l'arrondi ne respecte pas la consigne. Le commentaire demandé n'est pas
décoratif : la question teste si l'on sait que $10^{-10}$ m est l'échelle atomique. Un résultat en $10^{-15}$ m
(échelle nucléaire) ou en $10^{-9}$ m signale une erreur de puissance de dix, qu'il faut traquer avant de
conclure.
## Partie III — Ondes de matière en physique microscopique

**III.A — États quantiques stationnaires**

**Question 13**

**Stratégie.** Quatre demandes indépendantes : l'interprétation probabiliste de $\vert_{\frac{\Psi}{em}}\vert^{2}$, la dimension
qui s'en déduit, la séparation des variables dans (4), et la lecture du premier m bre de (4), qui
donne $E$ en fonction de $\omega$.
**Rédaction.** (a) Interprétation. $\vert\Psi(x,t)\vert^{2}$ est une densité volumique de probabilité de présence : la
probabilité de trouver la particule à l'instant $t$ dans le volume élémentaire $S dx$ vaut $\vert\Psi(x,t)\vert^{2}S dx$.
Par conséquent

$\int_{\mathscr{D}} \vert\Psi(x,t)\vert^{2}S dx =$ probabilité de trouver la particule dans le domaine $\mathscr{D}$ à l'instant $t.$

Si $\mathscr{D}$ est le domaine entier accessible, cette intégrale vaut $1$ : c'est la condition de normalisation.
(b) Dimension. Une probabilité est sans dimension et $S dx$ est un volume, donc $[\vert\Psi\vert^{2} ] \cdot L^{3} = 1$ :

$[\Psi] = L^{-3/2}$

(en $m^{-3/2}$ dans le système international).
(c) Équation vérifiée par $\psi$. On reporte $\Psi(x,t) = (x)e^{-i\omega t}$ dans la seconde égalité de (4).
$-_{i\omega t} \frac{\psi}{ce}$
Comme $e$ ne s'annule jamais, on peut simplifier par facteur :

$2$
$-\frac{\hslash^{2}}{2m} \frac{d}{d}\frac{\psi}{x^{2}} + V (x)\psi(x) = E \psi(x)$

équation différentielle linéaire du second ordre, sans dérivée temporelle : c'est l'équation de **Schrö-**dinger stationnaire.
(d) Énergie. La première égalité de (4) donne, avec la même fonction, $i\hslash\partial_{t}\Psi = i\hslash(-i\omega)\Psi =$
$\hslash\omega \Psi = E \Psi$, d'où, en simplifiant par $\Psi /\equiv 0$,

$E = \hslash\omega = \frac{h\omega}{2\pi} = h\nu$

On retrouve la relation de **Planck**– **Einstein**, ici pour une onde de matière. $\square$

**Commentaire du correcteur.** Trois précautions. La dimension se déduit de l'interprétation :
l'annoncer sans l'argument de normalisation, c'est répondre à côté du « en déduire » de l'énoncé;
et l'exposant $-3/2$ (et non $-1/2$) tient à ce que l'élément d'intégration est un volume $S dx$, pas
une longueur. La simplification par $e^{-i\omega t}$ doit être justifiée par la non-annulation de l'exponentielle
complexe. Enfin, l'énoncé écrit une double égalité en (4) : la première donne $E$, la seconde l'équation
sur $\psi$ — il faut utiliser les deux.

**Question 14**

**Stratégie.** Avec $V = V_{0}$ constant, l'équation de la Q13 est à coefficients constants : on discute
la nature des solutions selon le signe de $E - V_{0}$. « Propagation sans atténuation » signifie que
l'amplitude ne décroît pas spatialement, donc que les solutions sont des exponentielles imaginaires
pures.
**Rédaction.** Pour $V (x) = V_{0}$, l'équation de la Q13 s'écrit

$2$
$\frac{d}{d}\frac{\psi}{x^{2}} + \frac{2m(E - V_{0})}{\hslash^{2}} \psi = 0.$

Condition. Si $E < V_{0}$, l'équation caractéristique $r^{2} = 2m(V_{0} - E)/\hslash^{2} > 0$ a deux racines réelles
opposées et les solutions sont des combinaisons de $e^{\pm\kappa x}$ : il n'y a pas propagation mais onde évanescente (atténuation exponentielle). Si $E = V_{0}$, est affine, pas davantage propagative. Il y a donc
$\frac{\psi}{i}$
propagation sans atténuation si et seulement s

$E > V_{0},$ c'est-à-dire $K = E - V (x) > 0$

$\sqrt{2m(E - V_{0})}$
Forme générale. On pose alors $k = > 0$ et
$\hslash$

$\psi(x) = Ae^{ikx} + B e^{-ikx}, (A,B) \in \mathbb{C}^{2},$

soi $t_{\frac{\Psi}{x c}}(x,t) = \frac{A}{s,}e^{i(kx-\omega t)} +_{\frac{B}{s l}}e^{-i(kx+\omega t)}$ : superposition de deux ondes planes progressives, l'une vers
les roissant l'autre ver es $x$ décroissants. La longueur d'onde associée est

$\lambda = \frac{2\pi}{k} = \frac{h}{2m(E - V_{0})}$
$\surd$

Impulsion. Pour un sens unique de propagation, disons $B = 0$, la relation de **de Broglie** (1)
donne
$\sqrt{2mK}\surd$
$p = \frac{h}{\lambda} = 2m(E - V_{0}) =$

Comparaison au cas classique. En mécanique classique non relativiste, une particule de $\surd$ masse $m$
et d'impulsion $p = mv$ a pour énergie cinétique $K = \frac{1}{2}mv^{2} = p^{2}/(2m)$, c'est-à-dire $p = 2mK$ :
**oui, la relation est exactement la même**. La nouveauté quantique n'est pas le lien entre $p$ et
$K$, mais le fait que $p$ soit relié à une longueur d'onde par (1). $\square$

**Commentaire du correcteur.** La question comporte quatre demandes : il faut répondre aux
quatre, et dans l'ordre. Le cas $E < V_{0}$ doit être écarté explicitement (c'est lui qui donne l'onde
évanescente et l'effet tunnel du programme), de même que le cas limite $E = V_{0}$. Piège de rédaction :
écrire « $= Acoskx + B sinkx$ » n'est pas faux, mais masque le sens de propagation, que la suite
$\frac{\psi}{es}$
de la qu tion réclame — la forme exponentielle est la bonne ici. Enfin, la dernière sous-question
appelle une réponse franche (« oui ») assortie de la relation classique, pas une paraphrase.

III.B — Ondes stationnaires et états liés

**Question 15**

**Stratégie.** Écrire les deux conditions sous une forme comparable — une longueur en fonction
de $\lambda$ et de $n$ — puis les confronter. La différence tient à la nature des conditions aux limites : nœuds
imposés aux extrémités d'un segment, contre condition de périodicité sur une boucle fermée.

**Rédaction.** Condition de la figure 4. L'onde s'annule en $x = 0$ et $x = \ell$ et possède $n - 1$ zéros
intermédiaires, soit $n$ ventres : le segment contient exactement $n$ demi-longueurs d'onde,
$\ell = n \frac{\lambda}{2} (n \in \mathbb{N}^{\ast}).$

Condition de Bohr (figure 3). Le périmètre contient exactement $n$ longueurs d'onde entières :

$2\pi r(s) = n\lambda.$

Comparaison. **Non, les deux conditions ne sont pas identiques** : l'une fait intervenir $\lambda/2$,
l'autre $\lambda$. La raison est physique, non arithmétique. Sur le segment, un dispositif impose $\frac{\Psi}{le}= 0$ aux
deux extrémités : ce sont des conditions aux limites de type « nœud », qui sélectionnent s modes
à nombre entier de demi-longueurs d'onde, comme pour une corde vibrante fixée à ses deux bouts.
Sur le cercle de Bohr, il n'y a ni extrémité ni nœud imposé : la seule contrainte est que l'onde se
referme sur elle-même, c'est-à-dire qu'elle reprenne la même valeur après un tour complet (condition
de périodicité, ou d'univocité de la fonction d'onde), ce qui impose un nombre entier de longueurs
d'onde entières.
Les deux conditions relèvent bien du même principe — une onde confinée ne peut vibrer qu'à
des longueurs d'onde discrètes, d'où la quantification de l'énergie — mais elles ne se transposent pas
l'une dans l'autre. $\square$

**Commentaire du correcteur.** La question invite à la réponse rapide « oui, c'est la même
chose, une onde stationnaire dans les deux cas » : c'est le piège. Le facteur $2$ entre $\ell = n\lambda/2$ et
$2\pi r = n\lambda$ n'est pas un détail de notation, il traduit deux conditions aux limites différentes. Une
réponse complète nomme les deux conditions (nœuds imposés / périodicité), et pas seulement le
résultat. Vérification sur la figure 4 : $n = 4$, on y compte bien $3$ zéros intermédiaires et $4$ ventres.

**Question 16**

**Stra** $\surd$ **t** Le potentiel est nul sur le segment, donc $K = E$ ; on peut soit repartir de la Q14
$\frac{égie.}{2mE}$
( $\lambda = h/$ ) en y injectant la condition $\ell = n\lambda/2$ de la Q15, soit résoudre l'équation de la Q13
avec les conditions aux limites. Je détaille la seconde voie, qui n'admet rien.
**Rédaction.** Sur $[0,\ell]$, $V (x) = 0$ et l'équation de la Q13 s'écrit $\psi^{\prime\prime} +k^{2} = 0$ avec $k^{2} = 2mE/\hslash^{2}$.
$\frac{\psi}{e^{\kappa}}_{x} -_{\kappa x}$
Un état non nul exige $E > 0$ : si $E \leq 0$, les solutions sont de la forme $\alpha + \beta e$ (ou affines si
$E = 0$), et les deux conditions $(0) = \psi(\ell) = 0$ n'admettent alors que la solution nulle, dépourvue
$\frac{\psi}{t}$
de sens physique. Donc $k > 0$ e

$(x) = Asin(kx) + B cos(kx).$
$\frac{\psi}{0}$

La condition $(0) = 0$ donne $\frac{B}{\mathbb{N}}=$ ; la condition $(\ell) = 0$ donn $e_{\frac{A}{/n}}sin(k\ell) = 0$, et $\frac{A}{n}/= 0$ (sinon
$\frac{\psi}{k\ell} \ast \frac{\psi}{n}$
$\equiv 0$), donc $= n\pi$ avec $n \in$ . On retrouve bie $\lambda = 2\pi/k = 2\ell$ , c'est-à-dire $\ell = \lambda/2$ (Q15).
$\frac{\psi}{E}$
nfin
$E_{n} = \frac{\hslash^{2}k^{2}}{2m} = \frac{\hslash^{2}}{2m} \cdot \frac{n^{2}\pi^{2}}{\ell^{2}} = \frac{h^{2}}{8\pi^{2}m} \cdot \frac{n^{2}\pi^{2}}{\ell^{2}}, E_{n} = \frac{n^{2}h^{2}}{8m\ell^{2}}, n \in \mathbb{N}^{\ast}$

L'énergie est quantifiée et n'est jamais nulle : $E_{1} > 0$ est l'énergie de confinement. $\square$

$Re(\psi)$
$n = 1$

$x$
$0 \ell$

$n = 3 n = 2$

**Figure 5** – Trois premiers modes stationnaires du segment $[0,\ell]$ : $\ell = n\lambda/2$, soit $n - 1$ nœuds
intermédiaires. L'énergie $E_{n} = n^{2}h^{2}/(8m\ell^{2})$ croît comme le carré du nombre de ventres.

**Commentaire du correcteur.** Deux points de rigueur distinguent une bonne copie. D'abord
l'exclusion de $E \leq 0$ : sans elle, la « résolution » suppose implicitement le résultat. Ensuite $/= 0$ :
$\frac{A}{re}$
c'est ce qui interdit $n = 0$, donc ce qui donne l'énergie de confinement non nulle $E_{1}$. Er ur de
facteur la plus fréquente : confondre $h$ et $\hslash$ dans le résultat final — le contrôle est immédiat,
$\hslash^{2}\pi^{2}/(2m\ell^{2}) = h^{2}/(8m\ell^{2})$ puisque $\hslash = h/2\pi$.

**Question 17**

**Stratégie.** L'écart $\Delta E = E_{2}-E_{1}$ s'exprime avec la formule de la Q16; on l'inverse pour obtenir
$\ell$. Application numérique sans calculatrice, en séparant mantisses et puissances de dix.
**Rédaction.** D'après la Q16, avec $m = m_{n}$,

$\Delta E = E_{2} - E_{1} = \frac{(2^{2} - 1^{2})h^{2}}{8m_{n}\ell^{2}} = \frac{3h^{2}}{8m_{n}\ell^{2}} =\Rightarrow \ell = h \frac{3}{8m_{n} \Delta E}$
$\surd$

Application numérique. $\Delta E = 30 MeV = 30 \cdot 10^{6} \times 1,6 \cdot 10^{-19} = 4,8 \cdot 10^{-12} J$, d'où

$8m_{n}\Delta E \simeq 8 \times 1,7 \cdot 10^{-27} \times 4,8 \cdot 10^{-12} \simeq 6,5 \cdot 10^{-38}, 3h^{2} \simeq 3 \times 4,4 \cdot 10^{-67} \simeq 1,3 \cdot 10^{-66},$

$2 -_{29} 2 -_{30} 2 \sqrt{20} -_{15} -_{15}$
$\ell \simeq \frac{1,3 \cdot 10^{-66}}{6,5 \cdot 10^{-38}} \simeq 2,0 \cdot 10 m = 20 \cdot 10 m , \ell \simeq \cdot 10 m \simeq 4,5 \cdot 10 m.$

$-15$
$\sqrt{5}^{\frac{\ell \simeq 4,5 \cdot 10 m = 4,5 fm}{\surd}}\sqrt{20}$

(avec la valeur fournie $5 = 2,2$, on obtient $= 2 \simeq 4,4$, soit $4,4$ fm : même résultat à la
précision des données près.)
**Commentaire physique.** Quelques femtomètres, c'est exactement l'ordre de grandeur du rayon
d'un **noyau atomique**. La situation décrite est donc celle d'un **nucléon confiné dans un noyau**, et
le modèle du puits infini unidimensionnel en fournit une caricature utile : il prédit correctement que
les écarts entre niveaux nucléaires se comptent en MeV, alors que les écarts atomiques (partie II,
$\ell \sim 10^{-10}$ m) se comptent en eV — le rapport des énergies, en $1/\ell^{2}$, rend compte des six ordres de
grandeur. L'interaction qui confine le neutron ne peut être ni électrostatique (le neutron est neutre)
ni gravitationnelle (bien trop faible) : c'est l' **interaction nucléaire forte**, de très courte portée
( $\sim 1$ fm), ce qui justifie qu'on la modélise par un puits de largeur comparable et de profondeur «
infinie » vue de l'intérieur. $\square$

**Commentaire du correcteur.** L'erreur la plus coûteuse est d'employer $m_{e}$ au lieu de $m_{n}$ :
le tableau de données fournit les deux, et l'énoncé dit « la particule est un neutron ». Elle donne
$\ell \simeq 2 \cdot 10^{-13}$ m, valeur sans signification physique que le commentaire demandé aurait dû faire
détecter. D $\surd$ e ième piège : $\Delta E = E_{2} -E_{1}$ vaut $3h^{2}/(8m\ell^{2})$ et non $h^{2}/(8m\ell^{2})$ — oublier le facteur $3$
$\frac{ux}{3}$
fait perdre sur $\ell$. Enfin, la conversion $MeV \rightarrow J$ est indispensable : les électronvolts ne s'emploient
pas directement dans une formule contenant des kilogrammes et des joules-secondes.

**III.C — Ondes progressives et diffraction**

**Question 18**

**Stratégie.** Raisonner d'abord sur les conséquences électrostatiques d'une charge accumulée sur
le cristal, puis sur la condition qui rend le trajet entre les grilles et le cristal réellement « sans
interaction » : c'est une condition d'équipotentialité, à lire sur la figure 5.
**Rédaction. (a) Pourquoi la charge n'est pas souhaitable.** Le faisceau apporte des électrons;
sur un support isolé, la charge $q < 0$ du cristal croît en valeur absolue au cours du temps. Cette
charge crée un champ électrostatique dans toute la région comprise entre les grilles et le cristal. Trois
conséquences rédhibitoires :

— les électrons incidents, de charge $-e$, sont repoussés : ils sont décélérés avant d'atteindre le cristal,
$\surd$
donc leur impulsion à l'arrivée n'est plus $2m_{e}eV_{A}$ (Q19) et la longueur d'onde $\lambda = h/p$ n'est
plus contrôlée par $V_{A}$ ;
— cette décélération dérive au cours du temps avec la charge $\surd$ accumulée : la mesure n'est plus
reproductible et l'exploitation de la Q22, qui suppose $\lambda \propto 1/ V$ , est ruinée;
— le champ courbe les trajectoires (les faisceaux incident et diffracté ne sont plus rectilignes), ce
qui fausse l'angle $\theta$ et peut faire manquer le capteur.
En outre, l'hypothèse même de l'énoncé — « entre les grilles AB et le cristal, les électrons ne subissent
aucune interaction », qui autorise à décrire les électrons par l'onde plane $\Psi_{inc}$ à $p$ et $E$ constants —
serait fausse.
(b) À quoi relier le cristal. Il faut le relier **aux électrodes A et B**, et non à la masse. Sur la figure
5, la cathode K est au potentiel nul (reliée à la masse) et les grilles sont au potentiel $V_{A} = V_{B} > 0$.
Pour que les électrons ne subissent aucune force entre B et le cristal, le champ électrique doit y être
nul, donc la région doit être équipotentielle : le cristal doit être au même potentiel $V_{B} = V_{A}$ que les
grilles.
Si on le reliait à la masse, il serait au potentiel $0$ comme K, et il existerait entre B (au potentiel
$V_{A}$) et le cristal (au potentiel $0$) un champ décélérateur. Le théorème de l'énergie cinétique entre K
et le cristal donnerait alors $\frac{1}{2}m_{e}v^{2} = (-e)(V_{K} - V_{cristal}) = 0$ : les électrons arriveraient avec une
vitesse nulle, c'est-à-dire qu'ils n'atteindraient pas le cristal. $\square$

**Commentaire du correcteur.** Question qualitative, mais qui se traite quantitativement : la
réponse « relier à A et B » n'a de valeur que justifiée par l'équipotentialité, et l'argument décisif est
le calcul de l'énergie cinétique d'arrivée dans l'hypothèse de la mise à la masse ( $0$ joule : le dispositif
ne fonctionne plus du tout). L'erreur naturelle est le réflexe « pour décharger, on relie à la masse »,
vrai en électrostatique de laboratoire, faux ici parce que la région de vol doit rester sans champ.

**Question 19**

**Stratégie.** Théorème de l'énergie cinétique entre K et A, la seule force étant électrique (le vide
$\surd$
est poussé, la pesanteur est négligeable devant la force électrique), puis relation $p = 2m_{e}K$, déjà
validée en Q14 dans le cadre quantique.
**Rédaction.** Entre K (potentiel $V_{K} = 0$) et A (potentiel $V_{A}$), l'électron n'est soumis qu'à la force
électrique, dont le travail vaut $W = q(V_{K} - V_{A}) = (-e)(0 - V_{A}) = eV_{A}$. Le théorème de l'énergie
cinétique, la vitesse initiale étant négligeable, donne
$\frac{1}{2}m_{e}v_{A}^{2} - 0 = eV_{A}.$

Ce travail est bien moteur, puisque $V_{A} > 0$ (les électrons sont effectivement accélérés). Entre A et
le cristal, la région est équipotentielle (Q18) : $E$ et $p$ y sont constants. En prenant, conformément à
III.A, l'origine des énergies potentielles dans cette région ( $V (x) = 0$), l'énergie totale de l'électron y
est purement cinétique :

$\sqrt{2m_{e}E} \sqrt{2m_{e}eV_{A}}$
$E = eV_{A}$ et $p = =$

La longueur d'onde de **de Broglie** du faisceau vaut donc $\lambda = \surd_{\frac{h}{2m_{e}eV_{A}}}$ : elle est réglable par la

tension accélératrice, ce qui est tout le principe de l'expérience. $\square$

**Commentaire du correcteur.** Deux vigilances. Le signe : la charge de l'électron est $-e$ avec
$e > 0$, donc $W = (-e)(V_{K}-V_{A}) = +eV_{A}$ ; intervertir donne une énergie négative, donc une impulsion
imaginaire. Et la nature de $E$ : c'est l'énergie totale au sens de l'équation (4), qui coïncide ici avec
l'énergie cinétique parce que $V (x)$ est prise nulle entre les grilles et le cristal — le dire évite toute
incohérence avec la partie III.A. Le traitement est non relativiste : pour $V_{A} \sim 600$ V, $E \sim 600$ eV
reste très inférieur à $m_{e}c^{2} \simeq 5 \cdot 10^{5}$ eV, l'approximation est légitime.

**Question 20**

**Stratégie.** L'analyse dimensionnelle de $\vec{J}$ part de $[_{\frac{\Psi}{é}}] = L^{-3/2}$ (Q13); l'interprétation en découle.
On identifie ensuite $\Vert\vec{J}\Vert$ au flux de particules $\Phi_{0}$ donn par l'énoncé. Enfin, la question de généralité
porte sur la phase globale d'une fonction d'onde.
**Rédaction.** (a) Dimension. D'après la Q13, $[\vert\Psi\vert^{2}] = L^{-3}$ ; et $\vec{p}/m_{e}$ est une vitesse, de dimension
$L \cdot T^{-1}$. Donc
$[\vec{J}] = L^{-3} \cdot L \cdot T^{-1} = L^{-2} \cdot T^{-1}$

(b) Interprétation. Un nombre par unité de surface et par unité de temps : $\vec{J}$ est la **densité de**
**courant de probabilité de présence** (ou densité de flux de particules). Son flux à travers une
surface orientée donne le nombre de particules qui la traversent par unité de temps, dans le sens de
l'orientation; sa direction, portée par $\vec{p}$, est le sens de propagation.
(c) Expression de $\psi_{0}$. Pour l'onde incidente, $\frac{\Psi}{is}_{inc} = \psi_{0} exp\bigl[-\frac{i}{\hslash}(px - Et)\bigr]$ avec $\psi_{0}$ réel, donc
$\vert\Psi_{inc}\vert^{2} = \psi_{0}^{2}$, uniforme. L'énoncé indique que le d positif envoie $\Phi_{0}$ électrons par unité de section
droite et par unité de temps, c'est-à-dire précisément $\Vert\vec{J}\Vert = \Phi_{0}$ :

$2 \surd$
$\Phi_{0} = \psi_{0} \frac{p}{m_{e}} =\Rightarrow \psi_{0} = \frac{m_{e}\Phi_{0}}{p}$

(racine positive, cohérente avec le choix $\psi_{0} > 0$).
(d) Perte de généralité? **Non.** La fonction d'onde n'est définie qu'à un facteur de phase globale
près : si $\frac{\Psi}{\Psi\vert}$ est solution de (4), qui est linéaire, alors $e_{\frac{\Psi}{s p}}^{i\alpha}$ l'est aussi pour tout $\alpha$ réel, avec la même
densité $\vert 2$, donc le même $\vec{J}$ et les mêmes prédiction hysiques. Écrire $\psi_{0} = \vert\psi_{0}\vert e^{i\alpha}$ puis choisir
$\alpha = 0$ revient donc simplement à fixer l'origine des phases, ce qui ne restreint rien. $\square$

**Commentaire du correcteur.** L'analyse dimensionnelle ne vaut que si l'on part de $[_{\frac{\Psi}{le}}] = L^{-3/2}$
établie en Q13 : c'est le lien entre les deux questions qu'il faut citer. Le point délicat est dernier :
« pas de perte de généralité » se démontre — par l'invariance de $\frac{\Psi}{e q}\vert \vert^{2}$ et la linéarité de (4) — et ne
s'affirme pas. Réponse fausse fréquente : croire que $\psi_{0} > 0$ impos ue l'onde se propage vers les $x$
croissants; c'est le signe devant $px$ dans l'exponentielle, non celui de $\psi_{0}$, qui fixe le sens.

**Question 21**

**Stratégie.** C'est le calcul d'interférences à deux ondes du cours d'optique, transposé aux ondes
de matière : la différence de marche entre deux « rayons » réfléchis par deux plans consécutifs se
calcule par projection du vecteur joignant les deux points de diffusion sur la différence des directions
de propagation. On lit sur la figure 6 que la normale aux plans réticulaires est la bissectrice des
directions incidente et diffractée, chacune faisant l'angle $\theta/2$ avec elle.
**Rédaction.** Notons $\vec{u}_{i}$ et $\vec{u}_{d}$ les vecteurs unitaires des directions incidente et diffractée, et $\vec{n}$ le
vecteur unitaire normal aux plans réticulaires, orienté vers l'intérieur du cristal. La figure 6 montre
que la loi de la réflexion est satisfaite, $\vec{n}$ étant la bissectrice :

$\bigl( \bigr) \bigl( \bigr)$
$\vec{u}_{i} \cdot \vec{n} = cos \frac{\theta}{2} , \vec{u}_{d} \cdot \vec{n} = -cos \frac{\theta}{2} .$

$----\rightarrow$
Soient $M_{1}$ un point diffusant d'un plan et $M_{2}$ un point du plan consécutif, avec $M_{1}M_{2} \cdot \vec{n} = a$ (les
plans sont distants de $a$). La différence de marche entre le rayon diffusé en $M_{2}$ et celui diffusé en $M_{1}$
vaut, comme en optique,
$----\rightarrow$
$\delta = (\vec{u}_{i} - \vec{u}_{d}) \cdot M_{1}M_{2}.$

Or $\vec{u}_{i} - \vec{u}_{d}$ est colinéaire à $\vec{n}$ — c'est exactement le contenu de la loi de la réflexion —, de sorte que
$----\rightarrow$
seule la composante normale de $M_{1}M_{2}$ intervient :

$\Bigl(----\rightarrow \Bigr) \bigl[ \bigl( \bigr) \bigl( \bigr)\bigr]$
$\delta = [(\vec{u}_{i} - \vec{u}_{d}) \cdot \vec{n}] M_{1}M_{2} \cdot \vec{n} = cos \frac{\theta}{2} + cos \frac{\theta}{2} a,$

$\bigl( \bigr)$
$\delta = 2acos \frac{\theta}{2}$

Ce résultat est indépendant de la position de $M_{2}$ dans son plan : c'est ce qui permet aux contributions
de tous les atomes d'un même plan de s'ajouter en phase.
Condition d'interférence constructive. Le faisceau diffracté est intense lorsque toutes les ondes
réfléchies par les plans successifs sont en phase, c'est-à-dire lorsque le déphasage $2\pi\delta/\lambda$ est un
multiple entier de $2\pi$ :
$\bigl( \bigr) \ast$
$2acos \frac{\theta}{2} = q \lambda, q \in \mathbb{N}$

C'est la condition de **Bragg**, ici écrite avec l'angle $\theta$ de l'énoncé : l'angle de rasance des rayons sur
les plans valant $90^{\circ} - \theta/2$, on retrouve la forme usuelle $2asin($ rasance$) = q\lambda$. $\square$

$\vec{n}$

$\frac{\theta}{2} \frac{\theta}{2}$

$\frac{M_{1}}{K}$ **plan** $\mathcal{P}_{1}$

$H$
$a$

**plan** $\mathcal{P}_{2}$
$M_{2}$

**Figure 6** – Interférence entre les « rayons électroniques » réfléchis par deux plans réticulaires
consécutifs distants de $a$. La normale $\vec{n}$ est la bissectrice des directions incidente et diffractée (loi
de la réflexion), chacune faisant l'angle $\theta/2$ avec elle. Le supplément de chemin parcouru par le
rayon inférieur est $HM_{2}+M_{2}K = 2acos(\theta/2)$ (tracé épais gris); $H$ et $K$, pieds des perpendiculaires
abaissées de $M_{1}$, sont les traces des plans d'onde.

**Commentaire du correcteur.** L'unique difficulté est de rattacher l'angle $\theta$ de l'énoncé à celui
qui intervient dans la formule de Bragg. La formule apprise en cours, $2asin\alpha = q\lambda$, fait intervenir
l'angle de rasance $\alpha$ entre le rayon et le plan; ici l'énoncé définit $\theta$ comme l'angle entre faisceau
incident et faisceau diffracté, et la figure 6 place $\theta/2$ entre chaque rayon et la normale. On a donc
$\alpha = 90^{\circ} - \theta/2$ et $sin\alpha = cos(\theta/2)$. Écrire $\delta = 2asin(\theta/2)$ — l'erreur la plus naturelle — donnerait
en Q22 $a \simeq 4\cdot10^{-10}$ m, soit $cos25^{\circ}/sin25^{\circ} \simeq 2,2$ fois la bonne valeur. Seconde exigence : la relation
demandée doit faire apparaître l'ordre $q$ entier, avec $q \geq 1$ ( $q = 0$ correspondrait à une longueur
d'onde infinie).

**Question 22**
$\sqrt{2m_{e}eV}$
**Stratégie.** Combiner la condition de **Bra** $\surd$ **g** (Q21) et $\lambda = h/$ (Q19, où $V$ joue le rôle
$\frac{g}{V}$
de $V_{A}$) : on obtient une relation linéaire entre et l'ordre $q$, ce qui explique le choix de l'abscisse.
On mesure ensuite non la position d'un pic, mais l'écart entre pics consécutifs, ce qui élimine toute
erreur systématique sur le repérage de l'ordre.
$\sqrt{V} \sqrt{V}\surd$
**Rédaction.** (a) Pourquoi en abscisse. D'après la Q19, $\lambda = h/ 2m_{e}eV$ : c'est , et non
$V$ , qui est inversement proportionnel à $\lambda$. En reportant dans la condition de la Q21, un maximum
d'intensité d'ordre $q$ est observé pour

$\bigl( \bigr) \sqrt{V_{q}}$
$2acos \frac{\theta}{2} = q \frac{h}{2m_{e}eV} \Leftarrow\Rightarrow \sqrt{2m_{e}e}= q \frac{h}{2acos(\theta/2)}\surd .$

$\{ \}\Delta\{ \}$

$\sqrt{V} \sqrt{V}$
Les maxima sont donc **équidistants sur l'axe des** , de pas constant $\Delta$ : porter en abscisse
rend la périodicité du phénomène immédiatement lisible, ce que ne ferait pas une abscisse en $V$ (les
pics s'y écarteraient comme $q^{2}$). C'est bien ce que montre la figure 7.

(b) Estimation de $a$. Sur la figure 7, on relève les abscisses des six maxima :
$\sqrt{V}$
$\simeq 8,0 ; 11,4 ; 14,7 ; 18,3 ; 21,2 ; 24,3.$

Le pas moyen s'obtient en divisant l'écart entre les extrêmes par le nombre d'intervalles :

$\Delta = \frac{24,3 - 8,0}{5} \simeq 3,3 V^{1/2}.$

D'où $a = \frac{h}{2cos(\theta/2) \Delta}\sqrt{2m_{e}e}$ , avec $\theta/2 = 25^{\circ}$ et $cos25^{\circ} = 0,91$. On calcule d'abord

$\sqrt{2m_{e}e} \sqrt{29 \cdot 10^{-50}}_{-31 -19}\surd -_{25}$
$= 2 \times 9,1 \cdot 10 \times 1,6 \cdot 10 = \simeq 5,4 \cdot 10$ (SI)$,$

puis
$\bigl( \bigr)\sqrt{2m_{e}e} -_{25} -_{25} -_{24}$
$2cos \frac{\theta}{2} \Delta \simeq 2 \times 0,91 \times 5,4 \cdot 10 \times 3,3 \simeq 32 \cdot 10 = 3,2 \cdot 10 ,$

$a \simeq \frac{6,6 \cdot 10^{-34}}{3,2 \cdot 10^{-24}} \simeq 2,0 \cdot 10^{-10} m, a \simeq 2 \cdot 10^{-10} m$

Commentaire de la valeur. $a \simeq 0,2$ nm est bien l'ordre de grandeur d'une distance entre plans
d'atomes dans un métal : le paramètre de la maille cubique à faces centrées du nickel vaut environ
$0,35$ nm, et l'écart entre plans denses en est une fraction, de l'ordre de $0,2$ nm. La valeur trouvée
est aussi quatre fois le rayon de Bohr de la Q12 ( $5 \cdot 10^{-11}$ m), ce qui est cohérent : un cristal
est un empilement d'atomes jointifs. C'est là le résultat historique de l'expérience — la longueur
d'onde de **de Broglie** des électrons de quelques centaines d'électronvolts est de l'ordre des distances
interatomiques, donc un cristal se comporte pour eux comme un réseau de diffraction, et l'onde de
matière est une réalité expérimentale. $\square$

maxima relevés sur la figure 7
$24 d_{roite} d_{e} p_{as} \Delta \simeq 3_{,3}$

év $20$
ele
r $16$
$V$
$\surd 12$

$8$

$1 2 3 4 5 6$
$\sqrt{V}$
indice $j$ du maximum (par croissant)
$\sqrt{V}$
**Figure 7** – Les maxima de la figu 7 de l'énoncé sont régulièrement espacés en : c'est la
$\frac{re}{V_{q}} 1/2 -10$
signature de la condition de Bragg $\surd = q\Delta$. Le pas $\Delta \simeq 3,3 V$ donne $a \simeq 2\cdot10$ m. La droite
ne passe pas par l'origine : le premier pic observé n'est pas l'ordre $q = 1$.

$\sqrt{V}$
**Remarque.** Seul le pas $\Delta$ est exploité, et c'est délibéré : le premier maximum est à $\simeq 8,0 \simeq$
$2,4\Delta$, qui n'est pas un multiple entier de $\Delta$. Lui attribuer l'ordre $q = 1$ donnerait $a \simeq 8 \cdot 10^{-11}$ m,
valeur trop petite d'un facteur $2,4$ pour une distance entre plans atomiques. Le décalage constant
observé — visible sur la figure ci-dessus, dont la droite ne passe pas par l'origine — traduit un
effet systématique dont l'énoncé ne demande pas l'analyse : le cristal n'est pas un milieu vide,
et à la traversée de sa surface l'électron subit un supplément d'énergie potentielle qui modifie sa
longueur d'onde à l'intérieur. La mesure par le pas est insensible à ce décalage, puisqu'elle procède
par différence entre ordres consécutifs : c'est elle qu'il faut employer.
$\sqrt{V}$
**ommentaire du correcteur.** Trois exigences. Le « pourquoi » se démontre par la relation
$\frac{C}{V_{q}}$
$\surd = q\Delta$, non par « parce que $\lambda$ dépend de ». La lecture graphique doit porter sur les axes réels
$\surd\frac{V}{V}$
de la figure 7 (abscisse graduée de $0$ à $25$ en , maxima entre $8$ et $24,5$) et non sur une estimation
à vue. Enfin, l'énoncé demande un seul chiffre significatif : c'est l'aveu que la lecture graphique ne
supporte pas mieux, et une invitation à la méthode robuste (le pas) plutôt qu'à la méthod $\surd$ e agile
$\surd \frac{fr}{V}$
(un pic isolé et un ordre supposé). Contrôle d'homogénéité indispensable ici : $h/( 2m_{e}e )$ est
$\surd$
bien une longueur, puisque $2m_{e}eV$ est une impulsion.

**III.D — Retour sur l'atome d'hydrogène**

**Question 23**

**Stratégie.** La densité radiale s'obtient en intégrant la densité volumique de probabilité sur la
sphère de rayon $r$ : c'est l'origine du facteur $4\pi r^{2}$, qui change tout par rapport à $\vert f(r)\vert^{2}$. La constante
$\psi_{0}$ se détermine par normalisation, à l'aide de l'intégrale $\int_{0}^{\infty} x^{2}e^{-x}dx = 2$ fournie.

**Rédaction.** (a) Expression de $\rho$. La probabilité de trouver l'électron dans la coquille comprise
entre les sphères de rayons $r$ et $r + dr$ s'obtient en intégrant $\vert\Psi\vert^{2}d\tau$ avec $d\tau = r^{2} sin\theta dr d\theta d\varphi$. Or
$\vert_{\frac{\Psi}{va}}(\vec{r},t)\vert^{2} = \vert f(r)\vert^{2} = \psi_{0}^{2}e^{-2r/R}$ ne dépend ni de $\theta$ ni de $\varphi$ : l'intégration angulaire se factorise et
ut $4\pi$ (intégrale fournie), d'où

$d\mathbb{P} = \psi_{0}^{2}e^{-2r/R} r^{2}dr \int_{\theta=0}^{\pi}\int_{\varphi=0}^{2\pi}sin\theta d\theta d\varphi = 4\pi\psi_{0}^{2} r^{2}e^{-2r/R} dr, \rho(r) = 4\pi\psi_{0}^{2} r^{2}e^{-2r/R}.$

La normalisation $\int_{0}^{+\infty} \rho(r)dr = 1$ (l'électron est quelque part) détermine $\psi_{0}$. Avec le changement de
variable affine $x = 2r/R$, soit $dr = \frac{R}{2}dx$ :

$\int_{0}^{+\infty} r e dr = \frac{R}{2} \int_{0}^{3 +\infty} x e dx = \frac{R^{3}}{8} \times 2 = \frac{R^{3}}{4},$
$2 -_{2r/R} \bigl( \bigr) 2 -_{x}$

donc $4\pi\psi_{0}^{2} \cdot R^{3}/4 = 1$, soit $\psi_{0}^{2} = 1/(\pi R^{3})$ et

$\rho(r) = \frac{4}{R^{3}} r^{2} e^{-2r/R} (r \geq 0)$

Homogénéité : $\rho$ est bien en $L^{-1}$, comme il se doit pour une densité de probabilité par unité de
longueur.
(b) Allure et interprétation de $R$. $\rho$ est positive, nulle en $r = 0$, et

$\rho (r) = \frac{4}{R^{3}} e 2r - \frac{2r^{2}}{R} = \frac{8r}{R^{3}} e 1 - \frac{r}{R} ,$
$\prime -_{2r/R} \bigl( \bigr) -_{2r/R} \Bigl( \Bigr)$

strictement positive sur $]0,R[$ et strictement négative sur $]R,+\infty[$ : $\rho$ croît puis décroît, avec un
maximum global unique en $r = R$, de valeur $\rho(R) = 4e^{-2}/R \simeq 0,54/R$; enfin $\rho(r) \rightarrow 0$ quand
$r \rightarrow +\infty$ (croissances comparées). D'où l'interprétation :

$R$ est la distance électron–noyau la plus probable

Ce n'est pas un rayon d'orbite : l'électron n'a pas de position définie, il est décrit par un nuage de
probabilité qui s'étend de $0$ à l'infini, et $R$ n'en repère que le maximum. $\square$

$R\rho(r)$

$4e^{-2}$

$R 2R 3R 4R 5R r$

**Figure 8** – Densité radiale de probabilité $\rho(r) = \frac{4}{R^{3}}r^{2}e^{-2r/R}$ ; l'axe des abscisses est gradué en

multiples de $R$, l'axe des ordonnées en unités de $1/R$. Nulle en $r = 0$ à cause du facteur $r^{2}$ (la
coquille y est d'épaisseur nulle), maximale en $r = R$, elle décroît ensuite exponentiellement : $R$ est
la distance la plus probable, non un rayon d'orbite.

**Commentaire du correcteur.** Le piège central est d'oublier le facteur $4\pi r^{2}$ et de tracer $\vert f(r)\vert^{2}$,
décroissante depuis $r = 0$ : on conclut alors que la position la plus probable est sur le noyau,
contresens que la question cherche à débusquer. La distinction entre densité volumique de probabilité
(maximale en $0$) et densité radiale (maximale en $R$) doit être explicite. Second point : la normalisation
n'est pas optionnelle, puisque l'énoncé demande $\rho$ « en fonction de $R$ et $r$ » — donc sans $\psi_{0}$. Enfin le
tracé doit porter les informations utiles : tangente horizontale à l'origine, maximum situé en $r = R$,
décroissance exponentielle.

**Question 24**

**Stratégie.** Injecter $f(r) = \psi_{0}e^{-r/R}$ dans l'équation de **Schrödinger** stationnaire à trois dimensions, avec le laplacien sphérique fourni (seul le terme radial subsiste, par symétrie). L'égalité
devant valoir pour tout $r > 0$, on identifie séparément les termes en $1/r$ et les termes constants :
c'est cette identification qui détermine $R$ et $E$.

**Rédaction.** L'électron est soumis à l'énergie potentielle coulombienne de la Q6, $V (r) =$
$-e^{2}/(4\pi\epsilon_{0}r)$. L'équation de **Schrödinger** stationnaire s'écrit, pour une fonction d'onde à symétrie
sphérique,
$-\frac{\hslash^{2}}{2m_{e}}\Delta f + V (r)f = Ef, \Delta f = \frac{1}{r^{2}} \frac{\partial}{\partial r} r \frac{\partial f}{\partial r}$
$\bigl( 2 \bigr)$

(les dérivées en $\theta$ et $\varphi$ du laplacien fourni sont nulles, $f$ ne dépendant que de $r$). Avec $f = \psi_{0}e^{-r/R}$ :

$\frac{\partial f}{\partial r} = -\frac{f}{R}, r \frac{\partial f}{\partial r} = -\frac{\psi_{0}}{R}r e , \frac{\partial}{\partial r} r \frac{\partial f}{\partial r} = -\frac{\psi_{0}}{R} 2r - \frac{r^{2}}{R} e ,$
$2 2 -_{r/R} \bigl( 2 \bigr) \bigl( \bigr) -_{r/R}$

$\Delta f = \frac{1}{r^{2}} -\frac{\psi_{0}}{R} 2r - \frac{r^{2}}{R} e = \frac{1}{R^{2}} - \frac{2}{Rr} f.$
$\bigl( \bigr)\bigl( \bigr) -_{r/R} \bigl( \bigr)$

En reportant et en simplifiant par $f /= 0$ (l'exponentielle ne s'annule pas), il vient, pour tout $r > 0$ :

$-\frac{\hslash^{2}}{2m_{e}R^{2}} + \frac{\hslash^{2}}{m_{e}R} \cdot \frac{1}{r} - \frac{e^{2}}{4\pi\epsilon_{0}} \cdot \frac{1}{r} = E.$

Le membre de droite est constant; la fonction $r \mapsto 1/r$ n'étant pas constante sur $]0,+\infty[$, son
coefficient doit être nul, et le terme constant doit valoir $E$. D'où le système

$\frac{\hslash^{2}}{m_{e}R} = \frac{e^{2}}{4\pi\epsilon_{0}}$ et $E = -\frac{\hslash^{2}}{2m_{e}R^{2}}.$

La première équation donne, avec $\hslash = h/2\pi$,

$R = \frac{4\pi\epsilon_{0}\hslash}{m_{e}e^{2}} = \frac{4\pi\epsilon_{0}}{m_{e}e^{2}} \cdot \frac{h^{2}}{4\pi^{2}}, R = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}}$
$2 2$

et la seconde, en y reportant $R$,

$\bigl( 2 \bigr)^{2} 4 4$
$E = -\frac{\hslash^{2}}{2m_{e}} \frac{m_{e}e}{4\pi\epsilon_{0}\hslash^{2}} = -\frac{m_{e}e}{2(4\pi\epsilon_{0})^{2}\hslash^{2}}, E = -\frac{m_{e}e}{8\epsilon^{2}h^{2}} = -E_{0} \simeq -13,5 eV$

$0$

**Comparaison au modèle de Bohr.** Ces deux résultats sont **exactement** ceux de la Q11 pour $n = 1$ :
$R = r_{c}(1) = r_{c,min} \simeq 5 \cdot 10^{-11}$ m et $E = E_{c}(1) = -E_{0}$. L'équation de **Schrödinger** redonne donc,
sans aucune hypothèse **ad hoc** de quantification, le rayon et l'énergie de l'état fondamental postulés
par **Bohr** — la quantification y émerge des conditions imposées à la fonction d'onde (ici, être
normalisable, donc décroître à l'infini), et non d'une règle ajoutée à la main.
L'interprétation, en revanche, est radicalement différente. Chez **Bohr**, $r_{c}(1)$ est le rayon d'une
orbite circulaire, donc d'une trajectoire; ici, $R$ n'est que la distance la plus probable (Q23) d'un
électron délocalisé, sans trajectoire ni position définie. Deux théories peuvent prédire les mêmes
nombres et décrire des mondes différents. $\square$

**Commentaire du correcteur.** La question repose entièrement sur un argument d'identification : « ceci est vrai pour tout $r > 0$, donc le coefficient de $1/r$ est nul ». Cet argument doit être
écrit; sans lui, on ne dispose que d'une équation pour deux inconnues et l'on est tenté d'aller chercher $R$ ailleurs (en recopiant par exemple le résultat de la Q11), ce qui vide la question de son
contenu et ruine la comparaison demandée. Deux fautes de calcul guettent : oublier le $r^{2}$ intérieur
du laplacien sphérique (le terme $2/(Rr)$ en provient) et confondre $\hslash$ et $h$ dans le passage au résultat
final. Contrôle : $E$ doit être négatif, c'est un état lié.

**Question 25**

**Stratégie.** $\langle V \rangle$ est la moyenne de $V (r)$ pondérée par la densité radiale $\rho$ de la Q23; l'intégrale
se ramène à $\int_{0}^{\infty} xe^{-x}dx = 1$, fournie. On obtient ensuite $\langle K\rangle$ par différence, puisque $E = \langle K\rangle+\langle V \rangle$
et que $E$ est connue par la Q24 — c'est la voie que l'énoncé impose.
**Rédaction.** (a) Énergie potentielle moyenne. Par définition de la densité de probabilité $\rho$,

$\langle V \rangle = \int_{0}^{+\infty} V (r)\rho(r)dr = -\frac{e^{2}}{4\pi\epsilon_{0}} \cdot \frac{4}{R^{3}} \int_{0}^{+\infty} \frac{1}{r} r^{2}e^{-2r/R} dr = -\frac{e^{2}}{4\pi\epsilon_{0}} \cdot \frac{4}{R^{3}} \int_{0}^{+\infty} r e^{-2r/R}dr.$

L'intégrale converge : l'intégrande est continue sur $]0,+\infty[$, prolongeable par continuité en $0$ (le $1/r$
de $V$ est compensé par l'un des deux $r$ de $\rho$), et négligeable devant $1/r^{2}$ en $+\infty$. Avec $x = 2r/R$ :

$\int_{0}^{+\infty} r e dr = \frac{R}{2} \int_{0}^{2 +\infty} xe dx = \frac{R^{2}}{4} \times 1 = \frac{R^{2}}{4},$
$-_{2r/R} \bigl( \bigr) -_{x}$

d'où
$\langle V \rangle = -\frac{e^{2}}{4\pi\epsilon_{0}} \cdot \frac{4}{R^{3}} \cdot \frac{R^{2}}{4} =\Rightarrow \langle V \rangle = -\frac{e^{2}}{4\pi\epsilon_{0}R}$

C'est l'énergie potentielle qu'aurait l'électron s'il était exactement à la distance $R$. Or la Q24 a établi
$\hslash^{2}/(m_{e}R) = e^{2}/(4\pi\epsilon_{0})$, donc

$\langle V \rangle = -\frac{\hslash^{2}}{m_{e}R^{2}} = 2 \times -\frac{\hslash^{2}}{2m_{e}R^{2}} = 2E, \langle V \rangle = 2E = -2E_{0} \simeq -27 eV$
$\bigl( \bigr)$

(b) Énergie cinétique moyenne. L'énergie totale est la somme des énergies cinétique et potentielle
moyennes, $E = \langle K\rangle + \langle V \rangle$, d'où

$\langle K\rangle = E - \langle V \rangle = E - 2E = -E, \langle K\rangle = -E = +E_{0} \simeq +13,5 eV$

Commentaire. Trois observations. (i) $\langle K\rangle > 0$, comme il se doit pour une énergie cinétique : le
résultat est cohérent. (ii) On obtient $\langle K\rangle = -\frac{1}{2}\langle V \rangle$, c'est-à-dire exactement la relation que vérifie
l'orbite circulaire du modèle de Bohr (Q9 : $E_{c} = \frac{1}{2}E_{p}(r_{c}) = -p_{c}^{2}/2m_{e}$) et, plus généralement, tout
mouvement lié dans un champ newtonien. La description ondulatoire, bien que non trajectorielle,
reproduit donc la même répartition énergétique que la description classique. (iii) $\langle K\rangle = E_{0}$ est aussi
l'énergie qu'il faut fournir pour ioniser l'atome : arracher l'électron revient à lui apporter $-E = E_{0}$.
C'est l'équilibre entre l'attraction coulombienne, qui tend à confiner l'électron, et le coût cinétique
du confinement — plus le nuage est resserré, plus $\langle K\rangle$ est grand — qui fixe la taille $R$ de l'atome et,
finalement, celle de toute la matière. $\square$

**Commentaire du correcteur.** La moyenne se prend avec la densité radiale $\rho$ de la Q23, pas
avec $\vert f\vert^{2}$ : même vigilance qu'en Q23, l'oubli du $4\pi r^{2}$ donne un facteur faux. L'énoncé impose la
voie pour $\langle K\rangle$ (« en déduire [...] à partir de la valeur de son énergie totale $E$ ») : calculer $\langle K\rangle$ par
une intégrale de $-\hslash^{2}\Delta/2m_{e}$ n'est pas la méthode demandée et exigerait des outils qui ne sont pas
au programme. Enfin, la convergence de l'intégrale se vérifie avant de l'évaluer — il n'y a pas de
divergence en $0$, mais cela se dit.
