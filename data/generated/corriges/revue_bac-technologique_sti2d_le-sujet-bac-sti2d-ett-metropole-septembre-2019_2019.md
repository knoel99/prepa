# Bac technologique STI2D — Le sujet Bac STI2D ETT Métropole Septembre 2019 2019 · Revue

## Périmètre

La relecture interne des deux versions couvre les 32 questions, de Q1.1 à Q1.25 et de Q2.1 à Q2.7, ainsi que les dossiers techniques et les documents réponse. La rédaction est originale. Le fichier sujet.txt a été lu en entier. Les figures et les données absentes de l’extraction textuelle ont été vérifiées dans le fichier sujet.pdf du même dossier, code 19ET2DMLR3.

## Figures et lectures graphiques

| Questions | Limite de l’extraction textuelle et traitement |
|---|---|
| Q1.1 et Q1.3 | Le schéma des filières (p. 4) et les synoptiques du DT1 et du DT2 (p. 14 et 15) sont incomplets dans le texte. Le PDF confirme les quatre filières, la vente de l’électricité et les destinations de la chaleur. |
| Q1.4 | Les domaines colorés et les graduations intermédiaires du DR3 (p. 27) manquent dans le texte. Le point à 800 m³/h et 0,15 bar est dans le domaine visible du groupe 008. Le recouvrement des plages de couleur rend incertaine l’appartenance du point à d’autres domaines. Seule la référence directement lisible est retenue. |
| Q1.5 à Q1.7 | Les données de simulation du DT4 (p. 16) et les courbes constructeur du DR1 (p. 25) ne sont pas restituées. Le PDF donne 11,111 kW absorbés en simulation. La puissance réelle d’environ 13,8 kW et la température de sortie d’environ 60 °C sont des lectures à 800 m³/h. L’écart de température de 35 °C hérite de cette précision graphique. |
| Q1.12 à Q1.15 | L’extraction a perdu le sens des flèches de la simulation du vent (p. 7) et l’échelle de contrainte dans le tirant (DT5, p. 17). Le PDF confirme l’arrachement maximal de 25,8 kN et le pic de 326,4 MPa. La carte des pressions indique 39,3 kN/m² comme valeur maximale affichée. |
| Q1.16 et Q1.21 | Les flèches des DR2 et DR4 (p. 26 et 28) sont visibles dans le PDF. Les tableaux des corrigés restituent les flux, les sens de circulation et les couleurs demandées. |
| Q1.23 et Q1.24 | Le texte du DT11 et du DT12 (p. 21 et 22) restitue les températures initiales, tandis que le PDF donne les paramètres du modèle et permet de lire les courbes. Les temps d’environ 2 500 s pour atteindre 50 °C et 1 130 s pour atteindre 85 °C se mesurent à partir des origines propres à chaque phase. |
| Q2.1 à Q2.4 | Les raccordements du DR4 (p. 28), la trame CAN (p. 12), le diagramme d’états (p. 23) et les courbes du DR5 (p. 29) ont été relus dans le PDF. Les octets de la trame sont des données exactes. Le temps de réponse d’environ 22 s et les instants de commutation vers 90, 200 et 400 s dépendent de la résolution des tracés. |

## Points vérifiés

- **Q1.7.** La simulation fixe la température du gaz et pose un rendement de 30 %. La comparaison utilise bien la puissance absorbée aux deux points de mesure, avec un débit commun.
- **Q1.9.** Le sujet permet de qualifier la vitesse de rare en conditions ordinaires. Une fréquence chiffrée nécessiterait des données météorologiques locales.
- **Q1.13 à Q1.15.** La précontrainte et l’arrachement sont comptés en traction et la charge permanente et d’exploitation en sens opposé. Le coefficient 1,96 repose sur le pic simulé et reste inférieur au minimum de 2 avant arrondi. La portance du sol est comparée à la pression indiquée sous le radier.
- **Q1.16 et Q1.18.** Le cartouche « Carburant » du DR2 désigne la seconde entrée du moteur, complétée par le comburant, l’air. Les données de rendement de l’alternateur et de récupération de chaleur du groupe 1 proviennent du DT7. Le DT8 fournit le pouvoir calorifique et le DR3 donne les 970 kW mécaniques.
- **Q1.20.** Les facteurs d’émission s’appliquent aux 1 300 kWh de combustible reçus en une heure dans chacun des deux cas. La comparaison climatique tient aussi compte du rejet de méthane évité par le captage.
- **Q1.22 à Q1.24.** Le déficit de 53 kW explique le refroidissement avant appoint. La deuxième simulation commence à 51 °C avec un excédent de 224 kW. Le seuil minimal de 50 °C sert au premier relevé. La conduite à 85 °C est formulée pour un équilibre des puissances en phase suivante.
- **Q2.2 à Q2.7.** Le temps de réponse se lit au seuil de 5,5 °C, issu de l’amplitude de l’échelon. Le mot hexadécimal 1914 correspond à 6 420 en décimal. Les fronts de commande suivent l’état actif et ses conditions de transition. Le calcul de mémoire emploie un octet par échantillon et la critique des seuils prend en compte le délai entre circulation et ventilation.

Les deux versions ont été vérifiées pour la numérotation, les en-têtes, les indications du guidé, les paires de délimiteurs mathématiques et l’encodage. Les données qui dépendent d’une lecture graphique sont accompagnées de leur méthode de relevé.
