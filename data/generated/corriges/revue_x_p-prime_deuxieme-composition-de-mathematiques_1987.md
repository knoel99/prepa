# X-ENS P prime — Deuxième composition de mathématiques 1987 · Revue du corrigé

## Source et choix de l'option

Le fichier `data/sources/annales/x_p-prime_deuxieme-composition-de-mathematiques_1987/sujet.txt`, lu en entier, contient la notice de l'épreuve. Elle identifie le fac-similé commun M′ et P′ de la notice UPS `m87xm2` et indique que les options se séparent en II.3 et dans une partie de III.

Les six pages imprimées ont été lues dans le fichier local `data/sources/annales/x_m-prime-p-prime_deuxieme-composition-de-mathematiques_1987/sujet.pdf`. Le document présente deux pages imprimées par vue. L'extraction `sujet.txt` du même répertoire a été confrontée au fac-similé. Les deux corrigés sont rédigés à partir de cet énoncé et la revue porte sur ces deux versions.

| Pages imprimées | Repères du sujet pour P′ | Repères des deux corrigés |
|---|---|---|
| 1 et 2 | I.1.a–b, I.2.a–c, I.3.a–d | Q1 à Q9 |
| 2 | II.1.a–c, II.2.a–c | Q10 à Q15 |
| 2 | II.3, encadré P′ | Q16 |
| 3 | III.1.a–b, III.2.a | Q17 à Q19 |
| 4 | III.2.b–d, encadré P′ | Q20 à Q22 |
| 6 | IV.1.a–b, IV.2 et IV.3 | Q23 à Q26 |

La variante de II.3 en haut de la page 3 et la suite de III après l'encadré P′ de la page 4 sont réservées à M′. La page 5 le rappelle. Le parcours P′ reprend à la partie IV, commune aux deux options.

## Difficultés de lecture et décisions de rédaction

| Repères | Risque et gravité | Vérification sur l'imprimé |
|---|---|---|
| Q1 à Q12 | Mineur. Les deux colonnes de l'extraction sont entremêlées et les indices grecs altérés. | Les plans des points fixes portent la lettre $P$ et les autres plans propres la lettre $\Pi$. Les produits de deux et de trois générateurs comportent le facteur $i$. |
| Q16 | Majeur. Les matrices de l'encadré P′ manquent dans le texte extrait. | Les quatre matrices ont été lues par coefficients page 2. Dans $H_4$, les entrées non nulles des lignes successives sont $i,-i,i,-i$. Le découpage en blocs des deux solutions conserve ces signes. |
| Q19 à Q22 | Majeur. L'extraction altère les indices de la question a et omet la question d de P′. | Le produit demandé est $\lambda_{h,k}\lambda_{k,h}$. La page 4 donne la somme définissant $N$ avec les $B_k$ à gauche et les $A_k$ à droite. La conjugaison est demandée pour les seize indices. |
| Q23 à Q26 | Majeur. Les formules de la page 6 sont incomplètes dans l'extraction. | Les $C_p$ utilisent les lignes de $T$. Dans $E_2$, les matrices agissent à gauche. La fonction transformée est $R^{-1}(\Phi\circ\Theta)$ sur l'image réciproque de l'ouvert. |

Toutes les données nécessaires à P′ sont lisibles dans le fac-similé. Aucune question ne dépend d'une lecture graphique incertaine.

## Contrôles mathématiques

- **Q3 à Q9.** La trace nulle fixe les multiplicités après diagonalisation. L'étude des intersections couvre les deux paires d'espaces d'une même symétrie et les quatre paires mixtes. L'inversibilité justifie les égalités d'images en Q9.
- **Q10 à Q19.** Un calcul local sur les quatre matrices de P′ a vérifié les carrés, les six anticommutations puis les traces des 256 produits de deux éléments de la base. Le contrôle des coefficients dans les deux ordres confirme leur produit égal à un.
- **Q20 à Q22.** La somme des coefficients choisis en Q21 vaut quatre pour chaque ligne fixée. La trace de $MN$ vaut seize fois celle de $MY$. Comme $MN$ est scalaire d'ordre quatre, le coefficient de $I$ vaut $4\operatorname{Tr}(MY)$. Ces identités ont aussi été testées avec le second quadruplet $(H_2,H_3,H_4,-H_1)$ et les seize matrices élémentaires pour chacune des variables $X$ et $Y$.
- **Q23 à Q26.** Les termes mixtes du carré de l'opérateur se regroupent par paires grâce au théorème de Schwarz. Le coefficient $t_{q,p}$ de la règle de la chaîne redonne $C_q$ après sommation sur $p$. La relation $C_qR^{-1}=R^{-1}A_q$ respecte l'ordre des matrices.

## Bilan

Les deux versions couvrent les 26 repères de P′, sans emprunter de résultat aux questions propres à M′. Le guide comporte 41 indications graduées. Les formules des deux corrigés ont été contrôlées avec KaTeX en mode strict.
