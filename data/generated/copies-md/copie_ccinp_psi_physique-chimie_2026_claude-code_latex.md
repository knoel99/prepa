# CCINP 2026 — Physique-chimie — Filière PSI

« Semi-conducteurs et convertisseurs de puissance »

Copie rédigée

Session 2026 — durée 4 heures — calculatrices interdites
## Fil directeur et carte stratégique

Le sujet suit un composant de l'électronique de puissance depuis sa matière première jusqu'à son
environnement électromagnétique. La **partie I** fabrique le semi-conducteur : on y dope un substrat
de silicium par diffusion de phosphore, ce qui donne un exercice classique et complet sur la loi de Fick,
le bilan de particules et la solution auto-similaire $C \propto t^{-1/2} exp(-x^{2}/4Dt)$, exploitée numériquement
sur une figure. La **partie II** justifie, par un calcul de thermochimie à trois lignes, pourquoi le silicium
n'existe dans la nature que sous forme de silice. La **partie III** est le cœur de l'épreuve : un circuit
$RLC$ du second ordre lu sur des courbes (réponses indicielles et régime sinusoïdal forcé), puis le
dimensionnement complet d'un hacheur parallèle (élévateur). La **partie IV** traite l'effet de peau,
de l'équation de diffusion du champ jusqu'au bilan énergétique de Poynting, et boucle avec la partie
I : c'est la même équation aux dérivées partielles.

**Structure et ordre de traitement conseillé.** Les quatre parties sont annoncées indépendantes
et le sont réellement; à l'intérieur, en revanche, les questions s'enchaînent fortement (Q19 puis Q21
conditionnent Q22 et Q24; Q26 puis Q27 conditionnent tout le reste de la partie IV). Un ordre
efficace :

1. **Partie II** (Q9–Q12) : quatre questions de cours et d'application numérique directe, une demipage, à faire en premier pour sécuriser des points.
2. **Partie I** (Q1–Q8) : Q1 à Q4 sont du cours pur; Q5 et Q6 sont deux calculs courts; Q7 et Q8
sont des lectures graphiques, à ne surtout pas sauter.
3. **Partie IV** (Q25–Q36) : très linéaire, chaque question découle de la précédente. Q34 à Q36
forment un bilan de Poynting qui se recoupe lui-même : les deux expressions finales doivent être
identiques, c'est une auto-vérification gratuite.
4. **Partie III** (Q13–Q24) : la plus longue et la plus discriminante. Q15 (question « d'autonomie »)
et Q22–Q24 (dimensionnement avec approximations à justifier) sont les endroits où se creusent
les écarts.

**Points de vigilance repérables dès la lecture.** Le substrat occupe le demi-esp e $x > 0$ (figure
1) : l'intégrale de normalisation de Q5 est sur $[0,+\infty[$, et la donnée $\int_{0}^{+\infty}e^{-u^{2}}du = \surd^{\frac{ac}{\pi}}/2$ le confirme.

Le hacheur de la figure 6 est un hacheur parallèle (élévateur) : $E > U$, donc $E = U/(1 - \alpha)$ et non
$E = \alpha U$. Enfin les calculatrices sont interdites : toutes les données numériques sont calibrées pour
un calcul à la main (le sujet fournit même $182 \times 298 = 54236$).

## Partie I — Dopage des semi-conducteurs
### Q1.

**Stratégie.** Question de cours : on énonce la loi phénoménologique de Fick sous forme vectorielle,
on la projette sur $\vec{e}_{x}$ puisque le problème est unidimensionnel, et on déduit les unités de chaque
grandeur en imposant l'homogénéité de la relation.
**Rédaction.** La loi de Fick relie le vecteur densité de courant de particules au gradient de
concentration :
$\vec{\jmath}(x,t) = -D -g-ra\rightarrow dC(x,t)$ soit ici $j(x,t) = -D \frac{\partial C}{\partial x}(x,t)$

le signe $-$ traduisant que la diffusion transporte les particules des zones concentrées vers les zones
diluées.
Unités : $C$ est un nombre d'atomes par unité de volume, donc s'exprime en $m^{-3}$ (ici, sur la
figure 2, en atome $\cdot\mu m^{-3}$); $j$ est un nombre d'atomes traversant l'unité de surface par unité de
tem $\cdot s^{-1}$. L'homogénéité impose alors $[D] = [j][x]/[C] = m^{-2}s^{-1} \cdot m \cdot m^{3}$, c'est-à-
$\frac{ps, donc en m^{-2}}{[D] = m^{2} \cdot s^{-1}}$
dire . $\square$

**Commentaire du correcteur.** Trois fautes se rencontrent couramment ici : oublier le signe $-$
(qui n'est pas cosmétique : c'est lui qui rend la diffusion irréversible et l'équation Q3 bien posée);
écrire un gradient là où le sujet demande explicitement la composante $j(x,t)$; et donner $D$ en $m^{2} \cdot s$
ou $m \cdot s^{-1}$. La question demande de préciser les unités : il faut les trois, $C$, $j$ et $D$, et non seulement
celle de $D$.
### Q2.

**Stratégie.** On effectue un bilan de particules sur un système fermé bien défini : la tranche de
substrat comprise entre les abscisses $x$ et $x+dx$, de section droite $S$ perpendiculaire à $(Ox)$. L'énoncé
précise qu'il n'y a ni apparition ni disparition d'atomes : le bilan ne comporte donc aucun terme de
source.

substrat de silicium, section droite $S$

$j(x,t)S j(x + dx,t)S$

$S dx$

$x$
$O x x + dx$

**Figure 1** – Système fermé du bilan de particules : tranche de substrat entre $x$ et $x+dx$. Les atomes
de phosphore entrent par la face $x$ et sortent par la face $x + dx$.

**Rédaction.** Le système est la tranche de substrat $\{x^{\prime} \in [x,x+dx]\}$, de section droite $S$ ; on note
$N(t)$ le nombre d'atomes de phosphore qu'elle contient. La diffusion n'ayant lieu que selon $(Ox)$, les
faces latérales ne sont traversées par aucun flux, et

$N(t) = C(x,t)S dx.$

Pendant $dt$, il entre $j(x,t)S dt$ atomes par la face $x$ et il en sort $j(x + dx,t)S dt$ par la face $x + dx$.
Comme il n'y a ni création ni destruction d'atomes de phosphore dans le substrat :
$\frac{\partial C}{\partial t}(x,t)S dxdt = \bigl[j(x,t) - j(x + dx,t)\bigr]S dt = -\frac{\partial j}{\partial x}(x,t)S dxdt.$

En simplifiant par $S dxdt /= 0$ :
$\frac{\partial C}{\partial t}(x,t) + \frac{\partial j}{\partial x}(x,t) = 0$

c'est l'équation locale de conservation du nombre de particules à une dimension. $\square$

**Commentaire du correcteur.** Le sujet impose de préciser le système : une copie qui écrit
directement l'équation de conservation sans définir la tranche, sa section et l'absence de flux latéral
ne répond pas à la question posée. Deux erreurs de signe guettent : inverser entrée et sortie, et
confondre $j(x + dx) - j(x) = +\frac{\partial j}{\partial x}dx$ avec son opposé. Le contrôle est immédiat : si $j$ croît avec $x$,
il sort plus qu'il n'entre et $C$ doit diminuer, ce que traduit bien le signe obtenu.
### Q3.

**Stratégie.** On injecte la loi de Fick (Q1) dans l'équation de conservation (Q2). La seule précaution est l'uniformité de $D$, qui autorise à le sortir de la dérivée spatiale.
**Rédaction.** Le substrat est homogène : $D$ est uniforme. En reportant $j = -D \partial C/\partial x$ (question
Q1) dans le bilan de la question Q2 :

$\frac{\partial C}{\partial t} + \frac{\partial}{\partial x}\bigl(-D\frac{\partial C}{\partial x}\bigr) = 0 =\Rightarrow \frac{\partial C}{\partial t}(x,t) = D \frac{\partial^{2}C}{\partial x^{2}}(x,t)$

C'est l'équation de la diffusion (ou équation de Fick), formellement identique à l'équation de la
chaleur. $\square$

**Commentaire du correcteur.** Rien de subtil, à condition de dire que $D$ est uniforme avant
de le sortir de $\partial/\partial x$ : c'est exactement le type de justification d'une ligne qui distingue une copie
soignée. On notera que l'équation obtenue n'est pas invariante par $t \mapsto -t$ : la diffusion est un
phénomène irréversible, contrairement à la propagation d'onde de la partie IV — remarque qui sera
réutilisée en Q28.
### Q4.

**Stratégie.** L'équation de diffusion ne contient qu'un seul paramètre, $D$, dont la dimension est
$L^{2}T^{-1}$ (Q1). Il n'existe donc qu'une seule combinaison homogène à une longueur construite sur $D$
et une durée : l'analyse dimensionnelle est immédiate et sans ambiguïté.
**Rédaction.** Notons $L_{c}$ et $\tau_{c}$ la longueur et la durée caractéristiques du phénomène. Dans l'équation $\partial_{t}C = D \partial_{x}^{2}C$, les deux membres ont pour ordre de grandeur $C/\tau_{c}$ et $D C/L_{c}^{2}$. En les égalant,
et les coefficients adimensionnés étant de l'ordre de l'unité :

$\sqrt{D\tau_{c}} 2$
$\frac{C}{\tau_{c}} \sim \frac{DC}{L^{2}} =\Rightarrow L_{c} \sim$ soit $\tau_{c} \sim \frac{L_{c}}{D}.$

$c$
La relation n'est pas linéaire : doubler la profondeur dopée exige de quadrupler la durée du traitement
thermique. La diffusion est un mode de transport lent aux grandes échelles. $\square$
$\surd$
**Commentaire du correcteur.** La conclusion « en » est le résultat que la question cherche;
l'écrire sans commentaire suffit à peine, l'interpréter (transport lent, loi non linéaire) est ce qui est
attendu d'un candidat de PSI. Erreur classique : écrire $L_{c} \sim D\tau_{c}$ ou $L_{c} \sim D/\tau_{c}$, qui ne sont pas
homogènes — le réflexe est de vérifier avec $[D] = m^{2} \cdot s^{-1}$ avant d'encadrer.
### Q5.

**Stratégie.** La conservation du nombre d'atomes de phosphore est la seule condition disponible
pour fixer $\alpha$ : à tout instant $t > 0$, tous les atomes initialement déposés sur le plan $x = 0$ se retrouvent

dans le substrat, c'est-à-dire dans le demi-espace $x > 0$ (figure 1). On écrit donc que l'intégra de
$C$ sur $[0,+\infty[$, par unité d'aire du plan $x = 0$, vaut $\sigma$, et on utilise la donnée $\int_{0}^{+\infty} e^{-u^{2}}du = \surd^{\frac{le}{\pi}}/2$.

**Rédaction.** Considérons un cylindre de substrat de section droite unité, d'axe $(Ox)$, s'appuyant
sur le plan $x = 0$. Il contient à $t = 0$ exactement $\sigma$ atomes de phosphore. Comme il n'y a ni apparition
ni disparition d'atomes et que le substrat occupe le demi-espace $x > 0$, il en contient encore $\sigma$ à tout
instant $t > 0$ :
$\int_{0}^{+\infty} C(x,t)dx = \sigma$ pour tout $t > 0.$

Calculons cette intégrale avec le changement de variable $u = \surd_{\frac{x}{Dt}}$, de classe $\mathcal{C}^{1}$ et strictement
$\sqrt{Dt} 2$
croissant de $[0,+\infty[$ sur $[0,+\infty[$, avec $dx = 2 du$ :
$\sqrt{\pi}\surd$
$\sqrt{Dt}_{-\frac{x2}{4Dt}}\sqrt{Dt}_{-u^{2}}\sqrt{\pi D}\surd$
$\int_{0}^{+\infty} \frac{\alpha}{t} e dx = \frac{\alpha}{t} \cdot 2 \int_{0}^{+\infty} e du = \sqrt{2}\frac{\alpha}{t} \cdot 2 \cdot = \alpha .$

Le résultat est bien indépendant de $t$, ce qui confirme la cohérence de la solution admise avec la
conservation. L'identification donne
$\alpha = \surd_{\frac{\sigma}{\pi D}}$

$-_{2} \sqrt{\pi D} -_{1/2} -_{3} 1_{/2} \surd -_{3}$
Vérification dimensionnelle : $[\sigma] = m$ et $[ ] = m \cdot s$ , donc $[\alpha] = m \cdot s$ , et $[\alpha/ t] = m$
est bien une concentration. $\square$

**Commentaire du correcteur.** Le piège est le domaine d'intégration. $\surd$ Le profil $C(x,t)$ est une
gaussienne, et le réflexe « gaussienne $\Rightarrow$ intégrale sur $\mathbb{R}$ » conduit à $\alpha = \sigma/(2 \pi D)$, faux d'un facteur
2 : la figure 1 montre que le substrat n'existe que pour $x > 0$, et la donnée fournie par l'énoncé est
justement $\int_{0}^{+\infty}$ et non $\int_{-\infty}^{+\infty}$. Deuxième point : il faut dire pourquoi l'intégrale vaut $\sigma$ (conservation)
et non l'affirmer; troisième point, la vérification que le résultat ne dépend pas de $t$ est la preuve que
la démarche est cohérente, elle mérite une ligne.
### Q6.

**Stratégie.** La définition de $p$ est une équation en $x$ que l'on résout directement, l'exponentielle
étant injective. On confronte ensuite le résultat à la loi d'échelle de Q4.
$\surd$
**Rédaction.** Par définition, $C(0,t) = \alpha/ t$, donc

$C(p,t) = \frac{1}{e} C(0,t) \Leftarrow\Rightarrow \surd\frac{\alpha}{t} exp\bigl(-\frac{p^{2}}{4Dt}\bigr) = \frac{1}{e} \cdot \surd\frac{\alpha}{t} \Leftarrow\Rightarrow exp\bigl(-\frac{p^{2}}{4Dt}\bigr) = e^{-1}.$

L'exponentielle réelle étant injective, $\frac{p^{2}}{4Dt} = 1$, et comme $p > 0$ :

$\sqrt{Dt}$
$p(t) = 2$

$\sqrt{D\tau_{c}}$
Ce résultat est cohérent avec la question Q4 : on retrouve exactement la loi d'échelle $L_{c} \sim$ ,
avec un coefficient adimensionné égal à $2$, effectivement de l'ordre de l'unité comme l'admettait
l'énoncé. $\square$

**Commentaire du correcteur.** La question comporte deux demandes; la seconde (« ce résultat
est-il cohérent? ») rapporte autant que la première et se traite en une phr $\surd$ ase — l'oublier est un
gaspillage. Attention à ne pas simplifier trop vite $C(0,t)$ : c'est le facteur $\alpha/ t$ qui disparaît, pas $\alpha$
seul.

### Q7.
$\surd$
**Stratégie.** Deux e $\surd$ ffets se combinent quand $t$ croît : l'ordonnée à l'origine $C(0,t) = \alpha/ t$ décroît,
et la profondeur $p = 2 Dt$ croît. Chacun suffit à trancher, et $\surd$ les deux donnent le même classement;
on peut de plus contrôler quantitativement avec la loi en $1/ t$.

$300$
courbe **c** : $t = 1$ h
$3$) courbe **b** : $t = 2$ h
$-$ courbe **a** : $t = 5$ h
$\cdot\mu$ m $200$

e
m
ot
a(
$)t C(0)/e \simeq 100$
$, 100$
$(x$
$C$
$p \simeq 5,4 \mu$ **m**
$0$
$0 1 2 3 4 5 6 7 8 9 10$
abscisse $x$ ( $\mu$ m)

**Figure 2** – Profils de concentration de la figure 2 et lecture de la profondeur de diffusion $p$ sur la
courbe **c**. Plus $t$ est grand, plus le profil est bas et étalé.

$\surd$
**Rédaction.** L'ordonnée à l'origine vaut $C(0,t) = \alpha/ t$ : elle est décroissante en $t$. Le classement
des ordonnées à l'origine lues sur la figure 2 ( $\mathbf{c} \simeq 270$, $\mathbf{b} \simeq 190$, $\mathbf{a} \simeq 120$ atome $\cdot\mu m^{-3}$) donne donc
immédiatement
$\mathbf{c} : t = 1 h ; \mathbf{b} : t = 2 h ; \mathbf{a} : t = 5 h.$
$\sqrt{Dt}$
Ce classement est confirmé par la largeur des profils : $p = 2$ croît avec $t$, et c'est bien la courbe **c**
qui décroît le plus vite (e $\surd$ lle est presque nulle en $x = 10 \mu$ m) tandis que **a** est la plus étalée. Contrôle
quantitatif : la loi en $1/ t$ prévoit, à partir de $C(0,1h) \simeq 270$,

$27 27$
$C(0,2h) = \surd_{\frac{0}{2}} \simeq 191$ et $C(0,5h) = \surd_{\frac{0}{5}} \simeq 121,$

valeurs en excellent accord avec les ordonnées à l'origine des courbes **b** et **a**. $\square$

**Commentaire du correcteur.** Une réponse brute (« c'est c $\surd$, b, a ») sans argument n'est pas
une réponse : il faut nommer le critère utilisé. Le contrôle en $1/ t$ ne coûte que deux divisions et
transforme une identification plausible en identification prouvée; c'est le genre de vérification qui
rassure un correcteur. Le contresens à éviter est de raisonner comme pour une onde qui se propage
(« le maximum avance ») : ici le maximum reste en $x = 0$, il s'affaisse.
### Q8.

**Stratégie.** On dispose d'une définition opératoire de $p$ (Q6) et d'une courbe à l'éch $\surd$ elle : on
lit sur la courbe **c** l'abscisse où la concentration est divisée par $e$, puis on inverse $p = 2 Dt$. Les
calculatrices étant interdites, on utilise $e \simeq 2,7$ comme l'y invite l'énoncé.

**Rédaction.** La courbe **c** correspond à $t = 1 h = 3600 s$ (question Q7) et son ordonnée à l'origine
est $C(0,t) \simeq 270$ atome $\cdot\mu m^{-3}$. La profondeur de diffusion $p$ est l'abscisse pour laquelle

$C(p,t) = \frac{C(0,t)}{e} \simeq \frac{270}{2,7} = 100$ atome $\cdot \mu m^{-3}.$

La lecture graphique sur la courbe **c** donne $p \simeq 5,4 \mu m$ (la courbe **c** coupe la droite $C = 100$ un peu
avant $x = 5,5 \mu$ m).
$\sqrt{Dt}$
D'après la question Q6, $p = 2$ , donc $D = \frac{p^{2}}{4t}$ :

$D = \frac{(5,4 \times 10^{-6})^{2}}{4 \times 3600} = \frac{29 \times 10^{-12}}{1,44 \times 10^{4}} =\Rightarrow D \simeq 2 \times 10^{-15} m^{2} \cdot s^{-1}$

Vérification de cohérence sur un autre point de la même courbe : avec cette valeur, $p^{2} = 4Dt \simeq$
$29 \mu m^{2}$, donc $C(10 \mu m) = 270e^{-100/29} \simeq 270e^{-3,4} \simeq 9$ atome $\cdot\mu m^{-3}$, ce que confirme la figure.
L'ordre de grandeur $10^{-15} m^{2} \cdot s^{-1}$ est caractéristique de la diffusion en phase solide, extrêmement
lente devant la diffusion en phase liquide ( $\sim 10^{-9} m^{2} \cdot s^{-1}$) ou gazeuse ( $\sim 10^{-5} m^{2} \cdot s^{-1}$). $\square$

**Commentaire du correcteur.** Trois pièges numériques, tous coûteux. (i) Les abscisses sont
en micromètres : oublier le facteur $10^{-6}$ — donc $10^{-12}$ après élévation au carré — fait perdre douze
ordres de grandeur. (ii) $t$ doit être converti en secondes ( $1 h = 3600 s$) si l'on veut $D$ en $m^{2} \cdot s^{-1}$.
(iii) La relation utilisée est $D = p^{2}/(4t)$ et non $p^{2}/t$ : le facteur 4 vient directement de Q6. Une
lecture entre $5$ et $6 \mu$ m est parfaitement acceptable; ce qui ne l'est pas, c'est de ne pas indiquer
comment on a lu. Terminer par un ordre de grandeur commenté est un vrai plus : c'est la marque
d'un candidat qui contrôle son résultat.
## Partie II — Forme stable du silicium dans la nature
### Q9.

**Stratégie.** On établit la configuration électronique du silicium dans son état fondamental à
partir de $Z = 14$ (règle de Klechkowski, principe de Pauli), puis on lit la période sur le nombre
quantique principal maximal et la colonne sur le nombre d'électrons de valence.

1 2 $\cdot\cdot\cdot$ 13 14 15 16 17 18

$n = 1$ H He

$n = 2$ Li Be $\cdot\cdot\cdot$ B C N O F Ne

$n = 3$ Na Mg $\cdot\cdot\cdot$ Al Si P S Cl Ar $\leftarrow$ période 3

colonne 14

**Figure 3** – Position du silicium ( $Z = 14$) dans la classification périodique : troisième période,
quatorzième colonne, sous le carbone et à gauche du phosphore utilisé comme dopant en partie I.

**Rédaction.** Pour $Z = 14$, la configuration électronique de l'état fondamental est

$Si : 1s^{2} 2s^{2} 2p^{6} 3s^{2} 3p^{2}.$

Le nombre quantique principal le plus élevé occupé est $n = 3$ : le silicium appartient à la **troisième**
**période**. Sa couche de valence $3s^{2}3p^{2}$ compte $4$ électrons et le dernier électron est placé dans une
sous-couche $p$ : l'élément appartient au bloc $p$, dans la **quatorzième colonne** (colonne du carbone).

Si : période 3, colonne 14 (bloc $p$, famille du carbone)

Le silicium possède donc quatre électrons de valence, ce qui explique sa structure tétravalente de
type diamant — et le fait que le phosphore (colonne 15, un électron de valence de plus) constitue
un dopant de type $n$, comme dans la partie I. $\square$

**Commentaire du correcteur.** La colonne se compte en numérotation moderne de 1 à 18 :
répondre « colonne IV » (ancienne notation) est toléré si l'on précise, mais « colonne 4 » est faux,
car la colonne 4 est celle du titane. La faute réellement sanctionnée est de donner une position sans
écrire la configuration électronique qui la justifie : la question porte sur le raisonnement autant que
sur le résultat.
### Q10.

**Stratégie.** L'enthalpie standard de réaction s'obtient par la loi de Hess à partir des enthalpies
standard de formation, avec les coefficients stœchiométriques algébriques. Les corps simples dans
leur état standard de référence ont une enthalpie de formation nulle, ce que confirment les données.
**Rédaction.** La loi de Hess appliquée à la réaction (1) $Si_{(s)} + O_{2(g)} = SiO_{2(s)}$ donne

$\Delta_{r}H_{1}^{\circ} = \Delta_{f}H^{\circ}\bigl(SiO_{2(s)}\bigr) - \Delta_{f}H^{\circ}\bigl(Si_{(s)}\bigr) - \Delta_{f}H^{\circ}\bigl(O_{2(g)}\bigr) = -877,4 - 0 - 0$

$\circ -1$
$\frac{\Delta_{r}H_{1} = -877,4 kJ \cdot mol}{thermique. Menée à pression}$

$\Delta_{r}H_{1}^{\circ} < 0$ : la réaction (1) est **exo** constante, l'oxydation du silicium
libère de la chaleur vers l'extérieur, et ce en très grande quantité (près de $900 kJ$ par mole de silicium
oxydé). $\square$

**Commentaire du correcteur.** Question de contrôle, réussie par presque toutes les copies. Deux
vigilances tout de même : $Si_{(s)}$ et $O_{2(g)}$ sont les états standard de référence de leurs éléments, leur
enthalpie de formation est nulle par définition — le dire vaut mieux que de recopier les zéros; et le
mot « exothermique » doit être relié explicitement au signe de $\Delta_{r}H^{\circ}$, pas asséné.
### Q11.

**Stratégie.** Même structure de calcul avec les entropies molaires standard absolues (qui, elles,
ne sont pas nulles pour les corps simples : le troisième principe n'annule l'entropie qu'à $0 K$). La
prévision du signe repose sur la variation de quantité de matière gazeuse.

**Rédaction.**

$\Delta_{r}S_{1}^{\circ} = S^{\circ}\bigl(SiO_{2(s)}\bigr) - S^{\circ}\bigl(Si_{(s)}\bigr) - S^{\circ}\bigl(O_{2(g)}\bigr) = 41,8 - 18,8 - 205,0$

$\Delta_{r}S_{1}^{\circ} = -182,0 J \cdot K^{-1} \cdot mol^{-1}$

Ce signe était **prévisible**. L'entropie molaire d'un gaz est très supérieure à celle d'une phase condensée (ici $205$ contre $19$ et $42 J \cdot K^{-1} \cdot mol^{-1}$), car le désordre moléculaire y est bien plus grand. Or
la réaction (1) consomme une mole de gaz et n'en produit aucune : $\Delta n_{gaz} = 0 - 1 = -1 < 0$. Le
désordre du système diminue, donc $\Delta_{r}S_{1}^{\circ} < 0$. $\square$

**Commentaire du correcteur.** La justification doit porter sur la variation de la quantité de
mmaatisièérechgoauzeeudsèes, sqeuu'luncreitrèéraecfitiaobnleco: ncosemrvpetelrelnesommborleesdteotmaloelses( $2$ d $\rightarrow$ e g $1$ a)z.dEonrrneeuircidleacbaolcnunlefcroéqnucleunstieon:

oublier l'entropie du silicium solide, ou additionner au lieu de retrancher les réactifs.
### Q12.

**Stratégie.** Le critère d'évolution est le signe de l'enthalpie libre de réaction; on calcule d'abord
$\Delta_{r}G_{1}^{\circ}(T) = \Delta_{r}H_{1}^{\circ} - T\Delta_{r}S_{1}^{\circ}$ (les grandeurs standard étant supposées indépendantes de $T$), ce qui
donne $K^{\circ}$, puis on compare $K^{\circ}$ au quotient de réaction initial, calculé avec la pression partielle de
$O_{2}$ dans l'atmosphère. La donnée $182 \times 298 = 54236$ est fournie précisément pour ce calcul.

**Rédaction.** À $T = 298 K$ :

$\Delta_{r}G_{1}^{\circ}(298) = \Delta_{r}H_{1}^{\circ} - T \Delta_{r}S_{1}^{\circ} = -877400 - 298 \times (-182,0) = -877400 + 54236 J \cdot mol^{-1},$

$\circ -1$
L $2,$ a $48$ co $\times$ ns $1$ t $0a_{3}$ nt $J$ e $\cdot$ t $m$ he $o$ r $l_{-}m_{1}$ o:dynamique $d^{\frac{\Delta_{r}G_{1}(298) \simeq -823 kJ \cdot mol}{\circ \bigl(}}$'équilibre vaut $K = exp - \Delta_{r}G_{1}^{\circ}/RT\bigr)$, avec $RT \simeq 8,31 \times 298 \simeq$

$lnK^{\circ} = \frac{823 \times 10^{3}}{2,48 \times 10^{3}} \simeq 3,3 \times 10^{2} =\Rightarrow K^{\circ} \simeq e^{332} \sim 10^{144}.$

Comparons au quotient de réaction. Les phases condensées $Si_{(s)}$ et $SiO_{2(s)}$ sont pures : leur activité
vaut 1. Sous $P = P_{atm} = 10^{5}$ Pa avec $20 \%$ de dioxygène, $P_{O2} = 0,20P^{\circ}$ et

$Q_{r} = \frac{1}{a_{O2}} = \frac{P^{\circ}}{P_{O2}} = 5 \ll K^{\circ}.$

Donc $\Delta_{r}G_{1} = RT ln(Q_{r}/K^{\circ}) \ll 0$ : la réaction évolue dans le sens direct jusqu'à épuisement
du silicium (le dioxygène étant en très large excès dans l'atmosphère). La réaction (1) est donc
**quantitative** (totale) : à $298 K$, le silicium ne peut exister à l'air libre, il est intégralement oxydé
en silice — c'est bien sous la forme $SiO_{2}$ (quartz, sable) que le silicium se rencontre dans la nature.
Pour obtenir du silicium libre, il faut donc réaliser la réaction inverse, dont l'enthalpie libre
standard vaut $+823 kJ \cdot mol^{-1}$ : elle n'est en aucun cas spontanée et doit être forcée par un apport
d'énergie électrique. L'opération d'électrométallurgie à mettre en œuvre est une **électrolyse** : dans
un électrolyseur, on impose un courant qui provoque la **réduction** de $Si^{IV}$ (silice fondue ou dissoute
détaannstudnégbaagiénàdle'asneolsdef.ondus) en $Si_{(s)}$ à la **cathode**, selon $SiO_{2} + 4e^{-} \rightarrow Si + 2O^{2-}$, le dioxygène

Réaction quantitative; obtention de Si par **électrolyse** (réduction cathodique de la silice).

$\square$

**Commentaire du correcteur.** La question contient trois demandes : le calcul, la conclusion sur
l'avancement, l'opération d'électrométallurgie. Le classement « négligeable / quantitative / partielle »
appelle le critère usuel ( $K^{\circ} > 10^{4}$ : quantitative; $K^{\circ} < 10^{-4}$ : négligeable; entre les deux : équilibre
partiel) : ici l'écart est tel qu'aucune ambiguïté n'est possible. L'erreur de signe sur $-T\Delta_{r}S^{\circ}$ est la
plus fréquente : $\Delta_{r}S^{\circ}$ étant négatif, le terme $-T\Delta_{r}S^{\circ}$ est positif et diminue la valeur absolue de $\Delta_{r}G^{\circ}$
— ce que la donnée $182\times298 = 54236$ permet de vérifier sans calculatrice. Enfin, l'électrométallurgie
désigne l'obtention d'un élément par voie électrolytique : répondre « carboréduction » (procédé
industriel réel au four à arc) ne répond pas à la question posée, qui impose le cadre électrochimique.
## Partie III — Circuit RLC et hacheurs parallèles

III.1 — Circuit RLC
### Q13.

**Stratégie.** Le montage est un filtre $LC$ chargé par $R$; $U_{s}$ est la tension commune au condensateur
et au conducteur ohmique. On écrit une loi des mailles sur la maille d'entrée et une loi des nœuds au
nœud de sortie, puis on élimine le courant dans la bobine. Les conventions sont fixées sur le schéma
ci-dessous.

$i L$

$i_{C} i_{R}$
$U_{e} C R U_{s}$

**Figure 4** – Circuit $RLC$ de la figure 3 avec les conventions retenues : $i$ traverse la bobine, $i_{C}$ et $i_{R}$
sont orientés en convention récepteur pour $C$ et $R$.

**Rédaction.** Notons $i$ l'intensité traversant la bobine, orientée de l'entrée vers la sortie. La loi
des mailles sur la maille d'entrée, la bobine étant idéale, s'écrit

$U_{e} = L\frac{di}{dt} + U_{s}.$ (a)

La loi des nœuds au nœud supérieur de sortie donne, $C$ et $R$ étant en convention récepteur sous la
même tension $U_{s}$ :
$i = i_{C} + i_{R} = C \frac{dU_{s}}{dt} + \frac{U_{s}}{R}.$ (b)

En reportant (b) dans (a) :

$U_{e} = L\frac{d}{dt}\bigl(C \frac{dU_{s}}{dt} + \frac{U_{s}}{R}\bigr) + U_{s} = LC \frac{d U_{s}}{dt^{2}}^{2} + \frac{L}{R} \frac{dU_{s}}{dt} + U_{s}.$

En divisant par $LC$ :
$2$
$\frac{d U_{s}}{dt^{2}} + \frac{1}{RC} \frac{dU_{s}}{dt} + \frac{1}{LC}U_{s} = \frac{1}{LC}U_{e}.$

L'identification terme à terme avec la forme canonique $\ddot{U}_{s} + \frac{\omega0}{Q}\dot{U}_{s} + \omega_{0}^{2}U_{s} = \omega_{0}^{2}U_{e}$ donne $\omega_{0}^{2} = \frac{1}{LC}$

et $\frac{\omega_{0}}{Q} = \frac{1}{RC}$, d'où

$\surd$
$\omega_{0} = \surd_{\frac{1}{LC}} , Q = \omega_{0}RC = \surd_{\frac{RC}{LC}} = R \frac{C}{L}$

$\sqrt{L/C}$
Vérification : $Q$ est bien sans dimension, puisque est homogène à une résistance (impédance
caractéristique du circuit $LC$). $\square$

**Commentaire du correcteur.** Le facteur de qualité est ici $R$ et non $\frac{1}{R}$ : le
$\sqrt{C/L} \sqrt{L/C}$
conducteur ohmique est en parallèle, pas en série, et l'amortissement est d'autant plus faible que $R$
éedscutue $R$ girl $L$ aen $C$ sdtsd(éq'rouieuabnelsdite $R$ rl'lee $\rightarrow$ rrceo $\infty$ uurr,allanetpcidlruacsnucsito $C$ û $L$ t $C$ deuansne'sesdltaepllolauispdaaersmtinoeœrtIuiIIde,tsc, $Q$ acre $\rightarrow$ eqlul $\infty$ ei cd)o.éngÉtrcaarmdireienle'déeqQum1a4étmieotnoiQràe1ll5'ao.rfLdo'rraemuuutrnlee.

Le test de cohérence $R \rightarrow \infty$ prend cinq secondes et sécurise tout le reste.
### Q14.

**Stratégie.** La forme de la réponse indicielle est fixée par la position de $Q$ par rapport à $1/2$ :
pseudo-périodique si $Q > 1/2$, critique si $Q = 1/2$, apériodique si $Q < 1/2$. La courbe qui oscille est
donc celle de $Q = 3$; il reste à départager les deux réponses monotones, ce que fait la rapidité : à $\omega_{0}$
fixée, le régime critique est le plus rapide. On étaye ensuite par deux estimations quantitatives.

$1.5$

)
V( $1$

$s$
$U$
$0.5$ réponse **a** : $Q = 0,5$ (critique)
réponse **b** : $Q = 3$ (pseudo-périodique)
réponse **c** : $Q = 0,2$ (apériodique)
$0$
$0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5$
temps $t$ (s) $\cdot10^{-2}$

**Figure 5** – Les trois réponses indicielles des figures 4a, 4b, 4c, reconstruites avec la même pulsation
propre $\omega_{0} \sim 6 \times 10^{2} rad \cdot s^{-1}$ : dépassement de $60 \%$ pour $Q = 3$, montée la plus rapide sans
dépassement pour $Q = 0,5$, montée lente pour $Q = 0,2$.

**Rédaction.** L' $é_{2}$ q $\bigl($ uation c $\bigr)$ aractéristique associée à l'équation de Q13 est $r^{2} + \frac{\omega0}{Q}r + \omega_{0}^{2} = 0$, de
discriminant $\Delta = \omega_{0} \frac{1}{Q^{2}} - 4$ . Trois cas :

(i) $Q = 3 > 1/2$ : $\Delta < 0$, régime **pseudo-périodique**. La réponse oscille autour de la valeur
finale $1 V$ avec dépassement. Seule la figure **4b** présente des oscillations : elle correspond donc à
$Q = 3$. Contrôle quantitatif : pour un second ordre cteur d'amortissement $\xi = \frac{1}{2Q} = \frac{1}{6}$, le
4pubrne.mprieemr ideérpmasasxemimeunmt ràela $1$ t $+$ if v $0$ a$,5$ u $9$ t $\simeq D^{1}1,=6 Vexp$: $\bigl($ c'$-$ est $\pi\xi$ e$/$ x $\sqrt{35}$ ac $t^{\frac{de fa}{1 - \xi^{2}}}$ ement $\bigr)$ l $=$'or $e$ d $x$ o $p$ n $($ n$-$ é $\pi$ e$/$ d $\surd$ u p$)$ re $\simeq$ mi $ee^{-}r^{0}p^{,5}i^{3}$ c $\simeq$ de $0$ l$,$ a $59$ fi,gsuoriet

(ii) $Q = 1/2$ : $\Delta = 0$, régime **critique**. La réponse est monotone (racine double $r = -\omega_{0}$), et
c'est celle qui atteint le régime permanent le plus vite sans dépassement : $U_{s}(t) = 1-(1+\omega_{0}t)e^{-\omega0t}$.

(iii) $Q = 0,2 < \Delta > 0$, régime **apériodique**. Les deux racines sont réelles négatives,
$r_{1,2} = -\omega_{0}\bigl(\frac{1}{2Q} \mp \surd^{\frac{1/2 :}{- 1}}\frac{1}{4Q^{2}} \bigr)$, et c'est la racine la plus petite en valeur absolue, $r_{1} \simeq -0,21\omega_{0}$, qui

ipmlupsolsoenlga qleunete $1$ u$/$ r $\omega$ d.e l'établissement, avec un temps caractéristique $1/\vert r_{1}\vert \simeq 4,8/\omega_{0}$, presque cinq fois
$0$
Les figures 4a et 4c sont toutes deux monotones; comme les trois circuits ont la même $\omega_{0}$, c'est
la rapidité qui les départage : 4a atteint son régime permanent vers $t \simeq 10 ms$, 4c seulement vers
$t \simeq 40 ms$. Donc
4a $\leftrightarrow Q = 0,5 ;$ 4b $\leftrightarrow Q = 3 ;$ 4c $\leftrightarrow Q = 0,2.$

Vérification numérique de cohérence : sur la figure 4b, la pseudo-période vaut $T \simeq 10 ms$ (pics à $5$,
$15$ et $25 ms$), soit $\omega \simeq 6,3\times10^{2} rad \cdot s^{-1}$ et $\omega_{0} = \omega/\surd1 - \xi^{2} \simeq 6,4\times10^{2} rad \cdot s^{-1}$. Avec cette valeur,
le régime critique atteint $99 \%$ de sa valeur finale pour $\omega_{0}t \simeq 6,6$, soit $t \simeq 10 ms$ (accord avec 4a),
tandis que le régime apériodique de $Q = 0,2$ y parvient pour $t \simeq 5/\vert r_{1}\vert \simeq 38 ms$ (accord avec 4c). $\square$

**Commentaire du correcteur.** L'attribution de la courbe oscillante est immédiate; tout se joue
sur les deux courbes monotones, et il ne suffit pas d'écrire « les deux sont apériodiques » : $Q = 0,5$
est le régime critique, cas limite, et la propriété qui tranche est sa rapidité maximale. Le contresens à
éviter absolument est de croire qu'un amortissement plus fort rend le système plus rapide : en deçà du
régime critique, plus $Q$ diminue, plus la réponse est lente. La justification « phrasée » explicitement
autorisée par l'énoncé doit donc contenir ces deux idées : nature du régime, puis rapidité à $\omega_{0}$ fixée.

### Q15.

**Stratégie.** Question de résolution autonome : trois informations seulement sont lisibles sur la
figure 5 — la période commune, le décalage temporel entre $U_{s}$ et $U_{e}$, et le rapport des amplitudes.
Le déphasage vaut exactement $-\pi/2$, ce qui est la signature de $\omega = \omega_{0}$ pour un passe-bas du second
ordre; le rapport des amplitudes donne alors directement $Q$. On établit ces deux propriétés avant
de les exploiter.
**Rédaction.** Lectures graphiques. Sur la figure 5, les deux signaux ont la même période $T =$
$10 ms$ (maxima de $U_{e}$ à $2,5$, $12,5$ et $22,5 ms$). Les maxima de $U_{s}$ ( $5$, $15$, $25 ms$) sont en retard de
$\Delta t = 2,5 ms = T/4$ sur ceux de $U_{e}$. Enfin l'amplitude de $U_{s}$ vaut $2 V$ pour une amplitude d'entrée
de $1 V$.
Exploitation. La pulsation d'excitation est
$\omega = \frac{2\pi}{T} = \frac{2\pi}{10^{-2}} \simeq 6,3 \times 10^{2} rad \cdot s^{-1}.$

Le déphasage de la sortie sur l'entrée vaut $\varphi = -2\pi \frac{\Delta t}{T} = -\frac{\pi}{2}$.

En régime sinusoïdal forcé, l'équation de Q13 donne la fonction de transfert
$2$
$H(j\omega) = \frac{U_{s}}{U_{e}} = \frac{\omega_{0}}{-\omega^{2} + j + \omega^{2}} = \frac{1}{1 - x^{2} + j}, x = \frac{\omega}{\omega_{0}}.$
$\frac{\omega0\omega}{Q} 0 \frac{x}{Q}$

Sstornictaermguemntenptosviatiuvte, $\varphi$ d $=$ on$-$ c $\varphi ar=g\bigl(1--\pi/x2^{2}$ s $+$ i e $jt^{\frac{x}{Q}}$ s $\bigr)$ e.ulCemomenmtesi $x$ l $>$ a p $0$ aerttie $Q$ ré $>$ el $0$ le, elastpnaurtlliee :imaginaire $x/Q$ est

$\varphi = -\frac{\pi}{2} \Leftarrow\Rightarrow 1 - x^{2} = 0 \Leftarrow\Rightarrow x = 1 \Leftarrow\Rightarrow \omega = \omega_{0}.$

L'essai a donc été mené exactement à la pulsation propre :

$\omega_{0} = \omega \simeq 6,3 \times 10^{2} rad \cdot s^{-1} (f_{0} = 100 Hz)$

En ce point, $H(j\omega_{0}) = \frac{1}{j/Q} = -jQ$, donc $\vert H(j\omega_{0})\vert = Q$. Le rapport des amplitudes lu sur la figure

fournit alors directement
$Q = \frac{U_{s,max}}{U_{e,max}} = \frac{2}{1} =\Rightarrow Q = 2$

$\sqrt{2}$
Cohérence. $Q = 2 > 1/$ : le circuit présente bien une résonance en tension, et la valeur $Q = 2$ est
compatible avec un signal de sortie visiblement amplifié sans distorsion, comme le montre la figure
5. $\square$

**Commentaire du correcteur.** C'est la question la plus discriminante de la partie III, et elle
est courte pour qui voit que $\Delta t = T/4$. Les points se perdent principalement de trois façons : lire le
déphasage à l'envers (le retard temporel de la sortie correspond à un déphasage négatif ); identifier
$\omega_{0}$ à la pulsation de résonance en amplitude, qui vaut $\omega_{r} = \omega_{0}\surd1 - \frac{1}{2Q^{2}} /= \omega_{0}$ — alors que le critère

dagnreanppohhniaçqsauene,tsluqmiu,êemd«oentsnoieult' $\omega$ ee $x^{0}$ dpeéloxmiatacarttceihomenemnretês;mteeetinpccoaonrmtcilpeulllrèeetes $Q$.era $=$ p $2$ risseanesn dcéommopntter»er, i $\vert^{\frac{H}{l f}}($ a $j$ u $\omega t^{0}$ é$)\vert$ cr $=$ ire $Q$ le.sLl'eécntounrceés

**III.2 — Conception d'un hacheur simple**
### Q16.

**Stratégie.** Deux angles de réponse sont attendus : les règles d'interconnexion des sources, qui
portent sur la nature (courant/tension) des deux côtés du convertisseur, et les contraintes de l'application, qui portent sur l'ondulation. La bobine répond aux deux.

$i_{1}(t) L K2 i_{R}(t)$

$K_{1}$
$U C R e(t)$
**commande**

**Figure 6** – Hacheur parallèle (élévateur) de la figure 6. L'association $(U,L)$ constitue la source de
courant d'entrée, l'association $(C,R)$ la source de tension de sortie; $K_{1}$ est l'interrupteur commandé,
$K_{2}$ la diode.

**Rédaction.** Les règles d'interconnexion des sources interdisent de relier directement deux sources
de tension (ou de court-circuiter une source de tension), et d'ouvrir une source de courant. Or l'entrée
du convertisseur est une source de tension parfaite $U$, et sa sortie, le condensateur $C$ imposant $e(t)$, se
comporte également comme une source de tension. Sans bobine, la fermeture de $K_{1}$ court-circuiterait
purement et simplement la batterie.
La bobine $L$, placée en série avec la batterie, assure donc deux fonctions :
— **elle transforme la source de tension d'entrée en source de courant** : le courant $i_{1}$ dans
une inductance est une fonction continue du temps, l'ensemble $(U,L)$ impose donc un courant
quasi constant $I_{1}$. Le convertisseur relie ainsi une source de courant (entrée) à une source de
tension (sortie), ce qui est licite : c'est la structure du hacheur parallèle. La fermeture de $K_{1}$ ne
court-circuite plus la batterie mais applique la tension $U$ aux bornes de $L$, qui emmagasine de
l'énergie magnétique, restituée à la charge lorsque $K_{1}$ s'ouvre — c'est ce transfert qui permet
d'obtenir $E > U$ ;
— **elle lisse le courant d'entrée** : la pente $di_{1}/dt$ étant bornée par $U/L$, une inductance suffisamment grande garantit l'ondulation imposée $\Delta I_{1} \leq 10 \%I_{1}$ (c'est l'objet du dimensionnement
de la question Q22).

$L$ convertit la source de tension d'entrée en source de courant et lisse $i_{1}(t).$
$\square$

**Commentaire du correcteur.** La réponse « elle lisse le courant » seule ne vaut que la moitié
des points : l'énoncé demande explicitement d'argumenter au regard des règles d'interconnexion,
donc de nommer la nature des deux sources et de dire ce qui serait interdit sans $L$. Formulation à
proscrire : « la bobine empêche le courant de varier »; elle empêche ses discontinuités et limite sa
vitesse de variation, ce qui n'est pas la même chose.
### Q17.

**Stratégie.** Symétrique de la précédente, côté sortie : on identifie ce qui se passerait sans condensateur pendant la phase où la diode est bloquée.
**Rédaction.** Le condensateur $C$, placé en parallèle sur la charge, impose la continuité de la
tension $e(t)$ à ses bornes : il **constitue la source de tension de sortie**. Deux conséquences :
— pendant la phase $[0,\alpha T]$, où $K_{1}$ est fermé et la diode $K_{2}$ bloquée, la charge $R$ est déconnectée
de la source; c'est **le condensateur qui fournit seul le courant** $i_{R}$ et maintient la tension
d'alimentation du composant;
— il **filtre** le courant haché délivré par la diode, transformant un courant en créneaux en une tension
quasi continue : l'ondulation $\Delta E$ reste faible devant $E$, contrainte chiffrée par $\Delta E \leq \Delta E_{max} =$
$100 mV$ (question Q24).

$C$ impose la tension de sortie : il alimente $R$ quand $K_{2}$ est bloquée et limite l'ondulation $\Delta E.$

$\square$

**Commentaire du correcteur.** Il ne faut pas se contenter de « il lisse la tension » : la fonction
essentielle est d'être la source de tension, c'est-à-dire de garantir la continuité de $e(t)$ et la permanence
de l'alimentation de la charge pendant la phase de stockage. La condition $\tau = RC \gg T$ donnée par
l'énoncé est précisément la traduction quantitative de ce rôle et mérite d'être citée.
### Q18.

**Stratégie.** Sur chaque intervalle, on détermine d'abord l'état des deux interrupteurs (celui de
la diode se déduit de celui de $K_{1}$), puis on écrit la loi des mailles sur le circuit obtenu. La tension
$e(t)$ est prise constante égale à $E$ comme l'indique l'énoncé.
**Rédaction.** Sur $[0,\alpha T]$ : $K_{1}$ fermé. Le point milieu est ramené au potentiel de la masse; l'anode
de la diode $K_{2}$ est donc à $0$ et sa cathode à $e \simeq E > 0$ : la diode est polarisée en inverse, donc
**bloquée**. La bobine est directement aux bornes de la batterie, et la loi des mailles donne $U = L\frac{di_{1}}{dt}$,

soit
$\frac{di_{1}}{dt} = \frac{U}{L} > 0$ sur $[0,\alpha T].$

Le courant croît linéairement : la bobine se charge en énergie.
Sur $[\alpha T,T]$ : $K_{1}$ ouvert. Le courant $i_{1}$ dans la bobine ne peut subir de discontinuité (l'énergie
magnétique $\frac{1}{2}Li_{1}^{2}$ est une fonction continue du temps) : il doit trouver un chemin, et rend la diode
$K_{2}$ **passante**. La maille batterie–bobine–diode–charge donne $U = L\frac{di_{1}}{dt} + e(t)$, soit avec $e(t) \simeq E$ :

$\frac{di_{1}}{dt} = \frac{U - E}{L} < 0$ sur $[\alpha T,T].$

La pente est négative puisque $E = 30 V > U = 12 V$ : la bobine restitue à la charge l'énergie stockée
pendant la première phase. $\square$

**Commentaire du correcteur.** La justification de l'état de la diode est ce qui est réellement
évalué ici; l'écrire « par symétrie » ou l'admettre sans un mot fait perdre l'essentiel de la question.
Deuxième point de rigueur : c'est la continuité de $i_{1}$ qui impose l'amorçage de $K_{2}$ à l'ouverture de $K_{1}$
— argument physique, pas conventionnel. Enfin il faut respecter la consigne : le sujet demande deux
équations différentielles, donc deux relations portant sur $di_{1}/dt$, et non les expressions intégrées de
$i_{1}(t)$.
### Q19.

**Stratégie.** En régime périodique établi, le courant reprend la même valeur au bout d'une période : la valeur moyenne de $di_{1}/dt$ est nulle sur une période, ce qui revient à écrire que la tension
moyenne aux bornes de la bobine est nulle. Cette seule condition fournit la relation entrée-sortie du
hacheur.
**Rédaction.** En régime périodique établi, $i_{1}(T) = i_{1}(0)$, donc

$\int_{0}^{T} \frac{di_{1}}{dt} dt = i_{1}(T) - i_{1}(0) = 0.$

En scindant l'intégrale sur les deux intervalles et en utilisant les résultats de la question Q18 (pentes
constantes sur chaque intervalle) :

$\alpha T \cdot \frac{U}{L} + (1 - \alpha)T \cdot \frac{U - E}{L} = 0 =\Rightarrow \alpha U + (1 - \alpha)(U - E) = 0 =\Rightarrow U = (1 - \alpha)E.$

$E = \frac{U}{1 - \alpha}$

Comme $0 < \alpha < 1$, on a $E > U$ : le montage est bien un hacheur élévateur (parallèle), conformément
au titre de la partie. Numériquement :

$\alpha = 1 - \frac{U}{E} = 1 - \frac{12}{30} = 1 - 0,4 =\Rightarrow \alpha = 0,6$

La valeur obtenue appartient bien à $]0,1[$, ce qui valide le dimensionnement; la durée de conduction
de $K_{1}$ vaut $\alpha T = 30 \mu s$. $\square$

**Commentaire du correcteur.** L'erreur la plus lourde de toute la partie III est d'appliquer ici
la formule du hacheur série $E = \alpha U$, apprise par cœur : elle donne $\alpha = 2,5$, valeur impossible pour
un rapport cyclique — un candidat attentif s'en rend compte immédiatement et corrige. La bonne
pratique consiste à redémontrer la relation par la nullité de la valeur moyenne de $u_{L}$, ce qui prend
trois lignes et ne dépend d'aucune mémorisation. Signalons aussi que la condition $\langle u_{L}\rangle = 0$ suppose
le régime périodique établi : il faut le dire.
### Q20.

**Stratégie.** Les deux équations de Q18 donnent des pentes constantes : $i_{1}$ est affine par morceaux,
donc triangulaire. On en trace une période en indiquant les pentes, les valeurs extrêmes et la valeur
moyenne.

$i_{1}(t)$

**p**
$I_{1max} \frac{en}{U > -}0$ **te** $U$

$L L E$
$\frac{nte I1}{0}$ **pe** $< \Delta I_{1}$

$I_{1min}$

$t$
$0 \alpha T T T + \alpha T 2T$

**Figure 7** – Allure de l'intensité $i_{1}(t)$ : signal triangulaire de période $T$, de valeur moyenne $I_{1}$,
croissant à pente $U/L$ pendant $\alpha T$ puis décroissant à pente $(U - E)/L$ pendant $(1 - \alpha)T$.

**Rédaction.** D'après la question Q18, $di_{1}/dt$ est constante sur chacun des deux intervalles : $i_{1}$
est **affine par morceaux**, donc de forme **triangulaire**. Elle croît de $I_{1min}$ à $I_{1max}$ avec la pente
$U/L > 0$ pendant $\alpha T$, puis décroît de $I_{1max}$ à $I_{1min}$ avec la pente $(U -E)/L < 0$ pendant $(1-\alpha)T$,
et ainsi de suite périodiquement. Le signal est continu (aucun saut : la bobine l'interdit) et oscille
autour de sa valeur moyenne $I_{1}$, avec l'ondulation $\Delta I_{1} = I_{1max} - I_{1min} = \frac{U}{L} \alpha T$.

Avec les valeurs numériques établies plus loin ( $I_{1} = 12,5 A$ en Q21, et $L = L_{min} = 0,29 mH$
en Q22, cas limite où l'ondulation atteint tout juste $10 \%$) : $\Delta I_{1} = 1,25 A$, soit $I_{1max} = 13,1 A$
et $I_{1min} = 11,9 A$. L'ondulation est faible devant la valeur moyenne : sur un tracé à l'échelle, $i_{1}$
apparaît comme un courant quasi continu. $\square$

**Commentaire du correcteur.** Trois éléments doivent figurer sur le tracé, faute de quoi il n'est
pas exploitable : les deux pentes (avec leurs signes), la période et l'instant $\alpha T$, et la valeur moyenne $I_{1}$
autour de laquelle le signal oscille. L'erreur classique est de dessiner une exponentielle : ici la bobine
est idéale et la tension à ses bornes est constante par morceaux, donc le courant est rigoureusement

affine — il n'y a pas de constante de temps $L/R$ dans cette maille. Autre maladresse : dessiner un
triangle symétrique alors que $\alpha = 0,6$ impose une montée plus longue que la descente.
### Q21.

**Stratégie.** L'énoncé impose une méthode : un bilan de puissance. Les interrupteurs sont idéaux
(aucune perte), la bobine et le condensateur ne consomment aucune énergie en moyenne sur une
période en régime périodique établi. Toute la puissance fournie par la batterie est donc reçue par la
charge.
**Rédaction.** Sur une période en régime périodique établi, l'énergie stockée dans la bobine ( $\frac{1}{2}Li_{1}^{2}$)
et dans le condensateur ( $\frac{1}{2}Ce^{2}$) reprend sa valeur initiale : leur puissance moyenne est nulle. Les
interrupteurs $K_{1}$ et $K_{2}$ étant idéaux, ils ne dissipent rien. La conservation de l'énergie sur une période
s'écrit donc
$\langle P_{batterie}\rangle = \langle P_{R}\rangle.$

La batterie est une source de tension parfaite ( $U$ constante), donc $\langle P_{batterie}\rangle = \langle U i_{1}\rangle = U I_{1}$. À la
sortie, les ondulations étant négligeables devant les valeurs moyennes, $\langle P_{R}\rangle = \langle ei_{R}\rangle \simeq E I_{R}$. Ainsi
$UI_{1} = EI_{R}$, et en utilisant $E = U/(1 - \alpha)$ (question Q19) :

$I_{1} = \frac{E}{U} I_{R} = \frac{I_{R}}{1 - \alpha}$

Numériquement : $I_{1} = \frac{5}{0,4} = 12,5 A$. Le hacheur élève la tension ( $12 \rightarrow 30 V$) et abaisse d'autant

liedécaol,uraannatlo(g $1$ u $2$ e$,5$ à $\rightarrow$ cel $5$ ui $A$ d)',unletprarondsfuoirtm $U$ a $I$ teuétraennt aclotnesrenravtéif.: c'est le comportement d'un convertisseu $\square$ r

**Commentaire du correcteur.** La conclusion $I_{1} > I_{R}$ doit être cohérente avec $E > U$ ; un
résultat donnant $I_{1} < I_{R}$ signale une inversion et doit être repris immédiatement. Il faut justifier
les deux hypothèses qui rendent le bilan valable : rendement unité (interrupteurs idéaux, éléments
réactifs sans perte) et régime périodique établi (énergies stockées inchangées sur une période). Enfin
$\langle Ui_{1}\rangle = U\langle i_{1}\rangle$ n'est licite que parce que $U$ est constante : la remarque est brève mais elle est le cœur
du calcul.
### Q22.

**Stratégie.** L'ondulation se calcule sur la phase de croissance, où la pente est connue (Q18); on
la compare à la contrainte $\Delta I_{1} \leq 0,1I_{1}$ en y injectant $I_{1}$ obtenu en Q21. L'inégalité s'inverse en une
borne inférieure sur $L$, puisque $L$ figure au dénominateur.
**Rédaction.** Pendant la phase de croissance $[0,\alpha T]$, la pente est constante et vaut $U/L$ (question
Q18), donc
$\Delta I_{1} = I_{1max} - I_{1min} = \frac{U}{L} \alpha T.$

La contrainte imposée est $\Delta I_{1} \leq 0,1I_{1}$, avec $I_{1} = \frac{I_{R}}{1 - \alpha}$ (question Q21) :

$\frac{U\alpha T}{L} \leq \frac{0,1I_{R}}{1 - \alpha} \Leftarrow\Rightarrow L \geq \frac{10\alpha(1 - \alpha)U T}{I_{R}} \equiv L_{min}.$

$L_{min} = \frac{10\alpha(1 - \alpha)U T}{I_{R}}$

Application numérique, avec $\alpha = 0,6$, $1 - \alpha = 0,4$, $U = 12 V$, $T = 50 \mu s$ et $I_{R} = 5 A$ :

$L_{min} = \frac{10 \times 0,6 \times 0,4 \times 12 \times 50 \times 10^{-6}}{5} = \frac{2,4 \times 12 \times 50 \times 10^{-6}}{5} = \frac{1,44 \times 10^{-3}}{5}$

$L_{min} \simeq 2,9 \times 10^{-4} H = 0,29 mH$

Contrôle : avec cette valeur, $\Delta I_{1} = \frac{12 \times 30 \times 10^{-6}}{2,88 \times 10^{-4}} = 1,25 A$, soit exactement $10 \%$ de $I_{1} = 12,5 A$ :

la contrainte est saturée, comme il se doit pour la valeur minimale. Une inductance de quelques
centaines de microhenrys est une valeur tout à fait réaliste pour ce type de convertisseur. $\square$

**Commentaire du correcteur.** Le sens de l'inégalité est le premier piège : $L$ étant au dénominateur, une faible ondulation exige une grande inductance; répondre $L \leq ...$ ou parler d'inductance
maximale est une faute de raisonnement, pas d'étourderie. Le second piège est d'utiliser $I_{R}$ à la
place de $I_{1}$ dans la contrainte des $10 \%$ : elle porte, selon l'énoncé, sur la valeur moyenne du courant
d'entrée, ce qui introduit le facteur $(1 - \alpha)$. Le contrôle final (recalculer $\Delta I_{1}$ avec $L_{min}$) coûte une
ligne et prouve le résultat.
### Q23.

**Stratégie.** Sur $[0,\alpha T]$, la diode est bloquée (Q18) : le condensateur et la charge forment un circuit
isolé, donc un simple circuit $RC$ en décharge libre. La condition initiale s'obtient en remarquant que
sur cet intervalle $u_{c}$ ne fait que décroître : elle y est maximale à l'instant initial.
**Rédaction.** Sur $[0,\alpha T]$, $K_{1}$ est fermé donc la diode $K_{2}$ est bloquée (question Q18) : la maille
de sortie ne contient plus que $C$ et $R$, avec $e(t) = u_{c}(t)$. La loi des nœuds au nœud de sortie donne
$i_{C} + i_{R} = 0$, soit

$C \frac{du_{c}}{dt} + \frac{u_{c}}{R} = 0 =\Rightarrow \frac{du_{c}}{dt} + \frac{u_{c}}{\tau} = 0, \tau = RC$

C'est l'équation d'une décharge libre. Sa solution est $u_{c}(t) = u_{c}(0)e^{-t/\tau}$ ; elle est strictement décroissante sur $[0,\alpha T]$, donc $u_{c}$ y atteint son maximum en $t = 0$ : $u_{c}(0) = E_{max}$. D'où, sur $[0,\alpha T]$ :

$u_{c}(t) = E_{max} e^{-t/\tau}$

Le condensateur, seul à alimenter la charge pendant cette phase, se décharge lentement puisque
$\tau = RC \gg T$ : la tension de sortie ne s'effondre pas. $\square$

$e(t) = u_{c}(t)$

$E_{max}$
$\Delta E E$
$E_{min}$

$C$ se décharge dans $R$
$C$ se recharge ( $K_{2}$ passante)

$t$
$0 \alpha T T T + \alpha T$

**Figure 8** – Allure de la tension de sortie $e(t) = u_{c}(t)$ : décroissance exponentielle quasi linéaire
pendant $[0,\alpha T]$ (diode bloquée, $C$ seul alimente $R$), recharge pendant $[\alpha T,T]$. L'ondulation $\Delta E$ est
très dilatée sur la figure : elle vaut en réalité $100 mV$ pour $E = 30 V$.

**Commentaire du correcteur.** Le point délicat est la condition initiale. Beaucoup de copies
écrivent $u_{c}(0) = E_{min}$ par réflexe (« on part du minimum ») : c'est l'inverse, puisque sur cet intervalle
le condensateur se décharge, donc part de son maximum. Le raisonnement à écrire est celui de la
monotonie : $u_{c}$ décroissante sur $[0,\alpha T] \Rightarrow$ maximum en $0$, minimum en $\alpha T$. Autre exigence : justifier
que $K_{2}$ est bloquée, sans quoi le circuit $RC$ isolé n'a pas lieu d'être.

### Q24.

**Stratégie.** On exprime l'ondulation à partir de la loi horaire de Q23, puis on linéarise l'exponentielle grâce à l'hypothèse $\tau \gg T$ fournie par l'énoncé, et on utilise $\Delta E \ll E$ pour remplacer $E_{max}$
par $E$. La contrainte $\Delta E \leq \Delta E_{max}$ donne alors la capacité minimale. On vérifie enfin la cohérence
des approximations.
**Rédaction.** D'après la question Q23, la tension décroît de $E_{max}$ à $E_{min} = u_{c}(\alpha T) = E_{max}e^{-\alpha T/\tau}$,
donc $\Delta E = E_{max} - E_{min} = E_{max}\Bigl(1 - e^{-\alpha T/\tau}\Bigr).$

Première approximation. L'énoncé impose $\tau = RC \gg T$, donc a fortiori $\alpha T/\tau \ll 1$; le développement
limité $e^{-u} = 1 - u + o(u)$ donne

$\Delta E \simeq E_{max} \frac{\alpha T}{\tau} = \frac{E_{max} \alpha T}{RC}.$

Seconde approximation. L'ondulation est faible devant la valeur moyenne ( $\Delta E \leq 100 mV$ pour
$E = 30 V$, soit $0,3 \%$), donc $E_{max} \simeq E$. Ainsi $\Delta E \simeq \frac{E \alpha T}{RC}$, et la contrainte $\Delta E \leq \Delta E_{max}$ s'écrit

$\frac{E \alpha T}{RC} \leq \Delta E_{max} \Leftarrow\Rightarrow C \geq \frac{E \alpha T}{R\Delta E_{max}} \equiv C_{min}.$

$C_{min} = \frac{E \alpha T}{R\Delta E_{max}}$

Contrôle par une seconde méthode. Pendant $[0,\alpha T]$, le condensateur fournit seul le courant de charge,
quasi constant et égal à $I_{R}$ ; la charge qu'il perd vaut $\delta q = I_{R} \alpha T = C \Delta E$, d'où $C = I_{R}\alpha T/\Delta E$ :
c'est bien la même expression, puisque $I_{R} = E/R$.
Application numérique. La charge vérifie $R = E/I_{R} = 30/5 = 6 \Omega$, donc

$C_{min} = \frac{30 \times 0,6 \times 50 \times 10^{-6}}{6 \times 0,1} = \frac{9 \times 10^{-4}}{0,6} = 1,5 \times 10^{-3} F = 1,5 mF.$

Validation a posteriori des approximations : $\tau = RC_{min} = 6 \times 1,5 \times 10^{-3} = 9 ms$, à comparer à
$T = 50 \mu s$ : $\tau/T = 180 \gg 1$. L'hypothèse $\tau \gg T$ est donc pleinement vérifiée, et le développement
limité était légitime. $\square$

**Commentaire du correcteur.** L'énoncé demande explicitement de « faire les approximations
qui s'imposent » : il faut donc les nommer (linéarisation de l'exponentielle grâce à $\alpha T \ll \tau$, puis
$E_{max} \simeq E$ car $\Delta E \ll E$) et non les appliquer en silence. La vérification a posteriori de $\tau \gg T$ avec
la valeur numérique trouvée est la marque d'un candidat rigoureux : sans elle, le raisonnement est
circulaire. Enfin, la seconde méthode ( $\delta q = I_{R}\alpha T$) est parfaitement recevable et bien plus rapide; la
présenter en contrôle vaut mieux que de la présenter seule, car l'énoncé impose de partir de l'équation
différentielle de Q23.
## Partie IV — Blindage électromagnétique
### Q25.

**Stratégie.** Question de cours, à condition de spécialiser les équations de Maxwell au milieu
décrit par l'énoncé : conducteur ohmique électriquement neutre, assimilable au vide du point de vue
diélectrique et magnétique ( $\epsilon_{r} = \mu_{r} = 1$).

**Rédaction.** Le conducteur étant électriquement neutre, la densité volumique de charge est nulle :
$\rho = 0$. Ses propriétés diélectriques et magnétiques étant celles du vide, on conserve $\epsilon_{0}$ et $\mu_{0}$. Les
équations de Maxwell s'écrivent donc, en tout point du conducteur :

Maxwell–Gauss : $div E\vec = 0,$

Maxwell–flux : $div B\vec = 0,$

Maxwell–Faraday : $-r\rightarrow otE\vec = -\frac{\partial B\vec}{\partial t},$

Maxwell–Ampère : $-r\rightarrow otB\vec = \mu_{0}\vec{\jmath}+ \mu_{0}\epsilon_{0}\frac{\partial E\vec}{\partial t}.$

La loi d'Ohm locale, valable dans un conducteur ohmique de conductivité $\gamma$, complète le système :

$\vec{\jmath} = \gamma E\vec$

$\square$

**Commentaire du correcteur.** Une copie qui recopie les quatre équations générales sans faire
disparaître $\rho$ ne montre pas qu'elle a lu l'énoncé : la neutralité électrique du conducteur est une
donnée, et c'est elle qui rendra $div E\vec = 0$ utilisable en Q27. Il faut également citer $\epsilon_{r} = \mu_{r} = 1$ pour
justifier l'emploi de $\mu_{0}$ et $\epsilon_{0}$. Enfin la loi d'Ohm locale est demandée : l'oublier coûte des points
immédiats.
### Q26.

**Stratégie.** On compare les modules des deux termes du second membre de Maxwell–Ampère en
régime sinusoïdal, où la dérivation temporelle revient à multiplier par $j\omega$. Le rapport obtenu, $\epsilon_{0}\omega/\gamma$,
se majore avec la fréquence maximale annoncée ( $10 GHz$) et une conductivité métallique typique
tirée du tableau des résistivités.
Am **R** pè **é** r **d** e **a** v **c** a **t** le **io** n **n** t **.** En notation complexe, $\partial/\partial t \rightarrow j\omega$. Les modules des deux termes de Maxwell–

$\Vert\mu_{0}\vec{\jmath}\Vert = \mu_{0}\gamma \Vert E\vec\Vert$ et $\Vert\mu_{0}\epsilon_{0}\frac{\partial E\vec}{\partial t}\Vert = \mu_{0}\epsilon_{0} \omega \Vert E\vec\Vert,$

d'où le rapport, indépendant de l'amplitude du champ :

$= \frac{\epsilon_{0} \omega}{\gamma} = \frac{2\pi\epsilon_{0}f}{\gamma}.$
courant de déplacement
courant de conduction

La conductivité d'un métal usuel se déduit du tableau des résistivités : pour le cuivre, $\gamma = 1/\rho =$
$1/(17 \times 10^{-9}) \simeq 6 \times 10^{7} S \cdot m^{-1}$. Avec la fréquence maximale envisagée, $f \leq 10 GHz$ :

$\frac{2\pi\epsilon_{0}f}{\gamma} \leq \frac{2\pi \times 8,85 \times 10^{-12} \times 10^{10}}{6 \times 10^{7}} \simeq \frac{0,56}{6 \times 10^{7}} \simeq 10^{-8} \ll 1.$

Le courant de déplacement est donc totalement négligeable devant le courant de conduction dans
tout le domaine de fréquences considéré, et Maxwell–Ampère se simplifie en

$-r\rightarrow otB\vec = \mu_{0}\vec{\jmath} = \mu_{0}\gamma E\vec$

(approximation des régimes quasi stationnaires magnétique dans le conducteur). $\square$

**Commentaire du correcteur.** La justification doit être quantitative : affirmer que « le courant
de déplacement est toujours négligeable dans un métal » sans le chiffrer ne répond pas à la question,
d'autant que l'énoncé prend soin de borner la fréquence à $10 GHz$ — c'est une invitation explicite
à majorer. La valeur de $\gamma$ n'est pas donnée directement : il faut penser à l'extraire du tableau des
résistivités de la page de données. Il est enfin élégant de substituer $\gamma E$ à $\vec{\jmath}$ dès maintenant : c'est
sous cette forme que l'équation servira en Q27.

### Q27.

**Stratégie.** C'est la démonstration classique de l'équation de diffusion du champ : on prend le
rotationnel de Maxwell–Faraday, on utilise la formule d'analyse vectorielle fournie en fin d'énoncé,
on annule la divergence grâce à Q25 et on remplace $-r\rightarrow otB\vec$ par sa forme simplifiée de Q26.

**Rédaction.** Prenons le rotationnel des deux membres de Maxwell–Faraday :

$-r\rightarrow ot\Bigl(-r\rightarrow otE\vec\Bigr) = -\frac{\partial}{\partial t}\Bigl(-r\rightarrow otB\vec\Bigr),$

l'interversion des dérivations spatiale et temporelle étant licite, les champs étant supposés de classe
$\mathcal{C}^{2}$.
$--\rightarrow$ M $\bigl($ embr $\vec$ e $\bigr)$ de ga $\vec$ uche. La f $\vec$ ormule d'analyse vectorielle donnée en fin d'énoncé s'écrit $-r\rightarrow ot\bigl(-r\rightarrow otA\vec\bigr) =$

$grad div A - \Delta A$. Or $div E = 0$ (question Q25, le conducteur est neutre), donc

$-r\rightarrow ot\Bigl(-r\rightarrow otE\vec\Bigr) = -\Delta E\vec.$

Membre de droite. D'après la question Q26, $-r\rightarrow otB\vec = \mu_{0}\gamma E\vec$, donc

$-\frac{\partial}{\partial t}\Bigl(-r\rightarrow otB\vec\Bigr) = -\mu_{0}\gamma \frac{\partial E\vec}{\partial t}.$

En égalant : $-\Delta E\vec = -\mu_{0}\gamma \frac{\partial E\vec}{\partial t}$, soit

$\Delta E\vec - \mu_{0}\gamma \frac{\partial E\vec}{\partial t} = \vec0$ donc $\alpha = \mu_{0}\gamma$

$\square$

**Commentaire du correcteur.** Deux justifications sont indispensables et souvent escamotées :
f $d$ a $i$ u $v$ t $E\vec$ e d $=$ e $0$ fo(nqduicoenxsigisetelaànceountsrearlviteérdleuccoounrdaunctteduerd, éeptlancoenmleenvtidete)àeotblt'ienntierrvuenresiéoqnu$-r$ a $\rightarrow o$ t $t$ io $\partial n_{t}$ c $=$ on $\partial t_{t}$ e$-r$ n $\rightarrow o$ a $t$ n. tLàa

la fois $\partial_{t}$ et $\partial_{t}^{2}$, puis à « oublier » le terme gênant : le travail de simplification a été fait en Q26, il
faut s'en servir. Attention enfin au signe : c'est bien un $-$ devant $\mu_{0}\gamma\partial_{t}E\vec$, conformément à la forme
imposée par l'énoncé.
### Q28.

**Stratégie.** L'unité de $\alpha$ se lit sur l'équation elle-même, par homogénéité, ce qui est plus sûr
que de partir de $\mu_{0}\gamma$. La nature de l'équation se reconnaît à sa structure : premier ordre en temps,
second ordre en espace.
**Rédaction.** Par homogénéité des deux termes de l'équation de Q27 :

$[\alpha] = \frac{[\Delta E\vec]}{[\partial E\vec/\partial t]} = \frac{\Vert E\vec\Vert/L^{2}}{\Vert E\vec\Vert/T} = \frac{T}{L^{2}} =\Rightarrow \alpha$ s'exprime en $s \cdot m^{-2}$

(On vérifie sur $\alpha = \mu_{0}\gamma$ : $\mu_{0}$ en $H \cdot m^{-1}$ et $\gamma$ en $S \cdot m^{-1}$, et $H \cdot S = s$.)

Cette équation est du premier ordre en temps et du second ordre en espace : c'est une **équation**
**de diffusion** et non une équation de propagation — elle n'est pas invariante par le changement
$t \mapsto -t$, ce qui traduit un phénomène **irréversible**, accompagné de dissipation. La grandeur $1/\alpha =$
$1/(\mu_{0}\gamma)$ joue le rôle du coefficient de diffusion.
On rencontre cette catégorie d'équations dans d'autres domaines de la physique :

— la **diffusion de particules** (loi de Fick) : c'est exactement l'équation de la partie I, $\partial_{t}C = D \Delta C$ ;
— la **diffusion thermique** (loi de Fourier) : $\partial_{t}T = \frac{\lambda}{\rho c}\Delta T$.
$\square$

**Commentaire du correcteur.** Trois demandes, trois réponses : ne pas s'arrêter à l'unité.
Le mot attendu est « diffusion », surtout pas « propagation » ni « équation de d'Alembert » : la
différence tient au premier ordre en temps, et elle est physiquement décisive (il n'y a pas de vitesse
de propagation bien définie, mais un étalement irréversible). L'analogie avec la partie I du sujet est
le meilleur exemple à citer, puisque le sujet vient de la traiter.
### Q29.

e $kt_{2} \partial=S_{t}$ **t**$-\rightarrow$ **r** $j$ **a** $\mu j$ **té** $\omega\gamma$ **g** p $\omega$ **ie** o**.** eunOr nuchnroeeipsooinsrsdtaeenltpallafaonrremacpeirncoeogmrpehpsysleisvxiqeeuhdeaomrnmennéotenaipqcaucreepl'stéeanboplnreoc.péadgaenasnlt'ésqeuloantio $\vec{e}n_{z}$.dOenQr2é7so:u $\Delta$ t e $\rightarrow$ ns$-u^{\frac{k}{it}}e^{2}$

$0$
**Rédaction.** Avec $E\vec = E_{0}e^{j(\omega t-kz)}\vec{e}_{x}$, qui ne dépend que de $z$ :

$\Delta E\vec = \frac{\partial^{2}}{\partial}\frac{E\vec}{z^{2}} = -k^{2} E\vec, \partial\frac{E\vec}{\partial t} = j\omega E\vec.$

Lre'léaqtuioantiodne ddiespQe2rs7iodnev:ient $\bigl( - k^{2} - j\mu_{0}\gamma\omega\bigr)E\vec = \vec0$, vraie pour tout $z$ et tout $t$ avec $E\vec /= \vec0$, d'où la

$k^{2} = -j \mu_{0}\gamma \omega$

$\surd 2 2 -_{j\pi/2}$
Avec $\delta = \frac{2}{\mu_{0}\gamma\omega}$, c'est-à-dire $\mu_{0}\gamma\omega = 2/\delta$ , on obtient $k = -\frac{2j}{\delta^{2}}$. Comme $-j = e$ , les deux

racines sont $\sqrt{2}$
$k = \pm e^{-j\pi/4} = \pm\frac{1 - j}{\delta}.$
$\delta$
Il faut choisir la racine physiquement acceptable. Avec $\frac{k}{u} = \frac{1 - j}{\delta}$, on a $e^{-jkz} = e^{-z/\delta}e^{-jz/\delta}$ :

l'amplitude décroît quand $z$ croît, ce qui convient pour ne onde entrant dans le conducteur en
é $z$ c $=$ art $0$ éee.tDs'oyncatténuant. L'autre racine donnerait une amplitude divergente en $z \rightarrow +\infty$ et doit être

$\surd$
$k = \frac{1 - j}{\delta}, \delta = \frac{2}{\mu_{0}\gamma\omega}$

Caractère dispersif. La vitesse de phase vaut

$\sqrt{\omega}\surd$
$v_{\varphi} = \frac{\omega}{Re(k)} = \omega \delta = \frac{2\omega}{\mu_{0}\gamma} \propto :$

elle dépend de la pulsation, donc le conducteur ohmique est un milieu **dispersif** (et de surcroît
**absorbant**, puisque $k$ possède une partie imaginaire non nulle). $\square$

**Commentaire du correcteur.** La relation $\frac{k}{e}^{2} = -j\mu_{0}\gamma\omega$ n'est que la moitié du travail : il
faut extraire la racine et justifier le choix du sig ar la décroissance en $z > 0$, faute de quoi les
expressions de Q30 tombent du ciel. L'écriture $\surd^{\frac{n p}{-j}}= e^{-j\pi/4} = 1\surd\frac{-j}{2}$ doit être posée explicitement.

Sur la conclusion, le critère de dispersion est la dépendance de $v_{\varphi}$ en $\omega$, autrement dit la nonproportionnalité de $k$ à $\omega$ : répondre « dispersif car $k$ est complexe » confond dispersion et absorption,
qui sont deux propriétés distinctes (toutes deux présentes ici).

### Q30.

**Stratégie.** Il suffit d'injecter la valeur de $\frac{k}{si}$ trouvée en Q29 dans la forme complexe donnée par
l'énoncé, en séparant module et phase; la den té de courant s'en déduit par la loi d'Ohm locale.
**Rédaction.** En reportant $k = \frac{1 - j}{\delta}$ dans $E\vec = E_{0}e^{j(\omega t-kz)}\vec{e}_{x}$ :

$-jkz = -j\frac{(1 - j)z}{\delta} = -\frac{z}{\delta} - j\frac{z}{\delta},$

d'où
$E\vec(z,t) = E_{0} e^{-z/\delta} e^{j}(^{\omega t-^{z}}\delta)\vec{e}_{x}$

La loi d'Ohm locale $\vec{\jmath} = \gamma E\vec$ (question Q25) donne immédiatement

$\vec{\jmath}(z,t) = \gamma E_{0} e^{-z/\delta} e^{j}(^{\omega t-^{z}}\delta)\vec{e}_{x}$

caEovnuecrgarlnaatnpdsroeonuftorsn **e** d **n** reé **p** ue **h** lrl **a**,e **s** sa **e** v:e( $E$ cl $\vec$ elma $=$ illo $E$ in $e^{0}$ ug $eu^{-}$ ee $s^{z}$ u $t^{/}r^{\delta}$ p $c$ uc $o$ ar $s$ er $\bigl($ am $\omega$ cet $t$ né$-$ rtis $o^{\frac{z}{\delta}}$ thi $\bigr)$ qm $\vec{e}u^{x}$ ieqeu $\delta$ te.) $\vec{\jmath}$, $=$ et l $\gamma$ e $E$ u $r^{0}ea^{-}m^{z/}p^{\delta}$ li $c$ t $o$ u $s$ d $\bigl($ e $\omega$ d $t$ é$-$ cr $o^{\frac{z}{\delta}}$ î $\bigr)$ t $\vec{e}e^{x}$ x:polenecnhtaimellpemeten $\square$ let

**Commentaire du correcteur.** La séparation du terme réel (atténuation $e^{-z/\delta}$) et du terme
imaginaire (propagation, déphasage $-z/\delta$) doit être visible : c'est elle qui donne son sens physique
au résultat. L'erreur de calcul la plus fréquente est le signe dans $-j(1 - j) = -j + j^{2} = -1 - j$ : si
l'on trouve $e^{+z/\delta}$, l'onde s'amplifie en profondeur, ce qui est absurde et doit alerter immédiatement.
### Q31.

**Stratégie.** Question de cours doublée d'une lecture des expressions de Q30 : il s'agit d'interpréter
le facteur $e^{-z/\delta}$ lorsque $z \gg \delta$.

$1 z = \delta E_{x}(z)$ à $t$ fixé

).a enveloppe $\pm e^{-z/\delta}$
.
u(
sp $0$
m
a
hc **champ pratiquement nul pour** $z \gtrsim 5\delta$

$-1$
$0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5$
profondeur $z/\delta$

**Figure 9** – Effet de peau : à un instant donné, le champ oscille en profondeur avec la « longueur
d'onde » $2\pi\delta$ tout en étant amorti par l'enveloppe $e^{-z/\delta}$.

$\surd$
**Rédaction.** La grandeur $\delta = \frac{2}{\mu_{0}\gamma\omega}$ est l' **épaisseur de peau** (ou profondeur de pénétration)

du conducteur. C'est une longueur : elle s'exprime en **mètres** (m). Le contrôle dimensionnel est
immédiat sur l'expression $e^{-z/\delta}$, dont l'argument doit être sans dimension.
Pour $z \gg \delta$, le facteur $e^{-z/\delta}$ tend très rapidement vers $0$ : dès $z = 5\delta$, l'amplitude est divisée
par $e^{5} \simeq 150$. Les champs $E\vec$ et $B\vec$ — et donc aussi $\vec{\jmath} = \gamma E\vec$ — sont donc **pratiquement nuls en**
**profondeur** : l'onde ne pénètre pas dans le conducteur, elle reste confinée dans une couche superficielle d'épaisseur de l'ordre de quelques $\delta$. C'est l' effet de peau; il justifie qu'à haute fréquence le

courant ne circule qu'en surface des conducteurs, et c'est le principe même du blindage étudié dans
la suite.
$\delta$ : épaisseur de peau, en m; pour $z \gg \delta, E\vec \rightarrow \vec0$ et $B\vec \rightarrow \vec0.$

$\square$

**Remarque.** Maxwell–Faraday permet de retrouver l'amplitude du champ magnétique admise par
l'énoncé. Avec $E\vec = \frac{E}{m}_{x}\vec{e}_{x}$ ne dépendan $\surd t_{\frac{q}{2}}$ ue de $z$, $-r\rightarrow ot_{\frac{E\vec}{ne}} = \partial\frac{E}{\partial z}^{x}\vec{e}_{y} = -j_{\frac{k}{de}}E\surd_{x \frac{\vec e_{y}}{2}}$, et $-\partial_{t\frac{B\vec}{d}} = -j\omega_{\frac{B}{cé}^{y}}\vec{e}_{y}$,

d'où $\frac{B}{ur}_{y} = \frac{k}{\omega}_{\frac{E}{\propto}^{x}}._{-}L_{j}e_{\pi/4}$ odule $\vert_{\frac{k}{e}}\vert/\omega =\vec /(\delta\omega)$ redon bien l'am $\vec$ plitu $E_{0}/(\delta\omega)$ e l'énon ; le

facte $\frac{k}{ce}/\omega e$ indiqu que $B$ est en retard de $\pi/4$ sur $E$. Ce signe de déphasage est sans
inciden sur les questions Q34 à Q36, où seule intervient la valeur moyenne d'un produit de deux
cosinus déphasés, qui ne dépend que du cosinus de l'écart de phase, fonction paire. On conserve donc
dans la suite l'expression fournie par l'énoncé.

**Commentaire du correcteur.** Le nom et l'unité sont attendus, mais l'essentiel est l'interprétation : dire que les champs « diminuent » est trop faible, il faut dire qu'ils sont exponentiellement
amortis et pratiquement nuls au-delà de quelques $\delta$, en donnant un ordre de grandeur du facteur
d'atténuation. Ajouter que $\vec{\jmath}$ suit la même loi, donc que le courant est superficiel, prépare directement
Q32 et Q33.
### Q32.

**Stratégie.** La dépendance $\delta \propto \omega^{-1/2}$ répond seule à la question qualitative. Pour l'application
numérique, on prend une conductivité métallique du tableau des données, on calcule $\mu_{0}\gamma\omega$ puis $\delta$,
et on multiplie par le facteur de quelques unités nécessaire à une atténuation efficace.
**Rédaction.** Choix de la gamme de fréquence. L'épaisseur de peau vaut

$\surd \surd$
$\delta = \frac{2}{\mu_{0}\gamma\omega} = \frac{1}{\pi\mu_{0}\gamma f} \propto \surd_{\frac{1}{f}}.$

Elle décroît quand la fréquence croît : à épaisseur de dépôt fixée, l'atténuation $e^{-e_{dep}/\delta}$ est d'autant
plus forte que $f$ est grande. L'écrantage est donc **plus efficace en haute fréquence**; c'est aux
besatssinesopfréérqaunetn).ces qu'il est difficile (pour un champ continu, $\delta \rightarrow \infty$ et l'écrantage par effet de peau

Application numérique à $f = 1 MHz$. Prenons le cuivre, dont la résistivité figure dans les données :
$\gamma = 1/(17 \times 10^{-9}) \simeq 6 \times 10^{7} S \cdot m^{-1}$. Avec $\omega = 2\pi f \simeq 6,3 \times 10^{6} rad \cdot s^{-1}$ :

$\mu_{0}\gamma\omega \simeq 4\pi \times 10^{-7} \times 6 \times 10^{7} \times 6,3 \times 10^{6} \simeq 1,26 \times 10^{-6} \times 3,8 \times 10^{14} \simeq 4,7 \times 10^{8} SI,$

$\sqrt{4,3 \times 10^{-9}} -_{5}$
$\delta = \frac{2}{4,7 \times 10^{8}} = \surd \simeq 6,5 \times 10 m \simeq 65 \mu m.$

Écranter efficacement signifie réduire l'amplitude d'un facteur important : une épaisseur $e_{dep} = 3\delta$
divise l'amplitude par $e^{3} \simeq 20$, et $5\delta$ par $e^{5} \simeq 150$. Il faut donc

$e_{dep} \sim (3$ à $5)\delta \simeq 0,2$ à $0,3 mm$

soit un dépôt métallique de l'ordre de quelques dixièmes de millimètre — ce qui reste un dépôt mince
et techniquement réalisable. Les autres métaux du tableau donneraient le même ordre de grandeur,
leurs résistivités étant toutes comprises entre $16$ et $61 n\Omega \cdot m$ (au plus un facteur $2$ sur $\delta$). $\square$

**Commentaire du correcteur.** Le sujet demande un ordre de grandeur de l'épaisseur du dépôt,
pas la valeur de $\delta$ : répondre $\delta \simeq 65 \mu$ m sans franchir le pas de l'atténuation efficace, c'est répondre
à côté. Inversement, il ne faut pas donner un chiffre faussement précis : tout facteur entre 3 et 5 est
recevable, à condition de dire pourquoi (le facteur d'atténuation associé). Enfin, la conductivité doit
être justifiée à partir du tableau des résistivités, et le calcul sans calculatrice se conduit très bien en
puissances de dix; la racine carrée de $4,3 \times 10^{-9}$ se traite en écrivant $43 \times 10^{-10}$.

### Q33.

**Stratégie.** Question qualitative : le champ met en mouvement les porteurs de charge du conducteur, et ce mouvement est dissipatif. On relie explicitement l'atténuation à la dissipation, ce que les
questions suivantes vont quantifier.
**Rédaction.** Le champ électrique de l'onde met en mouvement les porteurs de charge libres du
conducteur : il apparaît une densité de courant induite $\vec{\jmath} = \gamma E\vec$ (courants de Foucault). Le conducteur
étant ohmique, ce courant s'accompagne d'une dissipation par **effet Joule**, de puissance volumique
moyenne $\langle\vec{\jmath}\cdot E\vec\rangle = \gamma\langle E^{2}\rangle > 0$.

L'énergie électromagnétique transportée par l'onde est donc convertie irréversiblement en énergie
thermique au fur et à mesure de sa pénétration : c'est cette dissipation qui **atténue** l'onde, d'où le
facteur $e^{-z/\delta}$ et le caractère diffusif (irréversible) de l'équation obtenue en Q27–Q28.

Dissipation par effet Joule des courants induits dans le conducteur ohmique.

$\square$

**Commentaire du correcteur.** Il faut nommer l'effet Joule, et non se contenter de « l'onde est
absorbée » ou « les charges s'opposent au champ ». Une confusion à éviter : dans un conducteur
p(raérsfiasittif)(, $\gamma$ d $\rightarrow$ onc $\infty$ d)e,c $\delta$ on $\rightarrow$ duc $0$ tievtitél'ofinndiee,eqsutirpérfloédcuhiite icsai nl'sabdsiossripptaiotino.n; c'est bien le caractère ohmique
### Q34.

**Stratégie.** La puissance électromagnétique entrant à travers une section est le flux du vecteur de
Poynting. On construit $\Pi\vec = \frac{E\vec\wedge B\vec}{\mu0}$ avec les champs réels, on en prend la valeur moyenne temporelle à
l'aide de la formule de linéarisation fournie en fin d'énoncé, puis on évalue en $z = 0^{+}$ et on exprime
le résultat dans les variables demandées en éliminant $\delta$.
**Rédaction.** Les champs réels s'écrivent, en posant $\theta = \omega t - \frac{z}{\delta}$ :

$E\vec = E_{0}e^{-z/\delta} cos\theta \vec{e}_{x}, B\vec = \sqrt{2}\frac{E_{0}}{\delta\omega}e^{-z/\delta} cos\Bigl(\theta + \frac{\pi}{4}\Bigr)\vec{e}_{y}.$

Le vecteur de Poynting vaut, puisque $\vec{e}_{x} \wedge \vec{e}_{y} = \vec{e}_{z}$ :
$\Pi\vec = \frac{E\vec \wedge B\vec}{\mu_{0}} = \sqrt{2}\frac{E_{0}}{\mu_{0}\delta\omega}^{2}e^{-2z/\delta} cos\theta cos\Bigl(\theta + \frac{\pi}{4}\Bigr)\vec{e}_{z}.$

La formule $cosacosb = \frac{1}{2}\bigl(cos(a - b) + cos(a + b)\bigr)$ donnée dans l'énoncé fo $\sqrt{2}$ urnit

$\Bigl\langle cos\theta cos\Bigl(\theta + \frac{\pi}{4}\Bigr)\Bigr\rangle = \frac{1}{2} cos \frac{\pi}{4} + \frac{1}{2}\Bigl\langle cos\Bigl(2\theta + \frac{\pi}{4}\Bigr)\Bigr\rangle = 4 ,$

la moyenne temporelle d'un cosinus de pulsation $2\omega$ étant nulle sur une période. Donc
$\sqrt{2}_{2}\surd 2$
$\bigl\langle\Pi\vec \bigr\rangle = \frac{2E_{0}}{\mu_{0}\delta\omega} \cdot 4 e^{-2z/\delta} \vec{e}_{z} = \frac{E_{0}}{2\mu_{0}\delta\omega} e^{-2z/\delta} \vec{e}_{z}.$

La puissance moyenne entrant par la section $S$ située en $z = 0^{+}$, orientée selon $\vec{e}_{z}$, est le flux de $\langle\Pi\vec \rangle$
à travers cette section : $\bigl\langle \bigr\rangle 2$
$\mathcal{P}_{ent} = \Pi\vec (0) \cdot S \vec{e}_{z} = \frac{E_{0} S}{2\mu_{0} \delta \omega}.$

$\surd$
Il reste à éliminer $\delta$ : $\frac{1}{\delta} = \frac{\mu_{0}\gamma\omega}{2}$, donc

$2 \surd 2 \surd$
$\mathcal{P}$ ent $= \frac{E_{0}S}{2\mu_{0}\omega} \frac{\mu_{0}\gamma\omega}{2} = \frac{E_{0}S}{2} \frac{\mu_{0}\gamma\omega}{2\mu^{2}\omega^{2}},$

$0$

$2 \sqrt{2}\surd$
$\mathcal{P}_{ent} = \frac{E_{0} S}{2} \frac{\gamma}{2\mu_{0}\omega} = E_{0}S \frac{\gamma}{\mu_{0}\omega}$
$2 \surd$
$4$

La puissance entrante est positive : l'énergie électromagnétique pénètre bien dans le conducteur selon
les $z$ croissants. $\square$

**Commentaire du correcteur.** Deux pièges de méthode. (i) On ne peut pas calculer un
produit de deux gr $a_{\ast}$ ndeurs en notation complexe : il faut revenir aux champs réels (ou utiliser
$\langle\Pi\vec \rangle = \frac{1}{2\mu0}Re(_{\frac{E\vec}{es}} \wedge \frac{B\vec}{rè} )$, ce qui revient au même). Prendre le produit des parties réelles des expres-
sions complex ap s coup est le calcul juste; multiplier les complexes entre eux ne l'est pas. (ii) Le
déphasage de $\pi/4$ entre $E\vec$ et $B\vec$ interdit d'écrire $\langle EB\rangle = E_{0}B_{0}/2$ : le facteur est $\frac{E0B0}{2} cos \frac{\pi}{4}$. Enfin
le sujet impose les variables de la réponse ( $E_{0},\mu_{0},\gamma,\omega,S$) : laisser $\delta$ dans le résultat final ne répond
pas à la question.
### Q35.

**Stratégie.** La puissance dissipée par effet Joule dans un volume élémentaire est l'intégrale de la
puissance volumique $\vec{\jmath}\cdot E\vec$. On prend sa valeur moyenne temporelle, en utilisant $\langle cos^{2}\rangle = 1/2$.

conducteur ohmique, section droite $S$

onde $\langle\Pi(z)\rangle S \langle\Pi(z + dz)\rangle S$

$d\mathcal{P}_{J}$

$z$
$O z z + dz$

**Figure 10** – Bilan de puissance sur la tranche $[z,z +dz]$ : la différence des flux moyens de Poynting
entrant et sortant est dissipée par effet Joule dans la tranche.

**Rédaction.** La puissance volumique instantanée cédée par le champ aux porteurs de charge est
$p_{J} = \vec{\jmath} \cdot E\vec = \gamma E^{2}$ (loi d'Ohm locale, question Q25). Avec l'expression réelle du champ obtenue en
Q30 :
$p_{J}(z,t) = \gamma E_{0}^{2}e^{-2z/\delta} cos^{2}\Bigl(\omega t - \frac{z}{\delta}\Bigr), \bigl\langle p_{J}\bigr\rangle = \frac{\gamma E_{0}}{2}^{2} e^{-2z/\delta},$

puisque la valeur moyenne temporelle du carré d'un cosinus vaut $1/2$. La tranche comprise entre $z$
et $z + dz$ a pour volume $S dz$, sur lequel $\langle p_{J}\rangle$ est uniforme (le champ ne dépend que de $z$, et $dz$ est
infinitésimal). Donc
$2 -2z/\delta$
$d\mathcal{P}_{J} = \frac{\gamma E_{0} S}{2} e dz$

La dissipation est maximale en surface et décroît deux fois plus vite que l'amplitude du champ
(l'exposant est $-2z/\delta$ car la puissance est quadratique en $E$) : l'essentiel de la dissipation a lieu dans
la première épaisseur de peau. $\square$

**Commentaire du correcteur.** Le facteur $2$ dans l'exponentielle est le point de contrôle : une
puissance est quadratique en champ, donc son atténuation caractéristique est $\delta/2$ et non $\delta$. La
deuxième erreur classique est d'oublier le $\frac{1}{2}$ de la moyenne du $cos^{2}$, ou de l'appliquer deux fois.
Enfin, la puissance dissipée par effet Joule en volume s'écrit $\vec{\jmath}\cdot E\vec$ : chercher à passer par $RI^{2}$ n'a pas
de sens ici, faute de circuit filiforme.

### Q36.

**Stratégie.** Il suffit d'intégrer l'expression de Q35 sur tout le demi-espace $z > 0$, l'intégrale d'une
exponentielle décroissante étant convergente. On compare ensuite au résultat de Q34, ce que l'énoncé
appelle « conclure ».
**Rédaction.** La puissance moyenne dissipée dans tout le conducteur semi-infini de section $S$
s'obtient en sommant les contributions de toutes les tranches; l'intégrale converge car $e^{-2z/\delta}$ est
intégrable sur $[0,+\infty[$ :

$\mathcal{P}_{J} = \int_{0}^{+\infty} \frac{\gamma E_{0}S}{2}^{2}e^{-2z/\delta} dz = \frac{\gamma E_{0}S}{2}^{2} \bigl[-\frac{\delta}{2}e^{-2z/\delta}\bigr]_{0}^{+\infty} = \frac{\gamma E_{0} S \delta}{4}^{2}.$

$\surd$
En remplaçant $\delta = \frac{2}{\mu_{0}\gamma\omega}$ :

$2 \surd 2 \surd$
$\mathcal{P}J = \frac{\gamma E_{0}S}{4} \frac{2}{\mu_{0}\gamma\omega} = \frac{E_{0}S}{4} \frac{2\gamma^{2}}{\mu_{0}\gamma\omega},$

$\sqrt{2} 2$
$\mathcal{P}_{J} = E_{0} S \frac{\gamma}{\mu_{0}\omega} = \frac{E_{0}S}{2} \frac{\gamma}{2\mu_{0}\omega}$
$2 \surd \surd$
$4$

**Conclusion.** Cette expression est **exactement** celle de la puissance électromagnétique entrant
par la section $S$ en $z = 0^{+}$, calculée à la question Q34 :

$\mathcal{P}_{J} = \mathcal{P}_{ent}.$

Toute la puissance électromagnétique qui pénètre dans le conducteur y est donc intégralement diss $z$ ip $\rightarrow$ ée $+$ p $\infty$ ar e(lff'éenteJroguielen;eils'na'cecnumsuublesisptaesr:ieennemnopyreonfnoendseuurru, ncee pqéuriioedste,cloehbérileannt éanveercgé $\Pi\vec$ tiq $\rightarrow$ ue $\vec0$ esqtusatnad-

tionnaire). L'étude quantitative valide donc la réponse qualitative de la question Q33 : **c'est bien**
**l'effet Joule qui est à l'origine de l'atténuation de l'onde**, et c'est lui qui rend possible le
blindage électromagnétique recherché en Q32. $\square$

**Commentaire du correcteur.** L'égalité $\mathcal{P}_{J} = \mathcal{P}_{ent}$ est le point d'arrivée du problème : elle
doit être écrite et commentée, faute de quoi la question n'est traitée qu'à moitié — l'énoncé dit
« conclure ». C'est aussi une auto-vérification précieuse : si les deux expression diffèrent, c'est
$\frac{s}{2}$
qu'une erreur a été commise en Q34 ou en Q35 (typiquement le facteur $cos \frac{\pi}{4} = \frac{\surd}{2}$ ou le facteur $2$

de l'exponentielle), et il est plus rentable de la chercher que de conclure de travers. Le raisonnement
énergétique complet à retenir : flux de Poynting entrant $=$ dissipation Joule totale, sans terme de
stockage puisqu'en moyenne temporelle l'énergie électromagnétique contenue dans le conducteur est
constante.

**FIN**
