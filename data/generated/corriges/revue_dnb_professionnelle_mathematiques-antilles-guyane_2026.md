# Revue — dnb_professionnelle_mathematiques-antilles-guyane_2026

Relecture du corrigé brut et du corrigé guidé de l'épreuve de mathématiques du DNB série
professionnelle, session 2026 Antilles, Guyane (sujet `data/sources/annales/
dnb_professionnelle_mathematiques-antilles-guyane_2026/sujet.txt`, code 26PROMATAG1).

## Périmètre

- Gabarit appliqué : épreuve à questions (et non épreuve rédactionnelle) — 27 questions traitées
  dans l'ordre du sujet, numérotées Q1 à Q27 (partie 1 : questions 1 à 9 ; partie 2 : exercice 1
  questions 1 à 3 → Q10–Q12, exercice 2 questions 1 à 4 → Q13–Q16, exercice 3 questions 1 à 9 →
  Q17–Q25, exercice 4 questions 1 à 2 → Q26–Q27), chacune avec sa section `#### Solution`.
- Questions non traitées : 0. Aucune question sautée.
- Fichiers produits : `corrige-brut_…`, `corrige-guide_…`, `revue_…` (pas de `meta.json`, selon la
  consigne du lot).

## Erreurs et limites de la source, et leur traitement

| # | Question | Nature | Gravité | Traitement dans le corrigé |
|---|---|---|---|---|
| 1 | Q1 | Extraction texte aplatie : « 3 × 45 » lu pour $3 \times 4^5$ (exposant perdu). En lecture littérale (3 × 45 = 135), aucune des propositions A–D ne convient, ce qui rend le QCM incohérent ; en lecture « puissance », la réponse B ($3 \times 4^5 = 3\,072$) est la seule exacte (A et C valent 60, D vaut 1 875). | Moyenne (source) | Corrigé en interprétant la question comme portant sur $3 \times 4^5$, réponse B ; la lecture retenue est signalée entre parenthèses dans le brut et le guidé. Rien d'inventé : les valeurs des quatre propositions sont calculées. |
| 2 | Q7 | Schémas du carreau et de la surface à carreler en images non OCRisées. | Faible | Dimensions textuelles de l'énoncé (10 cm × 10 cm ; 80 cm × 90 cm) → calcul déductible : $\frac{80 \times 90}{10 \times 10} = 72$ carreaux. |
| 3 | Q10–Q12 (exercice 1) | Schéma du panneau de basket en image non OCRisée. | Faible | Triangle rectangle en O déduit de l'énoncé (panneau vertical, sol horizontal) ; $OE = \sqrt{3{,}30^2 - 3{,}05^2} \approx 1{,}26$ m ; $\widehat{OEP} = 90° - 22{,}4° = 67{,}6°$, valeur confirmée par $\sin(\widehat{OEP}) = 3{,}05/3{,}30$ ; 67,6° ∉ [73° ; 77°] → condition non respectée. Méthode et réponse déductibles, rien d'inventé. |
| 4 | Q15 (exercice 2, annexe 1) | Diagramme circulaire en image non OCRisée (légende à compléter). | Faible | Légende déduite des pourcentages calculés sur 288 : France ≈ 4,2 %, Europe hors France ≈ 69,4 %, Amérique du Nord ≈ 11,1 %, autres continents ≈ 15,3 % ; appariement des secteurs par ordre décroissant de pourcentage. |
| 5 | Q21–Q22 (exercice 3, annexe 2) | Repère graphique en image non OCRisée (points à placer, droites à tracer, intersection à lire). | Faible | Méthode donnée (abscisse = nombre de matchs, ordonnée = prix) ; points B(5 ; 100) et C(12 ; 240) déduits du tableau Q20, droite $D_1$ d'équation $y = 20x$, intersection lue $(10 ; 200)$ et confirmée par le calcul exact de Q23 ($x = 10$, $y = 200$). |

## Vérifications numériques indépendantes (recalculées à la relecture)

- Q1 : $4^5 = 1024$, $3 \times 1024 = 3\,072$ ; A = 60, C = 60, D = $3 \times 625 = 1\,875$. OK.
- Q2 : $1{,}2 \times 10^6 = 1\,200\,000$. OK.
- Q3 : $11+10+16+9+20 = 66$, $66/5 = 13{,}2$. OK.
- Q4 : 11 valeurs rangées, médiane = 6e = 1,89 m. OK.
- Q5 : 20/4 = 5. OK. Q6 : 240/3 = 80 km/h. OK.
- Q7 : $80 \times 90 = 7\,200$ cm², carreau = 100 cm², 7 200/100 = 72. OK.
- Q8 : 2,50 m = 250 cm, 250 − 170 = 80 cm = 0,80 m. OK.
- Q9 : $20 \times 1{,}4 = 28$ €. OK.
- Q11 : $3{,}30^2 = 10{,}89$ ; $3{,}05^2 = 9{,}3025$ ; différence 1,5875 ; $\sqrt{1{,}5875} \approx 1{,}26$ m. OK.
- Q12 : $90° - 22{,}4° = 67{,}6°$ ; $\arcsin(3{,}05/3{,}30) \approx 67{,}6°$ ; hors [73° ; 77°]. OK.
- Q13 : $4 \times 6 \times 12 = 288$. OK.
- Q14 : $12 + 200 + 44 = 256$ ; $288 - 256 = 32$. OK.
- Q15 : 12/288 ≈ 4,2 % ; 200/288 ≈ 69,4 % ; 32/288 ≈ 11,1 % ; 44/288 ≈ 15,3 % (somme ≈ 100 %). OK.
- Q16 : quart de 288 = 72 ; 32 ≠ 72 → tort. OK.
- Q17–Q18 : $5 \times 20 = 100$ ; $80 + 60 = 140$. OK. Q19 : B. OK.
- Q20 : 60 / 100 / 240 €. OK.
- Q22–Q23 : $20x = 12x + 80$ → $8x = 80$ → $x = 10$, $y = 200$ ; intersection $(10 ; 200)$ cohérente avec la lecture graphique. OK.
- Q25 : $20x < 12x + 80 \iff x < 10$. OK.
- Q26 : gagnants = 500 − 470 = 30 = 1+4+10+15 ; 30/500 = 0,06 = 6 %. OK.
- Q27 : recette 2 000 € ; lots = 200 + 320 + 250 + 300 = 1 070 € ; bénéfice = 930 € ≥ 800 € → objectif atteint. OK.

## Conformité de forme (contrôle à la relecture)

- En-têtes exacts (`· Corrigé` / `· Corrigé guidé`), avertissement en italique, ligne de signature
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux corrigés.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé.
- Brut : aucune indication (`[!INDICATION]` etc.) ; guidé : au moins une `> [!INDICATION]` avant
  chaque `#### Solution` (27 questions), rappels de cours par partie/exercice, blocs
  `[!METHODE]` / `[!PIEGE]` ajoutés seulement quand utiles ; taille du guidé ≈ 21,3 Ko pour
  ≈ 11,0 Ko de brut, soit ≈ 1,9 × (seuil demandé : 1,2 ×).
- LaTeX : aucune macro interdite (`\begin{align}`, `\newcommand`, TikZ) ; une seule relation par
  bloc `$$…$$`, blocs `$$` par paires ; résultats finaux en `\boxed{…}` ; pas de caractère de
  contrôle ; UTF-8, français, sans emoji.
- Trois fichiers écrits dans `data/generated/corriges/_lot/dnb_professionnelle_mathematiques-antilles-guyane_2026/`,
  sans `meta.json`.

## Bilan de la relecture

- Erreurs majeures trouvées dans les corrigés : 0.
- Erreurs mineures trouvées dans les corrigés : 0.
- Questions non traitées : 0 (27/27).
- Limites héritées de la source (images non OCRisées, exposant aplati en Q1) documentées ci-dessus
  et signalées dans les deux corrigés ; aucune valeur inventée pour ces questions.
