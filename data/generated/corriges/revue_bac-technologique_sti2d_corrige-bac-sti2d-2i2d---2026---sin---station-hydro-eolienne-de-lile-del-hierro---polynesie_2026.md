# Revue du corrigé — Bac technologique STI2D, 2I2D SIN, El Hierro, Polynésie 2026

## Périmètre et sources

Le fichier `sujet.txt` du dossier demandé contient les **éléments de correction 26-2D2IDSINPO1C**. Ses 14 pages ont été lues en entier et confrontées au PDF du même dossier. Les questions, les données imposées et les documents techniques proviennent également de l’énoncé correspondant **26-2D2IDSINPO1**, présent dans le dépôt sous `data/sources/annales/bac-technologique_sti2d_bac-sti2d-2i2d---2026---sin---station-hydro-eolienne-de-lile-del-hierro---polynesie_2026/`. Les pages indiquées ci-dessous suivent la pagination imprimée de l’énoncé.

Les deux versions traitent **32 questions distinctes** dans l’ordre du sujet, dont 20 communes et 12 spécifiques. Les rappels de QA.2, QA.3 et QA.4 sur le DRS1 correspondent aux mêmes questions. Les renvois aux deux DR et aux cinq DRS sont remplacés par les réponses à reporter. Aucune question n’est laissée sans traitement.

## Écarts qui modifient les réponses

| Question | Gravité et nature | Vérification et correction retenue |
|---|---|---|
| Q3.3 | Majeure, conversion et somme | Le corrigé fourni donne 41 t pour l’éolien et 30 471 t au total. Le DT5 (p. 13) donne 31 845 MWh éoliens. À 13 g de CO₂e/kWh (DT6, p. 14), ils représentent **413,985 t**. Les 31 832 MWh diesel représentent 30 431,392 t. La somme atteint **30 845,377 t de CO₂e**. |
| Q3.4 | Majeure, report de Q3.3 | Le scénario entièrement diesel représente 60 875,212 t pour 63 677 MWh. L’écart calculé est de **30 029,835 t**. Les 30 404 t du corrigé fourni proviennent de son total sous-évalué. La réduction dépasse toujours les 17 500 t de l’exigence 1.1.1. |
| Q4.1 | Majeure, arrondi de l’angle | Le DT7 donne 1 500 kg et une pente de 5 %. Les 770 N du corrigé sont compatibles avec un angle arrondi à 3° avant le sinus. En gardant l’arctangente de 0,05, on trouve **734,83 N**, puis **968,33 N** avec les deux résistances. |
| Q4.2 | Majeure, donnée de calcul | L’énoncé (p. 7) fixe la force à **1 000 N**. Le corrigé fourni réutilise 1 003,5 N. Avec la valeur imposée, 40 km/h et un rendement de 80 %, les puissances sont **11,11 kW** aux roues et **13,89 kW** absorbés. |
| Q4.3 | Majeure, donnée mesurée et soustraction | La mesure de **14 kW** pendant 25 min prime sur la puissance calculée précédemment. Le corrigé fourni emploie 13 937,5 W, puis écrit 8,57 kWh pour deux trajets de 5,80 et 3,77 kWh, dont la somme serait 9,57 kWh. Avec les données prescrites, les trajets absorbent 9,625 kWh et il reste **23,175 kWh** mobilisables. |
| Q5.1 | Mineure, libellé du réseau | Le DT8 (p. 15) rattache **`172.16.32.25/20`** au réseau exploitant. Le corrigé fourni écrit « Installateur ». L’interface installateur est `172.16.16.42/20`. La justification du masque relève de Q5.2 dans l’énoncé. |
| Q5.2 | Majeure, bornes du sous-réseau | Les deux adresses de fin proposées, `172.16.32.254` et `172.16.32.255`, supposent que seul le quatrième octet varie. Le préfixe `/20` laisse aussi quatre bits libres dans le troisième. La dernière machine est **`172.16.47.254`** et la diffusion **`172.16.47.255`**. La première machine et les 4 094 adresses utilisables de Q5.3 restent cohérentes. |

## Lectures graphiques et conventions

- **Q1.1 à Q1.3 et Q2.1 à Q2.3.** Les figures absentes du texte sont lisibles dans les DT1 à DT3 (p. 10 à 12) et le DR1 (p. 16). Les deux mesures du DT3 sont 264,19 m et 113,78 m. Le volume est une estimation sous l’hypothèse rectangulaire demandée. En Q2.2, l’exposant de la puissance de dix disparaît dans le texte extrait. Le produit complet vaut 971 190 000 000 J, soit 269,775 MWh.
- **Q2.4 et Q4.4.** Les 42 GWh annuels et les 230 MWh donnent environ deux jours de consommation moyenne. La partie 4 annonce un passage de deux à quatre jours (p. 7), puis évoque trois jours initiaux (p. 8). Cette incohérence ne modifie pas le supplément explicite de **48 h à 5,2 MW**. La population de 11 000 habitants et les 23 kWh par voiture sont les données locales de Q4.4. L’arrondi du quotient à l’entier supérieur donne **10 853 véhicules**.
- **Q3.1 et Q3.2.** Le DT4 permet de lire les mois extrêmes en 2023, sans précision suffisante pour en donner des productions exactes. Les réponses distinguent chaque année et l’ensemble des deux années. Pour 2024, les nombres sont ceux du DT5. Les parts du DR2, affichées au dixième, donnent bien 80 %, 42 % et 50 % à l’unité.
- **Q5.4.** La caractéristique du DT9 passe par l’origine et par le point de code 200 à 100 °C. Le code 103 correspond à 51,5 °C, compatible avec les 52 °C lus graphiquement.
- **QA.2 à QA.4.** Le texte extrait dégrade les fractions et perd les flèches. La figure de la page 19 et le DRS1 corrigé (p. 10 du document de correction) donnent les sens des trajets. Le passage des microsecondes aux secondes est explicité. L’arrondi à 7 et 12 sert au dessin seul. La flèche va vers le sud-ouest, au 240°. Le vent vient du **060° par rapport au nord**. Le corrigé fourni accepte aussi 30°, angle complémentaire indiqué par rapport à l’ouest. Les deux angles sont distingués.
- **QA.5 à QA.7.** La capture de la page 19 donne `31128` dans le champ `DDVV3`. Le DRS2 et le DRS3 sont lisibles dans les PDF (p. 29 et 30 du sujet, p. 11 et 12 du corrigé). L’arctangente du DRS2 est utilisée en degrés pour les composantes positives du cas étudié, avec arrondi au degré. Le DRS3 lit des valeurs déjà calculées, repérées par `SPD:` et `DIR:`. Il ne décode pas la trame CIBus brute. Les numéros des six lignes renvoient au document à compléter.
- **QB.2 à QB.5.** Plusieurs renvois du corrigé fourni sont décalés. Les références retenues sont DTS4 pour QA.6, DTS5 pour QB.2, DTS6 pour QB.3 et DRS5 pour QB.5. Pour la tour, le choix entre RS-422 et RS-485 repose sur le seul critère du nombre de récepteurs du DTS5. Les trois lignes du DRS5 sont restituées dans l’ordre.

## Réserve sur la carte de communication

**QB.3 — Limite documentaire importante.** Le corrigé désigne la **PCM-3680/I**. L’en-tête du DTS6 (p. 27) rassemble CAN et RS-422/485. La rubrique de commande distingue la PCM-3680 à quatre ports RS-422/485 et la PCM-3680I à deux ports CAN. Le tableau de caractéristiques mentionne deux ports. Ces indications permettent de retrouver la famille attendue, sans établir qu’une même référence gère simultanément les deux lignes Modbus et la liaison CAN. Cette réserve figure dans les deux solutions.

## Contrôles de cohérence

Les douze lignes du DT5 redonnent 31 832 MWh diesel et 31 845 MWh éoliens. Le gain carbone se retrouve en appliquant aux seuls 31 845 MWh éoliens la différence d’intensité de 0,943 t de CO₂e/MWh. Pour le V2G, 10 852 voitures fournissent 249 596 kWh, soit 4 kWh de moins que le besoin. Pour l’anémomètre, le calcul avant arrondi donne 6,9014 et 11,9499 m/s, puis 13,7997 m/s et 59,992°.

Les deux versions du programme Arduino contiennent les six compléments attendus du DRS3. Leur syntaxe C++ a été vérifiée avec des déclarations minimales des interfaces Arduino, sans compilation avec les bibliothèques de la carte ni essai matériel.
