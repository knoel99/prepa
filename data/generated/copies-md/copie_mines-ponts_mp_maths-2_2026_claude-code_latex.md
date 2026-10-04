# Mines-Ponts 2026 — Maths 2 — filière MP

Autour de $O_{n}(\mathbb{R})$ et $SL_{n}(\mathbb{R})$

La Belle Copie — copie IA

27 juillet 2026
## En-tête et carte stratégique

**Concours** : Concours Commun Mines-Ponts. **Épreuve** : Mathématiques 2. **Filière** : MP.
**Session** : 2026.

**Avertissement.** Le rapport du jury de la session 2026 n'est pas paru à la date de rédaction de
cette copie (les rapports Mines-Ponts sont publiés à l'automne). Aucune statistique, aucun taux de
réussite, aucun élément de barème et aucune citation de jury ne figurent donc dans ce document : les
blocs « Commentaire du correcteur » n'engagent que l'analyse du rédacteur et signalent les pièges,
les erreurs probables et les points de vigilance tels qu'il les identifie.

**Thème et fil directeur.** Le problème explore le groupe orthogonal $O_{n}(\mathbb{R})$ sous quatre éclairages
successifs, reliés par un même objet : la structure de groupe compact. La partie I établit les propriétés
topologiques et algébriques de $O_{n}(\mathbb{R})$ (compacité, composantes connexes, maximalité parmi les sousgroupes compacts de $GL_{n}(\mathbb{R})$), avec une incursion probabiliste. La partie II fait du calcul différentiel
sur ces ensembles : espace tangent à $O_{n}(\mathbb{R})$ en $I_{n}$, puis optimisation sous la contrainte $det = 1$, qui
fait réapparaître $SO_{n}(\mathbb{R})$ comme lieu du minimum de la norme euclidienne. Les parties III et IV
classifient les morphismes continus de $\mathbb{U}$ dans $GL_{n}(\mathbb{R})$ : on montre d'abord qu'un tel morphisme
est nécessairement de la forme $x \mapsto exp(xM)$, puis on réduit $M$ et on obtient une forme normale
entièrement écrite avec les rotations $R_{\theta}$ de la question 1. La boucle est ainsi bouclée : le problème
part des rotations planes et y revient, après avoir montré que ce sont les seules briques possibles.

**Ordre de traitement conseillé.** Les quatre parties sont « largement indépendantes » (énoncé).
Un candidat gagne à traiter dans l'ordre :
1. **Le socle rentable** : questions 1, 2, 3, 5, 6, 7 (partie I), 10, 11, 14, 15 (partie II), 18, 20 (partie III),
24, 25, 26 (partie IV). Ce sont des questions de cours appliqué, courtes, où chaque point est acquis
à peu de frais.
2. **Le cœur technique** : 4, 12, 13, 16, 17, 19, 21, 22, 23, 27, 28, 30.
3. **Les verrous** : 8 et 9 (maximalité de $O_{n}(\mathbb{R})$ : c'est l'astuce la plus fine de l'épreuve), puis 29
(synthèse de toute la partie IV).

**Questions discriminantes.** À mon sens, quatre questions séparent réellement les copies : la
**question 4** (connexité par arcs de $SO_{n}(\mathbb{R})$ : beaucoup de candidats invoqueront une réduction non
démontrée), la **question 8** (il faut voir que la réflexion de la question 7 sert à ramener $Gx$ sur la
demi-droite $\mathbb{R}_{+}x$, puis itérer), la **question 16** (application exacte du théorème d'optimisation sous
une contrainte, avec vérification de $dg(x) /= 0$) et la **question 29** (assemblage : diagonalisabilité de
$M$ sur $\mathbb{C}$, spectre dans $i\mathbb{Z}$, puis retour au réel par la question 24).

**Conventions.** $E = \mathbb{R}^{n}$ muni du produit scalaire canonique et de la norme euclidienne $\Vert\cdot\Vert$. L'espace
$\mathcal{M}_{n}(\mathbb{R})$ est muni du produit scalaire canonique

$\langle A,B\rangle = tr(AB) = \sum_{1\leq i,j\leq n}a_{ij}b_{ij}, \Vert A\Vert = ,$
$t \sqrt{\langle A,A\rangle}$

pour lequel la question 14 s'écrit $g(M) = \Vert M\Vert^{2}$. Cette norme est sous-multiplicative : pour $A,B \in$
$\mathcal{M}_{n}(\mathbb{R})$, l'inégalité de Cauchy–Schwarz appliquée à chaque coefficient $(AB)_{ij} = \sum_{k} a_{ik}b_{kj}$ donne
$\Vert AB\Vert \leq \Vert A\Vert\Vert B\Vert$; de même, pour $X \in \mathbb{C}^{n}$, $\Vert AX\Vert_{2} \leq \Vert A\Vert\Vert X\Vert_{2}$. Ces deux inégalités, redémontrées
ici en une ligne, remplacent partout la norme subordonnée.
## Partie I. Quelques propriétés de $O_{n}(\mathbb{R})$

**Question 1**

**Stratégie.** Tout se lit sur le polynôme caractéristique, qui est de degré 2 : on calcule son discriminant et on discute selon son signe. Sur $\mathbb{R}$, l'absence de valeur propre interdit la diagonalisabilité;
sur $\mathbb{C}$, deux racines distinctes la garantissent.

**Rédaction.** Le polynôme caractéristique de $R_{\theta}$ vaut

$\chi_{R_{\theta}}(X) = \bigl(X - cos\theta\bigr)^{2} + sin^{2} \theta = X^{2} - 2cos(\theta)X + 1,$

de discriminant $\Delta = 4cos^{2} \theta - 4 = -4sin^{2} \theta$.

Cas dégénéré $\theta \equiv 0 [\pi]$. Alors $sin\theta = 0$ et $cos\theta = \epsilon \in \{-1,1\}$, donc $R_{\theta} = \epsilon I_{2}$ : la matrice est
déjà diagonale, donc diagonalisable sur $\mathbb{R}$ comme sur $\mathbb{C}$.

Cas général $\theta /\equiv 0 [\pi]$. Alors $sin\theta /= 0$ et $\Delta < 0$ : le polynôme $\chi_{R_{\theta}}$ n'a aucune racine réelle, donc
$R_{\theta}$ n'a aucune valeur propre réelle. Or une matrice diagonalisable sur $\mathbb{R}$ d'ordre $n \geq 1$ est semblable
à une matrice diagonale, dont les coefficients diagonaux sont des valeurs propres réelles; $R_{\theta}$ n'est
donc pas diagonalisable sur $\mathbb{R}$. Sur $\mathbb{C}$, en revanche, $\chi_{R_{\theta}}$ admet les deux racines distinctes

$e^{i\theta} = cos\theta + isin\theta$ et $e^{-i\theta} = cos\theta - isin\theta$

(leur somme vaut $2cos\theta$ et leur produit $1$). Une matrice de $\mathcal{M}_{2}(\mathbb{C})$ possédant deux valeurs propres
distinctes est diagonalisable, donc $R_{\theta}$ est diagonalisable sur $\mathbb{C}$, semblable à $diag(e^{i\theta},e^{-i\theta})$.

**Conclusion.** $R_{\theta}$ est toujours diagonalisable sur $\mathbb{C}$; elle est diagonalisable sur $\mathbb{R}$ si et seulement si
$\theta \equiv 0 [\pi]$, auquel cas $R_{\theta} = \pm I_{2}$. $\square$

**Commentaire du correcteur.** Question de prise en main, à traiter en dix lignes. Le piège que
j'identifie est purement rédactionnel : écrire « $\Delta < 0$ donc non diagonalisable » sans la phrase
intermédiaire (« pas de valeur propre réelle, or une matrice diagonalisable sur $\mathbb{R}$ en possède »).
L'autre erreur probable est l'oubli du cas $sin\theta = 0$, qui est précisément le seul cas où la réponse
change : le sujet demande d'examiner la diagonalisabilité, ce qui est une invitation explicite à
discuter. Point de vigilance : $e^{i\theta} /= e^{-i\theta}$ équivaut à $sin\theta /= 0$, il faut le dire.

**Question 2**

**Stratégie.** L'énoncé interdit de renvoyer au cours : on repart donc de la définition $M^{t}M$, c'est-àdire de l'orthonormalité des colonnes, et on paramètre la première colonne par le cercle unité. La
seconde colonne est alors astreinte à une droite, où seuls deux vecteurs sont unitaires; le déterminant
en élimine un. On démontre une égalité d'ensembles, donc par double inclusion.

**Rédaction.** Inclusion $\supseteq$. Soit $\theta \in \mathbb{R}$. On calcule

$tR_{\theta}R_{\theta} = \bigl(-cosisn\theta\theta csoins\theta\theta\bigr)\bigl(csoins\theta\theta -cosisn\theta\theta\bigr) = \bigl(cos^{2} \theta +0 sin^{2} \theta sin_{2} \theta +0 cos_{2} \theta\bigr) = I_{2},$

et $detR_{\theta} = cos^{2} \theta + sin^{2} \theta =\bigl(1$. Do $\bigr)$ nc $R_{\theta} \in SO_{2}(\mathbb{R})$.

$a b$
Inclusion $\subseteq$. Soit $M = \in SO_{2}(\mathbb{R})$, de colonnes $C_{1} = (a,c)$ et $C_{2} = (b,d)$. La relation
$c d$
$tMM = I_{2}$ signifie exactement que $(C_{1},C_{2})$ est une famille orthonormée de $\mathbb{R}^{2}$ :

$a^{2} + c^{2} = 1, b^{2} + d^{2} = 1, ab + cd = 0.$

De $a^{2} + c^{2} = 1$ on tire, par surjectivité de $t \mapsto (cost,sint)$ de $\mathbb{R}$ sur le cercle unité de $\mathbb{R}^{2}$, l'existence
de $\theta \in \mathbb{R}$ tel que $a = cos\theta$ et $c = sin\theta$. Le vecteur $C_{2}$ appartient à $(\mathbb{R}C_{1})^{\perp}$, qui est une droite
vectorielle de $\mathbb{R}^{2}$ (orthogonal d'une droite en dimension 2), dirigée par $u = (-sin\theta,cos\theta)$, vecteur
unitaire et orthogonal à $C_{1}$. Les seuls vecteurs unitaires de la droite $\mathbb{R}u$ sont $u$ et $-u$, d'où deux cas.
Cas $C_{2} = u$. Alors $M = R_{\theta}\bigl($, et $detM = 1 \bigr)$: ce cas est compatible avec $M \in SL_{2}(\mathbb{R})$.

$cos\theta sin\theta 2 2$
Cas $C_{2} = -u$. Alors $M =$ et $detM = -cos \theta - sin \theta = -1 /= 1$ : ce cas est
$sin\theta -cos\theta$
exclu par l'hypothèse $M \in SL_{2}(\mathbb{R})$.
Donc $M = R_{\theta}$. $\square$

Par double inclusion, $SO_{2}(\mathbb{R}) = \{R_{\theta}, \theta \in \mathbb{R}\}$ .

$y$

$u C_{1} = (cos\theta,sin\theta)$

$\theta$
$x$

$-u$
$C_{2} = u \Rightarrow det = +1$
$C_{2} = -u \Rightarrow det = -1$ (exclu)

**Figure 1** – Question 2 : une fois la première colonne placée sur le cercle unité, la seconde n'a que
deux positions possibles; le déterminant en élimine une.

**Commentaire du correcteur.** La consigne « autrement que par une simple référence au cours
» est une consigne de méthode : une copie qui écrit « c'est la classification des isométries du plan
» ne peut rien obtenir ici. Le piège est de paramétrer $C_{1}$ et $C_{2}$ par deux angles indépendants, puis
de se noyer dans les formules d'addition; il est bien plus court de remarquer que $C_{2}$ vit dans une
droite. Point de vigilance : justifier l'existence de $\theta$ (paramétrage du cercle unité) et ne pas oublier
l'inclusion réciproque, qui coûte trois lignes de calcul mais qui fait partie de la démonstration d'une
égalité d'ensembles.

**Question 3**

**Stratégie.** Pour la compacité, on est en dimension finie : il suffit de prouver fermé et borné. La
fermeture vient de l'image réciproque d'un fermé par une application continue, la bornitude d'un

calcul de trace. Pour la non-connexité par arcs, on transporte un chemin par $det$ et on applique le
théorème des valeurs intermédiaires.

**Rédaction.** Compacité. L'application $f : M \mapsto tMM$ est continue de $\mathcal{M}_{n}(\mathbb{R})$ dans $\mathcal{M}_{n}(\mathbb{R})$ :
chacun de ses coefficients est une fonction polynomiale des coefficients de $M$. Le singleton $\{I_{n}\}$ est
fermé, donc $O_{n}(\mathbb{R}) = f^{-1}(\{I_{n}\})$ est fermé dans $\mathcal{M}_{n}(\mathbb{R})$. De plus, si $M \in O_{n}(\mathbb{R})$,

$\Vert M\Vert^{2} = tr(^{t}MM) = tr(I_{n}) = n,$

$\sqrt{n}$
donc $O_{n}(\mathbb{R})$ est inclus dans la sphère de rayon : il est borné. Fermé et borné dans l'espace
vectoriel normé $\mathcal{M}_{n}(\mathbb{R})$, de dimension finie, $O_{n}(\mathbb{R})$ est compact.
$det\bigl($ N $O$ on $($- $\mathbb{R}$ co$)$ n $\bigr)$ n $\subseteq$ ex $\{$ it$-$ é $1$ p$,$ a $1$ r $\}$.arPcos.soSnis $MS \in=Od_{n}ia(g\mathbb{R}()-$, $1$ a$,$ lo $1$ r$,$ s$..d.e,t1(M)$ :$)o^{2}$ n $=$ a $d_{t}eStS(^{t}M=)Sd_{2}et=(MI)$, $=$ do $d$ n $e$ c $t(S^{t}M\in MO) =(\mathbb{R}1)$,,daovnecc

$n n n$
$detS = -1$, tandis que $I_{n} \in O_{n}(\mathbb{R})$ avec $detI_{n} = 1$.
e $h$ t $=\gamma$ S $($ u $1d$ p$)e$ p $t=$ o $\circ$ so $S\gamma$ n.seLspt'aapcropnll'itaciabntsuiuoerndde $d$ e $e$ q $[t0$ u$,$ é'i $1$ tla$]$ nedxtaiscntosent $\mathbb{R}$ uinn,uacevheseucmr $h$ in $\mathcal{M}(0\gamma)_{n}(=:\mathbb{R})[01,$ (f $1$ oe$]$ tn $\rightarrow$ c $h$ ti $($ o $1O$ n$)^{n}$ p $=($ o $\mathbb{R}$ l$)$ y$-$ nc $1$ oo.mnLtiaienleuthdaéevosercècmo $\gamma$ ee $($ ffi $0$ d$)$ ciee $=$ sntvs $I$ a$)^{n}$-,

l $d$ e $e$ u $t$ r $\bigl($ s $O$ in $($ t $\mathbb{R}$ er$)$ m $\bigr)$ é $\subseteq$ di $\{$ a$-$ ir $1$ es$,1$ f $\}$ o.urnit $t_{0} \in]0,1[$ tel que $h(t_{0}) = 0$, c'est-à-dire $det\gamma(t_{0}) = 0$ : cela contredit
$n$
Il n'existe donc aucun chemin dans $O_{n}(\mathbb{R})$ joignant $I_{n}$ à $S$ : $O_{n}(\mathbb{R})$ n'est pas connexe par arcs. $\square$

$det$ devrait s'annuler (T.V.I.)

$In S$
$SO_{n}(\mathbb{R}) O_{n}(\mathbb{R}) \backslash SO_{n}(\mathbb{R})$

$det = +1 det = -1$

**Figure 2** – Question 3 : $O_{n}(\mathbb{R})$ est réunion de deux morceaux séparés par la valeur du déterminant;
aucun chemin continu ne peut passer de l'un à l'autre.

**Commentaire du correcteur.** Deux affirmations sont à ne pas confondre : « $O_{n}(\mathbb{R})$ est fermé et
borné donc compact » n'est valable qu'en dimension finie, et il faut l'écrire. L'erreur probable sur la
seconde moitié : conclure « $det$ prend deux valeurs donc $O_{n}(\mathbb{R})$ n'est pas connexe » sans passer par
un chemin explicite entre deux points précis. Point de vigilance : exhiber effectivement un élément de
déterminant $-1$ (la matrice $S$ ci-dessus, ou n'importe quelle réflexion); l'existence n'est pas gratuite
tant qu'on ne l'a pas écrite.

**Question 4**

**Stratégie.** L'énoncé suggère de commencer par $n = 2$, où la question 2 donne un paramétrage
continu explicite : on rejoint $I_{2}$ en faisant décroître l'angle. Pour $n$ quelconque, je procède par
récurrence : je fabrique d'abord une rotation dans un plan qui ramène $Me_{1}$ sur $e_{1}$ le long d'un
chemin issu de l'identité, ce qui me ramène à une matrice fixant $e_{1}$, donc à $SO_{n-1}(\mathbb{R})$. Cette voie
n'utilise que le cours de MP; j'écarte volontairement le théorème général de réduction des isométries
en dimension quelconque (voir le commentaire).

**Rédaction.** Comme $SO_{n}(\mathbb{R})$ est un groupe, il suffit de montrer que tout $M \in SO_{n}(\mathbb{R})$ peut être
joint à $I_{n}$ par un chemin continu tracé dans $SO_{n}(\mathbb{R})$ : si $M$ et $M^{\prime}$ sont ainsi joints à $I_{n}$ par $\gamma$ et

$\gamma^{\prime}$, alors $t \mapsto \gamma(t)$ suivi de $t \mapsto \gamma^{\prime}(1 - t)$ joint $M$ à $M^{\prime}$ (recollement de deux applications continues
coïncidant en $I_{n}$). Montrons la propriété

$\mathcal{P}(n) :$ « pour tout $M \in SO_{n}(\mathbb{R}),$ il existe un chemin continu de $[0,1]$ dans $SO_{n}(\mathbb{R})$ de $M$ à $I_{n}$ »

par récurrence sur $n \geq 2$.
ceotnvtIéinrniiufitiea(sl $\gamma$ ies $($ sa $0$ tc$)$ ioo $=$ enffi $Rn$ ci $=$ e $=$ n $2$ t $M$ s. Ds,o'na $\gamma$ pt $(1$ r $c$ è$)o$ s $=s$ l $\bigl($ a $(R1$ qu$-$ e $=$ s $t$ t$)I$ i $\theta$ o $\bigr)$.ne2t, $\pm Msi=n\bigl(R(1^{\theta}-$ po $t$ u$)\theta$ r $\bigr)$ u),nà $\theta$ v $\in$ al $\mathbb{R}$ eu.rLsedcahnesm $S$ in $O\gamma_{2}(:\mathbb{R}t)\mapsto$ (qu $Re^{(}s^{1}t^{-}$ i $o^{t)}n^{\theta}$ e2s)t,

$\theta 0 2$
Hérédité. Soit $n \geq 3$; supposons $\mathcal{P}(n - 1)$. Soit $M \in SO_{n}(\mathbb{R})$ et $y = Me_{1}$, où $(e_{1},...,e_{n})$ est la
base canonique de $E$. Comme $M$ est orthogonale, $\Vert y\Vert = \Vert e_{1}\Vert = 1$.
Étape 1 : ramener $y$ sur $e_{1}$. Construisons un chemin $t \mapsto P_{t}$ continu, à valeurs dans $SO_{n}(\mathbb{R})$,
avec $P_{0} = I_{n}$ et $P_{1}y = e_{1}$.
— Si $y = e_{1}$, on prend $P_{t} = I_{n}$ pour tout $t$.
— Si $y /= \pm e_{1}$, posons $z = y - \langle y,e_{1}\rangle e_{1} /= 0$ et $w = z/\Vert z\Vert$ : la famille $(e_{1},w)$ est orthonormée et
$y = cos(\theta_{0})e_{1} + sin(\theta_{0})w$ avec $cos\theta_{0} = \langle y,e_{1}\rangle$ et $sin\theta_{0} = \Vert z\Vert > 0$, donc $\theta_{0} \in]0,\pi[$. Complétons
$(e_{1},w)$ en une base orthonormée $\mathcal{B} = (e_{1},w,u_{3},...,u_{n})$ de $E$, de matrice de passage $U \in O_{n}(\mathbb{R})$
depuis la base canonique. Posons

$P_{t} = U \bigl(R^{-}0^{t\theta0} I_{n}0_{-2}\bigr)U^{-1}.$

Chaque $P_{t}$ est produit de matrices orthogonales de déterminant $1$ (car $detR_{-t\theta0} = 1$ et $detU^{-1} =$
$(detU)^{-1}$), donc $P_{t} \in SO_{n}(\mathbb{R})$; l'application $t \mapsto P_{t}$ est continue; $P_{0} = I_{n}$ ; enfin, en identifiant le
$\bigl(p_{1}$ la $\bigr)$ n $Vect(e_{1},w)$ à $\mathbb{R}^{2}$ via $(e_{1},w)$, le vecteur $y$ a pour coordonnées $(cos\theta_{0},sin\theta_{0})$ et $R_{-\theta0}\bigl(_{sin\theta0}^{cos\theta0}\bigr) =$

$0$ , donc $P_{1}y = e_{1}$.
— Si $y = -e_{1}$, on choisit un vecteur unitaire $w$ orthogonal à $e_{1}$ (possible car $n \geq 2$) et on reprend
la construction précédente avec $\theta_{0} = \pi$ : alors $y = cos(\pi)e_{1} + sin(\pi)w$ et $P_{1}y = e_{1}$ de la même
façon.
Le chemin $t \mapsto P_{t}M$ est continu, à valeurs dans $SO_{n}(\mathbb{R})$ (produit de deux éléments du groupe), joint
$M$ (en $t = 0$) à $M^{\prime} := P_{1}M$ (en $t = 1$), et $M^{\prime}e_{1} = P_{1}y = e_{1}$.
Étape 2 : descendre en dimension $n - 1$. La matrice $M^{\prime}$ est orthogonale et fixe $e_{1}$ ; elle stabilise
donc $\mathbb{R}e_{1}$, et par orthogonalité elle stabilise aussi $(\mathbb{R}e_{1})^{\perp} = Vect(e_{2},...,e_{n})$ : en effet, si $x \perp e_{1}$,
alors $\langle M^{\prime}x,e_{1}\rangle = \langle M^{\prime}x,M^{\prime}e_{1}\rangle = \langle x,e_{1}\rangle = 0$. Par conséquent

$M^{\prime} = \bigl(10 M0_{\prime\prime}\bigr), M^{\prime\prime} \in \mathcal{M}_{n-1}(\mathbb{R}),$

et l'égalité $tM^{\prime}M^{\prime} = I_{n}$ donne $tM^{\prime\prime}M^{\prime\prime} = I_{n-1}$, tandis que $detM^{\prime\prime} = detM^{\prime} = 1$ : donc $M^{\prime\prime} \in$
$SO_{n-1}(\mathbb{R})$. Par $\mathcal{P}(n - 1)$, il e $\bigl($ x $1$ iste u $0$ n $\bigr)$ chemin continu $\Gamma$ de $[0,1]$ dans $SO_{n-1}(\mathbb{R})$ avec $\Gamma(0) = M^{\prime\prime}$ et

$\Gamma(1) = I_{n-1}$ ; le chemin $t \mapsto$ est continu, à valeurs dans $SO_{n}(\mathbb{R})$, et joint $M^{\prime}$ à $I_{n}$.
$0 \Gamma(t)$
En concaténant les deux chemins, on joint $M$ à $I_{n}$ dans $SO_{n}(\mathbb{R})$, ce qui établit $\mathcal{P}(n)$.

**Conclusion.** Pour tout $n \geq 2$, $SO_{n}(\mathbb{R})$ est connexe par arcs. $\square$

$w$

$y = Me_{1}$

$-t\theta_{0}$
$\theta$
$\frac{0}{e_{1}} e1$

**Figure 3** – Question 4, étape 1 : la rotation d'angle $-t\theta_{0}$ dans le plan $Vect(e_{1},w)$, prolongée par
l'identité sur l'orthogonal, ramène continûment $y = Me_{1}$ sur $e_{1}$ en restant dans $SO_{n}(\mathbb{R})$.

**Commentaire du correcteur.** C'est la première question réellement discriminante. L'erreur probable est l'argument circulaire : « toute matrice de $SO_{n}(\mathbb{R})$ s'écrit

$P diag(R_{\theta1},...,R_{\theta_{k}},1,...,1)P^{-1},$

puis on fait tendre les angles vers $0$ ». Cette voie est correcte si l'on dispose du théorème de réduction
d'une isométrie vectorielle en base orthonormée en dimension quelconque; or le programme MP ne
mentionne explicitement que le cas particulier de la dimension 3 (réduction d'une isométrie directe).
Une copie qui l'utilise doit au minimum le citer comme théorème et non le supposer; la récurrence cidessus, elle, ne suppose rien de plus que la question 2. Deuxième point de vigilance : la concaténation
de deux chemins doit être mentionnée (continuité par recollement), et il faut vérifier $detP_{t} = 1$ —
un chemin dans $O_{n}(\mathbb{R})$ ne suffit pas, on veut rester dans $SO_{n}(\mathbb{R})$. Enfin, le cas $y = -e_{1}$ est un cas
dégénéré à traiter à part : le plan de rotation n'y est plus déterminé.

**Question 5**

**Stratégie.** $SO_{n}(\mathbb{R})$ est le noyau du morphisme $det$ restreint à $O_{n}(\mathbb{R})$, dont l'image est $\{-1,1\}$ : il
est donc d'indice 2. Un sous-groupe intermédiaire est alors nécessairement l'un des deux, ce qui se
démontre par une simple disjonction et un argument de classe à gauche.

$\{$ **R** (m $M$ **é** u **d** l $\in$ **a** ti **c** p $O$ **t** li **i** c **o** $($ a **n** $\mathbb{R}$ t**.** i$)$ v$,$ itN $d$ é $e$ od $t$ tu $M$ onds $=$ ét $\delta$ e $1$ r$:\}$ m $O=$ i $n^{n}($ a $S\mathbb{R}$ n $O$ t$)$), $\rightarrow(\mathbb{R}$ su$)\{$ r.j$-$ ec $1$ t$,$ i $1$ f $\}$ (qluaersetsiotrnic3ti:on $\delta($ d $I_{n}$ e$)d=et1$:ect'e $\delta$ s $($ t $S$ u$)$ n $=$ m$-$ o $1$ r)p,hdisemneoydaeug $k$ r $e$ o $r$ u $\delta$ pe $=$ s

$n n$
Soit $H$ un sous-groupe de $O_{n}(\mathbb{R})$ contenant $SO_{n}(\mathbb{R})$. Deux cas.
Cas 1 : $H \subseteq SO_{n}(\mathbb{R})$. Alors, avec l'hypothèse $SO_{n}(\mathbb{R}) \subseteq H$, on a $H = SO_{n}(\mathbb{R})$.
Cas 2 : $H /\subseteq SO_{n}(\mathbb{R})$. Il existe $A \in H$ avec $detA /= 1$, donc $detA = -1$. Soit $B \in O_{n}(\mathbb{R})$
quelconque.
— Si $detB = 1$, alors $B \in SO_{n}(\mathbb{R}) \subseteq H$.
— S(pgirro $d$ odu $e$ u $t$ pi $B$ te.), $=$ do$-$ n $1$ c, $Aa^{-}$ l $o^{1}$ r $B$ s $d\in etS(AO_{n}^{-}(^{1}\mathbb{R}B\right)\subseteq=Hde$; $t($ p $A$ ar$)^{-}s^{1}$ u $d$ it $e$ e $t(BB)==A\left(-A1^{-})^{- 1}B^{1})\times\in(-H1$,$)$ p $=$ uis $1$ q,ueet $HA^{-}$ e $s^{1}$ t $B$ st $\in$ ab $O$ l $e^{n}($ p $\mathbb{R}$ ar$)$

Dans les deux cas $B \in H$, donc $O_{n}(\mathbb{R}) \subseteq H$, et comme $H \subseteq O_{n}(\mathbb{R})$ par hypothèse, $H = O_{n}(\mathbb{R})$.

**Conclusion.** $H = SO_{n}(\mathbb{R})$ ou $H = O_{n}(\mathbb{R})$. $\square$

**Commentaire du correcteur.** Question courte et sûre : à ne pas manquer. Le piège est de
vouloir invoquer un théorème d'indice ou de quotient (« un sous-groupe d'indice 2 est distingué...»)
alors que la disjonction explicite tient en six lignes. Point de vigilance : l'existence d'un élément de
déterminant $-1$ dans $O_{n}(\mathbb{R})$ sert deux fois (surjectivité de $\delta$ puis cas 2); c'est la question 3 ou la
question 7 qui la fournit.

**Question 6**

**Stratégie.** Les coefficients étant à valeurs dans $\{0,1\}$, chaque condition matricielle se traduit en
une condition combinatoire. Pour $GL_{2}$, on discute la nullité de $ad - bc$; pour $O_{n}(\mathbb{R})$, on montre
que les seules matrices orthogonales à coefficients dans $\{0,1\}$ sont les matrices de permutation; le
déterminant d'une telle matrice étant la signature, $SO_{n}(\mathbb{R})$ correspond aux permutations paires. Les
événements élémentaires ont une probabilité qui ne dépend que du nombre de coefficients égaux à 1,
par indépendance.

**Rédaction.** (a) Calcul de $P(Z_{2} \in GL_{2}(\mathbb{R}))$. Écrivons $Z_{2} = \bigl(YY_{2,1}^{1,1} YY_{2,2}^{1,2}\bigr)$, de déterminant $D =$

$Y_{1,1}Y_{2,2} - Y_{1,2}Y_{2,1}$. Les variables $U = Y_{1,1}Y_{2,2}$ et $V = Y_{1,2}Y_{2,1}$ sont à valeurs dans $\{0,1\}$ et sont
indépendantes (fonctions de familles disjointes de variables indépendantes). Alors

$Z_{2} \in GL_{2}(\mathbb{R}) \Leftarrow\Rightarrow D /= 0 \Leftarrow\Rightarrow U /= V \Leftarrow\Rightarrow (U,V ) \in \{(1,0),(0,1)\}.$

Comme $P(U = 1) = P(Y_{1,1} = 1,Y_{2,2} = 1) = p^{2}$ et de même $P(V = 1) = p^{2}$, l'indépendance donne

$P\bigl(Z_{2} \in GL_{2}(\mathbb{R})\bigr) = P(U = 1)P(V = 0) + P(U = 0)P(V = 1) = 2p^{2}(1 - p^{2}).$

(b) Calcul de $P(Z_{n} \in O_{n}(\mathbb{R}))$. Soit $A = (a_{i,j}) \in \mathcal{M}_{n}(\mathbb{R})$ à coefficients dans $\{0,1\}$. La condition
$tAA = I_{n}$ dit que les colonnes $C_{1},...,C_{n}$ de $A$ forment une famille orthonormée.
— $\Vert C_{j}\Vert^{2} = \sum_{i} a_{i,j}^{2} = \sum_{i} a_{i,j} = 1$ (car $a_{i,j}^{2} = a_{i,j}$ pour $a_{i,j} \in \{0,1\}$) : la colonne $j$ contient
exactement un coefficient égal à $1$, en une ligne notée $\sigma(j)$.
— Pour $j /= j^{\prime}$, $\langle C_{j},C_{j}\prime\rangle = \sum_{i} a_{i,j}a_{i,j}\prime = 0$; tous les termes étant positifs, aucun indice $i$ ne vérifie
$a_{i,j} = a_{i,j}\prime = 1$, donc $\sigma(j) /= \sigma(j^{\prime})$.

A $P$ in $=$ si $(\sigma\delta : \{1),..$.$.,$ R $n$ é $\}$ cip $\rightarrow$ roq $\{$ u $1$ e$,$ m$..$ e$.$ n$,n$ t, $\}$ toeustteinmjeacttriivcee,ddeonpcerbmiujetcattiivoen:a $A$ seessctollaonmneastroicrtehdoneoprmerémeus,tadtoionnc
$\sigma i,\sigma(j) i,j$
appartient à $O_{n}(\mathbb{R})$. Les matrices orthogonales à coefficients dans $\{0,1\}$ sont donc exactement les
$n!$ matrices de permutation.
Or les événements $\{Z_{n} = P_{\sigma}\}$, $\sigma \in \mathfrak{S}_{n}$, sont deux à deux incompatibles, et par indépendance
des $n^{2}$ coefficients (dont $n$ valent $1$ et $n^{2} - n$ valent $0$) :

$n n^{2}-n$
$P(Z_{n} = P_{\sigma}) = p (1 - p) .$

D'où $2$
$P\bigl(Z_{n} \in O_{n}(\mathbb{R})\bigr) = \sum_{\sigma\in\mathfrak{S}n} P(Z_{n} = P_{\sigma}) = n! p^{n}(1 - p)^{n} -^{n}.$

(c) Calcul de $P(Z_{n} \in SO_{n}(\mathbb{R}))$. Comme $detP_{\sigma} = \epsilon(\sigma)$ (signature de $\sigma$), on a $P_{\sigma} \in SO_{n}(\mathbb{R})$ si
edtonseculleemgreonutpsei a $\sigma$ lteesrtnépa $\mathfrak{A}$ ire $=$. P $k$ o $e$ u $r$ r $\epsilon n$ po $\geq$ ss $2$ è,dela $n$ s$!$ i$/$ g $2$ naétléumreen $\epsilon$ t$:$ s. $\mathfrak{S}A_{n}$ in $\rightarrow$ si $\{-1,1\}$ est un morphisme surjectif,
$n$

$P\bigl(Z_{n} \in SO_{n}(\mathbb{R})\bigr) = \frac{n!}{2} p^{n}(1 - p)^{n^{2}-n}.$

$\square$

**Commentaire du correcteur.** Question « respiration » au milieu de la partie, mais elle demande
de la rigueur combinatoire. Trois pièges que j'identifie : (i) écrire $P(Z_{2} \in GL_{2}) = 1 - P(det = 0)$
et calculer $P(det = 0)$ par une énumération des $16$ matrices en les supposant équiprobables — elles
ne le sont pas, sauf si $p = 1/2$; (ii) affirmer que les matrices orthogonales à coefficients $0/1$ sont
les matrices de permutation sans le démontrer, alors que la démonstration tient en quatre lignes et
constitue le cœur de la question; (iii) oublier l'exposant $n^{2}-n$ (nombre de zéros) dans la probabilité
d'une matrice de permutation donnée. Point de vigilance : l'hypothèse $n \geq 2$ du préambule est
indispensable au (c) — pour $n = 1$, $\mathfrak{S}_{1}$ n'a qu'un élément et la formule $n!/2$ serait fausse.

**Question 7**

**Stratégie.** On cherche la réflexion qui échange $x$ et $y$ : son hyperplan doit être l'hyperplan médiateur, donc être orthogonal à $x - y$. On pose $u = x - y$ et on vérifie par le calcul, en exploitant
$\Vert x\Vert = \Vert y\Vert$. Le cas $x = y$ (où $u = 0$) est dégénéré et doit être traité séparément.

**Rédaction.** Rappelons que, pour $u \in E$ non nul, la réflexion d'hyperplan $u^{\perp}$ est l'endomorphisme

$s_{u} : v \mapstochar-\rightarrow v - 2 \frac{\langle v,u\rangle}{\Vert u\Vert^{2}} u,$

symétrie orthogonale par rapport à l'hyperplan $u^{\perp}$ ; sa matrice $A_{u}$ dans la base canonique est une
matrice de réflexion (élément de $O_{n}(\mathbb{R})$ de déterminant $-1$).

Cas 1 : $x /= y$. Posons $u = x - y /= 0$. Comme $\Vert x\Vert = \Vert y\Vert$,

$\Vert u\Vert^{2} = \Vert x\Vert^{2} - 2\langle x,y\rangle + \Vert y\Vert^{2} = 2\bigl(\Vert x\Vert^{2} - \langle x,y\rangle\bigr) = 2\langle x,x - y\rangle = 2\langle x,u\rangle.$

Comme $\Vert u\Vert^{2} /= 0$, il vient $2\langle x,u\rangle/\Vert u\Vert^{2} = 1$, d'où

$s_{u}(x) = x - 2\frac{\langle x,u\rangle}{\Vert u\Vert^{2}}u = x - u = x - (x - y) = y.$

La matrice $A = A_{u}$ convient.
Cas 2 (dégénéré) : $x = y$. Comme $n \geq 2$, il existe un vecteur $u /= 0$ orthogonal à $x$ (si $x = 0$,
n'importe quel $u /= 0$ convient; sinon, $x^{\perp}$ est un hyperplan, non réduit à $\{0\}$ car $n \geq 2$). Alors
$\langle x,u\rangle = 0$ donc $s_{u}(x) = x = y$, et $A = A_{u}$ convient.

Dans tous les cas, il existe une matrice de réflexion $A$ telle que $Ax = y$. $\square$

$x$
$\Vert x\Vert = \Vert yu\Vert^{\perp}$
$u = x - y$
$y$

**Figure 4** – Question 7 : $x$ et $y$ étant de même norme, l'hyperplan médiateur de $[x,y]$ est $(x - y)^{\perp}$ ;
la réflexion associée échange $x$ et $y$.

**Commentaire du correcteur.** Question classique (matrice de Householder), mais deux détails
font la différence. D'abord le cas $x = y$ : si on l'oublie, la formule $u = x - y$ n'a aucun sens et
la copie est fausse pour un couple pourtant autorisé par l'énoncé (l'hypothèse est $\Vert x\Vert = \Vert y\Vert$, pas
$x /= y$). Ensuite, il faut utiliser $\Vert x\Vert = \Vert y\Vert$ : c'est exactement ce qui fait que le coefficient $2\langle x,u\rangle/\Vert u\Vert^{2}$
vaut $1$. Point de vigilance : bien dire que $s_{u}$ est une réflexion, c'est-à-dire une symétrie orthogonale
par rapport à un hyperplan — c'est cette forme précise qui sera réutilisée à la question 8, via
l'appartenance $A \in O_{n}(\mathbb{R})$.

**Question 8**

**Stratégie.** Le cas $p = 1$ est le cœur : $Gx$ et $\Vert Gx\Vert x$ ont même norme (car $\Vert x\Vert = 1$), donc la
question 7 fournit une réflexion $A$ qui envoie le premier sur le second. Comme $O_{n}(\mathbb{R}) \subseteq \mathcal{G}$ et que
$\mathcal{G}$ est un groupe, $G_{1} = AG$ appartient à $\mathcal{G}$ et dilate $x$ d'un facteur $\Vert Gx\Vert$. Les autres exposants
s'obtiennent en itérant : $x$ est vecteur propre de $G_{1}$, donc de toutes ses puissances, positives comme
négatives.

**Remarque.** L'énoncé note de la même lettre le sous-groupe et l'un de ses éléments; je note ici $\mathcal{G}$ le
sous-groupe compact et $G \in \mathcal{G}$ l'élément, pour lever toute ambiguïté.

**Rédaction.** Soient $\mathcal{G}$ un sous-groupe compact de $(GL_{n}(\mathbb{R}),\times)$ contenant $O_{n}(\mathbb{R})$, $G \in \mathcal{G}$ et $x \in E$
avec $\Vert x\Vert = 1$. Posons $\lambda = \Vert Gx\Vert$. Comme $G$ est inversible et $x /= 0$, on a $Gx /= 0$, donc $\lambda > 0$.
Cas $p = 1$. Les vecteurs $Gx$ et $\lambda x$ vérifient $\Vert\lambda x\Vert = \lambda\Vert x\Vert = \lambda = \Vert Gx\Vert$. D'après la question 7
appliquée au couple $(Gx,\lambda x)$, il existe une matrice de réflexion $A$ telle que $A(Gx) = \lambda x$. Une réflexion
est orthogonale, donc $A \in O_{n}(\mathbb{R}) \subseteq \mathcal{G}$ ; comme $\mathcal{G}$ est un groupe et $G \in \mathcal{G}$, la matrice $G_{1} := AG$
appartient à $\mathcal{G}$, et
$G_{1}x = A(Gx) = \lambda x = \Vert Gx\Vert^{1} \cdot x.$

Cas général $p \in \mathbb{Z}$. Posons $G_{p} := (G_{1})^{p}$, qui appartient à $\mathcal{G}$ pour tout $p \in \mathbb{Z}$ (un groupe est stable
par puissances entières, positives et négatives). Le vecteur $x$ est vecteur propre de $G_{1}$ pour la valeur
propre $\lambda > 0$; on en déduit :
$p p 0$
— par récurrence immédiate, $G_{1}x = \lambda x$ pour tout $p \in \mathbb{N}$ (vrai pour $p = 0$ car $G_{1} = I_{n}$, et
$p+1 p p p+1$
$G_{1} x = G_{1}(\lambda x) = \lambda G_{1}x = \lambda x$);
— comme $\lambda /= 0$, l'égalité $G_{1}x = \lambda x$ donne $G_{1}^{-1}x = \lambda^{-1}x$, puis, par la même récurrence appliquée
$-1 -1 -p -p$
à $G_{1}$ (dont $x$ est vecteur propre pour $\lambda$ ), $G_{1} x = \lambda x$ pour tout $p \in \mathbb{N}$.
Dans tous les cas, $G_{p} \in \mathcal{G}$ et $G_{p}x = \lambda^{p}x = \Vert Gx\Vert^{p} \cdot x$. $\square$

**Commentaire du correcteur.** Premier vrai verrou de l'épreuve. Le déclic à avoir : les deux
vecteurs $Gx$ et $\Vert Gx\Vert x$ ont la même norme — c'est là que sert l'hypothèse $\Vert x\Vert = 1$, et c'est ce qui
permet de brancher la question 7. L'erreur probable est de chercher directement une matrice de $\mathcal{G}$
agissant comme une homothétie de rapport $\Vert Gx\Vert$ (elle n'existe en général pas comme homothétie :
$G_{1}$ dilate seulement la droite $\mathbb{R}x$). Points de vigilance : justifier $\lambda > 0$ avant de manipuler $\lambda^{-1}$ et $\lambda^{p}$
pour $p < 0$; et bien noter que $\mathcal{G}$ contient $O_{n}(\mathbb{R})$, hypothèse sans laquelle la réflexion $A$ ne serait pas
dans $\mathcal{G}$. La compacité, elle, ne sert pas encore : elle est réservée à la question 9.

**Question 9**

**Stratégie.** La question 8 fabrique dans $\mathcal{G}$ des matrices dont l'action sur $x$ est $\lambda^{p}$ : si $\lambda /= 1$, la
suite $(\lambda^{p})$ est non bornée d'un côté ou de l'autre, ce qui contredit la bornitude de $\mathcal{G}$ (conséquence
de la compacité). Donc tout élément de $\mathcal{G}$ conserve la norme des vecteurs unitaires, donc de tous les
vecteurs, donc est orthogonal.

**Rédaction.** $\mathcal{G}$ est compact, donc borné : il existe $C > 0$ tel que $\Vert H\Vert \leq C$ pour tout $H \in \mathcal{G}$ (norme
euclidienne canonique de $\mathcal{M}_{n}(\mathbb{R})$).
Soient $G \in \mathcal{G}$ et $x \in E$ unitaire; posons $\lambda = \Vert Gx\Vert > 0$. Pour tout $p \in \mathbb{Z}$, la question 8 fournit
$G_{p} \in \mathcal{G}$ avec $G_{p}x = \lambda^{p}x$, d'où

$\lambda^{p} = \lambda^{p}\Vert x\Vert = \Vert G_{p}x\Vert \leq \Vert G_{p}\Vert\Vert x\Vert \leq C,$

en utilisant l'inégalité $\Vert HX\Vert \leq \Vert H\Vert\Vert X\Vert$ rappelée dans les conventions. Ainsi $\lambda^{p} \leq C$ pour **tout**
$p \in \mathbb{Z}$.
— Si $\lambda > 1$, alors $\lambda_{p}^{p} \rightarrow +\infty q_{-}u_{p}$ and $p \rightarrow +\infty$ : contradiction.
— Si $\lambda < 1$, alors $\lambda = (1/\lambda) \rightarrow +\infty$ quand $p \rightarrow -\infty$ : contradiction.
Donc $\lambda = 1$, c'est-à-dire $\Vert Gx\Vert = 1 = \Vert x\Vert$ pour tout vecteur unitaire $x$.
Soit maintenant $v \in E$ quelconque. Si $v = 0$, $\Vert Gv\Vert = 0 = \Vert v\Vert$. Sinon, $x = v/\Vert v\Vert$ est unitaire
dete, ppoalrarliisnaétairointé $\langle$, $a\Vert,Gb\rangle v=\Vert =_{\frac{1}{2}}\bigl(\Vert\Vert va\Vert+\Vert Gb\Vert x_{2}\Vert-=\Vert a\Vert\Vert v_{2}\Vert-$. A $\Vert$ i $b$ n $\Vert s_{2}$ i $\bigr)$, $GG$ cocnonsesrevrevelalenporromdeuietuscclaidlaieirnen,ed;opnacrplo'iudrenttoiutés

$a,b \in E$,
$\langle^{t}GGa, b\rangle = \langle Ga,Gb\rangle = \langle a,b\rangle =\Rightarrow \langle(^{t}GG - I_{n})a, b\rangle = 0.$

En prenant $b = (^{t}GG-I_{n})a$, on obtient $(^{t}GG-I_{n})a = 0$ pour tout $a$, donc $tGG = I_{n}$ et $G \in O_{n}(\mathbb{R})$.
Par conséquent $\mathcal{G} \subseteq O_{n}(\mathbb{R})$; l'hypothèse donnant l'inclusion réciproque,

$\mathcal{G} = O_{n}(\mathbb{R}) .$

$\square$

**Remarque.** On vient de démontrer que $O_{n}(\mathbb{R})$ est **maximal** parmi les sous-groupes compacts de
$GL_{n}(\mathbb{R})$ : aucun sous-groupe compact ne le contient strictement. C'est le point de vue qui unifie la
partie I.

**Commentaire du correcteur.** Le mot « conclure » ne doit pas tromper : la question demande
un vrai raisonnement en deux temps. Erreur probable numéro un : oublier le passage « $\Vert Gx\Vert = \Vert x\Vert$
pour tout $x$ » $\Rightarrow$ « $G$ orthogonale », qui n'est pas une évidence et se démontre par polarisation.
Erreur probable numéro deux : n'utiliser que $p \geq 0$, ce qui ne permet de conclure que $\lambda \leq 1$; c'est
bien parce que la question 8 autorise $p \in \mathbb{Z}$ que les deux inégalités tombent. Point de vigilance :
la compacité n'est utilisée que via la bornitude — il faut le dire explicitement (« un compact d'un
espace vectoriel normé est borné »).
## Partie II. Calcul différentiel sur $O_{n}(\mathbb{R})$ et $SL_{n}(\mathbb{R})$

**Question 10**

**Stratégie.** $f$ est une application quadratique : on développe $f(M + H)$ et on identifie la partie
linéaire en $H$, en majorant le reste. La régularité $\mathcal{C}^{1}$ se lit aussi bien sur le caractère polynomial des
coefficients que sur la continuité de $M \mapsto df(M)$.

**Rédaction.** Pour $M,H \in \mathcal{M}_{n}(\mathbb{R})$,

$f(M + H) =^{t}(M + H)(M + H) =^{t}MM +^{t}MH +^{t}HM +^{t}HH = f(M) + L_{M}(H) +^{t}HH,$

où $L_{M} : H \mapsto tMH +^{t}HM$ est linéaire en $H$ (donc continue, l'espace étant de dimension finie). Le
reste vérifie, avec la sous-multiplicativité rappelée dans les conventions,

$\Vert^{t}HH\Vert \leq \Vert^{t}H\Vert\Vert H\Vert = \Vert H\Vert^{2} =_{H}o_{\rightarrow0}\bigl(\Vert H\Vert\bigr),$

puisque $\Vert^{t}H\Vert = \Vert H\Vert$. Donc $f$ est différentiable en tout $M$, de différentielle

$df(M) \cdot H =^{t}MH +^{t}HM .$

Enfin, l'application $M \mapsto df(M)$, de $\mathcal{M}_{n}(\mathbb{R})$ dans $\mathcal{L}(\mathcal{M}_{n}(\mathbb{R}))$, est linéaire en $M$, donc continue
(dimension finie) : $f$ est de classe $\mathcal{C}^{1}$ sur $\mathcal{M}_{n}(\mathbb{R})$. $\square$

**Remarque.** On peut aussi invoquer directement le cours : $f = B(id,id)$ où $B(A,B) = tAB$ est
bilinéaire sur un espace de dimension finie; la différentielle d'une application bilinéaire est $dB(a,b)\cdot$
$(h,k) = B(h,b) + B(a,k)$. Les coefficients de $f(M)$ étant polynomiaux en ceux de $M$, $f$ est même
de classe $\mathcal{C}^{\infty}$.

**Commentaire du correcteur.** Question de cours déguisée : le seul risque est de bâcler la justification du caractère $\mathcal{C}^{1}$ (« c'est évident »). Le programme demande de vérifier que $df$ est continue ;
ici c'est immédiat car $df$ est linéaire, mais il faut l'écrire. Point de vigilance : ne pas confondre
$df(M)$ (application linéaire) et $df(M) \cdot H$ (matrice); les questions 11 à 13 exploitent la première
en $M = I_{n}$, où $df(I_{n}) \cdot H = H +^{t}H$.

**Question 11**

**Stratégie.** Un vecteur tangent est par définition la dérivée en $0$ d'un arc tracé dans $O_{n}(\mathbb{R})$. On
dérive donc la relation de contrainte $f \circ \gamma = I_{n}$ en $0$, par la règle de dérivation le long d'un arc, et
on lit la conclusion sur la différentielle calculée à la question 10.

**R** $\gamma_{\prime}($ **é** $0$ **d**$)$ **a** $=$ **ct** $H$ **io**. **n** C**.** omSomite $H\gamma$ e $\in$ st $T$ à:vialleexuirssteda $\epsilon$ n $>$ s $O0$ e $($ t $\mathbb{R}\gamma)$,$:] - \epsilon,\epsilon[\rightarrow O_{n}(\mathbb{R})$, dérivable en $0$, avec $\gamma(0) = I_{n}$ et

$n$
$\forall t \in] - \epsilon,\epsilon[, (f \circ \gamma)(t) =^{t}\gamma(t)\gamma(t) = I_{n}.$

L'application $f$ est de classe $\mathcal{C}^{1}$ (question 10), donc différentiable en $\gamma(0) = I_{n}$, et $\gamma$ est dérivable en
$0$ : la règle de dérivation le long d'un arc donne que $f \circ \gamma$ est dérivable en $0$ avec

$(f \circ \gamma)^{\prime}(0) = df\bigl(\gamma(0)\bigr) \cdot \gamma^{\prime}(0) = df(I_{n}) \cdot H =^{t}I_{n}H +^{t}HI_{n} = H +^{t}H.$

Or $f \circ \gamma$ est constante, donc $(f \circ \gamma)^{\prime}(0) = 0$. Ainsi $H + tH = 0$, c'est-à-dire $tH = -H$ : $H$ est
antisymétrique.

**Conclusion.** $T \subseteq \mathcal{A}_{n}(\mathbb{R}) := \{H \in \mathcal{M}_{n}(\mathbb{R}), tH = -H\}$. $\square$

$O_{n}(\mathbb{R})$

$\gamma(t)$

$\prime(0)$
$\frac{H = \gamma}{I_{n}} T$

**Figure 5** – Questions 11 à 13 : l'espace tangent $T$ à $O_{n}(\mathbb{R})$ en $I_{n}$ est l'ensemble des vitesses initiales
des arcs tracés sur $O_{n}(\mathbb{R})$ et passant par $I_{n}$ ; c'est l'espace des matrices antisymétriques.

**Commentaire du correcteur.** Le piège classique : dériver « $\gamma(t)$ orthogonale » en utilisant la
formule du produit sur $t\gamma(t)\gamma(t)$ sans savoir si $\gamma$ est dérivable ailleurs qu'en $0$ — l'énoncé ne suppose
la dérivabilité qu'en $0$. La règle de dérivation le long d'un arc, elle, ne demande rien de plus (elle
exige seulement $f$ différentiable au point $\gamma(0)$). Point de vigilance : citer la question 10 pour $df(I_{n})$,
comme le veut la règle de réutilisation des résultats antérieurs.

**Question 12**

**Stratégie.** $O_{n}(\mathbb{R})$ est un groupe : le produit de deux arcs tracés sur $O_{n}(\mathbb{R})$ est encore un arc tracé
sur $O_{n}(\mathbb{R})$, et sa vitesse initiale est la somme des vitesses (formule de Leibniz pour une application
bilinéaire). Pour les scalaires, on reparamètre l'arc par $t \mapsto \gamma(\lambda t)$.

**Rédaction.** Stabilité par somme. Soient $H,K \in T$, associés à des arcs $\gamma_{H}$ et $\gamma_{K}$ définis respectivement sur $] - \epsilon_{H},\epsilon_{H}[$ et $] - \epsilon_{K},\epsilon_{K}[$. Posons $\epsilon = min(\epsilon_{H},\epsilon_{K}) > 0$ et, pour $t \in] - \epsilon,\epsilon[$,

$\gamma(t) = \gamma_{H}(t)\gamma_{K}(t).$

Alors $\gamma$ est à valeurs dans $O_{n}(\mathbb{R})$ (stable par produit, c'est un groupe), $\gamma(0) = I_{n}I_{n} = I_{n}$, et $\gamma$ est
dérivable en $0$ comme image du couple $(\gamma_{H},\gamma_{K})$ par l'application bilinéaire $(A,B) \mapsto AB$ sur un
espace de dimension finie; la formule de dérivation d'une application bilinéaire donne

$\gamma^{\prime}(0) = \gamma_{H}^{\prime}(0)\gamma_{K}(0) + \gamma_{H}(0)\gamma_{K}^{\prime}(0) = HI_{n} + I_{n}K = H + K.$

Donc $H + K \in T$ : $T$ est stable par somme.
Structure d'espace vectoriel. $T \subseteq \mathcal{M}_{n}(\mathbb{R})$; montrons que c'est un sous-espace vectoriel.
— $0 \in T$ : l'arc constant $\gamma(t) = I_{n}$ est à valeurs dans $O_{n}(\mathbb{R})$, dérivable en $0$, avec $\gamma(0) = I_{n}$ et
$\gamma^{\prime}(0) = 0$. En particulier $T /= \varnothing$.
— Stabilité par multiplication par un scalaire : soient $H \in T$, d'arc $\gamma_{H}$ défini sur $]-\epsilon,\epsilon[$, et $\lambda \in \mathbb{R}$. Si
$\lambda O=(\mathbb{R}0)$,, $\lambda\delta H(0=) =0 \in I T$, .etSi $\delta\lambda$ es$/=$ t $0$ d,érpiovasobnles e $\delta$ n $(t)0=$ av $\gamma e_{H}$ c $(\delta\lambda_{\prime}t()0$,$)$ d $=$ éfi $\lambda$ ni $\gamma p_{\prime}$ o $($ u $0$ r$) \vert=t\vert <\lambda H\epsilon/$ ( $\vert$ d $\lambda$ é $\vert$ r:iv $\delta$ éeesdt'àunvealceoumrspdoasnées
$n n H$
avec une fonction affine). Donc $\lambda H \in T$.
— Stabilité par somme : démontrée ci-dessus.
Ainsi $T$ est un sous-espace vectoriel de $\mathcal{M}_{n}(\mathbb{R})$, donc un $\mathbb{R}$-espace vectoriel. $\square$

**Commentaire du correcteur.** La subtilité que le sujet met en scène en scindant la question :
la stabilité par somme ne suffit pas à faire de $T$ un espace vectoriel; il faut aussi les scalaires (et le
vecteur nul). Une copie qui écrit « $T$ est stable par somme, donc c'est un sous-espace vectoriel » perd
le bénéfice de la question. Erreur probable : oublier de dire pourquoi $\gamma_{H}\gamma_{K}$ reste dans $O_{n}(\mathbb{R})$ (c'est
la structure de groupe, rappelée par l'énoncé dans le préambule). Point de vigilance : le domaine de
définition du nouvel arc, qui doit rester un voisinage de $0$ — d'où le $min$ et le $\epsilon/\vert\lambda\vert$.

**Question 13**

**Stratégie.** L'inclusion $T \subseteq \mathcal{A}_{n}(\mathbb{R})$ est acquise (question 11). Pour la réciproque, il faut, à $H$
antisymétrique donné, produire un arc explicite tracé sur $O_{n}(\mathbb{R})$ de vitesse initiale $H$ : l'exponentielle
$t \mapsto exp(tH)$ est le candidat naturel, et l'antisymétrie est exactement ce qui la rend orthogonale.

**Rédaction.** Soit $H \in \mathcal{A}_{n}(\mathbb{R})$, c'est-à-dire $tH = -H$. Posons $\gamma(t) = exp(tH)$ pour $t \in \mathbb{R}$.
les $\gamma$ soemsmt àesvaplaerutriseldleasnsde $O_{n}$ la $(\mathbb{R}$ s$)$ é.riLea tra $t$ n $H$ s $p_{k}$ o$/$ s $k$ it$!$ ioent eesnt lpinaéssaairneteàt cloanltiimnuitee,s $u_{t}$ r $ex\mathcal{M}p(_{n}t(H\mathbb{R}\right)$; $=$ en $e$ t $x$ r $p$ a $\bigl($ n $ts_{t}$ p $H$ os $\bigr)$ an $=$ t
$\sum^{k}$
$exp(-tH)$. Les matrices $tH$ et $-tH$ commutent, donc

$t\gamma(t)\gamma(t) = exp(-tH)exp(tH) = exp(-tH + tH) = exp(0) = I_{n},$

et $\gamma(t) \in O_{n}(\mathbb{R})$.

Vitesse initiale. On a $\gamma(0) = exp(0) = I_{n}$ et, pour $t /= 0$,

$\Vert\frac{\gamma(t) - I_{n}}{t} - H\Vert = \frac{1}{\vert t\vert}\Vert\sum_{k\geq2} \frac{t^{k}H^{k}}{k!}\Vert \leq \frac{1}{\vert t\vert} \sum_{k\geq2} \frac{\vert t\vert^{k}\Vert H\Vert^{k}}{k!} = \frac{e^{\vert t\vert\Vert H\Vert} - 1 - \vert t\vert\Vert H\Vert}{\vert t\vert} -_{t\rightarrow}-\rightarrow_{0} 0,$

en utilisant la sous-multiplicativité $\Vert H^{k}\Vert \leq \Vert H\Vert^{k}$ et le développement limité $e^{u} = 1 + u + O(u^{2})$.
Donc $\gamma$ est dérivable en $0$ avec $\gamma^{\prime}(0) = H$.
Ainsi $H \in T$, d'où $\mathcal{A}_{n}(\mathbb{R}) \subseteq T$. Avec la question 11 :

$T = \mathcal{A}_{n}(\mathbb{R}) = \{H \in \mathcal{M}_{n}(\mathbb{R}), tH = -H\} , dimT = \frac{n(n - 1)}{2}.$

$\square$

**Commentaire du correcteur.** L'égalité d'ensembles se démontre par double inclusion : la question 11 en fournit une moitié, celle-ci l'autre, et il faut le dire en toutes lettres. L'erreur probable est
d'écrire « $\frac{d}{dt} exp(tH) = H exp(tH)$ » sans justification, alors que ce résultat de dérivation terme à
terme mérite au moins une phrase (ici, seul le taux d'accroissement en $0$ est nécessaire, ce qui évite le
théorème général). Point de vigilance : l'antisymétrie sert deux fois — pour la transposée de l'exponentielle, et pour la commutation $tH\cdot(-tH) = (-tH)\cdot tH$ qui autorise $exp(A)exp(B) = exp(A+B)$.
La dimension $n(n - 1)/2$ n'est pas demandée, mais elle montre qu'on a bien identifié l'ensemble.

**Question 14**

**Stratégie.** Prouver qu'un maximum global n'existe pas est plus simple que de le chercher : il suffit
d'exhiber une suite d'éléments de $SL_{n}(\mathbb{R})$ sur lesquels $g$ tend vers $+\infty$. Les matrices diagonales
$diag(t,1/t,1,...,1)$ sont de déterminant $1$ et de norme arbitrairement grande.

**Rédaction.** Comme $n \geq 2$, on peut poser, pour $t > 0$,

$D_{t} = diag\Bigl(t, \frac{1}{t},1,...,1\Bigr) \in \mathcal{M}_{n}(\mathbb{R}), detD_{t} = t \times \frac{1}{t} \times 1 \times \cdot\cdot\cdot \times 1 = 1,$

donc $D_{t} \in SL_{n}(\mathbb{R})$. Or

$g(D_{t}) = tr(^{t}D_{t}D_{t}) = t^{2} + \frac{1}{t^{2}} + (n - 2) -_{t}-_{\rightarrow}-_{+}-_{\infty}\rightarrow +\infty.$

La restriction de $g$ à $SL_{n}(\mathbb{R})$ n'est donc pas majorée; a fortiori elle ne possède pas de maximum
global. $\square$

$8$

$2 6 g \rightarrow +\infty$
$=$
$n$
r
uo $4$
p
$min = n = 2$ en $I_{2} \in SO_{2}(\mathbb{R})$
$)_{t}$
$D( 2$
$g$

$0.5 1 1.5 2 2.5$
$t$

**Figure 6** – Questions 14 et 17 (cas $n = 2$) : sur la famille $D_{t} \in SL_{n}(\mathbb{R})$, $g$ n'est pas majorée — pas
de maximum — mais atteint la valeur $n$, qui sera le minimum global, en $t = 1$.

**Commentaire du correcteur.** Question rapide, à condition de ne pas se lancer dans une étude
d'extremums. Le piège : croire qu'il faut « prouver qu'il n'existe pas de point critique » — la nonmajoration suffit et se voit sur un exemple. Point de vigilance : vérifier que la famille proposée est
bien dans $SL_{n}(\mathbb{R})$ (calcul du déterminant) et que la construction a un sens pour tout $n \geq 2$; c'est
là que l'hypothèse $n \geq 2$ du préambule est utilisée.

**Question 15**

**Stratégie.** Les deux applications ont des coefficients polynomiaux : la régularité est acquise sans
calcul. Pour les gradients, on identifie la différentielle à un produit scalaire $\langle\nabla,H\rangle$ dans $\mathcal{M}_{n}(\mathbb{R})$
euclidien. Pour $det$, on utilise sa $n$-linéarité par rapport aux colonnes, puis le développement selon
une colonne, qui fait apparaître exactement les cofacteurs.

**Rédaction.** Régularité. $g(M) = tr(^{t}MM) = \sum_{i,j} m^{2}$ est une fonction polynomiale des coefficpioelnytnsodmeia $M$ le.;Tdoeumteêsmdee,ulxasfoonrtmduolencdedeLceliabsnsiez $\mathcal{C}d_{\infty}et$, $(M$ en$)$ p $=$ a $\sum_{\sigma\in\mathfrak{S}n}^{ij}$ rticulier $\mathcal{C}\epsilon(_{1}\sigma$, $)$ su $\prod_{i}$ r $\mathcal{M}m\sigma\left(i\mathbb{R}),i)$.montre que $det$ est

$n$
Gradient de $g$. Pour $M,H \in \mathcal{M}_{n}(\mathbb{R})$,

$g(M +H) = tr\bigl(^{t}(M +H)(M +H)\bigr) = g(M)+tr(^{t}MH)+tr(^{t}HM)+g(H) = g(M)+2\langle M,H\rangle+\Vert H\Vert^{2},$

cvaiern $t$ t $rd(^{t}gH(MM\right)\cdot=Ht=r\bigl(^{t}2(\langle^{t}MH,MH)\rangle\bigr)$, $=$ don $tr$ c $(^{t}MH)$. Comme $H \mapsto 2\langle M,H\rangle$ est linéaire et $\Vert H\Vert^{2} = o(\Vert H\Vert)$, il

$\nabla g(M) = 2M .$

Gradient de $det$. Notons $C_{1}(M),...,C_{n}(M)$ les colonnes de $M$ et $H_{1},...,H_{n}$ celles de $H$. L'application $det$ est $n$-linéaire par rapport aux colonnes; la différentielle d'une application multilinéaire
donne
$ddet(M) \cdot H = \sum_{j=1}^{n}det\bigl(C_{1}(M),...,C_{j-1}(M), H_{j}, C_{j+1}(M),...,C_{n}(M)\bigr).$

Développons le $j$-ème déterminant selon sa $j$-ème colonne : les cofacteurs de cette colonne ne dépendent que des autres colonnes, donc sont ceux de $M$, à savoir $Com(M)_{ij} = (-1)^{i+j}\Delta_{ij}(M)$ où
$\Delta_{ij}(M)$ est le mineur correspondant. Il vient
$det\bigl(...,H_{j},...\bigr) = \sum_{i=1}^{n}h_{ij} Com(M)_{ij},$ puis $ddet(M) \cdot H = \sum_{i,j}Com(M)_{ij} h_{ij},$

c'est-à-dire $ddet(M) \cdot H = \bigl\langle Com(M),H\bigr\rangle$. Par unicité du gradient,

$\nabla det(M) = Com(M) .$

$\square$

**Remarque.** Pour $M$ inversible, la relation $M^{t}Com(M) = det(M)I_{n}$ donne

$Com(M) = det(M)^{t}(M^{-1}),$ d'où $ddet(M) \cdot H = det(M) tr(M^{-1}H).$

C'est la formule que l'on retrouve en $M = I_{n}$ sous la forme $ddet(I_{n}) \cdot H = tr(H)$.

**Commentaire du correcteur.** L'énoncé insiste (« en particulier, on justifiera que $\nabla det(M) =$
$Com(M)$ ») : la simple citation du résultat ne rapporte rien. Deux chemins sont acceptables : la
$n$-linéarité par rapport aux colonnes (ci-dessus), ou le calcul des dérivées partielles $\partial det/\partial m_{ij} =$
$Com(M)_{ij}$ à partir du développement du déterminant selon la ligne $i$ — ce second chemin exige de
remarquer que le cofacteur ne contient pas $m_{ij}$, sans quoi la dérivation est fausse. Point de vigilance :
préciser pour quel produit scalaire on calcule le gradient (ici $\langle A,B\rangle = tr(^{t}AB)$) — le gradient n'a
aucun sens sans structure euclidienne, et c'est ce même produit scalaire qui donne $g = \Vert \cdot \Vert^{2}$.

**Question 16**

**Stratégie.** C'est exactement le cadre du théorème d'optimisation sous une contrainte : $SL_{n}(\mathbb{R})$ est
l'ensemble des zéros de $h = det-1$, application $\mathcal{C}^{1}$ dont la différentielle ne s'annule pas sur $SL_{n}(\mathbb{R})$.
On obtient la colinéarité des gradients, c'est-à-dire $M = \lambda Com(M)$; on transforme ensuite cette
relation à l'aide de $Com(M) =^{t}(M^{-1})$, et la trace puis le déterminant donnent $\lambda = 1$.

**R** l'o **é** u **d** v **a** er **c** t **ti** $\Omega$ **on** $=$**.** $\mathcal{M}$ Po $($ s $\mathbb{R}$ on$)$ s(q $h$ u$:$ es $\mathcal{M}$ ti $o_{n}$ n $(\mathbb{R}$ 15$)$) $\rightarrow$, et $\mathbb{R}S$, $Lh(A(\mathbb{R}))==dhe_{-}t(_{1}A(\{)0-\})$. $1$. C'est une application de classe $\mathcal{C}^{1}$ sur

$n n$
est iSnovietr $M$ sibl $\in$ e e $S$ t $L_{n}(\mathbb{R})$ un point où $g\vert_{SLn(\mathbb{R})}$ admet un extremum local. Comme $detM = 1 /= 0$, $M$

$\nabla h(M) = \nabla det(M) = Com(M) = det(M)^{t}(M^{-1}) =^{t}(M^{-1}) /= 0$

(c'est une matrice inversible, donc non nulle); en particulier $dh(M) /= 0$. Le théorème d'optimisation
sous une contrainte s'applique : $dg(M)$ est colinéaire à $dh(M)$, ce qui s'écrit, en termes de gradients,
$\nabla g(M) \in \mathbb{R}\nabla h(M)$, soit

$2M = \mu Com(M)$ pour un $\mu \in \mathbb{R},$ c'est-à-dire $M = \lambda Com(M), \lambda = \frac{\mu}{2}.$

(Comme $M /= 0$ — son déterminant vaut $1$ —, on a nécessairement $\lambda /= 0$.)
Conclusion $M \in SO_{n}(\mathbb{R})$. De $Com(M) = t(M^{-1})$ et $M = \lambda^{t}(M^{-1})$, on tire en transposant
$tM = \lambda M^{-1}$, puis en multipliant à droite par $M$ :

$tMM = \lambda I_{n}.$

Prenons la trace : $g(M) = tr(^{t}MM) = n\lambda$. Or $g(M) = \Vert M\Vert^{2} > 0$ (car $M /= 0$), donc $\lambda > 0$. Prenons
maintenant le déterminant :

$det(^{t}MM) = (detM)^{2} = 1 = det(\lambda I_{n}) = \lambda^{n}.$

Comme $\lambda > 0$, l'égalité $\lambda^{n} = 1$ impose $\lambda = 1$ (la fonction $s \mapsto s^{n}$ est strictement croissante sur $\mathbb{R}_{+}^{\ast}$).
Donc $tMM = I_{n}$, c'est-à-dire $M \in O_{n}(\mathbb{R})$, et comme $detM = 1$,

$M \in SO_{n}(\mathbb{R}) .$

$\square$

**Remarque** (variante sans le théorème sous contrainte)**.** On peut aussi rester au niveau des arcs.
Pour $H \in \mathcal{M}_{n}(\mathbb{R})$, la fonction $t \mapsto det(M + tH)$ est continue et vaut $1$ en $t = 0$, donc reste $> 0$ sur
un voisinage $] - \eta,\eta[$ de $0$; on pose alors $\gamma(t) = det(M + tH)^{-1/n} (M + tH)$, arc de classe $\mathcal{C}^{1}$ tracé
dans $SL_{n}(\mathbb{R})$ avec $\gamma(0) = M$ et $\gamma^{\prime}(0) = H - \frac{1}{n}\langle Com(M),H\rangle M$. La fonction $t \mapsto g(\gamma(t))$ admet un
extremum local en $0$ et est dérivable, donc sa dérivée y est nulle : $2\langle M,H\rangle-\frac{2}{n}\Vert M\Vert^{2}\langle Com(M),H\rangle = 0$
pour tout $H$, d'où $M = \frac{\Vert M\Vert^{2}}{n} Com(M)$ : c'est la même conclusion, avec en prime la valeur $\lambda =$
$g(M)/n$.

**Commentaire du correcteur.** Question centrale de la partie II, et application directe d'un
théorème du programme — encore faut-il en vérifier toutes les hypothèses, en particulier $dh(M) /= 0$,
qui est ici la seule vérification non triviale et que beaucoup de copies omettront. Erreur probable :
conclure $\lambda = 1$ à partir de $\lambda^{n} = 1$ sans avoir établi $\lambda > 0$ — pour $n$ pair, $\lambda = -1$ serait sinon
possible, et la trace est précisément l'argument qui l'exclut. Deuxième erreur probable : utiliser
$Com(M) =^{t}(M^{-1})$ sans rappeler d'où vient cette formule ni que $M$ est inversible. Point de vigilance :
l'énoncé demande deux conclusions successives (la relation, puis l'appartenance); il faut les séparer
nettement.

**Question 17**

**Stratégie.** L'existence est un problème de compacité : $SL_{n}(\mathbb{R})$ n'est pas borné, mais on peut
se restreindre à un sous-niveau $\{g \leq n\}$ qui, lui, est fermé et borné. Une fois l'existence acquise,
un minimum global est en particulier un extremum local : la question 16 identifie le point comme
élément de $SO_{n}(\mathbb{R})$, et la valeur du minimum se calcule alors immédiatement.

**Rédaction.** Existence. Posons

$K = \{M \in SL_{n}(\mathbb{R}), g(M) \leq n\}.$

— $K /= \varnothing$ : $I_{n} \in SL_{n}(\mathbb{R})$ et $g(I_{n}) = tr(I_{n}) = n$.
— p $K$ aresdtefseramppél:ic $K$ ati $=$ on $d$ s $e$ c $to^{-}n^{1}$ t $($ i $\{$ n $1$ u $\}$ e$)$ s $\cap$. $g^{-1}\bigl(]-\infty,n]\bigr)$, intersection de deux images réciproques de fermés

— $K$ est borné : pour $M \in K$, $\Vert M\Vert^{2} = g(M) \leq n$.
Donc $K$ est un compact non vide de $\mathcal{M}_{n}(\mathbb{R})$ (dimension finie) et $g$ y est continue : par le théorème
des bornes atteintes, il existe $M_{0} \in K$ tel que $g(M_{0}) = min_{K} g$. Pour $M \in SL_{n}(\mathbb{R}) \backslash K$, on a
$g(M) > n \geq g(M_{0})$ car $I_{n} \in K$ donne $min_{K} g \leq n$. Donc $g(M_{0}) \leq g(M)$ pour tout $M \in SL_{n}(\mathbb{R})$ :
la restriction de $g$ à $SL_{n}(\mathbb{R})$ admet un minimum global, atteint en $M_{0}$.
Valeur du minimum et points où il est atteint. Soit $M$ un point de $SL_{n}(\mathbb{R})$ où ce minimum
$M$ glob $\in$ a $S$ l $O$ est $($ a $\mathbb{R}$ t$)$ t,eientta. lCor'sest en particulier un extremum local de $g\vert_{SLn(\mathbb{R})}$, donc la question 16 donne
$n t$
$g(M) = tr(MM) = tr(I_{n}) = n.$
Le minimum vaut donc $n$. Réciproquement, tout $M \in SO_{n}(\mathbb{R})$ appartient à $SL_{n}(\mathbb{R})$ et vérifie
$g(M) = n$ : c'est donc un point de minimum global.

**Conclusion.**

$min g(M) = n,$ atteint exactement en les $M \in SO_{n}(\mathbb{R}).$
$M\in SLn(\mathbb{R})$

$\square$

**Commentaire du correcteur.** La difficulté est l'existence : $SL_{n}(\mathbb{R})$ est fermé mais non borné
(question 14), donc le théorème des bornes atteintes ne s'y applique pas directement. L'astuce
du sous-niveau $\{g \leq g(I_{n})\}$ est exactement la situation que le programme mentionne (« prouver
l'existence d'un extremum à l'aide d'une restriction à un compact ») : il faut l'écrire proprement,
y compris la comparaison avec les points hors de $K$, sans quoi on n'a qu'un minimum sur $K$.
Erreur probable : conclure que le minimum est atteint « en $I_{n}$ » seulement, alors que l'ensemble des
minimiseurs est tout $SO_{n}(\mathbb{R})$; l'énoncé demande « les points où il est atteint », au pluriel. Point de
vigilance : la double inclusion — la question 16 donne « minimiseur $\Rightarrow SO_{n}(\mathbb{R})$ », et le calcul direct
donne la réciproque.
## Partie III. Morphismes continus de $\mathbb{U}$ dans $GL_{n}(\mathbb{R})$

**Question 18**

**Stratégie.** Dans $\mathbb{R}^{\ast}$, un élément de module $/= 1$ engendre une suite de puissances non bornée : les
sous-groupes bornés sont donc contenus dans $\{-1,1\}$. Pour la conséquence, on regarde $det\circ\varphi$ : son
image est un sous-groupe borné de $\mathbb{R}^{\ast}$ (image continue du compact $\mathbb{U}$), et même connexe par arcs,
donc réduit à $\{1\}$.

**Rédaction.** Sous-groupes bornés de $(\mathbb{R}^{\ast},\times)$. Soit $H$ un sous-groupe borné de $\mathbb{R}^{\ast}$ et soit $x \in H$.
$k$ Cmoê $\rightarrow$ mmme $+$ e $\infty$ co $H$ n, tcreeasqdtuiciutncioonng.rtorDeudopinetc,la $x\vert x^{k}$ b $\vert$ o $\in=$ rn $H$ i $1$ t,udspoeoiu;trs $x$ it $\vert$ o $\in x$ u $\vert$ t $\{<-k11\in,$ ( $1$ e $\}\mathbb{Z}$ t . $x$: Sa$/=$ iin $0\vert$ s $x$ ic $\vert$ a $H>$ r $x\subseteq1\in$, $\{$ a$-\mathbb{R}$ l $o^{\ast}1$ r)$,$ s, $1$ a $\}\vert x$ l. $o^{k}$ Rr $\vert$ sé $=\vert$ c $x$ i $p^{-}\vert xr^{k}$ o $\vert\vert^{k}$ q $=$ u $\rightarrow$ e $\vert$ m $x\vert+e^{-}$ n $\infty^{k}$ t, $\rightarrow\{$ q $1$ u $+\}$ a $\infty$ nedt,

$\{-1,1\}$ sont des sous-groupes de $\mathbb{R}^{\ast}$, manifestement bornés. Les sous-groupes bornés de $(\mathbb{R}^{\ast},\times)$ sont
donc exactement
$\{1\}$ et $\{-1,1\}.$

cdoenutxCinomuneossér)qp.uhSeionsmnceei.msLa:'ga $\varphi$ epp $\delta$ pl $($ ai $\mathbb{U}$ cra$)$ thieyospntou $\delta$ tnh $=$ èssoe $d$ u, $e$ s $dt$-g $e\circ$ r $t\varphi$ odu$:$ epe $\mathbb{U}G$ d $L\rightarrow e_{n}\mathbb{R}(\mathbb{R}\mathbb{R}_{\ast}^{\ast})$; ced'seatsntusdn $\mathbb{R}$ e $m^{\ast}$ p)ol,urcpsohln'iitsmimnaueged(cecoogmnrtpoiuonspuéeeesdd(uc'aocpmopmplipocsaaécteitod $\mathbb{U}$ nes,

donc une partie compacte, en particulier bornée, de $\mathbb{R}$. D'après ce qui précède, $\delta(\mathbb{U}) \subseteq \{-1,1\}$.
Enfin, $\mathbb{U}$ est connexe par arcs : c'est l'image de $\mathbb{R}$, connexe par arcs, par l'application continue
$t \mapsto e^{it}$. Donc $\delta(\mathbb{U})$ est connexe par arcs, comme image continue d'une partie connexe par arcs.
Comme $\delta(1) = det(I_{n}) = 1$ (un morphisme de groupes envoie le neutre sur le neutre), s'il existait
$z \in \mathbb{U}$ avec $\delta(z) = -1$, un chemin continu de $1$ à $-1$ tracé dans $\delta(\mathbb{U}) \subseteq \{-1,1\}$ prendrait, par
le théorème des valeurs intermédiaires, la valeur $0 \in/ \{-1,1\}$ : contradiction. Donc $\delta(\mathbb{U}) = \{1\}$,
c'est-à-dire $\forall z \in \mathbb{U}, det\bigl(\varphi(z)\bigr) = 1,$ soit $\varphi(\mathbb{U}) \subseteq SL_{n}(\mathbb{R}).$

$\square$

**Commentaire du correcteur.** L'énoncé enchaîne deux questions en une, et la seconde est plus
fine qu'elle n'en a l'air : la seule bornitude donne $det\varphi(z) \in \{-1,1\}$, ce qui ne suffit pas pour
conclure. Il faut un argument de connexité (ou : $z \mapsto \delta(z)$ est un morphisme continu de $\mathbb{U}$ dans $\{\pm1\}$
et tout $z \in \mathbb{U}$ est un carré, $z = w^{2}$, donc $\delta(z) = \delta(w)^{2} = 1$ — variante élégante et parfaitement
acceptable). Point de vigilance : justifier que $\varphi(\mathbb{U})$ est un sous-groupe (image d'un groupe par un
morphisme) et que $\mathbb{U}$ est compact — l'énoncé autorise à l'utiliser librement, autant le citer.

**Question 19**

**Stratégie.** L'image $\varphi(\mathbb{U})$ est un sous-groupe compact, donc borné, de $GL_{n}(\mathbb{R})$. Si $\lambda$ est valeur
propre de $\varphi(z)$, alors $\lambda^{k}$ est valeur propre de $\varphi(z)^{k} = \varphi(z^{k})$, qui reste dans ce borné : on encadre
$\vert\lambda\vert^{k}$ pour $k \in \mathbb{Z}$ comme à la question 9.

**Rédaction.** Notons $K = \varphi(\mathbb{U})$ : c'est l'image continue du compact $\mathbb{U}$, donc une partie compacte
de $\mathcal{M}_{n}(\mathbb{R})$, en particulier bornée. Soit $C > 0$ tel que $\Vert A\Vert \leq C$ pour tout $A \in K$.
Soient $z \in \mathbb{U}$, $A = \varphi(z)$ et $\lambda \in Sp_{\mathbb{C}}(A)$. Comme $A \in GL_{n}(\mathbb{R})$, $\lambda /= 0$. Soit $X \in \mathbb{C}^{n} \backslash \{0\}$ tel que
$AX = \lambda X$. Pour tout $k \in \mathbb{Z}$ :
— $A^{k} = \varphi(z)^{k} = \varphi(z^{k}) \in K$ (morphisme de groupes, valable pour $k$ négatif car $\varphi(z^{-1}) = \varphi(z)^{-1}$);
— $A^{k}X = \lambda^{k}X$ (récurrence immédiate pour $k \geq 0$; et $A^{-1}X = \lambda^{-1}X$ puis récurrence pour $k \leq 0$).

Il vient, avec l'inégalité $\Vert BX\Vert_{2} \leq \Vert B\Vert\Vert X\Vert_{2}$ des conventions,

$\vert\lambda\vert^{k} \Vert X\Vert_{2} = \Vert A^{k}X\Vert_{2} \leq \Vert A^{k}\Vert\Vert X\Vert_{2} \leq C \Vert X\Vert_{2},$

Deqtuoacnnocdm $\vert\lambda$ m $k\vert$ e $=\rightarrow\Vert1X+$, $\Vert$ s $\infty o^{2}$ it;$/=$ si $0$, $\vert\lambda\vert\vert\lambda\vert<^{k} \leq1$, $C$ il tpeonudr vteorust $+k\infty\in$ q $\mathbb{Z}$ u.aSnid $\vert\lambda k\vert \rightarrow> 1-$, $\infty$ le.mDeamnsbrleesddeeguaxucchaes,tceonndtrvaedrisct $+$ io $\infty$ n.

$Sp_{\mathbb{C}}\bigl(\varphi(z)\bigr) \subseteq \mathbb{U}.$

$\square$

**Commentaire du correcteur.** C'est la question 9 en habit neuf : même mécanique (sous-groupe
borné $+$ puissances entières), mais appliquée à une valeur propre complexe d'une matrice réelle.
D—eusoxitpooninitnsvdoequveiguilnaencneor:md'eusnuebpoardrto,nln'iéneé,gsaoliitté, c $\vert$ o $\lambda$ m $\vert \leq$ me $\Vert A$ ic $\Vert$ i,no'nesrtedliécmiteonqturee penoudreuuxnelignnoerms $\Vert$ e $B$ a $X$ da $\Vert$ pté $\leq$ e
$2$
$\Vert B\Vert\Vert X\Vert_{2}$ pour la norme euclidienne canonique, ce qui vaut aussi pour $X$ complexe. D'autre part, il
afavuetc e $\varphi$ x $($ p $zl_{k}$ o$)$ itsearnlsesdeirxepqosuaen $z$ t $s_{k}$ n $\in$ ég $\mathbb{U}$ at(icfs'es:tsaunnsgeruoxu,poen, dno'onbctice'nesttqvureai $\vert$, $\lambda$ m $\vert \leq$ ais $1$.cEelraresuerdpitr)o.bable : travailler

**Question 20**

**Stratégie.** C'est la traduction additive de la multiplicativité de $\varphi$, via la surjection $x \mapsto e^{ix}$ de
$(\mathbb{R},+)$ sur $(\mathbb{U},\times)$, qui est elle-même un morphisme.

**Rédaction.** L'application $x \mapsto e^{ix}$ est un morphisme de $(\mathbb{R},+)$ dans $(\mathbb{U},\times)$ : $e^{i(x+y)} = e^{ix}e^{iy}$.
Donc, pour tous $x,y \in \mathbb{R}$,

$\Psi(x + y) = \varphi\bigl(e^{i(x+y)}\bigr) = \varphi\bigl(e^{ix}e^{iy}\bigr) = \varphi(e^{ix})\varphi(e^{iy}) = \Psi(x)\Psi(y),$

la troisième égalité étant la propriété de morphisme de $\varphi$. $\square$

On retiendra également, pour la suite : $\Psi$ est continue sur $\mathbb{R}$ (composée de $x \mapsto e^{ix}$ et de $\varphi$,
toutes deux continues), à valeurs dans $GL_{n}(\mathbb{R})$, $\Psi(0) = \varphi(1) = I_{n}$, et $\Psi$ est $2\pi$-périodique puisque
$e^{i(x+2\pi)} = e^{ix}$.

**Commentaire du correcteur.** Question de transition, à traiter en trois lignes. Le vrai enjeu
est de noter au passage les propriétés qui serviront ensuite (continuité, $\Psi(0) = I_{n}$, périodicité) : la
question 21 utilise la continuité, la question 21 encore utilise $\Psi(0) = I_{n}$, et la question 26 utilise la
périodicité. Une copie qui les collecte ici gagne du temps plus loin.

**Question 21**

**Stratégie.** La régularité de $F$ vient du théorème fondamental du calcul intégral pour les fonctions vectorielles continues. Pour l'inversibilité, l'idée est que $F(x) \approx xI_{n}$ au voisinage de $0$ : plus
précisément $\frac{1}{x}F(x) \rightarrow I_{n}$, et $GL_{n}(\mathbb{R})$ étant ouvert, $\frac{1}{x}F(x)$ y tombe dès que $x$ est assez petit.

**Rédaction.** $F$ est de classe $\mathcal{C}^{1}$. $\Psi$ est continue sur $\mathbb{R}$ (question 20), à valeurs dans l'espace de
dimension finie $\mathcal{M}_{n}(\mathbb{R})$; donc $F : x \mapsto \int_{0}^{x} \Psi(t)dt$ est bien définie et, par le théorème fondamental
de l'analyse appliqué à chacune des $n^{2}$ fonctions coordonnées (continues), $F$ est dérivable sur $\mathbb{R}$ avec
$F^{\prime} = \Psi$. Comme $F^{\prime} = \Psi$ est continue, $F$ est de classe $\mathcal{C}^{1}$ sur $\mathbb{R}$.

Inversibilité près de $0$. On a $F(0) = 0$ et $F^{\prime}(0) = \Psi(0) = \varphi(1) = I_{n}$, donc

$\frac{1}{x}F(x) = \frac{F(x) - F(0)}{x - 0} -_{x}-_{\rightarrow}-_{0}-_{,}-_{x}-_{/=}\rightarrow_{0} I_{n}.$

L'ensemble $GL_{n}(\mathbb{R}) = det^{-1}(\mathbb{R}^{\ast})$ est un ouvert de $\mathcal{M}_{n}(\mathbb{R})$, comme image réciproque de l'ouvert $\mathbb{R}^{\ast}$
par l'application continue $det$. Il existe donc $r > 0$ tel que la boule ouverte $B(I_{n},r)$ soit contenue
dans $GL_{n}(\mathbb{R})$. Par définition de la limite ci-dessus, il existe $\eta > 0$ tel que

$0 < \vert x\vert \leq \eta =\Rightarrow \Vert\frac{1}{x}F(x) - I_{n}\Vert < r =\Rightarrow \frac{1}{x}F(x) \in GL_{n}(\mathbb{R}).$

nPoonsonnusl $\alpha x=$ pa $\eta$ r $>$ un $0$ e.mPoautrric $x$ e $\in$ inv $[-$ er $\alpha$ si$,$ b $\alpha$ le$] \backslash$: $\{$ e $0$ ll $\}$ e,elsatminavterrisciebl $F$ e. $(x) = x \cdot \bigl(\frac{1}{x}F(x)\bigr)$ est le produit du scalair $\square$ e

**Commentaire du correcteur.** Le cœur est le développement $F(x) = xI_{n} + o(x)$, qu'il faut
formuler comme une limite du taux d'accroissement et non comme un développement limité vague.
Erreur probable : écrire « $F(x)$ est proche de $xI_{n}$ donc inversible », sans passer par l'ouverture de
$GL_{n}(\mathbb{R})$ — or c'est précisément l'argument que l'énoncé invite à utiliser, « en justifiant », c'est-à-dire
en démontrant que $GL_{n}(\mathbb{R})$ est ouvert (une ligne : image réciproque d'un ouvert par $det$). Point de
vigilance : ne pas oublier de retirer $0$, où $F(0) = 0$ n'est pas inversible; l'énoncé le fait, la copie doit
le commenter.

**Question 22**

**Stratégie.** L'équation fonctionnelle $\Psi(x + u) = \Psi(x)\Psi(u)$ permet de sortir $\Psi(x)$ de l'intégrale
après un changement de variable par translation. On obtient $\Psi(x)$ comme combinaison de valeurs
de $F$, dont la régularité se transfère alors à $\Psi$.

**Rédaction.** Soit $x \in \mathbb{R}$. Le changement de variable affine $t = x+u$ (de classe $\mathcal{C}^{1}$, licite coordonnée
par coordonnée) donne

$\int_{x}^{x+\alpha} \Psi(t)dt = \int_{0}^{\alpha} \Psi(x + u)du = \int_{0}^{\alpha} \Psi(x)\Psi(u)du = \Psi(x)\int_{0}^{\alpha} \Psi(u)du = \Psi(x)F(\alpha),$

où l'avant-dernière égalité provient de la linéarité de l'intégrale et de la linéarité (donc de la continuité) de l'application $A \mapsto \Psi(x)A$ sur $\mathcal{M}_{n}(\mathbb{R})$, qui commute donc à l'intégrale. D'après la question 21, $\alpha \in [-\alpha,\alpha] \backslash \{0\}$ donc $F(\alpha)$ est inversible; en multipliant à droite par $F(\alpha)^{-1}$ :

$\forall x \in \mathbb{R}, \Psi(x) = \bigl(\int_{x}^{x+\alpha} \Psi(t)dt\bigr)F(\alpha)^{-1}.$

Régularité de $\Psi$. Par la relation de Chasles, $\int_{x}^{x+\alpha} \Psi(t)dt = F(x + \alpha) - F(x)$, donc

$\Psi(x) = \bigl(F(x + \alpha) - F(x)\bigr)F(\alpha)^{-1}.$

Or $F$ est de classe $\mathcal{C}^{1}$ sur $\mathbb{R}$ (question 21), donc $x \mapsto F(x + \alpha) - F(x)$ l'est aussi, et l'application
linéaire $A \mapsto AF(\alpha)^{-1}$ est de classe $\mathcal{C}^{\infty}$ (linéaire en dimension finie). Par composition, $\Psi$ est de
classe $\mathcal{C}^{1}$ sur $\mathbb{R}$. $\square$

**Remarque.** Le procédé se répète : $\Psi$ de classe $\mathcal{C}^{k}$ entraîne $F$ de classe $\mathcal{C}^{k+1}$, donc $\Psi$ de classe $\mathcal{C}^{k+1}$
par la formule encadrée. Une récurrence immédiate montre que $\Psi$ est de classe $\mathcal{C}^{\infty}$.

translation de $x$ : $\Psi(x + u) = \Psi(x)\Psi(u)$

$F(\alpha) = \int_{0}^{\alpha} \Psi \int_{x}^{x+\alpha} \Psi = \Psi(x)F(\alpha)$

$t$
$0 \alpha x x + \alpha$

**Figure 7** – Question 22 : la fenêtre d'intégration de largeur $\alpha$ est translatée de $x$; l'équation
fonctionnelle transforme la translation en multiplication à gauche par $\Psi(x)$.

**Commentaire du correcteur.** La sortie de $\Psi(x)$ hors de l'intégrale doit être justifiée : ici $\Psi(x)$
est une matrice constante vis-à-vis de la variable d'intégration, et l'application $A \mapsto \Psi(x)A$ est
linéaire, donc commute à l'intégrale. Erreur probable : écrire l'égalité sans changement de variable,
ou intervertir l'ordre des facteurs ( $F(\alpha)\Psi(x)$ au lieu de $\Psi(x)F(\alpha)$) — le produit matriciel n'est pas
commutatif, et tout l'enchaînement suivant en dépend. Point de vigilance : c'est la relation de Chasles,
et non la formule encadrée seule, qui donne la régularité; il faut faire apparaître $F(x + \alpha) - F(x)$.

**Question 23**

**Stratégie.** On dérive l'équation fonctionnelle par rapport à l'incrément : $\Psi$ vérifie l'équation différentielle linéaire $\Psi^{\prime} = \Psi M$ avec $\Psi(0) = I_{n}$. Plutôt que d'invoquer un théorème d'unicité, on vérifie
que $x \mapsto \Psi(x)exp(-xM)$ est de dérivée nulle, donc constante.

**Rédaction.** Équation différentielle. Fixons $x \in \mathbb{R}$. Pour $h \in \mathbb{R}$, $\Psi(x+h) = \Psi(x)\Psi(h)$ (question 20).
L'application $A \mapsto \Psi(x)A$ étant linéaire donc dérivable, et $\Psi$ étant dérivable en $0$ (question 22), on
dérive en $h = 0$ :
$\Psi^{\prime}(x) = \Psi(x)\Psi^{\prime}(0) = \Psi(x)M.$

$\mathbb{R}$ dDeédréivriéveéede $A$ l' $e$ e $x$ x $p$ po $(x$ n $A$ en$)$ ti $=$ elle $ex$. $p$ P $($ o $x$ u $A$ r$)AA \in$: e $\mathcal{M}$ n $n$ eff $(\mathbb{R}$ et$)$, fi $e$ x $x$ é $p$ e $\bigl($, $(x$ l'a $+$ pp $h$ li$)$ c $A$ a $\bigr)$ tio $=$ n $exx\mapsto p(xeAxp)(exxAp()h$ e $A$ s$)$ t d(léersivmabalteriscuesr

$xA$ et $hA$ commutent) et, comme au calcul de la question 13, $exp(hA) = I_{n} + hA + o(h)$, d'où
$e$ d $x$ é $p$ ri $($ v $($ é $x$ e $+-Mh)Aex)p=(-exxMp()xA=)-+exhpe(x-px(xMA\right)MA$ . $+ o(h)$. En particulier, $x \mapsto exp(-xM)$ est dérivable de

Conclusion. Posons $U(x) = \Psi(x)exp(-xM)$, produit de deux applications dérivables, donc dérivable (dérivation d'une application bilinéaire) :

$U^{\prime}(x) = \Psi^{\prime}(x)exp(-xM) + \Psi(x)\bigl(-M exp(-xM)\bigr) = \Psi(x)M exp(-xM) - \Psi(x)M exp(-xM) = 0,$

où l'on a utilisé que $M$ commute avec $exp(-xM)$ (somme de puissances de $M$). L'application $U$ est
ednonmcuclotnipsltiaanntteàsudrroli'tinetpearvra $e$ ll $x$ e $p\mathbb{R}(x$, $M$ ég$)$ a,lienvàe $U$ rs $($ e $0$ d$)$ e $=ex\Psi p\left(0-)xexMp()0$:$) = I_{n}$. Ainsi $\Psi(x)exp(-xM) = I_{n}$, et

$\forall x \in \mathbb{R}, \Psi(x) = \varphi(e^{ix}) = exp(xM), M = \Psi^{\prime}(0).$

$\square$

**Commentaire du correcteur.** Question très classique dans sa forme, mais l'ordre des facteurs y
est décisif : de $\Psi(x+h) = \Psi(x)\Psi(h)$ on tire $\Psi^{\prime} = \Psi M$, et de $\Psi(h+x) = \Psi(h)\Psi(x)$ on tire $\Psi^{\prime} = M\Psi$;
les deux sont vraies ici, et il est rassurant de le remarquer, mais une copie qui mélange les deux sans
le justifier prend un risque. Erreur probable : invoquer « le théorème de Cauchy linéaire » pour
conclure à l'unicité sans préciser le système différentiel ni la condition initiale; la méthode du «
facteur intégrant » $\Psi(x)exp(-xM)$ est plus sûre et tient en cinq lignes. Point de vigilance : justifier
la dérivabilité de $x \mapsto exp(xA)$ — c'est le seul endroit où l'on manipule vraiment l'exponentielle
matricielle dans cette partie.
## Partie IV. Morphismes de $(\mathbb{R},+)$ dans $(GL_{n}(\mathbb{R}),\times)$

**Question 24**

**Stratégie.** On part d'une matrice de passage complexe $P = P_{1}+iP_{2}$ et on remarque que la relation
d'entrelacement $PB = AP$ se scinde en deux relations réelles. La famille $P_{1} + tP_{2}$, $t \in \mathbb{R}$, entrelace
donc encore $A$ et $B$ ; il reste à trouver un $t$ pour lequel elle est inversible, ce que garantit le fait
qu'un polynôme non nul n'a qu'un nombre fini de racines.

**Rédaction.** Supposons $A$ et $B$ semblables dans $\mathcal{M}_{n}(\mathbb{C})$ : il existe $P \in GL_{n}(\mathbb{C})$ telle que $B =$
$P^{-1}AP$, c'est-à-dire
$PB = AP.$

Écrivons $P = P_{1} + iP_{2}$ avec $P_{1},P_{2} \in \mathcal{M}_{n}(\mathbb{R})$ (parties réelle et imaginaire coefficient par coefficient).
Comme $A$ et $B$ sont réelles, l'égalité $P_{1}B + iP_{2}B = AP_{1} + iAP_{2}$ se scinde, par identification des
parties réelle et imaginaire, en

$P_{1}B = AP_{1}$ et $P_{2}B = AP_{2}.$
Par conséquent, pour tout $t \in \mathbb{R}$, en posant $Q(t) = P_{1} + tP_{2} \in \mathcal{M}_{n}(\mathbb{R})$,

$Q(t)B = AQ(t).$
Considérons $\chi = det(P_{1} + XP_{2}) \in \mathbb{R}[X]$ : d'après la formule de Leibniz, chaque coefficient de
$P_{1} + XP_{2}$ est un polynôme de degré $\leq 1$ en $X$ à coefficients réels, donc $\chi$ est bien un polynôme à
coefficients réels (de degré $\leq n$). Évalué en le nombre complexe $i$, il vaut

$\chi(i) = det(P_{1} + iP_{2}) = det(P) /= 0,$
donc $\chi$ n'est pas le polynôme nul. Un polynôme non nul de $\mathbb{R}[X]$ n'a qu'un nombre fini de racines
(au plus $deg \chi \leq n$); comme $\mathbb{R}$ est infini, il existe $t_{0} \in \mathbb{R}$ tel que $\chi(t_{0}) = detQ(t_{0}) /= 0$, c'est-à-dire
$Q(t_{0}) \in GL_{n}(\mathbb{R})$.

danDs e $\mathcal{M}Q\left(t\mathbb{R}_{0}\right)B$. $= AQ(t_{0})$ on tire alors $B = Q(t_{0})^{-1}AQ(t_{0})$ : les matrices $A$ et $B$ sont semblable $\square$ s

$n$

**Commentaire du correcteur.** Résultat classique, mais dont la démonstration est mal maîtrisée.
Erreur probable numéro un : conclure de $det(P_{1} + iP_{2}) /= 0$ que $detP_{1} /= 0$ ou $detP_{2} /= 0$, ce qui
est faux en général : avec $P_{1} = (_{0 0}^{1 0})$ et $P_{2} = (_{0 1}^{0 0})$, les deux matrices sont singulières alors que
$P_{1} + iP_{2}$ est inversible. Erreur numéro deux : oublier de dire que $\chi$ est un polynôme à coefficients
réels évalué en un complexe — c'est le point technique du raisonnement, et il vaut la peine d'être
explicité. Point de vigilance : l'énoncé « $A$ et $B$ réelles » est essentiel pour scinder l'égalité en parties
réelle et imaginaire.

**Question 25**

**Stratégie.** L'inclusion $kerN \subseteq kerN^{2}$ est toujours vraie; supposer l'égalité fait « stagner » la
suite des noyaux, et la nilpotence force alors $kerN = \mathbb{C}^{n}$, donc $N = 0$. C'est un raisonnement par
contraposée, avec une récurrence.

**Rédaction.** On a toujours $kerN \subseteq kerN^{2}$ : si $Nx = 0$, alors $N^{2}x = N(Nx) = 0$. Supposons par
l'absurde $kerN = kerN^{2}$ et montrons par récurrence sur $k \geq 1$ que $kerN^{k} = kerN$.

Initialisation. $k = 1$ : trivial.
Hérédité. Soit $k \geq 1$ tel que $kerN^{k} = kerN$. L'inclusion $kerN \subseteq kerN^{k+1}$ est claire. Réciproquement, soit $x \in kerN^{k+1}$ : alors $N^{k}(Nx) = N^{k+1}x = 0$, donc $Nx \in kerN^{k} = kerN$ (hypothèse
de récurrence), d'où $N^{2}x = N(Nx) = 0$, c'est-à-dire $x \in kerN^{2} = kerN$ (hypothèse de l'absurde).
Par double inclusion, $kerN^{k+1} = kerN$.
Comme $N$ est nilpotente, il existe $p \geq 1$ tel que $N^{p} = 0$, donc $kerN^{p} = \mathbb{C}^{n}$. La récurrence donne
alors $kerN = kerN^{p} = \mathbb{C}^{n}$, c'est-à-dire $N = 0$ : cela contredit l'hypothèse $N /= 0$.

**Conclusion.** $kerN \subsetneq kerN^{2}$, en particulier $kerN /= kerN^{2}$. $\square$

**Commentaire du correcteur.** Question courte, à ne pas manquer, et dont l'usage est ciblé :
elle sert exclusivement à la question 28, où l'on aura besoin d'un vecteur $x$ tel que $N^{2}x = 0$ mais
$Nx /= 0$. Erreur probable : affirmer sans preuve que la suite des noyaux est « stationnaire dès qu'elle
stagne une fois » — c'est vrai, mais c'est exactement ce qu'il faut démontrer ici. Point de vigilance :
rédiger la récurrence par double inclusion, et ne pas oublier d'utiliser la nilpotence à la toute fin
(sans elle, la conclusion est fausse : pour $N$ inversible, $kerN = kerN^{2} = \{0\}$).

**Question 26**

**Stratégie.** La périodicité de $x \mapsto e^{ix}$ donne immédiatement $exp(2\pi M) = I_{n}$. On transfère ensuite
cette information au spectre en faisant agir $exp(2\pi M)$ sur un vecteur propre de $M$ : l'exponentielle
d'une matrice agit sur un vecteur propre par l'exponentielle de la valeur propre.

**Rédaction.** Calcul de $exp(2\pi M)$. D'après la question 23 appliquée à $x = 2\pi$,

$exp(2\pi M) = \Psi(2\pi) = \varphi\bigl(e^{2i\pi}\bigr) = \varphi(1) = I_{n},$

car $\varphi$ est un morphisme de groupes, donc envoie le neutre $1$ de $\mathbb{U}$ sur le neutre $I_{n}$ de $GL_{n}(\mathbb{R})$.
Spectre. Soit $\lambda \in Sp_{\mathbb{C}}(M)$ et $X \in \mathbb{C}^{n} \backslash \{0\}$ tel que $MX = \lambda X$. Alors $M^{k}X = \lambda^{k}X$ pour tout
$k \in \mathbb{N}$, donc, pour tout $N \in \mathbb{N}$,

$\Bigl(\sum_{k=0}^{N} \frac{(2\pi M)^{k}}{k!}\Bigr)X = \Bigl(\sum_{k=0}^{N} \frac{(2\pi\lambda)^{k}}{k!}\Bigr)X.$

L'application $B \mapsto BX$ étant linéaire sur un espace de dimension finie, donc continue, on peut passer
à la limite quand $N \rightarrow +\infty$ : $exp(2\pi M)X = e_{2\pi\lambda} X.$

O $\lambda b \in$ r $=e\mathbb{Z}xap$: $+(2i\pi bM$ ( $a),b=$ r $Ié^{n}$ el,sd),o $\vert$ n $ec^{2\pi}e^{2 \lambda}\vert^{\pi\lambda}=Xe^{2}=^{\pi a}X=$, $1$ pudison $\bigl($ n $ee^{2\pi}a^{\lambda} -=10\bigr)$, $X$ pu $=$ is $0e^{2}a^{i}v^{\pi b}$ ec $=X1/=$ do $0$ n,nde'o $b$ ù $\in e\mathbb{Z}^{2\pi}.^{\lambda}$ A $=$ in $1$ s.i E $\lambda$ n $=$ éc $ib$ rivaavnect

$exp(2\pi M) = I_{n}$ et $Sp_{\mathbb{C}}(M) \subseteq \{ik, k \in \mathbb{Z}\}.$

$\square$

$Im$

$2i$

$i$
$\mathbb{U}$

$Re$
$0$

$-i$
$Sp_{\mathbb{C}}(M) \subseteq i\mathbb{Z}$
$-2i$ (question 26)

**Figure 8** – Question 26 : les valeurs propres complexes de $M = \Psi^{\prime}(0)$ sont contraintes à l'axe
imaginaire, aux points d'ordonnée entière; les valeurs propres de $\Psi(x) = exp(xM)$ sont alors les
$e^{ikx} \in \mathbb{U}$, en accord avec la question 19.

**Commentaire du correcteur.** Le calcul de $exp(2\pi M)$ tient en une ligne, à condition d'avoir
repéré la $2\pi$-périodicité de $\Psi$ (signalée à la question 20). Erreur probable : utiliser « $Sp(expA) =$
$exp(SpA)$ » — résultat du programme — pour conclure directement, mais dans le mauvais sens :
ce théorème donne que toute valeur propre de $exp(2\pi M)$ est de la forme $e^{2\pi\lambda}$ avec $\lambda \in Sp(M)$, ce
qui suffit ici puisque $exp(2\pi M) = I_{n}$ n'a que la valeur propre $1$; c'est correct, mais il faut alors dire
que $Sp(M) /= \varnothing$ (vrai sur $\mathbb{C}$) et raisonner sur chaque $\lambda$. La voie « vecteur propre » ci-dessus est
plus élémentaire et ne demande rien de plus. Point de vigilance : conclure de $e^{2\pi\lambda} = 1$ que $\lambda \in i\mathbb{Z}$
demande de séparer module et argument.

**Question 27**

**Stratégie.** C'est la décomposition en sous-espaces caractéristiques, au programme de MP : le
polynôme caractéristique de $M$ est scindé sur $\mathbb{C}$, donc $\mathbb{C}^{n}$ est somme directe des sous-espaces caractéristiques, et $M$ y est semblable à une matrice diagonale par blocs, chaque bloc étant triangulaire
à termes diagonaux égaux. Il ne reste qu'à séparer la partie diagonale de la partie strictement triangulaire.

**Rédaction.** Vue comme élément de $\mathcal{M}_{n}(\mathbb{C})$, la matrice $M$ a un polynôme caractéristique scindé
(théorème de d'Alembert–Gauss). Notons $Sp_{\mathbb{C}}(M) = \{\lambda_{1},...,\lambda_{r}\}$ (valeurs propres deux à deux
distinctes) et $m_{1},...,m_{r}$ leurs multiplicités, de sorte que $\chi_{M} = \prod_{j=1}^{r}(X - \lambda_{j})^{m_{j}}$ et $\sum_{j} m_{j} = n$.

sousD-e'aspparècseslecathraécotréèrmisetidqeuedsé $F$ com $=$ po $k$ s $e$ i $r$ t $\bigl($ io $M$ n e$-$ n $\lambda$ so $I$ us-$)e_{m}s_{j}$ p $\bigr)$ a,cdees cdaimraecntésiroisnti $m$ que,se,t $\mathbb{C}s^{n}$ a tersatdsuocmtimone dmiraetcrticeiedleles
affirme que $M$ est semblable d $a^{j}$ ns $\mathcal{M}_{n}\left(\mathbb{C})$ à $u^{j}$ n $e^{n}$ matrice diagonale pa $r^{j}$ blocs

$\left(T_{1}$ . $(0)\right)$
$T = \left($ .. $\right),$
$(0) T_{r}$

où chaque $T_{j} \in \mathcal{M}_{m_{j}}(\mathbb{C})$ est triangulaire supérieure et a tous ses coefficients diagonaux égaux à $\lambda_{j}$.
Écrivons alors $T_{j} = \lambda_{j}I_{m_{j}} + S_{j}$, où $S_{j}$ est triangulaire supérieure stricte, et posons

$\left(\lambda_{1}I_{m1}$ . $(0) \right) \left(S_{1}$ . $(0)\right)$
$D = \left($ .. $\right), N = \left($ .. $\right), T = D + N.$
$(0) \lambda_{r}I_{mr} (0) S_{r}$

— $D$ est diagonale, et $Sp_{\mathbb{C}}(D) = \{\lambda_{1},...,\lambda_{r}\} = Sp_{\mathbb{C}}(M)$ (chaque $m_{j} \geq 1$, donc chaque $\lambda_{j}$ figure
effectivement).
$k k mj$
— $N$ est nilpotente : $N$ est diagonale par blocs de blocs $S_{j}$ , et $S_{j} = 0$ car $S_{j}$ est triangulaire
supérieure stricte de taille $m_{j}$ ; donc $N^{max_{j} m_{j}} = 0$.
— $DN = ND$ : le produit se fait bloc par bloc, et sur le bloc $j$ on a $(\lambda_{j}I_{m_{j}})S_{j} = \lambda_{j}S_{j} = S_{j}(\lambda_{j}I_{m_{j}})$,
car $\lambda_{j}I_{m_{j}}$ est une homothétie.
Ainsi $M$ est semblable dans $\mathcal{M}_{n}(\mathbb{C})$ à $T = D + N$ avec les propriétés voulues. $\square$

**Commentaire du correcteur.** Question de cours, à condition de citer le bon théorème et sa
traduction matricielle : le programme MP mentionne explicitement la « similitude à une matrice
diagonale par blocs, chaque bloc diagonal étant triangulaire et à termes diagonaux égaux ». Erreur
probable : partir d'une simple trigonalisation $M \sim T$ triangulaire et poser $D =$ diagonale de $T$,
$N = T - D$ : alors $N$ est bien nilpotente, mais $D$ et $N$ ne commutent pas en général — c'est
exactement là que se joue la question, et c'est le regroupement par valeur propre qui sauve la
commutation. Point de vigilance : la condition $Sp_{\mathbb{C}}(D) = Sp_{\mathbb{C}}(M)$ n'est pas décorative, elle sert à la
question 28 (les coefficients diagonaux de $D$ sont dans $i\mathbb{Z}$).

**Question 28**

**Stratégie.** On transporte $exp(2\pi M) = I_{n}$ par similitude, puis on utilise que $D$ et $N$ commutent
pour scinder l'exponentielle. La partie diagonale se calcule coefficient par coefficient et vaut $I_{n}$ grâce
à la question 26; il reste $exp(2\pi N) = I_{n}$, ce qui est impossible pour $N /= 0$ d'après la question 25.

**R** $eexx$ **é** $pp$ **d** $\left(22$ **a** $\pi\pi$ **c** $MM$ **tio** $\right)$ **n** $==$**.** $PI$ D $e$,' $x$ ad $p$ p'o $\bigl($ rù $2$ è $\pi$ s $($ l $D$ a q $+$ u $N$ es$)$ t $\bigr)$ io $Pn^{-}2^{1}$ 7(,exilpeoxniesntetie $P$ lle $\in$ de $G$ m $La^{n}$ t $($ r $\mathbb{C}$ ic$)$ etseslelemqbulaeb $M$ les) $=$, et $P$ l $($ a $D$ qu $+$ es $N$ tio$)Pn^{-}2^{1}$ 6.dAonlonres

$n exp\bigl(2\pi(D + N)\bigr) = P^{-1}I_{n}P = I_{n}.$

Comme $2\pi D$ et $2\pi N$ commutent (question 27), $exp(2\pi(D + N)) = exp(2\pi D)exp(2\pi N)$.
appCaratliceunlndenet $e$ à $xpS(p2_{\mathbb{C}}\pi(DD\right)$. $=$ Éc $S$ r $p$ i $v_{\mathbb{C}}$ o $($ n $M$ s $)D\subseteq=i\mathbb{Z}di$ ( $a$ q $g$ u $($ e $\mu$ s $1$ t$,$ io$..$ n$.$ s$,$ 2 $\mu$ 6 $n)$ et; l2e7s) $\mu$: $s\mu s_{s}$ o $=$ nt $ik$ l $e_{s}$ savvaelceu $kr_{s}$ s $\in$ pr $\mathbb{Z}$ o.pLre'esxdpeon $D$ e,ntdioelnlec

d'une matrice diagonale étant diagonale de coefficients les exponentielles,

$exp(2\pi D) = diag\bigl(e^{2\pi\mu1},...,e^{2\pi\mu n}\bigr) = diag\bigl(e^{2i\pi k1},...,e^{2i\pi kn}\bigr) = I_{n},$

puisque $e^{2i\pi k} = 1$ pour tout $k \in \mathbb{Z}$.

Calcul de $exp(2\pi N)$. Il vient alors

$exp(2\pi N) = exp(2\pi D)^{-1} exp\bigl(2\pi(D + N)\bigr) = I_{n}^{-1} I_{n} = I_{n}.$

Nullité de $N$. Supposons par l'absurde $N /= 0$. Comme $N$ est nilpotente et non nulle, la question 25 fournit un vecteur $x \in kerN^{2}$ tel que $x \in/ kerN$, c'est-à-dire

$N^{2}x = 0$ et $Nx /= 0.$

Pour $k \geq 2$, $N^{k}x = N^{k-2}(N^{2}x) = 0$, donc la série définissant $exp(2\pi N)x$ se réduit à ses deux
premiers termes :
$exp(2\pi N)x = \sum_{k\geq0} \frac{(2\pi)^{k}}{k!}N^{k}x = x + 2\pi Nx.$

Or $exp(2\pi N) = I_{n}$, donc $x = x + 2\pi Nx$, d'où $Nx = 0$ : contradiction.

**Conclusion.** $exp(2\pi D) = I_{n}$, $exp(2\pi N) = I_{n}$ et $N = 0$ . En particulier, $M$ est semblable dans
$\mathcal{M}_{n}(\mathbb{C})$ à la matrice diagonale $D$ : $M$ est diagonalisable sur $\mathbb{C}$, de spectre inclus dans $i\mathbb{Z}$. $\square$

**C** q $N$ u **o**$)$ e$)$ **m** st $=$ i **m** on $e$ **e** $x$ **n** 2 $p$ **t** 5 $($ **a** $2$ a **i** $\pi$ **r** é $D$ **e** té$)$ **d** $e$ t **u** $x$ ra $p$ i **c** $($ t $2$ **o** é $\pi$ e **r**, **r** $N$ **e** la$)$ **ct** cs **e** oa **u** nnc **r** sl**.** umsieLon'nteintoocnhmnaebîrneeleamnceqonumtam2t5ruet $\rightarrow$ laitgino2en8s.—eEstrcrl'eeeusfirtlpl'qrhouybepaobltelhesèu:sejéectirniadreist $e$ pe $x$ ne $p$ nd $($ su $2$ a $\pi$ b:l $($ es $D$ idl $+$ ua

$2$ th $\pi$ é $N$ or $\bigl($ è $I$ me $+$, e $\pi$ t $N$ ell $+$ e a $\cdot\cdot$ é $\cdot$ t $\bigr)$ é osoùiglenesuesceomndenftacptreéuprareéset àinlvaeqrsuiebslteio(nso2m7m. Aeudtere $I$ voeiet pdo'ussnieblme a: t $e$ r $x$ ic $p$ e $(2$ n $\pi$ il $N$ po$)$ t$-$ en $I_{n}$ te $=$),
$n n$
d'où $N = 0$; c'est correct, mais plus long à justifier. Point de vigilance : ne pas oublier de conclure
explicitement que $M$ est diagonalisable sur $\mathbb{C}$, car c'est ce fait, et non $N = 0$, qui sert à la question 29.

**Question 29**

**Stratégie.** La question 28 donne : $M$ est diagonalisable sur $\mathbb{C}$ et son spectre est formé de $0$ et
dréeelplea.irOesncfaobnrjuiqguueéeaslo $\pm$ rs $ik$ un(e $k$ m $\in$ at $\mathbb{Z}r^{\ast}$ ic)e, lreéselmleu $R$ lt,ipdliiacgitoénsaéletapnatrébglaolcess $\bigl(d_{k}0$ an$-_{0}$ s $k \bigr)$ c,haayqaunetpeaxiarcetepmuiesnqtulee $M$ mêmeset

spectre avec les mêmes multiplicités et diagonalisable sur $\mathbb{C}$ : elle est donc semblable à $M$ sur $\mathbb{C}$, donc
sur $\mathbb{R}$ par la question 24. Il ne reste qu'à exponentier, et l'exponentielle de ces blocs est précisément
$R_{\theta}$.

**Rédaction.** Étape 1 : structure du spectre. D'après la question 28, $M$ est diagonalisable dans
$\mathcal{M}_{n}(\mathbb{C})$, et $Sp_{\mathbb{C}}(M) \subseteq i\mathbb{Z}$ (question 26). Comme $M$ est à coefficients réels, $\chi_{M} \in \mathbb{R}[X]$, donc ses
racines complexes non réelles sont conjuguées deux à deux et $\lambda$ et $\bar{\lambda}$ ont la même multiplicité. La seule
valeur propre réelle possible est $0$ (l'axe $i\mathbb{Z}$ ne rencontre $\mathbb{R}$ qu'en $0$); notons $m_{0} \geq 0$ sa multiplicité

(éventuellement nulle). Les autres valeurs propres se regroupent en paires $\{ik,-ik\}$ avec $k \in \mathbb{Z}$,
$k > 0$, de multiplicités égales. En listant avec multiplicité les valeurs propres de partie imaginaire
strictement positive, on obtient des entiers $k_{1},...,k_{p} \in \mathbb{Z} \backslash \{0\}$ (tous $> 0$) tels que

$Sp_{\mathbb{C}}(M)$ compté avec multiplicités $= \bigl(ik_{1},-ik_{1},...,ik_{p},-ik_{p},0\{,.\}.\{.,0\}\bigr), 2p + m_{0} = n.$

$m0$

Étape 2 : un modèle réel. Pour $k \in \mathbb{Z} \backslash \{0\}$, posons $A_{k} = \bigl(k0 -0k\bigr) \in \mathcal{M}_{2}(\mathbb{R})$, de polynôme

caractéristique $X^{2} + k^{2}$, donc de valeurs propres $ik$ et $-ik$, distinctes : $A_{k}$ est diagonalisable sur $\mathbb{C}$.
Posons

$\left(A_{k1} \right)$
$\left($ ... $\right)$

$R = \left( A_{kp} 0 \right) \in \mathcal{M}_{n}(\mathbb{R})$ (blocs $A_{k1},...,A_{kp}$ puis $m_{0}$ zéros).

$\left($ ... $\right)$

Étant diagonale par blocs de blocs diagonalisables sur $\mathbb{C}$, $R$ est diagonalisable sur $\mathbb{C}$ (on diagonalise
chaque bloc), et son spectre compté avec multiplicités est exactement celui de $M$. Deux matrices
diagonalisables de même spectre avec mêmes multiplicités sont semblables à une même matrice
diagonale, donc semblables entre elles : $M$ et $R$ sont semblables dans $\mathcal{M}_{n}(\mathbb{C})$. Comme $M$ et $R$ sont
toutes deux réelles, la question 24 donne l'existence de $Q \in GL_{n}(\mathbb{R})$ telle que

$M = QRQ^{-1}.$

Étape 3 : exponentiation. Pour tout $x \in \mathbb{R}$, $xM = Q(xR)Q^{-1}$, donc $exp(xM) = Qexp(xR)Q^{-1}$.
L'exponentielle d'une matrice diagonale par blocs est diagonale par blocs, de blocs les exponentielles
(chaque somme partielle l'est, et on passe à la limite coefficient par coefficient) :

$exp(xR) = diag\bigl(exp(xA_{k1}),...,exp(xA_{kp}),e^{0},...,e^{0}\bigr).$

Or $A_{k} = kA_{1}$ avec $A_{1} = \bigl(01 -01\bigr)$ et $A_{1}^{2} = -I_{2}$ ; en séparant les termes pairs et impairs de la série

exponentielle (absolument convergente, donc sommable par paquets),

$exp(\theta A_{1}) = \sum_{m\geq0} \frac{\theta^{2m}}{(2m)!}A_{1}^{2m} + \sum_{m\geq0} \frac{\theta^{2m+1}}{(2m + 1)!}A_{1}^{2m+1} = cos(\theta)I_{2} + sin(\theta)A_{1} = \bigl(csoins\theta\theta -cosisn\theta\theta\bigr) = R_{\theta}.$

tDioonnc23 $e$) $xp$: $(xA_{k_{j}}) = exp\bigl((xk_{j})A_{1}\bigr) = R_{xk_{j}}$. En reportant, et en utilisant $\Psi(x) = exp(xM)$ (ques-

$\left(R_{xk1} \right)$
$\forall x \in \mathbb{R}, \Psi(x) = Q\left(\left($ (.0..) $R_{xkp}$ (0 $1$) $\right)\right)Q^{-1}, Q \in GLn(\mathbb{R}), kj \in \mathbb{Z} \backslash \{0\}.$

$\left($ ... $\right)$

$\square$

$R_{xk1}$
## $2_{p} l_{ignes} (0)$

$R_{xk2}$

$1$
$1$
$n - 2p$ lignes
## $(0) 1$

$1$

**Figure 9** – Question 29 : forme normale réelle de $\Psi(x)$ — des blocs de rotation $2 \times 2$ tournant à
des vitesses angulaires entières $k_{j}$, complétés par des $1$; le tout conjugué par une matrice réelle fixe
$Q$.

**Commentaire du correcteur.** Question de synthèse, la plus longue de l'épreuve : elle récompense
la lecture d'ensemble. Le point de méthode à retenir est de deviner la forme du résultat (elle est
donnée par l'énoncé!) puis de démontrer la similitude avec ce modèle, plutôt que de construire à
la main une base réelle adaptée. Une copie qui préfère la construction explicite peut le faire : si
$Z = U + iV$ ( $U,V$ réels) est un vecteur propre de $M$ pour $ik$ avec $k > 0$, alors $MU = -kV$ et
$MV = kU$, donc $Vect_{\mathbb{R}}(V,U)$ est stable et la matrice de $M$ dans $(V,U)$ est $A_{k}$ ; il faut alors prouver
la liberté de la famille réelle obtenue, ce qui est plus technique. Erreurs probables : (i) oublier que les
multiplicités de $ik$ et $-ik$ sont égales, ce qui est la condition d'existence même du modèle réel; (ii)
oublier le cas de la valeur propre $0$, qui fournit les coefficients $1$ de la forme finale; (iii) invoquer la
question 24 sans vérifier que les deux matrices comparées sont réelles. Point de vigilance : le calcul
$exp(\theta A_{1}) = R_{\theta}$ doit être fait, pas asséné.

**Question 30**

**Stratégie.** La réciproque est un calcul direct : les blocs se multiplient indépendamment, et $R_{\theta}R_{\theta}\prime =$
$R_{\theta+\theta}\prime$ par les formules d'addition. Il faut aussi vérifier que $\Psi$ est bien à valeurs dans $GL_{n}(\mathbb{R})$, ce qui
découle du calcul du déterminant.

**Rédaction.** Soient $Q \in GL_{n}(\mathbb{R})$, $p \in \mathbb{N}$ et $k_{1},...,k_{p} \in \mathbb{Z} \backslash \{0\}$. Notons, pour $x \in \mathbb{R}$,

$\Delta(x) = diag\bigl(R_{xk1},...,R_{xkp},1,...,1\bigr) \in \mathcal{M}_{n}(\mathbb{R}), \Psi(x) = Q\Delta(x)Q^{-1}.$

(a) $\Psi$ est à valeurs dans $GL_{n}(\mathbb{R})$. Les coefficients de $\Delta(x)$ sont réels, et $Q$ est réelle, donc
$\Psi(x) \in \mathcal{M}_{n}(\mathbb{R})$. Le déterminant d'une matrice diagonale par blocs est le produit des déterminants
des blocs :
$det\Delta(x) = \prod_{j=1}^{p}det\bigl(R_{xk_{j}}\bigr) \times 1^{n-2p} = 1,$

car $detR_{\theta} = cos^{2} \theta + sin^{2} \theta = 1$ (question 2). Donc $det\Psi(x) = det(Q)det(\Delta(x))det(Q)^{-1} = 1 /= 0$
et $\Psi(x) \in GL_{n}(\mathbb{R})$ — et même $\Psi(x) \in SL_{n}(\mathbb{R})$, conformément à la question 18.

(b) $\Psi$ est un morphisme. Pour $\theta,\theta^{\prime} \in \mathbb{R}$, les formules d'addition donnent

$R_{\theta}R_{\theta^{\prime}} = \bigl(csoins\theta\theta -cosisn\theta\theta\bigr)\bigl(csoins\theta\theta_{\prime}^{\prime} -cosisn\theta\theta_{\prime}^{\prime}\bigr)$

$= \bigl(csions\theta\theta ccooss\theta\theta_{\prime}^{\prime}+-csoins\theta\theta ssiinn\theta\theta_{\prime}^{\prime} -(ccooss\theta\theta csoisn\theta\theta_{\prime}^{\prime}-+ssiinn\theta\theta scinos\theta\theta_{\prime}^{\prime})\bigr)$

$= \bigl(csoins\left(\theta\theta ++\theta\theta_{\prime}^{\prime}\right) -cosisn(\theta(\theta++\theta\theta_{\prime})^{\prime})\bigr) = R_{\theta+\theta^{\prime}}.$

Le produit de deux matrices diagonales par blocs de même découpage se fait bloc par bloc, donc
pour tous $x,y \in \mathbb{R}$ :

$\Delta(x)\Delta(y) = diag\bigl(\bigl(R_{xk1}R_{yk1},...,R_{xkp}R_{ykp},1,...,\bigr)1\bigr)$
$= diag R_{(x+y)k1},...,R_{(x+y)kp},1,...,1 = \Delta(x + y),$

en utilisant $xk_{j} + yk_{j} = (x + y)k_{j}$. Par conséquent

$\Psi(x)\Psi(y) = Q\Delta(x)Q^{-1} Q\Delta(y)Q^{-1} = Q\Delta(x)\Delta(y)Q^{-1} = Q\Delta(x + y)Q^{-1} = \Psi(x + y).$

Ainsi $\Psi$ est une application de $\mathbb{R}$ dans $GL_{n}(\mathbb{R})$ vérifiant $\Psi(x + y) = \Psi(x)\Psi(y)$ : c'est un morphisme
de groupes de $(\mathbb{R},+)$ dans $(GL_{n}(\mathbb{R}),\times)$. $\square$

**Remarque.** Le morphisme $\Psi$ ainsi construit est de plus continu et $2\pi$-périodique, car les $k_{j}$
sont entiers : $\Delta(x + 2\pi) = \Delta(x)$. On peut donc définir sans ambiguïté $\varphi(e^{ix}) = \Psi(x)$, ce qui
f $Q$ toiou $d$ nr $i$ n $a$ ci $g$ ot $($ m $R$ upnlèmt$,$ e$.$ o$.$ ra$.$ pn$,$ hn $R$ iosnmceé$,$ e $1$ c$,$ o:$.$ n$.$ let$.$ is$,$ n $1$ um$)Q$ o $\varphi r_{-}p_{1}:$ h,i $\mathbb{U}$ samve $\rightarrow$ ecs $Q$ c $G$ on $\in Lt^{n}$ in $G(\mathbb{R}$ u $L$ s$)$.d $($ A $\mathbb{R}$ ev$)\mathbb{U}$ eectdlaa $k$ ns$,$ q$.$ u $G.$ e$.L$ s$,t_{n}k$ io $($ n $\mathbb{R}\in)$ 29s $\mathbb{Z}$ o,n $\backslash$ otn $\{$ e $0$ xo $\}$ ab.ctCtiee'mnetsetnlabtilecenlsas $Oes^{i}i^{x}$ fi $($ c $\mathbb{R}\mapsto$ a$)$-

$xk_{1} xkp n 1 p n$
qui est au bout du chemin : quitte à changer $Q$, la matrice centrale est orthogonale, et le problème
retrouve son titre.

**Commentaire du correcteur.** Dernière question, courte et sûre : il ne faut surtout pas la sacrifier
faute de temps. Deux exigences : vérifier que $\Psi(x)$ est bien inversible (l'énoncé dit « morphisme de
$(\mathbb{R},+)$ dans $(GL_{n}(\mathbb{R}),\times)$ », l'espace d'arrivée fait partie de l'énoncé à démontrer) et calculer $R_{\theta}R_{\theta}\prime$
plutôt que de l'affirmer. Erreur probable : oublier la conjugaison par $Q$ dans le calcul du produit, ou
croire qu'elle pose problème — elle disparaît par télescopage $Q^{-1}Q = I_{n}$. Point de vigilance : c'est
ici que l'intégrité entière des $k_{j}$ prend son sens; sans elle, $\Psi$ resterait un morphisme de $(\mathbb{R},+)$ mais
ne descendrait plus en un morphisme de $\mathbb{U}$.
