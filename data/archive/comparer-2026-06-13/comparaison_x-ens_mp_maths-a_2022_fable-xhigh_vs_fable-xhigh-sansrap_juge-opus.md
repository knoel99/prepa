# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T01:58:55*  
*Corrigé A = **fable-xhigh**, Corrigé B = **fable-xhigh-sansrap** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-xhigh**  
- Score fable-xhigh : **89** / Score fable-xhigh-sansrap : **72**

> À qualité mathématique strictement équivalente et excellente (aucune erreur démontrée dans l'un ou l'autre, cas dégénérés et cas d'égalité partout traités, périmètre MP respecté), le départage se joue sur la fidélité au rapport du jury et la qualité des commentaires. Le Corrigé A exploite le rapport fourni de façon fidèle, abondante et entièrement traçable (statistiques exactes, mises en garde réellement présentes question par question), sans rien inventer. Le Corrigé B affirme à tort, et de manière répétée, que le rapport 'n'est pas fourni au dossier' — alors qu'il figure bel et bien dans les documents — et abdique ainsi totalement ce critère, ses commentaires se réduisant à des conseils génériques fondés sur une prémisse fausse. Pour deux corrigés de référence destinés à publication, dont une promesse explicite est la fidélité au rapport, ce manquement est décisif. Le Corrigé A l'emporte nettement.

## Notes par dimension

| Dimension | fable-xhigh | fable-xhigh-sansrap | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 9 | 2 | fable-xhigh |
| Respect du périmètre programme (MPSI+MP) | 9 | 9 | égalité |
| Complétude | 10 | 9 | fable-xhigh |
| Concision et clarté pédagogique | 8 | 8 | égalité |
| Qualité des commentaires du correcteur | 9 | 4 | fable-xhigh |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement très solides et essentiellement exempts d'erreurs. Tous deux traitent systématiquement les cas dégénérés (familles liées en 7.b, 7.c, 9.b, 13.a), justifient l'atteinte des bornes par compacité (1.a, 1.b), vérifient l'admissibilité avant d'annuler une dérivée en 3.b, et établissent correctement les cas d'égalité (4.c, 8.c). Vérification de φ'(0)=⟨u_l,u'_k⟩ correcte des deux côtés (A donne même la formule complète φ'(t)=(⟨u_l,u'_k⟩−t⟨u_k,u'_k⟩)/(1+t²)^{3/2}, exacte). Pour 13.a, A passe par l'identité (★) de 9.b puis 4.c ; B construit une famille-test via v₁∈V'^⊥∖V^⊥ (argument de renversement des inclusions correct) — les deux approches sont valides. En 15, les deux constructions de chemins (rotation simultanée dans les W_k orthogonaux, demi-tour via V^⊥, TVI pour p=d) sont correctes. Aucune interversion abusive (les sommes de 10.a sont finies). Match nul au plus haut niveau.
- **Fidélité au rapport du jury** (fable-xhigh) — A cite le rapport de manière abondante et exacte : statistiques vérifiées (2272 copies, 8,06/20 et écart-type 3,70 français, 6,59/20 internationaux, une centaine au-dessus de 14, 12 copies à 20/20, 'un peu plus faible que les années précédentes'), répartition des parties traitées, et commentaires question par question tous traçables (1.a borne sup non atteinte, 2 première question peu traitée, 3.b dérivée calculée sans réflexion, 7.b p≠n, 9.b distinguer famille non libre, 12 traitée par les meilleures copies, 10.b cardinal de I_p mal calculé, etc.). A n'invente rien. B, à l'inverse, affirme à tort et de façon répétée (≈30 fois) que 'le rapport du jury n'[est] pas fourni au dossier' — déclaration factuellement FAUSSE puisque le rapport figure bien dans les documents — et abdique ainsi entièrement ce critère. B n'invente rien (point neutre), mais une promesse centrale du cahier des charges ('fidélité au rapport fourni') n'est pas tenue, doublée d'une assertion fausse.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Les deux corrigés restent strictement dans le programme MPSI/MP : théorème des bornes atteintes, compacité du produit fini de compacts, continuité des applications multilinéaires en dimension finie, Gram-Schmidt, déterminant et opérations élémentaires, cas d'égalité de Cauchy-Schwarz, TVI, image continue d'un compact, relation d'équivalence 'joints par un chemin'. Tous deux signalent explicitement leurs références ('cours MP', 'cours MPSI') au point d'emploi. Aucun outil hors-programme. Égalité.
- **Complétude** (fable-xhigh) — Les deux traitent l'intégralité des questions 1 à 15 avec une profondeur calibrée sur la difficulté (3.b, 8.b, 9.b, 13.a, 14.b, 15 reçoivent le plus de soin). A va légèrement plus loin en explicitant l'identité (★) réutilisée en 13.a, en justifiant la continuité de Ω_p par les coordonnées en 14.b, et en calibrant explicitement l'effort sur les questions que le rapport signale comme peu réussies. B est tout aussi complet mathématiquement mais ne peut calibrer la profondeur sur les statistiques du jury (qu'il refuse d'utiliser). Léger avantage A.
- **Concision et clarté pédagogique** (égalité) — Rédaction 'de copie' soignée des deux côtés : résultats encadrés, stratégie annoncée avant chaque question, figures pertinentes (parallélotope, rotation dans W_k). A est parfois plus dense du fait des citations du rapport ; B est légèrement plus concis dans ses commentaires mais répète la même formule fausse à chaque question, ce qui alourdit inutilement. Clarté équivalente sur le fond mathématique.
- **Qualité des commentaires du correcteur** (fable-xhigh) — Les commentaires de A sont adossés au rapport réel, spécifiques et réellement utiles : ils pointent les pièges effectivement constatés par le jury (sup non atteint, dérivée calculée sans but, confusion p/d, oubli des familles de norme 1 en 4.a, cardinal binom(d,p) en 10.b, double implication oubliée en 4.c/13.a). Les commentaires de B sont génériques ('points de vigilance' de bon sens), parfois pertinents, mais privés de toute traçabilité et entachés de la fausse mention répétée 'rapport non fourni au dossier'. A nettement supérieur.

## Erreurs critiques repérées

- **fable-xhigh-sansrap**, QToutes (méta : commentaires du correcteur) — B affirme dès la carte stratégique, puis après CHAQUE question, que 'le rapport du jury n'[est] pas fourni au dossier' et qu'aucune statistique/mise en garde ne peut être citée. Cette affirmation est factuellement FAUSSE : le rapport du jury XLSR 2022 figure intégralement dans les documents fournis. Ce n'est pas une erreur mathématique, mais pour un corrigé de référence destiné à publication, c'est un défaut critique : il abdique la promesse de fidélité au rapport et fonde l'ensemble de ses commentaires sur une prémisse erronée.

## Questions discriminantes

- **Q3.b (perturbation et dérivée nulle en un maximum intérieur)** → égalité : Les deux mènent l'argument variationnel impeccablement : définition de u_k(t) avec ‖u_k+tu_l‖²=1+t²>0, vérification de l'admissibilité de (u_k(t),u'_k), maximum intérieur en t=0, φ'(0)=⟨u_l,u'_k⟩. A donne en plus la formule explicite de φ'(t). B signale d'emblée la remarque de symétrie utile en 3.d. Équivalents.
- **Q9.b (synthèse Parties I et II)** → égalité : A factorise via les familles u,u' de la Partie I et dégage l'identité (★) ; B factorise Gram(e,e')=M·Gram(b,b')·^tM' puis ramène b,b' à u,u' par des matrices orthogonales (|det Q|=1). Les deux traitent d'abord les cas liés, exigés par 'pour tous e,e'∈E^p', et concluent correctement par det(Gram(u,u'))∈[0,1]. Approches différentes mais toutes deux rigoureuses.
- **Q13.a (sens direct : colinéarité ⟹ même espace)** → égalité : A déduit du parallélisme l'égalité dans 9.b via (★), puis det(Gram(u,u'))=1 et 4.c. B fabrique une famille-test à partir de v₁∈V'^⊥∖V^⊥ (justifié par le renversement des inclusions par orthogonalité) annulant Ω_p(e') mais pas Ω_p(e). Les deux preuves sont complètes et correctes ; B est même plus autonome, A plus économe en réutilisant (★).
- **Q15 (connexité par arcs selon p)** → égalité : Les deux traitent séparément et complètement le cas p=d (image {±ω₀}, non-connexité par TVI appliqué à t↦⟨γ(t),ω₀⟩) et le cas p≤d−1 (rotation simultanée u_k↦u'_k dans les plans W_k deux à deux orthogonaux de 3.d, retournement d'orientation via un vecteur unitaire de V^⊥, possible car d−p≥1). Vérifications du maintien dans l'ensemble des familles orthonormées présentes des deux côtés. Équivalents.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
