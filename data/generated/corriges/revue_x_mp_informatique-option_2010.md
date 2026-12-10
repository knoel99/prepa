# Revue — X MP — Informatique (option) 2010

## Périmètre

Relecture des deux corrigés originaux de l'épreuve « Plus proche ancêtre commun », à partir du fichier `data/sources/annales/x_mp_informatique-option_2010/sujet.txt`, de la couverture jusqu'à la note finale. Les solutions et les fragments Caml ont été vérifiés par inspection. Les 18 questions sont traitées dans les deux versions.

## Vérifications de fond

| Questions | Contrôle |
|---|---|
| Q1–Q3 | Le parcours postfixe écrit et renvoie la taille de chaque sous-arbre. La borne supérieure du test d'appartenance est exclue. La descente conserve les deux cibles dans le sous-arbre courant, y compris lorsqu'elles coïncident. |
| Q4–Q6 | Le décompte des déplacements inclut une seule écriture initiale. La preuve du minimum couvre tout choix d'occurrences, y compris un segment réduit à un terme. Le passage par le PPAC entre deux fils distincts se lit dans le tour de l'exemple. |
| Q7–Q10 | Les exposants des longueurs sont précalculés par division entière. La dernière position valide de chaque colonne est remplie. Les deux blocs de Q9 couvrent un segment quelconque, y compris de longueur un ou de longueur puissance de deux. La requête elle-même effectue un nombre borné d'opérations. |
| Q11–Q12 | Le second algorithme effectue au plus deux décalages. Les frontières à $2^8$, $2^{16}$ et $2^{24}$ conduisent à des indices valides dans la table. Chaque décalage est autorisé par la largeur minimale impliquée par la branche exécutée. |
| Q13–Q15 | Le poids d'arrêt est correct dès la racine seule. La différence de codes détecte la bifurcation seulement dans le cas incomparable. Le calcul du préfixe utilise un décalage de $k$ places même lorsque $k$ est le plus haut rang possible. Les tests d'ascendance couvrent les deux sens et l'égalité. |
| Q16–Q18 | Le tableau strictement croissant atteint le pire cas quadratique de la construction récursive. Pour la version itérative, le recollement conserve le sous-arbre dépilé et la comparaison stricte choisit l'occurrence égale la plus à gauche. Chaque fragment est empilé une fois et retiré une fois. |

## Limites de l’extraction et choix de rédaction

- Le fichier texte aplatit des exposants, notamment dans les Q7 et Q8 et dans le décompte des nœuds de la partie IV. Les puissances de deux sont rétablies à partir du logarithme entier, des longueurs de blocs et du codage binaire définis dans l'énoncé.
- Dans Q15, le renvoi à « la question . » est incomplet. La fonction nommée `appartient` est définie en Q2 et est réutilisée avec la racine du sous-arbre en deuxième argument.
- Les dessins des arbres perdent leurs traits et certains alignements. Pour l'exemple (1), les liens utiles se déduisent du tour eulérien écrit et des parentés explicites. Pour l'arbre complet, les labels, le sens des fils et les codes donnés suffisent à vérifier les exemples du guidé.
- Dans la partie V, l'alignement des légendes du schéma (2) et du dessin d'insertion est dégradé. Le texte donne l'ordre de la branche droite et le point d'insertion. La nouvelle branche droite s'arrête au nouveau nœud, ce qui place le suffixe retiré à sa gauche. Le corrigé décrit ces liens par le texte et par la reconstruction de la pile.
- Les valeurs de $T$ peuvent se répéter. Le type à liste de fils de la Q17 conserve leur ordre quand il y a deux fils et code les deux orientations d'un fils unique par la même liste singleton. Pour composer la construction avec la Q10, le guidé précise qu'il faut mémoriser les positions d'origine, renuméroter en préordre selon (P) et conserver les valeurs séparément.

## Contrôles de forme

Les questions Q1 à Q18 figurent dans l'ordre, chacune avec une section `#### Solution`. Le guidé fournit une à deux indications avant chaque solution et un rappel de cours dans chacune des cinq parties. Sa taille dépasse 1,2 fois celle du brut. Les blocs mathématiques sont appariés et contiennent chacun une seule relation. Les fragments de code sont en blocs OCaml. Les fichiers sont en UTF-8 et les seuls caractères de contrôle sont les fins de ligne.
