# Revue du corrigé — Mines-Ponts MP-PC-PSI, Informatique commune 2019

**Périmètre.** Les 26 questions sont traitées dans les deux versions, à partir du texte transmis. Aucun rapport de jury n'est fourni ; aucune convention de notation ni aucune appréciation n'est attribuée au jury.

**Figures.** Les tracés des figures 1 à 4 ne sont pas lisibles dans l'extraction. Aucune question n'exige une ordonnée ou une graduation qui ne serait disponible que sur ces tracés. Pour Q21, le zéro de li explique le pic relatif ; pour Q22–Q23, les bornes d'intégration permettent de reconstruire les points d'évaluation de part et d'autre du pôle. L'ordre de grandeur du biais est déduit du calcul, non lu sur une figure.

**Points de lecture et limites :**

- **Q4–Q7.** Le cas `b == 1` et les arguments entre 0 et 1 sont couverts ; la formule logarithmique est donnée en arithmétique exacte. Le pas de Q5 se lit $10^{-5}$ d'après les sorties affichées. L'estimation de mémoire suit le modèle à 32 bits imposé, avec distinction Go/Gio ; ce n'est pas une mesure de la taille d'une liste Python réelle.
- **Q11–Q12.** Q11 somme pour les indices 1 à $N-1$ ; le squelette de Q12 teste en plus la graine à l'indice 0. Les deux conventions sont distinguées. La graine est interprétée en dix-millionièmes de seconde selon la résolution annoncée. En Python 3, les entiers de précision arbitraire sont de type `int`, et non `long` comme le suggère le préambule.
- **Q13–Q14.** Les quatre bases de Fermat ne constituent pas un certificat ni une borne probabiliste universelle. Le contrôle empirique tient compte de la borne stricte de Q13. Pour $2\le N<12$, des tirages avec rejet permettent de respecter son contrat ; pour $N=1$, aucun résultat admissible n'existe.
- **Q16.** Le seuil est lu strictement, $n>5393$, conformément au texte transmis. La variante incluant 5393 ne change que la garde.
- **Q20.** La valeur spéciale extraite sous la forme « 1 » est ambiguë : le glyphe d'infini est également transcrit `1` ailleurs dans le texte. Les deux corrigés explicitent la convention de la limite $-\infty$ et la ligne à utiliser si le `1` littéral est exigé.
- **Q24.** La restriction de stabilité à 40 porte sur l'argument d'Ei, soit $\ln x$ lors du calcul de li. Le refus de $0<x<1$ concerne la série fournie avec un logarithme réel de cet argument, non l'existence de li.

**Compteurs du corrigé après prise en compte de ces limites :**

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
