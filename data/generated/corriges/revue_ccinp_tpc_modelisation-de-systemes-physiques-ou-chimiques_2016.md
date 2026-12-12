# Revue — ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2016

Relecture du corrigé IA (brut + guidé) de l'épreuve CCINP TPC Modélisation 2016 (TPCMO06, session 2016, sujet « Détermination du coefficient de transfert d'un polluant dans une colonne d'absorption »). Source : `data/sources/annales/ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2016/sujet.txt` (extraction texte du PDF de 16 pages).

## Limites de la source d'extraction

- **Glyphes mathématiques perdus** : dans `sujet.txt`, tous les symboles mathématiques (indices, lettres grecques, racines, flèches) sont des caractères de remplacement. Les notations ont été reconstruites : $k_L$ (conductance de transfert, m.s⁻¹), $a$ (aire interfaciale volumique, m².m⁻³), $F_A$ (débit molaire entrant, mol.s⁻¹), $p_A$ (pression partielle, bar), $C_A$ / $C_A^*$ (concentrations en phase liquide / à l'interface), $V_L$ (volume de liquide), $H$ (constante de Henry, 26,0 bar.L.mol⁻¹), $C_B$ / $C_{B0}$, $D_A$ (diffusivité, 1,83×10⁻⁹ m².s⁻¹), $k$ (constante cinétique, 0,10 m³.mol⁻¹.s⁻¹), $v_{app}$, $t$, $N$, $S$, $\Delta t$. Cette reconstruction est cohérente avec toutes les unités données dans l'énoncé et avec les signatures imposées en III.2 : G dépend de $k_L a$ **et** de $a$, H ne dépend que de $a$.
- **Q2.2 (formule de $v_{app}$)** : la formule extraite est illisible ; retenue : $v_{app} = a\,C_A^*\sqrt{D_A\,k\,C_B}$. C'est la seule forme cohérente avec (i) la question de dimension qui suit (unité SI mol.m⁻³.s⁻¹, obtenue exactement), (ii) la présence de $D_A$ (« impactée par la diffusion dans la couche limite ») et (iii) les signatures de G et H. Signalé comme limite : si la formule officielle diffère, Q2.2 (dimension), Q2.3–Q2.7, Q3.7 et Q3.10 sont à reprendre.
- **Figures 1 à 7** : schémas (colonne d'absorption, réacteur, interface, chronogramme de Nelder-Mead, tri par sélection) non OCRisés et sans texte exploitable ; aucune question ne dépend d'une lecture de figure, les algorithmes étant entièrement décrits en texte.
- **Tableau 1** : seules les six premières lignes sont visibles dans l'extraction (t = 0 à 50 s par pas de 10 s ; $F_A(0) \approx 1{,}9231\times10^{-4}$ mol.s⁻¹ pour l'expérience 1, $1{,}9230\times10^{-4}$ pour l'expérience 2). Utilisé : $\Delta t_{exp} = 10$ s.
- **$V_L$** : la valeur numérique du volume de la phase liquide n'apparaît pas dans le texte extrait (probablement sur un schéma). Le code traite `V_L` comme une constante connue. Cohérence : avec $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹ et $C_A^* \approx 38{,}5$ mol.m⁻³, le débit initial $F_A(0) = (k_L a)_{opt} V_L C_A^* \approx 1{,}92\times10^{-4}$ mol.s⁻¹ (tableau 1) donne $V_L \approx 1{,}0\times10^{-3}$ m³.

## Erreurs et points de vigilance relevés, corrections apportées

| Question | Nature | Gravité | Correction / traitement |
|---|---|---|---|
| Q2.2 | Formule source illisible (glyphes perdus) | majeure si mauvaise | Reconstruction $v_{app} = a C_A^* \sqrt{D_A k C_B}$, justifiée par la dimension (mol.m⁻³.s⁻¹) et les signatures de G/H ; limite signalée ici et dans les deux corrigés |
| Q3.3.c | Critère d'arrêt partiellement illisible (dénominateur de l'écart relatif) | mineure | Lu comme $\varepsilon_{rel} = \lvert x_E - x_Z\rvert/\lvert x_Z\rvert < 10^{-4}$, arrêt aussi à $N_{max} = 1000$ itérations |
| Q3.8.f | Rôle du paramètre `m` de la fonction `Euler` non explicité | mineure | Interprété comme le nombre d'intervalles N (transmis depuis Q3.8.a) |
| Q3.9 | Instants de mesure dans la grille d'Euler | mineure | Explicité : $t_i = i\,\Delta t_{exp}$ = indice $100i$ car $\Delta t = \Delta t_{exp}/100$ (`CA[::100]`) |
| Q3.15 | Nom de la fonction numpy selon les versions | mineure | `np.trapz` (avec `np.trapezoid` en version récente), alternative Scilab `inttrap` |
| Toutes | Langage Python ou Scilab au choix mais unique | conforme | Python choisi et conservé pour tout le sujet, déclaré dans la présentation du guidé |
| Toutes | Numérotation du sujet | conforme | 40 questions traitées dans l'ordre exact : Q1.1–Q1.10, Q2.1–Q2.7, Q3.1.a–b, Q3.2, Q3.3.a–c, Q3.4–Q3.6, Q3.7, Q3.8.a–f, Q3.9–Q3.15 |

## Vérifications effectuées

- Homogénéité de $k_L a (C_A^* - C_A) V_L$ refaite : mol.s⁻¹ (Q1.2) ; de $F_A(t)$ (Q1.9) : mol.s⁻¹, exposant sans dimension.
- $C_A^* = 10^3 \times 1{,}0 / 26{,}0 = 38{,}46 \approx 38{,}5$ mol.m⁻³ (Q1.1).
- EDO de Q1.6 résolue par $u = C_A^* - C_A$ : $C_A(t) = C_A^*(1 - e^{-k_L a t})$, $C_A(0)=0$, croissance vers $C_A^*$ (Q1.7–Q1.8).
- Cohérence numérique : $k_L = (k_L a)_{opt}/a_{opt} = 5{,}0\times10^{-3}/10{,}0 = 5{,}0\times10^{-4}$ m.s⁻¹ (Q3.11), valeur physiquement usuelle pour une conductance de transfert gaz-liquide.
- Signe du terme de réaction négatif dans le bilan sur A (Q2.3) ; B consommé au même taux (stoichiométrie 1:1, Q2.5–Q2.7).
- Pas de citation de rapport de jury inventée : aucun bloc `[!JURY]` (non fondé ici) ; les blocs `[!INDICATION]`, `[!METHODE]`, `[!PIEGE]` du guidé ne contiennent jamais le résultat.

## Conformité de forme

- En-têtes exacts (`· Corrigé` / `· Corrigé guidé`), avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux fichiers.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; questions en `### Q…` suivies de `#### Solution` ; `> [!INDICATION]` avant chaque solution dans le guidé.
- LaTeX : aucun `\begin{align}`, `\newcommand`, TikZ ; une seule relation par bloc `$$…$$` (pas de relations séparées par virgule ou `\quad` sur une même ligne) ; `$$` par paires ; pas de matrice ici (pmatrix non nécessaire) ; aucun caractère de contrôle.
- Guide ≈ 1,6 × le brut (33,7 ko contre 21,4 ko), conforme au gabarit « 1,5 à 2 × le brut » ; zéro bloc d'encadré pédagogique dans le brut.
- Trois fichiers exactement, pas de `meta.json`.

## Questions non traitées

Aucune : les 40 questions du sujet sont traitées dans le brut et dans le guidé.
