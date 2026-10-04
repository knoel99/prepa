# Corrigé — Composition de chimie A

X-ESPCI-ENS, concours d'admission 2026 — filière PC, épreuve $n^{o}$ 4

Eau et chimie : caractériser, traiter et prévenir la pollution organique

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.
**Thème et fil directeur.** Le sujet suit la matière organique dans l'eau, de sa mesure à son
élimination. Le problème 1 enchaîne trois méthodes : la DCO (dosage en retour du dichromate
en excès — atomistique, diagrammes de distribution, oxydoréduction, titrage), la DBO (cinétique
d'ordre 1 et autoépuration bactérienne), puis l'oxydation hydrothermale supercritique (diagramme
de phases, cinétique à trois constantes, Arrhenius). Le problème 2 traite la synthèse totale d'un
antibiotique, l'énacyloxine IIa : rétrosynthèse, groupes protecteurs, mécanismes ioniques, RMN **1** H
et catalyse au palladium.
Le fil directeur du problème 1 est un même geste répété à trois échelles de temps : on ne mesure
jamais la matière organique directement, on mesure ce qu'il faut d'oxydant pour la détruire — deux
heures avec le dichromate, cinq jours avec les bactéries, vingt secondes en eau supercritique.

**Carte stratégique.** Le rapport du jury de cette session n'est pas publié ; les commentaires cidessous ne lui attribuent rien. L'énoncé signale que les questions marquées (\) « nécessitent plusieurs
étapes de raisonnement » et « seront valorisées » : ce sont les questions 6, 7, 12, 16, 22, 33, 41, 46,
54, 56, 57. Trois remarques :
• Les questions 1 à 5, 8, 13, 20, 23 à 25 sont du cours strict : elles constituent le socle et doivent
être expédiées sans faute.
• Les questions 16 à 19 forment un bloc : établir la formule (16) puis l'appliquer trois fois (17, 18,
19). Une erreur de facteur dans la formule coûte quatre questions.
• L'énoncé exige que toutes les réponses soient justifiées, même quand ce n'est pas demandé : une
réponse numérique nue ne vaut rien ici.

**Note de lecture.** Le préambule de ce corrigé ne charge pas de paquet de dessin de formules
développées. Les structures du problème 2 sont donc décrites avec précision (enchaînement des
atomes, stéréodescripteurs) plutôt que dessinées ; les schémas de principe et les courbes, eux, sont
tracés.

## Problème 1 : la baignabilité de la Seine

**I. Mesure de la pollution organique par la DCO**

**Question 1**

**Rédaction.** La règle de Klechkowski remplit les sous-couches par valeurs croissantes de $n + \ell$, puis
de $n$ croissant. Pour $Z = 24$ :

$Cr : 1s^{2} 2s^{2} 2p^{6} 3s^{2} 3p^{6} 4s^{2} 3d^{4}$

$\square$

**Commentaire.** L'énoncé précise « en appliquant strictement la règle de Klechkowski » : c'est
un avertissement, car la configuration réellement observée est $4s^{1} 3d^{5}$ (demi-couche $d$ remplie, plus
stable). Le signaler en une phrase est valorisé ; l'écrire à la place de ce qui est demandé ne l'est pas.

**Question 2**

**Rédaction.** La formule de Lewis de $Cr_{2}O_{7}^{2-}$ (figure 1) fait apparaître trois environnements
d'oxygène :
• quatre liaisons doubles terminales $Cr=O$ ;
• deux liaisons simples terminales $Cr-O^{-}$ (oxygènes portant la charge) ;
• deux liaisons simples vers l'oxygène pontant, $Cr-O-Cr$.

Il y a donc
$3$ longueurs de liaison différentes

classées par ordre croissant :

$d(Cr=O) < d(Cr-O_{terminal}^{-}) < d(Cr-O_{pontant})$

Justification. La longueur d'une liaison décroît quand son ordre croît : la double liaison est la plus
courte. Entre les deux liaisons simples, l'oxygène pontant est engagé dans deux liaisons et partage
son doublet entre deux atomes de chrome : le recouvrement avec chaque chrome est moindre, la
liaison est plus longue que celle de l'oxygène terminal chargé, dont le doublet n'est partagé qu'avec
un seul chrome (et qui bénéficie en outre d'une délocalisation partielle). $\square$

**Question 3**

**Rédaction.** La charge formelle vaut $n_{v} - n_{nl} - n_{liaisons}$, où $n_{v} = 6$ pour l'oxygène :
• oxygènes doublement liés (4) : $6 - 4 - 2 = 0$ ;
• oxygène pontant : $6 - 4 - 2 = 0$ ;
• oxygènes terminaux simplement liés (2) : $6 - 6 - 1 = -1$ .

La somme vaut bien $2 \times (-1) = -2$, la charge de l'ion. $\square$

**Question 4**

**Rédaction.** L'oxygène est au nombre d'oxydation $-II$ et l'hydrogène $+I$ dans ces espèces. En
écrivant la neutralité électronique :

$CrO_{4}^{2-} : n(Cr) + 4(-2) = -2 =\Rightarrow n(Cr) = +VI,$
$HCrO_{4}^{-} : (+1) + n(Cr) + 4(-2) = -1 =\Rightarrow n(Cr) = +VI,$
$Cr_{2}O_{7}^{2-} : 2n(Cr) + 7(-2) = -2 =\Rightarrow n(Cr) = +VI.$

Les trois espèces portent le chrome au degré $+ VI$

Conséquence importante : le passage de l'une à l'autre (déprotonation, condensation) n'est pas une
réaction d'oxydoréduction — ce sont des équilibres acido-basiques et de condensation. $\square$

**Question 5**

**Rédaction.** Le chrome total étant conservé, « $CrO_{4}^{2-}$ majoritaire » signifie $[CrO_{4}^{2-}] \geqslant 10[HCrO_{4}^{-}]$
et $\geqslant 10[Cr_{2}O_{7}^{2-}]$, c'est-à-dire que le chromate représente plus de $\approx 90\%$ du chrome. Sur la figure
2A ( $C_{tot} = 8$ mmol $\cdot L^{-1}$), la courbe du chromate atteint $\approx 7,3$ mmol $\cdot L^{-1}$ tandis que les deux autres
espèces sont pratiquement retombées à zéro vers $pH \simeq 6,5$ ; sur la figure 2B ( $40$ mmol $\cdot L^{-1}$), il faut
attendre $pH \simeq 7$.
$CrO_{4}^{2-}$ majoritaire pour $pH \gtrsim 6,5$ à $7$

$\square$

**Question 6** (\*)

**Stratégie.** Écrire la condensation, exprimer sa constante, la calculer sur la figure 2B à pH $= 3$,
puis raisonner sur le nombre d'espèces dissoutes pour le signe de $\Delta_{r}S^{\circ}$.

**Rédaction.** La condensation de deux hydrogénochromates s'écrit

$2 HCrO_{4}^{-} = Cr_{2}O_{7}^{2-} + H_{2}O$

(elle conserve le degré $+VI$, question 4, et la charge : $2\times(-1) = -2$). Sa constante apparente, l'eau
étant le solvant (activité unité) et les concentrations rapportées à $c^{\circ} = 1$ mol $\cdot L^{-1}$, vaut

$\circ 2- \circ$
$K = \frac{[Cr_{2}O_{7} ]/c}{\bigl( - \circ\bigr)^{2}}.$
$[HCrO_{4} ]/c$

Sur la figure 2B à $pH = 3$ : $[HCrO_{4}^{-}] \simeq 10$ mmol $\cdot L^{-1}$ et $[Cr_{2}O_{7}^{2-}] \simeq 15$ mmol $\cdot L^{-1}$ (bilan de chrome
: $10 + 2 \times 15 = 40$ mmol $\cdot L^{-1} \checkmark$). D'où

$K^{\circ} \simeq \frac{1,5 \times 10^{-2}}{\bigl( -2\bigr)^{2}} =\Rightarrow K^{\circ} \simeq 1,5 \times 10^{2}$

$1,0 \times 10$

Contrôle sur la figure 2A ( $[HCrO_{4}^{-}] \simeq 4$, $[Cr_{2}O_{7}^{2-}] \simeq 2$ mmol $\cdot L^{-1}$, bilan $4 + 2 \times 2 = 8 \checkmark$) :
$K^{\circ} \simeq 2 \times 10^{-3}/(4 \times 10^{-3})^{2} \simeq 1,3 \times 10^{2}$. Les deux lectures concordent, ce qui valide l'estimation.
Signe de $\Delta_{r}S^{\circ}$. La réaction consomme deux solutés et n'en produit qu'un, la molécule d'eau
formée rejoignant le solvant. Le nombre d'entités dissoutes libres diminue, donc le désordre du
système diminue :
$\circ$
$\frac{\Delta_{r}S < 0}{2- \circ}$

(l'ordre de grandeur tabulé confirme : $S^{\circ}(Cr_{2}O_{7} )+S (H_{2}O)-2S^{\circ}(HCrO_{4}^{-}) \simeq -40$ J $\cdot K^{-1}\cdot$ mo $l^{-1}$).
$\square$

**Question 7** (\*)

**Stratégie.** La condensation est d'ordre deux par rapport au monomère : le dimère croît comme le
carré de celui-ci, donc sa part augmente avec la concentration totale.
**Rédaction.** À pH fixé et très acide, la forme basique $CrO_{4}^{2-}$ est négligeable : tout le chrome
est réparti entre $HCrO_{4}^{-}$ et $Cr_{2}O_{7}^{2-}$, avec

$C_{tot} = [HCrO_{4}^{-}] + 2[Cr_{2}O_{7}^{2-}]$ et $[Cr_{2}O_{7}^{2-}] = K^{\circ} [HCrO_{4}^{-}]^{2}.$

La seconde relation est quadratique : si $[HCrO_{4}^{-}]$ est multipliée par $\lambda$, $[Cr_{2}O_{7}^{2-}]$ est multipliée par
$\lambda^{2}$. Le dimère croît donc plus vite que le monomère, et la fraction de chrome sous forme dimérique
augmente avec $C_{tot}$.
Vérification sur les figures. En passant de 2A à 2B, $C_{tot}$ est multipliée par $5$ : $[HCrO_{4}^{-}]$ passe
de $4$ à $10$ mmol $\cdot L^{-1}$ (facteur $2,5$) tandis que $[Cr_{2}O_{7}^{2-}]$ passe de $2$ à $15$ (facteur $7,5 \simeq 2,5^{2} \checkmark$). La
part du chrome sous forme dimérique passe de $4/8 = 50\%$ à $30/40 = 75\%$.
Lecture qualitative (Le Chatelier). Augmenter la concentration totale, c'est « comprimer » le
système : il évolue dans le sens qui diminue le nombre d'entités dissoutes, c'est-à-dire le sens de la
condensation.
Plus le chrome est concentré, plus il est dimérisé
$\square$

$1$
e
m
or
hc $2_{-}$
u $Cr$ sous forme $Cr2O_{7}$
dn $0.5 Cr$ sous forme $HCrO_{4}^{-}$
oit
c
arf
fig. 2A fig. 2B
$0$
$0 10 20 30 40 50 60$
$C_{tot}$ (mmol $\cdot L^{-1}$)

Figure 1: Question 7 : répartition du chrome à pH très acide, calculée avec $K^{\circ} = 1,5 \times 10^{2}$. La
condensation étant d'ordre 2 en monomère, la dimérisation gagne du terrain à mesure que la solution
se concentre — d'où les $50\%$ de la figure 2A et les $75\%$ de la figure 2B.

**Question 8**

**Rédaction.** Le chrome passe de $+VI$ à $+III$, soit $3$ électrons par chrome et $6$ par dichromate ; on
équilibre les oxygènes par $H_{2}O$ et les charges par $H^{+}$ :

$Cr_{2}O_{7}^{2-} + 14H^{+} + 6e^{-} = 2Cr^{3+} + 7H_{2}O$

(vérification des charges : $-2 + 14 - 6 = +6 = 2 \times (+3) \checkmark$). $\square$

**Question 9**

**Rédaction.** Une mole de $K_{2}Cr_{2}O_{7}$ met en jeu $6$ moles d'électrons (question 8). Le dioxygène, lui,
est réduit selon $O_{2} + 4H^{+} + 4e^{-} = 2H_{2}O$ : une mole de $O_{2}$ met en jeu $4$ moles d'électrons. La
quantité de dioxygène équivalente à une mole de dichromate est donc

$n(O_{2}) = \frac{6}{4} = 1,5$ mol$, m(O_{2}) = 1,5 \times 32 = 48 g$

$1$ mol de $K_{2}Cr_{2}O_{7} \equiv 48000 mg de O_{2}$
$\square$

**Question 10**

**Rédaction.** Le principe est celui d'un dosage en retour. On introduit le dichromate en excès connu
( $n_{t} = C_{t}V_{t}$) et on chauffe deux heures à reflux en milieu sulfurique concentré, catalysé par $Ag^{+}$
: toute la matière organique oxydable (95% des composés) est alors détruite, en consommant une
partie du dichromate. Le dichromate restant est ensuite titré par les ions $Fe^{2+}$ du sel de Mohr. La
différence entre le dichromate introduit (mesurée sur le témoin négatif) et le dichromate restant donne
le dichromate consommé, donc le nombre d'électrons captés par l'oxydant, donc — via l'équivalence
de la question 9 — la masse de dioxygène qu'il aurait fallu pour faire le même travail : c'est la DCO.
$\square$

**Question 11**

**Rédaction.** La solution introduite a $C_{t} = 4,2 \times 10^{-2}$ mol $\cdot L^{-1}$ de $K_{2}Cr_{2}O_{7}$, soit $42$ mmol $\cdot L^{-1}$ de
dimère, donc $84$ mmol $\cdot L^{-1}$ de chrome : c'est le double de la figure 2B. Or, à $pH = 3$, la figure 2B
donne déjà $75\%$ du chrome sous forme dimérique, et la question 7 a établi que cette proportion
croît avec la concentration totale ; de plus les tubes contiennent $15$ mL d'acide sulfurique concentré,
donc un pH très inférieur à $3$, ce qui déplace encore la condensation vers le dimère (le chromate est
totalement protoné). L'approximation « tout le chrome est sous forme $Cr_{2}O_{7}^{2-}$ » est donc légitime
dans les conditions de la DCO.
Réserve à formuler cependant : la figure 2 s'arrête à $pH = 3$ et à $40$ mmol $\cdot L^{-1}$, si bien que cette
conclusion repose sur une extrapolation de la tendance, non sur une lecture directe. $\square$

**Question 12** (\*)

**Stratégie.** Compter les électrons échangés lors de l'oxydation complète de l'hydrogénophtalate en
$CO_{2}$, via le nombre d'oxydation moyen du carbone.
**Rédaction.** L'hydrogénophtalate de potassium a pour formule $C_{8}H_{5}KO_{4}$, de masse molaire
$M = 8 \times 12 + 5 \times 1 + 39 + 4 \times 16 = 204$ g $\cdot$ mo $l^{-1}$.

Nombre d'oxydation moyen du carbone. Avec $K$ à $+I$, $H$ à $+I$, $O$ à $-II$ et la molécule neutre :
$8n(C) + 5(+1) + (+1) + 4(-2) = 0 =\Rightarrow n(C) = +\frac{2}{8} = +0,25.$

Électrons échangés. Dans $CO_{2}$ le carbone est à $+IV$ ; chaque carbone cède donc $4 - 0,25 = 3,75$
électrons, et la molécule entière $8 \times 3,75 = 30$ électrons.

Équivalent en dioxygène. $O_{2}$ captant $4$ électrons par molécule, il faut $30/4 = 7,5$ mol de $O_{2}$ par
mole d'hydrogénophtalate. D'où
$DCO_{th} = C \times 7,5 \times M(O ) = 2,1 \times 10^{-3} \times 7,5 \times 32 = 2,1 \times 10^{-3} \times 240,$
$\frac{h 2}{DCO = 0,504 g \cdot L^{-1} \simeq 5,0 \times 10^{2} mg \cdot L^{-1} de O}$

$th 2$
La solution témoin positif correspond donc bien à une DCO théorique de $500$ mg $\cdot L^{-1}$. $\square$

**Commentaire.** Le calcul par le nombre d'oxydation moyen évite d'avoir à équilibrer $C_{8}H_{5}KO_{4}+$
c $\frac{15}{2}$ om $Op_{2}$ t $\rightarrow$ er $8$ de $C$ s $Oa_{2}$ to $+$ m$.$ e$.$ s$.$., où le potassium est un piège. Compter des électrons est toujours plus sûr que

**Question 13**

**Rédaction.** On combine la demi-équation de la question 8 avec $Fe^{3+} + e^{-} = Fe^{2+}$ (multipliée par
6 et retournée) :

$Cr_{2}O_{7}^{2-} + 6Fe^{2+} + 14H^{+} -\rightarrow 2Cr^{3+} + 6Fe^{3+} + 7H_{2}O$

$\square$

**Question 14**

**Rédaction.** Caractère total. À pH $= 0$, la constante d'équilibre vaut

$log K^{\circ} = \frac{Cr2O_{7} /Cr^{3+} Fe /Fe}{0,06}n\bigl(E^{\circ} 2^{-} - E^{\circ} 3^{+} 2^{+}\bigr) = \frac{6 \times (1,33 - 0,77)}{0,06} = \frac{6 \times 0,56}{0,06} = 56,$

soit $K^{\circ} \simeq 10^{56} \gg 10^{4}$ : la réaction est quantitative.

Repérage de l'équivalence. On utilise l'indicateur rédox coloré à l'orthophénanthroline. Avant
l'équivalence, tout le $Fe^{2+}$ versé est immédiatement oxydé par le dichromate encore présent : le
complexe de l'indicateur reste sous sa forme oxydée, bleu pâle (la solution étant par ailleurs verte
à cause des $Cr^{3+}$ formés). À l'équivalence, la première goutte de $Fe^{2+}$ en excès réduit l'indicateur,
qui vire au rouge sang : le virage est net et marque le volume équivalent. $\square$

**Question 15**

**Rédaction.** Le témoin négatif ne contient que de l'eau distillée : il ne consomme donc aucun
dichromate par oxydation de matière organique. Son volume équivalent $V_{0}$ mesure ainsi la totalité
du dichromate introduit dans un tube, exactement dans les conditions de l'essai (même chauffage,
mêmes réactifs, même dilution). Il joue deux rôles :
• il fournit la référence $V_{0}$, dont on retranche $V_{m}$ pour obtenir le dichromate réellement consommé
par l'échantillon ;
• il corrige toute consommation parasite (impuretés oxydables des réactifs, décomposition thermique
du dichromate pendant les deux heures de reflux), qui affecte de la même façon l'essai et le témoin
et disparaît donc dans la différence.
$\square$

**Question 16** (\*)

**Rédaction.** Le dichromate consommé par la matière organique est la différence entre celui du
témoin et celui de l'essai. Le titrage échangeant $6Fe^{2+}$ par $Cr_{2}O_{7}^{2-}$ (question 13), avec les volumes
en mL : $-_{3}$
$n_{consommé}(Cr_{2}O_{7}^{2-}) = \frac{C_{Mohr} (V_{0} - V_{m}) \times 10}{6}$ (mol)$.$

Chaque mole de dichromate équivaut à $48000$ mg de $O_{2}$ (question 9), d'où la masse de dioxygène
équivalente

$-3$
$m(O_{2}) = 48000 \times \frac{C_{Mohr}(V_{0} - V_{m}) \times 10}{6} = 8C_{Mohr} (V_{0} - V_{m})$ (mg)$.$

En rapportant au volume de prise d'essai $V_{sol}$ exprimé en mL, soit $V_{sol} \times 10^{-3}$ L :

$DCO = \frac{8C_{Mohr}(V_{0} - V_{m})}{V_{sol} \times 10^{-3}} = 8000 C_{Mohr} \frac{V_{0} - V_{m}}{V_{sol}} (mg \cdot L^{-1} de O_{2})$

$\square$

**Question 17**

**Rédaction.** Pour le témoin positif : $V_{0} = 24,5$ mL (témoin négatif), $V_{m} = 12,2$ mL, $V_{sol} = 10$ mL,
$C_{Mohr} = 0,05$ mol $\cdot L^{-1}$ :

$DCO_{exp} = 8000 \times 0,05 \times \frac{24,5 - 12,2}{10} = 400 \times \frac{12,3}{10} = 492 mg \cdot L^{-1}.$

Le rapport à la valeur théorique de la question 12 vaut

$\frac{DCO_{exp}}{DCO_{th}} = \frac{492}{504} = 0,976,$ soit $97,6 \% \geqslant 95 \%$

Le taux d'oxydation atteint dépasse le seuil de $95\%$ annoncé : l'expérience est validée. $\square$

**Question 18**

**Rédaction.** Solution $S_{0}$ (non diluée), $V_{eq} = 0,2$ mL. Il ne reste pratiquement plus de dichromate à
titrer : l'oxydant a été totalement consommé, donc il était en défaut devant la matière organique.
L'oxydation n'a pas été complète et la DCO calculée ne serait qu'une borne inférieure : le résultat
est inexploitable (il sous-estime la pollution).
Solution $S_{3}$ (diluée 50 fois), $V_{eq} = 24,3$ mL. La différence avec le témoin n'est que $V_{0} - V_{m} =$
$24,5 - 24,3 = 0,2$ mL, de l'ordre de l'incertitude de lecture d'une burette ( $\pm0,05$ mL, soit $25\%$
d'incertitude relative ici). La consommation est trop faible pour être mesurée avec précision : le
résultat est inexploitable (trop imprécis).
Intérêt général. Pour un échantillon inconnu, on ignore a priori l'ordre de grandeur de la DCO.
Préparer une gamme de dilutions ( $1$, $2$, $10$, $50$) garantit qu'au moins l'une d'elles tombera dans la
fenêtre exploitable — ni saturation de l'oxydant, ni consommation noyée dans l'incertitude — et
l'encadrement par les deux dilutions inexploitables confirme que l'on a bien encadré la bonne valeur.
$\square$

**Question 19**

**Rédaction.** On exploite les deux dilutions intermédiaires, en multipliant par le facteur de dilution
:
$S_{1} ($ dilution $2) : DCO = 400 \times \frac{24,5 - 11,8}{10} = 508 =\Rightarrow 508 \times 2 = 1016 mg \cdot L^{-1},$

$S_{2} ($ dilution $10) : DCO = 400 \times \frac{24,5 - 22,0}{10} = 100 =\Rightarrow 100 \times 10 = 1000 mg \cdot L^{-1}.$

Les deux estimations concordent à $2\%$ près :

$DCO \simeq 1,0 \times 10^{3} mg \cdot L^{-1} de O_{2}$

La valeur issue de $S_{1}$ est la plus fiable (la plus grande différence $V_{0} - V_{m}$, donc la plus petite
incertitude relative) ; celle de $S_{2}$ la confirme. $\square$

**II. Suivi biologique par autoépuration**

**Question 20**

**Stratégie.** Retrancher la consommation propre du témoin, puis remonter à l'échantillon non dilué.
**Rédaction.** L'échantillon test contient $10$ mL d'eaux usées pour $300$ mL au total : le facteur
de dilution est $F = 300/10 = 30$.

• Consommation du témoin (eau distillée seule) : $C_{0}-C_{ed} = 9-8 = 1$ mg $\cdot L^{-1}$ (respiration endogène
des bactéries ensemencées) ;
• Consommation de l'essai : $C_{0} - C_{eu} = 9 - 2 = 7$ mg $\cdot L^{-1}$.

La consommation **imputable** aux eaux usées, dans la solution diluée, est donc $7-1 = 6$ mg $\cdot L^{-1}$. En
revenant à l'eau usée non diluée :

$DBO_{5} = 6 \times 30 = 1,8 \times 10^{2} mg \cdot L^{-1} de O_{2}$

$\square$

**Commentaire.** Deux erreurs classiques : oublier de retrancher le témoin (on trouverait $210$), et
oublier le facteur de dilution (on trouverait $6$). Le rapport $DCO/DBO_{5} \simeq 1000/180 \simeq 5,6$ montre
au passage qu'une part importante de la charge organique n'est pas biodégradable en cinq jours.

**Question 21**

**Rédaction.** L'équation $\frac{d[O_{2}]}{dt} + k_{T} ln(10)\bigl([O_{2}] - [O_{2}]_{\infty}\bigr) = 0$ est linéaire du premier ordre. En

posant $y = [O_{2}] - [O_{2}]_{\infty}$, il vient $y\dot = -k_{T} ln(10)y$, donc $y(t) = y(0)e^{-k_{T} ln(10)t} = y(0)10^{-k_{T}t}$ :

$[O_{2}](t) = [O_{2}]_{\infty} + \bigl([O_{2}]_{0} - [O_{2}]_{\infty}\bigr)10^{-k_{T}t}$

La demande biologique en oxygène étant le dioxygène **consommé** depuis l'instant initial, $DBO_{t} =$
$[O_{2}]_{0} - [O_{2}](t)$ :

$DBO_{t} = \bigl([O_{2}]_{0} - [O_{2}]_{\infty}\bigr)\bigl(1 - 10^{-k_{T}t}\bigr) = DBO_{\infty}\bigl(1 - 10^{-k_{T}t}\bigr)$

avec $DBO_{\infty} = [O_{2}]_{0} - [O_{2}]_{\infty}$. Graphiquement, $[O_{2}]$ décroît exponentiellement de $[O_{2}]_{0}$ vers son
asymptote $[O_{2}]_{\infty}$, et $DBO_{t}$ croît, concave, de $0$ vers son palier $DBO_{\infty}$ ; les deux courbes sont
symétriques l'une de l'autre par rapport à l'horizontale. $\square$

$8$

$6 \frac{DBO}{2}^{\infty}[O ](t)$
$DBO_{t}$
$4$
$[O_{2}]_{\infty}$
$2$
$t = 5$ j
$0$
$0 5 10 15 20 25$
$t$ (jours)

Figure 2: Question 21 : cinétique d'ordre 1 de l'autoépuration (tracé pour $k_{T} = 0,2 j^{-1}$). À $t = 5$
jours, $10^{-k_{T}t} = 10^{-1}$ : la $DBO_{5}$ capte déjà $90\%$ de la demande ultime — c'est ce qui fait de cinq
jours une durée conventionnelle commode.

**Question 22** (\*)

**Rédaction.** Appliquons la relation de la question 21 à $t = 5$ jours avec $k_{T} = 0,2 j^{-1}$ :

$DBO_{5} = DBO_{\infty}\bigl(1 - 10^{-0,2\times5}\bigr) = DBO_{\infty}\bigl(1 - 10^{-1}\bigr) = 0,9 DBO_{\infty}.$

Avec $DBO_{5} = 180$ mg $\cdot L^{-1}$ (question 20) :

$DBO_{\infty} = \frac{180}{0,9} = 2,0 \times 10^{2} mg \cdot L^{-1} de O_{2}$

$\square$

**Commentaire.** Le choix conventionnel de cinq jours apparaît ici sous son vrai jour : $k_{T} \times5 = 1$
exactement, donc $DBO_{5} = 0,9DBO_{\infty}$ — une mesure courte qui capte l'essentiel de la demande
ultime.

**III. Oxydation hydrothermale en conditions supercritiques**

**Question 23**

**Rédaction.** Voir la figure. Le diagramme $(P,T)$ de l'eau comporte trois domaines (solide, liquide,
vapeur) séparés par trois courbes d'équilibre concourantes au point triple ( $\simeq 0,006$ bar, $0,01$ řC).
La courbe de vaporisation s'interrompt au point critique ( $221$ bar, $374$ řC) ; au-delà, en $P > P_{c}$ et
$T > T_{c}$, s'étend le domaine supercritique, où liquide et vapeur ne se distinguent plus.
Particularité de l'eau à ne pas manquer : la frontière solide/liquide a une pente négative (la glace
est moins dense que l'eau liquide). $\square$

$P$

$374$ řC, $221$ bar
**fluide**
point critique **supercritique**

$P_{c}$
**solide liquide**

**vapeur**
point triple
$T$
$T_{c}$

Figure 3: Question 23 : diagramme de phases de l'eau. La zone hachurée ( $T > T_{c}$ et $P > P_{c}$) est
le domaine supercritique où opère le procédé : le fluide y dissout à la fois la matière organique et le
dioxygène, ce qui supprime toute limitation par le transfert entre phases.

**Question 24**

**Rédaction.** Dans $CO_{2}$, le carbone est au nombre d'oxydation $+IV$ : c'est le maximum accessible
à un atome de carbone, qui ne possède que quatre électrons de valence. Aucune oxydation
supplémentaire n'est donc possible : le $CO_{2}$ est le terme ultime de toute chaîne d'oxydation du
carbone. S'y ajoutent deux arguments : la molécule est thermodynamiquement très stable (deux
liaisons $C=O$ fortes), et c'est un gaz qui quitte le milieu, ce qui déplace les équilibres dans son sens.
$\square$

**Question 25**

**Rédaction.** La vitesse « vraie » de chaque étape s'écrit $v = k [$ org$][O_{2}]^{p}$. Le dioxygène étant
introduit en très large excès, sa concentration ne varie pratiquement pas au cours de la réaction :

$[O_{2}] \simeq [O_{2}]_{0} =$ cte. On peut alors l'absorber dans la constante,

$p$
$v = k [O_{2}]_{0} [$ org$],$
$\{ \}\{_{\prime} \}$
$k$

et la cinétique observée est d'ordre 1 par rapport à la seule matière organique : l'ordre par rapport à
$O_{2}$ a « dégénéré », il n'apparaît plus. Les constantes $k_{1}^{\prime},k_{2}^{\prime},k_{3}^{\prime}$ sont donc des constantes apparentes,
qui dépendent de la pression partielle de dioxygène choisie. $\square$

**Question 26**

**Rédaction.** La spectroscopie infrarouge convient parfaitement : d'après les données, $CO$ absorbe
à $2140$ c $m^{-1}$ et $CO_{2}$ à $2350$ c $m^{-1}$. Ces deux bandes d'élongation, intenses (les deux molécules
ont un moment dipolaire de transition non nul pour ce mode) et bien séparées ( $210$ c $m^{-1}$ d'écart),
permettent de suivre simultanément et spécifiquement les deux gaz. En pratique, on prélève en
continu une fraction de l'effluent gazeux et on l'analyse dans une cellule IR à gaz ; la loi de Beer–
Lambert donne alors les concentrations après étalonnage. Une chromatographie en phase gazeuse
couplée à un détecteur (catharomètre ou IR) est une alternative acceptable, moins bien adaptée au
suivi en temps réel. $\square$

**Question 27**

**Rédac** $t_{\prime}$ **ion.** Le schém $a_{\prime}$ de la figur $e_{\prime}$ 3B comporte trois actes élémentaires, tous d'ordre 1 apparent :
$k_{1} k_{2} k_{3}$
COT $-\rightarrow CO_{2}$, COT $-\rightarrow CO$, $CO -\rightarrow CO_{2}$. D'où

$\frac{dC_{COT}}{dt} = -(k_{1}^{\prime} + k_{2}^{\prime})C_{COT},$

$\frac{dC_{CO}}{dt} = k_{2}^{\prime} C_{COT} - k_{3}^{\prime} C_{CO},$

$\frac{dC_{CO2}}{dt} = k_{1}^{\prime} C_{COT} + k_{3}^{\prime} C_{CO}.$

$\square$

$\prime CO_{2}$
$k1$

matière organique (COT) $k_{3}^{\prime}$

$k_{2}^{\prime}$
$CO$

$O_{2}$ en excès : les trois constantes sont apparentes (question 25)

Figure 4: Question 27 : le modèle réactionnel simplifié. Le $CO$ est un intermédiaire : il se forme
puis se consomme, d'où le maximum visible sur les courbes expérimentales de la figure 6.

**Question 28**

**Rédaction.** Premier résultat. L'équation $\dot{C}_{COT} = -(k_{1}^{\prime} + k_{2}^{\prime})C_{COT}$ s'intègre immédiatement :

$-(k_{1}^{\prime}+k_{2}^{\prime})t$
$C_{COT}(t) = C_{COT,0} e$

Second résultat. En reportant dans l'équation du $CO$ :

$\frac{dC_{CO}}{dt} + k_{3} C_{CO} = k_{2} C_{COT,0} e ,$
$\prime \prime -(k_{1}^{\prime}+k_{2}^{\prime})t$

équation linéaire $d_{\prime}$ u premier ordre à coefficients constants. La solution gé $n_{\prime}$ éra $l_{\prime}$ e de l'équation
homogène est $\lambda e^{-k}3^{t}$ ; une solution particulière $e_{\prime}$ st cherchée sous l $a_{\prime}$ forme $\mu e^{-(k}1^{+k}2^{)t}$, ce qui donne
$\mu\bigl[ - (k_{1}^{\prime} + k_{2}^{\prime}) + k_{3}^{\prime}\bigr] = k_{2}^{\prime}C_{COT,0}$, soit $\mu = \frac{k_{2}C_{COT,0}}{k^{\prime} - (k^{\prime} + k^{\prime})}_{3 1 2} = -\frac{k_{2}C_{COT,0}}{k^{\prime} + k^{\prime} - k^{\prime}}_{1 2 3}$. La condition initiale

$C_{CO}(0) = 0$ impose $\lambda = -\mu$, d'où

$C_{CO}(t) = \frac{k_{2} C_{COT,0}}{k^{\prime} + k^{\prime} - k^{\prime}}^{\prime}\Bigl(e^{-k_{3}^{\prime}t} - e^{-(k_{1}^{\prime}+k_{2}^{\prime})t}\Bigr)$

$\frac{1 2 3}{\prime \prime \prime \prime}$
$-k_{3}^{\prime}t$
(expression licite tant que $k_{1} + k_{2} /= k_{3}$ ; le cas d'égalité donne $k_{2}C_{COT,0} te$ ). $\square$

**Question 29**

**R** dr **é** o **d** it **a** e **c** p **t** a **i** s **o** s **n** a**.** ntDp'aarprl'èosrilgainqeu,edsteiopnen2t8e, $-ln(k\bigl(_{1}C^{\prime}+^{CO}k_{2}^{T \prime}/)C$. $CL^{O}e^{T}s^{,}e^{0}$ u $\bigr)$ l $=$ pa$-$ ra $($ m $k^{\prime 1}$ èt $+$ re $kc^{\prime 2}$ i$)$ n $t$ ét:iqluaefiagcucreess4ibdleoietstêtdroenucne

la somme $k_{1}^{\prime} + k_{2}^{\prime}$ (pente de la droite au signe près)

et non $k_{1}^{\prime}$ et $k_{2}^{\prime}$ séparément : le suivi du COT ne distingue pas les deux voies de disparition de la
matière organique, qui la consomment de la même façon.
Améliorer la fiabilité. Multiplier les points de mesure et élargir la fenêtre temporelle (couvrir
au moins deux ou trois temps de demi-réaction) ; répéter l'expérience pour estimer la dispersion ;
exploiter une régression linéaire par moindres carrés en imposant le passage par l'origine (contrainte
physique connue), et fournir le coefficient de détermination ainsi que l'incertitude sur la pente. $\square$

**Question 30**

**Rédaction.** Il faut isoler l'étape 3, donc partir directement de son réactif : on réalise, dans les
mêmes conditions ( $450$ řC, même pression, même excès de $O_{2}$), l'oxydation hydrothermale d'un
mélange eau supercritique $+ O_{2} + CO$ pur, sans aucune matière organique. Le $CO$ n'est alors plus
alimenté par l'étape 2, et sa disparition suit une cinétique d'ordre 1 simple :

$C_{CO}(t) = C_{CO,0} e =\Rightarrow ln \frac{C_{CO}}{C_{CO,0}} = -k_{3} t.$
$-k_{3}^{\prime}t \prime$

Le suivi par IR à $2140$ c $m^{-1}$ (question 26) donne la droite dont la pente fournit $k_{3}^{\prime}$ . $\square$

**Question 31**

**Rédaction.** On dispose alors de trois informations indépendantes :
1. la figure 4 donne $S = k_{1}^{\prime} + k_{2}^{\prime}$ (question 29) ;
2. l'expérience de la question 30 donne $k_{3}^{\prime}$ ;
3. le suivi du $CO$ dans l'expérience complète donne le troisième paramètre : la formule de la question
28 ne contient plus qu'une inconnue, $k_{2}^{\prime}$, une fois $S$ et $k_{3}^{\prime}$ connus. On peut l'obtenir par ajustement
de la courbe $C_{CO}(t)$ entière, ou plus simplement à partir de son maximum — ou encore, aux temps
très courts, du rapport initial $\frac{dC_{CO}/dt}{dC_{CO2}/dt}\vert_{t=0} = \frac{k_{2}}{k^{\prime}}_{1}^{\prime}$, qui donne directement la répartition entre les

deux voies.
On en déduit enfin $k_{1}^{\prime} = S - k_{2}^{\prime}$ par différence. $\square$

**Question 32**

**Stratégie.** Loi d'Arrhenius : $lnk = lnA - \frac{E_{a}}{R} \cdot \frac{1}{T}$. L'abscisse étant $x = 1000/T$, la pente vaut

$-E_{a}/(1000R)$.
**Rédaction.** Les deux régressions de la figure 5 sont $y = -11,10x + 13,03$ ( $r^{2} = 0,999$) et
$y = -10,31x + 11,23$ ( $r^{2} = 0,964$), avec $x = 1000/T$ en $K^{-1}$. Donc

$E = -$ pente $\times 1000 \times R.$
$\frac{a}{E (droite de pente - 11,10) = 11,10 \times 1000 \times 8,314 \simeq 9,2 \times 10^{4} J \cdot mol^{-1} \simeq 92 kJ \cdot mol^{-1},}$

$a$
$E_{a} ($ droite de pente $- 10,31) = 10,31 \times 1000 \times 8,314 \simeq 8,6 \times 10^{4} J \cdot mol^{-1} \simeq 86 kJ \cdot mol^{-1}.$

Commentaire des valeurs. Elles sont toutes deux de l'ordre de $90$ kJ $\cdot$ mo $l^{-1}$, valeur typique d'une
réaction radicalaire en phase homogène dont l'étape déterminante est une rupture ou un transfert
d'atome — ni une simple diffusion (quelques kJ $\cdot$ mo $l^{-1}$), ni une rupture de liaison forte non assistée
(plusieurs centaines). Surtout, elles sont très voisines (écart de $6$ kJ $\cdot$ mo $l^{-1}$, soit $7\%$) : la répartition
entre les deux voies, gouvernée par $k_{2}^{\prime}/k_{1}^{\prime} = \frac{A_{2}}{A_{1}} exp\bigl[-(E_{a2} -E_{a1})/RT\bigr]$, ne varie donc que très peu

avec la température dans la gamme étudiée. Le meilleur ajustement de la première droite ( $r^{2} = 0,999$
contre $0,964$) rend son énergie d'activation nettement plus fiable. $\square$

**Question 33** (\*)

**Stratégie.** Si les trois étapes avaient la même énergie d'activation, une hausse de température ne
ferait que dilater l'échelle des temps : les courbes se superposeraient après changement d'échelle, et
en particulier la hauteur relative du maximum de $CO$ serait inchangée. Toute déformation de cette
hauteur trahit une différence d'énergie d'activation.
**Rédaction.** Lisons la figure 6. À $400$ řC, $C_{CO}$ croît de façon monotone sur les $20$ s de l'expérience
: le $CO$ s'accumule, sans maximum. À $425$ řC le comportement reste voisin. C'est à partir de $450$ řC
que la courbe de $CO$ présente un maximum net, de plus en plus précoce ensuite : vers $5$ s à $475$ řC,
vers $3$ s à $500$ řC, le $CO$ ayant alors pratiquement disparu à $20$ s tandis que le $CO_{2}$ atteint $0,9C_{0}$.

Autrement dit, la consommation du $CO$ (étape 3) s'accélère avec la température plus vite que
sa formation (étape 2) et que la disparition du COT (étapes 1 et 2). Le rapport $k_{3}^{\prime}/(k_{1}^{\prime} + k_{2}^{\prime})$ croît
donc avec $T$, ce qui, en écriture d'Arrhenius,
$\frac{k_{3}}{k^{\prime} + k^{\prime}}_{1 2}^{\prime} \propto exp\bigl[-\frac{E_{a3} - E_{a,12}}{RT}\bigr]$

n'est possible que si l'exposant devient moins négatif quand $T$ croît, c'est-à-dire si

$E_{a3} > E_{a1}$ et $E_{a3} > E_{a2}$

L'oxydation du monoxyde de carbone est donc l'étape la plus activée des trois : c'est elle qui est
cinétiquement limitante à basse température (d'où l'accumulation de $CO$ à $400$ řC), et c'est elle qui
bénéficie le plus d'une élévation de température. $\square$

**Commentaire.** C'est la question la plus fine du problème : il faut comprendre qu'une
comparaison d'énergies d'activation se lit non pas sur la vitesse des courbes (qui augmente toujours
avec $T$) mais sur leur forme relative. Le raisonnement « si les $E_{a}$ étaient égales, seule l'échelle des
temps changerait » est l'argument attendu.

**Question 34**

**Rédaction.** Sur la figure 6, la teneur résiduelle en COT à $t = 20$ s vaut environ $0,26C_{0}$ à $400$ řC,
$0,18C_{0}$ à $425$ řC, $0,05C_{0}$ à $450$ řC, $0,02C_{0}$ à $475$ řC et pratiquement $0$ à $500$ řC ; la courbe n'atteint

zéro que vers $18$ s à $475$ řC et vers $13$ s à $500$ řC. La dégradation est donc complète en moins de $20$
secondes à partir de
$T \simeq 475$ řC

(à $450$ řC il subsiste encore $5\%$ du COT au bout de $20$ s : c'est la limite).

Efficacité comparée. Le traitement biologique demande cinq jours pour capter $90\%$ de la demande
ultime (questions 20 à 22), soit $4,3 \times 10^{5}$ s ; l'oxydation hydrothermale détruit plus de $99\%$ de la
matière organique en $20$ s, soit un gain d'un facteur $\sim 2\times10^{4}$. Le procédé est donc incomparablement
plus rapide, et il traite aussi la fraction non biodégradable (rappelons $DCO/DBO_{5} \simeq 5,6$).
Il faut cependant en pointer le prix : maintenir un réacteur au-delà de $221$ bar et $475$ řC
impose des matériaux résistants à la corrosion en milieu supercritique et une dépense énergétique
considérable. C'est pourquoi l'oxydation hydrothermale reste réservée aux effluents industriels
concentrés ou réfractaires, le traitement biologique demeurant la solution de référence pour les eaux
résiduaires urbaines — les deux procédés étant complémentaires et non concurrents. $\square$
## Problème 2 : synthèse de l'énacyloxine IIa

**Remarque.** Le rapport 2025 est explicite : « la justification de l'emploi d'un solvant ou d'une
molécule ne peut se faire sans représentation chimique », et « un soin particulier est attendu dans
l'écriture des mécanismes ». Les structures et les mécanismes sont donc dessinés chaque fois que la
question le demande, et non décrits en toutes lettres.

**Assemblage des fragments B et C**

**Question 35**

**Rédaction.** Regardons les deux partenaires sur la figure 7. Le **fragment B** se termine par une
méthylcétone $-C(= O)-CH_{3}$, dont le méthyle est le carbone $C_{16}$ ; le **fragment C** commence par
un aldéhyde, le carbone $C_{17}$. Aucun des deux ne peut être transformé en organomagnésien ou en
organolithien : tous deux portent des carbonyles, que l'organométallique attaquerait immédiatement.
La liaison $C_{16}-C_{17}$ se crée donc par aldolisation croisée dirigée : on déprotone la méthylcétone de
B en énolate, puis on lui fait attaquer l'aldéhyde de C.

(i) LDA (1,0 équiv.), THF anhydre, $- 78$ řC, sous Ar

(ii) addition lente de l'aldéhyde du fragment C, $- 78$ řC ; (iii) hydrolyse par $NH_{4}Cl$ aq. sat.

Précautions.
• Base encombrée et non nucléophile (LDA, ou LiHMDS) : une base nucléophile s'additionnerait
sur l'ester éthylique du fragment B ou sur le carbonyle lui-même.
• Déprotonation totale préalable, avant toute introduction de l'aldéhyde : c'est ce qui rend
l'aldolisation dirigée. Une base en défaut laisserait coexister cétone et énolate, d'où autoaldolisation du fragment B.
• Basse température ($-78$ řC) : au-delà, l'aldol se déshydraterait (crotonisation) et les centres
stéréogènes en $\alpha$ s'épimériseraient.
• Milieu strictement anhydre et aprotique, sous atmosphère inerte : l'énolate est une base forte.

$\square$

**Question 36**

**Rédaction.** Mécanisme en trois temps (représentation simplifiée autorisée par l'énoncé ; $R^{B}$ désigne
le reste du fragment B, $R^{C}$ celui du fragment C).

(1) Déprotonation en $\alpha$. Le doublet non liant de l'amidure arrache un proton du méthyle $C_{16}$
; le doublet de la liaison $C-H$ se déplace vers la liaison $C_{16}-C$, tandis que le doublet $\pi$ du $C=O$
bascule sur l'oxygène. On obtient un énolate, stabilisé par mésomérie entre le carbone et l'oxygène :

$O O^{\ominus} O$

$C C C$
$B LDA B B \ominus$
$R CH3 ----\rightarrow R CH2 \leftarrow\rightarrow R CH2$

(2) Addition nucléophile sur l'aldéhyde. Le carbone $C_{16}$ de l'énolate, porteur de la densité
électronique, attaque le carbone électrophile $C_{17}$ de l'aldéhyde ; le doublet $\pi$ du $C=O$ de l'aldéhyde
se déplace sur son oxygène. Il se forme la liaison $C_{16}-C_{17}$ et un alcoolate :

$O O^{\ominus}$

$C CH$
$R^{B} CH2 R^{C}$

(3) Hydrolyse. Lors du traitement par $NH_{4}Cl$ aqueux, l'alcoolate capte un proton (flèche du
doublet non liant de l'oxygène vers le $H$), ce qui libère la $\beta$-hydroxycétone :

$R^{B}-CO-CH_{2}-CH(OH)-R^{C}.$

Le produit est bien celui attendu : c'est le motif $C=O$ en $C_{15}$ et $OH$ en $C_{17}$ que l'on retrouve sur
l'énacyloxine IIa de la figure 7. $\square$

**Question 37**

**Rédaction.** Lisons le fragment C sur la figure 7. C'est la chaîne à sept carbones $C_{17}$ à $C_{23}$ :

$OTBS$

$OHC$

$Cl$

soit $OHC-CHCl-CH(OTBS)-CH=CH-CH_{2}-CH_{3}$, avec de gauche à droite $C_{17}$ (aldéhyde), $C_{18}$
(porteur du chlore, liaison hachurée), $C_{19}$ (porteur de l' $OTBS$, liaison grasse), $C_{20}=C_{21}$, puis $C_{22}$ et
$C_{23}$.
Dénombrons les éléments de stéréodescription.
• $C_{18}$ porte $Cl$, $H$, $C_{17}$ (aldéhyde) et $C_{19}$ : quatre substituants différents, c'est un carbone
asymétrique.
• $C_{19}$ porte $OTBS$, $H$, $C_{18}$ et $C_{20}$ : c'est le second carbone asymétrique.
• $C_{20}=C_{21}$ est disubstituée, chaque carbone portant un $H$ et une chaîne différente : elle est siège
d'une isomérie $Z/E$.
• Aucun autre carbone n'est stéréogène ( $C_{22}$ porte deux $H$), et la molécule ne possède aucun élément
de symétrie interne : il n'y a ni composé méso ni pseudo-asymétrie.

$N = 2^{2} \times 2 = 8$ stéréoisomères de configuration

$\square$

**Question 38**

**Rédaction.** On applique les règles de Cahn–Ingold–Prelog centre par centre, en lisant les liaisons
hachurée et grasse de la figure 7.
Carbone $C_{18}$ (porteur du chlore). Classement des quatre substituants :

$Cl (Z = 17) > C_{17} \{O,O,H\} > C_{19} \{O,C,H\} > H.$

$C_{17}$ est l'aldéhyde : la double liaison $C=O$ se duplique en $\{O,O,H\}$, ce qui le place devant $C_{19}$, de
jeu $\{O,C,H\}$. Sur la figure, le chlore est en liaison hachurée, donc $H$ pointe vers l'avant : on lit le
sfaeinbsleapppriaorreitnét e $a$ st $\rightarrow$ ve $b$ rs $\rightarrow$ l'o $c$ b,sqeruviaetseturt.riDgo'noùom $C$ étridqueec,opnufiigsuornatilo'innv $R$ er.se puisque le substituant de plus
$18$
Carbone $C_{19}$ (porteur de l' $OTBS$). Classement :

$O > C_{18} \{Cl,C,H\} > C_{20} \{C,C,H\} > H.$

$C_{18}$ porte un chlore et l'emporte donc sur $C_{20}$, dont la double liaison ne duplique qu'un carbone.
eLs't $O$ h $T$ o $B$ ra $S$ iréet.aDnt'oeùn $C$ liaisdoencgornafissgeu,r $H$ atipoonin $R$ t.e vers l'arrière : on lit directement le sens $a \rightarrow b \rightarrow c$, qui
$19$

Fragment C : $(18R,19R),$ double liaison $C_{20}=C_{21}$ de configuration $E$

$\square$

**Synthèse de la partie Est du fragment B**

**Question 39**

**Rédaction.** La molécule **1** est l'épibromhydrine : $BrCH_{2}-CH($– $O$–$)CH_{2}$, c'est-à-dire un époxyde
portant un $CH_{2}Br$. La réaction avec PMBOH (l'alcool $p$-méthoxybenzylique) en présence de NaH
est une synthèse de Williamson :
1. Déprotonation. L'hydrure $H^{-}$, base très forte, arrache le proton de la fonction alcool : la flèche
part du doublet $H^{-}$ vers l'hydrogène de $O-H$, celle de la liaison $O-H$ revenant sur l'oxygène. Il se
forme l'alcoolate $PMBO^{-},Na^{+}$ et du dihydrogène — réaction totale et irréversible, le dégagement
gazeux déplaçant l'équilibre ( $pK_{a}(H_{2}/H^{-}) = 35$ contre $\simeq 16$ pour un alcool).
2. Substitution nucléophile bimoléculaire. L'alcoolate, nucléophile fort, attaque le carbone porteur
du brome en anti du groupe partant : la flèche part d'un doublet non liant de l'oxygène
vers ce carbone, celle de la liaison $C-Br$ partant sur le brome. On obtient l'éther **2**,
$PMBO-CH_{2}-CH($– $O$–$)CH_{2}$, et l'ion bromure.
$\square$

**Question 40**

**Rédaction.** La molécule **1** possède deux sites électrophiles : le carbone porteur du brome, et les
deux carbones de l'époxyde, tendu et donc activé. L'alcoolate peut donc aussi ouvrir l'époxyde par
attaque sur le carbone le moins encombré (le $CH_{2}$ du cycle), ce qui conduit au produit secondaire

$PMBO-CH_{2}-CH(OH)-CH_{2}Br$

(un bromhydrine-éther, dont l'alcoolate intermédiaire peut d'ailleurs se recycliser). Une seconde
réaction parasite est la double substitution, l'alcoolate formé après ouverture attaquant à son tour
une autre molécule de **1** (oligomérisation). $\square$

**Question 41** (\*)

**Rédaction.** La molécule **2** — produit de la substitution sur $C-Br$ — est obtenue très
majoritairement pour deux raisons cumulées :
• Nature du groupe partant. L'ion bromure est un excellent nucléofuge (base très faible, très
polarisable) ; l'ouverture d'un époxyde exige au contraire de rompre une liaison $C-O$ dont le
partant est un alcoolate, base forte et donc mauvais nucléofuge. La barrière est nettement plus
basse sur $C-Br$.
• Accessibilité et statistique. Le carbone porteur du brome est un $CH_{2}$ primaire exocyclique, très
accessible, alors que les carbones de l'époxyde sont contraints dans un cycle à trois chaînons et
davantage encombrés du côté substitué.
L'argument décisif est cependant celui de la **convergence**. Supposons en effet que l'alcoolate attaque
le carbone terminal de l'époxyde plutôt que le $CH_{2}Br$ : l'alcoolate secondaire ainsi engendré se trouve
en position $\beta$ de l'atome de brome, et se referme donc immédiatement par substitution nucléophile
intramoléculaire, régénérant un époxyde — qui n'est autre que la molécule **2**. Les deux chemins
réactionnels aboutissent au même produit, ce qui explique que **2** soit obtenu très majoritairement,
et non seulement préférentiellement.

Les deux régiochimies d'attaque convergent vers **2**

Seule l'attaque sur le carbone interne de l'époxyde, plus encombré, donnerait un produit différent
— et elle conduirait par cyclisation à un oxétane à quatre chaînons, défavorisé. $\square$

**Question 42**

**Rédaction.** Le passage de **2** à **3** met en jeu l'alcynure de lithium $TMS-C \equiv C-Li$, engendré in
situ par déprotonation du triméthylsilylacétylène par le $n$-hexyllithium (le proton acétylénique a
$pK_{a} \simeq 25$, contre $\simeq 50$ pour un alcane : la déprotonation est totale). Cet alcynure, nucléophile fort
et peu encombré, ouvre l'époxyde de **2** par attaque $S_{N}2$ sur le carbone le moins substitué du cycle,
avec inversion de configuration ; on obtient l'alcoolate, hydrolysé lors du lavage aqueux acide (étape
2) en l'alcool secondaire **3**.
Les conditions appellent trois commentaires : le milieu doit être strictement anhydre et aprotique
(l'organolithien est détruit par l'eau) ; on opère à basse température ($-78$ řC à $0$ řC) pour éviter les
réactions parasites de l'organolithien ; enfin le groupe TMS joue le rôle de protection de l'extrémité
de l'alcyne, qui serait sinon déprotonée elle aussi — il sera retiré ultérieurement. $\square$

**Question 43**

**Rédaction.** La molécule **5** porte un alcène de configuration $Z$ à la place de l'alcyne de **4**. La
transformation attendue est donc une hydrogénation partielle stéréosélective :

$H_{2} (1$ équivalent, $1$ bar$),$ catalyseur de Lindlar $(Pd/CaCO_{3}$ empoisonné au $Pb(OAc)_{2}),$ quinoléine

solvant $MeOH$ ou $AcOEt, 25$ řC, suivi du volume de $H_{2}$ absorbé.

L'addition de $H_{2}$ y est syn (les deux hydrogènes s'additionnent du même côté, à la surface du métal),
ce qui donne l'alcène $Z$ ; le catalyseur, désactivé, arrête la réduction au stade de l'alcène et ne touche
pas à l'éther PMB. Une réduction par $Na$ dans $NH_{3}$ liquide serait à proscrire ici : elle conduirait à
l'alcène $E$. $\square$

Question 44

Rédaction. Le passage de 5 à 6 met en jeu le $m$-CPBA (acide $m$-chloroperbenzoïque), réactif
d'époxydation des alcènes. La molécule 6 est donc l'époxyde correspondant à l'alcène $Z$ de 5 :

$CH_{3}-CH-CH-CH(OH)-CH_{2}-OPMB$
$\?slurbelow O$

c'est-à-dire, en toutes lettres : une chaîne $CH_{3}$ — carbone époxydique — carbone époxydique —
$CH(OH)$ — $CH_{2}$ — $O$ — $CH_{2}$ — noyau $p$-méthoxyphényle, les deux carbones époxydiques étant
reliés entre eux et à un même atome d'oxygène formant le cycle à trois chaînons. Le reste de la
molécule (alcool secondaire, éther PMB, noyau aromatique méthoxylé) est inchangé, le $m$-CPBA
étant chimiosélectif de la double liaison $C=C$. $\square$

Question 45

Rédaction. La molécule 7 est un diol vicinal (deux fonctions $OH$ portées par des carbones voisins) ;
la molécule 8 porte à leur place un acétonide, c'est-à-dire un cycle dioxolane à cinq chaînons portant
deux méthyles géminés. Il s'agit donc de la protection d'un diol vicinal sous forme d'acétonide :

2,2-diméthoxypropane (ou acétone), APTS cat., $CH_{2}Cl_{2}, 25$ řC (élimination du méthanol formé)

Mécanisme (catalyse acide, toutes les étapes étant équilibrées) :
1. protonation de l'oxygène du carbonyle de l'acétone (ou d'un méthoxy du diméthoxypropane), qui
exalte l'électrophilie du carbone central ;
2. attaque nucléophile de l'un des deux $OH$ du diol sur ce carbone, formant un hémicétal protoné ;
3. transfert de proton puis départ d'une molécule d'eau (ou de méthanol), engendrant un carbocation
stabilisé par mésomérie avec le doublet de l'oxygène restant (ion oxocarbénium) ;
4. attaque intramoléculaire du second $OH$ du diol sur cet oxocarbénium, qui referme le cycle à cinq
chaînons ;
5. déprotonation finale, qui régénère le catalyseur acide.
La formation du cycle à cinq chaînons est cinétiquement et thermodynamiquement favorisée, et
l'élimination continue du méthanol (ou de l'eau) déplace l'équilibre vers l'acétonide. $\square$

Question 46 (\*)

Stratégie. Exploiter les deux informations spectroscopiques, qui sont deux contraintes : la bande à
$1690$ c $m^{-1}$ impose une fonction, l'absence de bande au-dessus de $3000$ c $m^{-1}$ en interdit deux autres.

Rédaction. Les conditions de la première étape (DDQ, $CH_{2}Cl_{2}$, $H_{2}O$, tampon pH $7,4$) sont,
d'après la banque de données fournie, celles de la déprotection sélective d'un éther de PMB : elles
libèrent l'alcool primaire. La seconde étape (périodinane de Dess–Martin, DMP, $NaHCO_{3}$, $CH_{2}Cl_{2}$)
est une oxydation ménagée d'un alcool primaire en aldéhyde.
Les données spectroscopiques confirment ce raisonnement :
• l'absence de toute bande au-dessus de $3000$ c $m^{-1}$ exclut à la fois un $O-H$ d'alcool ( $3200$– $3700$) et
tout hydrogène aromatique ( $3000$– $3100$) : l'alcool a bien été oxydé, et le noyau $p$-méthoxyphényle
a bien été éliminé avec le groupe PMB ;
• la bande intense à $1690$ c $m^{-1}$ correspond à un $C=O$ d'aldéhyde conjugué (la table donne $1650$–
$1730$ pour un aldéhyde, avec abaissement de $20$ à $30$ c $m^{-1}$ par conjugaison) : l'aldéhyde formé
est bien conjugué avec la double liaison $C=C$ chlorée voisine.
La formule brute annoncée, $C_{13}H_{19}ClO_{3}$, est cohérente avec la perte du motif PMB ( $C_{8}H_{9}O$) et
de deux hydrogènes. La molécule 10 est donc l'aldéhyde $\alpha,\beta$-insaturé obtenu à partir de 9 par

déprotection du PMB puis oxydation :

**10** $=$ le composé **9** où le motif $CH_{2}-OPMB$ est remplacé par $CHO$

soit, en toutes lettres : chaîne $CH_{2}=CH-CH_{2}-CH=C(Cl)-$ portant le méthyle, puis le cycle
acétonide (dioxolane gem-diméthylé) dont un carbone porte désormais la fonction aldéhyde. $\square$

**Commentaire.** La question est exemplaire de la méthode attendue en synthèse : ne jamais
deviner la structure, mais la déduire de trois contraintes indépendantes — les réactifs employés,
la formule brute et les données spectroscopiques — puis vérifier qu'elles se recoupent. Ici, c'est
l'absence de bande au-dessus de $3000$ c $m^{-1}$ qui est décisive : elle démontre à elle seule que le noyau
aromatique a disparu.

**Question 47**

**Rédaction.** La molécule **11** porte, à la place de l'aldéhyde de **10**, un alcool secondaire portant un
méthyle : il s'agit donc de l'addition d'un organométallique méthylé sur l'aldéhyde, suivie d'hydrolyse
:

$1) CH_{3}MgBr ($ ou $CH_{3}Li), Et_{2}O$ ou THF anhydre$, -78$ řC $\rightarrow 0$ řC $; 2) NH_{4}Cl$ aq. saturé

L'hydrolyse finale doit être ménagée (chlorure d'ammonium plutôt qu'acide fort) afin de ne pas
ouvrir l'acétonide. Celui-ci n'est pas listé dans la banque de données du sujet, qui ne donne que
$-CHO$, $-Ac$, $-Bn$, $-TMS$, $-TBS$ et $-PMB$ ; sa labilité se justifie par sa nature d'acétal cyclique,
hydrolysable en catalyse acide, exactement comme le groupe $-CHO$ (acétal) de la banque. $\square$

**RMN** 1 **H de la molécule 5**

**Question 48**

**Stratégie.** Les constantes de couplage identifient les voisins : une constante de $7$ Hz sur $3$ H voisins
est un couplage $3J$ avec un méthyle, une constante de $1,8$ Hz un couplage allylique $4J$. La constante
entre les deux hydrogènes éthyléniques donne, elle, la stéréochimie.
**Rédaction.** La molécule **5** est $C_{1}H_{3}-C_{2}H=C_{3}H-C_{4}H(OH)-C_{5}H_{2}-O-CH_{2}-C_{6}H_{4}-OCH_{3}$. Les
signaux $c$ ( $5,65$ ppm) et $d$ ( $5,37$ ppm), chacun d'intégration $1$, sont les deux hydrogènes éthyléniques
portés par $C_{2}$ et $C_{3}$.
Attribution. Les deux signaux portent un quadruplet, signe d'un couplage avec les trois
hydrogènes équivalents du méthyle $C_{1}$ :
• le signal $c$ a $J = 7,0$ Hz : c'est un couplage $3J$ (trois liaisons, $H-C_{1}-C_{2}-H$), donc $c$ **est porté**
**par** $C_{2}$, le carbone directement voisin du méthyle ;
• le signal $d$ a $J = 1,8$ Hz : c'est un couplage $4J$ allylique (quatre liaisons, à travers la double
liaison), toujours faible, donc $d$ **est porté par** $C_{3}$.
Stéréochimie. Les deux signaux portent en outre un doublet de constante commune $J = 11,0$ Hz
: c'est le couplage $3J$ entre les deux hydrogènes éthyléniques eux-mêmes. Or la table fournie donne
$J_{ab} = 6$– $11$ Hz pour deux hydrogènes éthyléniques cis et $J_{ac} = 12$– $17$ Hz pour deux hydrogènes
trans. La valeur mesurée, $11,0$ Hz, appartient sans ambiguïté au premier intervalle et est nettement
inférieure au second :

$J = 11,0 Hz =\Rightarrow$ hydrogènes éthyléniques cis $=\Rightarrow$ alcène de configuration $Z$

ce qui confirme la stéréochimie annoncée pour **5**, et donc la sélectivité de l'hydrogénation de Lindlar
de la question 43. $\square$

**Question 49**

**Rédaction.** Attribution complète (les signaux $h$ et $i$, donnés par l'énoncé, correspondent aux deux
hydrogènes diastéréotopes du $CH_{2} n^{o}$ 5, inéquivalents parce que voisins du carbone asymétrique $C_{4}$)
:

$\frac{Signal \delta / int. / mult. Attribution Justification}{a 7,30–7,25 ; 2 ; m 2 H aromatiques ortho au CH_{2} aromatiques ; les moins blindés}$

**(loin du** $OCH_{3}$**)**
$b 6,91$**–** $6,86$ **; 2 ; m 2 H aromatiques ortho au** $OCH_{3}$ **blindés par effet mésomère**
**donneur du méthoxy**
$c 5,65$ **; 1 ; m H sur** $C_{2}$ **question 48** $(^{3}J = 7,0$ **Hz avec**
$CH_{3}$**)**
$d 5,37$ **; 1 ; m H sur** $C_{3}$ **question 48** $(^{4}J = 1,8$ **Hz**
**allylique)**
$e 4,69$ **; 1 ; m H sur** $C_{4}$ **(** $CH-OH$**) carbinol, déblindé par** $O$ **et**
**allylique**
$f 4,52$ **; 2 ; s** $O-CH_{2}-Ar$ **(benzylique) 2 H sans voisin : singulet ;**
**déblindés par** $O$ **et le cycle**
$g 3,81$ **; 3 ; s** $O-CH_{3}$ **(méthoxy) 3 H, singulet, valeur**
**caractéristique d'un méthoxy**
**aromatique**
$h 3,44$ **; 1 ; m** $1^{er}$ **H sur** $C_{5}$ **donné par l'énoncé ;**
**diastéréotope**
$i 3,35$ **; 1 ; m** $2^{e}$ **H sur** $C_{5}$ **donné par l'énoncé ;**
**diastéréotope**
$j 2,61$ **; 1 ; s large** $O-H$ **signal large, échangeable, sans**
**couplage résolu**
$k 1,68$ **; 3 ; m** $CH_{3}$ **(** $C_{1}$**) 3 H ; multiplet** $(^{3}J$ **et** $4J$**), champ**
**fort**

Le compte des hydrogènes est cohérent : $2 + 2 + 1 + 1 + 1 + 2 + 3 + 1 + 1 + 1 + 3 = 18$, en accord
avec la formule $C_{13}H_{18}O_{3}$ de **5**. $\square$

**Vers le fragment B : époxydation, protection et couplage**

**Question 50**

**Rédaction.** La partie Est du fragment B (figure 11) porte deux doubles liaisons $C=C$ : une double
liaison terminale $CH_{2}=CH-$ à une extrémité, et une double liaison trisubstituée portant l'atome de
chlore au milieu de la chaîne.
Le $m$-CPBA est un peracide : il transfère un oxygène électrophile, et réagit donc d'autant plus
vite que l'alcène est nucléophile, c'est-à-dire que sa haute occupée est haute en énergie. On oppose
ici deux effets.
• En faveur de l'alcène trisubstitué : ses trois substituants alkyle, donneurs ( $+I$, hyperconjugaison),
enrichissent la double liaison.
• Contre lui, et de façon décisive : il porte un atome de chlore, fortement électroattracteur par effet
inductif $-I$. Cet effet abaisse nettement l'énergie de sa haute occupée et l'appauvrit en électrons.
L'alcène chloré est en outre le plus encombré des deux, ce qui gêne l'approche du peracide.
Le chlore l'emporte : c'est la double liaison la moins substituée qui réagit.

C'est la double liaison terminale (monosubstituée, non chlorée)
qui est époxydée par l'unique équivalent de $m$-CPBA

C'est cohérent avec la structure de **12**, où l'on retrouve intacte la double liaison trisubstituée chlorée,
tandis que l'extrémité vinylique a été transformée. $\square$

**Question 51**

**Rédaction.** Comparons **13** et **14** sur la figure 11 : **13** porte une cétone conjuguée à l'allène, **14**
porte à sa place un alcool secondaire. Il s'agit donc d'une réduction du carbonyle, et non d'une
oxydation.
$NaBH_{4}, CeCl_{3} \cdot 7H_{2}O ($ Luche$), MeOH, 0$ řC

Justification du choix.
• Chimiosélectivité 1,2. La cétone étant conjuguée, un hydrure « mou » donnerait l'addition 1,4.
Les conditions de Luche ( $NaBH_{4}/CeCl_{3}$) durcissent le réducteur et imposent l'addition 1,2 sur le
carbonyle.
• Conditions neutres. Ni acide (l'acétonide, acétal cyclique, serait hydrolysé), ni fluorure (l'éther de
TBS serait coupé). $NaBH_{4}$ ne touche ni l'ester, ni les alcènes, ni l'allène.
• Alternative acceptable : DIBAL-H, toluène, $-78$ řC, un équivalent.
• Nouveau centre stéréogène. La réduction crée un carbone asymétrique ; si la configuration est
imposée, on emploiera une réduction énantiosélective de type CBS (oxazaborolidine de Corey–
Bakshi–Shibata) plutôt qu'un hydrure achiral.
$\square$

**Question 52**

**Rédaction.** Le groupe protecteur $P$ doit satisfaire trois contraintes simultanées : (i) être stable dans
les conditions du couplage pallado-catalysé de la figure 12 ; (ii) permettre plus tard la déprotection
sélective de cet alcool secondaire, sans toucher à l'autre alcool présent sur **15** ; (iii) ne pas être un
PMB, motif déjà présent ailleurs dans la molécule (sa déprotection au DDQ ne serait pas sélective).
Le choix naturel dans la banque fournie est l'ester acétate :

$P = Ac ($ acétate$),$ mis en place par $Ac_{2}O,$ pyridine$, 20$ řC$, 12$ h

Justification. L'acétate est stable en milieu neutre et vis-à-vis d'un catalyseur au palladium ; il n'est
pas touché par le DDQ (donc le PMB peut être ôté indépendamment) ni par le TBAF (donc un
éther silylé peut être ôté indépendamment) ; et il se déprotège très sélectivement dans des conditions
basiques douces ( $K_{2}CO_{3}$ dans le méthanol, ou $NaOH$ dilué), inoffensives pour les éthers benzyliques,
silylés et pour l'acétonide. Sa seule incompatibilité — les organométalliques $RMgX$ et $RLi$, notés «
R » dans la table, qui l'attaqueraient en fournissant une cétone — n'intervient pas dans la séquence
considérée. $\square$

**Question 53**

**Rédaction.** Le cycle catalytique de la figure 13 régénère à chaque tour le complexe de palladium :
celui-ci n'apparaît donc pas dans le bilan. Les seules espèces consommées sont l'allène **15** et l'alcool
propargylique, et la seule espèce formée est le composé de couplage **16** :

$Pd$ cat.
**15** $+ HC \equiv C-CH_{2}OH --_{L}-_{=}-_{(}-_{4-}-_{M}-_{e}-_{O}-_{P}-_{h)}-_{3}-_{P}\rightarrow$ **16**

Il s'agit d'une addition : tous les atomes des deux réactifs se retrouvent dans le produit, l'économie
d'atomes est totale, et le palladium ainsi que sa phosphine ne figurent qu'au-dessus de la flèche. $\square$

**Question 54** (\*)

**Rédaction.** L'allène de la figure 13 est $H_{2}C_{a}=C_{b}=C_{c}H-R^{2}$. Sa protonation peut se faire sur l'un
quelconque des trois carbones ; le cycle catalytique retient la protonation du carbone terminal $C_{a}$.
Voici les deux autres cations possibles.
Protonation sur le carbone terminal $C_{c}$ (celui qui porte $R^{2}$) : la charge reste sur le carbone
central, dans un cation vinylique.

$H2C CH_{2}$
$C^{\oplus} R^{2}$

Protonation sur le carbone central $C_{b}$ : la charge se retrouve sur un carbone terminal, et cette
fois elle est délocalisable — c'est un cation allylique, décrit par deux formes mésomères.

$\oplus CH_{2} CH 2 \leftarrow\rightarrow H_{2}C C^{\oplus}H 2$

$CH R CH R$

Stabilités comparées. Dans un cation vinylique, la lacune occupe une orbitale $sp$ située dans le
plan de la double liaison restante et donc orthogonale à son système $\pi$ : aucun recouvrement n'est
possible, la charge n'est pas délocalisée, et le carbone chargé est de surcroît $sp$, donc fortement
électronégatif. Ces cations sont très défavorisés. Le cation allylique, lui, est stabilisé par mésomérie
sur deux carbones : c'est le plus stable des trois.

Stabilité : cation allylique $\gg$ cations vinyliques

Conséquence, à souligner : le cycle catalytique passe pourtant par un cation vinylique. La
régiosélectivité de la protonation n'est donc pas gouvernée ici par la seule stabilité du carbocation,
mais imposée par la coordination préalable de l'allène au palladium, qui oriente l'attaque du proton.
$\square$

**Question 55**

**Rédaction.**

étape 4 : insertion (migratoire) du motif alcénique dans la sphère de coordination du palladium

étape 5 : élimination réductrice, qui forme la liaison $C(sp)-C(sp^{2})$

Lors de l'insertion, le fragment alcénique issu de l'allène protoné vient se lier au palladium sans que
son degré d'oxydation change : deux ligands déjà coordinés se réorganisent. Lors de l'élimination
réductrice, le palladium forme la liaison carbone–carbone entre l'alcynyle et le motif alcénique, libère
le composé **16** et voit son degré d'oxydation diminuer de deux unités — d'où le nom — ce qui régénère
le complexe $Pd/Cu$ de départ et referme le cycle. $\square$

**Question 56** (\*)

**Rédaction.** Attention à ne pas se tromper d'élément de stéréodescription : l'étape 4 ne crée aucun
carbone asymétrique. Elle forme une double liaison trisubstituée, celle que l'on retrouve dans **16**.
Le « diastéréoisomère » dont parle l'énoncé est donc l'isomère de géométrie $Z/E$ de cette double
liaison — la molécule comportant par ailleurs des centres stéréogènes, les deux géométries sont bien
diastéréoisomères l'une de l'autre, et non énantiomères.
Représentation. Le produit majoritaire de l'étape 4 place $R^{2}$ et le fragment palladié de part et
d'autre de la double liaison ; le diastéréoisomère minoritaire les place du même côté :

$H H$

$C [Pd] C [Pd]$
majoritaire $R^{2} C$ minoritaire $R^{2} C$
$H$
$H$

Pourquoi il est minoritaire. L'insertion est syn et irréversible dans ces conditions : la sélectivité
est sous contrôle cinétique, donc décidée par la différence d'énergie des deux états de transition. Or
celui qui mène au minoritaire place $R^{2}$ — une longue chaîne très fonctionnalisée — en interaction
stérique directe avec le fragment $Pd(L)($ alcynyle$)$, lui-même volumineux du fait de la phosphine
$(4$- $MeOPh)_{3}P$ et du cuivre. Cet état de transition congestionné est nettement plus haut en énergie
; le chemin qui écarte les deux groupes encombrants l'emporte. $\square$

**Achèvement du fragment B**

**Question 57** (\*)

**Rédaction.** Comparons **16** et **17** sur la figure 14. Il faut (a) transformer l'alcyne en double liaison
$E$ conjuguée, (b) transformer l'alcool primaire propargylique en ester éthylique $\alpha,\beta$-insaturé (deux
carbones de plus), et (c) libérer l'alcool secondaire protégé par $P = Ac$ (question 52). Une suite
cohérente :
1. Réduction stéréosélective de l'alcyne en alcène $E$ : $Red$-Al (ou $LiAlH_{4}$), THF, $0$ řC. L'alcool
propargylique voisin dirige la réduction par coordination de l'aluminium et impose la géométrie
$E$ — c'est précisément pourquoi on ne le protège pas à cette étape. (Un hydrogénation sur
catalyseur de Lindlar donnerait l'alcène $Z$ : ce n'est pas ce qu'on veut.)
2. Oxydation ménagée de l'alcool allylique primaire en aldéhyde : $MnO_{2}$, $CH_{2}Cl_{2}$, $25$ řC — oxydant
sélectif des alcools allyliques et benzyliques, parfaitement neutre — ou DMP, $NaHCO_{3}$, $CH_{2}Cl_{2}$.
3. Homologation en ester $\alpha,\beta$-insaturé $E$ : aldolisation croisée dirigée avec l'énolate de l'acétate
d'éthyle ( $AcOEt$, LDA, THF, $-78$ řC), puis crotonisation (déshydratation) — voie strictement au
programme. La variante usuelle au laboratoire est l'oléfination de Horner–Wadsworth–Emmons
avec $(EtO)_{2}P(O)CH_{2}CO_{2}Et$ et une base douce, qui donne directement l'ester $E$, mais elle n'est
pas au programme et doit être signalée comme telle.
4. Déprotection de l'alcool secondaire : $K_{2}CO_{3}$, $MeOH$, $25$ řC — conditions basiques douces qui
coupent l'acétate sans toucher au TBS ni à l'acétonide. On la place en dernier pour que l'alcool
libéré ne perturbe ni la réduction ni l'oxydation précédentes.
$\square$

**Question 58**

**Rédaction.** Comparons **17** et **18** : l'alcool secondaire allylique de **17** a disparu, remplacé par une
double liaison $C=C$ qui prolonge le polyène. Il n'y a pas de carbonyle dans **17** à cet endroit : ce
n'est donc pas une oléfination de Wittig, mais une

déshydratation (élimination) de l'alcool allylique

très favorisée par la conjugaison étendue qu'elle crée.
Précautions dans le choix des conditions.
• Surtout pas d'acide fort ( $H_{2}SO_{4}$, APTS à chaud) : l'acétonide, qui est un acétal cyclique, et l'éther
de TBS y seraient tous deux détruits. C'est la contrainte dominante.

• Activer plutôt l'alcool, puis éliminer en milieu basique doux : $MsCl$ (ou $TsCl$), $Et_{3}N$, $CH_{2}Cl_{2}$, $-20$
řC, puis DBU — base encombrée non nucléophile — à température ambiante. Variante neutre :
réactif de Burgess ou sulfurane de Martin.
• Stéréosélectivité : la double liaison formée doit être $E$, comme les autres du polyène ; l'élimination
anti-périplanaire depuis le mésylate, sur un substrat allylique conformationnellement contraint, y
conduit.
• Ne pas isomériser le reste du polyène : opérer à température modérée et sans acide, sous
atmosphère inerte et à l'abri de la lumière.
$\square$

**Question 59**

**Rédaction.** Comparons **18** et le **fragment B** sur la figure 14 : la seule différence est le motif
$-CH(OTBS)-CH_{3}$, qui devient une méthylcétone $-C(= O)-CH_{3}$. Tout le reste est identique —
l'acétonide est conservé dans le fragment B, et il n'y a plus de PMB à ce stade (il a été ôté en
amont). Deux étapes suffisent donc :
1. Déprotection de l'éther silylé : TBAF, THF, $25$ řC. L'ion fluorure, très affin pour le silicium,
coupe la liaison $Si-O$ et libère l'alcool secondaire, sans toucher à l'acétonide, à l'ester éthylique
ni au polyène.
2. Oxydation ménagée de cet alcool secondaire en méthylcétone : DMP, $NaHCO_{3}$, $CH_{2}Cl_{2}$, $25$
řC — conditions neutres, déjà employées dans cette synthèse (figure 9), sans danger pour les
insaturations ni pour l'acétonide. L'oxydation de Swern conviendrait aussi.

$TBAF, THF DMP, NaHCO3$
**18** $---------\rightarrow$ alcool secondaire $-----------\rightarrow$ **fragment B**

Deux fautes à éviter, que la lecture attentive de la figure 14 écarte : ouvrir l'acétonide — le fragment
B le conserve — et déprotéger un PMB, qui n'est plus présent. $\square$
