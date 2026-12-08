# Revue — Mines-Ponts MP-PC-PSI — Informatique commune 2020

Les deux corrigés traitent les **27 questions** du texte fourni. Aucun rapport de jury ni copie IA antérieure distincte n’a été fourni.

| Questions | Limite ou point contrôlé | Traitement retenu |
|---|---|---|
| Q3 et Q6 | L’extraction espace certains identifiants ; la syntaxe de jointure et les guillemets doubles de Q3 ne sont pas portables entre tous les dialectes SQL. | Interprétation de l’agrégat sur les sommets de la coque ; écriture SQL portable dans le guide. Les noms Python composés sont restitués avec des tirets bas. |
| Q5 | L’extraction de la figure 2(a) conserve les étiquettes, mais pas nettement les arêtes et traits de renvoi. | Les coordonnées identifient sans ambiguïté le triangle ordonné $(A,D,B)$ dans le plan $z=0$. L’attribution $S_4$ correspond au repère inférieur de face cachée. Les autres figures ne sont nécessaires à aucune lecture numérique. |
| Q13–Q14 | Le `return res` reproduit est à l’intérieur de la boucle sur les facettes, alors qu’un inventaire complet des sommets nécessiterait un retour après les boucles. | Les sorties et les complexités sont distinguées pour les deux indentations. Le parcours complet n’est pas présenté comme l’exécution littérale du code fourni. |
| Q15–Q17 | La taille réelle des objets Python est inconnue ; l’exemple typographique de matrice n’affiche pas tous les premiers indices. | Taille des seules hauteurs, en Mo et en Mio. Écriture de toutes les cases à partir de `[0][0]`, sans séparateur terminal. |
| Q18–Q19 | Le nombre de chiffres des indices n’est pas fixé. | Estimation à trois chiffres, séparateurs d’un octet, sans saut de ligne terminal. Le seuil de 26 667 est conditionnel à cette estimation ; le critère en largeur variable est donné. |
| Q20 et Q22 | Des signes ou exposants sont mal rendus dans le texte extrait. | Seuil de petites hauteurs lu comme $10^{-3}$ ; profondeur positive sous la surface. Le signe de la force est fixé par le caractère compressif de la pression et la normale sortante. |
| Q27 | Le canevas emploie `+` entre vecteurs représentés par des listes et ne fournit pas de valeur numérique de masse. | Remplacement par l’addition vectorielle ; la masse reste un paramètre physique connu du programme. |

**Questions non traitables faute de figure : aucune.** Les ambiguïtés de la source sont signalées dans les solutions concernées ; aucune valeur de hauteur, de masse ou d’étendue géométrique n’a été supposée pour obtenir un résultat numérique.

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0
