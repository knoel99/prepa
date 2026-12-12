# ENS MP — Informatique 2004 · Revue du corrigé

## Identification du sujet

La [notice MP](../../../../sources/annales/ens_mp_informatique_2004/sujet.txt) a été lue intégralement. Elle contient des métadonnées, sans les questions. Son champ `lien_source` et sa description de la garde concordent avec l’entrée « ENS, MP-PC, Informatique, 2004 » du [registre local](../../../../../src/bellecopie/corpus/banques_donnees/ens_informatique_2004.py). Le texte du dossier commun ne contient que six sauts de page.

La rédaction s’appuie sur les six pages du [cahier commun MP-PC](../../../../sources/annales/ens_mp-pc_informatique_2004/sujet.pdf), lues de la garde à l’annexe A. La garde porte le code ULC 414, la session 2004, la mention « Informatique » et la durée de quatre heures. Elle identifie notamment la filière MP, groupe I, pour les ENS de Paris, Lyon et Cachan.

Les deux figures, absentes des fichiers texte, sont lisibles à la page 4 du cahier. La figure 1 fournit les 13 arcs, dont l’arc de 8 vers 3 et les deux arcs de sens opposés entre 6 et 9. La figure 2 donne l’ordre exact des opérations sur la pile et les compteurs. La table des transitions de Q8 est lisible à la page 5. **Aucune donnée graphique ne reste indéterminée.**

Le brut et la revue déjà présents dans le dépôt sous l’identifiant commun MP-PC ont servi de points de comparaison. La présente revue porte sur les deux versions MP et sur leur concordance avec l’énoncé. Aucune observation n’est attribuée au jury.

## Difficultés de l’énoncé et corrections

| Repère | Gravité | Constat et traitement |
|---|---|---|
| Q1 | Majeure | Un sommet OU sans successeur impose une image réduite à son singleton. Deux sommets OU isolés réfutent la compatibilité de la constante. Les deux versions précisent la condition nécessaire et suffisante et les cas de cardinal inférieur à deux. |
| Q2 | Majeure | Une même cible peut être justifiée par deux successeurs différents. Le tableau à quatre sommets vérifie les deux équations initiales, puis montre l’échec de l’une d’elles après intersection. Tous les sommets ont un successeur. |
| Q3 et Q5.3 | Conséquence des deux points précédents | La preuve prend l’intersection de toutes les applications vérifiant $F(g)\subseteq g$. La croissance de $F$ fournit ensuite l’égalité au plus petit élément. Cette caractérisation permet d’identifier la limite de Q5 sans admettre Q1 ou Q2. |
| Q5 | Mineure | La notation initiale $(s)$ se lit comme le singleton $\{s\}$, conformément au type des images. Les mises à jour d’un même tour utilisent toutes le rang précédent. |
| Q7.2 | Majeure | Un ET sans successeur atteint toute cible par intersection vide. Son compteur, déjà nul, ne peut déclencher l’insertion prévue par la figure 2. L’initialisation corrigée empile la cible et ces sommets, sans doublon. La preuve couvre aussi le programme imprimé lorsque tous les ET ont un successeur. |
| Q7.2, indication | Locale | La mise à zéro forcée de la cible invalide l’invariant suggéré si cette cible est un ET de degré sortant positif. Le contre-exemple avec boucle le montre dès l’entrée dans la boucle externe. Les compteurs des sommets empilés initialement sont traités à part. |
| Partie 2, page 5 | Mineure | Le type dépend de l’état et de la lettre. On lit $\tau(q,a)$ comme dans la définition et le tableau. L’ensemble $Q_f$, omis dans le tuple abrégé du calcul, intervient bien à la profondeur finale. |

## Couverture et choix de rédaction

Les deux corrigés suivent les 13 questions dans l’ordre, y compris les cinq opérations de Q4, les quatre demandes de Q5, les quatre de Q7 et les deux de Q13. L’annexe A propose un langage à titre d’exemple. Le choix laissé en première page permet les programmes Python. Ils emploient des tableaux de booléens pour les lignes de la relation et des listes sans répétition pour les successeurs.

- **Q6 et Q7.** L’union porte sur des résultats calculés cible par cible. Le guidé montre en quoi une propagation commune à plusieurs cibles peut donner un faux positif en un sommet ET.
- **Q8 à Q11.** Les calculs distinguent une transition `true`, qui ne crée aucun fils, d’une arrivée dans un état final après la dernière lettre. Pour Q9, on prend des transitions étiquetées par une lettre et on traite aussi la convention de plusieurs états initiaux.
- **Q12.** L’orientation des arcs est vérifiée par récurrence sur le suffixe restant. Le nouvel état initial traite le premier pas et l’acceptation du mot vide. La représentation des parties par un arbre binaire explicite le coût d’accès.
- **Q13.** Les états intermédiaires séparent les deux types de transition. La preuve distingue la parité, la valeur des bits et le premier dépassement. Le décompte inclut les arcs. Les cas $n=0$ et $n=1$ sont couverts.

## Vérifications locales

Les essais ont été réalisés en mémoire à partir des blocs Python des deux fichiers. Ils complètent les preuves.

- **Graphes.** Les 63 ensembles des rangs 0 à 6 de Q5 ont été recalculés. Le nombre de couples obtenus à chaque rang est successivement 9, 18, 27, 37, 40, 41 et 42. Le rang 7 reproduit le rang 6. Les fonctions ont aussi été contrôlées sur les 4 165 graphes ET/OU étiquetés de zéro à trois sommets, avec boucles possibles. Pour chaque graphe, les colonnes ont été comparées à une propagation ensembliste et Q6 a été testée pour toutes les parties de l’ensemble des sommets.
- **Automates.** Les six branches de Q8 ont été vérifiées sur la table, ainsi que les cinq suffixes du calcul guidé de Q11. Pour chacune des deux versions, les 16 416 automates binaires à un ou deux états avec état initial fixé ont été testés sur les 15 mots de longueur au plus trois, soit 246 240 couples. L’évaluation récursive et Q11 coïncident, la dualisation inverse le résultat et la simulation de Q12 le conserve.
- **Compteur.** Pour chaque entier $n$ de 0 à 11, la construction de Q13 a été évaluée de la longueur zéro à la longueur $3\cdot 2^n+5$ incluse. Seule la longueur $2^n$ est acceptée. La parité, les bits et l’arrêt définitif après le premier débordement ont été contrôlés pour les états concernés.
- **Forme.** Chaque version a 13 titres de question et 13 solutions. Le guidé comporte 29 indications graduées et représente environ 1,77 fois le brut en caractères. Les expressions mathématiques ont été vérifiées avec la version locale de KaTeX.
