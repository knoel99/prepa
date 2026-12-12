# Revue — CCINP TPC — Modélisation de systèmes physiques ou chimiques 2022

Les deux corrigés comportent les **37 questions** du sujet (Q1–Q17, Q18–Q34, Q35–Q37), dans la numérotation exacte de l'énoncé. Aucune copie de candidat, correction de référence ou rapport de jury n'a été fourni pour cette épreuve.

## Source du texte et limite principale

Le fichier `data/sources/annales/ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2022/sujet.txt` ne contient que la **page de garde** (1 386 octets, code TPC5MO) : le PDF de la filière TPC est un scan sans couche de texte. Le texte intégral retenu est celui de la **même épreuve côté PC**, `data/sources/annales/ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2022/sujet.txt` (PC5MO 2022, 16 pages, extraction complète) : les deux épreuves portent le même code 5MO et sont identiques page pour page — constat établi sur les sessions 2021 (PC5MO = TPC5MO, « fuite de matière d'un réservoir de CO₂ ») et 2023 (PC7MO = TPC7MO, même traitement retenu dans le corrigé 2023 publié). Cette équivalence PC5MO/TPC5MO 2022 n'a pas pu être vérifiée page à page sur le PDF scanné TPC lui-même ; elle est retenue comme hypothèse de travail, signalée ici.

## Lectures qui ne peuvent pas être achevées

| Questions | Élément manquant | Résultat conservé |
|---|---|---|
| Q2, Q4, Q5 | Schémas des figures 2 et 3 (particule, volume élémentaire) | Géométrie 1D déduite du texte (face en x = 0, plan médiateur en x = e, volume poreux ε·S·dx) ; schéma du bilan (Q4) décrit en bloc texte avec les flux en x et x+dx. |
| Q6 | Figure 4 (couche limite + front) | Homogénéité des CL par analyse dimensionnelle ; origine des CL par analogie loi de Newton, comme demandé par l'énoncé. |
| Q9 | Figure 5 (analogie électrique) | Potentiels = concentrations (U_A = C_e, U_B = C_s, U_C = C_x, U_D = 0) et résistances lues directement sur l'équation (6) donnée dans le texte. |
| Q21 | Figure 6 (discrétisation de [0, e]) | N = 30 lu dans le texte (« 30 parties ») ; Dx et vect_x déduits. |
| Q35–Q37 | Figure 7 (graphe comparatif) | Le nombre d'itérations (30 417 663) est donné dans le texte ; les deux erreurs du code 4 sont identifiées par confrontation libellés/unités (conversion vs position, indice ItMax vs profils stockés). |

## Conventions et contrôles

- **Signe des conditions aux limites (3) et (4).** L'extraction textuelle les présente sans le signe − ; la convention de flux de la Q7 ($F_A = -D_e\,S\,\partial C/\partial x$, flux dirigé vers l'intérieur) impose $-D_e\partial C/\partial x|_{0} = k_D(C_e - C_s)$ et $-D_e\partial C/\partial x|_{x_f} = k_C\,C_f$. C'est cette convention qui redonne exactement les relations de récurrence (12) et (13) avec $s = D_e/(k_D\Delta x)$ et $u = D_e/(k_C\Delta x)$ ; elle est retenue dans les deux corrigés.
- **Code Python 3 (Q34), lignes 14–17.** L'extraction des blancs est dégradée (`if j * 100000 ...`, `vect_t[j] = j * ... * Dt`) ; la complétion proposée est la forme cohérente avec Q33 : test `compteur % 100000 == 0`, stockage à la ligne `compteur//100000`, date `compteur*Dt`, front `ifr*Dx`. Aucun autre code n'a été altéré : Q29 et Q30 restituent les blancs de manière littérale.
- **Contrôles numériques.** $C_e = 0{,}21 \times 2{,}5\times10^5/(8{,}314 \times 1173{,}15) \approx 5{,}38$ mol·m⁻³ (Q18) ; $K = \rho_B/(\nu C_e M_B) \approx 7{,}87\times10^3$ ; $t_{0i} = Ke^2/(2D_e) \approx 3\,148$ s, $t_{0e} = t_{0c} \approx 7{,}87\times10^{-2}$ s, d'où $t_0 \approx 3\,148$ s (Q19) — cohérent avec la valeur $t_0 \approx 3{,}15\cdot10^3$ s imposée en Q27, ce qui valide la lecture de e = 1,0 mm. Q16 : facteur $1\,560/480 = 3{,}25$. Q26 : $\Delta t < 2{,}2\times10^{-4}$ s. Q27 : $I_{\mathrm{Max}} \approx 3{,}15\times10^7$. Q28 : $s = u \approx 3{,}75\times10^{-4}$. Q36 : $30\,417\,663 \times 10^{-4}$ s = 3 042 s, écart relatif ≈ 3,4 % avec 3 148 s — la comparaison demandée est chiffrée. Q31 : $V_{\mathrm{mol}B} = M_B/\rho_B \approx 2{,}36\times10^{-5}$ m³·mol⁻¹.
- **Cohérence physique.** Avec les données de la partie II, $k_D = k_C = 100 \gg 2D_e/e = 2{,}5\times10^{-3}$ m·s⁻¹ : le régime de diffusion interne est bien limitant (Q17), comme supposé dans l'énoncé de la partie II, et $C_s \approx C_e$, $C_f \approx 0$ en Q37.
- **Forme.** En-têtes conformes (`# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2022 · Corrigé` / `· Corrigé guidé`, mention non officielle, ligne de rédaction) ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; numérotation `### Q<n>` + `#### Solution` pour les 37 questions ; dans le guidé, au moins une `> [!INDICATION]` avant chaque solution, rappels de cours par partie, et taille du guidé ≈ 1,31 × celle du brut (≥ 1,2 requis) ; pas de figure publiée (les schémas sont des blocs texte) ; aucun environnement LaTeX interdit (`\begin{align}`, `\newcommand`, TikZ) ; une relation par ligne de bloc `$$…$$`, blocs `$$` par paires ; aucun caractère de contrôle.

## Erreurs trouvées

Aucune erreur majeure ni mineure dans les résultats déductibles du texte. Les limites documentaires (sujet TPC réduit à la page de garde, équivalence PC5MO/TPC5MO admise ; figures 1–7 non OCRisées ; extraction dégradée de certaines lignes du code Python 3) sont comptées à part ci-dessus.

erreurs_majeures: 0
erreurs_mineures: 0
questions_non_traitees_source: 0
