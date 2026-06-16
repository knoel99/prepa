# Évaluation de copie — X-ENS Maths A MP 2022 — fable_high

*Juge : claude-opus-4-8 (effort high) — 2026-06-13T20:13:56*  
*Copie : `data/generated/corriges/corrige_x-ens_mp_maths-a_2022_fable_high.md` — rapport du jury fourni*

## Verdict

- **Note jury : 19.5/20** — note simulée au concours (barème de question, pondération par difficulté)
- **Score qualité : 20.0/20** — six critères pondérés (calcul déterministe, docs/BAREME.md §3)
- Fidélité au rapport : **10/10** (axe séparé)

> Copie intégralement juste et rigoureuse, traitant les 15 questions du sujet, y compris la partie IV que le rapport décrit comme « peu touchée » et les questions pivots (3b, 9b, 13a, 14b, 15) « très rarement traitées correctement ». Le barème étant proportionnel à la difficulté, une telle copie relève des 12 copies à 20/20 mentionnées par le rapport. On retient 19,5 plutôt que 20 au titre de la prudence de commission, la copie étant par ailleurs sans faille démontrable.

> **Synthèse du correcteur.** Copie d'excellence, de niveau tête de classement. Le candidat traite l'intégralité du problème — préliminaires euclidiens (partie I), formes p-linéaires alternées et p-volume (partie II), structure euclidienne de A_p(E,R) (partie III) et propriétés topologiques de la grassmannienne orientée (partie IV) — sans erreur mathématique repérable. La rigueur est constante : atteinte des bornes effectivement prouvée (1a), vérifications de dimension légitimant les compacts (1b, 2), exploitation variationnelle de la maximalité par annulation de dérivée (3b), gestion du piège p≠d (7b) et de la non-inversibilité de M (7a) via un lemme multilinéaire factorisé, cas d'égalité traités avec stricte positivité des facteurs (8c), caractérisation fine de V^⊥ par les zéros de Ω_p (13a), extractions successives et continuité de l'application multilinéaire (14b), et double chemin de retournement/rotation dans les plans orthogonaux W_k pour la connexité (15). Les questions antérieures sont citées explicitement et précisément, conformément aux recommandations du jury. Aucun bluff, aucun trou maquillé. La rédaction est longue mais structurée et concise dans le propos. Verdict : 19,5/20.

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

- **Exactitude** (10/10) — Aucune erreur mathématique détectée sur l'ensemble des 15 questions et sous-questions. Vérifications faites sur les points porteurs (φ'(0)=⟨u_l,u'_k⟩ en 3b, Ω_p(e)(e)=det(M)² en 7c, dim=C(d,p) en 10b, caractérisation ★ en 13a, deux chemins en 15) : tous corrects. Cas dégénérés et d'égalité systématiquement traités.
- **Rigueur & justification** (10/10) — Hypothèses des théorèmes vérifiées au point d'emploi (bornes atteintes sur compact non vide, non-vacuité dim F_k≥1, admissibilité des couples test, stricte positivité des facteurs avant d'égaler un produit). Questions antérieures citées explicitement et précisément, exactement comme l'exige le jury. Lemme préliminaire factorisé proprement.
- **Honnêteté intellectuelle** (10/10) — Aucun bluff. Les points subtils (symétrie en 3d, transposition en 9a, p≠d en 7b, atteinte de la borne en 1a) sont signalés plutôt que masqués. Aucune inégalité indûment durcie, aucun théorème inventé.
- **Complétude & profondeur** (10/10) — Toutes les questions traitées à fond, y compris les pivots difficiles (3b, 8b/8c, 9b, 13a, 14b, 15) que le rapport signale comme très rarement réussis. Aucun grappillage : la partie IV, peu touchée par les candidats réels, est intégralement et correctement traitée.
- **Maîtrise du cours & périmètre** (10/10) — Outils strictement dans le programme MPSI/MP (déterminant et opérations élémentaires, Gram-Schmidt, compacité par Bolzano-Weierstrass, continuité des applications multilinéaires en dim finie, TVI). Notations et définitions de l'énoncé respectées ; le caractère alterné est utilisé au sens de l'énoncé ou l'équivalence justifiée. Opérateur de Hodge correctement signalé comme hors programme et non invoqué.
- **Rédaction, structure & concision** (10/10) — Structure exemplaire : stratégie puis rédaction, quantificateurs explicites, résultats encadrés, conclusions mises en valeur. Long mais sans délayage : chaque ligne sert. Français correct. Exactement le standard que le jury réclame.
- **Fidélité au rapport** (10/10) — 

## Crédit par question

*Répartition : plein 33 — aucun bluff signalé*

| Question | Crédit | Motif |
|---|---|---|
| 1a | plein | Compacité du produit des sphères (fermé borné en dim finie, non vide car p≥1), continuité du produit scalaire bilinéaire, théorème des bornes atteintes : l'atteinte de la borne est explicitement justifiée, exactement le point que le jury sanctionne quand il manque. |
| 1b | plein | Récurrence forte propre, avec vérification cruciale dim F_k ≥ p-(k-1) ≥ 1 garantissant la non-vacuité du compact ; précise bien sur quels sous-espaces on réapplique 1a. |
| 2 | plein | Récurrence, exhibition du couple admissible (a,a) montrant que le sup vaut 1, puis cas d'égalité de Cauchy-Schwarz pour conclure u_k=u'_k. Les trois ingrédients attendus par le jury sont présents. |
| 3a | plein | Famille orthonormée donc libre, cardinal p = dim V : base orthonormée. Justification complète et concise. |
| 3b | plein | Question difficile traitée correctement : vérification que la perturbation u_k(t) reste admissible, maximum intérieur en 0, annulation de la dérivée, calcul exact φ'(0)=⟨u_l,u'_k⟩. C'est précisément l'argument que peu de copies ont su mener. |
| 3c | plein | Deux orthogonalités citées avec les bons indices (orthonormalité de u et 3b), conclusion par bilinéarité. |
| 3d | plein | Justifie explicitement la symétrie des rôles de u et u' pour obtenir la 4e orthogonalité (★), puis énumère les quatre cas. Exactement la subtilité signalée par le jury. |
| 4a | plein | Majoration par Cauchy-Schwarz, positivité via le couple admissible (-u_k,u'_k) (norme 1 vérifiée), décroissance par emboîtement A_{k+1}⊂A_k. Évite l'erreur classique sur la norme 1. |
| 4b | plein | Gram diagonale via 3d, produit des cos θ_k. Correct. |
| 4c | plein | Inégalité et cas d'égalité traité dans les deux sens (égalité ⇒ V=V' via Cauchy-Schwarz, réciproque via la question 2). |
| 5a | plein | Multilinéarité et caractère alterné au sens de l'énoncé justifiés à partir des propriétés du déterminant en colonnes ; l'équivalence avec la définition de l'énoncé est explicitée. |
| 5b | plein | Linéarité partielle de g et caractère alterné transportés ; le passage où intervient la linéarité de f est mis en évidence, comme demandé. |
| 6a | plein | Application f explicite x↦(⟨e_i,x⟩)_i, linéaire, puis appel à 5b. Voie validée par le jury. |
| 6b | plein | Identifie Gram(u,e)=ᵗGram(e,u) puis invariance du déterminant par transposition — le jury insiste que la seule symétrie du produit scalaire ne suffit pas, ce qui est respecté. |
| 6c | plein | Vérifications point par point (égalités d'applications) de la linéarité et du caractère alterné de Ω_p à valeurs dans A_p(E,R), via 6a et 6b. Difficulté de l'objet bien gérée. |
| 7a | plein | Utilise le lemme (iii) (expansion multilinéaire alternée) sans hypothèse d'inversibilité de M, évitant le piège de la matrice de passage signalé par le jury. |
| 7b | plein | Double implication, base orthonormée de Vect(e) (et non de E — piège p≠d évité), calcul Ω_p(b)(b)=1. Complet. |
| 7c | plein | Cas lié puis Ω_p(e)(e)=det(M)²≥0 via 7a et 6b. Correct et réutilisable. |
| 8a | plein | Gram(b,b)=I_p, vol=1. Immédiat et juste. |
| 8b | plein | Décomposition e_1=n+w soignée, opérations élémentaires sur lignes/colonnes du déterminant donnant structure diagonale par blocs, conclusion sans hypothèse de liberté. Rédaction rigoureuse là où beaucoup ont échoué. |
| 8c | plein | Récurrence via 8b et Pythagore, cas d'égalité traité finement avec stricte positivité des facteurs (justifiée par la liberté). C'est exactement le point délicat exigé. |
| 9a | plein | Identification M=ᵗP_b^e, réutilisation de 7c, gestion de la transposition. Correct. |
| 9b | plein | Cas dégénérés, puis bases orthonormées b,b', matrices orthogonales A,A' reliant b,b' aux familles u,u' de la partie I pour majorer |Ω_p(b)(b')| par ∏cosθ_k≤1. Méthode complète conforme au rapport. |
| 10a | plein | Décomposition dans la base, élimination des uplets non injectifs (lemme i), bijection uplets injectifs ↔ I_p×S_p, reconnaissance de la formule de Leibniz. Justification combinatoire précise attendue. |
| 10b | plein | Produit scalaire (défini positif via 10a), orthonormalité via Ω_p(e_α)(e_β)=δ_{αβ} (ligne nulle si α≠β), dimension C(d,p) correctement calculée. |
| 10c | plein | Indice manquant, bijection, isométrie envoyant base orthonormée sur base orthonormée. Conforme à l'attendu, rarement traité. |
| 11 | plein | Application de 10a à Ω_p(u), évaluation en v, symétrie 6b ; références explicites aux questions, ce que le jury valorisait. |
| 12 | plein | Coïncidence des deux produits scalaires sur la famille génératrice (Ω_p(e_α)) via 11, puis bilinéarité. Idée exacte du rapport. |
| 13a | plein | Double implication ; sens difficile établi via la caractérisation (★) de V^⊥ par les zéros de Ω_p(e), avec preuve des deux sens. Très peu de copies y parvenaient. |
| 13b | plein | Existence d'une base orthonormée dans la classe C (Gram-Schmidt préserve l'orientation), existence de Ψ via Ω_p(b), unicité via vol_p(b)=1. Complet. |
| 14a | plein | Norme 1 via 11 et 8a, injectivité via 13a et argument de signe det M=1>0 pour les orientations. Schéma exact du rapport. |
| 14b | plein | Compacité par Bolzano-Weierstrass, extractions successives en nombre fini, limite orthonormée par continuité du produit scalaire, continuité de Ω_p multilinéaire en dim finie. Rigoureux. |
| 15 | plein | Double implication complète : cas p=d non connexe (image {ω,-ω}, TVI), cas p≤d-1 connexe par chemin de retournement (utilise dim V^⊥≥1) et rotation simultanée dans les plans W_k orthogonaux de la partie I. Question la plus difficile, intégralement traitée. |

## Erreurs critiques

- *Aucune erreur critique signalée par le juge.*

---

*Avertissements : (1) le juge est lui-même un modèle, possiblement apparenté à l'auteur de la copie — notes à lire en relatif entre configurations plutôt qu'en absolu ; (2) barème et doctrine : `docs/BAREME.md` (X / X-ENS uniquement).*
