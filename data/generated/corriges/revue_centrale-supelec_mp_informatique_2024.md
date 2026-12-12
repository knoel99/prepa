# Revue — Centrale-Supélec MP — Informatique 2024

**Périmètre.** Corrigés établis à partir du texte fourni, sans copie antérieure à réviser et sans rapport de jury. Les 36 numéros sont présents dans les deux versions.

## Limite graphique

- **Q10, figure 4 : réponse graphique indéterminée.** L'extraction conserve les étiquettes de $G_3$, mais pas les traits reliant les sommets. Le graphe n'est pas redéfini ailleurs. La méthode et les conséquences certaines sont données : arbre unique à huit arêtes, six suppressions, conservation des poids 1 et 2. Aucune incidence n'a été supposée.
- **Q1, Q17, Q18 et Q19 : données suffisantes.** Le tableau `g2`, la définition ensembliste de $G_1$ et la formule $\varphi_1$ permettent de travailler sans restituer les figures originales. Les illustrations introductives et la figure 6 n'apportent pas de donnée indispensable aux autres réponses.

## Réserves sur l'énoncé et traitement retenu

| Questions | Point vérifié | Traitement |
|---|---|---|
| Q2–Q4 | La borne de la forêt suppose au moins un sommet. L'injectivité des poids ne garantit pas l'existence d'un arbre couvrant si le graphe n'est pas connexe. | Non-vacuité précisée ; pour Q4, contre-exemple sans connexité et preuve complète sous l'hypothèse nécessaire. |
| Q13, Q15, Q35 | Le test sur les poids strictement inférieurs demande l'injectivité, contrairement au pseudo-code de suppression effective. | Le code de Q13 respecte sa précondition ; Q15 et l'auxiliaire de Q35 traitent les ex æquo. |
| Q17 | L'arbre exigé avec « moins de 2 » sommets supplémentaires n'existe pas pour les arêtes écrites. | Minimum exact prouvé et atteint : deux. La question est traitée par impossibilité, non classée comme figure manquante. |
| Q22–Q24 | Un unique terminal peut former un arbre sans voisin. Cela invalide la réciproque de Q23 pour un graphe à une seule arête. | Cas exceptionnel explicité et petites instances traitées directement dans la réduction. La convention de sortie vide est signalée lorsque les terminaux sont absents. |
| Q28–Q30, Q32 | La chaîne triviale n'a pas de prédécesseur ; un poids nul ne permet pas une baisse stricte lors de l'élagage. | Sentinelle diagonale explicitée, reconstruction à partir de la matrice cohérente de Q28, distinction entre baisse large et stricte. |
| Q33, Q35–Q36 | Une arête présente peut être plus chère qu'un plus court chemin. Le facteur deux n'est pas valide pour la règle littérale. | Contre-exemple chiffré, preuve sous la règle corrigée, implémentation littérale et modification exacte donnant la garantie. Complexité rattachée à l'implémentation. |

## Compteurs

Les compteurs d'erreurs de copie ne comptabilisent pas les anomalies du sujet ci-dessus ; aucune copie IA antérieure n'a été fournie. Une seule réponse demandée reste partielle faute de données graphiques : le tracé de Q10.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 1
