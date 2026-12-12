# Revue — Mines-Ponts MP-PC-PSI, Informatique commune 2024

**Périmètre.** Corrigé original des 25 questions établi sur le texte extrait fourni. Aucune copie antérieure ni aucun rapport de jury n’a été fourni. Les indications sont des pistes de résolution, sans attribution au jury.

- **Q9 — Portée du dénominateur.** La lecture retenue est celle d’une fréquence dans la langue française : numérateur et dénominateur portent sur les livres français. La modification correspondant à une lecture littérale de « tout le corpus » au dénominateur est indiquée. La requête traite également les caractères sans ligne d’occurrence française.
- **Q10 à Q14 — Précision.** Les bornes numériques sont celles du calcul exact sur les décimaux du sujet. La terminaison du décodage est justifiée pour un réel codant un message fini terminé par `#`, non pour tout flottant arbitraire de l’intervalle unité.
- **Q15 et Q16 — Graphe.** La description textuelle des couches suffit pour le dénombrement. Pour Q16, la liste des arcs extérieurs et la matrice des arcs internes spécifient le graphe pondéré sans dépendre d’un dessin.
- **Q19 — Coquille dans l’auxiliaire de l’énoncé.** `Obs` est une liste d’entiers et `E` a pour premier indice le symbole observé. La mention « colonne » et l’expression `E[Obs[0][i]]` sont incompatibles avec ces définitions. Les deux corrigés utilisent la ligne `E[Obs[0]]`.
- **Q21 — Limite graphique.** Les nombres et leur disposition verticale subsistent dans l’extraction de la figure 4, mais pas les traits reliant les sommets. L’attribution des étiquettes obliques utilisée est explicitée : $0\to1$ de poids $0{,}1$ et $1\to0$ de poids $0{,}9$. Elle donne le contre-exemple $0{,}30<0{,}36$. La lecture des traits ne peut pas être vérifiée indépendamment sur le texte seul : si ces deux étiquettes étaient interverties, le chemin glouton serait `[0, 1]`, de poids $0{,}54$.
- **Q24 et Q25 — Conventions.** La remontée utilise les prédécesseurs fournis, sans tenter de les recalculer à partir des scores affichés arrondis. La complexité spatiale de Viterbi est donnée hors entrées pour les deux tables demandées ; le guidé distingue aussi le stockage des matrices d’entrée.

**Couverture.** Aucune question n’est entièrement laissée sans traitement faute de figure. La réserve de lecture numérique concerne Q21. Les compteurs du corrigé ne comptabilisent pas comme erreur de rédaction la coquille signalée dans l’énoncé.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
