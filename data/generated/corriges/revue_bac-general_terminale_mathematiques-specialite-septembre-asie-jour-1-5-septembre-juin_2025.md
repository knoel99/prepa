# Revue — Bac général Terminale — Mathématiques (spécialité) (septembre) — Asie jour 1 5 septembre juin 2025

## Périmètre

La rédaction originale s’appuie sur la lecture intégrale des six pages de `sujet.txt` (épreuve 25-MATPE4). Les pages 2 à 6 de `sujet.pdf`, présent dans le même dossier, ont servi à vérifier les notations et les figures. La revue compare les deux corrigés au sujet dans l’ordre des exercices.

Les deux versions couvrent 35 questions et sous-questions. L’exercice 1 en compte 5, l’exercice 2 en compte 11 et l’exercice 3 en compte 8. L’exercice 4 se répartit en 3 questions en partie A, 5 en partie B et 3 en partie C.

## Limites de l’extraction et vérifications dans le PDF local

| Page | Élément altéré ou absent du texte | Vérification et traitement |
|---|---|---|
| 2 | Exposants, symbole de dérivée et fractions de l’affirmation 5 | Le PDF confirme $f(x)=x\mathrm e^{-2x}$ et l’aire annoncée $\frac14-\frac{3\mathrm e^{-2}}4$. |
| 3 | Dessin du cube et fractions des coordonnées | Le PDF confirme le repère et les coordonnées annoncées pour $S$, $K$ et $L$. Les coordonnées des sommets se déduisent des arêtes qui donnent les axes, et les coordonnées de $S$ et $L$ sont recalculées dans les deux versions. |
| 4 | Fraction pour la probabilité d’une bonne réponse | Le PDF confirme $\frac14$, valeur également déductible du choix uniforme parmi quatre propositions. |
| 5 | Arbre de l’exercice 4, partie A | L’arbre vérifié dans le PDF part de $A_1$. Les six probabilités sont déduites de la règle de transition et du complément à 1, puis présentées dans un tableau de branches. |
| 6 | Arbre de l’exercice 4, partie B, et barres de complément de la partie C | Le tableau de la partie B repart des poids $p_n$ et $1-p_n$. En partie C, le PDF confirme que $x$ est le poids de la transition de $\overline{A_n}$ vers $A_{n+1}$ et de celle de $A_n$ vers $\overline{A_{n+1}}$. |

## Contrôles mathématiques

- **Exercice 1.** Les affirmations 1, 2, 4 et 5 sont vraies. L’affirmation 3 est fausse puisque $f''(x)=4(x-1)\mathrm e^{-2x}$ est strictement négative avant $1$. L’unicité demandée en Q4 s’appuie sur le signe de $f$ pour les abscisses positives ou nulles et la stricte croissance pour les abscisses négatives. La dérivation de la primitive redonne $f$ en Q5.
- **Exercice 2.** Les paramètres d’intersection sont vérifiés par substitution. Le point $S$ appartient aux deux médianes et $L$ appartient au plan du triangle. Les trois distances au point $L$ valent $\frac{\sqrt3}{2}$. L’angle droit en $B$ et la relation $\overrightarrow{BS}=\frac23\overrightarrow{BL}$ vérifient l’identification de l’orthocentre et l’alignement.
- **Exercice 3.** Le modèle utilise des choix indépendants pour les dix réponses au hasard. La probabilité exacte $P(X=5)=\frac{15\,309}{262\,144}$ s’arrondit à $0{,}0584$. La probabilité $P(Y\le 0)=\frac{203\,391}{262\,144}$ s’arrondit à $0{,}78$. La note passe de $-0{,}5$ à $1$ entre trois et quatre bonnes réponses. L’espérance de la note vaut $-1{,}25$.
- **Exercice 4.** Le calcul donne $p_3=0{,}58$ et $P_{A_3}(A_2)=\frac9{58}$, soit $0{,}16$ au centième. Dans les parties B et C, le poids initial de la branche vers $\overline{A_1}$ est nul, donc le chemin correspondant contribue pour zéro au calcul au rang 1. En partie C, le facteur d’exposant zéro dans la formule de $p_1$ vaut 1 par convention. Pour $x=\frac12$, la récurrence donne $p_n=\frac12$ dès le rang 2. Dans les deux parties, la limite est $\frac12$.
