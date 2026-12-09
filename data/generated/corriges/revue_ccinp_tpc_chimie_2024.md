# Revue — CCINP TPC Chimie 2024 (ccinp_tpc_chimie_2024)

Relecture des deux corrigés (`corrige-brut_ccinp_tpc_chimie_2024.md`, `corrige-guide_ccinp_tpc_chimie_2024.md`) rédigés à partir de `data/sources/annales/ccinp_tpc_chimie_2024/sujet.txt`, à lire en entier (2 problèmes, 53 questions, données en fin de chaque problème).

## Fichiers produits

- `corrige-brut_ccinp_tpc_chimie_2024.md` (38,6 ko) — en-tête `# CCINP TPC — Chimie 2024 · Corrigé`, avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`, sections `## Présentation du sujet` et `## Bilan`, questions `### Q1` à `### Q53` numérotées exactement comme le sujet, chacune suivie de `#### Solution`.
- `corrige-guide_ccinp_tpc_chimie_2024.md` (52,7 ko, soit ≈ 1,36 × le brut, conforme au ≥ 1,2× requis) — en-tête `· Corrigé guidé`, mêmes sections, `> [!INDICATION]` avant chaque `#### Solution` (1 à 2 indications graduées par question), rappels de cours en tête de partie, blocs `[!METHODE]`/`[!PIEGE]` lorsque utiles.
- `revue_ccinp_tpc_chimie_2024.md` (le présent fichier). Aucun `meta.json` produit, comme demandé.

## Conformité formelle vérifiée

- En-têtes, ligne d'avertissement en italique et ligne de signature conformes à la forme imposée.
- Pas de `\begin{align}`, de `\newcommand`, de TikZ ; pas de matrice (pmatrix non nécessaire ici) ; `$$` ouvertes/fermées par paires ; une seule relation par ligne de bloc `$$…$$` (pas de relations enchaînées par virgule ou `\quad` sur une même ligne) ; aucun caractère de contrôle ; UTF-8, français soigné, sans emoji.
- Zéro bloc `[!INDICATION]`-style dans le brut ; indications présentes dans le guidé uniquement.
- Toutes les questions du sujet sont traitées, dans l'ordre : Q1–Q28 (problème 1), Q29–Q53 (problème 2).

## Limites de la source (extraction texte sans OCR des figures)

Le sujet a été extrait en texte brut ; les figures suivantes sont des images non OCRisées : figure 1 (géométrie d'approche de H₂), figures 2 et 3 (courbes), figures 5–13 (schémas de molécules, cycle catalytique figure 7, schémas réactionnels figures 8, 9, 11, 12, 13). Conséquences, traitées selon la règle « méthode + réponse déductible, limite signalée, rien d'inventé » :

- **Q5, Q10, Q12, Q23** : la maille CFC et les sites interstitiels sont donnés en coordonnées réduites ; les diagrammes d'OM (Q10, Q12) et le diagramme binaire (Q23) sont décrits en texte (niveaux d'énergie / allure des courbes et domaines L, V, L+V). Méthode complète, pas de dessin inventé.
- **Q18, Q19, Q22** : les tendances des courbes des figures 2 et 3 (y_CH₃OH décroît avec T, augmente avec P ; X_CO₂ décroît avec T, S_CO croît avec T) sont justifiées par Le Chatelier et van't Hoff à partir des signes de ΔrH°(1) et Δν_gaz calculés dans le corrigé ; la cohérence thermodynamique est démontrée, la lecture graphique seule est signalée comme image.
- **Q30** (stéréodescripteurs de C13 et C15) : les traits de stéréochimie (pleins/pointillés) de la figure 5 sont absents du texte extrait ; la méthode CIP est donnée en détail, mais les descripteurs R/S eux-mêmes ne sont **pas** déduits du texte — aucun descripteur n'est inventé.
- **Q36** (structure du groupe R du vinylstannane 2) : la formule `Bu₃Sn–CH=CH–R` est déductible de la figure 8 (texte partiel) ; la chaîne R portant Me, OH et OPMB est lue sur les figures 8–9 telles qu'extraites, avec la limite signalée dans la solution.
- **Q44** : l'attribution RMN est faite selon la numérotation de la figure 11 telle qu'elle apparaît dans le texte extrait (C1 = C=O, C2 = CH₂, C3–C5 aromatiques, C6–Br, C7–C8 = CH₃ géminés), avec justification par les intégrations, les multiplicités (J = 8 Hz ortho) et les tables de δ fournies dans les données.
- **Q42, Q51, Q53** : mécanismes et conditions proposés au niveau permis par le texte (hydroalumination/iodation pour 10 → 11, transestérification intramoléculaire pour la macrolactonisation, hydroboration–oxydation pour 14 → 15) ; la connectivité/stéréochimie exacte des schémas est signalée comme limite.

## Vérifications numériques relues

- Q6 : r_O = (√2−1)×160 pm ≈ 66 pm ; r_T = (√6/2−1)×160 pm ≈ 36 pm. Cohérent.
- Q7 : r_H = 37 pm, donc r_T < r_H < r_O → seuls les sites O sans déformation. Cohérent.
- Q9 : a = 452,5 pm, V = 9,27×10⁻²³ cm³, masse de 8 H = 1,33×10⁻²³ g → C_va ≈ 0,143 g·cm⁻³ ≈ 143 kg·m⁻³. Cohérent.
- Q14 : ΔrH°(1) = −201−242+395 = −48 kJ/mol ; ΔrS°(1) = 238+189−214−393 = −180 J·K⁻¹·mol⁻¹. Cohérent.
- Q15 : ΔrG°(298 K) = +5,64 kJ/mol ; K° = e^(−5640/2476) ≈ 0,10. Cohérent.
- Q16–Q17 : K° = (4/27)(p°/P)²[X(2−X)/(1−X)²]² ; à 298 K, 1 bar, racine X ≈ 0,26 (l'autre racine > 1 est écartée). Cohérent.
- Q25–Q28 : w_H₂O = 18/50 = 0,36 ; E_H₂O = 1 800 et E_CH₃OH = 3 200 kg/h ; R = 1 600/0,94 ≈ 1,70×10³ kg/h, D ≈ 3,30×10³ kg/h (vérifié sur le second bilan) ; X = C−D ≈ 3,70×10³ kg/h ; τ_reflux ≈ 1,12. Cohérent.
- Q47 : λ = hcN_A/D(Br–Br) = 0,1197/192000 ≈ 6,2×10⁻⁷ m ≈ 624 nm (visible rouge). Cohérent.
- Q48 : AEQS sur R• et Br• (facteur 2 sur l'amorçage) → v = k₂√(2k₁/k₋₁)[RH][Br₂]^{1/2}, ordre global 3/2. Cohérent.

## Erreurs trouvées à la relecture et corrections

- Aucune erreur majeure relevée dans les deux corrigés (pas de question sautée, pas de résultat contradictoire avec les données du sujet).
- Points de vigilance corrigés/annotés lors de la rédaction : (i) facteur de pression (p°/P)² dans Q16 (Δν_gaz = −2) — explicité ; (ii) unités J/mol pour DrH dans le code Python (Q20) — annoté ; (iii) racine > 1 de l'équation de Q17 écartée — justifié ; (iv) Q7 : l'écart r_H − r_T ≈ 1 pm est signalé comme une condition stricte (pas de « presque ») ; (v) Q30/Q36/Q53 : limites de l'extraction texte signalées dans les solutions et reprises ici, sans invention de stéréodescripteurs ni de connectivités illisibles.
- Erreurs mineures : 0 relevées après relecture ; questions non traitées par la source : 0 (les 53 questions ont une solution).

## Choix rédactionnels assumés

- p° = 1 bar (état standard usuel), P en bar dans le code Python ; R = 8,31 J·K⁻¹·mol⁻¹ et N_A = 6,02×10²³ mol⁻¹ comme fournis par le sujet.
- Les signes de ΔrH°(2) (Q22) sont déduits des tendances de la figure 3 (S_CO croissante avec T) via van't Hoff ; la figure étant une image, la déduction thermodynamique est privilégiée et la limite est notée.
- Dans le guide, une à deux indications par question, de la plus générale à la plus précise, sans jamais donner le résultat ; rappels de cours placés en tête de partie.
