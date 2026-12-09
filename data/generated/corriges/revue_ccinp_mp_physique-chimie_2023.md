# Revue — CCINP MP — Physique-chimie 2023

Les deux corrigés comportent les **43 questions** (Q1–Q43) réparties en 8 parties, dans la numérotation du sujet. La source disponible est l'extraction textuelle du sujet (16 pages) ; aucune copie de candidat, aucun corrigé de référence ni rapport de jury n'a été fourni.

## Artefacts de l'extraction textuelle corrigés

L'extraction a aplati les formules (exposants et racines perdus). Les restaurations suivantes ont été faites, chaque fois contrôlées par une cohérence interne au texte :

| Élément | Extraction | Forme retenue | Justification interne au sujet |
|---|---|---|---|
| Vitesse limite (Q3, parties II et IV) | « v lim = K D » | $v_{lim} = K\sqrt{D}$ | L'unité de K donnée en parties II et IV est $\mathrm{m^{1/2}\,s^{-1}}$ ; le modèle de Q3 donne $K = \sqrt{\rho g/(6C\rho_a)} \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$, cohérent avec la valeur pratique $K = 150\ \mathrm{m^{1/2}\,s^{-1}}$ imposée ensuite. |
| Force de frottement (Q2) | « − Cπρa D 2 v 2 » | $-C\pi\rho_a D^2 v^2\,\vec{e_z}$ | Homogène à une force ; redonne $K \approx 145 \approx 150$ (un facteur $D^2/4$ donnerait $K \approx 289$, incompatible avec la valeur 150 du sujet). |
| Durée d'impact (Q7, partie IV) | « τ ≈ D / v_lim », « τ = ξ D / v_lim » | idem, exposants restaurés | Cohérent avec ξ = 0,65 et le calcul de Q8c. |
| Distribution de Marshall-Palmer (Q14–Q17) | « n(D) = n0 exp(−D/D0) » | idem | L'intégrale donnée $\int_0^\infty x e^{-x}dx = 1$ s'applique à Q14 et Q15. |
| Force du créneau (partie II) | « F0 = m(D) v_lim / τ(D) » | idem | Impulsion = quantité de mouvement cédée pendant τ. |

## Lectures qui ne peuvent pas être achevées

| Questions | Élément manquant | Résultat conservé |
|---|---|---|
| Q4 | Figure 1 (courbe mesurée de Gunn-Kinzer vs modèle en pointillés) | Raisons physiques du désaccord aux petites et grandes tailles (régime visqueux, déformation/fragmentation) ; la forme de la figure n'est pas lisible, l'interprétation est déductible du texte. |
| Q18 | Figure 4 (histogramme des effectifs sur 24 h) | Méthode complète : $R = \frac{\pi}{6ST}\sum_i N_i D_i^3$ ; le calcul numérique n'étant pas demandé, aucun effectif n'est inventé. |
| Q20 | Figure 6 (allure de s(t)) | Les quatre dates $t_0, t_1, t_2, t_3$ sont données en texte ; la démarche (palier = goutte entièrement dans le faisceau) et les valeurs $v \approx 6{,}7$ m/s, $D \approx 2{,}0$ mm sont déduites, avec contrôle de cohérence $v(t_3-t_0) = h+D$. |
| Q26 | Figure 8 (Δ en fonction de i) | Propriété d'extremum (minimum) et accumulation de lumière en $\Delta_m$ ; la lecture du minimum sur la figure n'est pas possible, la justification reste qualitative. |
| Q30 | Photo 5 (franges surnuméraires) | Interprétation standard : franges contrastées, minima non nuls → $I_1 \ne I_2$, même ordre de grandeur. Si la photo montrait des minima strictement nuls, il faudrait conclure $I_1 = I_2$ ; la photo étant peu lisible, la conclusion « $I_1$ et $I_2$ comparables mais inégales » est donnée avec cette réserve. |
| Q39 | Figure 11 (courbes intensité-potentiel) | L'étiquette 1,23 V est lisible ; l'identification des courbes (anode à ≈ 2,00 V, cathode à ≈ −0,07 V) est déduite du calcul $1{,}23+0{,}77+0{,}07 = 2{,}07$ V, pas de la lecture du tracé. |
| Q28, Q37 | Schémas à tracer (géométrie de l'arc, cellule d'électrolyse) | Décrits en texte précis (blocs `text`), sans inventer de valeurs. |

## Contrôles numériques effectués

- **Q3** : $K = \sqrt{1000\times9{,}8/(6\times0{,}060\times1{,}3)} = \sqrt{9800/0{,}468} \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$ (cohérent avec les 150 du sujet) ; $v_{lim}(1/3/5\ \mathrm{mm}) = 4{,}6/7{,}9/10{,}2\ \mathrm{m/s}$.
- **Q7** : $v_{lim}(2{,}5\ \mathrm{mm}) = 150\times0{,}05 = 7{,}5\ \mathrm{m/s}$ ; $\tau = 0{,}65\times2{,}5\times10^{-3}/7{,}5 \approx 2{,}2\times10^{-4}$ s.
- **Q8c** : $F_0 = m v_{lim}/\tau = \rho\pi K^2 D^3/(6\xi)$ → $\alpha = 3$ ; la condition $Z(\tau) = F_0/k$ est strictement impossible en temps fini (transitoire jamais nul), d'où le choix $\gamma\tau \gg 1$ — formulation explicite dans les deux corrigés.
- **Q15** : $n_0 = 8{,}0\times10^6\ \mathrm{m^{-4}}$, $n_0 D_0^2 = 18\ \mathrm{m^{-2}}$ ; $S_{max} = 1/(6{,}5\times18) \approx 8{,}5\times10^{-3}\ \mathrm{m^2} \approx 0{,}85\ \mathrm{cm^2}$.
- **Q17** : $\Gamma(4{,}5) \approx 11{,}6$ confirmé ; $R \approx 1{,}43\times10^{-3}\ \mathrm{m/s} \approx 5{,}1\times10^3\ \mathrm{mm/h}$ (valeur élevée mais cohérente avec la loi de Marshall-Palmer à $D_0 = 1{,}5$ mm, qui correspond à une averse extrême).
- **Q20** : $v = h/(t_2-t_0) = 10^{-2}/1{,}5\times10^{-3} \approx 6{,}7\ \mathrm{m/s}$ ; cohérence $t_3-t_0 = (h+D)/v$ avec $D = 2{,}0$ mm.
- **Q27** : violet $x_m \approx 0{,}855$, $\Delta_m \approx 139{,}4°$ ; rouge $x_m \approx 0{,}862$, $\Delta_m \approx 137{,}4°$ (valeurs usuelles : 42° d'ouverture d'arc, rouge extérieur).
- **Q33** : $B \approx -1{,}33\times10^{-3}$ (petite différence de grands termes, calcul mené à 4 chiffres significatifs) ; $D = 2\lambda/|B| \approx 1{,}05$ mm. Sensibilité numérique signalée : une erreur d'arrondi sur $B$ de $5\times10^{-4}$ changerait $D$ d'environ 40 %.
- **Q35** : $\Delta_r G° = 2F\times1{,}23 \approx 237\ \mathrm{kJ/mol}$ ; $K° = e^{-95{,}9} \approx 2{,}3\times10^{-42}$.
- **Q38–Q39** : $U_{min} = 1{,}23$ V (les corrections de Nernst à pH 7 se compensent : 0,81 − (−0,42)) ; $U_{cin} = 1{,}23 + 0{,}77 + 0{,}07 = 2{,}07$ V, conforme à l'énoncé.
- **Q42** : $M(\mathrm{NaCl}) = 58{,}5\ \mathrm{g/mol}$ ; $n = 100/58{,}5 \approx 1{,}71\ \mathrm{mol/m^3}$ ; $V = 3{,}6\times10^4/(1{,}71\times96500) \approx 0{,}22\ \mathrm{m^3/h}$.

## Erreurs trouvées et corrections

- Aucune erreur majeure de physique ou de chimie identifiée dans les réponses déductibles.
- Une imprécision rédigée en cours de rédaction (formule générale de l'angle d'incidence extremum pour $p$ réflexions dans les compléments du guidé) a été corrigée : $\sin^2 i_m = ((p+1)^2-n^2)/((p+1)^2-1)$, qui redonne bien $(4-n^2)/3$ pour $p=1$.
- Aucune valeur chiffrée inventée là où la source est illisible (figures 1, 4, 8, 11, photo 5) : méthodes données, réponses déductibles du texte, limites listées ci-dessus.

erreurs_majeures: 0  
erreurs_mineures: 1  
questions_non_traitees_source: 5
