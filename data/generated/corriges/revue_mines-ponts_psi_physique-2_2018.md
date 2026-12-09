# Revue — Mines-Ponts PSI — Physique 2 2018

Relecture des deux corrigés (brut et guidé) de l'épreuve de Physique II 2018 « Étude d'un transducteur électrodynamique » (32 questions, trois parties). La source disponible est l'extraction textuelle du sujet (`data/sources/annales/mines-ponts_psi_physique-2_2018/sujet.txt`) : les figures 1 à 10 y sont des images non OCRisées, et certaines lignes de données sont partiellement illisibles. Aucune copie de candidat, aucun corrigé de référence ni rapport de jury n'a été fourni.

## Lectures qui ne peuvent pas être achevées

| Questions | Élément manquant | Résultat conservé |
|---|---|---|
| Q3 | Tracé de la figure 3 (cycle $M_a(H_a)$) | Le texte décrit le cycle idéalisé (sauts en $\pm H_1$, relation (1) avec $M_a = -M_1$) : noms (champ coercitif, aimantation/induction rémanente), valeurs $B_a = \pm\mu_0 M_1$ à $H_a = 0$, non-linéarité. |
| Q4, Q5 | Tracé des lignes de champ (figure 4) | Comportement qualitatif déductible du texte et de $\mu_r = \infty$ : lignes canalisées, normales au fer, flux conservé. |
| Q16, Q27 | Courbe $|Z|(f)$ et schéma équivalent (figure 6) | $f_0$ et $f_1$ calculées analytiquement (résonance de l'impédance motionnelle) ; les valeurs de $R_m$, $L_m$, $C_m$ sont données dans le texte. |
| Q23, Q24 | Tracé de $D(u)$ (figure 8) | Le texte donne le résultat de l'intégrale (facteur $D(\theta)$, $u = kR_d\sin\theta$) ; $D = 2J_1(u)/u$, $D(0) = 1$, premier zéro à $u \approx 3{,}83$ (résultat classique du disque encastré) ; $kR_d \approx 0{,}36$ à 200 Hz. |
| Q28 | Courbes $r_{ra}$, $x_{ra}$ en fonction de $\alpha$ (figure 9) | $f_2$ proposée à partir de la limite $\alpha < 0{,}5$ énoncée dans le texte de Q25 ($f_2 \approx 280$ Hz) ; toute valeur de $\alpha_2$ de l'ordre de 0,5–1 (quelques centaines de Hz) convient, l'allure du diagramme de Q32 étant inchangée tant que $f_1 < f_2$. |

## Données partiellement illisibles dans l'extraction

- Ligne « $\rho_0 = 56$ kg·m⁻³ » (Q25) : lue comme **$\rho_0 = 1{,}2\ \text{kg}\cdot\text{m}^{-3}$** (masse volumique usuelle de l'air), utilisée pour $m_{ra}$ et $h_{ra}$.
- Ligne « $R = 3$ J·mol⁻¹·K⁻¹ » (Q18) : lue comme **$R = 8{,}3$ J·mol⁻¹·K⁻¹** (constante des gaz parfaits), utilisée pour $c$. Avec ces valeurs, $c \approx 347$ m/s et $\lambda \approx 1{,}73$ m, cohérents avec l'indice $\sqrt{3} \simeq 1{,}73$ donné dans l'énoncé.
- Approximations données dans l'énoncé et utilisées : $16\pi \simeq 50$, $\sqrt{2\times10^{5}} \simeq 450$, $\pi^2 \simeq 10$ (Q27).

## Conventions et contrôles effectués

- **Signes** : avec $\vec{M} = -M_1\vec{u}_x$ en fonctionnement nominal, le calcul donne $B_a \approx -0{,}19$ T et $B_e \approx -2{,}1$ T (champs dirigés suivant $-\vec{u}_x$ et $-\vec{u}_r$). Les signes sont cohérents avec les relations (1)–(3) : $H_a = -H_e e/\ell_a > 0$ au point nominal, $B_a = \mu_0(H_a - M_1) < 0$. La force de Laplace s'écrit $\vec{F}_L = -\ell B_e i\,\vec{u}_x = +\ell|B_e| i\,\vec{u}_x$ pour $i > 0$, et l'équation (6) prend la forme usuelle $u = Ri + L\frac{di}{dt} + \ell|B_e|\dot{x}$. Cohérence vérifiée entre le bilan d'énergie (Q14–Q15) et la loi de Faraday.
- **Q10** : fluctuation relative du champ due au courant $\Delta B_e/|B_e| = \mu_0 N i/(e|B_e|) \approx 1\ \%$ pour $N = 50$, $|i| \leq 1$ A.
- **Q16** : $f_0 = \frac{1}{2\pi}\sqrt{K/m} \approx 71$ Hz, avec $R_m = (\ell B_e)^2/h \approx 25\ \Omega \gg R$, ce qui justifie le maximum de $|Z|$ à la résonance mécanique.
- **Q25** : $m_{ra} = \frac{8}{3}\rho_0 R_d^3 \approx 3{,}2$ g (indépendante de $\omega$), $h_{ra}(\omega) = \frac{\pi\rho_0\omega^2 R_d^4}{2c} \propto \omega^2$ (≈ 0,86 N·s/m à 200 Hz).
- **Q27** : $K_i = \gamma p_0 S_d^2/V_0 \approx 2{,}8\times10^3$ N·m⁻¹, $f_1 = \frac{1}{2\pi}\sqrt{(K+K_i)/m} \approx 79$ Hz.
- **Q31–Q32** : pentes de $10\log|v|^2$ (+20 puis −20 dB/déc, coupure $f_1$) et de $10\log r_{ra}$ (+20 puis 0, coupure $f_2$) ; $10\log P_{ra}$ : +40 dB/déc, plateau 0 dB/déc entre $f_1 \approx 79$ Hz et $f_2 \approx 280$ Hz, puis −20 dB/déc ; bande passante $\approx [80, 280]$ Hz.
- **Forme** : les 32 questions sont traitées dans les deux corrigés, dans la numérotation du sujet, avec `### Q<n>` puis `#### Solution` ; une seule relation par bloc `$$…$$` ; pas de `\begin{align}`, `\newcommand` ni TikZ ; résultats finaux encadrés ; en-tête, avertissement et signature conformes ; le guidé comporte au moins une indication `> [!INDICATION]` avant chaque solution et mesure 1,67 fois le brut (seuil : 1,2).

Aucune erreur majeure ni mineure identifiée dans les résultats déductibles du texte. Les limites documentaires sont comptées à part : une question est comptée ci-dessous lorsque la valeur demandée repose sur une figure illisible, même si la méthode et une valeur proposée sont données.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 1
