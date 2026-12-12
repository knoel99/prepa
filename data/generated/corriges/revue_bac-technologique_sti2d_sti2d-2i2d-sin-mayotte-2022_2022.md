# Bac technologique STI2D — sti2d 2i2d sin mayotte 2022 2022 · Revue du corrigé

## Périmètre

Les 34 pages numérotées de la transcription, annexes et documents réponses compris, ont été lues en entier. La relecture des deux corrigés porte sur les 50 questions de l’énoncé. Elle couvre les 32 questions de la partie commune, en incluant les deux options, et les 18 questions de l’enseignement spécifique SIN. Le sujet demande au candidat de traiter une seule des parties 4 et 5. [Transcription du sujet](../../../../sources/annales/bac-technologique_sti2d_sti2d-2i2d-sin-mayotte-2022_2022/sujet.txt) · [PDF du sujet](../../../../sources/annales/bac-technologique_sti2d_sti2d-2i2d-sin-mayotte-2022_2022/sujet.pdf)

## Figures et limites de lecture

La transcription perd tout ou partie des données visuelles ci-dessous. Les documents du PDF local ont permis de vérifier les repères et de donner les constructions à reporter sur les documents réponses. Les numéros de page du tableau sont ceux imprimés sur le sujet.

| Questions et documents | Vérification et précision |
|---|---|
| Q1.1, DT1 p. 12 | Les cartes confirment l’ensoleillement favorable de la Corse et la position du site en plaine, dans le périmètre d’un poste source. Le texte précise les critères de distance et de pente. |
| Q2.1 à Q2.5, DR2 et DR3 p. 15–16 | Les repères horaires, les bords des panneaux et les inclinaisons ont été lus sur les schémas. La longueur éclairée à 9 h est un peu inférieure à deux cinquièmes de la longueur totale. L’angle limite de −20° et la transition vers 10 h sont des lectures à la précision des tracés. La période de backtracking est donnée à partir du début de la matinée, l’heure de lever étant hors du domaine gradué. |
| Q3.3, DR4 p. 17 | Le plan fournit les 530 m hors tout, les quatre bandes, les reculs et l’orientation du bloc 001. Le bord gauche est rectiligne. Il retire 55 m par bande successive de 50 m. Le calcul utilise la cote inscrite de 180 m pour le décroché, puis les parties entières des quotients par 15 m. |
| Q3.4, Q6.1 et Q6.6, DT2 et DR6–DR7 p. 13, 18–19 | Le diagramme donne 11 817 modules, six onduleurs et trois postes de transformation. Le DR7 confirme que les blocs reliés à chaque onduleur sont en dérivation. Les cinq valeurs de 17 et la valeur de 16 peuvent être permutées entre les lignes du DR7. |
| Q4.2 à Q4.4, schémas p. 7–8 | Dans la configuration représentée, la force horizontale est vers la droite et la force verticale vers le sol. Le moment de la première en E est horaire. L’enfouissement répond à ces sollicitations, et sa validation à 1,5 m demanderait les caractéristiques du sol et de l’ancrage. |
| Q5.1 et Q5.3, DR5 p. 18 | La transcription conserve les axes. Le trait du PDF relie l’origine au point de 50 m/s et 10 V et donne 5 V à 25 m/s. Le calcul de Q5.3 vérifie la contribution du CAN à la résolution. L’exactitude de l’ensemble dépend aussi de l’anémomètre. |
| Q6.2 à Q6.4, DT3 p. 13 et figures p. 11 | Le dessin coté fournit 1 559 mm, 1 046 mm et 46 mm. Les fils des figures 1 et 2 permettent d’identifier respectivement les associations en série et en parallèle. |
| QA.1, QA.2 et QC.2, DTS1 et DTS2 p. 28 | Les quatre repères de QA.2 ont été retrouvés sur l’IBD du Tracker Controller. Les liaisons d’alimentation montrent l’origine photovoltaïque de l’énergie du moteur et le passage par le convertisseur 24 V et le pont en H. |
| QA.3 à QA.5, DRS1 p. 33 | On lit environ deux périodes par division de 20 µs. Les niveaux de SDA sur les sept premiers créneaux de SCL donnent `0011101`. Dans les corrigés, les positions de START et de l’ACK sont données en divisions depuis le bord gauche, à titre de repère pour entourer les zones. |
| QB.1 à QB.3, trame p. 23 | L’image contient les octets `1E C0 01 80 38 50` après le champ `R1D`. Le DTS4 attribue les deux premiers à l’axe X et fixe à zéro les deux bits de remplissage de poids faible. |
| QC.1, courbe p. 24 | Les sept repères et les paliers aux butées de −45° et +45° sont lisibles sur le PDF. Les phases ont été attribuées à partir de la forme des segments et du texte. |
| QD.1, QD.2 et QE.1, synoptique p. 26 et DTS5–DTS6 p. 31 | Les raccordements identifient les deux routeurs et le trajet via le serveur SCADA. Le DTS5 attribue les caractéristiques radio par les logos des colonnes. Le DTS6 place le tracker le plus éloigné à environ 4,7 fois l’échelle de 100 m. La distance de 470 m est une estimation sur plan. |

## Points vérifiés dans les solutions

- **Q1.5–Q1.6.** Les 11,8 M€ de construction sont complétés par les deux investissements du DR1. Le calcul inclut la taxe locale et les 83 500 € annuels de maintenance. La recette de 852 000 € par an donne un excédent cumulé de 940 000 € après vingt ans et un retour simple de 18,6 ans.
- **Q3.3–Q3.4.** L’en-tête du DR4 affiche « Question 3.4 ». La Q3.3 de l’énoncé renvoie à ce plan pour l’implantation, puis la Q3.4 demande de comparer le nombre calculé au DT2. Les titres des corrigés suivent cet ordre.
- **Q5.2–Q5.5.** Les bornes numériques du CAN sont espacées de 255 pas de tension. Avec la pente du DR5, un pas représente environ 0,71 km/h. Le masque du LAN réserve les adresses de réseau et de diffusion et laisse 254 adresses utilisables.
- **Q6.7.** Le calcul demandé utilise les valeurs de tension et de courant au point de puissance maximale, arrondies dans le DT3. Il donne environ 637,6 kW en entrée pour 17 blocs. L’emploi de la puissance constructeur de 320 W par module donne 636,48 kWc pour les mêmes blocs. La puissance de sortie de l’onduleur dépend de son rendement. Le DT2 attribue 150 kVA à un poste de transformation. Le total apparent de 450 kVA pour les trois postes soulève une incohérence avec les 3 781,44 kW photovoltaïques annoncés dans ce diagramme.
- **QA.3 à QB.4.** Le neuvième créneau de chaque octet est celui de l’acquittement. Le décodage des 14 bits de l’axe X fournit le code 1 968 et l’accélération de 0,492 g. Le calcul en degrés utilise cette valeur avant arrondi.
- **QC.3–QC.5.** Le pseudo-code reprend les noms Consigne et Mesure du corps du DRS2 et l’orthographe MesureInclinaison de l’énoncé. Les deux comparaisons sont strictes, ce qui place le cas de +0,5° dans la zone d’arrêt.
- **QD.3.** Le dépouillement suit le DTS7, qui inclut le préambule et le SFD dans ses 22 octets d’en-tête Ethernet. Les quatre octets de destination sont `C0 A8 C8 64`, à la fin de l’en-tête IPv4.
