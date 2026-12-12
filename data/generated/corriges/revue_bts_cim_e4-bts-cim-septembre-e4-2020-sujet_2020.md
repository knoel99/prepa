# BTS CIM — e4 bts cim septembre — e4 2020 sujet 2020 · Revue

## Périmètre

Relecture interne du corrigé brut et du corrigé guidé de l’épreuve 20-CDE4CP-ME1. Le texte du sujet a été lu de la page de garde au DR7. Les deux versions suivent les huit activités et couvrent les Q1 à Q34, y compris les trois sous-questions de Q24. Les schémas et relevés ont été contrôlés sur le PDF du même sujet, présent dans le dépôt.

## Limites de l’extraction texte et vérifications sur le PDF

| Questions | Limite de l’extraction | Éléments vérifiés et exploités |
|---|---|---|
| Q2–Q3 | Le DR2 restitue les choix d’entrée et de sortie ainsi que la résistance, avec le schéma de raccordement absent du texte. | Repère PA0, alimentation 3V3 et masse. Le câblage est donné par la liste des connexions et les deux états dans le corrigé. |
| Q4–Q7 | Les légendes de TD3 subsistent. La disposition des cotes sur les figures est perdue. | Les figures 1 et 2 distinguent le recouvrement de l’avance utile, avec un diamètre de galet de 14 mm et une largeur de l’élément chauffant de 0,180 mm dans le sens du défilement. |
| Q11 | Le texte du DR2 conserve les noms des courbes et les unités des axes. Les points et graduations sont graphiques. | Le point se place à 835 pas/s et à 40 sur l’échelle de couple. La limite *pull-in* d’environ 12 mN·m est une lecture graphique, suffisante pour situer ce point dans la zone de démarrage et d’arrêt. |
| Q12–Q15 | La table des broches de DT16 et le schéma du DR3 sont des images. | Le PDF fournit le brochage complet, les correspondances de fils avec DT10, les alimentations séparées et les deux résistances de mesure de 0,68 Ω du DR3. |
| Q17–Q19 | Le tableau de commutation du DT10, l’algorigramme du DR4 et le schéma de D1 du TD5 sont graphiques. | Le sens horaire, l’ordre des broches du port B, les trois cases à compléter et la commande du transistor NPN ont été lus sur les figures. |
| Q23 | Le texte du DT11 au DT13 décrit les trois mécanismes, avec les couples et détails de guidage dans les images. | Les tables de simulation indiquent 0,372451 N·m et 0,080592 N·m pour les solutions 1 et 2. Le maximum tabulé pour la solution 3 est de 0,041194 N·m. Les notes de complexité du DR5 constituent une appréciation argumentée à partir des liaisons et des formes représentées. |
| Q24–Q29 | Les positions de B, C et D, les directions de forces, les axes du réducteur et les dentures figurent dans les dessins du TD6, du TD7 et du DR6. | Le PDF permet de rétablir les deux bras de levier de 57 et 39 mm, le sens de chaque moment et les trois étages de réduction. Le modèle statique traite les contacts sans frottement. Le bilan de rendement prend l’arbre moteur comme entrée et la roue 3 comme sortie, avec les trois pivots des mobiles du réducteur. |
| Q30 | Le tableau du moteur figure dans le texte, mais les tracés à 6 V de DT14 et la disposition complète du tableau de DR6 se lisent sur le PDF. | La lecture à 0,50 mN·m reste approximative et est recoupée avec le point tabulé à 0,49 mN·m. La validation du RF-300EA-8Z485 repose sur les seuils de vitesse et de courant au point demandé. |
| Q31 | Le texte du DT15 et du DR7 omet le plan du microrupteur et les vues de montage. | Le microrupteur à levier et ses deux perçages sont visibles. Le corrigé propose une came frontale et un support fixe, avec le report sur les deux vues. La hauteur du bossage et les jeux d’implantation sont à dimensionner en fonction de la course du levier et de l’encombrement réel. |
| Q32–Q34 | Les valeurs des paliers et leur durée sont absentes du texte du DT17. | Les données sont lues sur le modèle graphique de l’étiquette type de 50 mm. Les deux coupes sont comptées et le repos occupe dix secondes au total par cycle. |

## Écarts et conventions traités

- **Q5 à Q9.** Le recouvrement de 0,036 mm correspond à l’angle de la Q5. L’avance utile de 0,144 mm correspond à celui de la Q7. Le renvoi à Q7 pour la valeur de $i_2$ pointe en fait vers le calcul du rapport en Q6. La valeur imposée de $1/51$ est utilisée à partir de Q9.
- **Q9 et Q18.** La cadence calculée de 835 pas/s correspond à une période de 1,20 ms environ. Le DR4 fixe la temporisation de la simulation à 1,15 ms, soit environ 870 pas/s. Chaque résultat suit la donnée de son activité.
- **Q21 et Q22.** Le choix E12 de 68 Ω minimise l’écart à la résistance calculée de 73,3 Ω. Le courant de 15 mA est le point visé par l’énoncé. Le calcul thermique utilise 68 Ω et le coefficient de sécurité porte sur la puissance.
- **Q23 à Q28.** Le TD7 appelle « couple moteur » la grandeur de la simulation du DT13. Le titre et le montage du DT13 la situent sur la roue excentrique 3. Le maximum de la simulation sert à Q23, le calcul statique en deux positions sert à Q24–Q25 et la donnée imposée de 37 mN·m sert au dimensionnement en Q28.
- **Q27.** Avec des axes orientés de la même façon, le rapport algébrique est négatif à cause des trois engrènements extérieurs. Les bilans de vitesse et de puissance emploient son module.
- **Q30.** La case « rotor bloqué » du tableau DT14 indique 3,62 mN·m et le tracé de la vitesse s’annule vers 2,46 mN·m. Le point proche du rendement maximal et le tracé autour du couple demandé suffisent à déterminer les valeurs utiles. Le DR6 donne des puissances de 330 et 350 mW pour les deux autres moteurs. L’application de $P=C_m\omega_m$ à leurs vitesses et au couple imposé donne environ 303 et 309 mW. Les valeurs du DR6 sont reportées dans le tableau et les deux évaluations de puissance franchissent le seuil déduit du temps de coupe. Les courants de 110 et 130 mA écartent ces deux moteurs.
- **Q33 et Q34.** La charge consommée par étiquette reprend le cycle de 16,7 s de la Q32, soit 3 040 mA·s par étiquette. Le nombre entier est obtenu par défaut avec la valeur de charge avant arrondi et la capacité nominale d’une série de six piles.

## Contrôle des livrables

Les deux corrigés comportent la présentation, le bilan et une solution par question officielle. Le guide ajoute une ou deux indications avant chaque solution, des rappels et des méthodes. Les réponses à reporter sont données sous forme de tableaux, d’instructions de tracé et d’un schéma de principe en texte pour le montage du microrupteur.
