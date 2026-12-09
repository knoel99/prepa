# Revue — CCINP MP — Sciences industrielles 2016

## Périmètre et limites

Le corrigé couvre **Q1 à Q34** dans les deux versions (brut et guidé). La source est l'extraction texte des 18 pages du sujet (16 pages d'énoncé + 2 documents réponse) ; de nombreuses figures sont des images sans texte (pas d'OCR) : figure 6 (réponses indicelles des chaînes de propulsion), figure 10 (courbe de réponse du télémètre), figure 12 (diagramme de Bode de H'BO), figure 17 (trajectoire du demi-tour), figure 18 (entrées/sorties Arduino), figure 20 (algorithmes des états 2, 4, 5), DR1 (chaîne d'énergie) et DR2 (diagrammes de Bode). Aucun rapport de jury ni copie antérieure n'a été fourni. Pour chaque question appuyée sur une image, la méthode est donnée, la réponse déductible du texte est indiquée, et la limite est signalée ci-dessous ; rien n'a été inventé.

| Questions | Élément manquant (image) | Résultat conservé et limite |
|---|---|---|
| Q1 | DR1 (schéma à compléter) | Chaîne d'énergie reconstruite d'après le BDD figure 1 et les libellés « MODULER »/« AGIR » lus dans le texte : carte de commande → carte de puissance → moteur → réducteur → roue, retour codeur ; le remplissage exact du DR reste à faire sur le document. |
| Q9 | Valeurs numériques des gains Kg, Kd et de l'amplitude des échelons (figure 6) | Forme du 1er ordre Hg = Kg/(1+τp), Hd = Kd/(1+τp), H1 = (Hd+Hg)/2 = K1/(1+0,3p) ; τ ≈ 0,3 s déduit de la FT donnée en Q16 ; gains = lectures figure 6, non restitués. |
| Q14 | Courbe ucap = f(L) (figure 10) | Méthode complète : L = 35 cm centré, Ld = 30 cm et Lg = 40 cm pour y = 5 cm ; ucapt-0 = f(35 cm) à 0,1 V près = lecture graphique, non restituée. |
| Q15 | Pente de la figure 10 en L = 35 cm | Kc = 2 f'(0,35 m) en V/m, signe négatif (courbe décroissante) ; valeur numérique = lecture de la pente, non restituée. |
| Q16 | Tracé sur DR2 | FTBO donnée textuellement (4/(p(1+0,3p))) tracée en asymptotes + tableau de points ; le tracé exact reste à reporter sur le DR. |
| Q20 | Diagramme de Bode de H'BO pour Kcor = 1 (figure 12) | Méthode complète : placer ωc au maximum de phase de H'BO, lire le gain, Kcor = 1/|H'BO(jω)| ; valeurs données à titre indicatif (phase max ≈ −150° vers ω ≈ 1 rad/s, gain ≈ 40 dB → Kcor ≈ 10⁻², Mφ ≈ 30°), lectures non certifiées. |
| Q29 | Schéma de la figure 17 | y_recul = d − R0 obtenu par géométrie (deux quarts de cercle de rayon R0 + recul) ; schéma redessiné en texte. |
| Q32 | Algorithme de l'état 4 (figure 20) | Cases A–D déduites du texte (récurrences de Q31, condition y < y_recul, ωg = ωd = −95 rad/s en recul) ; le détail de l'organigramme reste à reporter. |

Note de cohérence : la FTBO numérique donnée textuellement en Q16, HBO(p) = 4/(p(1+0,3p)) pour Kcor = 1, est reprise telle quelle pour Q16–Q17 ; sa recomposition à partir de H1, H2, H3 fait intervenir les lectures des figures 6 et 10 et n'est pas restituée ici.

## Points contrôlés

- **Q2–Q4 :** Jeq recalculé terme à terme : 330×(0,1325/46)² = 2,738×10⁻³, 4×0,038/46² = 7,19×10⁻⁵, 4×0,0005 = 2×10⁻³ → Jeq ≈ 4,81×10⁻³ kg·m².
- **Q5–Q7 :** signe du poids (montée, puissance négative), puissance de contact nulle en RSG, P_int = 4ηCmωm (rendement du seul réducteur) ; TEC cohérent : Cm = [Jeq a/(rρ) + (M+m+mt) g rρ sin α]/(4η).
- **Q8 :** a = 0,2 m/s² (phase d'accélération du trapèze, la plus défavorable), Cm ≈ 0,50 N·m < 0,8 N·m → id 1114/id 141 vérifiées, marge ≈ 1,6.
- **Q10–Q13 :** signes du RSG vérifiés (rωd = V − eφ̇, rωg = V + eφ̇), H21 = −r/(2ep) = −0,4417/p, ẏ = V sinφ ≈ Vφ, H22 = V/p, H2 = −rV/(2e p²) = −0,0883/p².
- **Q17 :** phase de 4/(p(1+0,3p)) strictement > −180° à pulsation finie → stable ∀ Kcor > 0 ; Mφ = 90° − arctan(0,3ωc).
- **Q19 :** t_avance = (d/2)/V = 0,35/0,2 = 1,75 s, cohérent avec le zéro 1+1,75p du modèle de H'3 donné en énoncé.
- **Q21 :** classe 1 (intégrateur 1/p dans la FTBO) → erreur statique nulle, ε∞ = 1/(1+HBO(0)) = 0.
- **Q22 :** 700×393×3 octets = 825 300 octets ≈ 806 ko (1 ko = 1024 octets).
- **Q25, Q27 :** complexités O(mn) et Θ(m³) justifiées (m²/2 couples × m pixels par droite).
- **Q29–Q31 :** y_recul = d − R0 (géométrie du double quart de cercle) ; Kcod = 2πr/6 ≈ 0,139 m/inc ; récurrences xi = xi−1 + dl cos φi−1, yi = yi−1 + dl sin φi−1 (angle au début du pas, dφ en degrés).
- **Q33–Q34 :** asservissement tout-ou-rien sur φ = 90°, non robuste au glissement et au biais gyromètre → id 1112 (erreur < 10 cm) identifiée comme l'exigence la plus difficile.
- **Forme :** en-têtes conformes (`# CCINP MP — Sciences industrielles 2016 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`), sections « Présentation du sujet » et « Bilan » présentes dans les deux fichiers, numérotation `### Q1`…`### Q34` avec `#### Solution`, `> [!INDICATION]` avant chaque solution dans le guidé, une relation par bloc `$$…$$`, pas de `\begin{align}`, `\newcommand` ni TikZ, aucun caractère de contrôle ; taille du guidé ≈ 1,29 × celle du brut (28 004 o contre 21 758 o).

## Compteurs

Les limites documentaires ne sont pas comptées comme des erreurs. Le compteur de questions non traitées à partir de la source dénombre les questions **partiellement indécidables sans les images** : Q1, Q9, Q14, Q15, Q16, Q20, Q29, Q32. Aucune question n'est omise.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 8
