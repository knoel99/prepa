# Revue — Mines-Ponts MPI — Informatique 1 2025

## Périmètre

Corrigé original établi sur le texte extrait fourni. Il n’y a ni copie IA antérieure distincte à comparer, ni rapport de jury fourni. Les deux versions couvrent Q1 à Q34. Les productions, l’arbre de dérivation, la table et les traces de la partie IV utilisent les mêmes conventions.

## Limites de la source et décisions de correction

| Questions | Point à contrôler | Traitement retenu |
|---|---|---|
| Q5–Q10 | Plusieurs signes mathématiques sont altérés dans l’extraction. | Hauteur vide lue comme $-1$, équilibre comme hauteur gauche moins hauteur droite, avec écart absolu au plus 1. L’indice de Fibonacci est vérifié sur l’arbre vide et la feuille. |
| Q12 | La figure 1 conserve les noms et leur disposition, mais pas les arêtes. | La règle de marquage et les complexités sont déterminées. Les deux ensembles nominatifs sont donnés sous l’hypothèse de descendance suggérée par la disposition ; ils ne sont pas certifiables à partir des seuls noms. Aucune arête supplémentaire ni aucun nœud absent de l’extraction n’est affirmé. |
| Q16 | « lorsque le nœud est marqué » contredit le test de la partie A et la définition du collecteur. | Libération du **non-marqué** ; la clef, le nœud et le maillon sont des allocations distinctes. |
| Q17–Q18 | L’état final décrit par l’algorithme n’est pas l’état final du code lacunaire. | Distinction entre liste effectivement vide dans le squelette et liste des vivants démarqués après correction. |
| Q19–Q23 | Le retour `-1` ne distingue pas l’absence d’une valeur stockée égale à `-1`. La conduite à tenir pour une clef déjà présente n’est pas spécifiée à l’insertion. | Signature et retour imposés conservés. L’insertion d’un nouveau nœud et la variante de réaffectation à clef unique sont distinguées. |
| Q20, Q25–Q29 | Les traits des figures 2 et 3 ne sont pas disponibles, mais les étages, l’ordre et la promotion de probabilité $1/2$ sont décrits dans le texte. L’intervalle des sorties de `rand()` ne définit pas à lui seul leur loi. | Aucun tracé précis de la figure 3 n’est nécessaire. Les résultats probabilistes sont formulés dans le modèle indépendant à parités équiprobables. |
| Q27–Q29 | Un plafond fixe et un modèle de hauteur non bornée ne donnent pas les mêmes asymptotiques pour toute taille. « Nœuds parcourus » peut inclure ou exclure le dernier examen. | Espérance exacte avec plafond ; ordre logarithmique dans le régime approprié. Distinction entre déplacements horizontaux et essais incluant l’arrêt. |

**Questions entièrement non traitables :** aucune. La seule réponse partiellement conditionnelle faute de figure est l’énumération de Q12. Les compteurs ci-dessous concernent les corrigés produits, et non les anomalies signalées dans l’énoncé.

## Compteurs

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
