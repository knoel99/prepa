# CCINP MP — Physique-chimie 2022 · Revue du corrigé

*Relecture du corrigé rédigé par IA (brut et guidé), non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre

Relecture des deux corrigés de l'épreuve CCINP MP Physique-Chimie 2022 (MP2PC, 4 h, calculatrices autorisées) : `corrige-brut_ccinp_mp_physique-chimie_2022.md` et `corrige-guide_ccinp_mp_physique-chimie_2022.md`. Le sujet comporte neuf parties indépendantes et 21 questions (Q1 à Q21, avec sous-questions) ; les deux corrigés couvrent **l'intégralité des questions, dans la numérotation du sujet**, sans aucune question sautée.

## Limites de la source (extraction texte sans OCR)

Les figures du sujet sont des images sans texte ; seules les figures 1 ( balançoire, r = 2 m) et 2 (vol zéro-g, données chiffrées) sont lisibles indirectement via le texte. Ont été traitées **par la méthode et les ordres de grandeur déductibles du texte uniquement** :

- **Q6** (figure 3, orbite) : la géométrie (tangente en B, triangle rectangle en B) est entièrement décrite par le texte ; le rapport θ/T = arccos(R_T/a)/π ≈ 0,099 est calculé sans la figure.
- **Q8** (figures 4 et 5, relevés de positions datés) : les figures sont des images. Seuls sont lisibles dans le texte les horaires 8 h 30–8 h 50 de la figure 4. La confirmation des deux propositions de Leonov repose sur les ordres de grandeur déductibles : fenêtre de 20 min ≪ T ≈ 1,51 h (sortie dans la première orbite) et écart fig. 5 − fig. 4 ≈ 15 T (quinzaine de tours). **Les heures exactes de lancement et l'écart exact entre figures 4 et 5 ne sont pas lisibles en texte** : aucune valeur chiffrée précise n'a été inventée pour ces horaires.
- **Q9** (figure 6, trajectoires) : l'argument (loi des aires, même moment cinétique h car impulsion radiale, ellipse de paramètre p = a recoupant le cercle) est entièrement déductible du texte ; la figure ne fait que l'illustrer.
- **Q11g** : la « fréquence indiquée sur la figure 5 » n'est pas lisible en texte. La réponse donne le critère (porteuse > 9 MHz, fréquence usuelle en VHF) et les longueurs d'onde réfléchies (λ > 33 m le jour, λ > 236 m la nuit) ; la valeur exacte de la porteuse indiquée sur la figure est à confirmer sur le sujet original.
- **Q12** (figure 7, réseau d'antennes) : la géométrie (pas d, angle θ avec l'axe) est décrite par le texte ; le calcul du facteur 16 et l'unicité du lobe à θ = π/2 pour d = λ/2 ne dépendent pas de la figure.

## Données imprimées de façon ambiguë (OCR) et interprétation retenue

- **Partie VII, conductivité du sol** : le texte extrait affiche « λ = 1,5·10³ W·m⁻¹·K⁻¹ », valeur physiquement absurde pour un sol (et l'unité de c voisine, « J·kg⁻¹·m⁻¹ », montre un artefact OCR). Interprétation retenue : λ = 1,5 W·m⁻¹·K⁻¹ (lecture « 1,5·10⁻³ kW·m⁻¹·K⁻¹ »), valeur usuelle d'un sol. Conséquence : δ_annuel ≈ 3,2 m et pergélisol en dessous d'environ 3 m. **Si l'on lisait 1,5×10³ W·m⁻¹·K⁻¹ à la lettre, δ serait 100 fois plus grand (≈ 102 m) et le seuil ≈ 94 m** ; le raisonnement (formules) reste identique.
- **Partie VIII, question e** : le texte extrait affiche « ∆vapH° = Lvap = 40,8 J·mol⁻¹·K⁻¹ », unité manifestement erronée pour une enthalpie de vaporisation. Interprétation retenue : L_vap = 40,8 kJ·mol⁻¹ (valeur usuelle de l'eau). La C_p′ = 75 J·mol⁻¹·K⁻¹ de l'eau liquide est cohérente.
- **Q19, masses isotopiques** : le texte extrait fait apparaître trois fois « ⁶⁰₂₈Ni » avec des abondances 68,08 %, 26,22 %, 1,14 %, 3,63 % et « complétés par ⁶⁴₂₈Ni ». Lecture retenue (cohérente avec la somme à 100 % et les cinq isotopes stables du nickel) : ⁵⁸Ni, ⁶⁰Ni, ⁶¹Ni, ⁶²Ni, ⁶⁴Ni (0,93 %). Masse atomique calculée : ≈ 58,76 g·mol⁻¹.
- **Partie V, données** : « µ₀ = 4π·10⁻⁷ H·m⁻¹ » est libellé « susceptibilité du vide » dans l'extraction ; c'est la **perméabilité du vide** (µ₀), comme l'exige la relation c² = 1/(µ₀ε₀) utilisée en Q11.
- **Partie VIII, tableau** : ∆fH°(CH₄ g) = −74,4, CO = −111, CO₂ = −393,5, H₂O(liq) = −285,8 kJ·mol⁻¹ — valeurs usuelles, utilisées telles quelles.

## Vérifications de calculs reprises en relecture

- Q2 : ω = √(3g₀/r) = √(3×9,81/2) ≈ 3,84 rad·s⁻¹. OK.
- Q3b : 2×(685/3,6)×sin 50°/9,81 ≈ 29,7 s ≈ 30 s. OK.
- Q4 : a = 6691 km ; v = √(g₀R_T²/a) ≈ 7,71 km·s⁻¹ ≈ 2,78×10⁴ km·h⁻¹ ; T = 2πa/v ≈ 5,45×10³ s ≈ 1,51 h. OK.
- Q5a : ΔE ≈ 3,27×10¹⁰ J pour m = 1000 kg (terme de rotation terrestre ≈ −2,6×10⁷ J, retiré). OK.
- Q6 : arccos(6370/6691) = 0,311 rad ; θ/T ≈ 0,099. OK.
- Q7 : D_min ≈ 392 kg·s⁻¹ ; v₁ = 3000 ln 4 − 9,81×200 ≈ 2197 m·s⁻¹ ; h ≈ 126,5 km (formule de l'énoncé retrouvée par intégration) ; t₂ ≈ 424 s ; H = h + v₁²/(2g₀) ≈ 373 km. Cohérence avec l'orbite (167–475 km). OK. **Convention de signe** : l'équation (1) de l'énoncé est écrite avec v compté positivement vers le bas ; le corrigé réoriente l'axe vers le haut (v₁ positif), ce qui redonne exactement la formule de h annoncée — signalé dans la solution.
- Q11 : γ = −ine²/(m_eω) ; k²c² = ω² − ω_c² ; f_c = 9,0 MHz (jour), 1,3 MHz (nuit), 284 MHz (rentrée n_p = 10¹⁵ m⁻³) ; v_g = c√(1−(λ/λ_c)²) ; aigus avant les graves. OK.
- Q12 : I₄/I₁ = 16 à θ = π/2 pour d = λ/2 ; seul lobe à θ = π/2. OK.
- Q13 : R_diff ≈ 1,06×10⁻³ K/W, R_cr ≈ 7,41×10⁻² K/W (série) ; P_m ≈ 634 W à −10 °C (nu) ; R_eq ≈ 0,373 K/W (scaphandre 90 % en parallèle avec 10 % nu) ; P_m′ ≈ 134 W < 150 W. OK.
- Q16 : δ = √(2λ/(µcω)) ≈ 3,2 m (annuel) ; seuil pergélisol z ≥ δ ln(40/16) ≈ 3,0 m. OK (avec l'interprétation λ = 1,5 W·m⁻¹·K⁻¹, voir ci-dessus).
- Q17 : ∆rH°₁ = −890,7 kJ·mol⁻¹, ∆rH°₂ = −608,2 kJ·mol⁻¹ ; n ≈ 1,18×10⁷ mol ; E_max ≈ 1,05×10¹³ J ; V_air ≈ 2,7×10⁶ m³ ; T_f ≈ 3,8×10³ K (avec N₂ de l'air) ≫ 300 °C. OK.
- Q18 : P_équilibre ≈ 1,42×10⁹ Pa ≈ 1,4 GPa. OK.
- Q19 : M ≈ 58,76 g·mol⁻¹. OK.
- Q20 : a ≈ 353 pm, R ≈ 125 pm, r_oct ≈ 52 pm ; substitution (Fe 124 pm). OK.
- Q21 : α = −1,58×10⁵ J·mol⁻¹, β = +407 J·mol⁻¹·K⁻¹, T_i ≈ 388 K ; K(323 K) ≈ 2,0×10⁴, K(433 K) ≈ 6,3×10⁻³ ; Q ≈ 2,7×10⁹ J/tonne de Ni ; x ≈ 0,94 (316 K, 1 bar) ; P_sat(433 K) ≈ 22 bar > 20 bar → gaz ; x ≈ 0,66 (433 K, 20 bar), conforme à l'énoncé. OK.

## Erreurs trouvées et corrections apportées pendant la relecture

- **Q7 (convention de signe)** : l'équation (1) de l'énoncé, prise à la lettre, fait décroître v pendant la montée (v négatif). Correction : réorientation explicite de l'axe vertical ascendant dans la solution, avec vérification que la formule de h de l'énoncé est bien retrouvée. Gravité : mineure (présentation).
- **Q17e (système du bilan adiabatique)** : le bilan est fait sur le mélange stœchiométrique dans l'air (8 mol de N₂ par mol de CH₄, 11 mol de gaz chauffées), en cohérence avec la question d) ; la variante sans azote (T_f ≈ 1,3×10⁴ K) est indiquée entre parenthèses. Gravité : mineure (ordre de grandeur inchangé, conclusion robuste).
- **Q21 (sens de l'écriture de la réaction)** : l'extraction met « Ni(CO)₄(g) » et « Ni(s) + 4 CO(g) » sur deux lignes ; le sens retenu est la carbonylation Ni(s) + 4 CO(g) → Ni(CO)₄(g), cohérent avec « réaction très avancée dans le sens de l'écriture » à 316 K (K ≈ 7×10⁴, x ≈ 0,94) et avec le refroidissement du four en c). Gravité : mineure (les deux sens décrivent le même équilibre ; signes de α et β discutés dans ce sens).
- **Q9 (formulation)** : l'argument de la loi des aires est formulé à l'ordre 1 en v₀ (retour du capuchon après environ une révolution) ; aucune valeur chiffrée inventée. Gravité : nulle.
- **Partie VII (λ)** et **Partie VIII (L_vap)**, **Q19 (isotopes)** : interprétations documentées ci-dessus. Gravité : moyenne (données d'entrée), formules restant valables quelle que soit la valeur retenue.

## Conformité formelle vérifiée

- En-têtes exacts (`# CCINP MP — Physique-chimie 2022 · Corrigé` / `· Corrigé guidé`), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux fichiers.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ; questions en `### Q<n>` suivies de `#### Solution` ; parties en `## Partie … — …`.
- Guidé : au moins une `> [!INDICATION]` avant chaque `#### Solution` (indications graduées, sans le résultat), rappels de cours en tête de partie et blocs « Compléments de cours », blocs `> [!METHODE]` / `> [!PIEGE]` non systématiques ; taille du guidé ≈ 1,5× celle du brut (≥ 1,2× requis).
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; pas de matrice (donc pas de pmatrix nécessaire) ; blocs `$$…$$` par paires, **une seule relation par bloc** (pas de relations séparées par des virgules ou `\quad` sur une même ligne) ; résultats finaux en `$$\boxed{…}$$`.
- Aucun caractère de contrôle dans les trois fichiers (espacement en espaces uniquement).
- Trois fichiers exactement dans `data/generated/corriges/_lot/ccinp_mp_physique-chimie_2022/` : `corrige-brut_…md`, `corrige-guide_…md`, `revue_…md` ; aucun `meta.json` produit (hors périmètre demandé).

## Points restant à confirmer sur le sujet original (images)

- Heures exactes des relevés des figures 4 et 5 (Q8) et fréquence de la porteuse indiquée sur la figure 5 (Q11g).
- Éventuelles valeurs chiffrées portées sur les figures 3, 6, 7, 8 (géométries déjà décrites par le texte).
