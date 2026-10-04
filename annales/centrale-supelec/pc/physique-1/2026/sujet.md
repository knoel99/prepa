# Physique 1

Concours Centrale-Supélec — PC — 2026

4 heures. Calculatrice autorisée.

## Autour des gouttes et des bulles

Le problème propose d'analyser trois phénomènes physiques autour des gouttes et des bulles. La première partie concerne le mécanisme d'évaporation d'une goutte d'eau. La deuxième partie traite de la technique d'enduction centrifuge qui permet de réaliser des films minces d'épaisseur contrôlée sur des substrats. Enfin, la troisième partie propose d'analyser une technique optique de suivi temporel de l'épaisseur d'une bulle. Ces 3 parties sont totalement indépendantes.

Certaines questions, peu ou pas guidées, demandent de l'initiative de la part du candidat. Elles sont repérées par un soulignement de leur numéro. Il est alors demandé d'expliciter clairement la démarche, les choix et de les illustrer, le cas échéant, par un schéma. Le barème valorise la prise d'initiative et tient compte du temps nécessaire à la résolution de ces questions.

Un formulaire, des données numériques ainsi que les définitions de quelques fonctions Python sont regroupés en fin d'énoncé.

## Partie A – Évaporation d'une goutte d'eau

On envisage une goutte d'eau de masse volumique $\rho_{\mathrm{eau}}$, placée dans une atmosphère humide. La pesanteur n'est ici pas prise en compte donc la goutte est sphérique, de rayon initial $r_{g0} = 1\,\mathrm{mm}$. L'eau de la goutte s'évapore progressivement ce qui fait varier dans le temps le rayon $r_g(t)$ de la goutte. On suppose que les molécules d'eau dans l'air sont transportées loin de la goutte par un mécanisme de diffusion, et on note $D$ le coefficient de diffusion de l'eau dans l'air. L'air, de masse molaire $M_{\mathrm{air}}$, et la vapeur d'eau, de masse molaire $M_{\mathrm{eau}}$, suivent la loi des gaz parfaits et on note $R$ la constante des gaz parfaits.

À la surface de la goutte, l'eau liquide de la goutte est à l'équilibre avec la vapeur d'eau qui l'entoure. Loin de la goutte, la température de l'air ambiant vaut $T_{\infty} = 20\,^{\circ}\mathrm{C}$ et la pression partielle en eau est égale à $p_{\infty}(T_{\infty})$. On définit l'humidité relative $\mathcal{R}_H$ par le rapport de la pression partielle en eau $p_{\infty}(T_{\infty})$ sur la pression de vapeur saturante $p_{\mathrm{sat}}(T_{\infty})$ loin de la goutte, à la température $T_{\infty}$ :

$$\mathcal{R}_H = \frac{p_{\infty}(T_{\infty})}{p_{\mathrm{sat}}(T_{\infty})} \leqslant 1 \tag{1}$$

### I – Évolution du rayon d'une goutte sphérique

On suppose dans cette partie que la transformation de la goutte se fait de façon isotherme : la température $T_g$ de la goutte reste égale à la température $T_{\infty}$ de l'air ambiant, homogène : $T_g = T_{\infty} = T = 293{,}15\,\mathrm{K}$.

**Figure 1** — Évaporation d'une goutte d'eau sphérique.

Goutte circulaire de centre $O$, légendée « eau » et $T_g$. Le rayon est noté $r_g(t)$. Un point extérieur, à la distance $r$ du centre, est légendé $c(r,t)$. À droite : « Air humide », $p_{\infty}$, $T_{\infty}$.

**Q1.** Rappeler la définition de la pression de vapeur saturante. Préciser sa variation avec la température.

**Q2.** Justifier que le flux diffusif des molécules d'eau est à symétrie sphérique et que la concentration en masse de vapeur d'eau dans l'air $c(\vec{r}, t)$ ne dépend que du rayon $r$ et du temps $t$.

**Q3.** Énoncer la loi de Fick reliant la concentration en masse de vapeur d'eau $c(r, t)$ et le vecteur densité de courant diffusif de masse $\vec{j}_m$. Citer les unités de chaque grandeur.

**Q4.** Établir une relation entre la concentration $c(r, t)$ et la pression partielle en vapeur d'eau $p(r, t)$. Préciser alors les conditions aux limites vérifiées par $c(r, t)$ en fonction notamment des pressions $p_{\mathrm{sat}}$ et $p_{\infty}$.

On se place dans l'approximation des régimes quasi-stationnaires, c'est-à-dire que la source du phénomène diffusif évolue de façon beaucoup plus lente que la durée d'établissement d'un régime stationnaire de la grandeur qui diffuse. On admet que, dans cette approximation, $\vec{j}_m$ est à flux conservatif en l'absence de création ou de disparition de molécules d'eau.

**Q5.** Donner un critère quantitatif qui permettrait de confirmer la validité de cette approximation. *Nous vérifierons le respect de ce critère à la question Q9.*

**Q6.** Dans le cadre de l'approximation des régimes quasi-stationnaires, montrer que le flux de masse d'eau $\phi_m$ sortant de la goutte a pour expression :

$$\phi_m = 4\pi r_g \frac{M_{\mathrm{eau}} D p_{\mathrm{sat}}(T)}{RT}\,(1 - \mathcal{R}_H) \tag{2}$$

**Q7.** Exprimer de deux manières la variation de masse de la goutte d'eau entre les instants $t$ et $t + \mathrm{d}t$. En déduire l'équation d'évolution du rayon $r_g(t)$ de la goutte :

$$r_g(t)\,\frac{\mathrm{d}r_g(t)}{\mathrm{d}t} = -\frac{M_{\mathrm{eau}} D p_{\mathrm{sat}}(T)}{\rho_{\mathrm{eau}} RT}\,(1 - \mathcal{R}_H) \tag{3}$$

**Q8.** Déterminer la loi d'évolution du rayon de la goutte $r_g(t)$. Faire apparaître le temps $t_0$ d'évaporation de la goutte.

**Q9.** *Application numérique :* La goutte a initialement un rayon $r_{g0} = 1\,\mathrm{mm}$. Calculer sa durée de vie $t_0$ dans le cas d'une atmosphère sèche ($\mathcal{R}_H = 0$). Discuter alors de la validité de l'approximation des régimes quasi-stationnaires utilisée dans cette partie.

### II – Température de la goutte

#### II.1 – Mise en équation

L'évaporation de la goutte d'eau est un changement d'état liquide-gaz, ce qui conduit à une modification de la température $T_g$ de la goutte par rapport à la température $T_{\infty}$ de l'air loin de la goutte. On suppose que les transferts thermiques entre l'air ambiant et la goutte sont purement diffusifs et suivent la loi de Fourier, avec $\lambda_{\mathrm{air}}$ la conductivité thermique de l'air. On se place toujours en régime quasi-stationnaire.

**Q10.** Montrer qu'on peut supposer la température dans la goutte uniforme.

**Q11.** L'évaporation est-elle une transformation exothermique ou endothermique ? La température de la goutte est-elle plus grande ou plus petite que $T_{\infty}$ ?

**Q12.** Montrer que le flux thermique reçu par la goutte s'écrit $\phi_{\mathrm{th},d} = (T_{\infty} - T_g)/R_{\mathrm{th},d}$. On exprimera $R_{\mathrm{th},d}$ en fonction de la conductivité thermique $\lambda_{\mathrm{air}}$ de l'atmosphère et du rayon $r_g$ de la goutte. Préciser l'unité dans le Système International de $R_{\mathrm{th},d}$.

**Q13.** Dans la situation où la température de la goutte est différente de la température ambiante $T_{\infty}$, l'expression du flux de masse (2) établi à la question Q6 est légèrement modifiée :

$$\phi_m = 4\pi r_g \frac{D}{R}\left(\frac{p_{\mathrm{sat}}(T_g)}{T_g} - \frac{p_{\infty}(T_{\infty})}{T_{\infty}}\right) \tag{4}$$

À partir d'un bilan d'énergie appliqué à la goutte, démontrer la relation suivante :

$$T_{\infty} - T_g = \frac{\Delta h_{\mathrm{vap}} M_{\mathrm{eau}} D p_{\mathrm{sat}}(T_{\infty})}{\lambda_{\mathrm{air}} R T_{\infty}}\left(\frac{p_{\mathrm{sat}}(T_g)}{T_g}\,\frac{T_{\infty}}{p_{\mathrm{sat}}(T_{\infty})} - \mathcal{R}_H\right) \tag{5}$$

où $\Delta h_{\mathrm{vap}}$ est l'enthalpie massique de vaporisation de l'eau, $M_{\mathrm{eau}}$ la masse molaire de l'eau, $D$ le coefficient de diffusion moléculaire de l'eau dans l'air, $\lambda_{\mathrm{air}}$ la conductivité thermique de l'air, $\mathcal{R}_H = p_{\infty}(T_{\infty})/p_{\mathrm{sat}}(T_{\infty})$ l'humidité relative et $R$ la constante des gaz parfaits.

#### II.2 – Résolution numérique

Pour déterminer la température de la goutte, il faut pouvoir résoudre l'équation (5), ce qui nécessite de connaître le lien explicite entre la pression de vapeur saturante de l'eau et la température. La relation de Clausius-Clapeyron fournit, en supposant l'enthalpie massique de vaporisation $\Delta h_{\mathrm{vap}}$ indépendante de la température, une relation entre les pressions de vapeur saturante à deux températures différentes :

$$\frac{p_{\mathrm{sat}}(T_g)}{p_{\mathrm{sat}}(T_{\infty})} = \exp\left[\frac{\Delta h_{\mathrm{vap}} M_{\mathrm{eau}}}{R}\left(\frac{1}{T_{\infty}} - \frac{1}{T_g}\right)\right] \tag{6}$$

Afin de résoudre l'équation (5) et obtenir la température $T_g$ de la goutte, on écrit le programme Python présenté en figure 2. Celui-ci utilise la fonction `bisect` de la bibliothèque `scipy.optimize`.

**Figure 2** — Programme.

```text
 1 import numpy as np
 2 from scipy.optimize import bisect
 3
 4 # Constantes :
 5 R = 8.314 # constante des gaz parfaits (en J/K/mol)
 6 D = 2.4e-5 # coefficient de diffusion moléculaire (en m**2/s)
 7 Lambda = 2.6e-2 # coefficient de diffusion thermique (en W/m/K)
 8 Dhv = 2.4e6 # enthalpie massique de vaporisation (en J/kg)
 9 M = 18e-3 # masse molaire de l'eau (en kg/mol)
10 Ps = 2.34e3 # pression de vapeur saturante loin de la goutte (en Pa)
11 Tinf = 273+20 # température loin de la goutte (en K)
12 RH = 0.0 # taux d'humidité (compris entre 0 et 1)
13 # Deux constantes intermédiaires :
14 C1 = Dhv*D*M*Ps/(Lambda*R*Tinf)
15 C2 = Dhv*M/R
16
17 # à compléter :
18 def f(x) :
19
20     return
21 a = # borne inférieure à compléter
22 b = # borne supérieure à compléter
23
24 tolerance = 1e-2
25 racine = bisect(f, a, b, xtol=tolerance)
26 print("Tg = ", racine, "K")
```

**Q14.** Compléter la fonction `f(x)` et proposer des valeurs pour les bornes de l'intervalle dans lequel on recherche la racine de `f(x)`.

Le programme fournit : $\mathrm{Tg} = 277.74403381347656\,\mathrm{K}$, ce qui donne un écart de température de $15\,^{\circ}\mathrm{C}$ entre la goutte et l'air ambiant loin de la goutte.

#### II.3 – Résolution approchée

Une résolution analytique peut être menée en modélisant de façon affine la relation entre la concentration en masse de vapeur saturante et la température :

$$c_{\mathrm{sat}}(T) = c_{\mathrm{sat}}(T_{\infty})\bigl[1 - \alpha(T_{\infty} - T)\bigr] \tag{7}$$

où $\alpha$ est une constante.

**Q15.** Déterminer l'expression de $\alpha$ en fonction de $p_{\mathrm{sat}}(T_{\infty})$, $p_{\mathrm{sat}}(T_{\mathrm{fus}})$, $T_{\infty}$ et $T_{\mathrm{fus}}$ la température de fusion de l'eau à la pression atmosphérique. Faire l'application numérique.

**Q16.** Montrer alors que l'écart de température de la goutte par rapport à l'atmosphère loin de la goutte est égal à :

$$T_{\infty} - T_g = \frac{K}{1 + K\alpha}\,(1 - \mathcal{R}_H) \tag{8}$$

avec $K$ une constante à déterminer en fonction des données de l'énoncé.

**Q17.** En déduire une valeur numérique de l'écart $T_{\infty} - T_g$ pour une atmosphère sèche ($\mathcal{R}_H = 0$). Commenter.

<u>**Q18.**</u> En prenant en compte la différence de température de la goutte avec l'air au loin, déterminer la nouvelle valeur du temps d'évaporation $t'_0$ de la goutte et comparer à la valeur de $t_0$ trouvée à la question Q9.

### III – Effets radiatifs

Nous avons jusqu'ici négligé les transferts thermiques par rayonnement mais la différence de température entre la goutte et l'atmosphère entraîne un flux thermique radiatif reçu par la goutte donné par la loi de Stefan : $\varphi_{\mathrm{th,rad}} = \sigma\,(T_{\infty}^{4} - T_g^{4})\,S_{\mathrm{goutte}}$ où $\sigma$ est la constante de Stefan, $\varepsilon = 0{,}96$ est l'émissivité de l'eau et $S_{\mathrm{goutte}}$ est la surface de la goutte.

**Q19.** Sachant que $\lvert T_{\infty} - T_g\rvert/T_{\infty} \ll 1$, montrer qu'on peut écrire le flux thermique radiatif sous la forme : $\varphi_{\mathrm{th,rad}} = (T_{\infty} - T_g)/R_{\mathrm{rad}}$ où $R_{\mathrm{rad}}$ est la résistance radiative qu'on exprimera en fonction de $\sigma$, $\varepsilon$, $T_{\infty}$ et $r_g$ le rayon de la goutte.

**Q20.** Établir une condition sur le rayon de la goutte pour que le flux thermique diffusif $\phi_{\mathrm{th},d}$, calculé à la question Q12, soit prédominant par rapport au flux thermique radiatif $\varphi_{\mathrm{th,rad}}$.

### IV – Application : mesure du taux d'humidité

La mesure et le contrôle de l'humidité de l'air présentent un enjeu important en météorologie, en santé publique ou dans la conservation des œuvres d'art. Le psychromètre (*psuchron* signifiant froid en grec) est un appareil développé à la fin du 18$^{\mathrm{e}}$ siècle pour mesurer le taux d'humidité à partir de la différence de température issue de la vaporisation d'une goutte.

Deux thermomètres sont placés côte à côte et plongés dans un courant d'air contrôlé de vitesse $U$. Le premier thermomètre, dit thermomètre humide, a son capteur recouvert de coton humide et mesure la température $T_{\mathrm{hum}}$ de l'eau qui s'évapore. Le second thermomètre, dit thermomètre sec, sert simplement à mesurer la température ambiante $T_{\mathrm{sec}}$.

**Figure 3** — Psychromètre.

Deux thermomètres verticaux. À gauche, légende « thermomètre sec », réservoir noir $T_{\mathrm{sec}}$. À droite, légende « thermomètre humide », réservoir $T_{\mathrm{hum}}$ relié par un trait vertical à un trait horizontal (mèche). Deux flèches rouges horizontales vers la droite, repérées $\vec{U}$.

L'équation psychrométrique relie la différence des pressions partielles en vapeur d'eau dans l'air $\Delta p = p_{\infty}(T_{\infty}) - p_{\mathrm{sat}}(T_g)$ et la différence des températures $\Delta T = T_{\infty} - T_g$ :

$$\Delta p = -\mathcal{A}\,p_{\mathrm{atm}}\,\Delta T \tag{9}$$

avec $\mathcal{A}$ le coefficient psychrométrique et $p_{\mathrm{atm}}$ la pression atmosphérique.

**Q21.** Exprimer l'humidité relative $\mathcal{R}_H = p_{\infty}(T_{\infty})/p_{\mathrm{sat}}(T_{\infty})$ en fonction de $p_{\mathrm{sat}}(T_{\infty})$, $p_{\mathrm{sat}}(T_g)$, $\mathcal{A}$, $p_{\mathrm{atm}}$ et $\Delta T$.

On peut alors déterminer l'humidité relative à partir de la mesure de la température des deux thermomètres à condition de connaître le coefficient psychrométrique $\mathcal{A}$, les pressions de vapeur saturante étant déterminées par une loi empirique analogue à celle de Clausius-Clapeyron (6).

Pour prendre en compte la ventilation, le flux massique d'évaporation $\phi_{\mathrm{vent}}$ s'écrit :

$$\phi_{\mathrm{vent}} = f_{\mathrm{ev}}\,\phi_m \tag{10}$$

où $\phi_m$ est le flux massique purement diffusif (équation (2)) et $f_{\mathrm{ev}} > 1$ est le coefficient de ventilation (ou nombre de Sherwood), croissant avec la vitesse $U$ de l'écoulement de l'air autour de la goutte.

De manière analogue, le flux thermique convectif $\phi_{\mathrm{th,conv}}$ reçu par la goutte s'écrit

$$\phi_{\mathrm{th,conv}} = f_{\mathrm{h}}\,\phi_{\mathrm{th},d} \tag{11}$$

avec $\phi_{\mathrm{th},d}$ le flux thermique purement diffusif (question **Q12**) et $f_{\mathrm{h}} > 1$ le coefficient thermique de ventilation.

Dans la suite, on considérera que les deux coefficients de ventilation sont égaux : $f_{\mathrm{ev}} = f_{\mathrm{h}}$.

<u>**Q22.**</u> À l'aide des résultats précédents, établir une expression du coefficient psychrométrique $\mathcal{A}$. On introduira la température moyenne $\overline{T}$.

## Partie B – Spin coating

Pour déposer des films minces sur un substrat solide, la technique d'enduction centrifuge (*spin coating* en anglais) est souvent employée car elle permet de contrôler précisément l'épaisseur du film et d'obtenir des couches minces allant d'une dizaine de nanomètres à plusieurs micromètres d'épaisseur.

Le fonctionnement de la machine de spin coating est illustré sur la figure 4. La solution à étaler est déposée sur le substrat, une plaque de silicium par exemple, elle-même maintenue sur un support via un effet ventouse créé par une pompe à vide (étape 1). Le support est fixé à une tournette qui est mise en rotation autour d'un axe vertical suivant une séquence pré-réglée : accélération angulaire du substrat (étape 2) pour atteindre une vitesse angulaire de consigne $\omega$, provoquant l'étalement rapide de la goutte et son amincissement (étape 3). La tournette décélère ensuite après une durée de régime stationnaire choisie, et s'arrête. Le solvant de la solution s'évapore finalement, ce qui amincit davantage le film déposé sur le substrat (étape 4).

**Figure 4** — Étapes de la procédure d'enduction centrifuge.

Quatre schémas côte à côte, numérotés (1), (2), (3) et (4).

- (1) : légendes « solution », « substrat », « support », « vide ». La solution repose sur le substrat, maintenu sur le support.
- (2) : axe $z$ vertical vers le haut, $\omega \neq 0$.
- (3) : axe $z$, $\omega = \mathrm{C^{te}}$.
- (4) : film aminci, flèches d'évaporation au-dessus du substrat.

On cherche dans cette partie à décrire le processus d'étalement de la goutte liquide sur le substrat pendant la phase de rotation stationnaire, et à déterminer une loi d'évolution de la hauteur de la couche liquide ainsi que celle du rayon de la goutte.

Pour toutes les applications numériques de cette partie, on s'appuiera sur les données d'une expérience de macro-photolithographie dans le domaine des semi-conducteurs. La goutte est composée d'un liquide organique de masse volumique $\mu = 1{,}06\,\mathrm{g\cdot cm^{-3}}$ et de viscosité dynamique $\eta = 3{,}6 \times 10^{-2}\,\mathrm{Pa\cdot s}$. Le support tourne, en régime stationnaire, à la vitesse angulaire $\omega = 2000$ tours par minute pendant une durée $T = 30\,\mathrm{s}$.

### I – Équation de Stokes

Initialement, la goutte liquide est déposée au centre du substrat, de rayon $R_{\max} = 10\,\mathrm{cm}$. La goutte possède une symétrie de révolution autour de l'axe de rotation du plateau $(Oz)$. Sa hauteur initiale au centre est notée $h(r = 0, t = 0) = h_0 = 0{,}5\,\mathrm{mm}$ et son rayon initial est $R_0 = 5\,\mathrm{mm}$. On suppose la goutte initialement très aplatie : $h_0 \ll R_0$ et on admet que l'interface entre la goutte et l'air reste de pente très faible. À la date $t = 0$, le plateau est mis en rotation uniforme autour de l'axe $(Oz)$ à une vitesse angulaire $\omega$.

**Figure 5** — Goutte liquide sur le substrat.

Deux schémas.

- À gauche : axe $z$ vers le haut et rotation $\omega$, axe $y$ vers le bas. Profil de goutte de hauteur $h_0$ au centre $O$, de rayon $R_0$ selon $x$.
- À droite : mêmes axes. Profil $h(r,t)$, vitesse $\vec{v}$ horizontale, abscisse $r$ depuis $O$ jusqu'au bord sur l'axe $x$.

L'écoulement de la goutte est étudié dans le référentiel lié au plateau tournant. On paramètre le problème en coordonnées cylindriques en définissant le champ des vitesses dans la goutte sous la forme $\vec{v}(\vec{r}, t) = v_r(r, \theta, z, t)\,\vec{e}_r + v_{\theta}(r, \theta, z, t)\,\vec{e}_{\theta} + v_z(r, \theta, z, t)\,\vec{e}_z$.

**Q23.** Interpréter chacun des termes présents dans l'équation de Navier-Stokes, rappelée en annexe à la fin de l'énoncé. On précisera les différentes forces volumiques $\vec{f}_{\mathrm{vol}}$ à considérer dans le référentiel lié au plateau tournant.

**Q24.** Montrer par une analyse en ordre de grandeur et une application numérique que le terme centrifuge est prépondérant par rapport au terme de Coriolis.

**Q25.** Justifier alors que la vitesse ne possède pas de composante orthoradiale : $v_{\theta} = 0$ et que la norme de la vitesse ne dépend pas de $\theta$.

**Q26.** En exploitant l'incompressibilité de l'écoulement, montrer que celui-ci est principalement radial : $\vec{v}(\vec{r}, t) \simeq v_r(r, z, t)\,\vec{e}_r$.

**Q27.** Comparer par ordre de grandeur chacun des termes diffusifs présents dans $(\Delta\vec{v})\cdot\vec{e}_r$. Montrer que l'un d'entre eux est dominant.

**Q28.** Rappeler la définition du nombre de Reynolds. L'évaluer numériquement et en déduire une simplification dans l'équation de Navier-Stokes.

**Q29.** Justifier que l'écoulement est quasi-stationnaire.

Étant donné la petitesse de la goutte, on pourra supposer que la pression y est uniforme. De plus, les effets de la pesanteur seront négligés dans la suite de cette Partie B.

**Q30.** En déduire l'équation différentielle suivante vérifiée par $v_r$ :

$$\frac{\partial^{2} v_r}{\partial z^{2}} = -\frac{\mu\omega^{2} r}{\eta} \tag{12}$$

**Q31.** Préciser la condition à la limite en $z = 0$. Justifier que la condition en $z = h(r, t)$ est $\displaystyle\left(\frac{\partial v_r}{\partial z}\right)_{z = h} = 0$.

**Q32.** Exprimer le champ de vitesse $v_r$.

**Q33.** En déduire le débit volumique $Q(r, t)$ sortant d'un cylindre de rayon $r$ et de hauteur $h(r, t)$ :

$$Q(r, t) = \frac{2\pi\mu\omega^{2} r^{2}}{3\eta}\,h(r, t)^{3} \tag{13}$$

### II – Bilan de masse

On définit un système ouvert représenté sur la figure 6, composé du liquide compris entre la surface du cylindre de rayon $r$ et de hauteur $h(r, t)$ et la surface du cylindre de rayon $r + \mathrm{d}r$ et de hauteur $h(r + \mathrm{d}r, t)$.

**Figure 6** — Bilan de masse. Vue de dessus et vue de profil.

- Vue de dessus : couronne entre les rayons $r$ et $r + \mathrm{d}r$, centre $O$, axe $z$ sortant.
- Vue de profil : axe $z$ et rotation $\omega$. Hauteurs $h(r, t)$ et $h(r + \mathrm{d}r, t)$. Axe horizontal : $O$, $r$, $r + \mathrm{d}r$.

**Q34.** Exprimer la variation $\mathrm{d}^{2}m(r, t)$ de la masse du système ouvert entre les instants $t$ et $t + \mathrm{d}t$.

**Q35.** Exprimer la quantité de masse $\delta m_e(r, t)$ entrant par la surface en $r$ ainsi que la quantité de masse $\delta m_s(r + \mathrm{d}r, t)$ entrant par la surface en $r + \mathrm{d}r$ entre les instants $t$ et $t + \mathrm{d}t$. En déduire la quantité de masse $\delta^{2}m_e$ qui entre dans le système ouvert entre les instants $t$ et $t + \mathrm{d}t$. On exprimera les résultats en fonction de $\mu$, $\mathrm{d}r$, $\mathrm{d}t$ et du débit volumique $Q(r, t)$.

**Q36.** Démontrer l'équation-bilan vérifiée par $h(r, t)$ :

$$\frac{\partial h}{\partial t} = -\frac{\mu\omega^{2}}{\eta}\left[\frac{2}{3}h^{3} + r h^{2}\frac{\partial h}{\partial r}\right] \tag{14}$$

### III – Loi d'évolution de $h(t)$ et $r(t)$

On adopte un modèle simplifié pour la forme de la goutte : elle possède initialement une forme cylindrique, avec une hauteur $h_0$ et un rayon $R_0$. Au cours de son étalement, elle conserve sa forme cylindrique de sorte que la hauteur $h(t)$ est uniforme et le rayon vaut $r(t)$, comme représenté sur la figure 7.

**Figure 7** — Modèle d'une goutte cylindrique.

Cylindre aplati, axe $z$ et rotation $\omega$, rayon $r(t)$, hauteur $h(t)$, origine $O$.

**Q37.** En déduire la loi d'évolution de la hauteur $h(t)$ de la goutte au cours du temps. On introduira un temps caractéristique $\tau$.

**Q38.** Déterminer le rayon de la goutte $r(t)$.

**Q39.** *Application numérique :* Calculer $\tau$. Quelle est l'épaisseur du film au bout de $T = 30$ secondes ?

## Partie C – Mesure de l'épaisseur d'une bulle par interférométrie

Lorsqu'on injecte à l'aide d'une seringue de l'air sous la surface d'un bain d'huile de silicone très visqueuse ($\eta = 2\,300\,\mathrm{Pa\cdot s}$), on parvient à former une bulle quasiment hémisphérique, comme le montre la figure 8. La gravité provoque un drainage du liquide présent dans le film de la bulle, ce qui tend à l'amincir à son sommet et à l'élargir à sa base. La durée de vie de la bulle étant de quelques minutes, il est possible d'étudier par une méthode optique l'épaisseur de la bulle en fonction du temps et de la position angulaire $\theta$ sur la bulle.

**Figure 8** — Photographie de la bulle d'huile de silicone, éclairée par une lampe à vapeur de sodium à l'arrière. La photographie a été prise 306 secondes après la formation de la bulle [1].

Photographie. Barre d'échelle : $5\,\mathrm{mm}$. Annotation : $t = 306\,\mathrm{s}$.

Des chercheurs de l'université de Boston ont réalisé une expérience de mesure interférométrique de l'épaisseur du film d'une bulle [1]. Elle est éclairée avec un faisceau de lumière parallèle issu d'une lampe à vapeur de sodium, de longueur d'onde dans le vide $\lambda = 589{,}3\,\mathrm{nm}$. La lumière traverse alors l'avant et l'arrière de la bulle avant d'atteindre une caméra placée dans l'alignement de la source et de la bulle.

**Figure 9** — Schéma de l'expérience, vue de profil et vue en coupe sur le dessus.

- Vue de profil : flèches « lumière » vers la droite, bulle hémisphérique contenant « air » posée sur un bain, puis flèches vers une « caméra ».
- Vue de dessus : anneau circulaire traversé par des flèches horizontales.

Sur la figure 8, on observe la présence de franges d'interférences très fines et contrastées sur le pourtour de la bulle. Dans la mesure où le rayon de la bulle $r_0 = 12\,\mathrm{mm}$ est très grand devant l'épaisseur de la bulle $h(\theta, t)$ (voir figure 12a), on peut modéliser localement le film comme une lame liquide à faces parallèles où les deux interfaces air-huile se comportent comme des miroirs réfléchissants. Une onde incidente subit alors de multiples divisions d'amplitude et les ondes transmises par le film interfèrent alors (voir figure 10).

**Figure 10** — Lame liquide à faces parallèles.

- À gauche : bulle posée sur le liquide. Légendes « Air » au-dessus, « Liquide » en dessous, « Air » à l'intérieur de la bulle, rayon $r_0$. Rayons incidents horizontaux. Un cercle en tirets entoure une portion du film.
- À droite, agrandissement : lame d'épaisseur $h$, rayon incident $\mathcal{I}_0$, angle d'incidence $\alpha$, angle de réfraction $\beta$, rayons émergents $s_1$, $s_2$, $s_k$.

L'indice de l'huile est $n = 1{,}4$ et on assimile l'air entourant la bulle au vide : $n_{\mathrm{air}} = 1$. On note respectivement $r$ et $t$ les coefficients de réflexion et de transmission en amplitude du champ électrique (supposés réels, positifs et inférieurs à 1). La conservation de l'énergie impose la relation $r^{2} + t^{2} = 1$.

On ne peut pas mesurer l'épaisseur du film directement avec les rayons rasants arrivant avec un angle d'incidence $\alpha = 90^{\circ}$ sur la bulle car la lumière ne passe pas à travers le film. On mesure alors l'intensité lumineuse le long d'un arc de cercle de rayon $99{,}5\,\% \times r_0$. Pour tous les points sur cet arc, l'angle d'incidence des rayons incidents vaut $\alpha = 84{,}2^{\circ}$. On éclaire alors une lame liquide à faces parallèles avec une onde plane monochromatique sous une unique incidence $\alpha$. L'angle de réfraction dans la lame liquide est noté $\beta$. L'onde se propage dans la lame liquide et produit à chaque aller-retour un rayon émergent. Les rayons émergents sont tous parallèles entre eux et la caméra enregistre l'intensité lumineuse due à l'interférence de ces rayons à l'infini.

### I – Intensité transmise par la bulle

**Q40.** Proposer un montage expérimental permettant de réaliser un faisceau de lumière parallèle à partir d'une source spectrale étendue, d'un diaphragme et de lentilles.

**Q41.** Évaluer numériquement l'angle de réfraction $\beta$ de la lumière dans le film de la bulle. La lumière pénètre-t-elle toujours dans la goutte ? En déduire l'angle d'émergence des rayons après leur transmission.

Chaque onde émergente s'écrit en notation complexe $\underline{s}_k(\vec{r}, t) = S_k\exp\bigl[\mathrm{i}(\omega t - \varphi_k(\vec{r}))\bigr] = \underline{S}_k(\vec{r})\exp(\mathrm{i}\omega t)$ où $\underline{S}_k(\vec{r}) = S_k\exp(-\mathrm{i}\varphi_k(\vec{r}))$ est l'amplitude complexe de l'onde émergente ayant subi $2(k - 1)$ réflexions dans la lame liquide à faces parallèles (voir figure 10). On prendra comme référence le rayon incident d'intensité $\mathcal{I}_0$ : $\underline{S}_0(\vec{r}) = s_0$.

**Q42.** Exprimer le déphasage à l'infini $\varphi$ entre deux rayons émergents successifs $\varphi = \varphi_{k+1} - \varphi_k$ en fonction de $n$, $h$, $\beta$ et $\lambda$.

**Q43.** Exprimer l'amplitude complexe $\underline{s}_k(\vec{r}, t)$ du rayon $k$ en un point $M$ à l'infini, en fonction de l'amplitude $\underline{s}_1$ du rayon 1 transmis, du déphasage $\varphi$ et du facteur de réflexion en amplitude $r$. En déduire l'expression de l'amplitude complexe de l'onde transmise :

$$\underline{s} = \sum_{k = 1}^{\infty}\underline{s}_k = \frac{\underline{s}_1}{1 - r^{2}\exp(-\mathrm{i}\varphi)} \tag{15}$$

**Q44.** On considère qu'il existe une infinité de rayons émergents. Montrer que l'intensité lumineuse transmise $\mathcal{I} = \underline{s}\times\underline{s}^{*}$, où $\underline{s}^{*}$ est le complexe conjugué de $\underline{s}$, s'exprime ainsi :

$$\mathcal{I} = \frac{\mathcal{I}_0}{1 + m\sin^{2}(\varphi/2)} \tag{16}$$

avec $\mathcal{I}_0$ l'intensité lumineuse incidente et $m$ le facteur de finesse qu'on exprimera en fonction de $r^{2}$.

### II – Analyse des images

On représente sur la figure 11 la courbe représentative de l'intensité transmise en fonction du déphasage $\varphi$.

**Figure 11** — Fonction de transmission du film. Le tracé est réalisé avec $m = 11$.

Axe vertical $\mathcal{I}/\mathcal{I}_{\max}$ : graduations $0$ et $1$. Axe horizontal $\varphi$, orienté vers la droite. Succession de pics atteignant $1$, séparés par des minima proches de $0$. Lignes verticales tiretées aux maxima. Aucune graduation numérique n'est imprimée sur l'axe $\varphi$.

**Q45.** Déterminer les valeurs de $\varphi$ pour lesquelles l'intensité transmise est maximale. On notera $\mathcal{I}_{\max}$ ce maximum. Commenter.

**Q46.** En déduire l'expression des épaisseurs $h$ du film de la bulle pour lesquelles on observe des franges brillantes, ainsi que la valeur numérique de l'écart d'épaisseur $\Delta h$ de la lame entre deux franges brillantes.

**Q47.** Définir et exprimer le contraste $\mathcal{C}$ des franges d'interférences en fonction du coefficient de réflexion $r$.

**Q48.** Au voisinage de $\varphi = 0$, déterminer les valeurs de $\varphi$ telles que $\mathcal{I}(\varphi) = \mathcal{I}_{\max}/2$. En déduire la largeur à mi-hauteur $\Delta\varphi_{1/2}$ du pic de transmission en fonction du facteur de finesse $m$ qu'on supposera grand devant $1$.

À partir de la forme hémisphérique de la bulle, la dynamique du drainage peut être analysée en utilisant les coordonnées sphériques $(r_0, \theta, \phi)$ représentées sur la figure 12a.

**Figure 12** — Drainage de la bulle à la surface d'un bain d'huile. Ici, le rayon de la bulle est $r_0 = 12\,\mathrm{mm}$ et sa viscosité est $\eta = 2\,300\,\mathrm{Pa\cdot s}$ [1].

- a : schéma de la bulle. Légendes $h(s, t)$, abscisse curviligne $s$, angle $\theta$, rayon $r_0$, axe $y$, origine $O$. Barre d'échelle : $10\,\mathrm{mm}$.
- b : photographie de la bulle. Barre d'échelle : $5\,\mathrm{mm}$. Un rectangle localise la zone agrandie en c, d et e.
- c : cliché annoté $t = 0\,\mathrm{s}$.
- d : cliché annoté $t = 220\,\mathrm{s}$, avec une ligne blanche tiretée.
- e : cliché annoté $t = 370\,\mathrm{s}$, avec une ligne blanche tiretée et une ligne blanche pointillée.

Quand on forme la bulle à la surface de l'huile, celle-ci piège un film très fin de liquide d'épaisseur $h(s, t)$ qui varie avec la longueur de l'arc $s = r_0\theta$ et avec le temps $t$. Sur la figure 12b, on observe l'apparition de franges brillantes et sombres lorsque la bulle est éclairée avec une lumière monochromatique. À $t = 0\,\mathrm{s}$ (figure 12c), on repère une frange brillante apparaissant au sommet de la bulle ; elle est marquée par la ligne blanche tiretée. À $t = 220\,\mathrm{s}$ (figure 12d), cette frange a glissé vers la base de la bulle tandis que la dernière frange brillante observable dans cette expérience apparaît au sommet avec une épaisseur minimale ; elle est repérée par la ligne blanche pointillée. À $t = 370\,\mathrm{s}$ (figure 12e), les deux franges marquées sont descendues et un film noir apparaît au sommet, là où l'épaisseur du film est quasi nulle : la bulle est sur le point d'éclater.

La figure 13 présente le graphique du coefficient de réflexion de l'intensité lumineuse, noté $R = r^{2}$, en fonction de l'angle d'incidence $\alpha$, pour une lumière non polarisée.

**Figure 13** — Coefficient de réflexion en intensité $R = r^{2}$ en fonction de l'angle d'incidence $\alpha$, pour une lumière non polarisée.

Axe vertical $R$ : graduations $0$, $0{,}2$, $0{,}4$, $0{,}6$, $0{,}8$, $1$. Axe horizontal $\alpha\,(^{\circ})$ : graduations $0$, $15$, $30$, $45$, $60$, $75$, $90$. Grille. Encadré : $n = 1{,}4$. La courbe part du voisinage de $0$ et rejoint $1$ à l'abscisse $90^{\circ}$.

**Q49.** En vous appuyant sur vos réponses précédentes et les figures 12 et 13, expliquer précisément les observations faites lors de cette expérience : position, aspect des franges. Proposer un protocole permettant de déterminer l'épaisseur du film au cours du temps, pour tous les angles de colatitude $\theta$.

<u>**Q50.**</u> Le tableau 1 présente la position angulaire des franges brillantes sur le pourtour de la bulle, à la date $t = 220\,\mathrm{s}$ (voir la figure 12d). Au sommet, on observe la dernière frange brillante apparaître.

Montrer que la relation entre l'épaisseur $h$ du film et l'angle $\theta$ peut être modélisée par la loi :

$$h(\theta) = h_0\cos^{-\ell}(\theta) \tag{17}$$

avec le nombre $\ell > 0$ à déterminer.

| Numéro de la frange brillante | $\theta\,(^{\circ})$ |
| --- | --- |
| 1 | 0 |
| 2 | 28,4 |
| 3 | 35,2 |
| 4 | 39,3 |
| 5 | 42,0 |
| 6 | 44,1 |
| 7 | 45,8 |
| 8 | 47,2 |
| 9 | 48,3 |

**Tableau 1** — Position angulaire des franges brillantes à la date $t = 220\,\mathrm{s}$ [1]. À cette date, on voit apparaître au sommet la dernière frange brillante avant l'éclatement de la bulle.

## Données et formulaire

### Données numériques (Partie A)

Coefficient de diffusion de l'eau dans l'air : $D = 2{,}4 \times 10^{-5}\,\mathrm{m^{2}\cdot s^{-1}}$.

Conductivité thermique de l'air : $\lambda_{\mathrm{air}} = 2{,}6 \times 10^{-2}\,\mathrm{W\cdot m^{-1}\cdot K^{-1}}$.

Conductivité thermique de l'eau liquide : $\lambda_{\mathrm{eau}} = 0{,}61\,\mathrm{W\cdot m^{-1}\cdot K^{-1}}$.

Capacité thermique massique de l'eau liquide : $c_{\mathrm{eau}} = 4{,}2 \times 10^{3}\,\mathrm{J\cdot K^{-1}\cdot kg^{-1}}$.

Enthalpie massique de vaporisation de l'eau ($p = p_{\mathrm{atm}}$) : $\Delta h_{\mathrm{vap}} = 2{,}4 \times 10^{6}\,\mathrm{J\cdot kg^{-1}}$.

Masse molaire de l'eau : $M_{\mathrm{eau}} = 18\,\mathrm{g\cdot mol^{-1}}$.

Masse molaire de l'air : $M_{\mathrm{air}} = 29\,\mathrm{g\cdot mol^{-1}}$.

Constante des gaz parfaits : $R = 8{,}314\,\mathrm{J\cdot K^{-1}\cdot mol^{-1}}$.

Pression de vapeur saturante de l'eau :

- à $T_{\mathrm{fus}} = 273{,}15\,\mathrm{K}$ : $p_{\mathrm{sat}} = 6{,}1 \times 10^{2}\,\mathrm{Pa}$ ;
- à $T_{\infty} = 293{,}15\,\mathrm{K}$ : $p_{\mathrm{sat}} = 2{,}3 \times 10^{3}\,\mathrm{Pa}$.

Masse volumique de l'eau : $\rho_{\mathrm{eau}} = 1{,}0 \times 10^{3}\,\mathrm{kg\cdot m^{-3}}$.

Masse volumique de l'air : $\rho_{\mathrm{air}} = 1{,}2\,\mathrm{kg\cdot m^{-3}}$.

Constante de Stefan : $\sigma = 5{,}67 \times 10^{-8}\,\mathrm{W\cdot m^{-2}\cdot K^{-4}}$.

Pression atmosphérique : $p_{\mathrm{atm}} = 1{,}013\,\mathrm{bar}$.

### Formulaire

- Gradient en coordonnées sphériques $(r, \theta, \phi)$ :

$$\overrightarrow{\mathrm{grad}}\,f = \frac{\partial f}{\partial r}\,\vec{e}_r + \frac{1}{r}\frac{\partial f}{\partial\theta}\,\vec{e}_{\theta} + \frac{1}{r\sin\theta}\frac{\partial f}{\partial\phi}\,\vec{e}_{\phi}\,.$$

- Équation de Navier-Stokes pour un fluide newtonien en écoulement incompressible :

$$\mu\left[\frac{\partial\vec{v}}{\partial t} + \bigl(\vec{v}\cdot\overrightarrow{\mathrm{grad}}\bigr)\vec{v}\right] = \vec{f}_{\mathrm{vol}} - \overrightarrow{\mathrm{grad}}\,p + \eta\,\Delta\vec{v}\,.$$

- Divergence en coordonnées cylindriques :

$$\mathrm{div}\,\vec{A} = \frac{1}{r}\frac{\partial(r A_r)}{\partial r} + \frac{1}{r}\frac{\partial A_{\theta}}{\partial\theta} + \frac{\partial A_z}{\partial z}\,.$$

- Laplacien d'un champ de vecteurs $\vec{A}$ en coordonnées cylindriques, projeté selon $\vec{e}_r$ :

$$(\Delta\vec{A})\cdot\vec{e}_r = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial A_r}{\partial r}\right) - \frac{A_r}{r^{2}} + \frac{1}{r^{2}}\frac{\partial^{2} A_r}{\partial\theta^{2}} - \frac{2}{r^{2}}\frac{\partial A_{\theta}}{\partial\theta} + \frac{\partial^{2} A_r}{\partial z^{2}}\,.$$

- Laplacien d'une fonction scalaire $f(r, t)$ en coordonnées cylindriques :

$$\Delta f(r, t) = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial f}{\partial r}\right)\,.$$

- Linéarisation de $x \mapsto \sin^{2}\!\left(\dfrac{x}{2}\right)$ :

$$\sin^{2}\!\left(\frac{x}{2}\right) = \frac{1 - \cos(x)}{2}\,.$$

### Fonctions Python (Partie A)

- `np.exp(a)` crée un tableau de même forme que `a` dont les éléments sont les exponentielles des éléments de `a`.
- `bisect(f, a, b, xtol=tolerance)` détermine la racine de la fonction `f(x)` dans un intervalle compris entre `x=a` et `x=b`, avec une tolérance `xtol` pour la précision de la racine.

## Références

[1] Casey BARTLETT et al. « Universal non-monotonic drainage in large bare viscous bubbles ». In : *Nature Communications* 14.1 (2023), p. 877.

[2] Marie CORPART. « Évaporation de gouttes sur des fibres ». Thèse de doctorat. Université Paris-Saclay, déc. 2022. URL : `https://theses.hal.science/tel-04124399`.

Fin
