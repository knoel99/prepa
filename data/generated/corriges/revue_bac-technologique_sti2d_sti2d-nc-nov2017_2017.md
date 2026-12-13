# Bac technologique STI2D — sti2d nc nov2017 2017 · Revue

## Périmètre

Les deux corrigés couvrent les **31 questions** du sujet 17ET2D, de Q1.1 à Q1.24 puis de Q2.1 à Q2.7. Les réponses à porter sur les DR1 à DR6 figurent dans les solutions correspondantes.

La rédaction s’appuie sur la lecture intégrale de `sujet.txt` et sur les figures du fichier `sujet.pdf` du même dossier d’annales. Les deux exemples publiés servent de modèles de présentation. La revue porte sur cette rédaction originale. Aucune copie antérieure n’a servi de base à une comparaison.

## Difficultés de lecture et corrections retenues

La gravité indiquée correspond à l’effet qu’aurait une lecture du seul texte extrait sur la réponse.

| Question | Difficulté dans la source | Gravité | Traitement retenu |
|---|---|---|---|
| Q1.2 et Q1.5 | Le DT2 attribue le repère E3 à « Informer » et à « Assister ». | Mineure | Conserver les deux fonctions par leur nom, sans créer de nouvel identifiant. Distinguer la prévision de l’analyse technique qui la rend possible. |
| Q1.4 | Les conditions du diagramme DT4 et les barres du DR2 manquent dans le texte. | Majeure | Croiser les pages 17 et 24 du PDF. Information le 3 avril à 18 h et 19 h, puis le 4 avril à 17 h, 18 h, 19 h et 20 h. Alerte le 5 avril à 20 h par persistance sur trois jours. |
| Q1.6 à Q1.8 | L’extraction perd la position des flèches et la légende de la simulation. | Majeure | Le mode 1 de la page 4 charge la main courante. Le DT5, page 17, montre la flexion et donne 67,448 MPa au maximum pour une limite élastique de 150 MPa. La valeur admissible est de 75 MPa. |
| Q1.9 et Q1.10 | Les cercles de validation de l’acier et du composite disparaissent du DR3 extrait. | Mineure | La page 25 confirme les résultats annoncés page 4. Comparer les impacts de production primaire par garde-corps après application de la limite de masse. |
| Q1.12 à Q1.16 | Les cotes du DT6 et les droites de l’abaque DR4 ne sont pas transcrites. | Majeure | Le plan de la page 18 donne 3 m sur 2 m et 2,40 m de hauteur. À 31 K d’écart, les lectures de la page 26 sont contrôlées par le calcul avec la résistance imposée de 1,2. |
| Q1.17 à Q1.19 | Le parcours de l’air et les niveaux des signaux ne figurent pas dans le texte. | Majeure | Sur le DR5, page 27, l’échantillon passe de B à AB dans V3, puis de A à AB dans V2. Le chronogramme de la page 9 confirme les états `0111` puis `0000` du calibrage automatique, suivis de `0100` pendant les 8,25 s de prélèvement. |
| Q1.23 | Les bits de la trame et les cases du DR6 sont absents du texte. | Majeure | Lire les tensions page 11 de B0 à B7 et les transcrire de B7 à B0 selon la page 28. Les octets hexadécimaux `31 33 2E 32` donnent `13.2` en ASCII. |
| Q2.4 et Q2.5 | La dernière phrase du DT13 parle de l’angle de la bobine tout en utilisant le rayon du galet. | Majeure | La figure de la page 21 place le codeur sur le galet. Associer les 63 impulsions à la rotation du galet de rayon 10 mm. Le rayon variable de la bobine sert au calcul de la vitesse en Q2.3. |
| Fin du dossier | La couverture annonce des plages de pages décalées et le texte de la dernière page contient une mention « DR7 » et « Question 2.19 ». | Mineure | Les documents techniques finissent page 22. Les six documents réponses visibles occupent les pages 23 à 28. La page 28 présente le DR6 de Q1.23. Le questionnaire de la partie 2 s’arrête à Q2.7. |

## Vérifications numériques

- **Q1.3.** Les classes du DT3 donnent 1 pour le dioxyde d’azote, 5 pour l’ozone et 3 pour les PM10. Le maximum est 5.
- **Q1.9.** La masse de calcul de 15,363 kg donne 3 072,6 MJ et 199,719 kg de dioxyde de carbone. Les deux corrigés arrondissent seulement les valeurs reportées dans le tableau.
- **Q1.12 à Q1.16.** Les 620 W des murs, 155 W du plafond et 90 W du plancher donnent 865 W. Avec 475 W de renouvellement d’air et 690 W d’apports électriques, il reste 650 W à fournir. Le DT7 donne 2 300 W à −10 °C et 3 600 W en froid pour 1 635 W requis.
- **Q1.19 à Q1.24.** Le volume atteint 275 mL. Le réglage couvre le seuil de 500 sur une étendue allant jusqu’à $524\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$. La conversion du code 271 et le décodage direct de la trame aboutissent tous deux à 13,2 ppb au dixième.
- **Q2.1 et Q2.7.** Sur 29 400 mm utiles, 1 336 dépôts occupent 29 380 mm au pas nominal. Un dépôt supplémentaire demanderait 29 402 mm. Même en réservant 23,1 mm par mesure, 1 200 mesures tiennent sur 27,72 m.
- **Q2.2 à Q2.6.** À 0,9 tr/min, la vitesse varie de 3,77 à 6,13 mm/s. Avec 63 impulsions sur 180 par tour, le galet avance de $7\pi\ \mathrm{mm}$ en périphérie. L’écart de la mesure de 22,5 mm est de 2,31 % par rapport à cette valeur théorique et de 2,27 % par rapport à la consigne de 22 mm.

## Incertitudes et conventions

- **Lecture du DR2.** Le 4 avril à 20 h, la barre dépasse de très peu le trait des $200\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$ sur le PDF agrandi. Cette heure est retenue sans attribuer de concentration exacte à la barre. Le DT4 ne précise pas le cas d’une moyenne exactement égale à 200. Cette lecture limite ne change pas le déclenchement de l’alerte du lendemain.
- **Lecture du DR4.** L’abaque donne des valeurs approchées. Le calcul avec $\phi=S\Delta T/R_{\mathrm{mp}}$ fixe les valeurs utilisées dans le bilan et explique de petits écarts possibles avec une lecture à la règle.
- **Numérisation.** Les codes 0 et 4 095 sont associés aux bornes de l’échelle. Le code 271 donne alors environ $34{,}68\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$ et 13,24 ppb. En divisant l’étendue en 4 096 plages, on obtiendrait environ $34{,}67\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$ et 13,23 ppb. Les deux conventions conduisent à la même résolution au millième et au même affichage au dixième. Le sujet permet de vérifier la résolution du CAN. Il ne donne pas de bilan d’incertitude de l’appareil complet.

Les figures nécessaires ont pu être lues dans le PDF local. Aucune question ne reste sans réponse.
