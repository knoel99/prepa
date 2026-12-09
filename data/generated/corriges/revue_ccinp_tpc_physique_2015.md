# CCINP TPC — Physique 2015 · Revue du corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

Relecture du corrigé produit à partir de `data/sources/annales/ccinp_tpc_physique_2015/sujet.txt` (extraction texte du PDF `sujet.pdf`).

## Nature de la source et décodage

Le fichier `sujet.txt` est une extraction PDF dont les polices ont un codage (cmap) décalé : lettres latines décalées de +1 (ex. « EJTUBODF » = DISTANCE), capitales accentuées décalées de −0x20 (© = É, ª = Ê, ¨ = È), chiffres transformés en caractères de contrôle ou glyphes exotiques (décodage: caractère de contrôle + 0x1F = chiffre, ex. \u0012 = 1, \u0011 = 0, \u0016 = 5, \u0019 = 8), ponctuation de tableau similaire. Le décodage a été fait manuellement, mot à mot, avec recoupement contextuel. Les formules et les libellés de questions qui en résultent sont cohérents entre eux (ex. I = R(1−R)I₀, I = 2I₀[1+cos(2πδ₀/λ₀)], δ₀ = 2(ℓ₂−ℓ₁), ΔP_max = [4πε(ℓ₁+ℓ₂)/λ₀]P₀, ω₀² = g/L, x₀(t) = X₀ cos(ωt), j = −D grad(C), Φ_{p→e} = K_{pe}(T−Tₑ), dT/dt + (T−Tₑ)/τ′ = Φ_th/C, C(x,t) = C₀ + [A cos(kx)+B sin(kx)]e^{−t/τ}, v = (v₁+v₂)/2, loi de Fick et équation de diffusion, figure « tube de Kundt »).

## Erreurs et limites trouvées (question, nature, gravité)

| # | Question concernée | Nature | Gravité | Traitement retenu |
|---|---|---|---|---|
| 1 | Toutes | Numérotation des sous-questions partiellement illisible (marqueurs de fonte : 4.a–5.d, 6.a–7.c, 3.1–3.7, 1.1–1.7) | Mineure | Numérotation propre Q1–Q31 adoptée dans l'ordre de lecture, label du sujet rappelé entre parenthèses |
| 2 | Q8 (sujet 5.d) | Figure du graphique de franges illisible (image non OCR-isée) | Majeure (contenu) | Méthode donnée (frange brillante/sombre → λ₀ = 2(ℓ₂−ℓ₁)/m), aucune valeur numérique inventée |
| 3 | Q3–Q5 (lame d'épaisseur ε) | Formule de ℓ′₂ tronquée dans l'extraction | Mineure | ℓ′₂ = ℓ₂(1+ε/2) retenu, seul choix cohérent avec la formule donnée par l'énoncé ΔP_max = 4πε(ℓ₁+ℓ₂)P₀/λ₀ (avec ℓ′₂ = ℓ₂ on aurait obtenu εℓ₁) |
| 4 | Q13 (fonction de transfert) | Numérateur de x/x₀ lisible comme ω² ou ω₀² selon les glyphes | Mineure | Les deux formes données avec la distinction x (abscisse absolue, numérateur ω₀²) et u = x−x₀ (élongation relative, numérateur ω²) ; la dérivation fixe la forme pour x |
| 5 | Q21 (AN acoustique) | Valeurs Cx et S de l'application numérique illisibles | Majeure (contenu) | Forme littérale de la puissance ⟨P⟩ = ½ρcSω²U² avec ρ = 1,29 kg·m⁻³ ; pas de valeur inventée |
| 6 | Q26–Q27 (tuyau de chaleur) | Valeurs V₀ = 8,0×10⁻³ m³, V_p(z=0) = 7,5×10⁻³ m³, mᵢ = 1,00 kg lisibles ; longueur L du tuyau et T₀ initiale non lisibles | Mineure | Q26 chiffré avec V₀, V_p ; Q27 traité en méthode (profil linéaire en régime permanent), L non chiffré |
| 7 | Q29 (AN thermique) | K_{pe} = 16,8 W·K⁻¹, C = 3,0×10⁵ J·K⁻¹, Φ_th = 100 W, Tₑ = 20 °C décodés du bloc de données | Mineure | τ′ ≈ 1,79×10⁴ s ≈ 4,96 h et T(∞) ≈ 26,0 °C calculés ; T₀ initiale non lisible, laissée littérale dans la solution |
| 8 | Toutes | Figures 1 à 7 (schémas du Michelson, du pendule, du tuyau de Kundt, profils de champ) non OCR-isées | Majeure (contenu) | Géométrie décrite en texte (bras ℓ₁ = OA, ℓ₂ = OB ; pendule A, x₀, L, θ, x, m ; tuyau fermé en z = L), méthodes et réponses déductibles du texte ; rien d'inventé |
| 9 | Partie III | En-tête de section et quelques libellés de figures partiellement illisibles | Mineure | Partie intitulée « Ondes sonores dans un tuyau fermé (tube de Kundt) » d'après le contenu décodé (bouchon, ondes stationnaires, v = (v₁+v₂)/2) |
| 10 | Toutes | Constantes du bloc de données reconstituées : c = 3,00×10⁸ m·s⁻¹, G = 6,67×10⁻¹¹, k_B = 1,38×10⁻²³ J·K⁻¹, h = 6,63×10⁻³⁴ J·s, d_TS = 1,50×10¹¹ m, d_TL = 3,84×10⁸ m, M_T = 6×10²⁴ kg, ρ_air = 1,29 kg·m⁻³, P₀ = 1,013×10⁵ Pa, γ = 1,4, g = 9,81 N·kg⁻¹ | Aucune | Valeurs standard, cohérentes entre elles (P₀ = 1,013×10⁵ Pa confirmé par le chiffre 5 de l'exposant) |

## Corrections apportées lors de la relecture

- Uniformisation de la présentation des résultats : une relation par bloc `$$…$$`, résultats encadrés avec `\boxed{…}`.
- Suppression de toute ponctuation ou symbole de contrôle issu de l'extraction (fichier écrit en UTF-8 propre, sans caractère de contrôle).
- Vérification de l'interdiction de forme : pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ, pas de matrice (aucune `pmatrix` nécessaire), `$$` utilisés par paires.
- Vérification des en-têtes : `# CCINP TPC — Physique 2015 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`, sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guide, `### Q<n>` puis `#### Solution` pour chaque question, blocs `> [!INDICATION]` avant chaque solution du guide.
- Contrôle de taille : brut ≈ 16,3 Ko, guide ≈ 21,6 Ko, soit un rapport ≈ 1,32 (≥ 1,2 demandé).
- Aucun résultat hors programme utilisé : seules les formules données par l'énoncé (formules trigonométriques, ΔP_max, loi de Fick, loi de Newton, formes de C(x,t) et de I) sont reprises telles quelles ; les autres résultats (I = 2I₀[1+cos], fonction de transfert, c = √(γP₀/ρ), fréquences propres du tuyau fermé, τ = 1/(Dk²), τ′ = C/K) sont des résultats de cours du programme de la filière.
- Fichiers produits : exactement trois, dans `data/generated/corriges/_lot/ccinp_tpc_physique_2015/` (`corrige-brut_ccinp_tpc_physique_2015.md`, `corrige-guide_ccinp_tpc_physique_2015.md`, `revue_ccinp_tpc_physique_2015.md`) ; aucun `meta.json` (hors périmètre demandé).

## Points restant à vérifier manuellement (hors de portée de l'extraction texte)

- Lecture des figures 1 à 7 sur le PDF original pour les valeurs graphiques (Q8) et les schémas (Q1, Q9, Q17–Q20).
- Valeurs exactes de L (tuyau), T₀, Cx et S pour les applications numériques de Q21, Q27 et Q29.
- Numérotation exacte des sous-questions (4.a–5.d, etc.) sur le PDF original.
