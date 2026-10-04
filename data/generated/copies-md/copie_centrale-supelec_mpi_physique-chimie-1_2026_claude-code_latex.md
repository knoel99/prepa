# Copie — Physique-chimie 1

Concours Centrale-Supélec, session 2026 — filière MPI
Modélisation et mesure de l'effet Casimir

**Avertissement.** Le rapport du jury de la session 2026 n'est pas publié (parution attendue à
l'automne). Ce document a été rédigé à partir du seul énoncé et du programme officiel de physiquechimie de la filière MPI (arrêté de 2021) : aucune statistique, aucune attente et aucune citation
ne sont attribuées ici à un jury. Les blocs « Commentaire du correcteur » signalent les pièges
intrinsèques de chaque question et les points du programme mobilisés.

**Thème et fil directeur.** L'effet Casimir est l'attraction entre deux miroirs neutres placés dans
le vide, conséquence de l'énergie de point zéro du champ électromagnétique. Le sujet le construit
en trois temps. La **partie A** est purement classique : on établit la pression de radiation sur un
conducteur parfait, par un bilan de force sur les courants surfaciques puis par un bilan de quantité
de mouvement des photons, et on quantifie les modes d'une cavité plan-plan. La **partie B** greffe la
mécanique quantique : l'inégalité de Heisenberg donne l'énergie $\hslash\omega_{0}/2$ de l'oscillateur harmonique,
transposée par analogie à chaque mode du champ ; la somme des $\hslash\omega/2$ diverge, et c'est la différence
entre la somme discrète (cavité) et l'intégrale continue (espace libre) qui reste finie : c'est l'énergie de
Casimir. La **partie C** confronte cette prédiction à l'expérience : géométrie sphère-plan, correction
de température, conductivité finie des miroirs, et enfin la détection interférométrique d'une déflexion
de micro-levier au picomètre.
Un même geste revient d'un bout à l'autre : une divergence n'est pas une catastrophe si l'on
ne mesure jamais qu'une différence. Les troncatures à $n_{0}$ modes, la soustraction $E(a) - E_{\infty}$ et la
renormalisation de Richardson mentionnée en partie B ne sont que trois versions de cette même idée.

**Carte stratégique (fondée sur la structure du sujet, non sur un barème).** Le sujet compte
43 questions réparties en trois parties « relativement indépendantes » que l'énoncé recommande
d'aborder dans l'ordre, et il précise que « tout résultat intermédiaire fourni par l'énoncé peut être
admis pour poursuivre la composition » : les résultats encadrés dans les questions Q2, Q8, Q17
( $E(a)$), Q22–Q24 et la formule de $F_{sp}$ sont donc des points d'entrée qui permettent de traiter la
suite même en cas de blocage.

• **Q1 à Q11** (partie A) : électromagnétisme de MPI pur — onde stationnaire devant un conducteur
parfait, relations de passage, densité de courant surfacique, quantification des modes. Aucune
connaissance extérieure n'est requise ; c'est la porte d'entrée naturelle.
• **Q12 à Q16** : mécanique quantique de MPI (équation de Schrödinger stationnaire, normalisation,
valeurs moyennes) plus une minimisation de fonction d'une variable. Q13 et Q14 sont des questions
de rigueur (parité, intégration par parties), Q16 une étude de fonction.
• **Q17 à Q25** : le cœur du sujet. Q18 exige d'identifier la densité de modes $\rho_{kz} = a\tilde/\pi$, qui n'est
pas donnée ; Q21 est la question d'informatique (méthode des rectangles) ; Q22 se lit sur la figure
2 (pente $-3$) ; Q24 est une analyse dimensionnelle.
• **Q26 à Q30** : exploitation de figures et ordres de grandeur. Q28 et Q30 sont des applications
numériques à mener jusqu'au bout et à confronter aux figures 4 et 6.

• **Q31 à Q37** : le modèle du plasma, question de cours de MPI (« ondes électromagnétiques dans
un plasma ») — la partie la plus mécanique du sujet.
• **Q38 à Q43** : lecture d'asymptote en log-log, discussion expérimentale, puis l'interférométrie en
quadrature de phase, où tout est fourni par l'énoncé et où seule la manipulation soigneuse des
amplitudes complexes est en jeu.

Quatre questions ont leur numéro souligné dans l'énoncé et demandent une prise d'initiative : **Q9**
(bilan de quantité de mouvement photonique), **Q27** (estimation géométrique sphère-plan), **Q38**
(exposant asymptotique) et **Q42** (interprétation géométrique du contraste complexe). Pour celleslà, l'énoncé demande explicitement « d'expliciter clairement la démarche, les choix, ainsi que les
illustrer, le cas échéant, par un schéma » : on y rédige la démarche avant le résultat.
## Partie A — Étude d'une cavité en électromagnétisme classique

**I — Pression de radiation sur un conducteur parfait**
### Q1

**Stratégie.** Le conducteur est parfait : les champs y sont nuls. La relation de passage sur $E\vec$, avec
une densité surfacique de charge nulle (donnée de l'énoncé), impose donc la continuité de $E\vec$ en $z = 0$,
donc son annulation en $z = 0^{-}$. L'onde incidente seule ne peut satisfaire cette condition : il faut lui
superposer une onde réfléchie, dont la forme est entièrement dictée par cette condition à la limite.

**Rédaction.** Le milieu 1 est le vide ( $z < 0$), le milieu 2 le conducteur ( $z > 0$) ; $\vec{n}_{12} = \vec{e}_{z}$. La
relation de passage donne

$E\vec_{2} - E\vec_{1} = \frac{\sigma(M)}{\epsilon_{0}} \vec{e}_{z} = \vec0$ puisque $\sigma = 0,$

et $E\vec_{2} = \vec0$ à l'intérieur du conducteur parfait : le champ total est donc nul en $z = 0^{-}$, à tout instant
:
$E\vec(z = 0^{-},t) = \vec0 \forall t.$

Or $E\vec_{i}(0,t) = E_{0} cos(\omega t)\vec{e}_{x} /= \vec0$. Le champ dans $z < 0$ ne peut donc pas se réduire à l'onde incidente
: il existe nécessairement une onde réfléchie $E\vec_{r}$ telle que $E\vec_{r}(0,t) = -E_{0} cos(\omega t)\vec{e}_{x}$ pour tout $t$.
Cette égalité, valable à tout instant, impose deux choses : la dépendance temporelle de $E\vec_{r}$ en
$z = 0$ est sinusoïdale de pulsation $\omega$ — donc l'onde réfléchie a la **même pulsation** que l'onde incidente
; et sa direction en $z = 0$ est $\vec{e}_{x}$ — donc le **même état de polarisation** rectiligne selon $\vec{e}_{x}$.
L'onde réfléchie se propage dans le sens $-\vec{e}_{z}$ (elle s'éloigne du conducteur), avec $\vec k_{r} = -\frac{\omega}{c}\vec{e}_{z}$,

$A$ et $c$ e $o$ s $s$ t $\bigl(\omega$ p $($ l $t$ an $+$ e $z$ p$/$ r $c$ o$)$ g $+$ re $\varphi$ ss $\bigr)$ i $\vec{e}$ ve ;ml'oidneonchtirfiocmataitoinqueen d $z$ a $=$ ns $0$ ledovnidnee. $A$ S $c$ o $o$ n $s(\omega$ ch $t$ a $+$ m $\varphi$ p$)$ e $=$ st$-$ d $E$ onc $co$ d $s($ e $\omega$ l $t$ a$)$,fsoorimt e $AE\vec=_{r}E=$

$x 0 0$
et $\varphi = \pi$ (ou $A = -E_{0}$, $\varphi = 0$) :

$E\vec_{r}(M,t) = -E_{0} cos\Bigl(\omega \Bigl(t + \frac{z}{c}\Bigr)\Bigr)\vec{e}_{x} (z < 0).$

$\square$

**Commentaire du correcteur.** Trois points font la différence. (i) Il faut justifier l'existence de
l'onde réfléchie avant d'en écrire l'expression : c'est ce que demande le verbe « justifier ». (ii)
L'hypothèse $\sigma = 0$ est fournie par l'énoncé et doit être citée — sans elle, seule la composante
tangentielle de $E\vec$ serait continue (ce qui suffirait ici, $E\vec$ étant tangentiel, mais l'argument doit être
écrit). (iii) Le signe du vecteur d'onde réfléchi : l'argument doit être $\omega(t + z/c)$, et non $\omega(t - z/c)$,
sous peine de décrire une onde qui repart vers le conducteur. Le déphasage de $\pi$ à la réflexion sur
un conducteur parfait est un résultat à connaître, mais il se redémontre ici en deux lignes par la
condition aux limites.
### Q2

**Stratégie.** On somme les deux champs et on transforme la différence de cosinus en produit. C'est
la signature d'une onde stationnaire : les variables $z$ et $t$ se séparent.

**Rédaction.** Pour $z < 0$,
$E\vec(M,t) = E\vec_{i} + E\vec_{r} = E_{0} \Bigl[cos\Bigl(\omega t - \frac{\omega z}{c}\Bigr) - cos\Bigl(\omega t + \frac{\omega z}{c}\Bigr)\Bigr]\vec{e}_{x}.$

Avec $cosp - cosq = -2sin \frac{p + q}{2} sin \frac{p - q}{2}$, en posant $p = \omega t - \omega z/c$ et $q = \omega t + \omega z/c$ : $\frac{p + q}{2} = \omega t$

et $\frac{p - q}{2} = -\frac{\omega z}{c}$, d'où

$cosp - cosq = -2sin(\omega t)sin\Bigl(-\frac{\omega z}{c}\Bigr) = 2sin\Bigl(\frac{\omega z}{c}\Bigr)sin(\omega t).$

Donc $\Bigl( \Bigr)$
$E\vec(M,t) = 2E_{0} sin \frac{\omega z}{c} sin(\omega t)\vec{e}_{x}, E_{0t} = 2E_{0}.$

On vérifie $E\vec(0,t) = \vec0$ : la condition aux limites est bien satisfaite. $\square$

**Commentaire du correcteur.** L'erreur de signe dans la formule de factorisation est le seul piège
: elle donnerait $E_{0t} = -2E_{0}$, en contradiction avec la forme imposée par l'énoncé. Un contrôle
immédiat évite la faute : au voisinage de $z = 0^{-}$, $sin(\omega z/c) < 0$ et le champ total doit être opposé
atruadchuaitmlep dinocuibdleenmte(nqtuidv'aamutpl $\approx$ itu $Ed^{0}$ e $c$ a $o$ u $s\omega$ n $t$ iveenau $z$ d $\rightarrow$ es $0v^{-}$ e)nt—resle,scadreaucxtésriigsntieqsuseodnte cl'oohnédreensttsa.tiLoennfaacirtee.ur $2$
### Q3

**Stratégie.** Deux voies équivalentes : superposer les champs magnétiques des deux ondes planes
progressives (avec $B\vec = \vec k \wedge E\vec/\omega$ pour chacune séparément), ou intégrer l'équation de Maxwell-
Faraday. On fait la première et on vérifie par la seconde.

$\vec$
**Rédaction.** Pour une opphm dans le vide, $B\vec = \frac{k \wedge E\vec}{\omega}$.

Onde incidente ( $\vec k_{i} = \frac{\omega}{c}\vec{e}_{z}$) : $B\vec_{i} = \frac{1}{c} \vec{e}_{z} \wedge E_{0} cos\bigl(\omega(t - z/c)\bigr)\vec{e}_{x} = \frac{E_{0}}{c} cos\bigl(\omega \bigl(t - \frac{z}{c}\bigr)\bigr)\vec{e}_{y}$.

Onde réfléchie ( $\vec k_{r} = -\frac{\omega}{c}\vec{e}_{z}$) : $B\vec_{r} = -\frac{1}{c} \vec{e}_{z} \wedge \bigl(-E_{0} cos\bigl(\omega(t + z/c)\bigr)\vec{e}_{x}\bigr) = \frac{E_{0}}{c} cos\bigl(\omega \bigl(t + \frac{z}{c}\bigr)\bigr)\vec{e}_{y}$.

En sommant et en utilisant $cosp + cosq = 2cos \frac{p + q}{2} cos \frac{p - q}{2}$ :

$B\vec(M,t) = \frac{2E_{0}}{c} cos\Bigl(\frac{\omega z}{c}\Bigr)cos(\omega t)\vec{e}_{y} (z < 0).$

Vérification par Maxwell-Faraday. $E\vec = E_{x}(z,t)\vec{e}_{x}$ donne $-r\rightarrow otE\vec = \frac{\partial E_{x}}{\partial z} (\vec{e}_{z} \wedge \vec{e}_{x}) = \frac{\partial E_{x}}{\partial z}\vec{e}_{y}$, et

$\frac{\partial E_{x}}{\partial z} = \frac{2E_{0}\omega}{c} cos\bigl(\frac{\omega z}{c}\bigr)sin(\omega t)$. Ainsi $\frac{\partial B\vec}{\partial t} = --r\rightarrow otE\vec = -\frac{2E_{0}\omega}{c} cos\bigl(\frac{\omega z}{c}\bigr)sin(\omega t)\vec{e}_{y}$, dont une primitive

est bien $\frac{2E_{0}}{c} cos\bigl(\frac{\omega z}{c}\bigr)cos(\omega t)\vec{e}_{y}$ (la constante d'intégration, champ statique, est nulle). $\square$

).a. $2E_{0} c_{\vert B\vert max(z) = 2E0 \vert cos(\omega z/c)\vert}^{\vert E\vert max(z) = 2E0 \vert sin(\omega z/c)\vert} c^{onducteur}$

u(
se
du $E_{0}$
til
p
m
a
$0$
$-1 -0.75 -0.5 -0.25 0$
$z/\lambda$

Figure 1: Enveloppes de l'onde stationnaire devant le conducteur parfait ( $\lambda = 2\pi c/\omega$). Le champ
électrique présente un nœud en $z = 0$ (surface du conducteur), le champ magnétique un ventre : les
deux sont en quadrature dans l'espace et dans le temps.

**Commentaire du correcteur.** La faute classique consiste à appliquer $B\vec = \vec k \wedge E\vec/\omega$ à l'onde
stationnaire : cette relation ne vaut que pour une onde plane progressive. Il faut construire $B\vec_{i}$
et $B\vec_{r}$ séparément, puis sommer. Deux contrôles gratuits : $E\vec$, $B\vec$ et la direction de propagation
forment un trièdre direct pour chaque onde progressive ; et $B\vec$ possède un ventre là où $E\vec$ a un nœud
(quadrature spatiale), ainsi qu'une quadrature temporelle ( $cos\omega t$ contre $sin\omega t$) — signature d'une
onde stationnaire.
### Q4

**Stratégie.** Application directe de la densité volumique d'énergie électromagnétique $u_{em} = \frac{\epsilon0E^{2}}{2} +$
$\frac{B^{2}}{2\mu0}$, puis moyenne temporelle en utilisant $\langle sin^{2} \omega t\rangle = \langle cos^{2} \omega t\rangle = 1/2$. La relation $\epsilon_{0}\mu_{0}c^{2} = 1$ permet
de tout exprimer avec $\epsilon_{0}$ et $E_{0}$.

**Rédaction.**

$\frac{\epsilon_{0}E}{2}^{2} = 2\epsilon_{0}E_{0}^{2} sin^{2}\Bigl(\frac{\omega z}{c}\Bigr)sin^{2}(\omega t), \frac{B^{2}}{2\mu_{0}} = \frac{4E_{0}}{2\mu_{0}c^{2}}^{2} cos^{2}\Bigl(\frac{\omega z}{c}\Bigr)cos^{2}(\omega t) = 2\epsilon_{0}E_{0}^{2} cos^{2}\Bigl(\frac{\omega z}{c}\Bigr)cos^{2}(\omega t),$

en utilisant $\frac{1}{\mu_{0}c^{2}} = \epsilon_{0}$. D'où

$u_{em}(z,t) = 2\epsilon_{0}E_{0}^{2} \Bigl[sin^{2}\Bigl(\frac{\omega z}{c}\Bigr)sin^{2}(\omega t) + cos^{2}\Bigl(\frac{\omega z}{c}\Bigr)cos^{2}(\omega t)\Bigr].$

Les moyennes temporelles $\langle sin^{2} \omega t\rangle = \langle cos^{2} \omega t\rangle = \frac{1}{2}$ donnent, la partie spatiale sortant de la moyenne
temporelle :

$\langle u_{em}\rangle = 2\epsilon_{0}E_{0}^{2} \times \frac{1}{2} \Bigl[sin^{2}\Bigl(\frac{\omega z}{c}\Bigr) + cos^{2}\Bigl(\frac{\omega z}{c}\Bigr)\Bigr] =\Rightarrow \langle u_{em}\rangle = \epsilon_{0}E_{0}^{2}$

— uniforme dans tout le demi-espace $z < 0$. $\square$

**Commentaire du correcteur.** Le résultat notable est l'uniformité spatiale de $\langle u_{em}\rangle$ : les nœuds
du champ électrique sont exactement compensés par les ventres du champ magnétique. Il faut le
signaler, car c'est ce qui rendra la relation $P_{rad} = \langle u_{em}\rangle$ de la Q8 non ambiguë (pas de dépendance
en $z$). Piège de calcul : oublier le carré du facteur $2$, ou écrire $B^{2}/(2\mu_{0})$ avec $\mu_{0}$ au numérateur.
Contrôle d'homogénéité : $\epsilon_{0}E_{0}^{2}$ s'exprime bien en $F \cdot m^{-1} \cdot V^{2} \cdot m^{-2} = J \cdot m^{-3}$.
### Q5

**Stratégie.** La relation de passage sur $B\vec$ fait apparaître $\vec{\jmath}_{s}$ ; il suffit de l'écrire entre le vide ( $z = 0^{-}$)
et le conducteur ( $z = 0^{+}$), où $B\vec = \vec0$, et d'inverser le produit vectoriel en postulant la direction de
$\vec{\jmath}_{s}$ imposée par la symétrie du problème.

**Rédaction.** Avec $\vec{n}_{12} = \vec{e}_{z}$ (du vide vers le conducteur), $B\vec_{2} = B\vec(0^{+},t) = \vec0$ et $B\vec_{1} = B\vec(0^{-},t) =$
$\frac{2E_{0}}{c} cos(\omega t)\vec{e}_{y}$ (Q3) :

$\vec0 - \frac{2E_{0}}{c} cos(\omega t)\vec{e}_{y} = \mu_{0}\vec{\jmath}_{s}(t) \wedge \vec{e}_{z}.$

Le courant surfacique est engendré par le champ électrique tangentiel, dirigé selon $\vec{e}_{x}$ : on cherche
donc $\vec{\jmath}_{s} = j_{s}(t)\vec{e}_{x}$. Alors $\vec{\jmath}_{s} \wedge \vec{e}_{z} = j_{s} (\vec{e}_{x} \wedge \vec{e}_{z}) = -j_{s}\vec{e}_{y}$, et l'égalité précédente devient $-\mu_{0}j_{s} =$
$-\frac{2E_{0}}{c} cos(\omega t)$, soit $j_{s} = \frac{2E_{0}}{\mu_{0}c} cos(\omega t) = 2\epsilon_{0}cE_{0} cos(\omega t)$ puisque $\frac{1}{\mu_{0}c} = \epsilon_{0}c$. Finalement

$\vec{\jmath}_{s}(t) = 2\epsilon_{0} cE_{0} cos(\omega t)\vec{e}_{x}.$

$\square$

**Commentaire du correcteur.** Deux pièges. (i) Le sens de $\vec{n}_{12}$ : il va du milieu 1 vers le milieu
2 ; l'inverser change le signe de $\vec{\jmath}_{s}$ et, in fine, retournerait la force de la Q7. (ii) Le produit vectoriel
$\vec{e}_{x} \wedge\vec{e}_{z} = -\vec{e}_{y}$ (et non $+\vec{e}_{y}$) : c'est la seule erreur de signe possible ici, et elle se détecte en vérifiant
que la puissance cédée au conducteur reste nulle. Noter que $\vec{\jmath}_{s}$ est en phase avec le champ magnétique
de surface et non avec le champ électrique, qui est nul en $z = 0$ : ce sont les charges de conduction
en surface, et non un champ électrique interne, qui portent le courant.
### Q6

**Stratégie.** Le champ « vu » par l'élément $dS$ est le champ total privé de la contribution que $dS$
crée lui-même (un élément de courant ne s'exerce pas de force sur lui-même). On retranche donc
$B\vec_{dS}$ du champ total, des deux côtés du plan, et l'on vérifie que le résultat est bien continu — c'est
le contrôle de cohérence de la question.

**Rédaction.** Avec $\vec{\jmath}_{s} = j_{s}\vec{e}_{x}$ et $\vec{\jmath}_{s} \wedge \vec{e}_{z} = -j_{s}\vec{e}_{y}$, les expressions admises donnent

$B\vec_{dS}(0^{-},t) = -\frac{\mu_{0}}{2} \vec{\jmath}_{s} \wedge \vec{e}_{z} = \frac{\mu_{0}j_{s}}{2}\vec{e}_{y} = \frac{\mu_{0}}{2} 2\epsilon_{0}cE_{0} cos(\omega t)\vec{e}_{y} = \frac{E_{0}}{c} cos(\omega t)\vec{e}_{y},$

en utilisant $\mu_{0}\epsilon_{0}c = 1/c$ ; et symétriquement $B\vec_{dS}(0^{+},t) = -\frac{E_{0}}{c} cos(\omega t)\vec{e}_{y}$.

Le champ résultant de tout sauf de $dS$ est $B\vec^{\ast} = B\vec - B\vec_{dS}$ :

$B\vec^{\ast}(0^{-},t) = \frac{2E_{0}}{c} cos(\omega t)\vec{e}_{y} - \frac{E_{0}}{c} cos(\omega t)\vec{e}_{y} = \frac{E_{0}}{c} cos(\omega t)\vec{e}_{y},$

$B\vec^{\ast}(0^{+},t) = \vec0 - \bigl(-\frac{E_{0}}{c} cos(\omega t)\vec{e}_{y}\bigr) = \frac{E_{0}}{c} cos(\omega t)\vec{e}_{y}.$

Les deux expressions coïncident :

$B\vec^{\ast}(z \rightarrow 0^{\pm},t) = \frac{E_{0}}{c} cos(\omega t)\vec{e}_{y}$

— le champ « extérieur » à $dS$ est continu à la traversée de $dS$, comme il se doit puisque la
$d_{\frac{1}{2}}$ i $\bigl($ s $B$ c $\vec$ o $($ n $0t_{-}$ in$)$ u $+$ it $B$ é $\vec$ d $(0u_{+}$ c$)$ h $\bigr)$ a.mp total était précisément due aux courants de $dS$. C'est exactement la moyenn $\square$ e

**Commentaire du correcteur.** La continuité de $B\vec^{\ast}$ n'est pas un hasard : elle justifie a posteriori
la construction et doit être signalée, car c'est elle qui rend la force de la Q7 bien définie (sinon, quel
champ choisir, celui de gauche ou celui de droite ?). L'erreur à éviter est d'utiliser le champ total
$B\vec(0^{-})$ dans la force : on obtiendrait une pression double de la bonne valeur.
### Q7

**Stratégie.** La force de Laplace surfacique sur une nappe de courant s'écrit $dF\vec = \vec{\jmath}_{s} \wedge B\vec^{\ast} dS$ ; $B\vec^{\ast}$
est le champ extérieur à l'élément, déterminé en Q6.

**Rédaction.**
$dF\vec = \bigl(\vec{\jmath}_{s} dS\bigr) \wedge B\vec^{\ast} = 2\epsilon_{0}cE_{0} cos(\omega t) \frac{E_{0}}{c} cos(\omega t)(\vec{e}_{x} \wedge \vec{e}_{y})dS,$

soit, avec $\vec{e}_{x} \wedge \vec{e}_{y} = \vec{e}_{z}$,

$dF\vec = 2\epsilon_{0}E_{0}^{2} cos^{2}(\omega t)dS \vec{e}_{z}, \langle dF\vec\rangle = \epsilon_{0}E_{0}^{2} dS \vec{e}_{z}.$

$\square$

$B\vec^{\ast} \Vert \vec{e}y$
vide ( $z < 0$) $dS$ (point $P$)
$x$
$\vec{\jmath s} \langle dF\vec\rangle = \epsilon0E_{0}^{2} dS \vec{e}z$

$z c^{onducteur} p^{arfait} (^{z} > 0^{)}$

Figure 2: Bilan de force sur l'élément $dS$ : le courant surfacique $\vec{\jmath}_{s}$ (selon $\vec{e}_{x}$) placé dans le champ
extérieur $B\vec^{\ast}$ (selon $\vec{e}_{y}$, sortant du plan de figure) subit une force selon $+\vec{e}_{z}$, dirigée du vide vers le
conducteur : l'onde pousse le miroir.

**Commentaire du correcteur.** Deux exigences. (i) Utiliser $B\vec^{\ast}$, pas $B\vec$ : c'est tout l'objet de la
Q6, et employer $B\vec(0^{-})$ double le résultat. (ii) Ne pas moyenner avant de multiplier : $\langle\vec{\jmath}_{s}\rangle = \vec0$ et
$\langle B\vec^{\ast}\rangle = \vec0$, alors que $\langle\vec{\jmath}_{s} \wedge B\vec^{\ast}\rangle /= \vec0$ — la moyenne d'un produit n'est pas le produit des moyennes.
C'est l'erreur qui fait disparaître la pression de radiation. Le signe final ( $+\vec{e}_{z}$, donc une poussée sur
le conducteur, dans le sens de propagation de l'onde incidente) est un contrôle physique immédiat.
### Q8

**Stratégie.** Il suffit de rapporter la force moyenne à l'unité de surface et de la comparer à $\langle u_{em}\rangle$
obtenu en Q4.

**Rédaction.** La force moyenne est normale au plan ( $+\vec{e}_{z}$), proportionnelle à $dS$ et indépendante de
la position de $P$ sur le plan : elle s'interprète donc comme une pression exercée par le rayonnement
sur le conducteur, de valeur
$P_{rad} = \frac{\Vert\langle dF\vec\rangle\Vert}{dS} = \epsilon_{0}E_{0}^{2}.$

Or la Q4 a donné $\langle u_{em}\rangle = \epsilon_{0}E_{0}^{2}$, uniforme dans $z < 0$. Donc

$P_{rad} = \langle u_{em}\rangle.$

$\square$

**Commentaire du correcteur.** La question est courte, mais elle exige les trois éléments qui font
qu'une force est une pression : la normalité à la surface, la proportionnalité à $dS$, et l'uniformité
(aucun point du plan n'est privilégié). Une copie qui se contente d'écrire $P = F/S$ sans ces
vérifications répond à côté du verbe « montrer ». Il faut aussi remarquer que $\langle u_{em}\rangle$ compte les
photons incidents et réfléchis : c'est ce qui sera confirmé à la question suivante.
### Q9

**Stratégie.** (Question à prise d'initiative.) On mène un bilan de quantité de mouvement sur le
système $\{$ photons incidents $\}$ pendant $dt$, sur une surface $dS$. Trois étapes : quantité de mouvement
échangée par un photon lors du choc ; nombre de photons frappant $dS$ pendant $dt$ ; passage à la
pression.

**Rédaction.** (a) Choc d'un photon. Le photon incident a la quantité de mouvement $\vec{p}_{i} = \frac{\hslash\omega}{c}\vec{e}_{z}$

et l'énergie $\hslash\omega$. Le choc est élastique : l'énergie du photon est conservée, donc sa pulsation aussi,
donc la norme de sa quantité de mouvement également, $\Vert\vec{p}_{f}\Vert = \hslash\omega/c$. Le plan étant parfaitement
réfléchissant et l'incidence normale, le photon repart selon $-\vec{e}_{z}$ : $\vec{p}_{f} = -\frac{\hslash\omega}{c}\vec{e}_{z}$. La conservation de

la quantité de mouvement du système $\{$ photon, plan $\}$ donne, pour la quantité de mouvement cédée
au plan par un photon,
$\delta\vec{p} = \vec{p}_{i} - \vec{p}_{f} = \frac{2\hslash\omega}{c} \vec{e}_{z}.$

(b) Nombre de photons. Les photons incidents ont la densité volumique $n_{\gamma}$ et la vitesse $c\vec{e}_{z}$.
Pendant $dt$, ceux qui atteignent $dS$ sont ceux contenus dans le cylindre de base $dS$ et de hauteur
$cdt$, soit $N = n_{\gamma} cdtdS$ photons.
(c) Bilan. La quantité de mouvement cédée au plan par unité de temps et de surface vaut donc

$\frac{N \delta p\vec}{dtdS} = n_{\gamma}c \times \frac{2\hslash\omega}{c} \vec{e}_{z} = 2n_{\gamma}\hslash\omega\vec{e}_{z}.$

Par le théorème de la quantité de mouvement appliqué au plan, ce flux est la force par unité de
surface subie par le plan, c'est-à-dire la pression de radiation : $P_{rad} = 2n_{\gamma}\hslash\omega$.
Or la densité volumique d'énergie associée aux photons incidents vaut $u_{inc} = n_{\gamma}\hslash\omega$, et le faisceau
réfléchi a la même densité de photons (réflexion totale) donc la même densité d'énergie $u_{rf} = n_{\gamma}\hslash\omega$.
La densité volumique d'énergie totale devant le miroir est $u = u_{inc} + u_{rf} = 2n_{\gamma}\hslash\omega$, d'où

$P_{rad} = u_{inc} + u_{rf} = u.$

Commentaire. On retrouve exactement le résultat de la Q8, $P_{rad} = \langle u_{em}\rangle$ : les descriptions
ondulatoire et corpusculaire donnent la même pression. La cohérence est complète, car la Q4 a
montré que $\langle u_{em}\rangle = \epsilon_{0}E_{0}^{2}$ compte bien les deux ondes (l'onde incidente seule porterait $\epsilon_{0}E_{0}^{2}/2$). Le
facteur $2$ est la signature de la réflexion : un absorbeur parfait ne recevrait que $P_{rad} = u_{inc}$. $\square$

**Commentaire du correcteur.** La question est repérée comme demandant de l'initiative, et
l'énoncé impose de « détailler la démarche » : les trois étapes (a), (b), (c) doivent apparaître
explicitement, le cylindre de collection compris. Deux pièges classiques : oublier le facteur $2$ de
la réflexion (on écrit $\delta p = \hslash\omega/c$ au lieu de $2\hslash\omega/c$), et confondre la densité volumique de photons
$n_{\gamma}$ avec un flux surfacique — le passage de l'une à l'autre est précisément le facteur $c$. Enfin, «
commenter » demande une phrase de comparaison explicite avec la Q8, pas seulement un résultat.

**II — Champ électromagnétique dans une cavité plane délimitée par deux plans**
**conducteurs**
### Q10

**Stratégie.** La condition en $z = 0$ est déjà satisfaite par la forme de la Q2 ; il reste à écrire la
même condition sur le second conducteur en $z = -a$, ce qui quantifie $\omega$.

**Rédaction.** Le raisonnement de la Q1 s'applique à chacun des deux conducteurs parfaits : le
champ électrique, tangentiel à leurs surfaces, doit s'annuler en $z = 0$ et en $z = -a$ (les champs sont
nuls dans les conducteurs et la relation de passage, avec $\sigma = 0$, impose la continuité). Le champ dans
la cav $\vec$ ité est supe $\Bigl($ rposi $\Bigr)$ tion d'ondes se propageant selo $\vec$ n $\pm\vec{e}_{z}$, d $\vec$ onc de la forme stationnaire établie en
Q2 : $E = E_{0t} sin \frac{\omega z}{c} sin(\omega t)\vec{e}_{x}$, qui satisfait déjà $E(0,t) = 0$.

En $z = -a$ : $E_{0t}\Bigl(sin\Bigl(-\Bigr) \frac{\omega a}{c}\Bigr)sin(\omega t) = 0$ pour tout $t$. Pour une solution non identiquement nulle

( $E_{0t} /= 0$), il faut $sin \frac{\omega a}{c} = 0$, c'est-à-dire

$\frac{\omega a}{c} = n\pi, n \in \mathbb{Z} =\Rightarrow \omega_{n} = \frac{n\pi c}{a}, n \in \mathbb{N}^{\ast}.$

On écarte $n = 0$ (champ identiquement nul, pas de mode) et les entiers négatifs (qui donnent la même
onde stationnaire à un signe global près). Les pulsations sont donc discrètes, indexées par $n > 0$ : à
chaque $n$ correspond un mode propre de la cavité, de pulsation spatiale $k_{z,n} = \omega_{n}/c = n\pi/a$. $\square$

$n = 1 n = 2 n = 3$

$E_{x}$ (u.a.)

$\frac{z/a}{-1 -0.75 -0.5 -0.25}$

Figure 3: Trois premiers modes propres de la cavité plan-plan : le champ électrique s'annule sur les
deux conducteurs (traits gras verticaux, en $z = -a$ et $z = 0$), ce qui impose $a = n\lambda_{n}/2$ et quantifie
$\omega_{n} = n\pi c/a$.

**Commentaire du correcteur.** Le point de rigueur est l'exclusion du cas $E_{0t} = 0$ : sans elle,
la « démonstration » ne montre rien. L'exclusion de $n = 0$ mérite une demi-ligne (champ nul, pas
de mode physique). C'est exactement le mécanisme de quantification du programme de MPI («
l'importance des conditions aux limites imposées sur la quantification des solutions est soulignée »)
et il vaut la peine d'en donner la lecture géométrique : $a = n\lambda_{n}/2$, la cavité contient un nombre
entier de demi-longueurs d'onde.

### Q11

**Stratégie.** La plus grande longueur d'onde correspond au plus petit $n$, soit $n = 1$.

**Rédaction.** $\lambda_{n} = \frac{2\pi c}{\omega_{n}} = \frac{2\pi ca}{n\pi c} = \frac{2a}{n}$, maximale pour $n = 1$ :

$\lambda_{max} = 2a = 2 \times 100 nm = 200 nm.$

Une longueur d'onde de $200$ nm est inférieure à la limite du visible ( $\approx 400$ nm) : le mode fondamental
de la cavité appartient à l' **ultraviolet** (UV lointain, dit aussi UV du vide). $\square$

**Commentaire du correcteur.** Deux fautes possibles : écrire $\lambda_{max} = a$ (oubli du facteur $2$ : la
cavité contient une **demi**-longueur d'onde pour $n = 1$), et répondre « visible » faute de repère. Il
faut retenir les bornes du visible ( $400$– $800$ nm) : c'est cette comparaison qui rendra la question Q29
concluante, puisque le rayonnement thermique ambiant a une longueur d'onde $50$ fois plus grande
que $\lambda_{max}$.
## Partie B — Une approche quantique simplifiée du champ dans la
## cavité

**I — Énergie minimale d'un oscillateur harmonique quantique**
### Q12

**Stratégie.** On injecte la forme $\psi(x,t) = \varphi(x)e^{-iEt/\hslash}$ dans l'équation de Schrödinger donnée dans
le formulaire ; la dépendance temporelle se factorise. La condition de normalisation traduit que la
probabilité de présence totale vaut $1$.

**Rédaction.** Avec $V (x) = \frac{1}{2}m\omega_{0}^{2}x^{2}$ (indépendant de $t$) et $\psi(x,t) = \varphi(x)e^{-iEt/\hslash}$ :

$i\hslash \frac{\partial\psi}{\partial t} = i\hslash\bigl(-\frac{iE}{\hslash}\bigr)\varphi(x)e^{-iEt/\hslash} = E \varphi(x)e^{-iEt/\hslash}, \frac{\partial^{2}\psi}{\partial x^{2}} = \varphi^{\prime\prime}(x)e^{-iEt/\hslash}.$

En reportant et en simplifiant par $e^{-iEt/\hslash}$ (jamais nul) :

$-\frac{\hslash^{2}}{2m}\varphi^{\prime\prime}(x) + \frac{1}{2}m\omega_{0}^{2}x^{2} \varphi(x) = E \varphi(x),$ soit $\varphi^{\prime\prime}(x) + \frac{2m}{\hslash^{2}} \bigl(E - \frac{1}{2}m\omega_{0}^{2}x^{2}\bigr)\varphi(x) = 0.$

C'est l'équation de Schrödinger **stationnaire**. La condition de normalisation s'écrit $\int_{-\infty}^{+\infty} \vert\psi(x,t)\vert^{2} dx =$

$1$ se;rcéodmuimt eà $\vert\psi(x,t)\vert^{2} = \vert\varphi(x)\vert^{2} = \varphi(x)^{2}$ ( $\varphi$ réelle et $\vert e^{-iEt/\hslash}\vert = 1$), elle est indépendante du temps et

$\int_{-\infty}^{+\infty} \varphi(x)^{2} dx = 1.$

$\square$

**Commentaire du correcteur.** La simplification par l'exponentielle doit être justifiée d'un mot
(lnaeolrldeméfinaneliistsai'otainnonnmuclêeommjeapmda'atuiibns)le.étaLavteescftaali'ttéivoqonulneuatliiaorend.eetnEsmrirtéeéruidrteefrdpé'rqêoutbreaenbtseiilgi:tnéaécl $\vert$ é $\psi$ ri:r $\vert^{2}$ ecs' $\int$ eosi $\varphi$ tt $=$ c **in** e **d** $1$ q **é** u **p** ai **e** u **n** rle **d** ine **a** ud **nt** dl **e** ae **d** c $\int$ **u** on $\varphi$ **t** d $e_{2}$ **m** it $=$ i **p** o **s** $1$ n.edset

### Q13

**Stratégie.** L'énergie potentielle est paire, donc l'équation de la Q12 est invariante par $x \mapsto -x$.
On en déduit que $\varphi$ a une parité définie, d'où l'imparité de $x\varphi(x)^{2}$ et la nullité de son intégrale sur
$\mathbb{R}$. Le seul point délicat est de prouver la parité définie : on le fait par le wronskien, sans invoquer
de résultat hors programme.

**Rédaction.** Posons $q(x) = \frac{2m}{\hslash^{2}} \bigl(E - \frac{1}{2}m\omega_{0}^{2}x^{2}\bigr)$ ; $q$ est paire et l'équation de la Q12 s'écrit $\varphi^{\prime\prime}+q\varphi =$

$0$.
Étape 1 : $\varphi$ a une parité définie. Soit $\chi(x) = \varphi(-x)$. Alors $\chi^{\prime\prime}(x) = \varphi^{\prime\prime}(-x) = -q(-x)\varphi(-x) =$
$-q(x)\chi(x)$ : $\chi$ est solution de la même équation différentielle linéaire du second ordre. Leur
wronskien $W = \varphi\chi^{\prime} - \varphi^{\prime}\chi$ vérifie

$W^{\prime} = \varphi\chi^{\prime\prime} - \varphi^{\prime\prime}\chi = -q\varphi\chi + q\varphi\chi = 0,$

diloenncv $W$ a deestmcêomnsetadnet $\chi$ suert $\mathbb{R}\chi._{\prime}$ qLu'éatnadt é $x$ ta $\rightarrow$ nt $+$ li $\infty$ é ((ncoarrm $\chi$ a $($ l $x$ is$)$ a $=$ ble $\varphi$), $(-\varphi x$ e$)$ te $\varphi t^{\prime}\varphi$ te $\rightarrow$ nde $0$ netnve$-$ r $\infty$ s $0$ éqguaalenmde $x$ nt $\rightarrow$). $+$ D $\infty$ onc;

p $W$ seocuo $\rightarrow$ rndt $0$ ouoertnd $x$ r $+$ e. $\infty$ dEon,netrtelméetpawlnartoçnacnosktnise $x$ tnapneatsr,t $W-$ nu $x$ l $\equiv$:so $0\varphi$ n. $($ t $x$ D$)$ per $=$ uoxp $\lambda$ os $\varphi$ rotl $($ iu$-$ otn $x$ ion$)$ ne $=$ slleds $\lambda$' $u_{2}$: $\varphi$ nie $($ l $x$ ée$)$ qx,uiesattteicoo $\lambda$ nmtdmeilffeéq $\varphi$ rueen$/\equiv$ t $\varphi$ ie $0($ l$-$,le $\lambda xl_{2})$ in $==$ éa $1$ i $\lambda$ r, $\varphi$ es $($ od $x$ iu$)$ t

$\lambda = \pm1$ : $\varphi$ est paire ou impaire.
Étape 2 : conclusion. Dans les deux cas, $\varphi^{2}$ est paire, donc $x \mapsto x\varphi(x)^{2}$ est impaire. L'état
étant lié, cette fonction est intégrable sur $\mathbb{R}$, et l'intégrale d'une fonction impaire intégrable sur $\mathbb{R}$
est nulle :
$\langle x\rangle = \int_{-\infty}^{+\infty} x\vert\psi(x,t)\vert^{2} dx = \int_{-\infty}^{+\infty} x\varphi(x)^{2} dx = 0.$

$\langle x\rangle = 0$
$\square$

**Commentaire du correcteur.** L'énoncé dit « en analysant la parité de $\varphi$ » : il attend donc
bien qu'on établisse la parité, et pas seulement qu'on la postule. Une copie qui écrit « $\varphi$ est paire
ou impaire car $V$ est paire » n'est pas fausse mais reste elliptique ; l'argument du wronskien la
complète en cinq lignes et n'utilise que le programme de MPI (équations différentielles linéaires du
second ordre). Deux points de rigueur souvent négligés : (i) l'intégrabilité, sans laquelle « intégrale
qdu'uenpeafrocnectqiuoen $\varphi$ imepsatirréee $=$ lle $0$ et»qeuste flaeufxac(tpeeunrsteermàp $x$ or $\mapsto$ el $x$ es)t;d(eii)mloedpualess $1$ a.ge de $\vert\psi\vert^{2}$ à $\varphi^{2}$, qui n'est licite
### Q14

**Stratégie.** Le facteur de phase temporel disparaît dans le produit $\psi^{\ast}\partial_{x}\psi$ ; il reste $\varphi\varphi^{\prime}$, dont une
primitive évidente est $\varphi^{2}/2$. On conclut par les conditions aux limites de l'état lié.

**Rédaction.** Avec $\psi(x,t) = \varphi(x)e^{-iEt/\hslash}$ et $\varphi$ réelle :

$\psi^{\ast}(x,t)\frac{\partial\psi}{\partial x}(x,t) = \varphi(x)e^{+iEt/\hslash} \varphi^{\prime}(x)e^{-iEt/\hslash} = \varphi(x)\varphi^{\prime}(x) = \frac{1}{2} \frac{d}{dx}\bigl(\varphi^{2}\bigr).$

Donc $\bigl[ \bigr]_{+\infty}$
$\langle p_{x}\rangle = -i\hslash\int_{-\infty}^{+\infty} \varphi\varphi^{\prime} dx = -i\hslash \frac{\varphi(x)^{2}}{2} = 0,$

$-\infty$

car $\varphi(x) \rightarrow 0$ quand $x \rightarrow \pm\infty$ (état lié normalisable).

$\langle p_{x}\rangle = 0$

Remarque de cohérence : $\langle p_{x}\rangle$ doit être réel (c'est la moyenne d'une grandeur mesurable) ; ici le
calcul donne $-i\hslash \times ($ réel$)$, qui n'est réel que s'il est nul — ce que le calcul confirme. $\square$

**Commentaire du correcteur.** Le point technique est la disparition du facteur de phase : $\psi^{\ast}\partial_{x}\psi$
ne dépend pas du temps, ce qui doit être écrit. Le caractère réel de $\varphi$ est essentiel — c'est un choix
autorisé par l'énoncé et non une propriété générale ; pour une fonction d'onde complexe, $\langle p_{x}\rangle$ n'est
pas nul en général (une onde plane, par exemple). Interprétation physique à donner : dans un état
stationnaire lié, la particule n'a pas de mouvement d'ensemble, ce qui est cohérent avec $\langle x\rangle$ constant
(nul) de la Q13.
### Q15

**Stratégie.** Dans un état stationnaire d'énergie $E$, la valeur moyenne de l'énergie totale vaut $E$.
On applique la linéarité de la moyenne, puis on utilise $\langle x\rangle = \langle p_{x}\rangle = 0$ pour identifier $\langle x^{2}\rangle = \Delta x^{2}$ et
$\langle p_{x}^{2}\rangle = \Delta p_{x}^{2}$.

$2 2 2$
**Rédaction.** L'énergie totale est $\frac{1}{2}m\omega_{0}x + \frac{p_{x}}{2m}$ (énoncé) ; dans l'état stationnaire d'énergie $E$, sa

valeur moyenne vaut $E$ :
$2 2 2$
$E = \frac{1}{2}m\omega_{0} \langle x \rangle + \frac{\langle p_{x}\rangle}{2m}.$

Par définition des indéterminations, et en développant le carré,
$\Delta x^{2} = \bigl\langle(x - \langle x\rangle)^{2}\bigr\rangle = \langle x^{2}\rangle - \langle x\rangle^{2} = \langle x^{2}\rangle$ (Q13 : $\langle x\rangle = 0$)$,$

et de même $\Delta p_{x}^{2} = \langle p_{x}^{2}\rangle - \langle p_{x}\rangle^{2} = \langle p^{2}\rangle$ (Q14). D'où
$\frac{x}{2}$
$E = \frac{1}{2} m\omega_{0}^{2} \Delta x^{2} + \frac{\Delta p_{x}}{2m}.$

$\square$

**Commentaire du correcteur.** Tout repose sur les deux questions précédentes : sans $\langle x\rangle = \langle p_{x}\rangle =$
$0$, on aurait seulement $E = \frac{1}{2}m\omega_{0}^{2}(\Delta x^{2} +\langle x\rangle^{2})+(\Delta p_{x}^{2} +\langle p_{x}\rangle^{2})/2m$. Il faut donc citer explicitement
Q13 et Q14 au point d'emploi. La formule de Koenig $\Delta A^{2} = \langle A^{2}\rangle-\langle A\rangle^{2}$ se redémontre en une ligne
et vaut mieux qu'être admise.
### Q16

**Stratégie.** On minore $\Delta p_{x}^{2}$ par l'inégalité de Heisenberg, ce qui fait de $E$ une fonction minorée de
la seule variable $\Delta x$. On étudie ensuite cette fonction sur $\mathbb{R}_{+}^{\ast}$ par sa dérivée.

**Rédaction.** Cas dégénéré préalable. Si $\Delta x = 0$, l'inégalité de Heisenberg $\Delta x\Delta p_{x} \geqslant \hslash/2$ est
impossible : nécessairement $\Delta x > 0$, et l'on peut diviser par $\Delta x$.
L'inégalité de Heisenberg donne $\Delta p_{x} \geqslant \frac{\hslash}{2\Delta x} > 0$, donc, en élevant au carré deux quantités

positives, $\Delta p_{x}^{2} \geqslant \frac{\hslash^{2}}{4\Delta x^{2}}$. En reportant dans la Q15 :

$E \geqslant \frac{1}{2}m\omega_{0}^{2}\Delta x^{2} + \frac{\hslash^{2}}{8m\Delta x^{2}} = f_{H}(\Delta x), f_{H}(X) = \frac{1}{2} m\omega_{0}^{2} X^{2} + \frac{\hslash^{2}}{8mX^{2}} (X > 0).$

Minimisation. $f_{H}$ est dérivable sur $\mathbb{R}_{+}^{\ast}$ et

$f_{H}^{\prime}(X) = m\omega_{0}^{2}X - \frac{\hslash^{2}}{4mX^{3}} = \frac{m\omega_{0}}{X^{3}}^{2} \bigl(X^{4} - \frac{\hslash^{2}}{4m^{2}\omega^{2}}_{0}\bigr).$

Cette dérivée est négative pour $X < X_{m}$ et positive pour $X > X_{m}$, où $X_{m}^{4} = \frac{\hslash^{2}}{4m^{2}\omega^{2}}$, soit $X_{m}^{2} =$

$0$
$\frac{\hslash}{2m\omega_{0}}$ (racine positive). $f_{H}$ décroît puis croît : elle admet en $X_{m}$ un minimum global sur $\mathbb{R}_{+}^{\ast}$, de

valeur
$f_{H}(X_{m}) = \frac{1}{2}m\omega_{0}^{2} \frac{\hslash}{2m\omega_{0}} + \frac{\hslash^{2}}{8m} \frac{2m\omega_{0}}{\hslash} = \frac{\hslash\omega_{0}}{4} + \frac{\hslash\omega_{0}}{4}, Xm_{>}in_{0}f_{H} = \frac{\hslash\omega_{0}}{2}.$

Ainsi $E \geqslant \hslash\omega_{0}/2$ : l'énergie d'une particule dans un puits harmonique est strictement positive, aussi
bas que soit l'état. $\square$

$1.5$
$0$
$\omega$
$\hslash/ 1$
$f^{H} 0.5 \bigl(^{1,} 1^{2\bigr)}$

$0$
$0.5 1 1.5 2 2.5$
$\sqrt{\hslash/(2m\omega_{0})}$
$\Delta x/$

Figure 4: Minoration de l'énergie par $f_{H}(\Delta x)$ (trait plein) : compétition entre le terme potentiel
$\frac{1}{2}m\omega_{0}^{2}\Delta x^{2}$ (tirets), qui pénalise la délocalisation, et le terme cin $\hslash (8m\Delta x^{2})$ (pointillés), qui
$\frac{étique 2/}{\hslash/(2m\omega_{0})}$
pénalise la localisation. Le minimum vaut $\hslash\omega_{0}/2$ pour $\Delta x = \surd$ .

**Commentaire du correcteur.** Trois points de rigueur. (i) L'élévation au carré de l'inégalité de
Heisenberg n'est licite que parce que les deux membres sont positifs : il faut le dire. (ii) L'annulation
de $f_{H}^{\prime}$ ne suffit pas à prouver qu'il s'agit d'un minimum global — l'étude de signe de $f_{H}^{\prime}$ (ou les limites
$+\infty$ en $0^{+}$ et en $+\infty$) est nécessaire. (iii) Le domaine $X > 0$ doit être posé, sans quoi la racine
$X_{m}^{2} = \pm\hslash/(2m\omega_{0})$ est ambiguë. Interprétation à donner : l'énergie de point zéro n'est pas une
convention d'origine des énergies, c'est le prix incompressible du compromis entre localisation et
impulsion.

**II — Une première approche quantique de l'effet Casimir**
### Q17

**Stratégie.** On somme l'énergie de point zéro $\hslash\omega_{n}/2$ sur les modes déterminés en Q10, et on
reconnaît une série divergente.

**Rédaction.** À température nulle, chaque mode $n$ de la cavité contribue par son énergie de point
zéro $\frac{\hslash\omega_{n}}{2} = \frac{\hslash k_{z,n}c}{2} = \frac{\hslash\pi c}{2a} n$. L'énergie totale s'écrit donc

$E = \sum_{n=1}^{+\infty} \frac{\hslash\omega_{n}}{2} = \frac{\hslash\pi c}{2a} \sum_{n=1}^{+\infty}n.$

La série $\sum n$ est grossièrement divergente (son terme général ne tend pas vers $0$) : $E = +\infty$. Un tel
résultat est **inacceptable** : il attribue une énergie infinie à un volume fini de vide, alors que toute
énergie physique est finie, et il rend impossible tout calcul de force par dérivation. La modélisation
doit donc être amendée. $\square$

**Commentaire du correcteur.** La divergence doit être nommée (série de terme général $n$,
grossièrement divergente) et commentée physiquement, pas seulement constatée. On peut ajouter
l'origine du problème : le modèle attribue une énergie de point zéro à des modes de pulsation
arbitrairement élevée, alors que la description « conducteur parfait » cesse d'être valide bien avant
— argument que l'énoncé reprend d'ailleurs pour justifier la troncature à $n_{0}$. Contrôle : l'expression
tronquée $\sum^{n0}_{n=1} n = n_{0}(n_{0} + 1)/2$ redonne bien $E(a) = \frac{\hslash\pi c}{4a}n_{0}(n_{0} + 1)$ fournie par l'énoncé.
### Q18

**Stratégie.** La seule difficulté est d'identifier la densité de modes $\rho_{kz}$, que l'énoncé ne donne pas
: elle se déduit de l'espacement $\pi/a\tilde$ entre deux pulsations spatiales consécutives. L'intégrale est
ensuite immédiate.

**Rédaction.** Dans la cavité de dimension $a\tilde$, les modes sont $k_{z,n} = \frac{n\pi}{a\tilde}$, $n \in \mathbb{N}^{\ast}$ : deux modes

consécutifs sont séparés de $\delta k_{z} = \frac{\pi}{a\tilde}$. Le nombre de modes dans $[k_{z},k_{z} + dk_{z}]$ vaut donc $\frac{dk_{z}}{\delta k_{z}}$, soit

$\rho_{kz} = \frac{a\tilde}{\pi}$ (densité uniforme)$.$

D'où $n \pi_{/a}$
$E_{\infty} = \int_{0}^{n0\pi/a} \frac{\hslash k_{z}c}{2} \frac{a\tilde}{\pi} dk_{z} = \frac{\hslash ca\tilde}{2\pi} \bigl[\frac{k_{z}}{2}^{2}\bigr] 0 = \frac{\hslash ca\tilde}{4\pi} \cdot \frac{n_{0}\pi}{a^{2}}^{2 2},$

$\frac{0}{2}$
$E_{\infty} = \frac{\pi \hslash ca\tilde n_{0}}{4a^{2}}.$

$\square$

**Commentaire du correcteur.** C'est la question la plus « à trouver » de la partie B, parce
que $\rho_{kz}$ n'est pas fournie : elle s'obtient en une ligne à partir de la quantification $k_{z,n} = n\pi/a\tilde$ et
c'est cette ligne qui porte la question. Piège : prendre $\rho_{kz} = a/\pi$ (la cavité étroite) — l'énoncé
demande explicitement une réponse fonction de $a\tilde$, ce qui lève l'ambiguïté. Contrôle d'homogénéité
: $[\hslash c] = J \cdot m$, donc $\hslash ca\tilde /a^{2}$ est bien une énergie.
### Q19

**Stratégie.** Différence des deux expressions, puis développement asymptotique en utilisant les deux
hypothèses dans l'ordre : $n_{0} \gg 1$ d'abord, $a \ll a\tilde$ ensuite.

**Rédaction.** Par définition,

$E_{Cas} = E(a) - E_{\infty} = \frac{\hslash\pi c}{4a} n_{0}(n_{0} + 1) - \frac{\pi\hslash ca\tilde n_{0}}{4a^{2}}^{2} = \frac{\pi\hslash cn_{0}}{4a}^{2} \bigl[\bigl(1 + \frac{1}{n_{0}}\bigr) - \frac{a\tilde}{a}\bigr].$

Comme $n_{0} \gg 1$, $1 + \frac{1}{n_{0}} \simeq 1$. Comme $a \ll a\tilde$, $\frac{a\tilde}{a} \gg 1$ domine ce $1$. Il reste

$E_{Cas} \simeq - \frac{\pi \hslash ca\tilde n_{0}}{4a^{2}} (n_{0} \gg 1, a \ll a\tilde).$
$2$

L'énergie de Casimir est négative et varie en $1/a^{2}$ dans ce modèle simplifié. $\square$

**Commentaire du correcteur.** L'ordre des deux approximations importe : on ne peut négliger
$1/n_{0}$ devant $1$ qu'après avoir factorisé $n_{0}^{2}$, et l'on ne néglige $1$ devant $a\tilde/a$ qu'ensuite. Une copie qui
écrit directement $E_{Cas} \simeq -E_{\infty}$ sans expliciter les deux hypothèses répond incomplètement. Il faut
aussi signaler que ce $1/a^{2}$ n'est pas le résultat définitif : la partie III corrige l'exposant en $1/a^{3}$,
parce que ce modèle ne retient que les modes purement longitudinaux.
### Q20

**Stratégie.** On étudie le sens de variation de $E_{Cas}(a)$ ; le système évolue vers les $a$ qui minimisent
cette énergie.

**Rédaction.** Posons $K = \frac{\pi\hslash ca\tilde n_{0}}{4} > 0$ ( $a\tilde$ et $n_{0}$ étant fixés), de sorte que $E_{Cas}(a) = -K/a$ . Alors
$2 2$

$\frac{dE_{Cas}}{da} = \frac{2K}{a^{3}} > 0 :$

$E_{Cas}$ est strictement croissante avec $a$ (de $-\infty$ vers $0^{-}$). La cavité évoluant de façon à minimiser
$E_{Cas}$, elle tend à diminuer $a$ : les deux plans se rapprochent spontanément.

L'effet Casimir est **attractif**.

$\square$

**Commentaire du correcteur.** Le raisonnement énergétique doit être conduit à $a\tilde$ et $n_{0}$ fixés : $a$
est le seul paramètre géométrique variable, et c'est lui le degré de liberté. L'erreur classique est de
conclure « attractif car $E_{Cas} < 0$ » : le signe de l'énergie ne dit rien, seul son sens de variation compte
(une énergie $-K/a^{2}$ recodée $+K^{\prime} - K/a^{2}$ serait positive et le système serait toujours attractif).
La conclusion est robuste : la partie III donnera $-B/a^{3}$, également croissante, donc également
attractive.

**III — Dépendance de l'énergie de Casimir avec la dimension longitudinale**
### Q21

**Stratégie.** Il faut lire la structure du script avant d'écrire : la boucle `for i` accumule les valeurs
de l'intégrande aux abscisses `k_droite` (méthode des rectangles à droite), la multiplication par `dk`
et par `a` étant faite en ligne 13 ; la boucle `for j` accumule les termes de la série tronquée ; la ligne
19 assemble les trois contributions de $g(u,a)$.

**Rédaction.** L'intégrande de $\int_{0}^{n0\pi/a} z dk_{z}$ évalué en $k_{z} =$ `k_droite` est $d_{roite}$ ; le
$\sqrt{u^{2} + k^{2}} \sqrt{u^{2} + k^{2}}$

terme de rang $j$ de la série est ; enfin $g(u,a) = a\int -\frac{u}{2} - \sum$, soit `s1 - u/2 - s2`
$\sqrt{u^{2} + (j\pi/a)^{2}}$
puisque la ligne 13 a déjà incorporé le facteur $a$ et le pas $dk$.

```
12 s1 = s1 + np.sqrt(u**2 + k_droite**2) # rectangle à droite
17 s2 = s2 + np.sqrt(u**2 + (j * np.pi / a)**2)
19 return s1 - u / 2 - s2
```
Le script complet ainsi obtenu a été exécuté : il donne $f(10^{-7}) = 2,91\times10^{30}$, $f(10^{-6}) = 2,91\times10^{27}$
et $f(10^{-5}) = 2,91 \times 10^{24}$ (unités SI), soit une pente exactement $-3$ en échelle log-log — ce qui
confirme l'exposant lu sur la figure 2, sans en reproduire l'ordonnée à l'origine, conformément à
l'avertissement de l'énoncé sur la robustesse limitée de la méthode. $\square$

**Commentaire du correcteur.** Trois pièges. (i) La méthode des rectangles à droite impose
d'évaluer en $(i + 1)dk$, ce que la ligne 11 fait déjà : il ne faut donc rien y changer et surtout ne pas
réécrire un $i \times dk$ en ligne 12. (ii) Le pas $dk$ et le facteur $a$ ne doivent pas être remis en ligne 12,
sous peine d'être comptés deux fois (la ligne 13 s'en charge) ; symétriquement, la série de la ligne
17 ne se multiplie par rien. (iii) Le terme $-u/2$ ne s'oublie pas : il ne figure ni dans `s1` ni dans `s2`
et n'apparaît qu'en ligne 19. On peut vérifier la cohérence des deux troncatures : la borne $n_{0}\pi/a$
divisée en $n_{0}N$ intervalles donne bien $dk = \pi/(aN)$, ce qu'écrit la ligne 9.
### Q22

**Stratégie.** On lit la pente du nuage de points de la figure 2, qui est une droite en échelle log-log ;
on la convertit en loi de puissance, puis on reporte dans l'expression admise de $E_{Cas}$.

**Rédaction.** Sur la figure 2, les points sont alignés. Aux deux extrémités du domaine tracé,
$f(10^{-7} m) \approx 8 \times 10^{19}$ et $f(10^{-5} m) \approx 8 \times 10^{13}$ (unités SI). La pente en échelle log-log vaut
donc $p = \frac{log_{10} 8 \times 10 - log_{10} 8 \times 10}{log (10^{-5}) - log (10^{-7})}\bigl( 1_{0} 1^{3}\bigr) 1_{0}\bigl( 1^{9}\bigr) = \frac{-6}{2} = -3,$

c'est-à-dire six décades de décroissance de $f$ pour deux décades d'augmentation de $a$. Il existe donc
$C > 0$ tel que
$f(a) = \frac{C}{a^{3}}.$

En reportant dans $E_{Cas}(a) = -\frac{\hslash cL^{2}}{2\pi}f(a)$ :

$E_{Cas}(a) = -\frac{B}{a^{\xi}}$ avec $\xi = 3$ et $B = \frac{\hslash cL^{2}C}{2\pi} > 0$

( $B > 0$ car $\hslash$, $c$, $L^{2}$ et $C$ le sont, la figure 2 montrant $f > 0$). $\square$

**Commentaire du correcteur.** La lecture doit être quantifiée : donner les deux points relevés et
le calcul de la pente, et non annoncer « pente $-3$ » sans justification. Attention à la définition de
la pente en log-log : c'est $\Delta log_{10} f/\Delta log_{10} a$, et non un rapport d'écarts lus en unités de longueur
sur la figure (les deux axes n'ont pas la même échelle graphique). Le signe de $B$ doit être discuté,
puisque l'énoncé le déclare strictement positif : il découle de $f > 0$, visible sur la figure. Le passage
de $1/a^{2}$ (Q19) à $1/a^{3}$ s'explique par la prise en compte des modes transverses, comme l'annonce
l'introduction de la sous-partie III.

$20$ points de la figure 2
$\bigr)IS 19 d^{roite} d^{e} p^{ente} -^{3}$

$/) 18$
$\bigl(a(f_{0} 17$

$1 16$
$g$
$ol 15$

$14$

$10^{-7} 10^{-6} 10^{-5}$
$a$ (m)

Figure 5: Relevé de la figure 2 : $log_{10} f$ en fonction de $log_{10} a$. L'alignement sur une droite de pente
$-3$ (six décades pour deux) donne $f \propto a^{-3}$, donc $\xi = 3$.
### Q23

**Stratégie.** « Dériver d'une énergie » signifie ici que la force est l'opposée de la dérivée de $E_{Cas}$ par
rapport à la coordonnée de la paroi mobile. La paroi est en $z = -a$ : sa coordonnée est $z_{p} = -a$, ce
qui impose de soigner le signe.

**Rédaction.** La force est $F\vec = F_{z} \vec{e}_{z}$ avec $F_{z} = -\frac{dE_{Cas}}{dz_{p}}$, où $z_{p} = -a$ repère la paroi mobile. Comme

$dz_{p} = -da$, $\bigl( \bigr)$
$F_{z} = +\frac{dE_{Cas}}{da} = \frac{d}{da} -\frac{B}{a^{3}} = \frac{3B}{a^{4}} > 0.$

La force est donc dirigée selon $+\vec{e}_{z}$, c'est-à-dire de la paroi mobile ( $z = -a$) vers l'autre paroi ( $z = 0$)
:
$F\vec = \frac{3B}{a^{4}} \vec{e}_{z}, \Vert F\vec\Vert = \frac{3B}{a^{4}}.$

De façon équivalente, la force généralisée conjuguée à $a$ vaut $-\frac{dE_{Cas}}{da} = -\frac{3B}{a^{4}} < 0$ : elle tend à

diminuer $a$.
Commentaire. La force est **attractive**, en accord avec la conclusion de la Q20 obtenue sur le
modèle simplifié. Sa décroissance en $a^{-4}$ est extrêmement rapide : diviser la distance par $10$ multiplie
la force par $10^{4}$. C'est ce qui rend l'effet Casimir mesurable à l'échelle de la centaine de nanomètres
et parfaitement indétectable au-delà du micromètre — ce que la Q25 chiffrera. $\square$

**Commentaire du correcteur.** Le piège est le signe, à cause de la paroi placée en $z = -a$ et
non en $z = +a$. Deux garde-fous : (i) la conclusion doit être cohérente avec la Q20 (attraction) ;
(ii) le résultat doit être une force positive selon $+\vec{e}_{z}$, donc dirigée vers l'autre plan. Une copie qui
obtient une force répulsive s'est trompée d'un signe et doit le voir. Il ne faut pas oublier la partie «
commenter » : l'exposant $-4$ et l'extrême brièveté de la portée sont le point physique de la question.
### Q24

**Stratégie.** Analyse dimensionnelle stricte : on écrit l'équation aux dimensions sur les trois
dimensions de base M, L, T, et l'on résout le système $3 \times 3$. On identifie ensuite $\kappa a^{\alpha}c^{\beta}\hslash^{\delta}$ à la force
par unité de surface déduite de la Q23.

**Rédaction.** Dimensions : $[a] = L$, $[c] = LT^{-1}$, et $[\hslash] = [$ énergie$] \times [$ temps$] = ML^{2} T^{-2} \times T =$
$ML^{2} T^{-1}$. Une force par unité de surface est une pression : $[$ P$] = ML^{-1} T^{-2}$. L'identification
$[a^{\alpha}c^{\beta}\hslash^{\delta}] = ML^{-1} T^{-2}$ donne le système

$\left\{\right\}$ (M) $\delta = 1$
$\right\}$ (L) $\alpha + \beta + 2\delta = -1 =\Rightarrow \delta = 1, \beta = 1, \alpha = -4.$
$\left\{$ (T) $-\beta - \delta = -2$

(On résout dans l'ordre : (M) donne $\delta = 1$ ; (T) donne $\beta = 2-\delta = 1$ ; (L) donne $\alpha = -1-\beta-2\delta = -4$.
Le système est de Cramer, la solution est unique.)
La force par unité de surface vaut donc $\frac{\kappa\hslash c}{a^{4}}$, et la force totale sur un miroir de surface $L^{2}$ vaut

$\frac{\kappa\hslash cL^{2}}{a^{4}}$. En identifiant à la norme obtenue en Q23, $\frac{3B}{a^{4}}$ :

$\frac{3B}{a^{4}} = \frac{\kappa\hslash cL^{2}}{a^{4}} =\Rightarrow B = \frac{\kappa\hslash cL^{2}}{3} = \frac{\pi^{2} \hslash cL^{2}}{720}.$
$\kappa=\pi^{2}/240$

On en déduit au passage $E_{Cas}(a) = -\frac{\pi^{2}\hslash cL^{2}}{720a^{3}}$, et $B > 0$ comme annoncé en Q22. $\square$

**Commentaire du correcteur.** L'analyse dimensionnelle doit être menée sur une **pression**, pas
sur une force : l'énoncé dit « force par unité de surface », et une confusion ici décale $\alpha$ de $2$. La
dimension de $\hslash$ (une action) est le point à ne pas rater. Le contrôle final est immédiat et gratuit
: l'exposant $\alpha = -4$ doit redonner la dépendance en $a^{-4}$ trouvée en Q23 par dérivation — deux
chemins indépendants qui se recoupent.
### Q25

**Stratégie.** Application numérique directe de $\Delta P_{Cas} = \kappa\hslash c/a^{4}$ avec $\kappa = \pi^{2}/240$, puis multiplication
par $L^{2}$, pour les deux distances demandées. On soigne le sens de la différence de pression : la force
étant attractive, la pression extérieure l'emporte.

**Rédaction.** La force de Casimir est attractive : elle s'exerce comme si la pression régnant à
l'extérieur de la cavité excédait celle de l'intérieur. La différence de pression « extérieur $-$ intérieur
» vaut donc
$\Delta P_{Cas} = \frac{\pi^{2}}{240} \frac{\hslash c}{a^{4}}.$

Avec $\hslash c = 1,05 \times 10^{-34} \times 2,99 \times 10^{8} = 3,14 \times 10^{-26} J \cdot m$ et $\pi^{2} = 9,87$ :

$\frac{\pi^{2}\hslash c}{240} = \frac{9,87 \times 3,14 \times 10^{-26}}{240} = 1,29 \times 10^{-27} J \cdot m.$

**Cas** $a = 100$ **nm** $= 10^{-7}$ **m** : $a^{4} = 10^{-28} m^{4}$, donc

$\Delta P (100 nm) = \frac{1,29 \times 10^{-27}}{10^{-28}} = 1,3 \times 10^{1} Pa \approx 13 Pa,$
$\frac{Cas}{2 -4 2}$

d'où, pour $L^{2} = 1 cm = 10 m$ ,

$F = \Delta P_{Cas} L^{2} = 12,9 \times 10^{-4} \approx 1,3 \times 10^{-3} N = 1,3 mN.$

**Cas** $a = 1$ **mm** $= 10^{-3}$ **m** : $a$ est multipliée par $10^{4}$, donc $\Delta P$ est divisée par $10^{16}$ :
$\frac{Cas}{\Delta P (1 mm) = 1,3 \times 10^{-15} Pa, F = 1,3 \times 10^{-19} N.}$

$Cas$

Commentaire. À $100$ nm, la pression de Casimir vaut $13$ Pa, soit environ $1,3 \times 10^{-4}$ bar : c'est
loin d'être négligeable, et la force de $1,3$ mN sur $1 cm^{2}$ correspond au poids d'une masse de $130$ mg
— parfaitement mesurable. À $1$ mm, en revanche, la force tombe à $10^{-19}$ N, soit dix ordres de
grandeur sous le piconewton : totalement indétectable. La dépendance en $a^{-4}$ confine donc l'effet
Casimir au domaine submicronique. C'est aussi ce qui rend l'expérience redoutable : maintenir
deux miroirs de $1 cm^{2}$ parallèles à $100$ nm suppose un défaut de parallélisme très inférieur à $100$ nm
sur $1$ cm ; comme $\delta F/F = 4\delta a/a$, une exactitude de $1\%$ sur la force exigerait $\delta a \lesssim 0,25$ nm sur
toute la surface, soit un angle résiduel inférieur à $3 \times 10^{-8}$ rad. Ce constat motive la configuration
sphère-plan de la partie C. $\square$

**Commentaire du correcteur.** Les applications numériques se mènent jusqu'au bout et avec les
unités : c'est la partie de la question qui rapporte. Deux vérifications simples évitent une faute : $a^{4}$ à
la puissance quatre (l'oubli d'une puissance de $10$ est l'erreur la plus fréquente ici), et le facteur $10^{16}$
entre les deux distances. Le mot « commenter » appelle une comparaison chiffrée à quelque chose de
familier (un poids, une pression atmosphérique) et une conclusion sur la faisabilité expérimentale,
pas seulement le constat que « c'est petit ».
## Partie C — Mesures expérimentales et corrections

**I — Une mesure dans une configuration sphère-plan**
### Q26

**Stratégie.** Comparer les contraintes de réglage des deux géométries. Le chiffrage de la Q25 fournit
l'argument décisif.

**Rédaction.** Dans la configuration plan-plan, la force dépend de la distance selon $a^{-4}$ : la distance
doit être la même en tout point des deux miroirs. Comme $\frac{\delta F}{F} = 4\frac{\delta a}{a}$, une exactitude de $1\%$ à

$a = 100$ nm impose $\delta a \lesssim 0,25$ nm sur toute l'étendue des plaques, soit un défaut de parallélisme
inférieur à $3\times10^{-8}$ rad sur $1$ cm — hors de portée, d'autant que la rugosité des surfaces métalliques
est elle-même de l'ordre du nanomètre.
La configuration sphère-plan supprime cette contrainte : une sphère n'a pas d'orientation.
Quelle que soit l'inclinaison relative des pièces, la géométrie est entièrement caractérisée par le
seul paramètre $d$, distance de plus courte approche, mesurée ici par interférométrie. Le réglage
angulaire disparaît, et il ne reste plus qu'à contrôler une distance. S'y ajoutent deux avantages : la
zone effectivement en interaction est très petite (Q27), donc la planéité n'est requise que localement
; et l'ensemble se prête directement au micro-levier d'un microscope à force atomique, instrument
standard de mesure de forces à l'échelle du piconewton.

Sphère-plan : un seul paramètre géométrique ( $d$), aucun réglage de parallélisme.

$\square$

**Commentaire du correcteur.** La réponse attendue est un argument de réglage, pas d'intensité
de la force (qui est au contraire plus faible en sphère-plan). Le chiffrage — $\delta a$ de l'ordre de $0,25$ nm,
ou l'angle correspondant — transforme une réponse vague en réponse convaincante et réutilise la
Q25 : c'est le réflexe à avoir sur une question qualitative en physique expérimentale.

### Q27

**Stratégie.** (Question à prise d'initiative.) Deux étapes : relier géométriquement $e$, $x$ et $R$
(théorème de Pythagore dans le triangle rectangle, puis approximation $e \ll R$) ; puis estimer à
partir de quelle valeur de $x$ la contribution locale, qui varie en $H^{-4} = (d+e)^{-4}$, devient négligeable.

**Rédaction.** (a) Relation géométrique. Soit $O$ le centre de la sphère de rayon $R$. La couronne de
rayon $x$ se trouve à la distance $H = d + e$ du plan, où $e$ est la « flèche » de la calotte. Le théorème
de Pythagore dans le triangle rectangle de sommets $O$, le centre de la couronne et un point de la
couronne donne

$R^{2} = x^{2} + (R - e)^{2} =\Rightarrow x^{2} = 2Re - e^{2} \simeq 2Re (e \ll R),$ soit $e \simeq \frac{x^{2}}{2R}.$

(b) Estimation. D'après les Q23–Q24 transposées à la couronne, la pression locale vaut $\frac{\kappa\hslash c}{H^{4}} =$

$\frac{\kappa\hslash c}{(d + e)^{4}}$. Rapportée à sa valeur au point de plus courte approche ( $e = 0$) :

$\frac{P(x)}{P(0)} = \frac{1}{\Bigl( \Bigr)^{4}} = \frac{1}{\bigl( \bigr)^{4}}.$
$1 + \frac{e}{d} 1 + \frac{x^{2}}{2Rd}$

Cette fraction tombe à $1/16$ dès que $e = d$, c'est-à-dire dès que
$\sqrt{2Rd}$
$x = x_{c} = .$

Avec $R = 100 \mu m = 10^{-4}$ m et $d = 100 nm = 10^{-7}$ m :

$\sqrt{2 \times 10^{-11}} -_{6}$
$x_{c} = 2 \times 10^{-4} \times 10^{-7} = \surd = 4,5 \times 10 m = 4,5 \mu m \ll R = 100 \mu m.$

La couronne de rayon $x_{c}$ délimite un disque d'aire $\pi x_{c}^{2} = 2\pi Rd$, soit une fraction $\frac{2Rd}{R^{2}} = \frac{2d}{R} =$

$2 \times 10^{-3}$ de l'aire du disque de rayon $R$ : **deux millièmes** de la section de la sphère. Au-delà,
la contribution chute encore comme $x^{-8}$. La force de Casimir sphère-plan se réduit donc bien aux
couronnes voisines de la zone de plus courte approche.
Vérification quantitative (facultative mais concluante). En sommant les contributions $dF =$
$\frac{\kappa\hslash c}{(d + e)^{4}} 2\pi xdx$ avec $xdx = Rde$ :

$F = 2\pi R\kappa\hslash c\int_{0}^{+\infty} \frac{de}{(d + e)^{4}} = \frac{2\pi R\kappa\hslash c}{3d^{3}} = \frac{\pi^{3}\hslash cR}{360d^{3}},$
$\kappa=\pi^{2}/240$

qui est exactement l'expression de $F_{sp}$ donnée par l'énoncé pour $\eta_{E} = 1$. La convergence de l'intégrale
en $e$ confirme que seules les petites valeurs de $e$ comptent : la moitié de l'intégrale provient de
$e < d(2^{1/3} - 1) \approx 0,26d$, soit $x < 0,7x_{c} \approx 3 \mu m$. $\square$

$O$

$R$

$x$
$e$
$H = d + e$
$\frac{d}{plan conducteur}^{2x}c$

Figure 6: Configuration sphère-plan. La couronne de rayon $x$ est à la $\surd$ distance $H = d + e$ du plan,
avec $e \simeq x^{2}/(2R)$. La pression locale varie en $H^{-4}$ : au-delà de $x_{c} = 2Rd \approx 4,5 \mu m$ (soit $e = d$),
elle a déjà chuté d'un facteur $16$. Le dessin n'est pas à l'échelle : $x_{c}/R = 4,5\%$.

$1$

$)$
$0($
$P$
$/) 0.5$
$x( \sqrt{2Rd}$
$P x = = 4_{,5} \mu_{m,} P_{/P(0)} = 1_{/16}$
$0 \frac{c}{0 2 4 6 8 10 12 14}$

$x$ ( $\mu m$)

Figure 7: Pression de Casimir locale rapportée à sa valeur au point de plus courte approche, pour
$R = 100 \mu m$ et $d = 100$ nm : elle s'effondre bien avant $x = R$.

**Commentaire du correcteur.** La question est signalée comme demandant de l'initiative : il faut
expliciter le critère choisi (ici « chute d'un facteur $16$ », c'est-à-dire $e = d$) plutôt que d'affirmer sans
critère que « seule la zone proche compte ». Le développement $x^{2} = 2Re-e^{2} \simeq 2Re$ doit mentionner
l'hypothèse $e \ll R$, qu'on vérifie a posteriori ( $e \sim d = 10^{-3}R$). Le rapport $x_{c}/R \approx 4,5\%$, ou la
fraction d'aire $2d/R = 0,2\%$, est le chiffre qui conclut. L'énoncé n'exige pas l'intégrale, mais la
mener valide la formule de $F_{sp}$ qu'il fournit ensuite — et fixe la valeur de $\kappa$.
### Q28

**Stratégie.** Application numérique de $F_{sp}$ avec $\eta_{E}$ lu sur la figure 6 à $d = 0,1 \mu m$, puis comparaison
au relevé de la figure 4 à la même distance.

**Rédaction.** Calculons d'abord le préfacteur, pour $\eta_{E} = 1$, avec $R = 100 \mu m = 10^{-4}$ m, $d =$
$100$ nm $= 10^{-7}$ m, $\hslash c = 3,14 \times 10^{-26}$ J $\cdot$ m et $\pi^{3} = 31,0$ :

$\frac{\pi^{3}\hslash cR}{360d^{3}} = \frac{31,0 \times 3,14 \times 10^{-26} \times 10^{-4}}{360 \times 10^{-21}} = \frac{9,74 \times 10^{-29}}{3,60 \times 10^{-19}} = 2,70 \times 10^{-10} N.$

La figure 6 donne, à $d = 0,1 \mu m$ (bord gauche du graphe), $\eta_{E} \approx 0,53$ (courbe « Modèle » $\approx 0,52$,
courbe « Données » $\approx 0,54$). D'où

$F_{sp} \approx 2,70 \times 10^{-10} \times 0,53 \approx 1,4 \times 10^{-10} N = 0,14 nN.$

Comparaison avec la figure 4. À $d = 100$ nm, la figure 4 donne une force mesurée d'environ
$-0,14 nN$ (la barre d'erreur tracée au voisinage de $d \approx 103$ nm est centrée sur $-0,14 nN$), le signe
négatif traduisant le caractère attractif. L'accord avec la prédiction est donc excellent — de l'ordre
de la précision de lecture du graphe, elle-même comparable aux $2\%$ d'exactitude expérimentale
annoncés. L'expérience de Harris et al. valide ainsi quantitativement, à cette distance, la prédiction
de Casimir corrigée du facteur $\eta_{E}$. $\square$

**Commentaire du correcteur.** Deux exigences. (i) Ne pas oublier $\eta_{E}$ : sans lui on trouve
$0,27$ nN, soit le double de la mesure, et l'on conclurait à tort à un désaccord. (ii) Donner la
valeur relevée sur la figure 4 (avec son signe et son unité) plutôt que d'écrire « c'est du bon ordre
de grandeur » : « commenter au vu de la figure 4 » demande une confrontation chiffrée. Piège
de calcul : $d^{3} = 10^{-21} m^{3}$ (et non $10^{-7}$ élevé à une autre puissance) ; le contrôle d'homogénéité
$[\hslash cR/d^{3}] = J \cdot m \cdot m/m^{3} = J/m = N$ est immédiat.

**II — Prise en compte de la température non nulle**
### Q29

**Stratégie.** Loi de Wien, avec $T \approx 300$ K, puis comparaison à $\lambda_{max} = 2a$ obtenu en Q11.

**Rédaction.** La loi de Wien donne, à $T = 300$ K :
$\lambda_{T} \approx \lambda_{m} = \frac{2898 \mu m \cdot K}{300 K} = 9,7 \mu m =\Rightarrow \lambda_{T} \sim 10 \mu m ($ infrarouge lointain$).$

La Q11 a établi que la plus grande longueur d'onde compatible avec les conditions aux limites de la
cavité vaut $\lambda_{max} = 2a = 200$ nm. Or
$\frac{\lambda_{T}}{\lambda_{max}} = \frac{9,7 \times 10^{-6}}{2 \times 10^{-7}} \approx 50 \gg 1.$

Les photons thermiques ont donc une longueur d'onde environ $50$ fois trop grande pour tenir dans
la cavité : aucun mode de la cavité ne peut les accueillir. Autrement dit, le premier mode de la
cavité, à $\hslash\omega_{1} = hc/(2a) = 6,2$ eV, est inaccessible thermiquement ( $k_{B}T \approx 26$ meV à $300$ K, soit
$\hslash\omega_{1}/k_{B}T \approx 240$ : le facteur de Boltzmann $e^{-240}$ est nul en pratique).

La contribution des photons thermiques à l'intérieur de la cavité est nulle en pratique.
$\square$

**Commentaire du correcteur.** La comparaison doit être explicitement faite avec $\lambda_{max}$ de la Q11,
comme le demande l'énoncé — donner seulement $\lambda_{T}$ ne répond qu'à la moitié de la question. La
conclusion physique compte autant que le nombre : le rayonnement thermique est exclu de la cavité,
ce qui déplace tout l'enjeu vers la face externe des miroirs, objet de la Q30. Ordre de grandeur utile
à mémoriser : $k_{B}T \approx 25$ meV à température ambiante.
### Q30

**Stratégie.** On intègre la loi de Planck sur toutes les pulsations en effectuant le changement de
variable $x = \hslash\omega/(k_{B}T)$, ce qui fait apparaître l'intégrale fournie dans le formulaire. On applique
ensuite $P_{rad} = u$ (Q8) et on compare à la Q25.

**Rédaction.**
$u(T) = \int_{0}^{+\infty} u_{\omega}(\omega,T)d\omega = \int_{0}^{+\infty} \frac{\hslash\omega^{3}}{\pi^{2}c^{3}} \frac{d\omega}{e^{\hslash\omega/k_{B}T} - 1}.$

Posons $x = \frac{\hslash\omega}{k_{B}T}$, soit $\omega = \frac{k_{B}T}{\hslash}x$ et $d\omega = \frac{k_{B}T}{\hslash}dx$ ; le changement de variable est une bijection

croissante de classe $\mathcal{C}^{1}$ de $]0,+\infty[$ sur lui-même, donc licite :

$u(T) = \frac{\hslash}{\pi^{2}c^{3}} \bigl(\frac{k_{B}T}{\hslash}\bigr)\int_{0}^{4 +\infty} \frac{x^{3}}{e^{x} - 1} dx = \frac{\hslash}{\pi^{2}c^{3}} \cdot \frac{(k_{B}T)}{\hslash^{4}}^{4} \cdot \frac{\pi^{4}}{15} =\Rightarrow u(T) = \frac{\pi (k_{B}T)}{15\hslash^{3}c^{3}}^{2 4}.$

**Application numérique** à $T = 300$ K : $k_{B}T = 1,38 \times 10^{-23} \times 300 = 4,14 \times 10^{-21}$ J, donc
$(k_{B}T)^{4} = 2,94 \times 10^{-82} J^{4}$ ; $\hslash^{3} = 1,16 \times 10^{-102}$, $c^{3} = 2,67 \times 10^{25}$, d'où $15\hslash^{3}c^{3} = 4,64 \times 10^{-76}$ et

$u(300 K) = \frac{9,87 \times 2,94 \times 10^{-82}}{4,64 \times 10^{-76}} = 6,2 \times 10^{-6} J \cdot m^{-3}.$

D'après la Q8, la pression de radiation exercée sur la face externe des plans réflecteurs est de l'ordre
de cette densité volumique d'énergie :

$P_{rad}^{th} \sim u(300 K) \sim 6 \times 10^{-6} Pa \sim 10^{-5} Pa.$

**Comparaison et conclusion.** La Q25 a donné $\Delta P_{Cas} = 13$ Pa à $a = 100$ nm. Le rapport vaut

$th -7$
$\frac{P_{rad}}{\Delta P_{Cas}} \approx \frac{6,2 \times 10^{-6}}{13} \approx 5 \times 10 .$

La pression thermique est donc plus de six ordres de grandeur en dessous de la pression de Casimir
: **à** $a = 100$ **nm, la température n'a aucun effet mesurable** sur l'expérience, d'autant que les
photons thermiques sont exclus de l'intérieur de la cavité (Q29) et que seule leur poussée externe,
isotrope et donc pour l'essentiel compensée entre les deux faces du dispositif, pourrait intervenir.
Le résultat n'est pas valable à toute distance : $\Delta P_{Cas} \propto a^{-4}$ décroît très vite, et les deux pressions
deviennent comparables pour

$a_{eq} = \bigl(\frac{\pi^{2}\hslash c/240}{u(T)}\bigr)^{1/4} = \bigl(\frac{1,29 \times 10^{-27}}{6,2 \times 10^{-6}}\bigr)^{1/4} = \bigl(2,1 \times 10^{-22}\bigr)^{1/4} \approx 4 \mu m.$

Au-delà de quelques micromètres, la correction thermique devient donc essentielle — ce qui explique
qu'elle soit un enjeu des expériences modernes de Casimir à grande distance. $\square$

**Commentaire du correcteur.** L'énoncé fournit $\int^{\infty}_{0} x^{3}/(e^{x} - 1)dx = \pi^{4}/15$ : c'est le signal
qu'il faut effectuer le changement de variable et non chercher une primitive. Le changement de
variable doit être justifié ( $\mathcal{C}^{1}$, bijectif). Deux points de vigilance : les puissances lors de l'application
numérique ( $\hslash^{3}$, $c^{3}$, $(k_{B}T)^{4}$) — on peut contrôler le résultat par la loi de Stefan sous sa forme
volumique, $u = 7,6\times10^{-16} T^{4}$, qui donne $6,1\times10^{-6} J \cdot m^{-3}$ à $300$ K ; et la nécessité de conclure par
une **comparaison chiffrée** avec la Q25, comme l'énoncé le demande. La question ne réclame qu'un
ordre de grandeur : le facteur $1/3$ qui distinguerait un rayonnement isotrope d'une onde en incidence
normale est sans objet ici.

**III — Caractère imparfait des plans réflecteurs**
### Q31

**Stratégie.** Identifier chaque terme de l'équation, puis comparer les deux forces en majorant $\Vert\vec{v}\wedge B\vec\Vert$
à l'aide de la structure d'une opph.

**Rédaction.** Termes présents. $m^{\ast}\frac{d\vec v}{dt}$ est le terme d'inertie : la masse effective $m^{\ast}$, qui diffère de la

masse réelle $m_{e}$, rend compte de façon phénoménologique de l'interaction de l'électron de conduction
avec le réseau cristallin — l'électron n'est pas libre, mais se comporte comme une particule libre
de masse $m^{\ast}$. Le terme $-eE\vec$ est la force électrique (la charge de l'électron vaut $-e$ avec $e > 0$) ;
$-e\vec{v} \wedge B\vec$ est la partie magnétique de la force de Lorentz.

Termes absents. Le poids est totalement négligeable ( $m^{\ast}g \sim 10^{-29}$ N contre $eE \sim 10^{-19} E$ N,
soit un rapport $10^{-10}$ dès que $E \sim 1 V \cdot m^{-1}$) ; et surtout la force de freinage traduisant la relaxation
des électrons (collisions), que l'énoncé déclare explicitement négliger aux fréquences considérées —
c'est ce qui conduit à un modèle de plasma sans pertes et non à un modèle de conducteur ohmique.
Condition de négligeabilité du terme magnétique. Pour une opph dans le milieu, les champs sont
$\vec$
liés par $B\vec = \frac{k \wedge E\vec}{\omega}$, de sorte que $\Vert B\vec\Vert = \frac{k}{\omega}\Vert E\vec\Vert = \frac{\Vert E\vec\Vert}{v_{\varphi}}$ où $v_{\varphi} = \omega/k$ est la vitesse de phase. Alors

$\frac{\Vert-e\vec v \wedge B\vec\Vert}{\Vert-eE\vec\Vert} \leqslant \frac{v \Vert B\vec\Vert}{\Vert E\vec\Vert} = \frac{v}{v_{\varphi}}.$

Le terme magnétique est négligeable dès que $v \ll v_{\varphi},$ ce qui est assuré si $v \ll c$ dès lors que $v_{\varphi} \geqslant c.$

La condition porte donc sur le caractère non relativiste du mouvement des électrons de conduction
; elle sera validée en Q36, où l'on montrera que $v_{\varphi} > c$. $\square$

**Commentaire du correcteur.** La question demande de commenter les termes : il faut passer
les trois en revue et signaler ce qui a été omis (relaxation, poids), sans quoi la réponse est partielle.
Le point subtil est la condition de négligeabilité : elle ne s'écrit pas « $v \ll c$ » directement, mais «
$v \ll v_{\varphi}$ », et le lien avec $c$ n'est acquis qu'une fois $v_{\varphi} \geqslant c$ démontré — d'où le renvoi de l'énoncé à
la Q36. Écrire $B = E/c$ dans le milieu serait une faute : cette relation ne vaut que dans le vide.
### Q32

**Stratégie.** Argument de masse pour les ions ; puis intégration de l'équation du mouvement en
notation complexe et identification de la loi d'Ohm locale $\vec{\jmath} = \sigma E\vec$.

**Rédaction.** (a) Les ions. Soumis au même champ $E\vec$ avec la charge $+e$, un ion de masse $M$
obéit à $M d\vec{v}_{i}/dt = eE\vec$, soit en régime sinusoïdal $\vec{v}_{i} = \frac{eE\vec}{i\omega M}$, à comparer à $\vec{v}_{e}$ dont l'amplitude est

proportionnelle à $1/m^{\ast}$. Comme $n_{i} = n_{e}$, le rapport des densités de courant vaut

$= \frac{m^{\ast}}{M}.$
$\Vert\vec{\jmath_{i}}_{ons}\Vert$
$\Vert\vec{\jmath_{é}}_{lectrons}\Vert$
Pour un métal comme l'or ( $M \approx 197m_{p} \approx 3,3 \times 10^{-25}$ kg) et $m^{\ast} \approx 10^{-30}$ kg (cf. Q37), ce rapport
vaut $\approx 3 \times 10^{-6}$. **Les ions ne contribuent pratiquement pas** à la densité de courant : ils sont
trop inertes pour suivre une excitation à la pulsation $\omega$.
(b) Conductivité complexe. En notation complexe $e^{+i\omega t}$, $\frac{d}{dt} \rightarrow i\omega$, et en négligeant le terme

magnétique (Q31) :
$i\omega m^{\ast}\vec{v} = -eE\vec =\Rightarrow \vec{v} = -\frac{e}{im \omega}\frac{E\vec}{\ast} = \frac{ie}{m}\frac{E\vec}{\ast\omega}.$

$2$
La densité de courant, portée par les seuls électrons, vaut $\vec{\jmath} = n_{e} (-e)\vec{v} = -\frac{in_{e}e}{m^{\ast}\omega} E\vec$, d'où, par

identification à $\vec{\jmath} = \sigma E\vec$ :

$2 2$
$\sigma = - \frac{in_{e} e}{m^{\ast} \omega} = \frac{n_{e}e}{im^{\ast}\omega}.$

La conductivité est purement imaginaire : le courant est en quadrature avec le champ, donc la
puissance moyenne cédée aux électrons est nulle — le plasma sans collisions ne dissipe pas. $\square$

**Commentaire du correcteur.** Il faut chiffrer l'argument de masse, pas seulement l'énoncer : «
les ions sont plus lourds » ne vaut que si l'on donne le rapport $m^{\ast}/M \sim 10^{-6}$ et la conclusion sur
les courants. Deux pièges de calcul : la convention $e^{+i\omega t}$ (avec $e^{-i\omega t},_{\frac{\sigma}{(-}}$ change de signe — l'énoncé
impose la première, il faut la respecter) ; et le double signe moins $e$ dans la force et $-e$ dans
$\vec{\jmath} = n_{e}(-e)\vec{v}$), qui se compensent pour donner $\propto +n_{e}e^{2}$. Le caractère imaginaire pur de et
$\frac{\sigma}{se} \frac{\sigma}{te}$
son interprétation énergétique méritent une phra : c'est ce qui distingue le plasma du conduc ur
ohmique.
### Q33

**Stratégie.** Prendre le rotationnel de Maxwell-Ampère, utiliser la formule d'analyse vectorielle
fournie et $div B\vec = 0$, puis remplacer $-r\rightarrow otE\vec$ par Maxwell-Faraday et $\vec{\jmath}$ par la loi d'Ohm.

**Rédaction.** Maxwell-Ampère dans$-$ l $\rightarrow$ e m$-\rightarrow$ ilieu : $-r\rightarrow o-t_{\frac{B\vec}{-\rightarrow}}= \mu_{0}\vec{\jmath}+\mu_{0}\epsilon_{0}\partial\frac{E\vec}{\partial t}$. En prenant le rotationnel et

en utilisant la formule du formulaire $rot(rotX\vec ) = grad(divX\vec ) - \Delta X\vec$ avec $div B\vec = 0$ (Maxwell-flux)
: $-\Delta B\vec = \mu_{0} \sigma -r\rightarrow otE\vec + \mu_{0}\epsilon_{0}\frac{\partial}{\partial t} \Bigl(-r\rightarrow otE\vec\Bigr),$

le milieu étant homogène ( $\sigma$ uniforme, donc sortable du rotationnel). Maxwell-Faraday donne
$-r\rightarrow otE\vec = -\partial\frac{B\vec}{\partial t} = -i\omega B\vec$, et donc $\frac{\partial}{\partial t}\bigl(-r\rightarrow otE\vec\bigr) = -(i\omega)^{2}B\vec = \omega^{2}B\vec$. Il vient

$-\Delta B\vec = -i\omega\mu_{0}\sigma B\vec + \frac{\omega^{2}}{c^{2}}B\vec.$

Or $i\omega\mu_{0}\sigma = i\omega\mu_{0} \bigl(-\frac{in_{e}e}{m^{\ast}\omega}^{2}\bigr) = \frac{\mu_{0}n_{e}e}{m^{\ast}}^{2}$, réel. Finalement

$\Delta B\vec + \bigl(\frac{\omega^{2}}{c^{2}} - \frac{\mu_{0} n_{e} e}{m^{\ast}}^{2}\bigr)B\vec = \vec0.$

$\square$

**Commentaire du correcteur.** Trois justifications sont attendues et souvent omises : $div B\vec = 0$
(qui fait disparaître le gradient), l'homogénéité du milieu (qui autorise à sortir $\frac{\sigma}{fo}$ du rotationnel),
vceotecnltfieorrfmiaeieltleqqunu'eiel sf$-r$ o $\rightarrow$ a $o$ nu $t$ tteplt'ae $\partial$ ms$/$ ep $\partial$ xl $t$ oigycieobrml.esmPieuèttgeednodti.evesLnigtenêpetrr:oeg $($ rr $i$ aa $\omega$ pm$)p_{2}$ me $=$ leée$-$ dse $\omega:_{2}$ M,cedPlelIeu-pxcriféolc'iiesss,etu,qndueaefnolseissledafonrrmsmucuhlelaasqirudee',atnceearlmqyuseei.
### Q34

**Stratégie.** Substituer la forme d'opph dans l'équation de la Q33 : le laplacien se réduit à $-k^{2}$.

**Rédaction.** Pour une opph de phase $\omega t-kz$, soit $B\vec = e^{i(\omega t-kz)}$, on a $\Delta B\vec = \frac{\partial^{2}}{\partial}\frac{B\vec}{z^{2}} = (-ik)^{2}B\vec =$
$\frac{B\vec_{0}}{pli}$

$-k^{2}B\vec$. En reportant dans l'équation de la Q33 et en sim fiant par $B\vec /= \vec0$ :

$k^{2} = \frac{\omega^{2}}{c^{2}} - \frac{\mu_{0} n_{e} e}{m^{\ast}}^{2} = \frac{1}{c^{2}} \bigl(\omega^{2} - \frac{n_{e}e}{\epsilon_{0}m^{\ast}}^{2}\bigr),$

en utilisant $\mu_{0} = \frac{1}{\epsilon_{0}c^{2}}$. $\square$

**Commentaire du correcteur.** La seule difficulté est de mener proprement la substitution du
laplacien pour une onde ne dépendant que de $z$ ; il faut le dire, car $\Delta = \partial_{x}^{2} + \partial_{y}^{2} + \partial_{z}^{2}$ en général.
Le regroupement en $1/c^{2}$ n'est pas cosmétique : il prépare l'identification de $\omega_{P}$ à la question
suivante. Contrôle d'homogénéité : $n_{e}e^{2}/(\epsilon_{0}m^{\ast})$ a bien la dimension du carré d'une pulsation
( $m^{-3} \cdot C^{2}/(F \cdot m^{-1} \cdot kg) = s^{-2}$).
### Q35

**Stratégie.** Discuter le signe de $k^{2}$ : la propagation exige $k$ réel.

**Rédaction.** Posons

$\surd 2 2 2$
$\omega_{P} = \frac{n_{e} e^{2}}{\epsilon_{0} m^{\ast}}$ de sorte que $k = \frac{\omega - \omega_{P}}{c^{2}}.$

Deux régimes :

• si $\omega > \omega_{P}$ : $k^{2} > 0$, $k$ est réel, l'onde se propage sans atténuation (le milieu est transparent, et
non dissipatif puisque $\sigma$ est imaginaire pur) ;
$\sqrt{\omega^{2} - \omega^{2}}$
• si $\omega < \omega_{P}$ : $k^{2} < 0$, $k = \pm i\kappa$ avec $\kappa = P /c$ réel, et $e^{-ikz} = e^{\mp\kappa z}$ : l'onde est évanescente,

son amplitude décroît exponentiellement (on retient la solution bornée). Il n'y a pas propagation,
mais réflexion sur le milieu.

$\omega_{P}$ sépare donc les deux comportements : c'est une **pulsation de coupure**, dite pulsation plasma.
$\square$

**propagation**

$2$
$P$
$\omega$
$/$
$\omega$
$1 c_{oupure} \omega_{P} \sqrt{\omega^{2} + k^{2}c^{2}}$
$\omega = P$
**onde évanescente asymptote** $\omega = kc$
$0$
$0 1 2$
$kc/\omega_{P}$

Figure 8: Relation de dispersion du plasma sans collisions : $\omega^{2} = \omega_{P}^{2} + k^{2}c^{2}$. Aucune onde ne
se propage sous $\omega_{P}$ ; au-dessus, la vitesse de phase $\omega/k$ est supérieure à $c$ et tend vers $c$ à haute
fréquence.

**Commentaire du correcteur.** Une copie qui se contente d'écrire « $k = 0$ pour $\omega = \omega_{P}$, donc
coupure » ne montre rien : c'est la discussion des deux régimes (propagation / évanescence) qui
établit l'existence d'une coupure. Il faut préciser que l'évanescence n'est pas une absorption : le
milieu ne dissipe pas (Q32), il réfléchit — c'est exactement ce qui rend un métal réfléchissant en
dessous de sa fréquence plasma, et donc ce qui légitime le modèle du miroir parfait de la partie A
tant que $\omega \ll \omega_{P}$.

### Q36

**Stratégie.** $v_{\varphi} = \omega/k$ à partir de la relation de dispersion, puis on compare à $c$ pour valider
l'hypothèse de la Q31.

**Rédaction.** Dans le domaine de propagation ( $\omega > \omega_{P}$), $k$ est réel positif et

$v_{\varphi} = \frac{\omega}{k} = \sqrt{\surd}_{\frac{\omega c}{\omega^{2} - \omega^{2}}}= \frac{c}{2} > c.$
$P 1 - \frac{\omega_{P}}{\omega^{2}}$

Validation de l'hypothèse de la Q31. La Q31 a établi que le terme magnétique est négligeable
devant le terme électrique dès que $v \ll v_{\varphi}$. Comme $v_{\varphi} > c$, il suffit que la vitesse des électrons
de conduction vérifie $v \ll c$, c'est-à-dire que leur mouvement soit non relativiste. C'est bien le cas
: l'amplitude de vitesse imposée par le champ vaut $v = \frac{eE}{m^{\ast}\omega}$, et pour les pulsations optiques et

ultraviolettes mises en jeu ici ( $\omega \sim \omega_{P} \sim 2 \times 10^{16} rad \cdot s^{-1}$, cf. Q37) et des champs de quelques
$V \cdot m^{-1}$ à quelques $10^{5} V \cdot m^{-1}$, on trouve $v \lesssim 10^{-2} m \cdot s^{-1}$ à $10^{3} m \cdot s^{-1}$, très inférieure à $c$.
L'hypothèse est donc validée. $\square$

**Commentaire du correcteur.** $v_{\varphi} > c$ n'est pas une violation de la relativité : la vitesse de phase
n'est pas une vitesse de transport d'énergie ni d'information — une remarque toujours bienvenue,
et cohérente avec le programme de MPI qui distingue vitesses de phase et de groupe (ici $v_{g}v_{\varphi} = c^{2}$,
donc $v_{g} < c$). L'énoncé demande explicitement de « valider l'hypothèse faite à la question Q31 » :
il faut refermer la boucle en citant Q31 et en concluant, et non se contenter de calculer $v_{\varphi}$.
### Q37

**Stratégie.** Exprimer $\omega_{P}$ à partir de $\lambda_{P}$, puis inverser la relation de la Q35 pour obtenir $m^{\ast}$.

$2 2$
**Rédaction.** $\lambda_{P} = \frac{2\pi c}{\omega_{P}}$ donne $\omega_{P} = \frac{2\pi c}{\lambda_{P}}$, et la Q35 donne $\omega_{P} = \frac{n_{e}e}{\epsilon_{0}m^{\ast}}$, d'où

$\ast 2 2 2$
$m = \frac{n_{e}e}{\epsilon_{0} \omega^{2}} = \frac{n_{e} e \lambda_{P}}{4\pi^{2} \epsilon_{0} c^{2}}.$

$P$
Application numérique pour l'aluminium ( $\lambda_{P} = 78,6$ nm, $n_{e} = 1,96 \times 10^{29} m^{-3}$) :

$\omega_{P} = \frac{2\pi \times 2,99 \times 10^{8}}{78,6 \times 10^{-9}} = 2,39 \times 10^{16} rad \cdot s^{-1},$

puis, avec $e^{2} = 2,56 \times 10^{-38} C^{2}$ :

$m^{\ast} = \frac{1,96 \times 10^{29} \times 2,56 \times 10^{-38}}{-12 16 2 8,85 \times 10 \times (2,39 \times 10 )} = \frac{5,02 \times 10^{-9}}{8,85 \times 10^{-12} \times 5,71 \times 10^{32}} = \frac{5,02 \times 10^{-9}}{5,06 \times 10^{21}},$

$m^{\ast} = 9,9 \times 10^{-31} kg$ soit $\frac{m^{\ast}}{m_{e}} = \frac{9,9}{9,10} = 1,09.$

La masse effective des électrons de conduction de l'aluminium est donc voisine de leur masse réelle,
supérieure d'environ $9\%$ : le modèle du gaz d'électrons quasi libres est ici raisonnable. $\square$

**Commentaire du correcteur.** Le calcul doit être conduit en deux temps ( $\omega_{P}$ puis $m^{\ast}$), avec les
puissances de $10$ contrôlées à chaque étape ; la mise au carré de $\omega_{P}$ est l'endroit où l'on perd un
facteur $10^{16}$ si l'on est distrait. La comparaison finale à $m_{e}$ n'est pas demandée explicitement mais
elle donne son sens au résultat : sans elle, « $9,9 \times 10^{-31}$ kg » ne dit rien. Un ordre de grandeur
voisin de $m_{e}$ est le contrôle de vraisemblance de la question.
### Q38

**Stratégie.** (Question à prise d'initiative.) On lit sur la figure 8 le comportement asymptotique
de $\eta_{F}$ pour $a \ll \lambda_{P}$ : la droite en tirets, en échelle log-log, a une pente que l'on relève ; on combine
ensuite avec la loi théorique $F_{th} \propto a^{-4}$.

**Rédaction.** Sur la figure 8, tracée en échelle log-log, la droite en tirets (comportement
asymptotique aux courtes distances, $a \ll \lambda_{P}$) relie approximativement $(a/\lambda_{P},\eta_{F}) = (10^{-2}, 1,5 \times$
$10^{-2})$ à $(10^{-1}, 1,5 \times 10^{-1})$ : elle a pour pente

$\frac{\Delta log_{10} \eta_{F}}{\Delta log_{10}(a/\lambda_{P})} = \frac{1}{1} = 1.$

Donc, pour $a \ll \lambda_{P}$,
$\eta_{F} \simeq Cte \times \frac{a}{\lambda_{P}} ($ pente $1).$

Par définition, $F_{mes} = \eta_{F} F_{th}$, et la Q23–Q24 donne $\Vert F_{th}\Vert = \frac{\kappa\hslash cL^{2}}{a^{4}} \propto a^{-4}$. Par conséquent

$\Vert F_{mes}\Vert \propto \frac{a}{\lambda_{P}} \times a^{-4} = \frac{a^{-3}}{\lambda_{P}},$

$\alpha^{\prime} \prime$
$\Vert F_{mes}\Vert \propto a$ avec $\alpha = -3.$

Lecture physique. Aux très courtes distances, l'onde pénètre dans le métal sur une épaisseur
de l'ordre de $\lambda_{P}/2\pi$, qui n'est plus négligeable devant $a$ : tout se passe comme si la cavité était
effectivement plus longue, ce qui affaiblit la force et adoucit sa divergence, de $a^{-4}$ à $a^{-3}$. Le facteur
$\hslash c$ y est remplacé par $\hslash\omega_{P}$ à un facteur numérique près, la fréquence plasma devenant le paramètre
lpeermtiinroeinrt.paArufaxitg.randes distances ( $a \gg \lambda_{P}$), $\eta_{F} \rightarrow 1$ (figure 8) et l'on retrouve $\alpha^{\prime} = -4$, c'est-à-dire

Cohérence avec la figure 7. Sur l'intervalle réellement exploré expérimentalement ( $10^{-7}$ à $10^{-5}$ m,
soit $a/\lambda_{P}$ de $0,7$ à $70$ pour l'or), $\eta_{F}$ passe de $0,48$ à $0,98$ : la pente locale y vaut $log(0,98/0,48)/2 \approx$
$0,15$, et l'exposant effectif $-4 + 0,15 \approx -3,9$ n'est plus entier. L'exposant entier $\alpha^{\prime} = -3$ est donc
bien le régime asymptotique $a \ll \lambda_{P}$, hors du domaine des figures 7 et 4. $\square$

**Commentaire du correcteur.** La question est à initiative : le raisonnement doit être explicité
— relevé de la pente sur la figure 8, loi $\eta_{F} \propto a$, combinaison avec $a^{-4}$. Deux pièges. (i) La figure 8
est en log-log : la « pente » est un rapport de logarithmes, pas une pente géométrique. (ii) L'énoncé
impose $\alpha^{\prime}$ entier négatif, ce qui doit orienter vers le régime asymptotique $a \ll \lambda_{P}$ (droite en tirets,
explicitement légendée) plutôt que vers une régression sur le domaine de la figure 7, qui ne donne
pplaussdf'aeinbtleierq.ueIllfaaufotrcaeusisdiéavléeri(fi $\eta$ er q $<$ u $1$ e)leetrédséuclrtoaîttemstoicnoshvériteen.t : $\vert\alpha^{\prime}\vert = 3 < 4$, la force réelle est bien

$F$
### Q39

**Stratégie.** Calculer $a/\lambda_{P}$ dans les deux cas pour les deux métaux, lire $\eta_{F}$ sur la figure 7, puis
peser le gain de signal contre les contraintes expérimentales.

**Rédaction.** Cas 1 : $a = 0,1 \mu m = 100$ nm. On a $\frac{a}{\lambda^{Al}} = \frac{100}{78,6} = 1,27$ et $\frac{a}{\lambda^{Au}} = \frac{100}{137} = 0,73$.

$P P$
Comme $\eta_{F}$ est une fonction croissante de $a/\lambda_{P}$ (figure 8), l'aluminium — dont la longueur d'onde
plasma est la plus courte, donc la densité électronique effective la plus favorable — donne le plus
grand $\eta_{F}$. La figure 7 le confirme : à $a = 10^{-7}$ m, $\eta_{F}^{Al} \approx 0,55$ contre $\eta_{F}^{Au} \approx 0,48$. Le signal mesuré
est donc environ $15\%$ plus grand avec l'aluminium : à courte distance, le choix du métal compte, et
l'aluminium est a priori le meilleur réflecteur.
Cas 2 : $a = 10 \mu m$. Alors $a/\lambda_{P} \approx 127$ (Al) et $73$ (Au) : on est dans le régime $a \gg \lambda_{P}$ où
cb $\eta o^{F}$ iennd $\rightarrow$ uqcut $1$ ee.ul'raLleausmtfigianuliorurems7. **in** d **d** o **i** n **ff** n **é** e **re** $\eta n^{F}$ **t** $\approx$: l $0$ a$,9$ c $8$ onpdouucrtivleitsétfironiisemneétsaeuxm,acnoiufersbteespcluons,foentdlu'oers.coLneviecnhtoiaxudssui

Choix pour $a \sim 100$ nm. Le gain de $15\%$ sur l'amplitude est réel, mais il faut le comparer aux
erreurs systématiques. L'aluminium s'oxyde spontanément à l'air en formant une couche d'alumine
$Al_{2}O_{3}$ de quelques nanomètres, isolante : la surface réfléchissante effective n'est plus la surface
géométrique, et sa position est mal connue à quelques nanomètres près. Or, à $a = 100$ nm et pour
$F \propto a^{-3}$ à $a^{-4}$, une incertitude $\delta a = 2$ nm entraîne $\delta F/F = 3$ à $4 \times \delta a/a = 6$ à $8\%$ — soit trois à
quatre fois la précision expérimentale de $2\%$ annoncée dans l'énoncé, et bien davantage que les $15\%$
gagnés une fois pour toutes sur l'amplitude. De plus, une couche isolante compromet l'égalisation
des potentiels des deux surfaces, indispensable pour éliminer la force électrostatique parasite.

L'or est préféré : chimiquement inerte, il n'a pas de couche d'oxyde, donc pas d'incertitude sur $a$ ni sur le potentiel de surface.

Le $15\%$ d'amplitude perdu est un prix modeste pour supprimer une erreur systématique mal maîtrisée
: c'est le raisonnement standard en métrologie, où l'on privilégie l'exactitude sur le signal. $\square$

**Commentaire du correcteur.** La question comporte trois demandes distinctes (cas 1, cas 2,
puis le choix à $100$ nm avec justification de l'or) : il faut y répondre séparément, sous peine de
perdre la moitié de la question. La justification de l'or ne peut pas se lire sur les figures — c'est un
argument de chimie et de métrologie (inertie chimique de l'or, absence d'oxyde, stabilité du potentiel
de surface), et l'énoncé le demande explicitement (« proposer une justification »). Le chiffrage de
l'effet d'une couche d'oxyde de quelques nanomètres, via $\delta F/F \approx 4\delta a/a$, transforme un argument
qualitatif en argument décisif.

**IV — Mesure de déflexion par interférométrie en quadrature de phase**
### Q40

**Stratégie.** Les deux rayons sont parallèles et se réfléchissent l'un sur la base fixe, l'autre sur
l'extrémité déplacée de $d$. La différence de marche est le double de $d$ (trajet aller et retour), d'où le
retard de phase.

**Rédaction.** Sous l'hypothèse d'un angle de déflexion faible, les deux rayons restent parallèles à
leur direction incidente et le retour est inverse. Le rayon réfléchi à l'extrémité parcourt, par rapport
à celui réfléchi sur la base, un trajet supplémentaire de $d$ à l'aller et de $d$ au retour : la différence de
marche vaut
$\delta = 2d.$

Le retard de phase associé, pour une onde de longueur d'onde $\lambda_{0}$ dans le vide, est

$\varphi = \frac{2\pi}{\lambda_{0}} \delta = \frac{4\pi d}{\lambda_{0}}.$

Car'reisvtebaiveenc ulanprheataserd$-$: $\varphi$ l—e racyeoqnuiqeusitfcroahpépreenl'texavtreécml'iatmé pdleistcuednedu $e_{\prime}\bigl($ p $\vec{e}$ ar $+$ co $eu_{-}r_{i}t_{\varphi}\vec{e}$ un $\bigr)$ cdhoenmniéne pplaursl'léonnogn,ciél
$\frac{E_{0}}{nt}$
$x y$
après recombinaison, le rayon polarisé selon $\vec{e}_{y}$ étant préciséme celui de l'extrémité. $\square$

$E0 \vec{e}y E0 \vec{e}x$

différence de marche
$\delta = 2d$, retard $\varphi = 4\pi d/\lambda0$

extrémité base immobile
$d$

Figure 9: Les deux rayons de la figure 11 : celui polarisé selon $\vec{e}_{x}$ se réfléchit sur la base immobile
(référence), celui polarisé selon $\vec{e}_{y}$ sur l'extrémité déplacée de $d$. L'aller-retour double le déplacement.

**Commentaire du correcteur.** Le facteur $2$ de l'aller-retour est le seul enjeu de la question, et
c'est l'oubli classique ( $\varphi = 2\pi d/\lambda_{0}$ serait faux d'un facteur $2$, donc $\delta d$ de la Q43 aussi). Il faut aussi
préciser que $\lambda_{0}$ est la longueur d'onde dans le vide (le trajet supplémentaire se fait dans le vide, ou
dans l'air d'indice $\approx 1$). Enfin, on vérifie la cohérence du signe avec l'amplitude $e^{-i\varphi}$ imposée par
l'énoncé, en convention $e^{+i\omega t}$ : un retard correspond bien à un facteur $e^{-i\varphi}$.
### Q41

**Stratégie.** Il faut identifier les deux directions de polarisation sur lesquelles $BD_{1}$ doit projeter le
champ pour faire apparaître les combinaisons $1 \pm e^{-i\varphi}$. On décompose donc l'amplitude incidente
sur une base tournée d'un angle inconnu et l'on ajuste cet angle.

**R** tra **é** n **d** s **a** v **c** e **t** r **i** s **o** e **n** e**.** st lLeepflaainsc $($ e $\vec{e}$ au$,\vec{e}$ qu$)$ i,aetttesionnt a $B$ m $Dp_{1}$ listeupdreocpoamgeplseexloene $\vec{e}$ s $t_{z} E$ ( $\vec$ fig $=$ ur $Ee_{\prime}$ 9 $\bigl($, $\vec{e}$ sc $+$ hé $em_{-}a_{i\varphi}$ d $\vec{e}$ e $\bigr)$ d.roite) : son plan
$x y 0 x y$
Introduisons les deux bissectrices des axes $x$ et $y$ :

$\vec{e}_{x} + \vec{e}_{y} \vec{e}_{y} - \vec{e}_{x}$
$\vec{u} = \sqrt{2} , \vec{v} = \sqrt{2} ,$

qui forment une base orthonormée du plan transverse, avec $\vec{u}\wedge\vec{v} = \vec{e}_{z}$ (trièdre direct, comme l'exige
$\vec{u} - \vec{v} \vec{u} + \vec{v}$
la figure 10 avec $\vec{e}_{w} = \vec{e}_{z}$, normale à la face d'entrée). Alors $\vec{e}_{x} = \sqrt{2}$ et $\vec{e}_{y} = \sqrt{2}$ , d'où

$E\vec = \surd E_{\frac{0}{2}}^{\prime}\Bigl[\bigl(1 + e^{-i\varphi}\bigr)\vec{u} + \bigl(e^{-i\varphi} - 1\bigr)\vec{v}\Bigr].$

$BD_{1}$ sépare les composantes selon $\vec{u}$ (rayon non dévié) et selon $\vec{v}$ (rayon décalé), sans introduire
de déphas $\surd$ a entre elles. On obtient donc exactement les amplitudes annoncées par l'énoncé, avec
$\prime_{\prime} \prime \frac{ge}{2}$
$E_{0} = E_{0}/$ :

$\vec{e}_{x} - \vec{e}_{y}$
$\vec{e}_{A1} = \vec{u} = \frac{\vec e_{x} +\vec e_{y}}{2}\sqrt{2}$ (cadran $A_{1}$, rayon non dévié)$, \vec{e}_{B1} = -\vec{v} = \surd$ (cadran $B_{1}$, rayon décalé)$.$

(Le signe global sur $\vec{e}_{B1}$ est sans conséquence : seule l'intensité $E\vec \cdot E\vec^{\ast}$ est mesurée.) Les vecteurs

$\vec{e}_{A1}$ et $\vec{e}_{B1}$ sont bien unitaires et orthogonaux.
Orientation demandée pour $BD_{1}$. D'après la figure 10, $\vec{e}_{u}$ est orthogonal à l'axe optique $\vec{e}_{ao}$,
et $\vec{e}_{ao}$ appartient au plan $(\vec{e}_{v},\vec{e}_{w})$. Il faut donc placer $BD_{1}$ de sorte que : sa face d'entrée soit

perpendiculaire à $\vec{e}_{z}$ ( $\vec{e}_{w} = \vec{e}_{z}$) ; et que la projection de son axe optique sur le plan transverse soit
dirigée selon $\vec{v}$, c'est-à-dire à $135^{\circ}$ de $\vec{e}_{x}$. Autrement dit, **le cristal est tourné de** $45^{\circ}$ **autour de**
**l'axe de propagation** par rapport aux axes $(x,y)$. $\square$

$\vec{e}_{y}$

$\vec{v} \vec{e}_{A1} = \vec{u}$
projection
de $\vec{e}ao$
$45^{\circ}$
$\vec{e}_{x}$

$\vec{e}_{B1}$

plan transverse (propagation selon $\vec{e}z$, sortant)

Figure 10: Orientation de $BD_{1}$ : ses axes neutres $(\vec{u},\vec{v})$ sont les bissectrices des axes $(x,y)$, soit une
rotation de $45^{\circ}$ autour de la direction de propagation. Le rayon non dévié (polarisé selon $\vec{u}$) porte
$1 + e^{-i\varphi}$ et atteint $A_{1}$ ; le rayon décalé porte $1 - e^{-i\varphi}$ et atteint $B_{1}$.

**Commentaire du correcteur.** L'énoncé demande explicitement « un ou plusieurs schémas
adaptés » où figurent $\vec{e}_{x}$, $\vec{e}_{y}$, $\vec{e}_{A1}$ et $\vec{e}_{B1}$ : une réponse sans figure est incomplète, quelle que soit la
qualité du calcul. Il faut aussi vérifier que la b $\surd$ a $(\vec{u},\vec{v})$ est directe avec $\vec{e}_{w}$, contrainte imposée par
$\frac{se}{2}$
la figure 10 — c'est ce qui fixe $\vec{v} = (\vec{e}_{y} - \vec{e}_{x})/$ et non son opposé, et qui explique le signe global
sur $\vec{e}_{B1}$, à signaler plutôt qu'à dissimuler. L'idée physique à faire ressortir : à $45^{\circ}$, chaque cadran
reçoit la somme et la différence des deux polarisations, c'est-à-dire fait interférer les deux bras —
sans cette rotation, on mesurerait deux intensités indépendantes et l'information de phase serait
perdue.
### Q42

**Stratégie.** (Question à prise d'initiative.) On calcule $C_{1}$ à partir des amplitudes données, puis
$C_{2}$ en tenant compte de la lame $\lambda/4$, qui revient à remplacer $\varphi$ par $\varphi - \pi/2$ dans la voie 2. On
reconnaît alors la forme exponentielle de $C$.

$B$ **Ré**. **d** O **ac** r **tion.** (a) Voie 1. Les intensités valent $I_{A1} = E\vec_{A1} \cdot E\vec_{A1}^{\ast} = \vert E_{0}^{\prime\prime}\vert^{2} \vert1+e^{-i\varphi}\vert^{2}$ et de même pour

$1 \vert1 \pm e^{-i\varphi}\vert^{2} = \bigl(1 \pm e^{-i\varphi}\bigr)\bigl(1 \pm e^{+i\varphi}\bigr) = 2 \pm 2cos\varphi.$

Donc
$C_{1} = \frac{I_{A1} - I_{B1}}{I_{A1} + I_{B1}} = \frac{(2 + 2cos\varphi) - (2 - 2cos\varphi)}{(2 + 2cos\varphi) + (2 - 2cos\varphi)} = \frac{4cos\varphi}{4} = cos\varphi.$

(b) Voie 2. En l'absence de la lame, l'énoncé indique que $BD_{2}$ produit exactement la même
structure, donc $C_{2}$ vaudrait aussi $cos\varphi$. La lame $\lambda/4$ introduit une avance de phase de $\pi/2$ sur la
composante selon $y$ par rapport à l'autre composante transverse de cette voie (selon $z$, le faisceau se
propageant horizontalement après $CS_{s}$). En convention $e^{+i\omega t}$, une avance de $\pi/2$ revient à multiplier
l'amplitude complexe correspondante par $e^{+i\pi/2}$. La composante « extrémité du levier », qui portait
$e^{-i\varphi}$, porte donc désormais
$e^{-i\varphi} e^{+i\pi/2} = e^{-i(\varphi-\pi/2)}.$

Tout se passe donc, sur la voie 2, comme si le déphasage valait $\varphi^{\prime} = \varphi - \pi/2$, et le calcul du (a)
donne $C_{2} = cos\Bigl(\varphi - \frac{\pi}{2}\Bigr) = sin\varphi.$

(c) Conclusion.
$i\varphi$
$\frac{C = C_{1} + iC_{2} = cos\varphi + isin\varphi = e .}{écrit donc le cercle unité du plan (C_{1},}$

Le point représentatif de $C$ d $C_{2})$, et
$\varphi = \theta = argC = \bigl(\vec{u}\widehat_{C1}, -O-M\rightarrow\bigr),$

l'angle polaire du point $M$ de coordonnées $(C_{1},C_{2})$, mesuré depuis l'axe des $C_{1}$.
Intérêt du dispositif (d'où le nom « quadrature de phase »). Une mesure de la seule voie 1
donnerait $cos\varphi$, donc $\varphi$ au signe près et avec une sensibilité nulle au voisinage de $\varphi = 0$ ou $\pi$
(là où $dcos\varphi/d\varphi = 0$). La seconde voie, en quadrature, lève l'ambiguïté et garantit une sensibilité
:unilifeosrtmiens:e $\vert$ n $d$ s $C$ ib $\vert$ le $=$ a $\vert$ u $d$ x $\varphi\vert$ flquucetullaetqiounessodiet plauvisaslaenucreddeu $\varphi$.LADSeEpRlu,s,et $\theta \varphi$ estesutnmraepsuproértsudr'intoteuntseituénsenporlamgaelidseé

$2\pi$ sans saut de frange. $\square$

$C_{2} = sin\varphi$

$M(C1,C2)$
$sin\vert C\varphi\vert = 1$

$\frac{\theta = \varphi}{cos\varphi} C1 = cos\varphi$

Figure 11: Contraste complexe dans le plan $(C_{1},C_{2})$ : $\frac{C}{in}= e^{i\varphi}$ parcourt le cercle unité, et la déflexion
se lit directement sur l'angle polaire $\theta = \varphi = 4\pi d/\lambda_{0}$, dépendamment de l'intensité du LASER.

**Commentaire du correcteur.** Question à initiative : il faut expliciter la démarche, et notamment
pourquoi la lame $\lambda/4$ revient à décaler $\varphi$ de $\pi/2$ — c'est le seul point réellement subtil, et il exige
de respecter la convention $e^{+i\omega t}$ imposée par l'énoncé (avec la convention opposée, on trouverait
$\frac{C}{se}$ est $=$ dcéov $en^{-}$ el $s^{i}o^{\varphi}$ tpa,npdteon(e $=$ nc $\theta$ m $4\vert=$ u $E$ l $t_{\prime}-_{\prime}$ i $\vert p_{2}\varphi$ l)i,a;ncl'etimpqaupriorleetsatcnoltnaejucsltgéuladé,eceoltahénnroeonnrmceena,léàicsarsiitvgioannnat.le $1$ rE) $\pm$ n. fi $e$ D $n^{-}$ e$,^{2}u^{i}l^{\varphi}$ xe ;pmeièotgtlee«sddpéenréoccamilscienural»t:eiu $\vert$ m $1$ r $\pm$ p $I_{A}$ o $es^{-}+e^{i\varphi}I$ d $\vert_{B}e^{2}$

$0$
dire quel angle : l'argument de $C$, soit l'angle polaire du point $(C_{1},C_{2})$ — pas un angle quelconque.
### Q43

**Stratégie.** Inverser la relation $\theta = \varphi = 4\pi d/\lambda_{0}$ de la Q40 et de la Q42, puis discuter le résultat au
regard de l'ordre de grandeur des forces de Casimir mesurées (figure 4) et de la résolution en force
annoncée dans l'énoncé.

**Rédaction.** D'après les Q40 et Q42, $\theta = \varphi = \frac{4\pi d}{\lambda_{0}}$ ; la relation étant affine, elle se différencie en

$\delta d = \frac{\lambda_{0}}{4\pi} \delta\theta.$

Application numérique avec $\lambda_{0} = 633$ nm et $\delta\theta = 10^{-5}$ rad :

$\delta d = \frac{633 \times 10^{-9} \times 10^{-5}}{4\pi} = \frac{6,33 \times 10^{-12}}{12,57} =\Rightarrow \delta d = 5,0 \times 10^{-13} m = 0,50 pm.$

Conclusion dans le contexte de l'effet Casimir. La résolution en déflexion est donc d'un demipicomètre, soit environ $1/200$ du diamètre d'un atome : c'est une résolution remarquable, obtenue
parce que la mesure porte sur un angle normalisé (Q42) et non sur une intensité absolue. L'énoncé
indique par ailleurs (partie C.I) que le microscope à force atomique employé renseigne sur la force
« à quelques piconewtons près » ; si l'on relie force et déflexion par la raideur $k$ du micro-levier,
$\delta F = k \delta d$, une résolution en force de $1$ pN associée à $\delta d = 0,5$ pm correspondrait à $k \approx 2 N \cdot m^{-1}$ —
valeur tout à fait usuelle pour une lamelle de $100 \mu m$. Autrement dit, la détection interférométrique
n'est pas le facteur limitant de l'expérience : la limite de quelques piconewtons provient de la raideur
du levier et des sources de bruit qui l'agitent (fluctuations thermiques, dérives, vibrations), non de
la lecture optique de sa déflexion. Comme les forces à mesurer valent $0,1$ à $0,5$ nN (figure 4), soit
$100$ à $500$ fois la résolution en force annoncée, la mesure de l'effet Casimir est largement à la portée
du dispositif. $\square$

**Commentaire du correcteur.** Le facteur $4\pi$ vient de la Q40 (aller-retour) : une erreur d'un
facteur $2$ ici est la conséquence directe d'une Q40 bâclée. L'énoncé demande de « conclure dans
le contexte de l'étude de forces de Casimir » : un nombre seul ne suffit pas, il faut le confronter
aux ordres de grandeur du sujet (les $0,1$– $0,5$ nN de la figure 4 et les « quelques piconewtons » de
la partie C.I). Rappelons que la raideur du levier n'est pas donnée par l'énoncé : on ne peut donc
que la déduire de la cohérence entre les deux résolutions, ce qui doit être présenté comme tel et non
comme une donnée.
## Bilan

Le sujet reconstruit l'effet Casimir en n'utilisant, du côté quantique, que l'équation de Schrödinger
et l'inégalité de Heisenberg — tout le reste est de l'électromagnétisme de MPI. Quatre résultats
structurent le devoir :

1. $P_{rad} = \langle u_{em}\rangle$ sur un conducteur parfait (Q8), retrouvé par un bilan de quantité de mouvement
photonique (Q9) ;
2. l'énergie de point zéro $\hslash\omega_{0}/2$, conséquence directe de l'inégalité de Heisenberg (Q16), transposée
à chaque mode du champ ;
3. $E_{Cas}(a) = -\frac{\pi^{2}\hslash cL^{2}}{720a^{3}}$ et $\Delta P_{Cas} = \frac{\pi^{2}\hslash c}{240a^{4}} = 13$ Pa à $a = 100$ nm (Q22 à Q25), d'où le caractère

attractif et la portée submicronique ;

4. la confrontation à l'expérience : $F_{sp} \approx 0,14$ nN à $d = 100$ nm, en accord avec la figure 4 (Q28),
corrections de température négligeables sous quelques micromètres (Q30) et de conductivité finie
donnant $\eta_{F} \approx 0,5$ à $100$ nm (Q38–Q39).

Le fil conducteur méthodologique est le traitement des divergences : la somme $\sum_{n} \hslash\omega_{n}/2$ est infinie
(Q17), mais toutes les quantités physiques du problème sont des différences — entre cavité discrète
et continuum (Q19, Q22), entre pression extérieure et intérieure (Q25), entre deux cadrans d'une
photodiode (Q42). C'est cette constance de la démarche, plus que chaque calcul pris isolément, qui
donne son unité au sujet.
