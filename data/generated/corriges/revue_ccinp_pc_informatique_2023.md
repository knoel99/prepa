# Revue — CCINP PC — Informatique 2023

Les deux corrigés traitent les **27 questions** du texte fourni (Q1 à Q27, dans la numérotation du sujet). Aucun rapport de jury ni copie IA antérieure distincte n'a été fourni.

| Questions | Limite ou point contrôlé | Traitement retenu |
|---|---|---|
| Q2 | La fonction `conversion_gris` de l'énoncé contient deux coquilles : `initialise(p, q, 0)` avec `p, q` non définis (ce sont `n0, n1`), et `img[i, j] = int(val)` invalide pour une liste de listes. | Coquilles signalées dans la solution (conformément au N.B. de l'énoncé) ; code corrigé implicite (`img[i][j]`, `initialise(n0, n1, 0)`) ; complexité Θ(pq) inchangée. |
| Q4 | Les quatre propositions de `bilineaire` sont données dans le DR en texte ; seule la structure des indices permet de conclure. | La 2ᵉ proposition (colonne droite, haut) retenue ; les trois autres rejetées pour mélange des indices des 4 voisins. |
| Q5 | La matrice de rotation inverse (angle −α) n'est pas écrite telle quelle dans l'énoncé. | Matrice inverse déduite de celle de l'énoncé (rotation −α) ; test de bornes `0 <= x < p-1 and 0 <= y < q-1` justifié par l'accès `im[int(x)+1][int(y)+1]` de `bilineaire`. |
| Q6 | Résultat de 18 − 23 en uint8 non explicité dans le texte. | Calcul mod 256 : −5 ≡ 251 ; explication du terme (pix1 − pix0) qui déborde dans `lineaire`, cause de la pixellisation (figure 5, image non OCRisée, analysée qualitativement). |
| Q8 | La liste exemple de l'énoncé comporte un chevauchement en 102 ([73, 102] puis [102, 132]). | Signalé comme coquille d'extraction ; l'algorithme proposé produit des blocs disjoints [deb, i−1]. Aucune valeur inventée. |
| Q9–Q10 | L'algorithme de recherche de l'orientation est décrit en texte ; le DR donne le squelette de `rotation_auto`. | Terminaison par division par 2 de l'intervalle ; méthode nommée « recherche ternaire » ; complétion des trois cas (max en ac / c / cb) cohérente avec le squelette du DR. |
| Q11–Q13 | Figures 10 à 13 en images ; les valeurs des 9 pixels sont données en texte, et les étiquettes des figures 11–13 (0/0, 5/210, 6/45, 6/20, 4/235, 1/255, 2/5) sont lisibles dans l'extraction. | Graphe 3×3 reconstruit (S→i = val(i), i→P = 255−val(i), arêtes de grille = 5) ; graphe réduit du DR (S, 1, 2, 4, P) reconstruit et **validé par l'exemple de coupe de l'énoncé** (A = {S,1,2}, B = {P,4} → 20+5+255+45 = 325) ; Edmonds-Karp déroulé en 3 étapes (45, 5, 20), flot max = 70. |
| Q14 | La coupe minimale se déduit du graphe résiduel final. | A = {S, 2}, B = {1, 4, P} ; capacité 0+20+5+45 = 70 = flot max (théorème flot max / coupe min vérifié). |
| Q15 | La figure 14 est une image ; `numpy.int_(numpy.logical_not(sgm))` produit des 0/1 et non des 0/255. | A = côté source = pixels clairs (fond), B = côté puits = pixels sombres (caractère), déduit des capacités S→i = val(i) et i→P = 255−val(i) ; analyse du débruitage par les arêtes de capacité 5 ; la coquille 0/1 vs 0/255 est signalée en remarque, sans inventer de comportement de la librairie. |
| Q16–Q18 | Schéma relationnel donné en texte (SYMBOLES, CARACTERES, FONTES). | Requêtes SQL portables (JOIN explicite, BETWEEN, GROUP BY + COUNT) ; aucune hypothèse sur le dialecte. |
| Q19 | Le code de `lire_symbole_fichier` est donné ; l'exemple « Zurich Light BT_majuscules18_10.png » est explicité dans l'énoncé (majuscule K). | Traçage pas à pas : car, num = "10", var = "majuscules", ind = 0, retour "K" — cohérent avec l'énoncé. |
| Q23–Q25 | « Méthode de tri performante » non nommée dans l'énoncé. | Tri fusion (ou tri par tas) en Θ(n log n) ; K minima par insertion en Θ(nK), comparaison nK ≪ n log n pour n grand et K ≤ 5. |
| Q27 | Le tableau de résultats est donné en texte dans l'énoncé. | Commentaire fondé uniquement sur ce tableau : la base doit couvrir la variabilité des fontes (79 → 40×79 → 320×79 images), K = 1 et K = 4 donnent les mêmes résultats. |

**Questions non traitables faute de figure : aucune.** Toutes les figures (1 à 14) sont des images non OCRisées, mais chaque question qu'elles illustrent est résoluble à partir du texte : méthode donnée, réponse déductible des données textuelles (pixels de la figure 10, étiquettes des figures 11–13, coupe 325, résultats de Q8 et Q27). Aucun résultat numérique graphique n'a été inventé ; les figures 5, 6, 14 ne donnent lieu qu'à une analyse qualitative.

- erreurs_majeures: 0
- erreurs_mineures: 3 (coquilles de la source signalées et traitées : Q2 code `conversion_gris`, Q8 chevauchement en 102 de la liste exemple, Q15 valeurs 0/1 vs 0/255 de `graph_cut`)
- questions_non_traitees_source: 0
