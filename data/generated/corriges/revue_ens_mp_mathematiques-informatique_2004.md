# ENS MP — Mathématiques-informatique 2004 · Revue

## Source et périmètre

Le fichier `data/sources/annales/ens_mp_mathematiques-informatique_2004/sujet.txt` a été lu en entier. Il contient une fiche de provenance sans les questions. Son champ `lien_source` correspond à l'adresse enregistrée pour l'épreuve commune dans `src/bellecopie/corpus/banques_donnees/ens_informatique_2004.py`. La couverture confirme la session 2004, la filière MP, groupe I, les ENS de Paris, Lyon et Cachan, la matière et la durée de quatre heures.

Les onze pages de `data/sources/annales/ens_mp-pc_mathematiques-informatique_2004/sujet.pdf` ont été lues dans le dépôt, de la couverture à la fin de Q5.4. Le texte extrait de ce second dossier ne contient que des sauts de page. **Les figures 1 et 2, les tableaux de faces et les diagrammes (3) et (4) sont lisibles sur le scan.** Aucune valeur graphique n'a dû être supposée.

Cette revue porte sur les deux rédactions MP produites à partir de l'énoncé. Les exemples de référence ont servi au contrôle de forme. Aucun rapport de jury n'a été utilisé.

## Couverture

| Partie | Questions | Point vérifié |
|---|---|---|
| 1. Quelques calculs matriciels | 1.1 à 1.6 | Invariance du produit scalaire dans `GS1`, colonnes nulles, choix de la transposée |
| 2. Complexes simpliciaux et homologie | 2.1 à 2.4 | Décalage d'indice, signes du double bord, dimensions et contour de gauche |
| 3. Calcul des nombres de Betti | 3.1 à 3.5 | Empilement, pseudo-code, coût, ajout d'un simplexe et six contractions |
| 4. Champs de vecteurs discrets | 4.1 à 4.4 | Normalité, ordre des retraits, inégalités fortes et faibles, égalité de Morse |
| 5. Évasivité | 5.1 à 5.4 | Involution, ordre strict, acyclicité, décompte et application aux deux complexes |

Les 23 questions ont chacune une solution dans les deux versions. Le guide place une ou deux indications avant chaque solution.

## Difficultés de lecture et décisions de correction

| Repère | Nature et portée | Traitement retenu |
|---|---|---|
| Couverture et préliminaires | Contradiction matérielle sans effet sur les preuves | La couverture interdit la calculatrice et les préliminaires l'autorisent. Les solutions n'exigent aucun calcul instrumenté. |
| Q2.1 et Q2.2 | Convention de degré, importante pour le cas initial | Supprimer les deux sommets d'une arête donne l'ensemble vide. Aucune chaîne de base ne lui est associée. La composée en degré un est nulle par définition de $d_0$. |
| Q3.3 | Omission qui rendrait l'hypothèse littérale impossible | Les sous-ensembles stricts requis sont les sous-ensembles stricts non vides. Le degré $p$ est la dimension de $\gamma$. |
| Q3.3 | Ambiguïté de degré pouvant inverser l'interprétation du résultat | Si le nouveau bord est déjà dans l'ancienne image, le cycle nouveau est $\widehat\gamma-x$ en degré $p$. Le degré $p-1$ indiqué entre parenthèses correspond au bord pour $p\ge1$. Le cas $p=0$ est toujours créateur. |
| Q4.3 et Q4.4 | Deux omissions typographiques | L'effectif $c_p$ compte les critiques de dimension $p$. En Q4.4, la substitution imprimée $K'=K'$ doit être lue $K'=K$. Le complexe entier est normal. |
| Partie 5 | Permutation après une décision anticipée | Les indices non testés peuvent être ajoutés dans l'ordre croissant. Ils complètent la permutation sans augmenter le nombre de questions effectivement posées. |
| Q5.4 | Différence entre le décompte demandé et le traitement d'une entrée vide | La définition explicite exclut la paire contenant le vide. La borne démontrée porte sur les paires de parties non vides qui demandent des décisions opposées. |

La dernière distinction est nécessaire. Avec un seul sommet $v$ et le seul simplexe $\{v\}$, aucune partie n'est évasive au sens de Q5.4. Si l'entrée vide doit être distinguée du singleton par les seules requêtes, une question est pourtant nécessaire. La conclusion pour les deux complexes de la figure 1 ne dépend pas de cette convention puisqu'une paire de parties non vides suffit à forcer la dernière question.

## Vérifications mathématiques

**Q1.2 à Q1.6.** Les soustractions des tours antérieurs ne modifient pas le produit scalaire avec la colonne courante de projection. Le nombre de colonnes non nulles après orthogonalisation est le rang. Même lorsque le calcul utilise la transposée, on retranche ce rang au nombre initial de colonnes.

**Q2.4 et Q3.1 à Q3.5.** Les calculs ont été reproduits en mémoire à partir des faces, en orthogonalisant séparément les lignes et les colonnes du tableau empilé. Les deux rangs coïncident. Les résultats suivants incluent des cas de contrôle extérieurs aux figures.

| Complexe | Premiers nombres de Betti, complétés par des zéros |
|---|---|
| Vide | $(0,0,0)$ |
| Trois sommets isolés | $(3,0,0)$ |
| Figure 1 à gauche | $(1,1,0)$ |
| Triangle plein | $(1,0,0)$ |
| Figure 1 à droite | $(1,1,0)$ |
| Quatre faces triangulaires d'un tétraèdre sans son intérieur | $(1,0,1)$ |

Les rangs des bords des degrés un et deux sont respectivement deux et zéro à gauche, six et deux à droite. Les deux caractéristiques d'Euler sont nulles. Pour chaque contraction de Q3.5, la face retirée n'a qu'une coface stricte au moment du retrait. Le recalcul après chaque étape confirme l'invariance. Le dernier complexe contient exactement les sommets $c,d,e$ et les arêtes $cd,ce,de$.

En Q3.2, les signes du bloc supérieur sont écrits par lignes et ceux du bloc inférieur par colonnes, après décalage de la hauteur du premier bloc. Le coût inclut les mises à zéro. Les retours immédiats évitent les accès hors tableau et le calcul sur une matrice de dimension nulle.

**Q4.1 à Q4.4.** Le chemin interdit part d'un autre simplexe de dimension maximale et passe par le partenaire de celui qu'on retire. Dans l'ordre inverse des retraits, l'écart entre sommes alternées n'augmente que lors de la réinsertion d'un critique non créateur de degré $m+1$, pour la somme arrêtée en $m$. La compensation des paires donne indépendamment l'égalité de Morse.

**Q5.1 à Q5.4.** Les douze ordres adaptatifs complets sans répétition sur trois sommets ont été examinés en mémoire. Il y a trois choix pour la première question, puis deux choix dans chacune des deux branches. La dernière position est imposée. Sur les huit entrées, l'involution conserve la permutation et la comparaison stricte des listes des partenaires vaut sur chaque flèche. Dans chacun de ces arbres, le contour du triangle donne exactement deux parties évasives. Cette vérification illustre la borne générale, démontrée par les inégalités de Morse.

## Contrôle éditorial

Les deux textes suivent les cinq titres de partie et la numérotation d'origine. Le pseudo-code reprend le style des programmes du sujet. Les en-têtes, les sections de présentation et de bilan, la position des 36 indications du guide, l'équilibre des délimiteurs et la syntaxe KaTeX ont été contrôlés localement. Aucune question ni lecture de figure ne reste en suspens.
