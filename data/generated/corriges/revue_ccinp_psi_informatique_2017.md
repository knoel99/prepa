# Revue — CCINP PSI Informatique 2017 (ccinp_psi_informatique_2017)

Relecture des deux corrigés produits à partir de `data/sources/annales/ccinp_psi_informatique_2017/sujet.txt`, lu en entier (15 pages de texte + 2 pages d'annexes, 19 questions).

## Fichiers relus

- `data/generated/corriges/_lot/ccinp_psi_informatique_2017/corrige-brut_ccinp_psi_informatique_2017.md`
- `data/generated/corriges/_lot/ccinp_psi_informatique_2017/corrige-guide_ccinp_psi_informatique_2017.md`

## Vérifications par question

| Q | Contrôle effectué | Résultat |
|---|---|---|
| Q1 | Jointure COMPTAGES–STATIONS sur `id_station`, filtre `nom = 'M8B'`, projection des 5 attributs (id comptage, date, voie, q_exp, v_exp) | conforme |
| Q2 | `GROUP BY date` + `SUM(q_exp)` sur COMPTAGES_M8B (3 voies synchronisées) | conforme |
| Q3 | `c_exp = q_exp / v_exp` terme à terme (vecteurs numpy), `plot(c_exp, q_exp, "o")` ; unités veh/km | conforme |
| Q4 | boucle `while` : `v_exp[j] = v_exp[j-1]` puis `j = j-1` → proposition 2 (tri par insertion) ; complexité $O(n)$ au mieux, $O(n^2)$ au pire ; pertinence discutée | conforme |
| Q5 | médiane 30 km/h < 40 km/h → situation congestionnée (seuil fluide : 80 km/h) | conforme |
| Q6 | dimensions de C : $(T_{emps}/dt + 1) \times (L_a/dx + 1)$ ; remarque sur la colonne $x=L_a$ identifiée à $x=0$ (périodicité) | conforme |
| Q7 | `Q = v_max * C_ligne * (1 - C_ligne / c_max)` vectorisé ; unités veh/s | conforme |
| Q8 | spec `diagramme(v_max, c_max, C, i)` + unités SI + conversion veh/h–veh/km ; parabole, $q_{max} = v_{max}c_{max}/4$ en $c_{max}/2$ ; allure indépendante de $t_i$ | conforme |
| Q9 | spec de `C_depart(dx, d1, d2, c1, c2, C)` ; $C_{0,j} = c_2$ pour $j_1 \le j < j_2$ avec $j_1 = d_1/dx$, $j_2 = d_2/dx$ (division entière), $c_1$ ailleurs | conforme |
| Q10 | Euler avant ×2 → $C_{i+1,j} = C_{i,j} - \frac{dt}{dx}(Q_{j+1}-Q_j)$ → proposition 2 (dérivation refaite) | conforme |
| Q11 | code `resolution` : boucle temps, `Q = debit(...)` à chaque instant, modulo `(j+1) % nb_x` pour la périodicité | conforme |
| Q12 | stencils : Euler avant → flèches de $C_{i,j}$ et $C_{i,j+1}$ ; Euler arrière → de $C_{i,j}$ et $C_{i,j-1}$ | conforme |
| Q13 | signe de $dq/dc = v_{max}(1-2c/c_{max})$ ; cas 1 ($c < c_{max}/2$) → Euler arrière, cas 2 ($c > c_{max}/2$) → Euler avant (upwind) ; cohérence avec figures 5 et 6 | conforme |
| Q14 | Lax-Friedrichs : $C_{i+1,j} = \frac{C_{i,j-1}+C_{i,j+1}}{2} - \frac{dt}{2dx}(Q_{j+1}-Q_{j-1})$ ; code cohérent, périodicité par modulo | conforme |
| Q15 | seule la loi $q(c)$ change : remplacer `debit(...)` par `a0 + a1*C + a2*C**2 + a3*C**3`, coefficients de `regression(q_exp, c_exp)` | conforme |
| Q16 | 130 km/h = 36,1 m/s ; × 1,2 s = 43,3 m ; / 7,5 m = 5,78 → arrondi supérieur $v_{max} = 6$ cellules/pas | conforme |
| Q17 | `maj` : étapes 1–3 (min(v+1, vmax), min(v, d−1), rand()<p → max(v−1,0)), cellules occupées seules traitées | conforme |
| Q18 | `deplacement` : remise à zéro de la ligne i+1, `j_new = (j+v) % nb_cellules`, écriture de 1 et v, mise à jour simultanée | conforme |
| Q19 | amas persistants de points noirs = embouteillage fantôme ; paramètres de calage : $c_0$, $p$, $v_{max}$, pas_x, pas_t, $L_a$, `Temps` | conforme |

## Erreurs trouvées et corrections apportées

- **Erreurs majeures : 0.** Aucune question sautée (19/19 traitées dans le brut et dans le guide), aucun contresens relu.
- **Remarques mineures** (précisions ajoutées dans les corrigés, pas des erreurs de fond) :
  - Q4 : `v_exp[nbmesures//2]` ne renvoie la médiane usuelle (moyenne des deux valeurs centrales) que si `nbmesures` est impair — précisé dans la solution ;
  - Q6 : la dimension de C est donnée avec $L_a/dx + 1$ colonnes, avec la remarque que la périodicité identifie $x = L_a$ à $x = 0$ (on peut n'en stocker que $L_a/dx$) — les deux conventions sont ainsi couvertes ;
  - Q9 : convention de bord précisée ($j_1 \le j < j_2$) ;
  - Q8 : conversions d'unités précisées pour comparer au nuage expérimental (veh/h ↔ veh/s, veh/km ↔ veh/m).
- Cohérence interne vérifiée entre Q10 (récurrence) et les codes de Q11/Q14, et entre Q17/Q18 (mise à jour simultanée, modulo périodique, anti-collision $v \le d-1$).

## Limites de la source (figures illisibles)

Le sujet extrait en texte contient les légendes des figures mais pas leur contenu graphique (figures 1, 2, 3, 5, 6, 7, 8, 9, 10). Conséquences :

- **Q12** : la grille de la figure 3 et les flèches sont décrites en texte à partir de la relation de récurrence (Q10), sans inventer de schéma graphique ;
- **Q19** : l'interprétation des figures 9 et 10 s'appuie uniquement sur le texte de l'énoncé (« les points noirs correspondent aux valeurs 1 du tableau », « mieux visualiser la formation d'embouteillages ») et sur le comportement connu du modèle NaSch ;
- **Q8** : l'allure du diagramme fondamental est déduite de la formule de Greenshields (2), pas d'une figure.

Aucune valeur numérique provenant d'une figure illisible n'a été inventée.

## Conformité de forme

- En-têtes exacts : `# CCINP PSI — Informatique 2017 · Corrigé` (brut) et `· Corrigé guidé` (guide), suivis de l'avertissement en italique et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` ;
- sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guide ; épreuve à questions traitée en `### Q1` … `### Q19` avec `#### Solution` pour chacune ;
- guide : `> [!INDICATION]` avant chaque solution (1 à 2 par question), blocs `[!METHODE]`/`[!PIEGE]`, compléments de cours par partie ; taille du guide ≈ 31 Ko pour ≈ 19 Ko de brut, soit un ratio ≈ 1,66 ≥ 1,2 ;
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, pas de TikZ ; pas de matrice (donc pas de `pmatrix` nécessaire) ; `$$` par paires et **une seule relation par bloc** `$$…$$` ; aucun caractère de contrôle dans les fichiers ;
- codes en blocs ` ```sql ` et ` ```python ` ; exactement trois fichiers écrits dans `data/generated/corriges/_lot/ccinp_psi_informatique_2017/`, aucun `meta.json`.
