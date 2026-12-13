# Bac technologique STI2D — sti2d polynesie juin 2017 2017 · Revue du corrigé

## Périmètre

Épreuve 17ET2D, enseignements technologiques transversaux, session 2017. Les deux corrigés ont été rédigés à partir du sujet. La revue porte sur la concordance des réponses avec l’énoncé et sur les limites des données disponibles. Aucune copie antérieure ni aucun rapport de jury n’a servi à la rédaction.

Le fichier `sujet.txt` a été lu intégralement, y compris les documents techniques DT1 à DT9 et les documents réponse DR1 et DR2. Les figures ont été contrôlées dans les 21 pages du `sujet.pdf` du même dossier. Les deux versions couvrent les 22 questions de la première partie et les 6 de la seconde, dans l’ordre d’origine.

## Écarts relevés dans le sujet

| Question | Incidence | Constat et traitement |
|---|---|---|
| Q1.2 et Q1.3 | Majeure pour la validation | Le texte donne 2,3 kWh par jour pour toute la flotte. Le DT2, page 11, impose moins de 2 500 Wh **par an**. Les 839 500 Wh annuels dépassent ce seuil. Un seuil journalier donnerait le résultat inverse. Les corrigés gardent la période imprimée et présentent l’autre lecture comme une hypothèse. |
| Q1.7 et Q1.9 | Mineure pour le bilan | La phase 8 du DR2, page 21, affiche 0 s. Sur le DT3, page 12, l’arrêt va de 63 s à 70 s. La durée de 7 s rétablit les 113 s du parcours. La puissance du moteur est nulle durant cette phase, donc son énergie reste nulle. |

Le mot « carbone » de Q1.2 est interprété selon la définition et les unités du sujet. Le facteur d’émission, le pouvoir d’absorption de la forêt et le seuil du DT2 concernent tous le CO₂. La masse calculée est de 69 678,5 g. Les 300 m² boisés peuvent en absorber 81 600 g par an.

## Figures et limites de lecture

- **Q1.4 à Q1.9, DT3.** Le texte extrait conserve les graduations, mais perd les courbes. Le PDF montre le freinage sur obstacle de 60 à 63 s, un courant de −2 A et une tension qui descend de 40 à 0 V. La moyenne de 20 V donne −120 J dans le bilan récepteur et 120 J récupérables avant pertes.
- **Q1.12 à Q1.15, DT4 et DR2.** La courroie est à compléter même dans le PDF. Le schéma des corrigés donne l’ordre des contacts, sans échelle. D’après les détails A et B, le dos de la courroie passe sur les galets. La tangente entre la poulie 3 et le galet inférieur gauche place la fin de contact un peu au-delà de 135°. La lecture retenue, environ 145°, est une estimation graphique. Douze dents entières donnent 660 N et 15,8 N·m. Même en se limitant à 11 dents, on obtient 14,5 N·m, au-dessus de la pointe de 6,25 N·m lue page 6.
- **Q1.20 à Q1.22, DT1 et DT7.** Les liaisons radio sont visibles page 10. L’encart graphique de la page 17 précise les 42 bornes et la prise en charge de WPA2 avec CCMP. Le texte extrait du DT7 restitue surtout la description du PoE. La configuration effective des bornes reste inconnue.
- **Q2.1 à Q2.4, formulaire et DT8 à DT9.** Le cas C1 de la page 8 montre la charge ponctuelle centrée. La vue avant chargement du DT8 situe les barres 1 à 4 en bas et 5 à 8 en haut. Les plages foncées du DT9 permettent de localiser les zones sollicitées aux nœuds, sans distinguer un point maximal unique. Les maxima de 600 et 230 MPa sont ceux des encadrés des modèles. Les échelles graphiques diffèrent.

## Contrôles croisés

| Questions | Vérification |
|---|---|
| Q1.5 et Q1.6 | L’aire du triangle sous la courbe de vitesse donne 2,25 m. Il reste 2,75 m devant un obstacle fixe détecté à 5 m si le freinage commence immédiatement. |
| Q1.9 à Q1.11 | Les phases motrices totalisent 7 984 J. Les deux freinages restituent 240 J. L’aller net de 7 744 J conduit à 4,30 Wh pour l’aller-retour du seul moteur de déplacement. Les 36 Wh du véhicule complet donnent 58 trajets réalisables, le 59e dépassant de 7,2 Wh les 2 116,8 Wh utilisables. |
| Q1.16 à Q1.19 et Q1.22 | Le DR1 distingue affichage par le client et gestion automatique par le serveur. Le réseau 10.1.114.128/25 offre 126 adresses d’hôtes. Les 90 hôtes comptés et les 36 places restantes supposent une attribution continue de 10.1.114.129 à 10.1.114.218. |
| Q2.2 à Q2.6 | Les flèches de 227, 30 et 10 mm se comparent à une limite de 33,3 mm. Le DT9 fournit les contraintes des solutions 2 et 3 uniquement. La solution 3 conserve environ 52,7 MPa de marge avant la limite d’élasticité. La conclusion reste limitée au cas de charge proposé. |

Aucune question n’est laissée sans réponse. L’estimation d’enroulement, les conditions de validation du réseau et les deux écarts entre documents sont explicités dans les deux versions.
