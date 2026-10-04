# Copie — Sciences industrielles de l'ingénieur

Concours Commun INP (épreuve mutualisée avec e3a-Polytech), session 2026 — filière PSI
Barges «Interceptor» : nettoyer les rivières pour protéger les océans

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document est donc rédigé à partir du seul sujet et du programme officiel de
sciences industrielles de l'ingénieur de la filière PCSI-PSI (arrêté 2021) : c'est une copie, non un
corrigé officiel. Aucune statistique, aucune attente et aucune citation ne sont attribuées à un jury :
le troisième bloc de chaque question est un commentaire du correcteur, fondé sur le programme et
sur les pièges intrinsèques de la question.

**Note de lecture.** Le sujet renvoie douze fois à un Document Réponse (DR, 12 pages) qui n'est pas
reproduit dans l'énoncé de 16 pages. Les questions Q22, Q25, Q26 et Q35 reposent sur la lecture de
tracés portés par ce DR. Elles sont traitées ici en explicitant intégralement le protocole de mesure
attendu et en poussant l'exploitation aussi loin que les données de l'énoncé le permettent; les valeurs
qui ne peuvent provenir que d'un relevé sur le DR sont annoncées comme telles et jamais inventées.
Toutes les autres questions, y compris Q11, Q18, Q24 et Q34 qui demandent un tracé sur le DR,
sont traitées complètement, les figures étant redessinées ici.

**Thème et fil directeur.** Le sujet suit une barge «Interceptor» de l'amont vers l'aval du problème
industriel : où l'implanter (partie II, vision par réseau de neurones et mécanique des fluides), comment
extraire les déchets (partie III, dimensionnement puis asservissement du convoyeur), comment les
répartir sans coucher la barge (partie IV, hydrostatique et commande séquentielle de la navette),
et comment alimenter le tout (partie V, bilan énergétique). Le fil conducteur est un unique cahier
des charges chiffré, décliné en exigences SysML : $Q_{d} = 24 kg \cdot s^{-1}$, erreur statique $\leq 0,01 m \cdot s^{-1}$,
marge de phase $\geq 45^{\circ}$, $t_{r5\%} \leq 5 s$, assiette $\leq 0,5^{\circ}$. Chaque partie se referme sur la validation ou
l'invalidation d'une de ces exigences.

**Carte stratégique.** Le sujet compte 38 questions réparties en six parties, sans barème communiqué.
Sa structure impose trois remarques.
— Le sujet est très fortement chaîné dans la partie III. Q5 fournit $V_{lim}$, Q6 en tire $\omega_{m}$, Q7 en tire
$J_{D}$, Q10 à Q12 construisent $C_{Req}$, Q13 l'équation de mouvement et Q14 la validation du moteur.
Une erreur de facteur $k$ ou $R_{m}$ se propage sur dix questions. Heureusement l'énoncé donne les
deux valeurs de contrôle ( $J_{D} = 10^{-2} kg \cdot m^{2}$ et $C_{Req} = -6,7 N \cdot m$) : il faut s'en servir comme
d'un test, et non les recopier.
— Les questions d'analyse (Q1, Q4, Q9, Q23, Q32, Q38) valent autant que les calculs. Elles ne
demandent aucun développement long mais une conclusion argumentée, appuyée sur un chiffre
du sujet. Ce sont les questions les plus rentables et les plus souvent bâclées.
— Deux questions sont autonomes et peuvent être traitées tout de suite : Q33 (cinématique de
la navette, indépendante de tout ce qui précède) et Q37 (bilan énergétique). Q34 (diagramme
d'états) ne demande que la lecture attentive du texte de la sous-partie IV.2.
Les calculatrices sont interdites : toutes les applications numériques de ce sujet ont été calibrées
pour tomber juste ( $4$ m de brin, $100 rad \cdot s^{-1}$, $10^{-2} kg \cdot m^{2}$, $0,5 m \cdot s^{-1}$). Un résultat qui ne tombe
pas rond signale presque toujours une erreur.

## Partie I — Présentation de l'ONG « The Ocean Cleanup »

**Question 1**

**Stratégie.** La question est une question de lecture : les deux secteurs et les coûts indirects doivent
être tirés du paragraphe et non d'une culture générale. Le paragraphe cite explicitement quatre
conséquences; on les rattache à des secteurs économiques et on distingue soigneusement coût direct
(dépense engagée) et coût indirect (perte de valeur subie ailleurs).

**Rédaction.** Le paragraphe mentionne la «mortalité accrue dans toute la chaîne alimentaire marine
du plancton aux grands prédateurs» et les «pollutions chimique et visuelle des côtes et des plages».
Deux secteurs économiques des États côtiers sont donc directement impactés :
— **la pêche et l'aquaculture** : l'effondrement de la ressource halieutique et la contamination des
produits de la mer réduisent les volumes débarqués et leur valeur marchande;
— **le tourisme littoral** : plages souillées, pollution visuelle et interdictions de baignade détournent
la fréquentation, donc l'hôtellerie, la restauration et la plaisance.
Exemples de coûts indirects supportés par la société :
— coût du nettoyage récurrent des plages et des ports, à la charge des collectivités;
— coûts de santé publique liés aux micro et nanoplastiques (le paragraphe cite l'augmentation des
risques de cancers et les perturbateurs endocriniens) : dépenses de soins, arrêts de travail;
— dépréciation du foncier littoral et perte de recettes fiscales associées;
— surcoût de traitement de l'eau et des captages, et perte de valeur des labels environnementaux
(pavillons, aires marines protégées).
L'étude Deloitte citée juste après chiffre l'ensemble à environ $19$ milliards de dollars pour $87$ pays
côtiers en 2018.

**Commentaire du correcteur.** Deux écueils. Le premier est de citer des secteurs absents du
paragraphe (transport maritime, énergie offshore) : la question dit « à la lecture du paragraphe
précédent », c'est une consigne, pas une formule de style. Le second est de confondre coût direct et
coût indirect : le ramassage des déchets sur la plage est une dépense directe de la collectivité; la
baisse de fréquentation touristique qu'ils provoquent est le coût indirect. Deux secteurs et deux ou
trois exemples suffisent : la question est courte, la réponse doit l'être.
## Partie II — Implantation des « Interceptor »

**Question 2**

**Stratégie.** Le vocabulaire attendu est celui du programme : « régression et classification, apprentissages supervisé et non supervisé », « phases d'apprentissage et d'inférence ». Le point décisif est
que les 1272 images ont été étiquetées par des volontaires : c'est la définition même de l'apprentissage supervisé. La valeur numérique se lit sur la courbe d'extrapolation de la figure 4 à l'abscisse $20$
(milliers d'objets).

**Rédaction.** Les données d'entraînement sont constituées de paires (image de rivière, image étiquetée par des boîtes rectangulaires entourant les déchets plastiques) : la sortie attendue est donc
connue pour chaque entrée. Il s'agit d'un **apprentissage supervisé**, et la tâche réalisée est une
classification (plastique / non plastique) assortie d'une détection de zones. La première phase de
création du modèle, celle où les poids et les biais du réseau de neurones sont ajustés sur ces données
étiquetées, est la **phase d'apprentissage** (ou d'entraînement).

Sur la figure 4, les points mesurés vont de $49 \%$ pour $2000$ objets à $59 \%$ pour $10000$ objets;
l'extrapolation prolonge la courbe en saturation. À $20000$ objets on lit une ordonnée comprise entre
$62$ et $64 \%$ :

apprentissage supervisé; phase d'apprentissage; rappel maximal espéré $\approx 63 \% (\pm1$ point$)$

La courbe est franchement saturée : doubler l'échantillon de $10000$ à $20000$ objets ne fait gagner
que $3$ à $4$ points de rappel. $\square$

$100$

$80$
)% lecture : $20000$ objets $\rightarrow 63 \%$
( $60$
le
p
ap $40$
R mesures (figure 4)
$20$ extrapolation
inspection visuelle humaine (55 %)
$0$
$0 2 4 6 8 10 12 14 16 18 20 22 24$
Taille de l'échantillon (nombre d'objets, en milliers)

**Figure 1** – Lecture de la figure 4 : le rappel sature vers $63$– $64 \%$. La détection automatique ne
dépasse l'inspection visuelle par des volontaires ( $55 \%$) que de huit points, mais elle fonctionne en
continu et sans main-d'œuvre.

**Commentaire du correcteur.** Trois pièges. (i) Répondre «apprentissage profond» ou «réseau de
neurones» : ce sont des réponses à une autre question, celle posée porte sur le type d'apprentissage, et
l'étiquetage impose « supervisé ». (ii) Lire la courbe au niveau du dernier point mesuré ( $59 \%$) plutôt
que sur l'extrapolation : l'énoncé demande explicitement $20000$ objets, abscisse située dans la zone
en pointillés. (iii) Annoncer un rappel de $100 \%$ atteignable en augmentant l'échantillon : la courbe
montre une asymptote horizontale nettement inférieure à $70 \%$, l'augmentation du seul volume de
données ne suffit pas — ce que l'énoncé confirme aussitôt en changeant d'autres paramètres.

**Question 3**

**Stratégie.** Même vocabulaire de programme : après la phase d'apprentissage vient la phase d'inférence, où le modèle figé produit des prédictions sur des données jamais vues. La justesse se calcule
à partir de la diagonale de la matrice de confusion, en prenant garde à identifier correctement vrais
positifs et vrais négatifs.

**Rédaction.** Les 200 images sont labellisées mais n'ont pas servi à l'apprentissage : le modèle, dont
les poids sont désormais fixés, est utilisé en prédiction. C'est la **phase d'inférence** (phase de test
/ de validation).
La matrice de confusion se lit ainsi : les prédictions correctes sont les couples (prédit, réel)
identiques, soit $90$ plastiques bien prédits (vrais positifs) et $46$ non-plastiques bien prédits (vrais
négatifs). Les erreurs sont $38$ faux positifs et $26$ faux négatifs. Le total vaut bien $90+38+26+46 =$
$200$.
justesse $= \frac{V P + V N}{total} = \frac{90 + 46}{200} = \frac{136}{200} = 0,68.$

phase d'inférence $;$ justesse $= 68 \%$

On peut vérifier au passage la cohérence avec la question précédente : le rappel de cet essai vaut
$V P/(V P + FN) = 90/116 \approx 78 \%$, supérieur aux $63 \%$ de la figure 4 — c'est bien l'effet des «
autres paramètres » annoncés par l'énoncé. $\square$

**Commentaire du correcteur.** L'erreur classique est de sommer la mauvaise diagonale, ou de
confondre justesse et rappel : la justesse pondère les deux classes, le rappel ne regarde que les
plastiques réels. Une seconde erreur consiste à écrire $90/200$ en oubliant les vrais négatifs. Enfin,
la valeur $68 \%$ n'est pas anodine : c'est exactement la « valeur de référence rivière A » tracée en
pointillés sur la figure 5, ce qui doit servir de contrôle et sera utilisé en Q4.

**Question 4**

**Stratégie.** Il faut faire parler la figure 5, courbe par courbe, en comparant à la valeur de référence
$68 \%$ obtenue en Q3 sur la rivière A. Deux lectures sont attendues : la performance à $0$ donnée
additionnelle (généralisation pure) et l'effet de l'ajout de quelques données locales.

**Rédaction.** Relevés (figure 5). Sans aucune donnée issue de la nouvelle rivière, la justesse du
modèle appris sur la rivière A tombe à $55 \%$ (D), $46 \%$ (C), $44 \%$ (B) et même $20 \%$ (E), très en
deçà de la référence $68 \%$. Un modèle entraîné sur une seule rivière ne se transporte donc pas : les
conditions de prise de vue, la turbidité, la nature des déchets végétaux diffèrent d'un site à l'autre.
Dès que l'on injecte des données de la rivière testée, la justesse remonte fortement et immédiatement : $50$ images suffisent pour faire passer E de $20$ à $42 \%$, D de $55$ à $60 \%$, B et C à $50 \%$. À $200$
images, D atteint $70 \%$, c'est-à-dire dépasse la référence. Au-delà, le gain sature : C plafonne vers
$57 \%$ et B vers $54 \%$ entre $600$ et $1800$ images.

Oui : l'exploitation des données des 5 rivières est indispensable. Un modèle mono-rivière ne
généralise pas (20 à 55 % contre 68 %). Un complément local de 50 à 200 images étiquetées
suffit à récupérer l'essentiel de la performance, l'ajout de données au-delà étant inutile.

Conséquence industrielle : à chaque nouvelle implantation, il faut prévoir une courte campagne
d'étiquetage local (quelques centaines d'images), et non un réentraînement massif. Mais la saturation
de B et C sous la référence montre que la généralisation reste partielle : la performance ne sera pas
identique sur tous les sites. $\square$

**Commentaire du correcteur.** La question demande de « conclure » : une réponse qui se contente
de décrire les courbes sans trancher ne répond pas. Deux pièges de lecture : l'axe des abscisses n'est
pas linéaire ( $0$, $50$, $200$, $600$, $1800$), il ne faut donc pas parler de pente; et les courbes D et E
s'arrêtent respectivement à $200$ et $50$, il ne faut pas leur attribuer de valeurs au-delà. Enfin, il est
essentiel de raccrocher la comparaison à la valeur $68 \%$ calculée en Q3 — c'est le seul point de repère
quantitatif disponible.

## Partie III — Extraction de déchets de la rivière

**III.1 — Dimensionnement de la motorisation du convoyeur**

**rouleau moteur,** $R_{m} = 0,1$ **m**

$\vec{z}_{c} V_{lim} \vec{y}_{c}$

$\vec{y}_{c}$

**déchets,** $M_{D} = 100$ **kg au total**
$h = 2$ **m**
$\vec{z}_{0}$

$\alpha = 30^{\circ}$
$\vec{y}_{0}$
$\vec{x}_{0}$ **(sortant)**

$L_{c} = h/sin\alpha = 4$ **m**

**Figure 2** – Paramétrage du convoyeur (figure 9 de l'énoncé, redessinée). Le brin utile mesure
$L_{c} = h/sin\alpha = 4$ m; les déchets y sont répartis, de masse totale maximale $M_{D}$, et remontent à la
vitesse $V_{lim}$ portée par $\vec{y}_{c}$.

**Question 5**

**Stratégie.** L'exigence 2.1 porte sur un débit massique : il faut relier une vitesse à un débit, donc
passer par la masse linéique de déchets sur la chaîne. La seule donnée qui la fixe est $M_{D}$, masse
maximale portée par le convoyeur, répartie sur la longueur du brin; cette longueur se déduit de $h$
et $\alpha$ par la figure 9.

**Rédaction.** La partie utile de la chaîne relie le rouleau immergé au rouleau moteur situé à la
hauteur $h$, avec une inclinaison $\alpha$ : sa longueur vaut

$L_{c} = \frac{h}{sin\alpha}.$

La masse maximale de déchets présente sur le convoyeur est $M_{D}$ ; en régime établi, en supposant la
répartition uniforme sur le brin, la masse linéique vaut $\lambda = M_{D}/L_{c}$. Un point du brin avançant à la
vitesse $V$ , la masse franchissant la section de sortie pendant $dt$ est $\lambda V dt$ : le débit massique extrait
vaut
$Q = \lambda V = \frac{M_{D} sin\alpha}{h} V.$

L'exigence 2.1 impose $Q \geq Q_{d}$ pour la charge maximale admissible $M_{D}$, d'où la vitesse minimale

$V_{lim} = \frac{Q_{d} h}{M_{D} sin\alpha}$ soit $V_{lim} = \frac{24 \times 2}{100 \times 0,5} = \frac{48}{50} = 0,96 m \cdot s^{-1}.$

La valeur retenue par l'énoncé pour la suite, $V_{lim} = 1 m \cdot s^{-1}$, majore bien ce minimum : l'exigence
2.1 est satisfaite avec $4 \%$ de marge. $\square$

**Commentaire du correcteur.** Le piège central est de croire que le débit est $M_{D} \times V$ ou $M_{D}/V$ :
une analyse dimensionnelle règle la question ( $Q$ en $kg \cdot s^{-1}$ impose une masse par unité de longueur
multipliée par une vitesse). Le second piège est de prendre $h$ pour la longueur du brin : le convoyeur

est incliné à $30^{\circ}$, sa longueur vaut le double de la hauteur. Enfin, il faut bien comprendre le sens de
$M_{D}$ : ce n'est pas la masse extraite par seconde mais la masse présente sur le tapis, ce qui en fait
une contrainte de charge et non de débit — c'est le rapport des deux qui donne la vitesse.

**Question 6**

**Stratégie.** On remonte la chaîne cinématique de la chaîne du convoyeur vers l'arbre moteur :
roulement sans glissement de la chaîne sur le rouleau moteur, puis rapport de réduction. Le rapport
$k$ étant négatif, il faut fixer explicitement une convention d'orientation avant de donner un résultat
numérique, sous peine d'obtenir un couple résistant de signe faux en Q12.

**Rédaction.** Convention. On oriente $\omega_{m} > 0$ dans le sens qui fait monter le tapis; le rapport
$k = \omega_{r}/\omega_{m} = -1/10$ traduit alors la seule inversion de sens introduite par le réducteur, et la vitesse
dlaevlaalecuhraî $C$ ne, co $=$ m$-$ pt $6$ é$,$ e $7$ pNo $\cdot$ smitidvoenmneénetpsaerloln'én $\vec{y}_{c}$ o,nvcaé.ut $V = \vert k\vert R_{m} \omega_{m}$. Ce choix sera validé en Q12 par
$Req$
La chaîne est entraînée sans glissement par le rouleau moteur de rayon $R_{m}$ tournant à $\omega_{r}$ :
$V = R_{m} \vert\omega_{r}\vert$, et $\vert\omega_{r}\vert = \vert k\vert\omega_{m}$. Donc

$V_{lim} = \vert k\vert R_{m} \omega_{m} =\Rightarrow \omega_{m} = \frac{V_{lim}}{\vert k\vert R_{m}}$

$\omega_{m} = \frac{1}{\times 0,1} = \frac{1}{10^{-2}} = 100 rad \cdot s^{-1}.$
$\frac{1}{10}$

Soit, en tours par minute, $\omega_{m} = 100 \times \frac{60}{2\pi} \approx 9,5 \cdot 10^{2}$ tr/min : une vitesse très ordinaire pour un

moteur à courant continu. $\square$

**Commentaire du correcteur.** Trois erreurs guettent. La première est d'utiliser le diamètre au
lieu du rayon, ce qui fait un facteur $2$. La deuxième est d'appliquer $k$ à l'envers ( $\omega_{m} = k V/R_{m}$) : $k$
est défini comme $\omega_{r}/\omega_{m}$, le réducteur réduit donc la vitesse, et l'arbre moteur doit tourner dix fois
plus vite que le rouleau. La troisième est de manipuler le signe de $k$ sans avoir posé de convention :
le signe n'a de sens qu'une fois les axes de rotation orientés, ce qui n'est pas fait par l'énoncé. Poser
la convention explicitement en une phrase coûte une ligne et sécurise six questions.

**Question 7**

**Stratégie.** Les déchets sont entraînés en translation rectiligne par rapport au support de guidage :
leur énergie cinétique est celle d'un point matériel de masse $M_{D}$. On l'exprime ensuite en fonction
de $\omega_{m}$ par la relation cinématique de Q6, ce qui fait apparaître l'inertie équivalente ramenée sur
l'arbre moteur.

**Rédaction.** L'ensemble $D$ des déchets, de masse $M_{D}$, est solidaire du tapis : tous ses points ont
la même vitesse $V \vec{y}_{c}$ par rapport au support $(0)$, il s'agit d'un mouvement de translation. D'après le
théorème de Koenig appliqué à un mouvement de translation (ou directement, tous les points ayant
la même vitesse) :
$E_{c}(D/0) = \frac{1}{2} M_{D} V^{2}.$

En reportant $V = \vert k\vert R_{m}\omega_{m}$ :

$E_{c}(D/0) = \frac{1}{2} M_{D} (\vert k\vert R_{m})^{2} \omega_{m}(t)^{2} = \frac{1}{2} J_{D} \omega_{m}(t)^{2}$ avec $J_{D} = M_{D} (k R_{m})^{2}$

$J_{D} = 100 \times \bigl(\frac{1}{10} \times 0,1\bigr)^{2} = 100 \times (10^{-2})^{2} = 100 \times 10^{-4} = 1 \cdot 10^{-2} kg \cdot m^{2}.$

On retrouve exactement la valeur annoncée par l'énoncé, ce qui valide la chaîne Q5–Q7. On remarquera que $J_{D}$ est quatre fois plus petit que l'inertie à vide $J_{e} = 4 \cdot 10^{-2} kg \cdot m^{2}$ : c'est la mécanique
du convoyeur, non son chargement, qui domine l'inertie ramenée. $\square$

**Commentaire du correcteur.** Le carré est ici l'unique difficulté : $J_{D}$ fait intervenir $(kR_{m})^{2}$ et
non $kR_{m}$. Écrire $J_{D} = M_{D}kR_{m}^{2}$ ou $M_{D}R_{m}^{2}$ est l'erreur la plus fréquente sur ce type de réduction
d'inertie. Deuxième point : les déchets sont en translation, ils n'ont pas de moment d'inertie propre
à faire intervenir — parler de $\frac{1}{2}J\omega^{2}$ pour les déchets eux-mêmes est un contresens cinématique.
L'énoncé fournissant $J_{D}$, il faut absolument vérifier son propre résultat contre cette valeur et signaler
l'accord.

**Question 8**

**Stratégie.** Question de cours d'une ligne : puissance d'une action mécanique extérieure appliquée
à un solide en rotation autour d'un axe fixe.

**Rédaction.** L'action du moteur sur son rotor se réduit à un couple $C_{m}(t)$ porté par l'axe de
rotation; le rotor tourne à la vitesse $\omega_{m}(t)$ autour de ce même axe. La puissance développée est le
comoment du torseur d'action et du torseur cinématique, soit ici simplement

$P_{mot}(t) = C_{m}(t)\omega_{m}(t)$

exprimée en watts avec $C_{m}$ en $N \cdot m$ et $\omega_{m}$ en $rad \cdot s^{-1}$. $\square$

**Commentaire du correcteur.** Rien à démontrer, mais deux précautions à ne pas omettre :
préciser que le couple et la vitesse sont portés par le même axe (sans quoi seul le produit scalaire
des vecteurs intervient), et ne pas introduire ici de rendement — la question demande la puissance
de l'action du moteur, pas la puissance utile en sortie de réducteur.

**Question 9**

**Stratégie.** L'énoncé impose le découpage : deux sous-ensembles, deux arguments distincts. Pour
les pièces en rotation, l'argument est cinématique (centre d'inertie fixe). Pour la boucle chaîne +
tapis, l'argument est de conservation de la distribution de masse : c'est un système déformable dont
le centre d'inertie ne bouge pourtant pas.

**Rédaction.** La puissance de la pesanteur sur un ensemble matériel $\Sigma$ de masse $m$ et de centre
d'inertie $G$ dans son mouvement par rapport à $(0)$ vaut $P = P\vec \cdot V\vec (G \in \Sigma/0) = -mg \vec{z}_{0}\cdot V\vec (G \in \Sigma/0)$.

(i) Moteur, réducteur, rouleaux. Chacun de ces solides est en rotation autour d'un axe fixe par
rapport au support de guidage $(0)$, et chacun est de révolution autour de cet axe : son centre d'inertie
appartient à l'axe, donc reste fixe dans $(0)$. Ainsi $V\vec (G \in S/0) = \vec0$ et $P = 0$ pour chaque solide,
donc pour leur réunion.
(ii) Chaîne et tapis. L'ensemble est déformable : ce n'est pas un solide, et l'argument précédent
ne s'applique pas. Mais la chaîne est une boucle fermée qui défile sur elle-même à vitesse uniforme :
à chaque instant, la distribution de masse de la boucle dans le référentiel lié à $(0)$ est identique à
elle-même (un maillon qui quitte une position est remplacé par le maillon suivant, de même masse,
dans la même position). Le centre d'inertie $G_{ct}$ de l'ensemble chaîne + tapis est donc fixe dans $(0)$,
d'où $V\vec (G_{ct}/0) = \vec0$ et $P = 0$.

Autrement dit, à chaque élément de masse $dm$ qui monte sur le brin supérieur à la vitesse $V \vec{y}_{c}$
correspond, sur le brin de retour, un élément de même masse qui descend à $-V \vec{y}_{c}$ : les puissances
$\mp dmg V sin\alpha$ se compensent exactement.

$P_{pes}($ système à vide$) = 0$

$\square$

**Commentaire du correcteur.** L'erreur de fond est d'invoquer pour la chaîne le même argument
que pour les rouleaux (« le centre de gravité est fixe car c'est une rotation ») : la chaîne n'est
pas un solide indéformable et ne tourne pas autour d'un axe. Il faut nommer la raison correcte —
invariance temporelle de la distribution de masse, ou compensation brin montant / brin descendant.
Inversement, il ne faut pas conclure trop vite que « la pesanteur ne travaille jamais sur un système
fermé » : la question suivante montre justement que ce n'est plus vrai dès qu'un flux de matière
traverse le système.

**Question 10**

**Stratégie.** La compensation invoquée en Q9 tombe pour les déchets : ils montent, ils ne redescendent pas. Il reste donc une puissance non nulle, celle qui remonte $M_{D}$ le long de la pente. Le
calcul est un simple produit scalaire, à condition d'exprimer $\vec{y}_{c}$ dans la base $(\vec{y}_{0},\vec{z}_{0})$.

**Rédaction.** D'après la figure 9, $\vec{y}_{c} = cos\alpha\vec{y}_{0} + sin\alpha\vec{z}_{0}$. Les déchets, de masse totale $M_{D}$, se
déplacent tous à $V\vec = V_{lim} \vec{y}_{c}$ par rapport à $(0)$. Leur poids vaut $-M_{D}g \vec{z}_{0}$, d'où

$P_{pes}(D) = (-M_{D}g \vec{z}_{0}) \cdot (V_{lim} \vec{y}_{c}) = -M_{D} g V_{lim} (\vec{z}_{0} \cdot \vec{y}_{c})$

et comme $\vec{z}_{0} \cdot \vec{y}_{c} = sin\alpha$ :

$P_{pes}(D) = -M_{D} g V_{lim} sin\alpha P_{pes}(D) = -100 \times 10 \times 1 \times 0,5 = -5,0 \cdot 10^{2} W.$

La puissance est négative : la pesanteur s'oppose à la montée des déchets, c'est bien une action
résistante que le moteur devra vaincre. $\square$

**Commentaire du correcteur.** Le signe est ici le seul enjeu, et il n'est pas cosmétique : c'est lui
qui rendra $C_{Req}$ négatif en Q12. Deuxième piège, $cos\alpha$ au lieu de $sin\alpha$ : la projection à faire est celle
de la vitesse sur la verticale, c'est-à-dire la vitesse d'ascension, qui vaut $V sin\alpha$. Un contrôle physique
immédiat : à $\alpha = 0$ (convoyeur horizontal) la pesanteur ne doit rien coûter, ce que $sin\alpha$ donne bien
et $cos\alpha$ non. Enfin, le régime est supposé permanent (le convoyeur est chargé en permanence de
$M_{D}$) : la puissance calculée est celle du régime de charge maximale, pas une moyenne.

**Question 11**

**Stratégie.** L'énoncé impose l'ordre : tracer $F\vec_{T}$, puis déterminer $F\vec_{N}$ par un isolement, puis en
déduire la puissance. $F\vec_{T}$ se trace en premier parce que sa direction (opposée au glissement) et sa
norme ( $f \Vert F\vec_{N}\Vert$, loi de Coulomb en glissement) se déduisent de $F\vec_{N}$ déjà tracé. L'isolement à faire est
celui que l'énoncé désigne : le morceau de tapis avec les déchets dessus, à masse de tapis négligeable,
en mouvement rectiligne uniforme.

**Rédaction.** Tracé. Le tapis glisse sur le support de guidage à la vitesse $V\vec ($ tapis$/0) = V_{lim} \vec{y}_{c}$. Les
lois de Coulomb en situation de glissement donnent une composante tangentielle opposée à cette
vitesse de glissement, de norme $f \Vert F\vec_{N}\Vert$ :

$F\vec_{T} = -f \Vert F\vec_{N}\Vert \vec{y}_{c}.$

Sur le schéma du DR, $F\vec_{T}$ se trace donc au point $A$, selon $-\vec{y}_{c}$ (vers le bas de la pente), avec une
longueur égale à $f = 0,2$ fois celle de $F\vec_{N}$, c'est-à-dire un cinquième de la flèche déjà tracée.

$\vec{z}_{c}$
$\vec{y}_{c}$

$F\vec_{N} = M_{D}g cos\alpha \vec{z}T_{\vec{c}} =$ **(8** $T$ **66** $\vec{y}_{c}$ **N)**

$V_{lim}\vec{y}_{c}$
**déchets** $M_{D}$
**su** $\vec$ **pport de guidage** $(0)$
$F_{T} A$
$f F_{N} = 173$ **N**

$\frac{\alpha}{-M_{D}g\vec z_{0} (1000 N)}$

**Figure 3** – Isolement du morceau de tapis chargé des déchets (question 11). La masse du tapis
étant négligée et l'action de la chaîne étant portée par $\vec{y}_{c}$, la projection de l'équilibre dynamique sur
$\vec{z}_{c}$ ne fait intervenir que $F\vec_{N}$ et le poids. L'échelle des flèches est respectée : $F\vec_{T}$ vaut un cinquième
de $F\vec_{N}$.

Détermination de $F\vec_{N}$. On isole $\Sigma = \{$ morceau de tapis $+$ déchets qu'il porte $\}$. Bilan des actions
extérieures :
— pesanteur : $-M_{D}g \vec{z}_{0}$ (masse du tapis négligée devant $M_{D}$, hypothèse de l'énoncé);
— action du support de guidage : $F\vec_{N} + F\vec_{T}$, avec $F\vec_{N} = F_{N} \vec{z}_{c}$ et $F\vec_{T}$ porté par $\vec{y}_{c}$ ;
— action de la chaîne : $T \vec{y}_{c}$ (hypothèse de l'énoncé).
Le mouvement de $\Sigma$ par rapport au référentiel galiléen lié à $(0)$ est une translation rectiligne uniforme (vitesse $V$ constante) : l'accélération est nulle. Le principe fondamental de la dynamique en
résultante donne $\sum^{lim}F\vec_{ext} = \vec0$. Projetons sur $\vec{z}_{c}$, direction sur laquelle ni $F\vec_{T}$ ni $T\vec$ n'ont de composante :

$-M_{D}g (\vec{z}_{0} \cdot \vec{z}_{c}) + F_{N} = 0, \vec{z}_{0} \cdot \vec{z}_{c} = cos\alpha,$ d'où $F\vec_{N} = M_{D} g cos\alpha \vec{z}_{c}$

$\sqrt{3}$
$\sqrt{3} 2$
$F_{N} = 100 \times 10 \times = 500 \approx 8,7 \cdot 10 N.$
$2$

Puissance de l'action de frottement. L'action tangentielle $F\vec_{T}$ s'applique sur le tapis qui se déplace
à $V_{lim}\vec{y}_{c}$ dans $(0)$; la composante normale, orthogonale à la vitesse, ne travaille pas :

$P_{frot} = \Bigl(F\vec_{N} + F\vec_{T}\Bigr) \cdot V_{lim}\vec{y}_{c} = -f F_{N} V_{lim} =\Rightarrow P_{frot} = -f M_{D} g V_{lim} cos\alpha$

$\sqrt{3}$
$\sqrt{3} 2$
$P_{frot} = -0,2 \times 100 \times 10 \times 1 \times = -100 \approx -1,7 \cdot 10 W.$
$2$
Puissance négative, comme il se doit pour un frottement. $\square$

**Commentaire du correcteur.** Quatre pièges. (i) Projeter le poids avec $sin\alpha$ au lieu de $cos\alpha$ :
la normale au plan incliné fait l'angle $\alpha$ avec la verticale, donc $\vec{z}_{0} \cdot \vec{z}_{c} = cos\alpha$. (ii) Faire intervenir
la tension de chaîne dans l'équation en $\vec{z}_{c}$ : l'énoncé précise justement qu'elle est portée par $\vec{y}_{c}$,
c'est ce qui rend l'isolement soluble sans inconnue supplémentaire. (iii) Orienter $F\vec_{T}$ dans le sens du
mouvement : le frottement du support sur le tapis s'oppose au glissement du tapis par rapport au
support, donc il pointe vers le bas de la pente. (iv) Oublier de justifier l'accélération nulle : sans le
régime uniforme, on n'a pas le droit d'annuler la somme des forces. Sur le tracé, respecter l'échelle
est une consigne explicite; une flèche $F\vec_{T}$ aussi longue que $F\vec_{N}$ est fausse, elle correspondrait à $f = 1$.

**Question 12**

**Stratégie.** On somme les deux puissances résistantes obtenues en Q10 et Q11, puis on factorise
psuarr l $\omega$' $a^{m}$ rberne umtioltiseaunrt: $Vc^{l}'^{i}e^{m}$ st $=$ un $\vert k\vert$ p $R$ r $o^{m}$ c $\omega$ é $d^{m}$ é. sLtaanfodramrde d $Ce^{R}r^{eq}$ é $\omega$ d $u^{m}$ ctdiéofinn,iatulemcêomupeletitrréesisqtuaent $J_{D}$ équenivaQle7n.t ramené

**Rédaction.** La puissance résistante totale s'écrit

$P_{r} = P_{pes}(D) + P_{frot} = -M_{D} g V_{lim} sin\alpha - f M_{D} g V_{lim} cos\alpha = -M_{D} g V_{lim} (sin\alpha + f cos\alpha).$

Numériquement : $P_{r} = -500 - 173 = -6,7 \cdot 10^{2}$ W.

En reportant $V_{lim} = \vert k\vert R_{m} \omega_{m}$ (question 6) :

$P_{r} = \Bigl[ - M_{D} g \vert k\vert R_{m} (sin\alpha + f cos\alpha)\Bigr] \omega_{m} =\Rightarrow C_{Req} = -M_{D} g \vert k\vert R_{m} (sin\alpha + f cos\alpha)$

$\{ C\}_{R}\{_{eq} \}$

$C_{Req} = -100 \times 10 \times 0,1 \times 0,1 \times \Bigl(0,5 + 0,2 \times \sqrt{3}_{2}\Bigr) = -10 \times (0,5 + 0,173) = -6,73 N \cdot m.$

On retrouve la valeur $C_{Req} = -6,7 N \cdot m$ annoncée par l'énoncé : la convention d'orientation posée
en Q6 ( $\omega_{m} > 0$ pour la montée) est donc bien celle du sujet, et le signe négatif exprime le caractère
résistant. $\square$

**Commentaire du correcteur.** Le signe est la difficulté unique et centrale : un $C_{Req} > 0$ signifierait que la pesanteur et le frottement entraînent le convoyeur, ce qui est absurde. L'énoncé donnant
la valeur numérique, un désaccord de signe doit conduire à revoir la convention, pas à recopier le
raéusuliletuatd. ePilè'agrebsreecomnodtaeiurer :—oulb'élciearrtleefsatcatelourrs $\vert k$ d $\vert$',ucn'efsatc-tàe-udrire $10$ raemt elanecrolneccluousipolne dsuerQl'1a4rbsr'eindvuerrsoeu.lEeanu-

fin, la contribution du frottement ( $1,7$ N $\cdot$ m) est loin d'être négligeable devant celle de la pesanteur
( $5,0$ N $\cdot$ m) : elle représente $26 \%$ du couple résistant, il ne faut pas la négliger « parce que $f$ est petit
».

**Question 13**

**Stratégie.** L'énoncé exige que la méthode soit explicitée : théorème appliqué, ensemble isolé,
hypothèses. Le système possède un seul degré de liberté (tous les mouvements se déduisent de $\omega_{m}$)
et l'on cherche une équation scalaire reliant couples et accélération : le théorème de l'énergie cinétique
est l'outil adapté, car il élimine d'emblée toutes les actions de liaison parfaites.

**Rédaction.** Ensemble isolé : $\Sigma = \{$ moteur $+$ réducteur $+$ rouleaux $+$ chaîne $+$ tapis $+$ déchets $\}$,
dans son mouvement par rapport au référentiel lié au support de guidage $(0)$, supposé galiléen
(hypothèse explicite de l'énoncé).

Théorème appliqué : théorème de l'énergie cinétique,

$\frac{dE_{c}(\Sigma/0)}{dt} = \mathcal{P}_{ext\rightarrow\Sigma} + \mathcal{P}_{int}.$

Hypothèses.
— Toutes les liaisons internes (paliers, engrènements du réducteur, contact chaîne/rouleau) sont
supposées parfaites : leur puissance intérieure est nulle. Le seul contact dissipatif, tapis/support
de guidage, a été comptabilisé en Q11 et est déjà contenu dans $C_{Req}$.
— Le système est à un degré de liberté, entièrement paramétré par $\omega_{m}(t)$, et les rapports de transmission sont constants : $J_{e}$ et $J_{D}$ ne dépendent pas du temps.
— La masse de déchets embarquée est constante et égale à $M_{D}$ (régime de charge maximale).
Énergie cinétique. L'inertie de l'ensemble à vide ramenée sur l'arbre moteur est $J_{e}$ ; celle des
déchets est $J_{D}$ (question 7). Donc $E_{c}(\Sigma/0) = \frac{1}{2} (J_{e} + J_{D})\omega_{m}(t)^{2}$ et

$\frac{dE_{c}}{dt} = (J_{e} + J_{D})\omega_{m}(t) \frac{d\omega_{m}(t)}{dt}.$

Puissances. Actions extérieures motrices et résistantes : $\mathcal{P}_{ext} = C_{m}(t)\omega_{m}(t) + C_{Req}(t)\omega_{m}(t)$
(questions 8 et 12); $\mathcal{P}_{int} = 0$ par l'hypothèse de liaisons parfaites.

En égalant et en simplifiant par $\omega_{m}(t)$, non nul en régime de fonctionnement :

$(J_{e} + J_{D}) \frac{d\omega_{m}(t)}{dt} = C_{m}(t) + C_{Req}(t)$

$\square$

**Commentaire du correcteur.** La simplification par $\omega_{m}$ n'est licite que si $\omega_{m} /= 0$ : il faut le
dire, en signalant que l'équation obtenue reste valable par continuité à l'instant initial. Autre point
souvent négligé : justifier que $\mathcal{P}_{int} = 0$. C'est là qu'on gagne le droit d'ignorer les efforts internes de
la chaîne, et c'est l'argument même qui rend le théorème de l'énergie cinétique préférable à quatre
isolements successifs. Enfin, attention à ne pas compter deux fois le frottement tapis/support : il est
dans $C_{Req}$, il ne doit pas réapparaître comme puissance intérieure.

**Question 14**

**Stratégie.** Deux régimes à examiner séparément, avec l'équation de Q13. En démarrage, l'accélération est imposée par l'énoncé (uniforme, de $0$ à $\omega_{m} = 100 rad \cdot s^{-1}$ en $5$ s); en régime permanent,
elle est nulle. On compare chaque couple nécessaire au couple disponible correspondant (démarrage
/ nominal).

**Rédaction.** Phase de démarrage. L'accélération angulaire, supposée constante, vaut

$max -2$
$\frac{d\omega_{m}}{dt} = \frac{\omega_{m}}{\Delta t} = \frac{100}{5} = 20 rad \cdot s .$

Le cas le plus défavorable est le démarrage convoyeur déjà chargé ( $M_{D} = 100$ kg, donc $J_{D} =$
$10^{-2} kg \cdot m^{2}$ et $C_{Req} = -6,7$ N $\cdot$ m). L'équation de Q13 donne

$C_{m} = (J_{e} + J_{D})\frac{d\omega_{m}}{dt} - C_{Req} = (4 \cdot 10^{-2} + 1 \cdot 10^{-2}) \times 20 + 6,7 = 1,0 + 6,7 = 7,7 N \cdot m.$

Or le moteur retenu délivre un couple de démarrage de $15$ N $\cdot$ m : $7,7 < 15$, l'exigence est satisfaite
avec un facteur $2$ de marge.

Phase à vitesse constante. $d\omega_{m}/dt = 0$, d'où

$C_{m} = -C_{Req} = 6,7 N \cdot m \leq 10 N \cdot m$ (couple nominal)$.$

L'exigence est satisfaite, avec $33 \%$ de marge.

$C_{m}^{dém} = 7,7 N \cdot m < 15 N \cdot m$ et $C_{m}^{perm} = 6,7 N \cdot m < 10 N \cdot m :$ le moteur convient.

On notera que la part inertielle du couple de démarrage ( $1,0$ N $\cdot$ m) est six fois plus petite que la part
résistante : c'est la pente et le frottement, non l'inertie, qui dimensionnent ce moteur. $\square$

**Commentaire du correcteur.** L'erreur de signe sur $C_{Req}$ se paie ici comptant : avec $+6,7$ on
trouve $C_{m} = -5,7$ N $\cdot$ m et l'on conclut à tort. Deuxième piège, ne traiter que le démarrage alors que
la question demande explicitement les deux phases — et les deux couples de référence ne sont pas
les mêmes ( $15$ pour le démarrage, $10$ en nominal). Troisième piège : démarrer « à vide » en prenant
$J_{D} = 0$ et $C_{Req} = 0$, ce qui vide la question de son sens; le dimensionnement se fait au cas le plus
défavorable. Il faut enfin conclure explicitement par rapport au cahier des charges : un calcul de
couple sans comparaison ne répond pas à la question posée.

**III.2 — Régulation de la vitesse du convoyeur**

**Question 15**

**Stratégie.** Le schéma-bloc doit reproduire fidèlement la chaîne décrite par le texte, avec deux
entrées ( $V_{c}$ et $U_{P}$) et une sortie ( $V$ ). Deux points de vigilance : la comparaison se fait en incréments
par seconde (donc après le convertisseur $K_{A}$ et sur la sortie du codeur), et la perturbation s'ajoute
à la commande en tension, en aval du correcteur.

**R** inc **é** r **d** é **a** m **c** e **t** n **io** ts **n** $N$**.** $($ L $p$ a$) \rightarrow$ chacîonmepdairraecteteure $\rightarrow$ st :éccaornts $\epsilon$ ig $($ n $p)$ e $\rightarrow$ decvoirtreescsteeu $Vr_{c}(Cp)(p\rightarrow) \rightarrow$ cocnovmermtiasnseduer $UK(_{A}p)\rightarrow\rightarrow$ csoonmsimgnaetioenn
$c c$
aetvepcolualiep/ecrhtuarînbeat $K$ ion $\rightarrow U_{P}$ v $(p$ it$)$ es $\rightarrow$ se $U$ d $u_{m}($ c $p$ o$)$ nv $\rightarrow$ oymeuorte $V$ u $($ r $p)H._{m}(p) \rightarrow$ vitesse de rotation $\Omega_{m}(p) \rightarrow$ réducteur
$R$
La chaîne de retour prélève $\Omega_{m}(p)$ sur l'arbre moteur via le codeur incrémental $K_{COD}$ et fournit
$N_{m}(p)$, comparé à $N_{c}(p)$.

$C_{Req}(p) Kpert$

$U_{P}(p)$
$N_{c}(p) + \epsilon(p) U_{c}(p) + + U_{m}(p) \Omega_{m}(p)$
$V_{c}(p) K_{A} C(p) H_{m}(p) K_{R} V (p)$
$-$

$N_{m}(p) K$
$COD$

**Figure 4** – Schéma-bloc de la structure d'asservissement (question 15). Le retour est prélevé sur
l'arbre moteur, avant le bloc $K_{R}$ : le codeur mesure $\Omega_{m}$, pas $V$ . La perturbation s'ajoute en tension,
en aval du correcteur, ce qui interdit à un correcteur proportionnel de la rejeter.

$\square$

**Commentaire du correcteur.** Trois fautes de structure sont fréquentes. (i) Placer le comparateur
avant $K_{A}$, c'est-à-dire comparer une vitesse à un nombre d'incréments : les grandeurs doivent être
homogènes de part et d'autre du comparateur, c'est tout l'objet de la question suivante. (ii) Prélever
le retour sur $V (p)$ après $K_{R}$ : le codeur est physiquement monté sur l'arbre moteur, le texte le
dit. (iii) Injecter la perturbation à l'entrée du correcteur ou en sortie de $H_{m}$ : l'énoncé précise «
s'ajoutant à la tension $u_{c}(t)$ au niveau de l'entrée du moteur ». Ce point n'est pas cosmétique : la
position du point d'injection décide de la capacité du correcteur intégral à annuler l'erreur due à la
perturbation (question 23).

**Question 16**

**Stratégie.** On écrit l'écart tel que le schéma-bloc de Q15 le construit, on y remplace $\omega_{m}$ par $v/K_{R}$,
et on identifie la condition de proportionnalité.

**Rédaction.** Le comparateur forme $\epsilon(t) = n_{c}(t) - n_{m}(t) = K_{A} v_{c}(t) - K_{COD} \omega_{m}(t)$. Or la sortie
vaut $v(t) = K_{R} \omega_{m}(t)$, d'où $\omega_{m}(t) = v(t)/K_{R}$ et

$\epsilon(t) = K_{A} v_{c}(t) - \frac{K_{COD}}{K_{R}} v(t).$

Pour que $\epsilon(t)$ soit proportionnel à $v_{c}(t) - v(t)$, il faut et il suffit que les deux coefficients soient
égaux :
$K_{A} = \frac{K_{COD}}{K_{R}}$ et alors $\epsilon(t) = K_{A} (v_{c}(t) - v(t)).$

A $4,$ v $1$ e $\cdot$ c $1K0_{R 3}$ in $=$ cré $\vert k$ m $\vert R$ e $n_{m}$ ts $=$ pa $1$ r $0s^{-}e^{2}$ co $m$ nd $\cdot$ e $ra$ e $dt^{-}p^{1}$ aret $mK\cdot_{C}s_{OD -1}$. calculé à la question suivante, $K_{A} = 40,7/10^{-2} \approx\square$

**Commentaire du correcteur.** Le raisonnement est court mais il doit être conduit dans les deux
sens (« il faut et il suffit »), sans quoi la condition est seulement suffisante. Erreur classique :
écrire $K_{A} = K_{COD} K_{R}$, en oubliant que $K_{R}$ convertit des $rad \cdot s^{-1}$ en $m \cdot s^{-1}$ et intervient donc au
dénominateur. Un contrôle d'homogénéité règle la question : $[K_{A}] = inc \cdot s^{-1}/(m \cdot s^{-1}) = inc \cdot m^{-1}$,
et $[K_{COD}/K_{R}] = (inc \cdot rad^{-1})/(m \cdot rad^{-1}) = inc \cdot m^{-1}$. Cette vérification d'homogénéité doit figurer
sur la copie.

**Question 17**

**Stratégie.** Il faut convertir les caractéristiques physiques du codeur (nombre de pôles par piste,
deux pistes en quadrature) en un nombre d'incréments par tour, puis en un gain incréments par
radian. La phrase « on utilise l'ensemble des changements détectables » est la clé : elle impose le
comptage sur les quatre fronts d'une période.

**Rédaction.** D'après la figure 12, une période complète du signal $a$ correspond à une paire de pôles
N/S. Le codeur possédant $128$ pôles par piste, il produit

$N_{per} = \frac{128}{2} = 64$ périodes par tour$.$

Les deux pistes étant en quadrature de phase, chaque période présente quatre fronts détectables
(front montant et front descendant de $a$, front montant et front descendant de $b$), tous distincts
puisque décalés d'un quart de période. En exploitant l'ensemble de ces changements :

$N_{inc} = 4N_{per} = 4 \times 64 = 256$ incréments par tour$.$

Le codeur délivre $n_{m}$ incréments par seconde quand l'arbre tourne à $\omega_{m} rad \cdot s^{-1}$, c'est-à-dire $\omega_{m}/2\pi$
tours par seconde :

$n_{m} = N_{inc} \frac{\omega_{m}}{2\pi} =\Rightarrow K_{COD} = \frac{n_{m}}{\omega_{m}} = \frac{4N_{p}/2}{2\pi} = \frac{2N_{p}}{2\pi} = \frac{256}{2\pi} \approx 40,7 inc \cdot rad^{-1}$

où $N_{p} = 128$ est le nombre de pôles par piste. $\square$

**Commentaire du correcteur.** Deux facteurs $2$ à ne pas manquer, et ils se compensent partiellement, ce qui rend l'erreur difficile à détecter : diviser par deux les pôles pour obtenir les paires (donc
les périodes), multiplier par quatre pour la quadrature. Prendre $128$ périodes par tour donne $512$
ientcarénmnoennctseret $K$ un $K_{C}=_{OD}25$ d $6$ eu:xl'ufoniistétrodpemgarannddé.eTersotisimièmpoesépeièpgear: loeubsclhieérmlaa-cbolnovc,erosùion $K$ tour $\rightarrow$ murlatdipialine
$COD COD$
une vitesse en $rad \cdot s^{-1}$. Enfin, la quadrature ne sert pas qu'à multiplier la résolution : c'est elle qui
donne le sens de rotation, comme le montre la figure 12 (le signal $b$ est en avance ou en retard selon
le sens).

**Question 18**

**Stratégie.** Il s'agit d'une identification expérimentale à partir de la réponse indicielle tracée sur
le DR. La méthode est standard : un premier ordre se reconnaît à sa réponse exponentielle, son gain
se lit sur la valeur finale, sa constante de temps sur la tangente à l'origine ou sur les $63 \%$. $K_{pert}$ se
déduit du décalage entre les valeurs finales obtenues pour deux valeurs de la perturbation.

**Rédaction.** Protocole de lecture sur le DR.
(1) Nature du modèle. La réponse à l'échelon $u_{c} = 48$ V part de zéro avec une tangente non nulle et
tend vers un palier sans dépassement ni oscillation : c'est la signature d'un premier ordre,

$H_{m}(p) = \frac{K_{m}}{1 + \tau_{m}p} [K_{m}] = rad \cdot s^{-1} \cdot V^{-1}.$

(2) Gain. On trace l'asymptote horizontale de la courbe sans perturbation, on relève $n_{m\infty}$ (en
$inc \cdot s^{-1}$), et on en déduit $K_{m} = \frac{n_{m\infty}}{K_{COD} \times 48}$.

(3) Constante de temps. On trace la tangente à l'origine; son intersection avec l'asymptote donne
$\tau_{m}$. Contrôle : à $t = \tau_{m}$, la réponse vaut $63 \%$ du palier.
(4) Gain de perturbation. Pour une perturbation $C_{Req} = C_{R0}$, le palier se décale de $\Delta n_{m\infty}$ ; comme
la perturbation traverse $K_{pert}$ puis $H_{m}$ en régime permanent, $\Delta n_{m\infty} = K_{COD} K_{m} K_{pert} C_{R0}$,
d'où $K_{pert} = \frac{\Delta n_{m\infty}}{K_{COD} K_{m} C_{R0}}$, en $V \cdot N^{-1} \cdot m^{-1}$.

Ordres de grandeur. Le DR n'étant pas reproduit dans l'énoncé fourni, on ne relève ici aucune
valeur sur ses tracés. En revanche, ces ordres de grandeur sont entièrement déterminés par la figure 13,
qui est le résultat de cette identification et figure, elle, dans l'énoncé. Le schéma simplifié y donne,
entre $U_{m}$ et $V$ ,

$\frac{K_{BO}}{1 + \tau_{BO} p}, K_{BO} = 3,5 \cdot 10^{-2} m \cdot s^{-1} \cdot V^{-1}, \tau_{BO} = 1 s,$

alors que le schéma de la figure 11 place $H_{m}$ puis $K_{R}$ entre les mêmes grandeurs. Par identification,
$K_{BO} = K_{m} K_{R}$ et $\tau_{BO} = \tau_{m}$, d'où

$K_{m} = \frac{K_{BO}}{K_{R}} = \frac{3,5 \cdot 10^{-2}}{10^{-2}} = 3,5 rad \cdot s^{-1} \cdot V^{-1}, \tau_{m} = 1 s, K_{pert} = 2,5 V \cdot N^{-1} \cdot m^{-1}$

Contrôle de vraisemblance : sous $48$ V la vitesse finale serait $\omega_{m} = 3,5 \times 48 = 1,7 \cdot 10^{2} rad \cdot s^{-1}$,
soit $v = 1,7 m \cdot s^{-1}$ — supérieur à la vitesse de travail $1 m \cdot s^{-1}$, ce qui est cohérent : le point
de fonctionnement nominal se situe bien sous la vitesse à vide. Le codeur indiquerait alors $n_{m} =$
$40,7 \times 168 \approx 6,8 \cdot 10^{3} inc \cdot s^{-1}$. $\square$

**Commentaire du correcteur.** Le cœur de la question est le tracé justificatif : asymptote et
tangente à l'origine doivent apparaître sur le DR, faute de quoi les valeurs annoncées ne valent
rien. Piège d'unité : la courbe est graduée en $inc \cdot s^{-1}$, il faut diviser par $K_{COD}$ avant de parler de
$rad \cdot s^{-1}$ — oublier cette division fait un facteur $40$ sur le gain. Piège de méthode : identifier $K_{pert}$
sur la valeur finale d'une seule courbe au lieu de l'écart entre deux courbes; c'est l'écart, et lui seul,
qui isole la contribution de la perturbation. Enfin, l'énoncé ne demande qu'un ordre de grandeur et
l'unité : il ne faut pas prétendre à trois chiffres significatifs sur une lecture graphique.

**Question 19**

**Stratégie.** Système non perturbé, correcteur proportionnel, boucle à retour unitaire dans les variables du schéma de la figure 13. On applique le théorème de la valeur finale à l'écart pour une
entrée en échelon, et on traduit l'exigence 1.1.1.1 en inégalité sur $K_{P}$.

**Rédaction.** Avec $C^{\prime}(p) = K_{P}$ et $C_{Req}(p) = 0$, la fonction de transfert en boucle ouverte est

FTBO $(p) = \frac{K_{P} K_{BO}}{1 + \tau_{BO} p},$

de classe $0$. L'écart s'écrit $\epsilon^{\prime}(p) = \frac{V_{c}(p)}{1 + FTBO(p)}$. Pour une consigne en échelon $V_{c}(p) = V_{C0}/p$,

le théorème de la valeur finale s'applique — le système bouclé est stable, son unique pôle $p =$
$-(1 + K_{P}K_{BO})/\tau_{BO}$ étant à partie réelle strictement négative pour tout $K_{P} > 0$ :
$\epsilon_{\infty}^{\prime} =_{p}li_{\rightarrow}m_{0}p\epsilon^{\prime}(p) = \frac{V_{C0}}{1 + K_{P} K_{BO}}.$

L'exigence 1.1.1.1 impose $\epsilon_{\infty}^{\prime} \leq 0,01 m \cdot s^{-1}$ pour $V_{C0} = 1 m \cdot s^{-1}$, soit une erreur relative de $1 \%$ :

$\frac{1}{1 + K_{P}K_{BO}} \leq 0,01 \Leftarrow\Rightarrow K_{P} K_{BO} \geq 99.$

$K_{P} \geq \frac{99}{K_{BO}} = \frac{99}{3,5 \cdot 10^{-2}} \approx 2,8 \cdot 10^{3} V \cdot m^{-1} \cdot s$

$\square$

**Commentaire du correcteur.** Trois précautions. (i) Vérifier la stabilité avant d'appliquer le
théorème de la valeur finale : sur ce premier ordre bouclé c'est immédiat, mais l'omettre est une
faute de méthode que la question 22 sanctionnera lourdement sur un modèle d'ordre supérieur. (ii) Ne
pas confondre erreur absolue et erreur relative : ici $V_{C0} = 1$, les deux coïncident numériquement,
ce qui masque l'erreur — il faut néanmoins écrire la relation générale. (iii) Attention au sens de
l'inégalité : plus $K_{P}$ est grand, plus l'erreur est faible, la condition est donc un minorant de $K_{P}$.
Enfin, $\epsilon^{\prime}$ (l'écart du schéma de la figure 13, homogène à une vitesse) n'est pas $\epsilon$ (l'écart en incréments
du schéma réel) : les deux diffèrent du facteur $K_{A}$, la figure 13 le signale par le prime.

**Question 20**

**Stratégie.** La boucle fermée reste du premier ordre : sa constante de temps se lit directement
sur le dénominateur, et le temps de réponse à $5 \%$ d'un premier ordre vaut $3\tau$ (résultat de cours,
$e^{-3} \approx 0,05$).

**Rédaction.** La fonction de transfert en boucle fermée s'écrit
$\frac{K_{P}K_{BO}}{1 + \tau_{BO}p}$
FTBF $(p) = = \frac{K_{P}K_{BO}}{1 + K_{P}K_{BO} + \tau_{BO} p} = \frac{K^{\prime}}{1 + \tau^{\prime} p},$
$1 + \frac{K_{P}K_{BO}}{1 + \tau_{BO}p}$

avec
$K^{\prime} = \frac{K_{P}K_{BO}}{1 + K_{P}K_{BO}}$ et $\tau^{\prime} = \frac{\tau_{BO}}{1 + K_{P}K_{BO}}.$

Pour un premier ordre soumis à un échelon, $t_{r5\%} = 3\tau^{\prime}$ :

$t_{r5\%} = \frac{3\tau_{BO}}{1 + K_{P} K_{BO}}$

Application numérique à la valeur limite $K_{P} = 2,8 \cdot 10^{3}$, pour laquelle $1 + K_{P}K_{BO} = 100$ :

$t_{r5\%} = \frac{3 \times 1}{100} = 3 \cdot 10^{-2} s.$

L'exigence 1.1.1.3 demande $t_{r5\%} < 5$ s : elle est satisfaite avec plus de deux décades de marge. $\square$

**Commentaire du correcteur.** Le résultat $3\tau$ est un résultat de cours et n'a pas à être redémontré,
mais il ne vaut que pour un premier ordre : l'appliquer à la FTBO plutôt qu'à la FTBF est l'erreur
usuelle (on trouverait alors $3$ s, indépendant de $K_{P}$, ce qui doit alerter). Second point : le gain
statique $K^{\prime}$ vaut $0,99$ et non $1$ — c'est exactement l'erreur statique de $1 \%$ de la question précédente,
la cohérence entre les deux questions doit être signalée. Troisième point : le temps de réponse obtenu
est extraordinairement court ( $30$ ms) pour un système mécanique de cette taille; c'est le signe que le
modèle du premier ordre est trop optimiste, ce que l'énoncé confirme immédiatement en introduisant
« un modèle plus élaboré ». Le noter en une phrase est le bon réflexe d'ingénieur.

**Question 21**

**Stratégie.** Le système est linéaire : on applique le théorème de superposition en annulant la
consigne et en ne conservant que l'entrée $C_{Req}$. L'erreur ajoutée est l'opposé de la sortie ainsi produite, puisque $\epsilon^{\prime} = v_{c} - v$ avec $v_{c} = 0$.

**Rédaction.** Consigne nulle, perturbation $C_{Req}(p) = C_{R0}/p$. Sur la figure 13, la perturbation traverse $K_{pert}$, s'ajoute à $U_{c}$, puis traverse la chaîne directe; la boucle divise par $1 +$ FTBO :

$Kpert \frac{K_{BO}}{1 + \tau_{BO}p}$
$V (p) = C_{Req}(p) = \frac{K_{pert} K_{BO}}{1 + K_{P}K_{BO} + \tau_{BO} p} C_{Req}(p).$
$1 + \frac{K_{P}K_{BO}}{1 + \tau_{BO}p}$

L'écart vaut $\epsilon^{\prime}(p) = V_{c}(p) - V (p) = -V (p)$; par le théorème de la valeur finale (système bouclé
stable, cf. Q19) :
$\epsilon^{\prime} = - \frac{K_{pert} K_{BO}}{1 + K_{P} K_{BO}} C_{R0}$
$\frac{pert,\infty}{= 2,8 \cdot 10^{3} (donc 1 + K K = 1}$

Application numérique avec $K_{P} P B_{O} 00$) et $C_{R0} = -4 N \cdot m$ :

$\vert\epsilon_{pert,\infty}^{\prime}\vert = \frac{2,5 \times 3,5 \cdot 10^{-2} \times 4}{100} = \frac{0,35}{100} = 3,5 \cdot 10^{-3} m \cdot s^{-1}.$

Cette erreur s'ajoute aux $1\cdot10^{-2} m \cdot s^{-1}$ dus à la consigne : l'erreur totale atteint $1,35\cdot10^{-2} m \cdot s^{-1} >$
$1 \cdot 10^{-2}$. Le correcteur proportionnel ne permet donc pas de tenir l'exigence 1.1.1.1 en présence de
perturbation, ce qui motive le passage au correcteur proportionnel intégral. $\square$

**Commentaire du correcteur.** Piège de signe : une perturbation négative ( $C_{R0} < 0$, couple
résistant) freine le convoyeur, donc diminue $v$ et augmente l'écart $v_{c} - v$ ; le double signe moins
redonne bien une erreur positive. Piège de structure : le numérateur ne contient pas $K_{P}$ — c'est
précisément parce que le correcteur est en amont du point d'injection qu'augmenter $K_{P}$ atténue l'effet
de la perturbation sans jamais l'annuler. Piège de méthode : appliquer le théorème de superposition
sans le nommer, ou pire, additionner les deux entrées dans un même calcul. Enfin, l'énoncé ne
demande que l'expression : l'application numérique et la conclusion sur le cahier des charges sont un
bonus, mais un bonus qui prépare directement la question 23.

**Question 22**

**Stratégie.** Trois mesures indépendantes sur le diagramme de Bode fourni au DR, chacune avec
son tracé justificatif. Il faut d'abord comprendre pourquoi un modèle plus élaboré est nécessaire : un
premier ordre a une phase toujours supérieure à $-90^{\circ}$, sa marge de phase est donc structurellement
infinie et la stabilité ne peut pas être étudiée sur lui.

**Rédaction.** Préalable. Sur le modèle de la figure 13, $arg($ FTBO$) = -arctan(\tau_{BO}\omega) \in]-90^{\circ},0^{\circ}]$ :
la phase n'atteint jamais $-180^{\circ}$, la marge de gain est infinie et la marge de phase excède toujours
$90^{\circ}$. Le modèle est donc inutilisable pour l'étude de stabilité — d'où le modèle plus élaboré du DR,
qui intègre les pôles négligés (constante de temps électrique du moteur, retard du variateur, souplesse
de la chaîne).
(a) Marge de phase $M_{\varphi}$ à $K_{P} = 1000 V \cdot m^{-1} \cdot s$. Sur le diagramme de gain, tracer l'horizontale
$0$ dB; relever son abscisse d'intersection avec la courbe de gain : c'est la pulsation de coupure à
$0$ dB, $\omega_{c0}$. Reporter $\omega_{c0}$ sur le diagramme de phase par une verticale, lire $\varphi(\omega_{c0})$, puis

$M_{\varphi} = 180^{\circ} + \varphi(\omega_{c0}).$

(b) Marge de gain $M_{G}$. Sur le diagramme de phase, tracer l'horizontale $-180^{\circ}$ ; relever l'abscisse
d'intersection $\omega_{-180}$. Reporter cette verticale sur le diagramme de gain, lire $G_{dB}(\omega_{-180})$, puis

$M_{G} = -G_{dB}(\omega_{-180})$ (en dB)$.$

(c) Valeur limite de $K_{P}$ vérifiant l'exigence 1.1.1.2 ( $M_{\varphi} \geq 45^{\circ}$). La phase de la FTBO ne dépend
pas de $K_{P}$ : seul le gain est translaté verticalement de $20log(K_{P}/1000)$ dB. La démarche est donc :
(1) sur le diagramme de phase, tracer l'horizontale $-135^{\circ}$ et relever la pulsation $\omega_{45}$ où la phase
vaut $-135^{\circ}$ ; c'est la pulsation qui devra devenir la pulsation de coupure à $0$ dB pour que
$M_{\varphi} = 180^{\circ} - 135^{\circ} = 45^{\circ}$ ;
(2) reporter $\omega_{45}$ sur le diagramme de gain et y lire $G_{dB}(\omega_{45})$, gain obtenu pour $K_{P} = 1000$;
(3) translater la courbe de $-G_{dB}(\omega_{45})$ pour amener ce point à $0$ dB, soit

$K_{P,lim} = 1000 \times 10^{-G_{dB}(\omega45)/20}$

Si $G_{dB}(\omega_{45}) > 0$, la valeur limite est inférieure à $1000$ et l'exigence de stabilité plafonne $K_{P}$ ; comme
l'exigence de précision (Q19) le minore à $2,8\cdot10^{3}$, les deux exigences deviennent alors incompatibles
— c'est exactement ce que l'énoncé annonce juste après en écrivant que « le correcteur proportionnel
ne permet pas de valider tous les critères du cahier des charges ».
Réserve. Les trois valeurs numériques ( $M_{\varphi}$, $M_{G}$, $K_{P,lim}$) se lisent sur le diagramme de Bode
du DR. Ce document n'étant pas reproduit dans l'énoncé de 16 pages fourni, aucune valeur n'est
avancée ici : seule la démarche, et son exploitation logique, sont établies. $\square$

**Commentaire du correcteur.** Le mot important de l'énoncé est « en détaillant les tracés utiles
» : les horizontales $0$ dB, $-180^{\circ}$, $-135^{\circ}$ et les verticales de report doivent figurer sur le document,
la seule valeur numérique ne suffit pas. Deux pièges conceptuels très courants : croire que la phase
dépend de $K_{P}$ (elle n'en dépend pas, un gain pur ne déphase pas), et confondre $M_{\varphi} = 180^{\circ} +\varphi(\omega_{c0})$
avec $\varphi(\omega_{c0}) - 180^{\circ}$. Un troisième, plus subtil : chercher $\omega_{45}$ sur le diagramme de gain — c'est la
phase qui fixe la pulsation cible, le gain ne fait que fournir la translation à appliquer.

**Question 23**

**Stratégie.** Question d'analyse : il faut relier la structure du correcteur (présence d'un intégrateur)
au critère du cahier des charges qu'il permet de valider, en s'appuyant sur les résultats de Q19 et
Q21 qui ont montré précisément ce qui manquait.

**Rédaction.** Le correcteur $C^{\prime}(p) = K_{P} \frac{1 + T_{i}p}{T_{i}p}$ possède un pôle en $p = 0$ : il ajoute un intégrateur

dans la chaîne directe, en amont du point d'injection de la perturbation. La FTBO passe donc de
la classe $0$ à la classe $1$. Deux conséquences.
(i) Erreur statique de poursuite. La FTBO s'écrit FTBO $(p) = \frac{K_{P}K_{BO}(1 + T_{i}p)}{T_{i}p(1 + \tau_{BO}p)}$. Pour une

consigne en échelon $V_{C0}/p$ :
$\epsilon_{\infty}^{\prime} =_{p}li_{\rightarrow}m_{0}p \frac{V_{C0}/p}{1 + FTBO(p)} = 0,$

car FTBO $(p) \rightarrow \infty$ quand $p \rightarrow 0$ (classe $1$ et entrée échelon). $\prime$

(ii) Erreur due à la perturbation. En reprenant le calcul de Q21 avec $C (p)$ au lieu de $K_{P}$ :

$K \frac{K_{BO}}{1 + \tau_{BO}p}$
$\epsilon_{pert}^{\prime}(p) = - \frac{pert}{\prime}1 + C (p) \frac{C_{R0}}{p} -_{p}-_{\rightarrow}-\rightarrow_{0} 0,$
$\frac{K_{BO}}{1 + \tau_{BO}p}$

upnueisqpueert $C$ u $r^{\prime}($ b $p$ a$)$ ti $\rightarrow$ on $\infty$ eneénch $p$ e $=$ lon $0$.. L'intégrateur étant situé avant le point d'injection, il rejette totalement

Le correcteur PI annule l'erreur statique, vis-à-vis de la consigne et de la
perturbation : il valide l'exigence 1.1.1.1 ( $\epsilon \leq 0,01 m \cdot s^{-1}$),
que le correcteur proportionnel ne pouvait tenir (Q19 + Q21 : $1,35 \cdot 10^{-2}$).

Cerise sur le gâteau, le zéro en $-1/T_{i}$ apporte jusqu'à $+90^{\circ}$ de phase en haute fréquence et permet
donc de conserver une marge de phase acceptable malgré le gain infini en basse fréquence : c'est tout
l'intérêt du PI par rapport à l'intégrateur pur. $\square$

**Commentaire du correcteur.** Trois erreurs classiques. (i) Annoncer que le PI « améliore la
rapidité » : l'intégrateur ralentit plutôt le système, et l'exigence de rapidité était déjà largement
tenue (Q20). (ii) Oublier que l'annulation de l'erreur due à la perturbation dépend de la position de
l'intégrateur : si le correcteur était placé en aval du point d'injection, il ne rejetterait rien. C'est la
seule justification qui vaille et elle doit être écrite. (iii) Dire que le PI « annule toutes les erreurs » :
l'erreur de traînage vis-à-vis d'une rampe reste non nulle en classe $1$. La question demande le critère
validé, il faut le nommer précisément : la précision, exigence 1.1.1.1.

**Question 24**

**Stratégie.** Étude fréquentielle d'un correcteur PI, exercice de cours. On identifie la pulsation de
cassure $1/T_{i}$, on trace les deux asymptotes de gain (pente $-20$ dB/décade puis horizontale) et les

deux asymptotes de phase ($-90^{\circ}$ puis $0^{\circ}$), puis on place les courbes réelles en utilisant les écarts
connus au point de cassure ( $+3$ dB, $-45^{\circ}$).

**Rédaction.** Avec $K_{P} = 1420 V \cdot m^{-1} \cdot s$ et $T_{i} = 0,2$ s, la pulsation de cassure vaut $\omega_{i} = 1/T_{i} =$
$5 rad \cdot s^{-1}$. En régime harmonique,

$\sqrt{1 + (T_{i}\omega)^{2}}$
$C^{\prime}(j\omega) = K_{P} \frac{1 + jT_{i}\omega}{jT_{i}\omega}, \vert C^{\prime}(j\omega)\vert = K_{P} T_{i}\omega , arg C^{\prime}(j\omega) = -90^{\circ} + arctan(T_{i}\omega).$

Repère de gain : $20logK_{P} = 20log 1420 \approx 63$ dB.

Asymptotes de gain.
— $\omega$ pa $\ll$ r $6\omega3_{i}$ d:B $\vert Cà^{\prime}\vert\omega\simeq=K\omega_{P}/=(T5_{i}\omega r)a$, $d$ so $\cdot$ i $st_{-}G_{d 1}(_{B}$ et $\simeq$ pa $6$ r $38-32$ d $0$ B $log$ à $(0T,_{i}5\omega)ra$: $d$ d $\cdot$ ro $s_{-}$ i $t_{1}$ e)d;e pente $-20$ dB/décade, passant

$i$
— $\omega \gg \omega_{i}$ : $\vert C^{\prime}\vert \simeq K_{P}$, soit $G_{dB} \simeq 63$ dB : horizontale. $\prime \sqrt{2}$

sLoeist d $6$ e $6$ udxBa)syemt rpetjootienst sleescaosuypmenpttoetnes $\omega à_{i}$;ulnaecdouécrabdeerédeellpeayrtpeatssde'a $3$ udtrBe.au-dessus ( $\vert C (j\omega_{i})\vert = K_{P}$ ,

Asymptotes de phase. $-90^{\circ}$ en basse fréquence, $0^{\circ}$ en haute fréquence, avec $-45^{\circ}$ exactement en
$\omega_{i}$ ; la courbe réelle est une remontée régulière, à $-84^{\circ}$ pour $\omega = \omega_{i}/10$ et $-6^{\circ}$ pour $\omega = 10\omega_{i}$.

$100$ courbe réelle
asymptotes
)
B
d $(_{B} 80$

$d$
$G \omega_{i} = 1/T_{i} = 5$ ; $+3$ dB

$60$
$10^{-1} 10^{0} 10^{1} 10^{2}$
$\omega$ (rad $\cdot s^{-1}$)

$0$

)ge
d( $-45 \circ$
$\varphi -45$ en $\omega_{i}$

$-90$
$10^{-1} 10^{0} 10^{1} 10^{2}$
$\omega$ (rad $\cdot s^{-1}$)

**Figure 5** – Diagrammes de Bode du correcteur PI $C^{\prime}(p) = K_{P}(1 + T_{i}p)/(T_{i}p)$ avec $K_{P} = 1420$ et
$T_{i} = 0,2$ s (question 24) : asymptotes en tirets, courbes réelles en trait plein. Le gain infini en basse
fréquence assure la précision; le zéro en $\omega_{i} = 5 rad \cdot s^{-1}$ restitue les $90^{\circ}$ de phase avant la zone des
pulsations de coupure, ce qui préserve la marge de phase.

$\square$

**Commentaire du correcteur.** Erreurs les plus fréquentes : placer la cassure en $T_{i}$ au lieu de $1/T_{i}$
(facteur $25$ sur l'axe); oublier que l'asymptote basse fréquence passe par $20log K_{P}$ à la pulsation de
cassure et non à $\omega = 1$; tracer une phase partant de $0^{\circ}$, ce qui reviendrait à oublier l'intégrateur. Il ne
faut pas non plus oublier la courbe réelle, explicitement demandée : les deux écarts caractéristiques
( $+3$ dB et $-45^{\circ}$ en $\omega_{i}$) sont ce qui distingue un tracé juste d'un tracé approximatif. Enfin, sans

calculatrice, $20log 1420$ se calcule à la main : $1420 = 1,42 \cdot 10^{3}$, $20log10^{3} = 60$ et $20log1,42 \approx 3$,
d'où $63$ dB.

**Question 25**

**Stratégie.** Vérification des trois critères du cahier des charges sur les courbes de simulation du
DR, chacun avec le tracé qui le justifie. Deux critères se lisent sur la réponse temporelle, un sur le
diagramme de Bode.

**Rédaction.** Conditions de la simulation : consigne $V_{c}$ en échelon d'amplitude $0,5 m \cdot s^{-1}$, perturbation $C_{Req}$ en échelon d'amplitude $-4 N \cdot m$, correcteur PI réglé à $K_{P} = 1420$, $T_{i} = 0,2$ s.
(a) Précision — exigence 1.1.1.1 ( $\epsilon \leq 0,01 m \cdot s^{-1}$). Sur la réponse temporelle, tracer l'asymptote
horizontale de $v(t)$ et la comparer à la valeur de consigne $0,5 m \cdot s^{-1}$. L'écart lu doit être nul : c'est
la conséquence directe de l'action intégrale établie en Q23, y compris en présence de la perturbation.
Si le tracé montre un écart résiduel, il ne peut provenir que de la saturation (question 26) ou d'une
simulation trop courte.
(b) Rapidité — exigence 1.1.1.3 ( $t_{r5\%} < 5$ s). Tracer les deux horizontales à $\pm5 \%$ de la valeur
finale, soit $0,475$ et $0,525 m \cdot s^{-1}$ ; relever l'abscisse du dernier point où la courbe entre définitivement
dans ce couloir. Comparer à $5$ s. Ordre de grandeur attendu : la boucle non saturée a une dynamique
dominée par $\tau_{BO} = 1$ s et un gain de boucle très supérieur à $1$, la réponse est donc bien plus rapide
que $5$ s; la saturation identifiée en Q26 la ralentit d'environ $0,3$ s, ce qui reste très en dessous de
l'exigence.
(c) Stabilité — exigence 1.1.1.2 ( $M_{\varphi} \geq 45^{\circ}$). Sur les diagrammes de Bode de la FTBO corrigée
fournis au DR, appliquer la démarche de Q22 (a) : horizontale $0$ dB, report de $\omega_{c0}$ sur la phase,
$M_{\varphi} = 180^{\circ} +\varphi(\omega_{c0})$. Comparer à $45^{\circ}$. Un contrôle qualitatif est possible sur la réponse temporelle :
un dépassement relatif $D_{1}\%$ inférieur à $20 \%$ correspond, pour un second ordre équivalent, à un
amortissement $\xi \gtrsim 0,45$, donc à une marge de phase supérieure à $45^{\circ}$ (règle usuelle $M_{\varphi} \approx 100\xi$ en
degrés).
Réserve. Les trois valeurs numériques se relèvent sur le DR, qui n'est pas reproduit dans l'énoncé
fourni; aucune n'est avancée ici. Le protocole et les critères de comparaison, eux, sont complets. $\square$

**Commentaire du correcteur.** Le mot clé est « en faisant apparaître les tracés nécessaires » :
sans le couloir à $\pm5 \%$ et sans les reports sur le Bode, la réponse est incomplète même si les valeurs
sont bonnes. Piège fréquent : mesurer le temps de réponse au premier passage dans le couloir, alors
qu'il faut la dernière entrée définitive — sur une réponse oscillante la différence est considérable.
Autre piège : prendre $\pm5 \%$ de la consigne plutôt que de la valeur finale; ici l'erreur statique étant
nulle les deux coïncident, mais l'écrire correctement est un réflexe à conserver. Enfin, ne pas oublier
de conclure exigence par exigence : la question porte sur le respect du cahier des charges, pas sur la
description des courbes.

**Question 26**

**Stratégie.** La saturation est une non-linéarité : elle apparaît là où une grandeur physique bute
sur une limite matérielle. Dans cette boucle, la seule grandeur susceptible de saturer est la tension
de commande délivrée par le variateur. On le démontre en calculant la commande que demanderait
le correcteur à l'instant initial et en la comparant à la tension d'alimentation.

**Rédaction.** Grandeur saturée. La commande $u_{c}(t)$ élaborée par le correcteur est appliquée au
moteur par l'intermédiaire du variateur de vitesse; celui-ci ne peut délivrer plus que sa tension
d'alimentation. C'est donc **la tension de commande** $u_{c}(t)$ qui sature, et sa valeur de saturation

est la tension nominale du moteur, soit $48$ V — valeur de l'échelon utilisé pour l'essai d'identification
de la question 18.
Existence de la saturation. À $t = 0^{+}$, l'écart vaut $\epsilon^{\prime} = 0,5 - 0 = 0,5 m \cdot s^{-1}$ et l'action intégrale
est encore nulle; la commande demandée est donc

$u_{c}(0^{+}) = K_{P} \epsilon^{\prime}(0^{+}) = 1420 \times 0,5 = 7,1 \cdot 10^{2} V \gg 48 V.$

La saturation est massive et certaine dès le premier instant.
tessIenstueritvalallerédpeonsasetuirnadtiicoine.lleTadnutpqrueme liaercoormdmreaenndbeosuactulereo,ulveermteot:e $v$ u $($ r $t)$ re $=$ ço $K$ it $48\times$ V $4$ c $8$ o $\bigl($ n $1$ st$-$ an $et_{-}s_{t/}e_{\tau}t_{B}l_{O}$ a $\bigr)$ v $=$ i-
$1$ ge$,6$ a $8$ n $\bigl($ t $1$ la$-$ c $eo^{-}n^{t}$ t $\bigr)$ r.ibLuatisoantuinrtaétgiornaleceascsceulmorusqléuee, lloarscqoumemande redescend sous $48 V^{BO}$, c'est-à-dire, en négli-

$\epsilon^{\prime} \leq \frac{48}{K_{P}} = \frac{48}{1420} \approx 3,4 \cdot 10^{-2} m \cdot s^{-1},$ soit $v \geq 0,5 - 0,034 = 0,466 m \cdot s^{-1}.$

En résolvant $1,68(1 - e^{-t}) = 0,466$, il vient $e^{-t} = 0,723$ et $t \approx 0,32$ s. L'action intégrale, qui
s'accumule pendant la saturation, prolonge légèrement ce temps.

grandeur saturée : la tension de commande $u_{c}(t) ;$ valeur de saturation : $48 V ;$
intervalle : de $t = 0$ à $t \approx 0,3 s$ (borne à relever précisément sur le DR).

Signature graphique à repérer sur le DR : pendant la saturation, la vitesse croît selon l'exponentielle de boucle ouverte sous $48$ V, de pente initiale $K_{BO} \times 48/\tau_{BO} = 1,68 m \cdot s^{-2}$, et non selon la
dynamique, bien plus rapide, de la boucle fermée. $\square$

**Commentaire du correcteur.** La question comporte trois demandes distinctes (intervalle, grandeur, valeur) : les trois doivent être traitées. Piège principal : désigner la vitesse comme grandeur
saturée. La vitesse n'est pas saturée, elle est limitée par la saturation de la commande — la confusion cause/effet est ici pénalisante. Second piège : oublier de montrer que la saturation existe; le
calcul $K_{P}\epsilon^{\prime}(0^{+}) = 710$ V le prouve en une ligne et vaut mieux qu'une affirmation. Troisième point :
l'accumulation intégrale pendant la saturation (windup) est un phénomène réel dont la mention est
appréciée, mais il ne faut pas prétendre la quantifier sans calcul.
## Partie IV — Remplissage des barges

**IV.1 — Gestion de l'assiette de la barge**

**Question 27**

**Stratégie.** Équilibre statique vertical de la barge flottante : poids et poussée d'Archimède se compensent. L'énoncé fournit le modèle (« soumise exclusivement à son poids et à la poussée d'Archimède
»); la poussée est le modèle global de l'action de contact répartie de l'eau sur la carène, et sa norme
vaut le poids du volume d'eau déplacé. La seule difficulté est géométrique : identifier le volume
immergé sur la figure 16.

**Rédaction.** Géométrie. La figure 16 montre une carène de type catamaran : deux flotteurs latéraux
de largeur $a = 1,25$ m chacun, séparés par un espace libre de $2,5$ m ( $1,25 + 2,5 + 1,25 = \ell = 5$ m).
Seuls les flotteurs sont immergés. Les éléments du socle étant supposés parallélépipédiques, le volume
immergé pour un enfoncement $h_{lm}$ vaut

$V_{im} = 2aLh_{lm}.$

Équilibre. La barge à vide, de masse $m_{B}$, est en équilibre sous l'action de son poids $-m_{B}g \vec{z}_{0}$ et
de la poussée $\rho_{e} V_{im} g \vec{z}_{0}$. La projection sur $\vec{z}_{0}$ donne $\rho_{e} V_{im} g = m_{B} g$, soit

$h_{lm} = \frac{m_{B}}{2\rho_{e} aL} h_{lm} = \frac{10000}{2 \times 1000 \times 1,25 \times 15} = \frac{10000}{37500} = 0,267 m.$

Soit $h_{lm} \approx 27$ cm, à comparer à la hauteur $h = 1$ m des flotteurs : la barge à vide n'utilise que
le quart de son tirant d'eau disponible, il reste $73$ cm de franc-bord pour la charge et l'assiette.
Contrôle : avec les six conteneurs pleins ( $6\times800 = 4,8$ t), l'enfoncement passerait à $0,39$ m, toujours
très inférieur à $1$ m. $\square$

**Commentaire du correcteur.** Le piège majeur est de prendre toute la largeur $\ell = 5$ m comme
surface portante : la figure 16 montre clairement le vide central sous le conteneur, on obtiendrait
alors $0,13$ m, soit deux fois trop peu. Deuxième piège : oublier le facteur $2$ (deux flotteurs) et n'en
compter qu'un. Troisième piège : introduire la hauteur $h = 1$ m dans le calcul — c'est la hauteur
disponible, pas l'enfoncement, qui est l'inconnue. Il faut enfin conclure par la comparaison $h_{lm} < h$ :
sans elle, on n'a pas vérifié que la barge flotte effectivement sur ses flotteurs.

**Question 28**

**Stratégie.** Barycentre de deux masses. Le décalage se mesure par rapport au centre de gravité
initial $G_{B}$, situé au milieu de la barge; il ne faut pas oublier que la masse totale augmente de $m_{c}$.

**Rédaction.** Prenons l'origine des abscisses en $G_{B}$, sur l'axe $\vec{y}_{0}$. La barge à vide (conteneurs vides
inclus) a pour masse $m_{B}$ et son centre de gravité est en $y = 0$. Le remplissage du seul conteneur 6
ajoute une masse $m_{c}$ au point $G_{c6}$ d'abscisse $y = b$. Le centre de gravité de l'ensemble vérifie

$(m_{B} + m_{c})\Delta y_{G} = m_{B} \times 0 + m_{c} \times b,$

d'où
$\Delta y_{G} = \frac{m_{c} b}{m_{B} + m_{c}} \Delta y_{G} = \frac{800 \times 6}{10000 + 800} = \frac{4800}{10800} = 0,44 m.$

Le centre de gravité se déplace donc de $44$ cm vers l'extrémité chargée, soit environ $3 \%$ de la longueur
de la barge. $\square$

**Commentaire du correcteur.** L'erreur la plus fréquente est de diviser par $m_{B}$ seul (on obtient
$0,48$ m) : la masse totale après remplissage est bien $m_{B} +m_{c}$. Seconde erreur : utiliser la charge des
six conteneurs alors que l'énoncé précise « le remplissage complet du conteneur 6 exclusivement ».
Troisième point de vigilance : $m_{B}$ est donné en tonnes et $m_{c}$ en kilogrammes — la conversion doit
être faite explicitement, c'est un classique des applications numériques sans calculatrice.

**Question 29**

**Stratégie.** Équilibre d'un solide soumis à deux glisseurs seulement : le théorème du moment impose
qu'ils soient portés par la même droite d'action.

**Rédaction.** La barge est soumise à deux actions mécaniques extérieures seulement : son poids,
glisseur de résultante $-(m_{B} + m_{c})g \vec{z}_{0}$ passant par le centre de gravité global $G$, et la poussée
d'Archimède, glisseur de résultante $+(m_{B} + m_{c})g \vec{z}_{0}$ passant par le centre de poussée $C_{P_{A}}$.

Le principe fondamental de la statique en résultante est déjà satisfait (les deux résultantes sont
opposées). Le théorème du moment en $G$ donne

$\vec0 = GC\vec_{P_{A}} \wedge (m_{B} + m_{c})g \vec{z}_{0},$

ce qui impose que $GC\vec_{P_{A}}$ soit colinéaire à $\vec{z}_{0}$ : les deux points sont sur la même verticale. En projection
sur $\vec{y}_{0}$ :
$y_{C_{PA}} = y_{G},$ soit $\Delta y_{C_{PA}} = \Delta y_{G} = 0,44 m$

Le centre de poussée doit donc se décaler de la même quantité que le centre de gravité : c'est ce
décalage que l'inclinaison de la coque doit produire. $\square$

**Commentaire du correcteur.** La justification par le théorème du moment est attendue : répondre « ils doivent être alignés » sans l'écrire ne vaut rien. Un point de vocabulaire utile : deux
glisseurs opposés forment un couple dont le moment est indépendant du point; l'annuler impose
un bras de levier nul. Piège conceptuel important : le centre de poussée n'est pas une propriété du
bateau mais de la forme de sa carène immergée ; c'est en s'inclinant que la barge déplace son centre
de poussée jusqu'à retrouver l'équilibre — d'où la question suivante.

**Question 30**

**Stratégie.** Géométrie élémentaire dans l'approximation des petits angles. La figure 18 donne les
enfoncements aux deux extrémités; leur différence sur la longueur définit la pente.

**Rédaction.** D'après la figure 18, l'enfoncement vaut $h_{lm} - z$ à une extrémité et $h_{lm} + z$ à l'autre,
distantes de $L$. La dénivellation du fond de coque entre les deux extrémités vaut donc $(h_{lm} + z) -$
$(h_{lm} - z) = 2z$, et
$tan\beta = \frac{2z}{L}.$

L'angle d'assiette étant petit (au plus $0,5^{\circ} \approx 9 \cdot 10^{-3}$ rad), $tan\beta \simeq \beta$ :

$\beta \simeq \frac{2z}{L} \Leftarrow\Rightarrow z = \frac{\beta L}{2}.$

Pour $\beta = 0,01$ rad :
$z = \frac{0,01 \times 15}{2} = 0,075 m = 7,5 cm.$

$\square$

**Commentaire du correcteur.** Le facteur $2$ est l'unique difficulté : $z$ est la demi-variation d'enfoncement, mesurée par rapport à l'enfoncement moyen $h_{lm}$ qui, lui, ne change pas (le volume immergé,
donc le déplacement, est imposé par le poids). Écrire $\beta = z/L$ est l'erreur type. Deuxième point :
justifier l'approximation des petits angles plutôt que l'appliquer tacitement — ici $\beta \leq 0,5^{\circ}$, l'écart
entre $tan\beta$ et $\beta$ est de $3\cdot10^{-5}$ en valeur relative, l'approximation est excellente. Troisième point : $\beta$
est en radians dans cette formule; l'énoncé passera en degrés à la figure 19, la conversion devra être
faite.

**Question 31**

**Stratégie.** Le centre de poussée est le centre d'inertie du volume immergé, à masse volumique
uniforme : c'est donc le centroïde de la surface immergée du profil longitudinal (figure 18), un
trapèze. On calcule ce centroïde par intégration directe, en décomposant la hauteur immergée en
une partie constante et une partie linéaire.

**Rédaction.** Repérons les points du fond de coque par leur abscisse $y$ le long de $\vec{y}_{b}$, comptée depuis
le milieu de la barge, $y \in [-L/2, L/2]$. L'enfoncement local varie linéairement de $h_{lm}-z$ en $y = -L/2$
à $h_{lm} + z$ en $y = +L/2$ :
$d(y) = h_{lm} + \frac{2z}{L} y.$

La largeur portante ( $2a$) étant constante, le centre de poussée suivant $\vec{y}_{b}$ est le centroïde de cette
surface :
$\int^{L/2} y d(y)dy$

$\Delta y_{C_{PA}} = \frac{-L/2}{L/2}.$
$\int_{-L/2} d(y)dy$

lvL'aaeuirdteénimommienragtéeeuerstvainucth $\int^{L/2}a^{-}n^{L}g^{/}é^{2}$ e, $\bigl(h$ c $e^{lm}$ qu $+$ i $e^{\frac{2z}{L}}$ st $y$ c $\bigr)$ o $d$ h $y$ ér $=$ en $ht^{l}a^{m}$ v $L$ ec(llaectoenrmseervlaintéioanirdeuesdtéipmlapcaeimr,edn'ti.nLtéegnraulme énrualtleeu)r:

$\int_{-L/2}^{L/2} \bigl(h_{lm} y + \frac{2z}{L}y^{2}\bigr)dy = 0 + \frac{2z}{L} \times \frac{L^{3}}{12} = \frac{z L^{2}}{6}.$

D'où
$\Delta y_{C_{PA}} = \frac{z L}{6h_{lm}}$

Application numérique avec $z = 0,075$ m, $L = 15$ m et l'enfoncement moyen de la barge chargée,
$h_{lm}^{\prime} = (m_{B} + m_{c})/(2\rho_{e}aL) = 10800/37500 = 0,288$ m :

$\Delta y_{C_{PA}} = \frac{0,075 \times 15}{6 \times 0,288} = \frac{1,125}{1,728} \approx 0,65 m.$

$\square$

$\vec{y}_{0}$
conteneur $h_{lm}-z C_{P_{A}}$ surface de l'eau
$h_{lm}+z$
$h$ eau $A$
$hlm \frac{\Delta y_{C_{P}}}{L}$

$a a$ profil : trapèze immergé, aire inchangée
section : seuls les deux flotteurs portent

**Figure 6** – À gauche, section transversale de la barge (figure 16) : la surface portante est $2aL$,
le vide central ne participe pas à la poussée. À droite, profil immergé avec assiette (figure 18) :
le trapèze conserve son aire $h_{lm}L$ mais son centroïde $C_{P_{A}}$ se décale vers l'extrémité enfoncée de
$zL/(6h_{lm})$.

**Commentaire du correcteur.** Le point délicat est de reconnaître que l'aire immergée ne change
pas : c'est ce qui permet d'écrire le dénominateur sans calcul et c'est la traduction de la conservation
du déplacement. Deuxième piège : intégrer entre $0$ et $L$ en oubliant de retrancher la position du
centre initial — d'où l'intérêt de centrer les abscisses en $y = 0$, où la parité rend les deux intégrales
immédiates. Troisième piège : confondre le centroïde du trapèze avec celui du seul « coin » ajouté
par l'inclinaison; le résultat serait alors de l'ordre de $L/3$, sans commune mesure. Enfin, le choix de
$h_{lm}$ dans l'application numérique doit être explicité : l'enfoncement moyen de la barge chargée vaut
$0,29$ m et non $0,27$ m, écart de $8 \%$ sans conséquence sur la conclusion.

**Question 32**

**Stratégie.** On assemble les trois résultats de la sous-partie : le décalage du centre de gravité (Q28),
la condition d'équilibre (Q29) et la relation angle/décalage. L'énoncé impose de partir de la courbe
de la figure 19; on le fait, puis on confronte cette lecture au modèle analytique de Q31, dont elle
s'écarte, et l'on signale l'écart comme le N.B. de l'énoncé y invite.

**Rédaction.** Exploitation de la figure 19 (démarche demandée). D'après Q28 et Q29, l'équilibre
de la barge dont le seul conteneur 6 est rempli exige $\Delta y_{C_{PA}} = \Delta y_{G} = 0,44$ m. La figure 19 est
une droite passant par l'origine, de pente lue sur deux points bien repérés — $(0,8^{\circ}, 0,052 m)$ et
$(1,6^{\circ}, 0,104 m)$ :
$\frac{\Delta y_{C_{PA}}}{\beta} \approx 6,5 \cdot 10^{-2} m \cdot deg^{-1}.$

Deux conclusions immédiates :
— l'assiette maximale admissible, $\beta_{max} = 0,5^{\circ}$, n'autorise qu'un décalage du centre de poussée de
$0,5 \times 6,5 \cdot 10^{-2} \approx 3,3 \cdot 10^{-2}$ m, soit $3$ cm;
— le décalage exigé, $0,44$ m, correspondrait à $\beta = 0,44/6,5\cdot10^{-2} \approx 6,8^{\circ}$, plus de treize fois la limite
admissible et très au-delà de la plage tracée.
En termes de charge : le moment de basculement admissible est celui qui produit $3$ cm de décalage,
soit une masse $m$ à $6$ m du centre telle que $m \times 6/(10000 + m) = 0,033$, c'est-à-dire $m \approx 55$ kg.
Remplir un conteneur d'extrémité de sa charge nominale ( $800$ kg) dépasse donc la limite d'un facteur
$15$.

Remplir un seul conteneur d'extrémité conduit à une assiette hors tolérance $(\beta \approx 7^{\circ} \gg 0,5^{\circ}).$
La répartition des déchets entre les six conteneurs doit donc être pilotée en
permanence : un système de régulation du remplissage est indispensable.

figure 19 (plage tracée)
$0.4$ prolongement $\circ$
$\beta \approx 6,8$
) exigence d'équilibre : $\Delta y_{G} = 0,44$ m
m(
$P^{A} \circ$
$y^{C} 0.2 5,0$
$\Delta$ et
i
mil

$0$
$0 1 2 3 4 5 6 7$
angle d'assiette $\beta$ (degrés)

**Figure 7** – Exploitation de la figure 19 (question 32) : l'équilibre impose $\Delta y_{C_{PA}} = \Delta y_{G} = 0,44$ m,
ce qui, en prolongeant la droite mesurée, demande une assiette d'environ $6,8^{\circ}$, treize fois la tolérance
de $0,5^{\circ}$.

**Remarque.** Écart entre la figure 19 et le modèle de la question 31 — signalé conformément au N.B.
de l'énoncé. Le modèle établi en Q31 donne, avec $z = \beta L/2$ (Q30),

$\Delta y_{C_{PA}} = \frac{zL}{6h_{lm}} = \frac{\beta L^{2}}{12h_{lm}} = \frac{15^{2}}{12 \times 0,288} \beta \approx 65\beta (m par rad) \approx 1,1 m \cdot deg^{-1},$

soit une pente environ dix-sept fois plus forte que celle de la figure 19 ( $6,5 \cdot 10^{-2} m \cdot deg^{-1}$). Avec
ce modèle, l'équilibre serait atteint pour $\beta = 0,44/1,1 \approx 0,39^{\circ}$, valeur inférieure — mais de peu —

à la tolérance. Les deux lectures ne coïncident donc pas; la copie retient la démarche explicitement
demandée par l'énoncé (« à partir de cette courbe »), tout en signalant l'incohérence. La conclusion, elle, ne change pas : même dans l'hypothèse la plus favorable, un unique conteneur d'extrémité
consomme déjà $78 \%$ de la tolérance d'assiette ( $0,39^{\circ}$ sur $0,5^{\circ}$), et le moment de basculement admissible ( $\rho_{e}g I \beta_{max}$ avec $I = 2aL^{3}/12 = 703 m^{4}$, soit $6,1 \cdot 10^{4} N \cdot m$, c'est-à-dire $1,0$ t à $6$ m) est
dépassé dès que deux conteneurs du même bord sont chargés. La régulation de la répartition reste
donc indispensable.

$\square$

**Commentaire du correcteur.** La question est courte mais elle exige un enchaînement : Q28
donne $\Delta y_{G}$, Q29 transfère cette valeur au centre de poussée, la courbe donne l'angle. Sauter l'étape
Q29 — c'est-à-dire ne pas dire pourquoi le décalage du centre de poussée doit valoir $0,44$ m —
vide la réponse de sa justification. Second piège : lire la courbe dans le mauvais sens, en entrant par
l'angle admissible plutôt que par le décalage imposé. Troisième point, plus général : lorsqu'un modèle
analytique et une courbe fournie divergent d'un facteur $17$, la conduite attendue d'un candidat est
celle qu'indique le N.B. de la première page — signaler l'écart, choisir explicitement la voie suivie et
justifier ce choix. Dissimuler l'un des deux résultats serait la seule vraie faute.

**IV.2 — Commande du convoyeur intermédiaire**

**Question 33**

**Stratégie.** Deux étapes indépendantes. D'abord la cinématique : remonter la chaîne poulie-poulietambour de la figure 21 pour obtenir la vitesse linéaire du tapis de la navette. Ensuite la condition
de répartition uniforme : les déchets, uniformément répartis sur les $2,5$ m de la navette, doivent se
retrouver uniformément répartis sur le $1$ m du conteneur, ce qui fixe le rapport des deux vitesses.

**Rédaction.** Vitesse du tapis de la navette. D'après la figure 21, l'arbre moteur du tapis tourne
à $\omega_{mT} = 50 rad \cdot s^{-1}$ et porte la poulie motrice de diamètre primitif $D_{m} = 40$ mm; la courroie
entraîne la poulie réceptrice $D_{R} = 160$ mm, solidaire du tambour d'entraînement $D_{T} = 200$ mm. La
courroie ne glissant pas, les vitesses périphériques des deux poulies sont égales :
$\omega_{R} = \omega_{mT} \frac{D_{m}}{D_{R}} = 50 \times \frac{40}{160} = 12,5 rad \cdot s^{-1},$

puis le tapis, entraîné sans glissement par le tambour :
$v_{tapis} = \omega_{R} \frac{D_{T}}{2} = 12,5 \times 0,1 = 1,25 m \cdot s^{-1}.$

Condition de répartition uniforme. Pendant le vidage, la navette recule à la vitesse $v_{\ell}$ tandis que
son tapis défile en sens inverse à $v_{tapis}$ : les déchets tombent tous par le même bord de la navette,
dont la position au sol se déplace à $v_{\ell}$. Un élément de déchets situé à la distance $s$ de ce bord tombe
à l'instant $t = s/v_{tapis}$, donc à l'abscisse au sol $x_{0} - v_{\ell} s/v_{tapis}$. L'application $s \mapsto x$ est affine : une
répartition uniforme sur la navette donne une répartition uniforme dans le conteneur — c'est bien
le cas — et la longueur $\ell_{nav} = 2,5$ m de la navette se transforme en une longueur $(v_{\ell}/v_{tapis})\ell_{nav}$ au
sol. Pour que celle-ci coïncide avec la largeur $\ell = 1$ m du conteneur :
$\frac{cont}{-1}$
$= \frac{\ell_{cont}}{\ell_{nav}} =\Rightarrow v_{\ell} = v_{tapis} \frac{\ell_{cont}}{\ell_{nav}} = 1,25 \times \frac{1}{2,5} = 0,50 m \cdot s$
$v_{\ell}$
$v_{tapis}$

Contrôle de cohérence : à cette vitesse, la navette met $1/0,5 = 2$ s pour traverser le conteneur,
exactement le temps qu'il faut au tapis pour défiler de $2,5$ m à $1,25 m \cdot s^{-1}$. Les $3$ s pendant
lesquelles le tapis continue à tourner après l'arrêt de la navette constituent donc une marge, destinée
à évacuer les derniers déchets. $\square$

**Commentaire du correcteur.** Trois pièges de calcul et un de raisonnement. Calcul : inverser
le rapport des poulies (on trouverait $20 m \cdot s^{-1}$, absurde pour une navette); utiliser le diamètre du
tambour au lieu de son rayon; oublier de convertir les millimètres. Raisonnement : croire que la
vitesse de la navette doit être égale à celle du tapis. Le critère est un rapport de longueurs, pas une
égalité de vitesses — la navette est deux fois et demie plus large que le conteneur, elle doit donc
avancer deux fois et demie moins vite que son tapis ne défile. Il faut enfin remarquer que le sens
inverse des deux mouvements est ce qui permet le dépôt : si la navette suivait son tapis, tous les
déchets tomberaient au même endroit.

**Question 34**

**Stratégie.** Le diagramme d'états se déduit littéralement du texte de la sous-partie IV.2, qui décrit
deux scénarios : bacs 2 à 6 (approche rapide, puis vidage en reculant) et bac 1 (approche lente avec
vidage simultané). On identifie les états (activités durables), les transitions et leurs événements ou
conditions de garde, en n'utilisant que les notations imposées : événements Bac1, Bac2a6, Det1,
Det2,!Det1,!Det2; activités Vr+, Vr$-$, Vl+, Vl$-$, T+, T$-$.

**Rédaction.** Convention de sens. Le sens $+$ est celui de la mise en position (figure 20, vers la
droite); le sens $-$ celui du vidage et du retour. On note T+ (resp. T$-$) le défilement du tapis qui
transporte les déchets dans le sens $+$ (resp. $-$). L'énoncé impose que le tapis tourne « dans le sens
inverse de celui du mouvement de la navette » : la navette reculant (Vl$-$) pour les bacs 2 à 6, le
tapis est en T+; la navette avançant (Vl+) pour le bac 1, le tapis est en T$-$.

Branche bacs 2 à 6. Depuis l'état de repos, l'événement Bac2a6 lance le déplacement rapide
Vr+; le front montant du détecteur 2 (Det2) provoque l'inversion : la navette repart en Vl$-$ et le
tapis démarre en T+, c'est la phase de vidage; le front descendant du détecteur 1 (!Det1) arrête la
navette, le tapis poursuit seul en T+ pendant $3$ s; à l'échéance de la temporisation, retour en Vr$-$
vers la position initiale.
Branche bac 1. L'événement Bac1 lance directement le déplacement lent Vl+ avec le tapis en T$-$;
le front descendant du détecteur 2 (!Det2) arrête la navette, le tapis poursuit seul en T$-$ pendant
$3$ s; puis retour en Vr$-$.

Bac2a6 **Mise en po-** Det2 **Vidage bacs 2 à 6** !Det1 **Fin de vidage**
**sition 2–6** do : Vl$-$ et T+ do : T+ (nado : Vr+ vette à l'arrêt)
after(3 s)
**Repos** position initiale atteinte
navette en position **Retour**
initiale (ac- do : Vr$-$
cumulation)
after(3 s)
**Mise en position Fin de vidage**
Bac1 **et vidage bac 1** !Det2 do : T$-$ (nado : Vl+ et T$-$ vette à l'arrêt)

**Figure 8** – Diagramme d'états du fonctionnement de la navette (question 34). Deux branches : bacs
2 à 6 (approche rapide puis vidage en marche arrière lente) et bac 1 (approche lente avec vidage
simultané). Les deux branches convergent vers l'état de retour rapide.

$\square$

**Commentaire du correcteur.** Le programme précise le vocabulaire à employer : état, transition,
événement, condition de garde, activité, action. Les activités durables (Vr+, Vl$-$, T+...) se placent
dans les états, les événements (Det2,!Det1, Bac1...) sur les transitions : les intervertir est la faute

structurelle la plus fréquente. Quatre pièges de fond. (i) Oublier l'état de fin de vidage tapis seul,
alors que le texte insiste sur les $3$ s. (ii) Ne pas distinguer front montant (Det) et front descendant
(!Det) : pour les bacs 2 à 6 le déclenchement du vidage se fait sur Det2 montant et l'arrêt sur Det1
descendant. (iii) Attribuer au bac 1 la même séquence qu'aux autres alors que le texte la modifie
explicitement (pas de phase rapide, sens du tapis inversé, arrêt sur!Det2). (iv) Faire tourner le tapis
pendant la phase d'approche rapide des bacs 2 à 6 : les déchets tomberaient à côté.
## Partie V — Autonomie du système

**Question 35**

**Stratégie.** L'énergie consommée est l'intégrale de la puissance sur les $24$ heures : graphiquement,
l'aire sous la courbe. La méthode attendue est l'approximation de cette aire par des figures élémentaires, tracées sur le DR.

**Rédaction.** L'énergie consommée sur $24$ h vaut

$E = \int_{0}^{24h} P(t)dt,$

c'est-à-dire l'aire comprise entre la courbe $P(t)$ et l'axe des temps. La courbe étant lissée, la méthode
de mesure est la suivante :
(1) délimiter sur le tracé les phases à puissance sensiblement constante (plateaux) et les phases de
transition;
(2) approcher chaque plateau par un rectangle $P_{i} \times \Delta t_{i}$ et chaque transition par un trapèze $\frac{1}{2}(P_{i} +$
$P_{i+1})\Delta t_{i}$ ; ces rectangles et trapèzes constituent les « tracés justificatifs » demandés;
$\frac{\sum_{i}}{P} \frac{P}{P}$
(3) sommer : $E = P_{i} \Delta t_{i}$, avec en kW et $t$ en heures pour obtenir directement des kWh;
(4) contrôle : $E = \times 24$ h, où est la puissance moyenne, dont on peut estimer la valeur en
équilibrant visuellement les aires au-dessus et au-dessous d'une horizontale.
Vérification d'unité : $1 kW \times 1 h = 3,6 \cdot 10^{6}$ J.

Réserve. La courbe de puissance figure sur le DR, non reproduit dans l'énoncé fourni : aucune
valeur numérique n'est avancée ici. On dispose néanmoins d'un ordre de grandeur de contrôle, tiré
de la partie III : la motorisation du convoyeur seule appelle en régime établi $C_{m} \omega_{m} = 6,7 \times 100 =$
$6,7 \cdot 10^{2}$ W de puissance mécanique, soit près de $1$ kW électrique compte tenu des rendements du
moteur et du variateur. Une journée de chargement extrême, où le convoyeur fonctionne l'essentiel
du temps, conduit donc à une énergie de l'ordre de plusieurs dizaines de kWh — ordre de grandeur
qui sera exploité en Q36. $\square$

**Commentaire du correcteur.** L'énoncé demande explicitement des tracés justificatifs : une valeur d'énergie sans découpage apparent ne peut pas être créditée. Piège d'unité, le plus coûteux :
mélanger watts et kilowattheures, ou intégrer en secondes puis annoncer des kWh sans conversion.
Piège de méthode : ne relever que la puissance maximale et la multiplier par $24$ h, ce qui surestime
largement l'énergie — la courbe est très irrégulière puisque la navette et le convoyeur ne fonctionnent
pas en permanence.

**Question 36**

**Stratégie.** La question se ramène à une comparaison entre l'énergie disponible dans les batteries
(capacité $\times$ profondeur de décharge admissible) et l'énergie consommée. Le transfert étant sans perte
par hypothèse, le critère est direct.

**Rédaction.** La capacité des batteries est $C_{batt} = 20$ kWh, mais la décharge maximale admissible
est de $80 \%$ : au-delà, la durée de vie d'un accumulateur lithium-ion chute. L'énergie réellement
mobilisable vaut donc
$E_{disp} = 0,80 \times 20 = 16 kWh.$

sLeeultermanesnftersti batteries $\rightarrow$ système étant supposé sans perte, l'autonomie sur $24$ h est assurée si et

$E \leq E_{disp} = 16 kWh \Leftarrow\Rightarrow P \leq \frac{16 kWh}{24 h} = 0,67 kW$

Le critère se lit donc directement : les batteries seules suffisent si et seulement si la puissance moyenne
relevée sur les 24 heures de la journée de chargement extrême reste inférieure à $670$ W.
Cette borne est très basse au regard du système étudié : d'après la partie III, le seul moteur
du convoyeur consomme déjà de l'ordre de $1$ kW électrique lorsqu'il tourne à charge nominale, et il
faut y ajouter la motorisation de la navette (moto-réducteur de déplacement et moteur du tapis),
l'électronique de commande, les capteurs, la caméra et la transmission de données. Sur une journée
de chargement extrême, où le convoyeur tourne la majeure partie du temps, la puissance moyenne
dépasse nécessairement ce seuil de $670$ W. La conclusion attendue est donc que les batteries seules
ne permettent pas d'assurer $24$ h de fonctionnement dans ces conditions : une recharge par les panneaux en cours de journée est indispensable, ce que la sous-partie suivante confirme en s'intéressant
précisément au temps de charge. La comparaison numérique définitive suppose la lecture de $E$ sur
le DR. $\square$

**Commentaire du correcteur.** L'erreur la plus fréquente est d'utiliser les $20$ kWh nominaux au
lieu des $16$ kWh utiles : la contrainte de décharge à $80 \%$ est explicitement donnée, l'ignorer fausse
le résultat de $25 \%$. Seconde erreur : confondre capacité (kWh) et puissance (kW), ou comparer
$20$ kWh à une puissance. Troisième point : la question demande de « déterminer si », il faut donc
trancher — un calcul sans conclusion ne répond pas. Enfin, le raisonnement gagne à expliciter le
critère sous forme de puissance moyenne : il est plus parlant physiquement et fournit un ordre de
grandeur immédiatement comparable aux résultats de la partie III.

**Question 37**

**S** ctre **t** as **r** ns **a** isf **t** fse **é** r **g**:t **i** l **e** av**.** efrrsaBcleitlsiaonbnadtdeteerppiueusiis.sssLaanenccteeemscurprêstledaeecffchehacaîtnrigeveepmeasentnntleeapruraxopdp $\rightarrow$ uoitretbad(teetnelsr'oéienlesei,rllgaeivmeeecàndtr)ee,sutpxituuriesenrld'àeeffimcecetantcetistpésuudicsu--

sance utile.

**Rédaction.** La puissance transmise aux batteries vaut

$P_{batt} = \eta \times \tau \times P_{max}, \eta = 0,80 ($ efficacité de transfert$), P_{max} = 5,6 kW.$

L'énergie à restituer est celle qui a été prélevée, soit $E_{disp} = 16$ kWh (décharge de $80 \%$).
Ensoleillement optimal ( $\tau = 0,60$) :

$P_{batt} = 0,80 \times 0,60 \times 5,6 = 2,69 kW, t_{min} = \frac{16}{2,69} \approx 5,9 h \approx 6 h.$

Journée normale ( $\tau = 0,30$) : la puissance est exactement moitié moindre, donc le temps double :

$P_{batt} = 1,34 kW, t_{norm} = \frac{16}{1,34} \approx 11,9 h \approx 12 h.$

$t_{min} \approx 6 h$ (ensoleillement optimal)$, t_{norm} \approx 12 h$ (journée normale)

Conclusion. Six heures de plein soleil suffisent à reconstituer la réserve : c'est compatible avec
une belle journée. En revanche, douze heures dans des conditions normales représentent la totalité,
voire davantage, de la durée d'ensoleillement utile d'une journée moyenne — et ce calcul suppose que
rien n'est consommé pendant la charge, ce qui est faux puisque le système fonctionne en continu. En
pratique, les panneaux doivent alimenter le système et recharger les batteries : le dimensionnement
est donc juste, sans marge. Le système ne tient que si les journées de chargement extrême sont rares
et si l'ensoleillement est bon; une succession de journées chargées et couvertes conduirait à une
décharge progressive et à l'arrêt du convoyeur.
Variante. Si l'on souhaite recharger la totalité des $20$ kWh (batteries pleines et non seulement
remises au niveau initial), les temps deviennent $7,4$ h et $14,9$ h, ce qui renforce la conclusion. $\square$

$\times\tau$ **(0,60 ou 0,30) décharge** $\leq 80 \%$
**Système**
$\frac{\times\eta = 0,80}{2,7 kW / 1,3 kW} \frac{soit 16 kWh util}{,67 kW pour te}$ **(convoyeur, navette,**
**Panneaux Batter es**
$P^{max} = 5,6$ **kW 20 k** $W^{\frac{ies}{P}}$ **h** $\leq 0$ **nir 24 éhlectronique)**

**Figure 9** – Chaîne énergétique du système (questions 36 et 37) : la double atténuation ensoleillement
$\times$ efficacité de transfert ramène les $5,6$ kW crête à $1,3$ kW utiles dans des conditions normales, d'où
un temps de charge de $12$ h pour $16$ kWh.

**Commentaire du correcteur.** Trois pièges. (i) Oublier l'un des deux facteurs : le rendement de
transfert $0,80$ et le facteur d'ensoleillement $0,60$ ou $0,30$ se multiplient, ils ne s'additionnent ni ne
se substituent. (ii) Recharger $20$ kWh alors que seuls $16$ kWh ont été prélevés : l'énoncé ayant fixé
la décharge maximale à $80 \%$, c'est cette énergie qu'il faut restituer; mentionner l'autre convention
est apprécié, la confondre ne l'est pas. (iii) Conclure « c'est suffisant » sans remarquer que la charge
et la consommation sont simultanées : le mot « Conclure » de l'énoncé attend précisément cette
lucidité d'ingénieur. Sans calculatrice, le second calcul ne se refait pas : la puissance est deux fois
plus faible, le temps est donc exactement double.
## Partie VI — Conclusion

**Question 38**

**Stratégie.** Deux estimations et une comparaison. La première demande de déterminer le nombre
de systèmes nécessaires, ce qui se déduit du rapport entre la pollution à intercepter et la capacité
annuelle d'un « Interceptor » — c'est le sens de « efficacité similaire ». La seconde est un simple produit tonnage $\times$ coût unitaire. La conclusion doit mettre ces sommes en regard du coût de l'inaction,
chiffré en partie I.

**Rédaction.** Nombre de systèmes. Chaque « Interceptor » extrait $1000$ tonnes de déchets par an.
La pollution issue des $1000$ rivières les plus polluantes s'élève à $2 \cdot 10^{6}$ tonnes par an. À efficacité
identique, il faut donc
$N = \frac{2 \cdot 10^{6}}{1 \cdot 10^{3}} = 2 \cdot 10^{3}$ systèmes$,$

soit en moyenne deux « Interceptor » par rivière — ce qui est cohérent avec le fait qu'une grande
rivière comporte plusieurs bras.
Coût d'implantation. À $5$ millions d'euros l'unité (réalisation, implantation, infrastructures d'accueil) :

$C_{impl} = 2 \cdot 10^{3} \times 5 \cdot 10^{6} = 1 \cdot 10^{10}$ £$,$ soit $10$ milliards d'euros (investissement)

Coût des filières de recyclage. Le traitement coûte $200$ £ par tonne, pour $2 \cdot 10^{6}$ tonnes par an :

$C_{recy} = 2 \cdot 10^{6} \times 200 = 4 \cdot 10^{8}$ £ $\cdot$ a $n^{-1},$ soit $400$ millions d'euros par an (fonctionnement)

Conclusion. Ces sommes doivent être comparées au coût de l'inaction estimé en partie I : environ
$19$ milliards de dollars par an pour $87$ pays côtiers, pour la seule année 2018. L'investissement total
( $10$ G£), consenti une fois, représente donc environ la moitié d'une seule année de dommages; le
fonctionnement annuel ( $0,4$ G£) en représente $2 \%$. Rapporté aux $15$ « Interceptor » actuellement
en service, l'effort demandé est un facteur $130$ — considérable industriellement, dérisoire économiquement.
À l'échelle mondiale, l'opération est donc très largement rentable, et l'obstacle n'est pas le montant global mais sa répartition : comme le souligne la partie I, les États qui émettent la pollution
ne sont pas ceux qui en supportent les coûts, et ce sont précisément ceux qui « ne sont pas en
capacité financière » de construire des filières de recyclage. Le verrou est donc politique et financier
— mécanismes de financement international, transferts — plus que technique. On ajoutera que ces
chiffres ne comptent que la pollution fluviale interceptée : ils ne traitent ni le stock déjà présent en
mer, ni les $20 \%$ de pollution issus des rivières non équipées. $\square$

**Commentaire du correcteur.** L'erreur décisive est de multiplier $1000$ rivières par $5$ M£ et
d'annoncer $5$ milliards : l'énoncé demande d'« estimer le coût d'une implantation massive [...] afin
d'empêcher la pollution de parvenir aux océans », et la phrase « en considérant une efficacité similaire
des potentiels systèmes implantés » est là pour imposer le calcul du nombre de systèmes ( $2000$) à
partir de la capacité unitaire ( $1000$ t/an). Deuxième erreur : additionner les $10$ G£ et les $0,4$ G£
sans distinguer un investissement d'un coût annuel — ce sont deux grandeurs de natures différentes,
l'une en euros, l'autre en euros par an. Troisième point : la question dit « Conclure sur les sommes
mises en jeu »; une conclusion qui ne compare pas ces montants à un ordre de grandeur de référence
(les $19$ milliards de dollars de la partie I, ou un budget public) ne conclut rien. Enfin, un contrôle
de vraisemblance est toujours bienvenu : $2000$ systèmes pour $1000$ rivières, c'est deux par rivière —
un résultat plausible, là où $200000$ systèmes eût dû alerter.

**FIN**
