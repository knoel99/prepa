# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-fable-5 (effort high) — 2026-06-11T01:59:44*  
*Corrigé A = **opus-medium**, Corrigé B = **fable-medium** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-medium**  
- Score opus-medium : **51** / Score fable-medium : **53**

> Les deux corrigés sont d'excellente facture, mathématiquement justes, complets et fidèles au rapport du jury, sans remarque inventée ni outil hors programme. Ils suivent des architectures de preuve très proches et souvent identiques. La différence se joue sur la rigueur aux points exacts où le jury sanctionne : B démontre le lemme « alternée ⟹ nulle sur famille à répétition » que A invoque sans preuve (mise en garde explicite du rapport sur les caractérisations non justifiées), B justifie la stricte positivité des facteurs dans le cas d'égalité de 8c (exigence explicite du rapport), B fournit en 10a la justification combinatoire « précise » demandée et en 13a un lemme autonome entièrement vérifié. A conserve l'avantage de la concision et d'une rédaction légèrement plus ramassée, mais l'exactitude étant le critère prioritaire et B étant irréprochable là où A laisse des lacunes de justification, le Corrigé B l'emporte d'une courte tête.

## Notes par dimension

| Dimension | opus-medium | fable-medium | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 8 | 9 | fable-medium |
| Fidélité au rapport du jury | 9 | 9 | égalité |
| Respect du périmètre programme (MPSI+MP) | 9 | 9 | égalité |
| Complétude | 8 | 9 | fable-medium |
| Concision et clarté pédagogique | 9 | 8 | opus-medium |
| Qualité des commentaires du correcteur | 8 | 9 | fable-medium |

### Justifications par dimension

- **Exactitude mathématique** (fable-medium) — Aucune erreur mathématique fausse dans les deux corrigés, qui suivent tous deux les schémas validés par le rapport. Mais A présente des lacunes de justification sur des points précisément signalés par le jury : en 7a/7b il invoque sans preuve qu'une application alternée s'annule sur une famille à répétition ou liée (le jury exige de justifier toute caractérisation autre que la définition de l'énoncé), en 8c le cas d'égalité est traité sans l'argument de stricte positivité des facteurs, et en 7b « définie positive ⇒ det>0 » est asséné sans citer le théorème spectral. B démontre explicitement le lemme d'annulation (7a), justifie la positivité stricte des facteurs en 8c, donne en 10a la justification combinatoire complète (unicité de l'écriture (α,σ)) et fournit en 13a un lemme autonome de reconstruction de V⊥, entièrement vérifié.
- **Fidélité au rapport du jury** (égalité) — Les deux corrigés citent fidèlement les statistiques (8,06/20, écart-type 3,70, ~100 copies >14, 12 copies à 20 ; B ajoute correctement 2272 copies et 6,59/20 pour les internationaux) et les commentaires question par question (1a borne atteinte, 3b dérivée/extremum, 7a matrice non inversible, 8b décomposition du projeté, 10b colonne nulle et cardinal de I_p, 14b extraction et fermé-borné, 15 cas p=d le plus accessible). Sondage : aucune remarque inventée détectée dans l'un ou l'autre.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Les deux corrigés restent dans le programme : compacité/Bolzano-Weierstrass, continuité des applications multilinéaires en dimension finie, Gram-Schmidt, connexité par arcs, tous au programme MP. A utilise implicitement le théorème spectral (det d'une matrice définie positive) sans le nommer — au programme mais non cité ; B contourne ce point via Gram-Schmidt et 7a. Aucun outil hors programme employé.
- **Complétude** (fable-medium) — Les deux corrigés traitent les 15 questions avec stratégie, rédaction et commentaire. B calibre mieux la profondeur sur les questions peu réussies signalées par le jury : lemme préliminaire en 7a, cas d'égalité détaillé en 8c, combinatoire complète en 10a, lemme de reconstruction de V⊥ en 13a, justification explicite que C contient une ONB en 13b. A est complet mais survole quelques justifications précisément aux endroits où le rapport sanctionne.
- **Concision et clarté pédagogique** (opus-medium) — A est plus ramassé, en style « copie » efficace, résultats encadrés, sans délayage. B est plus long ; ses développements supplémentaires sont presque toujours utiles (ils ciblent les exigences du jury) mais quelques passages (13a, 15) sont denses. Légère avance de A sur ce seul critère.
- **Qualité des commentaires du correcteur** (fable-medium) — Les deux relaient fidèlement les mises en garde du rapport. B ajoute des avertissements ciblés et exacts allant au-delà de la simple citation : en 3d, signaler que la quatrième orthogonalité ⟨u_j,u'_k⟩ n'est pas 3b telle quelle ; en 10b, préciser que le cardinal est C(d,p) et non C(d,p)·p! ; en 13b, pointer l'oubli classique (Gram-Schmidt préserve l'orientation) ; en 14b, l'oubli de la continuité de Ω_p. Les commentaires de A sont corrects mais plus proches de la paraphrase du rapport.

## Erreurs critiques repérées

- **opus-medium**, Q7a / 7b — Lacune de justification (pas d'énoncé faux) : A affirme « par alternance, Ω_p(e_{j1},…,e_{jp})=0 dès que deux indices coïncident » et « toute application multilinéaire alternée s'annule sur une famille liée (cours) » sans démontrer cette propriété à partir de la définition de l'énoncé (f(u·σ)=ε(σ)f(u)). C'est exactement le point où le rapport sanctionne : « certaines copies ont utilisé d'autres caractérisations sans prendre la peine de justifier leur équivalence ». B prouve le lemme en deux lignes (transposition τ, f(u)=−f(u)).
- **opus-medium**, Q8c — Le passage « l'égalité globale équivaut à ‖pr(e1)‖=‖e1‖ ET vol_{p−1}(e_2^p)=∏‖e_i‖ » n'est valide que parce que tous les facteurs sont strictement positifs (famille libre), ce que A ne justifie pas. Or le rapport exige de « préciser soigneusement les cas d'égalité ». B fournit l'argument de stricte positivité.
- **opus-medium**, Q8b — Imprécision terminologique : A parle des « coordonnées de w dans la base (e_j)_{j≥2} » alors que la question ne suppose pas e libre — la famille (e_2,…,e_p) peut être liée et l'écriture w=Σc_je_j n'est alors pas une décomposition en base (seule l'existence des c_j est requise, et la preuve reste valide). Sloppiness sans conséquence mathématique.
- **opus-medium**, Q7b — « G est définie positive et det G>0 » : la positivité du déterminant d'une matrice symétrique définie positive repose sur le théorème spectral (valeurs propres >0), au programme MP mais non cité au point d'emploi. B évite la difficulté en passant par Gram-Schmidt et la question 7a (det(M)²).

## Questions discriminantes

- **Q3b (annulation de la dérivée en un extremum)** → égalité : Les deux corrigés vérifient soigneusement l'admissibilité de u_k(t) (point clé du rapport : ne pas dériver sans réfléchir à l'usage), calculent φ'(0)=⟨u_l,u'_k⟩ et concluent par maximalité. Traitements équivalents et conformes.
- **Q8b (vol_p(e)=‖pr(e1)‖·vol_{p−1})** → fable-medium : B suit exactement la méthode du rapport (décomposition e1=pr(e1)+w, linéarité en première colonne, nullité de Ω_p sur les familles liées via 7b et 6b), valable sans hypothèse de liberté. A passe par une congruence MGᵗM correcte mais avec une formulation « base » abusive si la sous-famille est liée.
- **Q8c (inégalité d'Hadamard et cas d'égalité)** → fable-medium : Le rapport exige de préciser soigneusement les cas d'égalité ; B justifie la stricte positivité de chaque facteur, sans quoi « égalité du produit ⟹ égalité de chaque facteur » est faux. A omet cet argument.
- **Q9b (|Ω_p(e)(e')|≤vol·vol)** → égalité : Les deux suivent la trame du rapport : cas lié par 7b, bases orthonormées b,b', réduction aux familles principales de la Partie I via des matrices orthogonales, majoration par 4b–4c. Rédactions toutes deux complètes.
- **Q10a (décomposition de ω sur les Ω_p(e_α))** → fable-medium : Le rapport demande « une justification combinatoire précise ». B développe ω(u) dans la base, élimine les uplets à répétition (lemme prouvé), paramètre les uplets injectifs par l'unique couple (α,σ) et identifie le développement de det(Gram(e_α,u)). A passe par une fonction auxiliaire ω̃ avec un argument de réordonnancement plus elliptique, correct mais moins détaillé.
- **Q13a (colinéarité ⟺ même sous-espace)** → fable-medium : Les deux preuves de l'implication délicate sont valides. Celle de A s'appuie sur l'invariance de |det Gram(b,b')| par changement d'ONB (justifiée en 9b) et le cas d'égalité 4c. Celle de B est autonome : lemme de reconstruction V⊥={x : Ω_p(e)(x,·)=0}, entièrement vérifié dans les deux sens, y compris p=1 — plus robuste et plus instructive sur une question que le jury qualifie de « bien plus délicate ».
- **Q14b (compacité de l'image)** → égalité : Les deux combinent borné (sphère unité, 14a), critère séquentiel avec extractions par compacité de la sphère de E, continuité de Ω_p (multilinéaire en dimension finie) et identification de la limite via 13b. B note plus exactement « p extractions successives » là où A parle d'extraction diagonale (terme du rapport), différence négligeable.
- **Q15 (connexité par arcs ⟺ p≤d−1)** → égalité : Constructions identiques : rotation simultanée des paires (u_k,u'_k) dans les plans W_k orthogonaux (3d, conformément à l'indication), retournement d'orientation via un vecteur de V⊥ (rôle de p≤d−1 mis en évidence par les deux), non-connexité pour p=d (A par ouverts disjoints, B par TVI sur ⟨γ(t),ω₀⟩ — les deux corrects). B explicite en plus la symétrie Ψ(V,−C)=−Ψ(V,C) qui fluidifie la conclusion.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
