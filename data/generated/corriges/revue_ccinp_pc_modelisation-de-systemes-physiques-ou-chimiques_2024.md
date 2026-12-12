# Revue — ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2024

Relecture du corrigé rédigé par IA dans cette session (corrigé brut et corrigé guidé de l'épreuve CCINP PC « Modélisation de systèmes physiques ou chimiques », session 2024, sujet « En voiture ! »). Aucune copie source externe n'a été utilisée : le corrigé est une rédaction originale à partir du sujet (`data/sources/annales/ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2024/sujet.txt`), relue ici question par question.

## Périmètre de la relecture

- Sujet lu en entier : 3 parties indépendantes, **59 questions** (Q1–Q59), une annexe (commandes `numpy` / `matplotlib.pyplot`).
- Fichiers relus : `corrige-brut_..._2024.md` et `corrige-guide_..._2024.md` du répertoire `_lot/ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2024/`.

## Vérifications de forme (conformes)

- En-têtes conformes : `# CCINP PC — Modélisation de systèmes physiques ou chimiques 2024 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide ; parties en `##`, questions en `### Q<n>` suivies de `#### Solution` dans les deux fichiers : **59 questions traitées dans l'ordre, aucune sautée**.
- Guide : au moins un bloc `> [!INDICATION]` avant chaque `#### Solution` (59/59), blocs `> [!METHODE]` / `> [!PIEGE]` ajoutés seulement quand ils apportent quelque chose, rappels de cours en tête de chaque partie. Taille du guide ≈ 1,30 × celle du brut (30,2 Ko contre 23,3 Ko), au-dessus du seuil de 1,2.
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; aucune matrice n'étant nécessaire, `pmatrix` n'a pas été utilisé ; blocs `$$…$$` par paires, **une seule relation par bloc** (pas de relations enchaînées par virgule ou `\quad` sur une même ligne) ; résultats finaux en `\boxed{…}`. Aucun caractère de contrôle ; UTF-8, français soigné, sans emoji.
- Brut sans aucun bloc d'encadré pédagogique (`[!INDICATION]` etc.). Trois fichiers écrits, pas de `meta.json`, conformément à la demande.

## Vérifications de fond (calculs refaits)

- **Q10–Q11** : $c=1/\sqrt{\rho_0(\chi_s+D)}=1/\sqrt{1{,}3\times 11{,}7\times10^{-6}}=1/\sqrt{1{,}521\times10^{-5}}\approx 256\ \mathrm{m\,s^{-1}}$. Unité vérifiée ($[\rho_0\chi_s]=\mathrm{s^2\,m^{-2}}$). Cohérent avec (5) : la forme imprimée de (5) dans l'extraction OCR, $(\chi_s+D)\partial_t p_1+\partial_x v=0$, confirme la forme linéarisée de (1) utilisée (les coefficients de (1) dans l'extraction OCR sont permutés — forme corrigée en $\frac{1}{A_0}\partial_t a_1+\frac{1}{\rho_0}\partial_t\rho_1+\partial_x v=0$, seule forme dimensionnellement homogène et menant à (5)).
- **Q21** : $d=7+20\ln 3\approx 29{,}0$ m. **Q22** : règle des 2 s à 20 m/s → 40 m > 29 m ; $f(40)\approx 24\ \mathrm{m\,s^{-1}}$. Cohérent.
- **Q35–Q37, Q31** : $f'(d)=\frac{V_{max}}{20}e^{-(d-7)/20}=\frac{30}{20}\times\frac13=0{,}5\ \mathrm{s^{-1}}$ ; $c=d\,f'(d)\approx 14{,}5\ \mathrm{m\,s^{-1}}$ vers les $x$ décroissants. L'équation (9) $\partial_t X-c\,\partial_x X=0$ a pour solutions $g(x+ct)$ (onde progressive vers les $x$ décroissants), irréversible en $t$ et en $x$. Cohérent.
- **Q44** : $Q=F/(3600M)=96\,500/(3600\times 98)\approx 0{,}2735\ \mathrm{A\,h\,g^{-1}}$. **Q45** : $196\times 3{,}7=725{,}2$ V. **Q49** : $a=2(64+140)=408$ pm. **Q50** : $r_{max}=\frac{\sqrt3}{4}\times 408-140\approx 36{,}7$ pm < 60 pm → cristal déformé (la limite cfc compact $0{,}225\,r_\mathrm{O}\approx 31$ pm, mentionnée en complément, mène à la même conclusion). **Q59** : $m=3{,}9\times 3600\times 98/96\,500\approx 14{,}3$ g. Tous cohérents.
- **Q51–Q54** : $V_A=(V_1+V_C)/2$, $V_D=U$ (suiveur), $V_B=(V_2+U)/2$, $V_C=U+R_1I$, d'où $I=(V_2-V_1)/R_1$, constante si $V_2-V_1$ constante. Cohérent avec l'énoncé des questions (diviseurs de tension, suiveur, loi d'Ohm).
- **Python (Q14–Q17, Q23–Q30, Q58)** : indices relus (5ᵉ jour = ligne 4, créneau 13–14 h = colonne 13) ; instructions 2, 3, 4, 5, 6, 7 complétées conformément à l'annexe (np.zeros, np.sum, plt.bar/grid/xlabel/ylabel/title) ; récurrence d'Euler $x_n^{m+1}=x_n^m+(t_{m+1}-t_m)f(x_{n-1}^m-x_n^m)$ et boucles `range(1,M)` × `range(1,N)` ; programme des trapèzes conforme à Q57.

## Limites de la source et interprétations (signalées, rien d'inventé)

- **Figures en images non OCRisées** : figures 1, 2, 3, 6, 8, 10, 13 (schémas) ; figure 4 (diagramme à bâtons) ; figure 7 (simulation du trafic) ; figure 11 (courbes de charge) ; figure 12 (montage à ALI). Aucune valeur chiffrée n'a été lue sur ces images.
- **Q31** : la vitesse de propagation du ralentissement demandée « sur la figure 7 » est donnée par la théorie (déductible du texte) : $c=d\,f'(d)\approx 14{,}5\ \mathrm{m\,s^{-1}}$ vers les $x$ décroissants ; la lecture graphique n'étant pas possible, la réponse théorique est indiquée avec la limite signalée dans le corrigé.
- **Q12** : justification qualitative (vieillissement du caoutchouc : microfissures/fuites, évolution de la distensibilité $D$ → surpression non transmise → comptage faux) ; aucun chiffre inventé.
- **Q17** : les instructions 4.1–4.6 sont déduites de l'annexe B (commandes `plt.bar`, `grid`, `xlabel`, `ylabel`, `title`) et de la légende de la figure 4 (« premier jour » → `mesures[0]`).
- **Q51–Q54 (figure 12)** : la topologie du montage (deux diviseurs de tension de résistances $R$ aux nœuds A et B, ALI1 en comparateur/amplificateur avec court-circuit virtuel $V_A=V_B$, ALI2 en suiveur $V_D=U$, $R_1$ parcourue par $I$ entre C et la cellule) a été **reconstruite à partir de l'énoncé même des questions Q51–Q54**, qui décrivent exactement ces éléments ; c'est le montage standard de charge à courant constant. Hypothèse signalée ici, cohérente avec toutes les questions.
- **Équation (1)** : voir remarque ci-dessus — la forme retenue est la seule menant à l'équation (5) imprimée dans le sujet.

## Erreurs trouvées et corrections apportées pendant la relecture

- Aucune erreur majeure (pas de question manquante, pas de résultat faux, pas de hors-sujet).
- Erreurs mineures corrigées à la relecture : (i) orthographe/cohérence des indices Python en Q14 et Q16 (décalage d'indice 0 explicité) ; (ii) unité de $c$ vérifiée et ajoutée en Q10 ; (iii) en Q50, la valeur de $r_{max}$ est calculée avec le paramètre de maille $a=408$ pm de Q49 ($\approx 37$ pm), la limite de réseau compact ($\approx 31$ pm) étant indiquée entre parenthèses pour mémoire — les deux mènent à la même conclusion ; (iv) en Q31, remplacement d'une éventuelle lecture graphique par la valeur théorique avec mention de la limite.

## Bilan de la revue

- 59/59 questions traitées dans l'ordre dans le brut et dans le guide ; en-têtes, sections et signature conformes à la doctrine ; contraintes LaTeX respectées (pas de `\begin{align}`/`\newcommand`/TikZ, une relation par bloc `$$`, `\boxed` pour les résultats) ; guide = 1,30 × le brut avec une indication avant chaque solution.
- Calculs numériques refaits et cohérents (256 m/s ; 29 m ; 14,5 m/s ; 0,27 A·h·g⁻¹ ; 725 V ; 408 pm ; 37 pm ; 14,3 g).
- Limites de la source (figures non OCRisées, montage figure 12 reconstruit depuis Q51–Q54) signalées dans le corrigé et détaillées ci-dessus ; aucune donnée inventée.
