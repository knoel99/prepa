# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T01:58:33*  
*Corrigé A = **opus-xhigh**, Corrigé B = **fable-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-xhigh**  
- Score opus-xhigh : **89** / Score fable-xhigh : **91**

> Deux corrigés de très haute qualité, mathématiquement exacts (aucune erreur critique détectée chez l'un ou l'autre), complets sur les 15 questions, fidèles au rapport du jury et conformes au programme MPSI+MP. Ils partagent la même architecture pédagogique (Stratégie/Rédaction/Commentaire, carte stratégique, figures). B prend un léger avantage sur trois points: (1) il établit l'identité (⋆) en 9b et la capitalise en 13a, donnant une cohérence cumulative supérieure; (2) il traite Q7a par un calcul matriciel direct insensible à la non-inversibilité de M, exactement le piège pointé par le jury; (3) il rattache plus systématiquement chaque outil au cours (MPSI/MP) et précise davantage les pièges de cardinal (C(d,p)). A reste excellent et parfois plus géométriquement direct (preuve de 13a via V^⊥\V'^⊥). L'écart est faible: B est légèrement préférable pour une publication.

## Notes par dimension

| Dimension | opus-xhigh | fable-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 9 | égalité |
| Fidélité au rapport du jury | 9 | 9 | égalité |
| Respect du périmètre programme (MPSI+MP) | 8 | 9 | fable-xhigh |
| Complétude | 10 | 10 | égalité |
| Concision et clarté pédagogique | 8 | 8 | égalité |
| Qualité des commentaires du correcteur | 9 | 9 | égalité |

### Justifications par dimension

- **Exactitude mathématique** (égalité) — Les deux corrigés sont mathématiquement très solides. Q1a-1b: justification compacité/continuité correcte des deux côtés. Q2: argument (w,w) admissible + Cauchy-Schwarz correct des deux côtés. Q3b: calcul de dérivée et argument d'extremum corrects (A et B donnent φ'(0)=⟨u_l,u'_k⟩, cohérent). Q8b: décomposition projeté+double application 6b, correcte des deux. Q9b: A et B aboutissent à la même majoration via 4c; B introduit explicitement l'identité (⋆) réutilisée en 13a, ce qui est élégant et correct. Q13a sens réciproque: A construit u via V^⊥\V'^⊥ (correct mais demande de vérifier que w base de V', légèrement plus lourd); B passe par le cas d'égalité de 9b — les deux preuves sont valides. Q15: les deux construisent rotation dans W_k orthogonaux + retournement d'orientation; raisonnements corrects. Aucune erreur mathématique franche détectée dans l'un ou l'autre.
- **Fidélité au rapport du jury** (égalité) — Les deux corrigés citent fidèlement les statistiques (2272 copies, 8,06/20, écart-type 3,70, 6,59 pour internationaux, ~100 copies >14, 12 copies à 20/20) — B les reprend toutes explicitement, A en cite l'essentiel. Les commentaires par question reprennent fidèlement les formulations du rapport (1a 'borne atteinte', 3b 'dérivée sans réfléchir à l'utilisation', 7a 'matrice pas inversible', 10b 'cardinal pas toujours bien calculé', 14a 'argument de signe', 15 'p=d le plus accessible'). Aucune invention de remarque de jury détectée dans l'un ou l'autre. Traçabilité excellente des deux côtés.
- **Respect du périmètre programme (MPSI+MP)** (fable-xhigh) — Les deux restent dans le programme (compacité, Bolzano-Weierstrass, continuité des multilinéaires en dim finie, TVI, Gram-Schmidt, etc.). B est légèrement plus rigoureux dans le sourçage 'cours MPSI'/'cours MP' à chaque emploi (continuité des applications multilinéaires en dim finie explicitement rattachée au programme MP, déterminant triangulaire par blocs cité comme MPSI, polarisation pour l'isométrie 10c). A invoque aussi correctement les outils mais signale moins systématiquement le rattachement; rien de hors-programme chez l'un ni l'autre.
- **Complétude** (égalité) — Les deux corrigés traitent l'intégralité des questions (1 à 15, sous-questions comprises), y compris la partie IV peu réussie, avec une profondeur calibrée sur la difficulté. Q10a, 10c, 13a, 14b, 15 — les questions les moins traitées selon le jury — reçoivent un soin maximal dans les deux. Égalité parfaite sur ce critère.
- **Concision et clarté pédagogique** (égalité) — Les deux sont structurés identiquement (Stratégie / Rédaction / Commentaire), avec résultats encadrés ou mis en évidence et figures pertinentes. B encadre davantage les résultats finaux (boxed) et introduit des lemmes nommés réutilisables. A est tout aussi clair, avec un 'Lemme préliminaire' en Partie III bien posé. Densité argumentative comparable; pas de délayage notable chez l'un ou l'autre. Les deux ont une carte stratégique d'ouverture utile.
- **Qualité des commentaires du correcteur** (égalité) — Commentaires riches, fidèles et utiles des deux côtés. A souligne finement le rôle de l'indication 3d en Q15 et la place exacte du seuil p≤d-1. B fait de même et ajoute des mises en garde précises (Q10b: 'pas C(d,p)·p! ni d^p', Q14a 'ne pas oublier l'argument de signe', Q11 'trois lignes suffisent mais avec références'). Les deux exploitent bien les recommandations générales du rapport (citer les questions précédentes, rédiger les résultats élémentaires). Qualité équivalente.

## Erreurs critiques repérées

- *Aucune erreur critique signalée par le juge.*

## Questions discriminantes

- **QQ9b (inégalité de Cauchy-Schwarz pour Ω_p)** → fable-xhigh : B établit explicitement l'identité (⋆): |Ω_p(e)(e')| = vol_p(e)·vol_p(e')·det(Gram(u,u')), plus précise que l'inégalité demandée, et la réutilise de façon décisive en 13a. A donne une preuve correcte mais ne capitalise pas cette identité, rendant son 13a indépendant et un peu plus laborieux. Investissement structurel de B supérieur.
- **QQ13a (réciproque colinéarité ⇒ même sous-espace)** → égalité : Deux stratégies différentes mais toutes deux correctes et complètes. A construit explicitement un vecteur u dans V^⊥\V'^⊥ qui sépare Ω_p(e) et Ω_p(e') (preuve géométrique directe). B exploite le cas d'égalité dans 9b via l'identité (⋆) et 4c (preuve cumulative). Les deux sont valides et bien rédigées; aucun avantage net.
- **QQ15 (connexité par arcs ssi p≤d-1)** → égalité : Les deux fournissent la dichotomie complète: sens p=d via {±ω_0} et TVI, sens p≤d-1 via rotations simultanées dans les plans W_k orthogonaux (exploitation de l'indication 3d) plus retournement d'orientation utilisant V^⊥≠{0}. Constructions de chemins quasi identiques, justification de l'orthonormalité à chaque t correcte, rôle du seuil bien expliqué dans les deux.
- **QQ10a (décomposition de ω sur les Ω_p(e_α))** → égalité : Les deux donnent la justification combinatoire précise réclamée par le jury: lemme d'annulation déduit de la définition de l'énoncé, réindexation par réarrangement croissant (α,σ), identification de la somme intérieure avec Ω_p(e_α)(u). A utilise un lemme de détermination par densité de valeurs; B identifie directement la somme de Leibniz. Rigueur équivalente.
- **QQ7a (Ω_p(e')=det(M)Ω_p(e), M non inversible)** → fable-xhigh : B propose le calcul matriciel direct Gram(e',u)=M·Gram(e,u) puis multiplicativité du déterminant — méthode totalement insensible à la non-inversibilité de M, exactement le piège signalé par le jury. A passe par le développement multilinéaire/alterné (également correct et conforme au rapport), mais la voie de B est plus immédiate et plus sûre face au piège.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
