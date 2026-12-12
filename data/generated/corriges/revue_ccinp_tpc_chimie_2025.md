# Revue — CCINP TPC Chimie 2025

Relecture du corrigé rédigé par IA (brut et guidé) pour l'épreuve CCINP TPC Chimie 2025 (session 2025, code TPC3C, durée 4 h, calculatrices autorisées ; sujet lu en entier dans `data/sources/annales/ccinp_tpc_chimie_2025/sujet.txt`, ~900 lignes, ~42 Ko).

## Lisibilité de la source

- **En-tête et consignes lisibles** : « SESSION 2025 », code « TPC3C », « ÉPREUVE SPÉCIFIQUE - FILIÈRE TPC », « CHIMIE — Durée : 4 heures », N.B. sur la clarté, consignes de rédaction, « deux problèmes indépendants », « données en fin de sujet », pied « IMPRIMERIE NATIONALE – 25 1071 ».
- **Énoncé des deux problèmes et des 51 questions (Q1 à Q51) lisible en entier**, avec les données : constantes physiques (R, NA), Z(As), masses molaires, rayons ioniques de Ca²⁺/O²⁻, enthalpies et entropies molaires standard, capacités thermiques molaires, E°(Ag⁺/Ag), RT·ln(10)/F = 0,06 V, pKs(Ca(OH)₂) = 5,3 et pKs(AgCl) = 9,7, Ke, tables IR (nombres d'onde) et RMN ¹H (δ, ³J cis/trans/vicinal), FDS des réactifs, glossaire (DMF, DMSO, TBAF, (COCl)₂, NaHMDS, HMPA).
- **Figures en images sans texte extrait** : figure 1 (diagramme E–pH du zinc), figure 2 (schéma d'installation de chaulage), figure 3 (adsorption), figure 4 (isothermes de Langmuir), figure 5 (osmose), figure 6 (pile à électrodialyse inverse), figure 7 (structure du (−)-spirangien A), figure 8 (malate de diméthyle / acide malique), schéma 1 (séquence réactionnelle A→G), tableau 1 (énergies d'orbitales frontalières — lisible), figure 9 (composé G avec Ha–Hd), figure 10 (TMEDA), figure 11 (cycle catalytique au fer), composés H et K.
- **Conséquence méthodologique** : pour les questions appuyées sur ces figures, la méthode est donnée et la réponse déductible du texte ; rien n'est inventé (voir « Questions traitées par la figure »).

## Couverture

- Les **51 questions** (Q1–Q26, problème 1 ; Q27–Q51, problème 2) sont traitées **dans l'ordre du sujet** dans le brut et dans le guidé, chacune en `### Q<n>` suivie de `#### Solution`. Chaque question du guidé comporte **au moins une indication** `> [!INDICATION]` avant sa solution (1 à 2 par question, 3 pour Q7, Q25, Q42, Q51), plus des blocs `> [!METHODE]` / `> [!PIEGE]` ponctuels et des rappels de cours par partie. Aucun bloc d'indication dans le brut. Sections « Présentation du sujet » et « Bilan » présentes dans les deux fichiers. Titres de problèmes/parties repris.

## Questions traitées par la figure (limites, rien d'inventé)

- **Q18** : la figure 4 n'est pas lisible (seuls les axes sont extraits : 1/qₑ en 10⁻², 1/Cₑ en L·mg⁻¹) → critère donné (droite la plus basse = qₑ le plus grand = cation le plus adsorbé ; pente b′ = 1/(qₘK) la plus faible = affinité K la plus grande) ; l'identification exacte du cation (Cu, Cd ou Zn) se lit sur le graphique.
- **Q28** : le nombre n de centres stéréogènes du (−)-spirangien A se lit sur la figure 7 (image) ; la réponse donnée est la méthode (compter les carbones à 4 substituants différents) et la formule 2ⁿ, sans valeur de n inventée.
- **Q29** : les groupes fonctionnels présents déduits de la topologie extraite de la figure 7 (ester, alcool, éther/spiroacétal) ; les « encadrés » exacts sont ceux de la figure.
- **Q30** : descripteur (S) donné pour l'énantiomère naturel (acide L-malique) représenté figure 8 ; les règles CIP (1 = OH, 2 = CO₂Me, 3 = CH₂CO₂Me, 4 = H) sont détaillées pour vérification sur la figure.
- **Q41** : l'extraction indique « le composé E aboutit à un composé F′ » ; chimiquement, c'est l'aldéhyde F (obtenu à partir de E par oxydation de Swern de l'alcool primaire) que H₂O₂ oxyde en acide carboxylique F′ (bande large ν(O–H) ≈ 3 000 cm⁻¹). La solution traite F → F′ en le précisant.
- **Q42** : les notations Ha–Hd de la figure 9 sont déductibles du tableau RMN et des constantes de couplage (Ha/Hb vinyliques, Hc = CH–OMe, Hd = CH₂) ; attributions et stéréochimie (Z) via J = 8,0 Hz = cis.
- **Q10–Q13** : le diagramme E–pH est une image, mais les espèces, la cote −0,85 V et les formes a + b·pH (a = −0,43 V), c + d·pH (c = +0,40 V) sont dans le texte : domaines, E° = −0,76 V, pentes b = −0,06 V et d = −0,12 V entièrement reconstruits, avec contrôles de cohérence (a ↔ pKs(Zn(OH)₂) ≈ 17 ; c ↔ E°(Zn(OH)₄²⁻/Zn) ≈ −1,2 V).

## Données douteuses relevées (utilisées telles qu'imprimées)

- **Cp°(H₂O(l)) = 33,6 J·K⁻¹·mol⁻¹** imprimée dans le tableau des capacités thermiques (valeur usuelle de l'eau liquide ≈ 75 J·K⁻¹·mol⁻¹ ; 33,6 correspond plutôt à la vapeur). Q8 est calculée avec la valeur imprimée : T_f ≈ 395 K. Avec 75,3, on trouverait T_f ≈ 344 K ; la méthode (ΔH = 0, bilan sur Ca(OH)₂ formé + eau restante) est inchangée.
- Q22 : la relation imprimée (tronquée dans l'extraction) est restituée par le calcul : π = 2RT·C avec C = [Cl⁻] en mol·m⁻³ (van't Hoff, i = 2 pour NaCl) — cohérente avec la limite des 29 bars de Q23.

## Vérifications de fond effectuées

- Q3 : a = 2(100+140) pm = 480 pm ; d = 4M/(N_A a³) = 3,37 ≈ 3,4 ✓.
- Q5 : ΔrH° = −635 − 393 + 1208 = +180 kJ/mol (endothermique) ✓. Q6 : v = 3 + 2 − 3 − 1 = 1 ✓.
- Q7 : ΔrS° = 160,4 J·K⁻¹·mol⁻¹ ; ΔrG°(1173 K) = −8,1 kJ/mol ; K° = 2,3 → pCO₂,eq ≈ 2,3 bar > 1 bar ✓ (T de décomposition à 1 bar ≈ 1122 K).
- Q8 : n(CaO) = 1782 mol ; ΔrH° = −986 + 635 + 285 = −66 kJ/mol ; ΔT = 96,7 K → T_f ≈ 395 K ✓ (avec Cp° imprimée).
- Q9 : s = (10⁻⁵·³/4)^{1/3} = 1,08×10⁻² mol/L = 0,80 g/L ; [OH⁻] = 2,16×10⁻² mol/L → pH ≈ 12,3 ✓.
- Q11–Q12 : E° = −0,85 + 0,03×3 = −0,76 V ✓ ; b = −0,06 V/pH (2 H⁺, 2 e⁻), d = −0,12 V/pH (4 OH⁻, 2 e⁻) ✓.
- Q14–Q15 : bilan CSTR : α = kτ/(1+kτ), τ = V/D_V ; α = 0,99 → kτ = 99 → V = 2,475 h × 5,0 m³/h = 12,4 m³ ≈ 12 m³ ✓.
- Q16–Q17 : qₑ = KCₑ/(1+KCₑ), K = k_a/k_d ; 1/qₑ = 1 + (1/K)(1/Cₑ) → a′ = 1, b′ = 1/K ✓.
- Q21–Q23 : π = −(RT/V*)ln x ≈ 2RT[Cl⁻] ; π(34 g/L NaCl, 293 K) = 2×8,31×293×582 = 2,83 MPa = 28,3 bars ≈ 29 bars ✓.
- Q24 : E°(AgCl/Ag) = 0,80 + 0,06×(−9,7) = 0,218 ≈ 0,22 V ✓.
- Q42 : attributions RMN cohérentes (6,77 dd 8,0/6,0 = Hb ; 6,37 d 8,0 = Ha ; 4,16 td 7,0/6,0 = Hc ; 2,42 d 7,0 = Hd) ; J = 8,0 Hz = cis → (Z) ✓.
- Q35–Q37 : écarts HO–BV lus dans le tableau 1 : 4,82 eV (BH₄⁻/éthanal), 5,1 eV (BH₄⁻/ester), 6,5 eV (AlH₄⁻/ester) → contrôle de charge pour LiAlH₄ ✓.

## Forme

- En-têtes conformes (`# CCINP TPC — Chimie 2025 · Corrigé` / `· Corrigé guidé`), avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux fichiers ; pas de meta.json produit (hors périmètre demandé).
- Sections `## Présentation du sujet` et `## Bilan` dans le brut et le guidé ; questions en `### Q1`…`### Q51` suivies de `#### Solution` dans les deux fichiers ; indications `> [!INDICATION]` exclusivement dans le guidé, avant chaque solution.
- LaTeX : pas de `\begin{align}` nu, pas de `\newcommand`, pas de TikZ ; pas de matrice (pmatrix non nécessaire ici) ; blocs `$$…$$` appariés, **une seule relation par ligne de bloc** (les affectations multiples ont été éclatées en blocs séparés, p. ex. Q10, Q14, Q16, Q17) ; texte des figures en blocs ` ```text ` ; aucun caractère de contrôle (une tabulation parasite introduite lors de la rédaction de Q37 a été détectée et supprimée) ; aucun bloc `[!JURY]` (aucun rapport de jury de la session utilisé, aucune citation inventée).

## Tailles

- Brut ≈ 33,8 Ko (508 lignes), guidé ≈ 46,5 Ko (699 lignes), soit un rapport d'environ **1,38** (exigence : au moins 1,2).

## Compteurs

- Erreurs majeures : 0 ; erreurs mineures : 0 ; questions non traitées : 0 (51/51 dans le brut et le guidé). Les questions appuyées sur des figures en images non OCRisées (Q10, Q18, Q28–Q30, Q42) sont traitées par la méthode avec la réponse déductible du texte, et les limites documentées ci-dessus ; aucune valeur numérique ou structure inventée.
