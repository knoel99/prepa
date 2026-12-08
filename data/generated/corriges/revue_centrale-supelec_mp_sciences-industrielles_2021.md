# Revue — Centrale-Supélec MP — Sciences industrielles 2021

**Périmètre.** Rédaction originale d'après l'extrait de 21 pages fourni. Aucune copie antérieure ni aucun rapport de jury n'ont été fournis. Les deux versions traitent Q1 à Q33, dans l'ordre.

## Résultats limités par la source

| Question | Élément manquant | Traitement retenu |
|---|---|---|
| Q14 | Trait de la figure 15. | Pente négative, estimation par sécante et pente locale établies. Pas de valeur numérique de $K_{31}$ déduite des seules bornes des axes. |
| Q19 | Rampe et asymptote de la figure 17. | Méthode pente/intersection. $K_m=256$ est explicitement attribué à la donnée ultérieure ; $\tau_s$ reste non chiffré. |
| Q20 | Constante de temps du servo seul, issue de Q19. | $k_e$ chiffré ; produit $RJ_m$ exprimé en fonction de la lecture manquante. |
| Q22 | Palier et montée du courant de la figure 18, ainsi que $\tau_s$ pour l'inertie. | Calculs de $R$, $L$, $J_m$ donnés, sans confondre une graduation maximale avec un palier. |
| Q26 | Superposition modèle/essai de la figure 19. | Temps théorique calculé. L'usage du modèle pour corriger la lenteur est indiqué par la suite du sujet ; l'accord expérimental et le temps réel ne sont pas vérifiables indépendamment. |
| Q31 | Tracé mesuré de la figure 24. | Seuils et tests complets. La conclusion de conception annoncée dans l'énoncé n'est pas présentée comme une lecture de la mesure. |
| Q33 a) | Jeux effectifs autour de la carrosserie sur la figure 25. | Réussite de l'insertion RC attestée par le texte ; seuils ramenés à l'échelle RC. Pas de certification des marges ni d'affirmation de collision sans contours mesurables. |

## Autres points contrôlés

- **Q4–Q8 :** les déplacements longitudinal et transversal ne sont pas indépendants pour deux arcs identiques de $45^\circ$. La condition de compatibilité est explicitée. La figure 8 est déclarée validante par le sujet ; aucune distance effective n'est ajoutée aux minima de la figure 26.
- **Q7 et Q9–Q11 :** l'origine de l'angle polaire de Q7 est explicitée. Le signe du braquage est déduit des vecteurs de Q9. La consigne symétrique s'entend pour la roue intérieure de chaque virage ; la durée est calculée avec la vitesse définie au point $C$.
- **Q12 :** les traits d'acheminement de la figure 11 sont mal restitués, notamment autour du repère 5. La sortie du servomoteur et la nature de l'information prélevée sont précisées ensemble ; la mesure de $\alpha_1$, et non de $\alpha$ directement, est confirmée par la figure 12 et son texte.
- **Q15–Q22 :** les conventions d'inertie du sujet présentent une difficulté : (III.1) rapporte le couple à la sortie avec $C_m/K_r$, tandis que l'équation mécanique imprimée pour l'essai isolé écrit $C_m$ pour la dérivée de la vitesse de sortie. Les formules d'identification explicitement imposées, notamment $\tau_s=RJ_m/k_e^2$, sont employées pour Q19–Q22, sans prétendre les redémontrer à partir de ces conventions divergentes.
- **Q24–Q30 :** distinction maintenue entre $\tau_s$ (servo seul), $\tau_m=0{,}030\,\mathrm s$ (partie III, direction assemblée) et $\tau=0{,}015\,\mathrm s$ (modèle donné en partie IV). Les résultats de Q28 et Q30 peuvent être établis analytiquement malgré les tracés manquants. Q29 explique l'écart des essais de la figure 22 sans chiffrer leurs paliers.
- **Q31–Q33 :** distinguer stabilité, absence de dépassement, rapidité et sécurité géométrique évite de conclure au respect de quatre propriétés distinctes à partir d'un seul essai.

## Compteurs

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 7

Le dernier compteur dénombre, par prudence, les questions dont **au moins un résultat demandé** ne peut être établi jusqu'au relevé ou au verdict expérimental à partir de l'extrait : Q14, Q19, Q20, Q22, Q26, Q31 et Q33. Aucune rubrique de question n'est omise ; les limites documentaires ne sont pas comptées comme des erreurs de calcul.
