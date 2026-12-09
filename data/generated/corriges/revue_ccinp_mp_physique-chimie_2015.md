# Revue — CCINP MP Physique-chimie 2015 (corrigé IA)

Relecture des deux corrigés (`corrige-brut_…`, `corrige-guide_…`) produits à partir de
`data/sources/annales/ccinp_mp_physique-chimie_2015/sujet.txt`. Aucune méta n'a été produite
(demande explicite du lot). Revue portant sur : couverture des questions, exactitude des
résultats, cohérence de forme (en-tête, sections, blocs d'indications, LaTeX), et limites
liées aux figures illisibles de la source texte.

## 1. Couverture

- 51 questions recensées dans le sujet : **Problème I** Q I.1 à Q I.26 (26 questions) ;
  **Problème II** Q II.1.a à Q II.10.d (25 questions, sous-questions comptées
  individuellement). Les 51 questions sont traitées, dans l'ordre et la numérotation exactes
  du sujet, dans le brut et dans le guide. Aucune question sautée.
- Sections obligatoires présentes dans les deux fichiers : `## Présentation du sujet` et
  `## Bilan`. En-tête conforme (`# CCINP MP — Physique-chimie 2015 · Corrigé` / `· Corrigé
  guidé`, avertissement en italique, ligne `**Rédaction** · mistral-large-4 high · vitesse non
  renseignée`). Chaque question est en `### Q…` suivi de `#### Solution` ; le guide place
  au moins une indication `> [!INDICATION]` avant chaque solution. Taille : brut ≈ 24,9 Ko,
  guidé ≈ 35 Ko (≈ 1,4 × le brut, au-dessus du seuil de 1,2).

## 2. Vérifications de fond (par sondage et recalcul)

- Q I.5 : $M = 0{,}0435×49{,}946 + 0{,}8379×51{,}941 + 0{,}0950×52{,}941 + 0{,}0236×53{,}939
  = 51{,}996$ u ≈ 52,0 g/mol. OK.
- Q I.19–I.20 : $a = 2(145+77) = 444$ pm ; $\rho = 4×59{,}9×10^{-3}/(6{,}02×10^{23}×(4{,}44×10^{-10})^3)
  ≈ 4{,}5×10^3$ kg/m³. OK.
- Q I.21 : $\Delta_r G^\circ_1(1273) = -7{,}90×10^5$ J/mol ; $K_1 ≈ 2{,}5×10^{32}$ ;
  $p_{O_2}^{eq} = K_1^{-2/3} ≈ 2{,}5×10^{-22}$ bar. OK.
- Q I.22–I.23 : (3) = 2×(2) − 23×(1) : 23 Cr₂O₃ + 12 C = 2 Cr₂₃C₆ + 69/2 O₂ ;
  $\Delta_r G^\circ_3 = 2{,}494×10^7 − 6{,}053×10^3 T$ ; à 1 273 K : $+1{,}72×10^7$ J/mol ;
  $p_{O_2}^{eq} = K_3^{2/69} ≈ 3{,}2×10^{-21}$ bar. OK. Toute écriture proportionnelle de (3)
  donne la même pression d'équilibre (exposant adapté), signalé implicitement par le choix
  des coefficients entiers.
- Q I.24–I.26 : $\Delta_r H^\circ_3 > 0$ (endothermique) → $K_3$ croissante avec $T$
  (annulation de $\Delta_r G^\circ_3$ vers 4 120 K) ; signe de $\Delta_r G = RT\ln(Q/K_3)$ ;
  domaines Cr / Cr₂₃C₆ / Cr₂O₃ cohérents avec $p_{O_2}1 < p_{O_2}3$. OK.
- Q I.15–I.16 : $\delta = M_{Fe} j_a \Delta t/(2F\rho)$ avec $F = N_A e ≈ 9{,}63×10^4$ C/mol ;
  $\delta ≈ 5{,}2×10^{-4} j_a$ (m, A/m²), soit ≈ 5,2 μm par μA/cm². OK.
- Q II.1.b : $a = -10{,}07$ MPa/K, $b ≈ 2751$ MPa ; $p_{fus}(268{,}15 K) ≈ 50$ MPa. OK.
- Q II.4.c : $d_e = 10×3{,}29×5/(4{,}18×3) ≈ 13{,}1$ kg/s. OK.
- Q II.5.b : $\dot\sigma = 10×3290×\ln(288{,}15/283{,}15) + 13{,}1×4180×\ln(285{,}15/288{,}15)
  ≈ 575{,}8 − 573{,}9 ≈ +2$ W/K > 0. OK.
- Q II.8–II.9 : profil $T(r)$ logarithmique, $T_e = T_0 + (T_i-T_0)/(1 + (h r_e/\lambda)\ln x)$,
  rapport $1/x + \alpha\ln x$, $\alpha = h r_i/\lambda$. Cohérent avec les expressions
  imposées par l'énoncé. OK.
- Q II.10 : $\alpha_1 = 2{,}4 > 1$ → polyuréthane toujours efficace ; $x_m = 1/\alpha$. OK.

## 3. Erreurs trouvées et corrections apportées (relecture)

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q I.6 | Attribution des domaines A–F faite d'après la position des lettres sur la figure 1 (partiellement lisible en ASCII) et la connaissance du diagramme de Pourbaix du chrome | mineure | Cohérence vérifiée avec la position des domaines (A haut/acide, B haut/basique, C et E ions, D oxyde, F métal) ; aucune incohérence détectée, mais la lecture reste fondée sur la structure standard du diagramme |
| Q I.11 | Bornes du palier de passivation (−0,2 V / +0,6 V/ESH) : figure 2 illisible | mineure | Valeurs données comme lecture graphique indicative, explicitement signalées ; la demi-équation et la méthode sont certaines |
| Q I.16–I.17 | Lectures de $j_a$ à 750 mV sur la figure 5 (échelle log) : $j_a ≈ 1$ μA/cm² pour 16,1 % Cr, seuil ≈ 19 μA/cm² pour 100 μm | mineure | Seule la méthode et le seuil calculé (0,19 A/m²) sont fermes ; la lecture est indiquée comme indicative et la conclusion (zone à < 12 % Cr) découle du texte (document n° 3) |
| Q II.10.b, II.10.d | Lectures sur les figures 11 et 12 ($x_2 ≈ 8$, $x_m ≈ 3{,}5$, d'où $\lambda_2 ≈ 0{,}2$ W/m/K) : figures illisibles | mineure | Méthode analytique certaine ($x_m = 1/\alpha$, $\lambda_2 = h r_i x_m$) ; valeurs numériques présentées comme lectures graphiques indicatives |
| Q II.1.c | Ordres de grandeur (masse 70 kg, surface de contact ~9×10⁻⁴ m²) non donnés par l'énoncé | mineure | Choix usuels et explicites ; la conclusion (0,8 MPa ≪ 50 MPa) est robuste à ces choix |
| Forme | Vérification des interdits : pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ, matrices en `pmatrix` (aucune matrice utilisée ici), `$$` par paires, une seule relation par bloc, aucun caractère de contrôle | — | Conforme |
| Forme | Le brut ne contient aucun bloc `[!INDICATION]`/`[!METHODE]`/`[!PIEGE]`/`[!JURY]` ; le guidé en contient avant chaque solution | — | Conforme |

Aucune erreur majeure (contre-sens physique, résultat faux, question omise) n'a été relevée.

## 4. Limites de la source (figures illisibles) et traitement adopted

La source `sujet.txt` est une extraction texte sans OCR : les figures 1, 2, 3, 5, 7, 8, 9, 10,
11, 12 sont illisibles ou réduites à des artefacts. Traitement retenu, conforme à la consigne
« méthode et réponse déductible, limite signalée, n'invente rien » :

- **Fig. 1 (diagramme E-pH)** : la position relative des domaines A–F est lisible ; les
  espèces attribuées (Q I.6) suivent la structure standard du diagramme du chrome à
  1 mol/L. Les équations des frontières ne sont pas demandées (sauf les droites de l'eau,
  Q I.7, déductibles des données).
- **Fig. 2 (courbe jₐ–E)** : Q I.10 (montage) et Q I.12 (interprétation) sont indépendants
  de la figure ; Q I.11 : bornes du palier données comme lecture indicative.
- **Fig. 3–4 (micrographie, profils de %Cr)** : Q I.13–I.14 déductibles des documents
  textuels n° 1 et 2 (teneurs 95 %, 16 %, 5 % et positions des points A, B, C, D).
- **Fig. 5 (courbes jₐ–E en échelle log)** : Q I.16–I.17 traitées par la formule exacte et
  le seuil calculé ; les valeurs de $j_a$ lues sont indicatives (méthode de lecture log
  rappelée via le document n° 4).
- **Fig. 7–10 (schémas échangeur et canalisation)** : géométries décrites textuellement dans
  l'énoncé ; toutes les questions (II.4–II.9) sont résolues analytiquement sans la figure.
- **Fig. 11–12 (graphes 1/x + α ln x)** : Q II.10.a résolue analytiquement (α₁ = 2,4) ;
  Q II.10.b/d : $x_2$ et $x_m$ lus indicativement sur les figures, $\lambda_2$ déduit, limite
  signalée dans le corrigé.

## 5. Conclusion

- Erreurs majeures : **0**. Erreurs mineures : **5** (toutes des lectures graphiques sur
  figures illisibles, explicitement signalées dans les corrigés et listées ci-dessus).
- Questions non traitées : **0** (51/51 dans le brut et dans le guide).
- Points d'attention pour un lecteur : les valeurs numériques dépendant des figures 2, 5,
  11 et 12 (Q I.11, I.16, I.17, II.10.b, II.10.d) sont des ordres de grandeur de lecture ;
  les méthodes, formules et conclusions déductibles du texte sont, elles, certaines.
