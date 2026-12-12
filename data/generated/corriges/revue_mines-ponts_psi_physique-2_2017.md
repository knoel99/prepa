# Revue — Mines-Ponts PSI — Physique 2 2017

Rédaction originale à partir de l'extrait de l'énoncé (`data/sources/annales/mines-ponts_psi_physique-2_2017/sujet.txt`). Aucune copie antérieure ni aucun rapport de jury ne sont fournis. Les deux corrigés comportent les questions Q1 à Q32, dans la numérotation du sujet.

## Limites de la source

- **Figures 1 à 8 illisibles** (extraction texte sans OCR des images) : orbite elliptique (fig. 1), photo Subaru (photo 2), schéma électrique et diagramme vectoriel du moteur (fig. 3), onduleur et comparateurs (fig. 4), chronogrammes VT/VC (fig. 5), forme de vch à six angles (fig. 6), signal de base mi (fig. 7), découpage et surmodulation (fig. 8). Pour chaque question appuyée sur une figure, la méthode est donnée, les conventions sont explicitées dans le corrigé et la réponse déductible du texte est indiquée ; aucun schéma n'est inventé (les diagrammes sont décrits en texte ou en bloc `text`).
- **Q1** : la constante imprimée « 2πac = 33·10¹¹ » est illisible ; elle n'est pas nécessaire (le calcul direct avec G, M⊙, a donne T_c ≈ 2×10⁸ s ≈ 6 ans, cohérent avec la période réelle de 67P ≈ 6,45 ans). « 1 an ≃ 31·10⁸ s » est lu comme 31×10⁶ s ≈ 3,1×10⁷ s.
- **Q13** : l'équation différentielle imprimée est partiellement illisible dans l'extraction ; on a dérivé par le bilan d'impulsion décrit dans l'énoncé la relation standard de Poynting–Robertson $\dot{L} = -\sigma L_{\odot}L/(4\pi m r^{2}c^{2})$, cohérente avec la forme imprimée (facteurs L⊙, c, m, r, L).
- **Q15** : la distance de Mars imprimée « 5 millions de km » est incohérente (Mars ≈ 2,3×10⁸ km, et Q12 emploie r = 5×10⁸ km « entre Mars et Jupiter ») ; on a retenu r ≈ 2,25×10¹¹ m (1,5 ua), valeur cohérente avec l'indice numérique imprimé (facteur ≈ 7×10⁻¹⁸ m/s) et avec « orbite de Mars », ce qui donne R ≈ 1 m. L'indice « 45π… = 7×10⁻³ » est illisible et n'a pas été utilisé tel quel.
- **Q22** : l'indice « √13 ≃ 12 » est illisible (probablement √13 ≈ 3,6) ; le calcul direct (V = √(E²+(LωI_N)²) ≈ 64 V, ϕ ≈ 28°) ne l'utilise pas.
- **Q25** : le libellé « valeur efficace V_ch,eff de vch » est interprété comme la valeur efficace du **fondamental** de vch, seule lecture cohérente avec la phrase suivante « V_ch,eff/f = cte » (réglage du flux dans la machine). Le corrigé donne aussi la valeur efficace totale (= E, car |vch| = E en permanence) pour couvrir l'autre lecture.
- **Q23–Q24** : le signe du rapport cyclique dépend du branchement des comparateurs (V13 = +Vcc quand VT > VC adopté) ; la valeur moyenne de vch est alors −2Vcc·VC/VT,m. La forme générale α = (1/2)(1 ∓ VC/VT,m) est indépendante de ce choix de signe.
- **Q27–Q28** : la combinaison exacte des signaux de base mi est lue sur la fig. 6 (illisible) ; on a retenu la combinaison standard en signes alternés vch = E[1 + m1 − m2 + m3 − m4 + m5 − m6], cohérente avec le développement de Fourier de Q25 (créneau ±E à six commutations par demi-période) ; la condition d'élimination de l'harmonique 5 (b5 = 0) en découle.

## Vérifications de signes et de conventions

- **Q1–Q6** : énergie potentielle gravitationnelle négative, $E_{m} = -GM_{\odot}m/(2a)$ ; viriel $E_{c}(r_{0}) = -E_{p}(r_{0})/2$ vérifié ; $e^{2} = 1 + 2E_{m}C^{2}/(G^{2}m^{3}M_{\odot}^{2}) \in [0,1[$ pour une ellipse. Période de Churry : a = 3,50 ua, T_c ≈ 2×10⁸ s ≈ 6 ans (cohérent avec la valeur réelle ~6,45 ans).
- **Q8–Q11** : pression positive (compression), $\nu \propto R$ ; $R_c$ positif, de l'ordre du micromètre fractionnaire (0,2 µm), cohérent avec la physique des poussières cométaires. La queue pointe à l'opposé du Soleil.
- **Q13–Q15** : $\dot{L} < 0$ (freinage) ; $t_{\odot} \propto R r^{2}$ ; R ≈ 1 m depuis Mars en 4,5 Ga, ordre de grandeur vraisemblable.
- **Q16–Q22** : convention récepteur $\underline{V} = \underline{E} + (R+jL\omega)\underline{I}$ ; essai 2 à ψ = 0 : $L\omega I = \sqrt{V^{2}-(E+RI)^{2}} \approx 36$ V, L ≈ 3×10⁻⁴ H ; A = E/Ω ≈ 0,36 Wb ; C = AI cos ψ, maximal à ψ = 0 ; point nominal C ≈ 56 N·m, V ≈ 64 V, ϕ ≈ 28° (un chiffre significatif : 6×10¹ N·m, 6×10¹ V, 3×10¹°).
- **Q23–Q32** : t1 ∈ [0, T/4] pour VC ∈ [VT,m, −VT,m] ; α ∈ [0,1] ; symétrie de demi-onde ⇒ rangs pairs nuls ; b_n = (4E/(nπ))[1+Σ(−1)ⁱcos(nαᵢ)] vérifié par le calcul direct de l'intégrale de Fourier ; surmodulation : le fondamental du produit vaut η fois celui de vch* (convolution par A0 = η).

## Cohérence brut / guidé

- Mêmes 32 questions, même numérotation (Q1–Q32), mêmes résultats encadrés dans les deux fichiers ; le guidé ajoute les indications graduées (sans jamais donner le résultat), les rappels de cours par partie et les pièges/méthodes.
- Taille : brut ≈ 24,4 ko, guidé ≈ 35,5 ko, soit un rapport ≈ 1,45 (≥ 1,2 demandé).
- En-têtes conformes (titre, avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; `> [!INDICATION]` avant chaque `#### Solution` dans le guidé ; LaTeX limité à KaTeX (pas de `\begin{align}`, `\newcommand`, tikz ; `$$` par paires ; une relation par ligne de bloc).

## Compteurs

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0

Aucune question numérotée n'est omise ; les questions appuyées sur des figures illisibles (Q7, Q13, Q15, Q17, Q19, Q22–Q28, Q32) ont été traitées par la méthode avec les conventions explicitées ci-dessus.
