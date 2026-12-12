# CCINP MP — Sciences industrielles 2018 · Revue du corrigé

*Revue de la rédaction IA (brut et guidé), effectuée après relecture complète du sujet source `data/sources/annales/ccinp_mp_sciences-industrielles_2018/sujet.txt` (870 lignes, lu en entier) et de la doctrine `docs/CORRIGES.md`.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre traité

Questions traitées dans le brut et le guidé : **Q1–Q10, Q17–Q35, Q39–Q44** (32 questions), dans la numérotation du sujet, avec titres de parties.

## Limites majeures de la source (signalées, non inventées)

1. **Questions Q11–Q16 absentes de l'extraction texte** (partie II « patron », pages 9–10 du PDF réduites à des images, avec le DR4) : non traitées, note explicite placée en tête de la partie II dans le brut et le guidé. Aucune question reconstruite de mémoire. Gravité : majeure (6 questions non traitées), mais imputable à la source, pas à la rédaction.
2. **Questions Q36–Q38 absentes de l'extraction texte** (partie IV.2, pages 14–15 du PDF, figures 13–14 et DR5 en images) : non traitées, note explicite placée avant Q39. Gravité : majeure, même cause.
3. **Documents et figures en images sans texte** : diagramme des exigences (figure 2), courbes simulées de la figure 4, évolutions de λ et λ̇ (figures 10–11), efforts de coupe (figures 12 et 16), schémas des masses excentrées (figures 13–14), documents réponse DR1–DR5. Pour chaque question appuyée sur l'une d'elles, la **méthode est donnée et la réponse déductible du texte**, la lecture graphique étant indiquée comme indicative :
   - Q1 (DR1) : schéma-bloc décrit en bloc texte (composants et signaux nommés) ;
   - Q5 (DR2) : description textuelle des chronogrammes (périodes doublées à 1 500 tr/min ; ordre des fronts inversé à −3 000 tr/min) ;
   - Q6 (DR3) : transitions du diagramme d'états données sous forme de règles (pulse_a/pulse_b et état de l'autre voie) ;
   - Q8–Q10 (figure 4 + figure 2) : critère déterminant donné (intégrateur ⇔ erreur statique nulle) ; association courbes 1 et 2 → Ki ≠ 0, courbes 3 et 4 → Ki = 0 ; courbe 3 = plus grand Kp parmi 3 et 4 ; conclusion : PI de la courbe 2. **Lecture de la figure 4 signalée comme telle** ; les valeurs numériques des quatre critères de l'exigence 1.2.2.1 (figure 2) ne sont pas extractables et ne sont pas inventées ;
   - Q21, Q23 (figures 10–11) : validation de l'approximation par l'écart ≤ 1,2 % calculé analytiquement, superposition des courbes signalée comme lecture d'image ; vitesse de coupe max ≈ 3,93 m/s ;
   - Q24 (figure 12) : moyenne ≈ −100 N, max ≈ −75 N, min ≈ −125 N, indiqués comme **lectures graphiques indicatives** ;
   - Q25, Q41 (figure 2) : seuils de l'exigence 1.2.1.1 (150 N usuel) et 1.2.2.2 non extractables, non inventés ; Q41 : l'excentricité e des masses excentrées (figure 13, image) est nécessaire à l'application numérique — la formule littérale $m = (M_3a_3 + M_5L_3)/(2e) = 1{,}425\times10^{-3}/(2e)$ kg est donnée, l'AN est laissée dépendante de e ;
   - Q42 (figure 16) : loi en $\omega_{32}^2$ déduite de Q33, cohérence avec la figure 16 signalée comme lecture d'image.

## Choix de rédaction assumés (mineurs)

- **Q4** : T1 = période du signal a = 8 µs (f = N·Nm/60 = 125 kHz) ; T2 = T1/4 = 2 µs, en interprétant « quart de largeur de fente » comme quart de pas (quadrature), ce que confirme la structure du DR2. Variante si fente = demi-pas : T2 = T1/8 ; la convention quadrature (T/4) est retenue.
- **Q7** : comptage des fronts montants des deux voies (2N = 5 000 impulsions/tour, cohérent avec l'usage de pulse_a et pulse_b en Q6) → erreur max = π/N ≈ 1,26×10⁻³ rad ; la variante « voie a seule » (2π/N ≈ 2,51×10⁻³ rad) est indiquée entre parenthèses.
- **Q17** : θ32 + θ43 + θ54 = 0 (2π près), directement des définitions des angles (axes parallèles).
- **Q30** : la formule de l'énoncé, mal extraite (espaces perdus), est rétablie sous la forme $C_m = F_c L_3\sin\theta_{32} + M_5 L_3^2\omega_{32}^2\sin\theta_{32}\cos\theta_{32} - F_aV_a/\omega_{32}$, cohérente avec le TEC de Q29.
- Torseurs et vecteurs écrits en ligne (pas de matrice Bmatrix) ; matrices en `pmatrix` conformément à la consigne ; aucune figure SVG produite (aucun schéma indispensable non descriptible en texte).

## Contrôles de forme effectués

- En-têtes conformes (`· Corrigé` / `· Corrigé guidé`), avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux fichiers ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; numérotation `### Q<n>` + `#### Solution` pour chaque question traitée.
- Guidé : `> [!INDICATION]` avant chaque solution (1–2 indications graduées par question, sans le résultat), blocs `> [!METHODE]` / `> [!PIEGE]`, compléments de cours par partie ; taille 29 387 octets vs 24 267 pour le brut (ratio ≈ 1,21 ≥ 1,2).
- LaTeX : aucun `\begin{align}` nu, aucun `\newcommand`, pas de TikZ ; `$$` par paires ; une relation par ligne dans les blocs `$$…$$` ; pas de caractères de contrôle (les caractères spéciaux du sujet source, codes U+001D à U+001F, ont été remplacés par « courbe 1 », « courbe 2 », etc.).
- Brut sans aucun bloc `[!INDICATION]` ; résultats finaux en `\boxed{…}` ou en gras.
- Fichiers écrits : exactement trois, dans `data/generated/corriges/_lot/ccinp_mp_sciences-industrielles_2018/` ; pas de `meta.json` (hors consigne).

## Erreurs trouvées et corrigées lors de la relecture

- Coquille de français (« essentially ») corrigée en « essentiellement » (Q35 du brut).
- Vérification des applications numériques : ω32 = 100π ≈ 314,16 rad/s ; |R_d,x|max = M3a3ω² ≈ 17,3 N ; |R_d,z|max = (M3a3 + M5L3)ω² ≈ 141 N ; Δz = 2L3 = 25 mm ; L4/L3 = 6,4 ; |λ̇|max = L3ω32 ≈ 3,93 m/s ; T1 = 8 µs, T2 = 2 µs ; Δθ = π/2500 ≈ 1,26×10⁻³ rad — toutes cohérentes avec les données de l'énoncé.

## Bilan de la revue

- Erreurs majeures de rédaction : **0** (aucune invention ; toutes les lacunes de la source sont explicitement signalées).
- Questions non traitées, imputables à la source texte : **8** (Q11–Q16, Q36–Q38).
- Points de vigilance pour le lecteur : lectures graphiques indicatives (Q8–Q10, Q21, Q23–Q25, Q42) et excentricité e de Q41 à lire sur les figures du PDF original.
