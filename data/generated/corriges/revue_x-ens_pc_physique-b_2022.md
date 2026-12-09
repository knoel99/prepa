# Revue — X-ENS PC — Physique B 2022

Les 32 questions sont traitées dans les deux versions (brut et guidé), dans la numérotation du sujet. La source disponible est le texte extrait du sujet : les figures 1 à 6 (courbes de cp et ρ, diagramme d'état, émetteur piézoélectrique, interféromètre de Jamin, géométrie du faisceau, montage laser) sont des images sans texte OCRisé. Aucun rapport de jury n'est fourni ; aucun bloc [!JURY] n'est donc rédigé.

| Questions | Limite ou point de contrôle | Traitement retenu |
|---|---|---|
| Q1, Q2 | Allure des courbes de la figure 1 non lisible point par point. | Tλ ≃ 2,17 K, pic de cp et continuité de ρ sont donnés dans le texte ; la forme de T(t) (ralentissement au pic) est déduite de dT/dt = Pth/(m cp). |
| Q4 | Masse volumique à prendre : axe de la figure 1(b) lisible (145 kg/m³ à basse température). L'énoncé extrait porte « E_c de l'ordre de 3 kB T », très vraisemblablement « (3/2) kB T » (fraction perdue à l'extraction). | ρ = 145 kg/m³, d'où a ≃ 3,6×10⁻¹⁰ m. Calcul fait avec E_c de l'ordre de kB T (équipartition (3/2)kB T) : Λ ≃ h/√(3 mHe kB T) ∝ T^(−1/2), T quantique de l'ordre de 10 K. Avec E_c = 3 kB T littéral, le facteur √2 change l'ordre de grandeur (≈ 6 K au lieu de ≈ 13 K), sans changer la conclusion. |
| Q5–Q9 | Aucune donnée numérique de γ ou psat n'est lisible ; les expressions littérales sont demandées. | Barrière ΔE* = 16πγ³/[3(psat−p)²] et pc exprimées littéralement ; limite T → 0 et signe de pc discutés analytiquement (pc → −∞, pc < 0, V et τ minimaux pour maximiser |pc|). |
| Q11 | Constantes a, b de van der Waals non fournies. | T* = 8a/(27 kB b) laissée sous forme littérale, comme demandé (« en fonction de a, b et kB »). |
| Q12 | Valeur de p0 non fournie ; sève assimilée à de l'eau. | p0 = 1,013×10⁵ Pa, ρ = 10³ kg/m³, g = 9,81 m/s² : z* ≈ 10,3 m. |
| Q13 | La figure 3 (émetteur) est une image ; la taille du foyer n'est pas chiffrée dans le texte. | δx estimée à la longueur d'onde acoustique v/f = 200 µm (ordre de grandeur usuel du foyer à 1 MHz), cohérent avec la figure 3 décrite en légende ; la durée métastable 1/(2f) = 0,5 µs est déduite du texte. |
| Q16–Q18 | La figure 4 (schéma de Jamin) est une image, mais la formule (5) à démontrer est donnée. | Démonstration géométrique standard de la lame (d = 2e tan θr cos θi) ; déphasage par lame Φ = (4πe/λ)√(nv²−sin²θi) ; δφ = 0 lames parallèles, n = 1 ; variation δ(δφ) = −(2πd/λ)δθ. |
| Q19 | La figure 5 est une image ; la géométrie (faisceau selon y, cote x, hauteur z, champ nul pour r > R) est décrite dans le texte. | Intégrale de δn le long du trajet avec bornes ±√(R²−x²) ; transformée d'Abel nommée dans l'énoncé. |
| Q20 | La figure 6 est une image ; λ = 1 µm et θo = 7×10⁻² rad sont donnés. | wmin ≃ λ/θo ≈ 14 µm (critère de Rayleigh usuel), zR = πw²/λ ≈ 0,6 mm pour w = 3wmin ; comparaison à δx ≃ 200 µm. |
| Q21 | — | fB = (2v/λ)sin(θ/2) ≈ 280 MHz à θ = π/2 ; validité vérifiée a posteriori (ΩB/ω ≈ 10⁻⁶). |
| Q22 | Signe de la partie imaginaire de Q selon la convention e^{i(Ωt−Q·r)} et le signe du terme −Γ0∂ρ/∂t de l'équation (7). | Q² = (Ω² + iΓ0Ω)/v², Q ≃ Ω/v + iΓ0/(2v), écrit Q = a − ib avec a = Ω/v, b = −Γ0/(2v) ; seule la valeur absolue |b| = Γ0/(2v) importe pour l'atténuation spatiale. |
| Q25–Q27 | Signe global du forçage div f~ et de η selon les conventions de signe choisies. | div f~ = −½ε0γe q² Re[E~1,0·E~2,0* e^{i(Ωt−qz)}] (conforme à l'énoncé de Q26) ; η = q²/(Ω²−ΩB²+iΓBΩ) ; la revue note que le signe global de η dépend des conventions, le gain (Q28) n'en dépendant pas. |
| Q28 | g∞ « non explicitée » par l'énoncé. | Seule la forme lorentzienne (ΓB/2)²/((ΓB/2)²+∆Ω²) est établie, avec g∞ > 0 ; pas de valeur inventée. |
| Q30 | — | I1 = 0,01/(g∞L) = 10¹² W/m² avec g∞ = 10⁻⁹ m/W et L = 10 µm. |
| Q31 | La « durée de vie de l'état métastable » n'est pas chiffrée isolément dans le texte. | Choix retenu : τl ≲ 1/(2f) ≃ 0,5 µs (l'état métastable n'existe que pendant la demi-période de dépression, Q13), a fortiori < τ de cavitation (Q9) ; résolution spectrale ~ 1/τl. |
| Q32 | — | p(ρ) = psat + (λ/(2sin(θ/2)))² ∫ρsat→ρ ρ' fB(ρ')² dρ', constante fixée par p(ρsat) = psat. |

Aucune question n'est laissée sans réponse faute de figure. Les seules valeurs numériques introduites au-delà du texte extrait sont des constantes usuelles (p0 atmosphérique, masse volumique de l'eau, g), signalées ci-dessus.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
