# Bac général Terminale — Mathématiques (spécialité) (mars) — Centres étrangers groupe I sujet 1, jour 1 2023 · Revue

## Périmètre

Relecture des deux corrigés à partir des sept pages du sujet 23-MATJ1G11. La numérotation reprend celle de chaque exercice et de chaque partie. Les 28 réponses, sous-questions lettrées comprises, couvrent les cinq items du QCM, les douze demandes sur les trottinettes, les huit demandes de géométrie et les trois affirmations sur la population. [Extraction texte](../../../../sources/annales/bac-general_terminale_mathematiques-specialite-mars-centres-etrangers-groupe-i-sujet-1-jour-1_2023/sujet.txt) · [PDF local](../../../../sources/annales/bac-general_terminale_mathematiques-specialite-mars-centres-etrangers-groupe-i-sujet-1-jour-1_2023/sujet.pdf)

## Limites de l’extraction texte

| Repère | Limite constatée | Traitement dans les corrigés |
| --- | --- | --- |
| Exercice 1, Q1, p. 2 | L’extraction aplatit les exposants de $2^n$ et $5^n$. Une lecture sous forme de produits par $n$ change la limite. | Les puissances sont confirmées sur le PDF. La division par $5^n$ donne la limite zéro et la réponse c). |
| Exercice 1, Q3, p. 2 | Les flèches du tableau de variations sont perdues. | Le PDF confirme la croissance de $h$ et la valeur $h(1)=0$. Le signe de $h$ donne ensuite les variations de $H$. |
| Exercice 1, Q4, p. 3 | Les quatre scripts du QCM sont absents du texte. | Les scripts sont lisibles dans le PDF local. Les deux versions justifient d) à partir de l’encadrement de la racine et signalent le cas où le code atteint le retour avant son premier tour de boucle. |
| Exercice 1, Q5, p. 3 | L’extraction confond les fractions, les puissances et les coefficients binomiaux des propositions. | Le PDF confirme que la proposition d) contient bien $\binom{3}{2}$. Le calcul de la probabilité repose sur les trois placements possibles de la boule bleue. |
| Exercice 2, partie A, Q2, p. 4 | L’arbre pondéré disparaît dans le texte. | L’arborescence est donnée en texte dans les deux versions. Les poids se déduisent des données de transition et des événements complémentaires. La disposition des branches est vérifiée dans le PDF. |
| Exercice 3, p. 6 | La figure du prisme est absente et la mise en page des vecteurs et fractions est altérée. | Les arêtes latérales et les échelles du repère sont vérifiées dans le PDF. Toutes les coordonnées sont calculées à partir des relations vectorielles. |
| Exercice 4, p. 7 | La position de l’exposant quadratique est altérée. | Le PDF confirme que l’exposant de la seconde exponentielle est $-0{,}5t^2+t+2$. |

## Cas limite du QCM

L’exercice 1, Q4 demande une approximation sur un intervalle initial $[a\,;\,b]$ avec $a<b$. Dans la proposition d), le milieu est défini dans la boucle, puis renvoyé à la sortie. Considérons les bornes $a=0$ et $b=0{,}0005$ et la fonction $f(x)=x-0{,}00025$. La racine est bien dans l’intervalle, mais la boucle est sautée et le retour utilise une variable locale encore indéfinie.

Si la largeur initiale atteint au moins $0{,}001$, d) conserve la racine et atteint la précision voulue. Le guidé donne le code corrigé avec retour du milieu des bornes finales.

## Vérifications mathématiques

- **QCM.** Les lettres vérifiées sont c), b), a), d) et d), dans l’ordre. La quatrième appelle la réserve ci-dessus.
- **Trottinettes.** Les transitions donnent $p_2=0{,}85$, une borne inférieure de $0{,}8$ à chaque rang et une convergence vers cette borne. L’annonce de fiabilité est formulée comme une probabilité au contrôle. Pour les lots, la somme binomiale inclut le cas $X=10$ et donne environ $0{,}93895$. L’espérance est interprétée comme une moyenne par lot.
- **Prisme.** La substitution de $L$ dans l’équation du plan donne zéro. Le vecteur $\overrightarrow{HL}$ est un multiple de $\vec n$. Les côtés issus de $I$ sont orthogonaux et donnent une aire de base de $4\sqrt3$. Avec la hauteur $8\sqrt3/3$, le volume est de $32/3$ unités de volume.
- **Population.** Les trois affirmations sont respectivement fausse, fausse et vraie. Le seuil de $21\,000$ se compare à $21$ dans l’unité du modèle. Les évaluations aux instants $0$, $1$ et $2$ encadrent le seuil de $10\,000$ de part et d’autre du minimum. La stricte monotonie sur chaque branche exclut tout passage supplémentaire.
