# ENS PC — Informatique 2003 · Revue du corrigé

## Source et périmètre

Le fichier `data/sources/annales/ens_pc_informatique_2003/sujet.txt` a été lu en entier. C’est une fiche de provenance au format JSON. Elle identifie le cahier commun de quatre heures. Son champ `lien_source` coïncide avec la référence « Informatique » du registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2003.py`.

L’énoncé a été lu sur les six pages du fac-similé local `data/sources/annales/ens_mp-pc_informatique_2003/sujet.pdf`. La couverture confirme la session 2003 et la filière PC, groupe I, pour les ENS de Paris et Lyon. Le texte extrait à côté du PDF ne contient que des sauts de page. Le scan permet de lire les deux mots d’exemple, les indices et le pseudo-code. Aucune figure illisible ne limite les réponses. L’arbre de la partie 3 a été calculé à partir des instructions du sujet.

Les deux versions traitent les **26 questions** dans leur ordre d’origine, soit 5, 5, 11 et 5 questions. La partie 2, Q3, comporte les trois réponses a, b et c. Le langage de programmation est libre. Les algorithmes reprennent les primitives et les indices à partir de 1 du préambule. Aucun rapport de jury ni aucune copie candidate ne servent de référence à cette revue.

## Points de fond vérifiés

Les mentions de gravité ci-dessous concernent les difficultés du texte imprimé et leurs conséquences possibles sur les solutions.

- **Partie 1, Q1 à Q4** (gravité majeure). Avec bornes incluses, une tranche de décalage $k$ contient $k+1$ lettres. L’occurrence imprimée comparerait $m+1$ lettres à un mot de longueur $m$, et exclurait le dernier départ. On teste jusqu’à $n-m+1$ avec le décalage $m-1$. Même correction pour les facteurs communs. Le motif vide a une occurrence à chaque coupure.

- **Partie 1, Q5 et partie 4, Q3** (gravité majeure). La partie 1 note le décalage final, la partie 4 emploie une longueur. Ainsi $t$ lettres donnent le triplet $(i_1,i_2,t-1)$ au sens initial. Dans `abab`, le triplet $(1,3,1)$ désigne `ab`. Le tronquer à `a` ferait perdre la bifurcation, puisque les deux `a` sont suivis de `b`.

- **Partie 2, Q2** (gravité mineure). Le premier désaccord peut manquer. Quand le suffixe est épuisé, on prend le rang fictif $n-k+2$ sans consulter la lettre suivante.

- **Partie 2, Q3c et Q4** (gravité majeure). Le minimum imprimé mêle les indices $j$ et $\ell$ et le décalage peut conduire à l’indice zéro. Le premier test nouveau est en $d+1$, face au rang $d-k+2$ du préfixe. L’absence d’échec donne $j=n+1$. À égalité du bord droit on conserve le premier départ.

- **Partie 3, Q1 à Q3** (gravité majeure). Le cas 1 impose que `trouve` puisse renvoyer une feuille. À une frontière, la dernière lettre consommée désigne le nœud d’arrêt. Accepter un préfixe vide de l’étiquette suivante détruirait l’unicité annoncée. Le chemin vide fait exception et s’arrête à la racine.

- **Partie 3, Q7** (gravité mineure). La double boucle compte déjà un nombre quadratique de stades. La modification proposée garde au plus $2(N-1)$ appels pour un mot non vide, donc un nombre quadratique d’opérations en conservant la recherche depuis la racine.

- **Partie 3, Q8 à Q10 et partie 4, Q3** (gravité majeure). Une étiquette « depuis la racine » exclut le nœud selon la page 4. Les corrigés distinguent $E$ avant lecture et $W$ après lecture. Le lien relie les branchements repérés par $W$. Leurs fils portent le mot voulu au sens de $E$. Q8 traite aussi l’hypothèse littérale du fils interne.

- **Partie 4, Q2 à Q5** (gravité majeure). La recherche vérifie les lettres, même sur une arête longue. La borne linéaire des répétitions concerne les mots distincts. Les sorties sont des positions ou des intervalles. La copie de toutes les lettres des suffixes ou l’énumération de toutes les paires ne respecterait pas cette borne.

## Vérifications des cas délicats

- **Fenêtre de préfixe.** Dans `ababaa` au départ 5, la fenêtre va de 3 à 5. On compare la position 6 à la position 2. La comparer à la position 1 prolongerait à tort l’accord. Dans `aaaaa` et `aabaa`, pour le même départ 5 et la même fin fictive 6, les départs à conserver sont respectivement 2 et 4.
- **Arbre sans terminateur.** Le mot imprimé est `mississipi`, avec un seul `p`. On obtient neuf feuilles et huit ajouts après l’initialisation. La dixième origine s’arrête au sommet `i`. Avec le terminateur, les dix suffixes non vides de ce mot et le terminateur isolé ont chacun leur feuille.
- **Profondeur et liens.** La borne de Q9 vaut en fin d’étape et pour les liens utilisés en Q10. Entre deux stades, un nouveau branchement peut attendre sa cible. Par exemple, sur `ababaabb`, juste après le stade 6 de l’étape 8, `ab` est explicite mais `b` ne le devient qu’au stade 7. Les profondeurs en arêtes de `aba` et `ba` valent temporairement 3 et 1. La preuve amortie s’applique au sommet de départ avant la scission, dont tous les ancêtres ont déjà leur lien.
- **Répétitions.** Les deux différences doivent concerner une même paire. Le choix d’une troisième feuille dans la preuve de la partie 4, Q4, garantit cette propriété. Sur `mississipi`, les seuls mots retenus sont `i`, `s` et `issi`.

## Contrôles locaux

Des calculs en mémoire ont confronté les algorithmes à des calculs directs sur un alphabet binaire. Ces contrôles complètent les démonstrations.

- **Table des préfixes et deux bornes** sur 32 767 mots de longueur 0 à 14. Concordance avec les comparaisons directes.

- **Recherche avec séparateur** sur 64 897 couples, texte de longueur 0 à 8 et motif de longueur 0 à 6. Même liste de positions, motif vide compris.

- **Construction avec liens suffixes** sur 16 382 mots non vides de longueur au plus 13. Même arbre ordonné, mêmes intervalles et origines que la double boucle.

- **Tri des suffixes et répétitions maximales** sur 8 191 mots de longueur 0 à 12. Même ordre des suffixes, mêmes répétitions par balayage et par arbre après dédoublonnage.

- **Plus long facteur commun** sur 16 129 couples de mots de longueur 0 à 6 chacun. Longueur maximale identique et témoin présent dans les deux mots.

Les deux versions conservent la même table pour `aabcaabdaaabc`, les mêmes conventions de bornes et la même représentation de l’arbre. Aucune question n’a été laissée en suspens.
