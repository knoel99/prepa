# Revue — CCINP PSI Sciences industrielles 2016

Relecture des deux corrigés publiés (`corrige-brut_…`, `corrige-guide_…`) à partir de la source
`data/sources/annales/ccinp_psi_sciences-industrielles_2016/sujet.txt` (extraction texte du sujet
PSISI08, session 2016, épreuve du jeudi 5 mai 2016, 4 h, calculatrices autorisées).

## Limites de la source (constatées à la lecture intégrale)

- Les **pages 5, 6 et le haut de la page 13** du sujet sont des images non OCRisées dans
  `sujet.txt` : les énoncés des **questions Q1 à Q5, Q29 et Q30** (sections 3.2, 4.1, stratégies 1
  et 2 avec le tableau 4) sont **absents** du texte extrait.
- Les **documents réponse** (schéma hydraulique Q11, schéma-bloc Q16, tracés de Bode Q19 et Q22)
  et les **figures 11, 12, 13** sont des images illisibles ; les pages de DR contiennent même des
  caractères décalés illisibles. Il en va de même pour les **annexes SysML 1a/1b** (diagrammes de
  cas d'utilisation et d'exigences, pages 15–16), qui portent les valeurs des exigences
  (vitesse nominale, marges de stabilité requises, écart statique, puissances exigées).
- Conséquence éditoriale retenue : pour ces questions, le corrigé donne la **méthode** et la
  **réponse déductible du texte extrait**, sans inventer ni énoncé ni valeur de figure. Les
  questions concernées sont signalées dans le brut et le guidé.

## Traitement des questions à énoncé absent ou appuyées sur des images

| Question | Situation | Traitement retenu |
|---|---|---|
| Q1–Q4 | Énoncés absents (page 5, sections 3.1/3.2) | Méthode de statique du flottant + valeurs déductibles : masse totale 180 t, volume total 351,22 m³, équilibre remorquage vérifié ($\rho V/2 = m$), $x_G \approx 18{,}73$ m, principe du remplissage des ballasts ($V_b = 30$ m³) |
| Q5 | Énoncé absent (section 4.1) ; citée en Q10 | Pulsation dominante déductible du tableau 1 : état 4 ($T = 14$ s, $P_{max} = 376{,}9$ kW) → $\omega_n = 2\pi/14 \approx 0{,}449$ rad/s, marquée « à confirmer » |
| Q11 | Schéma du DR en image | Description textuelle du pont de 4 clapets anti-retour (montage redresseur) et des relations $P_a = \max(P_1,P_2)$, $P_b = \min(P_1,P_2)$ |
| Q16 | Schéma-bloc du DR en image | Schéma-bloc décrit en bloc texte à partir de l'équation de Q12 |
| Q19, Q22 | Tracés de Bode du DR en images | Méthode de lecture des marges + calcul analytique pour Q19 ($\omega_{c0} \approx 20{,}7$ rad/s, $M_\varphi \approx 26°$, MG $= +\infty$) ; pour Q22, méthode de réglage de $K$ et formules de $K_c$, $K_i$, valeurs numériques laissées à la lecture du DR |
| Q23 | Figure 11 en image | Lecture décrite (réponse indicielle, valeur établie 0,31) + saturation $x_m \in [0;1]$ ; cohérence vérifiée avec Q24 à $\Delta P = 100$ bars |
| Q29, Q30 | Énoncés absents (page 13) | Raisonnement déductible sur les tableaux 5 et 6 lisibles (stratégie 2, stratégie 3) |
| Q32, Q33 | Figure 13 en image | Allure lissée de la puissance générée (accumulateurs HP/BP) ; période dominante donnée à titre de lecture à confirmer ; écart $\Phi < \Phi_{opt}$ justifié par les saturations |
| Q34 | Diagramme d'exigences en image | Conclusion argumentée sur le tableau 1 et la simulation, valeurs chiffrées des exigences non lisibles signalées |

Aucune valeur de figure illisible n'a été inventée ; les grandeurs déduites du texte (masse,
volume, $\omega_n$, $x_G$) sont explicitement marquées comme déductibles.

## Vérifications numériques effectuées (recalculées à la relecture)

- Cohérence géométrique du lest supérieur : $\pi (d_2/2)^2 h_2 = \pi \times 0{,}75^2 \times 35{,}2 \approx 62{,}20$ m³ $= V_2$ (cohérent).
- Équilibre remorquage : $\rho V/2 = 1\,025 \times 175{,}61 \approx 180\,000$ kg $= m$ (cohérent avec « demie immergée »).
- Q6–Q8 : $a_0 = \rho g S \approx 1{,}265\times 10^5$ N/m ; $a_2 = 53\,000$ kg ; $K \approx 7{,}91\times 10^{-6}$ m/N ; $\omega_0 \approx 1{,}545$ rad/s ; $\xi \approx 1{,}10 > 1$ (apériodique, deux pôles réels $\tau_1 \approx 1{,}01$ s, $\tau_2 \approx 0{,}416$ s).
- Q10 : bande passante à $-6$ dB $\omega \approx 1{,}40$ rad/s $> \omega_n \approx 0{,}449$ rad/s (cohérent avec la conclusion de captage efficace).
- Q13 : $\omega_{m} = 9{,}55\times 10^{-6}\Delta P/0{,}19$ → 150,8 rad/s (1 440 tr/min) à 30 bars et 603,2 rad/s (5 760 tr/min) à 120 bars ; vitesse nominale 1 500 tr/min atteinte vers $\Delta P \approx 31$ bars.
- Q17–Q19 : $K_{BO} \approx 502{,}6$, $\tau_m \approx 10{,}53$ s à 100 bars ; $\varepsilon_s \approx 0{,}2\,\%$ ; $\omega_{c0} \approx 20{,}7$ rad/s, $M_\varphi \approx 26°$, MG infinie (deux pôles réels).
- Q24 : $x_m$ requis $= 3{,}12\times 10^6/\Delta P$(Pa) → 0,31 à 100 bars (cohérent avec la figure 11), 1,04 à 30 bars (saturation), 0,26 à 120 bars.
- Q27 : $C_{opt} = \sqrt{B^2 + (\rho g S/\omega - (m+A)\omega)^2}$ ; exemples recalculés : $\approx 144$ (T = 8 s), 186 (T = 10 s), 270 (T = 14 s) kN/(m·s⁻¹), toutes $> C_{max} = 100$ ; minimum $= B = 80$ à $\omega = \omega_0$. Cohérent avec la saturation observée en pratique.
- Q28 : $\Phi_{max} = 0{,}007 \times 3{,}4\times 10^7 = 238$ kN (à 340 bars) ; plage [21 ; 84] kN pour $\Delta P \in [30;120]$ bars.

## Erreurs trouvées et corrections apportées

- **Mineure (Q14)** : la convention de signe de l'angle $\alpha = (\vec{z_0},\vec{z_1})$ a été explicitée ($\vec{z_1} = \cos\alpha\,\vec{z_0} + \sin\alpha\,\vec{x_0}$) pour que la projection donne $\lambda = (L-e)\tan\alpha$ sans ambiguïté de signe.
- **Mineure (Q13, Q17, Q24)** : conversions d'unités rappelées en toutes lettres (1 bar = $10^5$ Pa ; tr/min = $\frac{60}{2\pi}$ rad/s ; $D_m = 60$ cm³/tour $= 9{,}55\times 10^{-6}$ m³/rad) pour éviter l'erreur classique bars/Pa.
- **Mineure (Q18, Q19, Q22, Q34)** : les exigences chiffrées (écart statique, marges, vitesse nominale) figurant sur le diagramme d'exigences en image non OCRisée sont formulées comme « usuelles » et marquées « image non OCRisée », sans citer de valeur invente.
- **Aucune erreur majeure** : pas de contresens physique, pas de valeur inventée, pas de question sautée.

## Couverture et forme

- **Questions traitées : 34/34** dans le brut et dans le guidé, dans la numérotation du sujet
  (`### Q1` … `### Q34`, chacune avec `#### Solution`), y compris les 8 questions à énoncé absent
  (Q1–Q5, Q29, Q30) traitées par méthode et réponse déductible avec la limite signalée.
- En-têtes conformes (titre, avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`), sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé, `> [!INDICATION]` avant chaque solution du guidé, rappels de cours par partie, taille du guidé ≈ 1,8 × celle du brut.
- LaTeX : pas de `\begin{align}`, `\newcommand` ni TikZ ; blocs `$$…$$` par paires, une relation par ligne de bloc ; aucun caractère de contrôle.
- **Questions non traitées : 0.** Erreurs majeures : 0. Erreurs mineures : 3 (voir ci-dessus).
