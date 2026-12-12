# Revue — CCINP TPC — Modélisation de systèmes physiques ou chimiques 2020

Rédaction originale à partir de l'extrait de l'énoncé (`sujet.txt`). Aucune copie antérieure ni aucun rapport de jury n'est fourni. Les deux corrigés (brut et guidé) comportent les questions Q1 à Q30, dans la numérotation du sujet.

## Limites de la source

- **Figures 1 à 5 : images non OCRisées.** Aucune valeur chiffrée n'a été inventée à partir de ces figures.
- **Figure 2 (Q4, Q5)** : la valeur de $V_{max}$ n'est pas lisible dans le texte extrait. La méthode est donnée (écart entre un maximum et le minimum consécutif) et la valeur retenue, $V_{max} \approx 12\ \mathrm{kJ\cdot mol^{-1}}$, est la barrière de rotation usuelle de l'éthane. Elle est cohérente avec le texte : à 100 K, le tableau 2 donne la même valeur (0,7 J·K⁻¹·mol⁻¹) pour les modèles empêché et oscillateur harmonique, ce qui n'est attendu que si $RT \ll V_{max}$ ; à 2 000 K, la comparaison $RT > V_{max}$ de Q5 exige $V_{max} < 16{,}6\ \mathrm{kJ\cdot mol^{-1}}$. La lecture exacte de la figure reste à confirmer sur le sujet original.
- **Figure 4 (Q16, Q17)** : l'allure des premières fonctions d'onde n'est pas lisible ; on utilise le résultat de cours standard de l'oscillateur harmonique ($\Psi_n$ possède $n$ nœuds et la parité $(-1)^n$), cohérent avec la légende de la figure et avec le tableau 1 des énergies.
- **Figure 5 (Q18)** : le comportement divergent et le nœud supplémentaire quand $\varepsilon > \varepsilon_2$ sont décrits dans le texte de l'énoncé lui-même (« on observe que la fonction d'onde diverge ») ; la réponse (nombre de nœuds $> n$) en découle directement.
- **Figure 1 (Q2, Q6)** : géométrie de l'éthane ; Q6 n'utilise que les données numériques de l'énoncé ($d_{CH} = 0{,}1094$ nm, $\widehat{CCH} = 111{,}4°$, $m_H = 1{,}6737\times10^{-27}$ kg), indépendants de la figure. Les projections de Cram/Newman de Q2 sont des représentations standard, décrites en texte.
- **Figure 3 (II.2)** : puits harmonique approché ; aucune valeur chiffrée n'est requise pour les questions traitées.

## Vérifications de calculs et de signes

- **Q6** : $r = d_{CH}\sin(111{,}4°) = 1{,}018\times10^{-10}$ m ; $I = 3m_H r^{2} = 5{,}21\times10^{-47}\ \mathrm{kg\cdot m^{2}}$ (unités SI, facteur 3 des trois H, carbone sur l'axe donc sans contribution).
- **Q7** : $\sqrt{4\pi^{3}Ik_BT}/(3h) \approx 2{,}59$ à 298,15 K, d'où $S_{ri} \approx 12{,}1\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$, cohérent avec le tableau 2 (12,0 à l'arrondi près). Le facteur de symétrie $\sigma = 3$ est bien présent au dénominateur de la formule (1).
- **Q5** : $RT(100\ \mathrm{K}) \approx 0{,}83$ et $RT(2\,000\ \mathrm{K}) \approx 16{,}6\ \mathrm{kJ\cdot mol^{-1}}$, encadrant $V_{max}$ : rotation empêchée à 100 K, libre à 2 000 K.
- **Q12–Q15** : la récurrence (11) est retrouvée à partir de (8), de (9) et de $\lambda_i = -g_i y_i$ ; le coefficient $12 - 10f_i$ provient de $(\Delta x)^{2}g_i = 12(f_i - 1)$. Aucun signe perdu dans les DL (termes impairs qui se compensent en Q12).
- **Q19** : 100 intervalles → $imax = 101$ points, $dx = (x_{max}-x_{min})/(imax-1) = 0{,}06$ (et non $6/101$).
- **Q21** : cas pair, $y_{-1} = y_1$ et $f_{-1} = f_1$ par parité de $g$ ; la relation (11) en $i = 0$ donne bien $y_1 = (12-10f_0)y_0/(2f_1)$.
- **Q27** : $\varepsilon_n = n + \frac{1}{2}$, conforme au tableau 1 et au spectre analytique $E_n = \hbar\omega(n+\frac{1}{2})$.
- **Conventions** : angles en radians dans les développements limités et les calculs numériques ; unités SI partout ; virgule décimale en français ; formules en blocs `$$` avec une relation par ligne, sans `\begin{align}`, `\newcommand` ni TikZ.

## Cohérence d'ensemble

- La valeur calculée en Q7 (rotation libre à 298,15 K) recoupe le tableau 2, et les commentaires de Q28–Q30 s'appuient tous sur des écarts lus dans ce tableau : les trois modèles y sont ordonnés comme $S_{\text{libre}} \geq S_{\text{empêchée}} \geq S_{\text{oscillateur}}$ à chaque température, ce qui valide l'inégalité de Q30.
- Le code de Q19–Q26 est cohérent avec l'annexe numpy (`np.zeros`, `np.linspace`) et avec l'algorithme 1 de l'énoncé (dichotomie sur $\varepsilon$, test du nombre de nœuds, tolérance $10^{-10}$).

## Compteurs

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0

Toutes les questions Q1 à Q30 sont traitées dans les deux corrigés. La seule valeur dépendante d'une figure (le $V_{max}$ de Q4) est signalée comme limite ci-dessus et n'a pas été inventée ; les questions Q16–Q18 s'appuient sur le résultat de cours standard des fonctions d'onde de l'oscillateur harmonique, cohérent avec le texte de l'énoncé.
