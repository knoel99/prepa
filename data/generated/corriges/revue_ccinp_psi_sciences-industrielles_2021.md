# Revue — CCINP PSI — Sciences industrielles 2021

Relecture du corrigé rédigé par IA (brut et guidé) pour l'épreuve CCINP PSI Sciences industrielles 2021 (robot TROOPER, 34 questions).

- **Couverture** : les 34 questions du sujet (Q1 à Q34, parties II à V) sont traitées, dans la numérotation du sujet, dans le brut comme dans le guidé ; chaque question du guidé comporte au moins une indication (`[!INDICATION]`) avant la solution ; les blocs `[!METHODE]` / `[!PIEGE]` n'apparaissent que dans le guidé.
- **Vérifications de fond effectuées** :
  - Q1 : modélisation $T = 8T_p + (7L+3\ell)/V$ (4 allers chargés de $L$, 3 retours à vide de $L$, 3 décalages de $\ell$) → $V \ge 71{,}5/80 \approx 0{,}89$ m/s ; cohérence avec $V_{max} = 1{,}1$ m/s (tâche en ≈ 305 s ≤ 320 s).
  - Q3 : $v_{max} = k_t\omega_{m,max} = 3{,}75\cdot10^{-3} \times 100\pi \approx 1{,}18$ m/s ≈ 4,24 km/h > 4 km/h (exigence Id 1.5.2).
  - Q4 : aire du trapèze $D = V_{max}(T-\delta t)$ → $\delta t = T - D/V_{max} = 1$ s avec $V_{max} = 4/3{,}6$ m/s (0,91 s avec 1,1 m/s arrondi ; écart signalé dans la solution).
  - Q5 : élimination de (1),(2),(3),(4) → $\tau_m\dot v + v = (k_t/k_m)u_m$, $\tau_m = JR_m/(2k_m^2)$ ; vérification de la solution en rampe : $\alpha_0 = k_tu_0/(k_m\delta t)$ (les exponentielles se compensent, $\tau_m\dot v + v = \alpha_0 t$).
  - Q7 : $\Omega_m = H_mU_m + H_rC_r$ avec $H_m = (1/k_m)/(1+\tau_m p)$ ($K_m = 5$), $H_r = -(R_m/2k_m^2)/(1+\tau_m p) = -12{,}5/(1+0{,}1p)$.
  - Q8 : $K_c = 628/(2\pi) \approx 100$ inc/rad ; $K_a = K_c/k_t \approx 2{,}67\cdot10^4$ inc·s/m ; cohérence avec $K_mK_c = 500$ inc·s⁻¹·V⁻¹ de l'énoncé.
  - Q10 : FTBO = $K_pK_mK_c/(\tau_m p)$, FTBF du 1er ordre, $T_{r5\%} = 3\tau_m/(K_pK_mK_c) = 0{,}3$ s → $K_p = 1/500 = 2\cdot10^{-3}$ V/inc.
  - Q12 : TEC → $M_{eq}\dot v = C_m/r_{eq} - F_{r,eq}$ ; $M_{eq} = 120$ kg, $r_{eq} = k_t/2 = 1{,}875\cdot10^{-3}$ m (≈ 2·10⁻³ m de l'énoncé), $F_{r,eq} = 1200\sin\alpha \approx 200$ N → $\sin\alpha = 1/6$, $\alpha \approx 10°$ (cohérent avec l'exigence Id 1.2.1).
  - Q13 : $C_m$ en créneaux 0,664 / 0,40 / 0,136 N·m (le couple de décélération reste positif car $F_{r,eq} = 200 > M_{eq}\dot v = 132$).
  - Q14 : $C_{max} = k_mU/R_m = 20$ N·m (rotor bloqué) ; tension de croisière ≈ 62 V < 100 V.
  - Q15–Q17 : torseurs cinématiques, $\dot\theta = (r/2e)(\omega_g-\omega_d)$, $V = -(r/2)(\omega_g+\omega_d)$ ; tableau des consignes cohérent avec les signes de Q16.
  - Q21 : $h = 4\times5 - 6 + 1 = 15$ (modèle spatial, 4 pivots glissants) ; Q22 : $h = 3$ sur le modèle de la figure 13, ramené à 0 en remplaçant un pivot par une linéaire annulaire ($\sum c_i = 17$).
  - Q23 : $N_1 = N_2 = mg/(2f_p) \approx 167$ N ; Q24 : $C_{min} = r_p(N_1+N_2) = r_pmg/f_p = r_0mg$, $r_0 = r_p/f_p = 106$ mm (cohérent avec la valeur donnée par l'énoncé), $C = 10{,}6$ N·m < 12 N·m.
  - Q26 : $N_C = g[(b-a)M - cm]/(2b) \approx 55{,}6$ N — le bras de levier $(b-a)$ du poids est celui qui rend l'équation (7) de l'énoncé cohérente (vérifié : (7) s'en déduit par TMD en D) ; Q27 : $m_{max} = M(b-a)/c = 22{,}5$ kg > 10 kg.
  - Q28–Q31 : (5) PFD selon $\vec y$, (6) PFD selon $\vec z$, (7) TMD en D selon $\vec x$ ; $T_D = M\gamma/2 = 33$ N, $N_C \approx 122$ N, $N_D \approx 178$ N, $fN_D = 89$ N > 33 N (pas de glissement) ; $\gamma_{max} = agf/(b+hf) = 2{,}5$ m/s², $\delta t = 1{,}1/2{,}5 = 0{,}44$ s.
- **Points d'attention signalés** :
  - **Figures non OCRisées** : figures 5 et 6 (Q6, Q11), figure 8 et schémas 10–14, diagrammes d'état du document réponse (Q18, Q32–Q34). Pour ces questions, seule la **méthode** est donnée, avec la réponse déductible du texte de l'énoncé (valeurs de $\tau_m$, zone de la perturbation, complétion logique du diagramme d'état) ; aucune valeur graphique précise n'est inventée. Limite signalée ici et dans la présentation des deux corrigés.
  - **Q1** : la modélisation du trajet (4 allers chargés de $L$, 3 retours à vide de $L$, 3 décalages inter-rangées de $\ell$) est une hypothèse explicite ; d'autres conventions raisonnables (retour direct) donnent le même ordre de grandeur (≈ 0,9–1,0 m/s) et la même conclusion (tâche tenable à 1,1 m/s).
  - **Q4** : avec $V_{max} = 4$ km/h exacte ($1{,}111$ m/s), $\delta t = 1$ s ; avec la valeur arrondie $1{,}1$ m/s de l'énoncé, $\delta t \approx 0{,}91$ s — les deux lectures sont indiquées, le sujet retenant $\delta t = 1$ s (cohérent avec Q13).
  - **Q22** : la topologie exacte de la figure 13 (manivelle-bielle-coulisseau) est partiellement lisible ; le calcul d'hyperstatisme (4 liaisons de type pivot/pivot glissant, $n = 4$) et la proposition isostatique (linéaire annulaire, $c = 2$) suivent la méthode standard et le nombre de liaisons imposé.
- **Forme** : en-tête conforme (`# CCINP PSI — Sciences industriales 2021 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; sections « Présentation du sujet » et « Bilan » présentes dans les deux fichiers ; questions en `### Q<n>` suivies de `#### Solution` ; indications `> [!INDICATION]` réservées au guidé, avant chaque solution ; formules en blocs `$$…$$` appariés, une relation par ligne de bloc ; pas de `\begin{align}`, de `\newcommand`, de TikZ ; schémas en blocs ` ```text ` ; aucun caractère de contrôle ; pas de meta.json produit (hors consigne de ce lot).
- **Tailles** : brut ≈ 28,0 ko, guidé ≈ 38,9 ko (ratio ≈ 1,39 ≥ 1,2 requis).
- **Compteurs** : erreurs majeures : 0 ; erreurs mineures : 0 ; questions non traitées : 0.
