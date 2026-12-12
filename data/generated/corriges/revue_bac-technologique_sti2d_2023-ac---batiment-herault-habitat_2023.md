# Bac technologique STI2D — 2023-AC - Bâtiment Hérault habitat 2023 · Revue

## Sources de la relecture

La rédaction couvre les dix questions de l’oral de contrôle 2023-17-AC. Elle s’appuie sur la lecture intégrale de `sujet.txt` et sur la consultation de `sujet.pdf`, fourni dans le même dossier. La revue vérifie les données lues dans le dossier technique et ressource, les calculs et les conclusions des deux versions.

## Limites de l’extraction texte

| Questions | Donnée absente ou partielle dans `sujet.txt` | Traitement à partir du PDF local |
| --- | --- | --- |
| Q1 et Q2 | Le diagramme des exigences et les caractéristiques des modules n’apparaissent pas. La référence de 290 Wc est annoncée plus loin dans l’énoncé. | Figure 5, page 7, et tableau 1, page 8. L’objectif de puissance est de 49,28 kWc. Les 172 modules de 285 Wc atteignent 49,02 kWc et ceux de 290 Wc atteignent 49,88 kWc. La sélection de la première référence satisfaisant l’objectif explique le choix annoncé. |
| Q3 | Les notes sur la convention d’orientation et l’albédo sont transcrites. Le plan et les valeurs des champs de CALSOL manquent. | Figure 6 et tableau 2, page 8. La flèche du nord sert à orienter le plan. Le sens d’exposition et la valeur de +45° sont repris du paramétrage CALSOL. Le choix de 5° est vérifié face à la limite du DTR1. L’albédo de 0,2 est traité comme une hypothèse de simulation. |
| Q4 | La surface, le rendement de l’onduleur et les pertes sont transcrits. L’irradiation annuelle IGP et le rendement du module manquent. | Tableaux 1 et 2, page 8. Lecture de 17,74 % et de 1 524 kWh·m⁻²·an⁻¹. Le calcul applique le rendement de module à la surface captante de 252,84 m² donnée par la figure 3. |
| Q6 et Q7 | L’extraction donne le plafond de 144 et la production de 50. Elle omet le Bbio, son plafond, les valeurs des cinq postes et les données du bilan BEPOS. | Figure 7 et tableau 3 tels qu’ils apparaissent page 9, complétés par le DTR1, page 7. Lecture de 87,8 et 168 points pour le Bbio, et des cinq valeurs dont la somme donne 78,60. La case Cep du tableau 3 est laissée à calculer et le plafond affiché est 144. Le DTR1 fournit les usages supplémentaires de 100 et l’écart autorisé de 130. |
| Q9 | Les autres couches et la relation de résistance thermique sont transcrites. Les caractéristiques inscrites sur l’étiquette de l’isolant manquent. | Figure 8, page 10. L’étiquette donne 180 mm, 0,030 W·m⁻¹·K⁻¹ et une résistance déclarée de 6,00 m²·K·W⁻¹. Les deux premières valeurs permettent de retrouver la troisième. |

Les réponses aux Q5, Q8 et Q10 s’appuient sur les données et consignes explicites du texte. La photo de façade contextualise l’isolation par l’extérieur, dont les avantages se justifient à partir de la composition décrite.

## Points de cohérence vérifiés

- **Q4 et Q5.** Le produit de l’irradiation, de la surface et des facteurs de rendement donne environ 60 414 kWh d’électricité finale par an. La conversion avec 2,30 et 2 940 m² donne environ 47,26 kWhep·m⁻²·an⁻¹. Les 50 kWhep·m⁻²·an⁻¹ sont la valeur fixée par l’énoncé pour les questions suivantes. La référence de 157 en Q5 est la moyenne de bureaux indiquée dans le sujet.
- **Q7.** Le Cep est calculé sur les cinq postes réglementés, puis comparé à 144. Le bilan demandé par le DTR1 inclut en plus les usages des occupants et déduit la production. Il s’établit à 128,60 pour un seuil strict de 130. Le choix de la production imposée est décisif dans ce calcul. En reprenant la valeur normalisée calculée à la Q4, on obtiendrait environ 131,34, au-dessus du seuil.
- **Q9.** Le calcul de la résistance totale tient compte du plâtre, du béton, de l’isolant, de la lame d’air et des deux résistances superficielles regroupées dans les 0,17 m²·K·W⁻¹. Le résultat de 6,46 m²·K·W⁻¹ dépasse le minimum de 5,40.
- **Q10.** La consommation totale supposée vaut 178 dans ce scénario. L’économie de façade de 0,9 est commentée comme une amélioration isolée. Avec la production retenue de 50, le déficit à combler pour atteindre le seuil de zéro est de 128 kWhep·m⁻²·an⁻¹.
