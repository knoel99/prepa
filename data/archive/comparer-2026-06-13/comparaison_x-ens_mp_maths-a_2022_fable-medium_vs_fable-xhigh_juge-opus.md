# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T01:57:42*  
*Corrigé A = **fable-medium**, Corrigé B = **fable-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-xhigh**  
- Score fable-medium : **53** / Score fable-xhigh : **54**

> Deux corrigés de très haute qualité, quasi jumeaux par le contenu, tous deux mathématiquement irréprochables (aucune erreur détectée), parfaitement fidèles au rapport du jury (statistiques exactes, aucune remarque inventée) et strictement dans le périmètre MPSI+MP. Sur le critère prioritaire d'exactitude, c'est l'égalité. Le départage se joue sur la concision et l'intégration : le Corrigé B adopte des voies plus élégantes et mieux ancrées dans la progression du sujet (identité matricielle directe en 7a qui évite le piège du jury, réutilisation de l'identité (⋆) en 13a, traitement plus ramassé de 8b), dans l'esprit « copie de concours » que le rapport valorise. Le Corrigé A, légèrement plus verbeux par endroits (lemme de reconstruction en 13a, développements bilinéaires explicites), demeure néanmoins exemplaire. Victoire serrée de B, essentiellement sur la qualité rédactionnelle, sans aucune supériorité de fond décisive.

## Notes par dimension

| Dimension | fable-medium | fable-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 9 | 9 | égalité |
| Respect du périmètre programme | 9 | 9 | égalité |
| Complétude | 9 | 9 | égalité |
| Concision et clarté pédagogique | 8 | 9 | fable-xhigh |
| Qualité des commentaires du correcteur | 9 | 9 | égalité |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement irréprochables sur l'ensemble des 15 questions. J'ai vérifié les points techniques sensibles : la dérivée en 3b (A donne φ'(t) non simplifié, B la forme simplifiée (⟨u_l,u'_k⟩−t⟨u_k,u'_k⟩)/(1+t²)^{3/2}, les deux donnant φ'(0)=⟨u_l,u'_k⟩) ; la question 7a (A par le caractère alterné avec lemme d'annulation, B par l'identité matricielle Gram(e',u)=M·Gram(e,u), toutes deux valides et contournant le piège de l'inversibilité de M signalé par le jury) ; 8b (élimination des termes en w correcte dans les deux) ; 9b (majoration det Gram(u,u')=∏cosθ_k∈[0,1]) ; 13a sens réciproque (A reconstruit V⊥=N(e), B exploite l'identité (⋆) et le cas d'égalité de 4c) ; 15 (constructions de w_k orthonormés et rotations correctes). Aucune erreur détectée de part et d'autre. Critère prioritaire : égalité parfaite.
- **Fidélité au rapport du jury** (égalité) — Statistiques identiques et exactes dans les deux (2272 copies, 8,06/20, écart-type 3,70, 6,59 internationaux, ~100 copies >14, 12 copies à 20/20). Les commentaires par question sont traçables dans le rapport : 1a (borne sup atteinte), 3b (dérivée sans réflexion sur son usage), 4a (oubli de la norme 1), 7a (M non inversible), 10b (colonne nulle, cardinal mal calculé), 13a (implication délicate), 14b (critère séquentiel), 15 (p=d partie accessible). Aucune remarque de jury inventée dans l'un ou l'autre. Quelques ajouts pédagogiques (A en 14b « oubli classique », B sur l'extraction diagonale) ne sont pas faussement attribués au jury.
- **Respect du périmètre programme** (égalité) — Les deux restent strictement dans MPSI+MP : compacité/Bolzano-Weierstrass, continuité des applications multilinéaires en dimension finie, Gram-Schmidt, propriétés du déterminant, théorème des bornes atteintes et des valeurs intermédiaires. Les deux signalent « résultat du programme » au point d'emploi (continuité de Ω_p notamment). Aucun outil hors-programme employé.
- **Complétude** (égalité) — Les deux traitent l'intégralité des 15 questions et sous-questions, avec une profondeur calibrée sur la difficulté (parties IV, questions 13a/14b/15 développées avec soin). Figures pédagogiques présentes des deux côtés. Cas dégénérés (familles liées, θ_k=0, p=d vs p≤d−1) systématiquement traités.
- **Concision et clarté pédagogique** (fable-xhigh) — B a un léger avantage dans l'esprit « copie de concours » : la question 7a par l'identité Gram(e',u)=M·Gram(e,u) est plus directe et élégante que le lemme d'alternance de A ; en 8b la chaîne d'égalités via l'égalité de formes est plus ramassée ; surtout, B investit une identité (⋆) en 9b qui rend la preuve de 13a nettement plus économique et intégrée, alors que A reconstruit un lemme V⊥=N(e) correct mais plus long. A reste très clair mais ponctuellement plus verbeux.
- **Qualité des commentaires du correcteur** (égalité) — Commentaires utiles, ciblés et fidèles dans les deux : mise en garde sur la borne atteinte (1a), sur l'argument d'extremum (3b), sur la norme 1 (4a), sur la transposition du déterminant (6b), sur M non inversible (7a), sur le cardinal binom(d,p) (10b). Les deux mentionnent explicitement les questions antérieures utilisées, comme l'exige le rapport.

## Erreurs critiques repérées

- *Aucune erreur critique signalée par le juge.*

## Questions discriminantes

- **Q7a (effet d'un changement de famille sur Ω_p)** → fable-xhigh : B établit directement Gram(e',u)=M·Gram(e,u) puis applique la multiplicativité du déterminant : valable sans hypothèse d'inversibilité de M, ce qui désamorce intégralement le piège signalé par le jury (« arguments de matrice de passage délicats et possiblement faux »). A passe par un lemme d'alternance également correct mais plus long.
- **Q13a sens réciproque (colinéarité ⇒ même sous-espace)** → fable-xhigh : B réutilise l'identité (⋆) construite en 9b et le cas d'égalité de 4.c pour conclure en quelques lignes, illustrant la lecture cumulative du sujet valorisée par le jury. A démontre un lemme de reconstruction V⊥=N(e), parfaitement rigoureux mais plus coûteux. Les deux sont exacts ; B est plus élégant.
- **Q8b (vol_p = hauteur × base)** → fable-xhigh : Les deux décomposent e_1=pr(e_1)+w et obtiennent le déterminant diagonal par blocs. B utilise l'égalité de formes Ω_p(e)=Ω_p(e') puis une double application de 6b de façon plus concise ; A développe les quatre termes bilinéaires explicitement (également correct). Léger avantage de clarté à B.
- **Q15 (connexité par arcs ssi p≤d−1)** → égalité : Constructions identiques et toutes deux correctes : rotation simultanée des u_k vers u'_k dans les plans W_k orthogonaux (exploitant 3d), retournement d'orientation via un vecteur de V⊥ (utilisant p≤d−1), non-connexité pour p=d par le TVI. Rédactions équivalentes.
- **Q10a (décomposition de ω dans la base Ω_p(e_α))** → égalité : Les deux fournissent la justification combinatoire précise exigée par le jury : lemme d'annulation déduit de la définition d'alterné, unicité de la factorisation (α,σ) d'un uplet injectif, identification de la somme interne avec det Gram(e_α,u). Rigueur équivalente.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
