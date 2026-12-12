# CCINP MP — Informatique 2019 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre de la relecture

- Sujet lu en entier : `data/sources/annales/ccinp_mp_informatique_2019/sujet.txt` (445 lignes, 8 pages, trois parties indépendantes, **Q1–Q37**).
- Documents relus : `corrige-brut_ccinp_mp_informatique_2019.md` et `corrige-guide_ccinp_mp_informatique_2019.md` (répertoire `_lot/ccinp_mp_informatique_2019/`).
- **37/37 questions traitées** dans le brut et dans le guide, dans la numérotation exacte du sujet ; aucune question sautée. Pas de `meta.json` produit (hors périmètre demandé).

## Vérifications mathématiques question par question

| Question | Point revérifié | Résultat |
|---|---|---|
| Q1 | Inversions de $\sigma = 140253$ listées couple par couple | $\{(0,2),(1,2),(1,3),(1,5),(4,5)\}$, $\mathrm{inv} = 5$ |
| Q2 | Bornes des boucles de l'algorithme 1 (`range` à stop exclu) | `range(n-1, 0, -1)` et `range(n-1, n-i-1, -1)` |
| Q3 | Effet d'un échange adjacent : paire $(j-1,j)$ + paires avec $k$ extérieur | exactement une inversion de moins |
| Q4 | Comptage des échanges = inv (Q3 + liste triée à 0 inversion) | `nombre_inversions` sur copie de L |
| Q5 | Table d'inversions de 140253 ; somme des $\alpha_i$ | $(1,3,0,0,1,0)$, somme 5 = inv (cohérent Q1) |
| Q6 | $\alpha_i \leq n-1-i$ (cardinal d'une partie de $\{i+1,\dots,n-1\}$) | $\mathrm{Tab}_\sigma \in E_n$ |
| Q7 | Valeurs $< \sigma_0$ parmi les $\sigma_j$, $j \geq 1$ | $\sigma_0 = \mathrm{Tab}_\sigma[0]$ |
| Q8 | Injectivité par reconstruction (élément d'indice $\alpha_i$ des valeurs restantes) + $|E_n| = n! = |S_n|$ | Tab bijective |
| Q9 | Double boucle $j > i$ | code conforme, $O(n^2)$, test `[1,4,0,2,5,3]` → `[1,3,0,0,1,0]` |
| Q10 | Liste triée des valeurs disponibles + `pop(L[i])` | aller-retour Q9/Q10 vérifié sur l'exemple |
| Q11 | $uu \in a^*b^*$ : $u$ sans facteur $ba$, puis $u = a^p b^q$ | $\sqrt{a^*b^*} = a^* \cup b^*$ |
| Q12 | $uu \in b^*a^*b^*$ : $u$ sans facteur $aba$, puis $u = b^i a^j b^k$ | $\sqrt{b^*a^*b^*} = a^* \cup b^*$ |
| Q13 | Définition 8 : mêmes transitions, initial 3, final $\{1\}$ | $A_{3,\{1\}} = (Q,\Sigma,3,\{1\},\delta)$ (méthode, independent du graphe) |
| Q14 | Linéarisé $a_1(a_2+b_1a_3^*b_2)^*b_3a_4^*$ ; Init/Der/Trans ; G à 8 états | Init $=\{a_1\}$, Der $=\{b_3,a_4\}$, 14 couples Trans, table de G donnée |
| Q15 | Chaque état de G a des étiquettes sortantes distinctes | G déjà déterministe, déterminisé = G |
| Q16 | $\delta^*(q_0,uu) = \delta^*(\delta^*(q_0,u),u)$, $q = \delta^*(q_0,u)$ | $u \in \sqrt{L} \iff \exists q,\ u \in L_{q_0,\{q\}} \cap L_{q,F}$ |
| Q17 | Union finie sur $Q$ d'intersections de rationnels (théorème 1 + déf. 5) | $\sqrt{L}$ rationnel |
| Q18 | $uu = vv$ avec $v \in L$ implique $|u|=|v|$ puis $u=v$ | $\sqrt{L^2} \subset L$ |
| Q19–Q20 | Récursions `longueur`, `sous_liste` (deux compteurs) | signatures conformes |
| Q21 | Recherche de facteurs $xx$ dans les 4 mots | oui, non, oui (abab), non |
| Q22 | 4 premières lettres sur 2 lettres : doublon ou alternance | répétition dès que $\|w\| \geq 4$ |
| Q23–Q24 | `estCarre` par comparaison des deux moitiés ; coût | au plus $\lfloor n/2 \rfloor$ comparaisons, $O(n)$ |
| Q25 | Fenêtres glissantes de longueur $2m$ | code conforme |
| Q26 | $2\|x\| = \|xx\| \leq n$ | $\|x\| \leq \lfloor n/2 \rfloor$ |
| Q27 | Boucle sur $m = 1$ à $\lfloor n/2 \rfloor$ (division entière OCaml) | `contientRepetition` conforme |
| Q28 | $\sum_m m(n-2m+1) \sim n^3/24$ | $O(n^3)$ comparaisons de caractères |
| Q29 | Comparaison lettre à lettre de `abababaa` et `ababaaa` | lcp = `ababa` (5) |
| Q30 | Lemme des carrés centrés, sens direct ($i = \|u\|-\|w\|$, lcp $\geq \|w''\|$, lcs $\geq \|w'\|$) et réciproque (cas $b \geq m$ et $b < m$) | équivalence démontrée |
| Q31 | Tables recalculées lettre à lettre | $\mathrm{pref}_u = [6,1,0,0,0,1]$, $\mathrm{pref}_{u,v} = [1,3,0,0,0,1]$ |
| Q32 | Déroulé de l'algorithme 2 sur `aaabaaabaaab` (motif `aaab`, période 4) | table $(f,g,\mathrm{pref}[i])$ complète, pref $= [12,2,1,0,8,2,1,0,4,2,1,0]$ (cohérent avec la périodicité) |
| Q33 | lcs = lcp après renversement ; algorithme 2 sur `rev(u)` puis retournement | $\mathrm{suff}_u[i] = \mathrm{pref}_{\mathrm{rev}(u)}[n-1-i]$ |
| Q34–Q35 | Condition de Q30 traduite en $\mathrm{suff}_u[i-1] + \mathrm{pref}_{u,v}[i] \geq \|u\|-i$ | algorithme linéaire, $O(\|u\|)$ comparaisons |
| Q36–Q37 | Diviser pour régner + carrés centrés sur la coupe ; $T(n) = 2T(n/2) + O(n)$ | Main-Lorentz correct, $O(n \log n)$ |

## Erreurs trouvées et corrigées pendant la rédaction/relecture

1. **Guide, indication de Q1** : deux caractères parasites (sinogrammes) s'étaient glissés dans la phrase « dresser la liste des couples… » ; corrigés, relecture du fichier effectuée.
2. **Décodage de la source** : l'extraction texte du sujet contient des caractères de contrôle à la place des symboles $*$, $\sqrt{\phantom{L}}$, $\cap$, $\subset$, $\lfloor\ \rfloor$ (occurrences dans les définitions 5–7, Q16–Q18, Q26, III.1). Décodage retenu et cohérent avec le contexte : étoile de Kleene, racine carrée, intersection, inclusion, partie entière. Aucun caractère de contrôle n'a été recopié dans les corrigés publiés.
3. **Q30** : la définition 13 des carrés centrés, telle qu'extraite, est ambiguë ; la démonstration retenue utilise la formulation équivalente « carré $xx$ chevauchant la frontière, $u = u'ww'$, $v = w''v''$, $w = w'w''$ », qui redonne exactement la condition lcp/lcs de l'énoncé (choix $i = |u| - |w|$ au sens direct).
4. Aucun calcul numérique à risque dans ce sujet (pas de lecture graphique) ; les seuls résultats chiffrés (Q1, Q5, Q29, Q31, Q32) ont été recomptés à la main et se recoupent (somme des $\alpha_i$ = inv en Q5, périodicité 4 en Q32).

## Limites de la source (figures)

- Le **graphe de l'automate $A$ de la partie II** (page 4 du sujet) est illisible dans l'extraction texte (positions des états 0–3 et étiquettes partiellement lisibles). Seule **Q13** s'appuie sur ce graphe, et sa réponse — prendre le même graphe, état initial 3, état final $\{1\}$ — est donnée par la définition 8 et ne dépend pas des transitions exactes. Aucune autre question de la partie II n'utilise $A$. Rien n'a été inventé : aucune table de transitions de $A$ n'est reproduite dans les corrigés.
- Il n'y a **aucun autre graphique à lire** dans le sujet (pas de courbes, abaques ou schémas numériques) : toutes les autres questions sont déductibles du texte seul.

## Cohérence de forme (contrat éditorial)

- En-têtes conformes (`# CCINP MP — Informatique 2019 · Corrigé` / `· Corrigé guidé`, avertissement en italique, ligne `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; pas de `meta.json` (hors périmètre demandé).
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guide ; parties en `## Partie …`, questions en `### Q<n>` suivies de `#### Solution` dans les deux fichiers.
- Guide : au moins une indication `> [!INDICATION]` avant **chaque** `#### Solution` (1 à 3 indications graduées par question, aucune ne donne le résultat) ; blocs `> [!METHODE]` / `> [!PIEGE]` ajoutés seulement quand ils apportent quelque chose ; compléments de cours en fin de partie ; aucun bloc d'encadré dans le brut.
- Tailles : brut = 26 345 o (≈ 25,7 Ko, 497 lignes), guide = 36 235 o (≈ 35,4 Ko, 637 lignes), ratio ≈ **1,38 ≥ 1,2**.
- LaTeX : aucun `\begin{align}`, `\newcommand` ou TikZ ; aucune matrice (pas de `pmatrix` nécessaire) ; `$$` toujours par paires et **une seule relation par bloc** (pas de virgules ni `\quad` entre relations sur une même ligne) ; `$…$` en ligne sinon.
- UTF-8 sans emoji ; aucun caractère de contrôle (vérifié après la correction du point 1 ci-dessus).

## Points de vigilance laissés au lecteur

- **Q13** : si le PDF original de l'automate $A$ est consulté, le graphe de $A_{3,\{1\}}$ s'en déduit mécaniquement (initial 3, final 1) ; les transitions exactes de $A$ ne servent à aucune autre question.
- **Q30** : la preuve suit la définition 13 des carrés centrés via la formulation « carré chevauchant la frontière » ; le choix $i = |u| - |w|$ au sens direct est le point clé.
- **Q32** : le déroulé dépend de la branche « sinon » quand $i < g$ et $\mathrm{pref}[i-f] = g-i$ ; le tableau final est cohérent avec la période 4 du mot `aaabaaabaaab`.
- **Q24/Q28** : les complexités demandées ne comptent que les **comparaisons de lettres/caractères**, pas les opérations structurelles de parcours de listes.
