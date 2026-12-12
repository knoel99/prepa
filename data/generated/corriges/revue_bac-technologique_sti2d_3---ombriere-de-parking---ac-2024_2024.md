# Revue du corrigé — Bac technologique STI2D — 3 - Ombrière de parking - AC 2024 2024

## Périmètre

Rédaction originale à partir des dix pages de l’extraction `sujet.txt` de l’oral de contrôle 2024-30-AC, puis relecture interne des deux corrigés. Les deux versions traitent les questions 1 à 10 dans leur ordre et reprennent les intitulés des deux parties du dossier de travail.

## Limites de l’extraction texte

Le texte contient les légendes des figures, avec des données graphiques absentes de l’extraction. La consultation du `sujet.pdf` local de la même épreuve a permis de vérifier les lectures suivantes. Les étapes de lecture et de calcul figurent dans les solutions.

| Questions | Figure vérifiée dans le PDF local | Donnée utilisée |
| --- | --- | --- |
| Q1, Q4 et Q5 | DTR1, figures 2 et 3, p. 5 | Services de l’ombrière, charpente métallique, poteaux en béton, puissance crête de 390 Wc par panneau et objectif de 327 000 kWh/an. |
| Q2 | DTR2, figure 5, p. 6 | Quatre zones de 24,10 m sur 11,20 m et deux zones de 21,70 m sur 11,20 m. Les voies et l’allée centrale se trouvent hors des rectangles cotés. |
| Q6 | DTR7, figure 8, p. 9 | Préfixe /24 et quatre adresses déjà attribuées, dont celle du routeur sur le LAN. La figure présente un adressage partiel. Les 250 ajouts possibles correspondent à l’inventaire représenté. |
| Q7 | DTR8, figure 10, p. 10 | Deux forces opposées, alignées sur l’axe du poteau et dirigées vers l’intérieur. Le modèle est celui d’une compression centrée. |

## Points vérifiés et conventions retenues

- **Q2.** L’application de l’article 40 suit le cadre du DTR3 et le périmètre de l’exercice. Le seuil de 1 500 m² s’applique aux 1 565,76 m² obtenus. La couverture minimale de 782,88 m² correspond à la moitié de cette surface.
- **Q3.** Le DTR4 affiche 1 358 kWh/m² dans la colonne « Année ». La somme des douze valeurs mensuelles affichées vaut 1 357 kWh/m². Les deux corrigés prennent le total annuel explicite comme donnée de référence.
- **Q4 et Q5.** Le croisement des DTR1 et DTR5 sélectionne le rendement de 20,40 % de la variante 390 Wc. L’énergie reçue par les 1 200 m² est multipliée par ce rendement, ce qui donne 332 438,4 kWh sur un an. La Q5 prescrit 327 000 kWh pour la comparaison des émissions.
- **Q5.** Le DTR6 donne une moyenne RTE pour la production électrique française en 2022 et un facteur solaire sur le cycle de vie. Le gain de 4,905 t de CO₂ par an correspond à la comparaison demandée avec ces facteurs.
- **Q8 et Q9.** Les charges surfaciques du DTR8 donnent 81,46224 kN avant arrondi, soit 81,46 kN au centième ou 81,5 kN au dixième. La Q9 prescrit 81,50 kN. La surface de toiture est notée $S$ et l’aire de la section du poteau $A_{\mathrm{p}}$ pour lever l’ambiguïté du DTR8, qui emploie $S$ pour les deux. La vérification à 1,15 MPa et le coefficient de sécurité d’environ 21,7 portent sur la compression centrée dans le modèle fourni.
