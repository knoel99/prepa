# Bac général Terminale — Mathématiques (spécialité) — Nouvelle-Calédonie sujet 2, jour 2 2023 · Revue du corrigé

## Périmètre

Corrigé original : aucune copie IA source n'existe pour cette épreuve. Cette revue consigne donc la relecture interne du brut et du guidé, rédigés directement à partir du sujet 23MATJ2NC1 (cinq pages, quatre exercices de cinq points).

Les deux versions traitent, dans l'ordre et la numérotation du sujet, les 23 questions numérotées (six dans chacun des exercices 1 à 3, cinq dans le QCM) et les 14 sous-questions repérées par une lettre. Aucune question n'est sautée. Le brut et le guidé contiennent chacun 23 sections `#### Solution`.

Aucun rapport de jury n'accompagne cette épreuve dans le dépôt. Le guidé ne contient donc aucun encadré `[!JURY]` ; les conseils de rédaction figurent dans des encadrés `[!METHODE]` et `[!PIEGE]`, sans attribution.

## Limites de l'extraction texte

Le fichier `sujet.txt` a perdu tous les caractères de la police mathématique : lettres des fonctions, des points et des variables, flèches des vecteurs, fractions, exposants, accolades des systèmes, ainsi que les huit propositions des questions 1 et 2 du QCM. L'énoncé complet a été restitué à partir de `sujet.pdf`, présent dans le même dossier et lu page par page. Aucun élément n'a été deviné.

| Passage | Perdu dans `sujet.txt` | Restitution d'après `sujet.pdf` |
|---|---|---|
| Exercice 1, repère | flèches des vecteurs de base | page 2 : repère (A ; AD, AB, AE), axe des abscisses porté par (AD) sur la figure |
| Exercice 1, Q2.c | formule du volume | page 2 : un tiers de l'aire de base fois la hauteur |
| Exercice 1, Q3 | coordonnées de n et équation du plan | page 2 : n(1 ; 2 ; 1) et x + 2y + z − 3 = 0 |
| Exercice 1, Q4–Q5 | système paramétrique et valeur de LG | page 2 : x = 1 + t, y = 1 + 2t, z = 1 + t ; LG = √6/6 |
| Exercice 2 | expressions de f, f′ et f″, second membre de Q4 | page 3 : f(x) = x e^(−x) ; second membre 367/1000 |
| Exercice 2, Q6 | notations et équation de la tangente | page 3 : notations T_a, H_a et g(a) ; équation y = ((1 − a)e^(−a))·x + a²e^(−a) |
| Exercice 3 | récurrence, fonction f, encadrement de Q4, définition de v_n, formule de Q6.c | page 4 ; le cadre Python était déjà lisible dans `sujet.txt` |
| Exercice 4, Q1–Q2 | lettres des événements et propositions | page 5 : Q1 a. 25/100, b. 25/75, c. 25/105, d. 75/105 ; Q2 a. 9/10, b. 1/8, c. 31/40, d. 5/36 |
| Exercice 4, Q3–Q5 | lettres b, t, p₁, p₂, x, n | page 5 : propositions identiques en Q3 et Q4 (bt ; 1 − bt ; b + t ; b + t − bt) ; Q5 : xⁿ ; (1 − x)ⁿ ; 1 − xⁿ ; 1 − (1 − x)ⁿ |

La figure de l'exercice 2 (courbe, tangente et segment représentant g(a)) et le schéma de l'exercice 4 (trajets par le bus ou le train) n'apportent aucune donnée supplémentaire : ils ne sont pas reproduits.

## Contrôles mathématiques

| Passage | Contrôle effectué |
|---|---|
| Exercice 1, Q1–Q3 | Coordonnées confrontées à la figure. Les points C, F et K vérifient l'équation du plan et les deux produits scalaires sont nuls. Avec les deux premiers vecteurs de base intervertis, n ne serait plus normal au plan : l'ordre retenu est bien celui de l'énoncé. |
| Exercice 1, Q2.c | Volume 1/12 recalculé comme produit des trois arêtes orthogonales issues de G (1, 1 et 1/2) divisé par 6, puis par la distance de K au plan d'équation y = 1. |
| Exercice 1, Q5 | Paramètre t = −1/6 ; L vérifie l'équation du plan ; LG retrouvé comme produit de |t| par la norme √6 de n. |
| Exercice 1, Q6 | Aire √6/4 recoupée par un calcul direct : triangle isocèle en K, base CF = √2, côtés √5/2, hauteur KM = √3/2 avec M milieu de [CF]. |
| Exercice 2, Q2–Q5 | Dérivées recalculées ; f″ retrouvée en dérivant f′. Comparaison e^(−1) ≈ 0,36788 > 0,367. Valeurs f(0,93) ≈ 0,36693, f(0,94) ≈ 0,36719, f(1,07) ≈ 0,36702, f(1,08) ≈ 0,36676 : solutions voisines de 0,9324 et 1,0708. |
| Exercice 2, Q6 | Développement de la tangente refait. Identités g(a) = f(a) − a f′(a) et g′(a) = −a f″(a) vérifiées sur l'expression de g ; maximum g(2) = 4e^(−2) ≈ 0,541. |
| Exercice 3 | Termes u₁ = −4/3, u₂ = −8/5 et u₃ = −12/7 conformes à la formule explicite. f(−2) = −2 ; −2 est l'unique point fixe (racine double). Fonction Python déroulée à la main pour n = 0, 1 et 2. Seuil 10⁻³ atteint au rang 1000. |
| Exercice 4 | Réponses b, c, d, b, d. Q2 recoupée par l'événement contraire (45 garçons au basket) ; Q3 recoupée par 1 − (1 − b)(1 − t) ; Q4 distinguée de 1 − p₁, absent des propositions. |

## Erreurs relevées et corrections

Sans copie source, il n'y a pas d'erreur héritée à corriger. La relecture interne n'a relevé aucune erreur mathématique dans les versions finales.

Les points de vigilance du sujet sont traités explicitement dans les deux corrigés :

- l'ordre des vecteurs du repère, qui n'est pas alphabétique (exercice 1) ;
- la justification de la hauteur KG par deux droites sécantes du plan de base (exercice 1, Q2.c) ;
- la proximité de 367/1000 et du maximum e^(−1) (exercice 2, Q4) ;
- le passage du signe de g′ au maximum, puis au point d'inflexion (exercice 2, Q6.c) ;
- l'appartenance des termes à l'intervalle de croissance de f avant de leur appliquer f (exercice 3, Q4).

| Bilan | Nombre |
|---|---|
| Erreurs majeures | 0 |
| Erreurs mineures | 0 |
| Questions non traitées | 0 |
