# Mines-Ponts 2026 — Physique 1 — filière PC

Première épreuve de physique, session 2026
Du spectre à la structure de l'hydrogène

**Avertissement.** Cette copie s'appuie uniquement sur l'énoncé de l'épreuve et sur les programmes
officiels de physique des classes de PCSI et de PC (arrêté de 2021). Aucune source extérieure n'est
mobilisée : aucune statistique, aucun taux de réussite, aucune pondération et aucune citation ne sont
avancés. Les blocs Commentaire du correcteur sont des observations personnelles du rédacteur ; ils
signalent les pièges que l'on identifie dans l'énoncé lui-même — hypothèses à vérifier, cas dégénérés,
pièges de signe, confusions d'unités et erreurs de lecture graphique.

**Thème et fil directeur.** Le sujet refait, en trois parties, le chemin historique qui mène du spectre
observé de l'hydrogène à sa description quantique. La partie **I** est purement phénoménologique : à
partir de cinq longueurs d'onde mesurées et d'un graphe linéarisé, on remonte à la loi empirique de
**Balmer**, puis à celle de **Rydberg**, et l'on montre que seule la série $n_{f} = 2$ tombe dans le visible.
La partie **II** construit le modèle semi-classique de **Bohr** : mécanique du point dans un champ
newtonien attractif (moment cinétique conservé, énergie potentielle effective, orbites circulaires),
puis greffe d'une règle de quantification importée de l'optique — le périmètre de l'orbite doit contenir
un nombre entier de longueurs d'onde de **De Broglie**. La partie **III** abandonne l'orbite au profit de
la fonction d'onde : équation de **Schrödinger** unidimensionnelle, états liés d'un puits infini, ondes
progressives et diffraction de **Davisson** et **Germer**, enfin retour à l'hydrogène par une fonction
d'onde à symétrie sphérique.
Le fil directeur est une seule et même grandeur, l'impulsion $p$, et une seule relation, $\lambda = h/p$ :
elle sert d'hypothèse en II, elle est mesurée en III.C, et elle donne la taille de l'atome en III.D.

**Carte stratégique** (déduite de la seule structure du sujet ; la pondération des questions n'est
pas connue et n'est pas conjecturée ici). L'énoncé déclare les trois parties « presque totalement
indépendantes sous réserve d'admettre les résultats affirmés ». Cinq observations :
• **Q1 à Q5** constituent un bloc court et très rentable : une seule idée ( $\varepsilon = hc/\lambda_{0}$), deux lectures
graphiques et trois applications numériques. C'est par là qu'il faut commencer, quel que soit le
niveau.
• **Q6 à Q9** sont du cours strict de PCSI (champ de force centrale conservatif, énergie potentielle
effective, discussion graphique). **Q9** est la question structurante de la partie II : la courbe $U(r)$ et la
discussion des quatre types d'orbites y conditionnent les questions 10 à 12. La faire soigneusement.
• **Q10 à Q12** sont trois lignes de calcul chacune si Q8-Q9 sont correctes ; elles sont perdues sinon.
Un candidat bloqué en Q9 doit admettre $r_{c} = 4\pi\epsilon_{0}s^{2}/(m_{e}e^{2})$ (l'énoncé y invite explicitement) et
poursuivre.
• **Q13 à Q17** rejouent le cours de PC sur l'approche ondulatoire ; **Q17** est une estimation d'ordre
de grandeur qui demande d'identifier l'interaction forte, pas de calculer.
• **Q18 à Q22** et **Q23 à Q25** sont les deux blocs discriminants. **Q21** (géométrie de la différence de
marche) est le verrou de III.C : l'angle $\theta$ de l'énoncé n'est pas l'angle de **Bragg**, et une confusion y
coûte Q21 et Q22. **Q24** demande une identification terme à terme dans une équation différentielle
: c'est la plus belle question du sujet, et la plus sûre pour se distinguer en fin d'épreuve.
**O** (Q **r** 6 **d**– **r** Q **e** 1 **d** 2 **e**) $\rightarrow$ **tra** I **i** I **t** I **e**.D **me** (Q **nt** 23 **c**– **o** Q **n** 2 **s** 5 **e**) **il** $\rightarrow$ **lé** :IIII(.QC1(–QQ158)– $\rightarrow$ Q2I2I)I,.Ala–pIIaIr.Btie(QII1I.3C–Qét1a7n,ttrlèaspplruoschcoeûstdeuusceouenrs)te $\rightarrow$ mpIsI

de mise en place géométrique.
## I. Les raies d'émission de l'hydrogène atomique

**Question 1**

**Stratégie.** L'énoncé pose que la lumière émise est constituée de photons d'énergie $\varepsilon = E_{i} - E_{f}$. Il
suffit donc d'écrire la relation de **Planck**- **Einstein** liant l'énergie d'un photon à la fréquence de
l'onde, puis de relier fréquence et longueur d'onde dans le vide.
**R** sfrtér **é** qi **d** cut **a** ee **c** nm **t** c **i** ee **o** n **n** dte**.** ploL'oseintdipveheoluptomuniisnqéeumuesise $Ea_{f}$ losr $<$ ssoc $E$ dié $e_{i}$ e. lL;aacetrlrleaeln-acstiiitosineonpdre $E$ op $P^{i}$ a **l** $\rightarrow$ g **a** e **n** d **c** $E$ a $k^{f}$ n-s **E** trl **i** ea **n** nv **s** s **t** ipd **e** eo **i**,r **n** tdedonol'ncénn $\nu$ eer $=\varepsilon$ gi $=c$ e$/\lambda\varepsilon h\nu=$. oIlù $E$ v $\nu^{i}$ ie$-$ netst $El^{f}$ a,

$0$

$\frac{hc}{\lambda_{0}} = E_{i} - E_{f} =\Rightarrow \lambda_{0} = \frac{hc}{E_{i} - E_{f}}$

La division est licite car $E_{i} - E_{f} > 0$ par hypothèse. $\square$

**Commentaire du correcteur.** Question de prise en main : elle doit être écrite en trois lignes. Deux
pièges seulement, mais ils se paient sur toute la partie I. D'abord, la fréquence $\nu$ et la pulsation $\omega$ :
écrire $\varepsilon = \hslash\nu$ ou $\varepsilon = h\omega$ fait perdre un facteur $2\pi$ que l'on retrouvera dans toutes les applications
numériques. Ensuite, l'ordre de la différence : c'est $E_{i} - E_{f}$ et non $E_{f} - E_{i}$ ; une longueur d'onde
négative est un signal d'erreur qu'il faut savoir voir. Enfin, il est prudent de noter dès maintenant la
valeur $hc \simeq 1,2 eV \cdot\mu$ m fournie en fin d'énoncé : c'est elle, et non $h$ et $c$ séparément, qui rend toutes
les applications numériques de la partie I faisables sans calculatrice.

**Question 2**

**Stratégie.** « Montrer la compatibilité » avec la figure 1 signifie deux choses, et non une seule : (i)
établir que le modèle (2) prédit une dépendance **affine** de $1/\lambda_{0}$ en $1/(k+2)^{2}$, ce que le tracé confirme
; (ii) vérifier que la pente et l'ordonnée à l'origine prédites ne sont pas indépendantes — le modèle
impose entre elles un rapport $-4$ que le graphe doit satisfaire. C'est ce second point qui constitue le
véritable test.
**Rédaction.** Reportons (2) dans le résultat de la question 1, avec $n_{i} = k + 2$ et $n_{f} = 2$ :

$E_{i} - E_{f} = -\frac{E_{0}}{n^{2}}_{i} + \frac{E_{0}}{n^{2}}_{f} = E_{0} \bigl(\frac{1}{4} - \frac{1}{(k + 2)^{2}}\bigr),$

quantité positive pour tout $k \in \mathbb{N}^{\ast}$ puisque $k + 2 > 2$ : l'émission est bien possible. D'où, en posant
$X = \frac{1}{(k + 2)^{2}}$,

$\frac{1}{\lambda_{0}} = \frac{E_{i} - E_{f}}{hc} = \frac{E_{0}}{4hc} - \frac{E_{0}}{hc} X.$

$\{\}\{\} \{\}\{\}$
$b \vert$ pente $\vert$

La grandeur $1/\lambda_{0}$ est donc une fonction **affine** de $X = 1/(k+2)^{2}$, de pente négative : c'est exactement
ce que montre la droite en pointillés de la figure 1, sur laquelle les cinq points expérimentaux sont
alignés aux barres d'erreur près.
De plus le modèle impose une contrainte supplémentaire, qu'une simple loi affine ne contiendrait
pas : la pente $a = -E_{0}/(hc)$ et l'ordonnée à l'origine $b = E_{0}/(4hc)$ vérifient $a = -4b$. Sur la figure 1

on lit $b \simeq 2,7 \mu m^{-1}$ et, entre les points extrêmes $X = 0$ et $X = 1/9$ (raie $H_{\alpha}$, $1/\lambda_{0} = 1/0,660 =$
$1,5 \mu m^{-1}$),
$a \simeq \frac{1,5 - 2,7}{1/9 - 0} \simeq -11 \mu m^{-1}$ à comparer à $- 4b \simeq -10,9 \mu m^{-1}.$

L'accord est excellent : la relation de **Balmer** tracée figure 1 est compatible avec le modèle de
niveaux $E_{n} = -E_{0}/n^{2}$. $\square$

$2.9 b \simeq 2,7$
$2.7$
$1$) $2.5 k = 5$
$- 2.3 k = 4$
m
( $\mu 2.1 k = 3$
$0$
$\lambda/ 1.9 k = 2$
$1$
$1.7$
$1/\lambda_{0} = b - 4bX$, $b = E_{0}/(4hc)$
$1.5$ les cinq raies $H\alpha ...H\varepsilon$
$k = 1$
$0 2 \cdot 10^{-2} 4 \cdot 10^{-2} 6 \cdot 10^{-2} 8 \cdot 10^{-2} 0.1 0.12$
$X = 1/(k + 2)^{2}$

Figure 1: Linéarisation de **Balmer** : $1/\lambda_{0}$ en fonction de $1/(k + 2)^{2}$. Le modèle $E_{n} = -E_{0}/n^{2}$
n'impose pas seulement l'alignement, il impose pente $= -4 \times$ ordonnée à l'origine.

**Commentaire du correcteur.** Le piège de cette question est de s'arrêter à la moitié du travail :
beaucoup de rédactions se contenteront d'écrire « $1/\lambda_{0}$ est affine en $1/(k+2)^{2}$, donc c'est compatible
». C'est insuffisant, car n'importe quelle loi $E_{n} = -E_{0}/n^{\alpha}$ avec le bon changement de variable
produirait une droite ; ce qui est spécifique au modèle, c'est le lien $a = -4b$ entre les deux coefficients,
et lui seul se vérifie sur le graphe. Deuxième point de vigilance : l'axe des ordonnées de la figure 1
est gradué en $\mu m^{-1}$ alors que le tableau donne les $\lambda_{0}$ en nanomètres ; il faut faire la conversion
( $660 nm = 0,660 \mu$ m) avant toute lecture. Enfin, ne pas oublier de vérifier que $E_{i} - E_{f} > 0$ : c'est
cette inégalité qui justifie qu'il s'agit bien d'une émission.

**Question 3**

**Stratégie.** La question 2 fournit deux estimateurs indépendants de $E_{0}$ : l'ordonnée à l'origine et la
pente. On utilise l'ordonnée à l'origine, plus facile à lire, et on contrôle avec la pente.
**Rédaction.** D'après la question 2, $b = E_{0}/(4hc)$, soit $E_{0} = 4hcb$. La lecture de la figure 1 donne
$b \simeq 2,7 \mu m^{-1}$, et l'énoncé fournit $hc \simeq 1,2 eV \cdot \mu$ m. Donc

$E_{0} = 4 \times (1,2 eV \cdot \mu m) \times (2,7 \mu m^{-1}) = 13,0 eV.$

Cavoenctrdôeluexpcahrifflarepsesnitgeni:fi $E$ c $a_{0}$ ti $=$ fs, $hc\vert a\vert \simeq 1,2 \times 10,9 \simeq 13,1$ eV. Les deux estimations coïncident, d'où,

$E_{0} \simeq 13 eV$
$\square$

**Commentaire du correcteur.** Application numérique à ne pas manquer : elle sert de référence à
toute la suite du sujet (questions 11, 12 et 24 y reviennent). Le piège est purement dimensionnel :
$b$ se lit en $\mu m^{-1}$, et le produit $hcb$ est donc en électronvolts sans aucune conversion supplémentaire
— c'est précisément pourquoi l'énoncé donne $hc$ en $eV \cdot \mu$ m. Ceux qui repassent par $h = 6,6 \times$
$10^{-34}$ J $\cdot$ H $z^{-1}$ et $c = 3,0 \times 10^{8}$ m $\cdot s^{-1}$ perdent trois minutes et risquent une erreur de puissance de

dix. Second point de vigilance : $E_{0}$ est positive par définition (l'énoncé le précise) ; c'est l'énergie
d'ionisation depuis le niveau fondamental, et une valeur négative signale une confusion de signe en
question 2.

**Question 4**

**Stratégie.** La démonstration est la même qu'en question 2, mais sans fixer $n_{f}$ : on ne fait que ne
plus particulariser. Il faut ensuite identifier terme à terme avec l'écriture (3).
**Rédaction.** Pour une transition $n_{i} \rightarrow n_{f}$ avec $n_{i} > n_{f}$, les questions 1 et 2 donnent

$\frac{1}{\lambda_{0}} = \frac{E_{i} - E_{f}}{hc} = \frac{1}{hc} \Bigl(-\frac{E_{0}}{n^{2}}_{i} + \frac{E_{0}}{n^{2}}_{f}\Bigr) = \frac{E_{0}}{hc} \Bigl(\frac{1}{n^{2}}_{f} - \frac{1}{n^{2}}_{i}\Bigr),$

qui est exactement la forme (3) avec
$R_{\infty} = \frac{E_{0}}{hc}$

La condition $n_{i} > n_{f}$ garantit $1/n_{f}^{2} - 1/n_{i}^{2} > 0$, donc $\lambda_{0} > 0$ : le modèle ne prévoit d'émission que
dans ce cas, conformément à l'énoncé. Numériquement,

$\frac{1}{R_{\infty}} = \frac{hc}{E_{0}} = \frac{1,2 eV \cdot \mu m}{13 eV} = 9,2 \times 10^{-2} \mu m,$ soit $\frac{1}{R_{\infty}} \simeq 92 nm$

$\square$

**Commentaire du correcteur.** La constante de **Rydberg** est homogène à l'inverse d'une longueur
: $[R_{\infty}] = L^{-1}$. Le contrôle dimensionnel est immédiat sur $R_{\infty} = E_{0}/(hc)$ et doit être fait, car l'erreur
la plus fréquente sur ce type de question est d'écrire $R_{\infty} = E_{0}/h$ (qui est une fréquence). Point de
vigilance sur l'énoncé : il demande $1/R_{\infty}$ « en nanomètres », pas $R_{\infty}$ — lire la consigne jusqu'au
bout évite de rendre $1,1 \times 10^{7} m^{-1}$, qui est juste mais hors sujet. Enfin l'indice $\infty$ rappelle que le
noyau a été supposé fixe (masse infinie devant celle de l'électron) : c'est l'hypothèse posée dès la
première ligne de la partie I, il est élégant de le signaler.

**Question 5**

**Stratégie.** On dispose de $1/\lambda_{0} = R_{\infty}(1/n_{f}^{2}-1/n_{i}^{2})$ avec $n_{i} > n_{f} \geqslant 1$. Encadrer $\lambda_{0}$ revient à encadrer
$1/\lambda_{0}$, donc à chercher les extrema de la fonction $(n_{f},n_{i}) \mapsto 1/n_{f}^{2} - 1/n_{i}^{2}$ sur le domaine considéré.
À $n_{f}$ fixé, cette quantité est croissante en $n_{i}$ : les bornes sont donc atteintes aux valeurs extrêmes
de $n_{i}$, soit $n_{i} = n_{f} + 1$ et $n_{i} \rightarrow +\infty$.

**Rédaction.** $\bigl( \bigr)$
(a) Série $n_{f} = 1$. Ici $n_{i} \geqslant 2$ et $\frac{1}{\lambda_{0}} = R_{\infty} 1 - \frac{1}{n^{2}}$ . La suite $n_{i} \mapsto 1 - 1/n_{i}^{2}$ est strictement

$i$
croissante ; son minimum sur $n_{i} \geqslant 2$ est atteint en $n_{i} = 2$ et vaut $1 - \frac{1}{4} = \frac{3}{4}$. Donc $\frac{1}{\lambda_{0}} \geqslant \frac{3R_{\infty}}{4}$,

c'est-à-dire
$\lambda_{0} \leqslant \lambda_{max} = \frac{4}{3R_{\infty}} = \frac{4}{3} \times 92 nm \simeq 1,2 \times 10^{2} nm$

(l'b **u** o **l** r **t** n **r** e **av** a **i** t **o** te **le** in **t** te(s,éproieurdela **L** t **y** ra **m** n **a** si **n** t)io;nla $2$ p $\rightarrow$ lu $1$ s)c.oAuvretce $\lambda$ e $s_{m}t_{a}l_{x}$ a $\simeq$ lim $12$ it $0$ endme s $<$ ér $4$ ie $00\lambda$ n $=$ m $1$,$/$ to $R$ utes $=$ c $9$ e $2$ s rnamies( $n$ son $\rightarrow$ t d $\infty$ an)s.
$\infty i$
(b) Séries $n_{f} > 2$. Ici $n_{f} \geqslant 3$ et $n_{i} \geqslant n_{f} + 1$, donc

$\frac{1}{\lambda_{0}} = R_{\infty} \Bigl(\frac{1}{n^{2}}_{f} - \frac{1}{n^{2}}_{i}\Bigr) < \frac{R_{\infty}}{n^{2}}_{f} \leqslant \frac{R_{\infty}}{9},$

la première inégalité étant stricte car $1/n_{i}^{2} > 0$. Donc

$\lambda_{0} > \lambda_{min} = \frac{9}{R_{\infty}} = 9 \times 92 nm \simeq 8,3 \times 10^{2} nm$

(tbouotrensecneosnraatietesinsotnet: cd'aenstslla' **i** l **n** im **fr** i **a** te **ro** d **u** e **g** la **e** s(ésréireie $ns_{f}$ d $=$ e **P** $3$ **a** q **s** u **c** a **h** nd **en** $n,_{i}$ **B** $\rightarrow$ **ra** $\infty$ **c**) **k**. **e** A **t** v **t** ec.. $\lambda._{m}$)$._{in} \simeq 830 nm > 800$ nm,

(c) Conclusion. Le domaine visible s'étend d'environ $400$ nm à $800$ nm. Les séries $n_{f} = 1$ (toutes
$\leqslant 120$ nm) et $n_{f} \geqslant 3$ (toutes $> 830$ nm) en sont exclues. Seule la série $n_{f} = 2$, dite série de **Balmer**,
peut y contribuer. Dans cette série, $\lambda_{0} = \frac{1}{R_{\infty}} \bigl(\frac{1}{4} - \frac{1}{n^{2}}_{i}\bigr)^{-1}$ décroît avec $n_{i}$ ; on calcule $\lambda_{0} \simeq 660$,

$490$, $440$, $410$, $400$ nm pour $n_{i} = 3,4,5,6,7$, puis $392$ nm pour $n_{i} = 8$, déjà dans l'ultraviolet, la
limite de série valant $4/R_{\infty} \simeq 370$ nm. Les seules raies visibles sont donc les **cinq raies** $H_{\alpha},...,H_{\varepsilon}$
**du tableau**, correspondant à $n_{i} = 3$ à $7$. $\square$

$E$
états de diffusion (électron libre)
$n = 4,5,n.n.\rightarrow.=\infty3 0$

$n = 2$

$n = 1 -E_{0} \simeq -13$ eV
**Lyman Balmer Paschen**
UV visible IR
$\lambda_{0} \leqslant 120$ nm $400$– $660$ nm $\lambda_{0} \geqslant 830$ nm

Figure 2: Diagramme des niveaux $E_{n} = -E_{0}/n^{2}$ et localisation spectrale des trois premières séries.
Le resserrement des niveaux en $1/n^{2}$ explique que la série $n_{f} = 1$ soit rejetée dans l'UV et les séries
$n_{f} \geqslant 3$ dans l'IR : seule la série $n_{f} = 2$ tombe dans le visible.

**Commentaire du correcteur.** C'est la question la plus longue de la partie I, et la plus facile à
bâcler. Trois points de vigilance. Premièrement, le sens des inégalités : $1/\lambda_{0}$ majoré donne $\lambda_{0}$ minoré,
et l'inversion est la source d'erreur numéro un — il faut écrire l'encadrement sur $1/\lambda_{0}$ d'abord, et
n'inverser qu'à la toute fin. Deuxièmement, il faut justifier la monotonie en $n_{i}$ avant d'affirmer où se
trouve l'extremum : « le minimum est atteint pour $n_{i} = 2$ » sans justification est une affirmation,
pas une démonstration. Troisièmement, l'énoncé écrit $\lambda_{0} \leqslant \lambda_{max}$ dans le premier cas et $\lambda_{0} \geqslant \lambda_{min}$
de( $4$ sat $0$ n $0$ bs–ol $8$ ne $00$ sdeencomsing)dn:a;llaeerncoetnnocuulutneseiordingeumeeniu-dlriéglpnaeens.edEc,onenfitdnle,eobtnaobrgnlaeeagunne'desàetld'péoannsonnaecrttéel,eidsnotbenotr(nillaefsdaedurudnrivaèiirsteib $n$ rl $a^{i}$ ei $\rightarrow$ equese $\infty$ tl'à)o,n $4$ c $0$ eu $0$ tqinluims'iel,

confirme le choix.

## II. Le modèle de Bohr pour l'atome d'hydrogène

**II.A. Énergie potentielle effective**

**Question 6**

**Stratégie.** La force est newtonienne attractive. On l'écrit en coordonnées sphériques, on utilise la
définition de l'énergie potentielle ( $\delta W = -dE_{p}$), et on fixe la constante d'intégration par la condition
$E_{p} \rightarrow 0$ quand $r \rightarrow \infty$.
**Rédaction.** Le noyau, de charge $+e$ et fixe en $O$, crée en $M$ le champ $E\vec = \frac{e}{4\pi\epsilon_{0}r^{2}}\vec{u}_{r}$. La force subie

par l'électron, de charge $-e$, vaut donc

$F\vec = -eE\vec = -\frac{e^{2}}{4\pi\epsilon_{0}r^{2}} \vec{u}_{r},$

force centrale attractive ( $F\vec$ dirigée vers $O$), définie pour $r > 0$. Son travail élémentaire, avec $dO\vec M =$
$dr \vec{u}_{r} + r d\theta \vec{u}_{\theta} + ...$, est

$\delta W = F\vec \cdot dO\vec M = -\frac{e^{2}}{4\pi\epsilon_{0}r^{2}} dr = -d\bigl(\frac{e^{2}}{4\pi\epsilon_{0}r}\bigr)\times (-1) = -d\bigl(-\frac{e^{2}}{4\pi\epsilon_{0}r}\bigr).$

La force est donc conservative, d'énergie potentielle $E_{p}(r) = -\frac{e^{2}}{4\pi\epsilon_{0}r} +Cte$. La condition $E_{p}(r) \rightarrow 0$

quand $r \rightarrow +\infty$ impose $Cte = 0$ :
$E_{p}(r) = -\frac{e^{2}}{4\pi\epsilon_{0}r}$

$\square$

**Commentaire du correcteur.** Question de cours (PCSI, interaction newtonienne), à traiter en
cinq lignes. Le seul vrai piège est le signe : deux charges de signes opposés s'attirent, l'énergie
potentielle est donc négative et croissante avec $r$, ce que l'expression obtenue vérifie. Un candidat
qui écrit $E_{p} = +e^{2}/(4\pi\epsilon_{0}r)$ construira en question 8 une énergie potentielle effective sans minimum,
donc sans orbite circulaire, et perdra toute la partie II : cela vaut la peine de contrôler le signe par
un argument physique (« l'électron est lié, donc il faut fournir de l'énergie pour l'éloigner »). Point
qdueoviiglailacnoncest:anl'téenorensctéeiamrbpiotsreailr'eo.rigine des énergies en $r \rightarrow \infty$ — il faut le dire explicitement, sans

**Question 7**

**Stratégie.** Théorème du moment cinétique en $O$, point fixe d'un référentiel galiléen. La force étant
centrale, son moment est nul. Le caractère plan s'en déduit par un argument d'orthogonalité, en
traitant à part le cas dégénéré $\vec{s} = \vec0$.
**Rédaction.** L'électron est un point matériel de masse $m_{e}$, soumis à la seule force $F\vec$ de la question 6.
Le référentiel d'étude est galiléen et $O$ y est fixe : le théorème du moment cinétique en $O$ s'applique
et donne $\bigl( \bigr)$
$\frac{d\vec s}{dt} = \mathcal{M}\vec O(F\vec) = \vec{r} \wedge F\vec = r \vec{u}_{r} \wedge -\frac{e^{2}}{4\pi\epsilon_{0}r^{2}}\vec{u}_{r} = \vec0,$

car le produit vectoriel de deux vecteurs colinéaires est nul. Donc

$\vec{s} = \vec{r} \wedge \vec{p} = -C\rightarrow te$

Caractère plan. Par construction du produit vectoriel, $\vec{r} \cdot \vec{s} = \vec{r} \cdot (\vec{r} \wedge \vec{p}) = 0$ à chaque instant.

Cas $\vec{s} /= \vec0$ (cas général) : $\vec{s}$ étant un vecteur constant, non nul, la relation $\vec{r} \cdot \vec{s} = 0$ signifie que
p$-O-$ l $M$ a $\rightarrow$ n,aeptpcaertpielannt àcotnotuietnitns $O$ ta.nt au plan fixe passant par $O$ et orthogonal à $\vec{s}$. Le mouvement est donc

Cas dégénéré $\vec{s} = \vec0$ : alors $\vec{r}$ et $\vec{p}$ sont colinéaires à chaque instant. La vitesse est radiale, le
mouvement est rectiligne le long d'une droite fixe passant par $O$ (chute directe sur le noyau, ou fuite
radiale) ; il est encore contenu dans un plan passant par $O$, mais celui-ci n'est plus déterminé de
manière unique. Ce cas est exclu de la suite, où l'on divisera par $s$. $\square$

$\vec{s} = \vec{r} \wedge \vec{p}$

**constant** $\vec{p}$

$M$, $m_{e}$, $-e$

$O$, $+e \vec{r} F\vec$

**plan fixe** $\perp \vec{s}$**, passant par** $O$

Figure 3: Conservation du moment cinétique : $\vec{s}$ est un vecteur fixe, et $\vec{r} \cdot \vec{s} = 0$ confine $M$ au plan
passant par $O$ orthogonal à $\vec{s}$.

**Commentaire du correcteur.** Question de cours, mais dont la rédaction sépare les copies. Trois
exigences que l'on attend explicitement : (i) nommer le théorème et vérifier ses hypothèses — référentiel galiléen, point $O$ fixe dans ce référentiel (c'est l'énoncé qui pose le noyau fixe, il faut s'en
servir) ; (ii) justifier le caractère plan par $\vec{r} \cdot \vec{s} = 0$ et par la constance de $\vec{s}$ : le seul fait que $\vec{r} \perp \vec{s}$
ne suffit pas, c'est la fixité de la direction de $\vec{s}$ qui fait le plan ; (iii) mentionner que le plan contient
$O$, ce que l'énoncé demande expressément et que l'on oublie souvent. Le cas $\vec{s} = \vec0$ mérite une ligne
: il n'est pas anecdotique, puisque c'est lui qui autorise, en question 9, la chute sur le noyau.

**Question 8**

**Stratégie.** On écrit l'énergie mécanique en coordonnées polaires, puis on élimine $\dot{\theta}$ au profit de la
constante $s$ : le terme cinétique orthoradial devient une fonction de $r$ seul, que l'on regroupe avec
$E_{p}$. C'est la construction standard de l'énergie potentielle effective.
**Rédaction.** L'électron n'est soumis qu'à la force $F\vec$, conservative (question 6) : son énergie mécanique
$E$ est une constante du mouvement. En coordonnées polaires dans le plan du mouvement, $\vec{v} =$
$r\dot \vec{u}_{r} + r\dot{\theta} \vec{u}_{\theta}$ et, la mécanique étant non relativiste, $\vec{p} = m_{e}\vec{v}$. Alors

$\vec{s} = \vec{r} \wedge \vec{p} = r \vec{u}_{r} \wedge m_{e}(r\dot \vec{u}_{r} + r\dot{\theta} \vec{u}_{\theta}) = m_{e}r^{2}\dot{\theta} \vec{u}_{z} =\Rightarrow s = \Vert\vec{s}\Vert = m_{e}r^{2}\vert\dot{\theta}\vert.$

On en tire, pour $r > 0$, $r^{2}\dot{\theta}^{2} = \frac{s^{2}}{m^{2}r^{2}}$, d'où

$e$
$E = \frac{1}{2}m_{e} \Bigl(r\dot^{2} + r^{2}\dot{\theta}^{2}\Bigr) + E_{p}(r) = \frac{1}{2}m_{e}r\dot^{2} + \frac{s^{2}}{2m_{e}r^{2}} - \frac{e^{2}}{4\pi\epsilon_{0}r}.$

La fonction cherchée existe donc et vaut

$U(r) = \frac{s^{2}}{2m_{e}r^{2}} - \frac{e^{2}}{4\pi\epsilon_{0}r} , r > 0.$

$U$ est appelée énergie potentielle effective : le premier terme, dit barrière centrifuge, n'est pas une
énergie potentielle mais l'énergie cinétique orthoradiale réécrite grâce à la constante $s$. $\square$

**Commentaire du correcteur.** Le point technique est l'élimination de $\dot{\theta}$ : il faut avoir écrit $s =$
$ms$ ce $(^{e}$ mq $ru^{2}$ o $\vert$ i $\dot{\theta}$ dr $\vert$ ueàlneld,apllaoigsdintieisftp)inreéctctléiaodnecnoitmned,posolisonaronentielcaia,slmguébabsirtsiiqtiluutfeaio $m$ un $t_{e}$ e $r$ l' $s^{2}$ at $\dot{\theta}$ vuo(nidrecvosuuigepn. deDeqefuuoexrliccèeom.nAequtpteieè)ng:teic,o'necsoàtn $s$ cn $e^{2}$ epqptuuaiseilcn:otne $U$ rfovnnie'denrstet,

pas l'énergie potentielle de l'électron ; l'appeler ainsi sans le mot « effective » entretient une confusion
que la question 9 sanctionne immédiatement (la « force » associée à $U$ n'existe pas, et pourtant $U$
pilote la dynamique radiale). Enfin, $U$ n'est définie que pour $r > 0$, et la division par $r$ suppose
$r /= 0$ : le préciser est cohérent avec la discussion du cas $\vec{s} = \vec0$ de la question 7.

**Question 9**

**Stratégie.** L'étude est celle, classique en PCSI, d'un mouvement unidimensionnel fictif $r(t)$ dans
le « puits » $U(r)$, avec la contrainte $\frac{1}{2}m_{e}r\dot^{2} = E - U(r) \geqslant 0$ : les états accessibles sont ceux où
$E \geqslant U(r)$, et les bornes du mouvement radial sont les racines de $U(r) = E$. On dérive $U$ pour situer
son unique extremum, on en déduit $r_{c}$, puis $p_{c}$ (l'orbite étant circulaire, $\vec{p} \perp \vec{r}$ donc $p = s/r$) et
$E_{c} = U(r_{c})$.
**Rédaction.** On suppose $s /= 0$.
$U$ En $(r$ fiA$)$ nl $\rightarrow$,lupro $+$ eu. $\infty$ rQ $r$.uQ $>$ anu $0$ da,n $r$ d $\rightarrow r \rightarrow0^{+}+$, $\infty$ le,tleersmdeeucxentterrimfuegseteennd $1$ e$/$ n $rt^{2}$ vle'resm $0$ p,olertseecsounrdleptluersmleentceomuleonmtb:i $U$ en $(r$ e$)$ n $\rightarrow1/0r^{-}$:.

$U^{\prime}(r) = -\frac{s^{2}}{m_{e}r^{3}} + \frac{e^{2}}{4\pi\epsilon_{0}r^{2}} = \frac{1}{r^{3}} \bigl(\frac{e^{2}}{4\pi\epsilon_{0}} r - \frac{s^{2}}{m_{e}}\bigr),$

qui s'annule en changeant de signe (de $-$ à $+$) en un unique point

$2$
$r_{c}(s) = \frac{4\pi\epsilon_{0}s}{m_{e}e^{2}}$

$U$ décroît donc sur $]0,r_{c}[$, croît sur $]r_{c},+\infty[$, et présente en $r_{c}$ un minimum global, strictement négatif.
Valeur du minimum. En posant $A = \frac{e^{2}}{4\pi\epsilon_{0}}$, on a $r_{c} = \frac{s^{2}}{m_{e}A}$ et

$2 2 2 2 2$
$U(r_{c}) = \frac{s^{2}}{2m_{e}} \cdot \frac{m_{e}A}{s^{4}} - A \cdot \frac{m_{e}A}{s^{2}} = \frac{m_{e}A}{2s^{2}} - \frac{m_{e}A}{s^{2}} = -\frac{m_{e}A}{2s^{2}},$

soit
$4 4$
$E_{c}(s) = U(r_{c}) = -\frac{m_{e}e}{2(4\pi\epsilon_{0})^{2}s^{2}} = -\frac{m_{e}e}{32\pi^{2}\epsilon^{2}s^{2}}$

$0$

Impulsion sur l'orbite circulaire. Sur une trajectoire circulaire $r = r_{c}$ est constant, donc $r\dot = 0$ et
$\vec{p} = m_{e}r_{c}\dot{\theta} \vec{u}_{\theta}$ est orthoradial : $s = r_{c}p_{c}$, d'où

$2$
$p_{c}(s) = \frac{s}{r_{c}(s)} = \frac{m_{e}e}{4\pi\epsilon_{0}s}$

$2 2 2 2$
Contrôle : $E_{c} = \frac{p_{c}}{2m_{e}} - \frac{A}{r_{c}} = \frac{m_{e}A}{2s^{2}} - \frac{m_{e}A}{s^{2}} = -\frac{m_{e}A}{2s^{2}}$, cohérent.

Les quatre types d'orbites. La condition $r\dot^{2} \geqslant 0$ impose $E \geqslant U(r)$, donc $E \geqslant E_{c}(s)$ : aucune
trajectoire d'énergie inférieure n'existe. On distingue alors quatre cas (figure ci-dessous), en notant
que les bornes du mouvement radial sont les racines positives de $Er^{2} + Ar - \frac{s^{2}}{2m_{e}} = 0$ (équation

obtenue en multipliant $U(r) = E$ par $r^{2}$), de discriminant $\Delta = A^{2} + \frac{2Es^{2}}{m_{e}}$ :

(a) $E = E_{c}(s)$ : alors $\Delta = 0$, l'unique racine est $r = r_{c}$. Le rayon est constant : la trajectoire est
un **cercle** de rayon $r_{c}(s)$, parcouru à vitesse angulaire constante ( $\dot{\theta} = s/(m_{e}r_{c}^{2})$). C'est l'état
lié d'énergie minimale.
$\sqrt{\Delta} \sqrt{\Delta}$
(b) $E_{c}(s) < E < 0$ : $\Delta \in]0,A^{2}[$, les deux racines $r_{min} = \frac{A -}{2\vert E\vert}$ et $r_{max} = \frac{A +}{2\vert E\vert}$ sont

positives. Le rayon oscille entre ces deux valeurs : le mouvement est **borné** (état lié) et la
trajectoire est une **ellipse** dont $O$ est un foyer, de péricentre $r_{min}$ et d'apocentre $r_{max}$. On note
$r_{min} + r_{max} = A/\vert E\vert = 2a_{ell}$ : l'énergie ne dépend que du demi-grand axe, $E = -A/(2a_{ell})$.

(c) $E = 0$ : une seule racine positive, $r_{min} = \frac{s^{2}}{2m_{e}A} = \frac{r_{c}}{2}$. Le mouvement est **non borné** : l'électron

vient du péricentre $r_{c}/2$ et s'échappe à l'infini, où sa vitesse tend vers $0$. La trajectoire est une
**parabole** (cas limite de diffusion).
$\sqrt{\Delta}$
$2 -A +$
(d) $E > 0$ : $\Delta > A$ , une seule racine positive $r_{min} =$ . Le mouvement est **non borné**,
$\frac{2E}{2E/m_{e}}$
l'électron arrive de l'infini avec la vitesse $v_{\infty} = \surd$ , rebrousse chemin en $r_{min}$ et repart à
l'infini : la trajectoire est une **hyperbole** (état de diffusion). C'est le cas d'un électron ionisé.

$\square$

$U(r)/\vert E_{c}(s)\vert$

barrière centrifuge $\sim s^{2}/2m_{e}r^{2}$
$1$

(d)
$0,5$

$\frac{(c)}{1 2 3 4 5}$
$r/r_{c}(s)$
$rmin$ état lié : $r$ oscille $rmax$
$-0,5$ (b)

$U \sim -e^{2}/4\pi\epsilon_{0}r$
$-1$ (a)
$r_{c}$

$1$ F$/$ ig $\rho u_{2}$ r$-$ e 4 $2$:$/\rho$ Énaevregcie $\rho$ p $=$ ote $r$ n$/$ t $r$ ie.llLeeesffqeuctaitvree $U$ ni $($ v $r$ e$)$ a(uexnturancitééssednep $\vert E$ o $i_{c}$ n $\vert$ t,ilalbéssccisosrereesnpounndieténst daeux $r_{c}$ q)u:a $U$ tr$/$ e $\vert E$ t $y_{c}$ p $\vert$ e $=$ s
$c$
d'orbites : **(a)** $E = E_{c}$, cercle ; **(b)** $E_{c} < E < 0$, ellipse ; **(c)** $E = 0$, parabole ; **(d)** $E > 0$, hyperbole.
Aucune trajectoire n'existe sous $E = E_{c}$.

**Commentaire du correcteur.** C'est la question pivot de la partie II : tout le reste (Q10, Q11, Q12)
en découle mécaniquement. Cinq points de vigilance. Un : le tracé doit faire apparaître les trois traits
c $0a_{-}$ ra;cuténreisctioquurebse—qudiivteenrgdenvceersen $0_{+}+\infty$ traphiotuurn $r$ e $\rightarrow$ er $0$ r $e^{+}$ u,rmdienismigunme nenégqautiefstuinoinqu6e.,Daseyumx p:t«otequhaotrriezotnytpaeles

d'orbites » impose de compter le cas $E = 0$ séparément — beaucoup de copies n'en verront que trois
(circulaire, liée, libre). Trois : la nature elliptique/parabolique/hyperbolique est admise au niveau
PCSI (le programme affirme le caractère elliptique des états liés sans étude géométrique) ; il faut
donc l'énoncer comme résultat de cours, sans tenter une démonstration hors programme (formule
des coniques, vecteur de **Runge**- **Lenz**). Quatre : pour $p_{c}$, l'argument doit être « $r\dot = 0$ donc $\vec{p}$ est
orthoradial donc $s = r_{c}p_{c}$ » ; partir du principe fondamental de la dynamique en projection radiale
( $m_{e}v^{2}/r_{c} = e^{2}/4\pi\epsilon_{0}r_{c}^{2}$) fonctionne aussi, et donne le même résultat, mais n'exploite pas la courbe
demandée. Cinq : ne pas oublier de vérifier la cohérence $E_{c} = U(r_{c})$ par un calcul indépendant —
c'est deux lignes, et cela protège d'une erreur de facteur $2$ qui se propagerait jusqu'à la question 11.

**II.B. L'hypothèse de quantification de Bohr**

**Question 10**

**Stratégie.** Traduire littéralement la règle énoncée : le périmètre de l'orbite circulaire contient exactement $n$ longueurs d'onde de De Broglie. Puis utiliser $s = r p$ (valable sur une orbite circulaire,
question 9).
**Rédaction.** La règle de **Bohr** s'écrit, pour une trajectoire circulaire de rayon $r(s)$,

$2\pi r(s) = n\lambda = n \frac{h}{p(s)}, n \in \mathbb{N}^{\ast}.$

Or sur une orbite circulaire $\vec{p}$ est orthoradial, donc $s = r(s)p(s)$. En multipliant la relation précédente
par $p(s)/2\pi$ :
$r(s)p(s) = \frac{nh}{2\pi} =\Rightarrow s = \frac{nh}{2\pi} = n\hslash , n \in \mathbb{N}^{\ast}.$

Le moment cinétique est donc quantifié, par multiples entiers de $\hslash = h/2\pi$. $\square$

$m_{e}$, $-e$

$r(s)$
$O$

$2\pi r(s) = n\lambda$ avec $n = 5$ : l'onde se referme sur elle-même

Figure 5: Condition de **Bohr** : l'onde de **De Broglie** associée à l'électron doit se raccorder à ellemême après un tour, ce qui impose un nombre entier de longueurs d'onde sur le périmètre ( $n = 5$
ici). Les traits gris marquent les $n$ ventres.

**Commentaire du correcteur.** Question courte mais où deux erreurs sont faciles. La première est
de confondre $h$ et $\hslash$ : l'énoncé demande le lien « entre $s$, $n$ et la constante de **Planck** », la réponse
attendue est $s = nh/2\pi$, et l'écrire $s = nh$ décale d'un facteur $2\pi$ toutes les questions 11 et 12. La
seconde est d'oublier de justifier $s = rp$ : cette égalité n'est vraie que parce que la trajectoire est
circulaire ( $\vec{p} \perp \vec{r}$) ; en général $s = \Vert\vec{r} \wedge \vec{p}\Vert = rpsin\alpha$. Point de vigilance conceptuel : il s'agit d'un
postulat, pas d'une démonstration ; l'énoncé le dit (« règle arbitraire »), et il est de bonne méthode
de le rappeler — c'est précisément le caractère ad hoc de cette règle qui fera abandonner le modèle.

**Question 11**

**Stratégie.** Substituer $s = nh/2\pi$ dans les trois expressions établies en question 9, puis comparer la
forme obtenue pour $E_{c}(n)$ à la relation (2).

**Rédaction.** Avec $s = \frac{nh}{2\pi}$, donc $s^{2} = \frac{n^{2}h^{2}}{4\pi^{2}}$ :

$2 2 2$
$r_{c}(n) = \frac{4\pi\epsilon_{0}s}{m_{e}e^{2}} = \frac{4\pi\epsilon_{0}}{m_{e}e^{2}} \cdot \frac{n^{2}h^{2}}{4\pi^{2}} =\Rightarrow r_{c}(n) = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}} n$

$2 2 2$
$p_{c}(n) = \frac{m_{e}e}{4\pi\epsilon_{0}s} = \frac{m_{e}e}{4\pi\epsilon_{0}} \cdot \frac{2\pi}{nh} =\Rightarrow p_{c}(n) = \frac{m_{e}e}{2\epsilon_{0}h} \cdot \frac{1}{n}$

$4 4 4$
$E_{c}(n) = -\frac{m_{e}e}{2(4\pi\epsilon_{0})^{2}s^{2}} = -\frac{m_{e}e}{32\pi^{2}\epsilon^{2}} \cdot \frac{4\pi^{2}}{n^{2}h^{2}} =\Rightarrow E_{c}(n) = -\frac{m_{e}e}{8\epsilon^{2}h^{2}} \cdot \frac{1}{n^{2}}$

$0 0$

**Comparaison avec (2).** L'expression obtenue est exactement de la forme $E_{n} = -E_{0}/n^{2}$ postulée
en (2), avec
$4$
$E_{0} = \frac{m_{e}e}{8\epsilon^{2}h^{2}}$

$0$
Le modèle de **Bohr** ne se contente donc pas de reproduire la **forme** en $1/n^{2}$ de la loi empirique : il
**prédit** la valeur de la constante $E_{0}$ à partir des seules constantes fondamentales. Vérifions-la :

$E_{0} = \frac{9,1 \times 10^{-31} \times (1,6 \times 10^{-19})^{4}}{8 \times (8,9 \times 10^{-12})^{2} \times (6,6 \times 10^{-34})^{2}} = \frac{9,1 \times 10^{-31} \times 6,55 \times 10^{-76}}{2,76 \times 10^{-88}} \simeq 2,16 \times 10^{-18} J,$

soit $E_{0} \simeq 2,16\times10^{-18}/1,6\times10^{-19} \simeq 13,5$ eV, à comparer aux $13$ eV extraits du graphe expérimental
en question 3. L'écart, de $4\%$, est exactement celui qu'induit l'incertitude de lecture de l'ordonnée à
l'origine sur la figure 1 : lire $b = 2,7$ ou $2,8 \mu m^{-1}$ donne respectivement $13,0$ ou $13,4$ eV. Le modèle
prédit donc la constante mesurée à la précision du relevé graphique près : c'est son succès décisif. $\square$

**Commentaire du correcteur.** La difficulté est uniquement calculatoire : il faut mener trois substitutions sans se tromper de puissance de $2\pi$. Deux garde-fous peu coûteux. Homogénéité : $r_{c}(n)$
doit être une longueur ; on peut le vérifier en remarquant que $\epsilon_{0}h^{2}/(m_{e}e^{2})$ a bien la dimension
d'une longueur puisque $e^{2}/(4\pi\epsilon_{0}r)$ est une énergie et $h^{2}/(m_{e}r^{2})$ aussi. **Monotonie** : $r_{c}$ croît en $n^{2}$, $p_{c}$
décroît en $1/n$, $E_{c}$ croît (vers $0^{-}$) en $1/n^{2}$ — les trois comportements sont physiquement cohérents
(orbites hautes = grandes, lentes, peu liées). Point de vigilance : l'énoncé demande explicitement de
« comparer à la relation (2) » ; répondre par les trois formules sans revenir à $E_{0}$ et sans la confronter
à la question 3 laisse la question à moitié faite, alors que c'est là que se joue tout l'intérêt du sujet.

**Question 12**

**Stratégie.** $r_{c}(n)$ croît strictement avec $n$ ; le rayon minimal est donc obtenu pour la plus petite
valeur admissible, $n = 1$ (l'énoncé impose $n$ entier **non nul**).
$2 2 \ast$
**Rédaction.** La suite $n \mapsto r_{c}(n) = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}}n$ est strictement croissante sur $\mathbb{N}$ ; son minimum est

atteint en $n = 1$ :
$2$
$r_{c,min} = r_{c}(1) = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}}$

Numériquement,

$r_{c,min} = \frac{8,9 \times 10^{-12} \times (6,6 \times 10^{-34})^{2}}{3,14 \times 9,1 \times 10^{-31} \times (1,6 \times 10^{-19})^{2}} = \frac{8,9 \times 10^{-12} \times 4,4 \times 10^{-67}}{7,3 \times 10^{-68}} \simeq 5 \times 10^{-11} m$

(un seul chiffre significatif, comme demandé).
**Commentaire physique.** Cette longueur, le **rayon de Bohr**, vaut $0,5$ Å: c'est très exactement
l'ordre de grandeur admis pour la taille d'un atome (quelques dixièmes de nanomètre), que l'on

retrouve par ailleurs dans les distances interatomiques des solides — on le vérifiera à la question 22.
Le modèle apporte donc, en plus du spectre, la bonne échelle de longueur, sans aucun paramètre
ajustable. Surtout, il répond à une objection majeure de la physique classique : l'existence d'un rayon
minimal interdit à l'électron de tomber sur le noyau. En électromagnétisme classique, une charge
accélérée rayonne, perd de l'énergie, et devrait spiraler vers le noyau en une fraction de nanoseconde
; la quantification de $s$ gèle cette catastrophe en imposant un état fondamental. C'est un progrès
considérable — mais obtenu par un postulat extérieur à la théorie, ce qui explique l'abandon du
modèle au profit de l'équation de **Schrödinger** (partie III). $\square$

**Commentaire du correcteur.** Deux pièges. Le premier est de répondre $n = 0$ : l'énoncé de la
question 10 précise $n \in \mathbb{N}^{\ast}$, et $n = 0$ donnerait $s = 0$, donc le cas dégénéré écarté en question
7 (chute rectiligne sur le noyau) — il vaut la peine de le dire, car cela relie proprement les deux
extrémités de la partie II. Le second est de se contenter du calcul : la question dit « commenter »,
ce qui appelle deux éléments — la comparaison à la taille connue d'un atome, et l'interprétation
(stabilité de l'atome). Une copie qui produit $5\times10^{-11}$ m sans un mot d'interprétation laisse la moitié
de la question. Point de vigilance numérique : l'énoncé demande un seul chiffre significatif ici, alors
qu'il en demandait deux ailleurs ; suivre la consigne locale.
## III. Ondes de matière en physique microscopique

**III.A. États quantiques stationnaires**

**Question 13**

**Stratégie.** Quatre sous-questions enchaînées. L'interprétation probabiliste donne le sens de l'intégrale ; le caractère sans dimension d'une probabilité donne la dimension de $\Psi$ ; l'injection de la
forme $\Psi = (x)e^{-i\omega t}$ dans (4) donne à la fois l'équation vérifiée par $\psi$ et la relation $E = \hslash\omega$.
$\frac{\psi}{.}$

**Rédaction**
(a) Interprétation. Le domaine $\mathscr{D}$ est un cylindre d'axe $(Ox)$ et de section $S$ ; la tranche comprise
dàenelt'prineros $x$ tbaeantbti $x$ l $t$ i $+$.té $d$ Pd $x$ aerapaprdoédsuiertnivvcoietléu:,m $\vert\Psi$ e $(xS,dt)x\vert.^{2}S$ Le $d$ p $x$ oessttullaatpdreob **B** a **o** b **r** ili **n** téiddeenttrifiouev $\vert^{\frac{\Psi}{er}}($ l $x$ a$,t$ p$)$ a $\vert^{2}$ rtàicuunleeddaennssicteétvteolturmaniqchuee

$\int_{\mathscr{D}} \vert\Psi(x,t)\vert^{2} S dx =$ **probabilité de trouver la particule dans** $\mathscr{D}$ **à l'instant** $t,$

qui vaut $1$ si $\mathscr{D}$ est tout le domaine accessible (condition de normalisation).
(b) Dimension. Une probabilité est sans dimension, donc $[\vert\Psi\vert^{2} ] \times L^{2} \times L = 1$, soit

$[\Psi] = L^{-3/2} (\Psi$ en $m^{-3/2}).$

(c) Équation vérifiée par $\psi$. Avec $\Psi(x,t) = (x)e$ , on a $\frac{\Psi}{\partial t} = -i\omega\Psi$ et $\frac{\partial^{2}}{\partial}\frac{\Psi}{x^{2}} = \psi (x)e$ .
$-_{i\omega t} \partial \prime_{\prime} -_{i\omega t}$
$-_{i\omega}\frac{\psi}{t,}$
En reportant dans (4) et en simplifiant par $e$ qui ne s'annule jamais :

$i\hslash(-i\omega)\psi = \hslash\omega \psi = E \psi$ et $- \frac{\hslash^{2}}{2m}\psi^{\prime\prime} + V (x)\psi = E\psi.$

La première égalité, valable pour tout $x$ et $\psi$ non identiquement nulle, impose $E = \hslash\omega$. La seconde
est l'équation cherchée :
$\psi^{\prime\prime}(x) + \frac{2m}{\hslash^{2}}\bigl(E - V (x)\bigr)\psi(x) = 0$

(équation de **Schrödinger** stationnaire, linéaire du second ordre à coefficients non constants).

(d) Énergie de la particule.
$E = \hslash\omega = \frac{h\omega}{2\pi} = h\nu$

— la même relation de **Planck**- **Einstein** qu'à la question 1, mais appliquée cette fois à une onde
de matière. $\square$

**Commentaire du correcteur.** Question de cours en quatre volets, à traiter vite pour garder du
temps sur III.C et III.D. Trois points de vigilance. Un : la dimension. L'erreur classique est de
répondre $L^{-1/2}$ en oubliant que le problème, « unidimensionnel » par ses variables, décrit un objet
réellement tridimensionnel de section $S$ — c'est précisément pourquoi l'énoncé fait figurer $S$ dans
l'intégrale, et il faut s'en apercevoir. Deux : la simplification par $e^{-i\omega t}$ doit être justifiée (module $1$,
jamais nul) ; c'est une ligne, mais c'est la seule qui autorise à séparer les variables. Trois : l'équation
(4) de l'énoncé comporte deux égalités enchaînées ; il faut les exploiter toutes les deux — la première
donne $E = \hslash\omega$, la seconde l'équation différentielle. Beaucoup de copies n'en utilisent qu'une et «
perdent » $E = \hslash\omega$, dont la question 14 aura besoin.

**Question 14**

**Stratégie.** Avec $V = V_{0}$ constant, l'équation devient linéaire à coefficients constants : on résout
par l'équation caractéristique, dont la nature des racines (imaginaires pures ou réelles) décide entre
propagation et atténuation.
**Rédaction.** Pour $V (x) = V_{0}$, la question 13 donne $\psi^{\prime\prime} + \frac{2m}{\hslash^{2}}(E - V_{0}) = 0$, équation linéaire du
$\frac{\psi}{2}$
second ordre à coefficients constants, d'équation caractéristique $X^{2} = -\frac{m(E - V_{0})}{\hslash^{2}}$.

(a) Condition de propagation. Deux cas, selon le signe de $E - V_{0}$ (on écarte le cas $E = V_{0}$, pour
lequel $\psi$ est affine, donc non bornée ou constante) :
• si $E < V_{0}$, $X = \pm\kappa$ avec $\kappa = /\hslash$ réel : les solutions sont des exponentielles réelles
$\sqrt{2m(V_{0} - E)}$
$e^{\pm\kappa x}$, évanescentes, sans propaga
$\frac{tion ;}{2m(E - V_{0})}$
• si $E > V_{0}$, $X = \pm ik$ avec $k = \surd /\hslash$ réel : les solutions sont sinusoïdales, d'amplitude
constante.
Il y a donc propagation sans atténuation si et seulement si

$E > V_{0},$ c'est-à-dire $K = E - V (x) > 0.$

(b) Forme générale et longueur d'onde. Pour $E > V_{0}$,

$\sqrt{2m(E - V_{0})}$
$\psi(x) = Ae^{ikx} + B e^{-ikx}, k =$
$\hslash$

$(_{\frac{A}{es}},_{\frac{B}{x}}) \in \mathbb{C}^{2}$. La fonction d'onde complète, $\frac{\Psi}{ê} = e^{-i\omega t}$, superpose donc une onde progressive vers
$\frac{\psi}{lo}$
l croissants et une onde régressive, de m me ngueur d'onde

$\lambda = \frac{2\pi}{k} = \frac{\hslash}{\surd}_{\frac{2\pi}{2m(E - V_{0})}} = \frac{h}{2m(E - V_{0})}$
$\surd$

(c) Impulsion. Pour un sens unique de propagation, disons vers les $x$ croissants, $B = 0$ et
$\Psi = Ae^{i(kx-\omega t)}$. La relation de **De Broglie** (1) donne alors

$\sqrt{2mK}\surd$
$p = \frac{h}{\lambda} = \hslash k = 2m(E - V_{0}) =$

(d) Comparaison au cas classique. L'égalité précédente s'inverse en $K = \frac{p^{2}}{2m}$ : c'est exactement

la relation classique entre énergie cinétique et quantité de mouvement d'un point matériel non
relativiste. La réponse est donc **oui**. Ce n'est pas une coïncidence : l'équation (4) a précisément été
construite pour que l'onde plane $e^{i(kx-\omega t)}$, associée par $\lambda = h/p$ et $E = \hslash\omega$ à une particule libre, en
soit solution. $\square$

$\sqrt{2mK}$
$Re(\psi) E > V0$ **: propagation,** $\lambda = h/ Re(\psi) E < V0$ **: onde évanescente**
$\lambda$

$e^{-\kappa x}$
$x x$

Figure 6: Nature des solutions de l'équation de **Schrödinger** stationnaire dans un potentiel constant
: le signe de $K = E -V_{0}$ décide entre propagation (à gauche) et atténuation exponentielle (à droite,
base de l'effet tunnel).

**Commentaire du correcteur.** Question de cours, mais dont la première sous-question est plus
subtile qu'elle n'en a l'air : « propagation sans atténuation » doit être discuté à partir de la nature
des racines de l'équation caractéristique, pas asséné. Le cas limite $E = V_{0}$ mérite une ligne, ne
serait-ce que pour l'écarter. Piège de notation : ne pas confondre $\lambda$ (onde de matière) et $\lambda_{0}$ (onde
électromagnétique) — l'énoncé insiste dès la page 1 sur cette distinction, et une confusion ici rendrait
la partie III.C incohérente. Enfin, la dernière sous-question appelle une réponse argumentée : dire «
oui » sans écrire $K = p^{2}/2m$ ne montre rien. On peut ajouter, en une phrase, que cet accord cesse
en régime relativiste, où $E^{2} = p^{2}c^{2} + m^{2}c^{4}$ — mais c'est hors programme et l'énoncé ne le demande
pas.

III.B. Ondes stationnaires et états liés

Question 15

**Stratégie.** Comparer les deux conditions dans les mêmes termes : combien de longueurs d'onde
tiennent dans la « longueur » du système, et quelle contrainte physique l'impose.
**Rédaction.** Les deux conditions quantifient $\lambda$, mais elles ne sont pas de même nature.
Figure 4 (segment). $\frac{\Psi}{a}$ s'annule en $x = 0$ et $x = \ell$ : ce sont deux nœuds imposés. Une onde
stationnaire sinusoïdale des nœuds espacés de $\lambda/2$ ; en comptant $n + 1$ nœuds en tout (dont les
deux extrémités), il y a $n$ intervalles, d'où

$\ell = n\frac{\lambda}{2}, n \in \mathbb{N}^{\ast}.$

Figure 3 (orbite de **Bohr**). La condition est $2\pi r = n\lambda$ : le périmètre contient un nombre entier de
longueurs d'onde entières, et non de demi-longueurs d'onde. Aucune position n'est un nœud imposé
; la contrainte vient de ce que l'onde, parcourant une boucle fermée, doit se raccorder à elle-même
après un tour (condition de périodicité).
Conclusion. **Non, les deux conditions ne sont pas identiques.** Elles diffèrent par un facteur
$2$ dans le décompte ( $\lambda/2$ contre $\lambda$) et, plus profondément, par leur origine physique : condition aux
limites (annulation aux bords d'un système ouvert) dans un cas, condition de périodicité (système
refermé sur lui-même, sans bord) dans l'autre. Elles ne coïncident que sur un point : toutes deux ne
sélectionnent qu'un ensemble discret de valeurs de $\lambda$, donc de $p$, donc de $E$. $\square$

**Commentaire du correcteur.** Question courte, entièrement qualitative, et pourtant discriminante
: elle demande de comparer deux modèles, exercice que l'on travaille peu. La réponse « oui, ce sont
deux ondes stationnaires » est trop rapide et sera comptée fausse : le décompte diffère ( $n\lambda/2$ contre
$n\lambda$). L'argument décisif à écrire est celui des nœuds : sur un cercle, l'onde de **Bohr** n'a aucune raison
d'avoir un nœud en un point particulier, alors que le segment en impose deux. Point de vigilance sur
le comptage des nœuds de la figure 4 : l'énoncé dit « $n-1$ nœuds entre les extrémités, soit $n+1$ en
tout » ; c'est bien $n$ intervalles de longueur $\lambda/2$, et l'erreur $\pm1$ sur ce comptage se paie directement
en question 16.

**Question 16**

**Stratégie.** Deux voies équivalentes : (i) partir de $\ell = n\lambda/2$ et de $p = h/\lambda$, puis $E = p^{2}/2m$ ; (ii)
résoudre l'équation de la question 13 avec les conditions aux limites. L'énoncé demande de « déduire
de l'équation (4) », on suit donc la seconde voie, plus rigoureuse, en contrôlant par la première.
**Rédaction.** Sur le segment, $V (x) = 0$ et $E > 0$ (sinon, d'après la question 14, est une combinaison
$\frac{\psi}{e i}$
d'exponentielles réelles, qui ne peut s'annuler en deu $\surd$ x points distincts sans êtr dentiquement nulle).
La question 13 donne donc $\psi^{\prime\prime} + k^{2}\psi = 0$ avec $k = 2mE/\hslash$, d'où

$\psi(x) = Asin(kx) + B cos(kx).$

Conditions aux limites. $\psi(0) = 0$ impose $\frac{B}{et}= 0$. Alors $\psi(\ell) = \frac{A}{e l}sin(k\ell) = 0$ ; comme $\frac{A}{m} /= 0$ (sinon
$\equiv 0$, la particule n'existerait nulle part la normalisation d a question 13 serait i possible), il
$\frac{\Psi}{vi}$
ent $sin(k\ell) = 0$, soit
$k\ell = n\pi, n \in \mathbb{N}^{\ast}$

( $n = 0$ redonnerait $\equiv 0$, et $n < 0$ ne fournit pas de nouvelle solution, $sin$ étant impaire : le
$\frac{\psi}{r}$
changement $n \rightarrow -n$ evient à changer $A$ en $-A$). Donc $k = n\pi/\ell$, puis

$E_{n} = \frac{\hslash^{2}k^{2}}{2m} = \frac{h^{2}}{8\pi^{2}m} \cdot \frac{n^{2}\pi^{2}}{\ell^{2}} =\Rightarrow E_{n} = \frac{n^{2}h^{2}}{8m\ell^{2}} , n \in \mathbb{N}^{\ast}.$

Contrôle par la question 15 : $\lambda = 2\pi/k = 2\ell/n$ redonne bien $\ell = n\lambda/2$, et $E = p^{2}/2m =$
$(h/\lambda)^{2}/2m = n^{2}h^{2}/(8m\ell^{2})$. Les deux voies concordent.
L'énergie est donc quantifiée, et l'énergie minimale $E_{1} = h^{2}/(8m\ell^{2})$ est non nulle : c'est l'énergie
de confinement, conséquence directe de l'inégalité de **Heisenberg** spatiale ( $\Delta x \sim \ell$ impose $\Delta p \gtrsim$
$\hslash/\ell$). $\square$

$E$
$n = 3$
$E_{3} = 9E_{1}$

$V = +\infty V = +\infty$

$n = 2$
$E_{2} = 4E_{1}$

$n = 1$
$E_{1}$
$\frac{V = 0}{\ell} x$

Figure 7: Trois premiers états liés du segment : $n \propto sin(n\pi x/\ell)$ tracée au niveau de son énergie
$2 2 2 \frac{\psi}{n}$
$E_{n} = n h /(8m\ell )$. Les niveaux s'écartent quand croît, contrairement à ceux de l'hydrogène (figure
des niveaux, partie I).

**Commentaire du correcteur.** Question de cours dont la rédaction complète demande trois justifications que l'on saute volontiers : (i) $E > 0$, sans quoi la solution exponentielle réelle ne peut
satisfaire les deux conditions aux limites ; (ii) $\frac{A}{e} /= 0$, sans quoi la solution est nulle et non normalisable ; (iii) $n \geqslant 1$ et non $n \geqslant 0$. Chacune st une ligne, et leur absence est ce qui distingue
une « bonne » copie d'une copie « juste ». Piège de méthode : l'énoncé demande de déduire $E_{n}$ de
l'équation (4) ; le raccourci $\ell = n\lambda/2$ puis $E = p^{2}/2m$ donne le bon résultat mais ne répond pas à
la question posée — le garder comme contrôle, comme ci-dessus. Attention enfin à la dépendance :
$E_{n} \propto n^{2}/\ell^{2}$, et l'erreur $E_{n} \propto n^{2}/\ell$ ou $\propto n/\ell^{2}$ se détecte par homogénéité en une seconde.

**Question 17**

**Stratégie.** On inverse la relation de la question 16 appliquée à $\Delta E = E_{2} - E_{1}$. Puis on compare
la longueur obtenue aux échelles connues de la physique microscopique pour identifier la situation
physique.
**Rédaction.** D'après la question 16, avec $m = m_{n}$ (masse du neutron),

$\Delta E = E_{2} - E_{1} = (2 - 1 )\frac{h^{2}}{8m_{n}\ell^{2}} = \frac{3h^{2}}{8m_{n}\ell^{2}} =\Rightarrow \ell = h \frac{3}{8m_{n} \Delta E}$
$2 2 \surd$

Application numérique. $\Delta E = 30 MeV = 30 \times 10^{6} \times 1,6 \times 10^{-19} = 4,8 \times 10^{-12}$ J. Alors

$-_{27} -_{12} -_{38} \sqrt{4,6 \times 10^{37}} 1_{8}$
$8m_{n}\Delta E = 8\times1,7\times10 \times4,8\times10 = 6,5\times10 , \frac{3}{6,5 \times 10^{-38}} = \surd = 6,8\times10 ,$

d'où
$\ell = 6,6 \times 10^{-34} \times 6,8 \times 10^{18} \simeq 4,5 \times 10^{-15} m$

Commentaire. $\ell \simeq 4,5$ fm est l'ordre de grandeur du **rayon d'un noyau atomique** (quelques
fermis, $10^{-15}$ m). La situation décrite est donc celle d'un **nucléon confiné dans un noyau**, et l'écart
de $30$ MeV entre niveaux est bien de l'ordre des énergies de la physique nucléaire — à comparer aux
quelques électronvolts de l'atome (partie I) : le rapport des énergies vaut $30\times10^{6}/13 \simeq 2\times10^{6}$. C'est
bien la dépendance $E \propto 1/(m\ell^{2})$ qui est à l'œuvre : diviser la taille par $5\times10^{-11}/4,5\times10^{-15} \simeq 10^{4}$
multiplie l'énergie par $\sim 10^{8}$, que la masse du nucléon ( $m_{n} \simeq 1,9 \times 10^{3} m_{e}$) ramène à $\sim 7 \times 10^{4}$. Le
compte ne tombe donc qu'à quelques dizaines près, ce qui est normal : les deux confinements ne sont
pas de même nature (puits infini ici, attraction coulombienne là), et seule l'échelle — MeV contre
eV — a valeur d'argument. L'interaction qui confine le neutron n'est ni électrostatique (le neutron
est neutre) ni gravitationnelle (bien trop faible) : c'est l' **interaction forte**, de très courte portée
( $\sim 1$ fm), qui lie les nucléons entre eux. $\square$

**C** llee **o** fca **m** ocmt **m** emu **e** re **n** n $1$ **t** t $0$ **a** $a^{6}$ **i** ir **r** ee **e** ta **d** lbe **u** sfua **c** rc **o** dtee **r** u. **re** rD **c** $1$ e **t**$,$ u $6$ **e** x **u** $\times$ **r**: $1$**.** $\Delta0T^{-}Er^{1}o^{9}=$ is; l $E$ p'oièug$-$ bels $E$ i,ertofdauéisctaéalvepiptleaabrraléeîsstu.rletUalnet df:aelcattrecouoirnsv $3$ oe,rrdpsraieossn $4$ dMeniegV $1$ ra; $\rightarrow$ ncd'eejusotrullee'te,rrareevnuedcr

$2 1$
la plus fréquente sur ce type d'estimation. Trois : utiliser $m_{n}$ et non $m_{e}$ — l'énoncé fournit les deux,
et le tableau de données contient toujours des valeurs qui ne servent pas. Sur le fond, la question
dit « commenter en précisant la situation physique décrite et la nature de l'interaction » : ce sont
deux réponses distinctes, et il faut nommer explicitement l'interaction forte (dite aussi interaction
nucléaire forte). Il est honnête d'ajouter que le modèle unidimensionnel à parois infinies est ici très
grossier — un noyau est tridimensionnel et son puits de potentiel est de profondeur finie — mais
qu'il fournit le bon ordre de grandeur, ce qui est tout ce qui est demandé.

**III.C. Ondes progressives et diffraction**

**Question 18**

**Stratégie.** Raisonner sur les conséquences électrostatiques d'une charge accumulée, puis sur la
condition imposée par l'énoncé lui-même : « entre les grilles AB et le cristal, les électrons ne subissent
aucune interaction ». Cette phrase est la clé de la seconde sous-question.

**Rédaction.**
(a) Pourquoi la charge du cristal n'est pas souhaitable. Le faisceau apporte au cristal des électrons,
donc une charge négative $q < 0$ qui, sur un support isolé, ne peut s'écouler et s'accumule. Le cristal
porte alors un potentiel $V_{cr} < 0$ croissant en valeur absolue et crée dans l'espace qui le précède un
champ électrostatique qui repousse les électrons incidents. Trois conséquences rédhibitoires :
• les électrons sont freinés avant d'atteindre le cristal : leur impulsion $p$ à l'impact n'est plus
$\surd$
$2m_{e}eV_{A}$, donc leur longueur d'onde $\lambda = h/p$ n'est plus contrôlée par $V_{A}$ — or c'est exactement la grandeur que l'expérience prétend faire varier de manière connue (figure 7) ;
• les trajectoires sont déviées, donc l'angle $\theta$ n'est plus celui que fixe la géométrie du montage ;
• la charge croissant au cours du temps, l'expérience dérive : deux mesures faites à des instants
différents ne sont plus comparables, et le faisceau finit par être totalement repoussé.
(b) À quoi relier le cristal. L'énoncé impose qu'entre les grilles AB et le cristal les électrons ne
subissent aucune interaction : la région B–cristal doit donc être équipotentielle, ce qui exige

$V_{cristal} = V_{B} = V_{A} :$ il faut relier le cristal aux électrodes A et B, et non à la masse.

En effet, si on le reliait à la masse ( $V = 0$, potentiel de la cathode K), il existerait entre B et le cristal
une différence de potentiel $0 - V_{A} = -V_{A}$ créant un champ retardateur : le théorème de l'énergie
cinétique donnerait pour l'électron un travail $W = (-e)(V_{B} - V_{cristal}) = -eV_{A}$ exactement opposé
à celui gagné entre K et A. L'électron arriverait sur le cristal avec une énergie cinétique nulle —
autrement dit, il n'y arriverait pas. Relié à A et B, le cristal évacue au contraire les électrons reçus
vers le générateur, sans créer de champ parasite. $\square$

$V$
cristal relié à A et B : $E\vec = \vec0$ après B $\checkmark$
$VA$ cristal à la masse :
champ retardateur $\times$

$0$ accélération $x$

K A B cristal

Figure 8: Potentiel électrostatique le long de l'axe du montage. Relier le cristal aux grilles A et B
(trait plein) laisse la zone B–cristal équipotentielle ; le relier à la masse (pointillés) y crée un champ
qui annule exactement l'accélération K–A.

**Commentaire du correcteur.** Question qualitative en apparence, mais qui exige un raisonnement
quantitatif pour trancher la seconde sous-question : c'est le calcul du travail entre B et le cristal
qui montre que la mise à la masse est fatale. Une copie qui répond « à la masse, pour évacuer les
charges » — réflexe naturel en électricité — perd la question. Le fil conducteur à suivre est la phrase
de l'énoncé sur l'absence d'interaction entre AB et le cristal : les rédacteurs de sujet ne mettent pas
ce genre de précision par hasard, et elle vaut consigne. Point de vigilance sur les signes : l'électron
porte la charge $-e$ avec $e > 0$ ; le travail de la force électrique lors d'un déplacement d'un point de
potentiel $V_{1}$ vers un point de potentiel $V_{2}$ vaut $(-e)(V_{1} - V_{2})$, et c'est le sens de cette expression
qu'il faut discuter, pas une intuition.

**Question 19**

**Stratégie.** Théorème de l'énergie cinétique entre K et A, en régime non relativiste, la vitesse initiale
étant négligeable.
**Rédaction.** Entre K (potentiel nul, vitesse initiale négligeable) et A (potentiel $V_{A} > 0$), l'électron
n'est soumis qu'à la force électrique, dont le travail vaut $W = q (V_{K}-V_{A}) = (-e)(0-V_{A}) = +eV_{A} > 0$
: l'électron est bien accéléré, ce qui confirme $V_{A} > 0$. Le théorème de l'énergie cinétique donne

$2 \surd$
$\frac{1}{2}m_{e}v_{A} - 0 = eV_{A} =\Rightarrow v_{A} = \frac{2eV_{A}}{m_{e}}.$

Au-delà de A, l'énoncé garantit qu'aucune interaction n'agit (question 18) : $p$ et $E$ gardent ces
valeurs jusqu'au cristal. Comme $V = 0$ dans cette région, l'énergie $E$ qui figure dans $\Psi_{inc}$ est
purement cinétique. D'où

$\sqrt{2m_{e} eV_{A}}$
$E = eV_{A}$ et $p = m_{e}v_{A} =$

Contrôle : $E = p^{2}/2m_{e}$, conformément à la question 14. $\square$

**Commentaire du correcteur.** Question courte et sûre — à ne pas manquer, car les questions 21 et
22 en dépendent entièrement. Deux points de vigilance. Un : le signe du travail. La charge étant $-e$,
l'accélération vers les potentiels croissants peut surprendre ; il faut écrire $W p_{art} - é_{e})$
$\surd \surd_{\frac{= q(V_{dé}}{2m_{e}V_{A}}} \surd_{\frac{V_{arriv}}{2m_{e}e}}$
et conclure, plutôt que de se fier à une image. Deux : $p = 2m_{e}eV_{A}$ et non ni $V_{A}$
— l'erreur se détecte par homogénéité, puisque $eV_{A}$ est une énergie. Enfin, il est utile de préciser que
le calcul est non relativiste : pour $V_{A} \sim 100$ V, $E \sim 100$ eV est négligeable devant $m_{e}c^{2} \simeq 0,5$ MeV,
l'approximation est excellente (mais la justifier n'est pas exigé).

**Question 20**

**Stratégie.** Analyse dimensionnelle d'abord, interprétation ensuite : le produit d'une densité volumique par une vitesse est toujours une densité de flux. On identifie ensuite $\Vert J\vec\Vert$ au flux surfacique
$\Phi_{0}$ donné par l'énoncé.

**Rédaction.**
(a) Dimension. $J\vec = \vert\Psi\vert^{2}\frac{p\vec}{m_{e}} = \vert\Psi\vert^{2}\vec{v}$. D'après la question 13, $[\vert\Psi\vert^{2}] = L^{-3}$, et $[v] = LT^{-1}$, donc

$[J\vec] = L^{-2}T^{-1}$

cveitaeu(sbsde)e $\vec{v}$ Itnr $=$ tèesr $\vec{p}$ np$/$ or $m$ émtab,treieollunex.dé $\vert o^{\frac{\Psi}{le}}$ n $\vert$ c $n^{2}$ tereolsants **d** ui **e** nn **n** de **s** é **i** dp **t** ee **é** nn **d** sdi **e** atén **c** tv **o** so, **u** lu **r** un **a** me **n** i **t** dqeu **d** ne **e** sid **p** teé **a** vp **r** o **t** rlo **i** u **c** bm **u** a **l** bi **e** qi **s** luite:é $J$ d $\vec$ de $\cdot\vec{n}$ epa $d$ pr $S$ rtéi $d$ sce $t$ unleecsset.l—Me nupoltmoipublriréeuendp'éafalreiclsa--

$e$
trons traversant, pendant $dt$, l'élément de surface $dS$ de normale $\vec{n}$. C'est le courant de probabilité,
analogue quantique du vecteur densité de courant $\vec{\jmath} = \rho\vec{v}$ de l'é $\bigl[$ lectrocinétiqu $\bigr]$ e.
(c) Expression de $\psi_{0}$. Pour l'onde incidente $i_{nc} = \psi_{0} exp -\frac{i}{\hslash}(px - Et)$ avec $p$, $E$, $x$, $t$ et $\psi_{0}$
$\frac{\Psi}{\vert^{2}} 2$
réels, l'exponentielle est de module $1$, donc $\vert_{\frac{\Psi}{m}^{inc}} = \psi_{0}$ (uniforme). Le faisceau $\vec$ envoie $\Phi_{0}$ élec $t_{2}$ rons
par unité de section droite et par unité de te ps : c'est précisément la norme de $J$, d'où $\Phi_{0} = \psi_{0} \frac{p}{m_{e}}$

et, comme $\psi_{0} > 0$,
$\surd \surd$
$\psi_{0} = \frac{m_{e}\Phi_{0}}{p} = \frac{\Phi_{0}}{v}$

(contrôle dimensionnel : $[\Phi_{0}/v] = L^{-2}T^{-1}/(LT^{-1}) = L^{-3} = [\psi_{0}^{2}] \checkmark$).

ldeus gm(rdoa)dnuPdleeeurt:resladpehpyhgsaéinsqeéuregaslloictboéanl?setr $\varphi$ **N** ui **o** ets **n** ets**.** isLnuoarb $c_{\frac{\Psi}{se}}$ onr(vsdateabnnlseti.etéO $\psi$ d $n^{0}$ eeppsertuoatbadpb'raiilioiltrleéiu $\vert c_{\frac{\Psi}{rs}}$ om $\vert l^{2}$',pacbleosxuoerr,ban $\psi$ er $t^{0}$ d $J\vec=$ a)n $\vert$ n $\psi$ s $e^{0}$ ud $\vert$ n $eé^{i\varphi}$ pc.henaOdnregnteotmuqetuneets

d'origine des temps ( $t \mapsto t + \hslash\varphi/E$) ou des abscisses. Choisir $\psi_{0}$ réel positif est donc une simple
convention. $\square$

**Commentaire du correcteur.** Le programme de PC introduit le courant de probabilité « dans un
contexte restreint » : il faut donc savoir le lire plus que le manipuler, et l'analyse dimensionnelle est
ici le chemin le plus court. Trois pièges. Un : répondre que $J\vec$ est une densité de courant électrique
— $\vert$ so $ex$ ue $p$ sl- $($ lq $i$ e $\alpha$ une$)\vert$ set $=$ ilo'en $1$ stepnpoauusrn,e $\alpha$ illirmgénealeneqétuvaesrseaivliaten.lcaLearchbdaoarnngnseeu$-$ nr $e$ épc;aol $[$ nc $J\vec$ sue$]$ l $=$ tdieen $L$ m $t^{-}$ o $e^{2}$ n $T$ d $u^{-}$ u $l^{1}$ eneeintpuhntroilanes.e $I$ Tp $L$ rr $o^{-}$ é $i^{2}$ cs.is:Dete—ruaxitsee:ruolleuabldalieerprnhiqaèusreee

relative entre deux ondes est observable, une phase globale ne l'est jamais — et c'est exactement ce
que la partie interférentielle qui suit va exploiter.

**Question 21**

**Stratégie.** C'est le verrou de la partie III.C, et il est purement géométrique. Deux étapes qu'il faut
absolument séparer : (1) relier l'angle $\theta$ de l'énoncé — mesuré entre le faisceau incident et le faisceau
diffracté — à l'angle rasant $\alpha$ que font les rayons avec les plans réticulaires ; (2) écrire la différence
de marche de **Bragg** pour deux plans consécutifs distants de $a$.

**Rédaction.**
(1) Géométrie : l'angle rasant. La réflexion sur les plans réticulaires obéit à la loi de la réflexion
: la normale $\vec{n}$ aux plans est la bissectrice de l'angle formé par le rayon incident retour et le rayon
réfléchi. Sur la figure 6, $\theta$ est l'angle entre le faisceau incident et le faisceau diffracté, et la bissectrice
tracée en pointillés fait un angle $\theta/2$ avec chacun d'eux : c'est la normale aux plans. Les plans,
orthogonaux à cette normale, font donc avec la direction du faisceau incident un angle

$\alpha = 90^{\circ} - \frac{\theta}{2}.$

(2) Différence de marche. Considérons deux « rayons électroniques » parallèles, l'un réfléchi en
$A$ sur un plan, l'autre en $B$ sur le plan consécutif, $AB$ étant porté par la normale ( $AB = a$). Soient
$H$ et $K$ les projetés orthogonaux de $A$ sur le rayon incident et sur le rayon réfléchi passant par $B$.
Les surfaces d'onde étant orthogonales aux rayons, les chemins sont égaux en amont de $H$ et en aval
de $K$, et $\bigl( \bigr)$
$\delta = HB + BK = 2AB sin\alpha = 2asin\alpha = 2asin 90^{\circ} - \frac{\theta}{2} ,$

soit $\bigl( \bigr)$
$\delta = 2acos \frac{\theta}{2}$

(3) Condition d'interférence constructive. Les ondes réfléchies par les plans successifs sont en
phase, et le faisceau diffracté est intense, si et seulement si la différence de marche est un multiple
entier de la longueur d'onde :

$2acos\bigl(\frac{\theta}{2}\bigr) = q \lambda , q \in \mathbb{N}^{\ast}.$

C'est la condition de **Bragg**, ici écrite avec l'angle $\theta$ de l'énoncé et non avec l'angle rasant. $\square$

faisceau diffracté plan réticulaire

$\vec{n} \theta \frac{\theta}{2} A$
$\alpha \alpha \alpha$
$\frac{\theta}{2}$ plan 1

faisceau incident
$a$
$H K$

plan 2
$\circ B$
$\alpha = 90 - \frac{\theta}{2}$

$\delta = HB + BK = 2asin\alpha = 2acos \frac{\theta}{2}$

Figure 9: À gauche : géométrie de la figure 6. La normale $\vec{n}$ aux plans réticulaires bissecte l'angle
$\theta$, d'où l'angle rasant $\alpha = 90^{\circ} - \theta/2$. À droite : construction de la différence de marche entre deux
plans consécutifs distants de $a$ ( $H$ et $K$ sont les projetés orthogonaux de $A$ sur les rayons passant
par $B$).

**Commentaire du correcteur.** C'est la question la plus piégeuse du sujet, et le piège est unique : $\theta$
**n'est pas l'angle de Bragg**. Le réflexe « loi de **Bragg** $= 2asin\theta$ », appris tel quel, donne ici un
résultat faux, et fait perdre deux questions puisque la 22 en dépend. Le seul moyen sûr est de refaire
la géométrie sur la figure 6 : identifier la normale (c'est la bissectrice tracée en pointillés, portant les
deux angles $\theta/2$), en déduire l'orientation des plans, puis l'angle rasant. Un contrôle imparable est
dveisrpso $9$ n $0i_{\circ}$ bleet: $\delta$ p $\rightarrow$ ou $2$ r $a\theta$, $\rightarrow$ ce $0$ qu(ifaeisstcebaieunnloanddifféévrieén, créetdroedmiffaurscihoendà'u $1$ n $8$ e $0^{\circ}$ rédfleexl'iionncisdoeunscein),cild'aenngcleenroarsmanatletesnudr

tqleeusrerpesliaànlt'soern;reléa,csrfeoitrtm $c$ ro $o$ uu $s$ l $($ ev $\theta$ e$/2$ d $2a)$ a $s$ n $i$ a $n$ sv $($ el $\theta$ ec$/$ t $2\theta$ a$)$ b, $=$ leela $5$ leu $0,_{\circ}$ d.deoPndonoinenrtnaédietes $\delta$ v:i $\rightarrow$ lg'éilna $0$ on,nccceeédqfeouuirréendsitatca $c$ tb $o$ ios $s$ nu $(2$ r: $5d^{\circ}$ ela$)$.,Ucvoannlessuterrcuoqcnutdiioninn'addidec'eu $\delta$,tpdilloiutiést

s'appuyer sur des projetés orthogonaux nommés, avec la justification « les chemins sont égaux de
part et d'autre des surfaces d'onde » — c'est du cours d'interférences, et cette phrase vaut mieux
qu'un dessin muet.

**Question 22**
$\sqrt{V}$
**Stratégie.** Établir que l'ordre $q$ est proportionnel à , donc que les maxima successifs sont équidistants sur cet axe. La mesure de l'écart entre deux maxima consécutifs donne alors $a$, sans qu'il
soit nécessaire de connaître l'ordre absolu d'un pic particulier.

**Rédaction.**
$\sqrt{V} \sqrt{2m_{e}eV}$
(a) Pourquoi . La question 19 donne $p =$ (on note $V$ pour $V_{A}$), donc

$\lambda = \frac{h}{p} = \surd_{\frac{h}{2m_{e}e}} \cdot \surd_{\frac{1}{V}}.$

Reportée dans la condition de la question 21 à $\theta$ fixé, elle donne
$\sqrt{V}\surd$
$q = \frac{2acos(\theta/2)}{\lambda} = \frac{2acos(\theta/2) 2m_{e}e}{h} .$

$\{ \}\{ \}$
constante
$\sqrt{V} \sqrt{V}$
**L'ordre d'interférence** $q$ **est donc proportionnel à** , et non à $V$ : en portant en
abscisse, les maxima d'intensité (ordres entiers successifs) apparaissent à des abscisses en progression

arithmétique, régulièrement espacées de
$\sqrt{V}$
$\Delta = \frac{h}{2acos(\theta/2)}\sqrt{2m_{e}e}.$

C'est cette régularité, immédiatement visible à l'œil, qui justifie le choix d'axe : elle constitue à elle
seule une validation qualitative du modèle ondulatoire.
$\sqrt{V}$
(b) Estimation de $a$. Sur la figure 7, on relève six maxima, aux abscisses approximatives $\simeq 8,0$
; $11,4$ ; $14,7$ ; $18,3$ ; $21,2$ ; $24,2$. Pour réduire l'incertitude, on utilise les deux extrêmes plutôt que
deux voisins :
$\sqrt{V} 1_{/2}$
$\Delta \simeq \frac{24,2 - 8,0}{5} \simeq 3,2 V .$

Par ailleurs
$\surd_{\frac{h}{2m_{e}e}} = \frac{-34}{\surd}_{\frac{6,6 \times 10}{2 \times 9,1 \times 10^{-31} \times 1,6 \times 10^{-19}}} = \frac{6 -^{34}}{\surd}_{\frac{,6 \times 10}{2,9 \times 10^{-49}}} = \frac{6,6 \times 10^{-34}}{5,4 \times 10^{-25}} \simeq 1,2 \times 10^{-9} m \cdot V^{1/2},$

$\sqrt{V}$
autrement dit $\lambda \simeq 1,2/$ nanomètres, relation utile à retenir. D'où

$a = \frac{h}{2cos(\theta/2) 2m_{e}e \Delta}\sqrt{V}\surd = \frac{1,2 \times 10^{-9}}{2 \times 0,91 \times 3,2} = \frac{1,2 \times 10^{-9}}{5,8} \simeq 2 \times 10^{-10} m$

(un seul chiffre significatif, comme demandé ; on a utilisé $cos(25^{\circ}) = 0,91$).

(c) Commentaire. $a \simeq 0,2$ nm est exactement l'ordre de grandeur d'une **distance interato-**mique dans un solide cristallin, et l'on retrouve, à un facteur $4$ près, le rayon de Bohr
$r_{c,min} \simeq 5 \times 10^{-11}$ m calculé à la question 12 : les atomes de nickel sont au contact, séparés de
quelques rayons atomiques. La cohérence est double, et c'est tout le sens historique de l'expérience :
une mesure d'interférences électroniques redonne un paramètre cristallin que la diffraction des rayons
X mesurait déjà. L'onde de matière de **De Broglie** n'est donc pas une commodité de calcul, elle
se comporte comme une onde véritable. $\square$
$\sqrt{V}$
$\Delta \simeq 3,2$ : $q \rightarrow q + 1$

eét
cet
é
d
éti
s
net
ni

$6 8 10 12 14 16 18 20 22 24$
$\sqrt{V} 1_{/2}$
(V )
$\sqrt{V}$
Figu $\surd$ r 0: Relevé schém $\surd$ atique de la figure 7 : les maxima sont équidistants en , ce qui traduit
$\frac{e 1}{V}$
$q \propto$ . C'est l'écart $\Delta V$ , et non la position absolue d'un pic, qui donne $a$.

**Commentaire du correcteur.** Question d'exploitation de document, où l'exigence est la méthode
plus que le chiffre. Q $\surd$ u re points de vigilance. Un : la justification du choix d'axe doit êtr $\surd$ e uanti-
$\frac{at}{V} \frac{q}{V}$
tative — écrire $q \propto$ et en déduire l'équidistance ; répondre « parce que $\lambda$ dépend de » est
vrai mais ne dit pas pourquoi cela linéarise le graphe. Deux : il faut mesurer l'écart entre maxima,
et de préférence sur toute l'étendue du graphe (ici $5$ intervalles), et non déduire $a$ de la position
d'un seul pic en lui attribuant un ordre $q$ deviné. Trois : c'est bien $cos(\theta/2)$ qui intervient (question
21) ; l'erreur commise en 21 se propage ici, et une copie qui a écrit $sin\theta$ trouvera $5 \times 10^{-10}$ m —
valeur qui, à un chiffre significatif, reste plausible, ce qui rend l'erreur difficile à détecter par ordre
de grandeur : raison de plus pour soigner la question 21. Quatre : le mot « commenter » appelle une
comparaison à une échelle connue, pas une paraphrase du résultat.

**Rem** $\surd$ **a ue.** Un lecteur attentif remarquera que les maxima relevés ne sont pas des multiples entiers
$\frac{rq}{V}$
de $\Delta \simeq 3,2$ mais paraissent décalés d'environ une demi-période. Le modèle développé ici, qui
néglige tout ce qui se passe à l'entrée du cristal, ne peut rendre compte de ce décalage systématique.
Il n'affecte pas la détermination de $a$, qui repose sur l'écart entre maxima et non sur leur position
absolue — c'est précisément pourquoi la méthode ci-dessus est la bonne. Cette remarque est une
observation personnelle sur le document, aucune source ne venant l'étayer ici.

**III.D. Retour sur l'atome d'hydrogène**

**Question 23**

d **S** e **tr** r **a** a **t** y **é** o **g** n **ie** $r$**.** :Pca'sessetrledefalcateduerns $4$ i $\pi$ té $r_{2}$ vo(llu'émnoiqnuceé $\vert$ f $\Psi$ ou $\vert^{2}$ rnàitlad'daeilnlesuitrésr $\int$ a $\int$ di $s$ a $i$ l $n$ e $\theta\rho d(\theta r)d\varphi$ en $=$ in $4$ t $\pi$ ég)r.aLnat scuornsltaansptehè $\psi$ re

$0$
s'élimine par normalisation, avec l'intégrale $\int_{0}^{\infty} x^{2}e^{-x}dx = 2$ fournie.

fs **R** a'oc **é** bt **d** et **a** uie **c** rn **t** $e$ t $i^{-}$ **o** $e^{i}$ **n** $n^{\omega}.^{t}$ ienLstatégddreeanmnstiotsdéuuvrloellau1mc:oliaqquudieellndeseistppéhreoésrbtiaqsbutaieltiticoéonrdnreeasipprreoé)ns.edLnaacnetpeer,osdtbea $\vert\Psi$ bvi $($ ol $\vec{r}$ iltu$,$ é $t$ m$)$ d $\vert e^{2}$ e $d=$ p $\tau$ ré $\vert=f$ se $($ n $rr$ c$)_{2}\vert$ e $s^{2}i$ e $n=$ n $\theta$ t $\psi$ r $de^{2 0}rerd^{-}$ e $\theta^{2}t^{r}d^{/}r\varphi^{R}+$:( $d$ l $r$ e

$d\mathbb{P} = \vert f(r)\vert^{2}r^{2}dr \int_{\theta=0}^{\pi} \int_{\varphi=0}^{2\pi} sin\theta d\theta d\varphi = 4\pi r^{2}\vert f(r)\vert^{2} dr =\Rightarrow \rho(r) = 4\pi\psi_{0}^{2} r^{2}e^{-2r/R}.$

Normalisation. L'électron se trouve quelque part : $\int_{0}^{+\infty} \rho(r)dr = 1$. Avec le changement de variable
$x = 2r/R$ (donc $r = Rx/2$, $dr = Rdx/2$, bijection croissante de $\mathbb{R}^{+}$ sur $\mathbb{R}^{+}$) :

$\int_{0}^{+\infty} 4\pi\psi_{0}^{2}r^{2}e^{-2r/R}dr = 4\pi\psi_{0}^{2}\frac{R^{3}}{8} \int_{0}^{+\infty} x^{2}e^{-x}dx = 4\pi\psi_{0}^{2}\frac{R^{3}}{8} \times 2 = \pi\psi_{0}^{2}R^{3} = 1,$

d'où $\psi_{0} = \surd_{\frac{1}{\pi R^{3}}}$ (positif par hypothèse) et

$\rho(r) = \frac{4}{R^{3}} r^{2} e^{-2r/R} , r \geqslant 0.$

Étude. $\rho$ est positive, nulle en $r = 0$ (comportement parabolique) et tend vers $0$ en $+\infty$ (l'exponentielle l'emporte). Sa dérivée vaut

$\rho^{\prime}(r) = \frac{4}{R^{3}} \bigl(2r - \frac{2r^{2}}{R}\bigr)e^{-2r/R} = \frac{8r}{R^{3}} \Bigl(1 - \frac{r}{R}\Bigr)e^{-2r/R},$

positive sur $]0,R[$, négative sur $]R,+\infty[$ : $\rho$ croît puis décroît, et présente un **maximum unique**
**en** $r = R$, de valeur $\rho(R) = 4e^{-2}/R \simeq 0,54/R$.

Interprétation géométrique de $R$. $R$ est la **distance la plus probable** entre l'électron et le
noyau : c'est le « rayon » de l'atome dans ce modèle. Attention, ce n'est plus un rayon d'orbite —
l'électron n'a pas de trajectoire — mais le rayon de la coquille sphérique où il est le plus probable
de le trouver. $\square$

$R\rho(r)$

$4e^{-2}$
**maximum en** $r = R$
$0,4$
$\rho(r) = \frac{4}{R^{3}}r^{2}e^{-2r/R}$

$0,2$

$\propto r^{2}$
$r/R$

$1 2 3 4 5 6$

Figure 11: Densité radiale de probabilité de présence de l'électron dans l'état fondamental. La comppléatciteiolen menatxriemluemfaecnte $r$ ur $=$ g $R$ éo.métrique $r^{2}$ (volume de la coquille) et la décroissance $e^{-2r/R}$ de $\vert f\vert^{2}$

(e **C** dn **o** e $R$ n **m** s)i **m** t:é **e** lev **n** of **t** al **a** uc **i** mt **r** e **e** iuqru **d** e $4$ **u**, $\pi$ m **c** $ro_{2}$ a **r** ex **r** si **e** mt **c** ta **t** ol **e** ue **u** tee **r** n**.** laQ $r$ qu $=$ uese $0$ ts,itoidonénct,reoectihsnsilaiqfnautueet)oleùetjl $\rho$ u'e $($ sr $r$ tri$)$ efiu(edrrednposamirtéilneraavndotileualmees,etnddueelllecaoencnofoq $0$ nu,dimlrleea,x $\vert f$ pim $($ a $r$ sa$)$ ll $\vert$ e $e^{2}$

poser. Deuxième point de vigilance : l'énoncé demande $\rho$ « en fonction de $R$ et $r$ » — donc sans $\psi_{0}$
; il faut comprendre que la normalisation est requise, et c'est la présence des deux intégrales dans
$\rho$ ldeent $R$ eabddléeopaieutnêddterpedafosonrdmnuéuetlseémequpaivsel—c'inpdcr'iéeqcsuitsei.loanTdr:éofi«isnidèitimsioteannpmcoeiênmltae:pdlnu'eusnpparésotabotaubsbltleaiet»iroen $\vert e$ t $n^{-}$ a $n^{i\omega}$ io $r^{t}$ ne $\vert$.« $=$ Edn $1$ ifi,sntqauln'iicnegtaemrraponryétetintantqeiou»ne

(celle-ci vaut $3R/2$, calcul non demandé), ni « rayon de l'orbite ».

**Question 24**

**Stratégie.** C'est la question maîtresse de la partie III. On injecte $f(r) = \psi_{0}e^{-r/R}$ dans l'équation
de **Schrödinger** tridimensionnelle, en utilisant le laplacien sphérique fourni. Comme $f$ ne dépend
que de $r$, seul le premier terme du laplacien subsiste. On obtient une égalité qui doit être vraie pour
tout $r > 0$ ; on identifie alors les termes en $1/r$ et les termes constants, ce qui donne successivement
$R$ puis $E$.

**Rédaction.**
Remarque de périmètre. Le programme de PC limite l'approche ondulatoire aux systèmes unidimensionnels. L'énoncé fournit ici le laplacien en coordonnées sphériques : on admet donc la généralisation
de (4) à trois dimensions, $-\frac{\hslash^{2}}{2m_{e}}\Delta\Psi + V (r)\Psi = E\Psi$, où $\partial^{2}/\partial x^{2}$ est simplement remplacé par $\Delta$.

C'est la seule extension utilisée.
Avec $\Psi(\vec{r},t) = f(r)e^{-i\omega t}$, le même calcul qu'en question 13 donne $E = \hslash\omega$ et l'équation stationnaire

$-\frac{\hslash^{2}}{2m_{e}}\Delta f + V (r)f = E f, V (r) = E_{p}(r) = -\frac{e^{2}}{4\pi\epsilon_{0}r}$ (question 6)$.$

$f$ ne dépendant ni de $\theta$ ni de $\varphi$, les deux derniers termes du laplacien fourni sont nuls et

$\Delta f = \frac{1}{r^{2}} \frac{d}{dr} \bigl(r^{2}\frac{df}{dr}\bigr).$

Or $\frac{df}{dr} = -\frac{1}{R}f$, donc $r^{2}\frac{df}{dr} = -\frac{r^{2}}{R}f$ et

$\frac{d}{dr} \bigl(-\frac{r^{2}}{R}f\bigr) = -\frac{2r}{R}f - \frac{r^{2}}{R} \cdot \bigl(-\frac{f}{R}\bigr) = -\frac{2r}{R}f + \frac{r^{2}}{R^{2}}f =\Rightarrow \Delta f = \bigl(\frac{1}{R^{2}} - \frac{2}{Rr}\bigr)f.$

En reportant et en simplifiant par $f(r) /= 0$ (l'exponentielle ne s'annule jamais) :

$-\frac{\hslash^{2}}{2m_{e}} \bigl(\frac{1}{R^{2}} - \frac{2}{Rr}\bigr) - \frac{e^{2}}{4\pi\epsilon_{0}r} = E \Leftarrow\Rightarrow -\frac{\hslash^{2}}{2m_{e}R^{2}} - E +\bigl(\frac{\hslash^{2}}{m_{e}R} - \frac{e^{2}}{4\pi\epsilon_{0}}\bigr) \frac{1}{r} = 0.$

$\{_{terme}\}_{c}\{_{onstant}\} \{_{coefficie}\}_{n}\{_{t de 1/r} \}$

Cette égalité doit être vérifiée pour tout $r > 0$. Les fonctions $r \mapsto 1$ et $r \mapsto 1/r$ étant linéairement indépendantes sur $]0,+\infty[$ (leur quotient n'est pas constant), les deux coefficients sont nuls séparément
:
$\frac{\hslash^{2}}{m_{e}R} = \frac{e^{2}}{4\pi\epsilon_{0}} =\Rightarrow R = \frac{4\pi\epsilon_{0}\hslash}{m_{e}e^{2}} = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}}$
$2 2$

$E = -\frac{\hslash^{2}}{2m_{e}R^{2}} = -\frac{\hslash^{2}}{2m_{e}} \bigl(\frac{m_{e}e}{4\pi\epsilon_{0}\hslash^{2}}^{2}\bigr)^{2} = -\frac{m_{e}e}{2(4\pi\epsilon_{0})^{2}\hslash^{2}}^{4} =\Rightarrow E = -\frac{m_{e}e}{8\epsilon^{2}h^{2}}_{0}^{4}$

(on a utilisé $(4\pi\epsilon_{0})^{2}\hslash^{2} = 16\pi^{2}\epsilon_{0}^{2} \cdot \frac{h^{2}}{4\pi^{2}} = 4\epsilon_{0}^{2}h^{2}$).

$2$
Comparaison au modèle de **Bohr**. Les questions 11 et 12 donnaient $r_{c}(1) = \frac{\epsilon_{0}h}{\pi m_{e}e^{2}}$ et $E_{c}(1) =$

$4$
$-\frac{m_{e}e}{8\epsilon^{2}h^{2}}$ : **les deux modèles fournissent exactement les mêmes valeurs** pour l'état fondamen-

$0 -11$
tal, $R = r_{c,min} \simeq 5 \times 10$ m et $E = -E_{0} \simeq -13$ eV. L'accord est numérique mais non conceptuel
:
• chez `Bohr`, $r_{c}$ est le rayon d'une orbite : l'électron est localisé à cette distance, et la quantification
résulte d'un postulat surajouté ;
• ici, $R$ n'est qu'une échelle de longueur de la distribution de probabilité (la distance la plus probable,
question 23) : l'électron est délocalisé, et l'énergie $E$ sort de la seule exigence que $f$ soit solution
de l'équation, sans postulat supplémentaire.
La théorie ondulatoire explique donc ce que `Bohr` devait imposer. $\square$

**Commentaire du correcteur.** Question longue et exigeante, mais entièrement guidée : tout est
fourni (laplacien, forme de $f$). Le point de méthode décisif est l' **identification** : il faut écrire
explicitement que l'égalité vaut pour tout $r > 0$ et invoquer l'indépendance des fonctions $1$ et $1/r$
avant d'annuler les coefficients — sans quoi la démarche ressemble à un tour de passe-passe. Les
pièges de calcul sont classiques : dériver un produit $r^{2}f(r)$ sans oublier un des deux termes ; ne pas
confondre $h$ et $\hslash$ dans la conversion finale (le facteur $4\pi^{2}$ y est décisif, et une erreur donne un $E$ faux
d'un facteur $\sim 40$). Contrôle de bon sens : $E$ doit être négative (état lié) et de l'ordre de $-13$ eV ;
$R$ doit être de l'ordre de $10^{-10}$ m. Enfin, « comparer au modèle de `Bohr` » ne se satisfait pas de «
c'est pareil » : c'est l'occasion d'une phrase sur le changement de statut de $R$, qui est le vrai message
du sujet.

**Question 25**

**Stratégie.** Une valeur moyenne se calcule en pondérant par la densité de probabilité : $\langle V \rangle =$
$\int_{0}^{+\infty} V (r)\rho(r)dr$. L'intégrale se ramène à $\int_{0}^{\infty} xe^{-x}dx = 1$, fournie par l'énoncé. On obtient ensuite
$\langle K\rangle$ par $E = \langle K\rangle + \langle V \rangle$.

**Rédaction.**
(a) Énergie potentielle moyenne. Avec $\rho$ de la question 23 et $V$ de la question 6,

$\langle V \rangle = \int_{0}^{+\infty} V (r)\rho(r)dr = -\frac{e^{2}}{4\pi\epsilon_{0}} \cdot \frac{4}{R^{3}} \int_{0}^{+\infty} \frac{1}{r} r^{2}e^{-2r/R}dr = -\frac{e^{2}}{4\pi\epsilon_{0}} \cdot \frac{4}{R^{3}} \int_{0}^{+\infty} r e^{-2r/R}dr.$

L'intégrande est positif et intégrable en $0$ (la singularité $1/r$ de $V$ est compensée par le facteur $r^{2}$
de $\rho$ : c'est là toute l'utilité de la densité radiale). Avec $x = 2r/R$ :

$\int_{0}^{+\infty} r e^{-2r/R}dr = \frac{R^{2}}{4} \int_{0}^{+\infty} xe^{-x}dx = \frac{R^{2}}{4} \times 1 = \frac{R^{2}}{4},$

d'où
$\langle V \rangle = -\frac{e^{2}}{4\pi\epsilon_{0}R}$

En y reportant $R = \frac{4\pi\epsilon_{0}\hslash}{m_{e}e^{2}}$ (question 24) : $\langle V \rangle = -\frac{m_{e}e}{(4\pi\epsilon_{0})^{2}\hslash^{2}} = 2E$.
$2 4$

(b) Énergie cinétique moyenne. L'énergie totale se répartit en énergie cinétique et potentielle :
$E = \langle K\rangle + \langle V \rangle$, d'où

$4$
$\langle K\rangle = E - \langle V \rangle = E - 2E =\Rightarrow \langle K\rangle = -E = \frac{m_{e}e}{8\epsilon^{2}h^{2}} = E_{0} \simeq 13 eV$

$0$

et $\langle V \rangle = 2E = -2E_{0} \simeq -27$ eV.

(c) Commentaire. Trois observations.
• $\langle K\rangle > 0$ : c'est rassurant, une énergie cinétique moyenne négative invaliderait le calcul. Elle est
non nulle alors que l'électron n'a pas de trajectoire : c'est l'énergie de confinement déjà rencontrée en question 16, conséquence de l'inégalité de Heisenberg — localiser l'électron dans une
région de taille $R$ lui impose une dispersion d'impulsion $\Delta p \gtrsim \hslash/R$, donc une énergie cinétique
• $\gtrsim$ LOan $\hslash r^{2}$ re$/$ el $($ ta $2$ rto $m$ iou $n^{e}$ v $R$ e $2^{2}\langle$ e$)K$ x $=$ a $\rangle$ c $+$ t $\vert E$ em $\langle\vert V$ e;n $\rangle$ l't $=$ orlad $0$ rmeobêdtmeenegurreaenleadstetiuocnreleqlseutdeluepbothuoénro.rl'èomrbeitdeucvirirciuellaipreoudreu **B** n **o** p **h** o **r** ten:teienl qnuewesttoionnien9.,

$p_{c}^{2}/2m_{e} = \frac{meA^{2}}{2s^{2}}$ et $E_{p}(r_{c}) = -\frac{meA^{2}}{s^{2}}$, soit $2K + E_{p} = 0$ également. Le passage de l'orbite à la
fonction d'onde conserve ce partage énergétique, ce qui n'était nullement garanti.
• Enfin $E = -\langle K\rangle$ : l'énergie d'ionisation de l'atome, $-E \simeq 13$ eV, est égale à l'énergie cinétique
moyenne de l'électron. C'est la valeur mesurée en question 3 sur le spectre expérimental : la boucle
du sujet est bouclée.
$\square$

**Commentaire du correcteur.** Dernière question du sujet, souvent atteinte en fin d'épreuve : elle
est pourtant courte si $\rho$ a été correctement établie en question 23. Trois pièges. Un : moyenner avec
lrtaeoltabatolienonneset $E$ dlae $=$ nsso $\langle$ i $K$ tmém $\rangle$— $+$ e dc $\langle V$'eess $\rangle$ tdde $\int$ oui $V$ xt $($ êc $r$ to$)$ rn $\rho$ et $($ rp $r$ i$)$ bo $d$ su $r$ éteioaevnxespcmli $\rho$ coiyrtaeemdninaeenlset),,;eetct'nels'oétnnuo $\int$ nne $V$ céh $\vert f$ yy $\vert p^{2}$ io $d$ nt $r$ vhitèqesueienddeidvbeisroagnnetrsae«int.sàD(ple'aéurntxeirr:gdliaee

la valeur de son énergie totale $E$ ». Trois : le théorème du viriel n'est pas au programme de PC ;
on peut le nommer après avoir obtenu le résultat, mais surtout pas l'invoquer pour l'obtenir. Sur le
fond, la question dit « commenter » : le point le plus fort à écrire est le rapprochement avec l'orbite
circulaire de la partie II, qui montre que le partage $2K + E_{p} = 0$ survit au changement de modèle.
## Bilan

Le sujet suit un mouvement en trois temps que la copie doit rendre lisible.

**(1) La mesure sans théorie (partie I).** Cinq longueurs d'onde et un graphe linéarisé suffisent à
établir la loi $E_{n} = -E_{0}/n^{2}$ avec $E_{0} \simeq 13$ eV et à prédire que le visible ne contient qu'une seule série.
Aucune physique n'est invoquée au-delà de $\varepsilon = hc/\lambda_{0}$ : c'est de la phénoménologie pure, et elle est
déjà prédictive.

**(2) Le modèle hybride (partie II).** La mécanique classique du champ newtonien fournit $r_{c}(s)$,
$p_{c}(s)$, $E_{c}(s)$ ; une règle importée de l'optique, $2\pi r = n\lambda$, quantifie $s = n\hslash$ et produit $E_{0} =$
$m_{e}e^{4}/(8\epsilon_{0}^{2}h^{2})$ — la bonne valeur. Le succès est spectaculaire, mais le postulat reste étranger à
la théorie qui l'accueille, et le modèle ne dit rien de ce qu'est réellement l'électron.

**(3) L'onde de matière (partie III).** L'équation de **Schrödinger** remplace l'orbite par la fonction
d'onde. La quantification devient une conséquence des conditions aux limites (Q16), l'onde de matière
est mesurée par diffraction (Q21–Q22, $a \simeq 2 \times 10^{-10}$ m), et le retour à l'hydrogène (Q24) redonne
sans postulat les valeurs $R \simeq 5 \times 10^{-11}$ m et $E \simeq -13$ eV de **Bohr**.

Trois nombres se répondent d'un bout à l'autre du sujet et fournissent autant de contrôles de
cohérence : $E_{0} \simeq 13$ eV (Q3, Q11, Q24, Q25), $r_{c,min} \simeq 5 \times 10^{-11}$ m (Q12, Q24) et $a \simeq 2 \times 10^{-10}$ m
(Q22). Une copie qui les rapproche explicitement montre qu'elle a compris le fil du sujet ; une copie
qui obtient $E_{0} \simeq 13$ eV en Q3 puis $1,3$ eV en Q11 sans réagir montre l'inverse.
