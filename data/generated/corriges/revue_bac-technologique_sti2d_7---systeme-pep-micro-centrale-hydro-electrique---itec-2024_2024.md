# Revue — Bac technologique STI2D — 7 - Système PEP micro-centrale hydro-électrique - ITEC 2024 2024

## Sources et périmètre

Le corrigé est une rédaction originale des neuf questions de l'oral de contrôle, code 2024-10-ITEC. Les dix pages de l'extraction locale `sujet.txt` ont été lues en entier. Le `sujet.pdf` conservé dans le même dossier a servi à vérifier les figures et les données graphiques manquantes dans l'extraction. La revue porte sur les deux versions du corrigé.

## Vérification des réponses

| Question | Éléments lisibles ou déductibles dans `sujet.txt` | Apport des figures du PDF et limites |
| --- | --- | --- |
| Q1 | La suppression du circuit de commande à huile justifie les bénéfices liés aux fuites et à la consommation de fluide. | Le DTR2 (p. 6) restitue les numéros et intitulés des ODD 6 et 12. Le bénéfice concerne la commande de l'injection. |
| Q2 | Les données permettent de calculer $529\,200\ \mathrm{W}$ à débit maximal et de valider le classement en micro-centrale. | Le contour Pelton de la figure 2 (p. 3) manque dans l'extraction. Le point de fonctionnement, $250\ \mathrm{L\cdot s^{-1}}$ et $270\ \mathrm{m}$, y est bien inclus. |
| Q3 | Les légendes du DTR3 et la description du vérin permettent de reconnaître les deux repères et leurs fonctions. | Le BDD du DTR4 (p. 7) confirme les intitulés **Vérin électrique** et **Capteur de fin de course**, ainsi que la composition du vérin et la présence de deux capteurs. |
| Q4 | Les quatre propositions donnent l'ordre logique de la séquence de fermeture. | Le tracé du DTR5 (p. 8) confirme l'association A–2, B–1, C–4 et D–3 ainsi que les deux branches de retour. |
| Q5 | La ligne 1L du DTR6 et la course de 80 mm donnent un temps nominal de $2{,}67\ \mathrm{s}$. | Le DTR7 (p. 9) fixe le seuil à 3 s. Le calcul suppose la vitesse tabulée sur toute la course. |
| Q6 | Le DTR8 fournit les trois forces et les directions verticales en A et B. Cela suffit à écrire les deux conditions d'équilibre en C. | Le schéma du DTR1 (p. 6) permet de visualiser les droites d'action et les bras de levier. |
| Q7 | Le texte donne le coefficient 1,6 et le cas de dimensionnement en ouverture. La valeur de contrainte maximale dépend de l'échelle de simulation. | Le DTR9 (p. 9) indique $1{,}649\times10^8\ \mathrm{N\cdot m^{-2}}$. Après conversion et application du coefficient, on obtient $263{,}84\ \mathrm{MPa}$, arrondis à $264\ \mathrm{MPa}$. |
| Q8 | Le seuil de $300\ \mathrm{MPa}$ et le caractère logarithmique des axes sont donnés. | La liste des familles repose sur le DTR10 (p. 10). La fonte nodulaire apparaît sous le même intitulé à deux endroits. Au voisinage de la ligne de seuil, le zinc la franchit de peu et l'argent reste légèrement en dessous à la lecture graphique. Une fiche de nuance est nécessaire pour garantir une valeur. |
| Q9 | Le remplacement de la commande à huile explique le bénéfice sur le risque de fuite. Le contrôle mécanique de l'axe se fonde sur la contrainte simulée et sur le coefficient de sécurité. | Le DTR7 précise les exigences de résistance à la corrosion et d'empreinte carbone. Le DTR10 classe les familles selon les émissions de production primaire par kilogramme. Le choix de l'inox est argumenté à l'échelle du dossier et reste soumis à une nuance atteignant $300\ \mathrm{MPa}$. L'effort au pointeau est évalué avec le levier et la biellette idéalisés dans la position étudiée. |

## Points de vigilance

- **Unités et seuils.** Le débit doit être converti en litres par seconde pour l'abaque et la formule du sujet. Le seuil de $300\ \mathrm{MPa}$ est une donnée de sélection à la Q8. Le calcul du coefficient de sécurité à la Q7 conduit à environ $264\ \mathrm{MPa}$.
- **Effort d'injection.** Le DTR8 situe les $4\,130\ \mathrm{N}$ à l'entrée du levier. La comparaison avec les $500\ \mathrm{N}$ exigés sur le pointeau utilise la multiplication d'effort déduite du DTR1, dans le modèle statique idéal. Aucune valeur de marge sur l'ensemble de la course n'est déductible des documents.
- **Corrosion et carbone.** Le DTR10 donne des plages de limites élastiques et l'empreinte de la production primaire. La corrosion dépend de la nuance et du milieu. Des nuances d'autres familles, notamment parmi les alliages de cuivre, pourraient convenir si ces critères étaient documentés. Le DTR1 donne le 316L de plusieurs autres pièces, sans caractériser la limite élastique de l'axe B. Les éléments fournis permettent de comparer la production primaire des matériaux par kilogramme et d'identifier le risque de pollution par huile supprimé. Un bilan carbone comparatif des deux commandes exigerait des données de cycle de vie.

Les deux versions suivent la numérotation de Q1 à Q9. Les calculs de puissance, de durée et de limite élastique ont été recalculés à partir des données du sujet. Les limites portent sur la précision des lectures proches du seuil et sur la portée des modèles de l'épreuve.
