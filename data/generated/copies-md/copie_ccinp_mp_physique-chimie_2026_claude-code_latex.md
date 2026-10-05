# Copie de Physique-Chimie

CCINP, épreuve spécifique — filière MP, session 2026
Notre Terre : attractive, si chaleureuse et... magn(if)(ét)ique

Avertissement. Le rapport du jury de la session 2026 n'est pas publié à la date de rédaction
(parution attendue à l'automne). Ce document a donc été écrit à partir du seul énoncé et des
programmes officiels de physique-chimie MPSI/MP (arrêté 2021) : c'est une copie rédigée comme
elle devrait l'être le jour de l'épreuve, pas un corrigé officiel. Les blocs « Commentaire du correcteur »
ne citent aucun rapport et n'avancent aucune statistique : ils signalent les pièges intrinsèques de
chaque question.

Thème et fil directeur. Le sujet fait le tour de la Terre en six parties indépendantes, toutes
construites sur le même mouvement de pensée : modéliser la Terre par une sphère homogène, puis
mesurer l'écart entre ce modèle et la réalité. La partie I traite le champ de gravitation par analogie
électrostatique et montre qu'un gisement de pétrole se voit au gravimètre; la partie II ajoute la
rotation propre et en déduit l'aplatissement du géoïde; la partie III mesure $g$ par interférométrie
sur une masse en chute libre; la partie IV quitte la physique pour la chimie du calcaire et de l'argile
(équilibres hétérogènes, formules de Bogue en Python, acido-basicité des pluies); la partie V établit
le profil thermique interne par diffusion thermique avec source radioactive; la partie VI modélise le
champ magnétique par un dipôle centré.
Le fil rouge numérique est remarquable : le même ordre de grandeur, $10^{-3}$, revient pour le terme
centrifuge (partie II) et pour l'aplatissement; et la partie V se conclut sur une contradiction féconde
— le flux géothermique mesuré vaut près de trois fois la puissance radiogénique de la partie V.2,
preuve que la Terre se refroidit encore.

Carte stratégique. Les six parties sont indépendantes et de longueurs très inégales : 33 questions
au total, dont 10 pour la seule partie V. Un ordre de traitement raisonnable, du plus rentable au
plus coûteux :
1. Partie VI (Q30–Q33, 4 questions) et partie V.1 (Q20–Q21, 2 questions) : du cours pur, à
expédier en moins de trente minutes. La ligne de champ $r = K sin^{2} \theta$ et la résistance thermique
$R_{th} = \ell/(\lambda s)$ sont des résultats à savoir.
2. Parties I et II (Q1–Q8) : l'analogie gravitation/électrostatique est un grand classique; seules
Q6 et Q8 demandent un vrai calcul d'approximation.
3. Partie IV (Q11–Q19) : la chimie est ici très guidée. Q13–Q15 ne coûtent que de la rigueur
comptable, Q14 est la seule question de programmation du sujet.
4. Partie V.2 (Q22–Q29) : longue mais linéaire; chaque question prépare la suivante, une erreur
en Q25 ne se rattrape pas en Q26.
5. Partie III (Q9–Q10) : la plus technique, car il faut construire soi-même le bilan de chemin
optique du Mach-Zehnder à partir de la figure; à garder pour la fin si le temps manque.
Questions discriminantes, c'est-à-dire celles où l'on gagne réellement des points : Q8 (développement
limité correctement mené et exploité), Q10 (comptage des chemins optiques et exploitation d'une
droite expérimentale), Q12 (raisonner sur deux équilibres hétérogènes simultanés), Q14 (matrice
de Bogue), Q19 (pH imposé par une phase gazeuse), Q26 (lecture graphique justifiée) et Q29d
(commentaire physique, pas seulement numérique).

**Conventions.** Les applications numériques sont menées avec un seul chiffre significatif quand
l'énoncé l'y autorise, en utilisant la table de $log_{10}$ de l'annexe. On note $\vec{u}_{r},\vec{u}_{\theta},\vec{u}_{\varphi}$ la base sphérique
et $\vec{u}_{z}$ le vecteur unitaire de l'axe des pôles.
## Partie I — Champ gravitationnel et champ de pesanteur

**Question Q1**

**Stratégie.** Les deux champs ont la même structure en $1/r^{2}$ ; il suffit d'écrire les deux expressions
côte à côte et de lire la correspondance terme à terme. Le théorème de Gauss gravitationnel s'obtient
alors par simple substitution dans le théorème de Gauss électrostatique, dont le programme MP
précise qu'il est admis.
**Rédaction.** Une masse ponctuelle $m$ placée en $O$ crée en $M$, avec $O\vec M = r \vec{u}_{r}$ :

$\vec{G}(M) = - \frac{Gm}{r^{2}} \vec{u}_{r},$ tandis qu'une charge ponctuelle $q$ crée $\vec{E}(M) = \frac{q}{4\pi\epsilon_{0}r^{2}} \vec{u}_{r}.$

Le champ gravitationnel est toujours attractif (signe $-$), le champ électrostatique est répulsif pour
$q > 0$ : c'est la seule différence de structure. L'identification

$\frac{q}{4\pi\epsilon_{0}} \leftarrow\rightarrow -Gm$

donne les analogues : $q \leftarrow\rightarrow m$ et $\epsilon \leftarrow\rightarrow -\frac{1}{4\pi G}$.
$\frac{0}{\vec \vec}$

Le théorème de Gauss électrostatique s'écrit $\int_{S}\int E\cdot dS_{ext} = Q_{int}/\epsilon_{0}$ ( $S$ fermée). En y substituant
les analogues précédents, on obtient l'énoncé gravitationnel : le flux du champ gravitationnel sortant
d'une surface fermée $S$ est égal à $-4\pi G$ fois la masse contenue dans le volume $V$ délimité par $S$ :

$\int_{S}\int_{fermée} \vec{G}(P) \cdot d\vec{S}_{ext} = -4\pi G\int\int_{V}\int \mu(P)d\tau$

$d\vec{S}_{ext}$ étant orienté vers l'extérieur de $S$. $\square$

**Commentaire du correcteur.** Trois fautes guettent. (i) Oublier le signe $-$ : il porte toute la
physique (la gravitation est attractive, donc le flux sortant est négatif autour d'une masse) et il se
propage dans tout le sujet. (ii) Écrire $\epsilon_{0} \leftrightarrow 1/(4\pi G)$ sans le signe : l'analogue de la permittivité est
négatif, ce qui est précisément la trace de l'attraction. (iii) Énoncer le théorème sans préciser que $S$ est
fermée et orientée vers l'extérieur : un théorème de Gauss sans surface fermée n'est pas un théorème
de Gauss. Le programme MP mentionne explicitement que « les analogies avec la gravitation sont
centrées sur l'application du théorème de Gauss » : cette question est donc du cours strict.

**Question Q2**

**Stratégie.** La distribution est à symétrie sphérique : on applique le théorème de Gauss sur une
sphère centrée en $O$, après avoir justifié la forme du champ par les symétries. Deux domaines à
distinguer, l'extérieur et l'intérieur — c'est un cas dégénéré classique, oublier l'intérieur, c'est ne
traiter que la moitié de la question.
**Rédaction.** Symétries et invariances. La distribution (boule homogène de centre $O$) est invariante par toute rotation autour de $O$ : $\vec{G}$ ne dépend que de $r$. Tout plan contenant $O$ et $M$ est
plan de symétrie de la distribution, donc $\vec{G}(M)$ appartient à leur intersection, la droite $(OM)$ :
$\vec{G}(M) = G(r)\vec{u}_{r}$.

Théorème de Gauss sur la sphère $S_{r}$ de centre $O$ et de rayon $r$, de surface $4\pi r^{2}$, sur laquelle $G(r)$
est uniforme :
$\int_{Sr}\int \vec{G} \cdot d\vec{S}_{ext} = 4\pi r^{2}G(r) = -4\pi GM_{int}(r).$

À l'extérieur ( $r \geq R_{T}$) : $M_{int} = M_{T} = \frac{4}{3}\pi R_{T}^{3}\mu_{T}$, d'où

$3$
$\vec{G}_{T}(M) = -\frac{GM_{T}}{r^{2}}\vec{u}_{r} = -\frac{4\pi G\mu_{T}R_{T}}{3r^{2}} \vec{u}_{r} (r \geq R_{T}).$

Une sphère homogène crée donc à l'extérieur le même champ que toute sa masse concentrée en son
centre.
À l'intérieur ( $r \leq R_{T}$) : $M_{int} = \frac{4}{3}\pi r^{3}\mu_{T}$, d'où

$\vec{G}_{T}(M) = -\frac{4\pi G\mu_{T}}{3} r \vec{u}_{r} (r \leq R_{T}),$

champ nul au centre et croissant linéairement en norme jusqu'à la surface. Les deux expressions se
raccordent bien en $r = R_{T}$, où $\Vert\vec{G}_{T}\Vert = \frac{4}{3}\pi G\mu_{T}R_{T} = GM_{T}/R_{T}^{2}$. $\square$

**Commentaire du correcteur.** L'énoncé demande le champ « en tout point de l'espace » : ne
traiter que $r > R_{T}$ ampute la réponse de moitié. Le raccordement en $r = R_{T}$ est le contrôle gratuit
à écrire : il ne coûte qu'une ligne et prouve que les deux calculs sont cohérents. Enfin, l'argument
de symétrie doit précéder l'application du théorème : sans lui, rien ne permet de sortir $G(r)$ de
l'intégrale de flux.

**Question Q3**

**Stratégie.** Le principe de superposition est ici un artifice de découpage : la Terre avec sa poche
de pétrole est la superposition de la Terre pleine homogène de masse volumique $\mu_{T}$ et d'une sphère
de rayon $r^{\prime}$ centrée en $C$ portant la masse volumique algébrique $\mu_{p} - \mu_{T}$ (négative). Le champ de
cette sphère fictive se calcule par Q2, car $M$ lui est extérieur ( $d > r^{\prime}$ puisque $r^{\prime}/d = 1/2$).

**Rédaction.** Le point $M$ est à la surface de la Terre, sur la verticale $OCZ$ : on y a $\vec{u}_{r} = \vec{u}_{z}$, et
$C\vec M = d\vec{u}_{z}$.
Terre sans poche (Q2, $r = R_{T}$) : $\vec{G}_{T}(M) = -\frac{4\pi G\mu_{T}R_{T}}{3} \vec{u}_{z}$.

Sphère correctrice de centre $C$, de rayon $r^{\prime}$ et de masse volumique $\mu_{p} - \mu_{T}$ : sa masse est
$m^{\prime} = \frac{4}{3}\pi r^{\prime3}(\mu_{p} - \mu_{T})$ et $M$ lui est extérieur, donc

$\prime3 \prime3$
$\vec{G}_{corr}(M) = -\frac{Gm^{\prime}}{d^{2}} \vec{u}_{z} = -\frac{4\pi Gr (\mu_{p} - \mu_{T})}{3d^{2}} \vec{u}_{z} = +\frac{4\pi Gr (\mu_{T} - \mu_{p})}{3d^{2}} \vec{u}_{z}.$

Par superposition :

$\bigl[ \prime3 \bigr]$
$\vec{G}_{Tp}(M) = G_{Tp}(M)\vec{u}_{z} = -\frac{4\pi G}{3} \mu_{T}R_{T} - \frac{r (\mu_{T} - \mu_{p})}{d^{2}} \vec{u}_{z}.$

La variation relative demandée vaut alors

$\prime3$
$-\frac{4\pi G}{3} \frac{r (\mu_{T} - \mu_{p})}{d^{2}} \bigl( \bigr)\bigl( \bigr)^{2}$
$\epsilon = \frac{G_{T}(M) - G_{Tp}(M)}{G_{T}(M)} = =\Rightarrow \epsilon = 1 - \frac{\mu_{p}}{\mu_{T}} \frac{r^{\prime}}{d} \frac{r^{\prime}}{R_{T}}$
$-\frac{4\pi G}{3}\mu_{T}R_{T}$

$\bigl( \bigr)^{2}$
(on a écrit $\frac{r^{\prime3}}{d^{2}R_{T}} = \frac{r^{\prime}}{d} \frac{r^{\prime}}{R_{T}}$ pour faire apparaître les rapports fournis).

Sens de la variation. Comme $\mu_{p} < \mu_{T}$, la masse $m^{\prime}$ ajoutée est négative : la poche de pétrole
revient à retirer de la masse sous le point $M$. Le champ correcteur est dirigé selon $+\vec{u}_{z}$, c'est-àdire vers le haut, en sens contraire du champ terrestre : les deux composantes algébriques vérifient
$G_{Tp} > G_{T}$ alors qu'elles sont toutes deux négatives, donc $\Vert\vec{G}_{Tp}\Vert < \Vert\vec{G}_{T}\Vert$. **En présence de pétrole,**
**le champ gravitationnel est moins intense.** C'est bien ce qu'on attend : on a remplacé de la
roche dense par un fluide léger.
Application numérique. Avec $\mu_{p}/\mu_{T} = 1/6$, $r^{\prime}/d = 1/2$ et $r^{\prime}/R_{T} = 10^{-3}/4 = 2,5 \cdot 10^{-4}$ :

$\epsilon = \frac{5}{6} \times \frac{1}{4} \times 2,5 \cdot 10^{-4} = 5,2 \cdot 10^{-5} \approx 5 \cdot 10^{-5} .$

Commentaire. La précision relative des gravimètres, $10^{-8}$, est plus de mille fois meilleure que
l'anomalie cherchée : le gisement est donc très largement détectable, et la gravimétrie constitue une
méthode de prospection pétrolière parfaitement opérationnelle. $\square$

$Z$

$\prime M$
Terre : $\mu_{T} C r$
$d$
pétrole

$O R_{T}$

**Figure 1** – Géométrie de la question Q3 : la Terre homogène de masse volumique $\mu_{T}$ contient une
poche sphérique de pétrole de rayon $r^{\prime}$ centrée en $C$, à la distance $d$ du point de mesure $M$ situé à
la surface sur la verticale $OCZ$.

**Commentaire du correcteur.** La difficulté est le signe de la masse fictive : on n'ajoute pas une
sphère de masse volumique $\mu_{p}$, on ajoute la différence $\mu_{p} -\mu_{T}$, sans quoi la masse de roche déplacée
est comptée deux fois. Deuxième piège : utiliser l'expression du champ à l'extérieur de la sphère
correctrice suppose $d > r^{\prime}$ ; c'est vrai ici ( $r^{\prime}/d = 1/2$) mais cela se dit. Troisième piège : conclure
sur le sens de variation à partir de la seule valeur algébrique sans se souvenir que $G_{T} < 0$ — un
raisonnement en normes, écrit explicitement, évite l'erreur de signe. Enfin, l'application numérique
se mène sans calculatrice : $\frac{5}{6} \times \frac{1}{4} = 0,21$, puis $0,21 \times 2,5 \cdot 10^{-4} \approx 5 \cdot 10^{-5}$.
## Partie II — Forme de la Terre

**Question Q4**

**Stratégie.** Le poids se définit dans le référentiel terrestre $\mathcal{R}^{\prime}$, qui est en rotation uniforme autour
de l'axe des pôles : il est non galiléen. Pour un point matériel au repos dans $\mathcal{R}^{\prime}$, la force de Coriolis
est nulle, et le poids apparaît comme la somme de l'attraction gravitationnelle et de la force d'inertie
d'entraînement. C'est exactement la situation du programme MP (§1.1, rotation uniforme autour
d'un axe fixe).
**Rédaction.** Dans $\mathcal{R}^{\prime}$ en rotation uniforme $\vec{\Omega} = \Omega\vec{u}_{z}$ par rapport au référentiel géocentrique

supposé galiléen, le principe fondamental de la dynamique appliqué à un point $M$ de masse $m$ s'écrit

$m\vec{a}_{\mathcal{R}}\prime(M) = \vec{F}_{grav} + \vec{F}_{autres} + \vec{F}_{ie} + \vec{F}_{ic},$

avec, pour une rotation uniforme autour de l'axe fixe $Oz$,

$\vec{F}_{ie} = -m\vec{a}_{e} = -m\Bigl(-\Omega^{2}H\vec M\Bigr) = +m\Omega^{2}H\vec M, \vec{F}_{ic} = -2m\vec{\Omega} \wedge \vec{v}_{\mathcal{R}}\prime.$

En effet, l'entraînement est un mouvement circulaire uniforme de rayon $HM$ autour de l'axe : son
accélération est centripète, $\vec{a}_{e} = -\Omega^{2}H\vec M$, donc la force d'inertie d'entraînement est axifuge.

Le poids est par définition la force que mesure un dynamomètre pour un corps au repos dans
$\mathcal{R}^{\prime}$ : pour un tel corps $\vec{v}_{\mathcal{R}}\prime = \vec{0}$, donc $\vec{F}_{ic} = \vec{0}$, et

$\bigl( 2 \bigr)$
$\vec{P} = m\vec{g}(M) = m -\frac{GM_{T}}{r^{2}}\vec{u}_{r} + \Omega H\vec M .$

**Le terme** $-GM_{T}\vec{u}_{r}/r^{2}$ **est le terme gravitationnel** (champ de la Terre, Q2) **et** $\Omega^{2}H\vec M$ **le terme**
**d'inertie d'entraînement** (axifuge).
Ordre de grandeur à la surface. Le terme gravitationnel domine (on le vérifie en Q6) :

$g \approx \frac{GM_{T}}{R^{2}} = \frac{6,7 \cdot 10^{-11} \times 6,0 \cdot 10^{24}}{(6,4 \cdot 10^{6})^{2}} \approx 10$ m $\cdot s^{-2}$

$T$
(plus précisément $9,8$ m $\cdot s^{-2}$ ; par les logarithmes : $log g = -10,17 + 24,78 - 2 \times 6,81 = 0,99$, soit
$g \approx 9,8$). $\square$

**Commentaire du correcteur.** Le point noté est la justification de l'absence du terme de
Coriolis : elle tient en une phrase (le poids se définit au repos dans $\mathcal{R}^{\prime}$), mais elle doit y être.
Attention également au signe du terme axifuge : $\vec{a}_{e} = -\Omega^{2}H\vec M$ est centripète, la force d'inertie
correspondante $-m\vec{a}_{e}$ est centrifuge — deux signes qui se compensent et qu'on inverse facilement.
Enfin, $H\vec M$ est le vecteur qui joint l'axe au point, de norme $r sin\theta$ : ce n'est pas $O\vec M$.

**Question Q5**

**Stratégie.** Il s'agit de comparer deux normes. On majore la force de Coriolis par sa valeur
maximale $2m\Omega v$ (atteinte quand $\vec{v} \perp \vec{\Omega}$), puis on forme le rapport au poids.
**Rédaction.** La force d'inertie de Coriolis vaut $\vec{F}_{ic} = -2m\vec{\Omega}\wedge\vec{v}_{\mathcal{R}}\prime$, de norme majorée par $\Vert\vec{F}_{ic}\Vert \leq$
$2m\Omega v$. Pour le TGV, $v = 100$ m $\cdot s^{-1}$ :

$\frac{\Vert F\vec_{ic}\Vert}{\Vert P\vec\Vert} \leq \frac{2\Omega v}{g} = \frac{2 \times 7,3 \cdot 10^{-5} \times 100}{9,8} = \frac{1,5 \cdot 10^{-2}}{9,8} \approx 1,5 \cdot 10^{-3} .$

La force de Coriolis représente donc au plus $0,15\%$ du poids : elle est négligeable devant lui. $\square$

**Commentaire du correcteur.** Deux précisions valent des points. D'une part, la majoration
$\Vert\vec{\Omega}\wedge\vec{v}\Vert \leq \Omega v$ doit être annoncée comme telle (le produit vectoriel dépend de l'angle entre $\vec{v}$ et l'axe
des pôles; le cas le plus défavorable est le déplacement dans un plan perpendiculaire à l'axe). D'autre
part, « négligeable » ne signifie pas « sans effet » : cette force, bien que mille fois plus faible que le
poids, s'exerce en permanence dans le même sens et provoque l'usure dissymétrique des rails — une
remarque physique de ce type est toujours valorisée. Il ne faut pas confondre non plus $v$ (vitesse
dans $\mathcal{R}^{\prime}$) avec la vitesse d'entraînement $\Omega R_{T} \approx 465$ m $\cdot s^{-1}$.

**Question Q6**

**Stratégie.** Le rapport dépend de la colatitude par le facteur $sin\theta$ : il est maximal à l'équateur.
« Majoré par » signifie donc « calculé à l'équateur ».
**Rédaction.** À la surface ( $r = R_{T}$), $\Vert H\vec M\Vert = R_{T} sin\theta$, donc

$\frac{\Vert\Omega^{2}H\vec M\Vert}{\Vert GM_{T}\vec u_{r}/R^{2} \Vert} = \frac{\Omega R_{T} sin\theta}{GM_{T}/R^{2}} = \frac{\Omega R_{T}}{GM_{T}} sin\theta \leq \frac{\Omega R_{T}}{GM_{T}} = \eta,$
$2 2 3 2 3$

$T T$
la borne étant atteinte à l'équateur ( $\theta = \pi/2$) et nulle aux pôles. Donc

$2 3$
$\eta = \frac{\Omega R_{T}}{GM_{T}}$

**Application numérique** par les logarithmes de l'annexe :

$log \eta = 2log \Omega + 3log R_{T} - log G - log M_{T} = 2(-4,14) + 3(6,81) - (-10,17) - 24,78 = -2,46,$

soit $\eta = 10^{-2,46} \approx 3 \cdot 10^{-3}$ .

**Commentaire.** Le terme centrifuge ne représente que $0,3\%$ du terme gravitationnel : le champ de
pesanteur est, à cette précision près, le champ de gravitation. Cet écart n'est pourtant pas anodin —
c'est lui qui rend $g$ plus faible à l'équateur qu'aux pôles (d'environ $0,03$ m $\cdot s^{-2}$) et, comme le montre
Q8, qui aplatit la Terre. $\square$

**Commentaire du correcteur.** Le mot « majoré » est le cœur de la question : une réponse qui
écrit le rapport à une colatitude quelconque sans dire où il est maximal ne répond pas. Le calcul
par les logarithmes est ici obligatoire (calculatrices interdites) et l'annexe fournit toutes les valeurs
nécessaires : il faut prendre l'habitude de poser $log$ de l'expression littérale **avant** toute application
numérique. Erreur d'exposant fréquente : $log(\Omega^{2}) = 2log \Omega = -8,28$, et non $-4,14^{2}$.

**Question Q7**

**Stratégie.** Trois énergies potentielles, obtenues chacune par la relation $\delta W = -dE_{p}$. Pour (b),
on paramètre par la distance à l'axe $\rho = HM$, seule variable dont dépend la force axifuge.
**Rédaction. a)** La force gravitationnelle exercée sur $m$ par la Terre, $\vec{F}_{G} = -\frac{GM_{T}m}{r^{2}}\vec{u}_{r}$, est

radiale et ne dépend que de $r$ ; avec $d\vec{\ell} = dr \vec{u}_{r} + rd\theta \vec{u}_{\theta} + r sin\theta d\varphi\vec{u}_{\varphi}$,

$\bigl( \bigr)$
$\delta W = \vec{F}_{G} \cdot d\vec{\ell} = -\frac{GM_{T}m}{r^{2}}dr = -d \frac{GM_{T}m}{r} =\Rightarrow E_{pG}(M) = -\frac{GM_{T}m}{r} +$ cte$.$

La constante est nulle si l'on impose $E_{pG} \rightarrow 0$ quand $r \rightarrow +\infty$ :

$E_{pG}(M) = -\frac{GM_{T}m}{r}$

**b)** Posons $\rho = \Vert H\vec M\Vert = r sin\theta$ la distance de $M$ à l'axe des pôles, et $\vec{u}_{\rho}$ le vecteur unitaire axifuge,
de sorte que $H\vec M = \rho\vec{u}_{\rho}$. La force d'inertie d'entraînement est $\vec{F}_{e} = m\Omega^{2}\rho\vec{u}_{\rho}$. Un déplacement
élémentaire quelconque se décompose en $d\vec{\ell} = d\rho\vec{u}_{\rho}+(...)$, les autres composantes étant orthogonales
à $\vec{u}_{\rho}$ ; il vient
$\delta W = \vec{F}_{e} \cdot d\vec{\ell} = m\Omega^{2}\rho d\rho = -d\bigl(-\frac{1}{2}m\Omega^{2}\rho^{2}\bigr).$

Le travail élémentaire est bien une différentielle exacte : la force dérive d'une énergie potentielle,
$E_{pe} = -\frac{1}{2}m\Omega^{2}\rho^{2} +$ cte. En $r = 0$ on a $\rho = 0$ et la constante est nulle :

$E_{pe}(M) = -\frac{1}{2}m\Omega HM = -\frac{1}{2}m\Omega r sin \theta$
$2 \Bigl( \vec \Bigr)^{2} 2 2 2$

$\square$

c) Le poids est la somme des deux forces précédentes, donc l'énergie potentielle de pesanteur est
la somme des deux énergies potentielles :

$E_{pp}(M) = -\frac{GM_{T}m}{r} - \frac{1}{2}m\Omega^{2}r^{2} sin^{2} \theta$

**Commentaire du correcteur.** En (b), la faute classique consiste à écrire $\delta W = \vec{F}_{e} \cdot d\vec{\ell}$ en
oubliant que $d\vec{\ell}$ a des composantes hors de $\vec{u}_{\rho}$ : elles ne contribuent pas car $\vec{F}_{e}$ est colinéaire à
$\vec{u}_{\rho}$, mais c'est cette orthogonalité qui fait la démonstration, il faut l'écrire. Le signe est l'autre
écueil : l'énergie potentielle centrifuge est négative et décroissante avec la distance à l'axe (la force
est axifuge, elle « pousse » vers les $\rho$ croissants). Enfin, en (c), la conversion $\rho^{2} = r^{2} sin^{2} \theta$ est
indispensable puisque l'énoncé demande explicitement les coordonnées sphériques.

**Question Q8**

**Stratégie.** On écrit l'équation de l'équipotentielle passant par le pôle Nord, puis on la résout
perturbativement : le terme centrifuge étant petit devant le terme gravitationnel (facteur $\eta \approx 3\cdot10^{-3}$,
Q6), on remplace $r$ par $r_{n}$ dans la correction. C'est un développement limité au premier ordre en $\eta$,
il faut le dire.
**Rédaction.** Au pôle Nord $N$, $\theta = 0$ et $r = r_{n}$, donc $E_{pp}(N) = -GM_{T}m/r_{n}$. La trace de $(\Sigma)$
dans un plan méridien est l'ensemble des points $(r,\theta)$ tels que

$-\frac{GM_{T}m}{r} - \frac{1}{2}m\Omega^{2}r^{2} sin^{2} \theta = -\frac{GM_{T}m}{r_{n}} \Leftarrow\Rightarrow \frac{1}{r} = \frac{1}{r_{n}} - \frac{\Omega^{2}r^{2} sin^{2} \theta}{2GM_{T}}.$

Soit
$r = \frac{r_{n}}{2 2 2}.$
$1 - \frac{r_{n}\Omega r sin \theta}{2GM_{T}}$

Le terme soustrait au dénominateur est de l'ordre de $\Omega^{2}r_{n}^{3}/(2GM_{T}) = \eta/2 \approx 1,7 \cdot 10^{-3} \ll 1$ : on
peut donc développer au premier ordre, $(1-u)^{-1} \approx 1+u$, et, dans ce terme correctif déjà d'ordre 1,
remplacer $r$ par $r_{n}$ (l'erreur commise est d'ordre 2) :

$2 2 3 \bigl( \bigr)^{3}$
$r(\theta) \approx r_{n} \bigl(1 + \epsilon sin \theta\bigr), \epsilon = \frac{\Omega r_{n}}{2GM_{T}} = \frac{\eta}{2} \frac{r_{n}}{R_{T}} .$

Comme $r_{n} \approx R_{T}$, numériquement $\epsilon \approx \eta/2 \approx 1,7 \cdot 10^{-3}$.

Allure. $r(\theta)$ est minimal aux pôles ( $\theta = 0$ ou $\pi$, $r = r_{n}$) et maximal dans le plan équatorial
( $\theta = \pi/2$, $r = r_{e} = r_{n}(1 + \epsilon)$) : l'équipotentielle est une surface aplatie aux pôles et renflée à
l'équateur (un ellipsoïde de révolution, à cet ordre).
Aplatissement. Par définition $r_{e} = r(\pi/2) = r_{n}(1 + \epsilon)$, donc

$\prime \bigl( \bigr)^{3} -_{3}$
$\epsilon = \frac{r_{e} - r_{n}}{r_{n}} = \epsilon = \frac{\eta}{2} \frac{r_{n}}{R_{T}} \approx \frac{\eta}{2} \approx 1,7 \cdot 10 \approx \frac{1}{600}.$

$\square$

axe des pôles

$(\Sigma)$

$r_{n}$

plan équatorial
$O$
$r_{e} = r_{n}(1 + \epsilon)$

**sphère de rayon** $r_{n}$

**Figure 2** – Trace de l'équipotentielle de pesanteur $(\Sigma)$ dans un plan méridien (aplatissement volontairement exagéré, $\epsilon = 0,18$ au lieu de $1,7 \cdot 10^{-3}$) : la surface est renflée à l'équateur et aplatie
aux pôles, comparée à la sphère de rayon $r_{n}$ en pointillés.

**Commentaire du correcteur.** Le piège central est le développement limité : l'équation exacte
est implicite en $r$ (le $r$ figure des deux côtés), et l'on ne peut la résoudre qu'en exploitant la petitesse
de $\eta$. Une copie qui écrit directement le résultat sans justifier le remplacement de $r$ par $r_{n}$ dans le
terme correctif escamote la seule vraie difficulté. Deuxième point : la question demande d'exprimer
$\epsilon$ en fonction de $R_{T}$, $r_{n}$ et $\eta$ — il faut donc faire apparaître $\eta$, ce qui impose de sortir le facteur
$(r_{n}/R_{T})^{3}$. Enfin, il vaut la peine de comparer au réel : l'aplatissement mesuré de la Terre est de
$1/298 \approx 3,4 \cdot 10^{-3}$, soit environ le double de la prévision. L'écart n'est pas une erreur de calcul :
le modèle suppose le potentiel gravitationnel sphérique, alors que la Terre déformée n'est plus une
sphère et que sa propre déformation renforce l'effet. Le signaler montre qu'on sait ce qu'on a négligé.
## Partie III — Détermination optique du champ de pesanteur

**Question Q9**

**Stratégie.** (a) On compare $g$ à deux altitudes séparées de $1$ m : comme $g \propto 1/r^{2}$, un développement limité au premier ordre en $h/R_{T}$ suffit. (b) Une fois $g$ tenu pour constant, la chute libre sans
vitesse initiale est le mouvement uniformément accéléré du cours de MPSI.
**Rédaction.** a) En négligeant le terme centrifuge (Q6), la norme du champ à l'altitude $h$ vaut
$g(h) = GM_{T}/(R_{T} + h)^{2}$, donc

$\bigl( \bigr)^{-2} -_{7}$
$\frac{g(h) - g(0)}{g(0)} = 1 + \frac{h}{R_{T}} - 1_{h\ll}\approx_{R} -\frac{2h}{R_{T}} = -\frac{2 \times 1}{6,4 \cdot 10^{6}} \approx -3 \cdot 10 .$

$T$
Sur une chute de $1$ m, $g$ varie de trois dix-millionièmes : le champ peut être considéré comme
uniforme, ce qui légitime le modèle de chute libre à accélération constante.
b) Dans la chambre vide, la seule force est le poids : le mouvement est rectiligne uniformément
accéléré. Sur l'axe vertical descendant d'origine $O_{1,0}$, la projection du principe fondamental donne

$\ddot{z_{1}} = g$, avec les conditions initiales $z_{1}(0) = 0$ et $\dot{z}_{1}(0) = 0$ :

$z_{1}(t) = \frac{1}{2} g t^{2}$

$\square$

**Commentaire du correcteur.** En (a), la valeur à donner est relative : une réponse en m $\cdot s^{-2}$ ne
répond pas à la question posée. Le développement $(1 + x)^{-2} \approx 1 - 2x$ doit être justifié par $h \ll R_{T}$.
En (b), l'orientation de l'axe est imposée par l'énoncé (descendant) : sur cet axe l'accélération vaut
$+g$ et non $-g$. Toute la partie III repose sur ce signe.

**Question Q10**

**Stratégie.** La clé est de comptabiliser proprement les chemins optiques sur la figure 3(a). Le
rayon de référence va directement de $S_{p1}$ à $S_{p3}$ ; l'autre monte dans le coin de cube $C_{1}$, redescend,
traverse $S_{p1}$, descend jusqu'à $S_{p2}$, plonge dans $C_{2}$, remonte et rejoint $S_{p3}$ par $M$. Un coin de cube
renvoie le faisceau antiparallèlement à lui-même : le trajet vertical y est parcouru deux fois, d'où les
facteurs 2. Ensuite, les minima d'intensité repèrent les valeurs demi-entières de l'ordre d'interférence,
ce qui transforme la lecture des instants en mesure de $g$.
**Rédaction.** a) L'indice de l'air valant $n = 1$, chemin optique et longueur géométrique se
confondent. Repérons les points par leur cote sur un axe vertical ascendant $Z$ (on reviendra ensuite à l'axe descendant de Q9). Notons $Z_{O}$, $Z_{K}$, $Z_{J}$, $Z_{H}$ les cotes de $S_{p1}$, $S_{p2}$, $S_{p3}$ et du miroir $M$,
et $L$ la distance horizontale $OJ = KH$ (les deux tronçons horizontaux du schéma sont parallèles et
de même longueur, la figure étant un rectangle $OJHK$).
Rayon 1 (référence), transmis en $S_{p1}$ : trajet $O \rightarrow J \rightarrow P$, de longueur $L + JP$.

Rayon 2, réfléchi en $S_{p1}$ : il monte de $O$ jusqu'au coin $O_{1}$ puis redescend jusqu'à $S_{p1}$, soit
$2(Z_{O1} - Z_{O})$; il descend de $O$ à $K$, soit $Z_{O} - Z_{K}$ ; il plonge de $K$ jusqu'au coin $O_{2}$ et remonte,
soit $2(Z_{K} - Z_{O2})$; il parcourt $K \rightarrow H$ ( $L$), puis $H \rightarrow J$ ( $Z_{J} - Z_{H} = Z_{O} - Z_{K}$, les deux tronçons
horizontaux étant distants de la même hauteur), enfin $J \rightarrow P$. Au total :

$($ rayon 2$) = 2(Z_{O1} - Z_{O}) + 2(Z_{K} - Z_{O2}) + 2(Z_{O} - Z_{K}) + L + JP.$

La différence de chemins optiques est donc

$\delta($ P$,t) = ($ rayon 2$) - ($ rayon 1$) = 2(Z_{O1} - Z_{O2}) :$

toutes les longueurs fixes du montage se compensent, seule subsiste la différence d'altitude des deux
coins de cube. En revenant à l'axe descendant d'origine $O_{1,0}$ ( $Z = -z$), $Z_{O1} = -z_{1}(t)$ et $Z_{O2} = -z_{2}$ :

$\delta($ P$,t) = 2(z_{2} - z_{1}(t)) = 2z_{2} - g t^{2}$

soit numériquement $\delta($ P$,0) = 2z_{2} = 0,60$ m à l'instant du lâcher.
b) Les deux rayons sont cohérents et l'on néglige les déphasages à la réflexion : l'intensité au point
$P$ vaut $I(t) = 2I_{0} [1 + cos(2\pi\delta($ P$,t)/\lambda)]$. Les minima correspondent aux interférences destructives,

$\delta($ P$,t) = \bigl(k + \frac{1}{2}\bigr)\lambda, k \in \mathbb{Z}.$

Comme $\delta$ est une fonction strictement décroissante de $t$ (le coin $C_{1}$ tombe, le chemin du rayon 2
diminue), les minima successifs correspondent à des entiers $k$ décroissant de 1 en 1. Entre le premier
minimum, à $t_{0}$, et le minimum de rang $q$ suivant, à $t_{q}$, l'ordre a donc diminué de $q$ :

$\Delta_{q} = \delta($ P$,t_{q}) - \delta($ P$,t_{0}) = -g \bigl(t_{q}^{2} - t_{0}^{2}\bigr) = -q\lambda$

d'où l'on tire
$g = \frac{q \lambda}{t^{2} - t^{2}}$

$q 0$

c) La relation précédente s'écrit $t_{q}^{2} - t_{0}^{2} = \frac{\lambda}{g} q$ : la quantité

$y(q) = t_{q}^{2} - t_{0}^{2}$

est une fonction linéaire de $q$, de pente $a = \lambda/g$ et d'ordonnée à l'origine nulle. On relève donc les
instants $t_{q}$ des minima sur l'enregistrement de la figure 3(b), on porte $t_{q}^{2} - t_{0}^{2}$ en fonction de $q$, et
la régression linéaire donne $a$; l'ensemble des minima est ainsi exploité, et non deux d'entre eux
seulement, ce qui réduit l'incertitude.
Les mesures donnent $y(q) = 64598q$, les temps étant exprimés en $\mu$ s (c'est l'unité de l'axe de
la figure 3(b)), donc $a = 64598 \mu s^{2} = 64598 \cdot 10^{-12} s^{2}$. On en déduit $g$ sans autre mesure par une
simple division :
$g = \frac{\lambda}{a} = \frac{632,82 \cdot 10^{-9}}{64598 \cdot 10^{-12}}$ m $\cdot s^{-2},$

c'est-à-dire, en logarith $282)-9-log(6,4598)+8 \approx 0,99$ : le quotient vaut $9,796$,
$\frac{mes, logg = log(6,3}{g = 9,7961 m\cdot s^{-2}}$
soit la valeur annoncée à l'arrondi de la pente près. $\square$

$O_{1,0}$ ( $t = 0$)

$\vec{g}$

$O_{1} C1 P$ détecteur

$S_{p3}$
$O J$
Laser

$S_{p1}$

$K H$
$M$
$S_{p2}$

$C_{2}$ (fixe)

$O_{2}$

**Figure 3** – Interféromètre de Mach-Zehnder de la figure 3(a). Le rayon transmis en $S_{p1}$ va directement en $S_{p3}$ ; l'autre est réfléchi vers le coin de cube $C_{1}$ en chute libre, redescend jusqu'à $S_{p2}$, plonge
dans le coin fixe $C_{2}$ et rejoint $S_{p3}$ par le miroir $M$. Seule la différence d'altitude $O_{1}O_{2}$ subsiste dans
le chemin optique.

$)t($
$I$

$t_{0} t_{1} t_{2}$ ... resserrement des minima

$t$

**Figure 4** – Allure de l'intensité $I(t)$ reçue en $P$ (figure 3(b)) : le chemin optique varie comme $-gt^{2}$,
la phase croît donc comme le carré du temps et les minima se resserrent au cours de la chute. C'est
ce resserrement qui rend $y(q) = t_{q}^{2} - t_{0}^{2}$ linéaire en $q$.

**Commentaire du correcteur.** C'est la question la plus exigeante du sujet, et la seule où la
figure doit être lue en détail. Trois pièges. (i) Le facteur 2 : un coin de cube est un rétroréflecteur, le
faisceau parcourt deux fois la distance qui le sépare du sommet; l'oublier divise $g$ par deux. (ii) La
compensation des longueurs fixes : il faut la montrer, sinon on ne peut pas affirmer que $\delta$ ne dépend
que de $z_{2} - z_{1}$ — c'est elle qui justifie l'apparition de $z_{2} = 0,3$ m, donnée par l'énoncé sans raison
apparente. (iii) Le comptage des ordres : entre deux minima consécutifs, $\delta$ varie de $\lambda$ (et non de $\lambda/2$,
contrairement au cas d'un miroir mobile de Michelson où le facteur 2 est déjà dans $\delta$); ici le facteur 2
est explicite dans $\delta = 2(z_{2} - z_{1})$, il ne faut pas le compter deux fois. Enfin, l'énoncé demande en
(c) « sans effectuer le calcul numérique » : la réponse attendue est $g = \lambda/a$ avec l'unité de la pente
explicitée — l'erreur d'unité ( $\mu s^{2}$ contre $s^{2}$, un facteur $10^{12}$) est ici la faute la plus coûteuse.
## Partie IV — Le calcaire et l'argile

**Partie IV.1 — Calcination du calcaire**

**Question Q11**

**Stratégie.** L'énoncé fournit $\Delta_{r}G^{0}(T)$ sous forme affine : par identification avec $\Delta_{r}G^{0} = \Delta_{r}H^{0}-$
$T\Delta_{r}S^{0}$ (approximation d'Ellingham, grandeurs standard indépendantes de $T$), on lit directement
$\Delta_{r}H^{0}$ et $\Delta_{r}S^{0}$. La constante d'équilibre s'en déduit par la relation de van't Hoff sous sa forme
$\Delta_{r}G^{0} = -RT lnK^{0}$.
**Rédaction.** a) Par identification dans $\Delta_{r}G_{1}^{0}(T) = 177,4 - 0,1589T$ (kJ $\cdot$ mo $l^{-1}$) :

$\Delta_{r}H_{1}^{0} = +177,4$ kJ $\cdot$ mo $l^{-1} > 0$

La réaction (1) est donc **endothermique** : la calcination consomme de la chaleur, ce qui explique
le coût énergétique considérable des fours à ciment.
b) De même :

$\Delta_{r}S_{1}^{0} = +0,1589$ kJ $\cdot K^{-1} \cdot$ mo $l^{-1} = 159$ J $\cdot K^{-1} \cdot$ mo $l^{-1} > 0$

Le signe est celui qu'on attend : la réaction crée une mole de gaz à partir d'un solide (variation de
quantité de matière gazeuse $\Delta\nu_{gaz} = +1$). Or l'entropie molaire d'un gaz est très supérieure à celle
d'un solide : le désordre du système augmente fortement.
c) La relation $\Delta_{r}G^{0}(T) = -RT lnK_{1}^{0}(T)$ donne

$0 0$
$lnK_{1}(T) = -\frac{\Delta_{r}G_{1}(T)}{RT} = -\frac{177400 - 158,9T}{RT} = \frac{158,9}{R} - \frac{177400}{RT},$

soit, avec $R = 8,31$ J $\cdot K^{-1}\cdot$ mo $l^{-1}$,

$0 \bigl( 0\bigr) \bigl( 0\bigr) 1_{9,1} -_{21350/T}$
$K_{1}(T) = exp \frac{\Delta_{r}S_{1}}{R} exp -\frac{\Delta_{r}H_{1}}{RT} = e e$

( $K^{0}$ croît avec $T$, ce qui est cohérent avec le caractère endothermique : loi de van't Hoff.) La constante
vaut $1$ lorsque $lnK^{0} = 0$, c'est-à-dire $\Delta_{r}G_{1}^{0}(T) = 0$ :

$177,4 - 0,1589T_{1,i} = 0 =\Rightarrow T_{1,i} = \frac{177,4}{0,1589} = 1116$ K $\approx 843 \circ$ C

(valeur déjà lisible dans la forme factorisée $0,1589(T - 1116)$ donnée par l'énoncé).

d) Les deux solides $CaCO_{3}$ et $CaO$ sont purs et seuls dans leur phase : leurs activités valent $1$.
Le dioxyde de carbone est un gaz assimilé à un gaz parfait : son activité vaut $P_{CO2}/P^{0}$. D'où

$Q_{r} = \frac{a(CaO) a(CO_{2})}{a(CaCO_{3})} = \frac{P_{CO2}}{P^{0}}$

$\square$

**Commentaire du correcteur.** Question de cours, à traiter vite et sans faute. Les erreurs
typiques : confondre le signe de $\Delta_{r}H^{0}$ avec celui de la pente (c'est l'ordonnée à l'origine qui donne
l'enthalpie, la pente donne $-\Delta_{r}S^{0}$); oublier la conversion kJ $\rightarrow$ J dans l'exponentielle; et surtout
écrire $Q_{r}$ avec les concentrations des solides. Un équilibre hétérogène a un quotient réactionnel qui
ne dépend que de la phase gazeuse : c'est ce qui rend la suite (Q12) possible. Enfin, l'énoncé donne
déjà la forme factorisée $0,1589(T - 1116)$ : lire $T_{1,i}$ dessus est légitime, mais il faut dire pourquoi
$K^{0} = 1 \Leftrightarrow \Delta_{r}G^{0} = 0$.

**Question Q12**

**Stratégie.** (a) Sous pression totale $P^{0}$ et en présence du seul gaz $CO_{2}$, on a $Q_{r} = 1$ en permanence : l'équilibre n'est possible qu'à la température $T_{i}$ où $K^{0} = 1$. Au-delà, l'équilibre est rompu
et la décomposition est totale. Deux équilibres simultanés imposeraient deux pressions de $CO_{2}$ différentes : c'est l'argument à écrire. (b) La première perte de masse est celle du carbonate qui se
décompose à la plus basse température; un bilan de masse donne alors sa fraction.
**Rédaction.** a) Pour le carbonate de magnésium, la même identification donne $\Delta_{r}H_{2}^{0} =$
$118,0$ kJ $\cdot$ mo $l^{-1}$, $\Delta_{r}S_{2}^{0} = 175$ J $\cdot K^{-1}\cdot$ mo $l^{-1}$ et

$T_{2,i} = \frac{118,0}{0,175} = 674$ K $\approx 401 \circ$ C$.$

Le seul gaz présent étant $CO_{2}$ sous la pression totale $P^{0}$, on a $P_{CO2} = P^{0}$ et donc $Q_{r} = 1$ pour chacun
des deux équilibres. Or l'évolution est gouvernée par le signe de $\Delta_{r}G = \Delta_{r}G^{0} + RT lnQ_{r} = \Delta_{r}G^{0}$ :
— tant que $T < 674$ K, $\Delta_{r}G_{1}^{0} > 0$ et $\Delta_{r}G_{2}^{0} > 0$ : aucune décomposition;
— à $T = T_{2,i} = 674$ K, $\Delta_{r}G_{2}^{0} = 0$ : $MgCO_{3}$ se décompose, et comme $Q_{r}$ reste bloqué à $1$ (la pression
est imposée), la décomposition se poursuit à température constante jusqu'à disparition totale de
$MgCO_{3}$ — c'est une rupture d'équilibre;
— entre $674$ K et $1116$ K, seul $CaCO_{3}$ subsiste (avec $MgO$);
— à $T = T_{1,i} = 1116$ K ( $843 \circ$ C), $CaCO_{3}$ se décompose à son tour, totalement. C'est bien pourquoi
le four est porté « jusqu'à $850 \circ$ C environ ».

Les deux équilibres peuvent-ils être simultanés? Non. Si les deux étaient réalisés en même temps,
la phase gazeuse étant unique, on aurait à la fois $P_{CO2} = P^{0}K_{1}^{0}(T)$ et $P_{CO2} = P^{0}K_{2}^{0}(T)$, donc
$K_{1}^{0}(T) = K_{2}^{0}(T)$, c'est-à-dire $\Delta_{r}G_{1}^{0}(T) = \Delta_{r}G_{2}^{0}(T)$ :

$177,4 - 0,1589T = 118,0 - 0,175T \Leftarrow\Rightarrow 59,4 = -0,0161T \Leftarrow\Rightarrow T = -3,7 \cdot 10^{3}$ K $< 0.$

**Aucune température (positive) ne réalise cette égalité : les deux équilibres ne peuvent**
**jamais coexister.** Les deux décompositions sont nécessairement successives, et $MgCO_{3}$, moins
stable, part le premier. $\square$

b) Raisonnons sur $100$ g de mélange initial, contenant $x$ g de $MgCO_{3}$ et $(100 - x)$ g de $CaCO_{3}$.
Masses molaires : $M(MgCO_{3}) = 24 + 12 + 3 \times 16 = 84$ g $\cdot$ mo $l^{-1}$, $M(CaCO_{3}) = 40 + 12 + 3 \times 16 =$
$100$ g $\cdot$ mo $l^{-1}$, $M(CO_{2}) = 44$ g $\cdot$ mo $l^{-1}$.

La première perte de masse est due à la décomposition totale de $MgCO_{3}$ (la seule qui se produise
à basse température) : elle vaut la masse du $CO_{2}$ libéré, soit $\frac{x}{84} \times 44$ grammes. L'énoncé la donne

égale à $2,2$ g pour $100$ g :
$\frac{44x}{84} = 2,2 =\Rightarrow x = \frac{2,2 \times 84}{44} = 4,2.$

$x = 4,2\%$ en masse de $MgCO_{3}$

Commentaire. $4,2\% < 6\%$ : la teneur en impureté reste sous la limite tolérée, le calcaire de cette
carrière est donc utilisable en cimenterie. (Contrôle de cohérence : la seconde perte de masse, celle
du $CaCO_{3}$, vaudra $\frac{44}{100} \times 95,8 = 42$ g pour $100$ g de mélange initial, très supérieure à la première —
ce qui est bien ce qu'on observe industriellement.) $\square$

**Commentaire du correcteur.** La question (a) est la plus fine de la partie chimie : il ne suffit
pas de dire « les températures de décomposition sont différentes donc les équilibres ne sont pas simultanés », il faut voir que deux équilibres hétérogènes partageant la même phase gazeuse imposeraient
deux pressions incompatibles, et conclure par la résolution (qui donne ici une température négative,
donc impossible en toute généralité, pas seulement sous $P^{0}$). En (b), l'erreur classique consiste à
attribuer la première perte au carbonate de calcium (le plus abondant) : c'est la température qui
décide, pas l'abondance. Autre erreur : compter la perte de masse comme celle du carbonate entier
au lieu du seul $CO_{2}$ libéré — le $MgO$ reste dans le creuset.

**Partie IV.2 — Obtention d'un ciment**

**Question Q13**

**Stratégie.** Chaque composant est écrit dans l'énoncé sous sa forme « notation cimentière »
( $3CaO \cdot SiO_{2}$, etc.) : cette écriture est la stœchiométrie de la réaction de formation à partir des
oxydes. Il n'y a qu'à la transcrire et à vérifier la conservation des éléments.
**Rédaction.** Les quatre réactions de formation à partir des oxydes s'écrivent :

(A) $3CaO_{(s)} + SiO_{2,(s)} -\rightarrow Ca_{3}SiO_{5,(s)}$
(B) $2CaO_{(s)} + SiO_{2,(s)} -\rightarrow Ca_{2}SiO_{4,(s)}$
(C) $3CaO_{(s)} + Al_{2}O_{3,(s)} -\rightarrow Ca_{3}Al_{2}O_{6,(s)}$
(D) $4CaO_{(s)} + Al_{2}O_{3,(s)} + Fe_{2}O_{3,(s)} -\rightarrow Ca_{4}Al_{2}Fe_{2}O_{10,(s)}$

Vérification des bilans en oxygène : (A) $3 + 2 = 5$ (ok); (B) $2 + 2 = 4$ (ok); (C) $3 + 3 = 6$ (ok); (D)
$4 + 3 + 3 = 10$ (ok). Les bilans en Ca, Si, Al, Fe sont immédiats. $\square$

**Commentaire du correcteur.** Question comptable, sans piège — mais une seule réaction mal
équilibrée fausse la matrice de Q14 et donc tout le bloc Q14–Q15. La vérification du bilan en oxygène,
en une ligne, est le meilleur investissement de la partie.

**Question Q14**

**Stratégie.** Il faut exprimer les pourcentages massiques en oxydes en fonction des pourcentages
massiques en composants. Le raisonnement est toujours le même : $p_{j}$ grammes du composant $j$

représentent $p_{j}/M_{j}$ moles, qui contiennent $\nu_{ij}$ fois cette quantité de l'oxyde $i$ (d'après Q13), soit une
masse $\nu_{ij}M_{i} p_{j}/M_{j}$. Le coefficient cherché est donc $\beta_{ij} = \nu_{ij}M_{i}/M_{j}$.
**Rédaction.** D'après Q13, une mole de A contient 3 mol de $CaO$ et 1 mol de $SiO_{2}$ ; une mole
de B, 2 et 1; une mole de C, 3 mol de $CaO$ et 1 mol de $Al_{2}O_{3}$ ; une mole de D, 4 mol de $CaO$, 1
mol de $Al_{2}O_{3}$ et 1 mol de $Fe_{2}O_{3}$. Les hypothèses (H1)–(H4) assurent qu'aucun oxyde ne se répartit
ailleurs, donc, pour $100$ g de produit :

$p_{1} = 3\frac{M_{1}}{M_{5}}p_{5} + 2\frac{M_{1}}{M_{6}}p_{6} + 3\frac{M_{1}}{M_{7}}p_{7} + 4\frac{M_{1}}{M_{8}}p_{8} (CaO)$

$p_{2} = \frac{M_{2}}{M_{5}}p_{5} + \frac{M_{2}}{M_{6}}p_{6} (SiO_{2})$

$p_{3} = \frac{M_{3}}{M_{7}}p_{7} + \frac{M_{3}}{M_{8}}p_{8} (Al_{2}O_{3})$

$p_{4} = \frac{M_{4}}{M_{8}}p_{8} (Fe_{2}O_{3})$

soit `oxy` $=$ `gob` $\cdot$ `cim` avec

$\left(3M_{1}/M_{5} 2M_{1}/M_{6} 3M_{1}/M_{7} 4M_{1}/M_{8}\right)$
$M_{2}/M_{5} M_{2}/M_{6} 0 0$
`gob` $= \left( \right)$
$0 0 M_{3}/M_{7} M_{3}/M_{8}$
$0 0 0 M_{4}/M_{8}$

La ligne 5 du script s'écrit donc :
```
gob=np.array([[3*M1/M5, 2*M1/M6, 3*M1/M7, 4*M1/M8],
[ M2/M5, M2/M6, 0, 0],
[ 0, 0, M3/M7, M3/M8],
[ 0, 0, 0, M4/M8]])
```
Exécution. Avec l'exemple de l'énoncé, `oxy=[62,24,9,5]`, le script affiche

`cim` $= [2,5 66,9 15,3 15,3],$

c'est-à-dire $p_{5} = 2,5\%$ de A, $p_{6} = 66,9\%$ de B, $p_{7} = 15,3\%$ de C et $p_{8} = 15,3\%$ de D. La somme
vaut exactement $100$, ce qui est le contrôle attendu : la masse se conserve puisque les composants
sont formés des seuls oxydes de départ. $\square$

**Remarque.** La matrice est triangulaire par blocs : $p_{4}$ ne dépend que de $p_{8}$, puis $p_{3}$ que de $p_{7}$ et $p_{8}$,
etc. C'est la traduction exacte des hypothèses (H1)–(H4), qui ordonnent la résolution : tout le fer va
dans D, l'alumine restante dans C, la silice dans A et B, la chaux dans tout. On peut donc résoudre
« à la main » par substitutions successives, ce que l'inversion matricielle de la ligne 6 automatise :
$p_{4}$ donne $p_{8}$, puis $p_{3}$ donne $p_{7}$, et il reste le système $2 \times 2$ en $(p_{5},p_{6})$ formé de la deuxième ligne et
de la première une fois $p_{7}$ et $p_{8}$ reportés. Son déterminant vaut

$\frac{M_{2}}{M_{5}} \cdot \frac{2M_{1}}{M_{6}} - \frac{M_{2}}{M_{6}} \cdot \frac{3M_{1}}{M_{5}} = -\frac{M_{1}M_{2}}{M_{5}M_{6}} /= 0,$

ce qui prouve que la matrice `gob` est inversible — sans quoi la ligne 6 échouerait.

**Remarque** (coquille de l'énoncé)**.** La ligne 2 du script pose `M4=159` alors que le tableau 1 donne
$M(Fe_{2}O_{3}) = 160$ g $\cdot$ mo $l^{-1}$, et le script en déduit $M_{8} = 485$ quand le tableau 2 annonce $486$ g $\cdot$ mo $l^{-1}$.
L'écart, de $0,2\%$, est sans conséquence sur les résultats; on signale l'incohérence et l'on conserve les
valeurs du script, puisque c'est lui qu'on complète.

**Commentaire du correcteur.** Le sens de la relation `oxy` $=$ `gob` $\cdot$ `cim` est le seul vrai piège :
c'est la composition en oxydes qui s'exprime en fonction de celle en composants, donc les colonnes de
`gob` sont indexées par A, B, C, D et ses lignes par $CaO$, $SiO_{2}$, $Al_{2}O_{3}$, $Fe_{2}O_{3}$ ; écrire la transposée est
l'erreur la plus fréquente et elle est silencieuse (le script tourne quand même et affiche des résultats
faux, parfois négatifs). Deuxième point : les coefficients sont des rapports de masses molaires, pas
de simples coefficients stœchiométriques — $\beta_{ij} = \nu_{ij}M_{i}/M_{j}$ est homogène à un rapport de masses,
ce qui est bien ce qu'exigent des pourcentages massiques. Enfin, respecter la syntaxe `numpy` (liste de
listes dans `np.array`, virgules, crochets) : le script doit être exécutable tel quel.

**Question Q15**

**Stratégie.** Pure comptabilité molaire : on convertit chaque pourcentage massique en quantité
de matière, on multiplie par le nombre de moles d'eau consommées, on repasse en masse.
**Rédaction.** Considérons $m_{c}$ grammes de ciment, contenant $p_{5},...,p_{8}$ pour cent en masse des
composants A, B, C, D — soit $m_{c}p_{j}/100$ grammes de chacun, donc $m_{c}p_{j}/(100M_{j})$ moles. Chaque
mole de A, B, C, D consomme respectivement $3$, $2$, $6$ et $10$ moles d'eau. La quantité d'eau nécessaire
est donc
$\bigl( \bigr)$
$n_{e} = \frac{m_{c}}{100} \frac{3p_{5}}{M_{5}} + \frac{2p_{6}}{M_{6}} + \frac{6p_{7}}{M_{7}} + \frac{10p_{8}}{M_{8}} , m_{e} = M_{0} n_{e},$

d'où le rapport eau-ciment

$\frac{3p_{5}}{M_{5}} + \frac{2p_{6}}{M_{6}} + \frac{6p_{7}}{M_{7}} + \frac{10p_{8}}{M_{8}}$
$r = \frac{m_{e}}{m_{c}} = M_{0}$
$p_{5} + p_{6} + p_{7} + p_{8}$

où le dénominateur vaut $100$ si les $p_{j}$ sont bien des pourcentages massiques d'un ciment formé des
seuls composants A, B, C, D (c'est l'hypothèse de la partie).
Application aux valeurs calculées en Q14 :

$\frac{3\times2,5}{228} \frac{2\times66,9}{172} \frac{6\times15,3}{270} \frac{10\times15,3}{485}$
$r = 18 \times \frac{+ + +}{100} \approx 0,26,$

soit environ $260$ g d'eau par kilogramme de ciment — l'ordre de grandeur du rapport eau/ciment
réellement pratiqué (0,3 à 0,5, l'excédent servant à la maniabilité du mortier). $\square$

**Commentaire du correcteur.** La question est facile mais l'homogénéité doit être irréprochable : $r$ est un rapport de masses, donc sans dimension; toute expression où $M_{0}$ n'apparaît
pas, ou apparaît au dénominateur, est fausse. Le second point de vigilance est le dénominateur
$p_{5} + p_{6} + p_{7} + p_{8}$ : l'écrire (plutôt que $100$) rend la formule valable même si les $p_{j}$ ne sont pas
normalisés, et montre qu'on a compris ce qu'on divise par quoi.

**Question Q16**

**Stratégie.** (a) Solubilité d'un hydroxyde : on écrit l'équilibre de dissolution, on exprime $K_{s}$ en
fonction de la solubilité $s$, puis on remonte au pH par $[OH^{-}] = 2s$ et $K_{e}$. (b) Deux demi-équations
en milieu basique (donc avec $OH^{-}$ et non $H_{3}O^{+}$), la forme du fer(III) en milieu basique étant
l'hydroxyde solide. (c) Renversement du raisonnement : en milieu acide la couche protectrice se
dissout.
**Rédaction.** a) La solution est saturée : l'équilibre de dissolution

$Ca(OH)_{2,(s)} = Ca_{(aq)}^{2+} + 2OH_{(aq)}^{-}, K_{s} = \bigl[Ca^{2+}\bigr]\bigl[OH^{-}\bigr]^{2} = 10^{-5,2}$

est réalisé. Si $s$ désigne la solubilité (en mol $\cdot L^{-1}$), la conservation de la matière donne $\bigl[Ca^{2+}\bigr] = s$ et
$[OH^{-}] = 2s$ (on néglige les $OH^{-}$ issus de l'autoprotolyse de l'eau, ce qui sera confirmé a posteriori

par $[OH^{-}] \gg 10^{-7}$). D'où

$2 3 \bigl( \bigr)^{1/3} \bigl( \bigr)^{1/3} -_{2} -_{1}$
$K_{s} = s(2s) = 4s =\Rightarrow s = \frac{K_{s}}{4} = \frac{10^{-5,2}}{4} = 1,2 \cdot 10$ mol $\cdot$ L $,$

en effet $log s = \frac{1}{3}(-5,2 - log 4) = \frac{1}{3}(-5,80) = -1,93$. Alors $[OH^{-}] = 2s = 2,3 \cdot 10^{-2}$ mol $\cdot L^{-1}$,
$pOH = 1,6$ et
$pH = 14 - pOH = 12,4$

Le milieu interstitiel du mortier est donc très basique — c'est la clé de la question suivante.
b) En milieu basique, le fer(III) précipite sous forme d'hydroxyde $Fe(OH)_{3,(s)}$. Les deux demiéquations électroniques, équilibrées avec $OH^{-}$ et $H_{2}O$ :

oxydation : $Fe_{(s)} + 3OH^{-} = Fe(OH)_{3,(s)} + 3e^{-}$
réduction : $O_{2} + 2H_{2}O + 4e^{-} = 4OH^{-}$

En combinant ( $\times4$ la première, $\times3$ la seconde) les $OH^{-}$ se simplifient et il reste

$4Fe_{(s)} + 3O_{2} + 6H_{2}O -\rightarrow 4Fe(OH)_{3,(s)}$

Passivation. On appelle passivation le fait qu'un métal, oxydé, se recouvre d'une couche d'oxyde
ou d'hydroxyde compacte, adhérente et très peu soluble, qui isole le métal du milieu et bloque la
poursuite de la corrosion : sur la courbe intensité-potentiel du fer, le courant anodique, après un
maximum, chute à une valeur résiduelle très faible et y reste sur tout un domaine de potentiel
(domaine de passivité). Dans le béton, le pH de $12,4$ place le fer précisément dans son domaine
de passivité : la fine couche d'hydroxyde/oxyde formée protège les armatures, et le béton armé est
durable tant que cette couche subsiste.
c) En milieu acide, la couche passivante est détruite : l'hydroxyde de fer(III) est une base qui
se dissout, $Fe(OH)_{3,(s)} + 3H_{3}O^{+} \rightarrow Fe^{3+} + 6H_{2}O$, et l'hydroxyde de calcium qui impose le pH est
neutralisé de même. Le fer se retrouve dans son domaine de corrosion : il est attaqué par le dioxygène
dissous et par les ions $H_{3}O^{+}$ eux-mêmes,

$Fe_{(s)} + 2H_{3}O^{+} -\rightarrow Fe^{2+} + H_{2,(g)} + 2H_{2}O.$

La corrosion reprend; comme les produits de corrosion (rouille) occupent un volume plusieurs fois
supérieur à celui du fer consommé, ils font éclater le béton, ce qui expose de nouvelles armatures : le
processus s'auto-entretient. C'est exactement le mécanisme par lequel les pluies acides (partie IV.3)
dégradent les ouvrages en béton armé. $\square$

**Commentaire du correcteur.** En (a), l'erreur mécanique est d'écrire $K_{s} = s \times s^{2}$ en oubliant
le coefficient stœchiométrique 2 dans $[OH^{-}] = 2s$ : cela déplace le pH de $0,1$ unité, mais surtout cela
signale une incompréhension du bilan de matière. En (b), l'énoncé impose « en milieu basique » :
une demi-équation écrite avec $H_{3}O^{+}$, ou un produit $Fe^{3+}$ libre, est hors sujet — à pH $12,4$ le fer(III)
est insoluble. Vérifier que les $OH^{-}$ se simplifient dans le bilan global est un bon contrôle. En (c),
il ne suffit pas de dire « le fer se corrode » : c'est la dissolution de la couche passivante qui est le
mécanisme, et le gonflement de la rouille qui fait la gravité du phénomène.

**Question Q17**

**Stratégie.** Deux informations expérimentales, deux inconnues. On exprime la masse molaire du
minéral $K$, puis on traduit chaque information en une fraction massique. La perte de masse à $550^{\circ}$ C
est la déshydratation (départ des $y$ molécules d'eau).
**Rédaction.** Le minéral $K$ a pour formule $Al_{2}O_{3} \cdot xSiO_{2} \cdot y H_{2}O$, donc pour masse molaire

$M_{K} = M(Al_{2}O_{3}) + xM(SiO_{2}) + y M(H_{2}O) = 102 + 60x + 18y ($ en g $\cdot$ mo $l^{-1}).$

Le chauffage vers $550 \circ$ C provoque le départ de l'eau de constitution : la perte de masse relative est
la fraction massique en eau du minéral. La seconde analyse donne la fraction massique en silice. Le
système demandé est donc

$\right\}\left\{\frac{18y}{102 + 60x + 18y} = 0,140 ($ perte de masse à $550$ C$)$
$\left\{ \circ$

$\right\}\left\{\frac{60x}{102 + 60x + 18y} = 0,465 ($ teneur en $SiO_{2})$

$\square$

**Remarque.** La résolution (non demandée) est immédiate : en notant $M_{K}$ la masse molaire, la
fraction massique d'alumine vaut $1 - 0,140 - 0,465 = 0,395$, donc $M_{K} = 102/0,395 = 258$ g $\cdot$
mo $l^{-1}$ ; il vient alors $x = 0,465 \times 258/60 = 2,0$ et $y = 0,140 \times 258/18 = 2,0$. Le minéral $K$ est
$Al_{2}O_{3} \cdot2SiO_{2} \cdot2H_{2}O$, c'est-à-dire la kaolinite, principal constituant des argiles à ciment. Les valeurs
entières obtenues confirment la cohérence des deux données.

**Commentaire du correcteur.** Le mot « sans calculs » signifie que seul le système est demandé :
y répondre par deux équations correctes suffit, mais elles doivent être écrites en fonction des inconnues $x$ et $y$, pas en fonction de $M_{K}$ laissée indéterminée. Le piège physico-chimique est d'attribuer
la perte de masse à autre chose qu'à l'eau : à $550 \circ$ C, ni la silice ni l'alumine ne sont volatiles, et
le minéral ne contient pas de carbonate — c'est bien la déshydratation. Enfin, l'oxyde ferrique de
l'argile est mentionné par l'énoncé mais ne participe pas à ces bilans : il n'entre pas dans la formule
de $K$.

**Partie IV.3 — Les pluies acides**

**Question Q18**

**Stratégie.** (a) Un diacide donne deux équilibres successifs de déprotonation, à écrire avec l'eau
comme base. (b) L'attribution des courbes se fait par un raisonnement d'ordre : l'espèce la plus
acide domine à bas pH, la plus basique à haut pH. (c) Les points d'intersection à $50\%$ sont, par
définition, les points où deux espèces conjuguées ont même concentration, donc où $pH = pK_{a}$.
**Rédaction.** a) Les deux équilibres acido-basiques du diacide $H_{2}CO_{3,(aq)}$ (notation conventionnelle pour $(CO_{2,(aq)},H_{2}O)$) sont

$- + \bigl[ -\bigr] +$
$H_{2}CO_{3,(aq)} + H_{2}O = HCO_{3,(aq)} + H_{3}O_{(aq)}, Q_{r,1} = \frac{HCO_{3} [H_{3}O ]}{[H_{2}CO_{3}] c^{0}}$

$- 2_{-} + \bigl[ 2-\bigr] +$
$HCO_{3,(aq)} + H_{2}O = CO_{3,(aq)} + H_{3}O_{(aq)}, Q_{r,2} = \frac{CO_{3} [H_{3}O ]}{\bigl[HCO^{-}\bigr] c^{0}}$

$3$
les concentrations étant exprimées en mol $\cdot L^{-1}$ et $c^{0} = 1$ mol $\cdot L^{-1}$ (l'eau, solvant, a une activité
égale à $1$; les solutés sont assez dilués pour confondre activité et concentration rapportée à $c^{0}$). À
l'équilibre, $Q_{r,i} = K_{ai}$.
b) À pH très acide, la forme totalement protonée domine; à pH très basique, la forme totalement
déprotonée. La courbe (1), qui vaut $100\%$ à pH nul et s'annule au-delà de pH 8, est donc celle de
$H_{2}CO_{3}$ ; la courbe (3), nulle jusqu'à pH 8 et égale à $100\%$ en fin de diagramme, est celle de $CO_{3}^{2-}$ ;
la courbe (2), en cloche, est celle de l'amphotère $HCO^{-}$ :
$\frac{3}{(1) = H CO ; (2) = HCO^{-} ; (3) = CO^{2-}}$

$2 3,(aq) 3,(aq) 3,(aq)$

$- \left[ -\right]$
c) Pour le couple $H_{2}CO_{3}/HCO_{3}$ , $pH = pK_{a1} + log \frac{HCO_{3}}{H2CO3}$ : les deux espèces sont en concentra-

tions égales (courbes se croisant à $50\%$) lorsque $pH = pK_{a1}$. Le graphe donne, pour l'intersection

des courbes (1) et (2), $pH \approx 6,3$; pour celle des courbes (2) et (3), $pH \approx 10,3$. D'où

$pK_{a1} \approx 6,3 \Rightarrow K_{a1} \approx 5 \cdot 10^{-7} ; pK_{a2} \approx 10,3 \Rightarrow K_{a2} \approx 5 \cdot 10^{-11}$

$\square$

$100$

ecè
pse
'l $50$
e
d
%

$0$
0 2 4 $p$ 6 $Ka1$ 8 1 $p$ 0 $Ka2$ 12 14
pH

(1) $H2CO3$ (2) $HCO_{3}^{-}$ (3) $CO_{3}^{2-}$

**Figure 5** – Diagramme de distribution des trois espèces du diacide carbonique, retracé à partir des
valeurs $pK_{a1} = 6,3$ et $pK_{a2} = 10,3$ lues sur la figure 4 de l'énoncé. Les intersections à $50\%$ donnent
directement les $pK_{a}$.

**Commentaire du correcteur.** Deux exigences. D'abord la lecture du graphe : les intersections
se lisent à $50\%$, et à $50\%$ seulement — le maximum de la courbe en cloche (vers pH 8,3) n'est pas un
$pK_{a}$, c'est la demi-somme $(pK_{a1} + pK_{a2})/2$, qui vaut ici $8,3$ : un excellent contrôle de cohérence, à
écrire. Ensuite l'écriture des quotients réactionnels : l'eau n'y figure pas (solvant, activité $1$) et il faut
rapporter les concentrations à $c^{0}$ pour que $Q_{r}$ soit sans dimension, comme le demande l'énoncé qui
insiste sur les activités. Enfin, attribuer les courbes sans justification est risqué : la phrase « l'espèce
la plus acide prédomine aux pH les plus faibles » suffit à sécuriser trois attributions.

**Question Q19**

**Stratégie.** La solution est en contact avec l'atmosphère : c'est un réservoir de $CO_{2}$ à pression
partielle fixée. L'équilibre de dissolution impose alors la concentration en $CO_{2}$ dissous, indépendamment de tout ce qui se passe ensuite en solution — c'est ce qui distingue ce calcul de celui d'un acide
faible ordinaire : ici la forme acide n'est pas consommée, elle est renouvelée par le gaz.
**Rédaction.** Concentration en $CO_{2}$ dissous. La constante de l'équilibre $CO_{2,(g)} + H_{2}O =$
$(CO_{2,(aq)},H_{2}O)$ s'écrit, avec $a(CO_{2,(g)}) = P_{CO2}/P^{0}$ et $a(H_{2}O) = 1$ :

$K^{0}(T) = \frac{c/c^{0}}{P_{CO} /P^{0}} =\Rightarrow c = K^{0}(T) \frac{P_{CO2}}{P^{0}} c^{0} = K^{0}(T)x_{CO2} \frac{P}{P^{0}} c^{0},$

$2$
en utilisant la loi de Dalton $P_{CO2} = x_{CO2}P$. **À température** et **pression fixées,** $K^{0}(T)$**,** $x_{CO2}$ **et**
$P$ **sont fixés :** $c$ **est constante.** L'atmosphère impose la concentration en $CO_{2}$ dissous; elle n'est
pas affectée par les réactions acido-basiques ultérieures, qui sont compensées par un nouvel apport
de gaz. Numériquement, sous $P = P^{0} = 1$ bar :

$c = 3,1 \cdot 10^{-2} \times 3,4 \cdot 10^{-4} = 1,1 \cdot 10^{-5}$ mol $\cdot L^{-1}.$

pH de la solution. Les espèces présentes sont $H_{2}CO_{3}$ (à la concentration imposée $c$), $HCO_{3}^{-}$,
$CO_{3}^{2-}$, $H_{3}O^{+}$ et $OH^{-}$. On note $h = [H_{3}O^{+}]$. La solution sera acide ( $h \gg [OH^{-}]$) et la seconde

acidité, très faible ( $K_{a2} = 5 \cdot 10^{-11}$), sera négligeable : on le vérifiera à la fin. L'électroneutralité
s'écrit
$h = [HCO_{3}^{-}] + 2[CO_{3}^{2-}] + [OH^{-}] \approx [HCO_{3}^{-}].$

En reportant dans la première constante d'acidité, $K_{a1} = h[HCO_{3}^{-}]/c = h^{2}/c$, il vient

$h = \Leftarrow\Rightarrow pH = \frac{1}{2} (pK_{a1} - log c)$
$\sqrt{K_{a1} c}$

$pH = \frac{1}{2} (6,3 + 4,98) = 5,6.$

, c'est-à-dire $h = 2,3 \cdot 10^{-6}$ mol $\cdot L^{-1}$.
$\frac{pH \approx 5,6}{Toutes} -_{1}$

les concentrations (en mol $\cdot$ L ) :

$[H_{2}CO_{3}] = c = 1,1 \cdot 10^{-5} [H_{3}O^{+}] = 2,3 \cdot 10^{-6} \bigl[HCO_{3}^{-}\bigr] \approx h = 2,3 \cdot 10^{-6}$
$[OH^{-}] = K_{e}/h = 4,3 \cdot 10^{-9} \bigl[CO_{3}^{2-}\bigr] = K_{a2}[HCO_{3}^{-}]/h = K_{a2} = 5 \cdot 10^{-11}$

Vérification des approximations : $[OH^{-}] = 4,3 \cdot 10^{-9} \ll h$ et $2[CO_{3}^{2-}] = 10^{-10} \ll h$ : l'électroneutralité simplifiée était légitime. On note le résultat remarquable $[CO_{3}^{2-}] = K_{a2}$, conséquence directe
de $[HCO_{3}^{-}] = h$.

Commentaire. Une eau de pluie en équilibre avec l'atmosphère est donc naturellement acide, à
$pH \approx 5,6$, sans aucune pollution : c'est cette valeur qui sert de référence, et l'on ne parle de « pluie
acide » au sens strict qu'en dessous, lorsque $SO_{2}$ et $NO_{x}$ s'ajoutent au dioxyde de carbone. Avec
les $4,0$ Gt de ciment produites annuellement, dont la calcination libère environ une demi-tonne de
$CO_{2}$ par tonne de ciment, l'industrie cimentière est l'un des grands contributeurs à l'augmentation
de $x_{CO2}$ — donc, par la relation ci-dessus, à l'acidification des eaux. $\square$

**Commentaire du correcteur.** La question test le statut de $c$ : ce n'est pas une concentration
initiale qui se répartit ensuite entre les formes acido-basiques, c'est une concentration imposée en
permanence par la phase gazeuse. La conséquence est importante : on n'écrit pas $h^{2} = K_{a1}(c-h)$ mais
bien $h^{2} = K_{a1}c$, et il n'y a aucune condition « $h \ll c$ » à vérifier (elle serait d'ailleurs médiocrement
satisfaite ici, $h/c \approx 0,2$). Deuxième piège : oublier la loi de Dalton et prendre $P_{CO2} = 1$ bar au
lieu de $3,4 \cdot 10^{-4}$ bar, ce qui décale le pH de plus de $1,7$ unité. Enfin, l'énoncé demande toutes les
concentrations : cinq espèces, donc cinq valeurs, y compris $[OH^{-}]$ et $[CO_{3}^{2-}]$ qu'on obtient en dernier
et qui servent à valider les approximations.
## Partie V — Quelques propriétés thermodynamiques de la Terre

**Partie V.1 — Mesure de la conductivité thermique d'une roche**

**Question Q20**

**Stratégie.** Définition par analogie électrique, puis établissement de l'expression à partir de la
loi de Fourier en régime stationnaire unidimensionnel.
**Rédaction.** Définition. En régime stationnaire, pour un conducteur thermique traversé par un
flux thermique $\Phi$ (en W) et dont les faces d'entrée et de sortie sont aux températures $T_{e} > T_{s}$, on
appelle résistance thermique
$R_{th} = \frac{T_{e} - T_{s}}{\Phi},$

par analogie avec la loi d'Ohm $R = U/I$ (la température joue le rôle du potentiel, le flux thermique
celui de l'intensité). Elle s'exprime en K $\cdot W^{-1}$.

Expression. Le milieu étant unidimensionnel selon $z$ et sans source, le flux se conserve : $\Phi = j s$
avec $j$ uniforme. La loi de Fourier $\vec{\jmath} = -\lambda gradT$ donne $j = -\lambda dT/dz$, soit $dT = -\frac{\Phi}{\lambda s}dz$ ; en

intégrant sur la longueur $\ell$ : $T_{e} - T_{s} = \frac{\Phi\ell}{\lambda s}$. D'où

$R_{th} = \frac{\ell}{\lambda s}$

$\square$

**Commentaire du correcteur.** Question de cours pure : la seule chose qui puisse la faire perdre
est l'oubli des hypothèses (régime stationnaire, flux uniforme perpendiculaire à la section, absence
de source interne), qui sont précisément celles que l'énoncé rappelle. L'analogie avec la loi d'Ohm
mérite d'être citée : elle justifie l'additivité des résistances en série utilisée à la question suivante.

**Question Q21**

**Stratégie.** En régime stationnaire sans source, le flux est le même à travers toutes les couches
(elles sont en série, avec la même section $s$). On écrit deux différences de température, on divise
l'une par l'autre : le flux, inconnu, disparaît.
**Rédaction.** Les cinq couches (laiton du bas, contact 1, roche, contact 2, laiton du haut) ont la
même section $s$ et sont traversées, en régime stationnaire et sans source interne, par le même flux
thermique $\Phi$ (conservation du flux dans un tube de champ sans production). Ce sont des résistances
thermiques en série.
Entre l'eau chaude ( $T_{c}$, en $z = 0$) et l'interface $T_{1}$ (en $z = \ell$), on traverse le laiton inférieur seul :

$T_{c} - T_{1} = \Phi \frac{\ell}{\lambda_{l} s}.$

Entre $T_{1}$ et $T_{2}$, on traverse le contact 1, la roche et le contact 2 :

$\bigl( \bigr)$
$T_{1} - T_{2} = \Phi \frac{e_{1}}{\lambda_{1}s} + \frac{d}{\lambda s} + \frac{e_{2}}{\lambda_{2}s} .$

En divisant membre à membre, $\Phi$ et $s$ se simplifient :

$\bigl( \bigr)$
$\frac{T_{1} - T_{2}}{T_{c} - T_{1}} = \frac{\lambda_{l}}{\ell} \frac{d}{\lambda} + \frac{e_{1}}{\lambda_{1}} + \frac{e_{2}}{\lambda_{2}}$

$\square$

Détermination expérimentale de $\lambda$. Les résistances de contact $e_{1}/\lambda_{1}$ et $e_{2}/\lambda_{2}$ sont inconnues et
non reproductibles : il faut les éliminer. On note que le membre de droite est une fonction affine de
l'épaisseur $d$ de l'échantillon :

$\bigl( \bigr)$
$\frac{T_{1} - T_{2}}{T_{c} - T_{1}} = \frac{\lambda_{l}}{\ell\lambda} d + \frac{\lambda_{l}}{\ell} \frac{e_{1}}{\lambda_{1}} + \frac{e_{2}}{\lambda_{2}} .$

$\{ \}y\{ \} \{\}a\{\} \{ \}b\{ \}$

On réalise donc la mesure avec plusieurs échantillons de la même roche d'épaisseurs $d$ différentes,
en conservant rigoureusement le même montage (même serrage, mêmes contacts). On trace $y$ en
fonction de $d$ : les points sont alignés, la pente vaut $a = \lambda_{l}/(\ell\lambda)$, d'où

$\lambda = \frac{\lambda_{l}}{\ell a}$

Les résistances de contact n'interviennent que dans l'ordonnée à l'origine $b$ : la pente en est indépendante, l'indétermination est levée. (Elles se déduisent d'ailleurs de $b$ si on les souhaite.)
**Commentaire du correcteur.** L'établissement de la relation est du cours; la seconde est la
vraie question, et elle est de nature expérimentale. Répondre « on mesure $T_{c}$, $T_{1}$, $T_{2}$ et on isole $\lambda$ » ne
vaut rien : la relation contient deux inconnues supplémentaires. Le seul protocole qui « s'affranchit
des indéterminations » est celui de la variation d'un paramètre géométrique (ici $d$) et de l'exploitation
d'une pente. C'est un réflexe à avoir : une grandeur parasite additive se neutralise par une régression,
pas par une mesure unique. Il faut aussi préciser que les contacts doivent rester identiques d'un
échantillon à l'autre — sinon $b$ change avec $d$ et la droite disparaît.

eau froide : $T_{f}$
$z$

laiton : $\ell$, $\lambda_{l}$

$T^{2}$ contact 2 : $e_{2}$, $\lambda_{2}$

roche : $d$, $\lambda \Phi$ (même flux)

contact 1 : $e_{1}$, $\lambda_{1}$
$z = \ell T1$

laiton : $\ell$, $\lambda_{l}$

$z = 0$

eau chaude : $T_{c}$

**Figure 6** – Empilement de la figure 5 : cinq résistances thermiques en série, de même section $s$,
traversées par le même flux $\Phi$. Les deux résistances de contact, inconnues, sont éliminées par la
variation de l'épaisseur $d$ de la roche.

**Partie V.2 — Évolution de la température à l'intérieur de la Terre**

**Question Q22**

**Stratégie.** (a) C'est l'énergie potentielle d'interaction de deux masses ponctuelles, déjà établie
en Q7a. (b) On construit la sphère couche par couche : à chaque étape, l'énergie apportée est celle
de la coquille dans le champ de la boule déjà formée; on intègre de $0$ à $R$.
**Rédaction.** a) La sphère de masse $m$ et de rayon $r$ crée à l'extérieur le même champ qu'une
masse ponctuelle $m$ placée en $O$ (Q2). L'énergie potentielle d'interaction de la masse $dm$ amenée
depuis l'infini jusqu'à la surface ( $r$) est donc, d'après Q7a,

$dE_{pG}(r) = -\frac{Gmdm}{r}$

(nulle quand $dm$ est à l'infini).
b) On forme la sphère de rayon final $R$ par apports successifs de coquilles. Quand la sphère a le
rayon $r$, sa masse est $m(r) = \frac{4}{3}\pi r^{3}\mu$, et la coquille suivante apporte $dm = \mu d\tau = 4\pi\mu r^{2}dr$. L'énergie
gravitationnelle apportée est

$dE_{pG} = -\frac{Gm(r)dm}{r} = -\frac{G}{r} \times \frac{4}{3}\pi r^{3}\mu \times 4\pi\mu r^{2} dr = -\frac{16\pi^{2}}{3}G\mu^{2} r^{4} dr.$

L'énergie gravitationnelle de la distribution complète s'obtient en sommant sur toutes les coquilles,
de $0$ à $R$ : $R$
$E_{pG}(R) = -\frac{16\pi^{2}}{3}G\mu\int_{0}^{2} r^{4}dr = -\frac{16\pi^{2}}{15}G\mu^{2}R^{5}.$

Il reste à exprimer $\mu$ en fonction de la masse totale $M = \frac{4}{3}\pi R^{3}\mu$, soit $\mu = \frac{3M}{4\pi R^{3}}$ et $\mu^{2} = \frac{9M^{2}}{16\pi^{2}R^{6}}$ :

$E_{pG}(R) = -\frac{16\pi^{2}}{15} G \frac{9M^{2}}{16\pi^{2}R^{6}} R^{5} =\Rightarrow E_{pG}(R) = -\frac{3}{5} \frac{GM^{2}}{R}$

$\square$

Signe. L'énergie est négative : le système est lié. Pour disperser la Terre à l'infini, il faudrait
lui fournir $\frac{3}{5}GM^{2}/R > 0$; réciproquement, l'accrétion de la Terre a libéré cette énergie, qui a été
convertie en chaleur — c'est l'objet de la question suivante.
**Commentaire du correcteur.** Deux fautes classiques. (i) Écrire $E_{pG} = -Gmdm/r$ en prenant
pour $m$ la masse totale $M$ au lieu de la masse déjà accumulée $m(r)$ : l'intégrale donne alors un facteur
$3/2$ au lieu de $3/5$. C'est le point de la question : la sphère se construit, son champ croît en même
temps. (ii) Oublier que le résultat de Q2 (une sphère se comporte comme un point matériel pour
l'extérieur) autorise l'écriture de (a) — il doit être invoqué. Le facteur $3/5$, caractéristique de la
sphère homogène, se retient.

**Question Q23**

**Stratégie.** Bilan énergétique global : toute l'énergie libérée par l'accrétion est convertie en énergie
interne, donc en élévation de température de la masse $M_{T}$ de capacité thermique massique $C$.
**Rédaction.** L'énergie libérée lors de la formation est $-E_{pG}(R_{T}) = \frac{3}{5}GM_{T}^{2}/R_{T}$. Si elle est intégralement convertie en énergie thermique de la Terre, partie de $0$ K :

$2$
$M_{T} C (T_{eq} - 0) = \frac{3}{5} \frac{GM_{T}}{R_{T}} =\Rightarrow T_{eq} = \frac{3GM_{T}}{5C R_{T}}$

Application numérique avec les logarithmes de l'annexe :

$log T_{eq} = log 3-log 5+log G+log M_{T} -log C-log R_{T} = 0,48-0,70-10,17+24,78-3,00-6,81 = 4,58,$

soit
$T_{eq} \approx 4 \cdot 10^{4}$ K

Commentaire. La valeur est considérable — près de sept fois la température de surface du Soleil,
et bien supérieure à la température réelle du centre de la Terre (environ $6 \cdot 10^{3}$ K). Le modèle est
donc grossièrement excédentaire, pour trois raisons au moins : une part importante de l'énergie
d'accrétion a été rayonnée dans l'espace au fur et à mesure de la formation; la capacité thermique
n'est pas constante et les changements d'état (fusion, vaporisation) absorbent de l'énergie sans élever
la température; enfin la Terre s'est refroidie pendant $4,5$ milliards d'années. Le calcul garde pourtant
un sens physique fort : l'énergie d'accrétion suffisait très largement à fondre entièrement la planète,
ce qui explique sa différenciation en noyau métallique et manteau silicaté. $\square$

**Commentaire du correcteur.** L'application numérique doit impérativement passer par les
logarithmes (calculatrice interdite) : c'est un exercice de rigueur, où l'erreur la plus fréquente est un
signe dans la somme des logarithmes ($-log C$ et $-log R_{T}$). Le commentaire, lui, est explicitement
demandé : une valeur sans commentaire perd la moitié de la question. Le bon réflexe est de comparer
à une valeur connue (température du centre de la Terre, ou de surface du Soleil) avant de discuter
les hypothèses du modèle.

**Question Q24**

**Stratégie.** Équation différentielle linéaire du premier ordre à coefficients constants, à variables
séparables.
**Rédaction.** L'équation $\frac{dN_{i}}{dt} = -\frac{ln2}{\tau_{i}}N_{i}$ s'intègre en séparant les variables ( $N_{i} > 0$) : $\frac{dN_{i}}{N_{i}} =$

$-\frac{ln2}{\tau_{i}}dt$, d'où $lnN_{i}(t) = -\frac{ln2}{\tau_{i}}t +$ cte et

$\bigl( \bigr) -_{t/\tau_{i}}$
$N_{i}(t) = N_{i0} exp -\frac{ln2}{\tau_{i}} t = N_{i0} 2$

La seconde écriture rend évidente la signification de $\tau_{i}$ : $N_{i}(\tau_{i}) = N_{i0}/2$, le nombre de noyaux est
réduit de moitié au bout d'une demi-vie, conformément à la définition de l'énoncé. $\square$

**Commentaire du correcteur.** Rien à négocier ici, sinon la vérification finale que $\tau_{i}$ est bien la
demi-vie : elle ne coûte rien et montre que la constante $ln2$ n'est pas là par hasard. Attention à ne pas
confondre $\tau_{i}$ (demi-vie) avec la constante de temps $1/\lambda_{i} = \tau_{i}/ln2$ de la décroissance exponentielle.

**Question Q25**

**Stratégie.** La puissance volumique est le produit de l'énergie libérée par désintégration et du
nombre de désintégrations par unité de temps et de volume, c'est-à-dire $-dN_{i}/dt$. Il reste à exprimer
$N_{i0}$ à partir de la fraction massique et de la masse volumique de la roche.
**Rédaction.** Pendant $dt$, le nombre de noyaux de l'espèce $i$ qui se désintègrent par unité de
volume est $-dN_{i} = \frac{ln2}{\tau_{i}}N_{i}(t)dt$; chacun libère l'énergie $\epsilon_{i}$. La puissance volumique est donc

$\bigl( \bigr) -_{ln2t/\tau_{i}}$
$p_{v,i}(t) = \epsilon_{i} -\frac{dN_{i}}{dt} = \epsilon_{i} \frac{ln2}{\tau_{i}} N_{i0} e .$

Le nombre initial de noyaux par unité de volume se calcule à partir de la fraction massique $x_{i}$ (masse
de l'isotope rapportée à la masse de roche) et de la masse volumique $\mu$ du manteau : un mètre cube
de roche pèse $\mu$, contient $x_{i}\mu$ d'isotope $i$, soit $x_{i}\mu/M_{i}$ moles et donc

$N_{i0} = \frac{x_{i} \mu\mathcal{N}_{A}}{M_{i}} (M_{i}$ en kg $\cdot$ mo $l^{-1}).$

D'où

$p_{v,i}(t) = \frac{\epsilon_{i} ln2 x_{i} \mu\mathcal{N}_{A}}{\tau_{i} M_{i}} e^{-ln2t/\tau_{i}}$ et $p_{v}(t) = \sum_{i=1}^{3} \frac{\epsilon_{i} ln2 x_{i}\mu\mathcal{N}_{A}}{\tau_{i}M_{i}} e^{-ln2t/\tau_{i}}$

Contrôle numérique (à $t = 0$, avec $\mu = 4,5 \cdot 10^{3}$ kg $\cdot m^{-3}$ et $1$ an $= 3,16 \cdot 10^{7}$ s) :

$238 232 40$
$\frac{élément U Th K}{N (m^{-3}) 1,5 \cdot 10^{20} 4,7 \cdot 10^{20} 1,3 \cdot 10^{21}}$

$i0$
$p_{v,i}(0)$ (nW $\cdot m^{-3}$) $5,4 4,6 2,6$

soit $p_{v}(0) \approx 12,5$ nW $\cdot m^{-3}$ : c'est exactement l'ordonnée à l'origine de la figure 6. Et en multipliant
par le volume du manteau, $V = 0,84 \times \frac{4}{3}\pi R_{T}^{3} = 9,2 \cdot 10^{20} m^{3}$, on retrouve $P = 1,2 \cdot 10^{13}$ W, la
puissance annoncée par l'énoncé. Les deux contrôles concordent. $\square$

**Commentaire du correcteur.** Le piège d'unités est ici sévère : $M_{i}$ est donné en g $\cdot$ mo $l^{-1}$ et doit
être converti en kg $\cdot$ mo $l^{-1}$ (ou $\mu$ en g $\cdot m^{-3}$), et $\tau_{i}$ en années doit être converti en secondes — deux

facteurs $10^{3}$ et $3,16 \cdot 10^{7}$ qui, oubliés, décalent le résultat de dix ordres de grandeur. Second point :
$\epsilon_{i}$ est une énergie par noyau (et non par mole), il ne faut donc pas la multiplier une seconde fois
par $\mathcal{N}_{A}$. Enfin, la puissance volumique totale est une somme de trois exponentielles de constantes de
temps différentes : ce n'est pas une exponentielle, remarque décisive pour Q26.

**Question Q26**

**Stratégie.** Précisément parce que $p_{v}$ n'est pas une exponentielle, sa « demi-vie » ne se calcule
pas analytiquement de manière simple : l'énoncé demande donc une lecture graphique, qu'il faut
justifier en indiquant la construction faite sur le tracé.
**Rédaction.** La courbe de la figure 6 part de $p_{v}(0) \approx 12,5$ nW $\cdot m^{-3}$ (valeur confirmée par le calcul
de Q25) et décroît de façon monotone, mais pas exponentiellement : c'est la somme de trois exponentielles de demi-vies très différentes ( $1,26$; $4,46$ et $14,0$ milliards d'années). Sa pente logarithmique
varie donc au cours du temps, et l'on ne peut pas identifier $t_{1/2}$ à l'une des trois demi-vies.
Construction : on porte l'ordonnée $p_{v}(0)/2 \approx 6,3$ nW $\cdot m^{-3}$, on trace l'horizontale correspondante,
et l'on lit l'abscisse de son intersection avec la courbe :

$t_{1/2} \approx 5 \cdot 10^{9}$ ans

Cette valeur est intermédiaire entre les trois demi-vies, et proche de celle de l'uranium 238 ( $4,46$ Ga) :
c'est logique, puisque l'uranium et le thorium (les deux contributions dominantes à $t = 0$, $5,4$ et
$4,6$ nW $\cdot m^{-3}$) décroissent lentement tandis que le potassium, plus rapide, s'efface le premier. La
puissance radiogénique du manteau ne sera donc réduite de moitié que dans environ cinq milliards
d'années — autant dire à l'échelle de la fin de vie du Soleil. $\square$

12 $pv(0) \approx 12,5$

$3$) 10
$-$
$\cdot$ m 8
$p_{v}(0)/2 = 6,3$
Wn 6
(
$p^{v}$ 4

2
$t_{1/2} \approx 5$ **Ga**
0
$0 1 2 3 4 5 6 7 8 9 10$
$t$ (milliards d'années)

**Figure 7** – Allure reproduite de la figure 6 : somme des trois contributions $2^{38}U$, $2^{32}Th$ et $4^{0}K$
calculées en Q25. La construction graphique donne la date à laquelle la puissance volumique est
réduite de moitié, $t_{1/2} \approx 5 \cdot 10^{9}$ ans.

**Commentaire du correcteur.** La question exige « avec justification » : répondre $t_{1/2} = 4,46$ Ga
(demi-vie de l'uranium) ou faire la moyenne des trois demi-vies, c'est manquer le point essentiel —
une somme d'exponentielles n'est pas une exponentielle, donc la réduction de moitié de la somme n'a
pas de raison de coïncider avec la demi-vie d'un constituant. La justification tient en deux phrases,
mais elles font la question. Il faut par ailleurs reproduire le graphe et y tracer la construction
(horizontale à la demi-valeur, verticale de lecture) : une valeur nue, sans tracé, ne prouve rien.

**Question Q27**

**Stratégie.** Argument de symétrie, identique dans sa forme à celui de Q2 : la distribution de
sources (radioactivité uniforme) et les conditions aux limites (température imposée à la surface

d'une sphère) sont invariantes par toute rotation autour du centre.
**Rédaction.** La Terre est ici supposée homogène (masse volumique, capacité thermique et
conductivité uniformes), les sources radioactives sont réparties uniformément, et la condition
aux limites (température du sol $T_{s}$) est la même en tout point de la surface : la distribution est
invariante par toute rotation autour de $O$, c'est-à-dire à symétrie sphérique.
Tout plan contenant $O$ et le point $M$ est alors plan de symétrie de la distribution des sources
et des températures. Le champ de température, scalaire, est invariant dans ces symétries, donc son
gradient — et par la loi de Fourier $\vec{\jmath} = -\lambda gradT$, le vecteur densité de courant thermique —
appartient à l'intersection de tous ces plans, la droite $(OM)$ :

$\vec{\jmath} = j(M,t)\vec{u}_{r}$

Invariances : par la même symétrie sphérique, aucune grandeur ne peut dépendre des angles $\theta$ et $\varphi$;
$j$ ne dépend donc que de $r$ et du temps :

$\vec{\jmath}(M,t) = j(r,t)\vec{u}_{r}, T(M,t) = T(r,t).$

$\square$

**Commentaire du correcteur.** L'argument doit porter sur la distribution des sources et les
conditions aux limites, pas seulement sur la forme sphérique de la Terre : une sphère chauffée d'un
côté n'a évidemment pas un flux radial. Il faut aussi distinguer soigneusement les deux conclusions demandées : la direction (par les plans de symétrie) et la dépendance des variables (par les
invariances). Ce sont deux raisonnements différents, et l'énoncé demande explicitement les deux.

**Question Q28**

**Stratégie.** Bilan d'énergie sur un système fermé de volume fixe : la variation d'énergie interne
pendant $dt$ est égale à la chaleur reçue par conduction à travers les deux faces, augmentée de la
chaleur produite à l'intérieur. Il faut expliciter chaque terme et prendre garde à l'orientation des
flux.
**Rédaction.** Système : la coquille sphérique comprise entre les rayons $r$ et $r + dr$, de volume
$dV = 4\pi r^{2}dr$ et de masse $dm = \mu4\pi r^{2}dr$. Elle est immobile et indéformable : le premier principe
appliqué entre $t$ et $t + dt$ s'écrit $dU = \delta Q$, où $\delta Q$ regroupe la chaleur reçue par conduction et celle
produite en son sein.
Terme de gauche — variation d'énergie interne :

$dU = dm C dT = \mu C 4\pi r^{2} \frac{\partial T}{\partial t} dtdr.$

C'est l'énergie qu'il faut fournir à la masse $\mu4\pi r^{2}dr$, de capacité thermique massique $C$, pour élever
sa température de $dT = \frac{\partial T}{\partial t}dt$.

Premier terme de droite — bilan conductif. La puissance thermique traversant la sphère de
rayon $r$ vers l'extérieur est $\Phi(r,t) = j(r,t)\times4\pi r^{2}$. La coquille reçoit $\Phi(r)$ par sa face interne et perd
$\Phi(r + dr)$ par sa face externe :

$\delta Q_{cond} = [\Phi(r) - \Phi(r + dr)]dt = -d\bigl(j 4\pi r^{2}\bigr)dt.$

Second terme de droite — production interne : la radioactivité libère la puissance volumique $p_{v}^{\prime}$
dans tout le volume de la coquille, soit l'énergie

$\delta Q_{prod} = p_{v}^{\prime} 4\pi r^{2}dr dt.$

En reportant dans $dU = \delta Q_{cond} + \delta Q_{prod}$ :

$\mu C4\pi r^{2}\frac{\partial T}{\partial t} dtdr = -d\bigl(j 4\pi r^{2}\bigr)dt + p_{v}^{\prime} 4\pi r^{2} dr dt$

ce qui est la relation demandée. $\square$

$\Phi(r + dr)$

prod $u_{\prime}$ ctio $n_{2}$ interne
$p_{v} 4\pi r dr$

$O$
$\Phi(r) = 4\pi r^{2}j(r,t)$
$r + dr$
$r$

coquille grisée : masse $dm = \mu4\pi r^{2}dr$

**Figure 8** – Système du bilan de la question Q28 : la coquille sphérique reçoit $\Phi(r)$ par sa face
interne, cède $\Phi(r + dr)$ par sa face externe et produit $p_{v}^{\prime} 4\pi r^{2}dr$ en son sein.

**Commentaire du correcteur.** L'énoncé demande d'« expliciter le raisonnement » et la « signification physique » des trois termes : il faut donc nommer le système, invoquer le premier principe
pour un solide indéformable ( $dU = \delta Q$, il n'y a pas de travail des forces de pression), et commenter
chaque terme — variation d'énergie interne, bilan net de conduction, production interne. Le signe
$-$ devant la différentielle est le point délicat : la coquille reçoit $\Phi(r)$ et perd $\Phi(r +dr)$, donc le bilan
est $\Phi(r) - \Phi(r + dr) = -d\Phi$. Une erreur de signe ici inverse la conclusion de Q29 et donne une
température qui croît vers la surface.

**Question Q29**

**Stratégie.** On passe du bilan intégral à l'équation différentielle en simplifiant par $dr dt$, puis
on utilise la loi de Fourier. L'intégration fait apparaître deux constantes, fixées par la condition
de régularité au centre et la température de surface. La condition « $T$ finie en $r = 0$ » est un cas
dégénéré à traiter explicitement.
**Rédaction.** a) En régime stationnaire, $\partial T/\partial t = 0$ : le membre de gauche de la relation de Q28
s'annule et il reste, après simplification par $dt$,

$d\bigl(4\pi r^{2}j\bigr) = p_{v}^{\prime} 4\pi r^{2}dr \Leftarrow\Rightarrow \frac{d}{dr} \bigl(r^{2}j\bigr) = p_{v}^{\prime} r^{2}.$

La loi de Fourier donne $j = -\lambda\frac{dT}{dr}$ (la conductivité $\lambda$ est uniforme), d'où l'équation différentielle

vérifiée par $T(r)$ :
$\bigl( 2 \bigr) \prime$
$\frac{1}{r^{2}} \frac{d}{dr} r \frac{dT}{dr} = -\frac{p_{v}}{\lambda}$

b) Une première intégration donne

$2 \prime 3 \prime$
$r \frac{dT}{dr} = -\frac{p_{v}}{3\lambda}r + A =\Rightarrow \frac{dT}{dr} = -\frac{p_{v}}{3\lambda}r + \frac{A}{r^{2}},$

puis une seconde $\prime$
$T(r) = -\frac{p_{v}}{6\lambda}r^{2} - \frac{A}{r} + B.$

Le terme $-A/r$ diverge en $r = 0$ : la condition « $T$ finie au centre » impose $A = 0$ (physiquement,
$A /= 0$ correspondrait à une source ponctuelle placée en $O$). La condition de surface $T(R_{T}) = T_{s}$
$\prime 2$
donne alors $B = T_{s} + \frac{p_{v}R_{T}}{6\lambda}$, d'où

$\prime 2 2$
$T(r) = T_{s} + \frac{p_{v}}{6\lambda} \bigl(R_{T} - r \bigr)$

Le profil est parabolique, maximal au centre et décroissant vers la surface : la chaleur est produite
partout et évacuée vers l'extérieur, ce qui est bien le sens physique attendu.
c) Avec $A = 0$ :

$\bigl( \prime \bigr) \prime$
$j(r) = -\lambda\frac{dT}{dr} = -\lambda \times -\frac{p_{v}}{3\lambda}r =\Rightarrow j(r) = \frac{p_{v} r}{3}$

Contrôle : la puissance totale traversant la sphère de rayon $r$ vaut $4\pi r^{2}j(r) = \frac{4}{3}\pi r^{3}p_{v}^{\prime}$, c'est-à-dire
exactement la puissance produite à l'intérieur de cette sphère. En régime stationnaire, tout ce qui
est produit est évacué : le résultat est cohérent.
d) À la surface, $j(R_{T}) = p_{v}^{\prime}R_{T}/3$, donc

$p_{v}^{\prime} = \frac{3j(R_{T})}{R_{T}} = \frac{3 \times 70 \cdot 10^{-3}}{6,4 \cdot 10^{6}} =\Rightarrow p_{v}^{\prime} \approx 3 \cdot 10^{-8}$ W $\cdot m^{-3} = 33$ nW $\cdot m^{-3}$

Commentaire. Cette valeur est à comparer à la puissance volumique radiogénique mesurée en
Q25–Q26, $p_{v}(0) \approx 12,5$ nW $\cdot m^{-3}$ : le flux géothermique observé correspond à une production volumique environ trois fois plus grande que ce que la radioactivité du manteau peut fournir aujourd'hui.
Deux conclusions :
— la radioactivité n'explique qu'environ $40\%$ du flux géothermique; le reste est de la chaleur résiduelle, héritée de l'accrétion (Q23) et de la cristallisation de la graine, que la Terre évacue en
se refroidissant. L'hypothèse de régime stationnaire faite en Q29 est donc en défaut : le terme
$\mu C \partial T/\partial t$ de Q28, qu'on a annulé, est en réalité du même ordre que les autres;
— d'après la figure 6, la puissance radiogénique était bien plus grande dans le passé (elle valait le
double il y a cinq milliards d'années) : la Terre primitive était beaucoup plus chaude, et son
refroidissement séculaire est un processus en cours.

**Remarque.** Le profil obtenu en (b) donne au centre $T(0) = T_{s} + p_{v}^{\prime}R_{T}^{2}/(6\lambda) \approx 7 \cdot 10^{4}$ K avec
$\lambda \approx 3$ W $\cdot K^{-1}\cdot m^{-1}$, dix fois la température réelle du centre de la Terre. Le modèle purement conductif
est donc lui aussi grossièrement faux : dans le manteau, la chaleur est essentiellement transportée
par convection (mouvements lents de la roche ductile), infiniment plus efficace que la conduction. Le
calcul reste utile comme majorant et comme preuve, par l'absurde, de l'existence de la convection
mantellique.

$\square$

$T(0) \prime 2 2$
$T(r) = T_{s} + \frac{p_{v}}{6\lambda}(R_{T} - r )$

$)$
$r($
$T$

$T_{s}$
$0 0.25 0.5 0.75 1$
$r/R_{T}$

**Figure 9** – Profil radial de température dans le modèle conductif à source uniforme : une parabole,
maximale au centre, de tangente horizontale en $r = 0$ (conséquence de $A = 0$, c'est-à-dire de l'absence
de source ponctuelle centrale).

**Commentaire du correcteur.** Trois points de vigilance. (i) La constante $A$ : la condition
« température finie au centre » n'est pas décorative, c'est elle qui l'annule, et il faut dire pourquoi
($-A/r \rightarrow \infty$). (ii) La cohérence de $j(r)$ avec le bilan global, contrôle d'une ligne qui garantit tout
le calcul. (iii) Le commentaire de (d) est explicitement demandé « compte tenu de Q26 » : il ne
s'agit donc pas de commenter l'ordre de grandeur dans l'absolu, mais de comparer $33$ nW $\cdot m^{-3}$ aux
$12,5$ nW $\cdot m^{-3}$ de la radioactivité et d'en tirer la conclusion physique — la Terre se refroidit encore.
Une copie qui donne la valeur numérique sans cette comparaison laisse l'essentiel de côté.
## Partie VI — Le champ magnétique terrestre

**Question Q30**

**Stratégie.** L'expression intrinsèque est donnée : il suffit de projeter. Le seul travail est d'exprimer
$\vec{u}_{z}$ dans la base sphérique et de faire attention au signe de $\vec{m} = -m\vec{u}_{z}$, qui est l'information physique
de la partie (le moment dipolaire terrestre pointe vers le sud).
**Rédaction.** Dans la base sphérique, $\vec{u}_{z} = cos\theta \vec{u}_{r} - sin\theta \vec{u}_{\theta}$, donc

$\vec{m} = -m\vec{u}_{z} = -mcos\theta \vec{u}_{r} + msin\theta \vec{u}_{\theta}, \vec{m} \cdot \vec{r} = \vec{m} \cdot (r\vec{u}_{r}) = -mr cos\theta.$

En reportant dans l'expression intrinsèque :

$\vec{B}(M) = \frac{\mu_{0}}{4\pi} \frac{3(m\vec \cdot\vec r)\vec r - r^{2}m\vec}{r^{5}} = \frac{\mu_{0}}{4\pi r^{3}} [3(-mcos\theta)\vec{u}_{r} - (-mcos\theta \vec{u}_{r} + msin\theta \vec{u}_{\theta})],$

soit après réduction

$B_{r} = -\frac{\mu_{0} mcos\theta}{2\pi r^{3}}, B_{\theta} = -\frac{\mu_{0} msin\theta}{4\pi r^{3}}, B_{\varphi} = 0.$

La composante orthoradiale $B_{\varphi}$ est nulle : le champ d'un dipôle est contenu dans les plans méridiens.
C'était prévisible : tout plan contenant l'axe du dipôle est plan d'antisymétrie de la distribution de
courants (la boucle de courant équivalente s'y réfléchit en changeant de sens), et en un point d'un
plan d'antisymétrie des courants le champ magnétique appartient à ce plan. $\square$

Contrôle de signe. Au pôle Nord ( $\theta = 0$), $B_{r} = -\mu_{0}m/(2\pi r^{3}) < 0$ : le champ est dirigé vers
l'intérieur de la Terre, ce qui est bien le comportement observé (une aiguille aimantée libre plonge
vers le sol dans l'hémisphère Nord). C'est la conséquence du signe $\vec{m} = -m\vec{u}_{z}$ imposé par l'énoncé.

**Commentaire du correcteur.** La projection de $\vec{u}_{z}$ sur la base sphérique est le seul calcul, et
c'est celui qu'on rate : $\vec{u}_{z} = cos\theta \vec{u}_{r} - sin\theta \vec{u}_{\theta}$ (signe $-$). Deuxième piège : ne pas oublier le signe

de $\vec{m}$, qui donne un champ opposé au dipôle « standard » des formulaires. Enfin, les facteurs $2\pi$ et
$4\pi$ diffèrent d'une composante à l'autre : $B_{r}$ hérite du facteur 2 issu du terme $3(\vec{m} \cdot \vec{r})\vec{r}$ combiné à
$-r^{2}\vec{m}$, et l'expression finale doit vérifier $B_{r}/B_{\theta} = 2cot\theta$, contrôle immédiat.

**Question Q31**

**Stratégie.** Une ligne de champ est en tout point tangente au champ : on écrit la colinéarité de
$d\vec{\ell}$ et de $\vec{B}$ en coordonnées sphériques, ce qui donne une équation différentielle à variables séparables.

**Rédaction.** Dans un plan méridien ( $\varphi$ fixé, ce qui est licite puisque $B_{\varphi} = 0$ : une ligne de
champ issue d'un plan méridien y reste), un déplacement élémentaire le long de la ligne s'écrit
$d\vec{\ell} = dr \vec{u}_{r} + r d\theta \vec{u}_{\theta}$. La colinéarité $d\vec{\ell} \Vert \vec{B}$ s'écrit

$dr r d\theta$
$\frac{dr}{B_{r}} = \frac{rd\theta}{B_{\theta}} =\Rightarrow = .$
$-\frac{\mu_{0}mcos\theta}{2\pi r^{3}} -\frac{\mu_{0}msin\theta}{4\pi r^{3}}$

Les facteurs $-\mu_{0}m/(4\pi r^{3})$ se simplifient (ils sont non nuls pour $r > 0$), et il reste, pour $\theta \in]0,\pi[$ où
$sin\theta /= 0$ :
$\frac{dr}{2cos\theta} = \frac{rd\theta}{sin\theta} \Leftarrow\Rightarrow \frac{dr}{r} = 2 \frac{cos\theta}{sin\theta} d\theta.$

En intégrant : $lnr = 2ln\vert sin\theta\vert +$ cte, d'où

$r(\theta) = K sin^{2} \theta, K > 0$ constante d'une ligne de champ.

Chaque valeur de $K$ décrit une ligne de champ : elle part de l'axe des pôles ( $r \rightarrow 0$ quand $\theta \rightarrow 0$
ou $\pi$), s'écarte jusqu'à la distance maximale $r = K$ dans le plan équatorial, et revient sur l'axe. Les
lignes sont donc des boucles fermées passant par le voisinage du centre. Leur sens se lit sur Q30 : au
pôle Nord ( $\theta = 0$) on a $B_{r} = -\mu_{0}m/(2\pi r^{3}) < 0$, le champ est dirigé vers le centre, donc les lignes
de champ pénètrent dans le sol au pôle Nord; à l'équateur, $B_{\theta} < 0$ signifie que le champ est porté
par $-\vec{u}_{\theta}$, c'est-à-dire dirigé vers le nord. À l'extérieur de la Terre, les lignes vont donc du Sud vers
le Nord — ce qui est cohérent avec l'orientation d'une boussole, dont la composante horizontale du
champ (Q32) pointe vers le nord. $\square$

N

$\vec{m}$

S

**Figure 10** – Lignes de champ $r = K sin^{2} \theta$ du dipôle magnétique terrestre dans un plan méridien,
pour quatre valeurs de $K$ (le cercle central figure la Terre). Le moment $\vec{m} = -m\vec{u}_{z}$ pointe vers le
sud : à l'extérieur, les lignes de champ vont du pôle Sud vers le pôle Nord géographique, où elles
pénètrent dans le sol (flèches).

**Commentaire du correcteur.** La relation de colinéarité doit être écrite proprement — $dr/B_{r} =$
$rd\theta/B_{\theta}$ et non $dr/B_{r} = d\theta/B_{\theta}$ : le facteur $r$ vient de la composante orthoradiale du déplacement
en sphériques, et l'oublier donne $r = K sin\theta$, une courbe fausse. Il faut aussi exclure $\theta = 0$ et
$\theta = \pi$ (où $sin\theta = 0$) avant de diviser : l'axe des pôles est lui-même une ligne de champ particulière,
obtenue comme cas limite. Enfin, le tracé demandé doit montrer trois choses : des boucles fermées,
le maximum d'éloignement dans le plan équatorial, et le sens du champ.

**Question Q32**

**Stratégie.** Il faut relier les composantes sphériques aux composantes locales (horizontale et
verticale) : $\vec{u}_{r}$ est la verticale ascendante du lieu et $\vec{u}_{\theta}$ est horizontal, dirigé vers le sud le long du
méridien. Puis remplacer la colatitude par la latitude.
**Rédaction.** En un point du sol, $r = R_{T}$, et la base sphérique locale s'interprète ainsi : $\vec{u}_{r}$ est la
verticale ascendante ; $\vec{u}_{\theta}$, tangent au méridien dans le sens des colatitudes croissantes, est horizontal,
dirigé vers le sud. Avec $\Lambda = \pi/2 - \theta$, $cos\theta = sin\Lambda$ et $sin\theta = cos\Lambda$ :

$B_{r} = -\frac{\mu_{0}msin\Lambda}{2\pi R^{3}}, B_{\theta} = -\frac{\mu_{0}mcos\Lambda}{4\pi R^{3}}.$

$T T$
Composante horizontale. Elle est portée par $\vec{u}_{\theta}$ ; comme $B_{\theta} < 0$ (pour $\vert\Lambda\vert < \pi/2$), le champ horizontal
est dirigé selon $-\vec{u}_{\theta}$, c'est-à-dire vers le nord — c'est ce qui oriente les boussoles. Sa norme vaut

$B_{h} = \frac{\mu_{0} m cos\Lambda}{4\pi R^{3}}$ (dirigée vers le nord)

$T$

Composante verticale. Elle est portée par $\vec{u}_{r}$ (verticale ascendante) :

$B_{v} = B_{r} = -\frac{\mu_{0} m sin\Lambda}{2\pi R^{3}}$

$T$
Dans l'hémisphère Nord ( $\Lambda > 0$), $B_{v} < 0$ : le champ plonge vers le sol, de norme $\mu_{0}msin\Lambda/(2\pi R_{T}^{3})$;
il est horizontal à l'équateur ( $\Lambda = 0$) et vertical aux pôles. L'angle d'inclinaison $I$ du champ sous
l'horizontale vérifie $tanI = \vert B_{v}\vert/B_{h} = 2tan\Lambda$. $\square$

N
$B_{h}$ (nord)
$\vec{u}_{r}$ (verticale)
$M$

$B_{v}$ (vers le bas) $\vec{u}$ (sud)
$\frac{\Lambda \theta}{O}$ équateur

S

**Figure 11** – Base locale au point $M$ de latitude $\Lambda$ : $\vec{u}_{r}$ est la verticale ascendante, $\vec{u}_{\theta}$ pointe vers
le sud. Dans l'hémisphère Nord, la composante horizontale du champ est dirigée vers le nord et la
composante verticale vers le bas.

**Commentaire du correcteur.** La question ne demande pas un calcul mais une traduction :
passer des composantes sphériques aux composantes locales, ce qui suppose de savoir que $\vec{u}_{r}$ est
la verticale ascendante et $\vec{u}_{\theta}$ l'horizontale dirigée vers le sud. La confusion latitude/colatitude est
l'erreur qui coûte cher, car elle échange $sin$ et $cos$ et donc les rôles des composantes; le contrôle est
immédiat : à l'équateur, le champ terrestre est horizontal (l'aiguille d'une boussole y reste à plat),
donc $B_{v}(\Lambda = 0) = 0$ et $B_{h}$ maximal — ce que donnent bien les expressions ci-dessus. Enfin, l'énoncé
demande les composantes « en fonction de $m$, $\Lambda$, $\mu_{0}$ et de $R_{T}$ » : le rayon $r$ doit avoir été remplacé
par $R_{T}$.

**Question Q33**

**Stratégie.** À l'équateur la composante verticale est nulle : l'intensité mesurée est la composante
horizontale. On inverse la relation de Q32.
**Rédaction.** Sur le sol de l'équateur, $\Lambda = 0$ : d'après Q32, $B_{v} = 0$ et $B = B_{h} = \frac{\mu_{0}m}{4\pi R^{3}}$. D'où

$T$

$3 3$
$m = \frac{4\pi R_{T} B}{\mu_{0}} = \frac{R_{T}B}{10^{-7}}$

puisque $\mu_{0}/(4\pi) = 10^{-7}$ H $\cdot m^{-1}$ (SI).

Application numérique par les logarithmes :

$log m = 3log R_{T} + log B + 7 = 3 \times 6,81 + log\bigl(2,6 \cdot 10^{-5}\bigr) + 7 = 20,43 - 4,59 + 7 = 22,84,$

soit
$m \approx 7 \cdot 10^{22}$ A $\cdot m^{2}$

(la valeur admise pour le moment dipolaire terrestre est $7,7\cdot10^{22}$ A $\cdot m^{2}$ : le modèle dipolaire, malgré
sa simplicité, restitue correctement l'ordre de grandeur et même le premier chiffre significatif). $\square$

**Commentaire du correcteur.** Le seul piège est d'utiliser la formule de $B_{r}$ (avec son $2\pi$) au
lieu de celle de $B_{h}$ : à l'équateur, le champ est purement horizontal, c'est donc $B_{\theta}$ qu'il faut inverser,
et le résultat serait divisé par deux dans le cas contraire. La simplification $\mu_{0}/(4\pi) = 10^{-7}$ évite
de manipuler $\pi$ dans les logarithmes. Enfin, comparer à la valeur admise — ou simplement vérifier
que l'ordre de grandeur $10^{22}$ A $\cdot m^{2}$ est colossal, ce qui exclut tout aimant permanent et impose le
mécanisme de la dynamo dans le noyau liquide — est le genre de conclusion physique qui distingue
une bonne copie.

**FIN**
