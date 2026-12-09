# Revue — CCINP PC Chimie 2015 (ccinp_pc_chimie_2015)

Relecture des deux corrigés (`corrige-brut_ccinp_pc_chimie_2015.md`, `corrige-guide_ccinp_pc_chimie_2015.md`) rédigés à partir de `data/sources/annales/ccinp_pc_chimie_2015/sujet.txt` (extraction texte du sujet, 14 pages, 55 questions).

## Source et limites générales

- Le sujet a été lu **en entier**. C'est une épreuve à questions : deux parties indépendantes (Partie A « autour du calcium », QA1.1–QA6.6, 25 questions ; Partie B « synthèses de fragments de l'amphidinol 3 », QB1.1–QB2.12, 30 questions), gabarit « à questions » appliqué dans les deux corrigés (`### Q<n>` puis `#### Solution`, numérotation exacte du sujet conservée sous la forme QA1.1…QB2.12), avec `## Présentation du sujet` et `## Bilan` dans le brut et le guide.
- **Limite majeure de la source** : `sujet.txt` est une extraction texte sans OCR des figures. La structure de l'amphidinol 3, les structures du (−)-menthol et des composés 1–14, les fragments C17–C21 et C14–C24, la figure 1 (diagramme Ca–Mg, lisible seulement comme positionnement de nombres) et la figure 5.2 (diagrammes d'OM) sont des **images sans texte**. Règle appliquée : méthode complète + réponse déductible du texte (formules brutes, noms, données chiffrées du texte) ; aucune structure graphique restituée telle quelle ni aucune valeur lue sur une image inventée ; limite signalée question par question et dans l'inventaire ci-dessous.
- Les mots écrits **en gras** dans le document 3 (four à chaux) ne sont pas conservés par l'extraction : les étapes du procédé sont commentées à partir du texte restant, avec la limite notée.
- La plupart des composés de la partie B1 sont néanmoins **déductibles du texte seul** (formules brutes données : C₇H₇SOCl pour 2, C₄H₇O₃Na pour 4 ; noms : méthyl-para-tolylsulfoxyde 1, chlorure de 4-méthoxybenzyle, 1-bromoprop-2-ène ; données RMN/IR) et ont été écrits en formules topologiques ; les composés 10–14 et les fragments de la partie B2 restent des descriptions textuelles (auxiliaire chiral, sultame, diène, métathèse).

## Points relus question par question

| Question | Point relu | Nature | Gravité | Traitement retenu |
|---|---|---|---|---|
| QA1.1–QA1.2 | noyau $^{40}_{20}$Ca (20 p, 20 n) ; config. $[\mathrm{Ar}]4s^2$, 2 e⁻ de valence, colonne 2, période 4 | atomistique | majeure si faux | valeurs sûres (Z = 20, A = 40). |
| QA2.1–QA2.3 | ordre 1, $k = \ln 2/T$ ; $P_K(t) = P_K(0)e^{-(k_1+k_2)t}$ ; $P_{Ar} = \frac{k_2}{k_1+k_2}(P_K(0)-P_K(t))$ et relation (1) | cinétique nucléaire | majeure | dérivations refaites ; la relation (1) du document 1 est restituée sous la forme $P_K(0)/P_K(t) = 1 + \frac{k_1+k_2}{k_2}P_{Ar}/P_K$ (le texte extrait de la relation est tronqué ; la forme restituée est la forme standard, cohérente avec la relation (2) donnée explicitement ensuite) — choix signalé ici. |
| QA2.4 | relation (2) $t \approx \frac{1}{k_2}P_{Ar}/P_K$ ; âge d'Okote | calcul | majeure (valeur) | $k_2 = 0{,}7/11{,}9\times10^9 = 5{,}9\times10^{-11}$ a⁻¹ ; $P_{Ar}/P_K = 8{,}3\times10^{12}/8{,}6\times10^{16} = 9{,}7\times10^{-5}$ ; $t \approx 1{,}6\times10^6$ ans ; hypothèse vérifiée ($\approx 9\times10^{-4} \ll 1$). |
| QA3.1–QA3.3 | projection face CFC (coins z = 0,1 ; centre z = 0,1 ; milieux d'arêtes z = 1/2) ; coordinence 12, 4/maille, $R = a\sqrt{2}/4 \approx 198$ pm ; 4 sites oct., 8 sites tét. | cristallo | majeure si faux | calculs refaits ; cohérence avec la donnée R(Ca) ≈ 200 pm notée. |
| QA3.4 | alliage Ca–Mg : ΔR/R = 25 % > 15 % (Hume-Rothery), structures différentes → composé défini CaMg₂ ($w = 48/88 \approx 0{,}55$) | cristallo/alliage | majeure | argumentaire numérique complet ; lien avec la phase C de la figure 1. |
| QA4.1 | C = CaMg₂ (conversion w → x molaire) | diagramme | majeure | $x_{Mg} \approx 2/3$. |
| QA4.2 | domaines I–IV | diagramme (figure) | majeure (lecture) | I = L, II = L + Ca(s), III = Ca + CaMg₂, IV = CaMg₂ + Mg, avec les coins L + CaMg₂ signalés ; la figure 1 étant un positionnement textuel, la lecture des domaines est faite par convention standard (liquidus 842→E1→C(715)→E2→650 °C) — limite notée ici. |
| QA4.3 | courbe d'analyse thermique de w = 0,35 | diagramme (figure) | majeure (méthode) | allure complète (liquidus T_L, plateau eutectique à 445 °C = E1, pentes justifiées par C_p et chaleurs latentes) ; T_L est une lecture de figure (entre 445 et 715 °C), non chiffrée — seule 445 °C est dans le texte. |
| QA4.4 | excès de Ca et Mg pur | diagramme | mineure | non, le solide obtenu est Ca + CaMg₂ (domaines riches en Ca), pas Mg pur. |
| QA5.1 | CO₃²⁻ : résonance, plan triangulaire (120°) | VSEPR | majeure si faux | ordre de liaison 4/3. |
| QA5.2 | $s = \sqrt{K_s} = 10^{-4{,}2}$ mol/L ≈ 6 mg/L | calcul | majeure (valeur) | M(CaCO₃) = 100 g/mol ; commentaire : cohérent avec « 15–20 mg/L » à un facteur près, écart dû aux propriétés basiques négligées. |
| QA5.3–QA5.5 | effet du pH (Le Chatelier) ; $s^2 = K_s(1 + h/K_{a2} + h^2/(K_{a1}K_{a2}))$ ; CaCO₃ + CO₂ + H₂O ⇌ Ca²⁺ + 2HCO₃⁻ | acido-basique | majeure | dérivations refaites avec Ka1 = 10⁻⁶·⁴, Ka2 = 10⁻¹⁰·³ ; à pH 8–8,3, HCO₃⁻ dominant. |
| QA6.1–QA6.2 | équation de calcination ; variance v = 3+2−1−3 = 1 (0 à P fixée) | thermo | majeure | conclusion : équilibre triphasé à T unique pour P donnée. |
| QA6.3 | Δ_rH° = +150 kJ/mol, Δ_rS° = +150 J/K/mol à 1 000 K ; Δ_rG°(1000 K) = 0 | calcul | majeure (valeurs) | refait terme à terme avec la table 1 (−600, −350, −1100 ; 105, 270, 225) ; optimisation : T ↑ et/ou P(CO₂) ↓. |
| QA6.4 | auto-entretien adiabatique à 1 000 K ? | thermo | majeure | non (endothermique ; il faut un apport externe). |
| QA6.5 | T > 1 000 K dans le four | thermo | majeure | $T_{eq} = \Delta_rH°/\Delta_rS° = 1000$ K ; à 1 bar il faut $T > 1000$ K. |
| QA6.6 | commentaire du document 3 (gueulard, lits pierre/charbon, T > 1 000 K, ébraisoir, extinction) | compréhension | mineure | équations de calcination/extinction/carbonatation ; Δ_rH°(CaO+CO₂→CaCO₃) = −150 kJ/mol avec la table 1 ; **mots en gras non conservés par l'extraction** — signalé. |
| QB1.1–QB1.2 | conformation chaise all-équatoriale du (−)-menthol ; (−) = lévogyre ; descripteurs (1R,2S,5R) | stéréochimie | majeure | le squelette du menthol (2-isopropyl-5-méthylcyclohexan-1-ol) est déductible du texte (positions 1, 2, 5) ; descripteurs usuels du (−)-menthol. |
| QB1.3 | Cram de 1, descripteur (RS) selon doc. 4 (O > p-Tol > Me > xx) ; moment dipolaire (S=O polaire + pyramide) | stéréochimie | majeure | description textuelle de la représentation de Cram (pas de dessin inventé). |
| QB1.4–QB1.7 | 2 = chlorure de sulfinyle C₇H₇SOCl ; 3 = sulfinate de menthyle (mécanisme addition-élimination, pyridine) ; cristallisation d'un diastéréoisomère ; CH₃MgI (analogie Grignard/ester) plutôt que CH₃I | chimie orga | majeure | formules déductibles des formules brutes du texte. |
| QB1.8–QB1.11 | 4 = 4-hydroxybutanoate de sodium (C₄H₇O₃Na) ; échange OH/D₂O ; IR (3320 OH, 2950 CH, 1560 COO⁻ résonant) ; RMN : Hc = CH₂–OH (3,8 ppm, t), Hb = CH₂–COO⁻ (2,5 ppm, t), Ha = CH₂ central (1,8 ppm, multiplet) | spectro | majeure | attribution refaite avec la table 2 et la règle du n+1 (J = 6,1 et 7,5 Hz différentes → multiplet). |
| QB1.12–QB1.14 | 5 = ester méthylique (SN2 sur CH₃I) ; H₂ avec NaH (pas NaOH : saponification de l'ester) ; séquence 4-bromophénol → PMB-Cl (méthylation, Grignard, paraformaldéhyde, SOCl₂) | chimie orga | majeure | mécanismes usuels. |
| QB1.15–QB1.18 | protons acides = CH₃–S(O)– (carbanion stabilisé, doc. 4) ; 7 = cétone (addition sur l'ester puis élimination de MeO⁻, config. RS conservée) ; 8 = alcool (IR : 1711 → 3400, S=O à 1030 conservé, 2 diastéréoisomères) ; 9 = aldéhyde (Pummerer) | chimie orga | majeure | formules topologiques déductibles (6 = ester méthylique à éther PMB lu dans le texte). |
| QB2.1–QB2.4 | 10→11 (cyclisation de type ène/hydroamination) ; 11→12 (NaH + halogénure d'alkyle R–X, N-alkylation SN2) ; 13 = 12 allylée en α ; intérêt = auxiliaire chiral (sultame d'Oppolzer) | chimie orga (figures) | majeure (méthode) | structures 10–14 en images : réponses par la méthode et le texte (rôles déductibles), groupe R de QB2.2 non restitué (figure) — limite notée. |
| QB2.5–QB2.6 | réactif de métathèse = alcène terminal CH₂=CH–X (X = groupe du fragment, figure) ; mécanisme de Chauvin : A = B = éthène, M3 = métallacyclobutane | chimie orga | majeure | B2.6 entièrement déductible du mécanisme décrit en texte (figure 5.1) ; B2.5 : famille du réactif déductible, X lu sur figure — limite notée. |
| QB2.7–QB2.12 | H₂ : σ (V, liante) / σ\* (S, antiliante) ; interactions de symétrie (2s, 2p_z ↔ σ ; 2p_y ↔ σ\* ; 2p_x non liant) ; carbène singulet HO = 3a₁, BV = 1b₁ ; d_z² ↔ 3a₁ (ψ₂/ψ₃), d_xz ↔ 1b₁ ; ψ₃ antiliante ; [2+2] par double recouvrement HO/BV | OM | majeure | construction refaite dans le repère imposé (H dans (yz), (xz) bissecteur, axe z) ; la figure 5.2 étant une image, les diagrammes sont décrits en texte, pas redessinés. |

## Contrôles de forme effectués

- En-têtes conformes : `# CCINP PC — Chimie 2015 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guide ; 55 questions `### QA1.1` à `### QB2.12`, chacune suivie de `#### Solution`, dans l'ordre et la numérotation du sujet ; aucune question sautée.
- Guide : au moins une `> [!INDICATION]` avant chaque solution (1–2 indications graduées, sans le résultat) ; rappels de cours en tête de partie et blocs `#### Compléments de cours` après A6, B1, B2 ; blocs `[!METHODE]`/`[!PIEGE]` non systématiques. Taille : guide = 58 750 octets, brut = 38 735 octets, soit **1,52×** (≥ 1,2 requis).
- LaTeX : pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ ; pas de matrice (non nécessaire) ; `$$` par paires ; **une seule relation par bloc `$$…$$`** ; résultats finaux en `\boxed{…}` ; aucun caractère de contrôle ; UTF-8 sans emoji.
- Brut sans aucun bloc `[!INDICATION]`/pédagogique.
- Fichiers écrits : exactement trois, dans `data/generated/corriges/_lot/ccinp_pc_chimie_2015/` (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) ; pas de `meta.json` (hors périmètre demandé).

## Erreurs trouvées et corrigées pendant la relecture

1. **QB2.9, QB2.12 (forme)** : caractères non latins égarés (« 金属 ») dans une parenthèse du brut → corrigés en « carbène » ; une tabulation parasite (caractère de contrôle) dans « π\toile » (QB2.12) → corrigée en « π* » par réécriture du fichier ; relecture finale sans caractère de contrôle.
2. **QA2.3 (contenu)** : la relation (1) du document 1 est tronquée dans l'extraction texte (« P_K0/P_Kt = (k1+k2)/k2 P_Ar t ») ; la forme restituée $P_K(0)/P_K(t) = 1 + \frac{k_1+k_2}{k_2}\frac{P_{Ar}}{P_K}$ est la forme standard, cohérente avec la relation (2) donnée explicitement ensuite — choix signalé ici.
3. **QA4.2–QA4.3 (source, figure 1)** : le diagramme est un positionnement textuel (nombres 842, 715, 660, 650, 516, 445 et graduations w) ; la lecture des domaines I–IV et la valeur du liquidus T_L à w = 0,35 sont faites par convention standard ; seule la température du plateau eutectique (445 °C) est textuelle. Aucune température de liquidus inventée.
4. **QB2.1–QB2.5 (source, images)** : structures de 10–14, du fragment C14–C24 et groupe X du réactif de métathèse non OCRisés → réponses par la méthode et les éléments déductibles (rôles, mécanismes, familles de réactifs) ; rien d'inventé.
5. **QA6.6 (source)** : mots en gras du document 3 non conservés par l'extraction → commentaire des étapes à partir du texte restant, limite notée dans les deux corrigés.

## Questions non restituables depuis la source texte (inventaire)

- **QA4.2, QA4.3** : lecture fine de la figure 1 (température du liquidus à w = 0,35, position exacte de E1) — allure de la courbe et plateau à 445 °C donnés, valeurs de liquidus non restituées.
- **QB1.1, QB1.3, QB1.16** : dessins exacts (conformation de Cram du menthol, représentation de Cram de 1 et de 7) — descriptions textuelles données à la place.
- **QB2.1, QB2.2, QB2.3, QB2.5** : structures exactes de 10, 11, 12, 13, 14, du fragment C14–C24 et du groupe X du réactif de métathèse (images) — méthodes, rôles et formules déductibles donnés.
- **QB2.7, QB2.8, QB2.11, QB2.12** : diagrammes d'OM de la figure 5.2 (image) — constructions décrites en texte dans le repère imposé, non redessinées.
- **QA6.6** : mots en gras du document 3 (non conservés par l'extraction).

Aucune valeur chiffrée provenant de ces figures n'a été inventée.
