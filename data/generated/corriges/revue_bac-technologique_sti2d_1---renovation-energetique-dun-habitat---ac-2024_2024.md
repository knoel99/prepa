# Revue — Bac technologique STI2D — 1 - Rénovation énergétique d’un habitat - AC 2024 2024

## Périmètre

La rédaction et la vérification couvrent les dix questions de l’oral de contrôle 2024-28-AC et les documents DTR1 à DTR12. L’extraction texte a été lue en entier. Les valeurs et les tracés omis par l’extraction ont été vérifiés dans le PDF du sujet présent dans le dépôt. [Extraction texte](../../../../sources/annales/bac-technologique_sti2d_1---renovation-energetique-dun-habitat---ac-2024_2024/sujet.txt), [sujet PDF](../../../../sources/annales/bac-technologique_sti2d_1---renovation-energetique-dun-habitat---ac-2024_2024/sujet.pdf).

## Limites de l’extraction texte

| Questions | Éléments omis ou désalignés | Lecture vérifiée dans le PDF |
|---|---|---|
| Q1–Q2 | Les valeurs du diagramme DTR1 et les seuils de l’échelle DTR2 sont omis. | Page 5. Les cinq postes valent 1 404, 28 091, 68 822, 23 877 et 18 260 kWh/an. Les seuils utilisés sont plus de 450 kWh/m²/an pour G et de 91 à 150 kWh/m²/an pour C. |
| Q3 | Le paramétrage DHCP est lisible. Les adresses déjà attribuées sur la topologie sont omises. | Page 6. Le dernier octet 70 est libre dans le schéma et appartient à la plage de 10 à 109. |
| Q4–Q5 | La cote du côté oblique, les directions du DTR4, le poids et les dessins du DTR6 sont omis. | Pages 7 et 8. Le côté oblique est coté à 10,6 cm, la droite d’action est horizontale en A et oblique en B. Le poids est libellé à 120 daN. |
| Q6–Q7 | L’extraction conserve les températures du DTR8 et du DTR9 avec des associations spatiales incertaines. | Page 9. Le simple flux assure l’extraction mécanique. Le double flux prend l’air à −7 °C, extrait à 18 °C, insuffle à 10,5 °C et rejette à 0,5 °C. |

## Écarts du sujet et conventions retenues

- **Q4 — incohérence d’unité dans le DTR5.** La cote de 10,6 cm multipliée par l’échelle imprimée de 12 N par centimètre donne 127,2 N. Le poids du DTR4 et du DTR5 vaut 120 daN, et sa composante verticale est équilibrée par le seul effort en B. Le côté du poids mesure graphiquement environ 10 cm. Le poids et le triangle conduisent ainsi à 12 daN par centimètre et à 127,2 daN en B, soit un écart d’un facteur dix avec la lecture littérale. Les deux valeurs sont présentées dans les corrigés, avec leur justification. L’échelle en daN par centimètre est une interprétation de cohérence du dossier.
- **Q5 — sens de la composante axiale en B.** La catégorie « traction oblique » est celle du DTR6 pour une droite inclinée. L’équilibre place l’effort du mur sur la VMC en B vers le haut et vers l’extérieur du mur. L’action réciproque sur le mur a une composante axiale d’appui et une composante de cisaillement. Les corrigés indiquent cette nuance et vérifient le choix de la cheville sur la borne de 130 daN fournie par la question.
- **Q6–Q7 — arrondi de reprise.** Le calcul en simple flux donne 2 125 W. Les comparaisons avec les 637,5 W du double flux utilisent les 2 100 W prescrits pour la suite, d’où une baisse de 69,6 %.
- **Q8–Q9 — durée et tarifs.** Le calcul annuel prend 365 jours de fonctionnement continu à la puissance indiquée. Cette hypothèse restitue aussi les 95,5 kWh de la VMC simple flux. Le retour simple utilise les 510 kWh/an supplémentaires, les 1 720 kWh/an économisés et les tarifs de l’énoncé à gain annuel constant.
- **Q10 — domaine d’emploi du modèle.** Les DTR8 et DTR9 étudient 250 m³/h. Le DTR12 indique un maximum de 210 m³/h dans le domaine d’emploi de la référence 11023474. Le résultat thermique compare les deux principes au débit de l’étude. La validation de la référence à ce débit reste à établir. Les températures du DTR9 déterminent le bilan de Q7, tandis que le DTR12 affiche une efficacité thermique constructeur de 96 %.

## Contrôles numériques

Les deux versions donnent 140 454 kWh/an et 511,7 kWh/m²/an avant travaux, puis 123,9 kWh/m²/an après travaux. Les classes G et C et la conclusion de location suivent le barème et la condition de l’énoncé. Le choix de la DUOPOWER 10 × 50 s’appuie sur une charge recommandée de 215 daN en béton de classe au moins C20/25. Les calculs électriques donnent 605,3 kWh/an et 509,8 kWh/an de surconsommation, puis un gain net de 63,32 €/an et un retour simple de 110,55 ans.
