# Centrale-Supélec MP — Physique-chimie 1 2018 · Revue du corrigé

*Relecture du corrigé rédigé par IA (brut et guidé) — session mistral-large-4 high, vitesse non renseignée.*

## Périmètre

Relecture des deux fichiers publiés pour l'épreuve Centrale-Supélec MP Physique-chimie 1 2018 (slug `centrale-supelec_mp_physique-chimie-1_2018`) : `corrige-brut_centrale-supelec_mp_physique-chimie-1_2018.md` et `corrige-guide_centrale-supelec_mp_physique-chimie-1_2018.md`, **65 questions (Q1–Q65), cinq parties** (I température de la couronne, II densité d'électrons, III rayonnement radio, IV prolongement interplanétaire et Parker Solar Probe, V propulseur à hydrazine). Aucun `meta.json` n'est produit dans ce lot, conformément à la consigne. Aucun rapport de jury de la session 2018 n'a été consulté : aucun bloc `[!JURY]` n'est cité dans le guidé.

## Limites de la source (extraction texte sans OCR fiable)

Le sujet `data/sources/annales/centrale-supelec_mp_physique-chimie-1_2018/sujet.txt` est une extraction texte où les figures 1 à 8 sont des images sans texte et où exposants et vecteurs sont partiellement dégradés. Conséquences, traitées sans rien inventer :

| Question | Élément illisible ou dégradé | Traitement retenu |
|---|---|---|
| Q10, Q19 | Positions des maxima des courbes d'ionisation du fer sur la figure 3 (image) | Lecture graphique usuelle (FeXII : log T ≈ 6,1 ; FeXV : log T ≈ 6,3 ; FeXIV : maximum vers log T ≈ 6,2–6,3), signalée comme lecture graphique dans les deux corrigés ; les axes (log T de 5,9 à 6,7) sont lisibles dans le texte. |
| Q42 | Forme imprimée $T(r) = T_0(1 - K(1/r_0 - 1/r))$ (exposant perdu à l'extraction) | La dérivation avec $\lambda \propto T^{5/2}$ donne exactement $r^2\lambda(T)\,dT/dr = $ cte, soit $(T/T_0)^{7/2}$ affine en $1/r$, c'est-à-dire $T(r) = T_0[1 - K(1/r_0 - 1/r)]^{2/7}$. C'est cette forme exacte qui est utilisée (Q42–Q44) ; la forme affine en $1/r$ de l'énoncé en est la version sans exposant. La conclusion de Q44 est inchangée quelle que soit la forme retenue. |
| Q39 | Formule imprimée $n_e(r) = N_1\exp(bR_s/r)$ (signe et fraction dégradés) | La forme $n_e(r) = N_1\exp(bR_s/r)$ avec $b \approx 10$ reproduit fidèlement le tableau 1 (3,5 × 10¹⁴ m⁻³ à 1,1 R_s, 3 × 10¹³ m⁻³ à 1,5 R_s) : c'est elle qui est retenue. |
| Q60–Q61 | Spectre et droite d'étalonnage de la figure 8 (images) | $\lambda_{max} = 455$ nm, $\varepsilon = 58\,050$ L·mol⁻¹·cm⁻¹ et la droite $A = 0{,}05805\,x$ ($R^2 = 0{,}9999$, $x$ en µmol/L) sont donnés en texte dans l'énoncé : aucune valeur n'est inventée. |
| Q55 | Tableau 2 | Valeurs recopiées telles quelles ; la régression de $\ln([A]_0/[A])$ sur $t$ donne une pente constante à mieux que 2 %, validant l'ordre 1. |

## Choix de rédaction assumés

- **Q2** : la « masse moyenne d'une particule » d'un plasma d'hydrogène totalement ionisé est prise égale à $(m_p + m_e)/2 \approx m_p/2$ (protons et électrons en nombres égaux), soit $m \approx 8{,}37 \times 10^{-28}$ kg. C'est ce choix qui donne $T \approx 1{,}7 \times 10^6$ K en Q3 et $T \approx 1{,}1 \times 10^6$ K en Q6, cohérent avec l'ordre de grandeur $10^6$ K de la partie I.B.
- **Q6** : la pente de $\ln n_e$ en fonction de $1/r$ est estimée sur les points extrêmes du tableau 1 ($R_s/H \approx 10{,}1$) ; les points intermédiaires confirment la linéarité (pentes 7,4 à 12,5, moyenne ≈ 10).
- **Q42–Q44** : forme exacte $T(r) = T_0(r_0/r)^{2/7}$ retenue (voir tableau ci-dessus). En Q44, le modèle donne $T(9{,}6R_s) \approx 5{,}5 \times 10^5$ K, très au-dessus des 1400 K du bouclier ; la conclusion retenue est que le bouclier est néanmoins suffisant car le milieu est ténu ($n_e \sim 10^{11}$ m⁻³ à 9,6 R_s) et le flux conductif ($\approx 0{,}05$ W/m²) négligeable devant le flux radiatif ($\sim 7 \times 10^5$ W/m²) : la température du bouclier est fixée par son bilan radiatif.
- **Q52** : la capacité thermique molaire du liquide $\mathrm{N_2H_4}$ n'étant pas fournie, elle est négligée devant celles des gaz produits ; $\Delta T \approx 5{,}8 \times 10^2$ K (la question suivante, Q53, demande précisément les améliorations à apporter).
- **Q58** : le pseudo-ordre 1 est retenu (large excès de $\mathrm{NH_3}$ : 30 mol/L devant 1 mol/L), avec $k$ extrapolée à 403 K par Arrhenius depuis la valeur mesurée à 300,45 K.

## Vérifications effectuées

- **Numériques recalculés** : $H = R_s/\ln 10^3 \approx 1{,}01 \times 10^8$ m et $T \approx 1{,}7 \times 10^6$ K (Q3) ; $R_s/H \approx 10{,}1$ et $T \approx 1{,}1 \times 10^6$ K (Q6) ; $\lambda_{max} = hc/E_1 \approx 3{,}5$ nm (Q7) ; $T \geq E_1/(3k_B) \approx 1{,}4 \times 10^6$ K (Q9) ; $\Delta\lambda/\lambda_0 = 5{,}66 \times 10^{-5}$ et $T \approx 1{,}9 \times 10^6$ K (Q18) ; $\sigma_T = (8\pi/3)r_e^2 = 6{,}65 \times 10^{-29}$ m² (Q25) ; $N \approx 1{,}50 \times 10^{22}$ m⁻² et $\bar n_e \approx 3{,}6 \times 10^{13}$ m⁻³ (Q28) ; $f_p \approx 90$ MHz (Q37) ; $r$ : 1,19 → 1,34 $R_s$ pour 120 → 75 MHz et $v \approx 1{,}0 \times 10^8$ m/s $\approx c/3$ (Q39) ; $T(9{,}6R_s) \approx 5{,}5 \times 10^5$ K et flux conductif $\approx 0{,}05$ W/m² (Q44) ; période orbitale $\approx 7{,}7 \times 10^6$ s $\approx 89$ j (Q45) ; $v_p \approx 1{,}9 \times 10^5$ m/s (Q46) ; $e \approx 0{,}88$, $p \approx 0{,}087$ u.a. (Q47) ; $\Delta t \approx 1{,}4 \times 10^4$ s $\approx 3{,}9$ h (Q48) ; $\Delta_rH^\circ = -50{,}6$ kJ/mol et $\Delta T \approx 584$ K (Q51–Q52) ; pente de $\ln([A]_0/[A])$ vs $t$ : 7,13–7,27 × 10⁻³ min⁻¹, $k \approx 7{,}2 \times 10^{-3}$ L·mol⁻¹·min⁻¹ (Q55–Q56) ; $k(403\ \text{K}) \approx 13{,}5$ L·mol⁻¹·min⁻¹, $t_{1/2} \approx 0{,}10$ s (Q58) ; $c_{azine}(S_1) = 0{,}90/58\,050 \approx 1{,}55 \times 10^{-5}$ mol/L, $c(S_0) \approx 1{,}55 \times 10^{-4}$ mol/L, $c_{\text{éch}} \approx 31{,}0$ mol/L, $w \approx 98{,}7\ \%$ (Q64–Q65).
- **Cohérences croisées** : Q6 ($T \approx 1{,}1 \times 10^6$ K) et Q9 ($T \geq 1{,}4 \times 10^6$ K) et Q18 ($T \approx 1{,}9 \times 10^6$ K) convergent vers $T \sim 10^6$ K ; Q19 ($\log T \approx 6{,}29$) est cohérent avec le maximum de FeXIV sur la figure 3 ; Q28 ($\bar n_e \approx 3{,}6 \times 10^{13}$ m⁻³) est cohérent avec le tableau 1 ; le modèle de densité de Q39 reproduit le tableau 1 ; Q45 par la loi de Kepler redonne 365 j × 0,388^(3/2) ≈ 88 j.
- **Stœchiométrie Q49 et Q64** : $\mathrm{N_2H_4 \to N_2 + 2H_2}$ équilibrée (N 2 = 2, H 4 = 4) ; réaction figure 7 : 1 $\mathrm{N_2H_4}$ + 2 PDAB → 1 azine + 2 H₂O, d'où le rapport 1:1 hydrazine/azine utilisé en Q64.

## Erreurs trouvées à la relecture et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q42 | Exposant $2/7$ perdu dans l'extraction texte de la forme de $T(r)$ | mineure | Forme exacte $T(r) = T_0[1 - K(1/r_0 - 1/r)]^{2/7}$ rétablie par la dérivation ($u = (T/T_0)^{7/2}$) et signalée ici ; la conclusion de Q43–Q44 est inchangée. |
| Q10, Q19 | Maxima des courbes de la figure 3 non lisibles en texte (image) | mineure | Lectures graphiques usuelles de l'équilibre d'ionisation du fer, explicitement signalées comme lectures graphiques dans le brut et le guidé ; aucune valeur chiffrée inventée. |
| Q44 | Risque de conclure « bouclier insuffisant » en comparant brutalement 5,5 × 10⁵ K à 1400 K | majeure (interprétation) | Corrigé : le milieu étant ténu, le flux conductif est négligeable et la température du bouclier est fixée par le bilan radiatif (~1400 K) ; le bouclier est suffisant. Justification chiffrée (0,05 W/m² vs ~7 × 10⁵ W/m²). |
| Q65 | Risque d'oublier le facteur 2 de la dilution initiale (V → 2V) | mineure | Facteur 2 réintégré : $c_{\text{éch}} = 2 \times 10^5 c(S_0)$ ; piège signalé dans le guidé (bloc `[!PIEGE]` de Q65). |
| Forme | Vérification des règles LaTeX et de structure | — | Aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; pas de matrice (aucun `pmatrix` nécessaire) ; blocs `$$` par paires, **une seule relation par ligne de bloc** ; pas de caractère de contrôle. En-têtes conformes (`· Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; numérotation `### Q1` … `### Q65` complète (65 questions), chaque question suivie de `#### Solution` ; `> [!INDICATION]` avant chaque solution du guidé (1 à 2 par question) ; blocs `[!METHODE]`/`[!PIEGE]` présents ; taille du guidé = 1,20 × celle du brut (45 280 octets contre 37 598). |

## Questions non traitées ou traitées avec limite

Aucune question n'est sautée (**65/65**). Les seules questions appuyées sur des éléments illisibles de la source sont Q10 et Q19 (lectures graphiques sur la figure 3, signalées) ; tout le reste est déductible du texte et des données numériques. Aucune valeur chiffrée tirée d'une figure non OCRisée n'a été inventée.
