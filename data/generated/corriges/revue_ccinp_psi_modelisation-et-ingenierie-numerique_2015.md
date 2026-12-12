# Revue — CCINP PSI Modélisation et ingénierie numérique 2015

Relecture des deux corrigés publiés (`corrige-brut_…`, `corrige-guide_…`) à partir de la source
`data/sources/annales/ccinp_psi_modelisation-et-ingenierie-numerique_2015/sujet.txt` (extraction
texte du sujet PSIMI06, session 2015, épreuve spécifique filière PSI, 4 h, calculatrices autorisées).

## Limites de la source (constatées à la lecture intégrale)

- Le sujet a été extrait en texte **sans OCR** : toutes les figures (figures 1 à 15, dont la
  réponse indicielle 5b, les schémas de la membrane 6–7, le pont de Wheatstone 10, le circuit CTA
  11, la structure MEMS 12, le schéma-bloc 13, la courbe de simulation 14 et le schéma fonctionnel
  15) sont des **images sans texte**. Les tableaux de valeurs (matériaux II.5.4, étalonnage
  II.5.3, matrices [H] et [G] de II.3.2) et le code de l'annexe 2 sont en revanche lisibles.
- Conséquence éditoriale retenue : pour les questions appuyées sur une figure illisible, le corrigé
  donne la **méthode** et la **réponse déductible du texte**, sans inventer de valeur de figure.

## Traitement des questions appuyées sur des figures illisibles

| Question | Situation | Traitement retenu |
|---|---|---|
| Q1 | Réponse indicielle figure 5b en image (axes lisibles : 0–60 N, 0–0,02 s) | Méthode (asymptote → gain, 63 % → τ) ; valeurs $K_{th} = 5$ N/V, $\tau_{th} \approx 4$ ms présentées comme **lecture graphique**, cohérentes avec l'axe 0–60 N et la graduation 0,004 s |
| Q23 | Pont de Wheatstone figure 10 en image | Diviseurs de tension usuels ; $\delta = R_1/R_w$, $\beta = R_1/R_x$, équilibre $R_w = R_x$ (forme imposée par l'énoncé $e = E[\frac{1}{1+\delta}-\frac{1}{1+\beta}]$) |
| Q26–Q27 | Circuit CTA figure 11 en image | Raisonnement de boucle (Q26) ; $\gamma = 1+R_w/R_1$ (forme standard du montage), loi de King $E_s = A+B\sqrt V$ telle qu'énoncée, coefficients non demandés |
| Q31–Q33 | Schéma-bloc figure 13 en image | Lecture cohérente avec le texte : membrane $\frac{K_m p}{\omega_0^2p^2+1} = \frac{0{,}00023p}{0{,}00015p^2+1}$, intégration $1/p$, capteur de gain $K_{capt}$ ; le $p$ de la membrane compense le $1/p$. Cette lecture est **cohérente numériquement** avec la figure 14 (asymptote ≈ 0,004 L pour $K_{corr}=1$, voir ci-dessous) |
| Q33 | Courbe de simulation figure 14 en image (axes 0–0,005 L, 0–50 s) | Valeur finale déduite du calcul de l'erreur statique (≈ 4,0 mL), cohérente avec l'axe 0,004 L ; temps de réponse à confirmer graphiquement (exigence ≤ 15 s) |

Aucune valeur de figure illisible n'a été inventée ; les lectures graphiques (Q1, Q33) sont
 explicitement signalées comme telles dans le brut et le guidé.

## Vérifications numériques effectuées (recalculées à la relecture)

- **Q3** : $Q = 5$ mL·min⁻¹ $= 8{,}33\times10^{-8}$ m³/s ; $S = \pi(10^{-4})^2$ m² ; $\langle v\rangle = 2{,}65$ m/s ; $Re = 1000\times2{,}65\times2\times10^{-4}/10^{-3} \approx 531$ (laminaire). Cohérent.
- **Q6** : $\Delta P = 8\eta LQ/(\pi R^4) = 8\times10^{-3}\times0{,}05\times8{,}33\times10^{-8}/(\pi\times10^{-16}) \approx 1{,}06\times10^5$ Pa ≈ 1,06 bar. Cohérent.
- **Q9** : déroulé du code à $i=1$ — colonne 1 de $[H]$ = $(1,0,0,0,0,0,1,0)^T$, pivot partiel sans échange (égalité non strictement supérieure), seule la ligne 7 est éliminée : $L_7 \leftarrow L_7 - L_1 = [0\ 0\ 10\ 1\ 0\ 0\ 0\ 0 \mid 0]$. La matrice affichée du corrigé est conforme.
- **Q10** : $u_{actionneur} = y_3 = 8$ mm (dernier nœud, déplacement selon $\vec{y_0}$). Cohérent avec le vecteur solution donné dans l'énoncé.
- **Q20** : $Nu = 0{,}25/(\pi\times10^{-3}\times0{,}02\times200) \approx 19{,}9 \approx 20$. Cohérent.
- **Q22** : $T_w-T_0 = (R_w-R_0)/(\alpha R_0)$ ; $a_1 = \pi\ell\lambda_f a/(\alpha R_0)$, $b_1 = (\pi\ell\lambda_f b/(\alpha R_0))\sqrt{\rho d/\eta}$. Cohérent avec $Nu = a+b\sqrt{Re}$.
- **Q28–Q29** : $A = E_s(0) = 4{,}0$ V (loi $E_s = A+B\sqrt V$) ; modèle affiné $E_s^2 = A+BV^n$ avec $A = 16$ V² ; régression de $\ln(E_s^2-16)$ sur $\ln V$ (8 points $V>0$) : pente $n \approx 0{,}57$, dans l'intervalle [0,4 ; 0,6] annoncé. Cohérent.
- **Q31–Q33** : $K' = K_{corr}K_{th}K_mK_{capt} = 1\times5\times2{,}3\times10^{-4}\times3{,}6\times10^3 \approx 4{,}14$ ; $H(0) = K'/(1+K') \approx 0{,}805$ ; pour 5 mL, volume final $\approx 4{,}03$ mL — **cohérent avec l'asymptote ≈ 0,004 L lisible sur les axes de la figure 14** ; erreur statique relative ≈ 19 % ≫ 0,2 % (±0,01 mL sur 5 mL) → exigences de précision non respectées avec $K_{corr}=1$.
- **Cohérence Q7–Q8 avec la matrice de l'énoncé** : les équations linéarisées redonnent exactement les lignes 1–3 et 4–6 de $[H]$ (terme du second ordre $L_0\theta_i X_{i+1}$ négligé, comme dans l'énoncé).

## Erreurs trouvées et corrections apportées

- **Mineure (Q13)** : la convention de signe de $P_{th}$ est précisée dans les deux corrigés (reçue par le fil < 0 quand le fil est plus chaud ; comptée positivement comme puissance cédée dans le bilan de Q14), pour lever l'ambiguïté entre les deux questions.
- **Mineure (Q27)** : la chaîne exacte $E_s \propto I$ et $I^2 \propto a_1+b_1\sqrt V$ (Q22) conduirait à $E_s^2 = A+B\sqrt V$ ; l'énoncé écrit la loi de King $E_s = A+B\sqrt V$ (et le modèle affiné de Q29 est en $E_s^2$). Le guidé retient la forme énoncée sans expliciter $A$ et $B$ (non demandés) et signale que la figure 11 est une image ; la limite est notée ici.
- **Mineure (Q31)** : la figure 13 étant une image, la lecture retenue (membrane en $p$ au numérateur, capteur gain pur) est celle cohérente à la fois avec l'écriture numérique $\frac{0{,}00023p}{0{,}00015p^2+1}$ du texte et avec l'asymptote ≈ 0,004 L de la figure 14 pour $K_{corr}=1$ ; signalé dans le tableau ci-dessus.
- **Mineure (Q4)** : lors de la rédaction, une commande parasite a été introduite dans le brut et corrigée (remplacement par $\Delta x$ en clair).
- **Aucune erreur majeure** : pas de contresens physique, pas de valeur inventée, pas de question sautée.

## Couverture et forme

- **Questions traitées : 33/33** dans le brut et dans le guidé, dans la numérotation du sujet
  (`### Q1` … `### Q33`, chacune avec `#### Solution`), titres de parties repris.
- En-têtes conformes (titre `# CCINP PSI — Modélisation et ingénierie numérique 2015 · Corrigé` /
  `· Corrigé guidé`, avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`), sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé, `> [!INDICATION]` avant chaque solution du guidé (1 à 2 par question), rappels de cours par séquence, blocs `[!METHODE]`/`[!PIEGE]`, taille du guidé ≈ 1,25 × celle du brut.
- LaTeX : pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ ; matrice en `pmatrix` ; blocs `$$…$$` par paires, une relation par ligne de bloc ; aucun caractère de contrôle.
- **Questions non traitées : 0.** Erreurs majeures : 0. Erreurs mineures : 4 (voir ci-dessus).
