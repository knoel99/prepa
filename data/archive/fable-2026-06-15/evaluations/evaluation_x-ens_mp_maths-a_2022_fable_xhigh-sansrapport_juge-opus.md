# Évaluation de copie — X-ENS Maths A MP 2022 — fable_xhigh-sansrapport

*Juge : claude-opus-4-8 (effort high) — 2026-06-13T20:13:48*  
*Copie : `data/generated/corriges/corrige_x-ens_mp_maths-a_2022_fable_xhigh-sansrapport.md` — sans rapport du jury*

## Verdict

- **Note jury : 19.5/20** — note simulée au concours (barème de question, pondération par difficulté)
- **Score qualité : 20.0/20** — six critères pondérés (calcul déterministe, docs/BAREME.md §3)
- Fidélité au rapport : — (rapport non fourni)

> Copie intégralement juste, complète et rigoureuse sur les 15 questions, y compris les questions discriminantes (3.b, 9.b, 13.a, 15) traitées avec tous les cas dégénérés et toutes les vérifications d'hypothèses. Une telle copie, rarissime en salle sur ce sujet, correspond à une tête de classement ; on réserve le demi-point au caractère idéal/exhaustif d'un corrigé de référence plutôt qu'à un écueil identifié.

> **Synthèse du correcteur.** Copie exceptionnelle qui résout l'intégralité du problème de manière exacte et rigoureuse. Tous les attendus de l'épreuve sont satisfaits : justification de l'atteinte des bornes par compacité, traitement systématique des familles liées avant les libres (7.b, 7.c, 9.b, 13.a), exploitation correcte des cas d'égalité de Cauchy-Schwarz et de Hadamard avec l'argument de stricte positivité, séparation nette des deux sens des équivalences. Les questions charnières sont menées à terme sans faiblesse : argument variationnel impeccable en 3.b (point intérieur, admissibilité, dérivée nulle), synthèse des Parties I et II en 9.b via les matrices de passage orthogonales, fabrication d'une famille test en 13.a, et surtout la question 15 où le cas p=d est traité séparément par le TVI et où les chemins du cas p≤d-1 sont vérifiés rester dans l'ensemble des familles orthonormées en utilisant l'orthogonalité des plans W_k de 3.d. Aucun bluff, aucune erreur. Note quasi maximale.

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

- **Exactitude** (10/10) — Toutes les questions sont traitées avec des résultats exacts ; vérification des calculs porteurs (φ'(0)=⟨u_l,u'_k⟩, Ω_p(e)(e)=det(M)², dualité δ_{αβ}, dim=C(d,p)) : aucune erreur mathématique détectée.
- **Rigueur & justification** (10/10) — Hypothèses systématiquement vérifiées au point d'emploi (non-vacuité des compacts, point intérieur avant annulation de la dérivée, stricte positivité avant cas d'égalité), questions antérieures citées explicitement, cas dégénérés (familles liées) traités avant les libres.
- **Honnêteté intellectuelle** (10/10) — Aucun bluff ; les points sensibles sont signalés et démontrés (renversement des inclusions par orthogonalité, nécessité du TVI en p=d, dépendance des chemins à p≤d-1). Les mentions 'rapport non fourni' sont des constats honnêtes.
- **Complétude & profondeur** (10/10) — Les 15 questions sont traitées à fond, y compris les pivots difficiles 3.b, 9.b, 13.a et 15 ; aucun grappillage, les synthèses inter-parties sont menées jusqu'au bout.
- **Maîtrise du cours & périmètre** (10/10) — Outils MPSI/MP correctement nommés (bornes atteintes, image continue d'un compact, continuité des applications multilinéaires en dim finie, TVI, relation d'équivalence des chemins), notations de l'énoncé respectées.
- **Rédaction, structure & concision** (10/10) — Rédaction soignée, structurée par stratégie/rédaction, résultats encadrés, quantificateurs explicites, double implications clairement séparées ; français correct et précis sans verbosité inutile.

## Crédit par question

*Répartition : plein 33 — aucun bluff signalé*

| Question | Crédit | Motif |
|---|---|---|
| 1.a | plein | Compacité de S_V×S_{V'} (fermé borné en dim finie), continuité du produit scalaire (bilinéarité), théorème des bornes atteintes, non-vacuité (p≥1) : tout est justifié. |
| 1.b | plein | Récurrence propre, calcul explicite dim V_k = p-k+1 ≥ 1 garantissant la non-vacuité, identification des contraintes comme produit de sphères compactes. |
| 2 | plein | Récurrence forte, vérification de toutes les contraintes d'admissibilité de (w,w), cas d'égalité de Cauchy-Schwarz exploité (colinéarité puis λ=1). |
| 3.a | plein | Famille orthonormée libre de cardinal p=dim V est base ; résultat symétrique pour u' signalé. |
| 3.b | plein | Argument variationnel complet : u_k+tu_l≠0 pour tout t, admissibilité de (u_k(t),u'_k), maximum intérieur, φ'(0)=⟨u_l,u'_k⟩ vérifié exactement, remarque de symétrie. |
| 3.c | plein | Assemblage correct : 3.b citée au bon rang l, conclusion par bilinéarité sur la somme. |
| 3.d | plein | Les quatre produits scalaires entre générateurs traités, dont la relation croisée ⟨u_k,u'_l⟩=0 via l'argument symétrique. |
| 4.a | plein | Encadrement c_k∈[0,1] (positivité par symétrie a↦-a, Cauchy-Schwarz), emboîtement A_{k+1}⊆A_k, décroissance via arccos. |
| 4.b | plein | Gram(u,u') diagonale par les relations d'orthogonalité de 3.b, déterminant = produit des cos θ_k. |
| 4.c | plein | Majoration et cas d'égalité par double implication, le sens V=V'⇒égalité réutilisant correctement la question 2. |
| 5.a | plein | Linéarité partielle et relation de signature démontrées par réindexation dans S_p avec multiplicativité de ε. |
| 5.b | plein | Composition : linéarité et relation de signature obtenues en citant 5.a. |
| 6.a | plein | Identification colonne j = f(u_j) avec f linéaire, application de 5.b. |
| 6.b | plein | Gram(u,e)=ᵗGram(e,u), invariance du det par transposition. |
| 6.c | plein | A_p(E,ℝ) justifié comme espace vectoriel, linéarité et signature de Ω_p testées point par point via 6.a/6.b, conclusion sur l'égalité de fonctions. |
| 7.a | plein | Gram(e',u)=M·Gram(e,u) par calcul matriciel, multiplicativité du déterminant. |
| 7.b | plein | Double implication, cas lié traité d'abord (lignes liées), cas libre via Gram-Schmidt et Ω_p(b)(b)=1. |
| 7.c | plein | Cas lié nul, cas libre Ω_p(e)(e)=det(M)²≥0 via 7.a et 6.b. |
| 8.a | plein | Gram=I_p, vol_p(b)=1. |
| 8.b | plein | Opérations élémentaires ligne/colonne, matrice diagonale par blocs, déterminant produit, racine carrée avec positivité ; remarque que e n'est pas supposée libre. |
| 8.c | plein | Hadamard par récurrence avec 8.b et Pythagore ; cas d'égalité rigoureux exploitant la stricte positivité des facteurs (liberté). |
| 9.a | plein | Réutilisation du calcul de 7.c avec M=ᵗP^e_b, vol_p(e)=|det P^e_b|. |
| 9.b | plein | Synthèse I+II : cas dégénérés traités, factorisation Gram(e,e')=M·Gram(b,b')·ᵗM', passage à u,u' par matrices orthogonales, majoration par 4.b/4.c. |
| 10.a | plein | Lemme d'annulation sur répétitions, lemme de détermination, dualité Ω_p(e_α)(e_β)=δ_{αβ} (argument ligne nulle par stricte croissance), conclusion correcte. |
| 10.b | plein | Produit scalaire (caractère défini via 10.a), base orthonormée par dualité, dimension C(d,p). |
| 10.c | plein | Bijection j↦ĵ, isométrie base orthonormée sur base orthonormée, conservation du produit scalaire vérifiée par bilinéarité, bijectivité par dimension. |
| 11 | plein | Décomposition de Ω_p(u) via 10.a, évaluation en v, symétrie 6.b : identité de Cauchy-Binet intrinsèque. |
| 12 | plein | Remarque que 11 vaut pour toute base orthonormée (prémisses ne dépendant que de l'orthonormalité), conclusion par bilinéarité sur famille génératrice. |
| 13.a | plein | Double implication ; sens direct inventif via v_1∈V'^⊥\V^⊥ justifié par renversement des inclusions par orthogonalité, Ω_p(e)(v)≠0 vérifié. |
| 13.b | plein | Existence d'une base orthonormée dans C (changement de signe change de classe), det M=vol_p(e) sans valeur absolue grâce à l'orientation, unicité par évaluation en b. |
| 14.a | plein | Norme 1 via 11 et 8.a ; injectivité en deux étages (égalité des sous-espaces par 13.a puis des orientations par signe du déterminant). |
| 14.b | plein | Image = Ω_p(K) par double inclusion, K compact (fermé borné), continuité de Ω_p (multilinéaire dim finie), image continue d'un compact. |
| 15 | plein | Double implication complète : cas p=d traité séparément (deux points + TVI), cas p≤d-1 par chemins explicites restant dans K (V^⊥≠0 essentiel, plans W_k orthogonaux de 3.d), concaténation par relation d'équivalence. |

## Erreurs critiques

- *Aucune erreur critique signalée par le juge.*

---

*Avertissements : (1) le juge est lui-même un modèle, possiblement apparenté à l'auteur de la copie — notes à lire en relatif entre configurations plutôt qu'en absolu ; (2) barème et doctrine : `docs/BAREME.md` (X / X-ENS uniquement).*
