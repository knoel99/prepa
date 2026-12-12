# ENS MP — Informatique 2006 · Revue

## Source et périmètre

Le fichier [sujet.txt demandé](../../../../sources/annales/ens_mp_informatique_2006/sujet.txt), lu intégralement, contient une notice JSON sans questions. Son champ `lien_source` désigne exactement le document enregistré pour l’épreuve commune MP-PC dans [le registre de la session](../../../../../src/bellecopie/corpus/banques_donnees/ens_informatique_2006.py). Le [cahier numérisé conservé dans le dépôt](../../../../sources/annales/ens_mp-pc_informatique_2006/sujet.pdf) a donc servi d’énoncé. Sa garde porte le code 60.20M, le titre « Ordre topologique et circuits booléens » et la mention de la filière MP, groupes MPI et I. La durée est de quatre heures, sans calculatrice. Le cahier de mathématiques-informatique de la même session est une épreuve distincte.

Les neuf pages ont été lues, conventions et figures comprises. Les dessins des pages 2, 3 et 7 et le pseudo-code de la page 4 sont lisibles sur le scan. Aucune flèche ni valeur n’a dû être supposée. Les corrigés sont rédigés pour la fiche MP. Les textes du lot commun MP-PC ont également servi de point de comparaison. La vérification porte sur les solutions et sur leur conformité à l’énoncé. Aucun rapport de jury n’est joint à ces deux dossiers.

## Couverture des questions

- **Q1.1 à Q1.5, pages 2 à 5.** Ordre et permutation inverse, listes de parents, degrés et tri, trace de la figure 1, fermeture par unions puis par minima sur les chaînes. Les fonctions demandées sont écrites en pseudo-code français, autorisé page 2.
- **Q2.1 à Q2.4, pages 5 à 7.** Tables, spécialisations, lecture du circuit, construction équilibrée et preuve des six conditions de complétude.
- **Q3.1 à Q3.5, pages 7 à 9.** Accessibilité par carrés successifs, optimalité, adressage, branchements, poids exact et dénombrement.

Les deux textes conservent les quatorze numéros principaux du sujet. Les subdivisions de chaque question figurent dans sa solution.

## Difficultés de lecture et corrections

**Q1.4, ligne 25 — coquille de notation.** Le scan imprime `Q[k] = faux` dans une boucle sans condition à cet endroit. Il s’agit de l’affectation `Q[k] ← faux`. Sans elle, la marque du sommet 5 subsisterait lors du traitement de 4 et empêcherait sa prise en compte. Les deux traces donnent les valeurs à l’entrée de la boucle externe et à la fin, dans l’ordre exact des ajouts en tête.

**Q3.2.2(b) — ambiguïté sur l’inégalité.** La conclusion démontrable est $L_\Omega(f)+k\le\operatorname{taille}(C)$. L’identité suivie d’une conjonction donne l’égalité avec une porte supprimable. L’interprétation stricte rendrait l’affirmation fausse.

**Q3.3 — ambiguïté de fond sur la fixation.** La construction conserve les adresses de $Z$ autres que $i$. Si l’unique fils est de type XOR, on impose à la donnée la valeur de l’autre parent, indépendante de cette donnée. Cette valeur peut varier avec les autres bits. Les deux versions distinguent cette opération de la spécialisation par constante définie page 6. Elles donnent un contre-exemple à quatre portes pour lequel les deux choix constants laissent une fonction de taille au moins trois. La borne demandée pour l’adressage est démontrée avec la substitution.

## Points de contrôle

- **Q1.5.** Le choix du plus petit fils libre exclut aussi la réunion de chaînes entrelacées. La preuve de la récurrence sur les minima utilise un plus long chemin entre deux sommets fixés. L’initialisation réflexive intervient après le test des arcs. Le décodage compte chaque élément écrit dans les listes finales.
- **Q2.3 et Q2.4.** Le double cercle reçoit deux conjonctions et donne la majorité. Les parents d’une porte sont distincts et ordonnés par numéro. L’identité interne fournit les copies nécessaires, notamment pour les diagonales. La construction des constantes réutilise la négation déjà obtenue.
- **Q3.1 et Q3.2.** Le produit booléen utilise des arbres de OU binaires. L’identité unaire traite un même facteur fourni deux fois par un seul sommet. L’élimination des portes tient compte des signes, des permutations et des parents qui se confondent.
- **Q3.4 et Q3.5.** Les premiers branchements sont distincts. Les entrées isolées sont retirées avant le comptage des sorties. Le dénombrement englobe les tailles inférieures au seuil et le choix du sommet qui calcule la fonction.

## Vérifications locales

Les deux calculs de fermeture ont été comparés en mémoire à une recherche directe sur les 33 868 graphes dont les arcs vont d’un indice inférieur à un indice supérieur, de zéro à six sommets. Les ensembles accessibles, les arcs irréductibles et la propriété de non-fusion des chaînes concordent avec les tests indépendants.

Pour Q2.2, les tables de deux, trois et quatre variables ont été examinées exhaustivement. Les fonctions non affines possèdent toutes une restriction binaire de type ET et les fonctions non monotones une restriction unaire décroissante. Pour Q3.3, les seize affectations des quatre bits utiles du contre-exemple ont été contrôlées. Aucune des deux restrictions constantes ne figure parmi les 152 tables sur trois bits réalisables avec au plus deux portes.

Le contrôle du rendu local porte sur les formules KaTeX, les quatorze solutions de chaque version et les trente-trois indications du guide. Les encadrés sont placés de sorte que les sous-questions restent dans la solution repliable correspondante.
