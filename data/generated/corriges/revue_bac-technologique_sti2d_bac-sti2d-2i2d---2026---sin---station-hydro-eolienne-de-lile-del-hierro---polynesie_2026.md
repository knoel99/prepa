# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - SIN - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Revue du corrigé

**Rédaction** · GPT-6.2 Sol max · vitesse standard

## Périmètre

Le corrigé a été rédigé à partir de `sujet.txt`, lu en entier, et des figures du `sujet.pdf` présent dans le même dossier. Le sujet porte le code **26-2D2IDSINPO1**. Les 32 questions repérées, 20 pour la partie commune et 12 pour la partie spécifique, sont traitées dans les deux versions. Les numéros de page ci-dessous suivent la pagination imprimée du sujet.

## Limites de l’extraction texte et lectures du PDF

| Questions | Limite de l’extraction et vérification dans le PDF |
|---|---|
| Q1.1 à Q1.3, Q2.2, Q2.5 | Les textes du diagramme DT1 et les valeurs des DT2–DT3 sont dans les figures des pages 10 à 12. Le PDF donne les exigences, la capacité prévue de 556 000 m³, les altitudes de 714 et 54 m, les 150 000 m³ du bassin inférieur, les dimensions de 264,19 et 113,78 m et les quatre turbines de 2,83 MW. |
| Q2.1 | Le texte de la page 16 donne les constituants et les énergies à placer. Les emplacements et la succession des fonctions figurent dans le DR1, retranscrit sous forme de tableau. |
| Q3.1 à Q3.4 | Le graphique DT4 et les chiffres du tableau DT5 sont absents de l’extraction de la page 13. Les mois extrêmes et les productions mensuelles et annuelles ont été relevés dans le PDF. Les facteurs d’émission du DT6 sont lisibles dans le texte. Le seuil renouvelable et la réduction de CO₂ demandée viennent du DT1. |
| Q5.1 à Q5.4 | Le réseau, les adresses et la courbe de conversion figurent dans les DT8–DT9, page 15. Le masque est contrôlé à partir du /20 et du besoin de 2 500 machines du DT1. La droite du DT9 donne 51,5 °C pour le code 103 par interpolation. |
| Q A.1 à Q A.5 | Le PDF montre les traitements et la communication du DTS1 (p. 22), les sens de parcours et la trame CIBus (p. 19), ainsi que la rose du DRS1 (p. 28). Les temps sont aussi imprimés dans le tableau du DRS1 extrait en texte. Le groupe `31128` est relevé dans la trame du PDF. |
| Q A.6 et Q A.7 | Le pseudo-code à trous du DRS2 (p. 29) et le programme DRS3 (p. 30) sont des figures. Les compléments conservent les fonctions de lecture, les noms des variables et la structure des gabarits. |
| Q B.1 à Q B.5 | Le PDF donne les intitulés et numéros de couche dans le DTS2 (p. 23), les références de commande du DTS6 (p. 27) et les liaisons à compléter des DRS4–DRS5 (p. 31–32). Le tableau de capacité du DTS5 est lisible dans le texte. |

## Points vérifiés et limites de l’énoncé

- **Q1.3.** Le volume de 360 714 m³ est une estimation dans le modèle rectangulaire avec une profondeur de 12 m. La marge d’environ 3 % par rapport au volume demandé s’apprécie dans ce modèle.
- **Q2.4, Q3.4 et Q4.4.** La consommation annuelle de 42 GWh sert à l’autonomie moyenne sur 365 jours. Pour comparer les émissions à production constante en 2024, la référence tout diesel utilise les 63 677 MWh du DT5. L’introduction V2G parle d’un passage de deux à quatre jours et la Q4.4 donne une autonomie initiale de trois jours. Le dimensionnement de la Q4.4 porte sur les deux jours supplémentaires explicitement demandés à 5,2 MW.
- **Q4.3 et Q4.4.** Le plafond de 80 % est une profondeur de décharge, qui réserve 20 % de la capacité totale. Les trajets sont déduits du budget de décharge de 32,8 kWh. Pour le dimensionnement, la valeur de 23 kWh par voiture est imposée et l’effectif est arrondi au supérieur.
- **Q A.2 à Q A.4.** Le DTS1 décrit les temps en microsecondes. Leur conversion en secondes donne des composantes en m/s. Les parcours les plus rapides indiqués à la page 19 vont vers le sud et vers l’ouest. Le tracé de la vitesse pointe donc vers 240° et la direction météorologique de provenance vaut 60°. L’arrondi supérieur des composantes sert au tracé.
- **Q A.6 et Q A.7.** La formule à un argument du DRS2 utilise le quadrant du cas étudié et nécessite une composante N–S non nulle. Le DRS3 lit une ligne contenant les champs `SPD:` et `DIR:`. La trame CIBus de Q A.5 utilise son propre format.
- **Q B.2 et Q B.3.** Le RS-422 satisfait le critère de cinq récepteurs pour la tour d’après le DTS5. Des réponses de plusieurs esclaves sur une paire partagée justifient le RS-485. Le sujet étiquette la troisième liaison à la fois « Can-Bus » et « RS485 ». Le choix **PCM-3680** suit le repère RS-485 et les quatre ports RS-422/485 de la fiche. Pour du CAN natif, le DTS6 ne documente aucune carte unique couvrant directement les trois liaisons. La variante **PCM-3680I** est décrite avec deux ports CAN isolés.
