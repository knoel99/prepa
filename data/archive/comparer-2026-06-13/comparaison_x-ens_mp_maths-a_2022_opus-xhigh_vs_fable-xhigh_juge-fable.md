# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-fable-5 (effort high) — 2026-06-11T02:02:00*  
*Corrigé A = **opus-xhigh**, Corrigé B = **fable-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-xhigh**  
- Score opus-xhigh : **55** / Score fable-xhigh : **59**

> Les deux corrigés sont d'excellente facture : aucune erreur mathématique critique n'a été détectée dans l'un ou l'autre, toutes les questions sont traitées, et les citations du rapport du jury sont traçables et exactes. Le Corrigé B l'emporte sur des marges fines mais systématiques : traitement plus explicite des cas dégénérés (9b avec les deux cas, 13b avec la construction d'une b.o.n. dans la classe C), argument de 7a plus robuste (identité matricielle valable sans inversibilité, sans référence en avant), preuve de 10a calquée sur la méthode décrite par le rapport, identité (⋆) de 9b réinvestie en 13a qui matérialise l'architecture cumulative du sujet, fidélité statistique complète (2272 copies, moyenne internationale) et commentaires pédagogiques un cran plus exploitables. Le Corrigé A reste un corrigé de référence publiable, avec quelques justifications légèrement elliptiques (8b, 9b, 13b) qui le placent juste derrière.

## Notes par dimension

| Dimension | opus-xhigh | fable-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 10 | fable-xhigh |
| Fidélité au rapport du jury | 9 | 10 | fable-xhigh |
| Respect du périmètre programme (MPSI+MP) | 10 | 10 | égalité |
| Complétude | 9 | 10 | fable-xhigh |
| Concision et clarté pédagogique | 9 | 9 | égalité |
| Qualité des commentaires du correcteur | 9 | 10 | fable-xhigh |

### Justifications par dimension

- **Exactitude mathématique** (fable-xhigh) — Aucune erreur mathématique détectée dans les deux corrigés : les preuves des questions sensibles (2, 3b, 5a, 7a, 8b, 9b, 10a, 13a, 14b, 15) sont toutes correctes, les théorèmes (bornes atteintes, Cauchy-Schwarz et son cas d'égalité, Pythagore, det(tA)=det(A), Bolzano-Weierstrass) sont nommés avec hypothèses vérifiées. B est marginalement plus rigoureux aux points délicats : en 9b il traite explicitement les deux cas dégénérés (e liée ET e' liée, via 6b) là où A se contente d'un « disons » implicite ; en 7a il donne l'identité matricielle Gram(e',u)=M·Gram(e,u) valable sans inversibilité, là où A s'appuie sur 6c et fait une référence en avant au lemme d'annulation « rappelé en 7b » ; en 13b il construit explicitement une base orthonormée dans la classe C. En 8b, A laisse le terme Ω_p(ẽ)(w,e₂,…)=0 sous une accolade peu justifiée, tandis que B passe proprement par une double application de 6b.
- **Fidélité au rapport du jury** (fable-xhigh) — Toutes les citations du jury vérifiées par sondage sont traçables dans les deux corrigés (1a borne atteinte, 3b annulation de dérivée en un extremum, 4a vecteurs de norme 1, 5a action d'une permutation, 7a matrice non inversible, 8b décomposition du projeté, 10b colonne nulle de Gram(eα,eβ), 13b vol_p(e)=1, 14b critère séquentiel, 15 cas p=d plus accessible). Aucune remarque inventée. B est légèrement plus complet sur les statistiques : il cite les 2272 copies et la moyenne des candidats internationaux (6,59/20, écart type 3,70), que A omet ; A ne donne que la moyenne française et le nombre de 20/20.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Aucun outil hors-programme dans les deux corrigés : compacité (Bolzano-Weierstrass, produit fini de compacts), connexité par arcs, Gram-Schmidt, continuité des applications multilinéaires en dimension finie, tout est au programme MP/MPSI. A utilise en 7b le caractère défini positif de Gram via les valeurs propres (théorème spectral MP, licite) ; B suit la voie du rapport par changement de base. B référence un peu plus systématiquement « cours MPSI/MP » au point d'emploi, mais les deux sont irréprochables.
- **Complétude** (fable-xhigh) — Les 15 questions (et toutes leurs sous-questions) sont traitées dans les deux corrigés, avec profondeur calibrée sur les questions signalées peu réussies par le jury (3b, 9b, 10a, partie IV). B ajoute une plus-value structurelle : l'identité (⋆) |Ω_p(e)(e')|=vol·vol·det(Gram(u,u')) établie en 9b est explicitement réinvestie en 13a, ce qui éclaire l'architecture cumulative du sujet soulignée par le rapport ; B traite aussi plus complètement les cas dégénérés (9b, 13b) et justifie l'existence d'une b.o.n. dans la classe d'orientation. A est complet mais légèrement plus elliptique sur ces points.
- **Concision et clarté pédagogique** (égalité) — Les deux corrigés adoptent une rédaction « de copie » avec stratégie/rédaction/commentaire par question, résultats encadrés ou conclus par □, figures suggérées aux bons endroits (3b, 8b, 15). A est légèrement plus compact (10a via un lemme de détermination élégant), B légèrement plus détaillé mais sans délayage (chaque ligne porte un argument, références 6.b/7.a au point exact d'emploi en 7c, 9a, 9b). Qualités équivalentes.
- **Qualité des commentaires du correcteur** (fable-xhigh) — Les deux corrigés livrent des mises en garde fidèles et utiles (pièges p vs d, E≠ℝⁿ, définition imposée d'« alternée »). B va un peu plus loin dans l'exploitation pédagogique du rapport : en 4a il explique pourquoi l'argument a↦−a exige des vecteurs de norme 1 (l'erreur classique signalée), en 5a il précise que la double réindexation doit être écrite « pas seulement évoquée », en 15 il éclaire la dichotomie (p≤d−1 ne sert qu'au retournement d'orientation) et conseille au candidat pressé de rédiger au moins le cas p=d. A est très bon mais un cran moins didactique.

## Erreurs critiques repérées

- *Aucune erreur critique signalée par le juge.*

## Questions discriminantes

- **Q2** → égalité : Les deux suivent exactement la trame du rapport (récurrence, minoration du sup par 1 via un couple (w,w) avec w∈V∩V' orthogonal aux u_l, majoration par Cauchy-Schwarz, cas d'égalité). L'argument dimensionnel de B (noyau + théorème du rang) et celui de A (codimension) sont équivalents et corrects.
- **Q3b** → égalité : Les deux vérifient l'admissibilité de u_k(t), calculent correctement φ'(0)=⟨u_l,u'_k⟩ (les deux dérivées sont exactes) et concluent par l'annulation de la dérivée en un maximum intérieur — précisément ce que le rapport attendait.
- **Q7a** → fable-xhigh : B donne l'identité Gram(e',u)=M·Gram(e,u) puis la multiplicativité du déterminant : argument universel, valable sans inversibilité de M, contournant exactement le piège signalé par le jury. A est correct via la multilinéarité alternée (6c), mais fait une référence en avant à un lemme prouvé seulement en 7b.
- **Q9b** → fable-xhigh : B traite explicitement les deux cas dégénérés (e liée via 7b, e' liée via 6b puis 7b) là où A glisse un « disons » de symétrie implicite ; B établit en outre l'identité (⋆) qu'il réutilise en 13a, conformément à la lecture cumulative du sujet valorisée par le rapport.
- **Q10a** → fable-xhigh : B suit littéralement la voie du rapport (« à partir de la formule définissant ω(u), justification combinatoire précise ») : développement dans la base, lemme d'annulation, factorisation unique (α,σ), identification de la somme intérieure avec det(Gram(e_α,u)). A passe par un lemme de détermination, correct mais moins direct.
- **Q13a** → égalité : Deux preuves correctes et différentes du sens délicat : A construit un u₁∈V⊥∖V'⊥ et exhibe une famille test (preuve géométrique autonome et juste) ; B exploite le cas d'égalité via (⋆) et 4c (preuve conforme à l'esprit « résultats des différentes parties » du rapport). Aucune n'est fautive.
- **Q13b** → fable-xhigh : B justifie soigneusement l'existence d'une base orthonormée dans la classe C (retournement d'un vecteur, classes distinctes) avant de poser Ψ=Ω_p(b), exactement le schéma du rapport ; A définit Ψ par quotient Ω_p(e)/vol_p(e), correct, mais s'appuie sur une formule vol_p(e')=|det M|vol_p(e) justifiée seulement par un « comme en 9a ».
- **Q14b** → égalité : Les deux preuves de compacité sont complètes : continuité de Ω_p justifiée par coordonnées polynomiales dans la base de 10b, extraction dans le compact S^p, limite orthonormée, appartenance de la limite à l'image. A passe par fermé+borné, B par Bolzano-Weierstrass directe — les deux voies sont validées par le rapport.
- **Q15** → égalité : Constructions identiques et correctes : cas p=d par TVI sur ⟨γ(t),ω₀⟩, puis pour p≤d−1 retournement d'orientation via n∈V⊥ (où sert l'hypothèse) et rotations simultanées dans les plans W_k deux à deux orthogonaux de 3d, avec gestion correcte des classes d'orientation par concaténation.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
