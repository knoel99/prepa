# Revue — CCINP TPC Physique 2019 (ccinp_tpc_physique_2019)

Relecture des deux corrigés (`corrige-brut_ccinp_tpc_physique_2019.md`, `corrige-guide_ccinp_tpc_physique_2019.md`) rédigés à partir de `data/sources/annales/ccinp_tpc_physique_2019/sujet.txt` (extraction texte du PDF, 19 pages, 51 questions).

## Source et limites générales

- Le sujet a été lu **en entier** (867 lignes). C'est une épreuve à questions : **deux problèmes indépendants** (problème 1 « détecteur de métaux », Q1–Q21 en quatre parties ; problème 2 « suralimentation des moteurs par turbocompresseur », Q22–Q51). Gabarit « à questions » appliqué dans les deux corrigés (`### Q<n>` puis `#### Solution`), avec `## Présentation du sujet` et `## Bilan` dans le brut et le guide.
- **Limite majeure de la source** : `sujet.txt` est une extraction texte sans OCR des figures. Les figures 1 à 18, les documents 1 à 6 (textes de notices, carte de performance) et les tracés expérimentaux (figures 3, 5, 6, 11, 16) sont des images sans texte. Règle appliquée : méthode complète + réponse déductible du texte ; aucune valeur de figure inventée ; limite signalée dans les deux corrigés et inventoriée ci-dessous.
- Plusieurs formules de l'énoncé sont dégradées par l'extraction (indices, exposants, racines). Chaque formule retenue a été **reconstruite et vérifiée par le calcul** ; les cas notables sont listés ci-dessous (Q5, Q17, Q36).

## Lectures qui ne peuvent pas être achevées

| Questions | Élément manquant | Résultat conservé |
|---|---|---|
| Q8 | Tracé de la figure 4 (trois réponses à un échelon) | Les trois régimes et leur signature sur la réponse indicielle (oscillations amorties = pseudo-périodique ; retour le plus rapide sans dépassement = critique ; monotone lent = apériodique). La correspondance numéro de courbe ↔ régime se lit sur la figure, non restituable en texte. |
| Q10 | Nature et légende de la courbe de la figure 6 | Proposition argumentée : droite $f_0 = \frac{1}{2\pi\sqrt{L}}\cdot\frac{1}{\sqrt{C}}$ passant par l'origine, pente attendue $\approx 0{,}55$ SI, réalisée par résonance en sinusoïdal forcé (ou mesure de $T$ en régime libre) ; compatibilité avec $L \approx 84$ mH. Aucune autre valeur de figure supposée. |
| Q21 | Signal $v_X(t)$ de la figure 11 | Phénomène de battement : $\Delta f = 1/T_{\text{battement}}$ lu sur l'enregistrement ; en sortie du passe-bas, sinusoïde à $\Delta f$. Aucune valeur numérique de $\Delta f$ inventée. |
| Q37 | Carte de performance de la figure 16 (courbes isorendement) | Valeur $\eta_C \approx 0{,}67$, obtenue de façon certaine par la formule de Q36 appliquée au tableau 1 ($\eta_C \approx 0{,}674$) ; la lecture de la carte au point ($\pi_C \approx 2{,}12$, $q_C = 180{,}6$ g/s) doit redonner cette valeur. |
| Q24 | — (diagramme de Clapeyron) | Cycle décrit point par point et schématisé en bloc texte ; sens horaire déduit de la nature des évolutions (adiabatiques/isochores/isobare), conclusion cycle moteur certaine. |

## Points relus question par question

| Question | Point relu | Nature | Gravité | Traitement retenu |
|---|---|---|---|---|
| Q3–Q5 | Équation canonique du RLC ; $T^2 = \frac{aC}{1-bC}$ avec $a = 4\pi^2L$, $b = R'^2/(4L)$ (formule Q5 reconstruite, cohérente avec Q4 et les définitions de $Q$, $\omega_0$) | calcul | majeure si faux | Retrouvé exactement ; une relation par bloc `$$…$$`. |
| Q6, Q9 | $L = 3{,}3/(4\pi^2) = 0{,}0836$ H (Q6) et $L = (0{,}29)^2 = 0{,}0841$ H (Q9) : cohérence à 0,6 % ; $r = 81 - 50 = 31\ \Omega$ avec $R_g = 50\ \Omega$ (doc 2, impédance de sortie) | calcul | majeure | Valeurs arrondies à 84 mH et 31 Ω ; imprécision justifiée (différence de grandes valeurs, tolérance $\pm 3\ \%$ sur $R_g$). |
| Q11–Q13 | Signe de $R_n$ : avec les conventions de la figure 7 ($v_s = v_e - R_3 i$ et $v_e = \frac{R_1}{R_1+R_2}v_s$), on obtient $R_n = -R_1R_3/R_2 < 0$, conforme à l'énoncé | signe | majeure | Vérifié ; la convention de courant est explicitée. |
| Q14–Q15 | $\xi = \frac{R+r+R_n}{2}\sqrt{C/L}$ ; oscillations entretenues pour $R_n = -(R+r)$, source = alimentation de l'ALI | raisonnement | majeure | Cohérent avec l'équation de l'énoncé. |
| Q17–Q18 | $L' = L(1 - M^2/(LL_m))$ (formule Q17 reconstruite et vérifiée) ; $\frac{\Delta f_d}{f_d} = \frac{M^2}{2LL_m}$ par linéarisation de $(1-\varepsilon)^{-1/2}$ | calcul | majeure si faux | Retrouvé exactement. |
| Q19–Q20 | $v_X = \frac{K v_{d0}v_{r0}}{2}[\cos 2\pi(f_r+f_d)t + \cos 2\pi\Delta f\,t]$ ; passe-bas avec $\Delta f \ll f_c \ll f_r+f_d \approx 15$ kHz (doc 3 : 7,5 kHz), $f_c \approx 1$ kHz proposé | calcul | mineure | Fréquence de coupure proposée comme valeur plausible déduite du doc 3, pas comme lecture de figure. |
| Q26–Q27 | Carnot $\eta_C = 1 - 300/2765 = 0{,}891$ ; rendement moteur : $P = 125\times735 = 91\,875$ W, 120 cycles/s × 5587 J = 670 kW, $\eta \approx 13{,}7\ %$ | calcul | majeure si faux | Vérifié ; commentaire : très inférieur à Carnot (irréversibilités). |
| Q28, Q30 | $r = R/M = 286{,}7 \approx 287\ \text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$ ; $T_0 = T_A(N_C/N)^2 \approx 287$ K, $p_0 = p_A\frac{q_C}{q_A}\sqrt{T_0/T_A} \approx 1\,010$–$1\,013$ hPa | calcul | mineure | Arrondis du tableau 1 (3 chiffres significatifs) : retenus $T_0 \approx 288$ K (15 °C) et $p_0 \approx 1013$ hPa (1 atm). |
| Q31–Q33 | Tableau complété (hPa → bar) ; $T_{B,s} \approx 367$ K (94 °C) $< T_B$, $T_{D,s} \approx 880$ K (607 °C) $> T_D$ | calcul | majeure | Non-isentropique des deux côtés ; écart turbine interprété par les pertes thermiques externes (détente non adiabatique). |
| Q35–Q39 | $P_C = 0{,}1667\times1050\times102 \approx 17{,}9$ kW ; $\eta_C = \frac{T_A}{T_B-T_A}(\pi_C^{0{,}275}-1) \approx 0{,}674$ (formule Q36 reconstruite) ; $T_{B,s} \approx 94\ °\text{C}$, $P_{C,s} \approx 12{,}0$ kW ; $\frac{\rho_B-\rho_A}{\rho_A} = \frac{p_B}{p_A}\frac{T_A}{T_B} - 1 \approx +58\ \%$ | calcul | majeure si faux | Toutes les valeurs recalculées et cohérentes entre elles (rapport $P_{C,s}/P_C = \eta_C$). |
| Q40 | Bilan thermique de l'intercooler : hypothèses explicitées ($T_r = 25\ °\text{C}$, $\rho_r \approx 1{,}18\ \text{kg/m}^3$, $V$ choisi, $\Delta T_r = 10$ K) ; $T_B - T_{Be} = 57$ K, $\Phi \approx 13{,}8$ kW, $S = \frac{q_A(T_B-T_{Be})}{\rho_r V \Delta T_r} \approx 0{,}044\ \text{m}^2$ à 25 m/s | résolution de problème | majeure si faux | $c_p$ se simplifie entre les deux fluides ; sensibilité à $V$ donnée (0,08 m² à 50 km/h) ; ordre de grandeur conclu. |
| Q41–Q43 | $q_g = \rho_B C \frac{N}{120} \approx 161$ g/s (contre 176 g/s mesuré, écart = carburant) ; $P_T = q_g c_p(T_D - T_C) \approx -55$ kW (signe négatif : gaz cédent de la puissance) ; $\eta_{TC} = P_C/|P_T| \approx 32\ \%$ | signe / calcul | majeure | Signe de $P_T$ commenté ; rendement calculé en valeurs absolues. |
| Q44–Q48 | $P_C' = -P_C$, $P_T' = -P_T$ (actions réciproques) ; $E_c = \frac{1}{2}JN^2$ ; TEC : $JN\frac{\mathrm{d}N}{\mathrm{d}t} = -P_T - P_C - fN^2$ ; $\frac{\mathrm{d}N}{\mathrm{d}t} + \frac{N}{\tau} = \frac{\Gamma_T-\Gamma_C}{J}$, $\tau = J/f$ ; $N(t) = \frac{\Gamma_T-\Gamma_C}{f}(1-e^{-t/\tau})$ | raisonnement | majeure | Équation retrouvée exactement sous la forme de l'énoncé. |
| Q49–Q51 | $\Gamma_T > \Gamma_C$ ; céramiques → $J$ divisé par ~3 → $\tau = J/f$ plus faible (moins de turbo lag) ; lubrification = film d'huile + refroidissement + amorçage | cours | mineure | — |

## Contrôles de forme effectués

- En-têtes conformes : `# CCINP TPC — Physique 2019 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guide ; titres de problèmes/parties du sujet repris en `##` ; **51 questions** `### Q1` à `### Q51`, chacune suivie de `#### Solution`, dans l'ordre et la numérotation exactes du sujet ; aucune question sautée.
- Guide : au moins une `> [!INDICATION]` avant chaque solution (1 à 2 indications graduées, sans le résultat) ; blocs `[!METHODE]` / `[!PIEGE]` non systématiques ; rappels de cours en introduction de chaque partie et blocs « Compléments de cours » après chaque partie ; taille du guide ≈ 43 Ko contre ≈ 31 Ko pour le brut, soit **≈ 1,4×** (≥ 1,2 requis).
- LaTeX : pas de `\begin{align}`, `\newcommand` ni TikZ ; aucune matrice (non nécessaire) ; `$$` par paires, **une seule relation par bloc** `$$…$$` ; résultats finaux en `\boxed{…}` ; aucun caractère de contrôle ; UTF-8 sans emoji. Schémas (Q19, Q23, Q24) en blocs texte.
- Brut sans aucun bloc d'encadré pédagogique (`[!INDICATION]` etc.).
- Fichiers écrits : exactement trois, dans `data/generated/corriges/_lot/ccinp_tpc_physique_2019/` : `corrige-brut_ccinp_tpc_physique_2019.md`, `corrige-guide_ccinp_tpc_physique_2019.md`, `revue_ccinp_tpc_physique_2019.md` ; pas de `meta.json` (hors périmètre demandé).

## Erreurs trouvées et corrigées pendant la relecture

1. **Q9** (mineure, présentation) : la valeur de $L$ déduite de la pente de la figure 5 ($0{,}0841$ H) et celle de la figure 3 ($0{,}0836$ H) différant à 0,6 %, la cohérence a été explicitée dans les deux corrigés plutôt que de présenter une seule valeur.
2. **Q13** (majeure si faux, signe) : la convention d'orientation du courant $i$ de la figure 7 (image) a été explicitée pour que $R_n = -R_1R_3/R_2$ soit bien négative, conformément à l'énoncé.
3. **Q36** (mineure, source) : la formule du rendement isentropique, dégradée dans l'extraction, a été reconstruite en $\eta_C = \frac{T_A}{T_B-T_A}(\pi_C^{(\gamma-1)/\gamma}-1)$ et vérifiée numériquement ($0{,}674$) ; la formule de l'énoncé en est une réécriture équivalente.
4. **Q42–Q43** (majeure si faux, signe) : $P_T$ « reçue par les gaz » est négative ($-55$ kW) ; le rendement global a été calculé en valeurs absolues ($P_C/|P_T| \approx 32\ \%$) avec le commentaire de signe demandé.
5. **Q40** (mineure, hypothèse) : la vitesse du véhicule $V$ n'étant pas fournie, elle a été choisie explicitement (90 km/h, pleine charge) avec la sensibilité à 50 km/h ; la surface $S$ est présentée comme un ordre de grandeur.

## Questions non restituables depuis la source texte (inventaire)

- **Q8** : correspondance numéro de courbe ↔ régime sur la figure 4 (signatures des trois régimes données, identification complète non restituable).
- **Q10** : nature exacte de la courbe de la figure 6 (proposition argumentée : droite $f_0(1/\sqrt{C})$ passant par l'origine, compatibilité pente $\approx 0{,}55$ SI avec $L \approx 84$ mH).
- **Q21** : valeur numérique de $\Delta f$ sur la figure 11 (méthode du battement donnée : $\Delta f = 1/T_{\text{battement}}$).
- **Q37** : lecture directe de la carte de performance (figure 16) ; valeur $\eta_C \approx 0{,}67$ obtenue par le tableau 1 via Q36.

Aucune valeur chiffrée provenant de ces figures n'a été présentée comme certaine au-delà de ces déductions.

erreurs_majeures: 0  
erreurs_mineures: 5  
questions_non_traitees_source: 4
