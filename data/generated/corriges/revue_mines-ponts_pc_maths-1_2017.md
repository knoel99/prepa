# Revue — Mines-Ponts PC — Maths 1 2017

**Périmètre.** Rédaction originale à partir du texte extrait fourni. Les questions Q1 à Q24 sont traitées dans les deux versions. Aucun rapport de jury ni aucune copie tierce n'ont été fournis.

**Limite de la figure et reconstitution (Q1–Q5, Q23–Q24).** Les numéros des salles sont visibles, pas les traits représentant les tubes. L'exemple donne exactement les voisines de la salle 2 : 1, 3 et 5. Cette seule information ne suffirait pas à remplir $B$. On peut néanmoins retrouver le seul graphe de communications entre salles distinctes compatible avec la loi (1) dont Q4 demande de vérifier la stationnarité :

- Notons $d_i$ le nombre de voisines de $i$. Les tubes se parcourent dans les deux sens. Pour qu'une loi $\pi$ soit stationnaire, la masse reçue en $i$ doit être $\pi_i$. En divisant cette condition par $d_i$, on obtient
  $$\frac{\pi_i}{d_i}=\frac1{d_i}\sum_{j\sim i}\frac{\pi_j}{d_j}.$$
- Le quotient $\pi_i/d_i$ est donc la moyenne des quotients aux salles voisines. Là où le maximum est atteint, toutes les voisines ont aussi cette valeur. Le graphe est connexe : la stricte positivité de $A^2$, donnée en partie IV, assure même un trajet en deux pas entre toute paire de salles. Le maximum se propage donc à toutes les salles.
- Comme $d_2=3$ et $\pi_2=3/16$, le quotient commun vaut $1/16$. La loi (1) impose ainsi quatre voisines pour 1 et trois pour chacune des autres salles. La salle 1 communique avec toutes les autres. La salle 4 ne communique pas avec 2 ; pour avoir trois voisines, elle doit communiquer avec 1, 3 et 5. Les degrés de 3 et 5 sont alors atteints : il n'y a pas de liaison supplémentaire entre elles.

La propriété annoncée en Q4 sert ici à restituer le schéma manquant ; la solution de Q4 vérifie ensuite la stationnarité **directement** pour la matrice reconstituée. Aucune symétrie n'a été postulée à partir de la seule disposition des numéros.

**Contrôles.** Les colonnes de $B$ somment à 1, tandis que la stochasticité de la partie III est définie par lignes. En Q15, l'espace étudié est bien le noyau de $A^p-I_n$. En Q22, la simplicité démontrée est algébrique. En Q23, la limite est celle des moyennes de puissances de $B^{\mathsf T}$. Aucune question ne reste non traitable faute de figure et aucun autre point d'incertitude n'a été relevé.

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0
