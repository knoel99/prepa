# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T01:57:21*  
*Corrigé A = **opus-low**, Corrigé B = **opus-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : opus-xhigh**  
- Score opus-low : **89** / Score opus-xhigh : **94**

> Deux corrigés de très haute qualité, structurés de façon quasi identique (Stratégie/Rédaction/Commentaire), tous deux fidèles au rapport du jury, dans le périmètre du programme MP/MPSI, et — fait notable — l'un comme l'autre exempts d'erreur mathématique avérée sur l'ensemble des 15 questions, y compris les plus techniques (3b, 7a-7b, 8b, 9b, 13a, 14b, 15). Le départage se joue donc à la marge sur la rigueur et l'explicitness des questions les plus discriminantes : le Corrigé B l'emporte de peu grâce à une justification plus complète et intrinsèque en 7b, à une rédaction plus aboutie de la Q15 (formule de rotation explicite et mise en évidence du rôle crucial de la positivité ⟨u_k,u_k'⟩≥0 pour éviter le cas antipodal), à des commentaires stratégiques plus opérationnels (pièges du rapport explicitement listés) et à l'ajout de repères de figures pédagogiques. Le Corrigé A demeure excellent et parfaitement publiable ; sa seule faiblesse relative est une justification un peu plus implicite de l'existence des rotations en Q15. Verdict : B gagnant, marge étroite.

## Notes par dimension

| Dimension | opus-low | opus-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 10 | opus-xhigh |
| Fidélité au rapport du jury | 10 | 10 | égalité |
| Respect du périmètre programme (MPSI+MP) | 10 | 10 | égalité |
| Complétude | 9 | 10 | opus-xhigh |
| Concision et clarté pédagogique | 9 | 9 | égalité |
| Qualité des commentaires du correcteur | 9 | 10 | opus-xhigh |

### Justifications par dimension

- **Exactitude mathématique** (opus-xhigh) — Les deux corrigés sont remarquablement solides et, à ma lecture, exempts d'erreur mathématique véritable : Q3b (annulation de dérivée en un max global), Q7a (développement par multilinéarité sans inverser M), Q8b (Gram(e',e')=T·Gram·Tᵀ pour A, décomposition du projeté pour B), Q9a/9b (chaînes via 7a-6b-9a), Q13a (construction d'un u annulant une forme et pas l'autre) sont corrects de part et d'autre. B est toutefois marginalement plus rigoureux sur les points les plus délicats : en 7b il prouve directement que Gram(e,e) est définie positive (donc det>0), et surtout en Q15 il explicite la rotation u_k(t)=cos(tθ_k)u_k+sin(tθ_k)w_k et souligne le rôle CRUCIAL de ⟨u_k,u_k'⟩≥0 (qui interdit le cas antipodal u_k'=-u_k). Le corrigé A traite ce dernier point par une simple mention 'rotation d'angle θ_k dans le plan', justification un peu plus implicite (même si θ_k∈[0,π/2] de 4a la sauve).
- **Fidélité au rapport du jury** (égalité) — Les deux corrigés citent fidèlement le rapport : moyenne 8,06/20, écart-type 3,70, une centaine de copies >14 (B ajoute correctement les 12 copies à 20/20, traçable). Les commentaires question par question reprennent fidèlement les formulations du rapport (Q1a 'borne atteinte', Q2 'première question peu traitée', Q3b 'beaucoup ont calculé une dérivée sans réflexion', Q7a 'M pas nécessairement inversible', Q10b 'cardinal de I_p mal calculé', Q14b 'extraction diagonale', Q15 'p=d le plus accessible'). Aucune affirmation inventée détectée dans l'un ou l'autre.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Tout reste dans le programme MP/MPSI : compacité par Bolzano-Weierstrass, théorème des bornes atteintes, connexité par arcs et image continue, espaces euclidiens, déterminants et produit mixte, extraction de sous-suites (14b), continuité des applications multilinéaires en dimension finie. Aucun outil hors-programme n'est employé. Les deux respectent scrupuleusement le cadre.
- **Complétude** (opus-xhigh) — Les deux traitent intégralement les 15 questions avec le soin calibré sur les questions peu réussies. B va un cran plus loin dans la profondeur des questions les plus difficiles : Q15 (construction de rotation entièrement explicitée et concaténation des arcs détaillée), Q7b (argument définie-positivité auto-suffisant qui couvre aussi 7c), Q9b et Q13a rédigées avec un détail légèrement supérieur. A est néanmoins très complet également.
- **Concision et clarté pédagogique** (égalité) — Structure identique (Stratégie/Rédaction/Commentaire), rédaction 'de copie' efficace dans les deux cas, résultats encadrés par □. A est parfois un peu plus concis ; B est légèrement plus long mais gagne en clarté sur les points durs et insère des indications de figures (utiles pédagogiquement pour 3d et 15). Globalement équivalents.
- **Qualité des commentaires du correcteur** (opus-xhigh) — Commentaires des deux corrigés utiles, fidèles et bien reliés au rapport. B est légèrement supérieur par des mises en garde plus opérationnelles et stratégiques (carte stratégique listant explicitement les pièges du rapport : ne pas confondre p et d=dim E, ne pas remplacer E par ℝⁿ, justifier toute autre définition de 'alternée'), et par l'explicitation, en commentaire, du 'pourquoi' du seuil p≤d-1 en Q15.

## Erreurs critiques repérées

- *Aucune erreur critique signalée par le juge.*

## Questions discriminantes

- **QQ2 (égalité u_k=u_k' sur V∩V')** → égalité : Les deux fournissent la récurrence attendue avec vecteur unitaire (w,w) de V∩V' montrant que le sup vaut 1, et le cas d'égalité de Cauchy-Schwarz. Rédactions équivalentes et correctes.
- **QQ7a/Q7b (Ω_p(e')=det(M)Ω_p(e) ; libre ⟺ Ω_p(e)≠0)** → égalité : 7a est traité identiquement par développement multilinéaire sans inversion de M. Pour 7b, A suit la voie suggérée par le rapport (base ONB b de Vect(e), Ω_p(b)≠0 par calcul), B donne l'argument intrinsèque Gram définie positive ; les deux sont corrects et complets.
- **QQ13a (colinéarité de Ω_p(e),Ω_p(e') ⟺ Vect(e)=Vect(e'))** → égalité : Sens facile par 7a pour les deux. Pour la réciproque délicate, A choisit w∈V'^⊥∖V^⊥ et B choisit u_1∈V^⊥∖V'^⊥ ; les deux constructions sont symétriques, correctes et aboutissent à la même contradiction.
- **QQ9b (inégalité |Ω_p(e)(e')|≤vol·vol)** → égalité : Les deux enchaînent cas non-libre (7b), bases ONB via la Partie I, 7a/9a et majoration |det Gram(u,u')|=∏cosθ_k≤1 (4c). Chaînes de calcul correctes et équivalentes.
- **QQ15 (connexité par arcs ⟺ p≤d-1)** → opus-xhigh : Les deux concluent correctement (cas p=d par paire {±ω_0} non connexe, cas p≤d-1 par chemins de repères orthonormés et retournement d'orientation via V^⊥). B est plus rigoureux : il donne la formule explicite de rotation u_k(t)=cos(tθ_k)u_k+sin(tθ_k)w_k avec vérification que w_k est unitaire, et surtout il identifie explicitement que la positivité ⟨u_k,u_k'⟩≥0 (4a) est indispensable pour exclure le cas antipodal. A reste correct mais traite ce point de façon plus implicite ('rotation d'angle θ_k dans le plan').

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
