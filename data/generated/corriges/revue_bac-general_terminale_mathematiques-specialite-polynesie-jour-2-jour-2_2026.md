# Bac général Terminale — Mathématiques (spécialité) — Polynésie jour 2, jour 2 2026 · Revue

## Périmètre

Les deux corrigés s’appuient sur les sept pages de `sujet.txt`, référence 26-MATJ2PO1. Les passages dont l’extraction altère la mise en page ont été vérifiés dans le PDF du dépôt. Les 35 questions et sous-questions sont traitées, dans l’ordre de l’énoncé.

## Limites du texte extrait

| Repère | Limite | Vérification dans le PDF |
| --- | --- | --- |
| Exercice 2, partie C, p. 5 | Le décalage des lignes dans le texte rend l’indentation de la fonction Python équivoque. | Les deux initialisations précèdent la boucle, les deux mises à jour en constituent le corps et `return n` vient après la boucle. |
| Exercice 3, p. 6 | L’extraction déforme la notation des vecteurs, du plan et du triangle. | Le PDF confirme en particulier le vecteur normal de coordonnées $(6\,;-2\,;13)$ et le triangle $AHE$ demandé en Q4.c. |
| Exercice 4, Q1, p. 7 | Le $2$ placé sur la ligne précédente rend l’exposant difficile à lire. | La fonction est $f(x)=xe^{x^2}$. |
| Exercice 4, Q5, p. 7 | Le texte donne les équations des courbes. Le contour de la zone grisée apparaît seulement dans la figure. | La figure montre la région bornée par les deux courbes entre leurs intersections. Les équations donnent les abscisses 0 et 3 ainsi que la hauteur $x(3-x)$. L’intégration donne l’aire exacte de $4{,}5$ unités d’aire. |

## Vérifications mathématiques

- **Exercice 1.** L’arbre de la partie A porte sur les élèves qui suivent la spécialité. La probabilité conditionnelle demandée en A.4 vaut environ $0{,}293$. En partie B, le seuil de probabilité $0{,}99$ impose au minimum 29 interrogations. Pour « au moins le quart », le seuil entier est 8 et la probabilité arrondie vaut $0{,}059$. En partie C, le complément de l’intervalle ouvert inclut ses bornes. Bienaymé-Tchebychev fournit le minorant $0{,}9694$.
- **Exercice 2.** Les calculs confirment $g(8{,}499)>0$ et $g(8{,}500)<0$. L’hérédité utilise la croissance de $f$ et la stabilité de $[4\,;10]$. La partie B s’appuie sur les propriétés de $f$ établies en A, dont l’unicité du point fixe explicitement visée en B.3. Le calcul des termes confirme que $u_{10}$ est sous $8{,}499$ et que $u_{11}$ dépasse ce seuil. Le seuil fourni à `alpha(8.6)` excède la limite de la suite.
- **Exercice 3.** La substitution dans l’équation de $(ABC)$ fixe l’unique paramètre de $E$ à 1. Le paramètre de $H$ vaut 2 et $\overrightarrow{AH}$ est orthogonal à la direction de la droite. Les côtés de l’angle droit mesurent $\sqrt 2$ et $\sqrt{38}$ unités de longueur, d’où une aire de $\sqrt{19}$ unités d’aire.
- **Exercice 4.** Les affirmations 1 à 3 sont vraies. La suite de l’affirmation 4 tend vers zéro et l’intégrale de l’affirmation 5 vaut $4{,}5$. Ces deux affirmations sont fausses.

## Retouches apportées

Les résultats du brut présent dans le lot ont été confirmés. La rédaction explicite le calcul de $HE$ en exercice 3, Q4.c, ainsi que le double encadrement pour appliquer le théorème des gendarmes en exercice 4, Q4. La solution de l’aire en Q5 identifie le domaine à partir de la figure du PDF local et calcule ses bornes à partir des équations.

## Contrôle de forme

La vérification locale confirme la présence d’une solution pour chacune des 35 questions dans les deux versions. Le guidé fournit 43 indications, toutes avant la solution correspondante, et mesure environ 2,18 fois la longueur du brut en caractères. Les 111 blocs mathématiques et les formules en ligne ont été validés avec KaTeX.
