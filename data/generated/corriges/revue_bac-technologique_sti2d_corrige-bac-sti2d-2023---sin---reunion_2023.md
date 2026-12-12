# Revue — Bac technologique STI2D — SIN — Réunion 2023

## Périmètre et identification

Le fichier demandé, `data/sources/annales/bac-technologique_sti2d_corrige-bac-sti2d-2023---sin---reunion_2023/sujet.txt`, a été lu intégralement, documents réponses compris. Il contient des éléments de correction sur 17 pages. Sa couverture indique « SESSION 2022 » et ses pieds de page portent le code `22-2D2IDSINME2C`. Le PDF voisin confirme ces mentions. Le titre des deux corrigés conserve le libellé Réunion 2023 demandé.

L’énoncé local `data/sources/annales/bac-technologique_sti2d_bac-sti2d-2023---sin---reunion_2023/sujet.txt` et son PDF portent le code `23-2D2IDSINLR1`. Ils ont servi à retrouver les consignes, les données techniques et les figures relatives au même Trambus. Les écarts entre les deux documents interdisent de les présenter comme deux versions strictement identiques de l’épreuve. La cause de l’écart de millésime reste indéterminée.

La revue porte sur les éléments fournis et sur les deux rédactions. Aucune copie d’élève ni aucun rapport de jury n’a servi de référence.

## Correspondance des questions

**Écart majeur de numérotation.** Le document demandé comporte 29 questions communes et 12 questions spécifiques. L’énoncé 2023 en comporte respectivement 25 et 12. Le brut et le guide suivent les **41 repères imprimés dans le document demandé**, dans leur ordre d’apparition.

| Document demandé | Énoncé Réunion 2023 | Traitement |
|---|---|---|
| Q1.1 à Q4.8 | Mêmes repères | Ensemble des 20 questions conservé |
| Q5.1 | Q5.1 | Identification du centre de gravité |
| Q5.3 | Q5.2 | Calcul et représentation du poids |
| Q5.4 | Q5.3 | Bras de levier et cote à tracer |
| Q5.5 | Q5.4 | Liaison de la borne au sol |
| Q6.1 à Q6.4 | Aucune question correspondante | Étude IPv4 conservée, données confirmées par DT7 et DTS3 |
| Q7.1 | Q6.1 | Synthèse sur le développement durable |
| QA.1 à QC.3 | Mêmes repères | Douze questions SIN conservées, y compris les compléments des DRS |

Le saut de Q5.1 à Q5.3 existe aussi dans le PDF de correction, page 6. La question de poids de l’énoncé 2023 est entièrement traitée sous Q5.3. Ajouter une autre Q5.2 aurait doublé cette réponse.

## Vérifications et rectifications

| Repère | Nature et gravité | Résultat de la relecture |
|---|---|---|
| Q1.2 | Base du pourcentage, contrôle | La hausse de 205 274 personnes se rapporte à 160 000 hors saison. Les 128,3 % de hausse et les 81 % d’arrivées touristiques en voiture ont des bases différentes. |
| Q2.2 à Q2.5 | Unité et arrondi, mineur | Le DT2 donne des facteurs de cycle de vie en g de CO₂e par km. Les masses de 1 352,544 et 213,744 tonnes donnent un gain de 1 138,8 tonnes. Les 1 139 tonnes indiquées sont un arrondi à la tonne. |
| Q4.1 à Q4.3 | Répartition du service, précision | Les 61 rotations peuvent se répartir entre cinq véhicules à huit rotations et trois à sept. Huit est le cas de dimensionnement. Les 212,8 km calculés sont ramenés à 200 km par consigne. |
| Q4.6 à Q4.8 | Instant du bilan, incidence sur la justification | Les seize trajets à 47 kWh consomment 752 kWh. Seules quinze recharges précèdent la dernière arrivée. Le minimum avant branchement permet de vérifier l’autonomie. |
| Q5.1 et Q5.4 | Cote verticale contradictoire, mineur | Le DR3 corrigé indique 2 050 mm et l’énoncé 2023 annonce 2 090 mm. Les deux désignent le point G₁. L’abscisse de 1 830 mm est commune. Seule cette abscisse intervient dans le calcul des 670 mm. |
| Q5.3 | Erreur arithmétique, mineure | La masse totale de 264 kg multipliée par 9,81 donne 2 589,84 N. La valeur 2 589,17 N de la page 6 est erronée. L’arrondi à 2 590 N et la flèche de 5,2 cm du DR3 restent corrects. |
| Q6.3 et Q6.4 | Portée de la conclusion | Avec une adresse par personne, les 250 adresses disponibles couvrent 155 passagers. Aucune donnée de débit par passager ne figure dans le plan. |
| QA.2 et QA.3 | Résolution et précision, nuance | La tension maximale de 4,8 V est compatible avec le CAN de 5 V. Le quantum de 101,7 mA satisfait le critère de résolution. Les tolérances de la chaîne complète ne sont pas fournies. |
| QB.3 à QB.6 | Lecture et portée du contrôle | Les deux paires de bits de repos sont hors trame. L’identifiant vaut `101011`, le SoH vaut 75 et le SoC vaut 50. Les deux bits de parité nuls concordent avec le calcul du récepteur. Cette comparaison concerne l’identifiant seul. |
| QC.1 et QC.2 | Cas d’égalité, ambiguïté de consigne | Le texte de 2023 « ne sont pas chargées en moyenne à plus de 90% » peut inclure l’égalité. La correction fournie et son DRS3 emploient tous deux `< 270`. Le test strict est conservé. |
| QC.3 | Vérification des branches | Retard vrai et énergie suffisante provoquent la sortie de boucle à la ligne 13. La ligne 15 est réservée au défaut de fonctionnement. |

### Détail des arrondis de recharge

| Convention | À l’arrivée, avant la seizième recharge | Après la seizième recharge |
|---|---:|---:|
| Apport de 41,7 kWh arrondi à chaque arrêt, comme dans le document fourni | 23,5 kWh | 65,2 kWh |
| Apport de 500/12 kWh conservé jusqu’au résultat final | 23 kWh | Environ 64,7 kWh |

Les deux calculs partent de 150 kWh et supposent la puissance de 500 kW constante durant cinq minutes, sans perte. Les écarts résultent du cumul des arrondis. Le résultat sur la faisabilité est inchangé.

## Figures et limites de lecture

- **DR1 et DR2, page 8 de la correction.** L’extraction texte ne contient ni la carte ni les courbes. La carte annotée du PDF entoure un secteur au sud-ouest, sur l’axe de Saint-Jean-de-Luz. Le DT1 et le DR1 de 2023 permettent de proposer les environs de la gare de Biarritz. Aucun terrain précis n’est imposé. Les coûts de 3,40 € et de 2,90 € sont des lectures graphiques approchées pour 21 918 voyageurs par jour.
- **DT6 de 2023 et DR3, pages 9 à 11 de la correction.** Le gabarit permet le placement de trois batteries en zone 5. Aucune dimension réelle du bloc n’est déduite de l’image. Les flèches du DR3 identifient le point, la direction du poids et la distance à la verticale de fixation. Les deux corrigés décrivent les tracés avec leurs échelles respectives.
- **DRS1 à DRS3, pages 15 à 17 de la correction.** Les tableaux remplacent le schéma de la chaîne d’information et le chronogramme. Le découpage restitue les 64 bits entre les deux repos, y compris les deux positions de parité à compléter. Le programme reprend les lignes 1 à 16. Les deux lignes imprimées pour le test forment une seule instruction numérotée 7.

Les figures nécessaires ont pu être relues dans les PDF du dépôt. Les limites restantes concernent la précision des lectures graphiques et les différences entre documents.
