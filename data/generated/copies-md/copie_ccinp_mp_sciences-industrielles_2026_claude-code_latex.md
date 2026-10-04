# Copie — Sciences industrielles de l'ingénieur

CCINP, session 2026 — filière MP (épreuve MP7SI, mutualisée avec e3a-Polytech)
Bering, le robot de marquage intelligent

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels
de SII (MPSI-MP, 2021) et d'informatique du tronc commun : c'est une copie, pas un corrigé du
jury. Aucune statistique, aucune remarque et aucun barème ne sont attribués à un rapport; les blocs
« commentaire du correcteur » ne signalent que les pièges intrinsèques des questions et les exigences
du programme.

**Note sur le Document Réponse.** L'épreuve se compose d'un sujet de 16 pages et d'un Document
Réponse de 16 pages, seul rendu. Le Document Réponse n'est pas reproduit ici : les questions qui s'y
appuient (Q25, Q28, Q31 à Q34, Q36 à Q38, Q40 à Q42, Q45, Q46) sont traitées en reconstruisant le
document manquant à partir des données du sujet — le tableau de la Q25, les diagrammes de Bode
de la Q31, le script Python de la partie V — puis en répondant sur cette reconstruction, qui est
explicitement redonnée à chaque fois. Les valeurs numériques utilisées pour les questions de lecture
graphique (Q20) sont relevées sur les tracés vectoriels de la figure 8 du sujet.

**Thème et fil directeur.** Le sujet suit un robot traceur de lignes à deux roues motrices arrière et
une ou deux roues folles avant. La partie I établit, par roulement sans glissement, les consignes de
vitesse des deux roues pour une ligne droite, un arc de cercle et un demi-tour sur place; c'est la loi
entrée-sortie cinématique du robot. La partie II fait tourner ce robot dans un virage et cherche la
vitesse de basculement : caractéristiques inertielles, torseur dynamique, principe fondamental de la
dynamique, lecture d'abaque. La partie III asservit l'angle de lacet : modèle du moteur à courant
continu, inertie équivalente, schéma-bloc, puis réglage complet d'un correcteur à avance de phase
confronté aux exigences de stabilité, rapidité et dépassement. La partie IV décrit par diagrammes
d'états quatre algorithmes de tracé d'un angle droit et hiérarchise leurs défauts de recouvrement. La
partie V (ITC) programme en Python l'optimisation de l'ordre de tracé des lignes.
Le fil directeur est celui de la validation : chaque partie conclut sur une exigence numérotée du
diagramme des exigences de la figure 18 (1.1.1 basculement, 1.1.3.2 asservissement du lacet, 1.2.2
normes de tracé, 1.2.3 optimisation du parcours). Une réponse qui ne revient pas à l'exigence ne
répond qu'à la moitié de la question.

**Carte stratégique.** Le sujet annonce cinq parties « toutes indépendantes »; c'est vrai au niveau des
dmpoaênrmtnieeessl,eafsnarsuéQxsu1àl7tl)a',tinslatiénprtaieerrutmireé:IdIliaIaeiprnaecsrht(aiQeîn1Ie7eQsets2t6us $\rightarrow$ nueiQvci2he7adîmnueasiy(sQslt'1èém $\rightarrow$ noeQnrc2éé $\rightarrow$ sorelQuc,3aQ $\rightarrow$ le1eQ8n4seutpiQutei1sl9aQsfo7on $\rightarrow$ ntcQtdioo8nn),cdlaaectcpreaasrnstisibfeelerIstI

(« quel que soit le résultat trouvé précédemment »), ce qui rend Q30 à Q33 indépendantes du reste.
— **Socle à expédier sans faute** (environ la moitié des points) : Q1 à Q9 (cinématique du roulement
sans glissement), Q10 à Q14 (barycentre, matrice d'inertie, Huygens), Q17, Q21 à Q23, Q39, Q42.
— **Questions discriminantes** : Q15–Q16 (dérivation d'un moment cinétique dans une base mobile,
avec le produit d'inertie $E$), Q19 (raisonnement sur le basculement sans calcul littéral fourni),
Q30 et Q32 (réglage du correcteur, valeurs demandées sous la forme $10^{p/q}$), Q35–Q36 (placement
rigoureux de $P_{B}$ et $P_{A}$), Q41 et Q45 (lecture fine du code).

— **Ordre conseillé** : I, puis III (la plus longue et la plus rentable, et la seule qui donne les exigences
chiffrées), puis V (l'ITC est courte et sûre), puis II, puis IV.
— **Pièges de rédaction récurrents** : ne jamais confondre $V\vec_{I_{d}\in2/0}$ (point du solide 2 coïncidant
avec $I_{d}$) et la vitesse du point géométrique $I_{d}$ ; ne pas dériver un vecteur de la base $\mathcal{B}_{1}$ comme
s'il était fixe; ne pas oublier que $\vec{z}_{1} = \vec{z}_{0}$, ce qui simplifie tout le sujet.
## Partie I — Étude du déplacement de Bering

$\vec{y}_{1}$
$Cg$ roue 3 (gauche) : extérieure
$a$
$\times V\vec_{P\in1/0} = V \vec{x}_{1}$
$a P \vec{x}1$
$C_{d}$ roue 2 (droite) : intérieure au virage

$\omega_{10} = -V/R < 0$ (sens horaire) $R\vec{y}1$

$\vec{y}_{0}$
$O$ (centre du virage)

$\vec{x}_{0}$

**F** csiôg **i** t **g** né **u** e$-$ s **r** d **e** $\vec{y}_{1}$ e **1** lvau–pVdaeurte $P$ ied,eIce'detesstqs-uàui-sd.dié $O$ rseigednsute,cleeôntcéeQndt1er8e,ladlaurorvuoieureadgqreou,iit$-O$ e$-$ d $\rightarrow P$ é2c.o $=$ Clle' $R$ e.s $\vec{y}t^{1}$ c:etleteceonriternetadtuiovnirqaugei fiexste dtoonucs ldeus

**Question Q1**

**Stratégie.** Chaque roue est en liaison pivot d'axe $(P,\vec{y}_{1})$ avec le châssis. Le torseur cinématique
d'une liaison pivot d'axe $(A,\vec{u})$ se réduit, en tout point $A$ de l'axe, à une résultante $\dot{\theta} \vec{u}$ et à un
mcoolimnéeanitrensuàl. $\vec{y}$ Le.s centres $C_{d}$ et $C_{g}$ appartiennent à cet axe puisque $-P-C\rightarrow_{d} = -a\vec{y}_{1}$ et $-P-C\rightarrow_{g} = a\vec{y}_{1}$ sont

$1$
**Rédaction.** La liaison pivot d'axe $(P,\vec{y}_{1})$ entre la roue 2 et le châssis 1 autorise la seule rotation
$\theta_{21}$ autour de $\vec{y}_{1}$ et interdit tout mouvement des points de l'axe; comme $C_{d} \in (P,\vec{y}_{1})$, on a $V\vec_{C_{d}\in2/1} =$
$\vec0$, d'où $\Bigl\{ \Bigr\} \Bigl\{ \Bigr\}$
$\omega_{21} \vec{y}_{1} \omega_{31} \vec{y}_{1}$
$\{\mathcal{V}_{2/1}\} = , \{\mathcal{V}_{3/1}\} = .$
$\vec0 C_{d} \vec0 C_{g}$

$\square$

**Commentaire du correcteur.** Deux erreurs coûtent la question : écrire la résultante selon $\vec{y}_{2}$
ou $\vec{y}_{3}$ (les bases $\mathcal{B}_{2}$ et $\mathcal{B}_{3}$ ont précisément $\vec{y}_{1}$ en commun avec $\mathcal{B}_{1}$ : la rotation se fait autour de l'axe
commun) et oublier de justifier la nullité du moment en $C_{d}$ par l'appartenance de $C_{d}$ à l'axe. Un
torseur doit toujours être écrit avec le point où il est réduit.

**Question Q2**

**Stratégie.** Composition des mouvements : $V\vec_{I_{d}\in2/0} = V\vec_{I_{d}\in2/1} +V\vec_{I_{d}\in1/0}$. Chacun des deux termes
s'obtient par la formule de transport du champ des vitesses (formule de Varignon), à partir des
points où le torseur est connu : $C_{d}$ pour le mouvement $2/1$, $P$ pour le mouvement $1/0$.
**Rédaction. Mouvement de 2 par rapport à 1.** La formule de transport donne
$V\vec_{I_{d}\in2/1} = V\vec_{C_{d}\in2/1} + -I_{d}-C\rightarrow_{d} \wedge \Omega\vec_{2/1} = \vec0 + r\vec{z}_{1} \wedge \omega_{21}\vec{y}_{1} = -r \omega_{21} \vec{x}_{1},$

car $\vec{z}_{1} \wedge \vec{y}_{1} = -\vec{x}_{1}$.
**Mouvement de 1 par rapport à 0.** Avec $-I-_{d}\rightarrow P = -I_{d}-C\rightarrow_{d}+-C-_{d}\rightarrow P = r\vec{z}_{1} +a\vec{y}_{1}$ et $\Omega\vec_{1/0} = \omega_{10}\vec{z}_{0} = \omega_{10}\vec{z}_{1}$ :

$V\vec_{I_{d}\in1/0} = V\vec_{P\in1/0} + -I-_{d}\rightarrow P \wedge \Omega\vec_{1/0} = V \vec{x}_{1} + \bigl(r\vec{z}_{1} + a\vec{y}_{1}\bigr) \wedge \omega_{10}\vec{z}_{1} = V \vec{x}_{1} + a\omega_{10} \vec{x}_{1},$

puisque $\vec{z}_{1} \wedge \vec{z}_{1} = \vec0$ et $\vec{y}_{1} \wedge \vec{z}_{1} = \vec{x}_{1}$. En sommant :

$V\vec_{I_{d}\in2/0} = \bigl(V + a\omega_{10} - r \omega_{21}\bigr)\vec{x}_{1}$

$\square$
**Commenta**$-$ **i**$-$ **r** $\rightarrow$ **e du correcteur.** Le piège est le sens du vecteur $-I_{d}-C\rightarrow_{d}$ : l'énoncé donne $-I_{d}-C\rightarrow_{d} = r\vec{z}_{1}$,

donc c'est bien $I_{d}P = r\vec{z}_{1} + a\vec{y}_{1}$ et non l'opposé — une erreur de signe ici change le signe de $a\omega_{10}$
et casse les questions Q3 à Q9. Second point de vigilance : $\vec{z}_{0} = \vec{z}_{1}$, ce qui autorise à tout exprimer
dans $\mathcal{B}_{1}$ ; il faut le dire une fois, explicitement.

**Question Q3**

**Stratégie.** L'hypothèse de roulement sans glissement en $I_{d}$ entre 2 et 0 se traduit par la nullité
de la vitesse de glissement, c'est-à-dire de $V\vec_{I_{d}\in2/0}$. Il ne reste qu'à annuler le résultat de Q2.

**Rédaction.** L'énoncé pose que les roues 2 et 3 roulent sans glisser sur le sol aux points de contact
$I_{d}$ et $I_{g}$. Le roulement sans glissement d'un solide $S$ sur un solide $S^{\prime}$ au point de contact $I$ signifie
que la vitesse de glissement $V\vec_{I\in S/S}\prime$ est nulle. Il faut donc retenir

$V\vec_{I_{d}\in2/0} = \vec0.$

D'après Q2, cela impose $V + a\omega_{10} - r\omega_{21} = 0$, et comme le rayon des roues $r$ est non nul :

$\omega_{21} = \frac{V + a\omega_{10}}{r}$

$\square$

**Commentaire du correcteur.** « Justifier la valeur à retenir » attend une phrase, pas un
symbole : c'est l'hypothèse de roulement sans glissement, énoncée dans le paragraphe Hypothèses,
qui annule ce vecteur. Écrire $V\vec_{I_{d}\in2/0} = \vec0$ sans le dire, ou invoquer « le point $I_{d}$ est fixe » (faux : le
point **géométrique** de contact se déplace sur le sol), ne vaut rien. La division par $r$ suppose $r /= 0$, ce
qui est acquis.

**Question Q4**

seul **S** l **t** e **r** s **a** i **t** g **é** n **g** e **ie** d**.** uLteercmaelceunl e $a$ stchleanmgêem. e en remplaçant $C_{d}$ par $C_{g}$ et $-P-C\rightarrow_{d} = -a\vec{y}_{1}$ par $-P-C\rightarrow_{g} = +a\vec{y}_{1}$ :

**Rédaction.** Ici $-I-_{g}\rightarrow P = -I_{g}-C\rightarrow_{g} + -C-_{g}\rightarrow P = r\vec{z}_{1} - a\vec{y}_{1}$, donc

$V\vec_{Ig\in1/0} = V \vec{x}_{1} + \bigl(r\vec{z}_{1} - a\vec{y}_{1}\bigr) \wedge \omega_{10}\vec{z}_{1} = \bigl(V - a\omega_{10}\bigr)\vec{x}_{1}, V\vec_{Ig\in3/1} = -r \omega_{31} \vec{x}_{1}.$

Le roulement sans glissement en $I_{g}$ donne $V\vec_{Ig\in3/0} = \vec0$, soit

$\omega_{31} = \frac{V - a\omega_{10}}{r}$

$\square$

**Commentaire du correcteur.** La symétrie du problème dispense de refaire les produits vectorlaielssu,itmea:is $\omega$ pas$-$ d $\omega$'écri $=$ re $2$ l $a$ e $\omega$ vec$/$ t $r$ e,ulra$-I-d_{g}\rightarrow P$ iffé:rce'necset ldàesquveitseessjeosudeelerosiugense.esCtopnrtorpôloertdioencnoehlélereànclae uvtitileesspeoduer

$21 31 10$
lacet — c'est exactement la relation qu'exploite le schéma-bloc de la partie III.

**Question Q5**

**Stratégie.** Un tracé rectiligne impose que la direction $\vec{x}_{1}$ du châssis reste constante : $\theta_{10}$ est
constant, donc $\omega_{10} = 0$. Un torseur cinématique de résultante nulle caractérise un mouvement de
translation.
**Rédaction.** Pour un tracé en ligne droite, l'orientation du châssis est constante : $\theta_{10} = cte$, donc
$\omega_{10} = \dot{\theta}_{10} = 0$. Le mouvement de 1 par rapport à 0 est donc une **translation rectiligne** de direction
$\vec{x}_{1}$ (fixe), uniforme si $V$ est constante. Le torseur cinématique devient un torseur de résultante nulle :

$\{\mathcal{V}_{1/0}\} = \Bigl\{ V\vec0\vec{x}_{1} \Bigr\} ,$

$\forall M$
son champ des vitesses est uniforme : tous les points du châssis ont la même vitesse $V \vec{x}_{1}$, et le point
de réduction n'a plus d'importance. $\square$

**Commentaire du correcteur.** Il faut les deux réponses : la nature du mouvement (translation
rectiligne) et la conséquence sur le torseur (résultante nulle, champ uniforme). Dire seulement « $\omega_{10} =$
$0$ » ne répond pas à la question posée sur la nature du mouvement.

**Question Q6**

**Stratégie.** Application directe de Q3 et Q4 avec $\omega_{10} = 0$.
**Rédaction.** Avec $\omega_{10} = 0$ dans les résultats de Q3 et Q4 :

$\omega_{21} = \omega_{31} = \frac{V}{r}$

Les deux roues reçoivent la même consigne, proportionnelle à la vitesse d'avance imposée et inversement proportionnelle au rayon des roues. $\square$

**Commentaire du correcteur.** Résultat attendu et vérifiable par le bon sens : deux roues
identiques à la même vitesse ne peuvent produire qu'une trajectoire rectiligne. C'est aussi la consigne
commune $\omega_{c}$ de la figure 11 de la partie III, ce qui donne un point d'ancrage entre les parties I et
III.

**Question Q7**

**Stratégie.** $P$ décrit un cercle de centre $O$ fixe et de rayon $R$ constant. La vitesse de $P$ s'obtient
en dérivant $-O-\rightarrow P = R\vec{y}_{1}$ dans $\mathcal{R}_{0}$, en utilisant la dérivée des vecteurs de la base tournante : $\frac{d\vec y_{1}}{dt}\vert_{\mathcal{R}0} =$

$\Omega\vec_{1/0} \wedge \vec{y}_{1}$.

**Rédaction.** $O$ est fixe dans $\mathcal{R}_{0}$ et $R$ est constant, donc
$V\vec_{P\in1/0} = \frac{dOP}{dt}--\rightarrow\vert_{\mathcal{R}0} = R \frac{d\vec y_{1}}{dt}\vert_{\mathcal{R}0} = R\bigl(\omega_{10}\vec{z}_{1} \wedge \vec{y}_{1}\bigr) = -R\omega_{10} \vec{x}_{1}.$

En identifiant avec $V\vec_{P\in1/0} = V \vec{x}_{1}$ :

$V = -R\omega_{10}$ soit $\vert V \vert = R\vert\omega_{10}\vert,$

lreelcaetniotnreqduue lv'éirnaognecéesrtapdpuelclôeteén$-$ p $\vec{y}$ artdieuIIr.oLboets,igdnoentcraàdsuaitdlr'ooritieen;tpaotiuornucnheoimsiear:cchoemamvaen$-O$ t$-\rightarrow P$ ( $V=>+0R$) $\vec{y}e_{1}$ t,

$1$
$R > 0$, le robot tourne à droite et $\omega_{10} = -V/R < 0$. $\square$

**Commentaire du correcteur.** C'est la question où le signe se perd. Deux garde-fous : (i)
dériver $\vec{y}_{1}$ et non le traiter comme un vecteur fixe; (ii) vérifier la cohérence géométrique — le centre
du virage étant du côté de la roue droite, c'est la roue droite qui doit sortir plus lente en Q8. Une
copie qui écrit $V = R\omega_{10}$ sans discuter l'orientation obtiendra en Q8 la roue intérieure plus rapide
que l'extérieure, ce qui est physiquement faux.

**Question Q8**

**Stratégie.** Substituer $\omega_{10} = -V/R$ (Q7) dans les expressions de $\omega_{21}$ et $\omega_{31}$ obtenues en Q3 et
Q4.
**Rédaction.** Avec $\omega_{10} = -\frac{V}{R}$ :

$\omega_{21} = \frac{V + a\omega_{10}}{r} = \frac{1}{r}\Bigl(V - \frac{aV}{R}\Bigr) = \frac{V (R - a)}{rR}, \omega_{31} = \frac{V - a\omega_{10}}{r} = \frac{V (R + a)}{rR}.$

$\omega_{21} = \frac{V}{r}\Bigl(1 - \frac{a}{R}\Bigr) , \omega_{31} = \frac{V}{r}\Bigl(1 + \frac{a}{R}\Bigr)$

$\square$

**Commentaire du correcteur.** Trois contrôles à faire figurer sur la copie, ils coûtent deux
rliegdnoensneet $\omega$ sécu $=$ rise $\omega$ nt l $=$ a q $V$ u$/$ e $r$ st,iolan.liHgnoemdogroénitéeitdée:Q $a/$ 6 $R$. Csaonhsérdeinmceenpshioynsi,q $V$ u$/$ e $r$:elne rcaedn $\cdot$ ts $r^{-}e^{1}$.dLuimviritaege: $R$ éta $\rightarrow$ nt $\infty$ à

$21 31$
droite, $\omega_{21} < \omega_{31}$, la roue intérieure tourne moins vite. Cas dégénéré à signaler : si $R = a$, la roue
droite est immobile ( $\omega_{21} = 0$), le robot pivote autour de $C_{d}$ ; si $R < a$, elle tourne en sens inverse.

**Question Q9**

**Stratégie.** « Sans modification de la position du point $P$ » signifie $V\vec_{P\in1/0} = \vec0$, donc $V = 0$,
tandis que $\omega_{10} /= 0$. On reporte dans Q3 et Q4.
**Rédaction.** La rotation autour de $P$ sans déplacement de $P$ impose $V = 0$ et $\omega_{10} /= 0$. Alors :

$\omega_{21} = \frac{a\omega_{10}}{r} , \omega_{31} = -\frac{a\omega_{10}}{r} , \frac{\omega_{21}}{\omega_{31}} = -1$

Les deux roues tournent à la même vitesse en sens opposés : c'est le pivotement sur place, dit aussi
virage à rayon nul. $\square$

**Commentaire du correcteur.** Le rapport demandé n'a de sens que si $\omega_{31} /= 0$, ce qui est
assuré ici puisque $\omega_{10} /= 0$, $a /= 0$ et $r /= 0$ — il faut le dire. Ce résultat est réutilisé implicitement
dans toute la partie IV : c'est parce que le robot sait pivoter autour de $P$, centre du jet de peinture,
que les changements de direction se font sans déplacer le point d'application de la peinture.

## Partie II — Étude du basculement du robot dans un virage

$b_{R} a_{R}$

$\vec{z}_{1}$
$R cR R$
$\vec{y}_{1}$

$C cC C$

$M_{1}$
$dM M_{1} M_{2} a^{C}$
$P P \vec{z}1$

$h_{M} \vec{x}_{1}$
$b_{C}$
vue de derrière vue de côté

**Figure 2** – Modèle inertiel (figure 5 du sujet, redessinée). Les deux lectures qui commandent les
Q11 à Q14 : (i) l'axe des stators est $(P,\vec{y}_{1})$, donc $G_{M1}$ et $G_{M2}$ sont à la cote $z = 0$ et à l'abscisse
$x = 0$; (ii) le châssis est posé sur les stators (face inférieure en $z = d_{M}/2$), le réservoir posé sur le
châssis (face inférieure en $z = d_{M}/2 + c_{C}$), et les faces arrière du châssis et du réservoir passent par
$P$.

**Question Q10**

**Stratégie.** Invoquer la symétrie matérielle : le centre d'inertie d'un système qui admet un plan
de symétrie matérielle appartient à ce plan.
**Rédaction.** Le plan $(P,\vec{x}_{1},\vec{z}_{1})$ est plan de symétrie matérielle de l'ensemble du modèle :
— le châssis $C$ et le réservoir $R$ sont, par hypothèse de l'énoncé, homogènes et symétriques par
rapport à ce plan;
— les deux stators $M_{1}$ et $M_{2}$ sont identiques, de même masse $m_{M}$, et se déduisent l'un de l'autre
par la symétrie par rapport à ce plan (leurs centres sont sur l'axe $(P,\vec{y}_{1})$, à la même distance de
$P$ de part et d'autre).
Or si un système matériel admet un plan de symétrie, à tout élément de masse $dm$ en $M$ correspond
un élément de même masse en $M^{\prime}$ symétrique; les contributions à $\int y dm$ s'annulent deux à deux et
le centre d'inertie appartient au plan de symétrie. Ce plan étant $y = 0$, on conclut $y_{G} = 0$ . $\square$

**Commentaire du correcteur.** La question vaut par la justification, pas par le résultat qui
est donné. Il faut nommer le plan et vérifier que chacun des quatre solides respecte la symétrie —
c'est le cas seulement parce que les deux stators sont identiques et symétriquement placés : un seul
moteur aurait suffi à ruiner la propriété.

**Question Q11**

**Stratégie.** Le centre d'inertie d'un système de solides est le barycentre des centres d'inertie
affectés des masses. Il faut donc relever sur la figure 5 les coordonnées de chaque centre dans le
repère d'origine $P$, ce qui exige de lire les appuis : châssis posé sur les stators, réservoir posé sur le
châssis, faces arrière alignées sur $P$.
**Rédaction.** Notons $m = 2m_{M} + m_{C} + m_{R}$ la masse totale du modèle. La définition du centre
d'inertie donne $m_{1}-P-\rightarrow G = \sum^{1}_{i} m_{i}-P-G\rightarrow_{i}$.

Positions des quatre centres (lues sur la figure 5) :
— stators $M_{1}$ et $M_{2}$ : leur axe de révolution est $(P,\vec{y}_{1})$, donc leurs centres d'inertie sont sur cet axe :
$x = 0$, $z = 0$ (leur position en $y$ n'intervient pas ici puisque leurs contributions se compensent);

— châssis $C$ : parallélépipède $a_{C} \times b_{C} \times c_{C}$, de face arrière passant par $P$ et de face inférieure posée
sur les stators, donc de centre $x_{C} = \frac{a_{C}}{2}$, $z_{C} = \frac{d_{M}}{2} + \frac{c_{C}}{2}$ ;

— réservoir $R$ : parallélépipède $a_{R} \times b_{R} \times c_{R}$, de face arrière passant par $P$ et posé sur le châssis,
donc de centre $x_{R} = \frac{a_{R}}{2}$, $z_{R} = \frac{d_{M}}{2} + c_{C} + \frac{c_{R}}{2}$.

En projetant sur $\vec{x}_{1}$ puis sur $\vec{z}_{1}$ :

$x_{G} = \frac{m_{C} a_{C} + m_{R} a_{R}}{2(2m_{M} + m_{C} + m_{R})}$

$z_{G} = \frac{m_{C} (d_{M} + c_{C}) + m_{R} (d_{M} + 2c_{C} + c_{R})}{2(2m_{M} + m_{C} + m_{R})}$

$\square$

**Commentaire du correcteur.** Trois pièges, tous géométriques et tous dans la figure : oublier
que les stators sont **au niveau de** $P$ (donc contribuent au dénominateur mais pas aux numérateurs),
oublier le décalage $d_{M}/2$ dû à l'épaisseur des stators sous le châssis, et oublier que le réservoir est
perché au-dessus du châssis (terme $c_{C}$ entier, et non $c_{C}/2$). Contrôle : si $m_{R} = 0$ et $m_{M} = 0$, on
retrouve $x_{G} = a_{C}/2$ et $z_{G} = (d_{M} + c_{C})/2$, le centre du seul châssis. La question suivante n'utilise
que $z_{G}$ ; la partie II.2 n'utilise que $x_{G}$ et $z_{G}$ : une erreur ici se propage jusqu'à la Q20.

**Question Q12**

**Stratégie.** Adapter la matrice fournie, écrite pour un cylindre d'axe $(G_{cyl},\vec{z})$, à un cylindre
d'axe $(G_{M1},\vec{y}_{1})$ : on permute les rôles de $\vec{z}$ et de $\vec{y}_{1}$. Le rayon vaut $R = d_{M}/2$ et la hauteur $h = h_{M}$.
**Rédaction.** Pour le cylindre de révolution d'axe $\vec{y}_{1}$, de rayon $d_{M}/2$, de hauteur $h_{M}$ et de
masse $m_{M}$, le moment d'inertie autour de l'axe de révolution est $\frac{1}{2}m_{M} \Bigl(\frac{d_{M}}{2}\Bigr)\bigl[^{2} = \frac{m_{M}d_{M}}{8}^{2}$, e $\bigr]$ t le

moment d'inertie autour de tout axe transverse passant par $G_{M1}$ vaut $m_{M} \frac{1}{4} \Bigl(\frac{d_{M}}{2}\Bigr)^{2} + \frac{h_{M}}{12}^{2} =$

$m_{M}\bigl[\frac{d_{M}}{16}^{2} + \frac{h_{M}}{12}^{2}\bigr]$. Par symétrie de révolution autour de $\vec{y}_{1}$, tout trièdre orthonormé contenant $\vec{y}_{1}$ est

principal d'inertie : la matrice est diagonale dans $\mathcal{B}_{1}$ et

$\left(m_{M}\bigl(\frac{d_{M}}{16}^{2} + \frac{h_{M}}{12}^{2}\bigr) 0 0 \right)$

$I\bigl(G_{M1},M_{1}\bigr) = \left(\left( 0 \frac{m_{M}d_{M}}{8}^{2} 0 \right)\right)$

$\left( 0 0 m_{M}\bigl(\frac{d_{M}}{16}^{2} + \frac{h_{M}}{12}^{2}\bigr)\right)_{\mathcal{B}1}$

$\square$

**Commentaire du correcteur.** L'énoncé donne un **rayon** $R$, la figure 5 donne un **diamètre** $d_{M}$ :
Dlaesuuxbièsmtiteutpiooinnt $R$: $\rightarrow$ le $d$ t $e_{M}$ rm$/2$ e e«st $m$ le $Rs_{2}$ e$/$ u $2$ l »vradioiptièagtetedrerirlasuqruelsaticoonm, petoseallnetese $\vec{y}$ p,aipeadsesuuxr f $\vec{z}$ ois. J(auusticfiaerrrél)a.
$1 1$
diagonalité par la symétrie de révolution évite d'avoir à discuter les produits d'inertie.

**Question Q13**

**Stratégie.** Dé$-$ c$-$ o$-$ m$-\rightarrow$ poser par la relation de Chasles : $-G-G--_{M}\rightarrow_{1} = -G-\rightarrow P + -P-G--_{M}\rightarrow_{1}$, avec $-G-\rightarrow P = --P-\rightarrow G$

connu de Q11, et $PG_{M1}$ lu sur la figure 5.

**Rédaction.** Le stator $M_{1}$ est un cylindre d'axe $(P,\vec{y}_{1})$, de hauteur $h_{M}$, dont la section extrême
coïncide avec le plan du châssis de normale $\vec{y}_{1}$, situé en $y = b_{C}/2$ (énoncé : « les plans du châssis de
normale $\vec{y}_{1}$ sont les mêmes que les sections extrêmes des stators »). Son centre d'inertie est donc à
mi-hauteur du cylindre :
$-P-G--_{M}\rightarrow_{1} = \Bigl(\frac{b_{C}}{2} - \frac{h_{M}}{2}\Bigr)\vec{y}_{1} = \frac{b_{C} - h_{M}}{2} \vec{y}_{1}.$

Avec $-P-\rightarrow G = x_{G}\vec{x}_{1} + z_{G}\vec{z}_{1}$ (car $y = 0$ d'après Q10) :
$\frac{G}{----\rightarrow}$
$GG_{M1} = -x_{G} \vec{x}_{1} + \frac{b_{C} - h_{M}}{2} \vec{y}_{1} - z_{G} \vec{z}_{1}$

(le stator $M_{2}$ a le même vecteur au signe de la composante sur $\vec{y}_{1}$ près). $\square$

**Commentaire du correcteur.** La question impose les variables de la réponse ( $x_{G}$, $z_{G}$, $b_{C}$,
$h_{M}$) : c'est un indice fort — le $b_{C}$ ne peut venir que de l'alignement des sections extrêmes des
stators sur les faces du châssis, et le $h_{M}$ du passage de la face au centre du cylindre. Écrire $b_{C}/2$
tout court (centre confondu avec la face) est l'erreur classique.

**Question Q14**

**Stratégie.** Transporter le moment d'inertie de $G_{M1}$ vers $G$ le long d'un axe parallèle à $\vec{x}_{1}$ : c'est
le théorème de Huygens (théorème des axes parallèles). Comme il n'est pas nommé explicitement au
programme de SII, on le redémontre en deux lignes avant de l'appliquer.
$\alpha$ da $\vec{x}n_{1}$ **R** s $+$ l **é** e **d** $\beta$ p $\vec{y}$ **a** $l_{1}$ **c** a **t** n $+$ **io** t $\gamma$ **n** r $\vec{z}$ a$._{1}$ n.TsvPreaornusserp,oulrant.dpiSosotinaientnctceo $\Delta$ uàr $\Delta$ a $=$ ntv $($ a $GM$ u$,$ t $\vec{x}$ d $(^{1}y$ u$)_{\prime} +$ esotl $\beta$ i $\Delta$ d$)_{2}e^{\prime}$, $+=$ d $($ e $(zGc_{\prime}$ o $+^{M}o^{1}$ r $\gamma,$ d$)\vec{x}o_{2}^{1}$ n,$)$ ndéd'oeeùsux $(ya^{\prime},$ x $ze^{\prime}$ s$)$ prealraatlilvèelems,en$-G$ t$-G-$ à$-^{M}\rightarrow G_{M}^{1}=_{1}$

$I_{\Delta} = \int \bigl[(y^{\prime} + \beta)^{2} + (z^{\prime} + \gamma)^{2}\bigr]dm = I_{\Delta}\prime + (\beta^{2} + \gamma^{2})m + 2\beta\int^{\prime}y dm + 2\gamma\int^{\prime}z dm.$

Les deux dernières intégrales sont nulles car $G_{M1}$ est le centre d'inertie du solide considéré. Donc
$I_{\Delta} = I_{\Delta}\prime + md^{2}$ avec $d^{2} = \beta^{2} + \gamma^{2}$, distance entre les deux axes.
Application. D'après Q13, $\beta = \frac{b_{C} - h_{M}}{2}$ et $\gamma = -z_{G}$, et d'après Q12, $I_{\Delta}\prime = m_{M}\bigl(\frac{d_{M}}{16}^{2} + \frac{h_{M}}{12}^{2}\bigr)$.

D'où $I_{Gx1} = m_{M} \Bigl[\frac{d_{M}}{16}^{2} + \frac{h_{M}}{12}^{2} + \bigl(\frac{b_{C} - h_{M}}{2}\bigr)^{2} + z_{G}^{2}\Bigr]$

$\square$

**Commentaire du correcteur.** Deux fautes fréquentes. La première : faire intervenir $x_{G}$ —
la composante du vecteur selon l'axe ne joue aucun rôle dans le transport d'un moment d'inertie
autour de cet axe, ce qui explique que l'énoncé de Q13 mentionne $x_{G}$ (pour le vecteur complet) alors
que la réponse de Q14 ne le contient pas. La seconde : additionner les distances au lieu de leurs
carrés. Le résultat s'interprète bien : le stator, petit et lourd, contribue surtout par son éloignement
$\Bigl(\frac{b_{C}-h_{M}}{2}\Bigr)^{2} + z_{G}^{2}$, pas par sa forme.

**Question Q15**

$\mathcal{R}$ **S** en **tr** t **a** e **t** n **é** a **g** n **i** t **e.** coLmaprtéesudletalnaterodtyantiaomnidqeuelavabuatse $m\mathcal{B}_{1}\vec{a}$, $(G$ av$,$ e $1$ c$/\omega0)$. Oetn $R$ caclcounlseta$-O-$ n $\rightarrow G$ ts,.on dérive deux fois dans

$0 1 10$
est fi **R** x **é** e **d**. **a** A **c** v **t** e **i** c **on** $\vec\dot{x}$**.** O $=$ n $\omega$ a $-O\vec{y}-\rightarrow G$ e $=$ t $\vec\dot{y}-O-\rightarrow P=+--P\omega-\rightarrow G\vec{x}= R$ (d $\vec{y}é_{1}$ ri $+$ vé $xe_{G}$ s $\vec{x}d_{1}$ a $+$ ns $z_{G}\mathcal{R}\vec{z}_{1}$), :où $R$, $x_{G}$, $z_{G}$ sont constants et $\vec{z}_{1} = \vec{z}_{0}$

$1 10 1 1 10 1 0$
$V\vec (G,1/0) = -R\omega_{10}\vec{x}_{1} + x_{G} \omega_{10}\vec{y}_{1},$

puis, $\omega_{10}$ étant constant,
$\vec{a}(G,1/0) = -R\omega_{10} \vec\dot{x}_{1} + x_{G} \omega_{10} \vec\dot{y}_{1} = -R\omega_{10}^{2} \vec{y}_{1} - x_{G} \omega_{10}^{2} \vec{x}_{1}.$

D'où
$R\vec_{d}(1/0) = m_{1}\vec{a}(G,1/0) = -m_{1} \omega_{10}^{2}\bigl(x_{G} \vec{x}_{1} + R\vec{y}_{1}\bigr)$

$\square$

**entaire du correcteur.** Le résultat doit être reconnu : $G$ décrit un cercle de rayon
$\frac{Comm}{R^{2} + x^{2}}$
$\sqrt{R^{2} + x^{2}}$
$G$ autour de l'axe vertical passant par $O$, et son accélération est purement centripète, de
norme $m_{1}\omega_{10}^{2}\surd G$, dirigée de $G$ vers cet axe. Vérifier ce sens sur la copie est le meilleur garde-
fou. Erreur classique : dériver $-O-\rightarrow G$ composante par composante en oubliant que $\vec{x}_{1}$ et $\vec{y}_{1}$ tournent.

**Question Q16**

**Stratégie.** Passer par le moment cinétique en $G$, $\vec{\sigma}(G,1/0) = I(G,1)\Omega\vec_{1/0}$ (valable en $G$, $\vert$ centre
d'inertie), puis dériver dans $\mathcal{R}_{0}$ à l'aide de la formule de dérivation en base mobile : $\frac{d\vec u}{dt} \mathcal{R}_{0} =$
$\frac{d\vec u}{dt}\vert_{\mathcal{B}1} + \Omega\vec_{1/0} \wedge \vec{u}$.

**Rédaction.** Avec $\Omega\vec_{1/0} = \omega_{10}\vec{z}_{1}$ et la matrice d'inertie donnée :

$\vec{\sigma}(G,1/0) = \left(\left(-A0E B00 -C0E\right)\right) \left(\left(\omega00 \right)\right) = -E \omega_{10} \vec{x}_{1} + C \omega_{10} \vec{z}_{1}.$

$\mathcal{B}_{1} 10 \mathcal{B}_{1}$

Comme $G$ est le centre d'inertie, $\vec\delta(G,1/0) = \frac{d\vec\sigma(G,1/0)}{dt}\vert_{\mathcal{R}0}$. Les coefficients $A,B,C,E$ sont

constants (le robot est indéformable et la matrice est exprimée dans $\mathcal{B}_{1}$, liée au solide) et $\omega_{10}$ est
constant, donc la dérivée dans $\mathcal{B}_{1}$ est nulle et il reste le seul terme de transport :

$\vec\delta(G,1/0) = \Omega\vec_{1/0} \wedge \vec{\sigma}(G,1/0) = \omega_{10}\vec{z}_{1} \wedge \bigl(-E\omega_{10}\vec{x}_{1} + C\omega_{10}\vec{z}_{1}\bigr) = -E \omega_{10}^{2} \vec{y}_{1}.$

$\vec\delta(G,1/0) = -E \omega_{10}^{2} \vec{y}_{1}$

$\square$

**Commentaire du correcteur.** C'est la question la plus sélective de la partie. Trois exigences :
(i) écrire $\vec\delta(G) = d\vec{\sigma}(G)/dt$ sans terme complémentaire — c'est une propriété du centre d'inertie,
à citer; (ii) ne pas confondre dérivée dans $\mathcal{B}_{1}$ et dérivée dans $\mathcal{R}_{0}$, sans quoi on trouve $\vec0$; (iii) ne
pas oublier le produit d'inertie $-E$ : sans lui, $\vec{\sigma}$ serait porté par $\vec{z}_{1}$ et le moment dynamique serait
nul, ce qui viderait la Q17 et le système donné de leur sens. Interprétation : $-E\omega_{10}^{2}\vec{y}_{1}$ est le couple
gyroscopique de renversement dû au déport avant du centre d'inertie du robot; c'est lui qui apparaît
dans les expressions de $Z_{2}$, $Z_{3}$, $Z_{4}$ fournies par l'énoncé.

**Question Q17**

**Stratégie.** Théorème de la résultante dynamique appliqué à l'ensemble $\{$ robot $\}$ dans le référentiel
galiléen $\mathcal{R}_{0}$ : la somme des résultantes des actions mécaniques extérieures égale $R\vec_{d}(1/0)$ calculée en
Q15. Les actions extérieures sont la pesanteur et les trois actions du sol.
**Rédaction.** Bilan des actions extérieures au robot : le poids $-m_{1}g \vec{z}_{1}$ (l'énoncé pose $\vec{g} = -g\vec{z}_{1}$),
et les actions du sol sur les roues 2, 3 et 4, de résultantes $X_{i}\vec{x}_{1} + Y_{i}\vec{y}_{1} + Z_{i}\vec{z}_{1}$ pour $i = 2,3,4$. Le
théorème de la résultante dynamique s'écrit

$\sum_{i=2}^{4}\bigl(X_{i}\vec{x}_{1} + Y_{i}\vec{y}_{1} + Z_{i}\vec{z}_{1}\bigr) - m_{1}g \vec{z}_{1} = -m_{1}\omega_{10}^{2}\bigl(x_{G}\vec{x}_{1} + R\vec{y}_{1}\bigr),$

soit, en projection dans $\mathcal{B}_{1}$ :

$\vec{x}_{1} : X_{2} + X_{3} + X_{4} = -m_{1} \omega_{10}^{2} x_{G}$
$\vec{y}_{1} : Y_{2} + Y_{3} + Y_{4} = -m_{1} \omega_{10}^{2} R$

$\vec{z}_{1} : Z_{2} + Z_{3} + Z_{4} - m_{1}g = 0$

$\square$

**Commentaire du correcteur.** Le seul risque est le signe du poids : $\vec{g} = -g\vec{z}_{1}$ est donné,
donc le poids vaut $-m_{1}g\vec{z}_{1}$ avec $g > 0$; écrire $+m_{1}g\vec{z}_{1}$ inverse ensuite tout le raisonnement sur le
décollement. Il faut aussi préciser que $\mathcal{R}_{0}$ est supposé galiléen (l'énoncé le dit) : sans cela le théorème
ne s'applique pas sous cette forme. La troisième équation seule suffit à contrôler les expressions de
$Z_{2}$, $Z_{3}$, $Z_{4}$ données plus bas : leur somme vaut bien $m_{1}g$.

**Question Q18**

**Stratégie.** Repérer géométriquement le côté du virage, en déduire quelle roue est à l'intérieur,
et confirmer par la comparaison des expressions fournies de $Z_{2}$ et $Z_{3}$. À la limite du basculement,
la roue qui décolle n'exerce plus d'action : son $Z_{i}$ s'annule.
**Rédaction.** Géométrie. $-O-\rightarrow P = R\vec{y}_{1}$ donc $-P-\rightarrow O = -R-\vec{y}-_{1}\rightarrow$: pour $R > 0$, le centre du virage est

du côté $-\vec{y}_{1}$, c'est-à-dire du côté de la roue 2 (rappel : $PC_{d} = -a\vec{y}_{1}$). La roue 2 est donc la roue
intérieure au virage. L'accélération de $G$ étant centripète (Q15), le transfert de charge se fait vers
l'extérieur : ce sont les roues intérieures qui se délestent.
Confirmation analytique. Les expressions fournies donnent

$Z_{3} - Z_{2} = \frac{-m_{1}\omega_{10}(z_{G} + r) (x_{G}a - Rb) - (x_{G}a + Rb)}{2ab}^{2}\bigl[ \bigr] = \frac{m_{1} \omega_{10} (z_{G} + r)R}{a}^{2} > 0,$

puisque $m_{1}$, $R$, $a$, $z_{G} +r$ sont positifs. Donc $Z_{2} < Z_{3}$ : c'est bien $Z_{2}$ qui s'annule en premier lorsque
$\vert\omega_{10}\vert$ croît (et $Z_{4}$ croît avec $\omega_{10}^{2}$, la roue avant se charge). La roue qui décolle est donc

la roue 2 (roue droite, intérieure au virage), et la condition limite est $Z_{2} = 0.$

$\square$

**Commentaire du correcteur.** La réponse « la roue extérieure décolle » est la faute de bon
sens la plus fréquente : c'est l'inverse, l'effet d'inertie centrifuge écrase l'extérieur. Le second écueil
edsut cdôetéchdoeisilralaroruoeue2.saEnnsfilnir,eillefapuatracmoéntcrlaugree :sucr'eslat bviaelneu$-O$ r$-\rightarrow P$ de $=$ m $+$ an $R$ d $\vec{y}é_{1}$ e,q $Z$ ui p $=$ lac $0$ e,lequcie,nitnrjeecdtuéevidraanges

$2$
l'expression fournie, donnerait $\omega_{10}$ puis $V = R\vert\omega_{10}\vert$ : c'est cette vitesse que trace la figure 8.

**Question Q19**

**Stratégie.** Avec deux roues folles et une voie identique à l'avant et à l'arrière, les quatre contacts
forment un rectangle : le basculement se fait autour de la droite joignant les deux contacts extérieurs,
parallèle à $\vec{x}_{1}$. Appliquer le théorème du moment dynamique en projection sur cet axe permet
d'obtenir $V_{max}$ sans résoudre le système complet.
**Rédaction.** Soit $\Delta$ l'axe de basculement : la droite passant par les points de contact du côté
extérieur au virage (côté $+\vec{y}_{1}$), de direction $\vec{x}_{1}$, au niveau du sol. Soit $J$ un point de $\Delta$, tel que
$-P\rightarrow J = a\vec{y}_{1} - r\vec{z}_{1}$ ; alors $-\rightarrow$

$JG = x_{G}\vec{x}_{1} - a\vec{y}_{1} + (z_{G} + r)\vec{z}_{1}.$

À la limite du basculement, les deux roues intérieures ont décollé : les seules actions extérieures sont
le poids et les actions du sol appliquées en des points de $\Delta$, dont le moment par rapport à l'axe $\Delta$
est nul. Le théorème du moment dynamique en $J$, projeté sur $\vec{x}_{1}$, s'écrit donc

$\vec\delta(J,1/0) \cdot \vec{x}_{1} = \Bigl[-J\rightarrow G \wedge (-m_{1}g\vec{z}_{1})\Bigr] \cdot \vec{x}_{1} = m_{1} g a.$

Or $\vec\delta(J,1/0) = \vec\delta(G,1/0) + -J\rightarrow G \wedge m_{1}\vec{a}(G,1/0)$, et avec les résultats des Q15 et Q16 :

$\vec\delta(J,1/0) \cdot \vec{x}_{1} = \bigl(\{-E\omega_{1}^{2}\}_{0}\{\vec{y}_{1}\bigr) \cdot \vec{x}\}_{1}+\Bigl[-J\rightarrow G \wedge \bigl(-m_{1}\omega_{10}^{2}(x_{G}\vec{x}_{1} + R\vec{y}_{1})\bigr)\Bigr] \cdot \vec{x}_{1} = m_{1} \omega_{10}^{2} (z_{G} + r)R.$

$=0$

L'équation de basculement est donc $m_{1}\omega_{10}^{2}(z_{G} + r)R = m_{1}ga$, et avec $\vert V \vert = R\vert\omega_{10}\vert$ :

$\surd$
$V_{max} = \frac{g aR}{z_{G} + r}$

**Conclusion demandée.** $V_{max}$ est une fonction croissante de $R$ et de $a$ :
— augmenter le rayon de virage $R$ **augmente** la vitesse maximale (à vitesse donnée, un virage plus
large sollicite moins le robot : l'accélération centripète $V^{2}/R$ diminue);
— augmenter la demi-voie $a$ **augmente** la vitesse maximale (le bras de levier stabilisant du poids
par rapport à l'axe de basculement croît).
$\square$

**Commentaire du correcteur.** La question ne demande qu'un sens de variation, mais une
réponse assénée sans support vaut peu : l'équation des moments par rapport à l'axe de basculement
tient en cinq lignes et donne les deux réponses d'un coup. Deux remarques de contrôle. D'une part
le produit d'inertie $E$ disparaît, car $\vec\delta(G)$ est porté par $\vec{y}_{1}$ : le cas à deux roues folles est plus simple
que celui à une roue folle, où $E$ subsiste (voir l'expression de $Z_{2}$ fournie). D'autre part la loi obtenue,
$V_{max}^{2} (z_{G} + r) = cte$, reproduit exactement l'allure hyperbolique de la courbe « deux roues folles »
ddeonlnaefidguerme ê8m—e $V$ c$'_{2}$ est $($ l $z$ e m $+$ ei $c$ ll$)$ eu $=$ r $c$ c $t$ o $e$ n,tarôvleecd $c$ is $=$ po $r$ n $+$ ibl $a$ e. $E$ ($/$ P $\bigl[$ o $m$ ur $(x$ une $a$ s $+$ eu $R$ le $b)$ r $\bigr]$ ouléegfèorlelme,eln'atnsnuupléartiieounrdàe $rZà_{2}$
$max G 1 G$
cause du produit d'inertie.)

**Question Q20**

**Stratégie.** L'exigence 1.1.1 impose de ne pas basculer « lors de la prise de virage de rayon $0,5$ m
pour une vitesse de $1,5$ m $\cdot s^{-1}$ ». La figure 8 étant tracée pour $R = 0,5$ m, il suffit de lire les abscisses
pour lesquelles $V_{max} \geqslant 1,5$ m $\cdot s^{-1}$.

**Rédaction.** On reporte sur la figure 8 la droite $V = 1,5$ m $\cdot s^{-1}$ et on lit les intersections (les deux
courbes sont décroissantes, la condition $V_{max}(z_{G}) \geqslant 1,5$ définit donc un intervalle $z_{G} \leqslant z_{G,lim}$) :

$6$
une roue folle
deux roues folles
exigence 1.1.1 : $1,5$ m/s
)s $4$
/
m(
$xa$
$m$
$V 2$

$z_{G} \simeq 0,36$
$0$
$0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1$
$z_{G}$ (m)

**Figure 3** – Figure 8 du sujet redessinée (les deux courbes sont de la forme $V_{max}^{2} = K/(z_{G} +$
$c)$, conformément aux modèles de basculement de la partie II) et exploitée pour la validation de
l'exigence 1.1.1.

— **Une** a courbe coupe $1,5$ m $\cdot s^{-1}$ vers $z_{G} \simeq 0,36$ m. L'exigence est donc satisfaite
$\frac{roue folle : l}{z_{G} \lesssim 0,36 m}$
pour , et violée au-delà.
— **Deux roues folles** : la courbe reste au-dessus de $1,5$ m $\cdot s^{-1}$ sur tout le domaine tracé, qu'elle
n'atteint qu'à l'extrémité $z_{G} = 1$ m. L'exigence est donc satisfaite pour $z_{G} \lesssim 1,0$ m , c'est-à-dire
pour toute hauteur de centre de gravité physiquement plausible pour ce robot.
**Conclusion.** La version à deux roues folles est très largement conforme; la version à une roue folle
n'est conforme que si le centre de gravité reste sous $36$ cm environ, contrainte d'autant plus sévère
que le remplissage du réservoir, situé au-dessus du châssis, remonte précisément $z_{G}$ (Q11). C'est
cette variation de $z_{G}$ entre réservoir plein et réservoir vide que le constructeur doit maîtriser. $\square$

**Commentaire du correcteur.** Deux exigences de rigueur sur une lecture graphique : donner un
intervalle (et pas seulement l'abscisse d'intersection), et préciser le sens de l'inégalité en s'appuyant
sur la décroissance des courbes. Erreur d'inattention à éviter : lire l'axe des abscisses jusqu'à $1$ et
conclure que la courbe « deux roues folles » descend sous $1,5$ — elle atteint $1,5$ exactement en bout
de graphe. Enfin, la conclusion doit nommer l'exigence (1.1.1) et son couple de valeurs ( $R = 0,5$ m,
$V = 1,5$ m $\cdot s^{-1}$).
## Partie III — Étude de l'asservissement du déplacement

**Convention de notation.** Dans cette partie, $b$ désigne la voie du robot, c'est-à-dire la distance
entre les points $I_{g}$ et $I_{d}$ : $b = 2a$ avec les notations de la partie I. C'est ce que confirme le calcul de
la Q26 (la partie I donne $V\vec_{I_{d}\in1/0} \cdot \vec{x}_{1} - V\vec_{Ig\in1/0} \cdot \vec{x}_{1} = 2a\omega_{10}$, donc $d_{d} - d_{g} = 2a\beta$). Le symbole $b$ de
la partie II (empattement $I_{d}I_{a}$) n'a rien à voir : les parties sont indépendantes.

**Question Q21**

**Stratégie.** Transformer les quatre équations sous les conditions de Heaviside (conditions initiales
nulles : $\mathcal{L}[\dot{f}] = pF(p)$), puis les lire comme des blocs : une équation somme donne un comparateur,
une équation produit un gain, une équation différentielle un bloc du premier ordre.

**Rédaction.** Les conditions de Heaviside étant réunies :

électrique : $U_{m}(p) = RI_{m}(p) + LpI_{m}(p) + E(p) \Leftarrow\Rightarrow I_{m}(p) = \frac{U_{m}(p) - E(p)}{R + Lp}$

mécanique : $J_{e} p\Omega_{m}(p) = C_{m}(p) + C_{r}(p) \Leftarrow\Rightarrow \Omega_{m}(p) = \frac{C_{m}(p) + C_{r}(p)}{J_{e} p}$

couplage : $E(p) = k_{e} \Omega_{m}(p) C_{m}(p) = k_{c} I_{m}(p)$

Le schéma-bloc correspondant est le suivant.

$C_{r}(p)$

$U_{m} - E I_{m}(p) C_{m}(p+) +$
$\frac{U_{m}(p+)}{-} \frac{1}{R + Lp} k_{c} \frac{1}{J_{e} p} \Omega m(p)$

$E(p)$

$k_{e}$

**Figure 4** – Schéma-bloc du moteur à courant continu : deux entrées ( $U_{m}$ commande, $C_{r}$ perturbation) et une sortie ( $\Omega_{m}$), avec la boucle interne de force contre-électromotrice.

$\square$

**Commentaire du correcteur.** Le bloc de retour $k_{e}$ est la clé : oublier la boucle de f.c.é.m.
transforme le moteur en système du premier ordre pur et fausse toute la Q22. Deux points de rigueur :
préciser que les conditions de Heaviside autorisent $\mathcal{L}[\dot{f}] = pF$ sans terme initial, et respecter le signe
de $C_{r}$ tel que l'énoncé le donne — l'équation mécanique s'écrit $J_{e}\omega\dot_{m} = c_{m} + c_{r}$, le couple résistant
entre donc avec un $+$ (sa valeur sera négative en pratique).

**Question Q22**

**Stratégie.** Éliminer $I_{m}$, $C_{m}$ et $E$ entre les quatre équations pour exprimer $\Omega_{m}$ en fonction de
$U_{m}$ et $C_{r}$, puis identifier les deux fonctions de transfert par superposition (le système est linéaire)
et les mettre sous forme canonique.
**Rédaction.** En substituant :

$J_{e} p\Omega_{m} = k_{c} \frac{U_{m} - k_{e}\Omega_{m}}{R + Lp} + C_{r} =\Rightarrow \bigl[J_{e} p(R + Lp) + k_{c}k_{e}\bigr]\Omega_{m} = k_{c} U_{m} + (R + Lp)C_{r}.$

Par superposition :

$H_{m}(p) = \frac{\Omega_{m}}{U_{m}}\vert_{Cr=0} = 1 + p^{\frac{1}{k_{e}}}+ p_{2} H_{pert}(p) = \frac{\Omega_{m}}{C_{r}}\vert_{Um=0} = 1 +^{\frac{R}{k_{c}k_{e}}}\Bigl(1p++ \frac{L}{R}p\Bigr) p_{2}$

$\frac{J_{e}R}{k_{c}k_{e}} \frac{J_{e}L}{k_{c}k_{e}} \frac{J_{e}R}{k_{c}k_{e}} \frac{J_{e}L}{k_{c}k_{e}}$

$H_{m}$ est du second ordre; par identification avec la forme canonique $\frac{K}{1 + p +}$ :
$\frac{2\xi}{\omega0} \frac{p^{2}}{\omega_{0}^{2}}$

$-_{1} -_{1} \surd \surd$
$K_{m} = \frac{1}{k_{e}} ($ rad $\cdot$ s $\cdot$ V $), \omega_{0} = \frac{k_{c}k_{e}}{J_{e}L}, \xi = \frac{R}{2} \frac{J_{e}}{Lk_{c}k_{e}}$

$\square$

**Commentaire du correcteur.** La « forme canonique » est exigée : numérateur réduit au gain
statique, terme constant du dénominateur égal à 1. Le calcul de $\xi$ est l'endroit où l'on perd des
points : partir de $2\xi/\omega_{0} = J_{e}R/(k_{c}k_{e})$ et substituer $\omega_{0}$ plutôt que de manipuler les carrés à l'aveugle.
Contrôle d'homogénéité utile : $k_{c}k_{e}$ a la dimension d'un couple par courant fois tension par vitesse,
soit $V \cdot A \cdot s = J$; $J_{e}L/(k_{c}k_{e})$ est donc bien en $s^{2}$. Enfin, $H_{pert}$ possède un zéro en $-R/L$ : il ne faut
pas l'écrire sous forme canonique en oubliant ce numérateur.

**Question Q23**

**Stratégie.** Utiliser l'inertie équivalente au sens énergétique : on écrit l'énergie cinétique de
l'ensemble en marche rectiligne ( $\omega_{mg} = \omega_{md} = \omega_{m}$) et on l'identifie à celle de deux inerties $J_{e}$
tournant à $\omega_{m}$, une par moteur.
**Rédaction.** La transmission a pour fonction de transfert $T(p) = r/p$ entre la vitesse moteur et
la distance parcourue : $d(p) = \frac{r}{p}\Omega_{m}(p)$, soit $\dot{d} = r \omega_{m}$. La vitesse d'avance vaut donc $v = r \omega_{m}$, et
comme le rayon de roue est $r$, la vitesse de rotation de la roue est $\omega_{roue} = v/r = \omega_{m}$ : l'entraînement
est direct (pas de réducteur).
En marche rectiligne, tous les points du robot ont la vitesse $v$ (translation, Q5) :

$E_{c} = \{\frac{1}{2} m\}\{v\}^{2} +\{2 \times \frac{1}{2}\}\{J_{r} \omega_{m}^{2}\}+ 2\{ \times \frac{1}{2}\}J\{_{m} \omega_{m}^{2}\} = \frac{1}{2} \bigl(mr^{2} + 2J_{r} + 2J_{m}\bigr)\omega_{m}^{2}.$

translation 2 roues arrière 2 arbres moteurs

En répartissant cette énergie sur les deux moteurs identiques, $E_{c} = 2 \times \frac{1}{2}J_{e}\omega_{m}^{2}$, d'où

$J_{e} = J_{m} + J_{r} + \frac{mr^{2}}{2}$

Encadrement. La masse totale vaut au plus $m = 7,7$ kg (réservoir de 5 L plein); le robot déchargé est
plus léger de la charge embarquée, qui vaut au plus $4,6$ kg (exigence 1.3), soit $m \geqslant 7,7-4,6 = 3,1$ kg.
Avec $r = 0,19$ m ( $r^{2} = 3,61 \cdot 10^{-2} m^{2}$), $J_{r} = 5 \cdot 10^{-3}$ kg $\cdot m^{2}$ et $J_{m} = 6,4 \cdot 10^{-6}$ kg $\cdot m^{2}$ :

$J_{e}^{min} = 6,4\cdot10^{-6} +5\cdot10^{-3} + \frac{3,1 \times 3,61 \cdot 10^{-2}}{2} = 6,4\cdot10^{-6} +5\cdot10^{-3} +5,60\cdot10^{-2} \simeq 6,1\cdot10^{-2}$ kg $\cdot m^{2},$

$J_{e}^{max} = 6,4\cdot10^{-6} +5\cdot10^{-3} + \frac{7,7 \times 3,61 \cdot 10^{-2}}{2} = 6,4\cdot10^{-6} +5\cdot10^{-3} +1,39\cdot10^{-1} \simeq 1,4\cdot10^{-1}$ kg $\cdot m^{2}.$

$-^{2} 2 \lesssim \lesssim -^{1} 2$
$\frac{6,1 \cdot 10 kg \cdot m J_{e} 1,4 \cdot 10 kg \cdot m}{2}$

Le terme dominant est de loin $mr /2$ (90 % environ); $J_{m}$ est totalement négligeable (quatre ordres
de grandeur en dessous). $\square$

**Commentaire du correcteur.** Le facteur $1/2$ est le cœur de la question : l'inertie est ramenée
sur un seul arbre moteur alors que deux moteurs entraînent la même masse. Il faut donc écrire
l'énergie cinétique totale et la partager, ou raisonner en puissance. Deuxième point sensible : rien
n'oblige à supposer un réducteur — c'est $T(p) = r/p$ qui impose $\omega_{roue} = \omega_{m}$, et il faut le dire, sinon
$J_{r}$ serait à ramener avec le carré du rapport de réduction. Troisième point : l'énoncé demande un
encadrement, donc deux valeurs; la borne basse ne peut venir que de l'exigence 1.3 (charge maximale
$4,6$ kg), seule donnée disponible sur le robot à vide.

**Question Q24**

**Stratégie.** Relier la quantité de peinture à $m$, donc à $J_{e}$, donc aux paramètres caractéristiques
de $H_{m}$ établis en Q22.

**Rédaction.** La quantité de peinture n'agit que par la masse $m$, donc par $J_{e}$, qui varie d'un
facteur $\simeq 2,3$ entre réservoir vide et réservoir plein (Q23). Or, d'après Q22 :
$\sqrt{J_{e}}\surd$
$K_{m} = \frac{1}{k_{e}}$ (indépendant de $J_{e}$)$, \omega_{0} = \frac{k_{c}k_{e}}{J_{e}L} \propto \surd_{\frac{1}{J_{e}}}, \xi = \frac{R}{2} \frac{J_{e}}{Lk_{c}k_{e}} \propto \surd .$

Donc, lorsque le réservoir se remplit :
— le **gain statique est inchangé** : à tension établie, la vitesse de rotation atteinte en régime
permanent ne dépend pas du chargement;
— la **pulsation propre diminue** et l' **amortissement augmente** : le moteur devient plus lent
(le régime transitoire s'allonge, le produit $\xi\omega_{0} = R/(2L)$ restant constant), et moins oscillant.
Dans l'approximation du premier ordre $H_{m} \simeq K_{m}/(1+\tau_{m}p)$ utilisée à partir de la partie III.3, la
constante de temps $\tau_{m} = J_{e}R/(k_{c}k_{e})$ est proportionnelle à $J_{e}$ : elle est multipliée par $2,3$ environ
entre le réservoir vide et le réservoir plein.
**Conséquence pour l'asservissement** : le modèle $\tau_{m} = 0,05$ s retenu ensuite n'est valable que
pour un état de remplissage donné; le réglage du correcteur devra être robuste à cette variation,
donc mené dans le cas le plus défavorable (réservoir plein, système le plus lent). $\square$

**Commentaire du correcteur.** Réponse attendue en termes de paramètres du modèle, pas en
impressions. Le point à ne pas manquer : le gain statique est insensible au chargement, c'est la
dynamique seule qui change — ce qui explique qu'un correcteur réglé à vide puisse rester précis tout
en devenant trop lent une fois le réservoir rempli.

**Question Q25**

**Stratégie.** Suivre les signes le long du schéma-bloc de la figure 11 : comparateur d'entrée ( $+\beta_{c}$,
$-\beta$), correcteur et adaptateur de gains positifs, puis les deux comparateurs de la figure ( $\omega_{cg} =$
$\omega_{c} - \Delta\omega_{c}$ et $\omega_{cd} = \omega_{c} + \Delta\omega_{c}$, signes lus sur la figure 11), et enfin vérifier la cohérence physique avec
la partie I.
**Rédaction.** Avec $\beta_{c} = 0$, on a $\epsilon_{\beta} = \beta_{c} - \beta = -\beta$. Les gains du correcteur et de l'adaptateur
étant positifs, $\Delta\Omega_{c}$ est du signe de $\epsilon_{\beta}$. La figure 11 impose $\omega_{cg} = \omega_{c} -\Delta\omega_{c}$ (signe $-$ sur l'entrée $\Delta\omega_{c}$
du comparateur supérieur) et $\omega_{cd} = \omega_{c} + \Delta\omega_{c}$. D'où le tableau :

Signe de $\beta$ mesuré signe de $\epsilon_{\beta}$ signe de $\Delta\Omega_{c}$ évolution de $\Omega_{mg}$ évolution de $\Omega_{md}$

$\beta > 0 - - \nearrow \searrow$
$\beta = 0 0 0$ inchangée inchangée
$\beta < 0 + + \searrow \nearrow$

Vérification physique. Si $\beta > 0$, le robot est orienté trop à gauche : il doit tourner à droite, donc
la roue gauche doit parcourir plus de chemin que la droite ( $d_{g} > d_{d}$), ce qui suppose bien $\Omega_{mg} \nearrow$
et $\Omega_{md} \searrow$. La partie I confirme : $\omega_{31} - \omega_{21} = -2a\omega_{10}/r$, la roue gauche est la plus rapide quand
$\omega_{10} < 0$, c'est-à-dire en virage à droite. La boucle est donc bien à contre-réaction négative. $\square$

**Commentaire du correcteur.** Le tableau ne se remplit pas « au feeling » : chaque colonne
se déduit de la précédente en lisant les signes portés sur les comparateurs de la figure 11. La ligne
$\beta = 0$ est souvent oubliée alors qu'elle est la seule à ne rien coûter. Le contrôle physique final (une
roue plus rapide fait tourner le robot du côté opposé) est ce qui distingue une copie sûre d'une copie
qui a deviné.

**Question Q26**

**Stratégie.** Écrire les deux voies (gauche et droite) puis leur différence : la vitesse commune $\omega_{c}$
disparaît, seule subsiste la petite variation $\Delta\Omega_{c}$, ce qui justifie la structure « différentielle » de la
commande.

**Rédaction.** Sur la figure 11 :

$\Omega_{mg} = H_{m}(p)\bigl(\Omega_{c} - \Delta\Omega_{c}\bigr), \Omega_{md} = H_{m}(p)\bigl(\Omega_{c} + \Delta\Omega_{c}\bigr), d_{g} = T(p)\Omega_{mg}, d_{d} = T(p)\Omega_{md},$

puis $\beta = \frac{d_{d} - d_{g}}{b}$ (signes $-$ sur $d_{g}$ et $+$ sur $d_{d}$, figure 11). Donc

$\beta = \frac{T(p)H_{m}(p) (\Omega_{c} + \Delta\Omega_{c}) - (\Omega_{c} - \Delta\Omega_{c})}{b}\bigl[ \bigr] = \frac{2T(p)H_{m}(p)}{b} \Delta\Omega_{c},$

soit
$H_{1}(p) = \frac{\beta(p)}{\Delta\Omega_{c}(p)} = \frac{2H_{m}(p)T(p)}{b}$

La vitesse de consigne commune $\Omega_{c}$, qui fixe la vitesse d'avance, n'intervient pas dans le lacet : les
deux chaînes étant identiques, elle se compense exactement. $\square$

**Commentaire du correcteur.** Le facteur 2 est le point clé et il se perd si l'on ne traite qu'une
seule voie. Deuxième exigence : justifier l'élimination de $\Omega_{c}$, qui n'est légitime que parce que les
deux chaînes moteur+transmission sont supposées rigoureusement identiques (l'énoncé le dit pour
la transmission et pour l'asservissement de vitesse). Enfin $b$ est bien la voie du robot, seule grandeur
qui convertisse une différence de longueurs parcourues en angle.

**Question Q27**

**Stratégie.** La boucle est à retour unitaire (le lacet mesuré par la centrale d'inertie est comparé
directement à la consigne) : la fonction de transfert en boucle ouverte est le produit de tous les blocs
de la chaîne directe.
**Rédaction.** La chaîne directe enchaîne le correcteur $C(p)$, l'adaptateur $k_{a}$ et $H_{1}(p)$; le retour
est unitaire. Donc
$H_{BO}(p) = C(p)k_{a} H_{1}(p) = \frac{2k_{a} C(p)H_{m}(p)T(p)}{b}.$

Avec $T(p) = \frac{r}{p}$ et $H_{m}(p) = \frac{K_{m}}{1 + \tau_{m}p}$ :

$H_{BO}(p) = \frac{2k_{a} rK_{m}}{b} \cdot \frac{C(p)}{p(1 + \tau_{m}p)}$

$\square$

**Commentaire du correcteur.** Le système est de classe 1 : l'intégrateur vient de la transmission
$T(p) = r/p$, qui transforme une vitesse en une position — c'est une propriété structurelle, pas un
choix de correcteur, et c'est elle qui garantira l'erreur statique nulle en Q28. Identification avec la
forme retenue ensuite, $H_{BO} = \frac{5}{p(1 + 0,05p)}$ (pour $C = 1$) : $\tau_{m} = 0,05$ s et $\frac{2k_{a}rK_{m}}{b} = 5 s^{-1}$.

**Question Q28**

**Stratégie.** Le Document Réponse donne la réponse indicielle du système non corrigé. On la
reconstruit exactement : avec $C(p) = 1$ et $H_{BO} = \frac{5}{p(1+0,05p)}$, la boucle fermée est un second ordre
que l'on identifie, ce qui donne dépassement, temps de réponse, erreur statique, marges. On confronte
ensuite chaque valeur aux exigences dérivées de 1.1.3.2.
**Rédaction.** Boucle fermée non corrigée.

$\frac{\beta}{\beta_{c}} = \frac{H_{BO}}{1 + H_{BO}} = \frac{5}{0,05p^{2} + p + 5} = \frac{100}{p^{2} + 20p + 100} = \frac{100}{(p + 10)^{2}}.$

C'est un second ordre de gain statique 1, de pulsation propre $\omega_{0} = 10$ rad $\cdot s^{-1}$ et d'amortissement
$\xi = 1$ (pôle double réel en $-10$).

Confrontation aux exigences.

Exigence Critère Valeur du système non corrigé Verdict

1.1.3.2.1 erreur statique nulle classe 1 $\Rightarrow$ gain statique 1, $\epsilon_{\infty} = 0$ **satisfaite**
1.1.3.2.4 dépassement $< 10 \% \xi = 1$ : aucun dépassement **satisfaite**
1.1.3.2.3 $M_{\varphi} > 45^{\circ}$, $M_{G} > 10$ dB $M_{\varphi} = 76^{\circ}$, $M_{G}$ infinie **satisfaite**
1.1.3.2.2 $t_{5\%} < 0,01$ s $t_{5\%} = 4,74/\omega_{0} = 0,47$ s **non satisfaite**
1.1.3.2.2 bande passante $> 100$ rad $\cdot s^{-1} \omega_{0dB} = 4,9$ rad $\cdot s^{-1}$ **non satisfaite**

Justification des trois valeurs calculées.
— $t_{5\%}$ : pour $\xi = 1$, la réponse indicielle vaut $s(t) = 1-(1+\omega_{0}t)e^{-\omega0t}$ ; la résolution de $(1+x)e^{-x} =$
$0,05$ donne $x = 4,74$, d'où $t_{5\%} = 4,74/10 = 0,47$ s.
— pulsation de coupure à $0$ dB : $\frac{5}{1 + (0,05\omega)^{2}} = 1$ donne $\omega_{0dB} = 4,86$ rad $\cdot s^{-1}$.
$\omega\surd$
— marge de phase : $M_{\varphi} = 180^{\circ} + argH_{BO}(j\omega_{0dB}) = 90^{\circ} - arctan(0,05 \times 4,86) = 76^{\circ}$. La phase de
$H_{BO}$ ne franchissant jamais $-180^{\circ}$, la marge de gain est infinie.

**Conclusion.** Le système non corrigé est précis, stable et sans dépassement, mais beaucoup trop lent :
il manque un facteur $20$ sur la bande passante et un facteur $47$ sur le temps de réponse. $\square$

**Commentaire du correcteur.** La question dit « confronter » : une réponse qui décrit la courbe
sans citer les quatre exigences dérivées de 1.1.3.2 (erreur statique, rapidité, stabilité, dépassement)
ne répond qu'à moitié. Le calcul de $t_{5\%}$ pour $\xi = 1$ ne se lit pas sur l'abaque des seconds ordres
oscillants : il faut la formule $4,74/\omega_{0}$ (ou la lecture directe sur la courbe du Document Réponse).
Enfin la factorisation $(p + 10)^{2}$ n'est pas un hasard : elle indique que le système non corrigé est
exactement à la limite de l'apériodique.

**Question Q29**

**Stratégie.** Confronter le défaut identifié en Q28 (rapidité) aux moyens d'action d'un correcteur,
et montrer qu'un simple gain proportionnel ne suffit pas.
**Rédaction.** La Q28 montre que seule la rapidité est en défaut : il faut donc augmenter la
pulsation de coupure à $0$ dB d'un facteur $20$ au moins, sans dégrader la stabilité ni la précision.
— Un correcteur **proportionnel** seul le permettrait sur le papier, mais avec $H_{BO} = \frac{5K}{p(1+0,05p)}$,
porter $\omega_{0dB}$ à $100$ rad $\cdot s^{-1}$ donnerait une marge de phase $M_{\varphi} = 90^{\circ} - arctan(0,05 \times 100) =$
$90^{\circ} - 78,7^{\circ} = 11,3^{\circ}$, très inférieure aux $45^{\circ}$ exigés : le système deviendrait fortement oscillant et
le dépassement exploserait.
— Un correcteur **intégral** (ou proportionnel-intégral) est inutile : l'erreur statique est déjà nulle
(classe 1), et l'intégration supplémentaire ne ferait que réduire encore la marge de phase.
— Le correcteur à **avance de phase** $C(p) = K_{p}\frac{1 + a\tau p}{1 + \tau p}$ ( $a > 1$) apporte simultanément les deux

effets nécessaires : un gain croissant en hautes fréquences ( $+20$ dB/décade entre $1/(a\tau)$ et $1/\tau$),
qui déplace $\omega_{0dB}$ vers la droite, et une avance de phase (jusqu'à $arcsin \frac{a-1}{a+1}$) que l'on centre sur
la nouvelle pulsation de coupure pour y restaurer la marge de phase. Il ne modifie ni la classe du
système ni, donc, la précision.
**Conclusion.** L'avance de phase est le seul des correcteurs au programme qui accélère le système en
compensant la perte de marge de phase qu'entraîne cette accélération. $\square$

**Commentaire du correcteur.** L'énoncé impose de « s'appuyer sur la Q28 » : il faut donc
partir du diagnostic chiffré (rapidité insuffisante, stabilité confortable) et non réciter le cours sur

l'avance de phase. Le calcul de la marge de phase obtenue avec un simple gain ( $11^{\circ}$) est l'argument
qui emporte la question.

**Question Q30**

**Stratégie.** Traduire l'énoncé : « action asymptotique sur une décade à partir de la pulsation de
cassure de $H_{BO}$ » signifie que la zone de pente $+20$ dB/décade du correcteur commence à la cassure
de $H_{BO}$ et s'étend sur une décade.
**Rédaction.** La fonction $H_{BO} = \frac{5}{p(1 + 0,05p)}$ a une unique pulsation de cassure : $\omega_{1} = 1/0,05 =$

$20$ rad $\cdot s^{-1}$. Le correcteur $C(p) = K_{p}\frac{1 + a\tau p}{1 + \tau p}$ avec $a > 1$ a ses deux cassures en $\frac{1}{a\tau}$ (début de l'action,

zéro) et $\frac{1}{\tau}$ (fin de l'action, pôle). L'énoncé impose donc

$\frac{1}{a\tau} = 20$ rad $\cdot s^{-1}$ et $\frac{1}{\tau} = 10 \times 20 = 200$ rad $\cdot s^{-1},$

d'où
$\tau = \frac{1}{200} = 5 \cdot 10^{-3}$ s $, a = \frac{1}{20\tau} = 10$

Conséquence remarquable : $a\tau = 0,05$ s $= \tau_{m}$, le zéro du correcteur compense exactement le pôle du
moteur. La boucle ouverte corrigée devient

$H_{BO}^{corr}(p) = K_{p}\frac{1 + 0,05p}{1 + 0,005p} \cdot \frac{5}{p(1 + 0,05p)} = \frac{5K_{p}}{p(1 + 0,005p)}.$

$\square$

**Commentaire du correct** $\surd$ **e .** Deux lectures fautives de l'énoncé : placer le milieu de l'action
$-_{1} \frac{ur}{10}$
sur $20$ rad $\cdot$ s , ou prendre $a =$ . « À partir de » impose le début de l'action, « sur une décade »
impose le rapport $10$ entre les deux cassures, donc $a = 10$. Il faut ensuite écrire la boucle ouverte
corrigée simplifiée : c'est une compensation de pôle explicitement mentionnée au programme, et tout
le reste de la partie en découle.

**Question Q31**

**Stratégie.** Tracer les diagrammes de Bode de $C(p) = \frac{1 + 0,05p}{1 + 0,005p}$ ( $K_{p} = 1$). Asymptotes : $0$ dB

jusqu'à $20$ rad $\cdot s^{-1}$, $+20$ dB/décade entre $20$ et $200$, puis $20log_{10} a = 20$ dB. Valeurs remarquables
à annoter : les écarts de $\pm3$ dB aux cassures, l'avance de phase maximale et la pulsation où elle est
atteinte.
**Rédaction.** Valeurs remarquables.
$\sqrt{2}$
$\vert C(j20)\vert = \frac{\vert1 + j\vert}{\vert1 + 0,1j\vert} = 1,005 = 1,41 \Rightarrow 3,0$ dB$, \vert C(j200)\vert = \frac{\vert1 + 10j\vert}{\vert1 + j\vert} = \surd_{\frac{0}{2}} = 7,11 \Rightarrow 17,0$ dB$,$
$10, 5$

soit $3$ dB au-dessus de l'asymptote basse et $3$ dB en dessous de l'asymptote haute, comme attendu.
La phase vaut $\varphi(\omega) = arctan(0,05\omega)-arctan(0,005\omega)$; elle est nulle aux deux extrémités du spectre
et maximale à la moyenne géométrique des cassures :

$\sqrt{20 \times 200} -_{1} \circ$
$\omega_{m} = \frac{1}{\tau}\sqrt{a} = = 63,2$ rad $\cdot$ s $, \varphi_{max} = arcsin \frac{a - 1}{a + 1} = arcsin \frac{9}{11} = 54,9 .$

Aux cassures, $\varphi(20) = \varphi(200) = 45^{\circ} - 5,7^{\circ} = 39,3^{\circ}$.

$20loga = 20$ **dB**
$20$

**)B** $15 17,0$ **dB en** $\omega = 200$
$\vert\vert C$ **d(** $10$

$5$
$0 3,0$ **dB en** $\omega = 20$

$10^{0} 10^{1} 10^{2} 10^{3}$
$\omega$ **(rad** $\cdot s^{-1}$**)**

$60 \varphi_{max} = 54,9^{\circ}$ **en** $\omega_{m} = 63,2$

**)** $45 39,3^{\circ}$ **aux deux cassures**
**ge**
**d(** $30$
$\varphi$
$15$

$0$
$10^{0} 10^{1} 10^{2} 10^{3}$
$\omega$ **(rad** $\cdot s^{-1}$**)**

**Figure 5** – Diagrammes de Bode du correcteur à avance de phase $C(p) = \frac{1+0,05p}{1+0,005p}$ pour $K_{p} = 1$ :
tracés réels (trait plein) et asymptotiques (pointillés gris). L'avance de phase maximale est centrée
sur $\omega_{m} = 63,2$ rad $\cdot s^{-1}$, à mi-chemin en échelle logarithmique des deux cassures.

$\square$

**Commentaire du correcteur.** Le tracé asymptotique de phase d'un correcteur à avance n'est
pednaeushxuaucnatespssluafrtreeésaquu( $2$ e: $0$ niceletsfa $2$ (u $0$ lte $0$ crreoaprdrr $\cdot$ eésc $s_{-}$ t $e_{1}$ en)ut,erlrenl'gaeasitrnepmaasosynmutnépetdopétruiiqivsuaeltaehurareudpteuesrcf)re.énqLtueee,sneactnenf(ao $2$ itr $0$ aetdiaoBpn)ps,a $\varphi$ artatîetrnedeutqeu $\omega$ ses $\varphi$.onP $\rightarrow$ tièlge $0$ es

$max m$
classique : placer $\omega_{m}$ à la moyenne arithmétique $110$ rad $\cdot s^{-1}$ au lieu de la moyenne géométrique $63,2$.

**Question Q32**

**Stratégie.** Avec la compensation de pôle établie en Q30, $H_{BO}^{corr} = \frac{5K_{p}}{p(1 + 0,005p)}$ : la marge de

phase et la bande passante s'expriment analytiquement en fonction de la pulsation de coupure $\omega_{c}$,
elle-même fonction de $K_{p}$. On traduit les deux contraintes en un encadrement de $\omega_{c}$, puis de $K_{p}$.
**Rédaction. Marge de phase.** $arg H_{BO}^{corr}(j\omega) = -90^{\circ} - arctan(0,005\omega)$, donc $M_{\varphi} =$
$90^{\circ}-arctan(0,005\omega_{c})$. L'exigence $M_{\varphi} > 45^{\circ}$ équivaut à $arctan(0,005\omega_{c}) < 45^{\circ}$, soit $\omega_{c} < 200$ rad $\cdot s^{-1}$.
La phase ne franchissant jamais $-180^{\circ}$, la marge de gain est infinie : l'exigence $M_{G} > 10$ dB est
satisfaite pour tout $K_{p}$.
**Bande passante.** L'exigence impose $\omega_{c} > 100$ rad $\cdot s^{-1}$. D'où l'encadrement

$100$ rad $\cdot s^{-1} < \omega_{c} < 200$ rad $\cdot s^{-1}.$

$c_{orr} \sqrt{1 + (0,005\omega_{c})^{2}}$
m **Tr** e **a** n **d** t **u** c **c** r **ti** o **o** is **n** sa **e** n **n** te $Kd_{p}$ e**.** L $\omega$ a c:ondition $\vert H_{BO} (j\omega_{c})\vert = 1$ s'écrit $5K_{p} = \omega_{c}$ , fonction stricte-
$c$

$\sqrt{1,25} 1_{,35}$
$\omega_{c} = 100 : 5K_{p} = 100 = 111,8 \Rightarrow K_{p} = 22,4 = 10 ,$
$\sqrt{2} 1_{,75}$
$\omega_{c} = 200 : 5K_{p} = 200 = 282,8 \Rightarrow K_{p} = 56,6 = 10 .$

Sous la forme demandée (le gain à ajouter se lit en dB sur le diagramme du Document Réponse
tracé pour $K_{p} = 1$, et $K_{p} = 10^{G_{dB}/20}$) :

$10^{27/20} \leqslant K_{p} \leqslant 10^{35/20}$ soit $22,4 \leqslant K_{p} \leqslant 56,2.$

(Le diagramme de gain de $H_{BO}$ corrigée pour $K_{p} = 1$ passe par $-27$ dB à $100$ rad $\cdot s^{-1}$ et $-35$ dB à
$200$ rad $\cdot s^{-1}$ : il faut remonter la courbe d'au moins $27$ dB et d'au plus $35$ dB.) $\square$

**Commentaire du correcteur.** La forme imposée $10^{p/q}$ est un indice : $q = 20$, on raisonne en
décibels lus sur le diagramme. Deux erreurs à éviter : oublier que la contrainte de rapidité (bande
passante) donne la borne inférieure et la contrainte de stabilité la borne supérieure — les deux se
croisent ici, ce qui rend l'encadrement étroit; et négliger le facteur $\surd1 + (0,005\omega_{c})^{2}$, c'est-à-dire lire
le gain sur l'asymptote $-20$ dB/décade au lieu de la courbe réelle, ce qui fait perdre $1$ à $3$ dB.

**Question Q33**

**Stratégie.** Calculer les performances de la boucle fermée corrigée en fonction de $K_{p}$, puis confronter les quatre exigences dérivées de 1.1.3.2, en signalant celles qui restent inaccessibles à ce correcteur.
**Rédaction.** Avec $H_{BO}^{corr} = \frac{5K_{p}}{p(1 + 0,005p)}$, la boucle fermée s'écrit

$\frac{\beta}{\beta_{c}} = \frac{5K_{p}}{0,005p^{2} + p + 5K_{p}} = \frac{1000K_{p}}{p^{2} + 200p + 1000K_{p}},$ soit $\omega_{0} = , \xi = \frac{100}{\omega_{0}} = \frac{100}{1000K_{p}}.$
$\sqrt{1000K_{p}}$
$\surd$

Point remarquable : $\xi\omega_{0} = 100 s^{-1}$ quel que soit $K_{p}$. Dès que les pôles sont complexes ( $K_{p} > 10$),
leur partie réelle vaut exactement $-100$ : le gain $K_{p}$ ne déplace les pôles que verticalement.

$27/20 35/20$
$\frac{K_{p} = 10 = 22,4 K_{p} = 28,6 K_{p} = 10 = 56,2}{\omega (rad\cdot s^{-1}) 149,6 169,1 237,1}$

$0$
$\xi$ 0,67 0,59 0,42
dépassement $D_{1}$ 5,9 % 10,0 % 23,2 %
$t_{5\%} 3,3 \cdot 10^{-2}$ s $3,1 \cdot 10^{-2}$ s $3,1 \cdot 10^{-2}$ s

$(_{\frac{1}{100}}D_{1}ln=\surd exp\bigl(-\simeq\pi\xi3/\cdot\sqrt{1 - \xi^{2}}10_{-2}$ s.) $\bigr)$; le temps de réponse se déduit de l'enveloppe $e^{-\xi\omega0t}/\sqrt{1 - \xi^{2}}$ : $t_{5\%} \simeq$
$\frac{20}{1-\xi^{2}}$

**Conclusion sur l'exigence 1.1.3.2.**
— **1.1.3.2.1 (erreur statique nulle)** : satisfaite, la boucle ouverte reste de classe 1 (le correcteur
à avance de phase ne change pas la classe).
— **1.1.3.2.3 (stabilité)** : satisfaite sur tout l'intervalle de la Q32, $M_{\varphi} \in [45^{\circ};63^{\circ}]$ et $M_{G}$ infinie.
— **1.1.3.2.4 (dépassement** $< 10 \%$**)** : satisfaite seulement si $\xi \geqslant 0,59$, c'est-à-dire $K_{p} \leqslant 28,6$. Le
réglage doit donc être pris dans $22,4 \leqslant K_{p} \leqslant 28,6$, sous-intervalle de celui de la Q32.
— **1.1.3.2.2 (rapidité)** : le critère de bande passante ( $\omega_{c} > 100$ rad $\cdot s^{-1}$) est satisfait par construction, mais le critère temporel ne l'est pas : $t_{5\%} \simeq 3 \cdot 10^{-2}$ s, trois fois la valeur exigée de $0,01$ s.

**Ce dernier point n'est pas un défaut de réglage mais une limite de structure** : la partie
réelle des pôles est bloquée à $-100 s^{-1}$, valeur imposée par le pôle du correcteur ( $1/\tau = 200$), et
$t_{5\%} < 0,01$ s exigerait des pôles de partie réelle inférieure à $-300 s^{-1}$ environ, donc $\omega_{c} > 300$ rad $\cdot s^{-1}$,
ce qui ramènerait la marge de phase sous $37^{\circ}$ et violerait l'exigence de stabilité. Aucun $K_{p}$ ne concilie
les deux. Pour aller plus loin, il faudrait agir sur le procédé lui-même (moteur plus rapide, boucle
de vitesse plus performante, donc $\tau_{m}$ plus faible) ou décaler la cassure du correcteur au-delà de
$200$ rad $\cdot s^{-1}$, et non se contenter de régler le gain. $\square$

**Commentaire du correcteur.** « Conclure » signifie ici passer chaque exigence en revue, avec sa
valeur numérique et son verdict. La difficulté est de ne pas se contenter du critère fréquentiel : la bande
passante est conforme alors que le temps de réponse ne l'est pas, et signaler cette incompatibilité
— en la démontrant, comme ci-dessus, par la position imposée des pôles — vaut mieux que de la
passer sous silence. Piège de calcul : pour $\xi \simeq 0,6$, le dépassement est encore de $10 \%$, le système
n'est pas « bien amorti » au sens du cahier des charges.
## Partie IV — Étude de l'élaboration d'un coin

**Modèle de dépôt utilisé dans toute la partie.** La buse dépose, sur demande, une ligne de
largeur $L$ centrée sur le point $P$ et perpendiculaire au déplacement (les deux flasques la délimitent).
Lorsque $P$ suit un segment, la trace est donc une bande de largeur $L$ centrée sur ce segment, qui
commence là où la buse s'ouvre et s'arrête là où elle se ferme. Lorsque le robot pivote de $90^{\circ}$ autour
de $P$ (partie I, Q9) buse ouverte, la ligne balaie deux quarts de disque de rayon $L/2$ centrés sur $P$,
opposés par le sommet. On note $P_{i}$ le sommet du coin, $\vec{u}_{1}$ le vecteur unitaire de $P_{i-1}$ vers $P_{i}$ et $\vec{u}_{2}$
celui de $P_{i}$ vers $P_{i+1}$ ; le repère local $(P_{i},\vec{u}_{2},\vec{u}_{1})$ sert de référence pour les quatre figures ci-dessous.

gris clair : 1 couche gris moyen : 2 couches gris foncé : 3 couches

$P_{i} Pi+1 P_{i} Pi+1 P_{B} P_{i} Pi+1 P_{B} P_{i} Pi+1$
$\times \times L \times \times \times \times \times \times$

$P_{A}$

$\times Pi-1 \times Pi-1 \times Pi-1 \times Pi-1$

**(a) (b) (c) (d)**

**Figure 6** – Les quatre traces de la figure 15 du sujet, redessinées, avec le placement des points $P_{B}$
(Q35) et $P_{A}$ (Q36). Le carré de coin, de côté $L$ et centré sur $P_{i}$, se lit en quatre quarts : le quart
intérieur (en bas à droite) est le lieu du recouvrement, le quart extérieur (en haut à gauche) est celui
du manque. Comme la figure 15 du sujet, les tracés (a), (c) et (d) sont dessinés avec leur contour
idéal en équerre : seules les surépaisseurs y sont figurées (voir la remarque de la Q34 sur le quart
extérieur du coin (a)).

**Question Q34**

transitions sortantes, l'une vers `Tourner de 90` ř (au sommet du coin), l'autre vers l'état final (à
**Stratégie.** L'état composite débute en $P_{i-1}$ et se termine en $P_{i+1}$ : l'état `Avancer` a donc deux

l'arrivée). Les gardes (1) et (2) sont ces deux conditions. Les actions (3) et (4) de l'état `Tourner`
distinguent les coins (a) et (b) : c'est le seul degré de liberté restant, puisque la trajectoire de $P$ est
identique dans les deux cas (avancer jusqu'à $P_{i}$, pivoter sur place, repartir).
**Rédaction.** Dans les deux cas, le robot avance jusqu'au sommet $P_{i}$, y pivote de $90^{\circ}$ sans se
déplacer (Q9), puis avance jusqu'à $P_{i+1}$ : les gardes de sortie de l'état `Avancer` sont donc `when (P`
`=` $P_{i}$`)` vers `Tourner` et `when (P =` $P_{i+1}$`)` vers l'état final. La différence entre (a) et (b) tient au seul
état de la buse pendant la rotation :
— **coin (a)** : le carré de coin ne reçoit qu'un recouvrement en $2$ couches sur le quart intérieur, sans
aucune zone à $3$ couches ni arrondi. La buse est donc fermée pendant la rotation — elle l'est
déjà, puisque l'action `Exit / Fermer la buse` de l'état `Avancer` s'exécute à la sortie de cet état.
L'état `Tourner` n'a donc aucune action supplémentaire.
— **coin (b)** : le quart extérieur est peint en arrondi (quart de disque de rayon $L/2$) et le quart
intérieur comporte un quart de disque à $3$ couches. Ces deux zones sont exactement le balayage

de la ligne de largeur $L$ par la rotation de $90^{\circ}$ autour de $P_{i}$ : la buse est ouverte pendant la
rotation. Il faut donc la rouvrir en entrant dans l'état `Tourner` et la refermer en en sortant.

(1) garde `Avancer` $\rightarrow$ `Tourner` (2) garde `Avancer` $\rightarrow$ fin (3) action de `Tourner` (4) action de `Tourner`

coin (a) `when (P =` $P_{i}$`) when (P =` $P_{i+1}$`)` $\times \times$
coin (b) `when (P =` $P_{i}$`) when (P =` $P_{i+1}$`) Entry / Ouvrir la buse Exit / Fermer la buse`

$\square$

**Commentaire du correcteur.** Deux points de vigilance. D'abord la syntaxe : une garde est
un événement entre parenthèses après `when`, une action est précédée de son moment d'exécution
( `Entry`, `Do` ou `Exit`) — mélanger les deux colonnes coûte la question. Ensuite le raisonnement : c'est
la lecture de la figure 15 qui décide, pas l'intuition. L'arrondi du coin (b) et sa zone à trois couches
sont la signature géométrique d'une rotation buse ouverte; leur absence en (a) est la signature d'une
rotation buse fermée. Enfin, l'énoncé impose de marquer $\times$ les cases vides : ne pas laisser les cases
de la ligne (a) en blanc.
Remarque de modélisation, utile pour les Q35 et Q36. Le modèle de dépôt (ligne de largeur $L$
centrée sur $P$) prévoit que, buse fermée pendant la rotation, la bande entrante s'arrête à la hauteur
de $P_{i}$ et la bande sortante commence à l'aplomb de $P_{i}$ : le quart extérieur du carré de coin n'est
alors atteint par aucune des deux passes. Le coin (a) cumule donc deux défauts, une surépaisseur
au quart intérieur et un manque au quart extérieur; la figure 15 du sujet et sa reprise ci-dessus n'en
représentent que le premier, le contour du tracé y étant dessiné en équerre idéale. C'est précisément
ce manque que le recul jusqu'à $P_{B}$ vient combler au coin (c), et le recouvrement résiduel que l'arrêt
anticipé en $P_{A}$ vient supprimer au coin (d).

**Question Q35**

**Stratégie.** Traduire le diagramme d'états de la figure 16 en séquence de mouvements, en déduire
où commence la bande horizontale, puis identifier $P_{B}$ par la géométrie de la trace (c) : le recouvrement
à deux couches y occupe la moitié inférieure entière du carré de coin, et non le seul quart intérieur
comme en (a).
**Rédaction.** La figure 16 se lit : avancer buse ouverte jusqu'à $P_{i}$ (la buse se ferme en sortant de
l'état `Avancer`), pivoter de $90^{\circ}$ sur place en $P_{i}$, reculer jusqu'à $P_{B}$, puis avancer de nouveau (la buse
se rouvre en entrant dans `Avancer`) jusqu'à $P_{i+1}$.
Après la rotation, le robot est orienté suivant $\vec{u}_{2}$ : reculer déplace donc $P$ suivant $-\vec{u}_{2}$. Le point
$P_{B}$ est ainsi situé en deçà de $P_{i}$ sur la droite $(P_{i}P_{i+1})$.
Dans le repère $(P_{i},\vec{u}_{2},\vec{u}_{1})$, la première passe peint $[-L/2,L/2]\times]-\infty,0]$ (elle s'arrête à la hauteur
de $P_{i}$) et la seconde peint $[x_{B},+\infty[\times[-L/2,L/2]$, où $x_{B}$ est l'abscisse de $P_{B}$. Leur intersection est
$[x_{B},L/2]\times[-L/2,0]$. La figure 15(c) montre un recouvrement occupant toute la moitié inférieure du
carré de coin, c'est-à-dire $[-L/2,L/2]\times[-L/2,0]$ : cela impose $x_{B} = -L/2$. C'est aussi la condition
pour que la réunion des deux bandes couvre entièrement le carré de coin, donc pour que l'angle
extérieur soit franc.
$-P-_{i}-P\rightarrow_{B} = -\frac{l}{2} \vec{u}_{2}$

Autrement dit : $P_{B}$ est le point de la droite $(P_{i}P_{i+1})$ situé à la distance $l/2$ de $P_{i}$, du côté opposé
à $P_{i+1}$ ; c'est exactement l'intersection de la trajectoire sortante avec le bord extérieur de la bande
entrante. $\square$

**Commentaire du correcteur.** « Rigoureusement » exige une justification, pas seulement une
croix sur la figure : soit par la géométrie du recouvrement (comme ci-dessus), soit par la condition

de couverture du coin extérieur, qui donne la même valeur. Erreur de signe fréquente : placer $P_{B}$
après $P_{i}$ (côté $P_{i+1}$) — c'est impossible, puisque le robot y accède en reculant. Noter que l'énoncé
écrit $l$ (largeur du tracé) là où la figure 15 note $L$ : il s'agit de la même grandeur.

**Question Q36**

**Stratégie.** La trace (d) ne présente ni recouvrement ni manque : les deux bandes doivent se
juxtaposer exactement. Comme la bande sortante commence en $P_{B}$ (à $l/2$ avant $P_{i}$) et couvre donc
toute la largeur $[-l/2,l/2]$ du carré de coin, la bande entrante doit s'arrêter au bord de la bande
sortante, c'est-à-dire à $l/2$ avant $P_{i}$. D'où le point $P_{A}$. Il reste à écrire le diagramme d'états qui
produit cette séquence.
**Rédaction.** Placement de $P_{A}$. Dans le repère $(P_{i},\vec{u}_{2},\vec{u}_{1})$, la seconde passe couvre
$[-l/2,+\infty[\times[-l/2,l/2]$ (Q35) : elle recouvre à elle seule tout le carré de coin. Pour qu'il n'y
ait aucun recouvrement, la première passe doit s'arrêter au bord inférieur de cette bande, en
$y = -l/2$ :
$-P-_{i}-P\rightarrow_{A} = -\frac{l}{2} \vec{u}_{1}$

$P_{A}$ est le point de la droite $(P_{i-1}P_{i})$ situé à la distance $l/2$ avant $P_{i}$. La réunion des deux bandes
est alors exactement le tracé en équerre, à angle franc, sans surépaisseur : c'est bien la figure 15(d).
Séquence de mouvements. Avancer buse ouverte jusqu'à $P_{A}$ (fermeture de la buse); continuer
d'avancer, buse fermée, jusqu'à $P_{i}$ (le pivotement doit se faire en $P_{i}$, seul point commun aux deux
trajectoires rectilignes); pivoter de $90^{\circ}$ ; reculer jusqu'à $P_{B}$ ; avancer buse ouverte jusqu'à $P_{i+1}$. Le
déplacement de $P_{A}$ à $P_{i}$ se fait donc dans un second état `Avancer`, dépourvu des actions sur la buse.

**Avancer**
Entry / Ouvrir la buse `when` ( $P = P^{A}$) **Avancer**
Do / Avancer le robot Do / Avancer le robot
Exit / Fermer la buse

`when` ( $P = P_{i}$)
`when` ( $P = P_{B}$)
**Reculer Tourner de 90** ř
de 90ř
Do / Reculer le robot Do / Tourner le robot

`when` ( $P = P_{i+1}$)

**Figure 7** – Diagramme d'états de l'état composite réalisant le coin (d). Le second état `Avancer`,
sans action sur la buse, est ce qui permet de rejoindre le sommet $P_{i}$ peinture coupée : c'est la seule
adaptation nécessaire au diagramme de la figure 16.

$\square$

**Commentaire du correcteur.** Trois exigences. Placer $P_{A}$ avec justification : c'est la symétrie
de $P_{B}$ par rapport au coin, à $l/2$ en amont sur la trajectoire entrante. Faire pivoter le robot en $P_{i}$ : le
pivotement se faisant sans déplacement de $P$ (Q9), le point de pivotement appartient nécessairement
aux deux trajectoires rectilignes, donc c'est $P_{i}$ — tourner en $P_{A}$ décalerait toute la ligne sortante de
$l/2$. Assumer l'ajout d'un état : avec les seuls états de la figure 16, l'état `Avancer` ouvre la buse à
chaque entrée; il est donc impossible de parcourir $P_{A} \rightarrow P_{i}$ sans peindre sans introduire un second

état `Avancer` dépourvu des actions `Entry`/ `Exit`. Vérification finale utile : sur la figure 15(d), aucune
zone n'est en gris moyen et le coin extérieur est franc — les deux défauts, recouvrement et manque,
ont disparu simultanément.
## Partie V — Optimisation du parcours de marquage (ITC)

**Reconstruction du Document Réponse.** Les scripts de cette partie figurent sur le Document
Réponse, non reproduit ici. Ils sont reconstruits ci-dessous à partir de la spécification donnée par
l'énoncé (structure du fichier `txt`, structure du dictionnaire, exemple du carré), puis les questions
portent sur cette reconstruction, qui est donnée explicitement à chaque fois. Tout le code proposé
a été exécuté sur le fichier `carre.txt` de la figure 17; les résultats affichés sont ceux réellement
obtenus.

Le fichier `carre.txt` de la figure 17 comporte une ligne d'en-tête ( `xp1 yp1 xp2 yp2`) puis six lignes
de quatre nombres séparés par des tabulations. Le dictionnaire attendu est
```
{0: [(0.0, 0.0), (1.0, 0.0)], 1: [(0.0, 0.0), (0.0, 1.0)],
2: [(1.0, 1.0), (0.0, 1.0)], 3: [(1.0, 1.0), (1.0, 0.0)],
4: [(0.5, 0.0), (0.5, 1.0)], 5: [(0.0, 0.5), (1.0, 0.5)]}
```
et le script de création est le suivant (les deux lignes demandées en Q38 sont repérées par un
commentaire) :
```
fichier = open("carre.txt", "r")
traces = {}
k = 0
for ligne in fichier:
if k > 0:
elements = ligne.split() # ligne Q38 (1)
traces[k-1] = [(float(elements[0]), float(elements[1])),
(float(elements[2]), float(elements[3]))] # ligne Q38 (2)
k = k + 1
fichier.close()
```
**Question Q37**

**Stratégie.** Identifier ce que compte `k` et ce que contient la ligne pour laquelle la structure
conditionnelle est fausse.
**Rédaction.** La variable `k` est un **compteur de lignes lues** dans le fichier : initialisée à $0$ avant
la boucle, elle est incrémentée à chaque tour, donc elle vaut $0$ pour la première ligne du fichier, $1$
pour la deuxième, etc.
Elle a deux rôles :
1. **Filtrer l'en-tête.** La première ligne du fichier (figure 17) ne contient pas de coordonnées mais
les noms des colonnes `xp1 yp1 xp2 yp2`. La convertir par `float()` déclencherait une erreur
( `ValueError`). La structure conditionnelle `if k > 0` n'exécute donc le traitement que pour les
lignes de rang $\geqslant 1$, c'est-à-dire pour les seules lignes de données.
2. **Fournir la clé.** L'énoncé impose que les clés soient les numéros des lignes à tracer par ordre de
lecture, en commençant à $0$ (l'exemple donne bien la clé $0$ pour la ligne 1 du tracé). Comme la
ligne d'en-tête a consommé la valeur $k = 0$, la ligne de données de rang $k$ doit recevoir la clé
$k - 1$.

$\square$

**Commentaire du correcteur.** La question attend les deux rôles; se limiter à « `k` compte les
lignes » ne justifie pas la structure conditionnelle. Le mot-clé de la justification est l'en-tête du
fichier : c'est une lecture de la figure 17, pas une convention de programmation.

**Question Q38**

**Stratégie.** Une ligne pour découper la chaîne de caractères en champs, une ligne pour construire
la valeur (liste de deux $2$-uplets de flottants) et l'affecter à la bonne clé.
**Rédaction.** Les deux lignes manquantes sont

`elements = ligne.split()`
```
traces[k-1] = [(float(elements[0]), float(elements[1])),
(float(elements[2]), float(elements[3]))]
```
et la valeur de la clé du dictionnaire est
`k-1`

Détails qui comptent. `ligne.split()` sans argument découpe sur toute suite d'espaces et de tabulations et supprime le passage à la ligne final : c'est exactement ce qu'il faut pour un fichier à colonnes
séparées par des tabulations. Les quatre champs sont des chaînes de caractères : la conversion par
```
float` est indispensable, l'énoncé imposant des coordonnées de type `float`. La valeur est une `list
```
de deux `tuple`, conformément à la spécification (et non une liste de listes : l'exemple donne des parenthèses). Exécution vérifiée sur carre.txt : le dictionnaire obtenu commence bien par {0: [(0.0,
`0.0), (1.0, 0.0)], 1: [(0.0, 0.0), (0.0, 1.0)], ...}`. $\square$

**Commentaire du correcteur.** Trois fautes classiques : écrire `traces[k]` (décalage d'une unité
dû à l'en-tête); utiliser `split("` $\$ `t")`, correct ici mais fragile si des espaces s'ajoutent; oublier les
conversions `float`, ce qui donnerait un dictionnaire de chaînes et ferait échouer tous les calculs de
distance de la suite.

**Question Q39**

**Stratégie.** Importer `sqrt` et appliquer la définition de la distance euclidienne dans le plan.
**Rédaction.** La commande nécessaire à la bonne utilisation de `sqrt` est son importation depuis
le module `math`, à placer en début de script :

`from math import sqrt`
```
def distance(A:(float,float), B:(float,float)) -> float:
"""Renvoie la distance euclidienne entre les deux points A et B"""
return sqrt((B[0] - A[0])**2 + (B[1] - A[1])**2)
```
Vérification : `distance((0,0),(1,0))` renvoie `1.0` et `distance((0.5,1),(0,0.5))` renvoie
`0.7071...`, valeurs conformes. $\square$

**Commentaire du correcteur.** L'énoncé demande explicitement de préciser « les commandes
nécessaires à sa bonne utilisation » : la ligne d'importation fait partie de la réponse. Deux variantes
acceptables : `import math` puis `math.sqrt(...)`. À éviter : `from math import *`, qui masque les
noms. La fonction doit renvoyer ( `return`) et non afficher ( `print`) : c'est la faute qui casse toutes les
questions suivantes.

**Question Q40**

**Stratégie.** Déduire la signature du rôle de la fonction dans `trajet` : elle reçoit la position
courante du robot et l'ensemble des lignes restant à tracer, et doit renvoyer de quoi identifier la
prochaine ligne et son sens de parcours.
**Rédaction.** Signature et spécification.
```
def PPE(A:(float,float), traces:dict) -> (int, int):
"""Renvoie un couple (cle, i) où cle est la clé, dans le dictionnaire traces,
de la ligne dont une extrémité est la plus proche du point A au sens de la
distance euclidienne, et i (0 ou 1) l'indice de cette extrémité dans la liste
traces[cle]. Le dictionnaire traces est supposé non vide."""
```
Le couple renvoyé contient bien les deux informations utiles : quelle ligne tracer ensuite, et par quelle
extrémité la commencer — l'énoncé précise qu'aucun sens de tracé n'est imposé. $\square$

**Commentaire du correcteur.** La spécification doit dire ce que la fonction renvoie, pas comment elle le calcule, et mentionner la précondition (dictionnaire non vide), sans laquelle PPE n'a pas
de valeur à renvoyer. Réponse incomplète fréquente : ne renvoyer que la clé, ce qui rend impossible
la détermination du point d'arrivée dans `trajet`.

**Question Q41**

**Stratégie.** Commenter le rôle de chaque ligne : initialisation du minimum, double parcours
(lignes puis extrémités), test de mise à jour, renvoi.
**Rédaction.** Script de `PPE` et commentaire ligne à ligne :

`1 def PPE(A, traces):`
`2 cles = list(traces.keys())`
`3 cle_min = cles[0]`
`4 i_min = 0`
```
5 dmin = distance(A, traces[cle_min][0])
6 for cle in cles:
7 for i in range(2):
8 d = distance(A, traces[cle][i])
9 if d < dmin:
10 dmin = d
11 cle_min = cle
12 i_min = i
13 return cle_min, i_min
```
`2` construit la liste des clés encore présentes dans le dictionnaire, c'est-à-dire des lignes qui restent
à tracer;
`3-4` initialisent le résultat avec la première extrémité de la première ligne : c'est le candidat provisoire
au titre de plus proche extrémité;
`5` initialise le minimum courant `dmin` avec la distance correspondante. Initialiser sur une valeur réelle
du problème (et non sur $0$ ou sur une constante arbitraire) garantit la correction de l'algorithme
et exige que le dictionnaire soit non vide;
`6` parcourt toutes les lignes restantes;
`7` parcourt les deux extrémités de la ligne courante (indices $0$ et $1$);
`8` calcule la distance euclidienne entre la position $A$ et l'extrémité courante, en appelant la fonction
de la Q39;
`9` teste si cette extrémité est strictement plus proche que le meilleur candidat connu;

`10-12` si oui, mettent à jour simultanément le minimum, la clé retenue et l'indice de l'extrémité retenue
— les trois affectations sont solidaires;
`13` renvoie le couple (clé, indice) de la plus proche extrémité, après avoir examiné les $2n$ extrémités
des $n$ lignes restantes.
La complexité est linéaire en le nombre de lignes restantes. $\square$

**Commentaire du correcteur.** Commenter n'est pas paraphraser : « ligne 8 : on calcule `d` » ne
vaut rien, « ligne 8 : distance de la position courante à l'extrémité `i` de la ligne `cle` » vaut le point.
Deux commentaires portent réellement le raisonnement : l'initialisation sur une valeur atteignable
(ligne 5) et la simultanéité des trois mises à jour (lignes 10 à 12).

**Question Q42**

**Stratégie.** Boucler tant qu'il reste des lignes : chercher la plus proche extrémité, l'enregistrer
dans le parcours, se déplacer jusqu'à l'autre extrémité (la ligne est tracée d'un seul tenant), et retirer
la ligne du dictionnaire pour ne pas la retracer.

**Rédaction.**
```
def trajet(depart:(float,float), traces:dict) -> list:
"""Renvoie la liste des couples (cle, indice de l'extremite de depart)
des lignes a tracer, dans l'ordre du parcours optimise."""
parcours = [] # liste resultat, vide au depart
position = depart # position courante du robot
while len(traces) > 0: # tant qu'il reste des lignes a tracer
cle, i = PPE(position, traces) # ligne et extremite les plus proches
parcours.append((cle, i)) # on memorise la ligne et son sens
position = traces[cle][1-i] # arrivee = l'autre extremite (1-i)
del traces[cle] # la ligne est tracee : on la retire
return parcours
```
Points clés. L'indice de l'extrémité d'arrivée est `1-i` : c'est l'astuce qui exploite le fait qu'une ligne
n'a que deux extrémités d'indices $0$ et $1$. Le retrait `del traces[cle]` est indispensable — sans lui,
`PPE` renverrait indéfiniment la même ligne (distance nulle) et la boucle ne terminerait jamais. La
terminaison est assurée : le cardinal de `traces` décroît strictement d'une unité à chaque tour.
Exécution pour `trajet((0,0), traces)` sur le fichier `carre.txt` :
```
[(0, 0), (3, 1), (2, 0), (1, 1), (4, 0), (5, 0)]
```
$\square$

**Commentaire du correcteur.** Trois écueils. Utiliser `for` sur le dictionnaire tout en le modifiant
(interdit en Python : `RuntimeError`); oublier la mise à jour de `position`, ce qui revient à chercher
la plus proche extrémité depuis le point de départ à chaque tour; et renvoyer les coordonnées au
lieu des couples (clé, indice) demandés par l'énoncé. Signaler la terminaison de la boucle `while` est
un réflexe attendu.

**Question Q43**

**Stratégie.** Observer l'effet de bord de `trajet` sur son argument.
**Rédaction. Non.** En Python, un dictionnaire est un objet mutable passé par référence :
```
traces` désigne, à l'intérieur de la fonction, le même objet qu'à l'extérieur. Or `trajet` exécute `del
```
`traces[cle]` à chaque tour, et la boucle ne s'arrête que lorsque `len(traces) == 0`. À la fin de
l'appel, le dictionnaire `traces` du programme appelant est donc **vide** : il n'est plus utilisable, ni

pour retrouver les coordonnées des extrémités (dont `trajet` ne renvoie que les clés et les indices),
ni pour un second appel.
Vérification : après `trajet((0,0), traces)`, l'affichage de `traces` donne `{}`. $\square$

**Commentaire du correcteur.** La justification attendue tient en deux mots — mutabilité et
passage par référence — mais elle doit être écrite. Le point aggravant mérite d'être signalé : le
parcours renvoyé est une liste de couples (clé, indice) qui ne sert à rien sans le dictionnaire, puisqu'il
faut ce dernier pour convertir une clé en coordonnées. La fonction détruit donc exactement la donnée
dont son résultat a besoin.

**Question Q44**

**Stratégie.** Examiner ce que copie `copy` et ce que `trajet` modifie.
**Rédaction. Oui**, à condition d'avoir importé la fonction ( `from copy import copy`) et d'utiliser
ensuite `traces1` comme sauvegarde. `copy(traces)` réalise une copie superficielle : elle crée un nouvel
roebsjteetndtipctairotnangaéeirse,avaevcecl'soersigpinroapl.res associations clé $\rightarrow$ valeur, mais les valeurs (les listes de $2$-uplets)

Cela suffit ici, car `trajet` ne modifie jamais les listes elles-mêmes : la seule mutation est `del`
`traces[cle]`, qui retire une association du dictionnaire passé en argument, sans toucher à l'objet
liste. Le dictionnaire `traces1` conserve donc toutes ses associations et reste exploitable après l'appel.
Limite à signaler. Si l'on modifiait ultérieurement une valeur en place (par exemple `traces[3][0]`
`= (0.,0.)`), la modification serait visible dans les deux dictionnaires : il faudrait alors une copie
profonde, `deepcopy`. Comme les $2$-uplets sont immuables et que seules des clés sont supprimées, ce
n'est pas le cas ici. Vérification par exécution : en travaillant sur une copie, le dictionnaire d'origine
est intact après l'appel de `trajet`. $\square$

**Commentaire du correcteur.** La bonne réponse est « oui parce que », pas « oui » : c'est la
nature de la modification opérée par `trajet` (suppression de clés, et non modification des valeurs)
qui rend la copie superficielle suffisante. Une réponse qui affirme qu'il faut nécessairement `deepcopy`
n'a pas lu `trajet`; une réponse qui ignore la distinction copie superficielle / copie profonde passe à
côté de l'objet de la question.

**Question Q45**

**Stratégie.** Les deux versions de la ligne 9 de `PPE` sont `if d < dmin` et `if d <= dmin`. Elles ne
diffèrent qu'en cas d'égalité des distances, situation qui se produit constamment sur le carré de la
figure 17.
**Rédaction.** Les deux conditions conduisent à la même distance minimale; elles ne diffèrent que
par l'extrémité retenue lorsque plusieurs extrémités sont à égale distance de la position courante :
— avec `d < dmin` (inégalité stricte), la mise à jour n'a lieu qu'en cas d'amélioration stricte : c'est
la **première** extrémité rencontrée dans l'ordre de parcours (ordre des clés, puis indice $0$ avant
indice $1$) qui est conservée;
— avec `d <= dmin`, toute égalité déclenche une mise à jour : c'est la **dernière** extrémité rencontrée
à distance minimale qui est conservée.
Conséquence sur l'exemple du carré. Les égalités y sont systématiques. Au départ, $(0,0)$ est une
extrémité de la ligne 1 (clé $0$) et de la ligne 2 (clé $1$), toutes deux à distance nulle : la version stricte
choisit la ligne 1, la version large la ligne 2. De même, depuis $(0,0)$ après le tour du carré, les lignes 5
et 6 ont chacune u e extrémité à distance $0,5$, et depuis $(0,5;1)$ les deux extrémités de la ligne 6 sont
$\frac{n}{2}$
à égale distance $\frac{\surd}{2}$. Les deux versions produisent donc des ordres et des sens de tracé différents :
```
d < dmin : [(0, 0), (3, 1), (2, 0), (1, 1), (4, 0), (5, 0)]
```

```
d <= dmin : [(1, 0), (2, 1), (3, 0), (0, 1), (5, 0), (4, 1)]
```
$\sqrt{2}$
En revanche, sur cet exemple, la distance totale parcourue sans peinture est la même ( $0,5 + 2 \simeq$
$1,21$ m) : les deux parcours sont symétriques l'un de l'autre par rapport à la diagonale du carré. Le
choix de la condition n'a donc ici aucune conséquence sur le critère optimisé — il n'en aurait que
sur un tracé sans symétrie. $\square$

**Commentaire du correcteur.** Il faut nommer le phénomène (départage des ex æquo) et donner
la règle (premier trouvé / dernier trouvé), puis l'illustrer sur le carré, où la symétrie rend les égalités
omniprésentes. Erreur d'analyse à éviter : conclure que l'une des deux versions est « meilleure » —
l'algorithme reste glouton, donc sous-optimal, dans les deux cas.

**Question Q46**

**Stratégie.** Dérouler `trajet((0,0), traces)` pas à pas, en notant à chaque étape la ligne choisie,
son sens de parcours et le déplacement à vide qui précède.
**Rédaction.** Déroulement avec la version stricte `d < dmin` (position de départ $(0,0)$) :

Étape Position de départ Ligne tracée (clé, indice) Sens Trajet à vide préalable

12 $\left(01;;00\right)$ lliiggnnee 14 ((03,,01)) $\left(01;;00\right) \rightarrow\rightarrow \left(11;;01\right) 00$

34 $\left(10;;11\right)$ lliiggnnee 32 ((21,,01)) $\left(10;;11\right) \rightarrow\rightarrow \left(00;;10\right) 00$

65 $\left(00,;50;)1)$ lliiggnnee 65 ((54,,00)) $\left(00,;50;,50\right) \rightarrow\rightarrow \left(01,;50;,51\right) 00,,5701$ mm

Le robot fait donc d'abord le tour extérieur du carré dans le sens horaire, puis trace les deux
médianes; il ne parcourt à vide que $1,21$ m au total, contre $4$ m de lignes peintes.

**3 2**

**b b**
**5 1**

**6 5**
**4 2 3**

**a 6**

**1 4**
$(0;0) (0;0)$
**a**
**version** `d < dmin` **version** `d <= dmin`

**Figure 8** – Résultat de `trajet((0,0), traces)` : ordre de tracé (numéros), sens de parcours
(flèches) et trajets sans peinture (pointillés gris, notés a et b). À gauche la version demandée, avec le
test strict; à droite la variante de la Q45, symétrique par rapport à la diagonale, de même longueur
à vide.

$\square$

**Commentaire du correcteur.** La figure doit porter les trois informations exigées : numéro
d'ordre sur chaque ligne, flèche de sens sur chaque ligne, trait pointillé fléché et numéroté pour
chaque trajet sans peinture. Deux erreurs de déroulement à éviter : oublier que le robot repart de

l'arrivée de la ligne précédente (et non de son départ), et oublier que quatre trajets à vide sont de
longueur nulle — il n'y en a que deux à représenter. Contrôle final : la somme des longueurs peintes
doit valoir $4$ m (les six lignes du carré) et le parcours doit couvrir les six lignes une fois et une seule.

FIN
