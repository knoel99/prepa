# Copie — Deuxième épreuve de physique

Concours commun Mines-Ponts, session 2026 — filière PC
« Quelques réflexions de Richard Feynman »

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul énoncé et du programme officiel
de physique de la filière PC (millésime 2021) : c'est une copie IA, pas un corrigé du jury. Les blocs
« Commentaire du correcteur » signalent les pièges intrinsèques de chaque question — hypothèses
oubliées, cas dégénérés, erreurs de calcul classiques — et n'attribuent rien à un rapport.

**Thème et fil directeur.** Le sujet enfile trois réflexions de Feynman sur un même fil : une théorie
classique de l'électron se contredit elle-même, et c'est le champ qui porte la contradiction. La partie I
calcule l'énergie électrostatique propre de l'électron — infinie s'il est ponctuel — puis oppose à cet
échec l'estimation quantique de la taille de l'atome par l'inégalité de Heisenberg. La partie II établit
que le champ électromagnétique transporte de l'énergie et de l'impulsion, puis exhibe le paradoxe
du moment cinétique de la coquille chargée : il ne se résout qu'en acceptant que le champ lui-même
possède du moment cinétique. La partie III fait payer à l'électron accéléré le prix de son propre
rayonnement : force d'Abraham-Lorentz, amortissement de l'oscillateur atomique, effondrement en
$10^{-11}$ s de l'atome classique.

**Carte stratégique (structure de l'énoncé, pas barème).** Le sujet compte **35 questions** réparties en trois parties largement indépendantes. Une lecture de l'architecture :
— **Verrous** — trois résultats conditionnent chacun un bloc entier : le champ de la boule uniformément chargée (Q4), réutilisé tel quel en Q24; le flux $\Phi$ à travers la calotte (Q18), sans lequel Q19
à Q22 tombent; l'identification $\tau = \Gamma/\omega_{0}^{2}$ (Q28), qui alimente Q29 puis toute la partie III.B.
— **Boucles de contrôle** — l'énoncé referme ses propres boucles : le $\Gamma$ de la Q26 doit redonner le
$Q$ de la Q29 ( $Q = \omega_{0}/\Gamma$) et la constante de temps de la Q32; le moment cinétique final $J\omega_{F}$
de la Q22 doit égaler le moment cinétique de champ calculé en Q23. Ces recoupements sont des
vérifications gratuites : il faut les faire.
— **Indépendances** — la partie II.A (Q11 à Q16) est du cours d'ondes électromagnétiques; la
partie III.B (Q33 à Q35) ne demande que la partie III.A par le biais de la formule de Larmor,
donnée. Un candidat bloqué en II.B peut sauter en III sans dommage.
— **Applications numériques** — sept questions en réclament (Q5, Q9, Q10, Q26, Q27, Q29,
Q34), toutes sans calculatrice et à deux chiffres significatifs. Les données sont taillées pour cela :
$\chi = e/4\pi\varepsilon_{0}$, $e^{2}/6\pi\varepsilon_{0}c^{3}$ et $\hslash$ sont fournis groupés précisément pour éviter les puissances de dix
intermédiaires. Toute application numérique menée en repartant de $e$, $\varepsilon_{0}$ et $\pi$ séparément est un
aller simple vers l'erreur.

## Partie I — L'hypothèse atomique

**I.A — Taille de l'électron**

**Question 1**

**Stratégie.** Question de mise en place : il ne s'agit pas de dessiner joliment mais de fixer les
conventions dont dépendent les quinze questions suivantes. On place l'électron en $O$, on construit
$M$ à partir de $(r,\theta,\varphi)$ avec $\theta$ compté depuis $\widehat{e}_{z}$ et $\varphi$ depuis $\widehat{e}_{x}$ dans le plan $(O,\widehat{e}_{x},\widehat{e}_{y})$, et on trace la
base sphérique locale **au point** $M$, pas à l'origine.
**Rédaction.** Avec $\theta \in [0,\pi/2]$ et $\varphi \in [0,\pi/2[$, le point $M$ est dans le huitième d'espace $x \geqslant 0$,
$y \geqslant 0$, $z \geqslant 0$ (les bords sont atteints : $y = 0$ pour $\varphi = 0$, et $M$ est sur l'axe $(O,\widehat{e}_{z})$ pour $\theta = 0$, où
la base sphérique n'est d'ailleurs plus définie de façon univoque; on se place donc à l'intérieur du
domaine, avec $\theta \in]0,\pi/2]$, pour tracer $(\widehat{e}_{r},\widehat{e}_{\theta},\widehat{e}_{\varphi})$). Ses coordonnées cartésiennes sont

$x = r sin\theta cos\varphi, y = r sin\theta sin\varphi, z = r cos\theta.$
$--\rightarrow$
La base sphérique locale $(\widehat{e}_{r},\widehat{e}_{\theta},\widehat{e}_{\varphi})$ est directe et orthonormée; $\widehat{e}_{r}$ est porté par $OM$ et dirigé vers
les $r$ croissants, $\widehat{e}_{\theta}$ est tangent au méridien dans le sens des $\theta$ croissants, $\widehat{e}_{\varphi}$ tangent au parallèle dans
le sens des $\varphi$ croissants. Elle dépend du point $M$ : c'est une base **locale**.

$z$

$\theta \widehat{e}^{r} \widehat{e}\varphi$
$M$
$\widehat{e}_{z}$
$-e r$

$y$
$O \widehat{e}y \widehat{e}\theta$
$\widehat{e}_{x} \varphi$

$x$

**Figure 1** – L'électron ponctuel en $O$, le point $M$ de coordonnées sphériques $(r,\theta,\varphi)$ avec $\theta \in [0,\pi/2]$
et $\varphi \in [0,\pi/2[$, et la base sphérique locale $(\widehat{e}_{r},\widehat{e}_{\theta},\widehat{e}_{\varphi})$ attachée à $M$.

$\square$

**Commentaire du correcteur.** Deux fautes de figure coûtent cher parce qu'elles se propagent :
dessiner $(\widehat{e}_{r},\widehat{e}_{\theta},\widehat{e}_{\varphi})$ à l'origine au lieu de $M$ (la base sphérique n'a de sens qu'au point courant),
et orienter $\widehat{e}_{\theta}$ « vers le haut ». Ici $\theta$ est compté **depuis** $\widehat{e}_{z}$, donc $\widehat{e}_{\theta}$ pointe vers l'équateur, c'està-dire vers le bas dès que $\theta < \pi/2$ — l'énoncé le confirme lui-même en rappelant en Q18 que
$\widehat{e}_{z} = cos\theta \widehat{e}_{r} - sin\theta \widehat{e}_{\theta}$. Vérification immédiate : le trièdre $(\widehat{e}_{r},\widehat{e}_{\theta},\widehat{e}_{\varphi})$ doit être direct.

**Question 2**

**Stratégie.** Champ d'une charge ponctuelle : résultat de cours, à donner avec le signe correct.
$--\rightarrow$
**Rédaction.** L'électron porte la charge $q = -e$ ( $e > 0$). Le champ créé en $M$ tel que $OM = r \widehat{e}_{r}$
est
$\vec{E}(M) = \frac{-e}{4\pi\varepsilon_{0} r^{2}} \widehat{e}_{r} = -\frac{\chi}{r^{2}} \widehat{e}_{r}$ avec $\chi = \frac{e}{4\pi\varepsilon_{0}}.$

Le champ est radial et rentrant : il est dirigé vers l'électron, comme il se doit pour une charge
négative. $\square$

**Commentaire du correcteur.** Le seul piège est le signe. Une réponse en $+e/4\pi\varepsilon_{0}r^{2}$ est une
faute physique, pas une coquille : elle rendrait l'électron répulsif pour un proton et détruirait la Q8
(énergie potentielle d'interaction, qui doit être négative pour un état lié).

**Question 3**

**Stratégie.** On applique la densité volumique d'énergie électrique $w = \frac{1}{2}\varepsilon_{0}E^{2}$, puis on intègre
sur tout l'espace en découpant en coquilles sphériques $d\tau = 4\pi r^{2}dr$ : le problème est à symétrie
sphérique, aucun autre découpage n'est utile. Le point de la question est la divergence de l'intégrale.

**Rédaction.** La densité volumique d'énergie électrique s'écrit

$w = \frac{1}{2} \varepsilon_{0} \vec{E} \cdot \vec{E} = \frac{1}{2} \varepsilon_{0}E^{2}$ soit ici $w(r) = \frac{\varepsilon_{0}}{2} \frac{e^{2}}{16\pi^{2}\varepsilon^{2}r^{4}} = \frac{e^{2}}{32\pi^{2}\varepsilon_{0} r^{4}}.$

$0$
Le champ ne dépend que de $r$ : on intègre sur des coquilles $d\tau = 4\pi r^{2}dr$,

$W_{e} = \int\int_{espace}\int w d\tau = \int_{0}^{+\infty} \frac{e^{2}}{32\pi^{2}\varepsilon_{0}r^{4}} 4\pi r^{2} dr = \frac{e^{2}}{8\pi\varepsilon_{0}} \int_{0}^{+\infty} \frac{dr}{r^{2}}.$

L'intégrale $\int_{0}^{+\infty} dr/r^{2}$ converge en $+\infty$ (l'intégrande est $O(1/r^{2})$) mais diverge en $0$ : $\int_{\eta}^{1} dr/r^{2} =$
$1/\eta - 1 \rightarrow +\infty$ quand $\eta \rightarrow 0^{+}$. Donc
$W_{e} = +\infty$

Conclusion. L'énergie électrostatique propre d'un électron ponctuel est infinie : la divergence vient du
voisinage immédiat de la charge, là où $E \sim 1/r^{2}$ n'est plus intégrable. Le modèle ponctuel est donc
énergétiquement inacceptable en électromagnétisme classique — d'où l'idée de la question suivante,
donner une taille finie à l'électron. $\square$

**Commentaire du correcteur.** Trois erreurs classiques. (i) Écrire $w = \frac{1}{2}\varepsilon_{0}E^{2}$ sans dire que
c'est la densité volumique : la question demande explicitement « en fonction de $\vec{E}$ et $\varepsilon_{0}$ ». (ii)
Conclure « l'intégrale diverge » sans dire où : c'est en $r \rightarrow 0$, pas à l'infini, et c'est tout le sens
physique de la question. (iii) Ne pas conclure : l'énoncé écrit « Conclure », ce qui appelle une phrase
d'interprétation, pas un résultat de plus.

**Question 4**

**Stratégie.** Boule uniformément chargée : symétrie sphérique complète, donc théorème de Gauss
sur une sphère de rayon $r$, en distinguant $r < r_{e}$ et $r > r_{e}$. On reprend ensuite le calcul d'énergie de
la Q3, cette fois convergent, en n'oubliant pas la contribution intérieure.
**Rédaction.** Symétries et invariances. La distribution (boule de rayon $r_{e}$, densité $\rho$ uniforme,
centrée en $O$) est invariante par toute rotation autour de $O$ : elle est à symétrie sphérique. Tout plan
contenant $O$ et $M$ est plan de symétrie de la distribution, donc $\vec{E}(M)$ appartient à leur intersection,
la droite $(OM)$ : $\vec{E} = E(r)\widehat{e}_{r}$. L'invariance par rotation impose que $E$ ne dépende ni de $\theta$ ni de $\varphi$.
Théorème de Gauss sur la sphère $\mathcal{S}_{r}$ de centre $O$ et de rayon $r$, orientée vers l'extérieur : $\int_{\mathcal{S}r}\int \vec{E} \cdot$
$d\vec{S} = Q_{int}(r)/\varepsilon_{0}$ (surface fermée), soit $4\pi r^{2}E(r) = Q_{int}(r)/\varepsilon_{0}$. La charge totale vaut $-e$, donc
$\rho = -3e/(4\pi r_{e}^{3})$ et $Q_{int}(r) = -e(r/r_{e})^{3}$ pour $r \leqslant r_{e}$, $Q_{int}(r) = -e$ pour $r \geqslant r_{e}$. D'où

$\vec{E}(M) = -\frac{e}{4\pi\varepsilon_{0}} \frac{r}{r^{3}} \widehat{e}_{r} (r \leqslant r_{e}), \vec{E}(M) = -\frac{e}{4\pi\varepsilon_{0} r^{2}} \widehat{e}_{r} (r \geqslant r_{e}).$

$e$

Le champ est continu en $r = r_{e}$ (la charge est répartie en volume, il n'y a pas de nappe surfacique)
et nul en $O$.

Énergie. On somme $w = \frac{1}{2}\varepsilon_{0}E^{2}$ sur les deux domaines :

$\bigl( \bigr)^{2} 2 4$
$W_{int} = \int_{0}^{re} \frac{\varepsilon_{0}}{2} \frac{er}{4\pi\varepsilon_{0}r^{3}} 4\pi r dr = \frac{e^{2}}{8\pi\varepsilon_{0}r^{6}}\int_{e 0}^{re} r dr = \frac{e^{2}}{40\pi\varepsilon_{0}r_{e}},$

$e$
$\bigl( \bigr)^{2} 2$
$W_{ext} = \int_{re}^{+\infty} \frac{\varepsilon_{0}}{2} \frac{e}{4\pi\varepsilon_{0}r^{2}} 4\pi r dr = \frac{e^{2}}{8\pi\varepsilon_{0}} \int_{re}^{+\infty} \frac{dr}{r^{2}} = \frac{e^{2}}{8\pi\varepsilon_{0}r_{e}}.$

Les deux intégrales convergent (en $0$ l'intégrande est $\propto r^{4}$, en $+\infty$ il est $\propto r^{-2}$). En sommant :

$W_{e} = W_{int} + W_{ext} = \frac{e^{2}}{8\pi\varepsilon_{0}r_{e}} 1 + \frac{1}{5} = \frac{3e^{2}}{20\pi\varepsilon_{0} r_{e}} = \frac{3}{5} \frac{e\chi}{r_{e}}$
$\bigl( \bigr)$

$\square$

$\Vert)$
$r($
$\vec{E}$
$\Vert$
$\frac{e}{4\pi\varepsilon_{0}r^{2}}$

$e$

$r_{e}$
$r$

**Figure 2** – Norme du champ créé par la boule uniformément chargée : croissance linéaire à l'intérieur, décroissance en $1/r^{2}$ à l'extérieur, maximum atteint en $r = r_{e}$ où le champ est continu. C'est
le comportement en $r$ à l'intérieur qui rend l'intégrale d'énergie convergente en $0$.

**Commentaire du correcteur.** L'erreur qui coûte le résultat est d'oublier $W_{int}$ : on trouve alors
$e^{2}/8\pi\varepsilon_{0}r_{e}$ au lieu de $3e^{2}/20\pi\varepsilon_{0}r_{e}$, soit un facteur $5/6$ sur $W_{e}$ et donc sur $r_{e}$ en Q5. Le champ intérieur
n'est pas nul (contrairement au cas d'une coquille chargée en surface, situation de la partie II.B —
les deux ne doivent pas être confondues). Autre exigence : l'énoncé dit « en utilisant les symétries
et les invariances », ce qui impose de les écrire, pas d'invoquer « par symétrie sphérique » en trois
mots.

**Question 5**

**Stratégie.** On identifie $W_{e}$ à $\mathcal{E}_{m,e} = m_{e}c^{2}$ et on isole $r_{e}$. Pour l'application numérique, on fait
apparaître le groupement $\chi = e/4\pi\varepsilon_{0}$ fourni : $e^{2}/4\pi\varepsilon_{0} = e\chi$, ce qui évite toute puissance de dix
parasite.
**Rédaction.** L'identification $W_{e} = \mathcal{E}_{m,e}$ donne $\frac{3}{5} e\chi/r_{e} = \mathcal{E}_{m,e}$, soit

$re = \frac{3}{5} \frac{e\chi}{\mathcal{E}_{m,e}}$

Application numérique. $\mathcal{E}_{m,e} = 0,5$ MeV $= 0,5 \times 10^{6} \times 1,6 \times 10^{-19} = 8,0 \times 10^{-14}$ J et $e\chi = 1,6 \times$
$10^{-19} \times 1,5 \times 10^{-9} = 2,4 \times 10^{-28}$ SI. D'où

$r_{e} = 0,6 \times \frac{2,4 \times 10^{-28}}{8,0 \times 10^{-14}} = 0,6 \times 3,0 \times 10^{-15} =\Rightarrow r_{e} \simeq 1,8 \times 10^{-15}$ m $= 1,8$ fm

Commentaire physique. On obtient une taille de l'ordre du femtomètre, c'est-à-dire l'ordre de grandeur d'un noyau atomique, et $10^{4}$ à $10^{5}$ fois plus petite que l'atome (Q9). Ce nombre n'est pas
la taille de l'électron : les expériences de diffusion à haute énergie montrent que l'électron se comporte comme ponctuel jusqu'à des échelles bien inférieures. Il faut le lire pour ce qu'il est : l'échelle
en dessous de laquelle l'électrostatique classique d'une charge élémentaire cesse d'être cohérente,
puisqu'elle attribuerait alors à l'électron une énergie propre supérieure à son énergie de masse. $\square$

**Commentaire du correcteur.** Deux pièges numériques. (i) Convertir $0,5$ MeV en joules : oublier
le facteur $10^{6}$ donne $r_{e} \sim 10^{-9}$ m, absurde. (ii) Ne pas utiliser $\chi$ : recalculer $e^{2}/4\pi\varepsilon_{0}$ à la main sans
calculatrice est une perte de temps et une source d'erreur, alors que le groupement est fourni pour
cela. Enfin l'énoncé demande « Commenter » : une valeur nue, même juste, répond à la moitié de
la question.

**I.B — Taille d'un atome**

**Question 6**

**Stratégie.** Restitution du postulat de Born. Il faut dire trois choses : c'est une densité, elle est
volumique de probabilité, et elle est normalisée.
**Rédaction.** Selon le postulat de Born, $\vert\Psi(M,t)\vert^{2}$ est la densité volumique de probabilité de
présence de l'électron : la probabilité de le trouver à l'instant $t$ dans un volume élémentaire $d\tau$
autour de $M$ vaut
$2$
$\frac{dP(M,t) = \vert\Psi(M,t)\vert d\tau}{2}$

La fonction d'onde est normalisée par $\int_{-3}\int_{espace}\int \vert\Psi(M,t)\vert d\tau = 1$ (l'électron est quelque part avec
certitude), ce qui fixe l'unité de $\vert\Psi\vert^{2}$ : $m$ . Seul le module carré a un sens physique : $\Psi$ elle-même,
complexe, n'est pas mesurable. $\square$

**Commentaire du correcteur.** Dire « $\vert\Psi\vert^{2}$ est la probabilité de présence » est faux dimensionnellement : c'est une densité, il faut le volume élémentaire. La normalisation et l'unité $m^{-3}$ sont les
deux détails qui distinguent une réponse apprise d'une réponse comprise.

**Question 7**

**Stratégie.** Le modèle de Feynman est une chaîne de trois estimations : la dispersion en position
vaut la taille de l'atome, l'inégalité de Heisenberg convertit cette dispersion en dispersion d'im ion,
$\frac{puls}{\langle p^{2}\rangle}$
et l'état lié étant de quantité de mouvement moyenne nulle, l'écart-type d'impulsion est $\surd$ .

**Rédaction.** L'électron est localisé autour du noyau dans une région de taille $a$ : $\Delta x \simeq a$. La
relation d'indétermination de Heisenberg sous la forme retenue par l'énoncé, $\Delta x\Delta p \simeq \hslash$, donne alors
$\Delta p \simeq \hslash/a$.
Dans un état lié stationnaire, l'électron ne dérive pas : $\langle\vec{p}\rangle = \vec{0}$. L'écart-type de l'impulsion vaut
donc $\Delta p = \surd\langle p^{2}\rangle - \langle p\rangle^{2} = \surd\langle p^{2}\rangle$ :
$\simeq \frac{\hslash}{a}$
$\sqrt{\langle p^{2}\rangle}$

L'énergie cinétique moyenne s'en déduit par $\mathcal{E}_{c} = p^{2}/2m_{e}$ :

$\langle\mathcal{E}_{c}\rangle = \frac{\langle p^{2}\rangle}{2m_{e}} \simeq \frac{\hslash^{2}}{2m_{e} a^{2}}$

$\square$
**Commentaire du correcteur.** Le point à ne pas escamoter $\vec{p}\rangle = \vec{0}$ : sans lui, rien n'autorise
$\frac{est \langle}{\langle p^{2}\rangle}$
à confondre l'écart-type $\Delta p$ et la valeur quadratique moyenne $\surd$ , et c'est précisément le pas que

l'énoncé demande de franchir. Attention aussi à ne pas panacher les conventions : selon les ouvrages
l'inégalité s'écrit $\Delta x\Delta p \geqslant \hslash/2$; ici l'énoncé impose $\Delta x\Delta p \simeq \hslash$ et c'est cette forme-là qu'il faut
utiliser, sous peine d'un facteur $2$ sur $a_{0}$ et $4$ sur $\mathcal{E}_{i}$.

**Question 8**

**Stratégie.** L'énergie mécanique est la somme de l'énergie cinétique de la Q7 et de l'énergie
potentielle d'interaction coulombienne électron-noyau, évaluée à la distance typique $a$.
**Rédaction.** Le noyau (proton, charge $+e$) est fixe en $O$, l'électron (charge $-e$) est à la distance
typique $a$. L'énergie potentielle d'interaction vaut

$\mathcal{E}_{p} = \frac{(+e)(-e)}{4\pi\varepsilon_{0} a} = -\frac{e^{2}}{4\pi\varepsilon_{0} a} = -\frac{e\chi}{a},$

négative comme il se doit pour une interaction attractive. D'où

$\langle\mathcal{E}_{m}\rangle(a) = \frac{\hslash^{2}}{2m_{e} a^{2}} - \frac{e^{2}}{4\pi\varepsilon_{0} a} = \frac{\hslash^{2}}{2m_{e}a^{2}} - \frac{e\chi}{a}$

$\square$

**Commentaire du correcteur.** La structure de cette expression est tout l'argument de Feynman : un terme cinétique répulsif en $+1/a^{2}$, imposé par Heisenberg, contre un terme potentiel
attractif en $-1/a$. Le premier l'emporte à courte distance, le second à grande distance : il existe
donc un minimum, et c'est cela qui empêche l'atome de s'effondrer. Le signe du terme potentiel n'est
pas négociable.

**Question 9**

**Stratégie.** Minimisation d'une fonction d'une variable sur $]0,+\infty[$ : on annule la dérivée et on
vérifie qu'il s'agit bien d'un minimum (l'énoncé parle de « celle qui minimise »).
**Rédaction.** Sur $]0,+\infty[$, la fonction $a \mapsto \langle\mathcal{E}_{m}\rangle(a)$ est dérivable et

$\frac{d\langle\mathcal{E}_{m}\rangle}{da} = -\frac{\hslash^{2}}{m_{e} a^{3}} + \frac{e\chi}{a^{2}} = \frac{1}{a^{3}} e\chi a - \frac{\hslash^{2}}{m_{e}} .$
$\bigl( \bigr)$

Cette dérivée s'annule une seule fois, en $a = a_{0}$, elle est négative avant et positive après : $\langle\mathcal{E}_{m}\rangle$
décroît puis croît, $a_{0}$ est bien un minimum (global sur $]0,+\infty[$, car $\langle\mathcal{E}_{m}\rangle \rightarrow +\infty$ en $0^{+}$ et $\rightarrow 0^{-}$ en
$+\infty$). On obtient
$a_{0} = \frac{\hslash^{2}}{m_{e} e\chi} = \frac{4\pi\varepsilon_{0}\hslash}{m_{e} e^{2}}$
$2$

Application numérique. $\hslash^{2} = (1,0 \times 10^{-34})^{2} = 1,0 \times 10^{-68}$, $m_{e} e\chi = 9,1 \times 10^{-31} \times 2,4 \times 10^{-28} =$
$2,2 \times 10^{-58}$ :
$a_{0} = \frac{1,0 \times 10^{-68}}{2,2 \times 10^{-58}} =\Rightarrow a_{0} \simeq 4,6 \times 10^{-11}$ m $\simeq 46$ pm

Commentaire physique. On retrouve l'ordre de grandeur universel de la taille des atomes, le dixième
de nanomètre — et à $15\%$ près la valeur du rayon de Bohr ( $53$ pm, valeur reprise par l'énoncé en
Q34). L'écart tient entièrement au caractère approché de la relation $\Delta x\Delta p \simeq \hslash$ : « les idées sont
justes mais l'analyse n'est pas très précise », comme le dit Feynman. Le résultat remarquable est
qu'une inégalité qualitative suffit à fixer la taille de la matière ordinaire. $\square$

$\vert\rangle_{0,}$
$m$
$\mathcal{E}\langle\vert$
$\rangle/_{m}$
$\mathcal{E}\langle 2 2$
$+\hslash /2m_{e}a$

$1$
$a/a_{0}$

$-1 -e\chi/a$

**Figure 3** – Énergie mécanique moyenne de l'électron en fonction de la taille $a$ de l'atome (unités
réduites). La barrière cinétique en $1/a^{2}$ (Heisenberg) interdit l'effondrement; le puits coulombien en
$-1/a$ interdit la dissociation. Le minimum, atteint en $a = a_{0}$, vaut $-\mathcal{E}_{i}$.

**Commentaire du correcteur.** L'énoncé écrit « qui minimise » : annuler la dérivée sans justifier
qu'il s'agit d'un minimum, c'est répondre à côté de la lettre de l'énoncé. La justification tient en une
ligne (signe de la dérivée), il n'y a aucune raison de s'en priver. Piège numérique : $\hslash$ vaut $1,0\times10^{-34}$
dans les données — pas $6,6 \times 10^{-34}$, qui est $h$.

**Question 10**

**Stratégie.** On reporte $a_{0}$ dans $\langle\mathcal{E}_{m}\rangle$, puis on fait apparaître $\alpha = e\chi/\hslash c$ pour aboutir à une
expression sans dimension multipliée par $\mathcal{E}_{m,e}$ — c'est exactement la forme demandée.
**Rédaction.** Avec $a_{0} = \hslash^{2}/(m_{e}e\chi)$ :

$\frac{\hslash^{2}}{2m_{e}a^{2}} = \frac{\hslash^{2}}{2m_{e}} \cdot \frac{m_{e}e \chi}{\hslash^{4}} = \frac{m_{e} e \chi}{2\hslash^{2}}, \frac{e\chi}{a_{0}} = \frac{m_{e} e \chi}{\hslash^{2}},$
$2 2 2 2 2 2 2$

$0$
d'où $2 2 2 2 2$
$\langle\mathcal{E}_{m,0}\rangle = \frac{m_{e}e \chi}{2\hslash^{2}} - \frac{m_{e}e \chi}{\hslash^{2}} = -\frac{m_{e} (e\chi)}{2\hslash^{2}}.$

Or la constante de structure fine vaut $\alpha = \frac{e^{2}}{4\pi\varepsilon_{0}\hslash c} = \frac{e\chi}{\hslash c}$, donc $e\chi = \alpha\hslash c$ et

$\langle\mathcal{E}_{m,0}\rangle = -\frac{m_{e} \alpha \hslash c}{2\hslash^{2}} = -\frac{1}{2} \alpha m_{e}c =\Rightarrow \langle\mathcal{E}_{m,0}\rangle = -\frac{\alpha^{2}}{2} \mathcal{E}_{m,e}$
$2 2 2 2 2$

On note au passage que $\langle\mathcal{E}_{m,0}\rangle = -\langle\mathcal{E}_{c}\rangle(a_{0})$ : le théorème du viriel du champ newtonien est retrouvé.
Énergie d'ionisation. C'est l'énergie à fournir pour amener l'électron au repos à l'infini, où $\mathcal{E}_{m} =$
$0$ :
$\mathcal{E} = -\langle\mathcal{E} \rangle = \frac{\alpha^{2}}{2} \mathcal{E}$
$\frac{i m,0 m,e}{2 -5}$

Application numérique. $\alpha^{2} = (1/137) = 1/18769 \simeq 5,3 \times 10$ et $\mathcal{E}_{m,e} = 0,5 \times 10^{6}$ eV :

$\mathcal{E}_{i} = \frac{1}{2} \times 5,3 \times 10^{-5} \times 0,5 \times 10^{6} =\Rightarrow \mathcal{E}_{i} \simeq 13$ eV

La valeur mesurée pour l'hydrogène est $13,6$ eV : l'accord est excellent, bien meilleur que ne le laissait
espérer la grossièreté du modèle. $\square$

**Commentaire du correcteur.** Trois exigences. (i) $\mathcal{E}_{i}$ est l'opposé de l'énergie de l'état fondamental : un signe négatif encadré est une faute de physique. (ii) L'énoncé demande la valeur « en

électron-volts » : il ne faut donc pas convertir $\mathcal{E}_{m,e}$ en joules, mais garder $0,5$ MeV $= 5 \times 10^{5}$ eV,
ce qui rend le calcul faisable de tête. (iii) L'apparition de $\alpha^{2}$ n'est pas un artifice de présentation :
elle dit que l'échelle des énergies atomiques est celle de l'énergie de masse de l'électron réduite d'un
facteur $(1/137)^{2}$, ce qui justifie a posteriori le traitement non relativiste ( $v/c \sim \alpha \ll 1$).
## Partie II — Le paradoxe de Feynman

**II.A — Énergie et impulsion du champ électromagnétique**

**Question 11**

**Stratégie.** Cours. On écrit les quatre équations de Maxwell dans le vide sans charge ni courant,
on prend le rotationnel de Maxwell-Faraday et on utilise l'identité $r\vec{o}t(r\vec{o}t\vec{A}) = g\vec{ra}d(div\vec{A}) - \vec{\Delta}\vec{A}$
fournie en données.
**Rédaction.** Dans le vide ( $\rho = 0$, $\vec{j} = \vec{0}$) :

$div \vec{E} = 0$ (Maxwell-Gauss)$, div \vec{B} = 0$ (Maxwell-Thomson)$,$

$r\vec{o}t\vec{E} = -\frac{\partial B\vec}{\partial t}$ (Maxwell-Faraday)$, r\vec{o}t\vec{B} = \mu_{0}\varepsilon_{0}\frac{\partial E\vec}{\partial t}$ (Maxwell-Ampère)$.$

Prenons le rotationnel de Maxwell-Faraday. D'une part, avec l'identité donnée et $div \vec{E} = 0$ :
$r\vec{o}t(r\vec{o}t\vec{E}) = g\vec{ra}d(div\vec{E}) - \vec{\Delta}\vec{E} = -\vec{\Delta}\vec{E}$. D'autre part, les champs étant supposés de classe $\mathcal{C}^{2}$,
on intervertit les dérivations spatiale et temporelle :
$\Bigl( \Bigr)$
$r\vec{o}t -\frac{\partial B\vec}{\partial t} = -\frac{\partial}{\partial t} r\vec{o}t\vec{B} = -\mu_{0}\varepsilon_{0}\frac{\partial^{2}E\vec}{\partial t^{2}}.$
$\Bigl( \Bigr)$

En égalant :
$\vec{\Delta}\vec{E} - \frac{1}{c^{2}} \frac{\partial^{2}E\vec}{\partial t^{2}} = \vec{0}$ avec $c = \sqrt{0 0}\frac{1}{\mu \varepsilon}$

Nom. C'est l'équation de d'Alembert (équation d'onde non dispersive).
Réversibilité temporelle. L'équation ne contient que la dérivée seconde en temps : le changement
$t \mapsto -t$ laisse $\partial^{2}/\partial t^{2}$ invariant, donc si $\vec{E}(M,t)$ est solution, $\vec{E}(M,-t)$ l'est aussi. L'équation est
**réversible**. (Il en irait autrement d'une équation de diffusion, du premier ordre en temps, qui elle
est irréversible.)
Autre domaine. On rencontre la même équation en **acoustique** : la surpression $p_{1}(M,t)$ dans un
$2 \sqrt{0 S}$
fluide au repos vérifie $\Delta p_{1} - \frac{1}{c^{2}} \frac{\partial p_{1}}{\partial t^{2}} = 0$, où la célérité $c_{s} = 1/ \rho \chi$ fait intervenir la masse volu-

$s$
mique $\rho_{0}$ et le coefficient de compressibilité isentropique $\chi_{S}$ du fluide. (De même pour l'ébranlement
transversal $y(x,t)$ d'une corde vibrante, avec $c = \surd T/\mu$.) $\square$

**Commentaire du correcteur.** L'énoncé pose cinq questions en une : équations, équation de
propagation, nom, réversibilité, analogie. Une copie qui n'en traite que trois perd les deux autres, et
ce sont les plus rapides. Deux points techniques : il faut invoquer $div \vec{E} = 0$ pour tuer le terme de
gradient (sinon l'équation obtenue est fausse en présence de charges), et il faut justifier l'interversion
des dérivées — c'est le théorème de Schwarz, qui suppose la régularité des champs.

**Question 12**

**Stratégie.** On lit la structure de l'onde sur la phase $\omega t - kz$, puis on injecte l'expression dans
l'équation de d'Alembert pour obtenir la relation de dispersion. On n'oublie pas de vérifier $div \vec{E} = 0$,
qui est une contrainte indépendante.

**Rédaction.** Direction de propagation. La phase est $\phi = \omega t-kz$ ; à phase constante, $z$ croît avec
$t$ (puisque $k > 0$ et $\omega > 0$). L'onde se propage **selon** $+\widehat{e}_{z}$.
Polarisation. Le champ garde une direction fixe, $\widehat{e}_{x}$, et son amplitude est une sinusoïde réelle :
la polarisation est **rectiligne, selon** $\widehat{e}_{x}$.
Pourquoi une O.P.P.H. **Plane** : la phase ne dépend de la position que par $z$, donc les surfaces
équiphases sont les plans $z =$ cte, sur lesquels le champ est uniforme (il ne dépend ni de $x$ ni de $y$).
**Progressive** : le champ ne dépend de $z$ et $t$ que par la combinaison $t - z/c$ (une fois la relation
de dispersion établie), donc le profil se translate sans déformation. **Harmonique** : la dépendance
temporelle est sinusoïdale à une unique pulsation $\omega$.
$2$
Relation de dispersion. $\vec{E} = E_{0} cos(\omega t - kz)\widehat{e}_{x}$ ne dépend que de $z$ et $t$, donc $\vec{\Delta}\vec{E} = \frac{\partial E_{x}}{\partial z^{2}}\widehat{e}_{x} =$

$-k^{2}E_{0} cos(\omega t - kz)\widehat{e}_{x}$ et $\frac{\partial^{2}E\vec}{\partial t^{2}} = -\omega^{2}E_{0} cos(\omega t - kz)\widehat{e}_{x}$. L'équation de d'Alembert impose donc,

pour tout $(z,t)$, $\bigl(-k^{2} + \omega^{2}/c^{2}\bigr)E_{0} cos(\omega t - kz) = 0$, soit

$k^{2} = \frac{\omega^{2}}{c^{2}}$ et, puisque $k > 0$ et $\omega > 0, k = \frac{\omega}{c}$

Il faut de plus vérifier Maxwell-Gauss : $div \vec{E} = \partial E_{x}/\partial x = 0$ puisque $E_{x}$ ne dépend pas de $x$ — la
condition est satisfaite, la solution est bien acceptable. La relation $\omega = ck$ est linéaire : la vitesse de
phase $v_{\phi} = \omega/k = c$ est indépendante de $\omega$, le vide est non dispersif. $\square$

**Commentaire du correcteur.** L'oubli fréquent est $div \vec{E} = 0$ : ici elle est satisfaite d'office,
mais c'est justement parce que $\vec{E}$ est transverse à $\widehat{e}_{z}$ ; si l'on avait proposé $\vec{E} = E_{0} cos(\omega t-kz)\widehat{e}_{z}$, la
même équation de d'Alembert serait vérifiée et pourtant l'onde serait inacceptable. Il faut donc le
dire. Second point : « Vérifier qu'elle est acceptable à condition que » appelle une double implication
de fait — on montre que la relation de dispersion est nécessaire et suffisante; il suffit ici d'exhiber
l'équivalence, l'annulation devant valoir pour tout $(z,t)$.

**Question 13**

**Stratégie.** On obtient $\vec{B}$ par Maxwell-Faraday, en intégrant en temps. La constante d'intégration
(champ statique superposé) est nulle pour une onde.
**Rédaction.** Pour $\vec{E} = E_{x}(z,t)\widehat{e}_{x}$,

$\bigl( \bigr) \bigl( \bigr) \bigl( \bigr)$
$r\vec{o}t\vec{E} = \frac{\partial E_{z}}{\partial y} - \frac{\partial E_{y}}{\partial z} \widehat{e}_{x}+ \frac{\partial E_{x}}{\partial z} - \frac{\partial E_{z}}{\partial x} \widehat{e}_{y}+ \frac{\partial E_{y}}{\partial x} - \frac{\partial E_{x}}{\partial y} \widehat{e}_{z} = \frac{\partial E_{x}}{\partial z} \widehat{e}_{y} = k E_{0} sin(\omega t-kz)\widehat{e}_{y}.$

Maxwell-Faraday donne alors $\frac{\partial B\vec}{\partial t} = -kE_{0} sin(\omega t - kz)\widehat{e}_{y}$, qui s'intègre en $\vec{B} = \frac{kE_{0}}{\omega} cos(\omega t - kz)\widehat{e}_{y}$

(la constante d'intégration, champ statique, est nulle pour une onde). Avec $k/\omega = 1/c$ :

$\vec{B}(M,t) = \frac{E_{0}}{c} cos(\omega t - kz)\widehat{e}_{y} = \frac{e_{z} \wedge E\vec(M,t)}{c}\widehat$

Caractéristiques de l'onde.
— Onde **transverse électromagnétique** : $\vec{E} \perp \widehat{e}_{z}$ et $\vec{B} \perp \widehat{e}_{z}$ ; aucun des deux champs n'a de
composante longitudinale.
— $(\vec{E},\vec{B},\widehat{e}_{z})$ forme un trièdre **direct** et orthogonal; on a la structure locale de l'onde plane $\vec{B} =$
$\vec{k} \wedge \vec{E}/\omega$ avec $\vec{k} = k\widehat{e}_{z}$.
— Les deux champs sont **en phase** et de normes liées par $\Vert\vec{B}\Vert = \Vert\vec{E}\Vert/c$ (donc $B_{0} \ll E_{0}$ en unités
SI, ce qui explique que la force magnétique de Lorentz soit négligeable devant la force électrique
pour une charge non relativiste).

— L'onde est **polarisée rectilignement** et se propage à $c$ sans dispersion ni atténuation.
$\square$

$x$
$\vec{E}$

$z$

$y \vec{B}$
$(\vec{E},\vec{B},\widehat{e}_{z})$ direct, $\Vert\vec{B}\Vert = \Vert\vec{E}\Vert/c$

**Figure 4** – Structure de l'O.P.P.H. à un instant donné : $\vec{E}$ selon $\widehat{e}_{x}$, $\vec{B}$ selon $\widehat{e}_{y}$, en phase, propagation
selon $+\widehat{e}_{z}$. Les deux champs s'annulent aux mêmes abscisses, ce qui est la signature du caractère
progressif (une onde stationnaire les mettrait en quadrature).

**Commentaire du correcteur.** L'erreur mécanique la plus fréquente est le calcul du rotationnel :
pour $\vec{E} = E_{x}(z)\widehat{e}_{x}$, le résultat est $+\partial_{z}E_{x} \widehat{e}_{y}$ et non $-\partial_{z}E_{x} \widehat{e}_{y}$. Le contrôle est immédiat et doit être
fait : le trièdre $(\vec{E},\vec{B},\widehat{e}_{z})$ obtenu doit être direct, ici $\widehat{e}_{x} \wedge \widehat{e}_{y} = \widehat{e}_{z}$. Autre exigence : « Résumer les
principales caractéristiques » n'est pas une invitation à la paraphrase — on attend transversalité,
trièdre direct, phase, rapport des normes.

**Question 14**

**Stratégie.** Vecteur de Poynting $\vec{\Pi} = \vec{E} \wedge \vec{B}/\mu_{0}$, puis moyenne temporelle en utilisant $\langle cos^{2}\rangle =$
$1/2$, puis flux à travers $\mathscr{S}$ .

**Rédaction.**

$\vec{\Pi} = \frac{E\vec \wedge B\vec}{\mu_{0}} = \frac{1}{\mu_{0}} E_{0} cos(\omega t - kz) \frac{E_{0}}{c} cos(\omega t - kz)(\widehat{e}_{x} \wedge \widehat{e}_{y})$

$2 2 2 2$
$\vec{\Pi}(M,t) = \frac{E_{0}}{\mu_{0}c} cos (\omega t - kz)\widehat{e}_{z} = \varepsilon_{0} cE_{0} cos (\omega t - kz)\widehat{e}_{z}$

(on a utilisé $\mu_{0}\varepsilon_{0}c^{2} = 1$, donc $1/\mu_{0}c = \varepsilon_{0}c$). Le vecteur de Poynting est dirigé selon la propagation,
et de signe constant : l'onde transporte l'énergie uniquement vers les $z$ croissants.
La moyenne temporelle de $cos^{2}$ sur une période vaut $1/2$, donc $\langle\vec{\Pi}\rangle = \frac{1}{2}\varepsilon_{0}cE_{0}^{2} \widehat{e}_{z}$. La surface $\mathscr{S}$
étant orthogonale à $\widehat{e}_{z}$ et orientée selon $e_{z}$, $\vec{\Pi}$ y est uniforme et le flux vaut
$\frac{\widehat}{\vec 2}$
$\langle\mathcal{P}\rangle = \langle\Pi\rangle \cdot \mathscr{S} \widehat{e}_{z} = \frac{1}{2} \varepsilon_{0} cE_{0} \mathscr{S}$

$\square$

**Commentaire du correcteur.** $\langle cos^{2}\rangle = 1/2$ : le facteur $1/2$ est le plus oublié de tout l'électromagnétisme. Vérification dimensionnelle recommandée : $\varepsilon_{0}cE_{0}^{2}$ est en $F \cdot m^{-1} \cdot m \cdot s^{-1} \cdot V^{2} \cdot m^{-2} =$
$W \cdot m^{-2}$, donc $\langle\mathcal{P}\rangle$ est bien une puissance. Attention enfin à ne pas confondre $\langle\vec{\Pi}\rangle$ (surfacique) et
$\langle\mathcal{P}\rangle$ (intégrée) : l'énoncé demande la seconde, en fonction de $\mathscr{S}$ .

**Question 15**

**Stratégie.** Bilan de photons : la puissance moyenne est le produit du débit de photons par
l'énergie d'un photon.

**Rédaction.** Chaque photon transporte $\mathcal{E}_{\gamma} = h\nu = hc/\lambda$. Si $dN_{\gamma}/dt$ photons traversent $\mathscr{S}$ par
unité de temps, la puissance moyenne transportée est $\langle\mathcal{P}\rangle = \frac{dN_{\gamma}}{dt} h\nu$, d'où

$\frac{dN_{\gamma}}{dt} = \frac{\langle\mathcal{P}\rangle}{h\nu} = \frac{\langle\mathcal{P}\rangle\lambda}{hc}$

$\square$

**Commentaire du correcteur.** La question est courte et doit le rester; l'unique piège est
d'exprimer le résultat en $\nu$ alors que l'énoncé impose $\lambda$ (il liste $\langle\mathcal{P}\rangle$, $h$, $c$ et $\lambda$). Une bonne habitude :
vérifier l'ordre de grandeur — pour $\langle\mathcal{P}\rangle = 1$ W dans le visible, on trouve $\sim 3 \times 10^{18}$ photons par
seconde, ce qui rend compte du caractère insoupçonnable de la granularité de la lumière à l'échelle
macroscopique.

**Question 16**

**Stratégie.** Le cœur de la partie II. On compte les photons contenus dans le cylindre de longueur
$cdt$ s'appuyant sur $\mathscr{S}$ , on identifie l'énergie qui traverse $\mathscr{S}$ au flux de $\vec{\Pi}$, puis on donne à chaque
photon son impulsion $\mathcal{E}_{\gamma}/c$ (masse nulle) pour construire la densité volumique d'impulsion.
**Rédaction.** Énergie traversant $\mathscr{S}$ . Pendant $dt$, les photons qui franchissent $\mathscr{S}$ sont ceux contenus dans le cylindre de base $\mathscr{S}$ et de longueur $cdt$ (tous se déplacent à $c$ selon $\widehat{e}_{z}$), soit $n_{\gamma} \mathscr{S} cdt$
photons. D'où
$\delta\mathcal{E} = n_{\gamma} h\nu \mathscr{S} cdt$

Lien avec le vecteur de Poynting. Par définition du vecteur de Poynting, l'énergie électromagnétique
traversant $\mathscr{S}$ pendant $dt$ vaut $\delta\mathcal{E} = \langle\vec{\Pi}\rangle\cdot\mathscr{S} e_{z} dt = \Vert\langle\vec{\Pi}\rangle\Vert\mathscr{S} dt$. En identifiant les deux expressions :
$\frac{\widehat}{\Vert\langle\Pi\vec \rangle\Vert = n_{\gamma} h\nu c}$

c'est-à-dire : la densité volumique d'énergie électromagnétique $u = \Vert\langle\vec{\Pi}\rangle\Vert/c$ vaut $n_{\gamma}h\nu$, ce qui était
attendu.
$\sqrt{p\vec \cdot p\vec c^{2} + m^{2}c^{4}}$
Densité volumique d'impulsion. Le photon est de masse nulle : la relation $\mathcal{E} =$
donne avec $m = 0$
$\mathcal{E}_{\gamma} = \Vert\vec{p}_{\gamma}\Vert c =\Rightarrow \vec{p}_{\gamma} = \frac{h\nu}{c} \widehat{e}_{z}$

(la direction est celle de la propagation). En multipliant par le nombre de photons par unité de
volume :
$\vec{p}_{\gamma,vol} = n_{\gamma} \frac{h\nu}{c} \widehat{e}_{z} = \frac{\Vert\langle\Pi\vec \rangle\Vert}{c^{2}} \widehat{e}_{z} = \frac{\langle\Pi\vec \rangle}{c^{2}} = \frac{\langle E\vec \wedge B\vec\rangle}{\mu_{0}c^{2}}.$

Comme $\mu_{0}c^{2} = 1/\varepsilon_{0}$, on identifie

$\vec{p}_{\gamma,vol} = \xi \vec{E} \wedge \vec{B}$ avec $\xi = \varepsilon_{0} = \frac{1}{\mu_{0}c^{2}}$

Interprétation. Le champ électromagnétique n'est pas seulement un réservoir d'énergie : il possède
une impulsion répartie en volume, de densité $\varepsilon_{0}\vec{E} \wedge \vec{B} = \vec{\Pi}/c^{2}$. C'est ce résultat, et lui seul, qui
permettra de dénouer le paradoxe de la partie II.B. $\square$

**Commentaire du correcteur.** Le raisonnement du « cylindre $cdt$ » doit être écrit : c'est lui
qui fait apparaître le facteur $c$, et c'est ce facteur $c$ qui, combiné à $p = \mathcal{E}/c$, produit le $1/c^{2}$ final. Une
copie qui écrit directement $\delta\mathcal{E} = n_{\gamma}h\nu \mathscr{S}$ (sans $cdt$) obtient une équation dimensionnellement fausse
et un $\xi$ faux. Attention aussi à la moyenne : $n_{\gamma}$ désigne un nombre moyen par unité de volume, donc
c'est $\langle\vec{\Pi}\rangle$ qui lui est relié; la relation $\vec{p}_{vol} = \varepsilon_{0}\vec{E} \wedge \vec{B}$ vaut, elle, instantanément.

**II.B — Mise en rotation d'une coquille par extinction d'un moment magnétique**

**Question 17**

**Stratégie.** On raisonne sur la source réelle, la spire de courant d'axe $(O,\widehat{e}_{z})$, et non sur le
vecteur $\vec{s}$ (qui est un pseudo-vecteur : lui appliquer directement les règles de symétrie conduit à des
contresens). On énonce les invariances, puis les plans de symétrie et d'antisymétrie des courants,
puis on applique le principe de Curie au champ électrique induit, qui est un vrai vecteur.
**Rédaction.** La source. Le moment $\vec{s}(t) = s(t)\widehat{e}_{z}$ est créé par une petite spire circulaire de centre
$O$, contenue dans le plan $(O,\widehat{e}_{x},\widehat{e}_{y})$ et d'axe $(O,\widehat{e}_{z})$, parcourue par un courant $i(t)$.
Invariance. La spire est invariante par toute rotation autour de $(O,\widehat{e}_{z})$ : aucune grandeur créée
par elle ne dépend de $\varphi$.
Plans remarquables des courants.
— Tout plan contenant l'axe $(O,\widehat{e}_{z})$ — par exemple le plan méridien $\Pi^{\ast} = (O,\widehat{e}_{r},\widehat{e}_{z})$ passant par $M$
— transforme la spire en elle-même mais inverse le sens du courant : c'est un plan d' **antisymétrie**
de la distribution de courants.
— Le plan de la spire $(O,\widehat{e}_{x},\widehat{e}_{y})$ laisse le courant invariant : c'est un plan de **symétrie** des courants.
Principe de Curie. Le champ électrique induit est un vrai vecteur (vecteur polaire), engendré
par la même distribution de courants. Les symétries des causes se retrouvent dans les effets :
— $M$ appartient au plan d'antisymétrie $\Pi^{\ast} = (O,\widehat{e}_{r},\widehat{e}_{z})$; un vrai vecteur créé par une distribution
admettant $\Pi^{\ast}$ comme plan d'antisymétrie est, en tout point de $\Pi^{\ast}$, **orthogonal** à ce plan. Or
$\Pi^{\ast}$ est engendré par $(\widehat{e}_{r},\widehat{e}_{\theta})$ : donc $\vec{E}(M,t\right)$ est porté par $\widehat{e}_{\varphi}$.
— L'invariance par rotation autour de $(O,\widehat{e}_{z}$ interdit toute dépendance en $\varphi$.
Ainsi
$\vec{E}(M,t) = E_{\varphi}(r,\theta,t)\widehat{e}_{\varphi}$

Contrôle de cohérence. Le champ $\vec{B}$ donné par l'énoncé se réécrit, avec $\vec{s} = s\widehat{e}_{z} = s(cos\theta \widehat{e}_{r}-sin\theta \widehat{e}_{\theta})$ :

$\vec{B}(M,t) = \frac{\mu_{0} s(t)}{4\pi r^{3}}\bigl(2cos\theta \widehat{e}_{r} + sin\theta \widehat{e}_{\theta}\bigr),$

sans composante selon $\widehat{e}_{\varphi}$ et sans dépendance en $\varphi$ — exactement le comportement complémentaire
attendu pour un pseudo-vecteur : $\vec{B}$ est contenu dans le plan d'antisymétrie des courants, là où $\vec{E}$
lui est orthogonal. $\square$

**Commentaire du correcteur.** La faute décisive est d'appliquer à $\vec{s}$ les règles valables pour
un vecteur ordinaire : $\vec{s}$ est axial, et le plan qui « contient » $\vec{s}$ est justement celui où le courant
s'inverse. C'est pour cela que l'énoncé conseille explicitement de « raisonner sur la spire de courant
». Deuxième exigence : l'énoncé demande de montrer l'indépendance en $\varphi$ — l'invariance par rotation
doit être énoncée comme telle, ce n'est pas une évidence gratuite. Le calcul explicite de $\vec{B}$ dans la
base sphérique n'est pas demandé, mais il vaut d'être fait : il sert directement en Q18 et confirme la
direction trouvée.

**Question 18**

**Stratégie.** La forme intégrale de Maxwell-Faraday relie la circulation de $\vec{E}$ le long de $\Gamma$ au flux
de $\vec{B}$ à travers une surface quelconque s'appuyant sur $\Gamma$. Le choix de la calotte sphérique de rayon
$a$ est le bon : $\vec{B} \cdot d\vec{S}$ n'y fait intervenir que la composante radiale, la seule simple.

**Rédaction.** Maxwell-Faraday. $r\vec{o}t\vec{E} = -\frac{\partial B\vec}{\partial t}$. Pour un contour fermé $\Gamma$ fixe s'appuyant sur une

surface $\mathscr{S}$ orientée de manière cohérente (règle du tire-bouchon), le théorème de Stokes donne la

forme intégrale
$\vec{E} \cdot d\vec{\ell} = -\frac{d}{dt} \int_{\mathscr{S}}\int \vec{B} \cdot d\vec{S} = -\frac{d\Phi}{dt}$
$\oint_{\Gamma}$

(la dérivée temporelle peut sortir de l'intégrale car $\Gamma$ et $\mathscr{S}$ sont fixes).
Flux à travers la calotte. $\Gamma$ est orienté selon $\widehat{e}_{\varphi}$ ; d'après la règle du tire-bouchon, la calotte $\mathscr{S}$
qu'il faut retenir est celle qui contient le pôle nord, orientée par la normale sortante $\widehat{e}_{r}$. Sur la sphère
de rayon $a$, $d\vec{S} = a^{2} sin\theta^{\prime} d\theta^{\prime} d\varphi^{\prime} \widehat{e}_{r}$, et d'après le calcul de la Q17 $\vec{B} \cdot \widehat{e}_{r} = \frac{\mu_{0}s(t)}{4\pi a^{3}} 2cos\theta^{\prime}$. Ainsi

$\theta \prime 2 \prime \prime \prime \prime \prime$
$\Phi = \int_{0}^{2\pi}d\varphi\int_{0}^{\prime} \frac{\mu_{0}s(t)}{4\pi a^{3}} 2cos\theta a sin\theta d\theta = \frac{\mu_{0}s(t)}{a} \int_{0}^{\theta} cos\theta sin\theta d\theta .$

Or $\int_{0}^{\theta} cos\theta^{\prime} sin\theta^{\prime} d\theta^{\prime} = \bigl[\frac{1}{2} sin^{2} \theta^{\prime}\bigr]_{0}^{\theta} = \frac{1}{2} sin^{2} \theta$, d'où

$\Phi = \frac{\mu_{0} s(t)}{2a} sin^{2} \theta =\Rightarrow n = 2$

$\square$

$z \widehat{e}r$

calotte $\mathscr{S}$

$\frac{\rho = asin\theta}{\theta}$
$\Gamma$

$a$
$\widehat{e}_{\varphi}$
$\vec{s}(t)$

$O$

**Figure 5** – La coquille de rayon $a$, le dipôle $\vec{s}(t)$ en $O$ et le cercle $\Gamma$ tracé à la colatitude $\theta$, de
rayon $\rho = asin\theta$, orienté selon $\widehat{e}_{\varphi}$. La surface de calcul du flux est la calotte $\mathscr{S}$ s'appuyant sur $\Gamma$ et
contenant le pôle nord, orientée par $\widehat{e}_{r}$ conformément à la règle du tire-bouchon.

**Commentaire du correcteur.** Trois pièges. (i) L'orientation : si l'on choisit la calotte sud
(également valable), sa normale est $-\widehat{e}_{r}$ et le flux change de signe; le signe de $E_{\varphi}$ à la Q19 suivrait,
mais la circulation de $\vec{E}$ changerait aussi de signe et le résultat final serait identique. Il faut sim-
plement rester cohérent d'un bout à l'autre. (ii) Ne prendre que le terme en $2cos\theta$ : la composante
$sin\theta \widehat{e}_{\theta}$ ne contribue pas au flux à travers une portion de sphère (elle est tangente), c'est précisément
l'intérêt du choix de surface. (iii) La formule dipolaire est donnée « loin de $O$ » et on l'applique en
$r = a$ : c'est licite parce que la spire génératrice est petite devant $a$ — cela mérite une ligne, l'énoncé
encourageant à signaler les initiatives prises.

**Question 19**

**Stratégie.** On combine la direction trouvée en Q17 ( $\vec{E} = E_{\varphi}\widehat{e}_{\varphi}$, sans dépendance en $\varphi$) et le flux
de la Q18 : la circulation le long de $\Gamma$ se calcule alors trivialement, et l'équation de Maxwell-Faraday

intégrale livre $E_{\varphi}$.
**Rédaction.** Reprenons le calcul de la Q18 pour un rayon $r$ quelconque : le flux à travers la
calotte sphérique de rayon $r$ limitée par le cercle de colatitude $\theta$ vaut $\Phi(r,\theta,t) = \frac{\mu_{0}s(t)}{2r} sin^{2} \theta$ (le

calcul est identique, $a$ étant remplacé par $r$).
D'après la Q17, $\vec{E} = E_{\varphi}(r,\theta,t)\widehat{e}_{\varphi}$. Le long du cercle de rayon $r sin\theta$, $d\vec{\ell} = r sin\theta d\varphi\widehat{e}_{\varphi}$ et $E_{\varphi}$ est
constant (indépendant de $\varphi$), donc

$\oint_{\Gamma}$
$\vec{E} \cdot d\vec{\ell} = 2\pi r sin\theta E_{\varphi}(r,\theta,t).$

L'équation de Maxwell-Faraday intégrale donne alors

$\bigl( 2 \bigr) 2$
$2\pi r sin\theta E_{\varphi} = -\frac{d}{dt} \frac{\mu_{0}s(t)}{2r} sin \theta = -\frac{\mu_{0} sin \theta}{2r} \frac{ds}{dt},$

soit

$\vec{E}(M,t) = -\frac{\mu_{0}}{4\pi r^{2}} sin\theta \frac{ds}{dt} \widehat{e}_{\varphi}$ et, sur la coquille $(r = a), \vec{E} = -\frac{\mu_{0} sin\theta}{4\pi a^{2}} \frac{ds}{dt} \widehat{e}_{\varphi}$

Vérification de signe. Pendant l'extinction, $ds/dt < 0$ : $E_{\varphi} > 0$, le champ induit est orienté selon
$+\widehat{e}_{\varphi}$. C'est cohérent avec la loi de modération de Lenz : le champ induit tend à faire circuler des
charges positives dans le sens qui recrée le flux disparaissant. $\square$

**Commentaire du correcteur.** Le résultat n'a de sens que parce que $E_{\varphi}$ ne dépend pas de $\varphi$
(Q17) : c'est ce qui permet de sortir $E_{\varphi}$ de la circulation. Il faut le dire, sinon la ligne $\oint = 2\pi r sin\theta E_{\varphi}$
est un abus. Second point : le rayon du cercle est $r sin\theta$, pas $r$ — l'oubli du $sin\theta$ change tout le
poids angulaire et fait échouer l'intégrale de la Q21 (on obtiendrait $sin^{2}$ au lieu de $sin^{3}$, et donc un
résultat sans rapport avec l'intégrale fournie en données).

**Question 20**

**Stratégie.** Force élémentaire sur la charge portée par $d\mathscr{S}$ , puis moment par rapport à l'axe. Le
moment par rapport à un axe se calcule par le bras de levier : seule la composante orthoradiale de
la force contribue.
**Rédaction.** L'élément de surface $d\mathscr{S}$ de la coquille porte la charge $dq = \sigma d\mathscr{S}$ et subit la force
électrique
$d\vec{F}_{e} = \sigma d\mathscr{S} \vec{E} = -\frac{\mu_{0} \sigma sin\theta}{4\pi a^{2}} \frac{ds}{dt} d\mathscr{S} e_{\varphi}$
$\frac{\widehat}{--\rightarrow}$

Le moment de cette force par rapport à l'axe $(O,\widehat{e}_{z})$ vaut, avec $OM = a\widehat{e}_{r}$ :
$\Bigl(--\rightarrow \Bigr)$
$d\mathscr{M}_{e,z} = OM \wedge d\vec{F}_{e} \cdot \widehat{e}_{z} = (a\widehat{e}_{r} \wedge dF_{\varphi} \widehat{e}_{\varphi}) \cdot \widehat{e}_{z} = -adF_{\varphi} \widehat{e}_{\theta} \cdot \widehat{e}_{z} = asin\theta dF_{\varphi},$

puisque $\widehat{e}_{r} \wedge \widehat{e}_{\varphi} = -\widehat{e}_{\theta}$ et $\widehat{e}_{\theta} \cdot \widehat{e}_{z} = -sin\theta$. On reconnaît le bras de levier $asin\theta$, distance de $M$ à
l'axe. Avec $d\mathscr{S} = a^{2} sin\theta d\theta d\varphi$ :

$d\mathscr{M}_{e,z} = -\frac{\mu_{0} \sigma a}{4\pi} \frac{ds}{dt} sin^{3} \theta d\theta d\varphi$

$\square$

**Commentaire du correcteur.** L'apparition de $sin^{3} \theta$ n'est pas fortuite : un $sin\theta$ vient du
champ (Q19), un du bras de levier, un de l'élément de surface. C'est elle qui justifie que l'énoncé
fournisse $\int_{0}^{\pi} sin^{3} xdx = 4/3$; obtenir autre chose que $sin^{3} \theta$ est le signal d'une erreur en amont.
Second point : le moment par rapport à un axe est un scalaire (projection du moment vectoriel sur
$--\rightarrow$
$\widehat{e}_{z}$); il ne faut pas confondre $d\mathscr{M}_{e,z}$ avec $\Vert OM \wedge d\vec{F}_{e}\Vert$.

**Question 21**

**Stratégie.** Intégration sur toute la coquille : $\theta$ de $0$ à $\pi$, $\varphi$ de $0$ à $2\pi$. L'intégrale angulaire est
celle fournie en données.
**Rédaction.** La coquille entière est décrite par $\theta \in [0,\pi]$ et $\varphi \in [0,2\pi]$. L'intégrande étant à
variables séparées :
$\mathscr{M}_{e,z} = -\frac{\mu_{0}\sigma a}{4\pi} \frac{ds}{dt} \int_{0}^{2\pi}d\varphi\int_{0}^{\pi} sin^{3} \theta d\theta = -\frac{\mu_{0}\sigma a}{4\pi} \frac{ds}{dt} \times 2\pi \times \frac{4}{3},$

soit
$\mathscr{M} = -\frac{2}{3} \mu \sigma a \frac{ds}{dt}$
$\frac{e,z 0}{c \mathscr{M}_{e,z} > 0 (pour \sigma > 0}$

Pendant l'extinction $ds/dt < 0$, don ) : le moment tend à faire tourner la
coquille dans le sens direct autour de $\widehat{e}_{z}$. $\square$

**Commentaire du correcteur.** Deux bornes à ne pas manquer : $\theta$ va de $0$ à $\pi$ (toute la sphère,
pas seulement la calotte de la Q18) et $\varphi$ de $0$ à $2\pi$. Une intégration sur $[0,\pi/2]$ donnerait la moitié.
Remarquer que $\mathscr{M}_{e,z}$ ne dépend pas de $\theta$ ni de la géométrie fine : c'est un résultat global, ce qui
rend la Q22 immédiate.

**Question 22**

**Stratégie.** Théorème du moment cinétique appliqué au solide en rotation autour de l'axe fixe
$(O,\widehat{e}_{z})$ : $J\dot{\omega} = \mathscr{M}_{z}$. L'équation s'intègre directement car le second membre est une dérivée exacte.

**Rédaction.** La coquille est un solide en rotation autour de l'axe fixe $(O,\widehat{e}_{z})$, de moment d'inertie
$J = \frac{2}{3}ma^{2}$ ; son moment cinétique par rapport à cet axe vaut $L_{z} = J\omega$ où $\omega$ est sa vitesse angulaire.
Le théorème du moment cinétique scalaire (référentiel galiléen, axe fixe), en ne retenant que l'action
électrique, s'écrit
$J \frac{d\omega}{dt} = \mathscr{M}_{e,z} =\Rightarrow \frac{2}{3}ma^{2} \frac{d\omega}{dt} = -\frac{2}{3}\mu_{0}\sigma a \frac{ds}{dt},$ soit $\frac{d\omega}{dt} = -\frac{\mu_{0}\sigma}{ma} \frac{ds}{dt}.$

Les deux membres sont des dérivées exactes : on intègre entre l'état initial ( $\omega = 0$, $s = s_{0}$) et l'état
final ( $\omega = \omega_{F}$, $s = 0$) :

$\omega_{F} - 0 = -\frac{\mu_{0}\sigma}{ma} (0 - s_{0}) =\Rightarrow \omega_{F} = \frac{\mu_{0} \sigma s_{0}}{ma}$

Remarquable : $\omega_{F}$ ne dépend ni de la durée de l'extinction, ni de la loi $s(t)$ suivie — seule compte
la variation totale de $s$.
Pourquoi la force magnétique ne contribue pas au moment selon $(O,\widehat{e}_{z})$. Un élément de charge
$dq$ situé en $M = a\widehat{e}_{r}$ a la vitesse $\vec{v} = \omega \widehat{e}_{z} \wedge a\widehat{e}_{r} = \omega asin\theta \widehat{e}_{\varphi}$ (car $\widehat{e}_{z} \wedge \widehat{e}_{r} = sin\theta \widehat{e}_{\varphi}$) : elle est
orthoradiale. Or $\vec{B}$ n'a de composantes que selon $\widehat{e}_{r}$ et $\widehat{e}_{\theta}$ (Q17). Donc

$\vec{v} \wedge \vec{B} = \omega asin\theta \widehat{e}_{\varphi} \wedge (B_{r}\widehat{e}_{r} + B_{\theta}\widehat{e}_{\theta}) = \omega asin\theta (B_{r} \widehat{e}_{\theta} - B_{\theta} \widehat{e}_{r}),$

puisque $\widehat{e}_{\varphi} \wedge\widehat{e}_{r} = \widehat{e}_{\theta}$ et $\widehat{e}_{\varphi} \wedge\widehat{e}_{\theta} = -\widehat{e}_{r}$. La force magnétique $dq\vec{v} \wedge\vec{B}$ n'a donc **aucune composante**
**selon** $\widehat{e}_{\varphi}$. Or on a vu en Q20 que seule la composante orthoradiale contribue au moment par
rapport à $(O,\widehat{e}_{z})$ (les composantes selon $\widehat{e}_{r}$ et $\widehat{e}_{\theta}$ donnent un moment orthogonal à $\widehat{e}_{z}$ ou nul). La
force magnétique ne contribue donc pas à $\mathscr{M}_{z}$. $\square$

**Commentaire du correcteur.** Le point de rigueur est de prouver que la force magnétique
n'a pas de composante orthoradiale, produits vectoriels écrits en toutes lettres, et non de l'affirmer.
L'argument « $\vec{v}\wedge\vec{B}$ est perpendiculaire à $\vec{v}$ donc ne travaille pas » est hors sujet : ne pas travailler et ne
pas exercer de moment sont deux propriétés distinctes. Enfin, l'intégration doit se faire entre les deux
états, non par une résolution de l'équation différentielle : c'est ce qui rend le résultat indépendant
de la loi d'extinction, ce qui mérite d'être souligné.

**Question 23**

**Stratégie.** La partie II.A a établi que le champ possède une impulsion volumique $\varepsilon_{0}\vec{E} \wedge \vec{B}$. Il
$--\rightarrow \Bigl( \Bigr)$
suffit d'en déduire un moment cinétique volumique $OM \wedge \varepsilon_{0}\vec{E} \wedge \vec{B}$ et de le calculer dans l'état

initial. Le paradoxe se dissout si ce moment cinétique de champ vaut exactement $J\omega_{F}$.
**Rédaction.** L'idée. Le système $\{\vec{s}$ - coquille $\}$ n'est pas constitué de la seule matière : il contient
aussi le champ électromagnétique. D'après la Q16, celui-ci porte une densité volumique d'impulsion
$--\rightarrow \Bigl( \Bigr)$
$\varepsilon_{0}\vec{E} \wedge \vec{B}$, donc une densité volumique de moment cinétique $OM \wedge \varepsilon_{0}\vec{E} \wedge \vec{B}$ . Le moment cinétique

total (matière $+$ champ) se conserve; ce qui semble apparaître dans la coquille a simplement été
prélevé sur le champ.
Vérification quantitative. Dans l'état initial ( $s = s_{0}$ constant, coquille immobile) coexistent :
— le champ électrostatique de la coquille de charge $Q = 4\pi a^{2}\sigma$ : nul pour $r < a$ (théorème de
Gauss, charge intérieure nulle) et $\vec{E} = \frac{Q}{4\pi\varepsilon_{0}r^{2}}\widehat{e}_{r} = \frac{\sigma a^{2}}{\varepsilon_{0}r^{2}}\widehat{e}_{r}$ pour $r > a$;

— le champ magnétostatique du dipôle, $\vec{B} = \frac{\mu_{0}s_{0}}{4\pi r^{3}} (2cos\theta \widehat{e}_{r} + sin\theta \widehat{e}_{\theta})$.

La densité volumique d'impulsion vaut, pour $r > a$ (elle est nulle à l'intérieur où $\vec{E} = \vec{0}$), avec
$\widehat{e}_{r} \wedge \widehat{e}_{r} = \vec{0}$ et $\widehat{e}_{r} \wedge \widehat{e}_{\theta} = \widehat{e}_{\varphi}$ :

$2$
$\vec{p}_{vol} = \varepsilon_{0}\vec{E} \wedge \vec{B} = \frac{\mu_{0} \sigma a s_{0} sin\theta}{4\pi r^{5}} \widehat{e}_{\varphi}.$

Elle est purement orthoradiale : l'impulsion du champ « tourne » autour de l'axe $(O,\widehat{e}_{z})$. Son moment
par rapport à cet axe utilise le même bras de levier $r sin\theta$ qu'en Q20, et $d\tau = r^{2} sin\theta dr d\theta d\varphi$ :

$L_{champ,z} = \int_{a}^{+\infty}\int_{0}^{\pi}\int_{0}^{2\pi}(r sin\theta) \frac{\mu_{0}\sigma a s_{0} sin\theta}{4\pi r^{5}} r sin\theta dr d\theta d\varphi$
$2 2$

$= \frac{\mu_{0}\sigma a s_{0}}{4\pi} \int_{a}^{+\infty}\frac{dr}{r^{2}} \int_{0}^{\pi}sin \theta d\theta \int_{0}^{2\pi}d\varphi,$
$2 3$

$\{ =\}_{1}\{_{/a} \} \{ =\}_{4}\{_{/3} \} \{ =\}_{2}\{_{\pi} \}$

soit
$L_{champ,z} = \frac{2}{3} \mu_{0} \sigma as_{0}$

Or le moment cinétique final de la coquille vaut $J\omega_{F} = \frac{2}{3}ma^{2} \times \frac{\mu_{0}\sigma s_{0}}{ma} = \frac{2}{3}\mu_{0}\sigma as_{0}$ :

$J \omega_{F} = L_{champ,z}$

Résolution du paradoxe. Avant l'extinction, la coquille est immobile mais le système n'a pas un
moment cinétique nul : le champ en porte exactement $\frac{2}{3}\mu_{0}\sigma as_{0}$, stocké dans la région $r > a$ où
coexistent le champ électrique de la coquille et le champ magnétique du dipôle. Quand $s$ s'éteint,
$\vec{B} \rightarrow \vec{0}$ et le moment cinétique du champ s'annule : il a été intégralement transféré à la matière.
Le moment cinétique total est conservé à chaque instant; le paradoxe ne venait que d'un inventaire
incomplet du système. $\square$

$z$

$\vec{E}$

sortant $\vec{p}_{vol}$ rentrant
$\vec{s}_{0}$

$O$
$\vec{E} = \vec{0}$

$\vec{B}$

**Figure 6** – État initial : le champ électrique radial de la coquille et le champ magnétique du dipôle
coexistent pour $r > a$. Leur produit vectoriel $\vec{p}_{vol} = \varepsilon_{0}\vec{E} \wedge \vec{B}$ est orthoradial, porté par $+\widehat{e}_{\varphi}$. Dans
cette coupe méridienne (abscisse orientée par la distance à l'axe, ordonnée par $\widehat{e}_{z}$), le caractère direct
du trièdre cylindrique impose $\widehat{e}_{\varphi}$ rentrant à droite et sortant à gauche : l'impulsion du champ tourne
autour de $(O,\widehat{e}_{z})$ dans le sens direct et porte le moment cinétique $\frac{2}{3}\mu_{0}\sigma as_{0}$ qui sera restitué à la
coquille.

**Commentaire du correcteur.** L'énoncé demande une explication « qualitative » : la seule
mention du moment cinétique du champ, appuyée sur $\varepsilon_{0}\vec{E} \wedge \vec{B}$, répond à la question. Le calcul
ci-dessus n'est pas exigé, mais il est court et il transforme une intuition en preuve — l'égalité exacte
$J\omega_{F} = L_{champ,z}$ est le meilleur argument possible. Attention à un détail décisif : $\vec{E}$ est nul à l'intérieur
de la coquille (charge portée en surface), donc l'intégrale part de $r = a$ et non de $r = 0$ — c'est ce
qui la rend convergente et donne le bon coefficient. Enfin, ne pas invoquer une « force magnétique
oubliée » : la Q22 vient d'établir qu'elle ne produit aucun moment selon $\widehat{e}_{z}$.
## Partie III — La force de l'électron sur lui-même

**III.A — Moment cinétique d'un atome**

**Question 24**

**Stratégie.** Le noyau de Thomson est une boule uniformément chargée : c'est exactement la
distribution de la Q4, au signe de la charge près. On recopie le champ intérieur et on en déduit la
force sur l'électron.
**Rédaction.** Le noyau porte la charge $+e$ uniformément répartie dans la boule de centre $O$ et de
rayon $a$. Le calcul de la Q4 (mêmes symétries, même théorème de Gauss) donne pour $r \leqslant a$

$--\rightarrow$
$\vec{E}_{noy}(M) = \frac{e}{4\pi\varepsilon_{0}} \frac{r}{a^{3}} \widehat{e}_{r} = \frac{e}{4\pi\varepsilon_{0} a^{3}} OM$

(champ « de rappel », proportionnel à la distance au centre, dirigé vers l'extérieur pour une charge
positive).
$--\rightarrow$
L'électron, de charge $-e$, se déplaçant sur $(O,\widehat{e}_{x})$ à l'abscisse $x$, occupe la position $OM = x\widehat{e}_{x}$ ;
la force qu'il subit vaut
$\vec{F}_{noy} = (-e)\vec{E}_{noy} = -\frac{e^{2}}{4\pi\varepsilon_{0} a^{3}} x\widehat{e}_{x}.$

En identifiant à $\vec{F}_{noy} = -m_{e}\omega_{0}^{2} x\widehat{e}_{x}$ :

$\omega_{0}^{2} = \frac{e^{2}}{4\pi\varepsilon_{0} m_{e} a^{3}} = \frac{e\chi}{m_{e} a^{3}} =\Rightarrow \omega_{0} = \surd_{\frac{e}{4\pi\varepsilon_{0} m_{e} a^{3}}}$

La force est bien une force de rappel élastique : le modèle de Thomson fait de l'électron un oscillateur
harmonique, ce qui est tout l'intérêt du modèle. $\square$

**Commentaire du correcteur.** Le signe est ici doublement piégeux : le champ du noyau est
sortant (charge $+e$) mais la force sur l'électron est rentrante (charge $-e$), d'où le rappel. Deuxième
piège : la formule $\vec{F} = -m_{e}\omega_{0}^{2}x\widehat{e}_{x}$ n'est valable que tant que l'électron reste à l'intérieur de la boule
( $\vert x\vert \leqslant a$); au-delà la force redevient newtonienne en $1/r^{2}$. L'énoncé se place implicitement dans le
premier cas, mais le préciser est le genre de vigilance qui distingue une copie.

**Question 25**

**Stratégie.** Oscillateur harmonique, conditions initiales données : résolution immédiate. L'énergie
mécanique est constante en l'absence de rayonnement, sa moyenne est donc elle-même.
**Rédaction.** Le principe fondamental de la dynamique projeté sur $\widehat{e}_{x}$ donne $m_{e}\ddot{x} = -m_{e}\omega_{0}^{2}x$,
soit $\ddot{x} + \omega_{0}^{2}x = 0$. La solution générale est $x(t) = Acos(\omega_{0}t) + B sin(\omega_{0}t)$; $x(0) = x_{0}$ impose $A = x_{0}$
et $\dot{x}(0) = 0$ impose $B = 0$ :
$\frac{x(t) = x_{0} cos(\omega_{0}t)}{2 2}$

L'énergie mécanique vaut $\mathcal{E} = \frac{1}{2}m_{e}\dot{x}^{2} + \frac{1}{2}m_{e}\omega_{0}x$ (l'énergie potentielle associée à $\vec{F}_{noy} = -m_{e}\omega_{0}^{2}x\widehat{e}_{x}$
est $\mathcal{E}_{p} = \frac{1}{2}m_{e}\omega_{0}^{2}x^{2}$, nulle en $x = 0$). En remplaçant :

$\mathcal{E} = \frac{1}{2}m_{e}\omega_{0}^{2}x_{0}^{2} sin^{2}(\omega_{0}t) + \frac{1}{2}m_{e}\omega_{0}^{2}x_{0}^{2} cos^{2}(\omega_{0}t) = \frac{1}{2}m_{e}\omega_{0}^{2}x_{0}^{2},$

constante — le système est conservatif. Sa moyenne sur une période lui est donc égale :

$\langle\mathcal{E}\rangle = \frac{1}{2} m_{e} \omega_{0}^{2} x_{0}^{2}$

$\square$

**Commentaire du correcteur.** Il faut dire pourquoi $\langle\mathcal{E}\rangle$ vaut $\mathcal{E}$ : parce que l'énergie mécanique
est conservée, la force de rappel étant la seule force et étant conservative. Le raccourci « je moyenne
l'énergie cinétique et l'énergie potentielle » donne le même nombre mais rate l'argument. Piège de
calcul : $\langle\mathcal{E}_{c}\rangle = \langle\mathcal{E}_{p}\rangle = \frac{1}{4}m_{e}\omega_{0}^{2}x_{0}^{2}$ chacune — leur somme, pas chacune, vaut le résultat encadré.

**Question 26**

**Stratégie.** On applique Larmor à l'accélération de l'électron oscillant, on moyenne sur une
période, puis on exprime le résultat au moyen de $\langle\mathcal{E}\rangle$ pour obtenir une équation différentielle du
premier ordre — c'est le régime quasi-statique décrit par l'énoncé.
**Rédaction.** L'accélération vaut $\gamma = \ddot{x} = -\omega_{0}^{2}x_{0} cos(\omega_{0}t)$, donc $\langle\gamma^{2}\rangle = \omega_{0}^{4}x_{0}^{2}\langle cos^{2}\rangle = \frac{1}{2}\omega_{0}^{4}x_{0}^{2}$. La
formule de Larmor donne $2 4 2$
$\langle\mathcal{P}\rangle = \frac{e^{2}\langle\gamma^{2}\rangle}{6\pi\varepsilon_{0}c^{3}} = \frac{e \omega_{0}x_{0}}{12\pi\varepsilon_{0}c^{3}}.$

Or $x_{0}^{2} = 2\langle\mathcal{E}\rangle/(m_{e}\omega_{0}^{2})$ d'après la Q25, d'où

$2 2$
$\langle\mathcal{P}\rangle = \Gamma\langle\mathcal{E}\rangle$ avec $\Gamma = \frac{e \omega_{0}}{6\pi\varepsilon_{0} m_{e} c^{3}}$

Équation différentielle. En régime quasi-statique, l'énergie mécanique moyenne varie lentement et
le théorème de la puissance mécanique s'écrit : la variation d'énergie mécanique est l'opposée de la
puissance rayonnée,
$\frac{d\langle\mathcal{E}\rangle}{dt} = -\langle\mathcal{P}\rangle =\Rightarrow \frac{d\langle\mathcal{E}\rangle}{dt} + \Gamma\langle\mathcal{E}\rangle = 0$

Équation linéaire du premier ordre à coefficient constant, dont la solution est

$\langle\mathcal{E}\rangle(t) = \mathcal{E}_{0} e^{-\Gamma t}$

Application numérique pour $\lambda_{0} = 486,1$ nm. La pulsation vaut $\omega_{0} = 2\pi c/\lambda_{0} = 2\pi \times \frac{3,0 \times 10^{8}}{4,861 \times 10^{-7}} =$

$2\pi \times 6,17 \times 10^{14} = 3,9 \times 10^{15} rad \cdot s^{-1}$, donc $\omega_{0}^{2} = 1,5 \times 10^{31} s^{-2}$. En utilisant la donnée groupée
$e^{2}/6\pi\varepsilon_{0}c^{3} = 5,7 \times 10^{-54}$ :

$\Gamma = \frac{e^{2}}{6\pi\varepsilon_{0}c^{3}} \cdot \frac{\omega_{0}}{m_{e}} = 5,7 \times 10 \times \frac{1,5 \times 10^{31}}{9,1 \times 10^{-31}} =\Rightarrow \Gamma \simeq 9,4 \times 10 s$
$2 -54 7 -1$

soit une durée caractéristique $1/\Gamma \simeq 1,1\times10^{-8} s \simeq 11$ ns, qui est bien l'ordre de grandeur des durées
de vie radiatives mesurées pour les niveaux excités des atomes. $\square$

**Commentaire du correcteur.** Trois vigilances. (i) Le facteur $1/2$ de $\langle cos^{2}\rangle$ : sans lui, $\Gamma$ est
doublé. (ii) Le signe du bilan énergétique : l'énergie diminue, donc $d\langle\mathcal{E}\rangle/dt = -\langle\mathcal{P}\rangle$ avec $\langle\mathcal{P}\rangle > 0$;
un signe $+$ donnerait une exponentielle croissante, absurde. (iii) L'énoncé prend soin de justifier le
régime quasi-statique (« l'expression de $\langle\mathcal{E}\rangle$ reste semblable... mais simplement dépend du temps
») : cette hypothèse doit être citée, car c'est elle qui autorise à traiter $x_{0}$ comme lentement variable
dans une moyenne calculée à $x_{0}$ constant. La Q27 en fournira justement la validation.

**Question 27**

**Stratégie.** Le train d'onde est le paquet émis pendant la durée caractéristique d'émission $1/\Gamma$;
il s'étend sur $\mathcal{L} = c/\Gamma$. On compare ensuite $1/\Gamma$ à la période $T_{0}$ pour valider a posteriori la moyenne
effectuée en Q26.
**Rédaction.** L'émission dure typiquement $\tau_{ém} = 1/\Gamma$; pendant ce temps le front de l'onde
parcourt $c/\Gamma$ :
$\mathcal{L} \simeq \frac{c}{\Gamma} = \frac{3,0 \times 10^{8}}{9,4 \times 10^{7}} \simeq 3,2$ m

Commentaire. Un train d'onde de quelques mètres — soit $\mathcal{L}/\lambda_{0} \simeq 3,2/(4,9 \times 10^{-7}) \simeq 6,6 \times 10^{6}$
oscillations. C'est très grand devant la longueur d'onde, ce qui légitime le modèle de l'onde quasimonochromatique. C'est aussi l'ordre de grandeur de la longueur de cohérence temporelle d'une raie
atomique isolée, et c'est ce qui rend possibles les interférences à grande différence de marche. (En
pratique, les élargissements Doppler et collisionnel réduisent fortement cette longueur; la largeur
spectrale associée à ce seul amortissement radiatif sera chiffrée en Q29.)
Justification du calcul. La période d'oscillation vaut $T_{0} = \lambda_{0}/c = 4,861 \times 10^{-7}/3,0 \times 10^{8} =$
$1,6 \times 10^{-15}$ s. On compare :

$\frac{1/\Gamma}{T_{0}} = \frac{1,1 \times 10^{-8}}{1,6 \times 10^{-15}} \simeq 6,6 \times 10^{6} \gg 1.$

L'amortissement est donc totalement négligeable sur une période : l'électron effectue des millions
d'oscillations quasi sinusoïdales avant que son amplitude n'ait sensiblement varié. C'est exactement
l'hypothèse quasi-statique de la Q26 — moyenner sur une période en gardant $x_{0}$ constant, puis faire
varier lentement $x_{0}$ — qui se trouve ainsi validée. $\square$

**Commentaire du correcteur.** L'énoncé pose deux questions : estimer $\mathcal{L}$ puis justifier le calcul
de la Q26 par la comparaison $1/\Gamma$ contre $T_{0}$. Les deux doivent être traitées; la seconde n'est pas une
redite, c'est la validation de l'hypothèse de séparation des échelles de temps sans laquelle toute la
Q26 est illégitime. Piège numérique : $\mathcal{L} = c/\Gamma$ et non $c\Gamma$ — un contrôle d'homogénéité suffit ( $\Gamma$ est
en $s^{-1}$).

**Question 28**

**Stratégie.** On calcule la puissance moyenne de $\vec{F}_{rad}$ sur une période et on l'intègre par parties;
le terme tout intégré s'annule par périodicité, et il reste $-m_{e}\tau\langle\ddot{x}^{2}\rangle$, à comparer à Larmor.
...
**Rédaction.** La puissance instantanée de $\vec{F}_{rad} = m_{e}\tau x \widehat{e}_{x}$ sur l'électron de vitesse $\vec{v} = \dot{x}\widehat{e}_{x}$ vaut
...
$\mathcal{P}_{rad} = \vec{F}_{rad} \cdot\vec{v} = m_{e}\tau x \dot{x}$. Sa moyenne sur une période $T_{0}$ s'intègre par parties, en posant $u = \dot{x}$ et
$\prime$ ... $\prime 1$
$v = x$ (donc $u = \ddot{x}$ et $v = \ddot{x}$), toutes ces fonctions étant de classe $\mathcal{C}$ et $T_{0}$-périodiques :

$\left( \right)$
$\langle\mathcal{P}_{rad}\rangle = \frac{m_{e}\tau}{T_{0}} \int_{0}^{T0} x \dot{x}dt = \frac{m_{e}\tau}{T_{0}} \left( \ddot{x}\dot{x} 0 -\int_{0}^{T0} \ddot{x} dt\right) = -m_{e} \tau \langle\ddot{x} \rangle = -m_{e} \tau \langle\gamma \rangle,$
... $\Bigl[ \Bigr]^{T0} 2 2 2$

$\{ =\}\{_{0} \}$

le crochet étant nul parce que $\ddot{x}\dot{x}$ prend la même valeur en $0$ et en $T_{0}$ (périodicité). La puissance
moyenne de $\vec{F}_{rad}$ est donc négative : c'est bien une force de freinage.

L'énergie perdue par l'électron est celle rayonnée : $\langle\mathcal{P}\rangle = -\langle\mathcal{P}_{rad}\rangle = m_{e}\tau\langle\gamma^{2}\rangle$. En confrontant à
la formule de Larmor $\langle\mathcal{P}\rangle = e^{2}\langle\gamma^{2}\rangle/6\pi\varepsilon_{0}c^{3}$, valable pour toute valeur de $\langle\gamma^{2}\rangle$, on identifie

$\tau = \frac{e^{2}}{6\pi\varepsilon_{0} m_{e} c^{3}} = \frac{\Gamma}{\omega^{2}}$

$0$

la seconde égalité résultant de $\Gamma = e^{2}\omega_{0}^{2}/6\pi\varepsilon_{0}m_{e}c^{3}$ (Q26). Numériquement, $\tau = 5,7 \times 10^{-54}/9,1 \times$
$10^{-31} \simeq 6,3 \times 10^{-24}$ s. $\square$

**Commentaire du correcteur.** L'annulation du terme tout intégré doit être justifiée par la
périodicité de $\ddot{x}\dot{x}$; c'est le seul point technique de la question et l'énoncé l'annonce en écrivant «
grâce à une intégration par parties ». Piège de signe : $\langle\mathcal{P}_{rad}\rangle$ est négative et $\langle\mathcal{P}\rangle$ positive — ce sont
deux quantités opposées, pas égales. Enfin, $\vec{F}_{rad}$ ne reproduit la perte d'énergie qu'en moyenne sur
une période, pas instantanément : ce n'est pas une force de freinage ordinaire, et l'énoncé prend
d'ailleurs soin d'écrire « moyennée sur une période d'oscillation $T_{0}$ ».

**Question 29**

**Stratégie.** Comparaison des ordres de grandeur pour la condition de perturbation; puis méthode
...
perturbative : on remplace $x$ , qui n'apparaît que dans le terme d'ordre 1, par sa valeur à l'ordre 0
tirée de l'équation non perturbée. On obtient une équation d'oscillateur amorti classique dont on lit
$Q$.
**Rédaction.** Condition. À l'ordre 0 le mouvement est sinusoïdal de pulsation $\omega_{0}$ et d'amplitude
... $3$
$x_{0}$, donc $\vert x \vert \sim \omega_{0}x_{0}$ et $\vert x\vert \sim x_{0}$. On compare :

$\frac{\Vert F\vec_{rad}\Vert}{\Vert F\vec_{noy}\Vert} \sim \frac{m_{e}\tau \omega_{0}x_{0}}{m_{e}\omega^{2}x_{0}} = \tau \omega_{0}.$
$3$

$0$

La force de rayonnement est donc perturbative si et seulement si

$\tau \omega_{0} \ll 1 \Leftarrow\Rightarrow \tau \ll \frac{1}{\omega_{0}} ($ soit $\tau \ll T_{0})$

Numériquement $\tau\omega_{0} = 6,3 \times 10^{-24} \times 3,9 \times 10^{15} \simeq 2,4 \times 10^{-8} \ll 1$ : la condition est très largement
satisfaite.
Équation à l'ordre 1. L'équation complète du mouvement est

$2$ ... $2$ ...
$m_{e}\ddot{x} = -m_{e}\omega_{0}x + m_{e}\tau x \Leftarrow\Rightarrow \ddot{x} + \omega_{0}x = \tau x .$

Le second membre est un infiniment petit d'ordre 1 : on peut y remplacer $x$ par sa valeur d'ordre
0, l'erreur commise étant d'ordre 2. À l'ordre 0, $\ddot{x} = -\omega_{0}^{2}x$; en dérivant cette relation une fois,
... $2$
$x = -\omega_{0}\dot{x}$. En reportant :
$\ddot{x} + \tau \omega_{0}^{2} \dot{x} + \omega_{0}^{2} x = 0$

C'est l'équation canonique d'un oscillateur harmonique amorti, $\ddot{x}+ \frac{\omega_{0}}{Q}\dot{x}+\omega_{0}^{2}x = 0$, par identification

du coefficient de $\dot{x}$ :
$\frac{\omega_{0}}{Q} = \tau \omega_{0}^{2} =\Rightarrow Q = \frac{1}{\tau \omega_{0}} = \frac{\omega_{0}}{\Gamma}$

Application numérique.

$Q = \frac{1}{\tau \omega_{0}} = \frac{\omega_{0}}{\Gamma} = \frac{3,9 \times 10^{15}}{9,4 \times 10^{7}} =\Rightarrow Q \simeq 4,1 \times 10^{7}$

Commentaire. Un facteur de qualité de quelques $10^{7}$ est colossal (un circuit $RLC$ soigné plafonne vers
$10^{2}$, un résonateur mécanique de laboratoire vers $10^{6}$) : l'oscillateur atomique est extraordinairement
peu amorti. Deux lectures équivalentes : d'une part $Q = \omega_{0}/\Gamma = 2\pi \times \frac{1/\Gamma}{T_{0}}$, ce qui redonne bien

$2\pi \times6,6\times10^{6} \simeq 4,1\times10^{7}$ à partir du rapport calculé en Q27 — les deux questions sont cohérentes;
d'autre part $1/Q = \Gamma/\omega_{0} \simeq 2,4\times10^{-8}$ est la largeur spectrale relative naturelle de la raie ( $\Delta\omega/\omega_{0} =$
$\Delta\lambda/\lambda_{0} = 1/Q$), soit $\Delta\lambda \simeq \lambda_{0}/Q \simeq 1,2 \times 10^{-14}$ m. C'est la finesse intrinsèque des raies spectrales
atomiques. $\square$
... $2$
**Commentaire du correcteur.** Le point délicat est la légitimité du remplacement $x \rightarrow -\omega_{0}\dot{x}$ :
...
il ne vaut que parce que $x$ figure uniquement dans un terme déjà d'ordre 1, l'erreur induite étant
d'ordre 2. Le dire explicitement est ce que l'énoncé demande par « en s'aidant d'une étude du mouvement à l'ordre 0 ». Sans cette précaution, l'équation exacte du troisième ordre possède des solutions
parasites en $e^{t/\tau}$ (« solutions auto-accélérées ») dépourvues de sens physique : c'est précisément ce
que le traitement perturbatif évite. Piège d'identification : la forme canonique fait intervenir $\omega_{0}/Q$
et non $2\lambda$ ou $\omega_{0}Q$; un contrôle rapide — plus l'amortissement est faible, plus $Q$ est grand — évite
l'inversion.

$)t($
$x$
$x_{0}$

$1/\Gamma$
$t$
$-x_{0}$

**Figure 7** – Allure de $x(t)$ pour l'oscillateur amorti par rayonnement (amortissement fortement
exagéré : ici $Q \simeq 38$, contre $4,1 \times 10^{7}$ en réalité). L'enveloppe $\pm x_{0}e^{-\Gamma t/2}$ décroît en un temps $2/\Gamma$,
l'énergie $\propto x_{0}^{2}$ en $1/\Gamma$. À l'échelle réelle, l'électron effectuerait $\sim 10^{7}$ oscillations avant que l'amplitude
n'ait diminué de moitié.

**Question 30**

**Stratégie.** On applique la formule d'opérateur $(\vec{A} \cdot g\vec{ra}d)\vec{B}$ fournie en données, avec $\vec{A} = \vec{v}$ et
$\vec{B} = \vec{F}_{noy}$. La force du noyau étant centrale et radiale, ne dépendant que de $r$, la plupart des termes
s'annulent.
**Rédaction.** La force du noyau dérive de $\mathcal{E}_{p}(r)$ :

$\vec{F}_{noy} = -g\vec{ra}d\mathcal{E}_{p}(r) = -\frac{d\mathcal{E}_{p}}{dr} \widehat{e}_{r},$

c'est-à-dire $F_{noy,r}(r) = -\mathcal{E}_{p}^{\prime}(r)$ et $F_{noy,\theta} = 0$, avec une dépendance en $r$ seulement.

En polaires, $\vec{v} = \dot{r} \widehat{e}_{r} + r\dot{\theta} \widehat{e}_{\theta}$. La formule donnée, appliquée avec $\vec{A} = \vec{v}$ et $\vec{B} = \vec{F}_{noy}$, s'écrit

$\bigl( \bigr) \bigl( \bigr)$
$(\vec{v} \cdot g\vec{ra}d)\vec{F}_{noy} = v_{r}\frac{\partial F_{r}}{\partial r} + \frac{v_{\theta}}{r} \frac{\partial F_{r}}{\partial\theta} - \frac{v_{\theta}F_{\theta}}{r} \widehat{e}_{r} + v_{r}\frac{\partial F_{\theta}}{\partial r} + \frac{v_{\theta}}{r} \frac{\partial F_{\theta}}{\partial\theta} + \frac{v_{\theta}F_{r}}{r} \widehat{e}_{\theta},$

$\{ = \dot{r}_{F_{r}^{\prime}(r}\}_{)}\{_{+ 0 - 0} \} \{ = 0 + 0\}_{+}\{_{\dot{\theta} Fr(r)} \}$

les annulations venant de $F_{\theta} \equiv 0$ et de $\partial F_{r}/\partial\theta = 0$ ( $F_{r}$ ne dépend que de $r$). Donc

$\Bigl( \prime_{\prime} \prime \Bigr)$
$\vec{F}_{rad} = \tau -\dot{r} \mathcal{E}_{p}(r)\widehat{e}_{r} - \dot{\theta} \mathcal{E}_{p}(r)\widehat{e}_{\theta} ,$

et la résultante des forces subies par l'électron s'écrit

$\bigl[ 2 \bigr]$
$\vec{F} = \vec{F}_{noy} + \vec{F}_{rad} = - \frac{d\mathcal{E}_{p}}{dr} + \tau \dot{r} \frac{d \mathcal{E}_{p}}{dr^{2}} \widehat{e}_{r} - \tau \dot{\theta} \frac{d\mathcal{E}_{p}}{dr} \widehat{e}_{\theta}$

Le fait notable est l'apparition d'une composante orthoradiale : c'est elle, et elle seule, qui pourra
modifier le moment cinétique (Q31). $\square$
**Commentaire du correcteur.** La formule de $(\vec{A}\cdot g\vec{ra}d)\vec{B}$ est fournie précisément parce qu'elle
n'est pas au programme : il faut la recopier et l'appliquer terme à terme, en justifiant chaque
annulation. Le terme le plus facile à perdre est $+v_{\theta}F_{r}/r$ dans la composante orthoradiale : il ne
provient pas d'une dérivation de $\vec{F}$ mais de la variation de la base polaire ( $d\widehat{e}_{r}/d\theta = \widehat{e}_{\theta}$). Or c'est lui
qui porte toute la partie III — l'oublier annule la composante $\widehat{e}_{\theta}$ et rend les Q31 et Q32 impossibles.

**Question 31**

**Stratégie.** Théorème du moment cinétique en $O$ (point fixe d'un référentiel galiléen). Seule la
composante orthoradiale de $\vec{F}$ produit un moment; on relie ensuite $\dot{\theta}$ à $\vec{L}_{O}$ pour obtenir une équation
fermée.
$--\rightarrow$
**Rédaction.** Le mouvement étant plan, avec $OM = r \widehat{e}_{r}$ et $\vec{v} = \dot{r} \widehat{e}_{r} + r\dot{\theta} \widehat{e}_{\theta}$ :

$--\rightarrow 2$
$\vec{L}_{O} = OM \wedge m_{e}\vec{v} = r \widehat{e}_{r} \wedge m_{e}(\dot{r} \widehat{e}_{r} + r\dot{\theta} \widehat{e}_{\theta}) = m_{e} r \dot{\theta} \widehat{e}_{z}.$

Le théorème du moment cinétique en $O$, point fixe du référentiel galiléen d'étude, donne

$\frac{dL\vec_{O}}{dt} = OM \wedge \vec{F} = r \widehat{e}_{r} \wedge (F_{r} \widehat{e}_{r} + F_{\theta} \widehat{e}_{\theta}) = r F_{\theta} \widehat{e}_{z}.$
$--\rightarrow$

D'après la Q30, $F_{\theta} = -\tau\dot{\theta} \mathcal{E}_{p}^{\prime}(r)$, donc

$\frac{dL\vec_{O}}{dt} = -\tau r \dot{\theta} \frac{d\mathcal{E}_{p}}{dr} \widehat{e}_{z}.$

Or $\vec{L}_{O} = m_{e}r^{2}\dot{\theta} \widehat{e}_{z}$, donc $\dot{\theta} \widehat{e}_{z} = \frac{L\vec_{O}}{m_{e}r^{2}}$ (le mouvement étant supposé non radial, $r /= 0$). En substi-

tuant :
$\frac{dL\vec_{O}}{dt} = -\tau r \frac{d\mathcal{E}_{p}}{dr} \cdot \frac{L\vec_{O}}{m_{e} r^{2}},$

soit exactement la forme annoncée :

$\frac{dL\vec_{O}}{dt} = f(r) \frac{d\mathcal{E}_{p}(r)}{dr} \vec{L}_{O}$ avec $f(r) = -\frac{\tau}{m_{e} r}$

$\square$
**Commentaire du correcteur.** La composante radiale de $\vec{F}$ ne doit pas être oubliée dans le
calcul puis constatée nulle en moment : $\widehat{e}_{r} \wedge \widehat{e}_{r} = \vec{0}$, il faut l'écrire. Deuxième point : l'égalité
$\dot{\theta}\widehat{e}_{z} = \vec{L}_{O}/(m_{e}r^{2})$ suppose $r /= 0$ — c'est le cas dégénéré à exclure, l'électron passant par le centre.
Enfin, remarquer que $f(r) < 0$ dès que $\mathcal{E}_{p}$ est croissante (force attractive) : le moment cinétique
décroît toujours, ce qui est physiquement obligatoire pour un rayonnement.

**Question 32**

**Stratégie.** On spécialise la relation de la Q31 au rappel harmonique. Le facteur $r$ se simplifie
exactement, ce qui donne une équation différentielle linéaire à coefficient constant : c'est le miracle
du potentiel harmonique.
**Rédaction.** Si $\vec{F}_{noy} = -m_{e}\omega_{0}^{2}r \widehat{e}_{r}$, alors $F_{r} = -\mathcal{E}_{p}^{\prime}(r) = -m_{e}\omega_{0}^{2}r$, donc $\frac{d\mathcal{E}_{p}}{dr} = m_{e}\omega_{0}^{2}r$ (et

$\mathcal{E}_{p}(r) = \frac{1}{2}m_{e}\omega_{0}^{2}r^{2}$, à une constante près). La relation de la Q31 devient

$\frac{dL\vec_{O}}{dt} = -\frac{\tau}{m_{e}r} \cdot m_{e}\omega_{0}^{2}r \vec{L}_{O} = -\tau \omega_{0}^{2} \vec{L}_{O} = -\Gamma\vec{L}_{O},$

où l'on a reconnu $\Gamma = \tau\omega_{0}^{2}$ (Q28). Le coefficient étant constant, chaque composante s'intègre en une
exponentielle, la direction de $\vec{L}_{O}$ restant fixe :

$\vec{L}_{O}(t) = \vec{L}_{O}(0) e^{-\Gamma t}$

Durée caractéristique.
$\tau_{L} = \frac{1}{\Gamma} = \frac{1}{\tau \omega^{2}} \simeq 1,1 \times 10^{-8}$ s

$0$
pour la raie bleue — la même constante de temps que celle de l'énergie (Q26), ce qui est cohérent :
l'orbite se contracte en conservant sa forme.
Où passe le moment cinétique perdu? Il est emporté par le champ électromagnétique rayonné. La
partie II a établi que le champ possède une densité volumique d'impulsion $\varepsilon_{0}\vec{E}\wedge\vec{B}$, donc une densité
$--\rightarrow$
volumique de moment cinétique $OM \wedge (\varepsilon_{0}\vec{E} \wedge \vec{B})$; le rayonnement d'un électron en mouvement
circulaire est polarisé circulairement dans l'axe et transporte effectivement du moment cinétique. Le
moment cinétique total, matière $+$ champ, se conserve : c'est exactement le mécanisme du paradoxe
de la partie II.B, ici pris dans l'autre sens (la matière cède au champ ce que la coquille recevait de
lui). $\square$

**Commentaire du correcteur.** L'énoncé pose trois questions et il faut les trois. La dernière —
« où passe le moment cinétique perdu? » — est le point de couture de tout le sujet : répondre « il est
perdu » ou « il est dissipé » manque l'idée, puisque rien ne se perd. Piège de calcul : la simplification
du $r$ n'a lieu que pour la force harmonique; pour une force newtonienne en $1/r^{2}$, $\mathcal{E}_{p}^{\prime} \propto 1/r^{2}$ et
le coefficient dépendrait de $r$ — l'exponentielle simple disparaîtrait, comme le confirmera la partie
III.B où $r(t)$ suit une loi en racine cubique.

**III.B — Stabilité d'un atome classique**

**Question 33**

**Stratégie.** Trois demandes distinctes : la force, l'uniformité (projection du PFD sur $\widehat{e}_{\theta}$), puis $v$,
$T$ et $\mathcal{E}$ par la projection sur $\widehat{e}_{r}$ et un bilan énergétique.
**Rédaction.** Force coulombienne exercée par le noyau (charge $+Ze$) sur l'électron (charge $-e$) à
la distance $r$ :
$\vec{F} = -\frac{Z e^{2}}{4\pi\varepsilon_{0} r^{2}} \widehat{e}_{r} = -\frac{Z e\chi}{r^{2}} \widehat{e}_{r}$

attractive, centrale, newtonienne.
Mouvement uniforme. En coordonnées polaires, l'accélération s'écrit $\vec{a} = (\ddot{r}-r\dot{\theta}^{2})\widehat{e}_{r}+(r\ddot{\theta}+2\dot{r}\dot{\theta})\widehat{e}_{\theta}$.
L'orbite étant circulaire, $r$ est constant : $\dot{r} = \ddot{r} = 0$ et $\vec{a} = -r\dot{\theta}^{2}\widehat{e}_{r} + r\ddot{\theta}\widehat{e}_{\theta}$. Le PFD projeté sur $\widehat{e}_{\theta}$
donne $m_{e}r\ddot{\theta} = F_{\theta} = 0$ (la force est purement radiale), donc $\ddot{\theta} = 0$ : $\dot{\theta}$ est constant, le mouvement
circulaire est **uniforme**.
Vitesse et période. La projection du PFD sur $\widehat{e}_{r}$ donne $-m_{e}\frac{v^{2}}{r} = -\frac{Ze\chi}{r^{2}}$ (avec $v = r\vert\dot{\theta}\vert$), soit

$\surd \surd$
$v = \frac{Z e\chi}{m_{e} r} = \frac{Ze^{2}}{4\pi\varepsilon_{0}m_{e}r}$

$\surd 2$
$T = \frac{2\pi r}{v} = 2\pi r \frac{m_{e}r}{Ze\chi} =\Rightarrow T = 2\pi \frac{m_{e} r^{3}}{Z e\chi}$ c'est-à-dire $\frac{T^{2}}{r^{3}} = \frac{4\pi m_{e}}{Ze\chi} =$ cte
$\surd$

La relation $T^{2} \propto r^{3}$ est la **troisième loi de Kepler**, ici transposée à l'interaction coulombienne —
les deux interactions étant toutes deux newtoniennes en $1/r^{2}$.
Énergie mécanique. $\mathcal{E}_{c} = \frac{1}{2}m_{e}v^{2} = \frac{Ze\chi}{2r}$ et $\mathcal{E}_{p} = -\frac{Ze\chi}{r}$ (énergie potentielle coulombienne, nulle

à l'infini), d'où
$\mathcal{E} = \mathcal{E}_{c} + \mathcal{E}_{p} = -\frac{Z e\chi}{2r} = -\frac{Z e^{2}}{8\pi\varepsilon_{0} r}$

Elle est négative (état lié) et croissante avec $r$ : perdre de l'énergie, c'est diminuer $r$. $\square$

**Commentaire du correcteur.** Le résultat $\mathcal{E} = -\mathcal{E}_{c} = \frac{1}{2}\mathcal{E}_{p}$ (théorème du viriel newtonien) est
un contrôle gratuit : si l'on ne le retrouve pas, il y a une erreur. Le piège de la question suivante est
déjà là : $\mathcal{E}$ croît avec $r$ tout en étant négative; rayonner de l'énergie fait donc descendre l'électron
et accélérer son mouvement. C'est le paradoxe apparent de la mécanique newtonienne (« chaleur
spécifique négative ») qu'il faut avoir en tête pour ne pas se tromper de signe en Q34.

**Question 34**

**Stratégie.** Bilan quasi-statique : $d\mathcal{E}/dt = -\mathcal{P}$, avec $\mathcal{E}(r)$ de la Q33 et $\mathcal{P}$ donné par Larmor
appliqué à l'accélération centripète. On obtient une équation à variables séparables. Pour le nombre
de tours, on intègre la fréquence instantanée en changeant de variable $t \rightarrow r$.
**Rédaction.** Équation différentielle. L'accélération de l'électron est centripète, de norme $\gamma =$
$\frac{v^{2}}{r} = \frac{Ze\chi}{m_{e} r^{2}}$ d'après la Q33. La formule de Larmor donne

$\mathcal{P} = \frac{e^{2}\gamma^{2}}{6\pi\varepsilon_{0}c^{3}} = \frac{e^{2}}{6\pi\varepsilon_{0}m_{e}c^{3}} m_{e} \frac{Z^{2}e^{2}\chi^{2}}{m^{2}r^{4}} = \frac{\tau Z^{2}e^{2}\chi^{2}}{m_{e} r^{4}}.$

$\{ =\}\{_{\tau} \} e$

Par ailleurs $\mathcal{E}(r) = -\frac{Ze\chi}{2r}$ donc $\frac{d\mathcal{E}}{dt} = \frac{Ze\chi}{2r^{2}} \frac{dr}{dt}$. Le bilan $d\mathcal{E}/dt = -\mathcal{P}$ s'écrit alors

$\frac{Ze\chi}{2r^{2}} \frac{dr}{dt} = -\frac{\tau Z^{2}e^{2}\chi^{2}}{m_{e}r^{4}} =\Rightarrow r^{2} \frac{dr}{dt} = -K$ avec $K = \frac{2\tau Z e\chi}{m_{e}} = \frac{Z e^{4}}{12\pi^{2}\varepsilon^{2}m^{2}c^{3}}$

$0 e$

Intégration. L'équation se réécrit $\frac{d}{dt}\bigl(r^{3}\bigr) = -3K$, d'où $r^{3}(t) = r_{0}^{3} - 3Kt$ :

$r(t) = \bigl(r_{0}^{3} - 3K t\bigr)^{1/3} (0 \leqslant t \leqslant t_{c})$

Temps d'effondrement. $r(t_{c}) = 0$ donne

$3 3$
$t_{c} = \frac{r_{0}}{3K} = \frac{m_{e} r_{0}}{6\tau Z e\chi}$

Application numérique (hydrogène, $Z = 1$, $r_{0} = 53$ pm). D'abord $\tau = e^{2}/(6\pi\varepsilon_{0}m_{e}c^{3}) = 5,7 \times$
$10^{-54}/9,1 \times 10^{-31} = 6,3 \times 10^{-24}$ s, puis

$K = \frac{2 \times 6,3 \times 10^{-24} \times 2,4 \times 10^{-28}}{9,1 \times 10^{-31}} \simeq 3,3 \times 10^{-21} m^{3} \cdot s^{-1},$

et $r_{0}^{3} = (5,3 \times 10^{-11})^{3} = 1,5 \times 10^{-31} m^{3}$, d'où

$t_{c} = \frac{1,5 \times 10^{-31}}{3 \times 3,3 \times 10^{-21}} =\Rightarrow t_{c} \simeq 1,5 \times 10^{-11}$ s

$\surd$
Nombre de tours. La fréquence instantanée est $\nu(r) = \frac{1}{T(r)} = \frac{\Omega(r)}{2\pi}$ avec $\Omega(r) = \frac{Ze\chi}{m_{e} r^{3}}$ (Q33). Le

nombre de tours vaut $N = \int_{0}^{tc} \nu dt$; on change de variable grâce à $dt = -r^{2}dr/K$ :

$N = \frac{1}{2\pi} \int_{r0}^{0} \frac{Ze\chi}{m_{e}r^{3}} -\frac{r^{2}}{K} dr = \frac{1}{2\pi K} \frac{Ze\chi}{m_{e}} \int_{0}^{r0} dr = \frac{1}{3\pi K} \frac{Ze\chi}{m_{e}} r_{0} .$
$\sqrt{r}\bigl( \bigr) \surd \surd \surd 3_{/2}$

En remplaçant $K = 2\tau Ze\chi/m_{e}$, il vient la forme compacte

$\sqrt{3}$
$\surd$
$N = \frac{1}{6\pi \tau} \frac{m_{e} r_{0}}{Z e\chi} = \frac{1}{6\pi \tau \Omega_{0}}$ avec $\Omega_{0} = \frac{Ze\chi}{m_{e}r^{3}}$

$0$

Application numérique. $\Omega_{0}^{2} = 2,4 \times 10^{-28}/(9,1 \times 10^{-31} \times 1,5 \times 10^{-31}) = 1,8 \times 10^{33}$, soit $\Omega_{0} \simeq$
$4,2 \times 10^{16} rad \cdot s^{-1}$ ;

$N = \frac{1}{6\pi \times 6,3 \times 10^{-24} \times 4,2 \times 10^{16}} =\Rightarrow N \simeq 2,0 \times 10^{5}$ tours

Conclusion. L'atome classique s'effondrerait en une dizaine de picosecondes, après seulement deux
cent mille révolutions. Aucune matière ne pourrait exister : l'électrodynamique classique est en
contradiction frontale avec l'existence même des atomes. $\square$

$y$

$\frac{r0 t}{noyau +Ze} x$
$= 0$

**Figure 8** – Trajectoire en spirale de l'électron rayonnant évolutions représentées, contre
$2,0 \times 10^{5}$ en réalité). Le rayon suit $r(\theta) = \bigl(r_{0}^{3/2} - \frac{3K}{2}\theta\surd^{\frac{(sept r}{m_{e}/Ze\chi}}\bigr)^{2/3}$ : la contraction s'accélère

brutalement à l'approche du noyau, où la puissance rayonnée diverge comme $1/r^{4}$.

**Commentaire du correcteur.** Quatre pièges. (i) Le signe : $dr/dt < 0$, l'orbite se contracte
— si l'on trouve $+K$, c'est que le signe de $d\mathcal{E}/dr$ a été manqué. (ii) L'accélération à injecter dans
Larmor est la centripète $v^{2}/r$, pas $dv/dt$ qui est nulle (mouvement uniforme) : c'est l'erreur qui
donne $\mathcal{P} = 0$ et un atome stable. (iii) Le nombre de tours n'est pas $t_{c}/T(r_{0})$ : la période diminue
au cours de la chute, il faut intégrer la fréquence instantanée. Le rapport entre les deux vaut ici un
facteur $2$ exactement ( $N = \Omega_{0}t_{c}/\pi = 2t_{c}/T(r_{0})$), qu'un candidat pressé perdrait. (iv) L'hypothèse
quasi-statique est explicitement fournie par l'énoncé : elle suppose la perte d'énergie faible sur une
période, ce qui cesse d'être vrai à l'approche du noyau — la valeur de $t_{c}$ est donc une estimation,
mais son ordre de grandeur est robuste puisque l'essentiel du temps s'écoule aux grands rayons.

**Question 35**

**Stratégie.** Question ouverte, à traiter en reliant explicitement les deux difficultés (Q32 : décroissance du moment cinétique; Q34 : effondrement) aux notions quantiques du programme, dont
la partie I.B a déjà donné le levier.
**Rédaction.** Les deux catastrophes ont la même origine : en physique classique, l'énergie et le
moment cinétique de l'électron peuvent prendre toutes les valeurs réelles, donc décroître continûment
sans borne inférieure. La mécanique quantique brise exactement cela.

— **Existence d'un état fondamental (réponse à la Q34).** L'électron n'est plus décrit par
une trajectoire mais par une fonction d'onde. L'inégalité de Heisenberg, exploitée dès la partie
I.B, impose que confiner l'électron dans une région de taille $a$ lui coûte une énergie cinétique
$\sim \hslash^{2}/2m_{e}a^{2}$ : le puits coulombien en $-1/a$ ne peut donc pas l'emporter jusqu'au bout, et l'énergie
mécanique admet un minimum atteint pour $a = a_{0}$, valant $-\mathcal{E}_{i}$ — soit, dans le modèle de
Feynman de la partie I.B, $a_{0} \simeq 46$ pm et $-\mathcal{E}_{i} \simeq -13$ eV (Q9 et Q10). L'atome ne peut pas
descendre plus bas : l'état fondamental est stable, il ne rayonne pas.
— **Quantification (réponse aux deux questions).** Les états liés forment un spectre discret.
L'atome ne peut donc pas perdre son énergie de façon continue : il ne peut que sauter d'un
niveau à un autre, en émettant un photon d'énergie $h\nu = \mathcal{E}_{initial} - \mathcal{E}_{final}$, ce qui explique les raies
spectrales — dont la raie bleue $\lambda_{0} = 486,1$ nm utilisée en Q26. Le moment cinétique est lui aussi
quantifié (multiples entiers de $\hslash$) : il ne peut pas décroître exponentiellement comme le prédit la
Q32, et l'état fondamental de l'hydrogène possède un moment cinétique orbital nul et définitif.
— **Ce que le modèle classique conserve de juste.** La formule de Larmor et l'amortissement
radiatif ne sont pas faux pour autant : ils décrivent correctement la durée de vie des niveaux

excités, dont on a trouvé $1/\Gamma \simeq 11$ ns (Q26) — ordre de grandeur exact. Le modèle classique
échoue uniquement à expliquer pourquoi la cascade s'arrête; c'est la quantification qui fournit le
plancher.

En un mot : la mécanique quantique remplace une descente continue et sans fin par un escalier dont
la dernière marche est l'état fondamental. $\square$

**Commentaire du correcteur.** Une question ouverte n'est pas une invitation à la dissertation :
ce qu'elle appelle, c'est de relier explicitement les deux difficultés nommées par l'énoncé (Q32 et
Q34) aux notions du programme — inégalité de Heisenberg, quantification de l'énergie dans les
atomes, émission de photons par transition entre niveaux. Le piège est de répondre « la mécanique
quantique interdit à l'électron de tomber sur le noyau » sans dire pourquoi : c'est le coût cinétique
du confinement, déjà quantifié en partie I, qui est l'argument. Enfin, il faut résister à la tentation
d'invoquer le principe d'exclusion de Pauli, sans rapport avec la question pour un atome à un seul
électron.
