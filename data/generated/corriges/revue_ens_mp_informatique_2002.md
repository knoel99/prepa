# ENS MP — Informatique 2002 · Revue

## Identification du sujet

Le fichier demandé, `data/sources/annales/ens_mp_informatique_2002/sujet.txt`, a été lu intégralement. Il contient une notice de provenance et un lien vers `ens_info_mp-pc_2002.pdf`. Les questions et les figures ne figurent pas dans cette notice.

Le registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2002.py` associe le même lien et la même description à l’épreuve commune MP-PC. Les huit pages du fac-similé `data/sources/annales/ens_mp-pc_informatique_2002/sujet.pdf` ont été lues dans le dépôt. La couverture porte les références ULC 214 et J. 2034, la session 2002, la durée de quatre heures et la filière MP, groupes M, MP et MPI. Elle mentionne aussi le groupe I des filières MP et PC. La page 2 donne le titre *Ordres pour la terminaison des programmes et suites de Goodstein*.

La rédaction suit ce fac-similé. Le corrigé MP-PC déjà présent dans le dépôt a servi de point de comparaison, notamment pour la question 4.8 et la difficulté de la dernière règle sur les mots. La présente revue porte sur les deux nouvelles versions MP. Aucune appréciation n’est attribuée au jury.

## Couverture

| Partie du sujet | Pages des questions | Repères dans chaque corrigé | Contrôle de fond |
| --- | --- | --- | --- |
| 1. Introduction | 4 | Q1 à Q2 | Antisymétrie, invariant et arrêt de `R`. |
| 2. Décomposition complète d’un nombre dans une base et suites de Goodstein | 4 à 6 | Q1 à Q8 | Arbres, pile, complexité, changement de base, deux additions et produit. |
| 3. Un ordre sur les arbres | 6 et 7 | Q1 à Q9 | Descente sur les arbres quelconques, restriction aux arbres ordonnés et arrêt des suites. |
| 4. Un autre ordre sur les arbres | 7 et 8 | Q1 à Q8 | Ordre total, comparaison, successeur, descente minimale, identité et trois calculs de $\psi$. |
| 5. Un ordre sur les mots | 8 | Q1 à Q2 | Quatre implications pour l’équivalence de Q1, examen de la règle imprimée et démonstration pour le plongement en Q2. |

Les deux versions suivent les 29 questions dans l’ordre. La numérotation recommence à chaque partie. Les trois cas de 4.8 et les quatre conditions de 5.1 sont regroupés sous leurs numéros respectifs.

## Difficultés de la source et traitement

| Repère | Nature et importance | Décision de rédaction |
| --- | --- | --- |
| 2.1 à 2.8 et 3.8 à 3.9 | Domaine implicite | La base entière est au moins égale à 2. Les bases 0 et 1 ne définissent pas en général l’exposant maximal demandé. Le cas de l’entier nul est séparé. |
| 2.2 | Ambiguïté de formulation | La base fixée intervient dans l’opération unaire d’exponentiation. La lecture où 0 doit aussi être l’unique constante écrite est traitée avec la convention explicite du produit vide. |
| 2.3 | Renvoi mineur et spécification incomplète | La définition de `R` figure en 1.2 malgré le renvoi à 1.1. L’égalité seule ne fixe pas `dec1`. On applique la maximalité de l’exposant donnée page 4. |
| 2.4 | Figures absentes de la notice, lisibles dans le PDF | L’arbre de 83 et le pseudo-code de la figure 1 ont été lus page 5. La trace sur 4 en base 3 est un exemple calculé pour le guide. Elle inclut la dernière affectation après la boucle. |
| 5.1 | Convention nécessaire | Les indices extraits croissent strictement. Une extraction constante rendrait la condition (d) automatique. La croissance des valeurs reste au sens large. |
| 5.2 | Omission dans la première règle | Le mot qui domine strictement le mot vide doit être non vide pour respecter l’irréflexivité. |
| 5.2 | Défaut majeur de la deuxième règle | La comparaison des suffixes est stricte à la deuxième ligne et large à la troisième. Même en excluant le mot vide de la première règle, les règles ne donnent pas l’équivalence annoncée. |

**Contrôle de 5.2.** Sur l’alphabet des naturels, comparer par la longueur puis par la seule dernière lettre fournit un ordre témoin satisfaisant toutes les implications imprimées, avec la restriction au mot non vide. Les mots $(i,0)$ constituent une antichaîne infinie, y compris pour la plus petite relation engendrée. Les deux corrigés traitent séparément ce contre-exemple et la version complétée. Autoriser la comparaison stricte des premières lettres à suffixe identique donne le plongement. Ce cas intervient lorsqu’on rétablit les premières lettres d’une paire de suffixes égaux.

Aucune question n’est laissée de côté pour cause de figure illisible.

## Vérifications mathématiques et algorithmiques

- **2.4 et 2.5.** Pour l’entrée nulle, la liste finale contient la feuille. À chaque empilement, la baisse de la somme des entiers compense l’augmentation de hauteur. Un dépilement réduit la hauteur à somme inchangée. Le décompte des appels d’évaluation inclut toutes les feuilles.
- **2.6 et 3.9.** Les termes calculés aux rangs 2 à 6 sont 10, 83, 1 025, 15 625 et 279 935. À partir du rang 5, l’écart initial de 12 500 avec la puissance de référence perd au plus 995 unités jusqu’au rang 1000. La croissance stricte du changement de base est prouvée avant son utilisation. La stabilité de l’arbre est démontrée avant la soustraction.
- **2.7 et 2.8.** Les deux appels récursifs d’une retenue diminuent la taille du premier arbre. Les rangs restent des arbres. Le compteur d’un bloc ne dépasse pas le chiffre maximal.
- **3.4 à 3.7.** La preuve enlève un bloc initial maximal de lettres égales. L’induction porte ensuite sur la borne du segment, même quand cette borne n’est pas ordonnée.
- **4.1 à 4.7.** La transitivité est établie avant son emploi pour l’irréflexivité. Chaque remplacement dans la descente minimale conserve le préfixe déjà fixé. Le successeur ajoute une feuille en tête du mot des fils gauches, celui de la partie 3 l’ajoute en fin de mot.
- **4.8.** Les applications croissantes entre segments sont construites dans les deux sens. Le groupe d’indice maximal ajouté dans le sens retour garantit que le décodage reste possible si le dernier bloc est vide. La troisième valeur suit de la conservation d’une borne supérieure.
- **5.1 et 5.2.** L’extension de l’ordre est vérifiée sans cycle. L’extraction par couleurs est démontrée. La suite de suffixes conserve le préfixe choisi et les trois positions possibles d’une bonne paire sont examinées.

Des essais locaux en mémoire sur une transcription des algorithmes ont donné les résultats suivants.

| Essai | Domaine | Résultat |
| --- | --- | --- |
| Pile, variant, évaluation, croissance et conservation de l’arbre au changement de base | Bases 2 à 8 et entiers de 0 à 500, soit 3 507 entrées | Concordance avec la construction récursive et la réécriture dans la base suivante. |
| Somme et produit | Bases 2 à 8 et deux opérandes de 0 à 39, soit 11 200 couples par opération | Arbres identiques aux décompositions des résultats entiers. |
| Comparateur de 4.3 | Les 197 arbres de taille au plus 6, soit 38 809 couples | Accord avec la définition. Irréflexivité, totalité et transitivité vérifiées sur cet ensemble, ainsi que la domination des fils et les successeurs représentés. |
| Comparaison des blocs de 4.8 | Les 364 mots de longueur au plus 5 sur trois lettres ordonnées, soit 132 496 couples | Accord avec la définition récursive du second ordre. |

Ces essais finis complètent les démonstrations. Le guide contient 48 indications réparties avant les 29 solutions. Son volume en caractères dépasse 1,6 fois celui du brut. Les titres, l’avertissement, la signature, les délimiteurs de formules et la séparation des relations en bloc ont été contrôlés dans les deux fichiers.
