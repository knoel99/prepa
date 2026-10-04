# Physique-chimie 1

Concours Centrale-Supélec — MP — 2026

4 heures. Calculatrice autorisée.

## Spectroscopie rovibrationnelle et laser

Ce sujet se décompose en trois parties relativement indépendantes :

- la première partie s'intéresse à la dynamique vibrationnelle, puis rovibrationnelle, de la molécule HCl, sondée à l'aide d'un rayonnement infrarouge. Cette partie comprend des aspects théoriques et expérimentaux en relation avec la spectroscopie rovibrationnelle ;
- les deuxième et troisième parties sont dédiées à l'étude de deux éléments clés dans la compréhension du fonctionnement du laser (dispositif d'amplification de la lumière par émission stimulée de radiation) : sa cavité et son milieu amplificateur (figure 1).

**Figure 1** — Schéma simplifié d'un milieu amplificateur à l'intérieur d'une cavité linéaire délimitée par deux miroirs $M_1$ et $M_2$.

Deux miroirs plans verticaux $M_1$ (à gauche) et $M_2$ (à droite), distants de $L$ (double flèche horizontale). Entre eux, un rectangle grisé légendé « milieu amplificateur ». À gauche du rectangle, le champ $\vec{E}$ est indiqué verticalement vers le haut. À droite, un repère : $\vec{u}_x$ horizontal vers la droite, $\vec{u}_y$ vertical vers le haut, $\vec{u}_z$ sortant (point au centre du trièdre).

Des données et un formulaire sont regroupés en fin d'énoncé.

Certaines questions, peu ou pas guidées, demandent de l'initiative de la part du candidat. Elles sont repérées par un soulignement de leur numéro. Il est alors demandé d'expliciter clairement la démarche, les choix et de les illustrer, le cas échéant, par un schéma. Le barème valorise la prise d'initiative et tient compte du temps nécessaire à la résolution de ces questions.

## Partie A – Spectroscopie rovibrationnelle

Le rayonnement infrarouge, produit par un laser ou une autre source comme une lampe, peut être utilisé pour sonder la matière à l'échelle atomique ou moléculaire et ceci à très haute résolution.

Dans cette partie, on s'intéresse à l'analyse de la structure microscopique de la molécule HCl par spectroscopie infrarouge rovibrationnelle : elle fait intervenir un mouvement combiné de vibration interne et de rotation globale de la molécule (rotation-vibration).

### I – Vibration de HCl

Cette sous-partie concerne uniquement l'étude théorique de la vibration interne de la molécule HCl.

HCl est une molécule diatomique constituée d'un atome d'hydrogène et d'un atome de chlore associés par une liaison covalente. La longueur de cette liaison est de l'ordre de $10^{-10}\,\mathrm{m}$, mais elle peut osciller au cours du temps : on parle de vibration moléculaire.

**Q1.** Écrire l'équation différentielle satisfaite par $x(t)$, position par rapport à l'équilibre, pour un oscillateur harmonique classique de pulsation propre $\omega_0$, puis rappeler l'expression générale de ses solutions.

On choisit la référence pour l'énergie potentielle de l'oscillateur harmonique classique à la position $x = 0$.

**Q2.** Préciser, avec justification, les valeurs minimales possibles des énergies cinétique, potentielle et mécanique moyennes dans le cas d'un oscillateur harmonique classique.

On adopte un modèle quantique unidimensionnel pour étudier la vibration d'élongation de la molécule HCl : un oscillateur harmonique quantique constitué d'une particule quantique non relativiste de masse $\mu$ astreinte à se déplacer le long de l'axe $(Ox)$ avec une énergie potentielle $E_{\mathrm{p}}(x) = \dfrac{1}{2}\,\mu\,\omega_0^{2}\,x^{2}$ où $\omega_0$ est une constante strictement positive. L'origine $O$ de l'axe est confondue avec la position d'équilibre de l'oscillateur.

On note respectivement $\Delta x$ et $\Delta p_x$ les écarts-types sur la position $x$ et la quantité de mouvement $p_x$ de la particule selon l'axe $(Ox)$.

**Q3.** Montrer que les énergies potentielle et cinétique moyennes, notées $\langle E_{\mathrm{p}}\rangle$ et $\langle E_{\mathrm{c}}\rangle$, peuvent s'écrire :

$$\langle E_{\mathrm{p}}\rangle = K_1\,\Delta x^{2} \qquad\text{et}\qquad \langle E_{\mathrm{c}}\rangle = K_2\,\Delta p_x^{2}$$

avec $K_1$ et $K_2$ deux constantes à expliciter en fonction des données du problème.

**Q4.** Montrer que l'inégalité spatiale d'Heisenberg impose à l'énergie mécanique moyenne de l'oscillateur harmonique quantique de ne pas être inférieure à une énergie particulière, notée $\langle E_{\mathrm{m}}\rangle_{\min}$, à expliciter en fonction de $h$ et $\omega_0$. Commenter le résultat relativement au cas de l'oscillateur harmonique classique précédent.

On suppose que l'amplitude $a_0$ des oscillations s'écrit comme d'une loi de puissance de la forme suivante : $a_0 = \hbar^{\alpha}\,\omega_0^{\beta}\,\mu^{\delta}$ avec $\alpha$, $\beta$ et $\delta$ des constantes réelles.

**Q5.** Déterminer les exposants $\alpha$, $\beta$ et $\delta$, puis évaluer un ordre de grandeur de $a_0$. On supposera que la masse $\mu$ est quasiment égale à celle de l'atome d'hydrogène et on prendra $\omega_0 \approx 10^{15}\,\mathrm{rad/s}$.

La détermination des énergies de vibration s'effectue en résolvant l'équation de Schrödinger indépendante du temps et en faisant le double changement de variables $u = x/a_0$ et $\varepsilon = E/(\hbar\omega_0)$ où $E$ est l'énergie de vibration de la molécule. On note $\Psi(x,t) = \varphi(u)\,\chi(t)$ la fonction d'onde de la particule de masse $\mu$.

**Q6.** Rappeler la forme de $\chi(t)$. Obtenir la relation vérifiée par $\varphi(u)$, sa dérivée seconde $\varphi''(u)$, $u$ et $\varepsilon$.

On cherche $\varphi(u)$ sous la forme $\varphi(u) = \mathcal{H}(u)\,e^{-\frac{u^{2}}{2}}$, avec $\mathcal{H}(u)$ un polynôme de degré $n$ :

$$\mathcal{H}(u) = c_n\,u^{n} + c_{n-1}\,u^{n-1} + \cdots + c_0\,.$$

**Q7.** Montrer que $\mathcal{H}$ vérifie l'équation différentielle :

$$\mathcal{H}''(u) - 2u\,\mathcal{H}'(u) + (2\varepsilon - 1)\,\mathcal{H}(u) = 0\,.$$

**Q8.** En raisonnant sur le monôme de degré $n$ de cette équation, montrer qu'il existe une relation simple entre $\varepsilon$ et $n$. En déduire l'expression des énergies de vibration de la molécule.

### II – Rovibration de HCl

La molécule HCl possède non seulement un degré de liberté en élongation, mais également deux degrés de liberté en rotation. Afin d'étudier cette rotation, on suppose que HCl est dans un état de vibration donné et que la vibration n'affecte pas la rotation de la molécule. Dans ce sens, on met de côté la vibration interne de la molécule que l'on assimile à un rotateur rigide dans lequel les deux atomes sont distants d'une longueur $d_0$ fixe. La résolution quantique d'un tel modèle indique que les énergies associées aux états de rotation sont données par la formule

$$E_J = B\,J\,(J+1)$$

avec $B = \dfrac{\hbar^{2}}{2\mu\,d_0^{2}}$ la constante rotationnelle et $J$ le nombre quantique de rotation ($J$ est un entier naturel).

**Q9.** Déterminer la différence d'énergie $\Delta E_J = E_{J+1} - E_J$ entre deux niveaux rotationnels voisins en fonction de $B$ et $J$.

La spectroscopie FTIR (transformée de Fourier dans l'infrarouge) utilise une source lumineuse infrarouge, typiquement une lampe à filament, qui émet dans le domaine infrarouge pour irradier des molécules. Une partie du rayonnement est absorbée par la molécule qui passe alors d'un niveau fondamental à un niveau plus excité (figure 2). Suite à cette absorption, la lumière est appauvrie en composantes spectrales. Cette lumière est analysée par transformée de Fourier pour produire un spectre de transmittance comme celui représenté à la figure 3.

Sur le spectre de la figure 3, les rayonnements absorbés correspondent à des transitions entre des niveaux rotationnels de l'état vibrationnel fondamental de HCl et des niveaux rotationnels de son premier état vibrationnel excité (figure 2).

**Figure 2** — Schéma énergétique de quelques niveaux rotationnels des deux premiers niveaux vibrationnels de HCl et quelques transitions rovibrationnelles entre eux (flèches rouges). L'axe vertical est coupé puisque la différence en énergie entre les niveaux vibrationnels est très supérieure à l'écart entre deux niveaux rotationnels consécutifs ($B \ll \hbar\omega_0$).

Axe vertical $E$, origine $0$ au niveau le plus bas, axe interrompu entre les deux familles de niveaux.

- $n = 1$, premier état vibrationnel excité : niveaux $J' = 3$, $J' = 2$, $J' = 1$, $J' = 0$.
- $n = 0$, état vibrationnel fondamental : niveaux $J'' = 3$, $J'' = 2$, $J'' = 1$, $J'' = 0$.

Flèches rouges verticales : de $J'' = 0$ vers $J' = 1$ ; de $J'' = 1$ vers $J' = 0$ et vers $J' = 2$ ; de $J'' = 2$ vers $J' = 1$ et vers $J' = 3$ ; de $J'' = 3$ vers $J' = 2$.

**Figure 3** — Spectre de transmittance de HCl produit par FTIR [1]. Les nombres d'onde de certaines transitions sont indiqués (le nombre d'onde, noté ici $\tilde{\nu}$, est l'inverse de la longueur d'onde). Leurs incertitudes-types associées sont de $1\,\mathrm{cm^{-1}}$. Aucune raie d'absorption n'est observée en dehors de l'intervalle de mesure présenté.

Axe vertical $T/\%$ : graduations $40$, $50$, $60$, $70$, $80$, $90$, $100$. Axe horizontal $\tilde{\nu}/\mathrm{cm^{-1}}$, de $3100$ à gauche vers $2600$ à droite : graduations $3100$, $3000$, $2900$, $2800$, $2700$, $2600$. Mention dans le cadre : $\Delta\tilde{\nu} = 1\,\mathrm{cm^{-1}}$.

Nombres d'onde indiqués sur les raies, de la gauche vers la droite : $3073$, $3059$, $3045$, $3030$, $3015$, $2998$, $2981$, $2963$, $2945$, $2926$, $2906$, $2865$, $2844$, $2822$, $2799$, $2776$, $2752$, $2728$, $2703$, $2678$, $2652$, $2626$. Chaque raie indiquée est dédoublée.

Les états rotationnels du niveau fondamental et du premier niveau excité sont respectivement identifiés par leurs nombres quantiques $J''$ et $J'$. On suppose qu'ils ont la même constante rotationnelle.

Des règles de sélection, issues d'un calcul quantique, indiquent que les seules transitions possibles sont pour

$$\Delta J = J' - J'' = +1 \quad\text{(branche R)} \qquad\text{ou}\qquad \Delta J = J' - J'' = -1 \quad\text{(branche P)}.$$

**Q10.** En s'appuyant sur la figure 3, identifier les intervalles en nombre d'onde qui correspondent aux branches R et P.

**Q11.** Identifier les valeurs des nombres quantiques $J''$ et $J'$ pour les transitions associées aux raies d'absorption à $2926\,\mathrm{cm^{-1}}$, $2906\,\mathrm{cm^{-1}}$, $2865\,\mathrm{cm^{-1}}$ et $2844\,\mathrm{cm^{-1}}$ sur la figure 3.

**Q12.** Expliquer pourquoi on n'observe pas de raie d'absorption en dehors de l'intervalle $[2600\,;\,3100]\,\mathrm{cm^{-1}}$.

<u>**Q13.**</u> Déduire, à partir de la figure 3, des valeurs expérimentales avec incertitudes-types pour la distance $d_0$ et de la pulsation propre $\omega_0$ de vibration de la molécule HCl.

On observe que les raies sur la figure 3 sont en fait dédoublées.

**Q14.** Proposer une explication de cette observation de raies doubles et non simples.

## Partie B – Cavité d'un laser

Cette partie s'intéresse au rôle d'une cavité laser linéaire de longueur $L$, délimitée par deux miroirs plans $M_1$ et $M_2$ supposés infinis et placés respectivement en $x = 0$ et $x = L$. On suppose dans cette partie que la cavité est totalement vide (figure 1, sans milieu amplificateur) et que les ondes électromagnétiques qui s'y propagent sont planes, progressives, harmoniques de pulsation $\omega$ et de vecteurs d'onde de norme $k$.

### I – Cavité sans pertes

On suppose pour commencer que les miroirs $M_1$ et $M_2$ sont des conducteurs parfaits d'épaisseur nulle.

**Q15.** Donner les équations de Maxwell dans le vide.

**Q16.** Montrer que, dans le vide, le champ électrique $\vec{E}$ obéit à une équation d'onde de d'Alembert dont on précisera la célérité.

Les champs électriques associés aux ondes progressives qui se propagent respectivement vers la droite et vers la gauche dans la cavité s'écrivent respectivement

$$\vec{E}_{+}(x,t) = \underline{E}_{0+}\,e^{j(\omega t - kx)}\,\vec{u}_y \qquad\text{et}\qquad \vec{E}_{-}(x,t) = \underline{E}_{0-}\,e^{j(\omega t + kx)}\,\vec{u}_y$$

en notation complexe ; les facteurs $\underline{E}_{0+}$ et $\underline{E}_{0-}$ sont appelés *amplitudes complexes* de ces deux ondes (*sous-entendu en champ électrique, comme dans toute la suite*).

On suppose par ailleurs que le champ électromagnétique est nul en dehors de la cavité.

**Q17.** Établir la relation de dispersion des ondes électromagnétiques dans le vide.

**Q18.** En exploitant les conditions aux limites imposées au champ électrique au niveau des miroirs $M_1$ ($x = 0$) et $M_2$ ($x = L$), déterminer deux relations entre $\underline{E}_{0+}$, $\underline{E}_{0-}$, $k$ et $L$. Les relations de passage du champ électrique sont rappelées dans le formulaire en fin d'énoncé.

Les rayonnements vérifiant les équations de Maxwell et les conditions aux limites précédentes constituent les modes de la cavité.

**Q19.** Montrer que les fréquences des modes de la cavité s'écrivent sous la forme $\nu_m = m \times \mathrm{FSR}_{\nu}$ où $m$ est un entier naturel non nul et $\mathrm{FSR}_{\nu} = \dfrac{c}{2L}$.

L'acronyme FSR, pour « *Free Spectral Range* » en anglais, est appelé « Intervalle Spectral Libre » en français ; la grandeur $\mathrm{FSR}_{\nu}$ est l'Intervalle Spectral Libre en fréquence de la cavité. L'entier $m$ est le « numéro de mode ».

### II – Cavité avec pertes

Le modèle de la sous-partie précédente ne permet pas d'obtenir un rayonnement sortant de la cavité. On le modifie en remplaçant le miroir $M_1$ par un miroir très partiellement transparent pour permettre à une partie du rayonnement de sortir effectivement de la cavité ; le miroir $M_2$ est inchangé (figure 4).

**Figure 4** — Schéma d'une cavité laser avec pertes. Les flèches sous les amplitudes complexes des champs électriques indiquent la direction et le sens de propagation des ondes associées.

Miroir $M_1$ en trait pointillé vertical, à gauche ; miroir $M_2$ en trait plein vertical, à droite. Distance $L$ entre les deux. À l'extérieur de $M_1$ : $\underline{E}_{\mathrm{p}}$ vers la droite et $\underline{E}_{\mathrm{r}}$ vers la gauche. Dans la cavité : $\underline{E}_{\mathrm{G}}$ vers la gauche et $\underline{E}_{\mathrm{D}}$ vers la droite. Repère : $\vec{u}_x$ vers la droite, $\vec{u}_y$ vers le haut, $\vec{u}_z$ sortant.

Le miroir $M_1$ est maintenant caractérisé par des coefficients de réflexion et de transmission en intensité $R$ et $T$ tels que $R = \dfrac{I_{\mathrm{r}}}{I_{\mathrm{i}}}$ et $T = \dfrac{I_{\mathrm{t}}}{I_{\mathrm{i}}}$, où $I_{\mathrm{i}}$, $I_{\mathrm{r}}$ et $I_{\mathrm{t}}$ sont respectivement les intensités des ondes incidente, réfléchie et transmise. On admet sans démonstration que $R + T = 1$.

Pour caractériser la réflexion et la transmission du miroir $M_1$, on peut aussi introduire les coefficients de réflexion et de transmission en amplitude relatifs à des ondes planes progressives harmoniques : $\underline{r} = \dfrac{\underline{E}_{\mathrm{r}}}{\underline{E}_{\mathrm{i}}}$ et $\underline{\tau} = \dfrac{\underline{E}_{\mathrm{t}}}{\underline{E}_{\mathrm{i}}}$, avec $\underline{E}_{\mathrm{i}}$, $\underline{E}_{\mathrm{r}}$ et $\underline{E}_{\mathrm{t}}$ les amplitudes complexes des ondes incidente, réfléchie et transmise au niveau du miroir $M_1$.

Le rayonnement d'amplitude complexe $\underline{E}_{\mathrm{i}}$ est issu d'un autre laser, appelé laser de pompe (le processus de pompage est explicité dans la dernière partie du sujet). Pour cette partie, il suffit de savoir que ce rayonnement est à l'origine de l'effet laser qui a lieu dans le milieu amplificateur.

On admet que $\underline{r}$ et $\underline{\tau}$ sont ici réels et tels que $\underline{r} = -\sqrt{R}$ et $\underline{\tau} = \sqrt{T}$. Ces coefficients ne dépendent pas du sens de traversée du miroir.

Les ondes électromagnétiques considérées sont supposées planes progressives harmoniques à l'intérieur et à l'extérieur de la cavité :

- dans la cavité, on note $\underline{E}_{\mathrm{D}}$ et $\underline{E}_{\mathrm{G}}$ les amplitudes complexes des ondes qui se propagent respectivement vers la droite et vers la gauche ;
- à l'extérieur de la cavité, on note $\underline{E}_{\mathrm{p}}$ et $\underline{E}_{\mathrm{r}}$ les amplitudes complexes respectives des ondes incidente et réfléchie sur le miroir $M_1$.

On a vu dans la sous-partie précédente sur la cavité sans pertes que seulement certains rayonnements (modes de la cavité) peuvent s'y propager. Il s'agit à présent de déterminer s'il en est de même pour une cavité avec pertes.

Afin d'y parvenir, on va comparer l'intensité lumineuse $I_{\mathrm{D}}$ se propageant vers la droite dans la cavité à l'intensité lumineuse $I_{\mathrm{p}}$ du laser de pompe. L'idée est que plus le rapport $\dfrac{I_{\mathrm{D}}}{I_{\mathrm{p}}}$ est grand, meilleure est la pénétration du laser pompe dans la cavité, ce qui permet d'optimiser l'effet laser une fois que l'on introduit le milieu amplificateur à l'intérieur de la cavité (voir partie C).

**Q20.** Proposer une interprétation physique pour la relation $R + T = 1$.

On peut montrer que le champ électrique $\underline{E}_{\mathrm{D}}$ s'écrit :

$$\underline{E}_{\mathrm{D}} = \underline{\tau}\,\underline{E}_{\mathrm{p}} + \underline{r}\,\underline{E}_{\mathrm{G}}\,.$$

**Q21.** Expliquer l'origine physique de cette relation.

**Q22.** Exprimer $\underline{E}_{\mathrm{G}}$ en fonction de $\underline{E}_{\mathrm{D}}$, $k$ et $L$.

**Q23.** En déduire une expression du rapport $\dfrac{\underline{E}_{\mathrm{D}}}{\underline{E}_{\mathrm{p}}}$ en fonction de $R$, $k$ et $L$.

**Q24.** Montrer que le rapport des intensités pour les ondes correspondantes en indicage s'écrit alors :

$$\frac{I_{\mathrm{D}}}{I_{\mathrm{p}}} = \frac{g}{1 + \dfrac{4\sqrt{R}}{(1-\sqrt{R})^{2}}\sin^{2} kL}$$

avec $g$ une constante à exprimer en fonction de $R$.

On considère pour la suite que $R = 96{,}0\,\%$ (cas à fort coefficient de réflexion en intensité avec $R \gg T$).

**Q25.** Montrer que le rapport $\dfrac{I_{\mathrm{D}}}{I_{\mathrm{p}}}$ est toujours quasiment nul, sauf pour certaines valeurs de $k$ à expliciter.

**Q26.** Représenter graphiquement $\dfrac{I_{\mathrm{D}}}{I_{\mathrm{p}}}$ en fonction du produit $kL$.

**Q27.** Identifier alors les modes de la cavité et les fréquences correspondantes, c'est-à-dire celles qui maximisent le rapport $\dfrac{I_{\mathrm{D}}}{I_{\mathrm{p}}}$. En déduire l'Intervalle Spectral Libre en fréquence $\mathrm{FSR}'_{\nu}$ de cette cavité avec pertes en identifiant les modes de la cavité. Comparer au cas sans pertes (question **Q19**).

Les modes de la cavité avec pertes apparaissent comme des pics de résonance. On note $\Delta\nu_{\mathrm{c}}$ la largeur totale à mi-hauteur d'un pic de résonance de la cavité que l'on suppose négligeable devant l'Intervalle Spectral Libre. On définit la finesse $\mathcal{F}$ de la cavité par la relation $\mathcal{F} = \dfrac{\mathrm{FSR}'_{\nu}}{\Delta\nu_{\mathrm{c}}}$.

**Q28.** Déterminer $\mathcal{F}$ en fonction de $R$. Faire l'application numérique.

**Q29.** Préciser un avantage à avoir un laser possédant une très grande finesse vis-à-vis des applications en interférométrie.

## Partie C – Milieu amplificateur d'un laser

### I – Évolution de populations

On peut modéliser l'ensemble des processus d'interaction lumière-matière qui se déroulent dans le milieu amplificateur de la cavité laser (figure 1) par un réseau de réactions photochimiques d'ordre 1 (figure 5).

**Figure 5** — Gauche : Diagramme des états d'énergie de l'espèce $M$ présente dans le milieu amplificateur et transitions possibles. Droite : réseau de « réactions chimiques d'ordre 1 » modélisant les processus d'interaction dans le milieu amplificateur avec mention des « constantes de vitesse » $A$, $\beta$, $\Gamma$ et $k_{\mathrm{nr}}$ associées.

Gauche. Axe $E$ vertical. Trois niveaux : $E_3$ associé à $M^{**}$, $E_2$ associé à $M^{*}$, $E_1$ associé à $M$. Flèche en pointillés, légende « non radiatif », du niveau $E_3$ vers le niveau $E_2$. Processus indiqués verticalement : « pompage », « émission spontanée », « absorption », « émission stimulée ».

Droite. $M$ relié à $M^{*}$ par « absorption $(\beta)$ » et « émission stimulée $(\beta)$ ». $M^{**}$ relié à $M^{*}$ par une flèche en pointillés « non radiatif $(k_{\mathrm{nr}})$ ». Flèche courbe supérieure « pompage $(\Gamma)$ » aboutissant à $M^{**}$. Flèche courbe inférieure « émission spontanée $(A)$ » de $M^{*}$ vers $M$.

On suppose le milieu amplificateur constitué d'une espèce chimique notée $M$ dans son niveau fondamental d'énergie $E_1$. Cette espèce peut également se trouver dans un état excité, noté $M^{*}$ d'énergie $E_2$, ou même doublement excité, noté $M^{**}$ d'énergie $E_3$.

On note $n_1$, $n_2$ et $n_3$ les concentrations de l'espèce $M$ respectivement dans les états fondamental, simplement excité et doublement excité ; ces concentrations sont appelées « populations » des différents états.

Les différents processus d'interaction ayant lieu dans le milieu amplificateur sont les suivants (figure 5) :

1. *Pompage* : des espèces sont amenées de l'état fondamental dans l'état doublement excité ($M \to M^{**}$) par une source d'énergie extérieure (lumineuse, électrique, chimique, etc.). On modélise ce processus par une réaction chimique d'ordre 1 de vitesse $v_{\mathrm{pomp}}$ et de constante de vitesse $\Gamma$.
2. *Désexcitation non radiative* : les espèces doublement excitées accèdent à l'état simplement excité ($M^{**} \to M^{*}$) par un processus non radiatif (sans émission de photon), typiquement grâce à des collisions. Ce processus, très rapide, est modélisé par une réaction chimique d'ordre 1 de vitesse $v_{\mathrm{nr}}$ de constante de vitesse $k_{\mathrm{nr}}$.
3. *Absorption* : les espèces dans l'état fondamental gagnent le premier état excité ($M \to M^{*}$) en absorbant un photon d'énergie $\hbar\omega = E_2 - E_1$. L'absorption est modélisée par une réaction chimique d'ordre 1 de vitesse $v_{\mathrm{abs}}$ et de constante de vitesse $\beta$.
4. *Émission stimulée* : les espèces simplement excitées regagnent l'état fondamental ($M^{*} \to M$) par une émission stimulée de photon. Lorsqu'un photon incident d'énergie $\hbar\omega = E_2 - E_1$ passe dans le milieu amplificateur (ce qui arrive souvent puisque la lumière fait un grand nombre d'allers-retours dans la cavité), la désexcitation ($M^{*} \to M$) émet un photon cohérent, c'est-à-dire ayant les mêmes caractéristiques (direction, énergie, phase…) que le photon incident. Ce processus explique comment le faisceau laser est amplifié tout en restant cohérent après avoir subi de nombreux passages. On le modélise par une réaction chimique d'ordre 1 de vitesse $v_{\mathrm{stim}}$ et de constante de vitesse $\beta$, identique à celle d'absorption.
5. *Émission spontanée* : les espèces simplement excitées regagnent l'état fondamental ($M^{*} \to M$) par une émission spontanée de photon d'énergie $\hbar\omega = E_2 - E_1$. Cette émission est aléatoire et isotrope et entre en compétition avec l'émission stimulée car les photons émis sont non cohérents avec ceux du faisceau laser. On modélise ce processus par une réaction chimique d'ordre 1 de vitesse $v_{\mathrm{spont}}$ et de constante de vitesse $A$.

**Q30.** Exprimer les lois de vitesse relatives aux diverses « réactions chimiques » (i.e. les processus d'interaction modélisés ci-dessus) ayant lieu dans le milieu amplificateur.

**Q31.** Proposer une justification de la relation suivante :

$$\frac{\mathrm{d}n_1}{\mathrm{d}t} = -\Gamma\,n_1 + A\,n_2 + \beta\,n_2 - \beta\,n_1\,.$$

**Q32.** Obtenir des relations similaires pour $\dfrac{\mathrm{d}n_2}{\mathrm{d}t}$ et $\dfrac{\mathrm{d}n_3}{\mathrm{d}t}$ en fonction des populations $n_1$, $n_2$ et $n_3$ et faisant intervenir les constantes de vitesse $A$, $\beta$, $\Gamma$ et $k_{\mathrm{nr}}$.

**Q33.** Vérifier que $n_1 + n_2 + n_3$ est une constante. Interpréter ce résultat.

On note $\Delta n = n_2 - n_1$. On suppose désormais, et jusqu'à la fin de cette sous-partie, que le laser fonctionne en régime stationnaire.

**Q34.** Exprimer $\Delta n$ en fonction de $n_3$ et des constantes de vitesse.

On parle d'inversion de population lorsque $\Delta n > 0$.

**Q35.** Écrire la condition requise sur les constantes de vitesse pour avoir une inversion de population. En donner une interprétation physique.

### II – Bilan de puissance électromagnétique dans le milieu amplificateur

On s'intéresse à une approche énergétique simplifiée dans le milieu amplificateur.

Il s'avère que la constante de vitesse $\beta$ introduite dans le modèle précédent peut être décrite par une loi de proportionnalité avec la densité volumique d'énergie électromagnétique $u_{\mathrm{ém}}(x,t)$ de l'onde : on note $\beta = b\,u_{\mathrm{ém}}(x,t)$ où $b$ est une constante.

On suppose que le milieu amplificateur est traversé par une onde électromagnétique plane harmonique, polarisée rectilignement selon $\vec{u}_y$ et se propageant à la célérité $c$ selon $+\vec{u}_x$. De plus, la seule composante du vecteur de Poynting instantané, notée $\Pi(x,t)$ et selon $\vec{u}_x$, vérifie $\Pi(x,t) = c\,u_{\mathrm{ém}}(x,t)$.

On se propose de faire un bilan d'énergie électromagnétique sur un système de section $S$ compris entre les abscisses $x$ et $x + \mathrm{d}x$ dans le milieu amplificateur. On rappelle que l'énergie d'un photon de pulsation $\omega$ s'écrit $\hbar\omega$.

**Q36.** Préciser si tous les processus décrits dans la sous-partie précédente contribuent au bilan. Identifier ceux qui résultent respectivement en un gain ou une perte d'énergie pour l'onde laser.

**Q37.** Montrer alors que le bilan d'énergie conduit à la relation

$$\frac{\partial\Pi(x,t)}{\partial x} + \frac{1}{c}\frac{\partial\Pi(x,t)}{\partial t} = \gamma(\omega)\,\Pi(x,t) - p(\omega)$$

où $\gamma(\omega)$ et $p(\omega)$ sont à expliciter en fonction de $A$, $b$, $n_1$, $n_2$, $c$ et $\hbar\omega$.

On considère la condition $p(\omega) \ll \gamma(\omega)\,\Pi(x,t)$ réalisée.

**Q38.** Commenter cette condition au regard de la nature de la lumière que l'on souhaite obtenir avec un laser.

On se place à présent en régime stationnaire.

**Q39.** Déterminer la solution $\Pi(x)$ de l'équation différentielle vérifiée par la composante du vecteur de Poynting en posant $\Pi_0 = \Pi(x = 0)$.

**Q40.** Interpréter physiquement le terme $\gamma(\omega)$ et discuter son signe en fonction de celui de $\Delta n$. Faire le lien avec la condition donnée à la question **Q35**.

### III – Considérations expérimentales pour un laser à colorant compact

Cette sous-partie concerne un type de laser appelé laser à colorant. Dans un tel laser, le milieu amplificateur est un colorant qui présente des bandes d'absorption dans son spectre d'absorption : elles s'interprètent en s'appuyant sur un schéma analogue à celui de la figure 5 dans lequel chaque niveau est plutôt un grand nombre de niveaux très proches ; cette complexification provient de la structure vibrationnelle des niveaux d'énergie des grosses molécules de colorant.

Lahoz *et al.* [2] ont enregistré un spectre d'émission laser (figure 6) issu d'un laser à colorant très particulier car très compact : sa cavité optique est linéaire de longueur $L$ infra-millimétrique et est totalement remplie d'un colorant qui est une solution d'éthanol contenant du « Bleu de Nil A ». Cette solution a une bande d'absorption entre $550$ et $620\,\mathrm{nm}$ environ et un indice optique pratiquement égal à celui du solvant éthanol pur à $20\,^{\circ}\mathrm{C}$ : $n = 1{,}3587$.

**Figure 6** — Spectre d'émission laser expérimental de Lahoz *et al.* [2] en longueur d'onde. L'intensité est en unité arbitraire. Les différents modes du rayonnement sont précisés par les numéros de mode portés au-dessus des pics correspondants. L'insert représente l'Intervalle Spectral Libre en longueur d'onde ($\mathrm{FSR}_{\lambda}$) en fonction du numéro de mode.

Axe vertical : Intensity (a. u.). Axe horizontal : Wavelength (nm), graduations $685$, $690$, $695$, $700$, $705$, $710$.

Numéros de mode portés au-dessus des pics, de la gauche vers la droite : $664$, $663$, $662$, $661$, $660$, $659$, $658$, $657$, $656$, $655$, $654$, $653$, $652$, $651$, $650$, $649$.

Insert. Axe vertical FSR (nm), graduations $1{.}00$, $1{.}04$, $1{.}08$, $1{.}12$. Axe horizontal Mode number, graduations $648$, $652$, $656$, $660$. Points rouges munis de barres d'erreur verticales.

**Q41.** Justifier le terme « Bleu » présent dans le nom du colorant. Préciser la couleur de l'émission laser.

L'article de Lahoz *et al.* définit un Intervalle Spectral Libre *exprimé en longueur d'onde*, noté $\mathrm{FSR}_{\lambda}$, et donne la relation

$$\mathrm{FSR}_{\lambda} = \frac{\lambda^{2}}{2nL}\,.$$

**Q42.** En raisonnant par analogie avec l'Intervalle Spectral Libre en fréquence $\mathrm{FSR}_{\nu}$ introduit à la question **Q19**, justifier la formule proposée par l'article.

**Q43.** Estimer la longueur de cavité $L$.

La largeur des pics de la figure 6 est d'environ $\Delta\lambda_{\mathrm{c}} = 0{,}1\,\mathrm{nm}$. La finesse est toujours définie par rapport à la fréquence, de façon analogue au texte du paragraphe qui précède la question **Q28** : $\mathcal{F} = \dfrac{\mathrm{FSR}_{\nu}}{\Delta\nu_{\mathrm{c}}}$.

**Q44.** Montrer que la finesse peut également s'écrire :

$$\mathcal{F} = \frac{\mathrm{FSR}_{\lambda}}{\Delta\lambda_{\mathrm{c}}}\,.$$

En déduire, un ordre de grandeur de la finesse de la cavité utilisée dans l'article de Lahoz *et al.*

Le titre de l'article fait référence à une sonde chimique et de température (« *temperature and chemical sensor* »).

**Q45.** Préciser le paramètre de l'expérience qui est sensible à la température et à la composition chimique.

Un laser à colorant plus traditionnel en laboratoire que celui de Lahoz *et al.* comporte une cavité dont la longueur est de l'ordre du mètre.

<u>**Q46.**</u> Représenter, justifications à l'appui, l'allure d'un spectre d'émission laser pour un tel laser à colorant traditionnel en supposant les autres paramètres du système (miroirs, colorant, etc.) inchangés. Commenter.

## Données et formulaire

### Notations

$j$ représente l'unité imaginaire telle que $j^{2} = -1$.

On note $\vec{u}_x$, $\vec{u}_y$ et $\vec{u}_z$ les vecteurs unitaires pour une base cartésienne (système de coordonnées $x$, $y$ et $z$).

### Données numériques

Constante de Planck : $h = 6{,}626 \times 10^{-34}\,\mathrm{J \cdot s}$.

Constante de Planck réduite : $\hbar = \dfrac{h}{2\pi}$.

Célérité de la lumière dans le vide : $c = 2{,}998 \times 10^{8}\,\mathrm{m \cdot s^{-1}}$.

### « Conversion » de $\mathrm{cm^{-1}}$ à $\mathrm{J}$

Il est d'usage en spectroscopie d'utiliser le $\mathrm{cm^{-1}}$ comme unité d'énergie. En réalité, l'unité fait référence au nombre d'onde $\sigma$ associé au rayonnement, mais qui est lié à l'énergie $E$ des photons du rayonnement en question par la formule $E = hc\sigma$ (combinaison de la formule $\nu = c\sigma$ de la fréquence du rayonnement et de la formule de Planck $E = h\nu$). On en déduit que $1\,\mathrm{cm^{-1}}$ correspond à $100\,hc \approx 1{,}9863 \times 10^{-23}\,\mathrm{J}$.

### Quelques propriétés atomiques

| Élément | Masse | Abondance naturelle |
| --- | --- | --- |
| ${}^{1}\mathrm{H}$ | $m_{\mathrm{H}} \approx 1{,}66 \times 10^{-27}\,\mathrm{kg}$ | $99{,}985\,\%$ |
| ${}^{35}\mathrm{Cl}$ | $m_{^{35}\mathrm{Cl}} \approx 35\,m_{\mathrm{H}}$ | $76\,\%$ |
| ${}^{37}\mathrm{Cl}$ | $m_{^{37}\mathrm{Cl}} \approx 37\,m_{\mathrm{H}}$ | $24\,\%$ |

### Formulaire

- Pour un champ vectoriel $\vec{v}$ :

$$\overrightarrow{\mathrm{rot}}\left(\overrightarrow{\mathrm{rot}}\,\vec{v}\right) = \overrightarrow{\mathrm{grad}}\left(\mathrm{div}\,\vec{v}\right) - \Delta\vec{v}\,.$$

- Relation de passage pour le champ électrique entre un milieu 1 et un milieu 2 :

$$\vec{E}(M_2,t) - \vec{E}(M_1,t) = \frac{\sigma(M,t)}{\varepsilon_0}\,\vec{n}_{12}\,.$$

Le point $M_1$ (respectivement $M_2$) est dans le milieu 1 (respectivement 2) et est infiniment proche du point $M$ sur l'interface de séparation des milieux ; $\sigma(M,t)$ est la densité surfacique de charge en ce point et le vecteur $\vec{n}_{12}$ est unitaire et normal à l'interface au même point (orienté du milieu 1 vers le milieu 2).

## Références

[1] *Duke, chem.libretexts.org.* URL : `https://chem.libretexts.org/Courses/Duke_University/CHEM_310L%3A_Physical_Chemistry_I_Laboratory/CHEM310L_-_Physical_Chemistry_I_Lab_Manual/09%3A_Under_Construction/9.11%3A_Rotation-Vibration_Spectrum_of_HCl_AND_DCl_-_Vibrational_Spectrum_of_SO2/9.11.04%3A_Part_I_-_FTIR_spectrum_of_a_mixture_of_HCl_and_DCl_gas.`

[2] F. LAHOZ et al. « Portable IR dye laser optofluidic microresonator as a temperature and chemical sensor ». In : *Opt. Express* 24.13 (juin 2016), p. 14383-14392. DOI : 10.1364/OE.24.014383. URL : `https://opg.optica.org/oe/abstract.cfm?URI=oe-24-13-14383.`

Fin
