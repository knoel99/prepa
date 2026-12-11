# Revue du corrigé — Bac technologique STI2D, Métropole septembre 2018

## Périmètre de la relecture

Le sujet 18ET2DMLR3 a été lu intégralement, de la page de garde aux documents-réponses. Le corrigé original traite les cinq questions de la partie 1 et les vingt-quatre questions de la partie 2. La relecture porte sur la concordance avec l'énoncé, les valeurs à reporter sur les DR1 à DR9 et les calculs communs aux deux versions. [Sujet transcrit](../../../../sources/annales/bac-technologique_sti2d_enseignements-technologiques-transversaux---bac-sti2d---metropole-septembre-2018_2018/sujet.txt) · [Sujet PDF](../../../../sources/annales/bac-technologique_sti2d_enseignements-technologiques-transversaux---bac-sti2d---metropole-septembre-2018_2018/sujet.pdf)

## Limites de l'extraction et vérifications graphiques

La transcription fournit le texte et les tableaux, avec des schémas, courbes ou inscriptions graphiques manquants. Les lectures rétablies ci-dessous proviennent du PDF local de la même épreuve. Les numéros de page sont ceux imprimés sur le sujet.

| Questions | Limite de la transcription | Vérification dans le PDF |
| --- | --- | --- |
| Q1.1 | Le DT1 est réduit à son titre et aux noms des flotteurs. | Le synoptique (p. 10) distingue les filières et situe l'assemblage de la Glazboard en France. La distribution européenne et l'indication sur l'usage figurent déjà au DR1. L'énoncé précise le compostage des fibres et le recyclage du PSE. |
| Q1.2 | Le radar conserve ses axes et sa légende, avec les tracés omis. | Le radar (p. 3) montre un impact du lin inférieur sur huit critères et supérieur sur l'eutrophisation. La réponse retient la comparaison axe par axe. |
| Q2.1, Q2.2, Q2.7 à Q2.10 | Les diagrammes DT3 et DT4 ne sont pas transcrits. | Le DT3 (p. 12) donne la jauge de 20, l'adresse `192.168.150.201` du directeur et le rôle d'IREC. Le DT4 (p. 13) donne les horaires d'août et le scénario d'ouverture du portail. |
| Q2.3, Q2.4 | Le numéro du ticket figure dans le DR3, avec les bandes noires et les espaces omis. | Le ticket (p. 14) et le DR3 (p. 24) montrent les astérisques. Une coupe horizontale du DR3 permet de contrôler les deux largeurs et les groupes de neuf éléments. Les chiffres 3 et 5 répétés donnent respectivement `LELLEEEEE` et `LEELLEEEE`. |
| Q2.5 | Le DR4 est réduit à son titre. | Le segment de −10 à +10 mm à 70 mm (p. 24) atteint le bord gauche du champ à 0,2 mm et se trouve à l'intérieur du champ à 0,3 mm. La conclusion porte sur la marge de lecture de l'abaque. |
| Q2.6 | Le DR5 est réduit à son titre. | L'exigence « Avertir de l'état des séances », identifiant 25.2.1.1, apparaît en haut à droite du DR5 (p. 25). |
| Q2.15, Q2.16 | Le DT11 conserve les axes et la règle de fonctionnement, avec les courbes omises. | La monotone (p. 18) donne environ 330 kW en pointe et 5 100 h/an de demande. Les seuils minimaux de 100 et 50 kW correspondent à environ 4 000 et 4 800 h/an. L'appoint de la solution 1 ressort à environ 100 kW pendant 1 100 h/an. Ces durées sont des lectures arrondies. |
| Q2.20, Q2.22 | Les tracés du DR7 et les coupes du DT13 manquent. | Le DR7 (p. 26) place le maximum de déformation au milieu de la portée. Le DT13 (p. 20) montre le connecteur bois-béton du plancher mixte et la couche résiliente sous la dalle du cas classique. |
| Q2.23, Q2.24 | Les représentations des liaisons, le détail B et les schémas du DR9 manquent. | Le DT16 (p. 22) montre les fixations par axe du ridoir, modélisées en pivots dans le plan. Le DR9 (p. 27) compare les trois déformées et la compensation par post-tension. Les schémas du corrigé indiquent la direction des forces et de la flèche. |

## Hypothèses de calcul et points de vigilance

- **Q1.3 à Q1.5.** La limite de chargement en masse est de 24 t utiles. Le chiffre de 32 t correspond au véhicule chargé. Les 5,65 tep de Q1.4 quantifient les deux acheminements avec les masses indiquées. La conclusion d'écoconception porte sur les constituants et les impacts étudiés. Les performances nautiques relèvent des essais.
- **Q2.1.** Le DT4 donne une séance toutes les 20 minutes « de 9h40 à 11h40 » puis jusqu'à 17 h en août. Le corrigé interprète 11 h 40 et 17 h comme des heures de dernier départ, soit 7 et 10 séances et une jauge quotidienne de 340 visiteurs. Si ces deux heures étaient des bornes de fermeture sans départ, le calcul donnerait 15 séances et 300 visiteurs.
- **Q2.8 et Q2.9.** Le masque donne le réseau `192.168.150.128/25` et l'adresse de diffusion `192.168.150.255`. Les trois adresses proposées sont des exemples d'affectation supposés disponibles.
- **Q2.11 et Q2.12.** Les 25,71 jours affichés par le DT8 et le DT9 représentent la valeur arrondie de $30\times6/7$. Le corrigé garde la fraction jusqu'au résultat. Utiliser directement 25,71 produit un écart de quelques Wh pour le vidéoprojecteur et d'environ 23 Wh pour les visiteurs. Le total de 293 014 Wh reprend les autres lignes « Matériel » déjà arrondies par le DT8.
- **Q2.13 et Q2.14.** Le besoin net du musée vaut 58 281 kWh/an. Le rendement de 81 % s'applique ensuite au besoin utile global de 535 222 kWh/an, qui inclut l'eau chaude sanitaire.
- **Q2.19 à Q2.22.** La jauge de 20 personnes est à rapprocher de la surface accessible pour vérifier l'hypothèse de densité du DT13. La coupe du plancher classique représente une dalle de 68 mm, alors que la liste de charges permanentes du même cas omet une ligne dédiée à cette dalle. Le corrigé compare les flèches calculées fournies dans le DR8. Cet écart documentaire limite la vérification d'un nouveau calcul des flèches.
- **Q2.24.** Le DR9 montre la compensation de la flèche sous le chargement prévu. La réponse porte sur le principe et la contrainte de 60 cm. Le dossier ne chiffre ni la contre-flèche ni l'effort de post-tension.

## Écarts dans les données de chaufferie

La solution 1 du DR6 sert à lire l'appoint de la chaudière bois de 350 kW en Q2.16. La proposition 2 du DT12 désigne l'offre à bois de 200 kW avec appoint fioul de 150 kW, retenue en Q2.17.

Le calcul de Q2.14 donne environ 660 768 kWh/an d'énergie primaire. La ligne « Énergie produite » du DT12 totalise 660 552 kWh/an pour les propositions 1 à 4 et 650 552 kWh/an pour la proposition 5. Le DT12 ne détaille pas le passage entre ces valeurs et le besoin primaire calculé au DT10. Les puissances et les plages de service servent à vérifier la couverture du besoin dans le choix final.

Plusieurs dépenses annuelles totales du DT12 diffèrent de la somme des lignes « Coût combustible hors taxes » et « Dépenses annuelles ». La comparaison financière garde les deux lectures.

| Proposition | Total affiché, en € HT/an | Somme des postes affichés, en € HT/an |
| --- | ---: | ---: |
| 1 | 26 373 | 29 373 |
| 2 | 22 545 | 25 545 |
| 3 | 86 413 | 89 913 |
| 4 | 20 374 | 20 374 |
| 5 | 27 601 | 36 601 |

Le choix de la proposition 2 est motivé par la couverture des régimes de fonctionnement, le réemploi de la chaudière fioul, la part du bois et le retour sur investissement annoncé de 11,4 ans. Les émissions plus faibles des propositions 4 et 5 figurent dans la comparaison. Dans le régime du DT11, la chaudière bois seule de la proposition 4 demanderait un complément pour la demande inférieure à 100 kW.
