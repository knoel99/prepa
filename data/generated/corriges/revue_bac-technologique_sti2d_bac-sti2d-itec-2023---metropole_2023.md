# Bac technologique STI2D — Bac STI2D ITEC 2023 - Métropole 2023 · Revue

## Périmètre

Corrigé original : il n'y a pas de copie IA source à relire. Les deux versions ont été rédigées directement après la lecture intégrale de sujet.txt (sujet 23-2D2IDITECME1, 39 pages). Le PDF du même dossier a servi à lire les figures, les diagrammes SysML, plusieurs tableaux et les documents réponses, absents ou incomplets dans l'extraction texte. Aucune ressource réseau, aucun rapport de jury ni élément de correction officiel n'a été consulté. Les encadrés « Jury » du guidé énoncent des exigences générales de rédaction, sans citation ni attribution.

Les 37 questions sont traitées dans les deux versions, dans la numérotation du sujet : 20 dans la partie commune (Q1.1 à Q5.3) et 17 dans la partie spécifique ITEC (QA.1 à QC.6).

## Documents graphiques et limites du texte

| Question | Ce que donne le texte seul | Lecture dans le PDF local (pagination imprimée) |
| --- | --- | --- |
| Q1.3, Q1.5, Q2.1 | Le bloc DT2 est absent. | p. 13 : piste de 250 m sur 7 m, rayon 27 m, angles de 39,39° et 40,39° ; dôme de 2,17 kg·m⁻² et 11 158 m². |
| Q1.4 | Vitesse et échelle seulement. | p. 21 : rayon O–cycliste horizontal, flèche « Sens de parcours » en bas à droite orientée vers le haut ; vecteur vertical dirigé vers le haut de la feuille. |
| Q1.5 | Côtés du triangle non attribués. | p. 6 : hauteur de remblai de 4,5 m à la verticale, largeur de piste de 7 m le long de la pente. |
| Q2.2 | Surface projetée absente. | p. 14 : 7 200 m². |
| Q2.3 | DT4 absent. | p. 15 : bloc « Météo » relié à la pression atmosphérique, au vent, à la température extérieure, au soleil, à la neige et à la pluie. |
| Q3.1 | Relation illisible. | p. 9 : $V = \sqrt{2P/\rho_{\text{air}}}$. |
| Q3.4 | Légende et portes absentes. | p. 22 : « + » pour la pression extérieure, « + + + » pour la pression du dôme ; position des portes à chaque étape. |
| Q5.1 | DR5 absent. | p. 24 : diagramme de blocs internes de la roue (filtre, ventilateurs, réchauffeur, ligne de gaz, moto-réducteur). |
| Q5.2 | Algorigramme absent. | p. 25 : test « sol > condensation + 5 °C » ; la branche VRAI désactive la roue. |
| QA.1, QA.2 | DRS1 absent. | p. 38 : points A et B, droite limite de contact, horizontale de référence. |
| QA.4 | DRS2 absent. | p. 38 : normale à la piste en pointillés, axe vertical, dévers de 40,39°. |
| QA.5, QA.6 | Positions et relation absentes. | p. 28 : trois silhouettes ; $\tan P = V_e^2/(g\,r)$. |
| QB.3 | DTS7 et DTS8 absents. | p. 35 et 36 : valeurs par étape du cycle de vie. |
| QB.4 | DTS10 absent. | p. 37 : 1,872 × 10⁸ N·m⁻² et 235 MPa pour l'acier ; 4,65 × 10⁶ N·m⁻² et 24 MPa pour le bois. |
| QC.1 à QC.6 | Rampe et DRS3 absents. | p. 31 et 39 : L = 11,1 m, h = 1,450 m, α = 7,44° ; blocs de la chaîne de puissance, rapport 0,019, 1 370 tr/min, 0,55 kW. |

## Écarts de données et conventions retenues

- **Rayon des virages.** Le DT2 et le DR2 donnent 27 m ; la partie A impose r = 19 m (« piste de type allongée »). Chaque partie est traitée avec sa propre donnée : 27 m pour le tracé du DR2, 19 m pour QA.6 et l'exemple à 85 km·h⁻¹.
- **Inclinaison.** La géométrie de Q1.5 donne 40,0° ; la partie A impose 40,39°, l'angle maximal du DT2, utilisé tel quel en QA.2 et QA.4.
- **Q3.3.** La phrase « indépendamment des fuites » conduit à additionner 60 000 m³·h⁻¹ et les fuites, puis à répartir le total sur trois générateurs : PKE420K. Une lecture où les 60 000 m³·h⁻¹ incluraient les fuites conduirait au PKE320K ; elle est écartée.
- **Q3.4.** Aucun dispositif de mise en pression du sas n'est décrit : le sas reste à la pression extérieure à l'étape 2 et prend celle du dôme à l'ouverture de la porte intérieure.
- **Q3.5.** La porte de 2 m² est une hypothèse d'ordre de grandeur, annoncée comme telle dans les deux versions.
- **Q5.1.** L'air de régénération chauffé est repassé dans la couleur de l'air humide : il garde la teneur en eau de l'air extérieur et ressort chargé de l'eau de la roue. Un correcteur peut accepter une autre convention pour ce tronçon, pourvu que l'air sec envoyé au dôme soit distingué.
- **Q5.2 et Q5.3.** L'algorigramme compare des minima. Le cas le plus défavorable utiliserait la plus haute température de condensation ; l'écart entre zones, de 7,0 à 7,6 °C, reste faible devant la marge de 5 °C.
- **QA.5.** Lecture qualitative des silhouettes : en position 3, la tête est la plus basse et la plus éloignée de la verticale ; en position 2, le cycliste est le plus droit ; en position 1, il est à peu près perpendiculaire à la piste.
- **QB.3.** Les totaux du DTS7 correspondent à la somme des étapes : 353 + 0 + 454 + 3 050 ≈ 3,85 × 10³ kg CO2 eq. pour l'acier ; 736 + 0 + 28,4 − 695 ≈ 70 kg CO2 eq. pour le bois. Le besoin en eau douce de l'acier, 6,90 × 10⁴ m³ pour 1 m³, est repris tel quel du DTS8. La remarque sur le volume de bois à résistance égale reste un ordre de grandeur.
- **QC.** La longueur L = 11,1 m est cotée à l'horizontale ; le trajet le long de la pente, environ 11,2 m, ne sert qu'à estimer la durée du parcours, qui n'est pas demandée.
- **Coquilles du sujet sans incidence.** Le DT5 note « °K » ; la Q2.2 parle de « ventilateurs » pour les générateurs d'air chaud ; le titre de l'IBD du DRS3 porte « Porte-personnes ».

## Contrôles effectués

- Recalcul de toutes les applications numériques : 8 demi-tours ; 4,25 cm ; 40,0° ; 237 528 N ; 2,16 × 10⁶ N ; 21,9 m·s⁻¹ ; 6,90 m³·s⁻¹ et 24 845 m³·h⁻¹ ; 28 282 m³·h⁻¹ ; 7,01 °C et 8,05 °C ; 52,35° ; 45° ; 49,1 km·h⁻¹ ; 1,26 et 5,16 ; 26,03 tr/min et 2,73 rad·s⁻¹ ; 28,65 mm ; 0,0781 m·s⁻¹.
- Les valeurs de la partie commune concordent avec le corrigé de l'épreuve EE du même jour présent dans le lot (vélodrome Raymond Poulidor), produit séparément.
- Forme : titre, mention non officielle et signature dans les deux versions ; 37 titres de question suivis chacun d'un « Solution » ; une seule relation par ligne de bloc mathématique ; délimiteurs `$$` appariés ; aucun environnement LaTeX interdit, aucune figure.

## Points à faire vérifier par un relecteur

- Le sens du vecteur de Q1.4 et la lecture des positions de QA.5, à confirmer sur le sujet papier.
- La convention de couleur du tronçon réchauffeur–roue en Q5.1.
