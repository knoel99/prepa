# Revue — Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2018

Les deux corrigés comportent les **36 questions** du sujet (Q1–Q36, parties I à V), dans la numérotation exacte de l'énoncé. La source disponible est l'extraction textuelle `sujet.txt` du sujet (8 pages) ; aucune copie de candidat, correction de référence ou rapport de jury n'a été fourni. La relecture a été faite par relecture attentive du texte (pas d'exécution de code dans cette session).

## Lectures qui ne peuvent pas être achevées

| Élément | Contenu de l'image | Résultat conservé dans les corrigés |
|---|---|---|
| Figure 1 (exemples de particules) | Schéma des particules 1D/2D/3D | Redonnée en code dans l'énoncé (`p1`, `p2`, `p3`) : représentation `[position, vitesse]` de deux `np.ndarray`, utilisée telle quelle. |
| Figures 2 et 3 (placements 1D) | Exemples de placements de 5 particules ($R=0{,}5$, $L=10$) ; placement de Q7 | Q7 fournit les abscisses 1, 2,5 et 4 dans le texte : l'analyse du blocage (boucle infinie) est entièrement déductible du texte. Aucun placement visuel inventé. |
| Figure 4 (schéma de la base) | Diagramme relationnel SIMULATION / PARTICULE / REBOND | Entièrement décrit en liste dans le texte (tables, colonnes, clés primaires, signification de `RE_DIR`) : les requêtes SQL Q34–Q36 s'appuient uniquement sur cette description. |

Aucun résultat chiffré lu sur une figure n'a été inventé : il n'y a pas de lecture graphique dans ce sujet (les seules valeurs numériques, $R=1$, $L=10$, abscisses 1, 2,5, 4 de Q7, sont dans le texte).

## Points de vigilance contrôlés

- **Q7** : avec les centres 1, 2,5 et 4, $R=0{,}5$, $L=5$, les intervalles interdits $]0,2[$, $]1{,}5,3{,}5[$, $]3,5[$ recouvrent $[0{,}5\,;\,4{,}5]$ → tout tirage est rejeté → boucle infinie. Cohérent avec le rôle de la question (illustrer l'échec de la méthode par rejets) et avec Q9 (reprise à zéro).
- **Q12** : l'histogramme poolé n'est pas plat pour $N=2$ (trapèze, bords hauts : densité $\frac{7-x}{18}$ sur $[1,3]$, $\frac{2}{9}$ sur $[3,7]$, $\frac{x-3}{18}$ sur $[7,9]$, par somme des marginales des statistiques d'ordre) ; pour $N=5$, $\ell = L-2NR = 0$ → cinq pics exactement en 1, 3, 5, 7, 9. Vérifié par le calcul des densités conjointes ($2/\ell^2$ sur le triangle ordonné) et par la loi de Dirichlet des écarts.
- **Q15–Q16** : formules de l'énoncé évaluées en $m_1=m_2$ (échange des vitesses) et $m_1\ll m_2$, $v_2=0$ ($v_1'=-v_1$, rebond sur paroi = masse infinie). Cohérent avec Q18.
- **Q21** : $t=(\lvert\Delta x\rvert-2R)/\lvert\Delta v\rvert$ quand $\Delta x\cdot\Delta v<0$ ; test de cohérence avec l'équation $\lvert\Delta x+\Delta v\,t\rvert=2R$. OK.
- **Q22, Q26, Q27** : ordre décroissant (insertion avant le premier temps strictement inférieur) ; $N^2$ événements en 1D, insertions à coût $O(N^2)$ → `initCat` en $O(N^4)$ ; optimisation par tas (`heapq`) → $O(N^2\log N)$. Cohérent.
- **Q29–Q32** : `etape` avance toutes les particules de `e[1]` puis applique rebond/choc selon que `e[4]` vaut `None` ; `majCat` recale tous les temps de $-e[1]$, invalide les événements touchant `e[2]`/`e[3]` (y compris via `ev[3]`), recalcule par `ajout1p` ; la boucle dépile la fin de liste (temps le plus petit) et ignore les drapeaux `False` — ce qui neutralise les doublons de Q25 (Q32). Cohérent.
- **Q33** : discussion relatif/absolu conforme à l'analyse de précision ($u(t)\approx\varepsilon\,t$) et au fait que `majCat` parcourt déjà tout le catalogue (recalage sans surcoût asymptotique).
- **Q34–Q36** : requêtes conformes au schéma textuel (colonnes et clés relues dans l'énoncé) ; Q36 somme $2\times\texttt{PA\_M}\times\texttt{RE\_VP}$ par `RE_DIR` avec jointure sur `PARTICULE` ; unité signalée (grammes → g·m·s⁻¹).
- **Forme** : en-têtes conformes, `## Présentation du sujet` et `## Bilan` présents dans le brut et le guidé, `### Q<n>` + `#### Solution` pour chacune des 36 questions, `> [!INDICATION]` avant chaque solution du guidé, blocs ` ```python `/` ```sql `, pas de `\begin{align}`, `\newcommand` ni TikZ, une relation par bloc `$$…$$`, pas de méta.json.

## Conventions et contrôles

- Code Python conforme aux fonctions disponibles listées en fin de sujet (`np.random.rand`, `np.sqrt`, `np.sum`, `list.insert`, `list.pop`, etc.) ; bibliothèques `math`, `numpy`, `random` supposées importées comme indiqué.
- Les fonctions définies dans les questions précédentes (`tr`, `tc`, `ajoutEv`, `ajout1p`, `vol`, `rebond`, `choc`) sont réutilisées par nom, comme autorisé par l'énoncé.
- Dans le guidé, une coquille introduite lors de la rédaction dans la solution de Q24 (nom de variable `catalogule`) a été corrigée en `catalogue` lors de la relecture.
- Aucune erreur majeure ou mineure subsistante identifiée dans les résultats déductibles du texte.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
