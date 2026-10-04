SESSION 2026

CONCOURS COMMUN INP

PSI2PC

# ÉPREUVE SPÉCIFIQUE - FILIÈRE PSI

## PHYSIQUE - CHIMIE

Durée : 4 heures

N.B. : le candidat attachera la plus grande importance à la clarté, à la précision et à la concision de la rédaction. Si un candidat est amené à repérer ce qui peut lui sembler être une erreur d'énoncé, il le signalera sur sa copie et devra poursuivre sa composition en expliquant les raisons des initiatives qu'il a été amené à prendre.

**RAPPEL DES CONSIGNES**

- Utiliser uniquement un stylo noir ou bleu foncé non effaçable pour la rédaction de votre composition ; d'autres couleurs, excepté le vert, bleu clair ou turquoise, peuvent être utilisées, mais exclusivement pour les schémas et la mise en évidence des résultats.
- Ne pas utiliser de correcteur.
- Écrire le mot FIN à la fin de votre composition.

**Les calculatrices sont interdites.**

Le sujet est composé de quatre parties indépendantes.

Des données se trouvent en fin de sujet, page 11.

# Semi-conducteurs et convertisseurs de puissance

## Partie I - Dopage des semi-conducteurs

Dans l'industrie des semi-conducteurs, les phénomènes de diffusion sont souvent utilisés pour la fabrication des composants afin de modifier les propriétés électriques d'un substrat.

On s'intéresse ici à la diffusion d'atomes de phosphore dans un substrat de silicium (**figure 1**).

**Figure 1** — Substrat de silicium.

Figure. Barreau parallélépipédique. Origine $O$ à l'extrémité gauche. Axe $x$ horizontal dirigé vers la droite.

On suppose que la diffusion a uniquement lieu suivant la direction $(Ox)$. On note $C(x,t)$ la concentration atomique en phosphore au point $M$ d'abscisse $x$, à l'instant $t$.

À l'instant initial, les atomes de phosphore, supposés ponctuels, se situent tous sur le plan $x = 0$.

Ainsi :

- à l'instant $t = 0$, la concentration en atomes de phosphore est nulle en tout point $M$ d'abscisse $x \neq 0$ ;
- à l'instant $t = 0$, on définit dans le plan $x = 0$ la densité surfacique $\sigma$ d'atomes de phosphore.

Il n'y a ni apparition, ni disparition des atomes de phosphore au sein du substrat de silicium.

**Q1.** En notant $D$ le coefficient de diffusivité, rappeler simplement la loi de Fick qui lie le vecteur courant de diffusion de particules : $\vec{j}(x,t) = j(x,t)\vec{e}_{x}$ et la concentration $C(x,t)$. Préciser les unités des grandeurs qui interviennent.

**Q2.** Établir par une loi de conservation, sur un système que vous préciserez, une relation aux dérivées partielles entre $j(x,t)$ et $C(x,t)$.

**Q3.** En déduire l'équation de diffusion vérifiée par la concentration $C(x,t)$.

**Q4.** Par une analyse dimensionnelle, relier de façon qualitative la longueur caractéristique $L_{c}$ du phénomène de diffusion à sa durée $\tau_{c}$. On admettra que les coefficients adimensionnés sont de l'ordre de l'unité.

On admet que $C(x,t) = \dfrac{\alpha}{\sqrt{t}}\exp\left(-\dfrac{x^{2}}{4Dt}\right)$.

**Q5.** En remarquant que pour $t > 0$, les atomes de phosphore qui se trouvaient à l'instant $t = 0$ en $x = 0$ ont tous diffusés dans le substrat, déterminer l'expression de $\alpha$ en fonction de $\sigma$ et de $D$.

On définit la profondeur de diffusion $p$ à l'instant $t$ par :

$$C(p,t) = \dfrac{1}{e}\cdot C(0,t).$$

**Q6.** Exprimer $p$ en fonction de $D$ et de $t$. Ce résultat est-il cohérent avec la relation qualitative, trouvée à la question **Q4** ?

**Figure 2** — Concentration en atome de phosphore en fonction de $x$.

Figure. Axe des abscisses : « abscisse $x$ (en micromètre) », graduations $0$, $2$, $4$, $6$, $8$, $10$. Axe des ordonnées : « concentration atomique (en atome par micromètre-cube) », graduations $0$, $50$, $100$, $150$, $200$, $250$, $300$. Trois courbes notées **a**, **b** et **c**.

La **figure 2** représente l'évolution de $C(x,t)$ en fonction de $x$ pour trois instants précis : $t = 1\,\mathrm{h}$, $t = 2\,\mathrm{h}$ et $t = 5\,\mathrm{h}$.

**Q7.** Identifier sur la **figure 2** chacune des courbes correspondant à $C(x,t = 1\,\mathrm{h})$, $C(x,t = 2\,\mathrm{h})$ et $C(x,t = 5\,\mathrm{h})$.

**Q8.** Évaluer numériquement le coefficient de diffusivité $D$ à l'aide de la **figure 2**, en utilisant la courbe **c** dont l'origine est à $C(x = 0, t\ \text{fixé}) \approx 270\ \mu\cdot\mathrm{m}^{-3}$.

## Partie II - Forme stable du silicium dans la nature

**Q9.** À quelle période (ou ligne) et à quelle famille (ou colonne) de la classification périodique des éléments appartient le silicium ?

On considère la réaction chimique suivante :

$$\mathrm{Si_{(s)} + O_{2(g)} = SiO_{2(s)}} \tag{1}$$

**Q10.** Calculer l'enthalpie standard $\Delta_{\mathrm{r}}H_{1}^{\circ}$ de la réaction (1). Conclure quant au caractère endothermique ou exothermique de cette réaction.

**Q11.** Calculer l'entropie standard $\Delta_{\mathrm{r}}S_{1}^{\circ}$ de la réaction (1). Son signe était-il prévisible ?

**Q12.** À la température $T = 298\,\mathrm{K}$ et sous une pression $P = P_{\mathrm{atm}} = 10^{5}\,\mathrm{Pa}$, la réaction (1) est-elle négligeable, quantitative ou partielle ? Quelle opération d'électrométallurgie doit-on effectuer pour obtenir du silicium libre $\mathrm{Si_{(s)}}$, utilisé pour l'élaboration de semi-conducteurs ?

## Partie III - Circuit RLC et hacheurs parallèles

### III.1 - Circuit RLC

On considère le circuit électrique représenté sur la **figure 3**, où $L$ est une bobine assimilable à une inductance pure, $C$ un condensateur de capacité $C$ et $R$ un conducteur ohmique de résistance $R$. $U_{\mathrm{e}}$ est la tension d'entrée et $U_{\mathrm{s}}$ est la tension de sortie.

**Figure 3** — Circuit $RLC$.

Figure. La tension $U_{\mathrm{e}}$ alimente une bobine $L$ en série. En aval, un condensateur $C$ et un conducteur ohmique $R$ sont en parallèle. La tension $U_{\mathrm{s}}$ est celle aux bornes de l'ensemble parallèle.

**Q13.** Établir l'équation différentielle reliant les deux tensions $U_{\mathrm{s}}$ et $U_{\mathrm{e}}$. La mettre sous la forme canonique suivante :

$$\dfrac{\mathrm{d}^{2}U_{\mathrm{s}}}{\mathrm{d}t^{2}} + \dfrac{\omega_{0}}{Q}\dfrac{\mathrm{d}U_{\mathrm{s}}}{\mathrm{d}t} + \omega_{0}^{2}U_{\mathrm{s}} = \omega_{0}^{2}U_{\mathrm{e}}$$

en explicitant les expressions du facteur de qualité $Q$ et de la pulsation propre $\omega_{0}$ en fonction de $R$, $L$ et de $C$.

On donne sur les **figures 4a**, **4b** et **4c** les réponses à un échelon unitaire de tension de trois circuits RLC identiques au circuit de la **figure 3**, ayant une même pulsation $\omega_{0}$ mais avec trois facteurs de qualité différents :

$$Q = 0{,}2\ ;\ Q = 0{,}5\ ;\ Q = 3.$$

**Figure 4a** — Réponse indicielle **a**.

Figure. Axe des abscisses : « Temps en s », graduations $0{,}00$, $0{,}01$, $0{,}02$, $0{,}03$, $0{,}04$, $0{,}05$. Axe des ordonnées : « Tension de sortie $U_{\mathrm{s}}$ en V », graduations $0{,}0$, $0{,}2$, $0{,}4$, $0{,}6$, $0{,}8$, $1{,}0$.

**Figure 4b** — Réponse indicielle **b**.

Figure. Mêmes axes que la **figure 4a**. Graduations en ordonnée de $0{,}0$ à $1{,}6$, de $0{,}2$ en $0{,}2$.

**Figure 4c** — Réponse indicielle **c**.

Figure. Mêmes axes et mêmes graduations que la **figure 4a**.

**Q14.** Attribuer à chacune des réponses indicielles **a**, **b** et **c** le facteur de qualité correspondant. La justification attendue pourra être phrasée et/ou analytique.

La **figure 5** donne la réponse à une tension d'entrée sinusoïdale d'amplitude maximale de 1 Volt d'un circuit RLC identique au circuit de la **figure 3**, caractérisé par son facteur de qualité $Q$ et sa pulsation propre $\omega_{0}$.

**Figure 5** — Tensions d'entrée et de sortie en régime sinusoïdal forcé.

Figure. Axe des abscisses : « Temps en s », graduations $0{,}000$, $0{,}005$, $0{,}010$, $0{,}015$, $0{,}020$, $0{,}025$, $0{,}030$. Axe des ordonnées : « Tensions $U_{\mathrm{e}}$ et $U_{\mathrm{s}}$ en V », graduations de $-3$ à $3$. Deux courbes repérées par les cartouches $U_{\mathrm{e}}(t)$ et $U_{\mathrm{s}}(t)$.

**Q15.** Dans cette question, il est demandé de faire preuve d'autonomie. Toute démarche même partielle de résolution sera prise en compte.

Déterminer numériquement les valeurs du facteur de qualité $Q$ et de la pulsation propre $\omega_{0}$ du circuit utilisé lors de cet essai en régime sinusoïdal forcé.

### III.2 - Conception d'un hacheur simple

À partir d'une batterie assimilable à une source de tension parfaite $U = 12\,\mathrm{V}$, on cherche à alimenter un composant, représenté **figure 6** par la résistance $R$, sous une tension $e(t)$ de valeur moyenne $E = 30\,\mathrm{V}$ et parcouru par un courant $i_{R}(t)$ de valeur moyenne $I_{R} = 5\,\mathrm{A}$.

Pour ce faire, on propose d'utiliser un hacheur simple (**figure 6**) de rapport cyclique $\alpha$ et de période $T = 50\,\mu\mathrm{s}$. Les interrupteurs électroniques $K_{1}$ et $K_{2}$ sont supposés idéaux.

**Figure 6** — Hacheur simple.

Figure. Source de tension $U$. Courant $i_{1}(t)$ dans la bobine $L$. Interrupteurs $K_{1}$ et $K_{2}$. Courant $i_{C}(t)$ vers le condensateur $C$. Courant $i_{R}(t)$ dans le conducteur ohmique $R$. Tension de sortie $e(t)$.

$K_{1}$ est fermé sur l'intervalle de temps $[0,\alpha T]$ et est ouvert sur l'intervalle de temps $[\alpha T, T]$.

On pose $\tau = RC \gg T$.

On impose de plus les deux contraintes suivantes :

- on note respectivement $I_{1\,\mathrm{max}}$ et $I_{1\,\mathrm{min}}$ les valeurs maximale et minimale de l'intensité du courant $i_{1}(t)$ sur une période de hachage. L'intensité du courant d'entrée a pour valeur moyenne $I_{1}$ et l'ondulation du courant d'entrée, $\Delta I_{1} = I_{1\,\mathrm{max}} - I_{1\,\mathrm{min}}$, ne doit pas dépasser $10\ \%$ de la valeur moyenne $I_{1}$ ;
- on note respectivement $E_{\mathrm{max}}$ et $E_{\mathrm{min}}$ les valeurs maximale et minimale de la tension $e(t)$ sur une période de hachage. La tension $e(t)$ a pour valeur moyenne $E$ et son ondulation, définie par $\Delta E = E_{\mathrm{max}} - E_{\mathrm{min}}$, ne doit pas dépasser la valeur $\Delta E_{\mathrm{max}} = 100\,\mathrm{mV}$.

**Q16.** Préciser au regard des règles d'interconnexions entre les sources et des contraintes imposées dans notre application, la (les) fonctionnalité(s) qu'assure l'inductance pure $L$.

**Q17.** Quel est le rôle du condensateur de capacité $C$ ?

On s'intéresse dans un premier temps à la contrainte liée à l'ondulation de l'intensité du courant $i_{1}(t)$. On considère alors la tension $e(t)$ comme constante et égale à $E$.

**Q18.** Écrire les deux équations différentielles vérifiées par l'intensité du courant $i_{1}$ dans chacun des deux intervalles de temps $[0,\alpha T]$ et $[\alpha T, T]$.

**Q19.** Déterminer la relation qui lie $U$, $E$ et $\alpha$, puis la valeur numérique de $\alpha$.

**Q20.** Représenter graphiquement l'allure de l'intensité du courant $i_{1}(t)$ en fonction de $t$.

**Q21.** À l'aide de considérations énergétiques, exprimer, en fonction de $I_{R}$ et de $\alpha$, la valeur moyenne $I_{1}$ de l'intensité du courant $i_{1}(t)$.

**Q22.** Déterminer en fonction de $U$, $\alpha$, $T$, et de $I_{R}$, l'expression et la valeur numérique minimale de l'inductance $L_{\mathrm{min}}$ à utiliser pour respecter la condition sur le taux d'ondulation de l'intensité du courant $i_{1}(t)$.

On s'intéresse dans un second temps à la contrainte liée à l'ondulation de la tension $e(t)$ qui n'est plus considérée comme constante.

**Q23.** Déterminer l'équation différentielle vérifiée par la tension $u_{c}(t)$ aux bornes du condensateur lorsque $K_{1}$ est fermé.

En déduire, sur l'intervalle de temps $[0,\alpha T]$, l'expression de la tension $u_{c}(t)$ en fonction de $E_{\mathrm{max}}$ et de $\tau$.

**Q24.** Déterminer, en faisant les approximations qui s'imposent, l'expression littérale de la capacité minimale $C_{\mathrm{min}}$ à utiliser, en fonction de $E$, $\alpha$, $T$, $R$ et de $\Delta E_{\mathrm{max}}$.

## Partie IV - Blindage électromagnétique

Du fait de leur fonctionnement par commutation, les convertisseurs d'électronique de puissance sont à l'origine de perturbations électromagnétiques. Nous nous proposons ici d'étudier comment une plaque conductrice peut écranter ces perturbations.

### IV.1 - Modélisation

On suppose qu'un champ électromagnétique, de fréquence inférieure à $10\,\mathrm{GHz}$, excite en surface un conducteur ohmique, semi-infini, qui occupe le demi-espace des $z > 0$ (**figure 7**). Ce conducteur, assimilable d'un point de vue diélectrique et magnétique au vide, est électriquement neutre.

Au niveau de l'interface, en $z = 0$, le champ électromagnétique est décrit par son champ électrique : $\vec{E} = E_{0}\cos(\omega t)\vec{e}_{x}$ auquel on associe la représentation complexe : $\underline{\vec{E}} = E_{0}\mathrm{e}^{j\omega t}\vec{e}_{x}$.

**Figure 7** — Conducteur semi-infini.

Figure. Repère : axe $y$ vertical vers le haut, axe $x$ en perspective, axe $z$ horizontal vers la droite. Annotation : « milieu conducteur $z > 0$ ».

### IV.2 - Expressions des champs dans le conducteur

On s'intéresse au phénomène de diffusion du champ électromagnétique dans le conducteur ohmique.

Dans le conducteur ohmique, on décrit l'onde électromagnétique par les expressions complexes suivantes :

$$
\begin{cases}
\underline{\vec{E}} = E_{0}\mathrm{e}^{j(\omega t - \underline{k}z)}\vec{e}_{x} \\
\underline{\vec{j}} = j_{0}\mathrm{e}^{j(\omega t - \underline{k}z)}\vec{e}_{x} \\
\underline{\vec{B}} = \underline{B}_{0}\mathrm{e}^{j(\omega t - \underline{k}z)}\vec{e}_{y}
\end{cases}
$$

où $\underline{k}$ et $\underline{B}_{0}$ sont à valeurs complexes.

**Q25.** Écrire les équations de Maxwell dans le conducteur ohmique ainsi que la loi d'ohm locale.

**Q26.** Après avoir justifié que le courant de déplacement est négligeable devant le courant de conduction, simplifier l'équation de Maxwell-Ampère.

**Q27.** Montrer que le champ électrique vérifie l'équation d'onde de la forme : $\Delta\vec{X} - \alpha\dfrac{\partial\vec{X}}{\partial t} = \vec{0}$. Préciser l'expression de $\alpha$ en fonction de $\gamma$ et de $\mu_{0}$.

**Q28.** Quelle est l'unité de $\alpha$ dans le Système International (S.I.) ? De quel type d'équation s'agit-il ? Préciser un autre domaine de la physique dans lequel on rencontre cette catégorie d'équations.

**Q29.** Déterminer la relation de dispersion qui lie $\underline{k}$ et $\omega$. Le conducteur ohmique est-il un milieu dispersif ou non ?

On pose $\delta = \sqrt{\dfrac{2}{\mu_{0}\gamma\omega}}$.

**Q30.** Déterminer, en fonction de $E_{0}$, $\delta$ et de $\gamma$, les expressions complexes du champ électrique $\underline{\vec{E}}$ et de la densité de courant électrique $\underline{\vec{j}}$ à l'intérieur du conducteur ohmique.

On admet l'expression complexe du champ magnétique : $\underline{\vec{B}} = \dfrac{\sqrt{2}E_{0}}{\delta\omega}\mathrm{e}^{j\left(\omega t - \underline{k}z + \dfrac{\pi}{4}\right)}\vec{e}_{y}$.

**Q31.** Donner le nom et l'unité de $\delta$. Que peut-on dire des champs $\vec{E}$ et $\vec{B}$ pour $z \gg \delta$ ?

### IV.3 - Considérations physiques sur l'écrantage

**Q32.** Pour écranter les perturbations électromagnétiques, on dépose une couche métallique sur une plaque non conductrice. Cet écrantage est-il plus efficace pour des ondes électromagnétiques basse ou haute fréquence ?

Déterminer numériquement l'ordre de grandeur de l'épaisseur du dépôt métallique nécessaire pour écranter efficacement une onde électromagnétique de fréquence $f = 1\,\mathrm{MHz}$.

**Q33.** Préciser simplement quel phénomène physique est à l'origine de l'atténuation des ondes électromagnétiques dans les conducteurs ohmiques ?

On propose ici de valider la réponse à la question précédente, par une étude quantitative. On reprend le modèle du milieu conducteur semi-infini pour $z > 0$.

On raisonne sur une portion parallélépipédique de ce milieu semi-infini de section droite $S$ (**figure 8**).

**Figure 8** — Conducteur semi-infini.

Figure. Barreau parallélépipédique. Origine $O$. Axe $z$ horizontal dirigé vers la droite. La face de droite est notée $S$.

**Q34.** Déterminer en fonction de $E_{0}$, $\mu_{0}$, $\gamma$, $\omega$ et de $S$ la puissance moyenne qui entre dans le conducteur à travers la section $S$ située en $z = 0^{+}$.

**Q35.** On considère une tranche de conducteur située entre $z$ et $z + \mathrm{d}z$. Déterminer en fonction de $\gamma$, $\delta$, $S$ et de $E_{0}$ la puissance moyenne dissipée dans cette tranche de conducteur.

**Q36.** En déduire, en fonction de $E_{0}$, $\mu_{0}$, $\gamma$, $\omega$ et de $S$ la puissance moyenne dissipée dans le conducteur semi-infini de section $S$. Conclure.

## Données

### Données mathématiques et numériques

$$\int_{0}^{+\infty}\mathrm{e}^{-u^{2}}\,\mathrm{d}u = \dfrac{\sqrt{\pi}}{2}$$

$$e \approx 2{,}7$$

$$\ln(e) = 1$$

$$182 \times 298 = 54\,236$$

### Données chimiques

Numéro atomique du silicium : $Z = 14$

Enthalpies standards de formation à $298\,\mathrm{K}$ :

$$\Delta_{\mathrm{f}}H^{\circ}(\mathrm{Si_{(s)}}) = 0\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_{\mathrm{f}}H^{\circ}(\mathrm{O_{2(g)}}) = 0\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_{\mathrm{f}}H^{\circ}(\mathrm{SiO_{2(s)}}) = -877{,}4\ \mathrm{kJ\cdot mol^{-1}}$$

Entropies standards à $298\,\mathrm{K}$ :

$$S^{\circ}(\mathrm{Si_{(s)}}) = 18{,}8\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$$

$$S^{\circ}(\mathrm{O_{2(g)}}) = 205{,}0\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$$

$$S^{\circ}(\mathrm{SiO_{2(s)}}) = 41{,}8\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$$

Composition de l'atmosphère : $20\ \%$ de $\mathrm{O_{2}}$ et $80\ \%$ de $\mathrm{N_{2}}$.

### Grandeurs électromagnétiques

Perméabilité magnétique du vide :

$$\mu_{0} = 4\pi.10^{-7}\ \mathrm{H\cdot m^{-1}}.$$

Permittivité électrique du vide :

$$\varepsilon_{0} = 8{,}85.10^{-12}\ \mathrm{F\cdot m^{-1}}.$$

### Opérateurs vectoriels

$$\overline{\mathrm{rot}}\left(\overline{\mathrm{rot}}(\vec{A})\right) = \overline{\mathrm{grad}}\left(\mathrm{div}(\vec{A})\right) - \Delta\vec{A}$$

Avec

$$\vec{A} = A_{x}(x,y,z)\vec{e}_{x} + A_{y}(x,y,z)\vec{e}_{y} + A_{z}(x,y,z)\vec{e}_{z}$$

$$\Delta\vec{A} = \Delta A_{x}\vec{e}_{x} + \Delta A_{y}\vec{e}_{y} + \Delta A_{z}\vec{e}_{z}$$

$$\Delta U(x,y,z) = \dfrac{\partial^{2}U}{\partial x^{2}} + \dfrac{\partial^{2}U}{\partial y^{2}} + \dfrac{\partial^{2}U}{\partial z^{2}}$$

### Résistivités électriques

| Métal | Résistivité à $300\,\mathrm{K}$ |
| --- | --- |
| Argent | $16.10^{-9}\ \Omega\cdot\mathrm{m}$ |
| Cuivre | $17.10^{-9}\ \Omega\cdot\mathrm{m}$ |
| Or | $22.10^{-9}\ \Omega\cdot\mathrm{m}$ |
| Aluminium | $28.10^{-9}\ \Omega\cdot\mathrm{m}$ |
| Zinc | $61.10^{-9}\ \Omega\cdot\mathrm{m}$ |

### Célérité de la lumière

$$c = 3.10^{8}\ \mathrm{m\cdot s^{-1}}$$

### Formules trigonométriques

$$\cos a\cos b = \dfrac{1}{2}\left(\cos(a - b) + \cos(a + b)\right)$$

$$\sin a\cos b = \dfrac{1}{2}\left(\sin(a - b) + \sin(a + b)\right)$$

**FIN**
