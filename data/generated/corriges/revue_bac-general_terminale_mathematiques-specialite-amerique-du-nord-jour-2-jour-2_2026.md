# Revue — Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord jour 2, jour 2 2026

## Périmètre

Rédaction originale à partir des sept pages du sujet 26-MATJ2AN1. Les deux corrigés reprennent les repères du sujet dans chaque exercice et chaque partie.

| Exercice | Partie ou repères | Réponses dans chaque version |
| --- | --- | ---: |
| 1 | A, de 1 à 2.c. B, de 1.a à 2.c. | 10 |
| 2 | A, de 1 à 2.b. B, de 1 à 3.c. C, de 1 à 3. | 11 |
| 3 | De 1 à 4.c. | 10 |
| 4 | De 1 à 5.d. | 12 |
| **Total** | | **43** |

## Limites de l’extraction texte

- **Exercice 1, partie A, Q1, page 2.** L’arbre est absent de l’extraction texte. Le PDF du dépôt permet de vérifier sa structure et l’emplacement des quatre pointillés. Les pondérations se déduisent des proportions données et des probabilités complémentaires. Les solutions représentent l’arbre en texte et calculent les deux poids issus de $B$ aux questions suivantes.
- **Notations et valeurs tronquées.** Le PDF du dépôt permet de rétablir les indices et les inégalités de l’exercice 1, la racine dans la définition de $f$ et les carrés dans $S_n$ à l’exercice 2. Il confirme que Q3 de la partie C porte sur $S_n/n^2$. Il permet aussi de lire l’ordonnée négative de $B$, les trois fractions de $H$ et la valeur de l’aire d’$ABC$ à l’exercice 3, ainsi que les exposants, les signes et les bornes des intégrales à l’exercice 4.

## Coquille dans l’énoncé

**Exercice 4, Q5.b, page 7.** Le PDF imprime un signe moins devant $\int_1^a x\ln x\,\mathrm{d}x$. L’intégration par parties donne un signe moins si l’on conserve les bornes initiales. L’inversion des bornes transforme ce signe en signe plus.

$$
\int_a^1 f(x)\,\mathrm{d}x=-\frac{a^2}{2}(\ln a)^2+\int_1^a x\ln x\,\mathrm{d}x.
$$

Pour $a\in ]0\,;1[$, l’intégrale de gauche est strictement positive. Avec le signe imprimé, le membre de droite serait strictement négatif. Les deux corrigés établissent l’identité correcte, qui conduit à la formule demandée en Q5.c puis à la limite $1/4$ en Q5.d.

## Contrôles

- **Probabilités.** Les deux arrondis binomiaux sont $0{,}250$ et $0{,}853$. Pour $500$ tomates, $0{,}93448$ est un minorant de la probabilité de l’intervalle dans lequel se trouve la fréquence observée.
- **Suites et Python.** La convergence est obtenue par monotonie puis vérifiée par l’expression explicite. Le script a été exécuté sur plusieurs longueurs, jusqu’à 100 termes, et vérifié à partir des sommes calculées avec des fractions exactes. Ses trois premières sommes valent $1$, $3$ et $17/3$.
- **Géométrie.** L’équation du plan et les deux projections ont été vérifiées avec les coordonnées. Le produit scalaire nul montre que le triangle de base $ABD$ est rectangle. Son aire et la longueur de la hauteur valent chacune $3$, dans leurs unités respectives. Le changement de base donne la distance $6/\sqrt{22}$, confirmée par projection sur un vecteur normal au plan $(ABC)$.
- **Analyse.** On a $f(2{,}4)<2$ et $f(2{,}5)>2$. Le calcul de l’intégrale a été contrôlé par comparaison numérique sur plusieurs intervalles. Sa limite découle de la croissance comparée.
- **Forme.** Les deux Markdown contiennent les 43 solutions dans l’ordre du sujet. Le guidé comporte 62 indications, au moins une avant chaque solution, et mesure environ deux fois la longueur du brut. Les titres, les délimiteurs LaTeX, l’aération des relations en bloc et l’encodage UTF-8 ont été vérifiés localement.
