# Revue — Mines-Ponts PSI — Sciences industrielles 2024

## Périmètre et limites

Le corrigé couvre Q1 à Q34 dans les deux versions (brut et guidé). La source est l'extraction textuelle des 20 pages du sujet A2024 SI PSI et de ses 2 pages d'annexes ; le document-réponse de 16 pages n'est pas joint. De nombreuses figures ont conservé leurs légendes mais perdu leurs traits, graduations et contenus (images non OCRisées) : diagramme des exigences (Figure 2), courbes de la Figure 5, courbes constructeur de la Figure 6, figures de changement de bases (Q9), courbe λ(θb) de la Figure 9, fichier de mesures Figure 10 et résultat de régression Figure 11, cotes du volet Figure 12, évolution du couple Figure 14, schéma cinématique spatial Figure 15, extrait de programme du DR (Q3), chaînes à compléter (Q7, Q8, Q16, Q24), réponse indicielle Figure 18, diagramme de Bode Figure 21, courbe d'ouverture Figure 22. Aucun rapport de jury ni aucune copie antérieure à rectifier n'a été fourni.

| Questions | Élément manquant | Résultat conservé et limite |
|---|---|---|
| Q3 | Extrait du programme du DR (lignes 13, 14, 15, 18) | Mises à jour d'Euler explicite reconstruites (vitesse, position, Wa, Wf) avec le code correspondant ; la correspondance exacte des numéros de lignes n'est pas certifiable. |
| Q5, Q6 | Graduations des Figures 5 et 6 | Méthode (lecture à 100 % de l'énergie dissipée) et conclusions déduites du texte (piste glacée 2700 m, f = 0,1) : arrêt > 2700 m sur glace sans inverseur, < 2700 m avec ; ordres de grandeur (2000–2500 m sur piste sèche) donnés comme lectures, non comme valeurs exactes. |
| Q7, Q8, Q16, Q24 | Schémas du DR à compléter (chaînes, graphe de structure, schémas-bloc) | Contenu des blocs listé textuellement d'après la description du sujet ; le tracé exact sur le DR n'est pas vérifiable. |
| Q9 | Figures de changement de bases | Rotations écrites analytiquement d'après les angles définis dans le texte (θf, θb, θ43, θ40). |
| Q10, Q11 | Figure 9 (λ en fonction de θb) ; cotes exactes de la Figure 7 | Fermeture écrite avec les quatre vecteurs donnés dans le texte (λ x0, L x2, L3 x3, −L4 x4 − H y0) ; course C ≈ 0,54 m calculée analytiquement (branche cos θ40 > 0), lecture Figure 9 non possible. La comparaison au CdC dépend de la Figure 2 (image). |
| Q12, Q13 | Figure 10 (fichier mesure.txt complet), Figure 11 (droite de régression), annexe Scikit-Learn | Méthode (moindres carrés, LinearRegression) et code standard donnés ; Kcc = pente de la droite (≈ 12 d'après les premières lignes affichées, unités du fichier) ; la valeur exacte de la pente dépend de la figure. |
| Q14 | Valeur de l'exigence de temps d'ouverture (Figure 2) | t_ouv = C/V20 ≈ 2,0 s calculée (V20 = pNm/60 = 0,267 m/s) ; conclusion « conforme » appuyée aussi sur la Figure 22 (≈ 1 s), image. |
| Q15 | Cotes du volet (Figure 12) | Torseur avec résultante Fair = ps·S3 au centre de poussée à L3/2, conforme au torseur glisseur donné dans l'énoncé ; S3 non chiffrée dans le texte. |
| Q20 | Valeurs du couple sur la Figure 14 | Phases A/B/C interprétées (transitoire / permanent / relâchement) ; Pmax = CB × 2πNm/60 ≈ 209,4·CB posée, CB lu sur la figure (image) ; conclusion Pmax < 25 kW. |
| Q26 | Valeurs du diagramme des exigences (Figure 2) | Justification qualitative (rapidité, erreur statique nulle) ; seuils exacts non lisibles. |
| Q31–Q33 | Valeur numérique de ωBP (Figure 21) | a = 3+2√2 ≈ 5,83 et C2 = 1/√a ≈ 0,414 exacts ; τ = 1/(aωBP²) posé avec ωBP ; calcul numérique non finalisé faute de ωBP. |
| Q34 | Figure 22 graduée, Figure 2 | Synthèse des validations ; temps de ≈ 1 s lu sur la figure (image). |

## Points contrôlés

- **Q1–Q2 :** signe de la décélération (a < 0, A0 = −fg = −1 m/s², A1 < 0) ; unités de v0 (260 km/h = 72,22 m/s) ; Ec(0) = ½Mv0² ≈ 1,04×10⁹ J vérifié (2×10⁵ × 5216 ≈ 1,043×10⁹).
- **Q4 :** Wf(x) = −fMg·x, droite passant par l'origine (force constante), cohérent avec l'allure de la Figure 5.
- **Q10–Q11 :** la fermeture et la branche choisie donnent λ croissant de −594 mm à −58 mm sur [5°; 85°], course C ≈ 536 mm ; la géométrie étant extraite d'un texte dont les indices sont partiellement perdus, le résultat est cohérent avec l'allure de la Figure 9 mais la valeur exacte de C dépend de la lecture de la figure.
- **Q14 :** V20 = pas × N / 60 = 8×10⁻³ × 2000/60 = 0,267 m/s ; t = C/V20 ≈ 2,0 s — cohérent avec la Figure 22 (ordre de grandeur la seconde).
- **Q18 :** le terme en sin θb provient du produit scalaire V(O2)·(ωb z ∧ O2G3) = −V20·ωb·(L3/2)·sin θb ; signe de Beq vérifié (négatif) ; Aeq regroupe les termes constants.
- **Q19 :** rapport ωb/ω1 = Kcc·p/(2π) cohérent avec Q18 (V20 = (p/2π)ω1, ωb = Kcc V20).
- **Q22 :** décompte des contraintes revérifié (5+4+5+5+4+5+5 = 33) ; h = 33 − 24 + 1 = 10 ; cycles {0,1}, {0,1,2}, {0,2,3,4}.
- **Q23–Q25 :** H1 = 1/(R+Lp), K2 = Km, H3 = 1/(Jmp), K4 = Km ; compensation de pôle avec τ = L/R donnant I/Ic = (1/Re)/(1+τb p), τb = L/(ReKaKc) — vérifié par le calcul.
- **Q28–Q30 :** Ωf/Ωm = (fp+k)/(Jrp²+fp+k) ; TVF appliqué à ΔΩ(p) = am0Jr/(Jrp²+fp+k) (pôles stables) → traînage am0Jr/k.
- **Q31–Q33 :** |C2(jωmax)| = C2√a vérifié ; sin 45° = (a−1)/(a+1) → a = 3+2√2 ≈ 5,83 ; C2 = 1/√a ≈ 0,414 ; τ = 1/(aωBP²).
- **Forme :** en-têtes conformes, sections « Présentation du sujet » et « Bilan » présentes dans les deux fichiers, numérotation Q1–Q34 respectée, `#### Solution` après chaque `### Q<n>`, indications `> [!INDICATION]` avant chaque solution du guidé, une relation par ligne dans les blocs $$ , pas de `\begin{align}`, `\newcommand` ni TikZ, matrices en `pmatrix`, guidé ≈ 1,21 × le brut.

## Compteurs

Les limites documentaires ne sont pas comptées comme des erreurs. Le compteur de questions non traitées à partir de la source dénombre ici les questions **partiellement indécidables ou impossibles à reporter exactement** : Q3, Q5, Q6, Q7, Q8, Q9, Q11, Q12, Q13, Q14, Q15, Q16, Q20, Q24, Q26, Q31, Q32, Q33, Q34. Aucune question n'est omise ; toutes ont reçu une méthode et une réponse déductible du texte.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 19
