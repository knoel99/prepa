# Revue — dnb_professionnelle_mathematiques-metropole-antilles-guyane_2025

Relecture du corrigé brut et du corrigé guidé de l'épreuve de mathématiques du DNB série
professionnelle, session 2025, groupement Métropole — Antilles-Guyane (sujet
`data/sources/annales/dnb_professionnelle_mathematiques-metropole-antilles-guyane_2025/sujet.txt`,
code 25PROMATMEAG1).

## Périmètre

- Gabarit appliqué : épreuve à questions (et non épreuve rédactionnelle) — 27 questions traitées
  dans l'ordre du sujet, numérotées Q1 à Q27 (exercice 1 : questions 1 à 5 → Q1–Q5 ; exercice 2 :
  questions 1.a, 1.b, 1.c, 2.a–2.e → Q6–Q13 ; exercice 3 : questions 1 à 5 → Q14–Q18 ; exercice 4 :
  questions 1 à 4 → Q19–Q22 ; exercice 5 : questions 1 à 5 → Q23–Q27), chacune avec sa section
  `#### Solution`.
- Questions non traitées : 0. Aucune question sautée.
- Fichiers produits : `corrige-brut_…`, `corrige-guide_…`, `revue_…` (pas de `meta.json`, selon la
  consigne du lot).

## Erreurs et limites de la source, et leur traitement

| # | Question | Nature | Gravité | Traitement dans le corrigé |
|---|---|---|---|---|
| 1 | Q1 (QCM ex. 1) | Fractions aplaties dans l'extraction : numérateurs 25, 25, 100, 100 au-dessus des dénominateurs 100, 100, 25, 25, avec les opérations 340 ×, 340 +, 340 ×, 340 +. Lecture retenue : $340 \times \frac{25}{100}$, $340 + \frac{25}{100}$, $340 \times \frac{100}{25}$, $340 + \frac{100}{25}$. Seule la première donne 25 % de 340 (85) ; les autres valent 340,25 ; 1 360 ; 344. | Faible (source) | Réponse $340 \times \frac{25}{100} = 85$, les trois autres propositions étant calculées ; la lecture des fractions est la seule cohérente avec « 25 % de 340 ». |
| 2 | Q2 (QCM ex. 1) | Exposant aplati : « 35 » lu pour $3^5$ (même artefact que le sujet 2026). En lecture littérale (35), aucune proposition ne convient ; en lecture « puissance », $3^5 = 243 = 3 \times 3 \times 3 \times 3 \times 3$. | Moyenne (source) | Interprétation en puissance retenue et signalée entre parenthèses dans le brut et le guidé ; valeurs des quatre propositions calculées (15, 15, −2, 243). Rien d'inventé. |
| 3 | Q3 (QCM ex. 1) | Tableau 2 × 2 aplati : lignes (19, 2) et (N, 6). Les deux lectures (lignes ou colonnes proportionnelles) donnent le même coefficient 3. | Faible | $N = 19 \times \frac{6}{2} = 57$, cohérent avec la proposition « N = 57 ». |
| 4 | Q9 (ex. 2, question 2.a) | Repère de l'annexe 2 en image non OCRisée (deux droites tracées). | Faible | Réponse déductible du texte : $f(0) = 0$ donc la droite passant par l'origine est $f$ ; l'autre droite, d'ordonnée à l'origine 49 (prix de la carte), est $g$. Méthode donnée, aucune valeur inventée. |
| 5 | Q14–Q15 (ex. 3) | Diagramme en barres partiellement lisible en texte : seules les étiquettes 55 (alignée sur la barre « Montagne ») et 35 (alignée sur « Campagne ») sont conservées ; les étiquettes des barres « Ville » et « Mer » ne sont pas dans la couche texte. | Moyenne (source) | Q15 : total = 200 (donné par l'énoncé de la question 2), avec Montagne = 55, Campagne = 35, donc Ville + Mer = 110 — démonstration posée comme somme des quatre barres. Q14 : la valeur de la barre « Ville » n'est pas déductible du texte seul ; méthode (lecture directe de la barre) donnée, limite signalée ici et dans les deux corrigés ; aucune valeur inventée. |
| 6 | Q17–Q18 (ex. 3) | Roue en image non OCRisée ; seul le texte « 8 secteurs de même mesure » est exploitable, avec 4 destinations (Ville, Montagne, Mer, Campagne) ; l'exemple montre un secteur « Campagne ». | Moyenne (source) | Lecture retenue : 8 secteurs de même mesure répartis en 4 destinations, soit 2 secteurs par destination → $P(\text{« Montagne »}) = \frac{2}{8} = \frac{1}{4} = 12{,}5\ \%$, et Elsa a tort ($P$ identique pour « Ville »). Méthode générale donnée ($P = \frac{n}{8}$) ; la répartition exacte des secteurs reste une lecture de la figure, signalée comme limite ici et dans les corrigés. |
| 7 | Q19 (ex. 4) | Valise en image ; seule la cote « 45 cm » est dans le texte (hauteur de la valise). | Faible | 45 cm < 48 cm (longueur minimale du bâton) → placement vertical impossible. Déductible du texte + figure. |
| 8 | Q23, Q25 (ex. 5) | Blocs Scratch en images non OCRisées : seuls les numéros de lignes 1 à 7 et le texte de l'énoncé sont disponibles. Le prix $p$ du kilogramme en cabine (ligne 5) n'est pas dans la couche texte. | Moyenne (source) |Réponses données sous forme littérale : prix du kg = nombre $p$ de la ligne 5 ; pour 17,50 kg, masse en trop = 2,50 kg et montant affiché = $2{,}50 \times p$ €. Aucune valeur numérique inventée pour $p$ ; limite signalée dans les deux corrigés. |
| 9 | Q26–Q27 (ex. 5) | Seuil et prix de la soute donnés dans le texte (23 kg, 10,70 €/kg) ; lignes à modifier déductibles de la structure (ligne 4 = masse en trop avec le seuil, ligne 5 = surcoût avec le prix, cf. questions 1 et 2 de l'exercice). | Faible | Lignes 4 et 5 ; lignes modifiées : masse en trop = masse − 23, surcoût = (masse en trop) × 10,70 ; pour 23 kg : 0 × 10,70 = 0 € (« plus de 23 kg » est strict). |

## Vérifications numériques indépendantes (recalculées à la relecture)

- Q1 : $340 \times \frac{25}{100} = 85$ ; $340 \times \frac{100}{25} = 340 \times 4 = 1\,360$ ; $340 + \frac{100}{25} = 344$. OK.
- Q2 : $3^5 = 243$ ; $3+3+3+3+3 = 15$ ; $3 \times 5 = 15$ ; $3 - 5 = -2$. OK.
- Q3 : $\frac{6}{2} = 3$ ; $19 \times 3 = 57$. OK.
- Q4 : $3^3 = 27$ cm³. OK.
- Q5 : $25x + 4 = 108 - x \Rightarrow 26x = 104 \Rightarrow x = 4$ ; vérification : $25 \times 4 + 4 = 104$ et $108 - 4 = 104$. OK.
- Q6 : $3 \times 80 = 240$ €. OK.
- Q7 : $1 - 0{,}30 = 0{,}70$ ; $80 \times 0{,}70 = 56$ €. OK.
- Q8 : $49 + 3 \times 56 = 49 + 168 = 217$ €. OK.
- Q10 : $g(x) = 56x + 49$ (coût fixe 49, coût variable 56x). OK.
- Q11–Q12 : $g(8) = 448 + 49 = 497$ ; prix pour 8 billets avec carte = 497 €. OK.
- Q13 : $80x = 56x + 49 \Rightarrow 24x = 49 \Rightarrow x = \frac{49}{24} \approx 2{,}0417$ ; $f(8) = 640 > g(8) = 497$ ; pour $x > 2{,}04$, $g(x) < f(x)$ (pentes 80 > 56) → carte avantageuse au-delà de 8 billets. OK.
- Q15 : $110 + 55 + 35 = 200$. OK.
- Q16 : $\frac{55}{200} = 0{,}275 = 27{,}5\ \%$. OK.
- Q17 : $\frac{2}{8} = 0{,}125 = 12{,}5\ \%$ (sous réserve de la lecture de la roue, voir tableau ci-dessus). OK.
- Q18 : $P(\text{« Montagne »}) = P(\text{« Ville »}) = \frac{1}{4}$ → Elsa a tort. OK.
- Q19 : $45 < 48$ → vertical impossible. OK.
- Q21 : $32^2 = 1\,024$ ; $45^2 = 2\,025$ ; somme $3\,049$ ; $\sqrt{3\,049} \approx 55{,}22$ → 55 cm à l'unité. OK.
- Q22 : $48 \leq 55$ → le bâton tient dans le fond. OK.
- Q24 : masse en trop = masse − 15. OK.
- Q25 : $17{,}50 - 15 = 2{,}50$ ; montant = $2{,}50 \times p$ (p lu sur la figure, non extrait). OK.
- Q27 : $23 - 23 = 0$ ; $0 \times 10{,}70 = 0$ €. OK.

## Conformité de forme (contrôle à la relecture)

- En-têtes exacts (`· Corrigé` / `· Corrigé guidé`), avertissement en italique, ligne de signature
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux corrigés.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé.
- 27 questions `### Q1` à `### Q27`, chacune suivie de `#### Solution`, dans le brut et le
  guidé ; repères du sujet (1.a, 2.e, …) rappelés dans les introductions d'exercice.
- Brut : aucune indication (`[!INDICATION]` etc.) ; guidé : au moins une `> [!INDICATION]` avant
  chaque `#### Solution` (27 questions), rappels de cours par exercice, blocs `[!METHODE]` /
  `[!PIEGE]` ajoutés quand utiles ; taille du guidé ≈ 21,9 Ko pour ≈ 12,2 Ko de brut, soit ≈ 1,8 ×
  (seuil demandé : 1,2 ×).
- LaTeX : aucune macro interdite (`\begin{align}`, `\newcommand`, TikZ) ; une seule relation par
  bloc `$$…$$`, blocs `$$` par paires ; résultats finaux en `\boxed{…}` ; pas de caractère de
  contrôle ; UTF-8, français, sans emoji.
- Trois fichiers écrits dans
  `data/generated/corriges/_lot/dnb_professionnelle_mathematiques-metropole-antilles-guyane_2025/`,
  sans `meta.json`.

## Bilan de la relecture

- Erreurs majeures trouvées dans les corrigés : 0.
- Erreurs mineures trouvées dans les corrigés : 0.
- Questions non traitées : 0 (27/27).
- Limites héritées de la source (images non OCRisées : fractions du QCM, repère ex. 2, roue et
  diagramme en barres ex. 3, valise ex. 4, blocs Scratch ex. 5 ; exposant aplati en Q2) documentées
  ci-dessus et signalées dans les deux corrigés ; pour ces questions, méthode donnée et réponse
  déductible du texte, aucune valeur inventée (en particulier : étiquette « Ville » du diagramme,
  répartition des 8 secteurs de la roue, prix du kg à la ligne 5 du programme Scratch).
