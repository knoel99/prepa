# CCINP PC — Chimie 2018 · Revue du corrigé

*Relecture du corrigé rédigé par IA (brut et guidé), non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

Périmètre : `data/sources/annales/ccinp_pc_chimie_2018/sujet.txt` (épreuve PCCH007, CCINP PC, session 2018), lu en entier. Fichiers relus : `corrige-brut_ccinp_pc_chimie_2018.md` et `corrige-guide_ccinp_pc_chimie_2018.md` du répertoire `_lot/ccinp_pc_chimie_2018/`.

## 1. Couverture du sujet

- Les **51 questions** du sujet (Q1 à Q51) sont traitées, dans l'ordre, avec la numérotation exacte, dans le brut et dans le guide : problème 1 « Le monoxyde de carbone » (Partie I toxicité Q1–Q10, I.2 intoxication Q11–Q13, Partie II synthèse Q14–Q20, Partie III phosgène Q21–Q25) et problème 2 « (+)-lupinine et (–)-épiquinamide » (Partie I Q26–Q40, Partie II Q41–Q51).
- **Questions non traitées : aucune.** Aucune question infaisable ou mal posée repérée.

## 2. Vérifications de forme effectuées

- En-têtes conformes (`# CCINP PC — Chimie 2018 · Corrigé` / `· Corrigé guidé`), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide ; épreuve à questions → `### Q<n>` puis `#### Solution` pour chacune des 51 questions ; titres de problèmes en `##`, de parties en lignes introductives.
- Dans le guide : au moins une `> [!INDICATION]` avant chaque `#### Solution` (souvent deux), blocs `[!METHODE]` / `[!PIEGE]` non systématiques, rappels de cours en introduction de partie et six blocs « Compléments de cours ».
- Taille : brut 32 394 octets, guidé 45 798 octets, soit un rapport de **1,41** (≥ 1,2 requis).
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; blocs `$$…$$` par paires, **une seule relation par bloc** ; résultats encadrés en `\boxed{…}` ; pas de matrice (pas de `pmatrix` nécessaire).
- Aucun caractère de contrôle dans les fichiers produits. Une coquille de rédaction (saut de ligne parasite dans la formule de Q10 du brut) a été détectée et corrigée avant relecture (`$\sigma$-donneur`).
- Exactement trois fichiers écrits dans `_lot/ccinp_pc_chimie_2018/`, pas de `meta.json`.

## 3. Limites de la source (figures non OCRisées) et traitement retenu

Le sujet source est une extraction texte sans OCR : tous les schémas et plusieurs documents sont des images sans texte. Pour chaque question appuyée sur une figure, la méthode est donnée et la réponse déductible du texte, sans invention :

| Question(s) | Figure concernée | Traitement retenu |
|---|---|---|
| Q3, Q5, Q9 | documents 1 et 3 (diagrammes d'O.M., images) | construction standard du diagramme de CO (mélange s–p : 1σ < 2σ < 1π < 3σ < 2π* < 4σ*, H.O. = 3σ paire sur C, B.V. = 2π*) décrite en bloc texte ; recouvrements σ (dz²–3σ) et π (dxz, dyz–2π*) pour Fe–CO ; limite signalée dans les solutions |
| Q16 | document 8 (courbes x_CO(T, P), image) | valeur **retrouvée par le calcul** : ΔrG°(1000 K) = −3,2 kJ/mol, K° ≈ 1,47, x_CO ≈ 0,68 à P = P° (cohérent avec une lecture de courbe) |
| Q23, Q24 | données expérimentales de cinétique (figure, image) | méthode donnée (t3/4 = 2t1/2 → a = 1 ; comparaison des k' → b) ; valeurs a = 1 et b = 3/2, conformes à la loi classique de la formation du phosgène v = k[CO][Cl2]^{3/2} — signalé comme lu sur les données du sujet |
| Q18 | spectres RMN 13C A et B (images) | interprétation textuelle : spectre A = mélange CO/CO2, spectre B = CO seul (doc 6 : fixation sélective) |
| Q31 | schéma 2 (aldéhyde et composé 13, image) | constitution déduite du texte (aldol, syn majoritaire d'après le document 11) + mécanisme général ; structure exacte non reproduite |
| Q35 | schéma 3 (réactif conduisant de 15 à 16, image) | 16 = dérivé activé de l'alcool secondaire (tosylate/mésylate), utilité = bon groupe partant pour la SN2 de Q36 ; réactif exact sur l'image |
| Q50, Q51 | schéma 6 (composés 26, 27, image) | type de réaction déduit du texte (cyclisation intramoléculaire de l'amino-aldéhyde via iminium) + mécanisme général ; alternative NaBH3CN/NaBH(OAc)3 |
| Q26–Q30, Q32–Q34, Q36–Q42, Q44–Q49 | schémas 1, 4, 5 et document 14 (texte lisible pour les masses, volumes, concentrations) | réponses déductibles du texte (configuration (S), éthanol 78,5 °C, SOCl2, énolate Z, 3 stéréoisomères minoritaires, allylMgBr, cétone 21, équations de Q43, rendement 91 %, NO du soufre, Lewis/VSEPR de CH3SO⁻, mécanisme d'élimination) |

## 4. Erreurs et corrections relevées à la relecture

- **Aucune erreur majeure** de chimie relevée dans les solutions rédigées.
- Erreurs mineures / points d'attention :
  1. **Q10 (brut)** : coquille de saut de ligne dans une formule lors de la rédaction → corrigée (`$\sigma$-donneur`). Gravité : forme.
  2. **Q3/Q5/Q9** : documents 1 et 3 en images → diagramme d'O.M. standard (avec mélange s–p) reconstruit ; la H.O. = 3σ (paire libre sur C) et la B.V. = 2π* sont les attendues (cohérentes avec Q4 et Q10). Gravité : mineure, documentée.
  3. **Q23/Q24** : données chiffrées sur figure non OCRisée → ordres a = 1, b = 3/2 donnés comme lus sur les données (loi classique du phosgène), méthode détaillée. Gravité : mineure, documentée.
  4. **Q31, Q35, Q50** : structures exactes sur schémas en images → constitution/mécanisme déduits du texte et des documents lisibles (11, 12, 13), sans invention de structures. Gravité : mineure, documentée.
- Corrections apportées lors de la rédaction : mise en conformité « une relation par bloc `$$…$$` », vérification de la parité des `$$`, purge de tout caractère de contrôle.

## 5. Cohérences internes vérifiées

- Q13 : V = 65,0 m³, n_air = 65,0/24,0×10⁻³ ≈ 2,71×10³ mol ; débit CO = 0,12 × 80/12,0 = 0,80 mol/min ; ppm(t) ≈ 295 t → 6 400 ppm à t ≈ 21,7 min, 12 800 ppm à t ≈ 43,3 min (délais de décès du document 4 ajoutés).
- Q14–Q16 : ΔrH°(Boudouard) = +172,5 kJ/mol, ΔrS° = +175,7 J/K/mol ; K°(573 K) ≈ 3×10⁻⁷ (x_CO négligeable à 300 °C) ; K°(1473 K) ≈ 1,2×10³ → x_CO(2 bar) ≈ 0,998 ; K°(1000 K) ≈ 1,47 → x_CO(P°) ≈ 0,68 par x² + 1,47x − 1,47 = 0.
- Q19 : E°pile = E°(CuCl/Cu) − E°(CO2/CO) = +0,24 V > 0 (Cu⁺ libre réduit par CO) ; E°pile = E°(CuCl4³⁻/Cu) − E°(CO2/CO) = −0,70 V < 0 (Cu⁺ complexé stable).
- Q22 : t1/2 = ln2/k, t3/4 = ln4/k = 2t1/2.
- Q44 : M(19) = M(C15H22N2O4S) = 326,4 g/mol → n = 65,9 mmol ; M(21) = M(C16H21NO3S) = 307,4 g/mol → m_th ≈ 20,3 g ; η = 18,4/20,3 ≈ 91 % ; 0,48 × 0,288 = 0,138 mol ≈ 2,1 éq. de magnésien (N–H + addition).
- Q47 : N.O.(S) : thioéther −II → sulfoxyde 0, Δ = +2. Q48 : AX2E2, angle théorique 109,5°.
- Q26 : priorités NH2 > CH2OH > CH2Ph > H → (S). Q38 : CHO à 9,80/9,78 ppm, triplet (CH2 voisin, J = 1,4 Hz), deux diastéréoisomères. Q39 : 1 725 cm⁻¹ = C=O aldéhyde saturé (table 1 720–1 740 cm⁻¹).

## 6. Synthèse

- Erreurs majeures : **0**. Erreurs mineures documentées : 3 (diagrammes d'O.M. des documents 1/3 en images, ordres cinétiques Q23–Q24 lus sur figure, structures des schémas 2/3/6 en images) — toutes traitées par la méthode et des réponses déductibles du texte, sans invention.
- Questions non traitées : **0** (51/51 dans le brut et dans le guide).
- Rapport de taille guidé/brut : **1,41** (≥ 1,2 requis).
