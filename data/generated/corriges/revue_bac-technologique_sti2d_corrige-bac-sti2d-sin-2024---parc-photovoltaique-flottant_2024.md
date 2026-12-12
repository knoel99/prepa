# Revue — Bac technologique STI2D SIN 2024 — Parc photovoltaïque flottant

## Périmètre de la relecture

Le fichier `sujet.txt` du dossier demandé porte la référence **24-2D2IDSINME3C**. Ses 14 pages, lues jusqu’au DRS6, contiennent des éléments de correction. Plusieurs réponses y sont réduites à un renvoi vers un dessin. Les consignes et les valeurs à utiliser ont été vérifiées dans l’énoncé **24-2D2IDSINME3**, également présent dans le dépôt.

| Pièce locale | Utilisation |
|---|---|
| `data/sources/annales/bac-technologique_sti2d_corrige-bac-sti2d-sin-2024---parc-photovoltaique-flottant_2024/sujet.txt` et `sujet.pdf` | Numérotation, réponses proposées, tableaux, flèches, cases cochées, courbes et algorithme |
| `data/sources/annales/bac-technologique_sti2d_bac-sti2d-sin-2024---parc-photovoltaique-flottant_2024/sujet.txt` et `sujet.pdf` | Questions, schémas et données des DT1 à DT13, DR1 à DR7, DTS1 à DTS5 et DRS1 à DRS6 |

Les deux versions traitent **49 questions** dans l’ordre, dont 28 dans la partie commune et 21 en SIN. Les exemples publiés ont servi de modèles de présentation. Aucune note ni appréciation de jury n’a été déduite de ces documents.

## Écarts qui modifient une réponse ou sa justification

| Repère | Gravité | Constat et décision |
|---|---|---|
| Q2.6 à Q2.8, DT8 | Majeure pour le calcul annuel | La colonne de production donne 10 002,5 kWh à la ligne « Total ». L’addition des douze mois donne 11 967,5 kWh. La Q2.6 demande un relevé. Les deux versions retiennent donc le total imprimé, également utilisé sur le DR6 corrigé. Avec la somme mensuelle, le ratio à 11° serait de 7 574,4 kWh par mètre. Le classement des trois configurations resterait inchangé. Le dossier ne permet pas de trancher sur la production simulée réelle. |
| Q2.7, DR6 | Majeure pour l’unité | L’en-tête du DR6 annonce des mètres, mais les nombres 158, 205 et 251 sont en centimètres d’après la figure 4. Les pas retenus sont 1,58 m, 2,05 m et 2,51 m. La division de l’énergie annuelle par ces pas donne 6 330,7, 6 182,0 et 5 200,4 kWh par mètre. La correction fournie affiche 5 200,0 pour le dernier quotient. |
| Q4.3 et Q4.4, DT13 | Importante pour la justification | La correction mentionne 94,5 kN en compression sans expliquer le choix du couple. L’essai donne 6 700 N·m, entre 6 404 et 7 294 N·m. La valeur tabulée inférieure évite de surestimer la capacité. Sur cette ligne, la résistance à l’arrachement se lit en tension et vaut 47,3 kN. |
| QA.2 et QA.3, DTS1 | Majeure | La droite du DRS1 commence à 4 mA. L’addition de 5 mA imprimée en A.3 contredit le tracé et donnerait 13,25 mA. Avec le décalage correct, le courant à 825 W/m² est de 12,25 mA. |
| QA.3 et QA.4 | Majeure | La page 27/39 de l’énoncé impose **120 Ω**. La correction multiplie par 1 200 et confond tension au point demandé et maximum. La résistance de 100 Ω mentionnée par le constructeur est une recommandation. Avec la donnée de la question, on obtient **1,47 V** à 825 W/m² et **2,40 V** à 20 mA. Le point bas est à 0,48 V. |
| QB.3 à QB.7, DRS3 | Importante pour la validité d’une trame réelle | Les cases demandées valent `40`, `40` et `02`. Un contrôle local CRC-16/Modbus de `40 03 02 08 C2` donne les octets `02 1A` dans l’ordre d’émission. Le DRS3 imprime `44 FF`. La requête, elle, donne bien `6B 1A`. Le CRC est prérempli et son calcul n’est pas demandé. Les solutions décodent les octets imposés par B.6, sans présenter la trame imprimée comme valide. |

## Précisions numériques et rédactionnelles

| Repère | Gravité | Vérification effectuée |
|---|---|---|
| Q1.2, DR1 | Mineure | Les produits non arrondis sont 417,56715, 106,6359 et 48,0186 t éq. CO₂. Leur somme vaut 572,22165 t, soit 572,2 t à la précision retenue. La colonne des masses annuelles s’exprime en tonnes. Seul le facteur d’émission est rapporté au MWh. Le bilan reste limité au modèle du DT1. |
| Q1.3 et Q1.4 | Mineure | Le recouvrement est de 43,48 % environ. Le calcul avec les 7,19 ha et les 6 700 MWh du DT2 donne 16,5799 ha. La valeur de 16,58 ha du DR2 est retenue devant la mention isolée de 16,56 ha. |
| Q2.1 et Q2.2 | Contrôle | Les 34 000 panneaux de 425 Wc totalisent 14,45 MWc. La garantie de 92 % porte sur cette puissance. Les 13 MWc constituent le minimum à 25 ans dans le DT3. |
| Q3.2 à Q3.5 | Mineure | Le masque unitaire calculé sans arrondi vaut 3,001792 m², soit 102 060,928 m² pour le parc. L’appui du flotteur vaut environ 1,575504 m², soit 1,58 m² au centième. En Q3.5, la surface imposée de 1,60 m² remplace la référence ambiguë à la surface S1 dans le texte précédant la question. |
| Q4.5 | Mineure | Avec la composante horizontale non arrondie, le quotient vaut environ 4,6254, contre 4,62 avec la valeur intermédiaire 46,3 kN. Il faut cinq pieux dans les deux cas. |
| Q5.2 et Q5.3 | Précision | La figure 8 est partielle. L’adresse proposée suppose qu’elle est disponible. Les deux caméras et la station météo sont les trois clients désignés. Le serveur DNS constitue un quatrième équipement terminal. |
| QB.4 à QB.6 | Mineure | Les huit bits utiles de `C2` sont transmis dans l’ordre `01000011`. Le caractère complet dure 572,9167 µs environ, au lieu de 572,82 µs. Les sept caractères occupent 4,0104 ms environ. La température de 22,42 °C concerne le boîtier du capteur. |
| QC.1 à QC.4 | Contrôle | Le module du DTS3 est donné pour 395 Wc, avec un coefficient de puissance de −0,36 % par degré dans la question. La baisse de 14,22 W à 35 °C conduit à 380,78 W attendus et à un seuil de 342,702 W. L’égalité au seuil ne déclenche pas l’alerte. |
| QD.2 | Mineure | Le DTS5 donne la référence de commande `DH-TPC-BF8621P/N-B50Z45`. La correction imprime `DH-TPC-BF8621P/N_B50Z45`. Les deux corrigés suivent la fiche technique. Les portées de 1 471 m et 980 m correspondent bien à la focale de 50 mm. |
| QD.3 à QD.6 | Mineure | En conservant 3,93216 Mo par image et le débit non arrondi, on obtient environ 79,57 h par carte. Les 79,63 h de la correction proviennent d’un débit tronqué à 0,893 Mo/s. La conclusion sur les 24 h reste valable avec le facteur de compression estimé. |

## Figures et limites de lecture

- **Q2.3 à Q2.5 et Q3.1.** Le texte perd les flèches du DR4, les coches du DR5 et certaines liaisons du DR7. Les pages 5 à 7 du PDF de correction et les DT5, DT6 et DT9 permettent de restituer les trajets, le montage et les pièces manquantes.
- **Q3.2 à Q4.4.** Les contours, les hachures, la fiche du vent et la table de résistance se lisent sur la figure 5 et les DT10 à DT13 du sujet. Les renvois du fichier de correction sont parfois décalés. Les corrigés suivent la numérotation de l’énoncé. La courbe du DT12 ne permet pas une précision au kilonewton. La lecture de référence de 214 kN appartient à la plage de 200 à 225 kN. Cinq pieux suffisent sur cette plage pour la direction et l’îlot étudiés.
- **QA.2, QB.1 et QB.4.** Les pages 10 et 11 du PDF de correction lèvent les ambiguïtés du texte sur l’origine de la droite, les connexions et l’ordre temporel des bits. Les tableaux donnent les points, les raccordements et les niveaux nécessaires pour reproduire les tracés.
- **QC.1 et QC.2.** Le point à 1 200 W/m² est une extrapolation de la droite, au-delà des courbes du DTS3. Le DRS6 de la dernière page confirme le retour vers la lecture de l’interrupteur, l’ordre des mesures et la branche d’alerte.
- **QD.1 et QD.2.** Les longueurs de 2,4 et 3,5 cm pour une échelle de 2,2 cm représentant 500 m proviennent de la correction. Les distances de 545,5 et 795,5 m sont des estimations graphiques. La précision du plan ne justifie pas une mesure réelle au décimètre.

## Contrôle des livrables

Les deux corrigés reprennent les neuf parties et les documents réponses DR1 à DR7 et DRS1 à DRS6. Chacun comporte 49 sections de solution. Le guidé ajoute des rappels de cours, des indications avant chaque solution et des contrôles de cohérence. Les formules et les conversions ont été vérifiées localement.
