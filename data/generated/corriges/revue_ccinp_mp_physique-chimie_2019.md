# CCINP MP — Physique-chimie 2019 · Revue du corrigé

*Relecture du corrigé rédigé par IA (brut et guidé), non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre

Relecture des deux corrigés de l'épreuve CCINP MP Physique-Chimie 2019 (épreuve spécifique filière MP, mardi 30 avril, 8 h – 12 h, calculatrices autorisées) : `corrige-brut_ccinp_mp_physique-chimie_2019.md` et `corrige-guide_ccinp_mp_physique-chimie_2019.md`. Le sujet comporte quatre parties indépendantes et **40 questions (Q1 à Q40)** ; les deux corrigés couvrent **l'intégralité des questions, dans la numérotation du sujet** (y compris les sous-questions a/b/c de Q14), sans aucune question sautée. Le guidé fait 43,8 Ko contre 30,6 Ko pour le brut (ratio ≈ 1,43 ≥ 1,2), avec une à trois indications `> [!INDICATION]` avant chaque `#### Solution` et des compléments de cours par partie.

## Limites de la source (extraction texte sans OCR)

Le sujet a été extrait en texte sans OCR des figures ; les figures 1 à 10 et la photo page 11 sont des images. Ont été traitées **par la méthode et les seules valeurs déductibles du texte**, sans rien inventer :

- **Q11 et Q17 (schémas)** : les montages (résistances thermiques en série/parallèle ; analogie électrique nœud/condensateur/générateur de courant) sont décrits en blocs texte ; aucun schéma graphique n'a été inventé.
- **Q19 (figure 5, regroupements de 6 brebis)** : l'image n'est pas lisible. Le décompte des surfaces masquées a été fait sur les quatre arrangements usuels (file de 6 = « cas 1 », rangée côte à côte = « cas 1′ », 2×3 = « cas 2 », 3×2 = « cas 2′ »), avec X = L/H = 3,3 lu dans le texte. **L'identification exacte des cas 1, 1′, 2, 2′ aux dessins de la figure 5 est à confirmer sur le sujet original** ; le résultat robuste est que la rangée côte à côte (contacts selon les grandes faces L×H) minimise la surface exposée (58,2 H², −36 %).
- **Q23 (photo page 11)** : la photo du berger n'est pas lisible ; la réponse s'appuie sur les propriétés énoncées dans le texte (champ de vision 300–350°, peur des ombres, attirance pour la lumière) : le berger se place derrière le troupeau.
- **Q31 (figure 10, diagramme E–pH du chlore)** : seuls les axes et les deux niveaux **1,42 V** et **1,56 V** sont lisibles dans l'extraction texte. Lecture retenue, standard pour ce diagramme à C = 0,1 mol/L : A = Cl₂(aq), B = HClO, C = ClO⁻, D = Cl⁻ ; E°(HClO/Cl₂) = 1,56 V, E°(Cl₂/Cl⁻) = 1,42 V, frontière verticale HClO/ClO⁻ à pKa ≈ 7,5 (Ka ≈ 3×10⁻⁸). **Le pH exact de la frontière verticale et l'attribution des lettres A–D aux domaines sont à confirmer sur le diagramme original.**
- **Figures 1, 2, 6, 7, 8, 9** : géométries et schémas descriptifs ; les questions associées (Q2, Q7, Q20–Q22, Q24, Q25–Q26) ne dépendent que du texte (équations et données chiffrées lisibles).

## Données imprimées de façon ambiguë et interprétation retenue

- **Tableau des potentiels standard** : lecture retenue Cu²⁺/Cu₂O = 0,04 V, Fe³⁺/Fe²⁺ = 0,77 V, O₂/H₂O = 1,23 V, MnO₄⁻/Mn²⁺ = 1,51 V, glucides oxydés/glucides = −0,2 V (seuls Fe³⁺/Fe²⁺ et MnO₄⁻/Mn²⁺ servent, en Q25).
- **Q16, sudation de la brebis tondue** : le texte dit « deux fois plus par la surface cutanée » (ṁ′ = 2ṁ) au-dessus de 5,1 °C, en plus de l'émission respiratoire ṁ. Interprétation retenue : évaporation totale 3ṁ en situation (2) (Tair > 5 °C). La puissance associée (3ṁ·∆Hvap ≈ 0,044 W) est négligeable devant les watts mis en jeu ; le résultat Tair,max ≈ 37 °C n'en dépend pratiquement pas.
- **Q19, surface d'échange** : la question parle de « surface en contact avec l'air » ; on a pris la surface totale du parallélépipède (4LH + 2H²), cohérente avec X = L/H = 3,3 fourni par l'énoncé. Si l'on ne comptait que les faces « dos + avant » du modèle thermique (2LH), les diminutions relatives seraient du même ordre (cas 1′ toujours optimal).
- **Q29, « laisser à l'air libre »** : interprété comme l'hydrolyse totale du lactose restant (48 g/L) en acide lactique, soit Dmax ≈ 505 °D ; le texte ne précise pas de cinétique, la réponse est la valeur asymptotique théorique.

## Vérifications de calculs reprises en relecture

- Q5–Q6 : ϕ = λLH(Tentrée−Tsortie)/e ; Rth = e/(λLH). OK.
- Q8–Q11 : 2LH = 0,60 m² ; Rdiff = 4,17 / 0,208 K/W ; Rcc = 0,417, Rr = 0,333, parallèle = 0,185 K/W ; R1 ≈ 4,35 K/W, R2 ≈ 0,39 K/W. OK.
- Q12–Q13 : (39−5)/4,352 = 7,81 W + 0,0145 W → pm0 ≈ 7,8 W ; 34/0,3935 = 86,4 W + 0,0145 → ≈ 86 W. OK.
- Q14 : C = µcLH² = 3,78×10⁵ J/K ; τ1 = C·R1 ≈ 1,64×10⁶ s ≈ 19 j ; T1 = 17 + 34 = 51 °C pour pm = pm0. OK.
- Q15 : pm(−8 °C) ≈ 10,8 W ; pm(+15 °C) ≈ 5,5 W. OK.
- Q16 : τ2/τ1 = R2/R1 ≈ 0,090 ; Tair,max : (39−Tair)/0,3935 + 0,044 = 5,5 → Tair ≈ 36,8 °C ≈ 37 °C. OK.
- Q18 : n(O₂) = PV/RT = 0,0433 mol/L à 278 K, 1 bar ; 466,7 kJ/mol O₂ → 20,2 kJ/L ; 470 J/min → 23 mL/min. OK.
- Q19 : S0 = 91,2 H² ; S1 = 81,2, S1′ = 58,2, S2 = 63,4, S2′ = 58,8 H² ; cas 1′ optimal, −36 %. OK.
- Q21 : q = Ωc²/(ω′0²+Ω′0²−ω²) ; ωr = √(ω′0²+Ω′0²). OK.
- Q22 : ω′0² = 2,33×10⁸ ; ωr² = 8,0×10⁸ ; Ω′0² = 5,66×10⁸ ; V0 = γP0 s′²/(m′Ω′0²) ≈ 5,9×10⁻¹⁰ m³ ≈ 0,6 mm³. OK.
- Q24 : 1/f1 = 40,5 m⁻¹ (f1 ≈ 24,7 mm) ; 1/f2 = 60 m⁻¹ (f2 ≈ 16,7 mm) ; A = 19,5 δ (mouton) vs 6,7 δ (homme). OK.
- Q25 : étapes 2 et 3 équilibrées ; log K3 = 5×0,74/0,06 = 61,7 → K3 ≈ 5×10⁶¹. OK.
- Q27 : V = mCu/(5×63,5×0,02) = mCu/6,35 ; 240 mg lactose → 67 mg Cu → V ≈ 10,6 mL. OK.
- Q28 : 0,111×2,1×10⁻³ mol dans 10 mL → 2,10 g/L → 21 °D > 18 (non frais) ; 1 mL de soude Dornic = 1 °D. OK.
- Q29 : 2,1 g/L AH → lactose hydrolysé = 2,1×342/360 ≈ 2,0 g/L ; hydrolyse totale des 48 g/L → 50,5 g/L AH → ≈ 505 °D. OK.
- Q32 : log K = 2×(1,42−1,56)/0,06 = −4,7 → K ≈ 2×10⁻⁵ ; réaction bilan Cl₂ + 2 NaOH → NaCl + NaClO + H₂O. OK.
- Q33–Q34 : régression de ln V1 = f(t) sur les 6 points : pente −k ≈ −2,0×10⁻³ s⁻¹ (écarts par intervalle de 180 s : −0,38, −0,32, −0,40, −0,35, −0,37) ; t½ = ln2/k ≈ 345 s ≈ 5,7 min. OK.
- Q35 : Ea = R ln5/(1/298 − 1/348) ≈ 27,7 kJ/mol ≈ 28 kJ/mol. OK.
- Q37 : ∆rH° = +150 kJ/mol ; ∆rS° = +150 J/(mol·K) ; non auto-entretenu en adiabatique (endothermique). OK.
- Q38 : ∆rG°(1000 K) = 0 → pCO2,eq = 1 bar ; à 1173 K, ∆rG° = −26,0 kJ/mol → pCO2,eq ≈ e^2,66 ≈ 14 bar. OK.
- Q39 : P = 2×900×873 + 20×150×10³ = 1,57×10⁶ + 3,0×10⁶ ≈ 4,6 MW. OK.
- Q40 : [OH⁻] = 10^−1,7 = 2,0×10⁻² mol/L ; [Ca²⁺] = 5,0×10⁻⁶/(2,0×10⁻²)² ≈ 1,3×10⁻² mol/L. OK.

## Erreurs trouvées et corrections

- Aucune erreur majeure relevée dans les deux corrigés. Corrections de forme apportées à la rédaction : une seule relation par bloc `$$…$$` (pas de relations séparées par des virgules ou `\quad` sur une même ligne), matrices inutilisées ici, aucune commande interdite (`\begin{align}`, `\newcommand`, TikZ), en-têtes conformes (`· Corrigé` / `· Corrigé guidé`), sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers, `### Q<n>` + `#### Solution` pour chacune des 40 questions, `> [!INDICATION]` avant chaque solution du guidé.
- Points de vigilance conservés tels quels (et signalés dans les solutions) : lecture du diagramme E–pH (Q31), décompte des contacts de la figure 5 (Q19), interprétation de « laisser à l'air libre » (Q29), seuil de sudation 5,1 °C (Q13/Q16).

## Questions non traitées

Aucune : les 40 questions du sujet sont traitées dans le brut et dans le guidé.
