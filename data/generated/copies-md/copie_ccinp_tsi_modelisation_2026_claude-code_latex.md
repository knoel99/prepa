# Corrigé — Épreuve de Modélisation

Concours Commun INP (CCINP), session 2026 — filière TSI

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le programme officiel de la filière TSI (mathématiques TSI2
et sciences industrielles de l'ingénieur, millésime 2021) et sur les pièges intrinsèques de la question,
jamais sur une statistique ou une remarque de jury.

**Thème et fil directeur.** Le sujet suit un seul objet, le robot serpentiforme aquatique NATRIX
(tête, cou, six modules ARIM à deux degrés de liberté, queue passive), et le décline en trois parties
rigoureusement indépendantes qui parcourent presque tout le programme de TSI2. La **partie I**
descend l'échelle des modèles pour un seul flotteur : d'abord sa géométrie (le profil extérieur $R_{e}$ est
une fonction $2\pi$-périodique qu'on décompose en série de Fourier, puis qu'on identifie sur un nuage de
points par moindres carrés), ensuite son équilibre statique (poids contre poussée d'Archimède, bras
de redressement $GZ$, énergie potentielle de basculement), enfin sa dynamique asservie (matrices
d'inertie, théorème du moment dynamique, linéarisation autour de $\theta = 0$, moteur à courant continu,
schéma-blocs et précision de l'asservissement). La **partie II** quitte la mécanique pour l'algèbre :
l'espace des configurations de la tête est le groupe $SE(3)$, dont on vérifie la structure de groupe et
dont on décode les éléments (matrices orthogonales, axe et angle d'une rotation de $\mathbb{R}^{3}$), avant une
brève étude de fonction pour la loi de mouvement du simulateur. La **partie III** referme la boucle sur
la stabilité du roulis : un pendule simple à base mobile fournit d'abord une résonance forcée classique,
puis l'équation de Mathieu $\ddot{\theta}+ \omega^{2}\theta = -\omega^{2}\delta cos(2\Omega t)\theta$ fournit une résonance paramétrique, traitée
d'abord par perturbation naïve (et son terme séculaire), puis par la méthode de Poincaré–Lindstedt,
dont le critère de stabilité se lit finalement sur les valeurs propres d'une matrice $2 \times 2$.

**Carte stratégique.** Sans rapport de jury disponible, l'ordre de traitement conseillé se déduit de la
structure interne du sujet :
— Les trois parties sont explicitement indépendantes : on peut composer dans l'ordre qu'on veut.
La partie II est la plus rentable pour un candidat solide en algèbre (Q18 à Q29 sont douze
questions courtes, presque toutes du cours appliqué); la partie III est la plus longue mais aussi
la plus guidée (Q41 à Q46 sont une succession de « montrer que » où le résultat est donné, donc
rattrapables même en cas de blocage).
— À l'intérieur de la partie I, la sous-partie I.1 (Q1 à Q7) est purement mathématique et ne dépend
de rien; I.2 (Q8, Q9) est courte et très rentable; I.3 (Q10 à Q17) est la plus technique de la copie
e $\rightarrow$ t eQn1ch4a $\rightarrow$ îneQm15éc $\rightarrow$ aniQqu1e7.du solide puis automatique — la seule vraie dépendance interne est Q13

— Les questions les plus coûteuses en temps sont **Q17** (fonction de transfert en boucle ouverte
avec une boucle interne de force contre-électromotrice, puis discussion de précision), **Q25** (angle
orienté d'une rotation de $\mathbb{R}^{3}$, où le signe se paye) et **Q46** (conditions initiales à imposer ordre
par ordre en $\delta$). Elles méritent d'être gardées pour la fin d'une partie, pas d'être attaquées en
premier.
— Les questions Q31, Q32 et Q9 demandent des tracés : les préparer au brouillon, les faire proprement, et surtout légender les points remarquables — c'est là que se joue la différence entre un
croquis et une réponse.

— L'énoncé autorise expressément à admettre un résultat pour continuer. En partie III, admettre
Q45 permet de traiter Q46; admettre Q47 permet de traiter Q48 à Q52. Il ne faut donc jamais
abandonner une sous-partie sur un blocage isolé.
## Partie I — Modélisation et stabilisation d'un flotteur

I.1 — Géométrie d'un flotteur

**Question 1**

**Stratégie.** Deux ingrédients seulement : la continuité sur un segment (donc sur un compact,
d'où le théorème des bornes atteintes) et la périodicité, qui transporte le résultat de $[0,2\pi]$ à $\mathbb{R}$ tout
entier.
**Rédaction.** La fonction $R_{e}$ est continue sur $\mathbb{R}$, donc en particulier sur le segment $[0,2\pi]$. D'après
le théorème des bornes atteintes, $R_{e}$ est bornée sur $[0,2\pi]$ et y atteint ses bornes : il existe $\theta_{-},\theta_{+} \in$
$[0,2\pi]$ tels que, en posant $m = R_{e}(\theta_{-})$ et $M = R_{e}(\theta_{+})$,

$\forall\theta \in [0,2\pi], m \leqslant R_{e}(\theta) \leqslant M.$

Soit maintenant $\theta \in \mathbb{R}$ quelconque. En posant $k = \bigl\lfloor\frac{\theta}{2\pi}\bigr\rfloor \in \mathbb{Z}$ et $\theta_{0} = \theta - 2k\pi$, on a $\theta_{0} \in [0,2\pi[\subset$

$[0,2\pi]$, et la $2\pi$-périodicité donne $R_{e}(\theta) = R_{e}(\theta_{0}) \in [m,M]$. Donc $R_{e}$ est bornée sur $\mathbb{R}$, par les mêmes
bornes, et ces bornes y sont encore atteintes (en $\theta_{\pm}$).

$R_{e}$ est bornée sur $\mathbb{R},$ et $m_{\theta\in}i_{\mathbb{R}}nR_{e}(\theta) = min R_{e}$ existe.
$[0,2\pi]$

$\square$

**Commentaire du correcteur.** La question paraît anodine mais elle prépare la ligne suivante
de l'énoncé, qui écrit $R_{i} < min_{\theta\in\mathbb{R}} R_{e}(\theta)$ : ce minimum doit être atteint, pas seulement être une
borne inférieure. Une réponse complète dit donc « bornes atteintes », pas seulement « bornée ».
Erreur classique : invoquer « continue donc bornée », ce qui est faux sur $\mathbb{R}$ (contre-exemple $x \mapsto x$,
ou $tan$ sur son domaine); c'est la compacité du segment qui fait tout le travail, et la périodicité qui
la rend exploitable partout. Autre maladresse fréquente : écrire $\theta_{0} \in [0,2\pi]$ sans dire comment on
l'obtient — la partie entière rend l'argument rigoureux en une ligne.

**Question 2**

**Stratégie.** Question de cours : restituer les coefficients trigonométriques dans la convention du
programme ( $a_{0}$ = valeur moyenne), en prenant garde à la période $T = 2\pi$, donc $\omega = 2\pi/T = 1$.
**Rédaction.** La fonction $R_{e}$ est continue (donc continue par morceaux) et $T$-périodique avec
$T = 2\pi$, si bien que la pulsation vaut $\omega = \frac{2\pi}{T} = 1$. Ses coefficients de Fourier trigonométriques sont

$a_{0} = \frac{1}{2\pi} \int_{0}^{2\pi} R_{e}(\theta)d\theta, \forall k \in \mathbb{N}^{\ast}, a_{k} = \frac{1}{\pi} \int_{0}^{2\pi} R_{e}(\theta)cos(k\theta)d\theta, b_{k} = \frac{1}{\pi} \int_{0}^{2\pi} R_{e}(\theta)sin(k\theta)d\theta.$

Les intégrandes étant $2\pi$-périodiques, l'intervalle d'intégration peut être remplacé par n'importe quel
intervalle de longueur $2\pi$, en particulier $[-\pi,\pi]$ :

$a_{0} = \frac{1}{2\pi} \int_{-\pi}^{\pi} R_{e}, a_{k} = \frac{1}{\pi} \int_{-\pi}^{\pi} R_{e}(\theta)cos(k\theta)d\theta, b_{k} = \frac{1}{\pi} \int_{-\pi}^{\pi} R_{e}(\theta)sin(k\theta)d\theta$

$\square$

**Commentaire du correcteur.** Deux pièges de convention, tous deux sanctionnables. Le premier est le facteur de $a_{0}$ : le programme TSI le définit comme la valeur moyenne sur une période, donc
$\frac{1}{T} \int_{0}^{T}$, alors que $a_{k}$ pour $k \geqslant 1$ porte un facteur $\frac{2}{T}$. Écrire $a_{0} = \frac{1}{\pi} \int_{0}^{2\pi} R_{e}$ double la valeur moyenne et
fausse tout le reste de la sous-partie. Le second est la cohérence avec la somme partielle $S_{N}$ imposée
par l'énoncé : c'est bien la convention ci-dessus qui rend $S_{N}$ égale à la projection orthogonale de $R_{e}$
sur le sous-espace engendré par les $cos(k\theta),sin(k\theta)$. Signaler que le domaine d'intégration peut être
translaté n'est pas cosmétique : c'est ce qui permet, en Q4, d'exploiter la parité sur $[-\pi,\pi]$.

**Question 3**

**Stratégie.** Traduire la symétrie géométrique du profil (une réflexion du plan) en une relation
fonctionnelle sur $R_{e}$, en regardant l'action de cette réflexion sur les coordonnées polaires.
**Rédaction.** La symétrie orthogonale $s$ par rapport à la droite $(O,\vec{x})$ envoie le point de coordonnées polaires $(\rho,\theta)$ sur le point de coordonnées polaires $(\rho,-\theta)$ : elle conserve la distance à $O$ et
change $\theta$ en $-\theta$.
Le profil extérieur est l'ensemble $\mathcal{C} = \{M(\rho,\theta) \vert \rho = R_{e}(\theta), \theta \in [0,2\pi]\}$. Alors

$s(\mathcal{C}) = \{M(R_{e}(\theta),-\theta) \vert \theta \in \mathbb{R}\} = \{M(R_{e}(-\varphi),\varphi) \vert \varphi \in \mathbb{R}\},$

et $s(\mathcal{C}) = \mathcal{C}$ si et seulement si, pour tout $\varphi$, $R_{e}(-\varphi) = R_{e}(\varphi)$ (unicité du rayon associé à un angle,
puisque $R_{e}$ est une fonction). D'où :

le profil est symétrique par rapport à $(O,\vec{x}) \Leftarrow\Rightarrow R_{e}$ est paire.

En conséquence immédiate, pour tout $k \in \mathbb{N}^{\ast}$, $\theta \mapsto R_{e}(\theta)sin(k\theta)$ est impaire et $2\pi$-périodique, donc
$b_{k} = \frac{1}{\pi} \int_{-\pi}^{\pi} R_{e} sin(k\theta)d\theta = 0$. $\square$

**Commentaire du correcteur.** La difficulté est de ne pas confondre la symétrie de la courbe
dans le plan avec une symétrie du graphe de $R_{e}$ vue comme fonction de $\theta$. La rédaction gagnante
décrit explicitement l'action de la réflexion sur le couple $(\rho,\theta)$, puis conclut par double inclusion ou
par unicité. Ajouter la conséquence « $b_{k} = 0$ » sans y être invité est exactement ce qui prépare Q4 :
c'est le genre d'initiative qui distingue une copie qui suit le fil du sujet d'une copie qui répond au
coup par coup. Piège de signe : la symétrie par rapport à $(O,\vec{y})$, elle, s'écrirait $R_{e}(\pi - \theta) = R_{e}(\theta)$
— la confusion est fréquente.

**Question 4**

**Stratégie.** Utiliser la nullité des $b_{k}$ démontrée en Q3, puis réduire l'intervalle d'intégration de
$a_{k}$ par parité.
**Rédaction.** Supposons $R_{e}$ paire. D'après Q3, $b_{k} = 0$ pour tout $k \in \mathbb{N}^{\ast}$. De plus,
$\theta \mapsto R_{e}(\theta)cos(k\theta)$ est paire, donc

$a_{k} = \frac{1}{\pi} \int_{-\pi}^{\pi} R_{e}(\theta)cos(k\theta)d\theta = \frac{2}{\pi} \int_{0}^{\pi} R_{e}(\theta)cos(k\theta)d\theta (k \geqslant 1), a_{0} = \frac{1}{\pi} \int_{0}^{\pi} R_{e}(\theta)d\theta.$

La somme partielle se réduit donc à une somme de cosinus :

$S_{N}(\theta) = a_{0} + \sum_{k=1}^{N-1}a_{k} cos(k\theta), a_{0} = \frac{1}{\pi} \int_{0}^{\pi} R_{e}, a_{k} = \frac{2}{\pi} \int_{0}^{\pi} R_{e}(\theta)cos(k\theta)d\theta$

$\square$

**Commentaire du correcteur.** La cohérence avec l'exemple numérique de Q6 est une vérification gratuite qu'il faut faire et mentionner : la fonction proposée $R_{e}(\theta) = 54,42 - 1,56cos\theta -$
$1,71cos2\theta+2,91cos3\theta-1,47cos4\theta$ ne contient que des cosinus, donc le profil réel des flotteurs NA-
TRIX est bien supposé symétrique par rapport à $(O,\vec{x})$ — c'est exactement l'hypothèse qui servira
en Q7 et en Q10. Attention au comptage : la somme s'arrête à $N - 1$, donc les « $N$ paramètres »
de Q6 sont $a_{0},a_{1},...,a_{N-1}$, soit bien $N$ nombres (avec $N = 5$ dans l'exemple : $54,42$, $-1,56$, $-1,71$,
$2,91$, $-1,47$). Une copie qui annonce $2N - 1$ paramètres a oublié la parité.

**Question 5**

**Stratégie.** Restituer l'énoncé exact du théorème de Dirichlet du programme, puis l'appliquer à
$R_{e}$ — en signalant que l'hypothèse « de classe $\mathscr{C}^{1}$ par morceaux » n'est pas donnée par l'énoncé et
doit être ajoutée.
**Rédaction.** Théorème de Dirichlet. Si $f$ est une fonction $T$-périodique et de classe $\mathscr{C}^{1}$ par
morceaux sur $\mathbb{R}$, alors sa série de Fourier converge en tout point $t$ de $\mathbb{R}$ et

$n_{\rightarrow}lim_{+\infty}S_{n}(f)(t) = \frac{1}{2}_{h}li_{\rightarrow}m_{0}\bigl(f(t + h) + f(t - h)\bigr),$

c'est-à-dire vers la régularisée de $f$ en $t$. Si de plus $f$ est continue, la régularisée coïncide avec $f$ et
la série de Fourier converge en tout point vers $f$.
Application à $R_{e}$. L'énoncé suppose $R_{e}$ continue et $2\pi$-périodique. Cette seule hypothèse ne suffit
pas : il faut supposer en outre $R_{e}$ de classe $\mathscr{C}^{1}$ par morceaux — hypothèse parfaitement légitime
pour un profil de flotteur usiné, décrit par un nombre fini d'arcs réguliers. Sous cette hypothèse
supplémentaire :
$\forall\theta \in \mathbb{R}, S_{N}(\theta) -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow R_{e}(\theta)$

puisque $R_{e}$ est continue, donc égale à sa régularisée en tout point. $\square$

**Commentaire du correcteur.** C'est la question où l'énoncé est incomplet, et la consigne
liminaire (« si un candidat est amené à repérer ce qui peut lui sembler être une erreur d'énoncé, il
le signalera sur sa copie ») invite explicitement à le dire. Énoncer Dirichlet sans son hypothèse $\mathscr{C}^{1}$
par morceaux, ou l'appliquer à $R_{e}$ en la supposant seulement continue, est une faute de cours : il
existe des fonctions continues $2\pi$-périodiques dont la série de Fourier diverge en un point. La réponse
complète fait trois choses : (i) énoncer le théorème général, (ii) constater que l'hypothèse manque,
(iii) l'ajouter en la justifiant physiquement, puis conclure. Ne pas invoquer la convergence normale :
elle relève du théorème de Dirichlet « fort » ( $f$ continue et $\mathscr{C}^{1}$ par morceaux), qui n'est pas au
programme de TSI sous cette forme.

**Question 6**

**Stratégie.** Le modèle est linéaire en ses paramètres : on écrit le problème sous forme matricielle
$Mc \simeq r$ avec $m$ équations et $N$ inconnues, $m \gg N$ ; il n'a en général pas de solution exacte, on le
résout donc au sens des **moindres carrés**.
**Rédaction.** On cherche $c = (a_{0},a_{1},...,a_{N-1})^{\top} \in \mathbb{R}^{N}$ (cas pair, cf. Q4) tel que $R_{e}(\theta_{i}) \simeq r_{i}$ pour
$1 \leqslant i \leqslant m$. Comme $R_{e}$ dépend linéairement de $c$, on pose la matrice de conception (ou matrice du
modèle)

$\left(11 ccooss\left(\theta\theta_{2}^{1}\right) ccooss\left(22\theta\theta_{2}^{1}\right) \cdot\cdot\cdot\cdot\cdot\cdot ccooss\left(\left(NN -- 11\right)\theta\theta_{2}^{1}\right)\right) \left(r_{1} \right)$

$M = \left(\left($... ... ... ... $\right)\right) \in \mathcal{M}m,N(\mathbb{R}), r = \left($ ... $\right).$

$1 cos(\theta_{m}) cos(2\theta_{m}) \cdot\cdot\cdot cos\bigl((N - 1)\theta_{m}\bigr) r^{m}$

Le système $Mc = r$ est surdéterminé ( $m \gg N$) et n'a pas de solution en général (les mesures sont
bruitées). On cherche donc $c$ minimisant l'erreur quadratique

$J(c) = \Vert Mc - r\Vert^{2} = \sum_{i=1}^{m}\bigl(R_{e}(\theta_{i}) - r_{i}\bigr)^{2}.$

Minimiser $J$ revient à chercher le projeté orthogonal de $r$ sur $Im(M)$ : $Mc$ est ce projeté si et
seulement si $r - Mc \perp Im(M)$, c'est-à-dire $M^{\top}(r - Mc) = 0$, d'où les équations normales

$M^{\top}M c = M^{\top}r,$ soit $c = (M^{\top}M)^{-1}M^{\top}r$ si $rg(M) = N$

La famille d'algorithmes est celle des moindres carrés linéaires (régression linéaire multiple) :
en pratique on ne forme pas $(M^{\top}M)^{-1}$ (mal conditionné) mais on résout le système normal par
factorisation de Cholesky, ou directement $Mc \simeq r$ par factorisation $QR$ ou par décomposition en
valeurs singulières (SVD). En Python :

`import numpy as np`
```
def identifier_profil(theta, r, N):
"""Identifie a_0, ..., a_{N-1} tels que
R_e(t) = a_0 + sum_{k=1}^{N-1} a_k cos(k t)
approche au mieux le nuage (theta_i, r_i) au sens des moindres carres.
theta : angles en radians (tableau de taille m)
r : rayons mesures (tableau de taille m)
"""
theta = np.asarray(theta, dtype=float)
r = np.asarray(r, dtype=float)
# matrice de conception : colonne k = cos(k * theta), k = 0..N-1
M = np.column_stack([np.cos(k * theta) for k in range(N)])
# resolution au sens des moindres carres (SVD, numeriquement stable)
c, residus, rang, valeurs_sing = np.linalg.lstsq(M, r, rcond=None)
return c
```
`def evaluer_profil(c, t):`
```
"""Evalue R_e(t) une fois les coefficients c identifies."""
return sum(c[k] * np.cos(k * np.asarray(t)) for k in range(len(c)))
```
`if __name__ == "__main__":`
```
# verification sur le profil donne par l'enonce (N = 5)
c_ref = np.array([54.42, -1.56, -1.71, 2.91, -1.47])
theta = np.linspace(0.0, 2.0 * np.pi, 400, endpoint=False)
r = evaluer_profil(c_ref, theta)
print(identifier_profil(theta, r, 5)) # retrouve c_ref
```
Variante. Si les $\theta_{i}$ sont régulièrement répartis sur une période, on peut aussi approcher directement
les intégrales de Q2 par la méthode des rectangles : $a_{k} \simeq \frac{2}{m} \sum_{i=1}^{m} r_{i} cos(k\theta_{i})$ et $a_{0} \simeq \frac{1}{m} \sum_{i} r_{i}$ ; c'est
la transformée de Fourier discrète, et on montre qu'elle coïncide alors exactement avec la solution
des moindres carrés (les colonnes de $M$ sont orthogonales). $\square$

Profil identifié $R_{e}(\theta)$ ( $N = 5$) et cercle intérieur $R_{i}$
$\vec{y}$
$60$

$40$

$20$
)
m $\vec{x}$
m( $0$
$O$
$y$
$-20$

$-40$

$-60$
$-60 -40 -20 0 20 40 60$
$x$ (mm)

**Commentaire du correcteur.** L'énoncé demande explicitement « la famille d'algorithmes » :
la réponse attendue est moindres carrés (ou, plus largement, optimisation d'un critère quadratique),
pas le nom d'une fonction de bibliothèque. L'erreur la plus coûteuse consiste à proposer une interpolation — chercher une courbe passant exactement par les $m$ points : c'est impossible avec
$N \ll m$ paramètres, et ce serait de toute façon absurde sur des mesures bruitées. Deuxième point
qui distingue une réponse complète : dire pourquoi les moindres carrés sont légitimes ici, à savoir
la linéarité du modèle en $(a_{k})$ — s'il avait fallu identifier aussi les pulsations, le problème serait
devenu non linéaire et aurait relevé d'algorithmes itératifs (Gauss–Newton, Levenberg–Marquardt).
Enfin, l'interprétation « projeté orthogonal » relie la question au programme lui-même, qui présente
la somme de Fourier partielle exactement comme une projection orthogonale : c'est le même objet
vu en discret.

**Question 7**

**Stratégie.** Invoquer les plans de symétrie matérielle : le centre d'inertie d'un solide homogène
appartient à tout plan de symétrie du solide. Ici il y en a deux, et leur intersection est la droite
cherchée.
**Rédaction.** Le flotteur est supposé homogène (masse volumique uniforme) et son domaine matériel est $\mathcal{D} = \{\rho\vec{e}_{r}(\theta) + z\vec{z} \vert \rho \in [R_{i},R_{e}(\theta)], \theta \in [0,2\pi], z \in [-\ell/2,\ell/2]\}$.
Premier plan. $\mathcal{D}$ ne dépend pas de $z$ et $z$ décrit l'intervalle symétrique $[-\ell/2,\ell/2]$ : le plan
$(O,\vec{x},\vec{y})$ (d'équation $z = 0$) est plan de symétrie matérielle.
Second plan. D'après Q3 et Q4, $R_{e}$ est paire, donc la transformation $\theta \mapsto -\theta$ (c'est-à-dire $y \mapsto -y$)
laisse $\mathcal{D}$ globalement invariant : le plan $(O,\vec{x},\vec{z})$ (d'équation $y = 0$) est plan de symétrie matérielle.

Le centre d'inertie d'un solide homogène appartient à tout plan de symétrie matérielle (le calcul
de $\int y dm$ ou $\int z dm$ porte sur une fonction impaire sur un domaine symétrique, donc s'annule).
Donc $G \in \{z = 0\} \cap \{y = 0\}$ :

$G \in (O,\vec{x})$ c'est-à-dire $-O-\rightarrow G = x_{G} \vec{x}.$

$\square$

**Commentaire du correcteur.** Deux exigences. D'abord mentionner l'homogénéité : une symétrie géométrique ne suffit pas, il faut une symétrie de la répartition de masse; l'énoncé ne le dit pas

explicitement mais c'est l'hypothèse implicite standard, et l'annoncer vaut mieux que de l'ignorer.
Ensuite utiliser les deux plans : un seul plan de symétrie place $G$ dans un plan, pas sur une droite
— une copie qui n'invoque que la parité de $R_{e}$ n'a démontré que la moitié du résultat. Le lien avec
Q3 est essentiel : c'est bien la condition de symétrie établie en Q3 qui fournit le second plan, et ce
raisonnement sera recyclé tel quel en Q10 pour annuler les produits d'inertie. Remarque utile pour
la suite : rien n'impose $x_{G} = 0$; on notera plus loin $-G-\rightarrow O = c\vec{x}$, ce qui signifie exactement $x_{G} = -c$.

I.2 — Équilibre d'un flotteur

**Question 8**

**Stratégie.** Le principe fondamental de la statique comporte deux équations : la résultante et le
moment. La résultante donne la condition de flottaison; c'est le moment, écrit au point $G$ (où le
poids ne produit rien), qui donne le résultat demandé.
**Rédaction.** Le flotteur est soumis à deux glisseurs : le poids, de résultante $-mg\vec{x}_{0}$ et de point
d'application $G$, et la poussée d'Archimède, de résultante $\rho V g\vec{x}_{0}$ et de point d'application $C$.
Équation de résultante.

$-mg\vec{x}_{0} + \rho V g\vec{x}_{0} = \vec0 =\Rightarrow m = \rho V$

(condition de flottaison : le tirant d'eau s'ajuste pour que le volume immergé $V$ déplace un poids
d'eau égal au poids du flotteur).
Équation de moment au point $G$. Le poids est un glisseur de point $G$ : son moment en $G$ est nul.
Reste
$\mathcal{M}\vec G = -G-\rightarrow C \wedge \rho V g \vec{x}_{0}. -\rightarrow -\rightarrow$

Or $Z$ est le projeté orthogonal de ur la droite $(C,\vec{x}_{0})$, donc $ZC$ est colinéaire à $\vec{x}_{0}$ et $GZ$ lui
e$-$ s $\rightarrow$ t orthogon $\vec$ al : $-G\rightarrow Z = GZ \vec{y}_{0}$ avec $\frac{G s}{GZ}= -G\rightarrow Z \cdot \vec{y}_{0}$. En décomposant $-G-\rightarrow C = -G\rightarrow Z + -Z\rightarrow C$ et en utilisant

$ZC \wedge \vec{x}_{0} = 0$ :
$\mathcal{M}\vec G = GZ \rho V g (\vec{y}_{0} \wedge \vec{x}_{0}) = -\rho V g GZ \vec{z}_{0}.$
L'équilibre impose $\mathcal{M}\vec G = \vec0$, donc $GZ = 0$, c'est-à-dire $-G\rightarrow Z = \vec0$ :

équilibre $=\Rightarrow G = Z,$ i.e. $G \in (C,\vec{x}_{0}) : G$ et $C$ sur la même verticale.

Cas contraire. Si $G /= Z$, la résultante des actions extérieures reste nulle mais leur moment ne
l'est pas : le torseur des actions extérieures se réduit à un **couple** $-\rho V g GZ \vec{z}_{0}$, indépendant du point
de réduction. Le centre d'inertie n'accélère donc pas, mais le flotteur est mis en rotation autour de
$(G,\vec{z}_{0})$ : c'est le couple de redressement. Son sens est opposé à celui de $GZ$, donc il ramène le flotteur
vers $\theta = 0$ tant que $\vert\theta\vert < \theta_{C}$. $\square$

$\vec{x}$
$\theta$
$\rho V g \vec{x}_{0}$
$\vec{y}$

$C$

$Z GZ G \vec{x}^{0}$
**eau**

$\odot$
$-mg \vec{x}_{0} \vec{z}0 \vec{y}^{0}$

**Commentaire du correcteur.** Le piège principal est de s'arrêter à l'équation de résultante :
elle donne $m = \rho V$ , résultat exact mais qui ne répond pas à la question posée. C'est l'équation de
moment, et elle seule, qui produit « $G = Z$ ». Second piège, purement calculatoire mais décisif pour
la suite : $\vec{y}_{0} \wedge\vec{x}_{0} = -\vec{z}_{0}$ (et non $+\vec{z}_{0}$); ce signe fixe le sens du couple et devra être cohérent avec Q13
et Q14. Troisième point, celui qui fait la différence : l'énoncé demande « préciser ce qui se passe dans
le cas contraire », et la bonne réponse est structurée — résultante nulle plus moment non nul égale
couple pur, donc mise en rotation sans translation du centre d'inertie. Enfin, choisir $G$ comme point
de réduction n'est pas un hasard : c'est ce qui annule le moment du poids et laisse une équation à
un seul terme. L'énoncé le suggère (« au point $G$ »); une copie qui réduit en $O$ obtient le même
résultat au prix de deux fois plus de calculs.

**Question 9**

**Stratégie.** Lire les deux courbes ensemble : $GZ$ s'annule aux positions d'équilibre, $E_{p}$ y présente
un extremum, et c'est la nature de cet extremum (minimum / maximum) qui tranche stable /
instable.
**Rédaction.** Puisque $E_{p}(\theta) = mg \int_{0}^{\theta} GZ(\alpha)d\alpha$, on a $E_{p}^{\prime}(\theta) = mg GZ(\theta)$ : les zéros de $GZ$ sont
exactement les points critiques de $E_{p}$, c'est-à-dire les positions d'équilibre (d'après Q8, l'équilibre
équivaut à $GZ = 0$).
— **Point** $A$ : $\theta = 0$, $GZ(0) = 0$ et $E_{p}$ y présente un minimum (local). C'est la **position d'équilibre**
e **s** n **ta** g **b** en **le** drseuurnmceorupcalelmqeui:r $G$ ameètne $C$ vesorsnt $A$ s.ur la même verticale, et toute inclinaison $0 < \vert\theta\vert < \theta_{C}$

— **Point** $C$ : $\theta = \theta_{C}$, $GZ(\theta_{C}) = 0$ et $E_{p}$ y présente un maximum. C'est une **position d'équili**
$\frac{bre}{GZ}$
**instable** : $\theta_{C}$ est l'angle limite de stabilité statique, dit angle de chavirement. Au-delà,
change de signe et le couple, au lieu de redresser, fait chavirer le flotteur.
— **Point** $B$ : $0 < \theta_{B} < \theta_{C}$, et $GZ$ y est maximal — c'est donc le point de couple de redressement
mesatxuimn aclou(eptleledpeoriendtrdes'isneflmeexniotn: d **l'** e **a** $E$ **n** $g_{p}$, **le** où **d** s **e** a **g** p **î** e **t** n **e** te **va** es **d** t **i** l **m** a p **in** lu **u** s **e** f **r** o,rtlee)fl. oCtotemumr ere $\vert$ v $\theta i_{B}$ en $\vert$ t $<$ v $\theta e_{C}$ rs, $A$ le.couple

$A :$ équilibre stable $(\theta = 0) C :$ équilibre instable $(\theta = \theta_{C},$ chavirement$) B : \theta$ diminue
$\square$

$GZ E^{p}$
$B C$

$\theta$ (rad)
$A \theta_{B} \theta_{C}C B$

$\theta$ (rad)
$A \theta_{B} \theta_{C}$

**Comment du correcteur.** L'écueil est de croire que « $GZ$ maximal » signifie « équilibre
$\frac{aire}{GZ}$
». Ce n'est pas mais son zéro qui caractérise l'équilibre : $B$ est un extremum du couple, pas de
l'énergie. Deuxième exigence : justifier la nature de l'équilibre par la dérivée seconde de $E_{p}$ (ou, ce qui
revient au même, par le signe de $GZ$ de part et d'autre du point), et non par un argument d'autorité.
Troisième : le mot « précisément » de l'énoncé appelle le vocabulaire de l'architecture navale — angle
de chavirement, réserve de stabilité (l'aire sous $GZ$ entre $0$ et $\theta_{C}$, qui vaut $E_{p}(\theta_{C})/mg$). Enfin, la
relation $E_{p}^{\prime} = mg GZ$ vaut d'être écrite explicitement : c'est elle qui rend les deux tracés de la figure
4 solidaires, et elle sera réutilisée implicitement en Q15 (l'annotation $K_{x}\theta_{C}^{2}/4$ portée sur la figure
est cohérente avec $E_{p} \simeq \frac{1}{2}K_{x}\theta^{2}$ au voisinage de $A$).

I.3 — Stabilité dynamique

**Question 10**

**Stratégie.** Rappeler l'expression générale de la matrice d'inertie avec ses produits d'inertie, puis
annuler ceux-ci grâce aux deux plans de symétrie matérielle déjà identifiés en Q7.
**Rédaction.** Dans la base $(\vec{x},\vec{y},\vec{z})$, la matrice d'inertie au point $O$ s'écrit

$I_{f}(O) = \left(\left(--AEF --BDF --CDE\right)\right),$ avec $D = \int_{\mathcal{D}} yz dm, E = \int_{\mathcal{D}} zxdm, F = \int_{\mathcal{D}} xy dm.$

D'après Q7, le flotteur admet deux plans de symétrie matérielle passant par $O$ :
— le plan $(O,\vec{x},\vec{y})$, d'équation $z = 0$ : le domaine est invariant par $z \mapsto -z$ et les intégrandes de
$D = \int yz$ et $E = \int zx$ sont impaires en $z$, donc $D = E = 0$;
— le plan $(O,\vec{x},\vec{z})$, d'équation $y = 0$ (conséquence de la parité de $R_{e}$) : les intégrandes de $D = \int yz$
et $F = \int xy$ sont impaires en $y$, donc $D = F = 0$.

Les trois produits d'inertie sont donc nuls :

$D = E = F = 0 =\Rightarrow I_{f}(O) = \left(\left(A00^{f} B00_{f} C00 \right)\right)$

$f (\vec{x}\vec{,y}\vec{,z})$

$\square$

**Commentaire du correcteur.** La règle à connaître se dit en une phrase : un plan de symétrie
matérielle annule les deux produits d'inertie dont l'indice contient la coordonnée normale à ce plan.
Un seul plan ne suffit donc pas — c'est l'erreur la plus répandue sur ce type de question. Il faut aussi
souligner que le résultat vaut dans la base $(\vec{x},\vec{y},\vec{z})$ liée au flotteur : dans la base fixe $(\vec{x}_{0},\vec{y}_{0},\vec{z}_{0})$, la
matrice n'est pas diagonale dès que $\theta /= 0$, et c'est précisément pour cela que l'énoncé prend soin de
préciser la base en indice. Enfin, on n'a pas $A_{f} = B_{f}$ : le profil $R_{e}$ n'est pas de révolution (le sujet
insiste sur sa forme « globalement triangulaire »), et c'est justement cette dissymétrie qui crée le
comportement anti-roulis recherché.

**Question 11**

**Stratégie.** Un cylindre homogène d'axe $(O,\vec{z})$ est un solide de révolution d'axe $(O,\vec{z})$ : tout
plan contenant l'axe est plan de symétrie, et la rotation d'un quart de tour autour de l'axe échange
les rôles de $\vec{x}$ et $\vec{y}$.
**Rédaction.** Le segment intérieur est un cylindre homogène d'axe $(O,\vec{z})$.
— Nullité des produits d'inertie. Les plans $(O,\vec{x},\vec{z})$ et $(O,\vec{y},\vec{z})$ contiennent l'axe de révolution : ce
sont des plans de symétrie matérielle. Le premier ( $y = 0$) annule $D$ et $F$, le second ( $x = 0$) annule
$E$ et $F$. Donc $D = E = F = 0$ et la matrice est diagonale, $diag(A_{s},B_{s},C_{s})$.
— Égalité $A_{s} = B_{s}$. La rotation $r$ d'axe $(O,\vec{z})$ et d'angle $\frac{\pi}{2}$ laisse le cylindre globalement invariant et
envoie $\vec{x}$ sur $\vec{y}$. Le changement de variables associé (qui préserve la mesure et la masse volumique)
donne $B_{s} = \int (z^{2} + x^{2})dm = \int (z^{2} + y^{2})dm = A_{s}$.
— Indépendance vis-à-vis de la base. Ces deux arguments valent pour toute base orthonormée
$(\vec{u},\vec{v},\vec{z})$ de troisième vecteur $\vec{z}$ : d'où la notation $(-,-,\vec{z})$ de l'énoncé, et la validité de la forme
annoncée dans la base $(\vec{x},\vec{y},\vec{z})$ en particulier.

$I_{s}(O) = \left(\left(A00^{s} A00_{s} C00 \right)\right)$

$s (\vec{x}\vec{,y}\vec{,z})$

À titre ind $i_{2}$ catif, pour un $\Bigl($ c $y_{2}$ lindre $\Bigr)$ plein homogène de masse $m_{s}$, de rayon $R_{i}$ et de hauteur $\ell$ :
$C_{s} = \frac{1}{2}m_{s}R_{i}$ et $A_{s} = \frac{ms}{4} R_{i} + \frac{\ell^{2}}{3}$ . $\square$

**Commentaire du correcteur.** La question a deux volets et beaucoup de copies n'en traitent
qu'un : la diagonalité et l'égalité $A_{s} = B_{s}$. Pour la seconde, il ne suffit pas de dire « par symétrie
»; il faut nommer la transformation (la rotation d'un quart de tour) qui échange effectivement $\vec{x}$
et $\vec{y}$. Le point le plus subtil est la portée de la notation $(-,-,\vec{z})$ : elle signifie que la forme de la
matrice est indépendante de la base tant que le troisième vecteur est $\vec{z}$ — c'est ce qui permet, en
Q13, de sommer les contributions du flotteur (base tournante) et du segment sans changer de base.
Attention enfin à ne pas confondre les moments d'inertie axial et diamétral : pour un cylindre d'axe
$\vec{z}$, c'est $C_{s}$ (et non $A_{s}$) qui vaut $\frac{1}{2}m_{s}R_{i}^{2}$.

**Question 12**

**Stratégie.** Composition (relation de Chasles) des vecteurs taux de rotation, en faisant attention
au sens de l'indice.
**Rédaction.** La composition des mouvements donne

$\Omega\vec_{s/0} = \Omega\vec_{s/f} + \Omega\vec_{f/0} = -\Omega\vec_{f/s} + \Omega\vec_{f/0} = -\omega_{m}\vec{z} + \dot{\theta}\vec{z}.$

$\Omega\vec_{s/0} = (\dot{\theta} - \omega_{m})\vec{z}$

$\square$
**Vérification.** L'équation admise pour le segment, $C_{s}(\ddot{\theta} - \omega\dot_{m}) + C_{m} = 0$, s'interprète alors
exactement : c'est le théorème du moment dynamique appliqué au segment en $O$, projeté sur $\vec{z}$. En
edffyenta,mleiqsueegmenen $O$ t éptraonjettdéesurérv $\vec{z}$ olvuatuiotn $C$ d$'_{\frac{d}{dt}}$ ax $\bigl($ e $\Omega\vec(O,\cdot\vec{z}\vec{z}\right)$ e $=$ t e $C$ n $($ r $\ddot{\theta}$ o$-$ ta $\omega$ t $\dot$ ion$)$,aeuttloeusreduel mceotmaexnetfiexxet,érsioenurmsuomivaenntt
$s s/0 s m$
$\vec{z}$ est celui exercé par le flotteur sur le segment, soit $-C_{m}$ (principe des actions réciproques). La
cohérence avec l'énoncé confirme le signe trouvé.
**Commentaire du correcteur.** Le seul piège est le signe : $\Omega\vec_{s/f} = -\Omega\vec_{f/s}$. Une copie qui écrit
$\Omega\vec_{s/0} = (\dot{\theta}+\omega_{m})\vec{z}$ se contredira ensuite avec l'équation admise — et c'est justement cette contradiction
qui doit servir de garde-fou. Le réflexe payant, ici comme ailleurs dans le sujet, est de contrôler son
résultat contre une donnée ultérieure de l'énoncé : les concepteurs fournissent l'équation du segment
précisément pour que le candidat puisse valider Q12 seul. Signaler cette vérification en une ligne est
un signe de maturité, pas une perte de temps.

**Question 13**

**Stratégie.** Théorème du moment dynamique appliqué au flotteur au point $O$ (fixe dans le référentiel galiléen), projeté sur $\vec{z}$. Trois actions extérieures : couple moteur, poids, poussée d'Archimède.
**Rédaction.** $O$ est fixe dans le référentiel galiléen et le moment dynamique du flotteur en $O$
est donné : $\vec\delta_{O,f/0} = C_{f}\ddot{\theta}\vec{z}$. Comme la rotation a lieu autour de $(O,\vec{z})$, on a $\vec{z}_{0} = \vec{z}$. Écrivons les
moments en $O$ projetés sur $\vec{z}$.
tionCeosutp $C$ le m. oteur. $C\vec_{s\rightarrow f} = C_{m}\vec{z}_{0} = C_{m}\vec{z}$ : un couple a le même moment en tout point, sa contribu-

$m$
$\vec{x} \wedge$ P $\vec{x}$ oi $=$ ds. $sin-G-\rightarrow\theta O(\vec{y}=\wedge c\vec{x}\vec{x})$ d $=$ on$-$ c $s-Oi-n\rightarrow G\theta\vec{z}=$. A$-$ in $c$ s $\vec{x}$ i , et avec $\theta = (\vec{x}_{0},\vec{x})$ on a $\vec{x} = cos\theta \vec{x}_{0} + sin\theta \vec{y}_{0}$, d'où

$0 0 0$
$\Bigl(-O-\rightarrow G \wedge (-mg\vec{x}_{0})\Bigr) \cdot \vec{z} = mg c(\vec{x} \wedge \vec{x}_{0}) \cdot \vec{z} = -mgcsin\theta.$

Poussée d'Archimède. $-C-\rightarrow O = a\vec{x}_{0} + b\vec{y}_{0}$ donc $-O-\rightarrow C = -a\vec{x}_{0} - b\vec{y}_{0}$, et

$\Bigl(-O-\rightarrow C \wedge \rho V g\vec{x}_{0}\Bigr) \cdot \vec{z} = \rho V g (-b)(\vec{y}_{0} \wedge \vec{x}_{0}) \cdot \vec{z} = +\rho V g b.$

Le théorème du moment dynamique donne donc

$C_{f} \ddot{\theta} = C_{m} + \rho V g b - mgcsin\theta$

$\square$

**Commentaire du correcteur.** Trois pièges se cumulent. (i) Le couple moteur : c'est un couple,
son moment ne dépend pas du point de réduction; chercher un « bras de levier » est une faute
dcoenccheapntugeerlled.e(isii)gLnee sinenvesrdseestvoeuctteleurcsopmopsoitritoenm:eln'étn(oénqcuéildibornenseta$-G-$ b $\rightarrow O$ leettra$-C-$ n $\rightarrow O$ sf,oprmasé$-O$ e$-\rightarrow$ n $G$ ientst$-O$ a$-\rightarrow$ b $C$ le—). (oiuiib)lLieer

produit vectoriel $\vec{y}_{0} \wedge\vec{x}_{0} = -\vec{z}$, déjà rencontré en Q8, où il joue le même rôle. Une réponse complète
mentionne aussi que la liaison pivot, parfaite hors motorisation, ne transmet aucun autre moment
suivant $\vec{z}$ : c'est ce qui légitime de n'écrire que $C_{m}$. Enfin, le résultat doit se relire comme « inertie
$\times$ accélération angulaire = couple moteur $-$ couple de redressement »; la question suivante nomme
précisément ce dernier terme.

**Question 14**

**Stratégie.** Calculer $GZ = -G\rightarrow Z \cdot \vec{y}_{0}$ sans d$-$ é $\rightarrow$ termine$--$ r $\rightarrow Z$, en remarquant que $-Z\rightarrow C$ est colinéaire à

$\vec{x}_{0}$, donc orthogonal à $\vec{y}_{0}$ : on peut remplacer $GZ$ par $GC$ dans le produit scalaire.
**Rédaction.** P$-$ a $\rightarrow$ r définition de $Z$ (projeté orthogonal de $G$ sur $(C,\vec{x}_{0})$), le vecteur $-Z\rightarrow C$ est coli-

néaire à $\vec{x}_{0}$, donc $ZC \cdot \vec{y}_{0} = 0$ et

$GZ = -G\rightarrow Z \cdot \vec{y}_{0} = \bigl(-G-\rightarrow C + -C\rightarrow Z\bigr) \cdot \vec{y}_{0} = -G-\rightarrow C \cdot \vec{y}_{0}.$

Or $-G-\rightarrow C = -G-\rightarrow O + -O-\rightarrow C = c\vec{x} - a\vec{x}_{0} - b\vec{y}_{0}$, avec $\vec{x} \cdot \vec{y}_{0} = sin\theta$, $\vec{x}_{0} \cdot \vec{y}_{0} = 0$ et $\vec{y}_{0} \cdot \vec{y}_{0} = 1$. D'où

$GZ = csin\theta - b.$

En utilisant $m = \rho V$ (condition de flottaison établie en Q8) :

$\Gamma = \rho V g GZ = mg (csin\theta - b)$

$\square$
**Cohérence avec Q13.** L'équation de Q13 se réécrit alors $C_{f}\ddot{\theta} = C_{m}-mg(csin\theta-b) = C_{m}-\Gamma$ :
le couple de redressement s'oppose bien au couple moteur dans le bilan, ce qui valide simultanément
les signes de Q13 et de Q14.
cdoenps **C** trro **o** uj **m** ectt **m** éion **e** or **n** gt **t** hé **a** oo **i** mg **r** o **e** éntar **d** ilq **u** puae **c** r **o** dfa **r** ei **r** t $Z$ **e** e **c** me **t** te **e** n **u** fta **r** i**.** tinLgua'tagilsnete.urcLeuendpqeouipnartrotdjdeéc'lhitcieoauntree(s;rtesmalenpsslaeeclnleesr, do$-G$ en $\rightarrow Z$ lsaepclaaornncv$-G$ e$-$ e $\rightarrow C$ ndta)ionénsvui:tneavcteaoclucutlael

définition de l'énoncé, $\Gamma$ est l'opposé du moment suivant $\vec{z}$ du système poids + Archimède — c'est
pourquoi l'équation linéarisée de Q15 s'écrit $C_{f}\ddot{\theta} = C_{m} - K_{x}\theta$ avec un signe moins. Une copie qui
trouve $\Gamma = mg(b - csin\theta)$ n'est pas fausse « au signe près » : elle rendra $K_{x} < 0$ en Q15, donc un
système instable, ce qui contredit la figure 4. Vérifier la cohérence entre deux questions consécutives,
comme ci-dessus, est ce qui sépare une réponse juste d'une réponse juste et contrôlée.

**Question 15**

**Stratégie.** Développer $\Gamma$ au premier ordre en $\theta$ autour de la position d'équilibre $\theta = 0$. Il
faut linéariser les deux dépendances en $\theta$ : celle de $sin\theta$, mais aussi celle de $b$, qui est la position
transversale du centre de carène et qui varie avec la gîte. $\bigl( \bigr)$
**Rédaction.** On part de $C_{f}\ddot{\theta} = C_{m} - \Gamma$ avec $\Gamma(\theta) = mg csin\theta - b(\theta)$ .

Position d'équilibre. En $\theta = 0$, d'après Q8, $G$ et $C$ sont sur la même verticale, donc $GZ(0) = 0$,
ce qui impose $b(0) = 0$ : le centre de carène est dans le plan $(G,\vec{x}_{0})$.
$b(0)$ D $=$ év $0$ e,lo $b$ p $($ p $\theta$ e$)$ m $=$ en $b_{\prime}$ t $(0$ a$)$ u $\theta$ p $+$ re $o$ m $($ i $\theta$ e$)$ r. oDrodnrec. Pour $\vert\theta\vert \ll \theta_{C}$ : $sin\theta = \theta + o(\theta)$ et, $b$ étant dérivable en $0$ avec

$\Gamma(\theta) = mg\bigl(c - b^{\prime}(0)\bigr)\theta + o(\theta),$

et l'équation de la dynamique du flotteur devient, au premier ordre,

$C_{f}\ddot{\theta} = C_{m} - K_{x}\theta$ avec $K_{x} = mg \bigl(c - \frac{db}{d\theta}(0)\bigr) = mg \frac{dGZ}{d\theta}(0)$

$\square$

Lectures de ce résultat.
— $K_{x}$ est, à $mg$ près, la pente à l'origine de la courbe $GZ(\theta)$ de la figure 4 : c'est la « raideur
» de rappel en roulis. En architecture navale on écrit $K_{x} = mg GM$, où $GM$ est la hauteur
métacentrique.
— $K_{x} > 0$ (pente positive en $A$) équivaut à la stabilité de l'équilibre $\theta = 0$, ce que confirme le
minimum de $E_{p}$ en $A$; on retrouve d'ailleurs $E_{p}(\theta) \simeq \frac{1}{2}K_{x}\theta^{2}$ au voisinage de $0$, cohérent avec
l'annotation $K_{x}\theta_{C}^{2}/4$ portée sur la figure 4.
— Dimension : $[K_{x}] = N \cdot m \cdot rad^{-1}$, homogène à $mgc$, ce qui valide l'expression.
— Si l'on adopte le modèle grossier où le déplacement transversal du centre de carène est négligé
( $b \equiv 0$), il reste simplement $K_{x} = mgc$ : c'est la lecture littérale de l'énoncé, qui traite $b$ comme
une constante.
**Commentaire du correcteur.** Question honnêtement ambiguë, et c'est là que se joue la différence. L'énoncé introduit $a$ et $b$ comme s'il s'agissait de constantes; si on les traite ainsi, la linéarisation laisse un terme constant $+mgb$ qui interdit d'obtenir la forme demandée $C_{f}\ddot{\theta} = C_{m} - K_{x}\theta$
— sauf si $b = 0$, auquel cas $K_{x} = mgc$. La lecture physiquement correcte est que $b$ dépend de $\theta$
(otbotuietnlteaplroorpso $K$ s de $=$ I. $m$ 2 $g$ e $\bigl($ s $c$ t $-$ qu $be_{\prime}($ l $0$ e$)$ c $\bigr)$ e,nct'erestd-àe-dcairreèn $m$ e $g$ sefodiséplalapceenatveecà lla'ogriîgtein)eetdes'a $G$ n $Z$ nu. lLeeàs ld'éequuxilriébproen;soens
$x$
doivent être présentées, avec l'argument qui les départage : c'est exactement le genre de « raisons
des initiatives » que la consigne liminaire du sujet demande d'expliciter. Ce qui serait sanctionné,
en revanche, c'est de linéariser $sin\theta$ en oubliant purement et simplement le terme $b$.

**Question 16**

**Stratégie.** Lire la place de $C_{r}(p)$ dans le schéma-blocs : il est sommé au couple moteur $C_{m}(p)$,
juste en amont du bloc mécanique $\frac{1}{C_{f}p^{2}+Kx}$. Il est donc homogène à un couple et agit comme une
entrée non commandée.
**Rédaction.** $C_{r}(p)$ est la transformée de Laplace d'un **couple perturbateur** (couple résistant),
homogène à un moment ( $N \cdot m$), appliqué au flotteur autour de l'axe de roulis $(O,\vec{z})$ et non commandé
par l'asservissement. Il modélise l'ensemble des actions extérieures non prises en compte dans le
modèle nominal :
— le couple hydrodynamique dû à la **houle** et aux vagues frappant le flotteur;
— l'action du **vent** sur la partie émergée;
— la traînée et les frottements visqueux de l'eau, ainsi que les frottements résiduels de la liaison
pivot;
— plus généralement, toute erreur de modèle (variation de $K_{x}$ avec le tirant d'eau, couplages avec
les modules voisins du robot).

$C_{r}(p) =$ couple de perturbation (houle, vent, traînée) s'opposant au couple moteur
$\square$

**Commentaire du correcteur.** Deux confusions à éviter. La première est de prendre $C_{r}$ pour
une consigne : une perturbation entre à l'intérieur de la boucle, en aval du correcteur, alors que
la consigne $\Theta_{c}$ entre en amont du comparateur. La seconde est de répondre « frottements » et
rien d'autre : le contexte du sujet (stabilité en surface « dans des conditions extrêmes : houle, vent
») désigne sans ambiguïté l'excitation par la mer, qui est le sens physique attendu — et qui sera
exactement modélisée en partie III par le déplacement sinusoïdal $\lambda(t) = X sin(\Omega t)$ du support. Enfin,
la position de $C_{r}$ dans le schéma est un renseignement à exploiter dès la question suivante : rejeter
une perturbation exige une intégration en amont de son point d'injection.

**Question 17**

**Stratégie.** Réduire d'abord la boucle interne (retour de force contre-électromotrice), puis multiplier par le retour capteur. On constate alors que la FTBO possède un zéro à l'origine, ce qui
déplace d'un cran l'exigence sur la classe du correcteur.
**Rédaction.** Notons, d'après la figure 5,

$M(p) = \frac{K_{t}}{R + Lp} ($ moteur$), G_{m}(p) = \frac{1}{C_{f}p^{2} + K_{x}} ($ mécanique$),$

$H(p) = \frac{K_{e} (C_{f} + C_{s})p + K_{x}}{C_{s}p}\bigl[ 2 \bigr] ($ retour de force contre-électromotrice$).$

Origine du bloc $H$. Ce bloc traduit la force contre-électromotrice $e = K_{e}\omega_{m}$. En effet, l'équation
du segment donne $\omega\dot_{m} = \ddot{\theta}+ \frac{Cm}{Cs}$ et celle du flotteur $C_{m} = C_{f}\ddot{\theta}+K_{x}\theta$, d'où $\omega\dot_{m} = \frac{(C_{f}+Cs)\theta\ddot+Kx\theta}{Cs}$, soit

en Laplace (conditions initiales nulles) $\Omega_{m}(p) = \frac{(C_{f}+Cs)p^{2}+Kx}{Csp}\Theta(p)$ et $E(p) = K_{e}\Omega_{m}(p) = H(p)\Theta(p)$.

Réduction. En annulant la perturbation ( $C_{r} = 0$),

$\Theta = G_{m} M \bigl(C(p)\epsilon - H\Theta\bigr) =\Rightarrow \frac{\Theta}{\epsilon} = \frac{C(p)M G_{m}}{1 + M G_{m} H}.$

La fonction de transfert en boucle ouverte est obtenue en multipliant par le retour capteur :

$K_{capt} C(p) \frac{K_{t}}{R + Lp} \cdot \frac{1}{C_{f}p^{2} + K_{x}}$
$FTBO(p) = K_{capt}\frac{\Theta(p)}{\epsilon(p)} = \bigl[ 2 \bigr] ,$
$1 + \frac{K_{t}}{R + Lp} \cdot \frac{1}{C_{f}p^{2} + K_{x}} \cdot \frac{K_{e} (C_{f} + C_{s})p + K_{x}}{C_{s}p}$

soit, après multiplication haut et bas par $C_{s}p(R + Lp)(C_{f}p^{2} + K_{x})$ :

$FTBO(p) = \frac{K_{capt}K_{t} C_{s} p C(p)}{C p(R + Lp)\bigl(C p^{2} + K \bigr) + K K \bigl[(C + C )p^{2} + K \bigr]}$

$s f x e t f s x$

Classe minimale du correcteur. Le dénominateur ne s'annule pas en $p = 0$ (il vaut $K_{e}K_{t}K_{x} /= 0$),
tandis que le numérateur contient un facteur $p$ : au voisinage de $0$,

$FTBO(p) \sim \frac{K_{capt}C_{s}}{K_{e}K_{x}} pC(p).$

La boucle ouverte porte donc un **zéro à l'origine** qui « consomme » une intégration. Vérification
physique : à tension $u$ constante et en régime permanent, $i$ puis $C_{m}$ sont constants; l'équation du
segment donne $\omega\dot_{m} = C_{m}/C_{s}$ constant, donc $\omega_{m}$ et $e = K_{e}\omega_{m}$ rampent, ce qui contredit $u$ constante
sauf si $C_{m} = 0$; et alors $K_{x}\theta = C_{m} = 0$, donc $\theta = 0$. Une tension constante ne peut donc pas
maintenir un angle non nul : le gain statique de la chaîne directe est nul, exactement ce que dit le
zéro à l'origine.

— Écm'ceohsitne-lsào-n $2$ d.idree csoi n $p$ s $C$ ig $($ n $p$ e$)$. pLo'esrsrèeduerusntatpiôqlueeàesl'tonriuglilneesi: eilt fsaeuutledmoennctqsui e $FTCB(pO)($ a $p$ i$)$ t $\rightarrow$ un $\infty$ pôqleuadn'dor $p$ dr $\rightarrow$ e a $0$ u,

— Échelon de perturbation. Le calcul analogue donne

$\frac{\Theta}{C_{r}} = \frac{-C_{s} p(R + Lp)}{C p(R + Lp)(C p^{2} + K ) + K K \bigl[(C + C )p^{2} + K \bigr] + C pK K C(p)}.$

$s f x e t f s x s t capt$
dPdeoonuccrlap $C$ ss $a^{r}$ es $(p\geqslant$ la$) 0=$ co: $n^{\frac{c0}{p}}$ latr,palieenrtttheuérdobiramètmeionensideoesntnladaénvjtaàel.eruejretfiéneaglerâdcoenanue $1\theta/(p\infty$ c$)$ on $=$ te $l$ n $imu^{p}d^{\rightarrow}a^{0}$ n $p$ s $\Theta H($. $p$ C$)$ e $=$ tt $0$ e edxèisgeqnucee $C$ n'eesstt

classe minimale de $C(p) : 2$ (double intégration)

Proposition. Un double intégrateur seul apporte $-180^{\circ}$ de déphasage à toute pulsation et rendrait
le système instable : il faut l'accompagner d'avances de phase. On propose

$C(p) = \frac{K (1 + T_{1}p)(1 + T_{2}p)}{p^{2}} , K > 0, T_{1},T_{2} > 0,$

c'est-à-dire un correcteur à double action intégrale et deux zéros réglés en dessous de la pulsation
de coupure pour restaurer une marge de phase acceptable (typiquement $1/T_{i} \ll \omega_{c0}$). $\square$

$C_{r}(p)$

$\epsilon U(p) C_{m} -$
$\Theta_{c}(p) A - + C(p) - \frac{K_{t}}{R+Lp} \frac{1}{C_{f}p^{2}+K_{x}} \Theta(p)$

$\frac{K_{e}[(C_{f}+C_{s})p^{2}+K_{x}]}{C_{s}p}$

$K_{capt}$

**Commentaire du correcteur.** C'est la question la plus longue de la partie I et son piège est
redoutable : appliquer mécaniquement la règle « classe de la FTBO = nombre d'intégrations visibles
dans la chaîne directe » donne « aucune intégration, donc correcteur de classe 1 », et c'est faux. Il
faut réduire la boucle interne avant de conclure, et constater que le $1/p$ du retour de force contreélectromotrice remonte au numérateur sous forme d'un zéro à l'origine. Le raisonnement physique —
une tension constante impose $\theta = 0$ en régime permanent — est la meilleure vérification possible et
vaut d'être écrit : il valide le calcul sans le refaire. Second point souvent oublié : distinguer les deux
exigences de précision (consigne et perturbation), constater qu'elles ne conduisent pas à la même
contrainte, et retenir la plus forte. Enfin, proposer $C(p) = K/p^{2}$ tout court est une erreur classique :
un double intégrateur nu ne laisse aucune marge de phase, il faut au moins deux zéros. Une copie
qui pose la question de la stabilité, même sans tracer de Bode, montre qu'elle a compris le sens d'un
correcteur.
## Partie II — Modélisation géométrique

II.1 — Espace des configurations

**Question 18**

**Stratégie.** Écrire la matrice canonique d'une rotation d'axe $Vect(\vec{z})$ orienté par $\vec{z}$ et d'angle $\alpha$,
puis substituer $\alpha = -\frac{\pi}{2}$.

**Rédaction.** Dans la base orthonormée directe $(\vec{x},\vec{y},\vec{z})$, la rotation d'axe $Vect(\vec{z})$ orienté par $\vec{z}$
et d'angle $\alpha$ a pour matrice $\left(cos\alpha -sin\alpha 0\right)$

$\left(sin0\alpha co0s\alpha 10\right).$

Pour $\alpha = -\frac{\pi}{2}$ : $cos\alpha = 0$ et $sin\alpha = -1$, donc

$R_{2} = \left(\left(-001 001 100\right)\right)$

$\square$

**Vérification sur la figure 6.** Les colonnes de $R_{2}$ sont les coordonnées des images des vecteurs
de base : $R_{2}\vec{x} = -\vec{y}$, $R_{2}\vec{y} = \vec{x}$, $R_{2}\vec{z} = \vec{z}$. La figure 6, position 2, indique bien $\vec{y}_{2} = \vec{x}$ et $\vec{z}_{2} = \vec{z}$, donc
$\vec{x}_{2} = -\vec{y}$ (la tête, initialement dirigée par $\vec{y}$, pointe désormais dans la direction $\vec{x}$). On contrôle enfin
$detR_{2} = 0 \cdot 0 - 1 \cdot (-1) = 1$, comme il se doit pour une rotation.

**Commentaire du correcteur.** Erreur la plus fréquente : écrire la matrice de la rotation d'angle
$+\frac{\pi}{2}$, c'est-à-dire la transposée. Le contrôle est immédiat et gratuit — la première colonne doit être
l'image de $\vec{x}$, et une rotation de $-\frac{\pi}{2}$ autour de $\vec{z}$ envoie $\vec{x}$ sur $-\vec{y}$ ; il suffit de faire un croquis dans
le plan $(\vec{x},\vec{y})$. Second réflexe à avoir : vérifier $det = +1$ et l'orthogonalité des colonnes. Ce sont trois
secondes qui sécurisent les quatre questions suivantes, toutes construites sur celle-ci.

**Question 19**

**Stratégie.** La configuration est entièrement déterminée par la rotation (donnée par Q18) et par
la position de la tête (donnée par l'énoncé); il ne reste qu'à assembler le bloc.
**Rédaction.** La position 2 s'obtient depuis la référence par la rotat $\left($ ion$-1$ d $\right)$'axe $Vect(\vec{z})$ et d'angle

$-\frac{\pi}{2}$, de matrice $R_{2}$, et la tête est placée en $M_{2} = (-1,3,1)$, donc $p_{2} = \left( 31 \right)$. D'où

$g_{2} = \bigl(0R_{1,3}^{2} p1^{2}\bigr) = \left(\left(-001 001 100 -311\right)\right) \in SE(3)$

$\frac{0 0 0 1}{3}$

On vérifie que $R_{2} \in SO_{3}(\mathbb{R})$ (colonnes orthonormées, $det = 1$) et $p_{2} \in \mathbb{R}$ , donc $g_{2}$ appartient bien
à $SE(3)$. $\square$

**Commentaire du correcteur.** Question de transcription, mais deux détails la font rater : la
dernière ligne doit être $(0,0,0,1)$ — écrire $(0,0,0,0)$ sort de $SE(3)$ et rend la matrice non inversible
— et le vecteur position occupe la quatrième colonne, pas la quatrième ligne. Justifier en une ligne
l'appartenance à $SE(3)$ est un réflexe attendu : c'est le contrat que l'énoncé vient de poser.

**Question 20**

**Stratégie.** Lire la position 3 sur la figure 6 : $\vec{y}_{3} = \vec{y}$, $\vec{x}_{3}$ est opposé à $\vec{x}$ et $\vec{z}_{3}$ est opposé à $\vec{z}$.
Écrire la matrice colonne par colonne puis vérifier que le déterminant vaut bien $+1$.

**Rédaction.** Sur la figure 6, position 3, on lit

$\vec{x}_{3} = -\vec{x}, \vec{y}_{3} = \vec{y}, \vec{z}_{3} = -\vec{z}$

(le serpent regarde toujours dans la direction $\vec{y}$, mais il est retourné : le haut de sa tête pointe vers
le bas). La matrice de passage a pour colonnes les coordonnées de $(\vec{x}_{3},\vec{y}_{3},\vec{z}_{3})$ dans $(\vec{x},\vec{y},\vec{z})$ :

$R_{3} = \left(\left(-001 010 -001\right)\right), detR_{3} = (-1) \times 1 \times (-1) = 1,$

et $R_{3}^{\top}R_{3} = I_{3}$ : $R_{3} \in SO_{3}(\mathbb{R})$. C'est la rotation d'axe $Vect(\vec{y})$ et d'angle $\pi$ (le demi-tour autour de
la direction de la tête, c'est-à-dire un roulis de $180^{\circ}$). Avec $M_{3} = (5,2,0)$ :

$\left(-01 01 00 52\right)$

$g_{3} = \left( 0 0 -1 0\right) \in SE(3)$

$0 0 0 1$

$\square$

**Commentaire du correcteur.** Le piège est net : voyant le serpent « à l'envers », on est
tenté d'écrire $diag(1,1,-1)$, qui est la réflexion par rapport au plan horizontal — de déterminant
$-1$, donc hors de $SO_{3}(\mathbb{R})$, donc pas une configuration admissible. Or un solide rigide ne peut pas se
transformer en son image miroir : il faut retourner $\vec{x}_{3}$ et $\vec{z}_{3}$. Le contrôle du déterminant est ici la seule
sauvegarde; il doit être écrit. Bonne pratique complémentaire : nommer la rotation correspondante
(axe $\vec{y}$, angle $\pi$), ce qui prépare le vocabulaire des questions Q21 et Q26.

**Question 21**

**Stratégie.** Décomposer $g_{4}$ en sa partie rotation et sa partie translation, identifier la rotation par
sa forme canonique, et préciser l'ordre dans lequel les deux opérations s'appliquent.
**Rédaction.** On lit
$g_{4} = \bigl(0R_{1,3}^{4} p1^{4}\bigr), R_{4} = \left(\left(_{2}^{\sqrt{2} \sqrt{\surd} \frac{2}{2}}-_{2}^{\sqrt{2} \frac{2}{2}} 00\right)\right), p_{4} = \left(\left(123\right)\right).$

$0 0 1$
$\sqrt{2} \sqrt{2}$
La matrice $R_{4}$ a exactement la forme canonique rappelée en Q18 avec $cos\alpha = 2$ et $sin\alpha = 2$ , soit
$\alpha = \frac{\pi}{4}$ : c'est la rotation d'axe $Vect(\vec{z})$ orienté par $\vec{z}$ et d'angle $+\frac{\pi}{4}$. On vérifie $detR_{4} = \frac{1}{2} + \frac{1}{2} = 1$.

Comme l'action sur un point de coordonnées $X$ s'écrit en coordonnées homogènes $\bigl(X1 \bigr) \mapsto$

$\bigl(R^{4}X1+ p^{4}\bigr)$, la tête subit successivement :

1. une rotation d'axe $Vect(\vec{z})$ orienté par $\vec{z},$ d'angle $+ \frac{\pi}{4} (45^{\circ},$ lacet à gauche$);$

2. puis une translation de vecteur $\vec{p}_{4} = \vec{x} + 2\vec{y} + 3\vec{z}.$

Concrètement, le serpent tourne d'un huitième de tour autour de la verticale (mouvement de lacet,
sans lever ni pencher la tête), puis se déplace d'un mètre suivant $\vec{x}$, de deux suivant $\vec{y}$ et de trois
vers le haut. $\square$

**Commentaire du correcteur.** L'ordre des deux opérations n'est pas indifférent et doit être
annoncé : translater puis tourner donnerait $R_{4}(X + p_{4}) = R_{4}X + R_{4}p_{4} /= R_{4}X + p_{4}$. Une réponse

qui dit « rotation et translation » sans préciser l'ordre est incomplète. Deuxième exigence : orienter
l'axe et donner le signe de l'angle — dire « rotation de $\frac{\pi}{4}$ autour de $\vec{z}$ » sans préciser l'orientation
laisse une ambiguïté que les questions Q24 à Q26 vont précisément exploiter. Enfin, l'interprétation
en termes de mouvement du serpent (lacet pur, ici) est ce que le sujet appelle « traduire en termes
de déplacements » : la question n'est pas seulement calculatoire.

**Question 22**

**Stratégie.** Utiliser la caractérisation la plus économique : une matrice réelle est orthogonale si
et seulement si ses colonnes forment une fam $\left($ ille orthono $\right)$ rmée pour le produit scalaire canonique.
$2 -1 -2$
**Rédaction.** Notons $R = \frac{1}{3}A$ avec $A = \left(21 -22 12 \right)$, et $C_{1},C_{2},C_{3}$ les colonnes de $R$ :

$\left(2\right) \left(-1\right) \left(-2\right)$
$C_{1} = \frac{1}{3} \left(21\right), C_{2} = \frac{1}{3} \left(-22\right), C_{3} = \frac{1}{3} \left( 12 \right).$

Normes. $\Vert C_{1}\Vert^{2} = \frac{4+4+1}{9} = 1$, $\Vert C_{2}\Vert^{2} = \frac{1+4+4}{9} = 1$, $\Vert C_{3}\Vert^{2} = \frac{4+1+4}{9} = 1$.
Produits scalaires. $\langle C_{1},C_{2}\rangle = \frac{-2+4-2}{9} = 0$, $\langle C_{1},C_{3}\rangle = \frac{-4+2+2}{9} = 0$, $\langle C_{2},C_{3}\rangle = \frac{2+2-4}{9} = 0$.

La famille $(C_{1},C_{2},C_{3})$ est donc orthonormée, ce qui équivaut à $R^{\top}R = I_{3}$ (le coefficient $(i,j)$ de
$R^{\top}R$ est exactement $\langle C_{i},C_{j}\rangle$).

$R^{\top}R = I_{3} : R$ est orthogonale

$\square$

**Commentaire du correcteur.** Faire le produit matriciel $R^{\top}R$ « à la main » coûte neuf produits
scalaires; passer par les colonnes n'en coûte que six, grâce à la symétrie. Le piège calculatoire est
le facteur $\frac{1}{3}$ : il devient $\frac{1}{9}$ dans les produits scalaires, et l'oublier donne $\Vert C_{i}\Vert^{2} = 9$. Autre point de
rédaction : rappeler pourquoi « colonnes orthonormées » équivaut à $R^{\top}R = I_{3}$ — c'est une ligne, et
c'est la définition même du produit matriciel transposé.

**Question 23**

**Stratégie.** Il ne reste qu'à calculer le déterminant, en se souvenant que $det(\lambda A) = \lambda^{3} detA$ en
dimension $3$.
**Rédaction.** Développons $detA$ selon la première ligne :

$detA = 2\vert-22 21\vert-(-1)\vert21 12\vert+(-2)\vert21 -22\vert = 2(4+2)+1(4-1)-2(-4-2) = 12+3+12 = 27.$

D $1$ o:nc $detR = det\bigl(\frac{1}{3}A\bigr) = \bigl(\frac{1}{3}\bigr)^{3} detA = \frac{27}{27} = 1$. Comme $R$ est orthogonale (Q22) et de déterminant

$R \in SO_{3}(\mathbb{R})$

$d_{\frac{1}{27}}$ u. d **C** Céo **o** tne **m** rtmr **m** ôiln **e** ea **n** gn **t** rt **a** a **i** te **r** us **e** tit **d** p:a **u** $R$ r **c** cé **o** ot **r** lao **r** nn **e** tn **c** oe **t** r, **e** t **u** eht **r** o**.** gmoLunelatslieepu,lil $d$ evr $et$ rlae $R$ isr $=$ tirsoq $\pm$ ius $1$ ec;eooslbtotnden'néeicsrripuranere $d$ a $\frac{1}{3}et$ um $\bigl($ t $r^{\frac{1}{3}}$ ue $A$ ltv $\bigr)$ iapl $=$ leiu $e^{\frac{1}{3}}$ rle $d$ si $e$ dg $t$ né $A$ taelre:mluainnleianneétrarrpeiuat $\square$ érr

de calcul. On peut d'ailleurs se dispenser du calcul complet en remarquant que $C_{3} = C_{1} \wedge C_{2}$ (à
vérifier), ce qui prouve directement que la base est orthonormée directe, donc $detR = 1$.

**Question 24**

**Stratégie.** L'axe d'une rotation est l'ensemble de ses points fixes, c'est-à-dire $ker(R - I_{3})$. On
résout donc le système homogène associé.
**Rédaction.** Un vecteur $\vec{v}$ de coordonnées $(x,y,z)$ appartient à l'axe si et seulement si $R\vec{v} = \vec{v}$,
soit $(A - 3I_{3})v = 0$ (en multipliant par $3$) :

$\left(-1 -1 -2\right) \left\{\right\}-x - y - 2z = 0$
$A - 3I3 = \left( 21 --12 -11\right), \right\}2x - y + z = 0$
$\left\{x - 2y - z = 0.$

La première ligne donne $y = -x-2z$. En reportant dans la deuxième : $2x-(-x-2z)+z = 3x+3z = 0$,
donc $z = -x$, puis $y = -x+2x = x$. La troisième ligne est alors vérifiée : $x-2x+x = 0$. L'ensemble
des solutions est donc la droite vectorielle

$\left( 1 \right)$
$ker(R - I_{3}) = Vect\left(-11\right),$

de dimension $1$ (donc $R /= I_{3}$, ce qui confirme qu'il s'agit d'une rotation d'angle non nul). En
choisissant le vecteur dont le premier coefficient vaut $1$ :

axe $= Vect(\vec{a}), \vec{a} = \vec{x} + \vec{y} - \vec{z} = (1,1,-1)$

$\square$

**Commentaire du correcteur.** Deux justifications sont attendues et souvent absentes : dire
pourquoi l'axe est $ker(R - I_{3})$ (les points de l'axe sont les points fixes de la rotation), et vérifier que
ce noyau est bien de dimension $1$ — s'il était de dimension $3$, $R$ serait l'identité, et une rotation
d'angle $\pi$ ne se distingue des autres que par la suite. Piège de calcul : le système est de rang $2$, donc
la troisième équation est redondante; il faut la vérifier (c'est un contrôle) et non l'utiliser comme
troisième contrainte, sous peine de conclure à tort que la seule solution est nulle.

**Question 25**

**Stratégie.** La trace donne $cos\theta$, donc $\theta$ au signe près. Le signe se détermine par l'orientation :
on prend un vecteur $\vec{w}$ orthogonal à l'axe et on lit $sin\theta$ dans le produit mixte $det(\vec{u},\vec{w},R\vec{w})$, où $\vec{u}$
est le vecteur unitaire de l'axe.
**Rédaction.** Cosinus par la trace. Pour une rotation d'angle $\theta$, $tr(R) = 1 + 2cos\theta$. Ici $tr(R) =$
$\frac{2+2+2}{3} = 2$, donc $\Bigl\{ \Bigr\}$
$cos\theta = \frac{tr(R) - 1}{2} = \frac{1}{2} =\Rightarrow \theta \in \frac{\pi}{3}, -\frac{\pi}{3} .$

Sinus par le produit mixte. Posons $\vec{u} = \frac{\vec a}{\Vert\vec a\Vert} = \surd\frac{1}{3}(1,1,-1)$ et choisissons $\vec{w} = (1,-1,0)$, qui
vérifie $\vec{w} \cdot\vec{a} = 1 - 1 - 0 = 0$, donc $\vec{w} \perp \vec{u}$, et $\Vert\vec{w}\Vert^{2} = 2$. Alors

$R\vec{w} = \frac{1}{3} \left(22 -21 -12\right)\left(-11\right) = \frac{1}{3} \left(30\right) = \left(10\right).$

$\left(1 -2 2 \right)\left( 0 \right) \left(3\right) \left(1\right)$

Pour $\vec{w}$ orthogonal à l'axe, la décomposition d'une rotation donne $R\vec{w} = cos\theta \vec{w}+sin\theta (\vec{u}\wedge\vec{w})$, d'où,
en formant le produit vectoriel avec $\vec{w}$ puis le produit scalaire avec $\vec{u}$ :

$\vec{u} \cdot (\vec{w} \wedge R\vec{w}) = sin\theta \Vert\vec{w}\Vert^{2}.$

$-_{1- -1}^{\sqrt{3}}\sqrt{3} \surd$
Or $\vec{w}\wedge R\vec{w} = (1,-1,0)\wedge(1,0,1) = (-1,-1,1)$ et $\vec{u}\cdot(-1,-1,1) = \frac{1}{3} = -$ . Donc $sin\theta = \frac{-}{2}$.
$\sqrt{3}$
Avec $cos\theta = \frac{1}{2}$ et $sin\theta = - 2$ :

$\theta = -\frac{\pi}{3}$ pour l'axe orienté par $\vec{a} = (1,1,-1)$

$\square$

Contrôle. On peut vérifier ce résultat en recomposant $R$ p r la formule de Rodrigues $R =$
$2 \frac{a}{3} \surd$
$I_{3} + sin\theta [\vec{u}]_{\wedge} + (1 - cos\theta)[\vec{u}]_{\wedge}$ ; le coefficient $(1,2)$ vaut alors $-\frac{\surd}{2} \cdot \frac{1}{3} + \frac{1}{2} \cdot \frac{1}{3} = -\frac{1}{2} + \frac{1}{6} = -\frac{1}{3}$, qui

est bien le coefficient de $R$.
cp'aerst **C** $\vec{a}$ r) **o** é **m** spigo **m** nnad **e** lr **n** ee **t** e **a** àx **i** a **r** mc **e** ote **d** itm **u** iée, **c** ne **o** tt **r** c **r** lee **e** t **c** me **t** no **e** jt **u** eu **r** «**.**.rDLeaterutoxruavecererren»uerddseognlu'néeenttoqenunceté $\vert\theta$ (a $\vert$ nv:sercléapl'odinnéstdiersretma«ninc $\theta$ ea $=$ tsio $u^{\frac{\pi}{3}}$ nr l»d'ousraiseningstndaetisi:ocounusfisbixloiéener,

$\surd\frac{da}{3}$
de normaliser $\vec{a}$ (le produit mixte est alors multiplié par et le sinus sort de $[-1,1]$, ce qui doit
alerter), et choisir un $\vec{w}$ non orthogonal à l'axe (la formule ne s'applique plus). Toute méthode
équivalente est acceptable : calculer directement $R\vec{w}$ et comparer à $\vec{w}$ et $\vec{u} \wedge \vec{w}$, ou observer le signe
de $det(\vec{u},\vec{w},R\vec{w})$. Le contrôle par Rodrigues, s'il est mené sur un seul coefficient, coûte trois lignes
et sécurise toute la fin de la partie.

**Question 26**

**Stratégie.** Assembler Q24 et Q25 pour lire $R$, puis appliquer la même grammaire qu'en Q21 :
rotation d'abord, translation ensuite.
**Rédaction.** D'après Q22 et Q23, $R \in SO_{3}(\mathbb{R})$ : c'est la matrice d'une rotation $r$. D'après Q24
son axe est $V\bigl(ect(\vec{a})$ av $\bigr)$ ec $\vec{a} = (1,1,-1)$, et d'après Q25 son angle vaut $-\frac{\pi}{3}$ pour cette orientation.
$R p$
Comme $g_{5} =$ agit par $X \mapsto RX + p$ :
$0_{1,3} 1$

1. rotation d'axe $Vect(\vec{x} + \vec{y} - \vec{z})$ orienté par $\vec{a} = (1,1,-1),$
d'angle $- \frac{\pi}{3} (= 60^{\circ}$ dans le sens indirect$);$

2. puis translation de vecteur $\vec{p}.$

L'axe n'étant ni vertical ni horizontal, ce mouvement combine simultanément du lacet, du tangage
et du roulis : la tête pivote d'un sixième de tour autour d'une direction oblique, puis l'ensemble est
translaté de $\vec{p}$. De façon équivalente, on peut décrire la même opération comme une rotation de $+\frac{\pi}{3}$
autour de l'axe orienté par $-\vec{a} = (-1,-1,1)$. $\square$

**Commentaire du correcteur.** Question de synthèse : elle ne demande aucun calcul nouveau,
seulement de rassembler proprement Q24 et Q25 et de rappeler l'ordre des opérations. La faute
serait de donner l'angle sans l'orientation de l'axe (les deux données sont indissociables : changer
l'orientation de l'axe change le signe de l'angle), ou de croire que la translation précède la rotation.
Le paragraphe d'interprétation physique — lacet, tangage et roulis simultanés — est ce qui montre
qu'on a compris pourquoi le sujet modélise les configurations par $SE(3)$ plutôt que par trois angles
d'Euler.

II.2 — Intérêt d'une telle modélisation

**Question 27**

**Stratégie.** Appliquer la formule admise à deux éléments de $SE(3)$ (donc avec $a = b = 1$), puis
vérifier que les deux blocs obtenus ont la forme requise, en utilisant que $SO_{3}(\mathbb{R})$ est un groupe.

**Rédaction.** Soient $g = \bigl(0R_{1,3} p1\bigr)$ et $h = \bigl(0S_{1,3} 1q\bigr)$ deux éléments de $SE(3)$, avec $R,S \in$

$SO_{3}(\mathbb{R})$ et $p,q \in \mathbb{R}^{3}$. La formule admise, avec $a = b = 1$, donne

$gh = \bigl(0RS Rq1+ p\bigr).$

$1,3$
Bloc rotation. $(RS)^{\top}(RS) = S^{\top}R^{\top}RS = S^{\top}I_{3}S = I_{3}$, donc $RS$ est orthogonale; et $det(RS) =$
$detR detS = 1 \times 1 = 1$. Donc $RS \in SO_{3}(\mathbb{R})$.
Bloc translation. $Rq + p$ est somme de deux vecteurs de $\mathbb{R}^{3}$, donc appartient à $\mathbb{R}^{3}$.

Dernière ligne. Elle vaut $(0,0,0,1)$, conformément à la définition.

$\forall(g,h) \in SE(3)^{2}, gh \in SE(3) : SE(3)$ est stable par produit matriciel.

$\square$

**Commentaire du correcteur.** Il ne suffit pas d'appliquer la formule : il faut justifier que
$RS \in SO_{3}(\mathbb{R})$, ce qui prend deux lignes (orthogonalité et déterminant) et constitue l'essentiel du
contenu de la question. Une copie qui écrit « $SO_{3}(\mathbb{R})$ est un groupe donc $RS \in SO_{3}(\mathbb{R})$ » est
acceptable si elle a le droit d'invoquer ce résultat de cours — le programme de TSI mentionne
explicitement le groupe spécial orthogonal — mais la démonstration directe est plus sûre. Ne pas
oublier de contrôler la dernière ligne : c'est là que le produit $ab = 1$ de la formule admise sert.

**Question 28**

**Stratégie.** Développer le déterminant selon la dernière ligne, qui ne contient qu'un seul coefficient
non nul.
**Rédaction.** La dernière ligne de $g$ est $(0,0,0,1)$. En développant $detg$ selon cette ligne, seul
le terme d'indice $(4,4)$ subsiste, avec le signe $(-1)^{4+4} = +1$, et le mineur associé est exactement
$detR$ :
$detg = 1 \times detR = detR = 1$
puisque $R \in SO_{3}(\mathbb{R})$.

$detg = 1 /= 0 =\Rightarrow g$ est inversible$, g \in GL_{4}(\mathbb{R})$

$\square$

**Commentaire du correcteur.** Le développement selon la dernière ligne est la seule méthode
entièrement au programme de TSI; invoquer une « formule du déterminant par blocs » serait une
facilité non justifiée. Attention à ne pas oublier le résultat de Q23 : c'est $detR = 1$, propriété de
$SO_{3}(\mathbb{R})$, qui donne la valeur finale — répondre « $detg = detR$ » sans conclure ne prouve pas
l'inversibilité. Le critère utilisé, « déterminant non nul donc inversible », est valable en dimension
finie et doit être cité comme tel.

**Question 29**

**Stratégie.** Poser l'inverse sous la forme indiquée, écrire $gh = I_{4}$ avec la formule admise, et
identifier bloc par bloc. $\bigl( \bigr)$
$S q$
**Rédaction.** Cherchons $h =$ telle que $gh = I_{4}$. La formule admise (avec $a = 1$) donne
$0_{1,3} b$

$gh = \bigl(0RS Rq +b bp\bigr) = \bigl(0I_{3} 0_{3}1_{,1}\bigr) \Leftarrow\Rightarrow \left\{\right\}bR=S =1, I_{3},$

$1^{,3} 1^{,3} \right\}\left\{Rq + p = 0_{3,1}.$

De $RS = I_{3}$ on tire $S = R^{-1} = R^{\top}$ (car $R$ est orthogonale); de $Rq = -p$ on tire $q = -R^{-1}p = -R^{\top}p$.
Réciproquement, avec ces valeurs, la même formule donne aussi $hg = \bigl(R0_{1,}^{\top}R_{3} R^{\top}p +1(-R^{\top}p)\bigr) = I_{4}$.

Donc
$g_{-1} = \bigl(R^{\top} -R^{\top}p\bigr)$
$\frac{0_{1,3} 1}{-1}$

Stabilité par passage à l'inverse. $R^{\top} = R$ est orthogonale ( $(R^{\top})^{\top}R^{\top} = RR^{\top} = I_{3}$) et $det(R^{\top}) =$
$detR = 1$, donc $R^{\top} \in SO_{3}(\mathbb{R})$; de plus $-R^{\top}p \in \mathbb{R}^{3}$ et la dernière ligne est $(0,0,0,1)$. Donc
$g^{-1} \in SE(3)$ : $SE(3)$ est stable par passage à l'inverse.
Avec Q27 (stabilité par produit), $I_{4} \in SE(3)$ et $SE(3) \subset GL_{4}(\mathbb{R})$, on conclut que $SE(3)$ est un
**sous-groupe** de $GL_{4}(\mathbb{R})$ — ce qui justifie a posteriori le vocabulaire de « groupe de Lie » employé
par l'énoncé. $\square$

**Commentaire du correcteur.** Trois soins de rédaction. D'abord ne pas se contenter de $gh =$
$I_{4}$ : en toute rigueur il faut aussi $hg = I_{4}$, ou bien invoquer qu'en dimension finie un inverse à droite
est un inverse (l'énoncé ayant démontré l'inversibilité en Q28, l'unicité de l'inverse suffit également).
Ensuite, ne pas confondre $R^{\top}$ et $R$ : l'inverse d'une rotation est la rotation d'angle opposé, et son
bloc de translation n'est pas $-p$ mais $-R^{\top}p$ — l'erreur la plus fréquente de la question. Enfin,
conclure sur la structure de sous-groupe, que les questions Q27 à Q29 ont établie pièce à pièce,
donne son sens à toute la sous-partie : c'est parce que $SE(3)$ est un groupe (et une variété) qu'on
peut y écrire des équations différentielles de commande, comme l'annonce l'énoncé.

II.3 — Simulateur

**Question 30**

**Stratégie.** Factoriser $f$ avant de dériver : le polynôme est un carré parfait, ce qui rend la dérivée
et son signe immédiats.
**Rédaction.** Pour $t \in [0,\tau]$,

$f(t) = \frac{1}{160} \bigl(\frac{t^{4}}{4} - \frac{\tau t^{3}}{2} + \frac{\tau^{2}t^{2}}{4}\bigr) = \frac{t^{4} - 2\tau t^{3} + \tau^{2}t^{2}}{640} = \frac{t^{2}\bigl(t^{2} - 2\tau t + \tau^{2}\bigr)}{640} = \frac{t^{2}(t - \tau)^{2}}{640}$

$f$ est polynomiale, donc de classe $\mathscr{C}^{\infty}$, et

$f^{\prime}(t) = \frac{2t(t - \tau)^{2} + 2t^{2}(t - \tau)}{640} = \frac{2t(t - \tau)\bigl[(t - \tau) + t\bigr]}{640} = \frac{t(t - \tau)(2t - \tau)}{320}.$

SPuorur $[0t,\tau\in]$, $\bigr]l_{\frac{\tau}{2}}$ e$,$ s $\tau$ r $\bigl[$ ac:in $t$ e $>$ s d $0$ e, $tf-^{\prime}$ s $\tau$ on $<$ t $00$,, $\frac{\tau}{2}2t$ e$-$ t $\tau\tau$. P $>$ o $0$ u,rd $t$ o $\in$ nc $\bigr]0f,_{\prime}\frac{\tau}{2}(t\bigl[)$: $<t >0$. $0$, $t-\tau < 0$, $2t-\tau < 0$, donc $f^{\prime}(t) > 0$.

Enfin $f(0) = f(\tau) = 0$ et

$2 2$
$f\Bigl(\frac{\tau}{2}\Bigr) = \frac{\bigl( \bigr) \bigl( - \tau\bigr)}{640}^{\frac{\tau}{2} \frac{\tau}{2}} = \frac{\cdot}{640}^{\frac{\tau^{2}}{4} \frac{\tau^{2}}{4}} = \frac{\tau^{4}}{10240} \tau^{=}=^{10} \frac{10000}{10240} = \frac{1000}{1024} = \frac{125}{128}$

fraction irréductible ( $125 = 5^{3}$ et $128 = 2^{7}$ sont premiers entre eux).

$t 0 \frac{\tau}{2} = 5 \tau = 10$

$f^{\prime}(t) 0 + 0 - 0$

$\frac{125}{128}$

$f(t) 0 \nearrow \searrow 0$

$\square$
**Commentaire du correcteur.** La factorisation $f(t) = \frac{t^{2}(t-\tau)^{2}}{640}$ est le geste rentable : elle
donne le signe de $f^{\prime}$ sans étude de trinôme, la positivité de $f$ sans calcul, et surtout elle révèle
que $0$ et $\tau$ sont des racines doubles, donc que $f^{\prime}(0) = f^{\prime}(\tau) = 0$ — information indispensable pour
le tracé de Q31 et pour la continuité $\mathscr{C}^{1}$ du raccord de Q32. Développer brutalement et dériver
un polynôme de degré 4 donne le même résultat mais fait perdre l'information de structure. La
consigne « fraction irréductible » demande enfin de simplifier $\frac{10000}{10240}$ jusqu'au bout et de justifier
l'irréductibilité : $125/128$, pas $1000/1024$.

**Question 31**

**Stratégie.** Exploiter le tableau de variations de Q30 et les trois tangentes horizontales; ajouter
la symétrie de la courbe par rapport à la droite $t = \frac{\tau}{2}$.

**Rédaction.** Pour tout $t \in [0,\tau]$,
$f(\tau - t) = \frac{(\tau - t)^{2}(\tau - t - \tau)^{2}}{640} = \frac{(\tau - t)^{2}t^{2}}{640} = f(t),$

d $fo_{\prime}($ n $0$ c$)$ l $=$ a c $fo_{\prime}$ u $(\tau$ rb$)$ e $=$ es $ft_{\prime}$ s $\bigl(y_{\frac{\tau}{2}}$ m $\bigr)$ é $=$ triq $0$ ueetp $f$ ar rap $=$ p $o_{\frac{125}{128}}$ rt à $\simeq$ la $0$ d$,9$ r $7$ o $7$ it,eovnerotbictaielent $t$ u $=$ ne $\frac{\tau}{2}$ « $=$ c $5$ lo.cAhvee»c $f$ à $(0$ tr$)$ o $=$ is $f$ ta $($ n $\tau$ g$)$ e $=$ nt $0$ s,
$\prime_{\prime} \frac{e}{3}$
$max \surd$
horizontales. Les points d'inflexion s'obtiennent en annulant $f (t) = \frac{6t^{2}-6\tau t+\tau^{2}}{320}$, soit $t = \tau \frac{3\pm}{6}$,
c'est-à-dire $t \simeq 2,11$ s et $t \simeq 7,89$ s.

$f(t)$ (rad)

$\frac{125}{128}$

**inflexion**

$t$ (s)
$\tau/2 \tau$

$\square$

**Commentaire du correcteur.** Un tracé n'est pas un gribouillis : ce qui est évalué, c'est la
présence des tangentes horizontales aux trois points remarquables, la symétrie par rapport à $t = \frac{\tau}{2}$,
l'échelle correcte en ordonnée (le maximum vaut $0,977$, pas $1$) et la légende des axes avec les unités.
L'erreur typique est de dessiner un arc de parabole : $f$ est de degré $4$ et possède deux points
d'inflexion, donc la courbe est nettement plus « aplatie » près de $0$ et de $\tau$ qu'une parabole. Justifier
la symétrie par le calcul $f(\tau - t) = f(t)$ plutôt que « on voit sur le dessin » est un point facile à
prendre.

**Question 32**

**Stratégie.** Décrire la transformation géométrique associée à la relation $f(t) = -f(t - \tau)$, puis
vérifier la régularité du raccord en $t = \tau$.
**Rédaction.** Pour $t \in [\tau,2\tau]$, le point $(t,f(t))$ du graphe se déduit du point $(t - \tau,f(t - \tau))$ de
l'arc précédent par : translation de $\tau$ suivant l'axe des abscisses, puis symétrie par rapport à l'axe
des abscisses. Autrement dit, l'arc sur $[\tau,2\tau]$ est le retourné de l'arc sur $[0,\tau]$.

graphe sur $[\tau,2\tau] =$ translaté de $\tau$ de l'arc initial, puis symétrisé par rapport à $(Ot)$

Comme l'arc initial est lui-même symétrique par rapport à $t = \frac{\tau}{2}$ (Q31), cette transformation coïncide
avec la symétrie centrale de centre $(\tau,0)$ : $f(2\tau - t) = -f(\tau - t) = -f(t)$.
pfléécrhiIonidttielqerupceroé:rtpa $f$ ts $($ io $t$ dn $+$'u.n $2$ L $\tau$ ca$)$ ôtr $=$ éelpa$-$ te $f$ ino $($ dn $t$ a $+$ n $f$ t $(\tau t\tau\right) ===f1-0(tf)$ s., $(t$ pL$-$ uaisl $\tau$ os$)$ iydsmiegénctriofiimqeumeqamuneedn $f$ et ddeésectrl'i $\tau$ at**-** u **a** utn **n** ree **ti** co **p** ôn **é** tdé **r** u **i** p **o** lae **d** tn **i** i **q** dona **u** n **e** lta, t $1$ dé $0$ oranslce; u $2$ qn $\tau$ ue-i

période complète de nage dure $2\tau = 20$ s.
Qualité du raccord. En $t = \tau$ : $f(\tau^{-}) = 0$ et $f(\tau^{+}) = -f(0) = 0$; de même $f^{\prime}(\tau^{-}) = 0$ et
$f^{\prime}(\tau^{+}) = -f^{\prime}(0) = 0$. La loi est donc de classe $\mathscr{C}^{1}$ sur $\mathbb{R}$ : il n'y a ni discontinuité de position ni
discontinuité de vitesse des servomoteurs au changement de côté — c'est précisément à cela que
servent les racines doubles repérées en Q30.

$f(t)$ (rad)

$\frac{125}{128}$

$t$ (s)
$\tau/2 \tau 3\tau/2 2\tau$

$-\frac{125}{128}$

$\square$

**Commentaire du correcteur.** La « signification graphique » attendue est bien une transformation du plan : translation puis symétrie axiale (ou, ce qui revient ici au même, symétrie centrale
de centre $(\tau,0)$). Répondre « $f$ est impaire » est faux : $f$ est positive sur $[0,\tau]$ et n'est pas définie
comme impaire; le mot juste est antipériodique, et la conséquence à énoncer est la $2\tau$-périodicité.
Le contrôle du raccord $\mathscr{C}^{1}$ n'est pas demandé mais c'est exactement l'argument qui justifie le choix
d'un polynôme de degré 4 plutôt que d'une sinusoïde tronquée : une copie qui le mentionne montre
qu'elle a compris l'enjeu d'ingénierie derrière la question.

**Question 33**

**Stratégie.** Les $5$ liaisons pivot ont des axes parallèles et sont pilotées par la même fonction $f$ :
les angles relatifs s'additionnent le long de la chaîne, et les configurations extrêmes correspondent
aux extrema de $f$.
**Rédaction.** Notons $\alpha_{i}(t)$ l'angle de la $i$-ème liaison pivot, $1 \leqslant i \leqslant 5$; par hypothèse $\alpha_{i}(t) = f(t)$
pour tout $i$. Les axes étant parallèles, tous les segments restent dans un même plan et les rotations
se composent : l'orientation du segment $k + 1$ par rapport au segment $k$ vaut $f(t)$, donc l'écart
d'orientation entre le premier segment (côté tête) et le sixième (côté queue) vaut

$\Delta(t) = \sum_{i=1}^{5}\alpha_{i}(t) = 5f(t).$

Configurations extrêmes. D'après Q30 et Q32, $f$ atteint son maximum $\frac{125}{128}$ en $t = \frac{\tau}{2} = 5$ s et son
minimum $-\frac{125}{128}$ en $t = \frac{3\tau}{2} = 15$ s; elle s'annule en $t = 0, \tau, 2\tau$. Donc :

— en $t = 0, \tau, 2\tau$ : tous les angles sont nuls, le robot est parfaitement rectiligne (configuration «
neutre »);
— en $t = \frac{\tau}{2}$ : tous les angles valent $+\frac{125}{128}$ rad, le corps est enroulé au maximum d'un côté (configuration en « C »);

— en $t = \frac{3\tau}{2}$ : tous les angles valent $-\frac{125}{128}$ rad, le corps est enroulé au maximum de l'autre côté («
C » inversé).
Différence d'orientation tête/queue.

$\Delta_{max} = 5 \times \frac{125}{128} = \frac{625}{128} rad \simeq 4,883 rad, \Delta_{max} = \frac{625}{128} \times \frac{180}{\pi}$

$\Delta_{max} \simeq 2,80 \times 10^{2}$ degrés $(\simeq 279,7^{\circ}), \Delta_{min} \simeq -279,7^{\circ}$

soit un écart total de près de $560^{\circ}$ entre les deux configurations extrêmes. $\square$

configuration extrême
$t = \tau/2$ : $5 \times \frac{125}{128}$ rad $\simeq 280^{\circ}$

queue

tête

**Commentaire du correcteur.** Le point de méthode est l'additivité : parce que les axes des
cinq pivots sont parallèles, les angles relatifs s'ajoutent et l'écart tête/queue vaut $5f(t)$ — avec des
axes quelconques il aurait fallu composer des rotations non commutatives, et la réponse n'aurait
plus été une simple somme. Le résultat mérite un commentaire critique, et c'est ce qui distingue une
bonne copie : $280^{\circ}$, c'est presque un tour complet, donc le robot se referme quasiment sur lui-même;
six segments réels entreraient en collision bien avant. Cette « flexion latérale uniforme » est donc un
cas de validation du simulateur en l'absence de forces extérieures, pas une allure de nage réaliste.
Enfin, une ambiguïté d'unité doit être signalée honnêtement : l'énoncé ne précise pas si $f$ est en
radians; l'interprétation en degrés donnerait $5 \times 0,977 \simeq 4,9^{\circ}$, amplitude dérisoire pour un robot
serpentiforme, ce qui confirme la lecture en radians.
## Partie III — Stabilisation du roulis

III.1 — Modélisation du mouvement

$\lambda$
$\frac{A}{O} \vec{y}_{0} \vec{y}_{0}$

$\vec{y}_{1}$
$\vec{x}_{0} \theta$
$\vec{x}_{1}$
$T\vec$
$G \odot\frac{\theta}{1} \vec{x}0$
$\vec{z}_{0} = \vec{z}$
$\vec{x}1 -A\rightarrow G = \ell\vec{x}_{1}$

$m\vec{g}$

Paramétrage du pendule simple à base mobile ( $\vec{x}_{0}$ dirigé vers le bas, $\vec{g} = g \vec{x}_{0}$).

**Question 34**

**Stratégie.** Écrire $-O-\rightarrow G$ dans la base mobile, puis dériver deux fois en tenant compte de $\frac{d\vec x1}{dt} = \dot{\theta} \vec{y}_{1}$

et $\frac{d\vec y1}{dt} = -\dot{\theta}\vec{x}_{1}$.

**Rédaction.** Par$-\rightarrow$ construction $-O\rightarrow A = \lambda\vec{y}_{0}$ (à un vecteur constant suivant $\vec{x}_{0}$ près, sans influence

sur les dérivées) et $AG = \ell\vec{x}_{1}$, avec $\ell$ constant (fil inextensible). Donc
$-O-\rightarrow G = \lambda\vec{y}_{0} + \ell\vec{x}_{1}.$

La base $(\vec{x}_{1},\vec{y}_{1},\vec{z}_{0})$ tourne à la vitesse $\dot{\theta}\vec{z}_{0}$ par rapport à $\mathcal{R}_{0}$, donc $\Bigl[\frac{d\vec x1}{dt}\Bigr]_{\mathcal{R}0} = \dot{\theta} \vec{y}_{1}$ et $\Bigl[\frac{d\vec y1}{dt}\Bigr]_{\mathcal{R}0} = -\dot{\theta}\vec{x}_{1}$.

Il vient
$V\vec (G/\mathcal{R}_{0}) = \dot{\lambda}\vec{y}_{0} + \ell\dot{\theta} \vec{y}_{1},$

puis $\vec{a}(G/\mathcal{R} ) = \ddot{\lambda}\vec{y} + \ell\ddot{\theta}\vec{y} + \ell\dot{\theta}\bigl(-\dot{\theta}\vec{x} \bigr).$
$\frac{0 0 1 1}{\vec a(G/\mathcal{R} ) = \lambda\ddot\vec y + \ell\theta\ddot\vec y - \ell\theta\dot^{2}\vec x}$

$0 0 1 1$
$\square$

**Commentaire du correcteur.** Le terme le plus souvent perdu est l'accélération centripète
$-\ell\dot{\theta}^{2}\vec{x}_{1}$, qui vient de la dérivée de $\vec{y}_{1}$ : c'est pourtant lui qui portera toute la tension du fil en Q36.
Deuxième soin : ne pas mélanger les bases. Le résultat est légitimement exprimé dans une base «
mixte » ( $\vec{y}_{0}$ pour la base mobile du support, $\vec{x}_{1},\vec{y}_{1}$ pour le fil); c'est acceptable et même souhaitable,
à condition de savoir projeter ensuite, ce que font Q35 et Q36. Enfin, la dérivation directe dans $\mathcal{R}_{0}$
est plus sûre qu'un passage par la composition des mouvements : le support étant en translation, il
n'y a pas d'accélération de Coriolis, mais le raisonnement demande une justification supplémentaire
dont on peut se passer.

**Question 35**

**Stratégie.** Le travail élémentaire est $\delta W = F\vec \cdot V\vec (G)dt$; projeter $\vec{x}_{0}$ sur la base mobile. Pour
la conservativité, remonter à la définition : un champ de pesanteur uniforme dérive toujours d'une
énergie potentielle.
**Rédaction.** D'après la figure 7, $\vec{x}_{0}$ est dirigé vers le bas, donc $\vec{g} = g \vec{x}_{0}$ et le poids vaut $m\vec{g} =$
$mg \vec{x}_{0}$. Avec $\vec{x}_{1} = cos\theta \vec{x}_{0} + sin\theta \vec{y}_{0}$ et $\vec{y}_{1} = -sin\theta \vec{x}_{0} + cos\theta \vec{y}_{0}$, on a $\vec{x}_{0} \cdot \vec{y}_{0} = 0$ et $\vec{x}_{0} \cdot \vec{y}_{1} = -sin\theta$.
D'où $\left( \right)$

$\delta W = m\vec{g} \cdot V\vec (G/\mathcal{R}_{0})dt = mg \left(\dot{\lambda} \vec{x}\{_{0}\}\cdot\{\vec{y}\}_{0}+\ell\dot{\theta} \vec{x}\{_{0}\}\cdot\{\vec{y}\}_{1}\right)dt,$

$\frac{=0}{\delta W = -mg\ell sin\theta d\theta}$
$=-sin\theta$

Conservativité. On reconnaît une différentielle exacte : $\delta W = d\bigl(mg\ell cos\theta\bigr) = -dE_{p}$ avec

$E_{p}(\theta) = -mg\ell cos\theta +$ cste

Plus rigoureusement : le champ de pesanteur est uniforme et indépendant du temps, donc le poids
$G$ dé.riIvcei toujours de l'énergie potentielle $E_{p} = -m\vec{g} \cdot -O-\rightarrow G +$ cste, qui ne dépend que de la position de

$-m\vec{g} \cdot -O-\rightarrow G = -mg \vec{x}_{0} \cdot \bigl(\lambda\vec{y}_{0} + \ell\vec{x}_{1}\bigr) = -mg\ell cos\theta,$

la contribution de $\lambda$ étant nulle car $\vec{g} \perp \vec{y}_{0}$. **Le poids est donc conservatif**, et son énergie
potentielle ne dépend même pas du mouvement du support. $\square$

**Remarque.** En revanche, la tension du fil travaille ici, contrairement au pendule simple classique :
$T\vec \cdot V\vec (G) = -T \vec{x}_{1} \cdot (\dot{\lambda}\vec{y}_{0} + \ell\dot{\theta}\vec{y}_{1}) = -T\dot{\lambda}sin\theta /= 0$ dès que le support bouge. La liaison pivot est
parfaite, mais son point d'attache est mobile : un bilan énergétique naïf « la tension ne travaille pas
» serait donc faux, ce qui explique que l'énoncé passe par le principe fondamental de la dynamique
et non par un théorème de l'énergie.

**Commentaire du correcteur.** L'adverbe « rigoureusement » de l'énoncé vise exactement le
piège : on est tenté de répondre « non, la force n'est pas conservative puisque le support bouge ».
C'est faux. Le caractère conservatif est une propriété du champ de force (ici uniforme et stationnaire),
pas des conditions aux limites du problème; le mouvement du support modifie la trajectoire, pas la
mnpaaotrnucterreeqduqeeul $\vec{g}$'aoenfostracoecr.otLhmaopgrroéipnsaollnasàed $\vec{y}$ ic $ff_{0}$ o.émrLepanlècrteeemedanortnqrenueele $E$ ss $u^{p}$ rd $=$ elau$-$ xte $m$ fno $\vec{g}$ sri $\cdot$ co$-O$ e$-$ n $\rightarrow$ s $G$, —qeutiecetollneesltltearateevsaqtiullaeet,lteeensttedrulmeeceiomenntpr $\lambda$ leicpdiotiseinpmtaerqnautît,i

puisque c'est ce qui empêche d'utiliser la conservation de l'énergie mécanique dans la suite.

**Question 36**

**Stratégie.** La tension est portée par $\vec{x}_{1}$ : c'est donc la projection du principe fondamental de la
dynamique sur $\vec{x}_{1}$ qui l'isole (la projection sur $\vec{y}_{1}$, elle, l'élimine et donne l'équation du mouvement
(4)).
**Rédaction.** La masse $m$ est soumise à son poids $mg \vec{x}_{0}$ et à la tension du fil $T\vec = -T \vec{x}_{1}$ (avec
$T \geqslant 0$ : le fil ne peut que tirer $G$ vers $A$). Le principe fondamental de la dynamique dans le référentiel
galiléen s'écrit $m\vec{a}(G/\mathcal{R}_{0}) = mg \vec{x}_{0} - T \vec{x}_{1}$.
Projection sur $\vec{x}_{1}$. Avec Q34 et $\vec{y}_{0} \cdot \vec{x}_{1} = sin\theta$, $\vec{y}_{1} \cdot \vec{x}_{1} = 0$, $\vec{x}_{0} \cdot \vec{x}_{1} = cos\theta$ :

$m\bigl(\ddot{\lambda}sin\theta - \ell\dot{\theta}^{2}\bigr) = mg cos\theta - T,$

d'où la méthode et le résultat :

$T = mg cos\theta + m\ell\dot{\theta}^{2} - m\ddot{\lambda}sin\theta$

$\square$
Ce qu'il reste à faire. L'expression obtenue fait intervenir $\dot{\theta}$, qui ne figure pas dans la liste de
variables de l'énoncé. Pour l'éliminer, il faut connaître $\theta(t)$ : on résout l'équation du mouvement (4),
$\ddot{\theta}+ \frac{\lambda\ddot}{\ell} cos\theta + \frac{g}{\ell} sin\theta = 0$, avec les conditions initiales données, puis on reporte $\dot{\theta}(t)$ dans l'expression
ci-dessus. C'est précisément la marche à suivre que la question demande d'« expliquer »; en dehors
de cas particuliers, cette résolution est numérique (schéma d'Euler ou de Runge–Kutta sur le système
d'ordre 1 équivalent).
Cas particulier où l'élimination est explicite. Si $\ddot{\lambda} = 0$ (support immobile ou en translation
uniforme), la conservation de l'énergie mécanique donne, pour un lâcher sans vitesse depuis $\theta_{0}$,
$\ell\dot{\theta}^{2} = 2g(cos\theta - cos\theta_{0})$, d'où $T = mg (3cos\theta - 2cos\theta_{0})$ : on retrouve la formule classique du
pendule simple.
**Commentaire du correcteur.** L'énoncé emploie le verbe « expliquer », et non « déterminer
» : c'est un signal. Il n'existe pas d'expression de $T$ en fonction des seules variables $(m,g,\ell,\theta,\ddot{\lambda})$, car
$\dot{\theta}$ n'est pas éliminable dans le cas général — le dire explicitement est plus valorisé que d'écrire une
formule fausse en supprimant le terme centrifuge. La bonne réponse comporte donc trois éléments :
le choix de la projection (sur $\vec{x}_{1}$, la seule direction où $T$ apparaît isolée), l'expression obtenue, et le
protocole d'obtention de $\dot{\theta}$ par résolution de (4). L'erreur de signe sur le sens de $T\vec$ est la seconde
source de perte de points : un fil tire, il ne pousse pas.

**Question 37**

**Stratégie.** Injecter $\lambda(t) = X sin(\Omega t)$ dans (4), puis linéariser autour de $\theta = 0$ ( $sin\theta \simeq \theta$,
$cos\theta \simeq 1$), en annonçant clairement l'hypothèse de petites oscillations.
**Rédaction.** Avec $\lambda(t) = X sin(\Omega t)$ : $\dot{\lambda}(t) = X\Omega cos(\Omega t)$ et $\ddot{\lambda}(t) = -X\Omega^{2} sin(\Omega t)$.
Hypothèse. Les conditions initiales sont nulles ( $\theta(0) = 0$, $\dot{\theta}(0) = 0$) et l'amplitude $X$ est petite :
on se place dans le cadre des petites oscillations, $\vert\theta\vert \ll 1$, ce qui autorise $sin\theta = \theta + o(\theta)$ et

$cos\theta = 1 + o(1)$. L'équation (4) devient alors, au premier ordre,

$\ddot{\theta(}t) + \frac{-X\Omega^{2} sin(\Omega t)}{\ell} + \frac{g}{\ell} \theta(t) = 0,$

c'est-à-dire
$\ddot{\theta(}t) + \omega \theta(t) = \Gamma sin(\Omega t), \omega = \frac{g}{\ell}, \Gamma = \frac{X\Omega^{2}}{\ell}$
$2 \surd$

$\square$

Contrôle dimensionnel. $[\omega] = s^{-1}$ (car $[g/\ell] = s^{-2}$) et $[\Gamma] = m \cdot s^{-2}/m = s^{-2}$, homogène à $\omega^{2}\theta$
avec $\theta$ sans dimension : cohérent.
**Commentaire du correcteur.** L'hypothèse de linéarisation n'est pas donnée par l'énoncé à
cet endroit : il faut l'annoncer et la justifier, sinon la manipulation est injustifiée. Deuxième point :
linéariser signifie ne garder que l'ordre 1; conserver $cos\theta \simeq 1 - \frac{\theta^{2}}{2}$ tout en écrivant $sin\theta \simeq \theta$ est
incohérent et complique inutilement. Troisième : $\omega$ est la pulsation propre du pendule, indépendante
de l'excitation, tandis que $\Gamma$ croît comme $\Omega^{2}$ — remarque importante pour Q40, car une houle rapide
excite d'autant plus fort. Le contrôle d'homogénéité, qui prend une ligne, écarte les erreurs de type
$\Gamma = X\Omega^{2}$ ou $\omega = g/\ell$.

**Question 38**

**Stratégie.** Solution générale = solution générale de l'équation homogène $+$ une solution particulière, cherchée sous la forme $K sin(\Omega t)$ puisque $\Omega /= \omega$ ; puis appliquer les conditions initiales à la
solution totale.
**Rédaction.** Homogène. $\ddot{\theta} + \omega^{2}\theta = 0$ a pour équation caractéristique $r^{2} + \omega^{2} = 0$, de racines
$\pm i\omega$ : les solutions réelles sont $t \mapsto Acos(\omega t) + B sin(\omega t)$, $(A,B) \in \mathbb{R}^{2}$.
Particulière. Cherchons $\theta_{p}(t) = K sin(\Omega t)$. Alors $\ddot{\theta_{p}}+\omega^{2}\theta_{p} = K(\omega^{2}-\Omega^{2})sin(\Omega t)$, égal à $\Gamma sin(\Omega t)$
pour
$K = \frac{\Gamma}{\omega^{2} - \Omega^{2}} ($ licite car $\Omega /= \omega,$ donc $\omega^{2} /= \Omega^{2}$ pour $\Omega,\omega > 0).$

Solution générale. $\theta(t) = Acos(\omega t) + B sin(\omega t) + K sin(\Omega t)$.
Conditions initiales. $\theta(0) = A = 0$. Puis $\dot{\theta}(t) = B\omega cos(\omega t) + K\Omega cos(\Omega t)$ donne $\dot{\theta}(0) = B\omega +$
$K\Omega = 0$, soit $B = -\frac{K\Omega}{\omega}$. Finalement

$\theta(t) = \frac{\Gamma}{\omega^{2} - \Omega^{2}} \bigl(sin(\Omega t) - \frac{\Omega}{\omega} sin(\omega t)\bigr) = \frac{X\Omega^{2}}{g - \ell\Omega^{2}} \Bigl(sin(\Omega t) - \Omega\surd\frac{\ell}{g} sin\bigl(\surd\frac{g}{\ell} t\bigr)\Bigr)$

$\square$

**Commentaire du correcteur.** Deux fautes classiques. La première est d'appliquer les conditions initiales à la seule solution homogène, ce qui donne $A = B = 0$ et une solution fausse : elles
portent sur la solution complète. La seconde est d'oublier de justifier $\omega^{2} /= \Omega^{2}$ — c'est exactement
l'hypothèse $\Omega /= \omega$ de l'énoncé, et c'est ce qui sépare cette question de la suivante. On notera enfin
que $\theta$ est somme de deux sinusoïdes de pulsations différentes : le mouvement n'est périodique que
si $\Omega/\omega$ est rationnel; c'est le régime dit de battements lorsque $\Omega$ est proche de $\omega$, point qu'il faudra
exploiter en Q40.

**Question 39**

**Stratégie.** À la résonance, $sin(\omega t)$ est solution de l'équation homogène : la solution particulière
doit être cherchée avec un facteur $t$.

**Rédaction.** Pour $\Omega = \omega$, l'équation devient $\ddot{\theta} + \omega^{2}\theta = \Gamma sin(\omega t)$. Comme $t \mapsto sin(\omega t)$ est
solution de l'équation homogène, on cherche une solution particulière de la forme $\theta_{p}(t) = \mu tcos(\omega t)$.
En posant $u(t) = tcos(\omega t)$ :

$u^{\prime}(t) = cos(\omega t) - \omega tsin(\omega t), u^{\prime\prime}(t) = -2\omega sin(\omega t) - \omega^{2}tcos(\omega t),$

donc $u^{\prime\prime} + \omega^{2}u = -2\omega sin(\omega t)$. Ainsi $\theta_{p} = \mu u$ convient pour $-2\mu\omega = \Gamma$, c'est-à-dire $\mu = -\frac{\Gamma}{2\omega}$.
La solution générale est $\theta(t) = Acos(\omega\bigl(t)+B sin(\omega t)-\frac{\Gamma}{2\omega}tco\bigr)s(\omega t)$. Les conditions initiales donnent
$\theta(0) = A = 0$, puis $\dot{\theta}(t) = B\omega cos(\omega t)-\frac{\Gamma}{2\omega} cos(\omega t)-\omega tsin(\omega t)$ et $\dot{\theta}(0) = B\omega-\frac{\Gamma}{2\omega} = 0$, soit $B = \frac{\Gamma}{2\omega^{2}}$.

$\theta(t) = \frac{\Gamma}{2\omega^{2}}\Bigl(sin(\omega t) - \omega tcos(\omega t)\Bigr), \omega = \surd\frac{g}{\ell}, \Gamma = \frac{X\Omega^{2}}{\ell} = \frac{Xg}{\ell^{2}}$

$\square$

**Commentaire du correcteur.** L'erreur fatale est d'essayer $\theta_{p} = K sin(\omega t)$ : on aboutit à
$0 = \Gamma$, contradiction qui doit immédiatement faire ajouter le facteur $t$. Une alternative parfaitement
acceptable consiste à passer en complexes et à chercher $\frac{\theta}{i p}_{p} = \frac{K}{et}te^{i\omega t}$. Deux détails de rédaction :
ne pas oublier que $\Omega = \omega$ entraîne $\Gamma = \frac{X\omega^{2}}{\ell} = \frac{Xg}{\ell^{2}}$, ce qu erm d'exprimer le résultat en données
physiques; et vérifier a posteriori que $\theta(0) = 0$ et $\dot{\theta}(0) = 0$ sur l'expression finale, ce qui coûte deux
lignes et sécurise Q40.

**Question 40**

**Stratégie.** Comparer la nature des deux solutions : somme bornée de sinusoïdes d'un côté, terme
en $tcos(\omega t)$ non borné de l'autre. Conclure sur la validité du modèle.
**Rédaction.** Cas $\Omega /= \omega$. La solution est une somme de deux sinusoïdes, donc **bornée** :

$\vert\theta(t)\vert \leqslant \frac{\vert\Gamma\vert}{\vert\omega^{2} - \Omega^{2}\vert} \bigl(1 + \frac{\Omega}{\omega}\bigr)$ pour tout $t.$

Le mouvement est quasi-périodique (périodique si et seulement si $\Omega/\omega \in \mathbb{Q}$). Deux comportements
limites méritent d'être signalés :
— si $\Omega$ est loin de $\omega$, l'amplitude reste faible : le robot suit sans dommage l'excitation de la houle;
— si $\Omega \rightarrow \omega$, le facteur $\frac{1}{\vert\omega^{2}-\Omega^{2}\vert}$ diverge : l'amplitude devient très grande et l'on observe des batte-
ments, l'enveloppe de $\theta$ oscillant lentement à la pulsation $\frac{\vert\Omega-\omega\vert}{2}$.

Cas $\Omega = \omega$ (résonance). Le terme $-\frac{\Gamma}{2\omega}tcos(\omega t)$ est un **terme séculaire** : l'amplitude croît
linéairement avec le temps et $\theta$ n'est pas bornée. Le balancier s'amplifie indéfiniment.
Conséquences.
— Lnam'aesodtritvpieslrsugesmenveacnelatbe(slfetrou(tintlefmaaruetnedftrasacivttisdrqeuuveemunoxirddèàelell'':éeqdauuèas)t,qiqouunei( $\vert$ l4 $\theta$ im) $\vert$ cicteoesmrsaepitldèl't'êaet)mr,epepltietltu'iodtn,elàaa uldinneeépavlrauilsseauntriéogfinlnigdieéemtQoa3ui7st

élevée.
— Physiquement, le robot TRIX doit donc **éviter** que la pulsation de la houle soit voisine de sa
$\frac{NA}{g/\ell}$
pulsation propre $\omega = \surd$ , faute de quoi le roulis s'amplifie jusqu'au chavirement (angle $\theta_{C}$ de
Q9).

$\Omega /= \omega : \theta$ bornée (battements si $\Omega \simeq \omega) ;$
$\Omega = \omega :$ amplitude $\propto t,$ résonance, modèle invalidé.

$\square$

$\theta(t)$

$\Omega = 0,8\omega /= \omega$ **: borné**
$\Omega = \omega$ **: résonance,** $\vert\theta\vert \sim \frac{\Gamma}{2\omega}t$

$t$
$10 20 30$

**Commentaire du correcteur.** Le mot « commenter » attend plus qu'un constat : il faut (i)
qualifier chaque cas (borné / non borné), (ii) donner l'ordre de grandeur ou le majorant dans le
premier cas et la loi de croissance dans le second, et (iii) tirer la conséquence physique. Le point qui
distingue une copie de très bon niveau est la critique du modèle : une amplitude qui tend vers l'infini
n'a aucun sens physique, et il faut dire pourquoi (linéarisation, absence de dissipation). Signaler le
phénomène de battements au voisinage de la résonance est un plus qui prépare directement la partie
III.2, où l'on retrouvera la même géographie — un intervalle de pulsations « dangereuses » autour
de $\omega$.

III.2 — Stabilité de l'équation linéaire

III.2.1 — Théorie de perturbation naïve au premier ordre

**Question 41**

**Stratégie.** Écrire $2\Omega t = 2\omega t + 2(\Omega - \omega)t$ et développer le cosinus d'une somme, en majorant
$\vert sinu\vert \leqslant \vert u\vert$ et $\vert1 - cosu\vert \leqslant \frac{u^{2}}{2}$.

**Rédaction.** Par hypothèse $\Omega = \omega +_{\delta\rightarrow}O_{0}(\delta)$ : il existe une fonction $\mu$ bornée au voisinage de $0$
telle que $\Omega - \omega = \delta \mu(\delta)$. Fixons $t \in \mathbb{R}$. La formule d'addition donne

$cos(2\Omega t) = cos\bigl(2\omega t + 2(\Omega - \omega)t\bigr) = cos(2\omega t)cos\bigl(2(\Omega - \omega)t\bigr) - sin(2\omega t)sin\bigl(2(\Omega - \omega)t\bigr).$

Or, pour tout réel $u$, $\vert sinu\vert \leqslant \vert u\vert$ et $\vert1 - cosu\vert \leqslant \frac{u^{2}}{2}$. Avec $u = 2(\Omega - \omega)t = 2\delta\mu(\delta)t$ :

$\vert sin\bigl(2(\Omega - \omega)t\bigr)\vert \leqslant 2\vert t\vert\vert\mu(\delta)\vert\delta =_{\delta\rightarrow}O_{0}(\delta), \vert1 - cos\bigl(2(\Omega - \omega)t\bigr)\vert \leqslant 2t^{2}\mu(\delta)^{2}\delta^{2} =_{\delta\rightarrow}O_{0}(\delta^{2}).$

En reportant, et puisque $\vert cos(2\omega t)\vert \leqslant 1$, $\vert sin(2\omega t)\vert \leqslant 1$ :

$cos(2\Omega t) = cos(2\omega t) +_{\delta\rightarrow}O_{0}(\delta) ($ à $t$ fixé$)$

$\square$

**Commentaire du correcteur.** La nuance décisive, et c'est elle qui donne son sens à toute la
suite du sujet, est que ce développement est valable à $t$ fixé (ou uniformément sur tout intervalle
bbdieoerntneémqudpeestlà'eamlpappqrsuo)e,xlimlmeala'itésino **p** on **a** n **s** cseé **u** cd **n** oé **i** ng **fo** srat **r** ad **m** tee **é** rd **m** aè,s **e** a **n** qp **t** urèe **s** s **u** $t$ Q **r** d4e $\mathbb{R}$ 6v,i:eqlnautemdleeajtlo'eorrarmdtireoenséddceuu $1$ lar$/$ ei $\delta$ rs.eteCdce'eovsnitetnieetxnadtc'uotenrmdfraeecnt $1$ te,lu'eértc $\vert$ hc $t\vert$'e,elslseti

la raison d'être de la méthode de Poincaré–Lindstedt de III.2.2. Une copie qui écrit simplement
« $\Omega \simeq \omega$ donc $cos2\Omega t \simeq cos2\omega t$ » obtient le résultat sans en voir la limite; le mot « montrer »
demande les deux inégalités classiques.

**Question 42**

d $O$' $($ o $\delta$ r $S_{2}$ d$)$ **t** r **r** eg **a** r $0$ **t** â, **é** cp **g** eu **i** a **e** isu**.** rSfeaumcbtpsetluiatrcue $\delta$ erre $c\theta$ n $o^{\delta}s$ p $(=$ r $2$ é $\Omega\theta$ f $a^{0}t)$ c $+$ tpe $\delta$ au $\theta$ r $r^{1}$. $+coOs\left(2\delta\omega^{2})t)$ d $+$ an $O$ s $($ ( $\delta$ 6$)$),(Qut4il1i)seernqcuoen $\theta s^{0}$ taatnannutlequeexal'cetrermeuerntrelt'éoqmubaetioenn

**Rédaction.** On a $\theta_{\delta} = \theta_{0} + \delta\theta_{1} +_{\delta\rightarrow}O_{0}(\delta^{2})$ avec $\theta_{1}$ de classe $\mathscr{C}^{2}$, donc $\ddot{\theta_{\delta}} = \ddot{\theta_{0}} + \delta\ddot{\theta_{1}} +_{\delta\rightarrow}O_{0}(\delta^{2})$.

Membre de gauche.
$\ddot{\theta_{\delta}} + \omega^{2}\theta_{\delta} = \bigl(\{\ddot{\theta_{0}} +\}\{\omega^{2}\theta_{0}\bigr)\}+\delta\bigl(\ddot{\theta_{1}} + \omega^{2}\theta_{1}\bigr) +_{\delta\rightarrow}O_{0}(\delta^{2}) = \delta\bigl(\ddot{\theta_{1}}(t) + \omega^{2}\theta_{1}(t)\bigr) +_{\delta\rightarrow}O_{0}(\delta^{2}).$

$=0$ **(éq. (7))**

Membre de droite. D'après Q41, $cos(2\Omega t) = cos(2\omega t) + O(\delta)$, et $\theta_{\delta} = \theta_{0} + O(\delta)$, donc
$-\omega^{2}\delta cos(2\Omega t)\theta_{\delta}(t) = -\omega^{2}\delta\bigl(cos(2\omega t) + O(\delta)\bigr)\bigl(\theta_{0}(t) + O(\delta)\bigr) = -\delta\omega^{2} cos(2\omega t)\theta_{0}(t) +_{\delta\rightarrow}O_{0}(\delta^{2}),$

le facteur $\delta$ en préfacteur transformant tous les $O(\delta)$ en $O(\delta^{2})$. Avec $\theta (t) = Acos(\omega t) + B sin(\omega t)$ :
$\frac{0}{\delta\bigl(\theta\ddot (t) + \omega^{2}\theta (t)\bigr) = -\delta\omega^{2} cos(2\omega t)\bigl(Acos(\omega t) + B sin(\omega t)\bigr) + O (\delta^{2})}$

$1 1 \delta\rightarrow0$

$\square$

**Commentaire du correcteur.** L'exercice est un exercice de comptabilité des ordres, et c'est
là que les copies dérapent. Trois points à surveiller : le terme d'ordre $0$ disparaît exactement (c'est
l'équation (7), et il faut le dire); le produit $cos(2\Omega t)\times\theta_{\delta}$ engendre deux erreurs en $O(\delta)$, toutes deux
absorbées par le préfacteur $\delta$ ; et la notation $O(\delta^{2})$ doit rester à $t$ fixé, conformément à Q41. On
remarquera au passage que l'énoncé écrit dans le résultat $\theta_{1}(t)+\omega^{2}\theta_{1}(t)$ là où il faut manifestement
lire $\ddot{\theta_{1}}(t) + \omega^{2}\theta_{1}(t)$ : c'est une coquille de l'énoncé (les points de dérivation ont sauté), qu'il est
légitime de signaler comme l'y invite la consigne liminaire, puis de corriger silencieusement.

**Question 43**

**Stratégie.** Linéariser les produits de fonctions trigonométriques par les formules de transformation produit–somme.
**Rédaction.** Pour tous réels $a,b$ :
$cosacosb = \frac{1}{2}\bigl[cos(a - b) + cos(a + b)\bigr], cosasinb = \frac{1}{2}\bigl[sin(a + b) - sin(a - b)\bigr].$

Avec $a = 2\omega t$ et $b = \omega t$ :
$cos(2\omega t)cos(\omega t) = \frac{1}{2}\bigl[cos(\omega t) + cos(3\omega t)\bigr], cos(2\omega t)sin(\omega t) = \frac{1}{2}\bigl[sin(3\omega t) - sin(\omega t)\bigr].$

En reportant dans l'équation (8) :
$\ddot{\theta_{1}} + \omega^{2}\theta_{1} = -\omega^{2} \bigl[\frac{A}{2}\bigl(cos(3\omega t) + cos(\omega t)\bigr) + \frac{B}{2}\bigl(sin(3\omega t) - sin(\omega t)\bigr)\bigr],$

soit $\Bigl( \Bigr)$
$\ddot{\theta_{1}}(t) + \omega^{2}\theta_{1}(t) = -\frac{\omega^{2}}{2} Acos(3\omega t) + Acos(\omega t) + B sin(3\omega t) - B sin(\omega t)$

$\square$

**Commentaire du correcteur.** Le seul risque est le signe du terme en $sin(\omega t)$, qui provient
de $-sin(a - b) = -sin(\omega t)$ : c'est lui qui produira le coefficient $c$ de signe opposé en Q45. Retenir
plutôt les formules d'Euler que les formules produit–somme est une stratégie sûre si on a un doute.
Un commentaire structurel mérite d'être fait : le second membre contient des termes à la pulsation
$\omega$, c'est-à-dire résonants avec l'opérateur $\frac{d^{2}}{dt^{2}} + \omega^{2}$ du membre de gauche. Les termes séculaires ne
sont donc pas un accident de calcul mais une conséquence inévitable de la structure de l'équation
— c'est le cœur du phénomène de résonance paramétrique que le sujet étudie.

**Question 44**

**Stratégie.** Deux méthodes également valables. La plus dans l'esprit du programme : munir
l'espace d'un produit scalaire (celui des séries de Fourier) et montrer que la famille est orthogonale
de vecteurs non nuls, donc libre. La plus élémentaire : évaluer une combinaison linéaire nulle et ses
dérivées successives en $0$.
**Rédaction.** Méthode 1 (orthogonalité). Posons $T = \frac{2\pi}{\omega}$ et, sur l'espace $\mathcal{C}(\mathbb{R},\mathbb{R})$ restreint aux
fonctions $T$-périodiques, $\langle f,h\rangle = \frac{1}{T} \int_{0}^{T} f(t)h(t)dt$ : c'est un produit scalaire (bilinéaire, symétrique,
positif, et défini par continuité). Les quatre fonctions $g_{1},g_{2},g_{3},g_{4}$ sont $T$-périodiques. Les calculs
classiques de coefficients de Fourier donnent, pour $k,l \in \{1,3\}$ :

$\langle cos(k\omega\cdot),cos(l\omega\cdot)\rangle = \frac{\delta_{k,l}}{2}, \langle sin(k\omega\cdot),sin(l\omega\cdot)\rangle = \frac{\delta_{k,l}}{2}, \langle cos(k\omega\cdot),sin(l\omega\cdot)\rangle = 0.$

La famille $(g_{1},g_{2},g_{3},g_{4})$ est donc orthogonale, et chacun de ses vecteurs est non nul (de norme $\surd\frac{1}{2}$).
Or toute famille orthogonale de vecteurs non nuls est libre : la famille est libre.
Méthode 2 (évaluation des dérivées en $0$). Soit $(\alpha,\beta,\gamma,\eta) \in \mathbb{R}^{4}$ tel que la fonction $h = \alpha g_{1} +$
$\beta g_{2} + \gamma g_{3} + \eta g_{4}$ soit nulle sur $\mathbb{R}$, c'est-à-dire

$\forall t \in \mathbb{R}, \alpha cos(\omega t) + \beta sin(\omega t) + \gamma cos(3\omega t) + \eta sin(3\omega t) = 0.$

$h$ est de classe $\mathscr{C}^{\infty}$ et toutes ses dérivées sont nulles. En évaluant en $t = 0$ :

$h(0) = \alpha+\gamma = 0, h^{\prime}(0) = \omega(\beta+3\eta) = 0, h^{\prime\prime}(0) = -\omega^{2}(\alpha+9\gamma) = 0, h^{\prime\prime\prime}(0) = -\omega^{3}(\beta+27\eta) = 0.$

Comme $\omega /= 0$, on obtient $\alpha + \gamma = 0$ et $\alpha + 9\gamma = 0$, d'où $8\gamma = 0$ puis $\gamma = \alpha = 0$; et $\beta + 3\eta = 0$,
$\beta + 27\eta = 0$, d'où $24\eta = 0$ puis $\eta = \beta = 0$.

$(g_{1},g_{2},g_{3},g_{4})$ est une famille libre de $\mathcal{C}(\mathbb{R},\mathbb{R})$

$\square$

**Commentaire du correcteur.** La faute de méthode consiste à « identifier les coefficients »
en invoquant l'unicité d'une écriture — c'est précisément ce qu'il s'agit de démontrer, l'argument
est circulaire. Les deux méthodes ci-dessus sont attendues comme alternatives, pas comme cumul;
la méthode par orthogonalité est la plus élégante et s'inscrit exactement dans la section « séries
de Fourier » du programme, qui présente les sommes partielles comme des projections orthogonales
pour ce produit scalaire. La méthode par dérivations successives ne demande aucune intégrale mais
exige d'aller jusqu'à l'ordre 3 : se contenter de $h(0)$ et $h^{\prime}(0)$ donne deux équations pour quatre
inconnues et ne conclut pas. Une troisième voie, licite aussi, consiste à évaluer $h$ en quatre valeurs
bien choisies de $t$ et à montrer que le déterminant du système est non nul — plus lourde.

**Question 45**

**Stratégie.** Les deux membres de l'équivalence donnée par l'énoncé sont des combinaisons linéaires de $g_{1},g_{2},g_{3},g_{4}$ ; la liberté établie en Q44 autorise l'identification des coefficients, et l'on
résout quatre équations découplées.
**Rédaction.** L'équivalence admise s'écrit, pour tout $t \in \mathbb{R}$,

$-8\omega^{2}\bigl(ag_{3}(t) + bg_{4}(t)\bigr) + 2\omega\bigl(dg_{1}(t) - cg_{2}(t)\bigr) = -\frac{\omega^{2}}{2}\bigl(Ag_{3}(t) + B g_{4}(t) + Ag_{1}(t) - B g_{2}(t)\bigr).$

La différence des deux membres est une combinaison linéaire nulle de la famille $(g_{1},g_{2},g_{3},g_{4})$, libre

d'après Q44 : tous les coefficients sont donc nuls, ce qui donne quatre équations (avec $\omega /= 0$) :

$g_{3} : -8\omega^{2}a = -\frac{\omega^{2}}{2}A =\Rightarrow a = \frac{A}{16},$

$g_{4} : -8\omega^{2}b = -\frac{\omega^{2}}{2}B =\Rightarrow b = \frac{B}{16},$

$g_{1} : 2\omega d = -\frac{\omega^{2}}{2}A =\Rightarrow d = -\frac{\omega A}{4},$

$g_{2} : -2\omega c = \frac{\omega^{2}}{2}B =\Rightarrow c = -\frac{\omega B}{4}.$

En reportant dans $\theta_{1}(t) = acos(3\omega t) + bsin(3\omega t) + ctcos(\omega t) + dtsin(\omega t)$ :

$\forall t \in \mathbb{R}, \theta_{1}(t) = \frac{A}{16} cos(3\omega t) + \frac{B}{16} sin(3\omega t) - \frac{\omega B}{4} tcos(\omega t) - \frac{\omega A}{4} tsin(\omega t)$

$\square$

**Commentaire du correcteur.** Le mot clé est « en déduire » : l'identification des coefficients
n'est légitime que grâce à la liberté démontrée en Q44, et il faut le dire explicitement — c'est le seul
contenu logique de la question, le reste étant quatre divisions. Attention au signe du coefficient $c$,
qui vient du $-B$ des deux membres (le $-c$ à gauche et le $-B$ à droite se compensent en signe, d'où
$c < 0$ si $B > 0$). Un dernier point de vocabulaire : $\theta_{1}$ ainsi obtenue est une solution particulière
de (8); la solution générale s'obtient en ajoutant une solution de l'équation homogène, ce dont Q46
aura absolument besoin.

**Question 46**

**Stratégie.** Imposer les conditions initiales ordre par ordre en $\delta$ : d'abord sur $\theta_{0}$ (ordre $\delta^{0}$), ce
qui fixe $A$ et $B$ ; ensuite sur $\theta_{1}$ (ordre $\delta^{1}$), ce qui fixe la solution homogène qu'on peut ajouter à la
solution particulière de Q45.
**Rédaction.** Écrivons $\theta_{\delta}(0) = \Theta_{0}$ et $\dot{\theta}_{\delta}(0) = 0$ avec $\theta_{\delta} = \theta_{0}+\delta\theta_{1}+O(\delta^{2})$. Ces égalités devant valoir
pour tout $\delta$ assez petit, on identifie les puissances de $\delta$ (unicité du développement asymptotique) :

ordre $\delta^{0} : \theta_{0}(0) = \Theta_{0}, \dot{\theta}_{0}(0) = 0;$ ordre $\delta^{1} : \theta_{1}(0) = 0, \dot{\theta}_{1}(0) = 0.$

Ordre $0$. $\theta_{0}(t) = Acos(\omega t) + B sin(\omega t)$ donne $\theta_{0}(0) = A = \Theta_{0}$ et $\dot{\theta}_{0}(0) = B\omega = 0$, d'où

$A = \Theta_{0}, B = 0, \theta_{0}(t) = \Theta_{0} cos(\omega t).$

Ordre $1$. Avec $A = \Theta_{0}$ et $B = 0$, la solution particulière de Q45 devient $\theta_{1}(t) = \frac{\Theta0}{16} cos(3\omega t) -$
$\widetilde$
$\frac{\Theta0\omega}{4}tsin(\omega t)$. La solution générale de (8) est $\theta_{1} = \theta_{1} + \alpha cos(\omega t) + \beta sin(\omega t)$. Or
$\widetilde$
$\theta\widetilde_{1}(0) = \frac{\Theta_{0}}{16}, \dot{\theta}\widetilde_{1}(t) = -\frac{3\omega\Theta_{0}}{16} sin(3\omega t) - \frac{\Theta_{0}\omega}{4}\bigl(sin(\omega t) + \omega tcos(\omega t)\bigr) =\Rightarrow \dot{\theta}\widetilde_{1}(0) = 0.$

Les conditions $\theta_{1}(0) = 0$ et $\dot{\theta}_{1}(0) = 0$ donnent donc $\frac{\Theta0}{16} + \alpha = 0$ et $\beta\omega = 0$, soit $\alpha = -\frac{\Theta0}{16}$ et $\beta = 0$.
Finalement $\bigl( \bigr)$
$\theta_{1}(t) = \frac{\Theta_{0}}{16} cos(3\omega t) - cos(\omega t) - \frac{\Theta_{0}\omega}{4} tsin(\omega t),$

d'où

$\forall t \in \mathbb{R}, \theta_{\delta}(t) = \Theta_{0} cos(\omega t) + \delta \bigl(\frac{\Theta_{0}}{16}\bigl(cos(3\omega t) - cos(\omega t)\bigr) - \frac{\Theta_{0}\omega}{4} tsin(\omega t)\bigr) +_{\delta\rightarrow}O_{0}(\delta^{2})$

$\square$

**Commentaire du correcteur.** C'est la question la plus subtile de la sous-partie, et elle se joue
en deux temps qu'il ne faut pas confondre. Premier temps : les conditions initiales portent sur $\theta_{\delta}$,
pas sur $\theta_{0}$ seule; comme elles doivent être vraies pour tout $\delta$ petit, on les répartit ordre par ordre,
ce qui donne $\theta_{1}(0) = 0$ et $\dot{\theta}_{1}(0) = 0$ — argument d'unicité du développement asymptotique qu'il
faut nommer. Second temps : la solution de (8) trouvée en Q45 est une solution particulière ; si on
Cfso'e'renmstucolle'netrfiernenautlere,.laoLnpelnureésspufrleétuqattuepsneatseli,staeettnisesflualeiitreeesc $\theta$ t $o^{1}$ dm $(0$ émt$)$ eec $=$ tlae $0$ bsleeutjiemitl mml'iéandndiqaiqtuueemelee:nlttaeerpmneteviét$-$ eri $fi^{\frac{\Theta0}{16}}$ coarn $c$ rt $o$ e $s$ c $\theta(t_{\delta}\omega$ i $($ o $0t$ n $\right)$ hd $=$ aur $\Theta$ m $r_{0}$ éossnuuilqtraultae.

en $3\omega$ est inoffensive, mais le terme séculaire $-\delta\frac{\Theta0\omega}{4}tsin(\omega t)$ cesse d'être une « petite correction »
dès que $t \sim \frac{1}{\delta}$, ce qui ruine le développement — d'où la méthode suivante.

III.2.2 — Utilisation de la méthode de Poincaré–Lindstedt

**Question 47**

**Stratégie.** Pour une matrice $2 \times 2$, passer par la trace et le déterminant : $\chi_{M}(X) = X^{2} -$
$tr(M)X + det(M)$.
**Rédaction.** Posons, pour alléger,

$u = \frac{\omega\delta}{4}, v = \Omega - \omega, M = \bigl(uv --uv\bigr).$

Alors $tr(M) = u - u = 0$ et $det(M) = u \times (-u) - (-v) \times v = v^{2} - u^{2}$. Le polynôme caractéristique
vaut donc
$\chi_{M}(X) = X^{2} - tr(M)X + det(M) = X^{2} + \bigl(v^{2} - u^{2}\bigr),$

et ses racines vérifient $X^{2} = u^{2} - v^{2}$ :

$\sqrt{\bigl( \bigr)^{2}}$
$\lambda_{\pm} = \pm \frac{\omega\delta}{4} - (\Omega - \omega)^{2}$

au sens suivant :
$\sqrt{u^{2} - v^{2}}$
— si $\vert\frac{\omega\delta}{4}\vert > \vert\Omega - \omega\vert$ : deux valeurs propres **réelles** distinctes $\pm r$ avec $r = > 0$;
— si $\frac{\omega\delta}{4\surd}_{\frac{< \vert\Omega-}{v^{2} - u^{2}}}\omega\vert$ : deux valeurs propres **complexes conjuguées** purement imaginaires $\pm i\varphi$ avec
— s $\varphi$ i $=\vert\frac{\omega\delta}{4}\vert = \vert\Omega - >\omega\vert0$:; $0$ est valeur propre double.

$\square$

**Commentaire du correcteur.** Le piège est le calcul du déterminant : les termes anti-diagonaux
sont $-v$ et $+v$, donc leur produit vaut $-v^{2}$ et il faut le soustraire, d'où $detM = -u^{2}+v^{2}$. Une erreur
de signe ici inverse complètement la conclusion de stabilité de Q52. Deuxième exigence : discuter les
trois cas, car l'énoncé demande les valeurs propres « réelles ou complexes » — la formule seule, sans
discussion, ne dit pas dans quel corps vivent les racines, ce qui est pourtant tout l'objet de Q48.
On remarquera enfin que $tr(M) = 0$ force les valeurs propres à être opposées : le système est soit
oscillant (imaginaires pures), soit hyperbolique (une direction contractante, une dilatante). Il n'y a
pas d'amortissement possible — cohérent avec l'absence de frottement dans le modèle.

**Question 48**

**Stratégie.** Utiliser la condition nécessaire de diagonalisabilité dans $\mathcal{M}_{2}(\mathbb{R})$ : le polynôme caractéristique doit être scindé sur $\mathbb{R}$.

$X^{2}$ **R** $+$ **é** $($ **d** $v^{2}$ **ac**$-$ **ti** $uo^{2}$ **n**$)$**.** nS'aupapuocsuonnes r $\vert a^{\frac{\omega\delta}{4}}$ ci $\vert$ ne $<$ ré $\vert\Omega$ ell$-$ e ( $\omega$ s $\vert$ o,mcm'eset-dà'-udnireca $\vert$ r $u$ r $\vert$ é $<$ et $\vert$ d $v$' $\vert$ u. nAlroéresl $v$ s $t^{2}$ ri$-$ ct $u$ e $m^{2}$ e $>$ nt $0$ peotsi $\chi$ t $i^{M}$ f). $(X$ O$)$ r $=$ si

$M$ était diagonalisable dans $\mathcal{M}_{2}(\mathbb{R})$, elle serait semblable à une matrice diagonale réelle $diag(\lambda_{1},\lambda_{2})$
avec $\lambda_{1},\lambda_{2} \in \mathbb{R}$, et son polynôme caractéristique $(X-\lambda_{1})(X-\lambda_{2})$ serait scindé sur $\mathbb{R}$ : contradiction.

Si $\vert\frac{\omega\delta}{4}\vert < \vert\Omega - \omega\vert, M$ n'est pas diagonalisable dans $\mathcal{M}_{2}(\mathbb{R}).$
$\sqrt{v^{2} - u^{2}}$
En revanche, $\chi_{M}$ possède deux racines complexes distinctes $\pm i\varphi$ avec $\varphi = > 0$, donc $M$
est diagonalisable dans $\mathcal{M}_{2}(\mathbb{C})$ — ce qui prépare Q49. $\square$

**Commentaire du correcteur.** La question ne porte pas sur un calcul mais sur une distinction
de cours : diagonalisable dans quel corps. La rédaction attendue invoque la condition nécessaire «
polynôme caractéristique scindé sur $\mathbb{K}$ », qui figure explicitement au programme. Répondre « non
car les valeurs propres sont complexes » est juste dans l'esprit mais doit être argumenté par cette
condition, faute de quoi le raisonnement n'est pas démontré. Ajouter que $M$ est diagonalisable sur
$\mathbb{C}$ est un bon réflexe : la question suivante l'exploite immédiatement, et cela montre qu'on n'a pas
confondu « non diagonalisable » avec « non diagonalisable en tant que telle ». Géométriquement,
une matrice réelle de trace nulle et de déterminant strictement positif engendre un flot elliptique :
les trajectoires du système $\dot{X} = MX$ sont des ellipses, ce qui est exactement le contenu de Q50.

**Question 49**

**Stratégie.** Deux valeurs propres complexes distinctes en dimension $2$ entraînent la diagonalisabilité dans $\mathcal{M}_{2}(\mathbb{C})$; il suffit ensuite d'exhiber $P$ pour être complet.

$\sqrt{2 \bigl( \bigr)^{2}}$
vvaallee **R** uurr **é** ss **d** pp **a** rr **c** oo **t** pp **i** rr **o** ee **n** ss**.** ddPeisot $M$ sinoncstsoens $\varphi$ te $=i$ s $\varphi$ t deita $(\Omega-$ go $i-$ n $\varphi$ a, $\omega$ lid$)$ siasb$-$ tilnec $d^{\frac{\omega\delta}{4}}$ teasnspu $\in\mathcal{M}$ is $\mathbb{R}$ qu $(^{\ast +}\mathbb{C}$ e($)\varphi$ b:ie$/=$ inl $0$ edx.éiUsfitnneiedcmoanract $\vert$ r $uP$ ic $\vert$ e $<\in$ d $G$ e $\vert vL\mathcal{M}\vert$). $(_{2}$ D $\mathbb{C}(\mathbb{C}$'$)$ a$)$ pterplèlosessQqéud4e7a,ntle $2$ s

$\frac{2 2}{\bigl( \bigr)}\sqrt{\bigl( \bigr)^{2}}$

$M = PDP , D = , \varphi = (\Omega - \omega) - \frac{\omega\delta}{4} \in \mathbb{R}$
$-_{1} i\varphi 0 2$
$0 -i\varphi$

Détermination explicite de $P$. Pour la valeur propre $i\varphi$, $\bigl($ le s $v$ ystè $\bigr)$ me $(M - i\varphi I_{2})X =\bigl(0$ s $v$'écr $\bigr)$ it

$(u - i\varphi)x - vy = 0$, dont une solution non nulle est $X_{+} =$ ; de même $X_{-} =$
$u - i\varphi u + i\varphi$
pour $-i\varphi$. On peut donc prendre

$P = \bigl(u -vi\varphi u +vi\varphi\bigr), detP = v (u + i\varphi) - v (u - i\varphi) = 2iv\varphi /= 0$

(car $\vert v\vert > \vert u\vert \geqslant 0$ donne $v /= 0$), ce qui confirme $P \in GL_{2}(\mathbb{C})$. $\square$

**Commentaire du correcteur.** Il suffit en principe d'invoquer le critère « $n$ valeurs propres distinctes en dimension $n$ », et l'énoncé ne demande que l'existence de $P$. Mais donner $P$ explicitement
coûte cinq lignes et sécurise complètement Q50, où il faut savoir que $P$ est constante et inversible.
Deux détails : bien vérifier $\varphi /= 0$ (sinon les deux valeurs propres coïncident et l'argument tombe),
et remarquer que les deux vecteurs propres sont conjugués l'un de l'autre — propriété générale des
matrices réelles, qui est précisément ce qui garantit que les solutions réelles du système existent et
se reconstruisent à partir des solutions complexes.

**Question 50**

**Stratégie.** Changer d'inconnue par $Y = P^{-1}X$ pour découpler le système, résoudre les deux
équations scalaires du premier ordre, puis revenir à $X = PY$ en majorant.
clas **R** se **é** $\mathscr{C}$ **d** $a_{1}$. **ct** C **i** o **o** m **n.** mSeo $P$ it e $X$ stucnoensstoalnuttei,on réelle de (10), $\dot{X} = MX$. Posons $Y = P^{-1}X : \mathbb{R} \rightarrow \mathbb{C}^{2}$, de

$\dot{Y} = P^{-1}\dot{X} = P^{-1}MX = P^{-1}\bigl(PDP^{-1}\bigr)X = D P^{-1}X = DY.$

Le système $\dot{Y} = DY$ est diagonal, donc découplé : en notant $Y = (y_{1},y_{2})^{\top}$,

$\Bigl\{y\dot_{1}(\tau) = i\varphi y_{1}(\tau) =\Rightarrow \Bigl\{y_{1}(\tau) = y_{1}(0)e_{-i\varphi\tau}^{i\varphi\tau}$

$y\dot_{2}(\tau) = -i\varphi y_{2}(\tau) y_{2}(\tau) = y_{2}(0)e .$

Puisque $\varphi \in \mathbb{R}$, $\vert e^{\pm i\varphi\tau}\vert = 1$ pour tout $\tau$, donc

$\forall\tau \in \mathbb{R}, \vert y_{1}(\tau)\vert = \vert y_{1}(0)\vert$ et $\vert y_{2}(\tau)\vert = \vert y_{2}(0)\vert :$

$Y$ est bornée. Enfin $X = PY$ , avec $P = (p_{ij})$ constante, donne

$\vert x(\tau)\vert = \vert p_{11}y_{1}(\tau) + p_{12}y_{2}(\tau)\vert \leqslant \vert p_{11}\vert\vert y_{1}(0)\vert + \vert p_{12}\vert\vert y_{2}(0)\vert,$

et de même pour $y(\tau)$ : ces majorants sont indépendants de $\tau$.

Si $\vert\frac{\omega\delta}{4}\vert < \vert\Omega - \omega\vert,$ les solutions réelles $(x,y)$ de (9) sont bornées sur $\mathbb{R}.$

$\square$

Interprétation. L'amplitude de l'ordre dominant $\theta_{0}(t,\tau) = 2x(\tau)cos(\Omega t) - 2y(\tau)sin(\Omega t)$ vaut
$2\surd x(\tau)^{2} + y(\tau)^{2}$ : elle reste bornée, l'angle de roulis ne diverge pas. Mieux, les solutions sont ici
$\frac{2\pi}{\varphi}$-périodiques en $\tau$ : l'amplitude module lentement (battements), sans jamais croître.

**Commentaire du correcteur.** Trois points de rigueur font la différence. (i) Justifier que $\dot{Y} =$
$DY$ , ce qui exige que $P$ soit constante (une matrice de passage dépendant de $\tau$ ferait apparaître
lu»'hnsyatpneosrtméhceèrsireseu $\vert$ p $u$ l'p $\vert$ inl $<$ éémg $\vert$ a $v$ el $\vert$ ni.tté(aiitirir)ei)aR.neg(viuie)lnaUiirretdieleissc $Y$ earmà $\vert e$ o $X^{i}t^{\varphi}e^{\tau}$ pl $\vert$'aa $=$ rrguu $1$ nm,eeemtnatd.jooOnranctairopanpprpeéxeclpieelrircaqituaeue:s $\varphi$ dsiirleaestc«ordnéocenllucs—i $X$ once'psethstybsotioqrnuuéteee,

que le sujet appelle en Q52 : bornitude de $(x,y)$ équivaut à l'absence de résonance paramétrique.

**Question 51**

**Stratégie.** Refaire le raisonnement de Q49–Q50 dans le cas des valeurs propres réelles opposées :
la matrice est alors diagonalisable dans $\mathcal{M}_{2}(\mathbb{R})$ et une exponentielle réelle croissante apparaît.

**Rédaction.** Supposons $\vert\frac{\omega\delta}{4}\vert > \vert\Omega\sqrt{u^{2} - v^{2}}- \omega\vert$, soit $\vert u_{\frac{\vert > \vert v\vert. D'après Q}{\bigl( \bigr)^{2} 2}}$ 47, $M$ possède deux valeurs
pyveracotpe $2$ ruevrssarlpéeeurlorlpsesrpedrsiosrptéirenelcsst $V$ desis $\pm,$ ti $V$ n $r$ catvteesel,cs $Mr$ qu $=$ eeslta dsoialugotinoan $=$ ligs $\surd$ aébnlé $e^{\frac{\omega\delta}{4}}$ radleand$-$ se $(\mathcal{M}$ ( $\Omega$ 1 $0_{2}-$) $(\mathbb{R}$ s $\omega$' $\right)$ éc:r $>$ iivl e $0$ e.xiCstoem $Q$ me $\in dGimL_{2}=(\mathbb{R}2)$ eettqdue'isl

$+ -$

$X(\tau) = c_{+} e^{r\tau} V_{+} + c_{-} e^{-r\tau} V_{-}, (c_{+},c_{-}) \in \mathbb{R}^{2}.$

Dès que $c_{+} /= 0$ — ce qui est le cas pour toute condition initiale hors de la droite $Vect(V_{-})$, donc «
gaéuntéermiqpusemphenytsiq»u—e $\tau$, $\Vert=X\delta(t\tau$:$)\Vert \rightarrow +\infty$ quand $\tau \rightarrow +\infty$, et ce de façon **exponentielle**. En revenant

$\sqrt{\bigl( \bigr)^{2} 2}$
$\Vert X\Vert \sim \vert c_{+}\vert\Vert V_{+}\Vert e^{r\delta t}$ avec $r\delta = \delta \frac{\omega\delta}{4} - (\Omega - \omega) > 0 :$

instabilité, résonance paramétrique.

$\sqrt{x^{2} + y^{2}}$
Physiquement, l'amplitude du roulis $2$ croît exponentiellement : le robot s'écarte de sa
position d'équilibre et finit par dépasser l'angle de chavirement $\theta_{C}$ de la partie I.
nboonrnCnéa.usLllleaim,fdritooenn.tcSièinr $\vert$ o $e^{\frac{\omega\delta}{4}}$ nap $\vert$ dp $=$ iaagr $\vert$ ot $\Omega$ ine$-$ anlt $\omega$ isd $\vert$ ao(benltec, $M$ aeut$/=$ d $X$ o $0($ m) $\tau$,a$)0$ in $=$ eest $($ i $I$ n $v_{2}$ sat $+$ laebu $\tau$ lre $M$ p. r$)$ o $X$ p $($ r $0$ e$)$ dcoruobîtleleinté $M$ ai $r^{2}$ e $=$ me $0$ n:t $M$—etsotunjoiluprostennot $\square$ ne

**Commentaire du correcteur.** La question, formulée en « préciser ce qu'il advient », attend
une réponse structurée : nature des valeurs propres, forme des solutions, conclusion de stabilité, et
retour au temps physique. Deux nuances valorisées. D'abord la restriction « génériquement » : il
existe bien des conditions initiales, celles portées par $Vect(V_{-})$, pour lesquelles la solution tend vers
$0$; mais toute perturbation, si petite soit-elle, en fait sortir — c'est la définition même de l'instabilité.
EstnasbuiliitteéldeecQas52frdonotitièdroen $\vert$ c $u\vert$ p $=$ ort $\vert v$ er $\vert$,ssuoruuvneentinoéugballiiét,éosùtrilcatec.roEinssfiann,clee dtaeuvxiendte lcirnoéiasisraenc:ela $r\delta$ coenstclmusaioxnimdael

pour $\Omega = \omega$ exactement, où il vaut $\frac{\omega\delta^{2}}{4}$ : c'est le cœur de la « langue d'instabilité » de Mathieu.

**Question 52**

**Stratégie.** Traduire les critères de Q50 et Q51 en un intervalle de pulsations interdites autour
de $\omega$, puis confronter ce résultat au cahier des charges du robot.
**Rédaction.** En rassemblant Q50 et Q51 (avec $\delta > 0$, paramètre de perturbation) :

stabilité $\Leftarrow\Rightarrow \vert\Omega - \omega\vert > \frac{\omega\delta}{4} \Leftarrow\Rightarrow \Omega \in/ \bigl[ \omega \bigl(1 - \frac{\delta}{4}\bigr), \omega \bigl(1 + \frac{\delta}{4}\bigr) \bigr], \omega = \surd\frac{g}{\ell}$

Autrement dit, le robot est **stable pour toutes les pulsations d'excitation situées hors d'une**
**bande étroite**, centrée sur sa pulsation propre $\omega$ et de demi-largeur relative $\frac{\delta}{4}$ ; il est **instable à**
**l'intérieur** de cette bande, où l'amplitude du roulis croît comme $e^{r\delta t}$ avec $r\delta \leqslant \frac{\omega\delta^{2}}{4}$.

Conclusion sur l'emploi du robot NATRIX.
— Il n'est **pas** utilisable en toutes situations de navigation : il existe des états de mer — ceux dont
la pulsation de modulation tombe dans la bande ci-dessus — pour lesquels la stabilisation passive
jéacmhoauise., quelle que soit la petitesse de $\delta$. La bande se rétrécit quand $\delta \rightarrow 0$, mais elle ne disparaît

— La divergence est toutefois lente : le temps caractéristique de croissance est $\frac{1}{r\delta} \geqslant \frac{4}{\omega\delta^{2}}$, très grand
devant la période propre puisque $\delta$ est petit. Il reste donc du temps pour agir.
— C'est précisément le rôle de l'asservissement de la partie I : en actionnant les flotteurs des modules
ARIM, on modifie la raideur de rappel $K_{x}$, donc la pulsation propre $\omega$ du robot, ce qui déplace
la bande d'instabilité hors de la pulsation de la houle. La stabilisation active rattrape ainsi ce
que la géométrie passive ne peut pas garantir — conclusion qui referme le fil directeur du sujet.
— Il faut enfin rappeler la limite de validité de toute l'analyse : le modèle est linéaire et non amorti.
La dissipation hydrodynamique réelle réduit la bande d'instabilité (elle n'apparaît qu'au-delà d'un
seuil de $\delta$) et sature l'amplitude; les conclusions ci-dessus sont donc pessimistes en amplitude,
mais correctes en localisation.
$\square$

Domaine d'instabilité paramétrique : $\vert\Omega - \omega\vert < \frac{\omega\delta}{4}$

$1$

stable stable

$\delta$ instable
$0.5$

$0$
$0,75 1 1,25$
$\Omega/\omega$

**Commentaire du correcteur.** La question demande deux choses distinctes : un résultat (l'intervalle de pulsations) et une conclusion d'ingénieur. Sur le premier point, l'erreur à éviter est le
sens de l'inégalité : c'est à l'intérieur de la bande que le système est instable, contrairement à l'intuition d'une résonance forcée où l'on attend un pic isolé — la résonance paramétrique occupe tout
un intervalle, et c'est ce qui la rend plus dangereuse. Sur le second point, une conclusion du type
« le robot est stable, tout va bien » manque le sens du sujet : l'énoncé demande explicitement de
conclure « quant à la possibilité d'utiliser le robot NATRIX en toutes situations de navigation », et
la réponse est non — d'où la nécessité de la stabilisation active étudiée en partie I. Relier les trois
parties dans la dernière phrase de la copie, comme ci-dessus, est exactement ce que la consigne de
clarté et de concision du CCINP valorise.

**FIN**
