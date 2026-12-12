# Revue — Mines-Ponts MP — Informatique 2023

- **Périmètre :** les deux corrigés traitent Q1 à Q27 d'après le texte extrait. Aucun rapport de jury ni aucune copie antérieure distincte n'a été fourni.
- **Q1 :** le remplissage de la petite grille n'est pas conservé dans l'extraction, mais les indications des lignes et des colonnes suffisent à reconstruire la solution sans hypothèse graphique.
- **Q15 :** l'expression « les $z-1$ premières cases » du texte est décalée par rapport à la numérotation depuis zéro. Le code part de `explore p0 0` et maintient le préfixe des **$z$ premières cases**, de numéros 0 à `z - 1`. Avec un appel arbitraire n'en garantissant que $z-1$, la case `z - 1` pourrait rester inconnue ; un parcours ne décidant que les cases à partir de `z` ne pourrait pas en général la compléter avec l'extenseur trivial.
- **Q19 :** le nombre d'états annoncé est celui de la construction de Glushkov appliquée à l'expression effectivement choisie, avec séparateurs `BB*` et puissances de $N$ développées.
- **Q20 :** le texte conserve les états et les étiquettes, mais pas les traits et les pointes des flèches. Les cinq couches, les filtres successifs, l'initial et le final sont déterminés indépendamment du dessin. La table complète des arcs et des marquages est fournie **sous la lecture graphique explicitée** ; le sens des transitions de l'original ne peut pas être certifié sur cet extrait seul. C'est la seule réponse numérique conditionnelle à une figure.
- **Q24 à Q27 :** la projection suppose un chemin acceptant. L'absence de chemin n'est pas assimilée à un mot tout inconnu. Le critère d'arrêt de la propagation compare les couleurs et ne suppose ni identité physique des copies, ni existence d'une solution globale au point fixe.
- **Couverture :** aucune question entièrement laissée sans traitement ; la réserve partielle de Q20 est indiquée dans les deux versions.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
