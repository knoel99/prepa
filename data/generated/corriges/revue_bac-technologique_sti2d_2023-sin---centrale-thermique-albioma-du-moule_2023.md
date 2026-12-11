# Bac technologique STI2D — 2023-SIN - Centrale thermique Albioma du Moule 2023 · Revue

La revue porte sur les deux corrigés rédigés à partir des huit pages du sujet 2023-08-SIN. Le fichier `sujet.txt` a été lu intégralement. Les diagrammes et tracés omis par l’extraction ont été consultés dans le `sujet.pdf` du même dossier. Les deux versions couvrent les dix questions dans l’ordre du sujet.

## Limites de l’extraction et vérifications des figures

| Document | Limite du fichier texte | Réponse contrôlée avec le PDF local |
| --- | --- | --- |
| DTR1, p. 5 | Le diagramme d’exigences est absent. | Q1, Gardel fournit la bagasse et reçoit de la vapeur et de l’électricité. Q2, la bagasse fournit 20 % de la puissance et le charbon 80 %. Q5, l’exigence « Biomasse » cite le bois et les déchets des forêts en complément de la bagasse. |
| DTR2 et DTR3, p. 6 | Les légendes sont présentes. Les vues du site et les liaisons entre équipements de cogénération sont omises. | Q1, la proximité se lit sur les vues du DTR2. La distance de communication est donnée dans l’énoncé de la Q6. Q2, le DTR3 confirme les deux sorties utiles, électricité et chaleur ou vapeur. |
| DTR6, p. 7 | Les axes figurent dans le texte, mais le tracé est absent. Les bornes de la calibration sont données dans l’énoncé. | Q6, l’interpolation affine donne 150 °C. L’horizontale à 12 mA et la projection sur l’axe des températures donnent la même valeur sur la droite du PDF. |
| DTR7, p. 8 | Le texte indique le mode semi-duplex et le nombre de fils. Le schéma du bus est omis. | Q8, le schéma confirme l’usage d’une paire commune à plusieurs appareils. |
| DTR8, p. 8 | Le format des champs et les positions D0 à D7 sont transcrits. Les niveaux du chronogramme sont absents. | Q9, la température dépend de la lecture du chronogramme. PF a seulement D0 à 1 et pf a D0, D1 et D2 à 1. Le décodage donne 263 °C. Les sept octets et leur encadrement sont déductibles du texte, soit 70 bits et 70 µs au débit imposé. |

## Hypothèses du chiffrage et cohérence des réponses

- **Q3 et Q4.** Les calculs utilisent les masses du scénario à 60 MW. Le rendement de 34,4 % suppose que ces masses sont consommées sur une année de 365 jours de fonctionnement continu à la puissance donnée. Si les 60 MW désignent la seule puissance électrique, ce rapport correspond au rendement électrique et le calcul du rendement global demanderait aussi la chaleur valorisée.
- **Q7.** Le prix unitaire est appliqué au mètre de fil de cuivre. Les 100 boucles de 500 m représentent 50 000 m de câble à deux conducteurs, soit 100 000 m de fil et 25 000 €.
- **Q8 à Q10.** Les 24 750 € économisés correspondent au métrage de cuivre de transmission dans le modèle à une paire commune sur 500 m. Le DTR4 donne une capacité de 32 émetteurs et 32 récepteurs. Avec ces interfaces, les 100 capteurs demandent une segmentation. Le coût complet dépend de l’implantation, des répéteurs et des raccordements. Le débit de 1 Mbit/s sert à calculer la durée d’une réponse en Q9. La validation du débit à 500 m relève du dimensionnement de la liaison.
