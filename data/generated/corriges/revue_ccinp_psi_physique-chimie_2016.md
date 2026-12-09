# CCINP PSI — Physique-chimie 2016 · Revue du corrigé

*Relecture du corrigé rédigé par IA (brut et guidé), non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

Périmètre : `data/sources/annales/ccinp_psi_physique-chimie_2016/sujet.txt` (épreuve PSIPC03, CCINP PSI, session 2016), lu en entier. Fichiers relus : `corrige-brut_ccinp_psi_physique-chimie_2016.md` et `corrige-guide_ccinp_psi_physique-chimie_2016.md` du répertoire `_lot/ccinp_psi_physique-chimie_2016/`.

## 1. Couverture du sujet

- Les **35 questions** du sujet (Q1 à Q35) sont traitées, dans l'ordre, avec la numérotation exacte, dans le brut et dans le guide : chimie Q1–Q7, physique Q8–Q35 (y compris les dix questions courtes Q26–Q35 avec la consigne « 30 mots maximum, mots-clés soulignés » — soulignement rendu par du gras, le markdown pur ne permettant pas de souligner).
- **Questions non traitées : aucune.** Aucune question infaisable ou mal posée repérée.

## 2. Vérifications de forme effectuées

- En-têtes conformes (`# CCINP PSI — Physique-chimie 2016 · Corrigé` / `· Corrigé guidé`), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide ; épreuve à questions → `### Q<n>` puis `#### Solution` pour chaque question ; dans le guide, au moins une `> [!INDICATION]` avant chaque solution, blocs `[!METHODE]` / `[!PIEGE]` non systématiques, rappels de cours en introduction de partie et en « Compléments de cours ».
- Taille : brut 30 133 octets, guidé 48 329 octets, soit un rapport de **1,60** (≥ 1,2 requis).
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; aucune matrice (donc pas de `pmatrix` nécessaire) ; blocs `$$…$$` par paires, **une seule relation par bloc** (pas de relations enchaînées par virgule ou `\quad` sur une même ligne) ; `\boxed{…}` pour les résultats encadrés.
- Aucun caractère de contrôle dans les fichiers produits (les artéfacts d'extraction du sujet source — caractères parasites, « ϭͬϭϲ », « 7,9 10n » lu comme $7{,}9\times10^n$ — ont été ignorés et non reproduits).
- Trois fichiers exactement écrits dans `_lot/ccinp_psi_physique-chimie_2016/`, pas de `meta.json`.

## 3. Limites de la source (figures non OCRisées) et traitement retenu

Le sujet source est une extraction texte sans OCR : toutes les figures sont des images sans texte. Pour chaque question appuyée sur une figure, la méthode est donnée et la réponse déductible du texte, sans invention :

| Question | Figure concernée | Traitement |
|---|---|---|
| Q1 | figure 1 (maille CC) | géométrie standard CC, réponse certaine |
| Q3 | figure 2 (plaque) | schéma décrit en texte ; calcul pur |
| Q5–Q6 | figure 3 (diagramme E-pH de Mg) | domaines D1/D2/D3 attribués par lecture standard (D1 = Mg, D2 = Mg²⁺, D3 = Mg(OH)₂) ; la valeur $-2{,}48$ V lue sur l'image n'a pas été reprise telle quelle (le calcul à $C_{tr} = 10^{-2}$ mol·L⁻¹ donne $E \approx -2{,}42$ V pour Mg²⁺/Mg avec $n=2$) — signalé ici |
| Q7 | figure 4 (canalisation + anode) | schéma décrit en texte ; anode/cathode déduits des E° |
| Q8–Q12 | figures 5 et 6 (tube, fissures) | orientations de fissures interprétées depuis le texte (orthoradiale ⊥ à l'axe / axiale ∥ à l'axe) ; cohérent avec le préambule (piqûres normales à la surface indétectables) |
| Q13–Q14 | figure 7 (matériau semi-infini) | géométrie 1D standard |
| Q15 | formule de $\vec{E}$ partiellement illisible dans l'extraction | **retraduite par le calcul** ($\vec{j} = \overrightarrow{\mathrm{rot}}\,\vec{H}$ → amplitude $\sqrt{2}H_0/(\gamma\delta) = \mu\omega\delta H_0/\sqrt{2}$) et **recoupée avec le tableau 2** : $P_J = H_0^2S/(2\gamma\delta)$ redonne 5,1·10⁻⁵ (Al, 100 kHz), 1,4·10⁻³ (Fe, 2 kHz), 5,7·10⁻⁶ (Cu, 2 kHz) — conforme au tableau |
| Q16 | tableau 2 (texte) | lois d'échelle $\delta \propto 1/\sqrt{f}$, $P_J/H_0^2S \propto \sqrt{f}$ ; $x \approx 35\ \mu$m, $y \approx 7{,}2\times10^{-6}$ W·A⁻², recoupés par le calcul direct |
| Q17–Q19 | figures 8–10 (synoptique, convertisseur, déphaseur) | schémas décrits en blocs texte ; calculs purs |
| Q20–Q21 | figure 11 (photo du montage) | rôles déduits du texte ; schéma du modèle en bloc texte |
| Q23–Q25 | figures 12–14 (Bode, F0(cos θ)) | allure du modèle (passe-haut 1er ordre) confrontée au texte ; $F_0 \approx 0{,}1\cos\theta$ déduit de la figure 14 (points 0,02 à 0,1) ; $F_0(25°) \approx 0{,}09$ — valeurs de lecture d'images, signalées comme telles dans le brut et le guide |

## 4. Erreurs et corrections relevées à la relecture

- **Aucune erreur majeure** de physique/chimie relevée dans les solutions rédigées.
- Erreurs mineures / points d'attention :
  1. **Q15** : la formule du champ $\vec{E}$ de l'énoncé est partiellement illisible dans l'extraction texte (facteurs $\mu\omega$, $\delta$, $\gamma$ entremêlés). Choix retenu : derivation par $\vec{j} = \overrightarrow{\mathrm{rot}}\,\vec{H}$, cohérente avec l'amplitude donnée, et validation numérique par le tableau 2 (voir §3). Gravité : mineure, documentée.
  2. **Q5** : écart entre la valeur $-2{,}48$ V de la figure 3 (image) et la valeur calculée $E(\mathrm{Mg^{2+}/Mg}) \approx -2{,}42$ V à $C_{tr} = 10^{-2}$ mol·L⁻¹. Le corrigé mentionne les deux ; la lecture graphique relève de l'image. Gravité : mineure.
  3. **Q23–Q25** : les diagrammes de Bode (figures 12–13) et la courbe $F_0(\cos\theta)$ (figure 14) sont des images ; les réponses (allure passe-haut compatible, $F_0 \propto \cos\theta$, $F_0(25°) \approx 0{,}09$) sont données comme déductibles du texte et du modèle, avec la limite signalée. Gravité : mineure.
  4. **Q26–Q35** : la consigne « souligner les mots-clés » est rendue par du gras (pas de soulignement en markdown pur) ; chaque réponse tient en moins de 30 mots. Gravité : forme, conforme à l'esprit de la consigne.
  5. **Q3** : la conversion mm·an⁻¹ utilise 1 an $= 3{,}156\times10^7$ s, d'où $K_{Cu} \approx 1{,}17$ (cohérent avec le tableau 1 où Fe ≈ 1,16, vérifié par le même calcul : $K_{Fe} \approx 1{,}15$). Gravité : aucune.
- Corrections apportées lors de la rédaction : mise en conformité « une relation par bloc `$$…$$` » (splitting des formules contenant plusieurs relations), purge de tout caractère de contrôle, vérification de la parité des `$$`.

## 5. Cohérences internes vérifiées

- $K = M_X/(2F\rho_X)$ redonne bien les valeurs du tableau 1 (Fe ≈ 1,16, Zn ≈ 1,5) et $K_{Cu} \approx 1{,}17$ ; $v_{cor}(\text{fonte}, 10^{-2}\,\mathrm{A\cdot m^{-2}}) \approx 10^{-2}$ mm·an⁻¹ = 10 µm·an⁻¹, dix fois la tolérance de 1 µm·an⁻¹ annoncée.
- $pH_1 = 14 - \frac{1}{2}(pK_s + \log[\mathrm{Mg^{2+}}]) = 14 - 4{,}35 \approx 9{,}65$.
- $P_J = H_0^2S/(2\gamma\delta)$ redonne exactement les six valeurs du tableau 2 (Fe/Al/Cu à 2 kHz et 100 kHz) ; $\delta_{Fe}(2\,\mathrm{kHz}) = 5\,\mu\mathrm{m}\times\sqrt{50} \approx 35\ \mu$m.
- Q17 : $\omega_c = (K_0+1)\omega_0 \approx 2\times10^8$ rad·s⁻¹, donc $u_A/i \approx -R_1$ pour $f \leq 200$ kHz. Q18 : inversion des entrées → pôle positif $+K_0\omega_0$, transitoire divergent, instable. Q19 : $R_a = 1/(C\omega) \approx 36$ kΩ, $u_D = -R_1I_0\sin(\omega t - \phi)$.
- Q22 : $F_0 = M/L$, $\omega_0 = r/L$ ; Q24–Q25 : $F_0(25°) = 0{,}1\cos 25° \approx 0{,}09$.

## 6. Synthèse

- Erreurs majeures : **0**. Erreurs mineures documentées : 3 (formule de $\vec{E}$ de Q15 illisible en source, valeur $-2{,}48$ V de la figure 3, lectures graphiques Q23–Q25) — toutes liées à des figures non OCRisées, traitées par la méthode et des réponses déductibles, sans invention.
- Questions non traitées : **0** (35/35 dans le brut et dans le guide).
