# Revue — CCINP PC — Modélisation de systèmes physiques ou chimiques 2016

Les deux corrigés comportent les 40 questions du sujet (Q1.1–Q1.10, Q2.1–Q2.7, Q3.1.a–Q3.15), dans la numérotation exacte de l'énoncé. La source disponible est l'extraction textuelle du sujet (16 pages) : les figures 1 à 7 ne sont pas OCRisées et tous les glyphes mathématiques sont illisibles. Aucune copie de candidat, aucun corrigé de référence et aucun rapport de jury n'ont été fournis.

## Reconstruction des notations

L'extraction perd les symboles mathématiques. À partir du texte et des unités données, les notations retenues sont :

| Élément du texte | Notation retenue | Justification |
|---|---|---|
| « conductance de transfert … notée ?, unité m·s⁻¹ » | $k_L$ | coefficient de transfert liquide, unité m·s⁻¹ |
| « produit ?·? où ? est l'aire interfaciale … m²·m⁻³ » | $k_L\,a$ avec $a$ aire interfaciale par unité de volume | unités m·s⁻¹ × m⁻¹ = s⁻¹, cohérent avec $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹ |
| « débit molaire de A qui entre » / « pression partielle de A » / « volume de la phase liquide » | $F_A$, $p_A$, $V_{\mathrm{liq}}$ | légendes de la figure 2 |
| « concentration de A à l'interface » / « concentration de A dans le solvant » / « concentration de B » | $C_A^*$, $C_A$, $C_B$ | loi de Henry, mol·m⁻³ |
| « constante de Henry pour A : ? = 26,0 bar·L·mol⁻¹ » | $H$ | loi de Henry $p_A^* = H C_A^*$ |
| « diffusivité de A dans la phase liquide » / « constante cinétique vraie » | $D_A = 1{,}83\times10^{-9}$ m²·s⁻¹, $k = 0{,}10$ m³·mol⁻¹·s⁻¹ | unités données dans le texte |
| « vitesse apparente de la réaction » | $r_{\mathrm{app}}$ | Q2.2 |

## Lectures qui ne peuvent pas être achevées, et ce qui a été fait

| Questions | Élément illisible | Traitement retenu |
|---|---|---|
| Q2.2 (et Q2.3–Q2.7, Q3.7) | Formule de $r_{\mathrm{app}}$ (glyphes perdus) | Reconstruction $r_{\mathrm{app}} = a\,C_A^*\sqrt{D_A\,k\,C_B}$ : seule lecture de la séquence de glyphes (produit $a \cdot C_A^* \cdot \sqrt{D_A \cdot k \cdot C_B}$, la racine étant le glyphe isolé) qui donne une vitesse volumique de réaction en mol·m⁻³·s⁻¹ — exactement ce que demande la question « dimension et unité SI » — et qui rend le système de Q2.7 cohérent avec les signatures $G(t, C_A, C_B, a, k_L a)$ et $H(t, C_A, C_B, a)$ de la partie III. Limite signalée ici, formule non inventée au-delà de cette cohérence. |
| Q3.2, Q3.4, Q3.9, Q3.10, Q3.14 (constante $V_{\mathrm{liq}}$) | Volume de la phase liquide, lisible seulement sur la figure 2 | Valeur déduite des données, sans invention : à $t=0$, $F_A(0) = k_L a\,V_{\mathrm{liq}}\,C_A^*$ ; avec $F_A(0) = 1{,}9231\times10^{-4}$ mol·s⁻¹ (tableau 1), $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹ et $C_A^* = 38{,}46$ mol·m⁻³, on obtient $V_{\mathrm{liq}} = 1{,}000\times10^{-3}$ m³ = 1,0 L, valeur ronde qui confirme la déduction. |
| Toutes | Figures 1–7 (schémas du procédé, du réacteur, de l'interface, de Nelder–Mead, du tri) | Aucune valeur lue sur une figure ; les schémas sont décrits textuellement et chaque question est traitée par la méthode décrite dans l'énoncé. |
| Q3.1.a–Q3.15 | Tableau 1 tronqué (6 lignes extraites) | Codes écrits de façon générique (vecteurs `t_exp`, `F_A_exp1`, `F_A_exp2`, `N = len(t_exp)`, `Dt_exp = t_exp[1]-t_exp[0]`), valables pour le fichier complet ; intervalle de mesure lu à 10 s sur les 6 lignes disponibles. |

## Conventions et contrôles

- **Langage unique** : Python (numpy + matplotlib.pyplot) pour toute la partie III, autorisé par l'énoncé (« toutes les questions seront traitées dans le même langage ») ; la syntaxe suit l'annexe B (`np.loadtxt(..., usecols=[j])`, `plt.plot`, `np.zeros`, `np.arange`, `np.trapz`).
- **Q1.1** : loi de Henry écrite $p_A^* = H C_A^*$ avec $H$ en bar·L·mol⁻¹ ; conversion 1 mol/L = 10³ mol/m³ ; $C_A^* = 1{,}0/26{,}0 \times 10^3 = 38{,}5$ mol·m⁻³.
- **Q1.2, Q1.9** : homogénéités vérifiées explicitement (mol·s⁻¹).
- **Q2.3–Q2.7** : signe − devant le terme de réaction pour A et B (réactifs consommés) ; conditions initiales $C_A(0)=0$, $C_B(0)=1000{,}0$ mol·m⁻³.
- **Q3.8** : pas d'Euler $\Delta t = \Delta t_{exp}/100 = 0{,}1$ s ; sous-échantillonnage `CA[::100]` justifié par le facteur 100 ; DL et taux d'accroissement écrits à l'ordre demandé (ordre 1 en Q3.8.b, ordre 0 en Q3.8.c).
- **Q3.3** : les cinq transformations de Nelder–Mead (réindexation, réflexion, étirement, contraction, réduction) reproduites telles que décrites dans l'énoncé, avec les formules $x_C = x_P + (x_P - x_M)$, $x_E = x_P + 2(x_P - x_M)$, $x_Q = x_M + \frac12(x_P - x_M)$, $x_R = x_P + \frac12(x_P - x_M)$ ; arrêt sur écart relatif $<10^{-4}$ ou 1000 itérations ; segment initial $x_P = 1$, $x_M = 10^{-5}$.
- **Résultats numériques donnés par l'énoncé** : $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹ (Q3.4) et $a_{opt} = 10{,}0$ m²·m⁻³ (Q3.11), d'où $k_L = 5{,}0\times10^{-4}$ m·s⁻¹ — repris tels quels, aucune valeur optimisée n'a été recalculée (les données complètes de `data.txt` ne sont pas dans l'extraction).
- **Blocs [!JURY]** : aucun rapport de jury de cette épreuve n'étant disponible, aucun bloc [!JURY] n'est cité ; seuls des conseils de rédaction génériques figurent dans le guidé. Aucune citation de jury n'est fabriquée.
- **Mise en forme** : en-têtes conformes, une relation par ligne dans les blocs `$$…$$`, `cases` pour le système de Q2.7, aucun `\begin{align}`, `\newcommand` ou TikZ, pas de figures publiées (aucun SVG produit, les schémas du sujet étant illisibles).

Aucune erreur majeure ni mineure identifiée dans les résultats déductibles du texte. Toutes les questions ont reçu une solution ; les limites documentaires ci-dessus sont des reconstructions signalées, pas des questions sautées.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
