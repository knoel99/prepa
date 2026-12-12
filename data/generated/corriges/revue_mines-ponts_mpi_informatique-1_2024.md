# Revue — Mines-Ponts MPI — Informatique 1 2024

**Périmètre.** Les 33 questions sont traitées dans les deux versions, à partir de l’énoncé extrait fourni. Aucune figure ni annexe illisible n’est nécessaire. Aucun rapport de jury ni aucune copie antérieure à corriger n’ont été fournis.

**Points de fond vérifiés.**

- **Q9 — assertion fausse.** Le contre-exemple a des capacités unitaires et impose les deux choix successifs de plus courts chemins. Le cycle net restant est inaccessible à une famille de chemins initiaux qui respecterait la matrice résiduelle finale. L’égalité demandée est réfutée, et non utilisée comme lemme.
- **Q11 et Q16 — incidence de Q9 sur la suite.** La terminaison repose sur les occurrences sortantes de la source. L’optimalité algorithmique repose sur l’identité de bordure valable pour tout entourage à chaque inversion. Les preuves conditionnelles de Q13–Q15 restent valables pour la famille réalisable posée par l’énoncé.
- **Q26 et Q29 — seuil strict.** La justification distingue une coupe minimale quelconque de celle lue dans le résiduel. À égalité avec la coupe de la source seule, il ne reste aucune sortie de la source. Le témoin de la dichotomie est restauré sur une borne vraie ; le cas sans arête est traité séparément.
- **Q33 — coût de restitution.** Le résultat n’est pas copié à chaque record, et la recherche du degré minimum est justifiée par un décompte amorti des déplacements.

**Réserves de notation et de représentation.**

- **Q1–Q3, Q30.** En C, la déclaration `const` donnée pour `NMAX` n’est pas adaptée aux dimensions statiques et à l’inclusion dans plusieurs unités de traduction. L’énumérateur proposé y remédie. Les tableaux imprimés exigent `n <= NMAX-2`, condition plus forte que celle de Q3. Les noms globaux à soulignement initial sont conservés pour respecter les prototypes ; on les renommerait dans une interface C destinée à éviter les identificateurs réservés.
- **Q8, Q10.** La lecture `A[v] > 0` supprime précisément les arcs partant de la source. Le test cohérent pour les arcs de l’arbre est `v != 0 && A[v] >= 0`.
- **Q9–Q15.** La réalisabilité est comprise au sens de l’inégalité large imprimée, avec comptage des chemins par indice. La réfutation de Q9 ne dépend pas de la possibilité de répéter un sommet dans un chemin.
- **Q21–Q29.** Il faut au moins un sommet pour définir les densités et demander un optimum non vide. `H` est mutable ; une capacité nulle correspond à une absence d’arc. Une capacité dépassant `UINT_MAX` ne peut être stockée dans le type imposé en Q22 ; les vérifications de taille et la borne de seuil de l’oracle explicitent cette limite.
- **Q27.** Les barres de valeur absolue ne sont pas manifestes dans l’extraction. Sans valeur absolue ni ordre préalable des fractions, la minoration signée serait fausse.

**Compteurs du corrigé livré.** Les incohérences de l’énoncé ci-dessus ne sont pas comptées comme erreurs de la rédaction. Une question réfutée par contre-exemple est traitée.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
