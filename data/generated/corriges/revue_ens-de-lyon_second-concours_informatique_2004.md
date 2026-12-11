# ENS de Lyon Second concours — Informatique 2004 · Revue

## Source et couverture

Le fichier `sujet.txt` de l’épreuve a été lu en entier. Il contient cinq caractères de saut de page et aucun texte. Le corrigé s’appuie sur les cinq pages du PDF conservé dans le même dossier. La lecture inclut la page de garde, les exemples de générateurs du préambule, la fin de Q1 en page 4 et la suite de Q8 en page 5. Les 16 questions et leurs données sont lisibles sur le scan. Les circuits demandés sont décrits par du texte.

Les deux versions sont rédigées directement à partir du sujet. Le dossier source contient le scan et son extraction texte. Les consignes permettent le langage au choix. Le corrigé utilise Python 3 pour les générateurs.

## Points vérifiés

| Questions | Vérification |
|---|---|
| Q1 à Q4 | Le OU exclusif choisi utilise un NON par cellule. Les générateurs des tableaux appliquent trois origines et trois pas indépendants. La commande du multiplexeur est un nom transmis à chaque rang. |
| Q5 à Q7 | Le seuil d’ordre zéro est vrai, ce qui donne exactement deux entrées valides à la cellule de Q7. Q6 applique le OU exclusif aux seuls seuils adjacents existants, puis copie la dernière case. |
| Q8 et Q9 | La première case de chaque couple est le seuil du tableau réduit. La sélection du couple donne les deux signaux utilisés par la cellule à une négation. Le niveau de récursion distingue les noms des cases de travail. |
| Q10 à Q13 | Les poids extrêmes donnent des sorties constantes. Pour un poids intermédiaire, chaque sortie teste un seuil parmi les seules autres entrées. Le décompte inclut les tables de seuils lors d’un appel autonome. |
| Q14 et Q15 | On compte $N+1$ poids possibles. Le remplissage par des constantes fausses préserve la frontière du thermomètre. Le décompte tient compte des préfixes et suffixes communs à tous les poids. Pour trois entrées, le circuit émet 21 ET, 13 OU et 2 NON. |
| Q16 | La borne inférieure considère des portes NON à des profondeurs quelconques. Chaque porte peut au plus dédoubler les blocs contigus de la chaîne sur lesquels les sorties calculées sont croissantes. La chaîne de $N+1$ états impose autant de blocs, ce qui établit l’optimalité. |

## Vérification des programmes

Les blocs Python des deux versions sont identiques. Leur exécution en mémoire a contrôlé 131 descriptions de circuits et 4 970 évaluations. Les essais couvrent les tables de vérité de XOR et de MUX, les parcours à pas distincts, les thermomètres valides pour les puissances de deux jusqu’à 32, et tous les vecteurs d’entrée de l’inversion complète jusqu’à neuf cases. Ils incluent une plage vide, les poids extrêmes et des parcours décroissants. Les contrôles vérifient l’arité des opérateurs, la définition unique des cases, l’ordre des dépendances et les nombres de portes annoncés. Les récurrences et leurs preuves dans les corrigés traitent les tailles générales.
