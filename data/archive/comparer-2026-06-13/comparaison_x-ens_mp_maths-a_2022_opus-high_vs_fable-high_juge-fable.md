# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-fable-5 (effort high) — 2026-06-11T02:01:19*  
*Corrigé A = **opus-high**, Corrigé B = **fable-high** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : fable-high**  
- Score opus-high : **49** / Score fable-high : **52**

> Les deux corrigés sont d'excellente facture, complets, fidèles au rapport du jury et très proches sur les Parties I à III. Le départage se joue sur les questions les plus difficiles et sur le critère prioritaire d'exactitude. Le corrigé A est plus concis et impeccable sur 8b, mais sa preuve de la question 15 — la question phare du sujet — repose sur la connexité par arcs de SO(V), résultat hors des théorèmes du programme, invoqué sans démonstration ni signalement : telle quelle, la preuve publiée est incomplète, et A laisse aussi implicite l'existence d'une BON dans une orientation donnée (14b/15). Le corrigé B commet une erreur de signe locale en 8b (opérations élémentaires), facilement corrigible et sans incidence sur le résultat, mais reste intégralement au programme, prouve un lemme préliminaire mutualisé, justifie tous les points fins (orientation préservée par Gram-Schmidt, cardinal de I_p, construction explicite des chemins en 15) et signale explicitement sa seule allusion hors-programme. Une lacune structurelle sur la question la plus discriminante pèse plus lourd qu'un lapsus de signe localisé : le Corrigé B l'emporte.

## Notes par dimension

| Dimension | opus-high | fable-high | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 7 | 8 | fable-high |
| Fidélité au rapport du jury | 8 | 9 | fable-high |
| Respect du périmètre programme (MPSI+MP) | 7 | 9 | fable-high |
| Complétude | 9 | 9 | égalité |
| Concision et clarté pédagogique | 9 | 8 | opus-high |
| Qualité des commentaires du correcteur | 9 | 9 | égalité |

### Justifications par dimension

- **Exactitude mathématique** (fable-high) — Les deux corrigés sont globalement rigoureux et corrects sur les questions 1 à 14a (compacité bien invoquée en 1a, cas d'égalité de Cauchy-Schwarz en 2 et 4c, argument variationnel correct en 3b, expansion multilinéaire alternée en 7a sans hypothèse d'inversibilité, majoration via matrices orthogonales en 9b, combinatoire précise en 10a). Le corrigé A présente toutefois un trou structurel en Q15 : l'étape 2 invoque la connexité par arcs de SO(V) comme un fait acquis (« cours »), résultat vrai mais non démontré et non au programme, alors que B montre qu'on peut s'en passer entièrement (identification Ψ(V,C)=±Ω_p(u) plus chemin de retournement). Le corrigé B contient une erreur de signe locale en Q8b (opérations élémentaires écrites avec + au lieu de −, rendant fausse l'égalité intermédiaire ⟨e_i,e_1+w⟩=⟨e_i,n⟩), mais la méthode et le résultat final sont corrects et la correction est triviale. Le défaut de A est plus grave car il invalide la preuve de la question phare telle que rédigée.
- **Fidélité au rapport du jury** (fable-high) — Les deux corrigés citent fidèlement les statistiques (2272 copies, 8,06/20, écart-type 3,70, 6,59/20 internationaux, 12 copies à 20/20) et les remarques question par question sont toutes traçables dans le rapport (sondages effectués sur 1a, 2, 3b, 4a, 6b, 7a, 7b, 8b, 9b, 10b, 13a, 14b, 15 : conformes). Le corrigé A glisse une légère sur-attribution dans son bilan (« Le rapport confirme qu'une copie soignée sur les Parties I et II […] plaçait nettement au-dessus de la moyenne ») : c'est une inférence raisonnable mais présentée comme une affirmation du jury. B distingue honnêtement sa propre méthode de celle du rapport (8b) et ne prête au jury que ce qu'il a écrit.
- **Respect du périmètre programme (MPSI+MP)** (fable-high) — A utilise en Q15 la connexité par arcs de SO(V), résultat classique d'exercice mais absent des théorèmes du programme MP, sans le démontrer, sans le signaler comme admis et sans proposer la voie au programme — alors qu'une voie au programme existe (celle de B). Tout le reste de A est conforme (théorème spectral, bornes atteintes, continuité des applications multilinéaires en dimension finie, tous au programme). B reste intégralement dans le programme et signale explicitement comme culturel hors-programme sa seule allusion externe (opérateur de Hodge en 10c).
- **Complétude** (égalité) — Les deux corrigés traitent toutes les questions, avec une profondeur calibrée sur la difficulté constatée par le jury (soin particulier sur 2, 3b, 8b, 9b, 10a, 13a, 14b, 15). B ajoute un lemme préliminaire intégralement démontré (annulation sur famille liée, expansion det(M)) réutilisé en 7a, 7b, 8b, 10a, ce qui consolide la chaîne logique ; A compense par une preuve de 13a plus courte et conforme à la voie du rapport (égalité dans 9b puis 4c) et par la justification du basculement d'orientation. Sur l'ensemble, les deux couvertures sont équivalentes.
- **Concision et clarté pédagogique** (opus-high) — A est sensiblement plus compact à contenu quasi égal : chaque rédaction « de copie » va droit au but, les renvois aux questions antérieures sont systématiques et les résultats encadrés ((⋆) en tête de Partie IV). B est très clair et bien structuré (stratégie/rédaction/commentaire), mais plus long ; la longueur est généralement justifiée (lemme mutualisé, cas d'égalité détaillés) sans jamais délayer, ce qui limite l'écart. Aucun des deux ne noie l'argument.
- **Qualité des commentaires du correcteur** (égalité) — Les deux corrigés assortissent chaque question d'un commentaire fidèle au rapport, avec des mises en garde utiles et exactes (borne atteinte en 1a, admissibilité des couples tests en 4a, interdiction des arguments de matrice de passage en 7a, p≠dim E en 7b, transposée nécessaire en 6b). B ajoute quelques alertes concrètes supplémentaires (cardinal de I_p = C(d,p) et non C(d,p)·p!, Gram-Schmidt préserve l'orientation, points gagnables sur le seul cas p=d en 15) ; A balise bien la hiérarchie des questions discriminantes. Niveau équivalent.

## Erreurs critiques repérées

- **opus-high**, Q15 (étape 2) — Invocation de la connexité par arcs de SO(V) comme résultat de cours pour relier deux bases orthonormées de même orientation : ce résultat n'est pas un théorème du programme MP, n'est ni démontré ni signalé comme admis, et la preuve de la connexité par arcs de l'image pour p≤d−1 est donc incomplète telle que rédigée — d'autant qu'une démonstration entièrement au programme existe (réduction à ±Ω_p(u) via 13b, comme dans le corrigé B).
- **opus-high**, Q14b / 15 — L'existence d'une base orthonormée appartenant à une orientation donnée C_n est utilisée sans justification (le corrigé B la justifie en 13b : Gram-Schmidt a une matrice de passage triangulaire à diagonale strictement positive, donc préserve l'orientation). Lacune mineure, facilement réparable.
- **fable-high**, Q8b — Erreur de signe dans les opérations élémentaires : avec e_1 = n + w et w = Σλ_j e_j, l'opération écrite C_1 ← C_1 + Σλ_j C_j donne la colonne (⟨e_i, e_1+w⟩) = (⟨e_i, n+2w⟩), et non (⟨e_i,n⟩) comme affirmé ; il fallait C_1 ← C_1 − Σλ_j C_j (idem pour l'opération sur les lignes). L'égalité intermédiaire affichée est donc fausse en général, même si la structure de la preuve et la formule finale vol_p(e)=‖pr(e_1)‖vol_{p−1}(e_2^p) sont correctes.

## Questions discriminantes

- **Q2** → égalité : Les deux corrigés fournissent exactement les trois ingrédients exigés par le rapport (récurrence, argument montrant que le maximum vaut 1 via un vecteur unitaire de V∩V' orthogonal aux u_l, cas d'égalité de Cauchy-Schwarz), avec le même contrôle de dimension.
- **Q3b** → égalité : Même preuve dans les deux corrigés : vérification soigneuse de l'admissibilité de la perturbation u_k(t), maximalité en t=0 point intérieur, annulation de la dérivée donnant ⟨u_l,u'_k⟩=0 — précisément l'argument que le rapport dit avoir manqué dans les copies.
- **Q8b** → opus-high : A suit exactement la voie du rapport (décomposition e_1 = pr(e_1)+w, annulation alternée, Gram diagonale par blocs) sans faute ; B emploie une voie alternative recevable mais commet une erreur de signe dans les opérations élémentaires qui rend fausse une égalité intermédiaire affichée.
- **Q9b** → égalité : Les deux suivent la voie balisée par le rapport : cas lié via 7b, bases orthonormées b,b', réduction par 7a et 6b, puis passage aux familles optimales u,u' par matrices orthogonales et majoration |det Gram(u,u')|≤1 par 4b–4c. Rédactions équivalentes.
- **Q10a** → égalité : Deux approches correctes et complètes : A teste l'égalité sur tous les p-uplets de vecteurs de base avec gestion explicite des permutations ; B développe ω(u) par multilinéarité et exhibe la bijection (uplets injectifs)↔I_p×S_p. Les deux satisfont l'exigence de « justification combinatoire précise » du rapport.
- **Q13a** → égalité : Sens difficile traité par deux voies valides : A via le cas d'égalité de Cauchy-Schwarz ramené à l'égalité dans 9b puis 4c (exactement l'esprit « résultats des différentes parties » du rapport) ; B via une caractérisation autonome de V^⊥ par les zéros de Ω_p(e). Les deux preuves sont correctes et complètes.
- **Q14b** → égalité : Même démarche conforme au rapport dans les deux corrigés : extractions successives sur la sphère unité compacte de E, orthonormalité de la famille limite par continuité du produit scalaire, continuité de Ω_p (multilinéaire en dimension finie). B justifie en amont l'existence d'une BON dans l'orientation, point laissé implicite par A.
- **Q15** → fable-high : Le sens p=d est correct chez les deux. Pour p≤d−1, B donne une preuve complète et entièrement au programme (Ψ(V,C)=±Ω_p(u) via 13b, chemin de retournement avec n∈V^⊥, rotations explicites dans les plans W_k deux à deux orthogonaux de 3d, avec construction explicite de w_k). A repose sur la connexité par arcs de SO(V), affirmée sans preuve ni signalement : sa preuve est incomplète telle que publiée.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
