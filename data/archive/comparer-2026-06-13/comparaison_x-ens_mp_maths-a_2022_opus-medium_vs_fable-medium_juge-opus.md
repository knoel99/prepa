# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T01:58:46*  
*Corrigé A = **opus-medium**, Corrigé B = **fable-medium** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-medium**  
- Score opus-medium : **90** / Score fable-medium : **92**

> Deux corrigés de très haute qualité, tous deux exempts d'erreur mathématique, fidèles au rapport du jury et strictement dans le périmètre du programme MP. Ils suivent les mêmes stratégies sur l'ensemble des questions et leurs commentaires sont également utiles et traçables. Le départage se joue à la marge : B l'emporte de peu grâce à une rigueur supérieure sur les questions les plus discriminantes que le rapport signale comme peu réussies (notamment le développement combinatoire complet en 10a, le lemme autonome de reconstruction de V^⊥ en 13a, l'explicitation du lemme alterné en 7a et le traitement détaillé de 14b), au prix d'une rédaction plus longue. A conserve l'avantage de la concision « de copie » prônée par le jury, mais ne devance B sur aucune question de fond. Verdict : B légèrement meilleur, écart faible.

## Notes par dimension

| Dimension | opus-medium | fable-medium | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 10 | fable-medium |
| Fidélité au rapport du jury | 9 | 9 | égalité |
| Respect du périmètre programme (MPSI+MP) | 10 | 10 | égalité |
| Complétude | 9 | 10 | fable-medium |
| Concision et clarté pédagogique | 9 | 8 | opus-medium |
| Qualité des commentaires du correcteur | 9 | 9 | égalité |

### Justifications par dimension

- **Exactitude mathématique** (fable-medium) — Aucun des deux corrigés ne contient d'erreur mathématique : démonstrations correctes, cas dégénérés (familles liées en 7b/7c/9b, p≠d) traités, théorèmes nommés (bornes atteintes, Cauchy-Schwarz, continuité des applications multilinéaires en dim finie). B est toutefois plus rigoureux sur les questions techniques : en 10a il fait le développement combinatoire complet aboutissant à la formule du déterminant (A se contente d'un argument de coïncidence sur les tuples de base, correct mais elliptique) ; en 13a(⇒) B construit un lemme autonome de reconstruction de V^⊥, alors que A s'appuie sur les bases principales de la Partie I (correct mais moins direct) ; en 7a B explicite le lemme d'annulation sur familles à répétition. Égalité de fond, léger avantage B sur la solidité des étapes les plus délicates.
- **Fidélité au rapport du jury** (égalité) — Les deux corrigés tracent fidèlement les statistiques (moyenne 8,06 ; écart-type 3,70 ; ~100 copies >14 ; 12 copies à 20) ; B ajoute correctement le nombre de copies (2272) et la moyenne internationale (6,59). Les commentaires de chaque question reprennent fidèlement les formulations du rapport (1a borne sup non atteinte, 3b dérivée mal exploitée, 6b transposée nécessaire, 7a matrice non inversible, 10b colonne nulle si α≠β, 14b extraction et compacité). Aucune remarque de jury inventée n'a été détectée dans l'un ou l'autre.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Les deux corrigés restent strictement dans le programme MP : continuité des applications multilinéaires en dimension finie, propriété de Bolzano-Weierstrass, compact = fermé borné, théorème des bornes atteintes, TVI, projection orthogonale, Gram-Schmidt, déterminant et produit mixte. Aucun outil hors-programme employé.
- **Complétude** (fable-medium) — Les deux traitent l'intégralité des questions 1 à 15, y compris la Partie IV peu abordée par les candidats. B est légèrement plus complet sur les questions difficiles : justification de l'existence d'une ONB dans l'orientation C via Gram-Schmidt en 13b, argument de stricte positivité des facteurs en 8c, traitement séparé fermé/borné détaillé en 14b. A est également complet mais parfois plus condensé sur ces points.
- **Concision et clarté pédagogique** (opus-medium) — A est plus proche du format « copie » prôné par le jury (« pas de rédactions complexes de plusieurs pages »), avec des rédactions denses mais suffisantes. B, plus long et plus détaillé (lemmes intermédiaires, figures), est très clair mais parfois au-delà du nécessaire ; ses ajouts de rigueur restent toutefois pertinents sur les questions difficiles. Léger avantage A pour la concision attendue.
- **Qualité des commentaires du correcteur** (égalité) — Dans les deux corrigés, chaque commentaire est utile, fidèle au rapport et oriente l'élève vers les pièges réels (norme 1 oubliée en 4a, dérivée à relier à la maximalité en 3b, transposée du déterminant en 6b, p≠d en 7b, indice manquant en 10c, rôle exact de p≤d-1 en 15). Qualité équivalente.

## Erreurs critiques repérées

- *Aucune erreur critique signalée par le juge.*

## Questions discriminantes

- **Q10a (décomposition de ω sur la base des Ω_p(e_α))** → fable-medium : B effectue le développement combinatoire complet de ω(u) en regroupant les uplets injectifs par leur réarrangement croissant (α,σ), faisant apparaître exactement det(Gram(e_α,u)) — c'est la « justification combinatoire précise » réclamée par le rapport. A obtient le résultat par un argument de coïncidence sur les tuples de base, correct mais plus elliptique.
- **Q13a (colinéarité de Ω_p(e),Ω_p(e') ⟺ Vect(e)=Vect(e'))** → fable-medium : Les deux sont corrects. B propose un lemme autonome identifiant Vect(e)^⊥ au noyau de Ω_p(e) en première position, donnant une preuve intrinsèque de l'implication délicate. A s'appuie sur les bases principales de la Partie I et le cas d'égalité de 4c (correct, mais dépend d'un transport de |det Gram| entre ONB). Léger avantage B pour l'autonomie de l'argument.
- **Q3b (annulation de la dérivée en un extremum)** → égalité : Les deux relient correctement le calcul de φ'(0)=⟨u_l,u'_k⟩ à la maximalité de ⟨u_k,u'_k⟩ via l'admissibilité de u_k(t), exactement le point que le rapport signale comme manquant dans beaucoup de copies.
- **Q8b (vol_p(e)=‖pr(e_1)‖·vol_{p-1}(e_2^p))** → égalité : A utilise une matrice de transvection triangulaire (det 1) et la structure bloc-diagonale ; B décompose e_1=pr(e_1)+w et annule les termes liés via 7b puis bloc-diagonalise. Les deux méthodes sont correctes et conformes à la trame du rapport.
- **Q9b (|Ω_p(e)(e')|≤vol_p(e)vol_p(e'))** → égalité : Les deux suivent exactement le plan du rapport : cas non libre par 7b, puis bases orthonormées b,b', argument type 7a et majoration par la fin de la Partie I (det Gram(u,u')=Πcosθ_k≤1). Rédactions équivalentes.
- **Q15 (connexité par arcs ⟺ p≤d-1)** → égalité : Les deux traitent correctement le cas p=d (image réduite à deux points opposés, non connexe par TVI) et construisent pour p≤d-1 un chemin principal via les blocs orthogonaux W_k (question 3d) plus un retournement d'orientation utilisant un vecteur de V^⊥, en mettant en évidence le rôle exact de l'hypothèse p≤d-1.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
