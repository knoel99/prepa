# CCINP MP — Informatique 2021 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre de la relecture

- Sujet lu en entier : `data/sources/annales/ccinp_mp_informatique_2021/sujet.txt` (563 lignes, 11 pages, trois parties indépendantes, **Q1–Q35**).
- Documents relus : `corrige-brut_ccinp_mp_informatique_2021.md` et `corrige-guide_ccinp_mp_informatique_2021.md` (répertoire `_lot/ccinp_mp_informatique_2021/`).
- **35/35 questions traitées** dans le brut et dans le guide, dans la numérotation exacte du sujet ; aucune question sautée.

## Vérifications mathématiques question par question

| Question | Point revérifié | Résultat |
|---|---|---|
| Q1–Q2 | Axiomes de la définition 1, puis quadruplets croisant deux classes | P non croisée ; Q croisée par (1,3,6,7) ; P1 partition croisée, P4 non croisée |
| Q3 | Bell(4)=15, seule {{1,3},{2,4}} croisée (quadruplet (1,2,3,4)) | 14 partitions listées, C4=14 |
| Q4 | Sémantique de `mystere` (tableau L, `A.index`, `not (False in L)`) | False, False, True, False |
| Q5–Q6 | `classe` par parcours des blocs ; contraposée de la déf. 3 sur les indices (A triée) | codes conformes à l'énoncé |
| Q7 | Lecture retenue : $C_n = D_{n+1}$ (et non $C_n = D_n + 1$, contredit par $n=0$ : $C_0=1$, $D_1=1$) ; bijection « ajouter x > max A dans la classe du minimum » ; non-croisement vérifié cas par cas (x ne peut être que d) | $C_n = D_{n+1}$ |
| Q8 | Cardinal du domaine de $\Phi_n$ : $\sum_i D_i C_{n+1-i}$, $D_i=C_{i-1}$, $k=i-1$ | $C_{n+1}=\sum_{k=0}^n C_k C_{n-k}$ |
| Q9 | Récurrence mémoïsée, $C_0=1$ | $C_0..C_4 = 1,1,2,5,14$ (Catalan) |
| Q10–Q11 | Interprétations témoins ; comptage des littéraux positifs | P1, P2, P4 satisfiables, P3 non ; Horn : P2, P3, P4 |
| Q12 | Propagations successives (x1), (¬x2), (x5) ; recoupement par évaluation : P ≡ (x3∨x4) une fois x1=V, x2=F, x5=V | $\Pi(P)=(x_3\vee x_4)$ |
| Q13–Q18 | Chaîne logique : sous-clause ⇒ Horn ; équivalence de satisfiabilité ; clause vide ; interprétation tout-à-F ; critère final | $P$ non satisfiable $\iff () \in \Pi(P)$ |
| Q19 | ABR de « fantastique », insertion par insertion, **égalités à droite** | arbre donné en bloc texte (f, a→droit de a, i, e à gauche de i, n, t, s, q, t, u) |
| Q20–Q23 | Traductions OCaml des définitions 16 et 18 | signatures conformes |
| Q22 | Figure 4 lue sur le rendu ASCII de l'extraction : s(y(l,v), e(s(t,◦), r(◦,e))) | préfixe = `sylvestre` |
| Q24 | Lemme « toutes les lettres < r ⇒ insertion à gauche », récurrence structurelle | $\circ\leftarrow w_T = T$ |
| Q25 | Réflexivité/symétrie/transitivité de la S-équivalence | relation d'équivalence |
| Q26 | Récurrence sur le nombre de nœuds ; cas r=b, r>b (c<r ou c≥r), r<b (a<r ou a≥r) | $T\leftarrow ac = T\leftarrow ca$ |
| Q27 | $T_0=\circ\leftarrow(f_1 b f_2)$ contient b ; Q26 puis insertion de f3 | ABR préservé par S-adjacence |
| Q28 | (a) A⊂Σ^n fini ; (b) première lettre invariante ; (c) indice maximal i0, paire (i0,i0+1) ; (d) positions ≥ r en suffixe ; (e) minimalité + échange (k,k+1), décompte \|N(a')\| = \|N(a)\|−1 | $w' = ruv$ S-équivalent à w |
| Q29 | Récurrence sur \|w\|, lemme de Q24, HR sur u et v, transport par préfixe/suffixe | $w \sim_S w_T$ |
| Q30 | Q27 pour (⇒), Q29+Q25 pour (⇐) | classes de S-équivalence = classes sylvestres |
| Q31 | 15 placements de `abba` dans 6 positions → 6 mots distincts, chacun revérifié (contient `abba` en sous-suite, complémentaire `ba`) | {ababba, abbaba, abbbaa, bababa, babbaa, baabba} |
| Q32–Q35 | Traductions OCaml ; cas ∅ vs {ε} pour shuffle_l ; formule admise Syl(T)=r·(Syl(Tg)⊔Syl(Td)) | signatures conformes, récursion bien fondée (chaque appel diminue le nombre total de mots) |

## Erreurs trouvées et corrigées pendant la rédaction/relecture

1. **Q13 (brut)** : un caractère de contrôle parasite (séquence d'échappement indue) s'était glissé dans la formule $\Pi(P)$ ; corrigé en `\Pi` et relu.
2. **Q28(e) (brut), Q14 et Q28(e) (guide)** : mots anglais parasites (« from », « by ») remplacés par « à partir de », « par ».
3. **Q7** : ambiguïté de l'énoncé « Cn = Dn+1 » tranchée après relecture : la lecture $C_n=D_{n+1}$ est la seule cohérente avec les conventions $C_0=1$ et $NC(\varnothing)=\{\varnothing\}$ ; la bijection est écrite avec ce sens.
4. Aucune erreur mathématique relevée après relecture des 35 solutions ; les calculs numériques (Q4, Q9, Q12, Q31) ont été refaits à la main.

## Limites de la source (figures)

- Les **figures 1 à 4** du sujet sont des images dans le PDF ; l'extraction texte (`sujet.txt`) n'en conserve qu'un rendu ASCII partiel.
- **Figure 4 (Q22)** : le rendu ASCII est lisible ; l'arbre a été reconstruit à partir de ce rendu et la lecture préfixe donne `sylvestre`. La réponse est donc déduite du texte, pas inventée.
- **Figures 1–3** : purement illustratives (représentations picturales des partitions P, Q, R, S et exemple d'arbre) ; aucune question ne porte dessus directement (Q19 construit l'arbre à la main).
- Il n'y a **pas de graphique à lire** dans ce sujet : aucune valeur numérique ne dépend d'une lecture d'image autre que la figure 4 ci-dessus.

## Cohérence de forme (contrat éditorial)

- En-têtes conformes (`· Corrigé` / `· Corrigé guidé`, avertissement en italique, ligne `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; pas de `meta.json` produit (hors périmètre demandé).
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guide ; questions en `### Q<n>` suivies de `#### Solution` dans les deux fichiers.
- Guide : au moins une indication `> [!INDICATION]` avant **chaque** `#### Solution` (1 à 3 indications graduées par question) ; blocs `> [!METHODE]` / `> [!PIEGE]` ajoutés seulement quand ils apportent quelque chose ; aucun bloc d'encadré dans le brut ; rappels de cours en tête de chaque partie.
- Tailles : brut ≈ 26,8 Ko, guide ≈ 34,8 Ko, soit un ratio ≈ **1,30 ≥ 1,2**.
- LaTeX : aucun `\begin{align}`, `\newcommand` ou TikZ ; une seule relation par bloc `$$…$$` ; pas de matrice (donc pas de `pmatrix` nécessaire) ; `$$` toujours par paires.
- UTF-8 sans emoji ; aucun caractère de contrôle (vérifié après correction du point 1 ci-dessus).

## Points de vigilance laissés au lecteur

- **Q34** : la récursion `shuffle_l [u] suite_m` termine car chaque appel récursif diminue strictement le nombre total de mots des deux listes (récursion structurelle acceptée par OCaml, chaque appel ayant au moins un argument strictement sous-terme) ; si l'on compile avec une version très stricte, on peut la réécrire avec une fonction auxiliaire locale — mais l'énoncé interdit les auxiliaires autres que les fonctions précédemment définies.
- **Q7** : le sens de l'égalité $C_n = D_{n+1}$ est une interprétation de l'énoncé (voir ci-dessus) ; la bijection écrite la justifie complètement.
- **Figure 4** : si le PDF original différait du rendu ASCII (alignement des feuilles), la réponse de Q22 pourrait changer ; le mot obtenu (`sylvestre`) est toutefois cohérent avec la structure lisible de la figure.
