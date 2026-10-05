# Corrigé — Épreuve de Sciences Industrielles A

Banque PT, concours d'admission 2026 — filière PT

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le programme officiel de SII des filières PTSI/PT (millésime
2021) et sur les pièges intrinsèques de la question, jamais sur une statistique ou une remarque de
jury.

**Thème et fil directeur.** Le support est un exosquelette d'assistance du poignet destiné aux opérateurs de découpe de viande (ADIV / LAB4i), dont la fonction est de réduire les troubles musculosquelettiques en fournissant une partie du couple articulaire. Le sujet suit la démarche de l'ingénieur
de bout en bout, en cinq parties strictement indépendantes qui parcourent toute la chaîne : **(A)** on
quantifie le besoin par une étude dynamique puis quasi-statique de l'ensemble {avant-bras, poignet,
main + couteau} — on obtient le couple de déviation radio-ulnaire que l'opérateur doit fournir, et
par comparaison à sa capacité maximale (règle des 20% de l'INRS), le couple que l'exosquelette doit
prendre à sa charge; **(B)** on étudie la compatibilité cinématique de l'orthèse avec le bras — degré
d'hyperstatisme d'un modèle « tout pivot », recherche d'un modèle isostatique par introduction de
liaisons cylindre-plan, puis loi entrée-sortie géométrique reliant l'orientation du gant à la longueur
des muscles pneumatiques, avec résolution numérique (Newton) et lecture d'abaque; **(C)** on caractérise l'actionneur — muscle de McKibben, modèle linéarisé force-pression-contraction, montage
antagoniste sur poulie, mise en équation dynamique et identification d'un second ordre à partir
d'une réponse indicielle; **(D)** on boucle : asservissement en effort de la déviation radio-ulnaire, avec
modélisation de l'interface visco-élastique main/gant, étude de stabilité et de précision (correcteur
P, PI, puis P $I^{2}$ avec avance de phase), lecture de diagrammes de Bode et validation des exigences;
**(E)** on valide enfin la source d'énergie — compression isentropique dans le compresseur, remplissage de l'accumulateur, et exploitation d'un diagramme d'états pour tracer un chronogramme. Le
fil rouge est le diagramme des exigences (Tableaux 1 et 2) : presque chaque question se termine par
la validation ou l'invalidation d'une exigence identifiée par son **Id**.

**Carte stratégique.** Sans rapport de jury disponible, l'ordre de traitement conseillé se déduit de la
structure du sujet et du poids horaire annoncé par l'énoncé (A : 40min; B, C, D : 1h10 chacune;
E : 30min pour 5h d'épreuve) :
— **Les cinq parties sont indépendantes** : c'est explicitement écrit. Il n'y a donc aucune raison de
rester bloqué. Le seul couplage réel est le vocabulaire (paramétrage $\alpha,\beta$ de l'annexe C, notations
de torseurs de la page 5) : ces deux pages sont à lire en premier, une fois pour toutes.
— **Rentabilité décroissante** : la partie E (Q45–Q48) est la plus courte et la plus sûre (thermodynamique du gaz parfait, lectures graphiques, chronogramme) pour un poids de 30min; la partie
A (Q1–Q6) est un exercice de dynamique du solide très classique, à traiter tôt. Les parties C et
D sont les plus longues mais très guidées : chaque question y donne le résultat de la précédente,
on peut donc entrer n'importe où.
— **Questions les plus coûteuses** : Q9 et Q12 (hyperstatisme et contraintes de montage) demandent une démarche rigoureuse et sont chronophages si l'on n'a pas la méthode automatisée;
Q25 (mise en équation aboutissant à (C.4)) est un calcul long où un signe mal posé fait tout
rater — heureusement le résultat est donné, donc il faut y arriver ; Q34 est la question la plus
technique de la partie D (deux capteurs, bras de levier différents).

— **Questions « gratuites »** à ne pas manquer : Q19 (unités), Q20 (allure), Q29–Q32 (lecture de
diagrammes et de catalogue), Q45–Q47. Elles représentent un volume de points important pour
un coût très faible.
— **Attention aux résultats donnés** : (B.1), (C.4), (D.1)–(D.4) sont fournis. Une question dont
le résultat est donné se traite toujours, quitte à admettre l'étape intermédiaire manquante : le
correcteur voit la démarche.
— **Signalement d'incohérence** : la légende de la **Figure 12** intervertit les rôles de $\alpha$ et $\beta$ par
rapport à l'annexe C.2.1 et à Q18. Le candidat doit le signaler sur sa copie (l'énoncé l'y invite
en page de garde) et poursuivre avec la convention de l'annexe C, la seule cohérente avec (B.1).
## Partie A — Étude mécanique de l'ensemble main, poignet et avant-
## bras

**Rappel du paramétrage**

L'avant-bras $0$ (galiléen), le poignet $1$ et l'ensemble $2 = \{$ main $+$ couteau $\}$ sont trois solides
indéformables articulés au même point $O$ : $1$ est en liaison pivot d'axe $\left(O,\vec{z}_{0}\right)$ avec $0$ (angle de
flexion-extension $\alpha = (\vec{x}_{0},\vec{x}_{1})$, $\vec{z}_{0} = \vec{z}_{1}$), et $2$ est en liaison pivot d'axe $O,\vec{y}_{1}$ avec $1$ (angle de
déviation radio-ulnaire $\beta = (\vec{z}_{1},\vec{z}_{2})$, $\vec{y}_{1} = \vec{y}_{2}$). Les formules de changement de base utilisées partout
dans cette partie sont :

$\vec{z}_{1} = cos\beta \vec{z}_{2} - sin\beta \vec{x}_{2}, \vec{x}_{1} = sin\beta \vec{z}_{2} + cos\beta \vec{x}_{2}, \vec{y}_{1} = \vec{y}_{2}.$

$\vec{y}0 \vec{x}_{1}$
$\vec{y}_{1} \vec{x}2$

$\vec{x}1 \vec{z}_{2}$

$\alpha \beta$
$\vec{x}_{0} \vec{z}_{1}$
$\vec{z}_{0} = \vec{z}_{1} \vec{y}_{1} = \vec{y}_{2}$

**base** $0 \rightarrow 1$ **(flexion-extension) base** $1 \rightarrow 2$ **(déviation radio-ulnaire)**

**Figure 1** – Figures de changement de base de l'ensemble {avant-bras, poignet, main}.

**Question 1**

**Stratégie.** Le point $O$ appartient aux deux axes de pivot : c'est donc un point fixe du mouvement
de $2$ par rapport à $0$. Le moment cinétique en $O$ s'écrit alors simplement $\vec{\sigma}(O,2/0) = \mathbf{I}(O,2)\cdot\vec{\Omega}(2/0)$,
sans terme de transport.
**Rédaction.** La composition des vecteurs rotation donne

$\vec{\Omega}(2/0) = \vec{\Omega}(2/1) + \vec{\Omega}(1/0) = \dot{\beta} \vec{y}_{1} + \dot{\alpha}\vec{z}_{0}.$

Comme $\vec{z}_{0} = \vec{z}_{1} = cos\beta \vec{z}_{2} - sin\beta \vec{x}_{2}$ et $\vec{y}_{1} = \vec{y}_{2}$, on projette dans la base $2$ (celle dans laquelle la
matrice d'inertie est diagonale) :

$\vec{\Omega}(2/0) = -\dot{\alpha}sin\beta \vec{x}_{2} + \dot{\beta} \vec{y}_{2} + \dot{\alpha}cos\beta \vec{z}_{2}.$

Puisque $\vec{V} (O,2/0) = \vec{0}$ ( $O$ fixe dans $R_{0}$ et appartenant à $2$ au sens cinématique), le théorème du
transport ne fait apparaître aucun terme complémentaire :

$\left(A_{2} 0 0 \right) \left(-\dot{\alpha}sin\beta\right)$
$\vec{\sigma}(O,2/0) = \mathbf{I}(O,2)\vec{\Omega}(2/0) = \left( 0 B_{2} 0 \right) \left( \dot{\beta} \right)$
$0 0 C2 (_{\vec{x}2\vec{,y}2\vec{,z}2)} \dot{\alpha}cos\beta (_{\vec{x}2\vec{,y}2\vec{,z}2)}$

$\vec{\sigma}(O,2/0) = -A_{2} \dot{\alpha}sin\beta \vec{x}_{2} + B_{2} \dot{\beta} \vec{y}_{2} + C_{2} \dot{\alpha}cos\beta \vec{z}_{2}$

$\square$

**Commentaire du correcteur.** Trois pièges se cumulent ici. Premier : croire qu'il faut écrire
$\vec{\sigma}(O,2/0) = \mathbf{I}(O,2)\vec{\Omega}(2/0)+m_{2} O\vec{G}_{2}\wedge\vec{V} (O,2/0)$ et oublier de justifier que le second terme est nul —
la justification (le point $O$ est fixe dans le mouvement $2/0$ car les deux axes de pivot sont concourants
en $O$) doit être écrite, c'est elle qui est valorisée. Deuxième : appliquer la matrice d'inertie à $\vec{\Omega}$ exprimé
dans la base $0$ ou $1$ — la matrice n'est diagonale que dans $(\vec{x}_{2},\vec{y}_{2},\vec{z}_{2})$, il faut projeter $\vec{z}_{0}$ dans la
base $2$ avant de multiplier. Troisième : se tromper de signe dans $\vec{z}_{1} = cos\beta \vec{z}_{2} - sin\beta \vec{x}_{2}$. Le réflexe
sûr est de dessiner la figure de changement de base ci-dessus et de lire les projections dessus plutôt
que de réciter une formule.

**Question 2**

$\Bigl[ \Bigr]$
**Stratégie.** $O$ étant fixe dans $R_{0}$, $\vec{\delta}(O,2/0) = \frac{d\vec\sigma(O,2/0)}{dt} R$ . On dérive dans la base $2$ (base
$0$
mobile) puis on ajoute $\vec{\Omega}(2/0)\wedge\vec{\sigma}(O,2/0)$, et on ne projette que sur $\vec{y}_{2}$, seule composante demandée.
**Rédaction.** Comme $\vec{V} (O,2/0) = \vec{0}$, la formule générale $\vec{\delta}(O,2/0) = [d\vec{\sigma}/dt]_{R0} +m_{2}\vec{V} (O,2/0)\wedge$
$\vec{V} (G_{2},2/0)$ se réduit à $\vec{\delta}(O,2/0) = [d\vec{\sigma}(O,2/0)/dt]_{R0}$. La formule de dérivation en base mobile donne

$\bigl[ \bigr]$
$\vec{\delta}(O,2/0) = \frac{d\vec\sigma}{dt} + \vec{\Omega}(2/0) \wedge \vec{\sigma}(O,2/0).$

$R2$

Composante sur $\vec{y}_{2}$ du premier terme : $B_{2}\ddot{\beta}$. Pour le second, avec $\vec{\Omega} = (\omega_{x},\omega_{y},\omega_{z}) =$
$(-\dot{\alpha}sin\beta, \dot{\beta}, \dot{\alpha}cos\beta)$ et $\vec{\sigma} = (A_{2}\omega_{x}, B_{2}\omega_{y}, C_{2}\omega_{z})$ :

$(\vec{\Omega}\wedge\vec{\sigma})\cdot\vec{y}_{2} = \omega_{z} \sigma_{x}-\omega_{x} \sigma_{z} = \dot{\alpha}cos\beta (-A_{2}\dot{\alpha}sin\beta)-(-\dot{\alpha}sin\beta)(C_{2}\dot{\alpha}cos\beta) = (C_{2}-A_{2})\dot{\alpha}^{2} sin\beta cos\beta.$

D'où
$\vec{\delta}(O,2/0) \cdot \vec{y}_{2} = B_{2} \ddot{\beta} + (C_{2} - A_{2})\dot{\alpha}^{2} sin\beta cos\beta$

$\square$

**Commentaire du correcteur.** La question ne demande qu'une composante : calculer les trois
est une perte de temps pure, et l'énoncé prend soin de le préciser (« la projection sur $\vec{y}_{2}$ »). L'erreur
classique consiste à écrire $\vec{\delta} = \mathbf{I}(O,2)\vec{\dot{\Omega}}$, ce qui revient à oublier le terme gyroscopique $\vec{\Omega} \wedge \vec{\sigma}$ : il

est ici essentiel puisqu'il porte tout le couplage entre la flexion et la déviation. Noter la structure
du résultat : le terme $(C_{2} - A_{2})\dot{\alpha}^{2} sin\beta cos\beta$ s'annule si le solide est de révolution autour de $\vec{y}_{2}$
( $A_{2} = C_{2}$) ou si $\beta = 0$ — deux cas particuliers qu'il est judicieux de citer pour montrer que l'on
comprend son résultat.

**Question 3**

**Stratégie.** Deux torseurs à écrire au point $O$ : la résultante est inchangée, seul le moment se
transporte via $\vec{\mathcal{M}}(O) = \vec{\mathcal{M}}(P) + \vec{O}P \wedge \vec{R}$.
**Rédaction.** Force de coupe. $\vec{O}P = L_{3}\vec{x}_{2}-L_{4}\vec{z}_{2}$ et $\vec{R} = F_{c}\vec{x}_{2}$ ; le torseur est un glisseur ( $\vec{\mathcal{M}}(P) =$
$\vec{0}$) :

$\vec{\mathcal{M}}(O,F_{c} \rightarrow 2) = \vec{O}P \wedge F_{c}\vec{x}_{2} = (L_{3}\vec{x}_{2} - L_{4}\vec{z}_{2}) \wedge F_{c}\vec{x}_{2} = -L_{4}F_{c} (\vec{z}_{2} \wedge \vec{x}_{2}) = -L_{4}F_{c} \vec{y}_{2}.$

Pesanteur. $O\vec{G}_{2} = L_{1}\vec{x}_{2} - L_{2}\vec{z}_{2}$, $\vec{R} = -m_{2}g \vec{z}_{0}$ avec $\vec{z}_{0} = \vec{z}_{1} = cos\beta \vec{z}_{2} - sin\beta \vec{x}_{2}$ (valable quel que
soit $\alpha$, puisque $\alpha$ est une rotation autour de $\vec{z}_{0}$) :

$\vec{\mathcal{M}}(O,g \rightarrow 2) = (L_{1}\vec{x}_{2} - L_{2}\vec{z}_{2}) \wedge (-m_{2}g)(cos\beta \vec{z}_{2} - sin\beta \vec{x}_{2}) = m_{2}g (L_{1} cos\beta - L_{2} sin\beta)\vec{y}_{2}.$

$\Bigl\{ \Bigr\} \Bigl\{ \Bigr\}$
$F_{c} \vec{x}_{2} -m_{2}g \vec{z}_{0}$
$\mathcal{F}_{Fc\rightarrow2} = \mathcal{F}_{g\rightarrow2} =$
$-L_{4}F_{c} \vec{y}_{2} O m_{2}g(L_{1} cos\beta - L_{2} sin\beta)\vec{y}_{2} O$

$\square$

**Commentaire du correcteur.** Deux remarques discriminantes. (i) Le moment de la force de
coupe ne dépend pas de $L_{3}$ : la composante $L_{3}\vec{x}_{2}$ de $\vec{O}P$ est colinéaire à la force et son produit
vectoriel est nul. Écrire « $\vec{\mathcal{M}} = (L_{3}F_{c} - L_{4}F_{c})\vec{y}_{2}$ » est l'erreur la plus fréquente et se repère immé-
diatement. (ii) Il faut projeter $\vec{z}_{0}$ dans la base $2$ avant de faire le produit vectoriel, sinon on obtient
un moment mélangeant deux bases, inexploitable en Q4. Enfin le moment de la pesanteur possède
aussi des composantes sur $\vec{x}_{2}$ et $\vec{z}_{2}$ ? Non : le calcul ci-dessus montre qu'il est exactement porté par
$\vec{y}_{2}$, car $O\vec{G}_{2}$ et $\vec{z}_{0}$ sont tous deux dans le plan $(\vec{x}_{2},\vec{z}_{2})$. Le signaler prouve la maîtrise du calcul.

**Question 4**

**Stratégie.** Isoler $\{2\}$, appliquer le théorème du moment dynamique au point $O$ dans le référentiel
galiléen $R_{0}$, et projeter sur $\vec{y}_{1} = \vec{y}_{2}$ : cette projection élimine l'inconnue de liaison, la liaison pivot
d'axe $(O,\vec{y}_{1})$ étant supposée parfaite.
**Rédaction.** Bilan des actions extérieures sur $2$ : la liaison pivot $1 \rightarrow 2$, la force de coupe, la
pesanteur et le couple musculaire $\mathcal{F}_{C1\rightarrow2} = \{\vec{0}; C_{1}\vec{y}_{1}\}_{O}$. Le théorème du moment dynamique en $O$
projeté sur $\vec{y}_{2}$ s'écrit :

$\vec{\delta}(O,2/0) \cdot \vec{y}_{2} = \vec{\mathcal{M}}\{ (O,1\}\rightarrow\{ 2) \cdot \vec{y}\}_{1} + \vec{\mathcal{M}}(O,F_{c} \rightarrow 2) \cdot \vec{y}_{2} + \vec{\mathcal{M}}(O,g \rightarrow 2) \cdot \vec{y}_{2} + C_{1}.$

$=0$ **(pivot parfait d'axe** $(O\vec{,y}1))$

En reportant Q2 et Q3 :

$C_{1} = B_{2}\ddot{\beta} + (C_{2} - A_{2})\dot{\alpha}^{2} sin\beta cos\beta + L_{4}F_{c} - m_{2}g (L_{1} cos\beta - L_{2} sin\beta)$

$\square$

**Commentaire du correcteur.** La phrase « à l'aide du théorème de votre choix » est un test :
le théorème de l'énergie-puissance donnerait le résultat plus vite mais on isolerait mal les actions;
le PFD complet obligerait à écrire six équations dont cinq inutiles. Le bon choix est le moment
dynamique en $O$ projeté sur l'axe de la liaison, c'est-à-dire le théorème du moment dynamique
« scalaire » sur l'axe de rotation. Il faut absolument justifier l'annulation du moment de liaison
(hypothèse de liaison parfaite, explicitement à écrire) : sans cette phrase, l'équation est fausse. Bien
noter enfin le signe du terme de pesanteur : elle aide l'opérateur ici, ce qui est physiquement cohérent
(le poids de la main tend à rabattre le couteau dans le sens de la coupe).

**Question 5**

**Stratégie.** Cas quasi-statique : $\ddot{\beta} = 0$ et $\dot{\alpha} = 0$, il ne reste que les deux termes statiques.
Application numérique « de bon sens », sans calculatrice.
**Rédaction.** Avec $\alpha = 0$, $\beta = -\pi/18$ ( $cos\beta \approx 1$, $sin\beta \approx -0,17$), $L_{1} = 0,1$ m, $L_{2} = 0,05$ m,
$L_{4} = 0,2$ m, $m_{2} = 0,5$ kg, $F_{c} = 30$ N et $g \approx 9,81 \approx 10 m \cdot s^{-2}$ :

$C_{1} = L_{4}F_{c} - m_{2}g (L_{1} cos\beta - L_{2} sin\beta).$

$L_{4}F_{c} = 0,2 \times 30 = 6,0 N \cdot m, m_{2}g = 0,5 \times 9,81 \approx 4,9 N,$

$L_{1} cos\beta - L_{2} sin\beta \approx 0,100 + 0,05 \times 0,17 = 0,1085 m =\Rightarrow m g(\cdot\cdot\cdot) \approx 4,9 \times 0,109 \approx 0,53 N \cdot m.$
$\frac{2}{C_{1} \approx 6,0 - 0,5 \approx 5,5 N \cdot m}$

$\square$

**Commentaire du correcteur.** L'énoncé écrit « $\beta = -\pi/18$; $cos\beta \approx 1$ et $sin\beta \approx 0,17$ », ce
qui est une petite incohérence de signe ( $sin(-\pi/18) = -0,17$). Le candidat avisé traite les deux
lectures et constate qu'elles donnent $5,47$ N $\cdot$ m ou $5,55$ N $\cdot$ m : l'écart est de $1,5\%$, sans conséquence
sur la suite. Le dire vaut mieux que de choisir silencieusement. Second point : la contribution de
la pesanteur ( $0,5$ N $\cdot$ m) ne représente que $9\%$ du couple total; commenter cet ordre de grandeur
(« l'effort de coupe domine largement ») est exactement le type de recul attendu en SII. Troisième
point : le couple est demandé en valeur, avec son unité — un résultat non encadré et sans unité est
systématiquement dévalorisé, l'énoncé le rappelle en page de garde.

**Question 6**

**Stratégie.** Lire la Figure 5 à l'abscisse $\beta = -10^{\circ}$ (déviation radiale, donc côté négatif), appliquer
la règle des $20\%$ de l'INRS, et conclure par différence.
**Rédaction.** La Figure 5 donne, pour une déviation radiale de $10^{\circ}$ (abscisse $-10^{\circ}$), un couple
maximal développable
$C_{max} \approx 11,5 N \cdot m.$

La recommandation ergonomique de l'INRS limite l'effort quotidien à $20\%$ de la capacité maximale,
ce qui est précisément l'exigence **Id 1.1** (« l'effort maximal admissible se limite à 20% de la capacité
maximale d'effort de l'opérateur ») :

$C_{adm} = 0,20 \times 11,5 = 2,3 N \cdot m.$

Or l'opérateur doit fournir $C_{1} \approx 5,5$ N $\cdot$ m (Q5) $> C_{adm}$ : sans assistance, l'exigence n'est pas tenue,
ce qui justifie l'exosquelette. Le couple à fournir par l'orthèse est donc

$C_{exo} \geq C_{1} - C_{adm} \approx 5,5 - 2,3 \approx 3,2 N \cdot m$

$\square$

**Commentaire du correcteur.** Le piège est le signe de l'abscisse : la Figure 5 porte « déviation
radio $(-)$ / ulnaire $(+)$ », et $\beta = -\pi/18$ est bien une déviation radiale, donc $-10^{\circ}$ — c'est-à-dire
l'extrémité gauche de la courbe, là où la capacité est minimale ( $11,5$ au lieu de $14$ N $\cdot$ m au sommet).
Lire $+10^{\circ}$ donne $14$ N $\cdot$ m et un résultat faux de plus de $20\%$, avec en prime une conclusion faussement
rassurante. Deuxième piège : croire que l'exosquelette doit fournir la totalité de $C_{1}$ — non, il ne doit
fournir que le complément, l'opérateur conservant le droit (et même l'intérêt, pour la proprioception)
de fournir $2,3$ N $\cdot$ m. Une bonne copie termine en notant que $C_{exo} \approx 3,2$ N $\cdot$ m est le cahier des charges
de dimensionnement des muscles pneumatiques, ce qui fait le lien avec les parties B et C.
## Partie B — Étude de la configuration mécanique de l'exosquelette

**Question 7**

**Stratégie.** Deux chaînes ouvertes de deux pivots concourants : les torseurs cinématiques se
composent, et le point de réduction (respectivement $O$ et $O_{e}$) appartient aux deux axes, ce qui
annule la résultante cinématique.
**Rédaction.** Bras. $2/1$ pivot d'axe $(O,\vec{y}_{1})$ et $1/0$ pivot d'axe $(O,\vec{z}_{0})$ :

$\dot{\alpha}\vec{z}_{0} + \dot{\beta} \vec{y}_{1}$
$\Bigl\{ \Bigr\}$
$\mathcal{V}_{2/0} = \mathcal{V}_{2/1} + \mathcal{V}_{1/0} = .$
$\vec{0} O$

Orthèse. $5/4$ pivot d'axe $(O_{e},\vec{y}_{4})$ et $4/3$ pivot d'axe $(O_{e},\vec{z}_{3})$ :

$\dot{\gamma} \vec{z}_{3} + \dot{\delta} \vec{y}_{4}$
$\Bigl\{ \Bigr\}$
$\mathcal{V}_{5/3} = .$
$\vec{0} O_{e}$

$\Bigl\{ \Bigr\} \Bigl\{ \Bigr\}$
$\mathcal{V}_{2/0} = \dot{\alpha}\vec{z}_{0} + \dot{\beta}\vec{y}_{1} ; \vec{0} O \mathcal{V}_{5/3} = \dot{\gamma}\vec{z}_{3} + \dot{\delta}\vec{y}_{4} ; \vec{0} O$
$e$
$\square$

**Commentaire du correcteur.** Question de mise en place, sans difficulté, mais deux détails
font la différence : (i) indiquer explicitement le point de réduction du torseur (l'écrire en indice) —
un torseur sans point est un objet mal défini; (ii) justifier $\vec{V} (O,2/0) = \vec{0}$ par la concourance des axes
en $O$. Le rôle stratégique de la question est de faire apparaître la structure « rotule à doigt » (deux
rotations concourantes) des deux chaînes, structure identique de part et d'autre : c'est exactement
ce qui rendra possible, en Q8, la compatibilité cinématique.

**Question 8**

**Stratégie.** Sous l'hypothèse d'encastrement main/gant et avant-bras/brassard, le mouvement
$\{2,5\}/\{0,3\}$ doit être décrit à la fois par la chaîne du bras et par celle de l'orthèse. On cherche
les conditions géométriques (de réglage, indépendantes du temps) qui rendent ces deux descriptions
identiques.
**Rédaction.** $\mathcal{V}_{2/0}$ possède un point de moment nul, $O$, et son axe instantané passe par $O$ : le
mouvement est une rotation à point fixe $O$, engendrée par les deux directions $\vec{z}_{0}$ et $\vec{y}_{1}$. De même $\mathcal{V}_{5/3}$
décrit une rotation à point fixe $O_{e}$, engendrée par $\vec{z}_{3}$ et $\vec{y}_{4}$. Pour que les deux mouvements puissent
coïncider quel que soit l'instant, il faut et il suffit que :
— **Condition 1 — coïncidence des centres :** $O_{e} \equiv O$, c'est-à-dire que le point de concours des
axes de l'orthèse soit confondu avec le centre articulaire du poignet;
— **Condition 2 — colinéarité des premiers axes :** $\vec{z}_{3} \Vert \vec{z}_{0}$, c'est-à-dire que l'axe de flexionextension de l'orthèse soit celui du poignet.
Ces deux conditions suffisent : $\vec{y}_{4}$ étant orthogonal à $\vec{z}_{4} = \vec{z}_{3} \Vert \vec{z}_{0}$ et passant par $O$, il appartient
au même plan que $\vec{y}_{1}$, et le degré de liberté $\gamma$ de l'arc l'amène à coïncider avec $\vec{y}_{1}$ (c'est alors une
conséquence cinématique, non une condition géométrique).

$O_{e} \equiv O$ et $(O_{e},\vec{z}_{3})$ colinéaire à $(O,\vec{z}_{0})$

$\square$

**Commentaire du correcteur.** L'énoncé insiste : « géométrique(s) (et non cinématique(s)!!)
». Répondre « il faut $\dot{\gamma} = \dot{\alpha}$ et $\dot{\delta} = \dot{\beta}$ » est donc hors sujet : ce sont des conséquences du montage,
pas des conditions de réglage. La bonne réponse porte sur la position et l'orientation du brassard :
c'est ce que règle l'opérateur en enfilant l'orthèse. Le commentaire à ajouter — et qui prépare Q9
— est que ces conditions sont, en pratique, impossibles à satisfaire exactement : le centre articulaire
du poignet est un point virtuel, mobile, propre à chaque morphologie. C'est tout le problème de
l'exigence **Id 1.3.1**.

**Question 9**

**Stratégie.** Une seule boucle fermée, quatre pivots. On écrit la fermeture cinématique, on compte
le rang $r$ des équations obtenues, puis $m = N_{c} -r$ (mobilité) et $h = 6\gamma -r$ (degré d'hyperstatisme).
**Rédaction.** Le graphe de la Figure 7 comporte $4$ classes d'équivalence ( $\{0,3\}$, $1$, $\{2,5\}$, $4$) et
$4$ liaisons pivot : le nombre de boucles indépendantes est $\gamma = N_{L} - N_{S} + 1 = 4 - 4 + 1 = 1$,
d'où $E_{c} = 6\gamma = 6$ équations. Les inconnues cinématiques sont les quatre vitesses de rotation :
$N_{c} = 4 \times 1 = 4$.

Fermeture cinématique. Avec $R_{4} = R_{1}$ et $O = O_{e}$, donc $\vec{z}_{4} = \vec{z}_{3} = \vec{z}_{0}$ et $\vec{y}_{4} = \vec{y}_{1}$, l'égalité
$\mathcal{V}_{2/0} = \mathcal{V}_{5/3}$ (les deux torseurs décrivent le même mouvement) s'écrit, réduite en $O = O_{e}$ :

résultante : $(\dot{\alpha} - \dot{\gamma})\vec{z}_{0} + (\dot{\beta} - \dot{\delta})\vec{y}_{1} = \vec{0},$ moment : $\vec{0} = \vec{0}.$

La partie « moment » est identiquement vérifiée (tous les axes passent par le même point), elle
ne fournit aucune équation. La partie « résultante » fournit deux équations indépendantes ( $\dot{\gamma} = \dot{\alpha}$,
$\dot{\delta} = \dot{\beta}$); la composante sur $\vec{x}_{0}$ donne $0 = 0$. Donc $r = 2$, et

$m = N_{c} - r = 4 - 2 = 2, h = 6\gamma - r = 6 - 2 = 4$

$\square$

**Conséquences.** Le mécanisme possède $4$ inconnues statiques indéterminées : il est hyperstatique
de degré 4. Concrètement :
— le montage n'est possible sans contrainte que si les conditions géométriques de Q8 sont exactement
satisfaites — donc jamais, compte tenu des tolérances et surtout de la variabilité morphologique;
— tout défaut de réglage se traduit par des efforts internes (« contraintes de montage ») transmis au
poignet de l'opérateur : gêne, points de pression, à terme aggravation du TMS que l'on cherche
à prévenir;
— l'exigence **Id 1.3.1** (« le système doit s'adapter aux bras de différents opérateurs ») ne peut
donc pas être satisfaite avec ce modèle, ce qui motive la recherche d'un modèle isostatique en
B.2.2.
**Commentaire du correcteur.** L'erreur de méthode la plus coûteuse est d'appliquer mécaniquement $h = E_{c} - r_{max} = 6 - 4$ en supposant $r = N_{c}$ : le rang doit être calculé, c'est le cœur de la
question. Ici il vaut $2$ et non $4$, parce que la fermeture des moments est identiquement nulle. L'autre
erreur est de confondre $h$ (indétermination statique) et $m$ (mobilité cinématique) : les deux valent
respectivement $4$ et $2$, et l'on doit vérifier la cohérence de $m = 2$ avec le bon sens (le poignet a
bien deux degrés de liberté). Enfin la question demande « quelle(s) conséquence(s) » : une réponse
purement numérique, sans phrase d'interprétation, laisse la moitié des points.

**Question 10**

**Stratégie.** Deux liaisons ponctuelles en parallèle : on écrit le torseur cinématique compatible avec
chacune des deux conditions de non-pénétration, et l'on identifie la liaison normalisée correspondant
au torseur restant.
**Rédaction.** Soit $\mathcal{V}_{1/0} = \{p\vec{x}_{0} + q\vec{y}_{0} + r\vec{z}_{0} ; \vec{V} (A,1/0) = u\vec{x}_{0} + v\vec{y}_{0} + w\vec{z}_{0}\}_{A}$.

— Liaison ponctuelle en $A$ de normale $\vec{z}_{0}$ : $\vec{V} (A,1/0) \cdot \vec{z}_{0} = 0$, soit $w = 0$.
— Liaison ponctuelle en $B$ de normale $\vec{z}_{0}$, avec $\vec{A}B = L\vec{x}_{0}$ :

$\vec{V} (B,1/0) = \vec{V} (A,1/0)+\vec{B}A\wedge\vec{\Omega} = \vec{V} (A,1/0)-L\vec{x}_{0}\wedge(p\vec{x}_{0}+q\vec{y}_{0}+r\vec{z}_{0}) = u\vec{x}_{0}+(v+Lr)\vec{y}_{0}+(w-Lq)\vec{z}_{0},$

d'où $\vec{V} (B,1/0) \cdot \vec{z}_{0} = w - Lq = 0$, soit (avec $w = 0$ et $L /= 0$) $q = 0$.

Le torseur cinématique équivalent est donc

$e_{q} \left\{ p u \right\}$
$\mathcal{V}_{1/0} = 0 v ,$
$\left\{ r 0 \right\}_{A,(\vec{x}0\vec{,y}0\vec{,z}0)}$

soit $4$ degrés de liberté : deux translations dans le plan $(\vec{x}_{0},\vec{y}_{0})$, la rotation autour de la normale
$\vec{z}_{0}$ et la rotation autour de la direction $\vec{x}_{0}$ de la droite $(AB)$. Les deux mobilités supprimées sont la
translation suivant $\vec{z}_{0}$ et la rotation autour de $\vec{y}_{0}$.

$\mathcal{L}_{eq} =$ liaison cylindre-plan (linéaire rectiligne) de droite de contact $(A,\vec{x}_{0})$ et de normale $\vec{z}_{0}$

$\square$

**Commentaire du correcteur.** Le mot « rigoureusement » de l'énoncé signifie : ne pas répondre
par simple reconnaissance de forme. Deux démarches sont acceptées, la cinématique (ci-dessus) ou

la statique (somme des deux torseurs d'actions transmissibles, chacun un glisseur $Z\vec{z}_{0}$ appliqué en
$A$ ou $B$, donnant une résultante $Z\vec{z}_{0}$ et un moment $M\vec{y}_{0}$ : $2$ inconnues statiques, donc $6 - 2 = 4$
mobilités). La démarche cinématique est plus sûre car elle donne directement la nature et le repérage
de la liaison. Attention : le résultat n'est valable que si $L /= 0$ (les deux points sont distincts) —
le préciser est un signe de rigueur. Enfin, la réponse doit obligatoirement comporter les éléments
caractéristiques : « cylindre-plan » seul ne suffit pas, il faut donner la droite de contact et la normale.

**Question 11**

**Stratégie.** Deux schémas cinématiques normalisés : l'un avec les deux liaisons ponctuelles, l'autre
avec la liaison cylindre-plan équivalente. La normalisation impose de respecter les symboles (sphère
sur plan, cylindre sur plan) et le repérage géométrique.

**Rédaction.**

$L\vec{x}_{0}$
$\vec{z}_{0} 1 \vec{z}_{0}$ (normale) $1$

$A B 0$ droite de contact $(A,\vec{x}_{0}) 0$

(a) liaisons $\mathcal{L}_{A}$ et $\mathcal{L}_{B}$ en parallèle (b) liaison équivalente cylindre-plan

**Figure 2** – Schémas cinématiques de l'ensemble $\{1,2\}$ : liaisons ponctuelles (a) et liaison cylindreplan équivalente (b).

$\square$

**Commentaire du correcteur.** Le schéma cinématique est un langage normalisé, pas un dessin
d'imagination : la ponctuelle se représente par une sphère tangente à un plan, la cylindre-plan par un
cylindre couché tangent à un plan, et le trait de liaison au solide doit être clairement rattaché. Deux
fautes classiques : dessiner la cylindre-plan comme une sphère-plan agrandie (perte du caractère «
ligne de contact »), et oublier de repérer la normale $\vec{z}_{0}$ et la direction $\vec{x}_{0}$ de la droite de contact, sans
lesquelles le schéma ne définit pas la liaison. Rappelons enfin que la liaison est équivalente en termes
de mobilités, non de comportement local : la pression de contact, elle, est très différente (contact
linéique plutôt que ponctuel), ce qui est justement l'intérêt technologique du montage.

**Question 12**

**Stratégie.** Même méthode qu'en Q9, mais sur le graphe de la Figure 8 : une boucle, six liaisons.
Le « nombre de contraintes de montage » est le degré d'hyperstatisme $h$.
**Rédaction.** Décompte. $N_{S} = 6$ solides ( $0,1,2,3,4,5$), $N_{L} = 6$ liaisons ( $4$ pivots, $2$ cylindre-plan),
donc $\gamma = N_{L} -N_{S} +1 = 1$ boucle indépendante et $E_{c} = 6$. Le nombre d'inconnues cinématiques est

$N_{c} = \{4\}\times\{1\}+ 2\{ \}\times\{4\} = 12.$

**pivots cylindre-plan**

Fermeture cinématique. On écrit $\mathcal{V}_{2/0}$ par les deux chaînes :

$\dot{\alpha}\{\vec{z}_{1} \}+\{\dot{\beta}\vec{y}\}_{1} = \bigl(\{a\vec{y}_{3}\}+\{ b\vec{z}_{1}\bigr)\}+\dot{\gamma}\vec{z}_{1} + \dot{\delta}\vec{y}_{1} + \{\bigl(c^{\prime}\vec{z}_{5} \}+\{d^{\prime}\vec{y}_{1}\bigr)\}.$

**chaîne** $0$**-** $1$**-** $2 \mathcal{L}_{0/3} \mathcal{L}_{5/2}$

Rang de la partie « rotation ». Les directions disponibles sont $\vec{z}_{1}$, $\vec{y}_{1}$, $\vec{y}_{3}$ et $\vec{z}_{5}$. En configuration
générique, $\vec{y}_{1}$ et $\vec{y}_{3}$ sont deux directions distinctes du plan orthogonal à $\vec{z}_{1}$ (le brassard est libre en

rotation autour de $\vec{z}_{1}$) : elles engendrent ce plan à elles seules, et avec $\vec{z}_{1}$ on engendre tout l'espace.
Le rang de la partie rotation vaut donc $3$.
Rang de la partie « translation ». Les glissements des deux cylindre-plan engendrent respectivement le plan orthogonal à $\vec{z}_{1}$ (liaison $0/3$) et le plan orthogonal à $\vec{y}_{1}$ (liaison $5/2$); ces deux plans
étant distincts, leur somme est $\mathbb{R}^{3}$ : les trois équations de fermeture en translation sont toujours
solubles, leur rang vaut $3$.
Au total $r = 3 + 3 = 6$, d'où

$m = N_{c} - r = 12 - 6 = 6, h = 6\gamma - r = 6 - 6 = 0$

$\square$

**Interprétation et exigences.** Le mécanisme est isostatique : il n'y a **aucune contrainte de**
**montage**. Les $6$ mobilités se répartissent en :
— $m_{u} = 2$ mobilités utiles : la flexion-extension $\alpha$ et la déviation radio-ulnaire $\beta$ de la main, que
l'orthèse suit sans les contrarier;
— $m_{i} = 4$ mobilités internes de réglage : glissements/rotations du brassard sur l'avant-bras et du
gant sur la main, qui absorbent les écarts de morphologie et de mise en place.
En conséquence : **Id 1.3.1** (« s'adapter aux bras de différents opérateurs ») est **validée**, puisque
le montage est possible sans effort quelle que soit la géométrie; **Id 1.3.2** (« mécanisme compatible
avec les mouvements de l'opérateur ») est **validée** également, puisque les deux mobilités utiles du
poignet sont conservées.
**Commentaire du correcteur.** Deux mots pièges. « En justifiant la démarche » : le décompte
$N_{c}$, $\gamma$, $E_{c}$ et surtout le calcul du rang doivent apparaître; donner « $h = 0$ » sans démonstration ne
vaut rien. « Contraintes de montage » : il s'agit bien de $h$, pas de $m$ — la confusion est fréquente
et sanctionnée. Le point délicat, et discriminant, est la justification du rang de la partie rotation : il
faut voir que $\vec{y}_{3} /= \vec{y}_{1}$ en position générique. Dans le cas dégénéré où le brassard serait parfaitement
aligné ( $\vec{y}_{3} = \vec{y}_{1}$), le rang tomberait à $5$ et l'on retrouverait $h = 1$ : le signaler est un vrai plus, car
cela montre qu'on a compris que l'isostatisme dépend de la configuration. Enfin, il faut absolument
conclure sur les deux exigences : la question le demande explicitement.

**Question 13**

**Stratégie.** Écrire $A_{1}\vec B_{1}$ par la relation de Chasles dans la base $0$, avec $\beta = 0$ donc $\vec{x}_{2} = \vec{x}_{1}$ et
$\vec{y}_{2} = \vec{y}_{1}$, puis calculer la norme.
**Rédaction.** Avec $O\vec{O}_{b} = -L_{b}\vec{x}_{0}$, $O_{b}\vec A_{1} = -R_{v}\vec{y}_{0}$, $O\vec{O}_{g} = L_{g}\vec{x}_{1}$ et $O_{g}\vec B_{1} = -R_{v}\vec{y}_{1}$ :

$A_{1}\vec B_{1} = A_{1}\vec O_{b} + O\vec_{b}O + O\vec{O}_{g} + O_{g}\vec B_{1} = R_{v}\vec{y}_{0} + L_{b}\vec{x}_{0} + L_{g}\vec{x}_{1} - R_{v}\vec{y}_{1}.$

En projetant $\vec{x}_{1} = cos\alpha\vec{x}_{0} + sin\alpha\vec{y}_{0}$ et $\vec{y}_{1} = -sin\alpha\vec{x}_{0} + cos\alpha\vec{y}_{0}$ :

$A_{1}\vec B_{1} = \bigl(L_{b} + L_{g} cos\alpha + R_{v} sin\alpha\bigr)\vec{x}_{0} + \bigl(R_{v}(1 - cos\alpha) + L_{g} sin\alpha\bigr)\vec{y}_{0}.$

En développant la norme au carré et en utilisant $cos^{2} +sin^{2} = 1$, tous les termes croisés en $sin\alpha cos\alpha$
se simplifient :

$\sqrt{L^{2} + L^{2} + 2R^{2}\bigl(1 - cos\alpha\bigr) + 2R L sin\alpha + 2L \bigl(L cos\alpha + R sin\alpha\bigr)}$
$\lambda_{1} = b g v v g b g v$

$\square$
$\sqrt{L^{2} + L^{2} + 2L L_{g}}$
**Vérification.** Pour $\alpha = 0$ : $\lambda_{1} = b g b = L_{b} +L_{g}$, ce qui est bien la distance entre
$A_{1}$ et $B_{1}$ tous deux à l'ordonnée $-R_{v}$ — le muscle est alors rectiligne et aligné sur $\vec{x}_{0}$.

**Commentaire du correcteur.** Le calcul est purement mécanique, mais long : la seule manière
de ne pas se tromper est de tout projeter dans une base unique (ici la base $0$) avant d'élever au carré.
Deux garde-fous s'imposent et rapportent des points : le contrôle d'homogénéité (tous les termes sous
la racine sont des longueurs au carré) et le contrôle en $\alpha = 0$ ci-dessus. On remarquera enfin que $\lambda_{1}^{2}$
a exactement la même structure que (B.1) : c'est normal, les deux expressions décrivent la même
géométrie vue dans deux plans orthogonaux. Le signaler évite de recalculer inutilement en Q14.

**Question 14**

**Stratégie.** « Par un raisonnement simple » : ne pas refaire le calcul, mais exploiter la symétrie
du paramétrage entre les muscles $2$ et $4$.
**Rédaction.** Les points d'ancrage vérifient $O_{b}\vec A_{2} = R_{v}\vec{z}_{0}$, $O_{g}\vec B_{2} = R_{v}\vec{z}_{2}$ et $O_{b}\vec A_{4} = -R_{v}\vec{z}_{0}$,
$O_{g}\vec B_{4} = -R_{v}\vec{z}_{2}$. Le muscle $4$ se déduit donc du muscle $2$ par le changement $R_{v} \rightarrow -R_{v}$ (les points
$O$, $O_{b}$, $O$ et les longueurs $L$ , $L$ étant inchangés). Il suffit d'appliquer cette substitution à (B.1) :
$\frac{g b g}{\lambda^{2} = 2R^{2} + L^{2} + L^{2} - 2R \bigl(L sin\beta + R cos\beta\bigr) + 2L \bigl(L cos\beta - R sin\beta\bigr)cos\alpha}$

$4 v b g v g v b g v$
$\square$

Formulation équivalente, plus parlante : $\lambda_{4}(\alpha,\beta) = \lambda_{2}(\alpha,-\beta)$. Les muscles $2$ et $4$ sont antagonistes : quand l'un s'allonge, l'autre se raccourcit de la même quantité, à $\beta \mapsto -\beta$ près.

**Commentaire du correcteur.** Le mot « simple » est un indice explicite : refaire le calcul
complet de Chasles n'est pas faux mais coûte dix minutes et prouve que l'on n'a pas vu la structure
du problème. La substitution $R_{v} \rightarrow -R_{v}$ (ou, ce qui revient au même, la symétrie par rapport au
plan $(\vec{x},\vec{y})$ qui change $\beta$ en $-\beta$) doit être justifiée en une phrase : on n'écrit pas « par symétrie »
sans dire de quelle symétrie il s'agit. La relation $\lambda_{4}(\alpha,\beta) = \lambda_{2}(\alpha,-\beta)$ sera réutilisée en Q18 pour
discuter le débattement réellement atteignable par la paire.

**Question 15**

**Stratégie.** Un maximum de $\lambda_{2}$ (fonction dérivable) est un zéro de sa dérivée. La remarque de
l'énoncé permet de dériver $\lambda_{2}^{2}$, bien plus simple que $\lambda_{2}$.

**Rédaction.** On se place à $\alpha = 0$ ( $cos\alpha = 1$). En dérivant (B.1) par rapport à $\beta$ :
$2$
$\frac{d(\lambda_{2})}{d\beta} = 2R_{v}\bigl(L_{g} cos\beta + R_{v} sin\beta\bigr) + 2L_{b}\bigl(R_{v} cos\beta - L_{g} sin\beta\bigr).$

En divisant par $2$ et en regroupant, on pose

$\bigl( \bigr) \bigl( 2 \bigr)$
$\frac{f(\beta) = R_{v} L_{b} + L_{g} cos\beta + R_{v} - L_{b}L_{g} sin\beta}{zéro \beta^{\ast} de f. Pour Newton on aura besoin de}$

et $\lambda_{2-max}$ est atteinte au
$f^{\prime}(\beta) = -R_{v}(L_{b} + L_{g})sin\beta + \bigl(R_{v}^{2} - L_{b}L_{g}\bigr)cos\beta.$

Contrôle analytique : $f(\beta) = 0 \Leftarrow\Rightarrow tan\beta^{\ast} = \frac{R_{v}(L_{b} + L_{g})}{L_{b}L_{g} - R^{2}}$. Avec $R_{v} = 30$, $L_{g} = 100$, $L_{b} = 193$

$\ast \ast \circ v$
(mm) : $tan\beta = \frac{30\times293}{19300-900} = \frac{8790}{18400} \approx 0,478$, soit $\beta \approx 25,5$ , ce qui est bien l'abscisse du maximum
de la courbe $\alpha = 0^{\circ}$ de la Figure 12. $\square$

**Commentaire du correcteur.** La remarque de l'énoncé (« si $\lambda_{2} > 0$ alors $\lambda_{2-max}^{2} = max(\lambda_{2}^{2})$
») n'est pas décorative : c'est elle qui autorise à travailler sur $\lambda_{2}^{2}$ et à éviter de dériver une racine
carrée. Le piège serait de proposer $f = \lambda_{2}^{2} - \lambda_{2-max}^{2}$, ce qui n'a pas de sens (on cherche justement
$\lambda_{2-max}$). Autre piège : oublier de fixer $\alpha = 0$, alors que la question l'impose (« lorsque $\alpha = 0^{\circ}$ »).
Enfin, remarquer que $f$ est de la forme $P cos\beta +Qsin\beta$, donc analytiquement résoluble, est un plus
considérable : cela permet en Q18 de valider la lecture graphique, et prouve que l'on garde un regard
critique sur la méthode numérique proposée.

**Question 16**

**Stratégie.** Rappeler la construction de la tangente (relation de récurrence de Newton), puis
l'écrire en Python avec le critère d'arrêt imposé par l'énoncé, portant sur $\vert f(\beta)\vert$.

**Rédaction.** La méthode de Newton consiste à remplacer, à chaque itération, la courbe par sa
tangente au point courant et à prendre pour nouvel itéré l'intersection de cette tangente avec l'axe
des abscisses :
$\beta_{n+1} = \beta_{n} - \frac{f(\beta_{n})}{f^{\prime}(\beta_{n})}$
```
def newton(f, fp, beta_0, eps=10**-8):
"""Zero de f par la methode de Newton.
f : fonction dont on cherche le zero
fp : fonction derivee de f
beta_0 : premier candidat
eps : tolerance sur |f(beta)| (critere d'arret)
"""
beta = beta_0
n = 0
while abs(f(beta)) > eps and n < 100: # garde-fou : 100 iterations au plus
beta = beta - f(beta) / fp(beta)
n = n + 1
return beta
```
$\square$

Utilisation pour le problème posé (longueurs en mètres) :
```
from math import cos, sin, atan, sqrt, degrees
```
```
Rv, Lg, Lb = 0.030, 0.100, 0.193
```
`def f(b):`
```
return Rv*(Lb + Lg)*cos(b) + (Rv**2 - Lb*Lg)*sin(b)
```
`def fp(b):`
```
return -Rv*(Lb + Lg)*sin(b) + (Rv**2 - Lb*Lg)*cos(b)
```
`def lambda2_carre(b, a=0.0):`
```
return (2*Rv**2 + Lb**2 + Lg**2
+ 2*Rv*(Lg*sin(b) - Rv*cos(b))
+ 2*Lb*(Lg*cos(b) + Rv*sin(b))*cos(a))
```
```
beta_max = newton(f, fp, 0.4) # 0,4 rad = 23 deg environ
print(degrees(beta_max)) # -> 25.5 degres
print(sqrt(lambda2_carre(beta_max))) # -> 0.2997 m, soit 30,0 cm
```
**Commentaire du correcteur.** Trois points sont regardés de près. (i) La signature imposée
doit être respectée à la lettre, y compris la valeur par défaut `eps=10**-8` : la modifier (ou omettre
le paramètre) est une faute de lecture d'énoncé. (ii) Le critère d'arrêt demandé porte sur $\vert f(\beta)\vert$, pas
sur $\vert\beta_{n+1}-\beta_{n}\vert$ : les deux sont légitimes en général, mais l'énoncé tranche. (iii) La boucle `while` sans
garde-fou peut ne jamais terminer si $f^{\prime}(\beta_{n}) \rightarrow 0$; ajouter un compteur d'itérations et le commenter
montre la maturité algorithmique attendue au programme d'informatique de PT. Une division par
zéro possible en $f^{\prime}(\beta_{n}) = 0$ mérite également d'être signalée à l'oral de la copie.

**Question 17**

**Stratégie.** Lire directement la structure de (B.1) : $\alpha$ n'y intervient que par $cos\alpha$, dans un unique
terme.
**Rédaction.** L'équation (B.1) s'écrit

$\lambda_{2}^{2}(\alpha,\beta) = \{2R_{v}^{2} + L_{b}^{2} + L_{g}^{2} + 2R\}_{v}\{\bigl(L_{g} sin\beta - R_{v} cos\beta\bigr)\}+\{2L_{b}\bigl(L_{g} cos\}\beta\{+ R_{v} sin\beta\bigr)\}cos\alpha.$

$g(\beta),$ **indépendant de** $\alpha h(\beta)$

— **Superposition des courbes.** $cos$ est une fonction paire : $cos(-\alpha) = cos(\alpha)$, donc $\lambda_{2}(-\alpha,\beta) =$
$\lambda_{2}(\alpha,\beta)$ pour tout $\beta$. Les courbes tracées pour $\alpha$ et $-\alpha$ sont donc rigoureusement confondues,
ce qu'on observe sur la Figure 12 où les couples $(\pm10^{\circ}),(\pm20^{\circ}),...$ se superposent deux à deux.
— **Maximum en** $\alpha = 0$**.** Sur la plage utile, $h(\beta) = 2L_{b}(L_{g} cos\beta + R_{v} sin\beta) > 0$ (avec $L_{b} = 193$,
$L_{g} = 100$, $R_{v} = 30$ mm, $h > 0$ dès que $tan\beta > -L_{g}/R_{v} = -3,33$, soit $\beta > -73^{\circ}$). $\lambda_{2}^{2}$ est donc
une fonction croissante de $cos\alpha$; comme $cos\alpha \leq 1$ avec égalité en $\alpha = 0$, le maximum de $\lambda_{2}$ est
atteint pour $\alpha = 0^{\circ}$.

$\lambda_{2}(-\alpha,\beta) = \lambda_{2}(\alpha,\beta)$ et $m_{\alpha}ax\lambda_{2}(\alpha,\beta) = \lambda_{2}(0,\beta)$ car $h(\beta) > 0$

$\square$

**Commentaire du correcteur.** La justification doit être algébrique, pas descriptive : dire « on
voit sur la figure que les courbes se superposent » ne répond pas à la question, qui demande de
justifier « à partir de (B.1) ». Le point que peu de copies pensent à vérifier est le signe de $h(\beta)$ : c'est
lui qui garantit que le maximum est en $\alpha = 0$ et non en $\alpha = 180^{\circ}$. Enfin, on note ici l'incohérence
de légende signalée en introduction : la Figure 12 appelle $\beta$ l'angle de flexion-extension, alors que
l'annexe C et la question Q18 attribuent ce rôle à $\alpha$. Le candidat doit le signaler et poursuivre avec
la convention de l'annexe C, la seule compatible avec (B.1).

**Question 18**

**Stratégie.** Lire $\lambda_{2-max}$ sur la courbe $\alpha = 0^{\circ}$, appliquer les $20\%$ de contraction maximale du
catalogue (taille 5), puis revenir à $\beta$ par lecture graphique. Conclure sur les deux sous-exigences de
**Id 1.2.3**.
**Rédaction.** Sur la Figure 12, la courbe $\alpha = 0^{\circ}$ (trait plein) culmine à

$\lambda_{2-max} \approx 30 cm$ pour $\beta \approx 25^{\circ},$

en accord avec le calcul de Q15 ( $\beta^{\ast} = 25,5^{\circ}$, $\lambda_{2} = 29,97$ cm). Le muscle étant monté à sa longueur
maximale, on prend $\lambda_{0} = \lambda_{2-max} = 30$ cm comme longueur nominale. Le Tableau 3 (DMSP taille
$5$) donne une **contraction maximale admissible de** $20\%$ **de la longueur nominale**, soit une
longueur minimale
$\lambda_{2-min} = 0,80 \times 30 = 24 cm.$
La lecture de la courbe $\alpha = 0^{\circ}$ à l'ordonnée $24$ cm donne deux intersections :

$\beta \in [-52^{\circ} ; +103^{\circ}]$ pour le muscle 2 seul

(le calcul exact confirme : $17580sin\beta + 36800cos\beta = 8551$ donne $\beta = -52,4^{\circ}$ et $\beta = +103,4^{\circ}$).

Prise en compte de l'antagoniste. D'après Q14, $\lambda_{4}(\beta) = \lambda_{2}(-\beta)$ : le muscle $4$ impose symétriquement $\beta \in [-103^{\circ};+52^{\circ}]$. La paire de muscles limite donc effectivement le débattement à

$\beta \in [-52^{\circ} ; +52^{\circ}]$

$\square$

**Validation des exigences.**

— **Id 1.2.3.1** — « débattement angulaire minimal d'au moins $45^{\circ}$ dans les $4$ directions » : $52^{\circ} >$
$45^{\circ}$ de part et d'autre $\Rightarrow$ **satisfaite**.
— **Id 1.2.3.2** — « débattement maximal atteignable $\leq 60^{\circ}$ dans les $4$ directions » : avec la
paire antagoniste, $52^{\circ} < 60^{\circ} \Rightarrow$ **satisfaite**. En revanche, si l'on ne considérait que le muscle
$2$, le débattement atteindrait $103^{\circ}$ du côté ulnaire, très au-delà de la limite anatomique : c'est
précisément le montage antagoniste qui assure la butée douce et donc la sécurité de l'opérateur.
**Commentaire du correcteur.** La question enchaîne trois lectures, chacune source d'erreur.
(i) La contraction maximale : le Tableau 3 donne $20\%$ pour la taille $5$ et $25\%$ pour les autres —
prendre $25\%$ est l'erreur la plus fréquente et fausse tout le reste. (ii) La contraction se rapporte à la
longueur nominale, ici $\lambda_{2-max}$ : appliquer les $20\%$ à une autre référence donne une plage aberrante.
(iii) La conclusion sur **Id 1.2.3.2** demande un raisonnement, pas une lecture : sans l'argument
de l'antagoniste, on conclut à tort que l'exigence n'est pas satisfaite. Une copie complète discute
explicitement les deux cas, comme ci-dessus.
## Partie C — Étude de l'actionnement mécanique d'une articulation

**Question 19**

**Stratégie.** Analyse dimensionnelle de (C.2) : $F_{c} = P (F_{c0} - K \delta\lambda)$, avec $[F_{c}] = N$, $[P] = Pa =$
$N \cdot m^{-2}$, $[\delta\lambda] = m$.

**Rédaction.** L'homogénéité impose $[P F_{c0}] = N$, donc

$[F_{c0}] = \frac{N}{N \cdot m^{-2}} = m^{2},$

et $[K \delta\lambda] = [F_{c0}] = m^{2}$, donc
$[K] = \frac{m^{2}}{m} = m.$

$F_{c0}$ en $m^{2} ($ soit $N \cdot Pa^{-1}), K$ en $m ($ soit $N \cdot Pa^{-1} \cdot m^{-1})$

$\square$

**Commentaire du correcteur.** Question à un point, gratuite, mais où l'on perd bêtement : la
dénomination trompeuse « force isométrique maximale unitaire » pour $F_{c0}$ et « raideur apparente
» pour $K$ pousse à répondre « N » et « N $\cdot m^{-1}$ ». Il faut résister aux noms et faire l'analyse
dimensionnelle à partir de l'équation. Le double affichage ( $m^{2}$ et $N \cdot Pa^{-1}$) est apprécié car il éclaire
le sens physique : $F_{c0}$ est une section efficace (le muscle se comporte comme un vérin de section $F_{c0}$)
et $K$ une longueur caractéristique de perte de section par unité de contraction.

**Question 20**

**Stratégie.** $F_{c}$ est affine décroissante en $\delta\lambda$ à $P$ constante : une droite d'ordonnée à l'origine
$P F_{c0}$ et de pente $-P K$, coupant l'axe en $\delta\lambda = F_{c0}/K$.

**Rédaction.**

$P1Fc0 P_{1} > P_{2}$

)
N( $P_{2}F_{c0}$ pente $-P_{1}K$
$c$
$F$

pente $-P_{2}K$

$\frac{F_{c0}}{K}$

$\delta\lambda$ (m)

**Figure 3** – Caractéristique force-contraction linéarisée d'un muscle de McKibben, à pression
constante. L'ordonnée à l'origine $P F_{c0}$ et la pente $-P K$ sont toutes deux proportionnelles à $P$ ;
l'abscisse d'annulation $F_{c0}/K$ n'en dépend pas.

$\square$

**Commentaire du correcteur.** La question demande de « mettre en évidence les paramètres $P$,
$K$ et $F_{c0}$ » : un simple segment décroissant, sans annotation, ne répond pas. Il faut trois informations
lisibles : l'ordonnée à l'origine $P F_{c0}$, la pente $-P K$ et l'abscisse d'annulation $F_{c0}/K$. Tracer deux
droites pour deux pressions est un plus décisif : on voit alors que $P$ agit comme un facteur d'échelle
global, et que la contraction maximale « à vide » ( $F_{c} = 0$) est indépendante de la pression — propriété
caractéristique du muscle de McKibben, cohérente avec le faisceau de courbes convergentes de la
Figure 36.

**Question 21**

**Stratégie.** Compléter le script : convertir $2$ bar en pascals, définir la fonction théorique $F_{c}(\delta\lambda,P)$,
construire un échantillonnage de contractions et superposer les deux courbes.

**Rédaction.**

`import numpy as np`
```
import matplotlib.pyplot as plt
```
```
data = np.genfromtxt('donnees.txt', dtype=float, delimiter=' ')
```
```
plt.plot(data[0, :], data[1, :], label='Experimentale')
plt.xlabel('Contraction du muscle (m)')
plt.ylabel('Force (N)')
```
```
F_c0, K = 1, 1 ## Valeurs arbitraires
## Pression (Pa) lors de l'experience : 2 bar = 2e5 Pa
P_exp = 2 * 10**5
```
`def F_c(x, P):`
```
"""Force theorique linearisee : F = P.(F_c0 - K.x)"""
return P * (F_c0 - K * x)
```
```
## echantillonnage sur la meme plage de contraction que l'essai
x_min = np.min(data[0, :])
```

`x_max = np.max(data[0, :])`
```
contraction = np.linspace(x_min, x_max, 200)
```
```
plt.plot(contraction, F_c(contraction, P_exp), label='Theorique')
plt.legend()
plt.show()
```
$\square$

**Commentaire du correcteur.** Trois fautes usuelles. (i) Oublier la conversion $1 bar = 10^{5} Pa$ :
avec `P_exp = 2`, la courbe théorique est invisible, écrasée sur l'axe. (ii) Tracer la courbe théorique
sur `np.linspace(0,1,...)` sans rapport avec la plage expérimentale : la comparaison demandée
devient impossible. (iii) Écrire une boucle `for` pour évaluer $F_{c}$ point par point : c'est correct mais
non idiomatique — `numpy` vectorise, et la fonction écrite ci-dessus accepte directement un tableau.
Enfin, l'énoncé annonce « première colonne la force, deuxième la contraction », alors que le code
fourni trace `data[0,:]` en abscisse avec le label « Contraction » : on suit le code, qui fait foi, et l'on
peut signaler l'ambiguïté en une ligne de commentaire.

**Question 22**

**Stratégie.** À l'état initial les deux muscles sont contractés de $\delta\lambda_{0}$. La rotation $\theta$ contracte l'un de
$R\theta$ et détend l'autre d'autant : la course angulaire est limitée par la contraction résiduelle disponible.
**Rédaction.** La contraction maximale théorique vaut $20\%$, soit $\delta\lambda_{max} = 0,20\lambda_{0}$, et l'état initial
est à la moitié :
$\delta\lambda_{0} = \frac{1}{2} \delta\lambda_{max} = 0,10\lambda_{0}.$

Sous l'effet de $\delta P$, les contractions deviennent $\delta\lambda_{2} = \delta\lambda_{0} + R\theta$ et $\delta\lambda_{1} = \delta\lambda_{0} - R\theta$. Les deux butées
( $\delta\lambda_{2} \leq 0,20\lambda_{0}$ et $\delta\lambda_{1} \geq 0$) donnent la même condition :

$R\theta_{max} \leq 0,10\lambda_{0} =\Rightarrow \theta_{max} = \frac{0,10\lambda_{0}}{R}.$

L'exigence `Id 1.2.3.1` impose $\theta_{max} \geq 45^{\circ} \approx 0,75$ rad, d'où

$R \leq \frac{0,10\lambda_{0}}{\theta_{max}} = \frac{0,10 \times 0,30}{0,75} = 0,040 m = 40 mm$

$\square$

**Pourquoi** $R /= R_{v}$ **?** $R_{v} = 30$ mm est la distance géométrique d'ancrage des muscles sur le gant;
$R$ est le rayon d'une poulie équivalente d'un modèle simplifié où l'on suppose que la variation de
longueur du muscle vaut exactement $R\theta$ — hypothèse de linéarité. Or la loi entrée-sortie réelle (B.1)
n'est pas linéaire : le bras de levier $d\lambda_{2}/d\beta$ varie avec $\beta$ (il vaut exactement $R_{v}$ en $\beta = 0$, puis
décroît et s'annule en $\beta^{\ast} = 25,5^{\circ}$). $R = 40$ mm est donc une borne majorante du rayon équivalent,
obtenue en linéarisant sur toute la plage, tandis que $R_{v} = 30$ mm est la valeur locale en position
neutre. Avec $R = R_{v} = 30$ mm on obtiendrait $\theta_{max} = 0,10\times0,30/0,030 = 1,0$ rad $\approx 57^{\circ}$, valeur bien
comprise entre les bornes $45^{\circ}$ et $60^{\circ}$ des exigences `Id 1.2.3.1` et `Id 1.2.3.2` : le choix constructif
est cohérent.
**Commentaire du correcteur.** Piège numéro un : oublier le facteur $\frac{1}{2}$ (« contractés à la moitié
de leur contraction maximale ») et écrire $R\theta_{max} \leq 0,20\lambda_{0}$, ce qui double le résultat. Piège numéro
deux : le sens de l'inégalité — une amplitude au moins égale à $45^{\circ}$ impose un rayon au plus égal
à $40$ mm; répondre « $R = 40$ mm » sans l'inégalité perd la moitié du raisonnement. Piège numéro
trois : la justification demandée est physique, non calculatoire; il faut opposer « rayon d'un modèle
équivalent linéarisé » et « distance réelle d'ancrage ».

**Question 23**

**Stratégie.** Les deux muscles tirent sur la poulie de rayon $R$, de part et d'autre : leurs moments
s'opposent.
**Rédaction.** Chaque muscle exerce sur la poulie une force tangente de norme $F_{toti}$ à la distance
$R$ de l'axe. Les deux brins étant diamétralement opposés et les muscles ne pouvant que tirer, les
deux moments sont de signes contraires :

$C_{mp} = R\bigl(F_{tot2} - F_{tot1}\bigr)$

avec la convention de la Figure 15 : $\theta > 0$ correspond à une contraction supplémentaire du muscle
$2$ (alimenté à $P_{0} + \delta P$) et à une détente du muscle $1$ (alimenté à $P_{0} - \delta P$), soit $\delta\lambda_{2} = \delta\lambda_{0} + R\theta$ et
$\delta\lambda_{1} = \delta\lambda_{0} - R\theta$. $\square$

$\theta$

Muscle 1 : $P0 - \delta P R$ Muscle 2 : $P0 + \delta P$

$F_{tot1} F_{tot2}$

$C_{mp} = R(F_{tot2} - F_{tot1})$, $J$ inertie de la poulie

**Figure 4** – Articulation actionnée par une paire de muscles antagonistes montés sur poulie.

**Commentaire du correcteur.** Le signe est la seule difficulté, et il n'est pas arbitraire : il
doit être cohérent avec les conventions de la Figure 15 et conduire au résultat imposé (C.4) en
Q25. La stratégie gagnante consiste à poser le signe, poursuivre le calcul jusqu'à (C.4), et si l'on
tombe sur le signe opposé, revenir corriger la convention en l'expliquant. Ne jamais « forcer » le
résultat en changeant un signe en cours de route sans le dire : le correcteur le voit toujours. Une
phrase rappelant que les muscles sont unidirectionnels (ils ne poussent pas) justifie physiquement le
montage antagoniste et est valorisée.

**Question 24**

**Stratégie.** Théorème du moment dynamique appliqué à la poulie autour de son axe de rotation,
dans le référentiel galiléen lié à l'avant-bras.
**Rédaction.** On isole la poulie (moment d'inertie $J$ autour de son axe fixe), soumise à : le couple
moteur $C_{mp}$ des muscles, la liaison pivot supposée parfaite (moment nul sur l'axe) et la pesanteur
(négligée par hypothèse). Le théorème du moment dynamique projeté sur l'axe donne

$J \frac{d^{2}\theta}{dt^{2}} = C_{mp} = R\bigl(F_{tot2} - F_{tot1}\bigr)$

$\square$

**Commentaire du correcteur.** Question courte mais qui exige les trois éléments d'une mise
en équation propre : système isolé (la poulie), référentiel (celui lié à l'avant-bras, supposé galiléen
— l'énoncé le précise, il faut le reprendre), bilan des actions avec justification des termes négligés.
Écrire directement « $J\ddot{\theta} = C_{mp}$ » sans ces trois éléments est une réponse de niveau lycée : en SII de
PT, c'est la rigueur du protocole qui est notée autant que l'équation.

**Question 25**

**Stratégie.** Injecter (C.3) dans le résultat de Q24, avec $\delta\lambda_{1,2} = \delta\lambda_{0} \mp R\theta$ et $P_{1,2} = P_{0} \mp\delta P$, puis
développer soigneusement.
**Rédaction.** Posons $A = F_{c0} - K\delta\lambda_{0}$ pour alléger. D'après (C.3) :

$F_{tot2} = (P_{0} + \delta P)\bigl(F_{c0} - K(\delta\lambda_{0} + R\theta)\bigr) - \mu R\dot{\theta} = (P_{0} + \delta P)\bigl(A - KR\theta\bigr) - \mu R\dot{\theta},$

$F_{tot1} = (P_{0} - \delta P)\bigl(F_{c0} - K(\delta\lambda_{0} - R\theta)\bigr) + \mu R\dot{\theta} = (P_{0} - \delta P)\bigl(A + KR\theta\bigr) + \mu R\dot{\theta}.$

En soustrayant, les termes en $P_{0}A$ se simplifient :

$F_{tot2} - F_{tot1} = \bigl( - 2P_{0}KR\theta\bigr) + \bigl(2A\delta P\bigr) - 2\mu R\dot{\theta}.$

En reportant dans $J\ddot{\theta} = R(F_{tot2} - F_{tot1})$ :

$J\ddot{\theta} = -2R\Bigl(\mu\dot{\theta} + P_{0}KR\theta - \bigl(F_{c0} - K\delta\lambda_{0}\bigr)\delta P\Bigr),$

soit exactement (C.4) :

$J \frac{d^{2}\theta}{dt^{2}} = -2R \mu\frac{d\theta}{dt} + P_{0}KR\theta + \bigl(K\delta\lambda_{0} - F_{c0}\bigr)\delta P$
$\bigl( \bigr)$

$\square$

**Commentaire du correcteur.** C'est la question la plus « casse-cou » du sujet : quatre signes à
gérer simultanément (pression, contraction, frottement, moment). Trois conseils. (i) Introduire une
notation intermédiaire ( $A = F_{c0} - K\delta\lambda_{0}$) divise par deux le risque d'erreur. (ii) Traiter le terme
visqueux à part : $d\delta\lambda_{2}/dt = +R\dot{\theta}$ et $d\delta\lambda_{1}/dt = -R\dot{\theta}$ ; le signe « $-\mu d\delta\lambda/dt$ » de (C.3) produit alors
deux contributions de même signe dans la différence, ce qui donne le $-2\mu R\dot{\theta}$ attendu — c'est la
vérification qui permet de valider la convention de Q23. (iii) Le résultat étant donné, une copie qui
« saute » à (C.4) sans développement ne récolte rien : c'est le chemin qui est noté. Physiquement,
on lit dans (C.4) trois effets : un amortissement $2R\mu$, un raideur pneumatique $2P_{0}KR^{2}$ (le montage
antagoniste crée une raideur de rappel proportionnelle à la pression de précharge — c'est la «
compliance » de l'exigence **Id 1.2.2**) et un forçage proportionnel à $\delta P$.

**Question 26**

**Stratégie.** Transformée de Laplace à conditions initiales nulles, puis isolement du rapport
$\Theta(p)/\Delta P(p)$.
**Rédaction.** (C.4) devient, avec $\mathcal{L}[\theta] = \Theta$ et $\mathcal{L}[\delta P] = \Delta P$ :

$2 \Bigl( \Bigr)$
$Jp \Theta(p) = -2R \mu p\Theta(p) + P_{0}KR\Theta(p) + (K\delta\lambda_{0} - F_{c0})\Delta P(p) ,$

$\Theta(p)\Bigl(Jp^{2} + 2R\mu p + 2P_{0}KR^{2}\Bigr) = 2R\bigl(F_{c0} - K\delta\lambda_{0}\bigr)\Delta P(p),$

$\bigl( \bigr)$
$H(p) = \frac{\Theta(p)}{\Delta P(p)} = \frac{2R F_{c0} - K\delta\lambda_{0}}{J p^{2} + 2R\mu p + 2P_{0}KR^{2}}$

$\square$

**Commentaire du correcteur.** Il faut écrire explicitement l'hypothèse de conditions initiales
nulles (ou de travail en variations autour du point de fonctionnement), sans quoi la transformée de
la dérivée seconde ferait apparaître $\theta(0)$ et $\dot{\theta}(0)$. C'est d'ailleurs physiquement cohérent : $\theta$ et $\delta P$
sont déjà des écarts par rapport à l'état initial d'équilibre. Noter le signe : $F_{c0} -K\delta\lambda_{0} > 0$ (sinon le
muscle ne tirerait plus, cf. Q20 : on est à gauche de $F_{c0}/K$), donc $H$ est bien un gain positif — le
vérifier est une marque de recul.

**Question 27**

**Stratégie.** Normaliser le dénominateur pour faire apparaître un terme constant égal à $1$.
**Rédaction.** On divise numérateur et dénominateur par $2P_{0}KR^{2}$ :

$\frac{2R(F_{c0} - K\delta\lambda_{0})}{2P_{0}KR^{2}}$
$K_{m}$
$H(p) = = .$
$1 + \frac{2R\mu}{2P_{0}KR^{2}} p + \frac{J}{2P_{0}KR^{2}} p^{2} 1 + \frac{2\xi_{m}}{\omega_{m}}p + \frac{p^{2}}{\omega^{2}}$

$m$
Par identification :

$-_{1} \surd -_{1}$
$K_{m} = \frac{F_{c0} - K\delta\lambda_{0}}{P_{0} K R} (rad \cdot Pa ), \omega_{m} = R \frac{2P_{0}K}{J} (rad \cdot s ), \xi_{m} = \surd_{\frac{\mu}{2P_{0}KJ}}$

$\square$
$\surd \surd$
Détail du calcul de $\xi_{m}$ : $\frac{2\xi_{m}}{\omega_{m}} = \frac{\mu}{P_{0}KR}$ donne $\xi_{m} = \frac{\mu\omega_{m}}{2P_{0}KR} = \frac{\mu R}{2P_{0}KR} \frac{2P_{0}K}{J} = \frac{\mu}{2} \frac{2}{P_{0}KJ} =$

$\surd_{\frac{\mu}{2P_{0}KJ}}$.

**Commentaire du correcteur.** L'identification elle-même est mécanique; ce qui distingue une
$\surd$
bonne copie est l'exploitation des expressions : $\omega_{m} \propto R P_{0}$ (le système est d'autant plus rapide que
$\surd$
la précharge est élevée) et $\xi_{m} \propto \mu/ P_{0}$ (augmenter la pression de précharge rend le système plus
rapide mais moins amorti — donc plus oscillant, ce qui heurte l'exigence **Id 1.4.1.3**). Cette lecture
prépare directement la partie D. Vérifier l'homogénéité de $\xi_{m}$ (sans dimension) est un contrôle rapide
et payant. Erreur fréquente : oublier de diviser le numérateur par $2P_{0}KR^{2}$, ce qui donne un $K_{m}$
faux d'un facteur $2R$.

**Question 28**

**Stratégie.** Identifier un second ordre sur la réponse indicielle : gain statique par la valeur finale,
$\xi_{m}$ par le premier dépassement (abaque Figure 37), $\omega_{m}$ par le temps de réponse à $5\%$ (abaque Figure
38).
**Rédaction.** Sur la courbe du modèle du second ordre (échelon $\delta P_{0} = 6$ bar appliqué à $t \approx 1,9$ s) :
— **Gain.** Valeur initiale $\theta \approx 0,06$ rad, valeur finale $\theta_{\infty} \approx 0,62$ rad, soit une variation $\Delta\theta = 0,56$ rad :

$K_{m} = \frac{\Delta\theta}{\delta P_{0}} = \frac{0,56}{6} \approx 9,3 \times 10^{-2} rad \cdot bar^{-1}.$

— **Amortissement.** Premier maximum $\theta_{max} \approx 0,735$ rad, d'où

$D_{1} = \frac{\theta_{max} - \theta_{\infty}}{\Delta\theta} = \frac{0,735 - 0,62}{0,56} \approx 0,21 = 21\%.$

La Figure 37 donne, pour $D_{1} \approx 20\%$ : $\xi_{m} \approx 0,45$.
— **Pulsation propre.** Le temps de réponse à $5\%$ (bande $0,62\pm0,028$ rad) est atteint vers $t \approx 2,7$ s,
soit $T_{r5\%} \approx 2,7 - 1,9 = 0,80$ s. La Figure 38 donne, pour $\xi = 0,45$ : $T_{r5\%} \omega_{0} \approx 5,3$, d'où

$\omega_{m} = \frac{5,3}{0,80} \approx 6,6 rad \cdot s^{-1}.$

$K_{m} \approx 9,3 \times 10^{-2} rad \cdot bar^{-1}, \xi_{m} \approx 0,45, \omega_{m} \approx 6,5 rad \cdot s^{-1}$

$\square$

**Commentaire du correcteur.** Trois pièges de lecture. (i) La courbe ne part pas de zéro
( $\theta(0^{-}) \approx 0,06$ rad) : c'est la variation qui doit servir au calcul du gain et du dépassement. Oublier
de retrancher l'offset donne $K_{m} = 0,103$ et $D_{1} = 18\%$, deux valeurs fausses. (ii) L'échelon est
appliqué à $t \approx 1,9$ s, pas à $t = 0$ : le temps de réponse se compte à partir de l'instant d'application.
(iii) L'abaque de la Figure 38 est en escalier (discontinuités en $\xi = 0,30$, $0,43$ et $0,69$) : à $\xi = 0,45$
on est juste après un saut, il faut lire $\approx 5,3$ et non $\approx 7,5$. Enfin l'énoncé impose deux chiffres
significatifs : donner $\omega_{m} = 6,625$ est une faute de méthode expérimentale. Les valeurs obtenues
doivent être cohérentes avec (D.5) — elles le sont, ce qui constitue une auto-vérification appréciable.
## Partie D — Étude de l'asservissement des mouvements de déviation
## radio-ulnaire

**Question 29**

**Stratégie.** Classer les neuf flux du diagramme de blocs internes en trois catégories : matière
(M), énergie (E), information (I). Règle simple : ce qui circule et se consomme est de la matière ou
de l'énergie; ce qui représente une grandeur est de l'information.

**Rédaction.**

**Flux Origine** $\rightarrow$ **destination Nature**

Air atmosphérique extérieur $\rightarrow$ groupe pneumatique **M**
Énergie électrique (secteur) réseau $\rightarrow$ groupe pneumatique **E**
Énergie pneumatique groupe pneumatique $\rightarrow$ platine de commande **E**
Échappement manodétendeurs $\rightarrow$ extérieur **M**
Tensions de consigne $u_{c}$ microcontrôleur $\rightarrow$ manodétendeurs ( $\times4$) **I**
Air sous pression régulée manodétendeurs $\rightarrow$ muscles **E**
Signaux capteurs capteurs de déviation / flexion $\rightarrow$ microcontrôleur **I**
Mouvement de déviation radio-ulnaire gant $\rightarrow$ main de l'opérateur **E**
Mouvement de flexion-extension gant $\rightarrow$ main de l'opérateur **E**

$\square$

**Commentaire du correcteur.** L'erreur systématique est de classer l'air comprimé en « matière
». L'air aspiré par le compresseur est bien un flux de matière (il est prélevé puis restitué à l'atmosphère à l'échappement); mais entre le manodétendeur et le muscle, ce qui est utile est la pression,
c'est-à-dire de l'énergie : c'est un flux d' **énergie pneumatique**. Deuxième erreur : classer la sortie
« mouvement » en information, alors que c'est la puissance mécanique délivrée à l'opérateur — donc
de l'énergie. Bon réflexe : dans un ibd, les flux d'information sont toujours de faible puissance et
vont vers ou depuis l'unité de traitement.

**Question 30**

**Stratégie.** Placer chaque composant dans la chaîne fonctionnelle normalisée (alimenter / distribuer / convertir / transmettre pour la chaîne d'énergie; acquérir / traiter / communiquer pour la
chaîne d'information).

**Rédaction.**

**Composant Nom générique Fonction générique**

Manodétendeur Pré-actionneur (modu- Distribuer : module l'énergie pneumatique
lateur) délivrée au muscle en fonction d'une consigne
de faible puissance issue de l'unité de traitement.
Capteur de dévia- Capteur Acquérir : convertit une grandeur physique
tion radio-ulnaire (effort main/gant) en un signal électrique exploitable par l'unité de traitement.
Muscle pneuma- Actionneur Convertir : transforme l'énergie pneumatique tique en énergie mécanique (effort de traction, puis rotation du gant).
Groupe pneuma- Unité d'alimentation en Alimenter : convertit l'énergie électrique du
tique énergie secteur en énergie pneumatique et la stocke
dans l'accumulateur.
Micro-contrôleur Unité de traitement Traiter : compare la mesure à la consigne
et élabore la commande (loi de correction)
transmise aux pré-actionneurs.

$\square$

**Commentaire du correcteur.** Le mot « générique » interdit de recopier le nom commercial :
« manodétendeur » n'est pas une réponse, « pré-actionneur » l'est. Le piège principal concerne
le manodétendeur, souvent classé comme « actionneur » : non, l'actionneur est le muscle; le manodétendeur module sans produire lui-même le mouvement. Deuxième piège : décrire la fonction
particulière (« il envoie de l'air dans le muscle ») au lieu de la fonction générique (« distribuer
l'énergie »). L'exercice teste la maîtrise du vocabulaire normalisé, qui doit être restitué tel quel.

**Question 31**

**Stratégie.** Le bloc $H_{mano} = \Delta P/U_{c}$ regroupe l'amplificateur et le manodétendeur : l'entrée est
donc la tension issue du microcontrôleur.
**Rédaction.** La tension de sortie du microcontrôleur varie de $0$ à $5$ V; l'amplificateur la porte
à $0$– $10$ V; le manodétendeur délivre alors $0$ à $6$ bar. Comme le bloc englobe l'amplificateur, on
rapporte la plage de pression à la plage de tension en entrée du bloc :

$K_{mano} = \frac{6 - 0}{5 - 0} = 1,2 bar \cdot V^{-1}$

$\square$

Remarque. Si l'on ne comptait que le manodétendeur seul (entrée $0$– $10$ V), on obtiendrait
$0,6 bar \cdot V^{-1}$ ; le gain de l'amplificateur valant $2$, le produit $2 \times 0,6 = 1,2$ redonne bien le résultat.
**Commentaire du correcteur.** Toute la question tient dans la lecture de la définition
$H_{mano}(p) = \Delta P(p)/U_{c}(p)$ associée au libellé « bloc Amplificateur/Manodétendeur », et $U_{c}$ est la
tension de commande issue du correcteur (Figure 21), donc du microcontrôleur : $0$– $5$ V. Répondre
$0,6$ n'est pas absurde mais ne correspond pas au bloc défini. La bonne pratique, adoptée ci-dessus,
consiste à donner la réponse et à montrer la cohérence avec l'autre lecture : le correcteur voit que
la subtilité a été comprise et non contournée.

**Question 32**

**Stratégie.** Décoder la désignation FESTO champ par champ (Figure 39) et vérifier la disponibilité dans le tableau de références (Figure 40).

**Rédaction.** Champ par champ :
— Type : VEAB (manodétendeur proportionnel);
— Type de distributeur : L, distributeur à raccordement direct — l'énoncé précise « via des tuyaux
à raccordement direct »;
— Fonction : 26 (manodétendeur proportionnel 3 voies);
— Plage de pression : D9 ( $0,03$ à $6$ bar), seule plage couvrant le besoin $0$– $6$ bar;
— Raccord pneumatique : Q4 (raccord enfichable 4 mm), cohérent avec le raccordement direct;
— Entrée de consigne : V1 (tension $0$– $10$ V), conformément à Q31;
— Tension de service : 1 ( $24$ V CC); connexion : R1 (M8 $\times$ 1, 4 pôles).

VEAB-L-26-D9-Q4-V1-1R1 $($ référence $8046299)$
$\square$

**Commentaire du correcteur.** La question est un exercice de lecture de catalogue, exercice
professionnel par excellence, et se joue sur deux choix seulement : la plage D9 (les plages $D14$,
$D12$, $D7$, $D2$ plafonnent respectivement à $0,005$, $0,2$, $1$ et $2$ bar : aucune ne convient) et le type
de commande V1 (tension) plutôt que A4 (courant $4$– $20$ mA), imposé par la sortie en tension du
microcontrôleur. Choisir la variante B (pour embase) contredit l'énoncé. Donner en plus la référence
commerciale montre que l'on a bien croisé les deux figures de l'annexe F.

**Question 33**

$\surd$ **atégie.** Développement limité au premier ordre en $\delta\theta$ de (D.2) : $cos\delta\theta \approx 1$, $sin\delta\theta \approx \delta\theta$, puis
$\frac{Str}{1 + u}$
$\approx 1 + u/2$.
**Rédaction.** En reportant $cos\delta\theta \approx 1$ et $sin\delta\theta \approx \delta\theta$ dans (D.2) :

$x_{b}^{2} \approx R_{m}^{2} + 2a^{2} + R_{g}^{2} - 2\bigl(R_{m}R_{g} + a^{2}\bigr) + 2a\bigl(R_{g} - R_{m}\bigr)\delta\theta = \bigl(R_{g} - R_{m}\bigr)^{2} + 2a\bigl(R_{g} - R_{m}\bigr)\delta\theta,$

les termes en $a^{2}$ se compensant exactement. En factorisant par $(R_{g} - R_{m})^{2} > 0$ :

$\surd \bigl( \bigr)$
$x_{b} \approx \bigl(R_{g} - R_{m}\bigr) 1 + \frac{2a\delta\theta}{R_{g} - R_{m}} \approx \bigl(R_{g} - R_{m}\bigr) 1 + \frac{a\delta\theta}{R_{g} - R_{m}} ,$

soit
$x_{b}(\delta\theta) \approx R_{g} - R_{m} + a\delta\theta$
$\square$

**Commentaire du correcteur.** Le mot « raisonnablement » de l'énoncé signale que l'approximation doit être justifiée : $\delta\theta$ est la souplesse de la main, c'est-à-dire quelques degrés au plus, donc
$\delta\theta \ll 1$ rad — l'écrire vaut un point. Piège de calcul : garder $cos\delta\theta \approx 1-\delta\theta^{2}/2$ est inutile ici (le terme
d'ordre $2$ est cohérent avec la troncature) mais conserver $\delta\theta^{2}$ dans une expression q $\surd$ u'on linéarise ensuite est incohérent. Piège de méthode : il faut linéariser $x_{b}$, pas $x_{b}^{2}$ — d'où l'étape $1 + u \approx 1+u/2$,
souvent oubliée, qui produirait sinon un facteur $2$ erroné. La condition $\ell_{r0} > R_{g} - R_{m} > 0$ donnée
par (D.3) garantit que la factorisation est licite.

**Question 34**

**Stratégie.** Sommer les moments en $O$ des deux actions de capteur, en tenant compte des bras
de levier différents ( $a$ pour le capteur bas, $a + L$ pour le haut), puis identifier les trois coefficients
demandés.
**Rédaction.** Les points d'application sont $O\vec{G}_{b} = R_{g}\vec{x}_{5} + a\vec{z}_{5}$ et $O\vec{G}_{h} = O\vec{G}_{b} + L\vec{z}_{5} = R_{g}\vec{x}_{5} +$
$(a + L)\vec{z}_{5}$. Les deux forces étant portées par $\vec{x}_{5}$ :

$O\vec{G}_{h} \wedge \vec{x}_{5} = (a + L)(\vec{z}_{5} \wedge \vec{x}_{5}) = (a + L)\vec{y}_{5}, O\vec{G}_{b} \wedge \vec{x}_{5} = a\vec{y}_{5},$

et le moment résultant en $O$ vaut donc $C_{mg} = (a + L)F_{h} + aF_{b}$ avec, d'après (D.3) et Q33,

$F_{h} = k\bigl(\ell_{r0} - x_{h}\bigr) - f \dot{x}_{h}, x_{h} = R_{g} - R_{m} + (a + L)\delta\theta, x_{b} = R_{g} - R_{m} + a\delta\theta.$

En développant :

$C_{mg} = (a+L)\Bigl[k\bigl(\ell_{r0} -R_{g} +R_{m}\bigr)-k(a+L)\delta\theta-f(a+L)\delta\dot{\theta}\Bigr]+a\Bigl[k\bigl(\ell_{r0} -R_{g} +R_{m}\bigr)-ka\delta\theta-fa\delta\dot{\theta}\Bigr],$

$C_{mg} = k\{ (2a + L) \ell_{r}\}_{0}\{- R_{g} + R_{m}\}-k (a + L) + a \delta\theta - f (a + L) + a \frac{d\delta\theta}{dt}.$
$\bigl( \bigr) \Bigl[ 2 2\Bigr] \Bigl[ 2 2\Bigr]$

$C_{eq} \{ A\}\{ \} \{ B\}\{ \}$
$\frac{mg mg}{C = k(2a + L)\bigl(\ell - R + R \bigr), A = k\bigl[(a + L)^{2} + a^{2}\bigr], B = f\bigl[(a + L)^{2} + a^{2}\bigr]}$

$eq r0 g m mg mg$
$\square$

**Commentaire du correcteur.** La question concentre à elle seule quatre difficultés : (i) ne pas
oublier qu'il y a deux capteurs, à deux bras de levier différents — d'où la somme $(a + L)^{2} + a^{2}$ et
non $2a^{2}$ ni $(2a + L)^{2}$ ; (ii) calculer les moments avec $\vec{z}_{5} \wedge \vec{x}_{5} = +\vec{y}_{5}$, seule composante non nulle
puisque $R_{g}\vec{x}_{5}$ est colinéaire à la force; (iii) identifier $C_{eq}$ comme le terme constant correspondant
à la précharge (serrage du gant), indépendant de $\delta\theta$ ; (iv) respecter la convention de signe imposée
par l'énoncé ( $C_{mg} = C_{eq} - A_{mg}\delta\theta - B_{mg}\delta\dot{\theta}$), qui garantit $A_{mg},B_{mg} > 0$. Contrôle de cohérence
remarquable : $B_{mg}/A_{mg} = f/k$, et (D.5) donne bien $\tau_{ma} = 265,43/9780 \approx 25$ ms $= f/k$. Signaler
cette concordance est le meilleur moyen de prouver que le résultat est juste.

**Question 35**

**Stratégie.** Passer aux variations autour de l'équilibre ( $\delta C_{mg} = C_{mg} - C_{eq}$), transformer en
Laplace, mettre sous forme canonique gain $\times$ (1 + constante de temps).
**Rédaction.** Par définition $\delta C_{mg} = C_{mg} - C_{eq} = -A_{mg}\delta\theta - B_{mg}\delta\dot{\theta}$. En Laplace, à conditions
initiales nulles :
$\Delta C_{mg}(p) = -\bigl(A_{mg} + B_{mg} p\bigr)\Delta\Theta(p),$

$\bigl( \bigr)$
$H_{mg}(p) = \frac{\Delta C_{mg}(p)}{\Delta\Theta(p)} = -A_{mg} 1 + \frac{B_{mg}}{A_{mg}} p$

$\square$

Lien avec le schéma-bloc. Le schéma de la Figure 21 utilise $\Delta C_{gm} = -\Delta C_{mg}$, de sorte que le
bloc « Système d'acquisition » s'écrit avec des constantes strictement positives :

$\frac{\Delta C_{gm}(p)}{\Delta\Theta(p)} = K_{ma}\bigl(1 + \tau_{ma}p\bigr), K_{ma} = A_{mg} = k\bigl[(a + L)^{2} + a^{2}\bigr], \tau_{ma} = \frac{B_{mg}}{A_{mg}} = \frac{f}{k}.$

**Commentaire du correcteur.** Deux exigences implicites. (i) La « forme canonique » d'un
système à avance de phase du premier ordre est $K(1 + \tau p)$ : le gain doit être en facteur et le terme
constant du polynôme égal à $1$; laisser $-(A_{mg} + B_{mg}p)$ n'est pas canonique. (ii) Le signe « $-$ »
n'est pas une faute : il traduit le fait que le couple exercé par la main sur le gant s'oppose à l'écart
angulaire. C'est précisément pour l'absorber que l'énoncé introduit $\Delta C_{gm} = -\Delta C_{mg}$ ; faire ce lien
explicitement, comme ci-dessus, c'est comprendre le schéma-bloc au lieu de le subir. Enfin, identifier
$\tau_{ma} = f/k$ comme le temps de relaxation visco-élastique de la main donne un sens physique à un
paramètre qui resterait sinon abstrait.

**Question 36**

**Stratégie.** Écrire l'équation caractéristique de la boucle fermée à partir de la Figure 21 avec
$C(p) = K_{p}$, et appliquer le critère algébrique de stabilité (pour un polynôme de degré $2$, tous les
coefficients de même signe).
**Rédaction.** Posons $K_{BO} = K_{mano}K_{m}K_{ma}$ et $D(p) = 1 + \frac{2\xi m}{\omega m}p + \frac{p^{2}}{\omega_{m}^{2}}$. La fonction de transfert

en boucle ouverte est

$\bigl( \bigr)$
$FTBO(p) = K_{p} K_{mano} \frac{K_{m}}{D(p)} K_{ma}\bigl(1 + \tau_{ma}p\bigr) = \frac{K_{p}K_{BO} 1 + \tau_{ma}p}{D(p)}.$

L'équation caractéristique $1 + FTBO(p) = 0$ s'écrit $D(p) + K_{p}K_{BO}(1 + \tau_{ma}p) = 0$, soit

$2 \bigl( \bigr)$
$\frac{1}{\omega^{2}} p + \frac{2\xi_{m}}{\omega_{m}} + K_{p}K_{BO}\tau_{ma} p + \bigl(1 + K_{p}K_{BO}\bigr) = 0.$

$m$
Le polynôme est de degré $2$ : le système est stable si et seulement si les trois coefficients sont
strictement de même signe. Le premier étant positif, il faut

$1 + K_{p}K_{BO} > 0 \Leftarrow\Rightarrow K_{p} > -\frac{1}{K_{BO}}, \frac{2\xi_{m}}{\omega_{m}} + K_{p}K_{BO}\tau_{ma} > 0 \Leftarrow\Rightarrow K_{p} > -\frac{2\xi_{m}}{\omega_{m}K_{BO}\tau_{ma}}.$

Avec les valeurs (D.5), $\omega_{m}\tau_{ma} = 6,5 \times 0,025 = 0,16 < 2\xi_{m} = 0,9$, donc $-\frac{1}{K_{BO}} > -\frac{2\xi m}{\omega mK_{BO}\tau ma}$ : c'est
la première condition qui est la plus contraignante.

$K_{p} > -\frac{1}{K_{BO}}$ et en particulier, tout $K_{p} > 0$ convient

$\square$

**Commentaire du correcteur.** Le réflexe « critère de Routh » est légitime mais superflu :
pour un polynôme de degré $2$, la condition nécessaire et suffisante est la stricte positivité des trois
coefficients, et il faut le dire plutôt que de dérouler un tableau de Routh. Piège conceptuel : conclure
« le système est toujours stable » sans discuter les $K_{p}$ négatifs, alors que la question demande « les
valeurs de $K_{p}$ ». Piège physique : oublier de remarquer que la stabilité est ici acquise (le procédé
est un second ordre stable et le correcteur proportionnel ne peut pas le déstabiliser) — c'est pour
la précision, pas pour la stabilité, que la correction devra être enrichie. Cette phrase de transition
annonce Q38 et Q39 et vaut cher.

**Question 37**

**Stratégie.** Écrire les relations de la Figure 21 puis résoudre par superposition ( $\Delta C_{gm}^{\ast} = 0$,
$\Theta_{op} = 0$, puis inversement) pour identifier $K_{dec}$ et $H_{p}$.
**Rédaction.** En notant $A(p) = K_{mano}K_{m}/D(p)$ et $B(p) = K_{ma}(1+\tau_{ma}p)$, on lit sur le schéma :

$\Theta = AC \epsilon - \frac{C_{dec}}{2P_{0}KR^{2}}, \Delta\Theta = \Theta - \Theta_{op}, \Delta C_{gm} = B \Delta\Theta, \epsilon = \Delta C_{gm}^{\ast} - \Delta C_{gm}.$

En éliminant $\epsilon$, $\Theta$ et $\Delta\Theta$ :

$\ast \bigl( \bigr)$
$\Delta C_{gm}\bigl(1 + ABC\bigr) = ABC \Delta C_{gm} - B \frac{C_{dec}}{2P_{0}KR^{2}} + \Theta_{op} .$

L'identification terme à terme avec (D.4) donne immédiatement

$K_{dec} = \frac{1}{2P_{0} K R^{2}}$

et, avec $C(p) = K_{p}$ :

$\bigl( \bigr)$
$H_{p}(p) = \frac{B(p)}{1 + A(p)B(p)C(p)} = \frac{K_{ma} 1 + \tau_{ma}p D(p)}{D(p) + K K \bigl(1 + \tau p\bigr)},$

$p BO ma$
soit sous forme de fraction de polynômes :

$K_{ma}\bigl(1 + \tau_{ma}p\bigr) 1 + \frac{2\xi_{m}}{\omega_{m}}p + \frac{p^{2}}{\omega^{2}}$
$\bigl( \bigr)$

$H_{p}(p) = \frac{m}{\bigl( \bigr)}$
$\bigl(1 + K_{p}K_{BO}\bigr) + \frac{2\xi_{m}}{\omega_{m}} + K_{p}K_{BO}\tau_{ma} p + \frac{p^{2}}{\omega^{2}}$

$m$
$\square$

**Commentaire du correcteur.** La méthode qui échoue est de vouloir « simplifier » le schéma
par déplacements de blocs successifs : il y a trois entrées et des points de sommation imbriqués, on
s'y perd. La méthode qui réussit est celle employée ici : écrire les quatre relations élémentaires lues
sur le schéma, puis éliminer algébriquement. Deuxième remarque : le numérateur de $H_{p}$ contient
$D(p)$ — c'est-à-dire que $H_{p}$ est un rapport de deux polynômes de degré $3$ sur $2$... non : de degré
$3$ sur $2$? Vérification : $(1 + \tau_{ma}p)D(p)$ est de degré $3$, le dénominateur de degré $2$. La fonction est
donc impropre, ce qui est normal pour un modèle où la sortie mesurée contient un terme dérivé de
l'entrée; le signaler évite de douter de son résultat. Enfin, $K_{dec}$ n'est autre que l'inverse de la raideur
pneumatique $2P_{0}KR^{2}$ apparue dans (C.4) : la boucle est bouclée avec la partie C.

**Question 38**

**Stratégie.** Théorème de la valeur finale appliqué à l'erreur, avec $\Delta C_{gm}^{\ast} = 0$, $\Theta_{op} = 0$, $C_{dec}(p) =$
$C_{dec0}/p$.
**Rédaction.** L'écart vaut $\epsilon = \Delta C_{gm}^{\ast} - \Delta C_{gm} = -\Delta C_{gm}$, et d'après (D.4) restreinte à la seule
perturbation de découpe :
$\epsilon(p) = H_{p}(p)K_{dec} C_{dec}(p) = H_{p}(p)K_{dec} \frac{C_{dec0}}{p}.$

Le système étant stable (Q36), le théorème de la valeur finale donne

$E_{rs} =_{t\rightarrow}li_{+}m_{\infty}\epsilon(t) =_{p}li_{\rightarrow}m_{0}p\epsilon(p) = H_{p}(0)K_{dec} C_{dec0},$

et $H_{p}(0) = \frac{K_{ma}}{1 + K_{p}K_{BO}}$, d'où

$E_{rs} = \frac{K_{ma}}{1 + K_{p}K_{BO}} \cdot \frac{C_{dec0}}{2P_{0}KR^{2}}$

$\square$

**Conclusion sur l'exigence.** $E_{rs} /= 0$ quelle que soit la valeur finie de $K_{p}$ : l'exigence **Id**
**1.4.2.1** (« l'erreur en régulation doit être nulle pour une entrée en échelon au niveau de l'effort
de découpe ») n'est **pas respectée**. On peut seulement réduire $E_{rs}$ en augmentant $K_{p}$, au prix
d'une dégradation de l'amortissement (le coefficient de $p$ croît moins vite que le terme constant, $\xi$
diminue) : c'est le compromis classique précision/stabilité, qui impose de passer à une correction
intégrale.
**Commentaire du correcteur.** Deux fautes de méthode. (i) Appliquer le théorème de la valeur
finale sans avoir vérifié la stabilité : c'est une condition d'application, et elle a justement été établie
en Q36 — le rappeler d'une phrase est attendu. (ii) Confondre $\Delta C_{gm}$ (la sortie) et l'erreur $\epsilon$ : ici,
la consigne étant nulle, les deux sont opposées, mais dans le cas général la confusion coûte tout. Sur
le fond, la conclusion « exigence non respectée » doit être assortie de la raison structurelle : il n'y a
aucun intégrateur dans la chaîne directe entre le point d'injection de la perturbation et la mesure.

**Question 39**

**Stratégie.** Refaire le calcul de Q38 avec $C(p) = K_{i}\frac{1+T_{i}p}{T_{i}p}$ : l'intégrateur place un $p$ au dénomi-
nateur de $H_{p}$, donc un $p$ au numérateur.
**Rédaction.** Avec $C(p) = K_{i}\frac{1 + T_{i}p}{T_{i}p}$,

$H_{p}(p) = \frac{B(p)}{1 + A(p)B(p)C(p)} = \frac{K_{ma}(1 + \tau_{ma}p)D(p)T_{i}p}{T_{i} pD(p) + K_{i}(1 + T_{i}p)K_{BO}(1 + \tau_{ma}p)}.$

Le numérateur contient le facteur $p$, tandis que le dénominateur tend vers $K_{i}K_{BO} /= 0$ quand $p \rightarrow 0$.
Donc
$H_{p}(0) =_{p}li_{\rightarrow}m_{0}H_{p}(p) = 0 =\Rightarrow E_{rs} = H_{p}(0)K_{dec} C_{dec0} = 0.$

$E_{rs} = 0 :$ le système est précis vis-à-vis d'une perturbation en échelon
$\square$

**Interprétation.** L'intégrateur du correcteur est placé **en amont** du point d'injection de $C_{dec}$
dans la chaîne directe : en régime permanent, sa sortie peut prendre n'importe quelle valeur finie
tout en ayant une entrée nulle, ce qui permet de compenser exactement la perturbation constante.
L'exigence **Id 1.4.2.1** est donc **respectée** — sous réserve de stabilité, que l'énoncé fait poser en
hypothèse.
**Commentaire du correcteur.** Le mot « justifier » interdit la réponse-slogan « il y a un intégrateur donc l'erreur est nulle ». Ce slogan est d'ailleurs faux en général : la position de l'intégrateur
par rapport au point d'injection de la perturbation est déterminante. Une copie qui écrit $H_{p}(p)$ et
fait tendre $p$ vers $0$ démontre; une copie qui récite la règle affirme. Second point : l'hypothèse de
stabilité est explicitement donnée par l'énoncé (« si le système est stable ») parce qu'un correcteur
PI **peut** déstabiliser un second ordre — il faut la reprendre, et non l'ignorer.

**Question 40**

**Stratégie.** Utiliser le schéma simplifié de la Figure 22 et le théorème de la valeur finale avec
$\Theta_{op}(p) = \Omega_{0}/p^{2}$ (rampe) et $\Delta C_{gm}^{\ast} = 0$.

**Rédaction.** Posons $G(p) = \frac{K_{BO}(1 + \tau_{ma}p)}{D(p)}$. La lecture de la Figure 22 donne

$\Delta C_{gm} = GC \bigl(\Delta C_{gm}^{\ast} - \Delta C_{gm}\bigr) - \frac{\Theta_{op}}{K_{ma}(1 + \tau_{ma}p)},$

d'où, avec $\Delta C_{gm}^{\ast} = 0$ et $E_{regs} = -\Delta C_{gm}$ :

$E_{regs}(p) = \frac{1}{K \bigl(1 + \tau p\bigr)\bigl(1 + C(p)G(p)\bigr)} \Theta_{op}(p).$

$ma ma$

Avec $C(p) = K_{i}\frac{1+T_{i}p}{T_{i}p}$, quand $p \rightarrow 0$ : $C(p)G(p) \sim \frac{K_{i}K_{BO}}{T_{i}p}$, donc $1 + CG \sim \frac{K_{i}K_{BO}}{T_{i}p}$ et

$E_{regs} =_{p}li_{\rightarrow}m_{0}pE_{regs}(p) =_{p}li_{\rightarrow}m_{0}p \cdot \frac{1}{K_{ma}} \cdot \frac{T_{i} p}{K_{i}K_{BO}} \cdot \frac{\Omega_{0}}{p^{2}} = \frac{\Omega_{0} T_{i}}{K_{ma} K_{i} K_{BO}}.$

$E_{regs} = \frac{\Omega_{0} T_{i}}{K_{ma}K_{i}K_{BO}} :$ erreur **finie mais non nulle**

$\square$

**Conclusion sur l'exigence. Id 1.4.2.2** (« lors d'un mouvement en rampe de la main de
l'opérateur, l'erreur en régulation doit être nulle ») n'est **pas respectée** avec un correcteur PI :
un seul intégrateur ne suffit pas à annuler l'erreur devant une perturbation de type rampe. C'est
exactement la motivation de la correction proportionnelle intégrale double (P $I^{2}$) introduite en D.2.3.3.

**Commentaire du correcteur.** La question laisse le choix de la méthode; la plus rapide est
celle des classes : la perturbation étant une rampe (classe $2$ au sens de l'entrée $1/p^{2}$) et la chaîne ne
comportant qu'un intégrateur, l'erreur est finie non nulle. Mais l'énoncé demande de déterminer :
donner l'expression littérale, comme ci-dessus, est plus sûr et plus rémunérateur. Piège récurrent :
appliquer directement le tableau des erreurs « consigne » (erreur de traînage) alors qu'il s'agit d'une
erreur de régulation, calculée sur une autre fonction de transfert. Enfin, il faut conclure sur **Id**
**1.4.2.2** : la question le demande, et c'est le point qui justifie toute la suite du sujet.

**Question 41**

**Stratégie.** Trois zones asymptotiques : gain constant, puis $-40$ dB/déc à partir de $\omega_{m}$ (second
ordre), puis $-20$ dB/déc à partir de $1/\tau_{ma}$ (zéro).
**Rédaction.** Avec (D.5) : $K_{BO} = 0,1$ soit $20log_{10}(0,1) = -20$ dB; $\omega_{m} = 6,5 rad \cdot s^{-1}$ ; $1/\tau_{ma} =$
$1/0,025 = 40 rad \cdot s^{-1}$.

— $\omega < 6,5$ : asymptote horizontale à $-20$ dB;
— $6,5 < \omega < 40$ : pente $-40$ dB/déc, soit à $\omega = 40$ : $-20 - 40log_{10}(40/6,5) \approx -20 - 31,6 =$
$-51,6$ dB;
— $\omega > 40$ : pente $-20$ dB/déc.
Comme $\xi_{m} = 0,45 < \frac{1}{2} \approx 0,707$, la courbe réelle présente une résonance au voisinage de $\omega_{m}$,
$\sqrt{1 - \xi^{2}}$
d'amplitude $Q_{dB} = -20log_{10} \bigl(2\xi_{m}\surd m\bigr) \approx +0,9$ dB au-dessus de l'asymptote.

$0$
$\omega_{m} = 6,5$
$20log K_{BO} = -20$ **dB**
$-20$

**)**
**B** $-4$
**d(** $0 1/\tau_{ma} = 40$
$-40$ **dB/**
$Bd$ **déc**
$G$

$-60 -$
**diagramme asymptotique** $20$ **dB**
**courbe réelle /déc**

$-80 -_{1} 0 1 2 3$
$10 10 10 10 10$
$\omega$ **(rad** $\cdot s^{-1}$**)**

**Figure 5** – Diagramme de gain asymptotique (trait plein) et courbe réelle (pointillés) de $FTBO_{nc}$.

$\square$

**Commentaire du correcteur.** Trois exigences de tracé. (i) L'ordonnée à l'origine : $K_{BO} = 0,1$
donne $-20$ dB, pas $0$ dB — l'erreur est fréquente et décale toute la courbe. (ii) L'ordre des pulsations
de cassure : $\omega_{m} = 6,5$ avant $1/\tau_{ma} = 40$, donc la pente passe par $-40$ dB/déc avant de revenir à $-20$;
inverser donne une allure qualitativement fausse. (iii) Le second ordre casse de $-40$ dB/déc d'un
coup (deux pôles conjugués), le zéro remonte de $+20$ dB/déc. Mentionner la résonance ( $\xi_{m} < 0,707$)
n'est pas demandé par le mot « asymptotique » mais montre que l'on connaît la limite du tracé
asymptotique, et prépare la lecture des marges.

**Question 42**

**Stratégie.** L'exigence **Id 1.4.1.1** impose une marge de phase $M_{\varphi} \geq 45^{\circ}$, soit $\varphi(\omega_{0dB}) \geq -135^{\circ}$.
On lit sur la Figure 23 la plage de pulsations correspondante, puis on l'intersecte avec **Id 1.4.3.1**
( $\omega_{0dB} \geq 90 rad \cdot s^{-1}$).
**Rédaction.** Sur la Figure 23, la phase de $FTBO_{cor}$ part de $-180^{\circ}$ (double intégration du
correcteur P $I^{2}$), remonte à $\approx -152^{\circ}$ vers $\omega \approx 4$, replonge à $\approx -190^{\circ}$ vers $\omega \approx 10$ (résonance
du second ordre), puis remonte grâce aux zéros ( $1/\tau_{ma} = 40$ et $1/(cT_{c})$) jusqu'à un maximum de
$\approx -130^{\circ}$ vers $\omega \approx 1,5 \times 10^{2}$, avant de redescendre vers $-180^{\circ}$.
La condition $\varphi \geq -135^{\circ}$ n'est donc satisfaite que dans la bosse haute :

$\bigl[ 1 2 \bigr] -1 \circ$
$\frac{\omega_{0dB} \in 8,0 \times 10 ; 2,8 \times 10 rad \cdot s (marge de phase \geq 45 )}{-1}$

En imposant en outre $\omega_{0dB} \geq 90 rad \cdot s$ ( **Id 1.4.3.1**, bande passante à $0$ dB en boucle ouverte) :

$\omega_{0dB} \in \bigl[90 ; 2,8 \times 10^{2} \bigr] rad \cdot s^{-1}$

$\square$

**Commentaire du correcteur.** Deux difficultés. (i) Comprendre que la marge de phase se lit
à la pulsation de coupure à $0$ dB, et que l'on choisit ici $\omega_{0dB}$ (par le réglage de $K_{i2}$) : la question est
donc « pour quels $\omega_{0dB}$ la marge serait-elle suffisante? », non « quelle est la marge? ». (ii) Ne pas
oublier que la condition est bilatérale : il existe une borne supérieure (la phase redescend), ce que
la moitié des candidats manque. La plage résultante est étroite, ce qui explique la sophistication du
correcteur P $I^{2}$ à avance de phase : c'est précisément le rôle du terme $\frac{1+cTcp}{1+ p}_{\frac{Tc}{c}}$ (avec $c = 10$) de creuser
$\sqrt{c}\surd$
cette bosse de phase, de largeur environ une décade, autour de $\omega = 1/(T_{c} ) \approx 1/T_{c} \times$ .

**Question 43**

**Stratégie.** Le gain en dB de $FTBO_{cor}$ se translate de $20log_{10} K_{i2}$ quand on change $K_{i2}$. Comme
le gain est décroissant, choisir la plus petite pulsation admissible minimise la translation nécessaire,
donc $K_{i2}$.
**Rédaction.** La Figure 24 donne $G_{dB}(\omega)$ pour $K_{i2} = 1$. Pour une valeur quelconque de $K_{i2}$, le
diagramme est translaté verticalement de $20log_{10} K_{i2}$. La condition $G_{dB}(\omega_{0dB}) = 0$ impose donc

$(K_{i2}=1)$
$20log_{10} K_{i2} = -G_{dB} (\omega_{0dB}).$

Le membre de droite est une fonction croissante de $\omega_{0dB}$ (le gain décroît) : $K_{i2}$ est donc minimal
pour la plus petite pulsation autorisée par Q42, à savoir

$-1$
$\frac{\omega_{0dB} = 90 rad \cdot s}{-1}$

La lecture de la Figure 24 à $\omega = 90 rad \cdot s$ donne $G_{dB} \approx -49$ dB, d'où

$K_{i2} = 10^{49/20} \approx 2,8 \times 10^{2}.$

$K_{i2} \approx 3 \times 10^{2}$
$\square$

**Commentaire du correcteur.** La difficulté est purement logique : il faut établir le sens de
variation avant de conclure, et beaucoup de copies choisissent $\omega_{0dB} = 280$ « pour être au milieu de
la plage », ce qui maximise $K_{i2}$. Piège d'unité : le gain lu est en dB, la conversion $K = 10^{G/20}$ (et
non $10^{G/10}$, qui vaut pour les puissances) est une erreur classique. Enfin, la précision attendue est
celle d'une lecture graphique : annoncer $K_{i2} = 282,5$ est illusoire; $K_{i2} \approx 3 \times 10^{2}$ est la bonne façon
d'exprimer le résultat, en signalant que l'incertitude de lecture de $\pm2$ dB se traduit par $\pm25\%$ sur
$K_{i2}$.

**Question 44**

**Stratégie.** Reprendre une à une les exigences de performance de l'asservissement ( **Id 1.4.1**
stabilité, **Id 1.4.2** précision, **Id 1.4.3** rapidité) et les confronter à la simulation de la Figure 25
(obtenue avec $K_{i2}$ double de la valeur de Q43, soit $K_{i2} \approx 5,6 \times 10^{2}$, ce qui décale le diagramme de
$+6$ dB et porte $\omega_{0dB}$ à $\approx 1,5 \times 10^{2} rad \cdot s^{-1}$).

**Rédaction.**

**Id Critère Constat Verdict**

1.4.1 Le système doit être stable Réponse convergente, oscilla- **OK**
tions amorties disparaissant
en moins de $0,2$ s
1.4.1.1 Marge de phase $\geq 45^{\circ} \omega_{0dB} \approx 150 rad \cdot s^{-1}$, $\varphi \approx$ **OK**
$-130^{\circ}$ (Fig. 23) $\Rightarrow M_{\varphi} \approx 50^{\circ}$
1.4.1.2 Marge de gain $\geq 6$ dB À $\omega_{0dB} = 150$ on reste dans **OK**
la bosse de phase; la marge
de gain « basse » du système
conditionnellement stable est
très supérieure à $6$ dB
1.4.1.3 Dépassement $\leq 20\%$ Pic à $\approx 12,5$ N $\cdot$ m pour une **NON**
valeur finale de $10$ N $\cdot$ m, soit
$D_{1} \approx 25\%$
1.4.2.1 Erreur nulle sur échelon (cou- Valeur finale exactement égale **OK**
teau) à la consigne $10$ N $\cdot$ m
1.4.2.2 Erreur nulle sur rampe (opéra- Entre $t = 1$ s et $t = 2$ s, **OK**
teur) $\theta_{op}$ croît de $0$ à $45^{\circ}$ ; $\Delta C_{gm}$ ne
s'écarte de $10$ que transitoirement et y revient
1.4.3.1 Bande passante $\geq 90 rad \cdot s^{-1} \omega_{0dB} \approx 150 rad \cdot s^{-1}$ **OK**
1.4.3.2 $T_{r5\%} \leq 100$ ms sur échelon Entrée dans la bande $\pm5\%$ **OK**
dès $t \approx 0,56$ s pour un échelon
à $t_{e} = 0,5$ s, soit $T_{r5\%} \approx 60$ ms

Toutes les exigences sont satisfaites sauf **Id 1.4.1.3** (dépassement $25\% > 20\%)$
$\square$

**Recommandation.** Le seul écart provient du doublement volontaire de $K_{i2}$ : revenir à la valeur
minimale de Q43 ( $\omega_{0dB} = 90 rad \cdot s^{-1}$) augmente la marge de phase, réduit le dépassement sous $20\%$,
tout en conservant $\omega_{0dB} \geq 90$ et donc **Id 1.4.3.1**. Le réglage de Q43 est donc le bon compromis, et
la simulation de la Figure 25 illustre ce qui se passe quand on cherche à gagner en rapidité au-delà
du nécessaire.
**Commentaire du correcteur.** Le mot « chacune » de l'énoncé est un contrat : il faut balayer
toutes les exigences de la branche **Id 1.4**, sous forme de tableau, avec pour chacune la valeur mesurée,
le seuil et le verdict. Une réponse en prose qui n'en traite que deux ou trois perd mécaniquement les
deux tiers des points. Deux pièges de lecture : (i) le dépassement se calcule par rapport à la variation
( $12,5 - 10$ rapporté à $10$, la valeur initiale étant nulle), (ii) le temps de réponse se compte à partir
de $t_{e} = 0,5$ s et non de $t = 0$. Enfin, la vraie qualité d'une copie ici est la conclusion d'ingénieur :
identifier que l'unique non-conformité est imputable au facteur $2$ sur $K_{i2}$ et proposer le retour au
réglage nominal.

## Partie E — Étude du groupe pneumatique

**Question 45**

**Stratégie.** Compression isentropique d'un gaz parfait : $pV^{\gamma} = Cte$.

**Rédaction.** Entre l'état $1$ ( $p_{1},V_{1}$) et l'état $2$ ( $p_{2},V_{2}$) :

$\gamma \gamma \bigl( \bigr)^{\gamma} \gamma$
$p_{1}V_{1} = p_{2}V_{2} =\Rightarrow p_{2} = p_{1} \frac{V_{1}}{V_{2}} = p_{1} \tau$

Application numérique : $\tau = \frac{V_{1}}{V_{2}} = \frac{26,25}{7} = 3,75$, et la Figure 28 donne $x^{\gamma} \approx 6,4$ pour $x = 3,75$ :

$\tau = 3,75 p_{2} \approx 1 \times 6,4 = 6,4 bar$

$\square$

**Commentaire du correcteur.** Le calcul de $\tau$ se fait sans calculatrice : $26,25/7 = 3,75$ exactement (car $7 \times 3,75 = 26,25$) — le sujet a manifestement choisi les valeurs pour cela, et une division
approchée est ici inutile. L'usage de la Figure 28 est imposé par le contexte (calculatrices interdites) :
tenter $3,75^{1,4}$ « à la main » est une perte de temps. Enfin, le résultat mérite un commentaire : $6,4$ bar
est cohérent avec la pression maximale de service des muscles ( $6$ bar, Tableau 3) et avec le seuil «
pression $> 6$ bar » du diagramme d'états — la conception est bien dimensionnée, et le dire prouve
que l'on relie les parties du sujet.

**Question 46**

**Stratégie.** Combiner la loi des gaz parfaits et la loi de Laplace pour éliminer les volumes.
**Rédaction.** Le nombre de moles $n$ enfermé dans le cylindre est constant pendant la compression,
donc $\frac{p_{1}V_{1}}{T_{1}} = \frac{p_{2}V_{2}}{T_{2}}$, soit

$\frac{T_{2}}{T_{1}} = \frac{p_{2}V_{2}}{p_{1}V_{1}} = \tau^{\gamma} \times \frac{V_{2}}{V_{1}} = \tau^{\gamma} \times \frac{1}{\tau},$

$\gamma-1$
$\frac{T_{2} = T_{1} \tau}{\gamma-1}$

Application numérique : la Figure 28 donne $x \approx 1,70$ pour $x = 3,75$, donc

$T_{2} \approx 293,15 \times 1,70 \approx 4,98 \times 10^{2} K, \theta_{2} = T_{2} - 273,15 \approx 2,2 \times 10^{2} \circ C.$

$\circ$
$\frac{T_{2} \approx 498 K \approx 225 C}{le : 225 \circ C dépasse très}$

**Le refroidisseur est indispensab** largement la température ambiante
admissible des composants aval (les muscles DMSP sont donnés pour $-5$ à $+60 \circ C$, Tableau 3),
dégraderait les joints et les tuyaux, et empêcherait le sécheur de fonctionner (la vapeur d'eau ne
condense pas à chaud). Il permet en outre d'augmenter la masse d'air stockée à pression donnée
dans l'accumulateur. $\square$

**Commentaire du correcteur.** Le point de méthode est l'élimination des volumes : écrire
$T_{2}/T_{1} = (V_{1}/V_{2})^{\gamma-1}$ directement, sans passer par $pV = nRT$, est admis mais la question dit «
montrer que », donc la démonstration est attendue. Deux pièges numériques : convertir correctement
kelvins et degrés Celsius (l'énoncé demande explicitement les deux), et ne pas confondre $\tau^{\gamma} = 6,4$
avec $\tau^{\gamma-1} = 1,7$ sur la Figure 28, qui porte les deux courbes. La justification du refroidisseur doit être
technologique et non vague : citer la limite de $60 \circ C$ du catalogue est la meilleure réponse possible,
car elle s'appuie sur une donnée du sujet.

**Question 47**

**Stratégie.** Deux lectures de pente sur la Figure 29, l'une avant, l'autre après le coude à $4$ bar.
**Rédaction.** Première phase ( $1 \leq p < 4$ bar) : la courbe passe de $p = 1$ bar à $t = 0$ à $p = 4$ bar
à $t \approx 30$ s, d'où
$K_{p1} = \frac{4 - 1}{30 - 0} = 0,10 bar \cdot s^{-1}.$

Seconde phase ( $p \geq 4$ bar) : la courbe passe de $p = 4$ bar à $t \approx 30$ s à $p \approx 6,0$ bar à $t \approx 70$ s, d'où

$K_{p2} = \frac{6,0 - 4}{70 - 30} = 0,05 bar \cdot s^{-1}.$

$K_{p1} = 0,10 bar \cdot s^{-1}, K_{p2} = 0,05 bar \cdot s^{-1}$

$\square$

**Commentaire du correcteur.** L'erreur la plus fréquente est de calculer $K_{p2}$ en prenant l'origine
des temps à $t = 0$ au lieu de $t = 30$ s : on trouve alors $0,086$ au lieu de $0,05$, et le chronogramme
de Q48 devient faux. Il faut aussi voir pourquoi le remplissage ralentit : la relation de récurrence
$p_{n+1} = \frac{p2V2+pnV3}{V2+V3}$ donnée juste avant montre que l'incrément par cycle, $\frac{V2}{V2+V3}(p_{2} - p_{n})$, décroît
quand $p_{n}$ approche $p_{2}$ ; le modèle « deux droites » n'est qu'une linéarisation par morceaux de
cette convergence exponentielle. Signaler cette interprétation, en une phrase, est exactement le recul
attendu.

**Question 48**

**Stratégie.** Superposer trois informations : les événements du chronogramme (Marche, Arrêt, AU,
Acquittement, ouverture/fermeture des manodétendeurs), les états du diagramme d'états (Figure 30)
et les pentes $K_{p1}$, $K_{p2}$, $-K_{p3}$. Attention : quand la pompe fonctionne et que les manodétendeurs
sont ouverts, les deux effets se superposent.
**Rédaction.** Règles de construction :
— état **VEILLE** ou **ARRET URGENCE** : pompe à l'arrêt, $dp/dt = 0$ (manodétendeurs fermés);
— état **MISE EN PRESSION** : $dp/dt = +K_{p1} = 0,10$ si $p < 4$ bar, $+K_{p2} = 0,05$ si $p \geq 4$ bar;
— état **ATTENTE** : pompe arrêtée, $dp/dt = 0$;
— manodétendeurs **ouverts** : contribution $-K_{p3} = -0,025 bar \cdot s^{-1}$, qui s'ajoute à la précédente;
— transitions du **stm** : $p > 6$ bar $\Rightarrow$ ATTENTE; $p < 4$ bar $\Rightarrow$ MISE EN PRESSION (hystérésis
$4$– $6$ bar).
Chronologie obtenue (en prenant les instants lus sur le chronogramme : Marche à $t \approx 5$ s, manodétendeurs ouverts sur $[80;120]$, $[135;230]$ et $[300;340]$, AU à $t \approx 235$ s, acquittement à $t \approx 270$ s,
Arrêt à $t \approx 345$ s) :

$\frac{Intervalle (s) État Manod. dp/dt (bar\cdot s^{-1}) p (bar)}{0 \rightarrow 5 VEILLE fermés 0 1,0}$

$5 \rightarrow 35$ MISE EN PRESSION fermés $+0,10 1,0 \rightarrow 4,0$
$35 \rightarrow 75$ MISE EN PRESSION fermés $+0,05 4,0 \rightarrow 6,0$
$75 \rightarrow 80$ ATTENTE fermés $0 6,0$
$80 \rightarrow 120$ ATTENTE ouverts $-0,025 6,0 \rightarrow 5,0$
$120 \rightarrow 135$ ATTENTE fermés $0 5,0$
$135 \rightarrow 175$ ATTENTE ouverts $-0,025 5,0 \rightarrow 4,0$
$175 \rightarrow 230$ MISE EN PRESSION ouverts $+0,05 - 0,025 = +0,025 4,0 \rightarrow 5,4$
$230 \rightarrow 235$ MISE EN PRESSION fermés $+0,05 5,4 \rightarrow 5,6$
$235 \rightarrow 270$ ARRET URGENCE fermés $0 5,6$
$270 \rightarrow 278$ MISE EN PRESSION fermés $+0,05 5,6 \rightarrow 6,0$
$278 \rightarrow 300$ ATTENTE fermés $0 6,0$
$300 \rightarrow 340$ ATTENTE ouverts $-0,025 6,0 \rightarrow 5,0$
$340 \rightarrow 345$ ATTENTE fermés $0 5,0$
$345 \rightarrow$ VEILLE fermés $0 5,0$

$7$
Marche
$6$

$5$

)r $4$
a
b(
$p 3$ AU Arrêt
Acq.
$2$
manod. ouverts
$1$

$0$
$0 50 100 150 200 250 300 350$
$t$ (s)

**Figure 6** – Évolution de la pression dans l'accumulateur (les traits horizontaux pointillés matérialisent l'hystérésis $4$– $6$ bar du diagramme d'états).

$\square$

**Commentaire du correcteur.** C'est la question de synthèse de la partie E, et elle sanctionne
trois oublis. (i) **La superposition** : sur $[175;230]$ la pompe et les manodétendeurs fonctionnent
simultanément, la pente nette vaut $K_{p2} - K_{p3} = +0,025$ et non $-0,025$ ni $+0,05$. C'est le point le
plus discriminant. (ii) **L'hystérésis** du **stm** : le passage ATTENTE $\rightarrow$ MISE EN PRESSION se
fait à $4$ bar (et non à $6$), le retour à $6$ bar; sans elle on obtient un « broutage » du compresseur
autour d'un seuil unique, physiquement absurde. (iii) **L'arrêt d'urgence** gèle la pression (pompe
coupée) mais ne la fait pas chuter : le réservoir reste sous pression, ce qui est d'ailleurs un point de
sécurité à commenter (la soupape de sécurité et le manomètre de la Figure 26 sont là pour cela).
Enfin le chronogramme demandait aussi les lignes d'états : les indiquer sous forme de tableau, comme
ci-dessus, est plus lisible et tout aussi recevable qu'un tracé.
## Bilan

Le sujet parcourt exactement la démarche de l'ingénieur, du besoin à la validation :

$\frac{Partie Résultat quantitatif clé Exigence associée}{A C_{1} \approx 5,5 N\cdot m, C_{adm} = Id 1.1 — l'assistance est nécessaire}$

$2,3$ N $\cdot$ m, $C_{exo} \approx 3,2$ N $\cdot$ m
B $h = 4$ (modèle « tout pivot ») `Id 1.3.1`, `1.3.2` validées; `1.2.3.1` et
puis $h = 0$ avec deux cylindre- `1.2.3.2` validées
plan; $\beta \in [-52^{\circ};+52^{\circ}]$
C $R \leq 40$ mm; $K_{m} \approx 9,3 \cdot$ `Id 1.2.3.1`, `Id 1.2.2` (compliance via la rai-
$10^{-2}$ rad $\cdot$ ba $r^{-1}$, $\xi_{m} \approx 0,45$, deur $2P_{0}KR^{2}$)
$\omega_{m} \approx 6,5$ rad $\cdot s^{-1}$
D $K_{mano} = 1,2$ bar $\cdot V^{-1}$ ; $\omega_{0dB} =$ `Id 1.4.2.1` et `1.4.2.2` exigent un P $I^{2}$ ; seule
$90$ rad $\cdot s^{-1}$, $K_{i2} \approx 3 \cdot 10^{2}$ `Id 1.4.1.3` échoue si $K_{i2}$ est doublé
E $\tau = 3,75$, $p_{2} \approx 6,4$ bar, $T_{2} \approx$ `Id 2.1.1` (pression $4$– $6$ bar) et nécessité du
$225 \circ$ C; $K_{p1} = 0,10$, $K_{p2} =$ refroidisseur
$0,05$ bar $\cdot s^{-1}$

**Trois réflexes à retenir de cette épreuve.**
1. Toujours conclure sur l'exigence. Presque une question sur trois se termine par « l'exigence `Id`
`x.y` est-elle validée? ». Un résultat numérique sans phrase de conclusion perd systématiquement
une partie des points; la phrase attendue compare une valeur calculée à un seuil du diagramme
des exigences et tranche.
2. Vérifier chaque résultat par un cas particulier. $\lambda_{1}(\alpha = 0) = L_{b} + L_{g}$, $\tau_{ma} = f/k$ cohérent avec
(D.5), $p_{2} = 6,4$ bar cohérent avec le seuil du `stm` : le sujet est truffé de ces contrôles croisés, qui
coûtent trente secondes et sauvent des questions entières.
3. Faire les applications numériques. L'énoncé y consacre un paragraphe entier en page 5 et propose
une méthode d'approximation. Une expression littérale juste laissée sans application numérique
n'atteint jamais la note maximale dans cette épreuve.
