# ENS PC — Mathématiques-informatique 2004 · Revue

## Source et périmètre

La notice `data/sources/annales/ens_pc_mathematiques-informatique_2004/sujet.txt` a été lue en entier. Elle identifie un cahier commun aux filières MP et PC et ne contient aucune question. Le texte extrait du dossier commun ne comporte que des sauts de page. Les onze pages du scan local `data/sources/annales/ens_mp-pc_mathematiques-informatique_2004/sujet.pdf` ont donc été lues, de la garde à la fin de Q5.4. La couverture ULC 420 confirme la session 2004, la durée de quatre heures et, pour le groupe I de PC, les ENS de Paris et de Lyon.

Les deux versions PC reprennent les cinq parties et les 23 questions du cahier. La relecture a confronté les démonstrations au scan et aux corrigés MP-PC présents dans le dépôt. Aucune erreur de fond n’a été relevée dans les résultats communs. Les précisions ci-dessous distinguent les retouches de rédaction des difficultés propres à l’énoncé.

## Points relus et corrections retenues

| Repère | Origine et portée | Traitement dans les corrigés |
|---|---|---|
| Garde et préliminaires | Consignes contradictoires sur la calculatrice. | La garde l’interdit et les préliminaires l’autorisent. Tous les calculs se font à la main. |
| Q1.2 | Précision mineure sur la modification du tableau. | La colonne $k$ est la seule susceptible d’être réécrite. Si la boucle est vide ou si toutes les colonnes précédentes sont nulles, aucune écriture n’a lieu. |
| Q1.4 à Q1.6 | Risque de confusion entre les deux noyaux. | Le rang est commun à la matrice et à sa transposée. On le retranche toujours du nombre initial de colonnes. Le guide donne un exemple où le noyau lui-même change après orthogonalisation. |
| Q2.1 et Q2.2 | Cas limite du degré un. | Deux retraits dans une arête donnent le vide comme ensemble. Pour la composée des bords, on utilise directement la nullité de $d_0$. |
| Q3.2 | Indices et coût du programme. | Le pseudo-code suit les conventions de `GS1` et `GS`. Les indices des faces commencent à zéro, les numéros des simplexes à un. Le coût inclut la mise à zéro du tableau et les retours immédiats. |
| Q3.3 | Imprécision de l’énoncé qui affecte la lecture de l’hypothèse et du degré. | Seules les faces propres non vides sont requises. Pour un simplexe de dimension $p$ positive, son bord est de degré $p-1$. Quand le critère de création est satisfait, le cycle construit est de degré $p$. L’ajout d’un sommet est aussi traité. |
| Q4.3 | Omission du degré dans la définition imprimée de $c_p$. | On compte les simplexes critiques de dimension $p$. Lors de la reconstruction, l’écart de la somme arrêtée au degré $m$ compte exactement les ajouts isolés qui font diminuer le nombre de Betti de ce degré. |
| Q4.4 | Coquille dans la substitution demandée. | La mention $K'=K'$ se lit $K'=K$. La somme vide au degré précédent permet d’inclure le cas zéro. |
| Q5.1 à Q5.3 | Précisions sur les permutations et les préfixes. | On complète un interrogatoire interrompu dans un ordre fixé. Un prolongement strict précède son préfixe. La comparaison porte sur les rangs des réponses positives après inversion de la dernière réponse. |
| Q5.4 | Convention sur l’entrée vide, importante pour interpréter l’efficacité. | On écarte du décompte la seule paire susceptible de contenir le vide. La borne obtenue assure, pour les deux exemples, l’existence de deux entrées non vides que la dernière question doit distinguer. |

## Figures et contrôles

Les figures 1 et 2 et les diagrammes (3) et (4), absents de la notice PC, sont lisibles sur le scan commun. La description sous la figure 1 précise que le triangle de gauche se limite à son contour. Pour le complexe de droite, le tableau des incidences confirme que seuls les triangles $bcd$ et $def$ sont pleins. La figure 2 retire l’arête $ef$ et le triangle $def$. Aucune lecture graphique incertaine ne subsiste.

Une transcription en mémoire des deux programmes a été testée en arithmétique rationnelle exacte. Les rangs obtenus par orthogonalisation ont été recoupés par élimination.

| Complexe | Effectifs des degrés 0, 1 et 2 | Rangs des bords de degrés 1 et 2 | Trois premiers nombres de Betti | Caractéristique d’Euler |
|---|---|---|---|---|
| Figure 1, gauche | 3, 3, 0 | 2, 0 | 1, 1, 0 | 0 |
| Figure 1, droite | 7, 9, 2 | 6, 2 | 1, 1, 0 | 0 |
| Triangle plein | 3, 3, 1 | 2, 1 | 1, 0, 0 | 1 |
| Trois sommets isolés | 3, 0, 0 | 0, 0 | 3, 0, 0 | 3 |

Les tests incluent aussi le complexe vide, le tétraèdre plein et des matrices rectangulaires, y compris de largeur ou de hauteur nulle. Pour les six contractions de Q3.5, on a contrôlé à chaque étape l’unicité du simplexe contenant strictement la face retirée, la fermeture du complexe restant et la conservation des nombres de Betti.

Pour les deux complexes de la figure 1, le décompte sur les ordres fixes a été vérifié pour chaque choix du dernier sommet. La preuve pour les ordres adaptatifs repose sur la propriété (‡) et les inégalités de Morse. Chaque version comporte 23 solutions. Le guide contient 46 indications. Les expressions mathématiques ont été vérifiées avec KaTeX.

## Limite d’interprétation

L’affirmation finale sur l’entrée vide demande une convention. Sur un ensemble à un sommet dont le singleton est un simplexe, il n’y a aucune partie évasive au sens de Q5.4. Si le programme doit aussi rejeter l’entrée vide et ne connaît son entrée que par les réponses, il doit pourtant poser une question. La distinction disparaît pour les deux conclusions demandées sur la figure 1, puisque la paire évasive garantie est formée de deux parties non vides.
