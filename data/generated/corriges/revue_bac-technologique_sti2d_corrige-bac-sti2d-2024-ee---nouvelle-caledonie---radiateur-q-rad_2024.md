# Bac technologique STI2D — Corrigé — Bac STI2D 2024 EE - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Revue

## Périmètre de la relecture

Le `sujet.txt` demandé contient les **13 pages du corrigé de référence 24-2D2IDEENC1C**. Les renvois aux documents réponses y remplacent plusieurs réponses rédigées. La relecture a porté sur tout ce texte, y compris les documents réponses. Le PDF associé a permis de rétablir les flèches, les paliers et les conditions de transition.

L’énoncé **24-2D2IDEENC1** et ses annexes, conservés dans le répertoire local `bac-technologique_sti2d_bac-sti2d-2024-ee---nouvelle-caledonie---radiateur-q-rad_2024`, ont servi à vérifier les consignes, les données des constructeurs et les courbes. Les pages citées ci-dessous suivent la numérotation imprimée. Il s’agit d’une rédaction à partir de ces documents, sans copie de candidat distincte à noter.

Les deux versions couvrent **29 questions sur 29**. La partie commune en compte 16 et la partie spécifique 13, réparties en 3, 4, 2 et 4 questions pour A, B, C et D. Les cinq documents réponses communs et les trois documents réponses spécifiques sont traités au fil des questions.

## Écarts relevés et corrections retenues

La gravité est majeure lorsque l’écart modifie un choix technique, une condition de fonctionnement ou sa justification. Les différences de lecture et d’arrondi sans effet sur le choix sont classées comme mineures.

| Question | Problème dans la source | Gravité | Correction retenue |
|---|---|---|---|
| Q1.2 | Le DR1.1 de l’énoncé évoque des économies d’énergie. Le corrigé compare la dépense de l’occupant. | Mineure | Le gain financier tient au remboursement. Les seules puissances maximales ne permettent pas de chiffrer une économie en kWh. |
| Q2.4 et Q2.5 | La dernière ligne du tableau de la page 5 peut laisser croire que le régime minimal exige que la pièce soit déjà trop chaude. | Majeure | Le DR1.4 corrigé et les valeurs de 6 h 15 et 8 h confirment une dernière branche couvrant tout écart inférieur ou égal à 0,5 °C, y compris les écarts positifs faibles. |
| Q2.6 | Les moyennes de 425 W et de 10 kWh par jour n’impliquent pas exactement le même temps de marche. | Mineure | Pour 2 125 kWh, la moyenne journalière conduit à 212,5 jours. Les 5 000 h en continu donnent 208 jours et 8 h à 10,2 kWh par jour. |
| Q2.7 et QA.1 | Le réseau indiqué est `192.168.23.0/24`, la trame commence par `C0 A8 00 16`. Les deux parties étudient en outre des effectifs différents. | Mineure | La source décodée est `192.168.0.22`. La vérification des 254 adresses concerne les 240 radiateurs de la question commune. Les logements de la partie spécifique donnent 312 radiateurs et 7 commutateurs. |
| Q2.8 | Le corrigé abrège le compteur à deux octets. | Mineure | Le bloc `07 04` annonce quatre octets de données, `00 00 07 62`. La valeur reste 1 890 impulsions, soit 6,3 kWh et un gain de 37 %. |
| QA.2 | Le DRS2.1 corrigé affiche 6 627 W utiles et 417 W rejetés. Il manque 1 W au bilan affiché. | Mineure | Les rendements appliqués avant tout arrondi donnent 6 627,83 W utiles et 417,17 W rejetés, pour 7 045 W absorbés. |
| QA.3 | Le décompte des points et celui des intervalles peuvent différer d’une unité. | Mineure | Sur 3 000 s, 50 000 pas donnent 60 ms. En incluant les deux extrémités dans les 50 000 points, 49 999 pas donnent environ 60,0012 ms. |
| QB.2 et QB.3 | Le choix initial de 8 kW convient aux 7 097,2 W calculés avec marge. Le corrigé le conserve implicitement après réévaluation de la puissance utile à 8 050 W. | Majeure | Pour cette dernière charge, retenir le calibre 10 kW du DTS2.3. Augmenter la capacité des batteries ne relève pas la puissance nominale de l’onduleur. |
| QB.3 | La capacité nécessaire est tronquée à 2 184 VAh. | Mineure | La valeur calculée est 2 184,65 VAh, soit environ 2 185 VAh. L’option `SRT192BP2 1` de 3 610 VAh reste le premier choix suffisant au sens du DTS2.3. |
| QB.4 | Le corrigé donne 2 €/Wh pour le plomb-acide. | Majeure | Le tableau du DTS2.4, page 27, indique 0,2 €/Wh et 0,8 €/W. L’écart d’un facteur dix change la comparaison économique. |
| QC.1 et QC.2 | La case de retour à l’arrêt du DRS2.2 corrigé montre les deux boutons d’arrêt à 1. L’expression de C.2 emploie un OU. | Majeure | La combinaison dessinée est un cas possible. Le bouton d’arrêt normal ou l’arrêt d’urgence suffit à lui seul, avec priorité sur la marche. |
| QD.3 | Le corrigé qualifie le gain intégral du réglage n° 2 de plus faible que celui du n° 3. | Majeure | La page 23 et le DTS2.6 donnent respectivement 0,01 et 0,001. Le n° 2 passe sous la consigne puis remonte. Le n° 3 rejoint 22 °C et s’y maintient. |
| QD.4 | La page 19 annonce le secours des seuls commutateurs, alors que le schéma de la page 18 et la liste de QB.2 incluent d’autres appareils. | Majeure | Le dimensionnement suit la liste explicite de QB.2. La sauvegarde suppose que le serveur et les liaisons restent alimentés, avec une température acceptable pendant la coupure. |

## Incertitudes et limites de lecture

- **Q1.3 à Q1.5.** Les départs des quatre traits du DR1.2 sont identifiables sur le PDF du corrigé, page 5. Le classement de l’innovation dépend du périmètre retenu. Les deux qualifications admises par la source sont argumentées.
- **Q2.2 et Q2.3.** Le champ `coef_cond` est prérempli. L’énoncé ne demande que les dimensions, dont 0,04 m pour une vitre. Le DT1.7 montre une consigne proche de 19 °C alors que la mise en situation vise 19,5 °C. Les courbes permettent de juger le suivi de la consigne représentée, sans garantir 19,5 °C à toute heure.
- **Q2.5.** Le texte extrait ne restitue pas le tracé du DR1.5. Les neuf relevés proviennent du tableau corrigé. Le palier à 80 % entre environ 7 h 20 et 7 h 45 est visible sur le PDF, page 7. L’heure de franchissement est une lecture graphique. Le dernier trait s’interrompt avant 11 h. Le prolongement à 40 % suppose la consigne de 16,5 °C maintenue.
- **Q2.9 et Q2.10.** Les contours des domaines du diagramme d’Ashby sont peu lisibles, en particulier près de 10 €/kg. Les trois familles sont nommées dans le corrigé fourni. Aucun prix ni aucune conductivité précise n’ont été attribués à un alliage. Les empreintes sont recalculées avec le DT1.10 pour 2,5 dm³.
- **QA.3 et QD.4.** Le DTS2.1 utilise une hypothèse de 500 W de pertes. Le franchissement des 40 °C vers 700 s est approximatif. Cette simulation commence vers 36 °C et ne décrit pas une coupure de 15 min à partir de 22 °C avec arrêt des auxiliaires de refroidissement.
- **QB.3.** Le calcul en VAh suit le modèle simplifié de la page 26. Il établit une capacité théorique. L’extrait ne fournit pas de courbe d’autonomie à la charge réelle permettant de certifier une durée en exploitation.
- **QC.1 et QD.2.** Le graphe corrigé emploie une inégalité stricte au seuil supérieur du rafraîchisseur. Le descriptif de la page 22 annonce l’autorisation de la régulation dès 27 °C. La réponse au graphe conserve ses tests stricts. La consigne de régulation de 22 °C est distincte de ce seuil.
- **QD.1 et QD.3.** La pente de la sonde est une approximation affine de la courbe. Les temps de réponse sont lus sur le DTS2.6. La remontée de température observée avec le n° 2 suffit à l’écarter pour cet essai, sans démontrer une instabilité générale du régulateur.
