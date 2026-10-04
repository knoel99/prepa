# CCINP 2026 — Physique-Chimie — Filière MPI

« Notre Terre : attractive, si chaleureuse et... magn(if)(ét)ique »
Copie rédigée, questions Q1 à Q33

**Avertissement.** Le rapport du jury de la session 2026 ne paraîtra qu'à l'automne : aucune statistique
de réussite, aucune citation, aucun barème chiffré ne figure donc dans ce document. Le troisième
bloc de chaque question, intitulé Commentaire du correcteur, s'appuie uniquement sur le programme
officiel de physique-chimie de la voie MPI (2021) et sur les pièges intrinsèques de la question. Les
applications numériques ont toutes été refaites « à la main », calculatrice interdite, avec la table de
$log_{10}$ de l'annexe du sujet.
## En-tête et fil directeur

Le sujet parcourt la planète Terre comme un objet de physique, en sept parties **indépendantes**
qui ne partagent que le jeu de données de la première page. Le fil directeur est le suivant : on décrit
d'abord le champ qui la caractérise de l'extérieur (gravitation, puis pesanteur, avec l'analogie électrostatique et le théorème de Gauss), on le mesure par une méthode interférométrique de laboratoire,
on regarde ensuite ce dont elle est faite (chimie du ciment, chimie des pluies acides), puis comment
elle se refroidit (résistances thermiques, énergie d'accrétion, radioactivité, équation de la chaleur en
géométrie sphérique), comment elle échange de l'énergie avec le Soleil (bilan radiatif de Trenberth),
et enfin quel bouclier magnétique elle possède (dipôle). Deux scripts **Python** (matrice de Bogue,
décroissance radioactive) sont à compléter et à interpréter : la partie informatique du programme
MPI est ici sollicitée comme un outil, pas comme un exercice séparé.
## Carte stratégique

Le sujet compte **33 questions** réparties très inégalement : la partie V en contient dix (Q15 à
Q24) et la partie IV quatre questions dont deux à tiroirs, tandis que les parties I, VI et VII en
comptent trois à cinq. Comme les sept parties sont indépendantes, l'ordre de traitement est libre;
la structure du sujet suggère l'ordre suivant.

— **Démarrage immédiat** : partie I (Q1–Q3) et partie VII (Q30–Q33) sont deux applications
directes du cours d'électromagnétisme (Gauss par analogie, dipôle magnétique); elles se traitent
presque sans calcul long.

— **Cœur mécanique** : partie II (Q4–Q8). Q4 à Q7 sont du cours de référentiels non galiléens; Q8
est la seule question réellement difficile de la partie (développement limité sur une équipotentielle)
et se traite en fin de parcours.

— **Partie III** (Q9–Q10) : Q9 est immédiate, Q10.a demande une lecture géométrique soigneuse de
la figure 3(a) et conditionne tout le reste; Q10.b–c sont alors mécaniques.

— **Partie IV** : Q11 et Q13 sont des questions de cours; Q12 (matrice de Bogue) et Q14 (pH d'une
solution à concentration imposée) demandent de la méthode mais rien de subtil.

— **Partie V**, la plus longue : Q15–Q16 (résistances thermiques en série) et Q22–Q24 (bilan local
en sphérique) sont les blocs les plus rentables; Q17–Q18 (énergie d'accrétion) forment un calcul
classique; Q19–Q21 mêlent radioactivité et lecture de script.

— **Partie VI** (Q25–Q29) : analyse documentaire; toute la difficulté est de lire correctement la figure
7 (les flux y sont des moyennes rapportées à la surface totale $4\pi R_{T}^{2}$, non à la section interceptée
$\pi R_{T}^{2}$).

Trois vigilances traversent le sujet : (i) **calculatrice interdite** — toute application numérique
passe par la table de $log_{10}$ ; (ii) les résultats sont attendus **avec un seul chiffre significatif** ; (iii)
plusieurs questions demandent explicitement un **commentaire** (Q3, Q6, Q17.b, Q18, Q21, Q24.d,
Q28) : une valeur numérique sans phrase de discussion n'est qu'une demi-réponse.
## Partie I — Champ gravitationnel et champ de pesanteur
### Q1

**Stratégie.** Les deux champs sont ceux du cours; l'analogie se lit sur leurs expressions, en identifiant
terme à terme les préfacteurs. Le théorème de Gauss se transpose ensuite en remplaçant $q_{int}$ par
$m_{int}$ et $\epsilon_{0}$ par son analogue.

**Rédaction.** Une masse ponctuelle $m$ et une charge ponctuelle $q$ placées en $O$ créent en $M$, avec
$O\vec M = r \vec{u}_{r}$ :
$G\vec(M) = - \frac{Gm}{r^{2}} \vec{u}_{r}, E\vec(M) = \frac{1}{4\pi\epsilon_{0}} \frac{q}{r^{2}} \vec{u}_{r}.$

L'identification des deux expressions donne les correspondances

$q \leftarrow\rightarrow m$ et $\frac{1}{4\pi\epsilon_{0}} \leftarrow\rightarrow -G,$ soit $\epsilon_{0} \leftarrow\rightarrow -\frac{1}{4\pi G}$

Le signe $-$ traduit le fait que la gravitation est toujours attractive, alors que deux charges de même
signe se repoussent.
Le théorème de Gauss électrostatique s'écrit $\oint\oint_{S} E\vec \cdot dS\vec = \frac{Q_{int}}{\epsilon_{0}}$. En transposant :

$\oint_{S}\oint G\vec(M) \cdot dS\vec = -4\pi G\int\int_{V}\int \mu(P)d\tau = -4\pi GM_{int}$

Énoncé : le flux du champ gravitationnel à travers une surface fermée $S$ est égal à $-4\pi G$ fois la masse
contenue dans le volume $V$ délimité par $S$ ; il ne dépend ni de la forme de $S$, ni de la répartition des
masses extérieures à $S$. $\square$

**Commentaire du correcteur.** L'analogie gravitation-électrostatique est explicitement au programme de MPI (« les analogies avec la gravitation sont centrées sur l'application du théorème de
Gtflhuaéxuosrésètma»ne)t.«nDéàegulaaxtipff,halyuesticechsieagnmunpeetet»esntsatbni:senopurebéncltiiersarenrlteq:usecig'e $S$ nsetesu$-$ tnf(ecerotmntdéreoônleectdqéecureciro $M$ eh $é_{i}\epsilon_{n}r_{t}^{0}$ ene $\leftrightarrow$ cste l $1$ ga$/$ ra $4$ mt $\pi$ ua $G$ ists).e, ienttéérnioeunrcee.rLlee
### Q2

**Stratégie.** La distribution est à symétrie sphérique : on invoque les invariances et les symétries
pour réduire $G\vec$ à une composante radiale ne dépendant que de $r$, puis on applique le théorème de
Gauss sur une sphère de rayon $r$, en distinguant $r \geq R_{T}$ et $r \leq R_{T}$.

**Rédaction.** La distribution est invariante par toute rotation autour de $O$ : $G\vec(M) = G_{T}(r)\vec{u}_{r}$.
Tout plan contenant $O\vec M$ est plan de symétrie de la distribution des masses, donc $G\vec(M)$ appartient
à leur intersection, c'est-à-dire à la droite $(OM)$ : la forme $G_{T}(r)\vec{u}_{r}$ est justifiée.
Sur la sphère $S_{r}$ de centre $O$ et de rayon $r$, le flux vaut $4\pi r^{2}G_{T}(r)$, d'où $4\pi r^{2}G_{T}(r) =$
$-4\pi GM_{int}(r)$.

$\bullet$ Pour $r \geq R_{T}$ : $M_{int} = M_{T} = \frac{4}{3}\pi R_{T}^{3}\mu_{T}$ et

$3$
$G\vec_{T}(M) = -\frac{GM_{T}}{r^{2}} \vec{u}_{r} = -\frac{4\pi G\mu_{T}R_{T}}{3r^{2}} \vec{u}_{r}$

$\bullet$ Pour $r \leq R_{T}$ : $M_{int} = \frac{4}{3}\pi r^{3}\mu_{T}$ et

$G\vec_{T}(M) = -\frac{4\pi G\mu_{T}}{3} r \vec{u}_{r} = -\frac{GM_{T}}{R^{3}} r \vec{u}_{r}$

$T$

Le champ est continu en $r = R_{T}$ et s'annule au centre, comme il se doit.
Contrôle : $M_{T} = \frac{4}{3}\pi R_{T}^{3}\mu_{T}$ ; avec $log(4\pi/3) = log4,19 = 0,62$, $3logR_{T} = 20,43$ et $log 5400 = 3,73$,
on obtient $log M_{T} = 24,78$, soit $M_{T} = 6,0 \cdot 10^{24}$ kg : la masse volumique $\mu_{T} = 5400 kg \cdot m^{-3}$ est
cohérente avec la masse donnée en tête de sujet. $\square$

**Commentaire du correcteur.** La question dit « en tout point de l'espace » : traiter le seul cas
extérieur, c'est répondre à la moitié de la question. L'analyse des symétries n'est pas une formalité
de style : c'est elle qui autorise à sortir $G_{T}(r)$ de l'intégrale de flux. Enfin, le contrôle de cohérence
$\mu_{T} \rightarrow M_{T}$ est le genre de vérification que le sujet rend possible en fournissant les deux données.
### Q3

**Stratégie.** Le principe de superposition s'applique à une décomposition astucieuse : Terre pleine
homogène $+$ sphère de rayon $r^{\prime}$ centrée en $C$ et de masse volumique $\mu_{p} - \mu_{T}$. Cette seconde sphère,
vue de $M$ situé à l'extérieur d'elle, se comporte comme une masse ponctuelle placée en $C$ (théorème
de Gauss, question Q2).

$\vec{u}_{z}$
$Z$

$M$
$C dr\prime$

Terre $\mu T$ pétrole $\mu_{p}$

$O RT$

**Figure 1** – Décomposition par superposition : Terre homogène de masse volumique $\mu_{T}$ augmentée
d'une sphère de rayon $r^{\prime}$, centrée en $C$, de masse volumique algébrique $\mu_{p} -\mu_{T} < 0$. Le point $M$ est
à la surface, sur la verticale $OCZ$, à la distance $d$ de $C$ ; $\vec{u}_{z}$ est dirigé vers l'extérieur.

**Rédaction.** La masse « équivalente » de la sphère correctrice vaut
$m^{\prime} = \frac{4}{3}\pi r^{\prime3} (\mu_{p} - \mu_{T}) < 0.$

Comme $M$ est extérieur à cette petite sphère et que $\vec{u}_{C\rightarrow M} = \vec{u}_{z}$, elle crée en $M$ le champ $-\frac{Gm^{\prime}}{d^{2}} \vec{u}_{z}$.

Par superposition :
$G_{Tp}(M)\vec{u}_{z} = \bigl[-\frac{GM_{T}}{R^{2}}_{T} - \frac{4\pi Gr (\mu_{p} - \mu_{T})}{3d^{2}}^{\prime3}\bigr]\vec{u}_{z}$

Avec $G_{T}(M) = -\frac{GM_{T}}{R^{2}} = -\frac{4}{3}\pi G\mu_{T}R_{T}$, il vient

$T$
$\prime3$
$G_{T}(M) - G_{Tp}(M) = \frac{4\pi Gr (\mu_{p} - \mu_{T})}{3d^{2}},$

$\epsilon = \frac{G_{T}(M) - G_{Tp}(M)}{G_{T}(M)} = \frac{\pi Gr (\mu_{p} - \mu_{T})/d}{- \pi G\mu_{T}R_{T}}_{\frac{4}{3}}^{\frac{4}{3} \prime^{3} 2} =\Rightarrow \epsilon = \bigl(\frac{r^{\prime}}{d}\bigr)^{2} \frac{r^{\prime}}{R_{T}} \bigl(1 - \frac{\mu_{p}}{\mu_{T}}\bigr)$

$\epsilon$ **L** m **e** o $>$ i **c** n **h** $0$ s **a** dp **m** euni **p** ssqe **g** uq **r** eu **a** e $\mu v^{p}$ **i** l **t** a **a** $<$ r **t** o **i** $\mu$ c **o** h $n^{T}$ e, **n** q **e** eut **l**' **d** i $G$ l $e^{T}$ r **v** $e^{p}$ m **ie** $=$ p **n** l **t** a $G$ c $m^{T}$ e, $($ **o** $1$ i **i** l **n**$-$ « **s** $\epsilon$ m **i**$)$ **n** a **t** an **e** vq **n** euc **s** e **e** $G$,» $c^{T}$ dee $<$ qlua $0$ ime:satosnpsehaysos $\vert$ iu $G$ qs $u^{T}$ l $e^{p}$ em $\vert$ pe $=$ onitn $\vert G$ tc $l^{T}$ a $M\vert$ i $($ r. $1$:$-$ le $\epsilon$ p$)$ ét $<$ rol $\vert$ e $Ge^{T}$ s $\vert$ t.

Application numérique. Avec $r^{\prime}/d = 1/2$, $r^{\prime}/R_{T} = 10^{-3}/4$ et $\mu_{p}/\mu_{T} = 1/6$ :

$\epsilon = \frac{1}{4} \times \frac{10^{-3}}{4} \times \frac{5}{6} = \frac{5 \cdot 10^{-3}}{96} \simeq 5,2 \cdot 10^{-5}, \epsilon \simeq 5 \cdot 10^{-5}$

**Commentaire du correcteur.** Le seul vrai piège est la décomposition : il faut superposer la
Terre pleine et une sphère de masse volumique algébrique $\mu_{p} - \mu_{T}$ (et non $\mu_{p}$ seul), sans quoi la
masse est comptée deux fois. Deuxième piège : $\epsilon$ est positif alors que les deux champs sont négatifs;
conclure « $\epsilon > 0$ donc le champ augmente » est un contresens de signe. Sur le commentaire final :
$\epsilon \simeq 5 \cdot 10^{-5}$ est plus de mille fois supérieur à la précision relative $10^{-8}$ des gravimètres. Une telle
poche est donc **très largement détectable** : c'est le principe de la prospection gravimétrique.
## Partie II — Forme de la Terre
### Q4

**Stratégie.** On applique le principe fondamental de la dynamique à un point matériel dans le
référentiel terrestre $R^{\prime}$, non galiléen car en rotation uniforme par rapport au référentiel géocentrique
supposé galiléen. Le poids est défini comme la somme de l'attraction gravitationnelle et de la force
d'inertie d'entraînement.

**Rédaction.** $R^{\prime}$ est en rotation uniforme de vecteur $\Omega\vec = \Omega\vec{u}_{z}$ autour de l'axe fixe $OZ$ du référentiel
géocentrique. Pour un point $M$ de $R^{\prime}$, l'accélération d'entraînement est celle du point coïncidant,
animé d'un mouvement circulaire uniforme de rayon $HM$ autour de l'axe des pôles : $\vec{a}_{e} = -\Omega^{2}H\vec M$.
La force d'inertie d'entraînement vaut donc $F\vec_{e} = -m\vec{a}_{e} = +m\Omega^{2}H\vec M$ (force centrifuge, dirigée
perpendiculairement à l'axe, vers l'extérieur).
En définissant le poids comme ce qu'indique un dynamomètre auquel la masse est suspendue et
immobile dans $R^{\prime}$ (la force de Coriolis $-2m\Omega\vec \wedge \vec{v}_{R}\prime$ est alors nulle) :

$P\vec = m\vec{g}(M) = - \frac{GM_{T} m}{r^{2}}\vec{u}_{r} + m\Omega^{2}H\vec M$

$t_{erme} d_{'in}\{_{ertie}\}\{_{d'ent}\}_{raînement}$
$t_{er}\{_{me gra}\}_{v}\{_{itation}\}_{nel}$

ce qui est bien l'expression de l'énoncé. $\square$

Ordre de grandeur. Le terme d'entraînement étant petit (cf. Q6),

$g \simeq \frac{GM_{T}}{R^{2}} : log g = logG + log M_{T} - 2log R_{T} = -10,17 + 24,78 - 13,62 = 0,99$

$T$

d'où $g \simeq 9,8 m \cdot s^{-2} \approx 10 m \cdot s^{-2}$ .

**Commentaire du correcteur.** Il faut nommer les deux référentiels et dire pourquoi $R^{\prime}$ n'est pas
galiléen; l'expression $\vec{a}_{e} = -\Omega^{2}H\vec M$ n'est valable que pour une rotation uniforme autour d'un axe
fixe — c'est exactement le cadre du programme MPI. Erreur classique : écrire $F\vec_{e} = -m\Omega^{2}H\vec M$
(signe inversé, force centripète), ce qui ferait un poids plus fort à l'équateur qu'aux pôles, à rebours
de l'observation.
### Q5

**Stratégie.** On majore la force de Coriolis par $2m\Omega v$ et on la compare à $mg$ ; l'application numérique est un simple produit.

**Rédaction.** $F\vec_{c} = -2m\Omega\vec \wedge \vec{v}_{R}\prime$, donc $\Vert F\vec_{c}\Vert \leq 2m\Omega v$ (l'égalité correspond à une vitesse perpendiculaire à l'axe des pôles). Pour le TGV, $v = 100 m \cdot s^{-1}$ :

$\frac{\Vert F\vec_{c}\Vert}{\Vert P\vec\Vert} \leq \frac{2\Omega v}{g} = \frac{2 \times 7,3 \cdot 10^{-5} \times 10^{2}}{9,8} = \frac{1,46 \cdot 10^{-2}}{9,8} \simeq 1,5 \cdot 10^{-3}.$

$\frac{\Vert F\vec_{c}\Vert}{\Vert P\vec\Vert} \lesssim 1,5 \cdot 10^{-3} \ll 1$

La force de Coriolis représente au plus $0,15 \%$ du poids : elle est légitimement négligeable devant
lui. $\square$

**Commentaire du correcteur.** C'est une majoration, pas une égalité : l'écrire comme une égalité
revient à oublier le produit vectoriel. Attention aussi à ne pas conclure que la force de Coriolis est «
sans effet » : elle est négligeable devant le poids, mais elle reste responsable de la déviation vers la
droite des masses d'air dans l'hémisphère nord et de l'usure asymétrique des rails — l'effet est faible
mais séculaire, donc observable.
### Q6

**Stratégie.** On majore $\Vert H\vec M\Vert = r sin\theta$ par $R_{T}$ à la surface, et on forme le quotient des deux termes
de la question Q4.

**Rédaction.** À la surface, $r = R_{T}$ et $\Vert H\vec M\Vert = R_{T} sin\theta \leq R_{T}$. Donc

$\frac{\Vert m\Omega^{2}H\vec M\Vert}{\Vert GM_{T}m\vec u_{r}/r^{2}\Vert} = \frac{\Omega R_{T} sin\theta}{GM_{T}/R^{2}} \leq \frac{\Omega R_{T}}{GM_{T}} \equiv \eta,$
$2 2 3$

$T$
la borne étant atteinte à l'équateur ( $\theta = \pi/2$).

$2 3$
$\eta = \frac{\Omega R_{T}}{GM_{T}}$

Application numérique (table de $log_{10}$) :

$log \eta = 2log \Omega + 3log R_{T} - log G - log M_{T} = 2(-4,14) + 3(6,81) + 10,17 - 24,78 = -2,46,$

$\eta \simeq 3,5 \cdot 10^{-3} \approx 3 \cdot 10^{-3}$

**Commentaire du correcteur.** Le mot « majoré » de l'énoncé impose de dire où se situe le
maximum ( $sin\theta = 1$, équateur) : sans cela on n'a pas montré que $\eta$ est bien une borne supérieure.
Commentaire attendu : $\eta \sim 3\cdot10^{-3}$, donc le champ de pesanteur diffère du champ gravitationnel de
quelques pour mille seulement — la verticale n'est pas rigoureusement radiale et $g$ varie d'environ
$0,3 \%$ entre pôle et équateur, écart parfaitement mesurable en gravimétrie mais invisible en mécanique
élémentaire.
### Q7

**Stratégie.** Pour chaque force, on identifie $\delta W = -dE_{p}$. Le terme gravitationnel est du cours;
pour la force centrifuge on paramètre par la distance à l'axe $\rho = \Vert H\vec M\Vert$, seule variable dont dépend
la force.

**Rédaction. a)** $F\vec_{G} = -\frac{GM_{T}m}{r^{2}}\vec{u}_{r}$ et $\delta W = F\vec_{G} \cdot d\vec{r} = -\frac{GM_{T}m}{r^{2}}dr = -d\bigl(\frac{GM_{T}m}{r}\bigr)$, donc $E_{pG} =$

$-\frac{GM_{T}m}{r} +$ cte. La constante est nulle si $E_{pG} \rightarrow 0$ quand $r \rightarrow \infty$ :

$E_{pG}(M) = -\frac{GM_{T} m}{r}$

**b)** Notons $\rho = \Vert H\vec M\Vert$ la distance de $M$ à l'axe des pôles et $\vec{u}_{\rho}$ le vecteur unitaire correspondant, de sorte que $F\vec_{e} = m\Omega^{2}\rho\vec{u}_{\rho}$. En décomposant un déplacement élémentaire en coordonnées
cylindriques d'axe $OZ$, $d\vec\ell = d\rho\vec{u}_{\rho} + \rho d\varphi\vec{u}_{\varphi} + dz \vec{u}_{z}$, il vient

$\delta W = F\vec_{e} \cdot d\vec\ell = m\Omega^{2}\rho d\rho = d\bigl(\frac{1}{2}m\Omega^{2}\rho^{2}\bigr) = -dE_{pe}.$

Le travail ne dépend donc que de $\rho$ : $F\vec_{e}$ dérive bien d'une énergie potentielle, et $E_{pe} = -\frac{1}{2}m\Omega^{2}\rho^{2}+$ cte.
En $r = 0$ on a $\rho = 0$, donc la constante est nulle :

$E_{pe}(M) = -\frac{1}{2}m\Omega^{2} \Bigl(H\vec M\Bigr)^{2}$

ce qui est l'expression demandée. $\square$
**c)** En coordonnées sphériques, $\Vert H\vec M\Vert = r sin\theta$, d'où par addition des deux contributions :

$E_{pp}(M) = -\frac{GM_{T} m}{r} - \frac{1}{2}m\Omega^{2}r^{2} sin^{2} \theta$

**Commentaire du correcteur.** Le point délicat est le **b)** : il faut expliciter le déplacement élémentaire pour montrer que seules les variations de $\rho$ travaillent (les composantes selon $\vec{u}_{\varphi}$ et $\vec{u}_{z}$ donnent
un travail nul). Le signe $-$ de $E_{pe}$ est celui d'un « puits inversé » : la force centrifuge éloigne de
l'axe, donc l'énergie potentielle décroît quand $\rho$ augmente. Enfin, la conversion $\Vert H\vec M\Vert = r sin\theta$ doit
être justifiée par un schéma ou une phrase : c'est la seule étape géométrique du c).

### Q8

**Stratégie.** On écrit $E_{pp}(M) = E_{pp}(N)$ (le pôle Nord, où $\theta = 0$ et $r = r_{n}$), on résout en $r$, et
on linéarise : le terme centrifuge étant petit devant le terme gravitationnel (rapport $\eta \sim 3 \cdot 10^{-3}$,
question Q6), un développement au premier ordre suffit, avec $r \simeq r_{n}$ dans le terme correctif.

**Rédaction.** En $N$ : $\theta = 0$, donc $E_{pp}(N) = -GM_{T}m/r_{n}$. La condition $M \in (\Sigma)$ s'écrit

$-\frac{GM_{T}}{r} - \frac{1}{2}\Omega^{2}r^{2} sin^{2} \theta = -\frac{GM_{T}}{r_{n}} \Leftarrow\Rightarrow \frac{1}{r} = \frac{1}{r_{n}} - \frac{\Omega^{2}r^{2} sin^{2} \theta}{2GM_{T}}.$

Soit
$r = \frac{r_{n}}{2 2 2}.$
$1 - \frac{r_{n}\Omega r sin \theta}{2GM_{T}}$

Le terme soustrait est de l'ordre de $\eta/2 \ll 1$; au premier ordre on peut y remplacer $r$ par $r_{n}$ et
développer $(1 - x)^{-1} \simeq 1 + x$ :

$r(\theta) \simeq r_{n} \bigl(1 + \epsilon sin^{2} \theta\bigr)$ avec $\epsilon = \frac{\Omega r_{n}}{2GM_{T}}^{2 3} = \frac{\eta}{2} \bigl(\frac{r_{n}}{R_{T}}\bigr)^{3}$

Comme $r_{n} \simeq R_{T}$, $\epsilon \simeq \eta/2 \simeq 1,7 \cdot 10^{-3}$.

$(\Sigma)$ est un ellipsoïde de révolution aplati aux pôles : $r$ est minimal en $\theta = 0$ et $\theta = \pi$ (valeur $r_{n}$)
et maximal en $\theta = \pi/2$ (valeur $r_{e}$).

axe des pôles $Z$

$N$

$rn \theta$

plan équatorial
$r_{e}$

$r(\theta) = r_{n}(1 + \epsilon sin^{2} \theta)$
( $\epsilon$ très exagéré)

**Figure 2** – Trace de l'équipotentielle $(\Sigma)$ dans un plan méridien (trait plein), comparée à la sphère
de rayon $r_{n}$ (pointillés). L'aplatissement, de l'ordre de $2 \cdot 10^{-3}$, est volontairement exagéré d'un
facteur $\sim 150$.

Dans le plan équatorial, $\theta = \pi/2$ donc $r_{e} = r_{n}(1 + \epsilon)$, d'où

$\epsilon^{\prime} = \frac{r_{e} - r_{n}}{r_{n}} = \epsilon = \frac{\eta}{2} \bigl(\frac{r_{n}}{R_{T}}\bigr)^{3} \simeq 1,7 \cdot 10^{-3} \approx \frac{1}{580}$

**Commentaire du correcteur.** Trois exigences : (i) dire explicitement que le développement se
fait au premier ordre en $\eta$ et que c'est cela qui autorise à poser $r \simeq r_{n}$ dans le terme correctif —
sinon l'équation en $r$ est cubique; (ii) ne pas confondre $\epsilon$ (paramètre de la forme approchée) et $\epsilon^{\prime}$

(aplatissement), qui coïncident ici mais pour une raison qu'il faut écrire; (iii) le dessin doit porter les
points remarquables ( $N$, $r_{n}$, $r_{e}$) et signaler que l'échelle radiale est exagérée. Commentaire physique
bienvenu : l'aplatissement réel de la Terre vaut $1/298$, soit environ le double du résultat obtenu —
l'écart vient de ce que la Terre est déformable : le bourrelet équatorial crée lui-même un excès de
masse qui renforce l'aplatissement, effet que ce modèle à répartition sphérique de masse ignore.
## Partie III — Détermination optique du champ de pesanteur
### Q9

**Stratégie.** a) On dérive $g(z) = GM_{T}/(R_{T} + z)^{2}$ au premier ordre en $h/R_{T}$. b) Chute libre sans
vitesse initiale sur un axe orienté vers le bas.

**Rédaction. a)** À l'altitude $h$, $g(h) = \frac{GM_{T}}{(R_{T} + h)^{2}} = g(0)\bigl(1 + \frac{h}{R_{T}}\bigr)^{-2}$. Comme $h/R_{T} \sim 1,6 \cdot$

$10^{-7} \ll 1$ :

$\frac{g(h) - g(0)}{g(0)} \simeq - \frac{2h}{R_{T}} = -\frac{2 \times 1}{6,4 \cdot 10^{6}} \simeq -3,1 \cdot 10^{-7}, \vert\frac{\Delta g}{g}\vert \simeq 3 \cdot 10^{-7}$

Sur une chute de $1 m$, $g$ varie de trois dix-millionièmes : le supposer uniforme est amplement justifié
(on verra en Q10 que la chute réellement exploitée n'excède même pas quelques micromètres). $\square$

**b)** Dans la chambre vide, $C_{1}$ n'est soumis qu'à son poids : le mouvement est uniformément
accéléré. Sur l'axe vertical descendant d'origine $O_{1,0}$, avec $z_{1}(0) = 0$ et $z\dot_{1}(0) = 0$ :

$z_{\ddot{1}} = g =\Rightarrow z_{1}(t) = \frac{1}{2} g t^{2}$

**Commentaire du correcteur.** Le signe de la variation relative est négatif ( $g$ diminue avec l'altitude) : l'énoncé demande la quantité algébrique, la donner positive est une faute de lecture. Pour le
b), l'orientation de l'axe est imposée par l'énoncé (« axe vertical descendant ») : c'est ce qui donne
$+\frac{1}{2}gt^{2}$ et non $-\frac{1}{2}gt^{2}$ ; toute la suite en dépend.
### Q10

**Stratégie.** a) On suit les deux chemins sur la figure 3(a) et on utilise deux propriétés : le rectangle
$OJHK$ (les côtés opposés sont égaux) et la propriété du coin de cube (le chemin optique aller-retour
vaut deux fois la distance au sommet, à une constante additive près). b) Deux minima consécutifs
correspondent à une variation de $\delta$ égale à $\lambda$; on relie $\Delta_{q}$ à $q\lambda$ puis on isole $g$. c) On identifie la
grandeur qui dépend linéairement de $q$.

$O_{1,0}$

$P$
$O_{1}$
$C_{1}$

$\vec{g}$
$S_{p3}$
$S O J$
Laser
$S_{p1} O_{1}O_{2}$

$K H$

$S_{p2} M$

$\frac{C_{2}}{O_{2}}$

**F** (2 **i**) **gu**: **r** $O$ **e** $\rightarrow$ **3** – $C$ Int $\rightarrow$ erf $O$ éro $\rightarrow$ mè $K$ tre $\rightarrow$ de $C$ Ma $\rightarrow$ ch-Z $K$ eh $\rightarrow$ nd $H$ er d $\rightarrow$ e l $J$ a fi $\rightarrow$ gu $P$ re.3L(ae)cdouinsudjeetc.uBbreas $C$ (1)to:m $O$ be $\rightarrow$ en $J$ c $\rightarrow$ hu $P$ te. Blibrares

$1 2 1$
depuis $O_{1,0}$.

**Rédaction. a)** Les deux rayons sont issus du même point $S$ et se recombinent en $J$ puis arrivent
emnar $P$ ch:e.les portions $S \rightarrow O$ et $J \rightarrow P$ sont communes et n'interviennent pas dans la différence de

**Rayon (1)** : transmis en $O$ par $S_{p1}$, il parcourt $OJ$, puis est réfléchi en $J$ vers $P$.
**yon (2)** : réfléchi vers le haut en $O$, il est renvoyé vers le bas par le coin de cube $C_{1}$ (chemin
$\frac{Ra}{OO_{1}}$
$2$ à une constante près), traverse $S_{p1}$, descend jusqu'en $K$, traverse $S_{p2}$, est renvoyé vers le haut
par $C_{2}$ (chemin $2KO_{2}$), est réfléchi en $K$ vers la droite, atteint le miroir $M$ en $H$, remonte jusqu'en
$J$ et y est transmis vers $P$.
L'indice de l'air valant $n = 1$, les chemins optiques sont les longueurs géométriques et

$\delta(P,t) = \Bigl[2OO_{1} + OK + 2KO_{2} + KH + HJ\Bigr] - OJ.$

Or $OJHK$ est un rectangle : $KH = OJ$ et $HJ = OK$. Il reste

$\delta(P,t) = 2\bigl(OO_{1} + OK + KO_{2}\bigr) = 2O_{1}O_{2}.$

Sur l'axe vertical descendant d'origine $O_{1,0}$, $O_{1}$ est à la cote $z_{1}(t) = \frac{1}{2}gt^{2}$ et $O_{2}$ à la cote $z_{2} = 0,3$
m, donc $O_{1}O_{2} = z_{2} - z_{1}(t)$ :

$\delta(P,t) = 2\bigl(z_{2} - z_{1}(t)\bigr) = 2z_{2} - g t^{2}$

La différence de marche **décroît** au cours d $\bigl[$ u temps, et de p $\bigr]$ lus en plus vite. $\square$

**b)** L'intensité au point $P$ vaut $I = 2I_{0} 1 + cos(2\pi\delta/\lambda)$ (deux ondes cohérentes de même amplitude, aucun déphasage supplémentaire aux réflexions) : elle est minimale lorsque $\delta = (2k + 1)\lambda/2$,
$k \in \mathbb{Z}$. Deux minima successifs correspondent donc à une variation de $\delta$ de $\lambda$ en valeur absolue;
comme $\delta$ décroît, le $q$-ième minimum après $t$ vérifie $\delta(P,t ) = \delta(P,t ) - q\lambda$ :
$\frac{0 q 0}{\Delta = \delta(P,t ) - \delta(P,t ) = -g \bigl(t^{2} - t^{2}\bigr) = -q\lambda}$

$\frac{q q 0 q 0}{:}$

d'où, puisque $t_{q} > t_{0} > 0$
$g = \frac{q \lambda}{t^{2} - t^{2}}$

$q 0$

Contrôle sur la figure 3(b) : le premier minimum est atteint vers $t_{0} \simeq 1,6 \cdot 10^{-4} s$ et le suivant
vers $t_{1} \simeq 3,0\cdot10^{-4} s$, d'où $g \simeq \frac{6,33 \cdot 10^{-7}}{9,0 \cdot 10^{-8} - 2,6 \cdot 10^{-8}} \simeq 9,8 m \cdot s^{-2}$ : la formule est cohérente avec le

$\sqrt{t^{2} + q\lambda/g} \surd$
graphe. On comprend aussi pourquoi les minima se resserrent : $t_{q} = 0$ croît comme $q$.
**c)** La relation précédente se réécrit
$t_{q}^{2} - t_{0}^{2} = \frac{\lambda}{g} q.$

La fonction cherchée est donc
$y(q) = t_{q}^{2} - t_{0}^{2}$

fonction linéaire de $q$, de pente $a = \lambda/g$ et d'ordonnée à l'origine nulle. On mesure les instants $t_{q}$
des minima successifs, on porte $t_{q}^{2} - t_{0}^{2}$ en fonction de $q$, on ajuste une droite passant par l'origine
et on en déduit $g = \lambda/a$.
Les mesures donnent $y(q) = 64598q$, les temps étant exprimés en microsecondes : la pente vaut
$a = 64598 \mu s^{2} = 6,4598 \cdot 10^{-8} s^{2}$. Sans effectuer la division, on vérifie le résultat annoncé par le
produit, plus simple :
$a \times 9,7961 = 6,4598 \cdot 10^{-8} \times 9,7961 = 6,3282 \cdot 10^{-7} m = 632,82 nm = \lambda.$

Donc $g = \lambda/a$ vaut bien
$g = 9,7961 m \cdot s^{-2}$
et l'accord des cinq chiffres significatifs valide la mesure. $\square$

**Commentaire du correcteur.** Le a) est la question pivot de la partie et la seule qui demande
de lire la figure 3(a) : il faut suivre les deux bras et remarquer la simplification par le rectangle
$OJHK$, sans laquelle on traîne des longueurs inconnues. Deuxième point de rigueur : la propriété
du coin de cube (le chemin aller-retour ne dépend que de la position du sommet, l'orientation restant
fixe puisque la chute est « parallèlement à lui-même ») — c'est elle qui justifie le facteur $2$ et fait
de ce dispositif un gravimètre. Erreurs classiques : oublier ce facteur $2$ (on trouve alors $g$ doublé);
confondre minima et maxima (ils donnent le même $\Delta_{q}$ en valeur absolue, donc la même formule,
mais il faut le dire); enfin, en c), oublier que les temps sont en microsecondes — l'unité de la pente
( $\mu s^{2}$) est ici toute l'astuce du « sans effectuer le calcul numérique ».
## Partie IV — Le calcaire et l'argile

**Partie IV.1 — Obtention d'un ciment**

**Q11**

**Stratégie.** Chaque composant est écrit dans l'énoncé sous sa forme « oxydes » ( $3CaO\cdot SiO_{2}$, etc.) :
la deuxième ligne du tableau 2 donne directement la stœchiométrie des quatre réactions.

**Rédaction.** Toutes les espèces sont solides, à $1450 \circ$ C :

(A) $3CaO_{(s)} + SiO_{2,(s)} -\rightarrow Ca_{3}SiO_{5,(s)}$
(B) $2CaO_{(s)} + SiO_{2,(s)} -\rightarrow Ca_{2}SiO_{4,(s)}$
(C) $3CaO_{(s)} + Al_{2}O_{3,(s)} -\rightarrow Ca_{3}Al_{2}O_{6,(s)}$
(D) $4CaO_{(s)} + Al_{2}O_{3,(s)} + Fe_{2}O_{3,(s)} -\rightarrow Ca_{4}Al_{2}Fe_{2}O_{10,(s)}$

Vérification des masses molaires : $3\times56+60 = 228 = M_{5}$ ; $2\times56+60 = 172 = M_{6}$ ; $3\times56+102 =$
$270 = M_{7}$ ; $4 \times 56 + 102 + 160 = 486 = M_{8}$. Chaque équation est équilibrée en masse comme en
éléments. $\square$

**Commentaire du correcteur.** Rien de subtil, mais deux exigences de forme : préciser l'état
physique (tout est solide, c'est une cuisson en four) et vérifier l'équilibrage par les masses molaires
— vérification que le tableau 2 rend immédiate et qui sécurise la suite, puisque ce sont ces coefficients
qui peupleront la matrice de la question suivante.

**Q12**

**Stratégie.** On raisonne sur $100 g$ de mélange. La masse d'un oxyde consommée par un composant
est celle qu'il contient : dans $1 g$ de $A$, il y a $3M_{1}/M_{5}$ gramme de $CaO$, etc. Les hypothèses (H1)–
(H4) disent que tout est réparti, donc chaque $p_{i}$ ( $i \leq 4$) est la somme des contributions des quatre
composants.

**Rédaction.** Notons $\beta_{ij}$ la masse d'oxyde $i$ contenue dans une unité de masse du composant $j$ ;
d'après Q11 :
$\beta_{ij} = \frac{\nu_{ij} M_{i}}{M_{j+4}},$

où $\nu_{ij}$ est le nombre de motifs de l'oxyde $i$ dans le composant $j$. Les hypothèses (H1) à (H4) traduisent
exactement le fait que les bilans de masse se referment, d'où $\mathtt{o}\mathtt{x}\mathtt{y} = \mathtt{g}\mathtt{o}\mathtt{b} \cdot \mathtt{c}\mathtt{i}\mathtt{m}$ avec
$\left(\frac{3M_{1}}{M_{5}} \frac{2M_{1}}{M_{6}} \frac{3M_{1}}{M_{7}} \frac{4M_{1}}{M_{8}}\right)$

$\mathtt{g}\mathtt{o}\mathtt{b} = \left(\left( \frac{M_{2}}{M_{5}} \frac{M_{2}}{M_{6}} 0 0 \right)\right)$

$\left( 0 0 \frac{M_{3}}{M_{7}} \frac{M_{3}}{M_{8}} \right)$

$\left( 0 0 0 \frac{M_{4}}{M_{8}} \right)$

Les lignes $2$, $3$ et $4$ traduisent respectivement (H3) (la silice n'est que dans $A$ et $B$), (H2) (l'alumine
n'est que dans $C$ et $D$) et (H1) (l'oxyde de fer n'est que dans $D$); la ligne $1$ traduit (H4).

**Ligne 5 du script :**
```
5 gob=np.array([[3*M1/M5, 2*M1/M6, 3*M1/M7, 4*M1/M8],
[ M2/M5, M2/M6, 0, 0],
[ 0, 0, M3/M7, M3/M8],
[ 0, 0, 0, M4/M8]])
```
Contrôles. (i) La matrice est triangulaire par blocs avec des pivots non nuls sur la diagonale des
blocs : elle est inversible, la ligne 6 a bien un sens. (ii) Chaque colonne est de somme $1$ : par exemple
pour $A$, $(3 \times 56 + 60)/228 = 1$; pour $D$, $(4 \times 56 + 102 + 160)/486 = 1$. C'est la conservation de la
masse, et $\sum p_{i} = \sum p_{j} = 100$ en découle. (iii) Exécuté avec l'exemple de la ligne 4, le script renvoie
$\mathtt{c}\mathtt{i}\mathtt{m} \simeq (2,5 ; 66,9 ; 15,3 ; 15,3)$, de somme $100$ : le mélange proposé, pauvre en chaux, donne surtout
du composant $B$. $\square$

**Remarque.** La ligne 2 du script pose $\mathtt{M}4 = 159$ alors que $M(Fe_{2}O_{3}) = 2\times56+3\times16 = 160$, valeur
du tableau 1; la ligne 3 donne alors $M_{8} = 485$ au lieu des $486$ du tableau 2. L'écart, de $0,2 \%$, est
sans effet sur le résultat; on le signale et on poursuit avec les valeurs du script, comme le demande
le préambule du sujet en cas d'anomalie d'énoncé.

**Commentaire du correcteur.** Le piège est le sens de la matrice : l'énoncé impose $\mathtt{o}\mathtt{x}\mathtt{y} = \mathtt{g}\mathtt{o}\mathtt{b}\cdot\mathtt{c}\mathtt{i}\mathtt{m}$,
donc les colonnes sont indexées par les composants du ciment et les lignes par les oxydes. Écrire
la transposée donne un script qui tourne et un résultat faux. Deuxième piège : $\beta_{ij}$ est un rapport
de masses, pas un rapport molaire — d'où le $M_{i}$ au numérateur et le $M_{j+4}$ au dénominateur. La
vérification « somme des colonnes $= 1$ » est le meilleur garde-fou et se fait de tête.

**Partie IV.2 — Les pluies acides**

**Q13**

**Stratégie.** a) Deux acidités successives, donc deux équilibres avec l'eau. b) Sur un diagramme de
distribution, on classe les espèces par pH croissant de prédominance : forme la plus acide à gauche,
la plus basique à droite. c) À l'intersection de deux courbes voisines (à $50 \%$ chacune), les deux
espèces d'un même couple ont même concentration, donc $pH = pK_{a}$.

**Rédaction. a)** Les deux équilibres, avec les quotients de réaction (activités confondues avec les
concentrations, référence $c^{\circ} = 1 mol \cdot L^{-1}$) :

$- + - +$
$H_{2}CO_{3,(aq)} + H_{2}O_{(\ell)} = HCO_{3,(aq)} + H_{3}O_{(aq)}, Q_{1} = \frac{[HCO_{3} ][H_{3}O ]}{[H_{2}CO_{3}]c^{\circ}}$

$- 2- + 2- +$
$HCO_{3,(aq)} + H_{2}O_{(\ell)} = CO_{3,(aq)} + H_{3}O_{(aq)}, Q_{2} = \frac{[CO_{3} ][H_{3}O ]}{[HCO^{-}]c^{\circ}}$

$3$

À l'équilibre, $Q_{1} = K_{a1}$ et $Q_{2} = K_{a2}$. L'eau, solvant, n'apparaît pas dans les quotients (activité
égale à $1$).
**b)** La courbe (1) domine à pH faible : c'est l'acide le plus fort du diacide, $CO_{2,(aq)},H_{2}O$ (noté
$H_{2}CO_{3}$). La courbe (3) domine à pH élevé : c'est la base la plus forte, $CO_{3}^{2-}$. La courbe (2), en
cloche, est l'ampholyte intermédiaire :

$(1) = CO_{2,(aq)},H_{2}O ; (2) = HCO_{3}^{-} ; (3) = CO_{3}^{2-}$

**c)** Sur la figure 4, les courbes (1) et (2) se croisent à $50 \%$ pour $pH = 6,0$, les courbes (2) et (3)
pour $pH \simeq 9,8$. En ces points, $[HCO_{3}^{-}] = [H_{2}CO_{3}]$ puis $[CO_{3}^{2-}] = [HCO_{3}^{-}]$, donc $K_{a} = [H_{3}O^{+}]$ :

$pK_{a1} = 6,0 \Rightarrow K_{a1} = 1 \cdot 10^{-6} ; pK_{a2} \simeq 9,8 \Rightarrow K_{a2} \simeq 1,6 \cdot 10^{-10} \approx 2 \cdot 10^{-10}$

Contrôle : le maximum de la courbe (2) doit se situer en $pH = \frac{1}{2}(pK_{a1} + pK_{a2}) = 7,9$ et valoir
$\bigl($ u $1$ n $+$ pe $2$ u $\cdot$ m $10o^{-}$ i $n^{(p}s^{K}d^{a}e^{2-}1^{p}0^{K}0^{a1}\%^{)/})^{2}$. $\bigr)^{-}L^{1}$ a $\simeq$ lec $9$ t $7$ u$,$ r $5$ e $\%$ est: cd'oenstc bcoiehnérceenqteu.e montre le graphe (sommet vers pH $\simeq 8$, $\square$ à

$100$

)
%( $75$
e
g
atn $50$
ecr
u
op $25$

$0$
$2 3 4 5 pK6a1 7 8 9 pK1a02 11 12 13$
pH

(1) $CO2,aq,H2O$ (2) $HCO_{3}^{-}$ (3) $CO_{3}^{2-}$

**Figure 4** – Diagramme de distribution reconstruit avec $pK_{a1} = 6,0$ et $pK_{a2} = 9,8$ : il se superpose
à la figure 4 du sujet, ce qui valide la lecture graphique des deux constantes.

**Commentaire du correcteur.** L'attribution des courbes ne se devine pas, elle se justifie : « la
forme la plus acide prédomine à pH faible » est l'argument attendu, et l'ampholyte est la seule à
passer par un maximum. En c), il faut dire pourquoi le point d'intersection à $50 \%$ donne $pH = pK_{a}$
(égalité des concentrations dans la relation d'Henderson); lire l'abscisse sans cette phrase, c'est
perdre le raisonnement. Piège de lecture : le graphe est gradué tous les $0,2$ d'unité pH, il faut le
relever avec cette précision et ne pas se contenter des valeurs de mémoire du couple $CO_{2}/HCO_{3}^{-}$.

**Q14**

**Stratégie.** L'énoncé fournit une donnée décisive : la concentration en $CO_{2}$ dissous est imposée
constante par l'équilibre avec l'atmosphère. On n'a donc pas de bilan de matière à écrire sur l'acide :
$[H_{2}CO_{3}] = c$ quoi qu'il arrive. Il reste l'électroneutralité, dans laquelle on justifie deux approximations avant de les faire.

**Rédaction.** Espèces en solution : $H_{2}CO_{3}$, $HCO_{3}^{-}$, $CO_{3}^{2-}$, $H_{3}O^{+}$, $OH^{-}$. Notons $h = [H_{3}O^{+}]$.

Relations exactes :

$- 2- - -$
$[H_{2}CO_{3}] = c, [HCO_{3} ] = \frac{K_{a1}c}{h}, [CO_{3} ] = \frac{K_{a2}[HCO_{3} ]}{h} = \frac{K_{a1}K_{a2}c}{h^{2}}, [OH ] = \frac{K_{e}}{h},$

et l'électroneutralité : $h = [HCO_{3}^{-}] + 2[CO_{3}^{2-}] + [OH^{-}]$.

Approximations, à valider a posteriori : la solution est acide, donc on néglige d'abord $[OH^{-}]$; et
$K_{a2} \ll K_{a1}$, donc la seconde acidité est très peu avancée et $2[CO_{3}^{2-}] \ll [HCO_{3}^{-}]$. Il reste

$h \simeq [HCO_{3} ] = \frac{K_{a1}c}{h} =\Rightarrow h = =\Rightarrow pH = \frac{1}{2} (pK_{a1} - log c)$
$- \sqrt{K_{a1} c}$

Application numérique avec $pK_{a1} = 6,0$ et $c = 1,0 \cdot 10^{-5} mol \cdot L^{-1}$ :

$pH = \frac{1}{2}(6,0 + 5,0) = 5,5$

d'où toutes les concentrations (en $mol \cdot L^{-1}$) :

$[H_{3}O^{+}] = 10^{-5,5} = 3,2 \cdot 10^{-6} \approx 3 \cdot 10^{-6} [HCO_{3}^{-}] = \frac{K_{a1}c}{h} = 3,2 \cdot 10^{-6} \approx 3 \cdot 10^{-6}$

$-5 2- - -10$
$[H_{2}CO_{3}] = c = 1,0 \cdot 10 [CO_{3} ] = \frac{K_{a2}[HCO_{3} ]}{h} = K_{a2} \simeq 1,6 \cdot 10$

$[OH^{-}] = \frac{K_{e}}{h} = 3,2 \cdot 10^{-9}$

Validation des approximations : $[OH^{-}]/h = 10^{-3}$ et $2[CO_{3}^{2-}]/[HCO_{3}^{-}] = 1 \cdot 10^{-4}$ : les deux termes
négligés pèsent moins de $0,1 \%$ dans l'électroneutralité, l'approximation est justifiée. On note aussi
que $[HCO_{3}^{-}]/c \simeq 0,32$ : l'acide est dissocié à $32 \%$, mais cela ne change rien puisque $c$ est imposée
par l'équilibre avec la phase gazeuse. $\square$

Commentaire physique. Une eau de pluie en équilibre avec le $CO_{2}$ atmosphérique est naturellement acide, $pH \simeq 5,5$, sans aucune pollution. C'est la référence par rapport à laquelle on qualifie
une pluie d'« acide » : ce sont les oxydes de soufre et d'azote qui font descendre le pH nettement en
dessous de $5$.

**Commentaire du correcteur.** Deux pièges spécifiques. (i) Le réflexe « acide faible de concentration $C$ » conduirait à écrire un bilan de matière $C = [H_{2}CO_{3}] + [HCO_{3}^{-}] + ...$ : c'est faux ici,
l'énoncé impose $[H_{2}CO_{3}] = c$ constante (système ouvert, en équilibre avec le gaz). (ii) Le programme

MPI précise qu'« aucune formule de calcul de pH n'est exigible » : il faut donc établir la relation
à partir de l'électroneutralité et des constantes, en énonçant les approximations avant de les faire
et en les validant après — une formule sortie de nulle part ne vaut rien. Enfin l'énoncé demande «
toutes les concentrations » : les cinq espèces, $OH^{-}$ compris.
## Partie V — Quelques propriétés thermodynamiques de la Terre

**Partie V.1 — Mesure de la conductivité thermique d'une roche**

**Q15**

**Stratégie.** Définition par analogie électrique, puis expression obtenue en intégrant la loi de Fourier
en géométrie unidimensionnelle et en régime stationnaire sans source.

**Rédaction.** Définition. En régime stationnaire, pour un conducteur thermique traversé par un
flux thermique $\Phi$ (en W) de la face « amont » à température $T_{1}$ vers la face « aval » à température
$T_{2}$, la résistance thermique est

$R_{th} = \frac{T_{1} - T_{2}}{\Phi} (K \cdot W^{-1})$

— exact analogue de $R = U/I$, avec $\Phi \leftrightarrow I$ et $T \leftrightarrow V$ .
Expression. Loi de Fourier : $\vec{\jmath} = -\lambda gradT$. En régime stationnaire et sans source, le flux $\Phi = js$ se
conserve le long du barreau, donc $j$ est uniforme et $dT/dz = -j/\lambda$ est constant : $T_{1}-T_{2} = \frac{j l}{\lambda} = \frac{\Phi l}{\lambda s}$,

d'où
$R_{th} = \frac{l}{\lambda s}$

$\square$

**Commentaire du correcteur.** L'expression $l/\lambda s$ n'est valable qu'en régime stationnaire, sans
source interne et pour un flux uniforme perpendiculaire à la section : ces trois hypothèses figurent
dans l'énoncé, il faut les citer en les utilisant. La définition est demandée et l'expression : donner
l'une sans l'autre, c'est répondre à moitié.

**Q16**

**Stratégie.** En régime stationnaire, le même flux traverse toutes les couches empilées : les résistances thermiques s'ajoutent en série. On forme les deux différences de température de l'énoncé et
on en fait le rapport, ce qui élimine $\Phi$ et $s$.

$z$ eau froide : $Tf$

laiton : $l$, $\lambda_{l}$

$T_{2}$
contact 2 : $e_{2}$, $\lambda_{2}$

roche : $d$, $\lambda \Phi$

contact 1 : $e_{1}$, $\lambda_{1}$
$z = l T1$

laiton : $l$, $\lambda_{l}$

$z = 0$

eau chaude : $T_{c}$

**Figure 5** – Empilement de la figure 5 du sujet : cinq couches en série entre l'eau chaude ( $T_{c}$, en
bas) et l'eau froide ( $T_{f}$, en haut). Le flux thermique $\Phi$ est le même à travers toutes les couches en
régime stationnaire.

**Rédaction.** En régime stationnaire, sans source dans l'échantillon, le flux thermique $\Phi$ est le même
à travers chaque couche (conservation de l'énergie sur une tranche : ce que le système reçoit d'un
côté, il le cède de l'autre). Les couches sont en série, donc leurs résistances s'ajoutent. Avec la même
section $s$ pour toutes :

$T_{c} - T_{1} = \Phi \frac{l}{\lambda_{l}s}$ (laiton inférieur, entre l'eau chaude et l'interface $T_{1}),$

$T_{1} - T_{2} = \Phi\bigl(\frac{e_{1}}{\lambda_{1}s} + \frac{d}{\lambda s} + \frac{e_{2}}{\lambda_{2}s}\bigr)$ (contact 1 + roche + contact 2).

Le rapport élimine $\Phi$ et $s$ : $\bigl( \bigr)$
$\frac{T_{1} - T_{2}}{T_{c} - T_{1}} = \frac{\lambda_{l}}{l} \frac{d}{\lambda} + \frac{e_{1}}{\lambda_{1}} + \frac{e_{2}}{\lambda_{2}}$

ce qui est la relation demandée. $\square$

Protocole affranchi des contacts. Les grandeurs $e_{1}/\lambda_{1}$ et $e_{2}/\lambda_{2}$ sont inconnues, mais elles ne
dépendent pas de l'épaisseur de la roche. On mesure donc le rapport

$Y = \frac{T_{1} - T_{2}}{T_{c} - T_{1}}$

pour **plusieurs échantillons de la même roche d'épaisseurs** $d$ **différentes**, le montage (donc
les contacts) étant reconstitué à l'identique. On trace $Y$ en fonction de $d$ : la relation ci-dessus prédit
une droite $\bigl( \bigr)$
$Y = \frac{\lambda_{l}}{l\lambda} d + \frac{\lambda_{l}}{l} \frac{e_{1}}{\lambda_{1}} + \frac{e_{2}}{\lambda_{2}} .$

**p** $\{_{en}\}_{t}\{_{e}\}_{a}$ **o** $\{_{rdonnée}\}_{à}\{_{l'origin}\}_{e}$

Toute l'ignorance sur les contacts est reportée dans l'ordonnée à l'origine; la pente n'en dépend pas.
On en tire
$\lambda = \frac{\lambda_{l}}{la}$

$\lambda_{l}$ (laiton) et $l$ étant connus.

**Commentaire du correcteur.** La relation s'établit en trois lignes; c'est l'exploitation expérimentale qui est le cœur de la question, et c'est elle qui est le plus souvent bâclée. Il faut dire
explicitement : (i) ce que l'on fait varier ( $d$), (ii) ce que l'on trace ( $Y$ en fonction de $d$), (iii) pourquoi
cela élimine les contacts (ils ne contribuent qu'à l'ordonnée à l'origine). Répondre « on mesure $T_{1}$, $T_{2}$,
$T_{c}$ et on applique la formule » ne répond pas à la question, puisque $e_{1}/\lambda_{1}$ et $e_{2}/\lambda_{2}$ restent inconnus.
Attention enfin à ne pas oublier que le laiton supérieur et l'eau froide n'interviennent pas dans la
relation : ils fixent le flux, pas le rapport.

**Partie V.2 — Évolution de la température à l'intérieur de la Terre**

**Q17**

**Stratégie.** a) Énergie potentielle d'interaction de deux masses ponctuelles, la sphère de masse $m$
étant équivalente à une masse ponctuelle en $O$ pour un point extérieur (Q2). b) On construit la
sphère couche par couche : à chaque étape, l'énergie apportée est celle du a), et on intègre de $0$ à $R$.

**Rédaction. a)** Pour un point extérieur, la sphère homogène de masse $m$ crée le même champ
qu'une masse ponctuelle $m$ placée en $O$ (Q2). L'énergie potentielle d'interaction du couple $(m,dm)$,
nulle quand $dm$ est à l'infini, vaut donc

$dE_{pG}(r) = -\frac{Gmdm}{r}$

**b)** On amène successivement des coquilles depuis l'infini. Lorsque la sphère déjà construite a le
rayon $r$, sa masse vaut $m(r) = \frac{4}{3}\pi r^{3}\mu$ et la coquille apportée a la masse $dm = \mu d\tau = 4\pi r^{2}\mu dr$.
D'après le a) : $\bigl( \bigr)$
$dE_{pG} = -\frac{G}{r} \frac{4}{3}\pi r^{3}\mu \bigl(4\pi r^{2}\mu dr\bigr) = -\frac{16\pi^{2}G\mu^{2}}{3} r^{4} dr.$

L'intégration de $0$ à $R$ (la masse volumique $\mu$ est uniforme, donc constante sous l'intégrale) donne

$E_{pG}(R) = -\frac{16\pi^{2}G\mu^{2}}{3} \cdot \frac{R^{5}}{5}.$

Avec $M = \frac{4}{3}\pi R^{3}\mu$, soit $\mu^{2} = \frac{9M^{2}}{16\pi^{2}R^{6}}$ :

$E_{pG}(R) = -\frac{16\pi^{2}G}{15} \cdot \frac{9M^{2}}{16\pi^{2}R^{6}} \cdot R^{5} =\Rightarrow E_{pG}(R) = -\frac{3}{5} \frac{GM^{2}}{R}$

$\square$

Signe. $E_{pG} < 0$ : l'état lié (la planète formée) est plus bas en énergie que l'état dispersé à
l'infini, pris comme référence nulle. Autrement dit, l'accrétion a **libéré** l'énergie $\frac{3}{5}GM^{2}/R$, convertie
en chaleur (chocs des planétésimaux) et en rayonnement. Un système gravitationnellement lié a
toujours une énergie potentielle négative.

**Commentaire du correcteur.** L'erreur classique est de calculer l'intégrale sans voir que $m$ et
$dm$ varient tous deux avec $r$ : il faut écrire les deux en fonction de $\mu$ et de $r$ avant d'intégrer. Le
facteur $3/5$ n'est pas un coefficient magique, il vient de $\int^{R}_{0} r^{4}dr = R^{5}/5$ combiné à $\mu^{2} \propto M^{2}/R^{6}$ ;
le retrouver est le cœur de la question. Enfin le commentaire du signe est explicitement demandé :
il ne s'agit pas de dire « c'est négatif » mais d'en tirer que de l'énergie a été libérée, ce qui prépare
Q18.

**Q18**

**Stratégie.** Bilan d'énergie : toute l'énergie libérée par l'accrétion, $-E_{pG}$, sert à échauffer la Terre
de $0$ K à $T_{eq}$, à capacité thermique massique constante.

**Rédaction.** La chaleur nécessaire pour passer de $0$ K à $T_{eq}$ vaut $M_{T} C T_{eq}$ (capacité thermique
massique $C$ supposée constante). L'hypothèse de conversion totale s'écrit

$2$
$M_{T} C T_{eq} = -E_{pG}(R_{T}) = \frac{3}{5} \frac{GM_{T}}{R_{T}} =\Rightarrow T_{eq} = \frac{3GM_{T}}{5R_{T} C}$

Application numérique :

$log T_{eq} = log 3+logG+log M_{T} -log 5-log R_{T} -log C = 0,48-10,17+24,78-0,70-6,81-3,00 = 4,58,$

$T_{eq} \simeq 3,8 \cdot 10^{4} K \approx 4 \cdot 10^{4} K$

Commentaire. Quarante mille kelvins : c'est six fois plus que la température estimée du noyau
( $\sim 6 \cdot 10^{3}$ K) et bien au-delà de la température de vaporisation de toute roche. Le modèle est donc
grossier, et pour une raison physique claire : l'accrétion a duré des dizaines de millions d'années,
pendant lesquels la proto-Terre a rayonné vers l'espace une grande part de l'énergie libérée; de plus,
une partie a été consommée par les changements d'état (fusion) et non par une simple élévation de
température. Le calcul donne donc une borne supérieure, et il établit surtout un point qualitatif juste :
l'énergie d'accrétion suffit très largement à faire fondre la planète, ce qui explique la différenciation
noyau/manteau.

**Commentaire du correcteur.** La question demande d'« estimer et commenter ». Donner $4\cdot10^{4}$
K sans un mot de discussion, c'est laisser croire que l'on trouve normal un résultat absurde. Attention
aussi à ne pas oublier que $C$ est massique : le produit est $M_{T}CT_{eq}$, pas $CT_{eq}$.

**Q19**

**Stratégie.** Équation différentielle linéaire du premier ordre à coefficients constants, à variables
séparables.

**Rédaction.** $\frac{dN_{i}}{dt} = -\frac{ln2}{\tau_{i}}N_{i}$ s'intègre en

$N_{i}(t) = N_{i0} exp\bigl(-\frac{ln2}{\tau_{i}} t\bigr) = N_{i0} 2^{-t/\tau_{i}}$

On vérifie que $N_{i}(\tau_{i}) = N_{i0}/2$ : $\tau_{i}$ est bien la demi-vie, conformément à sa définition dans l'énoncé.
$\square$

**Commentaire du correcteur.** La forme $2^{-t/\tau}$ est la plus parlante et évite l'erreur fréquente qui
consiste à confondre demi-vie $\tau_{i}$ et constante de temps $\tau_{i}/ln2$. La vérification $N_{i}(\tau_{i}) = N_{i0}/2$ prend
une ligne et confirme le coefficient.

**Q20**

**Stratégie.** La puissance volumique est le produit de l'énergie libérée par désintégration par le
n $N$ omàbrpeadrteirddéseinlatéfgrraacttiioonnsmpaarssuiqnuiteéedtedetelmapmsaestsedevovloulmumiqeu,esdoeitla $\epsilon_{i}$ r $\times$ oc $\vert$ h $d$ e $N$. $i/dt\vert$. Il reste à exprimer
$i0$

**Rédaction.** Le nombre de noyaux $i$ par unité de volume de roche à $t = 0$ vaut
$N_{i0} = \frac{x_{i} \mu}{M_{i}} N_{A}$

( $x_{i}\mu$ = masse d'isotope $i$ par unité de volume de roche; division par $M_{i}$ pour la quantité de matière;
multiplication par $N_{A}$ pour le nombre de noyaux). L'activité volumique est $\vert dN_{i}/dt\vert = \frac{ln2}{\tau_{i}}N_{i}(t)$,

d'où
$p_{v,i}(t) = \epsilon_{i} \frac{ln2}{\tau_{i}} N_{i0} 2^{-t/\tau_{i}} = \frac{ln2 \epsilon_{i} x_{i} \mu N_{A}}{M_{i} \tau_{i}} 2^{-t/\tau_{i}}$

et, les trois radionucléides se désintégrant indépendamment :

$p_{v}(t) = \sum_{i=1}^{3} \frac{ln2 \epsilon_{i} x_{i} \mu N_{A}}{M_{i} \tau_{i}} 2^{-t/\tau_{i}}$

$\square$
**Contrôle d'homogénéité** : $[\epsilon_{i}N_{i0}/\tau_{i}] = J \times m^{-3} \times s^{-1} = W \cdot m^{-3}$. $\checkmark$

**Commentaire du correcteur.** Deux fautes d'unités guettent. D'abord $M_{i}$ doit être en $kg \cdot mol^{-1}$
pour que $x_{i}\mu/M_{i}$ soit une quantité de matière par unité de volume — c'est exactement ce que fait la
ligne 4 du script ( $0,238$ et non $238$). Ensuite $\tau_{i}$ doit être converti en secondes (ligne 7 du script) pour
obtenir des watts. Enfin, $p_{v}(t)$ n'est **pas** une exponentielle unique : la somme de trois exponentielles
de constantes de temps différentes n'a pas de demi-vie propre, ce qui donnera tout son sens à la
question Q21.f.

**Q21**

**Stratégie.** Chaque ligne du script traduit une étape du raisonnement physique précédent; on
l'interprète en revenant à l'expression de $p_{v}(t)$. Pour la ligne 13, on transcrit littéralement la formule
de Q20 en utilisant les demi-vies exprimées en milliards d'années ( `tGyi`), puisque `t` est en milliards
d'années.

**Rédaction. a)** `pvi0` est le tableau des trois valeurs $p_{v,i}(0)$, c'est-à-dire la **puissance volumique**
**dégagée initialement** par chacun des trois radionucléides dans la roche du manteau, en $W \cdot m^{-3}$.
On y reconnaît $0,69 \simeq ln2$, $\mathtt{m}\mathtt{u} \ast \mathtt{N}\mathtt{a} \ast \mathtt{c}\mathtt{i}[\mathtt{k}]/\mathtt{M}\mathtt{i}[\mathtt{k}] = N_{k0}$ et la division par $\tau_{k}$. L'exécution donne

$p_{v,1}(0) \simeq 5,4 nW \cdot m^{-3}, p_{v,2}(0) \simeq 4,6 nW \cdot m^{-3}, p_{v,3}(0) \simeq 2,5 nW \cdot m^{-3}.$

L'uranium domine légèrement, le potassium contribue pour un cinquième environ.
el'natpr **b** per**)** ola $\mathtt{D}$ x $\mathtt{p}$ ipmu $=$ aits $m$ isoa $i$ nn $n$, $c^{t\in}$ e $p^{g}$ a $v^{r}s^{i}o^{ll}u^{e}$ lun $\vert$ m $pe^{v}$ i $($ gq $t$ ru$)$ ae$-$ nde $p$ t $e^{v}$ ul $($ ra $0$ p$)$ m$/$ h $2$ yo $\vert$ isti:iqécu'ede.setslae pvalulesupreitnititéiaclaer.t,Cs'uesrtleusne $10$ m $0$ edsautreesdéechlaanqtiullaolnitnééedse,

**c)** $\mathtt{n}$ est l' **indice**, dans la liste des $100$ valeurs, où ce minimum est atteint : c'est le rang de la
date cherchée dans le tableau `t`.
**d)** $\mathtt{p}\mathtt{v}(0)$ est la puissance volumique totale initiale des trois éléments, $p_{v}(0) \simeq 1,25\cdot10^{-8} W \cdot m^{-3}$ ;
$\mathtt{t}0 = \mathtt{t}[\mathtt{n}]$ est la **date, en milliards d'années, à laquelle** $p_{v}$ **a été divisée par deux**, soit $t_{0} \simeq 4,9$
(le script affiche $4,95$). Pour améliorer la précision sur $t_{0}$, il suffit de **raffiner la grille temporelle**,
c'est-à-dire d'augmenter le nombre de points de `np.linspace` (ligne 11) : le pas vaut $10/99 \simeq 0,10$
milliard d'années, donc $t_{0}$ n'est connu qu'à $\pm0,05$; avec $10^{5}$ points on descend à $\pm10^{-4}$. On peut
aussi remplacer la recherche du minimum par une résolution de $p_{v}(t) - p_{v}(0)/2 = 0$ par dichotomie,
$p_{v}$ étant continue et strictement décroissante.

**Remarque.** La ligne 19 affiche l'étiquette `'pv0(nW/m3)='` alors que `pv(0)`, calculé en unités SI,
vaut $1,25 \cdot 10^{-8} W \cdot m^{-3}$ : l'étiquette n'est correcte que si l'on multiplie l'affichage par $10^{9}$. On le
signale et on lit les valeurs en $W \cdot m^{-3}$.

**Ligne 13** (expression de $p_{v}(t)$, avec `t` et `tGyi` en milliards d'années, ce qui rend le rapport $t/\tau_{i}$
sans dimension) :
```
13 return sum(pvi0[k]*np.exp(-np.log(2)*t/tGyi[k]) for k in range(0,3))
```
Écrite ainsi, la fonction accepte aussi bien le vecteur `t` de la ligne 11 (les trois tableaux sont additionnés terme à terme) que le scalaire 0 des lignes 15 et 19.
**e)** Lignes à ajouter après la ligne 19 :

`20 plt.plot(t,pv(t))`
```
21 plt.xlabel("temps t (en milliards d'annees)")
22 plt.ylabel("puissance volumique pv (en W.m-3)")
23 plt.title("Puissance volumique radiogenique du manteau")
24 plt.grid(False)
25 plt.show()
```
La ligne 24 assure l'absence de quadrillage demandée par l'énoncé.
**f)** Le graphe de la figure 6 part de $p_{v}(0) \simeq 12,5 nW \cdot m^{-3}$ et décroît, de plus en plus lentement :
c'est la somme de trois exponentielles décroissantes, celle du potassium ( $\tau_{3} = 1,26$ Ga) s'éteignant
la première, celle du thorium ( $\tau_{2} = 14$ Ga) subsistant le plus longtemps. On trace l'horizontale
$p_{v} = p_{v}(0)/2 \simeq 6,3 nW \cdot m^{-3}$ et on lit son abscisse d'intersection avec la courbe :

$t_{1/2} \simeq 5$ milliards d'années $(5 \cdot 10^{9} ans)$

Cette date lue sur le graphe est bien celle que le script calcule en Q21.d ( $t_{0} \simeq 4,9$ Ga) : $t_{0}$ et $t_{1/2}$
sont la même grandeur, obtenue une fois numériquement et une fois graphiquement.

12
$3$)
$-$ 10
$m$
$\cdot$
$W$ 8
$n$ ( $pv(0)/2 \simeq 6,3$
$p^{v}$ 6

4 $t_{1/2} \simeq 5$

$0 1 2 3 4 5 6 7 8 9 10$
$t$ (milliards d'années)

**Figure 6** – Allure de $p_{v}(t)$ (somme des trois exponentielles, à comparer à la figure 6 du sujet) et
lecture de $t_{1/2}$ : intersection de la courbe avec l'horizontale d'ordonnée $p_{v}(0)/2$.

Commentaire. $t_{1/2} \simeq 5$ Ga est du même ordre que l'âge de la Terre ( $4,5$ Ga) : la puissance
radiogénique du manteau a donc été divisée par près de deux depuis la formation de la planète.
Noter que $t_{1/2}$ n'est aucune des trois demi-vies : la somme de trois exponentielles n'est pas une
exponentielle, et $t_{1/2}$ dépend des poids relatifs des trois contributions.
Contrôle de cohérence avec l'énoncé. Le volume du manteau vaut $0,84 \times \frac{4}{3}\pi R_{T}^{3} \simeq 9,2 \cdot 10^{20} m^{3}$ ;
multiplié par $p_{v}(0) = 1,25 \cdot 10^{-8} W \cdot m^{-3}$, il donne $1,2 \cdot 10^{13} W$, soit la valeur de $P$ annoncée
par l'énoncé. Tout se passe donc comme si $P$ avait été évaluée à l'instant initial ; la puissance
radiogénique actuelle ( $t \simeq 4,5$ Ga) vaut environ la moitié, soit $6 \cdot 10^{12}$ W.

**Commentaire du correcteur.** La lecture de script est une capacité explicite du programme :
chaque réponse doit relier une ligne de code à une grandeur physique, pas paraphraser la syntaxe
(« `.min()` donne le minimum » ne répond pas à la question b). Sur le d), la question « comment
augmenter la précision » attend une réponse sur l'échantillonnage, pas sur les constantes physiques.
Sur le f), la justification est graphique : il faut dire que l'on trace l'horizontale à $p_{v}(0)/2$ et lire
l'abscisse — et surtout ne pas répondre « $t_{1/2}$ est la demi-vie moyenne », qui n'a pas de sens ici.
Piège de la ligne 13 : si l'on utilise `taui` (en secondes) au lieu de `tGyi`, l'exponentielle vaut $1$ pour
toutes les dates et la courbe est plate.

**Q22**

**Stratégie.** Analyse des symétries et invariances de la distribution de sources et des conditions aux
limites, comme en Q2 pour le champ gravitationnel.

**Rédaction.** La Terre est modélisée par une sphère homogène ( $\mu$, $C$, $\lambda$ uniformes), la production
volumique $p_{v}^{\prime}$ y est uniforme et la condition à la surface ( $T_{s}$) est la même en tout point : le problème
est **invariant par toute rotation autour du centre** $O$. La température ne peut donc dépendre
que de $r$ et de $t$ : $T = T(r,t)$.
Tout plan contenant $O\vec M$ est plan de symétrie de la distribution des sources; le vecteur $\vec{\jmath} =$
$-\lambda gradT$ appartient à tous ces plans, donc à leur intersection : il est **radial**. Et comme $T$ ne
dépend que de $r$ et $t$, sa norme ne dépend que de $r$ et $t$ :

$\vec{\jmath} = j(r,t)\vec{u}_{r}$

Invariances : invariance par rotation d'angle quelconque autour de tout axe passant par $O$, donc
indépendance vis-à-vis de $\theta$ et de $\varphi$. $\square$

**Commentaire du correcteur.** L'énoncé écrit $j(M,t)$ : préciser les invariances, c'est justement
dire que $j(M,t) = j(r,t)$. Répondre « par symétrie sphérique » sans nommer les invariances ni les
plans de symétrie est une affirmation, pas une justification. Attention, c'est bien l'uniformité de $p_{v}^{\prime}$
et de $T_{s}$ qui assure la symétrie sphérique : avec une source localisée, la conclusion tomberait.

**Q23**

**Stratégie.** Premier principe appliqué à un système fermé indéformable : la coquille $[r,r + dr]$. Sa
variation d'énergie interne pendant $dt$ est égale à la somme de la chaleur reçue par conduction à
travers ses deux faces et de la chaleur produite en son sein.

**Rédaction.** Système : la coquille sphérique comprise entre $r$ et $r + dr$, de volume $dV = 4\pi r^{2}dr$
et de masse $dm = \mu4\pi r^{2}dr$, supposée indéformable (solide). Bilan pendant $dt$ :

$d\{m\}C\{ dT\} = \bigl[\{\Phi(r) - \Phi\}(\{r + dr)\bigr]d\}t+ p\{_{v}^{\prime} d\}V\{ d\}t$

**variation** $dU$ **conduction production**

avec $\Phi(r) = j(r,t) \times 4\pi r^{2}$ le fl $\bigl($ ux t $h_{2}$ e $\bigr)$ rmique sortant à travers la sphère de rayon $r$, et $dT = \frac{\partial T}{\partial t}dt$.

Comme $\Phi(r + dr) - \Phi(r) = d j 4\pi r$ (variation à $t$ fixé, sur $dr$), il vient

$\mu C 4\pi r^{2} \frac{\partial T}{\partial t} dtdr = -d\bigl(j 4\pi r^{2}\bigr)dt + p_{v}^{\prime} 4\pi r^{2} dr dt$

qui est bien la relation de l'énoncé. $\square$

Signification physique des trois termes :

— terme de gauche : **variation d'énergie interne** de la coquille pendant $dt$; c'est sa masse $\mu4\pi r^{2}dr$
multipliée par $C$ et par l'élévation de température $\frac{\partial T}{\partial t}dt$;

— premier terme de droite : **chaleur reçue par conduction**, différence entre ce qui entre par la
face intérieure et ce qui sort par la face extérieure (algébriquement, $-d\Phi dt$);

— second terme de droite : **chaleur produite à l'intérieur** de la coquille par la radioactivité
pendant $dt$, $p_{v}^{\prime}$ étant la puissance dégagée par unité de volume.

**Commentaire du correcteur.** Il faut définir le système et dire qu'il est fermé et indéformable :
c'est ce qui permet d'écrire $dU = \delta Q$ (pas de travail des forces de pression) et $dU = dmC dT$. Le
piège de calcul est le facteur $4\pi r^{2}$ à l'intérieur de la différentielle : la section varie avec $r$, on ne peut
pas écrire $-4\pi r^{2} dj$. Enfin l'énoncé demande la signification des trois termes : c'est une question de
cours, pas un supplément d'âme.

**Q24**

**Stratégie.** a) On simplifie la relation de Q23 par $4\pi dr dt$, on annule la dérivée temporelle et on
remplace $j$ par la loi de Fourier. b) Double intégration, la constante de la première étant fixée par
la finitude au centre, celle de la seconde par $T(R_{T}) = T_{s}$. c) On revient à Fourier. d) On inverse la
relation du c) en $r = R_{T}$.

**Rédaction. a)** En divisant la relation de Q23 par $4\pi dr dt$ :

$\mu C r^{2}\frac{\partial T}{\partial t} = -\frac{\partial(r^{2}j)}{\partial r} + p_{v}^{\prime} r^{2}.$

En régime stationnaire ( $\partial T/\partial t = 0$) et avec la loi de Fourier $j = -\lambda\frac{dT}{dr}$ ( $\lambda$ uniforme) :

$\frac{d}{dr} \bigl(r^{2}\frac{dT}{dr}\bigr) = -\frac{p_{v}}{\lambda}^{\prime} r^{2}$

$2 \prime 3$
**b)** Une première intégration donne $r \frac{dT}{dr} = -\frac{p_{v}}{3\lambda}r + A$, soit

$\prime$
$\frac{dT}{dr} = -\frac{p_{v}}{3\lambda}r + \frac{A}{r^{2}}.$

Le terme $A/r^{2}$ divergerait en $r \rightarrow 0$ (et $T$ varierait comme $-A/r$, infinie au centre) $:_{\prime}$ la finitude de
la température au centre impose $A = 0$ . Une seconde intégration donne $T(r) = -\frac{p_{v}}{6\lambda}r^{2} + B$, et la

condition $T(R_{T}) = T_{s}$ fixe $B$ :
$T(r) = T_{s} + \frac{p_{v}}{6\lambda}^{\prime} \bigl(R_{T}^{2} - r^{2}\bigr)$

Profil parabolique, maximal au centre, décroissant vers la surface : le flux est bien dirigé du centre
vers l'extérieur.

$T(0) \prime$
$T = T_{s} + \frac{p_{v}}{6\lambda}(R_{T}^{2} - r^{2})$

$)$
$r($
$T$

$T_{s}$
$0 0.25 0.5 0.75 1$
$r/R_{T}$

**Figure 7** – Profil radial de température dans le modèle purement conductif à production uniforme :
parabole de sommet au centre, de tangente horizontale en $r = 0$ (flux nul au centre par symétrie).

**c)** Loi de Fourier :

$j(r) = -\lambda\frac{dT}{dr} = -\lambda \times \bigl(-\frac{p_{v}}{3\lambda}^{\prime}r\bigr) =\Rightarrow j(r) = \frac{p_{v} r}{3}^{\prime}$

Résultat directement contrôlable : la puissance produite dans la sphère de rayon $r$ vaut $p_{v}^{\prime}\frac{4}{3}\pi r^{3}$ et
doit traverser la surface $4\pi r^{2}$, d'où $j = p_{v}^{\prime}r/3$. $\checkmark$

**d)** En $r = R_{T}$ :
$p_{v}^{\prime} = \frac{3j(R_{T})}{R_{T}} = \frac{3 \times 7,0 \cdot 10^{-2}}{6,4 \cdot 10^{6}}.$

Par les logarithmes : $log p_{v}^{\prime} = 0,48 - 1,15 - 6,81 = -7,48$, soit

$p_{v}^{\prime} \simeq 3,3 \cdot 10^{-8} W \cdot m^{-3} \approx 3 \cdot 10^{-8} W \cdot m^{-3} = 33 nW \cdot m^{-3}$

Commentaire (comparaison avec Q21). La radioactivité du manteau fournit aujourd'hui $p_{v} \simeq$
$6 nW \cdot m^{-3}$ (Q21.f), et seulement dans les $84 \%$ du volume qu'il occupe, soit environ $5 nW \cdot m^{-3}$
rapportés au volume total. Le flux géothermique mesuré exige $33 nW \cdot m^{-3}$, soit **six à sept fois**
**plus**. Deux conclusions :
— la radioactivité n'explique qu'une fraction du flux sortant; le reste provient du refroidissement
séculaire de la Terre (chaleur d'accrétion résiduelle, cf. Q18) et de la cristallisation de la graine;
$\prime 2 4$
— le modèle purement conductif est de toute façon irréaliste : il prédit $T(0) = T_{s}+ \frac{p_{v}R_{T}}{6\lambda} \simeq 7,5\cdot10$

K ( $log = -7,48 + 13,62 - 1,26 = 4,88$), soit une dizaine de fois la température réelle du centre.
Le manteau évacue en réalité sa chaleur par **convection**, transport bien plus efficace que la
conduction, et les éléments radioactifs sont concentrés dans la croûte plutôt qu'uniformément
répartis.

**Commentaire du correcteur.** Le point de rigueur du b) est l'élimination de la constante $A$ :
il faut dire que le terme en $1/r^{2}$ rendrait $T$ infinie au centre (et le flux non nul en $r = 0$, ce qui
est impossible par symétrie). Beaucoup de copies « oublient » simplement $A$ sans le justifier : c'est
la condition aux limites que l'énoncé fournit explicitement, il faut l'utiliser explicitement. Le c) se
contrôle en deux lignes par un bilan global; le faire évite l'erreur de facteur $3$. Enfin le d) demande
un commentaire « compte tenu de Q21 » : il s'agit bien de comparer deux nombres et d'en tirer une
conclusion physique, pas de conclure sur la seule valeur de $p_{v}^{\prime}$.

## Partie VI — Bilan énergétique sur le sol de la Terre

**Q25**

**Stratégie.** On transpose terme à terme la relation de Q23 en remplaçant $j$ par le module $R$
du vecteur de Poynting et l'énergie interne volumique $\mu CT$ par $u_{em}$, en supprimant le terme de
production (le vide interstellaire ne crée pas d'énergie électromagnétique).

**Rédaction.** La relation de Q23, réécrite pour le couple $(R,u_{em})$ sur la coquille $[r,r + dr]$ centrée
sur le Soleil, s'écrit
$4\pi r^{2} \frac{\partial u_{em}}{\partial t} dr dt = -d\bigl(R4\pi r^{2}\bigr)dt$

soit, sous forme locale, $\frac{\partial u_{em}}{\partial t} = -\frac{1}{r^{2}} \frac{\partial \bigl(r^{2}R\bigr)}{\partial r}$ : c'est le bilan local d'énergie électromagnétique, sans

terme de source ni terme de puissance cédée à la matière puisque le milieu est vide.
En régime permanent, $\partial u_{em}/\partial t = 0$, donc $r^{2}R(r)$ est indépendant de $r$ : la puissance rayonnée
$P_{em}(r) = 4\pi r^{2}R(r)$ traverse toute sphère centrée sur le Soleil sans se perdre. En particulier, en
prenant pour référence la surface du Soleil :

$P_{em}(r = D) = 4\pi D^{2}R(D) = P_{S}$

Toute la puissance émise par le Soleil traverse la sphère de rayon $D$. $\square$

**Commentaire du correcteur.** L'analogie est fournie, mais elle ne dispense pas de justifier la
disparition du terme $p_{v}^{\prime}$ : dans le vide, il n'y a ni source ni absorption. La conclusion $r^{2}R = cte$,
c'est-à-dire la décroissance de l'éclairement en $1/r^{2}$, est le résultat utile pour toute la suite; l'écrire
sous la forme « la puissance se conserve à travers toute sphère » est plus parlant que la formule
seule.

**Q26**

**Stratégie.** La Terre n'intercepte le rayonnement solaire que par sa section apparente : un disque
de rayon $R_{T}$, et non sa surface totale.

**Rédaction.** À la distance $D$, l'éclairement (puissance surfacique) vaut $\varphi = \frac{P_{S}}{4\pi D^{2}}$. Le rayonne-

ment, parallèle à cette distance, est intercepté par la section droite de la Terre, un disque d'aire
$\pi R_{T}^{2}$ :
$2 2$
$P_{T} = \frac{P_{S}}{4\pi D^{2}} \times \pi R_{T} = P_{S} \frac{R_{T}}{4D^{2}}$

$\square$

**Commentaire du correcteur.** C'est la question où se joue tout le facteur $4$ de la partie VI : la
surface interceptrice est $\pi R_{T}^{2}$ (disque), la surface émettrice/réceptrice moyenne est $4\pi R_{T}^{2}$ (sphère).
Confondre les deux fait une erreur d'un facteur $4$ sur $P_{S}$ en Q28. Un schéma d'une ligne (faisceau
parallèle et disque d'ombre) vaut mieux qu'un paragraphe.

**Q27**

**Stratégie.** Deux lois fournies : Wien donne la température de surface du Soleil à partir de $\lambda_{S}$,
Stefan donne le flux surfacique émis à cette température; on multiplie par l'aire $S_{S}$.

**Rédaction.** Loi de Wien : $\lambda_{S} T_{S} = C_{W}$, donc $T_{S} = \frac{C_{W}}{\lambda_{S}}$. Loi de Stefan : le flux surfacique émis

par un corps noir à la température $T_{S}$ vaut $\varphi = \sigma T_{S}^{4}$. La surface $S_{S}$ émet donc la puissance totale

$P_{S} = S_{S} \varphi = S_{S} \sigma T_{S}^{4} =\Rightarrow P_{S} = S_{S} \sigma \bigl(\frac{C_{W}}{\lambda_{S}}\bigr)^{4}$

qui est la relation demandée. $\square$
Ordre de grandeur associé : $T_{S} = \frac{0,03}{0,52 \cdot 10^{-6}} \simeq 5,8\cdot10^{3}$ K, la valeur admise pour la photosphère

solaire — contrôle qui valide la constante de Wien fournie.

**Commentaire du correcteur.** Question de cours en deux lignes : le seul risque est d'oublier la
puissance quatrième en substituant $T_{S}$, ou d'écrire $P_{S} = \sigma T_{S}^{4}$ sans la surface. Le contrôle $T_{S} \simeq 5800$
K coûte une ligne et prouve que l'on a compris de quoi on parle.

**Q28**

**Stratégie.** La figure 7 est un bilan moyenné sur toute la surface terrestre — c'est ce que montre
sa cohérence interne : $341 = 102 + 78 + 161$ au sommet de l'atmosphère et $341 = 102 + 239$ pour
le bilan radiatif global. La puissance surfacique $\varphi_{S} = 341 W \cdot m^{-2}$ est donc rapportée à $4\pi R_{T}^{2}$, et
l'éclairement réel (constante solaire) vaut $4\varphi_{S}$. Pour le second point, on fait le bilan du sol seul :
tout ce qu'il reçoit moins tout ce qu'il perd.

**Rédaction.** Puissance solaire $P_{S}$. La puissance reçue par la Terre est

$P_{T} = \varphi_{S} \times 4\pi R_{T}^{2}$

( $\varphi_{S}$ étant une moyenne sur la sphère entière), et d'après Q26 $P_{T} = P_{S}R_{T}^{2}/(4D^{2})$. En égalant :

$P_{S} = 16\pi D^{2}\varphi_{S}$

Application numérique : $log P_{S} = log(16\pi) + 2logD + log \varphi_{S} = 1,70 + 2(11,18) + 2,53 = 26,59$, soit

$P_{S} \simeq 3,9 \cdot 10^{26} W \approx 4 \cdot 10^{26} W$

(la valeur admise pour la luminosité solaire est $3,8 \cdot 10^{26}$ W : l'accord est excellent). On en déduit
au passage la constante solaire $4\varphi_{S} \simeq 1,4 \cdot 10^{3} W \cdot m^{-2}$.

**reçu** $= 161 + 333 = 494 W \cdot m^{-2}$ **perdu** $= 396 + 17 + 80 = 493 W \cdot m^{-2}$
$=\Rightarrow \varphi_{tot} = +1 W \cdot m^{-2}$

$333 71$
**:r** $693$ **:** $0$
$1$ **uot :l noi** $8$**:**
$61$ **er os tce no**
**:é n u vn ita**
**br et dt oc ri**
**os ne ne -n ps**
**ba me me oit na**
**er n n cu rto**
**ial noy noy dn pa**
**o a a o v**
$\frac{s r r c é}{SOL TERRESTRE}$

**Figure 8** – Bilan énergétique du sol seul, d'après la figure 7 du sujet (valeurs en $W \cdot m^{-2}$, moyennées
sur toute la surface terrestre).

Puissance surfacique nette reçue par le sol. On isole le sol et on compte algébriquement tout ce
qui le traverse :

$\varphi_{tot} = 161 + 333 - 396 - 17 - 80$
$s_{olair}\{_{e}\}_{a}\{_{b}\}_{sorbé} r_{ayonnem}\{_{e}\}_{n}\{_{t}\}_{en retour} r_{ayonne}\{_{m}\}_{e}\{_{n}\}_{t du sol} c_{onducti}\{_{on}\}_{-}\{_{c}\}_{onvection} é_{vapotr}\{_{a}\}_{n}\{_{s}\}_{piration}$

$\varphi_{tot} = +1 W \cdot m^{-2}$

Commentaire. Le bilan n'est pas nul : le sol reçoit environ $1 W \cdot m^{-2}$ de plus qu'il n'en cède.
Ce déséquilibre est minuscule en valeur relative — deux pour mille des flux échangés, à la limite de
la précision des mesures — mais il est **positif** et **permanent** : c'est la signature du réchauffement
climatique, et son signe suffit à conclure que la Terre accumule de l'énergie. Noter que si les flux
étaient exactement compensés, la température de surface serait stationnaire.

**Commentaire du correcteur.** Deux difficultés, toutes deux de lecture. (i) Le facteur $4$ : lire
$\varphi_{S} = 341 W \cdot m^{-2}$ comme l'éclairement au sommet de l'atmosphère (au lieu de sa moyenne sur
la sphère) donnerait $P_{S} \simeq 10^{26}$ W, quatre fois trop peu; la cohérence interne du schéma ( $341 =$
$102 + 239$) tranche la question et se vérifie de tête. (ii) Le périmètre du bilan : l'énoncé dit « la
Terre seule », c'est-à-dire le sol, à l'exclusion de l'atmosphère — il faut donc prendre les cinq flèches
qui touchent la surface et elles seules, ni le $341$ ni le $239$ qui concernent le sommet de l'atmosphère.
Enfin, un bilan sans commentaire ne répond pas à la question posée.

**Q29**

**Stratégie.** L'énergie accumulée pendant $\tau$ sur toute la surface sert à échauffer la Terre, dont la
capacité thermique est $M_{T}C$.

**Rédaction.** L'énergie reçue en excès pendant la durée $\tau$ vaut $\mathcal{E} = \varphi_{tot} \times4\pi R_{T}^{2} \times\tau$, et elle échauffe
la masse $M_{T}$ de capacité thermique massique $C$ :

$2$
$\Delta T = \frac{\varphi_{tot} 4\pi R_{T} \tau}{M_{T} C}$

Application numérique pour $\tau = 10$ ans $\simeq 3,2 \cdot 10^{8}$ s (un an vaut $\pi \cdot 10^{7}$ s à $0,5 \%$ près) :

$log \Delta T = 1,10 + 13,62 +8,50- 24,78 -3,00 = -4,56$
$l\{_{o}\}_{g}\{_{4}\}_{\pi} 2\{_{lo}\}_{g}\{_{R}\}_{T} \{_{lo}\}_{g}\{_{\tau}\} l\{_{og}\}_{M}\{_{T}\} \{_{lo}\}_{g}\{_{C}\}$

$\Delta T \simeq 2,7 \cdot 10^{-5} K \approx 3 \cdot 10^{-5} K$

Commentaire. Trois centièmes de millikelvin en dix ans : à ce rythme, il faudrait des centaines de
millénaires pour atteindre les $1,5$ K évoqués en introduction de la partie V. Ce résultat ne doit pas
rassurer, il doit alerter sur la modélisation : on a supposé que toute la masse de la Terre s'échauffe,
alors que sur une décennie seuls l'atmosphère, les premières centaines de mètres d'océan et une
fine couche de sol participent — soit une masse effective des milliers de fois plus petite, et donc
une élévation de température des milliers de fois plus grande, de l'ordre du dixième de kelvin par
décennie effectivement observé. La capacité thermique du globe entier n'est pas la bonne inertie
thermique du problème climatique.

**Commentaire du correcteur.** L'application numérique est immédiate mais tout le
prix de la question est dans la discussion : encadrer $3 \cdot 10^{-5}$ K et s'arrêter là revient à
conclure que le réchauffement climatique n'existe pas. Deux contrôles utiles : l'homogénéité
( $W \cdot m^{-2} \times m^{2} \times s/(kg \cdot J \cdot kg^{-1}K^{-1}) = K$) et la conversion des dix ans en secondes, qui est le seul
endroit où l'on peut se tromper d'un facteur $10$.
## Partie VII — Le champ magnétique terrestre

**Q30**

**Stratégie.** On projette l'expression intrinsèque fournie sur la base sphérique, en décomposant $\vec{u}_{z}$
sur $(\vec{u}_{r},\vec{u}_{\theta})$ et en calculant le produit scalaire $\vec{m} \cdot \vec{r}$.

**Rédaction.** Avec $\vec{r} = r\vec{u}_{r}$ et $\vec{u}_{z} = cos\theta \vec{u}_{r} - sin\theta \vec{u}_{\theta}$, le moment $\vec{m} = -m\vec{u}_{z}$ s'écrit

$\vec{m} = -mcos\theta \vec{u}_{r} + msin\theta \vec{u}_{\theta},$ d'où $\vec{m} \cdot \vec{r} = -mr cos\theta.$

En reportant dans l'expression intrinsèque :

$B\vec(M) = \frac{\mu_{0}}{4\pi r^{5}}\Bigl[3(\vec{m} \cdot \vec{r})\vec{r} - r^{2}\vec{m}\Bigr] = \frac{\mu_{0}}{4\pi r^{5}}\Bigl[ - 3mr^{2} cos\theta \vec{u}_{r} - r^{2} (-mcos\theta \vec{u}_{r} + msin\theta \vec{u}_{\theta})\Bigr]$

$B_{r} = -\frac{\mu_{0} mcos\theta}{2\pi r^{3}}, B_{\theta} = -\frac{\mu_{0} msin\theta}{4\pi r^{3}}, B_{\varphi} = 0$

$B_{\varphi} = 0$ était prévisible : le problème est invariant par rotation autour de $OZ$ et tout plan méridien
est plan d'antisymétrie de la distribution de courants, donc $B\vec$ y est contenu. $\square$

Contrôle : au pôle Nord ( $\theta = 0$), $B_{r} < 0$ : le champ est dirigé vers le centre de la Terre, c'està-dire vers le bas. C'est bien ce que l'on observe dans l'hémisphère nord, et c'est la conséquence de
$\vec{m} = -m\vec{u}_{z}$ (le dipôle géomagnétique pointe vers le sud géographique).

**Commentaire du correcteur.** Le seul point technique est la décomposition de $\vec{u}_{z}$ : l'oublier
conduit à un $B_{\theta}$ nul. Le signe global est ici essentiel et l'énoncé le rend vérifiable ( $\vec{m} = -m\vec{u}_{z}$, figure
8) : le contrôle « le champ plonge dans le sol au nord » doit figurer sur la copie, c'est lui qui distingue
une projection recopiée d'une projection comprise.

**Q31**

**Stratégie.** Une ligne de champ est en tout point tangente à $B\vec$ : en sphérique, $\frac{dr}{B_{r}} = \frac{rd\theta}{B_{\theta}}$. On

sépare les variables et on intègre.

**Rédaction.** La colinéarité de $d\vec\ell = dr \vec{u}_{r} + rd\theta \vec{u}_{\theta}$ et de $B\vec$ s'écrit

$\frac{dr}{B_{r}} = \frac{rd\theta}{B_{\theta}} =\Rightarrow \frac{dr}{r} = \frac{B_{r}}{B_{\theta}} d\theta = \frac{2cos\theta}{sin\theta} d\theta$

(le rapport des composantes fait disparaître $\mu_{0}$, $m$ et $r$, ainsi que le signe commun). Pour $\theta \in]0,\pi[$,
$sin\theta > 0$ et l'intégration donne $lnr = 2lnsin\theta +$ cte, soit

$r(\theta) = K sin^{2} \theta , K > 0$ constante d'une ligne de champ

$K = r(\pi/2)$ est la distance maximale de la ligne à l'axe des pôles, atteinte dans le plan équatorial.

$Z$ (axe des pôles)

$r(\theta) = K sin^{2} \theta$

$N$

Terre

$\vec{m}$

$S$

**Figure 9** – Allure des lignes de champ du dipôle magnétique terrestre dans un plan méridien (trois
valeurs de $K$). Elles sortent au voisinage du pôle Sud géographique et rentrent au voisinage du pôle
Nord, puisque $\vec{m}$ est dirigé de $N$ vers $S$.

**Commentaire du correcteur.** L'équation $r = K sin^{2} \theta$ est classique; ce qui se perd, c'est le sens
de parcours et le tracé. Le dessin doit montrer : la Terre, l'axe des pôles, le sens de $\vec{m}$, et des lignes
qui entrent par le nord (c'est le signe de $B_{r} < 0$ en $\theta = 0$ de la question précédente). Attention à ne
spuars ldeedssiipnôelredpeosnlcigtuneels, petaslseamntopdaèrle $O$ di:p $r$ ol $\rightarrow$ air $0$ e nqu'aandde s $\theta$ e $\rightarrow$ ns $0$ qut'ràadguraitndseeudleimstaenntcequdee llaa lsiogunrecsee. referme

**Q32**

**Stratégie.** Il suffit de traduire $\theta = \pi/2 - \Lambda$ dans les composantes de Q30, en prenant $r = R_{T}$, et
d'identifier les directions locales : $\vec{u}_{r}$ est la verticale ascendante, $-\vec{u}_{\theta}$ pointe vers le nord géographique.

**Rédaction.** Avec $\theta = \frac{\pi}{2} - \Lambda$ : $cos\theta = sin\Lambda$ et $sin\theta = cos\Lambda$. En $r = R_{T}$ :

$B_{r} = -\frac{\mu_{0}msin\Lambda}{2\pi R^{3}}, B_{\theta} = -\frac{\mu_{0}mcos\Lambda}{4\pi R^{3}}.$

$T T$

Or $\vec{u}_{r}$ est la verticale ascendante et $\vec{u}_{\theta}$ pointe vers le sud (l'angle $\theta$ croît en s'éloignant du pôle Nord).
En comptant $B_{h}$ positivement vers le nord et $B_{v}$ positivement vers le bas :

$B_{h} = -B_{\theta} = \frac{\mu_{0} m cos\Lambda}{4\pi R^{3}}$ (dirigée vers le nord géographique)

$T$

$B_{v} = -B_{r} = \frac{\mu_{0} m sin\Lambda}{2\pi R^{3}}$ (dirigée vers le bas dans l'hémisphère nord)

$T$
$\square$

Conséquences. (i) $B_{h} > 0$ partout : c'est pourquoi la boussole indique le nord à toute latitude
(sauf aux pôles où $B_{h} = 0$). (ii) L'angle d'inclinaison $I$ du champ sous l'horizontale vérifie $tanI =$
$\frac{B_{v}}{B_{h}} = 2tan\Lambda$ : nul à l'équateur, il vaut $90^{\circ}$ au pôle. (iii) Dans l'hémisphère sud, $\Lambda < 0$ et $B_{v} < 0$ :

le champ pointe vers le haut, conformément à l'observation.

**Commentaire du correcteur.** Toute la question est une affaire de conventions d'orientation, et
il faut les écrire : dire « $B_{v} = B_{r}$ » sans préciser que $\vec{u}_{r}$ est ascendant produit un champ qui sort
du sol dans l'hémisphère nord, ce qui est faux. Le facteur $2$ entre $B_{v}$ et $B_{h}$ (et le $tanI = 2tan\Lambda$
qui en découle) est la signature du dipôle : le mentionner montre que le résultat a été relié à une
observation.

**Q33**

**Stratégie.** À l'équateur, $\Lambda = 0$ : la composante verticale est nulle et l'intensité du champ se réduit
à $B_{h}$. On inverse la relation.

**Rédaction.** Pour $\Lambda = 0$ : $B_{v} = 0$ et $B = B_{h} = \frac{\mu_{0}m}{4\pi R^{3}}$, d'où

$T$

$3 3 7$
$m = \frac{4\pi R_{T}B}{\mu_{0}} = R_{T} B \times 10$

(en utilisant $\mu_{0} = 4\pi \cdot 10^{-7}$, ce qui fait disparaître $4\pi$). Application numérique :

$log m = 3log R_{T} + log B + 7 = 20,43 + (-4,59) + 7 = 22,84$

$m \simeq 6,9 \cdot 10^{22} A \cdot m^{2} \approx 7 \cdot 10^{22} A \cdot m^{2}$

Contrôle : la valeur admise pour le moment dipolaire géomagnétique est $8 \cdot 10^{22} A \cdot m^{2}$ ; l'écart, de
l'ordre de $15 \%$, mesure l'imperfection du modèle purement dipolaire et du choix $B = 2,6 \cdot 10^{-5}$ T
comme valeur équatoriale uniforme. $\square$

**Commentaire du correcteur.** La simplification $4\pi/\mu_{0} = 10^{7}$ évite le seul calcul pénible; la
table de $log_{10}$ fournit d'ailleurs $log \mu_{0} = -5,90$ pour ceux qui préfèrent la voie directe. Le piège
serait d'utiliser la formule de $B_{v}$ (facteur $2$) au lieu de celle de $B_{h}$ : à l'équateur, c'est bien la
composante horizontale qui porte tout le champ. Enfin, comparer à la valeur admise est un réflexe
attendu dès qu'un ordre de grandeur connu est en jeu.

**FIN**
