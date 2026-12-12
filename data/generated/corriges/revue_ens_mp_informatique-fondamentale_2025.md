# ENS MP — Informatique fondamentale 2025 · Revue

## Périmètre de la relecture

Les deux versions MP couvrent les **34 questions de « Forêts de factorisation »**, dans l'ordre des cinq parties. Les solutions ont été rédigées à partir du sujet. La comparaison avec les corrigés MP-MPI déjà présents dans `data/generated/corriges/` a servi à contrôler les points délicats. Les corrections décrites ici concernent les deux nouvelles versions MP.

Le fichier demandé `data/sources/annales/ens_mp_informatique-fondamentale_2025/sujet.txt` est une notice. Sa référence et sa provenance correspondent à l'entrée commune du registre `src/bellecopie/corpus/banques_donnees/ens_informatique_2025.py`. Le texte intégral et le fac-similé locaux se trouvent dans `data/sources/annales/ens_mp-mpi_informatique-fondamentale_2025/`. La garde du PDF confirme les deux filières, l'épreuve n° 10 du 18 avril 2025 et la durée de quatre heures.

Les douze pages numérotées ont été lues, avec contrôle visuel des figures dans le PDF. Les flèches et les barres des arbres sont mal conservées dans l'extraction. Le dessin de l'exemple 12 et les lignes 7, 15 et 18 de la figure 1 sont lisibles dans le fac-similé. **Aucune réponse ne dépend d'une figure restée illisible.**

## Coquilles du sujet et choix de lecture

- **Exemple 6, page 4 — mineur.** La phrase sous le premier arbre attribue 0 à $ab$. La définition de la parité, la racine dessinée et l'exemple 12 donnent tous $\Psi_a(ab)=1$.
- **Q14 à Q17, page 6 — précision de domaine.** On recense les positions de valeur $t$ parmi les seuls préfixes stricts. Inclure le mot entier quand sa valeur vaut $t$ rendrait le suffixe $y$ vide.
- **Q26, page 9 — objet du calcul.** Il ne reste qu'un indice $w$ après le verbe « calcule ». Le tableau $T_w$ défini juste au-dessus fournit les états utilisés en Q27. Dans la seconde méthode, la loi de produit opère sur $S$, tandis que $Q$ désigne les états de l'automate.
- **Q28, page 10 — mineur.** Une parenthèse nomme $f$ le premier enfant. Les flèches et les intervalles confirment que $e$ porte $ab$ à gauche et $f$ porte $a$ à droite. La primitive `EnfantIndice` reçoit une position du mot située dans l'intervalle du nœud.
- **Q31, pages 11 et 12 — erreur majeure dans l'algorithme imprimé.** La ligne 15 répète la condition de la ligne 7. La branche qui devrait réunir deux enfants voisins devient inaccessible. Avec l'arbre de $aba$ et la requête $[2,3]$, la ligne 18 compte deux fois la dernière lettre et renvoie 0 au lieu de 1. Les deux corrigés donnent ce contre-exemple, puis remplacent uniquement la condition de la ligne 15 par $r=\ell+1$, conformément au commentaire. La valeur appelée $v_d$ page 12 est celle affectée à $v_g$ ligne 14.

## Écarts relevés dans les corrigés MP-MPI et corrections apportées

**Q8 et Q13 — imprécisions mineures.** La hauteur logarithmique évoquée dans le guidé commun suppose des coupures équilibrées. Une suite de coupures isolant chaque fois une lettre peut conduire à une hauteur de $|w|-1$. En Q13, c'est l'image de la première lettre qui entre dans $P(w)$. Le brut et le guidé distinguent les préfixes de leurs images.

**Q23 et Q24 — cas omis et précision de construction.** L'appel à $\varphi(u_i)$ dans la solution commune est hors domaine si $u_i$ est vide. Le cas du produit $AB$ de Q22 traite cette possibilité. Pour Q24, la condition de branchement porte sur les nœuds ajoutés. Les arbres fournis peuvent déjà comporter des applications de la règle d'idempotence. Pour un unique bloc central, on réutilise directement son arbre.

**Q25 — erreur majeure de dépendance.** La borne $3n$ du corrigé commun dépend encore de la taille des matrices. La non-nullité ne garantit pas non plus l'inversibilité. On utilise les facteurs distincts de longueur deux. À chaque étape, le facteur initial $ab$ disparaît de chacun des sous-mots à traiter. La hausse de hauteur est majorée par 5 et il y a au plus $|\Sigma|^2$ facteurs possibles. La constante $5|\Sigma|^2$ est donc uniforme en $n$ et en $\varphi$.

**Q26, Q27 et Q34 — erreurs d'exécution.** Les accès directs `w[i]` et `w[j]` du code commun décalent les lettres et sortent de la chaîne à la dernière position. Le nouveau parcours lit `w[j - 1]`, en conservant les bornes du sujet dans la table. Les sorties `"OUI"` et `"NON"` sont des chaînes explicites.

**Q31 à Q34 — erreur majeure sur la justification du coût.** Le guidé commun préconise de multiplier toutes les valeurs intermédiaires. À la ligne 18 corrigée par le seul changement du test précédent, il existe au moins un enfant intermédiaire, donc au moins trois enfants au total. Leurs images sont un même idempotent. Une seule consultation donne la valeur de tout le milieu, quel que soit le nombre d'enfants. C'est ce qui garantit un coût local constant. Les deux méthodes répondent en temps constant par intervalle pour $L$ fixé. Le gain concerne la préparation du mot.

## Vérifications effectuées hors ligne

- **Q14 à Q18.** Pour les mots binaires de longueurs 1 à 8 et tous les choix des images des deux lettres modulo 2, 3, 4 ou 5, contrôle des 27 540 couples mot et morphisme. Chaque valeur de coupure possible a été examinée pour vérifier les images des blocs centraux, la décroissance des cardinaux et les hauteurs construites.
- **Q22 et Q25.** Contrôle des deux produits et de l'implication concernant $BA$ sur les 6 046 triplets de matrices des semi-groupes de tailles matricielles 1 à 4. La décomposition par occurrences disjointes et la décroissance du nombre de facteurs distincts ont aussi été vérifiées sur les 9 840 mots d'un alphabet de trois lettres de longueurs 1 à 8.
- **Q26, Q27 et Q34.** Les blocs Python des deux fichiers ont été exécutés en mémoire avec des primitives de test. Sur les 126 mots binaires de longueurs 1 à 6, comparaison à la lecture directe pour un automate de parité et un automate à transitions non commutatives. Tous les arbres admissibles ont été énumérés pour ces deux morphismes de transition, soit 8 507 arbres et 169 299 couples arbre et intervalle par version. Les valeurs et les réponses concordent. L'exemple 11 donne bien OUI, NON, NON, OUI. Les listes vides et les requêtes répétées sont aussi traitées.
- **Portée.** Ces essais contrôlent les constructions sur des cas finis. La construction linéaire de l'arbre de Q34 reste celle du théorème 1 admis par le sujet. Les essais fournissent les arbres et vérifient le calcul des requêtes. Ils ne mesurent pas le temps de construction du théorème.
- **Forme.** Les deux fichiers ont chacun 34 titres de question et 34 solutions. Le guidé comporte 48 indications et cinq rappels de cours. Il fait environ deux fois la taille du brut. Le moteur de rendu local reconnaît les 34 solutions repliables du guide et ne signale aucune erreur KaTeX.
