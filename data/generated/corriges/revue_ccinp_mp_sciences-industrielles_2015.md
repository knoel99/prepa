# Revue — CCINP MP — Sciences industrielles 2015

## Périmètre et limites

Le corrigé couvre **Q1 à Q35** dans les deux versions (brut et guidé). La source est l'extraction texte des 22 pages du sujet (20 pages d'énoncé + 2 documents réponse) ; les figures et documents réponse sont des images sans texte (pas d'OCR) : figures 13 a–d (réponses temporelles $\theta(t)$ de la bille pour plusieurs $\omega_b$), figures 14 a–c et 15 (résultats de la résolution numérique, dont $T_I/N_I$), figure 16 (réponse à un échelon de position de 50 mm), DR Q8 (diagramme de Bode à tracer), DR Q24 (schéma-bloc à compléter), DR Q27 (réponses en vitesse et intensité à un échelon de tension de 24 V), DR Q30–Q31 (diagrammes de Bode de la FTBO pour $K_p = 1$, correcteur P puis PI). Aucun rapport de jury ni copie antérieure n'a été fourni. Pour chaque question appuyée sur une image, la méthode est donnée, la réponse déductible du texte est indiquée, et la limite est signalée ci-dessous ; rien n'a été inventé.

| Questions | Élément manquant (image) | Résultat conservé et limite |
|---|---|---|
| Q8 | DR : tracé du Bode en gain à remplir | Asymptotes calculées (28 dB puis −40 dB/déc depuis $\omega_0 = 21{,}8$ rad/s) et pics de résonance calculés pour $\xi = 4f_v \in \{0{,}02; 0{,}2; 0{,}8\}$ (56 dB, 36 dB, pas de pic) ; le tracé exact reste à reporter sur le DR. |
| Q10 | Amplitudes des figures 13 a–d | Chaîne complète : $\xi = A(1\ \text{rad/s})/(2A(21{,}82\ \text{rad/s}))$, $f_v = \xi/4$, $\eta = \xi/(24\pi r)$ ; la valeur numérique de $\xi$ = lecture graphique, non restituée. Cohérence déduite du texte : $m = 1/(K_sg) \approx 4{,}1$ g, $R-r = 5g/(7\omega_0^2) \approx 14{,}7$ mm. Allure à $\omega_0$ quand $f_v$ croît : amplitude $K_sF_0/(8f_v)$ décroissante. |
| Q16 | Figures 14 a–c et 15 | Conclusion de validation (linéarisation : amplitudes de quelques degrés, courbes 14 superposables au modèle linéarisé ; RSG : $\lvert T_I/N_I\rvert < f = 0{,}1$ lu sur la figure 15) ; lecture graphique non restituée. |
| Q24 | Schéma-bloc du DR | Schéma redonné en bloc texte avec toutes les relations littérales ($\varepsilon = K_aZ_c - K_{cod}\theta_m$, $u = K_hH_c\varepsilon$, $I = (U-K\Omega_m)/(R+Lp)$, $C_m = KI$, $J_{ee}p\Omega_m = C_m - C_{rr}$, $Z = k_rR_p\Theta_m$, $M_\theta = K_{cod}\Theta_m$) ; le remplissage du DR reste à reporter. |
| Q27 | Courbes DR : $i(t)$ et $\omega_m(t)$ pour un échelon de 24 V | Formules d'identification complètes : $i_0 = u_0/R$, $i_\infty = C_{rr0}/K$, $\omega_\infty = (u_0 - Ri_\infty)/K$, $R = u_0/i_0$, $K = C_{rr0}/i_\infty$, $J_{ee} = \tau_mK^2/R$ ; croix avec les valeurs données en §5.2 ($C_{rr0} = 2{,}7\times10^{-3}$ N·m, $T_m = 3\times10^{-2}$ s). Valeurs numériques de $i_0, i_\infty, \omega_\infty$ = lectures graphiques, non restituées. |
| Q30 | DR : Bode de $H_{BO}$ pour $K_p = 1$ (correcteur P) | Méthode complète : translation verticale de $20\log_{10}K_p$, lecture de $\omega_c$, $M_\varphi = 180° + \varphi(\omega_c)$ ; avec $K_p \approx 10^{-7}$, $M_\varphi \approx 90° \ge 60°$ (stable). Tracé à reporter sur le DR. |
| Q31 | DR : Bode de la BO avec correcteur PI ($K_p = 1$, $T_i = 1$ s) | Méthode complète : lire $\omega^*$ à $\varphi = -120°$, puis $K_p = 10^{-G_{dB}(\omega^*)/20}$ ; valeur numérique = lecture graphique, non restituée. |
| Q32 | Figure 16 : réponse indicielle à 50 mm | Méthode complète : $D\% = (z_{max}-50)/50 < 10\%$, $T_{r5\%} < 0{,}2$ s (bande 47,5–52,5 mm), $M_\varphi \ge 60°$, précision < 1 mm ; conclusion de conformité selon la lecture de la courbe, non restituée. |

Note de cohérence : les données numériques de Q8 ($\omega_0 = 21{,}8$ rad/s, $K_s = 25$ N$^{-1}$, $\xi = 4f_v$) sont cohérentes entre elles — elles impliquent $m \approx 4{,}1$ g et $R-r \approx 14{,}7$ mm, et la formule de $\xi$ trouvée en Q7 redonne bien $\xi = 4f_v$ avec ces valeurs.

## Points contrôlés

- **Q1–Q3 :** aire du trapèze $x_M = V_{M_x}(T-T_a)$ ; TEC : $C_m = J_e\dot V_x/\lambda$ (phases $\pm J_eV_{M_x}/(\lambda T_a)$, plateau nul) ; $P_{max} = J_ex_M^2/(\lambda^2T_a(T-T_a)^2)$ ; dérivée $(T-T_a)(T-3T_a)$ → $T_a = T/3$.
- **Q4 :** $\lambda = kR_p = 2\times10^{-3}$ m ; $V_{M_x} = 0{,}825$ m/s ; $\omega_{mm} = 412{,}5$ rad/s → $N \approx 3\,937$ tr/min < 4 150 tr/min ($V_{max,dispo} \approx 0{,}869$ m/s) → moteur validé, marge ≈ 5 %.
- **Q5–Q7 :** RSG en I → $v = (R-r)\dot\theta$, $\omega_b = -(R-r)\dot\theta/r$ ; PFD (projection sur $\vec{z_1}$) → équation (1) ; TMD en G ($J = \frac{2}{5}mr^2$, bras $r$) → équation (2) ; combinaison → équation (3) avec le facteur $7/5$ ; linéarisation + Laplace → $K_s = 1/mg$, $\omega_0 = \sqrt{5g/7(R-r)}$, $\xi = \frac{f_v}{2m}\sqrt{5(R-r)/7g}$.
- **Q9–Q10 :** $|H(j\omega_0)| = K_s/(2\xi) = K_s/(8f_v)$ → réglage $\omega_b = \omega_0$ ; rapport $A(0)/A(\omega_0) = 2\xi$ ; allure à $\omega_0$ : amplitude décroissante quand $f_v$ croît.
- **Q11–Q15 :** Euler $Y_{i+1} = Y_i + hF(t_i,Y_i)$ ; code `fi`, `Euler`, `VerifRSG` conformes à l'énoncé ($Y = (\dot\theta,\theta)$, stockage $[t,\theta,\dot\theta]$) ; complexité $\Theta(T_{max}/h)$, $h/10$ → temps ×10.
- **Q17–Q18 :** `Valeur_efficace` en $\Theta(b)$ ; `Temps_coagulation` en $\Theta(N(N_{max}-N)) = O(N_{max}N)$ ; ligne 7' en $O(N_{max})$ (fenêtre glissante, gain ≈ facteur $N$).
- **Q19–Q21 :** tampon = FIFO → file et non pile ; `Init_tampon` et lignes 7–10 (defiler/Mesure/enfiler + mise à jour O(1)) écrits avec les seules fonctions autorisées.
- **Q22–Q23 :** $J_{ee} = J_m+J_r+m_p(k_rR_p)^2$ ; $C_{rr}(t) = C_{rrrr} + (F_r+m_pg)k_rR_p \approx C_{rrrr} + 1{,}54\times10^{-3}$ N·m (remontée) ; forme $C_m = C_{rr} + J_{ee}\dot\omega_m$.
- **Q25 :** $K_a = 2000/(2\pi k_rR_p) = 6{,}11\times10^5$ pt/m (611 pt/mm).
- **Q26 :** $\Omega_m/U = K/(J_{ee}Lp^2+J_{ee}Rp+K^2)$ (gain $1/K$, $\omega_0 = K/\sqrt{J_{ee}L}$) ; $I/U = J_{ee}p/(\ldots)$ (passe-bande, $I_\infty = 0$ à vide) — formes canoniques vérifiées.
- **Q28–Q29 :** $H_{BO} = K_pK_1/(p(1+T_mp))$ (classe 1 → $\varepsilon_\infty = 0$) ; $H_{CC}(0) = K_2/(K_pK_a)$ → $z_\infty = K_2C_{rr0}/(K_pK_a)$ ; précision < 1 mm → $K_p > 1{,}2\times10^{-7}$ (peu contraignant).
- **Q33–Q34 :** $v_{max} = 226$ mm/s → $\Delta z_{ech} = 2{,}26$ mm ; $\Delta z_{cod} = 2\pi k_rR_p/2000 = 1{,}6\ \mu$m ; $\Delta Z_{max} \approx 2{,}27$ mm > 1 mm (non compatible) ; à vitesse lente ($v = 81{,}7$ mm/s) : $\Delta Z'_{max} \approx 0{,}82$ mm < 1 mm (compatible) ; $\Delta V = \pi D_f^2/4 \times 0{,}82$ mm $\approx 1{,}45\times10^{-7}$ m³ ≈ 145 µL.
- **Forme :** en-têtes conformes (`# CCINP MP — Sciences industrielles 2015 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`), sections « Présentation du sujet » et « Bilan » présentes dans les deux fichiers, numérotation `### Q1`…`### Q35` avec `#### Solution` dans chaque version, `> [!INDICATION]` avant chaque solution dans le guidé, rappels de cours par partie, une relation par ligne de bloc `$$…$$`, pas de `\begin{align}`, `\newcommand` ni TikZ, matrices en `pmatrix` (aucune matrice ici), aucun caractère de contrôle ; taille du guidé ≈ 1,33 × celle du brut (35 005 o contre 26 360 o).

## Compteurs

Les limites documentaires ne sont pas comptées comme des erreurs. Le compteur de questions non traitées à partir de la source dénombre les questions **partiellement indécidables sans les images** : Q8, Q10, Q16, Q24, Q27, Q30, Q31, Q32. Aucune question n'est omise.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 8
