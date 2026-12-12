# Bac technologique STI2D — sti 2d polynesie remplacement 2017 2017 · Revue

## Périmètre

Le texte intégral de l’épreuve 17ET2DPNC2 a été lu, y compris le dossier technique DT1 à DT13 et les documents réponse DR1 à DR5. La rédaction s’appuie sur `sujet.txt` pour les consignes et les données textuelles et sur le `sujet.pdf` présent dans le même dossier pour les éléments graphiques. La revue porte sur le corrigé original rédigé à partir de cet énoncé.

## Lectures graphiques et limites

| Questions | Limite de l’extraction texte | Vérification sur le PDF local |
| --- | --- | --- |
| 1.1 et 1.23 | Le DT2 extrait donne le titre du diagramme. | Page 12, les deux branches placent la limitation à 45 kWh d’énergie primaire par m² et par an et l’apport photovoltaïque à 10. Le bilan cible de 35 est celui de la conception. |
| 1.2 à 1.4 | Les flèches du schéma de supervision et les paliers de consommation du DT3 sont absents du texte extrait. | Page 13, le schéma confirme la collecte et l’archivage centralisé. Le classement se lit sur les paliers d’énergie finale en 2011, avec chauffage RT, bureautique puis éclairage RT. |
| 1.13 | Le texte conserve les gardes du DT6 et les libellés « oui » et « non » du DR3. Les liaisons graphiques sont nécessaires pour en lire la logique. | Pages 16 et 25, les solutions remplissent les deux losanges et les deux rectangles aux emplacements du DR3. Elles expliquent le cas d’égalité propre à chacun des deux documents. |
| 1.14 | Le texte du DR4 conserve les légendes sans restituer les courbes ni les niveaux du capteur. | Page 26, le début de la chute de la température intérieure et le passage du niveau 1 au niveau 0 coïncident vers 15 min. L’instant donné a la précision d’une lecture graphique. |
| 1.16 | La disposition des couches et les nombres du tableau des résistances superficielles sont incomplets dans l’extraction. | Pages 6 et 17, les deux coupes permutent le béton et l’isolant. Pour la paroi verticale, les résistances superficielles valent 0,13 et 0,04 m²·K/W. |
| 1.18 | Les échelles du DT8 sont transcrites. La localisation des zones claires dépend des clichés. | Page 18, la comparaison qualitative s’appuie sur les bandes claires aux nez de dalle et les contours de baies. Les échelles propres à chaque cliché limitent la comparaison quantitative. |
| 1.20 et 1.21 | Le DT9 et le DR5 transcrits donnent les noms des articulations et l’échelle des forces, sans leurs positions graphiques exploitables. | Pages 19 et 27, les supports et les sens se déduisent du dessin et de l’équilibre. Les valeurs de 2 500 N en B, 750 N en D et 1 250 N par tirant sont des approximations de construction à l’échelle. |
| 2.4 et 2.5 | Le texte du DT13 conserve les repères de tension mais perd la forme et la polarité des courbes. | Page 22, la sortie DC-AC présente des commutations et une crête positive repérée à 325 V. Le DC-DC présente deux niveaux permanents positifs d’environ 280 V à l’entrée et 325 V à la sortie. |

## Choix de lecture de l’énoncé

- **Q1.7.** L’adresse 172.20.25.45/16 désigne l’automate auquel est relié le capteur. Les deux rendus de l’identifiant d’hôte, 25.45 et 6 445, représentent les mêmes 16 bits.
- **Q1.12.** La précision demandée est traitée comme une résolution de codage au degré sur la plage complète. Les 51 niveaux couvrent les deux bornes. La précision de la mesure dépend aussi du capteur.
- **Q1.13.** Les gardes du DT6 sont strictes. À température intérieure égale à la consigne et fenêtre fermée, le diagramme d’états conserve l’état courant. L’algorithme à compléter du DR3 réunit ses branches « non » vers la commande d’arrêt, ce qui impose l’arrêt à l’égalité dans la transcription proposée.
- **Q1.16 et Q1.17.** Le calcul porte sur le béton et l’isolant avec les deux résistances superficielles, conformément au périmètre de la Q1.16. La Q1.17 prend la valeur de 5,3 prescrite par l’énoncé et l’unité m²·K/W du DT7. Le flux surfacique et la puissance sur 1 m² sont explicités.
- **Q1.20 à Q1.22.** Le bilan statique utilise la résultante verticale de 2 400 N imposée dans le dossier sujet. La vérification en traction utilise la valeur majorée de 1 600 N par tirant, avec la section et la limite élastique de l’acier S-275-JR.
- **Q2.1.** Les 31 jours et le total électrique mensuel du DT11 déterminent une énergie solaire quotidienne moyenne sous les rendements donnés. Une valeur propre à un jour précis demanderait son relevé de production.
- **Q2.2 et Q2.6.** Le cartouche du DT1 présente 211 panneaux de 245 Wc et une production de 43 273 kWh par an. La puissance crête a été calculée avec les données explicites de la partie 2, soit 216 panneaux de 240 Wc. Le total de 2012 provient des douze valeurs de production réelle du DT11.
- **Q2.4 et Q2.5.** Le dernier bloc du DT10 porte « AC-DC ». Les questions 2.4 et 2.5 et le DT13 décrivent la succession DC-DC puis DC-AC. La crête de 325 V se lit sur le tracé. Le calcul avec un facteur $\sqrt{2}$ est donné sous la condition d’une tension sinusoïdale de 230 V efficaces.
- **Q2.7 à Q2.10.** Les 45 200 kWh électriques de 2012 donnent 116 616 kWh d’énergie primaire selon l’équivalence fournie. Les facteurs environnementaux s’appliquent aux 7 200 kWh électriques réels d’août. Les produits obtenus, 640,8 kg de CO₂ et 24,48 g de matières hautement radioactives à longue durée de vie, sont donnés avant arrondi dans les deux corrigés.
