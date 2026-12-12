# BTS CIM — e4 bts cim juin — sujet e4 2019 2019 · Revue

## Périmètre

Relecture de la rédaction originale des deux corrigés. Les 30 questions du travail demandé sont couvertes, dans l’ordre des huit activités. L’extrait `sujet.txt` a été lu intégralement, dossier technique, travail demandé et documents réponses compris. Les graphiques, schémas et extraits de catalogue perdus dans cette extraction ont été vérifiés sur le `sujet.pdf` présent dans le même répertoire du dépôt.

## Données graphiques et limites de restitution

| Questions | Limite de l’extrait texte | Traitement dans les corrigés |
| --- | --- | --- |
| Q1.1 à Q1.3 | Les courbes de DR1 et leurs angles étaient absents de l’extrait. | Lecture de l’horizontale à 6 m sur DR1 et contrôle par la formule de chute. Le cas horizontal demande environ 13,3 m/s. La conclusion sur FC6 vaut pour les angles tracés et les conditions du sujet. |
| Q2.1 | DT5 et DT6 décrivent les mécanismes. Le tableau ne fournit aucune mesure de masse ni de temps de réaction. | Cotation qualitative proposée d’après le canon mobile, la masse mise en mouvement, le nombre d’actionneurs et le préarmement. Le choix de la percussion avec canon fixe respecte les priorités énoncées et correspond à la solution étudiée au TD2. |
| Q3.2 | L’extrait perd les flèches de l’algorigramme de DR2 et la succession des états sur DT8. | Le tableau reproduit les cases à renseigner, les branches de retour et les actions. La condition de front montant est explicitée, car Fc est déjà haut au repos. |
| Q4.2 et Q4.7 | Les tableaux du DT11 et l’effort maximal donné au TD3 ne sont pas lisibles dans l’extrait. | Les références, raideurs et courses admissibles ont été reprises du catalogue. L’effort de 2 N est confirmé sur TD3. La loi simplifiée $F=kx$ de DT11 donne les efforts retenus. La précharge de 0,22 N indiquée au catalogue s’ajouterait pour calculer des efforts absolus avec un modèle préchargé. |
| Q4.3 et Q4.4 | Les formules de DT10 sont perdues dans l’extraction. Le repère « angle d’échappement » du dessin pointe le secteur libre. | La course demandée détermine l’angle parcouru pendant l’engrènement. Le nombre de dents est déduit de la relation imprimée entre l’angle d’arc denté et le nombre de dents apparentes. Le secteur libre couvre le complément à un tour. |
| Q4.9, Q4.10 et Q5.1 | Les courbes de DR2 sont absentes. | Relevés sur le PDF à 3,7 V, avec les échelles propres à chaque grandeur. Les valeurs d’environ 47 000 tr/min en charge, 56 000 tr/min à vide et 0,20 A restent des lectures approchées. Le temps d’armement est calculé avec ces valeurs arrondies. |
| Q5.2 à Q6.2 | L’extrait conserve les repères de DR3 et la valeur du shunt, mais perd la topologie. | Vérification de la position du shunt et du symbole NPN. Le corrigé restitue par écrit l’annotation sous Q1 et le câblage de FS52, puis précise le type du signal de sortie de cet étage. |
| Q7.1 à Q7.4 | Le tracé de DR3 et le tableau des DEL de DT11 sont perdus. | La branche série est décrite de l’alimentation à la sortie active à 0. La référence de D2 et son point nominal sont lus sur DT11. La valeur E12 est choisie par proximité avec 85 Ω. La capacité d’absorption de Lr et sa tension basse restent à contrôler pour valider le courant sur un montage réel. |
| Q8.1 | L’extrait contient les noms des pièces, mais perd les contours et les gabarits du DR4. | Le corrigé fixe une implantation possible à reporter sur DR4 et donne les longueurs à l’échelle, les axes et les contacts. La réponse est une construction décrite. L’encombrement global dépend du tracé des contours et des épaisseurs dans les deux plans de denture. |

## Points vérifiés

- **Q4.5 à Q4.11.** Les deux réductions de vitesse se composent. Les quatre rendements mécaniques figurent dans le bilan de puissance. La conclusion porte sur la cadence calculée avec la caractéristique à 3,7 V. La portée dépend de la transmission d’énergie lors du choc. Les chutes de tension dans Q1 et R20 peuvent également modifier la vitesse du moteur en situation réelle.
- **Q5.3 à Q5.6.** Le NPN est dimensionné avec les valeurs de DT14 et du courant lu sur DR2. La tension du shunt intervient dans la maille de base. Le calcul reprend l’assimilation de DR3 entre le courant moteur et le courant mesuré au shunt. Le courant de base, de l’ordre du milliampère, explique le léger écart entre le courant du collecteur et celui de l’émetteur.
- **Q6.1.** Les valeurs de résistances sont un choix de dimensionnement du corrigé. Elles donnent un gain nominal de 11 avec deux résistances et un seul amplificateur. Le comportement réel dépend aussi de la plage linéaire de sortie et de la plage de mode commun.
- **Q7.3 et Q7.4.** Le calcul prend une sortie basse idéale à 0 V. Les 20 mA de DT11 sont le courant d’essai associé aux caractéristiques de la DEL. La résistance de 82 Ω donne environ 20,7 mA dans ce modèle.
