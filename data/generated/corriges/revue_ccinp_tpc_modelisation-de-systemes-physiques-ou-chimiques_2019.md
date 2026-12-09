# Revue — CCINP TPC — Modélisation de systèmes physiques ou chimiques 2019

Les deux corrigés comportent les **43 questions** du sujet (Q1–Q43), dans la numérotation de l'énoncé. La source disponible est l'extraction textuelle du sujet (`sujet.txt`, 10 pages, aide-mémoire numpy en annexe). Aucune copie de candidat, correction de référence ou rapport de jury n'a été fourni.

## Lectures qui ne peuvent pas être achevées

| Questions | Élément manquant | Résultat conservé |
|---|---|---|
| Q5, Q7, Q11 | Tracé qualitatif demandé (aucune figure numérique lisible) | Description du tracé attendu : sinusoïde d'amplitude $R_0$, valeur $x_0$ à $t=0$, période $2\pi/\omega_0$ (Q5) ; $E$ constante, $K$ et $U$ en opposition de phase à $2\omega_0$ (Q7) ; enveloppes $\pm R_d e^{-\zeta\omega_0 t}$ et pseudo-période $2\pi/\omega_d$ (Q11). Aucun point de courbe inventé. |
| Q15 | Courbe de la figure 2 (image) | Les coordonnées des deux points indiqués sont données en texte dans la légende — $(4{,}004004\ \text{s} ; 0{,}014602\ \text{m})$ et $(8{,}008008\ \text{s} ; 0{,}010661\ \text{m})$ — et utilisées telles quelles : $\tau_d = 4{,}004004$ s, $\zeta \approx 0{,}05$, $\omega_0 \approx 1{,}5707$ rad/s, $k \approx 2{,}71\times10^5$ N/m, $\gamma \approx 1{,}73\times10^4$ N·s/m. Seule l'allure de la courbe (maxima successifs aux deux points) est lue sur la figure, comme le demande l'énoncé. |
| Q42 | Courbes de la figure 5 (image) | Seule l'échelle des axes est lisible ($|e_x|$ jusqu'à $1{,}5\times10^{-3}$ m, $t$ jusqu'à 60 s). La conclusion donnée — croissance séculaire de l'erreur d'Euler, erreur de Leapfrog bornée et très inférieure — est déduite de Q37–Q41 (ordre, dérive d'énergie, réversibilité) et non d'une lecture de courbe ; aucune valeur de courbe n'est attribuée. |
| Q1, Q23, Q25 | Schémas des figures 1, 3, 4 (images) | Le modèle (masse $m$, ressort $k$, amortisseur $\gamma$, excitation $F_{exc}$ selon $Ox$) et les schémas de discrétisation (Euler : $x$ et $v$ au même instant ; Leapfrog : $v$ aux demi-pas) sont entièrement décrits en texte dans l'énoncé. |

## Conventions et contrôles

- **Q15 :** les deux points de la figure 2 sont traités comme deux maxima successifs, comme l'indique l'énoncé de Q14 ($t_2 - t_1 = \tau_d$) ; la formule exacte $\ln(x_1/x_2) = 2\pi\zeta/\sqrt{1-\zeta^2}$ et l'approximation (8) donnent le même $\zeta \approx 0{,}05$ à $10^{-4}$ près. Unité : $m = 110$ t $= 1{,}1\times10^5$ kg (contrôle : $\omega_0 \approx \pi/2$ rad/s, cohérent avec une pseudo-période $\approx 4$ s).
- **Q17 :** la phase $\varphi$ est définie par $\tan\varphi = 2\zeta\omega_0\omega/(\omega_0^2-\omega^2)$, signe cohérent avec la convention $x_{exc} = X\cos(\omega t - \varphi)$ de l'énoncé.
- **Q20 :** $r = (2\pi/8)/\omega_0 \approx 0{,}5$, comparé à $r_{res} = \sqrt{1-2\zeta^2} \approx 1$ ; $M \approx 1{,}33$ — conclusion : pas de résonance, amplitude du même ordre que la flèche statique.
- **Q25–Q29 :** la formule (14) est retrouvée en centrant $v_n \approx (v_{n-1/2}+v_{n+1/2})/2$ dans l'amortissement ; cohérence des signes vérifiée ($\gamma/(2m) = \zeta\omega_0$, $k/m = \omega_0^2$). En Q26–Q27, l'énergie est évaluée à l'indice $i$ car en Leapfrog $x[i+1]$ et $v[i+1]$ ne sont pas au même instant ; en Q35, l'indice maximal commun aux deux algorithmes est $N-2$ (boucle Leapfrog remplissant $E[0 \dots N-2]$, Euler $E[0]$ initialisé à part puis $E[1 \dots N-1]$), d'où `ema(d, dref, n)`.
- **Q37 :** rapports du tableau 2 vérifiés — Leapfrog : EMA/$\Delta t^2 \approx 33{,}5$ J/s² constant (ordre 2) ; Euler : EMA/$\Delta t$ du même ordre de grandeur sur les quatre lignes (ordre 1).
- **Q38 :** $E_{n+1} - E_n = \frac{1}{2}k\Delta t^2(\omega_0^2 x_n^2 + v_n^2) \geq 0$ (termes croisés $x_n v_n$ compensés car $m\omega_0^2 = k$) ; dérive totale en $\mathcal{O}(\Delta t)$ sur $t_{max}/\Delta t$ pas, cohérente avec l'ordre 1 du tableau 2.
- **Q40–Q41 :** test de réversibilité en posant un pas $+\Delta t$ puis $-\Delta t$ : Euler $\bar{x}_n = x_n(1+\omega_0^2\Delta t^2) \neq x_n$ (non réversible), Leapfrog $\bar{x}_n = x_n$ et $\bar{v}_n = v_n$ (réversible). Calculs refaits deux fois, signes contrôlés.
- **Mise en forme :** une seule relation par bloc `$$…$$`, pas de `\begin{align}`, `\newcommand` ni TikZ, résultats finaux en `\boxed{…}`, blocs de code en ` ```python `, en-têtes et sections conformes au gabarit (43 `### Q<n>` suivis de `#### Solution` dans le brut ; `> [!INDICATION]` avant chaque solution dans le guidé, taille du guidé ≈ 1,3 × celle du brut). Aucun caractère de contrôle dans les trois fichiers. Pas de `meta.json` produit (hors consigne de ce lot).

## Erreurs trouvées et corrections apportées

- Aucune erreur majeure identifiée dans les résultats déductibles du texte.
- Q15 : le choix de prendre les deux points comme maxima successifs est explicité (et non une lecture de courbe) ; la valeur de $\gamma$ est arrondie à $1{,}73\times10^4$ N·s/m (valeur exacte $1{,}73\times10^4$ à $10^{-2}$ près selon la valeur de $\zeta$ retenue).
- Q35 : l'interprétation « indice maximal $N-2$ » est justifiée par le remplissage des tableaux dans chaque boucle ; l'appel `ema(E, E_ana, N-1)` est précisé pour lever l'ambiguïté.
- Q42 : la limite documentaire (courbes de la figure 5 en image) est signalée dans les deux corrigés ; la réponse donnée est la conclusion déductible de Q37–Q41, sans valeur inventée.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
