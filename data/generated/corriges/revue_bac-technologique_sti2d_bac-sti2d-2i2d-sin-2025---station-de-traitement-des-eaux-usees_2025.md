# Bac technologique STI2D — Bac STI2D 2I2D SIN 2025 - Station de traitement des eaux usées 2025 · Revue

## Périmètre

La revue porte sur les deux corrigés rédigés pour l’épreuve 25-2D2IDSINME3 du 10 septembre 2025. Les 35 pages numérotées de `sujet.txt` ont été lues dans leur intégralité. Les données graphiques manquantes dans l’extraction ont été relevées sur le `sujet.pdf` présent dans le même dossier. Les repères de pages ci-dessous suivent la numérotation imprimée du sujet.

## Limites de l’extraction texte

| Questions | Document local et limite du texte | Vérification et réponse déductible |
| --- | --- | --- |
| Q1.1 | DT1, p. 10. Les barres et la ligne nominale disparaissent. | La figure confirme que la charge entrante dépasse la charge nominale de 2006 à 2010. Les corrigés utilisent leur position relative. |
| Q1.2 | DT2 et DT3, p. 10–11. Le diagramme est incomplet et la légende du plan disparaît. | Les quatre exigences ont été rapprochées des indices du plan. La proximité des voies et l’écart aux habitations sont lus qualitativement. |
| Q2.1 | DT5, p. 12. Les flèches, la légende et presque tous les libellés des deux synoptiques manquent. | Le sens des traits pleins à la frontière de chaque station donne les entrées et les sorties d’énergie. Le chauffage du digesteur est un transfert interne. |
| Q3.1–Q3.3 | DT6, p. 13. L’adresse binaire est présente dans le texte. La plage Wi-Fi apparaît seulement sur le schéma. | La plage de 172.16.50.0 à 172.16.50.255 est lue sur le PDF. La proposition d’adresse et le décompte des 256 adresses utilisent le masque /16 de l’énoncé. |
| Q4.1, Q4.3 | DR3 et DT7, p. 18 et 14. L’emplacement des étiquettes et les opérateurs de la formule sont perdus. | La chaîne confirme la conversion au moteur. Le DT7 confirme le produit de la masse volumique, du volume, du rayon et du carré de la vitesse angulaire. |
| Q5.3–Q5.4 | DT8, p. 15. Les cotes de la dalle sont absentes du texte. | La vue de dessus donne 4,00 m et 2,50 m. La comparaison porte sur la contrainte moyenne de compression du sol sous cette emprise. |
| QA.1–QA.2 | DRS1 et DTS2, p. 31 et 26. Le tracé des flux et la caractéristique de la PT100 disparaissent. | Les points de mesure sont repérés sur le DRS1. La résistance de F2 se lit aux extrémités de la caractéristique, à environ 80 Ω et 255 Ω. Ces bornes sont des lectures graphiques. |
| QA.3 | DTS3 et DRS3, p. 27 et 32. Les courbes sont absentes du texte. | La comparaison des axes de tension fixe l’ordre des relevés pour l’amplification. La disparition des fluctuations rapides après le filtre permet de l’identifier. La mention « voir DTS2 » du DRS3 renvoie en pratique aux relevés du DTS3. |
| QA.4–QA.6, QB.1 | DTS2 et DTS4, p. 26–27. Les fractions sont fragmentées et les seuils du diagramme sont absents. | Le PDF confirme le dénominateur du quantum et la relation de résolution. Les critères lus sont une résolution de 0,02 °C, un temps de réponse inférieur à 30 s et un débit strictement supérieur à 10 kbit/s. |
| QB.2 | DRS4, p. 32. Les positions des commutateurs sont incomplètes dans le texte. | Les DIP sont disposés du poids 1 au poids 64 et le sélecteur matériel est en position basse. Le report est donné avec les poids, ce qui fixe le sens de lecture. |
| QB.4–QB.5 | DTS8 et DRS5, p. 29 et 33. L’extrait de la table des caractères et la trame manquent. | La séquence du champ source est écrite dans l’ordre d’émission, avec parité paire. Les octets de données sont relevés dans le sens de la flèche de continuation. Le DTS8 associe `0xB0` au symbole degré. |
| QC.1–QC.2 | DTS9 et DRS6–DRS7, p. 30 et 34–35. Le diagramme numéroté et l’extrait complet du code manquent. | La lecture du diagramme donne les messages 2 à 4 pour la lecture et le calcul, puis 5 à 8 pour les tests, puis 9 pour l’écriture. Le DRS7 place `alarm_Tinf` à l’indice 1 et confirme le test strict. Le nom `check_alarms()` suit le code du sujet. |

## Vérifications et conventions

- **Q2.2–Q2.4.** Les deux totaux sont calculés sur les cinq postes du DR2. Le signe du crédit de biogaz est déjà imprimé dans la case de la Q2.3. La baisse relative est calculée sur le total du type 1.
- **Q4.2–Q4.4.** Le régime de 2 600 tr/min donne environ 272 rad/s. La force est ensuite calculée avec les 300 rad/s imposés pour la suite. La comparaison utilise la force sur l’eau donnée par l’énoncé.
- **Q5.1–Q5.4.** Le modèle emploie un cylindre creux et une répartition uniforme du poids du fût équipé sur les quatre cornières. Pour la compression du sol, le poids de 200 000 N comprend la dalle. La conclusion d’implantation porte sur ce critère de compression.
- **QA.4–QA.5.** Le quantum calculé vaut environ 0,153 mV. La résolution de 0,0144 °C s’obtient avec 0,16 mV, valeur explicitement imposée pour la suite.
- **QB.1–QB.3.** La comparaison des bus reprend 31,2 kbit/s dans le tableau DTS5. Le temps d’un bit et celui de la trame sont calculés à partir des 31,25 kbit/s du DTS6 et incluent les bits de service dans la durée de l’octet.
- **QC.2–QC.4.** À 35,1 °C, l’alarme basse est à 0, conformément à l’inégalité stricte. Le stockage des relevés utilise la période de 5 min et la convention décimale pour le Mo. Les 27,648 Mo représentent le volume des relevés pour 30 jours. La validation du stockage réel demanderait de connaître la capacité disponible du serveur.

## Contrôle des livrables

Les deux corrigés couvrent les 19 questions de la partie commune et les 16 questions de la partie spécifique, dans l’ordre du sujet. Les réponses numériques, les valeurs à reporter dans les documents-réponses et les conclusions sont concordantes. Le guidé ajoute des indications avant chaque solution et des rappels sur les méthodes réutilisables.
