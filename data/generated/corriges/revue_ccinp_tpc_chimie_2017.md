# Revue — CCINP TPC Chimie 2017 (ccinp_tpc_chimie_2017)

Relecture des deux corrigés (`corrige-brut_ccinp_tpc_chimie_2017.md`, `corrige-guide_ccinp_tpc_chimie_2017.md`) rédigés à partir de `data/sources/annales/ccinp_tpc_chimie_2017/sujet.txt` (extraction texte du sujet, 7 pages + annexe documentaire de 8 pages, 50 questions).

## Source et limites générales

- Le sujet a été lu **en entier**. C'est une épreuve à questions : deux problèmes indépendants (Problème 1 « Le cobalt », Q1–Q23, deux parties ; Problème 2 « L'haplophytine », Q24–Q50, deux parties), gabarit « à questions » appliqué dans les deux corrigés (`### Q<n>` puis `#### Solution`), avec `## Présentation du sujet` et `## Bilan` dans le brut et le guide.
- **Limite majeure de la source** : `sujet.txt` est une extraction texte sans OCR des figures. Sont des **images sans texte** : la figure 1 (vitamine B12), la figure 2 (structures de 1, 15, 16), la figure 3 (schéma de synthèse, document 7), la structure de la maille de MoS₂ (document 1, « vue de dessus » / « vue en perspective » — mais le volume de maille 53,2×10⁻³ nm³ est en texte), le cycle catalytique de l'hydroformylation (document 4), le diagramme d'orbitales moléculaires (document 5), et les formules chimiques intermédiaires du document 7. Règle appliquée : méthode complète + réponse déductible du texte ; aucune valeur graphique inventée ; limite signalée question par question, dans la présentation des deux corrigés et dans l'inventaire ci-dessous.
- Les documents 2 (table T_e/T_r butane–hexane), 3 (table cinétique k_obs) et 6 (protocole d'extraction de Snyder et al., en anglais traduit) sont entièrement en texte et ont été exploités tels quels, chiffres compris.

## Points relus question par question

| Question | Point relu | Nature | Gravité | Traitement retenu |
|---|---|---|---|---|
| Q1 | Nombre d'atomes par maille de MoS₂ | cristallo | majeure si faux | 1 Mo + 2 S (maille = 1 motif MoS₂) ; le comptage sur la figure (image) est **croisé avec le volume de maille en texte** : V = 53,2×10⁻³ nm³ ↔ 1 motif, confirmé par ρ ≈ 5,0 g·cm⁻³ (Q2), masse volumique connue de MoS₂. |
| Q2 | Masse volumique du feuillet | calcul | majeure si faux | M(MoS₂) = 160,08 g·mol⁻¹ ; V = 5,32×10⁻²⁹ m³ ; ρ = 4996 ≈ 5,0×10³ kg·m⁻³. Recalculé : cohérent. |
| Q3 | Adsorption (physisorption/chimiosorption) | cours | mineure | Exemple pris sur le sujet : chimiosorption de l'éthanethiol via le doublet de S sur les Co de bordure. |
| Q4 | K°(620 K) de la désulfuration | calcul | majeure si faux | Δ_rH° = −58,9 kJ·mol⁻¹ ; Δ_rS° = +9,0 J·K⁻¹·mol⁻¹ ; Δ_rG°(620) = −64,5 kJ·mol⁻¹ ; ln K° = 12,5 ; K° ≈ 2,7×10⁵. Recalculé à la relecture : cohérent. Approximation d'Ellingham signalée. |
| Q5–Q7 | Effets de T, de P, du catalyseur | cours | majeure si faux | van't Hoff (exothermique → T↑ diminue K°, choix cinétique) ; Δν_gaz = 0 → P sans effet d'équilibre (effet cinétique + excès de H₂) ; catalyseur sans effet sur K°. |
| Q8–Q9 | Caractère idéal, Téb commençante, y vapeur | lecture table | majeure (valeurs) | Table en texte : mélange idéal sans azéotrope ; Téb(0,5) = 174,5 °C ; y_butane lu sur T_r à 174,5 °C par interpolation (0,6→0,7) : ≈ 0,66–0,67. |
| Q10 | Nombre de plateaux (butane 99 %) | calcul/graphique | majeure (valeurs) | Méthode McCabe–Thiele (courbe (x,y) construite point par point depuis T_e/T_r), α ≈ 2, Fenske à reflux total : N_min ≈ 13–14 (≈ 7 au-dessus de l'alimentation). **Hypothèses explicitées** : x_B = 0,01 et reflux total, car l'énoncé ne fixe ni R ni x_B. |
| Q11–Q15 | Mécanismes I/II, lois de vitesse, k₁ | cinétique | majeure si faux | I = SN2 (v = k[complexe][L]) ; II = SN1/dissociatif, AEQS : k_obs = k₁k₂[L]/(k₋₁+k₂[L]). Q13 : L en grand excès (×125–2500) → pseudo-ordre 1. Q14 : k_obs/[L]₀ = 292–1340 non constant → mécanisme I rejeté. Q15 : palier ≈ 14 s⁻¹ → k₁ ≈ 14 s⁻¹. Table recalculée : cohérente. |
| Q16–Q17 | Équation et catalyseur de l'hydroformylation | cours | majeure | RCH=CH₂ + CO + H₂ → RCH₂CH₂CHO ; catalyseur HCo(CO)₄ (précurseur Co₂(CO)₈ + H₂). |
| Q18–Q20 | Cycle catalytique (document 4, image) | chimie | majeure | Cycle standard de l'hydroformylation au Co décrit (le texte de l'énoncé nomme les étapes : insertions 1,1/1,2, étape 6 = addition oxydante + élimination réductrice) : insertion 1,2 → n-alkyle, insertion 1,1 → acyle ; étape 6 → intermédiaire (CO)₃Co(H)₂(COR), n.o. Co = +III (comptage L/X vérifié) ; échange de ligands dissociatif = type II. |
| Q21–Q23 | Rôle nucléophile/électrophile de CO, π-accepteur, rétrodonation | cours | majeure si faux | χ_C = 2,5 > χ_Co = 1,8 (alkyle nucléophile) ; étape 4 : CO nucléophile (donneur σ) sur complexe 16 e⁻ ; étape 5 : CO coordiné électrophile (C attaqué) ; doc 5 (image) : π*(CO) accepteur de la rétrodonation M(3d)→π*, affaiblissement de C≡O, activation du CO coordiné. |
| Q24–Q26 | Caractère amphotère, carboglace, lavages L/L | chimie | majeure | Amphotère (amines protonées en acide, OH/NH déprotonés en base) ; carboglace = acidification tamponnée (H₂CO₃/HCO₃⁻) à pH 8 ; tableau des 4 étapes de lavage-extraction (protonée/aqueuse acide → neutre/CHCl₃ → anion/aqueuse basique → neutre/CHCl₃ 5 mL) établi d'après le document 6 en texte. |
| Q27 | [α]²⁵_D = +109° (1–3 % chloroforme) | cours | mineure | Décomposition de la notation ; [α] ≠ 0 → chirale, cohérent avec les 6 centres stéréogènes (texte de l'énoncé). |
| Q28–Q29 | Recristallisation (solvants, montage) | expérimental | mineure | Solubilités du doc 6 (très soluble CHCl₃, peu soluble EtOH/acétone) → couple bon/mauvais solvant ; montage à reflux + Büchner, schéma en bloc texte. |
| Q30–Q31 | UV (π→π*) et IR (pas de OH/NH, deux C=O) | spectro | majeure si faux | Doc 6 en texte : maxima 220/265 nm (chromophores conjugués) ; IR : absence 3 700–3 000 cm⁻¹ (pas de OH/NH), bande complexe 1 850–1 620 cm⁻¹ (deux carbonyles). |
| Q32 | Analogie thioacrylate/acrylate | cours | mineure | S et O, même groupe 16 (chalcogènes), 6 e⁻ de valence ; thioester vs ester ; conjugaison conservée. |
| Q33 | Nom de la réaction 3→4 | chimie | majeure | Réaction de **Mannich** (imine chirale 3 + thioacrylate). Le schéma (doc 7) est une image : nom déduit de la séquence aldéhyde + amine + thioacrylate. |
| Q34 | Descripteur stéréochimique du C* de 5 | stéréochimie | majeure | **Méthode CIP donnée** (priorités, groupe 4 à l'arrière, sens 1→2→3) ; la configuration est fixée par l'auxiliaire (S) (addition diastéréosélective). **Le descripteur exact (R ou S) n'est pas restituable depuis le texte** (structure de 5 en image) : non inventé, limite signalée ici. |
| Q35–Q36 | Rôle de l'auxiliaire chiral | chimie | majeure | Sans auxiliaire : addition directe sur l'aldéhyde 2 → β-hydroxy thioester **racémique** ; avec l'imine chirale (S) : addition diastéréosélective, hydrolyse → 5 énantioenrichi. |
| Q37 | Relation entre les deux isomères de 6 | stéréochimie | majeure si faux | 5 énantiopur (centre fixé) + deux configurations d'un seul centre → **diastéréoisomères (épimères)**, pas énantiomères. |
| Q38–Q40 | Couplage organozincique/7 | chimie | majeure | Électrophile = C–OMs de 7 ; nucléophile = C–Zn ; SN2. Q39 : NH₂ libre = protons acides → quench du R–Zn (R–H + amidure de Zn), d'où Gp. Q40 : chimiosélectif (C–Zn n'attaque pas ester/thioester). |
| Q41 | RMgX + ester ; 2ᵉ intérêt de R–Zn | chimie | majeure | Addition-élimination → cétone (1 eq), alcool tertiaire (excès) ; R–Zn préserve l'ester CO₂Et de 7. |
| Q42–Q45 | Étapes 8→9→10 (doc 7, image) | chimie | majeure | Lecture retenue : 8→9 = hydrolyse du thioester (NaOH/LiOH aq, chauffage, puis H₃O⁺) ; montage à reflux (Q43, intérêt : ébullition sans perte de vapeurs) ; mécanisme addition-élimination (Q44) ; 9→10 (base B) = cyclisation intramoléculaire, famille SN2 intramoléculaire (Q45). **Structures exactes en image** : méthode + réponse déductible, non inventées. |
| Q46 | Deux intérêts de OH→OMs | chimie | majeure | (1) OMs⁻ = bon groupe partant (SN2 de Q38) ; (2) masque le O–H acide (quench de l'organométallique). |
| Q47–Q48 | Pyridine dans 11→12 ; régiosélectivité | chimie | majeure | Pyridine = base (capte HCl, catalyse via N-mésylpyridinium) ; mésylation sélective du site le moins encombré (stérisme) — site exact en image, non restitué. |
| Q49–Q50 | PCC (12→13) | chimie | majeure | Oxydation ménagée alcool → aldéhyde (pas de suroxydation, milieu anhydre) ; vérification IR / RMN ¹H (H–CHO 9–10 ppm) / 2,4-DNPH (précipité orangé). |

## Contrôles de forme effectués

- En-têtes conformes : `# CCINP TPC — Chimie 2017 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guide ; 50 questions `### Q1` à `### Q50`, chacune suivie de `#### Solution`, dans l'ordre et la numérotation du sujet ; aucune question sautée.
- Guide : au moins une `> [!INDICATION]` avant chaque solution (indications graduées, sans le résultat) ; rappels de cours en tête de partie et blocs « Compléments de cours » après chaque partie ; blocs `[!METHODE]`/`[!PIEGE]` non systématiques. Taille : guide = 43 407 octets, brut = 32 973 octets, soit **1,32×** (≥ 1,2 requis).
- LaTeX : pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ ; aucune matrice (non nécessaire) ; `$$` par paires ; **une seule relation par ligne de bloc `$$…$$`** ; résultats finaux en `\boxed{…}` ; aucun caractère de contrôle ; UTF-8 sans emoji. Schémas de montage en blocs ` ```text `.
- Brut sans aucun bloc `[!INDICATION]`/pédagogique.
- Fichiers écrits : exactement trois, dans `data/generated/corriges/_lot/ccinp_tpc_chimie_2017/` (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) ; pas de `meta.json` (hors périmètre demandé).

## Erreurs trouvées et corrigées pendant la relecture

1. **Q9 (précision)** : la composition de la vapeur a d'abord été arrondie à 0,67 ; l'interpolation linéaire sur la courbe de rosée donne 0,666 → réponse présentée comme « 0,66–0,67 ».
2. **Q10 (hypothèses)** : l'énoncé ne fixe ni le reflux R ni la composition du fond x_B ; la réponse (Fenske, N_min ≈ 13–14 à reflux total, ≈ 7 au-dessus de l'alimentation) aurait pu être présentée comme un nombre unique sans hypothèse : les hypothèses (x_B = 0,01, reflux total) sont désormais explicitées, avec la remarque « à reflux fini, davantage (Gilliland) ».
3. **Q14 (présentation)** : les valeurs de k_obs/[L]₀ sont désormais tabulées pour montrer la non-constance (facteur ≈ 4,6, chute aux fortes [L]₀) plutôt qu'assertées.
4. **Q19 (justification du n.o.)** : le comptage L/X (CO neutre, H⁻, acyle⁻) est explicité, pas seulement le résultat +III.
5. **Q34, Q42–Q48 (source, images)** : document 7 = image non OCRisée → descripteur exact de Q34 non restitué (méthode CIP donnée), sites exacts des étapes Q42–Q48 non restitués ; méthodes et réponses déductibles des réactifs donnés, rien d'inventé.
6. **Q13 (forme)** : coquille « prAktiquement » dans le brut → corrigée en « pratiquement ».
7. **Q21 (forme, guidé)** : mot anglais égaré (« enabling ») → remplacé par « qui permet ».
8. **Q2, Q9, Q12 (forme, LaTeX)** : trois blocs `$$` contenaient encore un `\quad` ou une virgule entre deux relations → scindés pour respecter « une seule relation par ligne de bloc `$$…$$ »`.

## Questions non restituables depuis la source texte (inventaire)

- **Q1** : comptage exact sur la vue de dessus (image) — réponse 1 Mo + 2 S croisée avec le volume de maille en texte et ρ (Q2).
- **Q10** : décompte graphique McCabe–Thiele (l'alignement marches/diagramme se fait sur le papier) — courbe (x, y) reconstruite depuis la table, α ≈ 2, Fenske.
- **Q18–Q20** : repérage exact des étapes sur le schéma du document 4 (image) — cycle standard décrit, conclusions forcées par le texte de l'énoncé.
- **Q22** : niveaux d'énergie du diagramme d'OM du document 5 (image) — E(3d) = −7,54 eV en texte, principe π-accepteur décrit.
- **Q33–Q50 (document 7 et figure 3, images)** : structures exactes des composés 2–15, descripteur exact de Q34, sites exacts des étapes Q42–Q48 — méthodes et réponses déductibles des réactifs donnés ; aucune structure ni valeur inventée.

Aucune valeur chiffrée provenant de ces figures n'a été inventée.
