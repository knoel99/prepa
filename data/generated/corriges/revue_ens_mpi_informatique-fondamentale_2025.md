# ENS MPI — Informatique fondamentale 2025 · Revue

## Identification de la source

Le fichier demandé `data/sources/annales/ens_mpi_informatique-fondamentale_2025/sujet.txt`, lu en entier, contient une fiche JSON de provenance. Elle désigne la composition commune MP et MPI du 18 avril 2025. La référence au fac-similé et les indications de la couverture concordent avec le registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2025.py`.

L'énoncé intégral a été lu dans `data/sources/annales/ens_mp-mpi_informatique-fondamentale_2025/sujet.txt`. Le PDF voisin confirme la garde, l'épreuve nº 10 de 14 h à 18 h, le titre *Forêts de factorisation* et les douze pages numérotées. Les deux corrigés conservent l'intitulé MPI demandé. Aucun rapport de jury n'est fourni avec ce sujet.

**Figures.** Les schémas des exemples 6, 7 et 12 et l'algorithme de la figure 1 ont été contrôlés dans le PDF local. Les traits et flèches disparaissent en partie dans le texte extrait. Les légendes, la définition des arbres et la lecture du PDF permettent de lever ces ambiguïtés. Les arbres des Q8 à Q10 sont des constructions proposées dans le corrigé. Aucune question ne reste en attente d'une lecture graphique.

## Corrections de fond

La comparaison avec les deux versions locales du corrigé commun MP–MPI, dans `data/generated/corriges/`, fait ressortir deux erreurs majeures. Les fichiers de la composition commune sont restés inchangés.

- **Q25 — Dépendance de la constante.** La borne $3n$ retenue dans la version commune fait intervenir la taille des matrices. La question demande une borne qui dépende uniquement de l'alphabet. Dans chaque sous-mot récursif, le facteur initial de longueur deux disparaît et aucun nouveau facteur de longueur deux n'apparaît. La récurrence sur le nombre de ces facteurs distincts donne $5|\Sigma|^2$. Elle traite aussi les occurrences qui se chevauchent, les sous-mots vides et le cas d'une seule occurrence retenue.
- **Q31 à Q34 — Valeur du produit central et complexité.** La version commune propose de remplacer la valeur unique de la ligne 18 par le produit de tous les enfants intermédiaires. Un tel parcours peut coûter un temps arbitrairement grand à hauteur fixée. Après correction de la ligne 15, la présence d'un enfant intermédiaire impose au moins trois enfants au père. Les enfants entiers ont donc la même image idempotente. Une seule lecture de cette image suffit quel que soit leur nombre. Les deux nouvelles versions gardent la ligne 18 et justifient le coût local constant.

## Points de lecture de l'énoncé

| Repère | Portée | Vérification et choix de rédaction |
|---|---|---|
| Exemple 6, p. 4 | Coquille | La phrase sous l'arbre de $ab$ annonce 0. La définition, Q4 et le dessin donnent 1. |
| Q14 à Q17, p. 6 | Domaine des coupures | Seuls les préfixes stricts non vides interviennent. Ajouter l'indice du mot entier pourrait rendre $y$ vide. La preuve traite séparément le cas d'une coupure unique. |
| Q23 et Q24, p. 7 | Domaine du morphisme | Pour un $u_i$ vide, on utilise directement l'image de $ba$. La construction de Q24 suit les hypothèses de cette question. En Q25, l'extension de la page 8 est admise. |
| Q26, p. 9 | Indice isolé dans le PDF | Le texte extrait demande de calculer $w$, déjà fourni. La lettre apparaît en indice dans le PDF. La définition immédiatement précédente et Q27 conduisent à calculer le tableau $T_w$. |
| Q28, p. 10 | Nom d'un nœud | Le dessin et les intervalles attribuent le préfixe $ab$ à $e$. La dernière remarque le désigne une fois par $f$. La feuille $f$ est en position 3. |
| Q30 et Q31, p. 9 à 12 | Notations | Les produits ont lieu dans $S$. La variable de la ligne 14 est $v_g$, appelée $v_d$ page 12. L'indice fourni à `EnfantIndice` appartient à l'intervalle du nœud. |
| Q31, figure 1, p. 11 | Erreur qui change le résultat | Le PDF répète $\ell=r$ à la ligne 15 après le retour de la ligne 8 pour ce même cas. Sur $aba$ et la requête $(2,3)$, le programme imprimé renvoie 0 tandis que le facteur $ba$ a pour image 1. Le test $r=\ell+1$ distingue les enfants adjacents comme l'indique le commentaire. |
| Q32 à Q34 | Coûts | La construction de l'arbre est comptée une fois. La borne de Q33 vaut par requête sur l'arbre disponible. Les primitives d'accès et de produit sont celles admises par l'énoncé. |

## Contrôles réalisés

- **Couverture.** Les deux versions suivent les cinq parties et les 34 questions, de Q1 à Q34 sans omission. Le guide inclut des rappels de cours et 48 indications, réparties avant les 34 solutions. Sa taille dépasse deux fois celle du brut.
- **Preuves.** Vérification de l'ordre de composition en Q5, des deux inclusions de Q6 et Q7, des étiquettes et arités de Q8 à Q10, de la translation injective en Q16 et de tous les nombres de blocs en Q17. En Q22, les cas où l'une des matrices extrêmes est nulle sont inclus. Le produit inversé requis en Q23 correspond bien à l'image de $ab$.
- **Constructions.** Sur l'alphabet à deux lettres, les arbres de Q17 ont été contrôlés pour tous les mots non vides de longueur au plus 7 et toutes les images des lettres modulo 2 à 5, soit 13 716 cas. Pour Q25, le contrôle a porté sur 4 124 cas de produit non nul, avec des matrices de taille 1 à 3 et des mots de longueur au plus 8. Les contrôles ont porté sur le mot reconstitué, la règle d'idempotence et la hauteur.
- **Programmes.** Les quatre blocs Python sont identiques dans les deux versions. Ils ont été testés sur les 126 mots non vides de longueur au plus 6 sur deux lettres, avec le morphisme de parité puis avec des transformations non commutatives sur deux états. Pour chaque mot, les valeurs de la table et les réponses obtenues sur tous les arbres admissibles énumérés ont été comparées à une lecture directe. Les essais ont couvert 4 205 arbres pour la parité et 4 302 pour les transformations. Les accès aux nœuds ont été simulés sur ces arbres. L'algorithme de construction linéaire du théorème 1 est admis par le sujet.
- **Cas ciblés.** L'exemple 11 donne bien (OUI, NON, NON, OUI). L'exemple 12 reproduit l'erreur de la ligne 15 et sa correction. Une requête sur les positions 2 à 7 de $a^8$ découpé en quatre blocs $aa$ vérifie aussi le cas de deux enfants intermédiaires. Les listes vides et les répétitions d'intervalles sont prises en compte.
- **Forme.** Contrôle local des en-têtes, des sections, de l'ordre des questions et des délimiteurs. Les formules ont été soumises au moteur KaTeX du dépôt. Aucune figure externe ni métadonnée supplémentaire n'est requise.
