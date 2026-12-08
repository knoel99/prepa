# Revue — Centrale-Supélec MP — Informatique 2025

Les deux versions suivent Q1 à Q42. La source disponible est le texte extrait du sujet ; aucun rapport de jury ni corrigé officiel n'est fourni.

## Limites de restitution

- **Q27 et Q31 — figure 4.** Les états, les ensembles initial et terminal et les lettres sont lisibles, mais pas les arcs orientés. Q27 donne l'élimination dans l'ordre demandé, avec une expression en fonction des étiquettes orientées $R_{ij}$. Q31 détermine les boucles terminales et la table de marquage pour chaque $R_{ij}$. Une expression développée sur les seules lettres ou une liste intégralement instanciée de flèches exigerait le dessin.
- **Q28 — figure 5.** La répartition des étiquettes entre les états, la description explicite du langage et l'indication que tous les $a$ sont marqués permettent de restituer l'entrée, les boucles intérieures et la sortie. La table à six états distingue première et seconde copies, y compris pour les états sans sorties.
- **Q36 — figure 6.** Les coûts, l'état de la file et les trajets (e), (f), (g) permettent de déterminer les trois extractions, toutes les modifications du tableau et les insertions indiquées comme certaines. L'arc étiqueté « 3 h, 5 euros » ne peut pas être orienté et attribué de façon sûre à partir de l'extraction. Sa contribution est laissée conditionnelle ; elle ne change pas le rejet du tour 7.
- **Q4, Q9, Q15.** Les données nécessaires sont présentes indépendamment des traits des figures. Le tas final respecte l'ordre gauche-droite, et la trace de `w` comprend les retours.

## Points de contrôle

- La complexité linéaire d'une suppression isolée est compatible avec la borne globale admise pour une séquence. Le meilleur cas proposé pour le tri correspond au sens d'insertion du code.
- Le test de la ligne 6 de Dijkstra est pris au sens **inférieur ou égal pour l'ordre produit**. Le chemin vide reçoit le poids d'initialisation du sujet. La preuve de Q40 n'utilise pas la terminaison à démontrer en Q41.
- Q42 énumère des listes d'arcs et ne déduplique pas les chemins de même poids. Les fonctions OCaml supposent, comme dans le modèle de calcul du sujet, que les coûts manipulés sont représentables par des `int`.

## Compteurs

Les applications dont l'instanciation graphique reste partielle (Q27, Q31, Q36) sont comptées comme non intégralement traitables sur la source. Aucune question n'est omise.

erreurs_majeures: 0

erreurs_mineures: 0

questions_non_traitees_source: 3
