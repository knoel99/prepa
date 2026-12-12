# Revue du corrigé — STI2D 2I2D · Architecture et construction · Polynésie 2026

## Documents et périmètre

Le fichier `sujet.txt` demandé contient les neuf pages des éléments de correction **26-2D2IDACPO1C**, y compris les DR1 et DR2 remplis. La relecture porte sur ces éléments et sur les deux versions rédigées. Elle couvre les **30 questions**, de 1.1 à 5.4 pour les 14 points communs, puis de A.1 à B.5 pour les 6 points d’architecture et construction.

L’énoncé correspondant **26-2D2IDACPO1**, ses consignes et ses annexes ont été consultés dans le dossier local `bac-technologique_sti2d_bac-sti2d-2i2d---2026---ac---station-hydro-eolienne-de-lile-del-hierro---polynesie_2026`. Les pages citées ci-dessous suivent la pagination imprimée de l’épreuve. Lorsqu’un résultat du corrigé fourni contredit les données, les deux versions reprennent les données de l’énoncé et explicitent le calcul.

## Écarts qui modifient une réponse

| Question | Gravité et nature | Constat et correction retenue |
|---|---|---|
| Q3.3 | Majeure, conversion de masse | Le corrigé attribue 41 t à l’éolien. Les 31 845 MWh du DT5 correspondent à 31 845 000 kWh. À 13 g éq. CO₂/kWh (DT6), cela donne 413,985 t. Les 31 832 MWh au diesel donnent 30 431,392 t. Le total corrigé est **30 845,377 t éq. CO₂**, contre 30 471 t indiquées. |
| Q3.4 | Majeure, propagation de l’écart de Q3.3 | À production identique, les 63 677 MWh au diesel seul auraient émis 60 875,212 t éq. CO₂. Le gain est **30 029,835 t éq. CO₂**, contre 30 404 t indiquées. Le produit de 31 845 MWh par la différence d’intensité de 0,943 t/MWh confirme ce gain. Le seuil de 17 500 t est dépassé. |
| Q4.1 | Majeure, projection du poids | La pente de 5 % donne un angle d’environ 2,8624°. Sans arrondir l’angle avant le calcul du sinus, la composante résistante vaut **734,8 N** et la traction **968,3 N**. Les valeurs de 770 N et 1 003,5 N du corrigé ne résultent pas des données du DT7. |
| Q4.2 | Mineure, donnée de reprise | La page 7 impose une force de **1 000 N**. Le calcul avec 1 003,5 N du corrigé est remplacé par celui avec la force imposée. On obtient 11,11 kW aux roues et 13,89 kW électriques. |
| Q4.3 | Majeure, donnée mesurée et bilan | La puissance mesurée est 14 kW. Le corrigé réutilise 13 937,5 W et affiche une soustraction de 8,57 kWh alors que ses deux trajets arrondis totalisent 9,57 kWh. Avec la mesure de l’énoncé, l’aller consomme environ 5,83 kWh et le retour 3,79 kWh. Leur somme avant arrondi est 9,625 kWh. Sur les 32,8 kWh utilisables, **23,175 kWh** restent mobilisables. |
| Q5.1 | Mineure, attribution d’interface | Le DT8 rattache `172.16.32.25/20` au **réseau exploitant**. L’étiquette « Installateur » du corrigé est erronée. Le calcul du masque est traité en Q5.2 comme le demande l’énoncé. |
| Q5.2 | Majeure, bornes du sous-réseau | Les bornes hautes en `172.16.32.254` et `172.16.32.255` correspondraient à un préfixe `/24`. Le masque `255.255.240.0` laisse quatre bits libres dans le troisième octet. La première machine est `172.16.32.1`, la dernière **`172.16.47.254`** et la diffusion **`172.16.47.255`**. Les 4 094 adresses d’hôte de Q5.3 sont cohérentes avec cet intervalle. |
| QA.1 et QA.3 | Mineure, sens des inégalités | Le DTS1 demande un affaiblissement **strictement supérieur à 50 dB**. Le corrigé inclut l’égalité. En thermique, 0,348 est légèrement inférieur à 0,36. Les deux conclusions de conformité restent valables. |
| QA.5 | Mineure, masse utilisée | La page 19 fixe **700 kg/m²** après le calcul de 691,5 kg/m² en A.4. La loi du DTS3 donne 63,88 dB, arrondis à 63,9 dB. Avec les 691,5 kg/m² affichés dans le calcul source, l’arrondi serait 63,8 dB. |
| QB.5 | Majeure, remède proposé | Le rejet de l’IPE 140 en S275 est justifié. La suggestion de conserver la section en passant au seul S355 est insuffisante. Pour la semelle de 6,9 mm du DTS7, le DTS8 donne 355 MPa, en dessous des 364 MPa calculés. Les deux versions expliquent l’intérêt d’augmenter le module de résistance de la section. |

## Incohérence du chargement en B.3 et B.4

**Écart majeur entre le texte et la simulation.** La page 20 fixe une nouvelle charge de 13 000 N/m après B.2. Le DTS6 porte la mention ELU, mais son premier diagramme indique des efforts d’appui de 22 500 N en valeur absolue. Ils équilibrent une charge de 45 000 N sur 5 m, soit 9 000 N/m.

| Origine de la charge | Charge par poutre | Conséquence |
|---|---:|---|
| Poids de la machine partagé entre deux poutres en B.1 | 9 000 N/m | Le moment théorique de 28 125 N·m concorde avec la lecture de 28 130 N·m à la précision de l’affichage du DTS6. |
| Pondération des seules charges permanentes en B.1 | 12 150 N/m | C’est la valeur à rendre pour la seconde demande de B.1. |
| Hypothèse annoncée après B.2 | 13 000 N/m | Le moment théorique est de 40 625 N·m et la contrainte de l’IPE 140 atteint environ 526 MPa. |

B.3 demande explicitement une **lecture de simulation**. Les deux versions privilégient donc **28 130 N·m à mi-portée**, puis **364 MPa** pour la contrainte correspondante en B.4. Le calcul avec 13 000 N/m est distingué de cette lecture. Dans les deux cas, la limite élastique de 275 MPa est dépassée. Le dossier ne permet pas d’attribuer l’écart à une cause précise.

La suggestion de prendre un profilé supérieur à l’IPE 160 dépend elle aussi du chargement. Pour le moment de 40 625 N·m, la division par la limite de 275 MPa donne un module de résistance minimal d’environ 147,7 cm³. Le DTS7 indique 146 cm³ pour l’IPE 180 et 194 cm³ pour l’IPE 200. Seul le second des deux satisfait ce contrôle de contrainte avec la charge annoncée. Cette comparaison se limite à la flexion étudiée dans le sujet.

## Figures et autres contrôles

- **Q1.1 à Q2.5.** Les DT1 à DT3, pages 10 à 12, donnent les seuils, les deux volumes, les altitudes et les longueurs mesurées. L’estimation de 360 714 m³ dépend de l’approximation rectangulaire. Le réservoir inférieur de 150 000 m³ limite le turbinage. En Q2.2, l’extraction a aplati la puissance de dix des joules. Le calcul restitue 971 190 000 000 J, soit 269,775 MWh. Le DR1 a été vérifié sur la page 5 du PDF de correction.
- **Q3.1 et Q3.2.** Le DT4, page 13, permet de distinguer les deux années. Les mois extrêmes de 2023 sont précisés sans attribuer de valeur exacte aux points de la courbe. Les valeurs de 2024 viennent du DT5. Les rapports du DR2 donnent 80,26 %, 42,13 % et 50,01 %, compatibles avec les arrondis à l’unité du corrigé.
- **Q2.4 et Q4.4.** La partie 4 évoque successivement un passage de deux à quatre jours puis une autonomie initiale de trois jours. La demande chiffrée porte dans les deux cas sur **deux jours supplémentaires**. Elle impose 5,2 MW, 11 000 habitants et 23 kWh par voiture. Les 10 853 voitures sont un minimum théorique. Le nombre d’habitants permet de juger la plausibilité de la solution sans connaître l’effectif réel du parc.
- **Q5.4.** Le DT9, page 15, donne une droite passant par l’origine et par le point de code 200 à 100 °C. Le code 103 correspond à 51,5 °C, compatible avec les 52 °C arrondis de la correction.
- **QA.1 à QB.5.** Le texte extrait dédouble des symboles et dégrade la formule de flexion. Les DTS1 à DTS8, pages 21 à 28, permettent de retrouver les seuils, la loi de masse, la disposition des appuis et les caractéristiques du profilé. Le moment quadratique de 541 cm⁴ vaut 0,00000541 m⁴. La contrainte est calculée avec la demi-hauteur de 70 mm.

Les figures utiles sont lisibles dans les PDF locaux. Les limites restantes tiennent à la précision des relevés graphiques, à l’approximation de la forme du réservoir et à la divergence de chargement du DTS6.
