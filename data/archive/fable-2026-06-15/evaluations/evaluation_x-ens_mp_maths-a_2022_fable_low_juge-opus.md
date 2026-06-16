# Évaluation de copie — X-ENS Maths A MP 2022 — fable_low

*Juge : claude-opus-4-8 (effort high) — 2026-06-13T20:14:08*  
*Copie : `data/generated/corriges/corrige_x-ens_mp_maths-a_2022_fable_low.md` — rapport du jury fourni*

## Verdict

- **Note jury : 19.5/20** — note simulée au concours (barème de question, pondération par difficulté)
- **Score qualité : 19.3/20** — six critères pondérés (calcul déterministe, docs/BAREME.md §3)
- Fidélité au rapport : **10/10** (axe séparé)

> Copie intégralement juste et rigoureuse, traitant les 15 questions jusqu'aux plus discriminantes (partie IV quasi déserte en salle). Le rapport indique moyenne 8,06 et seulement 12 copies à 20/20 : une copie de ce niveau, sans erreur et avec les parties III-IV maîtrisées, se situe en tête de classement. On retient 19,5 plutôt que 20 pour la légère maladresse de Q15 (signes) et la parenthèse confuse de 7b, vénielles mais réelles.

> **Synthèse du correcteur.** Copie exceptionnelle qui couvre la totalité du sujet avec une rigueur soutenue. Tous les points de barème signalés par le rapport sont sécurisés : atteinte des bornes en 1a, récurrence et Cauchy-Schwarz en 2, usage de la dérivée en 3b, symétrie des rôles en 3d, positivité sur vecteurs unitaires en 4a, det(tA)=det(A) en 6b, évitement du piège de non-inversibilité en 7a, distinction p≠dim E en 7b, justification combinatoire en 10a, caractérisation N(f)=Vect(f)^perp en 13a, critère séquentiel et extraction diagonale en 14b. La partie IV, « à peine touchée » par les candidats réels, est ici menée à terme. Les seules réserves sont mineures : une parenthèse embrouillée dans le sens direct de 7b et une gestion des signes un peu maladroite à l'étape 1 de la question 15, sans conséquence sur la validité. Les calculs porteurs vérifiés (dérivée en 3b, identité trigonométrique en 15, formule du déterminant en 7a) sont exacts. Copie de tête de classement.

## Notes par critère

| # | Critère | Poids | Note /10 |
|---|---|:--:|:--:|
| 1 | Exactitude | 30 % | 10 |
| 2 | Rigueur & justification | 25 % | 9 |
| 3 | Honnêteté intellectuelle | 10 % | 10 |
| 4 | Complétude & profondeur | 15 % | 10 |
| 5 | Maîtrise du cours & périmètre | 10 % | 10 |
| 6 | Rédaction, structure & concision | 10 % | 9 |

### Justifications

- **Exactitude** (10/10) — Aucune erreur mathématique décelée sur l'ensemble des 15 questions ; calculs porteurs vérifiés (φ'(0)=⟨u_l,u'_k⟩ en 3b, identité trigonométrique sin²s+sin²r+2sin s sin r cos(s+r)=sin²(s+r) en 15, det(M) en 7a). Cas dégénérés correctement traités.
- **Rigueur & justification** (9/10) — Hypothèses de théorèmes vérifiées au point d'emploi, atteinte des bornes prouvée, questions antérieures citées explicitement, cas d'égalité détaillés. Seules réserves : parenthèse confuse dans le sens direct de 7b et gestion un peu hand-wavy des signes à l'étape 1 de Q15, qui n'invalident pas les preuves.
- **Honnêteté intellectuelle** (10/10) — Aucun bluff ; les points délicats (piège de non-inversibilité en 7a, distinction p vs dim E en 7b, rôle de p≤d-1 isolé à l'étape 2 de 15) sont signalés et traités de front.
- **Complétude & profondeur** (10/10) — Toutes les questions traitées à fond, y compris les pivots difficiles peu réussis en salle (3b, 9b, 10a, 13a, 14b, 15) que le rapport signale comme rarement abordés.
- **Maîtrise du cours & périmètre** (10/10) — Outils strictement au programme MP (compacité Bolzano-Weierstrass, caractérisation des isométries par image d'une BON, Gram-Schmidt, det(tA)=det(A)) ; définitions et notations de l'énoncé scrupuleusement respectées.
- **Rédaction, structure & concision** (9/10) — Structure exemplaire, quantificateurs explicites, résultats mis en valeur, stratégie annoncée. Léger flottement rédactionnel dans le traitement des signes en Q15 ; les encarts « commentaire du correcteur » alourdissent mais n'altèrent pas la lisibilité mathématique.
- **Fidélité au rapport** (10/10) — Toutes les statistiques citées sont traçables dans le rapport (2272 copies, moyenne 8,06/20, écart-type 3,70 ; 6,59/20 pour les internationaux ; ~100 copies au-dessus de 14, 12 notes à 20/20 ; parties I-II largement traitées, premières questions de III, partie IV peu touchée). Les commentaires question par question reprennent fidèlement les attendus et mises en garde du rapport (atteinte de la borne en 1a, caractère maximal en 3b, vecteurs de norme 1 en 4a, det(tA) en 6b, non-inversibilité en 7a, p≠n en 7b, cardinal de I_p en 10b, p=d le plus accessible en 15) sans rien inventer.

## Crédit par question

*Répartition : plein 33 — aucun bluff signalé*

| Question | Crédit | Motif |
|---|---|---|
| 1a | plein | Compacité des sphères unités (fermé borné en dim finie), continuité du produit scalaire, théorème des bornes atteintes : l'atteinte est explicitement justifiée, l'écueil signalé par le jury est évité. |
| 1b | plein | Récurrence avec sous-espaces V_k, V'_k explicités et dimensions ≥1 justifiées ; précisément le point réclamé par le rapport. |
| 2 | plein | Récurrence, vecteur unitaire de V∩V∩orthogonal, max=1 et cas d'égalité de Cauchy-Schwarz : les trois ingrédients valorisés sont présents. |
| 3a | plein | Famille orthonormée donc libre, cardinal p = dim V. |
| 3b | plein | Courbe admissible u_k(t), maximum intérieur en 0, annulation de la dérivée φ'(0)=⟨u_l,u'_k⟩ ; calcul correct et usage de la dérivée bien motivé (question difficile rarement réussie). |
| 3c | plein | Combinaison de l'orthonormalité et de 3b, citée explicitement. |
| 3d | plein | Les quatre orthogonalités traitées, symétrie des rôles justifiée par (3b'). |
| 4a | plein | Encadrement [0,1] (Cauchy-Schwarz + positivité via a'→-a' sur vecteurs unitaires) et décroissance par accumulation des contraintes ; erreur classique du jury évitée. |
| 4b | plein | Gram diagonale par 3d, déterminant = produit des cos. |
| 4c | plein | ≤1, cas d'égalité V=V' avec réciproque, via Cauchy-Schwarz. |
| 5a | plein | Propriétés du déterminant comme forme p-linéaire alternée, vérification de l'adéquation avec la définition de l'énoncé (action de σ). |
| 5b | plein | Composition, intervention de la linéarité de f clairement située. |
| 6a | plein | Application linéaire f explicitée, colonnes de Gram = f(u_j), application de 5b. |
| 6b | plein | Transposition de Gram + det(A)=det(tA) ; ne se contente pas de la symétrie du produit scalaire. |
| 6c | plein | Problème posé proprement (Ω_p à valeurs dans A_p(E,R)), raisonnement point par point via 6a et 6b. |
| 7a | plein | Développement multilinéaire, annulation des indices répétés, regroupement par permutations donnant det(M) ; piège de la non-inversibilité de M évité. |
| 7b | plein | Double implication, base orthonormée prise dans Vect(e) (p≠dim E), Ω_p(b)(b)=1≠0 ; le sens direct comporte une parenthèse un peu confuse mais l'argument propre par multilinéarité est fourni. |
| 7c | plein | Cas lié et libre, carré det(M)² via 7a et 6b. |
| 8a | plein | Gram=I_p, vol=1. |
| 8b | plein | Décomposition e_1=pr(e_1)+w, annulation des termes liés, Gram diagonale par blocs. |
| 8c | plein | Récurrence d'Hadamard, Pythagore, cas d'égalité soigneusement précisé (deux conditions, facteurs strictement positifs). |
| 9a | plein | vol_p(e)²=det(P)² via 7a et 6b, analogue à 7c. |
| 9b | plein | Cas dégénéré, bases orthonormées, réduction par 7a et majoration |Ω_p(b)(b')|≤1 par la fin de la partie I : schéma exactement attendu. |
| 10a | plein | Lemme Ω_p(e_α)(e_β)=δ, justification combinatoire (indices répétés, réordonnement par σ avec ε(σ)) réduisant l'indexation à I_p. |
| 10b | plein | Produit scalaire (défini-positif via 10a), famille orthonormée, dimension C(d,p) correctement calculée. |
| 10c | plein | Bijection par l'indice manquant, isométrie par image d'une BON, caractérisation de cours. |
| 11 | plein | Décomposition 10a de Ω_p(v), évaluation en u, double usage de 6b, références explicites. |
| 12 | plein | Réécriture ⟨Ω_p(u),Ω_p(v)⟩=Ω_p(u)(v) via 11, indépendant de la base ; argument de bilinéarité et de génération par les Ω_p(u). |
| 13a | plein | Double implication ; sens difficile traité par caractérisation N(f)=Vect(f)^perp avec les deux inclusions soigneusement établies. |
| 13b | plein | Existence (Ω_p(e) avec e BON de C, Gram-Schmidt préserve l'orientation), unicité par vol_p(e)=1. |
| 14a | plein | Norme 1 par 11 et det(Gram(e,e))=1, injectivité par 13a + argument de signe sur le déterminant de passage. |
| 14b | plein | Critère séquentiel, extraction diagonale finie, compacité de la sphère de E, continuité de f↦Ω_p(f) justifiée par les coordonnées polynomiales ; question très rarement traitée, ici complète. |
| 15 | plein | Les deux sens traités : non-connexité pour p=d par TVI, connexité pour p≤d-1 par rotation simultanée dans les W_k (identité trigonométrique correcte) puis retournement d'orientation via w⊥V'. La gestion des signes à l'étape 1 est un peu maladroite mais la preuve aboutit ; question la plus difficile du sujet, essentiellement résolue. |

## Erreurs critiques

- *Aucune erreur critique signalée par le juge.*

---

*Avertissements : (1) le juge est lui-même un modèle, possiblement apparenté à l'auteur de la copie — notes à lire en relatif entre configurations plutôt qu'en absolu ; (2) barème et doctrine : `docs/BAREME.md` (X / X-ENS uniquement).*
