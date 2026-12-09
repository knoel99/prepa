# CCINP MP — Physique-chimie 2016 · Revue du corrigé

*Relecture du corrigé rédigé par IA (brut et guidé) — session mistral-large-4 high, vitesse non renseignée.*

## Périmètre

Relecture des deux fichiers publiés pour l'épreuve CCINP MP Physique-chimie 2016 (slug `ccinp_mp_physique-chimie_2016`) : `corrige-brut_ccinp_mp_physique-chimie_2016.md` et `corrige-guide_ccinp_mp_physique-chimie_2016.md`, 71 questions (Q1–Q71, numérotation du sujet I.1.a … II.8.b conservée entre parenthèses), deux problèmes. Aucun `meta.json` n'est produit dans ce lot. Aucun rapport de jury de la session 2016 n'a été consulté : aucun bloc `[!JURY]` n'apparaît dans le guidé.

## Limites de la source (extraction texte sans OCR fiable)

Le sujet `data/sources/annales/ccinp_mp_physique-chimie_2016/sujet.txt` est une extraction texte où les figures sont des images sans texte et où quelques notations sont dégradées. Conséquences, traitées sans rien inventer :

| Question | Élément illisible ou dégradé | Traitement retenu |
|---|---|---|
| Q27 (I.9.b), Q36 (I.11.d) | Figures 10 et 11 du document réponse (diagrammes de Bode) : images sans texte | Méthode donnée (zones rectilignes, trois pulsations caractéristiques) et valeurs théoriques calculées à partir de $H(j\omega)$ avec $R = R_{mur}$, $C = C$ ; aucune valeur « lue » sur les figures. |
| Q54 (II.4.a) | Figure 6 (diagramme E–pH simplifié du chlore) : image, coordonnées des points A–D illisibles | Affectation A = Cl⁻, B = Cl₂, C = HClO, D = ClO⁻ déduite des potentiels standard du tableau 2 et des frontières à concentration 1 mol/L (pentes de Nernst), positions approximatives des points sur l'image. |
| Q61 (II.5.b) | Figure 8 (spectre d'absorption du bleu brillant) : image sans échelle fiable | $\lambda_{max}$ retenue entre 600 et 700 nm, valeur usuelle du bleu brillant FCF $\approx 630$ nm ; la limite est signalée dans le corrigé. |
| Q42 (I.12.f), Q16 (I.6.a) | Figures 1 (thermographie) et 5 (schéma électrique) : images | Réponses déductibles du texte (rayonnement IR négligé ; topologie du circuit décrite par l'énoncé : source de courant, C1, R1, R2∥C2) ; schémas redessinés en blocs texte, aucune figure SVG produite dans ce lot. |
| Q25 (I.8.d) | « R1 = R2 = 21 R » dans l'extraction | Lu $R_1 = R_2 = \frac12 R$ (fraction ½ perdue par l'extraction), cohérent avec I.6.b ($R_1 = R_2 = R_{mur}/2$). |
| Q45 (II.1.c) | Tableau 1 à recopier | Tableau reproduit avec les six n.o. (−I, 0, +I, +I, +III, +V). |

## Choix de rédaction assumés

- **Q33/Q36 (I.11)** : choix explicite de l'isolation **extérieure** ; les deux montages (Q31, Q34, Q35) sont donnés, et le commentaire de Q36 couvre aussi le cas intérieur ($\tau_i \approx 10\,RC \approx 30$ min) pour permettre l'identification des deux courbes de la figure 11.
- **Q59 (II.4.f)** : constantes calculées avec les E° des tableaux 2–3 tels quels ($\log K^\circ = nE^\circ_{cell}/0{,}06$), méthode attendue par l'énoncé ($\frac{RT}{F}\ln 10 \approx 0{,}06$ V) ; la variante à pH basique (couple O₂/OH⁻ à 0,40 V, $K_4^\circ \approx 10^{88}$) est signalée en remarque, la conclusion ($K_4^\circ \gg K_3^\circ$) étant inchangée.
- **Q69/Q71 (II.7.b, II.8.b)** : régressions linéaires de $\ln(A/A_0)$ (resp. $\ln A$) en fonction de $t$ ; pour le tableau 6, la pente de $\ln A = \ln A_0 - k_{app}'t$ est utilisée (indépendante de $A_0$). Les valeurs de $k_{app}$ sont données avec 2 chiffres significatifs, cohérents avec la dispersion des tableaux.
- **Q49 (II.2.d)** : comme $\Delta n_{gaz} = 0$, la pression totale reste $p_0$ et les $p^\circ$ se simplifient dans $K^\circ$ ; composition exprimée en fractions molaires et en pressions partielles.

## Vérifications effectuées

- **Numériques recalculés** : $C = 1{,}25\times10^{5}$ J/K et $t_f = 625$ s (Q1, Q3) ; $S_p = 65$ m², $C_{mur} = 2{,}15\times10^{7}$ J/K, rapport ≈ 172 (Q5–Q6) ; $D = 6{,}8\times10^{-7}$ m²/s (Q8) ; $P = 6{,}5$ kW > 2 kW (Q13) ; $R_{mur} = 1{,}54\times10^{-3}$ K/W (Q15) ; limites BF/HF de (1) et $U_{10} = (R_1+R_2)I_0$ (Q22) ; limites $C_2\to0$ et $C_2\to\infty$ redérivées (Q23) ; $H(j\omega)$ pour $R_1=R_2=R/2$, $C_2=\alpha C$ (Q25) ; pôles/zéro pour $\alpha=200$ : $\omega_1 \approx 5{,}2\times10^{-5}$, $\omega_2 \approx 1{,}0\times10^{-4}$, $\omega_3 \approx 1{,}0\times10^{-2}$ rad/s, $\omega_c \approx 1{,}4\,\omega_1$, $\tau \approx 1{,}4\times10^{4}$ s ≈ 4 h (Q26–Q29) ; $R_i = 1/65 = 1{,}54\times10^{-2}$ K/W = 10 $R_{mur}$ (Q30) ; $P_{min} = 10/(11R_{mur}) \approx 0{,}59$ kW (Q32) ; pour $\alpha=200$, $\beta=10$, isolation extérieure : $\omega_c \approx 1/(2111\,RC) \approx 2{,}5\times10^{-6}$ rad/s, $\tau_i \approx 4\times10^{5}$ s ≈ 4,7 j (Q35–Q36) ; $R_e = 1/650 = 1{,}54\times10^{-3}$ K/W = $R_{mur}$ = $R_i/10$ (Q39) ; $P = 10/(2R_{mur}) = 3{,}25$ kW, et 0,54 kW avec isolation (Q40).
- **Chimie** : $\Delta_r S_1^\circ = -18{,}4$ J/K/mol, $\Delta_r G_1^\circ = -5{,}96$ kJ/mol, $\Delta_r H_1^\circ = -11{,}4$ kJ/mol, $\Delta_f H^\circ(\mathrm{HClO(g)}) = -155$ kJ/mol (Q46–Q47) ; équilibre (1) : $x = \sqrt{K}/(1+2\sqrt{K}) = 0{,}435$, $p(\mathrm{Cl_2O}) = p(\mathrm{H_2O}) = 0{,}026$ bar, $p(\mathrm{HClO}) = 0{,}0078$ bar, vérifié en réinjectant dans $K^\circ$ (Q49) ; $a(\mathrm{NaCl}) = 564$ pm, $a/2 = 282$ pm ≈ $r_{Na^+}+r_{Cl^-} = 286$ pm (Q53) ; $c = 0{,}38$ et 1,55 mol/L (Q56) ; $\log K_3^\circ = 27{,}3$, $\log K_4^\circ = 33{,}3$ (Q59) ; $A/c \approx 1{,}23\times10^{5}$ L/mol/cm constant (tableau 4, Q63) ; $V_{mère} = 10{,}0$ mL (Q62) ; $[\mathrm{ClO^-}]_0/[\mathrm{E133}]_0 \approx 117$ (Q66) ; régressions : $k_{app} = 0{,}283$ min⁻¹ (tableau 5, r ≈ 0,9999), $k_{app}' = 0{,}138$ min⁻¹ (tableau 6) ; $\beta = \ln(2{,}04)/\ln2 \approx 1$, $k \approx 5{,}5\times10^{2}$ L·mol⁻¹·min⁻¹ ≈ 9,2 L·mol⁻¹·s⁻¹ (Q69–Q71).
- **Cohérence croisée** : la formule (1) de Q21 redonne bien $U_1 = (R_1+R_2)I_0$ à $\omega=0$ et les limites de Q23 ; le profil linéaire de Q10 redonne $T_{moy} = (T_{int}+T_{ext})/2$ en $L/2$ (Q11) ; le rapport $C_{mur}/C \approx 172$ justifie le commentaire de Q6.

## Erreurs trouvées à la relecture et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q25 (I.8.d) | Fraction « 21 R » de l'extraction | mineure | Lecture $R_1 = R_2 = \frac12 R$, signalée ici et cohérente avec I.6.b. |
| Q54 (II.4.a) | Coordonnées des points A–D illisibles (figure 6 image) | mineure | Affectation déduite des E° du tableau 2 et des pentes de Nernst ; limite signalée dans le corrigé et ici. |
| Q61 (II.5.b) | Échelle de la figure 8 illisible | mineure | $\lambda_{max} \approx 630$ nm (pic entre 600 et 700 nm), valeur usuelle du bleu brillant ; signalée. |
| Q27, Q36 | Figures 10 et 11 du document réponse illisibles | mineure | Pas de valeur « lue » sur les figures ; pulsations caractéristiques et $\omega_c$, $\tau$ calculées analytiquement à partir de $H(j\omega)$. |
| Forme | Vérification des règles LaTeX et de structure | — | Aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; pas de matrice (les quelques vecteurs sont en ligne) ; blocs `$$…$$` par paires, une seule relation par ligne de bloc ; pas de caractère de contrôle. En-têtes conformes (`# CCINP MP — Physique-chimie 2016 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; numérotation `### Q1 (I.1.a)` … `### Q71 (II.8.b)` complète (71 questions), chaque question suivie de `#### Solution` ; dans le guidé, au moins un `> [!INDICATION]` avant chaque `#### Solution` ; taille du guidé = 1,28 × celle du brut (52 324 caractères contre 40 770). |

## Questions non traitées ou traitées avec limite

Aucune question n'est sautée (71/71). Les questions appuyées sur des figures non OCRisées (Q27, Q36, Q54, Q61, et les schémas des Q16/Q31/Q41/Q42/Q44/Q51 redessinés en texte) sont traitées par la méthode, avec la réponse déductible des données chiffrées du texte ; la limite est signalée dans le corrigé et dans cette revue. Aucune valeur chiffrée tirée d'une figure illisible n'a été inventée.
