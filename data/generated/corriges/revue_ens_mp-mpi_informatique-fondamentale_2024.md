# ENS MP-MPI — Informatique fondamentale 2024 · Revue du corrigé

## Périmètre

Les deux versions sont des rédactions originales à partir de l’énoncé. Les 37 questions du fichier local sujet.txt ont été relues en entier. Les titres Q1 à Q37 donnent une numérotation continue et chaque solution rappelle le repère en chiffres romains de l’épreuve. Les références de page ci-dessous suivent la pagination imprimée du sujet.

## Figures et transcription

| Repère | Limite du texte extrait | Traitement |
| --- | --- | --- |
| I.1, p. 3 | Le texte conserve les lettres, mais omet les arêtes. La position des lettres seule ne détermine pas le graphe. | Lecture du PDF local. Les arêtes sont $ab$, $bc$, $bd$ et $cd$. Une couverture, un indépendant et un couplage de taille deux sont exhibés et les bornes sont justifiées. |
| VI.1–VI.2, p. 10 | Le texte conserve les cinq lettres, mais omet les arêtes. | Lecture du PDF local. Les arêtes sont $ab$, $bc$, $cd$, $de$, $ea$ et $ce$. Chaque arête donne une contrainte et les vecteurs non admissibles sont repérés par les contraintes qu’ils violent. |
| VI.7, p. 11 | La transcription perd les barres de valeur absolue dans la définition de $\varepsilon$. | Les barres sont visibles dans le PDF local. Le corrigé utilise la distance au seuil $1/2$, ce qui garantit le signe du pas et le respect des bornes par les coordonnées perturbées. |

Le schéma textuel de III.3 est une réalisation construite à partir des conditions de l’énoncé. Les occurrences répétées d’un sommet côté $A_4$ désignent le même sommet.

## Points vérifiés

- **I.2.** La définition des graphes simples fait de $C_2$ un graphe à une arête. La formule pour les cycles commence à $n=2$, conformément au domaine indiqué avant la question.
- **II.2–II.3.** La preuve du premier temps linéaire comptabilise les entrées de listes parcourues et traite les feuilles devenues isolées avant leur retrait de la file. Le second algorithme calcule les trois états demandés en ordre postfixe.
- **III.3–III.4.** Le choix des sommets par classes d’indice décroissant est admissible à chaque étape. Le guidé contrôle aussi que, pour la réalisation de $G_4$, le pire cas annoncé est exact.
- **IV.4–IV.6.** Le temps linéaire demandé en IV.4 suppose que les listes de voisins sont disponibles. Avec la seule matrice de la partie IV, une paire de sommets non lue peut changer la décision, d’où une borne quadratique dans le pire cas. Le coût du balayage matriciel est inclus dans chaque nœud de IV.6, ce qui respecte sa borne globale.
- **V.1 et V.5–V.6.** La borne de taille du noyau, formulée pour les seules instances positives, permet de rejeter les sorties qui la dépassent. V.1 donne également un argument d’existence qui ne suppose aucun calcul rapide de la fonction de taille. V.5 borne les arêtes et les sommets à partir des degrés du graphe résiduel.
- **VI.7–VI.10.** La comparaison des objectifs intervient après la preuve que le vecteur perturbé est admissible. Le cas du pas nul est pris en compte. Le noyau de taille $2k$ est le couple d’instance obtenu avant la résolution exhaustive.
