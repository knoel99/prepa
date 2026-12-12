# BTS CIM — e4 bts cim juin 2021 · Revue

## Source et portée

Les deux corrigés couvrent **Q1 à Q25**, dans l’ordre du document 21-CDE4CP-ME1C. Le fichier `data/sources/annales/bts_cim_e4-bts-cim-juin_2021/sujet.txt` a été lu en entier. La couverture porte la mention « CORRECTION » et la deuxième page propose un barème sur 60 points. Le fichier présente des éléments de correction, avec des questions parfois abrégées. La revue porte sur ces éléments et sur les deux rédactions qui en sont issues.

Le `sujet.pdf` du même dossier contient les huit pages correspondantes. La lecture des figures de ce PDF a permis de restituer les données perdues lors de l’extraction du texte. Les titres thématiques et le découpage horaire du guide sont des choix de rédaction.

## Écarts examinés et corrections

- **Q1 · Arrondi du seuil, incidence mineure.** L’angle est d’une minute d’arc, avec une demi-ouverture de 1/120 de degré. Le calcul sans arrondi intermédiaire donne 0,08726646 mm et 291,0626 dpi. Les 291 dpi de la source conviennent pour annoncer le seuil approché. Pour une résolution spécifiée en nombre entier garantissant le dépassement du seuil, le minimum est 292 dpi. La validation de 300 dpi en Q2 est inchangée.
- **Q3 à Q6 · Précision numérique, incidence mineure.** Le calcul direct donne 0,0846667 mm par ligne puis 0,00855219 rad pour un rayon de 9,9 mm. Le quotient des angles arrondis donne 0,2723 contre 0,2722 à partir des données initiales. Les deux calculs donnent le facteur de réduction 3,67. La convention retenue en Q6 est une ligne par pas entier. Q11 traite séparément la subdivision électronique du pas.
- **Q14 · Information manquante, portée limitée.** Le document donne `SLEEP` à 1. La table de vérité et le contexte complet de la commande manquent. Les deux versions indiquent NL1 et explicitent la dépendance de la fonction de veille à la polarité de l’entrée.
- **Q17 · Justification thermique, incidence importante.** La conclusion de la source suppose une ambiance compatible avec la dissipation de 1,32 W. La figure 11 de DT17 indique 65 °C/W entre jonction et air et 150 °C au maximum pour la jonction. L’élévation calculée de 85,8 °C laisse une température ambiante limite de 64,2 °C sans dissipateur. Le trait rouge du graphique est trop épais pour donner une intersection précise. Les valeurs inscrites sur la figure permettent le calcul. La température ambiante maximale de l’appareil reste inconnue. Les 25 °C utilisés dans le guide illustrent uniquement le calcul.
- **Q21 à Q23 · Renvoi incomplet, incidence mineure.** La mention « Qxx » et la réserve « durée à confirmer » subsistent en page 7. Q21 permet de calculer la levée en 0,30678 s. La valeur de 0,2 s pour la phase $T_5$ provient de la somme numérique de Q22. Aucun calcul séparé de cette durée n’est fourni. Avec la levée arrondie à 0,307 s, on obtient 19,535 s par carte. Sans cet arrondi, on obtient environ 19,534 s. Les deux résultats correspondent à environ 184 cartes par heure et dépassent l’objectif de 180. Q22 vérifie la durée admissible et Q23 la cadence.

## Figures et limites de vérification

- **Q12 et Q13, page 5.** L’organigramme manque dans le texte. Le PDF confirme l’initialisation de `LATCH` et `STROBE` à 1, de `CLOCK` et du compteur à 0. Les deux tests stricts « supérieur à 289 » et « supérieur à 673 » donnent 290 pixels sur `DATA IN 2` puis 384 sur `DATA IN 1`. Le pseudo-code conserve les attentes de 20 ns et 10 ns dans la boucle, puis de 70 ns, 50 ns et 2 ms en sortie. Les temporisations de la tête et les durées du cycle de la carte ont des échelles différentes.
- **Q8 à Q11, Q15 et Q18 à Q20.** Les fiches complètes, le tracé de simulation de la came et les courbes du moteur ne figurent pas dans les huit pages. Les caractéristiques et les lectures sont celles indiquées dans le document. Le calcul du couple requis est vérifiable indépendamment. Son appartenance à la zone de fonctionnement continu et la lecture de 4 700 tr/min au couple moyen de 3,5 N·mm reposent sur les indications de la page 6.
- **Q24, page 7.** Le schéma absent du texte est lisible dans le PDF. Les bornes 1 et 2 correspondent à la diode, les bornes 4 et 3 au collecteur et à l’émetteur. Le rappel de PD3 au +5 V passe par R25 de 12 kΩ. Le dessin ne chiffre pas R24. Les états logiques sont reliés à l’éclairement, sans présumer de la position de la carte.
- **Q25, page 8.** La figure situe le frein sur R1, du côté du ruban neuf T1. Le patin guidé, la butée et la précharge par ressort constituent une proposition de réalisation du frein à friction. Le document accepte plusieurs principes. Il ne donne ni effort de serrage ni coefficient de frottement permettant de chiffrer le couple de freinage.

## Contrôles croisés

La pondération de Q7 donne 13, 26 et 20 points pour S1, S2 et S3. Pour le relevage, la réduction de 96,125 et le rendement de 0,576 conduisent à 5,60 N·mm au moteur pour 310 N·mm à la came. La vitesse de came de 48,89 tr/min donne le même temps de quart de tour que le calcul avec 5,12 rad/s.

Chaque version comporte 25 solutions. Les 35 indications du guide précèdent les solutions correspondantes. Le rendu local conserve les colonnes des tableaux et les schémas en texte à chasse fixe. Les formules des deux versions ont été vérifiées avec KaTeX.
