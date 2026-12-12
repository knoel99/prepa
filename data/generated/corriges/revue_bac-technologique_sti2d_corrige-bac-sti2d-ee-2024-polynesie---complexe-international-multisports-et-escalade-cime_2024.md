# Revue du corrigé — Bac technologique STI2D EE 2024 Polynésie — CIME

## Périmètre de la relecture

Le fichier `sujet.txt` demandé est le corrigé **24-2D2IDEEPO1C**, lu en entier, documents réponses compris (19 pages). Les calculs ont été repris à partir de l’énoncé **24-2D2IDEEPO1** disponible dans le même dépôt. Les deux PDF locaux ont permis de vérifier les éléments graphiques absents de l’extraction. Les pages citées ci-dessous sont celles imprimées sur les documents.

Les deux versions suivent les **42 repères** de la source. La partie commune compte 27 questions réparties entre les parties 1 à 5. La spécialité compte 15 questions réparties entre A, B et C. Les réponses complètent les documents DR1 à DR4, DR6, DRS1 et DRS2. Les tableaux numériques sont présentés en texte à chasse fixe pour préserver l’alignement des colonnes dans le lecteur. Les deux algorigrammes du DR5 sont transcrits en pseudo-code.

## Corrections qui changent une règle ou une conclusion

- **1.6 — Majeure, périmètre du bilan.** Les valeurs de 1 180 et 1 710 kWhep sont présentées comme des consommations par passager alors qu’elles concernent la délégation. Les deux versions distinguent l’énergie de la flotte, l’énergie par voyageur et les émissions directes. Les 1 409 g éq. CO₂ par km concernent un seul car. Deux cars sur 186 km émettent 524,148 kg éq. CO₂.

- **2.4 — Majeure, inégalité inversée.** La page 5 du corrigé donne à tort 2 comme borne supérieure du rapport entre la limite élastique et la contrainte. Il doit être au moins égal à 2. Les trois contraintes restent inférieures aux contraintes admissibles de 16, 147,5 et 30 MPa. La conclusion sur la compression est conservée.

- **A.8 — Majeure, bilan énergétique.** La page 16 déclare les deux motoréducteurs compatibles. Les deux références vérifient le couple minimal, mais le CCM 040 dépasse la puissance disponible. Le choix justifié après prise en compte du hacheur est le BL 040.

- **C.3 — Majeure, formule littérale.** La page 17 écrit un produit de la charge par l’intensité avant d’effectuer une division dans l’application numérique. Le quotient des Ah par les A donne des heures. Le résultat de 0,798 h est confirmé.

**Vérification du choix en A.8.** Sur 50 min, les batteries fournissent jusqu’à 1 680 Wh. Avec 90 % de rendement, il reste 1 512 Wh pour les deux moteurs. Le tableau compare les énergies du même côté du hacheur.

```text
Motoréducteurs  Besoin (Wh)  Marge (Wh)  Décision
Deux CCM 040          1 544         −32  Insuffisant
Deux BL 040         1 447,5       +64,5  Compatible
```

L’énoncé fixe également 900 W par moteur à partir de la question A.4, soit 750 Wh par moteur en 50 min. Ce seuil plus prudent aboutit au même choix. La décharge mesurée de 95 % intervient dans l’étude de recharge en C.

## Arrondis, conventions et précisions

- **1.2 et 1.3 — Arrondis intermédiaires.** Le van utilise 38,688 kWh, arrondis à 38,69 kWh au centième. Le corrigé emploie 38,68 kWh et 56,7 L, puis affiche 103,68 € et 215,46 €. En reportant 38,688 kWh et 56,73 L jusqu’au calcul final, on obtient 103,71 € pour les vans et 215,57 € pour les cars.

- **1.4 et 1.5 — Occupation et précision.** Les consommations par place se calculent à pleine occupation. Les deux cars transportent en réalité 91 personnes pour 122 places. Les valeurs arrondies du corrigé conduisent à environ 1 180 et 1 710 kWhep. Le calcul par véhicule donne 1 185,3 et 1 716,78 kWhep. Le classement est inchangé.

- **2.2 à 2.5 — Hypothèse de calcul.** L’énoncé ne fixe pas la valeur de la pesanteur. L’approximation de 10 N/kg et les masses non arrondies reproduisent les trois contraintes du DR1. Avec 9,81 N/kg, on obtient environ 0,214, 3,374 et 0,417 MPa dans l’ordre bois, acier, béton. L’ordre des marges mécaniques et le classement du DR2 sont conservés.

- **3.1 à 3.5 — Grandeurs et seuils.** Le besoin maximal est un débit de 54 100 m³/h. La consigne pour l’installation est de 60 000 m³/h. La vitesse se calcule sur un seul caisson. La finesse annoncée du filtre A7 ne garantit pas la capture de toutes les particules de taille inférieure à 10 µm.

- **4.2 et 4.5 — Conditionnement.** Le DR4 indique des équivalents de rouleaux. Les achats par terrain nécessitent 32, 52, 44 et 30 rouleaux entiers. La puissance porte sur le tracé posé. Les 4, 6, 5 et 3 blocs respectent aussi la limite de courant en répartissant la charge. Dépasser 400 W par bloc impose de changer de gamme.

- **A.3 à A.5 — Arrondis.** La durée exacte de 50 min donne 2 016 W côté batteries et 1 814,4 W côté moteurs. Les valeurs simulées donnent 930,58 W par moteur. Les approximations de 1 815 W et 930 W du corrigé n’affectent pas la conclusion sur le fauteuil initial.

- **A.6 et A.7 — Référence et durée.** Le CCM 40 du DTS4 est inscrit CCM 040 sur le DRS2. Pour 0,833 h, les énergies sont 771,69 et 723,46 Wh. Pour 50 min exactes, elles valent 772 et 723,75 Wh. Le corrigé indique 772 et 723,4 Wh. Les deux durées sont distinguées dans les tableaux.

- **B.3 — Écart graphique.** Le dessin de la page 17 du corrigé cote l’impulsion à un tiers de période. Le rapport calculé est 0,30. Le créneau à −24 V dure donc 0,30 ms et mesure 0,91 cm à l’échelle prescrite. Un tiers exact donnerait une moyenne de −8 V au lieu des −7,2 V recherchés.

- **C.4 — Portée de la conclusion.** À courant constant, les 47,88 min de recharge laissent 2,12 min sur un match avec prolongations. La durée réglementaire de 40 min est insuffisante. Le modèle ne précise pas le profil de courant en fin de charge.

## Figures et limites de la transcription

- **2.3 et 3.3.** La charge de 19 600 N est portée sur la figure 3 de l’énoncé, page 7. La correspondance de la colonne « Salle de sport » avec 4 m/s a été vérifiée sur le DT5, page 15.
- **4.2 à 4.4.** La consigne de 4.2 s’interrompt dans le corrigé. L’énoncé, page 10, et le DR4 précisent les colonnes à calculer. Le DT10, page 18, montre la résistance de rappel de 10 kΩ. Les cases du DR5 absentes du texte sont lisibles page 12 du corrigé et concordent avec le DT11 de l’énoncé.
- **5.3 à 5.5.** Le DT12 et le DT13, pages 20 et 21, permettent de contrôler les adresses et la lecture des octets source. La ligne « Passerelle Internet » présente dans le texte extrait du corrigé ne figure ni dans le tableau visible page 13 du corrigé ni dans le DR6 page 25 de l’énoncé. Ses trois « OUI » sont signalés à part. Le DT12 affiche une passerelle en 172.16.0.254/16, tandis que le rapport d’expertise précise l’absence de routage et des postes en /24. Ces indications ne suffisent pas à justifier les trois accès. Les neuf cases effectivement demandées sont déterminées.
- **A.1, A.3, A.4 et A.6.** Le DRS1, page 18 du corrigé, donne les quatre modules et les couples effort-flux. Les DTS1 à DTS3, pages 31 à 33 de l’énoncé, confirment les composants, les mesures et le couple requis de 22,4 N·m à 10 km/h.
- **B.3.** Le chronogramme est donné sous forme de schéma texte. Les durées et les dimensions chiffrées permettent de le reproduire à l’échelle indépendamment de la police d’affichage.

## Bilan de la revue

Les 42 questions sont traitées dans chaque version. Les résultats corrigés reposent sur les données des documents locaux. Les figures des PDF ont permis de compléter toutes les réponses demandées. La réserve sur l’accès à la passerelle concerne une ligne supplémentaire du texte extrait.
