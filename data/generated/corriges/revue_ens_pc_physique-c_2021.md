# ENS PC — Physique C 2021 · Revue du corrigé

La revue couvre les 74 questions des deux versions et le brouillon de corrigé brut présent dans le lot. Les 22 pages du sujet ont été lues dans l'extraction texte, y compris les données, les documents et les références. Les tracés qui manquent dans cette extraction ont été consultés dans le PDF local de la même épreuve. Les valeurs tirées des figures sont des lectures approchées du PDF. Les deux schémas du corrigé, en Q47 et Q62, sont construits à partir des expressions analytiques.

## Corrections de fond

| Questions | Gravité dans le brouillon | Correction apportée |
|---|---|---|
| Q36 | Mineure | Le facteur $5/3$ est le facteur effectif fourni. Le corrigé le justifie par la longueur accrue des trajets obliques, sans l'identifier à une moyenne élémentaire de l'inverse du cosinus. |
| Q51–Q52 | Majeure | L'extrapolation du refroidissement observé sur une nuit part de la durée de cette nuit. Elle donne un temps d'ordre $10^6\ \mathrm s$, bien supérieur aux $10^3\ \mathrm s$ du transport convectif rapide. La baisse nocturne choisie est une estimation d'ordre de grandeur. |
| Q53, Q57–Q60 | Majeure | La tropopause est une interface à faible profondeur optique résiduelle. La condition radiative supérieure y est approchée. Au sol, la condition vient de la surface noire en contact thermique avec l'air. Q56 donne aussi la correction exacte pour une hauteur finie. |
| Q62 | Majeure | Les deux profils refroidissent avec l'altitude dans la troposphère et atteignent le même palier stratosphérique. Les niveaux d'émission et de tropopause se déplacent vers le haut dans le modèle à albédo et gradient fixés. |
| Q63–Q65, Q69 | Majeure | Le bilan spectral utilise les deux colonnes absorbantes et des lectures par ordres de grandeur. Dans la bande du dioxyde de carbone, la radiance seule ne fixe pas une altitude unique. L'émissivité de l'eau aux chemins intermédiaires laisse subsister une transmission infrarouge. |
| Q66–Q68 | Majeure | Le signe de (30) est correct dans l'énoncé. La dérivée par rapport au niveau source est négative devant le noyau du flux montant écrit sous cette forme. Le changement de variable de (32) conserve le signe du flux descendant. Dans le terme de surface de Q68, on distingue l'intégrale du corps noir sur le domaine infrarouge de l'intégrale totale de Stefan. |
| Q70–Q72 | Majeure | Le chauffage radiatif est la divergence opposée du flux net montant. Le bilan global de la zone convective avec la surface inclut le solaire absorbé et les deux flux infrarouges à la frontière. L'ajustement convectif conserve l'énergie après le pas radiatif, et le bilan au sommet devient un test de stationnarité. Q72 conserve les profils de composition prescrits. |
| Q73–Q74 | Mineure | L'hypothèse d'humidité relative constante dans le temps porte sur un profil qui peut varier spatialement. Les deux réchauffements cités sont les résultats du modèle de l'énoncé pour deux hypothèses sur la vapeur d'eau. |

## Coquilles et portée des approximations

- **Q14.** L'énoncé emploie « masse volumique » pour la grandeur $M_d$ exprimée en grammes par mole. L'hypothèse est celle d'une masse molaire moyenne sèche presque constante. Le profil de masse volumique reste décroissant.
- **Q22–Q24.** La saturation fixe la quantité de vapeur à pression et température données. L'estimation de la quantité totale d'eau suppose en plus une parcelle peu chargée en condensat, avec conservation de cette quantité pendant le déplacement. La phase solide est écartée conformément à l'énoncé.
- **Q38, Q43 et Q68.** La loi de Stefan intègre le spectre entier. Son emploi pour la seule bande infrarouge est l'approximation de la séparation des spectres. L'expression de Q68 conserve l'intégrale limitée au-dessus de $5\ \mu\mathrm m$ avant cette approximation.
- **Q53–Q60.** À la hauteur trouvée, la profondeur optique à la tropopause est d'ordre $0{,}03$, et la correction à l'intégrale de Q56 est proche de $4\,\%$. Le rapport $\Gamma H_t/T_t$ vaut environ $0{,}3$. Le développement du logarithme suffit pour l'ordre de grandeur de la hauteur.
- **Q70.** Sous (34), la définition imprimée du gradient a le signe opposé à la convention des questions précédentes. Le corrigé suit $\Gamma=-\partial T/\partial z$, nécessaire au terme convectif de (34). Cette équation applique le chauffage radiatif à l'enthalpie sensible et le déplacement convectif à la pente adiabatique saturée. Si la teneur en vapeur s'ajustait instantanément à la saturation pendant le chauffage, le bilan ferait aussi intervenir la contribution latente à la capacité thermique apparente.

## Figures et limites de l'extraction texte

| Questions | Limite de la source texte et traitement |
|---|---|
| Q6 et Q22 | La figure 3 est absente en tant que tracé. L'équation (8) fixe le sens de variation. La normalisation près de $0\,{}^\circ\mathrm C$ et les ordres de grandeur aux bornes viennent de l'ordonnée logarithmique du PDF. |
| Q11, Q13, Q16, Q20, Q31, Q42, Q63, Q64 et Q73 | L'extraction donne les axes ou la légende de la figure 4 sans ses courbes. Les lectures retenues ont été vérifiées sur le PDF. La valeur de $14{,}4\ \mathrm{kg\,m^{-2}}$ pour la colonne de vapeur figure dans la légende textuelle. |
| Q12 | La légende de la figure 6 est disponible dans le texte. Le modèle prévoit à lui seul une baisse d'ordre $60\,\%$ entre $15$ et $30\ \mathrm{km}$. La baisse observée d'environ $3\,\%$ provient du trait noir du PDF local. |
| Q29–Q31 | La figure 7 conserve sa légende seule dans le texte. Le sens de variation s'obtient par (14). Les isovaleurs du PDF permettent de comparer le gradient saturé au gradient standard près du sol. |
| Q33 et Q40 | Les axes de la figure 8 apparaissent dans le texte. Le pic a été lu dans le PDF. La condition de flux solaire infrarouge incident négligeable relève de la séparation spectrale du modèle. |
| Q63–Q65 | Le texte ne contient pas les tracés des figures 10 et 11. La colonne et la formule de profondeur optique sont déduites du texte. Les coefficients et températures de brillance sont lus dans le PDF. La résolution des raies et la comparaison de documents distincts limitent la précision de l'opacité et de l'altitude d'émission. |
| Q69 et Q73 | Le texte ne permet pas de lire les courbes des figures 12 et 5. La croissance de l'émissivité découle directement de (33) et l'effet d'une variation de température sur la teneur en vapeur découle de la définition de l'humidité relative. Les ordres de grandeur graphiques cités ont été relevés sur le PDF. |

## Contrôles

Le brut et le guidé couvrent Q1 à Q74 dans le même ordre. Le guidé contient une ou deux indications avant chaque solution et des rappels de cours. Il compte environ 1,8 fois autant de mots que le brut. Les contrôles locaux ont vérifié les en-têtes, la numérotation, l'absence de caractères de contrôle et le rendu des formules par KaTeX. Les valeurs de référence du gradient saturé, des températures radiatives et de la hauteur de la tropopause ont été recalculées.
