# Corrigé — Épreuve de Méthodes de calcul et raisonnement

Banque « Agro-Véto », concours d'admission 2026 — filière TB

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le niveau attendu en filière TB et sur les pièges intrinsèques
de la question, jamais sur une statistique, une moyenne ou une remarque de jury. Aucun chiffre de
réussite n'est avancé, aucune formule du type « le jury observe que...» n'est employée.

**Thème et fil directeur.** L'énoncé annonce lui-même sa structure : « trois exercices totalement
indépendants », pour deux heures d'épreuve. Il n'y a donc pas de fil narratif unique mais trois blocs
autonomes qui balaient les trois piliers du programme de la filière.
$\bigl(-3 -4\bigr)$
— L' **exercice d'algèbre** part d'une matrice $A =$ de taille $2\times2$, la diagonalise à la main
$2 3$
(valeurs propres $-1$ et $1$, vecteurs propres imposés par l'énoncé sous une forme normalisée), puis
réinvestit cette diagonalisation pour résoudre une équation matricielle linéaire $AX + XA = B$
d'inconnue $X \in \mathcal{M}_{2}(\mathbb{R})$. Le mécanisme est le classique « changement de base pour simplifier
» : on conjugue l'équation par $P$, elle devient $DY + Y D = C$ avec $D$ diagonale, et le système
se découple entièrement coefficient par coefficient. La chute (question 6) est un exemple où
l'équation n'a aucune solution : l'exercice est donc construit pour opposer un cas compatible et
un cas incompatible, et il faut comprendre pourquoi avant de rédiger.
— L' **exercice d'analyse** est une étude de suite d'intégrales $I_{n} = \int_{0}^{1} x^{n}e^{x} dx$, exercice de facture très
classique dont toutes les étapes canoniques sont présentes et guidées : calcul des deux premiers
termes, signe, monotonie, majoration, convergence par encadrement, relation de récurrence par
intégration par parties, puis équivalent. Chaque question prépare littéralement la suivante; sauter
un maillon rend le suivant inaccessible.
— L' **exercice de probabilités** est une urne à $N$ boules dont une seule rouge, avec deux régimes de
tirage. La partie 1 ( $N = 3$, tirages sans remise) fabrique une loi uniforme sur $\{1,2,3\}$ — résultat
élégant et un peu contre-intuitif. La partie 2 ( $N$ quelconque, tirages avec remise) demande la loi
du temps d'attente $Y$ du premier « changement de couleur », c'est-à-dire du premier instant où
l'on a vu au moins une rouge et au moins une verte : c'est une somme de deux lois géométriques
décalées, et la réponse s'obtient par un dénombrement de deux scénarios symétriques.

**Carte stratégique.** Sans rapport de jury disponible, l'ordre conseillé se déduit de la structure de
l'énoncé et de la durée (2 heures pour trois exercices, soit environ 40 minutes chacun) :
— Les trois exercices sont réellement indépendants : rien de l'algèbre ne sert en analyse ni en
probabilités. On peut donc commencer par celui où l'on se sent le plus sûr. Le plus rentable au
démarrage est l'exercice d'analyse : ses questions 1, 2 et 3 sont immédiates et posent le pied à
l'étrier.
— À l'intérieur de l'exercice d'algèbre, les questions 1 à 3 forment un bloc court et sans risque
(calculs $2 \times 2$); toute la valeur ajoutée est concentrée sur les questions 4 à 6. La question 4 est
le verrou : c'est elle qui légitime tout le reste, et elle est courte à rédiger si l'on écrit proprement
$D = P^{-1}AP$. Ne pas la traiter interdit de rédiger correctement 5 et 6, même si les calculs de
5(b) sont faisables « à l'aveugle ».
— À l'intérieur de l'exercice d'analyse, les questions 3, 4 et 5 sont peu coûteuses (inégalités élémentaires) et rapportent beaucoup; la question 6(c) est la plus subtile (passage d'une récurrence à

un équivalent) et se traite en dernier.
— À l'intérieur de l'exercice de probabilités, la partie 1 est entièrement guidée (questions 1 à 3 sans
justification ou presque) et la question 4 n'est qu'une réécriture des trois précédentes. La question
2(b) de la partie 2 est la plus coûteuse de tout le sujet : c'est la seule qui exige de généraliser un
schéma observé sur un cas particulier, et elle se prépare obligatoirement au brouillon.
— Questions les plus coûteuses, par ordre décroissant : partie 2 question 2(b) des probabilités,
question 5(c) de l'algèbre (le produit $PY P^{-1}$ avec deux paramètres), question 6(c) de l'analyse,
question 6 de l'algèbre (dont la justification de la non-existence doit être rédigée, pas seulement
constatée).
## Exercice d'Algèbre

On travaille avec
$\bigl(-3 -4\bigr)$
$A = \in \mathcal{M}_{2}(\mathbb{R}).$
$2 3$

On notera $\chi_{A}$ son polynôme caractéristique. Deux quantités serviront en permanence : $tr(A) =$
$-3 + 3 = 0$ et $det(A) = (-3) \times 3 - (-4) \times 2 = -9 + 8 = -1$.

**Question 1**

**Stratégie.** L'énoncé dit « montrer que les valeurs propres sont $-1$ et $1$ » : il suffit donc de
calculer le polynôme caractéristique et de le factoriser. Pour une matrice $2 \times 2$, la formule $\chi_{A}(\lambda) =$
$\lambda^{2} - tr(A)\lambda + det(A)$ évite tout développement de déterminant.
**Rédaction.** Pour $\lambda \in \mathbb{R}$,
$\bigl(-3 - \lambda -4 \bigr)$
$A - \lambda I_{2} = ,$
$2 3 - \lambda$

donc

$det(A - \lambda I_{2}) = (-3 - \lambda)(3 - \lambda) - (-4) \times 2 = \lambda^{2} - 9 + 8 = \lambda^{2} - 1 = (\lambda - 1)(\lambda + 1).$

Le réel $\lambda$ est valeur propre de $A$ si et seulement si $A - \lambda I_{2}$ n'est pas inversible, c'est-à-dire si et
seulement si $det(A - \lambda I_{2}) = 0$, donc si et seulement si $\lambda \in \{-1,1\}$.

$\chi_{A}(\lambda) = \lambda^{2} - 1$ et $Sp(A) = \{-1, 1\}$

$\square$

**Commentaire du correcteur.** Trois écueils. Le premier est le signe : en développant $(-3 -$
$\lambda)(3 - \lambda)$ on obtient $-9 + 3\lambda - 3\lambda + \lambda^{2} = \lambda^{2} - 9$, et une erreur de signe sur le terme croisé donne
un polynôme du premier degré résiduel — or ici la trace est nulle, donc le coefficient de $\lambda$ doit
disparaître; c'est une vérification gratuite. Le deuxième est logique : « montrer que $-1$ et $1$ sont
valeurs propres » peut se faire en vérifiant $det(A + I_{2}) = 0$ et $det(A - I_{2}) = 0$, mais cela ne montre
pas qu'il n'y en a pas d'autres ; la formulation « les valeurs propres de $A$ sont $-1$ et $1$ » réclame
l'ensemble complet, donc la factorisation. Le troisième est rédactionnel : il faut énoncer l'équivalence
« $\lambda$ valeur propre $\Leftarrow\Rightarrow A - \lambda I_{2}$ non inversible $\Leftarrow\Rightarrow det(A - \lambda I_{2}) = 0$ » et ne pas se contenter
d'écrire « $det = 0$ donc $\lambda = \pm1$ ».

**Question 2 (a)**

**Stratégie.** Vérifier qu'un vecteur est propre ne demande aucune résolution de système : on
calcule $AU$ et on regarde si le résultat est colinéaire à $U$.

$\bigl(-1\bigr)$
**Rédaction.** Avec $U =$ ,
$1$

$\bigl(-3 -4\bigr)\bigl(-1\bigr) \bigl((-3) \times \left(-1\right) + (-4) \times 1\bigr) \bigl( 3 - 4 \bigr) \bigl(-1\bigr)$
$AU = = = = = U.$
$2 3 1 2 \times -1 + 3 \times 1 -2 + 3 1$

Comme $U /= 0$ et $AU = 1 \cdot U$, le vecteur $U$ est un vecteur propre de $A$ associé à la valeur propre $1$.

$AU = U, U$ vecteur propre associé à la valeur propre $\lambda = 1$

$\square$

**Commentaire du correcteur.** La seule faute possible ici est d'oublier de préciser $U /= 0$ :
par convention un vecteur propre est **non nul**, et $A \cdot 0 = \lambda \cdot 0$ pour tout $\lambda$. La mention coûte une
demi-ligne et ferme la définition. On note aussi que la valeur propre $1$ signifie que $U$ est un point fixe
de l'application linéaire canoniquement associée à $A$ : la droite $\mathbb{R}U$ est invariante **point par point**, ce
qui sera utile pour l'interprétation géométrique (figure 1).

**Question 2 (b)**

**Stratégie.** L'énoncé dispense de justification, mais il faut tout de même trouver le bon $m$ : on
écrit $AV = -V$ et on identifie une seule coordonnée, la seconde servant de contrôle.
$\bigl(m\bigr)$
**Rédaction.** On cherche $m \in \mathbb{R}$ tel que $V =$ vérifie $AV = -V$ . Or
$1$

$\bigl(-3m - 4\bigr) \bigl(-m\bigr)$
$AV = , -V = .$
$2m + 3 -1$

La première ligne donne $-3m - 4 = -m$, soit $-2m = 4$, soit $m = -2$; la seconde ligne fournit la
vérification $2 \times (-2) + 3 = -1$, qui est bien $-1$. Donc

$\bigl(-2\bigr)$
$m = -2, V =$ vecteur propre associé à $\lambda = -1$
$1$

$\square$

**Commentaire du correcteur.** Deux réflexes distinguent une bonne copie. D'abord, même
lorsque « aucune justification n'est demandée », écrire la vérification sur la seconde ligne coûte une
demi-ligne et protège d'une erreur de signe. Ensuite, on peut trouver $m$ sans calcul : le sous-espace
$\bigl(-2 -4\bigr)$
propre associé à $-1$ est $ker(A + I_{2})$ avec $A + I_{2} =$ , matrice de rang $1$ dont le noyau
$2 4$
$\bigl(-2\bigr)$
est l'ensemble des $(x,y)$ tels que $x + 2y = 0$, donc engendré par . Le piège serait de proposer
$1$
$m = 2$ (colinéaire à $(1,-1)$, qui n'annule pas $x + 2y$) ou de confondre les deux valeurs propres : $U$
va avec $+1$, $V$ avec $-1$, et l'énoncé ordonnera plus loin les colonnes de $P$ selon $D$ croissante, ce qui
échange l'ordre naturel.

$y$
$E_{1} = \mathbb{R}U$
$E_{-1} = \mathbb{R}V$

$AW V U$
$W$

$x$

$AV = -V$

**Figure 1** – Les deux droites propres de $A$. Sur $E_{1} = \mathbb{R}U$ l'application est l'identité (chaque vecteur
est fixe); sur $E_{-1} = \mathbb{R}V$ elle est la symétrie centrale ( $V \mapsto -V$ ). Un vecteur quelconque $W$ se
décompose sur ces deux droites, et $AW$ s'obtient en changeant le signe de la seule composante
rouge : $A$ est la symétrie par rapport à $E_{1}$ parallèlement à $E_{-1}$, ce que confirme $A^{2} = I_{2}$ (car
$\chi_{A}(\lambda) = \lambda^{2} - 1$).

**Question 3 (a)**

**Stratégie.** Deux contraintes de normalisation sont imposées par l'énoncé : les coefficients diagonaux de $D$ dans l'ordre croissant, et les coefficients de la deuxième ligne de $P$ égaux à $1$. La seconde
contrainte est déjà satisfaite par $U$ et $V$ tels que l'énoncé les a écrits; la première impose de placer
$V$ (associé à $-1$) en première colonne.
**Rédaction.** Les valeurs propres $-1$ et $1$ de $A$ sont réelles et distinctes, et $A$ est de taille $2 \times 2$ :
$A$ possède donc $2$ valeurs propres distinctes en dimension $2$, elle est diagonalisable dans $\mathcal{M}_{2}(\mathbb{R})$. Une
matrice de passage se construit en mettant en colonnes une base de vecteurs propres, dans l'ordre
où l'on veut voir apparaître les valeurs propres sur la diagonale de $D$.
$\bigl(-1 0\bigr)$
L'ordre croissant impose $D =$ , donc la première colonne de $P$ doit être un vecteur
$0 1$
$\bigl(-2\bigr) \bigl(-1\bigr)$
propre pour $-1$ et la seconde un vecteur propre pour $1$. Avec $V =$ et $U =$ , les
$1 1$
coefficients de la deuxième ligne sont bien tous deux égaux à $1$. On pose donc

$\bigl(-2 -1\bigr) \bigl(-1 0\bigr)$
$P = , D = .$
$1 1 0 1$

Cette matrice $P$ est inversible car $det(P) = (-2) \times 1 - (-1) \times 1 = -2 + 1 = -1 /= 0$ (ce qui redit
simplement que $(V,U)$ est une base de $\mathbb{R}^{2}$). Vérification directe :

$\bigl(-2 -1\bigr)\bigl(-1 0\bigr) \bigl( 2 -1\bigr)$
$PD = = ,$
$1 1 0 1 -1 1$

et l'on vérifiera à la question suivante que $(PD)P^{-1} = A$.

$\bigl(-2 -1\bigr) \bigl(-1 0\bigr) -_{1}$
$P = , D = , A = PDP$
$1 1 0 1$

$\square$

**Commentaire du correcteur.** C'est la question où l'on perd des points sans s'en apercevoir.
$\bigl(-1 -2\bigr)$
L'énoncé impose deux normalisations, et une copie qui écrit $P =$ avec $D = diag(1,-1)$
$1 1$
répond à une autre question : l'ordre croissant n'est pas respecté. L'erreur la plus fréquente est

l'inversion du rôle des colonnes : la $i$-ième colonne de $P$ doit être un vecteur propre associé au $i$-ième
coefficient diagonal de $D$, pas l'inverse. Un contrôle imparable, qui tient en une ligne : $AP$ et $PD$
$\bigl((-3)\left(-2\right) + (-4)(1) (-3)\left(-1\right) + (-4)(1)\bigr) \bigl( 2 -1\bigr)$
doivent coïncider, $AP = = = PD$. Enfin,
$2 -2 + 3(1) 2 -1 + 3(1) -1 1$
justifier la diagonalisabilité par « $2$ valeurs propres distinctes en dimension $2$ » est plus rapide et
plus sûr que de calculer les dimensions des sous-espaces propres.

**Question 3 (b)**

$\bigl(a b\bigr)^{-1} \bigl( d -b\bigr)$
**Stratégie.** Pour une matrice $2 \times 2$, la formule $= \frac{1}{ad-bc}$ est immédiate; le
$c d -c a$
calcul est d'autant plus court que $det(P) = -1$.
**Rédaction.** On a $det(P) = -1$, donc

$-_{1} \bigl( 1 1 \bigr) \bigl(-1 -1\bigr)$
$P = \frac{1}{-1} = .$
$-1 -2 1 2$

Vérification :

$-_{1} \bigl(-2 -1\bigr)\bigl(-1 -1\bigr) \bigl( 2 - 1 2 - 2 \bigr) \bigl(1 0\bigr)$
$PP = = = = I_{2}.$
$1 1 1 2 -1 + 1 -1 + 2 0 1$

On en profite pour confirmer la question précédente :

$-_{1} \bigl( 2 -1\bigr)\bigl(-1 -1\bigr) \bigl(-2 - 1 -2 - 2\bigr) \bigl(-3 -4\bigr)$
$PDP = = = = A.$
$-1 1 1 2 1 + 1 1 + 2 2 3$

$-_{1} \bigl(-1 -1\bigr)$
$P =$
$1 2$

$\square$

**Commentaire du correcteur.** La formule de l'inverse $2 \times 2$ échange $a$ et $d$ et change le signe
$\bigl( a -b\bigr)$
de $b$ et $c$ : oublier l'échange (écrire $\frac{1}{ad-bc}$ ) est l'erreur la plus courante. Le déterminant
$-c d$
valant $-1$, le facteur $1/det$ change tous les signes d'un coup, ce qui double le risque. La vérification
$PP^{-1} = I_{2}$ est ici obligatoire au sens pratique : $P^{-1}$ sera utilisée dans les questions 5 et 6, et une
erreur de signe à cet endroit invalide silencieusement tout le reste de l'exercice.

**Mise en place pour la suite.** On étudie désormais l'équation, d'inconnue $X \in \mathcal{M}_{2}(\mathbb{R})$,

$AX + XA = B,$ (E)

où $B \in \mathcal{M}_{2}(\mathbb{R})$ est donnée. Il est utile de nommer l'application

$\Phi_{A} : \mathcal{M}_{2}(\mathbb{R}) -\rightarrow \mathcal{M}_{2}(\mathbb{R}), X \mapstochar-\rightarrow AX + XA.$

Elle est linéaire : pour $X_{1},X_{2} \in \mathcal{M}_{2}(\mathbb{R})$ et $\lambda \in \mathbb{R}$, $\Phi_{A}(\lambda X_{1} +X_{2}) = A(\lambda X_{1} +X_{2})+(\lambda X_{1} +X_{2})A =$
$\lambda\Phi_{A}(X_{1})+\Phi_{A}(X_{2})$. Résoudre (E) revient donc à résoudre une équation linéaire dans l'espace vectoriel
$\mathcal{M}_{2}(\mathbb{R})$, de dimension $4$ : l'ensemble des solutions est soit vide, soit un sous-espace affine dirigé par
$ker\Phi_{A}$.

**Question 4**

**Stratégie.** Tout repose sur une seule identité : $A = PDP^{-1}$, donc $D = P^{-1}AP$. On part de
$AX +XA = B$, on conjugue par $P$ (c'est-à-dire on multiplie à gauche par $P^{-1}$ et à droite par $P$) et

on insère $PP^{-1} = I_{2}$ aux bons endroits. Il faut soigner le sens « $\Leftarrow=$ » ou justifier que chaque étape
est une équivalence, ce qui est le cas puisque $P$ est inversible.
**Rédaction.** Posons $Y = P^{-1}XP$ et $C = P^{-1}BP$. Comme $P$ est inversible, on a réciproquement
$X = PY P^{-1}$ et $B = PCP^{-1}$ : l'application $M \mapsto P^{-1}MP$ est une bijection de $\mathcal{M}_{2}(\mathbb{R})$ sur lui-même
(de réciproque $M \mapsto PMP^{-1}$).
$\bullet$ Sens direct. Supposons $AX + XA = B$. En multipliant à gauche par $P^{-1}$ et à droite par $P$ :

$P^{-1}(AX + XA)P = P^{-1}BP = C.$

Le membre de gauche se développe par distributivité :

$P^{-1}AXP + P^{-1}XAP = P^{-1}A P\{ P\}\{^{-}\}^{1} XP + P^{-1}X \{PP\}\{^{-}\}^{1} AP$

$=I2 =I2$
$= (P^{-1}AP)(P^{-1}XP) + (P^{-1}XP)(P^{-1}AP).$

Or $P^{-1}AP = P^{-1}(PDP^{-1})P = (P^{-1}P)D(P^{-1}P) = D$, et $P^{-1}XP = Y$ par définition. Donc
$DY + Y D = C$.
$\bullet$ Sens réciproque. Supposons $DY + Y D = C$. En multipliant à gauche par $P$ et à droite par
$P^{-1}$ :
$P(DY + Y D)P^{-1} = PCP^{-1} = B.$

Le membre de gauche vaut, par le même jeu d'insertions,

$PDY P^{-1} + PY DP^{-1} = (PDP^{-1})(PY P^{-1}) + (PY P^{-1})(PDP^{-1}) = AX + XA,$

puisque $PDP^{-1} = A$ et $PY P^{-1} = X$. Donc $AX + XA = B$.

Les deux implications donnent l'équivalence :

$AX + XA = B \Leftarrow\Rightarrow DY + Y D = C$ avec $Y = P^{-1}XP, C = P^{-1}BP$

$\square$

$\Phi_{A} : M \mapsto AM + MA$
$X B = AX + XA$

$-_{1}$ **le diagramme commute** $-_{1}$
$M \mapsto P MP$ **car** $D = P-1AP M \mapsto P MP$

$Y = P^{-1}XP C = P^{-1}BP$
$\Phi_{D} : M \mapsto DM + MD$

**Figure 2** – Le changement de variable de la question 4. Les deux flèches verticales sont des bijections
(conjugaison par $P$ inversible) : résoudre en haut ou résoudre en bas, c'est exactement le même
problème, mais en bas la matrice est diagonale.

**Commentaire du correcteur.** C'est la question centrale de l'exercice, et la non-commutativité
du produit matriciel y tend deux pièges. Premier piège : écrire $P^{-1}AXP = (P^{-1}AP)(P^{-1}XP)$ sans
justifier l'insertion de $PP^{-1}$ ; l'égalité est vraie mais elle n'est pas une simplification automatique,
elle repose sur l'associativité et sur $PP^{-1} = I_{2}$, et il faut l'écrire. Deuxième piège : conjuguer d'un
seul côté (multiplier seulement par $P^{-1}$ à gauche); on n'obtient alors rien d'exploitable. Sur la forme,
l'énoncé demande une équivalence : soit on rédige les deux implications comme ci-dessus, soit on
écrit une chaîne d'équivalences en justifiant que chaque étape est réversible parce que $P$ est inversible
— la seconde option est plus courte mais il faut alors dire explicitement pourquoi chaque flèche est
double. Une copie qui ne traite que le sens direct répond à moitié.

**Question 5 (a)**

**Stratégie.** Pur calcul : $C = P^{-1}BP$, deux produits $2 \times 2$ successifs. On calcule d'abord $P^{-1}B$,
puis on multiplie par $P$.
$\bigl( 4 4 \bigr) -_{1} \bigl(-1 -1\bigr)$
**Rédaction.** Avec $B =$ et $P =$ :
$-2 -2 1 2$

$-_{1} \bigl(-1 -1\bigr)\bigl( 4 4 \bigr) \bigl((-1\right)\left(4\right) + \left(-1)(-2) (-1\right)\left(4\right) + \left(-1)(-2)\bigr) \bigl(-2 -2\bigr)$
$P B = = = .$
$1 2 -2 -2 (1 4 + 2)(-2) (1 4 + 2)(-2) 0 0$

Puis
$-_{1} \bigl(-2 -2\bigr)\bigl(-2 -1\bigr)$
$C = (P B)P =$
$0 0 1 1$

$\bigl((-2)(-2) + (-2)(1) (-2)(-1) + (-2)(1)\bigr) \bigl(4 - 2 2 - 2\bigr)$
$= = .$
$0 0 0 0$

$-_{1} \bigl(2 0\bigr)$
$C = P BP =$
$0 0$

$\square$

**Commentaire du correcteur.** Le contrôle qui sauve : la conjugaison conserve la trace et le
déterminant. Ici $tr(B) = 4-2 = 2 = tr(C)$ et $det(B) = 4\times(-2)-4\times(-2) = -8+8 = 0 = det(C)$ —
tout est cohérent. On remarque aussi que $B$ est de rang $1$ (ses deux lignes sont proportionnelles) et
que $C$ l'est également, comme il se doit. L'erreur la plus fréquente est d'inverser l'ordre des facteurs et
de calculer $PBP^{-1}$ : on trouverait alors une autre matrice, et la question 5(b) deviendrait insoluble.
Retenir le sens : $Y = P^{-1}XP$ et $C = P^{-1}BP$, avec $P^{-1}$ à gauche dans les deux cas.

**Question 5 (b)**

$\bigl(a b\bigr)$
**Stratégie.** On pose $Y =$ comme le suggère l'énoncé et on calcule $DY + Y D$ avec
$c d$
$D = diag(-1,1)$. La multiplication par une matrice diagonale à gauche multiplie les lignes, à droite
les colonnes : le système obtenu est diagonal, chaque coefficient de $Y$ est traité séparément.
$\bigl(-1 0\bigr) \bigl(a b\bigr)$
**Rédaction.** Avec $D =$ et $Y =$ :
$0 1 c d$

$\bigl(-1 0\bigr)\bigl(a b\bigr) \bigl(-a -b\bigr) \bigl(a b\bigr)\bigl(-1 0\bigr) \bigl(-a b\bigr)$
$DY = = , Y D = = .$
$0 1 c d c d c d 0 1 -c d$

Donc
$\bigl(-2a 0 \bigr)$
$DY + Y D = .$
$0 2d$

$\bigl(2 0\bigr)$
L'équation $DY + Y D = C =$ équivaut donc, par identification des quatre coefficients, au
$0 0$
système
$\left\{$
$\right\}\left\{0-2=a0= 2 \left\{\right\}a = -1$

$\Leftarrow\Rightarrow d = 0$
$\right\}\left\{02d==00 \right\}\left\{b$ et $c$ quelconques.

L'ensemble des solutions est donc

$\bigl\{\bigl(-1 b\bigr) 2\bigr\}$
$\mathcal{S}_{Y} = ; (b,c) \in \mathbb{R}$
$c 0$

$\square$

**Remarque.** Structurellement, le coefficient $(i,j)$ de $DY + Y D$ vaut $(\lambda_{i} + \lambda_{j})y_{ij}$ où $\lambda_{1} = -1$ et
$\lambda_{2} = 1$ sont les coefficients diagonaux de $D$. Ici $\lambda_{1} + \lambda_{2} = 0$ : les deux positions hors diagonale sont
annulées par l'application $\Phi_{D}$, tandis que les positions diagonales sont multipliées par $-2$ et $2$, tous
deux non nuls. L'image de $\Phi_{D}$ est donc exactement l'ensemble des matrices diagonales, et son noyau
exactement celui des matrices de diagonale nulle : c'est la clef de la question 6.

**Commentaire du correcteur.** Trois choses distinguent une réponse complète. D'abord, le
calcul de $Y D$ : la multiplication à droite par $diag(-1,1)$ agit sur les colonnes (première colonne
$\bigl(-2a 0 \bigr)$
multipliée par $-1$), pas sur les lignes; échanger les deux rôles donne $DY + Y D =$ par
$0 2d$
chance dans ce cas, mais un raisonnement faux. Ensuite, il faut voir que $b$ et $c$ sont libres et le dire :
une copie qui écrit « $b = 0$ et $c = 0$ » n'a pas lu les équations $0 = 0$. Enfin, la présentation sous forme
d'ensemble paramétré, avec les paramètres explicitement quantifiés, est ce que signifie « déterminer
toutes les matrices »; répondre par une seule matrice particulière répond à une autre question. On
peut ajouter, en une ligne, que $\mathcal{S}_{Y}$ est un sous-espace affine de dimension $2$ de $\mathcal{M}_{2}(\mathbb{R})$.

**Question 5 (c)**

**Stratégie.** La question 4 dit que $X$ est solution de (E) si et seulement si $Y = P^{-1}XP$ est
solution de $DY + Y D = C$. On remonte donc par $X = PY P^{-1}$, en gardant les deux paramètres $b$
et $c$ jusqu'au bout. On calcule $PY$ puis $(PY )P^{-1}$.
**Rédaction.** D'après les questions 4 et 5(b), l'ensemble des solutions de (E) est $\{PY P^{-1} ; Y \in$
$2 \bigl(-1 b\bigr)$
$\mathcal{S}_{Y} \}$. Soit $(b,c) \in \mathbb{R}$ et $Y =$ . Alors
$c 0$

$\bigl(-2 -1\bigr)\bigl(-1 b\bigr) \bigl((-2\right)\left(-1\right) + \left(-1)c (-2\right)b + \left(-1) \cdot 0\bigr) \bigl(2 - c -2b\bigr)$
$PY = = = ,$
$1 1 c 0 (1 -1 + 1)c (1 b + 1) \cdot 0 c - 1 b$

puis
$-_{1} \bigl(2 - c -2b\bigr)\bigl(-1 -1\bigr) \bigl(-\left(2 - c\right)- 2b -\left(2 - c\right) - 4b\bigr)$
$X = (PY )P = = .$
$c - 1 b 1 2 - c - 1 + b - c - 1 + 2b$

En développant :
$\bigl\{\bigl(c - 2b - 2 c - 4b - 2 \bigr) 2\bigr\}$
$\mathcal{S}_{X} = ; (b,c) \in \mathbb{R}$
$-c + b + 1 -c + 2b + 1$

$\square$

On peut présenter ce résultat sous forme affine, ce qui est plus lisible :

$\bigl(-2 -2\bigr) \bigl(-2 -4\bigr) \bigl( 1 1 \bigr)$
$X = X_{0} + bM_{b} + cM_{c}, X_{0} = , M_{b} = , M_{c} = .$
$1 1 1 2 -1 -1$

Vérification (indispensable) sur la solution particulière $X_{0}$ (cas $b = c = 0$) :

$\bigl(-3 -4\bigr)\bigl(-2 -2\bigr) \bigl( 6 - 4 6 - 4 \bigr) \bigl( 2 2 \bigr)$
$AX_{0} = = = ,$
$2 3 1 1 -4 + 3 -4 + 3 -1 -1$

$\bigl(-2 -2\bigr)\bigl(-3 -4\bigr) \bigl( 6 - 4 8 - 6 \bigr) \bigl( 2 2 \bigr)$
$X_{0}A = = = ,$
$1 1 2 3 -3 + 2 -4 + 3 -1 -1$

$\bigl( 4 4 \bigr)$
d'où $AX_{0} + X_{0}A = = B$. On vérifie de même que $M_{b}$ et $M_{c}$ sont dans le noyau :
$-2 -2$
$AM_{b} + M_{b}A = 0$ et $AM_{c} + M_{c}A = 0$.

$X = X\mathcal{S}_{X0}+ bM_{b} + cM_{c}$

$cM_{c}$

$bM_{b}$
$X_{0}$

$\mathcal{S}X$ est un plan affine de $\mathcal{M}2(\mathbb{R})$ (espace de dimension $4$) :
une solution particulière $X0$ plus le noyau $Vect(Mb,Mc)$ de $X \mapsto AX + XA$.

**Figure 3** – Structure de l'ensemble des solutions de (E) pour $B = \bigl(_{-2 -2}^{4 4}\bigr)$.

**Commentaire du correcteur.** La faute typique est de remonter avec $X = P^{-1}Y P$ au lieu de
$X = PY P^{-1}$ : la relation $Y = P^{-1}XP$ s'inverse en multipliant **à gauche par** $P$ et **à droite par** $P^{-1}$.
Deuxième point : il faut conserver $b$ et $c$ comme paramètres et fournir l'ensemble complet, pas une
solution particulière — l'énoncé dit « en déduire la résolution de l'équation (E) », donc l'ensemble
des solutions. Troisième point, qui sépare les copies : la vérification. Deux produits $2 \times 2$ sur le
cas $b = c = 0$ suffisent à valider toute la chaîne (questions 3, 4, 5(a), 5(b), 5(c)); ne pas la faire,
c'est laisser une erreur de signe dans $P^{-1}$ contaminer quatre questions. Enfin, la présentation affine
$X_{0} + Vect(M_{b},M_{c})$ n'est pas exigée mais montre qu'on a compris la nature du problème.

**Question 6**

**Stratégie.** Même méthode : calculer $C = P^{-1}BP$ pour le nouveau $B$, puis regarder si l'équation
$DY + Y D = C$ est compatible. La remarque de la question 5(b) permet de prévoir la réponse :
$DY + Y D$ est toujours **diagonale**, donc l'équation n'a de solution que si $C$ l'est.
$\bigl( 1 1 \bigr)$
**Rédaction.** Ici $B =$ . On calcule
$-1 -1$

$-_{1} \bigl(-1 -1\bigr)\bigl( 1 1 \bigr) \bigl(-1 + 1 -1 + 1\bigr) \bigl( 0 0 \bigr)$
$P B = = = ,$
$1 2 -1 -1 1 - 2 1 - 2 -1 -1$

puis
$-_{1} \bigl( 0 0 \bigr)\bigl(-2 -1\bigr)$
$C = (P B)P =$
$-1 -1 1 1$

$\bigl( 0 0 \bigr) \bigl(0 0\bigr)$
$= = .$
$(-1)(-2) + (-1)(1) (-1)(-1) + (-1)(1) 1 0$

D'après la question 4, $X$ est solution de (E) si et seulement si $Y = P^{-1}XP$ vérifie $DY + Y D = C$.
$\bigl(a b\bigr)$
Or, avec $Y =$ , le calcul de la question 5(b) donne
$c d$

$\bigl(-2a 0 \bigr)$
$DY + Y D = .$
$0 2d$

Cette matrice est **toujours diagonale**, quels que soient $a,b,c,d$. Or $C$ possède le coefficient $1$ en
position $(2,1)$ : l'égalité $DY +Y D = C$ imposerait $0 = 1$, ce qui est absurde. Il n'existe donc aucune
matrice $Y$ solution, donc aucune matrice $X$ solution.

$\bigl( 1 1 \bigr)$
Pour $B = ,$ l'équation (E) n'admet aucune solution.
$-1 -1$

$\square$

**Remarque.** L'explication de fond : $\Phi_{A}$ est un endomorphisme de $\mathcal{M}_{2}(\mathbb{R})$ (dimension $4$) dont le
noyau est de dimension $2$ (les matrices $PY P^{-1}$ avec $Y$ de diagonale nulle, c'est-à-dire $Vect(M_{b},M_{c})$).
Par le théorème du rang, son image est de dimension $4 - 2 = 2$ : $\Phi_{A}$ n'est pas surjective, et (E)
n'a de solution que pour les $B$ appartenant à cette image de dimension $2$. Le $B$ de la question 5 en
fait partie, celui de la question 6 non. La raison profonde est que les deux valeurs propres de $A$ sont
opposées : $\lambda_{1} + \lambda_{2} = (-1) + 1 = 0$ annule deux positions, ce qui n'arriverait pas pour une matrice
dont aucune somme de deux valeurs propres n'est nulle.

**Commentaire du correcteur.** L'énoncé demande « justifier la réponse » : constater qu'on
n'arrive pas à résoudre ne prouve rien. Il faut produire une contradiction explicite, ici le coefficient
$(2,1)$ qui vaut $0$ à gauche et $1$ à droite. Une seconde rédaction, tout aussi valable, consiste à écrire
le système des quatre équations ($-2a = 0$, $0 = 0$, $0 = 1$, $2d = 0$) et à souligner que la troisième
est impossible. Une troisième voie, plus rapide encore mais qui doit être justifiée, part de la trace :
en prenant la trace de $AX + XA = B$ on obtient $2tr(AX) = tr(B)$, ce qui est une condition
nécessaire, mais elle est ici vérifiée ( $tr(B) = 0$) et ne conclut donc pas — attention à ne pas croire
qu'une condition nécessaire non contredite prouve l'existence. Enfin, le calcul de $C$ doit être vérifié :
$tr(B) = 0 = tr(C)$ et $det(B) = -1 + 1 = 0 = det(C)$, cohérent.
## Exercice d'Analyse

Pour tout $n \in \mathbb{N}$, on pose
$I_{n} = \int_{0}^{1} x^{n}e^{x} dx.$

La fonction $x \mapsto x^{n}e^{x}$ est continue sur $[0,1]$, donc $I_{n}$ est bien définie. Pour $n = 0$ on convient $x^{0} = 1$,
y compris en $x = 0$; l'intégrande vaut alors $e^{x}$.

$n = 0 y = e$
$2.5 n = 1$
$n = 2$
$2 n = 5$
$x n = 10$
$ne 1.5$
$x$
$1$

$0.5$

$0$
$0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1$
$x$

**Figure 4** – Les intégrandes $x \mapsto x^{n}e^{x}$ sur $[0,1]$. Toutes les courbes passent par le point $(1,e)$ et
restent sous la droite $y = e$ : c'est la question 5(a). Elles s'emboîtent en décroissant quand $n$ croît
(question 4) et s'écrasent sur l'axe des abscisses : l'aire grisée, égale à $I_{2}$, tend vers $0$ (question 5(c)).

**Question 1**

**Stratégie.** Primitive immédiate.
**Rédaction.** La fonction $x \mapsto e^{x}$ est continue sur $[0,1]$ et admet $x \mapsto e^{x}$ pour primitive. Donc

$I_{0} = \int_{0}^{1} e^{x} dx = \bigl[e^{x}\bigr]_{0}^{1} = e^{1} - e^{0} = e - 1.$

$I_{0} = e - 1 \approx 1,718$
$\square$

**Commentaire du correcteur.** Question de démarrage sans piège, à condition de ne pas oublier
$e^{0} = 1$ (et non $0$). Écrire les crochets et les bornes fait partie de la rédaction attendue : « $I_{0} = e-1$ »
seul est une réponse, pas un calcul. On peut noter au passage que $I_{0} > 0$, ce qui anticipe la question
3.

**Question 2 (a)**

**Stratégie.** Dérivée d'un produit puis simplification. L'énoncé fabrique volontairement une fonction dont la dérivée est exactement l'intégrande de $I_{1}$.
**Rédaction.** Soit $g : \mathbb{R} \rightarrow \mathbb{R}$, $g(x) = xe^{x} - e^{x}$. L'énoncé admet la dérivabilité de $g$ sur $\mathbb{R}$. Par
dérivation du produit $x \mapsto x \cdot e^{x}$ :

$g^{\prime}(x) = \bigl(1 \times e^{x} + x \times e^{x}\bigr) - e^{x} = e^{x} + xe^{x} - e^{x}.$

$\forall x \in \mathbb{R}, g^{\prime}(x) = xe^{x}$

$\square$

**Commentaire du correcteur.** La seule difficulté est de ne pas oublier le terme $e^{x}$ issu de la
dérivée de $x$ dans le produit, et de bien soustraire la dérivée de $-e^{x}$. La simplification finale est le
cœur de la question : si l'on obtient autre chose que $xe^{x}$, la question 2(b) sera fausse. Un contrôle
numérique : $g^{\prime}(1) = e \approx 2,72$, et la courbe de $g$ passe de $g(0) = -1$ à $g(1) = 0$, donc $g$ croît sur $[0,1]$
— cohérent avec $g^{\prime} \geq 0$ sur $[0,1]$.

**Question 2 (b)**

**Stratégie.** Puisque $g^{\prime}(x) = xe^{x}$, la fonction $g$ est une primitive de l'intégrande de $I_{1}$ : il n'y a
plus qu'à évaluer entre $0$ et $1$.
**Rédaction.** D'après la question 2(a), $g$ est une primitive de $x \mapsto xe^{x}$ sur $\mathbb{R}$, donc en particulier
sur $[0,1]$. Par conséquent

$I_{1} = \int_{0}^{1} xe^{x} dx = \bigl[g(x)\bigr]_{0}^{1} = g(1) - g(0).$

Or $g(1) = 1 \times e^{1} - e^{1} = e - e = 0$ et $g(0) = 0 \times e^{0} - e^{0} = 0 - 1 = -1$. Donc $I_{1} = 0 - (-1) = 1$.

$I_{1} = 1$

$\square$

**Commentaire du correcteur.** Deux fautes de calcul guettent : $g(0) = -1$ (et non $0$ : le terme
$-e^{0}$ vaut $-1$) et $g(1) = 0$ (et non $e$ : les deux termes se compensent). Le résultat $I_{1} = 1$ est
remarquablement simple et sert de contrôle pour la suite : la relation de récurrence de la question
6(a) avec $n = 0$ donne $I_{1} = e-1\times I_{0} = e-(e-1) = 1$, ce qui confirme. Une copie qui trouve $I_{1} = e-1$
ou $I_{1} = 1 - e$ doit s'alarmer : on verra en question 4 que $(I_{n})$ décroît, donc $I_{1} < I_{0} = e - 1 \approx 1,72$,
et $I_{1}$ doit rester positif.

**Question 3**

**Stratégie.** Positivité de l'intégrale : l'intégrande est positif sur $[0,1]$ et les bornes sont dans le
bon ordre.

**Rédaction.** Soit $n \in \mathbb{N}$. Pour tout $x \in [0,1]$ on a $x \geq 0$, donc $x^{n} \geq 0$; par ailleurs $e^{x} > 0$ pour
tout réel $x$. Donc, pour tout $x \in [0,1]$,
$x^{n}e^{x} \geq 0.$

La fonction $x \mapsto x^{n}e^{x}$ est continue et positive sur $[0,1]$, et les bornes vérifient $0 \leq 1$ : par croissance
(ou positivité) de l'intégrale,

$I_{n} = \int_{0}^{1} x^{n}e^{x} dx \geq \int_{0}^{1} 0dx = 0.$

$\forall n \in \mathbb{N}, I_{n} \geq 0$

$\square$

**Commentaire du correcteur.** Question courte mais qui exige les trois ingrédients : positivité
de l'intégrande sur l'intervalle d'intégration, continuité, et ordre des bornes ( $a \leq b$). Oublier l'ordre
des bornes est l'erreur classique : $\int_{1}^{0} x^{n}e^{x}dx$ serait négatif. Interprétation géométrique : $I_{n}$ est l'aire
(en unités d'aire) du domaine sous la courbe de la figure 4, donc positive. On peut même affirmer
$I_{n} > 0$ strictement (l'intégrande est continue, positive et non identiquement nulle), mais l'énoncé ne
demande que l'inégalité large.

**Question 4 (a)**

**Stratégie.** Comparer $x^{n+1}$ et $x^{n}$ revient à comparer $x \cdot x^{n}$ et $1 \cdot x^{n}$, donc à utiliser $0 \leq x \leq 1$.
On multiplie ensuite par $e^{x} > 0$, ce qui préserve le sens de l'inégalité.
**Rédaction.** Soit $x \in [0,1]$ et $n \in \mathbb{N}$. Comme $x \leq 1$ et $x^{n} \geq 0$, en multipliant l'inégalité $x \leq 1$
par le réel positif $x^{n}$ on obtient

$x \cdot x^{n} \leq 1 \cdot x^{n},$ c'est-à-dire $x^{n+1} \leq x^{n}.$

Comme $e^{x} > 0$, en multipliant cette inégalité par $e^{x}$ (multiplication par un réel strictement positif :
le sens est conservé) :

$\forall x \in [0,1], \forall n \in \mathbb{N}, x^{n+1} \leq x^{n}$ et $x^{n+1}e^{x} \leq x^{n}e^{x}$

$\square$

**Commentaire du correcteur.** L'inégalité $x^{n+1} \leq x^{n}$ n'est vraie que parce que $x \in [0,1]$ : pour
$x > 1$ elle est renversée. Une copie qui l'affirme sans mentionner l'intervalle affirme quelque chose de
faux en général. Deuxième point technique : on multiplie une inégalité par $x^{n}$, il faut donc dire que
$x^{n} \geq 0$; et on la multiplie par $e^{x}$, il faut donc dire que $e^{x} > 0$. Ces deux justifications d'une ligne
sont exactement ce que la question évalue.

**Question 4 (b)**

**Stratégie.** Intégrer l'inégalité précédente entre $0$ et $1$ : la croissance de l'intégrale transforme
une comparaison de fonctions en comparaison d'intégrales.
**Rédaction.** Soit $n \in \mathbb{N}$. Les fonctions $x \mapsto x^{n+1}e^{x}$ et $x \mapsto x^{n}e^{x}$ sont continues sur $[0,1]$, et
d'après la question 4(a) on a $x^{n+1}e^{x} \leq x^{n}e^{x}$ pour tout $x \in [0,1]$. Comme $0 \leq 1$, la croissance de
l'intégrale donne

$\int_{0}^{1} x^{n+1}e^{x} dx \leq \int_{0}^{1} x^{n}e^{x} dx,$ c'est-à-dire $I_{n+1} \leq I_{n}.$

Ceci vaut pour tout $n \in \mathbb{N}$, donc

$(I_{n})_{n\in\mathbb{N}}$ est décroissante.

$\square$

**Commentaire du correcteur.** On attend la mention explicite du théorème utilisé (croissance
de l'intégrale) et la conclusion en termes de suite : « $I_{n+1} \leq I_{n}$ pour tout $n$ » puis « donc $(I_{n})$ est
décroissante ». Attention au vocabulaire : la suite est décroissante (au sens large), pas « strictement
décroissante » sans preuve supplémentaire — même si c'est en fait vrai ici. Attention aussi à ne
pas conclure trop vite à la convergence : à ce stade on sait seulement que la suite décroît; c'est la
combinaison avec la minoration de la question 3 qui donnera la convergence en 5(c).

**Question 5 (a)**

**Stratégie.** Majorer $e^{x}$ par $e$ sur $[0,1]$, en invoquant la croissance de l'exponentielle, puis multiplier par $x^{n} \geq 0$.
**Rédaction.** Soit $x \in [0,1]$ et $n \in \mathbb{N}$. La fonction exponentielle est croissante sur $\mathbb{R}$ et $x \leq 1$,
donc
$e^{x} \leq e^{1} = e.$

Comme $x^{n} \geq 0$, en multipliant cette inégalité par $x^{n}$ (réel positif, sens conservé) :

$\forall x \in [0,1], \forall n \in \mathbb{N}, x^{n}e^{x} \leq ex^{n}$

$\square$

**Commentaire du correcteur.** Il faut nommer la propriété utilisée (croissance de $exp$) et
sign $a_{n}$ ler que $x^{n} \geq 0$ avant de multiplier. L'écriture de l'énoncé, « $x^{n}e^{x} \leq ex^{n}$ », peut se lire à tort
« $e^{x}$ » : c'est bien le produit du nombre $e$ par $x^{n}$. Sur la figure 4, cette inégalité dit que chaque
courbe $y = x^{n}e^{x}$ reste sous la courbe $y = ex^{n}$, les deux se touchant en $x = 1$ où elles valent $e$ toutes
les deux.

**Question 5 (b)**

**Stratégie.** Intégrer l'inégalité de 5(a) sur $[0,1]$ et calculer explicitement le majorant, qui est une
intégrale de fonction puissance.
**Rédaction.** Soit $n \in \mathbb{N}$. Les deux fonctions $x \mapsto x^{n}e^{x}$ et $x \mapsto ex^{n}$ sont continues sur $[0,1]$
et vérifient $x^{n}e^{x} \leq ex^{n}$ pour tout $x \in [0,1]$ d'après 5(a). Par croissance de l'intégrale (les bornes
vérifiant $0 \leq 1$) :
$I_{n} = \int_{0}^{1} x^{n}e^{x} dx \leq \int_{0}^{1} ex^{n} dx = e\int_{0}^{1} x^{n} dx.$

Or, une primitive de $x \mapsto x^{n}$ sur $[0,1]$ est $x \mapsto \frac{x^{n+1}}{n + 1}$ (le dénominateur $n + 1$ ne s'annule jamais

puisque $n \in \mathbb{N}$), donc
$n \bigl[ \bigr]^{1}$
$\int_{0}^{1} x dx = \frac{x^{n+1}}{n + 1} = \frac{1}{n + 1} - 0 = \frac{1}{n + 1}.$

$0$
Finalement :
$\forall n \in \mathbb{N}, 0 \leq I_{n} \leq \frac{e}{n + 1}$

$\square$

**Commentaire du correcteur.** Deux détails techniques rapportent ici : sortir la constante $e$
de l'intégrale (linéarité) et écrire la primitive de $x^{n}$ avec le bon dénominateur $n + 1$ — l'erreur
$\frac{x^{n}}{n}$ est fréquente et rendrait le cas $n = 0$ absurde. Contrôle numérique immédiat : pour $n = 1$,
la majoration donne $I_{1} \leq e/2 \approx 1,36$, ce qui est bien compatible avec $I_{1} = 1$; pour $n = 0$,
$I_{0} = e - 1 \approx 1,72 \leq e \approx 2,72$. Ces vérifications ne coûtent rien et détectent une erreur de décalage
d'indice.

**Question 5 (c)**

**Stratégie.** On dispose de $0 \leq I_{n} \leq \frac{e}{n+1}$ : c'est un encadrement dont les deux bornes tendent
vers $0$. Le théorème d'encadrement (« des gendarmes ») conclut d'un coup à la convergence et à la
limite.
**Rédaction.** D'après les questions 3 et 5(b), pour tout $n \in \mathbb{N}$,

$0 \leq I_{n} \leq \frac{e}{n + 1}.$

Or $n_{\rightarrow}lim_{+\infty} \frac{e}{n + 1} = 0$, puisque $e$ est une constante et $n + 1 \rightarrow +\infty$. La suite constante nulle tend elle

aussi vers $0$. Par le théorème d'encadrement, la suite $(I_{n})$ converge et

$n_{\rightarrow}lim_{+\infty}I_{n} = 0$

$\square$

**Remarque.** On aurait pu obtenir la convergence autrement : $(I_{n})$ est décroissante (question 4(b))
et minorée par $0$ (question 3), donc elle converge par le théorème de la limite monotone. Mais cet
argument ne donne pas la valeur de la limite (seulement qu'elle est $\geq 0$); c'est bien la majoration de
5(b) qui identifie la limite. L'énoncé demande les deux (« la suite est convergente » et « déterminer
sa limite ») : l'encadrement fait le travail en une seule fois.

**Commentaire du correcteur.** Le piège est de croire que la décroissance suffit à prouver que
la limite est nulle : une suite décroissante minorée par $0$ peut très bien converger vers $0,5$. Il faut
la majoration. Symétriquement, une copie qui invoque l'encadrement doit citer les deux bornes et
leurs limites, et pas seulement écrire « $I_{n} \rightarrow 0$ par les gendarmes ». Enfin, on ne peut pas « passer
à la limite dans l'intégrale » sans théorème adapté : la voie par l'encadrement est la seule attendue
ici.

**Question 6 (a)**

**Stratégie.** Intégration par parties sur $I_{n+1} = \int_{0}^{1} x^{n+1}e^{x} dx$. Le choix décisif est de dériver la
puissance et de primitiver l'exponentielle : c'est ce qui fait baisser le degré et fait apparaître $I_{n}$.
**Rédaction.** Soit $n \in \mathbb{N}$. Posons, sur $[0,1]$,

$u(x) = x^{n+1}, v^{\prime}(x) = e^{x},$

de sorte que $u^{\prime}(x) = (n+1)x^{n}$ et $v(x) = e^{x}$. Les fonctions $u$ et $v$ sont de classe $\mathcal{C}^{1}$ sur $[0,1]$ (fonction
puissance et exponentielle), donc la formule d'intégration par parties s'applique :

$I_{n+1} = \int_{0}^{1} u(x)v^{\prime}(x)dx = \bigl[u(x)v(x)\bigr]_{0}^{1} - \int_{0}^{1} u^{\prime}(x)v(x)dx = \bigl[x^{n+1}e^{x}\bigr]_{0}^{1} - \int_{0}^{1}(n + 1)x^{n}e^{x} dx.$

Le terme tout intégré vaut $1^{n+1}e^{1} - 0^{n+1}e^{0} = e - 0 = e$ (car $n + 1 \geq 1$, donc $0^{n+1} = 0$). Le second
terme se factorise par la constante $n + 1$ :

$\int_{0}^{1}(n + 1)x^{n}e^{x} dx = (n + 1)\int_{0}^{1} x^{n}e^{x} dx = (n + 1)I_{n}.$

D'où
$\forall n \in \mathbb{N}, I_{n+1} = e - (n + 1)I_{n}$

$\square$

Contrôle. Pour $n = 0$ : $I_{1} = e - 1 \cdot I_{0} = e - (e - 1) = 1$, ce qui coïncide avec la question 2(b).

$n$ valeur exacte de $I_{n}$ valeur approchée majorant $e/(n + 1)$

$0 e - 1 1,7183 2,7183$
$1 1 1,0000 1,3591$
$2 e - 2 0,7183 0,9061$
$3 6 - 2e 0,5634 0,6796$
$4 9e - 24 0,4645 0,5437$
$5 120 - 44e 0,3956 0,4530$
$6 265e - 720 0,3447 0,3883$
$7 5040 - 1854e 0,3055 0,3398$

**Table 1** – Premiers termes obtenus par la relation $I_{n+1} = e - (n + 1)I_{n}$ à partir de $I_{0} = e - 1$.
On lit sur ce tableau la décroissance (question 4(b)), la positivité (question 3) et la majoration par
$e/(n + 1)$ (question 5(b)).

**Commentaire du correcteur.** Le choix $u = x^{n+1}$, $v^{\prime} = e^{x}$ est le seul qui fonctionne : le choix
inverse ( $u = e^{x}$, $v^{\prime} = x^{n+1}$) augmente le degré et produit $I_{n+2}$, ce qui n'avance à rien. Trois points
de rédaction : citer le caractère $\mathcal{C}^{1}$ des deux fonctions (condition d'application de la formule), ne pas
oublier le signe moins devant l'intégrale restante, et sortir correctement la constante $n + 1$. Enfin,
l'évaluation $0^{n+1} = 0$ est licite parce que $n + 1 \geq 1$; c'est le genre de détail qui distingue une
rédaction propre (et qui explique pourquoi la formule est énoncée pour $I_{n+1}$ et non pour $I_{n}$, où le
cas $n = 0$ poserait $0^{0}$).

**Question 6 (b)**

**Stratégie.** Il s'agit simplement d'isoler $I_{n}$ dans la relation précédente. Le point de vigilance est
la division par $n + 1$, licite car $n + 1 \geq 1 > 0$.
**Rédaction.** Soit $n \in \mathbb{N}$. D'après 6(a), $I_{n+1} = e - (n + 1)I_{n}$, donc $(n + 1)I_{n} = e - I_{n+1}$. Comme
$n + 1 /= 0$, on peut diviser :
$\forall n \in \mathbb{N}, I_{n} = \frac{e - I_{n+1}}{n + 1}$

$\square$

**Commentaire du correcteur.** Question de transition, à ne pas bâcler : c'est l'expression sous
laquelle la question 6(c) devient immédiate. Deux réflexes : justifier $n + 1 /= 0$ avant de diviser (une
ligne), et vérifier sur un cas — pour $n = 1$, $\frac{e-I2}{2} = \frac{e-(e-2)}{2} = \frac{2}{2} = 1 = I_{1}$. Une copie qui écrit
$I_{n} = \frac{e-In+1}{n}$ a oublié que le coefficient est $n + 1$; l'erreur se propagerait en 6(c) sans changer la
limite, mais elle reste une faute.

**Question 6 (c)**

**Stratégie.** On multiplie l'expression de 6(b) par $n$ et on fait apparaître le quotient $\frac{n}{n+1}$, dont la
limite est $1$, puis on utilise $I_{n+1} \rightarrow 0$ (question 5(c)). L'équivalent s'en déduit par définition.
**Rédaction.** Soit $n \in \mathbb{N}^{\ast}$. D'après la question 6(b),

$nI_{n} = \frac{n}{n + 1}\bigl(e - I_{n+1}\bigr).$

Étudions séparément les deux facteurs quand $n \rightarrow +\infty$ :

$\frac{n}{n + 1} = \frac{1}{1 +} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 1, e - I_{n+1} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow e - 0 = e,$
$\frac{1}{n}$

la seconde limite venant de la question 5(c) (si $I_{n} \rightarrow 0$ alors la suite extraite $I_{n+1} \rightarrow 0$ également).
Par produit de limites :
$n_{\rightarrow}lim_{+\infty}nI_{n} = 1 \times e = e.$

Comme $e /= 0$, cela signifie exactement que $\frac{I_{n}}{e/n} = \frac{nI_{n}}{e} \rightarrow 1$, c'est-à-dire

$n_{\rightarrow}lim_{+\infty}nI_{n} = e$ et $I_{n} n_{\rightarrow}\sim_{+\infty} \frac{e}{n}$

$\square$

$In$
$n \mapsto e/(n + 1)$ **(majorant, Q5b)**
$n \mapsto e/n$ **(équivalent, Q6c)**
$2$

$1$

$0$
$0 1 2 3 4 5 6 7 8$
$n$

**Figure 5** – Les termes $I_{n}$ (points), leur majorant $e/(n + 1)$ et l'équivalent $e/n$. La suite $I_{n}$ est
bien coincée entre $0$ et la courbe rouge; l'écart relatif avec $e/n$ décroît, mais lentement — c'est le
propre d'un équivalent, qui ne garantit qu'un quotient tendant vers $1$, pas une différence petite dès
les premiers rangs.

**Commentaire du correcteur.** C'est la question la plus délicate de l'exercice, pour deux raisons.
D'abord, le passage de $nI_{n} \rightarrow e$ à $I_{n} \sim e/n$ demande de dire que $e /= 0$ : si la limite du produit
était nulle, on ne pourrait rien conclure. Ensuite, il faut résister à la tentation d'écrire directement
$I_{n} \sim \frac{e}{n+1}$ à partir de la majoration de 5(b) : une majoration ne donne jamais un équivalent (par
exemple $I_{n} \leq e/(n + 1)$ serait aussi vraie pour la suite nulle). L'équivalent $e/n$ et le majorant
$e/(n + 1)$ sont d'ailleurs eux-mêmes équivalents entre eux, mais cela ne se déduit pas de l'inégalité
seule. Autre erreur possible : croire que $I_{n+1} \rightarrow 0$ demande une nouvelle démonstration; une suite
extraite d'une suite convergente converge vers la même limite, il suffit de le mentionner. Enfin, la
table 1 montre que la convergence de $nI_{n}$ vers $e$ est lente ( $7 \times 0,3055 \approx 2,14$ pour $e \approx 2,72$) : un
contrôle numérique sur les premiers rangs ne « prouve » rien mais ne doit pas non plus faire douter
du résultat.
## Exercice de Probabilités

Une urne contient $N \geq 3$ boules : $N - 1$ vertes et $1$ rouge. Pour $i \in \mathbb{N}^{\ast}$ on note $V_{i}$ l'événement « on
tire une boule verte au $i$-ième tirage » et $R_{i}$ l'événement « on tire la boule rouge au $i$-ième tirage ».
Comme l'urne ne contient que deux couleurs, $R_{i}$ et $V_{i}$ sont contraires l'un de l'autre : $V_{i} = R_{i}$.

Partie 1 — Question 1

**Stratégie.** Situation d'équiprobabilité : au premier tirage, les $3$ boules ont la même probabilité
d'être tirées et une seule est rouge.

**Rédaction.** Ici $N = 3$ : l'urne contient $2$ boules vertes et $1$ boule rouge. Au premier tirage,
on tire une boule au hasard parmi les $3$, de façon équiprobable. L'événement $R_{1}$ est réalisé par un
unique cas favorable (la boule rouge) parmi $3$ cas possibles :

$P(R_{1}) = \frac{1}{3}$

$\square$

**Commentaire du correcteur.** L'énoncé dit « sans justification », mais la phrase « situation
d'équiprobabilité, $1$ cas favorable sur $3$ » ne coûte rien et prouve qu'on a identifié le modèle. Le seul
vrai risque serait de compter $1/2$ en confondant « deux couleurs » et « deux issues équiprobables
» : les couleurs ne sont pas équiprobables, ce sont les **boules** qui le sont.

**Partie 1 — Question 2 (a)**

**Stratégie.** $P(V_{1})$ s'obtient par l'événement contraire ou par comptage direct. Pour $P_{V1}(R_{2})$, on
décrit la composition de l'urne **après** le premier tirage : c'est là que « sans remise » intervient.
**Rédaction.** $\bullet$ Au premier tirage, $2$ boules vertes sur $3$ sont favorables à $V_{1}$, donc $P(V_{1}) = \frac{2}{3}$ ;
on retrouve bien $P(V_{1}) = 1 - P(R_{1}) = 1 - \frac{1}{3} = \frac{2}{3}$ puisque $V_{1} = R_{1}$.

$\bullet$ Sachant $V_{1}$, une boule verte a été retirée et n'est pas remise : l'urne contient alors $2$ boules, à
savoir $1$ verte et $1$ rouge, toujours équiprobables. Donc $P_{V1}(R_{2}) = \frac{1}{2}$.

$P(V_{1}) = \frac{2}{3}, P_{V1}(R_{2}) = \frac{1}{2}$

$\square$

**Commentaire du correcteur.** Toute la subtilité de la partie 1 tient dans le conditionnement :
$P_{V1}(R_{2})$ n'est pas $P(R_{2})$. Sachant $V_{1}$, l'urne a changé (2 boules au lieu de 3) et la probabilité de tirer
la rouge est passée de $1/3$ à $1/2$. L'erreur type est d'écrire $P_{V1}(R_{2}) = 1/3$ « parce qu'il y a toujours
une seule rouge » : c'est le **dénominateur** qui change. Notons au passage que $P(V_{1})$ et $P_{V1}(R_{2})$ sont
bien définies car $P(V_{1}) = 2/3 /= 0$.

**Partie 1 — Question 2 (b)**

**Stratégie.** Formule des probabilités composées : $P(V_{1} \cap R_{2}) = P(V_{1})P_{V1}(R_{2})$.
**Rédaction.** Comme $P(V_{1}) = \frac{2}{3} /= 0$, la probabilité conditionnelle $P_{V1}(R_{2})$ est définie et la
formule des probabilités composées s'écrit

$P(V_{1} \cap R_{2}) = P(V_{1}) \times P_{V1}(R_{2}) = \frac{2}{3} \times \frac{1}{2} = \frac{2}{6}.$

$P(V_{1} \cap R_{2}) = \frac{1}{3}$

$\square$

**Commentaire du correcteur.** La formule à citer est bien celle des probabilités composées (ou,
de façon équivalente, la définition de la probabilité conditionnelle $P_{V1}(R_{2}) = \frac{P(V1\cap R2)}{P(V1)}$ réécrite en

produit). Deux fautes possibles : multiplier $P(V_{1})$ par $P(R_{2})$ (les tirages ne sont pas indépendants
ici, puisqu'il n'y a pas remise), ou additionner au lieu de multiplier (l'intersection correspond à un
produit, pas à une somme). Le résultat $\frac{1}{3}$ est identique à $P(R_{1})$ : ce n'est pas une coïncidence, c'est
le début de la loi uniforme découverte en 4(c).

**Partie 1 — Question 3**

**Stratégie.** Probabilités composées à trois facteurs. Le dernier facteur est le point remarquable :
après deux vertes tirées sans remise, il ne reste que la rouge, l'événement $R_{3}$ est certain.
**Rédaction.** Les événements $V_{1}$ et $V_{1} \cap V_{2}$ sont de probabilité non nulle (on va le vérifier au fil
du calcul), donc la formule des probabilités composées s'applique :

$P(V_{1} \cap V_{2} \cap R_{3}) = P(V_{1}) \times P_{V1}(V_{2}) \times P_{V1\cap V2}(R_{3}).$

$\bullet P(V_{1}) = \frac{2}{3}$ (question 2(a)).

$\bullet$ Sachant $V_{1}$, l'urne contient $1$ verte et $1$ rouge, donc $P_{V1}(V_{2}) = \frac{1}{2}$ ; en particulier $P(V_{1} \cap V_{2}) =$

$\frac{2}{3} \times \frac{1}{2} = \frac{1}{3} /= 0$.

$\bullet$ Sachant $V_{1} \cap V_{2}$, les deux vertes ont été retirées : l'urne ne contient plus que la boule rouge.
Le troisième tirage donne donc la rouge de façon certaine : $P_{V1\cap V2}(R_{3}) = 1$.
En multipliant :
$P(V_{1} \cap V_{2} \cap R_{3}) = \frac{2}{3} \times \frac{1}{2} \times 1 = \frac{2}{6}.$

$P(V_{1} \cap V_{2} \cap R_{3}) = \frac{1}{3}$

$\square$

$1 2 1 1$
$V_{2} R_{3} (X = 3) P = 3 \cdot 2 \cdot 1 = 3$
$12$
**urne :** $1$ **R**

$2 V_{1}$
$3$ **urne :** $1$ **V,** $1$ **R** $1$
$2 2 1 1$
$R_{2} (X = 2) P = 3 \cdot 2 = 3$

**urne :** $2$ **V,** $1$ **R**
$31$

$R_{1} (X = 1) P = 1_{3}$

**Figure 6** – Arbre pondéré des tirages sans remise avec $N = 3$. L'arbre s'arrête dès qu'une rouge
est tirée. Les trois chemins ont la même probabilité $1/3$ : la loi de $X$ est uniforme sur $\{1,2,3\}$.

**Commentaire du correcteur.** Le point à ne pas manquer est $P_{V1\cap V2}(R_{3}) = 1$ : c'est une
probabilité certaine, parce qu'après deux tirages sans remise il ne reste qu'une boule et elle est
rouge. Écrire $\frac{1}{1} = 1$ le rend explicite. L'erreur classique est de reprendre mécaniquement des fractions
décroissantes du type $\frac{1}{3}$ ou $\frac{1}{2}$ à la troisième étape. Autre point : l'énoncé donne le résultat à démontrer
( $\frac{1}{3}$), il faut donc que le calcul y aboutisse honnêtement — une copie qui trouve autre chose et «
corrige » sans explication se dénonce. Le dessin de l'arbre (figure 6) au brouillon est le meilleur
garde-fou : chaque nœud porte la composition de l'urne à cet instant.

**Partie 1 — Question 4 (a)**

**Stratégie.** Raisonner sur le pire cas : combien de tirages au maximum peut-il falloir pour tomber
sur la rouge, sachant qu'on ne remet pas les boules?
**Rédaction.** $X$ est le rang du tirage où la boule rouge apparaît. Comme on effectue des tirages
sans remise dans une urne de $3$ boules et que l'on s'arrête dès qu'on obtient la rouge :

— il faut au moins un tirage, donc $X \geq 1$;
— si les deux premiers tirages ont donné les deux vertes, la seule boule restante est la rouge et le
troisième tirage la fournit à coup sûr : donc $X \leq 3$.
Ainsi $X$ prend ses valeurs dans $\{1,2,3\}$, et chacune de ces valeurs est effectivement atteinte avec
une probabilité non nulle (questions 1, 2(b) et 3).

$X(\Omega) = \{1, 2, 3\}$

$\square$

**Commentaire du correcteur.** L'argument essentiel est le « sans remise » : il borne $X$ par le
nombre de boules vertes plus un. Avec remise (partie 2), $X$ pourrait prendre n'importe quelle valeur
entière — c'est précisément le contraste que le sujet met en place. Répondre $X(\Omega) = \mathbb{N}^{\ast}$ ici serait
une faute de modèle, pas seulement de calcul. Il est également bon de préciser que les trois valeurs
sont atteintes, pour justifier qu'on ne donne pas un sur-ensemble.

**Partie 1 — Question 4 (b)**

**Stratégie.** Traduire chaque événement $(X = k)$ en termes des $V_{i}$ et $R_{i}$, puis réutiliser les
questions 1, 2(b) et 3 telles quelles.
**Rédaction.** Par définition de $X$ :
— $(X = 1)$ signifie que la rouge sort dès le premier tirage : $(X = 1) = R_{1}$, d'où, par la question 1,

$P(X = 1) = P(R_{1}) = \frac{1}{3}.$

— $(X = 2)$ signifie que le premier tirage donne une verte et le deuxième la rouge : $(X = 2) = V_{1}\cap R_{2}$,
d'où, par la question 2(b),
$P(X = 2) = P(V_{1} \cap R_{2}) = \frac{1}{3}.$

— $\left(X = 3)$ signifie que les deux premiers tirages donnent des vertes et le troisième la rouge :
$X = 3) = V_{1} \cap V_{2} \cap R_{3}$, d'où, par la question 3,

$P(X = 3) = P(V_{1} \cap V_{2} \cap R_{3}) = \frac{1}{3}.$

Contrôle. Les trois événements $(X = 1)$, $(X = 2)$, $(X = 3)$ forment un système complet d'événements
et $\frac{1}{3} + \frac{1}{3} + \frac{1}{3} = 1$ : la loi est bien une loi de probabilité.

$P(X = 1) = P(X = 2) = P(X = 3) = \frac{1}{3}$

$\square$

$\frac{k 1 2 3}{événement (X = k) R_{1} V_{1} \cap R_{2} V_{1} \cap V_{2} \cap R_{3}}$

$P(X = k) \frac{1}{3} \frac{1}{3} \frac{1}{3}$

**Table 2** – Loi de $X$ (tirages sans remise, $N = 3$).

**Commentaire du correcteur.** L'énoncé dit « en utilisant les questions précédentes » et «
justifier » : la justification attendue est la traduction de $(X = k)$ en événements élémentaires, pas
un nouveau calcul. Une copie qui recalcule tout sans expliciter $(X = 2) = V_{1} \cap R_{2}$ passe à côté de la
consigne. Le contrôle de somme $= 1$ est un réflexe à avoir systématiquement dès qu'on affiche une
loi finie : il détecte immédiatement un oubli de cas ou une erreur de fraction.

**Partie 1 — Question 4 (c)**

**Stratégie.** Comparer la loi obtenue au catalogue des lois usuelles : trois valeurs, probabilités
toutes égales.
**Rédaction.** $X$ prend un nombre fini de valeurs, $X(\Omega) = \{1,2,3\}$, et $P(X = k) = \frac{1}{3}$ pour
chacune de ces trois valeurs, c'est-à-dire $P(X = k) = \frac{1}{cardX(\Omega)}$. Il s'agit donc de la loi uniforme sur
$\{1,2,3\}$ :
$X$ suit la loi uniforme sur $\{1,2,3\}, X \hookleftarrow\rightarrow \mathcal{U}(\{1,2,3\}).$
$\square$

**Commentaire du correcteur.** Le résultat surprend souvent : « attendre la rouge » n'a aucune
raison intuitive d'être uniforme, puisque les probabilités conditionnelles $1/3$, $1/2$, $1$ augmentent à
chaque tirage. C'est justement la compensation entre la probabilité de « survivre » aux tirages précédents et celle de réussir au tirage courant qui produit l'uniformité. Une reformulation éclairante,
qui peut être mentionnée en remarque : mélanger les $3$ boules et les aligner revient à choisir uniformément une position pour la rouge parmi les $3$; $X$ est cette position, donc uniforme. Attention au
vocabulaire : « uniforme sur $\{1,2,3\}$ », et non « uniforme sur $[1,3]$ » (loi continue, hors sujet ici).

**Partie 1 — Question 4 (d)**

**Stratégie.** « Nombre moyen » = espérance. Ou bien on applique la formule de l'espérance d'une
loi uniforme sur $\{1,...,n\}$, ou bien on calcule directement la somme $\sum k P(X = k)$ — cette seconde
voie est la plus sûre.
**Rédaction.** $X$ prend un nombre fini de valeurs, donc $X$ admet une espérance et

$E(X) = \sum_{k=1}^{3}k P(X = k) = 1 \times \frac{1}{3} + 2 \times \frac{1}{3} + 3 \times \frac{1}{3} = \frac{1 + 2 + 3}{3} = \frac{6}{3}.$

(On retrouve la formule générale $E(X) = \frac{n+1}{2}$ pour la loi uniforme sur $\{1,...,n\}$, ici $\frac{3+1}{2} = 2$.)

$E(X) = 2$ tirages en moyenne

$\square$

**Commentaire du correcteur.** Deux exigences de rédaction : justifier l'existence de l'espérance
(immédiate, $X$ est à valeurs dans un ensemble fini) et interpréter le résultat dans les termes de
l'énoncé, qui parle de « nombre moyen de tirages » — répondre « $E(X) = 2$ » sans phrase de
conclusion répond incomplètement. Le résultat est cohérent avec la symétrie de la loi uniforme : la
moyenne est la valeur centrale $2$. Sur le fond, retenir que « nombre moyen de ...» se traduit toujours
par une espérance.

**Partie 2 — Question 1**

Changement de régime. On suppose désormais $N \geq 3$ quelconque et les tirages effectués avec remise.
La composition de l'urne est donc identique avant chaque tirage, et les résultats des différents tirages
sont mutuellement indépendants : c'est le fait structurant de toute la partie 2.
**Stratégie.** Comptage direct : $1$ boule rouge et $N-1$ boules vertes parmi $N$ boules équiprobables,
à chaque tirage.
**Rédaction.** Soit $i \in \mathbb{N}^{\ast}$. Avec remise, l'urne contient toujours $N$ boules équiprobables au moment
du $i$-ième tirage, dont exactement $1$ rouge et $N - 1$ vertes. Donc

$\forall i \in \mathbb{N}^{\ast}, P(R_{i}) = \frac{1}{N}$ et $P(V_{i}) = \frac{N - 1}{N} = 1 - \frac{1}{N}$

$\square$

**Commentaire du correcteur.** Ces probabilités ne dépendent pas de $i$ : c'est exactement ce
que « avec remise » signifie, et c'est ce qui rend légitimes les produits des questions suivantes. Il
faut donc, ne serait-ce qu'en une phrase, énoncer l'indépendance des tirages — sans elle, écrire
$P(R R_{2}) = P(R_{1})P(R_{2})$ serait injustifié. Vérification gratuite : $\frac{1}{N} + \frac{N-1}{N} = 1$, cohérent avec
$\frac{1 \cap}{R_{i}}$
$V_{i} =$ .

**Partie 2 — Question 2 (a)**

**Stratégie.** L'énoncé fournit la décomposition : $(Y = 3) = (R_{1} \cap R_{2} \cap V_{3}) \cup (V_{1} \cap V_{2} \cap R_{3})$. Il
reste à vérifier que ces deux événements sont incompatibles (pour additionner) et à calculer chaque
probabilité par indépendance (pour multiplier).
**Rédaction.** Posons $p = P(R_{i}) = \frac{1}{N}$ et $q = P(V_{i}) = \frac{N-1}{N}$, indépendants de $i$ d'après la question
1.
$\bullet$ Incompatibilité. Les deux événements $\cap R_{2} \cap V_{3}$ et $V_{1} \cap V_{2} \cap R_{3}$ sont incompatibles : le
$\frac{R_{1}}{R_{1}}$
premier impose $R_{1}$, le second impose $V_{1} =$ , et ces deux événements ne peuvent être réalisés
simultanément. Leur intersection est donc vide, et

$P(Y = 3) = P(R_{1} \cap R_{2} \cap V_{3}) + P(V_{1} \cap V_{2} \cap R_{3}).$

$\bullet$ Calcul de chaque terme. Les tirages étant effectués avec remise, les événements portant sur des
tirages distincts sont mutuellement indépendants, d'où

$P(R_{1} \cap R_{2} \cap V_{3}) = P(R_{1})P(R_{2})P(V_{3}) = p^{2}q = \frac{1}{N^{2}} \cdot \frac{N - 1}{N} = \frac{N - 1}{N^{3}},$

$P(V_{1} \cap V_{2} \cap R_{3}) = P(V_{1})P(V_{2})P(R_{3}) = q^{2}p = \frac{(N - 1)^{2}}{N^{2}} \cdot \frac{1}{N} = \frac{(N - 1)^{2}}{N^{3}}.$

$\bullet$ Somme. En factorisant par $\frac{N-1}{N^{3}}$ :

$P(Y = 3) = \frac{N - 1}{N^{3}} + \frac{(N - 1)^{2}}{N^{3}} = \frac{N - 1}{N^{3}}\bigl(1 + (N - 1)\bigr) = \frac{(N - 1)N}{N^{3}}.$

$P(Y = 3) = \frac{N - 1}{N^{2}}$

$\square$

Contrôle. Pour $N = 3$ : $P(Y = 3) = \frac{2}{9} \approx 0,222$, valeur bien comprise entre $0$ et $1$. Pour $N$ grand,
$P(Y = 3) \approx \frac{1}{N} \rightarrow 0$ : c'est logique, car avec beaucoup de vertes il faut typiquement longtemps avant
de voir la rouge, donc $Y$ est grand.
**Commentaire du correcteur.** L'énoncé demande de calculer « soigneusement », ce qui désigne
précisément les deux justifications à ne pas escamoter : incompatibilité pour avoir le droit d'additionner, indépendance pour avoir le droit de multiplier. Une copie qui enchaîne les fractions sans ces
deux mots répond à moitié. Piège de calcul : le terme $p^{2}q$ correspond à « rouge, rouge, verte » et vaut
$\frac{N-1}{N^{3}}$ — l'inverser avec $q^{2}p$ ne change pas la somme finale ici, mais l'erreur serait visible en partie
2(b) où l'asymétrie devient franche. Enfin, la factorisation par $\frac{N-1}{N^{3}}$ fait apparaître $1+(N -1) = N$
et simplifie une puissance : ne pas laisser la réponse sous la forme non réduite.

**Partie 2 — Question 2 (b)**

**Stratégie.** On généralise le schéma de 2(a). L'événement $(Y = k)$ signifie : les $k - 1$ premiers
tirages ont donné une seule et même couleur, et le $k$-ième tirage donne l'autre couleur — c'est à

cet instant précis qu'on a, pour la première fois, vu les deux couleurs. Deux scénarios symétriques,
incompatibles, chacun de probabilité calculable par indépendance.
**Rédaction.** Soit $k \geq 2$ un entier. On note toujours $p = \frac{1}{N}$ et $q = \frac{N-1}{N}$.

$\bullet$ Description de l'événement. Par définition, $Y$ est le rang du tirage au terme duquel on a obtenu
au moins une rouge et au moins une verte. Dire que $Y = k$, c'est dire que :
— après $k - 1$ tirages, on n'a pas encore les deux couleurs, donc les $k - 1$ premiers tirages ont tous
donné la même couleur;
— au $k$-ième tirage, on obtient l'autre couleur.
Il y a donc exactement deux scénarios possibles :

$(Y = k) = \bigl(\{R_{1} \cap R_{2} \cap \cdot\cdot\}\cdot\{\cap R_{k-1} \cap V_{k}\bigr)\} \cup \bigl(\{V_{1} \cap V_{2} \cap \cdot\cdot\}\cdot\{\cap V_{k-1} \cap R_{k}\bigr)\}.$

scénario « rouges puis verte » scénario « vertes puis rouge »

(On retrouve pour $k = 3$ la décomposition fournie par l'énoncé en 2(a).)
$\bullet$ Incompatibilité. Ces deux événements sont incompatibles : le premier impose $R_{1}$ et le second
$V_{1} = R_{1}$. On peut donc additionner leurs probabilités.
$\bullet$ Indépendance. Les tirages sont effectués avec remise, donc les événements relatifs à des tirages
distincts sont mutuellement indépendants. Chaque scénario est une intersection de $k-1$ événements
de même nature suivis d'un dernier :

$k_{-1} \bigl( \bigr)^{k-1}$
$P\bigl(R_{1} \cap \cdot\cdot\cdot \cap R_{k-1} \cap V_{k}\bigr) = p q = \frac{1}{N} \frac{N - 1}{N} = \frac{N - 1}{N^{k}},$

$k_{-1} \bigl( \bigr)^{k-1}$
$P\bigl(V_{1} \cap \cdot\cdot\cdot \cap V_{k-1} \cap R_{k}\bigr) = q p = \frac{N - 1}{N} \frac{1}{N} = \frac{(N - 1)^{k-1}}{N^{k}}.$

$\bullet$ Conclusion.
$P(Y = k) = \frac{N - 1}{N^{k}} + \frac{(N - 1)^{k-1}}{N^{k}}.$

$\bigl( \bigr)^{k-1}$
$\forall k \geq 2, P(Y = k) = \frac{(N - 1) + (N - 1)^{k-1}}{N^{k}} = \frac{N - 1}{N^{k}} + \frac{N - 1}{N} \frac{1}{N}$

$\square$
Contrôles. Pour $k = 2$ : $P(Y = 2) = \frac{(N-1)+(N-1)}{N^{2}} = \frac{2(N-1)}{N^{2}}$, ce qui est bien $P(R_{1} \cap V_{2})+P(V_{1} \cap$
$R_{2}) = 2pq$. Pour $k = 3$ : $P(Y = 3) = \frac{(N-1)+(N-1)^{2}}{N^{3}} = \frac{(N-1)N}{N^{3}} = \frac{N-1}{N^{2}}$, en accord avec 2(a). Enfin, la
somme de toutes les probabilités vaut $1$, comme il se doit : en utilisant deux séries géométriques de
raisons $\frac{1}{N}$ et $\frac{N-1}{N}$, toutes deux dans $]0,1[$,

$\frac{N-1}{N}$
$\sum_{k\geq2} \frac{N - 1}{N^{k}} = (N - 1) \cdot \frac{1/N^{2}}{1 -} = \frac{1}{N}, \sum_{k\geq2} \frac{(N - 1)^{k-1}}{N^{k}} = \frac{1}{N} \cdot = \frac{N - 1}{N},$
$\frac{1}{N} 1 - \frac{N-1}{N}$

et $\frac{1}{N} + \frac{N-1}{N} = 1$.

$k - 1$ tirages « rouge », probabilité $p^{k-1}$ rang $k$

scénario 1 R R R R $\cdot\cdot\cdot$ R V $\times q$

scénario 2 V V V V $\cdot\cdot\cdot$ V R $\times p$

$k - 1$ tirages « verte », probabilité $q^{k-1}$

**Figure 7** – Les deux seuls scénarios réalisant $(Y = k)$ : une couleur unique pendant $k - 1$ tirages,
puis un basculement au $k$-ième. Ils sont incompatibles (ils diffèrent dès le premier tirage), ce qui
autorise l'addition des probabilités.

$\frac{k 2 3 4 5 6}{P Y = k pour N = 3 0,4444 0,2222 0,1235 0,0741 0,0466}$

$\left( \right)$
$P Y = k$ pour $N = 4 0,3750 0,1875 0,1172 0,0820 0,0601$
$P(Y = k)$ pour $N = 10 0,1800 0,0900 0,0737 0,0656 0,0590$

**Table 3** – Valeurs approchées de $P(Y = k) = \frac{(N - 1) + (N - 1)^{k-1}}{N^{k}}$. Plus $N$ est grand, plus la

masse se déplace vers les grandes valeurs de $k$ : il faut attendre longtemps l'unique boule rouge.

$N = 3$
$0.4 N = 4$
$) N = 10$
$k$
$=$
$Y( 0.2$
$P$

$0$
$2 3 4 5 6 7 8$
$k$

**Figure 8** – Diagramme en bâtons de la loi de $Y$ pour trois valeurs de $N$. La décroissance est
d'autant plus lente que $N$ est grand : le terme $\bigl(\frac{N-1}{N}\bigr)^{k-1} \frac{1}{N}$, qui correspond au scénario « on ne voit
que du vert », domine et décroît de plus en plus lentement.

**Remarque.** Hors question, mais éclairant pour vérifier la cohérence : le scénario « vertes puis
rouge » signifie que le rang de la première rouge suit une loi géométrique de paramètre $p = \frac{1}{N}$,
et le scénario « rouges puis verte » que le rang de la première verte suit une loi géométrique de
paramètre $q = \frac{N-1}{N}$. On a donc $Y = min(T_{R},T_{V} )$ où $T_{R}$ et $T_{V}$ sont ces deux temps d'attente —
dont l'un vaut nécessairement $1$. Cela redonne, pour les curieux, $E(Y ) = \frac{1}{p} + \frac{1}{q} -p-q$ ; par exemple
$E(Y ) = 3 + \frac{3}{2} - \frac{1}{3} - \frac{2}{3} = 3,5$ pour $N = 3$, valeur cohérente avec le tableau 3. Ce calcul n'est pas
demandé et ne doit pas remplacer la réponse à la question posée.

**Commentaire du correcteur.** C'est la question la plus exigeante du sujet, pour trois raisons.
Premièrement, la description de l'événement. Il faut voir que $(Y = k)$ impose une monochromie
sur les $k - 1$ premiers tirages, et pas seulement « pas de rouge avant $k$ ». Une copie qui ne retient
que le scénario « vertes puis rouge » oublie la moitié de la probabilité : c'est l'erreur dominante,

encouragée par l'intuition que la rouge est « la boule rare » — mais rien n'interdit de tirer la rouge
en premier, auquel cas c'est la verte qu'on attend.
Deuxièmement, le domaine de validité. La formule est donnée pour $k \geq 2$, et c'est essentiel :
$Y = 1$ est impossible (un seul tirage ne peut pas fournir deux couleurs), donc $P(Y = 1) = 0$ et
$Y (\Omega) = \{2,3,4,...\}$. Appliquer la formule en $k = 1$ donnerait $\frac{(N-1)+1}{N} = 1$, absurde; il faut donc
respecter la restriction. Le préciser en une phrase est un bon réflexe.
Troisièmement, la justification des deux opérations. Comme en 2(a), l'addition repose sur l'incompatibilité et la multiplication sur l'indépendance — et l'indépendance elle-même repose sur la
remise. Les trois maillons doivent être écrits; c'est exactement ce que la partie 2 teste, par contraste
avec la partie 1 où, sans remise, aucun produit de ce type n'était licite.
Un dernier conseil de méthode : la vérification $\sum_{k\geq2} P(Y = k) = 1$ n'est pas exigée, mais tester la
formule sur $k = 2$ et $k = 3$ (où l'on connaît déjà la réponse) prend trois lignes et sécurise entièrement
le résultat.
## Bilan méthodologique

Trois enseignements transversaux se dégagent de ce sujet, indépendamment des réponses.

— **Le changement de variable est un changement de point de vue, pas un truc de calcul.**
Dans l'exercice d'algèbre, poser $Y = P^{-1}XP$ ne raccourcit pas les calculs de façon mécanique :
cela remplace une équation dans une base quelconque par la même équation dans une base de
vecteurs propres, où elle se découple entièrement. La question 4 est le pivot; les questions 5 et 6
n'en sont que des applications. Il faut donc y consacrer le temps nécessaire et la rédiger avec les
deux implications.
— **Encadrer avant de conclure.** Dans l'exercice d'analyse, aucune des questions 3, 4 et 5 ne
calcule quoi que ce soit : elles installent un encadrement $0 \leq I_{n} \leq \frac{e}{n+1}$ qui, seul, permet de
conclure à la limite. Une majoration ne donne cependant jamais un équivalent : c'est la relation
de récurrence de 6(a), et elle seule, qui fournit $I_{n} \sim e/n$. Distinguer « ce qui borne » de « ce qui
décrit précisément » est la compétence évaluée.
— **Avec ou sans remise, ce n'est pas le même monde.** L'exercice de probabilités juxtapose
volontairement les deux régimes. Sans remise, l'urne change à chaque tirage, les événements ne
sont pas indépendants, il faut la formule des probabilités composées, et le nombre de tirages est
borné. Avec remise, l'urne est constante, les tirages sont indépendants, on multiplie librement des
probabilités, et le temps d'attente est non borné. Écrire lequel des deux régimes on est en train
de manipuler, avant chaque calcul, évite l'essentiel des erreurs.

Ce document est une copie IA produite sans accès au rapport du jury de la session 2026 : les commentaires méthodologiques n'engagent que l'analyse intrinsèque de l'énoncé.
