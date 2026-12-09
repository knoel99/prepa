# Revue — CCINP PSI Physique-chimie 2019 (relecture des corrigés)

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre de la relecture

Relecture des deux corrigés produits pour l'épreuve CCINP PSI Physique-chimie 2019 à partir de `data/sources/annales/ccinp_psi_physique-chimie_2019/sujet.txt` (extraction texte sans OCR, 12 pages, 4 parties indépendantes, 32 questions, données en page 12) :

- `corrige-brut_ccinp_psi_physique-chimie_2019.md` (24 376 octets) ;
- `corrige-guide_ccinp_psi_physique-chimie_2019.md` (34 568 octets, soit ≈ 1,42 × le brut, au-dessus du minimum de 1,2 requis).

Aucun `meta.json` n'est produit (consigne explicite du lot). **Questions traitées : 32/32**, dans la numérotation et l'ordre du sujet (Q1–Q32), avec `### Q<n>` + `#### Solution` dans les deux fichiers et `> [!INDICATION]` avant chaque solution du guidé.

## Vérifications de calculs effectuées

- **Q2** : $V_{\max} = (2P/(\rho_0 C_x S))^{1/3} = (125000/0{,}99)^{1/3} = (1{,}263\times10^5)^{1/3} \approx 50{,}2\ \mathrm{m/s} \approx 181\ \mathrm{km/h}$ — cohérent (50³ = 125 000).
- **Q3** : consommation au km $\propto P_{\text{utile}}/V \propto V^3/V = V^2$ → $x = 2$.
- **Q4–Q6** : $dm_1 = dm_2$, $v_1 = v_2$ (débit volumique, $S_e$ constant) ; $\vec{F}_{\text{sur tube}} = \rho_0 S_e v_1^2(\vec{u_2}-\vec{u_1})$ ; composante perpendiculaire de la force air → véhicule : $-\rho_0 S_e v_1^2(\sin\alpha+\sin\beta)$, dirigée vers le bas (appui) — signe vérifié par la réaction (l'air dévié vers le haut pousse l'aileron vers le bas).
- **Q7** : $^{207}_{82}$Pb → 82 protons, 125 neutrons.
- **Q8** : NO : Pb²⁺ +II, PbO₂ +IV, PbO +II, HPbO₂⁻ +II (bilan $+1 + n - 4 = -1$), Pb 0, Pb₃O₄ moyenne +8/3 non entière → valence mixte 2 Pb(II) + 1 Pb(IV). Point de vigilance corrigé à la relecture : HPbO₂⁻ est bien à Pb(II), pas Pb(III).
- **Q9** : droites de l'eau $E = 1{,}23 - 0{,}06\,\mathrm{pH}$ et $E = -0{,}06\,\mathrm{pH}$ (pressions standard 1 bar, $(RT\ln10)/F = 0{,}06$ V).
- **Q11** : H₂SO₄ diacide fort → $[\mathrm{SO_4^{2-}}] = 0{,}5$ mol/L ; $s = K_s/[\mathrm{SO_4^{2-}}] = 1{,}6\times10^{-8}/0{,}5 = 3{,}2\times10^{-8}\ \mathrm{mol\cdot L^{-1}}$.
- **Q12–Q13** : demi-réactions équilibrées (vérification des atomes et des charges) ; f.é.m. $E = E^\circ - 0{,}12\,\mathrm{pH} + 0{,}06\log[\mathrm{SO_4^{2-}}]$ (4 H⁺ pour 2 e⁻ à la cathode) → dépend du pH, acide concentré préférable.
- **Q15** : f.é.m. d'un élément $= 1{,}68 - (-0{,}33) = 2{,}01$ V (valeurs lues dans le texte extrait de la figure 5) ; $n > 12/2{,}01 = 5{,}97$ → **6 éléments** (12,06 V).
- **Q16** : 2 électrons par Pb → $m = M Q/(2F)$ ; pour 50 A·h = 1,8×10⁵ C : $m \approx 193$ g. Facteur 2 vérifié.
- **Q17** : TEC avec $T = fN = fmg$ → $v = \sqrt{2fgL} = \sqrt{15{,}7 L} \approx 3{,}96\sqrt{L}$ m/s ; exemple $L = 30$ m → 21,7 m/s ≈ 78 km/h.
- **Q18–Q20** : réactions équilibrées (vérifiées en atomes et charges) ; chaînage stœchiométrique $2\ \mathrm{Cr_2O_7^{2-}} \leftrightarrow 3$ éthanol et $1\ \mathrm{Cr_2O_7^{2-}} \leftrightarrow 6\ \mathrm{S_2O_3^{2-}}$ ; $C_0 = C_6(V_{\text{éq}7}-V_{\text{éq}6})V_2/(4V_4V_0)$ — facteur 4 vérifié (3/2 × 1/6 = 1/4).
- **Q23** : $s_m = \frac{kUE_p}{2}[1 + \cos2\omega_p t + m\cos\omega_0 t + \frac{m}{2}\cos(2\omega_p+\omega_0)t + \frac{m}{2}\cos(2\omega_p-\omega_0)t]$ ; 5 raies d'amplitudes $kUE_p/2$, $kUE_p m/2$, $kUE_p/2$, $kUE_p m/4$.
- **Q26** : $V_s = (1+R_2/R_1)\frac{R_4}{R_3+R_4}V_d - \frac{R_2}{R_1}V_m$ ; $V_s = V_d - V_m$ si $R_1 = R_2$ et $R_3 = R_4$.
- **Q28–Q30** : avec le déphaseur en retard de **π/2** (le texte extrait coupe « π » et « 2 » sur deux lignes), $v_s = V_{2m}\sqrt{1+\varepsilon^2\sin^2\omega_1 t}\sin(\omega_2 t + \varphi(t))$, $\varepsilon = kV_{1m}/(RC\omega_1)$, $\tan\varphi = \varepsilon\sin\omega_1 t$ ; $m = \varepsilon$ ; $\Omega(t) = \omega_2 + (k/RC)V_1(t)$. Cohérence vérifiée : la forme demandée en Q28 n'est obtenue qu'avec un déphasage de π/2.
- **Q31–Q32** : $f_{\text{plasma}} \sim 10$ MHz → 162 kHz réfléchi (radio MA), 1227 MHz transmis (satellite, GPS L2) ; $L = c/(4f) = 0{,}75$ m à 100 MHz, ≈ 5 cm au GPS.

## Figures illisibles dans l'extraction texte et traitement retenu

Le sujet a été extrait sans OCR : les figures sont des images sans texte. Pour chaque question concernée, seule la **méthode** est donnée plus la **réponse déductible du texte**, sans rien inventer ; la limite est rappelée dans les corrigés :

- **Figure 1** (lignes de courant, Q1) : réponse qualitative standard (laminaire à l'avant/attaché, turbulent dans le sillage arrière) et facteurs de $C_x$.
- **Figures 2–3** (aileron, tube de courant, Q5–Q6) : géométrie des directions $\vec{u_1}$, $\vec{u_2}$ déduite du texte (angles α vers le bas, β vers le haut) ; signe de la composante perpendiculaire vérifié.
- **Figure 5** (courbes intensité-potentiel, Q15) : seules les valeurs $-0{,}33$ V et $+1{,}68$ V figurent dans le texte extrait → f.é.m. d'un élément 2,01 V, d'où 6 éléments en série.
- **Figure 6** (photographie de la sortie de route, Q17) : la longueur $L$ des traces n'est pas mesurable → formule littérale $v = \sqrt{2fgL}$ donnée, avec un exemple numérique clairement étiqueté ($L = 30$ m introduite par le candidat → ≈ 78 km/h).
- **Figure 8** (allure du signal MA, Q21) : $m$, $f_0$, $f_p$ non lisibles → formules de lecture données ($m = (U_{\max}-U_{\min})/(U_{\max}+U_{\min})$, périodes comptées sur la figure).
- **Diagramme E-pH du plomb, page 12** (Q8, Q10) : méthode de tracé (classement par NO, frontières verticales/obliques, pente $-0{,}06\,\nu_{\mathrm{H^+}}/n$) et placement qualitatif ; réactions de dismutation du plomb en milieu acide et basique écrites (elles découlent des espèces listées et des couples de l'eau) ; les frontières exactes du diagramme ne sont pas reproduites (image).
- **Figures 9–11** (schémas de montages) : décrits en texte (multiplieur, modulateur d'Armstrong, soustracteur) et complétés en Q27 (schéma de l'intégrateur en bloc `text`).

## Erreurs trouvées et corrections apportées pendant la relecture

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q8 | NO de $\mathrm{HPbO_2^-}$ d'abord envisagé à +III | mineure | Corrigé : +II (bilan de charge avec H à +I) |
| Q6 | Signe de la composante perpendiculaire | mineure | Vérifié : appui vers le bas, $-\rho_0 S_e v_1^2(\sin\alpha+\sin\beta)$ |
| Q16 | Facteur stœchiométrique | mineure | 2 e⁻ par Pb retenu → $m = MQ/(2F) \approx 193$ g/50 A·h |
| Q20 | Facteur du dosage en retour | mineure | $C_0 = C_6(V_{\text{éq}7}-V_{\text{éq}6})V_2/(4V_4V_0)$ (facteur 4 vérifié) |
| Q28 | Retard de phase du déphaseur | mineure | Lu comme π/2 (texte coupé « π » / « 2 »), seul choix cohérent avec la forme demandée |
| Q26 | Condition du soustracteur | mineure | $R_1 = R_2$ et $R_3 = R_4$ (cas particulier de $R_2/R_1 = R_4/R_3$) |

Aucune erreur majeure (résultat faux ou question non traitée) : **0 erreur majeure, 6 points de rédaction vérifiés/corrigés, 0 question non traitée**.

## Conformité de forme relevée

- En-têtes exacts : `# CCINP PSI — Physique-chimie 2019 · Corrigé` (brut) et `· Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` ;
- sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide ; parties en `## Partie …`, questions en `### Q1` … `### Q32`, chacune suivie de `#### Solution` ;
- guide : `> [!INDICATION]` avant chaque solution (1–2 indications graduées par question, sans jamais donner le résultat), rappels de cours (« Compléments de cours ») par partie, blocs `[!METHODE]` / `[!PIEGE]` ciblés ; taille ≈ 1,42 × le brut ;
- brut : aucun bloc `[!INDICATION]` ou équivalent ;
- LaTeX : `$$` par paires, **une seule relation par bloc** `$$…$$`, pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ, pas de matrice hors `pmatrix` (aucune matrice utilisée ici), `\boxed{…}` pour les résultats finaux ;
- UTF-8 sans emoji et **aucun caractère de contrôle** dans les trois fichiers ;
- trois fichiers exactement dans `data/generated/corriges/_lot/ccinp_psi_physique-chimie_2019/`, pas de `meta.json`.

## Limites restantes

- Q21 (valeurs de $m$, $f_0$, $f_p$), Q17 (longueur $L$ mesurée sur la photo) et Q8/Q10 (tracé exact du diagramme E-pH) dépendent de figures non OCRisées : méthodes et réponses déductibles seules fournies, conformément à la règle du lot ; aucune valeur chiffrée inventée.
- Les réactions de Q10 et le placement qualitatif des espèces en Q8 s'appuient sur la chimie standard du plomb (espèces listées dans l'énoncé) et restent cohérents avec les couples de l'eau donnés en données.
