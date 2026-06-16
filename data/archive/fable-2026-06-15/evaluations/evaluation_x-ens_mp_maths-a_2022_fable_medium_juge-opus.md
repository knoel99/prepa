# Évaluation de copie — X-ENS Maths A MP 2022 — fable_medium

*Juge : claude-opus-4-8 (effort high) — 2026-06-13T20:14:01*  
*Copie : `data/generated/corriges/corrige_x-ens_mp_maths-a_2022_fable_medium.md` — rapport du jury fourni*

## Verdict

- **Note jury : 19.5/20** — note simulée au concours (barème de question, pondération par difficulté)
- **Score qualité : 20.0/20** — six critères pondérés (calcul déterministe, docs/BAREME.md §3)
- Fidélité au rapport : **10/10** (axe séparé)

> Copie intégralement juste et rigoureuse sur les 15 questions, traitant à fond la partie IV que quasiment personne n'a abordée (13a, 14b, 15) et les questions discriminantes (3b, 9b, 10a, 12). Le rapport indique une moyenne de 8,06 et seulement 12 copies à 20/20 : cette copie figure dans ce tout petit peloton de tête. On reste à 19,5 plutôt que 20 par prudence de jury sur le volume, mais la maîtrise est de niveau tête de classement.

> **Synthèse du correcteur.** Copie remarquable, qui résout l'ensemble du problème avec une rigueur constante et sans faute. Les questions élémentaires (1a, 3a, 4b, 5a, 8a) sont rédigées avec le soin exigé par le rapport (atteinte des bornes, cardinal de la famille, justification du caractère alterné au sens de l'énoncé), et les questions difficiles sont menées à terme : argument d'extremum intérieur en 3b, gestion du cas M non inversible en 7a, cas d'égalité avec stricte positivité en 8c, reconstruction de V^perp en 13a, critère séquentiel avec continuité multilinéaire en 14b, et surtout la double implication complète de 15 (TVI pour p=d, rotations dans les plans orthogonaux W_k puis retournement d'orientation via V^perp pour p≤d-1). Les questions antérieures sont systématiquement citées, les notations de l'énoncé respectées, la distinction p/d maintenue. Aucun bluff. C'est une copie de tête de classement, qui aurait visé le 20/20 en salle ; note jury 19,5.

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

- **Exactitude** (10/10) — Aucune erreur mathématique détectée sur les 15 questions, y compris les points les plus délicats (7a avec M non inversible, 8c cas d'égalité, 13a reconstruction de V^perp, 15 dans les deux sens). Calculs porteurs vérifiés exacts.
- **Rigueur & justification** (10/10) — Hypothèses vérifiées au point d'emploi (compacité, atteinte des bornes, admissibilité avant annulation de dérivée, stricte positivité avant passage égalité-produit, continuité multilinéaire). Questions antérieures systématiquement citées.
- **Honnêteté intellectuelle** (10/10) — Aucun bluff ; aucune borne supérieure déguisée en maximum ; chaque dépendance est explicitée. Les arguments délicats (lemme d'annulation, symétrie 3b') sont prouvés, non parachutés.
- **Complétude & profondeur** (10/10) — Intégralité du sujet traitée, y compris toute la partie IV 'peu touchée dans l'ensemble' et les questions pivots 3b, 9b, 10a, 12, 13a, 14b, 15. Aucun grappillage.
- **Maîtrise du cours & périmètre** (10/10) — Outils MPSI/MP correctement nommés (théorème des bornes atteintes, Cauchy-Schwarz et son cas d'égalité, Gram-Schmidt, Bolzano-Weierstrass, continuité des multilinéaires en dim finie, TVI). Notations de l'énoncé respectées, distinction p/d maintenue.
- **Rédaction, structure & concision** (10/10) — Structure exemplaire, quantificateurs explicites, résultats encadrés, stratégie annoncée puis rédigée proprement. Les commentaires intercalés n'altèrent pas la qualité des démonstrations, qui sont autonomes et précises.
- **Fidélité au rapport** (10/10) — Les statistiques citées (2272 copies, moyenne 8,06, écart-type 3,70, ~100 copies au-dessus de 14, 12 à 20/20, 'un peu plus faible que les années précédentes') sont exactes et traçables dans le rapport. Les mises en garde du jury (borne sup non atteinte en 1a, dérivée sans usage en 3b, symétrie u/u' en 3d, vecteurs de norme 1 en 4a, déterminant=transposée en 6b, M non inversible en 7a, p≠n en 7b, colonne nulle et cardinal C(d,p) en 10b, indice manquant en 10c, partie p=d accessible en 15) sont toutes reprises fidèlement et au bon endroit, sans invention.

## Crédit par question

*Répartition : plein 33 — aucun bluff signalé*

| Question | Crédit | Motif |
|---|---|---|
| 1a | plein | Compacité des sphères unités en dimension finie (fermés bornés), continuité de la forme bilinéaire, théorème des bornes atteintes : l'atteinte est explicitement justifiée, piège du jury évité. |
| 1b | plein | Récurrence complète ; l'ensemble admissible est identifié comme produit des sphères de V_k et V'_k avec calcul de dimension garantissant la non-vacuité — exactement ce qu'exigeait le jury. |
| 2 | plein | Récurrence, exhibition du couple (a,a) admissible via dim F_k≥1, majoration par Cauchy-Schwarz et cas d'égalité ; argument 'max vaut 1' présent. |
| 3a | plein | Famille orthonormée libre de cardinal p=dim V ; justification du cardinal mentionnée comme attendu. |
| 3b | plein | Question difficile traitée intégralement : vérification de l'admissibilité de u_k(t), extremum intérieur, annulation de la dérivée — le point décisif que peu de copies maîtrisaient. |
| 3c | plein | Découle proprement de 3b citée explicitement et de l'orthonormalité. |
| 3d | plein | Les quatre orthogonalités traitées, dont la (3b') obtenue par symétrie des rôles — souligné par le jury comme souvent omis. |
| 4a | plein | Positivité via a→-a (vecteurs unitaires, piège du jury évité), décroissance par emboîtement, bijection arccos. Complet. |
| 4b | plein | Matrice de Gram diagonale, produit des cos θ_k. |
| 4c | plein | Majoration et cas d'égalité (chaque cos=1, Cauchy-Schwarz, V=V') avec réciproque. |
| 5a | plein | Multilinéarité et caractère alterné au sens exact de l'énoncé (effet d'une permutation des colonnes), justification rigoureuse. |
| 5b | plein | Linéarité de f mise en évidence au bon endroit, alternance transportée. |
| 6a | plein | f_e explicitée, application de 5b avec F et f clairement nommés. |
| 6b | plein | Transposition de Gram + invariance du déterminant par transposition (la symétrie seule insuffisante, avertissement respecté). |
| 6c | plein | Difficulté conceptuelle (valeurs dans A_p) bien gérée : évaluation en tout u, linéarité par slot et alternance via 6a,6b. |
| 7a | plein | Lemme d'annulation sur familles à répétition, développement multilinéaire, M non inversible correctement gérée — voie validée par le jury. |
| 7b | plein | Sens liée nul ; sens libre via base orthonormée de Vect(e) (p≠d traité) et Ω_p(b)(b)=1. |
| 7c | plein | Cas liée nul, cas libre det(M)²≥0 par double 7a. |
| 8a | plein | Gram(b,b)=I_p, vol=1. |
| 8b | plein | Décomposition du projeté, linéarité en première colonne, nullité sur famille liée, Gram diagonale par blocs — méthode validée. |
| 8c | plein | Récurrence via 8b et Pythagore, cas d'égalité traités avec stricte positivité des facteurs (point crucial). |
| 9a | plein | vol=|det P| explicité à partir de 7c et 8a. |
| 9b | plein | Cas dégénéré par 7b, cas général par bases orthonormées et 'fin de la partie I' (4a,4b) pour majorer par 1 — plan exact du rapport. |
| 10a | plein | Justification combinatoire précise : élimination des uplets à répétition, regroupement (α,σ) unique, identification au déterminant de Gram. |
| 10b | plein | Produit scalaire (défini via 10a), orthonormalité (colonne nulle si α≠β), dimension C(d,p) correcte. |
| 10c | plein | Bijection par l'indice manquant, isométrie envoyant base orthonormée sur base orthonormée. |
| 11 | plein | Application de 10a à Ω_p(v), symétrisation par 6b, questions citées. |
| 12 | plein | Ω_p(u)(v)=det Gram intrinsèque, coïncidence sur famille génératrice + bilinéarité — argument complet. |
| 13a | plein | (⇐) par 7a ; (⇒) délicate via lemme de reconstruction de V^perp comme noyau, mobilisant 6a,6b,7a,7b,7c. Intégralement traitée. |
| 13b | plein | Existence (Gram-Schmidt préserve l'orientation, signe du déterminant) et unicité (vol=1) ; justifie que C contient une base orthonormée. |
| 14a | plein | Norme 1 via 11 et 8a ; injectivité par 13a et argument de signe sur les orientations. |
| 14b | plein | Borné par 14a, fermé par critère séquentiel (extractions successives, compacité sphère unité), continuité de Ω_p justifiée par multilinéarité en dimension finie. |
| 15 | plein | Double implication complète : p=d non connexe (TVI sur deux points opposés), p≤d-1 connexe par rotations dans les plans W_k orthogonaux (3d) puis retournement d'orientation via V^perp. Question la plus dure du sujet, intégralement résolue. |

## Erreurs critiques

- *Aucune erreur critique signalée par le juge.*

---

*Avertissements : (1) le juge est lui-même un modèle, possiblement apparenté à l'auteur de la copie — notes à lire en relatif entre configurations plutôt qu'en absolu ; (2) barème et doctrine : `docs/BAREME.md` (X / X-ENS uniquement).*
