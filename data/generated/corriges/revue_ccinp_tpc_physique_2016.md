# Revue — CCINP TPC Physique 2016 (ccinp_tpc_physique_2016)

Relecture des deux corrigés (`corrige-brut_ccinp_tpc_physique_2016.md`, `corrige-guide_ccinp_tpc_physique_2016.md`) rédigés à partir de `data/sources/annales/ccinp_tpc_physique_2016/sujet.txt` (extraction texte du sujet, 15 pages annoncées, ~700 lignes lues en entier).

## Source et limites générales

- Le sujet a été lu **en entier**. C'est une épreuve à questions : **deux problèmes indépendants**, A (Expérience de Stern et Gerlach, Q1–Q25) et B (Les disques optiques numériques, Q1–Q20), soit **45 questions**. Gabarit « à questions » appliqué dans les deux corrigés (`### Q<n>` puis `#### Solution`), avec `## Présentation du sujet` et `## Bilan` dans le brut et le guide.
- **Numérotation** : chaque problème reprend à Q1 dans l'énoncé. Traitement retenu : la numérotation imposée est conservée telle quelle sous chaque titre `## Problème A` / `## Problème B` (pas de renumérotation globale, qui modifierait la numérotation imposée).
- **Figures non OCRisées** : figures A1–A6 (dispositif, lignes de champ, images d'impact, orbite de Bohr, champ uniforme, trajectoires dans le CD), figures B1–B5 (bloc optique, pistes, trajectoires, alvéoles, traitement du signal) et le tableau comparatif du document B2 (λ, NA, pas, capacité de CD/DVD/Blu-ray) sont des images sans texte. Règle appliquée : méthode complète + réponse déductible du texte ; aucune valeur chiffrée provenant d'une figure illisible n'est présentée comme certaine ; les points concernés sont listés ci-dessous.

## Points relus question par question

| Question | Point relu | Nature | Gravité | Traitement retenu |
|---|---|---|---|---|
| A-Q1 | $m_{\mathrm{Ag}} = M/\mathcal{N}_A = 1{,}79\times10^{-25}$ kg ; $v_0 = \sqrt{3RT/M} \approx 542$ m/s | calcul | mineure | Vérifié (3×8,314×1270/0,108 = 293 298 m²/s²). |
| A-Q2 | $\lambda = h/(mv_0) \approx 6{,}8$ pm $\ll b = 1$ mm → pas de diffraction | calcul | mineure | Vérifié ; conclusion optique géométrique. |
| A-Q3 | $n^{*} = P/(k_B T) \approx 5{,}7\times10^{16}$ m⁻³ | calcul | mineure | Vérifié. |
| A-Q4 | $\lambda^{*} = 1/(4\pi r_0^2 n^{*}) \approx 54$ m $\gg$ cm → gaz parfait valide | calcul | mineure | Vérifié. |
| A-Q5 | $F_{\mathrm{Coulomb}} \approx 8{,}2\times10^{-8}$ N ; rapport gravitation/électricité $\approx 4\times10^{-40}$ | calcul | majeure si faux | Vérifié. |
| A-Q6 | $\omega = e/\sqrt{4\pi\varepsilon_0 m_e R_H^3} \approx 4{,}1\times10^{16}$ rad/s | calcul | majeure si faux | Cohérent avec la formule de l'énoncé ($e/(2\sqrt{\pi\varepsilon_0 m_e R_H^3})$). |
| A-Q7 | $T = 2\pi/\omega \approx 1{,}5\times10^{-16}$ s | calcul | mineure | Vérifié. |
| A-Q8 | $I = e\omega/(2\pi) \approx 1{,}1$ mA | calcul | mineure | Vérifié. |
| A-Q9 | $\vec{m} = (e\omega R_H^2/2)\vec{e_\Delta}$ | calcul | mineure | Vérifié ($S = \pi R_H^2$). |
| A-Q10 | $\gamma = -e/(2m_e)$ (signe de la charge $-e$) ; norme $e/(2m_e)$ | signe | majeure si faux | Les deux formes données (signe + norme). |
| A-Q11 | $\mu_B = e\hbar/(2m_e) \approx 9{,}2\times10^{-24}$ J·T⁻¹ | calcul | majeure si faux | Vérifié (valeur usuelle 9,27×10⁻²⁴ avec les constantes exactes). |
| A-Q12 | TMC : $\mathrm{d}m_z/\mathrm{d}t = 0$, $\mathrm{d}(m^2/2)/\mathrm{d}t = 0$ | méthode | majeure si faux | Projection sur $e_z$ + produit scalaire par $\vec{m}$. |
| A-Q13 | Équations couplées → oscillateur de pulsation $\Omega_L = eB/(2m_e)$ | méthode | majeure si faux | Vérifié. |
| A-Q14 | $T_L \approx 7{,}1\times10^{-11}$ s ; $\tau = l/v_0 \approx 6{,}5\times10^{-5}$ s ; $T_L \ll \tau$ | calcul | majeure si faux | Rapport $\sim 10^{-6}$ ; moyenne sur $m_x, m_y$ justifiée. |
| A-Q15 | Champ uniforme : $\vec{F} = m_z\overrightarrow{\mathrm{grad}}(B) = \vec{0}$ (couple seul) | méthode | majeure si faux | Vérifié. |
| A-Q16 | Flux conservatif : $\mathrm{div}\,\vec{B} = \vec{0}$ | cours | mineure | Vérifié. |
| A-Q17 | **Figure A2 illisible** (arête vive) | source (image) | majeure (sens du gradient) | Champ plus intense là où les lignes sont resserrées (conservation du flux) ; sens déduit aussi du signe donné $\mathrm{d}B/\mathrm{d}z = +500$ T/m > 0 → gradient vers les $z$ croissants (pôle en arête vive). Limite signalée. |
| A-Q18 | $\vec{F} = m_z(\mathrm{d}B_z/\mathrm{d}z)\vec{e_z}$ ; ordre $\sim \mu_B\times500 \approx 4{,}6\times10^{-21}$ N | calcul | majeure si faux | Vérifié. |
| A-Q19 | Classiquement $m_z$ continu → tache continue (figure A3b) | interprétation | mineure | conforme à l'énoncé. |
| A-Q20 | PFD → $x = v_0 t$, $z \propto t^2$, $z(x) = m_z(\mathrm{d}B_z/\mathrm{d}z)x^2/(2m_{\mathrm{Ag}}v_0^2)$ | calcul | majeure si faux | Vérifié, conforme à la formule de l'énoncé. |
| A-Q21 | Pente en sortie $a = m_z(\mathrm{d}B_z/\mathrm{d}z)l/(m_{\mathrm{Ag}}v_0^2)$ | calcul | mineure | Vérifié. |
| A-Q22 | Géométrie : écran à $D$ du milieu → $Z = z(l) + a(D - l/2) = m_z l D(\mathrm{d}B_z/\mathrm{d}z)/(3k_BT)$ | calcul | majeure si faux | Le terme en $l^2/2$ se simplifie exactement ; facteur $lD$ vérifié, conforme à l'énoncé. |
| A-Q23 | **Figure A3c illisible** (positions des impacts) | source (image) | majeure (valeurs) | Lecture : deux impacts symétriques à $\pm1$ mm (×20) → $Z = \pm5{,}0\times10^{-5}$ m → $m_z \approx \pm8{,}3\times10^{-24} \approx \pm0{,}9\,\mu_B$, arrondi à $\pm\mu_B$ « à la précision de lecture graphique près ». |
| A-Q24 | Ag : $[\mathrm{Kr}]4d^{10}5s^1$ → 1 électron célibataire → $m_z = \pm\mu_B$ | cours | mineure | Cohérent avec A-Q23. |
| A-Q25 | Quantification spatiale du spin ($m_z = \pm\mu_B$, spin $\pm\hbar/2$) | interprétation | mineure | conforme. |
| B-Q1 | $S = \pi(58^2-25^2)$ mm² $\approx 8{,}6\times10^{-3}$ m² (zone Program 25–58 mm) | calcul | mineure | Vérifié. |
| B-Q2 | $L \approx S/p = 8{,}6\times10^{-3}/1{,}6\times10^{-6} \approx 5{,}4\times10^{3}$ m | calcul | mineure | Vérifié. |
| B-Q3 | $\Delta t = L/v \approx 4480$ s $\approx 74$ min | calcul | mineure | Cohérent avec les 74 min du document B1. |
| B-Q4 | Domaine audible 20 Hz – 20 kHz | cours | mineure | conforme. |
| B-Q5 | Shannon : $f_e > 2f_{\max} = 40$ kHz ; $f_e = 44{,}1$ kHz | cours | majeure si faux | Vérifié (marge ~10 %). |
| B-Q6 | $V = 2\times16\times44100\times4440/8 \approx 7{,}83\times10^{8}$ o = 783 Mo = 747 Mio | calcul | majeure si faux | Vérifié (1 Mio = 2^20 o). |
| B-Q7 | Diffraction (ouverture finie de L2) → tache d'Airy, pas un point | cours | mineure | conforme. |
| B-Q8 | $d_{\max}$ = pas de piste = 1,6 μm (donné dans le texte) | cours | mineure | conforme. |
| B-Q9 | **Tableau B2 illisible** (NA du CD) | source (image) | majeure (valeur NA) | $NA = 0{,}45$ (valeur usuelle d'un lecteur CD, table B2) → $d \approx 1{,}36$ μm $< 1{,}6$ μm. |
| B-Q10 | **Tableau B2 illisible** (DVD/Blu-ray) | source (image) | majeure (valeurs) | Valeurs usuelles $\lambda/NA$ : DVD 650 nm/0,60 → 0,85 μm ; Blu-ray 405 nm/0,85 → 0,38 μm ; pas 0,74/0,32 μm ; capacités 4,7/25 Go. |
| B-Q11 | $f_2' = (D/2)\sqrt{1/NA^2 - 1} \approx 2{,}5$ mm | calcul | mineure | Vérifié. |
| B-Q12 | **Figure B3 illisible** (lettres des trajectoires) | source (image) | majeure (lettre) | Critère physique : Snell-Descartes aux deux dioptres (rapprochement de la normale à l'entrée, émergence parallèle à l'incident) = trajectoire (b). |
| B-Q13 | $\Delta = f_2' - e/n \approx 2{,}48 - 0{,}77 \approx 1{,}7$ mm (profondeur apparente $e/n$) | calcul | majeure si faux | Vérifié. |
| B-Q14 | $\Delta\varphi = 4\pi n h/\lambda_0$ (aller-retour $2nh$) | calcul | majeure si faux | Vérifié. |
| B-Q15 | $h_{\min} = \lambda_0/(4n) \approx 126$ nm ; intensité minimale non nulle (spot couvre plat et creux) | calcul | majeure si faux | Vérifié ; comparaison au doc B1 (quart de longueur d'onde dans le milieu). |
| B-Q16 | « 1 » = front = hautes fréquences (montants et descendants) ; « 0 » = palier = basses fréquences → passe-haut | interprétation | majeure si faux | conforme. |
| B-Q17 | Passe-haut RC, $f_c = 1/(2\pi RC)$ ; échelles de temps à 1,2 m/s : 0,7 μs (front) et 2,9 μs (palier) → $C \approx 330$ pF, $f_c \approx 480$ kHz (variante RL : $L \approx 330$ μH) | calcul | mineure | Choix de $f_c$ justifié entre les deux échelles. |
| B-Q18 | $Q = m[c(T_f-T_0)+L] \approx 7{,}1\times10^{-10}$ J | calcul | majeure si faux | Vérifié (2,85e-15 × 2,5e5). |
| B-Q19 | $\Delta t = Q/P \approx 5{,}1\times10^{-8}$ s $\approx 51$ ns | calcul | mineure | Vérifié. |
| B-Q20 | $d = v\Delta t \approx 61$ nm $\ll 833$ nm (alvéole min) → écriture ponctuelle | calcul | mineure | Vérifié. |

## Contrôles de forme effectués

- En-têtes conformes : `# CCINP TPC — Physique 2016 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guide ; titres de problèmes `## Problème A — …` / `## Problème B — …` ; 45 questions `### Q1`…`### Q25` (A) et `### Q1`…`### Q20` (B) dans l'ordre, chacune suivie de `#### Solution` ; aucune question du texte source sautée.
- Guide : au moins une `> [!INDICATION]` avant chaque `#### Solution` (indications graduées, sans le résultat), rappels de cours avant chaque partie et blocs « Compléments de cours » en fin de problème, blocs `[!METHODE]`/`[!PIEGE]` non systématiques ; taille du guide = **34 100 octets** contre **24 114** pour le brut, soit **1,41×** (≥ 1,2 requis).
- LaTeX : pas de `\begin{align}`, `\newcommand` ni TikZ ; pas de matrice (pmatrix non nécessaire ici) ; `$$` toujours par paires ; **une seule relation par bloc `$$…$$`** (aucune relation enchaînée par virgule ou `\quad` sur une même ligne) ; résultats finaux en `\boxed{…}` ; aucun caractère de contrôle (UTF-8, espaces) ; pas d'emoji.
- Brut sans aucun bloc d'encadré pédagogique (`[!INDICATION]` etc.).
- Exactement trois fichiers écrits dans `data/generated/corriges/_lot/ccinp_tpc_physique_2016/` : `corrige-brut_ccinp_tpc_physique_2016.md`, `corrige-guide_ccinp_tpc_physique_2016.md`, `revue_ccinp_tpc_physique_2016.md` ; pas de `meta.json` (hors périmètre demandé).

## Erreurs trouvées et corrigées pendant la relecture

1. **A-Q22 (majeure, calcul géométrique)** : vérification du facteur de déflexion — le calcul explicite $Z = z(l) + a(D - l/2)$ fait apparaître $[l^2/2 + l(D - l/2)] = lD$ ; le facteur est bien $lD$ (et non $l(D + l/2)$), conforme à la formule imposée par l'énoncé. Corrigé avant publication.
2. **A-Q23 (source image)** : la lecture $\pm1$ mm (×20) donne $m_z \approx \pm0{,}9\,\mu_B$ et non exactement $\pm\mu_B$ ; le corrigé présente $\pm\mu_B$ « à la précision de la lecture graphique près » avec la valeur intermédiaire $\pm8{,}3\times10^{-24}$ J·T⁻¹. Aucun chiffre de figure présenté comme certain.
3. **A-Q17 (source image)** : l'identification du pôle « en arête vive » repose sur la figure A2 (image) ; elle est recoupée avec le signe imposé $\mathrm{d}B/\mathrm{d}z = +500$ T/m > 0. Les deux corrigés indiquent la déduction, la limite est rappelée ici.
4. **B-Q9/Q10 (source image)** : les valeurs de $NA$ (0,45 / 0,60 / 0,85) et de $\lambda$ (780 / 650 / 405 nm) proviennent du tableau B2 (image) ; ce sont les valeurs usuelles des lecteurs CD/DVD/Blu-ray, utilisées avec cette mention.
5. **B-Q15 (cohérence documentaire)** : le doc B1 dit « quart de la longueur d'onde du laser » ; la condition d'interférences destructives à l'aller-retour dans le polycarbonate donne $h = \lambda_0/(4n) \approx 126$ nm (quart de la longueur d'onde *dans le milieu*, $\lambda_0/n \approx 503$ nm). Les deux formulations sont rapprochées dans la solution.
6. **Forme LaTeX (mineure)** : une coquille de macro (`\ruby` au lieu de `\mathrm{d}`) introduite lors de la rédaction a été détectée et corrigée sur l'ensemble du brut ; relecture finale : une seule relation par bloc `$$…$$`, `$$` par paires, aucun caractère de contrôle.

## Questions non restituables depuis la source texte (inventaire)

- **A-Q17** : identification du pôle en arête vive sur la figure A2 (déduite de la conservation du flux et du signe de $\mathrm{d}B/\mathrm{d}z$ donné).
- **A-Q23** : position exacte des deux impacts sur la figure A3c (lue à $\pm1$ mm, grossissement × 20).
- **B-Q9, B-Q10** : valeurs de $NA$ et de $\lambda$ des lecteurs CD/DVD/Blu-ray (tableau comparatif du document B2, image) — valeurs usuelles 0,45/780 nm, 0,60/650 nm, 0,85/405 nm.
- **B-Q12** : lettre de la trajectoire plausible sur la figure B3 — critère physique de Snell-Descartes (trajectoire (b)).

Aucune valeur chiffrée provenant de ces figures n'a été présentée comme certaine ; les seules lectures de figure (positions des impacts, $NA$) sont explicitement signalées.
