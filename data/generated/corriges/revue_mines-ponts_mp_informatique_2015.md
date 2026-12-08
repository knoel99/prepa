# Revue — Mines-Ponts MP — Informatique 2015

## Couverture et source

Les 32 questions sont traitées dans les deux corrigés à partir du texte fourni. Aucun rapport de jury ni aucune copie source distincte ne sont fournis. Les choix de programmes et de preuves ne sont pas présentés comme des solutions officielles.

Les dessins des pages 3 et 8 ne sont pas nécessaires à une lecture graphique : les arêtes et les étiquettes de $t_0$ sont explicitées en texte et en Caml, et la table de transition permet de retrouver les états de l’exemple. **Aucune question n’est laissée sans réponse faute de figure.**

## Points de vigilance et limites

- **Q1–Q4 :** les coûts supposent la comparaison élémentaire à coût constant. En Q3, la somme $L$ ne contrôle pas le nombre de listes vides. La borne générale inclut donc le terme $k$ du parcours extérieur ; la borne quadratique en $L$ est donnée avec sa condition.
- **Q10–Q18 :** les places de fils absents font partie des tests de reconnaissance. En Q14, les deux états frais, dont les indices sont aplatis par l’extraction, sont distingués par leur statut final ou non final et par les transitions données.
- **Q21–Q27 :** la partie vide, le singleton contenant la partie vide et une liste de transitions sans sortie sont distingués. Les fonctions de Q24 sont inverses au niveau des ensembles, non des permutations d’une liste. Les identifiants et dimensions sont supposés représentables et les tables allouables.
- **Q28–Q32 :** les constructions portent sur un alphabet commun, comme dans le sujet. La preuve finale utilise la finitude des états et la déterminisation, sans propriété de clôture.

## Compteurs

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
