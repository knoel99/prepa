# Revue — Mines-Ponts PC — Physique 2 2015

Les deux corrigés (brut et guidé) comportent les **25 questions** du sujet, dans la numérotation exacte de l'énoncé, avec les titres des trois parties. La source est l'extraction textuelle de l'énoncé (7 pages) ; les figures 1 à 4 et les deux photos y sont des images non OCRisées. Aucune copie de candidat, aucun corrigé officiel ni rapport de jury de cette session n'étaient disponibles.

## Lectures qui ne peuvent pas être achevées

| Questions | Élément manquant | Résultat conservé |
|---|---|---|
| Q5–Q8 | Schéma de la figure 1 (bulle en déplacement) | La géométrie est entièrement décrite dans le texte (bulle homogène de volume $V_0$, masse volumique $\rho_0$, à l'équilibre en $z_0$, déplacée en $z_0+\xi$, égalité des pressions à l'interface, évolution adiabatique). Toute la chaîne $\delta V \to \Pi \to N^2$ est déductible du texte. |
| Q16 | Figure 2 (angles $\theta$, $\varphi$ du vecteur d'onde) | Définitions usuelles retenues ($\theta$ avec la verticale, $\varphi$ azimut) ; composantes $k_x = k\sin\theta\cos\varphi$, etc. standards. |
| Q18, Q19, Q22, Q23 | Diagrammes de Hövmöller figure 4-a, b, c, d (lignes pointillées, graduations partielles seules lisibles) | Méthodes complètes : $T$ lu sur 4-d ; pentes $r_i = \Delta q_i/\Delta t = c_i = \omega/k_i$ ; $\omega \simeq N|r_z|/\sqrt{r_x^2+r_z^2}$ (forme donnée par l'énoncé en Q21) ; $\lambda_i = 2\pi r_i/\omega$ ; $\theta = \arctan(|r_z|/|r_x|)$. **Aucune valeur de pente n'est inventée** : seules sont utilisées la borne théorique $T \geqslant 2\pi/N \approx 425$ s et les échelles d'axes lisibles ($x \sim 0{,}8$–$1{,}2\cdot10^4$ m, $y \sim 0{,}6$–$1{,}4\cdot10^4$ m, $z \sim 1000$–$3000$ m, $t \sim 1500$–$3000$ s, amplitude $\sim \pm 0{,}2\ \mathrm{m\cdot s^{-1}}$). |
| Q22, Q23 | Coupe de la vallée (figure 3) et échelles exactes des figures 4 | La comparaison $\theta \approx \delta$ est donnée comme conclusion attendue, avec $\delta = \arctan(\Delta z/\Delta x)$ moyenne à mesurer sur la figure 3 ; la cohérence de $\lambda_x$, $\lambda_z$ avec la topographie est argumentée qualitativement (largeur / hauteur de la vallée). |
| Q24, Q25 | Photos 1 et 2 | Explications qualitatives étayées par le modèle de la partie I (Q8, $N^2 > 0$ → oscillations de rappel) et par le texte de l'énoncé (définition d'une onde orographique, refroidissement adiabatique et point de rosée). |

En Q18, la réponse « oui » à la déductibilité de la direction par rapport à la verticale repose sur $\omega = N\sin\theta$ (Q17) avec $N$ fixée par l'énoncé ; l'azimut et le sens ne sont pas déductibles de $T$ seule, ce qui est dit explicitement dans les deux corrigés.

## Conventions et contrôles

- **Q1–Q2** : $T_0 = 288{,}15$ K (15 °C) ; $\chi = gM/(RC) \approx 5{,}70$ ; pressions calculées $p(z) = p_0(T/T_0)^\chi$ : 893 hPa à Chamonix (1050 m), 555 hPa au Mont-Blanc (4810 m).
- **Q3** : indice polytropique $\alpha = \chi/(\chi-1) \approx 1{,}21$, encadré par 1 et $\gamma = 1{,}40$ (gaz diatomique), conforme à l'inégalité demandée par l'énoncé.
- **Q4** : masse de la troposphère évaluée avec $p(z_{\mathrm{tr}}) \approx 197$ hPa retenu ($m_{\mathrm{tr}} \approx 4{,}3\cdot10^{18}$ kg) ; la variante $p(z_{\mathrm{tr}})$ négligée ($5{,}3\cdot10^{18}$ kg) est indiquée entre parenthèses. La simplification $(R_T+z)^2 \approx R_T^2$ (12 km ≪ 6400 km) est justifiée.
- **Q5–Q8** : $\chi_S = 1/(\gamma p_0)$ pour un gaz parfait en adiabatique réversible ; signes vérifiés (bulle montante → détente, $\delta V > 0$) ; $N^2 > 0$ pour une stratification stable ($\mathrm{d}\rho/\mathrm{d}z < 0$), cohérent avec l'hypothèse « $N$ réelle » de l'énoncé. La forme de Q8 ($\eta = g/\rho_0$) redonne bien Q7 par substitution.
- **Q9–Q13** : chaîne Boussinesq cohérente avec l'équation de propagation écrite dans l'énoncé (Q13) ; hypothèses listées à chaque étape (fluide parfait, linéarisation, $\mathrm{div}\vec{v}=0$, inertie en $\rho_0$, $N$ uniforme). La relation (1) est retrouvée à l'ordre linéaire.
- **Q14–Q17** : substitution de l'onde plane ; $\omega^2 = N^2 k_h^2/k^2$ ; $\omega \leqslant N$ (coupure) ; $\omega = N\sin\theta$ ; $\vec{v_g} \perp \vec{k}$ vérifié par le calcul du gradient.
- **Q21** : l'hypothèse $k_y \approx 0$ (propagation dans le plan $(x,z)$) est celle du « cas étudié » de l'énoncé, qui donne précisément la formule $\omega \simeq N\sqrt{r_z^2/(r_x^2+r_z^2)}$.
- **Mise en forme** : une seule relation par bloc `$$…$$` ; pas de `\begin{align}`, `\newcommand`, tikz ; pas de matrice (pmatrix non nécessaire ici) ; résultats finaux en `\boxed{…}` ; en-têtes conformes (`· Corrigé` / `· Corrigé guidé`), avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guide ; `### Q<n>` puis `#### Solution` pour chacune des 25 questions ; le guidé comporte un bloc `> [!INDICATION]` avant chaque solution et des rappels de cours par partie, pour une taille d'environ 1,4 fois celle du brut.
- Aucune erreur majeure ni mineure identifiée dans les résultats déductibles du texte. Les limites documentaires sont comptées à part : une question est comptée ci-dessous lorsque la valeur numérique demandée (lecture graphique) ne peut pas être livrée faute de figure lisible, même si la méthode est complète.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 4
