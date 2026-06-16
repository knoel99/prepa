# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T10:10:40*  
*Corrigé A = **fable-max-sansrap**, Corrigé B = **fable-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-xhigh**  
- Score fable-max-sansrap : **63** / Score fable-xhigh : **88**

> Les deux corrigés sont mathématiquement excellents et quasi équivalents sur l'exactitude, la complétude, le respect du programme et la clarté : aucune erreur mathématique n'a été décelée dans l'un ou l'autre. Le départage se joue entièrement sur la fidélité au rapport du jury et la qualité des commentaires. Corrigé A commet une faute critique : il affirme faussement que le rapport du jury n'est pas fourni et répète quinze fois que « le rapport ne commente pas cette question », ce qui est faux à chaque occurrence ; ses commentaires sont donc génériques, sans valeur et trompeurs. Corrigé B exploite fidèlement le rapport réellement fourni : statistiques exactes et traçables (2272 copies, 8,06/20, écart type 3,70, 12 copies à 20/20) et mises en garde authentiques rattachées à chaque question. Pour un document destiné à être publié auprès d'élèves, la confiance repose sur l'exactitude ET la fidélité aux pièces : B remplit les deux, A trahit la seconde. B l'emporte nettement.

## Notes par dimension

| Dimension | fable-max-sansrap | fable-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 1 | 9 | fable-xhigh |
| Respect du périmètre programme (MPSI+MP) | 9 | 9 | égalité |
| Complétude | 9 | 9 | égalité |
| Concision et clarté pédagogique | 8 | 8 | égalité |
| Qualité des commentaires du correcteur | 2 | 9 | fable-xhigh |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement très solides et quasi identiques sur le fond : traitement systématique des cas dégénérés (familles liées en 7.b, 7.c, 8.c, 9.b), justification des continuités d'applications multilinéaires en dimension finie (programme MP), cas d'égalité de Cauchy–Schwarz correctement invoqués, interversions de sommes finies maîtrisées. A utilise un lemme de « lecture du support » en 13.a, B exploite l'identité (★) issue de 9.b : les deux approches sont correctes. Vérifications de 15 (v_k unitaire, orthogonalité des W_k via 3.d) exactes des deux côtés. Aucune erreur mathématique décelée dans l'un ni l'autre.
- **Fidélité au rapport du jury** (fable-xhigh) — Différence décisive. Le rapport du jury EST fourni dans le dossier. Or A affirme explicitement « Le rapport du jury de cette épreuve ne figure pas dans le dossier fourni » puis répète quinze fois « Le rapport ne commente pas cette question » — affirmations toutes fausses, le rapport commentant chaque question. C'est une fausse déclaration systématique sur les pièces. B, au contraire, cite des statistiques exactes et traçables (2272 copies, moyenne 8,06/20, écart type 3,70, 6,59 pour les internationaux, 12 copies à 20/20) et reproduit fidèlement les mises en garde du jury question par question (1a borne atteinte, 3b « calculer une dérivée sans réfléchir à son usage », 7a matrice non inversible, 10b colonne nulle / cardinal de I_p, etc.).
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Les deux corrigés restent dans le programme MP/MPSI (compacité, Bolzano–Weierstrass, continuité des applications multilinéaires en dimension finie, théorème des bornes atteintes, connexes par arcs de R) et signalent honnêtement les éléments hors programme (étoile de Hodge, terminologie grassmannienne) en les plaçant hors barème. Équivalents.
- **Complétude** (égalité) — Les deux traitent l'intégralité des 15 questions avec une profondeur calibrée sur les questions difficiles (3.b, 8.b, 9.b, 10.a, 13.a, 14.b, 15). Aucune question survolée d'un côté comme de l'autre.
- **Concision et clarté pédagogique** (égalité) — Rédactions « de copie » nettes des deux côtés, résultats encadrés, stratégie annoncée avant chaque question. Longueurs comparables. B intègre des figures pertinentes (8.b parallélotope), A aussi (3.b cercle unité, 15 plans W_k). Équilibre global.
- **Qualité des commentaires du correcteur** (fable-xhigh) — Les commentaires de A reposent tous sur la prémisse fausse « le rapport ne commente pas » : ils sont génériques, sans ancrage dans les retours réels du jury, donc de faible valeur pédagogique et trompeurs. Les commentaires de B sont directement adossés aux observations authentiques du jury (questions « peu traitées », erreurs récurrentes, méthodes attendues), ce qui constitue exactement la valeur ajoutée demandée.

## Erreurs critiques repérées

- **fable-max-sansrap**, QAvertissement général et tous les « commentaires du correcteur » — A affirme faussement que le rapport du jury ne figure pas dans le dossier, alors qu'il y est. Cette fausse déclaration sur les pièces est répétée à chaque question (« Le rapport ne commente pas cette question »), ce qui est faux pour les 15 questions. Erreur critique de fidélité : un corrigé de référence publié induirait l'élève en erreur sur la réception réelle de l'épreuve par le jury.
- **fable-xhigh**, Q— — Aucune erreur critique mathématique ni d'attribution au jury détectée. Les statistiques et mises en garde citées sont toutes traçables dans le rapport fourni.

## Questions discriminantes

- **Q1.a (borne atteinte)** → fable-xhigh : Les deux donnent la preuve correcte par compacité, mais B signale précisément l'écueil relevé par le jury (« se contenter de justifier l'existence d'une borne supérieure sans justifier qu'elle est atteinte »), ce que A ne peut pas faire puisqu'il prétend que le rapport est muet.
- **Q3.b (argument variationnel)** → fable-xhigh : Mathématiquement équivalents (φ'(0)=⟨u_l,u'_k⟩, extremum intérieur). B reproduit fidèlement l'avertissement du jury (« beaucoup de copies ont cherché à calculer une dérivée sans réfléchir à son usage »), commentaire à forte valeur pédagogique et authentique.
- **Q9.b (synthèse partie I + II)** → fable-xhigh : Les deux factorisent correctement via 7.a/6.b et concluent par det(Gram(u,u'))∈[0,1]. B va plus loin en isolant l'identité (★) réutilisée en 13.a, et adosse la méthode au schéma exact décrit par le jury (« distinguer le cas non libre via 7b », bases orthonormales, fin de la partie 1). Léger avantage de structure pour B.
- **Q10.a (détermination d'une forme alternée)** → égalité : Les deux établissent rigoureusement le lemme d'annulation sur répétition, la réindexation (α,σ) et le calcul Ω_p(e_α)(e_β)=δ. Preuves correctes et de qualité comparable.
- **Q13.a (colinéarité ⇔ même espace)** → égalité : Deux stratégies distinctes mais toutes deux correctes et complètes : A via une caractérisation de Vect(e)^⊥ lue sur la forme, B via le cas d'égalité de (★) et 4.c. Sens difficile correctement traité des deux côtés.
- **Q15 (connexité par arcs)** → égalité : Synthèse finale exacte dans les deux : non-connexité pour p=d par image d'un connexe dans R, connexité pour p≤d-1 par retournement d'orientation (vecteur de V^⊥) et rotations simultanées dans les plans W_k orthogonaux (3.d). Rédactions rigoureuses équivalentes.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
