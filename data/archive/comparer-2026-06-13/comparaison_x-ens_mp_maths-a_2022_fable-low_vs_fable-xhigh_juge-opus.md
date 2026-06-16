# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T01:56:50*  
*Corrigé A = **fable-low**, Corrigé B = **fable-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-xhigh**  
- Score fable-low : **82** / Score fable-xhigh : **94**

> Les deux corrigés sont d'un excellent niveau : couverture complète des 15 questions, fidélité irréprochable au rapport du jury, respect strict du programme MP, et aucune erreur mathématique substantielle invalidant un résultat. Ils partagent largement la même stratégie de preuve. Le départage se joue sur la rigueur de rédaction et la propreté formelle : Corrigé B est constamment net, mieux structuré, et réutilise élégamment ses propres résultats (identité (★), continuité de Ω_p), tandis que Corrigé A, mathématiquement correct dans ses conclusions, contient plusieurs passages publiables défectueux — notamment une chaîne d'égalités incohérente en Q15 (placeholder « −… » présenté comme égalité) et une parenthèse erronée en 7b — ainsi qu'une gestion des signes décousue en Q15. Comme le critère prioritaire (exactitude) reste globalement satisfait par les deux, c'est la clarté pédagogique « de copie » et la solidité de présentation, attendues d'un corrigé de référence destiné à des élèves, qui font pencher la balance nettement en faveur de B.

## Notes par dimension

| Dimension | fable-low | fable-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 8 | 9 | fable-xhigh |
| Fidélité au rapport du jury | 9 | 9 | égalité |
| Respect du périmètre programme (MPSI+MP) | 9 | 9 | égalité |
| Complétude | 9 | 9 | égalité |
| Concision et clarté pédagogique | 6 | 9 | fable-xhigh |
| Qualité des commentaires du correcteur | 8 | 9 | fable-xhigh |

### Justifications par dimension

- **Exactitude mathématique** (fable-xhigh) — Les deux corrigés sont mathématiquement corrects sur l'ensemble des 15 questions (slerp en Q15, identité (★) en 9b, lemme V⊥=N(f) en 13a, etc. tous vérifiés exacts). Corrigé A présente toutefois en Q15 une chaîne d'égalités incohérente (numérateur « (sin s cos r + cos s sin r)² + sin²s sin²r − … » avec un placeholder « −… » présenté comme une égalité), et une parenthèse confuse en 7b (« colonne i nulle » incorrecte avant de retomber sur le bon argument). Le résultat final reste juste partout, mais ces passages publiables tels quels sont des défauts d'exactitude formelle absents chez B, dont les calculs (φ'(t), w_k, (★)) sont posés proprement.
- **Fidélité au rapport du jury** (égalité) — Les deux corrigés citent fidèlement les statistiques (2272 copies, 8,06/20 et 3,70 français, 6,59/20 internationaux, 12 copies à 20/20) et reprennent avec exactitude les mises en garde du rapport question par question (borne atteinte en 1a, p≠dim E en 7b, symétrie des rôles en 3d, vecteurs de norme 1 en 4a, justification combinatoire en 10a, p=d le plus accessible en 15, variante fermé/borné en 14b). Aucune remarque inventée détectée de part et d'autre.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Tous les outils mobilisés (compacité, Bolzano-Weierstrass, continuité des applications multilinéaires en dimension finie, théorème des bornes atteintes, caractérisation des isométries par image d'une BON, Gram-Schmidt, déterminant) relèvent du programme MPSI/MP. Aucun recours hors-programme dans l'un ou l'autre.
- **Complétude** (égalité) — Les deux corrigés traitent intégralement les questions 1 à 15, y compris la partie IV très peu abordée par les candidats, avec une profondeur calibrée sur la difficulté (13a, 14b, 15 développées en détail). Couverture équivalente.
- **Concision et clarté pédagogique** (fable-xhigh) — Corrigé B est constamment net, structuré, avec mise en évidence des résultats encadrés. Corrigé A souffre de passages délayés et confus : la discussion des signes en Q15 (« Quitte à remplacer simultanément u₁ par −u₁ … pour éviter cette complication, on procède plutôt ainsi … on absorbe les signes à la fin ») est une réflexion à voix haute impropre à un corrigé de référence, et la parenthèse de 7b est embrouillée. C'est la dimension la plus discriminante.
- **Qualité des commentaires du correcteur** (fable-xhigh) — Les deux jeux de commentaires sont utiles et fidèles. B est légèrement plus précis et systématique dans le renvoi aux points de barème (ex. cardinal binom(d,p) ≠ d^p en 10b, double application de 6b en 8b, argument de signe indispensable en 14a). A est bon mais ses commentaires accompagnent parfois une rédaction elle-même imprécise.

## Erreurs critiques repérées

- **fable-low**, Q15 — Chaîne d'égalités incohérente dans le calcul de ‖u_k(t)‖² : l'expression médiane « ((sin s cos r + cos s sin r)² + sin²s sin²r − …)/sin²θ_k » comporte un placeholder « −… » et est présentée comme égale aux deux membres voisins, ce qui est formellement faux. Le résultat final (=1, via l'identité correcte donnée juste après) reste exact, mais l'équation publiée telle quelle est défectueuse.
- **fable-low**, Q7b — Parenthèse explicative erronée/confuse : « det(M)=0 … c'est le déterminant d'une matrice dont la colonne i est nulle après opérations élémentaires » — l'argument de la colonne nulle est inexact (c'est la ligne i qui est combinaison des autres). Le corrigé retombe ensuite sur l'argument correct (ligne i combinaison linéaire ⇒ rang ≤ p−1), mais l'affirmation intermédiaire est fausse.

## Questions discriminantes

- **Q2** → égalité : Les deux suivent exactement le schéma attendu (récurrence, minoration du sup par 1 via un vecteur de V∩V', cas d'égalité de Cauchy-Schwarz). Rédactions équivalentes et correctes.
- **Q3b** → fable-xhigh : Question difficile signalée par le jury. Les deux fournissent l'argument d'extremum intérieur correct, mais B simplifie φ'(t)=(⟨u_l,u'_k⟩−t⟨u_k,u'_k⟩)/(1+t²)^{3/2} de façon limpide, là où A laisse une dérivée non simplifiée ; pédagogiquement B est supérieur.
- **Q7b** → fable-xhigh : Les deux respectent l'avertissement p≠dim E (BON de Vect(e)). A insère une parenthèse erronée sur « la colonne i nulle » ; B donne directement Gram(e',u)=M·Gram(e,u) puis det, sans aucune scorie.
- **Q9b** → fable-xhigh : Même architecture (cas dégénéré par 7b, bases orthonormées, retour à la partie I). B explicite et nomme l'identité (★) |Ω_p(e)(e')|=vol·vol·det(Gram(u,u')), investissement qui sera réutilisé proprement en 13a — choix structurellement plus efficace.
- **Q13a** → fable-xhigh : Implication réciproque « bien plus délicate » selon le jury. B la traite avec élégance via l'identité (★) de 9b et le cas d'égalité de 4c. A construit un lemme V⊥=N(f) correct mais plus lourd. Les deux sont justes ; B est plus économique et mieux relié au reste du sujet.
- **Q15** → fable-xhigh : B propose une preuve nette : relation d'équivalence, étape 1 (retournement d'orientation via w∈V⊥, justifiant le rôle de p≤d−1), étape 2 (rotation simultanée dans les W_k via w_k bien défini), chaîne ∼ explicite. A obtient le même résultat mais avec un calcul trigonométrique partiellement incohérent et une gestion des signes confuse.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
