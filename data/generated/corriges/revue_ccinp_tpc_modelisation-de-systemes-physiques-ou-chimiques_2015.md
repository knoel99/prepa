# Revue — ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2015

Relecture du corrigé rédigé par IA (brut + guidé) pour l'épreuve CCINP TPC « Modélisation de systèmes
physiques ou chimiques », session 2015 (TPCMO06). Pas de copie IA source dans ce lot : la revue documente
ici la lecture de la source, les vérifications refaites et les limites, conformément à `docs/CORRIGES.md`.

## 1. Sources et périmètre

- `data/sources/annales/ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2015/sujet.txt` : lu en
  entier (12 pages, code TPCMO06, durée 4 h, calculatrices interdites, langage Python ou Scilab au choix,
  annexes A Scilab, B numpy, C matplotlib.pyplot).
- Sujet : « Simulation numérique du transfert thermique dans un mur en régime transitoire » — deux parties
  indépendantes, 46 questions comptées (I.A.1 à II.C.3.b, sous-questions comprises).
- Épreuve à questions → gabarit `### Q<n>` + `#### Solution` dans les deux corrigés ; sections
  `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé. Aucun bloc `[!INDICATION]`
  dans le brut ; indications graduées avant chaque solution dans le guidé. Pas de `meta.json` (consigne
  explicite de ce lot).

## 2. Questions traitées

Les 46 questions sont traitées dans l'ordre, avec la numérotation du sujet entre parenthèses :
Partie I (Q1–Q6 : I.A.1, I.A.2, I.B.1, I.C.1, I.C.2, I.C.3) ; Partie II (Q7–Q8 : II.A.1–II.A.2 ;
Q9–Q10 : II.B.1.a–b ; Q11–Q19 : II.B.2.a–i ; Q20–Q27 : II.B.2.j.(i)–(viii) ; Q28–Q31 : II.B.3.a–d.(i) ;
Q32–Q38 : II.B.3.e.(i)–(vii) ; Q39–Q46 : II.C.1.a–e, II.C.2.a, II.C.3.a–b). Langage retenu : **Python**
(numpy/matplotlib), conformément au choix annoncé en début de copie. Aucune question sautée.

## 3. Vérifications refaites (indépendantes)

- **Q7** : $\alpha = \lambda/(\rho C_p) = 1{,}67/(2\,350 \times 1\,200) = 5{,}922\times10^{-7}\ \mathrm{m^2\cdot s^{-1}}$ ✓
- **Q8** : $a = (30-20)/0{,}40 = 25\ ^\circ\mathrm{C/m}$, $b = 20\ ^\circ\mathrm{C}$ ; cohérence $T(e,0) = 25\times0{,}40+20 = 30 = T_{ext1}$ ✓
- **Q9/Q43** : $\Delta x = 0{,}40/61 = 6{,}557\times10^{-3}\ \mathrm{m}$ ;
  $r = \alpha\Delta t/\Delta x^2 = 5{,}922\times10^{-7}\times2{,}7/(6{,}557\times10^{-3})^2 = 3{,}72\times10^{-2} \le 1/2$ ✓
  (schéma explicite stable avec les valeurs imposées).
- **Q11–Q12** : somme des deux DL à l'ordre 3 → dérivée seconde centrée, erreur $O(\Delta x^2)$ (mieux que le
  $O(\Delta x)$ demandé) ✓
- **Q17–Q18** : réarrangement $\frac{T_i^{k+1}-T_i^k}{\Delta t} = \alpha\frac{T_{i+1}^k-2T_i^k+T_{i-1}^k}{\Delta x^2}$
  → $T_i^{k+1} = rT_{i-1}^k + (1-2r)T_i^k + rT_{i+1}^k$ avec $r = \alpha\Delta t/\Delta x^2$ ✓ (cohérent avec la
  formule (2) de l'énoncé).
- **Q28–Q30** : schéma implicite réarrangé en $-rT_{i-1}^{k+1}+(1+2r)T_i^{k+1}-rT_{i+1}^{k+1} = T_i^k$ ✓ ;
  pour $i=1$ et $i=N$, les termes de bord $rT_{int}$ et $rT_{ext2}$ passent au second membre :
  $M = \mathrm{tridiag}(-r, 1+2r, -r)$, $v = (T_{int},0,\dots,0,T_{ext2})^T$, $M\,T^{k+1} = T^k + r\,v$ ✓.
- **Q31 (Thomas)** : formules de récurrence de l'énoncé réécrites en indices Python (0..N-1) ; descente sur
  `cp`, `dp`, remontée $y_i = d'_i - c'_i y_{i+1}$ ; test de cohérence : pour $M = \mathrm{tridiag}(-r,1+2r,-r)$
  diagonale dominante, l'algorithme est stable ✓.
- **Q4** : profils permanents $T(x) = 20+25x$ (t₁<0) et $T(x) = 20-125x$ (t₂>0), affines, cohérents avec les
  conditions aux limites ✓.
- **Q46 (ordre de grandeur)** : temps caractéristique de diffusion $e^2/\alpha = 0{,}16/5{,}922\times10^{-7} \approx 2{,}7\times10^{5}\ \mathrm{s} \approx 75\ \mathrm{h}$ ;
  temps maximal simulé $\mathit{ItMax}\times\Delta t = 2000\times2{,}7 = 5400\ \mathrm{s} = 1{,}5\ \mathrm{h}$ : le
  critère de convergence $10^{-15}$ ne sera vraisemblablement pas atteint avant `ItMax` avec ces valeurs —
  signalé comme remarque méthodologique dans le guidé (Q46), sans changer la réponse attendue (affichage de
  `nbIter*Dt/3600`).
- **Cohérence des programmes** : `schema_explicite` et `schema_implicite` ont mêmes entrées/sorties ; `T0`, `N`,
  `Tint`, `Text2` globales conformément à l'énoncé (II.B.2.j) ; `calc_norme` = norme 2 ✓ ; double critère
  d'arrêt (norme < 1e-15 ou ItMax) ✓ ; tracé tous les 100 pas de temps ✓.

## 4. Limites de la source et traitement retenu (rien d'inventé)

| Élément | Limite | Traitement dans les corrigés |
|---|---|---|
| Figures 1(a), 1(b), 2 | images non OCRisées | décrites en texte (schéma du mur, échelon de Text, discrétisation) ; aucune valeur lue dessus |
| Épaisseur | extraction « e = 40 · m » (unité partiellement lisible) | interprétée $e = 40\ \mathrm{cm} = 0{,}40\ \mathrm{m}$ (épaisseur de mur usuelle) ; toutes les formules restent littérales en $e$ |
| $\lambda$, $C_p$, $\rho$ | unités partiellement lisibles | $\lambda = 1{,}67\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}$, $C_p = 1\,200\ \mathrm{J}\cdot\mathrm{kg}^{-1}\cdot\mathrm{K}^{-1}$, $\rho = 2\,350\ \mathrm{kg}\cdot\mathrm{m}^{-3}$ (valeurs usuelles de matériau) |
| Températures | lisibles | $T_{int} = 20\ ^\circ\mathrm{C}$, $T_{ext1} = 30\ ^\circ\mathrm{C}$, $T_{ext2} = -30\ ^\circ\mathrm{C}$ |
| Paramètres numériques | lisibles | $N = 60$, $\Delta t = 2{,}7\ \mathrm{s}$, $\mathit{ItMax} = 2000$, seuil $10^{-15}$, tracé tous les 100 pas |
| Q5/Q6 (tracés à la main) | consignes graphiques | profils décrits précisément en blocs texte (droites permanents, couche limite $\sqrt{\alpha t}$) |

## 5. Erreurs et corrections

- Lors de la rédaction, une première version de Q19 (II.B.2.i) écrivait $T_{N+1}^k = T_{ext2}$ « pour tout $k$ »
  sans distinguer $k=0$ : corrigé — à $k=0$ la condition initiale donne $T(e,0) = T_{ext1}$, la condition au
  bord $T_{ext2}$ ne vaut que pour $t>0$ ($k \ge 1$) ; la distinction est maintenant dans le brut et le guidé
  (piège signalé en Q19 du guidé).
- Une coquille LaTeX (`\tare` au lieu de `\approx`, Q7 du brut) a été repérée à la relecture et corrigée.
- Aucun bloc `[!JURY]` n'est présent : aucun rapport de jury de cette épreuve n'est disponible dans le
  dépôt ; aucune citation de rapport n'a été inventée.

## 6. Incertitudes restantes

- Interprétation de l'unité d'épaisseur ($e = 40$ cm) : forte présomption (mur usuel), non vérifiable
  exactement dans l'extraction ; sans conséquence sur les méthodes ni sur les formules littérales.
- Valeurs de $\lambda$, $C_p$, $\rho$ lues sur des unités partiellement lisibles ; elles n'interviennent que
  dans les applications numériques ($\alpha$, $r$), qui restent cohérentes ($r \ll 1/2$).
- Comportement effectif de la boucle d'arrêt (convergence avant `ItMax` ou non) : non simulé ici (pas
  d'exécution) ; l'ordre de grandeur $e^2/\alpha \approx 75\ \mathrm{h}$ est donné dans le guidé.

## 7. Fichiers produits

Dans `data/generated/corriges/_lot/ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2015/` :
`corrige-brut_...md` (23,0 ko, 46 questions), `corrige-guide_...md` (33,2 ko, soit ≈ 1,44× le brut,
conforme au gabarit ≥ 1,2×, avec `> [!INDICATION]` avant chaque solution et rappels de cours), et la présente
`revue_...md`. **Pas de `meta.json`** (consigne explicite de ce lot).
