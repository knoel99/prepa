# Évaluation de copie — X-ENS Maths A MP 2022 — fable_brut

*Juge : claude-opus-4-8 (effort high) — 2026-06-13T20:14:13*  
*Copie : `data/generated/corriges/corrige_x-ens_mp_maths-a_2022_fable_brut.md` — sans rapport du jury*

## Verdict

- **Note jury : 19.5/20** — note simulée au concours (barème de question, pondération par difficulté)
- **Score qualité : 20.0/20** — six critères pondérés (calcul déterministe, docs/BAREME.md §3)
- Fidélité au rapport : — (rapport non fourni)

> Copie intégralement juste et rigoureuse sur la totalité d'un sujet X-ENS difficile, y compris les questions pivots (10c, 13a, 15) que très peu de candidats abordent en salle. Aucune erreur, aucune lacune décelable, rédaction de niveau tête de classement. La doctrine du jury accorde 19-20 à une telle copie même si elle était rarissime ; on réserve un demi-point au regard du caractère idéalement abouti, sans véritable défaut à pointer.

> **Synthèse du correcteur.** Copie remarquable, traitant l'intégralité du sujet (Q1 à Q15) avec exactitude et une rigueur constante. Les questions difficiles sont menées à terme : construction par récurrence en 1b, argument de dérivée en 3b, structure de produit scalaire et base orthonormée en 10ab, isométrie explicite en 10c, lemme sur le noyau d'une forme alternée en 13a, et surtout la double implication de la connexité par arcs en 15 (TVI pour p=d, chemins via renversement d'orientation et 3d pour p≤d-1). Les vérifications faciles (5a, 8a) ne sont pas bâclées ; les cas dégénérés sont systématiquement traités. Les préliminaires sont factorisés et cités à l'emploi, la 'Remarque S' de symétrie est utilisée à bon escient et de façon légitime. Aucun bluff, aucune hypothèse escamotée. Rédaction structurée, concise et soignée. Il s'agit d'une copie de tête de classement.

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

- **Exactitude** (10/10) — Toutes les questions, des plus simples aux pivots difficiles (10a, 10c, 13a, 15), sont traitées sans erreur mathématique. Calculs porteurs vérifiés (dérivée en 3b, signature en 5a et 10c, blocs en 8b) : tous exacts.
- **Rigueur & justification** (10/10) — Hypothèses systématiquement vérifiées (compacité avant atteinte du sup en 1a/14b, inversibilité des matrices de passage, positivité avant racine en 8b). Cas dégénérés (lié/libre, θ_k=0, p=1) traités. La 'Remarque S' de symétrie est légitime et bien exploitée.
- **Honnêteté intellectuelle** (10/10) — Aucun bluff. Les indications de l'énoncé sont suivies fidèlement (récurrence 1b, dérivée 3b, usage de 3d en 15). Les préliminaires (P1)-(P3) sont posés et réutilisés explicitement. Aucun trou maquillé.
- **Complétude & profondeur** (10/10) — Intégralité du sujet traitée à fond, y compris les questions terminales réputées difficiles (15) et la construction d'isométrie (10c). Aucun grappillage : la copie est complète.
- **Maîtrise du cours & périmètre** (10/10) — Outils MP parfaitement maîtrisés (compacité en evn de dim finie, continuité d'applications polynomiales, théorème des bornes/TVI, déterminants de Gram, signature). Notations de l'énoncé respectées. Reste dans le programme.
- **Rédaction, structure & concision** (10/10) — Rédaction exemplaire : préliminaires factorisés, résultats encadrés, remarques structurantes, quantificateurs explicites, concision sans perte de précision. Mise en valeur claire de l'enchaînement des questions.

## Crédit par question

*Répartition : plein 33 — aucun bluff signalé*

| Question | Crédit | Motif |
|---|---|---|
| 1(a) | plein | Compacité de S=S_V×S_{V'} (fermé borné en dim finie) et continuité de Φ par Cauchy-Schwarz : sup atteint, parfaitement justifié. |
| 1(b) | plein | Récurrence rigoureuse : V_k=V∩F^⊥ de dim p-(k-1)≥1, ensemble admissible identifié à S_{V_k}×S_{V_k'} compact, orthonormalité héritée. |
| 2 | plein | Récurrence soignée, (a,a) admissible donne ⟨u_k,u_k'⟩≥1≤1 puis u_k=u_k'∈V∩V' via (P3). |
| 3(a) | plein | u orthonormée de cardinal p=dim V : base orthonormée. Correct. |
| 3(b) | plein | Argument de dérivée correctement mené : φ'(0)=⟨u_l,u_k'⟩=0, calcul vérifié exact. |
| 3(c) | plein | Orthogonalité de u_{k+1} aux générateurs établie via (b) au rang j. Correct. |
| 3(d) | plein | Vérification des quatre produits scalaires entre générateurs de W_j et W_k ; conclusion W_j⊥W_k. |
| 4(a) | plein | Positivité de ⟨u_k,u_k'⟩ via (u_k,-u_k') admissible, ≤1 par (P3), monotonie par emboîtement des ensembles admissibles. |
| 4(b) | plein | Gram(u,u') diagonale (3d), det=∏cosθ_k. Correct. |
| 4(c) | plein | ≤1 et cas d'égalité V=V' traité dans les deux sens (et réciproque via Q2). |
| 5(a) | plein | Multilinéarité et caractère alterné établis par réindexation propre avec ε(ρσ)=ε(ρ)ε(σ). |
| 5(b) | plein | Composition de f linéaire et application partielle de [·] ; caractère alterné transmis. |
| 6(a) | plein | f_e linéaire, colonnes de Gram(e,u) = f_e(u_j), application de (5b). |
| 6(b) | plein | Gram(u,e)=^tGram(e,u), invariance du déterminant par transposition. |
| 6(c) | plein | A_p sous-espace vérifié, linéarité partielle et caractère alterné de Ω_p via (b). Complet. |
| 7(a) | plein | Gram(e',u)=M·Gram(e,u), donc Ω_p(e')=det(M)Ω_p(e). Correct. |
| 7(b) | plein | Cas lié (combinaison nulle des lignes) et cas libre (Gram(e,e)=^tP P, det>0). Équivalence établie. |
| 7(c) | plein | Découle de (7b) : det(P)^2≥0 ou nul. Correct. |
| 8(a) | plein | Gram(b,b)=I_p, vol=1. |
| 8(b) | plein | Matrice triangulaire de det 1, décomposition par blocs après projection orthogonale, identité de volume. |
| 8(c) | plein | Inégalité de Hadamard par récurrence, cas d'égalité (orthogonalité 2 à 2) traité rigoureusement via Pythagore. |
| 9(a) | plein | vol_p(e)=|det P^e_b| via Gram(e,e)=^tP P. Correct. |
| 9(b) | plein | Réduction au cadre de la Partie I, Gram(e,e')=M Gram(u,u') ^tN, ∏cosθ_k≤1. Cas lié traité à part. Complet. |
| 10(a) | plein | Trois lemmes (annulation sur familles répétées, Ω_p(e_α)(e_β)=δ, nullité si annule sur tous e_β) puis conclusion par unicité. Très rigoureux. |
| 10(b) | plein | Produit scalaire établi, famille génératrice/libre/orthonormée, dim=C(d,p). Complet. |
| 10(c) | plein | Construction explicite de φ, vérification A_{d-1}, calcul de φ(e_k)=(-1)^{d-k}Ω_{d-1}(e_{k̂}), isométrie. Excellent. |
| 11 | plein | Cauchy-Binet par (10a) et (6b). Correct et concis. |
| 12 | plein | Argument que les preuves de 10a/11 n'utilisent que l'orthonormalité, B=0 sur générateurs. Rigoureux. |
| 13(a) | plein | Sens direct par (7a) ; réciproque par lemme N(Ω_p(e))=Vect(e)^⊥ soigneusement démontré. |
| 13(b) | plein | Existence via b.o.n. de Gram-Schmidt dans C, unicité en évaluant en b. Complet. |
| 14(a) | plein | Norme 1 par (11), injectivité via (13a) et analyse des orientations. Correct. |
| 14(b) | plein | K compact, Ω_p continue (coordonnées polynomiales via 11), image compacte. Identification Ψ(Gr)=Ω_p(K). |
| 15 | plein | Cas p=d : deux points antipodaux, non connexe par TVI. Cas p≤d-1 : renversement d'orientation via n∈V^⊥ et chemin entre sous-espaces via 3d/4a. Démonstration complète des deux sens. |

## Erreurs critiques

- *Aucune erreur critique signalée par le juge.*

---

*Avertissements : (1) le juge est lui-même un modèle, possiblement apparenté à l'auteur de la copie — notes à lire en relatif entre configurations plutôt qu'en absolu ; (2) barème et doctrine : `docs/BAREME.md` (X / X-ENS uniquement).*
