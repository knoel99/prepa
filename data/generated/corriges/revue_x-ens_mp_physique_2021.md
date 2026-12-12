# X-ENS MP — Physique 2021 · Revue du corrigé

## Périmètre de la relecture

Le corrigé a été rédigé directement à partir de `data/sources/annales/x-ens_mp_physique_2021/sujet.txt`, lu en entier, annexe comprise. Le fichier `sujet.pdf` du même dossier a servi à contrôler les figures, l’exposant de la relation (1) et les indices des températures. Les deux exemples publiés ont servi de modèles de présentation. Aucune copie antérieure à corriger ni aucun rapport de jury n’ont été utilisés.

Les deux versions traitent les 43 questions dans l’ordre des trois parties. Les remarques ci-dessous distinguent l’erreur de notation de l’énoncé, les limites de l’extraction et les hypothèses des solutions.

## Anomalie de l’énoncé

**Q32 et Q33 — Inversion des indices, incidence majeure sur le résultat.** Le paragraphe précédant la Q32 attribue l’indice froid au sol à 290 K et l’indice chaud au sommet à 220 K. Le PDF confirme cette inversion. L’application littérale donnerait un rapport des températures supérieur à un et un rendement moteur négatif. Les deux corrigés conservent les températures physiques et la convention des Q22 à Q31. Le sol est la source chaude à 290 K et le sommet la source froide à 220 K.

## Figures et limites de lecture

- **Q9 — Figure 1, page imprimée 3.** Les graduations sont illisibles et la courbe a disparu du texte extrait. Le PDF permet de lire environ 296 K au sol, 254 K à 2 km, 241 K à 3 km et 231 K à 4 km. La pente atteint le seuil sec entre 3 et 4 km. Entre 10 et 15 km, la variation lue est de l’ordre du kelvin seulement. La valeur de −0,2 K par kilomètre est indicative. La conclusion de stabilité des couches supérieures est robuste.
- **Q10 et Q15 — Figure 2, page imprimée 4.** Le texte conserve les axes mais perd les segments. Le tracé montre une baisse d’environ 72 K sur 11 km, puis un palier jusqu’à 20 km. Les 11 km de la tropopause standard se distinguent des 10 km imposés pour le modèle humide et de l’altitude de neutralité du profil purement radiatif.
- **Q16, Q23 à Q26 et Q41 — Figures 3 à 5, pages imprimées 5, 8 et 10.** Les flèches et les contours manquent en tout ou partie dans le texte. Le PDF confirme la convergence au sol vers l’équateur, la position des résistances à l’extérieur du fluide et le demi-angle mesuré depuis l’axe du cône. Aucun sens de circulation ni angle numérique n’a été déduit de la seule position des légendes.

## Vérifications scientifiques

- **Q1 à Q5.** Les bilans du sol et de la couche se compensent pour les échanges internes. Le flux sortant vaut le flux solaire absorbé. La masse molaire obtenue avec les deux gaz majoritaires est convertie en kilogrammes par mole avant le calcul du gradient. On prend l’accélération usuelle de la pesanteur arrondie à 10 mètres par seconde carrée, sa valeur numérique n’étant pas fournie en annexe.
- **Q6 à Q15.** Le critère de stabilité compare les deux températures à pression finale commune. En Q13, la phase gazeuse reçoit l’énergie de condensation au sein de la parcelle adiabatique. La relation (2) suppose que l’écart de densité avec le milieu ambiant est négligeable dans le terme hydrostatique. Si cet écart était conservé, le terme de pesanteur serait multiplié par le rapport entre température de la parcelle et température extérieure. Le gradient humide moyen est d’environ −4 K par kilomètre, contre −10 K par kilomètre à sec.
- **Q17 à Q21.** L’égalité des enthalpies libres molaires est différentiée sur la courbe de coexistence. Le signe de la pente de saturation sert de contrôle. Les données permettent d’établir la dépendance thermique du rapport des pressions de saturation. Elles ne précisent pas quel isotope est le moins volatil. La moindre volatilité de l’eau enrichie en oxygène 18 est indiquée comme donnée physique empirique. La reconstitution des températures exige une chronologie et un étalonnage locaux.
- **Q22 à Q31.** La durée du cycle inclut les deux isothermes. Le bilan d’entropie du fluide seul emploie les températures de contact. Le bilan élargi de la Q31 inclut les deux résistances et les thermostats. La puissance est nulle aux deux bornes du domaine moteur et positive au point stationnaire intérieur. Le taux d’entropie créée est positif et homogène à une puissance divisée par une température.
- **Q32 et Q33.** Le flux incident est moyenné sur le temps et sur toute la sphère. La puissance des vents vaut environ 10¹⁶ W à un chiffre significatif. Le calcul de la vitesse réutilise l’expression littérale de cette puissance. La surface terrestre et l’épaisseur de la troposphère s’éliminent, ce qui conduit à 8 mètres par seconde.
- **Q34 à Q40.** Le transfert de matière conserve la quantité totale d’eau. Les courbes de la Q37 sont tracées à potentiels chimiques fixes, approximation valable tant que la goutte prélève peu de vapeur. Leur prolongement à grand rayon décrit ce modèle. Le seuil de croissance est au maximum de l’enthalpie libre. La barrière correspond à un germe entier, d’où la constante de Boltzmann dans le facteur d’activation.
- **Q41 à Q43.** Seul le disque liquide-gaz contribue à l’énergie de surface. À angle fixé, la hauteur du domaine conique varie avec son rayon. Le rapport de la barrière conique à la barrière sphérique est $\tan^2\theta/4$. Une cavité favorise donc la nucléation dans ce modèle si $\tan\theta<2$ et si elle peut contenir le germe critique.

## Vérifications de forme

Les deux versions portent les en-têtes demandés et comportent chacune une présentation, 43 solutions et un bilan. Le guide contient 66 indications, à raison d’une ou deux avant chaque solution, et représente environ 2,05 fois la longueur du brut. Les résultats numériques sont arrondis en fin de calcul suivant la consigne de l’épreuve.

Les contrôles locaux ont porté sur les délimiteurs, les relations en bloc, les caractères de contrôle et le rendu KaTeX. Le moteur de rendu du dépôt a reconnu les 43 solutions et les 66 indications du guide sans erreur de formule. Les relevés graphiques sont présentés en paragraphes et le tracé demandé en Q37 est inclus dans chaque corrigé sous forme de schéma en texte.
