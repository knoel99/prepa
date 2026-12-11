# X TA — Première épreuve de mathématiques 1987 · Revue

## Sources et périmètre

Le corrigé a été rédigé directement à partir de l'énoncé. Les trois pages de l'extraction sujet.txt ont été lues en entier et confrontées aux pages numérotées 73 à 75 du PDF local. Le fac-similé rétablit les formules tronquées dans le texte, notamment la majoration du reste en I.2, l'équation différentielle et la précision numérique en partie I, ainsi que les hypothèses et les séries à sommer en partie II.

Les deux versions couvrent les 28 sous-questions. Les titres Q1 à Q18 correspondent aux sous-questions de la partie I, puis Q19 à Q28 à celles de la partie II. Chaque titre est accompagné du repère imprimé. L'énoncé ne fournit aucune figure à interpréter. La construction demandée en I.5 c) est donnée par les asymptotes, la tangente, un tableau de points calculés et un croquis en caractères. Le croquis est limité par sa résolution. Les coordonnées du tableau permettent de refaire le tracé en repère orthonormal.

## Corrections de rédaction

| Repère | Nature | Correction apportée |
| --- | --- | --- |
| I.5 b) / Q17 | Erreur locale dans la justification de l'arrondi du guidé | Les deux sommes, avec ou sans les termes d'indices $\pm2$, s'arrondissent à $1{,}08643$. Le guidé établit l'arrondi par un encadrement serré qui utilise ces deux termes et la majoration du reste. |
| Partie I du guidé | Omission éditoriale | Le titre de la première partie et son rappel de cours ont été rétablis. |
| II.3 b) / Q26 | Précision de la preuve | Les intégrales absolues restent supposées finies. La dérivation sur chaque cellule est justifiée jusqu'aux extrémités avec les valeurs unilatérales des dérivées. |

## Vérifications mathématiques

- **I.2 et I.5.** Vérification de la constante $10^{-5}$, de l'encadrement transporté par $t\mapsto1/t$ et de la majoration exponentielle nécessaire pour la limite de la différence. Recalcul de $\Theta(1)$, de $\Theta'(1)$ et des huit ordonnées de la courbe avec contrôle du reste.
- **I.3 et I.4.** Contrôle des signes de la phase et de l'équation différentielle. La représentation de Fourier est démontrée avec un noyau géométrique positif, la continuité de la somme périodisée et la sommabilité des coefficients.
- **II.1 à II.3.** Contrôle des termes de bord aux infinis et en zéro, du recouvrement des intervalles dans les majorations uniformes et du signe du saut. En notant $J=f'(0^+)-f'(0^-)$, le terme de bord de la seconde intégration par parties vaut $-J$. Le saut de la dérivée de $F$ aux entiers vaut $J$.
- **II.4.** Vérification du terme de fréquence nulle, de la formule hyperbolique et du passage à la limite sous le signe somme. La dernière formule redonne $\pi^2/6$ en zéro.

## Vérifications de forme

Les deux corrigés ont chacun 28 sections « Solution ». Le guidé comporte 46 indications placées avant les solutions et dépasse le seuil de longueur de 1,2 fois le brut. Les blocs de mathématiques sont appariés, à une relation par ligne, et les formules ont été testées avec KaTeX. Les trois fichiers sont en UTF-8.
