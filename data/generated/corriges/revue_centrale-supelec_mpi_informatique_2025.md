# Revue du corrigé — Centrale-Supélec MPI, Informatique 2025

## Source et limites

- Source disponible : texte extrait des 14 pages du sujet. Aucun rapport de jury, aucune copie antérieure ni métadonnée source séparée n'ont été fournis.
- **Q19 :** contour absent ; la condition de parité et le test d'impossibilité sont donnés, sans inventer la taille du terrain.
- **Q20 :** les deux dessins sont absents. Les 34 cases de gauche imposeraient 17 cases de chaque couleur pour une couverture ; ce n'est pas une lecture des effectifs réels. Aucune décision particulière non vérifiable n'est donnée pour la droite.
- **Q21 :** contour absent. Le contre-exemple fourni prouve l'insuffisance demandée, mais n'est pas présenté comme le terrain du sujet.
- **Q33–Q37 :** les alignements des points et lettres permettent de lire les gadgets. Le placement de Q37 est transcrit case par case et accompagné d'une majoration indépendante par les capacités.

## Points de vigilance traités

- **Q10–Q11 :** coût compté en lectures et écritures ; le défilement du code ne remet pas à zéro l'ancienne case. Le passage de la capacité 0 à 1 est distingué d'un doublement.
- **Q13–Q18 :** injectivité avant réduction modulo seulement pour des états issus du même départ ; distinction entre égalité de contenu et identité des pointeurs. La table possède les états insérés, la file les emprunte.
- **Q22–Q26 :** « augmentant » est pris au sens usuel de chemin de longueur positive entre extrémités libres. En Q24 l'équivalence pour une suite de sommets fixée exige l'élémentarité dans le sens réciproque. Un contre-exemple et la justification pour les plus courts chemins sont donnés.
- **Q27–Q29 :** `ensemble_hc` reprend le nom du squelette malgré le nom `ensemble_chemins` dans le texte d'introduction. Le parcours imposé construit une famille maximale par inclusion, non nécessairement de plus grand cardinal. Le lemme de Berge caractérise le couplage de cardinal maximum, non la seule maximalité par inclusion.
- **Q38 :** la possibilité de transmettre vrai n'est pas transformée en une obligation. La preuve explicite le choix des polarités, la cohérence des occurrences, le seuil, les deux implications et la question du routage polynomial lorsque l'entrée ne contient pas de dessin.

## Compteurs

Les erreurs comptées sont celles restant identifiées dans le corrigé, non les imprécisions terminologiques de l'énoncé. Le compteur de source inclut les questions dont l'application au dessin demandé reste partielle ; les 38 numéros sont présents dans chaque version.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 3
