# X M prime — Première composition de mathématiques 1987 · Revue

## Sources et limites

Le fichier **sujet.txt** a été lu en entier. La transcription mêle par endroits les deux pages d'une même planche et omet plusieurs formules. La lecture des quatre pages du **sujet.pdf** présent dans le même répertoire a rétabli l'ordre des questions et confirmé les expressions ci-dessous. L'épreuve ne comporte aucune figure à interpréter. Les deux corrigés ont été rédigés à partir de l'énoncé.

| Passage | Limite de la transcription | Lecture confirmée sur le scan |
|---|---|---|
| Préambule et I.1 | Le signe de l'exponentielle et l'ordre des indices sont peu lisibles. | Le coefficient de Fourier utilise $e^{-ip\theta}$. L'entrée de ligne $q$ et de colonne $p$ est $c_{p-q}$. |
| I.3.a et II.1.c | L'encadrement de la forme et l'exposant du déterminant sont disloqués. | Les deux bornes sont $m\|z\|^2$ et $M\|z\|^2$. La racine du déterminant est d'ordre $n+1$. |
| II.2 et III.1 | Les définitions de l'intégrale et des coefficients ne sont que partiellement lisibles. | L'intégrale $I(\rho)$ est prise sur une période entière sans normalisation. En III.1, $p_k$ est la somme des puissances spectrales multipliée par $(-1)^{k-1}/[k(n+1)]$. |
| III.2 et III.3.a | Les égalités de limites sont incomplètes. | Le membre intégral est la moyenne sur une période de la fonction composée avec $f$. |
| III.3.e | Les signes et les fractions sont déformés. | Le scan donne $a_0=a=1$ et $a_1=1/2$. Il donne aussi $b_1=0$ et $b=3/2$. |

## Relecture mathématique

- **Partie I.** La borne sur le nombre de zéros est atteinte pour chaque $n$, y compris $n=0$. La stricte positivité de la forme découle d'un intervalle où $f>0$. La stricte comparaison avec les deux bornes spectrales utilise séparément les poids $f-m$ et $M-f$.
- **Partie II.** Le développement du déterminant en taille deux confirme le signe du terme hors diagonale dans la récurrence. Les formules couvrent la racine double et le cas constant. L'identité pour $I(\rho)$ s'étend aux valeurs $\rho=\pm 1$ grâce à la convergence absolue des intégrales impropres.
- **Partie III.** La convergence des coefficients de la série est justifiée par récurrence avec une majoration de la queue indépendante de $n$. Pour les indicatrices, la finitude des antécédents des bornes donne la convergence des intégrales d'encadrement et explique le résultat pour les singletons.
- **Contrôle indépendant.** Une conjugaison diagonale rend les deux diagonales adjacentes réelles et égales à $r=\sqrt{a_1^2+b_1^2}$. Les vecteurs de composantes $\sin((q+1)k\pi/(n+2))$ donnent les valeurs propres $a_0+2r\cos(k\pi/(n+2))$. L'indice $k$ parcourt les $n+1$ premiers entiers strictement positifs. Dans le cas numérique, la proportion des angles échantillonnés entre $\pi/3$ et $\pi/2$ tend vers $1/6$, conformément à la solution par images réciproques.

## Contrôle de forme

Les deux versions couvrent les 22 questions et sous-questions dans l'ordre du sujet, avec la numérotation reprise dans chacune des trois parties. Le guidé contient 30 indications placées avant les solutions et mesure environ 1,85 fois la longueur du brut en caractères. La relecture a notamment précisé l'introduction de la somme de la série en III.1.a et déplacé le quantificateur de II.2.b dans le texte pour aérer le bloc. Les délimiteurs, le rendu KaTeX, la présence d'une seule relation principale par bloc et l'encodage sans caractères de contrôle hors sauts de ligne ont été vérifiés localement.
