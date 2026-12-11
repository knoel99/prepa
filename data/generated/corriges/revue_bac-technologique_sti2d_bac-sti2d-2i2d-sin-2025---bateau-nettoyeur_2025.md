# Bac technologique STI2D — bac STI2D 2I2D SIN 2025 - Bateau nettoyeur 2025 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Sol max · vitesse standard

## Périmètre de la relecture

Rédaction originale à partir de l’énoncé 25-2D2IDSINPO1. Le fichier texte a été lu en entier, annexes comprises. Les numéros de page ci-dessous suivent la pagination imprimée. [Transcription du sujet](../../../../sources/annales/bac-technologique_sti2d_bac-sti2d-2i2d-sin-2025---bateau-nettoyeur_2025/sujet.txt) · [PDF du sujet](../../../../sources/annales/bac-technologique_sti2d_bac-sti2d-2i2d-sin-2025---bateau-nettoyeur_2025/sujet.pdf)

Les deux corrigés reprennent les **38 questions** dans l’ordre du sujet, dont 20 dans la partie commune et 18 dans la partie spécifique SIN. La revue porte sur la concordance avec les documents techniques, les lectures de figures, les calculs et les hypothèses de résolution.

## Limites de l’extraction texte et vérifications sur le PDF local

| Questions | Limite de la transcription | Lecture et traitement dans les corrigés |
|---|---|---|
| Q1.1, Q1.3 | Une partie des chiffres du DT1 manque. Le DT2 a perdu le contenu de son diagramme. | Chiffres sur les espèces, l’exposition des populations et les coûts relevés dans le DT1 (p. 9). Fonctions de navigation hauturière, de réduction de l’empreinte carbone et de sensibilisation relevées dans le DT2 (p. 10). |
| Q2.2, Q3.3 à Q3.5 | Le DT3 conserve les noms de quelques blocs. Les puissances, les taux et la largeur de collecte sont dans l’image. | Le DT4 confirme la largeur de 58 m. Le DT3 (p. 11) donne 134 kW et 25 % pour les panneaux, 12 kW et 25 % pour les éoliennes, 160 kW et 83 % pour l’hydrogénérateur. |
| Q2.4 | Le texte du DR1 fournit les axes et graduations. La droite figure dans le PDF. | La droite du PDF (p. 14) donne environ 1,76 t à 22 h. Le tracé vertical puis horizontal est décrit, avec la comparaison à 1,7 t. La capacité est une lecture graphique. |
| QA.1, QA.2 | Le diagramme de séquence, les seuils de l’algorigramme et les courbes du chronogramme sont sous forme d’images. | Les actions sont associées aux cases du DRS1 à partir du DTS1 (p. 25). Le DRS2 (p. 28) est complété par projection des franchissements et tracé de trois paliers. L’axe du temps ne donne que des repères non chiffrés. |
| QB.1, QB.2, QB.3 | L’écran DTS2 et les cadres de la chaîne du DRS3 sont absents du texte. | Les 800 °C sont lus sur l’entrée des gaz de combustion de l’échangeur (p. 25), à la position du capteur TT-W2003. Le type K est confirmé par le DTS3 (p. 26). Les trois cadres du DRS3 (p. 29) sont renseignés dans l’ordre des deux tensions et du code. |
| QB.6 | La caractéristique du thermocouple n’apparaît pas dans le texte. | La lecture à 1 638 °C se fait sur le segment **pointillé** du DRS4 (p. 29) et donne environ 65 à 66 mV, soit un gain voisin de 153. L’extrapolation est celle que le sujet dessine. |
| QC.1, QC.2 | Le texte indique le masque /24 et les sept équipements. Le schéma des adresses IPv4 en p. 22 reste à lire sur le PDF. | Les adresses permettent de retrouver le réseau 192.168.110.0/24 et de vérifier la conséquence d’un changement de masque avec ou sans réadressage. |
| QC.3 à QC.6, QC.8, QC.9 | Les captures réseau et les octets surlignés n’ont pas été transcrits. Le DTS4 contient une transaction d’exemple. | Les captures du sujet (p. 23–24) donnent les deux adresses de la ligne 3, la requête au registre 0x000C et le contenu 0x193D dans la réponse. Les tableaux du DRS5 sont renseignés avec les octets surlignés. Les en-têtes hors surbrillance de la réponse imprimée reprennent ceux de la requête. L’identification des deux équipements s’appuie sur la ligne 3. |

## Écarts du sujet et choix de résolution

| Question | Nature et incidence | Choix dans les deux versions |
|---|---|---|
| Q2.3 à Q2.5 | Le sujet fait intervenir trois durées différentes. Le tonnage global regroupe les déchets récoltés. | 20 h par jour pour les filets, 22 h par jour pour le traitement, 300 jours de collecte par an. Le bilan nominal vaut 510 t/an face à l’objectif de 500 t/an. Le calcul d’un tonnage annuel de plastique seul demanderait la part de plastique issue du tri. |
| Q3.2, Q3.4, Q3.5, Q3.7 | Deux estimations sont disponibles pour les panneaux. La production fixée pour les questions financières diffère du total calculé à partir du scénario. | Les puissances disponibles sont calculées avec le DT3. L’énergie photovoltaïque du DR2 reprend les 13 860 kW·h issus de la journée type de Q3.1. Le total de Q3.5 est de 70 896 kW·h. Les calculs à partir de Q3.7 utilisent les 72 MW·h expressément donnés sur la page 7. |
| Q3.9 | Le gain est calculé par transit. Le nombre annuel de transits équivalents est indéterminé et change la qualification. | L’économie est de 15 480 € par transit et l’investissement équivaut à 44,57 transits. La prolongation du profil sur 365 jours donne 2,56 ans, « Discutable ». À 300 jours équivalents par an, on obtient 3,12 ans, « Rejetée ». Le DT4 attribue ses 300 jours à la collecte et le second calcul est donc conditionnel. |
| QA.1, QA.2 | **Seuil incohérent entre les documents.** Le DTS1 indique 200 °C et le DRS1 imprime 250 °C pour la commande à 50 %. Le seuil de 600 °C concorde. | L’ordre des actions vient du DTS1. Le chronogramme suit les seuils du document réponse, 250 °C et 600 °C. Avec le premier seuil du DTS1, le premier saut se placerait plus tôt, au franchissement de 200 °C. |
| QB.4 à QB.7 | Le code maximal donne 1 638,3 °C. La suite prescrit 1 638 °C pour la lecture graphique. Le terme « précision » recouvre ici un pas de codage. | Valeur exacte du code en QB.4, température prescrite pour le tracé en QB.6. Validation limitée au modèle de conversion et à sa résolution de 0,1 °C. L’exactitude réelle dépend de l’étalonnage et des tolérances. |
| QC.2 | Le masque minimal déduit du nombre d’hôtes exige des adresses compatibles. L’adresse du contrôleur CEMS devient l’adresse réseau en /25. | Le /28 est optimal avec réadressage. En conservant les sept adresses du schéma, leur préfixe commun s’arrête à /25 et 192.168.110.128, déjà attribuée, deviendrait l’adresse réseau. Le /24 reste alors nécessaire. |
| QB.1, QC.8, QC.9 | Les deux captures se rapportent à des situations de mesure distinctes. | L’écran de supervision à pleine charge indique 800 °C. La réponse Modbus contient 6 461 dixièmes de degré, soit 646,1 °C. La conclusion de QC.9 porte sur cette dernière mesure. |

## Contrôles de livraison

Les tracés à remettre sur le DR1 et les DRS sont décrits dans les solutions. Les cases des documents réponses sont données dans l’ordre où elles apparaissent. Les résultats de calcul distinguent les valeurs exactes, les arrondis et les lectures graphiques.
