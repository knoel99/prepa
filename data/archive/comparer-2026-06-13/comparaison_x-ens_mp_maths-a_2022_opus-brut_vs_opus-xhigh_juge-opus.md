# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T15:52:32*  
*Corrigé A = **opus-brut**, Corrigé B = **opus-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : opus-xhigh**  
- Score opus-brut : **73** / Score opus-xhigh : **89**

> Les deux corrigés sont mathématiquement irréprochables : aucune erreur décelée dans l'un ou l'autre sur les 15 questions, y compris les plus discriminantes (2, 3b, 8b, 9b, 13a, 14, 15). L'exactitude — critère prioritaire — est donc une égalité. Le départage se fait sur les autres dimensions. Le Corrigé A excelle en concision (rédaction 'de copie', dense et exacte) mais n'engage aucune fidélité au rapport du jury et n'offre quasiment aucun commentaire de correcteur. Le Corrigé B fournit une fidélité au rapport exemplaire et entièrement traçable (statistiques exactes, mises en garde conformes question par question), une profondeur mieux calibrée sur les questions peu réussies (13a, 14b, 15), et des commentaires pédagogiques de grande valeur, au prix d'une longueur plus importante. Pour un corrigé de référence destiné à la publication auprès d'élèves, B remplit mieux la double promesse d'exactitude ET de fidélité au rapport, tout en restant rigoureux. B l'emporte nettement.

## Notes par dimension

| Dimension | opus-brut | opus-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 5 | 10 | opus-xhigh |
| Respect du périmètre programme MP | 9 | 9 | égalité |
| Complétude | 8 | 10 | opus-xhigh |
| Concision et clarté pédagogique | 9 | 7 | opus-brut |
| Qualité des commentaires du correcteur | 3 | 10 | opus-xhigh |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement corrects sur l'intégralité des 15 questions, y compris les plus techniques (3b, 9b, 13a, 15). Vérifications faites : en 9b les deux passent correctement par les bases orthonormées de la Partie I et la majoration |det Gram(u,u')|≤1 (4c) ; en 13a, A utilise un argument de radical (R(Ω_p(e))=V^⊥) et B une construction explicite d'un u dans V^⊥\V'^⊥, deux preuves valides ; en 15 les deux décrivent correctement le retournement d'orientation (rotation dans V^⊥, requiert p≤d-1) et la liaison via les plans W_k orthogonaux (3d) avec rotations simultanées. Aucune erreur décelée dans l'un ou l'autre. B est marginalement plus rigoureux (lemme préliminaire explicite en Partie III, cas d'égalité justifiés par positivité des facteurs en 8c, IVT explicite pour p=d en 15), mais A ne commet aucune faute, simplement il est plus elliptique (ex. 5a, 10a). Critère prioritaire : égalité car aucun n'a d'erreur.
- **Fidélité au rapport du jury** (opus-xhigh) — A ne fait aucune référence au rapport du jury : ni fabrication, ni valeur ajoutée. B cite abondamment et fidèlement le rapport : statistiques exactes (moyenne 8,06/20, écart-type 3,70, une centaine de copies >14/20 dont 12 à 20/20), mises en garde traçables question par question (1a 'borne sup non justifiée atteinte', 3b 'dérivée calculée sans réfléchir à son usage', 4a 'oublier la norme 1', 6b 'symétrie du produit scalaire insuffisante, utiliser det A=det tA', 8b décomposition du projeté, 10b cardinal de I_p mal calculé, etc.). Toutes les attributions vérifiées sont conformes au rapport fourni. B remplit pleinement cette promesse, A non.
- **Respect du périmètre programme MP** (égalité) — Les deux restent dans le programme MPSI+MP : compacité (Bolzano-Weierstrass), théorème des bornes atteintes, matrices de Gram, algèbre multilinéaire, équivalence des normes en dimension finie, connexité par arcs, TVI. Aucun outil hors-programme (ni théorie des revêtements, ni Plücker invoqués comme outils) n'est employé. Égalité.
- **Complétude** (opus-xhigh) — Les deux traitent les 15 questions. Mais le rapport signale 13a, 14, 15 comme 'très peu traitées' et difficiles : B y consacre le plus grand soin (preuve complète et structurée de 15 avec les deux sens, figures, mise en évidence du rôle exact du seuil p≤d-1 et de la positivité ⟨u_k,u'_k⟩≥0, argument séquentiel détaillé en 14b), calibrant la profondeur sur la difficulté constatée. A traite 14b et 15 correctement mais de façon plus condensée. B est mieux calibré sur les questions peu réussies.
- **Concision et clarté pédagogique** (opus-brut) — A adopte une rédaction 'de copie' : chaque phrase porte un argument, résultats encadrés, aucune redondance — idéal en temps limité. B est très clair et bien structuré mais long (sections 'Stratégie', 'Carte stratégique', figures, commentaires) ; pour le pur critère de concision, B comporte davantage de développement annexe. A l'emporte sur la concision stricte, B reste néanmoins parfaitement lisible.
- **Qualité des commentaires du correcteur** (opus-xhigh) — A ne propose quasiment aucun commentaire de correcteur (rédaction nue). B fournit, après chaque question, une mise en garde utile et fidèle au rapport (pièges récurrents, ingrédients attendus, points sanctionnés), ce qui constitue une réelle valeur ajoutée pédagogique pour des élèves. B domine nettement.

## Erreurs critiques repérées

- *Aucune erreur critique signalée par le juge.*

## Questions discriminantes

- **Q2 (récurrence, égalité Cauchy-Schwarz, max=1)** → égalité : Les deux mènent correctement la récurrence, exhibent le couple (w,w) admissible donnant le sup ≥1 et concluent par le cas d'égalité de Cauchy-Schwarz. B détaille un peu plus, mais l'argument est identique et juste des deux côtés.
- **Q3b (annulation de dérivée en un extremum)** → égalité : Calcul correct de φ'(0)=⟨u_l,u'_k⟩=0 dans les deux corrigés, avec justification que u_k(t) reste admissible. Aucune différence de fond.
- **Q9b (Cauchy-Schwarz pour Ω_p)** → égalité : A écrit Gram(e,e')=AᵀGram(u,u')B, B passe par Ω_p(e)(e')=det P det Q Ω_p(u)(u') ; les deux exploitent 4c et 9a et concluent correctement. Approches équivalentes, toutes deux exactes.
- **Q13a (réciproque colinéarité ⟹ même Vect)** → égalité : Deux preuves valides du sens délicat : A via le radical R(Ω_p(e))=V^⊥, B via la construction d'un vecteur de V^⊥\V'^⊥ annulant Ω_p(e)(u) mais pas Ω_p(e')(u). Toutes deux correctes ; B est plus explicite, A plus élégant.
- **Q15 (connexité par arcs ⟺ p≤d-1)** → opus-xhigh : Les deux preuves sont correctes et structurées de façon analogue (retournement d'orientation + rotations dans les W_k). B est plus complet : argument par TVI rigoureux pour la non-connexité quand p=d, et mise en évidence explicite que la positivité ⟨u_k,u'_k⟩≥0 (4a) interdit u'_k=-u_k et rend les rotations possibles, ce qui éclaire le rôle exact du seuil. Avantage à B sur la rigueur/pédagogie, sans que A soit fautif.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
