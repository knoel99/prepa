# ENS PC — Informatique 2006 · Revue

## Source et périmètre

La [notice PC](../../../../sources/annales/ens_pc_informatique_2006/sujet.txt) a été lue intégralement. Elle identifie le cahier commun et fournit son adresse source, sans transcription des questions. Cette adresse coïncide avec celle de l’épreuve d’Informatique MP-PC dans le [registre ENS de 2006](../../../../../src/bellecopie/corpus/banques_donnees/ens_informatique_2006.py). L’épreuve de Mathématiques-informatique du même millésime a une entrée distincte.

Les neuf pages du [cahier numérisé commun](../../../../sources/annales/ens_mp-pc_informatique_2006/sujet.pdf) ont été lues dans le dépôt. La couverture porte le code 60.20M, le titre « Ordre topologique et circuits booléens » et la mention PC, groupe I, ENS de Paris et de Lyon. Les trois parties, les quatorze questions principales et leurs subdivisions ont été traitées dans les deux versions. Les fonctions sont écrites en pseudo-code français, comme l’autorise la page 2.

La relecture porte sur les deux rédactions PC confrontées au cahier. Le corrigé brut et la revue du cahier commun MP-PC ont aussi servi de points de comparaison. Aucun rapport de jury n’est fourni dans les deux dossiers d’annales. Aucune attente particulière n’est attribuée au jury.

## Figures et conventions de lecture

| Repère | Point contrôlé | Conclusion |
|---|---|---|
| Q1.1.1, page 2 | Sens des flèches et définition du tableau d’ordre | Le chemin de gauche impose la visite 3, 2, 4, 1. Le tableau demandé donne les rangs 4, 2, 1, 3. À droite, les deux branches convergent en 7. |
| Q1.4.1, pages 3 et 4 | Graphe à cinq sommets et figure 1 | Les huit arcs sont lisibles. Le tableau retrace les cinq entrées dans la boucle et l’état final en respectant l’ajout en tête. |
| Q1.4, ligne 25 | Ambiguïté typographique mineure | Le signe d’égalité isolé est lu comme l’affectation `Q[k] ← faux`. Sans cet effacement, le tour 4 trouverait déjà 5 marqué et manquerait le sommet 5. |
| Q2.3.1, page 7 | Entrées des quatre portes | Les entrées 1 et 2 alimentent à la fois le ET de gauche et le OU de droite. Le ET de droite reçoit aussi l’entrée 3. Le sommet doublement entouré calcule la majorité. |

Les fichiers texte ne permettent pas de lire les dessins. Le PDF local lève cette limite pour toutes les figures utilisées. Aucune donnée graphique n’a été estimée.

## Relecture des arguments

| Repère | Risque pour la solution | Traitement retenu |
|---|---|---|
| Q1.2 et Q1.3 | Perdre la complexité linéaire | Les degrés sont mis à jour sur les seuls arcs sortants du sommet retiré. Les listes sont reconstruites par destination en ordre de rang décroissant. |
| Q1.4.2–4 | Confondre correction et coût | L’invariant de marquage justifie la fermeture. Le tri des fils intervient pour reconnaître les arcs irréductibles. Le terme linéaire reste présent même sans arc. |
| Q1.5.1 | Oublier les entrelacements de deux chemins | La preuve considère le successeur du plus petit des deux maxima dans l’union ordonnée. La partition est non fusionnable deux à deux, sans affirmation d’optimalité globale. |
| Q1.5.2–3 | Détecter à tort un détour ou sous-estimer la restitution | La contribution réflexive est ajoutée après le test des fils. Un accès direct aux suffixes permet de compter chaque couple écrit une seule fois. |
| Q2.1 et Q2.2 | Inverser le sens d’un exposant ou manquer le cas de deux tranches affines | Le signe 0 complémente le bit. Si les tranches sont affines, des supports différents isolent la variable décisive. |
| Q2.3 et Q2.4 | Autoriser deux fois le même arc | Les négations peuvent être partagées entre plusieurs portes. Une identité interne produit les parents distincts et ordonnés nécessaires à une même porte. |
| Q3.1 | Appliquer le tri topologique au graphe fourni en entrée | Les carrés successifs traitent aussi les graphes cycliques. Les résultats intermédiaires sont partagés dans le circuit. |
| Q3.2.2(b) | Interpréter « plus petit » au sens strict | La borne est large. Une identité suivie d’un ET réalise l’égalité. L’élimination des signes tient compte du cas où le sommet résultat est une entrée. |
| Q3.3 | Confondre une substitution par un signal et une fixation à un bit constant | La solution établit la borne pour une nouvelle fonction de la classe demandée et donne un contre-exemple à l’exigence plus forte de spécialisation constante. |
| Q3.4 | Compter plusieurs fois un même branchement | La première rencontre impose un branchement antérieur. Les premiers branchements retenus sont distincts. On enlève les entrées isolées avant de compter les sorties. |
| Q3.5 | Perdre le caractère strict de la borne | Le dénombrement inclut toutes les tailles inférieures au seuil et le choix du sommet résultat. La comparaison des logarithmes suffit dès huit variables. |

**Détail sur Q3.3.** La définition de la classe suivante impose une réponse à toutes les adresses que l’on conserve. Pour chacune d’elles, les deux valeurs de la donnée abandonnée donnent le même résultat. Si cette donnée a pour unique fils une porte de type XOR, l’autre parent est indépendant de cette donnée. Lui égaler la donnée rend le fils constant et économise une porte supplémentaire en aval. Le circuit obtenu satisfait toutes les réponses imposées. La réserve porte sur le sens de « fixant », sans modifier la borne $L_\Omega(f_k)\ge 2n-2$.

## Vérifications effectuées hors ligne

- Les deux calculs de fermeture ont été transcrits en mémoire et comparés à un parcours d’accessibilité sur les 33 868 graphes à arcs d’indices croissants de zéro à six sommets. Les tests ont aussi vérifié l’absence de répétition, le critère d’irréductibilité et l’impossibilité de fusionner deux chaînes produites. La trace du graphe de Q1.4 a été recalculée séparément.
- Le classement des seize fonctions binaires a été vérifié par leurs tables. Pour le contre-exemple de Q3.3, l’énumération des circuits à trois entrées et au plus deux portes donne 152 tables distinctes. Aucune des deux tables issues d’une fixation constante de la première donnée n’y figure.
- Les deux versions ont les mêmes quatorze repères et les mêmes cinq fonctions en pseudo-code. Le guide contient 36 indications réparties avant les quatorze solutions. Sa longueur est d’environ 1,76 fois celle du brut, en caractères.
- Le contrôle local de forme et de densité a été appliqué directement aux Markdown. Le rendu KaTeX a été vérifié formule par formule. Les 37 blocs du brut et les 38 blocs du guide ont chacun une seule relation principale.
