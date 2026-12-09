# Revue — Mines-Ponts PSI — Chimie 2021

Les deux versions (brut et guidé) traitent les **23 questions dans l'ordre du sujet** (A : Q1–Q3, B : Q4–Q6, C : Q7–Q9, D : Q10–Q16, E : Q17–Q23), avec `### Q<n>` puis `#### Solution` pour chacune. La source disponible est l'extrait textuel du sujet ; aucun rapport de jury ni corrigé officiel n'a été fourni.

| Questions | Limite de la source | Résultat conservé ou contrôle effectué |
|---|---|---|
| Q8 | Formulation « temps d'activité » ambiguë dans l'extraction | Interprétée comme l'activité résiduelle due à l'accident en 2016 : 2016 − 1986 = 30 ans = une demi-vie, donc $A = 8\,000/2 = 4\,000$ TBq. La question suivante (Q9, seuil 8000 Bq) confirme ce fil directeur. |
| Q17 | Document 1 (schéma du dispositif) = image non lisible | Méthode du montage à trois électrodes donnée (ET = travail, CE = contre-électrode, ER = référence, potentiostat, balayage de $E_{\mathrm{ET}}$ vs ER, mesure de $j$) ; rôle de la radiolyse de l'eau par le ⁹⁰Sr. Aucun détail propre à l'image n'est inventé. |
| Q19 | Document 2 (schéma de la pile AFC) = image non lisible | Les quatre espèces sont identifiées par leur rôle (H₂, O₂, H₂O, OH⁻) et l'affectation anode/cathode est déduite des gaz (a = anode alimentée en H₂, b = cathode alimentée en O₂, lecture usuelle du schéma) ; la numérotation exacte 1–4 sur la figure n'est pas affirmée. |
| Q21 | Allure des courbes demandée sans figure de référence | Valeurs caractéristiques certaines ($E_c = 0{,}39$ V, $E_a = -0{,}84$ V, f.é.m. $= 1{,}23$ V, $U \approx 0{,}63$ V avec les surtensions 0,5 V + 0,1 V) ; allure décrite en texte (surtension d'activation puis plateau de diffusion, chute vers 0 en court-circuit). |

**Points de validité.**

- **Q6** : $r = \frac{\sqrt3}{4}a - R = 144\sqrt3 - 132 \approx 117$ pm, cohérent avec le rayon ionique tabulé de $\mathrm{Sr^{2+}}$ (≈ 118 pm) — contrôle externe réussi.
- **Q11** : $\Delta_r H^\circ = -4$ kJ/mol, $\Delta_r S^\circ = -187$ J/K/mol, $\Delta_r G^\circ \approx +51{,}7$ kJ/mol, $\ln K_s \approx -20{,}9 \approx -21$, d'où $K_s = e^{-21} \approx 7{,}6\times10^{-10}$ avec l'approximation fournie par l'énoncé : la valeur demandée par le sujet est retrouvée, ce qui valide le calcul.
- **Q12 / Q16** : $s = \sqrt{7{,}6\times10^{-10}} \approx 2{,}8\times10^{-5}$ mol/L ; $K' = K_s\times K_{a1}/K_{a2} = 7{,}6\times10^{-6}$ ; $s' = (K'[\mathrm{CO_2}]/4)^{1/3} = (4{,}56\times10^{-8})^{1/3} \approx 3{,}6\times10^{-3}$ mol/L, soit un rapport $s'/s \approx 130$ — cohérence interne vérifiée (stoichiométrie $2\mathrm{HCO_3^-}$ par $\mathrm{Sr^{2+}}$ bien prise en compte, d'où le facteur 4).
- **Q9** : $t = t_{1/2}\log_2(10^{12}) = 30\times39{,}9 \approx 1{,}2\times10^3$ ans (≈ 40 demi-vies), cohérent avec $\lambda t = 12\ln 10 \approx 27{,}6$.
- **Q20 / Q22** : $E_c = 1{,}23 - 0{,}06\times14 = 0{,}39$ V et $E_a = -0{,}06\times14 = -0{,}84$ V, f.é.m. $= 1{,}23$ V indépendante du pH — les deux couples contenant autant de protons que d'électrons, le décalage de pH s'élimine dans la différence.
- **Q23** : $Q = 20\,\mu\mathrm{A}\times 8\ \mathrm{ans} \approx 5{,}0\times10^3$ C, $n_e = Q/F \approx 5{,}2\times10^{-2}$ mol, $n(\mathrm{O_2}) = n_e/4$ (4 e⁻ par O₂ à la cathode), $V = n V_m \approx 0{,}33$ L. Le rendement de 50 % mentionné dans l'énoncé n'intervient pas dans le bilan électronique à courant imposé — signalé explicitement dans les deux versions.
- **Forme** : en-têtes conformes, sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guide, `> [!INDICATION]` avant chaque solution du guidé, une seule relation par bloc `$$…$$`, pas de `\begin{align}` ni `\newcommand` ni TikZ, aucun caractère de contrôle. Longueur du guidé ≈ 1,5 × celle du brut.

**Décompte.** Aucune question omise. Aucune question n'est restée sans réponse ; seules les précisions propres aux images des documents 1 et 2 (numérotation exacte des espèces 1–4, détail du tracé de Q21) sont données par la méthode plutôt que lues sur la figure, et ne sont pas comptées comme des questions non traitées.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
