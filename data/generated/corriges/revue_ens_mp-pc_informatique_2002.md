# ENS MP-PC — Informatique 2002 · Revue

## Source et couverture

Le fichier `sujet.txt` a été lu en entier. Il contient huit sauts de page et aucun texte exploitable. La rédaction et la revue s’appuient sur la lecture intégrale des huit pages du fac-similé `sujet.pdf` conservé dans le même répertoire du dépôt.

Le dessin de l’arbre de 83 et la figure 1 sont lisibles dans le fac-similé. La question 2.4 suit le pseudo-code imprimé, notamment le cadre initial `(0, [])` au fond de la pile, l’insertion du résultat `renv(liste_res)` lors d’un dépilement et le retour de la tête de la liste finale.

Les deux corrigés couvrent les 29 questions, en conservant la numérotation propre à chaque partie. Ils traitent les trois sous-questions de 4.8 et les quatre conditions de 5.1 dans leurs sections respectives.

## Points d’énoncé traités

| Repère | Nature | Traitement dans les deux versions |
| --- | --- | --- |
| Parties 2 et 3 | Domaine implicite | La base entière doit satisfaire $b\ge 2$ pour que l’exposant maximal soit défini comme dans le sujet. |
| 2.3 | Renvoi erroné et spécification abrégée | La fonction `R` est définie en 1.2. `dec1` est appelée sur un naturel strictement positif et choisit l’exposant maximal annoncé dans le préambule de la partie 2. |
| 5.1 | Convention d’extraction | Les indices d’une sous-suite sont strictement croissants. Autoriser une application d’indices constante rendrait la condition (d) triviale. |
| 5.2 | Omission dans la comparaison au mot vide | La comparaison stricte au mot vide s’applique aux mots non vides. Avec le mot vide lui-même, la règle contredirait l’irréflexivité. |
| 5.2 | Hypothèse stricte qui empêche l’équivalence annoncée | La deuxième règle imprimée exige une comparaison stricte des suffixes. Même en corrigeant la règle du mot vide, les mots de deux lettres $i\,0$ forment une antichaîne pour le plus petit ordre ainsi engendré sur les mots de l’alphabet $\mathbb N$. Les deux versions donnent le contre-exemple, complètent la règle par le cas de suffixes égaux et de premières lettres strictement comparées, puis démontrent l’équivalence pour l’ordre de plongement ainsi obtenu. |

## Vérification des solutions

- En 2.4, le variant décroît à l’empilement comme au dépilement et le cadre d’arrêt produit une liste à un élément, y compris pour l’entrée 0.
- En 2.6, le retour au rang 2 utilise l’injectivité du changement de base. Le calcul donne $g_2=10$ et $g_4=1025$. Le minorant au rang 1000 suffit pour l’inégalité stricte demandée.
- En 2.7 et 2.8, les calculs sur les grands exposants se font sur leurs arbres. Les incréments numériques portent sur des chiffres. La preuve de terminaison des retenues utilise la valeur de l’arbre comme mesure mathématique.
- En 3.6, l’induction porte sur la borne $A$, qui peut être un arbre quelconque. En 3.9, la canonicité après changement de base est justifiée par l’ordre des exposants et la conservation des multiplicités.
- En 4.5, chaque remplacement garde le préfixe fixé par la minimalité. En 4.8, les trois images sont justifiées par des isomorphismes de segments initiaux et les règles imposées à $\psi$.

Des essais locaux ont contrôlé la figure 1, l’évaluation et le changement de base sur 3 507 entrées, puis l’addition et la multiplication sur 6 300 paires chacune. Les quatre valeurs de Goodstein aux rangs 2 à 5 concordent avec le calcul. Le guide contient un bloc d’indication avant chaque solution et dépasse de plus de 60 % le volume du brut en mots comme en caractères.
