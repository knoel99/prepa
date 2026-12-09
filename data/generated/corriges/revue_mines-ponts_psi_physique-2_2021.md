# Revue — Mines-Ponts PSI — Physique 2 2021

Les deux corrigés comportent les 32 questions du sujet, dans la numérotation de l'énoncé. La source disponible est l'extraction textuelle du sujet (8 pages) : les figures 1 à 7 et les courbes de la figure 5 sont des images sans texte, non OCRisées. Aucune copie de candidat, correction de référence ou rapport de jury n'a été fourni.

## Lectures qui ne peuvent pas être achevées

| Questions | Élément manquant | Méthode et réponse retenues |
|---|---|---|
| Q4 | Schéma de la figure 3-a (élargisseur) | Télescope afocal standard : grandissement $d_0' = d_0 f_2'/f_1'$, encombrement $f_1'+f_2' = f_1'(d_0+d_0')/d_0$ ; variante Galilée d'encombrement $f_2'-|f_1'|$. La géométrie (deux lentilles, foyers confondus) est la lecture usuelle, déductible du texte (« positionner les foyers »). |
| Q5, Q6 | Schéma de la figure 3-b (prisme diviseur : largeur $2b$, angle $\alpha=\pi/4$) | $d_0'' = d_0'/2$ (deux faisceaux identiques et disjoints se partageant la largeur incidente) ; différence de marche nulle = même épaisseur de verre traversée ; lame semi-réfléchissante proposée comme autre diviseur (non nulle). Pour Q6, la forme imposée par l'énoncé $d_0'/(2b) = g/(g-1)$ et la réfraction à $\pi/4$ donnent $g(n_p) = \sqrt{2n_p^2-1}$ (Snell : $\tan r = 1/g$) ; condition de séparation $b > d_0'(g-1)/(2g)$ lue dans le sens « grand $b$ = faisceaux écartés ». La relation géométrique intermédiaire vient de la figure ; la fonction $g$ et le sens de l'inégalité sont déductibles du texte. |
| Q7 | Orientation de la figure 4 (bissectrice des faisceaux selon $\vec{u}_{bx}$) | $f_{d1}-f_{d2} = (\vec{u}_{be2}-\vec{u}_{be1})\cdot\vec{V}/\lambda_e$, soit $\pm 2\sin(\theta/2)V_y/\lambda_e$ selon l'orientation ; seule la composante perpendiculaire à la bissectrice intervient. Le signe dépend de la convention d'orientation des faisceaux (précisé dans les corrigés). |
| Q16 | Courbes de la figure 5 (profils des solutions 1 et 2) | Aucune lecture de $v_{\max}$ inventée. Méthode donnée : profil le plus parabolique = le plus laminaire ; $Q = \pi R^2\langle v\rangle$ (ou $\pi R^2 v_{\max}/2$) ; $\mathrm{Re}_i = 2\rho_i Q_i/(\pi\eta_i R)$ ($\mathrm{Re}_1 \approx 5\times10^7 Q_1$, $\mathrm{Re}_2 \approx 1\times10^7 Q_2$ en SI). Conclusion qualitative solide : à débit égal $\mathrm{Re}_2/\mathrm{Re}_1 = 1{,}2/5{,}5 \approx 0{,}2$, la solution sucrée (plus visqueuse) est la plus laminaire. |
| Q26, Q27 | Schéma de la figure 7 (montage à ALI) et phase initiale de $e_2$ | Lecture standard retenue : ALI en sommateur inverseur, $s = -R(e_1/R_1+e_2/R_2)$, puis étage inverseur à résistances égales ; avec $R=R_1=R_2=47$ kΩ : $s = \pm(e_1+e_2)$, tracé sur $4\times10^{-4}$ s (sauts de 12 V aux fronts de $e_2$, extrema $\pm10$ V). Cette lecture est cohérente avec Q28 (écrêtage 0/15 V → salves) et Q29 (slew rate). L'allure tracée est à un signe global près. |

## Conventions et contrôles

- **Q1–Q3** : signe de la formule Doppler contrôlé sur les cas limites (approche → fréquence reçue plus haute). L'écart relatif maximal $2\|\vec{V}\|/c_0 \approx 7\times10^{-10}$ est cohérent avec la nécessité du battement.
- **Q7–Q9, Q13** : la composante mesurée est $V_y$ (perpendiculaire à la bissectrice, plan des faisceaux) ; $f_c = 2\sin(\theta/2)|V_y|/\lambda_e \approx 1\times10^4$ Hz pour 10 cm/s ; $V_{\max} = \lambda_e/(2\tau\sin(\theta/2)) \approx 2\times10^3$ m/s ; $f_{B,\mathrm{opt}} = 1/(2\tau) \approx 1\times10^8$ Hz. Cohérence interne vérifiée : $f_B = kV_{\max}/2$ avec $k = 2\sin(\theta/2)/\lambda_e$.
- **Q15** : $A = \Delta P R^2/(4\eta L)$, $Q = \pi R^2 A/2$ (vitesse moyenne $A/2$) ; cohérence avec la loi de Poiseuille $Q = \pi R^4\Delta P/(8\eta L)$.
- **Q18–Q19** : $c = \sqrt{\gamma RT/M} \approx 3{,}4\times10^2$ m/s à 20 °C ; $Z_a = \rho_0 c \approx 4{,}1\times10^2$ kg·m$^{-2}$·s$^{-1}$ ; à 120 dB, $v_m = \sqrt{2I_0 10^{12}/Z_a} \approx 7\times10^{-2}$ m/s, fréquence de battement $\approx 8\times10^3$ Hz, bien dans la plage du vélocimètre ($V_{\max} \approx 2\times10^3$ m/s, $1/\tau \approx 2\times10^8$ Hz).
- **Q21–Q25** : modes $p_n = A_n\cos(n\pi z/a)$, $\omega_{c,n} = n\pi c/a$, $v_\varphi v_g = c^2$ ; condition $\lambda > 2a$ ($a < 4\times10^{-3}$ m à 40 kHz) ; guide circulaire 11 mm : seuil $\mu_{nm} < 2\pi f a/c \approx 4{,}0$ → modes $(0,1)$, $(1,1)$, $(2,1)$, $(0,2)$ ; salves de 4 périodes ($\tau_s = 10^{-4}$ s) résolues si $L \gtrsim 2\times10^{-2}$ m (écart des $1/v_g$ entre $(0,2)$ et $(0,1)$).
- **Q29** : pente requise par la sinusoïde de 4 V à 40 kHz : $A\omega \approx 1\times10^6$ V/s $> SR = 5\times10^5$ V/s → distorsion ; seuil $A \leq SR/(2\pi f_1) \approx 2$ V.
- **Q31–Q32** : $f_0 = 9\eta_f/(\pi\rho_p d_p^2) \approx 5\times10^4$ Hz ; à 40 kHz, erreur $\approx 21\%$ ; erreur < 1 % pour $f < f_0\sqrt{1/0{,}99^2-1} \approx 7\times10^3$ Hz.
- **Applications numériques** : données avec un seul chiffre significatif, comme exigé par l'énoncé (les valeurs non arrondies figurent en clair dans les corrigés).
- Pas d'erreur majeure identifiée dans les résultats déductibles du texte. Une imprécision mineure assumée : le signe de $f_{d1}-f_{d2}$ en Q7 et le signe global de $s$ en Q27 dépendent de conventions d'orientation des figures, indiquées dans les corrigés.

erreurs_majeures: 0  
erreurs_mineures: 1  
questions_non_traitees_source: 5
