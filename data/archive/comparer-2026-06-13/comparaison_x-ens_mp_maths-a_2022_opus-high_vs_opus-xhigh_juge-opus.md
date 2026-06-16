# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T01:57:03*  
*Corrigé A = **opus-high**, Corrigé B = **opus-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : opus-xhigh**  
- Score opus-high : **88** / Score opus-xhigh : **91**

> Les deux corrigés sont d'une qualité remarquable, quasi parallèles, mathématiquement irréprochables sur les 15 questions et parfaitement fidèles au rapport du jury (statistiques et mises en garde exactes, aucune invention). Sur le critère prioritaire (exactitude), c'est une égalité : aucune erreur critique d'aucun côté. Le départage se joue sur des nuances de robustesse et de clarté : B propose des démonstrations plus auto-contenues et élémentaires aux points névralgiques (7b/7c via Gram définie positive, surtout la réciproque de 13a construite par un contre-exemple direct plutôt que par chaînage des cas d'égalité), et une rédaction légèrement plus focalisée. A garde de menus avantages (continuité multilinéaire de cours en 14b, guidage stratégique plus développé) mais ajoute un délayage 'stratégique' redondant. L'écart est faible : B l'emporte de justesse comme corrigé de référence à publier.

## Notes par dimension

| Dimension | opus-high | opus-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 10 | 10 | égalité |
| Respect du périmètre programme (MPSI+MP) | 9 | 9 | égalité |
| Complétude | 10 | 10 | égalité |
| Concision et clarté pédagogique | 8 | 9 | opus-xhigh |
| Qualité des commentaires du correcteur | 9 | 9 | égalité |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement irréprochables sur l'ensemble des 15 questions, y compris les plus techniques (3b, 8b, 9b, 13a, 14b, 15). Aucune erreur de démonstration, hypothèses vérifiées (compacité ET continuité en 1a, vecteurs de norme 1 en 4a, M non inversible évité en 7a, cas dégénérés/lié traités en 7b-9b). Quelques nuances : B donne des arguments plus auto-contenus (7b via Gram définie positive, 7c qui réutilise 7b, et surtout 13a réciproque construite directement par un vecteur de V^⊥\V'^⊥, sans chaîner les cas d'égalité). A passe par 9b puis 4c en 13a — correct mais plus indirect — et utilise élégamment la continuité des applications multilinéaires en 14b (justification de cours MP). Égalité sur le fond : aucun n'a d'erreur prioritaire.
- **Fidélité au rapport du jury** (égalité) — Statistiques exactes dans les deux (2272 copies, 8,06/20, écart-type 3,70, ~100 copies >14, 12 copies à 20/20). Les mises en garde sont fidèlement traçables : confusion p/d, remplacement de E par R^n, caractérisation de 'alterné' à justifier, oubli de la norme 1 en 4a, dérivée 'sans réfléchir à son usage' en 3b, M non inversible en 7a, cardinal de I_p en 10b. Aucune citation inventée d'un côté comme de l'autre.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Outils strictement au programme MP : compacité fermé-borné en dimension finie, théorème des bornes atteintes, Cauchy-Schwarz, théorème spectral, continuité des applications multilinéaires, formes alternées/déterminant. A invoque explicitement 'cours MP' pour la continuité multilinéaire (14b) ; B la prouve par coordonnées polynomiales — les deux sont licites. Aucun outil hors-programme employé sans justification.
- **Complétude** (égalité) — Les deux traitent l'intégralité des questions et sous-questions, avec une profondeur calibrée : soin maximal sur les questions signalées peu réussies (2, 3b, 8b, 9b, 10a, 13a, 14b, 15) et concision sur les faciles (5a, 6b, 8a). Aucune impasse de part et d'autre.
- **Concision et clarté pédagogique** (opus-xhigh) — Les deux ont une rédaction soignée, résultats encadrés/mis en évidence, renvois explicites aux questions antérieures (exigence forte du rapport). A ajoute une 'Carte stratégique' ET un 'Bilan stratégique' final, utiles mais redondants pour un corrigé de référence. B reste un peu plus focalisé sur l'argument, sans perdre la dimension stratégique. Avantage marginal à B.
- **Qualité des commentaires du correcteur** (égalité) — Commentaires utiles, précis et fidèles dans les deux : ils pointent l'erreur-type exacte signalée par le jury pour chaque question (ex. 1a borne non atteinte, 3b dérivée mal exploitée, 4a oubli norme 1, 7a inversibilité, 13a une implication facile/l'autre délicate). Rien d'inventé. Égalité.

## Erreurs critiques repérées

- *Aucune erreur critique signalée par le juge.*

## Questions discriminantes

- **Q13a (réciproque : colinéarité ⟹ Vect(e)=Vect(e'))** → opus-xhigh : B construit directement un vecteur u_1∈V^⊥\V'^⊥ donnant Ω_p(e)(u)=0 mais Ω_p(e')(u)≠0, contradiction nette et auto-contenue. A passe par l'égalité de Cauchy-Schwarz dans A_p, l'égalité dans 9b puis 4c : correct mais plus indirect et dépendant d'un ré-examen inline de la preuve de 9b.
- **Q7b et 7c** → opus-xhigh : B prouve Ω_p(e)≠0 et Ω_p(e)(e)≥0 directement via le caractère défini/semi-défini positif de Gram, puis réutilise ce résultat en 7c. A introduit une base orthonormée et le théorème spectral : valable mais légèrement moins économique et moins enchaîné.
- **Q14b (compacité)** → opus-high : A justifie la continuité de Ω_p en invoquant directement la continuité des applications multilinéaires en dimension finie (résultat de cours MP), argument plus court et parfaitement légitime. B passe par les coordonnées polynomiales — correct mais un peu plus lourd. Pour le reste (extraction diagonale, compacité de la sphère de E), les deux sont identiques et corrects.
- **Q15 (connexité par arcs ⟺ p≤d-1)** → égalité : Les deux traitent correctement les deux sens : non-connexité pour p=d via {±ω_0} et TVI ; connexité pour p≤d-1 via basculement d'orientation (dimension supplémentaire d-p≥1) et rotations dans les plans W_k orthogonaux (3d) avec ⟨u_k,u_k'⟩≥0. A utilise un raccourci (connexité de SO(V)), B construit explicitement le vecteur w_k de rotation et souligne le rôle de la positivité ; les deux approches sont valides et complètes.
- **Q2 (u_k=u_k' sur V∩V')** → égalité : Trame identique et correcte dans les deux : récurrence, exhibition du couple admissible (w,w) prouvant que le sup vaut 1, puis cas d'égalité de Cauchy-Schwarz. B rappelle explicitement la déduction ||a-a'||²=0, A est tout aussi rigoureux.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
