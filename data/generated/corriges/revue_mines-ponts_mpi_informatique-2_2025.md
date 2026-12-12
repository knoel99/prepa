# Revue — Mines-Ponts MPI — Informatique 2 2025

Corrigé original établi à partir du texte extrait fourni. Les 33 questions sont traitées dans les deux versions. Aucune réponse ne dépend d'une figure manquante. Aucun rapport de jury ni aucune copie antérieure n'ont été fournis.

| Questions | Point de lecture ou de contrôle | Traitement retenu |
|---|---|---|
| Q1–Q11 | `adj_array` apparaît dans la prose, mais le champ déclaré est `adj_arr`. Le type ne stocke pas le joueur au trait. | Emploi du champ déclaré ; alternance laissée à l'appelant. Les suppressions nécessaires au jeu ne sont pas placées dans une assertion. |
| Q12–Q14 | Les tables données sont des extraits. Le départage d'un tournoi à égalité n'est pas spécifié. | Requêtes sur les tables complètes, conservation des effectifs nuls ; en Q13, seule une majorité stricte donne une victoire de tournoi. |
| Q19–Q20 | Si $\alpha$ est commune, l'échange peut imposer $\beta=\alpha$. La formule lue comme une suppression *après* l'union est alors fausse ; $T'=T$ est un contre-exemple. | Distinction explicite entre la lecture littérale et l'échange « enlever puis ajouter ». Le code cherche d'abord un échange distinct. En Q21 et dans l'application en Q22, l'ambiguïté ne se présente pas. |
| Q26–Q32 | Les symboles ensemblistes sont dégradés dans l'extraction. En particulier, le cycle $C(A,e)$ n'est défini que si $e\notin A$, alors que les niveaux croissants peuvent aussi contenir des arêtes de $A$. | Les développements conservent le niveau précédent et n'ajoutent les cycles que pour les arêtes hors de l'arbre consulté. Les chemins dans les arbres justifient cette écriture. |
| Q29–Q33 | Il y a alternance des notations $E$ et $\widehat E$. La phrase introduisant $U$ parle d'« arêtes incidentes à $P$ », incompatible avec le graphe $(U,P)$. | Tous les comptages sont faits dans l'ensemble des arêtes du graphe étudié, arête artificielle comprise pour le test sur $\widehat G$. $U$ est l'ensemble des sommets incidents aux arêtes de $P$. |
| Q33 | Une condition suffisante en faveur de Positus ne donne pas, par simple négation, une stratégie de Minus. | La stratégie certifiée, le rôle du premier coup fictif et la possibilité d'une recherche exhaustive à ordre fixé sont distingués. |

Les réserves ci-dessus portent sur la lecture de la source ou sur la portée des assertions, non sur des questions laissées sans réponse.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0
