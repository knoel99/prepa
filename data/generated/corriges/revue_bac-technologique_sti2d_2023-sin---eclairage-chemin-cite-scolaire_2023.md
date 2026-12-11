# Revue — Bac technologique STI2D — 2023-SIN - Eclairage chemin cité scolaire 2023

## Sources et limites de lecture

Les deux corrigés ont été rédigés à partir du texte intégral du sujet, code 2023-02-SIN, et des figures du PDF conservé dans le même répertoire source. L’extraction texte conserve les légendes des figures et des DTR. Les valeurs inscrites dans les diagrammes, les tableaux et les captures ont été relevées dans le PDF local.

| Questions | Limite de l’extraction texte | Lecture vérifiée dans le PDF |
| --- | --- | --- |
| Q1 et Q5 | Le contexte suggère l’énergie solaire et annonce les 10 h. Le nombre de candélabres et la valeur de l’espacement restent à lire dans le DTR2. | DTR1 et DTR2, p. 7. Le rayonnement du Soleil est l’apport primaire. L’Id 1.6 indique 16 candélabres avec au plus 20 m d’espacement. L’Id 1.4 fixe l’autonomie à 10 h. |
| Q2 et Q4 | Une surface arrondie de 0,65 m² est donnée en Q4. Les dimensions exactes et le rendement restent à lire dans la fiche. | DTR3, p. 8. La fiche donne 1 195 × 541 × 35 mm et un rendement de 13,1 % pour le module de 85 Wc. |
| Q3 et Q4 | Le texte indique le mois et l’unité de l’irradiation. Les valeurs mensuelles figurent dans le tableau. | DTR4, p. 8. La valeur 0,89 kWh par mètre carré et par jour se lit à l’intersection de « Globale (IGP) » et de « déc ». |
| Q6 | L’exemple de la figure 4 est transcrit. Les niveaux de la figure 5 et la table ASCII restent à lire. | Figures 4 et 5, p. 4, puis DTR5, p. 9. Les huit bits relevés dans l’ordre temporel sont 1, 1, 1, 1, 0, 0, 1, 0. Le code s’écrit 0100 1111 en binaire et correspond à « O » majuscule. |
| Q7 et Q8 | La durée mesurée et les entrées du tableau de normalisation n’apparaissent pas dans le texte. | Figure 6, p. 5, puis DTR6, p. 9. L’écart affiché est de 104,0 µs. La ligne nominale la plus proche est celle de 104,167 µs, à 9 600 bauds. |

## Vérification des réponses

- **Q4 et Q5**. Le produit de l’irradiation par la surface imposée donne 0,5785 kWh par jour avant conversion photovoltaïque. Le rendement ramène la production à environ 76 Wh par jour en moyenne en décembre. Le calcul d’autonomie utilise les 85 Wh donnés pour la batterie le 21 décembre. Les 7 h 05 min supposent une puissance de 12 W constante, les 85 Wh disponibles pour les seules LED et des pertes négligées. Le DTR1 mentionne la veille, dont la puissance et la durée restent inconnues.
- **Q6 à Q8**. Le bit de poids faible arrive en premier. Le code remis dans l’ordre des poids vaut 79 en décimal. La vitesse calculée à partir de la mesure est d’environ 9 615 bits par seconde. À la vitesse normalisée de 9 600 bauds, un octet de données occupe dix intervalles de bit avec l’encadrement série. Les 960 octets par seconde supposent des trames consécutives.
- **Q9 et Q10**. Le masque laisse 254 adresses attribuables après réservation des adresses de réseau et de diffusion. Le nombre maximal de candélabres suppose que ces adresses leur sont toutes attribuées. La comparaison économique, environnementale et sociétale est qualitative. Une comparaison chiffrée demanderait notamment les coûts, les durées de vie et l’origine de l’électricité du réseau.
