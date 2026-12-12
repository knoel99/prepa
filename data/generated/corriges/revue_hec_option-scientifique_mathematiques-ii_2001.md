# HEC Option scientifique — Mathématiques II 2001 · Revue

## Périmètre

Les deux corrigés ont été rédigés directement à partir de l’énoncé. La relecture porte sur l’intégralité de `sujet.txt` et sur les quatre pages de l’épreuve du 9 mai 2001, numérotées 1/4 à 4/4 aux pages 72 à 75 du recueil `sujet.pdf` du même dossier. Les deux exemples publiés ont servi de modèles de présentation. Aucune copie antérieure n’a été utilisée pour les solutions.

Les 19 questions numérotées donnent 38 solutions dans chacune des deux versions. Chaque sous-question a son propre repère, y compris les deux subdivisions de IV.4.

| Partie | Questions du sujet | Repères des corrigés | Nombre de solutions |
|---|---|---|---|
| I | 1, 2 a) à c), 3, 4 a) à c) | Q1 à Q8 | 8 |
| II | 1 a) à c), 2 a) et b), 3 a) à c), 4 | Q9 à Q17 | 9 |
| III | 1 à 3, 4 a) et b), 5 a) et b), 6 a) à c) | Q18 à Q27 | 10 |
| IV | 1 a) et b), 2 a) et b), 3 a) et b), 4 i) et ii), 5 a) à c) | Q28 à Q38 | 11 |

## Écarts de transcription et corrections

La gravité indique l’effet possible d’une lecture littérale du texte extrait. Les vérifications s’appuient sur les pages imprimées de l’épreuve.

| Questions | Difficulté dans le texte extrait | Gravité | Lecture retenue |
|---|---|---|---|
| I.1 et notations communes | Le symbole du délai ressemble à un A et la définition de la date manque. | Majeure | Les délais sont les $\Delta_i$. La date $T_n$ est la somme des $n$ premiers délais et $T_0$ vaut zéro. |
| I.1, III.4 b) | Le mot « variante » remplace « variance ». | Mineure | Calcul des variances par indépendance. |
| I.2 à I.4 | Le texte confond plusieurs inégalités strictes et larges. Le reste intégral est désordonné. | Majeure | I.2 étudie la condition stricte $T_n<t$. Le compteur de I.3 inclut les dates égales à $t$. Le reste de I.4 b) vaut la probabilité que $T_{n+1}$ ne dépasse pas $t$. |
| II.1 à II.3 | Les pertes, les bornes et les intersections sont parfois méconnaissables. | Majeure | La perte est le coût diminué des primes. En II.2 a), la condition de la borne supérieure est $L_2<a-x$. En II.3, les deux contraintes de solvabilité sont larges. |
| II.4 | Les fractions et l’exposant sont mal placés. | Majeure | Le terme constant supplémentaire dans la parenthèse est $rc/(c+r)^2$. Il vient de l’intégration sur la demi-droite négative. |
| III.1 à III.6 | La réunion, certaines bornes d’intégration et la fraction finale sont altérées. | Majeure | Le risque inclut le rang zéro. L’intégrale de III.3 commence en $-\infty$. III.6 c) demande la minoration $\Pi(a)\ge 1/2$. |
| IV.1 | La minoration de IV.1 b) manque entièrement. | Majeure | L’exposant imprimé est $-ar/[c(c+r)]$. La série exponentielle de IV.1 a) le redonne. |
| IV.2 à IV.5 | Les paramètres, les symboles de réunion et le préfacteur final sont dégradés. | Majeure | Le moment existe pour les paramètres positifs inférieurs à $1/c$. La série géométrique converge pour $\lambda\in]0,1/c-1/r[$. La réunion commence au rang un et le préfacteur final est $c/r$. |

## Vérifications mathématiques

- **Q5 et Q7.** L’événement d’une infinité de dates au plus égales à $t$ est négligeable par application de I.2 c) au seuil $t+1$. La fibre de zéro le contient par convention. Le brut obtient le reste par la formule de Taylor, le guidé par intégration par parties.
- **Q10 à Q19.** Les masses de la densité à gauche et à droite de zéro sont $r/(c+r)$ et $c/(c+r)$. Les expressions de la probabilité de déficit sur les deux premiers règlements se raccordent en zéro. Pour un capital négatif, les minorations restent valables et le rang zéro donne déjà le risque total.
- **Q23 à Q27.** La moyenne négative permet de majorer la probabilité de solvabilité par Bienaymé-Tchebychev. À l’équilibre, la variance d’un gain vaut $2c^2$. La limite de la probabilité de déficit au rang $n$ fournit seulement une borne pour la réunion. Le prolongement du bilan guidé démontre le résultat plus fort en comparant des débits de primes sur les mêmes trajectoires, après IV.5 c).
- **Q28 à Q35.** La récurrence porte sur tous les capitaux positifs ou nuls. La série des moments commence au rang un. Le choix d’un exposant intermédiaire permet d’absorber la constante du majorant.
- **Q36 à Q38.** La différence des solutions atteint en valeur absolue son maximum en un point fini $b$. La stricte positivité de $1-F(b)$ force ce maximum à être nul. Au paramètre $1/c-1/r$, le moment exponentiel vaut un et la série géométrique diverge. Seul le moment intervient dans la vérification finale.

Des intégrations numériques de contrôle ont été comparées aux expressions de la densité, de la fonction de répartition, du reste intégral, du risque à deux règlements et de l’équation de III.3. Par exemple, pour un coût moyen de 1, un débit de primes de 2 et un capital initial nul, le risque vaut **1/3** au premier sinistre, **11/27** sur les deux premiers et **1/2** sur l’ensemble des dates.

## Forme et incertitudes

Chaque corrigé comporte 38 rubriques de solution. Le guidé contient 50 indications et représente environ 2,1 fois la longueur du brut. Les formules en ligne et les blocs ont été contrôlés avec le lecteur Markdown et KaTeX du dépôt.

Aucune question ne dépend d’une figure. La lecture du PDF local a permis de lever les ambiguïtés de l’extraction. Aucune sous-question ne reste en suspens.
