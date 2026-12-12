# Revue du corrigé · Bac technologique STI2D — Bac STI2D 2026 - ITEC - Centre Hospitalier Sens - Métropole Réunion Mayotte 2026

## Périmètre

Rédaction originale et relecture des deux versions d’après le sujet 26-2D2IDITECME1, session 2026. Le fichier `sujet.txt` a été lu en entier, documents techniques et documents réponses compris. Les éléments graphiques absents de l’extraction ont été vérifiés dans le PDF local du même sujet. Les pages citées ci-dessous suivent la numérotation imprimée. [Extraction texte](../../../../sources/annales/bac-technologique_sti2d_bac-sti2d-2026---itec---centre-hospitalier-sens---metropole-reunion-mayotte_2026/sujet.txt) · [Sujet PDF](../../../../sources/annales/bac-technologique_sti2d_bac-sti2d-2026---itec---centre-hospitalier-sens---metropole-reunion-mayotte_2026/sujet.pdf)

## Éléments vérifiés sur le PDF

| Questions | Limite de l’extraction texte | Vérification et restitution |
| --- | --- | --- |
| Q1.2 | Les relations entre les ovales du DR1 et les acteurs sont perdues. | Le PDF (p. 14) relie l’ovale supérieur gauche au patient. Les réponses placent le n° 2 dans cet ovale, le n° 1 au centre et le n° 3 dans l’ovale inférieur. |
| Q1.5 | L’échelle colorée du DT2 est absente. | Le repère 65 dB appartient à la zone « fatigue » du graphique (p. 10). Le corrigé borne sa conclusion au classement du DT2 et à la gêne possible lors des rotations. |
| Q3.1–Q3.3 | Le signal du DR2 et les cases à remplir dans le DR4 disparaissent du texte. | La lecture des oscillations dans les vingt créneaux (p. 15) concorde avec le DT6 (p. 12). Les deux groupes de données remis dans l’ordre donnent `01001000` et `01000001`, soit H et A. Le DR4 place les cases à compléter entre le tiret et GE. Le titre « deux derniers octets » du DR3 est ambigu sur leur position dans l’immatriculation. |
| Q4.1–Q4.3 | Le DR5 se réduit à son titre dans le texte. | Les blocs et les flèches de puissance ont été identifiés dans le schéma du PDF (p. 16). Les tableaux du corrigé donnent les fonctions, leurs composants et la nature des flux. |
| QA.1–QA.6 | Les vues du mécanisme et les symboles normalisés sont absents. Plusieurs cellules de DRS1 à DRS3 sont désalignées ou vides dans l’extraction. | Les vues et tableaux (p. 21 à 23, 26 et 27) précisent le rôle des repères et les emplacements sur le DRS3. Le graphe est donné en texte et les symboles à reporter sont indiqués par emplacement. La convention « 0 (non permanent) » du DRS2 est reprise pour les contacts à l’état serré. |
| QB.1, QB.4 | Le schéma de l’effort et la formule du DTS4 ne sont pas restitués. | La figure (p. 19) montre l’effort vers l’extérieur sur le mors droit. La formule du couple (p. 24) est indexée sur la force d’un mors. Ces deux lectures justifient le calcul axial et le bilan de couple. |

## Hypothèses et écarts d’interprétation

- **Q2.2–Q2.3.** Les 3 m du DT3 sont pris comme espacement maximal. Avec 26 balises régulièrement réparties, l’écart théorique est de 2,37 m. Le dossier permet de valider les effectifs et cette implantation théorique. L’espacement maximal réel reste à vérifier sur plan ou sur site.
- **Q3.4.** Le DT5 classe F-HAGE parmi les aéronefs civils certifiés. La conclusion d’admissibilité porte sur cette catégorie. L’appartenance de l’appareil à l’un des services habilités cités par le DT5 reste indéterminée avec les données du sujet.
- **Q4.8–Q4.9.** « Consomme 60 Wh » ne localise pas l’énergie dans la chaîne de puissance. Les deux versions prennent ces 60 Wh comme énergie utile par cycle, ce qui donne un rôle au rendement de 0,30 fourni pour cette étude. Le besoin est de 1 200 Wh côté mécanisme et de 4 000 Wh côté batteries, d’où cinq batteries au minimum. Si les 60 Wh étaient mesurés à la batterie, 1 200 Wh suffiraient à la source et deux batteries couvriraient le besoin. Les six batteries satisfont les deux lectures.
- **QA.1.** Les guides repérés 8 et 9 sont classés dans le bâti d’après l’hypothèse du DTS1. Le repère 1 désigne le moteur entier dans la nomenclature. Son corps est intégré à E0, tandis que la mention « Moteur E1 » du DRS3 correspond à l’arbre entraînant la vis.
- **QB.1–QB.2 et QB.6.** La traction est identifiée sur le tronçon compris entre les noix. Pour la vérification demandée au DRS4, la contrainte de 9,95 MPa et le coefficient de 35,2 se rapportent à la section nominale de 16 mm de diamètre et à l’effort axial d’un mors.
- **QB.3–QB.5.** Le calcul direct du DTS4 pour un mors donne 3,64 N·m. La puissance utile de 40 W correspond au déplacement simultané des deux mors. Les deux contributions au couple portent le besoin à 7,28 N·m, cohérent avec les 7,3 N·m de la Q4.5. Le FY56ED420A à 8,00 N·m satisfait le critère donné par le tableau du DTS5. Le FY56EC350A à 4,40 N·m couvre le seul calcul à un mors. Le DTS5 fournit des couples admissibles tabulés. La vérification du couple disponible à la vitesse de rotation calculée demanderait une courbe couple–vitesse.

## Contrôles de livraison

Les 38 questions numérotées du sujet, de Q1.1 à Q4.9 puis de QA.1 à QB.6, ont une solution dans les deux fichiers. La version guidée place une ou deux indications avant chaque solution et ajoute les rappels de cours. Sa longueur atteint environ 1,95 fois celle du brut. Les calculs de consommation, d’autonomie, de puissance, de couple et de résistance axiale ont été revérifiés avec les données du sujet.
