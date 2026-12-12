# Revue — CCINP MP — Physique 2023

**Périmètre :** 56 questions traitées dans chacune des deux versions (brut et guidé), à partir du texte extrait de `data/sources/annales/ccinp_mp_physique_2023/sujet.txt`. Aucun rapport de jury n'est fourni avec le sujet ; aucune attente ni citation n'est attribuée au jury (aucun bloc `[!JURY]` avec citation n'est produit).

| Passage | Limite ou point de vigilance | Traitement retenu |
|---|---|---|
| Extraction globale | Texte extrait sans OCR des figures ; plusieurs formules sont déformées (exposants, indices, signes perdus). | Formules reconstituées quand la physique et le contexte l'imposent, et signalées ici ; rien d'inventé au-delà de cette reconstitution. |
| Q6 | Équation du mouvement extraite de façon illisible (`ü_n = ω0²[u_{n+1} + u_{n−1} − α u_n]`). | PFD réécrit classiquement ; $\alpha = 2$ déduit du terme $-2u_n$. |
| Q9 | Relation de dispersion extraite avec des parenthèses illisibles. | Reconstitution standard $\omega^2 = 4\omega_0^2\sin^2(qa/2)$, cohérente avec Q11 (coupure $2\omega_0$) et Q12. |
| Q19 | Forme de $E_p$ extraite sans les carrés : `(k/4)(u_{n+1} − u_n ... u_{n−1} − u_n)`. | Interprétation retenue : partage moitié-moitié de chaque ressort entre ses deux atomes, $E_p = \frac{k}{4}[(u_{n+1}-u_n)^2 + (u_n-u_{n-1})^2]$ ; c'est la seule forme cohérente avec Q20 (résultat $\frac14 m\omega^2U_0^2$). |
| Q22 | Équation de d'Alembert extraite avec des symboles perdus. | Forme standard $\partial_t^2 u = \frac{ka^2}{m}\partial_x^2 u$, cohérente avec la célérité $c = a\omega_0$ demandée. |
| Q37 | Équation en $Z$ extraite partiellement (`d²Z/dr² − Z/λD² = 0`). | Reconstitution directe, cohérente avec Q36 (Poisson) et Q38 (solution de Yukawa). |
| Q39 | Intégrale donnée extraite sans le facteur $\lambda_D^2$ et sans le « 1 − » initial. | Valeur exacte utilisée : $\int_0^r x e^{-x/\lambda_D}\mathrm{d}x = \lambda_D^2[1 - e^{-r/\lambda_D}(1+r/\lambda_D)]$ ; cohérente avec $Q(\infty) = -e$ (écrantage parfait). |
| Q44 | Données numériques extraites en ordre dispersé. | $\gamma = 1{,}0\times10^{20}$ USI et $\sigma_0 = 1{,}0\times10^{-8}\ \text{C}\cdot\text{m}^{-2}$, seules valeurs cohérentes avec le « USI » et l'unité de densité surfacique. |
| Q17 | Données : $a$, $\Theta_0$, $m$ extraites sur une ligne rompue. | $a = 2{,}0\times10^{-10}$ m, $\Theta_0 = 0{,}10$ eV, $m = 1{,}0\times10^{-25}$ kg. |
| Q3, Q4 | Graphiques à tracer (vibration $\varepsilon(t)$, courbes de Morse et harmonique). | Description textuelle précise de la figure attendue ; aucune lecture graphique. |
| Q9, Q35, Q43 | Courbes à tracer ou à lire (dispersion, $n_\pm(U)$, $\sigma_{\text{air}}(t)$). | Allure décrite (quart de sinusoïde, droites de pentes opposées, exponentielle) ; aucune valeur lue sur une figure. |
| Q15 | Figure des trois courbes avec labels « Courbe 1/2/3 » non lisibles dans le texte. | Identification par critères mathématiques (valeur $-1$ en $x/a=1$, annulation et croisement en $x/a = 2^{-1/6} \approx 0{,}89$, limites en $0$ et $+\infty$) ; aucune correspondance « Courbe n° » inventée. |
| Q45 | Schéma de principe à tracer. | Schéma en bloc ` ```text ` avec sens réels des transferts. |
| Q53–Q56 | Le formulaire de fin de sujet (conductivité thermique de la glace notamment) n'est pas dans le texte extrait. | L'expression de $v_a$ repose sur l'approximation « situation peu modifiée » ($T \approx T_f$) annoncée par l'énoncé, qui ne fait pas intervenir $\lambda$ ; aucune valeur de $\lambda$ inventée. |
| Q17, Q22, Q26, Q44, Q48, Q49, Q53, Q56 | Applications numériques. | Expression littérale d'abord, puis valeur avec unité et 2–3 chiffres significatifs cohérents avec les données (ex. $k \approx 28{,}8\ \text{N/m}$, $P_{\min} \approx 4{,}7\ \text{kW}$, $e \approx 15$, $v_0 \approx 83\ \text{m/s}$, $\Delta P/P' \approx 5\ \%$). |
| Cohérence interne | Vérification croisée des résultats numériques entre questions (Q17 → Q22–Q23 ; Q48 → Q49–Q50 ; Q53 → Q56). | Cohérente : $c = a\omega_0 \approx 3{,}4\ \text{km/s}$, $\lambda = c/f \approx 6{,}8\ \text{mm}$ ; $e = Q_f^{total}/W^{total} \approx 15$ ; $v_a/v_0 \approx 4{,}8\ \%$. |

**Questions non traitables faute de source ou de figure : aucune.** Pour chaque question appuyée sur une figure illisible, la méthode et la réponse déductible du texte sont données dans les deux versions.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
