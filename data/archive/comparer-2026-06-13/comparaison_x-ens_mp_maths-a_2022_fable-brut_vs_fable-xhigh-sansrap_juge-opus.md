# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T15:52:28*  
*Corrigé A = **fable-brut**, Corrigé B = **fable-xhigh-sansrap** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-brut**  
- Score fable-brut : **46** / Score fable-xhigh-sansrap : **43**

> Sur le critère prioritaire — l'exactitude mathématique — les deux corrigés sont essentiellement équivalents et de très haute qualité : aucune erreur de démonstration n'a été repérée dans l'un ou l'autre, et les questions difficiles (3b, 9b, 13a, 15) sont traitées avec rigueur, cas dégénérés et cas d'égalité compris. La départition se joue donc sur les autres dimensions. Corrigé B est pédagogiquement plus riche (carte stratégique, mises en garde nombreuses qui, ironiquement, recoupent le rapport réel), ce qui lui donne l'avantage sur la qualité des commentaires. Mais B commet un défaut grave de fidélité : il affirme 34 fois que le rapport du jury « n'est pas fourni au dossier » alors qu'il l'est et le commente abondamment — assertion factuelle fausse, répétée, qui entame la crédibilité d'un corrigé de référence. Corrigé A, plus concis et de facture « copie », ne contient aucune affirmation fausse sur le dossier. Math à égalité, A l'emporte de justesse grâce à sa fidélité (par neutralité) et sa concision, B payant cher sa fausse disqualification du rapport.

## Notes par dimension

| Dimension | fable-brut | fable-xhigh-sansrap | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 6 | 3 | fable-brut |
| Respect du périmètre programme (MPSI+MP) | 9 | 9 | égalité |
| Complétude | 9 | 9 | égalité |
| Concision et clarté pédagogique | 9 | 7 | fable-brut |
| Qualité des commentaires du correcteur | 4 | 6 | fable-xhigh-sansrap |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement irréprochables sur l'ensemble des 15 questions. Aucune erreur de démonstration détectée : les vérifications de compacité (1a,1b), l'argument variationnel (3b : non-annulation de u_k+tu_l, admissibilité du couple, dérivée nulle en point intérieur), le calcul de φ'(0)=⟨u_l,u'_k⟩, l'inégalité de Hadamard avec cas d'égalité (8c), la synthèse I+II (9b), la dualité Ω_p(e_α)(e_β)=δ_{αβ} (10a), la formule de Cauchy-Binet (11) et les chemins dans K via 3d (15) sont tous corrects dans les deux versions. Les cas dégénérés (familles liées) sont traités des deux côtés. Égalité au plus haut niveau.
- **Fidélité au rapport du jury** (fable-brut) — Le rapport du jury EST fourni au dossier et commente chaque question (1a à 15). A ne le cite pas mais ne le trahit pas. B, en revanche, répète 34 fois la mention fausse « rapport non fourni au dossier » et fonde tous ses commentaires sur cette prémisse erronée, alors que le rapport existe et est détaillé (moyenne 8,06/20, 3b difficile, 9b et 13a peu traitées, mise en garde 4a sur les vecteurs de norme 1, etc.). Aucun des deux n'invente de statistique ou de remarque attribuée au jury (B n'attribue rien), mais l'affirmation factuelle fausse et répétée de B sur le contenu du dossier est exactement le type de défaut de crédibilité que le contexte proscrit pour un corrigé publié.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Les deux restent strictement dans le programme MP : compacité par Bolzano-Weierstrass, fermé borné en dimension finie, image continue d'un compact, continuité des applications multilinéaires en dimension finie, théorème des bornes atteintes et TVI, Gram-Schmidt, déterminant et opérations élémentaires (MPSI), changement de bases orthonormées. Aucun outil hors-programme. Égalité.
- **Complétude** (égalité) — Les deux traitent l'intégralité des questions avec une profondeur calibrée sur la difficulté : 3b, 9b, 13a et 15 (signalées peu traitées par le rapport) reçoivent le plus de soin dans les deux versions. B ajoute une carte stratégique et un ordre de traitement, mais cela n'augmente pas la couverture mathématique, identique. Égalité.
- **Concision et clarté pédagogique** (fable-brut) — A adopte une rédaction « de copie » dense, avec préliminaires factorisés (P1–P3) et remarque de symétrie réutilisée — chaque phrase porte un argument. B est plus verbeux (carte stratégique, commentaires systématiques répétant la même formule fausse), ce qui dilue la lecture, même si le résultat est mis en valeur dans des encadrés. Le rapport rappelle que les rédactions de plusieurs pages n'étaient pas nécessaires : A colle mieux à cet esprit.
- **Qualité des commentaires du correcteur** (fable-xhigh-sansrap) — A ne propose quasiment aucun commentaire (préliminaires + une remarque finale sur Plücker). B fournit des mises en garde nombreuses et réellement utiles (sup atteint, cas d'égalité de Cauchy-Schwarz en Q2/Q4c, traiter les familles liées en premier, caractère intérieur du maximum en 3b, passage par matrices orthogonales en 9b), qui recoupent d'ailleurs fidèlement le contenu réel du rapport. B l'emporte sur la richesse pédagogique, mais perd de la valeur car ces conseils sont présentés comme indépendants d'un rapport prétendu absent.

## Erreurs critiques repérées

- **fable-xhigh-sansrap**, QTout le corrigé (commentaires de chaque question) — Défaut critique non mathématique : B affirme à 34 reprises « le rapport ne commente pas cette question (rapport non fourni au dossier) », alors que le rapport du jury EST fourni et commente chaque question en détail. Pour un corrigé de référence destiné à publication et censé être fidèle au rapport, cette assertion factuelle fausse et répétée mine la confiance, même si B n'invente aucune statistique ni remarque attribuée au jury.

## Questions discriminantes

- **Q3b (argument de perturbation et dérivée nulle en un extremum)** → égalité : Les deux mènent identiquement l'argument : définition de u_k(t)=(u_k+tu_l)/√(1+t²), vérification de l'admissibilité du couple, maximum en t=0 point intérieur donc φ'(0)=0=⟨u_l,u'_k⟩. A et B vérifient tous deux les trois points sensibles signalés par le rapport (non-annulation du dénominateur, admissibilité, intériorité).
- **Q9b (synthèse Parties I et II)** → égalité : Les deux traitent d'abord les cas liés (membre de gauche nul) puis le cas libre par factorisation de Gram via changements de bases. A passe directement aux familles u,u' de la Partie I ; B passe par des bases orthonormées quelconques b,b' puis des matrices orthogonales Q,Q' pour rejoindre u,u'. Les deux sont corrects et complets ; B est légèrement plus prudent sur le passage à des b.o.n. arbitraires, A plus direct.
- **Q13a (sens direct : colinéarité ⇒ même Vect)** → égalité : A introduit l'opérateur N(ω) et démontre le lemme N(Ω_p(e))=Vect(e)^⊥ ; B fabrique une famille test à partir de v_1∈V'^⊥∖V^⊥ (existence justifiée par renversement des inclusions). Les deux approches sont rigoureuses et correctes ; aucune ne bâcle la justification de l'existence du vecteur séparateur.
- **Q10c (isométrie pour p=d−1)** → fable-xhigh-sansrap : B construit directement l'application linéaire envoyant la b.o.n. (e_j) sur la b.o.n. (Ω_{d-1}(e_ĵ)) et vérifie la conservation du produit scalaire par bilinéarité — sobre et complet. A fait le même travail mais via det_e et un calcul de signe (-1)^{d-k} plus délicat ; correct mais moins économique. Léger avantage à B.
- **Q15 (connexité par arcs, cas p=d vs p≤d−1)** → égalité : Les deux traitent séparément p=d (image à deux points antipodaux, impossibilité par TVI) et p≤d−1 (chemin de renversement d'orientation utilisant V^⊥≠{0}, puis rotation simultanée dans les plans W_k orthogonaux issus de 3d). Vérification du maintien dans K (normes, orthogonalités) faite des deux côtés. Rédactions équivalentes et complètes.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
