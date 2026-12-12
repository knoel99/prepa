# Revue — CCINP PC — Physique 2022

Les deux corrigés (brut et guidé) comportent les **41 questions** du sujet (Q1 à Q41), dans la numérotation de l'énoncé. La source disponible est l'extraction textuelle du sujet ; aucune copie de candidat, correction de référence ou rapport de jury n'a été fourni. Les calculs numériques ont été refaits à la main (unités SI, chiffres significatifs cohérents avec les données).

## Lectures qui ne peuvent pas être achevées

| Questions | Élément manquant | Résultat conservé |
|---|---|---|
| Q5, Q6 | Figure 2 (position initiale de l'anémomètre, image non OCRisée) | Schéma décrit en bloc texte (vue de dessus, 4 coupelles à 90°, vent horizontal) ; comparaison des normes de $\vec{F}_N$ déduite de la symétrie $\lVert\vec{F}_N(-\beta)\rVert = \lVert\vec{F}_N(\beta)\rVert$ et de $C_N$ maximal face concave (document 2) : max face au vent, min dos au vent, intermédiaires égales pour les deux latérales. Sens de rotation déduit du moment résultant. Aucune valeur d'incidence autre que 0, ±90°, 180° supposée. |
| Q9 | Graphe du document 3 (image non OCRisée) | Interprétation qualitative du couple décroissant avec $f$ (vitesse relative $U \mp 2\pi r f$, asymétrie $C_N$ concave/convexe) ; aucune valeur de $\Gamma$ supposée. |
| Q11 | Graphe du document 3 ($\Gamma$ en fonction de $f$ pour $U = 8{,}0$ m·s⁻¹) | Méthode complète : $\ell_0 = U/f_{\max}$ où $f_{\max}$ est l'abscisse de l'annulation de $\Gamma$. Valeur $\ell_0 \approx 3{,}0$ m donnée à partir de la lecture usuelle $f_{\max} \approx 2{,}7$ Hz ; la lecture exacte dépend de la figure (image) et n'est pas vérifiable depuis le texte. |
| Q17 | Figure 4 (courbe d'étalonnage $E_f(U)$, image) | Explication déduite de la formule de Q16 : $E_f \propto (a_0 + b_0\sqrt{U})^{1/2}$, pente décroissante, donc $\delta U = \delta E_f/(dE_f/dU)$ croissante. Aucun point de courbe supposé. |
| Q27 | Figure 7 (profils $\theta_f/\theta_0$ pour plusieurs $\ell_r$, image) | Conclusion déduite de la solution analytique de Q26 : profil quasi uniforme si $\ell_r \ll \ell$ (rapport des cosinus hyperboliques négligeable hors des extrémités). |
| Q32 | Figure 10 (focalisation, image) | Allure de l'enveloppe décrite en bloc texte : cylindre de rayon $W_0$, convergence vers $F'$, waist $w_0$, divergence symétrique. |
| Q33 (géométrie) | Figure 9 (croisement des faisceaux, image) | $\delta x = 2w_0/\sin\alpha$ déduit de la géométrie du losange d'intersection (projection de la largeur des faisceaux sur $x$) ; $\alpha = 6{,}0°$ et $\lambda_0$ lus dans le texte. |

## Conventions et contrôles

- **Q3–Q4 :** signes des moments explicités (poids de rappel, $-mgL\sin\theta$ ; force aérodynamique $+\mu U^2L\cos\theta$) ; équilibre $\tan\theta_{\mathrm{eq}} = \mu U^2/(mg)$, $U \approx 2{,}0$ m·s⁻¹, cohérent avec « quelques m·s⁻¹ ».
- **Q12 :** hypothèses explicitées (flux sinusoïdal, une période par tour, résistance propre de la bobine négligée, $L\omega \ll R_{\mathrm{osc}}$ vérifié numériquement : 2,6 Ω contre 10⁶ Ω) ; $\Gamma_{\mathrm{res}} = U^2/(2R_{\mathrm{osc}}\omega) \approx 2{,}1\cdot 10^{-6}$ N·m, comparé au mN·m du document 3.
- **Q13–Q16 :** $R_0 = 4\rho_{\mathrm{Pt}}\ell/(\pi d^2) \approx 141\ \Omega$ ; loi de King avec $K = \pi d\ell/(\gamma R_0)$ ; $E_f = \sqrt{K R_f(R_f-R_0)(a_0+b_0\sqrt{U})}$.
- **Q18–Q22 :** flottaison $= (\rho_0-\rho_f)g\ell d^2\vec{e}_z$, gaz parfait à même pression $\rho_f = \rho_0 T_0/T_f$ ; viscosité $\delta F_v \approx -\eta\ell u\vec{e}_z$ (gradients transverses dominants, $d\ll\ell$) ; $u \approx 2{,}8\cdot 10^{-7}$ m·s⁻¹.
- **Q23–Q26 :** signes vérifiés dans l'équation $\theta_f'' - K_1\theta_f = K_2$ ($K_2 < 0$, donc $\theta_0 = -K_2\ell_r^2 > 0$) ; conditions aux limites $\theta_f(\pm\ell/2)=0$ vérifiées par la solution en cosinus hyperbolique.
- **Q29–Q31 :** identité $\cos a\cos b$ du formulaire utilisée ; $\Delta y = \lambda_0/(2\sin\alpha) \approx 2{,}46\ \mu$m ; $v_y = f_d\Delta y \approx 6{,}0$ m·s⁻¹.
- **Q36–Q41 :** $\lambda = \lambda_0/n \approx 155$ nm ; $\theta_B \approx \lambda f_S/(2c_S) \approx 7{,}5\cdot 10^{-4}$ rad ; $f_L' = f_L + f_S$ ; $v_{\mathrm{franges}} = f_S\Delta y \approx 98{,}5$ m·s⁻¹ ; signe de $f_d - f_S$ = signe de $v_y$. Cohérence interne : Q40 utilise $\Delta y$ de Q30 et $f_S$ de l'énoncé.
- Mise en forme : en-têtes conformes, une seule relation par bloc `$$…$$`, pas de `\begin{align}`, `\newcommand` ni TikZ, pas de caractère de contrôle ; le guidé contient une indication avant chaque solution et fait 1,33 fois la taille du brut.

Aucune erreur majeure ou mineure identifiée dans les résultats déductibles du texte. La seule question dont la valeur chiffrée dépend d'une figure image non OCRisée est Q11 (comptée ci-dessous).

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 1
