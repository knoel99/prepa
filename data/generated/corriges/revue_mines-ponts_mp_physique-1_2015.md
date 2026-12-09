# Revue — Mines-Ponts MP — Physique 1 2015

Les deux corrigés comportent les **30 questions** du sujet, dans la numérotation de l'énoncé (Q1–Q30, parties I.A, I.B, II, III.A, III.B, IV). La source disponible est l'extraction textuelle du sujet (6 pages). Aucune copie de candidat, aucun corrigé officiel ni rapport de jury de cette session n'a été fourni.

## Lectures qui ne peuvent pas être achevées

| Élément | Statut | Conséquence |
|---|---|---|
| Figure 1 (fusée au décollage) | Image non lisible dans l'extraction texte | Aucune question n'en dépend : les données de la partie I.A (géométrie verticale, $\vec{u}=-u\,\vec{u_z}$, $\vec{v}=v\,\vec{u_z}$) sont entièrement dans le texte. Q1–Q8 traitées normalement. |
| Figure 2 (schéma du moteur ionique) | Image non lisible (symboles atomes/ions/électrons, grilles, aimants) | Le texte décrit intégralement les trois voies d'ionisation (a, b, c), la grille accélératrice et les canons à électrons. Q15–Q27 traitées à partir du texte seul ; aucun contenu de la figure n'est invoqué. |

Aucune valeur numérique, aucun tracé de courbe (Q11) ni aucune lecture graphique n'est demandé sur les figures : la courbe de $\eta(x)$ est décrite analytiquement (maximum 1 en $x=1$, nul en $x=0$).

## Conventions et contrôles

- **Conventions vectorielles** : chapeau de l'énoncé pour les vecteurs unitaires, flèche sinon ; en LaTeX, $\vec{u_z}$ pour la verticale ascendante, $\vec{u}=-u\,\vec{u_z}$ (vitesse d'éjection relative), vitesse absolue du gaz éjecté $v-u$ selon $\vec{u_z}$ (Q1–Q2, Q9).
- **Signe de la poussée** : $F = D_m u > 0$, décollage si $D_m u > m_0 g$ (Q3). Le terme $-D_m u$ dans le bilan de quantité de mouvement provient de la vitesse absolue du gaz $(v-u)$, pas de la vitesse relative seule (piège signalé dans le guidé, Q2).
- **Q7** : $\Delta V_1 = 4{,}00\ln(134/34) = 5{,}49\ \text{km/s}$, $\Delta V_2 = 4{,}00\ln(34/14) = 3{,}55\ \text{km/s}$, total $9{,}04\ \text{km/s}$, **égal** au mono-étage $4{,}00\ln(134/14) = 9{,}04\ \text{km/s}$ (masses sèches finales identiques, 14 t) — résultat vérifié par le calcul et expliqué (le staging ne gagne que la structure larguée).
- **Q8** : $m_c = m_u(e^{\Delta V/u}-1)$ : $1{,}25\cdot 10^{3}$ kg (chimique, $u=4{,}00$ km/s) et $142$ kg (ionique, $u=20{,}0$ km/s).
- **Q14** : masse molaire des produits de combustion H2O, $M = 18\ \mathrm{g\cdot mol^{-1}}$ (réaction stœchiométrique 2H2 + O2 → 2H2O) ; $v_{max} = 3{,}11\cdot 10^{3}\ \text{m/s}$, $I_s = 317$ s.
- **Q16–Q17** : $\sigma = -j\,ne^2/(m_e\omega)$ (imaginaire pur, plasma non collisionnel) ; dispersion $k^2c^2 = \omega^2-\omega_p^2$, $\omega_p^2 = ne^2/(\varepsilon_0 m_e)$ ; $\rho=0$ par $\mathrm{div}\,\vec{E}=0$ (onde plane selon $x$, champ selon $y$).
- **Q19, Q21, Q22** : $\omega_c = eB_0/m_e = 3{,}51\cdot 10^{10}\ \text{rad/s}$ à 0,20 T ($T = 1{,}79\cdot 10^{-10}$ s) ; $n_{max} = \varepsilon_0 B_0^2/m_e = 3{,}89\cdot 10^{17}\ \text{m}^{-3}$ ; photon à $\omega_c$ : $f = 5{,}59$ GHz, $E = 2{,}31\cdot 10^{-5}$ eV $\ll 12{,}0$ eV → voie c négligeable.
- **Q25–Q26** : $F = \frac{2\pi\varepsilon_0 N D^2 V_a^2}{9d^2} = 4{,}26\cdot 10^{-3}$ N ; $v = \sqrt{2eV_a/\mu} = 3{,}21\cdot 10^{4}\ \text{m/s}$ avec $\mu = M_{Xe}/N_A = 2{,}18\cdot 10^{-25}$ kg ; $I = 9{,}77\cdot 10^{-2}$ A, $D_m = 1{,}33\cdot 10^{-7}\ \mathrm{kg/s}$, $m_{Xe}(90\ \text{j}) = 1{,}03$ kg ; $P_{cin} = \frac{1}{2}D_m v^2 = I V_a = 68{,}4$ W (cohérence croisée des trois expressions vérifiée).
- **Q28–Q30** : $E_c = -E_m$ en orbite circulaire ; $r = 6{,}67\cdot 10^{6}$ m, $GM_t = gR_t^2 = 3{,}98\cdot 10^{14}\ \mathrm{m^3/s^2}$ ; $\Delta E_m = -2{,}24\cdot 10^{4}$ J par tour de 20 m ; poussée minimale $F_{min} = |\Delta E_m|/(2\pi r) = 0{,}534$ mN $\ll F = 4{,}26$ mN → maintien assuré (marge ×8 ; contrôle par les puissances : 4,12 W dissipés contre 32,9 W disponibles, $T = 5{,}42\cdot 10^{3}$ s, $v = 7{,}73$ km/s).
- **Forme** : en-têtes conformes, une seule relation par bloc `$$…$$` (pas de chaînes d'égalités ni de relations séparées par virgule sur une même ligne), aucun environnement ou macro LaTeX interdite, pas de caractères de contrôle ; 30 `### Q<n>` et 30 `#### Solution` dans chaque corrigé ; le guidé comporte une indication repliée avant chaque solution et mesure 1,49 × le brut.

Pas d'erreur majeure ou mineure identifiée dans les résultats déductibles du texte. Les limites documentaires (figures 1 et 2 illisibles) sont comptées à part et n'affectent aucune réponse.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
