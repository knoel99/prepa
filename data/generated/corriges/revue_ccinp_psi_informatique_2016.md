# Revue — CCINP PSI, Informatique 2016

**Périmètre.** Corrigé original des 24 questions (Q1–Q24) établi sur le texte extrait du sujet PSIIN07 (session 2016, vendredi 6 mai 2016, 8 h – 11 h). Aucune copie antérieure ni aucun rapport de jury n'a été fourni. Langage retenu pour les deux corrigés : **Python** (l'énoncé autorise Python ou Scilab ; les équivalents Scilab sont signalés là où ils diffèrent : `unique`, `dec2bin`, indices à partir de 1). Les indications du guidé sont des pistes de résolution, sans attribution au jury.

- **Q1–Q2 — Convention de Mo.** Le cahier des charges « 1 Mo » est lu en convention informatique, 1 Mo = 2^20 = 1 048 576 octets, d'où τ ≈ 51,5 %. La variante décimale (1 Mo = 10^6 octets → τ ≈ 53,8 %) est indiquée entre parenthèses dans les deux corrigés.
- **Q3 — Calcul de l'entropie.** H ≈ 2,37 bits par caractère (valeurs arrondies : 2×0,3×1,737 + 4×0,1×3,322). La comparaison demandée est cohérente : la longueur moyenne 2,4 bits du codage proposé est supérieure à H, donc au-dessus de la borne de Shannon, avec τ = 40 % contre un taux limite ≈ 40,7 %.
- **Q8 — Indices des lignes.** Les lignes « i = 1, 11, 21, 31 » du sujet sont interprétées en 1-based (style Scilab) ; en Python, elles correspondent aux indices 0, 10, 20, 30. La convention retenue est explicitée dans le brut et le guidé.
- **Q12–Q13 — Premier échantillon.** Le tableau 2 laisse ∆1 et δ1 en tiret (échantillon de référence) : les tableaux `erreur` et `delta` renvoyés posent le rang 0 à 0, et la prédiction au rang k ≥ 1 est x̂k = x[k−1]. Les trois cas de l'équation (2) ont été vérifiés sur le tableau 2 (δ = 4, 1, 3 retrouvés).
- **Q14 — Suite codée.** Seuls les rangs k = 2 à 8 du tableau 2 sont codés (δ = 4, 10, 18, 18, 6, 1, 3) ; pour p = 3, 33 bits au total (tableau détaillé). Le rang de référence n'est pas codé, conformément au tiret du tableau 2.
- **Q15–Q16 — Codage de Rice.** `bin(r)[2:].zfill(p_opt)` garantit exactement p_opt bits (piège du remplissage à gauche signalé dans le guidé) ; `dec2bin` côté Scilab.
- **Q23 — Vecteur t.** La mémoire est calculée pour les 4 vecteurs x, y, u, v seuls (≈ 83 Mo, comme demandé) ; le total avec le vecteur t (≈ 104 Mo) est indiqué en complément. Conclusion : simulation faisable en mémoire.
- **Figures.** Les figures 1 à 7 du sujet (sonde, instruments, cube, architecture du compresseur, trajet, paramétrage) sont des images dans l'extraction texte. Aucune question ne dépend de leur lecture : les tableaux 1 à 4, l'équation (2), le tableau 2 et toutes les constantes numériques figurent en clair dans le texte. Aucune valeur n'a été inventée ; aucun traitement « figure illisible » n'a été nécessaire.

**Couverture.** Les 24 questions du sujet sont traitées, dans l'ordre et la numérotation exacts, dans le brut comme dans le guidé (24 `### Q<n>` et 24 `#### Solution` chacun). Aucune question sautée.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
