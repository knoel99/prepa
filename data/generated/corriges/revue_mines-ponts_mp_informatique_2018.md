# Revue du corrigé

**Source disponible.** Texte extrait des huit pages du sujet ; aucun rapport de jury ni corrigé de référence fourni. Les 24 numéros figurent dans les deux versions.

| Questions | Point de relecture | Traitement retenu |
|---|---|---|
| Q5, Q20 | Les signatures mentionnent `string`, contrairement au préliminaire qui interdit ce type. | Les deux fonctions opèrent sur des `int list`. Le type `vect` est transcrit par un alias de `array` dans le dialecte Caml utilisé. |
| Q7, Q16, Q18 | La transcription fait apparaître `j > 0` à des endroits où il s'agit de choisir le nombre minimal de replis. | L'existence est vraie même avec un exposant strictement positif. Pour la lecture effective, 0 doit être admissible, comme le montrent la marche sur `ababa` et l'interprétation des automates complets. |
| Q16 à Q19 | L'identité de Q16 est fausse au premier indice, indépendamment de la convention sur l'exposant. | Contre-exemple explicite au premier indice ; preuve à partir de 2, initialisation séparée dans le code, vérification directe de l'inégalité de Q18 pour l'indice 1. Ce n'est pas une question laissée sans réponse. |
| Q8, Q9 | Le dessin de $A_1$ perd des éléments graphiques. | Sa table de transitions, ses replis et son ensemble final sont donnés dans le texte ; la réponse reste déterminée. |
| Q21 | La figure de $A_2$ est la seule définition de cet automate. Les doubles cercles et les flèches de repli ne sont pas restitués. | Les chemins déductibles, la méthode et une conclusion expressément conditionnelle sont indiqués. Une identification certaine du langage demanderait la figure. C'est le seul numéro compté comme non entièrement traitable sur la source. |
| Q23, Q24 | Le coût dépend de ce que la liste de sortie doit représenter. | Q23 conserve les doublons autorisés ; Q24 distingue les positions de fin distinctes de l'énumération de tous les couples motif-position. |

Les compteurs d'erreurs concernent le corrigé, et non les anomalies de l'énoncé ou les pertes de l'extraction signalées ci-dessus.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 1
