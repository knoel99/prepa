# Épreuve de Génie Civil

Concours ATS

Durée 5 h

Si, au cours de l'épreuve, un candidat repère ce qui lui semble être une erreur d'énoncé, d'une part il le signale au chef de salle, d'autre part il le signale sur sa copie et poursuit sa composition en indiquant les raisons des initiatives qu'il est amené à prendre.

**L'usage de calculatrices est autorisé.**

## Composition du sujet

- 1 sujet de 17 pages numéroté de 1 à 17 ;
- 17 annexes numérotées de 1 à 20 ;
- 5 documents réponses à rendre en fin d'épreuve avec la copie.

## Consignes

- Composer lisiblement sur les copies avec un stylo à bille à encre foncée : bleue ou noire.
- L'usage de stylo à friction, stylo plume, stylo feutre, liquide de correction et dérouleur de ruban correcteur est strictement interdit. Les surveillants et surveillantes se réservent le droit de les confisquer.
- Remplir sur chaque copie en MAJUSCULES toutes vos informations d'identification : nom, prénom, numéro inscription, date de naissance, le libellé du concours, le libellé de l'épreuve et la session.
- Une feuille, dont l'entête n'a pas été intégralement renseigné, ne sera pas prise en compte.
- Il est interdit aux candidats de signer leur composition ou d'y mettre un signe quelconque pouvant indiquer sa provenance. La présence d'une information d'identification en dehors du cartouche donnera lieu à un point de pénalité et la page concernée pourra être soustraite de la correction.

Toutes les parties peuvent être traitées de manière indépendante. Pour chaque question, en complément des résultats de calculs proprement dits, il conviendra de justifier les choix effectués et les calculs réalisés.

Le projet immobilier « PLAN CAMPUS 2028 » s'inscrivant dans le périmètre étendu de l'École, notamment au Sud par l'acquisition de foncier supplémentaire consiste en l'extension du campus de l'ESTP Cachan par la construction de bâtiments à usage de formation continue, d'enseignements et de recherche, d'innovation pédagogique, ainsi que d'activités sportives et associatives. Le projet est prévu sur une parcelle située dans la ville de Cachan. Il se compose de trois bâtiments développant au total 8 920 m² de surfaces utiles.

## I. Présentation du projet

L'opération se situe dans l'enceinte du campus ESTP.

Figure n°1. Vue d'ensemble du projet d'extension de l'ESTP.

Plan. Vue aérienne du campus : emprises des bâtiments, voiries, espaces plantés. Cartouches lisibles : Learning Center, La Fabrique, Gymnase. Trois zones sont entourées. Une barre d'échelle est portée sur le plan.

Trois ensembles immobiliers sont projetés :

- un gymnase en extension du bâtiment existant Ferdinand de Lesseps de deux niveaux dont un partiel, formant l'établissement n°1, (livraison en 11/27)
- deux bâtiments (dont une extension) formant **la Fabrique** créant l'établissement n° 2, (livraison en 11/27)
- au centre du Campus, la construction du Learning Center de quatre niveaux constituant le bâtiment formant l'établissement n° 3. (livraison en 11/28)

Des clichés de la Fabrique et du Gymnase du chantier sont disponibles en annexe 1 et 2.

Dans le cadre de notre étude nous nous intéresserons exclusivement au bâtiment « la Fabrique ». Il est constitué de 4 niveaux de superstructure et d'un sous-sol partiel dont l'implantation s'articule comme suit :

« La Fabrique » est entourée de trois bâtiments chacun à une distance différente,

- Le bâtiment Ampère, auquel il est accolé et qui fait face à la façade Nord de La Fabrique,
- Les bâtiments voisins, hors du périmètre du campus, faisant face à la façade Sud,
- Le gymnase, situé en face de la façade Est.

Le bâtiment est séparé en deux parties par une voie de circulation. Au nord, un bâtiment pont permet de relier ces deux parties.

Figure n°2. Vue d'ensemble de la Fabrique et détails des façades.

Plan. Emprise du bâtiment, flèches orangées le long des façades. Cartouches lisibles : Façade Nord 2, Façade Ouest, Façade Nord, Façade Sud, Façade Est.

## II. Etude thermique

L'école souhaite disposer de bâtiments durables et confortables et s'engager dans une démarche de haute qualité environnementale. Elle vise entre autres, les certifications et labels suivants qui se caractérisent par des niveaux d'exigences visant à satisfaire des critères environnementaux.

- En démarche HQE BD V4, niveau Excellent
- Certification BREEAM V6, niveau Very Good

Dans cette partie, nous nous proposons d'étudier les déperditions de l'ensemble du bâtiment $D_{tot\_bâti}$ (kW) sur une année moyennant certaines hypothèses. Nous considérerons que celles-ci sont dues :

- aux déperditions associées aux parois opaques $D_{tot\_bâti\_parois}$ (kW)
- aux déperditions par renouvellement d'air, $D_{tot\_bâti\_renouvellement}$ (kW)
- aux déperditions associées aux parois vitrées, $D_{tot\_bâti\_vitrées}$ (kW)
- aux déperditions dues aux ponts thermiques, $D_{tot\_bâti\_pt}$ (kW)

### Déperditions associées aux parois opaques

### Définition d'un Degré Jour Unifié (DJU)

Un Degré Jour Unifié (exprimé °C.jours) est calculé à partir des températures météorologiques extrêmes du lieu et du jour J :

- $T_{min}$ : température minimale du jour J mesurée à 2 mètres du sol sous abri et relevée entre J-1 (la veille) à 18h et J à 18h UTC (temps universel coordonné, en français)
- $T_{max}$ : température maximale du jour J mesurée à 2 mètres du sol sous abri et relevée entre J à 06h et J+1 (le lendemain) à 06h UTC.
- $T_s$ : température souhaitée dans le bâtiment fixée à 18 °C
- $T_m = \dfrac{T_{min}+T_{max}}{2}$ : température moyenne de la journée.

Celle-ci permet par la suite d'établir une estimation sur le besoin en chauffage (et/ou refroidissement) du bâtiment. La valeur ainsi calculée est exprimée en °C.jours **sur une année**.

Nous avons pour ce faire les données météorologiques reconstituées à partir d'années types disponibles recueillies auprès de la station la plus proche de la ville de Cachan. La constitution de ces années types de référence a été effectuée sur la base de fichiers annuels regroupant des données mesurées par Météo-France des périodes déterminées, disponibles en annexe 3.

### Méthodes de calcul dite « Méthode Météo »

Pour un calcul de déficits (chauffage) de température par rapport au seuil choisi :

$$T_s \le T_m \rightarrow \mathrm{DJU} = 0$$

$$T_s > T_m \rightarrow \mathrm{DJU} = (T_s - T_m) \times \text{Nombre de jours} = \Delta T \times \text{Nombre de jours}$$

Pour un calcul d'excédents (climatisation) de température par rapport au seuil choisi :

$$T_s \ge T_m \rightarrow \mathrm{DJU} = 0$$

$$T_s < T_m \rightarrow \mathrm{DJU} = (T_m - T_s) \times \text{Nombre de jours} = \Delta T \times \text{Nombre de jours}$$

**Q.1** Compléter « le Document réponse n°1 » fourni dans le document réponse et déterminer (par la méthode de calcul « météo »), le DJU (°C.jours) sur une année pour une période de chauffage de janvier à décembre. Nous prendrons l'hypothèse simplificatrice d'un chauffage continu à 18 °C toute l'année et justifierons les éventuelles hypothèses complémentaires.

**Q.2** Justifier à partir d'une analyse dimensionnelle la relation simple reliant l'énergie consommée $E_{consommée}$ (kWh/an) en fonction du coefficient global de transmission Up (W.m⁻²K⁻¹), la surface déperditive des parois extérieurs S (m²) et les DJU (°C.jours). Il faudra veiller à respecter l'homogénéité de la relation.

**Q.3** En déduire l'énergie consommée $E_{consommée}$ (kWh/an) pour le besoin en chauffage. Pour les besoins du calcul, nous prendrons un coefficient global de transmission Up = 0,5 W.m⁻²K⁻¹ de l'ensemble du bâtiment et une surface déperditive des parois extérieurs totale S = 6400 m². Nous prendrons DJU = 2500 °C.jours.

**Q.4** Quel aurait été le gain en énergie si Up = 0,4 W.m⁻²K⁻¹ ? En déduire le gain économique sur la base de 0,19 €/kWh.

**Q.5** Conclure sur les déperditions moyennes dues aux parois opaques $D_{tot\_bâti\_parois}$ (kW) sur une année. Nous considérerons que les déperditions thermiques sont homogènes sur les différents jours de l'année.

### Déperditions dues au renouvellement d'air

Le bâtiment est composé de trois laboratoires nécessitant une ventilation spécifique engendrant des déperditions thermiques complémentaires non négligeables, $D_{tot\_lab\_renouvellement}$ (kW). Celles-ci représentent à elles seules 6 % des déperditions totales moyennes dues aux renouvellements d'air de l'ensemble du bâtiment sur une année, $D_{tot\_bâti\_renouvellement}$ (kW).

Les surfaces des laboratoires sont explicitées ci-dessous :

- Labo de recherche_Lab_1 : 285,4 m².
- Espace expérimental Lab_2 : 347,5 m².
- Labo Hydraulique Lab_3 : 281,8 m².

Les pertes par renouvellement d'air peuvent être d'origine mécanique (une ventilation naturelle ou forcée) ou dues à des défauts d'étanchéité (infiltrations) de l'enveloppe, celles-ci seront négligées. On assimilera donc les pertes par renouvellement d'air aux pertes liées à la ventilation.

Le débit volumique de ventilation est évalué par le bureau d'étude à $Q_{ventilation} = 1{,}7\,\mathrm{m}^3/(\mathrm{h.m}^2)$ pour chacun des laboratoires. Nous donnons l'expression de la déperdition thermique par renouvellement d'air :

$$Dp_{lab_i}(W) = 0{,}34 \cdot Q_{ventilation} \cdot S_i \cdot \Delta T$$

- $\Delta T$, l'écart de température entre l'extérieur et la température intérieure souhaitée, 6 °C
- la constante 0,34 s'exprime en Wh/(K.m³)

**Q.6** Déterminer les déperditions par renouvellement d'air $Dp_{lab_i}$ (W) de chaque laboratoire.

**Q.7** En déduire la déperdition totale moyenne $D_{tot\_bâti\_renouvellement}$ (kW) due au renouvellement d'air pour l'ensemble du bâtiment sur une année.

### Déperditions associées aux parois vitrées

Les déperditions associées aux parois vitrées $D_{tot\_bâti\_vitrées}$ (kW) sont du même ordre de grandeur (représentent autant) que les déperditions associées aux parois opaques.

### Déperditions associées aux ponts thermiques

**Q.8** Décrire les deux types de ponts thermiques avec un exemple pour chacun des cas, après avoir défini le phénomène physique en question.

**Q.9** En considérant que les déperditions dues aux ponts thermiques $D_{tot\_Pt}$ (kW) représentent 10 % de la déperdition totale du bâtiment $D_{tot\_bâti}$ (kW), conclure sur la déperdition totale moyenne du bâtiment $D_{tot\_bâti}$ (kW) sur une année.

## III. ETUDE D'UNE PAROI OPAQUE

L'objectif de cette partie est de déterminer, moyennant certaines hypothèses simplificatrices, un paramètre déterminant pour le confort de l'occupant : la diffusivité thermique $\alpha$ exprimée en m².s⁻¹. Ce paramètre physique traduit la capacité d'une paroi (ou d'un isolant) à transmettre la chaleur d'une face à une autre.

La diffusivité sera d'autant plus faible que la chaleur aura du mal à traverser la couche isolante et vice versa. Ainsi, pour limiter considérablement l'impact de la chaleur et ses effets indésirables en fin de soirée, nous opterons pour un matériau au pouvoir de diffusivité faible.

L'étude s'articulera en deux temps : une phase dite stationnaire et une autre phase dite transitoire.

**Q.10** Rappeler les deux modes d'échange de chaleur en sus du rayonnement. Explicitez leur principe physique et la loi (relation liant le flux thermique aux autres paramètres physiques) qui les gouverne en explicitant les unités de chacun des termes.

### Etude de la phase stationnaire de la paroi multicouche

Dans ce qui suit, seuls les échanges conductifs seront pris en compte.

**Q.11** A partir des caractéristiques thermiques des composantes du MEXT10 - Pavillon Nord R+1 disponible en annexe 4, déterminer l'épaisseur nécessaire de l'isolant pour respecter les préconisations du bureau d'étude. Les résistances superficielles seront négligées. Nous opterons pour une valeur entière de l'épaisseur. Nous considérerons par ailleurs que l'épaisseur de l'isolant (donc du mur) reste inchangée pour la suite.

**Q.12** Cette épaisseur (de l'isolant) est-elle minimale, maximale ? Pourquoi ?

**Q.13** Quel est l'intérêt de la lame d'air ?

Nous nous proposons désormais d'étudier le profil de température au sein du mur MEXT10 - Pavillon Nord R+1 en régime stationnaire.

**Q.14** Proposer en justifiant pas à pas votre démarche, une relation entre la température $T_{int}$ (température côté intérieur) et $T_{ext}$ (température côté extérieur), l'épaisseur e du mur, abscisse x de la paroi, $T_s(x)$ (la température en régime stationnaire à l'abscisse x) à partir de l'équation de Fourier sans source de chaleur externe pour une paroi plane.

$$\frac{\partial\, T_s(x)}{\partial t} = \alpha \nabla^2 T_s(x)$$

Avec $\alpha$, la diffusivité thermique en m².s⁻¹

$\nabla^2 T$ le laplacien de T, traduisant la diffusion spatiale de la température en K.m⁻²

On donne de manière générale : $\nabla^2 T_s = \dfrac{\partial^2 T_s(x)}{\partial x^2} + \dfrac{\partial^2 T_s(x)}{\partial y^2} + \dfrac{\partial^2 T_s(x)}{\partial z^2}$

Nous nous proposons désormais d'étudier le profil de température $T_s(x)$ au sein du mur considéré.

**Q.15** Proposer de la même manière en justifiant pas à pas votre démarche, une relation entre le flux thermique $\varphi$ et les autres paramètres physiques du problème pour une paroi plane à partir de l'équation de la loi de Fourier.

$$\vec{\varphi} = -\lambda \Delta \vec{T}$$

- $\lambda$, la conductivité thermique du matériau en W.m⁻¹.K⁻¹
- $\vec{\varphi}$, le vecteur de densité de flux thermique en W.m⁻²

**Q.16** Que signifie d'un point de vue physique, le signe « - » dans l'équation de la loi de Fourier ?

**Q.17** Proposer un profil de température de l'ensemble du mur extérieur (approche multicouche). Nous prendrons pour les besoins du calcul, une température extérieure $T_{ext} = -5°\mathrm{C}$ et une température intérieure $T_{int} = 19°\mathrm{C}$. Nous garderons l'épaisseur de l'isolant trouvée à la question 11. Compléter « le Document réponse n°2 ».

### Etude de la paroi stationnaire de la paroi monocouche équivalente

Pour la détermination de la diffusivité thermique $\alpha$, il est nécessaire de modéliser la paroi multicouche ainsi étudiée par une paroi monocouche (une seule couche) d'épaisseur $e_{mur}$ inchangée, moyennant l'introduction d'une diffusivité thermique équivalente $\alpha_{eq}$.

L'équation de Fourier devient ainsi simplement :

$$\frac{\partial\, T_{s_{eq}}(x)}{\partial t} = \alpha_{eq} \nabla^2 T_{s_{eq}}(x)$$

Avec $\alpha_{eq}$, la diffusivité thermique en m².s⁻¹ de la paroi

$\nabla^2 T$ le laplacien de T, traduisant la diffusion spatiale de la température en K.m⁻²

**Q.18** Toujours en régime stationnaire, déterminer le profil de température $T_{s_{eq}}(x)$ avec les mêmes conditions aux limites pour la paroi monocouche d'épaisseur $e_{mur}$. Compléter le document réponse n°3 » en représentant, $T_s(x)$ et $T_{s_{eq}}(x)$.

### Etude de la phase transitoire

En réalité, (avec apport de chaleur ou non), le système (ici la paroi) met un certain temps à atteindre l'état stationnaire $T_{s_{eq}}(x)$ en passant par une phase dite transitoire. L'évolution de la nouvelle température se note avec la prise en compte de la dépendance temporelle notée, $T(x,t)$. Une première approche consiste à apporter un élément correctif $\theta(x,t)$ à la fonction stationnaire $T_{s_{eq}}(x)$ précédemment établie de sorte que :

$$T(x,t) = T_{s_{eq}}(x) + \theta(x,t)$$

avec

$$\theta(x,t) = \sum_{n=1}^{\infty} a_n \, e^{-\alpha_{eq}\left(\dfrac{n\pi}{e}\right)^2 t} \sin\left(\dfrac{n\pi x}{e}\right)$$

Avec $\alpha_{eq}$, la diffusivité thermique de la paroi monocouche en m².s⁻¹

$a_n$ est une fonction qui dépend de la variable n (inversement proportionnelle)

**Q.19** Discuter de manière qualitative de la nouvelle évolution de la température $T(x,t)$ en fonction de $n$ (mode de diffusion).

**Q.20** Vérifier les conditions aux bords de $T(x,t)$

Pour la suite, nous considérerons que les conditions initiales sont également satisfaites de sorte que :

$$T(x, t = 0) = T_{int}$$

$$T(x, t \rightarrow \infty) = T_{s_{eq}}(x)$$

**Q.21** Vérifier que $\theta(x,t)$ est bien solution de l'équation de Fourier sans source de chaleur externe pour une paroi plane.

**Q.22** Déterminer l'expression de $\theta(x,t)$ pour le premier mode n = 1.

On donne $a_1 = \dfrac{48}{\pi}$.

Pour le mode n=1, le graphique « profil de température de la paroi monocouche $\theta(x,t)$ » est donné en annexe 5.

**Q.23** En déduire en exploitant le graphique, le coefficient de diffusivité thermique équivalente $\alpha_{eq}$ de la paroi.

On définit le temps caractéristique $\tau_1$, le temps de décroissance d'un facteur $e$ de l'amplitude pour le mode 1 tel que :

$$\tau_1 = \frac{1}{\alpha_{eq}}\left(\frac{e_{mur}}{\pi}\right)^2$$

**Q.24** En déduire le temps caractéristique en jours de la paroi pour le mode 1.

L'annexe 6 fournit l'évolution de la température $T(x,t)$ pour différents temps, en mode 1.

**Q.25** Par simple lecture graphique, donner une estimation du temps (ordre de grandeur) nécessaire pour que le système atteigne le régime stationnaire (modèle monocouche). Exprimer cette durée en fonction de $\tau_1$.

## IV. ETUDE D'UNE POUTRE CONTINUE

Nous nous proposons désormais d'étudier la poutre continue du niveau RDC haut situé en file 2 de « La Fabrique » (voir annexes 7, 7 bis).

**Q.26** Déterminer à partir de l'annexe 8, les valeurs des charges CP (charges permanentes) et CE (charge d'exploitation) d'exploitation en kN/m².

*Note : Pour simplifier les calculs, on prendra la charge d'exploitation la plus représentative de la zone concernée.*

La règlementation aux Eurocodes impose une pondération aux état limites ultimes (ELU) sous la forme 1.35CP+1,5CE (la version normative étant 1.35G+1,5Q).

**Q.27** Déterminer la valeur de la charge répartie pondéré p'$_{Elu}$ en kN/m², en déduire la charge linéique p$_{Elu}$ en kN/m que supporte la poutre.

Pour la suite, nous retiendrons la valeur p$_{Elu}$ = 31 kN/m.

La poutre (seule sans chargement) peut être modélisée suivant le schéma ci-dessous (la justification n'est pas demandée).

Figure n°3. Modélisation de la poutre continue sans chargement.

Schéma. Poutre continue sur quatre appuis A, B, C, D.

- travée AB : $L_{AB} = 4{,}3\,\mathrm{m}$
- travée BC : $L_{BC} = 7{,}5\,\mathrm{m}$
- travée CD : $L_{CD} = 3{,}4\,\mathrm{m}$

**Q.28** Déterminer le degré d'hyperstaticité, en déduire les inconnues hyperstatiques (le calcul n'est pas demandé)

**Q.29** Citez un avantage d'une structure hyperstatique dans le cas de la poutre continue.

**Q.30** Retrouver en vous appuyant sur l'annexe 9, la relation fondamentale entre le moment fléchissant $M(x_i)$ et l'effort tranchant $V(x_i)$

Pour la suite, on considérera, $M_c = -120{,}48$ kN.m.

**Q.31** En utilisant le théorème des trois moments, déterminer la valeur du moment au point B, noté $M_B$ en vous appuyant sur les annexes 9 et 10. Cette étape nécessite au préalable le calcul des rotations dans les travées isostatiques. (La méthode n'est pas imposée).

**Q.32** En déduire dans l'ordre, l'épure du moment fléchissant M(x), de l'effort tranchant V(x). Les équations doivent être explicitées pour chaque travée.

**Q.33** Déterminer enfin les réactions d'appuis $R_A$, $R_B$, $R_C$ et $R_D$ de la poutre hyperstatique respectivement des appuis A, B, C, D.

Nous nous proposons désormais de déterminer l'expression de la déformation au milieu de la travée BC pouvant être modélisée comme suit :

Figure n°4. Modélisation de la travée BC sous chargement.

Schéma. Travée sur deux appuis, portée $L = 7{,}5\,\mathrm{m}$, charge répartie notée « P flèche », moment $M_b$ à gauche et moment $M_c$ à droite.

**Q.34** Déterminer l'expression littérale de la flèche $\delta_f$ au milieu de la travée BC en vous appuyant sur l'annexe 10 en fonction de $P_{flèche}$, $M_b$, $M_c$ et $EI_z$.

### Etude du Poteau P0

L'étude porte désormais sur le poteau P0, situé en file B2, voir annexes 11 et annexe 7 bis.

Nous considérerons dans la partie qui suit une compression centrée de valeur $P_v = 220\,\mathrm{kN}$. Pour le besoin de l'exercice, on prendra un poteau doublement articulé dans les deux sens.

**Q.35** Qu'est-ce que le phénomène de flambement ? Expliquez le phénomène physique.

Le calcul du flambement théorique requiert la connaissance de la force critique d'Euler (bien que d'autre approche existe).

**Q.36** A quoi correspond cette force (l'expression n'est pas demandée). Peut-on l'atteindre en pratique et pourquoi ?

**Q.37** Que se passe t'il si la compression n'est pas centrée du point de vue des sollicitations ?

**Q.38** L'énoncé précise des conditions d'appuis similaires dans les deux sens. Qu'est-ce que cela signifie et pourquoi est-il important de le mentionner ?

D'un point de vue réglementaire, le calcul au flambement d'un poteau en béton est complexe et se fait en deux étapes :

- Détermination ou non de la prise en compte des effets du second ordre
- Calcul au flambement avec (ou non) la prise en compte de ces effets (qui ne fera pas l'objet de cette partie)

En effet, sous l'effet d'une compression, la charge axiale $P_v$ interagit avec le déplacement latéral $\Delta$, ce qui introduit un moment de flexion supplémentaire $M_2 = P_v \Delta$ dans le poteau. Ce moment de flexion augmente les contraintes internes et diminue la capacité portante. L'effet « $P_v \Delta$ » rend le poteau plus sensible au flambement.

Figure n°5. Mise en évidence des effets du second ordre.

Schéma. Poteau de hauteur L, charge $P_v$, déplacement latéral $\Delta$, moments en pied. Trois diagrammes de moment, légendes en anglais :

- First-order moment, $M_1 = P_1 L$
- Second-order moment, $M_2 = P_1 \Delta$
- Linearised second-order moment, $M_2 = P_1 \Delta$

**Q.39** Evaluer en vous référant à l'annexe 12, la prise en compte des effets du second ordre. Le poids propre du poteau sera négligé compte tenu des efforts.

## V. Confort de l'habitat

La durée de réverbération, notée $T_{rev}$ exprimée en secondes, est définie comme étant le temps nécessaire pour que le niveau sonore en un point décroisse de 60 dB après extinction de la source.

**Q.40** En quoi la durée de réverbération est importante du point de vue de l'ambiance ?

Le bureau d'étude a opté pour des plafonds dalles minérales de type AMF Thermatex Acoustic (Knauf AMF).

Figure. Visuels du produit : logotype KNAUF, mention AMF THERMATEX Acoustic ; photographie d'un plafond à dalles minérales et luminaires.

Les performances d'absorption acoustique $\alpha_p$ par bande d'octave du plafond de type AMF Thermatex Acoustic (Knauf AMF) sont données dans le tableau ci-dessous.

Figure n°6. Coefficient d'absorption $\alpha_p$

| Fréquence (Hz) | 125 | 250 | 500 | 1000 | 2000 | 4000 |
| --- | --- | --- | --- | --- | --- | --- |
| Alpha Sabine ($\alpha$) | 0,5 | 0,45 | 0,60 | 0,85 | 0,95 | 0,95 |

**Q.41** Pourquoi les coefficients $\alpha_p$ varient en fonction des fréquences ? Citez un phénomène physique mis en jeu.

Pour remédier à cela, les industriels déclarent leurs produits sur la base d'un indice d'absorption pondéré notée $\alpha_w$.

**Q.42** Déterminer le coefficient d'absorption pondérée $\alpha_{w\_dalle}$ des dalles minérales de type AMF Thermatex Acoustic (Knauf AMF). Après le premier calcul de déviation, on pourra directement apporter une correction imposée à -0,3. Il faut pour ce faire, dans l'ordre chronologique :

- Prendre connaissance de l'annexe 13
- Compléter le document réponse n°4 en traçant la courbe jaune (absorption acoustique $\alpha_p$)
- Evaluer la déviation (1ère itération) sur le document réponse n°5
- Tracer la nouvelle courbe de référence corrigée sur le document réponse n°4 (correction de -0,3) et calculer la nouvelle correction (2ème déviation) sur le document réponse n°5
- Si celle-ci est conforme (inférieure à 0,1), en déduire $\alpha_{w\_dalle}$ sinon apporter une nouvelle correction (3ème déviation) de -0,35 à la courbe de référence et recalculer la déviation sur le document réponse n°5
- En déduire $\alpha_{w\_dalle}$

Nous nous proposons désormais de déterminer le temps de réverbération $T_{rev}$ du bureau d'enseignant FI05-1M. Celui-ci est donné par :

$$T_{rev} = \frac{0{,}16 V}{\sum \alpha_i S_i}$$

- $\alpha_i$, le coefficient d'absorption acoustique du matériau considéré
- $S_i$ la surface du matériau considéré m²
- $V$ le volume de la pièce m³

Le CCTP impose un sol souple appelé « linoléum » dont le coefficient d'absorption est de $\alpha_{w\_sol} = 0{,}05$.

**Q.43** Comment interpréter physiquement ce coefficient d'absorption (est-il conséquent ou non), en d'autres termes, comment réagit le matériau vis-à-vis des ondes sonores ?

Pour les besoins du calcul, nous négligerons l'absorption du sol $\alpha_{w\_sol}$, des murs/plafond $\alpha_{w_{mur/plafond}}$ (seule l'absorption acoustique $\alpha_{w\_dalle}$ sera prise en compte) et les salles seront supposées vides.

**Q.44** Déterminer, vis-à-vis de l'absorption acoustique $\alpha_{w\_dalle}$, le critère que doit vérifier les dalles du bureau des enseignants au regard de l'objectif règlementaire (annexes 14, 15). En conclure sur le choix du bureau d'étude.

La surface couverte moyenne par une personne dont le coefficient d'absorption $\alpha_{per} = 0{,}7$ est de 0,5 m².

**Q.45** Quel serait le nouveau temps de réverbération de la salle, lorsque celle-ci est comble (30 personnes au sein du local bureau enseignant) ?

**Q.46** Nous souhaitons opter pour un temps de réverbération optimal pour une salle comble de la forme $T_{optimal} = \beta V^{1/3}$ en remplaçant le linoléum par un autre matériau absorbant dont le coefficient est $\alpha_{w\_new}$. Montrer que :

$$\alpha_{w\_new} = \alpha_{w\_dalle} + \frac{0{,}16}{S_{new}} V^{2/3} \left(\frac{1}{\beta} - \frac{V^{1/3}}{T_{rev}}\right)$$

On remarquera que $S_{new} = S_{dalle}$ (la surface de la dalle reste inchangée)

## VI. Etude de fondation

Nous nous proposons désormais de nous intéresser à la fondation de type superficielle au pied du poteau considéré.

Le Bâtiment « Recherche » présente au niveau du rez-de-chaussée un laboratoire qui amplifie considérablement la descente de charge justifiée par la prise en compte des bancs d'essai de travaux pratiques avec prise en compte de multiples charges ponctuelles sur la plancher bas.

Une étude complète de descente de charge estime la charge (que l'on supposera parfaitement centrée), que doit supporter la fondation superficielle à $Q = 190\,\mathrm{t}$ (y compris le poids propre de la semelle).

**Q.47** Rappeler en quelques lignes les différents types de fondations ?

La reconnaissance du terrain et l'identification des caractéristiques mécaniques des différentes couches de sol ont été réalisées à l'aide d'essais in-situ dont les résultats sont disponibles en annexe 16. Nous ne nous soucierons pas de la position de la nappe.

Les essais révèlent les caractéristiques suivantes :

### Remblais et sols remaniés

A partir du terrain naturel (la tête de sondage est située à 62.5 NGF), une multitude de sondages ont été effectués afin d'apprécier la qualité du sol.

Ces derniers mettent en évidence des Remblais et de la Terre végétale composés d'argile limono-sableuse marron brun avec des cailloux sur des épaisseurs moyennes de 0,5 m.

### Eboulis de pente

Sous-les Remblais/sols remaniés, les sondages ont mis en évidence une grave sableuse argileuse marron vers un sable argileux.

Le bureau d'étude préconise un ancrage d'au moins 0,5 m dans les Eboulis de pente, au-delà du fond de fouille. Pour les besoins du calcul, nous partirons sur une assise de fondation ancrée **à 60.66 NGF**. La pression admissible $q_u$ (MPa) est donnée par :

$$q_u = K_p p_{le}^{*} + \gamma D$$

- $q_u$, contrainte (pression) admissible MPa
- $K_p$, facteur de portance, fixé à 0,85
- $p_{le}^{*}$, la pression limite équivalente en MPa
- $\gamma D$, contrainte totale au niveau de la fondation après achèvement des travaux, négligeable dans notre cas d'étude

$$p_{le}^{*} = p_{le}^{*}(z_e) \text{ avec } z_e = D + \frac{2}{3} B$$

**Q.48** Déterminer en s'appuyant sur les annexes 16 et 17, la pression limite $p_{le}^{*}$ sous fondation. Nous partirons sur l'hypothèse d'une semelle carrée d'une surface $S = 3{,}24\,\mathrm{m}^2$.

**Q.49** Evaluer finalement le risque de rupture de la fondation avec un coefficient de sécurité de $F = 2$. Conclure.

On donne : $F = \dfrac{Q_{adm}}{Q}$ (le rapport entre la charge admissible et la charge réelle que supporte la fondation)

**Q.50** En conclure sur une solution définitive pour les dimensions de la fondation.

Fin de l'épreuve

## Page intercalaire

Page sans énoncé. Mention en marge : IMPRIMERIE NATIONALE - 26 1149 - D'après documents fournis.

## Annexe 1

Annexe 1. Vue panoramique, façade nord.

Photographie de chantier. Cartouches et flèches lisibles : Gymnase ; Bâtiment « La Fabrique » ; Extension.

## Annexe 2

Annexe 2. Vue façade nord 2.

Deux photographies. La vue du haut porte un cartouche « Extension » avec une flèche vers la toiture en cours. Enseigne ESTP lisible sur les deux vues.

## Annexe 3

Environnementale et thermique

Annexe 3. Données météorologiques.

Graphique. Titre : Températures. Période 1991-2020. Axe des abscisses : Mois, de 1 à 12. Axe des ordonnées : Température °C, gradué de 0 à 30. Légende : Température max °C (courbe rouge) ; Température min °C (courbe bleue). Valeurs annotées sur les points :

| Mois | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Température max (°C) | 6,8 | 8 | 11,9 | 15,4 | 18,8 | 22,1 | 24,6 | 24,6 | 20,7 | 15,8 | 10,4 | 7,2 |
| Température min (°C) | 1,9 | 1,8 | 3,9 | 6 | 9,4 | 12,5 | 14,4 | 14,2 | 11,3 | 8,5 | 4,8 | 2,4 |

## Annexe 4

Etude d'une paroi opaque

Annexe 4. Composition du mur extérieur pavillon nord 10 et exigences du cahier des charges.

Exigences de résistance thermique R (m².K/W) :

| | MEXT09 | MEXT10 | MEXT11 | MEXT13 |
| --- | --- | --- | --- | --- |
| R (m².K/W) | > 4 | > 5 | > 10 | > 6 |

Composition MEXT10 :

| Composante | Epaisseur (cm) | λ W/(m.K) |
| --- | --- | --- |
| Brique pleine | 15 | 1 |
| Air | 2 | 0,025 |
| Laine de roche | à définir | 0,036 |
| Béton plein armé | 20 | 2,5 |

## Annexe 5

Annexe 5. Profil de température de la paroi monocouche équivalente $\theta(x,t)$.

Graphique. Titre : θ(t) mode 1. Axe des abscisses : TEMPS (s), gradué de 0 à 60 000. Axe des ordonnées : ln θ(t), gradué de 2,50 à 2,68. Trois points alignés sur une droite décroissante, lus sur la grille au voisinage de (0 s ; 2,66), (10 000 s ; 2,63) et (50 000 s ; 2,52).

## Annexe 6

Annexe 6. Profil de température de la paroi monocouche équivalente $T_s(x,t)$.

Graphique. Axe des abscisses : EPAISSEUR PAROI (M), de 0,00 à 0,60. Axe des ordonnées : Profil de température de la paroi Ts(x,t), en °C. Les courbes partent d'un point commun annoté −5,0 et se rejoignent en un point commun annoté 19,0.

Légende :

- Ts°C stationnaire éq
- T °C mode 1, $t = 10^{4}\,\mathrm{s}$
- T °C mode 1, $t = 5\cdot 10^{4}\,\mathrm{s}$
- T °C mode 1, $t = 1\cdot 10^{5}\,\mathrm{s}$
- T °C mode 1, $t = 5\cdot 10^{5}\,\mathrm{s}$

Valeurs annotées lisibles sur les courbes : 23,7 ; 22,1 ; 20,5 ; 15,6 ; 14,2 ; 13,6 ; 13,2 ; 12,7 ; 12,3 ; 11,0 ; 9,8 ; 6,0 ; 4,8 ; 2,8 ; 1,9 ; ainsi que −5,0 et 19,0.

## Annexe 7

Etude d'une poutre continue

Annexe 7. Plan niveau RDC Haut.

Plan. Plan d'étage du bâtiment, avec un cartouche « Zone d'étude » pointant une aile. Le reste des cotes et libellés de locaux de ce plan réduit n'est pas retranscrit : ils ne sont pas lisibles à l'échelle de la page.

## Annexe 7 bis

Annexe 7 bis. Plan niveau RDC Haut.

Plan. Extrait de la zone d'étude. Files A, B, C, D et trames 1, 2, 3, 4.

Cotes d'entre-axes lisibles :

- file D–C : 3,40
- file C–B : 7,50
- file B–A : 4,30
- cote 6,13 dans la travée du haut
- cote 6,48 le long de la file A, entre les trames 1 et 2
- entre trames : 2,12 ; 2,60 ; 2,62 ; 3,06
- cote 2,15 en rive gauche basse

Annotations lisibles :

- Poteau P0, 0,5×0,5 m (file B, vers la trame 2)
- Poteau P1, 0,5×0,5 m (file B, vers la trame 4)
- hauteur sous poutre : 6,62 m (plusieurs travées)
- hauteur sous poutre : 3,65 m (local en rive, côté escalier)
- 62,08 NGF (dans ce local)
- escalier et mobilier (tables) dans le local de rive

## Annexe 8

Annexe 8. Charges d'exploitation (CE) et permanentes (CP) RDC haut (niveau R+1).

Plan. Plan de charges d'exploitation, cartouche « Zone d'étude », mention en marge « Charges d'exploitation - R+1 ».

Légende lisible :

| Trame | Charge |
| --- | --- |
| hachures vertes | CE = 100 daN/m² |
| hachures bleues | CE = 250 daN/m² |
| hachures magenta | CE = 350 daN/m² |
| hachures cyan | CE = 400 daN/m² |
| croisillons bleus | CE = 500 daN/m² |
| croisillons magenta | CE = 1000 daN/m² |

La zone d'étude est entourée sur l'aile du plan. Les hachures de chaque local ne sont pas redessinées.

Plan. Charges permanentes, même emprise, mention en marge « Charges permanentes - R+1 », cartouche « Zone d'étude ».

Légende lisible :

| Trame | Charge |
| --- | --- |
| triangles magenta | CP = 100 daN/m² |
| quadrillage cyan | CP = 250 daN/m² |
| briques vertes | CP = 250 daN/m² |
| hexagones cyan | CP = 350 daN/m² |
| étoiles vertes | CP = 750 daN/m² |

## Annexe 9

Etude d'une poutre continue

Annexe 9. Equations des trois moments.

Schéma. Poutre continue avec N appuis. Travées i−1, i, i+1, portées $l_i$, appuis $a_{i-1}$, $a_i$, $a_{i+1}$. Travée de référence isostatique : moments $M_{i-1}$ et $M_i$, rotations $\omega'_i$ et $\omega''_i$.

Poutre continues avec N appuis

$$M_{i-1} L_i + 2 M_i (L_{i+1} + L_i) + M_{i+1} L_{i+1} = 6 EI (\omega'_{i+1} - \omega''_i)$$

$\omega'_{i+1}$ : la rotation de la travée i+1 pour l'appui gauche dans la travée isostatique associée

$\omega''_i$ : la rotation de la travée i pour l'appui droite dans la travée isostatique associée

$$M(x_i) = m(x_i) + M_{i-1}\left(1 - \frac{x_i}{L_i}\right) + M_i\left(\frac{x_i}{L_i}\right)$$

$$V(x_i) = v(x_i) + \frac{M_{i-1} - M_i}{L_i}$$

$$R_i = v_{g,i} - v_{d,i}$$

$v_{d,i}$ réaction d'appui à droite de l'appui(i) dans la struture isostatique

$v_{g,i}$ réaction d'appui à gauche de l'appui(i) dans la struture isostatique

## Annexe 10

Annexe 10. Intégrale de Mohr.

Tableau des intégrales de MOHR :

$$\int_0^L m_i(x) \times m_j(x)\, dx = L M_i M_j X$$

avec $X$ = valeur lue dans le tableau.

Les diagrammes en tête de colonne sont ceux de $m_j(x)$, de gauche à droite : rectangle de hauteur $M_j$ et de base $L$ ; triangle de hauteur $M_j$ à gauche et de base $L$ ; trapèze de hauteurs $M_j$ et $\varphi M_j$ et de base $L$ ; parabole de hauteur $M_j$ et de base $L$ ; quart de parabole de hauteur $M_j$ et de base $L$ ; courbe de hauteur $M_j$ et de base $L$ ; triangle de hauteur $M_j$, de base $L$, sommet à l'abscisse $\beta L$ ; triangle de hauteur $M_j$, de base $L$, sommet à l'abscisse $L/2$.

Les diagrammes en tête de ligne sont ceux de $m_i(x)$ : rectangle $M_i$, $L$ ; triangle $M_i$ à gauche ; triangle $M_i$ à droite ; trapèze $M_i$ à $\psi M_i$ ; triangle de sommet à l'abscisse $\alpha L$ ; triangle de sommet à $L/2$.

| $m_i(x)$ \ $m_j(x)$ | rectangle | triangle à gauche | trapèze $\varphi$ | parabole | quart de parabole | courbe | triangle $\beta L$ | triangle $L/2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| rectangle $M_i$ | $1$ | $\dfrac{1}{2}$ | $\dfrac{1+\varphi}{2}$ | $\dfrac{2}{3}$ | $\dfrac{2}{3}$ | $\dfrac{1}{3}$ | $\dfrac{1}{2}$ | $\dfrac{1}{2}$ |
| triangle à gauche | $\dfrac{1}{2}$ | $\dfrac{1}{3}$ | $\dfrac{2+\varphi}{6}$ | $\dfrac{1}{3}$ | $\dfrac{1}{4}$ | $\dfrac{1}{12}$ | $\dfrac{2-\beta}{6}$ | $\dfrac{1}{4}$ |
| triangle à droite | $\dfrac{1}{2}$ | $\dfrac{1}{6}$ | $\dfrac{1+2\varphi}{6}$ | $\dfrac{1}{3}$ | $\dfrac{5}{12}$ | $\dfrac{1}{4}$ | $\dfrac{1+\beta}{6}$ | $\dfrac{1}{4}$ |
| trapèze $\psi$ | $\dfrac{1+\psi}{2}$ | $\dfrac{2+\psi}{6}$ | $\dfrac{2+\varphi+\psi+2\varphi\psi}{6}$ | $\dfrac{1+\psi}{3}$ | $\dfrac{3+5\psi}{12}$ | $\dfrac{1+3\psi}{12}$ | $\dfrac{(2-\beta)+\psi(1+\beta)}{6}$ | $\dfrac{1+\psi}{4}$ |
| triangle $\alpha L$ | $\dfrac{1}{2}$ | $\dfrac{2-\alpha}{6}$ | $\dfrac{(2-\alpha)+\varphi(1+\alpha)}{6}$ | $\dfrac{1+\alpha-\alpha^2}{3}$ | $\dfrac{3+3\alpha-\alpha^2}{12}$ | $\dfrac{3\alpha+(1-\alpha)^2}{12}$ | si $\alpha>\beta$ : $\dfrac{1-(1-\alpha)^2-\beta^2}{6\alpha(1-\beta)}$ ; si $\alpha<\beta$ : $\dfrac{1-(1-\beta)^2-\alpha^2}{6\beta(1-\alpha)}$ | si $\alpha>\dfrac{1}{2}$ : $\dfrac{3-4(1-\alpha)^2}{12\alpha}$ ; si $\alpha<\dfrac{1}{2}$ : $\dfrac{3-4\alpha^2}{12(1-\alpha)}$ |
| triangle $L/2$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1+\varphi}{4}$ | $\dfrac{5}{12}$ | $\dfrac{17}{48}$ | $\dfrac{7}{48}$ | si $\beta<\dfrac{1}{2}$ : $\dfrac{3-4\beta^2}{12(1-\beta)}$ ; si $\beta>\dfrac{1}{2}$ : $\dfrac{3-4(1-\beta)^2}{12\beta}$ | $\dfrac{1}{3}$ |

Dans le tableau, $M_i$, $M_j$ sont les extremums des fonctions $m_i(x)$ et $m_j(x)$. Ils sont à prendre en valeurs algébriques. Les coefs. $\psi$ et $\varphi$ sont algébriques.

## Annexe 11

Annexe 11. Elévation du poteau P0.

Plan. Coupe / élévation selon les files A, B, C, D. Cote verticale lisible : 6,60.

Niveaux lisibles :

- Niveau Max PLU
- Niveau 04 - Toiture
- Niveau 03 : 74,24
- Niveau 02 : 70,61
- Niveau 01 : 66,98
- Mezzanine lab : 63,44
- Niveau 00 Haut : 62,90
- Niveau 00 Labo HR : 61,00
- Niveau 00 Atelier : 60,55
- Niveau 00 bas : 59,56

Les cotes NGF secondaires, en plus petit sous chaque libellé, ne sont pas toutes lisibles et ne sont pas retranscrites.

## Annexe 12

Annexe 12. Prise en compte des effets du second ordre.

$$\lambda = \frac{L_{cr}}{i} \quad \text{et} \quad i = \sqrt{\frac{I}{S}}$$

Avec S la section du poteau

$$\lambda_{lim} = \frac{20 \cdot A \cdot B \cdot C}{\sqrt{n}}$$

$$A = 0{,}7 \quad ; \quad B = 1{,}1 \quad ; \quad C = 1$$

$$n = \frac{P_v}{S f_{cd}}$$

avec :

$$f_{cd} = \frac{f_{ck}}{\gamma_c}$$

$$f_{ck} = 20\,\mathrm{MPa}$$

$$\gamma_c = 1{,}5$$

Critère de prise en compte des effets du second ordre :

- $\lambda < \lambda_{lim}$ non prise en compte des effets du second ordre
- $\lambda > \lambda_{lim}$ prise en compte des effets du second ordre

Longueur de flambement $L_{cr}$ d'une barre comprimée

Figure. Cinq schémas de barre comprimée, longueurs de flambement lisibles : $L_{cr} = L$ ; $L_{cr} = 0{,}7L$ ; $L_{cr} = 0{,}5L$ ; $L_{cr} = 2L$ ; dernier cas scindé en deux hauteurs $0{,}5L$ et $0{,}5L$, avec $L_{cr} = 0{,}5L$.

## Annexe 13

Annexe 13. Confort de l'habitat.

### Détermination de $\alpha_w$

L'indice pondéré $\alpha_w$ n'est pas une moyenne arithmétique des $\alpha_p$. C'est une valeur unique calculée selon une méthode normalisée (ISO 11654) en comparant les valeurs de l'absorption pratiques $\alpha_p$ mesurées en laboratoires (en jaune) à **une courbe de référence (en noir)**. Elle s'exécute en 4 étapes :

- La première étape consiste à reporter les coefficients à mesurer $\alpha_p$ sur la courbe de référence (voir document réponse n°4). Celle-ci constituera la courbe jaune.
- La seconde étape consiste à déterminer les déviations par octave (en rouge). Pour une fréquence donnée, une déviation est obtenue par **différence entre la courbe noir et la courbe jaune**. Celle-ci est :
  - défavorable lorsque, la valeur mesurée **est inférieure** à la courbe de référence.
  - favorable lorsque la valeur mesurée **est supérieure** à la courbe de référence. (voir graphe ci-dessous)

**La méthode ne comptabilise que les déviations défavorables.**

- La troisième étape consiste à sommer les déviations défavorables par bande d'octave comme suit :

Figure. Courbe d'absorption. Axe des abscisses : Frequency (Hz), repères 125, 250, 500, 1000, 2000, 4000. Axe des ordonnées : sound absorption coefficient, de 0,2 à 1. Courbe jaune : « $\alpha_p$ practical absorption ». Courbe noire : « Reference curve ». Déviations annotées : 0,04 ; 0,14 ; 0,21 ; 0,17. Mention : Sum of unfavourable deviations = 0,66.

- La dernière étape consiste à translater la courbe de référence par pas de 0,05 (autant de fois que nécessaire) **afin que la somme précédemment calculée n'excède pas 0,1**.

Figure. Même type de graphe. Mention : Reference curve shifted down by 0,05. Valeurs annotées sur les courbes : 0,75 ; 0,95 ; 0,95 ; 0,85. Courbe jaune : « $\alpha_p$ practical absorption ».

Le coefficient pondéré $\alpha_w$ se lit alors **sur la courbe de référence corrigée, pour la bande d'octave à 500 Hz**.

Figure. Lecture de $\alpha_w$ à 500 Hz (trait pointillé horizontal et vertical). Déviations annotées : 0,06 et 0,02. Mention : Final sum of unfavourable deviations = 0,08. Courbe jaune : « $\alpha_p$ practical absorption ». Courbe noire : « Reference curve ».

## Annexe 14

Bâtiment 2 : La Fabrique

Annexe 14. Objectif pour le calcul du temps de réverbération.

| Locaux meublés non occupés | Objectif réglementaire | Objectif HQE – Classe C | Objectif retenu : Durée de réverbération moyenne [500-1000-2000] Hz ou AAE |
| --- | --- | --- | --- |
| Hall et autres circulations horizontales de V < 250 m³ espaces capables | Tr ≤ 1,2 s si V ≤ 512 m³ | Non visé | AAE ≥ 0,5 × S (surface au sol) |
| Bureaux individuels : bureau de la direction, bureaux de passage | 0,4 s ≤ Tr ≤ 0,8 s | Tr > 0,7 s | Tr ≤ 0,8 s |
| Bureaux collectifs : bureaux des enseignants permanents | 0,4 s ≤ Tr ≤ 0,8 s | 0,5 s ≤ Tr ≤ 0,6 s | Tr ≤ 0,6 s |
| Salles de réunion cloisons fixes : salles de travail petits groupes 6 pers. | 0,4 s ≤ Tr ≤ 0,8 s | 0,4 s ≤ Tr ≤ 0,8 s | 0,4 s ≤ Tr ≤ 0,8 s |
| Sanitaires | 0,4 s ≤ Tr ≤ 0,8 s | - | 0,4 s ≤ Tr ≤ 0,8 s |
| Salles d'enseignement ou de TP V ≤ 250 m³ : Espace de cours MIS, CHC, MTEG, MOGI, salles de cours VAE (FC-17) | 0,4 s ≤ Tr ≤ 0,8 s | 0,4 s ≤ Tr ≤ 0,8 s | 0,4 s ≤ Tr ≤ 0,8 s |
| Salles d'enseignement ou de TP V > 250 m³ : Espace de cours MOGI, AMEC, espace expérimental HR-07 et LH-04, labo de recherche transversale HR-08, ateliers 1 et 2 | 0,6 s ≤ Tr ≤ 1,2 s | 0,6 s ≤ Tr ≤ 1,2 s | 0,6 s ≤ Tr ≤ 1,2 s |
| Espaces ouverts V < 250 m³ : Bureaux des directeurs pédagogiques, administration bureaux repartis en open-space, bureau partagé multiphysique, espace numérique, espace de travail collaboratif, bureau partagé | 0,4 s ≤ Tr ≤ 0,8 s | 0,6 s ≤ Tr ≤ 0,8 s | 0,6 s ≤ Tr ≤ 0,8 s |
| Espaces ouverts V > 250 m³ : Bureau partagé matériaux pour la construction, systèmes numériques, coworking | 0,6 s ≤ Tr ≤ 1,2 s | 1,0 s ≤ Tr ≤ 1,2 s | 1,0 s ≤ Tr ≤ 1,2 s |

BAT B2 : circulations horizontales et espaces capables des niveaux 01, 02 et 03, sanitaires, bureaux de passages, bureaux de dir. Pédagogiques, salle de travail, bureaux administration, bureaux direction, bureaux enseignants, bureaux partagés (X3), labos de recherche inter-thématique, espace expérimental HR-07, espace réunion, espace numérique/ collaboratif, espace bureau, ateliers 1 et 2, salle des impressions, vestiaires.

## Annexe 15

Annexe 15. Bureau des enseignants niveau R+1.

Plan. Plan du niveau, avec un extrait agrandi du local. Dans l'extrait, libellés lisibles : FI05-1M ; Bur enseignant ; 16,1 m² ; HSP : 3,1 m. Une flèche relie l'extrait au local correspondant sur le plan d'ensemble. Les autres libellés de locaux du plan d'ensemble ne sont pas lisibles à l'échelle de la page.

## Annexe 16

Etude de fondation

Annexe 16. Reconnaissance terrain sondage SP18.

Coupe de sondage. En-tête lisible :

- SOLPROJET
- SONDAGE SP18
- Client : ESTP
- Chantier : CACHAN (94)
- Dossier : E23-5369
- Date : 04/10/2023
- Echelle 1/100
- Profondeur : 22,47 m
- Z : 62,70 m
- Inclinaison : 0,0 deg
- Logic Ingénierie - GéoGraph Pro
- Page 1/2

Colonnes : Cote (m), Profondeur (m), Lithologie, Pf* (MPa), Pl* (MPa), Em (MPa). L'échelle des cotes va de 62 à 43. Numéros d'échantillons de 0 à 20.

Lithologie, de haut en bas :

- Remblais de sable limoneux marron grisâtre à cailloux et débris divers brique, épaisseur 0,60 m
- Grave sableuse +/- argileuse marron, épaisseur 2,20 m
- Sable +/- argileux gris jaune vert pâle, épaisseur 5,30 m
- Marne calcaire, épaisseur 12,20 m
- Calcaire à marne calcaire beige avec passages glauconieux et marneux plus tendre

Valeurs lues de haut en bas (un triplet par essai) :

| Pf* (MPa) | Pl* (MPa) | Em (MPa) |
| --- | --- | --- |
| 0,58 | 1,13 | 11,6 |
| 0,52 | 0,92 | 10,8 |
| 0,73 | 1,33 | 15,1 |
| 0,76 | 1,37 | 16,4 |
| 0,81 | 1,51 | 19,3 |
| 0,79 | 1,47 | 16,2 |
| 0,98 | 1,73 | 21,8 |
| 0,94 | 1,71 | 22,2 |
| 1,44 | 2,68 | 34,3 |
| 1,38 | 2,57 | 31,0 |
| 1,42 | 2,70 | 31,5 |
| 1,59 | 2,92 | 36,2 |
| 1,63 | 2,88 | 33,7 |

## Annexe 17

Annexe 17. Détermination de $p_{le}^{*}$.

Schéma. Semelle de largeur B encastrée à la profondeur D. À droite, diagramme de pression en fonction de la profondeur z : pressions $p_{le}^{*}$ et $p_l^{*}$, cote $1{,}5 B$ sous la base, et cote $\dfrac{2}{3} B$ sur le fuseau de pression.

## Documents réponses

Cartouche d'identification (modèle CMEN-DR v2 CEXATECH) : Nom de famille, Prénom(s), Numéro Inscription, Né(e) le, Concours / Examen, Section/Spécialité/Série, Epreuve, Matière, Session.

Consignes du cartouche :

- Remplir soigneusement, sur CHAQUE feuille officielle, la zone d'identification en MAJUSCULES.
- Ne pas signer la composition et ne pas y apporter de signe distinctif pouvant indiquer sa provenance.
- Numéroter chaque PAGE (cadre en bas à droite de la page) et placer les feuilles dans le bon sens et dans l'ordre.
- Rédiger avec un stylo à encre foncée (bleue ou noire) et ne pas utiliser de stylo plume à encre claire.
- N'effectuer aucun collage ou découpage de sujets ou de feuille officielle. Ne joindre aucun brouillon.

**DOCUMENTS REPONSES**

**À RENDRE EN FIN D'ÉPREUVE**

Renseigner le cartouche d'identification : une feuille dont l'entête n'a pas été intégralement renseigné, ne sera pas prise en compte.

### Feuille à cadre

Mention : NE RIEN ECRIRE DANS CE CADRE. Le reste de la feuille est barré d'une grande croix. Aucun autre texte.

### Document réponse n°1

ETUDE THERMIQUE

Document réponse n°1. Calcul du DJU sur une année.

Tableau à remplir. Colonnes : janvier, février, mars, avril, mai, juin, juillet, août, septembre, octobre, novembre, décembre, et une case TOTAL DJU.

Lignes :

- $T_{max}$ (°C)
- $T_{min}$ (°C)
- $T_m$ (°C)
- $T_s$ (°C)
- $\Delta T$ (°C)
- DJU (°C.J) chauffage

### Document réponse n°2

Document réponse n°2. Profil de température multicouche en régime stationnaire.

Graphique vierge. Titre : Profil de température $T_s(x)$ en régime stationnaire : Modèle multicouche. Axe des abscisses : EPAISSEUR PAROI (m), de 0,00 à 0,60. Axe des ordonnées : température (°C), repères −5, 0, 5, 10, 15, 20.

### Documents réponses (second cahier)

Même cartouche d'identification et mêmes consignes que ci-dessus.

**DOCUMENTS REPONSES**

**À RENDRE EN FIN D'ÉPREUVE**

Renseigner le cartouche d'identification : une feuille dont l'entête n'a pas été intégralement renseigné, ne sera pas prise en compte.

### Document réponse n°3

Mention : NE RIEN ECRIRE DANS CE CADRE.

Document réponse n°3. Profil de température monocouche équivalent en régime stationnaire.

Graphique vierge. Titre : Profil de température $T_{seq}(x)$ en régime stationnaire : Modèle monocouche. Axe des abscisses : EPAISSEUR PAROI (M), de 0,00 à 0,60. Axe des ordonnées : température (°C), repères −5, 0, 5, 10, 15, 20.

### Document réponse n°4

Confort de l'habitat

Document réponse n°4. Détermination de $a_w$.

Graphique. Titre : Détermination de $a_w$. Axe des abscisses : Bande d'octave (Hz), repères 0, 500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500. Axe des ordonnées : Coefficient $\alpha$, repères de 0,30 à 1,05. Courbe noire légendée « Courbe de référence iso 11654 ». Valeurs annotées sur la courbe : 0,8 et 0,9 ; plateau à 1.

### Document réponse n°5

Document réponse n°5. Itération.

Tableau à remplir. Colonnes : bande d'octave (Hz) 125, 250, 500, 1000, 2000, 4000, puis Déviation et Conformité ?

Lignes :

- #N/A
- Courbe de référence iso 11654
- Coefficient mesurée $\alpha_p$
- Déviation (1ère itération sans correction)
- Correction de -0,3 de la courbe de référence
- Déviation (2ème itération avec correction -0,3)
- Correction de -0,35 de la courbe de référence
- Déviation (3ème itération avec correction -0,35)

Certaines cases de la colonne Déviation / Conformité et de la ligne #N/A sont noircies sur l'original.
