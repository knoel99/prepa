# Revue du corrigé — 26-SCIPCJ1ME1, session 2026

## Périmètre

Relecture de la rédaction originale à partir du sujet intégral. Le texte couvre les 19 pages numérotées du sujet et les trois documents réponses. Les deux versions traitent les 17 questions de sciences de l’ingénieur, les 7 questions de l’exercice A et les 7 questions de l’exercice B. Les deux séries Q1 à Q7 conservent leur numérotation sous leur titre d’exercice.

## Limites du texte et vérifications dans le PDF du dépôt

Les diagrammes d’exigences, plusieurs tracés de courbes et les chronogrammes sont absents ou incomplets dans `sujet.txt`. Le PDF présent à côté du texte a permis de vérifier les éléments ci-dessous. Les pages indiquées correspondent aux numéros imprimés sur le sujet.

| Questions | Figure ou document | Lecture et précision retenues |
| --- | --- | --- |
| Q1.1, Q1.6 | Figure 3, p. 4 | Déjaugeage à 8 nœuds, masses de 100 et 90 kg, autonomie de 2 h à 10 nœuds et énergie stockée de 5,7 kWh. |
| Q1.2, Q1.4 | DR1, p. 13 | Positions et sens des axes, rotation positive antihoraire et cases du tableau à renseigner. Les actions et les signes sont reportés dans des tableaux Markdown. Le radical et le facteur $\frac12$ de Q1.2 sont vérifiés sur la p. 6. |
| Q1.3 | Figure 7, p. 7 | Correspondance entre les courbes et les correcteurs. Les cotes finales de 0, −0,35 et −0,30 m sont des lectures graphiques. |
| Q1.7, Q1.8 | Figure 8, p. 8 | Puissance d’environ 2,0 kW à 10 nœuds, ce qui borne la précision de l’autonomie calculée. |
| Q1.9, Q1.10 | Figures 10 et 11, p. 9, et DR2, p. 14 | Résistances de 22 et 2 kΩ, tension maximale de 56 V, lectures d’environ 50 V et 49 V aux deux seuils. Les codes déduits héritent de l’approximation graphique. |
| Q1.13, Q1.17 | Figure 12, p. 10 | Exigences de 1° pour le volant et d’au moins 20 envois par seconde pour chaque information. |
| Q1.14 | Figure 15, p. 11, et DR3, p. 15 | Niveau de B relevé sur les fronts montants de A dans les deux sens. |
| Q1.15 | DR3, p. 15 | Les huit fenêtres de modulation sont lisibles. La dernière fenêtre, marquée d’un point d’interrogation, demande de calculer le bit de parité. |
| Exercice A, Q1, Q5 à Q7 | Figures 2 et 3a–3b, p. 16 et 17 | Orientation des axes, position proche de 0,185 m et accélération voisine de 4,7 m·s⁻². Le choix des points et l’épaisseur des tracés limitent la précision de la pente. |

## Hypothèses et conventions contrôlées

- **Q1.2** — La masse volumique utilisée est la valeur usuelle de l’eau douce, $1{,}0\times10^3\ \mathrm{kg\,m^{-3}}$. Le sujet donne son symbole. Le calcul compte les deux foils avant et le foil arrière, en accord avec les trois surfaces décrites.
- **Q1.4** — La variation d’immersion est signée comme une variation de cote verticale, selon l’exemple prérempli en première ligne. Le signe positif correspond donc à une remontée du foil et à une diminution de la profondeur mesurée en valeur absolue.
- **Q1.9 et Q1.10** — Les nouveaux seuils sont calculés à partir du rapport exact du pont, $1/12$. Ce rapport donne à pleine charge une tension proche de 4,67 V, tandis que le DR2 indique 4,66 V. Le couple fourni 4,66 V et 953 concorde avec un étalonnage aux extrémités sur les codes 0 à 1023, suivi d’un arrondi. La convention du pas d’un CAN idéal découpant 5 V en 1024 intervalles conduit aussi à 4,89 mV à la précision affichée et peut décaler légèrement les codes estimés.
- **Q1.11 et Q1.14** — Les signatures des fonctions du DR2 et du DR3 sont écrites en Python valide. Les programmes conservent les interfaces de lecture et d’affichage fournies. Les deux seuils d’alerte sont inclus dans les tests et le seuil de 30 % est évalué en premier.
- **Q1.16** — Trois pauses se trouvent à l’intérieur d’une salve. La quatrième appartient à la période de répétition puisque l’émission est continue. Le calcul de la cadence utilise cette période, mesurée entre deux débuts de salve.
- **Exercice A, Q4 et Q7** — La comparaison est faite avec la valeur $4{,}92\ \mathrm{m\,s^{-2}}$ de la modélisation explicitement fournie.
- **Exercice B, Q5 à Q7** — La conduction est comptée comme une perte pour l’air et la puissance de la climatisation comme une puissance reçue négative. Après la panne, le calcul conserve le système « air de l’habitacle » et emploie sa capacité thermique. L’estimation à une heure est conditionnée par l’hypothèse d’un flux conductif constant.
