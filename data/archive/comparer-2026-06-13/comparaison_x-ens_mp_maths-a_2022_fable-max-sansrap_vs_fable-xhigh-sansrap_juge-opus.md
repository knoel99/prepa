# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T10:13:44*  
*Corrigé A = **fable-max-sansrap**, Corrigé B = **fable-xhigh-sansrap** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-xhigh-sansrap**  
- Score fable-max-sansrap : **45** / Score fable-xhigh-sansrap : **46**

> Les deux corrigés sont d'une qualité mathématique remarquable et quasi jumelle : aucune erreur mathématique décelée dans l'un comme dans l'autre, complétude intégrale des 15 questions, traitement soigné des cas dégénérés et des cas d'égalité, respect du périmètre programme (étoile de Hodge correctement signalée hors programme). Ils partagent aussi un défaut sérieux et strictement identique : tous deux affirment faussement que le rapport du jury n'est pas fourni — alors qu'il l'est, avec un examen détaillé question par question — et refusent donc de l'exploiter ; à leur décharge, ni l'un ni l'autre n'invente de remarque de jury (le péché capital est évité). Faute de pouvoir les départager sur l'exactitude (priorité absolue, où ils sont à égalité parfaite), l'avantage très mince revient à B pour une calibration légèrement supérieure aux méthodes attendues (voie b,b' en 9.b, prudence p≠n en 7.b, opérations élémentaires en 8.b) et quelques précisions de cas limites, qui se traduisent par des commentaires un peu mieux ciblés. Verdict : B l'emporte d'un cheveu, mais il s'agit pratiquement d'une égalité, et le défaut de fidélité au rapport — partagé — devrait être corrigé dans les deux avant toute publication.

## Notes par dimension

| Dimension | fable-max-sansrap | fable-xhigh-sansrap | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 4 | 4 | égalité |
| Respect du périmètre programme (MPSI+MP) | 9 | 9 | égalité |
| Complétude | 9 | 9 | égalité |
| Concision et clarté pédagogique | 8 | 8 | égalité |
| Qualité des commentaires du correcteur | 6 | 7 | fable-xhigh-sansrap |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement irréprochables sur l'ensemble des 15 questions. Les points sensibles sont tous traités correctement : caractère atteint du sup par compacité (1.a/1.b avec dim V_k≥1 explicitée), cas d'égalité de Cauchy–Schwarz (2,4.c), argument variationnel et non-annulation du dénominateur (3.b), symétrie des rôles justifiée (3.d), traitement systématique des familles liées avant les familles libres (7.b,7.c,9.b,13.a), factorisation matricielle propre en 7.a (évitant le piège de la matrice de passage non inversible signalé par le jury), Hadamard avec stricte positivité des facteurs au cas d'égalité (8.c), continuité de l'application multilinéaire et image continue d'un compact (14.b), TVI/forme linéaire pour la non-connexité en p=d (15). Aucune erreur décelée dans l'un ou l'autre. A privilégie souvent la voie directe via les familles u,u' de la partie I ; B suit davantage les voies canoniques (bases orthonormées b,b' puis matrices orthogonales). Les deux sont valides et rigoureux.
- **Fidélité au rapport du jury** (égalité) — Défaut majeur PARTAGÉ : le rapport du jury est bel et bien fourni au dossier (moyenne 8,06/20, examen détaillé question par question, signalement des questions 3b/9b/Partie IV comme peu réussies, etc.), mais les DEUX corrigés affirment faussement et de façon répétée qu'il « ne figure pas dans le dossier » / est « non fourni au dossier », et refusent par conséquent de l'exploiter. Aucune statistique ni mise en garde du jury n'est donc tracée. Point positif partagé : ni A ni B n'INVENTE de remarque attribuée au jury (le péché capital est évité), et leurs analyses spontanées des écueils (sup non atteint en 1.a, etc.) coïncident d'ailleurs souvent avec le rapport réel sans le contredire. Échec équivalent des deux côtés.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Les deux signalent explicitement l'étoile de Hodge comme hors programme (10.c) et proposent la voie au programme (envoi base orthonormée→base orthonormée). Usage correct des outils MP : compacité (Bolzano–Weierstrass), continuité des applications multilinéaires en dimension finie, image continue d'un compact, connexité par arcs et théorème des valeurs intermédiaires, le tout dans le cadre du programme. Aucun outil hors-programme employé subrepticement.
- **Complétude** (égalité) — Les deux corrigés traitent intégralement les 15 questions avec une profondeur calibrée sur la difficulté (développements substantiels sur 3.b, 9.b, 10.a, 13.a, 15, qui sont précisément les questions que le rapport — non exploité — signale comme peu réussies). B ajoute quelques précisions de cas limites (mention « p=d−1≥1 donc d≥2 » en 10.c, doubles inclusions explicites en 14.b), marginales.
- **Concision et clarté pédagogique** (égalité) — Rédaction « de copie » dans les deux cas : résultats encadrés, stratégie annoncée avant chaque question, structure limpide, figures pertinentes. A est un peu plus discursif (digressions culturelles Hodge/Plücker), B légèrement plus resserré et plus proche des méthodes canoniques (opérations élémentaires en 8.b conformes à l'indication implicite). Différence négligeable.
- **Qualité des commentaires du correcteur** (fable-xhigh-sansrap) — Les commentaires des deux corrigés sont pédagogiquement excellents (identification fine des écueils : admissibilité des couples perturbés, cas d'égalité d'un produit, distinction égalité de valeurs/égalité de fonctions). Mais TOUS les commentaires sont entachés de la fausse mention « le rapport ne commente pas cette question / rapport non fourni », ce qui en détruit la valeur de feedback-jury promise. B est crédité d'un léger avantage car ses mises en garde recoupent plus systématiquement les points effectivement soulignés par le jury (traiter le cas dégénéré d'abord en 7.b, voie b,b' attendue en 9.b, prudence p≠n), reflétant une meilleure calibration, là où A glisse davantage vers l'essai culturel.

## Erreurs critiques repérées

- **fable-max-sansrap**, QAvertissement initial et ensemble des commentaires — Erreur factuelle de fidélité (non mathématique mais entamant la confiance) : A affirme que « le rapport du jury de cette épreuve ne figure pas dans le dossier fourni » et n'en cite donc rien, alors que le rapport est intégralement présent (moyenne 8,06/20, examen détaillé question par question). Aucune erreur mathématique ni remarque de jury inventée n'a en revanche été décelée.
- **fable-xhigh-sansrap**, QAvertissement initial et ensemble des commentaires — Même défaut, à l'identique : B répète à chaque question « (rapport non fourni au dossier) » et refuse d'exploiter le rapport, pourtant fourni et riche. Aucune fabrication ni erreur mathématique relevée par ailleurs.

## Questions discriminantes

- **Q9.b (inégalité |Ω_p(e)(e')|≤vol_p(e)vol_p(e'))** → fable-xhigh-sansrap : Les deux traitent correctement les cas dégénérés puis le cas libre. B suit exactement la voie canonique (bases orthonormées b,b' des sous-espaces, factorisation Gram(e,e')=M·Gram(b,b')·ᵗM', puis passage aux familles u,u' via matrices orthogonales |det Q|=1, et majoration par ∏cosθ_k) qui correspond à la solution attendue. A factorise plus directement via u,u' (élégant et juste) mais moins « standard ».
- **Q7.b (Ω_p(e)≠0 ⟺ e libre)** → égalité : A utilise l'argument du noyau de la matrice de Gram (⟨e_i,w⟩=0 ⟹‖w‖²=0), B utilise Gram–Schmidt + Ω_p(b)(b)=det I_p=1. Les deux preuves sont complètes, séparent nettement les deux sens et traitent d'abord le cas lié. Rigueur équivalente.
- **Q13.a (colinéarité de Ω_p(e),Ω_p(e') ⟺ Vect égaux)** → égalité : Question la plus inventive de la partie IV. A construit un lemme de « lecture du support » (W^⊥ caractérisé par l'annulation de la forme), B fabrique une famille test à partir de v_1∈V'^⊥∖V^⊥ via le renversement des inclusions par orthogonalité. Les deux approches sont correctes, complètes et bien séparées en double implication ; B est légèrement plus directe, A plus structurée.
- **Q15 (connexité par arcs ⟺ p≤d−1)** → égalité : Synthèse finale. Les deux séparent proprement le cas p=d (image = paire {±ω₀}, non connexe, prouvé par forme linéaire/TVI) et p≤d−1 (chemins de rotation dans les plans W_k deux à deux orthogonaux issus de 3.d, retournement d'orientation via une direction z∈V^⊥ — l'hypothèse p≤d−1 étant exactement ce qui garantit V^⊥≠{0}). Vérification soignée que les chemins restent dans l'ensemble des familles orthonormées. Qualité identique.
- **Q10.a (décomposition d'une forme alternée sur les Ω_p(e_α))** → égalité : Les deux établissent les trois maillons exigés : nullité sur répétition (via une transposition, en notant implicitement car(ℝ)≠2), détermination par les valeurs sur les p-uplets croissants (développement multilinéaire + tri par signature), et le calcul Ω_p(e_α)(e_β)=δ_{αβ} (argument de la ligne nulle par non-inclusion d'ensembles de même cardinal). Rédactions parallèles et complètes.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
