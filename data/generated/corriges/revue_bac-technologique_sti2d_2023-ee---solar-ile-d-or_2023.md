# Bac technologique STI2D — 2023-EE - Solar île d'Or 2023 · Revue du corrigé

## Sources et couverture

Relecture des deux versions, de Q1 à Q10, par confrontation aux dix pages du sujet 2023-20-EE. La version texte contient les questions, le tableau 1, le DTR5 et le DTR8. Elle indique les titres des autres documents ressources mais omet les figures qui portent leurs données. Les documents concernés ont été lus dans le PDF du même sujet présent dans le dépôt.

| Questions | Limite du texte et vérification sur le PDF |
| --- | --- |
| Q1–Q2 | Le diagramme du DTR1 (p. 6) fournit les exigences d'intégration paysagère et de matériaux, les dimensions de 6 m et 5 m ainsi que l'orientation sud à 20°. |
| Q3 | Le texte donne le facteur de division par dix, les 12 bits du CAN et les 47,25 V de la batterie. Le schéma du DTR2 (p. 7) donne la référence de 5 V et la voie CH2. |
| Q4 | Les DTR3 et DTR4 (p. 7) fournissent le repérage temporel et les niveaux de DOUT. Le bit nul précède les douze lectures utiles sur les fronts montants 13 à 24. |
| Q6 | Les cartes des DTR6 et DTR7 (p. 8–9) fournissent les ordres de grandeur. Les repères désignent des îles en bordure du domaine cartographié. À l'île d'Or, le repère éolien est en regard de la zone 3, au voisinage de la zone 4. Cette résolution suffit pour comparer les ressources des deux sites. |
| Q9–Q10 | Le DTR9 (p. 10) fournit le rendement photovoltaïque de 18,3 %, qui conditionne la production calculée et la conclusion. La surface active de 30 m² suit l'hypothèse du préau complètement recouvert demandée en Q9. |

## Points vérifiés et limites d'interprétation

- **Q3 et Q4.** La formule fournie donne 3 870,72 avant quantification. Pour Q3, l'arrondi à l'entier le plus proche donne 3 871. L'énoncé laisse le mode de passage à l'entier implicite. Une troncature donnerait 3 870. Le chronogramme de simulation du DTR4 donne 2 281 en Q4. La tension d'entrée utilisée dans cette simulation reste indéterminée.
- **Q5.** Le signe négatif du bilan du bois est celui du DTR5. La comparaison porte sur les impacts indiqués pour fabriquer un poteau de chaque type.
- **Q7 et Q8.** Le total du tableau 1 est de 4 128 Wh/j. Les 4 100 Wh/j employés en Q10 sont la valeur de référence donnée dans cette question. Le DTR8 donne la valeur globale la plus faible des trois mois occupés en août, à 6,55 kWh par mètre carré et par jour.
- **Q9 et Q10.** Le produit de l'irradiation par la surface donne 196,5 kWh/j. L'application du rendement donne 35,9595 kWh/j, arrondis à 36,0 kWh/j. La validation porte sur un bilan électrique journalier moyen à la sortie des panneaux. Le bilan thermique et la validation de l'autonomie sur des journées successives demanderaient des données complémentaires.
