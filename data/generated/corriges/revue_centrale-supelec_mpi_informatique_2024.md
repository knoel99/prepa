# Revue — Centrale-Supélec MPI — Informatique 2024

**Périmètre.** Corrigé original des 46 questions à partir du texte fourni. Aucun rapport de jury ni corrigé officiel utilisé. Les compteurs distinguent les erreurs repérées dans le corrigé des limitations du document source.

| Question | Donnée manquante ou incertitude | Traitement retenu |
|---|---|---|
| Q1 | Pierres et cases vides de la figure 2 droite absentes | Méthode de parcours, somme des scores et seuil gagnant ; pas de nombre de libertés ni d'attribution de la victoire inventés. |
| Q16 | Couleurs est, sud et ouest de `(7,6)` illisibles | Expression exacte du hachage initial ; changement nord vide-blanc et masque binaire calculés avec la figure 4 lisible. |
| Q39 | Repères de 7(a) sans pierres | Bifurcation décrite au niveau des ports ; ni les deux variantes numérotées ni la preuve de sanction en deux coups ne peuvent être restituées. |
| Q40 | Implantation locale de l'entrée de 7(a) manquante | Modification du tempo par une entrée blanche forcée ; pas de validation d'un placement précis. |
| Q41 | Géométrie, connexions et pierres de 7(b) manquantes | Rôle de raccord nécessaire à la chaîne de valuation distingué de l'identification exacte du gadget et de sa preuve locale. |
| Q42 | Positions de pierres de 7(c) absentes | Table de vérité du test requise par la vérification des clauses ; séquences tactiques non certifiées. |

**Autres points vérifiés.**

- Q10 : la profondeur découle des effectifs ; la largeur dépend d'un modèle approximatif, pas d'une statistique livrée par la base.
- Q20 : la borne de $4c$ vaut pour un centre et un niveau de zoom après l'initialisation.
- Q22–Q23 : le sens du rapport suit la définition explicite de la qualité. La dichotomie est logarithmique en nombre de consultations ; le temps de formation des clés n'est pas spécifié comme constant.
- Q27–Q35 : accès groupés aux compteurs, pertes virtuelles du point de vue du joueur qui sélectionne, prise imbriquée uniquement de parent vers enfant. La terminaison suppose la progression des fils et la fin des simulations comme dans l'énoncé.
- Q38 et Q43–Q46 : les preuves globales utilisent les interfaces des yeux, des choix, du raccord et du test. La proposition de Q45 décrit un routage alternatif par tests de trajet sur des chemins exclusifs, non un fac-similé de la figure 9. La réserve décisive est une hypothèse explicite du sujet. La conclusion est la NP-dureté seule.

**Compteurs.** Une question est comptée comme non traitée intégralement faute de source dès qu'un résultat demandé ou une vérification locale manque, même si sa méthode ou une partie de sa réponse est fournie. Les six cas sont ceux du tableau.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 6
