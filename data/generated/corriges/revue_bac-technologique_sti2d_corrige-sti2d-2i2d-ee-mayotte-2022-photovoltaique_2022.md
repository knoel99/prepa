# Revue du corrigé — Bac technologique STI2D, Énergie et environnement, Mayotte 2022

## Documents et périmètre

Le fichier demandé, `data/sources/annales/bac-technologique_sti2d_corrige-sti2d-2i2d-ee-mayotte-2022-photovoltaique_2022/sujet.txt`, est une correction de 21 pages portant la référence **22-2D2IDEELR1C**. La relecture porte sur ce document, ses tableaux et les figures de son PDF. Il ne s’agit pas d’une copie de candidat à noter.

L’énoncé correspondant **22-2D2IDEELR1**, conservé dans `data/sources/annales/bac-technologique_sti2d_sti2d-2i2d-ee-mayotte-2022-photovoltaique_2022/`, a permis de retrouver les consignes complètes, les hypothèses et les documents à remplir. La page de garde impose les parties 1, 2, 3, 6 et A à D, avec un choix entre 4 et 5. Les deux versions couvrent **48 questions**, dont les dix des deux options. Une copie d’examen en traite 43.

## Écarts qui modifient un calcul ou une réponse

| Question | Gravité et constat | Traitement retenu |
|---|---|---|
| Q1.3 | Mineure. Le produit de 7,8 par 7,5 est donné à 58 tep/an. | Le maximum calculé est **58,5 tep/an**. |
| Q1.5 | Majeure pour le budget. Le DR1 corrigé porte 1 678 000 € de maintenance sur vingt ans, incompatible avec 83 500 € par an et avec le total affiché. | **1 670 000 €** de maintenance et 2 130 000 € de taxe donnent bien 3 800 000 € de charges. L’investissement de 12 300 000 € est compté une seule fois. |
| Q1.5 et Q1.6 | Majeure pour le gain. Le paragraphe économique de la page 4 de l’énoncé précise 5 680 MWh par an. Le DR1 corrigé emploie les 5 700 MWh de la présentation. | Au tarif de 0,15 €/kWh, la première base donne 852 000 €/an et **940 000 €** de gain sur vingt ans. La seconde donne 855 000 €/an et **1 000 000 €** de gain. Les deux calculs sont identifiés dans chaque version. L’investissement est récupéré au cours de la dix-neuvième année dans les deux cas. |
| Q3.2 | Omission dans la correction. Seule la surface d’un bloc y est calculée. | La division de 78 000 m² par 750 m² donne **104 blocs théoriques**. Le plan en retient 101. |
| QD.2 | Majeure pour l’unité. La source juxtapose « 0,183 % » et « 18,3 % ». | Le quotient est proche de **0,183 sans unité**, soit **18,3 %**. Le rendement des panneaux seuls est de 19,6 %. |

## Précision et cohérence numérique

- **Q4.2 à Q4.5.** Le signe négatif de la composante verticale indique son sens. Son intensité est positive. Le moment de −6,9 kN·m est horaire. Les efforts justifient le principe d’un ancrage profond, sans démontrer la suffisance de 1,5 m pour un sol dont la résistance est inconnue.
- **Q5.2 et Q5.3.** Les codes extrêmes sont imposés, soit 255 intervalles pour 256 mots. Le calcul conserve les 3 km/h divisés par 3,6 avant conversion en tension. On retrouve 166,7 mV, valeur que l’arrondi intermédiaire à 0,8 m/s ne permettrait pas de retrouver.
- **Q6.3 et Q6.7.** La surface de 1,630714 m² explique la puissance incidente arrondie à 1 631 W. Le courant non arrondi des dix-sept blocs est de 896,58 A. Sous 711,1 V, la puissance continue est de 637,56 kW, soit environ 638 kW.
- **QA.2 à QA.5.** Les douze valeurs mensuelles totalisent bien 1 330 et 1 526 kWh. Le taux de 14,7368 % s’arrondit à 14,74 %. La source indique 14,73 %. En conservant le rapport de 196 à 1 330, on obtient 732,42 MWh bruts et **726,67 MWh nets** après déduction de 5,75094 MWh. Les 726,3 MWh du dossier s’expliquent en partant de 732 MWh et 5,75 MWh arrondis. Dans les deux cas, la production annuelle est proche de 5 700 MWh.
- **QB.1 à QB.6.** Les lectures de puissance du DTS2 et du DRS2 donnent, pour cinq paliers de deux heures, 1 746 Wh à 48 V et 1 918 Wh avec MPPT. Le gain de 172 Wh représente 9,85 % sur ce profil. Le maximum graphique de 330 W à 1 000 W/m² est conservé pour cette étude. La partie 6 utilise les 320 W nominaux du DT3.
- **QD.1.** Les 38 kW de pertes concernent la totalité des câbles. Après les liaisons, les 3 743,44 kW multipliés par 0,98 donnent 3 668,5712 kW. Le document affiche 3 668,5 kW puis emploie 3 668 kW dans la dernière multiplication. Avec les valeurs non arrondies, la sortie vaut **3 521,83 kW**, en accord avec les 3 521,8 kW du schéma.

## Figures, lectures et renvois

- **Q2.1 à Q2.5.** Les tracés du DR2 et du DR3 disparaissent dans le texte. Sur la page 10 du PDF corrigé, la partie haute éclairée occupe environ deux cinquièmes de la longueur inclinée du panneau 2. Les **40 % éclairés** constituent une estimation graphique. La zone rouge en partie basse est l’ombre. On ne peut pas en déduire une perte électrique chiffrée. Le rayon limite de 10 h et l’angle voisin de −20° à 9 h se lisent aux pages 10 et 11. Le tracé matinal s’arrête à 14 h. La borne de 18 h est donnée par la réponse écrite à la Q2.5.
- **Q3.3 et Q6.6.** Le DR4 est titré « Question 3.4 » mais concerne l’implantation de la Q3.3. Les cotes du DR4 candidat et la disposition de la page 12 de la correction donnent 34, 30, 26 et 11 blocs. Le DR7 corrigé est titré « Question 6.7 » mais répond à la Q6.6. Ses six lignes totalisent bien 101 blocs.
- **QA.1 et QC.2 à QC.3.** Les horaires de 5 h à 20 h décrivent la journée de juin du DTS1. Les deux courbes sont presque confondues vers midi. Les tensions de 820 V à −20 °C et 600 V à 70 °C sont des lectures du DTS4. La limite haute paraît atteinte à froid, sans marge lisible.
- **QD.1 et QD.2.** La correction cite successivement DRS3 et DRS4, puis titre son schéma final DRS5. Le bilan de puissance est rattaché au **DRS3**, désignation de la feuille à rendre à la page 28 de l’énoncé.
