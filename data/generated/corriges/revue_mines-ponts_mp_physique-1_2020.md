# Revue — Mines-Ponts MP Physique 1 2020 (corrigés brut et guidé)

Relecture des deux corrigés rédigés pour `mines-ponts_mp_physique-1_2020` (source : `data/sources/annales/mines-ponts_mp_physique-1_2020/sujet.txt`, lu en entier, 9 pages + feuille réponse).

## Couverture

- **29 questions traitées** dans le brut et dans le guidé (29 `### Qn` / 29 `#### Solution` chacun) : Q1 à Q15 (partie I, couleur de la Lune éclipsée), Q16 à Q29 (partie II, écho de Chichén Itzá). Aucune question sautée.
- Numérotation exacte du sujet (`### Q1` … `### Q29`), titres de parties repris (`## Partie I — …`, `## Partie II — …`).
- Sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; en-têtes conformes (`# Mines-Ponts MP — Physique 1 2020 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`). Pas de `meta.json` (hors périmètre demandé).
- Guide : 1 à 2 blocs `> [!INDICATION]` gradués avant chaque `#### Solution` (aucun ne donne le résultat), blocs `[!METHODE]`/`[!PIEGE]` ponctuels, rappels et compléments de cours par partie ; taille 27 128 octets ≈ **1,32 × le brut** (20 522 octets), conforme au requis ≥ 1,2×.
- LaTeX : aucun `\begin{align}`, `\newcommand`, TikZ, aucune matrice ; `$$` par paires, **une relation par bloc** ; résultats finaux en `\boxed{…}`. Aucun caractère de contrôle dans les trois fichiers (balayage des plages `\x00–\x08`, `\x0b`, `\x0c`, `\x0e–\x1f`, `\x7f` : 0 occurrence).

## Limites de la source et hypothèses (principales)

Le `sujet.txt` est une extraction texte **sans OCR des figures** et avec plusieurs formules partiellement perdues. Conséquences, traitées selon la règle « méthode + réponse déductible, limite signalée, rien d'inventé » :

1. **Figures 1, 2, 3, 4, 6, 7, 11 (schémas)** : décrits textuellement ; Q1 (position dans la chronologie) et Q14 (schéma du rayon rasant) donnent la réponse déductible du texte.
2. **Figure 5 (spectres solaire et d'atténuation)** : image non OCRisée ; Q15 donne la méthode (produit point par point des deux graphes) et un tableau de lectures **approchées** (400/500/600/700 nm), signalées comme telles ; la conclusion (Lune rouge sombre) est déductible de la forme des courbes (atténuation nulle dans le bleu, croissante vers le rouge).
3. **Figure 8 (spectre du sifflement)** : Q16 lit $f_1 = 5$ kHz et pic 2 à 10 kHz, niveau −50 dB (le « 10^0,5 ≈ 3,16 » de l'énoncé confirme le facteur $10^{2{,}5} = 316$) : $a_2 ≈ 0{,}32$ mV.
4. **Figures 9 et 10 (sonogrammes)** : images non OCRisées ; Q18 est déductible du texte ($N = \tau f_M = 1750$) ; Q19 est entièrement déductible (condition $\tau_d \geq f_1 T_a^2$, deux droites décrites) ; Q20 (durée du chant du quetzal et fréquences à $t = 140$ ms) donne la méthode de lecture et des ordres de grandeur ($\tau_q ≈ 0{,}5$ s, $f_{q,i} ≈ i f_{q,1}$ avec $f_{q,1}$ de l'ordre du kHz) **signalés comme lectures approchées d'une image** — aucune valeur graphique chiffrée inventée au-delà de cet ordre de grandeur.
5. **Figure 12 ($g(n)d_n$ en fonction de $d_n$)** : image non OCRisée ; Q26–Q27 utilisent les valeurs extrêmes lisibles (≈ 20 m pour $d_n = 20$ m, ≈ 50 m et ≈ 14 m pour $d_n = 50$ m), recoupées par le calcul exact ($d_N ≈ 50{,}1$ m, $g(n)d_n$ de 19,7 à 14,7 m) — cohérence à 20 % près, conforme à la tolérance de l'énoncé.
6. **Formule intégrale de la déviation (Q12)** : partiellement illisible dans l'extraction ; la forme demandée par l'énoncé, $\theta_d(Z_0,\lambda) \approx \xi(Z_0)(a + (r/\lambda)^2)$ avec $\xi(Z_0) \propto \sqrt{R_T/H_c}\,e^{-2Z_0/H_c}$, est établie par le calcul (changement de variable $v = 2Z_0(u-1)/H_c$, intégrale de Gauss), et le maximum est en $Z_m = 0$ (rayon rasant), comme attendu physiquement. Le préfacteur exact dépend de la forme imprimée de l'intégrale (lisible seulement en partie) ; les valeurs numériques de l'énoncé ($\theta_d(Z_m,\lambda_m) ≈ 700''$, $|\Delta\theta_d| ≈ 0{,}25''$) sont reprises telles quelles.
7. **Q14** : les angles imprimés sont lus tels quels dans l'extraction, $\theta_T ≈ 570''$ et $\theta_S ≈ 160''$ ; le critère géométrique $\theta_{d,M} \geq \theta_T - \theta_S = 410''$, satisfait puisque $\theta_{d,M} = 700''$, donne la réponse **oui** (cohérente avec la suite du sujet, Q15, et avec l'observation : la Lune éclipsée est visible et rouge).

## Vérifications de cohérence effectuées

- **Q2** : $\theta_d ≈ 4\times10^{-14}$ rad, $a_d ≈ 15$ µm, à comparer à $2R_L ≈ 3{,}5\times10^{6}$ m — la diffraction est négligeable.
- **Q3–Q4** : $H_c = 8{,}31×293/(0{,}029×9{,}80) ≈ 8{,}6$ km ; $\rho_a(0) ≈ 1{,}2$ kg/m³ ; $Z/H_c ≈ 1{,}03$ à l'Everest → $\rho_a ≈ 0{,}4$ kg/m³ (réel : 0,45 kg/m³ à 321 hPa et −23 °C) — cohérence d'ordre de grandeur, modèle isotherme non réaliste.
- **Q6** : $E_m = \sqrt{2\mu_0 c I_0} = \sqrt{600} ≈ 24$ V/m avec $\mu_0 ≈ 10^{-6}$ H/m (donnée de l'énoncé).
- **Q16–Q18** : $10^{2{,}5} = 316$ → $a_2 ≈ 0{,}32$ mV ; $f_{e,\min} = 20$ kHz ; $T_a = 10$ ms ; $N = 0{,}5×3500 = 1750$.
- **Q25–Q27** : $d_n^2 = a^2+2abn+2b^2n^2$ ; $d_{n+1}^2-d_n^2 = 2b(a+b(2n+1))$ ; $g(n) = a/(a+b(2n+1))$ ; $c_s/(2ab) = 340/10{,}52 ≈ 32{,}3$ Hz ; $d_N ≈ 50$ m, $t_1 ≈ 0{,}118$ s, $t_N ≈ 0{,}294$ s, durée ≈ 0,176 s ; $\nu_1(t_1) ≈ 6{,}4×10^2$ Hz, $\nu_1(t_N) ≈ 4{,}5–4{,}7×10^2$ Hz (calcul exact 638/475 Hz, lecture fig. 12 ~650/440 Hz : écart < 20 %).
- **Q28–Q29** : les quatre harmoniques de l'écho (jusqu'à ≈ 2,6 kHz) balaient les mêmes ordres de grandeur que le sonogramme du quetzal ; écart d'un facteur ~1,5–2, non négligeable, réduit par un chant d'adulte plus grave.

## Erreurs trouvées et corrigées pendant la relecture

- Aucune erreur de physique relevée sur les 29 solutions après relecture. Points sensibles explicités dans le guidé (`[!PIEGE]`/`[!METHODE]`) : conversion dB → amplitude ($10^{G/20}$ et non $10^{G/10}$), $\Delta f = 1/T_a$ (dépend de $T_a$, pas de $\tau$), $N = \tau f_M$ indépendant de $T_a$, différence des carrés pour $d_{n+1}-d_n$, critère d'éclairement $\theta_{d,M} \geq \theta_T - \theta_S$, produit spectre solaire × atténuation en Q15.
- Aucun caractère de contrôle ni artefact d'encodage dans les trois fichiers (balayage final : 0 occurrence).

## Questions non traitées / non vérifiables

Aucune question non traitée. Non vérifiables sur la seule source texte : le contenu graphique des figures 5, 8, 9, 10 et 12 (décrit, lu de manière approchée, valeurs non inventées au-delà des ordres de grandeur) ; la forme exacte de l'intégrale de déviation imprimée en I.E. (résultat en $\xi(Z_0)(a+(r/\lambda)^2)$ établi par le calcul, maximum en $Z_m = 0$) ; les valeurs imprimées $\theta_T ≈ 570''$, $\theta_S ≈ 160''$ reprises telles quelles.

## Bilan de la revue

- Erreurs majeures : 0. Erreurs mineures corrigées : 0. Questions non traitées : 0.
- Hypothèses documentées : lectures approchées des figures non OCRisées (Q15, Q16, Q20, Q26–Q27) ; forme de l'intégrale de Q12 restituée par le calcul ; angles de Q14 repris tels que imprimés dans l'extraction.
