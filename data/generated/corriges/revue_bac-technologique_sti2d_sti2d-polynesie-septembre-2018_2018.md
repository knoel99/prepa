# Bac technologique STI2D — sti2d polynesie septembre 2018 2018 · Revue

## Périmètre

Les deux corrigés sont des rédactions originales de l’épreuve 18ET2D, « Hydrolienne de l’île d’Ouessant ». La lecture a couvert les 27 pages de `sujet.txt`, y compris les documents techniques DT1 à DT8 et les documents réponses DR1 à DR4. Les légendes, schémas et courbes absents ou incomplets dans le texte ont été contrôlés dans `sujet.pdf`, présent dans le même dossier. Les deux versions suivent les 30 questions du sujet, de Q1.1 à Q1.6 puis de Q2.1.1 à Q2.6.5.

## Limites de la transcription et lectures graphiques

| Repère | Limite du fichier texte | Lecture du PDF et traitement |
| --- | --- | --- |
| Q1.1–Q1.2, DT1 p. 16 | Visuels des figures 5 et 6 absents. | Les valeurs imprimées sont lisibles dans le PDF. Le maximum de consommation est de 513,1 TWh en 2010. Les postes de production totalisent 540,6 TWh. |
| Q1.3, DT2 p. 17 | Cartes absentes de la transcription. | Lecture croisée des bassins de population et des grands sites représentés. La Bretagne et la Provence-Alpes-Côte d’Azur se dégagent. La carte recense des sites de plus de 500 MW et le diagnostic reste qualitatif. |
| Q2.1.2–Q2.1.4, DT4 p. 19 | Les tracés ont disparu et les tableaux sont lisibles. | Le PDF confirme le passage des vitesses positives aux vitesses négatives vers 6 h. Le classement par vitesse et les fréquences proviennent des tableaux 3 et 4. |
| Q2.4.2, DT6 p. 21 | Seule la légende de la fiche d’inclinomètre est transcrite. | La figure 10 confirme un axe et une interface en boucle de courant de 4 à 20 mA pour l’IS1AxxP18. La plage angulaire à sélectionner dépend d’une amplitude maximale que le sujet ne chiffre pas. |
| Q2.5.2–Q2.5.4, DT7 p. 22 | Le schéma réseau manque dans le texte. La note sur le CIDR conserve seulement un exemple en /24. | Le sous-réseau de la ferme se lit en /29 sur le schéma. Le serveur est indiqué en 192.168.1.7/29. |
| Q2.2.6, DR2 p. 25 | Les axes, la légende et l’exemple de 16 h sont conservés. Les courbes manquent. | Les ordonnées sont lues sur les verticales des repères 6 h, 9 h et 11 h. La courbe des quatre hydroliennes, en tirets et points orange, est comparée à la consommation rouge. Les valeurs ajoutées au tableau sont arrondies à 50 ou 100 kW selon la lecture. |
| Q2.3.2, DR3 p. 26 | Les axes sont transcrits et la courbe manque. | Pour 30 000 mm², le report sur la courbe puis sur l’abscisse donne environ 175 mm. La lecture permet de conclure au dépassement du seuil de 150 mm. |
| Q2.6.2–Q2.6.5, DR4 p. 27 | Le tableau et l’échelle sont lisibles. Le dessin de la nacelle et les supports des forces manquent. | La géométrie du PDF donne des supports symétriques et des vecteurs force d’environ 3,0 cm sur le triangle à l’échelle. L’effort plan par côté, voisin de 450 kN, reste une grandeur issue d’une construction graphique. Les corrigés décrivent les tracés à effectuer sur le DR4. |

## Écarts et choix d’interprétation

| Repère | Constat | Traitement dans les deux corrigés |
| --- | --- | --- |
| Q1.1–Q1.2 | Le DT1 exprime les grandeurs annuelles en TWh et laisse 6,6 TWh dans « autres sources d’énergie ». | La comparaison en énergie annuelle est distinguée de l’évaluation d’une pointe de puissance. La part renouvelable certaine est de 16,9 % et sa borne haute est de 18,1 %, toutes deux comparées à la cible de 23 % dans le cadre de l’exercice. |
| Q1.5, p. 4 | L’unité de résistivité est imprimée avec un exposant −1 sur le mètre. | La relation entre résistance, longueur et section impose des ohms-mètres. La valeur numérique fournie est conservée. |
| Q2.2.4–Q2.2.5, DR2 | L’énergie de 135 960 kWh indiquée pour six machines vaut huit fois la production d’une machine. | Le tableau est complété avec la donnée imprimée, qui donne 160,95 %. La valeur obtenue avec six productions unitaires identiques est indiquée séparément, soit 101 970 kWh et 120,72 %. Le seuil de 70 % est franchi à quatre machines. |
| Q2.2.5–Q2.2.6, DR2 | Le premier tableau compare des productions journalières théoriques. Le second compare des puissances instantanées sur une journée particulière. | Le ratio de 80,48 % pour quatre machines dimensionne la production théorique. L’appoint des groupes se calcule heure par heure. Sans stockage, l’excédent à une heure donnée est indisponible aux heures de déficit. |
| Q2.5.4, DT7 | 192.168.1.7 est l’adresse de diffusion du sous-réseau local affiché. L’adresse du routeur distant imprimée côté Internet contient aussi un octet 2069, hors de l’intervalle IPv4. | L’adresse libre 192.168.1.1 est proposée pour le serveur dans le calcul de capacité. Une fois le serveur et le routeur comptés, il reste quatre adresses pour les hydroliennes. Le calcul porte sur le plan local. |
| Q2.6.3–Q2.6.5 | Le DR4 donne les tractions équivalentes dans le plan. L’angle de 15° et la relation de partage sont fournis ensuite pour le calcul par élingue. | L’effort de Q2.6.3 est obtenu avec les supports du DR4. La relation donnée en Q2.6.4 conduit à environ 230 kN par brin et le calcul avec le coefficient extérieur conduit à environ 700 kN de charge limite requise. |

## Contrôles de fond

- **Transport et énergie.** Le courant de départ vaut environ 3 753 A par phase et la résistance 6,462 Ω par conducteur. Le calcul triphasé donne environ 273 MW dissipés, soit 10,5 % des 2 600 MW. À 2 m/s, le disque de 78,54 m² reçoit environ 322,0 kW, dont environ 143,9 kW parviennent à terre avec un rendement de 44,68 %.
- **Appoint.** D’après le graphique, les groupes fournissent environ 2 050 kW à 6 h et 500 kW à 11 h. L’appoint calculé est nul à 9 h et à 16 h.
- **Ancrage.** La force de 750 kN d’un pied avant et les 25 MPa de résistance du sol donnent 0,030 m² d’empreinte, soit 30 000 mm². Le critère porte sur l’enfoncement lors de la pose.
- **Statique.** Le poids de 882,9 kN occupe 5,89 cm à l’échelle du DR4. Le contrôle par projection à partir de l’inclinaison du dessin donne environ 447 kN par côté. Cette valeur et la lecture graphique situent la charge limite requise entre les 500 kN de la GPL 50 et les 800 kN de la GPL 80.
