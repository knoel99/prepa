# Revue — dnb_professionnelle_mathematiques-septembre-polynesie-voie-professionnelle_2024

Relecture du corrigé brut et du corrigé guidé de l'épreuve de mathématiques du DNB série
professionnelle, session de septembre 2024, Polynésie voie professionnelle (sujet
`data/sources/annales/dnb_professionnelle_mathematiques-septembre-polynesie-voie-professionnelle_2024/sujet.txt`,
code 24PROMATPO3).

## Périmètre

- Gabarit appliqué : épreuve à questions — 22 questions traitées dans l'ordre du sujet, avec la
  numérotation exacte par exercice (exercice 1 : Q1 à Q6 ; exercice 2 : Q1 à Q3 ; exercice 3 :
  Q1, Q2.1, Q2.2 ; exercice 4 : Q1 à Q7 ; exercice 5 : Q1 à Q3), chacune avec sa section
  `#### Solution`.
- Questions non traitées : 0. Aucune question sautée.
- Fichiers produits : `corrige-brut_dnb_professionnelle_mathematiques-septembre-polynesie-voie-professionnelle_2024.md`,
  `corrige-guide_…`, `revue_…` (pas de `meta.json`, selon la consigne du lot).

## Erreurs et limites de la source, et leur traitement

| # | Question | Nature | Gravité | Traitement dans le corrigé |
|---|---|---|---|---|
| 1 | Exercice 1, Q1 | Les trois graphiques des réponses A/B/C sont des images non OCRisées ; la transcription textuelle ne donne aucune cote. | Moyenne (source) | Méthode et caractérisation déductibles : droite décroissante (coefficient directeur −3) passant par (0 ; −4), abscisse à l'origine −4/3. La lettre exacte (A, B ou C) n'est pas déductible du texte : signalé dans le brut et le guidé, aucune lettre inventée. |
| 2 | Exercice 2 (Q1–Q3) | La figure du circuit est une image non OCRisée. | Faible | Toutes les données et propriétés figurent dans le texte (AE = 6 m, AB = 10 m, BC = 24 m, AD = 15,6 m ; (DC) et (BE) sécantes en A ; (BC) // (DE) ; ABC rectangle en B) : exercice entièrement résolu (AC = 26 m, DE = 14,4 m, parcours = 96 m). Cohérence croisée vérifiée : AD/AC = 15,6/26 = 0,6 = AE/AB et AD² = AE² + DE² = 243,36. |
| 3 | Exercice 3 (Q1, Q2.1, Q2.2) | Tableau des notes en texte brut. | — | Calculs directs : (6,7 + 7,5 + 7,7)/3 = 7,3 ; 8,8 + 8,5 = 17,3 > 14,6. Rien à signaler. |
| 4 | Exercice 4 (Q1–Q7) | Le schéma du surfboard est une image, mais ses cotes sont restituées dans le texte (19 pouces ; 5 pieds et 11 pouces ; 2,6 pouces = 6,5 cm). | Faible | Q1–Q7 résolues : 47,5 cm ; 180 cm ; 29 399,5 cm³ ; 29,4 L au dixième ; tableau lu à l'intersection 70 kg / Intermédiaire = 29,40 L → surfboard adapté. |
| 5 | Exercice 5, Q1 | Le programme Scratch avec les pointillés est une image non OCRisée. | Moyenne (source) | La valeur 120° est déductible de « triangle équilatéral » (angle extérieur = 180° − 60° = 120° ; 3 × 120° = 360°), indépendamment du détail du programme. Hypothèse signalée dans les deux corrigés : les pointillés portent sur l'angle de rotation (la longueur d'avance étant quelconque). |
| 6 | Exercice 5, Q2 et Q3 | Les trois programmes Scratch et les trois motifs sont des images non OCRisées ; aucune donnée textuelle ne permet de les apparier. | Majeure (source) | Méthode donnée (angle de rotation = forme du triangle, nombre de répétitions = nombre de triangles ; le motif 2 comporte deux triangles d'après l'énoncé de la Q3 ; le motif de la Q3 en comporte cinq). Les numéros exacts ne sont pas déductibles du texte : signalés comme tels dans le brut et le guidé, aucune association inventée. |

## Vérifications numériques indépendantes (recalculées à la relecture)

- Exercice 1 : f(1) = 3 × 1 + 4 = 7 → réponse C ; 13/52 = 1/4 → A ; 20/100 × 3 000 = 600 F → A ;
  2x + 6 = 0 → x = −3 → A ; 71/2 = 35,5 km/h → C. OK.
- Exercice 2 : AC² = 10² + 24² = 676 → AC = 26 m ; DE = 24 × 6/10 = 14,4 m ; contrôle
  AD² = 15,6² = 243,36 et AE² + DE² = 36 + 207,36 = 243,36 ; parcours = EB + BC + CD + DE
  = 16 + 24 + 41,6 + 14,4 = 96 m. OK.
- Exercice 3 : 6,7 + 7,5 + 7,7 = 21,9 ; 21,9/3 = 7,3 ; surfeuse 1 : 8,8 + 8,5 = 17,3 ; 17,3 > 14,6. OK.
- Exercice 4 : 19 × 2,5 = 47,5 cm ; 5 × 30,5 + 11 × 2,5 = 152,5 + 27,5 = 180 cm ;
  4 523 × 6,5 = 29 399,5 cm³ ; 29 399,5 / 1 000 = 29,3995 L → 29,4 L au dixième ;
  tableau : 70 kg, Intermédiaire → 29,40 L = volume du surfboard → adapté. OK.
- Exercice 5 : 180° − 60° = 120° ; 3 × 120° = 360°. OK.

## Conformité de forme (contrôle à la relecture)

- En-têtes exacts (`· Corrigé` / `· Corrigé guidé`), avertissement en italique, ligne de signature
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux corrigés.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé.
- Brut : aucune indication (`[!INDICATION]` etc.) ; guidé : au moins une `> [!INDICATION]` avant
  chaque `#### Solution` (22 questions), rappels de cours par exercice, blocs `[!METHODE]` /
  `[!PIEGE]` ajoutés seulement quand utiles ; taille du guidé ≈ 21,0 Ko pour ≈ 12,0 Ko de brut,
  soit ≈ 1,75 × (seuil demandé : 1,2 ×).
- LaTeX : aucune macro interdite (environnement align, newcommand, TikZ) ; matrices non utilisées ;
  une seule relation par bloc `$$…$$`, blocs `$$` par paires ; résultats finaux en `\boxed{…}` ;
  pas de caractère de contrôle (fichiers relus intégralement après écriture) ; UTF-8, français,
  sans emoji.
- Trois fichiers écrits dans
  `data/generated/corriges/_lot/dnb_professionnelle_mathematiques-septembre-polynesie-voie-professionnelle_2024/`,
  sans `meta.json`.

## Bilan de la relecture

- Erreurs majeures trouvées dans les corrigés : 0.
- Erreurs mineures trouvées dans les corrigés : 0.
- Questions non traitées : 0 (22/22).
- Limites héritées de la source (images non OCRisées : graphiques du QCM exercice 1 Q1, programmes
  Scratch et motifs exercice 5 Q2–Q3) documentées ci-dessus et signalées dans les deux corrigés ;
  aucune valeur inventée pour ces questions.
