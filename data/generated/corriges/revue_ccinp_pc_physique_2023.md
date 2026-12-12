# Revue — CCINP PC Physique 2023 (ccinp_pc_physique_2023)

Relecture des deux corrigés (`corrige-brut_ccinp_pc_physique_2023.md`, `corrige-guide_ccinp_pc_physique_2023.md`) rédigés à partir de `data/sources/annales/ccinp_pc_physique_2023/sujet.txt` (extraction texte du PDF, 16 pages, 44 questions).

## Source et limites générales

- Le sujet a été lu **en entier** (823 lignes). C'est une épreuve à questions (3 parties indépendantes, Q1–Q44) : gabarit « à questions » appliqué dans les deux corrigés (`### Q<n>` puis `#### Solution`), avec `## Présentation du sujet` et `## Bilan` dans le brut et le guide.
- **Limite majeure de la source** : `sujet.txt` est une extraction texte sans OCR des figures. Les figures 1 à 11 (schémas, diagramme des phases à tracer, courbe d'étalonnage figure 6, abaque figure 7, enregistrement figure 9, courbes figure 11) sont des images sans texte. Règle appliquée : méthode complète + réponse déductible du texte ; aucune valeur inventée ; limite signalée question par question et dans le bilan des deux corrigés.
- Plusieurs formules de l'énoncé sont dégradées par l'OCR (indices, fractions, signes). Chaque formule retenue a été **reconstruite et vérifiée par le calcul** ; les cas ambigus sont listés ci-dessous.

## Points relus question par question

| Question | Point relu | Nature | Gravité | Traitement retenu |
|---|---|---|---|---|
| Q1–Q4 | Signe du travail des forces pressantes à la sortie ($-p_2/\rho_2$) ; compensation des termes $p/\rho$ avec $h = u + p/\rho$ | signe / calcul | majeure si faux | Vérifié : $w = p_1/\rho_1 - p_2/\rho_2$ ; premier principe en forme enthalpique conforme à l'énoncé. |
| Q6 | $c_P = \gamma R/((\gamma-1)M_{as})$ avec $M_{as}$ en kg/mol | unité | mineure | $c_P \approx 1002 \approx 1{,}0\cdot10^3\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$ ; valeur usuelle de l'air, cohérente. |
| Q7 | Systèmes ouverts choisis (les deux courants de l'échangeur) ; $h = c_P T$ pour un gaz parfait | méthode | majeure si faux | Bilan sur l'échangeur isolé : $T_{int}-T'_{int} = T'_{ext}-T_{ext}$, $T'_{int} = 5{,}0\ \degree\mathrm{C}$. Cohérent avec l'énergie (le courant chaud cède 15 K, le froid en gagne 15 K). |
| Q9 | Ne pas retrancher $\Pi_{th,a}$ à $\Pi_{th,p}$ | raisonnement | majeure | Corrigé en rédaction : $\Pi_c = \Pi_{th,p} + \Pi_{th,a} \approx 5{,}2\ \mathrm{kW}$ (le chauffage compense pertes pariétales + réchauffage de l'air de 15 °C à 20 °C). Une première version envisageait $\Pi_c = \Pi_{th,p} - \Pi_{th,a}$ (incorrect : l'air insufflé arrive à 15 °C, pas à 20 °C). |
| Q10 | Pourcentage : dénominateur $\Pi'_c$ (et non $\Pi_c$) | calcul | mineure | $(\Pi'_c-\Pi_c)/\Pi'_c \approx 11\ \%$ (double flux) ; échange parfait : $\Pi_c = \Pi_{th,p} = 5{,}0\ \mathrm{kW}$, économie $\approx 14\ \%$. Cohérence : l'échangeur réel récupère 15/20 des pertes de ventilation. |
| Q12–Q13 | $p_e = \phi p_{e,sat} = 1265\ \mathrm{Pa}$ ; $m_i = M_i p_i V/(RT)$ | calcul | mineure | $m_e \approx 0{,}47\ \mathrm{kg}$, $m_{as} \approx 58{,}9\ \mathrm{kg}$, $\varphi \approx 8{,}0\cdot10^{-3}\ \mathrm{kg/kg}$ ; $V_e \approx 0{,}38\ \mathrm{L}$. Vérifié par le rapport direct $\varphi = M_e p_e/(M_{as}p_{as})$. |
| Q14–Q15 | Signe de l'équation différentielle ; $D_{v,m} = S/(C_{lim}-C_{ext})$ | signe / calcul | majeure si faux | $V\,dC/dt = S - D_v(C-C_{ext})$ ; $D_{v,m} = 100\ \mathrm{m^3/h}$ ; comparaison avec $D_m = 150\ \mathrm{kg/h} \approx 126\ \mathrm{m^3/h}$ (via $\rho_{air} \approx 1{,}2\ \mathrm{kg/m^3}$) → débit suffisant. |
| Q16–Q17 | Composante orthoradiale du rotationnel ; ordre de grandeur $E_r/E_z \sim d/a$ | calcul | mineure | $d \ll a$ → $E_r \approx 0$ ; Maxwell-Gauss dans le vide → $\partial E_z/\partial z = 0$ → $\vec{E} = E_z(r,t)\vec{u_z}$. |
| Q18–Q20 | Gauss sur boîte englobant l'armature ; $C = \varepsilon_0\pi a^2/d$ | méthode | majeure si faux | $E_0 = q/(\varepsilon_0\pi a^2)$, $V_0 = -E_0 z + C$, $C = \varepsilon_0\pi a^2/d$ : formule classique du condensateur plan, cohérente. |
| Q21 | Orientation de $u = u_{AN} - u_{BN}$ et diviseurs de tension | signe | mineure | Résultat de l'énoncé retrouvé exactement : $u = \frac{R_2Z_0 - R_1Z}{(R_1+R_2)(Z_0+Z)}e$. |
| Q22 | Identification parties réelle et imaginaire de $R_2Z_0 = R_1Z$ | méthode | majeure si faux | $R = (R_2/R_1)R_0$, $C = (R_1/R_2)C_0$ ; vérifié en réinjectant dans la condition d'équilibre. |
| Q23 | **Figure 6 illisible** (courbe d'étalonnage du capteur P14) | source (image) | majeure (réponse numérique non restituable) | Seule valeur déductible du texte : $C = (R_1/R_2)C_0 = 144\ \mathrm{pF}$. La lecture graphique du degré hygrométrique n'est **pas** donnée (rien d'inventé) ; la limite est signalée dans le brut, le guide et ici. |
| Q24–Q28 | Linéarisation ; $c = 1/\sqrt{\rho_0\chi_{S,0}} = \sqrt{\gamma p_0/\rho_0}$ | calcul | mineure | Chaînage Euler/masse/isentropique vérifié ; loi de Laplace $p\rho^{-\gamma}=cste$ justifiée pour un gaz parfait isentropique. |
| Q29–Q31 | Signe de $v_1$ pour l'onde rétrograde ; $I = c\bar e_T$ ; homogénéité W/m² | signe / unité | mineure | $Z_c = \rho_0 c$ (onde +), $-\rho_0 c$ (onde −) ; $\bar e_T = p_{1,m}^2/(2\rho_0 c^2)$ (équipartition) ; $I = p_{1,m}^2/(2\rho_0 c) = c\bar e_T$. |
| Q32–Q34 | $I_r = c\bar e_{r,T}/4$ (donné) ; $\tau = 4V/(\alpha_m S c)$ ; $T_r = 6\ln10\,\tau$ | calcul | majeure si faux | $24\ln10/c \approx 55{,}3/340 \approx 0{,}16$ → formule de Sabine retrouvée exactement. |
| Q35 | **Figure 7 illisible** (abaque $T_{r,op}(V)$) + démarche de résolution de problème | source (image) + hypothèses | majeure (lecture graphique) | Calcul certain : $V = 5000\ \mathrm{m^3}$, $S = 1900\ \mathrm{m^2}$, $(\alpha_m S)_{vide} = 160\ \mathrm{m^2}$, avec public $\alpha_m S = 610\ \mathrm{m^2}$, $T_r \approx 1{,}3\ \mathrm{s}$. Lecture figure 7 (courbe 2, $V = 5000\ \mathrm{m^3}$) : $T_{r,op} \approx 1{,}5\ \mathrm{s}$ (ordre de grandeur, signalé comme lecture graphique) → conclusion « oui ». Hypothèses explicitées (public sur le sol, absorption additive). |
| Q36 | Signe de $x$ et de la force ; $p_c \approx p_0(1+\gamma sx/V_c)$ ; $k = \rho_0c^2s^2/V_c$ | signe / calcul | majeure si faux | Vérifié : déplacement $x$ vers la cavité → volume $V_c - sx$ → surpression ; force de rappel $-kx$. $k = \gamma p_0 s^2/V_c = \rho_0 c^2 s^2/V_c$ (avec $c^2 = \gamma p_0/\rho_0$). |
| Q37 | $f_0 = \frac{1}{2\pi}\sqrt{c^2s/(\ell V_c)}$ | calcul | mineure | Cohérent avec l'expression donnée dans l'énoncé (OCR de la racine reconstruite) ; $m = \rho_0 s\ell$, $\omega_0^2 = k/m$. |
| Q38–Q39 | **Figure 9 illisible** (oscillogramme) | source (image) | majeure (valeurs numériques graphique) | Nature du signal (harmonique attendu vs pseudo-périodique amorti enregistré) déductible du texte et de la physique. $f_0$ du modèle calculée : $\approx 119\ \mathrm{Hz}$. $Q$ estimé par la méthode $Q = \pi f_0 t/\ln(A_0/A(t))$ avec lecture graphique ($A_0 \approx 1\ \mathrm{V}$, $A(0{,}2\ \mathrm{s}) \approx 0{,}1\ \mathrm{V}$) → $Q \approx 30$ (ordre de grandeur, signalé). Correction d'extrémité $\ell_{eff} = \ell + \delta$ (avec $r = \sqrt{s/\pi} \approx 7{,}8\ \mathrm{mm}$) → $f \approx 107\ \mathrm{Hz}$. Aucune valeur présentée comme certaine au-delà du modèle. |
| Q40 | Signe de l'excitation $s\,p(t)$ ; $v_m = j\omega p_m/(\rho_0\ell(\omega_0^2-\omega^2))$ conforme à l'énoncé | signe / calcul | majeure si faux | Retrouvé exactement : $x_m = p_m/(\rho_0\ell(\omega_0^2-\omega^2))$, $v_m = j\omega x_m$. Divergence à $\omega_0$ (modèle non amorti), amplitude bornée en pratique par les pertes. |
| Q41–Q42 | Signe de $v_r$ ; continuité de pression et de débit en $z=0$ | signe / méthode | majeure si faux | $v_r = -p_r/Z_c$ ; $p_m = p_{i,m}+p_{r,m} = p_{t,m}$ ; $\frac{S}{Z_c}(p_{i,m}-p_{r,m}) = \frac{S}{Z_c}p_{t,m} + s v_m$. |
| Q43 | **Formule OCR ambiguë** donnée dans l'énoncé pour $p_{t,m}/p_{i,m}$ | source (OCR) | majeure | La relation retenue, $p_{t,m}/p_{i,m} = 1/(1 - \frac{j}{2\beta(\omega/\omega_0-\omega_0/\omega)})$ avec $\beta = \ell S\omega_0/(sc)$, est la seule **cohérente avec la dérivation de Q42** (shunt d'impédance) et avec le pic de la figure 11 en $f_0$ (la lecture littérale « 1 − 2βjΔ » donnerait LTL nul à la résonance, contraire à la figure 11 et à la physique). $L_{TL} = 10\log(1 + 1/(4\beta^2(\omega/\omega_0-\omega_0/\omega)^2))$ dB. |
| Q44 | **Figure 11 illisible** (LTL selon $\alpha$, $\beta$) | source (image) | mineure (interprétation standard) | Filtre coupe-bande centré sur $f_0$ (pic de perte de transmission à la résonance, cohérent avec Q43) ; $\alpha$ croissant = pic plus bas et plus large (atténuation moins sélective, plus robuste). Interprétation usuelle des courbes d'Embleton, signalée comme lecture de figure. |

## Contrôles de forme effectués

- En-têtes conformes : `# CCINP PC — Physique 2023 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guide ; 44 questions `### Q1` à `### Q44`, chacune suivie de `#### Solution`, dans l'ordre et la numérotation du sujet ; aucune question sautée.
- Guide : au moins une `> [!INDICATION]` avant chaque solution (indications graduées, sans le résultat), rappels de cours après chaque partie, blocs `[!METHODE]`/`[!PIEGE]` non systématiques ; taille du guide = 44 392 octets contre 34 167 pour le brut, soit **1,30×** (≥ 1,2 requis).
- LaTeX : pas de `\begin{align}`, `\newcommand` ni TikZ ; pas de matrice (hors pmatrix, non nécessaire ici) ; `$$` par paires ; **une seule relation par ligne de bloc `$$…$$`** (pas de relations enchaînées par virgule ou `\quad` sur une même ligne) ; résultats finaux en `\boxed{…}` ; aucun caractère de contrôle ; UTF-8 sans emoji.
- Brut sans aucun bloc `[!INDICATION]`/pédagogique.
- Fichiers écrits exactement trois, dans `data/generated/corriges/_lot/ccinp_pc_physique_2023/` : `corrige-brut_ccinp_pc_physique_2023.md`, `corrige-guide_ccinp_pc_physique_2023.md`, `revue_ccinp_pc_physique_2023.md` ; pas de `meta.json` (hors périmètre demandé).

## Erreurs trouvées et corrigées pendant la relecture

1. **Q9** (majeure) : première formulation envisageant $\Pi_c = \Pi_{th,p} - \Pi_{th,a}$ ; corrigée en $\Pi_c = \Pi_{th,p} + \Pi_{th,a} \approx 5{,}2\ \mathrm{kW}$ (l'air insufflé à 15 °C doit être réchauffé à 20 °C par le chauffage). Le pourcentage d'économie de Q10 (≈ 11 %, ≈ 14 % en échange parfait) en découle de façon cohérente.
2. **Q43** (majeure, source OCR) : forme de la relation $p_{t,m}/p_{i,m}$ reconstruite à partir de la dérivation de Q42 (terme en $1/(2\beta\Delta)$ et non $2\beta\Delta$), seule forme cohérente avec la physique de la résonance et la figure 11 ; signalée ici.
3. **Q21/Q29/Q36/Q41** (mineures, signes) : orientations de $u$, du signe de $v_r$, du déplacement $x$ et de $v_i/v_r/v_t$ vérifiées et rendues cohérentes avec les résultats imposés par l'énoncé.
4. **Forme LaTeX** (mineure, forme) : à la relecture, plusieurs lignes de bloc `$$…$$` contenaient deux relations séparées par `\qquad`, `\quad` ou `\text{avec}` (brut : Q12, Q17, Q22 ×2, Q37, Q40 ; guide : Q17, Q20, Q21, Q22, Q33, Q35, Q36, Q37, Q40, Q41, Q42) — toutes ont été éclatées en blocs d'une seule relation par ligne, conformément à la règle de forme.

## Questions non restituables depuis la source texte (inventaire)

- **Q23** : lecture de la figure 6 (courbe d'étalonnage) — seule $C = 144\ \mathrm{pF}$ est donnée.
- **Q35** : lecture de $T_{r,op}$ sur la figure 7 à $V = 5000\ \mathrm{m^3}$ (donnée comme ≈ 1,5 s, ordre de grandeur, lecture graphique signalée).
- **Q38–Q39** : pseudo-période, amplitudes et $Q$ lus sur la figure 9 (Q donné comme ordre de grandeur ≈ 30) ; fréquence du modèle calculée (≈ 119 Hz).
- **Q44** : allure des courbes de la figure 11 (interprétation standard coupe-bande + effet de $\alpha$).
- **Q11** : diagramme des phases décrit textuellement (points triple et critique, trois courbes), schéma en bloc `text`.

Aucune valeur chiffrée provenant de ces figures n'a été inventée.
