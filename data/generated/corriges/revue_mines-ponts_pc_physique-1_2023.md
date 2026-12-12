# Revue — mines-ponts_pc_physique-1_2023

*Relecture du corrigé IA (brut et guidé) rédigé à partir de data/sources/annales/mines-ponts_pc_physique-1_2023/sujet.txt. Corrigé rédigé par IA, non officiel.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre de la relecture

- Sujet lu en entier : 8 pages, 3 parties, 24 questions (Q1–Q12, Q13–Q17, Q18–Q24), formulaire et données numériques. Les 24 questions sont traitées, dans l'ordre et la numérotation exactes du sujet, dans le brut et dans le guidé. Aucune question sautée.
- Doctrine appliquée : docs/CORRIGES.md (gabarit à questions, règles de forme, une relation par bloc `$$…$$`, pas de `\begin{align}` ni `\newcommand` ni TikZ, `> [!INDICATION]` avant chaque solution du guidé, sections `## Présentation du sujet` et `## Bilan` dans les deux fichiers). Forme suivie sur data/generated/corriges/_ref/exemple_brut.md et exemple_guide.md.
- Fichiers écrits : `corrige-brut_mines-ponts_pc_physique-1_2023.md`, `corrige-guide_mines-ponts_pc_physique-1_2023.md`, `revue_mines-ponts_pc_physique-1_2023.md`. Pas de meta.json (consigne du lot). Le guidé fait 33,1 Ko pour 26,6 Ko de brut, soit 1,25× (seuil 1,2 respecté).

## Erreurs et artefacts de la source, et corrections apportées

| Où | Constat | Traitement | Gravité |
|---|---|---|---|
| Q4 | Formule de G_iss OCR dégradée (« ✓ ◆ 2 hiss Giss = g0 1 + RT ») | Interprétation certaine par le contexte et Gauss : $G_{iss} = g_0(1+h_{iss}/R_T)^{-2}$ | mineure (source) |
| Q8–Q9 | Symboles OCR illisibles (↵ ✏ ⇠ ◆, « k = 1 ») | Lois rebâties : $T(z) = T_0(1-z/\ell)$, $F(z) = 1/[(1-z/\ell)(1+z/R_T)^2]$, décomposition $\alpha = 1/(1+\varepsilon)^2$, $\beta = \alpha\varepsilon(2+\varepsilon)$, $\gamma = \alpha\varepsilon/R_T$ avec $\varepsilon = \ell/R_T$ — l'identification redonne exactement les constantes de l'énoncé | mineure (source) |
| Q9 | Résultat OCR tronqué (exposants ⇠ et constante de l'exponentielle) | Intégration refaite : $P(z) = P_0(1-z/\ell)^{A}\exp[Bz/(1+z/R_T)]$ avec $A \approx \ell/H$, $B \approx -2\ell/(HR_T)$ ; cohérence vérifiée numériquement à 20 km (P ≈ 0,05 bar, conforme aux mesures) | moyenne, corrigée |
| Q24 | Légende de la figure 7 OCR dégradée (« N ↦ 10⁴ … N³ et N ↦ 10⁹ … 2^{N/3} ») | Équation rebâtie à partir du texte seul : $2^N = 10^{5}N^3$ (cascade ×2 par étape, volume $(N\ell_{pm})^3$, $\ell_{pm} = 1$ cm), d'où N ≈ 31 ≈ 30. Voir limite ci-dessous | moyenne |
| Tout le sujet | Figures 1 à 7 = images sans texte | Voir « Limites » ci-dessous | — |

## Limites de la source (figures illisibles) — signalées, rien d'inventé

- **Q1** (figure 2, spectres) : la couleur rouge et la bande d'absorption à 762 nm de l'O2 sont déduites du texte de l'énoncé (qui mentionne l'absorption à 762 nm) et de la légende de la figure ; lecture qualitative, signalée dans le corrigé.
- **Q3** (figure 4, images LSB) : seuls les nombres 836 LSB et 30 LSB sont dans le texte ; le rapport $I_{761}/I_{vis} \approx 4\times10^{-2}$ de l'éclair est calculé, la détection du sylphe est argumentée qualitativement (forte réponse filtrée / faible réponse visible), la figure étant une image.
- **Q7** : les caractéristiques des caméras (champ, cadence, pixels) ne figurent pas dans le texte ; les ordres de grandeur donnés (durée du sylphe ≈ 0,3 s, déplacement de l'ISS ≈ 2 km, rayon d'horizon ≈ 2300 km, ~10 images à 25–30 i/s) sont déduits du texte et du formulaire ; la limite est signalée dans le corrigé.
- **Q17** (figure 6, carte d'échos) : la densité critique $n_c \approx 6\times10^{10}$ m⁻³ à 2,2 MHz est calculée ; l'analyse de la carte (échos concentrés au-dessus de l'orage) est qualitative, la figure étant une image.
- **Q24** (figure 7, courbes) : les courbes exactes de la figure n'étant pas lisibles, N est obtenu en résolvant l'équation induite par le texte ($2^N = 10^{5}N^3$, ℓ_pm = 1 cm) → N ≈ 31, arrondi à 30 à 1 chiffre significatif. Si la figure encode un facteur de multiplication différent, N est à relire sur les courbes ; la méthode (intersection d'une exponentielle et d'une cubique) reste la même.

## Choix de rédaction retenus (à connaître)

- Q2 : d ≈ 500 km (Pic du Midi au milieu des Pyrénées, Alpes à 5–6° de longitude) ; h = RT(1/cosθ − 1) exact, puis h ≈ d²/(2RT) ≈ 20 km (hypothèse d << RT) ; sylphes (40–80 km) visibles, Mont-Blanc (4,8 km) non, dans le modèle sans réfraction et observateur au niveau du sol comme demandé.
- Q10 : la forme simplifiée retenue est la loi barométrique isotherme $P \approx P_0 e^{-z/H}$, $H \approx 8$ km (négliger ΔT et Δg) ; justifiée par H << ℓ et H << RT.
- Q11 : cause principale = profil de température linéaire faux au-dessus de la tropopause (~20 km), la stratosphère étant plus chaude.
- Q21 : critère d'ionisation par comparaison de eEℓ_pm (≈ 2 eV) à E_i = 16 eV, et distance d'accélération nécessaire 16 cm >> 2 cm.
- Q24 : cascade modélisée par doublement par étape (N_e = 2^N) dans un volume cubique de côté Nℓ_pm.
- Toutes les applications numériques sont arrondies à 1 chiffre significatif, comme exigé par l'énoncé (ex. v_iss ≈ 8 km/s, T ≈ 6×10³ s, H ≈ 8 km, f_p ≈ 3 MHz, ℓ_pm ≈ 2 cm, N ≈ 30).

## Vérifications numériques relues

- H = RT0/(Mg0) = 8,3×290/(0,029×9,8) ≈ 8,5×10³ m → 8 km. OK.
- v_iss = √(g0RT²/(RT+h)) = √(9,8×(6,4×10⁶)²/6,8×10⁶) ≈ 7,7×10³ m/s → 8 km/s. T = 2πa/v ≈ 5,6×10³ s → 6×10³ s. OK.
- ω_p² = ne²/(ε0m_e) ≈ 3,2×10¹⁴ s⁻² pour n = 10¹¹ m⁻³ → f_p ≈ 2,8×10⁶ Hz → 3 MHz. n_c(2,2 MHz) ≈ 6×10¹⁰ m⁻³. OK.
- n_mo(60 km) = 20/(1,4×10⁻²³×260) ≈ 5,5×10²¹ m⁻³ ; ℓ_pm = 1/(n_moS_eff) ≈ 1,8×10⁻² m → 2 cm. OK.
- eEℓ_pm ≈ 2,9×10⁻¹⁹ J ≈ 1,8 eV → 2 eV << 16 eV ; E_i/(eE) = 0,16 m. OK.
- m_ec² ≈ 8,2×10⁻¹⁴ J ≈ 0,51 MeV ; γ ≈ 3 ; v ≈ 0,94c. OK.
- Q2 : h = (5×10⁵)²/(2×6,4×10⁶) ≈ 2×10⁴ m. OK.
- Q24 : 2³¹ ≈ 2,1×10⁹ vs 10⁵×31³ ≈ 3,0×10⁹ ; 2³² ≈ 4,3×10⁹ vs 10⁵×32³ ≈ 3,3×10⁹ → intersection entre 31 et 32 → N ≈ 30 (1 c.s.). OK.

## Bilan de la revue

- Erreurs majeures trouvées : 0. Erreurs mineures : artefacts OCR de la source (symboles, formules tronquées), traités par reconstitution et signalés ci-dessus. Questions non traitées : 0.
- Cohérence de forme vérifiée : en-têtes conformes, avertissement et signature présents, sections `## Présentation du sujet` et `## Bilan` dans le brut et le guidé, numérotation `### Q1`…`### Q24` avec `#### Solution` dans les deux fichiers, `> [!INDICATION]` avant chaque solution du guidé, une seule relation par bloc `$$…$$`, aucun `\begin{align}` / `\newcommand` / TikZ, aucun caractère de contrôle.
- Points de vigilance pour un lecteur : les réponses des Q1, Q3, Q7, Q17, Q24 dépendent partiellement de figures non OCRisées ; elles sont fondées sur le texte de l'énoncé et signalées comme telles. Toute correction bienvenue.
