# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T01:56:26*  
*Corrigé A = **opus-medium**, Corrigé B = **opus-xhigh** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : opus-xhigh**  
- Score opus-medium : **57** / Score opus-xhigh : **59**

> Deux corrigés de très haut niveau, tous deux mathématiquement exacts sur l'intégralité du sujet, fidèles au rapport du jury et strictement dans le périmètre du programme MP. Aucune erreur mathématique critique n'a été détectée dans l'un comme dans l'autre, ce qui les place très près l'un de l'autre. Le départage se joue sur la rigueur de rédaction des questions les plus discriminantes : le Corrigé B l'emporte de justesse grâce à un lemme de détermination explicite en Partie III (10a/10b/11), à une preuve de la réciproque de 13a entièrement auto-suffisante et élémentaire (construction explicite d'un vecteur séparateur, là où A recourt à un argument d'invariance plus indirect), et à un traitement légèrement plus complet du signe d'orientation en 14a. Le Corrigé A reste excellent, parfois plus concis, mais ses arguments en 10a et 13a, quoique corrects, sont présentés de façon un peu moins étanche. Pour une publication destinée à des élèves, la self-suffisance et la rigueur de B en font le meilleur choix, à une faible marge.

## Notes par dimension

| Dimension | opus-medium | opus-xhigh | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 10 | opus-xhigh |
| Fidélité au rapport du jury | 10 | 10 | égalité |
| Respect du périmètre programme (MPSI+MP) | 10 | 10 | égalité |
| Complétude | 9 | 10 | opus-xhigh |
| Concision et clarté pédagogique | 9 | 9 | égalité |
| Qualité des commentaires du correcteur | 10 | 10 | égalité |

### Justifications par dimension

- **Exactitude mathématique** (opus-xhigh) — Les deux corrigés sont mathématiquement corrects sur la totalité des 15 questions ; je n'ai détecté aucune erreur de démonstration ni hypothèse oubliée dans l'un comme dans l'autre. La différence est de pur degré de rigueur. En 10a, A se contente d'un argument verbal (« elles valent toutes deux ε×valeur en le β croissant ») là où B établit un lemme propre de détermination (η nulle sur tous les e_β ⇒ η=0) qui rend la preuve totalement étanche. En 13a (sens réciproque), A passe par un argument d'invariance du |det Gram(b,b')| renvoyant aux bases principales de la Partie I (correct mais indirect, le lecteur doit accepter « au signe près »), tandis que B donne une construction explicite et auto-suffisante d'un u séparant Ω_p(e) et Ω_p(e'). Les calculs critiques (φ'(0)=B en 3b, Gram(e^(1))=M·Gram·tM en 8b, Gram(e,e)=tP·P en 9a, det Gram(u,u')=∏cos θ_k en 4b) sont exacts des deux côtés.
- **Fidélité au rapport du jury** (égalité) — Les deux corrigés tracent fidèlement les statistiques (8,06/20, écart-type 3,70, une centaine de copies >14, douze 20/20) et les attribuent correctement aux candidats français. Toutes les mises en garde (« borne supérieure non justifiée atteinte » en 1a, « dérivée calculée sans réfléchir à son usage » en 3b, « symétrie du produit scalaire insuffisante, utiliser det A=det tA » en 6b, « p≠n » en 7b, « cardinal de I_p mal calculé » en 10b, méthode d'extraction diagonale en 14b, « p=d partie la plus accessible » en 15) sont traçables dans le rapport et reprises sans invention. Aucune affirmation de jury fabriquée.
- **Respect du périmètre programme (MPSI+MP)** (égalité) — Tous les outils mobilisés relèvent du programme MP : compacité par Bolzano-Weierstrass, théorème des bornes atteintes, équivalence des normes et fermé borné en dimension finie, continuité des applications multilinéaires/polynomiales, connexité par arcs et TVI, Gram définie positive, algèbre multilinéaire alternée. Aucun recours hors-programme (pas de Borel-Lebesgue, pas de notion d'espace métrique abstraite). Les deux corrigés sont irréprochables sur ce point.
- **Complétude** (opus-xhigh) — Les deux traitent l'intégralité des 15 questions avec un soin renforcé sur les questions peu réussies (13a, 14a, 14b, 15). B est marginalement plus complet : sa preuve de 13a est entièrement auto-portée (construction de u via V^⊥∖V'^⊥), son lemme préliminaire de la Partie III sert proprement 10a/10b/11, et son traitement de 14a explicite le détail du signe pour conclure C=C'. A est tout aussi exhaustif mais s'appuie davantage sur des renvois à des résultats antérieurs présentés de façon condensée.
- **Concision et clarté pédagogique** (égalité) — Structure identique et excellente dans les deux : en-tête thématique, carte stratégique (statistiques, questions discriminantes, pièges, ordre conseillé), puis pour chaque question un triptyque Stratégie/Rédaction/Commentaire. B est ponctuellement un peu plus long (lemmes explicites, figures décrites) mais cette verbosité sert la clarté. A est légèrement plus dense. Équilibre globalement équivalent ; chaque phrase porte un argument.
- **Qualité des commentaires du correcteur** (égalité) — Les commentaires des deux corrigés sont utiles, ciblés sur les erreurs réelles relevées par le jury, et systématiquement raccordés à une recommandation méthodologique (citer explicitement les questions précédentes, justifier que le sup est atteint, ne pas confondre p et d, expliciter f et g, etc.). Aucun commentaire fantaisiste ; tous renvoient à une remarque traçable du rapport.

## Erreurs critiques repérées

- *Aucune erreur critique signalée par le juge.*

## Questions discriminantes

- **Q2** → égalité : Les deux exhibent un couple diagonal (w,w) dans V∩V′ réalisant la valeur 1, majorent par Cauchy-Schwarz et concluent par le cas d'égalité — exactement les trois ingrédients réclamés par le rapport. B rappelle explicitement l'identité ‖a−a′‖²=2−2⟨a,a′⟩ pour le cas d'égalité, A l'invoque ; rédactions équivalentes et correctes.
- **Q3b** → égalité : Argument identique et exact : déformation admissible u_k(t)=(u_k+t u_l)/√(1+t²), maximalité en t=0, φ'(0)=⟨u_l,u_k′⟩=0. Le calcul de la dérivée est mené correctement dans les deux cas.
- **Q10a** → opus-xhigh : B isole un lemme de détermination (une forme alternée nulle sur tous les e_β est nulle) avec réindexation croissante explicite et signe ε(σ), puis conclut proprement. A donne le même contenu mais sous forme verbale moins étanche. La rigueur combinatoire demandée par le rapport est mieux servie par B.
- **Q13a** → opus-xhigh : Sens direct identique (conséquence de 7a). Pour la réciproque (signalée comme la difficulté majeure), B construit explicitement un vecteur u séparant Ω_p(e) et Ω_p(e′) à partir de u_1∈V^⊥∖V'^⊥, preuve auto-suffisante et élémentaire. A passe par l'invariance de |det Gram(b,b′)| et le cas d'égalité de 4c : correct mais plus indirect et exigeant pour le lecteur.
- **Q15** → égalité : Les deux donnent le même schéma : cas p=d réduit à {±ω_0} (non connexe par TVI/argument de signe), et pour p≤d−1 concaténation d'un retournement d'orientation (vecteur de V^⊥, possible car p≤d−1) et d'un chemin de rotations simultanées dans les plans orthogonaux W_k de 3d. Tous deux soulignent correctement le rôle de ⟨u_k,u_k′⟩≥0. Traitements équivalents et complets.
- **Q14b** → égalité : Critère séquentiel avec extraction diagonale sur les ONB e^(n) via la compacité de la sphère de E, continuité de Ω_p (coordonnées polynomiales), puis fermé+borné en dimension finie. Les deux suivent fidèlement la méthode du rapport et sont corrects.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
