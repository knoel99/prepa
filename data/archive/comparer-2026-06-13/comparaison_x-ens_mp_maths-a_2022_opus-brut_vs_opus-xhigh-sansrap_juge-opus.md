# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T15:53:58*  
*Corrigé A = **opus-brut**, Corrigé B = **opus-xhigh-sansrap** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : opus-xhigh-sansrap**  
- Score opus-brut : **44** / Score opus-xhigh-sansrap : **46**

> Match très serré. Sur le critère prioritaire — exactitude mathématique — les deux corrigés sont irréprochables : tous deux traitent les 15 questions sans erreur décelable, gèrent les cas dégénérés et justifient les points délicats (9b, 13a sens direct, 15). Aucune fabrication de remarque de jury de part et d'autre. A se distingue par une concision exemplaire « de copie », des solutions élégantes alignées sur les méthodes suggérées par le rapport (notamment 9b), et l'absence de toute affirmation fausse. B se distingue par une plus grande profondeur pédagogique et des commentaires de pièges nombreux, utiles et largement concordants avec les observations réelles du jury, particulièrement sur les questions que le rapport signale comme peu réussies. Le défaut notable de B est sa mention répétée et fausse « Rapport non fourni » alors que le rapport est présent — défaut de fidélité/transparence, mais sans fabrication ni erreur mathématique. Au total, la richesse des commentaires et la profondeur sur les questions difficiles font pencher la balance en faveur de B d'une courte tête, tandis que A reste le choix supérieur pour qui privilégie une référence ultra-concise et sans aucune affirmation contestable.

## Notes par dimension

| Dimension | opus-brut | opus-xhigh-sansrap | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 6 | 5 | opus-brut |
| Respect du périmètre programme (MPSI+MP) | 9 | 9 | égalité |
| Complétude | 8 | 9 | opus-xhigh-sansrap |
| Concision et clarté pédagogique | 9 | 7 | opus-brut |
| Qualité des commentaires du correcteur | 3 | 7 | opus-xhigh-sansrap |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement exacts sur l'ensemble des 15 questions, y compris les plus techniques. Sur 9b, A utilise élégamment Gram(e,e')=A^T·Gram(u,u')·B avec det Gram(u,u')=∏cos θ_k∈[0,1] (méthode exactement suggérée par le jury), tandis que B passe par le lemme det(S+N)≥det S pour S sym. déf. pos. et N sym. pos. (théorème spectral + racine carrée d'une matrice SDP) : les deux preuves sont correctes et au programme MP. Sur 13a (sens direct), les deux identifient correctement le radical de Ω_p(e) à V^⊥. Sur 15, les deux gèrent rigoureusement le cas p=d (deux points opposés) et p≤d-1 (rotation par blocs W_k orthogonaux via 3d + retournement d'orientation grâce à une direction f⊥V). Aucune erreur décelée d'un côté comme de l'autre ; cas dégénérés (familles liées en 7b/8b/9b, θ_k=0 en 15) traités.
- **Fidélité au rapport du jury** (opus-brut) — Aucun des deux ne fabrique de statistique ni de remarque attribuée au jury (pas de violation grave). A ne mentionne jamais le jury : silence prudent. B affirme à plusieurs reprises et de façon appuyée « Rapport non fourni » / « Faute de rapport du jury dans les documents fournis » — affirmation factuellement FAUSSE puisque le rapport XLSR 2022 est bien présent. Pour un corrigé destiné à publication, cette assertion répétée et erronée sur les matériaux disponibles est un défaut de fidélité, même si elle n'invente rien. À noter toutefois que les pièges signalés par B coïncident souvent avec les observations réelles du rapport (1a, 3b, 8b...).
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Les deux restent dans le programme MP : compacité/bornes atteintes, théorème spectral, projections orthogonales, déterminant de Gram, formes alternées, connexité par arcs. B mobilise le théorème spectral et la racine carrée d'une matrice symétrique définie positive en 9b, en justifiant l'outil (programme MP : réduction des endomorphismes symétriques). A reste sur des outils plus élémentaires. Aucun outil hors-programme employé sans signalement.
- **Complétude** (opus-xhigh-sansrap) — Les deux traitent l'intégralité des questions. Le rapport souligne que les questions difficiles et peu réussies (3b, 8b, 9b, 13a, 14b, 15) méritent le plus de soin : B y consacre des rédactions plus détaillées et auto-suffisantes (décomposition explicite en 8b par opérations ligne/colonne, lemme matriciel en 9b, double étape soigneusement justifiée en 15), tandis que A, correct, reste parfois très elliptique sur ces points. Avantage léger à B sur la profondeur calibrée.
- **Concision et clarté pédagogique** (opus-brut) — A adopte un style « de copie » : chaque phrase porte un argument, résultats encadrés, aucune redondance — idéal pour un corrigé de référence. B est clair mais nettement plus verbeux (triptyque Stratégie/Rédaction/Commentaire systématique) et alourdi par le boilerplate répété « Rapport non fourni » qui ajoute du bruit. A l'emporte sur la concision.
- **Qualité des commentaires du correcteur** (opus-xhigh-sansrap) — A ne propose quasiment aucune mise en garde dédiée (seulement quelques renvois inline). B fournit pour chaque question des pièges utiles et pertinents, souvent en phase avec les observations réelles du jury (existence vs atteinte du sup en 1a, maximum intérieur et f'(0)=0 en 3b, symétrie de la construction en 3d, test u=e en 7b, opérations ligne+colonne en 8b, reconstruction de V^⊥ en 13a). Ces avertissements ont une vraie valeur pédagogique, malgré la fausse mention « rapport non fourni » qui en ternit la présentation.

## Erreurs critiques repérées

- **opus-xhigh-sansrap**, QRemarques générales / tous les blocs « Commentaire » — Affirmation factuellement fausse et répétée selon laquelle « le rapport du jury ne figure pas dans les documents communiqués » / « Rapport non fourni ». Le rapport du jury XLSR 2022 est bel et bien présent dans les documents. Ce n'est pas une fabrication de remarque de jury, mais une assertion erronée sur les matériaux disponibles, qui serait imprimée telle quelle aux élèves et nuit à la crédibilité du corrigé.
- **opus-brut**, QCritère 6 (absence de commentaires) — Ce n'est pas une erreur mathématique mais une lacune : A ne propose aucune mise en garde du correcteur ni exploitation des observations du jury (pourtant disponibles), alors que plusieurs questions sont signalées comme peu réussies et propices aux erreurs (1a sup atteint, 4a norme 1, 3b max intérieur).

## Questions discriminantes

- **Q9b — |Ω_p(e)(e')| ≤ vol_p(e)·vol_p(e')** → opus-brut : Les deux sont corrects. A suit exactement la voie recommandée par le rapport (bases orthonormées, réécriture via 7a et fin de Partie I) : Gram(e,e')=A^T Gram(u,u') B, d'où |Ω_p(e)(e')|=|det A||det B|∏cos θ_k ≤ vol_p(e)vol_p(e'). Court et limpide. B est aussi correct mais via un lemme det(S+N)≥det S plus lourd (et anachronique vis-à-vis de Cauchy-Schwarz de la Partie III, ce que B reconnaît honnêtement).
- **Q13a (sens direct) — colinéarité de Ω_p(e),Ω_p(e') ⟹ Vect(e)=Vect(e')** → égalité : Question jugée « très peu traitée » et délicate par le jury. Les deux corrigés emploient la même idée gagnante : caractériser V^⊥ comme le radical {w : Ω_p(e)(w,·)=0}, invariant par multiplication scalaire non nulle, d'où V^⊥=V'^⊥ et V=V'. Rédactions toutes deux complètes et exactes (B un peu plus détaillée sur le cas w∉V^⊥).
- **Q15 — connexité par arcs ssi p≤d-1** → opus-xhigh-sansrap : Question la plus difficile (« très peu traitée »). Les deux preuves sont correctes et reposent sur la même architecture (cas p=d : deux points opposés ; cas p≤d-1 : rotation dans les plans W_k orthogonaux via 3d, puis retournement d'orientation à travers une direction f⊥V exploitant p<d). B explicite plus soigneusement l'enchaînement des chemins, la réalisation Ψ(Gr)=Ω_p(O_p) (repères orthonormés) et la non-connexité topologique en p=d. A est correct mais plus condensé.
- **Q1a — existence du sup atteint** → égalité : Le jury insiste : beaucoup se sont contentés d'une borne supérieure sans justifier qu'elle est atteinte. Les deux corrigés invoquent correctement compacité des sphères unité (fermé borné en dim finie) et continuité du produit scalaire, puis le théorème des bornes atteintes. B le détaille davantage, A le fait avec justesse en deux lignes.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
