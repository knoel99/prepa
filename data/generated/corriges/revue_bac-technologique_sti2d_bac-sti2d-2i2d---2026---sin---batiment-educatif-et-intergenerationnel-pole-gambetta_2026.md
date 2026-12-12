# Revue du corrigé — Bac STI2D-2I2D SIN 2026, pôle Gambetta

## Périmètre

Relecture des deux versions de la rédaction originale de l’épreuve 26-2D2IDSINME2. Les 30 pages numérotées ont été lues dans `sujet.txt`, y compris les documents techniques et les documents réponses des deux parties. Les figures ont été vérifiées dans le `sujet.pdf` local. Les numéros ci-dessous suivent les pages imprimées sur le sujet.

Le corrigé couvre **24 questions dans la partie commune et 11 dans la partie spécifique**, en comptant les deux occurrences de la question 3.7.

## Écarts relevés dans le sujet

| Repère | Constat | Incidence | Traitement dans les corrigés |
| --- | --- | --- | --- |
| 3.7, p. 6 et 7 | Le calcul d’élévation de température et la lecture des courbes portent le même numéro. | Repérage des réponses. | Les deux titres Q3.7 sont conservés, dans l’ordre du sujet. |
| 4.1, DT6 p. 13 et DR2 p. 17 | Quand $T_1>T_2$, le premier losange du DR2 renvoie à une nouvelle mesure. Le DT6 exige alors l’arrêt. Le test $T_2<20\,^\circ\mathrm{C}$ dépend aussi de l’issue d’autres tests dans le DR2. | Écart de commande. Un free-cooling actif peut se maintenir dans une situation qui impose son arrêt. | Les cinq cases sont complétées d’après le DT6. La logique proposée teste chacune des conditions d’arrêt avant le démarrage et conserve l’état dans les autres cas. |
| B.3, p. 21, DTS4 p. 26 et DRS5 p. 30 | La formule est renvoyée à un DTS5. Elle figure dans la suite du DTS4. La trame de l’énoncé commence par `0x00`, alors que le DTS4 et le DRS5 attendent `0xFF`. | Écart de référence et trame rejetée par le code fourni. | Les octets de mesure `0x01` et `0xD6` donnent 470 ppm au décodage. Le diagnostic de la trame imprimée est donné séparément. |
| B.4, p. 21 et DRS3 p. 28 | Le DRS3 porte le libellé « Question B.3 ». Le losange central contient déjà le test `CO₂ > 800 ppm`, également proposé dans la liste pour compléter le premier. | Erreur de renvoi et branche centrale inaccessible après l’échec du premier test sur la même mesure. | Les cases et actions sont remplies selon la liste. Un premier seuil de 900 ppm, issu de la partie C, est proposé pour rétablir la progression 600, 800, 900 ppm. Cette proposition corrige le schéma gradué. La partie C commande ensuite la fenêtre avec une hystérésis propre. |
| C.2–C.3, DRS5 p. 30 | La fonction `lireCO2()` renvoie `-1` en cas d’échec. Cette valeur est inférieure au seuil bas. | Le programme peut fermer la fenêtre avec le message « Air sain » à la suite d’une lecture invalide. | Les trois blancs du code sont complétés. La conclusion précise le comportement sur les mesures valides et le cas de la valeur d’erreur. |

## Figures et limites de lecture

| Repère | Limite du texte extrait | Vérification dans le PDF et conclusion |
| --- | --- | --- |
| 1.1–1.2, DT1 p. 9 | Le diagramme d’exigences est réduit à son titre. | Le diagramme et ses notes donnent le public des espaces, l’ouverture de la ludothèque à tous et l’accès libre aux aménagements extérieurs de l’agora. |
| 3.3–3.7, DT4 p. 11 | Les indications portées sur le plan sont hors du texte extrait. | Les brise-soleil sont repérés BSO. La grande salle accueille danse et gymnastique. Sa surface est de 66 m² et sa hauteur sous plafond de 2,80 m. |
| Seconde 3.7, p. 7 | L’extraction donne les axes et la légende. L’écart de température requiert la lecture des courbes. | L’écart se lit entre deux ordonnées prises à la même heure. Vers 17 h, le PDF donne environ 32 °C et 30,5 °C, soit un gain voisin de 1,5 °C. Les valeurs des courbes sont des lectures graphiques approchées. |
| 4.1, DR2 p. 17 | Les cases et l’enchaînement des branches sont graphiques. | Les emplacements des tests sont identifiés sur le DR2. La vérification des chemins révèle l’écart avec le DT6 détaillé ci-dessus. |
| 4.5–4.6, DR3 p. 18 | Le texte conserve la valeur à coder, puis le titre du tableau de soufflage. Les valeurs du tableau restent dans la figure. | Le PDF confirme l’ordre MSb vers LSb demandé dans les cases. À la ligne 20 % d’humidité et à la colonne 30 °C, le tableau indique 17,8 °C. |
| B.1–B.2, DTS3 p. 25 et DRS2 p. 27 | L’extraction conserve les titres et les blancs des cases. | Le PDF relie les capteurs, la carte, les avertisseurs, le contrôle centralisé et la motorisation. Quatre emplacements sont à renseigner pour les grandeurs et signaux dans le DRS2. |
| B.4, DRS3 p. 28 | Le texte donne les éléments du tableau, le test central étant dans le dessin. | Le PDF confirme l’existence de trois losanges successifs et du test 800 ppm déjà imprimé dans le deuxième. |
| C.1, DRS4 p. 29 | Le texte extrait donne uniquement le titre du document réponse et le numéro de question. | Les flèches du PDF situent le seuil bas à gauche, le seuil de référence au centre et le seuil haut à droite. Le code fixe les comparaisons strictes aux deux seuils de déclenchement. |

## Vérifications de fond

- **Eau, Q2.2 à Q2.5.** Le débit nominal du robot donne environ 24,1 min et 289 L par lavage. Le bilan annuel prend les 300 L par lavage fixés par l’énoncé. Il compare 600 L de besoin à 1 094,4 L récupérables par an et à une capacité de 1 000 L. La disponibilité aux dates prévues dépend du stock réel.
- **Thermique, Q3.1 à Q3.7.** Les calculs utilisent la surface totale de 3,44 m², le coefficient de la fenêtre entière et le débit d’un local sportif hors piscine. Les flux de transmission et de ventilation vont vers la salle dans les conditions proposées. L’élévation de 4,85 °C résulte du modèle qui attribue l’apport à l’air.
- **Pilotage, Q4.2 à Q4.7.** Les réponses du DR2 sont Non, Non, Oui, Oui. La trame du DT8 comporte six octets selon le découpage fourni. Dans le DR3, les deux bits à 1 de `00010100` imposent un bit de parité paire à 0. Le respect des températures de confort se vérifie sur la température ambiante, tandis que le tableau de l’Adiabox donne la température d’air soufflé.
- **Capteurs, QA.2.** Les cotes préimprimées du DRS1 sont reprises. Les autres cotes traduisent qualitativement les descriptions du DTS2, qui indique des écarts de mesure et des appréciations de coût. Le signe du coût est choisi au vu de ces descriptions, en l’absence de tarifs chiffrés.
- **Alerte et ventilation, QB.3 à QC.3.** La lecture de 470 ppm, les seuils de 600 et 800 ppm pour les alertes et les seuils de 700 et 900 ppm pour la fenêtre correspondent à des rôles distincts. Les bornes de la bande d’hystérésis conservent l’état précédent avec les comparaisons strictes du code.
