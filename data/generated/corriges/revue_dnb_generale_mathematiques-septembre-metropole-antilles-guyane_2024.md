# DNB Générale — Mathématiques (septembre) — Métropole — Antilles-Guyane 2024 · Revue

## Périmètre de la relecture

Le texte de l'épreuve 24GENMATMEAG3 (session de septembre 2024, sujet commun Métropole — Antilles-Guyane) a été lu intégralement : 7 pages, cinq exercices de 20 points, soit **26 questions traitées** dans chacun des deux corrigés (exercice 1 : Q1 à Q5 ; exercice 2 : Q1a, Q1b, Q2, Q3a, Q3b, Q4 ; exercice 3 : Q1a, Q1b, Q1c, Q2, Q3 ; exercice 4 : Q1, Q2a, Q2b, Q3a, Q3b ; exercice 5 : Q1a, Q1b, Q1c, Q2, Q3), avec sous-questions en a/b. Le PDF du dossier source (`sujet.pdf`) est un fichier binaire non lisible avec les outils de lecture disponibles ; les vérifications ont donc été faites sur le texte extrait (`sujet.txt`), les figures étant des images. Les deux corrigés suivent la numérotation de l'énoncé et couvrent l'ensemble des questions, dans l'ordre.

## Limites du texte et traitement dans le corrigé

| Repère | Limite de l'extrait texte | Traitement dans le corrigé |
| --- | --- | --- |
| Exercice 2, figure p. 3 | Schéma du champ (positions de E, D, G, F) en image | Toutes les données utiles sont dans le texte (AB = 200 m, BC = 150 m, BE = 12 m, 5 passages, bandes parallèles à (AB)) : questions 1 à 4 entièrement résolues. Cohérence recoupée : aire de ABGF = $\frac{(200+120)}{2} \times 60 = 9\,600$ m², exactement la surface donnée par l'énoncé pour Q3b. |
| Exercice 3, Q3 (p. 4) | Schéma en coupe du hangar en image ; les longueurs OL, LV, OV ne figurent pas en texte | Méthode donnée : rapport trigonométrique de l'angle $\widehat{OLV}$ dans le triangle rectangle de la coupe, angle en degrés par arctan/arccos (calculatrice en mode degré), comparaison à l'intervalle [30° ; 35°] et règle de conclusion oui/non. Aucune valeur numérique inventée. |
| Exercice 4, Q2 (p. 5) | Tableau du tableur en image | Les entiers de −4 à 4 et les quatre formules proposées sont dans le texte ; formule retenue `=B1*B1+10*B1+16` (références relatives, cellule au-dessus de B2). Pour Q2b, le tableau des images a été reconstruit par le calcul (f(x) = x² + 10x + 16 sur −4…4), ce qui est équivalent à la lecture du tableau. |
| Exercice 5, figure et Q2 (p. 6) | Figure du quadrilatère et listing du bloc « Motif » en images | Configuration déduite du texte (deux triangles équilatéraux de côté 5 cm partageant [AC]) : losange, $\widehat{BCD} = 120°$. Échelle 10 pas = 1 cm et côté 5 cm donnent 50 pas ; angles de rotation 60° ou 120° (angle extérieur = 180° − angle intérieur). L'affectation exacte aux lignes 5 et 6 n'est pas affirmée, le listing étant une image. |
| Exercice 5, Q3 (p. 7) | Programmes A, B, C et figures 1, 2, 3 en images | Méthode donnée : « répéter n fois (avancer de L pas ; tourner de a degrés) » trace un polygone de n côtés de L/10 cm, avec n × a = 360° (triangle équilatéral n = 3, a = 120° ; carré n = 4, a = 90° ; hexagone n = 6, a = 60°). La correspondance programme ↔ figure n'est pas inventée. |

## Vérifications mathématiques

- **Exercice 1.** Q1 : 260 = 2 × 130 = 2² × 65 = 2² × 5 × 13 ; 4 n'est pas premier → affirmation **fausse**. Q2 : P(rouge) = 8/15 et P(C) = 3/5 = 9/15, donc 8/15 < 9/15 → affirmation **fausse**. Q3 : 7x + 5 = 2x − 2 ⟺ 5x = −7 ⟺ x = −7/5 = −1,4 → **vraie**. Q4 : cylindre de rayon 0,95 cm et hauteur 2 cm, V = 1,805π ≈ 5,67 cm³, arrondi à l'unité 6 cm³ → **vraie**. Q5 : 5 m/s = 18 km/h > 17 km/h → **vraie**.
- **Exercice 2.** Q1a : 5 × 12 = 60 m. Q1b : 150 − 60 = 90 m. Q2 : Thalès $\frac{CG}{CB} = \frac{GF}{AB}$ → GF = 200 × 90/150 = 120 m. Q3a : triangle rectangle en G, aire = 90 × 120 / 2 = 5 400 m². Q3b : 80 × 5400/9600 = 80 × 9/16 = 45 min. Q4 : AC = √(200² + 150²) = √62 500 = 250 m ; périmètre = 200 + 150 + 250 = 600 m.
- **Exercice 3.** Q1a : maximum 405 kWh le samedi. Q1b : étendue = 405 − 322 = 83 kWh. Q1c : somme = 2 569 kWh, moyenne = 2 569/7 = 367 kWh exactement. Q2 : 0,15 × 2 569 = 385,35 kWh ; gain = 385,35 × 0,08 = 30,828 € ≈ 30,83 €. Q3 : méthode de l'angle $\widehat{OLV}$ (figure image, voir tableau ci-dessus).
- **Exercice 4.** Q1 : f(6) = 36 + 60 + 16 = 112. Q2a : `=B1*B1+10*B1+16`. Q2b : f(−2) = 4 − 20 + 16 = 0 → antécédent −2. Q3a : (x+2)(x+8) = x² + 10x + 16. Q3b : produit nul → x = −8 (autre antécédent).
- **Exercice 5.** Q1b : AB = BC = CD = DA = 5 cm → losange. Q1c : $\widehat{BCD} = \widehat{BCA} + \widehat{ACD} = 60° + 60° = 120°$. Q2 : 5 cm × 10 = 50 pas ; rotations de 60° ou 120° selon les sommets. Q3 : méthode polygone régulier (programmes/figures en images, voir tableau ci-dessus).

## Vérifications de forme

- En-tête conforme dans les deux corrigés : titre `# DNB Générale — Mathématiques (septembre) — Métropole — Antilles-Guyane 2024 · Corrigé` (resp. `· Corrigé guidé`), ligne d'avertissement en italique `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ; chaque question en `### Q…` suivie d'une `#### Solution` ; 26 questions traitées dans chaque corrigé, dans l'ordre de l'énoncé (titres d'exercices en `## Exercice N (20 points) — …`).
- Dans le guidé, au moins un bloc `> [!INDICATION]` avant chacune des 26 solutions (1 à 2 indications graduées par question), rappels de cours en tête de chaque exercice, encadrés `[!METHODE]` et `[!PIEGE]` ciblant les pièges identifiés ; aucune indication ne contient le résultat. Zéro bloc `[!INDICATION]` dans le brut.
- Tailles : brut = 16 812 octets, guidé = 29 683 octets, rapport ≈ 1,77 (minimum exigé 1,2 ; plage visée 1,5 à 2).
- Formules en blocs `$$…$$` appairés, **une seule relation par bloc**, résultats mis en évidence par `\boxed{…}` ; aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ, pas de matrice ; aucun caractère de contrôle ; UTF-8, français soigné, sans emoji.
- Aucune valeur graphique inventée pour les questions sur images (exercice 3 Q3, exercice 5 Q2 et Q3) : méthode donnée, réponses déductibles du texte indiquées, limites signalées ci-dessus, conformément à la règle.

## Verdict

Aucun défaut bloquant ni erreur de fond relevés après relecture des deux versions. Les 26 questions sont traitées ; les résultats numériques ont été recalculés indépendamment et sont cohérents ; les limites de la source (figures images) sont traitées par la méthode avec les seules réponses déductibles du texte.
