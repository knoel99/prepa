# Mines-Ponts 2026 — Physique 1 — filière PSI

Copie rédigée « au propre », avec commentaires de correction

Sujet : Autour de jets d'eau — durée 3 h
## En-tête et fil directeur

**Épreuve.** Concours commun Mines-Ponts, session 2026, première épreuve de physique, filière
PSI. Sujet intitulé Autour de jets d'eau, 22 questions réparties en quatre parties **totalement indé-**pendantes.
**Thème.** Le sujet parcourt toute la mécanique des fluides du programme de PSI en partant d'un
même objet : un jet d'eau. La partie **I** établit, sur un système ouvert en écoulement permanent,
les deux bilans macroscopiques du cours (quantité de mouvement et énergie cinétique) qui servent
d'outils à tout le reste. La partie **II** les applique à une lance à incendie : on y calcule la tension
du tuyau, la force que le pompier doit exercer, et l'action de l'eau sur la lance. La partie **III** traite
le jet vertical d'un tuyau d'arrosage et introduit les pertes de charge régulière (Darcy-Weisbach) et
singulière : on y comprend le paradoxe expérimental selon lequel pincer la sortie fait monter le jet
plus haut. La partie **IV**, la plus longue et la plus exigeante, construit de bout en bout l'instabilité
de Rayleigh-Plateau : critère énergétique de surface, lecture en termes de pression de Laplace, temps
caractéristique par analyse dimensionnelle, puis modèle dynamique donnant la longueur d'onde qui
l'emporte et la taille des gouttes.
**Fil directeur.** Un seul outil, le bilan sur un système ouvert en régime permanent, décliné
trois fois (quantité de mouvement, énergie cinétique, puis énergie de surface), et un seul réflexe de
méthode : choisir une surface de contrôle, énumérer toutes les actions qui la traversent, et ne jamais
oublier les forces de pression sur les sections d'entrée et de sortie.
## Avertissement sur les commentaires de correction

**Le rapport du jury de la session 2026 n'est pas encore paru** (les rapports du concours
commun Mines-Ponts sont publiés à l'automne suivant les épreuves). Aucune statistique de réussite,
aucun élément de barème et aucune citation de jury ne figurent donc dans cette copie : cela reviendrait
à inventer une source d'autorité. Les blocs **« Commentaire du correcteur »** n'engagent que
l'analyse du rédacteur : ils signalent le piège identifié dans la question, l'erreur qu'un candidat a le
plus de chances de commettre, et le point de vigilance de rédaction. Ils sont à lire comme un avis de
professeur, pas comme une donnée officielle.
## Carte stratégique

**Structure et indépendance.** Les quatre parties sont explicitement indépendantes, et le sujet
indique lui-même que les résultats de la partie **I** « pourront être utilisés dans la suite » même s'ils
n'ont pas été établis. Cela dicte la stratégie de l'épreuve : **ne jamais rester bloqué** sur **Q1**– **Q2**.

**Ordre de traitement conseillé** (3 heures, 22 questions).

1. **Q1–Q2** (15 min). Deux questions de cours pur : le bilan sur un système ouvert. Si la construction
du système fermé auxiliaire n'est pas maîtrisée, admettre les deux relations (le sujet y autorise)
et passer immédiatement à la suite.
2. **Q3–Q8** (45 min). Partie II, très rentable : **Q3** et **Q5** sont immédiates, **Q7** donne deux résultats
remarquables ( $k_{1} = 1 + (A/A_{s})^{2}$, $k_{2} = (A/A_{s} - 1)^{2}$) et **Q8** deux applications numériques d'une
ligne. Seule **Q4** demande un vrai soin (convention de signe de la tension).
3. **Q9–Q13** (45 min). Partie III : **Q9**, **Q10**, **Q11** sont des questions de cours ou de culture; **Q12**
est la question-clé de la partie et **Q13** n'est qu'un tableau de valeurs. Le commentaire final de
**Q13** est aussi important que le calcul.
4. **Q14–Q18** (40 min). Début de la partie IV : **Q14** et **Q18** (analyse dimensionnelle) se traitent en
trois lignes chacune et se « grappillent » même sans avoir fait le reste. **Q15**, **Q16** et **Q17** forment
le cœur physique du problème.
5. **Q19–Q22** (35 min). Fin de partie : **Q19** est un calcul d'intégrale par parties, **Q20** est la question
longue de l'épreuve, **Q21** et **Q22** n'exigent que la conservation du volume et deux applications
numériques — à traiter même si **Q20** n'a pas abouti, puisque $\lambda_{c}$ et $\tau_{h}$ y sont utilisables comme
données.

**Questions discriminantes** (celles qui, selon nous, feront l'écart) :

— **Q4** — le signe de la tension et la présence des forces de pression $pA$ sur les deux sections. C'est
la seule question de la partie II où l'on peut se tromper « proprement » et obtenir malgré tout
$T(M_{1}) = T(M_{2})$.
— **Q12** — il faut comprendre que « Bernoulli applicable » signifie ici Bernoulli avec termes de
perte de charge, et penser à relier $v$ et $v_{s}$ par la conservation du débit, sans quoi le rapport $d/D$
n'apparaît jamais.
— **Q16** — le développement de $S$ au second ordre n'est correct que si l'on réinjecte $R = R_{0} -$
$\epsilon^{2}/(4R_{0})$ obtenu en **Q15**. Un candidat qui pose $R = R_{0}$ trouve $\gamma = k^{2}/4 > 0$ et conclut à la
stabilité de toutes les perturbations : contresens physique total.
— **Q20** — la seule question où il faut assembler quatre résultats antérieurs ( **Q15**, **Q17**, **Q18**, **Q19**)
et mener une discussion complète du signe. Elle mérite d'être commencée même si l'on sait qu'on
ne l'achèvera pas : l'équation différentielle vaut déjà beaucoup.
— **Q21** — « comparer les surfaces » demande un calcul numérique explicite, pas une phrase qualitative sur la minimisation de l'énergie de surface.

**Conventions du sujet à ne pas oublier.** Toutes les pressions sont des surpressions (écart à la
pression atmosphérique) dans les parties I, II et III; la résultante et la puissance des actions de
l'atmosphère sont donc nulles et n'apparaissent jamais dans les bilans. La gravité n'intervient que
dans la partie III. Les résultats numériques sont demandés avec **un seul chiffre significatif**.

## Partie I — Bilans de quantité de mouvement et d'énergie mécanique

**écoulement permanent, débit volumique** $Q$

$\vec{v}_{e}$
$\delta m_{e} = \mu Qdt$
$\delta m_{s} = \mu Qdt$

$\vec{v}_{s}$
$\Sigma(t)$

$S_{F}(t) = \Sigma(t) \cup \delta m_{e} S_{F}(t + dt) = \Sigma(t + dt) \cup \delta m_{s}$

**Figure 1** – Le système fermé auxiliaire $S_{F}$ : il coïncide avec le contenu de la surface de contrôle $\Sigma$ à
l'instant $t$, augmenté de la tranche qui va entrer; à $t + dt$ il coïncide avec le contenu de $\Sigma$ augmenté
de la tranche sortie.

**Question 1**

**Stratégie.** Les lois de la mécanique (principe fondamental de la dynamique) ne s'appliquent qu'à
un système fermé, alors que $\Sigma(t)$ est un système ouvert. On construit donc le système fermé auxiliaire
$S_{F}$ qui coïncide avec $\Sigma$ à l'instant $t$, et l'on exploite deux fois le caractère permanent de l'écoulement :
d'une part le contenu de $\Sigma$ ne change pas d'un instant à l'autre, d'autre part les débits massiques
entrant et sortant sont égaux.

**Rédaction.** Définition du système fermé. On appelle $S_{F}$ l'ensemble des particules de fluide qui, à
l'instant $t$, se trouvent soit dans la surface de contrôle, soit dans la tranche de fluide qui va franchir
la section d'entrée entre $t$ et $t + dt$ :

$S_{F}(t) = \Sigma(t) \cup \delta m_{e},$

$\delta m_{e}$ désignant cette tranche amont. Ce système est bien fermé : il est constitué des mêmes particules
à tout instant. À l'instant $t + dt$, ces mêmes particules occupent la surface de contrôle, augmentée
de la tranche $\delta m_{s}$ qui vient de franchir la section de sortie :

$S_{F}(t + dt) = \Sigma(t + dt) \cup \delta m_{s}.$

Masses des tranches. Pendant $dt$, le volume balayé à l'entrée comme à la sortie vaut $Qdt$ (définition du débit volumique), et le fluide est incompressible de masse volumique uniforme $\mu$; donc

$\delta m_{e} = \delta m_{s} = \mu Qdt.$

Bilan de quantité de mouvement. La quantité de mouvement est additive :

$d\vec{p} = \vec{p}_{S_{F}}(t + dt) - \vec{p}_{S_{F}}(t) = \Bigl[\vec{p}_{\Sigma}(t + dt) + \mu Qdt\vec{v}_{s}\Bigr] - \Bigl[\vec{p}_{\Sigma}(t) + \mu Qdt\vec{v}_{e}\Bigr].$

Les vitesses étant supposées uniformes sur chaque section, les quantités de mouvement des deux
tranches valent bien $\mu Qdt\vec{v}_{s}$ et $\mu Qdt\vec{v}_{e}$. L'écoulement est **permanent** et la surface de contrôle est
fixe : tous les champs y sont indépendants du temps, donc $\vec{p}_{\Sigma}(t + dt) = \vec{p}_{\Sigma}(t)$. Il reste

$d\vec{p} = \mu Q(\vec{v}_{s} - \vec{v}_{e})dt$

Application du principe fondamental. $S_{F}$ est un système fermé, étudié dans le référentiel du
laboratoire supposé galiléen; le principe fondamental de la dynamique s'y applique :

$\frac{dp\vec}{dt} = R\vec_{ext},$

où $R\vec_{ext}$ est la résultante des actions mécaniques extérieures à $S_{F}$. En divisant la relation encadrée
par $dt$ :
$\mu Q(\vec{v}_{s} - \vec{v}_{e}) = R\vec_{ext}$ (1)
$\square$

**Commentaire du correcteur.** Question de cours : ce qui est réellement évalué ici, c'est la définition explicite du système fermé, que l'énoncé demande d'ailleurs nommément (« que l'on définira
soigneusement »). Trois pièges classiques. **(i)** Écrire directement $d\vec{p}/dt = R\vec_{ext}$ pour $\Sigma(t)$ : le principe
fondamental ne s'applique pas à un système ouvert, et l'écrire ainsi ruine la démonstration même si
le résultat final est juste. **(ii)** Oublier de justifier $\vec{p}_{\Sigma}(t+dt) = \vec{p}_{\Sigma}(t)$ par le caractère permanent : c'est
la simplification du calcul, elle doit être écrite. **(iii)** Confondre débit volumique et débit massique :
le facteur $\mu$ vient de là. Enfin, $R\vec_{ext}$ contient les forces de pression sur les sections d'entrée et de
sortie : ne pas l'oublier, la partie II est presque entièrement construite là-dessus.

**Question 2**

**Stratégie.** On reprend exactement le découpage de la question 1, en remplaçant la quantité de
mouvement (additive) par l'énergie cinétique (additive elle aussi), puis on applique au système fermé
le théorème de l'énergie cinétique, qui, pour un système déformable, fait intervenir la puissance des
forces intérieures en plus de celle des forces extérieures.

**Rédaction.** Avec le même système fermé $S_{F}$ qu'à la question 1, et l'énergie cinétique d'une tranche
de masse $\delta m$ animée d'une vitesse uniforme $\vec{v}$ valant $\frac{1}{2} \delta mv^{2}$ :

$dE_{c} = \Bigl[E_{c,\Sigma}(t + dt) + \frac{1}{2}\mu Qdtv_{s}^{2}\Bigr] - \Bigl[E_{c,\Sigma}(t) + \frac{1}{2}\mu Qdtv_{e}^{2}\Bigr].$

L'écoulement est permanent et la surface de contrôle fixe, donc $E_{c,\Sigma}(t + dt) = E_{c,\Sigma}(t)$; d'où

$dE_{c} = \frac{1}{2} \mu Q\bigl(v_{s}^{2} - v_{e}^{2}\bigr)dt$

Théorème de l'énergie cinétique. $S_{F}$ est un système fermé et déformable ; dans le référentiel
galiléen du laboratoire,
$\frac{dE_{c}}{dt} = P_{int} + P_{ext},$

où $P_{int}$ est la puissance des actions intérieures (forces de pression internes et forces de viscosité entre
particules de fluide) et $P_{ext}$ celle des actions extérieures. En divisant par $dt$ :

$\frac{1}{2} \mu Q\bigl(v_{s}^{2} - v_{e}^{2}\bigr) = P_{int} + P_{ext}$ (2)

$\square$

**Remarque.** Cette relation (2) est la forme générale dont la relation de Bernoulli est le cas particulier
« fluide parfait, sans machine » : si le fluide est parfait et incompressible, $P_{int} = 0$, et $P_{ext}$ se réduit
à la puissance des forces de pression sur les sections d'entrée et de sortie, augmentée de celle du
poids, ce qui redonne $p + \frac{1}{2}\mu v^{2} + \mu gz =$ cte. C'est aussi elle qui donnera la puissance dissipée $P_{dis}$ à
la question 11.

**Commentaire du correcteur.** Le piège est ici l'oubli de $P_{int}$ : un fluide n'est pas un solide
indéformable, et le théorème de l'énergie cinétique fait apparaître les actions intérieures. C'est précisément ce terme qui portera la dissipation visqueuse en partie III : l'écrire ici, c'est se donner
l'outil de la question 11. Attention également à la notation de l'énoncé : $\vec{v}_{s}^{2}$ désigne le carré scalaire
$v_{s}^{2}$, pas un vecteur. Enfin, il est inutile de refaire toute la construction du système fermé : renvoyer
explicitement à la question 1 (« avec le même système fermé qu'à la question 1 ») est à la fois correct
et rentable en temps.

## Partie II — Lance à incendie

**Question 3**

**Stratégie.** L'unique ingrédient est la conservation du débit volumique pour un fluide incompressible en écoulement permanent, appliquée à la portion de tuyau comprise entre deux points quelconques.

**Rédaction.** Soient $M$ et $M^{\prime}$ deux points quelconques du tuyau. On prend pour surface de contrôle
la portion de tuyau comprise entre les sections droites passant par $M$ et $M^{\prime}$. Le fluide est incompressible et l'écoulement permanent : la masse contenue dans la surface de contrôle est constante,
donc le débit massique entrant est égal au débit massique sortant. Comme $\mu$ est uniforme, il en va
de même des débits volumiques :

$Q = v(M)A = v(M^{\prime})A.$

(La vitesse est tangente au tuyau et uniforme sur la section; le flux à travers une section droite
d'aire $A$ vaut donc simplement $v A$. La paroi du tuyau est imperméable : elle ne contribue pas au
flux.) L'aire $A$ étant constante le long du tuyau et non nulle, on en déduit $v(M) = v(M^{\prime})$. Les points
étant quelconques :
$v(M) = v = \frac{Q}{A}$ est uniforme le long du tuyau.

$\square$

**Commentaire du correcteur.** Question de démarrage : quelques lignes suffisent, mais elles
doivent citer les deux hypothèses (incompressibilité et régime permanent) et l'hypothèse d'aire
constante, faute de quoi la démonstration ne prouve rien. L'erreur à éviter est de conclure « $v$
est constante car $Q$ est constant » sans dire pourquoi $Q$ l'est. Noter enfin que c'est bien la composante $v(M)$ qui est constante : le vecteur $\vec{v}(M) = v t(M)$, lui, tourne avec le tuyau. Cette distinction
$\widehat$
est tout l'enjeu de la question 4.

**Question 4**

**Remarque préalable sur l'énoncé.** L'énoncé définit $T\vec(M) = T(M)t(M)$ comme « l'action de
la partie amont sur la partie aval », mais la figure 3 porte $-T\vec_{1}$ en $M_{1}$ et $+\widehat{T_{2}}\vec$ en $M_{2}$, c'est-à-dire deux

flèches sortantes de la portion étudiée. C'est la convention de la figure que nous retenons, et qui est
la seule cohérente avec l'idée de tension d'un fil : en un point $M$, la partie amont tire vers l'arrière
la partie aval, elle exerce donc sur elle $-T(M)t(M)$, et réciproquement la partie aval exerce sur la
partie amont $+T(M)t(M)$. Avec cette conventi $\widehat{on}$, $T > 0$ signifie « tuyau tendu », ce que confirmera
le résultat. (Avec la c $\widehat{o}$ nvention littérale de la phrase, on trouverait le même résultat au signe global

près, $T = -(\mu Qv + pA)$; il suffit de préciser la convention adoptée en tête de question.)

$-T t(M1)$ surface de contrôle $[M_{1},M_{2}]$
$\widehat$

$M^{1} t(M1) +T t(M2)$
$\widehat \widehat$
$t(M_{2})$
$\widehat$
$+pAt(M_{1})$
$\widehat M_{2}$

$-pAt(M_{2})$
$\widehat$
**Figure 2** – Bilan de quantité de mouvement sur la portion de tuyau comprise entre $M_{1}$ et $M_{2}$ :
tensions du tuyau (en rouge) et forces de surpression sur les deux sections droites (en bleu). Le sol,
mouillé, n'exerce aucun frottement et sa réaction normale compense le poids.

**Stratégie.** On applique la relation (1) à la portion de tuyau comprise entre $M_{1}$ et $M_{2}$ (fluide et
paroi souple, de masse négligeable). On recense les actions extérieures : tensions aux deux extrémités,
forces de surpression sur les deux sections droites, actions du sol et de l'atmosphère. Les deux vecteurs
$t(M_{1})$ et $t(M_{2})$ étant non colinéaires, ils forment une famille libre du plan : l'égalité vectorielle se
$\widehat{sc}$ inde alo $\widehat{rs}$ en deux égalités scalaires, ce qui donne d'un coup $T(M_{1}) = T(M_{2})$ et la valeur commune.

**Rédaction.** Système et actions. Surface de contrôle : la portion de tuyau comprise entre $M_{1}$ et
$M_{2}$, paroi comprise. Les actions extérieures sont :
— la tension exercée par la partie amont en $M_{1}$ : $-T(M_{1})t(M_{1})$;
$\widehat$
— la tension exercée par la partie aval en $M_{2}$ : $+T(M_{2})t(M_{2})$;
$\widehat$
— la force de surpression du fluide amont sur la section d'entrée, d'aire $A$ : $+pAt(M_{1})$ (elle pousse
$\widehat$
le fluide vers l'aval);

— la force de surpression du fluide aval sur la section de sortie : $-pAt(M_{2})$;
$\widehat$
— l'atmosphère : résultante nulle sur une surface fermée (rappel de l'énoncé);

— le poids et la réaction du sol : ils se compensent, et l'énoncé précise que l'on n'écrit que la
composante horizontale du bilan; le sol est mouillé, il n'y a pas de frottement.
La surpression $p$ est supposée constante le long du tuyau (pertes de charge négligées dans cette
partie), et l'aire vaut $A$ aux deux extrémités.
Bilan. Avec $\vec{v}(M_{i}) = v t(M_{i})$ et $v$ uniforme (question 3), la relation (1) donne
$\mu Qv \bigl(\widehat t(M_{2}) - \widehat t(\widehat M_{1})\bigr) = -T(M_{1})\widehat t(M_{1}) + T(M_{2})\widehat t(M_{2}) + pA\widehat t(M_{1}) - pA\widehat t(M_{2}).$

En regroupant :

$\Bigl[\mu Qv + pA - T(M_{2})\Bigr]\widehat t(M_{2}) + \Bigl[T(M_{1}) - \mu Qv - pA\Bigr]\widehat t(M_{1}) = \vec0.$

généCroanl c $t$ l $($ u $M$ sio$)$ n.etL $t$'é $(M$ non$)$ cé **ne** ind **so** iq **n** u **t** e **p** q **a** u **s** e **c** la **ol** s **i** i **n** tu **é** a **a** t **i** i **r** o **e** n **s** r:elcatilfiagmneillne'e $\bigl($ s $t$ t $(M$ pas$),$ s $t$ t $($ a $M$ ble$)$, $\bigr)$ deosntclibqruee, detanlessledecuaxs
$1 2 1 2$
$\widehat \widehat$
coefficie $\widehat{nt}$ s sont n $\widehat{é}$ cessairement nuls :

$T(M_{1}) = \mu Qv + pA$ et $T(M_{2}) = \mu Qv + pA.$

Les points $M_{1}$ et $M_{2}$ étant quelconques (pourvu que les tangentes y diffèrent), la tension est la même
partout :
$T(M_{1}) = T(M_{2}) = T = \mu Qv + pA = \frac{\mu Q^{2}}{A} + pA$

En particulier $T > 0$ (la surpression $p$ est positive dans un tuyau alimenté) : le tuyau est bien tendu,
ce qui justifie a posteriori la convention adoptée. $\square$

**Remarque.** Le résultat éclaire la remarque de l'énoncé sur l'instabilité de la position rectiligne :
en tout point où le tuyau est courbé, la résultante des deux tensions et des deux forces de pression
est dirigée vers l'extérieur de la courbure et tend à redresser le tuyau. Une configuration courbée ne
peut donc être en équilibre que si le tuyau est retenu, et le tuyau « se déroule » spontanément —
ce que constate tout pompier au moment de la mise en eau.

**Commentaire du correcteur.** C'est la question la plus délicate de la partie II, et l'une des
plus discriminantes de l'épreuve. Trois écueils. **(i)** Oublier les forces de pression $pA$ sur les sections
droites : c'est, à notre avis, l'erreur la plus facile à commettre ici. On aboutit alors à $T = \mu Qv$,
résultat faux mais qui vérifie quand même $T(M_{1}) = T(M_{2})$, donc indétectable par le candidat
— d'où l'importance de recenser les actions par écrit, une par une. **(ii)** Ne pas exploiter la noncolinéarité : sans elle, on n'obtient qu'une seule équation scalaire et l'on ne peut pas conclure que
$T(M_{1}) = T(M_{2})$. La phrase « les vecteurs unitaires ne sont pas colinéaires » n'est pas là par
hasard, c'est une indication. **(iii)** Traiter le tuyau comme un solide rigide et oublier que la surface
de contrôle contient du fluide en mouvement : le terme $\mu Qv$ disparaît. Le point de vigilance de
rédaction : annoncer explicitement la convention de signe choisie pour $T\vec$ avant tout calcul. Une
copie qui explicite sa convention et trouve $T = \mu Qv + pA$ est cohérente de bout en bout — et c'est
bien ce résultat que la suite de l'énoncé (question 7) présuppose, puisqu'elle y écrit $T = \frac{1}{2}\mu Q^{2}\frac{1}{A}k_{1}$
avec $k_{1}$ positif.

**Question 5**

**Stratégie.** La vitesse de sortie s'obtient par conservation du débit à travers la lance. Pour $F\vec$, on
applique la relation (1) au système « lance + eau qu'elle contient », en entrant les résultats de la
question 4 : la tension du tuyau et la surpression $p$ à l'entrée de la lance se combinent en un unique
terme $-\mu Qv t_{s}$, ce qui fait disparaître $p$ du résultat.
$\widehat$

**Rédaction.** Vitesse de sortie. Le débit volumique se conserve entre la section d'entrée de la lance
(aire $A$, vitesse $v$) et la section de sortie (aire $A_{s}$, vitesse $v_{s}$) :

$Q = vA = v_{s}A_{s} =\Rightarrow v_{s} = \frac{A}{A_{s}} v = \frac{Q}{A_{s}}$

Comme $A_{s} < A$, on a $v_{s} > v$ : la lance accélère l'eau.
Force du pompier. On prend pour système la lance et l'eau qu'elle contient, entre sa section
d'entrée (aire $A$, surpression $p$, vitesse $v t_{s}$) et sa section de sortie (aire $A_{s}$, vitesse $v_{s}t_{s}$). Le jet
débouche à l'air libre : la surpression y e $\widehat{st}$ nulle. La lance est colinéaire au tuyau, don $\widehat{c}$ les deux

vitesses sont portées par $t_{s}$. Actions extérieures :
$\widehat$
— tension du tuyau amont : $-T t_{s}$, avec $T = \mu Qv + pA$ (question 4);
$\widehat$
— surpression du fluide amont sur la section d'entrée : $+pAt_{s}$ ;
$\widehat$
— surpression sur la section de sortie : nulle (jet libre);

— atmosphère : résultante nulle; poids : compensé par le pompier ou le sol, et l'on ne raisonne que
sur la composante le long de $t_{s}$ ;
$\widehat$
— action du pompier : $F\vec$.

La relation (1) s'écrit

$\mu Q(v_{s} - v)\widehat t_{s} = -\bigl(\mu Qv + pA\bigr)\widehat t_{s} + pA\widehat t_{s} + F\vec = -\mu Qv \widehat t_{s} + F\vec,$

d'où, la surpression $p$ disparaissant :

$F\vec = \mu Qv_{s} t_{s} = \mu Q\vec{v}_{s}$
$\widehat$

Sens. $\mu Q > 0$, donc $F\vec$ est dirigée dans le **sens du jet** : le pompier doit **pousser** la lance vers
l'avant. Par réaction, l'eau et la lance le repoussent vers l'arrière : c'est le recul bien connu de la
lance à incendie, qui oblige les pompiers à s'arc-bouter. $\square$

section $A$, surpression $p F\vec = \mu Q\vec{v}s$

$-T t_{s}\vec{v} = v_{s}t_{s}$
$\widehat \frac{\vec v_{s}}{t_{s}} \widehat$

$pA$
section $\widehat{A_{s}}$, surpression nulle

**Figure 3** – Bilan sur le système « lance $+$ eau qu'elle contient ». La tension du tuyau et la surpression
d'entrée se combinent en $-\mu Qv t_{s}$ : la surpression $p$ n'apparaît pas dans $F\vec$.
$\widehat$

**Commentaire du correcteur.** La première partie de la question est immédiate; la seconde est un
beau test de rigueur. Le piège principal : oublier la tension du tuyau et écrire $F\vec = \mu Q(\vec{v}_{s}-\vec{v})-pAt_{s}$,
qui contient $p$ alors que l'énoncé annonce une expression en $\mu$, $Q$ et $\vec{v}_{s}$ seulement — l'énoncé don $\widehat{n}$ e

donc lui-même le moyen de se contrôler : si $p$ subsiste, c'est qu'une action a été oubliée. Second
piège : la figure 4 dessine $F\vec$ vers le bas-avant, ce qui peut faire hésiter sur le sens; il faut trancher
par le calcul, pas par le dessin. Troisième piège : répondre « le pompier tire » en raisonnant sur le
recul qu'il subit; la question porte sur la force que le pompier exerce sur la lance, qui est bien dirigée
vers l'avant.

**Question 6**

**Stratégie.** La question précédente portait sur le système « lance $+$ eau ». Ici l'on isole la lance
seule (la pièce solide), qui est en équilibre : on écrit son équilibre statique, ce qui fait apparaître
$F\vec_{eau}$ comme troisième force à côté de la tension et de $F\vec$.

**Rédaction.** On isole la lance seule, sans l'eau qu'elle contient. Elle est en équilibre (le pompier la
tient immobile) et sa masse est négligée. Les actions qui s'exercent sur elle sont :
— la tension du tuyau amont : $-T t_{s}$ ;
$\widehat$
— l'action de l'eau qu'elle contient : $F\vec_{eau} = F_{eau}t_{s}$ ;
$\widehat$
— l'action du pompier : $F\vec = F t_{s}$ avec $F = \mu Qv_{s}$ ;
$\widehat$
— l'atmosphère : résultante nulle (on travaille en surpressions).
La condition d'équilibre projetée sur $t_{s}$ s'écrit
$\widehat$
$-T + F_{eau} + F = 0 =\Rightarrow F_{eau} = T - F$

$\square$

**Commentaire du correcteur.** Question courte, mais qui exige de changer de système entre la
question 5 et la question 6 — et de le dire. Le piège : réutiliser le système « lance $+$ eau » de la
question 5, auquel cas $F\vec_{eau}$ est une force intérieure et n'apparaît pas. Second piège : écrire un bilan
de quantité de mouvement au lieu d'une condition d'équilibre : la lance seule ne contient pas de
fluide en mouvement, son bilan est purement statique. Enfin, ne pas oublier que $F\vec_{eau}$ est l'action de
l'eau sur la lance, et non la réaction de la lance sur l'eau.

**Question 7**

**Stratégie.** La relation de Bernoulli entre l'entrée et la sortie de la lance fournit la surpression $p$
en fonction des deux vitesses; on la réinjecte dans $T = \mu Qv + pA$, puis on exprime tout en fonction

de $Q$, $A$ et du rapport $A/A_{s}$ grâce à $v = Q/A$ et $v_{s} = Q/A_{s}$. Enfin $F_{eau} = T -F$ (question 6) donne
$k_{2}$.

**Rédaction.** Relation de Bernoulli. Entre l'entrée et la sortie de la lance, l'énoncé précise que
l'écoulement est parfait, stationnaire, incompressible et homogène : la relation de Bernoulli est
applicable le long d'une ligne de courant. La lance est horizontale et, hors partie III, la gravité
n'intervient pas; en travaillant en surpressions (surpression nulle en sortie, jet libre) :

$p + \frac{1}{2}\mu v^{2} = 0 + \frac{1}{2}\mu v_{s}^{2}$ soit $p = \frac{1}{2} \mu\bigl(v_{s}^{2} - v^{2}\bigr) > 0.$

Expression de $T$. Avec $v = Q/A$ et $v_{s} = Q/A_{s}$, la question 4 donne

$T = \mu Qv + pA = \frac{\mu Q^{2}}{A} + \frac{\mu A}{2} \bigl(\frac{Q^{2}}{A^{2}}_{s} - \frac{Q^{2}}{A^{2}}\bigr) = \frac{\mu Q^{2}}{A} + \frac{\mu Q^{2}}{2A} \Bigl[\bigl(\frac{A}{A_{s}}\bigr)^{2} - 1\Bigr]$

$= \frac{1}{2} \mu Q^{2} \frac{1}{A} \Bigl[2 + \bigl(\frac{A}{A_{s}}\bigr)^{2} - 1\Bigr].$

Donc
$T = \frac{1}{2} \mu Q^{2} \frac{1}{A} k_{1}$ avec $k_{1} = 1 + \bigl(\frac{A}{A_{s}}\bigr)^{2}$

Expression de $F_{eau}$. D'après la question 5, $F = \mu Qv_{s} = \frac{\mu Q^{2}}{A_{s}} = \frac{1}{2}\mu Q^{2}\frac{1}{A} \cdot \frac{2A}{A_{s}}$. Avec la question

6 : $F_{eau} = T - F = \frac{1}{2}\mu Q^{2}\frac{1}{A} \Bigl[1 + \bigl(\frac{A}{A_{s}}\bigr)^{2} - \frac{2A}{A_{s}}\Bigr] = \frac{1}{2}\mu Q^{2}\frac{1}{A} \bigl(\frac{A}{A_{s}} - 1\bigr)^{2} .$

Soit
$F_{eau} = \frac{1}{2} \mu Q^{2} \frac{1}{A} k_{2}$ avec $k_{2} = \bigl(\frac{A}{A_{s}} - 1\bigr)^{2}$

Sens de l'action de l'eau et comparaison. Le coefficient $k_{2}$ est un carré : il est positif (et nul
seulement si $A_{s} = A$, c'est-à-dire en l'absence de lance). Donc $F_{eau} > 0$ : **l'eau pousse la lance**
**vers l'avant**, dans le sens de l'éjection. Enfin

$T - F_{eau} = F = \frac{\mu Q^{2}}{A_{s}} > 0 =\Rightarrow T > F_{eau}$

La tension du tuyau l'emporte donc toujours sur l'action de l'eau, et l'écart vaut exactement la force
$F$ que le pompier doit fournir. En ordre de grandeur, pour $A/A_{s} \gg 1$, $k_{1} \simeq k_{2} \simeq (A/A_{s})^{2}$ : les deux
forces sont très voisines en valeur relative, alors même que leur différence $F$ est ce que le pompier
ressent. $\square$

no $400 2$
is $k_{1} = 1 + x$ (tension $T$)
ne $k_{2} = (x - 1)^{2}$ (action de l'eau $F_{eau}$)
mid $300 k_{1} - k_{2} = 2x$ (force du pompier $F$)

s
n
as $200$
st
nei
c $100$
ffie
oc
$0$
$2 4 6 8 10 12 14 16 18 20$
$x = A/A_{s}$

**Figure 4** – Les trois coefficients de la partie II en fonction du rapport de contraction $x = A/A_{s}$.
Les courbes de $k_{1}$ et $k_{2}$ se resserrent en valeur relative quand $x$ croît, mais leur écart $2x$ — ce que
le pompier doit tenir — croît sans cesse.

**Commentaire du correcteur.** Question centrale de la partie, et très guidée : l'énoncé annonce
la forme $\frac{1}{2}\mu Q^{2}\frac{1}{A}k$, ce qui fournit un contrôle dimensionnel immédiat ( $k_{1}$ et $k_{2}$ doivent être sans
dimension et ne dépendre que de $A/A_{s}$). Pièges. **(i)** Écrire Bernoulli en pressions absolues en oubliant
que le sujet impose les surpressions : le terme de pression atmosphérique se simplifie de toute façon,
mais le candidat doit le dire. **(ii)** Oublier de vérifier les hypothèses de Bernoulli : l'énoncé les
énumère juste avant la question, il attend qu'on les cite. **(iii)** Ne pas reconnaître le carré parfait
dans $1+x^{2}-2x$ : c'est le résultat élégant de la question, et le signe de $F_{eau}$ en découle sans discussion.
Une copie qui laisse $k_{2}$ sous forme développée perd le bénéfice de la conclusion sur le sens de $F\vec_{eau}$.

**Question 8**

**Stratégie.** Application numérique directe des expressions de la question 7. On convertit d'abord
le débit en unités du système international, puis on calcule le préfacteur $\frac{1}{2}\mu Q^{2}/A$ une seule fois.

**Rédaction.** Conversions.
$Q = 600 L \cdot min^{-1} = \frac{600 \times 10^{-3}}{60} m^{3} \cdot s^{-1} = 1,0 \times 10^{-2} m^{3} \cdot s^{-1}, \frac{A}{A_{s}} = \frac{10 \times 10^{-3}}{0,5 \times 10^{-3}} = 20.$

Vitesses : $v = Q/A = \frac{10^{-2}}{10^{-2}} = 1 m \cdot s^{-1}$ et $v_{s} = Q/A_{s} = \frac{10^{-2}}{0,5 \times 10^{-3}} = 20 m \cdot s^{-1}$.

Préfacteur.
$\frac{1}{2} \mu \frac{Q^{2}}{A} = \frac{1}{2} \times 10^{3} \times \frac{(10^{-2})^{2}}{10 \times 10^{-3}} = \frac{1}{2} \times 10^{3} \times 10^{-2} = 5,0 N.$

Résultats. Avec $k_{2} = (20 - 1)^{2} = 361$ et $k_{1} = 1 + 20^{2} = 401$ :

$F_{eau} = 5,0 \times 361 = 1,8 \times 10^{3} N, T = 5,0 \times 401 = 2,0 \times 10^{3} N, F = T - F_{eau} = 2,0 \times 10^{2} N.$

On vérifie directement $F = \mu Qv_{s} = 10^{3} \times 10^{-2} \times 20 = 200 N$. Avec le chiffre significatif unique
demandé par l'énoncé :

$F_{eau} \approx 2 \times 10^{3} N$ et $F \approx 2 \times 10^{2} N$

Ordre de grandeur. $F \approx 200 N$ correspond au poids d'une masse de $20 kg$ : c'est considérable
mais tenable par un homme arc-bouté, et cela explique qu'une lance de gros débit soit tenue à deux.
En revanche $F_{eau} \approx 2 kN$, soit le poids d'une masse de $200 kg$, montre que la lance elle-même et son
raccord doivent être dimensionnés bien au-delà de ce que « ressent » le pompier. $\square$

**Commentaire du correcteur.** Question de trois lignes, mais où l'on se trompe bêtement. **(i)** La
ctpoohunytvseircraisetienorn.. **((** $6$ **ii** $0$ **iii** $0$**))** L $L$ S'aé $\cdot$ nn $m$ so $i$ n $n$ cc $a^{-}$ é $l^{1}$ cium $\rightarrow$ lapto $1$ rsi $0$ c $e^{-}$ e, $«^{2}$ f $m$ uan $c^{3}$ toc $\cdot$ hr $si^{-}$ isff $e^{1}$ rre: $\frac{1}{2}$ sdi $\mu$ igv $Q$ nis $i_{2}$ fii$/$ oc $A$ nat $=$ pifa»r $5$: $1N0$ d $0$ oa $0$ nvnaeentrtp $1$ da $8$ er $05$ m $60N$ u,ltuninp'elsifetarcptpaeasurru $k$ n $6$ e $0$ eroétup $k$ bolniéséevfaidtieet

$1 2$
toute gymnastique. Ajouter une phrase d'interprétation en ordre de grandeur (« $200 N$, c'est $20 kg$
») coûte dix secondes et prouve que le résultat a été relu.
## Partie III — Jet d'eau vertical

2

$e_{z}$
$\widehat$
$h$
$e_{x} \vec{g}$
$\widehat \vec{v}_{s}$

$d$ 1
Réseau de distribution
surpression $p0$ 0 $\vec{v}$
$D$
vitesse négligeable

$L$

**Figure 5** – Le jet vertical : O0 raccord au réseau (surpression $p_{0}$, vitesse nulle), O1 sortie du
rétrécissement (surpression nulle, vitesse $v_{s}$), O2 sommet du jet (surpression nulle, vitesse nulle).
Bernoulli s'applique de O1 à O2 dans tous les cas; de O0 à O1 seulement si l'on néglige les pertes de
charge.

**Question 9**

**Stratégie.** Entre la sortie du tuyau et le sommet du jet, le fluide est parfait, les frottements de l'air
sont négligés et la pression reste la pression atmosphérique (surpression nulle) sur toute la surface
du jet : c'est exactement le cadre de la relation de Bernoulli, qui se réduit ici à la conservation de
l'énergie mécanique massique.

**Rédaction.** On applique la relation de Bernoulli le long de la ligne de courant axiale du jet, entre
le point O1 de sortie ( $z = 0$, vitesse $v_{s}$, surpression nulle) et le sommet O2 ( $z = h$, vitesse nulle car
le jet y rebrousse chemin, surpression nulle également puisque le jet est à l'air libre). Le fluide est
parfait, incompressible, homogène, en écoulement stationnaire :

$0 +\frac{1}{2}\mu v_{s}^{2} + \mu g \times 0 = 0 +\frac{1}{2}\mu \times 0 + \mu gh.$
$s_{ur}\{_{p}\}_{re}\{_{s}\}_{sion} s_{ur}\{_{p}\}_{re}\{_{s}\}_{sion}$

D'où
$2$
$h = \frac{v_{s}}{2g}$

$\square$

**Remarque.** On aurait pu raisonner sur une particule de fluide en chute libre : l'énergie mécanique
massique $\frac{1}{2}v^{2} + gz$ se conserve, ce qui donne le même résultat. C'est le classique « $h = v^{2}/2g$ » de
la balistique verticale, ici valable parce que la pression est uniforme (atmosphérique) tout le long du
jet libre.

**Commentaire du correcteur.** Question la plus facile de la partie. L'unique point de vigilance est
la justification : dire pourquoi la surpression est nulle aux deux extrémités (jet libre, en contact avec
l'atmosphère) et pourquoi la vitesse est nulle au sommet. Répondre « $h = v_{s}^{2}/2g$ par conservation
de l'énergie » sans une ligne de justification, c'est ce que l'énoncé annonce en tête : « une réponse
donnée sans justification ne sera pas prise en compte ».

**Question 10**

**Stratégie.** On applique de nouveau Bernoulli, cette fois entre le réseau de distribution (vitesse
négligeable, surpression $p_{0}$) et la sortie du tuyau, en admettant avec l'énoncé qu'il n'y a aucune
perte. On enchaîne avec le résultat de la question 9. La question « la hauteur est-elle modifiée si l'on
rétrécit la sortie? » se lit alors sur l'expression obtenue.

**Rédaction.** Vitesse de sortie idéale. Entre O0 (réseau : surpression $p_{0}$, vitesse négligeable, altitude
$z = 0$ puisque le tuyau est horizontal) et O1 (sortie du tuyau : surpression nulle, vitesse $v_{s,m}$, altitude
$z = 0$) :
$2 \surd$
$p_{0} + \frac{1}{2}\mu \times 0 + \mu g \times 0 = 0 + \frac{1}{2}\mu v_{s,m} + \mu g \times 0 =\Rightarrow v_{s,m} = \frac{2p_{0}}{\mu}$

Hauteur maximale. Avec la question 9 :

$2$
$h_{m} = \frac{v_{s,m}}{2g} = \frac{p_{0}}{\mu g}$

Effet du rétrécissement. L'expression de $h_{m}$ ne fait intervenir **ni** $d$**, ni** $D$**, ni** $L$ : dans ce modèle
sans perte, **rétrécir la sortie ne modifie pas la hauteur du jet**. C'est logique : la surpression
du réseau est intégralement convertie en énergie cinétique, puis en énergie potentielle de pesanteur,
quelle que soit la géométrie intermédiaire. Le rétrécissement change le débit (donc $v$ dans la conduite),
pas la vitesse de sortie.
Application numérique. Pour $p_{0} = 3 bar = 3 \times 10^{5} Pa$ :

$\sqrt{600}\surd -_{1}$
$v_{s,m} = \frac{2 \times 3 \times 10^{5}}{10^{3}} = \approx 24,5 m \cdot s , h_{m} = \frac{3 \times 10^{5}}{10^{3} \times 10} = 30 m.$

Soit, avec le chiffre significatif demandé,

$h_{m} \approx 3 \times 10^{1} m$

Trente mètres, soit un immeuble de dix étages : c'est manifestement bien au-delà de ce qu'on observe avec un tuyau d'arrosage domestique. Cet écart est précisément ce que les pertes de charge,
introduites ensuite, vont expliquer. $\square$

**Commentaire du correcteur.** La question a une valeur pédagogique forte : elle établit le résultat
contre-intuitif (le rétrécissement ne sert à rien) que la suite viendra nuancer. Le piège le plus courant :
répondre « oui, la hauteur augmente si on rétrécit », par mémoire de l'expérience du tuyau d'arrosage,
alors que le calcul, dans le cadre posé, dit le contraire. Il faut répon $\surd$ dre au modèle, pas au souvenir.
Deuxièm $\surd$ e ge : ou $\surd$ b er que $1 bar = 10^{5} Pa$. $\surd$ T isième : la racine $600$ sans calculatrice — il suffit
$\frac{piè}{600} \frac{li}{6} \frac{ro}{6}$
d'écrire $= 10 \approx 24,5$, et de retenir $\approx 2,45$. Enfin, commenter le résultat ( $30 m$, c'est
irréaliste) est exactement le réflexe attendu et prépare la suite.

**Question 11**

**Stratégie.** Trois sous-questions indépendantes : une question de culture sur les nombres sans
dimension d'un écoulement en conduite, le nom de l'abaque correspondante, puis une application
de la relation (2) de la partie I à une conduite de section constante, où le terme d'énergie cinétique
disparaît.

**Rédaction.** Nombres sans dimension. Le coefficient de perte de charge $f$ dépend de deux nombres
sans dimension :
— le **nombre de Reynolds** $Re = \frac{\mu v D}{\eta}$ (avec $\eta$ la viscosité dynamique du fluide), qui compare

le transport convectif de quantité de mouvement à son transport diffusif et distingue régime
laminaire et régime turbulent;
— la **rugosité relative** $\frac{e}{D}$, rapport de la hauteur caractéristique $e$ des aspérités de la paroi au

diamètre de la conduite.
Représentation graphique. Le tracé de $f$ en fonction de $Re$, pour différentes valeurs de la rugosité
relative $e/D$, en échelles logarithmiques, s'appelle le **diagramme (ou abaque) de Moody**.
Puissance dissipée. On applique la relation (2) de la question 2 à la portion de conduite comprise
entre les sections de surpressions $p_{1}$ (amont) et $p_{2}$ (aval), de même diamètre $D$ donc de même aire
$S = \pi D^{2}/4$ :
— la conduite ayant une section constante, la conservation du débit impose $v_{e} = v_{s} = v$ : le membre
de gauche $\frac{1}{2}\mu Q(v_{s}^{2} - v_{e}^{2})$ est **nul**;

— $P_{ext}$ est la puissance des forces de surpression sur les deux sections : la section amont reçoit $p_{1}S$
dans le sens de l'écoulement et se déplace à la vitesse $v$, d'où une puissance $p_{1}Sv = p_{1}Q$; la
section aval fournit de même $-p_{2}Q$. La paroi latérale est fixe et n'exerce aucune puissance, et
l'atmosphère non plus (énoncé). Donc $P_{ext} = (p_{1} - p_{2})Q$;

— $P_{int}$ est la puissance des actions intérieures. Le fluide étant incompressible, les forces de pression
internes ne travaillent pas : seules les forces de viscosité contribuent, et elles sont dissipatives.
On pose donc $P_{int} = -P_{dis}$ avec $P_{dis} \geq 0$.
La relation (2) donne alors $0 = -P + (p - p )Q$, soit
$\frac{dis 1 2}{2}$
$P_{dis} = (p_{1} - p_{2})Q = \frac{1}{2} \mu v \frac{L}{D} f Q$

Elle est bien positive puisque $p_{1} > p_{2}$ : le fluide perd de l'énergie mécanique, convertie en énergie
interne (échauffement). $\square$

**Commentaire du correcteur.** Les deux premières sous-questions relèvent de la culture de l'ingénieur : le nombre de Reynolds est explicitement au programme de PSI (il y est présenté comme
rapport de deux temps caractéristiques), la rugosité relative et le diagramme de Moody ne le sont
pas et relèvent de la culture générale — il faut les citer sans s'y attarder, et une copie qui ne connaît
pas le nom « Moody » ne doit pas y perdre plus de trente secondes. En revanche, la troisième
sous-question est du cours pur et porte l'essentiel de la question : le point-clé est de remarquer
que $\Delta E_{c} = 0$ à section constante, ce qui identifie immédiatement la dissipation à la puissance des
forces de pression. L'erreur attendue est de confondre $P_{int}$ et $P_{dis}$ au signe près, et de conclure à une
puissance dissipée négative : toujours vérifier le signe physique en fin de calcul.

**Question 12**

**Stratégie.** On écrit un bilan d'énergie mécanique entre le réseau et la sortie du rétrécissement en y
ajoutant les deux pertes de charge (régulière dans la conduite, singulière au rétrécissement) : c'est la

relation de Bernoulli « généralisée ». Les deux vitesses $v$ et $v_{s}$ sont ensuite reliées par la conservation
du débit, qui fait apparaître le rapport $d/D$ à la puissance 4. On reconnaît enfin $p_{0} = \frac{1}{2}\mu v_{s,m}^{2}$
(question 10) pour éliminer $p_{0}$.

**Rédaction.** Bilan. Entre O0 (réseau : surpression $p_{0}$, vitesse négligeable) et O1 (sortie du rétrécissement : surpression nulle, vitesse $v_{s}$), tous deux à la même altitude, l'énergie mécanique volumique
se conserve aux pertes de charge près :

$p_{0} + 0 = 0 + \frac{1}{2}\mu v_{s}^{2} + \frac{1}{2}\mu v^{2}\frac{L}{D}f + \frac{1}{2}\mu v_{s}^{2}K .$

$\{_{en}\}\{_{O0}\} \{ e_{n}\}\{_{O1} \} \{ \}\{ \} p_{er}\{_{te s}\}_{in}\{_{gu}\}_{lière}$
perte régulière

(L'énoncé précise que les pertes au raccordement réseau/tuyau sont négligées, et que le diamètre de
la conduite est $D$ sur toute la longueur $L$.)
Conservation du débit. L'écoulement est incompressible et permanent :

$Q = v \frac{\pi D^{2}}{4} = v_{s} \frac{\pi d^{2}}{4} =\Rightarrow v = v_{s} \bigl(\frac{d}{D}\bigr)^{2} =\Rightarrow v^{2} = v_{s}^{2} \bigl(\frac{d}{D}\bigr)^{4} .$

Résolution. En reportant :

$p_{0} = \frac{1}{2}\mu v_{s}^{2} \Bigl[1 + K + f \frac{L}{D} \bigl(\frac{d}{D}\bigr)^{4}\Bigr].$

Or $p_{0} = \frac{1}{2}\mu v_{s,m}^{2}$ d'après la question 10. D'où

$v_{s} = \frac{v_{s,m}}{\bigl( \bigr)^{4}}$
$\surd$
$1 + K + f \frac{L}{D} \frac{d}{D}$

Cohérence. Si l'on néglige toutes les pertes, $f = 0$ et $K = 0$, le dénominateur vaut $1$ et l'on
retrouve bien $v_{s} = v_{s,m}$ : le résultat est cohérent avec la question 10. $\checkmark$

Hauteur du jet. La question 9 reste valable (le jet libre, lui, n'a pas de perte) :

$2$
$h = \frac{v_{s}}{2g} =\Rightarrow h = \frac{h_{m}}{\bigl( \bigr)^{4}}$
$1 + K + f \frac{L}{D} \frac{d}{D}$

Peut-on dépasser $h_{m}$ ? Les coefficients de perte de charge sont positifs ou nuls ( $K \geq 0$, $f \geq 0$)
car les pertes de charge sont dissipatives (question 11 : $P_{dis} \geq 0$); les rapports $L/D$ et $d/D$ sont
positifs. Le dénominateur est donc $\geq 1$, et

$h \leq h_{m} :$ il est impossible de faire monter le jet au-delà de $h_{m}.$

$h_{m} = p_{0}/(\mu g)$ est une **borne supérieure absolue**, atteinte seulement dans la limite idéale sans
perte. Rétrécir la sortie ne permet pas de la dépasser : cela permet seulement de s'en rapprocher, en
annulant le terme de perte régulière. $\square$

**Commentaire du correcteur.** Question-clé de la partie III, et à notre avis l'une des plus discriminantes de l'épreuve. Quatre pièges. (i) Comprendre « Bernoulli est applicable sur cette portion »
comme « il n'y a pas de perte » — alors que la phrase ne concerne que le raccordement : la formule de
Bernoulli doit ici être complétée par les deux termes de perte. **(ii)** Appliquer la perte régulière avec la

vitesse $v_{s}$ au lieu de $v$ : la loi de Darcy-Weisbach porte sur la vitesse dans la conduite de diamètre $D$.
(iii) Oublier de relier $v$ et $v_{s}$, ce qui empêche l'apparition du rapport $(d/D)^{4}$ demandé par l'énoncé :
là encore, l'énoncé annonce la forme du résultat, ce qui permet de s'auto-contrôler. (iv) Répondre
« oui » à la dernière question par enthousiasme expérimental : le rétrécissement augmente $h$ par
rapport à la situation avec conduite longue, jamais au-delà de $h_{m}$. L'énoncé demande explicitement
la vérification de cohérence dans le cas sans perte : elle prend une ligne, il serait absurde de s'en
priver.

**Question 13**

Stratégie. Application numérique de la question 12 dans deux configurations : avec rétrécissement ( $d = 1 mm$, perte singulière présente, $K = 0,5$) et sans rétrécissement (la conduite débouche
directement, $d = D$, et il n'y a alors plus de perte singulière, $K = 0$). On calcule à chaque fois le
dénominateur, puis $h$, $v_{s}$ et $v$.

Rédaction. Données et grandeurs auxiliaires.

$K = 0,5, f = 0,02, L = 25 m, D = 2,5 cm, d = 1 mm, h_{m} = 30 m, v_{s,m} = 24,5 m \cdot s^{-1}.$

$\frac{L}{D} = \frac{25}{2,5 \times 10^{-2}} = 1,0 \times 10^{3}, f \frac{L}{D} = 0,02 \times 10^{3} = 20, \frac{d}{D} = \frac{10^{-3}}{2,5 \times 10^{-2}} = 4,0 \times 10^{-2}.$

Cas 1 — avec rétrécissement. $\bigl(\frac{d}{D}\bigr)^{4} = (4 \times 10^{-2})^{4} = 2,56 \times 10^{-6}$, donc $f \frac{L}{D} \bigl(\frac{d}{D}\bigr)^{4} = 20 \times$

$2,56 \times 10^{-6} = 5,1 \times 10^{-5}$ : la perte régulière est totalement négligeable. Le dénominateur vaut

$1 + K + f \frac{L}{D} \bigl(\frac{d}{D}\bigr)^{4} = 1 + 0,5 + 5,1 \times 10^{-5} \simeq 1,50.$

D'où
$2 -_{1}$
$h = \frac{30}{1,50} = 20 m, v_{s} = \surd_{\frac{4,5}{1,50}} = \frac{24,5}{1,22} = 20 m \cdot s ,$

$v = v_{s} \bigl(\frac{d}{D}\bigr)^{2} = 20 \times (4 \times 10^{-2})^{2} = 20 \times 1,6 \times 10^{-3} = 3,2 \times 10^{-2} m \cdot s^{-1}.$

Cas 2 — sans rétrécissement. La conduite débouche directement : $d = D$, donc $(d/D)^{4} = 1$,
$v_{s} = v$, et il n'y a plus de perte singulière ( $K = 0$). Le dénominateur vaut

$1 + 0 + f \frac{L}{D} = 1 + 20 = 21.$

D'où
$2 -_{1}$
$h = \frac{30}{21} = 1,4 m, v_{s} = v = \surd_{\frac{4,5}{21}} = \frac{24,5}{4,58} = 5,3 m \cdot s .$

Tableau récapitulatif (valeurs arrondies à un chiffre significatif, comme demandé) :

$h$ (m) $v_{s}$ ( $m \cdot s^{-1}$) $v$ ( $m \cdot s^{-1}$)

Modèle idéal (aucune perte) $3 \times 10^{1} 2 \times 10^{1}$ —
Avec rétrécissement ( $d = 1$ mm) $2 \times 10^{1} 2 \times 10^{1} 3 \times 10^{-2}$
Sans rétrécissement ( $d = D$) $1 5 5$

**Table 1** – Hauteur du jet et vitesses, avec et sans rétrécissement de la sortie.

Interprétation, en une phrase. **Le rétrécissement effondre le débit, donc la vitesse** $v$ **dans**
**les** $25 m$ **de tuyau ; comme la perte de charge régulière varie comme** $v^{2}$**, elle devient né-**gligeable, et la quasi-totalité de la surpression du réseau reste disponible pour accélérer
**l'eau à la sortie.** $\square$

$20$
)
m( **point de fonctionnement** $d = 1$ **mm**
$h 15$
tej
u
d $10$
r
uet
ua $5$ modèle avec pertes
h
limite $h_{m}/(1 + K) = 20$ m
$0$
$0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1$
rapport de rétrécissement $d/D$

**Figure 6** – Hauteur du jet en fonction du rétrécissement. La courbe est plate sur presque tout le
domaine : dès que $d/D \lesssim 0,3$, la perte régulière est écrasée et $h$ sature à $h_{m}/(1+K)$. Le gain se joue
donc entièrement entre $d/D = 1$ et $d/D \simeq 0,4$. La courbe est tracée à $K = 0,5$ constant : elle vaut
$1,40$ m en $d/D = 1$, alors que le cas « sans rétrécissement » du tableau, calculé sans perte singulière
( $K = 0$, faute de convergent), donne $1,43$ m. L'écart, inférieur à $3 \%$, ne se voit pas à cette échelle.

**Commentaire du correcteur.** Question longue en apparence, courte en réalité si l'on a factorisé
le dénominateur en question 12. Pièges. **(i)** Oublier de supprimer $K$ dans le cas sans rétrécissement :
la perte singulière est celle du rétrécissement, elle n'a pas lieu d'être quand il n'y en a pas. Une
copie qui garde $K = 0,5$ trouve $h = 1,4 m$ contre $1,43$ : l'écart est faible et les deux lectures se
défendent, pourvu que l'hypothèse soit explicitée — mais elle doit l'être. **(ii)** La puissance 4 sur
$d/D$ : avec $d/D = 0,04$, on obtient $2,6\times10^{-6}$ ; une erreur de puissance change tout le raisonnement.
**(iii)** Oublier la troisième colonne du tableau : $v$ passe de $5 m \cdot s^{-1}$ à $3 cm \cdot s^{-1}$, soit un facteur
$170$, et c'est ce chiffre qui porte toute l'explication finale. **(iv)** La phrase d'explication : l'énoncé la
demande « simplement en une phrase », elle doit donc être courte et exacte. Dire « le rétrécissement
accélère l'eau » est insuffisant : ce qui compte, c'est la disparition de la perte de charge régulière
parce que $v$ s'effondre.
## Partie IV — Instabilité de Rayleigh-Plateau

**Remarque de périmètre.** La tension superficielle et la loi de Laplace ne figurent pas au programme de physique de PSI (millésime 2021) : l'énoncé les introduit et précise qu'on les admettra,
ainsi que les expressions des deux courbures principales. Toute la partie se traite donc avec les seuls
outils du programme : développements limités, intégrales usuelles, bilan d'énergie, analyse dimensionnelle, et équation différentielle linéaire du second ordre à coefficients constants. Nous n'utiliserons
à aucun moment l'équation d'Euler ni celle de Navier-Stokes, explicitement hors programme — ce
qui est d'ailleurs la raison pour laquelle l'énoncé propose, à partir de la question 19, un modèle «
très grossier » de tranche traitée comme un système fermé.

$\lambda = 2\pi/k$

col ventre
$\epsilon$

$R_{0}$
$r(z) = R + \epsilon sin(kz) z$

$z = -\lambda/4 z = +\lambda/4$

**Figure 7** – Profil du jet perturbé. La tranche étudiée aux questions 19 et 20 va d'un col ( $z = -\lambda/4$,
où $r$ est minimal) au ventre suivant ( $z = +\lambda/4$, où $r$ est maximal) : c'est la tranche où le déplacement
de fluide est le plus marqué.

**Question 14**

**Stratégie.** On lit l'unité de $\alpha$ sur la loi de Laplace admise par l'énoncé, puis on la réécrit sous la
forme énergétique qui justifie la relation $E_{p} = \alpha S$ utilisée dans toute la suite.

**Rédaction.** La loi de Laplace s'écrit $P_{int} - P_{ext} = \alpha\bigl(\frac{1}{R_{1}} - \frac{1}{R_{2}}\bigr)$. Le membre de gauche est une

pression, donc en $Pa = N \cdot m^{-2}$ ; les courbures $1/R_{i}$ sont en $m^{-1}$. Par homogénéité :

$[\alpha] = \frac{N \cdot m^{-2}}{m^{-1}} =\Rightarrow \alpha$ s'exprime en $N \cdot m^{-1}$

En multipliant numérateur et dénominateur par un mètre, $N \cdot m^{-1} = J \cdot m^{-2}$ : la tension superficielle
est aussi une énergie par unité d'aire. C'est cette seconde lecture qui donne un sens à la relation
$E_{p} = \alpha S$ utilisée aux questions 15 et 16, et qu'appelle « l'analyse dimensionnelle précédente »
mentionnée par l'énoncé. En unités de base : $kg \cdot s^{-2}$. $\square$

**Commentaire du correcteur.** Question de trois lignes, à ne pas sauter : elle est indépendante
de tout le reste de la partie, et reste donc accessible à une copie qui n'ira pas plus loin. Le vrai point
de vigilance est de donner les deux écritures équivalentes $N \cdot m^{-1}$ et $J \cdot m^{-2}$ : la seconde est celle
qui justifie $E_{p} = \alpha S$, et l'énoncé y fait explicitement allusion. La valeur numérique donnée en fin
d'énoncé, $\alpha = 7,2 \times 10^{-2}$ « SI », doit d'ailleurs être comprise comme $7,2 \times 10^{-2} N \cdot m^{-1}$ : c'est la
valeur classique pour l'interface eau/air à température ambiante, bonne à retenir.

**Question 15**

**Stratégie.** Le fluide est incompressible : la perturbation ne peut pas créer de volume. On écrit
donc l'égalité entre le volume de la tranche perturbée, calculé par intégration de $\pi r(z)^{2}$, et le volume
du cylindre initial de rayon $R_{0}$. Les intégrales de $sin(kz)$ et $sin^{2}(kz)$ sur une période complète sont
élémentaires.

**Rédaction.** Volume de la tranche perturbée. La section droite à la cote $z$ est un disque de rayon
$r(z)$, donc
$V = \int_{-\lambda/2}^{\lambda/2} \pi r(z)^{2} dz = \pi \int_{-\lambda/2}^{\lambda/2} \Bigl(R^{2} + 2R\epsilon sin(kz) + \epsilon^{2} sin^{2}(kz)\Bigr)dz.$

Les fonctions intégrées sont continues sur le segment $[-\lambda/2,\lambda/2]$ : l'intégrale est bien définie et se
scinde en trois. L'intervalle d'intégration est exactement une période de la perturbation, puisque
$\lambda = 2\pi/k$ :

$\int_{-\lambda/2}^{\lambda/2} sin(kz)dz = 0$ (fonction impaire sur un intervalle symétrique)$,$

$\int_{-\lambda/2}^{\lambda/2} sin^{2}(kz)dz = \int_{-\lambda/2}^{\lambda/2} \frac{1 - cos(2kz)}{2} dz = \frac{\lambda}{2},$

car $\int_{-\lambda/2}^{\lambda/2} cos(2kz)dz = \Bigl[\frac{sin(2kz)}{2k}\Bigr]_{-\lambda/2}^{\lambda/2} = 0$ ( $2k\lambda/2 = 2\pi$). Donc

$V = \pi \bigl(R^{2}\lambda + \frac{\epsilon^{2}\lambda}{2}\bigr) = \pi\lambda\bigl(R^{2} + \frac{\epsilon^{2}}{2}\bigr).$

Conservation du volume. Avant perturbation, la même tranche de longueur $\lambda$ était un cylindre de
rayon $R_{0}$, de volume $\pi R_{0}^{2}\lambda$. L'eau étant incompressible et la tranche étant délimitée par des sections
fixes de cotes $-\lambda/2$ et $\lambda/2$ :

$\pi\lambda\bigl(R^{2} + \frac{\epsilon^{2}}{2}\bigr) = \pi R_{0}^{2}\lambda =\Rightarrow R^{2} = R_{0}^{2} - \frac{\epsilon^{2}}{2}.$

Développement au second ordre. On pose $u = \epsilon/R_{0}$, supposé petit devant $1$ (hypothèse de
l'énoncé) : $\surd \bigl( \bigr)$
$R = R_{0} 1 - \frac{u^{2}}{2} = R_{0} 1 - \frac{u^{2}}{4} + O(u^{4}) ,$

$\sqrt{1 + x} 2 2$
en utilisant $= 1 + \frac{x}{2} + O(x )$ avec $x = -u /2 \rightarrow 0$. Au second ordre en $\epsilon/R_{0}$ :

$R = R_{0} \bigl(1 - \frac{\epsilon^{2}}{4R^{2}}_{0}\bigr) = R_{0} - \frac{\epsilon^{2}}{4R_{0}}$

$\square$

**Remarque.** Le rayon moyen diminue lorsque la perturbation apparaît, et ce à l'ordre deux seulement. C'est physiquement clair : à volume donné, un cylindre ondulé « gaspille » du volume dans
ses ventres (le volume varie comme $r^{2}$, il croît donc plus vite dans les ventres qu'il ne décroît dans
les cols), et le rayon moyen doit compenser en baissant. C'est exactement ce terme d'ordre deux,
souvent oublié, qui portera toute la physique de la question 16.

**Commentaire du correcteur.** Question technique mais courte. Pièges. **(i)** Oublier le terme
$\epsilon^{2} sin^{2}(kz)$ en le jugeant « négligeable » : c'est lui, et lui seul, qui donne le résultat; l'énoncé demande
explicitement le second ordre. **(ii)** Se tromper sur $\int sin^{2} = \lambda/2$ (et non $\lambda$ ou $0$) : la valeur moyenne
de $sin^{2}$ sur une période vaut $1/2$, c'est un réflexe à avoir. **(iii)** Écrire directement $R = R_{0}-\epsilon^{2}/(4R_{0})$
sans passer par $R^{2} = R_{0}^{2} - \epsilon^{2}/2$ : il faut voir apparaître le développement limité de la racine. Le
point de vigilance de rédaction : dire que $[-\lambda/2,\lambda/2]$ est une période exacte, c'est ce qui annule le
terme croisé.

**Question 16**

**S** $\surd$ **gie.** On développe l'intégrande de $S$ au second ordre en $\epsilon$ : la racine se développe par
$\frac{traté}{1 + x}$
$\simeq 1 + x/2$, le produit se tronque à l'ordre deux, et l'on intègre terme à terme sur une
période. Puis — c'est le point décisif — on réinjecte $R = R_{0} -\epsilon^{2}/(4R_{0})$ de la question 15, sans quoi
le résultat est faux. Enfin, la stabilité se lit sur le signe de $\gamma$ via $E_{p} = \alpha S$.

**Rédaction.** Développement de l'intégrande. On a $\frac{dr}{dz} = \epsilon k cos(kz)$, quantité du premier ordre en

$\epsilon$; donc $\bigl(\frac{dr}{dz}\bigr)^{2} = \epsilon^{2}k^{2} cos^{2}(kz)$ est du second ordre, et

$\sqrt{\bigl( \bigr)^{2}}$
$1 + \frac{dr}{dz} = 1 + \frac{\epsilon^{2}k^{2} cos^{2}(kz)}{2} + O(\epsilon^{4}).$

E $\epsilon s$ n $in$ m $(k$ u $z$ lt$)$ ip $\times$ li $\epsilon a_{2}$ n $kt_{2}$ p $c$ a $o$ r $s_{2}r\left(kzz))=/2R$ es $+$ t $\epsilon$ d $s$'o $in$ rd $(k$ re $z)$ 3e)t:en ne gardant que les termes d'ordre $\leq 2$ en $\epsilon$ (le produit

$\sqrt{\bigl( \bigr)^{2}}$
$r 1 + \frac{dr}{dz} = R + \epsilon sin(kz) + \frac{R\epsilon^{2}k^{2} cos^{2}(kz)}{2} + O(\epsilon^{3}).$

Intégration sur une période. Comme à la question 15, $\int_{-\lambda/2}^{\lambda/2} sin(kz)dz = 0$ et $\int_{-\lambda/2}^{\lambda/2} cos^{2}(kz)dz =$

$\lambda/2$. Donc

$S = 2\pi \int_{-\lambda/2}^{\lambda/2} r\sqrt{\bigl( \bigr)^{2}}1 + \frac{dr}{dz} dz = 2\pi \bigl(R\lambda + \frac{R\epsilon^{2}k^{2}}{2} \cdot \frac{\lambda}{2}\bigr) = 2\pi R\lambda\bigl(1 + \frac{k^{2}\epsilon^{2}}{4}\bigr).$

Réinjection de la question 15. Avec $R = R_{0} \bigl(1 - \frac{\epsilon^{2}}{4R^{2}}_{0}\bigr)$ :

$S = 2\pi R_{0}\lambda\bigl(1 - \frac{\epsilon^{2}}{4R^{2}}_{0}\bigr)\bigl(1 + \frac{k^{2}\epsilon^{2}}{4}\bigr) = 2\pi R_{0}\lambda\bigl(1 + \frac{\epsilon^{2}}{4} \bigl(k^{2} - \frac{1}{R^{2}}_{0}\bigr) + O(\epsilon^{4})\bigr).$

On identifie donc, au second ordre en $\epsilon$ :

$S = 2\pi R_{0}\lambda\bigl(1 + \gamma\epsilon^{2}\bigr)$ avec $\gamma = \frac{1}{4} \bigl(k^{2} - \frac{1}{R^{2}}_{0}\bigr)$

$2\pi\alpha$ C $R$ ri $\lambda$ tè $\bigl($ re $1 +$ de $\gamma\epsilon_{2}$ s $\bigr)$ ta.bLil'iéttéa.t Lno'énnepregriteurpboétceonrtrieelslpeondde às $\epsilon$ ur $=$ fac $0$ e. Cdoemmlae t $\alpha$ ra $>$ nc $0$ heet v $R$ au $\lambda$ t $>E0_{p}$ : $= \alpha S =$
$0 0$
— si $\gamma > 0$, $E_{p}$ est une fonction croissante de $\epsilon^{2}$ : $\epsilon = 0$ est un **minimum** d'énergie, toute
perturbation coûte de l'énergie et ne peut pas apparaître spontanément : le jet est **stable**;

— si $\gamma < 0$, $\epsilon = 0$ est un **maximum** local : la perturbation abaisse l'énergie de surface et croît
spontanément : le jet est **instable**.
La stabilité équivaut donc à

$k^{2} > \frac{1}{R^{2}} \Leftarrow\Rightarrow k > \frac{1}{R_{0}} ($ car $k > 0) \Leftarrow\Rightarrow \frac{2\pi}{\lambda} > \frac{1}{R_{0}} \Leftarrow\Rightarrow \lambda < 2\pi R_{0}.$

$0$
Soit
stabilité $\Leftarrow\Rightarrow \lambda < \lambda_{\ell}$ avec $\lambda_{\ell} = 2\pi R_{0}$
$\square$

$8$
$1 4\gamma R_{0}^{2}$
$2\bigr)-_{0} 6 \lambda\ell = 2\pi R0$

$R_{\pi}\lambda 4$
$2_{2}\bigl(=_{0} 2$

$R$
$\gamma 0$
$4$
stable instable
$2 4 6 8 10 12 14 16 18 20$
$\lambda/R_{0}$

**Figure 8** – Signe de $\gamma$ en fonction de la longueur d'onde. Toutes les perturbations plus longues que
la circonférence $2\pi R_{0}$ du jet abaissent l'énergie de surface : elles sont instables.

**Remarque.** Le critère a une lecture géométrique remarquable : le jet est instable dès que la longueur
d'onde de la perturbation dépasse la circonférence $2\pi R_{0}$ du jet. Comme il existe toujours, dans le
bruit ambiant, des perturbations de grande longueur d'onde, **aucun jet cylindrique n'est jamais**
**stable** : il se fragmente nécessairement. C'est l'observation de départ de l'énoncé.

**Commentaire du correcteur.** À notre avis la question la plus discriminante de la partie IV, et
pour une raison précise : **oublier de réinjecter** $R = R_{0} - \epsilon^{2}/(4R_{0})$. Une copie qui pose $R = R_{0}$
trouve $\gamma = k^{2}/4 > 0$ et conclut que toute perturbation est stable — contresens complet, puisque
l'énoncé part de l'observation que le jet se fragmente. Un candidat attentif dispose donc d'un test de
cohérence gratuit : si $\gamma$ est de signe constant, c'est que le calcul est faux. Second piège : se tromper
de moyenne, $\langle cos^{2}\rangle = 1/2$ et non $1$. Troisième : raisonner sur $S$ au lieu de $E_{p}$ sans dire que $\alpha > 0$, ou
inverser le sens du critère (l'instabilité correspond à une diminution d'énergie). Point de vigilance de
rédaction : écrire explicitement que $\epsilon = 0$ correspond à un minimum ou à un maximum d'énergie,
plutôt que d'affirmer sans justification.

**Question 17**

e **S** t **tr** p **a** e **t** rm **ég** e **i** t **e** d**.** e pOrnenddérvee $R$ lop $=$ pe $R$ lesàdceeutxocrodurer)b.uLreess pdréinnocmipianlaetseauurspernem $\bigl[1$ ie $+$ r $($ o $d$ r $r$ d$/$ re $dz$ e$)n_{2}\bigr]\epsilon_{p}$ (vl'aélneonntc $1$ éayuapurteomrisieer,
$0$
ordre puisque $(dr/dz)^{2}$ est du second ordre. On lit ensuite le signe du terme oscillant pour retrouver
le critère de la question 16.

**Rédaction.** Développement des courbures. Avec $r(z) = R_{0} + \epsilon sin(kz)$ au premier ordre (question
15 : $R = R_{0} + O(\epsilon^{2})$), et $\bigl(\frac{dr}{dz}\bigr)^{2} = O(\epsilon^{2})$ :

$2 1 2$
$\frac{1}{R_{1}} = \frac{1}{\Bigl[ \bigl( \bigr)2\Bigr]^{1/2}} = \frac{1}{r(z)} + O(\epsilon ) = \frac{1}{R_{0}} \cdot = \frac{1}{R_{0}} - \frac{\epsilon sin(kz)}{R^{2}} + O(\epsilon ),$
$r(z) 1 + \frac{dr}{dz} 1 + \frac{\epsilon sin(kz)}{R_{0}} 0$

en utilisant $\frac{1}{1 + x} = 1 - x + O(x^{2})$ pour $x = \epsilon sin(kz)/R_{0} \rightarrow 0$ (licite car $\epsilon \ll R_{0}$, donc $r(z)$ ne

s'annule pas). De même

$\frac{d^{2}r}{dz^{2}} 3 2 3$
$\frac{1}{R_{2}} = \Bigl[ \bigl(_{\frac{dr}{dz}}\bigr)_{2}\Bigr]_{3/2} = \frac{d^{2}r}{dz^{2}} + O(\epsilon ) = -\epsilon k sin(kz) + O(\epsilon ).$

$1 +$

Écart de pression. La loi de Laplace donne alors, au premier ordre en $\epsilon$ :

$\Delta P = P_{int} - P_{atm} = \alpha\bigl(\frac{1}{R_{1}} - \frac{1}{R_{2}}\bigr) = \alpha\bigl[\frac{1}{R_{0}} - \frac{\epsilon sin(kz)}{R^{2}}_{0} + \epsilon k^{2} sin(kz)\bigr],$

soit $\bigl( 2 \bigr)$
$\Delta P = \frac{\alpha}{R_{0}} + \alpha\epsilon k - \frac{1}{R^{2}} sin(kz).$

En reconnaissant $\gamma = \frac{1}{4} \Bigl(k^{2} - \frac{1}{R_{0}^{2}}\Bigr)$ (question 16) : $0$

$\Delta P = \frac{\alpha}{R_{0}} + 4\gamma \alpha\epsilon sin(kz)$

Le premier terme est la surpression de Laplace du cylindre non perturbé (uniforme, sans effet dynamique); le second est la modulation créée par la déformation.
Retour sur le critère de stabilité. L'énoncé indique le critère physique attendu : le système est
stable si l'écart de pression a un effet modérateur, c'est-à-dire s'il pousse le fluide des régions de
grand rayon vers celles de petit rayon — donc si la pression est **plus grande** là où le rayon est le
plus grand.
— Le rayon est maximal aux ventres, où $sin(kz) = +1$ : on y a $\Delta P = \frac{\alpha}{R_{0}} + 4\gamma\alpha\epsilon$.

— Il est minimal aux cols, où $sin(kz) = -1$ : on y a $\Delta P = \frac{\alpha}{R_{0}} - 4\gamma\alpha\epsilon$.

La pression est donc plus grande dans les ventres que dans les cols si et seulement si $4\gamma\alpha\epsilon > 0$,
c'est-à-dire (avec $\alpha > 0$ et $\epsilon > 0$) si et seulement si $\gamma > 0$, soit

$k^{2} > \frac{1}{R^{2}} \Leftarrow\Rightarrow \lambda < 2\pi R_{0} = \lambda_{\ell}.$

$0$
On retrouve **exactement** le critère de la question 16. $\square$

col ventre

$\lambda > 2\pi R_{0}$ : $\gamma < 0 \lambda < 2\pi R_{0}$ : $\gamma > 0$
le fluide fuit les cols : instable la pression rebouche les cols : stable

**Figure 9** – Lecture en pression du critère de stabilité. À grande longueur d'onde, la courbure axiale
(terme en $1/R_{2}$) l'emporte : la pression est plus forte dans les cols, qui se vident encore davantage.
À petite longueur d'onde, c'est la courbure radiale (terme en $1/R_{1}$) qui l'emporte et l'effet est
modérateur.

**Commentaire du correcteur.** Question de calcul guidé, mais où les signes sont redoutables.
**(i)** Le signe « $-$ » de la loi de Laplace entre $1/R_{1}$ et $1/R_{2}$ n'est pas conventionnel : il traduit le
fait que les deux courbures principales d'un col sont de sens opposés. Un signe perdu inverse tout
le critère. **(ii)** La dérivée seconde $d^{2}r/dz^{2} = -\epsilon k^{2} sin(kz)$ : attention au signe moins, qui vient
de la double dérivation du sinus. **(iii)** Il faut justifier que les dénominateurs valent $1$ au premier
ordre, sans quoi le développement est simplement affirmé. **(iv)** L'énoncé demande l'expression « en
fonction de $R_{0}$, $k$, $z$, $\gamma$, $\alpha$ et $\epsilon$ » : la présence de $\gamma$ et de $k$ dans la liste indique qu'on attend la
forme compacte $\alpha/R_{0} + 4\gamma\alpha\epsilon sin(kz)$; ne pas y voir de redondance. La deuxième sous-question («
retrouver la condition ») est une question de raisonnement, pas de calcul : elle se traite en cinq lignes
en s'appuyant sur le paragraphe d'énoncé qui précède, et il faut la rédiger, pas la survoler.

**Question 18**

**Stratégie.** Analyse dimensionnelle pure : on cherche le seul temps que l'on puisse former à partir
de $\mu$, $R_{0}$ et $\alpha$. On pose les exposants et on résout le système de trois équations (masse, longueur,
temps).

**Rédaction.** Les dimensions des trois grandeurs sont

$[\mu] = M \cdot L^{-3}, [R_{0}] = L, [\alpha] = M \cdot T^{-2}$ (question 14)$.$

Cherchons $\tau_{h} = \mu^{a}R_{0}^{b}\alpha^{c}$ homogène à un temps :

$a_{+c} -_{3a+b} -_{2c} \left\{\right\} a + c = 0$
$M L T = T \Leftarrow\Rightarrow \right\}-3a + b = 0 \Leftarrow\Rightarrow c = -\frac{1}{2}, a = \frac{1}{2}, b = \frac{3}{2}.$

$\left\{ -2c = 1$

Le système est de Cramer : la solution est unique, il n'existe donc qu'un seul temps caractéristique
constructible sur ces trois grandeurs, à un facteur numérique près :

$\sqrt{3}$
$\tau_{h} = \frac{\mu R_{0}}{\alpha}$

Interprétation. $\tau_{h}$ compare l'inertie du liquide (qui s'oppose au mouvement, via $\mu$) à la force
motrice capillaire (via $\alpha$). C'est le temps que met la capillarité à mettre en mouvement une masse
de liquide de taille $R_{0}$ : on l'appelle temps capillaire (ou temps de Rayleigh). $\square$

**Commentaire du correcteur.** Deuxième question autonome de la partie IV, accessible même
sans avoir traité les questions 15 à 17 : il ne faut surtout pas la sauter. Points de vigilance. **(i)**
Utiliser $[\alpha] = M \cdot T^{-2}$, résultat de la question 14 : c'est la seule dépendance entre les deux questions.
**(ii)** Justifier l'unicité de la solution (le système linéaire est inversible) est ce qui distingue une
analyse dimensionnelle rigoureuse d'une sim $\surd$ ple vérification a posteriori. **(iii)** Vérifier son résultat en
recalculant $[\tau_{h}]$ : $\surd ML^{-3} \cdot L^{3}/(MT^{-2}) = T^{2} = T$. $\checkmark$ **(iv)** Ne pas oublier la mention « à un facteur
numérique sans dimension près » : l'analyse dimensionnelle ne le donne pas, et c'est la question 20
qui le fournira.

**Question 19**

**Stratégie.** Le centre d'inertie d'un solide de révolution d'axe $Oz$ est sur l'axe, à la cote $z_{G} =$
$\frac{\int z dm}{\int dm}$, avec $dm = \mu\pi r(z)^{2}dz$. On développe $r^{2}$ au premier ordre en $\epsilon$; le dénominateur se calcule à

l'ordre $0$ (puisque le numérateur est déjà d'ordre $1$), et le numérateur se calcule par une intégration
par parties.

**Rédaction.** Mise en place. La tranche va de $z = -\lambda/4$ à $z = +\lambda/4$; $dm = \mu\pi r(z)^{2} dz$ et $\mu$ est
uniforme, donc
$\int^{\lambda/4} z r(z)^{2} dz$

$z_{G} = \frac{-\lambda/4}{\lambda/4}.$
$\int_{-\lambda/4} r(z)^{2} dz$

Au premier ordre en $\epsilon$, avec $R = R_{0}$ (autorisé par l'énoncé) : $r(z)^{2} = R_{0}^{2} + 2R_{0}\epsilon sin(kz) + O(\epsilon^{2})$.

Dénominateur. La fonction $z \mapsto sin(kz)$ est impaire et l'intervalle est symétrique, donc son
intégrale est nulle :
$\int_{-\lambda/4}^{\lambda/4} r dz = R_{0} \cdot \frac{\lambda}{2} + 0 + O(\epsilon ) = \frac{R_{0}\lambda}{2} + O(\epsilon ).$
$2 2 2 2 2$

Cette quantité est d'ordre $0$ et non nulle : on peut donc la garder à l'ordre $0$, puisque le numérateur
est d'ordre $1$.
Numérateur. La fonction $z \mapsto zR_{0}^{2}$ est impaire : son intégrale est nulle. Il reste, la fonction
$z \mapsto z sin(kz)$ étant paire :

$\int_{-\lambda/4}^{\lambda/4} z r^{2} dz = 2R_{0}\epsilon\int_{-\lambda/4}^{\lambda/4} z sin(kz)dz = 4R_{0}\epsilon\int_{0}^{\lambda/4} z sin(kz)dz.$

Une intégration par parties (fonctions de classe $\mathscr{C}^{1}$ sur le segment $[0,\lambda/4]$), avec $u = z$, $v^{\prime} = sin(kz)$,
$v = -cos(kz)/k$ :

$\int_{0}^{\lambda/4} z sin(kz)dz = \bigl[-\frac{z cos(kz)}{k}\bigr]_{0}^{\lambda/4} + \frac{1}{k} \int_{0}^{\lambda/4} cos(kz)dz = -\frac{\lambda}{4k} cos\Bigl(\frac{k\lambda}{4}\Bigr) + \frac{1}{k^{2}} sin\Bigl(\frac{k\lambda}{4}\Bigr).$

Or $\frac{k\lambda}{4} = \frac{k}{4} \cdot \frac{2\pi}{k} = \frac{\pi}{2}$, donc $cos(\pi/2) = 0$ et $sin(\pi/2) = 1$ : l'intégrale vaut $\frac{1}{k^{2}}$. D'où un numérateur

égal à $\frac{4R_{0}\epsilon}{k^{2}}$.

Résultat. En combinant, et avec $k = 2\pi/\lambda$ donc $k^{2} = 4\pi^{2}/\lambda^{2}$ :

$2$
$z_{G} = \frac{4R_{0}\epsilon/k}{R^{2}\lambda/2} = \frac{8\epsilon}{k^{2}\lambda R_{0}} = \frac{8\epsilon\lambda^{2}}{4\pi^{2}\lambda R_{0}} = \frac{2}{\pi^{2}} \cdot \frac{\lambda\epsilon}{R_{0}}.$

$0$
Soit
$z_{G} = \sigma \frac{\lambda\epsilon}{R_{0}}$ avec $\sigma = \frac{2}{\pi^{2}} \approx 0,20$

$\square$

**Remarque.** Le signe est cohérent : pour $\epsilon > 0$, le rayon est maximal en $z = +\lambda/4$ et minimal en
$z = -\lambda/4$, donc la matière est concentrée du côté $z > 0$ et le centre d'inertie est bien décalé vers les
$z$ positifs. Le déplacement est du premier ordre en $\epsilon$, ce qui rend le modèle dynamique de la question
20 possible.

**Commentaire du correcteur.** Question de calcul « propre », qui récompense la méthode plus
que l'astuce. Pièges. **(i)** Choisir le bon intervalle : $[-\lambda/4,\lambda/4]$ et non $[-\lambda/2,\lambda/2]$ (sur une période
entière, $z_{G}$ serait nul par symétrie, et il n'y aurait aucune dynamique!). C'est tout le sens du choix
de l'énoncé. **(ii)** Développer le quotient : il ne faut garder que l'ordre 0 au dénominateur, sinon on
produit inutilement des termes d'ordre 2. **(iii)** Utiliser la parité pour éliminer trois intégrales sur
quatre : c'est ce qui rend le calcul faisable en cinq minutes. **(iv)** La valeur $k\lambda/4 = \pi/2$ : c'est elle
qui fait « tomber » le résultat, il faut la remarquer. Point de vigilance de rédaction : écrire « $\sigma$ est
un facteur purement numérique », comme le demande l'énoncé, en donnant à la fois sa forme exacte
$2/\pi^{2}$ et sa valeur décimale.

**Question 20**

**Stratégie.** C'est la question de synthèse de l'épreuve : elle assemble la question 17 (écart de pression), la question 19 ( $z_{G}$ en fonction de $\epsilon$) et la question 18 ( $\tau_{h}$). On applique la relation fondamentale
de la dynamique à la tranche $[-\lambda/4,+\lambda/4]$, traitée comme un système fermé de masse $m$, soumise à
la différence des forces de pression sur ses deux faces. On obtient une équation différentielle linéaire
du second ordre à coefficients constants dont le signe du coefficient décide de tout.

**Rédaction.** Masse de la tranche. Au premier ordre non nul (ordre 0 suffit, puisqu'elle multiplie
une accélération déjà du premier ordre) :

$m = \mu\int_{-\lambda/4}^{\lambda/4} \pi r dz = \mu\pi \frac{R_{0}\lambda}{2}$ (question 19, dénominateur)$.$
$2 2$

Résultante des forces de pression. La tranche est soumise, sur ses deux faces d'extrémité (sections
droites d'aire $\pi R_{0}^{2}$ à l'ordre 0), à l'action du fluide voisin :
— en $z = -\lambda/4$, le fluide en amont pousse vers les $z$ croissants : $+\Delta P(-\lambda/4)\pi R_{0}^{2} e_{z}$ ;
$2 \widehat$
— en $z = +\lambda/4$, le fluide en aval pousse vers les $z$ décroissants : $-\Delta P(+\lambda/4)\pi R_{0} e_{z}$.
$\widehat$
(On raisonne en surpressions : la contribution de l'atmosphère sur la surface latérale a une résultante
nulle et la pesanteur n'intervient pas dans cette partie.) Avec $\Delta P(z) = \frac{\alpha}{R_{0}} +4\gamma\alpha\epsilon sin(kz)$ (question

17) et $k(\pm\lambda/4) = \pm\pi/2$ :

$F_{z} = \pi R_{0}^{2}\Bigl[\Delta P(-\lambda/4) - \Delta P(+\lambda/4)\Bigr] = \pi R_{0}^{2}\Bigl[\bigl(\frac{\alpha}{R0} - 4\gamma\alpha\epsilon\bigr) - \bigl(\frac{\alpha}{R0} + 4\gamma\alpha\epsilon\bigr)\Bigr] = -8\pi R_{0}^{2}\alpha\gamma\epsilon.$

Le terme uniforme $\alpha/R_{0}$ se simplifie : seule la modulation de pression met le fluide en mouvement.
Relation fondamentale de la dynamique. En traitant la tranche comme un système fermé de
masse $m$ constante, dans le référentiel du laboratoire supposé galiléen, et en projetant sur $e_{z}$ :
$\widehat$
$mz\ddot_{G} = F_{z}.$

Or $z_{G} = \sigma\lambda\epsilon(t)/R_{0}$ (question 19), avec $\sigma$, $\lambda$ et $R_{0}$ constants, donc $z\ddot_{G} = \frac{\sigma\lambda}{R_{0}} \epsilon\ddot$. Il vient

$2 2$
$\mu\pi\frac{R_{0}\lambda}{2} \cdot \frac{\sigma\lambda}{R_{0}} \epsilon\ddot= -8\pi R_{0}\alpha\gamma \epsilon =\Rightarrow \epsilon\ddot= -\frac{16\alpha\gamma R_{0}}{\mu\sigma \lambda^{2}} \epsilon.$

Mise en forme avec $\xi = kR_{0}$ et $\tau_{h}$. On a $\gamma = \frac{1}{4} \bigl(k^{2} - \frac{1}{R^{2}}_{0}\bigr) = \frac{\xi^{2} - 1}{4R^{2}}_{0}$ et $\lambda^{2} = \frac{4\pi^{2}}{k^{2}} = \frac{4\pi R_{0}}{\xi^{2}}^{2 2}$. En

reportant :
$\epsilon\ddot= -\frac{16\alpha R_{0}}{\mu\sigma} \cdot \frac{\xi^{2} - 1}{4R^{2}} \cdot \frac{\xi^{2}}{4\pi^{2}R^{2}} \epsilon = -\frac{\alpha}{\mu R^{3}} \cdot \frac{\xi^{2}\bigl(\xi^{2} - 1\bigr)}{\pi^{2}\sigma} \epsilon.$

$0 0 0$
Avec $\tau_{h}^{2} = \mu R_{0}^{3}/\alpha$ (question 18) :

$\epsilon\ddot+ \frac{\xi^{2}\bigl(\xi^{2} - 1\bigr)}{\pi^{2}\sigma \tau^{2}} \epsilon = 0, \xi = kR_{0}$

$h$

Discussion selon $k$. Posons $\Omega = \frac{\xi^{2}(\xi^{2} - 1)}{\pi^{2}\sigma\tau^{2}}$ ; comme $\sigma > 0$, le signe de $\Omega$ est celui de $\xi^{2} - 1$.

$h$
— **Si** $\xi > 1$, c'est-à-dire $kR_{0} > 1\surd$, it $\lambda < 2\pi R_{0}$ : $\Omega > 0$, l'équation est celle d'un oscillateur
$\frac{so}{\Omega}$
harmonique de pulsation $\omega =$ . Les solutions $\epsilon(t) = \epsilon_{0} cos(\omega t + \varphi)$ restent **bornées** : la
perturbation oscille sans croître, le jet est **stable**.

— **Si** $\xi < 1$, c'est-à-dire $\lambda > 2\pi R_{0}$ : $\Omega < 0$, l'équation caractéristique $X^{2} = -\Omega > 0$ a deux racines
réelles opposées $\pm1/\tau_{k}$ et
$\epsilon(t) = Ae^{+t/\tau_{k}} + B e^{-t/\tau_{k}}.$

Sauf condition initiale exceptionnelle ( $A = 0$, non générique), le terme croissant l'emporte et $\epsilon$
**diverge** comme $exp(+t/\tau_{k})$ : le jet est **instable**.

— **Si** $\xi = 1$ : $\epsilon\ddot= 0$, cas marginal.

On retrouve donc exactement le critère de la question 16 : **stabilité si et seulement si** $\lambda < \lambda_{\ell} =$
$2\pi R_{0}$. $\checkmark$
Temps caractéristique. Dans le cas instable ( $\xi < 1$), $\frac{1}{\tau^{2}} = -\Omega = \frac{\xi^{2}(1 - \xi^{2})}{\pi^{2}\sigma\tau^{2}}$, d'où

$k h$
$\sqrt{\sigma}$
$\tau k = \frac{\pi}{\xi\surd}_{\frac{\tau_{h}}{1 - \xi^{2}}}$

Minimisation. Minimiser $\tau_{k}$ revient à maximiser $g(\xi) = \xi^{2}(1-\xi^{2})$ sur $]0,1[$. Posons $u = \xi^{2} \in]0,1[$ :
$g = u(1 - u)$ est un trinôme du second degré de coefficient dominant négatif, maximal en $u = \frac{1}{2}$, où
il vaut $\frac{1}{4}$. Le maximum est donc atteint (et unique) pour

$1 \sqrt{1 - \xi^{2}}$
$\xi_{c} = \sqrt{2}, \xi_{c} c = \frac{1}{2}.$

Il vient
$\sqrt{2}\surd$
$\sqrt{2}$
$\tau_{min} = 2\pi \sigma \tau_{h}$ et, avec $\sigma = \frac{2}{\pi^{2}} : \tau_{min} = 2\pi \cdot \tau_{h} = 2 \tau_{h} \approx 2,8\tau_{h}.$
$\pi$
$\sqrt{2}$
La longueur d'onde associée s'obtient par $k_{c} = \xi_{c}/R_{0} = 1/(R_{0} )$ :

$\sqrt{2}$
$\lambda_{c} = \frac{2\pi}{k_{c}} = 2 \pi R_{0} \approx 8,9R_{0}$

$\square$

**Remarque.** Le calcul « exact » de Rayleigh (1878), qui résout les équations de la mécanique des
fluides — hors programme de PSI — donne $\lambda_{c} \approx 9,02R_{0}$. Le modèle très simplifié proposé par
l'énoncé retrouve donc la valeur à moins de $2 \%$ près, ce qui est remarquable pour un raisonnement
de deux pages.

$2$
$\xi$
$-$
$1$
$\surd$
$\xi 0.6$ instable $\sqrt{2,} \sqrt{\sigma}$
$= \xi c = 1/ \tau min = 2\pi \tau h$
$\tau^{k}$
$/_{h}$
$\tau 0.4$
$\sigma$
$\surd$
$\pi$
ecn $0.2$
ass
i
orc stable
e $0$
d $0 0.2 0.4 0.6 0.8 1 1.2$
x
u $\xi = kR_{0}$
at

**Figure 10** – Taux de croissance de la perturbation en fonction de $\xi = kR_{0}$. Il s'annule en $\xi = 0$
(perturbation infiniment longue, $\surd$ d nc infiniment lente) et en $\xi = 1$ (seuil de stabilité), et passe par
$\frac{o}{2}$
un maximum marqué en $\xi_{c} = 1/$ : c'est le mode qui l'emporte et qui fixe la taille des gouttes.

**Commentaire du correcteur.** La question longue de l'épreuve, et celle qui, à notre avis, départagera les meilleures copies. Elle vaut d'être commencée même sans être achevée : établir l'équation
différentielle, c'est déjà l'essentiel. Pièges principaux. **(i)** Se tromper de sens sur les forces de pression : c'est la face amont qui pousse vers les $z$ croissants; une inversion donne un jet stable pour
$\lambda > 2\pi R_{0}$, contradiction flagrante avec la question 16 — le candidat dispose donc d'un contrôle
gratuit. **(ii)** Oublier que le terme uniforme $\alpha/R_{0}$ se simplifie et le traîner dans les calculs. **(iii)**
Utiliser $z\ddot_{G}$ au lieu de $\epsilon\ddot$ dans la suite : il faut passer par $z_{G} = \sigma\lambda\epsilon/R_{0}$ pour obtenir une équation sur
$\epsilon$, comme le demande l'énoncé. **(iv)** Dans la discussion, ne pas mentionner la solution décroissante
$e^{-t/\tau_{k}}$ : elle existe, elle est simplement dominée. **(v)** Pour la minimisation, dériver $\tau_{k}$ par rapport à
$\xi$ est possible mais laborieux : le changement de variable $u = \xi^{2}$ ramène à un trinôme et fait gagner
cinq minutes. Point de vigilance de rédaction : dans une question aussi longue, encadrer chacun
des résultats intermédiaires demandés (équation différentielle, discussion, $\tau_{k}$, $\tau_{min}$ et $\lambda_{c}$) est ce qui
permet à un lecteur de retrouver chaque réponse sans relire le calcul entier.

**Question 21**

**Stratégie.** Le premier point est un raisonnement sur la compétition entre modes : tous les modes
instables croissent exponentiellement, mais avec des taux différents, et une exponentielle plus rapide
écrase toutes les autres. Le deuxième point est une simple conservation du volume. Le troisième est
un calcul numérique de surfaces, à conclure physiquement.

**Rédaction.** Pourquoi $\lambda_{c}$ ? La perturbation réelle du jet n'est pas monochromatique : c'est le
bruit ambiant (vibrations de la buse, fluctuations de pression, agitation thermique). L'analyse de
Fourier permet de la décomposer en une superposition de perturbations sinusoïdales de toutes les
longueurs d'onde, chacune évoluant indépendamment puisque le modèle est linéaire en $\epsilon$. Toutes les
composantes telles que $\lambda > 2\pi R_{0}$ croissent comme $exp(t/\tau_{k})$, mais avec des temps $\tau_{k}$ différents. Au
bout d'un temps $t$, l'amplitude de la composante $\lambda$ est multipliée par $exp(t/\tau_{k}(\lambda))$; le rapport entre
le mode le plus rapide et un mode de temps $\tau_{k} > \tau_{min}$ vaut

$exp\bigl[t\bigl(\frac{1}{\tau_{min}} - \frac{1}{\tau_{k}}\bigr)\bigr] -_{t}-_{\rightarrow}-_{\infty}\rightarrow +\infty.$

La croissance étant exponentielle, cette domination est extrêmement rapide : après quelques $\tau_{min}$, le
profil du jet est essentiellement celui du mode $\lambda_{c}$, quelles que soient les amplitudes initiales (pourvu
qu'elles soient du même ordre). Le jet se pince donc là où ce mode a ses cols, c'est-à-dire tous les
$\lambda_{c}$ : il est raisonnable de supposer qu'il **se coupe en fractions de longueur** $\lambda_{c}$.
Rayon des gouttes. Chaque tronçon de jet de longueur $\lambda_{c}$ donne une goutte. Le fluide étant
incompressible, le volume se conserve :
$3 2 3 2 2 \sqrt{2} 3 3$
$\frac{4}{3}\pi R_{g} = \pi R_{0}\lambda_{c} =\Rightarrow R_{g} = \frac{3}{4}R_{0}\lambda_{c} = \frac{3}{4} R_{0} \cdot 2 \pi R_{0} = \surd_{\frac{\pi}{2}} R_{0}.$

Soit
$R_{g} = \bigl(\surd3_{\frac{\pi}{2}}\bigr)^{1/3} R_{0} \approx (6,66)^{1/3}R_{0} \approx 1,9R_{0}$

La goutte est donc environ deux fois plus large que le jet dont elle est issue — ce que confirme
l'observation d'un robinet qui goutte.
Comparaison des surfaces sur une longueur $\lambda_{c}$.
$\sqrt{2} \sqrt{2} 2 2 2$
avant (cylindre, surface latérale) $S_{cyl} = 2\pi R_{0}\lambda_{c} = 2\pi R_{0} \cdot 2 \pi R_{0} = 4 \pi R_{0} \approx 55,8R_{0},$

après (une sphère) $S_{sph} = 4\pi R_{g}^{2} = 4\pi \bigl(\surd3_{\frac{\pi}{2}}\bigr)^{2/3} R_{0}^{2} \approx 4\pi \times 3,54R_{0}^{2} \approx 44,5R_{0}^{2}.$

D'où
$\frac{S_{sph}}{S_{cyl}} \approx 0,80$

Commentaire physique. La fragmentation fait **diminuer la surface de l'interface eau/air**
**d'environ** $20 \%$, donc l'énergie de surface $E_{p} = \alpha S$ d'autant : $\Delta E_{p} \approx -11\alpha R_{0}^{2}$ par goutte. Le
processus est donc bien énergétiquement favorable, et se produit spontanément : c'est la confirmation
globale du mécanisme entrevu localement à la question 16, où seul le début de la déformation avait
été examiné (au second ordre en $\epsilon$). L'énergie libérée n'est pas perdue : elle est convertie en énergie
cinétique d'oscillation des gouttes, puis dissipée par viscosité — les gouttes qui viennent de se former
oscillent effectivement autour de leur forme sphérique avant de s'arrondir.
Réserve sur le modèle. La comparaison ci-dessus dépasse le cadre linéaire dans lequel tous les
résultats ont été établis ( $\epsilon \ll R_{0}$) : elle compare un état initial et un état final séparés par une
déformation d'amplitude finie. Elle n'a donc valeur que d'argument de plausibilité énergétique, non
de démonstration. On remarquera par ailleurs que la sphère est la forme qui minimise la surface à
volume donné : l'état final est bien optimal. $\square$

$2 S_{sph} \approx 44,5R_{0}^{2}$
$S_{cyl} \approx 55,8R_{0}$

$\tau_{min}$
$2R_{0} R_{g} \approx 1,9R_{0}$

$\sqrt{2}$
$\lambda_{c} = 2 \pi R_{0}$
$-20 \%$ de surface

**Figure 11** – Bilan de la fragmentation : un tronçon de jet de longueur $\lambda_{c}$ se transforme en une
goutte sphérique de rayon $R_{g} \approx 1,9R_{0}$, en réduisant d'environ $20 \%$ l'aire de l'interface eau/air.

**Commentaire du correcteur.** Question accessible même sans avoir traité la question 20, puisque
$\lambda_{c}$ y est donné comme résultat à réutiliser : il ne faut pas l'abandonner. Pièges. **(i)** Sur la première
sous-question, se contenter de « c'est le mode le plus instable » sans expliquer pourquoi une exponentielle plus rapide domine : c'est le cœur de la réponse attendue. (ii) Sur le rayon des gouttes, oublier
le facteur $4/3$ du volume de la sphère, ou comparer des rayons au lieu de conserver des volumes.
**(iii)** Sur la comparaison des surfaces, se contenter d'une phrase qualitative : l'énoncé demande de
comparer, donc de produire un nombre. Sans calculatrice, $R_{g}^{3} = 6,66R_{0}^{3}$ donne $R_{g} \approx 1,9R_{0}$ (car
$1,9^{3} = 6,86$), et $4\pi \times 3,6 \approx 45$ : c'est largement suffisant. **(iv)** Signaler que la comparaison sort du
cadre linéaire est un signe de maturité qui ne peut que servir.

**Question 22**

**Stratégie.** Deux applications numériques indépendantes. La distance de brisure est la distance
parcourue par le jet pendant le temps de brisure $10\tau_{h}$, la vitesse étant supposée constante. La
fréquence des chocs est la fréquence de production des gouttes : une goutte par longueur $\lambda_{c}$ de jet
qui défile à la vitesse $v$.

**Rédaction.** Données. Le jet a un diamètre de $4 mm$, donc $R_{0} = 2 \times 10^{-3} m$; $v = 1 m \cdot s^{-1}$,
$\alpha = 7,2 \times 10^{-2} N \cdot m^{-1}$, $\mu = 10^{3} kg \cdot m^{-3}$.

Temps capillaire. D'après la question 18 :

$\sqrt{3} \sqrt{3}$
$\surd$
$\tau_{h} = \frac{\mu R_{0}}{\alpha} = \frac{10^{3} \times \bigl(2 \times 10^{-3}\bigr)}{7,2 \times 10^{-2}} = \frac{8 \times 10^{-6}}{7,2 \times 10^{-2}}$

$\sqrt{1,11 \times 10^{-4}} -_{2}$
$= \approx 1,1 \times 10 s.$

Distance de brisure. L'énoncé impose de prendre $10\tau_{h}$ comme temps caractéristique de brisure,
et précise que l'on néglige l'accélération du jet sur la hauteur d'observation : la vitesse reste $v =$
$1 m \cdot s^{-1}$. Une particule de fluide sortie de l'orifice à $t = 0$ se trouve à la distance $\ell = v t$; la brisure
survient donc à
$\ell = v \times 10\tau_{h} = 1 \times 10 \times 1,054 \times 10^{-2} \approx 0,11 m.$

Soit
$\ell \approx 1 \times 10^{-1} m$ (une dizaine de centimètres)

Cet ordre de grandeur est cohérent avec la photographie de la figure 7 et avec l'expérience quotidienne
d'un filet d'eau au robinet, qui devient trouble à une dizaine de centimètres de la sortie.
Fréquence des chocs. Chaque longueur $\lambda_{c}$ de jet donne naissance à une goutte (question 21), et le
jet défile à la vitesse $v$ : il se forme donc un $\surd$ e outte tous les $T = \lambda_{c}/v$, et toutes les gouttes frappent
$\frac{g}{2} -_{3} -_{2}$
l'évier à cette même cadence. Avec $\lambda_{c} = 2 \pi R_{0} = 8,89 \times 2 \times 10 = 1,78 \times 10 m$ :

$f = \frac{v}{\lambda_{c}} = \frac{1}{1,78 \times 10^{-2}} \approx 56 Hz.$

Soit
$f \approx 6 \times 10^{1} Hz$

Vérification physique. Une fréquence de quelques dizaines de hertz tombe bien dans le domaine
audible (le grave), ce qui est cohérent avec l'énoncé : « les chocs des gouttes dans l'évier correspondent
à une fréquence sonore ». On vérifie aussi le débit : $Q = v\pi R_{0}^{2} = 1\times\pi\times4\times10^{-6} \approx 1,3\times10^{-5} m^{3} \cdot s^{-1}$,
soit environ $0,8 L \cdot min^{-1}$ — un filet d'eau de robinet, en effet. $\square$

**Commentaire du correcteur.** Dernière question de l'épreuve, souvent sacrifiée faute de temps
alors qu'elle ne coûte que quelques minutes et ne dépend que de $\tau_{h}$ (question 18) et de $\lambda_{c}$ (question
20), tous deux réutilisables comme données. Pièges. **(i)** Confondre diamètre et rayon : le sujet donne
un diamètre de $4 mm$, donc $R_{0} = 2 mm$, et $\tau_{h}$ dépend de $R_{0}^{3}$ : l'erreur change le résultat d'un facteur
$2^{3/2} \approx 2,8$. **(ii)** Oublier le facteur $10$ imposé par l'énoncé pour le temps de brisure. **(iii)** Calculer la
fréquence à partir de $\tau_{min}$ (ce serait la fréquence de croissance du mode, pas celle de production des
gouttes) plutôt qu'à partir de $\lambda_{c}/v$. **(iv)** Ne pas commenter : les deux résultats sont directement
confrontables à l'expérience décrite (photographie, son audible), et c'est exactement ce que la partie
IV.B, intitulée « Expérience », attend d'un candidat. Terminer une copie de trois heures par une
confrontation modèle/expérience réussie est la meilleure des conclusions.

**Fin de la copie**
