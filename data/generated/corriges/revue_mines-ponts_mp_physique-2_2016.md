# Revue — Mines-Ponts MP — Physique 2 2016

Rédaction originale à partir du sujet extrait en texte (8 pages, 26 questions, 4 parties). Aucune copie antérieure ni aucun rapport de jury ne sont fournis. Les deux corrigés (brut et guidé) traitent les questions Q1 à Q26 dans la numérotation exacte du sujet.

## Limites de la source

- **Figure 1 (Q6–Q7)** : distribution de Maxwell des vitesses illisible en texte. Aucune abscisse n'est lue sur le graphe : les vitesses caractéristiques sont recalculées par la théorie, $v_{pp} = \sqrt{2RT/M}$ et $\sigma_v = \sqrt{3RT/M}$ à 290 K, et la cohérence est vérifiée avec l'indication textuelle de la légende (« $v_{pp}$ représente environ 80 % de $\sigma_v$ », rapport théorique $\sqrt{2/3} \approx 0{,}82$). Pour Q6, le critère de retenue d'atmosphère est posé en comparant $v_{\text{lib}}$ aux vitesses thermiques ; les exposants de la queue de distribution sont donnés à titre d'ordre de grandeur.
- **Figure 2 (Q9–Q11)** : géométrie étoile-planète-barycentre illisible. La vitesse radiale est reconstruite depuis le texte seul : projection de $\vec{v_G} + \vec{v}$ sur la ligne de visée, $v_r = v_G + v\cos\theta$. Le signe de $\cos\theta$ n'a pas d'incidence sur $\delta f = fv/c$ (amplitude de la modulation).
- **Figures 3 et 4 (Q13–Q14, Q23–Q24)** : les graphes d'acquisition et le schéma de la cascade sont des images. Pour Q13–Q14, seules les allures sont décrites (bande à $25\,000 \pm 250$ ; pics de 2500 aux canaux 34 et 67), avec des échelles d'axe proposées à titre indicatif. Pour Q23–Q24, la récurrence de l'énoncé ($P_{Sk} = \gamma_k(P_{S,k-1} - P_{BE}) + P_{BSk}$, chaîne auto-alimentée $P_{S1} = P_{BS1}$) est suivie à la lettre et redonne la formule de Friis classique $f_{12} = f_1 + (f_2-1)/\gamma_1$.
- **Q8** : la longueur d'onde $\lambda \approx 550$ nm (visible) est une hypothèse de travail, énoncée comme telle dans les deux corrigés ; le résultat (séparation angulaire $2\times10^{-9}$ rad très inférieure à la limite de diffraction $3{,}4\times10^{-7}$ rad) est robuste à ce choix.

## Vérifications de calculs et de conventions

- **Unités et conversions** : $T = 2{,}00\ \text{h} = 7{,}20\times10^3$ s (Q2) ; $t_P = 19\ \text{h}\ 30 = 7{,}02\times10^4$ s (Q4) ; $T_J = 4335$ jours $= 3{,}745\times10^8$ s (Q12) ; 42 a.l. $= 3{,}97\times10^{17}$ m (Q8) ; $C = 47$ nF (Q26). Toutes les grandeurs sont passées en SI avant les applications numériques.
- **Q2** : $M_P = 4\pi^2 r^3/(GT^2) \approx 1{,}51\times10^{24}$ kg ; densité moyenne $\approx 2{,}9\times10^3\ \text{kg/m}^3$. Le test de structure est quantitatif : noyau de densité $10^4\ \text{kg/m}^3$ et de rayon $0{,}5 R_T$ → masse $\approx 1{,}36\times10^{24}$ kg (≈ 90 % de $M_P$), densité de manteau restante $\approx 410\ \text{kg/m}^3$ < densité de l'eau → hypothèse rejetée. Conclusion « non » fondée.
- **Q3–Q5** : $g(R_P) = GM_P/R_P^2 \approx 4{,}04\ \text{m/s}^2$ ; $\omega^2 R_P \approx 4{,}0\times10^{-2}\ \text{m/s}^2$ (écart pôle/équateur ≈ 1 %) ; $v_{\text{lib}} = \sqrt{2GM_P/R_P} \approx 6{,}36\ \text{km/s}$, cohérent avec $v_{\text{lib}} = \sqrt{2gR_P}$.
- **Q7** : $\sigma_v(\mathrm{O_2}, 290\ \mathrm{K}) \approx 475\ \text{m/s}$ ; $v_{pp} \approx 388\ \text{m/s}$ ; rapport $0{,}82$, conforme à la légende de la figure 1.
- **Q9–Q12** : signes Doppler respectés ($|\Delta f|/f = |v_r|/c$, $\Delta f > 0$ si rapprochement) ; $\delta f = fv/c$ ; $GE = \delta f c T/(2\pi f)$ ; $M_P \approx M_E GE/r$ avec $r = (GM_E T^2/4\pi^2)^{1/3}$ ; Soleil-Jupiter : $GE \approx 7{,}43\times10^8$ m, $v_S \approx 12{,}5\ \text{m/s}$, $\delta f/f \approx 4{,}2\times10^{-8}$.
- **Q13–Q15** : moyenne $n\bar{b} = 25\,000$, écart-type $\sqrt{n}\,\sigma = 250$ ; détection à $2500/250 = 10\sigma$ ; condition $n \gtrsim (\sigma/s_p)^2$ (25 acquisitions pour RSB = 1 avec $\sigma = 5$, $s_p = 1$).
- **Q16–Q18** : COP de Carnot $\varepsilon_{\max} = T_f/(T_c - T_f)$ ; 1,5 W entre 50 K et 20 K ; 60 mW entre 20 K et 4 K ; fractions $(T_i - T_f)/T_i$ : 7 % (cuisine, 300→279 K), 60 % (50→20 K), 80 % (20→4 K), conformes à la note descriptive citée.
- **Q20–Q24** : $\lambda = 10\log_{10}(e)\,\alpha\ell \approx 4{,}34\,\alpha\ell$ ; $R_{S,\text{db}} = R_{E,\text{db}} - \lambda$ ; $f = 10^{F/10} > 1$ ; récurrence de l'énoncé suivie pas à pas → $f_{12} = f_1 + (f_2-1)/\gamma_1$ puis loi de Friis $f_{1n} = f_1 + \sum_{k\geq2}(f_k-1)/(\gamma_1\cdots\gamma_{k-1})$.
- **Q25–Q26** : $\langle E_C\rangle = \frac{1}{2}C(U^2 + \sigma_b^2)$ ; équipartition sur le degré quadratique $\frac{1}{2}Cb^2$ → $\sigma_b = \sqrt{k_B T/C} \approx 2{,}9\times10^{-7}$ V ≈ 0,3 µV pour 47 nF à 290 K.
- **Forme** : en-têtes conformes (titre, avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; numérotation `### Q1` … `### Q26` avec `#### Solution` dans les deux fichiers ; `> [!INDICATION]` avant chaque solution du guidé ; pas de `\begin{align}`, `\newcommand` ni TikZ ; une seule relation par bloc `$$…$$` ; aucun caractère de contrôle (un caractère parasite échappé dans la première écriture du brut a été éliminé par réécriture complète du fichier).

## Compteurs

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0

Les 26 questions du sujet sont traitées dans l'ordre, dans le brut comme dans le guidé. Les seules limites portent sur les figures 1 à 4 (images sans texte) : méthodes données, grandeurs déductibles du texte ou recalculées théoriquement, aucune valeur de graphe inventée.
