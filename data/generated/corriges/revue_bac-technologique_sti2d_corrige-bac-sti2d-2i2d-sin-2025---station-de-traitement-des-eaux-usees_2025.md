# Revue — Bac technologique STI2D 2I2D SIN 2025 — Station de traitement des eaux usées de la Feyssine

## Périmètre de la relecture

Le fichier `sujet.txt` demandé contient les 18 pages du corrigé avec barème **25-2D2IDSINME3C**. L’énoncé correspondant **25-2D2IDSINME3**, daté du 10 septembre 2025, figure aussi dans le dépôt. Son texte et les figures des deux PDF locaux permettent de retrouver les consignes, les valeurs imposées et les documents-réponses. La relecture porte sur les attendus fournis et sur la cohérence des deux rédactions.

Les deux versions traitent les **35 questions distinctes**, dans leur ordre d’origine. La partie commune en compte 19 et l’enseignement spécifique 16. La page 15 du corrigé complète QB.4 par un chronogramme. Elle ne crée pas une question supplémentaire.

## Écarts qui changent une réponse

| Question | Gravité et nature | Vérification et décision |
|---|---|---|
| QA.1 et QA.2 | Majeure, nature de F2 | Le DRS1 corrigé porte « tension analogique » sur la liaison de la PT100 au pont. Le DRS2 demande des ohms et le DTS1 situe la conversion en tension au niveau du pont. Les deux versions précisent le libellé du corrigé et identifient en F2 la résistance variable de la sonde. |
| QA.5 et QA.6 | Majeure, donnée de calcul | Le barème emploie 0,20 mV et obtient 0,018 °C. La page 21 de l’énoncé impose 0,16 mV. Avec 450 °C d’étendue pour 5 V, le résultat à retenir est **0,0144 °C**. Les deux valeurs respectent le seuil de 0,02 °C. Le temps de réponse à 90 % est de 21 s pour une exigence inférieure à 30 s. |
| QB.1 | Majeure, erreur de colonne | Les 300 m et 19,2 kbit/s du barème sont les données MODBUS du DTS5. La colonne PROFIBUS-PA donne **1 900 m, 31,2 kbit/s et la zone 0 (II 1G)**. Le débit précis de 31,25 kbit/s provient du DTS6. Le choix de bus reste justifié. |
| QB.3 | Majeure, addition et propagation | Le barème compte 13 bits par octet, puis 182 bits et 5,8 ms. Le DTS6 et le DRS5 montrent huit bits de données auxquels s’ajoutent les bits de départ, de parité et d’arrêt, soit **11 bits par octet**. La transmission des **154 bits** à raison de 32 µs par bit dure **4,928 ms**, hors délai supplémentaire. |

## Précisions de calcul et de notation

| Question | Nature | Traitement |
|---|---|---|
| Q1.3 | Libellé imprécis dans le DR1 corrigé | Les 3 000 000 m² représentent la surface totale du filtre planté. Le coefficient unitaire est de 10 m² par équivalent-habitant. Les deux autres cases concernent respectivement les boues activées et le biofiltre. |
| Q2.4 | Signe des crédits | Les cinq postes donnent 1 280 605 et 889 267 kg éq. CO₂/an. La baisse de 391 338 kg éq. CO₂/an est rapportée à la station sans digestion. |
| Q4.2 et Q4.3 | Changement de donnée explicite | La conversion des 2 600 tr/min donne environ 272 rad/s. La page 7 de l’énoncé impose ensuite 300 rad/s. Cette valeur donne 36 180 000 N, soit 36 180 kN. |
| Q5.1 et Q5.2 | Arrondi intermédiaire | Le volume de 0,328 m³ retenu par le barème donne 2 624 kg et 9 501 N par cornière. Le calcul sans arrondi intermédiaire donne environ 2 621 kg et 9 494 N. La charge reste voisine de 9,5 kN. |
| QA.2 | Mineure, puissance de deux | Le DRS2 corrigé omet la soustraction d’une unité. Quinze bits donnent 32 768 codes numérotés de 0 à 32 767. |
| QA.3 et QA.4 | Mineure, renvoi et précision | Les trois tracés figurent au DTS3, malgré le renvoi au DTS2 dans le DRS3. Le quantum calculé vaut environ 0,1526 mV. La valeur 0,152 mV du corrigé est tronquée. |
| QB.4 et QB.5 | Convention de lecture | L’octet source `0x59` est émis du poids faible au poids fort, avec un bit de parité nul. Le DTS8 donne le symbole degré pour `B0` dans sa table étendue. Les huit caractères du PDU sont `036,14°C`. |
| QC.1 et QC.2 | Divergences de libellé | Le code imprimé utilise `alarmes` et `check_alarms()`. Le commentaire de la ligne 134 inclut les calculs d’écarts, mais le tableau corrigé rattache le message 4 à la ligne 135. La correspondance du barème est conservée. La ligne 86 du DRS7 fournit déjà le test strict du seuil bas. |
| QC.3 | Périodicités distinctes | Les mesures du digesteur ont lieu toutes les 10 s et le script tourne chaque minute. La conservation des données des 320 capteurs est chiffrée avec un relevé toutes les 5 min, soit 27,648 Mo sur 30 jours, hors gestion de la base. |

## Figures et limites documentaires

- **Q1.1 et Q1.2.** Les hauteurs des barres du DT1 suffisent pour comparer la charge au seuil nominal. Le DT3 montre le Rhône, le périphérique, le collecteur, les parcs et l’habitat. Le barème laisse la cote du point bas sous la forme « XX ». Aucune altitude chiffrée ne peut être déduite du plan.
- **Q3.2.** Le DT6 réserve la plage `172.16.50.0` à `172.16.50.255` aux bornes Wi-Fi. L’adresse `172.16.50.201` est une proposition compatible avec les affectations représentées. Le dossier ne donne pas l’inventaire complet des adresses utilisées.
- **Q5.3 et Q5.4.** Le DT8 permet de lire les dimensions de la dalle. Les 0,020 MPa calculés se comparent aux 0,10 MPa admissibles pour le sol. Le corrigé admet que la dalle supporte la torchère. Les données ne permettent pas de vérifier séparément sa résistance sous les quatre appuis.
- **QA.2.** Les valeurs de la PT100 sont des lectures graphiques. Le corrigé retient environ 80 Ω et 255 Ω et accepte respectivement les intervalles de 80 à 85 Ω et de 250 à 260 Ω.
- **Q4.1, QA.1, QB.2, QB.4 et QC.2.** Les flèches, cases grisées, niveaux logiques et lignes de code disparaissent en partie dans l’extraction texte. Le DR3 et les DRS1, DRS4, DRS5 et DRS7 des PDF locaux ont permis de restituer les réponses sous forme de tableaux et d’un bloc Python.

## Contrôles des deux versions

La numérotation et les 35 solutions de chaque version ont été confrontées au texte source. Le guidé comporte 52 indications et huit rappels de cours. Les formules ont été vérifiées avec KaTeX en mode strict. Les calculs des tableaux, les conversions et les valeurs de la trame ont été recalculés. Le bloc Python a été testé au-dessous du seuil, à 35,1 °C et au-dessus, y compris après une alarme active. Il préserve les trois autres états.
