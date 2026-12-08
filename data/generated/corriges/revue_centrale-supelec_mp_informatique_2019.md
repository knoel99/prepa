# Revue — Centrale-Supélec MP — Informatique 2019

**Périmètre.** Les 29 questions du texte fourni sont traitées dans les deux versions. Aucun rapport de jury ni aucune copie antérieure distincte n’a été fourni. Les circuits de Q11–Q13 sont donnés par leurs connexions ; le dessin d’exemple de porte AND n’est nécessaire à aucune déduction. **Aucune question n’est bloquée par une figure manquante.**

| Point vérifié | Limite ou difficulté de la source | Traitement retenu |
|---|---|---|
| Q1–Q2 | Une `int list` ordinaire n’est pas modifiable en place en Caml. | Liste de références distinctes pour la mutation ; lecture des cellules pour conserver `affiche_nuplet : int list -> unit`. |
| Q5–Q6 | Le nombre d’appels et le coût de production du résultat ne sont pas la même mesure. | Base à $n=1$, appel initial compté ; distinction explicite avec le coût des opérations sur les listes. |
| Q16 | Le « plus petit indice » suggéré ne donne pas en général le successeur lexicographique. | Recherche du pivot le plus à droite, sentinelle conceptuelle $c_p=n$, reconstruction minimale du suffixe. |
| Q19–Q21 | Des binomiaux nuls interviennent notamment pour le reste 0. | Convention explicite pour un indice supérieur trop petit ; unicité démontrée à degré fixé, cas $n_p=p-1$ inclus. |
| Q22–Q23, Q29 | « Charge maximale » peut suggérer une inégalité large, mais la contrainte détaillée dit « inférieure à $M$ ». Le compte des additions dépend de l’évaluation systématique ou conditionnelle des valeurs. | Test strict dans les deux corrigés ; décompte principal pour deux sommes systématiques et variante conditionnelle indiquée. L’absence de choix admissible est traitée. |
| Q27 | Pour une famille réduite à un mot, la distance de fermeture est nulle. | Propriété de distance 2 établie pour $0<p<n$, ce qui couvre le domaine du sac à dos ; cas dégénérés distingués. |
| Q28 | La différence imprimée est orientée dans le sens descendant. Pour le parcours montant en largeur 3 et poids 1, $1-3\equiv6\pmod 8$ n’est aucune des puissances permises. | Deux sens explicités et programmés. Le guidé vérifie aussi les écarts montants à partir des jonctions. Le premier saut acceptable est retenu, sans supposer qu’un seul candidat a le bon poids. |

**Compteurs de relecture des corrigés produits** — les difficultés du libellé signalées et traitées ci-dessus ne sont pas des omissions de solution.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
