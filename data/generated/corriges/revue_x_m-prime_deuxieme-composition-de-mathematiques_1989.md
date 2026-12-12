# X M prime — Deuxième composition de mathématiques 1989 · Revue du corrigé

## Sources et couverture

Rédaction originale à partir des trois pages de l’énoncé. Le texte OCR a été lu en entier puis confronté au PDF du même dossier. Le répertoire de l’épreuve contient le sujet sans rapport de jury. La revue porte sur les deux corrigés rédigés pour ce lot.

Les 16 questions principales et toutes leurs sous-questions sont traitées. Les deux corrigés gardent les titres et l’ordre de l’épreuve. La numérotation continue associe Q1–Q2 aux préliminaires, Q3–Q6 à I.1–I.4, Q7–Q10 à II.1–II.4 et Q11–Q16 à III.1–III.6. Les lettres des sous-questions sont conservées.

## Passages rétablis à partir du fac-similé

| Repère | Limite du texte OCR et lecture retenue |
| --- | --- |
| Préambule et I.3–I.4 | L’équation imprimée, absente de l’extraction, est $f'(x)=f(\lambda x)$. I.3 compare $f(x)$ à $x^\alpha$ et à $e^{\beta x}$. I.4 porte sur $f(x)-f(x/\lambda)$. |
| II.1, II.3.d et II.4.a | Le facteur exponentiel a pour exposant l’inverse du produit $(x-a)(x-\lambda a)$. L’intervalle de $A_n$ est $[\lambda^{n+1}a,\lambda^n a]$ et la seconde suite est $\sqrt[n]{A_n}$. La dérivée de II.4.a est $g''$ et le seuil est $\lambda^{-3}a$. |
| III.2–III.4 | Le produit de III.2.a va de $p=0$ à $p=n$, avec $K=1-\lambda^{-1}$. La formule disparue dans III.4 est $\psi(x)=\int_x^{\lambda a}\varphi(t)\,dt$. |
| III.5 | La normalisation porte sur l’intégrale de $\varphi$ sur $[1/2,1]$. L’intégrale demandée en III.5.b est celle de $\psi$ sur ce segment. La pente demandée en III.5.c est celle en $x=1/4$. |

Il n’y a pas de figure source à interpréter. Le tracé demandé en III.5.c est présenté en croquis qualitatif dans le Markdown, avec un tableau des points exacts et des arcs. Le cercle ouvert marque la limite en zéro, hors du domaine du tracé demandé. L’encadrement qui suit est obtenu par intégration et ne dépend pas du croquis.

## Vérifications mathématiques

- **I.1–I.2.** La preuve distingue le contrôle du reste de Taylor, la vérification de l’équation sur la somme et la convergence normale des séries obtenues en dérivant par rapport à $\lambda$.
- **I.4 et III.1.** Les inégalités d’abscisses sont vérifiées dans chaque régime avant d’utiliser la monotonie sur $[x,\lambda x]$.
- **II.2 et III.4.** Les valeurs et les dérivées latérales coïncident au premier raccord. Les calculs de dérivation ou d’intégration propagent cette compatibilité à chaque nœud.
- **II.3–II.4.** L’accumulation de zéros fixe une éventuelle limite. L’équation exclut ensuite cette limite et donne la divergence de $A_n$ et de sa racine $n$-ième. La croissance de $g''$ est au sens large sur l’intervalle demandé.
- **III.5.** La symétrie centrale donne l’intégrale de $\psi$ égale à $1/4$. Le calcul de $h_1(1/4)$ donne $7/8$. L’annulation de $h_1''$ en $1/2$ s’accompagne de la même concavité de chaque côté. L’encadrement de $h_1(0)$ a une largeur de $0{,}075$. La tangente en zéro coupe l’axe des abscisses en $(-1,0)$.
- **III.6.** Le raccordement utilise l’égalité des limites en zéro et le théorème des accroissements finis pour établir l’équation en ce point. Pour la non-analyticité, une valeur initiale non nulle donne un rayon de convergence nul. Une valeur initiale nulle conduit, si la solution est analytique, à une annulation locale qui se propage à tout $\mathbb R$.
