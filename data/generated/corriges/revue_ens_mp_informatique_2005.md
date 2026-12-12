# ENS MP — Informatique 2005 · Revue

## Source et correspondance de l’épreuve

Le fichier demandé `data/sources/annales/ens_mp_informatique_2005/sujet.txt` a été lu intégralement. Il contient une notice JSON de 680 octets. Les questions et la figure 1 en sont absentes.

Le champ `lien_source` correspond exactement à l’adresse du sujet d’informatique ENS MP-PC dans `src/bellecopie/corpus/banques_donnees/ens_informatique_2005.py`. Le cahier commun est conservé dans `data/sources/annales/ens_mp-pc_informatique_2005/sujet.pdf`. Les six pages ont été lues sur le scan. La couverture ULC 521 indique la session 2005, les groupes MPI et I de MP, l’épreuve commune aux ENS de Paris, Lyon et Cachan, la durée de quatre heures et l’interdiction de la calculatrice. Elle mentionne également le groupe I de PC.

**Figure 1.** Les deux colonnes de la page 3 sont lisibles sur le scan. Elles permettent de vérifier l’ordre des boucles de `TriPaquets1` et `TriPaquets2`, les insertions en fin de paquet, la position de `Longueur[j]` dans la concaténation et la remise à vide des paquets. Aucune réponse ne dépend d’une lecture graphique incertaine.

## Périmètre de la relecture

Le brut et le guidé couvrent les onze questions et leurs subdivisions dans l’ordre du cahier. La partie 1 va de Q1.1 à Q1.3, la partie 2 de Q2.1 à Q2.2 et la partie 3 de Q3.1 à Q3.6. Les deux versions reprennent les titres de partie et la numérotation décimale du sujet.

La vérification porte sur les démonstrations et les pseudo-programmes de ces deux textes. Le corrigé brut et la revue du sujet commun MP-PC déjà présents dans le dépôt ont aussi été consultés, en particulier pour le raccordement des circuits de Q3.6.4. Aucune copie de candidat n’a été notée, et aucune appréciation n’est attribuée au jury.

## Points vérifiés et corrections de rédaction

| Repères | Difficulté ou risque | Traitement retenu |
| --- | --- | --- |
| Q1.1 | La comparaison doit s’arrêter avant tout accès au-delà du mot le plus court. | Test de borne en premier, puis comparaison des longueurs. La fusion précise la recopie dans `SIG` et l’exemple qui atteint le pire coût. |
| Q1.2 et Q1.3 | Des indices égaux sur la clé courante doivent rester en ordre d’arrivée. Un parcours complet de l’alphabet à chaque colonne ferait perdre la borne annoncée. | Traces de toutes les passes, insertion des mots courts en tête et préparation des listes de positions par lettre. Le décompte utilise le coût unitaire des primitives de l’énoncé. |
| Q2.1 | Une fenêtre chevauchant la jonction peut échapper au comptage. | Les deux tests utilisent les fenêtres cycliques. Dans le mot infini, la fermeture d’un préfixe devient une paire intérieure dès le bloc suivant. Chaque entier est traité comme une seule lettre. |
| Q2.2 | La fenêtre initiale est imposée. On ne peut lui appliquer la règle de préférence décroissante. | Le contexte initial est traité par l’arrêt et le bilan des entrées et sorties. La récurrence va de $r=1$ à $r=n$, rang où aucun zéro final n’est imposé. Le dernier appel en échec est compté. |
| Q3.1 et Q3.2 | Les puissances et leurs rotations peuvent donner des doublons. | Les listes excluent les puissances propres. Les deux concaténations sont accompagnées de leurs fenêtres, y compris celles de fermeture. Bézout donne l’invariance par le décalage égal au PGCD des deux longueurs de Q3.2. |
| Q3.3 | Un recouvrement linéaire ne garantit pas une puissance entière. | Le calcul des longueurs de bords est suivi du test de divisibilité, avec preuve du cas où ce test échoue. On distingue le nombre de colliers de la taille de chaque classe. |
| Q3.4 et Q3.5 | Le suffixe peut aussi être préfixe. La convention du sujet exclut le mot entier de ses suffixes. | Le cas du préfixe est traité séparément. Pour caractériser le dernier facteur même quand il est seul, on adjoint le mot entier à l’ensemble des suffixes propres. Le cas de la lettre maximale est distingué dans les prolongements. |
| Q3.6.1 à Q3.6.3 | L’ordre des colliers ne garantit pas à lui seul l’ordre des morceaux émis. | La comparaison des primaires est transportée à leurs puissances par échanges de blocs. Le rang de la lettre augmentée donne la longueur à tester. |
| Q3.6.4 | La bonne longueur ne garantit ni les fenêtres aux jonctions ni la minimalité pour toutes les coupures. | Les circuits partitionnent les arcs. Une identité par récurrence identifie le mot réellement lu à la concaténation. L’ordre des sorties est prouvé puis les premières fenêtres sont suivies lors du changement de sommet initial. |

## Conventions et cas limites

Pour $n=1$, le contexte est vide. Pour $k=1$, l’unique cycle est la lettre 0. Si la longueur de fenêtre dépasse celle du mot, la lecture cyclique annoncée dans le sujet signifie qu’on répète le mot autant de fois que nécessaire. Les procédures sur les tableaux de mots utilisent la case 0 pour la longueur et commencent la lecture des lettres à la case 1.

Les coûts du codage glissant supposent que les opérations sur les indices des tableaux sont unitaires. Les solutions donnent aussi des algorithmes par comparaison directe des fenêtres. Le choix du pseudo-code en français suit la liberté de langage indiquée en page 2.

## Contrôles locaux

- Les distributions de Q1.2 et Q1.3 ont été recalculées et confrontées ligne à ligne aux tableaux. Les permutations obtenues sont respectivement $(2,4,5,3,1)$ et $(2,3,4,1)$.
- Les préfixes carrés du mot de Q2.1 ont été vérifiés pour les alphabets de 1 à 9 lettres. Les listes imprimées en Q3.1 comportent exactement les 16 fenêtres binaires et les 27 fenêtres ternaires attendues, dans l’ordre des départs.
- Les contrôles exhaustifs sur les petites tailles ont porté sur les longueurs de 1 à 6 pour une lettre, de 1 à 10 pour deux lettres, de 1 à 6 pour trois lettres, de 1 à 4 pour quatre lettres et de 1 à 3 pour cinq lettres. Cela représente 3 639 mots, en comptant séparément chaque alphabet. La racine calculée par les bords a été comparée à la première rotation positive fixant le mot. Les caractérisations par suffixes et par rotations, ainsi que les facteurs extrêmes de la décomposition, ont été confrontés à une recherche directe.
- Pour ces 29 couples de paramètres, on a vérifié le parcours par successeurs, le filtre des longueurs, les deux constructions de cycles et l’identité de raccordement de chaque sous-arbre. Pour les 12 couples avec au moins deux lettres et au plus 32 fenêtres, une recherche indépendante du premier parcours complet dans l’ordre lexicographique depuis la fenêtre nulle a confirmé le minimum. Ces tests complètent les preuves générales.
- Les deux textes ont chacun onze sections de solution. Le guide comporte 29 indications, avec au moins une indication avant chaque solution. Sa taille en caractères est environ 1,97 fois celle du brut. Les en-têtes, les bornes des blocs de pseudo-code, les délimiteurs mathématiques, les relations en affichage et l’absence de caractères de contrôle autres que les fins de ligne ont été vérifiés.
