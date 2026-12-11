# Revue — Bac technologique STL, mathématiques (novembre) 2025

*Relecture du corrigé brut et du corrigé guidé contre le sujet source.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus high · vitesse standard

## Objet et méthode

Le lot ne fournit pas de copie IA source : le brut et le guidé ont été rédigés directement à partir du sujet (`data/sources/annales/bac-technologique_stl_mathematiques-novembre_2025/sujet.txt`, contrôlé page à page sur `sujet.pdf`, 13 pages). La revue vérifie donc la conformité des deux corrigés au sujet et aux documents, et consigne les lectures graphiques avec leur tolérance.

- Questions du sujet : **19** ; questions traitées dans le brut : **19** ; dans le guidé : **19**. Aucune question sautée.
- En-tête, avertissement et signature conformes au contrat ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux versions ; guidé ≈ 1,8 × le brut, avec `> [!INDICATION]` avant chaque solution.
- Pas de `meta.json` : le lot ne le demande pas.

## Erreurs trouvées et corrections apportées

Aucune erreur de fond relevée dans la rédaction. Les points suivants ont été vérifiés et corrigés en cours de rédaction :

| Question | Nature du contrôle | Constat |
|---|---|---|
| Q1 | Structure de l'ADN, vocabulaire des étapes | Conforme au document 1 ; liaisons hydrogène distinguées des liaisons phosphodiester. |
| Q2 | Lecture de la courbe d'activité de la Taq | Optimum lu entre 70 et 75 °C (≈ 100 %), chute à ≈ 45 % vers 85 °C : le choix de 72 °C est justifié. |
| Q3 | Lecture du Ct de l'étalon 10⁷ | Ct ≈ 16–17 sur les figures 1 et 2 ; valeur retenue « ≈ 17 », tolérance signalée dans la réponse. |
| Q4 | Lecture inverse de l'étalonnage | Ct = 20 → 10⁶ copies (interpolation entre 10⁵ et 10⁷). |
| Q6 | Histogrammes du document 3 | Abondances lues en milliers de copies : *Streptococcus* ≈ 5,4×10⁵ → 7,1×10⁵ ; *Staphylococcus* ≈ 1,4×10⁵ → 1,5×10⁴ ; genres nouveaux à 90 jours. |
| Q10 | Graphique dose-réponse du document 5 | Colonisation ≈ 6,8×10⁵ sans HMO → ≈ 0,5×10⁵ à 5 mg·mL⁻¹. |
| Q17 | Courbe de croissance du document 7 | D₅₉₀(2 h) ≈ 0,48, d'où C_N ≈ 4,8×10⁸ bactéries·mL⁻¹. |
| Q18 | Conversion « 10 milliards » | 1×10¹⁰ bactéries ; V = N/C_N ≈ 21 mL (≈ 20 mL si D ≈ 0,50). |

## Points de vigilance (limites de la source et lectures)

1. **Q8 — composition du HMO.** La représentation schématique du document 4 est petite et ses couleurs peu contrastées. La composition retenue (1 glucose, 3 galactoses, 2 N-acétylglucosamines, 2 fucoses, 2 acides sialiques, 9 liaisons) est cohérente avec les dix glycosidases numérotées 1 à 10 (avec 7/10 pour une même liaison) et avec la règle « n monomères ⇒ n−1 molécules d'eau ». Elle doit être confirmée visuellement avant publication ; le principe de l'équation bilan (une molécule d'eau par liaison rompue) ne dépend pas du comptage exact.
2. **Q3, Q4 — échelle d'étalonnage.** La droite du sujet a une pente d'environ 4 cycles par décade, différente de la pente théorique (3,32). Les réponses lisent la figure fournie ; il ne faut pas corriger la lecture par un résultat de cours.
3. **Q6 — unités.** L'axe des ordonnées est gradué en milliers de copies d'ADN cible : les valeurs du corrigé intègrent le facteur 10³.
4. **Q17 — lecture graphique.** D₅₉₀(2 h) est lu à 0,48 (valeur voisine de 0,50 selon la précision de lecture) ; la réponse signale l'intervalle et son effet sur Q18 (20 à 21 mL).
5. **Pas de rapport de jury ni de barème officiel** associés à cette épreuve dans le corpus : les encadrés `[!JURY]` restent généraux et ne citent aucun rapport.

## Signalement de nomenclature

Le slug et le titre imposés du lot portent « mathématiques », alors que le sujet (code **25-TL3BNC1**) est l'épreuve d'enseignement de spécialité **Sciences et technologies de laboratoire, Biochimie, biologie et biotechnologies** (session 2025). Le contenu des corrigés décrit fidèlement l'épreuve réelle ; le libellé de la matière du registre mériterait d'être corrigé pour éviter une erreur d'attribution dans le catalogue.

## Bilan de la revue

- Erreurs majeures : 0.
- Erreurs mineures : 0.
- Questions non traitées : 0.
- Réserves : lecture graphique de Q3, Q4, Q6, Q10, Q17 et comptage du schéma en Q8, signalés ci-dessus ; aucun caractère de contrôle, aucune commande LaTeX interdite (`align`, `newcommand`, TikZ) dans les deux fichiers.
