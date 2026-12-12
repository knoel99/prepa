# ENS MP — Mathématiques-informatique 2002 · Revue

## Source et périmètre

Le fichier `data/sources/annales/ens_mp_mathematiques-informatique_2002/sujet.txt` a été lu intégralement. Il contient une notice bibliographique qui identifie **Autour des carrés latins**, épreuve commune aux filières MP et PC, groupe I, des ENS de Paris et de Lyon. Les questions ne figurent pas dans cette notice.

Le fac-similé du dépôt, `data/sources/annales/ens_mp-pc_mathematiques-informatique_2002/sujet.pdf`, fournit les huit pages de l'épreuve. La couverture confirme la session 2002, les filières, les écoles, la durée de quatre heures et l'interdiction de la calculatrice. Le titre apparaît en page 2. Les huit pages ont été lues, y compris les notations, les deux figures et le programme final.

Rédaction directe à partir de l'énoncé. La revue porte sur les deux corrigés rédigés pour cette fiche. Aucune copie de candidat n'est évaluée et aucune appréciation n'est attribuée au jury.

## Vérification de la couverture

- **Pages 2 et 3, Q1.1 à Q1.8.** Les huit solutions traitent la forme d'Hermite par opérations sur les colonnes, les équations entières et les deux critères modulaires. La figure 1 est lisible en page 3.
- **Pages 4 et 5, Q2.1 à Q2.9.** Les neuf solutions couvrent les classes d'équivalence, le lien avec les groupes, l'orthogonalité et les constructions de carrés magiques. Les entrées des carrés magiques commencent à zéro.
- **Pages 5 à 8, Q3.1 à Q3.10.** Les dix solutions couvrent l'énumération des tailles élémentaires, les tranches et la construction récursive. La figure 2 est lisible en page 6. Le programme `Matrice` de la page 8 est expliqué à la fin de Q3.10.

**Les 27 questions sont traitées dans l'ordre dans les deux versions.** Aucun résultat ne dépend d'une figure illisible ou d'une valeur supposée.

## Points de vigilance et corrections retenues

**Q1.1 à Q1.3 — Cas limites de la figure 1.** L'échange d'une colonne avec elle-même est l'identité. Le premier ensemble d'indices peut contenir zéro, puis le pivot est exclu. La preuve de terminaison utilise la décroissance du minimum strictement positif. Une première ligne nulle ne déclenche aucune itération. La réduction des coefficients sous la diagonale est réservée au cas de déterminant non nul.

**Q1.5 à Q1.8 — Domaine de validité.** L'unicité exige les bornes sur les restes. Pour l'injectivité, la boîte des différences comporte des coordonnées négatives. En Q1.8, le module $1$ est traité avant la réduction d'Hermite, car une matrice singulière peut alors vérifier la condition de coprimalité.

**Q2.3 et Q2.4 — Équivalence et associativité.** Le raisonnement sur les trois bijections utilise seulement le neutre du premier magma et l'associativité du second. L'exemple minimal d'ordre $5$ possède déjà un neutre. On peut donc appliquer Q2.3 pour conclure à partir du défaut d'associativité. La classification des ordres inférieurs justifie la minimalité.

**Q3.1 et Q3.3 — Effet du programme imprimé.** La figure 2 affecte les cases du tableau sans émettre de résultat. La distinction entre parcours et conservation des résultats est nécessaire pour l'énumération. La version proposée copie le tuple à la feuille, avant toute nouvelle affectation, en conservant la dimension initiale.

**Q3.8 — Réserve majeure sur la formulation.** Le texte donne une matrice entière et demande des pivots strictement positifs. Il ne précise pas les hypothèses de signe ni de non-singularité. Le développement du déterminant impose que la dernière entrée de la première ligne et les coefficients diagonaux de $S$ soient non nuls. Si l'un d'eux est nul, la forme de Q1.5 n'est pas définie. Pour une matrice inversible de signes quelconques, on prend la valeur absolue de ces facteurs par changements de signe de colonnes. Le guidé donne un contre-exemple à la formule sans cette précaution. Dans l'application de Q3.10, tous les facteurs concernés sont des modules strictement positifs.

**Q3.8 — Coquille de dimension.** Le vecteur des pivots est de longueur $d-1$, comme la taille de $C$. La lettre $n$ employée dans cette question est lue avec cette valeur.

**Q3.9 et Q3.10 — Passage de la bijection à la multi-bijection.** La récurrence descendante justifie la divisibilité du premier pivot. La multiplication à gauche préserve les pivots ici grâce à la structure triangulaire du facteur. La bijection de Q1.7 porte d'abord sur la boîte des pivots. Les translatées disjointes de cette boîte couvrent la tranche et donnent sa multiplicité. L'argument de Q3.6 traite ensuite toutes les autres directions.

## Contrôles effectués

- Les matrices numériques des deux versions ont été relues dans les fichiers. Les permutations des lignes et colonnes, les deux diagonales et les 16 couples distincts de l'exemple eulérien d'ordre $4$ ont été vérifiés. Les carrés magiques d'ordres $3$, $4$ et $5$ ont exactement les ensembles de valeurs attendus et leurs sommes communes valent respectivement **12, 30 et 60**.
- La procédure $P$ a été comparée à une énumération exhaustive pour les **450 jeux de paramètres admissibles** avec une à cinq boîtes et une capacité de zéro à quatre. Les répartitions coïncident sans doublon.
- Le programme final a été vérifié sur les **868 couples compatibles** formés d'un vecteur de longueurs et d'un nombre de symboles, pour les dimensions de deux à quatre et les longueurs de un à quatre. Pour chaque couple, les effectifs ont été comptés pour chaque symbole dans chaque tranche. Ces essais complètent la démonstration générale.
- Pour la taille $(15,10,6)$ et les 30 symboles de l'exemple du sujet, les modules sont $(5,6)$. Les pivots de la dernière tranche sont $(3,10)$. Le dénombrement sur les 900 cases donne bien deux, trois et cinq occurrences de chaque symbole selon la coordonnée fixée.
- Le rendu Markdown et KaTeX du dépôt reconnaît les 27 solutions du guidé et ses 57 indications. Les 70 blocs mathématiques du brut et les 95 du guidé sont rendus sans erreur. Les formules ont aussi été contrôlées avec KaTeX en mode strict. Le guidé représente environ deux fois le volume du brut.

## Bilan

Aucune question omise et aucun blocage de lecture. Les réserves de Q3.8 sont explicitées dans les deux versions et ne limitent pas la construction finale.
