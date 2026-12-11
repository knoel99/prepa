# Bac technologique STI2D — Le sujet STI2D de Polynésie Juin 2015 au format Pdf 2015 · Revue

## Périmètre de la relecture

Le texte complet de l’épreuve 15ET2D a été lu jusqu’au DR3. Les figures, les tableaux et les repères absents de `sujet.txt` ont été vérifiés dans `sujet.pdf`, présent dans le même dossier d’annales. La rédaction est originale. Aucune copie antérieure ni aucun corrigé officiel ne sert de référence.

| Repères du sujet | Repères des corrigés | Réponses à porter sur les documents |
|---|---|---|
| I.1.1 à I.1.4 | Q1 à Q4 | DR1, comparaison des navires en Q3 |
| I.2.1 à I.2.18 | Q5 à Q22 | DR2, phases en Q7 et bilan journalier en Q9 |
| I.3.1 à I.3.4 | Q23 à Q26 | DR1, manœuvres en Q24. DR3, deux états en Q25 |
| II.1 à II.6 | Q27 à Q32 | Calculs et conclusions sur la copie |

Les deux questions intitulées « Synthèse » restent des conclusions argumentées à l’intérieur de cette épreuve technique. **Les 32 questions sont traitées dans chaque version.**

## Écarts et décisions de correction

### I.2.5 et I.2.12 — Incohérence numérique importante dans le DT6

Le graphe n° 2 s’achève à 2 min 12 s. Une puissance moyenne de 8 000 W durant 132 s correspond à 293,3 Wh. La légende donne 338 Wh par trajet, valeur qui correspondrait à environ 152 s à cette puissance. Le dossier ne permet pas d’identifier laquelle des données est fautive.

Les deux corrigés utilisent **338 Wh** pour les trajets sans éco-conduite, car le DT6 donne directement l’énergie que la question I.2.5 demande de reporter à la journée. Ce choix conditionne la marge de **105,6 Wh** obtenue pour 216 traversées sans apport solaire.

Sur le graphe n° 1, les 5 600 W pendant 152 s donnent 236,4 Wh. L’écart avec les **237 Wh** de la légende est compatible avec la précision de lecture du temps. À cette puissance, 237 Wh correspondent à 152,36 s. Les deux corrigés reprennent également la valeur de la légende pour ce mode.

### I.3.3 et I.3.4 — Portée du test de neutre

Le DR3 teste les manettes du poste demandé sur chaque branche. La notice de la page 7 impose le neutre des quatre manettes avant et pendant le retournement. Les réponses distinguent les deux cases à remplir après rotation, propres à A et B, de la consigne générale de sécurité. Le clignotement lent et le maintien des moteurs à l’arrêt s’appliquent aux deux cases. Le flash avant la prise de commande et le clignotement rapide pendant la rotation correspondent à d’autres moments.

### II.2 à II.4 — Deux nuances de lecture sans effet sur la conclusion

L’extrait de la page 8 prescrit une pente inférieure à 5 %. Son illustration inclut la valeur limite. Le seuil retenu pour la comparaison est de 5 %, soit 2,86° environ. L’exception de 0,50 m ne couvre pas les 3 m de la passerelle.

Le DT11 cote les 3 m à l’horizontale, tandis que l’énoncé indique la longueur de la rampe. Le dénivelé est de **100 mm**, différence entre 716 et 616 mm. Avec une projection horizontale de 3 m, l’arctangente donne 1,909°. Avec une longueur inclinée de 3 m, l’arcsinus donne 1,910°. L’angle vaut **1,91°** dans les deux lectures au centième de degré.

## Figures absentes ou dégradées dans le texte

| Source du PDF local | Questions | Lecture vérifiée et limite |
|---|---|---|
| DT1 et DT3, p. 10 et 12 | Q2 à Q4 | Le « Ferry-boat » pèse 11 t à vide et possède deux moteurs de 15 kW. Le DT1 indique 30 t pour le « César » sans préciser son chargement. La comparaison ne chiffre donc pas un gain énergétique à partir des seules masses. |
| DT6 et DR2, p. 15 et 20 | Q7 à Q9 | Les positions des séparations et les pics de 18 et 15 kW sont des lectures approchées. Le premier pic correspond à la mise en vitesse et le dernier au freinage. |
| Modèle p. 4, DT3 et DT7 | Q10 à Q13 et Q16 | Les 16 panneaux de propulsion de 220 Wc et de rendement 13,8 % sont distincts des 8 panneaux de service. Le maximum de juin est lu à environ 18 kWh par jour. Les 17,9 kWh de juillet figurent sur la sortie du modèle. |
| DT3 et DT9, p. 12 et 16 | Q14 à Q16 | Le tableau de la STM 5-140 MR donne 6 V et **136 Ah**. Le nombre 140 du modèle ne fournit pas la capacité nominale. Le graphe de durée de vie donne seulement trois couples décharge et nombre de cycles. |
| DT4 et DT5, p. 13 et 14 | Q17 | Les repères dégradés du texte se lisent de 1 à 4 dans le PDF. La prise de quai est en alternatif. Les trois autres points sont en continu, avant la conversion destinée aux moteurs. |
| DT8, p. 16 | Q20 et Q21 | Les douze valeurs, décembre compris, totalisent 493. La moyenne est arithmétique faute de consommations mensuelles pour la pondérer. |
| DT2, DR1 et DR3, p. 11, 19 et 21 | Q23 à Q26 | Les cinq couples d’angles et les deux boucles du diagramme sont restitués en tableaux. Les manœuvres suivent les modes du DT2. |
| Pages 8 et 9, DT11 p. 18 | Q27 à Q32 | Les dessins donnent les mobilités, les hauteurs, le sens positif de l’axe vertical et la formule de flèche à mi-portée. Les conclusions concernent les seuls critères de l’énoncé. |

## Contrôles numériques et éditoriaux

- **Autonomie.** Les 64 batteries de chaque parc fournissent 384 V. Pour les deux parcs, 104 448 Wh nominaux donnent 73 113,6 Wh utilisables. Les profondeurs nettes de 69,9 %, 49,0 % et 31,9 % supposent une charge initiale complète et, pour le dernier cas, la pleine utilisation de la production simulée. Aucun coefficient de perte supplémentaire n’est fourni.
- **Bus CAN et émissions.** L’octet 4 de la trame 612 est `F3`, soit 243 en décimal et 24,3 V. Le courant maximal de la trame 618 exige 501 valeurs. Avec la moyenne non arrondie du DT8, les 4 400 kWh économisés représentent 180,77 kg équivalent CO₂ par an. Cette estimation porte sur l’électricité du réseau évitée.
- **Passerelle.** La charge répartie de 7 000 N/m donne un déplacement de −4,07 mm à mi-portée. La comparaison porte sur sa valeur absolue, inférieure à 10 mm.
- **Forme.** Numérotation et repères vérifiés dans l’ordre de l’énoncé. Les huit tableaux communs coïncident. Le guidé comporte 45 indications réparties sur les 32 questions. Les formules des deux versions ont été contrôlées avec le moteur KaTeX du dépôt.
