# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T10:13:06*  
*Corrigé A = **opus-max-sansrap**, Corrigé B = **opus-xhigh-sansrap** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : opus-xhigh-sansrap**  
- Score opus-max-sansrap : **76** / Score opus-xhigh-sansrap : **82**

> Deux corrigés de très haute qualité, mathématiquement irréprochables et complets : aucune erreur de démonstration détectée dans l'un ou l'autre, y compris sur les questions réputées difficiles par le rapport (3b, 9b, 13a, 15). Sur le critère prioritaire — l'exactitude mathématique — c'est l'égalité parfaite, et le périmètre programme est respecté des deux côtés. Le départage se fait donc sur les critères secondaires de fidélité et de qualité des commentaires. Les deux corrigés commettent la même erreur factuelle (prétendre que le rapport du jury n'a pas été fourni, alors qu'il l'est et commente chaque question), sans toutefois fabriquer de fausses statistiques de jury — la faute cardinale est évitée par les deux. Mais le Corrigé A aggrave cette faiblesse en répétant à chaque question l'assertion catégorique et fausse « le rapport ne commente pas cette question », tandis que le Corrigé B se borne à un « rapport non fourni » plus prudent, complété d'une note de transparence honnête. B l'emporte donc d'une courte tête, essentiellement grâce à une meilleure honnêteté/fiabilité de ses commentaires du correcteur, à exactitude et complétude équivalentes.

## Notes par dimension

| Dimension | opus-max-sansrap | opus-xhigh-sansrap | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 3 | 5 | opus-xhigh-sansrap |
| Respect du périmètre programme (MPSI+MP) | 9 | 9 | égalité |
| Complétude | 9 | 9 | égalité |
| Concision et clarté pédagogique | 9 | 9 | égalité |
| Qualité des commentaires du correcteur | 5 | 7 | opus-xhigh-sansrap |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement irréprochables sur l'ensemble des 15 questions. Vérifications faites : Q1 (compacité + bornes atteintes), Q2 (Cauchy-Schwarz + cas d'égalité), Q3b (dérivée au max intérieur, admissibilité de u_k(t)), Q3d (argument de symétrie pour le 4e produit scalaire croisé u_k⊥u'_m), Q7a (développement multilinéaire), Q8b (base×hauteur), Q8c (Hadamard), Q9b et Q13a/Q15. Aucune erreur détectée dans aucun des deux. A traite 9b par projection + Hadamard étendu aux familles liées ; B par le lemme det(S+N)≥det(S) (S SDP, N positive) via théorème spectral et racine carrée — les deux preuves sont correctes, complètes (cas familles liées traités) et dans le périmètre MP. Égalité de très haut niveau.
- **Fidélité au rapport du jury** (opus-xhigh-sansrap) — Le rapport du jury EST fourni dans les documents et commente en détail chacune des 15 questions (statistiques 8,06/20, écart-type, Partie IV peu traitée, difficulté relative de 3b, 9b, 13a, 15, pièges précis comme « borne supérieure non atteinte » en 1a ou « propriété définie sur des vecteurs de norme 1 » en 4a). Or les deux corrigés affirment à tort que le rapport n'a pas été communiqué et n'exploitent aucune de ses données. Aucun des deux n'invente de remarque de jury (faute cardinale évitée). Mais A aggrave en répétant à chaque question « Le rapport ne commente pas cette question (rapport non fourni) », affirmation doublement fausse (le rapport est fourni ET commente chaque question). B se limite à « Rapport non fourni » sans prétendre que le jury serait muet sur la question : misrepresentation moindre.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Tout est dans le programme MP : espaces euclidiens, déterminants et formes multilinéaires alternées, théorème spectral (Q7c, Q9b de B), topologie (compacité, connexité par arcs en Q14-15), théorème des bornes atteintes. La construction de la racine carrée d'une matrice symétrique définie positive (B, Q9b) est standard et licite en MP. Aucun outil hors-programme employé de part et d'autre.
- **Complétude** (égalité) — Les deux corrigés traitent intégralement les questions 1 à 15 avec toutes leurs sous-questions, y compris les cas d'égalité (4c, 8c) et les deux sens des équivalences (13a, 15). La profondeur est bien calibrée sur la difficulté : 3b, 9b, 13a et 15, signalées difficiles par le rapport, reçoivent les développements les plus détaillés dans les deux copies.
- **Concision et clarté pédagogique** (égalité) — Rédaction « de copie » dans les deux cas, avec structure Stratégie/Rédaction/Commentaire, résultats encadrés et fil directeur explicite. A ajoute une « carte stratégique » et une légende de figure (parallélotope) utiles ; B propose une synthèse finale claire. Équilibre global équivalent, sans délayage.
- **Qualité des commentaires du correcteur** (opus-xhigh-sansrap) — Sur le fond des pièges intrinsèques, les deux corrigés sont pertinents et concordent d'ailleurs avec la substance du rapport (borne atteinte en 1a, usage de la dérivée en 3b, symétrie en 3d, oubli du cas famille liée en 9b). Mais A insère systématiquement la mention fausse « le rapport ne commente pas cette question », trompeuse et inutile, alors que B se contente d'un « Rapport non fourni » accompagné d'une note de transparence finale honnête. Les avertissements de B sont donc d'une fiabilité supérieure.

## Erreurs critiques repérées

- **opus-max-sansrap**, QToutes (commentaires)  — Affirmation répétée et fausse : « Le rapport ne commente pas cette question (rapport non fourni) ». Le rapport du jury est effectivement fourni et commente chacune des 15 questions. Ce n'est pas une fabrication de remarque (faute cardinale), mais une misreprésentation factuelle systématique du document du jury, qui nuit à la promesse de fidélité.
- **opus-xhigh-sansrap**, QRemarque générale et commentaires — Affirme que « le rapport du jury ne figure pas dans les documents communiqués » alors qu'il est fourni. Erreur factuelle, mais plus limitée que celle de A : B ne prétend pas que le jury est silencieux sur les questions et ne fabrique aucune statistique.

## Questions discriminantes

- **QQ3b (orthogonalité u'_k ∈ Vect(u_{k+1},...,u_p)^⊥ via dérivée)** → égalité : Les deux établissent l'admissibilité de u_k(t) pour toutes les contraintes de niveau k, la dérivabilité (dénominateur √(1+t²) non nul) et concluent par f'(0)=0 avec maximum intérieur. Calculs identiques et corrects.
- **QQ3d (orthogonalité deux à deux des W_k)** → égalité : Tous deux identifient correctement que le produit scalaire croisé u_k⊥u'_m (k<m) n'est pas donné directement par 3b/3c mais nécessite la version symétrique de la construction (échange V↔V'). Argument correct des deux côtés.
- **QQ9b (inégalité de type Cauchy-Schwarz sur Ω_p)** → égalité : Deux preuves distinctes mais toutes deux correctes et complètes : A réduit à |det Gram(b,b')|≤1 par projection orthogonale + Hadamard étendu ; B utilise le lemme det(S+N)≥det(S) (S SDP via théorème spectral et racine carrée). Les deux traitent explicitement le cas des familles liées et évitent l'anachronisme du produit scalaire de la Partie III, conformément à la logique du sujet.
- **QQ15 (connexité par arcs ⟺ p≤d-1)** → égalité : Les deux fournissent les DEUX constructions nécessaires : la rotation simultanée dans les plans orthogonaux W_k (exploitant l'indication 3d) pour changer de sous-espace, et le retournement d'orientation via une direction f⊥V (possible ssi p<d). Le cas p=d (paire de points antipodaux, donc partie discrète non connexe par arcs) est correctement traité des deux côtés.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
