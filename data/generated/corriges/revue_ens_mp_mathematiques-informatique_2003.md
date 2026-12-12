# ENS MP — Mathématiques-informatique 2003 · Revue

## Source et périmètre

Le fichier `data/sources/annales/ens_mp_mathematiques-informatique_2003/sujet.txt` a été lu intégralement. Ses 721 octets contiennent une notice de provenance, sans énoncé ni figure. Le champ `lien_source` coïncide exactement avec l’adresse de l’épreuve de Mathématiques-informatique répertoriée pour MP-PC dans `src/bellecopie/corpus/banques_donnees/ens_informatique_2003.py`.

Les neuf pages du cahier `data/sources/annales/ens_mp-pc_mathematiques-informatique_2003/sujet.pdf` ont donc été lues directement dans le dépôt. La couverture porte les références ULC 320 et J. 5017. Elle confirme la session 2003, la filière MP groupe I pour Paris, Lyon et Cachan, la durée de quatre heures et l’interdiction de la calculatrice. Le même cahier concerne le groupe I de PC pour Paris et Lyon.

Les deux corrigés suivent les **17 questions** imprimées, y compris la variante 5′ de Q1.7 et les trois demandes de Q3.4. Les algorithmes sont donnés en pseudo-code de haut niveau conformément à la consigne de la page 2. Cette revue porte sur les deux rédactions du présent lot. Aucune copie de candidat n’est évaluée et aucune appréciation n’est attribuée au jury.

## Figures et conventions

Les quatre figures manquent dans le texte de la notice, mais elles sont lisibles dans le PDF local. Aucune réponse ne repose sur une lecture graphique incertaine.

| Figure | Lecture vérifiée | Utilisation |
|---|---|---|
| 1, page 3 | Le mot est $7236154$. La ligne finale des minima est $(1,3,4)$. | Le 3 précède le 1 dans le mot. En Q1.4 et Q1.5, les prédécesseurs restituent les indices $(2,3,7)$ et les valeurs $(2,3,4)$. |
| 2, page 5 | Les longueurs des lignes, de bas en haut, sont $3,2,1,1$. | Dans $T(j,i)$, la colonne vient en premier. Les entrées croissent vers le haut et vers la droite. |
| 3, page 6 | L’insertion de 4 évince successivement 5, 6 et 7. | Le 7 crée une quatrième ligne. Seule la ligne du bas doit reproduire la liste des minima de la réussite. |
| 4, page 7 | Le dernier coin créé est au sommet de la première colonne. | En Q2.5, supprimer la case datée 7 puis descendre dans le tableau des valeurs restitue 4, dernière lettre du mot. |

## Relecture mathématique

| Questions | Point contrôlé | Conclusion ou précision apportée |
|---|---|---|
| Q1.1 et Q1.2 | Sens du produit et minimalité | Le déplacement agit à droite sur les positions. Pour deux positions non consécutives, le second mouvement prend la carte en position $j-1$. L’argument de support exclut une réalisation en un seul mouvement. |
| Q1.3 | Les deux bornes sur le nombre de déplacements | La variation de la longueur croissante est bornée dans les deux sens. La construction par marquage conserve l’ordre relatif des cartes marquées, même si leurs positions changent. |
| Q1.4 et Q1.5 | Existence et reconstruction | Une colonne ne fournit qu’une carte au plus à une sous-suite croissante. Les prédécesseurs enregistrés à la pose réalisent la borne et l’algorithme rend des indices. |
| Q1.6 et Q1.7 | Coût et correction du tri | L’invariant combine le suffixe fixé et la somme du compteur et des inversions restantes. La variante trie le mot $231$ en deux déplacements alors qu’un seul suffit. C’est la réponse négative demandée à la fin de Q1.7. |
| Q2.1 et Q2.2 | Initialisation | Le reste nul possède une partition vide. La ligne inférieure du tableau et la liste des minima partent toutes deux du vide et suivent la même évolution. |
| Q2.3 et Q2.4 | Miroir et borne optimale | La commutation admise est complétée par le cas du tableau vide. Le renversement du mot transpose le tableau. Les blocs décroissants de valeurs prises dans des intervalles successifs réalisent simultanément les deux égalités. |
| Q2.5 | Surjectivité et injectivité | La descente est justifiée sur tout couple de même forme. Elle remplace le dernier élément inférieur à la valeur transportée. La colonne choisie ne diminue pas lors de la descente. Les deux compositions avec l’insertion directe sont vérifiées. |
| Q2.6 | Permutations égales à leur inverse | Le théorème de Schützenberger admis et l’injectivité ramènent le calcul aux couples de tableaux identiques. Le terme de rang zéro compte l’identité. |
| Q3.1 et Q3.2 | Morphismes et orthogonal stable | La conjugaison fixe les scalaires. Sur l’espace complexe, le produit est hermitien. L’orthogonal est pris pour le produit invariant obtenu par sommation sur le groupe. |
| Q3.3 | Passage à un sous-espace stable quelconque | Un vecteur non nul de somme nulle peut avoir des coordonnées répétées. Une paire inégale suffit pour engendrer toutes les différences de vecteurs de base. |
| Q3.4 | Matrices et dimensions | Les colonnes donnent les images de $e_1-e_3$ et $e_2-e_3$. Les 5 formes de taille 4 et les 7 formes de taille 5 sont toutes traitées, y compris celles de dimensions égales. |

## Vérifications locales

- Pour les **5 913 permutations** de tailles 1 à 7, deux parcours en largeur depuis l’identité ont fourni les distances minimales, l’un pour les déplacements et l’autre pour les échanges voisins. Elles coïncident respectivement avec le complément de la longueur reconstruite et avec le compteur de Q1.7. La croissance des indices et celle des valeurs ont été vérifiées séparément.
- Sur les mêmes tailles, les contrôles ont porté sur les dimensions du tableau d’insertion, le miroir, l’échange des tableaux par inversion, puis les deux sens de la correspondance. Pour chaque forme observée, toutes les paires de tableaux obtenus ont été soumises à l’algorithme inverse puis à l’algorithme direct. Les nombres de permutations égales à leur inverse sont successivement $1,2,4,10,26,76,232$.
- Dans chacune des deux versions, les six matrices de Q3.4 donnent les images attendues des deux vecteurs de base et vérifient les 36 produits du groupe. Le retrait des coins fournit les dimensions annoncées. Les sommes des carrés valent 6, 24 et 120 aux tailles 3, 4 et 5.
- Les deux fichiers comportent chacun 17 titres de question et 17 solutions. Le guidé contient 35 indications et représente environ 2,35 fois le brut en caractères. Les 36 blocs de formules du brut et les 50 du guidé, ainsi que les formules en ligne, ont été vérifiés avec KaTeX en mode strict.

La relecture a précisé la positivité stricte des entrées des tableaux, le sens des indices du miroir et la distinction entre les images des indices et les coordonnées d’un vecteur permuté. Aucune question ni sous-question ne reste en attente.
