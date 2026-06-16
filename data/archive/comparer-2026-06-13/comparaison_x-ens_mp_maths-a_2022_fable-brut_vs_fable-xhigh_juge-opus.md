# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T15:52:09*  
*Corrigé A = **fable-brut**, Corrigé B = **fable-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-xhigh**  
- Score fable-brut : **44** / Score fable-xhigh : **53**

> Sur le critère prioritaire — l'exactitude mathématique — les deux corrigés sont d'un niveau excellent et équivalent : aucune erreur n'a été repérée, tous deux traitent les 15 questions, y compris les passages les plus sélectifs (3b, 9b, 10a, 13a, 14b, 15), avec un soin réel des cas dégénérés et des justifications. Le départage se fait donc sur les dimensions secondaires. B l'emporte nettement parce qu'il honore la seconde promesse d'un corrigé de référence — la fidélité au rapport du jury — en intégrant des statistiques exactes et des commentaires de correcteur traçables et pertinents à chaque question, tout en calibrant la profondeur sur la difficulté constatée. A est un corrigé-solution remarquablement concis et propre (avantage sur la concision 'de copie'), mais il omet presque entièrement la dimension jury et les commentaires du correcteur, ce qui en fait un excellent corrigé d'élève mais un corrigé de référence moins complet. Pour une publication telle que décrite dans le contexte, B est le meilleur choix.

## Notes par dimension

| Dimension | fable-brut | fable-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 4 | 9 | fable-xhigh |
| Respect du périmètre programme (MPSI+MP) | 9 | 9 | égalité |
| Complétude | 9 | 10 | fable-xhigh |
| Concision et clarté pédagogique | 9 | 7 | fable-brut |
| Qualité des commentaires du correcteur | 3 | 9 | fable-xhigh |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement corrects et complets sur les 15 questions, y compris les points délicats : compacité/atteinte du sup (1a), annulation de la dérivée en un extremum intérieur (3b), volume = base×hauteur avec double usage de 6b (8b), majoration via les familles de la partie I (9b), justification combinatoire de 10a (lemme d'annulation + réindexation (α,σ)), équivalence colinéarité⇔même espace (13a) et la dichotomie connexité (15). A utilise une approche par 'noyau' N(ω) en 13a, B exploite l'identité (★) issue de 9b : les deux raisonnements sont valides. Les cas dégénérés (familles liées, signatures, transpositions) sont traités des deux côtés. Aucune erreur mathématique détectée chez l'un ou l'autre ; égalité sur le critère prioritaire.
- **Fidélité au rapport du jury** (fable-xhigh) — B cite fidèlement les statistiques (2272 copies, 8,06/20 et écart-type 3,70 pour les Français, 6,59/20 pour les internationaux, ~100 copies >14, 12 copies à 20) et reproduit avec exactitude les mises en garde du rapport question par question (1a borne sup non atteinte ; 3b 'beaucoup ont calculé une dérivée sans réfléchir à son usage' ; 7a matrice non inversible ; 7b p≠n ; 10b colonne nulle de Gram(eα,eβ) et cardinal de Ip ; 8b décomposition du projeté, etc.) — toutes traçables et non inventées. A ne mobilise quasiment aucun élément du rapport (seule une remarque finale sur Plücker, non attribuée au jury) : il ne trahit rien mais n'honore pas la promesse de fidélité au rapport.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Aucun outil hors-programme n'est employé. Les deux s'appuient sur des résultats au programme (continuité des applications multilinéaires en dimension finie, Bolzano-Weierstrass, théorème des bornes atteintes, Gram-Schmidt, déterminant par blocs, TVI). B signale plus systématiquement 'cours MPSI/MP' aux points d'emploi, mais A reste rigoureusement dans le cadre. Égalité.
- **Complétude** (fable-xhigh) — Les deux traitent l'intégralité des questions. B calibre mieux la profondeur sur les questions peu réussies signalées par le jury (3b, 8b, 9b, 10a, 13a, 14b, 15) avec stratégie explicite, traitement séparé des cas dégénérés et figures interprétatives, conformément au principe 'les questions peu réussies reçoivent le plus de soin'. A est complet et profond mais sans cette modulation explicite sur la difficulté constatée.
- **Concision et clarté pédagogique** (fable-brut) — A adopte une rédaction 'de copie' dense et efficace : chaque phrase porte un argument, résultats encadrés, préliminaires factorisés (P1-P3, Remarque S). B est très clair mais plus long, avec des encarts 'Stratégie', 'Carte stratégique', commentaires et figures qui, utiles pédagogiquement, introduisent un certain délayage par rapport à une rédaction de copie pure.
- **Qualité des commentaires du correcteur** (fable-xhigh) — B fournit pour chaque question un commentaire du correcteur utile et fidèle au rapport (pièges récurrents, méthode attendue, points payants), ce qui constitue une vraie valeur ajoutée pour un corrigé de référence. A ne propose pratiquement aucun commentaire de correcteur (seule une remarque conclusive de culture mathématique).

## Erreurs critiques repérées

- *Aucune erreur critique signalée par le juge.*

## Questions discriminantes

- **Q3b (annulation de la dérivée)** → égalité : Les deux établissent l'admissibilité de (u_k(t),u'_k), calculent φ'(0)=⟨u_l,u'_k⟩ et concluent par extremum intérieur. B reproduit en outre la mise en garde du jury (dérivée calculée sans réflexion sur son usage) ; mathématiquement identiques et corrects.
- **Q8b (vol_p = ‖pr(e_1)‖ vol_{p-1})** → égalité : A passe par M triangulaire de det 1 et Gram(e',e')=M Gram(e,e) tM ; B élimine w par linéarité (6c) et nullité sur famille liée (7b) puis double 6b. Deux preuves correctes ; B colle davantage à la méthode décrite par le jury.
- **Q9b (|Ω_p(e)(e')|≤vol vol)** → fable-xhigh : Les deux sont corrects, mais B dégage explicitement l'identité plus fine (★) |Ω_p(e)(e')|=vol_p(e)vol_p(e')·det Gram(u,u'), réinvestie ensuite de façon décisive en 13a — investissement pédagogique et structurel supérieur.
- **Q10a (décomposition de ω)** → égalité : Tous deux fournissent le lemme d'annulation (issu de la définition d'alterné de l'énoncé), l'élimination des multi-indices répétés et la réindexation par (α,σ) identifiant la somme interne à Ω_p(e_α)(u). Rédactions équivalentes et rigoureuses.
- **Q10c (isométrie pour p=d-1)** → fable-xhigh : B construit directement φ: A_{d-1}→E envoyant la b.o.n. (Ω_{d-1}(e_{α_i})) sur (e_i), avec preuve par Pythagore et polarisation : plus simple et sans calcul de signe. A construit l'application réciproque et doit calculer φ(e_k)=(-1)^{d-k}Ω_{d-1}(e_{\hat k}) (correct mais plus technique).
- **Q13a (colinéarité ⇔ même espace)** → égalité : A utilise un lemme N(Ω_p(e))=Vect(e)^perp ; B exploite l'identité (★) et le cas d'égalité de 4c. Les deux implications délicates sont correctement établies dans les deux corrigés ; approches différentes, toutes deux valides.
- **Q15 (connexité par arcs ssi p≤d-1)** → égalité : Structure identique : paire antipodale + TVI pour p=d ; concaténation retournement d'orientation (vecteur de V^perp, d'où p≤d-1) + rotation simultanée dans les plans W_k orthogonaux (3d) pour p≤d-1. Les deux sont complets et corrects ; B explicite davantage le rôle de l'hypothèse p≤d-1.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
