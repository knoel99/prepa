# Revue — Mines-Ponts MP — Sciences industrielles 2023

**Périmètre.** Les 26 questions (Q1–Q26) sont présentes dans les deux versions, dans la numérotation du sujet, avec les titres de partie. Le texte extrait de `data/sources/annales/mines-ponts_mp_sciences-industrielles_2023/sujet.txt` constitue la seule source : pas d'OCR des figures, des annexes 1 à 5, du cahier réponses (figures A et B) ni des courbes de la figure 5 ; pas de rapport de jury ni de copie antérieure à comparer. Les résultats obtenus à partir d'équations explicites du texte ont été séparés des lectures de courbes.

| Question | Limite de source | Résultat conservé |
|---|---|---|
| Q1 | Schéma cinématique et paramétrage de l'annexe 2 en image ; seule la figure 3 (décrite en texte) est lisible. | Bilan PFS en O1 projeté sur $\vec{z_1}$ ; $C_0 = k(\alpha_{eq}-\alpha_0) - dM g_M\sin\alpha_{eq}$, cohérent avec l'eq. 1 imprimée dans le texte. |
| Q2 | Bras de levier déduit de la convention de l'eq. 1 (moment de pesanteur en $\sin\alpha$). | $\Delta C = m g_M c\sin\alpha_0 = 2{,}16$ N·mm ≥ 0,9 N·mm → exigence 1.1 validée ; le facteur $\sin\alpha_0$ est une hypothèse de convention, signalée ici. |
| Q3–Q6 | Éq. 1 et définitions de $\gamma_{x2}$ fournies dans le texte. | Moment cinétique $J\dot\alpha\vec{z_1}$, $\gamma_{x2} = \gamma_{x1}\cos\alpha + \gamma_{y1}\sin\alpha$, linéarisation avec élimination de $C_0$ par la condition d'équilibre. |
| Q7–Q9 | Tout en texte. | FT canonique, stabilité $k > dM g_M\cos\alpha_0$, $A = dM/K$, maximum de A à $\alpha_0 = 0$. |
| Q10 | Figure A du cahier réponses absente (image). | Méthode de lecture (bande [0,06 ; 3] rad/s, seuil 10 dB) ; conclusion « exigence 2.2 satisfaite » = lecture graphique à vérifier sur le cahier réponses. |
| Q11 | Schéma-bloc de la figure 4 en image, mais décrit en texte (chaîne des blocs lisible). | $H_\gamma = K_{HF}(1+a_1 p)/(1+b_1 p+b_2 p^2+b_3 p^3)$ avec $K_{HF}=dM K_D/K$, $a_1=\tau_H$, $b_1=\tau_H+K_1K_HK_DC_{HF}/K$, $b_2=J/K$, $b_3=J\tau_H/K$. |
| Q12–Q13 | Table 4 en texte. | Stabilité par les pôles (tous à partie réelle < 0) ; $K_1 = 0{,}5$ s (pôles réels, pas de résonance, pôle dominant le plus rapide) ; $\tau_2 \approx 1{,}56$ s, $\tau_3 \approx 0{,}107$ s. |
| Q14 | Courbes de la figure 5 en image. | 3.2 non satisfaite (analytique : $H_\gamma(0)$ fini → déplacement statique) ; 3.3 non satisfaite (lecture figure 5, signalée). |
| Q15–Q16 | Figure 6 décrite en texte. | Rôle de l'intégrateur du PI (écart statique nul) ; $H_{BO}$ ; $\tau_4 = \tau_2$. |
| Q17 | Figure B du cahier réponses absente (image). | Méthode : choisir $K_4$ pour un gain de $U/\gamma_{x2}$ dans [110 ; 120] dB sur [0,06 ; 3] rad/s ; aucune valeur numérique de $K_4$ inventée. |
| Q18 | — | Filtre passe-bande (allures BF/HF de $U/\gamma_{x2}$), intérêt pour la mesure dans [0,01 ; 0,5] Hz. |
| Q19–Q20 | Annexe 5 en image ; matrice P partiellement imprimée (6 termes manquants non visibles). | P reconstruite comme matrice des directions de sensibilité (azimuts $\beta_i$, élévation $\alpha_0$) ; sa structure est confirmée par la matrice $P^{-1}$ imprimée dans le texte (mêmes lignes, à l'ordre des lignes près). |
| Q21 | $P^{-1}$ imprimée mais extraction d mise en forme dégradée (ordre des lignes, signes des fractions). | $\gamma_{x0}^* = \gamma_{x0}$, $\gamma_{y0}^* = \gamma_{y0}$, $\gamma_{z0}^* = \gamma_{z0} + \varepsilon/\sin\alpha_0$ ; ordre des lignes de $P^{-1}$ rétabli par cohérence avec P ; le bruit ne pollue que la verticale, amplifié par $1/\sin\alpha_0$. |
| Q22 | — | $\alpha_0 = 90°$ minimise le bruit mais rend P singulière et ne maximise pas A (max à $\alpha_0=0$, Q9) → compromis $\alpha_0 = 30°$ (énoncé). |
| Q23–Q25 | Tout en texte. | $f_{ev\,min}=2$ Hz, $f_{ep\,min}=0{,}2$ Hz ; 24 h × 63 éch/s × 24 bits ≈ 16,3 Mo ; 500 Mo / 114,9 Mo/jour ≈ 4,3 → 4 jours complets. |
| Q26 | — | Trois éléments retenus avec leur rôle (recombinaison 3D, réglage à distance, asservissement HF/BF). |

**Contrôles de cohérence.** En Q1, le signe de $C_0$ est cohérent avec l'eq. 1 du texte ($C_0 = -dM g_M\sin\alpha_0$ à $\alpha_{eq}=\alpha_0$, terme constant éliminé en Q6). En Q6, la linéarisation de $\sin\alpha$ autour de $\alpha_0$ redonne exactement l'eq. 2 imprimée. En Q11, le degré 3 du dénominateur (2 pôles du pendule + 1 pôle du filtre HF) valide la forme demandée. En Q12, le choix $K_1 = 0{,}5$ s est justifié deux fois (pôles réels de la table 4 + bande passante). En Q21, $P\,P^{-1} = I$ a été vérifié sur les matrices retenues, et $\gamma^* = \gamma_0 + \varepsilon P^{-1}\mathbf{1}$ redonne bien une pollution verticale seule. En Q24, le décompte 3 systèmes × (20 + 1) voies est conforme au synoptique de la figure 8 (vitesse + position par pendule).

**Compteurs.** Le compteur de source inclut chaque question dont un résultat demandé ou sa validation sur le support imposé reste indisponible, même si toute la méthode ou une solution symbolique équivalente est fournie : Q10, Q14 (partie lecture figure 5), Q17, Q19. Ces limites documentaires ne sont pas comptées comme erreurs de calcul.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 4
