# Copie — Épreuve spécifique de Physique

CCINP, session 2026 — filière PC (sujet PC2P), durée 4 h
Nanorhéologie par appareil à force dynamique de surface (dSFA)

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore paru (publication attendue
à l'automne 2026). Ce document a été rédigé à partir du seul énoncé et du programme officiel de
physique des classes de PCSI et PC (millésime 2021) : c'est une copie IA, et non un corrigé du jury.
Les blocs « Commentaire du correcteur » ne citent aucune statistique ni aucune remarque de jury :
ils signalent les pièges intrinsèques de chaque question et rappellent le point de programme mobilisé.
## Présentation et fil directeur

Le sujet suit, question après question, la chaîne de mesure d'un appareil à force dynamique de
surface : une sphère oscille à quelques dizaines de hertz à une distance de quelques nanomètres
à quelques centaines de nanomètres d'un plan, et l'on veut mesurer la force que le film de fluide
confiné exerce sur le plan. Trois maillons sont examinés successivement. La **partie I** construit le
capteur de force : un interféromètre de Michelson (lame d'air puis coin d'air) convertit le déplacement
du plan en éclairement, deux photodiodes et un convertisseur courant-tension à ALI convertissent
cet éclairement en tension, puis l'oscillateur amorti « plan + porte-plan + cantilever » relie ce
déplacement à la force par une fonction de transfert du second ordre, calibrée sur deux graphes
expérimentaux. La **partie II** construit le capteur de déplacement relatif : un condensateur plan
(électrostatique, capacité, circuit $LC$) puis, en mécanique des fluides, l'écoulement d'air « chassé
» entre les armatures, qui produit une force parasite du même ordre de grandeur que celle qu'on
cherche à mesurer. La **partie III** exploite l'appareil : impédance hydrodynamique, validation du
modèle de Reynolds sur des données réelles, et mesure d'une longueur de glissement.
L'unité du problème est double. Physiquement, un même schéma revient trois fois : un film
mince de fluide écrasé entre deux surfaces quasi parallèles, dont l'écoulement radial engendre une
surpression et donc une force proportionnelle à la vitesse d'écrasement (force de Reynolds). Méthodologiquement, le sujet enchaîne des mises en équation locales (Maxwell, conservation de la masse,
Navier-Stokes) systématiquement simplifiées par des comparaisons d'échelles : $\ell_{1} \ll \ell_{0} \ll R$, $Re \ll 1$,
terme instationnaire négligeable. C'est cette gymnastique-là, plus que les calculs, qui fait la difficulté
du sujet.

**Carte de lecture (structure, pas barème).** Les trois parties sont indépendantes, mais à l'intérieur de chacune les enchaînements sont serrés. Points d'appui à ne pas manquer, parce que toute
la suite en dépend :
— Q7–Q8 fixent $\delta(x) = \delta_{0} + 2x$ et la forme canonique de $\mathcal{E}(x)$ : Q9 à Q13 en découlent mécaniquement;
$\frac{H}{c}$
— Q16 (forme canonique de $m$) commande Q17 à Q21; les lectures graphiques Q19–Q21 ne sont
exploitables qu'avec $\omega_{0}$, $Q$ orrectement définis;
— Q22–Q24 (symétries, invariances, Maxwell) donnent $E\vec = (U/\ell)\vec{u}_{x}$, d'où la capacité, la fréquence
$f_{LC}$ et la sensibilité Q29;

— Q32 (débit nul à travers une surface fermée) est le pivot de Q34, et Q34 fournit $u(r,t)$ dont Q39
et Q40 ont besoin;
— Q43 ( $Z^{\prime} = 0$, $Z^{\prime\prime} \propto 1/h_{0}$) est la clef de lecture des figures 12 à 14 : Q44 et Q45 ne sont que la
confrontation de ce résultat aux données.
Les applications numériques sont toutes à un chiffre significatif, calculatrice interdite : il faut donc
arrondir tôt et surveiller les puissances de dix.
## Partie I — Mesure de la force s'exerçant sur le plan

**I.1 — Mesure interférométrique du déplacement du plan**

**Q1**

**Stratégie.** On remplace le miroir $M_{2}$ par son image $M_{2}^{\prime}$ à travers la séparatrice : l'interféromètre
est alors équivalent à une lame d'air d'épaisseur $e$ limitée par $M_{1}$ et $M_{2}^{\prime}$, parallèles. On calcule ensuite
la différence de marche entre le rayon réfléchi sur la première face et celui réfléchi sur la seconde, pour
deux rayons issus du même rayon incident et qui se retrouvent parallèles (interférences à l'infini).
**Rédaction.** Le schéma équivalent est celui de la figure 1. Le rayon incident, d'angle d'incidence
$i$ par rapport à la normale aux miroirs, arrive en $A$ sur $M_{2}^{\prime}$ ; il donne le rayon (1) réfléchi en $A$, et
le rayon (2) qui traverse, se réfléchit en $B$ sur $M_{1}$ et ressort en $C$ sur $M_{2}^{\prime}$. Les rayons (1) et (2) sont
parallèles; leur différence de marche à l'infini se calcule en projetant $C$ sur le rayon (1) en $H$ (le
plan d'onde $CH$ leur est commun) :

$\delta = (AB + BC) - AH.$
Comme $(AB\widehat{,norm}$ ale$) = i$ et $AB = BC = \frac{e}{cosi}$, et comme $AC = 2etani$ donc $AH = AC sini =$

$\frac{2esin^{2} i}{cosi}$, il vient

$\delta = \frac{2e}{cosi} - \frac{2esin^{2} i}{cosi} = \frac{2e(1 - sin^{2} i)}{cosi}.$

$\delta = 2ecosi$
(l'indice de l'air vaut $n = 1$, et l'énoncé demande de ne pas tenir compte des déphasages de réflexion,
ce qui supprime le terme $\lambda/2$ usuel). $\square$

**rayon incident** (1) (2)

$i$
$H$

$M_{2}^{\prime}$
$A C$

$e$

$M_{1}$
$B$

**Figure 1** – Schéma équivalent en lame d'air : le rayon incident d'angle $i$ donne le rayon (1) réfléchi
sur $M_{2}^{\prime}$ et le rayon (2) réfléchi sur $M_{1}$ ; $H$ est le pied de la perpendiculaire abaissée de $C$ sur (1). La
différence de marche vaut $\delta = (AB + BC) - AH = 2ecosi$.

**Commentaire du correcteur.** Le programme de PC demande explicitement d'« établir et
utiliser l'expression de l'ordre d'interférences en fonction de l'épaisseur de la lame, l'angle d'incidence

et la longueur d'onde » : le calcul de $\delta$ est donc exigible, et un résultat posé sans figure ni justification
ne vaut rien. Deux erreurs classiques : oublier le terme $-AH$ (on trouve alors $2e/cosi$, qui croît
avec $i$, ce qui contredirait le fait que les anneaux rentrent au centre); et écrire $2necosr$ sans dire
que $n = 1$ et $r = i$ ici.

**Q2**

**Stratégie.** Lire le résultat de Q1 : $\delta$ ne dépend que de $i$, à épaisseur fixée. Puis se souvenir que
la lentille de projection fait correspondre une direction à un point de son plan focal image.
**Rédaction.** À $e$ fixé, $\delta = 2ecosi$ ne dépend que de l'angle d'incidence $i$ : tous les rayons de même
inclinaison, quel que soit leur point d'impact sur les miroirs, possèdent le même état interférentiel.
Les franges sont donc les lieux $i = cste$ : d'où le nom de franges d'égale inclinaison. Le dispositif
étant invariant par rotation autour de la normale aux miroirs, ces lieux sont des cônes de demi-angle
$i$; la lentille $(\mathcal{L})$ conjugue la direction $i$ avec un point situé à la distance $f^{\prime} tani$ de son foyer image,
d'où des anneaux concentriques centrés sur le foyer.
Sans le condenseur, le faisceau laser est quasi parallèle : une seule incidence $i \simeq 0$ éclaire les
miroirs. Tous les rayons convergent alors au foyer image de la lentille : on n'observe qu' **une tache**
**lumineuse ponctuelle**, uniformément éclairée, dont seule la brillance dépend de $\delta = 2e$ — aucun
anneau. Le condenseur, en rendant le faisceau divergent, fournit l'étendue angulaire (la « source
spatialement étendue ») nécessaire à l'observation des anneaux. $\square$

**Commentaire du correcteur.** La question teste la compréhension du rôle de la source étendue
dans un interféromètre à division d'amplitude. Le piège est de répondre « on observerait des franges
rectilignes » ou « la figure serait moins contrastée » : ce n'est pas une question de contraste mais
d'existence de la figure, puisqu'un unique angle d'incidence ne balaie qu'un seul état interférentiel.

**Q3**

**Stratégie.** Écrire le rayon angulaire des anneaux en fonction de $e$ par un développement limité
de $cosi$ aux petits angles, puis faire tendre $e$ vers $0$.
$\bigl($ **Rédac** $\bigr)$ **tion.** Le contact optique correspond à $e = 0$. Pour de petites incidences, $\delta = 2ecosi \simeq$
$2e 1 - \frac{i^{2}}{2}$ , et l'ordre d'interférences vaut

$p(i) = \frac{\delta}{\lambda} = \frac{2e}{\lambda} - \frac{ei^{2}}{\lambda} = p_{0} - \frac{ei^{2}}{\lambda}, p_{0} = \frac{2e}{\lambda}.$

L'ordre est maximal au centre et décroît quand $i$ augmente. Le $k$-ième anneau brillant à partir du
centre vérifie $p_{0} - p = k$, soit
$\surd$
$i_{k} = \frac{k\lambda}{e} ,$

$\prime \prime\sqrt{k\lambda/e}$
et son rayon sur l'écran vaut $\rho_{k} = f tani_{k} \simeq f$ . Ce rayon **augmente** quand $e$ diminue : en
approchant du contact optique, les anneaux se dilatent et disparaissent par le bord de l'écran.

Il faut **augmenter** le rayon des anneaux; au contact optique le champ devient
uniformément éclairé (teinte plate).

$\square$

**Commentaire du correcteur.** Le raisonnement doit être quantitatif : « les anneaux grossissent
» sans la loi $i_{k} \propto e^{-1/2}$ n'est qu'une affirmation. Attention au sens de variation : les anneaux «
rentrent » au centre quand $e$ augmente — c'est l'inverse de ce qu'on cherche ici.

**Q4**

**Stratégie.** Le contact optique signifie que $M_{1}$ et l'image $M_{2}^{\prime}$ de $M_{2}$ sont confondus, c'est-à-dire
que les deux bras ont même longueur optique depuis la séparatrice.
**Rédaction.** Sur la figure 2 de l'énoncé, la lumière issue de la séparatrice parcourt, dans le bras 1,
la distance $d$ jusqu'au miroir à $45^{\circ}$ puis la distance $d_{1}$ jusqu'à $M_{1}$ ; dans le bras 2, elle parcourt $d_{2}-x$
jusqu'à $M_{2}$. Le contact optique ( $e = 0$) est atteint lorsque les deux chemins optiques sont égaux;
pour $x = 0$ :
$d + d_{1} = d_{2}$
$\square$

**Commentaire du correcteur.** Question de lecture de figure, à traiter en deux lignes. La seule
ampaplaardtrieesnstebpeolsestibbleienestaud'boruabsli1er: olenséecgrmiraenittavloerrtsic $d$ al $=d d$ (le, cteraqjueti essétpafarautxr.ice $\rightarrow$ miroir à $45^{\circ}$), qui

$1 2$

**Q5**

**Stratégie.** En coin d'air les franges sont localisées sur les miroirs. Pour les voir sur un écran, il
faut conjuguer les miroirs et l'écran par la lentille : relation de conjugaison de Descartes pour une
lentille mince.
**Rédaction.** Les franges sont localisées sur les miroirs, donc sur $M_{2}$, situé à la distance $D$ en
amont de $(\mathcal{L}^{\prime})$. En notant $A$ le point objet (sur les miroirs) et $A^{\prime}$ son image, avec $OA = -D$ et
$OA^{\prime} = D^{\prime}$, la relation de conjugaison $\frac{1}{OA^{\prime}} - \frac{1}{OA} = \frac{1}{f^{\prime}}$ donne

$\frac{1}{D^{\prime}} + \frac{1}{D} = \frac{1}{f^{\prime}} =\Rightarrow D^{\prime} = \frac{Df^{\prime}}{D - f^{\prime}}$

L'image n'est réelle (donc observable sur un écran) que si $D > f^{\prime}$, ce qui est réalisable puisque $(\mathcal{L}^{\prime})$
est de courte focale. $\square$

**Commentaire du correcteur.** Le point de programme est « le lieu de localisation des franges
étant admis » : il faut donc dire que les franges du coin d'air sont localisées sur les miroirs, sinon la
conjugaison n'a aucune raison d'être. Erreur classique : placer l'écran dans le plan focal image (c'est
le réglage de la lame d'air, pas celui du coin d'air).

**Q6**

**Stratégie.** En incidence quasi normale, $\delta = 2e_{0}(y) = 2\alpha y$ : l'état interférentiel ne dépend que de
l'épaisseur locale. On en déduit la forme des franges, puis l'interfrange sur les miroirs, que la lentille
agrandit du grandissement transversal.
**Rédaction.** L'écart entre les miroirs à l'abscisse $y$ vaut $e_{0}(y) = \alpha y$ (angle $\alpha$ petit), donc $\delta(y) =$
$2\alpha y$ : $\delta$ ne dépend que de $y$. Les franges sont les lieux $\delta = cste$, c'est-à-dire les **droites** $y = cste$,
parallèles à l'arête du coin : ce sont des franges rectilignes, appelées **franges d'égale épaisseur**.
Sur les miroirs, deux franges brillantes consécutives correspondent à $\Delta\delta = \lambda$, soit $2\alpha\Delta \lambda$ :
$\frac{y =}{\prime}$
$\Delta y = \frac{\lambda}{2\alpha}$. La lentille conjugue les miroirs et l'écran avec le grandissement transversal $\gamma = \frac{OA}{OA} =$

$-\frac{D^{\prime}}{D}$, donc l'interfrange sur l'écran est $\vert\gamma\vert\Delta y$ :

$i_{e} = \frac{D^{\prime}}{D} \cdot \frac{\lambda}{2\alpha}$

$\square$

$M_{2}$
$e_{0}(y)$
$\alpha M_{1}$
$O y$

$i_{e}$

écran : franges rectilignes, interfrange $i_{e}$

**Figure 2** – Coin d'air : l'épaisseur locale $e_{0}(y) = \alpha y$ croît linéairement, les franges sont des droites
d'égale épaisseur perpendiculaires à $y$, d'interfrange $i_{e} = (D^{\prime}/D)\lambda/(2\alpha)$ sur l'écran.

**Commentaire du correcteur.** L'oubli le plus coûteux est le facteur $D^{\prime}/D$ : l'énoncé demande
l'interfrange sur l'écran et fournit $D$ et $D^{\prime}$ précisément pour cela; répondre $\lambda/(2\alpha)$, c'est répondre
à côté. Vérification d'homogénéité utile : $D^{\prime}/D$ est sans dimension, $\lambda/\alpha$ est bien une longueur.

**Q7**

**Stratégie.** Le déplacement de $M_{2}$ ne change pas l'inclinaison des miroirs : il translate simplement
$M_{2}^{\prime}$ par rapport à $M_{1}$, donc décale $\delta$ d'une quantité égale à deux fois le déplacement (aller-retour
dans le bras).
**Rédaction.** En un point donné des miroirs, la différence de marche est la différence des chemins
optiques des deux bras, chacun parcouru en aller-retour : $\delta = \mathcal{L}_{1} - \mathcal{L}_{2}$. Le bras 2 a pour longueur
$d_{2} - x$, donc $\mathcal{L}_{2} = 2(d_{2} - x)$; tout le reste — le bras 1, l'inclinaison $\alpha$ de $M_{1}$ et la position $y$ du
point considéré — est indépendant de $x$. En notant $\delta_{0}$ la valeur de $\delta$ pour $x = 0$ :

$\delta(x) - \delta_{0} = -\bigl[2(d_{2} - x) - 2d_{2}\bigr] = +2x.$

Le facteur 2 est celui de l'aller-retour dans le bras. Ainsi :

$\delta(x) = \delta_{0} + 2x$

$\square$

**Commentaire du correcteur.** La difficulté est uniquement le facteur 2 (aller-retour) et le
signe, imposé ici par la convention de l'énoncé ( $x$ compté positivement vers la gauche, si bien que la
distance à $M_{2}$ vaut $d_{2} -x$). La forme demandée en Q8 confirme le signe $+2x$ : c'est un bon contrôle
a posteriori.

**Q8**

**Stratégie.** Formule de Fresnel pour deux ondes cohérentes de même amplitude, puis report de
$\delta(x)$ trouvé en Q7 et identification terme à terme avec la forme imposée.
**Rédaction.** Deux ondes cohérentes d'éclairements $\mathcal{E}_{1}$ et $\mathcal{E}_{2}$ déphasées de $\Delta\varphi$ donnent, en un
point, l'éclairement
$\mathcal{E} = \mathcal{E}_{1} + \mathcal{E}_{2} + 2 cos(\Delta\varphi), \Delta\varphi = \frac{2\pi\delta}{\lambda}.$
$\sqrt{\mathcal{E}_{1}\mathcal{E}_{2}}$

Ici les deux rayons ont même amplitude, donc $\mathcal{E}_{1} = \mathcal{E}_{2} = \mathcal{E}_{0}$ et

$\mathcal{E} = 2\mathcal{E}_{0} \bigl[1 + cos\bigl(\frac{2\pi\delta(x)}{\lambda}\bigr)\bigr].$

En reportant $\delta(x) = \delta_{0} + 2x$ : $\frac{2\pi\delta(x)}{\lambda} = \frac{4\pi x}{\lambda} + \frac{2\pi\delta_{0}}{\lambda}$, d'où

$\mathcal{E} = 2\mathcal{E}_{0} \bigl[1 + cos\bigl(\frac{4\pi x}{\lambda} + \Psi\bigr)\bigr] = \frac{\mathcal{E}_{max}}{2} \bigl[1 + cos\bigl(\frac{4\pi x}{\lambda} + \Psi\bigr)\bigr],$

$\mathcal{E}_{max} = 4\mathcal{E}_{0}$ et $\Psi = \frac{2\pi\delta_{0}}{\lambda}$

( $\mathcal{E}_{max}$ est bien la valeur de $\mathcal{E}$ lorsque le cosinus vaut $+1$, c'est-à-dire pour une frange brillante). $\square$

**Commentaire du correcteur.** « Établir la formule de Fresnel » est une capacité exigible du
programme de PC : il faut l'écrire dans sa forme générale avant de particulariser, et non sortir
directement $2\mathcal{E}_{0}(1 + cos)$. Piège d'identification : $\mathcal{E}_{max} = 4\mathcal{E}_{0}$ et non $2\mathcal{E}_{0}$ — c'est le doublement
d'amplitude, donc le quadruplement d'éclairement, en interférence constructive.

**Q9**

**Stratégie.** Dériver l'expression de Q8 par rapport à $x$, puis maximiser en $x = 0$ le module
obtenu, vu comme fonction de $\Psi$. $\bigl[ \bigl( \bigr)\bigr]$
**Rédaction.** De $\mathcal{E}(x) = \frac{\mathcal{E}_{max}}{2} 1 + cos \frac{4\pi x}{\lambda} + \Psi$ on tire

$\frac{d\mathcal{E}}{dx} = -\frac{\mathcal{E}_{max}}{2} \cdot \frac{4\pi}{\lambda} sin\bigl(\frac{4\pi x}{\lambda} + \Psi\bigr),$ soit $S = \frac{2\pi \mathcal{E}_{max}}{\lambda} \vert sin\bigl(\frac{4\pi x}{\lambda} + \Psi\bigr)\vert$

Au voisinage de $x = 0$, $S(0) = \frac{2\pi\mathcal{E}_{max}}{\lambda} \vert sin\Psi\vert$, maximale lorsque $\vert sin\Psi\vert = 1$ :

$\Psi = \frac{\pi}{2} + k\pi, k \in \mathbb{Z}, S_{max} = \frac{2\pi \mathcal{E}_{max}}{\lambda}$

Ces valeurs correspondent à $\mathcal{E} = \mathcal{E}_{max}/2$ : on travaille à mi-frange, là où la pente de la sinusoïde est
la plus raide. $\square$

vsealpe **C** ular **o** cd **m** erea **m** $\Psi$ it **e** a **n** all **t** oo **a** rrs **i** s **r** sq **e** uur **d** e **u** ulan **c** eq **o** uf **r** re **r** as **e** nt **c** igo **t** en **e**,b **u** re **r** it**.** llsaDunrettueo,xultàfaluoaùtseuslaitfresée(qnduseiebunixtlietpséh:oemsttoadnxiuoimldleeiss)e);r,ee $\mathcal{E}$ txinageue dllaioenufanmdereilql $\vert$ e $d$ u $\mathcal{E}$' $\pi$ u$//$ n $d2$ e $x+$ s $\vert$ e( $k$ uo $\pi$ lne.

$1 \Psi = \pi/2$ **(photodiode 1)**
$\Psi = 3\pi/2$ **(photodiode 2)**
$xa$
$m$
$\mathcal{E}/ 0.5$
$\mathcal{E}$

$0$
$-0.5 -0.25 0 0.25 0.5$
$x/\lambda$

**Figure 3** – Éclairement en fonction du déplacement du miroir pour les deux points de fonctionnement retenus. En $x = 0$ les deux courbes valent $\mathcal{E}_{max}/2$ (sensibilité maximale) et leurs pentes sont
opposées : c'est ce qui permet la détection différentielle de Q13.

**Q10**

**Stratégie.** Choisir deux valeurs successives de $\Psi$ dans la famille $\pi/2 + k\pi$, puis développer le
cosinus au premier ordre en $x/\lambda$.
**Rédaction.** Deux valeurs successives maximisant la sensibilité sont $\Psi_{1} = \frac{\pi}{2}$ et $\Psi_{2} = \frac{3\pi}{2}$ (elles

diffèrent de $\pi$, donc les deux points de l'écran sont séparés d'une demi-interfrange). Pour $x \ll \lambda$,
l'argument $4\pi x/\lambda \ll 1$ et l'on peut écrire $sinu \simeq u$ :

$cos\bigl(\frac{4\pi x}{\lambda} + \frac{\pi}{2}\bigr) = -sin\bigl(\frac{4\pi x}{\lambda}\bigr) \simeq -\frac{4\pi x}{\lambda}, cos\bigl(\frac{4\pi x}{\lambda} + \frac{3\pi}{2}\bigr) = +sin\bigl(\frac{4\pi x}{\lambda}\bigr) \simeq +\frac{4\pi x}{\lambda}.$

D'où $\mathcal{E}_{1} = \frac{\mathcal{E}_{max}}{2} \bigl(1 - \frac{4\pi x}{\lambda}\bigr), \mathcal{E}_{2} = \frac{\mathcal{E}_{max}}{2} \bigl(1 + \frac{4\pi x}{\lambda}\bigr).$

La condition $x \ll \lambda$ est très largement satisfaite : on verra en Q13 que $x$ se compte en picomètres,
contre $\lambda = 633$ nm, soit $4\pi x/\lambda \sim 2 \cdot 10^{-5}$. $\square$

**Commentaire du correcteur.** Il faut justifier le développement limité par une comparaison
numérique, pas seulement l'invoquer. Piège d'attribution : c'est $\Psi_{1} = \pi/2$ qui donne le signe $-$;
prendre $\Psi_{1} = -\pi/2$ inverserait $\mathcal{E}_{1}$ et $\mathcal{E}_{2}$ et changerait le signe de $U_{opt}$ en Q13.

**Q11**

**Stratégie.** Repérer sur le schéma le chemin de rétroaction, puis appliquer le modèle de l'ALI
idéal en régime linéaire.
**Rédaction.** Sur la figure 4, la résistance $R_{1}$ relie la sortie de l'ALI à son entrée inverseuse : il
y a rétroaction sur la borne $-$, ce qui est l'indice d'un fonctionnement en régime linéaire. Dans ce
régime, l'ALI idéal impose $\epsilon = V_{+} - V_{-} = 0$. Or l'entrée non inverseuse est reliée à la masse, donc
$V_{+} = 0$ et par suite $V_{-} = 0$. La photodiode est branchée entre le nœud d'entrée inverseuse (potentiel
$V_{-} = 0$) et la masse (potentiel $0$) : la tension à ses bornes est nulle, elle est bien **en court-circuit**,
et débite donc $I_{cc} = \beta\mathcal{E}$. $\square$

**Commentaire du correcteur.** Question de cours (capacité PCSI : « identifier la présence
d'une rétroaction sur la borne inverseuse comme un indice de fonctionnement en régime linéaire »).
Il faut bien enchaîner les trois maillons : rétroaction $\Rightarrow$ régime linéaire $\Rightarrow \epsilon = 0 \Rightarrow$ masse virtuelle.
Répondre seulement « $V_{-} = V_{+}$ » sans dire pourquoi ne démontre rien.

**Q12**

**Stratégie.** Loi des nœuds à l'entrée inverseuse, avec des courants d'entrée nuls (ALI idéal).
**Rédaction.** L'ALI idéal n'absorbe aucun courant par ses entrées. Au nœud inverseur, le courant
qui arrive par $R_{1}$ est $\frac{U_{s} - V_{-}}{R_{1}} = \frac{U_{s}}{R_{1}}$ (car $V_{-} = 0$), et le seul courant qui en repart est $I_{cc}$ (vers la

masse, à travers la photodiode). La loi des nœuds donne $\frac{U_{s}}{R_{1}} = I_{cc}$, soit

$U_{s} = R_{1}I_{cc} = \beta R_{1}\mathcal{E}$

La tension de sortie est bien proportionnelle à l'éclairement : c'est la fonction du montage « convertisseur courant/tension ». $\square$

**Commentaire du correcteur.** Le signe dépend du sens de la flèche $I_{cc}$ dessinée sur la figure :
ici elle est orientée du nœud vers la masse, ce qui donne $U_{s} > 0$. Il faut le dire, sinon un signe $-$
(celui du montage inverseur usuel) apparaît sans justification et brouille tout le calcul de $U_{opt}$.

**Q13**

**Stratégie.** Reporter $\mathcal{E}_{1}$ et $\mathcal{E}_{2}$ de Q10 dans $U_{s} = \beta R_{1}\mathcal{E}$ : la combinaison différentielle $(U_{2} -$
$U_{1})/(U_{1} + U_{2})$ élimine $\beta$, $R_{1}$ et $\mathcal{E}_{max}$, ce qui est précisément l'intérêt du montage.
**Rédaction.** D'après Q12, $U_{1} = \beta R_{1}\mathcal{E}_{1}$ et $U_{2} = \beta R_{1}\mathcal{E}_{2}$. Avec Q10 :

$U_{2} - U_{1} = \beta R_{1} \frac{\mathcal{E}_{max}}{2} \cdot \frac{8\pi x}{\lambda} = \beta R_{1}\mathcal{E}_{max}\frac{4\pi x}{\lambda}, U_{1} + U_{2} = \beta R_{1}\mathcal{E}_{max}.$

D'où
$U_{opt} = K \frac{U_{2} - U_{1}}{U_{1} + U_{2}} = \frac{4\pi K}{\lambda} x$

La mesure est donc linéaire en $x$ et indépendante de la puissance du laser et du rendement des
photodiodes. Numériquement, le déplacement minimal détectable est

$x_{min} = \frac{\lambda U_{opt,min}}{4\pi K} = \frac{633 \cdot 10^{-9} \times 2 \cdot 10^{-4}}{4\pi \times 10} = \frac{1,27 \cdot 10^{-10}}{1,26 \cdot 10^{2}} m$

$x_{min} \simeq 1 \cdot 10^{-12} m = 1 pm$

soit environ un centième de diamètre atomique : la résolution réelle sera en pratique fixée par le
bruit (thermique, mécanique, électronique) et non par cette limite de quantification. $\square$

**Commentaire du correcteur.** Le calcul sans calculatrice se mène en écriture scientifique :
$633 \times 2 = 1266 \approx 1,3 \cdot 10^{3}$, puis $1,3 \cdot 10^{-10}/1,26 \cdot 10^{2} \approx 1 \cdot 10^{-12}$. L'énoncé impose un chiffre
significatif : écrire $1,0\cdot10^{-12}$ ou $1,007$ pm serait hors consigne. Contrôle de vraisemblance obligatoire :
un déplacement picométrique, mille fois plus petit qu'un atome, doit surprendre et être commenté.

**I.2 — Réponse mécanique du cantilever**

**Q14**

**Stratégie.** Rattacher chaque terme du modèle à un phénomène physique concret du dispositif
de la figure 1.
**Rédaction.** $F\vec_{r} = -kx\vec{u}_{x}$ traduit l' **élasticité du cantilever** $L_{2}$ : la lame, déformée en flexion
par le déplacement du porte-plan, exerce sur celui-ci une force de rappel vers sa position d'équilibre;
pour de petites déformations, la réponse élastique est linéaire (loi de Hooke), d'où la constante de
raideur $k$.
$f\vec_{v} = -\mu\vec{v}$ traduit la **dissipation visqueuse** : frottement de l'air (et du fluide) sur le plan et
le porte-plan en mouvement, auquel s'ajoute le frottement interne (viscoélasticité) du matériau du
cantilever. Pour un mouvement lent — écoulement à petit nombre de Reynolds autour de l'objet —
cette force est proportionnelle et opposée à la vitesse. $\square$

**Commentaire du correcteur.** Question qualitative de deux lignes, à ne pas transformer en
dissertation. Il faut nommer les deux origines (élasticité de la lame, frottement fluide) et non paraphraser les formules (« $F\vec_{r}$ est une force de rappel » n'est pas une origine physique).

**Q15**

**Stratégie.** Écriture standard des signaux complexes associés à des grandeurs sinusoïdales de
même pulsation.
**Rédaction.** On pose

$F(t) = F_{1} e^{j\omega t}$ avec $F_{1} = F_{1}e^{j\psi}, x(t) = x_{1} e^{j\omega t}$ avec $x_{1} = x_{1}e^{j\varphi},$

de sorte que $F(t) = Re\bigl[F(t)\bigr] = F_{1} cos(\omega t + \psi)$ et $x(t) = Re\bigl[x(t)\bigr] = x_{1} cos(\omega t + \varphi)$. $\square$

**Commentaire du correcteur.** Il faut distinguer le signal complex $e_{\frac{F}{de}}(t)$ (dépendant du temps)
de l'amplitude complexe $F_{1}$ (constante), les deux étant explicitement mandés. Rappeler que la
grandeur physique est la partie réelle évite l'erreur, courante en fin de problème, d'oublier ce passage
au réel.

**Q16**

**Stratégie.** PFD appliqué au solide « plan + porte-plan » dans le référentiel du bâti, supposé
galiléen; passage en complexes; mise sous forme canonique du second ordre.
**Rédaction.** Le système est le solide de masse $m$ en translation selon $\vec{u}_{x}$, dans le référentiel du
bâti fixe supposé galiléen. Il subit la force de rappel $-kx\vec{u}_{x}$, la force visqueuse $-\mu x\dot \vec{u}_{x}$ et la force
$F\vec = F(t)\vec{u}_{x}$ ; le poids et la réaction normale se compensent selon $\vec{u}_{x}$ puisque le mouvement est
horizontal. Le PFD projeté sur $\vec{u}_{x}$ donne

$mx\ddot = -kx - \mu x\dot + F(t).$

En régime sinusoïdal forcé établi, avec les notations de Q15 ( $d/dt \rightarrow j\omega$) :

$\bigl(-m\omega^{2} + j\mu\omega + k\bigr)x_{1} = F_{1},$ d'où $H_{m} = k\frac{x_{1}}{F_{1}} = \frac{k}{k - m\omega^{2} + j\mu\omega} = 1 .$
$1 + \frac{j\mu\omega}{k} - \frac{m\omega^{2}}{k}$

L'identification avec la forme imposée donne
$\sqrt{km}\surd$
$\omega_{0} = \frac{k}{m} , Q = \frac{k}{\mu\omega_{0}} = = \frac{m\omega_{0}}{\mu}$
$\mu$

Significations physiques. $\omega_{0}$ est la pulsation propre de l'oscillateur non amorti « masse $m$ + ressort
équivalent $k$ » : c'est la pulsation des oscillations libres en l'absence de dissipation. $Q$ est le facteur
de qualité : il mesure la faiblesse de l'amortissement ( $Q = 2\pi\times$ énergie stockée / énergie dissipée par
période), fixe l'acuité de la résonance (largeur relative $\Delta\omega/\omega_{0} = 1/Q$) et le nombre d'oscillations du
régime transitoire. $\square$
$\sqrt{km} -_{1}$
**Commentaire du correcteur.** Vérifier les dimensions de $Q$ : s'exp $\surd$ ri en $kg \cdot s$ , comme
$\frac{me}{km}$
$\mu$ — $Q$ est bien sans dimension. L'erreur la plus fréquente est $Q = \mu/$ , l'inverse du bon
résultat, qui conduirait ensuite à lire un facteur de qualité de $10^{-2}$ sur la figure 6. La question
demande explicitement la signification physique des deux grandeurs : l'omettre, c'est ne pas répondre
à l'intégralité de la question.

**Q17**

**Stratégie.** Module d'un quotient de complexes, en normalisant la pulsation.
**Rédaction.** Avec $\xi = \omega/\omega_{0}$, $H_{m} = \frac{1}{2}$, donc
$1 - \xi + \frac{j\xi}{Q}$

$\vert H_{m}\vert = \surd_{\frac{1}{2}}$
$(1 - \xi^{2}) + \frac{\xi^{2}}{Q^{2}}$

O $\vert H$ n v $\vert$ é $\sim$ rifi $1$ e$/\xi$ l $e_{2}$ sqcuoamnpdo $\xi$ rt $\rightarrow$ em $\infty$ ent(sl'liinmeirtteies :l$'_{\frac{H}{em}}\vert m$ po $\vert$ r $\rightarrow$ te) $1$. quand $\xi \rightarrow 0$ (réponse quasi statique $F_{1} = kx_{1}$) e $\square$ t

$m$
**Commentaire du correcteur.** Question de calcul immédiate; le seul écueil est d'oublier d'élever $\xi/Q$ au carré. Les deux comportements asymptotiques sont à donner : ils serviront directement
à lire la figure 6 (plateau à $1$ à basse fréquence, décroissance en $f^{-2}$).

**Q18**

**Stratégie.** Chercher le minimum du dénominateur en posant $u = \xi^{2}$, ce qui rend l'étude polynomiale du second degré, donc élémentaire.
**Rédaction.** $\vert H_{m}\vert$ est maximal lorsque $D(u) = (1 - u)^{2} + \frac{u}{Q^{2}}$ est minimal, avec $u = \xi^{2} \geqslant 0$. On

a
$D^{\prime}(u) = -2(1 - u) + \frac{1}{Q^{2}}, D^{\prime\prime}(u) = 2 > 0.$

$D^{\prime}$ s'annule pour $u_{r} = 1- \frac{1}{2Q^{2}}$, qui est bien un minimum ( $D^{\prime\prime} > 0$). Ce minimum n'est atteint pour

une pulsation réelle non nulle que si $u_{r} > 0$, c'est-à-dire

$1 \surd$
$Q > \sqrt{2}$ (condition de résonance)$, \omega_{r} = \omega_{0} 1 - \frac{1}{2Q^{2}}$

$\sqrt{2} +$
(si $Q \leqslant 1/$ , $D$ est croissante sur $\mathbb{R}$ et $\vert H_{m}\vert$ décroît monotonement : pas de résonance).
Enfin $\omega_{r} \simeq \omega_{0}$ dès que $\frac{1}{2Q^{2}} \ll 1$, soit

$Q \gg \sqrt{2}1$ , en pratique $Q \gtrsim 5 \bigl($ alors $\frac{\omega_{0} - \omega_{r}}{\omega_{0}} \simeq \frac{1}{4Q^{2}} \leqslant 1\%\bigr).$

$\square$

**Commentaire du correcteur.** Le changement de variable $u = \xi^{2}$ évite une dérivation lourde et
rend la discussion rigoureuse; sans lui, beaucoup de copies « voient » le résultat sans le démontrer. Il
faut aussi vérifier que le point critique est bien un minimum d $\surd D$ et qu'il est atteignable ( $u_{r} > 0$) :
$\frac{e}{2}$
c'est là, et nulle part ailleurs, que naît la condition $Q > 1/$ . Ne pas confondre cette condition
avec $Q > 1/2$ (limite du régime pseudo-périodique, qui concerne le régime libre, pas la résonance en
amplitude).

**Q19**

**Stratégie.** La figure 6 est tracée en échelle logarithmique : le plateau basse fréquence et le
sommet du pic se lisent directement. On exploite les deux résultats de Q17 et Q18 : le plateau vaut
$1$, le sommet vaut $\simeq Q$ pour $Q \gg 1$.
**Rédaction.** Position du pic. Le maximum se situe à $f_{r} \simeq 35$ Hz. Le pic étant extrêmement aigu,
on est dans le cas $Q \gg 1$ et donc $\omega_{r} \simeq \omega_{0}$ (Q18) :

$\omega_{0} \simeq 2\pi f_{r} = 2\pi \times 35 \simeq 2,2 \cdot 10^{2} rad \cdot s^{-1} =\Rightarrow \omega_{0} \simeq 2 \cdot 10^{2} rad \cdot s^{-1}$

Facteur de qualité. En $\xi = \xi_{r}$, l'expression de Q17 donne

$\vert H_{m}\vert_{max} = \sqrt{\surd}_{\frac{1}{\bigl( \bigr)}}= \frac{Q}{1 -} \simeq Q (Q \gg 1).$
$\frac{1}{4Q^{4}} + \frac{1}{Q^{2}} 1 - \frac{1}{2Q^{2}} \frac{1}{4Q^{2}}$

bOirenle $1$ so(cmomnfeotrmdue àpiQc 1a7tt,ecient $q_{\frac{H}{ui}}\vert v_{m}$ a $\vert$ li $\simeq$ de $1$ l $0$ a $0$ lesuctrulrae)fi:gure 6, tandis que le plateau basse fréquence vaut

$Q \simeq 1 \cdot 10^{2}$

$\square$

$10^{2}$
$f_{0} \simeq 35$ Hz, $\vert H\vert_{max} \simeq Q \simeq 100$

$\vert_{m} 10^{1}$

$\vert H 0$ plateau $\vert H\vert = 1 \vert H\vert(40Hz) \simeq 3$

$10$

$10^{-1}$
$0 10 20 30 40 50 60 70 80 90 100$
$f$ (Hz)

**Figure 4** – Modèle du second ordre ajusté sur les lectures de la figure 6 de l'énoncé ( $f_{0} = 35$ Hz,
$Q = 100$) : plateau à $1$ en basse fréquence, sommet à $\simeq Q$, décroissance en $f^{-2}$ au-delà. Le point
marqué est la lecture utilisée en Q21.

**Commentaire du correcteur.** Sur un graphe en échelle logarithmique, la lecture du sommet
est licite et directe; en revanche, vouloir mesurer $Q$ par la largeur à mi-hauteur est ici illusoire, car
cette largeur vaut $f_{0}/Q \simeq 0,35$ Hz, très inférieure à la résolution du tracé. Le contrôle de cohérence à
ne pas sauter : le plateau doit valoir $1$, sinon la fonction de transfert n'est pas celle de Q16. Attention
enfin à ne pas confondre $\omega_{0}$ et $f_{0}$ : le facteur $2\pi$ est l'erreur la plus coûteuse de la question.

**Q20**

**Stratégie.** Le graphe de la figure 7 est une droite : il faut d'abord écrire la relation affine que le
modèle prévoit entre $1/\omega_{0}^{2}$ et $m_{a}$, puis identifier pente et ordonnée à l'origine.
**Rédaction.** Avec la masse lestée, $\omega_{0}^{2} = \frac{k}{m + m_{a}}$, soit

$\frac{1}{\omega^{2}} = \frac{m}{k} + \frac{1}{k} m_{a}.$

$0$
C'est bien une droite en fonction de $m_{a}$, de pente $1/k$ et d'ordonnée à l'origine $m/k$.
Pente. La droite tracée passe par $(0; 19,2 \cdot 10^{-6} s^{2})$ et $(4,0 \cdot 10^{-3} kg; 20,6 \cdot 10^{-6} s^{2})$ :

$\frac{1}{k} = \frac{(20,6 - 19,2) \cdot 10^{-6}}{4,0 \cdot 10^{-3}} = \frac{1,4 \cdot 10^{-6}}{4,0 \cdot 10^{-3}} = 3,5 \cdot 10^{-4} s^{2} \cdot kg^{-1}$

$k \simeq 3 \cdot 10^{3} N \cdot m^{-1}$

Autre grandeur accessible. L'ordonnée à l'origine donne la **masse** $m$ **du système plan +**
**porte-plan** :

$m = k \times 19,2 \cdot 10^{-6} \simeq 2,9 \cdot 10^{3} \times 1,92 \cdot 10^{-5} =\Rightarrow m \simeq 6 \cdot 10^{-2} kg$

Contrôle de cohérence : cette ordonnée à l'origine correspond à $f_{0} = \frac{1}{19,2 \cdot 10^{-6}} \simeq 36$ Hz, en
$2\pi\surd$
accord avec la position du pic lue sur la figure 6. $\square$

points de la figure 7
$20,4\cdot10-6 1/\omega_{0}^{2} = m/k + ma/k$

$2$)
$2s$ ( $20,0\cdot10^{-6}$
$0$
$\omega$
$/ -_{6}$
$1 19,6\cdot10$

$19,2\cdot10^{-6}$

$0 1\cdot10^{-3} 2\cdot10^{-3} 3\cdot10^{-3} 4\cdot10^{-3}$
$m_{a}$ (kg)

**Figure 5** – Méthode de Cleveland : le report de $1/\omega_{0}^{2}$ en fonction de la masse ajoutée linéarise le
problème. La pente donne $1/k$ ( $k \simeq 3\cdot10^{3}$ N $\cdot m^{-1}$), l'ordonnée à l'origine donne $m/k$ ( $m \simeq 6\cdot10^{-2}$ kg).

**Commentaire du correcteur.** L'intérêt de la méthode de Cleveland est précisément de linéariser : il faut écrire $1/\omega_{0}^{2}$ en fonction de $m_{a}$ avant de toucher au graphe, sinon la lecture n'a pas de
sens. Deux pièges numériques : l'axe des ordonnées ne part pas de zéro (l'ordonnée à l'origine ne se
lit donc pas « en bas à gauche », mais bien en $m_{a} = 0$), et les deux axes portent des puissances de
dix ( $10^{-6}$ et $10^{-3}$) qu'il faut manipuler ensemble. La seconde partie de la question — « quelle autre
grandeur » — est souvent oubliée alors qu'elle vaut autant que la première.

**Q21**

**Stratégie.** La relation $= kx_{1}/_{\frac{H}{on}^{m}}$ n'est pas la relation statique $F_{1} = kx_{1}$ : à $40$ Hz on est
proche de la résonance et l$'^{\frac{F_{1}}{am}}$ plificati dynamique $\vert H_{m}\vert$ doit être lue sur la figure 6.

**Rédaction.** En module, $F_{1} = \frac{kx_{1}}{\vert H_{m}\vert(\omega)}$, donc

$k = \frac{F_{1} \vert H_{m}\vert(40 Hz)}{x_{1}}.$

L $2$ a $\cdot 1$ fi $0g_{-}u_{6}$ reN6etd $x$ onn $=$ e $2\vert_{\frac{H}{n}^{m}}$ m $\vert=\simeq2 3\cdot 1$ à $0_{-}f_{9} =$ m : $40$ Hz (juste au-dessus de la résonance). Avec $F_{1} = 2 \mu N =$
$1$
$k = \frac{2 \cdot 10^{-6} \times 3}{2 \cdot 10^{-9}} =\Rightarrow k \simeq 3 \cdot 10^{3} N \cdot m^{-1}$

Commentaire demandé. Cette valeur coïncide avec celle obtenue par la méthode de Cleveland
en Q20 : la constante de raideur implémentée dans l'appareil est bien celle qui a été mesurée indépendamment, ce qui valide la cohérence de la chaîne de mesure. Noter au passage qu'ignorer
stl'roaaumist-péeelsifitcicomamtéimodne'uqdnuyfanasacimtestiuqaruti3equ:(ceà'.e $4$ s $0$ t-Hà-zd,irsei pproèsserde $\vert^{\frac{H}{f_{0}}^{m}}=\vert =351$ Hetz, $F$ l $a^{1}$ r $=$ ép $k$ o $xn^{1}$ s)eddounncaenratiiltev $k$ e $\simeq$ r n $1$ e $\cdot$ p $1$ e $0u^{3}$ t $N$ pa $\cdot$ s $mê^{-}$ tr $\square^{1}$ e,

**Commentaire du correcteur.** C'est la question qui exige le plus de recul de toute la partie I : il
fdaeuttrcaovmaipl.reDnedurxe qerureeul'rasppguareetitlenintv:erusteilliasefronlactrieolnatdioentrsatnastfieqrute, e(tfadcotneucra3lledr'léicraer $\vert$ t $H$)$,_{m}$ o $\vert$ uàlilraefr $\vert$ éque $\vert$ nacue
$5 \frac{H}{en}^{m}$
sommet du pic ( $\simeq 100$, soit $k \simeq 10$ , valeur absurde au regard de Q20). Le mot « Comm ter »
appelle explicitement la comparaison avec Q20 : la donner est indispensable.

## Partie II — Mesure du déplacement relatif entre la sphère et le plan

**II.1 — Fonctionnement du capteur capacitif**

**Q22**

**Stratégie.** Comparer les deux longueurs du problème pour justifier l'approximation, puis mener
l'analyse des symétries (pour la direction) et des invariances (pour les variables) de la distribution
de charges idéalisée.
**Rédaction.** Approximation des armatures infinies. La distance entre armatures est $\ell \simeq 50 \mu m =$
$5 \cdot 10^{-5}$ m, à comparer au rayon $R = 3$ cm $= 3 \cdot 10^{-2}$ m :

$\frac{\ell}{R} \simeq \frac{5 \cdot 10^{-5}}{3 \cdot 10^{-2}} \simeq 2 \cdot 10^{-3} \ll 1.$

Les effets de bord ne concernent qu'une couronne d'épaisseur de l'ordre de $\ell$ au voisinage du bord,
soit une fraction $\sim 2\ell/R \sim 10^{-3}$ de la surface : partout ailleurs, un point situé entre les armatures
« voit » celles-ci comme des plans infinis.
Direction. Soit $M$ un point entre les armatures, de coordonnées $(r,\theta,x)$. Le plan $\mathcal{P}_{1} = (M,\vec{u}_{r},\vec{u}_{x})$
et le plan $\mathcal{P}_{2} = (M,\vec{u}_{\theta},\vec{u}_{x})$ sont tous deux des plans de symétrie de la distribution de charges
(deux plans uniformément chargés, invariants par toute symétrie plane d'axe orthogonal à eux).
L $E\vec$ e $(M$ ch$)$ am $\in$ p $\mathcal{P}$ él $\cap$ ec $\mathcal{P}$ tro $=$ sta $\bigl($ t $M$ iqu$,\vec{u}$ e a $\bigr)$ p:partient à tout plan de symétrie passant par le point considéré, donc
$1 2 x$
$E\vec(M) = E(r,\theta,x)\vec{u}_{x}.$

Invariances. La distribution (deux plans infinis uniformément chargés) est invariante par toute
translation parallèle aux armatures et par toute rotation autour de $(Ox)$. Le champ possède les
mêmes invariances : il ne dépend ni de $r$, ni de $\theta$.

$E\vec = E(x)\vec{u}_{x} :$ le champ est porté par $\vec{u}_{x}$ et ne dépend que de $x.$

$\square$

**Commentaire du correcteur.** Le programme limite explicitement les calculs de champ « aux
situations de haute symétrie » : la rédaction des symétries et invariances est donc attendue comme
telle, avec les deux plans nommés. Confusion classique : invoquer un plan d'antisymétrie (ici il n'y
en a pas d'utile, les deux armatures portant des charges opposées mais placées en des positions
différentes), ou conclure « $E\vec$ ne dépend que de $x$ » à partir des seules symétries planes, alors que ce
sont les invariances qui le disent.

**Q23**

**Stratégie.** Entre les armatures il n'y a pas de charge : l'équation de Maxwell-Gauss se réduit à
$div E\vec = 0$, ce qui, sur un champ ne dépendant que de $x$, impose l'uniformité.

**Rédaction.** Entre les armatures, le milieu est vide de charges : $\rho = 0$. L'équation de Maxwell-
Gauss s'écrit
$div E\vec = \frac{\rho}{\epsilon_{0}} = 0.$

Avec $E\vec = E(x)\vec{u}_{x}$, la formule de la divergence en coordonnées cylindriques (formulaire de l'énoncé,
avec $b_{r} = b_{\theta} = 0$ et $b_{x} = E(x)$) donne

$div E\vec = \frac{\partial E}{\partial x} = 0 =\Rightarrow E = cste.$

$E\vec = E \vec{u}_{x}$ est uniforme entre les armatures.

$\square$

**Commentaire du correcteur.** Il faut dire que $\rho = 0$ entre les armatures : les charges sont
surfaciques, portées par les conducteurs, et n'appartiennent pas au domaine d'étude. Sans cette
précision, l'annulation de la divergence n'est pas justifiée.

**Q24**

**Stratégie.** L'« autre équation de Maxwell » est Maxwell-Faraday; en régime électrostatique
elle donne $r\vec otE\vec = \vec0$, condition d'existence d'un potentiel. Il reste à intégrer sur l'épaisseur du
condensateur.
**Rédaction.** L'équation de Maxwell-Faraday s'écrit $r\vec otE\vec = -\frac{\partial B\vec}{\partial t}$ ; en électrostatique (cadre

admis par l'énoncé), le second membre est nul : $r\vec otE\vec = \vec0$. Un champ de rotationnel nul dérive d'un
potentiel scalaire : il existe $V$ tel que
$E\vec = -gr\vec adV$

(le signe est conventionnel : les lignes de champ vont vers les potentiels décroissants).
Projection sur $\vec{u}_{x}$ : $E = -\frac{dV}{dx}$, avec $E$ uniforme (Q23), donc $V (x) = -Ex+cste$. L'armature de

centre $O$ est en $x = 0$ (potentiel $V_{O}$) et celle de centre $A$ en $x = \ell$ (potentiel $V_{A}$), d'où

$V_{A} - V_{O} = -E\ell =\Rightarrow E = \frac{V_{O} - V_{A}}{\ell} = \frac{U}{\ell},$

$E\vec = \frac{U}{\ell} \vec{u}_{x}$

Le champ est donc dirigé de l'armature positive ( $O$, chargée $+Q$, à potentiel plus élevé) vers l'armature négative ( $A$), conformément à l'orientation de $\vec{u}_{x}$ sur la figure 8. $\square$

$\vec{u}_{x}$

$R$ (rayon) $E\vec = \frac{U}{\ell}\vec{u}_{x}$

$\frac{, V_{O} A : -}{\ell}$
$O$ : $+Q Q$, $V_{A}$

**Figure 6** – Condensateur plan idéalisé : dans l'approximation des armatures infiniment étendues
( $\ell \ll R$), le champ est uniforme, porté par $\vec{u}_{x}$, et vaut $U/\ell$ en norme.

**Commentaire du correcteur.** La question demande d'énoncer en la justifiant la relation entre
$V$ et $E\vec$ : il faut donc partir de Maxwell-Faraday et non asséner $E\vec = -gr\vec adV$ comme un dogme.
Piège de signe : avec $x$ orienté de $O$ vers $A$ (figure 8) et $U = V_{O}-V_{A}$, on obtient bien $E\vec = +(U/\ell)\vec{u}_{x}$ ;
inverser l'orientation donnerait un signe $-$ et fausserait la suite.

**Q25**

**Stratégie.** Le champ étant uniforme, l'intégration de la densité volumique d'énergie se réduit à
un produit par le volume.

**Rédaction.** Le champ est uniforme dans le volume compris entre les armatures, cylindre de
rayon $R$ et de hauteur $\ell$, de volume $\pi R^{2}\ell$. Comme $u_{e}$ est uniforme,

$E_{e} = \int\int\int u_{e} d\tau = \frac{\epsilon_{0}E}{2}^{2} \times \pi R^{2}\ell = \frac{\epsilon_{0}}{2} \bigl(\frac{U}{\ell}\bigr)^{2} \pi R^{2}\ell,$

$2 2$
$E_{e} = \frac{\epsilon_{0} \pi R U}{2\ell}$

$\square$

**Commentaire du correcteur.** Le seul risque est de se tromper de volume (ne pas oublier le
facteur $\ell$, qui se simplifiera partiellement avec le $1/\ell^{2}$ du champ) ou d'oublier que $u_{e}$ est uniforme
et de vouloir intégrer. Contrôle : $E_{e}$ doit être inversement proportionnelle à $\ell$ à $U$ fixé, ce qui est
cohérent avec $C \propto 1/\ell$ (Q26).

**Q26**

**Stratégie.** Identification directe entre l'expression générale de l'énergie d'un condensateur et le
résultat de Q25.
**Rédaction.** L'énergie électrostatique stockée dans un condensateur de capacité $C$ sous la tension
$U$ vaut (résultat de cours, admis ici)
$E_{e} = \frac{1}{2} C U^{2}.$

L'identification avec Q25, valable pour toute valeur de $U$, donne

$2 2 2 2$
$\frac{1}{2}CU = \frac{\epsilon_{0}\pi R U}{2\ell} =\Rightarrow C = \frac{\epsilon_{0} \pi R}{\ell} = \frac{\epsilon_{0}S}{\ell}$

avec $S = \pi R^{2}$ la surface d'une armature : on retrouve la capacité du condensateur plan. Ordre de
grandeur : $C = \pi \times 9 \cdot 10^{-12} \times 9 \cdot 10^{-4}/5 \cdot 10^{-5} \simeq 5 \cdot 10^{-10}$ F, $\surd$ soit environ $500$ pF. Contrôle de
cohérence anticipé : avec $L = 2 \mu$ H, cela donnerait $f_{LC} = 1/(2\pi LC) \simeq 5$ MHz, du bon ordre de
grandeur au regard des « $10$ MHz » annoncés en Q29. $\square$

**Commentaire du correcteur.** L'énoncé demande le résultat « sans démonstration » : il ne faut
pas perdre de temps à le redémontrer, mais l'identification doit être justifiée par le fait qu'elle vaut
pour tout $U$. Ce cheminement — énergie puis capacité — est exactement celui que le programme de
PC prescrit (« déterminer l'expression de la densité volumique d'énergie électrostatique dans le cas
du condensateur plan à partir de celle de l'énergie du condensateur »), ici parcouru en sens inverse.

**Q27**

**Stratégie.** Circuit $LC$ à une maille : loi des mailles, relations courant-tension de $C$ et de $L$,
élimination du courant.
**Rédaction.** Le condensateur et la bobine forment une maille unique; on oriente le courant $i$
dans la maille et on adopte la convention récepteur pour les deux dipôles, de sorte que la loi des
$2$
mailles s'écrit $u_{c} + u_{L} = 0$. Avec $i = C \frac{du_{c}}{dt}$ et $u_{L} = L\frac{di}{dt} = LC \frac{d u_{c}}{dt^{2}}$ :

$2 2$
$LC \frac{d u_{c}}{dt^{2}} + u_{c} = 0$ soit $\frac{d u_{c}}{dt^{2}} + \frac{1}{LC} u_{c} = 0$

C'est l'équation d'un oscillateur harmonique de pulsation propre $\omega_{LC} = \surd_{\frac{1}{LC}}$, donc

$f_{LC} = \frac{1}{2\pi}\sqrt{LC}$

$\square$

**Commentaire du correcteur.** Circuit idéal, sans résistance : les oscillations sont entretenues
indéfiniment, ce qui est une idéalisation — c'est justement pour cela que la fréquence est mesurable
avec une grande précision. Erreur de convention fréquente : écrire $u_{c} = u_{L}$ (au lieu de $u_{c} + u_{L} = 0$)
conduit à $u\ddot_{c} = +u_{c}/LC$ et à des solutions exponentielles, résultat manifestement absurde qu'il faut
savoir rejeter.

**Q28**

**Stratégie.** Injecter $C(\ell)$ de Q26 dans $f_{LC}$ de Q27 et inverser la relation.
**Rédaction.** D'après Q26 et Q27,

$f_{LC}^{2} = \frac{1}{4\pi^{2}LC} = \frac{\ell}{4\pi^{2}L\epsilon_{0}\pi R^{2}} = \frac{\ell}{4\pi^{3}\epsilon_{0}R^{2}L},$

d'où, en inversant,
$\ell = 4\pi^{3}\epsilon_{0}R^{2}Lf_{LC}^{2}$

La mesure de la seule fréquence $f_{LC}$ donne donc accès à $\ell$, tous les autres facteurs étant des constantes
connues du montage. $\square$

**Commentaire du correcteur.** Question de pur report; le seul risque est de perdre un $\pi$ en
écrivant $4\pi^{2} \times \pi R^{2}$. Contrôle d'homogénéité rapide : $\epsilon_{0}R^{2}/\ell$ est une capacité (à $\pi$ près), $LC$ est un
temps au carré, donc $\epsilon_{0}R^{2}Lf^{2}/\ell$ est sans dimension — la relation est homogène.

**Q29**

**Stratégie.** Différentier la relation de Q28, puis appliquer numériquement en respectant la
consigne du chiffre significatif unique.
**Rédaction.** En différentiant $\ell = 4\pi^{3}\epsilon_{0}R^{2}Lf_{LC}^{2}$ à $\epsilon_{0}$, $R$ et $L$ fixés :

$d\ell = 8\pi^{3}\epsilon_{0}R^{2}Lf_{LC} df$

(de façon équivalente, $\frac{d\ell}{\ell} = 2\frac{df}{f_{LC}}$ : la sensibilité relative est doublée par l'exposant 2).

Application numérique. $8\pi^{3} \simeq 8 \times 31 = 2,5 \cdot 10^{2}$ ; $\epsilon_{0} = 9 \cdot 10^{-12}$ F $\cdot m^{-1}$ ; $R^{2} = 9 \cdot 10^{-4} m^{2}$ ;
$L = 2 \cdot 10^{-6}$ H; $f_{LC} = 10^{7}$ Hz; $df = 0,2$ Hz. Alors

$d\ell = 2,5 \cdot 10^{2} \times 9 \cdot 10^{-12} \times 9 \cdot 10^{-4} \times 2 \cdot 10^{-6} \times 10^{7} \times 0,2.$

En regroupant : $2,5\times9\times9\times2\times0,2 = 81$ et $10^{2-12-4-6+7} = 10^{-13}$, d'où $d\ell = 81\cdot10^{-13} \simeq 8\cdot10^{-12}$ m.

$d\ell_{min} \simeq 8 \cdot 10^{-12} m \simeq 8 pm$

Le capteur capacitif atteint donc, comme le capteur interférométrique de Q13, une résolution picométrique, très inférieure à la taille d'un atome : c'est le bruit, et non cette limite de principe, qui
fixera la résolution effective. $\square$

**Commentaire du correcteur.** L'énoncé donne $\epsilon_{0} = 9\cdot10^{-12}$ (et non $8,85\cdot10^{-12}$) précisément
pour rendre le calcul faisable de tête : il faut l'utiliser tel quel. Piège de lecture : « des variations
de fréquence de $0,2$ Hz » alors que $f_{LC}$ vaut $10$ MHz, soit $df/f = 2 \cdot 10^{-8}$ — la performance du
montage tient tout entière dans cette stabilité relative, qu'il est bon de souligner.

**II.2 — Perturbation liée à l'écoulement de l'air entre les armatures**

**Q30**

**Stratégie.** Bilan de masse sur une tranche fixe, entre $t$ et $t + dt$ : variation $=$ ce qui entre $-$ ce
qui sort.
**Rédaction.** On se place en géométrie unidimensionnelle cartésienne : $\rho = \rho(x,t)$ et $\vec{v} =$
$v_{x}(x,t)\vec{u}_{x}$. On considère le système ouvert et fixe constitué de la tranche comprise entre les abscisses
$x$ et $x + dx$, de section $S$.
Sa masse à l'instant $t$ vaut $dm(t) = \rho(x,t)S dx$. Pendant $dt$, elle reçoit par la face d'abscisse $x$
la masse $\rho(x,t)v_{x}(x,t)S dt$ et perd par la face $x + dx$ la masse $\rho(x + dx,t)v_{x}(x + dx,t)S dt$. Le
bilan s'écrit

$\frac{\partial\rho}{\partial t}(x,t)S dxdt = \Bigl[\rho v_{x}(x,t) - \rho v_{x}(x + dx,t)\Bigr]S dt = -\frac{\partial(\rho v_{x})}{\partial x} S dxdt.$

En simplifiant par $S dxdt /= 0$ :
$\frac{\partial\rho}{\partial t} + \frac{\partial(\rho v_{x})}{\partial x} = 0$

dont la généralisation admise est $\frac{\partial\rho}{\partial t} + div(\rho\vec{v}) = 0$. $\square$

**Commentaire du correcteur.** Le programme demande d'établir cette équation « dans le seul
cas d'un problème unidimensionnel en géométrie cartésienne » : la démonstration est donc exigible,
et il faut préciser que le système choisi est fixe et ouvert, sans quoi le bilan n'a pas de sens. Ne pas
oublier que le flux fait intervenir $\rho v_{x}$, et non $v_{x}$ seul : c'est un débit massique.

**Q31**

**Stratégie.** Utiliser l'identité $div(a\vec b) = adiv\vec b +\vec b \cdot gr\vec ada$ fournie par le formulaire pour faire
apparaître la dérivée particulaire.
**Rédaction.** La dérivée particulaire de la masse volumique est

$\frac{D\rho}{Dt} = \frac{\partial\rho}{\partial t} + \Bigl(\vec{v} \cdot gr\vec ad\Bigr)\rho = \frac{\partial\rho}{\partial t} + \vec{v} \cdot gr\vec ad\rho$

c'est-à-dire le taux de variation de $\rho$ pour la particule de fluide qu'on suit dans son mouvement.
Avec l'identité du formulaire appliquée à $a = \rho$, $\vec b = \vec{v}$ : $div(\rho\vec{v}) = \rho div\vec{v} + \vec{v} \cdot gr\vec ad\rho$, l'équation
de conservation de la masse devient

$\frac{\partial\rho}{\partial t} + \vec{v} \cdot gr\vec ad\rho + \rho div\vec{v} = 0$ soit $\frac{D\rho}{Dt} + \rho div\vec{v} = 0.$

Un écoulement est incompressible lorsque la masse volumique d'une particule de fluide ne varie pas
au cours de son mouvement, c'est-à-dire $\frac{D\rho}{Dt} = 0$. Comme $\rho /= 0$, cela équivaut à

$div\vec{v} = 0$

$\square$

**Commentaire du correcteur.** Il faut absolument distinguer « incompressible » ( $D\rho/Dt = 0$,
la particule garde son volume) de « homogène » ( $gr\vec ad\rho = \vec0$) et de « stationnaire » ( $\partial\rho/\partial t = 0$) : ce
sont trois hypothèses indépendantes, et seule la première est en jeu ici. L'équivalence avec $div\vec{v} = 0$
exige de mentionner $\rho /= 0$.

**Q32**

**Stratégie.** Théorème de Green-Ostrogradski appliqué à $\vec{v}$ sur le volume délimité par la surface
fermée.
**Rédaction.** Soit $\Sigma$ une surface fermée fixe, orientée vers l'extérieur, délimitant le volume $\mathcal{V}$. Le
débit volumique sortant vaut, par le théorème de Green-Ostrogradski (applicable, $\vec{v}$ étant de classe
$C^{1}$ sur $\mathcal{V}$),
$D_{V} = \int_{\Sigma}\int \vec{v} \cdot dS\vec = \int\int_{\mathcal{V}}\int div\vec{v} d\tau = 0$

puisque $div\vec{v} = 0$ en tout point (Q31).

$D_{V} = \int_{\Sigma}\int \vec{v} \cdot dS\vec = 0$ pour toute surface fermée fixe.

Autrement dit, il entre autant de volume de fluide qu'il en sort : le volume ne peut ni s'accumuler
ni disparaître. $\square$

**Commentaire du correcteur.** Question courte, mais le théorème doit être nommé et la surface
doit être fermée et fixe — c'est cette hypothèse qui sera légèrement malmenée en Q34 (une des faces
bouge), et il faudra alors dire pourquoi c'est licite au premier ordre.

**Q33**

**Stratégie.** Condition d'adhérence (non-glissement) du fluide visqueux sur chaque paroi, écrite
dans le référentiel de l'armature de centre $O$.
**Rédaction.** On travaille dans le référentiel de l'armature de centre $O$, supposé galiléen. L'air,
fluide visqueux, adhère aux parois : sa vitesse à la paroi est celle de la paroi.
$\bullet$ L'armature de centre $O$ occupe le plan $x = 0$ et est immobile dans ce référentiel :

$v_{x}(r,x = 0,t) = 0$

$\bullet$ L'armature de centre $A$ occupe le plan $x = \ell(t)$ et se déplace à la vitesse $\dot{\ell}(t)\vec{u}_{x}$ :

$v_{x}\bigl(r,x = \ell(t),t\bigr) = \dot{\ell}(t)$

$\square$

**Commentaire du correcteur.** Deux confusions à éviter : écrire $v_{x}(r,\ell,t) = 0$ « parce que
le fluide adhère », en oubliant que la paroi elle-même bouge; et confondre $\ell$ (distance instantanée,
variable) avec $\ell_{0}$ (valeur moyenne). C'est bien $\dot{\ell,}$ dérivée de la distance, qui apparaît, et non $\dot{\ell}_{1}$.

**Q34**

**Stratégie.** Appliquer Q32 à la surface fermée entourant le cylindre de rayon $r$ : le flux entrant
par la face mobile doit ressortir latéralement. C'est le mécanisme central du sujet — l'air chassé
s'échappe radialement.
**Rédaction.** On choisit comme surface fermée $\Sigma$ celle qui entoure le cylindre d'axe $(Ox)$, de
rayon $r$ et de hauteur $\ell$ : le disque inférieur $x = 0$, le disque supérieur $x = \ell$, et la surface latérale
de rayon $r$. Comme $\ell_{1} \ll \ell_{0}$, la position des faces varie très peu et on peut appliquer le résultat de
Q32 à une surface fixe de hauteur $\ell \simeq \ell_{0}$ (l'erreur commise est d'ordre $\ell_{1}/\ell_{0}$).
$\bullet$ Disque $x = 0$ (normale sortante $-\vec{u}_{x}$) : $v_{x}(r^{\prime},0,t) = 0$ d'après Q33, flux nul.

$\bullet$ Disque $x = \ell$ (normale sortante $+\vec{u}_{x}$) : $v_{x}(r^{\prime},\ell,t) = \dot{\ell}(t)$ uniforme sur le disque, donc flux
$= \dot{\ell}(t) \times \pi r^{2}$.

$\bullet$ Surface latérale (normale sortante $\vec{u}_{r}$, aire $2\pi r\ell$) : par définition même de $u(r,t)$, valeur moyenne
de $v_{r}$ sur cette surface, le flux vaut $u(r,t) \times 2\pi r\ell$.

Le débit total sortant étant nul :

$2 \dot \dot$
$u(r,t)2\pi r\ell + \dot{\ell}(t)\pi r = 0 =\Rightarrow u(r,t) = -\frac{r\ell(t)}{2\ell} =\Rightarrow u(r,t) \simeq -\frac{r\ell(t)}{2\ell_{0}}$

Le signe est physiquement clair : si les armatures se rapprochent ( $\dot{\ell} < 0$), $u > 0$, l'air est chassé vers
l'extérieur.
Ordre de grandeur de $u(R)$. Avec $\ell(t) = \ell_{0} + \ell_{1} cos(\omega t)$, l'amplitude de $\dot{\ell}$ est $\ell_{1}\omega$. On retient
$\ell_{1} \sim 1 \cdot 10^{-9}$ m (« quelques nanomètres ») et $f \sim 30$ Hz, donc $\omega \sim 2 \cdot 10^{2}$ rad $\cdot s^{-1}$ :

$\vert\dot{\ell\vert} \sim 1 \cdot 10^{-9} \times 2 \cdot 10^{2} \sim 2 \cdot 10^{-7} m \cdot s^{-1}, \vert u(R)\vert \sim \frac{R\vert\ell\vert}{2\ell_{0}}\dot \sim \frac{3 \cdot 10^{-2} \times 2 \cdot 10^{-7}}{2 \times 5 \cdot 10^{-5}} \sim 6 \cdot 10^{-5} m \cdot s^{-1}.$

$-4 -1$
$\frac{\vert u(R)\vert \sim 10 m \cdot s}{étrique R/(2\ell ) \simeq 3 \cdot 10}$

Noter le facteur d'amplification géom $0 2$ : la vitesse radiale au bord est trois
cents fois plus grande que la vitesse des armatures. C'est toute l'origine de la force parasite étudiée
ensuite. $\square$

$\dot{\ell}(t)$
surface de contrôle

armature $A$
$u(r,t)$
$\ell$

armature $O$ (fixe)
$r$ croissant $r$

**Figure 7** – Bilan de débit volumique sur le cylindre de rayon $r$ : le volume $\pi r^{2}\dot{\ell}$ « avalé » par le
déplacement de l'armature $A$ ressort intégralement par la surface latérale, d'où $u = -r\dot{\ell}/(2\ell_{0})$. Le
rapport $r/(2\ell_{0})$ amplifie fortement la vitesse.

**Commentaire du correcteur.** La difficulté est de choisir la bonne surface fermée et d'en
énumérer les trois contributions sans en oublier : le disque du bas donne un flux nul, mais il faut le
dire. Deuxième exigence : justifier qu'on remplace $\ell$ par $\ell_{0}$, grâce à $\ell_{1} \ll \ell_{0}$. Pour l'ordre de grandeur,
l'énoncé demande « une puissance de 10 » : donner $1,8 \cdot 10^{-4}$ serait excessif, mais annoncer $10^{-4}$
sans le calcul intermédiaire ne prouve rien.

**Q35**

**Stratégie.** Le nombre de Reynolds est le rapport du terme convectif au terme diffusif de l'équation de Navier-Stokes; on l'estime par les échelles caractéristiques imposées par l'énoncé.
**Rédaction.** Avec $U \sim u(R) \sim 10^{-4}$ m $\cdot s^{-1}$ comme échelle de vitesse et $\ell_{0}$ comme échelle spatiale :

$\Vert_{\frac{a}{\Vert\eta_{a}\Delta\vec v\Vert}}\rho \Bigl(\vec{v} \cdot gr\vec ad\Bigr)\vec{v}\Vert \sim \frac{\rho_{a} U /\ell_{0}}{\eta_{a} U/\ell^{2}}2 = \frac{\rho_{a} U \ell_{0}}{\eta_{a}} = Re.$

$0$
Numériquement,
$Re \sim \frac{1 \times 10^{-4} \times 5 \cdot 10^{-5}}{2 \cdot 10^{-5}} = \frac{5 \cdot 10^{-9}}{2 \cdot 10^{-5}} \sim 10^{-4}.$

$Re \sim 10^{-4} \ll 1 =\Rightarrow$ le terme convectif $\rho_{a} \Bigl(\vec{v} \cdot gr\vec ad\Bigr)\vec{v}$ est négligeable

devant le terme visqueux : l'écoulement est dominé par la viscosité (régime « rampant »). $\square$

**Commentaire du correcteur.** Le programme demande explicitement d'« évaluer en ordre de
grandeur le rapport du terme convectif sur le terme diffusif et le relier au nombre de Reynolds
dans le cas d'une unique échelle spatiale » : la définition doit être reconstruite et non récitée. Piège
classique : conclure « l'écoulement est laminaire » — vrai, mais ce n'est pas la question; ce qui est
demandé, c'est quel terme de l'équation on supprime. Autre piège : $Re \ll 1$ ne permet en aucun cas
de négliger le terme instationnaire $\rho_{a}\partial\vec{v}/\partial t$, ce que la question suivante examine séparément.

**Q36**

**Stratégie.** Comparer les deux termes en introduisant l'échelle de temps imposée par l'excitation,
$1/\omega$, et l'échelle spatiale $\ell_{0}$.
**Rédaction.** L'écoulement est forcé à la pulsation $\omega$, donc l'échelle de temps est $1/\omega$ ; l'échelle
spatiale transverse est $\ell_{0}$ (c'est sur cette distance que $v_{r}$ passe de $0$ à sa valeur maximale). Alors

$2$
$\Vert\rho_{a}\frac{\partial\vec v}{\partial t}\Vert \sim \rho_{a} U \omega, \Vert\eta_{a}\Delta\vec{v}\Vert \sim \frac{\eta_{a} U}{\ell^{2}},$ d'où $\frac{\Vert\rho_{a} \partial\vec v/\partial t\Vert}{\Vert\eta_{a}\Delta\vec v\Vert} \sim \frac{\rho_{a} \omega \ell_{0}}{\eta_{a}}.$

$0$
Numériquement, avec $\rho_{a} = 1$ kg $\cdot m^{-3}$, $\omega \sim 2 \cdot 10^{2}$ rad $\cdot s^{-1}$, $\ell_{0} = 5 \cdot 10^{-5}$ m et $\eta_{a} = 2 \cdot 10^{-5}$ Pa $\cdot$ s :

$2$
$\frac{1 \times 2 \cdot 10^{2} \times \bigl(5 \cdot 10^{-5}\bigr)}{2 \cdot 10^{-5}} = \frac{2 \cdot 10^{2} \times 2,5 \cdot 10^{-9}}{2 \cdot 10^{-5}} = \frac{5 \cdot 10^{-7}}{2 \cdot 10^{-5}} \sim 2,5 \cdot 10^{-2}.$

$2 -2$
$\frac{\rho_{a} \omega \ell_{0}}{\eta_{a}} \sim 10 \ll 1 =\Rightarrow$ le terme instationnaire $\rho_{a}\frac{\partial\vec v}{\partial t}$ est négligeable

Compte tenu de Q35, l'équation de Navier-Stokes se réduit donc à l'équation de Stokes quasi-statique

$\vec0 = -gr\vec adP + \eta_{a}\Delta\vec{v}.$

$\square$

**Commentaire du correcteur.** Le rapport obtenu, $\rho_{a} 2$ 'interprète comme le carré du
$\frac{\omega\ell_{0}/\eta_{a}, s}{\eta_{a}/(\rho_{a}\omega)} -_{4}$
rapport de l'épaisseur $\ell_{0}$ à l'épaisseur de peau visqueuse $\surd \simeq 3 \cdot 10$ m : la diffusion de
quantité de mouvement a largement le temps de traverser l'entrefer pendant une période, le profil de
vitesse s'établit donc instantanément. Erreur de méthode fréquente : prendre $R$, et non $\ell_{0}$, comme
échelle spatiale du laplacien, ce qui donnerait un rapport de l'ordre de $10$ et une conclusion inversée.

**Q37**

**Stratégie.** Projeter l'équation de Stokes issue de Q36 en utilisant le laplacien vectoriel fourni,
avec $\vec{v} = v_{r}(r,x,t)\vec{u}_{r}$. La comparaison d'échelles $\ell_{0} \ll R$ élimine ensuite les dérivées radiales devant
les dérivées selon $x$.
**Rédaction.** Avec $\vec{v} = v_{r}(r,x,t)\vec{u}_{r}$ ( $v_{\theta} = v_{x} = 0$), le formulaire donne

$\Delta\vec{v} = \Bigl(\Delta v_{r} - \frac{v_{r}}{r^{2}}\Bigr)\vec{u}_{r}, \Delta v_{r} = \frac{1}{r} \frac{\partial}{\partial r} \bigl(r\frac{\partial v_{r}}{\partial r}\bigr) + \frac{\partial v_{r}}{\partial x^{2}}^{2}$

(les termes en $\partial/\partial\theta$ sont nuls par symétrie de révolution). Le laplacien vectoriel n'a donc aucune
composante selon $\vec{u}_{x}$ ni selon $\vec{u}_{\theta}$.

$\bullet$ Projection sur $\vec{u}_{x}$ : $0 = -\frac{\partial P}{\partial x} + 0$, donc

$\frac{\partial P}{\partial x} = 0 : P = P(r,t)$ ne dépend pas de $x.$

(La projection sur $\vec{u}_{\theta}$ donne de même $\partial P/\partial\theta = 0$, cohérent avec la symétrie de révolution.)
$\bullet$ Projection sur $\vec{u}_{r}$ :

$0 = -\frac{\partial P}{\partial r} + \eta_{a} \bigl[\frac{1}{r} \frac{\partial}{\partial r} \bigl(r\frac{\partial v_{r}}{\partial r}\bigr) - \frac{v_{r}}{r^{2}} + \frac{\partial v_{r}}{\partial x^{2}}^{2}\bigr].$

Comparons les échelles : $v_{r}$ varie selon $r$ sur la distance caractéristique $R$, et selon $x$ sur la distance
$\ell_{0}$. Donc

$\vert\frac{1}{r} \frac{\partial}{\partial r} \bigl(r\frac{\partial v_{r}}{\partial r}\bigr)\vert \sim \vert\frac{v_{r}}{r^{2}}\vert \sim \frac{U}{R^{2}}, \vert\frac{\partial v_{r}}{\partial x^{2}}^{2}\vert \sim \frac{U}{\ell^{2}}_{0}, \frac{U/R^{2}}{U/\ell^{2}}_{0} = \bigl(\frac{\ell_{0}}{R}\bigr)^{2} \sim \bigl(2 \cdot 10^{-3}\bigr)^{2} \sim 10^{-6} \ll 1.$

Les dérivées radiales sont donc totalement négligeables devant la dérivée seconde selon $x$, et il reste

$2$
$\eta a \frac{\partial v_{r}}{\partial x^{2}} = \frac{\partial P}{\partial r}$

$\square$

**Commentaire du correcteur.** C'est la question la plus technique de la partie II; elle récompense la rigueur, pas l'astuce. Trois points à ne pas escamoter : dire que le laplacien vectoriel n'a
pas de composante selon $\vec{u}_{x}$ (c'est ce qui donne $P$ indépendant de $x$); justifier chiffrement le rapport
$(\ell_{0}/R)^{2}$ ; et ne pas oublier le terme $-v_{r}/r^{2}$ du laplacien vectoriel en coordonnées cylindriques, qui
est du même ordre que le premier et disparaît pour la même raison. Attention : ici $\partial P/\partial r$ n'est pas
nul — ce serait confondre « $P$ ne dépend pas de $x$ » avec « $P$ est uniforme ».

**Q38**

**Stratégie.** Constater que, dans l'équation de Q37, le second membre ne dépend pas de $x$ :
l'intégration en $x$ est immédiate et donne un polynôme du second degré.
$2$
**Rédaction.** D'après Q37, $\frac{\partial v_{r}}{\partial x^{2}} = \frac{1}{\eta_{a}} \frac{\partial P}{\partial r}$, et le second membre est, d'après la même question,

une fonction de $(r,t)$ seulement — il est constant vis-à-vis de $x$. En intégrant deux fois par rapport
à $x$, à $r$ et $t$ fixés :

$\frac{\partial v_{r}}{\partial x} = \frac{1}{\eta_{a}} \frac{\partial P}{\partial r} x + b(r,t), v_{r}(r,x,t) = \frac{1}{2\eta_{a}} \frac{\partial P}{\partial r} x^{2} + b(r,t)x + c(r,t),$

les « constantes » d'intégration étant des fonctions arbitraires de $r$ et $t$. C'est bien la forme annoncée

$v_{r}(r,x,t) = a(r,t)x^{2} + b(r,t)x + c(r,t), a(r,t) = \frac{1}{2\eta_{a}} \frac{\partial P}{\partial r}$

Le profil est donc parabolique en $x$ : c'est le profil de Poiseuille entre deux plans. $\square$

**Commentaire du correcteur.** L'argument tient en une phrase — « le second membre ne
dépend pas de $x$ » — mais c'est exactement celle qu'il faut écrire; sans elle, l'intégration n'est pas
justifiée. Il faut aussi insister sur le fait que les constantes d'intégration dépendent de $r$ et $t$ : les
oublier est l'erreur la plus fréquente lors d'une intégration partielle.

**Q39**

**Stratégie.** Écrire la définition de la moyenne, puis appliquer les deux conditions d'adhérence
radiales (les deux parois ont une vitesse radiale nulle) pour éliminer $b$ et $c$, et enfin relier $a$ à $u$ par
l'intégrale.
**Rédaction.** Définition. $u(r,t)$ est la valeur moyenne de $v_{r}$ sur la surface latérale du cylindre de
rayon $r$ et de hauteur $\ell$; l'élément de surface étant $r d\theta dx$ et $v_{r}$ ne dépendant pas de $\theta$, cela revient
à la moyenne sur $x$ :
$u(r,t) = \frac{1}{\ell_{0}} \int^{\ell0} v_{r}(r,x,t)dx$

$\frac{0}{\ell \ll \ell ).}$
(on a remplacé $\ell$ par $\ell_{0}$, licite car $1 0$
Conditions aux limites. Les deux armatures ne se déplacent que selon $\vec{u}_{x}$ : leur vitesse radiale est
nulle. L'hypothèse de non-glissement impose donc

$v_{r}(r,0,t) = 0 =\Rightarrow c(r,t) = 0, v_{r}(r,\ell_{0},t) = 0 =\Rightarrow a\ell_{0}^{2} + b\ell_{0} = 0 =\Rightarrow b = -a\ell_{0}.$

Ainsi $v_{r} = ax(x - \ell_{0}) = -ax(\ell_{0} - x)$.

Élimination de $a$. La moyenne vaut

$u = \frac{1}{\ell_{0}} \int_{0}^{\ell0}(-a)x(\ell_{0} - x)dx = -\frac{a}{\ell_{0}} \bigl[\frac{\ell_{0}x}{2}^{2} - \frac{x^{3}}{3}\bigr]_{0}^{\ell0} = -\frac{a}{\ell_{0}} \cdot \frac{\ell_{0}}{6}^{3} = -\frac{a\ell_{0}}{6}^{2},$ donc $a = -\frac{6u}{\ell^{2}}_{0}.$

En reportant :

$v_{r}(r,x,t) = \frac{6u(r,t)}{\ell^{2}}_{0} x(\ell_{0} - x) =\Rightarrow v_{r}(r,x,t) = \frac{6u(r,t)}{\ell_{0}} x\bigl(1 - \frac{x}{\ell_{0}}\bigr)$

On vérifie que la vitesse maximale, atteinte au milieu ( $x = \ell_{0}/2$), vaut $3u/2$ : c'est le rapport bien
connu du profil de Poiseuille plan. $\square$

$x$
$x = \ell_{0}$

$v_{r} = \frac{6u}{\ell_{0}} x\bigl(1 - \frac{x}{\ell_{0}}\bigr)$

$v_{r}^{max} = \frac{3}{2} u$ **en** $x = \ell_{0}/2$

$x = 0$
$v_{r}$

**Figure 8** – Profil de Poiseuille de la vitesse radiale entre les deux armatures : parabolique, nul aux
deux parois (adhérence), de valeur moyenne $u(r,t)$ et de maximum $3u/2$.

**Commentaire du correcteur.** Le piège majeur est la condition en $x = \ell_{0}$ : la paroi bouge, mais
selon $\vec{u}_{x}$ seulement, donc sa vitesse radiale est nulle — c'est bien $v_{r} = 0$ et non $v_{r} = \dot{\ell.}$ Confondre
les deux ruine le profil. Second point : la définition de $u$ est explicitement demandée, il faut l'écrire
avant de l'utiliser, en justifiant que la moyenne surfacique se réduit à une moyenne sur $x$.

**Q40**

**Stratégie.** Combiner Q37, Q38 et Q39 pour obtenir $\partial P/\partial r$ en fonction de $u$, puis remplacer $u$
par son expression de Q34 et intégrer avec la condition au bord $P(R) = P_{0}$.

$2$
**Rédaction.** D'après Q38, $\frac{\partial P}{\partial r} = \eta_{a}\frac{\partial v_{r}}{\partial x^{2}} = 2\eta_{a} a(r,t)$, et d'après Q39, $a = -\frac{6u}{\ell^{2}}$ :

$0$
$\frac{\partial P}{\partial r} = -\frac{12\eta_{a} u(r,t)}{\ell^{2}}.$

$0$
$\dot$
En reportant $u(r,t) = -\frac{r\ell(t)}{2\ell_{0}}$ (Q34) :

$\dot \dot$
$\frac{\partial P}{\partial r} = \frac{12\eta_{a}}{\ell^{2}} \cdot \frac{r\ell}{2\ell_{0}} = \frac{6\eta_{a} \ell(t)}{\ell^{3}} r.$

$0 0$
La pression est continue au bord des armatures, où elle vaut la pression extérieure : $P(R,t) = P_{0}$.
En intégrant de $r$ à $R$ à $t$ fixé :

$P(R,t) - P(r,t) = \int_{r}^{R} \frac{6\eta_{a}\ell}{\ell^{3}}_{0}\dot r^{\prime} dr^{\prime} = \frac{6\eta_{a}\ell}{\ell^{3}}_{0}\dot \cdot \frac{R^{2} - r^{2}}{2} = \frac{3\eta_{a}\ell}{\ell^{3}}_{0}\dot \bigl(R^{2} - r^{2}\bigr),$

soit
$P(r,t) = P_{0} - \frac{3\eta_{a} \ell(t)}{\ell^{3}}\dot \bigl(R^{2} - r^{2}\bigr)$

$\frac{0}{\dot}$
Interprétation : lorsque les armatures se rapprochent ( $\ell < 0$), $P > P_{0}$ partout à l'intérieur — l'air
comprimé résiste au rapprochement; l'écart de pression est maximal sur l'axe et s'annule au bord.
$\square$

**Commentaire du correcteur.** La condition aux limites $P(R) = P_{0}$ doit être écrite et justifiée
(continuité de la pression à la sortie du film) : c'est elle qui fixe la constante d'intégration, et donc
toute l'amplitude de la force de Q41. Attention au signe lors de l'intégration de $r$ à $R$; un contrôle
physique immédiat ( $\dot{\ell} < 0$ doit donner une surpression) permet de le vérifier sans recalculer.

**Q41**

**Stratégie.** Intégrer la force de pression élémentaire sur le disque de rayon $R$, sans oublier que
la face arrière de l'armature est soumise à $P_{0}$ : c'est la résultante nette qui a un sens physique.
**Rédaction.** L'armature de centre $O$ occupe le plan $x = 0$; le fluide confiné est du côté $x > 0$,
donc la force de pression qu'il exerce sur un élément $dS = 2\pi r dr$ de la face intérieure est $dF\vec =$
$P(r,t)dS (-\vec{u}_{x})$. En intégrant :

$F\vec_{int} = -\bigl[\int_{0}^{R} P(r,t)2\pi r dr\bigr]\vec{u}_{x}.$

Or
$\int_{0}^{R} P 2\pi r dr = P_{0}\pi R^{2} - \frac{3\eta_{a}\ell}{\ell^{3}}_{0}\dot \int_{0}^{R} \bigl(R^{2} - r^{2}\bigr)2\pi r dr = P_{0}\pi R^{2} - \frac{3\eta_{a}\ell}{\ell^{3}}_{0}\dot \cdot 2\pi \bigl[\frac{R^{2}r^{2}}{2} - \frac{r^{4}}{4}\bigr]_{0}^{R} ,$

et le crochet vaut $R^{4}/4$, d'où

$2 \dot 4$
$\int_{0}^{R} P 2\pi r dr = P_{0}\pi R - \frac{3\pi\eta_{a}\ell R}{2\ell^{3}}.$

$0$
La face arrière de l'armature (aire $\pi R^{2}$) est soumise à la pression atmosphérique uniforme $P_{0}$, qui
exerce $+P_{0}\pi R^{2} \vec{u}_{x}$. La résultante des forces de pression est donc

$4$
$F\vec_{v} = \frac{3\pi \eta_{a} R}{2\ell^{3}} \dot{\ell}(t) \vec{u}_{x}$

$0$

Cette force est proportionnelle à la vitesse $\dot{\ell}$ : c'est une force de frottement visqueux (amortissement
par film écrasé). L'armature $A$, par symétrie, subit la force opposée $-F\vec_{v}$ ; c'est celle-là qui s'ajoute
au bilan de la sous-partie I.2 et perturbe le capteur de force.
( $\ell \sim$ Co $1$ ntnrmôle, $\omega$ d' $\sim$ ord $2$ r $\cdot$ e $10d_{2}$ e rgarda $\cdot$ ns $d_{-}e_{1}$ u)r:. Avec les mêmes valeurs qu'en Q34, $\vert\dot{\ell\vert} = \ell_{1}\omega \sim 2 \cdot 10^{-7}$ m $\cdot s^{-1}$

$1$

$4$
$\Vert F\vec_{v}\Vert \sim \frac{3\pi \times 2 \cdot 10^{-5} \times \bigl(3 \cdot 10^{-2}\bigr)}{-5 3 2 \times (5 \cdot 10 )} \times 2 \cdot 10^{-7} \sim \frac{1,5 \cdot 10^{-10}}{2,5 \cdot 10^{-13}} \times 2 \cdot 10^{-7} \sim 10^{-4} N,$

soit de l'ordre de la centaine de $\mu$ N. C'est bien l'ordre de grandeur annoncé par l'énoncé (« plusieurs
dizaines de $\mu$ N » — l'écart d'un facteur 2 tient à l'imprécision sur $\ell_{1}$ et sur $f$), et c'est aussi celui
des forces que le capteur de la partie I doit mesurer. $\square$

**Commentaire du correcteur.** Trois exigences : orienter correctement la normale (le fluide est
du côté $x > 0$, donc il pousse l'armature vers les $x$ décroissants); ne pas oublier la contribution de
la pression atmosphérique sur la face arrière, sans laquelle la résultante contient un terme $P_{0}\pi R^{2}$
énorme et dépourvu de sens ici; et calculer l'intégrale $\int_{0}^{R}(R^{2} - r^{2})2\pi r dr = \pi R^{4}/2$ sans se tromper.
La dépendance en $R^{4}/\ell_{0}^{3}$ est le résultat le plus important du problème : c'est elle qui explique Q42.

**Q42**

**Stratégie.** Exploiter la dépendance en $R^{4}/\ell_{0}^{3}$ obtenue en Q41 : la force parasite est fixée par la
distance que l'air doit parcourir avant de s'échapper. Percer les armatures raccourcit brutalement ce
trajet.
**Rédaction.** La force parasite $F\vec_{v} \propto R^{4}/\ell_{0}^{3}$ est du même ordre de grandeur que la force $F\vec$ que
le capteur doit mesurer : elle rendrait la mesure inexploitable. Sa valeur est fixée par le trajet de
drainage de l'air, c'est-à-dire par la distance qu'une particule de fluide doit parcourir avant de sortir
de l'entrefer : sur une armature pleine, cette distance vaut jusqu'à $R$.
En perçant les armatures d'un réseau de trous (visible sur la photographie de la figure 10), l'air
ne doit plus parcourir que la distance $a$ qui sépare un point du trou le plus proche, avec $a \ll R$. En
modélisant l'armature comme la juxtaposition de $N \simeq R^{2}/a^{2}$ cellules de rayon effectif $a$, chacune
produisant une force $\propto a^{4}/\ell_{0}^{3}$, la résultante devient

$\Vert F\vec_{v}^{percée}\Vert \sim N \times \frac{a^{4}}{\ell^{3}}_{0} \sim \frac{R^{2}a^{2}}{\ell^{3}}_{0} =\Rightarrow \frac{\Vert F\vec v \Vert}{\Vert F\vec_{v}\Vert}^{percée} \sim \Bigl(\frac{a}{R}\Bigr)^{2} .$

Avec $a \sim 1$ mm et $R = 3$ cm, la réduction est d'un facteur $\sim 10^{-3}$ : la force parasite tombe de la
centaine de $\mu$ N à la centaine de nN, donc bien au-dessous du seuil de mesure.

Les trous permettent à l'air de s'échapper localement : ils suppriment la surpression
de drainage, donc la force visqueuse parasite.

$\square$

**Commentaire du correcteur.** La réponse purement qualitative (« pour laisser passer l'air »)
est incomplète : ce qui est demandé, c'est la raison, et elle réside dans la sensibilité extrême de $F\vec_{v}$
à la longueur de drainage ( $R^{4}$ !). Il ne faut pas invoquer un effet sur la capacité : les trous réduisent
légèrement la surface utile, donc $C$, ce qui est un inconvénient accepté en échange de la suppression
de la force parasite.

$F_{v} \propto R^{4}/\ell_{0}^{3} F_{v} \propto R^{2}a^{2}/\ell_{0}^{3}$

armature pleine : trajet $\sim R$ armature percée : trajet $\sim a \ll R$

**Figure 9** – Effet du perçage des armatures. À gauche, l'air doit parcourir jusqu'à $R$ pour s'échapper;
à droite, il ne parcourt plus que la demi-distance $a$ entre trous. La force parasite est divisée par
$\sim (R/a)^{2} \sim 10^{3}$.
## Partie III — Application à la nanorhéologie

**Q43**

**Stratégie.** Passer la force de Reynolds en complexes en prenant garde au signe : $h$ décroît quand
$h_{1}$ croît, donc $\dot{h} = -\dot{h}_{1}$. La dérivation temporelle devient une multiplication par $j\omega$.
**Rédaction.** On a $h(t) = h_{0} - h_{1}(t)$ avec $h_{1}(t) = h_{1} cos(\omega t)$, donc $\dot{h}(t) = -\dot{h}_{1}(t)$. La force de
Reynolds s'écrit
$2 2$
$F\vec = -\frac{6\pi\eta R_{0}}{h_{0}} \dot{h} \vec{u}_{x} = +\frac{6\pi\eta R_{0}}{h_{0}} \dot{h}_{1} \vec{u}_{x}.$

En notation complexe, $h_{1}(t) = h_{1}e^{j\omega t}$ donne $\dot{h}_{1}(t) = j\omega h_{1}e^{j\omega t}$, d'où l'amplitude complexe de la
force
$2 2$
$F_{1} = j \frac{6\pi\eta\omega R_{0}}{h_{0}} h_{1} =\Rightarrow Z = \frac{F_{1}}{h_{1}} = j \frac{6\pi\eta \omega R_{0}}{h_{0}}$

et par identification avec $Z = Z^{\prime} + jZ^{\prime\prime}$ :

$\prime \prime\prime 2$
$Z = 0$ et $Z = \frac{6\pi\eta \omega R_{0}}{h_{0}}$

Le modèle de Reynolds prévoit donc une impédance purement imaginaire : la force est en quadrature
avec le déplacement, donc en phase avec la vitesse — c'est une réponse purement dissipative, sans
aucune composante élastique. C'est la signature qu'il faudra chercher dans les données. $\square$
**Commentaire du correcteur.** Le signe est le seul vrai piège : oublier que $\dot{h} = -\dot{h}_{1}$ change $Z$
en son opposé et donnerait $Z^{\prime\prime} < 0$, incompatible avec les figures 12 et 13 où $Z^{\prime\prime} > 0$. Il faut aussi
énoncer l'interprétation ( $Z^{\prime}$ élastique, $Z^{\prime\prime}$ visqueux) : c'est elle, et non la formule, qui permet de lire
les figures aux questions suivantes.

**Q44**

**Stratégie.** Traduire le résultat de Q43 en deux prédictions directement testables sur les graphes
— $Z^{\prime} = 0$, et $1/Z^{\prime\prime}$ fonction affine de $h_{0}$ passant par l'origine — puis confronter aux figures 12 et 13.

**Rédaction.** Le modèle de Reynolds prédit deux choses :

$Z^{\prime} = 0$ et $\frac{1}{Z^{\prime\prime}} = \frac{h_{0}}{6\pi\eta\omega R^{2}} :$ droite passant par l'origine.

$0$

Domaine de validation. Sur la figure 13, les points $1/Z^{\prime\prime}$ s'alignent remarquablement sur une droite
passant par l'origine depuis quelques dizaines de nanomètres jusqu'à $800$ nm, de pente constante
$\simeq 0,27/800 \simeq 3,4 \cdot 10^{-4}$ nm $\cdot\mu N^{-1}\cdot$ n $m^{-1}$. Sur la figure 12, $Z^{\prime\prime}$ diverge bien en $1/h_{0}$ et $Z^{\prime}$ reste nul à
la dispersion de mesure près sur tout l'intervalle. Le modèle est donc validé sur

tout le domaine exploré au-delà de quelques dizaines de nanomètres : $h_{0} \gtrsim 20$ nm
jusqu'à $800$ nm.

Domaine où il est mis en défaut. Aux plus petites distances (les premiers nanomètres, $h_{0} \lesssim$
$10$ nm), les points de la figure 13 quittent la droite : $1/Z^{\prime\prime}$ ne tend pas vers zéro mais plafonne
autour de quelques $10^{-3}$ nm $\cdot\mu N^{-1}$. Autrement dit $Z^{\prime\prime}$ cesse de diverger : la dissipation mesurée est
inférieure à celle que prévoit le modèle.
Interprétation physique. La divergence $Z^{\prime\prime} \propto 1/h_{0}$ ne peut pas être physique jusqu'au contact; à
cette échelle, les hypothèses du modèle tombent une à une :
— **Surfaces non rigoureusement lisses** : la rugosité des surfaces de Pyrex est de l'ordre du
nanomètre, si bien que la distance $h_{0}$ nominale n'est plus définie à mieux que quelques nanomètres
près, et l'origine même de $h_{0}$ (le contact) est incertaine;
— **Surfaces non indéformables** : la surpression du film varie comme $\eta\dot{h}R_{0}/h_{0}^{2}$ et devient énorme
qduisasnipdat $h$ i $o_{0}$ n $\rightarrow$; $0$; elle déforme élastiquement le Pyrex, ce qui écarte les surfaces et donc limite la

— **Adhérence non parfaite** : une vitesse de glissement non nulle à la paroi revient, comme le
montre la question suivante, à un entrefer effectif plus grand que $h_{0}$, et donc, là encore, à une
dissipation plus faible.
Ces trois mécanismes vont dans le même sens que l'observation — un $1/Z^{\prime\prime}$ mesuré au-dessus de la
droite — et se traduisent tous par un entrefer effectif supérieur à la valeur nominale. $\square$

Pyrex mouillant : $b = 0$
) $3$ Pyrex silanisé : $1/Z^{\prime\prime} \propto h0 + b$
N
$\mu$
/
m $2$
$\prime$ n(
$\prime$
$Z/ 1$
$1$
$b$
$0$
$-20 0 20 40 60 80 100 120 140 160 180 200$
$h_{0}$ (nm)

**Figure 10** – Lecture des figures 13 et 14 : le modèle de Reynolds prédit une droite passant par
l'origine. Une longueur de glissement $b$ translate la droite vers les $h_{0}$ négatifs; l'abscisse à l'origine
de l'extrapolation vaut $-b$.

**Commentaire du correcteur.** La question exige deux réponses distinctes : le domaine de
validité (qu'il faut chiffrer en s'appuyant sur les graphes, pas seulement sur une impression visuelle)
et une interprétation physique de l'écart. Le réflexe correct est de commencer par écrire ce que le
modèle prédit — $Z^{\prime} = 0$ et $1/Z^{\prime\prime}$ affine — car ce sont ces deux prédictions, et elles seules, que les
figures permettent de tester. Erreur à éviter : affirmer que $Z^{\prime}$ devient significativement non nul aux
petites distances; sur la figure 12, la dispersion des points gris à faible $h_{0}$ est du bruit relatif de
quelques pour-cent sur un $Z^{\prime\prime}$ très grand, et non un effet élastique établi.

**Q45**

**Stratégie.** Traduire la définition de la longueur de glissement donnée par l'énoncé : le plan de
vitesse nulle est reporté à la profondeur $b$, donc l'entrefer effectif vaut $h_{0} +b$. La droite $1/Z^{\prime\prime}(h_{0})$ est
alors translatée, et son abscisse à l'origine donne $-b$.

**Rédaction.** Principe de la mesure. Si l'eau glisse sur le plan avec la longueur de glissement
$b$, tout se passe comme si la surface d'adhérence était enfoncée de $b$ dans le plan : l'épaisseur
hydrodynamique du film est $h_{0} + b$ et non $h_{0}$. Le résultat de Q43 devient
$\prime\prime 2$
$Z = \frac{6\pi\eta\omega R_{0}}{h_{0} + b} =\Rightarrow \frac{1}{Z^{\prime\prime}} = \frac{h_{0} + b}{6\pi\eta\omega R^{2}}.$

$0$
C'est encore une droite, de même pente, mais translatée de $b$ vers les $h_{0}$ négatifs : son abscisse à
l'origine vaut $h_{0} = -b$.

Lecture de la figure 14. Les points noirs (Pyrex mouillant) s'alignent sur une droite passant par
l'origine : $b \simeq 0$, l'eau adhère. Les points gris (Pyrex silanisé, non mouillant) s'alignent sur une droite
parallèle, décalée vers la gauche; son extrapolation en tirets coupe l'axe $1/Z^{\prime\prime} = 0$ vers $h_{0} \simeq -20$ nm.

$b \simeq 2 \cdot 10^{-8} m = 20 nm$

Pourquoi c'est décisif en nanorhéologie. La correction apportée par le glissement n'est pas $b$ en
valeur absolue, mais le rapport $b/h_{0}$ :
$Z_{avec glissement}^{\prime\prime}$
$\prime_{\prime} = \frac{1}{1 + b/h_{0}}.$
$Z_{sans glissement}$

— Pour un écoulement macroscopique, $h_{0} \sim 1$ mm $= 10^{6}$ nm : $b/h_{0} \sim 2\cdot10^{-5}$, correction totalement
inobservable — d'où la condition d'adhérence, excellente approximation à notre échelle.
— En nanorhéologie, $h_{0} \sim 10$ à $100$ nm : $b/h_{0}$ vaut de $0,2$ à $2$. La force visqueuse est alors réduite
d'un facteur allant de $1,2$ à $3$ : le glissement n'est plus une correction, il gouverne la dissipation.
C'est précisément ce qui fait l'enjeu pratique du sujet : lubrification, écoulement dans les milieux
poreux, nanofluidique — partout où le confinement descend sous le micromètre. $\square$

$\vec{v}$

Fluide

vitesse de glissement $/= 0$ en $x = 0$
Plan $b$

surface fictive de non-glissement

**Figure 11** – Longueur de glissement : le profil de vitesse, prolongé linéairement, s'annule à la
profondeur $b$ sous la surface réelle. L'entrefer hydrodynamique effectif vaut $h_{0} + b$.

**Commentaire du correcteur.** Deux exigences distinctes, comme souvent en fin de sujet. Déterminer $b$ suppose d'écrire d'abord $1/Z^{\prime\prime} = (h_{0} + b)/(6\pi\eta\omega R_{0}^{2})$ : sans cette relation, l'extrapolation
graphique n'a pas de sens et l'on risque de lire un écart vertical entre les deux courbes au lieu de leur
décalage horizontal. Justifier le rôle du glissement exige de raisonner sur le rapport sans dimension
$b/h_{0}$ et non sur $b$ seul : c'est le raisonnement d'échelle qui structure tout le sujet. Enfin, la précision de lecture est ici limitée (les graduations valent $50$ nm, l'extrapolation est courte) : annoncer
$b = 18$ nm serait afficher une précision que le graphe ne porte pas — un chiffre significatif suffit.

FIN
