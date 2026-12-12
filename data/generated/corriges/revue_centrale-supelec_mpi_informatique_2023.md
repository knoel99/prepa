# Revue — Centrale-Supélec MPI, Informatique 2023

**Périmètre.** Rédaction originale à partir des sept pages extraites dans la demande, sans copie antérieure ni rapport de jury. Les deux versions suivent Q1 à Q52. Les schémas reconstruits de Q31, Q34 et Q40 sont des schémas textuels.

| Questions | Limite ou point de vigilance | Traitement |
|---|---|---|
| Q1, Q23 | Le rattachement individuel des poids 1 et 2 aux diagonales de la figure 1 n'est pas net. | L'optimum 5, le tour et toutes les étapes de Christofides se déduisent sans faire ce choix. |
| Q8 | La figure 2 a perdu ses arcs orientés. | Critère exact de vérification et méthode de recherche donnés ; pas de listes d'arcs inventées. Les témoins du gadget original ne peuvent être certifiés. |
| Q9 | « Toute valuation » ne comporte pas la condition de satisfaction. Les chaînes d'occurrences vides ne sont pas explicitées. | Sens direct formulé pour une valuation satisfaisante, avec la convention du raccord direct pour un signe absent. L'usage de Q8 requiert ses couvertures aux positions correspondantes des littéraux. |
| Q10–Q11 | Une existence de parcours locaux ne prouve pas une contrainte sur tous les parcours. L'examen des arcs manque pour Q10. | Réciproque du montage original donnée sous une condition locale explicite. Q11 contient en outre une réduction de remplacement avec gardes, qui démontre la NP-complétude indépendamment de cette condition. |
| Q12–Q14, Q29 | Poids annoncés entiers mais grand poids écrit avec un réel ; polynomialité implicite dans le résultat négatif. Définition du rapport avec une inégalité stricte. | Variante entière et polynomialité précisées ; en Q29, la positivité de l'arête supprimée permet même une borne stricte. |
| Q24–Q26 | Deux indexations pour le couplage ; graphies `christofides` et `christophides` dans l'énoncé. | Relèvement explicite dans la numérotation de départ ; nom de fonction de la signature Q24. |
| Q31 | Trait de la branche $f$ non lisible. | L'arbre 1 est identifié par l'expression OCaml et $e$ par la légende de l'arbre 5. L'échange donnant l'arbre 2 est spécifié en fonction de la feuille portée par $f$ dans les deux cas possibles ; les quatre voisins numérotés sont déterminés sans ambiguïté. |
| Q35, Q52 | Petits rangs et convention de circuit trivial. | Degré traité séparément à deux feuilles ; cycle non dégénéré démontré à partir de quatre feuilles. |

**Compteurs.** Les erreurs comptées sont les erreurs identifiées restant dans les corrigés, non les imprécisions de l'énoncé. Le compteur source retient Q8 et Q10, pour lesquelles la vérification sur le gadget original manque ; Q31 a une preuve indépendante du choix entre les deux lectures de $f$.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 2
