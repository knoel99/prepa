# Évaluation de copie — X-ENS Maths A MP 2022 — fable_xhigh

*Juge : claude-opus-4-8 (effort high) — 2026-06-13T20:14:01*  
*Copie : `data/generated/corriges/corrige_x-ens_mp_maths-a_2022_fable_xhigh.md` — rapport du jury fourni*

## Verdict

- **Note jury : 20/20** — note simulée au concours (barème de question, pondération par difficulté)
- **Score qualité : 20.0/20** — six critères pondérés (calcul déterministe, docs/BAREME.md §3)
- Fidélité au rapport : **10/10** (axe séparé)

> Copie intégralement juste et rigoureuse couvrant la totalité du sujet, y compris la partie IV très sélective (13a, 14b, 15) que le rapport signale comme rarement abordée. Le rapport indique 12 copies à 20/20 sur 2272 (moyenne 8,06) : ce niveau correspond exactement à une telle copie. Tous les pièges transversaux (p vs d, E vs R^n, caractérisation alternée d'alterné) sont évités. Aucune raison de retrancher un point.

> **Synthèse du correcteur.** Copie remarquable, de niveau tête de classement. Les 33 questions sont traitées sans aucune erreur mathématique et avec une rigueur constante : atteinte des bornes établie (et non simplement existence d'un sup), hypothèses des théorèmes vérifiées au point d'emploi, cas dégénérés (familles liées) et cas d'égalité systématiquement traités, questions antérieures citées explicitement et au bon indice. Les questions pivots les plus sélectives — 3b (argument d'extremum après vérification d'admissibilité), 9b (identité (⋆) plus forte que l'inégalité demandée), 13a (sens réciproque délicat synthétisant plusieurs parties), 14b (critère séquentiel avec continuité de Ω_p justifiée) et 15 (les deux sens, avec exploitation fine de 3d et du dégagement d-p≥1) — sont menées à terme avec une maîtrise complète. Les pièges identifiés par le jury (confusion p/d, espace abstrait E, caractérisation d'alterné) sont tous évités. Rédaction structurée, concise et soignée. Note maximale justifiée.

## Notes par critère

| # | Critère | Poids | Note /10 |
|---|---|:--:|:--:|
| 1 | Exactitude | 30 % | 10 |
| 2 | Rigueur & justification | 25 % | 10 |
| 3 | Honnêteté intellectuelle | 10 % | 10 |
| 4 | Complétude & profondeur | 15 % | 10 |
| 5 | Maîtrise du cours & périmètre | 10 % | 10 |
| 6 | Rédaction, structure & concision | 10 % | 10 |

### Justifications

- **Exactitude** (10/10) — Aucune erreur mathématique détectée sur l'ensemble des 33 questions ; calculs porteurs vérifiés (φ'(0)=⟨u_l,u'_k⟩, dimension C(d,p), identité (⋆), déterminant diagonal par blocs). Tous les résultats sont justes.
- **Rigueur & justification** (10/10) — Hypothèses vérifiées au point d'emploi (compacité, atteinte des bornes, p≠d, M non inversible), questions antérieures citées explicitement, cas dégénérés (familles liées) systématiquement traités, cas d'égalité justifiés par stricte positivité.
- **Honnêteté intellectuelle** (10/10) — Aucun bluff ; chaque pas est démontré, les points subtils (orientation dans 14a, double usage de 6b dans 8b) sont signalés plutôt que maquillés.
- **Complétude & profondeur** (10/10) — Toutes les questions traitées à fond, y compris les pivots difficiles (3b, 9b, 13a, 14b, 15) que le jury indique rarement abordés. La partie IV est intégralement résolue.
- **Maîtrise du cours & périmètre** (10/10) — Outils MPSI/MP correctement nommés et appliqués (Bolzano-Weierstrass, bornes atteintes, Gram-Schmidt, continuité des applications multilinéaires en dim finie). Notations et définitions de l'énoncé respectées ; le caractère alterné est utilisé via la définition imposée.
- **Rédaction, structure & concision** (10/10) — Structure exemplaire, quantificateurs explicites, résultats encadrés, justifications concises mais complètes, références précises aux questions antérieures. Français impeccable.
- **Fidélité au rapport** (10/10) — Les statistiques citées (2272 copies, 8,06/20, écart-type 3,70, ~100 copies au-dessus de 14, 12 copies à 20/20, parties I-II largement traitées, partie IV peu abordée) sont rigoureusement conformes au rapport. Les attendus et mises en garde sont repris fidèlement et au bon endroit (atteinte du sup en 1a, précision des sous-espaces en 1b, trois ingrédients en 2, vecteurs de norme 1 en 4a, transposée en 6b, p≠n en 7b, colonne nulle en 10b, cardinal C(d,p), etc.). Aucune statistique ni remarque inventée.

## Crédit par question

*Répartition : plein 33 — aucun bluff signalé*

| Question | Crédit | Motif |
|---|---|---|
| 1a | plein | Compacité de S_V×S_{V'} (fermés bornés en dim finie), continuité du produit scalaire bilinéaire, théorème des bornes atteintes : l'atteinte du sup est établie, contrairement au piège signalé par le jury. |
| 1b | plein | Récurrence finie propre, avec précision des sous-espaces V_k=V∩Vect(u_1..u_{k-1})^⊥ et justification dim V_k≥1 garantissant la non-vacuité des sphères. |
| 2 | plein | Les trois ingrédients attendus figurent : récurrence, minoration du sup par 1 via (a,a) avec a∈V∩V', majoration par Cauchy-Schwarz et cas d'égalité. |
| 3a | plein | Famille orthonormée donc libre, cardinal p=dim V : base orthonormée. Argument exact et concis. |
| 3b | plein | Question difficile traitée intégralement : vérification que (u_k(t),u'_k) est admissible, calcul de φ'(0)=⟨u_l,u'_k⟩ (vérifié exact), argument d'extremum intérieur. C'est précisément ce que le jury déplorait absent. |
| 3c | plein | Utilise 3b à l'indice exact, orthogonalité aux générateurs. Correct. |
| 3d | plein | Version symétrique (3b') justifiée par symétrie de la construction, les quatre produits scalaires traités avec leur justification. |
| 4a | plein | Majoration par Cauchy-Schwarz, positivité via a→-a (en notant que -a reste unitaire et admissible, point que le jury signale comme oublié par beaucoup), décroissance par emboîtement. |
| 4b | plein | Gram diagonale par 3d, produit des cos θ_k. Correct. |
| 4c | plein | Inégalité et équivalence complète par double implication, réciproque via question 2. Cas d'égalité de Cauchy-Schwarz exploité. |
| 5a | plein | Multilinéarité et caractère alterné établis avec la double réindexation (j=σ(i) puis ρ=τσ^{-1}) écrite explicitement, exactement le soin que le jury réclamait. |
| 5b | plein | Composition avec localisation explicite de la linéarité de f, conformément à l'attente du rapport. |
| 6a | plein | Explicitation de f_e:x↦(⟨e_i,x⟩)_i et application précise de 5b. |
| 6b | plein | Gram(u,e)=ᵗGram(e,u) plus invariance du det par transposition : les deux arguments présents, la symétrie seule étant insuffisante (cf. rapport). |
| 6c | plein | Question conceptuelle bien posée : égalités de fonctions vérifiées pour tout u, en transférant 6a et 6b. Structure d'espace vectoriel de A_p rappelée. |
| 7a | plein | Calcul direct Gram(e',u)=M·Gram(e,u) évitant le piège des matrices de passage (M non inversible), multiplicativité du déterminant. |
| 7b | plein | Double implication ; sens libre traité via base orthonormée b de Vect(e) avec attention à p≤d, et Ω_p(b)(b)=1. |
| 7c | plein | Cas dégénéré traité d'abord, puis carré det(M)² via 7a/6b. Correct. |
| 8a | plein | Gram(b,b)=I_p, vol=1. Immédiat et exact. |
| 8b | plein | Décomposition e_1=pr(e_1)+w, annulation via 7b, double usage de 6b pour les deux arguments, déterminant diagonal par blocs. Schéma complet attendu par le jury. |
| 8c | plein | Récurrence de Hadamard, Pythagore, et cas d'égalité soigneusement traité via stricte positivité des facteurs. |
| 9a | plein | |det P^e_b| obtenu par la chaîne 7a/6b avec attention à la transposition entre conventions. |
| 9b | plein | Cas dégénérés, puis réduction aux familles u,u' de la partie I ; établit l'identité (⋆) plus forte que l'inégalité demandée, réinvestie en 13a. |
| 10a | plein | Lemme d'annulation déduit de la définition de l'énoncé, unicité de la factorisation (α,σ), identification de la somme intérieure avec Ω_p(e_α)(u). Justification combinatoire complète. |
| 10b | plein | Caractère défini via 10a, orthonormalité avec le point subtil de la colonne nulle pour α≠γ, dimension C(d,p) correcte (pas d^p ni C(d,p)p!). |
| 10c | plein | Bijection I_{d-1}↔{1..d} par indice manquant, isométrie via Pythagore et polarisation. Correct. |
| 11 | plein | Application de 10a à Ω_p(u) puis 6b, références précises au point d'emploi. |
| 12 | plein | Indépendance de la base via la famille génératrice {Ω_p(u)} et l'intrinsicité de det(Gram(u,v)). Argument exact attendu par le jury. |
| 13a | plein | Double implication ; sens réciproque délicat mené via colinéarité, identité (⋆) de 9b et cas d'égalité de 4c. Synthèse de plusieurs parties. |
| 13b | plein | Choix d'une base orthonormée DANS la classe C justifié, existence (Ω_p(b)) et unicité (test sur b, vol=1) établies. |
| 14a | plein | Norme via 11 et Gram(b,b)=I_p ; injectivité via 13a PLUS argument de signe (det=+1) sur les orientations, point souvent oublié. |
| 14b | plein | Continuité de Ω_p justifiée par lecture en coordonnées (10a/10b), puis critère séquentiel via compacité de S^p et orthonormalité de la limite. Complet. |
| 15 | plein | Les deux sens : non-connexité pour p=d via TVI sur ⟨γ(t),ω_0⟩∈{±1} ; connexité pour p≤d-1 par retournement d'orientation (dégagement w∈V^⊥, d-p≥1) et rotation simultanée dans les W_k orthogonaux (3d). Rédaction rigoureuse. |

## Erreurs critiques

- *Aucune erreur critique signalée par le juge.*

---

*Avertissements : (1) le juge est lui-même un modèle, possiblement apparenté à l'auteur de la copie — notes à lire en relatif entre configurations plutôt qu'en absolu ; (2) barème et doctrine : `docs/BAREME.md` (X / X-ENS uniquement).*
