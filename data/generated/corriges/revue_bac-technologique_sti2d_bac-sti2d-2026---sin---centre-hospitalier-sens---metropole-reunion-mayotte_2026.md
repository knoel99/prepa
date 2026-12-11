# Revue du corrigé — Bac STI2D SIN 2026, centre hospitalier de Sens

## Périmètre

Relecture des deux corrigés à partir de l’intégralité de `sujet.txt` et des figures du `sujet.pdf` associé, épreuve 26-2D2IDSINME1. Les deux versions couvrent les **37 questions** dans l’ordre, dont 25 pour la partie commune et 12 pour la partie spécifique. Les numéros de page ci-dessous sont ceux imprimés sur le sujet.

## Figures et limites de l’extraction texte

L’extraction ne conserve pas les tracés des chronogrammes, l’échelle du DT2 ni la disposition des diagrammes. Le PDF du dépôt permet de lire les éléments suivants.

| Questions | Document | Vérification effectuée |
| --- | --- | --- |
| Q1.2 | DR1, p. 14 | L’acteur « Patient » est relié à l’ovale supérieur gauche. Les liens du DR1 situent le service d’urgence dans l’ovale central et la sécurité dans l’ovale inférieur. |
| Q1.5 | DT2, p. 10 | Le niveau de 65 dB relève de la zone « fatigue ». Le seuil de haut risque de 85 dB appartient à l’échelle fournie par le sujet. |
| Q3.1 à Q3.3 | DR2 à DR4, p. 15 | Les deux groupes FSK ont été lus entre les traits de séparation. Les bits forts remis à gauche donnent `01001000` et `01000001`. Le DR4 place H puis A avant « GE ». |
| Q4.1 à Q4.3 | DR5, p. 16 | Les blocs suivent le trajet de l’énergie de la batterie aux mors. Les deux flux à compléter sont celui en sortie de batterie et celui en sortie de moteur. |
| Q A.1 et A.7 | DTS1 et DTS5, p. 21 et 24 | Le lecteur est monté sur des montants en inox. Le DTS5 fixe une distance de détection de 0,10 m au maximum et un délai de transfert de 20 ms au maximum. |
| Q A.5 et A.6 | Oscillogramme, p. 19 | La flèche couvre environ 6,5 carreaux à 2,5 ms par carreau. La durée est une lecture graphique, de l’ordre de 16 ms. Elle suffit pour retenir le réglage normalisé de 9 600 bauds. |
| Q B.1 | DRS1, p. 25 | Le pseudocode visible dans le PDF fixe les broches 4, 5, 10, 11 et 12 pour SCK, SDA, MOSI, MISO et RST, dans cet ordre. |
| Q B.2 | DRS2, p. 26 | Les cinq blocs et les sept liaisons à renseigner sont localisés. Le document désigne le dernier port par l’action d’ouverture ou de fermeture. Le type de grandeur porté par ce port reste indéterminé. |
| Q B.3 et B.4 | DRS3, p. 27 | Le chronogramme confirme les octets `00110111`, `01000100` et `00111000` après retrait du cadrage et remise des bits dans l’ordre usuel. |
| Q B.5 | DTS5, p. 24 | Le numéro 13 977 560 est dans l’intervalle de niveau 2, de 13 959 168 à 14 024 703. |

## Formulations et hypothèses du sujet

- **Q2.2 et Q2.3** — L’intervalle de 3 m du DT3 est pris comme un maximum. Les 26 balises donnent environ 2,37 m entre voisines sous l’hypothèse d’une répartition régulière. Pour toute autre implantation, le respect du maximum dépend de l’espacement local.
- **Q3.3 et Q3.4** — Le DR3 intitule les deux valeurs « deux derniers octets », alors que le DR4 place les cases à compléter juste après « F- ». Le placement explicite du DR4 donne **F-HAGE**. Le DT5 établit la catégorie civile certifiée avec F-H et impose aussi une restriction aux services habilités. L’immatriculation confirme la catégorie. L’habilitation de cet appareil est à établir par son authentification.
- **Q4.8 et Q4.9** — L’expression « consomme 60 Wh » laisse le point de mesure implicite. Comme le sujet donne le rendement de 0,30 pour l’étude d’autonomie, le corrigé traite les 60 Wh comme l’énergie utile d’un cycle. On obtient ainsi 1 200 Wh utiles et 4 000 Wh à fournir par les batteries, soit au moins cinq batteries de 960 Wh. Une mesure de 60 Wh déjà effectuée à la sortie des batteries donnerait directement 1 200 Wh à fournir et conduirait à deux batteries.
- **Q A.7** — Le débit radio indiqué dans le comparatif et le débit série mesuré à l’oscilloscope concernent deux liaisons distinctes. La portée générique du badge passif inclut 10 cm. L’exigence de portée maximale se vérifie avec le lecteur et son montage effectifs.
- **Q B.2** — Sur la dernière liaison du DRS2, le libellé « Info analogique » correspond à une grandeur de commande continue et « Info logique » à un ordre binaire. Les deux lectures sont signalées parce que le document renseigne l’action produite sans définir le signal au port.
- **Q B.4** — La consigne dit « ces deux octets » mais demande aussi trois caractères. La Q B.3 et les trois colonnes à compléter dans le DRS3 établissent qu’il faut convertir les octets 8, 9 et 10.

## Vérifications numériques

- **Balisage** — 530 W installés. Les consommations recalculées sont de 1 547,6 kWh et de 145,0875 kWh sur 365 nuits. Avec le tarif donné, leur écart correspond à 280,50 € par an.
- **Hélilock** — La vitesse angulaire est d’environ 15,71 rad·s⁻¹ et la puissance de rotation d’environ 114,67 W. Les rendements sont cohérents avec le rendement global de 0,30 imposé ensuite. La capacité nominale installée est de 5 760 Wh.
- **Trame RFID** — Les 14 données occupent 154 bits sur la liaison série. Une durée lue de 16,25 ms donne environ 9 477 bit·s⁻¹, cohérent avec 9 600 bauds. Les caractères décodés « 7D8 » concordent avec la fin de l’écriture hexadécimale du numéro du badge.
