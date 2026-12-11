# Bac technologique STI2D — Polynésie Ecole SIN 2023 2023 · Revue du corrigé

## Périmètre

La transcription du sujet 23-2D2IDSINPO1 a été lue en entier. Les deux versions traitent les 17 questions de la partie commune et les 12 questions de la partie spécifique SIN dans leur ordre d’origine. La rédaction s’appuie directement sur le sujet. Les données graphiques manquantes dans le texte ont été lues dans le PDF du même sujet présent dans le dépôt. Les numéros de page ci-dessous sont ceux imprimés sur le sujet. [Transcription du sujet](../../../../sources/annales/bac-technologique_sti2d_polynesie-ecole-sin-2023_2023/sujet.txt) · [PDF du sujet](../../../../sources/annales/bac-technologique_sti2d_polynesie-ecole-sin-2023_2023/sujet.pdf)

## Figures et limites de la transcription

| Repère | Donnée vérifiée et limite de lecture |
|---|---|
| Q1.1–Q1.3, Q1.8 et Q1.17 · DT1, DT2, p. 9–10 | La transcription donne surtout les titres des diagrammes. Le PDF restitue les exigences de facture, d’accessibilité, de surcharge (10 kg·m⁻²) et d’éclairement (300 lx), ainsi que les embranchements qui conduisent à la RT globale. |
| Q1.3 et Q1.7 · DT4, p. 12 | Le texte donne le descriptif des deux scénarios. Les résultats chiffrés et le verdict de conformité ont été relevés dans les tableaux du PDF. Pour le rapport de la Q1.7, la colonne « Chauffage » du scénario 2 donne 188,176 et 53,841 kWh d’énergie primaire par m². |
| Q1.6 · DR2, p. 20 | La description de A, B et C figure dans le texte. Le schéma du PDF permet de les placer dans les cadres du bas, de gauche et de droite au-dessus de A respectivement. |
| Q1.7 · DT6, p. 14 | Les créneaux du chauffage sont visibles dans le PDF. Le comptage donne 23 puis 5 impulsions. La durée de 305 s est une moyenne donnée par le sujet, ce qui rend les durées cumulées estimatives. |
| Q1.10 · DT8, p. 16 | Le graphique de coût global et les repères de rachat sont dans le PDF. Les valeurs à dix ans, environ 20 €, 25 € et 80 €, sont des lectures approchées pour les lampes de l’exemple. |
| Q1.11–Q1.16 · formule p. 7 et DT9, p. 17 | Le PDF rétablit le cosinus du demi-angle, mal transcrit, et donne le flux initial de 2 200 lm, l’ouverture de 120°, l’efficacité de 107 lm·W⁻¹ et la puissance absorbée de 20,5 W. Le DT9 comporte aussi une ligne distincte « Faisceau du luminaire » à 90°. |
| Q1.13 et Q1.17 · DT10, p. 18 | Le texte restitue les quatre effectifs. Les cartes du PDF situent les isolux et permettent de choisir la configuration à 41 luminaires pour la zone centrale. La lecture porte sur les zones d’activité visibles et la précision dépend des niveaux tracés. |
| QA.1–QA.3 et QA.6 · DTS1, DTS2, DRS1, figure 3, p. 23, 27–28 et 34 | Les constituants, les messages et l’emplacement des champs à compléter sont lisibles dans le PDF. Le schéma équivalent de la figure 3 fixe la relation entre le photocourant et la tension. |
| QA.5 · DTS3, p. 29 | Le texte donne le mot binaire et décrit la gradation. Dans le graphique du PDF, l’ordonnée 180 correspond à environ 30 % en abscisse. Cette valeur est une lecture de l’abaque de l’épreuve. |
| QB.2 et QB.5 · DTS5 et aperçu du DTS7, p. 31–32 | Le tableau du PDF indique 16 384 réseaux de classe B et 65 534 hôtes par réseau. L’aperçu du formulaire fournit les valeurs saisies 250 et 300. La méthode, la cible et les noms des champs sont aussi lisibles dans le code transcrit. |

## Contrôles de fond et choix de rédaction

- **Cadre thermique.** La Q1.2 suit la branche « RT globale » du DT2. La Q1.3 exploite les critères thermiques donnés par le DT3, que l’énoncé rattache à la RT2012, et les applique aux deux scénarios du DT4. Le seuil de 2,3 m²·K·W⁻¹ du DT5 est celui du mur rénové. La conformité de l’école repose sur les critères cumulés du DT4. Son résultat en énergie primaire ne chiffre pas la baisse de la facture.
- **Périmètre du modèle.** Les résistances superficielles sont ajoutées une fois chacune et le DR1 écarte la lame d’air et la vêture de brique du calcul. Le bilan climatique et la surcharge de la Q1.8 portent sur les panneaux comparés. Le rapport de temps de 4,6 décrit une simulation de salle sur 12 heures. Le rapport d’énergie primaire de 3,50 provient de l’étude du chauffage de toute l’école.
- **Dimensionnement et coût.** Le facteur calculé vaut environ 2,14. La Q1.14 impose ensuite 2,15, d’où un minimum théorique de 30 luminaires. Le choix de 41 vient des isolux du DT10. Pour chiffrer la gestion à la Q1.16, le sujet fixe 30 appareils et une économie de 60 %. Cela donne 442,8 kWh consommés et 132,84 € économisés par an par rapport à l’usage des mêmes luminaires sur toutes les heures d’ouverture.
- **Types numériques.** Pour `L` et `V`, le DTS2 donne des plages de 0 à 10 000 sans indication de pas. Le corrigé propose un type entier pour un codage par unités et précise la condition d’un type réel. La pleine échelle de 1 000 lx de la QA.3 concerne le montage étudié. La QA.4 applique la consigne de prendre la partie entière de 20,48 et complète le mot sur 10 bits.
- **Adressage et formulaire.** Le DTS6 associe la MAC du Raspberry Pi à `172.16.48.41` avec le statut `Static`. Pour les URL, la rédaction reprend le préfixe HTTP de l’exemple du DTS8 et situe le formulaire à la racine du domaine indiqué. Les deux boutons sont de type `submit`. Le champ `btn` permet au script PHP de distinguer les deux requêtes. L’énoncé donne le formulaire, et la suite donnée à la requête dépend du script destinataire.
