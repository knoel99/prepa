# Mines-Ponts MP — Physique 2 2018 · Revue du corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre de la relecture

Relecture des deux corrigés produits pour la seconde épreuve de physique du concours Mines-Ponts, filière MP, session 2018 (slug `mines-ponts_mp_physique-2_2018`) : `corrige-brut_mines-ponts_mp_physique-2_2018.md` et `corrige-guide_mines-ponts_mp_physique-2_2018.md`. Le sujet (`data/sources/annales/mines-ponts_mp_physique-2_2018/sujet.txt`, lu en entier, 381 lignes) est une épreuve à questions de 33 questions en trois parties indépendantes (I : masses, Q1–Q4 ; II : atome de deutérium classique, Q5–Q15, avec sous-parties II.A et II.B ; III : deuton quantique, Q16–Q33, avec sous-parties III.A et III.B), avec un tableau de constantes en fin d'énoncé.

## Limites de la source (signalées)

- La source texte est une extraction du PDF de l'énoncé. La **figure 1** (photographie d'un échantillon d'eau lourde) est sans contenu exploitable et n'intervient dans aucune question.
- La **courbe gaussienne esquissée à la Q12** et le **graphique demandé à la Q26** sont des figures non textuelles : la courbe de Q12 est décrite à partir de sa définition f(v) = K exp(−αv²) (forme, maximum, points d'inflexion calculés en Q13) ; le graphe de Q26 est décrit en texte précis (quart de cercle X² + Y² = ρ², branches de Y = −X cot X, intersections = états liés), avec un croquis en bloc texte. Aucune courbe chiffrée n'a été inventée.
- La **formule imprimée à la Q32** est partiellement illisible dans l'extraction (exposants et racine perdus : « V0 = ~2 π/2µa2 + 2a√…/2~π − 2µEd… »). La relation a été **réétablie à partir des deux relations de la Q25** (X cot X = −Y, X² + Y² = ρ²) par développement au voisinage du seuil X ≈ π/2, ce qui donne V0 ≃ π²ħ²/(8µa²) + ħ√(−2µEd)/(µa) − Ed. Cette forme développée est cohérente avec les fragments lisibles de la formule imprimée (facteur ħ²/(2µa²), terme en π²/4, terme en 2Y, terme en −2µEd a²/ħ²) et elle est **vérifiée numériquement en Q33** : 34 MeV par la formule approchée contre 33,5 MeV par résolution exacte des relations de Q25. La limite est rappelée dans la présentation du brut, dans la solution de Q32 (brut et guidé) et dans le bilan.
- Aucune donnée chiffrée, constante ou figure absente du texte source n'a été introduite ; les seules valeurs numériques utilisées sont celles du tableau de l'énoncé (c, e, kB, h, ħ, me, mp, mn, ε0, Teb(N2) = 77,4 K, Teb(H2) = 20,3 K) et celles de l'énoncé des questions (E1 = −13,6 eV, abondance 1/6420, a = 2,0·10⁻¹⁵ m, Ed = −2,23 MeV, critère 5·10⁻⁶).

## Erreurs trouvées et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q32 | Formule imprimée partiellement illisible dans l'extraction texte | Majeure (source) | Relation réétablie depuis Q25 (développement X = π/2 + ε, Y petit) ; forme développée donnée, cohérence avec les fragments lisibles et vérification numérique en Q33 (34 vs 33,5 MeV) ; limite signalée dans brut, guidé, bilan et présente revue |
| Q12, Q26 | Figures non textuelles dans la source | Mineure | Q12 : allure décrite depuis la définition de f et les points d'inflexion calculés en Q13 ; Q26 : graphe décrit en texte + croquis textuel (quart de cercle, branches de −X cot X, intersections) |
| Q6 | Risque de signe sur δ (décalage vers le bleu ou le rouge ?) | Mineure | Signe contrôlé : δ ≈ −me/(2mp) < 0, λ′ < λ, raies du deutérium décalées vers les courtes longueurs d'onde ; piège explicité dans le guidé |
| Q15 | Risque d'inversion du critère (T maximale ou minimale ?) | Mineure | ∆ωapp/ω croît avec T : le critère ∆ωapp/ω ≤ 5·10⁻⁶ donne une température **maximale** T ≲ 67 K ; test explicite à 77,4 K (5,4·10⁻⁶, insuffisant) et 20,3 K (2,7·10⁻⁶, suffisant) |
| Q25–Q28 | Comptage des états liés sur le graphe | Mineure | Vérifié : branches positives de Y = −X cot X sur (π/2, π), (3π/2, 2π), … ; conditions ρ > π/2 (existence) et ρ < 3π/2 (unicité), soit Vmin = π²ħ²/(8µa²) ≈ 23 MeV et Vmax = 9Vmin ≈ 210 MeV |
| Q29, Q33 | Conversions J ↔ MeV et masse réduite | Mineure | µ = 8,37·10⁻²⁸ kg ; 1 MeV = 1,6·10⁻¹³ J ; Vmin = 3,7·10⁻¹² J = 23 MeV ; V0 ≈ 34 MeV (approché) / 33,5 MeV (exact), cohérent avec Ed = −2,23 MeV ≪ Vmin |
| Ensemble | Cohérence des 33 solutions entre brut et guidé | — | Aucune divergence de résultat entre les deux fichiers ; le guidé reprend les mêmes solutions, précédées d'indications |

Aucune erreur physique interne aux solutions n'a été relevée lors de la relecture ; aucun résultat hors programme (2021) n'a été utilisé (pas de formule relativiste du Doppler, pas de résultat de puits sphérique 3D hors programme).

## Vérifications formelles

- En-têtes conformes : `# Mines-Ponts MP — Physique 2 2018 · Corrigé` (brut) et `· Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ; parties en `## Partie I/II/III — …` ; chaque question en `### Q1` … `### Q33` suivie de `#### Solution`, dans la numérotation exacte du sujet, sans aucune question sautée (33/33 traitées dans les deux fichiers).
- Guidé : au moins une `> [!INDICATION]` avant chaque `#### Solution` (1 à 2 indications graduées par question), rappels de cours en tête de chaque partie et section `## Compléments de cours` détaillée ; blocs `> [!METHODE]` et `> [!PIEGE]` présents (Q1, Q3, Q5, Q6, Q10, Q13, Q15, Q22, Q32). Taille du guidé : 30 730 octets contre 21 542 pour le brut, soit ≈ 1,43×, conforme à la consigne « au moins 1,2 fois la taille du brut ».
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; pas de matrice au programme dans ce sujet (la règle pmatrix reste applicable) ; `$$…$$` utilisés par paires, une seule relation par ligne de bloc (pas de relations enchaînées par virgule ou `\quad` sur une même ligne) ; résultats finaux en `\boxed{…}` ; aucun caractère de contrôle ; aucun emoji.
- Trois fichiers écrits exactement dans `data/generated/corriges/_lot/mines-ponts_mp_physique-2_2018/` (brut, guidé, revue) ; pas de `meta.json`.

## Points de vigilance pour une version ultérieure

- Si une version OCR de qualité supérieure du sujet (formule de Q32 en clair, figures de Q12/Q26) devient disponible, recopier la formule imprimée de Q32 telle quelle et remplacer les descriptions textuelles des figures par des descriptions exactes ; la numérotation et les résultats numériques (V0 ≈ 34 MeV) ne changeraient pas.
- Les valeurs numériques sont données à deux chiffres significatifs conformément à l'énoncé ; les écarts entre formule approchée de Q32 (34 MeV) et résolution exacte (33,5 MeV) sont signalés dans les deux corrigés.
