# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T01:56:22*  
*Corrigé A = **fable-high**, Corrigé B = **fable-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-xhigh**  
- Score fable-high : **53** / Score fable-xhigh : **54**

> Les deux corrigés sont des quasi-jumeaux d'une qualité exceptionnelle : mathématiquement irréprochables, fidèles au rapport du jury (statistiques et mises en garde toutes traçables), dans le périmètre du programme, complets et pédagogiquement soignés. Aucune erreur mathématique ni remarque inventée n'a été décelée dans l'un ou l'autre. La différence est cosmétique et tient à l'articulation : B dégage en 9b une identité réutilisable (★) qui rend la réciproque de 13a plus élégante et mieux reliée au reste du sujet, et adopte en 7a une identité matricielle directe qui contourne entièrement le piège de la matrice de passage signalé par le jury, ainsi qu'une rédaction de 14b légèrement plus directe. A compense par un 'lemme préliminaire' bien organisé en partie II. Le verdict penche d'un cheveu pour B au titre de la concision/structure, mais la parité est essentielle : les deux sont publiables tels quels.

## Notes par dimension

| Dimension | fable-high | fable-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 9 | 9 | égalité |
| Respect du périmètre programme | 9 | 9 | égalité |
| Complétude | 9 | 9 | égalité |
| Concision et clarté pédagogique | 8 | 9 | fable-xhigh |
| Qualité des commentaires du correcteur | 9 | 9 | égalité |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement irréprochables sur l'ensemble des 15 questions. Tous les points délicats sont correctement traités : annulation de la dérivée en un extremum intérieur (3b, avec vérification que la perturbation reste admissible et calcul de φ'(0) correct dans les deux cas — A donne φ'(0)=⟨u_l,u'_k⟩, B donne la forme close φ'(t)=(⟨u_l,u'_k⟩−t⟨u_k,u'_k⟩)/(1+t²)^{3/2}, équivalentes et exactes), cas dégénérés (familles liées) systématiquement isolés (7b,7c,8b,8c,9b,13a), cas d'égalité de Cauchy-Schwarz et stricte positivité des facteurs en 8c, déterminant invariant par transposition en 6b, matrice non nécessairement inversible en 7a. Aucune erreur détectée dans l'un ou l'autre.
- **Fidélité au rapport du jury** (égalité) — Les statistiques (2272 copies, 8,06/20, écart type 3,70, 6,59 pour les internationaux, ~100 copies >14, 12 copies à 20/20) sont citées exactement par les deux. Les mises en garde attribuées au jury sont toutes traçables : borne sup atteinte (1a), préciser les sous-espaces (1b), max=1 + Cauchy-Schwarz (2), vecteurs de norme 1 (4a), transposée du déterminant (6b), p≠n (7b), colonne nulle de Gram et cardinal de I_p (10b), partie p=d la plus accessible (15). Aucune remarque inventée dans les deux corrigés.
- **Respect du périmètre programme** (égalité) — Les deux restent dans le programme MP/MPSI : continuité des applications multilinéaires en dimension finie, Bolzano-Weierstrass, théorème des bornes atteintes, Gram-Schmidt, déterminant par blocs, TVI. B justifie la continuité de Ω_p par un argument explicite de coordonnées polynomiales (via 10a), A invoque directement le théorème de continuité des applications multilinéaires en dimension finie : les deux voies sont au programme. B évite tout recours à une matrice de passage en 7a (identité Gram(e',u)=M·Gram(e,u)), ce qui est marginalement plus robuste vis-à-vis de l'avertissement du jury, mais A utilise la voie 'caractère alterné' également endossée.
- **Complétude** (égalité) — Les deux traitent l'intégralité des 15 questions avec une profondeur calibrée sur la difficulté : soin maximal sur les questions peu réussies (2, 3b, 8b, 9b, 13a, 14b, 15). Les deux établissent les résultats réutilisables (A via un 'lemme préliminaire' structurant la partie II ; B via l'identité (★) en 9b réutilisée en 13a). Aucune question survolée.
- **Concision et clarté pédagogique** (fable-xhigh) — Les deux sont longs mais structurés. B présente un léger avantage de structure : l'identité (★) dégagée en 9b (|Ω_p(e)(e')|=vol_p(e)vol_p(e')·det Gram(u,u')) est réinvestie telle quelle en 13a, réduisant la redondance, là où A reconstruit une caractérisation (∗) autonome de V⊥ — correcte mais plus coûteuse. La rédaction de 14b par B (compacité de S^p comme produit fini de compacts) est plus directe que les 'extractions successives' de A. Différence mineure.
- **Qualité des commentaires du correcteur** (égalité) — Commentaires de qualité équivalente, fidèles au rapport, signalant pour chaque question les écueils réels (dérivée sans but en 3b, symétrie insuffisante du produit scalaire en 6b, oubli de la norme 1 en 4a, cardinal de I_p en 10b) et les méthodes endossées par le jury. Les deux invitent à citer explicitement les questions antérieures, conformément au rappel du rapport.

## Erreurs critiques repérées

- *Aucune erreur critique signalée par le juge.*

## Questions discriminantes

- **Q3b (annulation de la dérivée en un extremum)** → égalité : Les deux exhibent la perturbation u_k(t), vérifient son admissibilité, et concluent par φ'(0)=0. Calculs de φ'(0) corrects dans les deux ; B donne la forme close de φ'(t), A une forme intermédiaire équivalente. Tous deux insistent, comme le jury, sur le rôle de l'argument d'extremum (et non du seul calcul de dérivée).
- **Q7a (M non inversible)** → fable-xhigh : B utilise l'identité matricielle directe Gram(e',u)=M·Gram(e,u) puis la multiplicativité du déterminant, sans aucune référence à une matrice de passage — exactement le piège signalé par le jury. A passe par le lemme (iii) (expansion p-linéaire alternée), correct et endossé aussi, mais plus lourd.
- **Q9b puis 13a (inégalité de Cauchy-Schwarz généralisée et réciproque de la colinéarité)** → fable-xhigh : B dégage en 9b l'identité précise (★) puis l'exploite en 13a pour conclure élégamment det(Gram(u,u'))=1 et appliquer le cas d'égalité 4c. A traite 13a via une caractérisation autonome (∗) de V⊥ par les zéros de Ω_p(e) : également correcte et complète, mais plus longue et moins articulée au reste du sujet.
- **Q14b (compacité)** → égalité : Méthode séquentielle conforme au rapport dans les deux, avec justification de la continuité de Ω_p, de l'orthonormalité de la famille limite et de l'appartenance de la limite à l'image. B mentionne aussi la variante fermé+borné. Parité.
- **Q15 (connexité par arcs)** → égalité : Démonstrations identiques sur le fond : cas p=d (paire {ω,−ω}, non connexe par TVI) et cas p≤d−1 par concaténation (retournement via vecteur de V⊥, rotation simultanée dans les plans W_k orthogonaux deux à deux de 3d). Constructions des w_k et vérifications d'orthonormalité correctes dans les deux.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
