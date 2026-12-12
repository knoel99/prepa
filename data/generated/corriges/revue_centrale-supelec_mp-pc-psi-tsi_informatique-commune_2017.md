# Revue du corrigé — Centrale-Supélec MP-PC-PSI-TSI, Informatique commune 2017

**Périmètre.** Les 26 demandes, de I.A.1) a) à III.E.3), sont traitées dans les deux versions. Aucun rapport de jury n’a été fourni ; aucune convention discutée ci-dessous n’est attribuée au jury.

**Figures et annexes.** La figure 1 est illustrative. La structure du tableau de PI de la figure 2 est lisible et décrite dans le texte. Pour la figure 3, les descriptions des six tables donnent les colonnes, les clés et la signification des valeurs `NULL` nécessaires aux requêtes. Aucune réponse n’exige une mesure sur une figure manquante.

**Conventions et points d’incertitude :**

- **Q1–Q2, bornes de la zone.** Le code interprète `cmax` comme la largeur géométrique d’un carré fermé, bords compris. La variante où `cmax` compte les positions est explicitée avec sa capacité correspondante.
- **Q4, histogramme.** La description suppose une photo non vide et un calcul de taille sans débordement. Pour les types NumPy de faible capacité, le guidé précise la conversion des extrêmes en entiers Python.
- **Q8–Q9, surfaces.** « Déjà explorée » est interprété comme « exploration terminée ». Le type SQL `integer` n’a pas de capacité précisée dans le sujet : la borne est donnée en fonction de la coordonnée maximale, et la valeur sur 32 bits signés est conditionnelle.
- **Q18 et Q24, type de la longueur.** La mention d’un entier en III.A ne concorde pas en général avec la longueur euclidienne et le résultat flottant de III.E.1. Le corrigé donne le classement non arrondi et la modification permettant un stockage entier, avec son effet sur les ex æquo. L’annotation de retour de III.E.1 est écrite sous la forme Python valide `-> tuple`.
- **Q19, Q22 et Q24, tailles impaires.** La sélection conserve la moitié supérieure ; l’assemblage retire si nécessaire le dernier enfant pour garder l’effectif demandé. Pour le croisement de deux chemins de longueur impaire, la seconde tranche contient l’élément supplémentaire.
- **Q24–Q25, sens du résultat.** L’algorithme initial rend le meilleur chemin de la dernière population. La variante élitiste garantit la non-dégradation entre populations successives, ce qui est plus fort que le seul archivage du meilleur chemin rencontré.

**Compteurs de revue :**

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0
