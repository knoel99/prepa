# Revue — CCINP TPC Physique 2017 (ccinp_tpc_physique_2017)

Relecture des deux corrigés (`corrige-brut_ccinp_tpc_physique_2017.md`, `corrige-guide_ccinp_tpc_physique_2017.md`) rédigés à partir de `data/sources/annales/ccinp_tpc_physique_2017/sujet.txt` (extraction texte du sujet + annexe documentaire, 11 pages annoncées, 679 lignes lues en entier).

## Source et limites générales

- Le sujet a été lu **en entier**. C'est une épreuve à questions (2 problèmes indépendants, Q1–Q38) : gabarit « à questions » appliqué dans les deux corrigés (`### Q<n>` puis `#### Solution`), avec `## Présentation du sujet` et `## Bilan` dans le brut et le guide.
- **Limite majeure n° 1 — page manquante** : le fichier source passe de la page « 6/11 » (fin de Q21) à la page « 8/11 » (paragraphe introductif de Davisson-Germer puis Q27) ; la page 7/11 est absente. Les questions **Q22 à Q26 n'existent donc pas dans la source texte**. Traitement retenu : cinq entrées `### Q22`…`### Q26` avec une note d'absence explicite (pas de contenu inventé), limite rappelée dans la présentation et le bilan des deux corrigés.
- **Limite majeure n° 2 — figures non OCRisées** : figures 1 à 15 (schéma corde, puits, spectre figure 2, diode figure 3, dispositif néon figure 5, figure d'interférences figure 7, Davisson-Germer figure 8, fullerène figures 10/11/12, réseau figure 13, intensité figure 14, spectre figure 15) sont des images sans texte. Règle appliquée : méthode complète + réponse déductible du texte ; aucune valeur chiffrée provenant d'une figure illisible n'est présentée comme certaine ; les lectures indicatives (φ ≈ 50° figure 8, v_m figure 11) sont signalées comme telles.
- **Formules OCR dégradées reconstruites et vérifiées par le calcul** : Q20.a ($S_{1,2}M \simeq D + (a\mp 2x)^2/(8D)$), Q21 ($i_{th}' = \frac{hD}{2m^*v_f a}(1+\alpha^{-1})$, $\alpha = 2gD/v_f^2$), Q13, Q15. La reconstruction de Q21 est cohérente avec l'indication de l'énoncé « si α = 1, on retrouve Q20.c » (facteur $(1+\alpha^{-1})/2 = 1$) et avec $\alpha = D/\ell$ puisque $v_f^2 = 2g\ell$.

## Points relus question par question

| Question | Point relu | Nature | Gravité | Traitement retenu |
|---|---|---|---|---|
| Q1 | Flèche sous poids propre $\mu gL^2/(8T_0) \approx 0{,}05$ mm $\ll L$ | calcul | mineure | Validé : corde horizontale au repos → (H1). |
| Q2 | Signe des composantes de $\vec{T_g}$, $\vec{T_d}$ ; uniformité de $T$ via projection horizontale du PFD + (H4) | signe / méthode | majeure si faux | Vérifié : $\|\vec{T_g}\|=\|\vec{T_d}\|=T_0$. |
| Q3 | Projection verticale du PFD ; (H4) pour $\sin\alpha\simeq\partial z/\partial x$ | méthode | majeure si faux | $\mu\,\partial_t^2 z = T_0\,\partial_x^2 z$, hypothèses listées. |
| Q4 | $c=\sqrt{T_0/\mu}$, équation de d'Alembert, unité m/s | calcul | mineure | Vérifié par analyse dimensionnelle. |
| Q5–Q7 | Quantification $\omega_n = n\pi c/L$ ; $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$ ; (I1)(I2)(I3) | calcul | mineure | Dépendances $\mu^{-1/2}$, $T_0^{1/2}$, $L^{-1}$ relues. |
| Q8 | **Figure 2 illisible** (spectre) | source (image) | majeure (choix des 3 modes) | Méthode donnée (pics impairs de plus grande amplitude, allure $\sin(n\pi x/L)$) ; modes usuels n = 1, 3, 5 indiqués comme lecture de figure à confirmer. Rien d'inventé. |
| Q9 | **Figure 2 illisible** (fréquence fondamentale) | source (image) | majeure (identification de la corde) | Démarche complète (f1 = 1er pic → tableau d'accordage doc 1 → recoupement par le diamètre) ; la corde nommée dépend de la lecture de la figure 2, non restituable. Limite signalée. |
| Q10 | $T_0 = \pi\rho L^2 d^2 f_1^2$ par corde | calcul | majeure si faux | Table vérifiée : 5,4–11,4 N soit 0,55–1,16 kgf par corde ; somme ≈ 56,5 N ≈ 5,8 kgf. Conclusion : « 5–15 kg par corde » non validée à la lettre, cohérente seulement en traction totale. |
| Q11–Q15 | Puits infini : $\psi=A\sin kx+B\cos kx$, $\psi(0)=\psi(L)=0$, $k_n=n\pi/L$, $E_n=n^2\pi^2\hbar^2/(2mL^2)$ | calcul | majeure si faux | Vérifié (normalisation $A=\sqrt{2/L}$ ; lien corde : $L=n\lambda/2$). |
| Q16 | **Figures 3(a),(b) illisibles** | source (image) | majeure (valeurs numériques) | Méthode donnée : $E_1 = \pi^2\hbar^2/(2m_eL^2) \approx 0{,}41\ \mathrm{eV\cdot nm^2}/L^2$ ; modèle mis en défaut (barrière finie, masse effective, confinement non 1D). Aucune valeur de figure restituée. |
| Q17 | Corpuscule = impacts individuels MPC (~6000) ; onde = franges + probabilité | interprétation | mineure | Conforme au document 5. |
| Q18 | $m^* = 3{,}32\times10^{-26}$ kg ; $v_f=\sqrt{2g\ell}=1{,}22$ m/s ; $\lambda = 16$ nm ; $\lambda_{ambiant}\approx 0{,}03$ nm, interfrange 0,6 μm < 20 μm | calcul | mineure | Vérifié. |
| Q19 | Tache de diffraction $2\lambda D/b \approx 1{,}8$ mm $\gg 20$ μm | calcul | mineure | Vérifié. |
| Q20 | $\delta = ax/D$ ; $i_{th}=\lambda D/a \approx 0{,}31$ mm ; $i_{exp}$ figure 7 illisible | calcul + source | majeure (lecture) | Calcul vérifié ; $i_{exp}$ non restitué (image sans échelle), ordre de grandeur attendu donné. |
| Q21 | $\alpha = 2gD/v_f^2 = D/\ell \approx 1{,}49$ sans dimension (rapport $mgD$ / $\frac12 mv_f^2$) ; $i_{th}' = h(D+\ell)/(2m^*av_f) \approx 0{,}26$ mm ; α=1 → $i_{th}$ | calcul + OCR | majeure | Formule reconstruite cohérente avec l'indication de l'énoncé (α=1 → Q20.c) ; correction −16 % (chute libre : v augmente, λ diminue). |
| Q22–Q26 | **Page 7/11 absente du fichier source** | source (texte manquante) | majeure | Cinq notes d'absence explicites ; aucun contenu inventé. |
| Q27 | $v_0 = \sqrt{2eU/m_e} = 4{,}36\times10^6$ m/s ; non relativiste ($v_0/c\approx 1{,}5\%$, 54 eV $\ll$ 511 keV) | calcul | mineure | Vérifié. |
| Q28 | $\lambda = h/(m_ev_0) \approx 0{,}167$ nm, ordre 0,1 nm (von Laue, doc 7) | calcul | mineure | Vérifié. |
| Q29 | **Figure 8 illisible** (angle du pic) | source (image) | majeure (valeur de φ) | Méthode donnée : $a = \lambda/\sin\varphi$ ; φ ≈ 50° (pic classique de l'expérience à 54 V, à confirmer sur la figure) → $a \approx 0{,}22$ nm, ordre des distances interatomiques. Lecture signalée. |
| Q30 | $d = a(\sin\theta-\sin\theta_0)$ ; $\sin\theta_k-\sin\theta_0 = k\lambda/a$ | calcul | majeure si faux | Vérifié (signe conforme à la figure 13). |
| Q31 | Pics principaux $\propto N^2$, largeur $\propto 1/N$ ; secondaires faibles | interprétation | mineure | Conforme. |
| Q32 | $\Delta x = \lambda D/a$ en incidence normale, $x\ll D$ | calcul | mineure | Vérifié. |
| Q33 | $m = 720/N_A \approx 1{,}20\times10^{-24}$ kg ; **figure 11 illisible** (distribution des vitesses) | calcul + source | majeure (v_m) | Méthode donnée ($\lambda_m = h/(mv_m)$) + cohérence déductible du texte : four à 900–1000 K → $v_m\sim\sqrt{2RT/M}\approx 150$ m/s → $\lambda_m \approx 3{,}7$ pm. Lecture figure signalée. |
| Q34 | $\Delta x = \lambda_m D/a \approx 46$ μm (35 μm si $v_m\approx 200$ m/s) ; comparaison figure 12 illisible | calcul + source | majeure (comparaison) | Ordre de grandeur donné ; figure 12 non restituée. |
| Q35 | $\Delta\lambda = \lambda_m\Delta v/v_m$ ; superposition incohérente des franges → perte de contraste hors du centre | calcul / interprétation | mineure | Vérifié. |
| Q36 | Critère $\Delta\varphi\lesssim 2\pi$ → $\delta \le \lambda_C = \lambda_m^2/\Delta\lambda$ (longueur de cohérence) | méthode | majeure si faux | Vérifié. |
| Q37 | $x \le D\lambda_C/a \approx 0{,}15$ mm (avec $\Delta\lambda/\lambda_m\approx 0{,}3$ lu fig. 11, indicatif) ; comparaison figure 12 | calcul + source | majeure (lecture) | Formule certaine ; valeur numérique indicative et signalée. |
| Q38 | Température → $\Delta v$ → $\lambda_C$ court → brouillage ; décohérence (collisions, rayonnement) | interprétation | mineure | Conforme au document 8. |

## Contrôles de forme effectués

- En-têtes conformes : `# CCINP TPC — Physique 2017 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guide ; 38 questions `### Q1` à `### Q38` dans l'ordre de la numérotation du sujet, chacune suivie de `#### Solution` (Q22–Q26 : note d'absence de la page 7/11) ; aucune question du texte source sautée.
- Guide : au moins une `> [!INDICATION]` avant chaque `#### Solution` (indications graduées, sans le résultat), rappels de cours après chaque partie, blocs `[!METHODE]`/`[!PIEGE]` non systématiques ; taille du guide = 39 272 octets contre 31 399 pour le brut, soit **1,25×** (≥ 1,2 requis).
- LaTeX : pas de `\begin{align}`, `\newcommand` ni TikZ ; pas de matrice (pmatrix non nécessaire ici) ; `$$` par paires ; **une seule relation par ligne de bloc `$$…$$`** (aucune relation enchaînée par virgule ou `\quad` sur une même ligne) ; résultats finaux en `\boxed{…}` ; aucun caractère de contrôle (fichiers en espaces, UTF-8) ; pas d'emoji.
- Brut sans aucun bloc `[!INDICATION]`/pédagogique.
- Exactement trois fichiers écrits dans `data/generated/corriges/_lot/ccinp_tpc_physique_2017/` : `corrige-brut_ccinp_tpc_physique_2017.md`, `corrige-guide_ccinp_tpc_physique_2017.md`, `revue_ccinp_tpc_physique_2017.md` ; pas de `meta.json` (hors périmètre demandé).

## Erreurs trouvées et corrigées pendant la relecture

1. **Q21 (majeure, source OCR)** : la formule de l'interfrange corrigée, dégradée par l'OCR, a été reconstruite en $i_{th}' = \frac{hD}{2m^*v_f a}(1+\alpha^{-1})$ avec $\alpha = 2gD/v_f^2$ — seule forme cohérente avec l'indication « α = 1 → Q20.c » et avec $\alpha = D/\ell$ (car $v_f^2 = 2g\ell$) ; elle donne $i_{th}' \approx 0{,}26$ mm < $i_{th} \approx 0{,}31$ mm, cohérent avec la chute libre (λ diminue quand v augmente).
2. **Q10 (majeure, interprétation)** : une première lecture concluait à une validation « 5–15 kg » ; le calcul donne 0,55–1,16 kgf **par corde** → conclusion corrigée : l'affirmation n'est pas validée par corde, mais la traction totale des six cordes (≈ 5,8 kgf) tombe dans la plage 5–15 kg.
3. **Q29 (source image)** : l'angle du pic (φ ≈ 50° à 54 V) est une lecture de la figure 8, non restituable du texte ; la formule $a = \lambda/\sin\varphi$ est donnée pour toute lecture et la valeur 0,22 nm est présentée comme lecture de figure.
4. **Q33/Q35/Q37 (source image)** : $v_m$ et $\Delta v$ (figure 11) non lisibles ; remplacés par la méthode + l'estimation thermique déductible des températures du four (900–1000 K → $v_m \sim 150$ m/s), les valeurs numériques étant signalées comme indicatives.
5. **Forme LaTeX (mineure)** : à la relecture, tous les blocs `$$…$$` ne contenant qu'une seule relation par ligne ont été maintenus ; aucune relation enchaînée par `\quad` ou virgule sur une même ligne ; `$$` toujours par paires.

## Questions non restituables depuis la source texte (inventaire)

- **Q22–Q26** : page 7/11 de l'énoncé absente du fichier source — questions notées absentes, non traitées.
- **Q8, Q9** : lecture du spectre de la figure 2 (choix des 3 modes, fréquence fondamentale, corde excitée).
- **Q16** : lecture des figures 3(a) (épaisseur de la couche active) et 3(b) (premiers niveaux).
- **Q20.d, Q21.b** : interfrange expérimentale de la figure 7 (image sans échelle lisible).
- **Q29** : angle du pic de la figure 8 (φ ≈ 50° donné comme lecture classique de l'expérience).
- **Q33, Q35, Q37** : vitesse et largeur spectrale de la figure 11 ; figure d'interférences figure 12 (comparaison d'ordre de grandeur).

Aucune valeur chiffrée provenant de ces figures n'a été présentée comme certaine ; les seules valeurs indicatives (φ, $v_m$, $\Delta v/v_m$) sont explicitement signalées comme des lectures de figures.
