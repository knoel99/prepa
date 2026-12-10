# X-ENS PSI — Physique PSI 2017 · Revue du corrigé

## Périmètre de la relecture

Le corrigé a été rédigé directement à partir des 61 questions et des données du sujet. Le fichier sujet.txt a été lu en entier, de la page de garde à la question 61. Le PDF local de la même épreuve a servi à vérifier les figures, les fractions et les notations ambiguës de l’extraction. Aucun rapport du jury ni copie source n’était fourni avec le sujet.

## Figures et précision des lectures

| Figure et page imprimée | Questions | Éléments vérifiés et limite |
| --- | --- | --- |
| Figures 1 et 2, p. 2 | Q1–Q2 | Les images situent l’appareil, la limite de sécurité et le principe de la RMN. La position d’une isoligne de 5 gauss reste indéterminée sans le champ extérieur d’une bobine finie et la configuration de son blindage. |
| Figure 3, p. 9 | Q30–Q32, Q40–Q42 | Le schéma, absent du texte, confirme la sortie sur la résistance $R$ et les sens du courant et des tensions. |
| Figure 4, p. 10 | Q34 | Le PDF montre un maximum vers $500\ \mathrm{MHz}$ et vers $-6\ \mathrm{dB}$. La phase, les pentes asymptotiques et la baisse de $3\ \mathrm{dB}$ aux coupures s’obtiennent analytiquement. Le gain absolu lu est propre à la simulation représentée. |
| Figures 5 et 6, p. 13–14 | Q49–Q55 | La formule de l’éthanol suffit pour déterminer les familles. La figure 5 permet de mesurer un écart d’environ $0{,}12\ \mathrm{ppm}$ entre deux raies voisines du triplet ou du quadruplet. La largeur des traits limite la précision. La conversion à $1\ \mathrm T$ donne un couplage voisin de $5\ \mathrm{Hz}$. |
| Figure 7, p. 16 | Q56 | Le texte seul ne donne ni les multiplicités ni les intégrales. Le PDF indique un singulet, un quadruplet et un triplet avec des hauteurs de marche voisines de $1:2:3$. Ces éléments conduisent à l’acide propanoïque. Les abscisses sont des lectures approchées. |

## Points de vigilance et choix de résolution

- **Q4–Q6, surface d’échange non précisée.** La résistance est calculée avec des spires jointives et un diamètre moyen. Pour chiffrer la température, la solution prend la surface cylindrique extérieure comme surface d’échange. Un calcul au diamètre moyen ou avec d’autres faces exposées modifie le coefficient. Dans tous les cas, l’élévation formelle dépasse largement la température de fusion du cuivre, ce qui invalide l’état solide permanent supposé.
- **Q8–Q10, charges thermiques.** L’évaporation donne environ $10{,}6\ \mathrm W$ à $77\ \mathrm K$ et $54\ \mathrm{mW}$ à $4\ \mathrm K$. Il s’agit des apports thermiques aux bains. La consommation cryogénique et une éventuelle dissipation électrique interne de la bobine sont des grandeurs distinctes.
- **Q27, précision de l’ARQS.** La longueur d’onde vaut environ $0{,}60\ \mathrm m$. La borne du décimètre admet un retard de phase allant jusqu’à environ un radian. Les solutions chiffrent cette limite et conditionnent l’approximation précise à une taille effective plus petite.
- **Q33b et Q38, notation.** Le critère de coupure porte sur le module de la fonction de transfert. En Q38, la mise en page du texte peut faire perdre l’orientation des fractions. Le PDF confirme que la différence à développer est $\omega/\omega_0-\omega_0/\omega$.
- **Q42–Q45, instant initial.** La loi des mailles donne la dérivée à droite du courant après le saut de la force électromotrice. L’expression approchée fournie pour Q43 sert à estimer le temps d’établissement. En Q45c, la valeur efficace initiale prescrite est celle de la porteuse extrapolée après ce transitoire. La tension de sortie exacte de Q42 vaut zéro à l’instant de la commutation.
- **Q45a, termes croisés.** Le PDF imprime une double somme nulle sans espérance ni restriction aux indices distincts. L’indépendance et le centrage annulent l’espérance des produits de deux bruits distincts. Chaque terme diagonal contribue à la variance totale.
- **Q45d, sens de la variation.** « Réduire le rapport signal sur bruit » est incompatible avec le modèle des enregistrements répétés. Le corrigé répond au sens littéral et chiffre aussi la réduction d’un facteur cinq du bruit relatif. Les 25 acquisitions correspondent à une estimation d’environ $25\ \mathrm s$ avec des enregistrements de l’ordre de $T_2$, avant les délais de récupération et de préparation.
- **Q47, convention pour le déplacement chimique.** La formule est exploitée pour des champs effectifs calculés au même champ appliqué, de façon cohérente avec la définition fréquentielle qui suit. Le préambule décrit aussi le balayage de champ appliqué à fréquence fixée, où le champ effectif de résonance est commun. Le guide explicite la conversion entre les deux présentations.
- **Q57, concentration.** Le seuil en tension fournit un effectif minimal de spins équivalents. Le nombre de spins contribuant à la raie par molécule n’étant pas fixé, la concentration est donnée en fonction de cet effectif. L’exemple numérique emploie un proton contributeur par molécule.
- **Q60, rapport gyromagnétique.** La valeur calculée suit la formule de l’énoncé, qui correspond à la valeur orbitale. Pour le spin d’un électron libre, le facteur spectroscopique est voisin de 2. La fréquence physique correspondante est environ double et reste dans le domaine des micro-ondes.

## Contrôles éditoriaux

Les deux versions couvrent Q1 à Q61 dans l’ordre et reprennent les quatre parties. Les applications numériques ont été contrôlées avec leurs unités. Les lectures de figures sont indiquées comme des estimations. Le guide ajoute au moins une indication avant chaque solution, des rappels de cours et des remarques de méthode.
