# ENS de Lyon Second concours — Informatique 2005 · Revue

## Source et lisibilité

Le fichier `sujet.txt` se réduit à six caractères de saut de page. La rédaction et la relecture s’appuient sur la lecture intégrale du `sujet.pdf` du même dossier, de la couverture à la fin de l’énoncé. Les huit questions, leurs 25 sous-questions et l’exemple introductif de matrice polynomiale sont lisibles sur le scan. Toutes les réponses peuvent être établies à partir de cette source.

## Relecture du raisonnement

| Questions | Points vérifiés |
| --- | --- |
| Q1.3 et Q5.1 | La convolution donne des dérivées. La division finale par $j!$ fournit les coefficients de Taylor et entre dans la borne $M(n)+5n$. |
| Q2.2 à Q3.3 | Les comptes commencent chaque somme à son premier produit. Les majorations strictes concernent la dimension positive fixée par l’introduction. La mention locale $m\in\mathbb N$ en Q2 appelle un cas à part si l’on inclut $m=0$. Les produits vides coûtent alors zéro. Le facteur de ralentissement dépend de $m$. |
| Q4 et Q5.2 | L’arbre préserve l’ordre des facteurs matriciels. Pour Q5.2, une seule moitié est construite récursivement. La translation de ses coefficients fournit l’autre moitié. |
| Q6.3 et Q6.4 | Une entrée de $N_i$ peut avoir le degré $i$. Le coût d’évaluation utilise donc $E(i+1,k)$. Pour la borne au cas carré, les listes de coefficients et de points sont complétées jusqu’à une taille admissible. La sous-linéarité est établie lorsque $m$ est fixé. |
| Q8.2 à Q8.4 | Seuls les coefficients du diviseur de degré inférieur à $n/2$ interviennent dans le calcul du reste une fois le quotient connu. Le coût du quotient est celui admis par l’énoncé. L’arbre de produits est construit une seule fois et sert à toute la descente des restes. |

## Vérifications locales

Les 16 blocs de pseudo-code sont identiques dans les deux versions. Leur exécution avec des scalaires complexes exacts a vérifié les translations, les comptes des produits usuels et de Horner, l’ordre des produits matriciels, les restes et l’évaluation avec des points répétés. Le calcul de $v_n$ par blocs a été comparé au calcul direct jusqu’à $n=64$, en utilisant l’évaluation multipoint de Q8.

Le contrôle de forme a vérifié la numérotation, les indications du guidé, les paires de délimiteurs mathématiques et la présence d’une seule relation par formule affichée. Le guidé représente environ 1,6 fois la taille du brut en octets.
