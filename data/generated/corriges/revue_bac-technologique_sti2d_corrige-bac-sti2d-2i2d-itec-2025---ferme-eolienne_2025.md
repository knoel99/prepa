# Revue du corrigé — Bac technologique STI2D 2I2D ITEC 2025 — Ferme éolienne

## Périmètre de la relecture

Le fichier `sujet.txt` demandé contient les **18 pages de la correction 25-2D2IDITECME1C**. Il renvoie souvent aux documents réponses sans reprendre les questions. La relecture porte sur cette correction, sa transcription et les deux rédactions produites. Le dossier de départ ne contient pas de copie IA distincte à noter.

Deux dossiers du dépôt ont servi à la vérification.

- `data/sources/annales/bac-technologique_sti2d_corrige-bac-sti2d-2i2d-itec-2025---ferme-eolienne_2025/` contient le texte lu intégralement et le PDF de la correction avec les tracés.
- `data/sources/annales/bac-technologique_sti2d_bac-sti2d-2i2d-itec-2025---ferme-eolienne_2025/` contient l’énoncé **25-2D2IDITECME1** du 18 juin 2025. Le texte et les planches de ce même sujet ont servi à retrouver les consignes, les hypothèses et les données techniques. Les numéros de pages ci-dessous sont ceux imprimés sur les documents.

La partie commune compte 26 questions, réparties en six parties de 3, 3, 3, 7, 6 et 4 questions. L’enseignement spécifique en compte 19, soit 6 en A, 9 en B et 4 en C. Les **45 repères** concordent entre l’énoncé et la correction. Chaque version traite les 45 questions dans cet ordre.

## Points de fond

| Question | Nature et portée | Décision de rédaction |
|---|---|---|
| Q3.3 | Imprécision mineure sur le seuil de rentabilité, correction p. 4. | À l’intersection, les montants cumulés sont égaux. Le seuil se situe vers 9,18 ans. Le solde devient strictement positif ensuite, pendant la dixième année. La lecture graphique voisine de 9 ans est compatible. |
| Q6.4 | Justification incomplète de la surveillance multisite, correction p. 6. | Les 247 adresses libres concernent le seul réseau du DR8. Les vingt sites représentent cent machines. La réponse distingue adressage local, communication avec les sites distants et résolution du codage. Aucun débit de transmission ni aucune précision propre au capteur ne se déduit du masque. |
| QB.3 et QB.4 | **Incohérence géométrique majeure**, correction p. 14 et DRS4 p. 17. | Le texte dit que DB est constant puis soustrait deux longueurs différentes de la tige apparente. Conserver DB imposerait une course nulle. Le dessin montre B solidaire du corps qui pivote en A. On conserve donc AB et CD, puis on place B′ sur le segment AD′ à la distance AB de A. La différence entre BD et B′D′ donne la course. |
| QB.8 | Donnée manquante dans l’énoncé, importante pour la conclusion. | La comparaison à **80 kN** vient de la correction p. 14. Ce minimum n’est pas chiffré dans le questionnement ni dans le DTS4. L’énoncé p. 20 indique une limite maximale de **110 kN**. Les deux textes publiés attribuent explicitement le minimum à la correction fournie. |
| QB.8 et QB.9 | **Réserve majeure sur la portée de la validation** du vérin. | À pression égale, la rentrée est le cas défavorable pour une force minimale. La correction valide la course et les quelque 100 kN disponibles en rentrée. Si le plafond de 110 kN vaut dans les deux sens, la poussée théorique à 250 bar sur le disque entier atteint 196,35 kN. Il faudrait limiter l’effort en sortie. Le dossier ne permet pas de conclure que cette limitation est assurée, ni que la pleine poussée est effectivement exercée. |

## Contrôles numériques et arrondis

- **Q2.1 à Q4.7.** Les trois valeurs de production reposent sur des hypothèses distinctes. Le facteur de charge régional de 22 % donne 23 126,4 MWh et 7 227 foyers, hors chauffage et eau chaude sanitaire. Le calcul financier utilise les 25 000 MWh imposés. Le modèle par rendements part de 1 MW moyen de vent par machine. Le produit des cinq rendements vaut 0,575586. Avec 0,576 puis 5 046 MWh par machine, on retrouve les 25 230 MWh du corrigé. Sans arrondi intermédiaire, le parc fournit 25 210,67 MWh. L’écart à la prévision reste inférieur à 1 %.
- **Q5.3 et Q5.6.** Le coefficient du mât est voisin de 8,79. La fraction de volume économisée, rapportée aux 34,7 m³ initiaux, vaut 19,94 %. Le gain de 20 % porte sur l’acier du mât. Il ne se transpose pas au coût global.
- **QA.2 à QA.6 et QC.2 à QC.4.** Les solutions reprennent la vitesse angulaire arrondie à 1,38 rad/s employée dans la correction. On retrouve 80,6 m/s au point M, 243 420 N de force centrifuge au point G et 324 843 N d’effort maximal en position basse. En partant de 13,2 tours par minute sans arrondi intermédiaire, on obtient environ 80,73 m/s, 244 233 N et 325 656 N. Le coefficient passe de 3,08 à 3,07. Les critères restent satisfaits. QA.5 emploie bien les 290 km/h et la vitesse de coupure demandés.
- **QB.7 et QB.8.** La surface annulaire est de $1\,275\pi\,\mathrm{mm^2}$, soit environ 4 005,53 mm². La correction retient 4 005 mm² puis 100 125 N. Le calcul avec la valeur non tronquée donne environ 100 138 N. Les deux résultats s’arrondissent à 100,1 kN. Cet écart mineur est sans effet sur le diagnostic.

## Figures et limites de la transcription

Les plans, courbes, flèches et symboles ne peuvent pas tous être lus dans le texte extrait. Le PDF local de la correction permet de compléter les renvois. Les solutions donnent le contenu à reporter, les directions et les échelles. Les longueurs en centimètres correspondent à l’échelle des documents d’origine. Sur une reproduction redimensionnée, il faut se référer aux barres d’échelle.

| Documents de la correction | Limite du texte seul et vérification effectuée |
|---|---|
| DR1 à DR4, p. 7 et 8 | La carte disparaît du texte. Les disques de 500 m et l’absence d’habitation à l’intérieur sont contrôlés sur le plan, sans inventer de distance individuelle. La légende du DR4 confirme le trait plein des recettes et les pointillés des dépenses. Les coordonnées à tracer sont calculées. |
| DR5 et DR6, p. 9 et 10 | Les étiquettes sont séparées des blocs et les couleurs sont perdues. Le PDF permet de suivre la chaîne principale et les six liaisons d’information. La puissance de 1 000 kW à 5,5 m/s est une lecture graphique approchée du DR6. |
| DR7 et DR8, p. 10 et 11 | Le texte ne conserve ni la zone entourée ni le schéma d’adressage. Le DR7 indique la zone 1. Le DR8 fournit le masque, les adresses du serveur et du routeur et un exemple d’attribution de 210.119.73.11 à 210.119.73.15. D’autres choix d’adresses libres sont possibles. |
| DRS1 et DRS2, p. 16 | La courbe confirme le début du palier à 11 m/s. La position haute de M et le sens horaire déterminent le sens de la tangente. |
| DRS3 et DRS4, p. 17 | Le graphe et les arcs manquent dans le texte. Les centres et axes sont confrontés au DTS2 de l’énoncé p. 23. Les mesures de 7,2 et 2,6 cm sont approchées. La valeur de 920 mm est aussi fournie pour la suite en QB.5. |
| DRS5 et DRS6, p. 18 | Les cases et les flèches sont incomplètes dans l’extraction. Le sens dans chacune des quatre conduites est vérifié à l’aide du DTS4. Pour les forces, la légende distingue le point G du point E et fixe l’échelle à 40 000 N par centimètre. Les longueurs données sont calculées à cette échelle. |

## Contrôle éditorial

Les deux versions comportent chacune une présentation, 45 solutions numérotées et un bilan. Le guide ajoute 67 indications, des rappels de cours et des vérifications indépendantes des résultats. Les formules ont été relues avec KaTeX et les blocs contrôlés à raison d’une relation par ligne. Aucune figure extérieure ni donnée issue du réseau n’a été utilisée.
