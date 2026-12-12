# Revue du corrigé — Bac technologique STI2D, EE, La Réunion 2023

## Documents et numérotation

Le fichier demandé, `data/sources/annales/bac-technologique_sti2d_corrige-bac-sti2d-2023---ee---reunion_2023/sujet.txt`, contient une correction de 17 pages consacrée au Trambus du Pays Basque. Sa couverture indique « SESSION 2022 » et ses pieds de page portent le code `22-2D2IDEEME2C`. La lecture couvre les 17 pages, y compris les documents réponses de fin de partie. Le PDF du même répertoire a servi à vérifier les tracés qui disparaissent dans le texte.

L’énoncé de La Réunion 2023, code `23-2D2IDEELR1`, est également présent dans le dépôt, sous `data/sources/annales/bac-technologique_sti2d_bac-sti2d-2023---ee---reunion_2023/`. Son texte et ses figures précisent les consignes, les unités et les données techniques du même cas d’étude. Le millésime de l’en-tête demandé est conservé. La différence entre les deux documents reste signalée dans les deux présentations. Il n’y a pas de copie IA antérieure à évaluer ici.

Les deux versions traitent **les 50 repères explicites** de la correction fournie, dans leur ordre, et **les deux travaux du DRS1 et du DRS2**, soit **52 solutions**. Les 29 questions de la partie commune incluent le réseau embarqué. Les 23 de la spécialité se répartissent entre la traction (5), les batteries (10) et la recharge (8).

| Repères | Écart constaté et traitement |
|---|---|
| Q5.1 puis Q5.3 à Q5.5 | Le document de 17 pages passe directement de Q5.1 à Q5.3. Dans l’énoncé de 2023, le poids, le bras de levier et la liaison portent les numéros 5.2, 5.3 et 5.4. La table de correspondance renvoie à chacune des trois solutions sans créer de quatrième consigne. |
| Q6.1 à Q6.4 et Q7.1 | Les quatre réponses sur le réseau appartiennent au fichier demandé. L’énoncé de 2023 conserve le schéma DT7 mais place la synthèse en Q6.1. La synthèse figure en Q7.1 dans les deux versions. |
| QA.1 et QB.1 | Le texte de la correction commence ces parties à A.2 et B.2. La page 16 montre les flux coloriés et le comparatif complété. Les consignes et les repères A.1 et B.1 sont confirmés aux pages imprimées 19 et 20 de l’énoncé de 2023. |

## Vérifications et corrections de fond

| Repère | Nature et importance | Correction retenue |
|---|---|---|
| Q2.2 à Q2.5 | Précision sur le périmètre | Le DT2 porte sur les émissions en équivalent CO₂ sur le cycle de vie. Le gain sur 876 000 km est de 1 138,8 t CO₂e, soit 84,2 % des émissions du diesel. L’absence de rejet direct en roulant ne signifie pas que l’empreinte totale est nulle. |
| Q4.1 à Q4.3 | Convention de calcul | Les 61 allers-retours sont ceux de la flotte. Huit par véhicule est un arrondi de dimensionnement. La distance de 212,8 km est ensuite remplacée par les 200 km imposés. Les 47 kWh par trajet proviennent de la donnée propre à Q4.6. |
| Q4.7 et Q4.8 | Arrondi et instant de mesure | Le calcul sans arrondi intermédiaire donne 23 kWh à la dernière arrivée et environ 64,7 kWh après recharge. En retenant 41,7 kWh à chaque arrêt, on obtient respectivement 23,5 et 65,2 kWh comme dans le fichier fourni. Dans les deux cas, la réserve minimale est positive. |
| Q5.1 | Écart de cote sans effet sur la conclusion | L’ordonnée de 2 050 mm annotée sur le DR3 diffère des 2 090 mm de l’énoncé de 2023. L’abscisse commune de 1 830 mm identifie G₁ et suffit au calcul du bras de levier de 670 mm. |
| Q5.3 | Erreur arithmétique mineure | La masse de 264 kg multipliée par 9,81 N/kg donne 2 589,84 N. La valeur de 2 589,17 N imprimée est erronée. L’arrondi à 2 590 N et la flèche de 5,2 cm restent valables. |
| Q6.4 | Portée de la conclusion | Le sous-réseau permet l’attribution d’une adresse par passager. La seule capacité d’adressage ne garantit ni le débit ni le nombre réel de connexions radio. |
| QB.1 | Généralisation excessive | Le DTS1 donne au plomb-acide une autodécharge favorable et une durée de vie dont la plage recoupe celle du lithium-ion. Le tableau compare chaque critère séparément. |
| QB.5 à QB.7 | Arrondi explicité | L’énergie cinétique initiale vaut environ 835,91 Wh. Le calcul avec 836 Wh, comme dans la source, conduit à 777,5 Wh transmis en conduite souple et 606,4 Wh récupérés. Le calcul sans cet arrondi donne 777,4 Wh transmis, avec le même résultat final au dixième. |
| QB.10 | **Erreur majeure de chronologie** | Le quotient de la réserve initiale par le déficit de 14,4 kWh conduit au chiffre de dix trajets annoncé. Il crédite le véhicule d’une recharge qui exige d’abord d’atteindre le terminus. Le septième trajet s’achève avec 7,2 kWh. Après recharge, les 49,2 kWh disponibles ne couvrent pas les 56,4 kWh du huitième. Le maximum est **sept trajets complets**. L’impossibilité d’en assurer seize est confirmée. |
| QC.4 | Erreur d’unité | La capacité de 240 Ah conduit à une limite de courant de 960 A à 4C. L’unité Ah imprimée dans la comparaison de courants est à corriger en A. |
| QC.6 | **Incompatibilité de puissance au point proposé** | La source associe 800 A et 700 V, soit 560 kW pour un redresseur de 500 kW nominaux. À 500 kW, le courant vaut 800 A sous 625 V et environ 714 A sous 700 V. C’est la charge des batteries que l’on vérifie. La mention de condensateurs est incohérente avec l’énoncé. |
| QC.8 | Désignation du matériel | Le récepteur raccordé au secondaire de T2 est le redresseur A2. On compare 650 et 550 kVA sous 400 V triphasés. Le variateur de traction se trouve dans le bus. |

## Contrôle de l’autonomie

Le modèle du sujet suppose une puissance constante pendant la recharge et ne donne ni perte supplémentaire à la borne ni réserve minimale imposée. Seules quinze recharges sont utilisables avant la seizième arrivée. Les 42 kWh de QB.10 constituent une donnée spécifique à cette question.

| Cas vérifié | Énergie par trajet | Apport par arrêt | Résultat avant la dernière recharge |
|---|---:|---:|---|
| Q4.7, conduite souple | 47 kWh | 500 kW pendant 5 min | 23 kWh à la 16e arrivée |
| QB.10, conduite saccadée | 56,4 kWh | 42 kWh | 7,2 kWh à la 7e arrivée, 8e trajet impossible |
| QB.10, exemple d’arrêt allongé | 56,4 kWh | 500 kW pendant 6 min 30 s | 60,1 kWh à la 16e arrivée |
| QB.10, retour à une conduite souple | 47 kWh | 42 kWh | 28 kWh à la 16e arrivée |

La durée de 6 min 30 s est une proposition calculée. Le minimum théorique de 50,16 kWh par arrêt laisserait une réserve nulle au dernier terminus. La durée proposée porte chaque apport à environ 54,2 kWh et laisse une marge. Sa compatibilité avec l’horaire réel de la ligne reste à étudier.

## Figures et limites de lecture

- **DR1 et DT1, Q1.2 et Q1.3.** Les graphiques de population et la carte des flux sont lisibles dans le PDF de 2023. L’ovale du DR1 corrigé désigne un secteur étendu au sud-ouest. La gare de Biarritz est une proposition de correspondance sur cet axe. Aucun emplacement cadastral précis ne découle de la carte.
- **DR2, Q3.1 à Q3.3.** Les tracés de la page 8 confirment les ordres de grandeur de 3,40 € et 2,90 € au voisinage de 21 918 voyageurs par jour. Ce sont des lectures graphiques approchées.
- **DT6 et DR3, Q4.5 et Q5.1 à Q5.5.** Le gabarit à l’échelle permet de compter les batteries sans supposer de dimensions absentes. Les pages 9 à 11 de la correction permettent d’identifier le centre de gravité, le sens du poids et le segment à coter. L’échelle géométrique et celle des forces sont distinguées.
- **DT7, DRS1 à DRS4 et DTS3 à DTS6.** Les adresses, les couleurs des flux, les phases, les bilans et les valeurs de la station rapide ont été vérifiés sur les documents locaux. Les réponses graphiques sont transcrites en tableaux ou en consignes de tracé. Aucun dessin supplémentaire n’est nécessaire.

## Contrôle éditorial

Le brut et le guidé ont les mêmes repères et les mêmes résultats. Chaque question a sa solution. Le guidé comprend 67 indications réparties sur les 52 questions, des rappels de cours et des vérifications de méthode. Aucun propos n’est attribué à un jury.
