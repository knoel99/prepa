A2026 – PHYSIQUE II PSI

Concours commun Mines-Ponts

ÉCOLE NATIONALE DES PONTS et CHAUSSÉES,
ISAE-SUPAERO, ENSTA,
TÉLÉCOM PARIS, MINES PARIS - PSL,
MINES SAINT-ÉTIENNE, MINES NANCY,
IMT ATLANTIQUE, ENSAE PARIS,
CHIMIE PARISTECH - PSL.

Concours Mines-Télécom,
Concours Centrale-Supélec (Cycle International).

CONCOURS 2026

# DEUXIÈME ÉPREUVE DE PHYSIQUE

Filière PSI

Durée de l'épreuve : 4 heures

L'usage de la calculatrice ou de tout dispositif électronique est interdit.

*Les candidats sont priés de mentionner de façon apparente sur la première page de la copie :*

PHYSIQUE II - PSI

*L'énoncé de cette épreuve comporte 10 pages de texte.*

Si, au cours de l'épreuve, un candidat repère ce qui lui semble être une erreur d'énoncé, il le signale sur sa copie et poursuit sa composition en expliquant les raisons des initiatives qu'il est amené à prendre.

Les sujets sont la propriété du GIP CCMP. Ils sont publiés sous les termes de la licence Creative Commons Attribution - Pas d'Utilisation Commerciale - Pas de Modification 3.0 France.

Tout autre usage est soumis à une autorisation préalable du Concours commun Mines-Ponts.

*Physique II, année 2026 — filière PSI*

# Conversion de puissance électromécanique

Ce problème se propose d'aborder quelques aspects de la conversion de puissance électromécanique. On envisage successivement un moteur électrostatique à capacité variable (partie **I**) et un moteur électromagnétique monophasé à inductance variable (parties **II** et **III**). On envisage ensuite une comparaison de ces deux types de convertisseurs ainsi que la question de la réduction d'échelle (« *downsizing* ») dans le but de réaliser des micromoteurs électrostatiques ou électromagnétiques (partie **IV**).

Les parties **II** et **III** sont principalement indépendantes de la partie **I**. Les résultats (issus des parties **I**, **II** et **III**) utiles à la résolution de la partie **IV** sont fournis. Les applications numériques sont à réaliser avec un seul chiffre significatif. On donne $\varepsilon_{0} \approx 9 \times 10^{-12}\,\mathrm{USI}$, $\mu_{0} \approx 1 \times 10^{-6}\,\mathrm{USI}$ et $c \approx 3 \times 10^{8}\,\mathrm{m}\cdot\mathrm{s}^{-1}$.

## I Moteur électrostatique à capacité variable

On considère un condensateur plan constitué de deux armatures planes parallèles de surface $S$ séparées par de l'air (assimilé au vide) sur une distance $d$. On suppose que $d \ll \sqrt{S}$ de sorte que l'on peut négliger les effets de bord. Le condensateur est soumis à une tension $u$, supposée constante.

**1.** Faire un schéma du condensateur en faisant apparaître la tension $u$ à ses bornes, les charges $q$ et $-q$ portées par ses armatures ainsi que le champ électrique $\vec{E}$ qui règne en son sein. On supposera $u > 0$ et $q > 0$ pour les besoins de ce schéma mais $u$ et $q$ seront a priori des grandeurs algébriques dans toute la partie **I**.

**2.** Proposer une définition de la capacité $C$ du condensateur. Exprimer, en détaillant votre raisonnement, le champ électrique $\vec{E}$ en fonction notamment de la charge $q$.

En déduire l'expression de la capacité $C$ du condensateur plan sans effets de bord, en fonction notamment de $S$ et $d$.

On considère maintenant le moteur électrostatique représenté sur la figure 1 et constitué d'un condensateur de capacité variable $C\left(\theta_{\mathrm{r}}\right)$.

**Figure 1** — Moteur électrostatique : vue de dessus pour 2 positions du rotor (à gauche) et vue de côté à droite.

Figure. Mention « Vue de dessus ».

Deux disques.

À gauche, légende $\theta_{\mathrm{r}} = 0$. Quartiers repérés $2$ (en haut à gauche, clair, flèche courbe), $3$ (en haut à droite), $1$ (en bas à droite, clair, flèche courbe) et $4$ (en bas à gauche, plus sombre). Rayon $R$ du centre vers la droite. Deux bornes en bas, écart $u$. Conducteur vertical issu du centre.

À droite, légende $0 < \theta_{\mathrm{r}} < \pi/2$. Mêmes repères $2$, $3$, $1$, $4$, secteurs décalés. Angle $\theta_{\mathrm{r}}$ au centre, à partir de la verticale descendante. Diamètre horizontal en pointillés. Rayon $R$ vers la droite. Écart $u$ en bas.

À droite de l'ensemble, mention « Vue de côté ». Barre supérieure « Rotor ». Arbre vertical, flèche de rotation $\dot{\theta}_{\mathrm{r}}$. Deux barres « Stator ». Écart vertical $d$. Petite cote $\delta$ près de l'arbre. Cote horizontale $R$ sur le stator de droite. Écart $u$ entre deux bornes.

Il est constitué d'un stator (fixe, par définition) conducteur plan constitué des deux électrodes (3) et (4), formant chacune un quart de disque, et d'un rotor (en rotation autour de son axe de symétrie, perpendiculaire au plan de la figure vue de dessus) conducteur plan constitué des deux électrodes (1) et (2) formant également chacune un quart de disque. La position angulaire du rotor est repérée par l'angle $\theta_{\mathrm{r}}$. La distance entre les électrodes statoriques et rotoriques est notée $d$ et le rayon « utile » des électrodes est noté $R$. On suppose $d \ll R$ et $\delta \ll R$. L'ensemble est alimenté par une source de tension $u$ grâce à un contact glissant pratiqué sur l'axe conducteur du rotor.

**3.** Pour quelles valeurs respectives de $\theta_{\mathrm{r}}$ la capacité $C\left(\theta_{\mathrm{r}}\right)$ du condensateur atteint-elle sa valeur maximale $C_{\max}$ et sa valeur minimale $C_{\min}$ ?

En négligeant les effets de bord, exprimer $C_{\max}$ en fonction notamment de $R$ et $d$.

**4.** Proposer une expression de la capacité $C\left(\theta_{\mathrm{r}}\right)$ du condensateur sur l'intervalle $\left[0,\pi\right]$. On exprimera $C\left(\theta_{\mathrm{r}}\right)$ en fonction de $C_{\max}$, $C_{\min}$ et de $\theta_{\mathrm{r}}$.

Tracer sa courbe représentative sur l'intervalle $\left[0,2\pi\right]$ en précisant sa période.

On admet que le couple subi par le rotor est donné par l'expression : $\Gamma = \left.\dfrac{\partial \mathcal{E}_{\mathrm{el}}}{\partial \theta_{\mathrm{r}}}\right|_{u}$ où $\mathcal{E}_{\mathrm{el}}$ désigne l'énergie électrostatique stockée dans le condensateur.

**5.** Donner la relation liant le couple $\Gamma$ et la dérivée de $C$ par rapport à $\theta_{\mathrm{r}}$.

Que doit vérifier le couple moyen $\langle\Gamma\rangle$ si l'on veut réaliser un moteur ?

Peut-on alimenter le système par une tension constante ?

On envisage d'alimenter le moteur électrostatique par une tension en créneaux oscillant entre les valeurs $u = 0$ et $u = U > 0$.

**6.** Préciser sur quels intervalles angulaires il convient d'appliquer la tension $U$.

Tracer la courbe des variations de $\Gamma\left(\theta_{\mathrm{r}}\right)$ et donner l'expression du couple moyen $\langle\Gamma\rangle$.

**7.** Le moteur fonctionnant en régime permanent de rotation à la vitesse angulaire $\Omega = \dot{\theta}_{\mathrm{r}}$, quelle est la relation entre la pulsation $\omega$ du fondamental de la tension en créneaux $u\left(t\right)$ et $\Omega$ ?

**8.** En déduire que la puissance mécanique moyenne du moteur s'écrit sous la forme $\langle\mathcal{P}_{\mathrm{m,el}}\rangle = \dfrac{1}{2}fU^{2}\left(C_{\max} - C_{\min}\right)$ où $f$ désigne la fréquence de la tension en créneaux $u\left(t\right)$.

On suppose maintenant que le rotor et le stator sont constitués de $p$ paires d'électrodes formant des portions de disque d'angle au sommet $\pi/2p$ régulièrement espacés d'un angle $\pi/2p$. Le cas $p = 2$ est illustré sur la figure 2-ⓐ.

**9.** Que devient la période de la fonction $C\left(\theta_{\mathrm{r}}\right)$ ?

Sur quels intervalles angulaires doit-on maintenant appliquer la tension $U$ ?

Que devient le couple moyen $\langle\Gamma\rangle$ ?

Quelle relation la pulsation $\omega$ du fondamental de la tension en créneaux $u\left(t\right)$ doit-elle maintenant vérifier par rapport à $\Omega$, toujours supposée constante ?

Que peut-on dire de la puissance moyenne $\langle\mathcal{P}\rangle$ du moteur ?

On cherche maintenant à augmenter la puissance du moteur. Pour cela, on envisage la réalisation conçue et fabriquée dans l'usine Philips de Tilburg (Pays-Bas) dans les années 1960 illustrée sur la figure 2-ⓑ.

Le rotor est constitué de $N = 14$ plaques conductrices d'épaisseur $300\,\mu\mathrm{m}$ intercalées entre les $N + 1 = 15$ plaques conductrices constituant le stator (de même épaisseur, soit $300\,\mu\mathrm{m}$). Sur cet exemple, le nombre de paires d'électrodes « à chaque étage » vaut $p = 3$. La distance entre deux étages statorique et rotorique plus proches voisins vaut $d = 150\,\mu\mathrm{m}$. Le rayon utile des électrodes vaut $R = 10\,\mathrm{mm}$.

La figure 2-ⓒ est une vue de côté du schéma de principe du moteur Philips destinée à faciliter la compréhension du dispositif, pour des raisons pratiques, il a été dessiné pour $N = 7$.

**Figure 2** — ⓐ : Schéma d'un moteur électrostatique à 2 paires d'ailettes. ⓑ : Une réalisation technologique avec 3 paires d'ailettes de la société Philips (Illustration tirée de *Electrostatic Motors*, B. Bollée, Philips Technical Review, vol. 30, 1969, n°6/7). ⓒ : Schéma d'une vue de côté du moteur électrostatique « multicouches » avec $N = 7$.

Figure.

ⓐ. Disque à secteurs alternativement clairs et sombres, trou central. Angle $\theta_{\mathrm{r}}$. Borne et écart $u$.

ⓑ. Photographies d'une réalisation (boîtier à plaques empilées, rotor à ailettes). Pas de graduation.

ⓒ. Plaques horizontales empilées, traversées par un axe en pointillés. Flèche de rotation $\dot{\theta}_{\mathrm{r}}$. Écart $u$ en bas.

**10.** Quelle est la relation entre la capacité $C_{N}\left(\theta_{\mathrm{r}}\right)$ de cette structure à $N$ couches et la capacité $C\left(\theta_{\mathrm{r}}\right)$ de la structure à une couche considérée jusqu'à présent ? On justifiera la réponse.

Que devient la puissance moyenne développée par le moteur électrostatique ?

Évaluer numériquement $C_{N,\max}$ et la puissance moyenne $\langle\mathcal{P}\rangle$ développée par le moteur dans le cas $N = 14$. On supposera que le moteur est alimenté par un créneau positif d'amplitude $U = 100\,\mathrm{V}$, de rapport cyclique $50\,\%$ et de fréquence $f = 1\,\mathrm{kHz}$. Commenter.

Un problème inhérent au moteur électrostatique étudié est la présence d'un contact glissant au niveau de l'axe du rotor qui provoque inévitablement de l'usure et des pertes par frottement. Pour pallier ce problème, on envisage la solution suivante : le rotor est isolé (et donc il n'est connecté à rien). Le stator est constitué de deux demi-stators isolés entre eux. La tension $u$ est appliquée entre ces deux demi-stators. Le schéma de principe d'un tel moteur est représenté sur la figure 3.

**Figure 3** — Principe du moteur électrostatique « *brushless* »

Figure. Disque à secteurs clairs et sombres, trou central, angle $\theta_{\mathrm{r}}$. Deux bornes sur le pourtour droit, reliées entre elles, écart horizontal $u$. Pas de liaison électrique par l'axe.

**11.** Proposer un schéma électrique équivalent au moteur ainsi câblé.

À quelle condition sur l'amplitude $U$ de la tension en créneaux $u\left(t\right)$ la puissance moyenne développée par cette nouvelle structure est-elle inchangée par rapport au système initial ?

## II Moteur électromagnétique monophasé à inductance variable

On aborde maintenant l'étude d'un convertisseur électromécanique magnétique à inductance variable. Celui-ci est constitué d'un stator cylindrique creux en fer doux présentant deux pôles saillants à l'intérieur duquel tourne un rotor également en fer doux. Le stator est pourvu de deux enroulements comportant chacun $N$ spires bobinées sur les deux pôles saillants. Ces deux enroulements sont associés en série et sont donc parcourus par le même courant $i\left(t\right)$ : ils ne forment donc en fait qu'un seul circuit (la machine est donc monophasée). La position angulaire du rotor est repérée par l'angle $\theta_{\mathrm{r}}$. Le schéma de principe de la machine à inductance variable pour un angle $\theta_{\mathrm{r}}$ quelconque est représenté sur la partie gauche de la figure 4.

**Figure 4** — Principe du moteur à inductance variable monophasé et définition des notations utilisées

Figure. Deux schémas.

À gauche. Couronne « Stator ». Rotor intérieur, mention « Rotor », flèche courbe. Quatre fenêtres de bobinage : en haut à gauche, repère $N$ et points de courant ; en haut à droite, points de courant et fil sortant, flèche $i$ vers la droite ; en bas à droite, repère $N$ ; en bas à gauche, fil entrant, flèche $i$. Depuis le centre, demi-droite en pointillés repérée $\vec{e}_{n}$ et angle $\theta_{\mathrm{r}}$ avec une demi-droite horizontale en pointillés.

À droite. Couronne, mention « Stator » en haut. Pièce saillante verticale, mention « Rotor », petit cercle central de rayon $R$. Angle $\beta_{\mathrm{r}}$ en haut, angle $\beta_{\mathrm{s}}$ en bas, flèches courbes. Légende « Entrefers d'épaisseur $e$ », deux traits vers les entrefers.

On voit sur la figure 4 que le rotor et le stator sont séparés l'un de l'autre par deux minces zones d'air, nommées entrefers, d'épaisseur $e$. Le volume global de l'entrefer dépend de la position angulaire du rotor.

La figure 5 propose les résultats de simulations obtenus avec le logiciel FEMM permettant de visualiser les lignes de champ du champ magnétique $\vec{B}$ (dans les deux cas) ainsi que l'intensité $\left\|\vec{B}\right\|$ du champ magnétique et l'intensité $\left\|\vec{H}\right\|$ de l'excitation magnétique. Les couleurs claires correspondent aux zones de valeur minimales, les couleurs foncées correspondent aux zones de valeurs maximales.

**12.** Laquelle des deux simulations 1 ou 2 donne-t-elle l'intensité $\left\|\vec{B}\right\|$ du champ magnétique ?

On justifiera la réponse.

**13.** Justifier qu'il est légitime de négliger, dans l'air, le champ magnétique en dehors des minces entrefers d'épaisseur $e$.

**14.** On suppose dorénavant la perméabilité magnétique du rotor et du stator infinies. Montrer que l'intensité du champ magnétique en un point quelconque des deux entrefers est donnée par la relation $B_{\mathrm{a}} = \mu_{0}Ni/e$

On note $R$ le rayon de la paroi circulaire du rotor (figure 4) et $\ell$ la longueur du rotor et du stator, mesurée selon l'axe de rotation. On suppose $\ell \gg R \gg e$. On introduit par ailleurs les deux angles $\beta_{\mathrm{r}}$ et $\beta_{\mathrm{s}}$ définis sur la partie droite de la figure 4. On suppose dans un premier temps que $\beta_{\mathrm{r}} = \pi/2 + 2\epsilon$ et $\beta_{\mathrm{s}} = \pi/2 - \epsilon$ avec $\epsilon \ll 1\,\mathrm{rad}$.

**Figure 5** — Représentation graphique de simulations sur le logiciel FEMM

Figure. Deux vues en coupe du moteur, lignes de champ, chacune avec un agrandissement relié par une flèche à une zone entourée.

Mention « Simulation 1 ». Mention « Simulation 2 ».

Pas de graduation chiffrée.

**15.** Dessiner tout d'abord l'allure de l'entrefer pour $\theta_{\mathrm{r}} = k\pi$ si $k \in \mathbb{N}$, déterminer l'expression simplifiée de son volume total (minimal dans cas précis) en fonction de $R$, $\ell$, $e$ et $\epsilon$.

Dessiner maintenant l'allure de l'entrefer pour $\theta_{\mathrm{r}} = \left(2k+1\right)\pi/2$ si $k \in \mathbb{N}$, déterminer alors l'expression simplifiée de son volume total (maximal dans cas précis) en fonction de $e$, $R$, et $\ell$.

**16.** Proposer une définition énergétique de l'inductance du système.

Déduire des questions **14** et **15** les valeurs minimale $L_{\min}$ et maximale $L_{\max}$ de l'inductance.

Comment varie l'inductance entre ces deux valeurs extrêmes ?

En pratique, en choisissant convenablement $\epsilon$ et en prenant compte les effets de bord, on obtient une courbe des variations de $L\left(\theta_{\mathrm{r}}\right)$ symétrique semblable à celle représentée sur la figure 6 pour laquelle l'angle $\Delta\beta \ll \beta_{\mathrm{r}}$ de saturation est identique pour les valeurs maximales et minimales.

On rappelle que le couple subi par le rotor est donné par l'expression $\Gamma = \left.\dfrac{\partial \mathcal{E}_{\mathrm{ma}}}{\partial \theta_{\mathrm{r}}}\right|_{i}$ où $\mathcal{E}_{\mathrm{ma}}$ désigne l'énergie magnétique stockée dans le système.

**17.** Exprimer le couple $\Gamma$ en fonction de $L$ et $i$.

Peut-on alimenter ce système par un courant constant si l'on veut réaliser un moteur ?

On envisage d'alimenter ce moteur par un courant en créneaux oscillant entre les valeurs $0$ et $I > 0$.

**Figure 6** — Courbe des variations de $L\left(\theta_{\mathrm{r}}\right)$

Figure. Axe des ordonnées $L$ [mH], graduations $0$, $5$, $10$, $15$, $20$, $25$, $30$, $35$, $40$, $45$. Axe des abscisses $\theta_{\mathrm{r}}$ [°], graduations $0$, $90$, $180$, $270$, $360$. Trait pointillé horizontal au niveau $40$, repéré $L_{\max}$. Trait pointillé horizontal au niveau $5$, repéré $L_{\min}$. Trois mentions $\Delta\beta$.

**18.** En reproduisant la courbe des variations de $L\left(\theta_{\mathrm{r}}\right)$, préciser sur quels intervalles angulaires il convient d'appliquer le courant $I$. On représentera sur ce même schéma le créneau de courant ainsi que le couple $\Gamma\left(\theta_{\mathrm{r}}\right)$ correspondant.

Déterminer avec cette alimentation l'expression du couple moyen $\langle\Gamma\rangle$ en fonction de $L_{\max}$, $L_{\min}$ et $I$.

**19.** Le moteur fonctionnant en régime permanent de rotation à la vitesse angulaire $\Omega = \dot{\theta}_{\mathrm{r}}$, quelle relation la pulsation $\omega$ du fondamental du courant en créneaux $i\left(t\right)$ doit-elle vérifier par rapport à $\Omega$ ?

**20.** En déduire que la puissance mécanique moyenne du moteur se met sous la forme $\langle\mathcal{P}_{\mathrm{m,ma}}\rangle = \dfrac{1}{2}fI^{2}\left(L_{\max} - L_{\min}\right)$ où $f$ désigne la fréquence du courant en créneaux $i\left(t\right)$.

## III Alimentation électrique du moteur monophasé à inductance variable.

On cherche maintenant à optimiser l'alimentation électrique du moteur monophasé à inductance variable étudié dans la Partie **II**.

On suppose que le bobinage parcouru par le courant $i\left(t\right)$ présente une résistance interne notée $r$. On note $u\left(t\right)$ la tension régnant aux bornes du moteur, en convention récepteur. On suppose que le courant $i\left(t\right)$ est positif ou nul : il ne peut pas changer de signe.

**21.** Montrer que l'équation différentielle liant la tension $u\left(t\right)$ et le courant $i\left(t\right)$ se met sous la forme

$$\left[r + \Omega\dfrac{\mathrm{d}L}{\mathrm{d}\theta_{\mathrm{r}}}\right] i\left(\theta_{\mathrm{r}}\right) + \Omega L\left(\theta_{\mathrm{r}}\right)\dfrac{\mathrm{d}i}{\mathrm{d}\theta_{\mathrm{r}}} = u\left(\theta_{\mathrm{r}}\right)$$

dans laquelle on rappellera l'expression de $\Omega$.

On cherche maintenant comment imposer le plus efficacement possible un créneau de courant à partir d'une source de tension continue idéale $U_{0}$.

On envisage pour cela un premier montage, représenté sur la figure 7, mettant en œuvre un transistor T de puissance et une diode D de puissance, tous deux supposés idéaux.

**Figure 7** — Montage n°1

Figure. Source $U_{0}$ à gauche, flèche vers le haut. Rail supérieur et rail inférieur. Transistor T entre le rail supérieur et le nœud médian, symbole muni d'une flèche. Diode D entre le rail inférieur et ce nœud, triangle vers le haut. À droite, cercle M, mention « Moteur ». Flèche $i\left(t\right)$ vers la droite. Flèche $u\left(t\right)$ vers la gauche. Retour par le rail inférieur.

**22.** Quel est l'état de la diode D lorsque le transistor T est passant ?

Que vaut alors la tension $u$ aux bornes du moteur ?

Que peut-on dire du signe du courant $i$ qui le traverse ?

Les règles d'interconnexion des sources de tension et de courant sont-elles respectées ? On justifiera la réponse.

**23.** Justifier qu'au cours de cette phase où T est passant, $\dfrac{\mathrm{d}L}{\mathrm{d}\theta_{\mathrm{r}}} = \dfrac{L_{\max} - L_{\min}}{\pi/2 - \Delta\beta}$, rapport noté $\rho$.

Écrire l'équation différentielle régissant le courant $i\left(\theta_{\mathrm{r}}\right)$ au cours de cette phase. On fera intervenir les grandeurs $r$, $\rho$, $\Omega$, $L\left(\theta_{\mathrm{r}}\right)$ et $U_{0}$.

On ouvre le transistor T à l'instant où $L\left(\theta_{\mathrm{r}}\right)$ atteint $L_{\max}$.

**24.** Quel est alors l'état de la diode D ?

Quelles sont alors les valeurs successives prises par la dérivée $\dfrac{\mathrm{d}L}{\mathrm{d}\theta_{\mathrm{r}}}$ ?

En déduire les équations différentielles successives régissant le courant $i\left(\theta_{\mathrm{r}}\right)$ lorsque T est ouvert en distinguant les domaines de variation de $\theta_{\mathrm{r}}$ dans l'intervalle $\left[\dfrac{\pi}{2} - \dfrac{\Delta\beta}{2}, \pi + \dfrac{\Delta\beta}{2}\right]$.

Les équations différentielles déterminées aux questions **23** et **24** pour le montage 1 peuvent être résolues numériquement. Les solutions correspondantes sont représentées schématiquement dans un diagramme synchrone sur la figure 8.

**Figure 8** — Solutions numériques pour le montage 1.

Figure. Quatre tracés empilés. Repères à droite : « Inductance », « Tension », « Courant », « Couple ». Axe $\theta_{\mathrm{r}}$ [°], graduations $0$, $90$, $180$, $270$, $360$. Traits verticaux pointillés. Pas de graduation sur les ordonnées.

**25.** Interpréter qualitativement les variations plus ou moins rapides du courant $i\left(\theta_{\mathrm{r}}\right)$

**26.** Quel est le défaut de ce montage ? À quoi est-il dû ?

Pour remédier au défaut mis en évidence à la question **26**, on propose, sur la figure 9, un second montage mettant en œuvre deux transistors de puissance idéaux $\mathrm{T}_{1}$ et $\mathrm{T}_{2}$ et deux diodes de puissance idéales $\mathrm{D}_{1}$ et $\mathrm{D}_{2}$.

**Figure 9** — Montage n°2

Figure. Source $U_{0}$ à gauche, flèche vers le haut. Branche gauche : transistor $\mathrm{T}_{1}$ en haut, diode $\mathrm{D}_{1}$ en bas, triangle vers le haut. Au centre, cercle M, mention « Moteur », flèche $i\left(t\right)$ vers la droite, flèche $u\left(t\right)$ vers la gauche. Branche droite : diode $\mathrm{D}_{2}$ en haut, triangle vers le haut, transistor $\mathrm{T}_{2}$ en bas.

Sur une période de fonctionnement, on distingue trois phases successives :

- Phase 1 : les deux transistors $\mathrm{T}_{1}$ et $\mathrm{T}_{2}$ sont passants ;
- Phase 2 : les deux transistors $\mathrm{T}_{1}$ et $\mathrm{T}_{2}$ sont ouverts ;
- Phase 3 : le transistor $\mathrm{T}_{2}$ est passant tandis que le transistor $\mathrm{T}_{1}$ est ouvert.

**27.** Pour chacune des trois phases définies ci-dessus, préciser la valeur de la tension $u$ aux bornes du moteur ainsi que l'état des deux diodes $\mathrm{D}_{1}$ et $\mathrm{D}_{2}$.

Une étude non demandée ici, permet d'écrire les équations différentielles issues du nouveau montage. On peut alors les résoudre numériquement pour obtenir les solutions correspondantes qui sont représentées schématiquement dans un diagramme synchrone sur la figure 10.

**Figure 10** — Solutions numériques pour le montage 2.

Figure. Quatre tracés empilés. Repères à droite : « Inductance », « Tension », « Courant », « Couple ». Axe $\theta_{\mathrm{r}}$ [°], graduations $0$, $90$, $180$, $270$, $360$. Traits verticaux pointillés. Pas de graduation sur les ordonnées.

**28.** Comparer l'évolution du courant $i\left(\theta_{\mathrm{r}}\right)$ observée avec les deux montages.

Préciser en quoi le montage n°2 est plus performant que le montage n°1.

## IV Comparaison des deux types de moteurs. Lois d'échelle et « *downsizing* ».

Nous avons vu que la puissance mécanique moyenne développée par le moteur électrostatique à capacité variable et par le moteur électromagnétique monophasé à inductance variable pouvaient s'écrire, respectivement :

$$\left\{\begin{aligned} \langle\mathcal{P}_{\mathrm{m,el}}\rangle &= \dfrac{1}{2}fU^{2}\left(C_{\max} - C_{\min}\right) \\ \langle\mathcal{P}_{\mathrm{m,ma}}\rangle &= \dfrac{1}{2}fI^{2}\left(L_{\max} - L_{\min}\right) \end{aligned}\right.$$

où $f$ est la fréquence de l'alimentation électrique, $U$ est l'amplitude du créneau de tension appliqué au moteur capacitif et $I$ est l'amplitude du créneau de courant parcourant le moteur inductif. On suppose dorénavant que $C_{\min} \ll C_{\max}$ et que $L_{\min} \ll L_{\max}$

**29.** Justifier que, moyennant cette approximation, on peut écrire :

$$\left\{\begin{aligned} \langle\mathcal{P}_{\mathrm{m,el}}\rangle &\approx \dfrac{\varepsilon_{0}}{2}f V_{\mathrm{a,max}} E_{\mathrm{a}}^{2} \\ \langle\mathcal{P}_{\mathrm{m,ma}}\rangle &\approx \dfrac{1}{2\mu_{0}}f V_{\mathrm{e,max}} B_{\mathrm{e}}^{2} \end{aligned}\right.$$

où $V_{\mathrm{a,max}}$ et $V_{\mathrm{e,max}}$ désignent respectivement les volumes maximum de l'espace inter armatures du condensateur et des entrefers du moteur à inductance variable, et $E_{\mathrm{a}}$ et $B_{\mathrm{e}}$ désignent respectivement les normes du champ électrique régnant dans le condensateur et du champ magnétique régnant dans l'entrefer du moteur à inductance variable.

**30.** Sachant que le champ magnétique $B_{\mathrm{e}}$ est limité par la saturation du fer, et que $B_{\mathrm{sat}} \approx 1\,\mathrm{T}$, quel est l'ordre de grandeur du champ électrique $E_{\mathrm{a}}$ qu'il faudrait atteindre pour que deux moteurs capacitif et inductif de mêmes dimensions développent la même puissance ?

On donne, sur la figure 11, la courbe de Paschen représentant de façon empirique la tension de claquage $V_{\mathrm{c}}$, exprimée en volts, de l'air sec compris entre les deux armatures d'un condensateur en fonction du produit $pd$, exprimé en bar·mm, de la pression $p$ par la distance $d$ inter-armatures.

La tension de claquage est la tension au-delà de laquelle un arc électrique apparaît entre les armatures du condensateur : l'air s'ionise et perd donc ses propriétés isolantes.

**Figure 11** — Courbe de Paschen pour l'air sec.

Figure. Quadrillage logarithmique. Axe des ordonnées $V_{\mathrm{c}}$ [V], graduations $10^{2}$, $10^{3}$, $10^{4}$, $10^{5}$, $10^{6}$. Axe des abscisses $pd$ [bar.mm], graduations $10^{-3}$, $10^{-2}$, $10^{-1}$, $10^{0}$, $10^{1}$, $10^{2}$. Une courbe est tracée.

**31.** Déduire de la courbe de Paschen la valeur du champ disruptif $E_{\mathrm{d}}$ de l'air sous la pression atmosphérique. Le champ disruptif est la valeur du champ électrique au-delà de laquelle l'air s'ionise.

Évaluer le rapport $\kappa = \langle\mathcal{P}_{\mathrm{m,el}}\rangle_{\max} / \langle\mathcal{P}_{\mathrm{m,ma}}\rangle_{\max}$ sous la pression atmosphérique.

Conclure quant à la faisabilité de moteurs électrostatiques macroscopiques sous la pression atmosphérique.

Sous quelle pression faudrait-il travailler pour que $\kappa$ soit de l'ordre de $1$ ?

Nous venons donc de constater que les moteurs électrostatiques macroscopiques étaient beaucoup moins performants que les moteurs électromagnétiques de mêmes dimensions, dans les conditions ordinaires. Pour conclure, nous proposons de montrer que les moteurs électrostatiques peuvent néanmoins s'avérer performants à petite échelle (réalisation de micro-moteurs ou de micro-actionneurs).

Pour mener à bien cette étude, il va falloir mettre en évidence des « lois d'échelle » que nous présentons succinctement.

Considérons un dispositif de dimensions $L_{x}$, $L_{y}$ et $L_{z}$. On cherche à quantifier les conséquences d'un changement d'échelle de rapport $h$ (sans dimension) dans toutes les directions. Les dimensions du système après changement d'échelle s'écrivent : $L'_{x} = hL_{x}$, $L'_{y} = hL_{y}$ et $L'_{z} = hL_{z}$. Pour indiquer qu'une longueur est multipliée par $h$, une surface $S$ par $h^{2}$ et un volume $V$ par $h^{3}$, on adopte les notations suivantes : $L_{x} \sim h$, $S \sim h^{2}$, et $V \sim h^{3}$.

**32.** Quelles sont les unités usuelles des constantes fondamentales $\varepsilon_{0}$ et $\mu_{0}$ ?

En déduire qu'une capacité $C$ et une inductance $L$ vérifient les lois d'échelle $C \sim h$ et $L \sim h$.

On cherche dans un premier temps les lois d'échelle régissant le moteur électrostatique.

**33.** Comment les charges sont-elles réparties sur les armatures ? En déduire que $U \sim h$.

**34.** En considérant le théorème de l'énergie cinétique appliqué au rotor, démontrer que le temps $t$ vérifie la loi d'échelle $t \sim h$.

**35.** En déduire la loi d'échelle régissant $\langle\mathcal{P}_{\mathrm{m,el}}\rangle$ ainsi que celle régissant la puissance mécanique volumique moyenne $\langle\mathscr{P}_{\mathrm{m,el}}\rangle$. Conclure.

On s'intéresse maintenant aux lois d'échelle régissant le moteur électromagnétique. Celui-ci étant parcouru par un courant, il est nécessairement le siège d'un effet Joule impliquant un échauffement.

**36.** Donner sans démonstration l'expression de la résistance $r$ d'un cable conducteur cylindrique en fonction de sa conductivité et de ses paramètres géométriques. En déduire que $r \sim h^{-1}$.

Supposons que l'on impose comme contrainte la constance de la température $T$ du système supposée uniforme, dans l'opération de changement d'échelle (les matériaux étant donnés, la température ne doit pas excéder une certaine valeur maximale, indépendante de l'échelle). La puissance thermique échangée avec l'extérieur à la température $T_{\mathrm{ext}}$ s'écrit : $\mathcal{P}_{\mathrm{th}} = kS\left(T - T_{\mathrm{ext}}\right)$ où $S$ est la surface d'échange thermique et $k$ un coefficient indépendant de la taille du système.

**37.** Quelle est, en régime permanent, la relation liant $\mathcal{P}_{\mathrm{th}}$ et la puissance moyenne $\mathcal{P}_{\mathrm{Joule}}$ dissipée par effet Joule ? En déduire que $I \sim h^{3/2}$.

**38.** En procédant comme à la question **34**, démontrer qu'ici $t \sim h^{1/2}$.

**39.** En déduire la loi d'échelle régissant $\langle\mathcal{P}_{\mathrm{m,ma}}\rangle$ ainsi que celle régissant la puissance mécanique volumique moyenne $\langle\mathscr{P}_{\mathrm{m,ma}}\rangle$. Conclure.

**40.** Comparer les résultats obtenus pour les deux types de moteurs. Conclure.

FIN DE L'ÉPREUVE
