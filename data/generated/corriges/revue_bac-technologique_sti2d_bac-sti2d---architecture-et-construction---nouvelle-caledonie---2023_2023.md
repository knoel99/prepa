# Revue — Bac technologique STI2D — Bac STI2D - Architecture et Construction - Nouvelle Calédonie - 2023 2023

## Sources et couverture

Vérification des deux corrigés à partir de l'énoncé intégral dans sujet.txt et des figures du sujet.pdf de la même session, présents côte à côte dans le dépôt. Les repères de page ci-dessous sont ceux imprimés sur l'épreuve 23-2D2IDACNC1.

Les 29 questions suivent l'ordre du sujet dans les deux versions. La partie commune comprend 21 questions et la partie spécifique en comprend 8. Les éléments à reporter sur DR1, DR2, DR3, DR4 et DRS1 sont donnés sous forme de tableaux ou de consignes de tracé.

## Limites de l'extraction texte

| Questions | Limite de sujet.txt | Donnée ou repère vérifié dans le PDF local |
|---|---|---|
| Q1.2 | La figure 1 est réduite à sa légende. | En page 3, la liaison de l'usine au camion porte « alimente en biométhane ». |
| Q1.3 et Q1.4 | Les barres de DT3 sont omises. Le DR1 fournit la contribution de production multiflux de −1,25 million. | En page 10, lecture graphique d'environ 1,95 million pour le transport classique et 0,42 million pour le transport multiflux. L'axe zéro donne la référence et la production classique a une contribution nulle. Les totaux calculés à partir des barres sont eux aussi approchés. |
| Q2.3 et Q2.4 | Le croquis de la figure 2 et sa cote sont absents. Les pas de vis et les vitesses sont lisibles dans DT5. | En page 5, la cote de 1,5 m relie deux sacs orange successifs. Le croquis identifie aussi la référence du motoréducteur, qui correspond au modèle 1 de DT5. |
| Q3.1 à Q3.3 et Q3.9 | Les champs des deux trames sont transcrits. Les blocs de DT6 qui contiennent les codes et leur signification sont omis. | Le trajet des sacs est illustré dans DT1 en page 9. En page 12, DT6 donne la diffusion 0x00, la fermeture générale 0x15, l'adresse de chaîne 3 0x30, l'ouverture orange 0x01, la fermeture orange 0x11 et l'ouverture bleue 0x03. |
| Q3.4 à Q3.9 | Le texte conserve la durée de 104,16 µs et la configuration série. Les niveaux du chronogramme et le détail graphique de la figure 4 sont omis. | La figure 4 en page 7 donne l'ordre du bit 0 au bit 7. Le DR3 en page 17 donne la suite temporelle 1 0 0 0 1 0 0 0 et la position à compléter pour la parité. |
| Q4.1 à Q4.4 | Les intitulés de DT7 et les paramètres de DT8 sont lisibles. Le tableau des modules et les résultats de production sont en image, et les blancs du DR4 ont perdu leur agencement. | DT7 en page 13 donne le rendement approximatif de 15 % du module standard et identifie l'onduleur. Le DR4 en page 18 situe la mesure après conversion en alternatif. La ligne annuelle de DT8 en page 14 donne 48 575 kWh côté AC. |
| QA.1, QA.3 et QB.1 | Les valeurs de DTS1 sont extraites avec des fragments de légende. Le lien avec les courbes et les éléments de structure est plus lisible sur le dessin. | La page 23 associe 1,71 million de N·mm au maximum de moment de B2 et 16,7 mm à sa flèche. Le diagramme des efforts confirme les 1 088 N sur B3 déjà reportés dans le DRS1. |

## Vérification des résultats et choix de rédaction

- **Q1.1 à Q1.4.** Les masses 51 376, 67 184 et 79 040 t/an redonnent 197 600 t/an. La comparaison de DT3 porte sur l'énergie non renouvelable des deux scénarios complets. Elle cumule l'effet des changements de collecte et de carburant et comptabilise la contribution négative de production comme un crédit.
- **Q2.2, écart d'arrondi.** Avec le volume sphérique avant arrondi, le quotient de 90 m³ par le volume d'un sac vaut environ 1 375. Le chiffre de 1 384 correspond à l'emploi du volume arrondi à 0,065 m³ avec un nombre entier de sacs. La majoration demandée s'applique au chiffre fourni et produit 1 730 sacs. Le paramètre de 1 800 sacs est ensuite fixé par le sujet pour la cadence. La vérification porte sur le débit instantané, la durée journalière effective de tri étant indéterminée.
- **Q3.4 à Q3.9.** Onze intervalles à 104,16 µs donnent 1,14576 ms. Le DR3 comporte deux données à 1, d'où la parité 0. La remise en ordre du bit 7 au bit 0 donne 00010001, soit 0x11. La fermeture de la trappe orange isole le flux orange à l'arrivée du sac bleu. La possibilité d'inversions en nombre pair précise la portée réelle du contrôle de parité.
- **Q4.1 à Q4.4.** Le rendement des panneaux est celui de la ligne « Standard » du tableau. Le compteur totalise des kWh d'électricité AC. Les résultats vérifiés sont 14,4 % de rendement de chaîne, 9 229,25 € de recette annuelle, 16,25 ans de retour simple au centième et une économie annuelle de 3 886 kg de CO₂ avec le facteur imposé.
- **QA.1 à QA.4.** Le module de flexion selon l'axe demandé donne 39,0 MPa et un coefficient d'environ 6,02. La flèche de 16,7 mm dépasse les 16 mm admissibles. L'IPE 140 est une proposition fondée sur son moment quadratique supérieur. Sa flèche resterait à contrôler avec les caractéristiques du nouveau profilé.
- **QB.1 et QB.2, écart chiffré dans l'énoncé.** Les poids propres de la demi-poutre et du poteau sont respectivement 408,10 N et 385,53 N. Avec les 1 088 N du DRS1 et le coefficient 1,35, le calcul de B.1 donne 2 540,20 N au centième. B.2 impose 2 300 N. Les solutions donnent le résultat issu des données en B.1 et utilisent l'effort imposé de B.2 à B.4.
- **QB.2 à QB.4.** La pression d'appui direct se calcule sur les 34 cm² de section d'acier. Le pied nu dépasse la portance. La semelle se vérifie sur l'aire géométrique du carré, avec un côté minimal de 151,7 mm pour 2 300 N. Le côté de 160 mm est une proposition arrondie par excès. La vérification porte sur les dimensions en plan avec la pression moyenne du modèle du sujet.

## Contrôles de forme

Les deux fichiers possèdent l'en-tête et les sections demandés ainsi qu'une solution par question. Le guidé contient 37 indications placées avant les solutions. Sa longueur en caractères représente environ 1,93 fois celle du brut. Les trois livrables sont des fichiers Markdown UTF-8. Les délimiteurs des formules en bloc sont appariés et chaque formule en bloc comporte une seule relation. Le rendu des formules des deux versions a été vérifié localement avec KaTeX en mode strict.
