# Bac technologique STI2D — Bac STI2D 2026 - EE - Centre Hospitalier Sens - Métropole Réunion Mayotte 2026 · Revue du corrigé

## Périmètre

Les 27 pages numérotées du sujet 26-2D2IDEEME1 ont été lues dans `sujet.txt`, y compris les documents techniques et les documents réponses. Les figures utiles ont été vérifiées sur le `sujet.pdf` du même dossier. Les numéros de page ci-dessous sont ceux imprimés sur le sujet.

Les deux versions couvrent les **38 questions** dans l’ordre de l’énoncé. Les réponses aux DR1 à DR5 et aux DRS1 à DRS3 sont transcrites dans les solutions par positions, tableaux ou valeurs à reporter.

## Limites de l’extraction texte

| Question et document | Limite du texte | Lecture vérifiée sur le PDF |
|---|---|---|
| Q1.2 · DR1, p. 14 | La liste numérotée est lisible, mais la position et les liens des ovales se perdent à l’extraction. | Le patient est relié à l’ovale supérieur (n° 2). Le cas principal est au centre (n° 1). Le cas lié à l’accès sécurisé et à la stabilité est en dessous (n° 3). |
| Q1.5 · DT2, p. 10 | L’intitulé est extrait sans l’échelle des effets du bruit. | Le repère de 65 dB est dans la bande « fatigue ». Le DT2 situe la zone de haut risque à partir de 85 dB. |
| Q3.1 à Q3.3 · DT6 et DR2 à DR4, p. 12 et 15 | Le DT6 fournit la convention FSK dans le texte. Le signal du DR2 et les limites des cases du DR4 sont graphiques. | La lecture par intervalles donne `0 00010010 1` puis `0 10000010 1`. Les octets utiles, réécrits poids fort en tête, donnent `48` et `41` en hexadécimal, à reporter avant les caractères G et E du DR4. |
| Q4.1 à Q4.7 · DR5, p. 16 | L’extraction conserve le titre sans le schéma. | L’ordre des blocs, leur équipement et les repères des flèches ont été vérifiés. P₂ est la puissance de rotation à l’entrée de la transmission et P₃ sa puissance mécanique de sortie. Le rendement global du schéma couvre la carte, le moteur et la transmission. |
| QB.1 et QB.2 · DTS1, p. 22 | Les repères d’accès sont dissociés des cotes et du tracé des gaines. | MM2 dessert le FATO à 11,28 m et le sous-sol à −6,28 m. La différence donne 17,56 m, utilisée dans le calcul de l’énergie mécanique. |
| QB.3 et QB.4 · DTS2 et DRS3, p. 23 et 27 | Les graduations du rendement sont présentes sans les barres correspondantes. | L’entraînement Gearless est identifié par la figure 2. Sa barre de la figure 3 atteint 0,80. Le rendement du moteur donné sur le DRS3 est 0,85. |
| QB.5 et QB.6 · DTS2, p. 23 | L’extraction conserve l’intitulé de la figure 4 sans les mesures. | La colonne à 100 % donne 26,5 A en montée et 17,9 A en descente. Le rapport dans le sens descente sur montée est utilisé avec les 110 Wh du DRS3. |

## Points d’interprétation

- **Q2.2–Q2.3.** Les 3 m du DT3 sont pris comme espacement maximal. Le calcul de 2,37 m s’applique à une implantation régulière des 26 balises. Avec les seuls effectifs donnés, le contrôle de chaque espacement réel reste à vérifier.
- **Q3.2–Q3.3.** Le DR3 parle des « deux derniers octets », alors que les cases à remplir sur le DR4 précèdent G et E. Les corrigés gardent l’ordre des deux blocs du DR2 et placent les deux lettres dans les cases du DR4 prévues à cet effet.
- **Q3.4.** Le préfixe F-H établit la catégorie civile certifiée selon le tableau du DT5. La dernière phrase de ce document impose aussi une condition sur l’exploitant, Sécurité civile ou Gendarmerie. Faute d’information sur cet exploitant, le « oui » des corrigés porte sur le critère de catégorie.
- **Q4.8–Q4.9.** L’énoncé dit qu’un cycle « consomme 60 Wh », puis fixe le rendement à 0,30 pour la suite. L’usage du rendement conduit à interpréter les 60 Wh comme énergie utile, soit 1 200 Wh pour vingt cycles et 4 000 Wh à tirer des batteries. Le minimum est alors de cinq batteries. Si les 60 Wh désignaient l’énergie électrique mesurée en sortie des batteries, le minimum serait de deux batteries. Les six batteries annoncées suffisent dans les deux lectures.
- **QB.3–QB.6.** Le calcul de montée avant arrondi donne environ 110,655 Wh. Le DRS3 fixe la valeur de travail à 110 Wh, cohérente avec deux chiffres significatifs. C’est cette valeur qui donne environ 74,3 Wh en descente et 1 843 Wh pour dix cycles.
- **QC.2–QC.5.** La puissance crête est calculée avec la moyenne journalière de décembre et le besoin imposé de 3 kWh par jour. La réserve de 48 heures correspond à un parc initialement chargé, dimensionné à −10 °C avec une décharge maximale de 50 %. La valeur de 295 Ah est l’arrondi supérieur du minimum lorsqu’on exprime la capacité installée en ampères-heures entiers.
