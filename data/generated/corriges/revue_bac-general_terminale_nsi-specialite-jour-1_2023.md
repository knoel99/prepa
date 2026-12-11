# Revue — Bac général Terminale — NSI (spécialité) — jour 1 2023

## Périmètre et résultat

Les dix pages de `sujet.txt` ont été lues intégralement. Le `sujet.pdf` local de code 23-NSIJ1ME1 a servi à vérifier les informations graphiques. Les deux versions couvrent les **22 questions numérotées**, dont six à l’exercice 1, cinq à l’exercice 2 et onze à l’exercice 3, ainsi que les huit sous-questions lettrées.

## Limites de l’extraction texte

| Passage | Information perdue | Traitement dans les corrigés |
| --- | --- | --- |
| Exercice 1, page 2 | Soulignement des clés primaires dans les schémas de `Clients` et de `Commandes`. | Le PDF confirme le soulignement de `id` dans les deux relations. Les colonnes et les quatre lignes de la figure 1 restent lisibles dans le texte. |
| Exercice 2, figure 1, page 4 | Traits du graphe et étiquettes des liaisons 3, 4 et 5. | Les cycles, les trajets RIP et les chemins de coût minimal sont établis à partir des six liaisons vérifiées dans le PDF. Le guidé en donne la liste. Le trajet manuel de Q2 est déterminé par les tables du texte. |
| Exercice 2, Q5, page 5 | Mise en exposant du numérateur dans la formule du coût. | Le PDF confirme le numérateur $10^{10}$. Le classement des débits se déduit de la proportion inverse et du tableau des coûts, tous deux lisibles dans le texte. |
| Exercice 3, figure 1, page 6 | Carte coloriée de la France métropolitaine. | La carte illustre l’objectif. Les méthodes Python se déduisent de la définition du voisinage et des étapes de l’algorithme données dans le texte. |

## Points de relecture

- **Exercice 1, Q6.** Une jointure directe avec les mots-clés proposés donne une ligne par commande admissible. Les corrigés interprètent « différents clients » comme une ligne par identifiant. La sous-requête sélectionne ces identifiants avec `DISTINCT`, ce qui évite les répétitions pour un même client et conserve les clients homonymes.
- **Exercice 2, Q1 et Q3 à Q5.** La panne d’une liaison laisse le graphe connexe. Le guidé précise que l’acheminement après la panne suppose des tables adaptées. Les sauts RIP sont comptés entre routeurs et les coûts de raccordement des sites sont nuls selon les conventions de l’énoncé.
- **Exercice 3, Q10 et Q11.** Le choix porte sur le nombre total de voisines d’une région encore non coloriée. En cas d’égalité, le test strict conserve la première région rencontrée. Le coloriage suit l’algorithme demandé sous la précondition de Q4 sur la palette. Le cycle à six régions du guidé vérifie que cet ordre glouton peut utiliser trois couleurs alors que deux suffisent.

## Vérifications locales

- Reproduction du résultat de la sélection de Q2 et exécution des quatre requêtes proposées dans SQLite en mémoire. La jointure a été vérifiée avec plusieurs commandes à la même date et deux clients homonymes.
- Vérification de la connexité après chacune des six coupures et énumération des chemins simples pour contrôler les coûts, les sauts et les premiers relais des tables RIP et OSPF.
- Exécution des extraits Python des deux versions sur des cas limites, sur tous les graphes simples à cinq sommets et sur le cycle à six sommets présenté dans le guide.
- Contrôle des en-têtes, de la numérotation, des indications, des blocs mathématiques et de l’encodage. Le guidé dépasse 1,2 fois la taille du brut.
