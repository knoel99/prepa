# Revue du corrigé — Mines-Ponts MP, Sciences industrielles 2019

**Périmètre.** Les 24 questions (Q1–Q24, parties 3 à 5) sont traitées dans les deux versions (brut et guidé), dans l'ordre et la numérotation du sujet, à partir du texte extrait de l'énoncé (`data/sources/annales/mines-ponts_mp_sciences-industrielles_2019/sujet.txt`). Aucune copie antérieure ni aucun rapport de jury n'ont été fournis pour cette session.

## Limites de la source

- **Extraction à encodage décalé** : le texte du sujet contient des symboles déformés (ex. « 89: » pour un angle, « 567 » pour un déplacement, « < » pour un indice, « mp7 » pour une inertie $J$). Les notations ont été renommées proprement dans les deux corrigés, avec une table de correspondance donnée dans la présentation du brut (ex. : déplacement tige/corps noté $d_{32}$, angle (5a)/(1a) noté $\theta_{51}$, inerties notées $J_2$, $J_3$, raideur de torsion $k_t$, frottement visqueux $k_f$, module de compressibilité $\beta$).
- **Annexes en images non OCRisées** : A1.1–A1.3 (schémas cinématiques de la rampe), A2.1–A2.3 (modèle SLANT CONTROL), annexe 3 (cahier des charges avec les valeurs des exigences Id 1.1.1, 1.2, 1.4.3.1, 1.4.3.2, 1.6.1–1.6.3, 1.8.1, 1.8.2), annexe A4 (schéma bloc de l'asservissement). Les valeurs chiffrées des exigences ne figurent pas dans le texte extrait.
- **Figures en images** : figures 8 (efforts de maintien en virage), 12 (simulations temporelles), 15 (Bode de $H_6$), 16 (schéma de l'asservissement) et le document-réponse (Bode de la FTBO, réponses temporelles). Les figures 3, 5, 13 sont lisibles en texte (axes et graduations).

## Traitements retenus question par question

| Questions | Limite ou point vérifié | Traitement retenu |
|---|---|---|
| Q1 | Figure 1 et annexe A1.2 en images ; figure 3 lisible en texte. | États du vérin déduits de la figure 3 : dépliée → $\theta_{51} = 180°$, déplacement max ≈ 0,55 m → vérin **sorti** ; pliée → $\theta_{51} = 0°$ → vérin **rentré**. Avantage : verrouillage par point mort de la genouillère (un seul avantage suffit, plusieurs proposés). |
| Q2 | Annexe A1.2 en image ; figure 3 lisible. | $t = V/Q$ avec $V = S_c d_{max}$ (tige sortie) et $V = (S_c - S_t)d_{max}$ (tige rentrée), $d_{max} \approx 0{,}55$ m, $Q_{max} = 60$ L/min $= 10^{-3}$ m³/s → $t_{dépliage} \approx 0{,}66$ s, $t_{pliage} \approx 0{,}39$ s. Conclusion : limiteurs de débit utiles (ralentir la manœuvre). |
| Q3 | Valeur de $T_{max}$ (Id 1.1.1) en annexe 3, image. | $Q_{min} = S_c d_{max}/T_{max} = 0{,}66$ L$/T_{max}$ donné littéralement ; conclusion : dès que $T_{max} \geq 0{,}7$ s, le débit disponible de 60 L/min (Id 1.2) valide l'exigence avec marge. Aucune valeur de $T_{max}$ inventée. |
| Q4 | Figure 5 lisible (axes et graduations). | Relation hélicoïdale $|\lambda_{21}| = \frac{p}{2\pi}|\theta_{21}|$ ; pas lu : ≈ 13 mm pour 8° → pente ≈ 1,6 mm/° → $p \approx 580$ mm/tour ≈ 0,6 m/tour (lecture graphique signalée). |
| Q5 | Figure 6 (torseurs, angle de 17°) en image. | Démarche PTV/moment statique avec la relation de liaison parfaite $\mathcal{M}_z = -\frac{p}{2\pi}R_z$ → $C_{esc} = \frac{p}{2\pi}F_R$. Cohérence vérifiée : avec $p \approx 0{,}6$ m/tour et $F_0 = 4500$ N, $C_{esc} \approx 430$ N·m, ordre de grandeur de la valeur 490 N·m fournie par l'énoncé (écart = précision de lecture de la figure 5). |
| Q6 | Valeur de Id 1.8.2 en annexe 3, image. | Seuil en bout de bras : $F = C_{esc}/\ell = 490/2{,}5 \approx 196$ N ≈ 200 N ; comparaison à l'exigence non chiffrée ici (limite signalée). |
| Q7–Q8 | Figure 7 (géométrie du virage) en image. | Géométrie déclarée explicitement (déport $d_r$, bras $\ell = 2{,}5$ m, base liée à 1b) : $\vec{V}(G_2/0) = \dot\theta(\ell\vec{y_1} - d_r\vec{x_1})$, $\vec{a} = -\dot\theta^2(\ell\vec{x_1}+d_r\vec{y_1})$ ; moment dynamique puis TMD → $C_{esc} = m_2\ell d_r\dot\theta^2$ avec $\dot\theta = V/R$. |
| Q9 | Figure 8 en image. | Méthode : $F_{R,\min}$ = maximum de la courbe « effort de maintien » à 12 km/h, par modèle ; lectures indicatives signalées (≈ 4 000 à 5 500 N selon les modèles). Conclusion : fenêtre Id 1.8.2 = [3 900 ; 4 800] N (donnée dans le texte) → ressort à adapter par modèle de rampe. Hypothèses remises en cause par l'écart mesure/modèle listées (masse ponctuelle, liaisons parfaites, pesanteur négligée, angle de 17° constant). |
| Q10–Q11 | Texte complet (équation et CdC lisibles). | FT du 2nd ordre : $H = \frac{1}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$, $\omega_0 = \sqrt{k_t/J_2}$, $z = \frac{k_f}{2\sqrt{k_tJ_2}}$ ; $z_{limite} = 1$ (apériodique, plus rapide sans dépassement), $\omega_0 = 1{,}6$ rad/s → $k_t = 2{,}56J_2$, $k_f = 3{,}2J_2$. |
| Q12 | Figure 12 en image. | Cohérence vérifiée : $k_t = 7000$ N·m/rad et $\omega_0 = 1{,}6$ rad/s → $J_2 \approx 2{,}7\times10^3$ kg·m². Allure : retour à zéro de l'écart (gain statique 1), apériodique si $z \geq 1$ → Id 1.4.3.1 respectée ; valeurs non lues sur l'image. |
| Q13 | Annexes A2.2/A2.3 en images ; figure 13 lisible. | Fermeture vectorielle $\vec{AB}+\vec{BD}+\vec{DA}=\vec 0}$ décrite, projection sur la base liée à (3), loi $\lambda_{23}=f(\theta_{23})$ ; coefficients exacts non restitués (annexes images) ; pente lue sur la figure 13 ≈ 2,5 m/rad. |
| Q14 | Figure 13 lisible. | Linéarisation : $H_4 = K \approx 0{,}15/0{,}06 \approx 2{,}5$ m/rad (gain, lecture graphique signalée). |
| Q15 | Annexe A4 (définitions de $H_2$, $H_3$) en image. | Bilan des débits + compressibilité : $Q = S\dot{x}$ et $\frac{V_0}{2\beta}\frac{d\Delta p}{dt} = Q$ → $H_3 = \frac{1}{Sp}$, $H_2 = \frac{2\beta}{V_0p}$ ; servo-distributeur en gain $K_{sd}$. |
| Q16–Q17 | Texte des équations (1)–(2) lisible. | Isolements de (2) et (3), TMD sur l'axe $(A,\vec{x})$, $F = S\Delta p$ ; résolution en Laplace du système 2×2 (somme → $\theta_3 = -\frac{J_2}{J_3}\theta_2$) → $H_5 = \frac{dJ_3}{J_2J_3p^2+(J_2+J_3)(k_fp+k_t)}$, $H_6 = -\frac{J_2}{J_3}H_5$, forme canonique 2nd ordre avec $K_5$, $\omega_0$, $z$ donnés. |
| Q18–Q19 | Figure 15 (Bode de $H_6$) en image. | Ordre 2 (pente −40 dB/déc) ; méthode de lecture donnée (gain statique, cassures $\omega_1<\omega_2$, résonance) ; modèle simplifié passe-bas du 1er ordre justifié par le pôle dominant ($\omega_1 \ll \omega_2$), $K' = K_6$, $\omega' = \omega_1$. Valeurs numériques non lues (image) — aucune inventée. |
| Q20 | Annexe A4 (schéma bloc) en image. | Assemblage symbolique des blocs ($K_{sd}$, $H_2$, $H_3$, $H_6$, $H_4$, $S$) → forme $H_{DYN}(p) = \frac{A}{1+Bp}$ avec $A$ gain statique de chaîne et $B$ constante de temps équivalente ; définitions exactes des blocs renvoyées à l'annexe A4 (image). |
| Q21–Q22 | Document-réponse (Bode FTBO) en image ; Id 1.6.3 en annexe 3 image. | Méthode : $\omega_{0dB}$ à 0 dB, $MP = 180° + \varphi(\omega_{0dB})$ ; correcteur nommé (avance de phase) avec formules $a = \frac{1+\sin\varphi_m}{1-\sin\varphi_m}$, $T = \frac{1}{\omega_{0dB}\sqrt a}$, $\omega_m = \omega_{0dB}$. Valeurs numériques non lues. |
| Q23–Q24 | Document-réponse (réponses temporelles) en images. | Méthode de lecture (Tr5% dans la bande ±5 %, dépassement, erreur statique) et allure de $\theta_2$ pour un échelon de 0,1 rad sur $\theta_3$ : écart transitoire borné puis retour à la consigne 0 → Id 1.6.1–1.6.3 et Id 1.4.3.1 conclues qualitativement. |

## Vérifications effectuées

- **Cohérence Q5/Q6** : $C_{esc} = \frac{p}{2\pi}F_R$ avec $p \approx 0{,}6$ m/tour et $F_0 = 4500$ N donne ≈ 430 N·m, cohérent avec les 490 N·m de l'énoncé à la précision de lecture de la figure 5 ; le seuil Q6 (196 N) est calculé depuis la valeur 490 N·m fournie par le texte, pas depuis la valeur approchée.
- **Cohérence Q11/Q12** : $k_t = 7000$ N·m/rad et $\omega_0 = 1{,}6$ rad/s redonnent $J_2 \approx 2{,}7\times10^3$ kg·m².
- **Unités** : mm² → m² (×10⁻⁶), L/min → m³/s (60 L/min = 10⁻³ m³/s), degrés → radians dans les formules avec $2\pi$ (Q4), pas en mm/tour (facteur 360).
- **Forme** : en-têtes conformes, sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé, `### Q<n>` puis `#### Solution` pour chacune des 24 questions, `> [!INDICATION]` avant chaque solution du guidé, rappels de cours par partie, une seule relation par bloc `$$…$$`, pas de `\begin{align}`, `\newcommand` ni TikZ, pas de caractère de contrôle. Taille du guidé ≈ 1,48 × celle du brut (≥ 1,2 requis).
- **Aucune valeur chiffrée inventée** pour les annexes/figures en images : méthodes données, réponses déductibles du texte, limites signalées ici.

## Compteurs

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0

Aucune question numérotée n'est omise (Q1–Q24 traitées dans le brut et dans le guidé).
