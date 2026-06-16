# Évaluation de copie — X-ENS Maths A MP 2022 — fable_max-sansrapport

*Juge : claude-opus-4-8 (effort high) — 2026-06-13T20:13:51*  
*Copie : `data/generated/corriges/corrige_x-ens_mp_maths-a_2022_fable_max-sansrapport.md` — sans rapport du jury*

## Verdict

- **Note jury : 19.5/20** — note simulée au concours (barème de question, pondération par difficulté)
- **Score qualité : 19.8/20** — six critères pondérés (calcul déterministe, docs/BAREME.md §3)
- Fidélité au rapport : — (rapport non fourni)

> Copie intégralement juste et rigoureuse sur les 15 questions, y compris toutes les questions discriminantes et la synthèse finale (15). Hypothèses vérifiées, cas dégénérés traités, dépendances entre questions citées. Une telle copie est extrêmement rare en salle et relève de la tête de classement ; seul un léger excès de verbosité méta empêche le 20 plein.

> **Synthèse du correcteur.** Copie exemplaire qui traite la totalité du problème avec une rigueur de bout en bout. Chaque question est résolue complètement : justification de l'atteinte des bornes par compacité (1.a–1.b), maîtrise de l'argument variationnel (3.b), traitement explicite de la symétrie des rôles (3.d), assemblage I+II à la question charnière 9.b, détermination d'une forme alternée par ses valeurs sur les p-uplets croissants (10.a), caractérisation invariante de Vect(e) (13.a), et la synthèse topologique finale (15) où le rôle de 3.d et de la direction orthogonale à V sont parfaitement exploités. Aucune erreur, aucun bluff ; les cas dégénérés et les hypothèses des théorèmes sont systématiquement vérifiés, et les questions antérieures sont citées au bon endroit. Le seul reproche, mineur, est le caractère parfois verbeux des encarts stratégiques et des 'commentaires du correcteur', sans incidence sur la valeur mathématique. Note de tête de classement.

## Notes par critère

| # | Critère | Poids | Note /10 |
|---|---|:--:|:--:|
| 1 | Exactitude | 30 % | 10 |
| 2 | Rigueur & justification | 25 % | 10 |
| 3 | Honnêteté intellectuelle | 10 % | 10 |
| 4 | Complétude & profondeur | 15 % | 10 |
| 5 | Maîtrise du cours & périmètre | 10 % | 10 |
| 6 | Rédaction, structure & concision | 10 % | 9 |

### Justifications

- **Exactitude** (10/10) — Aucune erreur mathématique détectée sur l'ensemble des 15 questions ; vérifications refaites (φ'(0), ‖v_k‖²=1, w_k(1)=u'_k, cas d'égalité de Hadamard) toutes correctes.
- **Rigueur & justification** (10/10) — Hypothèses systématiquement vérifiées au point d'emploi (compacité, dimensions ≥1, stricte positivité), questions antérieures citées explicitement, cas dégénérés (familles liées) traités avant tout argument de base.
- **Honnêteté intellectuelle** (10/10) — Aucun bluff ; les limitations sont signalées (variantes hors programme comme l'étoile de Hodge explicitement marquées 'hors programme/culturel'), distinction égalité de valeurs/de fonctions soulignée.
- **Complétude & profondeur** (10/10) — Toutes les questions, y compris les pivots difficiles (1.b, 3.b, 9.b, 10.a, 13.a, 15), sont traitées à fond ; aucun grappillage.
- **Maîtrise du cours & périmètre** (10/10) — Outils MPSI+MP correctement nommés (bornes atteintes, continuité des multilinéaires en dimension finie, théorème de la base incomplète, projection orthogonale), notations de l'énoncé respectées.
- **Rédaction, structure & concision** (9/10) — Rédaction rigoureuse, structurée, quantificateurs explicites, résultats encadrés ; léger excès de méta-commentaire (carte stratégique, 'commentaire du correcteur' répétés) qui alourdit sans nuire au fond.

## Crédit par question

*Répartition : plein 33 — aucun bluff signalé*

| Question | Crédit | Motif |
|---|---|---|
| 1.a | plein | Non-vacuité, compacité (fermé+borné+dimension finie), continuité du produit scalaire et théorème des bornes atteintes : tout est justifié, la borne est bien établie comme atteinte. |
| 1.b | plein | Récurrence soignée ; l'ensemble des contraintes est identifié à un produit de sphères de sous-espaces de dimension p-(k-1)≥1, minoration explicitement vérifiée (cas dégénéré évité). |
| 2 | plein | Récurrence exhibant un vecteur unitaire de V∩V' admissible ; cas d'égalité de Cauchy-Schwarz via ‖a-a'‖²=2-2⟨a,a'⟩ correctement invoqué. |
| 3.a | plein | Famille orthonormée libre de cardinal p=dim V ; résultat symétrique pour u' noté. |
| 3.b | plein | Argument variationnel complet : non-annulation du dénominateur, admissibilité du couple perturbé, point intérieur, dérivée φ'(0)=⟨u_l,u'_k⟩ correctement calculée. |
| 3.c | plein | Orthogonalités issues de 3.a et 3.b appliquée au bon rang j≤k, conclusion par bilinéarité. |
| 3.d | plein | Symétrie des rôles (V,V')↔(V',V) énoncée et justifiée, les quatre orthogonalités établies, W_k deux à deux orthogonaux. |
| 4.a | plein | Encadrement s_k∈[0,1] (positivité via couple (a,-a')), décroissance par emboîtement des contraintes, bijection cos sur [0,π/2]. |
| 4.b | plein | Matrice de Gram diagonale par 3.d, det = ∏cosθ_k. |
| 4.c | plein | Inégalité ≤1 et cas d'égalité argumenté (un facteur <1 tue l'égalité), réciproque via Q2. |
| 5.a | plein | Propriétés du déterminant (p-linéarité, signature) correspondant exactement à la définition de A_p de l'énoncé. |
| 5.b | plein | Linéarité partielle et antisymétrie vérifiées via composition avec f, notation y_i=f(u_i). |
| 6.a | plein | Colonnes de Gram(e,u) identifiées comme images de l'application linéaire f_e, 5.b appliquée. |
| 6.b | plein | Gram(u,e)=ᵗGram(e,u), det invariant par transposition. |
| 6.c | plein | Structure d'espace vectoriel de A_p signalée, linéarité et antisymétrie transférées via 6.b avec quantification 'pour tout u' avant conclusion. |
| 7.a | plein | Gram(e',u)=M·Gram(e,u), multiplicativité du déterminant. |
| 7.b | plein | Double implication ; argument du noyau de la matrice de Gram rédigé sans trou. |
| 7.c | plein | Cas lié traité d'abord, cas libre via base orthonormée de Vect(e) faisant apparaître det(M)²≥0. |
| 8.a | plein | Gram(b,b)=I_p, vol=1. |
| 8.b | plein | Remplacement de e_1 par pr(e_1) dans les deux arguments via chaîne 7.a/6.b, matrice de Gram triangulaire par blocs, positivité justifiée. |
| 8.c | plein | Récurrence (Hadamard), Pythagore pour ‖pr(e_1)‖≤‖e_1‖, cas d'égalité avec stricte positivité des facteurs (liberté). |
| 9.a | plein | M=ᵗP^e_b, chaîne 7.a/6.b/8.a donnant vol=|det P^e_b|, sens des indices signalé. |
| 9.b | plein | Question charnière : cas dégénérés traités, partie I appliquée à V=Vect(e),V'=Vect(e') (hypothèses vérifiées), factorisation par 7.a/6.b et ∏cosθ_k∈[0,1]. |
| 10.a | plein | Trois maillons prouvés : nullité sur répétition, détermination par valeurs sur p-uplets croissants, calcul Ω_p(e_α)(e_β)=δ_αβ. |
| 10.b | plein | Produit scalaire (caractère défini via 10.a), base orthonormée, dim=C(d,p). |
| 10.c | plein | Isométrie explicite envoyant base orthonormée sur base orthonormée, conservation de la norme calculée, bijectivité par égalité des dimensions. |
| 11 | plein | Décomposition 10.a, évaluation, symétrisation par 6.b ; identification au produit scalaire (1). |
| 12 | plein | Croisement astucieux 11 'côté e' et 10.a 'côté f', indépendance de la base orthonormée établie. |
| 13.a | plein | Lemme de lecture du support (caractérisation de Vect(e)^⊥ invariante par colinéarité), double implication séparée, non-nullité des formes (7.b) utilisée. |
| 13.b | plein | Existence d'une base orthonormée dans la classe C justifiée, formule via 7.a/9.a (det>0), unicité testée sur e=b. |
| 14.a | plein | Norme 1 via 11 et 8.a ; injectivité en deux temps (sous-espace par 13.a puis orientation par signe du det). |
| 14.b | plein | Image = Ω_p(B), compacité de B (fermeture via continuité de b↦Gram(b,b)), continuité de Ω_p (théorème multilinéaire dimension finie), image continue d'un compact. |
| 15 | plein | Deux sens séparés ; p=d via composition par forme linéaire et intervalles de R ; p≤d-1 via retournement (z⊥V, hypothèse exploitée) et rotations dans les W_k orthogonaux (3.d), familles restant orthonormées. |

## Erreurs critiques

- *Aucune erreur critique signalée par le juge.*

---

*Avertissements : (1) le juge est lui-même un modèle, possiblement apparenté à l'auteur de la copie — notes à lire en relatif entre configurations plutôt qu'en absolu ; (2) barème et doctrine : `docs/BAREME.md` (X / X-ENS uniquement).*
