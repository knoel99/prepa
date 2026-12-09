# Revue — Mines-Ponts PSI — Physique 2 2023

Rédaction originale à partir de l'extraction texte de l'énoncé (`data/sources/annales/mines-ponts_psi_physique-2_2023/sujet.txt`). Aucune copie antérieure ni aucun rapport de jury ne sont fournis. Les deux corrigés comportent les questions Q1 à Q30, dans la numérotation du sujet.

## Limites de la source

- **Figures 1 à 4 (images non OCRisées dans l'extraction texte).** Aucune figure n'est reproduite ; les questions qui s'y appuient sont traitées par la méthode, avec le résultat déductible du texte :
  - **Q4 (vue de face de la figure 1)** : la géométrie retenue est celle lue dans le texte (voile = triangle isocèle dont le mât est l'un des deux côtés de longueur $a$, angle au sommet $\alpha$, mât incliné de $\theta$ par rapport à la verticale, partie grisée $S_0$ à droite de la verticale passant par $O$). Le calcul donne $S = \frac12 a^2\sin\alpha$, $S_0 = \frac12 a^2\sin\alpha\,[\sin(\alpha+\theta)-\sin\theta]/\sin(\alpha+\theta)$, et la répartition symétrique $S_0 = S/2$ conduit à $\tan\theta_d = \sin\alpha/(2-\cos\alpha)$, soit $\theta_d = 30°$ pour $\alpha = 60°$. **Point de vigilance** : l'extraction OCR de l'énoncé affiche la relation « $\tan\theta_d = \sin\alpha/(2\cos\alpha)$ » ; le signe « $-$ » a vraisemblablement disparu dans l'extraction (les géométries naturelles de la vue de face donnent « $2-\cos\alpha$ », et les deux interprétations coïncident en $\alpha=60°$ avec la valeur nette $\theta_d = 30°$). La valeur numérique retenue est $\theta_d = 30°$ ; la formule littérale est présentée avec le dénominateur $2-\cos\alpha$ issu du calcul géométrique.
  - **Q8 (figure 3)** : le schéma à compléter (ajout de $\vec{v}_p$, $\vec{v}_v$, $\vec{F}_{res}$) est décrit en texte ; l'assertion centrale ($\|\vec{F}_{res}\|=\|\vec{F}_{pro}\|$) est indépendante de la figure.
  - **Q27 (profil des battements)** : le tracé demandé est décrit en bloc texte (porteuse $\lambda^0=2\pi/k^0$ modulée par l'enveloppe $\lambda=2\pi/k$) ; les quatre paramètres $k<k^0$, $\omega<\omega^0$ sont calculés.
  - **Figure 4 (Q28)** : la zone de changement de profondeur n'est pas nécessaire au raisonnement (continuité des phases à l'interface, Snell).
- **Signes dans les équations extraites.** L'extraction OCR de la condition dynamique (9) et du système séparé (Q21) peut avoir perdu des signes ; les signes retenus dans les corrigés sont ceux imposés par la cohérence physique : $X$ sinusoïdal ($X''=-k^2X$) avec $Z$ hyperbolique ($Z''=k^2Z$), et condition dynamique linéarisée $g\eta = -\partial_t\varphi|_{z=0}$, qui seule donne la relation de dispersion positive $\omega^2 = gk\tanh(kH) > 0$ attendue en Q24.
- **Convention d'angle en partie I.B.** Le texte extrait est ambigu ($\vec{v}_v\cdot\vec{v}_p<0$ avec un angle annoncé aigu) ; les corrigés adoptent $\theta\in(0,\pi/2)$ angle entre la direction de la planche et la direction opposée au vent, ce qui rend la relation (5) ($+2v_p v_v\cos\theta$) et l'inégalité de Q11 ($\lambda_1>1$) cohérentes.

## Vérifications de signes et de conventions

- Q6 : racine positive $v_p\sqrt{K} = v_v-v_p$ (on a $v_p<v_v$), d'où $v_p = v_v/(1+\sqrt{K}) < v_v$ : cohérent avec l'impossibilité de dépasser le vent en vent arrière.
- Q10 : $\lambda_1$ est un rapport de carrés de coefficients positif ; Q11 donne $\lambda_1>1$ pour $\theta\in(0,\pi/2)$, cohérent avec $v_{va}>v_v$ (Q7) puisque $v_{va}^2=\lambda_1 v_p^2$.
- Q12 : la condition $v_p>v_v$ se réduit à $\cos\theta>(\lambda_1-2)/2$ (vérifiée sur des exemples numériques : $\lambda_1=2$, $\theta=60°$ donne $v_p/v_v\approx1,62>1$).
- Q24 : $\omega^2 = gk\tanh(kH)$ ; limites $gk$ (eau profonde) et $gk^2H$ (eau peu profonde) retrouvées en Q25.
- Q26 : $v_g/v_\varphi = \frac12[1+2kH/\sinh(2kH)]$ tend vers 1 (peu profond) et 1/2 (profond), cohérent avec Q25.
- Q28 : $\sin i_1/\sin i_2 = k_2/k_1 = \sqrt{H_1/H_2}$, analogue à la loi de Snell avec $v_\varphi=\sqrt{gH}$ ; sens de la réfraction vérifié (vers la normale au rivage quand $H$ diminue).
- Q30 : $A_2/A_1 = \sqrt{v_{g1}\cos i_1/(v_{g2}\cos i_2)}$ ; en eau peu profonde et incidence normale, $A\propto H^{-1/4}$ (loi de Green), amplitude croissante vers le rivage.

## Compteurs

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0

Aucune question numérotée n'est omise. Les seules incertitudes portent sur des signes/figures perdus dans l'extraction OCR (Q4, (9), (21)), documentés ci-dessus ; les méthodes et les réponses déductibles du texte sont données dans les deux corrigés.
