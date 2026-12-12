# Revue — CCINP PSI — Sciences industrielles 2023

## Périmètre et limites

Le corrigé couvre **Q1 à Q34** dans les deux versions (brut et guidé). La source est l'extraction texte des 20 pages du sujet, annexes et document réponse compris ; de nombreuses figures sont des images sans texte (pas d'OCR) : annexe 1 (blocs internes), annexe 2 (caractéristiques constructeur : longueur filetée, couple nominal du moteur), annexe 3 (vérin), annexe 6 (schéma paramétré), annexe 7 (diagrammes d'état), figures 7, 8, 13, 15, 16, diagrammes d'exigences (parties 1 et 6), courbes des DR (Q2, Q27, Q28, Q29, Q24). Aucun rapport de jury ni copie antérieure n'a été fourni. Pour chaque question appuyée sur une image, la méthode est donnée, la réponse déductible du texte est indiquée, et la limite est signalée ci-dessous ; rien n'a été inventé.

| Questions | Élément manquant (image) | Résultat conservé et limite |
|---|---|---|
| Q1 | Noms des 4 blocs de l'annexe 1 | Tableau MEI reconstruit sur la chaîne usuelle batterie → variateur → moteur → mécanique (+ informations) ; numérotation des lignes à confirmer sur l'annexe 1. |
| Q2 | Courbes de Ibat et Pbat du DR | Méthode donnée (zone de forte puissance positive = montée en charge, zone de puissance minimale/négative = descente à vide) ; le tracé des zones reste à faire sur le DR. |
| Q4 | Libellé de l'exigence d'autonomie (image) | Calcul complet : 3 744 Wh, 10,78 MJ à 80 %, 2 812 kJ/opération, N = 3 opérations ; la cohérence avec le CdC est conclue pour une exigence ≤ 3 opérations, à confirmer. |
| Q7 | Valeurs de la figure 7 (l3 en fonction de H) | Formule Δl3 = l3(H haute) − l3(H basse) avec H = 2L sinθ ; la valeur numérique est une lecture de la figure 7, non restituée. |
| Q8 | Longueur filetée retenue (annexe 2) | Inégalité L_filet ≥ Δl3 + L_écrou justifiée ; la valeur constructeur n'est pas lisible. |
| Q21 | Couple nominal du moteur (annexe 2) | Cth = 2,34 Nm donné par l'énoncé ; validation si Cth ≤ Cnom — Cnom non lisible, conclusion conditionnelle. |
| Q23 | Diagrammes d'état de l'annexe 7 (dont Mode Roulis) | Gabarits des modes Levage et Tangage proposés (groupements 4 identiques / « 1 » vs « 2 »), cohérents avec la figure 12 et la Q34 ; le diagramme Roulis exact n'est pas certifié. |
| Q24 | Chronogramme du DR | Signaux déduits de L+ puis T+ (VG1+ = 1 sur [0,t2], VG1− = VD2− = 1 sur [t1,t2], VD2+ = 1 sur [0,t1]) ; tracé à reporter sur le DR. |
| Q25 | Valeurs de la figure 13 (JΣ selon θ) | Hypothèse JΣ ≈ constante sur [45°,65°] ; la valeur entière retenue est une lecture de la figure 13, non restituée. |
| Q27 | Diagramme de Bode de F(p) pour KD = 1 (DR) | Méthode complète (translation de gain de 20 log KD, lecture à ω−135° et ω−180°) ; KD numérique et marges non restitués. |
| Q28 | Courbes de l3(t) et u(t) (DR, figure 15) | u_max = KD × ε(0+) = 186 V > 72 V (calcul pur, certain) → modèle non saturé non valide ; le Tr5% est une lecture de courbe DR. |
| Q29 | Courbe de l3(t) avec saturation (DR) + exigence de rapidité | Zones saturée (u = 72 V) / non saturée identifiées méthodiquement ; Tr5% et verdict = lectures DR/CdC. |
| Q31 | Exigence de précision du CdC (image) | l3∞ = −R·C_R0/KD = −1,1 mm (calcul pur, certain, C_R0 = 2,3 Nm, KD = 500) ; le verdict « respectée ou non » dépend de l'exigence, non lisible. |
| Q34 | Diagramme d'exigences (Id 4.2, 4.3.1, 4.3.2) | Réponses déduites du texte (roulage = 2 392 kJ > 420 kJ ; couple de charge prépondérant ; roulis : VG1 = VG2 et VD1 = VD2 ; PI : précision améliorée, stabilité et rapidité inchangées) ; la correspondance exacte Id ↔ exigence n'est pas certifiée. |

## Points contrôlés

- **Q5–Q6 :** cohérence géométrique vérifiée : H = 2L sinθ et λ = 2L cosθ redonnent H = λ tanθ (C à la verticale de O) ; A3, B3, C3, D3 recalculés par fermeture MN projetée dans R0 (A3 = 658,5 mm, B3 = −153 mm, C3 = 27 mm, D3 = −223,5 mm).
- **Q9 :** v43 = p·r·Nm/60 = Nm/480 mm/s, unités mm/s respectées.
- **Q10–Q17 :** torseurs écrits dans les bases demandées (B1, B2) ; Ω(2/0) = −θ̇ z0 (car β = π − θ) ; V_C = 2L cosθ θ̇ y0 cohérent avec Ḣ ; J1 = C1(O) (et non C1 + m1a1², C1 étant donné en O) ; J_Σ = J_m + k²(J1 + J2 + J_Mch).
- **Q18 :** signe de C_pes choisi pour coller à la forme imposée C_m = C_aa + ½(dJ_Σ/dt)ω_m − C_pes (C_pes = −2M_ch g L k cosθ, négatif en montée).
- **Q26, Q30, Q31 :** FTBO classe 1 (erreur de position nulle) ; G(0) = −R/KD (les termes K_eK_c se simplifient) ; l3∞ = −1,104 mm ; u_max = 186 V.
- **Q22 :** h = 3 − (6 − 3) = 0 ; mobilités et exigence Id 5.1 conformes à l'énoncé.
- **Forme :** en-têtes conformes, sections « Présentation du sujet » et « Bilan » présentes dans les deux fichiers, numérotation ### Q1…### Q34 avec #### Solution, indications `> [!INDICATION]` avant chaque solution dans le guidé, une relation par bloc `$$…$$`, matrices en Bmatrix, aucun `\begin{align}`, `\newcommand` ou TikZ, aucun caractère de contrôle ; taille du guidé ≈ 1,35 × celle du brut.

## Compteurs

Les limites documentaires ne sont pas comptées comme des erreurs. Le compteur de questions non traitées à partir de la source dénombre les questions **partiellement indécidables ou impossible à chiffrer exactement** sans les images : Q1, Q2, Q4, Q7, Q8, Q21, Q23, Q24, Q25, Q27, Q28, Q29, Q31, Q34. Aucune question n'est omise.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 14
