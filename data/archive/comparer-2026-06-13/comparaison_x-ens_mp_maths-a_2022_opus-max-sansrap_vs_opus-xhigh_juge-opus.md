# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T10:10:16*  
*Corrigé A = **opus-max-sansrap**, Corrigé B = **opus-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : opus-xhigh**  
- Score opus-max-sansrap : **62** / Score opus-xhigh : **86**

> Sur le plan strictement mathématique, les deux corrigés sont d'excellente qualité, complets et quasi équivalents : aucune erreur de démonstration franche n'a été repérée dans l'un ni dans l'autre, et chacun maîtrise parfaitement les questions difficiles (3b, 8b, 9b, 13a, 15). A montre même une légère élégance supplémentaire en 9b (lemme autonome). Cependant, le critère de fidélité au rapport du jury — explicitement second critère de valeur du système — départage radicalement les deux copies. Le Corrigé A commet une faute déontologique majeure et répétée : il prétend faussement, à chaque question, qu'aucun rapport de jury n'a été fourni, alors que le rapport détaillé est présent ; pire, il reproduit une remarque du rapport (1a) tout en niant son existence. Cela ruine la confiance dans ses « commentaires du correcteur », qui n'apportent aucune mise en garde tracée. Le Corrigé B, au contraire, cite fidèlement statistiques et observations du jury, hiérarchise les questions discriminantes, et offre des mises en garde authentiques et utiles. Pour un corrigé destiné à être publié auprès d'élèves avec la double promesse d'exactitude ET de fidélité au rapport, B remplit les deux, A en trahit une. B l'emporte nettement.

## Notes par dimension

| Dimension | opus-max-sansrap | opus-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 2 | 9 | opus-xhigh |
| Respect du périmètre programme | 8 | 8 | égalité |
| Complétude | 9 | 9 | égalité |
| Concision et clarté pédagogique | 7 | 8 | opus-xhigh |
| Qualité des commentaires du correcteur | 1 | 9 | opus-xhigh |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement solides sur l'ensemble des questions. Sur les questions clés (3b, 8b, 9b, 13a, 15), les deux raisonnements sont corrects. En 9b, A construit un lemme |det Gram(b,b')|≤1 via projection orthogonale (correct et autonome, n'utilisant pas la Partie III), B passe par 4c (la fin de Partie I) — les deux approches sont valides et tracent bien l'indépendance vis-à-vis du produit scalaire de la Partie III. En 13a, A introduit ker Ω_p(e)=V^⊥, B construit explicitement u avec V^⊥∖V'^⊥ ; les deux sont rigoureux. En 15, les deux donnent rotation (3d) + retournement d'orientation, complets et corrects. Aucune erreur mathématique franche détectée dans l'un ou l'autre. Égalité de très haut niveau.
- **Fidélité au rapport du jury** (opus-xhigh) — Différence décisive. Le rapport de jury EST fourni (commentaires détaillés question par question + statistiques moyenne 8,06/20, 12 copies à 20/20, etc.). Le Corrigé A affirme de façon répétée et FAUSSE « Aucun rapport de jury n'a été communiqué » et répète à chaque question « Le rapport ne commente pas cette question (rapport non fourni) » — c'est une contre-vérité factuelle grave qui détruit la confiance. Le Corrigé B cite fidèlement et précisément les remarques du jury (1a « abordée dans toutes les copies », 3b « difficile, traitée correctement dans peu de copies », 2 « première question où bon nombre n'ont pas répondu », statistiques exactes) — toutes traçables dans le rapport fourni. B est exemplaire, A trahit le matériau fourni.
- **Respect du périmètre programme** (égalité) — Les deux corrigés restent dans le cadre MPSI+MP (espaces euclidiens, formes multilinéaires alternées, topologie des EVN de dimension finie, compacité, connexité par arcs, théorème des bornes atteintes). A mentionne « opérateur de Hodge » et B « plongement de Plücker/revêtement » à titre culturel, sans en faire un outil de preuve — acceptable. Aucun outil hors-programme employé sans alternative. Égalité.
- **Complétude** (égalité) — Les deux corrigés traitent l'intégralité des questions (1 à 15, sous-questions comprises) avec une profondeur calibrée. Les deux soignent particulièrement les questions difficiles signalées par le rapport (3b, 8b, 9b, 13a, 14, 15). Couverture complète et équilibrée des deux côtés.
- **Concision et clarté pédagogique** (opus-xhigh) — Les deux sont clairs, structurés (Stratégie/Rédaction/Commentaire), avec résultats encadrés. B est légèrement supérieur car ses commentaires apportent une vraie valeur ajoutée (rappel des pièges réels du jury, hiérarchisation des questions discriminantes, carte stratégique avec barème). A est alourdi par la répétition mécanique et inutile de « rapport non fourni » à chaque question, qui parasite la lecture sans rien apporter.
- **Qualité des commentaires du correcteur** (opus-xhigh) — Critère le plus discriminant après l'exactitude. Les commentaires de A sont vides voire nuisibles : ils nient l'existence du rapport et n'offrent aucune mise en garde tracée. Pire, A invente une justification (« Piège classique : se contenter d'invoquer... sans justifier qu'elle est atteinte ») en 1a tout en prétendant que le rapport ne dit rien — alors que cette remarque EST précisément dans le rapport. B fournit des mises en garde authentiques, fidèles et utiles, systématiquement adossées aux observations réelles du jury (erreurs de réindexation des permutations en 5a, oubli de la norme 1 en 4a, confusion p/d, etc.).

## Erreurs critiques repérées

- **opus-max-sansrap**, QTransversal (toutes questions) — Affirmation factuellement fausse et répétée : « Aucun rapport de jury n'a été communiqué » et « Le rapport ne commente pas cette question (rapport non fourni) » à chaque question. Le rapport de jury est bien fourni et détaillé. C'est une violation directe de la promesse de fidélité au rapport.
- **opus-max-sansrap**, Q1a — Contradiction interne et fabrication implicite : A écrit « Piège classique : se contenter d'invoquer l'existence d'une borne supérieure sans justifier qu'elle est atteinte » — c'est exactement la remarque du rapport (« Certaines copies se sont contentées de justifier l'existence d'une borne supérieure sans justifier qu'elle était atteinte »), mais A prétend simultanément que le rapport ne commente pas la question. Soit A reproduit le rapport en niant l'avoir, soit il invente ; dans les deux cas la traçabilité est rompue.

## Questions discriminantes

- **Q3b (dérivation, point maximal)** → égalité : Les deux corrigés mènent le calcul de g'(0)=⟨u_l,u'_k⟩ correctement, vérifient l'admissibilité de a(t), la dérivabilité et l'annulation en l'extremum intérieur. Mathématiquement équivalents et complets. B ajoute la remarque pertinente du jury (« beaucoup ont calculé une dérivée sans réfléchir à son usage »).
- **Q9b (inégalité type Cauchy-Schwarz pour Ω_p)** → opus-max-sansrap : Les deux sont corrects. A propose un lemme autonome (|det Gram(b,b')|²=det Gram(π'(b))≤∏‖π'(b_i)‖²≤1) élégant et complètement indépendant de la Partie III, et signale explicitement l'écueil de vouloir utiliser le produit scalaire pas encore défini. B passe par 4c, ce qui est aussi correct et plus court. Léger avantage à A pour la profondeur et l'autonomie de l'argument, mais marge faible.
- **Q13a (colinéarité ⟺ même Vect)** → égalité : Approches différentes mais toutes deux rigoureuses : A via ker Ω_p(e)=V^⊥, B via construction d'un témoin u dans V^⊥∖V'^⊥. Les deux traitent correctement le sens délicat. Équivalentes.
- **Q15 (connexité par arcs ⟺ p≤d-1)** → égalité : Les deux corrigés fournissent les deux constructions nécessaires (rotation dans les plans W_k orthogonaux via 3d + retournement d'orientation exigeant V^⊥≠0) et l'argument de discrétude pour p=d. B explicite mieux le rôle de ⟨u_k,u'_k⟩≥0 (4a) pour garantir la rotation courte, point fin et juste ; A est tout aussi complet. Qualité équivalente.
- **Q12 (indépendance du produit scalaire vis-à-vis de la base)** → opus-xhigh : Les deux sont corrects. B est légèrement plus rigoureux en étendant explicitement l'égalité du couple (Ω_p(u),Ω_p(v)) à tout couple (ω,ω') via la décomposition 10a et la bilinéarité, ce qui ferme proprement l'argument ; A invoque « deux formes bilinéaires égales sur une famille génératrice sont égales » de façon un peu plus expéditive (correct mais moins détaillé).

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
