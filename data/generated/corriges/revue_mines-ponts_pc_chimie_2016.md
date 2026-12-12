# Revue — Mines-Ponts PC — Chimie 2016

Les deux corrigés comportent les **63 questions** du sujet (Q1–Q32, partie I « L'urée », sections A–E ; Q33–Q63, partie II « Synthèse du (±)-2-thiocyanatoneopupukeanane »), dans la numérotation exacte de l'énoncé. La source disponible est l'extraction textuelle du sujet (`data/sources/annales/mines-ponts_pc_chimie_2016/sujet.txt`, 21 pages) ; aucune copie de candidat, correction de référence ou rapport de jury n'a été fourni.

## Lectures qui ne peuvent pas être achevées

| Questions | Élément manquant (image/texte corrompu dans la source) | Ce qui est conservé dans le corrigé |
|---|---|---|
| Q11 (équation globale de C) | Équation de la décomposition de l'urée corrompue dans le texte (caractères illisibles) | Équation reconstruite et cohérente avec la suite : $\mathrm{OC(NH_2)_2 + H_2O \rightleftharpoons 2\,NH_3 + CO_2}$ ; gaz : NH₃ et CO₂. |
| Q26–Q32 | Figures 1, 6(a), 6(b) et tableaux de l'article Dupont et al. 2013 (images) | Réponses qualitatives déduites du texte (réaction visée, réactions parasites, rôle de S:C et de CaO, allure expliquée des courbes) ; le ΔH ratio ≈ 0,26 est calculé à partir des ΔfH° de l'énoncé. Pour Q29 et Q30, seules les allures générales sont données, aucune valeur inventée. |
| Q33–Q36 | Structures 3D des thiocyanatoneopupukeananes et du motif isotwistane (page 10, images) | Q33 : isomères de position (déductible des numéros C2/C4). Q34 : lévogyre. Q35 : critère des 4 substituants, C2 identifié ; liste complète des C* lue sur la figure. Q36 : méthode CIP complète (1 = SCN, 2 = C1, 3 = C3, 4 = H) ; la lettre S est celle lue sur la figure originale — à contrôler sur le PDF. |
| Q39 | Numérotation des atomes de A″ et B sur le schéma du document 1 (image) | Décompte des électrons π (8 pour A″, 6 pour B), HO = ψ₄ de A″ et BV = ψ₄ de B, appariements des coefficients (0,50 vs 0,49) → C majoritaire ; la correspondance lettres C/C′ ↔ appariements dépend du schéma. |
| Q40 | Représentations des 4 stéréoisomères (images) | Principe : endo/exo × couple racémique = 4 stéréoisomères, décrits textuellement. |
| Q42 | Spectre RMN (tableau) | Tableau entièrement textuel dans la source : attribution complète faite. |
| Q46–Q47 | Schéma de D → E + E′ et représentations de l'énolate (modèles moléculaires, sphères de Van der Waals, images) | Mécanisme (LDA → énolate, SN2 de l'iodure d'allyle, E 74 % / E′ 11 %) ; explication stérique face peu encombrée → E majoritaire, déduite du texte. |
| Q52 | Document 2 (mécanisme pinacolique du pinacol, image) | Mécanisme semipinacolique de G → H décrit par analogie (protonation, −H₂O, carbocation, migration 1,2, déprotonation) ; le document 2 décrit exactement ces étapes en légende. |
| Q53–Q55 | Document 3 (cycle catalytique de Wacker-Tsuji, étapes numérotées, image) | Cycle standard décrit (coordination, oxypalladation, β-élimination, réoxydations) ; catalyseur = PdCl₄²⁻ (texte explicite) ; bilan RCH=CH₂ + ½O₂ → RCOCH₃. La correspondance exacte des numéros d'étapes (1→2, 2→3, 5→6, 6→7) est celle du document image. |
| Q56–Q58 | Structures de I, J, K (images) | Mécanismes déduits du texte (aldolisation intramoléculaire, déshydratation acide, Dean-Stark) ; K = diénone tricyclique décrite textuellement. |
| Q59–Q61 | Structures de L, M, N, N′, O (images) | Réactifs proposés (Wittig sélectif du C=O le moins encombré ; LiAlH₄ → épimères N/N′ ; oxydation-réduction pour N → O) avec justification stérique ; structures décrites, non tracées. |
| Q62–Q63 | Structures de P, P′, Q, R (images) | P = mésylate (formule brute C₁₆H₂₈O₃S cohérente avec le texte) ; mécanisme par carbocation plan + attaque ambidente de SCN⁻ (S → Q, N → R), cohérent avec le même mélange 20/80 depuis O et O′. |

## Conventions et contrôles

- Partie I : calculs faits avec les données de l'énoncé (R = 8,3 J·K⁻¹·mol⁻¹, p° = 1 bar) ; résultats chiffrés à 2 chiffres significatifs : ΔfH°(urée(s)) calculée −212 kJ/mol (exp. −333,2) ; ΔrH° = −133,3 kJ/mol ; ΔrS° = −423,7 J/K/mol ; ΔrG°(298 K) = −7,0 kJ/mol, K°(298) ≈ 17, K°(323 K) ≈ 0,27, Ti ≈ 315 K ; P_tot(eq) ≈ 3,4 bar et P_initiale ≈ 15 bar pour 90 % de rendement ; prix du kg H₂ ≈ 4 €/kg. Loi de vitesse : $v = k_1 u/(1 + (k_{-1}/k_2)(n/h))$, $h_{aj} = 2c$, graphe $u/v = f(n/h)$.
- Partie II : mécanismes rédigés au niveau attendu sans inventer de stéréochimie non déductible du texte ; les points dépendant strictement d'une lecture d'image sont listés ci-dessus.
- Format : en-tête « · Corrigé » / « · Corrigé guidé », avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; `### Q<n>` + `#### Solution` pour chacune des 63 questions ; `> [!INDICATION]` avant chaque solution du guidé ; une seule relation par bloc `$$…$$` ; aucun environnement ou macro LaTeX interdit, aucun TikZ, aucune matrice pmatrix nécessaire ici ; aucun caractère de contrôle (vérifié).
- Pas d'erreur majeure ou mineure identifiée dans les résultats déductibles du texte. Les limites documentaires (images) sont comptées à part : une question est comptée ci-dessus si la valeur, la lettre de descripteur, la lettre d'appariement ou la structure demandée dépend d'une lecture d'image, même si la méthode est entièrement donnée.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 15
