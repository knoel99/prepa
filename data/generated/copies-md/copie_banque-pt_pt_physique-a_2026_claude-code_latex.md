# Corrigé — Épreuve de Physique A

Banque PT, concours d'admission 2026 — filière PT

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire du correcteur » s'appuie uniquement sur le programme officiel de PTSI/PT et sur les pièges
intrinsèques de la question, jamais sur une statistique ou une remarque de jury.

**Thème et fil directeur.** Le sujet modélise, de bout en bout, un système automatique d'irrigation
maraîchère. Il est bâti sur trois parties totalement indépendantes qui balaient trois blocs entiers du
programme de la filière. La partie I, « arroser juste quand il faut », commence par une décantation
fractionnée : un grain sphérique tombant dans l'eau sous poids, poussée d'Archimède et frottement de
Stokes conduit à l'équation différentielle du premier ordre la plus classique de la mécanique du point,
dont on tire une vitesse limite, un temps caractéristique, puis un temps de sédimentation qu'on lit
graphiquement sur une courbe log-log; elle se poursuit par un capteur d'humidité conductimétrique
(électrostatique dans un condensateur plan, équation de Poisson, loi d'Ohm locale, résistance d'un
barreau) puis par toute l'électronique de conditionnement (diviseur de tension, suiveur, comparateur
à hystérésis à ALI, diode idéale) jusqu'à la commande d'une électrovanne. La partie II, « arroser
juste où il faut », est un Poiseuille cylindrique traité à la main par bilan de quantité de mouvement sur un système fermé : nombre de Reynolds, profil parabolique, débit, densité de pores. La
partie III dimensionne le pompage : vitesse débitante, impossibilité physique du montage à pompe
émergée (limite de Torricelli), puissance de la pompe par bilan énergétique, rendements, puis un
vase d'expansion où un gaz parfait en évolution isotherme sert de tampon et fixe la durée des cycles
marche/arrêt. Le fil directeur est donc la chaîne complète mesure $\rightarrow$ conditionnement $\rightarrow$ actionneur
$\rightarrow$ distribution $\rightarrow$ stockage, chaque maillon étant traité avec un outil différent du programme.

**Carte stratégique.** En l'absence de rapport de jury, l'ordre conseillé se déduit de la structure même
de l'épreuve :
— Les trois parties sont indépendantes : commencer par celle où l'on est le plus solide. La partie III
(questions 41 à 50) est de loin la plus rentable — dix questions courtes, un seul bilan énergétique,
deux applications numériques immédiates — et devrait être traitée tôt, même si elle est en fin
d'énoncé.
— À l'intérieur de la partie I, les trois sous-parties sont enchaînées mais faiblement couplées : les
questions 1 à 5 (mécanique) ne servent pas aux questions 11 à 20 (électrostatique), qui ne servent
aux questions 21 à 31 (électronique) que par les deux valeurs $R_{min} = 5\Omega$ et $R_{max} = 15\Omega$, fournies
par l'énoncé. On peut donc attaquer l'électronique sans avoir fait le reste.
— Les questions les plus coûteuses sont la **6** (lecture graphique à rédiger sur l'annexe, avec explicitation de toutes les étapes), la 24 (comparateur à hystérésis : c'est la question charnière de la
partie, tout le bloc 3 en découle) et la **34**– **38** (bilan de quantité de mouvement sur un système
fermé, à rédiger proprement). Elles méritent d'être préparées au brouillon.
— Les questions **25**, **29** et **31** sont des tracés : trois graphes soignés, avec les valeurs de basculement
portées sur les axes, rapportent beaucoup pour un temps de rédaction faible — à condition d'avoir
traité la 24 et la 27.
— L'annexe (reproduction de la figure 3) est à rendre obligatoirement, même vierge : ne pas l'oublier
dans la copie.

## Partie I — Arroser juste quand il faut

**1. Connaître son sol par décantation fractionnée**

**Mise en place commune aux questions 1 à 5.** On étudie une particule minérale sphérique de
rayon $r$, de masse volumique $\rho_{0} > \rho_{e}$, donc de volume $\mathcal{V} = \frac{4}{3}\pi r^{3}$ et de masse $m = \rho_{0}\mathcal{V}$, dans le
référentiel du bocal supposé galiléen. L'axe $(Oz)$ est vertical descendant : $\vec{e}_{z}$ pointe vers le fond. Le
mouvement est rectiligne selon $(Oz)$, de vitesse $\vec{v} = v_{z} \vec{e}_{z}$.

$m_{at.} o_{rganique} O$, $z = 0$

$\vec{\Pi}\vec{F} = -6\pi\eta r\vec{v}$
eau claire

argiles $\vec{e}^{z} m\vec{g}$

limons particule, rayon $r$

sables $z = p$

**Figure 1** – Stratification observée après 72h (à gauche) et bilan des forces sur une particule en
cours de décantation (à droite). L'axe $(Oz)$ est descendant.

**Question 1**

**Stratégie.** Recenser les trois actions mécaniques : le poids, la poussée d'Archimède (énoncée
dans le sujet, donc à traduire vectoriellement) et la force de frottement fluide fournie par l'énoncé.
Attention à l'orientation descendante de $\vec{e}_{z}$.
**Rédaction.** Les trois forces s'exerçant sur la particule sont :
— le poids $\vec{P} = m\vec{g} = \frac{4}{3}\pi r^{3}\rho_{0} g\vec{e}_{z}$ (dirigé vers le bas, donc selon $+\vec{e}_{z}$);
— la poussée d'Archimède $\vec{\Pi}$, opposée au poids du volume d'eau déplacé, de norme $\rho_{e}\mathcal{V}g$ et dirigée
vers le haut : $\vec{\Pi} = -\frac{4}{3}\pi r^{3}\rho_{e} g\vec{e}_{z}$ ;
— la force de fro $\vec{F} = -6\pi\eta r\vec{v} = -6\pi\eta r v \vec{e}$ , opposée à la vitesse.
$\frac{ttement fluide z z}{P\vec = \pi r^{3}\rho g\vec e , \Pi\vec = - \pi r^{3}\rho g\vec e , F\vec = -6\pi\eta rv \vec e}$

$\frac{4}{3} 0 z \frac{4}{3} e z z z$

$\square$

**Commentaire du correcteur.** Trois pièges se cumulent ici. D'abord l'orientation : $(Oz)$ étant
descendant, le poids est en $+\vec{e}_{z}$ et la poussée en $-\vec{e}_{z}$ — l'erreur de signe commise ici se propage
jusqu'à la question 9. Ensuite, le volume : la poussée d'Archimède fait intervenir le volume de fluide
déplacé, égal au volume de la sphère puisqu'elle est totalement immergée; écrire $\rho_{e}V_{bocal}$ n'a pas de
sens. Enfin, on ne demande pas ici de projeter ni de résoudre : une réponse vectorielle claire, avec
un schéma, suffit. On peut ajouter que la force de frottement donnée est la loi de Stokes, valable à
bas nombre de Reynolds — remarque que la partie II reprendra.

**Question 2**

**Stratégie.** Écrire la deuxième loi de Newton projetée sur $\vec{e}_{z}$, mettre l'équation sous forme canonique du premier ordre, puis obtenir la vitesse limite en annulant la dérivée (régime permanent).
**Rédaction.** La particule est un point matériel de masse constante $m = \frac{4}{3}\pi r^{3}\rho_{0}$ ; dans le réfé-

rentiel du bocal supposé galiléen, la deuxième loi de Newton projetée sur $\vec{e}_{z}$ donne

$\frac{4}{3}\pi r^{3}\rho_{0} \frac{dv_{z}}{dt} = \frac{4}{3}\pi r^{3}\rho_{0}g - \frac{4}{3}\pi r^{3}\rho_{e}g - 6\pi\eta r v_{z}.$

En divisant par $\frac{4}{3}\pi r^{3}\rho_{0}$ :

$\bigl( \bigr)$
$\frac{dv_{z}}{dt} + \frac{9\eta}{2\rho_{0}r^{2}} v_{z} = 1 - \frac{\rho_{e}}{\rho_{0}} g$

C'est une équation différentielle linéaire du premier ordre à coefficients constants avec second membre
constant. En régime permanent, $dv_{z}/dt = 0$, d'où la vitesse limite

$2$
$\vec{v}_{\ell} = v_{\ell}\vec{e}_{z}$ avec $v_{\ell} = \frac{2r (\rho_{0} - \rho_{e})g}{9\eta}$

Comme $\rho_{0} > \rho_{e}$ par hypothèse, $v_{\ell} > 0$ : la vitesse limite est dirigée selon $+\vec{e}_{z}$, c'est-à-dire vers le
fond du bocal. La particule sédimente, ce qui est bien le phénomène attendu. $\square$

**Commentaire du correcteur.** La question demande explicitement le signe de $v_{\ell}$ et sa justification : répondre « $v_{\ell} > 0$ » sans invoquer $\rho_{0} > \rho_{e}$ et sans rappeler que $\vec{e}_{z}$ descend ne vaut rien.
Deuxième point de vigilance : le facteur $\rho_{0}$ au dénominateur du temps caractéristique vient de la
masse de la particule, pas d'une masse « effective » $\rho_{0} - \rho_{e}$ — c'est une confusion fréquente, car
$\rho_{0} - \rho_{e}$ apparaît au numérateur du second membre, mais pas dans le coefficient de $v_{z}$. Enfin, la
dépendance en $r^{2}$ de $v_{\ell}$ est le cœur physique de toute la sous-partie : c'est elle qui trie les particules
par taille et produit la stratification.

**Question 3**

**Stratégie.** Identifier $\tau_{c}$ comme l'inverse du coefficient de $v_{z}$ dans l'équation canonique, puis
écrire la solution générale (homogène $+$ particulière) et appliquer la condition initiale.
**Rédaction.** L'équation de la question 2 s'écrit

$2$
$\frac{dv_{z}}{dt} + \frac{v_{z}}{\tau_{c}} = \frac{v_{\ell}}{\tau_{c}}$ avec $\tau_{c} = \frac{2\rho_{0}r}{9\eta}$

On vérifie l'homogénéité : $[\rho_{0}r^{2}/\eta] = (kgm^{-3})(m^{2})/(Pas) = kg m^{-1}/(kg m^{-1}s^{-1}) = s$. On vérifie de
même que $v_{\ell} = \tau_{c} g (1 - \rho_{e}/\rho_{0})$, ce qui est cohérent.
La solution générale est $v_{z}(t) = Ae^{-t/\tau c} + v_{\ell}$ ; la condition initiale $v_{z}(0) = 0$ impose $A = -v_{\ell}$,
d'où
$\Bigl( -_{t/\tau c}\Bigr)$
$v_{z}(t) = v_{\ell} 1 - e$

$\square$

**Commentaire du correcteur.** La question impose la forme de $\tau_{c}$ (« en fonction de $\rho_{0}$, $r$ et $\eta$
») : c'est un indice fort qu'aucun $\rho_{e}$ ne doit y figurer. Un contrôle rapide sur les données de l'énoncé
confirme l'expression : pour les limons ( $r = 20 \mu$ m), $\tau_{c} = 2\rho_{0}r^{2}/(9\eta) = 2\rho_{0}(2 \cdot 10^{-5})^{2}/(9 \cdot 10^{-3}) \approx$
$8,9\cdot10^{-8}\rho_{0}$, qui vaut bien $9\cdot10^{-5}$ s pour $\rho_{0} \approx 1,0\cdot10^{3}$ kg $\cdot m^{-3}$ ; le même $\rho_{0}$ redonne $2\cdot10^{-7}$ s pour les
argiles et $0,9$ s pour les sables. Ce contrôle de cohérence, qui ne coûte que deux lignes, est exactement
le genre de vérification qui distingue une copie sûre d'elle d'une copie qui récite. Il montre au passage
que $\tau_{c} \propto r^{2}$ : les sables mettent $10^{7}$ fois plus de temps que les argiles à atteindre leur vitesse limite.

**Question 4**

**Stratégie.** Primitiver $v_{z}(t)$ avec $z(0) = 0$.

**Rédaction.** Par définition $v_{z} = dz/dt$, donc

$z(t) = \int_{0}^{t} v_{\ell} 1 - e du = v_{\ell} u + \tau_{c}e 0 = v_{\ell} t + \tau_{c}e - \tau_{c} ,$
$\Bigl( -_{u/\tau c}\Bigr) \Bigl[ -_{u/\tau c}\Bigr]^{t} \Bigl[ -_{t/\tau c} \Bigr]$

soit
$\Bigl[ \Bigl( -_{t/\tau c} \Bigr)\Bigr] \Bigl[ \Bigl( -_{t/\tau c}\Bigr)\Bigr]$
$z(t) = v_{\ell} t + \tau_{c} e - 1 = v_{\ell} t - \tau_{c} 1 - e$

On vérifie les deux comportements limites : pour $t \ll \tau_{c}$, un développement à l'ordre 2 donne
$z \simeq v_{\ell}t^{2}/(2\tau_{c}) = \frac{1}{2}g(1 - \rho_{e}/\rho_{0})t^{2}$, c'est-à-dire la chute « libre » corrigée de la poussée, le frottement
n'ayant pas encore eu le temps d'agir; pour $t \gg \tau_{c}$, $z \simeq v_{\ell}(t - \tau_{c})$, mouvement uniforme à la vitesse
limite avec un retard $\tau_{c}$ dû à la phase transitoire. $\square$

**Commentaire du correcteur.** L'erreur classique est d'oublier la constante d'intégration $-v_{\ell}\tau_{c}$,
qui est justement le terme qui rendra l'équation de la question 5 non triviale. Les deux vérifications
asymptotiques ci-dessus valent des points : elles montrent qu'on maîtrise le sens physique des deux
régimes, et elles préparent directement la question 7.

**Question 5**

**Stratégie.** Traduire la définition de $\tau_{s}$ : $z(\tau_{s}) = p$.
**Rédaction.** Par définition, $\tau_{s}$ est la date à laquelle une particule partie de $z = 0$ sans vitesse
atteint le fond, en $z = p$. En reportant $t = \tau_{s}$ dans le résultat de la question 4 :

$\Bigl[ \Bigl( -_{\tau s/\tau c} \Bigr)\Bigr]$
$v_{\ell} \tau_{s} + \tau_{c} e - 1 = p$

C'est bien l'équation annoncée. En posant $x = \tau_{s}/\tau_{c}$ et en divisant par $v_{\ell}\tau_{c}$, elle prend la forme
adimensionnée
$f(x) = \frac{p}{v_{\ell}\tau_{c}}, f(x) = x - 1 + e^{-x},$

qui est exactement la fonction tabulée en figure 3. C'est une équation transcendante en $\tau_{s}$ : elle n'a
pas de solution analytique élémentaire, d'où la résolution graphique demandée ensuite. $\square$

**Commentaire du correcteur.** La question est courte mais il faut faire le pas d'adimensionnement : c'est lui qui explique pourquoi l'énoncé fournit la courbe de $f$ et le tableau de $p/(v_{\ell}\tau_{c})$. Une
copie qui se contente d'écrire $z(\tau_{s}) = p$ sans faire apparaître $f$ et la variable $x = \tau_{s}/\tau_{c}$ se condamne
à patauger à la question 6. Signaler que l'équation est transcendante (et donc que la résolution
graphique n'est pas un pis-aller mais la seule voie raisonnable) est apprécié.

**Question 6**

**Stratégie.** Calculer l'ordonnée $p/(v_{\ell}\tau_{c})$ pour les sables, la reporter sur l'axe vertical de la figure
3, lire l'abscisse $x$ correspondante sur la courbe, puis revenir à $\tau_{s} = x\tau_{c}$. Toutes ces étapes doivent
être tracées sur l'annexe.
**Rédaction.** Pour les sables ( $r = 2$ mm), le tableau donne $p/(v_{\ell}\tau_{c}) = 5 \cdot 10^{-2}$ et $\tau_{c} = 0,9$ s. On
cherche donc $x$ tel que $f(x) = 5 \cdot 10^{-2}$. La démarche, à reporter sur la reproduction de la figure 3
fournie en annexe, est la suivante :
1. repérer sur l'axe des ordonnées la valeur $5\cdot10^{-2}$, située entre les décades $10^{-2}$ et $10^{-1}$ (au niveau
de la cinquième graduation logarithmique);
2. tracer la droite horizontale d'ordonnée $5 \cdot 10^{-2}$ jusqu'à son intersection avec la courbe;
3. depuis ce point d'intersection, tracer la droite verticale et lire son abscisse sur l'axe des $x$ : on
trouve $x \approx 3 \cdot 10^{-1}$, plus précisément $x \approx 0,33$;
4. conclure par $\tau_{s} = x\tau_{c}$.

$\tau_{s}^{(sables)} = x\tau_{c} \approx 0,33 \times 0,9 s =\Rightarrow \tau_{s}^{(sables)} \approx 0,3 s$

$\square$

$10^{4}$
$3 f(x)$
$10 2$
**asymptote** $x /2$ **(** $x \ll 1$**)**
$)x 10^{2}$ **asymptote** $x$ **(** $x \gg 1$**)**
$-(p 10^{1}$
$xe 0$
$+ 10$
$1$
$-x 10^{-1} p/(v_{\ell}\tau_{c}) = 5 \cdot 10^{-2}$

$=) 10^{-2}$
$x( -_{3}$
$f 10$

$10^{-4}$
$-_{5} x \approx 0,33$
$10 -_{2} -_{1} 0 1 2 3 4$
$10 10 10 10 10 10 10$
$x$

**Figure 2** – Lecture graphique demandée à la question 6 (reproduction de la figure 3 complétée).
Les deux asymptotes tracées en gris justifient les questions 7 et 8.

**Commentaire du correcteur.** Trois exigences explicites dans l'énoncé : compléter l'annexe
(une copie qui trace le graphe sur sa feuille perd le bénéfice de la question, et l'annexe doit être
rendue même vide), expliciter toutes les étapes, et rester cohérent avec les unités. Le piège de fond
est ailleurs : ici $\tau_{s} \approx 0,3$ s est inférieur à $\tau_{c} = 0,9$ s, autrement dit le grain de sable touche le fond
avant d'avoir atteint sa vitesse limite. On ne peut donc surtout pas écrire $\tau_{s} = p/v_{\ell}$ pour les sables :
c'est précisément la raison pour laquelle l'énoncé fait passer par $f$. Une lecture graphique honnête
s'accompagne d'une incertitude : sur une échelle log-log, lire $x$ à $\pm10\%$ est déjà bon, ce qui donne
$\tau_{s} =\surd$ . Vérification de cohérence appréciée : dans la limite $x \ll 1$, $f(x) \simeq x^{2}/2$, d'où
$\frac{0,30 \pm 0,03s}{2 \times 5 \cdot 10^{-2}}$
$x \simeq = 0,32$ — la lecture graphique est confirmée par le calcul.

**Question 7**

**Stratégie.** Faire tendre $x$ vers l'infini dans $f$, puis confronter la pente obtenue au tracé log-log.
**Rédaction.** Pour $x \gg 1$, $e^{-x} \rightarrow 0$ (et même $e^{-x} \ll x - 1$ dès $x \gtrsim 3$), donc

$f(x)_{x}\simeq_{\gg1} x - 1 \simeq x$

En échelle log-log, cette approximation se traduit par $log f \simeq log x$ : une droite de pente $1$ passant par
l'origine du repère logarithmique. C'est exactement ce qu'on observe sur la figure 3 pour $x \gtrsim 10$ : la
courbe y est rectiligne et l'on lit $f(10) \approx 10$, $f(10^{2}) \approx 10^{2}$, $f(10^{4}) \approx 10^{4}$, soit une décade d'ordonnée
par décade d'abscisse. L'approximation est donc pleinement confirmée par le graphe. $\square$

**Commentaire du correcteur.** Deux niveaux de réponse. Le minimum : « $e^{-x}$ est négligeable
». Le niveau attendu : traduire l'approximation dans le langage du graphe (pente 1 en log-log) et
pointer la zone du graphe où elle est valable. On peut aller plus loin en notant que la même figure
montre, du côté $x \ll 1$, une droite de pente $2$ : c'est la signature de $f(x) \simeq x^{2}/2$, obtenue par
développement limité à l'ordre 2 ( $e^{-x} = 1 - x + x^{2}/2 + o(x^{2})$). Cette seconde asymptote n'est pas
demandée, mais c'est elle qui a servi à contrôler la question 6; la mentionner montre qu'on lit un
graphe log-log, compétence explicitement au programme.

**Question 8**

**Stratégie.** Utiliser l'approximation $f(x) \simeq x$ pour inverser directement l'équation $f(\tau_{s}/\tau_{c}) =$
$p/(v_{\ell}\tau_{c})$, puisque pour les limons et les argiles le membre de droite est très grand devant 1.
**Rédaction.** Pour les limons et les argiles, le tableau donne respectivement $p/(v_{\ell}\tau_{c}) = 5 \cdot 10^{6}$ et
$8 \cdot 10^{11}$, tous deux $\gg 1$ : la solution $x$ est donc dans le domaine $x \gg 1$ et l'approximation de la
question 7 s'applique. Alors

$\bigl( \bigr)$
$f \frac{\tau_{s}}{\tau_{c}} \simeq \frac{\tau_{s}}{\tau_{c}} = \frac{p}{v_{\ell}\tau_{c}} =\Rightarrow \tau_{s} \simeq \frac{p}{v_{\ell}},$

résultat physiquement limpide : la particule parcourt toute la profondeur $p$ à sa vitesse limite, la
phase transitoire étant négligeable. Numériquement :

$\tau_{s}^{(limons)} = 5 \cdot 10^{6} \times 9 \cdot 10^{-5} s = 4,5 \cdot 10^{2} s, \tau_{s}^{(argiles)} = 8 \cdot 10^{11} \times 2 \cdot 10^{-7} s = 1,6 \cdot 10^{5} s.$

$\tau_{s}^{(limons)} \approx 4,5 \cdot 10^{2} s \approx 7,5 min, \tau_{s}^{(argiles)} \approx 1,6 \cdot 10^{5} s \approx 44 h$

$\square$

**Commentaire du correcteur.** La conversion en minutes et en heures n'est pas cosmétique :
c'est elle qui rend la question 10 immédiate et qui donne du sens aux ordres de grandeur (quelques
minutes pour les limons, presque deux jours pour les argiles, moins d'une seconde pour les sables).
Erreur classique : vouloir relire le graphe pour ces deux valeurs alors que la figure s'arrête à $x = 10^{4}$
— $5 \cdot 10^{6}$ et $8 \cdot 10^{11}$ sont hors du cadre, c'est justement pourquoi la question 7 précède la question
8. Autre point : les résultats numériques doivent être donnés avec une unité (l'énoncé prévient que
« les résultats exprimés sans unité ou avec une unité fausse ne seront pas comptabilisés ») et avec
un nombre de chiffres significatifs cohérent avec les données (un seul chiffre ici, deux au plus).

**Question 9**

**Stratégie.** Les argiles atteignent leur vitesse limite quasi instantanément ( $\tau_{c} = 2 \cdot 10^{-7}$ s) :
(sables) $a$ (sables)
pendant la durée $\tau s$ , elles descendent donc de $\varepsilon \simeq v_{\ell} \tau s$ . On forme ensuite $\varepsilon/p$ en éliminant
$v_{\ell}^{a}$ grâce au tableau.
**Rédaction.** Notons $v_{\ell}^{a}$, $\tau_{c}^{a}$, $\tau_{s}^{a}$ les grandeurs relatives aux argiles, et $\tau_{s}^{s}$ le temps de sédimentation
des sables. Comme $\tau_{s}^{s} \approx 0,3 s \gg \tau_{c}^{a} = 2\cdot10^{-7}$ s, l'argile est en régime de vitesse limite pendant toute
cette durée :
$\varepsilon \simeq v_{\ell}^{a} \tau_{s}^{s}.$

Par ailleurs, pour les argiles, la question 8 a donné $p \simeq v_{\ell}^{a} \tau_{s}^{a}$. En divisant membre à membre, $v_{\ell}^{a}$
disparaît :
$s -6$
$\frac{\varepsilon}{p} \simeq \frac{\tau_{s}}{\tau^{a}}$ soit numériquement $\frac{\varepsilon}{p} \simeq \frac{0,3}{1,6 \cdot 10^{5}} \approx 2 \cdot 10 .$

$s$
$\frac{\varepsilon}{p} \approx 2 \cdot 10^{-6}$

Autrement dit, quand le dernier grain de sable se dépose au fond, les argiles n'ont parcouru que
deux millionièmes de la hauteur du bocal : elles sont encore, à toutes fins pratiques, uniformément
réparties dans la colonne d'eau. La séparation temporelle des espèces est donc extrêmement efficace :
les strates ne se mélangent pas, chaque famille granulométrique se dépose sur la précédente sans la
contaminer. C'est ce qui légitime le « test du bocal » comme méthode de mesure des proportions de
sables, limons et argiles. $\square$

**Commentaire du correcteur.** Le point technique est l'élimination de $v_{\ell}^{a}$, qui n'est pas donné
numériquement : il faut passer par le rapport, ce qui suppose d'avoir compris que $p/(v_{\ell}\tau_{c})$ du

tableau est $\tau_{s}/\tau_{c}$ à la limite $x \gg 1$. La faute la plus coûteuse consisterait à comparer $\varepsilon$ à la hauteur
d'une strate plutôt qu'à $p$, ou à confondre $\tau_{s}^{s}$ (0,3s) avec $\tau_{c}^{s}$ (0,9s). Enfin, la question demande une
conclusion : un résultat numérique sans phrase de conclusion sur l'efficacité de la sédimentation
fractionnée ne répond pas à la question posée.

**Question 10**

**Stratégie.** Comparer 72h au plus grand des temps de sédimentation, celui des argiles.
(argiles) $5$
**Rédaction.** La strate la plus lente à se former est celle des argiles, avec $\tau s \approx 1,6 \cdot 10 s \approx$
$44$ h. Or
$72 h = 2,6 \cdot 10^{5} s > \tau^{(argiles)} \approx 1,6 \cdot 10^{5} s.$
$\frac{s}{72 h \approx 1,6 \tau^{(argiles)}}$

$s$
Attendre 72h garantit donc que toutes les particules, y compris les plus fines, se sont déposées :
la lecture des épaisseurs de strates donne alors les proportions réelles de sables, limons et argiles.
Le protocole prend en outre une marge de sécurité de l'ordre de $60\%$, justifiée par la dispersion
des tailles réelles (les argiles peuvent être plus fines que le micromètre retenu, et $\tau_{s} \propto 1/r^{2}$), par la
variabilité de $\rho_{0}$ et par le fait que l'eau doit redevenir limpide pour que les interfaces soient visibles.
Une durée de trois jours est enfin un choix pratique : c'est un week-end, ce qui rend le protocole
réalisable par un jardinier. $\square$

**Commentaire du correcteur.** La réponse tient en une comparaison, mais elle doit porter sur
le maximum des trois temps : justifier avec les sables ou les limons est hors sujet. La discussion de
la marge (facteur $\approx 1,6$) et de sa raison physique (dispersion en $r$, avec $\tau_{s} \propto r^{-2}$ qui amplifie tout
écart de taille) est ce qui sépare une réponse correcte d'une réponse remarquée. Attention à ne pas
conclure « 72h est inutilement long » : le facteur 1,6 est faible au regard d'une loi en $r^{-2}$, une argile
deux fois plus fine que le micromètre mettrait déjà quatre fois plus longtemps.

**2. Teneur en eau d'un sol**

$a = 12$ cm (profondeur)
$Vg = 0 V_{d} = U$
$\vec{E} = -\frac{U}{c} \vec{u}_{x}$
$V (x)$

$U$
$\vec{u}_{x}$
$O b = 10$ cm
$V = \frac{U}{c}x$

$x$
$- Q c$
$\frac{Q +}{c = 1 cm}$

**Figure 3** – Géométrie de la sonde conductimétrique (figure 4 de l'énoncé) et profil de potentiel
obtenu à la question 13. Le champ, dirigé selon $-\vec{u}_{x}$, va de l'armature de droite (potentiel élevé)
vers celle de gauche.

**Question 11**

**Stratégie.** Le générateur idéal impose la différence de potentiel entre ses bornes.
**Rédaction.** Le générateur idéal de force électromotrice $U$ impose entre ses deux bornes, donc
entre les deux armatures, la différence de potentiel $V_{d} - V_{g} = U$. L'armature de gauche étant reliée

à la masse, $V_{g} = 0$, d'où
$V_{d} = U$
$\square$

**Commentaire du correcteur.** Question de mise en route, mais deux réflexes à montrer :
préciser que « idéal » signifie que la tension délivrée est indépendante du courant débité (pas de
résistance interne), et rappeler que la masse est un choix d'origine des potentiels, toujours possible
$--\rightarrow$
puisque seul le champ $\vec{E} = -gradV$ a un sens physique. Poser $V_{d} = U > 0$ fixe aussi l'orientation
du champ pour toute la suite : l'armature de droite est la plus positive, elle porte la charge $+Q$, ce
qui est cohérent avec la figure 4.

**Question 12**

**Stratégie.** Comparer $c$ à $a$ et $b$, puis mener l'étude des invariances (translation) et des symétries
(plans de symétrie de la distribution de charges) du problème idéalisé en armatures infinies.
**Rédaction.** Condition. Négliger les effets de bord revient à assimiler les armatures à des plans
infinis. C'est légitime si la distance inter-armatures est petite devant les dimensions transverses :

$c \ll a$ et $c \ll b$

Ici $c = 1$ cm, $a = 12$ cm, $b = 10$ cm : les rapports $c/a \approx 0,08$ et $c/b = 0,1$ sont petits devant 1,
l'approximation est acceptable (à quelques pour cent près, les effets de bord affectant une couronne
de largeur $\sim c$ sur le pourtour des armatures).

Invariances. Dans ce modèle, la distribution de charges (deux plans uniformément chargés, perpendiculaires à $\vec{u}_{x}$, infinis selon $y$ et $z$) est invariante par toute translation selon $\vec{u}_{y}$ et selon $\vec{u}_{z}$.
Toutes les grandeurs physiques, donc $V$ et $\vec{E}$, ne peuvent dépendre que de $x$ :

$V (x,y,z) = V (x).$

Symétries. Soit $M$ un point quelconque de l'espace inter-électrodes. Le plan passant par $M$ et
contenant $\vec{u}_{x}$ et $\vec{u}_{y}$ est un plan de symétrie de la distribution de charges; il en va de même du plan
passant par $M$ et contenant $\vec{u}_{x}$ et $\vec{u}_{z}$. Le champ électrostatique, vrai vecteur (polaire), appartient
à tout plan de symétrie de ses sources : $\vec{E}(M)$ appartient donc à l'intersection de ces deux plans,
c'est-à-dire à la droite passant par $M$ et dirigée par $\vec{u}_{x}$. D'où

$\vec{E} = E(x)\vec{u}_{x}$ et $V (x,y,z) = V (x)$

$--\rightarrow$
(On retrouve la cohérence : $\vec{E} = -gradV = -\frac{dV}{dx}\vec{u}_{x}$ n'a bien qu'une composante, selon $\vec{u}_{x}$.) $\square$

**Commentaire du correcteur.** C'est une question de méthode : le correcteur attend le couple
invariances/symétries, dans cet ordre, avec la phrase-clé « le champ électrostatique appartient à
tout plan de symétrie de la distribution de charges » (et non « est perpendiculaire », qui est la règle
pour les plans d'antisymétrie ou pour le champ magnétique). Deux erreurs fréquentes : invoquer la
symétrie sans dire de quoi (c'est la distribution des sources qui est symétrique, pas « le problème »
en général); et oublier de justifier la condition $c \ll a,b$ par une application numérique, alors que la
question la demande explicitement.

**Question 13**

**Stratégie.** Rappeler l'équation de Poisson, exploiter l'électroneutralité pour la réduire à l'équation de Laplace, intégrer deux fois et utiliser les deux conditions aux limites en $x = 0$ et $x = c$.

**Rédaction.** L'équation de Poisson relie le potentiel à la densité volumique de charge $\rho_{ch}$ :
$\Delta V = -\frac{\rho_{ch}}{\epsilon_{0}}.$

Le sol étant supposé électriquement neutre, $\rho_{ch} = 0$ dans l'espace inter-électrodes : l'équation de
Poisson dégénère en équation de Laplace $\Delta V = 0$. Compte tenu de la question 12, $V$ ne dépend que
de $x$, donc
$\Delta V = \frac{d^{2}V}{dx^{2}} = 0 =\Rightarrow V (x) = Ax + B.$

Les conditions aux limites sont $V (0) = V_{g} = 0$ (armature de gauche, à la masse) et $V (c) = V_{d} = U$
(armature de droite). La première donne $B = 0$, la seconde $A = U/c$ :

$V (x) = \frac{U}{c} x$

$\square$

**Commentaire du correcteur.** L'énoncé demande de **rappeler** l'équation de Poisson : il faut
l'écrire avec le bon signe et le bon $\epsilon_{0}$, l'oubli du signe moins étant l'erreur la plus fréquente. Le point
conceptuel est l'usage de l'hypothèse d'électroneutralité, posée dès le début de l'énoncé et réutilisée
à la question 20 : sans elle, le potentiel ne serait pas affine. Signalons une subtilité que les meilleures
copies relèvent : le milieu est ici un **conducteur ohmique** parcouru par un courant, et non le vide;
c'est le régime stationnaire ( $div\vec{j} = 0$ avec $\vec{j} = \gamma\vec{E}$ et $\gamma$ uniforme, donc $div \vec{E} = 0$) qui garantit
l'absence de charge en volume, ce qui referme le raisonnement de façon autonome.

**Question 14**

**Stratégie.** Dériver le potentiel.
**Rédaction.** Le champ dérive du potentiel :

$--\rightarrow$
$\vec{E} = -gradV = -\frac{dV}{dx} \vec{u}_{x}.$

Avec $V (x) = Ux/c$ :
$\vec{E} = -\frac{U}{c} \vec{u}_{x}$

Le champ est **uniforme** dans tout l'espace inter-électrodes, de norme $E = U/c$, et dirigé selon $-\vec{u}_{x}$
(pour $U > 0$) : il va bien des potentiels élevés (armature de droite, $V = U$) vers les potentiels faibles
(armature de gauche, $V = 0$), comme il se doit. Numériquement, $E = U/c = U/(10^{-2})$, soit $10^{2} U$
en V $\cdot m^{-1}$. $\square$

**Commentaire du correcteur.** La question est de pure exécution mais le **commentaire** du
résultat compte : uniformité (conséquence de l'affinité de $V$ ), norme $U/c$, sens du champ. Erreur
classique : oublier le signe moins de la relation champ–potentiel et conclure que $\vec{E}$ pointe vers $+\vec{u}_{x}$,
ce qui contredirait le fait que le champ « descend » les potentiels. Un schéma avec quelques lignes
de champ parallèles (cf. figure ci-dessus) vaut une phrase de justification.

**Question 15**

**Stratégie.** Utiliser la loi d'Ohm locale pour obtenir $\vec{j}$, puis intégrer sur une section droite en
**annonçant** l'orientation choisie.
**Rédaction.** Dans le sol, conducteur ohmique de conductivité $\gamma_{sol}$, la loi d'Ohm locale s'écrit

$\vec{j} = \gamma_{sol} \vec{E} = -\gamma_{sol}\frac{U}{c} \vec{u}_{x}.$

Le vecteur densité de courant est donc uniforme et dirigé selon $-\vec{u}_{x}$ : le courant circule, dans le
sol, de l'électrode de droite (potentiel $U$) vers l'électrode de gauche (masse). Choix d'orientation :
on oriente la surface d'intégration — une section droite $\Sigma$ de l'espace inter-électrodes, d'aire $a \times b$,
perpendiculaire à $\vec{u}_{x}$ — par la normale $\vec{n} = -\vec{u}_{x}$, de sorte que l'intensité $I$ ainsi comptée soit positive.
Alors
$\bigl( \bigr)$
$I = \int_{\Sigma}\int \vec{j} \cdot d\vec{S} = \int_{\Sigma}\int -\gamma_{sol}\frac{U}{c}\vec{u}_{x} \cdot (-\vec{u}_{x})dS = \gamma_{sol}\frac{U}{c} \int_{\Sigma}\int dS,$

et comme $\vec{j}$ est uniforme sur la section d'aire $ab$ :

$I = \frac{\gamma_{sol} abU}{c} > 0$

compté positivement dans le sens $-\vec{u}_{x}$, c'est-à-dire de l'électrode de droite vers l'électrode de gauche
à travers le sol. $\square$

**Commentaire du correcteur.** L'énoncé insiste (« en précisant soigneusement votre choix
d'orientation ») : un résultat sans convention explicite est ambigu au signe près, et le signe d'une
intensité n'a de sens que relativement à une orientation. Deuxième point : la section utile est bien
$a \times b$, la surface d'une électrode — pas $a \times c$ ni $b \times c$. Enfin, la loi d'Ohm locale $\vec{(j} = \gamma\vec{E}$) doit être
citée nommément; c'est elle qui traduit la conduction dans le milieu, la loi d'Ohm intégrale $U = RI$
n'étant que sa conséquence, obtenue à la question suivante.

**Question 16**

**Stratégie.** Appliquer la définition $R = U/I$ avec le résultat précédent.
**Rédaction.** L'échantillon de sol se comporte comme un dipôle traversé par $I$ sous la tension $U$ ;
en convention récepteur, sa résistance vaut $R = U/I$, soit

$R = =\Rightarrow R = \frac{c}{\gamma_{sol} ab} = \frac{\rho_{sol} c}{ab}$
$U$
$\frac{\gamma_{sol}abU}{c}$

On reconnaît la formule de la résistance d'un barreau conducteur : proportionnelle à la longueur $c$
traversée par le courant, inversement proportionnelle à la section $ab$ offerte au courant. Numériquement, $c/(ab) = 10^{-2}/(0,12 \times 0,10) = 0,83 m^{-1}$, donc $R \approx 0,83\rho_{sol}$ (avec $\rho_{sol}$ en $\Omega\cdot$ m). $\square$

**Commentaire du correcteur.** La formule est un « résultat de cours » mais elle est ici démontrée : c'est tout l'objet de la chaîne 12–16, et une copie qui écrirait directement $R = \rho c/(ab)$ sans
les étapes précédentes n'aurait pas répondu aux questions posées. Piège d'homogénéité récurrent :
intervertir longueur et section (écrire $R = cab/\gamma$ ou $R = \gamma c/(ab)$). Le contrôle d'homogénéité prend
trois secondes et doit être un réflexe. Bonne remarque à faire : $R$ ne dépend de la géométrie que
par le facteur $c/(ab)$, fixé une fois pour toutes à la construction de la sonde; toute la sensibilité du
capteur repose donc sur la dépendance de $\gamma_{sol}$ en $Hr$.

**Question 17**

**Stratégie.** Extraire $\gamma$ de la relation précédente et faire l'analyse dimensionnelle.
**Rédaction.** De $R = c/(\gamma_{sol}ab)$ on tire $\gamma_{sol} = c/(Rab)$, d'où

$[\gamma_{sol}] = \frac{m}{\Omega \cdot m^{2}} = \Omega^{-1} \cdot m^{-1} = S \cdot m^{-1},$

où le siemens $S = \Omega^{-1}$ est l'unité de conductance.

$\gamma_{sol}$ s'exprime en $S \cdot m^{-1} = \Omega^{-1} \cdot m^{-1}$

Par conséquent la résistivité $\rho_{sol} = 1/\gamma_{sol}$ s'exprime en $\Omega\cdot$ m. $\square$

**Commentaire du correcteur.** On peut aussi partir de la loi d'Ohm locale : $[\gamma] = [j]/[E] =$
$(Am^{-2})/(V m^{-1}) = AV^{-1}m^{-1} = Sm^{-1}$ — c'est la voie la plus directe et elle mérite d'être citée.
Réponse fausse fréquente : « en $\Omega\cdot$ m », qui est l'unité de la résistivité, ou « en S », qui est celle d'une
conductance. Comme l'énoncé rappelle qu'un résultat avec une unité fausse n'est pas comptabilisé,
cette question, qui vaut peu, en conditionne d'autres.

**Question 18**

**Stratégie.** Le graphe de droite, $ln(\rho_{sol}/\rho_{0})$ en fonction de $1/Hr$, est le test de linéarité du modèle
proposé : si les points s'alignent, le modèle est validé, et la pente et l'ordonnée à l'origine donnent
$\alpha$ et $\beta$.
**Rédaction.** Le modèle proposé s'écrit, en passant au logarithme :
$\Bigl( \Bigr) \bigl( \bigr)$
$\rho_{sol} = \rho_{0} exp \frac{\alpha}{Hr} + \beta \Leftarrow\Rightarrow ln \frac{\rho_{sol}}{\rho_{0}} = \alpha \cdot \frac{1}{Hr} + \beta.$

Le modèle prédit donc une dépendance affine de $ln(\rho_{sol}/\rho_{0})$ en la variable $1/Hr$, de pente $\alpha$ et
d'ordonnée à l'origine $\beta$. C'est exactement ce que montre le graphe de droite de la figure 5 : les
points expérimentaux, très dispersés sur le graphe de gauche, se rangent le long d'une droite une
fois portés en $ln(\rho/\rho_{0})$ contre $1/Hr$. Le modèle est donc validé par l'expérience.
Lecture graphique. La droite de régression tracée passe approximativement par les points
$(1/Hr,ln(\rho/\rho_{0})) = (2; 0,15)$ et $(11; 2,1)$. D'où
$\alpha = \frac{2,1 - 0,15}{11 - 2} = \frac{1,95}{9} \approx 0,22, \beta = 0,15 - \alpha \times 2 \approx 0,15 - 0,43 \approx -0,3.$

$\alpha \approx 0,22 ($ sans dimension, comme $Hr), \beta \approx -0,3 ($ sans dimension$)$
$\square$

$2$

$)_{0}$
$\rho/_{lo}$
$\rho(^{s} 1$
$nl$
$ln(\rho/\rho_{0}) = 0,22/Hr - 0,3$

$0$

$0 2 4 6 8 10 12$
$1/Hr$

**Figure 4** – Linéarisation du modèle (figure 5, graphe de droite) : la pente donne $\alpha \approx 0,22$, l'ordonnée
à l'origine $\beta \approx -0,3$.

**Commentaire du correcteur.** La question comporte deux volets, et le premier (« justifier
») est le plus important : il s'agit d'expliquer pourquoi on trace $ln(\rho/\rho_{0})$ en fonction de $1/Hr$ —
c'est le changement de variable qui rend le modèle affine, donc testable à l'œil. Beaucoup de copies
sautent directement à la lecture des coefficients. Pour la lecture elle-même, deux précautions : $\beta$ est
l'ordonnée à l'origine en $1/Hr = 0$, extrapolée, et non la valeur lue au bord gauche du cadre (qui
commence à $1/Hr = 1$); et il faut vérifier la cohérence sur le graphe de gauche — pour $Hr = 0,2$
le modèle donne $\rho/\rho_{0} = e^{0,22\times5-0,3} = e^{0,8} \approx 2,2$, pour $Hr = 0,1$, $e^{0,22\times10-0,3} = e^{1,9} \approx 6,7$ : les deux
valeurs se lisent bien sur le graphe de gauche. Enfin $\alpha$ et $\beta$ sont sans dimension puisque $Hr$ l'est et
que l'argument d'une exponentielle l'est nécessairement : le préciser est attendu.

**Question 19**

**Stratégie.** Composer $R(\rho_{sol})$ de la question 16 avec $\rho_{sol}(Hr)$ de la question 18, puis étudier la
monotonie.
**Rédaction.** En combinant les questions 16 et 18 :

$R(Hr) = \frac{c}{ab} \rho_{sol}(Hr) = \frac{c\rho_{0}}{ab} exp \frac{\alpha}{Hr} + \beta .$
$\Bigl( \Bigr)$

Comme $\alpha > 0$, la fonction $Hr \mapsto \alpha/Hr$ est strictement décroissante sur $\mathbb{R}_{+}^{\ast}$, l'exponentielle est
croissante, donc $R$ est strictement décroissante avec $Hr$ : plus le sol est humide, plus il est conducteur,
donc moins il est résistant. C'est physiquement attendu (l'eau, chargée d'ions, assure la conduction).
Par décroissance, le minimum de $R$ sur l'intervalle $[Hr_{min},Hr_{max}]$ est atteint en $Hr_{max}$ et le
maximum en $Hr_{min}$ :

$\bigl( \bigr) \bigl( \bigr)$
$R_{min} = R(Hr_{max}) = \frac{c\rho_{0}}{ab} exp \frac{\alpha}{Hr_{max}} + \beta , R_{max} = R(Hr_{min}) = \frac{c\rho_{0}}{ab} exp \frac{\alpha}{Hr_{min}} + \beta$

Le rapport de ces deux bornes ne dépend que de $\alpha$ :

$\bigl[ \bigl( \bigr)\bigr] 1_{,1}$
$\frac{R_{max}}{R_{min}} = exp \alpha \frac{1}{Hr_{min}} - \frac{1}{Hr_{max}} = exp[0,22 \times (10 - 5)] = e \approx 3,0.$

$\square$

**Commentaire du correcteur.** L'énoncé annonce « aucune application numérique n'est attendue », ce qui n'interdit pas — au contraire — de calculer le rapport $R_{max}/R_{min}$, sans dimension et
indépendant de $\rho_{0}$ et de la géométrie. Ce calcul d'une ligne est très rentable : la sous-partie 3 impose
$R_{min} = 5\Omega$ et $R_{max} = 15\Omega$, dont le rapport vaut exactement 3. Le modèle de la question 18 et les
données de la question 27 sont donc cohérents, ce qui valide a posteriori la lecture graphique de $\alpha$
— c'est le genre de recoupement qui fait la différence. Piège de raisonnement à éviter : conclure de
la décroissance de $R$ que « $R_{min}$ correspond à $Hr_{min}$ » par simple correspondance des indices; c'est
l'inverse.

**Question 20**

**Stratégie.** Deux arguments à développer : ce qu'une tension continue ferait subir à un milieu ionique (polarisation, électrolyse), et la fenêtre fréquentielle acceptable, avec la discussion de
l'électroneutralité.
**Rédaction.** Le sol humide n'est pas un conducteur métallique : c'est un électrolyte, dans lequel
les porteurs de charge sont des ions solvatés. Sous une tension continue $U$, ces ions migrent tous
dans le même sens et s'accumulent au voisinage des électrodes, où ils forment une double couche : le
sol cesse alors localement d'être neutre, une densité volumique de charge $\rho_{ch} /= 0$ apparaît près des
armatures et écrante le champ appliqué. Trois conséquences :
— l'hypothèse d'électroneutralité, sur laquelle repose toute la modélisation des questions 12 à 16
(équation de Laplace, champ uniforme, $R = c/(\gamma ab)$), tombe ;
— une force contre-électromotrice de polarisation s'ajoute à $U$ : le courant mesuré décroît au cours
du temps et la « résistance » mesurée dérive, elle ne reflète plus $\gamma_{sol}$ ;
— aux électrodes, les réactions d'oxydoréduction (électrolyse de l'eau) corrodent le métal et modifient la composition chimique locale du sol, ce qui fausse durablement la mesure et détruit le
capteur.
Avec une tension alternative $U cos(2\pi ft)$, les ions oscillent autour de leur position moyenne : sur une
demi-période, le déplacement est infime et il est exactement compensé sur la demi-période suivante.

Il n'y a donc ni accumulation nette aux électrodes, ni électrolyse : le milieu reste globalement neutre
en moyenne et le modèle des questions 12 à 16 reste applicable en valeurs efficaces.
Le choix $f = 200$ Hz est un compromis. La fréquence doit être assez grande pour que la polarisation n'ait pas le temps de s'établir, mais assez petite pour que :
— l'approximation des régimes quasi-stationnaires soit valable, la longueur d'onde $\lambda = c_{lum}/f =$
$3 \cdot 10^{8}/200 = 1,5 \cdot 10^{6}$ m étant gigantesque devant les $10^{-2}$ m du capteur;
— le courant de déplacement reste négligeable devant le courant de conduction. Leur rapport vaut
$\epsilon_{0}\epsilon_{r}\omega/\gamma_{sol}$ ; avec $\gamma_{sol} = c/(Rab) \approx 0,8/5 \approx 0,2 Sm^{-1}$, $\epsilon_{r} \approx 80$ et $\omega = 2\pi\times200 \approx 1,3\cdot10^{3}$ rad $\cdot s^{-1}$,
on trouve $\approx 5 \cdot 10^{-6} \ll 1$ : le sol se comporte bien en résistance pure et non en condensateur.

La tension alternative évite la polarisation des électrodes et l'électrolyse;
$f = 200 Hz$ préserve l'ARQS et le caractère ohmique du sol.

$\square$

**Commentaire du correcteur.** C'est la question « ouverte » de la sous-partie, et la consigne
« vous discuterez en particulier l'hypothèse d'électroneutralité » indique précisément ce qu'on veut
lire : le lien entre alternatif et validité du modèle électrostatique établi plus haut. Une réponse qui
se limite à « le continu abîme les électrodes » répond à moitié. À l'inverse, mentionner l'ARQS
et comparer courant de déplacement et courant de conduction — deux notions au programme —
montre qu'on comprend pourquoi 200 Hz et pas 200 MHz. Ordre de grandeur utile : à 200 Hz, un ion
de mobilité $\mu \approx 5 \cdot 10^{-8} m^{2}V^{-1}s^{-1}$ dans un champ $E \sim 10^{2}$ V $\cdot m^{-1}$ parcourt $\mu E/(2\pi f) \sim 4 \cdot 10^{-9}$
m par alternance, soit une distance atomique : l'accumulation est effectivement inexistante.

**3. Signal de commande de l'électrovanne**

**Lecture du montage (figure 6).** Le montage se lit de gauche à droite comme une chaîne de quatre
blocs, tous alimentés par la même source $\pm V_{0} = \pm12$ V :

— **bloc 1** — un pont diviseur $R$ (le capteur) / $R_{3}$ attaqué par $V_{0}$, suivi d'un ALI monté en suiveur :
il convertit la résistance $R(Hr)$ en une tension $V_{B}$ ;
— **bloc 2** — un second pont diviseur $R_{4}$/ $R_{5}$ alimenté par $V_{0}$ : il fabrique une tension de référence
$V_{C}$ ;
— **bloc 3** — un ALI bouclé sur son entrée $+$ par $R_{2}$, attaqué par $V_{B}$ à travers $R_{1}$, et comparé à
$V_{C}$ sur l'entrée $-$ : c'est un comparateur à hystérésis (trigger de Schmitt non inverseur) délivrant
$V_{E} = \pm V_{0}$ ;
— **bloc 4** — une diode idéale en série avec l'électrovanne, modélisée par $R_{C}$ : elle redresse $V_{E}$ pour
ne délivrer à l'électrovanne que $0$ ou $+12$ V.

bloc 1 bloc 3

$R_{2}$
$- \triangleright^{\infty}$
$B D$
$A$ ALI 1 $R_{1} \triangleright_{\infty}$ bloc 4
$R + + F$
$-$ ALI 3
$E$
$V0 R3 C R_{c}$
$R_{4}$
$V0 R_{5}$

bloc 2

**Figure 5** – Redessin de l'électronique de conditionnement (figure 6 de l'énoncé). Bloc 1 : diviseur
$R/R_{3}$ + suiveur. Bloc 2 : diviseur de référence $R_{4}/R_{5}$. Bloc 3 : comparateur à hystérésis non inverseur.
Bloc 4 : diode idéale et électrovanne $R_{c}$.

**Question 21**

**Stratégie.** L'argument décisif est que l'entrée $+$ d'un ALI idéal n'absorbe aucun courant : le
même courant traverse donc $R$ et $R_{3}$, ce qui est la définition d'une association série. On applique
ensuite le diviseur de tension, puis on exploite le bouclage du premier ALI.
**Rédaction.** Association série. L'ALI 1 est idéal : ses courants d'entrée sont nuls, $i_{+} = i_{-} = 0$.
Au nœud $A$, la loi des nœuds s'écrit donc $i_{R} = i_{R3} + i_{+} = i_{R3}$ : $R$ et $R_{3}$ sont parcourues par le
même courant et sont reliées par le seul nœud $A$, elles sont donc en série. (C'est faux en général :
sans l'ALI, l'étage suivant dériverait une partie du courant et le pont serait chargé.)
Potentiel en $A$. Le dipôle série $R+R_{3}$ est soumis à la tension $V_{0}$ entre le générateur et la masse;
le pont diviseur de tension donne
$V_{A} = \frac{R_{3}}{R + R_{3}} V_{0}$

Potentiel en $B$. L'ALI 1 est bouclé de sa sortie sur son entrée inverseuse : la rétroaction est
négative, il fonctionne donc en régime linéaire, pour lequel $\epsilon = V_{+} - V_{-} = 0$. Or $V_{+} = V_{A}$ et
$V_{-} = V_{B}$ (la sortie est directement reliée à l'entrée $-$). Donc $V_{B} = V_{A}$ :

$V_{B} = V_{A} = \frac{R_{3}}{R + R_{3}} V_{0}$

$\square$

**Commentaire du correcteur.** La question porte tout entière sur la justification de l'association
série — c'est-à-dire sur la propriété $i_{+} = 0$ de l'ALI idéal. Écrire directement le pont diviseur sans
cet argument, c'est répondre à côté. Deuxième réflexe indispensable : justifier le régime linéaire de
l'ALI 1 par l'existence d'une rétroaction sur l'entrée $-$ avant d'écrire $\epsilon = 0$; ce sera précisément
l'argument inverse qui servira à la question 24. Enfin, il faut voir dès maintenant le sens physique :
$R$ croît quand le sol s'assèche, donc $V_{B}$ diminue quand le sol s'assèche — c'est cette monotonie qui
décidera des affectations $V_{b} \leftrightarrow R_{max}$ à la question 27.

**Question 22**

**Stratégie.** Nommer le montage et expliquer le rôle d'adaptation d'impédance.
**Rédaction.** L'ALI 1, dont la sortie est directement reliée à l'entrée inverseuse et dont l'entrée
non inverseuse reçoit $V_{A}$, réalise $V_{B} = V_{A}$ : c'est un montage suiveur (ou suiveur de tension), de
gain unité.
Montage suiveur : adaptateur d'impédance, $V_{B} = V_{A}$

Son intérêt n'est pas d'amplifier (le gain vaut 1) mais d'adapter les impédances :
— vu de l'entrée, il présente une impédance infinie ( $i_{+} = 0$) : il ne prélève aucun courant au pont
diviseur, qui n'est donc pas « chargé » par l'étage suivant. Sans lui, le bloc 3 (résistance d'entrée
$R_{1}$ en série vers le nœud $D$) shunterait $R_{3}$ et la relation $V_{A} = R_{3}V_{0}/(R + R_{3})$ serait fausse;
— vu de la sortie, il présente une impédance nulle : il impose $V_{B}$ quel que soit le courant appelé par
le bloc 3.
Il isole donc électriquement le capteur du reste de la chaîne, tout en transmettant fidèlement l'information de tension. C'est aussi lui qui fournit au bloc 3 la puissance nécessaire, puissance tirée de
l'alimentation $\pm V_{0}$ et non du capteur.

**Commentaire du correcteur.** Deux mots sont attendus : « suiveur » et « adaptation d'impédance » (ou « isolation d'étages », « découplage »). Répondre seulement « il recopie la tension
» décrit le montage sans expliquer son intérêt : si le gain est 1, à quoi bon? Toute la réponse est
là. On peut renforcer en quantifiant : sans suiveur, le pont « verrait » $R_{1} = 125 \Omega$ (valeur obtenue

à la question 28) en parallèle sur $R_{3} = 5 \Omega$, soit une erreur de quelques pour cent sur $V_{A}$ — non
négligeable pour un seuil de bascule.

**Question 23**

**Stratégie.** Second pont diviseur, identique dans son principe au premier.
**Rédaction.** Le bloc 2 est un pont diviseur $R_{4}$– $R_{5}$ alimenté par $V_{0}$. L'entrée inverseuse de l'ALI
3 n'absorbe aucun courant ( $i_{-} = 0$, ALI idéal), donc $R_{4}$ et $R_{5}$ sont en série et le même courant les
traverse. La formule du diviseur de tension donne immédiatement le potentiel du point milieu $C$ :

$V_{C} = \frac{R_{5}}{R_{4} + R_{5}} V_{0}$

Comme $R_{4},R_{5} > 0$, on a $0 < V_{C} < V_{0}$ : ce bloc fabrique une tension de référence continue, réglable
par le choix du couple $(R_{4},R_{5})$, comprise entre $0$ et $12$ V. $\square$

**Commentaire du correcteur.** Question rapide, mais il faut refaire — d'une phrase — l'argument $i_{-} = 0$ qui autorise le diviseur : c'est la même mécanique qu'à la question 21, et le correcteur
vérifie qu'elle est comprise et non recopiée. Erreur d'inattention fréquente : inverser $R_{4}$ et $R_{5}$ dans la
formule. Le repère est simple : au numérateur figure la résistance aux bornes de laquelle on mesure
la tension, ici $R_{5}$, celle qui est reliée à la masse.

**Question 24**

**Stratégie.** Identifier la nature de la rétroaction (elle arrive sur l'entrée $+$), en déduire le régime
saturé, exprimer $V_{D}$ par superposition (ou théorème de Millman) en fonction de $V_{B}$ et $V_{E}$, puis
écrire la condition de basculement $V_{D} = V_{C}$ dans chacun des deux états.
**Rédaction.** Régime de fonctionnement. La sortie de l'ALI 3 est reliée, par $R_{2}$, au nœud $D$
qui alimente l'entrée non inverseuse. La rétroaction est donc positive : le montage ne peut pas
fonctionner en régime linéaire (tout écart $\epsilon > 0$ fait croître la sortie, donc $V_{D}$, donc $\epsilon$ : l'emballement
est immédiat). L'ALI 3 fonctionne en régime saturé et sa sortie ne prend que les deux valeurs

$V_{E} = +V_{0}$ ou $V_{E} = -V_{0}.$

Expression de $V_{D}$. Le nœud $D$ est relié à $B$ par $R_{1}$, à $E$ par $R_{2}$, et à l'entrée $+$ de l'ALI qui
n'absorbe aucun courant. La loi des nœuds en $D$ s'écrit donc

$\bigl( \bigr)$
$\frac{V_{B} - V_{D}}{R_{1}} + \frac{V_{E} - V_{D}}{R_{2}} = 0 =\Rightarrow V_{D} \frac{1}{R_{1}} + \frac{1}{R_{2}} = \frac{V_{B}}{R_{1}} + \frac{V_{E}}{R_{2}},$

soit, en multipliant par $R_{1}R_{2}/(R_{1}+R_{2})$ puis en divisant haut et bas par $R_{2}$ et en posant $\alpha = R_{1}/R_{2}$ :

$V_{D} = \frac{R_{2}V_{B} + R_{1}V_{E}}{R_{1} + R_{2}} = \frac{V_{B} + \alpha V_{E}}{1 + \alpha}$

Seuils de basculement. L'entrée inverseuse est au potentiel $V_{C}$ (bloc 2). La sortie bascule lorsque
$\epsilon = V_{D} - V_{C}$ change de signe, c'est-à-dire quand $V_{D} = V_{C}$.

— Partant de $V_{E} = +V_{0}$ (ce qui suppose $V_{D} > V_{C}$) : quand $V_{B}$ décroît, $V_{D}$ décroît; le basculement
vers $-V_{0}$ a lieu lorsque $\frac{V_{B} + \alpha V_{0}}{1 + \alpha} = V_{C}$, soit pour

$V_{B} = V_{b} \equiv (1 + \alpha)V_{C} - \alpha V_{0}.$

— Partant de $V_{E} = -V_{0}$ (donc $V_{D} < V_{C}$) : quand $V_{B}$ croît, le basculement vers $+V_{0}$ a lieu lorsque
$\frac{V_{B} - \alpha V_{0}}{1 + \alpha} = V_{C}$, soit pour

$V_{B} = V_{h} \equiv (1 + \alpha)V_{C} + \alpha V_{0}.$

$V_{b} = (1 + \alpha)V_{C} - \alpha V_{0}, V_{h} = (1 + \alpha)V_{C} + \alpha V_{0}, \alpha = \frac{R_{1}}{R_{2}}$

Comme $\alpha > 0$, on a bien $V_{b} < V_{h}$ : les deux seuils sont distincts, le comparateur présente un cycle
d'hystérésis de largeur $V_{h} - V_{b} = 2\alpha V_{0}$, centré sur $(1 + \alpha)V_{C}$. Le comparateur est non inverseur :
$V_{E} = +V_{0}$ pour les grandes valeurs de $V_{B}$, $V_{E} = -V_{0}$ pour les petites. $\square$

**Commentaire du correcteur.** C'est la question pivot du problème et elle exige une rédaction
en trois temps, chacun explicitement demandé (« en justifiant toutes les étapes »). (i) La nature
de la rétroaction : elle arrive sur $+$, donc pas de régime linéaire — l'erreur fatale serait d'écrire
$\epsilon = 0$ et de traiter le montage en amplificateur. (ii) Le calcul de $V_{D}$ : par la loi des nœuds ou par
superposition, mais toujours en justifiant $i_{+} = 0$; noter que $V_{D}$ dépend de $V_{E}$, c'est l'essence de
la rétroaction. (iii) Le raisonnement de basculement, qui doit être conduit état par état : un même
$V_{D} = V_{C}$ donne deux seuils différents selon la valeur de $V_{E}$ au moment du test, et c'est exactement
de là que naît l'hystérésis. Une copie qui trouve un seul seuil a manqué le cœur du sujet. Vérification
finale utile : $V_{h} - V_{b} = 2\alpha V_{0} > 0$, cohérent avec un comparateur non inverseur.

**Question 25**

**Stratégie.** Tracer le cycle en indiquant les deux branches, les deux seuils et le sens de parcours
par des flèches.
**Rédaction.** Pour $V_{B} \in [0,2V_{h}]$ le graphe est un cycle d'hystérésis rectangulaire :
— si $V_{B} < V_{b}$, un seul état est possible : $V_{E} = -V_{0}$ ;
— si $V_{B} > V_{h}$, un seul état est possible : $V_{E} = +V_{0}$ ;
— si $V_{b} < V_{B} < V_{h}$, les deux états sont stables : l'état effectivement occupé dépend de l'histoire du
système (bistabilité). En venant des $V_{B}$ croissants on a $V_{E} = -V_{0}$ ; en venant des $V_{B}$ décroissants,
$V_{E} = +V_{0}$.
Le cycle est parcouru dans le sens trigonométrique (montée à droite en $V_{h}$, descente à gauche en $V_{b}$),
ce qui caractérise un trigger de Schmitt non inverseur.

$V_{E}$
$V_{B}$ décroissant
$+V_{0}$

$V_{h} - V_{b} = 2\alpha V_{0}$

$V_{B}$
$0 V_{b} V_{h} 2V_{h}$

$V_{B}$ croissant
$-V_{0}$

**Figure 6** – Caractéristique $V_{E}(V_{B})$ du comparateur à hystérésis non inverseur (question 25). Le
cycle est parcouru dans le sens trigonométrique.

$\square$

**Commentaire du correcteur.** Un tracé est noté sur trois points : les valeurs extrêmes ( $\pm V_{0}$,
à porter sur l'axe des ordonnées), les abscisses de basculement ( $V_{b}$ et $V_{h}$, nommées), et le sens de

parcours indiqué par des flèches — sans quoi le graphe ne dit rien de plus qu'un simple comparateur.
L'erreur la plus commune est de tracer un cycle inversé (bascule en $V_{b}$ à la montée) : le garde-fou
est de repartir de la question 24, où l'on quitte l'état $-V_{0}$ en montant au-delà de $V_{h}$. Ajouter une
phrase sur la bistabilité dans la zone intermédiaire montre qu'on a compris la mémoire du montage.

**Question 26**

**Stratégie.** Inverser le système linéaire de deux équations obtenu à la question 24.
**Rédaction.** Des expressions de $V_{b}$ et $V_{h}$ obtenues à la question 24, on tire par soustraction puis
par addition :
$V_{h} - V_{b} = 2\alpha V_{0} =\Rightarrow \alpha = \frac{V_{h} - V_{b}}{2V_{0}}$

$V_{h} + V_{b} = 2(1 + \alpha)V_{C} =\Rightarrow V_{C} = \frac{V_{h} + V_{b}}{2(1 + \alpha)}$

Ces deux relations constituent le cahier des charges inversé : la donnée des deux seuils souhaités
$(V_{b},V_{h})$ détermine entièrement le rapport $\alpha = R_{1}/R_{2}$ (largeur du cycle) puis la référence $V_{C}$ (position
du centre du cycle), donc le rapport $R_{5}/(R_{4}+R_{5})$. C'est la démarche de conception que les questions
27 et 28 vont suivre. $\square$

**Commentaire du correcteur.** Question de pur calcul, deux lignes; l'essentiel est de ne pas
la traiter comme un exercice isolé mais de commenter son rôle : on passe de l'analyse (« que fait
le montage? ») à la synthèse (« comment le régler? »). Attention à l'ordre des substitutions : on
calcule d'abord $\alpha$, qui ne dépend que de $V_{h} - V_{b}$ et de $V_{0}$, puis $V_{C}$, qui dépend de $\alpha$. Une copie qui
obtient $V_{C}$ sans avoir $\alpha$ tourne en rond.

**Question 27**

**Stratégie.** Traduire le cahier des charges hydraulique en cahier des charges électrique : « $V_{B}$
inférieur à $V_{b}$ » doit correspondre au sol sec, donc à $R > R_{max}$. On reporte alors ces valeurs dans
l'expression de $V_{B}$ de la question 21.
**Rédaction.** D'après la question 21, $V_{B} = \frac{R_{3}}{R + R_{3}}V_{0}$ est une fonction strictement décroissante

de $R$. Or :
— sol sec ( $Hr < Hr_{min}$) $\Rightarrow R > R_{max} \Rightarrow V_{B}$ petit : c'est le cas où l'on veut ouvrir l'électrovanne,
donc où $V_{B}$ doit passer sous $V_{b}$. Le seuil bas correspond donc à $R = R_{max}$ ;
— sol humide ( $Hr > Hr_{max}$) $\Rightarrow R < R_{min} \Rightarrow V_{B}$ grand : c'est le cas où l'on veut fermer l'électrovanne, donc où $V_{B}$ doit dépasser $V_{h}$. Le seuil haut correspond à $R = R_{min}$.
D'où
$V_{b} = \frac{R_{3}}{R_{max} + R_{3}} V_{0}$ et $V_{h} = \frac{R_{3}}{R_{min} + R_{3}} V_{0}$

Applications numériques avec $R_{3} = 5 \Omega$, $R_{min} = 5 \Omega$, $R_{max} = 15 \Omega$ et $V_{0} = 12$ V :

$V_{b} = \frac{5}{15 + 5} \times 12 = \frac{5}{20} \times 12 = 3,0 V, V_{h} = \frac{5}{5 + 5} \times 12 = \frac{12}{2} = 6,0 V.$

$V_{b} = 3,0 V, V_{h} = 6,0 V$
On vérifie $V_{b} < V_{h}$, condition nécessaire au fonctionnement du trigger. $\square$

**Commentaire du correcteur.** Le seul vrai piège de la question est le croisement des indices : le
seuil bas de tension correspond à la résistance maximale, parce que $V_{B}$ décroît avec $R$. L'affectation

inverse conduirait à $V_{b} = 6$ V et $V_{h} = 3$ V, donc à $V_{b} > V_{h}$ : un comparateur à hystérésis inversé, physiquement impossible avec ce montage — c'est d'ailleurs le garde-fou à citer. Autre bonne pratique :
justifier explicitement la monotonie de $V_{B}(R)$ (une dérivée ou l'argument « quand $R$ augmente, la
fraction $R_{3}/(R + R_{3})$ diminue ») plutôt que de l'affirmer.

**Question 28**

**Stratégie.** Appliquer les deux relations de la question 26 aux valeurs numériques trouvées, puis
remonter aux résistances.
**Rédaction.** Avec $V_{b} = 3,0$ V, $V_{h} = 6,0$ V et $V_{0} = 12$ V :

$\alpha = \frac{V_{h} - V_{b}}{2V_{0}} = \frac{6,0 - 3,0}{24} = \frac{3}{24} = 0,125 = \frac{1}{8},$

$V_{C} = \frac{V_{h} + V_{b}}{2(1 + \alpha)} = \frac{9,0}{2 \times 1,125} = \frac{9,0}{2,25} = 4,0 V.$

$\alpha = \frac{R_{1}}{R_{2}} = 0,125, V_{C} = 4,0 V$

Choix des résistances. L'énoncé indique « on fixe $R_{1} = R_{5} = 1 k\Omega$, en déduire les valeurs à
choisir pour $R_{1}$ et $R_{4}$ » : la résistance $R_{1}$ y figure à la fois comme donnée et comme inconnue, ce
qui est manifestement une coquille. Comme le prévoit la consigne générale de l'épreuve, je le signale
et je poursuis en retenant la lecture cohérente, à savoir : on fixe $R_{2} = R_{5} = 1 k\Omega$ et l'on en déduit
$R_{1}$ et $R_{4}$. Alors :

$\alpha = \frac{R_{1}}{R_{2}} = 0,125 =\Rightarrow R_{1} = 0,125 \times 1 k\Omega = 125 \Omega,$

$V_{C} = \frac{R_{5}}{R_{4} + R_{5}}V_{0} = 4,0 V =\Rightarrow \frac{R_{5}}{R_{4} + R_{5}} = \frac{4}{12} = \frac{1}{3} =\Rightarrow R_{4} + R_{5} = 3R_{5} =\Rightarrow R_{4} = 2R_{5}.$

$R_{1} = 125 \Omega$ et $R_{4} = 2R_{5} = 2,0 k\Omega$

(Si l'on retient au contraire la lecture littérale $R_{1} = 1 k\Omega$ imposé, la même relation $\alpha = R_{1}/R_{2}$
donne $R_{2} = R_{1}/\alpha = 8,0 k\Omega$, et $R_{4} = 2 k\Omega$ est inchangé. Les deux lectures conduisent au même
rapport $\alpha = 1/8$ et au même diviseur de référence : la coquille n'affecte pas la physique.) $\square$

**Commentaire du correcteur.** L'énoncé de l'épreuve invite explicitement le candidat à signaler
ce qui lui semble être une erreur d'énoncé et à poursuivre « en indiquant les raisons des initiatives
qu'il est amené à prendre » : c'est exactement ce qu'il faut faire ici, en une phrase, sans s'arrêter.
Une copie qui bloque perd cinq points; une copie qui choisit une lecture, l'annonce, et traite les
deux cas est irréprochable. Sur le fond, deux contrôles s'imposent : $\alpha \ll 1$, ce qui est cohérent avec
un cycle étroit ( $2\alpha V_{0} = 3$ V devant $2V_{0} = 24$ V); et $V_{C} = 4$ V doit être compris entre $V_{b} = 3$ V et
$V_{h} = 6$ V, ce qui est bien le cas (le centre du cycle est $(1 + \alpha)V_{C} = 4,5$ V, moyenne de $V_{b}$ et $V_{h}$). Ce
dernier recoupement est le meilleur moyen de détecter une erreur de calcul.

**Question 29**

**Stratégie.** Composer le cycle $V_{E}(V_{B})$ avec la fonction monotone décroissante $Hr \mapsto V_{B}$ : le
cycle se retourne, les seuils $V_{b}$ et $V_{h}$ devenant respectivement $Hr_{min}$ et $Hr_{max}$.
**Rédaction.** La chaîne est $Hr \mapsto R(Hr) \mapsto V_{B}(R) \mapsto V_{E}(V_{B})$, avec $R$ décroissante en $Hr$
(question 19) et $V_{B}$ décroissante en $R$ (question 21) : $V_{B}$ est donc une fonction croissante de $Hr$.
Les correspondances sont, par construction des seuils (question 27) :

$V_{B} = V_{b} \Leftarrow\Rightarrow R = R_{max} \Leftarrow\Rightarrow Hr = Hr_{min} = 0,10,$
$V_{B} = V_{h} \Leftarrow\Rightarrow R = R_{min} \Leftarrow\Rightarrow Hr = Hr_{max} = 0,20.$

Le cycle en $Hr$ a donc la même forme et le même sens de parcours que celui de la question 25 :
— sol qui s'humidifie ( $Hr$ croissant) : $V_{E} = -V_{0} = -12$ V tant que $Hr < 0,20$, puis bascule à $+12$
V en $Hr = Hr_{max} = 0,20$;
— sol qui s'assèche ( $Hr$ décroissant) : $V_{E} = +12$ V tant que $Hr > 0,10$, puis bascule à $-12$ V en
$Hr = Hr_{min} = 0,10$.

$V_{E}$ (V)

sol qui s'assèche
$+12$

$Hr$
$0 0,10 0,20 0,30 0,40$

$Hr_{min} = 0,10$, $Hr_{max} = 0,20$
sol qui s'humidifie
$-12$

**Figure 7** – Tension de sortie du comparateur en fonction de la teneur en eau (question 29). Basculement à $Hr = 0,20$ en humidification, à $Hr = 0,10$ en assèchement.

$V_{E} = +12 V$ pour $Hr$ élevé$, V_{E} = -12 V$ pour $Hr$ faible$,$ bascules en $0,10$ et $0,20$
$\square$

**Commentaire du correcteur.** L'enjeu est de ne pas retourner le cycle par erreur : la relation
$Hr \mapsto V_{B}$ est croissante (double décroissance : $R$ en $Hr$, puis $V_{B}$ en $R$), donc le graphe garde
la même orientation que celui de la question 25. Il faut le dire explicitement — « la composée de
deux fonctions décroissantes est croissante » — et non l'espérer. L'énoncé demande d'identifier « en
particulier les valeurs de $Hr$ associées au basculement » : $0,10$ et $0,20$ doivent apparaître sur l'axe,
sans quoi le tracé est incomplet. Bonne remarque de synthèse : la largeur du cycle en humidité,
$Hr_{max} -Hr_{min} = 0,10$, est fixée par le cahier des charges agronomique, et c'est elle qui a imposé $\alpha$;
tout se tient.

**Question 30**

**Stratégie.** Raisonner par hypothèse et vérification sur les deux états possibles de la diode idéale,
pour chacune des deux valeurs de $V_{E}$.
**Rédaction.** La diode idéale a la caractéristique de la figure 7 : elle est passante ( $u_{D} = 0$) si le
courant qui la traverse dans le sens direct est positif, et bloquée ( $i = 0$) si la tension à ses bornes
dans le sens direct est négative. Elle est placée entre $E$ (anode) et $F$ (cathode), et $R_{c}$ relie $F$ à la
masse; on note $u_{D} = V_{E} - V_{F}$.

Cas $V_{E} = +V_{0} = +12$ V. Supposons la diode passante : alors $u_{D} = 0$ donc $V_{F} = V_{E} = 12$ V, et
le courant qui la traverse vaut $i = V_{F}/R_{c} = 12/R_{c} > 0$, dirigé de $E$ vers $F$, c'est-à-dire dans le sens
passant. L'hypothèse est donc cohérente.
Cas $V_{E} = -V_{0} = -12$ V. Supposons la diode bloquée : alors $i = 0$, donc aucun courant ne
traverse $R_{c}$ et $V_{F} = R_{c} \times 0 = 0$. La tension à ses bornes vaut $u_{D} = V_{E} - V_{F} = -12$ V $< 0$ : la
diode est effectivement polarisée en inverse, l'hypothèse est cohérente. (L'hypothèse « passante »
conduirait à $V = -12$ V donc $i = -12/R < 0$, contradiction.)
$\frac{F c}{V_{E} = +12 V \Rightarrow V_{F} = +12 V (diode passante); V_{E} = -12 V \Rightarrow V_{F} = 0 (diode bloquée)}$

La diode réalise donc un redressement : elle transforme le signal bipolaire $\pm12$ V en un signal $0$ ou
$+12$ V, exactement les deux niveaux qu'accepte l'électrovanne. $\square$

**Commentaire du correcteur.** L'énoncé exige « en justifiant rigoureusement votre raisonnement » : la méthode canonique est hypothèse $\rightarrow$ conséquence $\rightarrow$ vérification de la cohérence avec
la caractéristique, pour chacun des deux états. Une réponse qui affirme « la diode laisse passer les
tensions positives » sans le protocole de vérification ne vaut qu'une fraction des points. Deux détails
comptent : préciser le sens passant à partir du symbole de la figure 6 (l'anode est du côté $E$), et
remarquer que $V_{F} = 0$ dans l'état bloqué parce que $R_{c}$ ramène $F$ à la masse en l'absence de courant
— sans $R_{c}$, le potentiel $V_{F}$ serait indéterminé.

**Question 31**

**Stratégie.** Composer le résultat de la question 30 avec le cycle de la question 29, puis confronter
au cahier des charges de l'électrovanne.
**Rédaction.** En reportant $V_{E} \mapsto V_{F}$ dans le cycle de la question 29, on obtient un cycle d'hystérésis identique en abscisse, mais dont les deux niveaux sont désormais $0$ V et $+12$ V :

$V_{F}$ (V)

**arrosage coupé (vanne fermée)**
$+12$

**e ouverte)**
$\frac{arrosa cours (vann}{0,2}\frac{ge en}{0,10} Hr$

$0 0 0,30 0,40$

**Figure 8** – Tension appliquée à l'électrovanne en fonction de la teneur en eau (question 31). $V_{F} = 0$ :
vanne ouverte, le sol s'humidifie; $V_{F} = 12$ V : vanne fermée, le sol s'assèche.

Vérification du cahier des charges. Partons d'un sol humide, $Hr > 0,20$ : alors $V_{F} = 12$ V,
l'électrovanne est fermée, l'arrosage est coupé et le sol s'assèche progressivement. Quand $Hr$ franchit
$Hr_{min} = 0,10$ à la baisse, $V_{F}$ bascule à $0$ : la vanne s'ouvre, l'arrosage démarre — conformément à la
spécification « si $Hr$ passe en dessous de $Hr_{min}$, l'arrosage se déclenche ». Le sol se réhumidifie alors
jusqu'à $Hr = Hr_{max} = 0,20$, où $V_{F}$ repasse à $12$ V : la vanne se ferme et l'arrosage s'interrompt —
conformément à la seconde spécification. Le système oscille donc indéfiniment entre $Hr = 0,10$ et
$Hr = 0,20$, c'est-à-dire dans la plage agronomique visée.

L'électrovanne est correctement commandée : $Hr$ est maintenue dans $[0,10; 0,20]$
$\square$

**Commentaire du correcteur.** La « vérification » demandée n'est pas une formalité : il faut
dérouler un cycle complet en partant d'un état donné et montrer que les deux spécifications de
l'énoncé sont satisfaites, en n'oubliant pas la convention inversée de l'électrovanne (tension nulle $=$
vanne ouverte). C'est le piège logique de la question : un candidat pressé associe naturellement « 12
V » à « ça marche, donc ça arrose », et conclut à l'inverse. Il vaut la peine de conclure sur l'intérêt
de l'hystérésis : avec un comparateur simple (un seul seuil), le moindre bruit sur la mesure ferait
battre la vanne à haute fréquence autour de ce seuil, ce qui l'userait très vite et gaspillerait de l'eau;
le cycle garantit au contraire des phases d'arrosage longues, séparées par des phases de ressuyage.
C'est exactement la même logique que le vase d'expansion de la partie III, qui protège la pompe des
démarrages trop rapprochés.
## Partie II — Arroser juste où il faut

**Mise en place.** On modélise un pore par un cylindre d'axe $(O,\vec{u}_{z})$, de rayon $R = d/2 = 10 \mu$ m et
de longueur $e = 1$ mm, traversé par un écoulement stationnaire, incompressible, de champ eulérien

$\vec{v} = v(r)\vec{u}_{z}$. L'eau entre à la pression $P_{int} = P_{min} = 1,5$ bar et sort à la pression atmosphérique
$P_{0} = 1$ bar, soit $\Delta P = P_{int} - P_{0} = 0,5 bar = 5 \cdot 10^{4}$ Pa.

$\vec{u}_{r}$
$P^{int} v(r) R = 10 \mu$ m

$\vec{u}_{z}$
$O$
$P_{0}$

$e = 1$ mm

**Figure 9** – Écoulement de Poiseuille dans un pore : profil de vitesse parabolique obtenu à la question
38, nul à la paroi et maximal sur l'axe.

**Question 32**

**Stratégie.** Rappeler la définition du nombre de Reynolds comme rapport des effets inertiels aux
effets visqueux, choisir une échelle de longueur (le diamètre du pore) et une vitesse compatible avec
un écoulement goutte à goutte.
**Rédaction.** Le nombre de Reynolds compare le transport convectif de quantité de mouvement
à sa diffusion visqueuse :
$--\rightarrow$
$Re = \frac{\Vert\rho(\vec v \cdot grad)\vec v\Vert}{\Vert\eta\Delta\vec v\Vert} \sim \frac{\rho V^{2}/L}{\eta V/L^{2}} =\Rightarrow Re = \frac{\rho V L}{\eta}$

Ici la longueur caractéristique transverse est le diamètre du pore, $L = d = 20 \mu$ m. Pour la vitesse,
l'énoncé indique que l'eau sort « au goutte à goutte » : une goutte de quelques dixièmes de millimètre cube qui se forme en quelques secondes correspond à une vitesse d'ordre $V \approx 1 mm \cdot s^{-1} =$
$10^{-3} m \cdot s^{-1}$. Avec $\rho = 1,0 kg \cdot L^{-1} = 10^{3} kg \cdot m^{-3}$ et $\eta = 10^{-3}$ Pa $\cdot$ s :

$Re = \frac{10^{3} \times 10^{-3} \times 2 \cdot 10^{-5}}{10^{-3}} = 2 \cdot 10^{-5}.$

$Re \approx 2 \cdot 10^{-5} \ll 1$

$\square$

**Commentaire du correcteur.** La question est volontairement ouverte (« on choisira une valeur
raisonnable ») : ce qui est noté, c'est la justification du choix, pas la valeur. Toute vitesse entre $10^{-4}$
et $10^{-1} m \cdot s^{-1}$ mène à la même conclusion ( $Re$ très inférieur à 1) et est donc acceptable si elle est
argumentée. Il faut aussi justifier la longueur retenue : $d$, dimension transverse de l'écoulement, et
non $e$ ni la longueur du tuyau. Honnêteté nécessaire : le calcul a posteriori du champ de vitesse
(question 39) donne une vitesse débitante dans le pore $\langle v\rangle = D_{1}/(\pi R^{2}) \approx 0,6 m \cdot s^{-1}$, soit $Re \approx 12$
— toujours très en dessous de la transition turbulente ( $Re \sim 2000$), donc la conclusion « laminaire
» de la question 33 tient, mais l'écoulement n'est alors plus strictement « rampant ». Signaler cette
tension entre les deux estimations vaut mieux que de l'ignorer.

**Question 33**

**Stratégie.** Interpréter la valeur trouvée.
**Rédaction.** $Re \ll 1$ signifie que le terme convectif (inertiel) de l'équation du mouvement est
totalement négligeable devant le terme visqueux : la quantité de mouvement diffuse beaucoup plus

vite qu'elle n'est advectée. L'écoulement est donc laminaire, en régime dit rampant (ou de Stokes) :
les lignes de courant sont régulières, parallèles à l'axe, sans instabilité ni tourbillon; le champ des
vitesses est entièrement déterminé par l'équilibre entre les forces de pression et les forces de viscosité.

Écoulement laminaire, dominé par la viscosité (régime rampant, $Re \ll 1)$

On est très loin de la transition vers la turbulence, qui se produit dans une conduite cylindrique
pour $Re$ de l'ordre de $2 \cdot 10^{3}$. $\square$

**Commentaire du correcteur.** Réponse en une ligne, mais deux mots-clés sont attendus : «
laminaire » et « visqueux/rampant ». Le vrai contenu est la justification par comparaison à la valeur
critique $Re_{c} \sim 2000$, valeur qu'il faut connaître. C'est aussi le moment de noter que ce résultat
légitime a posteriori le modèle de Poiseuille que l'énoncé va construire (profil parabolique, débit
proportionnel à $\Delta P$), et qu'il sera au contraire mis en défaut dans la conduite d'amenée de la partie
III (question 45) : la même eau, le même fluide, mais une géométrie mille fois plus grande.

**Question 34**

**Stratégie.** Calculer l'accélération d'une particule de fluide à partir de la dérivée particulaire du
champ eulérien donné.
**Rédaction.** L'accélération d'une particule de fluide s'obtient par la dérivée particulaire du champ
des vitesses :
$--\rightarrow$
$\vec{a} = \frac{D\vec v}{Dt} = \frac{\partial\vec v}{\partial t} +(\vec{v} \cdot grad)\vec{v}.$

$=_{\vec{0}} (_{st}\{_{a}\}_{t}\{_{io}\}_{nnaire)}$

$--\rightarrow$
Le champ étant $\vec{v} = v(r)\vec{u}_{z}$, on a $(\vec{v} \cdot grad) = v(r)\frac{\partial}{\partial z}$, et comme $v$ ne dépend pas de $z$ :

$--\rightarrow$
$(\vec{v} \cdot grad)\vec{v} = v(r)\frac{\partial}{\partial z} [v(r)\vec{u}_{z}] = \vec{0}.$

Donc $\vec{a} = \vec{0}$. Qualitativement : une particule de fluide se déplace selon $\vec{u}_{z}$ uniquement, donc son
rayon $r$ reste constant au cours du mouvement; or sa vitesse ne dépend que de $r$ : cette vitesse est
donc constante en norme et en direction.

$\vec{a} = \vec{0} :$ mouvement rectiligne uniforme de chaque particule de fluide

$\square$

**Commentaire du correcteur.** L'énoncé demande une justification qualitative : l'argument «
$r$ est constant le long d'une trajectoire, et $v$ ne dépend que de $r$ » suffit et vaut tous les points. Le
calcul de la dérivée particulaire est un bonus qui sécurise la réponse; il faut alors ne pas oublier le
terme instationnaire, nul ici par hypothèse. Piège conceptuel classique : croire que le fluide accélère
parce qu'il est « poussé » par la différence de pression. Non : les forces de pression sont exactement
compensées par les forces de viscosité, c'est tout l'objet des questions 35 à 37 — et c'est ce qui
distingue un écoulement visqueux établi d'un jet en accélération libre.

**Question 35**

**Stratégie.** Le système fermé $(K)$ suit le fluide; sa quantité de mouvement est l'intégrale de $\rho\vec{v}$
sur ses particules, toutes en mouvement rectiligne uniforme.
**Rédaction.** Le système $(K)$ est fermé : il est constitué des mêmes particules de fluide au cours
du temps. Or, d'après la question 34, chacune de ces particules a une accélération nulle, donc une

quantité de mouvement individuelle constante. Par sommation, la quantité de mouvement totale
$\vec{p}_{K} = \int\int_{(K)}\int \rho\vec{v} d\tau$ est constante :

$\frac{dp\vec_{K}}{dt} = \vec{0}$

On peut le voir autrement, ce qui est plus robuste : l'écoulement est stationnaire et incompressible,
donc le volume de contrôle cylindrique fixe (de rayon $r$, de longueur $e$) contient à chaque instant la
même distribution de vitesses, et les flux entrant et sortant de quantité de mouvement à travers les
deux sections droites sont égaux et opposés — le champ $v(r)$ étant identique en entrée et en sortie.
$\square$

**Commentaire du correcteur.** La subtilité du raisonnement lagrangien/eulérien est ici gommée
par l'énoncé, qui fait explicitement travailler sur un système fermé : il suffit donc de suivre le fluide.
La réponse attendue tient en une ligne, mais elle doit être justifiée par la question précédente (l'énoncé
le dit : « à l'aide de la question précédente ») et non affirmée. Ajouter l'argument eulérien (flux de
quantité de mouvement identiques en entrée et en sortie) montre qu'on maîtrise les deux points de
vue; c'est la formulation qui se généralise aux bilans de la partie III.

**Question 36**

**Stratégie.** Écrire le théorème de la résultante cinétique en recensant, sans les expliciter, toutes
les actions extérieures sur $(K)$.
**Rédaction.** Le théorème de la résultante cinétique appliqué au système fermé $(K)$ dans le
référentiel du laboratoire (galiléen) s'écrit

$\frac{dp\vec_{K}}{dt} = \sum\vec{F}_{ext}.$

Compte tenu de la question 35, le membre de gauche est nul. Les actions extérieures sur $(K)$ sont :
— les forces de pression exercées par le fluide amont sur la section d'entrée ( $z = 0$, pression $P_{int}$,
orientée selon $+\vec{u}_{z}$);
— les forces de pression exercées par le fluide aval sur la section de sortie ( $z = e$, pression $P_{0}$,
orientée selon $-\vec{u}_{z}$);
— les forces de pression exercées sur la surface latérale, radiales donc sans composante selon $\vec{u}_{z}$ ;
— la force de viscosité exercée par le fluide extérieur ( $r^{\prime} > r$) sur la surface latérale de $(K)$, tangentielle, dirigée selon $\vec{u}_{z}$ ;
— le poids du fluide contenu dans $(K)$ (négligé par la suite selon l'énoncé).

$\vec{0} = \vec{F}_{pression, entrée} + \vec{F}_{pression, sortie} + \vec{F}_{pression, latérale} + \vec{F}_{visc} + \vec{P}$

$\square$

**Commentaire du correcteur.** L'énoncé demande une liste, pas des expressions : la valeur de
la réponse tient à l'exhaustivité et à la précision des surfaces d'application. L'oubli le plus fréquent
est la force de pression latérale — sans conséquence ici car elle est radiale, mais il faut le dire plutôt
que de l'omettre. Le point de méthode essentiel est de bien identifier la frontière du système : $(K)$
est un cylindre de rayon $r < R$ intérieur au fluide, donc sa surface latérale est en contact avec du
fluide (d'où une force visqueuse), et non avec la paroi solide. Confondre $r$ et $R$ à ce stade rend la
question 38 incompréhensible.

**Question 37**

**Stratégie.** Interpréter chaque facteur ( $\eta dv/dr$ : contrainte tangentielle; $S$ : surface latérale),
puis déterminer le signe en raisonnant sur le sens du transfert de quantité de mouvement.

**Rédaction.** Interprétation des termes. La quantité $\eta \frac{dv}{dr}$ est la contrainte tangentielle (force par

unité de surface, en Pa) exercée par une couche de fluide sur sa voisine, en régime laminaire : c'est
la loi de Newton de la viscosité, le taux de cisaillement $dv/dr$ mesurant le glissement relatif des
couches. Le facteur $S = 2\pi re$ est l'aire de la surface latérale de $(K)$, seule surface par laquelle le
fluide extérieur peut exercer un cisaillement sur $(K)$. Le produit est donc bien une force, dirigée
selon $\vec{u}_{z}$ puisque le cisaillement s'exerce dans le sens de l'écoulement.
Signe. La vitesse est maximale sur l'axe et nulle à la paroi : $v$ est décroissante avec $r$, donc
$\frac{dv}{dr} < 0$. Physiquement, le fluide situé en $r^{\prime} > r$ est plus lent que celui de $(K)$ : il freine $(K)$, la force

de viscosité est donc dirigée selon $-\vec{u}_{z}$. Il faut donc choisir le signe $+$ :

$\vec{F}_{visc} = +\eta \frac{dv}{dr} S \vec{u}_{z}$ avec $S = 2\pi re, \frac{dv}{dr} < 0 \Rightarrow \vec{F}_{visc}$ selon $- \vec{u}_{z}$

Vérification. En reportant dans le bilan de la question 36 (poids négligé, pressions latérales radiales),
la projection sur $\vec{u}_{z}$ donne

$0 = (P_{int} - P_{0})\pi r^{2} + \eta\frac{dv}{dr} 2\pi re =\Rightarrow \frac{dv}{dr} = -\frac{r}{2\eta} \times \frac{P_{int} - P_{0}}{e},$

ce qui est exactement l'équation fournie par l'énoncé : le choix du signe $+$ est confirmé. $\square$

**Commentaire du correcteur.** La question a deux volets et le second (le signe) est celui qui
départage. Deux façons de conclure, toutes deux acceptables et qu'il est bon de donner ensemble : le
raisonnement physique (« l'extérieur est plus lent, donc il freine ») et la vérification par cohérence
avec l'équation admise par l'énoncé. La première seule est un peu courte, la seconde seule est un
raisonnement circulaire; ensemble elles sont imparables. Attention à l'expression de $S$ : c'est $2\pi re$
— surface latérale d'un cylindre de rayon $r$ (le rayon du système, variable) et de longueur $e$ —, et
non $2\pi Re$ ni $\pi r^{2}$.

**Question 38**

**Stratégie.** Intégrer l'équation différentielle fournie en $r$, la condition aux limites étant l'adhérence
à la paroi.
**Rédaction.** Condition aux limites. Le fluide est visqueux : il adhère à la paroi solide du pore.
La condition de non-glissement impose donc

$v(R) = 0.$

Intégration. En intégrant $\frac{dv}{dr} = -\frac{r}{2\eta} \cdot \frac{P_{int} - P_{0}}{e}$ :

$v(r) = -\frac{P_{int} - P_{0}}{2\eta e} \cdot \frac{r^{2}}{2} + cte = -\frac{(P_{int} - P_{0})}{4\eta e}r^{2} + cte,$

et la constante est fixée par $v(R) = 0$ :

$v(r) = \frac{P_{int} - P_{0}}{4\eta e} \bigl(R^{2} - r^{2}\bigr)$

Le profil est parabolique (écoulement de Poiseuille), maximal sur l'axe où $v(0) = (P_{int}-P_{0})R^{2}/(4\eta e)$,
nul à la paroi, et dirigé selon $+\vec{u}_{z}$ puisque $P_{int} > P_{0}$ : l'eau sort bien du tuyau. Numériquement,
$v(0) = 5 \cdot 10^{4} \times (10^{-5})^{2}/(4 \times 10^{-3} \times 10^{-3}) = 1,25 m \cdot s^{-1}$. $\square$

**Commentaire du correcteur.** Deux points de vigilance. D'abord la condition aux limites : il
faut la nommer (adhérence, non-glissement, propriété d'un fluide visqueux réel) et non se contenter de « $v(R) = 0$ ». Une condition « $v$ finie en $r = 0$ » est ici inutile puisque l'intégration ne

fait pas apparaître de logarithme, mais l'invoquer n'est pas une faute. Ensuite l'homogénéité :
$[\Delta P R^{2}/(\eta e)] = Pa \cdot m^{2}/(Pa \cdot s \cdot m) = m \cdot s^{-1}$ — le contrôle est immédiat et doit figurer. Enfin,
il faut commenter la forme du profil (parabolique, dit « de Poiseuille ») : c'est un résultat structurant, réutilisé dans toutes les études de microfluidique.

**Question 39**

**Stratégie.** Intégrer le champ de vitesse sur la section du pore en découpant en couronnes élémentaires $dS = 2\pi r dr$.
**Rédaction.** Le débit volumique à travers une section droite du pore vaut

$D_{1} = \int_{section}\int \vec{v} \cdot d\vec{S} = \int_{0}^{R} v(r)2\pi r dr = \frac{2\pi(P_{int} - P_{0})}{4\eta e} \int_{0}^{R}(R^{2} - r^{2})r dr.$

Or $\int_{0}^{R}(R^{2}r - r^{3})dr = \frac{R^{4}}{2} - \frac{R^{4}}{4} = \frac{R^{4}}{4}$, d'où

$4 4$
$D_{1} = \frac{\pi(P_{int} - P_{0})R}{8\eta e} = \frac{\pi(P_{int} - P_{0})d}{128\eta e}$

C'est la loi de Hagen-Poiseuille. Application numérique avec $R = 10^{-5}$ m, $P_{int} - P_{0} = 1,5 - 1,0 =$
$0,5 bar = 5 \cdot 10^{4}$ Pa, $\eta = 10^{-3}$ Pa $\cdot$ s, $e = 10^{-3}$ m :

$D_{1} = \frac{\pi \times 5 \cdot 10^{4} \times 10^{-20}}{8 \times 10^{-3} \times 10^{-3}} = \frac{\pi \times 5 \cdot 10^{-16}}{8 \cdot 10^{-6}} \approx 2,0 \cdot 10^{-10} m^{3} \cdot s^{-1}.$

$D_{1} \approx 2,0 \cdot 10^{-10} m^{3} \cdot s^{-1} \approx 1,2 \cdot 10^{-5} L \cdot min^{-1}$

$\square$

**Commentaire du correcteur.** La dépendance en $R^{4}$ est le résultat physique à retenir et à
commenter : doubler le diamètre d'un pore multiplie son débit par 16, ce qui rend le débit total
extrêmement sensible à la régularité du perçage. Deux erreurs de calcul guettent : oublier le facteur
$2\pi r$ dans l'élément de surface (et intégrer $v(r)dr$), ce qui donne un $R^{3}$ faux; et confondre $R$ et $d$ dans
l'application numérique, d'où un facteur $16$. Sur la valeur de $\Delta P$, l'énoncé n'est pas parfaitement
explicite : si l'on comprend $P_{int} = 1,5$ bar comme une pression relative, alors $\Delta P = 1,5 \cdot 10^{5}$ Pa et
$D_{1} \approx 5,9 \cdot 10^{-10} m^{3} \cdot s^{-1}$ ; il est bon de préciser la convention retenue (ici pression absolue) plutôt
que de laisser planer le doute.

**Question 40**

**Stratégie.** Le débit linéique est le produit du débit d'un pore par le nombre de pores par mètre.
**Rédaction.** Si le tuyau porte $n_{t}$ pores par mètre de longueur, tous identiques et soumis à la
même différence de pression, le débit par mètre de tuyau vaut $D_{lin} = n_{t} D_{1}$, d'où

$n_{t} = \frac{D_{lin}}{D_{1}} = \frac{128\eta eD_{lin}}{\pi (P_{int} - P_{0})d^{4}}$

Application numérique : $D_{lin} = 6,0 L \cdot min^{-1} \cdot m^{-1} = \frac{6,0 \times 10^{-3}}{60} = 1,0 \cdot 10^{-4} m^{3} \cdot s^{-1} \cdot m^{-1}$, donc

$n_{t} = \frac{1,0 \cdot 10^{-4}}{2,0 \cdot 10^{-10}} \approx 5,1 \cdot 10^{5} m^{-1}.$

$n_{t} \approx 5 \cdot 10^{5} pores \cdot m^{-1}$

$\square$

**Commentaire du correcteur.** La conversion d'unités est ici la principale source d'erreur :
$6 L \cdot min^{-1} \cdot m^{-1}$ vaut $10^{-4} m^{3} \cdot s^{-1} \cdot m^{-1}$ (diviser par $10^{3}$ pour les litres, par $60$ pour les minutes);
l'énoncé rappelle qu'un résultat sans unité correcte n'est pas comptabilisé. Il faut ensuite critiquer
le résultat, ce que les meilleures copies font spontanément : $5 \cdot 10^{5}$ pores par mètre signifie un pore
tous les $2 \mu$ m, alors que chaque pore mesure $20 \mu$ m de diamètre — les pores se recouvriraient dix
fois. Le modèle atteint donc sa limite : un tuyau « micro-poreux » réel n'est pas une paroi percée
de canaux cylindriques indépendants mais un milieu poreux, dont la perméabilité effective est bien
supérieure à celle que prédit Poiseuille appliqué pore par pore; il faudrait aussi tenir compte de la
tension superficielle (pression de Laplace $2\gamma/R \approx 1,4\cdot10^{4}$ Pa pour $\gamma = 72 mN \cdot m^{-1}$, non négligeable
devant $\Delta P$), qui s'oppose à la formation des gouttes. Signaler cette incohérence, sans la masquer,
est exactement ce qu'attend une épreuve de modélisation.
## Partie III — Dimensionnement du système de pompage

**1. Choix de la pompe**

**Données et conventions.** Puits de section $S = 1 m^{2}$, surface libre $A_{0}$ à la profondeur $h = 25$ m
sous le sol, point $A$ à $h + h^{\prime} = 28$ m. Conduite de diamètre $\delta = 100$ mm, longueur $\ell = 100$ m. Débit
imposé $D_{p} = 1000 L \cdot min^{-1} = \frac{1,0}{60} m^{3} \cdot s^{-1} \approx 1,67 \cdot 10^{-2} m^{3} \cdot s^{-1}$. Pression maximale dans le vase

$P_{max} = 6$ bar $= 6 \cdot 10^{5}$ Pa. On prendra $g = 9,81 m \cdot s^{-2}$, $\rho = 10^{3} kg \cdot m^{-3}$ et $P_{0} = 1,0$ bar.

**Question 41**

**Stratégie.** Définir la vitesse débitante comme la vitesse uniforme fictive qui donnerait le même
débit à travers la section, puis appliquer.
**Rédaction.** Définition. La vitesse débitante $v$ à travers une section droite $\Sigma$ d'aire $\Sigma$ est la
vitesse uniforme qui transporterait le même débit volumique :

$D_{p} = \int_{\Sigma}\int \vec{v} \cdot d\vec{S} \equiv v \Sigma =\Rightarrow v = \frac{D_{p}}{\Sigma}.$

C'est donc la moyenne spatiale de la composante normale de la vitesse sur la section.
Application. La conduite est cylindrique de diamètre intérieur $\delta$, donc $\Sigma = \pi\delta^{2}/4$ et

$v_{B} = \frac{D_{p}}{\pi\delta^{2}/4} = \frac{4D_{p}}{\pi\delta^{2}}$

Numériquement : $\Sigma = \pi \times (0,100)^{2}/4 = 7,85 \cdot 10^{-3} m^{2}$ et

$v_{B} = \frac{1,67 \cdot 10^{-2}}{7,85 \cdot 10^{-3}} \approx 2,1 m \cdot s^{-1}.$

$v_{B} \approx 2,1 m \cdot s^{-1}$

$\square$

**Commentaire du correcteur.** L'énoncé demande d'abord de définir : une réponse qui se jette
sur $v = D/S$ sans dire ce que recouvre cette vitesse (moyenne sur la section, l'écoulement réel
n'étant pas uniforme — il est même turbulent d'après la question 45) perd la moitié de la question.
Erreurs numériques classiques : oublier le facteur 4 en confondant rayon et diamètre (on obtiendrait
$8,5 m \cdot s^{-1}$), et convertir de travers les litres par minute. Ordre de grandeur à commenter : $2 m \cdot s^{-1}$
est la vitesse usuelle de dimensionnement d'un réseau hydraulique (au-delà, le bruit et les pertes de
charge deviennent prohibitifs) — signe que les données de l'énoncé sont réalistes.

**Question 42**

**Stratégie.** Dans le montage B, la pompe est en surface : l'eau doit y parvenir par aspiration.
Écrire la statique des fluides entre la surface libre $A_{0}$ et l'entrée de la pompe et constater que la
pression y serait négative.
**Rédaction.** Considérons le montage B, où la pompe est émergée, placée au niveau du sol. Entre
la surface libre $A_{0}$ (à la pression atmosphérique $P_{0}$, à la profondeur $h = 25$ m) et le point $B$ situé
juste en amont de la pompe, au niveau du sol, la conduite n'est traversée par aucune machine : en
négligeant les termes cinétiques (question 43) et les pertes de charge, la relation de Bernoulli — ou
simplement la statique des fluides, la conduite étant remplie d'eau au repos relatif — donne

$P_{B} = P_{0} - \rho gh.$

Numériquement :

$P_{B} = 1,0 \cdot 10^{5} - 10^{3} \times 9,81 \times 25 = 1,0 \cdot 10^{5} - 2,45 \cdot 10^{5} = -1,45 \cdot 10^{5} Pa < 0.$

$P_{B} \approx -1,5 bar < 0 :$ physiquement absurde
l'eau atteindrait sa pression de vapeur saturante ( $\approx 2,3 \cdot 10^{3}$ Pa à 20řC) et se vaporiserait — c'est
Une pression absolue négative est impossible pour un liquide en écoulement : bien avant de l'atteindre,

la cavitation : la colonne se romprait, la pompe ne « verrait » que de la vapeur et désamorcerait. La
hauteur maximale d'aspiration est fixée par $\rho gh_{max} = P_{0}$, soit

$h_{max} = \frac{P_{0}}{\rho g} = \frac{1,0 \cdot 10^{5}}{10^{3} \times 9,81} \approx 10,2 m,$

très inférieure aux 25 m requis. Aucune puissance de pompe ne peut y changer quoi que ce soit :
une pompe aspirante ne fait que diminuer la pression à son entrée, et cette pression est bornée
inférieurement par zéro. Le montage B est donc à rejeter. Seul le montage A, à pompe immergée
(qui refoule l'eau au lieu de l'aspirer, en la mettant en surpression dès le fond du puits), peut
fonctionner.
Le scientifique italien qui a établi cette limite est **Evangelista Torricelli** (1608–1647), élève de
Galilée : c'est en cherchant pourquoi les pompes aspirantes des fontainiers de Florence refusaient de
monter l'eau au-delà d'une dizaine de mètres qu'il conçut, en 1643, l'expérience du tube de mercure
et mit en évidence la pression atmosphérique.

**vase vase**

$B$
$h = 25$ **m** $P^{B} = P^{0} h-=\rho g2h5$ **m**
$\approx -1,5$ **bar**
$A_{0} A$ i $m_{0}$ possible

$P$ **croissante**
**vers le haut**

**montage A (pompe immergée) montage B (pompe émergée)**

**Figure 10** – Les deux implantations possibles de la pompe. Le montage B exige d'aspirer l'eau sur
25 m, ce qui imposerait une pression absolue négative au point $B$ : seule la pompe immergée du
montage A convient.

$\square$

**Commentaire du correcteur.** La consigne « justifier avec rigueur » et l'indication « on pourra
montrer que la pression atteint des valeurs absurdes » fixent la méthode : il faut un calcul, pas une
intuition. Trois erreurs à éviter. (i) Invoquer « la pompe n'est pas assez puissante » : l'énoncé
précise « indépendamment de la puissance de la pompe », et c'est précisément le point — la limite
est thermodynamique, pas énergétique. (ii) Raisonner en pression relative, auquel cas $-1,5$ bar ne
choque plus; il faut travailler en pression absolue et le dire. (iii) Oublier la question annexe : le
nom demandé est Torricelli (et non Galilée, qui a posé le problème, ni Pascal, ni Bernoulli). Une
bonne copie mentionne en outre la cavitation, qui est le mécanisme réel de défaillance, bien avant la
pression nulle.

**Question 43**

**Stratégie.** Calculer la vitesse en $A_{0}$ par conservation du débit sur la section du puits, puis
comparer les énergies cinétique et potentielle massiques entre $A_{0}$ et $D$.
**Rédaction.** Vitesse en $A_{0}$. La surface libre du puits descend en fournissant le débit $D_{p}$ à travers
la section $S = 1 m^{2}$ :
$v_{A0} = \frac{D_{p}}{S} = \frac{1,67 \cdot 10^{-2}}{1} = 1,7 \cdot 10^{-2} m \cdot s^{-1},$

soit environ $1,7$ cm $\cdot s^{-1}$, plus de cent fois plus faible que $v_{B}$ : la section du puits étant $S/\Sigma =$
$1/7,85 \cdot 10^{-3} \approx 127$ fois plus grande que celle de la conduite, la vitesse y est $127$ fois plus petite. On
peut donc considérer que le fluide est quasiment au repos en $A_{0}$.
Comparaison des énergies massiques. Entre $A_{0}$ et $D$ (situé au niveau du sol, dans la conduite de
diamètre $\delta$, donc à la vitesse $v_{D} = v_{B}$) :

$\vert\Delta e_{c}\vert = \vert\frac{v_{D} - v_{A0}}{2}\vert \simeq \frac{v_{B}}{2} = \frac{(2,1)^{2}}{2} \approx 2,2 J \cdot kg^{-1},$
$2 2 2$

$\vert\Delta e_{p}\vert = g h = 9,81 \times 25 \approx 2,5 \cdot 10^{2} J \cdot kg^{-1}.$

$\frac{\vert\Delta e_{c}\vert}{\vert\Delta e_{p}\vert} \approx \frac{2,2}{245} \approx 0,9 \% \ll 1$

La variation d'énergie cinétique représente donc moins de $1 \%$ de la variation d'énergie potentielle :
elle est bien négligeable, conformément à ce que l'énoncé demande d'admettre pour la suite. $\square$

**Commentaire du correcteur.** La question comporte deux temps qu'il ne faut pas fusionner :
d'abord pourquoi $v_{A0}$ est négligeable (conservation du débit et rapport des sections, $127$), ensuite
la comparaison chiffrée des deux termes énergétiques. Beaucoup de copies se contentent d'affirmer
« l'énergie cinétique est négligeable » : c'est la conclusion, pas la démonstration. Le rapport $\approx 1 \%$
est également l'occasion d'une remarque de modélisation : ce petit paramètre justifie qu'on puisse
écrire la puissance de la pompe sous la forme simple de la question 44; en revanche, les pertes de
charge (non calculées ici) seraient, elles, loin d'être négligeables sur 100 m de conduite à $2 m \cdot s^{-1}$
en régime turbulent.

**Question 44**

**Stratégie.** Écrire le bilan énergétique de l'écoulement permanent entre $A_{0}$ (surface libre du puits)
et $D$ (entrée du vase), avec machine : la puissance de la pompe compense les variations d'enthalpie
massique $P/\rho$ et d'énergie potentielle.
**Rédaction.** Pour un écoulement stationnaire, incompressible et homogène, entre deux points
d'une même ligne de courant traversant une machine hydraulique, le bilan de puissance mécanique

s'écrit (pertes de charge et variation d'énergie cinétique négligées) :

$\mathcal{P} = D_{p} [(P_{D} - P_{A0}) + \rho g (z_{D} - z_{A0})],$

où $\mathcal{P}$ est la puissance mécanique fournie au fluide par la pompe. Ici $P_{A0} = P_{0}$ (surface libre en
contact avec l'atmosphère), $P_{D} = P_{max}$ (cas le plus défavorable, vase à pression maximale) et
$z_{D} - z_{A0} = h = 25$ m :
$\mathcal{P} = D_{p} [(P_{max} - P_{0}) + \rho gh]$

Application numérique :
$P_{max} - P_{0} = 6,0 \cdot 10^{5} - 1,0 \cdot 10^{5} = 5,0 \cdot 10^{5} Pa, \rho gh = 10^{3} \times 9,81 \times 25 = 2,45 \cdot 10^{5} Pa,$

$\mathcal{P} = 1,67 \cdot 10^{-2} \times \bigl(5,0 \cdot 10^{5} + 2,45 \cdot 10^{5}\bigr) = 1,67 \cdot 10^{-2} \times 7,45 \cdot 10^{5} \approx 1,2 \cdot 10^{4} W.$

$\mathcal{P} \approx 1,2 \cdot 10^{4} W = 12 kW$
$\square$

**Commentaire du correcteur.** Le point de méthode est le choix des deux points du bilan : $A_{0}$
(où la pression est connue, égale à $P_{0}$, et la vitesse négligeable) et $D$ (où la pression est imposée
par le cahier des charges). Prendre $A$ au lieu de $A_{0}$ oblige à connaître $P_{A}$, qui n'est pas donné —
c'est l'erreur d'aiguillage la plus coûteuse de la partie. Deux autres points : la dénivellation à retenir
est $h = 25$ m (de la surface libre au sol) et non $h + h^{\prime} = 28$ m, car l'eau n'a pas à être remontée
depuis le fond du puits mais depuis sa surface libre; et la pression à vaincre est la surpression
$P_{max} - P_{0}$, la pression atmosphérique agissant déjà sur la surface libre. Enfin, il est éclairant de
noter la répartition : les deux tiers de la puissance servent à mettre l'eau sous pression, un tiers à la
remonter.

**Question 45**

**Stratégie.** Reprendre la définition du nombre de Reynolds avec les grandeurs de la conduite,
comparer à la valeur critique, puis conclure sur la validité du modèle de la partie II.
**Rédaction.** Avec la vitesse débitante $v_{B} \approx 2,1 m \cdot s^{-1}$ et la longueur caractéristique $\delta = 0,100$
m :
$Re = \frac{\rho v_{B} \delta}{\eta} = \frac{10^{3} \times 2,1 \times 0,100}{10^{-3}}$

$Re \approx 2,1 \cdot 10^{5} \gg 2 \cdot 10^{3}$

L'écoulement dans la conduite d'amenée est donc franchement turbulent : les lignes de courant
fluctuent, le profil de vitesse est aplati (« bouchon ») au lieu d'être parabolique, et le transport de
quantité de mouvement est assuré par les tourbillons bien plus que par la viscosité moléculaire.
Par conséquent, le modèle de la partie II ne peut pas être réutilisé : la loi de Poiseuille (profil
parabolique, perte de charge proportionnelle au débit) suppose un écoulement laminaire, ce qui n'est
pas le cas ici. Pour évaluer les pertes de charge, il faudrait recourir à une corrélation empirique de
type Darcy–Weisbach, $\Delta P = \Lambda \frac{\ell}{\delta} \frac{\rho v^{2}}{2}$, où le coefficient $\Lambda$ se lit sur un diagramme de Moody en

fonction de $Re$ et de la rugosité relative — ce qui n'est pas demandé ici. $\square$

**Commentaire du correcteur.** Le contraste avec la question 32 est le vrai sujet de la question :
même fluide, même loi, mais $Re$ passe de $10^{-5}$ à $10^{5}$, soit dix ordres de grandeur, uniquement par
changement d'échelle géométrique et de vitesse. C'est l'illustration la plus nette du rôle des nombres
sans dimension en mécanique des fluides, et le commentaire mérite d'être fait explicitement. Sur la
forme, il faut répondre aux trois demandes : la valeur, la qualification (« turbulent »), et le verdict
sur le modèle de la partie II (« non »), avec justification. Un ordre de grandeur estimé des pertes de
charge ( $\Lambda \approx 0,02$ donne $\Delta P \approx 0,02\times1000\times2,2\cdot10^{3}/2 \approx 4,4\cdot10^{4}$ Pa, soit $0,44$ bar, à comparer aux
$7,45$ bar du bilan de la question 44 : environ $6 \%$) est un bonus apprécié, qui montre que « négliger
les pertes de charge » n'est pas anodin mais reste acceptable au stade du dimensionnement.

**Question 46**

**Stratégie.** Les deux rendements sont en cascade : la puissance électrique absorbée est la puissance utile divisée par le produit des rendements.
$\eta_{élec}$
**Rédacti** $o_{\eta}$ **n.** La chaîne de conversion est : puissance électrique $\mathcal{P}_{élec} ----\rightarrow$ puissance mécanique
**méca**
de rotation $----\rightarrow$ puissance hydraulique $\mathcal{P}$ utile au fluide. Donc

$\mathcal{P}$
$\mathcal{P} = \eta_{méca} \eta_{élec} \mathcal{P}_{élec} =\Rightarrow \mathcal{P}_{élec} =$
$\eta_{élec} \eta_{méca}$

Application numérique, avec $\eta_{élec} = \eta_{méca} = 0,70$, soit un rendement global $\eta_{tot} = 0,49 \approx 49 \%$ :

$\mathcal{P}_{élec} = \frac{1,24 \cdot 10^{4}}{0,49} \approx 2,5 \cdot 10^{4} W.$

$\mathcal{P}_{élec} \approx 25 kW$

Il faut donc installer une pompe d'environ $25$ kW électriques : moins de la moitié de l'énergie
consommée parvient effectivement à l'eau, le reste est dissipé en chaleur dans le moteur et dans la
turbine. $\square$

**Commentaire du correcteur.** L'erreur de sens est ici la seule à craindre : multiplier par les
rendements au lieu de diviser donnerait $6$ kW, c'est-à-dire moins d'énergie consommée que d'énergie
utile — absurde. Le garde-fou est de vérifier que $\mathcal{P}_{élec} > \mathcal{P}$. Il faut aussi voir que les rendements se
multiplient (conversions en série) et non s'additionnent ou se moyennent. Une remarque de synthèse
est bienvenue : $25$ kW pour irriguer 100 m de tuyau microporeux à $600 L \cdot min^{-1}$, cela représente
environ $0,7 kWh$ par mètre cube d'eau élevé et mis sous pression — un coût énergétique loin d'être
négligeable, qui rejoint le propos introductif du sujet sur la sobriété de la ressource.

**2. Vase d'expansion**

**gaz parfait,** $T_{0}$
**piston**
**gaz parfait,** $T_{0}$

**eau**
**piston**
**pompe eau pompe**

$P = P_{min}$ **:** $V_{eau} = V_{min} P = P_{max}$ **:** $V_{eau} = V_{max}$

**Figure 11** – Le vase d'expansion dans ses deux états extrêmes. Le gaz, en évolution isotherme, joue
le rôle de ressort : il stocke $\Delta V = V_{max} - V_{min}$ litres d'eau entre $P_{min}$ et $P_{max}$.

**Question 47**

**Stratégie.** Deux hypothèses distinctes à exploiter : la lenteur (quasi-staticité) et le contact
thermique avec un thermostat.
**Rédaction.** Deux conséquences, à ne pas confondre :
— Lenteur $\Rightarrow$ évolution quasi-statique. Si les compressions et détentes sont lentes devant les temps
de relaxation mécanique du gaz (temps de propagation des ondes acoustiques dans la cuve,
$\sim L/c_{son} \sim 1 m/340 m \cdot s^{-1} \approx 3$ ms, à comparer aux minutes des cycles), le gaz passe par
une suite continue d'états d'équilibre interne : sa pression et sa température y sont définies et
uniformes à chaque instant, et l'on peut appliquer l'équation d'état $PV = nRT$ à toute étape.

l'atmosphère, thermostat à $T_{0} = 20$ řC $= 293$ K. Si l'évolution est lente devant le temps ca-
— Lenteur $+$ contact thermique $\Rightarrow$ évolution isotherme. La cuve est en contact thermique avec

ractéristique de diffusion thermique à travers la paroi, les transferts thermiques ont le temps de
s'effectuer et le gaz reste à tout instant à la température de l'atmosphère : $T = T_{0} = cte$.

Évolution quasi-statique et isotherme : $P V_{gaz} = nRT_{0} = cte ($ loi de Boyle-Mariotte$)$

$\square$

**Commentaire du correcteur.** « Une réponse argumentée est attendue » : le pluriel de «
quelle(s) conséquence(s) » signale qu'il y en a deux, et une copie qui ne cite que « isotherme » n'a
répondu qu'à moitié. Le contresens à éviter absolument est d'écrire « lente donc adiabatique réversible, $PV^{\gamma} = cte$ » : c'est exactement l'inverse : rapide devant la diffusion thermique $\Rightarrow$ adiabatique;
lente avec contact thermique $\Rightarrow$ isotherme. Il est bon de justifier la lenteur par une comparaison de
temps caractéristiques, comme ci-dessus, plutôt que de la prendre pour argent comptant.

**Question 48**

**Stratégie.** Le gaz occupe le complémentaire de l'eau dans le volume total : écrire la loi de
Boyle-Mariotte entre les deux états extrêmes.
**Rédaction.** Le volume total est constant (cuve indéformable) et le piston sépare le gaz de l'eau :

$V_{gaz} = V_{tot} - V_{eau}.$

Dans l'état de pression minimale, $V_{eau} = V_{min}$ donc $V_{gaz} = V_{tot} - V_{min}$ ; dans l'état de pression
maximale, $V_{eau} = V_{max}$ donc $V_{gaz} = V_{tot} - V_{max}$. L'évolution étant isotherme (question 47), la loi de
Boyle-Mariotte donne
$P_{min} (V_{tot} - V_{min}) = P_{max} (V_{tot} - V_{max}),$

soit, avec $\alpha = P_{min}/P_{max}$ :

$V_{tot} - V_{max} = \alpha(V_{tot} - V_{min}) =\Rightarrow V_{max} = V_{tot} - \alpha(V_{tot} - V_{min}).$

D'où
$\Delta V = V_{max} - V_{min} = V_{tot} - \alpha V_{tot} + \alpha V_{min} - V_{min},$

$\Delta V = (1 - \alpha)(V_{tot} - V_{min})$ avec $\alpha = \frac{P_{min}}{P_{max}}$

On vérifie la cohérence : $\alpha = 1,5/6 = 0,25 < 1$ donc $\Delta V > 0$; et si le réservoir était initialement
plein d'eau ( $V_{min} = V_{tot}$), il n'y aurait pas de gaz et $\Delta V = 0$ : aucun stockage possible, ce qui est
bien le comportement attendu d'un liquide incompressible. $\square$

**Commentaire du correcteur.** Le seul risque est de se tromper d'état : le volume d'eau est
maximal quand la pression est maximale, donc le volume de gaz y est minimal — l'énoncé le dit,
encore faut-il le traduire correctement dans Boyle-Mariotte. La vérification limite $V_{min} = V_{tot} \Rightarrow$
$\Delta V = 0$ ne coûte rien et sécurise le résultat. Noter aussi que la réponse ne dépend que du rapport
des pressions, et non de leurs valeurs : c'est la signature d'une évolution isotherme d'un gaz parfait,
et cela indique déjà comment maximiser $\Delta V$ à la question suivante.

**Question 49**

**Stratégie.** Maximiser $\Delta V$ sur $V_{min}$, puis appliquer l'équation d'état au gaz dans l'état correspondant.

**Rédaction.** Optimisation. D'après la question 48, $\Delta V = (1 - \alpha)(V_{tot} - V_{min})$ est une fonction
strictement décroissante de $V_{min}$ : $\Delta V$ est donc maximal pour $V_{min} = 0$, c'est-à-dire lorsque le vase
est entièrement rempli de gaz à la pression $P_{min}$. Alors

$\bigl( \bigr) 3 3$
$\Delta V_{max} = (1 - \alpha)V_{tot} = 1 - \frac{1,5}{6} \times 2000 L = 0,75 \times 2000 = 1,5 \cdot 10 L = 1,5 m .$

Quantité de matière. Dans ces conditions, le gaz occupe tout le volume $V_{tot}$ à la pression $P_{min}$
et à la température $T_{0}$ ; l'équation d'état des gaz parfaits donne

$n_{gaz} = \frac{P_{min} V_{tot}}{RT_{0}}$

Application numérique avec $P_{min} = 1,5 \cdot 10^{5}$ Pa, $V_{tot} = 2,0 m^{3}$, $R = 8 J \cdot mol^{-1} \cdot K^{-1}$ et $T_{0} = 293$
K :
$n_{gaz} = \frac{1,5 \cdot 10^{5} \times 2,0}{8 \times 293} = \frac{3,0 \cdot 10^{5}}{2,34 \cdot 10^{3}} \approx 1,3 \cdot 10^{2} mol.$

$n_{gaz} \approx 1,3 \cdot 10^{2} mol ($ soit $\approx 3,7 kg d^{\prime}air), \Delta V_{max} = 1,5 \cdot 10^{3} L$

$\square$

**Commentaire du correcteur.** L'optimisation est immédiate mais doit être énoncée : $\Delta V$
décroît avec $V_{min}$, donc l'optimum est $V_{min} = 0$. Vient ensuite le choix, décisif, de l'état auquel on
applique $PV = nRT$ : il faut prendre le couple cohérent $(P_{min},V_{tot})$ — appliquer l'équation avec
$P_{max}$ et $V_{tot}$ serait une faute, puisqu'à $P_{max}$ le gaz n'occupe plus que $V_{tot} - \Delta V = 500$ L (contrôle :
$6\cdot10^{5}\times0,5 = 3,0\cdot10^{5}$, identique au produit précédent — Boyle-Mariotte est bien vérifiée). Attention
enfin à convertir litres en mètres cubes et degrés Celsius en kelvins : ce sont les deux fautes d'unité
les plus fréquentes de la question, et l'énoncé rappelle qu'elles ne pardonnent pas.

**Question 50**

**Stratégie.** Faire un bilan de volume d'eau sur le vase, réservoir alimenté par la pompe ( $D_{p}$) et
vidé par le réseau ( $D_{arr} = LD_{lin}$), pendant chacune des deux phases du cycle.
**Rédaction.** Débit d'arrosage. Le réseau comporte $L = 100$ m de tuyau microporeux de débit
linéique $D_{lin} = 6 L \cdot min^{-1} \cdot m^{-1}$ :

$D_{arr} = LD_{lin} = 100 \times 6 = 600 L \cdot min^{-1}.$

Ce soutirage est continu (l'arrosage ne s'interrompt pas), alors que la pompe fonctionne par intermittence à $D_{p} = 1000 L \cdot min^{-1}$.

Phase « pompe allumée » (durée $\tau_{1}$). Le vase reçoit $D_{p}$ et délivre $D_{arr}$ ; le volume d'eau qu'il
contient croît au débit net $D_{p} - D_{arr}$, de $V_{min}$ à $V_{max}$, soit d'une quantité $\Delta V$ :

$\tau_{1} = \frac{\Delta V}{D_{p} - D_{arr}} = \frac{1500}{1000 - 600} = \frac{1500}{400} = 3,75 min = 3 min 45 s.$

Phase « pompe éteinte » (durée $\tau_{2}$). Le vase n'est plus alimenté et se vide au débit $D_{arr}$, de $V_{max}$
à $V_{min}$ :
$\tau_{2} = \frac{\Delta V}{D_{arr}} = \frac{1500}{600} = 2,5 min = 2 min 30 s.$

$\tau_{1} = 3,75 min, \tau_{2} = 2,50 min, T_{cycle} = \tau_{1} + \tau_{2} = 6,25 min$

Confrontation aux préconisations du constructeur.

— « phase pompe allumée de 4 minutes maximum » : $\tau_{1} = 3,75 min < 4 min$ **: respecté** (avec
seulement $6 \%$ de marge);
— « durée supérieure à 6 minutes entre deux allumages successifs » : deux allumages successifs sont
séparés d'un cycle complet, $T_{cycle} = \tau_{1} + \tau_{2} = 6,25 min > 6 min$ **: respecté** (avec $4 \%$ de
marge).
Les deux préconisations sont donc satisfaites, mais de justesse : le dimensionnement est à la limite
du cahier des charges.

$V_{eau}$ (L)
$T_{cycle} = 6,25$ **min** $> 6$ **min**

$V_{max} = 1500$

**pompe ON pompe OFF**

$V^{min} = \frac{0}{0 3,75 6,25 12,5} t$ (min)

**Figure 12** – Volume d'eau stocké dans le vase d'expansion au cours du temps (question 50). Remplissage au débit net $400 L \cdot min^{-1}$, vidange au débit $600 L \cdot min^{-1}$ ; l'arrosage, lui, est continu.

$\square$

**Commentaire du correcteur.** Trois pièges se cachent dans cette dernière question. (i) Pendant
la phase « pompe allumée », l'arrosage continue : le débit de remplissage est le débit net $D_{p}-D_{arr} =$
$400 L \cdot min^{-1}$ et non $D_{p}$ ; oublier le soutirage donne $\tau_{1} = 1,5$ min et fausse toute la conclusion. (ii)
La préconisation porte sur la durée « entre deux allumages successifs », c'est-à-dire sur la période
du cycle $\tau_{1} + \tau_{2}$, et non sur $\tau_{2}$ seul : comparer $\tau_{2} = 2,5$ min à 6 min conduirait à conclure, à
tort, que le cahier des charges est violé. (iii) Le $\Delta V$ à utiliser est celui du fonctionnement optimisé
de la question 49, soit $1500$ L. Enfin, la conclusion doit être nuancée : les deux critères ne sont
vérifiés qu'avec quelques pour cent de marge, et toute évolution du réseau — allonger le tuyau
microporeux, par exemple — les ferait basculer. On peut le montrer d'un mot : pour $L = 110$ m,
$D_{arr} = 660 L \cdot min^{-1}$ donnerait $\tau_{1} = 1500/340 = 4,4 min > 4 min$, hors préconisation. C'est ce
genre de remarque de dimensionnement que le sujet, entièrement construit autour d'un cahier des
charges, appelle en conclusion.
## Bilan d'ensemble

Le sujet, très long mais très linéaire à l'intérieur de chaque partie, se caractérise par :
— une **forte proportion de questions de cours immédiatement applicables** : équation différentielle du premier ordre (Q2–Q4), invariances et symétries (Q12), équation de Poisson (Q13),
loi d'Ohm locale (Q15), ALI idéal en régimes linéaire et saturé (Q21–Q24), diode idéale (Q30),
nombre de Reynolds (Q32, Q45), loi de Boyle-Mariotte (Q47–Q49). Un candidat solide sur le
cours de PTSI/PT récolte l'essentiel des points sans virtuosité calculatoire;
— une **exigence constante de lecture graphique** (Q6, Q7, Q18) et de **tracés** (Q25, Q29, Q31),
à ne pas négliger : ces questions sont rapides et lourdement dotées, à condition d'y porter seuils,
unités et sens de parcours;
— un **fil « cahier des charges »** : presque chaque résultat numérique doit être confronté à une
spécification (plage $[Hr_{min},Hr_{max}]$, seuils de l'électrovanne, débit linéique, préconisations du
constructeur de pompe). Un résultat numérique livré sans confrontation ne répond qu'à moitié
à la question posée;

— deux **points où l'énoncé est en défaut**, qu'une bonne copie signale sans s'y enliser : la coquille
« $R_{1} = R_{5} = 1 k\Omega$ » de la question 28, et l'incohérence physique du résultat de la question 40
( $5 \cdot 10^{5}$ pores par mètre pour des pores de $20 \mu$ m). Dans les deux cas, la consigne de l'épreuve
— signaler et poursuivre en justifiant ses initiatives — est la conduite à tenir.
