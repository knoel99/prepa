# Revue — Mines-Ponts PSI — Physique 2 2015

Les deux corrigés comportent les **23 questions** (Q1–Q23) réparties en deux parties indépendantes, dans la numérotation exacte du sujet, avec les sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide, et un `> [!INDICATION]` (souvent deux ou trois) avant chaque `#### Solution` du guide. La source disponible est l'extraction textuelle du sujet (7 pages) ; aucune copie de candidat, aucun corrigé officiel ni rapport de jury n'a été fourni.

## Limite principale de la source : la figure 5 (diagramme enthalpique)

L'extraction textuelle de l'annexe ne rend pas le diagramme enthalpique du diazote lisible numériquement. Sont lisibles : l'axe des enthalpies massiques (50 à 550 kJ/kg), l'axe des entropies massiques (0,0 à 2,4 kJ/kg/K), les isobares étiquetées en bar, les isothermes en °C (−200 à +60 °C), les iso-volumes, le dôme de saturation avec les titres x = 0,1 à 0,9, et les points M1, M, M2. **Les courbes C1–C4 ne sont pas étiquetées lisiblement.** Conséquences, traitées sans rien inventer :

| Questions | Traitement retenu | Justification |
|---|---|---|
| Q4–Q7 | Identification des courbes déduite de l'énoncé des questions et de la structure standard d'un diagramme $(h,s)$ : C1 = isotherme (asymptote horizontale à basse pression par la loi de Joule), C2 = isobare (pente $T>0$ via $dh = T ds + v dp$), C3 = courbe de saturation (dôme), C4 = isenthalpe horizontale (détente de la vanne, segment $[M_1M_2]$ avec M dans le dôme = mélange liquide–vapeur). | L'énoncé de Q7 (segment $[M_1M_2]$, état en M) impose que C4 soit l'isenthalpe ; Q4 (asymptote à basse pression) impose C1 = isotherme ; Q5 (sens de variation justifié) impose C2 = isobare ; Q6 et Q12 imposent C3 = dôme. |
| Q11 | Méthode complète ($x = (h_E-h_A)/(h_E-h_{liq})$) ; évaluation par les seules différences d'enthalpie, robustes : $h_E - h_A \approx 15$ kJ/kg (écart isotherme 300 K entre 1 et 100 bar, effet Joule–Thomson $\mu \approx 0{,}15$ K/bar) et $h_E - h_{liq} \approx 430$ kJ/kg (chaleur latente $\approx 200$ kJ/kg à 1 bar + $c_p\Delta T \approx 230$ kJ/kg de 77 à 300 K), d'où $x \approx 3{,}5\times10^{-2}$. Comparaison gaz parfait exacte : $h_A = h_E$ (loi de Joule) donc $x = 0$. | La valeur absolue de $x$ dépend de la lecture du diagramme ; l'ordre de grandeur ($x \approx 0{,}03$–$0{,}05$) et surtout la conclusion qualitative ($x=0$ en gaz parfait) sont indépendants de l'origine des enthalpies. Valeur signalée comme approchée dans les deux corrigés. |
| Q12 | Méthode complète (B = intersection isobare 100 bar × isenthalpe passant par C, $h_B = h_C$) ; lecture approchée $T_B \approx 110$ K ($\approx -160$ °C) ; état déduit rigoureusement : $p_B = 100$ bar $> p_c(\mathrm{N_2}) \approx 34$ bar, donc fluide **monophasé dense** (liquide comprimé), pas de coexistence. | La position exacte de B dépend de la lecture du diagramme ; la température approchée est cohérente avec la plage des isothermes lisibles (−200 à +60 °C) et l'état monophasé est une conséquence exacte de $p_B > p_c$. |

## Contrôles numériques effectués

- **Q1** : $r_{\max} = (4/3)^{3{,}5} = e^{3{,}5\ln(4/3)} \approx 2{,}74$ ; $N \ge \ln 100/\ln 2{,}74 = 4{,}605/1{,}007 \approx 4{,}57$ → $N = 5$, $r = 100^{1/5} \approx 2{,}512$. Vérifications : $N=4$ → $r = 3{,}162$, $T_2 = 300\times3{,}162^{2/7} \approx 417$ K > 400 K (refusé) ; $N=5$ → $T_2 = 300\times2{,}512^{2/7} \approx 390$ K ≤ 400 K (retenu). $c_p = 7R/(2M) = 1038{,}75$ J·kg⁻¹·K⁻¹.
- **Q3** : $(D_{eau}/D)_{\min} = 1038{,}75\times90{,}3/(4190\times70) = 93{,}85/293{,}3 \approx 0{,}320$.
- **Q10** : substitution revérifiée — les termes en $h_{vap}$ se simplifient bien, $h_A - x h_{liq} = (1-x)h_E$, d'où $x = (h_E-h_A)/(h_E-h_{liq})$.
- **Q13** : $r^{(\gamma-1)/\gamma} = 100^{2/35} \approx 1{,}301$ ; travail par étage $c_p T_E(r^{(\gamma-1)/\gamma}-1) \approx 93{,}8$ kJ/kg ; $D = D_m/x \approx 0{,}030/0{,}035 \approx 0{,}86$ kg/s ; $P = 5 \times 0{,}86 \times 469 \times 10^3 \approx 4{,}0\times10^5$ W. Production : $108$ kg/h → $108/810 \approx 0{,}133$ m³/h ≈ 133 L/h ; puissance spécifique $\approx 3{,}0$ kW/(L/h) ≈ 4 ch/(L/h), à comparer à 3 ch ≈ 2,2 kW pour 1 L/h (1900) : même ordre de grandeur.
- **Q15** : $h_0 = 3600/(1000\times1{,}40\times0{,}60) = 4{,}286$ m ; $R' = 15{,}286$ m ; $\omega = 1{,}2/26{,}286 = 4{,}566\times10^{-2}$ rad/s.
- **Q17–Q19** : $R'^2 - R^2 = (R'-R)(R'+R) = 4{,}286\times26{,}286 = 112{,}65$ m² ; $\Gamma = 29400 \times 1{,}40 \times 112{,}65/2 \approx 2{,}32\times10^6$ N·m. Le bras de levier est bien $r\cos\alpha$ (force normale à la pale), avec $\cos\alpha \approx 1$ puisque $\alpha$ est faible — explicité dans les deux corrigés.
- **Q18** : somme télescopée $\sum \Delta p_i = p_1 - p_2 = \rho g H$ : moment total inchangé.
- **Q21–Q22** : cohérence exacte du modèle : $\mathcal M\omega = \rho g H d \frac{R'^2-R^2}{2} \times \frac{2v}{R+R'} = \rho g H d h_0 v = D_m g H$ ; numériquement $2{,}32\times10^6 \times 4{,}566\times10^{-2} \approx 1{,}06\times10^5$ W et $D_m g H = 3600\times9{,}80\times3{,}0 = 1{,}058\times10^5$ W (écart d'arrondi seulement).
- **Q20** : $\Gamma/\Gamma_{auto} \approx 2{,}3\times10^6/300 \approx 7{,}7\times10^3$, arrondi à l'ordre $10^4$.

## Erreurs trouvées et corrections

- Aucune erreur majeure de physique identifiée dans les réponses déductibles du texte.
- **Q17** : lors de la rédaction, le bras de levier du moment a d'abord été pris égal à $r$ ; corrigé en $r\cos\alpha$ (force de pression normale à la pale inclinée de $\alpha$), avec $\cos\alpha \approx 1$ car $\alpha$ est un « faible angle » — la formule finale et la valeur numérique sont inchangées à l'ordre de grandeur près.
- **Q11** : rédaction explicite que seules les différences d'enthalpie sont utilisées (l'origine du diagramme étant arbitraire et non lisible), avec $x$ donné comme valeur approchée et la comparaison gaz parfait ($x = 0$) comme résultat exact ; la limite est signalée dans la présentation et le bilan des deux corrigés.
- **Q13** : la puissance est exprimée par litre/heure produit (et non globalement seulement) pour rendre la comparaison à la citation de 1900 directe (≈ 3,0 kW vs 2,2 kW par L/h).
- Aucune valeur chiffrée inventée là où la figure 5 est illisible : méthodes données, réponses déductibles de l'énoncé et des données physiques de N₂, limites listées ci-dessus.

## Conformité formelle

- En-têtes conformes (`# Mines-Ponts PSI — Physique 2 2015 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; sections `## Présentation du sujet` et `## Bilan` dans le brut et le guide ; `### Q<n>` + `#### Solution` pour chacune des 23 questions ; `> [!INDICATION]` avant chaque solution du guide ; rappels de cours dans le guide ; taille du guide ≈ 1,28 fois celle du brut (≥ 1,2 requis).
- LaTeX : pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ ; pas de matrice (hors pmatrix, non utilisé ici) ; `$$` par paires, une seule relation par bloc ; aucun caractère de contrôle.
- Trois fichiers écrits dans `data/generated/corriges/_lot/mines-ponts_psi_physique-2_2015/` (brut, guide, revue) ; pas de `meta.json` produit, conformément à la consigne.

erreurs_majeures: 0  
erreurs_mineures: 2  
questions_non_traitees_source: 0
