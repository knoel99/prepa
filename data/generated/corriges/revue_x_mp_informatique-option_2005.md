# X MP — Informatique (option) 2005 · Revue

## Périmètre et verdict

Les 18 questions des deux corrigés ont été relues à partir des six pages de `sujet.txt`. La relecture porte sur la numérotation, les résultats, les preuves, la syntaxe Caml et les complexités. Le dossier source fournit le sujet. Les résultats sont établis à partir de l'énoncé.

## Points relevés

| Questions | Nature | Traitement |
| --- | --- | --- |
| Q3, Q4 et Q13 | Notation de la source · mineur | Des barres de complément disparaissent dans l'extraction. Les tables de vérité de la figure 1 et les ensembles d'antécédents de 1 fixent les signes des littéraux de $g$ et $h$. |
| Q5 | Incohérence de l'exemple abrégé · mineur | Le masque 29 fixe les positions 0, 2, 3 et 4. Avec la valeur 21 et l'ordre $x_0$ d'abord, cela donne `1-101`, alors que l'extraction indique `101-1`. L'exemple du guidé a été corrigé en conservant les entiers du masque et de la valeur. |
| Q6 à Q12 | Choix d'algorithme | Le développement retire les duplicatas à chaque fusion de niveau. Le dédoublonnage examine au plus 60 bits par occurrence, ce qui maintient la génération d'un niveau en temps quadratique et justifie la borne globale $O(9^n)$. La couverture est prise au sens strict de l'énoncé. La revue a vérifié qu'une couverture collective peut encore réduire le nombre de produits gardés. |
| Q13 | Limite des figures · mineur | Le texte de la figure 2 identifie les trois portes. Celui de la figure 3 donne les deux plans, les entrées, les sorties et le repère $k$. Le tracé graphique et les dimensions physiques sont illisibles dans l'extraction. Le tableau du corrigé reconstitue les connexions à partir des f.n.d. et le calcul de surface est donné pour une grille régulière à pas fixé. |
| Q15 à Q17 | Convention de comptage | Les deux corrigés chiffrent les portes construites en réutilisant les sous-circuits, puis les occurrences de portes quand chaque sortie est dépliée indépendamment. Le calcul déplié correspond aux formules du code avec leurs constantes en place. La profondeur compte les étages sur un chemin. |
| Q18 | Justification de la taille | La borne exponentielle est prouvée pour la seule retenue finale, y compris quand on autorise le partage de colonnes entre sorties. |

## Vérifications locales

- Les deux corrigés contiennent Q1 à Q18 dans l'ordre, avec une solution par question. Le guidé a au moins une indication par question et représente environ 1,80 fois le brut en nombre de mots.
- Les blocs Caml des deux versions concordent. Les délimiteurs mathématiques sont appariés et chaque bloc contient une seule relation.
- Des simulations Python des algorithmes ont vérifié les 276 tables de vérité d'une à trois variables et tous les couples d'opérandes d'un à cinq bits. Le contrôle de la partie parallèle inclut les deux retenues entrantes. Les décomptes de portes ont été confrontés aux récurrences jusqu'à 24 bits et le tableau du PLA a été vérifié sur les huit entrées.
- Le code Caml a été relu statiquement. Le compilateur OCaml est indisponible dans l'environnement.
