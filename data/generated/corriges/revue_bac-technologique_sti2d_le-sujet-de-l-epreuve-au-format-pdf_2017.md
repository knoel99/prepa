# Bac technologique STI2D — Le sujet de l'épreuve au format Pdf 2017 · Revue du corrigé

## Périmètre

Épreuve d’enseignements technologiques transversaux du 11 septembre 2017, code 17ET2DMLR3. Les deux corrigés traitent, dans l’ordre du sujet, les six questions du simulateur et les dix-sept questions sur le bassin A3 et son environnement. La relecture porte sur la numérotation, les sous-questions, les calculs, les choix de matériel et le remplissage des DR1 à DR4.

La rédaction s’appuie sur sujet.txt lu en entier, documents techniques et réponses compris. Les figures dont l’extraction texte perd les détails ont été consultées dans le fichier sujet.pdf du même dossier. Les exemples de corrigés ont servi de référence de forme. Les pages indiquées ci-dessous suivent la pagination imprimée du sujet.

## Figures et lectures

| Questions | Limite de l’extraction texte | Contrôle effectué |
|---|---|---|
| Q1.1–Q1.2 | Le DR1 perd les symboles de liaison et l’orientation de son repère. Le DT1 décrit les mouvements mais son dessin disparaît. | Le DR1 (p. 22) permet d’identifier les trois pivots et le guidage en V. L’axe du vérin est parallèle à l’axe Y du DR1. Le DT1 (p. 9) et la position de C permettent d’identifier le tangage. |
| Q1.3 | Le texte conserve l’échelle et les lettres du DR2, mais perd leurs positions relatives. | La construction sur le DR2 (p. 23) conduit à des côtés d’environ 54 mm et 56 mm, soit environ 27 kN pour le vérin et 28 kN pour le bâti. Ces valeurs sont graphiques. |
| Q1.4–Q1.5 | Les graduations de la courbe du DT2 et les lignes du catalogue DT3 sont absentes du texte. | Le DT2 (p. 10) donne environ 27 612 N à 3 s et 27 642 N à 6 s en position haute. Le DT3 (p. 11) donne la référence DE70120100 avec un alésage de 120 mm et une course de 1 000 mm. |
| Q2.4–Q2.5 | Le texte du DT8 conserve des libellés mais perd les tracés hydrauliques et le rattachement visuel des repères. Les traits du DR3 disparaissent. | Le DT8 (p. 16) et le DR3 (p. 24) donnent la correspondance des cinq repères, des trois types de tracé et des cinq apports extérieurs. |
| Q2.9 | Les courbes de pompe et le tableau des références du DT9 sont absents du texte. | Le graphique triphasé et le tableau du DT9 (p. 17) désignent l’AV 250 en 400 V, réf. 58 50 210. La lecture de hauteur à 30 m³ par heure est approximative. Le point de fonctionnement réel demanderait la courbe du réseau hydraulique. |
| Q2.11–Q2.12 | La grille de valeurs du DT11 et les boucles du DR4 disparaissent à l’extraction. | La grille de surface du DT11 (p. 19) donne 162 et 5 760 comme extrêmes. Sa légende indique « lm », unité reprise comme indication documentaire. L’éclairement se mesure physiquement en lux. Les données du sujet permettent de conclure à une atténuation en profondeur et donnent peu d’éléments pour la chiffrer au fond du bassin. Les quatre tests et les retours d’attente ont été contrôlés sur le DR4 (p. 25). |
| Q2.14–Q2.17 | Le DT13 textuel conserve les adresses et les totaux des groupes mais perd les branchements et certains rattachements. | Le schéma du DT13 (p. 21) permet de distinguer les interfaces du routeur, l’imprimante, les groupes de postes et le bus Modbus raccordé au TSX Micro. |

## Conventions et vérifications de fond

- **Q1.1.** La liaison locale en V est lue comme un pivot glissant du vérin cylindrique. La translation et la rotation axiales figurent dans le tableau de la liaison isolée. Dans un modèle réduit au plan du dessin, le déplacement utile en V se ramène à celui d’une glissière de direction Y.
- **Q1.3–Q1.5.** Les sens des trois forces ferment le triangle. L’équilibre des moments avec les positions du DR2 confirme les ordres de grandeur lus graphiquement. L’écart de l’ordre de 0,6 kN avec le DT2 est compatible avec la méthode de construction. L’alésage minimal calculé vaut 108,3 mm à 30 bar. L’alésage de 100 mm est insuffisant et la ligne d’alésage 120 mm répond aussi à la course prescrite.
- **Q2.2–Q2.3.** Le besoin hebdomadaire est de l’ordre de 115 m³. Les trois chargements de 38,33 m³ donnent 114,99 m³. Compte tenu du volume total approximatif du DT4, trois rotations donnent 3 800,16 kg de CO₂ par an. Sous l’hypothèse de deux volumes exacts, quatre rotations donnent 5 066,88 kg de CO₂ par an. Le résultat des 100 000 trajets automobiles est de 240 000 kg de CO₂ par an et la conclusion reste la même dans les deux hypothèses.
- **Q2.4–Q2.8.** Les fonctions des matériels sont celles du LSS1 décrit dans les DT5, DT7 et DT8. Le temps de filtration emploie le volume net du bassin et le débit de la boucle. Le quotient de 1 260 par 13 donne environ 96,92 minutes.
- **Q2.10–Q2.13.** Le DT11 donne des puissances et des flux par lampe. Le cycle conserve les HQI 50 allumés pendant la période où les HQI 150 le sont aussi. La synthèse du bassin s’appuie sur l’observation, le traitement de l’eau, le brassage et la photopériode.
- **Q2.16–Q2.17.** Les quatre groupes totalisent 29 appareils. L’imprimante est comptée à part des deux groupes libellés « 10 PC ». L’interface LAN du routeur occupe une adresse supplémentaire, d’où 31 adresses utilisées sur 254. Le DT13 attribue le total de trois appareils de supervision locale aux deux postes et au TSX Micro. Le switch, sans adresse indiquée, et les modules Modbus en aval du TSX ne consomment pas d’adresse dans ce décompte. Il reste 223 adresses avant l’ajout des points d’accès, puis 222 si un point d’accès reçoit une adresse de gestion sur le même LAN. Le nombre de points d’accès à déployer et leur capacité radio restent à déterminer pour connaître la capacité réelle.
