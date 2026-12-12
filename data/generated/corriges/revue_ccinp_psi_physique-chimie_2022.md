# Revue — ccinp_psi_physique-chimie_2022

Relecture du corrigé IA (brut et guidé) de l'épreuve CCINP PSI Physique-chimie 2022.
Périmètre : les 42 questions du sujet, dans l'ordre et la numérotation exactes ; forme (en-têtes,
sections, blocs `$$` par paires, une relation par ligne de bloc, pas de `\begin{align}`,
`\newcommand` ni TikZ, matrices en `pmatrix`, aucun caractère de contrôle) ; trois fichiers écrits
dans `data/generated/corriges/_lot/ccinp_psi_physique-chimie_2022/`, sans `meta.json` (consigne du lot).

## Questions traitées

Toutes les questions Q1 à Q42 sont traitées, dans l'ordre, avec `### Q<n>` puis `#### Solution`
dans le brut ; le guidé ajoute 1 à 3 indications `> [!INDICATION]` avant chaque solution, des blocs
`[!METHODE]`/`[!PIEGE]` et des compléments de cours par partie. Sections `## Présentation du sujet`
et `## Bilan` présentes dans les deux fichiers. Taille : brut ≈ 29,0 Ko, guidé ≈ 35,5 Ko
(ratio ≈ 1,22 ≥ 1,2 requis).

## Vérifications numériques et de cohérence

- **Q1** : nombres d'oxydation corrigés en relecture (dichromate et chromate sont tous deux à
  +VI, et non +VII) — erreur de brouillon corrigée avant publication.
- **Q2** : pH ≈ 4,3 et $K_s \approx 10^{-30}$ cohérents entre eux ($[\mathrm{OH^-}] = 10^{-9{,}7}$) ;
  valeur cohérente avec le pKs tabulé usuel de Cr(OH)₃ (≈ 30).
- **Q3** : $\mathrm{p}K_1 = 2\times6{,}7 - \log(10^{-1}) = 14{,}4$ ; la convention de frontière
  « autant d'élément chrome » (2[Cr₂O₇²⁻] = [CrO₄²⁻]) est correctement appliquée, piège signalé.
- **Q4** : équation équilibrée (bilans matière et charge vérifiés) ; $\log K_2 = 6\times1{,}16/0{,}059 \approx 118$.
- **Q12** : conversion $10\ \mathrm{mA\cdot cm^{-2}} = 100\ \mathrm{A\cdot m^{-2}}$ vérifiée ;
  $m = |J|S\Delta t M/F$ (1 électron par Au, rendement 100 %).
- **Q13** : $W = UQ = UFm/M$ indépendante de $S$ (vérifié en éliminant $S\Delta t$) — le piège
  « grande surface = plus d'énergie » est signalé dans le guidé.
- **Q22** : $\langle\Pi\rangle = 600^2/(2\times377) \approx 477\ \mathrm{W/m^2}$ ; $P \approx 95{,}5\ \mathrm{MW}$ ;
  $E_{lum} \approx 1{,}7\times10^8\ \mathrm{kWh}$ ; $E_{elec} \approx 3{,}4\times10^7\ \mathrm{kWh}$ ;
  $N \approx 6{,}9\times10^3$ foyers.
- **Q24–Q25** : $\vec{e_y}\wedge\vec{e_z} = \vec{e_x}$ ; $\langle\cos^2\rangle = 1/2$ ;
  $\Delta E_c = \gamma\tau B_0^2\omega a/(2k)$ ; $V_1 = \sqrt{V_0^2 + \gamma B_0^2\omega a/(k\rho)}$, $V_3 = V_0$.
- **Q28** : 803 kJ/mol CO₂ (méthane) contre 7 600/16 = 475 kJ/mol CO₂ (fuel) ; rapport ≈ 1,7.
- **Q29–Q31** : $h_1 = h_4 \approx 417$, $h_3 \approx 2\,675$, $h_2 \approx 3\,200\ \mathrm{kJ/kg}$ ;
  cohérence du cycle vérifiée : $q_{GV} + q_{Cond} = w_{iT}$ (2 780 − 2 258 ≈ 522 ≈ 520) ;
  $\eta \approx 0{,}19$ ; $D_{m1} = 250/520 \approx 0{,}48\ \mathrm{kg/s}$.
- **Q33–Q34** : Ampère $2eH_{air} + L_{fer}H_{fer} = i_1$ ; $B \approx \mu_0 i_1/(2e)$ (terme
  $L_{fer}/\mu_r$ négligeable devant $2e$).
- **Q37, Q40–Q42** : $\vec{B_s} = B_{s0}\cos(\theta-\omega_s t)\vec{e_r}$ ; signe de la dérivée
  $\partial\cos(\omega_s t - \theta_R)/\partial\theta_R = +\sin(\omega_s t - \theta_R)$ vérifié ;
  $\langle\Gamma_z\rangle = -(\pi R_e L_e e B_{r0}B_{s0}/\mu_0)\sin\theta_0$ ; signes de $\theta_0$
  (alternateur $]0,\pi[$, moteur stable $]-\pi,0[$) revérifiés par le signe du couple résistant/moteur.

## Limites de la source (figures non OCRisées)

Le sujet a été extrait en texte sans OCR fiable des figures ; aucune valeur n'a été inventée :

- **Figure 1 (diagramme E–pH du chrome)** : seule la frontière verticale pH = 6,7 (Cr₂O₇²⁻/CrO₄²⁻)
  est lisible dans le texte. Le pH de début de précipitation (≈ 4,3) et $K_s \approx 10^{-30}$ sont
  déduits de la convention de tracé à $C = 10^{-1}$ mol/L et cohérents avec le pKs usuel ; la
  frontière Cr³⁺/Cr(OH)₃(s) à confirmer sur la figure officielle.
- **Figure 2 (diagramme E–pH du chlore)** : labels lisibles 1,52 / 1,42 / 1,00 V et pH 7,5 / 12 ;
  on retient $E(\mathrm{ClO^-/Cl^-}) \approx +1{,}0\ \mathrm{V}$ à pH 12 et le domaine de $\mathrm{Cl_2}$
  pour pH < 7,5.
- **Figure 3 (courbe J(E) de Au(CN)₂⁻/Au)** : axes lisibles ; $J \approx -10\ \mathrm{mA\cdot cm^{-2}}$
  lu à $E = -1{,}4\ \mathrm{V}$ ; le passage par zéro à $E^\circ = -0{,}6\ \mathrm{V}$ est cohérent avec
  la donnée $E^\circ(\mathrm{Au(CN)_2^-/Au}) = -0{,}6\ \mathrm{V}$.
- **Figures 4, 5, 6** (bassin, séparateur, installation) : schémas décrits en blocs texte.
- **Diagramme $\log P$–$h$ de l'eau (document)** : image non OCRisée. $h_3$, $h_4$ et
  $s_g(1\ \mathrm{bar})$ sont des valeurs saturantes standard de la vapeur d'eau à 1 bar
  ($h_f \approx 417$, $h_g \approx 2\,675$, $s_g \approx 7{,}36\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$) ;
  $h_2 \approx 3\,200\ \mathrm{kJ\cdot kg^{-1}}$ ($T_2 \approx 370\ °C$) est obtenu par $s_2 = s_3$ à 10 bar.
  **À confirmer par lecture directe du diagramme officiel du sujet** ; la méthode (cycle de Hirn,
  $h_1 = h_4$, $s_2 = s_3$) est indépendante de cette lecture.

## Erreurs trouvées et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q1 | nombre d'oxydation du dichromate (brouillon) | majeure | corrigé : Cr à +VI dans Cr₂O₇²⁻ et CrO₄²⁻ |
| Q3 | convention de frontière (risque d'écrire [Cr₂O₇²⁻] = [CrO₄²⁻]) | mineure | convention élément chrome explicitée, piège ajouté dans le guidé |
| Q10/Q12 | signe du courant cathodique et de J | mineure | I < 0 et J < 0 explicités, cohérence avec la figure 3 |
| Q13 | énergie dépendant de S (risque) | mineure | indépendance de S démontrée ($W = UFm/M$) |
| Q40 | signe de la dérivée ∂Wm/∂θR | mineure | vérifié (+sin), indication de signe ajoutée dans le guidé |
| Q42 | intervalles de θ0 | mineure | signes revérifiés (alternateur ]0,π[ ; moteur stable ]−π,0[) |
| Forme | guidé initialement à ≈ 1,02× le brut | forme | guidé enrichi (indications, compléments de cours) à ≈ 1,22× |
| Fichiers | — | — | exactement trois fichiers écrits, pas de `meta.json` (consigne du lot) |

Aucune question non traitée ; aucune donnée chiffrée inventée hors tables standard de la vapeur
d'eau (limite ci-dessus).
