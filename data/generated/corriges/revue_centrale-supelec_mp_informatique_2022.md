# Revue — Centrale-Supélec MP — Informatique 2022

**Périmètre.** Les deux versions traitent Q1 à Q50 à partir du texte fourni. Aucun rapport de jury ni aucune copie antérieure à réviser n'ont été fournis.

**Figures et extraction.** Les pointes de flèches ne sont pas toutes visibles dans le texte extrait. Pour la figure 1, l'enregistrement `a1` fixe intégralement les états et les transitions. Pour la figure 2, la définition de la chaîne de $n$ concaténations fixe l'arbre nécessaire à Q33. Pour la figure 3, la matrice et la définition des transitions fixent l'orientation des quatre arcs. Aucune réponse ne dépend donc d'une donnée graphique manquante.

**Conventions et points vérifiés.**
- Q13–Q15 : le choix de l'automate à quatre états est libre. Les deux tables sont calculées pour le choix explicite de Q13 et conservent la partie vide accessible.
- Q26–Q29 : la partie $I$ est l'état initial du déterminisé, $\{I\}$ son ensemble d'états initiaux. La minimalité annoncée tient compte de la convention de déterminisation complète.
- Q30 : le séparateur `;;` visible après `Union` dans l'extraction couperait prématurément le type Caml. Les six constructeurs sont réunis en une seule déclaration.
- Q35–Q43 : les coûts portent sur la construction avec partage, sans développement textuel des expressions. Les opérations par blocs supposent les copies usuelles au plus quadratiques.
- Q44–Q45 : la parenthésation $E=K(ba)$ est fixée pour désigner sans ambiguïté l'état syntaxique $P=(bK)(ba)$.

**Compteurs du corrigé** (hors coquilles de présentation de l'énoncé) :

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0
