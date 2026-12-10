# ENS PSI — Physique U 2018 · Revue du corrigé

## Périmètre

Le contrôle couvre les 64 questions des 15 pages de « Jonctions Josephson et cryogénie ». Les deux corrigés ont été rédigés à partir du sujet. Les figures nécessaires ont été consultées dans le PDF local et les vérifications s’appuient sur l’énoncé et ses données chiffrées. Le dossier local de l’épreuve contient le sujet et son extraction texte.

## Écarts dans l’énoncé et hypothèses du corrigé

| Repère | Nature | Traitement |
|---|---|---|
| Q1 et Q5 | Convention de signe | Le signe positif de (2) est présent dans le PDF. Le bilan avec $\rho=-2e|\Psi|^2$ donne $\partial_t\rho-\partial_x I=0$. Le courant de charge orienté vers les $x$ croissants est donc $-I$. Le courant $I_s$ de Q5 suit la convention de (2). |
| Q4 | Modèle d’interface | Les électrodes uniformes fixent les valeurs de la fonction d’onde aux deux bords de la barrière. Le raccord demandé porte sur ces valeurs. Imposer en plus le raccord aux dérivées nulles de réservoirs strictement uniformes ferait perdre le modèle de supercourant utilisé dans la suite. |
| Q12 | Perte de symboles à l’extraction | Les barres de valeur absolue de l’équation (7) figurent dans le PDF, page 4. La maximisation sur la phase initiale confirme leur rôle. |
| Q22 | Portée du modèle inertiel | La tension nulle caractérise la branche d’équilibre piégée. Avec une capacité et un faible amortissement, les conditions initiales peuvent permettre un état de défilement sous le seuil. |
| Q36 | Portée de l’approximation | La condition moyennée fixe les niveaux, centres et largeurs des paliers. Le détail du raccord entre les marches dépend de la dynamique négligée dans l’approximation sinusoïdale. |
| Q44 | Proportionnalité à préciser | Pour un débit volumique mesuré dans le pot, on trouve $\dot n=D_v P_s(T)/(RT)$. À débit volumique constant, le coefficient de proportionnalité à la pression n’est constant que si la température au point de mesure est fixée. |
| Q52 à Q55 | Hypothèses thermodynamiques | Le calcul utilise l’activité du solvant en solution idéale diluée et néglige l’entropie molaire du solvant superfluide pur. Q55 considère l’égalisation osmotique avant la prise en compte de la charge hydrostatique, laquelle intervient dans la comparaison de Q57. |
| Q55 | Erreur numérique dans le PDF | Les données $x_{3,M}\simeq 0{,}06$, $T_M=10\,\mathrm{mK}$ et $T_B\simeq 700\,\mathrm{mK}$ donnent $x_{3,B}\simeq 9\times10^{-4}$. La valeur imprimée $0{,}009$ s’obtiendrait avec $T_M\simeq100\,\mathrm{mK}$. |
| Q64 | Donnée manquante | La loi quadratique de l’enthalpie est fournie sous $40\,\mathrm{mK}$. Les enthalpies de la phase concentrée à $0{,}7$ et $1{,}3\,\mathrm K$ sont nécessaires pour calculer la puissance nette. Les données donnent une puissance de vaporisation de l’ordre de $0{,}9\,\mathrm{mW}$. L’estimation de $0{,}5\,\mathrm{mW}$ pour la puissance nette est conditionnée à l’extrapolation explicitée dans les deux corrigés. |

## Limites des figures dans le texte extrait

- **Figures 1, 2 et 4.** La géométrie, les relations de phase et les branches du circuit sont décrites dans le texte et suffisent aux calculs. Les allures demandées en Q11, Q13, Q14, Q20, Q23 et Q27 sont tracées à partir des modèles, avec les zéros, seuils et asymptotes précisés dans les solutions.
- **Figure 3, Q17.** Le texte extrait contient la légende et les axes, tandis que les courbes sont lisibles dans le PDF, page 6. Pour les courants à phase nulle, le corrigé explique la méthode de lecture au flux réduit $-1/4$ modulo $1$. La lecture autour de la médiane de chaque courbe suppose un profil quasi sinusoïdal. Les décalages verticaux de présentation empêchent un chiffrage de $I_{s,2}(0)$ en valeur absolue. Le déplacement horizontal annoté est d’environ $0{,}7\pi$ en phase.
- **Figure 5, Q28 et Q29.** La légende textuelle fournit les positions des pics autour de $\pm 6\,\mu\mathrm V$ et $\pm 12\,\mu\mathrm V$. Le corrigé les retrouve avec les périodes de phase de $2\pi$ et $4\pi$.
- **Figure 6, Q36.** L’extraction livre les graduations et les noms. À $x=1$, la lecture du PDF, page 9, confirme l’ordre décroissant des quatre premières fonctions de Bessel et donc celui des largeurs de marche correspondantes.
- **Figure 7, Q38.** Les étiquettes de fréquence se superposent dans l’extraction. La figure du PDF, page 10, correspond à $1$, $2$ et $6{,}6\,\mathrm{GHz}$. La disparition des premiers paliers impairs alors que des paliers pairs voisins subsistent se distingue surtout à $2\,\mathrm{GHz}$.
- **Figures 8 et 9, Q48, Q49 et Q57 à Q63.** Le texte indique les éléments du circuit et le repère $x_3\simeq 0{,}06$. Les pages 11 et 13 du PDF permettent de suivre la circulation et de retrouver les frontières des domaines du diagramme binaire. À $x_3\simeq0{,}2$ et $T\simeq1\,\mathrm K$, le domaine est superfluide homogène. À $10\,\mathrm{mK}$, la ligne d’équilibre relie des compositions proches de $0{,}06$ et $1$.

## Contrôles effectués

Les 64 repères du sujet sont présents une fois et dans l’ordre dans chaque corrigé. Le guidé comporte 76 indications, avec au moins une avant chaque solution, et sa longueur dépasse le minimum demandé. Les applications numériques ont été vérifiées avec les constantes de l’énoncé. Les blocs mathématiques sont appariés, avec une relation par ligne, et les fichiers Markdown sont encodés en UTF-8.
