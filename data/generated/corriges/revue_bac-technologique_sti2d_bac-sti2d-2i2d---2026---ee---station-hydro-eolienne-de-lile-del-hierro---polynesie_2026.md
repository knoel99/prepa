# Revue — Bac technologique STI2D — Bac STI2D-2I2D - 2026 - EE - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026

## Périmètre de la relecture

La relecture confronte les deux rédactions originales à l’intégralité de l’énoncé 26-2D2IDEEPO1, à ses documents techniques et à ses documents réponses. Les 32 questions sont traitées dans l’ordre, soit 20 en partie commune et 12 en Énergies et environnement.

## Limites de l’extraction texte

Le fichier sujet.txt omet le contenu de la plupart des figures. Les lectures ci-dessous proviennent du fichier sujet.pdf de la même épreuve, conservé dans le même dossier du dépôt. Les étapes de lecture sont indiquées dans les solutions. Les tableaux, les coordonnées et les intervalles de couleur donnent les éléments à reporter sur les documents réponses.

| Questions | Figures peu exploitables dans sujet.txt | Lecture effectuée et précision |
| --- | --- | --- |
| Q1.1 à Q1.3, Q2.1, Q2.2 et Q2.5 | DT1 à DT3, DR1 | Identifiants, volumes, altitudes, puissances, constituants du DR1 et dimensions affichées sur le DT3. Le volume de Q1.3 est une estimation fondée sur la géométrie rectangulaire et la profondeur constante imposées par l’énoncé. |
| Q3.1 à Q3.4 | DT4 et DT5 | Les mois extrêmes sont lus sur le DT4. Les productions et leurs totaux sont transcrits du tableau du DT5. |
| Q5.1 à Q5.4 | DT1, DT8 et DT9 | Le préfixe du réseau exploitant est lu sur le DT8. Le DT9 fournit la droite de conversion du code décimal en température. Le DT1 donne l’exigence d’accueil de 2 500 machines. |
| QA.1 à QA.3 et QA.5 | DTS1, DRS1 et DRS2 | Débits, nombre de turbines, puissances et rendement relevés dans le diagramme de blocs. Les points de fonctionnement sont placés à l’aide des deux axes de chaque abaque pour retrouver la famille de machines. |
| QB.1 à QB.7 | DTS2 et DTS3, DRS3 à DRS5 | Les courbes de courant, de charge et de régime moteur donnent des valeurs approchées. Les couples et les vitesses angulaires sont à reporter selon les axes du DRS4. Les modes et couleurs du DRS5 suivent les signes des grandeurs et sont reportés avec des temps de transition approchés. |

## Points d’interprétation

- **QA.5 — incompatibilité chiffrée, incidence sur la conclusion.** L’énoncé invite à vérifier une suffisance. Il alloue $4{,}60\ \mathrm{MW}$ au pompage, pour des puissances nominales totalisant $6{,}0\ \mathrm{MW}$. Le DTS1 indique le rendement global et laisse implicite le côté de la conversion auquel se rapportent les puissances nominales. Les deux interprétations conduisent à une puissance électrique disponible insuffisante pour les huit pompes au régime nominal simultané.
- **Q4.4 — durées de référence différentes.** L’objectif introductif annonce un passage de deux à quatre jours, puis le paragraphe de la question évoque trois jours d’autonomie initiale. Le calcul utilise les deux jours supplémentaires demandés dans les deux formulations. La faisabilité dépend de la taille et de la disponibilité de la flotte V2G, que l’énoncé laisse indéterminées.
- **Q2.4 et Q3.3–Q3.4 — bases énergétiques différentes.** Les $42\ \mathrm{GWh}$ décrivent la consommation annuelle de référence pour la STEP. Le bilan d’émissions utilise les $63\,677\ \mathrm{MWh}$ de production totale de 2024 du DT5, y compris dans le scénario de référence entièrement au diesel. La consommation quotidienne est calculée pour une année de 365 jours.
- **Q5.2–Q5.3 — renvoi et critère d’adressage.** Le préfixe IPv4 nécessaire à Q5.2 se trouve sur le DT8. Le DT1 donne le nombre maximal de machines prévu en exploitation. Le calcul montre que le plan d’adressage peut accueillir cet effectif.
- **QB.4–QB.5 — précision de la lecture graphique.** La perte nette de charge du cycle est d’environ $0{,}42\ \mathrm{Ah}$. Le nombre de cycles varie sensiblement si l’on déplace les ordonnées lues de quelques centièmes d’ampère-heure. L’estimation suppose une batterie pleine au départ et une décharge nette identique à chaque cycle. Le corrigé donne le bilan en fin de trajet et le contrôle au minimum de charge du dernier trajet. Dans le DRS4, les valeurs déjà fournies aux points 1 et 3 sont reprises telles qu’imprimées.
- **QB.6–QB.7 — convention de lecture.** Le DRS4 porte le couple en abscisse et le DTS3 porte la vitesse en abscisse. Les numéros de quadrants sont reportés d’après les signes physiques. Le début de la décélération et le début de la récupération se lisent à deux instants distincts.

## Vérifications

Les calculs ont été contrôlés à partir des données du sujet, notamment le passage des joules aux mégawattheures, le bilan d’émissions à production égale, le nombre entier de voitures nécessaire, les bornes d’adresses du sous-réseau et les signes des puissances mécaniques. Les deux versions donnent les mêmes réponses. Les 32 solutions du guidé sont précédées d’indications.
