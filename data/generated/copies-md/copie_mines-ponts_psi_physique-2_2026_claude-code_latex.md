# Copie — Deuxième épreuve de Physique

Concours commun Mines-Ponts, session 2026 — filière PSI
Conversion de puissance électromécanique

**Avertissement.** Ce document a été rédigé à partir du seul énoncé et du programme officiel de
physique de la filière PSI (arrêté 2021) : c'est une copie IA. Aucune statistique de réussite, aucune
attente officielle de correction et aucun barème n'y sont cités : rien de tel n'est publié pour cette
session. Les blocs « Commentaire du correcteur » signalent les pièges intrinsèques de chaque question
(hypothèses à vérifier, cas dégénérés, erreurs de calcul classiques) tels que le rédacteur les identifie,
et n'engagent que lui.

**Thème et fil directeur.** Le problème compare deux façons de convertir de la puissance électrique
en puissance mécanique : par variation de capacité (moteur électrostatique, partie I) et par variation
d'inductance (moteur à réluctance variable monophasé, parties II et III). Le même schéma revient
trois fois : on part d'une énergie stockée dans un champ ( $E_{el} = \frac{1}{2}Cu^{2}$ ou $E_{ma} = \frac{1}{2}Li^{2}$), on en dérive
le couple par rapport à la position angulaire du rotor, on constate qu'une alimentation constante
donne un couple moyen nul, et on synchronise donc une alimentation en créneaux sur les phases
où l'énergie croît. Les deux moteurs aboutissent à la même forme de puissance moyenne, $\langle P\rangle =$
$\frac{1}{2}f U^{2}\Delta C$ d'un côté, $\frac{1}{2}f I^{2}\Delta L$ de l'autre. La partie IV les met en concurrence : réécrites en fonction
du champ dans l'entrefer et du volume de celui-ci, ces deux puissances se comparent dans le rapport
$\epsilon_{0}\mu_{0}E_{a}^{2}/B_{e}^{2} = (E_{a}/cB_{e})^{2}$, et l'on montre que le facteur $10^{-4}$ défavorable à l'électrostatique à l'échelle
macroscopique s'inverse par « downsizing ».

**Note de lecture.** La partie I (questions 1 à 11) est autonome; les parties II et III (questions 12
à 28) le sont également, l'énoncé le précise. La partie IV (questions 29 à 40) ne réutilise que les deux
expressions encadrées des puissances moyennes, qui y sont rappelées : elle est donc accessible même
si l'on a buté sur les questions 15 et 16. Trois articulations structurent le sujet et méritent d'être
identifiées avant de rédiger :
— questions 5 et 17 : l'argument « couple moyen nul en alimentation continue » est strictement le
même dans les deux moteurs — il repose sur la périodicité de $C$ (resp. $L$), donc sur $\oint dC = 0$;
— questions 8, 20 et 29 : les trois questions terminales de chaque bloc demandent d'aboutir à une
e $f$ x;pression fournie. Ce sont des « montrer que » : il faut la chaîne complète $\langle\Gamma\rangle \rightarrow \langle P\rangle = \langle\Gamma\rangle\Omega \rightarrow$

— questions 34 et 38 : l'énoncé impose la méthode (théorème de l'énergie cinétique) et la question 38
renvoie explicitement à la question 34. La seule différence entre les deux est la loi d'échelle du
courant, établie en 37.
Dans tout ce document, les renvois « figure $n$ de l'énoncé » désignent les figures du sujet; les figures
tracées ici portent leur propre numérotation et sont appelées par leur légende.
Les applications numériques sont à faire « avec un seul chiffre significatif » : c'est une consigne
de l'énoncé, elle est suivie ici, et les résultats intermédiaires sont conservés non arrondis pour éviter
les dérives.

## Partie I — Moteur électrostatique à capacité variable

**Question 1**

**Rédaction.** Les armatures portent $+q$ et $-q$ ; l'armature positive est au potentiel le plus élevé.
La tension $u$ est prise en convention récepteur pour le condensateur, sa flèche pointe vers l'armature
$+q$. Entre les armatures, le champ $E\vec$ est dirigé de l'armature $+q$ vers l'armature $-q$ (des potentiels
élevés vers les potentiels bas); à l'extérieur, il est nul si l'on néglige les effets de bord.

armature $+q$

surface $S$ en regard
$d \sqrt{S} E\vec u > 0$
$d \ll$ :
effets de bord négligés

armature $-q$

**Figure 1** – Condensateur plan : charges $\pm q$, tension $u$ en convention récepteur, champ $E\vec$ uniforme
dirigé de l'armature positive vers l'armature négative.

**Commentaire du correcteur.** Trois détails se perdent sur un schéma bâclé : la flèche de $u$ doit
pointer vers l'armature positive (convention française : la pointe est au potentiel le plus haut), $E\vec$ doit
aller du $+$ vers le $-$, et le champ doit être dessiné à l'intérieur du condensateur, pas à l'extérieur
où il est nul. L'énoncé prend soin de préciser que $u$ et $q$ seront « a priori des grandeurs algébriques
» : le schéma fixe seulement les orientations, il ne présume pas des signes.

**Question 2**

**Stratégie.** La capacité se définit comme le rapport charge sur tension. Pour le champ, o $\surd$ mo-
$\frac{n}{S}$
délise chaque armature par un plan infini uniformément chargé en surface (légitime car $d \ll$ ) et
on superpose les deux champs.
**Rédaction.** Définition. Le condensateur est un système de deux conducteurs en influence totale;
la charge $q$ portée par l'armature vers laquelle pointe la flèche de $u$ est proportionnelle à $u$, et l'on
appelle capacité le coefficient de proportionnalité :

$C = \frac{q}{u}$

$C > 0$ ne dépend que de la géométrie et du milieu isolant, pas de $q$ ni de $u$.
$\sqrt{S}$
Champ. Puisque $d \ll$ , on néglige les effets de bord : la charge $q$ se répartit uniformément
sur la face interne de l'armature supérieure, avec la densité surfacique $\sigma = q/S$, et $-\sigma$ sur la face
interne de l'armature inférieure. Chaque armature est alors assimilable à un plan infini uniformément
chargé. Le champ créé par un plan infini de densité $\sigma$ est, d'après le théorème de Gauss appliqué à
un cylindre élémentaire traversant le plan et en exploitant les symétries (invariance par translation,
plan de symétrie),
$E\vec_{plan} = \frac{\sigma}{2\epsilon_{0}} \vec{n}_{sortant},$

$\vec{n}_{sortant}$ désignant la normale au plan orientée en s'éloignant de celui-ci. Par superposition :
— entre les armatures, les deux contributions sont dirigées du $+$ vers le $-$ et s'ajoutent;
— à l'extérieur, elles sont opposées et se compensent : $E\vec = \vec0$.

En notant $\vec{u}_{+\rightarrow-}$ le vecteur unitaire dirigé de l'armature $+q$ vers l'armature $-q$ :

$E\vec = \frac{\sigma}{\epsilon_{0}} \vec{u}_{+\rightarrow-} = \frac{q}{\epsilon_{0}S} \vec{u}_{+\rightarrow-}$

Capacité. La tension est la circulation de $E\vec$ de l'armature $+$ vers l'armature $-$ :

$u = V_{+} - V_{-} = \int_{+}^{-} E\vec \cdot d\vec\ell = E d = \frac{qd}{\epsilon_{0}S},$ d'où $C = \frac{q}{u} = \frac{\epsilon_{0}S}{d}$

$\square$

**Commentaire du correcteur.** L'énoncé demande explicitement de « détailler le raisonnement
» : écrire $E = \sigma/\epsilon_{0}$ sans dire d'où vient le facteur $1$ (et non $1/2$) coûte la question. Le facteur $2$ est
précisément l'objet de la superposition : un seul plan donne $\sigma/2\epsilon_{0}$, deux plans de charges opposées
donnent $\sigma/\epsilon_{0}$ entre eux et $0$ ailleurs. Autre piège : le résulta $\surd$ t $= \epsilon_{0}S/d$ ne vaut que pour un
$\frac{C}{S}$
condensateur plan sans effets de bord, ce que l'hypothèse $d \ll$ autorise — c'est à ce moment-là
qu'elle sert, il faut le dire.

**Question 3**

**Stratégie.** La capacité est proportionnelle à l'aire des surfaces conductrices en regard. Il suffit
donc de repérer les positions du rotor qui maximisent et minimisent le recouvrement angulaire entre
les quarts de disque rotoriques $(1),(2)$ et statoriques $(3),(4)$.
**Rédaction.** Sur la figure 1 de l'énoncé, à $\theta_{r} = 0$ les électrodes rotoriques $(1)$ et $(2)$ occupent
exactement les deux quadrants complémentaires de ceux occupés par les électrodes statoriques $(3)$
et $(4)$ : aucune surface n'est en regard. Lorsque $\theta_{r}$ croît, chaque quart de disque rotorique recouvre
progressivement le quart de disque statorique voisin, et le recouvrement est total pour $\theta_{r} = \pi/2$. Le
motif se reproduisant à l'identique après une rotation de $\pi$ (chaque électrode prenant la place de sa
jumelle) :
$C = C_{min}$ pour $\theta_{r} \equiv 0 [\pi], C = C_{max}$ pour $\theta_{r} \equiv \frac{\pi}{2} [\pi]$

À $\theta_{r} = \pi/2$, la surface en regard est celle des deux quarts de disque de rayon $R$, soit, en négligeant
l'angle mort $\delta \ll R$ au voisinage de l'axe,

$S_{max} = 2 \times \frac{\pi R^{2}}{4} = \frac{\pi R^{2}}{2}.$

Les électrodes rotoriques et statoriques étant séparées par la distance $d \ll R$, les effets de bord sont
négligeables et la question 2 s'applique :

$2$
$C_{max} = \frac{\epsilon_{0}S_{max}}{d} = \frac{\pi\epsilon_{0}R}{2d}$

$\square$

**Commentaire du correcteur.** Deux erreurs de facteur 2 guettent. La première : oublier qu'il
y a deux paires d'électrodes en regard, et écrire $C_{max} = \pi\epsilon_{0}R^{2}/4d$. La seconde : lire la figure à
l'envers et placer $C_{max}$ en $\theta_{r} = 0$ — la figure de gauche montre sans ambiguïté que les secteurs clairs
(rotor, repérés $1$ et $2$) et les secteurs sombres (stator, repérés $3$ et $4$) sont alors disjoints. Enfin, $C_{min}$
n'est pas nul en toute rigueur : les effets de bord et l'angle mort $\delta$ laissent subsister une capacité
résiduelle. C'est pour cela que l'énoncé la nomme et la conserve dans les expressions suivantes.

**Question 4**

**Stratégie.** La surface en regard est proportionnelle à l'angle de recouvrement, qui vaut $\theta_{r}$ par
paire d'électrodes sur $[0,\pi/2]$ : $C$ est donc affine par morceaux, en triangle.
**Rédaction.** Sur $[0,\pi/2]$, chacune des deux électrodes rotoriques recouvre l'électrode statorique
voisine sur un secteur d'angle $\theta_{r}$ : la surface en regard vaut $S(\theta_{r}) = 2 \times \frac{1}{2}R^{2}\theta_{r} = R^{2}\theta_{r}$, affine et
croissante, de $0$ à $\pi R^{2}/2$. Sur $[\pi/2,\pi]$, par symétrie, le recouvrement décroît de la même façon jusqu'à
s'annuler. En raccordant à $C_{min}$ et $C_{max}$ :

$C(\theta_{r}) = \left\{\right\}C_{min} + \frac{2}{\pi} (C_{max} - C_{min})\theta_{r}, 0 \leqslant \theta_{r} \leqslant \frac{\pi}{2},$

$\right\}\left\{C_{min} + \frac{2}{\pi} (C_{max} - C_{min})(\pi - \theta_{r}), \frac{\pi}{2} \leqslant \theta_{r} \leqslant \pi.$

La fonction $C$ est $\pi$-périodique : période $\pi$ (soit $180^{\circ}$) .

$C(\theta_{r})$ période $\pi$
$C_{max}$

$C_{min}$

$\frac{\pi}{2} \pi \frac{3\pi}{2} 2\pi \theta r$

**Figure 2** – Capacité $C(\theta_{r})$ du moteur à une paire d'électrodes : fonction triangulaire de période $\pi$,
minimale en $\theta_{r} \equiv 0[\pi]$, maximale en $\theta_{r} \equiv \pi/2[\pi]$.

$\square$

**Commentaire du correcteur.** L'erreur la plus fréquente sur ce type de tracé est d'annoncer une
période $2\pi$ : le rotor a deux électrodes diamétralement opposées, donc une rotation de $\pi$ redonne
la même configuration électrique. L'énoncé demande d'ailleurs de tracer sur $[0,2\pi]$ en précisant
la période — c'est un test. Autre point : la courbe doit être tracée avec des segments droits (la
variation est affine, pas sinusoïdale), et les deux niveaux $C_{min}$ et $C_{max}$ doivent être repérés sur l'axe
des ordonnées.

**Question 5**

**Rédaction.** L'énergie électrostatique stockée dans le condensateur s'écrit $E_{el} = \frac{1}{2}C(\theta_{r})u^{2}$. L'expression admise du couple est prise à $u$ constante, donc seul $C$ est dérivé :

$\Gamma = \frac{\partial E_{el}}{\partial\theta_{r}}\vert_{u} = \frac{1}{2} u^{2} \frac{dC}{d\theta_{r}}$

Condition « moteur ». Le régime de rotation permanent est atteint à la vitesse $\Omega = \dot{\theta}_{r}$ ; la
puissance mécanique moyenne fournie par le convertisseur vaut $\langle P_{m}\rangle = \langle\Gamma\rangle\Omega$. Pour que la machine
fournisse du travail à la charge, il faut

$\langle\Gamma\rangle =/ 0$ et de même signe que $\Omega,$ c'est-à-dire $\langle\Gamma\rangle\Omega > 0$

(en régime permanent, $\langle\Gamma\rangle$ équilibre exactement le couple résistant).

Tension constante? Si $u = U$ est constante, alors sur une période $\pi$ de $C$ :

$\langle\Gamma\rangle = \frac{U^{2}}{2} \bigl\langle\frac{dC}{d\theta_{r}}\bigr\rangle = \frac{U^{2}}{2} \cdot \frac{1}{\pi} \int_{0}^{\pi} \frac{dC}{d\theta_{r}} d\theta_{r} = \frac{U^{2}}{2\pi}\bigl[C(\pi) - C(0)\bigr] = 0$

car $C$ est $\pi$-périodique. Donc :

Non : sous tension constante le couple moyen est nul, la machine ne peut pas être un moteur.

$\square$

**Commentaire du correcteur.** La démonstration doit passer par la périodicité de $C$, pas par
une invocation vague de symétrie : c'est l'identité $\oint dC = 0$ qui donne le résultat, et elle resservira mot
pour mot à la question 17. Interprétation physique à ne pas manquer : $\Gamma$ est du signe de $dC/d\theta_{r}$, donc
le couple ramène toujours le rotor vers la position de capacité maximale — sous tension continue,
le rotor s'y bloque (ou oscille autour), il ne tourne pas. Enfin, il ne suffit pas d'exiger $\langle\Gamma\rangle =/ 0$ : un
couple moyen opposé à $\Omega$ ferait de la machine un frein (fonctionnement génératrice). La condition
porte bien sur le signe.

**Question 6**

**Stratégie.** Puisque $\Gamma$ est du signe de $dC/d\theta_{r}$, il faut n'alimenter le moteur que sur les intervalles
où $C$ croît, et le laisser hors tension quand $C$ décroît : le couple n'est alors jamais négatif.
**Rédaction.** D'après la question 4, $dC/d\theta_{r} > 0$ sur $]0,\pi/2[$ modulo $\pi$. On applique donc

$u = U$ pour $\theta_{r} \in \Bigr]k\pi, k\pi + \frac{\pi}{2}\Bigl[, u = 0$ ailleurs $(k \in \mathbb{Z})$

Sur ces intervalles, $dC/d\theta_{r} = \frac{C_{max} - C_{min}}{\pi/2} = \frac{2(C_{max} - C_{min})}{\pi}$, d'où un couple constant par mor-

ceaux :
$\Gamma(\theta_{r}) = \left\{\frac{U (C_{max} - C_{min})}{\pi}^{2}$ si $\theta_{r} \in \bigr]k\pi, k\pi + \frac{\pi}{2}\bigl[,$

$\left\{0$ si $\theta_{r} \in \bigr]k\pi + \frac{\pi}{2}, (k + 1)\pi\bigl[.$

Le couple moyen sur une période $\pi$ (le créneau occupe la moitié de la période) :

$\langle\Gamma\rangle = \frac{1}{\pi} \int_{0}^{\pi} \Gamma d\theta_{r} = \frac{1}{\pi} \cdot \frac{U (C_{max} - C_{min})}{\pi} \cdot \frac{\pi}{2} =\Rightarrow \langle\Gamma\rangle = \frac{U (C_{max} - C_{min})}{2\pi} > 0$
$2 2$

$C$
$C_{max}$

$\frac{C_{m}}{u}$
$in$
$\theta_{r}$

$U$

$\Gamma \theta r$
$\frac{U^{2}\Delta C}{\pi}$

$\langle\Gamma\rangle$

$\frac{\pi}{2} \pi \frac{3\pi}{2} 2\pi \theta r$

**Figure 3** – Diagramme synchrone du moteur électrostatique ( $\Delta C = C_{max} - C_{min}$). La tension
$U$ n'est appliquée que sur les phases où $C$ croît; le couple est alors un créneau positif de rapport
cyclique $1/2$, de valeur moyenne $U^{2}\Delta C/2\pi$.

$\square$

**Commentaire du correcteur.** Le piège est de croire qu'il faudrait une tension alternative : $\Gamma$
étant en $u^{2}$, seul le module de $u$ compte, et un créneau positif suffit. C'est un avantage décisif du
moteur à capacité (comme du moteur à réluctance de la partie II) : l'alimentation n'a pas besoin
d'être réversible en tension. Attention aussi à ne pas confondre la valeur crête du couple ( $U^{2}\Delta C/\pi$) et
sa valeur moyenne ( $U^{2}\Delta C/2\pi$) : le rapport cyclique $1/2$ divise l'une par l'autre, et c'est la moyenne
qui interviendra en question 8.

**Question 7**

**Rédaction.** La tension $u$ doit reprendre la même valeur chaque fois que le rotor retrouve la
même configuration, c'est-à-dire après une rotation de $\pi$ (période spatiale de $C$, question 4). En
régime permanent $\theta_{r} = \Omega t$, donc la période temporelle de $u$ vaut
$T = \frac{\pi}{\Omega},$ d'où $\omega = \frac{2\pi}{T} =\Rightarrow \omega = 2\Omega$

$\square$

**Commentaire du correcteur.** Le fondamental d'un créneau a la même période que le créneau
lui-même : $\omega$ est bien la pulsation associée à $T$, il n'y a pas de facteur supplémentaire à chercher
du côté de la décomposition en série de Fourier. L'erreur classique est d'écrire $\omega = \Omega$ en oubliant
que $C$ est $\pi$-périodique et non $2\pi$-périodique — c'est exactement ce que la question 4 demandait de
préciser.

**Question 8**

**Stratégie.** La puissance mécanique moyenne est le produit du couple moyen par la vitesse
angulaire; il ne reste qu'à exprimer $\Omega$ en fonction de $f$ grâce à la question 7.
**Rédaction.** La fréquence du créneau est $f = \frac{\omega}{2\pi} = \frac{2\Omega}{2\pi} = \frac{\Omega}{\pi}$, soit $\Omega = \pi f$. En régime permanent

de rotation, la vitesse est constante et la puissance mécanique moyenne développée vaut
$2$
$\langle P_{m,el}\rangle = \langle\Gamma\rangle\Omega = \frac{U (C_{max} - C_{min})}{2\pi} \times \pi f$

$\langle P_{m,el}\rangle = \frac{1}{2} f U^{2} (C_{max} - C_{min})$

$\square$

dCooint **C** têr **o** tôr **m** leeé **m** dc'r **e** hi **n** toe **t** m **a** eon **ir** ge **e** énnt **d** éii **u** etré, **c** e **o** utt **r** li **r**'lée **e** g **c**:a **t** l **e** $C$ it **u** $U$ é **r** $\langle._{2}P$ I $e_{m}$ lss $\rangle$ t'a $=$ ugni $\langle$ te $\Gamma$ d $\rangle$ é' $\Omega$ nuenjrug«sitemi,fio $f$ éne $C$ tpr $U$ aer $r_{2}$ lqauunceeo»nps:utaliasnsccaehnadcîeen $\Omega$ e— $\langle$ ( $\Gamma$ slie $\rangle$ n $\rightarrow$ ofanc $\Omega\langle$ t $\Gamma$ eu $=\Omega$ r $\rangle\pi_{\frac{1}{2}}=/f$ t $\rightarrow\langle$ r $\Gamma$ a $\rangle$ d $\langle\Omega$ u $P$ i)t $\rangle$.

qu'à chaque période le convertisseur convertit une fois l'énergie $\frac{1}{2}U^{2}\Delta C$.

**Question 9**

**Stratégie.** Multiplier le nombre de paires d'électrodes par $p$ divise par $p$ la période angulaire de
$C$, sans changer $C_{max}$ : la surface totale du rotor reste la moitié du disque. Tous les résultats des
questions 4 à 8 se transposent en remplaçant $\pi$ par $\pi/p$.
**Rédaction.** Période. Les $2p$ secteurs rotoriques d'angle $\pi/2p$ sont régulièrement espacés de $\pi/2p$ :
la configuration se reproduit à l'identique après une rotation de $2 \times \frac{\pi}{2p} = \frac{\pi}{p}$ :

la période de $C(\theta_{r})$ devient $\frac{\pi}{p}$

**Remarque.** La surface rotorique totale vaut $2p \times \frac{1}{2}R^{2}\frac{\pi}{2p} = \frac{\pi R^{2}}{2}$ : elle est indépendante de $p$. Donc
$C_{max} = \pi\epsilon_{0}R^{2}/2d$ est inchangée.

Intervalles d'alimentation. On applique $U$ là où $C$ croît, soit sur la première demi-période angulaire de chaque motif :

$u = U$ pour $\theta_{r} \in \bigr]\frac{k\pi}{p}, \frac{k\pi}{p} + \frac{\pi}{2p}\bigl[, k \in \mathbb{Z}$

Couple moyen. La pente de $C$ sur une rampe montante est $\frac{C_{max} - C_{min}}{\pi/2p} = \frac{2p(C_{max} - C_{min})}{\pi}$,

$2$
d'où un couple crête $\Gamma = \frac{pU (C_{max} - C_{min})}{\pi}$ appliqué avec le rapport cyclique $1/2$ :

$2$
$\langle\Gamma\rangle = \frac{pU (C_{max} - C_{min})}{2\pi}$

c'est-à-dire $p$ fois le couple moyen de la question 6.
Pulsation. La période angulaire étant $\pi/p$, la période temporelle vaut $T = \pi/(p\Omega)$ :

$\omega = 2p\Omega$

Puissance moyenne. Avec $f = \omega/2\pi = p\Omega/\pi$, soit $\Omega = \pi f/p$ :

$2 2$
$\langle P\rangle = \langle\Gamma\rangle\Omega = \frac{pU (C_{max} - C_{min})}{2\pi} \times \frac{\pi f}{p} =\Rightarrow \langle P\rangle = \frac{1}{2}f U (C_{max} - C_{min})$ inchangée

**période** $\pi/p$
$C$
$C_{max}$

$\frac{C_{m}}{u = U}$
$in$
$\theta_{r}$
$\frac{\pi}{2} \pi \frac{3\pi}{2} 2\pi$

**Figure 4** – Capacité $C(\theta_{r})$ pour $p = 2$ paires d'électrodes : période $\pi/p$. Les zones grisées sont les
intervalles sur lesquels la tension $U$ est appliquée.

$\square$

**Commentaire du correcteur.** La conclusion est contre-intuitive et c'est tout l'intérêt de la
question : augmenter $p$ multiplie le couple par $p$ mais ne change pas la puissance à fréquence d'alimentation donnée — car à $f$ fixée la vitesse de rotation est divisée par $p$. C'est une propriété générale
des machines polyphasées (couple $\times p$, vitesse $\div p$). Deux fautes à éviter : oublier que $C_{max}$ ne dépend
pas de $p$ (la surface rotorique totale est conservée par construction); et conclure « la puissance est
multipliée par $p$ » en gardant $\Omega$ fixée sans le dire. Si l'on choisit de raisonner à $\Omega$ constante, alors $f$
est multipliée par $p$ et la puissance aussi : les deux lectures sont correctes à condition de préciser ce
que l'on maintient constant. C'est cette impasse (à $f$ fixée) qui motive la structure multicouches de
la question 10.

**Question 10**

**Stratégie.** Il faut compter les entrefers de la structure empilée : chaque plaque rotorique est
prise en sandwich entre deux plaques statoriques, donc contribue deux condensateurs. Toutes les
plaques rotoriques sont au même potentiel, toutes les plaques statoriques aussi : les condensateurs
sont tous en parallèle.
**Rédaction.** Relation entre $C_{N}$ et $C$. L'empilement est $SRSR \cdot\cdot\cdot RS$ avec $N$ plaques rotoriques
et $N +1$ plaques statoriques : chacune des $N$ plaques rotoriques a une plaque statorique au-dessus et
une au-dessous, ce qui fait $2N$ espaces inter-plaques d'épaisseur $d$. Chacun de ces espaces constitue
un condensateur de capacité $C(\theta_{r})$ (même géométrie qu'à une couche : mêmes secteurs, même rayon
$R$, même distance $d$). Toutes les plaques du rotor sont électriquement reliées entre elles (elles sont
solidaires de l'axe conducteur) et toutes celles du stator également : les $2N$ condensateurs sont
soumis à la même tension $u$, ils sont en parallèle et leurs capacités s'ajoutent :

$C_{N}(\theta_{r}) = 2N C(\theta_{r})$

$\dot{\theta}_{r}$

stator ( $N + 1$ plaques)
rotor ( $N$ plaques)

$d$

$u$

**Figure 5** – Vue de côté du moteur multicouches (dessiné pour $N = 3$). Les $N$ plaques rotoriques
(claires) alternent avec les $N +1$ plaques statoriques (sombres) : on compte $2N$ entrefers d'épaisseur
$d$, tous soumis à la même tension $u$, donc en parallèle.

Puissance moyenne. La question 8 s'applique en remplaçant $C$ par $C_{N} = 2NC$ :

$\langle P\rangle = \frac{1}{2}f U^{2} (C_{N,max} - C_{N,min}) = 2N \times \frac{1}{2}f U^{2} (C_{max} - C_{min})$

la puissance est donc multipliée par $2N$ par rapport à la structure à une couche.
Applications numériques. Avec $R = 10$ mm $= 10^{-2}$ m, $d = 150 \mu$ m $= 1,5 \times 10^{-4}$ m, $\epsilon_{0} =$
$9 \times 10^{-12}$ USI : $2$
$C_{max} = \frac{\pi\epsilon_{0}R}{2d} = \frac{\pi \times 9 \times 10^{-12} \times 10^{-4}}{2 \times 1,5 \times 10^{-4}} = 9,4 \times 10^{-12} F,$

$-12 -10$
$\frac{C_{N,max} = 2N C_{max} = 28 \times 9,4 \times 10 \approx 3 \times 10 F}{En négligeant C devant C , avec U = 100 V, f}$

(soit environ $0,3$ nF). $N_{,min} N_{,max} = 1$ kHz et un rapport
cyclique $50\%$ — celui-là même supposé aux questions 6 et 9 :

$\langle P\rangle \approx \frac{1}{2} f U^{2} C_{N,max} = \frac{1}{2} \times 10^{3} \times (10^{2})^{2} \times 2,6 \times 10^{-10} = 1,3 \times 10^{-3} W$

$\langle P\rangle \approx 1 mW$

Commentaire demandé. La puissance est dérisoire. Le moteur mesure $2R = 2$ cm de diamètre
et, avec $29$ plaques de $300 \mu$ m séparées par $28$ entrefers de $150 \mu$ m, environ $1,3$ cm de hauteur, soit
un volume de l'ordre de $4$ c $m^{3}$ : la puissance volumique vaut $\approx 3 \times 10^{2}$ W $\cdot m^{-3}$, alors qu'un moteur
électromagnétique de même encombrement se compte en watts. Même avec $2N = 28$ entrefers en
parallèle, l'empilement ne rattrape pas cet écart — la partie IV montrera qu'il est intrinsèque, d'un
facteur $10^{-4}$. On note au passage que la vitesse de rotation correspondante, $\Omega = \pi f/p = \pi\times10^{3}/3 \approx$
$10^{3}$ rad $\cdot s^{-1}$ ( $\approx 10^{4}$ tr $\cdot$ mi $n^{-1}$), est déjà très élevée. $\square$

**Commentaire du correcteur.** Le décompte des entrefers est le seul vrai obstacle : $2N$ et non
$N$, ni $N+1$, ni $2N+1$. Le schéma 2-Oc de l'énoncé est là pour qu'on le vérifie en comptant, et l'énoncé
demande explicitement de « justifier la réponse » : il faut dire que les plaques rotoriques sont toutes
au même potentiel (contact glissant sur l'axe) et les statoriques aussi, donc que les condensateurs
sont en parallèle. Deuxième piège, sur l'AN : $R$ est un rayon en millimètres et $d$ en micromètres
— une conversion ratée donne trois ordres de grandeur d'écart. L'épaisseur des plaques ( $300 \mu$ m)
n'intervient pas dans la capacité; elle ne sert qu'à estimer l'encombrement. Enfin, « commenter »
n'est pas facultatif : l'énoncé le demande explicitement, et une réponse complète qualifie l'ordre de
grandeur obtenu au lieu de se contenter de l'encadrer.

**Question 11**

**Stratégie.** Le rotor étant isolé et flottant, il joue le rôle du point milieu de deux condensateurs
en série : celui qui le relie au premier demi-stator et celui qui le relie au second.
**Rédaction.** Schéma équivalent. Notons $A$ et $B$ les deux demi-stators, isolés l'un de l'autre, et
$Rot$ le rotor flottant. Le rotor est en influence avec $A$ (capacité $C_{A}$) et avec $B$ (capacité $C_{B}$), et n'est
relié à rien d'autre. Le dipôle vu entre $A$ et $B$ est donc l'association série de $C_{A}$ et $C_{B}$.

rotor flottant
(relié à rien)

$A B$

$C_{A} = \frac{C(\theta_{r})}{2} C_{B} = \frac{C(\theta_{r})}{2}$

$u(t)$

**Figure 6** – Schéma électrique équivalent du moteur « brushless » : deux condensateurs variables
identiques en série, le rotor flottant constituant le point milieu.

Valeur de $C_{A}$ et $C_{B}$. Dans le montage initial, les deux électrodes statoriques étaient reliées entre
elles : la capacité rotor-stator $C(\theta_{r})$ était la somme des capacités du rotor vis-à-vis de chacune d'elles.
Ici ces deux électrodes forment les deux demi-stators isolés, donc $C_{A}+C_{B} = C(\theta_{r})$. La configuration
étant invariante par rotation de $\pi$ (qui échange les rôles des deux demi-stators tout en laissant le
rotor globalement identique), les surfaces en regard sont les mêmes : $C_{A} = C_{B} = C(\theta_{r})/2$, et ce pour
toute valeur de $\theta_{r}$. D'où
$C_{éq}(\theta_{r}) = \frac{C_{A}C_{B}}{C_{A} + C_{B}} = \frac{C(\theta_{r})}{4}$

Condition sur l'amplitude. La capacité équivalente est affine en $C$ : sa variation crête à crête
vaut $(C_{max} - C_{min})/4$, et elle reste triangulaire de période $\pi$. Toute l'analyse des questions 5 à 8 se
transpose, avec $C_{éq}$ à la place de $C$ :

$\langle P^{\prime}\rangle = \frac{1}{2}f U^{\prime2} \frac{C_{max} - C_{min}}{4}.$

L'égalité avec $\langle P\rangle = \frac{1}{2}fU^{2}(C_{max} - C_{min})$ impose $U^{\prime2} = 4U^{2}$, soit

$U^{\prime} = 2U :$ il faut doubler l'amplitude de la tension en créneaux.

$\square$

**Commentaire du correcteur.** L'erreur naturelle est d'oublier l'un des deux facteurs $2$ : celui
de la mise en série ( $C_{éq} = C_{A}/2$) et $\surd$ c ui du partage du stator ( $C_{A} = C/2$). Les deux se composent
$\prime \prime \frac{el}{2}$
en $C/4$, d'où $U = 2U$ et non $U = U$. Il faut aussi justifier $C_{A} = C_{B}$ : c'est une symétrie de la
géométrie, valable à tout $\theta_{r}$, et non une approximation. Physiquement, le prix à payer pour supprimer
le contact glissant (donc l'usure et les frottements) est une tension d'alimentation doublée, donc un
champ dans l'entrefer doublé — ce qui rapproche dangereusement du claquage, comme la partie IV
le rappellera.

## Partie II — Moteur électromagnétique monophasé à inductance va-
## riable

**Question 12**

**Stratégie.** Comparer le comportement de $\Vert B\vec\Vert$ et de $\Vert H\vec \Vert$ au franchissement de l'interface fer/air :
l'un se conserve, l'autre est divisé par la perméabilité relative.
**Rédaction.** Dans un milieu ferromagnétique doux modélisé linéairement, $B\vec = \mu H\vec$ avec $\mu = \mu_{r}\mu_{0}$
et $\mu_{r} \sim 10^{3}$ à $10^{5}$. Dans l'air, $B\vec = \mu_{0}H\vec$ .

Les lignes de champ traversant l'entrefer perpendiculairement aux faces polaires, le champ y
est **normal** à l'interface. Or la composante normale de $B\vec$ se conserve à la traversée d'une interface
(conséquence de $div B\vec = 0$, ou de la conservation du flux dans un tube de champ). Donc :

$\Vert B\vec\Vert_{entrefer} \simeq \Vert B\vec\Vert_{fer}$ tandis que $\Vert H\vec \Vert_{entrefer} = \frac{\Vert B\vec\Vert}{\mu_{0}} = \mu_{r} \Vert H\vec \Vert_{fer} \gg \Vert H\vec \Vert_{fer}.$

Autrement dit : $B\vec$ a des valeurs comparables dans le fer et dans l'entrefer, et faibles dans le reste de
l'air; $H\vec$ est au contraire quasiment nul dans le fer et très intense dans le seul entrefer.

Sur la figure 5 de l'énoncé, la simulation 1 est presque entièrement claire (valeurs faibles) et ne
présente une zone sombre que dans la mince bande de l'entrefer; la simulation 2 montre au contraire
des valeurs élevées dans toute la culasse statorique et dans le rotor, avec de l'air clair entre les pôles.
Donc :
la simulation 2 représente $\Vert B\vec\Vert$ (et la simulation 1 représente $\Vert H\vec \Vert$).
$\square$

**Commentaire du correcteur.** L'énoncé exige de « justifier la réponse » : citer la continuité
de $B_{n}$ (ou la conservation du flux) et la relation constitutive $B\vec = \mu_{r}\mu_{0}H\vec$ est le cœur de la question.
Réponse fausse classique : « $B$ est grand là où les lignes de champ sont resserrées, donc dans
l'entrefer, donc c'est la simulation 1 » — l'argument du resserrement est correct mais il ne distingue
justement pas $B$ de $H$, qui sont proportionnels **dans un même milieu**. Ce qui les sépare, c'est le
**saut** au passage fer/air. Le repère de lecture donné par l'énoncé (clair = valeurs minimales, foncé =
valeurs maximales) doit être explicitement utilisé.

**Question 13**

**Stratégie.** Appliquer le théorème d'Ampère sur deux contours différents : l'un passant par les
entrefers minces, l'autre s'aventurant dans l'air loin des pôles. Ils enlacent le même courant, donc la
circulation de $H\vec$ est la même — mais elle se répartit sur des longueurs très différentes.
**Rédaction.** Le fer étant de perméabilité très grande, $H\vec = B\vec/\mu$ y est négligeable devant sa
valeur dans l'air (question 12). Considérons deux contours fermés $\mathcal{C}_{1}$ et $\mathcal{C}_{2}$ enlaçant tous deux les
deux bobinages, c'est-à-dire un courant enlacé $2Ni$ (voir question 14) :
— $\mathcal{C}_{1}$ suit le circuit magnétique et ne traverse l'air que dans les deux entrefers, sur une longueur
totale $2e$;
— $\mathcal{C}_{2}$ suit le fer puis coupe l'air en dehors des pôles, sur une longueur totale $2D$, où $D$ est la distance
typique séparant le rotor du stator hors des zones polaires, avec $D \gg e$.
Le théorème d'Ampère, $\oint H\vec \cdot d\vec\ell = I_{enlacé}$, donne dans les deux cas (la contribution du fer étant

nulle) :
$H_{entrefer} \times 2e = 2Ni$ et $H_{hors entrefer} \times 2D \simeq 2Ni,$
d'où
$B_{hors entrefer} H_{hors entrefer}$
$= \simeq \frac{e}{D} \ll 1$
$B_{entrefer} H_{entrefer}$

Le champ dans l'air en dehors des entrefers est donc négligeable. $\square$

**Remarque.** Le programme admet que « les lignes de champ sortent orthogonalement à l'interface
ildmeafnpesorsueentunenentatrnreagfvelerer»dsee:lrc'éaefitrrtaeqcutpieroonspunrriuélltaécpô(ltcuéosnacsioér)quuretesentcdceiesdtqaeunilcaepceporomnstseiintbudlieet.édLdiareefi $H$ gqu $u^{t}$ reeetle5dcedhe $B$ al $m^{n}$'é,pnaovenesctcéc $\mu$ laen $\rightarrow$ caol $\infty$ inséfi,rpqmaueri

visuellement : les lignes de champ épousent la culasse.

**Commentaire du correcteur.** La réponse « le fer canalise les lignes de champ » n'est pas
une justification tant qu'on ne dit pas pourquoi. Deux justifications sont recevables et il faut en
écrire une complètement : soit l'argument d'Ampère ci-dessus (quantitatif, il donne le rapport $e/D$),
s $\oint$ o $B$ i $\vec$ t $\cdot$ l' $d$ a $\vec\ell$ rg $=$ um $\mu_{0}$ e $I$ ntddanesruéfnramctiiloienudmesaglnigéntieqsudee—chca'emstp $H\vec$ à, $\mu e^{r}$ t $\rightarrow$ non $\infty B\vec$.,Pdioèngteladecirrécdualacttiioonn v:anuet lpeacsoéucrrainret

libre enlacé.

**Question 14**

**Stratégie.** Théorème d'Ampère sur une ligne de champ moyenne du circuit magnétique, avec
$H\vec = \vec0$ dans le fer de perméabilité infinie.

**Rédaction.** Choisissons pour contour d'Ampère une ligne de champ fermée : elle part d'un pôle
statorique, traverse le premier entrefer, parcourt le rotor, traverse le second entrefer, revient par le
second pôle et la culasse. Orientons-la dans le sens du champ.
— Courant enlacé. Ce contour traverse les deux bobinages; chacun comporte $N$ spires parcourues
par $i$, et les deux enroulements sont associés de sorte que leurs ampères-tours s'ajoutent (c'est la
condition pour créer deux pôles de polarités opposées, comme le montre la figure 4 de l'énoncé).
Donc $I_{enlacé} = 2Ni$.
— Cciirrccuullaattiioonnedsatnnsulllee.fer. $H\vec = B\vec/\mu$ avec $\mu \rightarrow +\infty$ et $B\vec$ fini : $H\vec = \vec0$, la contribution du fer à la

— Circulation dans les entrefers. Les lignes de champ y sont normales aux faces polaires (donc
parallèles au contour) et le champ y est uniforme car $e \ll R$ : chacun des deux entrefers contribue
$H_{a} e$.
Le théorème d'Ampère s'écrit alors

$\oint H\vec \cdot d\vec\ell = 2H_{a}e = 2Ni =\Rightarrow H_{a} = \frac{Ni}{e},$

et comme l'entrefer est de l'air, $B_{a} = \mu_{0}H_{a}$ :

$B_{a} = \frac{\mu_{0}Ni}{e}$

Cette valeur est la même en tout point des deux entrefers : le contour choisi est quelconque parmi les
lignes de champ, et la conservation du flux à travers l'entrefer mince ( $e \ll R$) impose $B_{a}$ identique
de part et d'autre. $\square$

**Commentaire du correcteur.** Le facteur $2$ est ici doublement piégeux : il y a $2N$ ampères-tours
enlacés et deux entrefers de longueur $e$; les deux facteurs 2 se simplifient, et c'est précisément parce
qu'ils se simplifient qu'une copie qui en oublie un seul obtient $\mu_{0}Ni/2e$ ou $2\mu_{0}Ni/e$. Il faut donc les
écrire tous les deux. Deuxième point : l'hypothèse « perméabilité infinie », donnée par l'énoncé, doit
être utilisée explicitement pour annuler la circulation dans le fer — c'est l'unique rôle qu'elle joue.
Troisième point : l'énoncé demande le champ « en un point quelconque des deux entrefers »; il faut
donc dire un mot de l'uniformité, qui repose sur $e \ll R$.

**Question 15**

**Stratégie.** L'entrefer est la zone d'air d'épaisseur $e$ comprise entre une face polaire rotorique et
une face polaire statorique en regard. Son volume vaut donc (angle de recouvrement total) $\times Re\ell$.
Tout se ramène à un calcul d'angles.
**Rédaction.** Mise en place. Plaçons les deux pôles statoriques, de largeur angulaire $\beta_{s} = \pi/2-\epsilon$,
centrés sur les directions $\pm\pi/2$ (axe vertical), et les deux pôles rotoriques, de largeur $\beta_{r} = \pi/2+2\epsilon$,
centrés sur $\theta_{r}$ et $\theta_{r} + \pi$. Un élément d'entrefer d'ouverture angulaire $d\alpha$ a pour volume $Rd\alpha \times e \times \ell$
(arc $\times$ épaisseur $\times$ longueur), et il n'existe que là où un pôle rotorique fait face à un pôle statorique.
Si $S(\theta_{r})$ désigne l'angle total de recouvrement,

$V (\theta_{r}) = S(\theta_{r})Re\ell.$

$\bigl[-_{\frac{\pi}{4}}$ C$-$ as $\epsilon\theta,_{r} \frac{\pi}{4}=+k\pi\epsilon\bigr]$ (,pleôlpesôlreostotartiqourieqsuheosruizpoénriteauurx, $\bigl[p_{\frac{\pi}{4}}$ ô $+$ le $s_{\frac{\epsilon}{2}}$ s$,$ t $a_{\frac{3\pi}{4}}$ tor$-$ i $q_{\frac{\epsilon}{2}}$ u $\bigr]$ esetvel'ritnifcéaruiexu).r L $\bigl[-$ e $p_{\frac{3\pi}{4}}$ ôl $+$ e $r_{\frac{\epsilon}{2}}$ o$,$ to$-$ r $i_{\frac{\pi}{4}}$ qu$-$ e $o_{\frac{\epsilon}{2}}$ c $\bigr]$ c.uLpees

deux recouvrements du pôle rotorique valent chacun
$\Bigl(\frac{\pi}{4} + \epsilon\Bigr) - \Bigl(\frac{\pi}{4} + \frac{\epsilon}{2}\Bigr) = \frac{\epsilon}{2},$

soit $\epsilon$ pour ce pôle, et $2\epsilon$ pour les deux pôles rotoriques :

$V_{min} = 2\epsilon Re\ell$

Seules les cornes des pôles se font face : l'entrefer se réduit à quatre minces coins d'ouverture $\epsilon/2$.
Cas $\theta_{r} = (2k + 1)\pi/2$ (pôles en vis-à-vis). Le pôle rotorique, plus large ( $\beta_{r} > \beta_{s}$), recouvre
entièrement le pôle statorique : le recouvrement vaut $\beta_{s} = \frac{\pi}{2} - \epsilon$ par pôle, soit $\pi - 2\epsilon$ au total.
Comme $\epsilon \ll 1$ rad :

$V_{max} = (\pi - 2\epsilon)Re\ell =\Rightarrow V_{max} \simeq \pi Re\ell$

c'est-à-dire la moitié de la couronne d'air d'épaisseur $e$ et de rayon $R$. $\square$

$\beta s$

entrefer

$\beta r$

$\theta_{r} = k\pi$ (non aligné) $\theta r = (2k + 1)\frac{\pi}{2}$ (aligné)

$V_{min} = 2\epsilon Re\ell V_{max} \simeq \pi Re\ell$

**Figure 7** – Allure de l'entrefer (traits épais) selon la position du rotor. À gauche, position non
alignée : seules les cornes des pôles se font face, sur $\epsilon/2$ chacune. À droite, position alignée : le pôle
statorique ( $\beta_{s} = \pi/2 - \epsilon$) est entièrement couvert par le pôle rotorique ( $\beta_{r} = \pi/2 + 2\epsilon$).

**Commentaire du correcteur.** La difficulté est purement géométrique et c'est là que se joue
la question. Trois vérifications à faire avant d'encadrer :

— le recouvrement est-il nul en position non alignée? Non : la somme des demi-largeurs vaut $(\frac{\pi}{4} +$
$\epsilon) + (\frac{\pi}{4} - \frac{\epsilon}{2}) = \frac{\pi}{2} + \frac{\epsilon}{2}$, strictement supérieure à l'écart angulaire $\frac{\pi}{2}$ entre les axes des pôles. C'est
ce petit excès qui donne $V_{min} /= 0$ — et donc $L_{min} /= 0$. Les valeurs $\beta_{r} = \pi/2+2\epsilon$ et $\beta_{s} = \pi/2-\epsilon$
ont été choisies pour cela;
— quel est le plus large des deux pôles? Le rotorique ( $\beta_{r} > \beta_{s}$), donc le recouvrement maximal vaut
$\beta_{s}$, pas $\beta_{r}$ ;
— où passe la simplification demandée? Uniquement dans $V_{max}$ : $\pi - 2\epsilon \simeq \pi$. C'est cohérent avec
l'énoncé, qui demande $V_{max}$ en fonction de $e$, $R$ et $\ell$ seulement, et $V_{min}$ en fonction de $R$, $\ell$, $e$ et
$\epsilon$.
Dernier point : l'élément de volume est $Rd\alpha \cdot e \cdot \ell$ — on utilise le rayon $R$ et non $R + e$, ce que
légitime $e \ll R$ (hypothèse $\ell \gg R \gg e$ de l'énoncé).

**Question 16**

**Stratégie.** L'inductance se définit par l'énergie magnétique. On calcule celle-ci par intégration de
la densité volumique $B^{2}/2\mu_{0}$, qui n'est non nulle que dans les entrefers : dans le fer de perméabilité
infinie la densité $B^{2}/2\mu$ tend vers zéro, et hors des entrefers le champ est négligeable (question 13).

**Rédaction.** Définition énergétique. Pour un circuit unique parcouru par $i$, l'inductance propre
$L$ est définie par
$E_{ma} = \frac{1}{2}Li^{2}$

c'est-à-dire $L = 2E_{ma}/i^{2}$, où $E_{ma}$ est l'énergie magnétique totale stockée par le système lorsqu'il est
parcouru par le courant $i$.
Calcul. L'énergie magnétique s'écrit $E_{ma} = \int\int\int \frac{B^{2}}{2\mu} d\tau$. Elle est nulle dans le fer ( $\mu \rightarrow \infty$ à $B$

fini) et négligeable dans l'air hors des entrefers (question 13). Il reste, avec $B_{a} = \mu_{0}Ni/e$ uniforme
dans les entrefers (question 14) et $V$ leur volume total (question 15) :

$E_{ma} = \frac{B_{a}}{2\mu_{0}}^{2} V = \frac{1}{2\mu_{0}} \bigl(\frac{\mu_{0}Ni}{e}\bigr)^{2} V = \frac{\mu_{0}N i}{2e^{2}}^{2 2} V.$

En identifiant à $\frac{1}{2}Li^{2}$ :
$2$
$L(\theta_{r}) = \frac{\mu_{0}N}{e^{2}} V (\theta_{r})$

L'inductance est donc proportionnelle au volume de l'entrefer. Avec les résultats de la question 15 :

$2 2 2 2$
$L_{min} = \frac{\mu_{0}N}{e^{2}} \cdot 2\epsilon Re\ell = \frac{2\mu_{0}N \epsilon R\ell}{e} L_{max} = \frac{\mu_{0}N}{e^{2}} \cdot \pi Re\ell = \frac{\pi \mu_{0}N R\ell}{e}$

Variation entre les deux extrêmes. L'angle total de recouvrement varie de façon affine avec
$\theta_{r}$ : lorsque le rotor tourne de $d\theta_{r}$, chacune des quatre zones de recouvrement gagne ou perd $d\theta_{r}$
d'ouverture. Comme $L \propto V \propto S(\theta_{r})$, l'inductance croît affinement de $L_{min}$ à $L_{max}$ quand $\theta_{r}$ passe
de $0$ à $\pi/2$, puis décroît affinement jusqu'à $L_{min}$ en $\theta_{r} = \pi$ :

$L$ est une fonction affine par morceaux (triangulaire) de $\theta_{r},$ de période $\pi$

Le recouvrement sature lorsque le pôle statorique est entièrement couvert : la courbe présente alors un
court palier au voisinage de chaque extremum. L'énoncé indique qu'en pratique, un choix convenable
de $\epsilon$ et la prise en compte des effets de bord donnent la courbe symétrique de la figure 6 de l'énoncé,
où ces deux paliers ont la même largeur $\Delta\beta \ll \beta_{r}$. $\square$

**Remarque.** Contrôle de cohérence avec la figure 6 de l'énoncé : $L_{max}/L_{min} = \pi/2\epsilon$. La lecture de
cette figure donne $L_{min} \approx 5$ mH et $L_{max} \approx 40$ mH, soit un rapport $\approx 8$ et $\epsilon \approx 0,2$ rad ( $\approx 11^{\circ}$) —
compatible avec l'hypothèse $\epsilon \ll 1$ rad, à la limite près.

**Commentaire du correcteur.** La « définition énergétique » demandée est $E_{ma} = \frac{1}{2}Li^{2}$ :
répondre $L = \Phi/i$ (définition par le flux) ne répond pas à la question posée, même si les deux
définitions coïncident ici. Le point technique est l'annulation de l'énergie dans le fer : la densité
vuoarndurtreé $B$ sq $u^{2}$ ul$/$ tea $2$ t $\mu$ dafeantusxnl.o'enEntn $B$ rfi $e^{2}$ nf$/$ e, $2$ r. $\mu$ l $a^{0}$ Édc—reirrncei'èe $B$ rse $t^{2}/$ ps $2$ oa $\mu$ ur $c_{0}$ se-qpquaueretsot $\mu$ iuotn $\rightarrow$ c(o« $\infty$ ndcuqoimur'ameiltleenàts'uavnnaenriuéelnele,'rinagldioeurcsdtoqamunecine $B$ é?ey»p)aersatplepdueflelmre eêutmnàee

réponse précise — affine par morceaux, pas « sinusoïdalement » ni « progressivement ».

**Question 17**

**Rédaction.** L'énergie magnétique vaut $E_{ma} = \frac{1}{2}L(\theta_{r})i^{2}$ et la dérivation est faite à $i$ constant :

$\Gamma = \frac{\partial E_{ma}}{\partial\theta_{r}}\vert_{i} = \frac{1}{2} i^{2} \frac{dL}{d\theta_{r}}$

Si $i = I$ est constant, alors sur une période $\pi$ de $L$ :

$\langle\Gamma\rangle = \frac{I^{2}}{2} \cdot \frac{1}{\pi} \int_{0}^{\pi} \frac{dL}{d\theta_{r}} d\theta_{r} = \frac{I^{2}}{2\pi}\bigl[L(\pi) - L(0)\bigr] = 0$

puisque $L$ est $\pi$-périodique. Donc :

Non : à courant constant, $\langle\Gamma\rangle = 0$ — pas de fonctionnement moteur.

$\square$

**Commentaire du correcteur.** C'est le décalque exact de la question 5 et il faut le dire : même
structure ( $E = \frac{1}{2}\times$ coefficient $\times$ grandeur au carré), même argument de périodicité. Interprétation
physique : le couple de réluctance tend toujours à amener le rotor vers la position d'inductance
maximale, c'est-à-dire vers l'alignement des pôles; à courant constant, le rotor s'y bloque. Erreur à
éviter : dériver aussi $i^{2}$ — l'énoncé précise que la dérivation se fait à $i$ constant, notation $\vert_{i}$.

**Question 18**

**Stratégie.** Comme en question 6, on n'alimente que sur les phases où l'énergie magnétique croît,
c'est-à-dire où $dL/d\theta_{r} > 0$. $\Bigl[ \Bigr]$
**Rédaction.** Intervalles. D'après la figure 6 de l'énoncé, $L$ croît sur $\frac{\Delta\beta}{2}, \frac{\pi}{2} - \frac{\Delta\beta}{2}$ modulo $\pi$.

On impose donc

$i = I$ pour $\theta_{r} \in \bigl[k\pi + \frac{\Delta\beta}{2}, k\pi + \frac{\pi}{2} - \frac{\Delta\beta}{2}\bigr], i = 0$ ailleurs

$2$
Sur ces intervalles $\frac{dL}{d\theta_{r}} = \frac{L_{max} - L_{min}}{\pi/2 - \Delta\beta}$, d'où un couple constant $\Gamma = \frac{I (L_{max} - L_{min})}{2(\pi/2 - \Delta\beta)}$ ; ailleurs $i = 0$

donc $\Gamma = 0$.

$\pi/2 - \Delta\beta$
$L$
$Lmax$

$L_{min}$
$\theta_{r}$
$i$
$I$

$\theta_{r}$
$\Gamma$
$\frac{I^{2}\Delta L}{2(\pi/2 - \Delta\beta)}$

$\rangle$
$\frac{\langle\Gamma}{\pi}$

$\frac{\pi}{4} \frac{\pi}{2} \frac{3\pi}{4} \theta r$

**Figure 8** – Alimentation optimale du moteur à réluctance ( $\Delta L = L_{max} - L_{min}$). Le créneau de
courant est appliqué exactement sur la rampe montante de $L$; le couple est alors un créneau positif
de largeur $\pi/2 - \Delta\beta$ sur une période $\pi$.

Couple moyen. Sur une période $\pi$ :

$\langle\Gamma\rangle = \frac{1}{\pi} \int_{0}^{\pi} \frac{i^{2}}{2} \frac{dL}{d\theta_{r}} d\theta_{r} = \frac{I^{2}}{2\pi} \int_{rampe montante}dL = \frac{I^{2}}{2\pi}\bigl(L_{max} - L_{min}\bigr)$

$2$
$\langle\Gamma\rangle = \frac{I (L_{max} - L_{min})}{2\pi}$

$\square$

**Commentaire du correcteur.** L'élégance du calcul de la moyenne tient au changement de
variable $\frac{dL}{d\theta r}d\theta_{r} = dL$ : le résultat ne dépend pas de $\Delta\beta$, alors que le couple crête, lui, en dépend.
Une copie qui multiplie « couple crête $\times$ rapport cyclique » doit trouver le même résultat, et c'est
un bon contrôle : $\frac{I^{2}\Delta L}{2(\pi/2-\Delta\beta)} \times \frac{\pi/2-\Delta\beta}{\pi} = \frac{I^{2}\Delta L}{2\pi}$. Sur le tracé, l'énoncé demande explicitement trois
courbes superposées et synchronisées : $L$, le créneau de courant et le couple. Les paliers $\Delta\beta$ doivent
y figurer, faute de quoi la largeur du créneau ( $\pi/2 - \Delta\beta$) n'a pas de sens et la question 23 devient
incompréhensible.

**Question 19**

**Rédaction.** La fonction $L$ est $\pi$-périodique en $\theta_{r}$ (question 16), donc le créneau de courant l'est
aussi. En régime permanent $\theta_{r} = \Omega t$, la période temporelle vaut $T = \pi/\Omega$ et

$\omega = \frac{2\pi}{T} = 2\Omega$

$\square$

**Commentaire du correcteur.** Réponse identique à celle de la question 7, pour la même raison :
le rotor est bipolaire, une rotation de $\pi$ ramène la même configuration magnétique. Il faut néanmoins
le rejustifier ici, la partie II étant indépendante de la partie I.

**Question 20**

**Rédaction.** La fréquence du créneau de courant est $f = \frac{\omega}{2\pi} = \frac{\Omega}{\pi}$, soit $\Omega = \pi f$. La vitesse étant

constante en régime permanent,

$2$
$\langle P_{m,ma}\rangle = \langle\Gamma\rangle\Omega = \frac{I (L_{max} - L_{min})}{2\pi} \times \pi f$

$\langle P_{m,ma}\rangle = \frac{1}{2} f I^{2} (L_{max} - L_{min})$

$\square$

**Commentaire du correcteur.** Le parallélisme formel avec la question 8 est total : $\frac{1}{2}fU^{2}\Delta C$
d'un côté, $\frac{1}{2}fI^{2}\Delta L$ de l'autre. C'est cette symétrie qui rend possible la comparaison de la partie IV,
et il vaut la peine de la souligner en une phrase : dans les deux cas, la machine convertit à chaque
période l'énergie $\frac{1}{2}U^{2}\Delta C$ ou $\frac{1}{2}I^{2}\Delta L$ emmagasinée dans le champ, une fois par période.
## Partie III — Alimentation électrique du moteur monophasé à induc-
## tance variable

**Question 21**

**Stratégie.** Loi des mailles pour le bobinage (résistance $r$ en série avec la f.é.m. induite donnée
par la loi de Faraday), puis changement de variable $t \rightarrow \theta_{r}$.

**Rédaction.** Le bobinage, en convention récepteur, est le siège d'une force électromotrice induite
$e = -\frac{d\Phi}{dt}$ (loi de Faraday), où $\Phi = L(\theta_{r})i$ est le flux propre. La loi des mailles s'écrit

$u = r i - e = r i + \frac{d\Phi}{dt} = r i + \frac{d}{dt}\Bigl[L(\theta_{r})i\Bigr].$

Ici $L$ dépend du temps par l'intermédiaire de $\theta_{r}$, et $i$ aussi :

$\frac{d}{dt}\bigl[L(\theta_{r})i\bigr] = L(\theta_{r})\frac{di}{dt} + i \frac{dL}{d\theta_{r}} \frac{d\theta_{r}}{dt} = L(\theta_{r})\frac{di}{d\theta_{r}} \frac{d\theta_{r}}{dt} + i \frac{dL}{d\theta_{r}} \frac{d\theta_{r}}{dt}.$

En posant

$\Omega = \frac{d\theta_{r}}{dt} = \dot{\theta}_{r}$ (vitesse angulaire de rotation du rotor, supposée constante en régime permanent)

il vient $\bigl( \bigr)$
$r + \Omega \frac{dL}{d\theta_{r}} i(\theta_{r}) + \Omega L(\theta_{r}) \frac{di}{d\theta_{r}} = u(\theta_{r})$

$\square$

**Commentaire du correcteur.** L'erreur qui coûte toute la partie III est d'écrire $u = ri +$
$Ldi/dt$ : c'est la loi d'une bobine à inductance constante. Ici $L$ varie, et le terme supplémentaire
$i\Omega dL/d\theta_{r}$ est précisément la force contre-électromotrice de la conversion électromécanique — c'est
lui qui porte le transfert de puissance vers l'arbre. Contrôle : en multipliant l'équation par $i$, on
obtient $ui = ri^{2} + \Omega i^{2}\frac{dL}{d\theta r} + \Omega Li\frac{di}{d\theta r}$, soit

$ui = \{r\}i\{^{2}\} + \frac{d}{dt}\Bigl(\frac{1}{2}Li^{2}\Bigr) + \frac{1}{2} i^{2} \frac{dL}{d\theta_{r}} \Omega ,$

$p^{ertes} J^{oule} s_{toc}\{_{kage} \}_{m}\{_{agné}\}_{tique} = \Gamma_{\Omega}$ **:** $\{_{puiss}\}_{a}\{_{nce m}\}_{écanique}$

bilan qui redonne bien $\Gamma = \frac{1}{2}i^{2}dL/d\theta_{r}$ de la question 17 : les deux résultats sont cohérents.

**Question 22**

**Rédaction.** Notons $K$ le point milieu de la branche $T$– $D$ et $B$ la borne basse de la source; le
moteur est branché entre $K$ et $B$, la flèche de $u$ pointant vers $K$ (convention récepteur, le courant $i$
entre par $K$).

$H$

$T$ Moteur
$i$
$K$
$U0 M$

$u$
$D$

$B$

**Figure 9** – Montage nř1 (hacheur série) redessiné avec les notations de la copie. La diode $D$ a sa
cathode côté $K$ : elle est bloquée tant que $T$ conduit et assure la roue libre dès que $T$ s'ouvre.

État de la diode. $T$ passant et idéal court-circuite $K$ sur la borne haute de la source : $V_{K} = V_{B}+U_{0}$.
La diode $D$ a son anode du côté $B$ et sa cathode du côté $K$ (c'est une diode de roue libre); sa tension
anode-cathode vaut $V_{B} - V_{K} = -U_{0} < 0$ :

$D$ est bloquée.

Tension aux bornes du moteur. $T$ étant idéal (chute de tension nulle) :

$u = U_{0}$

Signe du courant. Le transistor est unidirectionnel : il ne laisse passer le courant que de la borne
haute vers $K$, donc dans le sens de la flèche de $i$. De plus $u = U_{0} > 0$ appliqué à un dipôle inductif
initialement au repos fait croître $i$ depuis $0$. Donc

$i \geqslant 0$ et croissant : le courant est positif, conforme à l'hypothèse de l'énoncé.

Règles d'interconnexion. Elles interdisent de relier entre elles deux sources de tension différentes
(court-circuit), et d'ouvrir le circuit d'une source de courant. Ici :
— $U_{0}$ est une source de tension idéale;
— le moteur, dipôle fortement inductif, impose la continuité de son courant : il se comporte comme
une source de courant;
— $D$ étant bloquée, elle ne court-circuite pas la source.
On relie donc une source de tension à une source de courant, ce qui est licite :

Oui, les règles d'interconnexion sont respectées.

$\square$

**Commentaire du correcteur.** Le sens de la diode se lit sur la figure 7 de l'énoncé et doit être
lu : $D$ est dessinée pointe vers le haut, barre du côté du point milieu, donc cathode en haut. C'est
ce qui la bloque quand $T$ conduit — si elle était dans l'autre sens, elle court-circuiterait la source et
le montage serait inutilisable. Sur les règles d'interconnexion, l'erreur est de répondre « oui » sans
identifier quelle source est de courant : c'est la nature inductive du moteur qui le rend assimilable
à une source de courant, et c'est cette identification que la question attend. Enfin, il faut noter que
$\Gamma = \frac{1}{2}i^{2}dL/d\theta_{r}$ ne dépend pas du signe de $i$ : une alimentation unidirectionnelle suffit, c'est un atout
du moteur à réluctance.

**Question 23**

**Stratégie.** Identifier l'intervalle de $\theta_{r}$ sur lequel $T$ est passant : c'est celui de la question 18, la
rampe montante de $L$, dont la pente se lit sur la figure 6 de l'énoncé.
**Rédaction.** Justification de la pente. $T$ est commandé pour imposer le courant $I$ précisément
là où le couple est moteur, c'est-à-dire sur la rampe montante de $L$ (question 18). Sur la figure 6 de
l'énoncé, cette rampe est un segment de droite qui relie le palier bas $L_{min}$ (de largeur $\Delta\beta$, centré sur
$\theta_{r} = 0$) au palier haut $L_{max}$ (de largeur $\Delta\beta$, centré sur $\theta_{r} = \pi/2$). Elle s'étend donc de $\theta_{r} = \Delta\beta/2$ à
$\theta_{r} = \pi/2 - \Delta\beta/2$, soit sur une amplitude angulaire $\frac{\pi}{2} - \Delta\beta$, pendant que $L$ passe de $L_{min}$ à $L_{max}$ :

$\frac{dL}{d\theta_{r}} = \frac{L_{max} - L_{min}}{\pi/2 - \Delta\beta} = \lambda$ (constante sur toute la phase où $T$ est passant)

Équation différentielle. On reporte $u = U_{0}$ (question 22) et $dL/d\theta_{r} = \lambda$ dans la relation de la
question 21 :

$\bigl(r + \Omega\lambda\bigr)i(\theta_{r}) + \Omega L(\theta_{r}) \frac{di}{d\theta_{r}} = U_{0}$ avec $L(\theta_{r}) = L_{min} + \lambda\bigl(\theta_{r} - \frac{\Delta\beta}{2}\bigr).$

C'est une équation linéaire du premier ordre à coefficients non constants ( $L$ dépend de $\theta_{r}$), d'où le
recours à une résolution numérique. $\square$

**Commentaire du correcteur.** Le point à ne pas escamoter est l'origine du dénominateur
$\pi/2 - \Delta\beta$ : c'est la demi-période $\pi/2$ diminuée des deux demi-paliers $\Delta\beta/2$, un de chaque côté.
Écrire $\pi/2 - \Delta\beta/2$ ou $\pi/2 - 2\Delta\beta$ est l'erreur naturelle et elle se propage jusqu'à la question 24.
Second point : l'équation demandée doit faire intervenir $L(\theta_{r})$ et non $L_{min}$ ou $L_{max}$ — l'énoncé le
précise en listant les grandeurs attendues ( $r$, $\lambda$, $\Omega$, $L(\theta_{r})$, $U_{0}$).

**Question 24**

**Stratégie.** À l'ouverture de $T$, le courant du dipôle inductif ne peut pas s'annuler brutalement :
il doit trouver un chemin. C'est le rôle de la diode de roue libre.
**Rédaction.** État de la diode. Le moteur étant inductif, $i$ est une fonction continue du temps :
à l'ouverture de $T$, $i$ vaut encore $i(\pi/2 - \Delta\beta/2) > 0$ et doit continuer à circuler dans le même sens
( $DK$: $\rightarrow$ moteur $\rightarrow B$). Le seul chemin de retour possible est $B \rightarrow D \rightarrow K$, qui est le sens passant de

$D$ devient passante (roue libre), et $u = 0$

( $D$ idéale court-circuite le moteur : $V_{K} = V_{B}$). $\Bigl[ \Bigr]$
Valeurs successives de $dL/d\theta_{r}$. Sur l'intervalle $\frac{\pi}{2} - \frac{\Delta\beta}{2}, \pi + \frac{\Delta\beta}{2}$ , la figure 6 de l'énoncé donne

successivement :

$\left\{\right\}\left\{0$ sur $\Bigl[\Bigl[\frac{\pi}{2} - \frac{\Delta\beta}{2}, \frac{\pi}{2} + \frac{\Delta\beta}{2}\Bigr]\Bigr] (L = L_{max},$ palier haut$),$
$\frac{dL}{d\theta_{r}} = -\lambda$ sur $\Bigl[\frac{\pi}{2} + \frac{\Delta\beta}{2}, \pi - \frac{\Delta\beta}{2}\Bigr] ($ rampe descendante$),$

$\right\}\left\{0$ sur $\pi - \frac{\Delta\beta}{2}, \pi + \frac{\Delta\beta}{2} (L = L_{min},$ palier bas$).$

Équations différentielles successives. Avec $u = 0$ dans la relation de la question 21 :

(a) $\theta_{r} \in \Bigl[\frac{\pi}{2} - \frac{\Delta\beta}{2}, \frac{\pi}{2} + \frac{\Delta\beta}{2}\Bigr] : r i + \Omega L_{max}\frac{di}{d\theta_{r}} = 0,$

(b) $\theta_{r} \in \Bigl[\frac{\pi}{2} + \frac{\Delta\beta}{2},\pi - \frac{\Delta\beta}{2}\Bigr] : (r - \Omega\lambda)i + \Omega L(\theta_{r})\frac{di}{d\theta_{r}} = 0, L(\theta_{r}) = L_{max} - \lambda\Bigl(\theta_{r} - \frac{\pi}{2} - \frac{\Delta\beta}{2}\Bigr),$

(c) $\theta_{r} \in \Bigl[\pi - \frac{\Delta\beta}{2},\pi + \frac{\Delta\beta}{2}\Bigr] : r i + \Omega L_{min}\frac{di}{d\theta_{r}} = 0.$

Les phases (a) et (c) sont des décroissances exponentielles en $\theta_{r}$, de « constantes d'angle » $\Omega L_{max}/r$
et $\Omega L_{min}/r$. La phase (b) est celle où le couple devient négatif si $i$ n'est pas encore nul. $\square$

$L \frac{dL}{d\theta_{r}} = 0 \frac{dL}{d\theta_{r}} = -_{\lambda} \frac{dL}{d\theta_{r}} = 0$

(a) (b) (c)
$Lmax$

$\frac{L}{\pi}$
$min$
$\frac{\pi}{2} \theta_{r}$

$T$ ouvert, $D$ passante, $u = 0$

**Figure 10** – Les trois sous-domaines de la phase de roue libre du montage nř1 et la valeur correspondante de $dL/d\theta_{r}$.

**Commentaire du correcteur.** Trois pièges. Un : croire que le courant s'annule instantanément
à l'ouverture de $T$ — c'est impossible pour un dipôle inductif (l'énergie $\frac{1}{2}Li^{2}$ ne peut pas disparaître
en un temps nul), et c'est toute la raison d'être de la diode de roue libre. Deux : oublier le palier
bas (c) : le domaine imposé par l'énoncé va bien jusqu'à $\pi + \Delta\beta/2$, il contient donc trois sousdomaines et non deux. Trois : le signe de $(r-\Omega\lambda)$ en phase (b). Ce coefficient est plus petit que $r$ : la
décroissance du courant y est ralentie par rapport aux phases (a) et (c) — voire inversée si $\Omega\lambda > r$.
C'est la manifestation électrique du fonctionnement en génératrice : sur la rampe descendante, la
machine reçoit du travail mécanique et le convertit en énergie électrique, ce qui entretient le courant.
C'est exactement le défaut analysé aux questions 25 et 26.

**Question 25**

**Rédaction.** On lit sur la figure 8 de l'énoncé quatre régimes successifs, que l'équation de la
question 21 explique.
(i) Front de montée très raide, à la fermeture de $T$. À cet instant $i = 0$ et $L = L_{min}$, donc
l'équation de la question 23 donne
$\frac{di}{d\theta_{r}}\vert_{initial} = \frac{U_{0}}{\Omega L_{min}}.$

L'inductance est minimale : c'est la pente la plus forte de tout le cycle. La montée du courant est
donc quasi verticale.
$di/d$ ( $\theta$ ii) $=$ Pla $\bigl[$ t $U$ eau$-$. À $(r$ m $+$ es $\Omega$ u $\lambda$ re$)i\bigr]$ q$/$ u $\Omega$ e $Li(\theta$ cr$)$ oîtd,imleintueremreap $($ i $r$ d $+$ em $\Omega$ en $\lambda$ t$)i$ eatulgemceonutreanett $L$ te $($ n $\theta d_{r})$ vcerrosîtlaauvsaslie;ulraqpueanstie-
$r 0 r$
stationnaire
$i_{\infty} = \frac{U_{0}}{r + \Omega\lambda},$

d'où un plateau. Deux effets concourent à ce freinage : l'inductance qui augmente (le flux $Li$ « résiste
» à la variation) et surtout la force contre-électromotrice de conversion $\Omega\lambda i$, qui traduit la puissance
mécanique prélevée sur le circuit électrique.

(iii) Décroissance après ouverture de $T$, sur le palier $L = L_{max}$. Avec $u = 0$ et $dL/d\theta_{r} = 0$, $i$
décroît exponentiellement avec la constante d'angle $\Omega L_{max}/r$ : l'énergie magnétique ne peut plus
être évacuée que par effet Joule dans $r$, qui est petite. La décroissance est donc lente.
(iv) Décroissance encore plus lente sur la rampe descendante. Le coefficient devient $(r - \Omega\lambda)$,
inférieur à $r$ : le terme de conversion, désormais générateur, s'oppose à l'extinction du courant et
ralentit encore la décroissance. C'est pourquoi le courant met tout le secteur $[\pi/2,\pi]$ à s'annuler,
comme le montre la figure 8 de l'énoncé. $\square$

**Commentaire du correcteur.** La question demande une interprétation qualitative mais adossée à l'équation : chaque affirmation doit renvoyer à un terme de l'équation de la question 21. Il faut
au minimum opposer $L_{min}$ (montée rapide) et $L_{max}$ (descente lente), et signaler le rôle du terme
$\Omega dL/d\theta_{r}$, qui change de signe entre les deux phases. Répondre « le courant varie vite quand l'inductance est faible » sans plus est incomplet : la dissymétrie entre montée et descente vient aussi de
ce que $u$ vaut $U_{0}$ dans un cas et $0$ dans l'autre.

**Question 26**

**Rédaction.** Le défaut. Le courant ne s'annule pas assez vite après l'ouverture de $T$ : il subsiste
pendant toute la phase de rampe descendante de $L$, où $dL/d\theta_{r} = -\lambda < 0$. Le couple $\Gamma = \frac{1}{2}i^{2}dL/d\theta_{r}$
y est donc négatif : c'est un couple de freinage, parfaitement visible sur la figure 8 de l'énoncé
(créneau négatif suivi d'un retour progressif à zéro).

Défaut : un couple de freinage apparaît sur la rampe descendante de $L.$

Cause. Pendant la roue libre, la diode $D$ impose $u = 0$ aux bornes du moteur. L'énergie magnétique $\frac{1}{2}Li^{2}$ stockée ne peut alors être évacuée que par dissipation Joule dans la résistance $r$, qui est
faible : la démagnétisation est lente (constante d'angle $\Omega L/r$ grande). S'y ajoute, sur la rampe descendante, le terme $-\Omega\lambda i$ qui entretient le courant (la machine fonctionne en génératrice). Il manque
donc une tension négative capable de forcer rapidement le courant à zéro.

Cause : le montage ne peut imposer que $u = U_{0}$ ou $u = 0,$ jamais $u < 0.$

$\square$

**Commentaire du correcteur.** Deux réponses souvent proposées et incomplètes : « le rendement est mauvais à cause des pertes Joule » (vrai mais secondaire : le vrai problème est le couple
négatif) et « la diode dissipe de l'énergie » (faux : elle est idéale). Il faut relier le défaut à une
grandeur du diagramme de la figure 8 de l'énoncé — ici le créneau négatif du couple — et en donner
la cause structurelle : le montage n'est pas réversible en tension côté moteur. C'est cette analyse qui
rend la question 27 prévisible.

**Question 27**

**Stratégie.** Pour chaque phase, on détermine les potentiels des deux bornes du moteur, on en
déduit $u$, puis on teste chaque diode en supposant d'abord qu'elle est bloquée et en vérifiant le signe
de sa tension anode-cathode (ou en cherchant le chemin qu'impose la continuité de $i > 0$).
**Rédaction.** Notons $H$ et $B$ les bornes haute et basse de la source ( $V_{H} - V_{B} = U_{0}$), $A$ le point
milieu de la branche de gauche ( $T_{1}$ au-dessus, $D_{1}$ au-dessous) et $B^{\prime}$ le point milieu de la branche de
droite ( $D_{2}$ au-dessus, $T_{2}$ au-dessous). Le moteur est branché de $A$ vers $B^{\prime}$, $i > 0$ y circule de $A$ vers
$B^{\prime}$ et $u = V_{A} - V_{B}\prime$. D'après la figure 9 de l'énoncé, $D_{1}$ a sa cathode en $A$ (anode en $B$) et $D_{2}$ a son
anode en $B^{\prime}$ (cathode en $H$).

$H$

$T1$ Moteur $D2$
$i$
$U_{0} A M B^{\prime}$

$u$
$D_{1} T_{2}$

$B$

**Figure 11** – Montage nř2 (demi-pont asymétrique) : les deux branches encadrent le moteur. $T_{1}$ et
$D_{2}$ relient le moteur à la borne haute, $D_{1}$ et $T_{2}$ à la borne basse.

Phase 1 : $T_{1}$ et $T_{2}$ passants. Alors $V_{A} = V_{H}$ et $V_{B}\prime = V_{B}$, donc $u = V_{H} - V_{B} = U_{0}$. La tension
anode-cathode de $D_{1}$ vaut $V_{B} - V_{A} = -U_{0} < 0$, celle de $D_{2}$ vaut $V_{B}\prime - V_{H} = -U_{0} < 0$ : les deux
diodes sont bloquées.

Phase 1 : $u = +U_{0}, D_{1}$ bloquée$, D_{2}$ bloquée.

Phase 2 : $T_{1}$ et $T_{2}$ ouverts. Le courant $i > 0$ doit continuer à circuler de $A$ vers $B^{\prime}$ (continuité du
cleosudraenutxddainodsels'incdonudctuainsecnet).. ELellesseuiml cphoesmenint adleorrset $V$ our $=$ es $V$ t $Be^{\prime}$ t $\rightarrow V D_{\prime}=_{2}\rightarrow V H$, d $\rightarrow$ onscou $u$ r $=$ ce $V\rightarrow-B V\rightarrow D=_{1}-\rightarrow UA$. :

$A B B H B H 0$

Phase 2 : $u = -U_{0}, D_{1}$ passante$, D_{2}$ passante.

Le courant traverse la source en sens inverse : l'énergie magnétique est restituée à la source.
$A$ de: $D$ P $Dh_{1}$ avcsaoeunt3d $V$ u:i $Tt_{\prime},^{2}-$ cep $V$ aqsus $=$ ianim$-$ t,p $UT$ o $s^{1}$ e $<$ o $V$ u $0_{A}$ ve: $=$ retl.l $V$ e $L_{B}$ ee;stceotbu $V$ lr $o_{B}$ aq $\prime$ nu $=$ téeb $V$. $o_{B}$ ucplearp $T$ a $r_{2}$. $A$ D $\rightarrow$ oncm $u$ ot $=$ eu $0$ r. $\rightarrow$ La $B$ t $e^{\prime}$ n $\rightarrow$ sio $Tn^{2}$ a $\rightarrow$ no $B$ de $\rightarrow$-ca $D$ t $h^{1}$ od $\rightarrow$ e

$2 B H 0$

Phase 3 : $u = 0, D_{1}$ passante$, D_{2}$ bloquée.

$\square$

$u D_{1} D_{2}$

Phase 1 ( $T_{1}$, $T_{2}$ passants) $+U_{0}$ bloquée bloquée
Phase 2 ( $T_{1}$, $T_{2}$ ouverts) $-U_{0}$ passante passante
Phase 3 ( $T_{2}$ passant, $T_{1}$ ouvert) $0$ passante bloquée

**Commentaire du correcteur.** La méthode sûre est de partir de la continuité du courant :
$i > 0$ doit toujours trouver un chemin, et ce chemin détermine l'état des diodes; les potentiels
s'en déduisent, puis $u$. Le raisonnement inverse (deviner $u$ puis tester les diodes) conduit souvent à
oublier qu'en phase 2 les deux diodes conduisent simultanément. Deux erreurs de signe fréquentes :
annoncer $u = 0$ en phase 2 (c'est $-U_{0}$, et c'est tout l'intérêt du montage); annoncer $u = -U_{0}$ en
phase 3 (c'est $0$, la phase 3 est une roue libre). Enfin, il faut relever que la phase 2 renvoie de l'énergie
à la source : le montage est réversible en tension mais pas en courant, ce qui suffit ici puisque $i \geqslant 0$.

**Question 28**

**Rédaction.** Comparaison des évolutions de $i(\theta_{r})$. Les phases de montée sont identiques dans
les deux montages (même $u = U_{0}$, même équation qu'en 23) : même front raide, même plateau à
$i_{\infty} = U_{0}/(r + \Omega\lambda)$. La différence est entièrement dans la phase d'extinction :

— montage nř1 : $u = 0$, l'équation est $\Omega Ldi/d\theta_{r} = -(r+\Omega\frac{dL}{d\theta r})i$; la décroissance est proportionnelle

— montage nř2 : en phase 2, $u = -U_{0}$ et l'équation devient
à $i$ (exponentielle) et lente, car $r$ est faible. Sur la figure 8 de l'énoncé, le courant met tout
l'intervalle $[\pi/2,\pi]$ à s'annuler;

$\Omega L(\theta_{r})\frac{di}{d\theta_{r}} = -U_{0} - \Bigl(r + \Omega\frac{dL}{d\theta_{r}}\Bigr)i \simeq -U_{0}$ tant que $U_{0} \gg \vert r - \Omega\lambda\vert i,$

soit une décroissance quasi linéaire et rapide, pilotée par $U_{0}$ et non plus par $r$. Sur la figure 10
de l'énoncé, le courant s'annule dès la fin du palier $L = L_{max}$, aux alentours de $\theta_{r} \approx \pi/2+\Delta\beta/2$.

$L$

$\theta_{r}$
$i$
**montage n** ř **1**
**montage n** ř **2**

$\theta_{r}$
$\Gamma$

$\frac{\pi}{2} \pi \theta r$
**couple de freinage (montage n** ř **1)**

**Figure 12** – Comparaison des deux montages (gris : nř1, noir : nř2). L'extinction sous $-U_{0}$ (montage
nř2) annule le courant avant le début de la rampe descendante de $L$ : le couple de freinage disparaît.
Pourquoi le montage nř2 est plus performant. Trois raisons, toutes lisibles sur la figure 10 de

l'énoncé :
1. Suppression du couple négatif. Le courant est annulé avant le début de la rampe descendante
de $L$ : le couple est un créneau strictement positif, sans partie négative. Le couple moyen et la
puissance moyenne sont donc plus élevés, et se rapprochent de la valeur idéale $\langle\Gamma\rangle = I^{2}\Delta L/2\pi$
de la question 18.
2. Récupération de l'énergie magnétique. En phase 2, le courant traverse la source en sens inverse :
l'énergie $\frac{1}{2}L_{max}i^{2}$ n'est plus dissipée dans $r$ mais rendue à la source. Le rendement s'améliore.
3. Contrôle du courant. La disponibilité des trois niveaux $+U_{0}$, $0$ et $-U_{0}$ permet, par la phase 3
(roue libre), de réguler le courant en découpage haute fréquence autour d'une consigne, ce que le
montage nř1 ne permet pas.
Le prix à payer est un transistor et une diode supplémentaires, et une commande à trois phases. $\square$

**Commentaire du correcteur.** L'énoncé pose deux questions distinctes (comparer les courants,
puis dire en quoi le montage 2 est plus performant) : il faut y répondre séparément. La réponse «
le courant décroît plus vite » ne suffit pas; il faut dire pourquoi c'est un avantage, et le lien passe
obligatoirement par le signe de $dL/d\theta_{r}$ au moment où le courant est encore non nul. Un argument
à ne pas invoquer : « le montage 2 permet d'inverser le courant » — c'est faux, $i$ reste positif; c'est
la tension qui est réversible, pas le courant.

## Partie IV — Comparaison des deux moteurs. Lois d'échelle et «
## downsizing »

**Question 29**

**Stratégie.** Dans chaque cas, on exprime la grandeur électrique d'amplitude ( $U$ ou $I$) en fonction
du champ dans l'espace actif, puis la capacité (resp. l'inductance) maximale en fonction du volume
de cet espace; les grandeurs géométriques se simplifient.
**Rédaction.** Moteur électrostatique. Avec $C_{min} \ll C_{max}$ : $\langle P_{m,el}\rangle \simeq \frac{1}{2}fU^{2}C_{max}$. Le champ dans
le condensateur est uniforme (question 2) et vaut $E_{a} = U/d$, donc $U = E_{a}d$. Par ailleurs $C_{max} =$
$\epsilon_{0}S_{max}/d$ où $S_{max}$ est la surface maximale en regard; le volume correspondant de l'espace interarmatures est $V_{a,max} = S_{max} d$, d'où $C_{max} = \epsilon_{0}V_{a,max}/d^{2}$. Donc

$\langle P_{m,el}\rangle \simeq \frac{1}{2}f (E_{a}d)^{2} \frac{\epsilon_{0}V_{a,max}}{d^{2}} =\Rightarrow \langle P_{m,el}\rangle \simeq \frac{\epsilon_{0}}{2} f V_{a,max} E_{a}^{2}$

Moteur électromagnétique. Avec $L_{min} \ll L_{max}$ : $\langle P_{m,ma}\rangle \simeq \frac{1}{2}fI^{2}L_{max}$. D'après la question 14,
$2$
$B_{e} = \mu_{0}NI/e$, soit $I = \frac{B_{e} e}{\mu_{0}N}$ ; d'après la question 16, $L_{max} = \frac{\mu_{0}N}{e^{2}}V_{e,max}$. Donc

$2 2 2 2 2 2$
$I L_{max} = \frac{B_{e}e}{\mu^{2}N^{2}} \times \frac{\mu_{0}N V_{e,max}}{e^{2}} = \frac{B_{e} V_{e,max}}{\mu_{0}} =\Rightarrow \langle P_{m,ma}\rangle \simeq \frac{1}{2\mu_{0}} f V_{e,max} B_{e}$

$0$
$\square$

**Remarque.** Ces deux expressions se lisent immédiatement : $\frac{1}{2}\epsilon_{0}E_{a}^{2}$ et $B_{e}^{2}/2\mu_{0}$ sont les densités
volumiques d'énergie électrique et magnétique. La puissance moyenne d'un tel convertisseur est
donc, dans les deux cas, $\langle P\rangle \simeq f \times ($ énergie du champ dans le volume actif$)$ : à chaque période, la
machine convertit une fois l'énergie stockée dans l'entrefer.

**Commentaire du correcteur.** L'approximation $C_{min} \ll C_{max}$ est donnée par l'énoncé : il faut
l'utiliser explicitement et ne pas traîner $C_{max} - C_{min}$ jusqu'au bout. Le point technique est de faire
apparaître un volume : $V_{a,max} = S_{max}d$ et $V_{e,max}$ est celui de la question 15 — écrire $C = \epsilon_{0}S/d$ sans
le transformer en $\epsilon_{0}V/d^{2}$ empêche d'aboutir. Enfin la simplification de $N$ dans le cas magnétique
doit être vue : le nombre de spires disparaît, ce qui est physiquement satisfaisant (la puissance ne
dépend que du champ atteint et du volume où il règne, pas de la façon de le créer).

**Question 30**

**Rédaction.** « Mêmes dimensions » signifie $V_{a,max} = V_{e,max}$ ; à même fréquence $f$, l'égalité des
puissances s'écrit
$2 2$
$\frac{\epsilon_{0}}{2}E_{a} = \frac{B_{e}}{2\mu_{0}} =\Rightarrow E_{a} = \surd\frac{B}{\epsilon \mu}_{\frac{e}{0 0}} = cB_{e},$

puisque $\epsilon_{0}\mu_{0} = 1/c^{2}$. Avec $B_{e} = B_{sat} \approx 1$ T et $c \approx 3 \times 10^{8}$ m $\cdot s^{-1}$ :

$E_{a} \approx cB_{sat} \approx 3 \times 10^{8} V \cdot m^{-1}$

$\square$

**Commentaire du correcteur.** La relation $E = cB$ est la signature du fait que l'énergie
électrique et l'énergie magnétique sont égales dans une onde électromagnétique dans le vide : il
est bon de la $\surd$ reconnaître, elle permet de vérifier le résultat sans calcul. Contrôle numérique :
$\surd -_{12} -_{6} -_{9} 8 8 -_{1}$
$1/ \epsilon_{0}\mu_{0} = 1/ 9 \times 10 \times 10 = 1/(3 \times 10 ) = 3,3 \times 10$ — cohérent avec $c = 3 \times 10$ m $\cdot$ s
aux arrondis de l'énoncé près. L'ordre de grandeur obtenu, $3 \times 10^{8}$ V $\cdot m^{-1}$, doit être commenté dès
maintenant : c'est cent fois le champ que l'air peut supporter, ce que la question 31 va quantifier.

**Question 31**

**Stratégie.** Sur la branche droite de la courbe de Paschen, $V_{c}$ croît approximativement proportionnellement à $pd$ : le rapport $V_{c}/d$, à pression fixée, est donc à peu près indépendant de $d$ — c'est
ce qui donne un sens au « champ disruptif ».
**Rédaction.** Champ disruptif à pression atmosphérique. Sous $p = 1$ bar, une distance interarmatures $d = 1$ mm correspond à $pd = 1$ bar $\cdot$ mm. La lecture de la figure 11 de l'énoncé donne alors
$V_{c} \approx 3 \times 10^{3}$ V, d'où
$E_{d} = \frac{V_{c}}{d} \approx \frac{3 \times 10^{3}}{10^{-3}} \approx 3 \times 10^{6} V \cdot m^{-1}$

(soit $3$ kV $\cdot$ m $m^{-1}$). La branche droite de la courbe étant, en échelles logarithmiques, proche d'une
droite de pente $1$, cette valeur dépend peu de $d$ : elle caractérise bien l'air à $1$ bar.
Rapport des puissances maximales. À dimensions et fréquence égales, le rapport des deux expressions de la question 29, prises à leurs valeurs maximales ( $E_{a} = E_{d}$, $B_{e} = B_{sat}$), vaut

$\kappa = \frac{\langle P_{m,el}\rangle_{max}}{\langle P_{m,ma}\rangle_{max}} = \frac{\epsilon_{0}E_{d}}{B^{2}}_{\frac{1}{2\mu0} s_{at}}^{\frac{1}{2} 2} = \epsilon_{0}\mu_{0}\frac{E_{d}}{B^{2}}_{sat}^{2} = \bigl(\frac{E_{d}}{cB_{sat}}\bigr)^{2} .$

Numériquement, $\frac{E_{d}}{c} = \frac{3 \times 10^{6}}{3 \times 10^{8}} = 10^{-2}$ T, donc

$\kappa = \bigl(\frac{10^{-2}}{1}\bigr)^{2} = 10^{-4}$

Conclusion sur la faisabilité. À encombrement et fréquence égaux, un moteur électrostatique
fonctionnant dans l'air à pression atmosphérique développe $10^{-4}$ fois la puissance d'un moteur
électromagnétique. Il faudrait donc un volume $10^{4}$ fois plus grand pour la même puissance :

les moteurs électrostatiques macroscopiques ne sont pas viables sous pression atmosphérique.

C'est exactement ce que l'AN de la question 10 laissait pressentir ( $1$ mW pour $4$ c $m^{3}$).

Pression nécessaire pour $\kappa \approx 1$. Sur la branche droite, $V_{c} \simeq K (pd)$ avec $K \approx 3 \times$
$10^{3}$ V $\cdot$ ba $r^{-1}\cdot$ m $m^{-1}$, donc $E_{d} = V_{c}/d \simeq K p$ avec $K \approx 3 \times 10^{6}$ V $\cdot m^{-1}\cdot$ ba $r^{-1}$ : le champ disruptif est
proportionnel à la pression, et $\kappa \propto E_{d}^{2} \propto p^{2}$. Pour passer de $\kappa = 10^{-4}$ à $\kappa = 1$, il faut multiplier $E_{d}$
par $10^{2}$ :
$p \approx 10^{2} bar$

$\square$

$10^{6}$

$Vc \approx 3 \cdot 10^{3}$ **V pour** $pd = 1$ **bar** $\cdot$ **mm**
$10^{5}$

]
V $[_{c} 10^{4}$

$V$

$10^{3}$

$2$ **minimum de Paschen :** $\approx 2,7 \cdot 10^{2}$ **V vers** $10^{-2}$ **bar** $\cdot$ **mm**
$10$
$10^{-2} 10^{-1} 10^{0} 10^{1} 10^{2}$
$pd$ [bar $\cdot$ mm]

**Figure 13** – Courbe de Paschen de l'air sec (relevée sur la figure 11 de l'énoncé) et lecture du champ
disruptif à $p = 1$ bar, $d = 1$ mm.

**Commentaire du correcteur.** Trois précautions. Un : il faut choisir un couple $(p,d)$ cohérent
— à $p = 1$ bar, l'abscisse $pd = 1$ bar $\cdot$ mm correspond à $d = 1$ mm, et c'est cette valeur de $d$ qu'il faut
utiliser pour former $E_{d} = V_{c}/d$. Prendre $V_{c}$ au minimum de la courbe ( $\approx 270$ V) et le diviser par $1$ mm
donne un champ dix fois trop petit. Deux : la relation $\kappa = (E_{d}/cB_{sat})^{2}$ mérite d'être écrite sous cette
forme, qui rend l'AN triviale et met en évidence le rôle de $c$; c'est là que la donnée $c \approx 3\times10^{8}$ m $\cdot s^{-1}$
de l'énoncé sert. Trois : l'extrapolation à $10^{2}$ bar suppose $V_{c}$ rigoureusement proportionnel à $pd$.
La courbe de la figure 11 de l'énoncé n'est pas exactement une droite de pente $1$ : le rapport
$V_{c}/(pd)$ décroît lentement (il passe d'environ $3 \times 10^{3}$ à $pd = 1$ à environ $1,6 \times 10^{3}$ à $pd = 10^{2}$, en
V $\cdot$ ba $r^{-1}\cdot$ m $m^{-1}$). La valeur $10^{2}$ bar est donc un ordre de grandeur, et plutôt une borne inférieure. À
de telles pressions l'air n'est de toute façon plus le diélectrique retenu en pratique — c'est le rôle du
S $F_{6}$ ou du vide.

**Question 32**

**Rédaction.** Unités. Dans le système international,

$[\epsilon_{0}] = F \cdot m^{-1}$ (farad par mètre)$, [\mu_{0}] = H \cdot m^{-1}$ (henry par mètre)

Ces unités se lisent directement sur $C = \epsilon_{0}S/d$ (une capacité, en farads, est $\epsilon_{0}$ multipliée par une
longueur) et sur la densité d'énergie magnétique $B^{2}/2\mu_{0}$, ou encore sur $\epsilon_{0}\mu_{0} = 1/c^{2}$ qui impose
$F \cdot H \cdot m^{-2} = s^{2} \cdot m^{-2}$.

Lois d'échelle. $\epsilon_{0}$ et $\mu_{0}$ sont des constantes fondamentales : elles ne sont pas affectées par le
changement d'échelle. Comme $[\epsilon_{0}] =$ F $\cdot m^{-1}$, toute capacité s'écrit nécessairement

$C = \epsilon_{0} \times ($ une longueur$) \times ($ un facteur de forme sans dimension$),$

le facteur de forme n'étant fonction que des rapports de dimensions, invariants dans une homothétie
de rapport $h$. La longueur, elle, est multipliée par $h$ :

$C \propto h$

De même $[\mu_{0}] =$ H $\cdot m^{-1}$ impose $L = \mu_{0}N^{2} \times ($ une longueur$) \times ($ facteur de forme$)$, avec $N$ (nombre
de spires) inchangé :
$L \propto h$

Vérification sur les expressions du problème. $C = \epsilon_{0}S/d \propto h^{2}/h = h$; $L = \mu_{0}N^{2}V/e^{2} \propto h^{3}/h^{2} =$
$h$. $\square$

**Commentaire du correcteur.** La question est un exercice d'analyse dimensionnelle et il faut
la traiter comme tel : c'est parce que $\epsilon_{0}$ s'exprime en farads par mètre qu'une capacité est $\epsilon_{0}$ fois
une longueur. Répondre en dérivant les deux formules particulières $C = \epsilon_{0}S/d$ et $L = \mu_{0}N^{2}V/e^{2}$ est
acceptable mais moins général — et l'énoncé demande de « déduire » les lois des unités. Piège : le
nombre de spires $N$ ne se met pas à l'échelle (c'est un entier, sans dimension); si on choisissait de
le faire varier, la loi $L \propto h$ tomberait.

**Question 33**

**Rédaction.** Répartition des charges. Les armatures sont des conducteurs à l'équilibre électrostatique : le champ est nul à l'intérieur du métal, donc (théorème de Gauss) la densité volumique
de charge y est nulle et

les charges se répartissent en surface, uniformément sur les faces en regard,
avec la densité surfacique $\sigma = \epsilon_{0}E_{a}$

(relation établie à la question 2 : $E_{a} = \sigma/\epsilon_{0}$).
Loi d'échelle de $U$. Le champ $E_{a}$ que l'on peut appliquer est limité par le champ disruptif $E_{d}$ du
gaz, qui est une propriété du milieu à pression donnée : il ne dépend pas de la taille du dispositif.
Donc, en faisant travailler la machine à sa limite, $\sigma = \epsilon_{0}E_{d}$ est invariante dans le changement
d'échelle. La charge portée par une armature de surface $S \propto h^{2}$ vaut alors

$q = \sigma S \propto h^{2},$

et comme $C \propto h$ (question 32) :

$U = \frac{q}{C} \propto \frac{h^{2}}{h} =\Rightarrow U \propto h$

$\square$

**Remarque.** On retrouve directement $U = E_{a} d \propto h$ puisque $E_{a}$ est fixé et $d \propto h$ : les deux chemins
sont équivalents. L'énoncé impose le premier, qui met en évidence l'ingrédient physique — c'est $\sigma$
(donc le champ), et non $U$, qui est plafonné par le matériau.

**Commentaire du correcteur.** Le point à ne pas manquer est ce qui reste constant dans la
miniaturisation : ce n'est ni $U$, ni $q$, mais le champ maximal admissible $E_{d}$ — une propriété du
diélectrique. Toute la partie IV repose sur cette hypothèse, exactement comme le raisonnement
magnétique reposera sur $B_{sat}$ constant. Une copie qui suppose $U$ constante obtient des lois d'échelle
entièrement différentes et une conclusion fausse.

**Question 34**

**Stratégie.** Le théorème de l'énergie cinétique relie l'énergie cinétique acquise par le rotor au
travail du couple sur une portion de tour; les angles sont sans dimension, donc invariants dans le
changement d'échelle.
**Rédaction.** Moment d'inertie. Le rotor, de masse volumique $\rho$ inchangée, a pour moment d'inertie par rapport à son axe $J = \int\int\int \rho\varrho^{2} d\tau$ où $\varrho$ est la distance à l'axe. Avec $\varrho^{2} \propto h^{2}$ et $d\tau \propto h^{3}$ :

$J \propto h^{5}.$

Travail du couple. Sur une phase motrice, le couple électrostatique travaille de

$W = \int \Gamma d\theta_{r} = \int \frac{U^{2}}{2} \frac{dC}{d\theta_{r}} d\theta_{r} = \frac{U^{2}}{2} \Delta C,$

l'excursion angulaire étant fixée par la géométrie (elle est sans dimension et donc invariante). Avec
$U \propto h$ (question 33) et $\Delta C \propto h$ (question 32) :

$W \propto h^{2} \times h = h^{3}.$

Théorème de l'énergie cinétique. Appliqué au rotor, solide en rotation autour d'un axe fixe,
partant du repos et atteignant la vitesse angulaire $\Omega$ :

$\frac{1}{2}J\Omega^{2} = W =\Rightarrow \Omega^{2} \propto \frac{h^{3}}{h^{5}} = h^{-2} =\Rightarrow \Omega \propto h^{-1}.$

Temps. Le temps caractéristique est celui que met le rotor à balayer un angle donné, $t = \Delta\theta_{r}/\Omega$
avec $\Delta\theta_{r}$ invariant :
$t \propto \frac{1}{\Omega} \propto h$

$\square$

**Commentaire du correcteur.** Le pivot du raisonnement est que les angles ne se mettent pas
à l'échelle : une homothétie ne change pas la forme, donc pas les excursions angulaires. C'est ce qui
permet d'écrire $W = \frac{1}{2}U^{2}\Delta C$ sans facteur géométrique supplémentaire, et $t \propto 1/\Omega$. Deuxième point
de vigilance : $J \propto h^{5}$ et non $h^{3}$ — la masse varie en $h^{3}$, mais le bras de levier au carré ajoute $h^{2}$.
Enfin, le théorème de l'énergie cinétique est ici utilisé pour établir une loi d'échelle, pas une valeur :
on ne cherche pas les constantes, seulement les exposants — mais il faut dire pourquoi le membre
de droite est bien $W \propto h^{3}$.

**Question 35**

**Rédaction.** La fréquence d'alimentation est fixée par la vitesse de rotation (questions 7 et 8) :
$f \propto 1/t \propto h^{-1}$. En reportant dans $\langle P_{m,el}\rangle = \frac{1}{2}fU^{2}\Delta C$, avec $U \propto h$ et $\Delta C \propto h$ :

$\langle P_{m,el}\rangle \propto h^{-1} \times h^{2} \times h =\Rightarrow \langle P_{m,el}\rangle \propto h^{2}$

Le volume du dispositif variant comme $h^{3}$, la puissance mécanique volumique moyenne vérifie

$\frac{\langle P_{m,el}\rangle}{V} \propto \frac{h^{2}}{h^{3}} = h^{-1}$

Conclusion. En miniaturisant ( $h < 1$), la puissance absolue chute comme $h^{2}$, mais la puissance par
unité de volume **augmente** comme $1/h$ : le moteur électrostatique devient d'autant plus performant,
à volume donné, qu'il est petit. Diviser toutes les dimensions par $10$ multiplie la puissance volumique
par $10$. $\square$

**Commentaire du correcteur.** Il faut répondre aux deux lois demandées (absolue et volumique)
et conclure : c'est la conclusion qui porte le sens physique, et elle est contre-intuitive — un petit
moteur électrostatique est plus « dense » en puissance qu'un gros. Le mécanisme est transparent
une fois écrit : le champ maximal est fixé, donc la densité d'énergie $\frac{1}{2}\epsilon_{0}E_{d}^{2}$ est fixée elle aussi, et le
seul gain vient de la fréquence, qui croît comme $1/h$. Piège de rédaction : ne pas confondre $\langle P\rangle \propto h^{2}$
(qui décroît en miniaturisant) et $\langle P\rangle/V \propto h^{-1}$ (qui croît); les deux sont vrais et ne se contredisent
pas.

**Question 36**

**Rédaction.** Pour un câble conducteur cylindrique de longueur $\ell_{c}$, de section $S_{c}$ et de conductivité
$\gamma$ (uniforme, matériau donné) :
$r = \frac{\ell_{c}}{\gamma S_{c}}$

Dans le changement d'échelle, $\gamma$ est une propriété du matériau, donc invariante, tandis que $\ell_{c} \propto h$
et $S_{c} \propto h^{2}$ :
$r \propto \frac{h}{h^{2}} = h^{-1}$

La résistance du bobinage augmente quand on miniaturise. $\square$

**Commentaire du correcteur.** L'énoncé demande l'expression « sans démonstration » : il n'y
a donc pas lieu d'établir la loi d'Ohm locale, mais il faut préciser ce que désignent $\ell_{c}$ et $S_{c}$ (longueur
et section du fil, pas les dimensions du moteur) et rappeler que $\gamma$ ne dépend pas de la taille. Le
nombre de spires $N$ étant conservé, la longueur totale de fil bobiné varie bien comme $h$.

**Question 37**

**Rédaction.** Bilan thermique en régime permanent. La température du système est stationnaire
et uniforme : le premier principe appliqué au moteur, en régime permanent, impose que toute la
puissance dissipée par effet Joule soit évacuée vers l'extérieur :

$P_{Joule} = P_{th} = k S (T - T_{ext})$

Loi d'échelle du courant. $T$, $T_{ext}$ et $k$ étant imposés indépendamment de la taille, et la surface
d'échange variant comme $S \propto h^{2}$ :
$P_{th} \propto h^{2}.$

Par ailleurs $P_{Joule} = r I^{2}$ à un facteur numérique près (rapport cyclique du créneau, invariant), donc
avec $r \propto h^{-1}$ (question 36) :

$r I^{2} \propto h^{2} =\Rightarrow I^{2} \propto \frac{h^{2}}{h^{-1}} = h^{3} =\Rightarrow I \propto h^{3/2}$

$\square$

**Remarque.** La densité de courant dans le fil varie alors comme $j = I/S_{c} \propto h^{3/2}/h^{2} = h^{-1/2}$ : elle
augmente quand on miniaturise. C'est un fait bien connu des microtechniques — les petits objets
évacuent proportionnellement mieux la chaleur (rapport surface/volume en $1/h$), ce qui autorise des
densités de courant plus élevées.

**Commentaire du correcteur.** La contrainte thermique est l'hypothèse structurante de toute
cette fin de problème : c'est elle qui interdit de garder $B_{e}$ constant en réduisant la taille, et donc qui
condamne le moteur magnétique à petite échelle. Il faut donc écrire explicitement l'égalité $P_{Joule} =$
$P_{th}$ et dire d'où elle vient (régime permanent : l'énergie interne ne varie pas, donc la puissance reçue
égale la puissance évacuée). Erreur fréquente : faire varier $k$ ou $(T - T_{ext})$ avec $h$, alors que l'énoncé
les déclare indépendants de la taille.

**Question 38**

**Rédaction.** On reprend mot pour mot la démarche de la question 34, en remplaçant le travail
électrostatique par le travail du couple de réluctance.

Travail du couple. Sur une phase motrice,

$W = \int \Gamma d\theta_{r} = \int \frac{I^{2}}{2} \frac{dL}{d\theta_{r}} d\theta_{r} = \frac{I^{2}}{2} \Delta L \propto h^{3} \times h = h^{4},$

en utilisant $I \propto h^{3/2}$ (question 37) et $\Delta L \propto h$ (question 32).
Théorème de l'énergie cinétique. Avec $J \propto h^{5}$ (question 34) :

$\frac{1}{2}J\Omega^{2} = W =\Rightarrow \Omega^{2} \propto \frac{h^{4}}{h^{5}} = h^{-1} =\Rightarrow \Omega \propto h^{-1/2},$

et le temps de balayage d'un angle fixé vaut $t = \Delta\theta_{r}/\Omega$ :

$t \propto h^{1/2}$

$\square$

**Commentaire du correcteur.** L'énoncé dit « en procédant comme à la question 34 » : il suffit
donc de reprendre la structure, mais il faut la reprendre entièrement (travail, moment d'inertie,
TEC, passage à $t$) et surtout ne pas réutiliser la loi $W \propto h^{3}$ de la question 34, qui est celle de l'autre
moteur. La seule différence est la loi d'échelle du courant, qui vient de la contrainte thermique —
d'où $h^{4}$ au lieu de $h^{3}$, et $t \propto h^{1/2}$ au lieu de $t \propto h$.

**Question 39**

**Rédaction.** La fréquence d'alimentation suit à nouveau la rotation : $f \propto 1/t \propto h^{-1/2}$. En
reportant dans $\langle P_{m,ma}\rangle = \frac{1}{2}fI^{2}\Delta L$, avec $I^{2} \propto h^{3}$ et $\Delta L \propto h$ :

$\langle P_{m,ma}\rangle \propto h^{-1/2} \times h^{3} \times h =\Rightarrow \langle P_{m,ma}\rangle \propto h^{7/2}$

et pour la puissance volumique :

$\frac{\langle P_{m,ma}\rangle}{V} \propto \frac{h^{7/2}}{h^{3}} = h^{1/2}$

Conclusion. Contrairement au cas électrostatique, $\surd$ l puissance volumique du moteur électro-
$\frac{a}{h}$
magnétique **diminue** quand on miniaturise (comme ). La raison est l'effet Joule : le champ
$B_{e} = \mu_{0}NI/e$ exigerait $I \propto h$ pour rester constant, mais la contrainte thermique n'autorise que
$I \propto h^{3/2}$ ; le champ dans l'entrefer, donc la densité d'énergie magnétique, s'effondre à petite échelle.
$\square$

**Remarque.** Vérification directe : $B_{e} = \mu_{0}NI/e \propto h^{3/2}/h = h^{1/2}$, donc la densité d'énergie
magnétique $B_{e}^{2}/2\mu_{0} \propto h$, alors que la densité d'énergie électrique $\frac{1}{2}\epsilon_{0}E_{d}^{2}$ reste constante. Avec
$\langle P\rangle/V \propto f \times ($ densité d'énergie$)$, on retrouve bien $h^{-1/2} \times h = h^{1/2}$ pour le moteur magnétique
et $h^{-1} \times 1 = h^{-1}$ pour l'électrostatique. Les deux voies de calcul concordent.

**Commentaire du correcteur.** Comme en 35, la conclusion fait partie de la réponse. Le message
physique est le suivant : l'électrostatique est limitée par une propriété du diélectrique ( $E_{d}$), qui
ne dépend pas de la taille; le magnétisme est limité par l'échauffement, qui dépend du rapport
surface/volume, donc de la taille. C'est cette asymétrie qui inverse la hiérarchie des deux technologies
quand on descend en dimension.

**Question 40**

**Rédaction.** Comparaison. En rassemblant les questions 35 et 39 :

moteur électrostatique moteur électromagnétique
puissance moyenne $\langle P\rangle \propto h^{2} \langle P\rangle \propto h^{7/2}$
puissance volumique $\langle P\rangle/V \propto h^{-1} \langle P\rangle/V \propto h^{1/2}$

Les deux puissances décroissent quand on miniaturise, mais pas au même rythme : $h^{2}$ contre $h^{7/2}$.
Le rapport des deux vaut donc

$\kappa(h) = \frac{\langle P_{m,el}\rangle}{\langle P_{m,ma}\rangle} \propto \frac{h^{2}}{h^{7/2}} = h^{-3/2}$

Il croît lorsque $h$ diminue : l'avantage bascule en faveur de l'électrostatique à petite échelle.
Échelle de basculement. À l'échelle macroscopique ( $h = 1$, sous pression atmosphérique), la
question 31 a donné $\kappa = 10^{-4}$. Donc $\kappa(h) = 10^{-4} h^{-3/2}$, et l'égalité $\kappa = 1$ est atteinte pour

$h^{3/2} = 10^{-4} =\Rightarrow h = 10^{-8/3} \approx 2 \times 10^{-3}$

Appliqué au moteur de la partie I ( $R = 10$ mm), cela correspond à un rayon $R^{\prime} = hR \approx 2 \times 10^{-3} \times$
$10^{-2} = 2 \times 10^{-5}$ m, soit
quelques dizaines de micromètres

Conclusion. À l'échelle centimétrique, le moteur électromagnétique l'emporte de quatre ordres de
grandeur : c'est la technologie des machines usuelles. En dessous de quelques dizaines de micromètres,
la hiérarchie s'inverse et le moteur électrostatique devient le plus performant. C'est précisément
l'échelle des microsystèmes électromécaniques (MEMS), où les micromoteurs et microactionneurs
sont effectivement électrostatiques — les procédés de la microélectronique s'y prêtent d'ailleurs bien
mieux (pas de bobinage à réaliser, pas de matériau ferromagnétique à intégrer). $\square$

).a. $10^{1}$ électrostatique : $\propto h^{-1}$
(u $0$ électromagnétique : $\propto h^{1/2}$
eu $10$
qi
mu $10^{-1}$
l
o
v $-_{2}$
e $10$
c
n
assi $10^{-3} -_{3}$
u $h \approx 2 \cdot 10$
p $-_{4}$
$10 -_{5} -_{4} -_{3} -_{2} -_{1} 0$
$10 10 10 10 10 10$
rapport d'échelle $h$

**Figure 14** – Puissances mécaniques volumiques des deux moteurs en fonction du rapport d'échelle
$h$ (normalisées à $\kappa = 10^{-4}$ pour $h = 1$, sous pression atmosphérique). Les deux courbes se croisent
pour $h \approx 2 \times 10^{-3}$.

**Remarque.** Le gain réel est encore supérieur à ce que prévoit la loi $h^{-3/2}$. Celle-ci suppose en effet
$E_{d}$ constant; or, à $p = 1$ bar, une distance inter-armatures de quelques micromètres place le point de
fonctionnement au voisinage du minimum de Paschen (figure 11 de l'énoncé). Pour $d \approx 9 \mu$ m, soit
$pd \approx 9\times10^{-3}$ bar $\cdot$ mm, on lit $V_{c} \approx 2,7\times10^{2}$ V, c'est-à-dire un champ disruptif $E_{d} \approx 3\times10^{7}$ V $\cdot m^{-1}$ :

dix fois plus qu'à l'échelle millimétrique. La densité d'énergie électrique admissible est alors multipliée
par $10^{2}$, ce qui avance encore le basculement. C'est l'une des raisons pour lesquelles les actionneurs
électrostatiques sont la norme en microtechnologie.

**Commentaire du correcteur.** L'énoncé demande de « comparer » puis de « conclure » : la
comparaison est le rapport $h^{-3/2}$, la conclusion est l'échelle de basculement, qu'il faut chiffrer en
repartant du $\kappa = 10^{-4}$ de la question 31 — sans quoi la conclusion reste qualitative et n'exploite pas
le travail des questions précédentes. Deux erreurs à éviter : conclure que « la puissance du moteur
électrostatique augmente quand on miniaturise » (c'est la puissance volumique qui augmente, la
puissance absolue diminue en $h^{2}$); et comparer les puissances absolues sans préciser qu'on raisonne
à volume comparable. Enfin, le résultat doit être rapproché du fait technologique : les micromoteurs
réels sont électrostatiques, et le problème vient d'en donner la raison quantitative.

**Fin de la copie — 40 questions traitées**
