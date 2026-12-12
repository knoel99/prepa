# Revue du corrigé — Bac STI2D 2024 ITEC - Nouvelle-Calédonie - Radiateur Q-RAD

## Périmètre de la relecture

L’énoncé `24-2D2IDITECNC1` a été lu en entier, des consignes jusqu’au DRS2.3. Les deux versions suivent les 26 questions du sujet, soit 16 pour la partie commune et 10 pour la partie spécifique. `sujet.txt` fournit le texte de référence. Les compléments graphiques viennent de `sujet.pdf` dans le même dossier du dépôt. Les pages indiquées ci-dessous suivent la pagination imprimée du sujet.

## Figures et données

| Questions | Limite de l’extraction texte | Traitement dans les deux corrigés |
| --- | --- | --- |
| Q1.3 et Q1.4 | Les rôles du processeur et du dissipateur sont décrits au DT1.1. Les liaisons représentées dans les diagrammes sont perdues à l’extraction. | Les diagrammes DT1.3 et DT1.4 et les flèches du DR1.2 (p. 9, 10 et 14) permettent de confirmer les composants et l’ordre des quatre flux demandés. |
| Q2.1 et Q2.2 | Les dimensions de la fenêtre sont conservées. La capture des paramètres du Mur 2 et les champs du DR1.3 sont incomplets dans le texte. | Les noms `long_mur*haut_mur`, `larg_beton` et `coef_cond_beton` viennent de la capture du DT1.5 (p. 11). Le DR1.3 (p. 15) confirme les deux champs à compléter pour une vitre. |
| Q2.3 | L’extraction ne restitue aucune des trois courbes. | La comparaison reprend les courbes du DT1.7 (p. 12). La ligne de consigne y apparaît vers 19 °C, tandis que la mise en situation annonce 19,5 °C. L’analyse se réfère à la consigne tracée. Les valeurs extérieures sont des lectures approchées. |
| Q2.4 et Q2.5 | Les branches du DR1.4 et les courbes du DR1.5 sont perdues à l’extraction. Les cases remplies à 6 h 45 et à 9 h restent lisibles dans le texte. | L’ordre des tests a été vérifié sur le DR1.4 (p. 15). Les températures et les transitions restantes ont été lues sur le DR1.5 (p. 16). Les lectures proches d’une graduation, notamment vers 8 h, et les heures de bascule sont approchées. La dernière consigne visible est prolongée jusqu’à 11 h, borne demandée. |
| Q2.9 et Q2.10 | Le DT1.9 conserve les axes et les étiquettes. Les contours des domaines restent invisibles dans le PDF local, en particulier pour la vérification du seuil strict de 10 €/kg sur les alliages de cuivre. | Le filtre graphique est expliqué. Les trois familles attendues sont déduites par recoupement du nombre demandé, des étiquettes du DT1.9 et des familles renseignées au DT1.10 (p. 13). Le calcul d’empreinte s’appuie sur les trois entrées lisibles du tableau. |
| QA.1 et QA.2 | Les exigences détaillées, la masse et la disposition des pivots sont absentes ou incomplètes dans le texte. | Les diagrammes et la vue éclatée (p. 18, 22 à 24) donnent l’équipement et les liaisons, reportés avec les conventions du DRS2.1 (p. 28). Le diagramme DTS2.1 place la masse de 550 g dans le bloc « Structure », avec les dimensions du drone. Elle est interprétée comme la masse du drone pour QA.2 à QA.5, conformément au calcul demandé. |
| QA.3 à QA.5 | La formule de portance et une partie des coordonnées passent dans le texte. L’aire d’une pale est contenue dans l’image du DTS2.4. | L’aire de 259,94 mm² est relevée p. 25. Les directions des forces suivent le dessin du DTS2.4 et l’axe vertical du DRS2.1. Les deux poussées de paire de QA.5 utilisent les relations arrondies données dans la question. |
| QB.2 et QB.3 | Le texte donne les durées et les accélérations. Il conserve le rendement de la batterie et perd les cases du schéma énergétique. | Les tracés de vitesse et d’accélération se déduisent des données cinématiques et des axes du DRS2.2 (p. 28). Les fonctions et les trois autres rendements sont vérifiés dans le DRS2.3 et le DTS2.1 (p. 29 et 22). |
| QC.1 et QC.2 | La cote, les maxima de simulation et l’étendue des domaines de matériaux sont inaccessibles dans le texte. | La cote de 5 mm vient de la coupe A-A (p. 24). Les maxima de 0,5187 mm et de 10,32 MPa sont relevés aux extrémités hautes des échelles du DTS2.5 (p. 26). Le DTS2.6 (p. 27) permet de proposer une famille. L’identification d’une nuance précise exige ses propriétés propres. |

## Choix d’interprétation

- **Q1.2 — Critères de comparaison.** Le signe de la ligne « Puissance » valorise la capacité de chauffe maximale disponible. Évaluer la puissance appelée minimale à service rendu donné correspondrait à un autre critère. Le signe d’économie d’énergie porte sur le réemploi de chaleur quand calcul et chauffage sont tous deux nécessaires. Les données du dossier permettent de comparer les plages de surface et le prix d’achat. Une comparaison de la consommation de chauffage à service identique demanderait une mesure ou une durée de marche.
- **Q2.4 — Domaine du palier à 40 %.** La rédaction de la dernière ligne du tableau laisse le cas d’un écart compris entre 0 et 0,5 °C sans règle explicite. Le DR1.4 comporte trois tests et affecte le palier de 40 % au dernier « non ». Cette branche couvre donc tout écart inférieur ou égal à 0,5 °C. Le chronogramme de Q2.5 reprend cette règle.
- **Q2.6 — Conversion en jours.** Les 2 125 kWh résultent de 5 000 h à 425 W. Les 212,5 jours utilisent les 10 kWh par jour imposés, valeur moyenne arrondie du sujet.
- **Q2.7 — Réseau et trame.** Le nombre d’hôtes est calculé pour 192.168.23.0 avec un masque à 24 bits. Le décodage de la trame donne 192.168.0.22 pour son adresse source. Le troisième octet appartient à chacun des exemples respectifs.
- **QA.2 et QA.5 — Repère et symétrie.** Sur la vue coplanaire du DTS2.4, le poids est dessiné vers le bas suivant l’axe vertical $y$, alors que la colonne imprimée place la composante non nulle en troisième position. Les corrigés reprennent la verticale du dessin et du DRS2.1. À la Q A.5, le partage égal au sein de chaque paire suppose la symétrie des positions et des actions suivant $z$.
- **QC.2 — Sens des seuils.** Le coefficient de sécurité impose une limite élastique minimale de 30,96 MPa. La masse autorisée impose une masse volumique maximale d’environ 1 059 kg·m⁻³. La contrainte maximale et le jeu utilisés restent ceux du cas de charge simulé.

## Contrôles de cohérence

Les conversions de base, d’aire, de volume et de puissance ont été recalculées. Les valeurs communes aux deux textes comprennent notamment les 1 890 impulsions, le gain de 37 %, le rendement de 45,9 % et le seuil de masse volumique de 1 059 kg·m⁻³. Le partage des poussées en QA.5 restitue le poids avant arrondi et la décélération de QB.2 ramène la vitesse à zéro à 7,5 s.

Les schémas à compléter sont décrits par leurs liaisons, leurs flèches ou les coordonnées temporelles de leurs tracés. Les relevés graphiques et les hypothèses associées sont identifiés dans les réponses concernées.
