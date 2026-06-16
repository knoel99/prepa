# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T02:12:17*  
*Corrigé A = **opus-xhigh**, Corrigé B = **opus-xhigh-sansrap** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : opus-xhigh**  
- Score opus-xhigh : **88** / Score opus-xhigh-sansrap : **68**

> Sur le critère prioritaire (exactitude mathématique), les deux corrigés sont d'un niveau remarquable et sans erreur décelable : ils traitent l'intégralité des Parties I à IV avec des justifications correctes, y compris sur les questions les plus difficiles (9b, 13a, 14, 15). Ils se départagent donc sur les autres dimensions. Le Corrigé A tient pleinement la double promesse : ses commentaires sont précis, utiles et intégralement traçables dans le rapport du jury fourni (statistiques exactes, mises en garde reprises fidèlement). Le Corrigé B, lui, affirme à tort que le rapport du jury n'a pas été communiqué et s'abstient en conséquence de toute référence : il ignore ainsi un document central exigé par la consigne et introduit une affirmation factuellement fausse, ce qui plombe sa fidélité et la valeur de ses commentaires. À exactitude quasi équivalente, A l'emporte nettement grâce à sa fidélité au rapport et à la qualité de ses commentaires ; B reste un corrigé mathématiquement fiable mais incomplet quant à sa seconde promesse.

## Notes par dimension

| Dimension | opus-xhigh | opus-xhigh-sansrap | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 9 | 2 | opus-xhigh |
| Respect du périmètre programme (MPSI+MP) | 9 | 8 | opus-xhigh |
| Complétude | 9 | 9 | égalité |
| Concision et clarté pédagogique | 8 | 8 | égalité |
| Qualité des commentaires du correcteur | 9 | 4 | opus-xhigh |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés traitent l'intégralité des questions 1 à 15 sans erreur mathématique repérable. Tous les points délicats sont correctement justifiés : atteinte du sup par compacité (1a/1b), cas d'égalité de Cauchy-Schwarz (2,4c), annulation de la dérivée en un extremum intérieur (3b), symétrie de la construction pour 3d, développement multilinéaire pour 7a, caractère défini positif de Gram (7b), inégalité de Hadamard par récurrence (8c), reconstruction du radical/perp pour 13a, critère séquentiel/image continue d'un compact pour 14b, rotations dans les W_k et retournement d'orientation via une dimension supplémentaire pour 15. Sur 9b, A suit la voie suggérée par le jury (bases ON + 4c) tandis que B passe par le lemme matriciel det(S+N)≥det(S) via racine carrée d'une matrice SDP : les deux sont corrects.
- **Fidélité au rapport du jury** (opus-xhigh) — A cite des statistiques et appréciations rigoureusement traçables dans le rapport fourni (moyenne 8,06/20, écart-type 3,70, plus d'une centaine de copies >14, dont 12 à 20/20 ; commentaires question par question : 'abordée dans toutes les copies' 1a, 'première question où bon nombre de candidats n'ont pas fourni de réponse' 2, '3b difficile traitée dans peu de copies', etc.) — vérification par sondage : conformité totale, aucune invention. B affirme explicitement et à tort que 'le rapport du jury ne figure pas dans les documents communiqués' et répète 'Rapport non fourni' : le rapport EST pourtant fourni. B abandonne donc entièrement une ressource centrale exigée par la consigne. B n'invente rien (d'où une note non nulle) mais manque gravement à la fidélité attendue.
- **Respect du périmètre programme (MPSI+MP)** (opus-xhigh) — A reste systématiquement dans le périmètre (compacité en dimension finie, théorème des bornes atteintes, Gram définie positive, théorème spectral, connexité par arcs et TVI). B mobilise en 9b la racine carrée d'une matrice symétrique définie positive et le calcul fonctionnel associé : justifiable au niveau MP (théorème spectral) et B le signale honnêtement, mais c'est plus lourd et un cran plus risqué que la voie intrinsèque retenue par A et préconisée par le jury.
- **Complétude** (égalité) — Les deux corrigés traitent toutes les questions avec une profondeur calibrée sur la difficulté, y compris les questions peu réussies (2, 3b, 8b, 9b, 10a, 12, 13a, 14, 15) qui reçoivent un soin proportionné. Aucune question n'est esquivée dans l'un ou l'autre.
- **Concision et clarté pédagogique** (égalité) — Structure Stratégie/Rédaction/Commentaire dans les deux cas, résultats mis en évidence, recours utile à des figures (A) et à des reformulations synthétiques. Rédaction 'de copie' nette des deux côtés ; A insère quelques figures, B ajoute une synthèse finale. Équilibré.
- **Qualité des commentaires du correcteur** (opus-xhigh) — Les mises en garde de A sont concrètes ET adossées au rapport (ex. 'ne pas confondre p et d', 'ne pas se contenter de la borne sans l'atteinte', 'la symétrie du produit scalaire ne suffit pas en 6b, il faut det A=det tA'). B ne propose que des pièges génériques et répète à tort 'Rapport non fourni', ce qui prive ses commentaires de l'ancrage attendu et introduit une affirmation fausse sur les documents.

## Erreurs critiques repérées

- **opus-xhigh-sansrap**, QPréambule et tous les blocs Commentaire — Erreur critique de fidélité (non mathématique) : B affirme que 'le rapport du jury de cette épreuve ne figure pas dans les documents communiqués' et refuse en conséquence de citer toute statistique ou appréciation. Or le rapport du jury est bien fourni. Cette affirmation fausse fait manquer à B la seconde promesse exigée (fidélité au rapport) et entache la confiance, sans pour autant constituer une invention.

## Questions discriminantes

- **QQ2 (égalité u_k=u_k' sur V∩V')** → égalité : Les deux mènent la récurrence avec le vecteur diagonal (w,w) admissible, la majoration de Cauchy-Schwarz et son cas d'égalité. Rédactions correctes et complètes des deux côtés.
- **QQ3b (u_k' ⊥ Vect(u_{k+1},…,u_p))** → égalité : Tous deux exploitent que u_k(t) reste admissible et que le maximum intérieur force f'(0)=0, avec calcul correct de f'(0)=⟨u_l,u_k'⟩. Conforme à l'indication et à la mise en garde du jury.
- **QQ9b (|Ω_p(e)(e')| ≤ vol·vol)** → opus-xhigh : A suit exactement la stratégie indiquée par le rapport (cas non libre via 7b, puis bases orthonormées de la Partie I et 4c) : court, intrinsèque, pleinement dans le programme. B obtient le même résultat correct mais via un lemme matriciel det(S+N)≥det(S) avec racine carrée SDP, plus lourd et plus risqué côté périmètre.
- **QQ13a (colinéarité ⇔ même Vect)** → égalité : Sens facile par 7a dans les deux ; sens difficile traité correctement par reconstruction de V^⊥ (B le formalise via le 'radical' R(ω), A via un vecteur de V^⊥∖V'^⊥). Deux preuves valides et équivalentes.
- **QQ15 (connexité par arcs ⇔ p≤d-1)** → égalité : Les deux identifient correctement la non-connexité pour p=d (image à deux points opposés) et, pour p≤d-1, combinent la rotation simultanée dans les plans W_k (Partie I, 3d) et le retournement d'orientation par une direction f⊥V. Constructions et vérifications (vecteurs unitaires, u_k(1)=u_k') correctes des deux côtés.
- **QQ14a/14b (norme 1, injectivité, compacité)** → égalité : Norme 1 via 11+8a, injectivité via 13a + argument de signe d'orientation, compacité par fermé-borné/critère séquentiel (A) ou image continue du compact O_p des repères orthonormés (B). Les deux sont rigoureux.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
