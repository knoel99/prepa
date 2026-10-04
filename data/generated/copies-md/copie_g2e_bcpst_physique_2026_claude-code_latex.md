# Corrigé — Épreuve de Physique

Concours G2E, session 2026 — filière BCPST

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire du correcteur » s'appuie uniquement sur le niveau attendu en filière BCPST et sur les pièges
intrinsèques de la question, jamais sur une statistique ou une remarque de jury.

**Thème et fil directeur.** Le sujet est une promenade thermodynamique, mécanique et optique
autour d'un même objet du quotidien : l'aliment, qu'on cuit, qu'on filtre et qu'on analyse. La partie
A balaie les trois modes de cuisson : la cocotte-minute (équilibre liquide-vapeur, relation de Duperray,
loi des gaz parfaits et bilan de forces sur la soupape), le four à micro-ondes (oscillateur harmonique
amorti forcé — le modèle de l'électron élastiquement lié, prétexte à une étude complète de régime
sinusoïdal forcé) et le four traditionnel (conduction thermique et loi d'échelle diffusive $\tau = L^{2}/D_{th}$,
exploitée pour critiquer une recette de cuisine). La partie B est le cœur thermique du sujet : d'abord
le modèle à gradient nul (un premier principe, une équation différentielle du premier ordre, une
exponentielle), ensuite le profil stationnaire dans un échantillon chauffé en volume par les microondes — bilan sur une tranche, équation de la chaleur avec terme source, résolution numérique
en Python ( **odeint**) puis analytique, raccordement par la loi de Newton aux interfaces, et enfin
critique du modèle. La partie C quitte la thermique pour l'hydrodynamique en milieu poreux : loi de
Darcy, résistances hydrauliques en série, équation différentielle du volume de filtrat et exploitation
graphique linéarisée. La partie D, purement optique et beaucoup plus courte, décrit le réfractomètre
de Pulfrich : deux réfraction $\surd$ s successives dans un prisme d'angle au sommet $90^{\circ}$ conduisent à la
relation remarquable $sin\theta = N^{2} - n^{2}$, close par une analyse d'incertitude (écart normalisé).

**Carte stratégique.** Les quatre parties sont largement indépendantes; en $3$ h $30$ pour $51$ questions,
la gestion du temps est le premier critère de réussite.
— **Ordre conseillé** : D (6 questions, très rentables, à faire tôt et vite), puis A, puis B, puis C. La
partie C est la plus abstraite (analyse dimensionnelle, analogie électrique) mais elle est mécanique
une fois la loi de Darcy comprise; la partie D ne demande qu'un schéma propre et deux lois de
Snell-Descartes.
— **Dépendances internes.** En A, les questions 1 à 5 forment une chaîne (la température d'ébullition de Q2 sert en Q4 et Q5); les questions 8 à 11 forment une autre chaîne (une erreur de
signe en Q8 se propage jusqu'à Q11). En B, les questions 30 à 35 forment le bloc analytique le
plus long : Q31 conditionne Q32, Q33, Q34 et Q35. En C, tout découle de Q39-Q40 (les deux
résistances hydrauliques).
— **Questions indépendantes à ne pas manquer** : 1, 3, 6, 7, 12, 13, 16, 22, 24 à 28, 37, 38, 41,
46 et 50. Elles sont accessibles sans avoir résolu ce qui précède et représentent près du tiers du
barème.
— **Les plus coûteuses** : Q11 (passage en complexes complet), Q23 (bilan sur une tranche avec
terme source, rédaction délicate), Q42 (mise en équation de la filtration, plusieurs substitutions
enchaînées) et Q45 (application numérique à trois étages). Les garder pour la fin si le temps
manque.
— **Pièges de présentation.** L'énoncé exige explicitement des schémas soignés (Q19, Q29, Q46,
Q47) et le respect de ses notations. Un schéma d'optique faux ou absent en Q47 fait perdre
mécaniquement Q48 et Q49.

## Partie A — Cuisson des aliments

**Cuisson à la cocotte-minute**

Données : $V = 8,0$ L, $V_{eau} = 1,0$ L, $\theta_{0} = 20^{\circ}$ C ( $T_{0} = 293$ K), $P_{0} = 1$ atm $\simeq 1,0$ bar, $M =$
$18$ g $\cdot$ mo $l^{-1}$, $\rho = 1$ kg $\cdot L^{-1}$, $R = 8,31$ J $\cdot K^{-1}\cdot$ mo $l^{-1}$, et la relation de Duperray

$P_{s}(\theta) = P_{0} \bigl(\frac{\theta}{100}\bigr)^{4} , \theta$ en $\circ C.$

Le volume gazeux vaut $V_{gaz} = V - V_{eau} = 7,0$ L.

**Question 1**

**Stratégie.** L'ébullition d'un corps pur se produit lorsque sa pression de vapeur saturante égale
la pression qui règne au-dessus du liquide. Il suffit donc d'écrire $P_{s}(\theta) = P_{0}$ dans la relation de
Duperray.
**Rédaction.** Sous une pression extérieure $P_{0} = 1$ atm, l'eau bout à la température $\theta_{eb}$ telle que
$P_{s}(\theta_{eb}) = P_{0}$, soit

$P_{0} \bigl(\frac{\theta_{eb}}{100}\bigr)^{4} = P_{0} \Leftarrow\Rightarrow \bigl(\frac{\theta_{eb}}{100}\bigr)^{4} = 1 \Leftarrow\Rightarrow \theta_{eb} = 100^{\circ}C.$

$\theta_{eb} = 100^{\circ}C (T_{eb} = 373 K)$

$\square$

**Commentaire du correcteur.** Question de mise en confiance, mais elle teste une définition
précise : l'ébullition n'est pas « le moment où le liquide s'évapore », c'est le moment où la pression
de vapeur saturante atteint la pression totale régnant sur le liquide, ce qui permet la formation de
bulles de vapeur au sein même du liquide. La réponse « $100^{\circ}$ C, c'est bien connu » sans le calcul
de Duperray ne vaut rien ici : l'énoncé fournit la relation précisément pour qu'on la vérifie, et la
vérification valide au passage la constante $100$ qui figure au dénominateur.

**Question 2**

**Stratégie.** La soupape différentielle impose la pression de fonctionnement : $P = P_{0} + \Delta P$. On
réinjecte cette pression dans la relation de Duperray, en résolvant en $\theta$ par une racine quatrième.
**Rédaction.** En régime de fonctionnement, la soupape maintient à l'intérieur de la cocotte une
pression $P = P_{0} + \Delta P$. L'eau y bout donc à la température $\theta_{1}$ telle que $P_{s}(\theta_{1}) = P_{0} + \Delta P$ :

$P_{0} \bigl(\frac{\theta_{1}}{100}\bigr)^{4} = P_{0} + \Delta P =\Rightarrow \theta_{1} = 100\bigl(\frac{P_{0} + \Delta P}{P_{0}}\bigr)^{1/4} .$

Numériquement, avec $P_{0} = 1,0$ bar et $\Delta P = 1,0$ bar : $\theta_{1} = 100 \times 2^{1/4} = 100 \times 1,189$, soit

$\theta_{1} = 100\bigl(1 + \frac{\Delta P}{P_{0}}\bigr)^{1/4} \simeq 1,19 \times 10^{2 \circ}C (T_{1} \simeq 392 K)$

$\square$

**Intérêt de la cocotte.** L'aliment cuit à $119^{\circ}$ C au lieu de $100^{\circ}$ C. Les transformations physicochimiques de la cuisson (hydrolyse du collagène, gélatinisation de l'amidon, réactions de Maillard)
obéissent à une loi de type Arrhenius : leur vitesse est grossièrement multipliée par $2$ chaque fois que
la température augmente de $10$ K. Un gain de $19$ K correspond donc à un facteur $2^{1,9} \simeq 3,7$ sur les

vitesses, c'est-à-dire un temps de cuisson divisé par un facteur $3$ à $4$ — d'où le nom d'autocuiseur.
Gain annexe : la cocotte étant close, il n'y a pratiquement pas de perte par évaporation, donc pas
de dessèchement.
**Commentaire du correcteur.** Deux fautes classiques. (i) Écrire $P = \Delta P = 1$ bar : la soupape
est différentielle, elle s'ouvre quand la surpression vaut $1$ bar, donc la pression absolue vaut $2$ bar.
(ii) Sortir la racine quatrième à la calculatrice sans donner d'abord l'expression littérale, alors que
l'énoncé demande explicitement « littéralement puis numériquement ». Enfin, la justification de
l'intérêt doit être quantitative : « ça cuit plus vite » sans argument de cinétique chimique est une
demi-réponse.

**Question 3**

**Stratégie.** La soupape est un solide en équilibre sur l'orifice de section $S$ : son poids est équilibré
par la résultante des forces de pression (intérieure poussant vers le haut, atmosphérique poussant
vers le bas). La condition limite d'ouverture donne $\Delta P$.
**Rédaction.** La soupape, de masse $m$, repose sur le tuyau de section $S$. Trois forces s'exercent
sur elle, projetées sur la verticale ascendante :
— la force pressante intérieure $+P_{int}S$ (dirigée vers le haut);
— la force pressante atmosphérique $-P_{0}S$ (dirigée vers le bas);
— le poids $-mg$.
Tant que $P_{int}S - P_{0}S - mg < 0$, la soupape reste plaquée (la réaction du support compense); elle
se soulève dès que
$(P_{int} - P_{0})S = mg =\Rightarrow \Delta P = \frac{mg}{S}.$

Numériquement : $\Delta P = \frac{40 \times 10^{-3} \times 10}{4 \times 10^{-6}} = \frac{0,40}{4 \times 10^{-6}} = 1,0 \times 10^{5}$ Pa.

$\Delta P = \frac{mg}{S} = 1,0 \times 10^{5} Pa = 1,0 bar$

Il s'agit donc bien d'une soupape différentielle de $1$ bar. $\square$

$P_{0}S$ (atmosphère)
$P_{int}S$
$m$
extérieur : $P_{0}$
section $S$
$m\vec{g}$

intérieur : $P_{int}$, vapeur + air

**Commentaire du correcteur.** Le schéma ci-dessus est volontairement redondant avec le texte :
sur ce genre de question, un bilan de forces dessiné est ce qui distingue une copie complète. Le piège
est d'oublier la force pressante atmosphérique sur la face supérieure de la soupape : on trouverait
alors $P_{int} = mg/S = 1$ bar, donc une cocotte qui ne monterait jamais en pression. Autre erreur
fréquente : convertir $4$ m $m^{2}$ en $4 \times 10^{-3} m^{2}$ — une surface se convertit avec le carré du facteur,
$1$ m $m^{2} = 10^{-6} m^{2}$.

**Question 4**

**Stratégie.** L'air enfermé est un gaz parfait dont la quantité de matière et le volume ne changent
pas : sa pression partielle suit une loi isochore $p/T = cte$ entre l'état initial et l'instant de déclenchement.

**Rédaction.** L'air occupe le volume $V_{gaz} = V - V_{eau} = 7,0$ L, supposé constant (on vérifiera
en Q5 que la masse d'eau vaporisée, donc la variation de volume du liquide, est négligeable). Sa
quantité de matière $n_{air}$ est constante puisque la soupape n'a pas encore laissé échapper de gaz. En
appliquant deux fois la loi des gaz parfaits à l'air seul :
$n_{air} = \frac{P_{0}V_{gaz}}{RT_{0}} = \frac{p_{air}V_{gaz}}{RT_{1}} =\Rightarrow p_{air} = P_{0} \frac{T_{1}}{T_{0}}.$

Avec $T_{1} = \theta_{1} + 273 = 392$ K et $T_{0} = 293$ K : $p_{air} = 1,0 \times \frac{392}{293} = 1,34$ bar.

$p_{air} = P_{0}\frac{T_{1}}{T_{0}} \simeq 1,34 bar \simeq 1,3 \times 10^{5} Pa$

$\square$

**Commentaire du correcteur.** Il faut identifier l'air et la vapeur comme deux constituants
distincts d'un mélange idéal de gaz parfaits : chacun obéit à $p_{i}V = n_{i}RT$ avec le volume total du
mélange (loi de Dalton), et la pression totale est la somme des pressions partielles. Le piège est
d'appliquer $PV = nRT$ à la pression totale $2$ bar pour en tirer l'air : on mélangerait alors les deux
constituants. Piège secondaire : oublier de convertir $\theta_{1}$ en kelvins, ou utiliser $V = 8$ L au lieu de $7$ L
(ici sans effet sur le résultat, puisque $V_{gaz}$ se simplifie, mais un correcteur attend la justification).

**Question 5**

**Stratégie.** La vapeur d'eau est le second constituant gazeux : sa pression partielle se déduit de
la pression totale imposée par la soupape et de la pression partielle de l'air (loi de Dalton), puis la
loi des gaz parfaits donne $n_{eau}$ et $m_{eau} = n_{eau}M$.
**Rédaction.** Au déclenchement, la pression totale dans la cocotte vaut $P_{tot} = P_{0}+\Delta P = 2,0$ bar.
La loi de Dalton donne la pression partielle de la vapeur :

$p_{vap} = P_{tot} - p_{air} = 2,00 - 1,35 = 0,65 bar.$
La vapeur, gaz parfait occupant $V_{gaz} = 7,0 \times 10^{-3} m^{3}$ à $T_{1} = 392$ K :

$n_{eau} = \frac{p_{vap}V_{gaz}}{RT_{1}} = \frac{0,65 \times 10^{5} \times 7,0 \times 10^{-3}}{8,31 \times 392} = \frac{4,55 \times 10^{2}}{3,26 \times 10^{3}} = 0,14 mol,$

$m_{eau} = n_{eau}M = 0,14 \times 18 = 2,5 g.$

$n_{eau} = \frac{(P_{0} + \Delta P - p_{air})V_{gaz}}{RT_{1}} \simeq 0,14 mol m_{eau} \simeq 2,5 g$

$\square$

**Commentaire.** La cocotte contient initialement $m_{tot} = \rho V_{eau} = 1,0$ kg d'eau liquide. La masse
vaporisée représente donc $2,5/1000 = 0,25\%$ de l'eau : la phase liquide n'est pratiquement pas
entamée, ce qui justifie a posteriori d'avoir traité $V_{gaz} = 7$ L comme une constante en Q4, et
explique qu'une cocotte puisse fonctionner longtemps sans se dessécher (tant que la soupape ne
chasse pas trop de vapeur).
**Commentaire du correcteur.** Cette question mérite une remarque d'honnêteté physique, et
l'énoncé y invite en demandant de « commenter ». Le modèle proposé n'est pas strictement cohérent :
si l'eau bout réellement à $119^{\circ}$ C (Q2), sa vapeur est saturante, donc $p_{vap} = P_{s}(119^{\circ}C) = 2,0$ bar,
et la pression totale serait $p_{air} + p_{vap} = 3,3$ bar, incompatible avec une soupape tarée à $2$ bar. La
physique réelle lève la contradiction : la soupape s'ouvre une première fois vers $93^{\circ}$ C (résolution de
$T/T_{0}+(\theta/100)^{4} = 2$), chasse progressivement l'air, et le régime permanent s'établit lorsque la cocotte
ne contient pratiquement plus que de la vapeur d'eau pure à $2$ bar, c'est-à-dire à $119^{\circ}$ C — ce qui
valide le résultat de Q2. Avec cette seconde lecture ( $p_{vap} = 2,0$ bar), on trouverait $n_{eau} = 0,43$ mol
et $m_{eau} = 7,7$ g : même ordre de grandeur, même conclusion. Signaler cette incohérence, comme l'y
autorise explicitement l'en-tête du sujet, est valorisé; l'ignorer ne l'est pas.

**Cuisson par micro-ondes**

**Question 6**

**Stratégie.** Relation de dispersion dans le vide $\lambda = c/f$, puis comparaison au domaine visible
( $400$– $800$ nm).
**Rédaction.** Une onde électromagnétique de fréquence $f$ se propage dans le vide à la célérité $c$,
d'où
$\lambda = \frac{c}{f} = \frac{3,00 \times 10^{8}}{3,0 \times 10^{9}} = 0,10 m.$

$\lambda = \frac{c}{f} = 10 cm$

Le domaine visible s'étend de $\lambda_{v} \simeq 400$ nm (violet) à $800$ nm (rouge), soit environ $0,5 \mu$ m. Le rapport
vaut
$\frac{\lambda}{\lambda_{v}} \simeq \frac{0,10}{5 \times 10^{-7}} = 2 \times 10^{5}.$

La longueur d'onde des micro-ondes est donc environ $10^{5}$ fois plus grande que celle de la lumière
visible. $\square$

**Commentaire du correcteur.** Le chiffre à retenir, $\lambda \simeq 12,2$ cm pour les fours réels (2,45 GHz),
est de l'ordre de la taille de la cavité : c'est pourquoi une onde stationnaire s'y installe, avec des
nœuds et des ventres — d'où le plateau tournant, qui promène l'aliment à travers les ventres du
champ. Une copie qui fait ce lien gagne beaucoup. Piège de forme : donner $\lambda$ sans unité, ou comparer
« $10$ cm et $500$ nm » sans calculer le rapport, alors que l'énoncé demande une comparaison.

**Question 7**

**Stratégie.** Reprendre les deux définitions : monochromatique = une seule fréquence; sinusoïdale
= dépendance temporelle en $cos(\omega t + \varphi)$.
**Rédaction.** L'antenne émet à une fréquence unique et bien déterminée $f = 3$ GHz : le spectre de
l'onde se réduit à une seule composante, l'onde est donc monochromatique (« d'une seule couleur », au
sens d'une seule fréquence). Les champs associés dépendent du temps selon une fonction sinusoïdale
du type $E\vec(M,t) = E\vec_{0} cos(\omega t -\vec k \cdot\vec{r} + \varphi)$ avec $\omega = 2\pi f = 1,9 \times 10^{10}$ rad $\cdot s^{-1}$ : l'onde est sinusoïdale.

une seule fréquence $f \Rightarrow$ monochromatique$;$ dépendance en $cos(\omega t + \varphi) \Rightarrow$ sinusoïdale

$\square$

**Commentaire du correcteur.** Attention à ne pas confondre monochromatique et polarisée (qui
concerne la direction de $E\vec$), ni avec plane (qui concerne la géométrie des surfaces d'onde). Une onde
rigoureusement monochromatique est une idéalisation : un train d'onde de durée finie $\Delta t$ possède
une largeur spectrale $\Delta f \sim 1/\Delta t$. Le mentionner est un plus, à condition de ne pas s'y perdre : la
question vaut peu de points et doit être expédiée en trois lignes.

**Question 8**

**Stratégie.** Système : l'électron, de masse $m$ et de charge $q = -e$. Référentiel galiléen. On projette
la deuxième loi de Newton sur $\vec{e}_{x}$ en sommant les trois forces données.
**Rédaction.** Système : l'électron, ponctuel, de masse $m$ et de charge $q = -e$. Référentiel : celui
du noyau fixe, supposé galiléen. Bilan des forces (le poids est négligé) :

$F\vec_{las} = -kx\vec{e}_{x}, F\vec_{fr} = -\frac{m}{\tau} \frac{dx}{dt} \vec{e}_{x}, F\vec_{lec} = qE_{0} cos(\omega t)\vec{e}_{x}.$

La deuxième loi de Newton $m\frac{d^{2}\vec r}{dt^{2}} = \sum F\vec$, projetée sur $\vec{e}_{x}$, donne

$m\frac{d^{2}x}{dt^{2}} = -kx - \frac{m}{\tau} \frac{dx}{dt} + qE_{0} cos(\omega t),$

soit, en regroupant les termes en $x$ au premier membre,

$m\frac{d^{2}x}{dt^{2}} + \frac{m}{\tau} \frac{dx}{dt} + kx = qE_{0} cos(\omega t) = -eE_{0} cos(\omega t)$

$\square$

$F\vec_{lec}$
$\oplus$ **électron** $F\vec lqas= -e$**, masse** $m$
$x$
$O$ **: noyau**
$\frac{+e (fixe) \vec}{x(t)}Ffr$

**Commentaire du correcteur.** Trois exigences de rédaction, souvent négligées, sont attendues :
préciser le système, le référentiel et sa nature galiléenne. Sur le fond, le piège est le signe de la charge :
la force électrique s'écrit $qE\vec$ avec $q = -e < 0$, donc l'électron est poussé dans le sens **opposé** au
champ. Beaucoup de copies écrivent $+eE_{0} cos(\omega t)$; l'erreur ne change pas l'amplitude $A_{m}$ (question
11) mais décale la phase $\varphi$ de $\pi$. Ne pas oublier non plus que les forces de rappel et de frottement
s'écrivent avec un signe $-$ **déjà inclus** dans l'énoncé : les recopier avec un signe supplémentaire est
une faute grave (l'oscillateur deviendrait instable).

**Question 9**

**Stratégie.** Diviser par $m$ et identifier la forme canonique de l'oscillateur harmonique amorti
forcé, $x\ddot + \frac{\omega0}{Q}x\dot + \omega_{0}^{2}x = f(t)$.

**Rédaction.** En divisant l'équation précédente par $m$ :

$\frac{d^{2}x}{dt^{2}} + \frac{1}{\tau} \frac{dx}{dt} + \frac{k}{m} x = \frac{qE_{0}}{m} cos(\omega t).$

$\sqrt{k/m}$
On pose $\omega_{0} =$ (pulsation propre) et $Q = \omega_{0}\tau$ (facteur de qualité) :

$2 \surd$
$\frac{d^{2}x}{dt^{2}} + \frac{\omega_{0}}{Q} \frac{dx}{dt} + \omega_{0}x = \frac{qE_{0}}{m} cos(\omega t), \omega_{0} = \frac{k}{m}, Q = \omega_{0}\tau$

$\square$

**Commentaire du correcteur.** La « forme canonique » suppose un coefficient $1$ devant $x\ddot$ :
oublier de diviser par $m$ est l'erreur la plus fréquente. On peut aussi écrire le terme d'amortissement
$2\lambda x\dot$ avec $\lambda = 1/(2\tau)$, mais la forme avec $Q$ est préférable ici car $\tau$ est déjà un temps : $Q = \omega_{0}\tau$
compare la durée d'amortissement à la période propre, et le lecteur voit immédiatement que $Q \gg 1$
correspond à un oscillateur peu amorti.

**Question 10**

**Stratégie.** La pulsation propre est celle des oscillations libres non amorties : on annule le frottement et l'excitation, et on reconnaît l'équation de l'oscillateur harmonique. Une vérification dimensionnelle confirme.

**Rédaction.** En l'absence de frottement ( $1/\tau = 0$) et d'excitation ( $E_{0} = 0$), l'équation se réduit
à $x\ddot+ \frac{k}{m}x = 0$, équation de l'oscillateur harmonique dont les solutions sont sinusoïdales de pulsation

$\omega_{0}$ telle que $\omega_{0}^{2} = k/m$ :
$\surd$
$\omega_{0} = \frac{k}{m}$

$-_{1} -_{2} -_{2} \sqrt{k/m} -_{1}$
Vérification dimensionnelle : $[k] =$ N $\cdot$ m $=$ kg $\cdot$ s , donc $[k/m] =$ s et $[ ] =$ s , bien une
pulsation. $\square$

$\sqrt{k/m}$
**Commentaire du correcteur.** La question dit « en justifiant » : donner $\omega_{0} =$ sans un
mot de justification coûte la moitié des points. La justification la plus économique est celle donnée cidessus (annulation des termes d'amortissement et d'excitation), complétée par l'homogénéité. Piège
d'ordre de grandeur : pour un électron élastiquement lié dans un atome, $\omega_{0} \sim 10^{16}$ rad $\cdot s^{-1}$ (domaine
ultraviolet), donc $\omega \ll \omega_{0}$ pour une micro-onde à $\omega = 1,9\times 10^{10}$ rad $\cdot s^{-1}$ : on travaille très loin de la
résonance d'élongation, en régime quasi-statique. Ce constat, réutilisé en Q11, distingue une copie
qui « voit » la physique d'une copie qui calcule.

**Question 11**

**Stratégie.** On associe à $x(t) = A_{m} cos(\omega t + \phi)$ l'amplitude complexe $\frac{X}{le} = A_{m}e^{j\phi}$, on remplace
$d/dt$ par $j\omega$, on résout l'équation algébrique obtenue, puis on prend modu et argument.
**Rédaction.** On pose $x(t) = Re(x(t))$ avec $x(t) = X e^{j\omega t}$ et $X = A_{m}e^{j\phi}$, l'excitation étant
représentée par $\frac{qE_{0}}{m}e^{j\omega t}$. En régime permanent (le régime transitoire, amorti en $e^{-t/2\tau}$, a disparu),

la dérivation temporelle revient à multiplier par $j\omega$ :

$\bigl(-\omega^{2} + \frac{j\omega}{\tau} + \omega_{0}^{2}\bigr)X = \frac{qE_{0}}{m} =\Rightarrow X = \frac{qE_{0}/m}{\bigl(\omega^{2} - \omega^{2}\bigr) + j}_{\frac{\omega}{\tau}}.$

$0$

En prenant le module (avec $q = -e$, donc $\vert q\vert = e$) :

$A_{m} = \vert X\vert = \surd_{\frac{eE_{0}/m}{\bigl( 2 2\bigr)^{2}}}$
$\omega_{0} - \omega + \frac{\omega^{2}}{\tau^{2}}$

edt'oeùn prenant l'argument, $\phi = arg(qE_{0}/m)-arg\bigl(\omega_{0}^{2} - \omega^{2} + j\omega/\tau\bigr)$. Comme $q < 0$, $arg(qE_{0}/m) = \pi$,

$\phi = \pi - arctan\bigl(\frac{\omega/\tau}{\omega^{2} - \omega^{2}}\bigr) [$ modulo $2\pi],$ pour $\omega < \omega_{0}$

$\frac{0}{: A est l'amplitude de l'élongation en régime si}$
Noms de ces termes $m$ **nusoïdal forcé** (ou
amplitude de réponse); $\phi$ est le **déphasage** de la réponse $x(t)$ par rapport à l'excitation $E_{0} cos(\omega t)$.
$\square$

Cas du four à micro-ondes : ici $\omega \ll \omega_{0}$ et $\omega/\tau \ll \omega_{0}^{2}$, d'où $A_{m} \simeq eE_{0}/(m\omega_{0}^{2}) = eE_{0}/k$ et $\phi \simeq \pi$ :
l'électron suit le champ quasi instantanément, en opposition de phase avec lui (il est de charge
négative). Le dipôle induit $\vec{p} = qx\vec{e}_{x}$ est donc en phase avec $E\vec$, et le léger retard dû au frottement ( $\phi$
un peu inférieur à $\pi$) est précisément ce qui produit la dissipation, donc l'échauffement de l'aliment.

$Q = 5$
$Q = 2$
). $4$
a $Q = 0,5$
.
u(
$A^{m} 2$
régime quasi-statique : $A_{m} \rightarrow eE_{0}/k$

$0$
$0 0.5 1 1.5 2 2.5$
$\omega/\omega_{0}$

**Commentaire du correcteur.** La méthode complexe doit être énoncée : dire qu'on cherche
$x$ lsaig $=$ snoe $R$ lud $e$ te $($ i $o_{\frac{x}{q}}$ n$)$.dpTaanrrostiislcauppliièhègraeessee..n((ii)ri)éOgÉiumcbreliirepere $\phi$ rqmu $=$ ea$-$ n $A$ e $a_{m}$ n $r$ t $c$ e $t$ ss $a$ ot $n$ up $($ s$.$ af$.$ ro$.)$ rcmosnaevncesondmtiisopcnluetxpeeor,silqteiuvseeig, $d$ nc$/$ ee $d$ d $t$ qeu $\rightarrow$ i $\omega o_{2}j$ b$-\omega$ li,g $\omega$ e $e_{2}$ tà:sulraerptfooounrttcetqrioulnee

$0$
$arctan$ ne couvre que $] - \pi/2,\pi/2[$, or le déphasage balaie tout un intervalle de largeur $\pi$ q $\surd$ u nd
$\frac{a}{2}$
$\frac{e 0 à +\infty. (i}{1 - 1/(2Q^{2})}$
$\omega$ varie d ii) Confondre la résonance en élongation (qui n'existe que si $Q > 1/$ , à
$\omega_{r} = \omega_{0}\surd$ ) et la résonance en vitesse (toujours présente, exactement à $\omega = \omega_{0}$).

**Cuisson traditionnelle**

**Question 12**

**Stratégie.** Question de cours : lister les caractéristiques du transfert conductif, en les opposant
à la convection et au rayonnement.
**Rédaction.** Le transfert thermique par **conduction** présente les propriétés suivantes.
— Il s'effectue sans transport macroscopique de matière : l'énergie se propage de proche en proche
par agitation thermique (collisions entre molécules, vibrations du réseau — phonons —, et déplacement des électrons libres dans les métaux). C'est ce qui le distingue de la convection.
— Il ne nécessite pas de rayonnement : il exige au contraire un milieu matériel (il n'y a pas de
conduction dans le vide).
— Il est spontanément dirigé des zones chaudes vers les zones froides, conformément au deuxième
principe : c'est un phénomène irréversible, générateur d'entropie.
— Itlheesrtmdiqéucreit(epnarWla $\cdot$ m **l** $o_{-}i_{1}$ **d** $\cdot$ K $e_{-}F_{1}$ **o**) **u**; **r** le **ie** s **r** ig $\vec{\jmath_{t}}n_{h}$ e $=--$ tr $\lambda$ ad$-g-$ u $ra\rightarrow$ it $d$ p $T$ r,élciinsééamireentetlelopcoailne,topùré $\lambda$ cé $>$ de $0$ nte.st la conductivité

— C'est un phénomène diffusif : le temps caractéristique varie comme le carré de la distance ( $\tau =$
$L^{2}/D_{th}$), et non linéairement. La conduction est donc très efficace à petite échelle et très lente à
grande échelle.
$\square$

**Commentaire du correcteur.** « En quelques lignes » ne signifie pas « en une ligne » : cinq
propriétés bien identifiées valent mieux qu'un paragraphe vague. L'erreur la plus fréquente est de
décrire en fait la convection (« l'air chaud monte ») ou d'affirmer que la conduction est « le transfert
le plus rapide ». Les ordres de grandeur discriminent une bonne copie : $\lambda \simeq 0,6$ W $\cdot m^{-1}\cdot K^{-1}$ pour
l'eau, $\simeq 400$ pour le cuivre, $\simeq 0,025$ pour l'air (d'où le rôle isolant de l'air immobile dans les matériaux
alvéolaires... et dans un four).

**Question 13**

**Stratégie.** Isoler $D_{th}$ dans la loi d'échelle et écrire l'équation aux dimensions.

**Rédaction.** De $\tau = \frac{L^{2}}{D_{th}}$ on tire $D_{th} = \frac{L^{2}}{\tau}$, d'où l'équation aux dimensions

$[D_{th}] = \frac{[L]^{2}}{[\tau]} = L^{2} T^{-1}.$

$D_{th}$ s'exprime en $m^{2} \cdot s^{-1}$

$\square$

**Commentaire du correcteur.** Unité commune à **tous** les coefficients de diffusion (diffusion
de matière, de quantité de mouvement — la viscosité cinématique $\nu = \eta/\rho$ — et de chaleur) :
c'est la signature des phénomènes diffusifs. On peut ajouter que $D_{th} = \lambda/(\rho c)$, ce qui se vérifie
dimensionnellement, et que pour l'eau $D_{th} \simeq 1,4\times10^{-7} m^{2}\cdot s^{-1}$ : le temps de diffusion sur $1$ cm vaut
alors $\tau = 10^{-4}/1,4\times10^{-7} \simeq 700$ s, soit une dizaine de minutes — un ordre de grandeur culinairement
très parlant.

**Question 14**

**Stratégie.** La masse est proportionnelle au volume ( $\rho$ uniforme), lui-même proportionnel à $R^{3}$
pour une sphère. Le rapport des masses fixe le rapport des rayons.
**Rédaction.** Pour une préparation sphérique homogène de rayon $R$ et de masse volumique $\rho$ :

$m = \rho V = \rho \cdot \frac{4}{3}\pi R^{3} \propto R^{3}.$

En comparant les deux préparations, de masses $m$ et $2m$ :

$\frac{2m}{m} = \bigl(\frac{R_{2}}{R_{1}}\bigr)^{3} = 2 =\Rightarrow R_{2} = 2^{1/3}R_{1} \simeq 1,26R_{1}$

$\square$

**Commentaire du correcteur.** Doubler la masse n'augmente le rayon que de $26\%$ : c'est l'idéeforce de toute la sous-partie. Piège : écrire $R_{2} = 2R_{1}$ par réflexe de proportionnalité. Le correcteur
attend explicitement l'hypothèse « masse volumique identique pour les deux préparations », faute
de quoi la conclusion est fausse (une dinde et un soufflé n'ont pas la même masse volumique).

**Question 15**

**Stratégie.** Le temps de cuisson est le temps caractéristique de diffusion thermique jusqu'au
cœur : $\Delta t \propto R^{2}/D_{th}$, avec $D_{th}$ identique pour les deux préparations.

**Rédaction.** La cuisson est terminée lorsque la chaleur a diffusé de la surface jusqu'au cœur, sur
la longueur caractéristique $L = R$; le temps de cuisson est donc $\Delta t = R^{2}/D_{th}$. Les deux préparations
étant de même nature, $D_{th}$ est commun, d'où

$\frac{\Delta t_{2}}{\Delta t_{1}} = \bigl(\frac{R_{2}}{R_{1}}\bigr)^{2} = \Bigl(2^{1/3}\Bigr)^{2} = 2^{2/3}.$

$\Delta t_{2} = 2^{a} \Delta t_{1}$ avec $a = \frac{2}{3} \simeq 0,67, 2^{2/3} \simeq 1,59$

$\square$

**Critique de l'indication culinaire.** « Compter $1$ h $30$ par kilo » signifie $\Delta t \propto m$, c'est-à-dire
un exposant $a = 1$ : le livre de cuisine suppose que le temps de cuisson est **proportionnel** à la masse.
La physique de la diffusion donne au contraire $\Delta t \propto R^{2} \propto m^{2/3}$, donc une croissance nettement plus
lente. Concrètement, en calant les deux lois sur une dinde de $1$ kg cuite en $1$ h $30$ :

Masse de la dinde $1$ kg $3$ kg $6$ kg

Règle du livre ( $\propto m$) $1$ h $30 4$ h $30 9$ h $00$
Loi diffusive ( $\propto m^{2/3}$) $1$ h $30 3$ h $07 4$ h $57$

La règle empirique surestime donc fortement le temps de cuisson des grosses pièces (près du double
pour $6$ kg) : la dinde serait desséchée. Elle n'est acceptable que sur une plage étroite de masses,
autour de celle qui a servi à la calibrer.
**Commentaire du correcteur.** La question demande une critique argumentée : comparer les
exposants ( $1$ contre $2/3$) et chiffrer l'écart sur un cas concret. Deux réserves méritent d'être signalées,
et distinguent une excellente copie : (i) le modèle suppose la préparation sphérique et homogène,
alors qu'une dinde est allongée et creuse — la longueur caractéristique pertinente est la plus petite
dimension, pas le rayon équivalent; (ii) il suppose le transfert limité par la conduction interne, ce
qui exige un nombre de Biot $Bi = hR/\lambda \gg 1$; dans le cas contraire (Q16-Q21, modèle à gradient
nul), le temps de cuisson est piloté par $mc/(hS) \propto R$, donc $a = 1/3$.
## Partie B — Évolution temporelle et spatiale de la température lors
## de la cuisson

**Cas des systèmes à gradient de température nul**

Un corps de masse $m$, de capacité thermique massique $c$, de surface d'échange $S$, de température
uniforme $T(t)$ (approximation LCM), initialement à $T_{i}$, est plongé à $t = 0$ dans un four à $T_{f} > T_{i}$,
le transfert à la paroi étant caractérisé par le coefficient conducto-convectif $h$.

**Question 16**

**Stratégie.** Loi de Newton du transfert conducto-convectif : le flux échangé est proportionnel à
la surface et à l'écart de température entre le corps et le milieu.
**Rédaction.** Le flux thermique conducto-convectif reçu par le corps à travers sa surface $S$ s'écrit,
d'après la loi de Newton,
$\frac{\Phi_{cc} = hS (T_{f} - T(t))}{-1}$

Il s'exprime en watts, $h$ en W $\cdot m^{-2}\cdot$ K . Comme $T_{f} > T_{i}$, on a $\Phi_{cc} > 0$ tant que le corps est plus
froid que le four : il reçoit effectivement de l'énergie, et $\Phi_{cc} \rightarrow 0$ lorsque $T \rightarrow T_{f}$. $\square$

**Commentaire du correcteur.** Le signe est l'unique difficulté, et il se contrôle par le raisonnement physique donné ci-dessus, jamais par mémorisation. Une copie qui écrit $\Phi = hS(T - T_{f})$ doit
alors préciser qu'il s'agit du flux cédé par le corps; sinon elle obtiendra en Q17 une exponentielle
divergente. Deuxième exigence : préciser l'unité de $h$, car l'énoncé dit « en fonction des données »
sans les définir toutes.

**Question 17**

**Stratégie.** Premier principe appliqué au corps entre $t$ et $t + dt$ : la phase condensée étant
incompressible et indilatable, $dU = mcdT$ et le travail est nul; il reste $mcdT = \Phi_{cc} dt$.
**Rédaction.** Système : le corps à cuire, de masse $m$, phase condensée incompressible et indilatable, de température uniforme $T(t)$ (hypothèse LCM). Entre $t$ et $t + dt$, le premier principe s'écrit

$dU = \delta W + \delta Q.$

Le travail des forces de pression est nul (volume constant) : $\delta W = 0$. Le transfert thermique reçu
vaut $\delta Q = \Phi_{cc} dt = hS(T_{f} - T)dt$. Pour une phase condensée, $dU = mcdT$. Donc

$mcdT = hS (T_{f} - T)dt =\Rightarrow \frac{dT}{dt} + \frac{hS}{mc} T = \frac{hS}{mc} T_{f}.$

$\frac{dT}{dt} + AT = B$ avec $A = \frac{hS}{mc} (s^{-1}), B = \frac{hS T_{f}}{mc} = AT_{f} (K \cdot s^{-1})$

$\square$

**Commentaire du correcteur.** Le bilan doit être écrit, pas seulement invoqué : système, durée
élémentaire, $dU = \delta W + \delta Q$, puis chaque terme justifié. Deux pièges. (i) Écrire $dH$ au lieu de
$dU$ : pour une phase condensée les deux sont confondus ( $H = U + PV$ avec $PV$ négligeable et $V$
constant), mais il faut le dire. (ii) Oublier que $T_{f}$ est une constante, et donc « intégrer » $B$ comme
s'il dépendait du temps. Contrôle utile : $A$ est homogène à l'inverse d'un temps, ce qui annonce la
constante de temps $\tau_{th} = 1/A = mc/(hS)$ de la question suivante.

**Question 18**

**Stratégie.** Équation linéaire du premier ordre à coefficients constants avec second membre
constant : solution générale de l'équation homogène plus solution particulière constante, puis condition initiale.
**Rédaction.** On note $\tau_{th} = \frac{1}{A} = \frac{mc}{hS}$.

— Solution de l'équation homogène : $T_{h}(t) = \alpha e^{-t/\tau_{th}}$, $\alpha$ constante.
— Solution particulière (régime permanent, $dT/dt = 0$) : $T_{p} = B/A = T_{f}$, ce qui est physiquement
satisfaisant — le corps finit par prendre la température du four.
D'où $T(t) = T_{f} + \alpha e^{-t/\tau_{th}}$. La condition initiale $T(0) = T_{i}$ impose $\alpha = T_{i} - T_{f}$ :

$T(t) = T_{f} + (T_{i} - T_{f})e^{-t/\tau_{th}} = T_{f} - (T_{f} - T_{i})e^{-hSt/(mc)}, \tau_{th} = \frac{mc}{hS}$

$\square$

**Commentaire du correcteur.** Vérifications à faire figurer, elles coûtent deux lignes et rapportent : $T(0) = T_{f} + T_{i} - T_{f} = T_{i} \checkmark$ et $T(+\infty) = T_{f} \checkmark$. L'erreur classique consiste à écrire
$T(t) = T_{i}e^{-t/\tau} + T_{f}$, qui ne vérifie pas la condition initiale. Autre point : $\tau_{th} = mc/(hS)$ croît
comme $R$ pour un corps sphérique ( $m \propto R^{3}$, $S \propto R^{2}$) — à rapprocher du commentaire de la
question 15.

**Question 19**

**Stratégie.** Exponentielle croissante saturante : partir de $T_{i}$, tendre vers l'asymptote $T_{f}$, faire
figurer la tangente à l'origine qui coupe l'asymptote en $t = \tau_{th}$ et le point remarquable $T(\tau_{th}) =$
$T_{i} + 0,63(T_{f} - T_{i})$.

**Rédaction.**

$T_{f}$
asymptote $T = T_{f}$

$T_{i} + 0,63(T_{f} - T_{i})$
$T T(t) = Tf - (Tf - Ti)e^{-t/\tau_{th}}$

tangente à l'origine

$T_{i}$

$0 \tau th 2\tau_{th} 3\tau_{th} 4\tau_{th} 5\tau_{th}$

$t$

La courbe part de $T_{i}$ à $t = 0$ avec une pente initiale $\bigl(\frac{dT}{dt}\bigr)_{0} = \frac{T_{f} - T_{i}}{\tau_{th}} > 0$, croît de façon monotone

et concave, et tend asymptotiquement vers $T_{f}$ sans jamais l'atteindre. La tangente à l'origine coupe
l'asymptote à $t = \tau_{th}$ ; à $t = 5\tau_{th}$ l'écart résiduel ne vaut plus que $0,7\%$ de l'écart initial. $\square$

**Commentaire du correcteur.** Un « tracé d'allure » n'est pas un gribouillis : on attend les axes
nommés, les deux températures $T_{i}$ et $T_{f}$ repérées, l'asymptote en pointillés, la tangente à l'origine
et la lecture graphique de $\tau_{th}$. L'erreur de fond serait de dessiner une droite ou une courbe qui coupe
$T_{f}$ : la température ne peut pas dépasser celle du four (deuxième principe).

**Question 20**

**Stratégie.** Inverser la relation $T(\Delta t) = T_{f} - (T_{f} - T_{i})e^{-\Delta t/\tau_{th}}$ en isolant l'exponentielle puis en
prenant le logarithme.
**Rédaction.** On cherche $\Delta t$ tel que la température atteigne la valeur $T(\Delta t)$ imposée (par exemple
$70^{\circ}$ C à cœur pour une volaille) :

$T(\Delta t) = T_{f} - (T_{f} - T_{i})e^{-\Delta t/\tau_{th}} \Leftarrow\Rightarrow e^{-\Delta t/\tau_{th}} = \frac{T_{f} - T(\Delta t)}{T_{f} - T_{i}}.$

En passant au logarithme népérien (l'argument est bien dans $]0,1]$ puisque $T_{i} \leq T(\Delta t) < T_{f}$) :

$\Delta t = \tau_{th} ln\bigl(\frac{T_{f} - T_{i}}{T_{f} - T(\Delta t)}\bigr) = \frac{mc}{hS} ln\bigl(\frac{T_{f} - T_{i}}{T_{f} - T(\Delta t)}\bigr)$

$\square$

**Commentaire du correcteur.** Bien vérifier le sens de la fraction : le numérateur doit être le
**p** $T$ d **l** é $($ **u** f $\Delta$ **s** au $t$ **g**$)$ t **ra** s $\rightarrow$ **n** tr **d** u $T$ c $d_{f}$ teu:srevdliesdueerxlléaacacturetmiss,spopénroauàtrubrqaeussedeuletefolmougpraéerrilatlethu-mmreeê.msPoeiiètdgepemonsauitnmidf.éerrOiaqniutenuo:ntleatreafmoqrpmuseuinl $\Delta$ efi $t$ nesi $\rightarrow$,t cter $+$ èqs $\infty$ usieqneussaitbnlldee

à $T_{f} - T(\Delta t)$, écart de deux grandeurs proches — d'où l'intérêt culinaire d'un four nettement plus
chaud que la cible.

**Question 21**

**Stratégie.** Intégrer $\Phi_{cc}(t) = hS(T_{f} - T(t))$ entre $0$ et $\Delta t$ en utilisant l'expression de $T(t)$;
l'intégrale d'une exponentielle est immédiate.
**Rédaction.** D'après Q18, $T_{f}-T(t) = (T_{f}-T_{i})e^{-t/\tau_{th}}$, donc $\Phi_{cc}(t) = hS(T_{f}-T_{i})e^{-t/\tau_{th}}$. L'énergie
thermique reçue pendant $\Delta t$ vaut
$Q = \int_{0}^{\Delta t} \Phi_{cc}(t)dt = hS (T_{f} - T_{i})\int_{0}^{\Delta t} e^{-t/\tau_{th}}dt = hS (T_{f} - T_{i})\tau_{th} \Bigl(1 - e^{-\Delta t/\tau_{th}}\Bigr).$

Comme $hS \tau_{th} = hS \cdot \frac{mc}{hS} = mc$ :

$Q = mc(T_{f} - T_{i})\Bigl(1 - e^{-hS\Delta t/(mc)}\Bigr)$

$\square$

Contrôle. On peut retrouver ce résultat sans intégrale : le premier principe entre $0$ et $\Delta t$ donne
directement $Q = \Delta U = mc(T(\Delta t) - T_{i})$, et en remplaçant $T(\Delta t)$ par son expression on retombe
spuorurlapmorêtmeretfoourtmluelec.orPpasrdaeill $T$ euràs $TQ$. $\rightarrow mc(T_{f} - T_{i})$ quand $\Delta t \rightarrow \infty$ : c'est bien l'énergie nécessaire
$i f$
**Commentaire du correcteur.** L'énoncé impose « par intégration du flux » : le contrôle par
le premier principe est un bonus, pas un substitut. Deux erreurs fréquentes : intégrer $hS(T_{f} - T)$
en traitant $T$ comme une constante (ce qui donnerait $Q = hS(T_{f} - T_{i})\Delta t$, faux et non borné), et
oublier le facteur $\tau_{th}$ issu de la primitive de l'exponentielle. La simplification $hS\tau_{th} = mc$ est ce qui
permet d'exprimer $Q$ « en fonction de $m,h,c,S,T_{f},T_{i}$ et $\Delta t$ » comme demandé.

**Profil de température en régime stationnaire dans un four à micro-ondes**

Échantillon parallélépipédique de section $S$, d'épaisseur $2e$ selon $Ox$ (donc $-e \leq x \leq e$), de
conductivité $\lambda$, chauffé en volume par une puissance moyenne uniforme $\mathcal{P}$ ; milieu extérieur à $T_{0}$.

**Question 22**

**Stratégie.** Énoncer la loi de Fourier vectorielle, la projeter sur $Ox$ dans le cas unidimensionnel,
puis définir et unifier chaque grandeur.
**Rédaction.** La loi de Fourier relie le vecteur densité de flux thermique au gradient de température :

$\vec{\jmath_{t}}_{h} = -\lambda-g-ra\rightarrow dT$ soit, ici (problème unidimensionnel d'axe $Ox) \vec{\jmath_{t}}_{h} = -\lambda\frac{dT}{dx} \vec{e}_{x}$

Le flux thermique traversant la section $S$ (normale à $\vec{e}_{x}$) s'en déduit : $\Phi(x) = \vec{\jmath_{t}}_{h} \cdot \vec{e}_{x} S = -\lambda S\frac{dT}{dx}$.

Grandeur Signification Unité SI
$\vec{\jmath_{t}}_{h}$ densité surfacique de flux thermique W $\cdot m^{-2}$
$\lambda$ conductivité thermique du matériau ( $\lambda > 0$) W $\cdot m^{-1}\cdot K^{-1}$
$T$ température (champ scalaire) K
$dT/dx$ gradient de température selon $Ox$ K $\cdot m^{-1}$
$\Phi$ flux thermique (puissance) à travers $S$ W

Le signe $-$ traduit le deuxième principe : l'énergie descend les températures. $\square$

**Commentaire du correcteur.** L'énoncé demande « la signification et l'unité des différentes
grandeurs » : un tableau est la forme la plus lisible et la plus rapide. Confusion à éviter absolument :
$\vec{\jmath_{t}}_{h}$ (W $\cdot m^{-2}$) et $\Phi$ (W) ne sont pas la même grandeur; le facteur $S$ les sépare. Confusion voisine : $\lambda$
(conductivité) et $D_{th}$ (diffusivité, $m^{2}\cdot s^{-1}$), reliées par $D_{th} = \lambda/(\rho c)$.

**Question 23**

**Stratégie.** Le signe de $dT/dx$ se lit sur la symétrie du problème (source uniforme, refroidissement
par les deux faces $\Rightarrow$ maximum au centre). Le bilan se fait sur la tranche $[x,x + dx]$ en régime
stationnaire : ce qui entre, plus ce qui est créé, égale ce qui sort.

**Rédaction.** Signe du gradient. La puissance est déposée uniformément dans tout le volume, et
l'échantillon n'est refroidi que par ses deux faces $x = \pm e$. Le problème est invariant par la symétrie
$x \mapsto -x$, donc $T$ est une fonction paire : $T$ est maximale en $x = 0$ et l'énergie doit s'écouler du
centre vers les faces, c'est-à-dire dans le sens $+\vec{e}_{x}$ pour $x > 0$. Or $\vec{\jmath_{t}}_{h} \cdot \vec{e}_{x} = -\lambda dT/dx > 0$ avec
$\lambda > 0$, donc
$\frac{dT}{dx} < 0$ pour $x > 0.$

Bilan sur une tranche. On considère la tranche comprise entre $x$ et $x + dx$, de volume $S dx$.
La puissance volumique déposée par le four vaut $p_{v} = \frac{\mathcal{P}}{V_{ch}} = \frac{\mathcal{P}}{2eS}$ (le volume total de l'échantillon

est $2e \times S$). En régime stationnaire, l'énergie interne de la tranche est constante : sur la durée $dt$,
l'énergie qui entre par la face $x$ plus l'énergie créée dans la tranche égale l'énergie qui sort par la
face $x + dx$ (les faces latérales n'échangent rien par hypothèse) :

$\Phi(x)dt + p_{v} S dxdt = \Phi(x + dx)dt =\Rightarrow \frac{d\Phi}{dx} = p_{v}S = \frac{\mathcal{P}}{2e}.$

En reportant $\Phi(x) = -\lambda S\frac{dT}{dx}$ :

$-\lambda S\frac{d^{2}T}{dx^{2}} = \frac{\mathcal{P}}{2e} =\Rightarrow \lambda\frac{d^{2}T}{dx^{2}} + \frac{\mathcal{P}}{2eS} = 0$

$\square$

$x = 0$
vers $T_{0}$
source uniforme $p_{v} = \mathcal{P}/(2eS)$
$\Phi(x) \Phi(x + dx)$

$p_{v}Sdx$

$x$
$-e 0 x x + dx +e$

**Commentaire du correcteur.** C'est la question la plus exigeante en rédaction de la partie B.
Trois points sont systématiquement sanctionnés lorsqu'ils manquent. (i) La justification du signe :
elle repose sur la symétrie et sur le sens physique de l'écoulement d'énergie, pas sur la forme de
la solution qu'on n'a pas encore calculée. (ii) La puissance volumique : $\mathcal{P}$ est une puissance totale
(en W), il faut la diviser par le volume $2eS$ pour l'introduire dans un bilan local; écrire $\mathcal{P}Sdx$ est
dimensionnellement absurde. (iii) La convention de comptage : $\Phi(x)$ entre, $\Phi(x + dx)$ sort, tous
deux comptés algébriquement selon $+\vec{e}_{x}$. On peut aussi présenter le bilan sous forme différentielle
générale ( $\rho c\partial T/\partial t = \lambda\partial^{2}T/\partial x^{2}+p_{v}$, avec $\partial T/\partial t = 0$ en régime stationnaire), mais l'énoncé demande
explicitement le bilan sur une tranche.

**Question 24**

**Stratégie.** Analyser les deux lignes 13 et 14 du script : l'une est physiquement imposée par la
symétrie, l'autre est un choix arbitraire.
**Rédaction.** Le script impose en $x = 0$ deux conditions, nécessaires et suffisantes pour lancer
l'intégration numérique d'une équation différentielle du second ordre :

— `dTsurdt0 = 0`, c'est-à-dire $\frac{dT}{dx}\vert_{x=0} = 0$. Cette condition est **physiquement fondée** : par sy-

métrie $x \mapsto -x$ du problème (source uniforme, échanges identiques sur les deux faces), $T$ est une
fonction paire, donc sa dérivée est impaire et s'annule en $0$. C'est aussi la traduction du fait que
$x = 0$ est le maximum de température : aucun flux ne traverse le plan médian.
— `T0 = 373` K, c'est-à-dire $T(0) = 373$ K $= 100^{\circ}$ C. Cette condition est en revanche **arbitraire** :
la vraie valeur de $T(0)$ n'est pas connue a priori, elle résulte de la condition aux limites en
$x = \pm e$ (loi de Newton, question 34). Le script substitue une condition « initiale » en $x = 0$ à
une condition « aux limites » en $x = e$, ce qui est le seul moyen d'utiliser `odeint`, conçu pour un
problème de Cauchy.
Comme l'équation $\lambda T^{\prime\prime} = -\mathcal{P}/(2eS)$ ne fait pas intervenir $T$ elle-même mais seulement sa dérivée
seconde, changer $T(0)$ ne fait que translater verticalement le profil sans en modifier la forme : le
choix $373$ K est donc sans conséquence sur l'allure étudiée. $\square$

**Commentaire du correcteur.** Réponse attendue en deux temps — une condition justifiée,
une condition arbitraire — et la remarque de translation verticale est ce qui distingue une réponse
complète. Deux détails de lecture du script méritent d'être relevés : la variable est nommée `dTsurdt`
alors qu'il s'agit en réalité de $dT/dx$ (l'énoncé transpose un script écrit à l'origine pour une variable
temporelle), et `T0` dans le script (température au centre) n'a rien à voir avec le $T_{0}$ de l'énoncé
(température extérieure, $293$ K) : deux notations homonymes qu'il faut explicitement distinguer.

**Question 25**

**Stratégie.** Décrire ce que produit `np.linspace` et son rôle dans l'appel ultérieur à `odeint`.
**Rédaction.** La ligne 16, `x = np.linspace(0,e,1000)`, construit un tableau `numpy` de $1000$
valeurs régulièrement espacées entre $0$ et $e$ (bornes incluses), soit un pas $dx = e/999 \simeq 5,0\times10^{-6}$ m.
C'est la **grille de discrétisation spatiale** : ce sont les abscisses auxquelles `odeint` renverra la
solution, et ce sont aussi les abscisses utilisées comme axe horizontal du tracé. On n'intègre que sur
$[0,e]$, la moitié droite de l'échantillon, la moitié gauche s'en déduisant par symétrie. $\square$

**Commentaire du correcteur.** Trois précisions valorisées : le nombre de points ( $1000$, et non
$1000$ intervalles), le caractère régulier de l'espacement, et le fait que le troisième argument de `odeint`
est ce tableau (c'est la liste des « instants », ici des positions, où l'on veut la solution). Erreur
classique : croire que `linspace` fixe le pas d'intégration interne du solveur — `odeint` (LSODA)
choisit son propre pas adaptatif et n'interpole qu'à la fin sur la grille demandée.

**Question 26**

**Stratégie.** Expliquer la mise sous forme d'un système du premier ordre : le vecteur d'état
$Y = (T,dT/dx)$, son déballage, et le renvoi de sa dérivée.
**Rédaction.** Les lignes 19 à 21 définissent la fonction que `odeint` doit intégrer. `odeint` ne sait
résoudre que des systèmes du premier ordre : on ramène donc l'équation du second ordre à un
système de deux équations du premier ordre en introduisant le vecteur d'état

$Y (x) = \left(\left(_{\frac{dT}{dx}}T((xx))\right)\right).$

— Ligne 19 : `def derivee(Y,x):` déclare une fonction de deux arguments, le vecteur d'état `Y` et la
variable d'intégration `x`, dans cet ordre imposé par `odeint`.
— Ligne 20 : `T,dTsurdt = Y` déballe le vecteur d'état, c'est-à-dire affecte à `T` la première composante
( $T$) et à `dTsurdt` la seconde ( $dT/dx$).
— Ligne 21 : `return dTsurdt,-P/(2*e*S*Lambda)` renvoie la dérivée du vecteur d'état, $\frac{dY}{dx} =$

$\bigl(dd_{2}TT//ddxx_{2}\bigr)$. La première composante est immédiate; la seconde est fournie par l'équation diffé-

rentielle de la question 23, $\frac{d^{2}T}{dx^{2}} = -\frac{\mathcal{P}}{2eS\lambda}$, ici une constante.

$\square$

**Commentaire du correcteur.** La phrase-clé, que le correcteur cherche, est : « on ramène
l'équation du second ordre à un système différentiel du premier ordre ». Détails techniques appréciés : l'ordre des arguments (Y,x) est celui qu'exige odeint (contrairement à solve_ivp qui attend
`(x,Y)`); et la valeur numérique $-\mathcal{P}/(2eS\lambda) = -200/(2\times5\cdot10^{-3} \times10^{-2} \times0,5) = -4,0\times10^{6}$ K $\cdot m^{-2}$,
qui donnera bien un profil parabolique très marqué.

**Question 27**

**Stratégie.** Écrire l'appel avec ses trois arguments dans l'ordre imposé par la notice : la fonction
dérivée, la liste des conditions en $x = 0$, la liste des abscisses.
**Rédaction.** La commande complétée s'écrit :

`def temperature(T0, dTsurdt0):`
```
return odeint(derivee, [T0, dTsurdt0], x)[:,0]
```
Les trois arguments sont, dans l'ordre : `derivee` (la fonction $f$ définie lignes 19-21), `[T0, dTsurdt0]`
(le vecteur $Y_{0}$ des conditions en $x = 0$, soit $[T(0), (dT/dx)(0)] = [373, 0]$) et `x` (le tableau des
positions construit ligne 16).
Rôle de [:,0] : `odeint` renvoie un tableau à deux dimensions de taille $1000 \times 2$, dont la ligne
$i$ contient l'état $Y (x_{i})$; la colonne $0$ rassemble les valeurs successives de $T$ et la colonne $1$ celles de
$dT/dx$. La syntaxe `[:,0]` sélectionne toutes les lignes (le `:`) de la colonne d'indice 0 : elle extrait
donc le seul tableau des températures $T(x_{i})$, qui est ce qu'on veut tracer. $\square$

**Commentaire du correcteur.** Deux fautes bloquantes : inverser l'ordre des arguments
( `odeint(derivee, x, Y0)`) et écrire `[0,:]` au lieu de `[:,0]` — ce qui donnerait la première
ligne, c'est-à-dire le vecteur d'état au seul point $x = 0$, et le tracé échouerait faute de dimensions
compatibles. Détail de rigueur : `[T0, dTsurdt0]` doit être une liste (ou un tableau) même si l'une
des composantes est nulle.

**Question 28**

**Stratégie.** La commande `plot` attend les abscisses puis les ordonnées; les ordonnées sont produites par la fonction temperature définie ci-dessus.
**Rédaction.** La commande complétée s'écrit :
```
plt.plot(x, temperature(T0, dTsurdt0))
```
Commentaire du graphe obtenu. Puisque $d^{2}T/dx^{2}$ est une constante négative, la courbe est un **arc**
**de parabole décroissant**, de concavité tournée vers le bas :

$T(x) = T(0) - \frac{\mathcal{P}}{4eS\lambda} x^{2} = 373 - 4,0 \times 10^{6} \frac{x^{2}}{2} = 373 - 2,0 \times 10^{6} x^{2} ($ K, $x$ en m$).$

Elle part de $373$ K en $x = 0$ avec une tangente horizontale (conséquence directe de la condition
$dT/dx = 0$ en $0$), puis décroît de plus en plus vite pour atteindre en $x = e = 5,0$ mm la valeur
$373 - 2,0 \times 10^{6} \times 2,5 \times 10^{-5} = 323$ K. La chute totale sur la demi-épaisseur vaut donc

$T(0) - T(e) = \frac{\mathcal{P}e}{4S\lambda} = \frac{200 \times 5,0 \times 10^{-3}}{4 \times 10^{-2} \times 0,50} = 50 K.$

profil de température

K
ne
$360$
$T$
er
ut
aré $340 2$
p $T(x) = T(0) - \frac{\mathcal{P}}{4eS\lambda}x$

met

$320$
$0 0.001 0.002 0.003 0.004 0.005$
position $x$ en m

Physiquement : le cœur de l'échantillon est le point le plus chaud, l'énergie déposée en volume devant
nécessairement s'évacuer par les faces. $\square$

**Commentaire du correcteur.** L'énoncé demande le tracé et son commentaire : il faut nommer
la forme (parabole), justifier la tangente horizontale à l'origine, et chiffrer l'écart $T(0)-T(e) = 50$ K.
Piège de syntaxe : oublier d'appeler la fonction ( `plt.plot(x, temperature)` trace l'objet fonction,
pas ses valeurs). Piège physique : croire que le maximum au centre serait dû à une absorption plus
forte au cœur; la source est ici uniforme, c'est le refroidissement par les seules faces qui crée le profil.

**Question 29**

**Stratégie.** Prolonger par parité : la solution sur $[-e,0]$ est le symétrique de celle sur $[0,e]$ par
rapport à l'axe $x = 0$.
**Rédaction.** Le problème étant invariant par $x \mapsto -x$, le profil complet est la parabole paire
$T(x) = T(0) - \frac{\mathcal{P}}{4eS\lambda} x^{2}, -e \leq x \leq e,$

maximale au centre, minimale et symétrique sur les deux faces.

$T_{max} = T(0)$

tangente horizontale en $x = 0$
$T$

face face
$T(e)$

$-e -e/2 0 e/2 e$

$x -_{3}$
$\cdot10$

$\square$

**Commentaire du correcteur.** Question courte mais piégeuse : beaucoup de copies prolongent
par une fonction impaire (parabole décroissante sur tout l'intervalle), ce qui est incompatible avec
la symétrie du dispositif et donnerait une face plus chaude que l'autre. Faire figurer explicitement
la tangente horizontale au centre et l'égalité $T(-e) = T(+e)$.

**Question 30**

**Stratégie.** Intégrer deux fois l'équation $T^{\prime\prime} = -\mathcal{P}/(2eS\lambda)$, dont le second membre est constant.

**Rédaction.** L'équation s'écrit $\frac{d^{2}T}{dx^{2}} = -\frac{\mathcal{P}}{2eS\lambda}$. Une première intégration donne

$\frac{dT}{dx} = -\frac{\mathcal{P}}{2eS\lambda} x + A_{1},$

une seconde
$T(x) = -\frac{\mathcal{P}}{4eS\lambda} x^{2} + A_{1}x + A_{2}$

où $A_{1}$ (en K $\cdot m^{-1}$) et $A_{2}$ (en K) sont deux constantes d'intégration déterminées par les conditions
aux limites. $\square$

**Commentaire du correcteur.** La seule erreur possible est le facteur $2$ de la seconde intégration
( $\int xdx = x^{2}/2$) : on obtient $\mathcal{P}/(4eS\lambda)$ et non $\mathcal{P}/(2eS\lambda)$. Contrôle d'homogénéité recommandé :
$[\mathcal{P}/(eS\lambda)] = W/(m \cdot m^{2} \cdot W m^{-1}K^{-1}) = K \cdot m^{-2}$, qui multiplié par $x^{2}$ donne bien des kelvins.

**Question 31**

**Stratégie.** Écrire les deux conditions $T(e) = T(-e)$ (données égales) : la première élimine $A_{1}$
par parité, la seconde fixe $A_{2}$.
**Rédaction.** Les conditions aux limites sont $T(e) = T(-e) = T(e)$, la même valeur sur les deux
faces. En les écrivant :

$T(e) = -\frac{\mathcal{P}e^{2}}{4eS\lambda} + A_{1}e + A_{2}, T(-e) = -\frac{\mathcal{P}e^{2}}{4eS\lambda} - A_{1}e + A_{2}.$

La différence donne $2A_{1}e = 0$, donc $A_{1} = 0$ (on retrouve la parité du profil, cohérente avec la
question 24). La somme, ou l'une des deux relations, donne alors

$A_{2} = T(e) + \frac{\mathcal{P}e}{4S\lambda}.$

D'où le profil complet :

$T(x) = T(e) + \frac{\mathcal{P}}{4eS\lambda} \bigl(e^{2} - x^{2}\bigr) = T(e) + \frac{\mathcal{P}e}{4S\lambda} \bigl(1 - \frac{x^{2}}{e^{2}}\bigr)$

$\square$

**Commentaire du correcteur.** On peut aller plus vite en invoquant directement la parité pour
poser $A_{1} = 0$, mais l'énoncé fournit deux conditions : les utiliser toutes les deux est plus sûr et
montre que $A_{1} = 0$ est une conséquence, non une hypothèse. Vérifications à écrire : $T(\pm e) = T(e)$
$\checkmark$ et $dT/dx(0) = 0 \checkmark$. La forme factorisée $1 - x^{2}/e^{2}$ est la plus lisible pour la suite.

**Question 32**

**Stratégie.** Le maximum d'une parabole de concavité négative et de sommet en $x = 0$ est atteint
en $x = 0$. $\bigl( \bigr)$
**Rédaction.** $T(x) = T(e) + \frac{\mathcal{P}e}{4S\lambda} 1 - \frac{x^{2}}{e^{2}}$ est une fonction paire, décroissante sur $[0,e]$, donc

maximale en $x = 0$ :
$T_{max} = T(0) = T(e) + \frac{\mathcal{P}e}{4S\lambda}$

L'écart entre le cœur et la surface, $\frac{\mathcal{P}e}{4S\lambda}$, croît avec la puissance et l'épaisseur, et décroît avec la

conductivité — trois dépendances toutes conformes à l'intuition. $\square$

**Commentaire du correcteur.** Question de contrôle : elle ne coûte rien à celui qui a juste
la question 31, et rien ne rattrape une erreur de $e$ contre $e^{2}$ commise plus haut. Le commentaire
d'homogénéité et de sens physique (trois dépendances) est ce qui fait la différence entre une réponse
correcte et une réponse complète.

**Question 33**

**Stratégie.** Appliquer $\Phi = -\lambda S dT/dx$ au profil trouvé, puis évaluer en $x = e$.
**Rédaction.** En dérivant le profil de la question 31 : $\frac{dT}{dx} = -\frac{\mathcal{P}}{2eS\lambda} x$, donc

$\Phi(x) = -\lambda S\frac{dT}{dx} = -\lambda S \times \bigl(-\frac{\mathcal{P}x}{2eS\lambda}\bigr)$

$\Phi(x) = \frac{\mathcal{P}}{2e} x$ et $\Phi(e) = \frac{\mathcal{P}}{2}$

$\square$

Interprétation. Le flux croît linéairement depuis $\Phi(0) = 0$ (aucun flux ne traverse le plan médian,
comme prévu) jusqu'à $\mathcal{P}/2$ sur chaque face : par symétrie, chacune des deux faces évacue exactement
la moitié de la puissance déposée par le four, et le bilan global $2 \times \mathcal{P}/2 = \mathcal{P}$ est bien bouclé.

**Commentaire du correcteur.** Le contrôle « la moitié de la puissance par face » doit absolument
figurer : c'est la vérification globale du régime stationnaire, et elle signale au correcteur que le
candidat comprend ce qu'il calcule. Piège de signe : $\Phi(e) > 0$ signifie que le flux sort effectivement
par la face $x = +e$ (dans le sens $+\vec{e}_{x}$); sur la face $x = -e$, $\Phi(-e) = -\mathcal{P}/2 < 0$, ce qui signifie qu'il
sort dans le sens $-\vec{e}_{x}$ — les deux faces évacuent, il n'y en a pas une qui absorberait.

**Question 34**

**Stratégie.** Écrire la loi de Newton à l'interface $x = e$, l'identifier au flux conductif $\Phi(e)$ calculé
en Q33 (continuité du flux), en tirer $T(e)$, puis reporter dans Q32.
**Rédaction.** Loi de Newton à l'interface. La face $x = e$, de surface $S$, à la température $T(e)$,
échange avec le milieu extérieur à $T_{0}$ le flux sortant

$\Phi_{Newton}(e) = hS (T(e) - T_{0}).$

Continuité du flux. En régime stationnaire, la face n'accumule pas d'énergie : le flux conductif
arrivant par l'intérieur est intégralement évacué par convection,

$\frac{\mathcal{P}}{2} = hS (T(e) - T_{0}) =\Rightarrow T(e) = T_{0} + \frac{\mathcal{P}}{2hS}$

Température maximale. En reportant dans le résultat de la question 32 :

$T_{max} = T_{0} + \frac{\mathcal{P}}{2hS} + \frac{\mathcal{P}e}{4S\lambda} = T_{0} + \frac{\mathcal{P}}{S} \bigl(\frac{1}{2h} + \frac{e}{4\lambda}\bigr)$

$\square$

**Commentaire du correcteur.** La structure du résultat est très parlante et mérite d'être
commentée : l'élévation de température au cœur est la somme de deux termes en série, une résistance de convection $1/(2hS)$ (le saut à l'interface) et une résistance de conduction $e/(4S\lambda)$ (le
gradient interne). Le rapport des deux, $\frac{e/(4\lambda)}{1/(2h)} = \frac{he}{2\lambda}$, est un nombre de Biot : ici $he/(2\lambda) =$

$10 \times 5 \cdot 10^{-3}/(2 \times 0,5) = 0,05 \ll 1$, donc c'est la convection externe qui limite tout — ce qui justifie
a posteriori, pour ce matériau, le modèle à gradient nul de la première sous-partie. Erreur classique :
oublier le facteur $1/2$ (chaque face n'évacue que la moitié de $\mathcal{P}$).

**Question 35**

**Stratégie.** Application numérique directe, en calculant séparément les deux contributions pour
repérer laquelle domine.
**Rédaction.** Avec $e = 5,0 \times 10^{-3}$ m, $S = 1,0 \times 10^{-2} m^{2}$, $h = 10$ W $\cdot K^{-1}\cdot m^{-2}$, $\lambda =$
$0,50$ W $\cdot K^{-1}\cdot m^{-1}$, $\mathcal{P} = 200$ W et $T_{0} = 293$ K :

$\frac{\mathcal{P}}{2hS} = \frac{200}{2 \times 10 \times 1,0 \times 10^{-2}} = \frac{200}{0,20} = 1,0 \times 10^{3} K,$

$\frac{\mathcal{P}e}{4S\lambda} = \frac{200 \times 5,0 \times 10^{-3}}{4 \times 10^{-2} \times 0,50} = \frac{1,0}{2,0 \times 10^{-2}} = 50 K.$

$T(e) = 293 + 1000 = 1,29 \times 10^{3} K T_{max} = 293 + 1000 + 50 = 1,34 \times 10^{3} K$

Contribution Expression Valeur

Température extérieure $T_{0} 293$ K
GSaruatdiceonntdiunctteorn-ceon(cvœecutrif $\rightarrow$ à lf'ainctee)rface $\mathcal{P}\mathcal{P}e//\left(24hSS\lambda\right) 1,0 5\times01$ K $0^{3}$ K

**Total** $T_{max} 1,34 \times 10^{3}$ **K**

$\square$

**Commentaire du correcteur.** Le résultat est absurde et il faut le dire tout de suite : $1343$ K
$\simeq 1070^{\circ}$ C pour un aliment essentiellement constitué d'eau. Une copie qui écrit le nombre sans réagir
perd davantage qu'une copie qui se trompe d'un facteur $2$ mais s'étonne. On notera aussi que le
terme dominant est le saut à l'interface ( $1000$ K contre $50$ K) : c'est bien le mauvais couplage avec
l'air ambiant, et non la conduction interne, qui fait diverger le modèle. Le respect des deux chiffres
significatifs des données est également attendu.

**Question 36**

**Stratégie.** Confronter le résultat numérique à la réalité physique et identifier le phénomène
manquant : le changement d'état.
**Rédaction.** Non, la modélisation n'est pas satisfaisante. Elle prévoit une température de surface
de $1,3\times10^{3}$ K, alors qu'un aliment aqueux ne dépasse pratiquement jamais $100^{\circ}$ C tant qu'il contient
de l'eau liquide. Les causes de cet écart sont les suivantes.
— **Le changement d'état de l'eau est ignoré** — c'est le phénomène essentiel à prendre en
compte. Dès $100^{\circ}$ C, l'eau se vaporise en absorbant une chaleur latente considérable ( $L_{v} \simeq 2,3 \times$
$10^{6}$ J $\cdot$ k $g^{-1}$) : la puissance du four est alors consommée par la vaporisation à température constante,
ce qui écrête le profil au voisinage de $373$ K. Avec $\mathcal{P} = 200$ W, la vaporisation consomme toute la
puissance dès que le débit d'évaporation atteint $\mathcal{P}/L_{v} \simeq 9 \times 10^{-5}$ kg $\cdot s^{-1}$, soit $0,3$ kg par heure :
c'est parfaitement réaliste, et c'est pourquoi un plat au micro-ondes sèche au lieu de fondre.
— **Le régime n'est pas stationnaire** : sur les quelques minutes d'un cycle de chauffe, on est en
régime transitoire, et le terme $\rho c\partial T/\partial t$ (négligé) absorbe l'essentiel de la puissance. Le régime
stationnaire supposé n'est jamais atteint.
— **L'absorption n'est pas uniforme** : le champ électromagnétique est atténué dans la profondeur
du matériau (épaisseur de peau de l'ordre du centimètre dans l'eau) et la cavité est le siège d'une
onde stationnaire, d'où des zones surchauffées et des zones froides — la puissance volumique $p_{v}$
n'est pas une constante.
— **Les autres modes de transfert sont oubliés** : rayonnement (non négligeable au-delà de
quelques centaines de kelvins), convection naturelle de l'air, et conduction par le support.

Phénomène à prendre en compte : la vaporisation de l'eau
(chaleur latente), qui bloque $T$ au voisinage de $100^{\circ}C$

$\square$

**Commentaire du correcteur.** La question attend un jugement argumenté par le résultat numérique précédent : « $1343$ K est impossible, donc... ». Citer le changement d'état en premier est ce
qui est visé par le singulier de l'énoncé (« quel phénomène »); les autres critiques sont des bonus,
mais elles montrent la maîtrise du modèle. Ne pas se contenter de « il faudrait tenir compte des
pertes » : les pertes sont déjà dans le modèle, via $h$.
## Partie C — Microfiltration des boissons

On note $H$ la hauteur de « cake », $S$ la surface du filtre, $V$ le volume de filtrat, $h = V/S$ la
hauteur de filtrat, $D_{v}$ le débit volumique, $\eta$ la viscosité dynamique. Les deux lois données sont
(cake) $D_{v} = \frac{KS}{\eta} \frac{\Delta P_{1}}{H},$ (filtre) $D_{v} = \frac{K}{\beta\eta} \Delta P_{2}.$

section $S$
suspension à filtrer

$\Delta P_{1}$ « cake » poreux, perméabilité $K H$
$\Delta P$
$\Delta P2$ filtre (support), coefficient $\beta$

filtrat : volume $V = Sh h$

**Question 37**

**Stratégie.** Isoler $K$ puis $\beta$ dans les lois données et écrire l'équation aux dimensions terme à
terme.
**Rédaction.** Perméabilité $K$. De la loi de Darcy, $K = \frac{D_{v} \eta H}{S \Delta P_{1}}$, d'où

$[K] = \frac{\bigl(m^{3} \cdot s^{-1}\bigr) \times (Pa \cdot s) \times m}{m^{2} \times Pa} = \frac{m^{4}}{m^{2}} = m^{2}.$

$K$ s'exprime en $m^{2}$

Coefficient $\beta$. De la loi du filtre, $\beta = \frac{K \Delta P_{2}}{\eta D_{v}}$, d'où

$[\beta] = \frac{m^{2} \times Pa}{(Pa \cdot s) \times (m^{3} \cdot s^{-1})} = \frac{m^{2}}{m^{3}} = m^{-1}.$

$\beta$ s'exprime en $m^{-1}$
$\square$

**Commentaire du correcteur.** La perméabilité est bien homogène à une surface : c'est l'ordre
de grandeur du carré de la taille caractéristique des pores. Le repère utile est le darcy, unité pratique
valant $\simeq 10^{-12} m^{2}$ : les milieux poreux courants s'échelonnent de $10^{-11} m^{2}$ (sable) à $10^{-16} m^{2}$
(argile). On retiendra ce repère : il servira à contrôler l'application numérique de la question 45.
Quant à $\beta$ en $m^{-1}$, on voit qu'il joue le rôle d'une « épaisseur inverse » : la comparaison des deux
lois montre que le filtre se comporte comme un cake d'épaisseur $H_{q} = \beta S$.

**Question 38**

**Stratégie.** Énumérer les hypothèses de validité de la loi de Darcy, en insistant sur le caractère
linéaire de la relation débit-pression.
**Rédaction.** La loi de Darcy $D_{v} = \frac{KS}{\eta} \frac{\Delta P}{H}$ suppose :

— un **écoulement lent et laminaire** (rampant), c'est-à-dire un nombre de Reynolds construit
sur la taille des pores très petit devant $1$; les termes inertiels sont alors négligeables devant les
termes visqueux, ce qui rend la relation linéaire entre débit et différence de pression;
— un **fluide newtonien, incompressible et homogène**, de viscosité $\eta$ uniforme (donc à température constante);
— un **milieu poreux homogène et isotrope**, entièrement saturé par le fluide, de porosité et de
perméabilité $K$ uniformes et constantes dans le temps (le cake ne se compacte pas);
— un **régime permanent** (ou quasi permanent : $H$ varie lentement devant le temps de mise en
régime de l'écoulement);
— un écoulement **unidirectionnel**, moteur uniquement la différence de pression, la pesanteur étant
soit négligée, soit incluse dans la pression motrice $P^{\ast} = P + \rho gz$ ;
— l'absence d'effets d'interface (pas de glissement, pas d'effets capillaires, pas de colmatage chimique).
$\square$

**Commentaire du correcteur.** Question de cours peu coûteuse, souvent bâclée. Le point central, celui qu'un correcteur cherche, est la linéarité liée au régime visqueux rampant : c'est
l'analogue exact de la loi d'Ohm, valable tant que l'inertie ne s'en mêle pas (au-delà, on passe à la
loi de Forchheimer, quadratique). Signaler l'hypothèse « milieu non compactable » est un plus, car
c'est précisément elle qui pourrait tomber en défaut au fur et à mesure que le cake s'épaissit sous
$\Delta P$.

**Question 39**

les d **S** e **t** u **r** x **at** e **é** x **g** p **i** r **e** e**.** ssDioénfisndiran $Rs_{h}$ lepsarloaisnadloongnieéeasv.ec la résistance électrique ( $\Delta P \leftrightarrow U$, $D_{v} \leftrightarrow I$), puis lire

**Rédaction.** Définition. Par analogie avec la loi d'Ohm $U = RI$, on définit la résistance hydraulique d'un élément par
$\Delta P = R_{h} D_{v},$ soit $R_{h} = \frac{\Delta P}{D_{v}},$

exprimée en Pa $\cdot$ s $\cdot m^{-3}$ (ou kg $\cdot m^{-4}\cdot s^{-1}$). C'est la « difficulté » que l'élément oppose à l'écoulement :
à différence de pression donnée, plus $R_{h}$ est grande, plus le débit est faible.
Cake. $D_{v} = \frac{KS}{\eta} \frac{\Delta P_{1}}{H}$ donne $\Delta P_{1} = \frac{\eta H}{KS}D_{v}$, d'où

$R_{h1} = \frac{\eta H}{K S}$

Filtre. $D_{v} = \frac{K}{\beta\eta}\Delta P_{2}$ donne $\Delta P_{2} = \frac{\beta\eta}{K}D_{v}$, d'où

$R_{h2} = \frac{\beta \eta}{K}$

$\square$

**Commentaire du correcteur.** L'énoncé dit « définir puis exprimer » : la définition $R_{h} =$
$\Delta P/D_{v}$ doit être écrite avant les deux calculs, et l'unité précisée. On remarquera la cohérence des

deux résultats : $R_{h1}$ croît avec l'épaisseur $H$ du cake (plus il y a de dépôt, plus c'est dur), tandis
que $R_{h2}$ est une constante du filtre — c'est exactement le contenu physique de la question suivante
et de l'équation différentielle qui en découle.

**Question 40**

**Stratégie.** Le fluide traverse successivement le cake puis le filtre : même débit, chutes de pression
qui s'ajoutent. C'est une association en série.
**Rédaction.** Le filtrat traverse d'abord le cake, puis le filtre : le débit volumique $D_{v}$ est le même
à travers les deux (conservation de la matière en régime permanent, fluide incompressible), tandis
que les chutes de pression s'additionnent :

$\Delta P = \Delta P_{1} + \Delta P_{2} = R_{h1}D_{v} + R_{h2}D_{v} = (R_{h1} + R_{h2})D_{v}.$

$\Delta P = R_{h} D_{v}$ avec $R_{h} = R_{h1} + R_{h2} = \frac{\eta H}{KS} + \frac{\beta\eta}{K} = \frac{\eta}{K} \bigl(\frac{H}{S} + \beta\bigr)$

$\square$

$D_{v}$ (identique)

$P_{amont} R_{h1} R_{h2} P_{aval}$

$\Delta P_{1} \Delta P_{2}$

$\Delta P = \Delta P_{1} + \Delta P_{2}$

**Commentaire du correcteur.** L'analogie électrique doit être justifiée, non invoquée : c'est
parce que le débit est commun que les résistances s'ajoutent (série), de même que des résistances
électriques parcourues par le même courant. L'erreur symétrique serait de sommer les inverses (association parallèle), qui correspondrait à deux chemins distincts pour le fluide. Point de vigilance :
$R_{h1}$ dépend du temps par $H(t)$, donc $R_{h}$ n'est pas une constante — c'est toute la difficulté de la
question 42.

**Question 41**

**Stratégie.** Définition même du débit volumique.
**Rédaction.** Le débit volumique est le volume de fluide traversant la surface par unité de temps;
le filtrat recueilli à l'instant $t$ ayant pour volume $V (t)$ :

$D_{v} = \frac{dV}{dt}$

$\square$

**Commentaire du correcteur.** Question à une ligne, mais elle est la charnière du raisonnement :
c'est elle qui transforme la relation algébrique $\Delta P = R_{h}D_{v}$ en équation différentielle. Écrire $D_{v} = V/t$
(valable seulement à débit constant, ce qui n'est justement pas le cas ici puisque $H$ croît) est l'erreur
qui fait manquer toute la fin de la partie.

**Question 42**

**Stratégie.** Exprimer $H$ en fonction de $V$ via $H = \alpha h$ et $h = V/S$, injecter dans $\Delta P = R_{h}D_{v}$,
puis séparer les variables $t$ et $V$ .
**Rédaction.** La hauteur de filtrat est $h = \frac{V}{S}$, donc

$H = \alpha h = \frac{\alpha V}{S}.$

En reportant dans le résultat de la question 40 et en utilisant $D_{v} = dV/dt$ :

$\Delta P = \frac{\eta}{K} \bigl(\frac{H}{S} + \beta\bigr) \frac{dV}{dt} = \frac{\eta}{K} \bigl(\frac{\alpha V}{S^{2}} + \beta\bigr) \frac{dV}{dt}.$

$\Delta P$ étant maintenue constante, on sépare les variables :

$dt = \frac{\eta}{K \Delta P} \bigl(\frac{\alpha V}{S^{2}} + \beta\bigr)dV = \frac{\eta \alpha}{K \Delta P S^{2}} V dV + \frac{\eta \beta}{K \Delta P} dV.$

$\{ \}_{A}\{ \} \{ \}_{B}\{ \}$

$dt = AV dV + B dV$ avec $A = \frac{\eta \alpha}{K \Delta P S^{2}} (s \cdot m^{-6}), B = \frac{\eta \beta}{K \Delta P} (s \cdot m^{-3})$

$\square$

**Commentaire du correcteur.** La question est la plus technique de la partie : trois substitutions
s'enchaînent ( $h = V/S$, puis $H = \alpha V/S$, puis $D_{v} = dV/dt$), et chacune doit être écrite. Deux pièges.
(i) Confondre $h$ (hauteur de filtrat, minuscule) et $H$ (hauteur de cake, majuscule) : la notation de
l'énoncé est ici volontairement retorse. (ii) Oublier le second $S$ : dans $R_{h1} = \eta H/(KS)$, on remplace
$H$ par $\alpha V/S$, ce qui fait apparaître $S^{2}$ au dénominateur — d'où l'unité s $\cdot m^{-6}$ de $A$, à vérifier
systématiquement. Enfin, la constance de $\Delta P$ est l'hypothèse explicite de l'énoncé : sans elle, on ne
peut pas séparer les variables.

**Question 43**

**Stratégie.** Intégrer entre l'instant initial ( $t = 0$, $V = 0$) et l'instant courant.
**Rédaction.** On intègre membre à membre, le filtrat étant nul à l'instant initial :

$\int_{0}^{t} dt^{\prime} = \int_{0}^{V} \bigl(AV^{\prime} + B\bigr)dV^{\prime}$

$t = \frac{A}{2} V^{2} + B V$

$\square$

Lecture physique. Le terme quadratique traduit l'épaississement progressif du cake (le filtrage
devient de plus en plus lent), le terme linéaire la résistance constante du filtre se $\surd$ ul. Aux temps courts
( $V$ petit) le filtre domine et $V \propto t$; aux temps longs le cake domine et $V \propto t$ — comportement
diffusif caractéristique des filtrations sur gâteau.
**Commentaire du correcteur.** Il faut expliciter les bornes d'intégrat $\surd$ ion ( $V (0) = 0$) : c'est ce
qui garantit l'absence de constante additive. La lecture asymptotique $V \propto t$ aux temps longs n'est
pas demandée mais fait la différence, car elle prépare l'interprétation de la question 44.

**Question 44**

**Stratégie.** Diviser la relation précédente par $V$ : on obtient une fonction affine de $V$ , dont on
identifie pente et ordonnée à l'origine.
**Rédaction.** Pour $V /= 0$, en divisant par $V$ :

$\frac{t}{V} = \frac{A}{2} V + B$

La représentation graphique de $t/V$ en fonction de $V$ est donc une **droite**, de pente $\frac{A}{2}$ et d'ordonnée

à l'origine $B$.

$5$

$3$) $4$
$-$ m $3$ ordonnée à l'origine $= B$
$\cdot$ s(
pente $= A/2$
$V 2$
$/t$
$1$

$0$
$0 0.2 0.4 0.6 0.8 1$
$V$ ( $m^{3}$)

Méthode expérimentale. On filtre à $\Delta P$ constante en relevant, pour une série d'instants $t_{i}$, le
volume de filtrat $V_{i}$ recueilli. On porte $t_{i}/V_{i}$ en ordonnée contre $V_{i}$ en abscisse; les points doivent
s'aligner (ce qui valide au passage le modèle). Une régression linéaire fournit la pente $p = A/2$ et
l'ordonnée à l'origine $b = B$, d'où, en inversant les expressions de la question 42 :

$K = \frac{\eta \alpha}{A\Delta P S^{2}} = \frac{\eta \alpha}{2p\Delta P S^{2}}, \beta = \frac{B K \Delta P}{\eta} = \frac{bK \Delta P}{\eta}.$

$\square$

**Commentaire du correcteur.** C'est la démarche expérimentale classique dite de la « linéarisation » : on ne cherche jamais à ajuster directement une parabole, on transforme la loi pour obtenir
une droite, dont pente et ordonnée à l'origine se mesurent avec une précision bien meilleure. Deux
exigences : dire ce qu'on mesure (couples $(t_{i},V_{i})$ à $\Delta P$ constante) et dans quel ordre on remonte aux
inconnues — d'abord $K$ par la pente, puis $\beta$ par l'ordonnée à l'origine, puisque $\beta$ n'apparaît que
couplé à $K$ dans $B$. Inverser cet ordre bloque la résolution.

**Question 45**

**Stratégie.** Application numérique en deux temps : $K$ par la pente, $\beta$ par l'ordonnée à l'origine.
Contrôler l'ordre de grandeur obtenu contre les repères de la question 37.
**Rédaction.** Données : $A = 1,9 \times 10^{-9}$ s $\cdot m^{-6}$, $B = 3,6 \times 10^{6}$ s $\cdot m^{-3}$, $\alpha = 0,48$, $\Delta P = 1,0$ bar
$= 1,0 \times 10^{5}$ Pa, $\eta = 1,0 \times 10^{-3}$ Pa $\cdot$ s, $S = 20$ c $m^{2} = 2,0 \times 10^{-3} m^{2}$ (donc $S^{2} = 4,0 \times 10^{-6} m^{4}$).

Perméabilité.

$K = \frac{\eta \alpha}{A\Delta P S^{2}} = \frac{1,0 \times 10^{-3} \times 0,48}{A \times 1,0 \times 10^{5} \times 4,0 \times 10^{-6}} = \frac{4,8 \times 10^{-4}}{0,40A}.$

Avec la valeur littérale de l'énoncé, $A = 1,9\times10^{-9}$, il vient $K = 6,3\times10^{5} m^{2}$ : résultat impossible, une
perméabilité de plusieurs centaines de milliers de mètres carrés n'a aucun sens physique (cf. Q37 :

les milieux poreux réels sont entre $10^{-11}$ et $10^{-16} m^{2}$). L'exposant de $A$ est donc manifestement
erroné : la valeur cohérente est $A = 1,9 \times 10^{+9}$ s $\cdot m^{-6}$, qui donne

$K = \frac{4,8 \times 10^{-4}}{0,40 \times 1,9 \times 10^{9}} = 6,3 \times 10^{-13} m^{2},$

soit $0,63$ darcy — parfaitement plausible pour un dépôt colloïdal fin.
Coefficient du filtre. $B = \frac{\eta\beta}{K\Delta P}$ donne

$\beta = \frac{B K \Delta P}{\eta} = \frac{3,6 \times 10^{6} \times 6,3 \times 10^{-13} \times 1,0 \times 10^{5}}{1,0 \times 10^{-3}} = \frac{2,3 \times 10^{-1}}{1,0 \times 10^{-3}} = 2,3 \times 10^{2} m^{-1}.$

$K = \frac{\eta\alpha}{A\Delta P S^{2}} \simeq 6,3 \times 10^{-13} m^{2} \beta = \frac{B K \Delta P}{\eta} \simeq 2,3 \times 10^{2} m^{-1}$

$\square$

Contrôle de cohérence. La résistance du filtre vaut alors $R_{h2} = \beta\eta/K = 2,3 \times 10^{2} \times 10^{-3}/6,3 \times$
$10^{-13} \simeq 3,6 \times 10^{11}$ Pa $\cdot$ s $\cdot m^{-3}$, et le débit initial $D_{v}(0) = \Delta P/R_{h2} \simeq 2,8 \times 10^{-7} m^{3}\cdot s^{-1}$, soit $1$ L par
heure sur $20$ c $m^{2}$ : ordre de grandeur réaliste pour une microfiltration de laboratoire.

**Commentaire du correcteur.** L'en-tête du sujet prévoit explicitement le cas où un candidat
repère ce qui lui semble être une erreur d'énoncé : il doit alors « en faire mention dans sa copie
et poursuivre sa composition en indiquant clairement la raison des initiatives qu'il prend ». C'est
exactement ce qu'il faut faire ici : conduire le calcul littéral jusqu'au bout (c'est lui qui est noté),
appliquer la valeur donnée, constater l'absurdité par comparaison avec l'ordre de grandeur du darcy,
puis proposer la lecture corrigée. La faute serait d'écrire $K = 6,3\times10^{5} m^{2}$ sans réagir. Piège annexe,
indépendant de cette difficulté : la conversion $20$ c $m^{2} = 2,0\times10^{-3} m^{2}$ (et non $2\times10^{-1}$), qui intervient
ici au carré.
## Partie D — Étude d'un réfractomètre à prisme

Prisme de Pulfrich, d'angle au sommet $90^{\circ}$ et d'indice $N = 1,625$; goutte de liquide d'indice $n$
déposée sur la face supérieure; éclairage en incidence rasante; réfraction en $I$ (entrée dans le prisme)
puis en $J$ (sortie), $\theta$ étant l'angle entre le rayon émergent et la direction incidente.

**Question 46**

**Stratégie.** Énoncer les trois lois de Snell-Descartes (plan d'incidence, réflexion, réfraction) et les
illustrer par un schéma unique portant les trois rayons.
**Rédaction.** Soit un dioptre plan séparant deux milieux transparents homogènes d'indices $n_{1}$ et
$n_{2}$, et un rayon incident arrivant en $I$ sous l'angle $i_{1}$ compté depuis la normale.
— **Première loi (plan d'incidence)** : le rayon réfléchi et le rayon réfracté appartiennent au plan
d'incidence, défini par le rayon incident et la normale au dioptre en $I$.
— **Loi de la réflexion** : l'angle de réflexion est égal à l'angle d'incidence, $i_{1}^{\prime} = i_{1}$, le rayon réfléchi
étant de l'autre côté de l
$\frac{a normale.}{n_{1} sini_{1} = n_{2} sini_{2}}$
— **Loi de la réfraction** :
Conséquence utile ici : si $n_{1} > n_{2}$ (passage vers un milieu moins réfringent), il n'existe pas de rayon
réfracté au-delà de l'angle limite $i_{\ell} = arcsin(n_{2}/n_{1})$ : c'est la réflexion totale. Si au contraire $n_{1} < n_{2}$,
tous les angles d'incidence sont permis et l'angle réfracté reste borné par $arcsin(n_{1}/n_{2})$ — c'est ce
cas, en incidence rasante $i_{1} \rightarrow 90^{\circ}$, qui est exploité par le réfractomètre.

normale
milieu 1, indice $n_{1}$

$i_{1} i_{1}^{\prime}$

$I$

$i_{2}$

milieu 2, indice $n_{2} > n_{1}$

$\square$

**Commentaire du correcteur.** L'énoncé exige le schéma : sans lui, la question est sanctionnée
même si les formules sont justes. Trois exigences de tracé : les angles sont comptés depuis la normale
(et non depuis la surface), les trois rayons partent du même point $I$, et les flèches indiquent le sens
de propagation. Ne pas oublier l'existence du rayon réfléchi (toujours présent, même partiellement)
et la mention du plan d'incidence, souvent omise alors qu'elle constitue la première loi.

**Question 47**

**Stratégie.** Tracer le prisme d'angle au sommet $90^{\circ}$, la goutte sur la face supérieure, le rayon
rasant qui se réfracte en $I$ vers l'intérieur du verre, sa propagation rectiligne jusqu'à la face de sortie,
et la réfraction en $J$.
lriaqpup **R** idro **é** e)c **d** h **a** eet **ct** ds **i** ee **on** rlaé**.** frnLaoecrtmreaayelnoen $I$ àavlraerrivsfaelc'reinatsséuarnpiteéursirueurdrulea,pdfraioscnmetesi,ulppfléauritsieurl'érafenrig(nlageneg $\alpha$ nlt.e(Idl $N$'sine $>$ cpid $n$ reo)np:caelgee $ir^{1}$ eany $\rightarrow$ souni $9$ tr $0$ e $é^{\circ}$ ferdnaacnltiésgnsleee

droite dans le verre jusqu'à rencontrer la face de sortie, perpendiculaire à la précédente, en $J$, où il
attaque sous l'angle d'incidence $\beta$ compté depuis la normale à cette seconde face. Il sort enfin dans
l'air en faisant l'angle $\theta$ avec la normale à la face de sortie, laquelle est parallèle à la direction du
rayon incident rasant : $\theta$ est donc bien l'angle entre le rayon émergent et la direction incidente.

goutte, inndoicrme $n$ ale en $I$
rayon rasant $I$
$90^{\circ}$
$\alpha$ prisme, indice $N$

normale en $J$
$\beta J \theta$

rayon émergent

$\square$

**Commentaire du correcteur.** Le point qui décide de la suite est la position de $\alpha$ et $\beta$ : $\alpha$ se
compte depuis la verticale (normale à la face supérieure) et $\beta$ depuis l'horizontale (normale à la face
de sortie). C'est parce que les deux faces sont perpendiculaires que ces deux normales le sont aussi,
d'où la relation de la question 48. Erreur fréquente : marquer $\alpha$ ou $\beta$ depuis la surface au lieu de la
normale, ce qui échange sinus et cosinus dans toute la suite. Second point : le rayon doit être tracé
à l'intérieur du verre en ligne droite (milieu homogène), sans « courbure » ni réflexion parasite.

**Question 48**

**Stratégie.** Écrire la relation géométrique entre $\alpha$ et $\beta$ (faces perpendiculaires), puis les deux lois
de Snell-Descartes en $I$ (incidence rasante) et en $J$, et éliminer $\alpha$ et $\beta$.
**Rédaction.** Relation géométrique. Les normales aux deux faces du prisme sont perpendiculaires
entre elles (les faces le sont). Dans le triangle rectangle formé par le rayon $IJ$ et les deux normales,
les angles $\alpha$ et $\beta$ sont complémentaires :

$\alpha + \beta = \frac{\pi}{2} = 90^{\circ}$

Réfraction en $I$. Le rayon rasant arrive dans le liquide sous l'incidence $i_{1} = 90^{\circ}$ et entre dans le
verre :
$nsin90^{\circ} = N sin\alpha =\Rightarrow sin\alpha = \frac{n}{N}.$

Réfraction en $J$. Le rayon sort du verre dans l'air :

$N sin\beta = 1 \times sin\theta.$

$\circ \sqrt{1 - sin^{2} \alpha} \surd$
Or $\beta = 90 - \alpha$, donc $sin\beta = cos\alpha = = 1 - \frac{n^{2}}{N^{2}}$ (le cosinus est positif car $0 < \alpha <$

$90^{\circ}$). D'où
$\sqrt{N^{2} - n^{2}}$
$sin\theta = N 1 - \frac{n^{2}}{N^{2}} = \surd .$

$\sqrt{N^{2} - n^{2}}$
$sin\theta =$

Application numérique pour l'eau, $n = 1,333$ et $N = 1,625$ :

$N^{2} - n^{2} = 2,6406 - 1,7769 = 0,8637, sin\theta = 0,9294, \theta \simeq 68,4^{\circ}$

$\square$

**Commentaire du correcteur.** Trois étapes, trois occasions de se tromper. (i) $\alpha + \beta = 90^{\circ}$
doit être justifié par la perpendicularité des faces, pas posé. (ii) L'incidence rasante correspond à
$sini_{1} = 1$, et non $sini_{1} = 0$ : c'est le cœur du principe de l'appareil, puisque c'est cet angle extrême
qui matérialise la frontière entre zone éclairée et zone sombre observée dans l'oculaire. (iii) Le passage
$sin\beta = cos\alpha$ n'a rien d'automatique : il découle uniquement de $\beta = 90^{\circ} - \alpha$. La beauté du résultat
mérite d'être soulignée : $\theta$ ne dépend d'aucune géométrie, seulement des deux indices — d'où un
appareil directement gradué en indices. On vérifiera que $\theta$ décroît quand $n$ croît, ce qui est bien le
comportement d'un instrument de mesure exploitable.

**Question 49**

**Stratégie.** La mesure n'est possible que si la lumière entre effectivement dans le prisme en $I$,
c'est-à-dire si $sin\alpha = n/N \leq 1$.
**Rédaction.** La réfraction en $I$ n'a lieu que si $sin\alpha = \frac{n}{N} \leq 1$, c'est-à-dire si $n \leq N$ : si le liquide

était plus réfringent que le verre, le rayon rasant subirait une réflexion totale sur la face supérieure
et n'entrerait jamais dans le prisme. D'où

$n_{max} = N = 1,625$

À la limite $n = N$, on a $\alpha = 90^{\circ}$, $\beta = 0$ et $sin\theta = 0$ : le rayon émergent est confondu avec la direction
incidente, l'appareil ne discrimine plus rien. $\square$

$\surd$ inférieure. Sym $\surd$ étriquement t que le rayon puisse sortir en $J$, donc que $sin\theta =$
$\frac{Borne}{N^{2} - n^{2}} 2 \surd\frac{, il fau}{1,6406}$
$\leq 1$, soit $n \geq N - 1 = = 1,281$ : en deçà, il y a réflexion totale sur la face de
sortie. La plage utile de l'appareil est donc

$1,28 \leq n \leq 1,625,$

ce qui couvre l'essentiel des liquides usuels (eau $1,333$, éthanol $1,361$, huiles $1,47$, solutions sucrées
jusqu'à $1,50$).
**Commentaire du correcteur.** La réponse attendue est $n_{max} = N$, avec la justification par la
réflexion totale à l'entrée; discuter en plus la borne inférieure est un vrai bonus, car c'est elle qui
e $\surd$ xplique le choix d'un verre flint très réfringent : un $N$ trop grand ferait remonter la borne inférieure
$N^{2} - 1$ au-dessus des indices intéressants, un $N$ trop petit abai $\surd$ sserait le plafond. $N = 1,625$ est
un compromis. Erreur classique : répondre $n_{max} = 1$ ou $n_{max} = N^{2} - 1$ en confondant les deux
dioptres.

**Question 50**

**Stratégie.** Relier chaque choix technologique à une source d'erreur : la dispersion chromatique
pour la source, la dépendance thermique de l'indice pour la régulation.
**Rédaction.** La diode laser. L'indice de réfraction dépend de la longueur d'onde ( **dispersion**) :
$n = n(\lambda)$, et il en va de même pour l'indice $N$ du prisme. Une source polychromatique produirait
donc autant d'angles $\theta$ que de longueurs d'onde : la frontière observée serait irisée et floue, limitant la
précision au mieux au centième. Une diode laser, quasi monochromatique ( $\Delta\lambda \sim 1$ nm), fournit une
frontière nette et permet de rapporter la mesure à une longueur d'onde de référence — historiquement
la raie D du sodium à $589$ nm, à laquelle sont tabulés les indices $n_{D}$. Avantages annexes : forte
luminance et faisceau directif, donc un contraste élevé sans lampe encombrante, et une source stable
et durable.
La régulation de température. L'indice d'un liquide dépend fortement de la température, via sa
masse volumique : pour l'eau et les solutions aqueuses, $dn/dT \simeq -1 \times 10^{-4} K^{-1}$. Or on cherche ici
une précision de l'ordre de $10^{-3}$ à $10^{-4}$ : une dérive de $1$ K suffit à déplacer la mesure de $10^{-4}$, et
$10$ K de $10^{-3}$. Réguler le prisme (et donc la goutte, en équilibre thermique avec lui) à mieux que
$0,1$ K est donc indispensable; c'est d'autant plus nécessaire que les tables donnent les indices à une
température normalisée, ici $20^{\circ}$ C, comme le rappelle la question suivante. $\square$

**Commentaire du correcteur.** La question paraît « de culture » mais elle est quantitative :
citer l'ordre de grandeur $dn/dT \simeq -10^{-4} K^{-1}$ et le comparer à l'incertitude visée est ce qui la
transforme en réponse de physicien. À éviter : « le laser est plus précis » (sans dire pourquoi) ou «
la température fait dilater le prisme » (effet réel mais bien plus faible que la variation d'indice du
liquide).

**Question 51**

**Stratégie.** Calculer l'écart normalisé $z = \vert n - n^{\prime}\vert/u(n)$ et le comparer au seuil usuel de $2$.

**Rédaction.** L'écart normalisé (ou $z$-score) compare l'écart entre les deux valeurs à l'incertitude
sur cet écart. La valeur tabulée étant donnée sans incertitude, on la suppose exacte devant celle de
la mesure :
$z = \frac{\vert n - n^{\prime}\vert}{u(n)} = \frac{\vert1,4100 - 1,4060\vert}{1,1 \times 10^{-3}} = \frac{4,0 \times 10^{-3}}{1,1 \times 10^{-3}} = 3,6.$

$z \simeq 3,6 > 2 =\Rightarrow$ les deux valeurs ne sont pas compatibles

Le critère usuel retient la compatibilité lorsque $z \leq 2$ (l'écart reste alors dans les fluctuations
attendues à environ $95\%$ de confiance); ici l'écart vaut près de quatre fois l'incertitude, il est donc
significatif : un tel écart n'a qu'environ $3$ chances sur $10^{4}$ de se produire par simple fluctuation. $\square$

Explications possibles de l'incompatibilité.
— **Température de mesure différente de** $20^{\circ}$ **C** : avec $dn/dT \simeq -1 \times 10^{-4} K^{-1}$, l'écart de
$+4\times10^{-3}$ correspondrait à une mesure effectuée environ $40$ K en dessous de $20^{\circ}$ C — improbable
seul, mais l'effet contribue certainement.
— **Erreur systématique (biais) non prise en compte** : mauvais étalonnage de l'appareil, valeur
de $N$ du prisme légèrement fausse, ou lecture de la frontière décalée. Un $z$-score n'est sensible
qu'aux incertitudes déclarées : une incertitude sous-estimée (seule la répétabilité prise en compte,
sans les termes systématiques) suffit à produire un $z$ élevé.
— **Longueur d'onde différente** de celle de la table (dispersion) : entre le bleu et le rouge, l'indice
d'un liquide varie typiquement de quelques $10^{-3}$, soit exactement l'ordre de grandeur de l'écart
constaté.
— **L'échantillon n'est pas le corps pur tabulé** : présence d'impuretés, de solutés (sucres,
sels) ou d'eau résiduelle — c'est d'ailleurs sur cette sensibilité que repose l'usage industriel du
réfractomètre pour contrôler la pureté d'un filtrat, comme le rappelle l'introduction de la partie
D.
**Commentaire du correcteur.** Le calcul doit être posé, la conclusion tranchée (« non compatibles ») et le seuil de comparaison explicité : répondre « $z = 3,6$ » sans dire à quoi on le compare
ne vaut rien. Deux subtilités valorisées : signaler qu'en toute rigueur $u$ au dénominateur devrait
être l'incertitude composée $\surd u(n)^{2} + u(n^{\prime})^{2}$, et que l'incompatibilité révèle presque toujours une
incertitude sous-évaluée plutôt qu'une « erreur » au sens courant. Enfin, une explication physique
concrète est attendue : la température, mise en scène par la question 50, est la piste la plus naturelle
et il serait maladroit de ne pas la citer en premier.
## Bilan de la copie

Partie Contenu Questions Outils dominants
A Cuisson des aliments 1–15 gaz parfaits, Dalton, équilibre liquide-vapeur,
oscillateur forcé, lois d'échelle diffusives
B Température de cuisson 16–36 premier principe, lois de Newton et de Fourier,
bilan sur une tranche, **odeint**, conditions limites
C Microfiltration 37–45 analyse dimensionnelle, loi de Darcy,
analogie électrique, séparation des variables
D Réfractomètre 46–51 Snell-Descartes, réflexion totale, écart normalisé

**Trois réflexes qui font la différence sur cette épreuve.**
— Contrôler chaque résultat numérique par un ordre de grandeur. Deux questions au moins (Q35
et Q45) débouchent sur des valeurs invraisemblables : le sujet teste manifestement la capacité à
s'en apercevoir et à le dire, comme l'y invite explicitement son en-tête.
— Justifier les signes par la physique. Signe du flux de Newton (Q16), signe du gradient (Q23),
signe de la charge de l'électron (Q8) : à chaque fois, le raisonnement (« l'énergie va du chaud
vers le froid », « le maximum est au centre ») vaut mieux qu'une formule mémorisée.
— Soigner les schémas. Le bilan de forces sur la soupape (Q3), le tracé de $T(t)$ (Q19), le profil pair
(Q29), les lois de Snell (Q46) et la marche du rayon (Q47) sont explicitement demandés; ce sont
des points faciles, perdus par les copies pressées.
