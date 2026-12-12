# X-ENS MP — Physique 2015 · Revue du corrigé

## Périmètre

Rédaction originale à partir des huit pages de `sujet.txt`, lues intégralement. Les cinq figures ont été contrôlées dans le fichier `sujet.pdf` du même dossier d’annales. Les exemples publiés ont servi de repères de présentation. Aucune copie antérieure ni aucun rapport de jury n’a servi de référence pour les réponses.

Les deux versions traitent **les 45 questions dans l’ordre, y compris leurs subdivisions**. La revue porte sur les solutions rédigées et les limites des documents disponibles. Les niveaux de gravité ci-dessous indiquent l’incidence des difficultés sur la réponse.

## Figures et précision des mesures

Le texte extrait conserve les légendes, mais il ne permet pas de restituer à lui seul les branchements électriques ni les courbes des figures 4 et 5. La lecture du PDF local permet de répondre aux questions concernées.

| Repère | Incidence | Vérification et traitement |
|---|---|---|
| Figures 1 et 2, Q2 et Q33–Q34 | Signe de rotation | L’axe $y$ est vertical descendant. La rotation positive conduit de $\vec e_y$ vers $\vec e_z$ autour de $\vec e_x$. Les vues de face des tiges utilisent ce repère. |
| Figure 3, Q18 | Majeure pour l’identification | La cellule (a) comporte $C_1$ et $L_1$ en série puis $C_2$ en dérivation. Les bilans de moment et de vitesse relative confirment sa topologie. |
| Figure 4, Q35 | Majeure pour les mesures | Chaque panneau porte huit profils. Les deux marches décroissent avec l’abscisse et avancent vers la droite. Les vitesses sont mesurées entre les profils extrêmes. Les largeurs sont relevées sur une seule marche à la fois. |
| Figure 5, Q39 | Limite quantitative | Le front (c) repart vers la gauche et le front (d) continue vers la droite avec un déplacement moindre par intervalle. Aucune échelle chiffrée ne permet d’attribuer des vitesses absolues à ces deux fronts. |

### Contrôle particulier de la Q35

Les sept intervalles de $0{,}12\,\mathrm s$ donnent une durée de $0{,}84\,\mathrm s$. Les valeurs intermédiaires ci-dessous gardent des chiffres de lecture pour rendre le calcul vérifiable. Les résultats des corrigés sont arrondis à un chiffre significatif.

| Lecture | Figure 4a | Figure 4b |
|---|---|---|
| Déplacement du milieu de la marche | Environ $2{,}3\,\mathrm m$ | Environ $0{,}68\,\mathrm m$ |
| Vitesse estimée | $3\,\mathrm{m\,s^{-1}}$ | $0{,}8\,\mathrm{m\,s^{-1}}$ |
| Largeur entre les intersections de la tangente et des paliers | Environ $0{,}2\,\mathrm m$ | Environ $1\,\mathrm m$ |
| Paramètre $\lambda$ déduit de cette largeur | Environ $0{,}06\,\mathrm m$ | Environ $0{,}3\,\mathrm m$ |

**Réserve sur le panneau (a).** Le front est raide. L’écart horizontal entre le quart et les trois quarts du saut est d’environ $0{,}11\,\mathrm m$. En divisant cet écart par $2\ln(1+\sqrt2)$, on retrouve environ six centimètres pour $\lambda_a$. En revanche, l’injection du quotient $2{,}3/0{,}84$ en unités SI dans (8), avec les constantes issues de (1), donne environ $0{,}16\,\mathrm m$ avant arrondi. Les deux déterminations ne concordent pas. Rien dans le sujet ne permet d’attribuer l’écart à une cause précise. La réponse à la demande d’estimation graphique conserve la mesure directe et ne recale aucune échelle. Pour (b), les deux méthodes donnent environ trois décimètres.

## Relecture physique

| Questions | Point sensible | Conclusion retenue |
|---|---|---|
| Q2–Q5 | Les deux attaches extérieures participent au rappel. | Le mode en phase ne tord pas le tronçon central. Le mode opposé le tord du double de l’angle d’un pendule. La mise en série de tronçons impose la dépendance inverse en longueur avant l’analyse dimensionnelle. |
| Q7–Q12 | Les termes impairs s’annulent dans la différence centrée. | Le premier terme négligé est cubique pour un voisin et quartique pour la somme. Les deux tests conduisent à $a\lvert k\rvert\ll1$. La célérité exacte utilisée dans les calculs est $\sqrt{10}\,\mathrm{m\,s^{-1}}$. |
| Q13–Q26 | Une inversion du signe de $k$ ou du couple changerait le sens du flux. | Avec le facteur spatial $e^{-jkx}$, la branche qui décroît à droite a une partie imaginaire négative. Le moment de la gauche sur la droite vaut $-\kappa\theta_x$. À la coupure, l’impédance et la puissance s’annulent. L’impédance statique ne se définit que par passage à la limite. |
| Q27–Q30 | Le signe de $A$ intervertit sommets et fonds des puits. | Le cas singulier des vitesses de module $c_0$ est traité avant division. Au niveau du maximum, les équilibres instables et les trajectoires asymptotiques sont distingués. |
| Q31–Q37 | La largeur de tangente et le paramètre du profil diffèrent d’un facteur $\pi$. | La chiralité se lit à date fixée. La commande croissante produit un front dextre à gauche et un front senestre à droite. En Q37b la valeur exacte $\sqrt2\,\mathrm{m\,s^{-1}}$ s’arrondit à $1\,\mathrm{m\,s^{-1}}$. |
| Q38–Q41 | Portée du seuil énergétique | La relation (10) est utilisée loin de l’interface. Le seuil et l’adaptation à toute vitesse sont établis dans le modèle où le soliton sortant emporte toute l’énergie. En présence de rayonnement, le seuil énergétique seul serait une condition nécessaire. Le bilan ne garantit pas l’absence de déformation à la jonction. |
| Q42 | Une rigidité variable modifie le bilan local. | La dérivée spatiale porte sur le moment transmis complet. On retrouve (5) lorsque les coefficients redeviennent constants. |
| Q43–Q45 | Plusieurs mécanismes peuvent préserver une impulsion. | La comparaison relativiste porte sur les lois en vitesse. La propagation linéaire d’une impulsion dans une ligne idéale est distinguée de la compensation non linéaire de la dispersion dans une fibre. |

## Contrôle éditorial

Chaque version comprend une présentation, 45 blocs de solution et un bilan. Le guide donne 64 indications, réparties sur les 45 questions. Les croquis sont intégrés au Markdown et ne nécessitent aucun fichier annexe. Les tracés des Q13, Q14, Q23, Q29, Q31, Q32 et Q37 indiquent des allures. Les seules mesures tirées d’un tracé proviennent de la figure 4 du sujet.
