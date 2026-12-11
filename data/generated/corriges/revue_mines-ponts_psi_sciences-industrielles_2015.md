# Revue du corrigé — Mines-Ponts PSI, Sciences industrielles 2015

## Périmètre

Les 26 questions (Q1 à Q26) apparaissent dans les deux versions, dans la numérotation du sujet. Source : texte extrait des 12 pages de l'énoncé et des annexes en texte seul. Ni les annexes graphiques (schéma-bloc annexe 2, diagrammes de Bode annexe 3 et DR Q12, réponse temporelle annexe 4, dessins des annexes 5 à 7 et DR Q22), ni les 12 pages de document-réponse, ni un rapport de jury ne sont fournis en texte. Aucune cote n'a été déduite d'un axe gradué ou d'une courbe illisible.

## Résultats limités par la source

| Questions | Limite et traitement retenu |
|---|---|
| Q9 | Schéma-bloc de l'annexe 2 en image : décomposition des blocs B1–B7 reconstruite à partir des équations du moteur CC et de l'équation (1) ; H1(p) = F(p) inchangé. |
| Q12 | Diagrammes de Bode du DR en image : méthode de lecture des asymptotes donnée (palier 20log K, cassures à 1/τ1 et 1/τ2), formules littérales en fonction des données ; aucune valeur numérique inventée. |
| Q15, Q16 | K et τ1 issus de la lecture graphique de Q12 : résolution symbolique en u = KK1 (équation du second degré), compatibilité u > 1 vérifiée ; la valeur numérique est contournée par l'énoncé lui-même, qui fournit KBO = 1,1×10⁻³, ξ = 1,7, ω0 = 3 rad/s pour la suite. |
| Q20 | Réponse temporelle de l'annexe 4 en image : allure justifiée (écart pendant Γ ≠ 0, retour à zéro en régime), méthode de lecture du Tr5%, du dépassement et de l'erreur statique donnée ; valeurs non inventées. |
| Q22 | Dessin à l'échelle du DR en image (AB = 88 mm) : construction graphique décrite (arc de B autour de A, cercles de centre B et de rayon CB, intersections avec l'axe de la vis) ; ΔC non chiffré. |
| Q23 | PV exprimé en fonction de ΔC (PV = ΔC/29,3 mm) ; pas de valeur numérique sans la lecture de Q22. |
| Q25, Q26 | Annexe 7 en image : comptage présenté selon le modèle standard (2 pivots, 2 glissières, 4 rotules, 1 cardan ; N = 7, Σc = 42, h = 2) ; réduction de h par remplacement des glissières par des rotules (h = 0). |

## Points de contrôle

- **Q4 :** TMD appliqué en OS, point fixe du pied par rapport au sol, avec le transport du moment dynamique δ(OS) = OSG ∧ m1 a(G) (torse en translation) ; le TRD donne N = m1 g et T = m1 ÿG. Le signe de −m1 ZG ÿG (bras de levier ZG) a été vérifié.
- **Q5 :** la condition de non-basculement pendant le premier pas s'écrit (intervalle balayé par le ZMP) f/2 ≤ L ; le décalage ZG·a/g = 0,149 m ≈ L/2 place le ZMP au talon au début de la mise en accélération. fmax = 2L = 0,60 m, compatible avec Id 1.1.4 (150 cm). Le choix de modélisation retenu (pied fixe pendant le pas, ZMP balayant f/2) est cohérent avec l'intervalle [−f/4; +f/4] de l'énoncé.
- **Q6 :** |ÿG|max = μg = 0,981 m/s² < 1,39 m/s² (Id 1.1.3) : non compatible sur sol glissant, conclusion conforme à l'esprit du sujet.
- **Q8 :** seul A1 intervient (rotation autour de l'axe principal x0) ; J_eq = A1 + Jm/r² ; le terme d'inertie d'entraînement m1 ZG v̇ provient du référentiel non galiléen des jambes (translation v(t) de OT).
- **Q11 :** F(p) = K/((1+τ1p)(−1+τ1p)(1+τ2p)) avec K = kc/(r R m1 g ZG), τ1 = √(J_eq/(m1 g ZG)), τ2 = L/R ; ordre 3, classe 0, F(0) = −K (pôle instable +1/τ1).
- **Q14 :** le critère du revers usuel exige une BO stable ; ici le pôle +1/τ1 rend la BO instable → Nyquist généralisé (un encirclement direct de −1).
- **Q18–Q19 :** phase de la plante à 50 rad/s = −168,4° (dénominateur −276,8 + 56,7j, module 282,5) ; lead nécessaire 38,4° → a ≈ 4,3, Td ≈ 9,7×10⁻³ s ; Kp = 1/(√a × 3,89×10⁻⁶) ≈ 1,24×10⁵.
- **Q21 :** v = f/T = 1,5 m / 1 s = 5,4 km/h ≥ 5 km/h ; foulée nécessaire 1,389 m ≤ 1,5 m ; T = 1 s = limite de Id 1.1.5. Cohérent.
- **Q24 :** le tangage s'obtient par déplacements communs des deux chariots (vis en sens contraires, mains opposées), le roulis par déplacements opposés (vis dans le même sens).

## Compteurs

Le compteur ci-dessous compte une question dès qu'un résultat **demandé** (lecture graphique, affectation au schéma, valeur chiffrée) ne peut être entièrement restitué à partir du texte seul. Il s'agit des 7 numéros du tableau, non de questions omises. Les limitations documentaires ne sont pas comptées comme erreurs de calcul.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 7
