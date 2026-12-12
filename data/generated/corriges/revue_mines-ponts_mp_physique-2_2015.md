# Revue — Mines-Ponts MP — Physique 2 2015

Rédaction originale à partir de l'extrait de l'énoncé (`data/sources/annales/mines-ponts_mp_physique-2_2015/sujet.txt`). Aucune copie antérieure ni aucun rapport de jury ne sont fournis. Les deux versions comportent les questions Q1 à Q32, dans la numérotation du sujet.

## Limites de la source

- **Figures 1, 2 et 4 (parties I et III) :** images illisibles dans l'extraction texte. La géométrie utilisée est celle décrite dans le texte : barre de longueur $2L$ normale au plan méridien à l'équilibre (selon $\pm\vec{u}_\lambda$), sphères S1 ouest et S2 est ; base locale $(\vec{u}_\rho,\vec{u}_\lambda,\vec{u}_z)$ avec $\vec{u}_\rho$ dirigé vers l'axe terrestre. Pour le piège (fig. 4), les équations des électrodes ($x^2+y^2-2z^2 = r_0^2$ et $=-2z_0^2$) et les conditions aux limites sont données en texte ; aucun schéma n'est inventé, les équipotentielles et lignes de champ de Q23 sont décrites en texte et en bloc `text`.
- **Figure 3 (partie II) :** seuls les éléments textuels sont lisibles : axe vertical $v_c$ en km/s (150 à 300), axe horizontal $r$ en kpc (0 à 16), Soleil à $r = 8{,}5$ kpc, plateau $\approx 220$ km/s au-delà du bulbe. Ces valeurs, déductibles du texte, sont utilisées en Q15, Q16, Q21 ; la forme exacte de la courbe (montée puis plateau) n'est pas tracée.
- **Q2 et Q23 (schémas demandés) :** remplacés par une description textuelle précise (Q2) et un bloc `text` (Q23), faute de figure lisible.

## Signes et conventions rétablis après extraction dégradée

- **Q5 :** la constante notée « $\varepsilon = 2\sqrt{\alpha JC}$ » dans l'extraction est incohérente dimensionnellement ; elle est interprétée comme $\varepsilon = \alpha/\sqrt{JC}$ (sans dimension), seule lecture rendant $T \simeq T_0(1+\varepsilon^2/8)$ et la condition $\varepsilon < 0{,}28$ cohérents. Le couple de frottement est écrit $-\alpha\dot{\theta}|\dot{\theta}|$ pour que la puissance $-\alpha\dot{\theta}^2$ reste négative ; le régime faiblement amorti est traité par linéarisation à l'ordre dominant, comme l'attend la question.
- **Q22/Q25 :** la relation « $2z_0 = \sqrt{2}\,r_0$ » (extraite avec une racine parasite) est retenue car elle seule rend cohérente la période $T_0 = 2\pi/(\sqrt{2}\,\omega_0)$ de l'énoncé (Q27) avec la pulsation axiale $\sqrt{2}\,\omega_0$ déduite de $\beta = V_0/(2r_0^2)$.
- **Q7/Q8 :** convention $\vec{u}_\lambda$ vers l'est, S1 (ouest) en $-L\vec{u}_\lambda$, S2 (est) en $+L\vec{u}_\lambda$ ; le signe de $\Delta\theta$ dépend de cette convention, seule la valeur absolue importe pour Q9. La force d'inertie d'entraînement est $+m_i\omega_t^2\vec{\rho}$ (la gravitation réelle, de masse grave, est traitée comme force réelle dans $R_t$).
- **Q9 :** le facteur 2 de la réflexion sur le miroir (déviation du faisceau $= 2\Delta\theta$) est retenu ; sans ce facteur, $\delta m \approx 2{,}6\times10^{-7}$, même ordre de grandeur $10^{-7}$.
- **Q25–Q26 :** $\omega_c = qB_0/m_p$ est signé (négatif pour $q=-e$) ; les racines de $\omega^2+\omega_c\omega+\omega_0^2=0$ sont $\omega_+ \approx |\omega_c|$ et $\omega_- \approx \omega_0^2/|\omega_c|$, car $|\omega_c| \gg \omega_0$.
- **Q16/Q17 :** $C_0$ s'exprime en kg/m, converti en $M_\odot/\text{pc}$ ($1\ M_\odot/\text{pc} = 6{,}45\times10^{13}$ kg/m) ; masse du halo évaluée à $R_d \gg r_0$ avec la masse visible $10^{10}\ M_\odot$ donnée en Q17.
- **Q21 :** $a_0 \approx 1{,}7\times10^{-9}$ m/s² avec les données de l'énoncé ($v_c = 220$ km/s, $M_b \sim 10^{10}\ M_\odot$) ; la valeur usuelle de MOND ($1{,}2\times10^{-10}$ m/s² $\sim cH_0$) est rappelée en commentaire sans être substituée.
- **Q28/Q31 :** $v_0 = \sqrt{3k_BT/m_p}$ (vitesse quadratique moyenne) et $\sigma_v = \sqrt{k_BT/m_p}$ (écart-type d'une composante de Maxwell) ; le terme $\sigma_h/t_c \approx 7\times10^{-4}$ m/s est négligeable devant $\sigma_v \approx 0{,}29$ m/s, ce qui est signalé en Q32.

## Vérifications numériques relues

- Q6 : pente de $T^2(L^2) \approx 5{,}3\times10^7\ \text{s}^2/\text{m}^2$ → $C \approx 3{,}0\times10^{-7}$ N·m/rad ; $CT^2/(8\pi^2L^2) \approx 0{,}20$ kg = m.
- Q9 : $\delta m = 4\pi^2L\Delta\theta_{min}/(T^2\omega_t^2R_t\cos\lambda) \approx 1{,}3\times10^{-7}$ avec $\Delta\theta_{min} = 2{,}5\times10^{-4}$ rad.
- Q16/Q17 : $C_0 \approx 5{,}8\times10^{19}$ kg/m $\approx 8{,}9\times10^{5}\ M_\odot/\text{pc}$ ; $M_{halo}(30\ \text{kpc}) \approx 3{,}4\times10^{11}\ M_\odot \approx 30\times$ masse visible.
- Q21 : $a_0 \approx 1{,}7\times10^{-9}$ m/s² ; $a_\odot \approx 1{,}8\times10^{-10}$ m/s², $u \approx 0{,}1$.
- Q25/Q26 : $B_{min} \approx 8{,}1\times10^{-2}$ T ; $\omega_0 \approx 3{,}8\times10^6$, $|\omega_c| \approx 9{,}4\times10^7$, $\omega_0^2/|\omega_c| \approx 1{,}5\times10^5$ rad/s.
- Q27 : $T \approx 3{,}8\times10^{10}$ K ; $\tau \approx 1{,}0\times10^{13}$ s ; temps de refroidissement radiatif $\approx 10^{14}$ s.
- Q30 : $\bar{g} = 2\times0{,}10/(0{,}143)^2 \approx 9{,}8$ m/s². Q32 : $N > (143)^2\times8{,}2\times10^{-2} \approx 1{,}7\times10^3$.

## Compteurs

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0

Aucune question numérotée n'est omise (Q1 à Q32 traitées dans le brut et le guidé). Les points appuyés sur des figures illisibles (Q2, Q23, lecture fine de la figure 3) sont traités par la méthode et les valeurs déductibles du texte, sans invention.
