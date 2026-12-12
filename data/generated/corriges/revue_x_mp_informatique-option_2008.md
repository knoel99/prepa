# X MP — Informatique (option) 2008 · Revue

## Périmètre

Les 19 questions ont été relues à partir des sept pages de `sujet.txt`. Le brut et le guidé présentent les mêmes solutions en OCaml. La solution utilise `phase1` à partir de Q17, conformément à l’hypothèse de l’énoncé.

## Limites de l’extraction texte

Les caractères des deux dessins d’arbres sont altérés dans `sujet.txt`. Le texte d’introduction donne les cinq mots du premier dessin, qui sert à illustrer la représentation. Pour Q10, les libellés du second dessin ont été relevés directement dans le `sujet.pdf` du dépôt, page 4. On lit `Ec`, `oleP`, `o`, `lytech`, `ni` et `que`, aux profondeurs initiales 1, 3, 3, 4, 4 et 3. Les longueurs relevées fixent entièrement la trace des insertions. Le calcul confirme une longueur de 18 et un coût de 49 après équilibrage, contre 58 au départ.

## Points de relecture

| Questions | Nature et gravité | Traitement dans le corrigé |
|---|---|---|
| Q1 à Q9 | Bornes et partage, risque de résultat ou de représentation incorrecte. | Les caractères sont indexés depuis zéro. `Vide` représente la longueur nulle. Q9 partage les sous-arbres entièrement inclus dans l’intervalle extrait et réutilise la queue d’un mot lorsque la tranche est un suffixe. |
| Q10 à Q13 | Borne supérieure exclue et capacité, risque de dépôt dans une mauvaise case ou de débordement. | Une longueur égale à $F_{i+1}$ impose un report. La dernière borne est $F_{44}$. Q12 détecte la saturation avant de sommer les longueurs et diffère les écritures jusqu’à la réussite du report. La condition $n<F_{44}$ est suffisante pour Q14. |
| Q14 à Q15 | Parenthésage, incidence majeure sur la preuve de hauteur. | Les cases sont lues par indices décroissants dans le résultat, avec association à droite. Pour les longueurs 1, 1, 2, 3, 5, 3, 2 et 1, l’association à gauche donnerait une hauteur de 7 pour 18 caractères, alors que $F_8=21$. |
| Q16 | Convention d’indices, risque de décalage d’une case. | La liste de feuilles occupe les indices de 0 à $k$. L’auxiliaire renvoie la prochaine case libre et `initialiserQ` renvoie le dernier indice occupé. |
| Q17 | Identité des occurrences, risque majeur en présence de doublons. | Avec des poids 2, 2 et 1 et deux premiers mots égaux, la phase 1 place les occurrences dans l’ordre $x_1,x_2,x_0$. Un appariement par égalité structurelle qui prend la première occurrence disponible donnerait le profil irréalisable $(2,1,2)$ à la place de $(1,2,2)$. La solution suit les indices dans une exécution auxiliaire à longueurs inchangées et recharge ensuite `q` avec les feuilles originales. |
| Q18 | Curseur mutable, risque d’inversion des fils. | Deux liaisons `let` imposent l’ordre gauche puis droite. L’existence admise de l’arbre garantit la concordance des profondeurs et l’arrêt après la dernière feuille utile. |
| Q19 | Portée du résultat admis, incidence majeure sur la conclusion d’optimalité. | L’optimum porte sur l’ordre initial des feuilles. Pour les poids 1, 4 et 1, l’optimum dans cet ordre vaut 11. Une permutation qui place les deux poids 1 sous le même nœud permettrait un coût de 8. |

## Vérifications

- Contrôle de la numérotation, des indications, de la concordance des solutions, des délimiteurs mathématiques et des relations en bloc. Le guidé représente environ deux fois la longueur du brut.
- Vérification en mémoire de 630 extractions et de leur partage, de la trace de Q10 et d’une saturation de la file. Pour 3 279 suites de poids, comparaison de la reconstruction avec un calcul direct du coût optimal sous contrainte d’ordre, en incluant des feuilles partagées.
- Les vérifications algorithmiques portent sur une traduction de contrôle en Python et sur la relecture du code OCaml. Le compilateur OCaml était absent de l’environnement.
