# Revue — CCINP PC — Chimie 2017

Rédaction originale à partir de l'extraction textuelle du sujet (14 pages, deux problèmes indépendants, 50 questions, données en fin de sujet). Aucune copie de candidat, aucun corrigé de référence et aucun rapport de jury n'ont été fournis. Les deux corrigés (brut et guidé) comportent les questions Q1 à Q50 dans la numérotation du sujet.

## Limites de la source (figures illisibles)

Le sujet a été extrait en texte sans OCR des figures. Les questions appuyées directement sur une image ont été traitées par la méthode, avec la réponse déductible du texte, sans inventer de lecture de figure :

| Questions | Élément manquant | Ce qui est donné dans le corrigé |
|---|---|---|
| Q24 | Représentation 3D de la griséoviridine 1 (figure 1) : priorités CIP complètes et configurations R/S de C3 et C24 | Chiralité (centres stéréogènes, absence de symétrie) ; méthode CIP complète ; les configurations R/S ne sont pas attribuées faute de figure |
| Q33 | Représentation de la figure 3 (stéréoisomère 4a visé) | Non-sélectivité du racémique ; nécessité d'un époxyde énantiopur (R ou S) ; le choix de l'énantiomère n'est pas tranché faute de figure |
| Q44 | Structure exacte de l'hydroxy-acide 11 (figure 9) | Macrolactone 12 décrite comme estérification intramoléculaire de 11 (COOH + OH → lactone, inversion au C–OH) |
| Q47 | Structure exacte de l'iodolactone 13 (figure 11) | Fragment Nord-Est = 13 avec I remplacé par –C(=O)–NH–CH₂–C≡CH (d'après Q45) |
| Q15 | Diagramme E–pH figure 14 (image) | Lettres A–F et graduations pH (0 ; 7,0 ; 7,5 ; 12,9) lisibles dans le texte ; attribution A = HSO₄⁻, F = SO₄²⁻, B = S(s), C = H₂S, D = HS⁻, E = S²⁻ déduite des espèces listées et des pKa usuels (H₂S/HS⁻ ≈ 7,0 ; HS⁻/S²⁻ ≈ 12,9) ; la marque « 7,5 » n'est pas expliquée par l'extraction, aucun chiffre n'est inventé |
| Q22, Q48–Q50 | Schémas des figures 13 (OM de CO) | Niveaux décrits en texte ; diagrammes standard de NaH et CO utilisés, cohérents avec les énergies d'OA fournies |
| Q36–Q39, Q41–Q42 | Structures des figures 6, 7, 8, 9 (groupes GP, synthons) | Formules topologiques données fonction par fonction (diester, bis-Boc, thiosulfonate, alcool, carboxylate), cohérentes avec la formule C₁₄H₂₃O₅NS de 9 |

## Vérifications de calculs et de signes

- **Q4** : décroissance radioactive du ²⁴Na prise en compte sur 6 h (T = 15 h, facteur 2^(−6/15) ≈ 0,758) ; V_sang = n(6 h)/C ≈ 7,6×10⁻⁶/1,5×10⁻⁶ ≈ 5,1 L, comparé à 6,0 L (75 mL/kg × 80 kg). La correction de décroissance est indispensable (sinon 6,7 L) ; l'énoncé ne néglige que l'élimination biologique.
- **Q5** : a = 4R/√3 = 430 pm, Z = 2 atomes/maille → ρ ≈ 0,96 g/cm³ < 1,0 g/cm³ (flottaison).
- **Q6** : E°(H₂O/H₂) à pH 14 = 0 + (RT/F)ln K_e ≈ −0,84 V ; E°pile = 1,87 V ; log K = 2×1,87/0,06 ≈ 62 → K ≈ 10⁶², réaction totale.
- **Q7** : Δ_rH° = −180 kJ/mol de Na ; ΔH = −1,8 kJ pour 10 mmol ; C_P du milieu ≈ 443 J/K (avec C_P(HO⁻) = −150 J/K/mol négative, donnée) ; ΔT ≈ 4,1 K ; T_max ≈ 302 K.
- **Q13** : U_min = 1,36 − (−2,71) = 4,07 V, comparé aux 7 V de la cellule Downs ; en aqueux, H₂O réduit avant Na⁺.
- **Q19** : Δ_rG° = −nFE° = −345 kJ/mol ; Δ_rS° = nF(dE°/dT) = −174 J/K/mol ; Δ_fH°(Na₂S₃, 623 K) = Δ_rG° + TΔ_rS° ≈ −454 kJ/mol.
- **Q20** : Q = 240 A·h = 8,64×10⁵ C → n_e = 8,95 mol ; m_Na ≈ 206 g, m_S ≈ 430 g (bilan 2 Na + 3 S → Na₂S₃, n = 2).
- **Q31** : attribution RMN cohérente avec les tables de δ et de J (doublet CH₃, singulet large OH, triplet H–C≡C, multiplets CH₂ et CH–OH).
- **Q32** : acétylure en excès (0,17 mol pour 0,100 mol), rendement 80 %.

## Conventions de forme appliquées

- En-têtes conformes (`# CCINP PC — Chimie 2017 · Corrigé` / `· Corrigé guidé`), avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; questions `### Q<n>` puis `#### Solution` ; dans le guidé, `> [!INDICATION]` avant chaque solution et rappels de cours par problème.
- LaTeX : blocs `$$…$$` par paires, une relation par ligne de bloc, pas de `\begin{align}`, `\newcommand` ni TikZ, résultats encadrés en `\boxed{…}`, équations chimiques en `\mathrm{…}` ; aucun caractère de contrôle.
- Le guidé fait environ 1,5 fois la taille du brut (indications graduées + rappels de cours + solutions développées).

## Compteurs

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 4 (Q24 configurations R/S, Q33 choix de l'énantiomère de 5, Q44 et Q47 topologies exactes — figures illisibles ; méthodes et réponses déductibles données dans les deux corrigés)
