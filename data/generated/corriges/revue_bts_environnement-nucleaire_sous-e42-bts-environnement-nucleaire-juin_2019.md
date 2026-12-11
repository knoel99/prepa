# Revue du corrigé — BTS Environnement nucléaire, U42, session 2019

## Périmètre de la relecture

Les deux versions ont été rédigées à partir des 30 pages de l’épreuve, lues dans sujet.txt. Les cotations, schémas et courbes que l’extraction omet ont été vérifiés dans le sujet.pdf du même dossier. La relecture confronte les réponses au dossier technique DT1 à DT12 et aux documents-réponses DR1 à DR5. Elle couvre les 13 questions de la partie A, les 7 de la partie B1 et les 10 de la partie B2.

## Points qui influencent les réponses

| Question | Constat | Traitement |
|---|---|---|
| A2.2 à A2.4 (Q5 à Q7) | La figure 1 cite la surcharge de 1 345 daN en présentant une traverse, tandis que le DT6 montre deux files de galets portées par deux traverses. | Les versions prennent 1 345 daN pour la surcharge totale et précisent l’hypothèse de répartition symétrique. Sous 6 725 N par traverse, le coefficient vaut 5,47. Si les 1 345 daN désignaient l’effort sur une seule traverse, sa contrainte serait voisine de 85,9 MPa et son coefficient, proche de 2,73, serait insuffisant. |
| A4.3 à A4.5 et B2.1.1 (Q11 à Q13 et Q21) | A4.4 impose 6,280 s alors que le calcul de la question précédente donne environ 6,282 s. Le profil de la partie B fixe la décélération à 10,229 s et le DR4 fournit ses propres durées de rampes et de paliers. | A4.4 et A4.5 utilisent 6,280 s et la période de 10,230 s de la partie A pour le freinage. La partie B reprend les cotes de son profil et les temporisations du DR4. Le palier à 56,120 s du DR4 appartient à cette seconde description. |
| B1.1.2 (Q15) | L’énoncé demande un court-circuit « entre phases » et fournit une somme d’impédances. La valeur de 16 mΩ coïncide avec l’impédance de phase obtenue à partir des 4 % de tension de court-circuit du DT9. | La solution explicite les conventions. Le modèle où la somme représente la boucle donne 9,93 kA. Avec deux impédances de phase en série, le défaut biphasé donne 4,96 kA. À titre de vérification, le calcul triphasé équilibré donne 5,73 kA. Ces courants sont inférieurs à 25 kA pour le défaut en aval examiné. |
| B2.1.1 (Q21) | Le DR2 imprime $g n$ au numérateur de la formule de fréquence statorique. Cette formule est incompatible avec les 50 Hz du moteur à 1 440 tr/min. | Les relations de synchronisme et de glissement donnent $p n/(1-g)$. Le tableau emploie les paliers nominaux cohérents déjà renseignés sur le DR2. Les écarts en repartant de 0,116 m/s et 0,233 m/s proviennent des arrondis et des valeurs tronquées. |
| B2.3.2.1 (Q25) | Le tracé amorcé sur le DR5 relance le comptage à l’entrée de X3, en maintenant %TM0.IN à 1. Le DT12 commande l’entrée du TON par des contacts d’étape en parallèle. Avec cette entrée maintenue, le TON conserve son comptage. | Le tableau prolonge la convention déjà tracée sur le DR5 et précise l’évolution obtenue avec la logique de DT12 seule. Dans cette seconde lecture, X3 s’achève vers 0,80 s après le premier cycle et dès 2,30 s environ au second. |
| B2.3.2.2 (Q26) | Le DR4 indique une action de freinage après l’arrêt. Le DT12 remet la commande du frein à zéro à l’entrée de X3 ou X29, et le chronogramme manuel montre que la rampe de ralentissement se poursuit. | La réponse distingue l’ordre de serrage de la vitesse effective et explique les conséquences du serrage prématuré. |
| B2.5.2 (Q30) | Le renvoi à « B1.3.1 » de la page 11 vise le Grafcet du DR4. | Les constantes et les actions des étapes 24, 26 et 28 sont reportées sur le DR4, commun à B2.3.1 et B2.5.2. |

## Figures et limites des données

| Source | Lecture et portée |
|---|---|
| Figures des pages 3 et 4, DT5, DT6 et DR1 | Le PDF permet de lire la portée de 2 190 mm, la hauteur de 200 mm, les éléments de structure et les sept cases vides. Le repère imprimé S22232 est conservé et rattaché à la fonction FT2232. Le partage de charge est celui du modèle symétrique décrit ci-dessus. |
| DT7, page 18 | La vue locale identifie les deux pattes arrière, l’entretoise et la fixation par l’écrou du galet. Le croquis en perspective est une proposition de découpe fonctionnelle. Les dimensions de l’encoche, le jeu et la tenue mécanique du détail ne peuvent pas être déterminés à partir de cette vue. |
| Profils des pages 5 et 7 et DR4 | Les cotes du PDF donnent le décalage des rampes de montée et la durée de la descente. Les figures représentent la consigne et fournissent des cotes temporelles explicites. |
| DT9, DT10 et DT11 | Le schéma confirme les mises à la terre au secondaire. Le tableau du DT11 donne la référence 55814 et 50 kA de pouvoir de coupure. La fusion à la surintensité de 350 A est estimée entre 1,5 et 2 s sur la courbe moyenne du calibre 63 A, sous l’hypothèse de courant constant pendant la pointe. La résolution du tracé et la tolérance en courant indiquée sur le DT11 bornent la précision de cette lecture. |
| DR2, DR3, DR4, DR5 et DT12 | Les données de plaque, les numéros de bornes et les repères des étapes sont lisibles dans le PDF. Les temps du DR5 sont pris par rapport à l’axe de gauche, à 100 ms par graduation. Le basculement du sélecteur vers 2,85 s est une interpolation graphique. |
| Oscillogramme de la page 10 et DT8 | L’activation électrique du frein se lit à environ un demi-carreau du niveau tachymétrique d’arrêt, soit un ordre de grandeur de 400 tr/min. La figure permet d’aligner le front de commande et la vitesse. La vitesse au contact mécanique du frein demeure indéterminée. Le seuil Ftd à retenir pour définir la quasi-immobilité dépend de la tolérance de vitesse, absente du sujet. |

## Vérifications effectuées

Les calculs de flexion, d’aires du profil, de courants et de conversion analogique ont été refaits à partir des valeurs de l’énoncé. La somme des distances donne 15 m avec la durée de palier calculée en A4.5. Les codes 125 et 250, multipliés par le quantum, restituent les consignes de 5 V et 10 V pour le Grafcet. Les réponses aux DR1 à DR5 sont données sous forme de tableaux, de repères de connexion, d’actions d’étape et d’intervalles de temps reportables sur les documents d’origine.
