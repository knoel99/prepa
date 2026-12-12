# Revue du corrigé — Bac technologique STI2D 2024 — Systèmes d’information et numérique

## Périmètre de la relecture

Le fichier `sujet.txt` demandé correspond aux **16 pages d’éléments de correction** de l’épreuve Téléo, référence `24-2D2IDSINME`. Il a été lu intégralement, documents réponses inclus. Plusieurs réponses ne contiennent qu’un renvoi à un dessin. Les tracés et les légendes ont été vérifiés sur le `sujet.pdf` du même dossier.

Les consignes, les données imposées et les documents techniques ont aussi été confrontés au sujet du 20 juin 2024, référence `24-2D2IDSINME1`, présent dans le dépôt sous `data/sources/annales/bac-technologique_sti2d_bac-sti2d-2024---systemes-d-information-et-numerique_2024/`. Les pages citées ci-dessous suivent la pagination imprimée.

Les deux versions traitent **47 questions dans l’ordre de l’épreuve**. La partie commune en comporte 29, de Q1.1 à Q5.5. L’enseignement spécifique en comporte 18, de QA.1 à QD.1. La synthèse D.1 est la dernière question de l’étude technique.

## Corrections apportées

### Erreurs ayant une incidence sur le raisonnement ou le résultat

- **Q2.6 — Erreur majeure d’unité.** La page 3 de la correction indique 307 N·m. L’énoncé, page 6, donne 307 kN·m. L’oubli du préfixe kilo diviserait la puissance par mille. Le produit du couple par la vitesse angulaire non arrondie donne 917,626 kW, soit **917,6 kW**. Avec la valeur intermédiaire arrondie à 2,99 rad/s, on trouverait 917,93 kW.
- **Q2.8 — Erreur d’indice dans le DR3.** La formule imprimée de l’énergie en régime 2 fait intervenir la puissance du régime 1. La substitution numérique utilise bien le régime 2. Les deux versions emploient $P_{a2}$ pendant 2 h et trouvent **1 931,8 kWh**.
- **Q2.9 — Écart numérique mineur.** Le DR3 affiche environ 273 € par jour. La différence entre les deux consommations journalières données vaut 3 631 kWh. À 0,075 € TTC par kWh, le produit exact est **272,325 €**, soit **272,33 €** avec arrondi du demi-centime vers le haut. À l’euro le plus proche, ce serait 272 €. Le total de 15 569 kWh est explicitement fourni à la Q2.9. Les énergies des deux plages horaires affichées sur le DR3 totalisent 15 568,35 kWh, soit 0,65 kWh de moins. Les calculs de coût conservent les deux totaux de l’énoncé.
- **Q5.5 — Erreur de soustraction mineure.** La page 5 de la correction donne un écart de 0,3 °C en marche pour l’essai 4. Le DT11 indique 37,7 °C dans la cabine pour 37,5 °C à l’extérieur, soit **+0,2 °C**. L’écart de +4,5 °C à l’arrêt est exact. Seul cet essai satisfait les deux exigences.
- **QC.2 — Erreur majeure de sens de conversion.** Le DRS3 corrigé, page 14, porte « Question C.5 » et « CNA ». Le DRS3 vierge et le questionnement le rattachent à C.2. Le DTS8 montre un **CAN**. Une tension analogique entre dans le bloc et un entier en sort, ce que confirment le calcul de QC.6 et la lecture sur A1 en QC.7.
- **QD.1 — Erreur de repérage des gares.** La synthèse source attribue 3 km à CHU–ONC. La mise en situation et le schéma de la partie B, pages 3 et 26 du sujet, donnent **UPS–ONC** pour cette liaison. Le CHU est la gare intermédiaire.

### Précisions et coquilles

- **Q1.1.** Les parts de déplacements passent de 65 % à 63 % et de 8 % à 9 %. Les variations sont exprimées en **points de pourcentage** pour éviter la confusion avec une variation relative.
- **Q1.4.** La comparaison des émissions figure dans le DT4 et l’annonce de Tisséo dans le DT5. Le facteur 30 concerne le passager-kilomètre. Les deux itinéraires complets ont des longueurs différentes.
- **Q2.3 et Q2.7.** Le rendement de 92,15 % résulte des deux composants du DR1. L’énoncé impose ensuite un rendement global de 95 % pour l’étude des plages horaires. Cette nouvelle hypothèse est utilisée en Q2.7 et Q2.8.
- **Q4.2.** La ligne de comparaison du corrigé source inverse deux chiffres et annonce 65 354 clients. Après réservation des adresses réseau et diffusion, le nombre correct est **65 534**.
- **Q4.3 à Q4.6.** La géométrie donne environ 8,4 m. Le sujet fixe ensuite 8,5 m pour le calcul du pas horizontal et 0,32 cm par pixel pour le visage. Les 50 pixels ainsi obtenus valident le seuil de 40 dans les conditions demandées.

## Figures et limites de lecture

- **Q2.2 et Q2.4.** Les flèches du DR1 sont visibles page 6 de la correction. La sortie adaptée est commune aux deux entraînements. Les courbes du DT7 donnent des intervalles de lecture, de 550 à 560 s et de 500 à 510 s. Le DR3 vierge affiche 560 s pour le régime 1. Aucune précision à la seconde n’est déduite de l’épaisseur des traits.
- **Q3.1 à Q3.3.** La vue du DT8 confirme deux rangées de cinq places adaptées. Sur le DT9, les distances sont cotées en millimètres et les altitudes en mètres. Le calcul porte sur les cinq intervalles de 1N à 6N. La pente moyenne de 3,85 % et les cinq rubriques du DR4 permettent de conclure sur les seuls critères étudiés. La coupe ne montre pas tous les détails de construction.
- **Q5.2 à Q5.5.** Les flèches du DR5 et les actions du DR6 disparaissent dans l’extraction textuelle. Les pages 9 et 10 du PDF de correction permettent de restituer leur sens et l’ordre des décisions. Les huit combinaisons de la table de vérité figurent dans les deux versions. Le DT11 permet de distinguer les quatre essais, dont les essais 2 et 3 à 42,7 °C à l’arrêt.
- **QA.1 à QA.6 et QB.2.** Les positions d’octets remplacent les entourages du DRS1. L’octet nul qui termine la chaîne ASCII est représenté par les deux chiffres `00`. Les débits de la page 25 du sujet sont des lectures graphiques approchées. Le calcul de trois cabines suppose le partage des débits minimaux selon le modèle de l’énoncé. L’oscillogramme du DRS2 a été relu en séparant les huit bits utiles de chaque octet des bits de service.
- **QC.3 et QC.4.** Le DRS4, page 15 de la correction, comporte six pointillés sans échelle de temps chiffrée. Les fronts sont placés aux deuxième, quatrième et sixième repères. L’espacement du tracé en texte est schématique. La valeur de 60 kΩ à 35 °C est une lecture approchée de l’échelle logarithmique du DTS9, reprise pour calculer le code 640.
- **QC.7.** Les traits de câblage du DRS5 ont été vérifiés page 16 du corrigé. Le code reprend les comparaisons strictes prévues par le sujet. Aux codes 512 et 640, la sortie conserve son état précédent.

## Contrôle des livrables

Le brut et le guide comportent chacun **47 solutions**. Les **61 indications** du guide sont réparties sur les 47 questions, à raison d’une ou deux par solution. Les tableaux techniques et les tracés sont transcrits en texte aligné pour préserver les colonnes dans le lecteur du dépôt. La numérotation a été comparée aux deux textes. Les contrôles de rendu ont vérifié les formules KaTeX et les 47 solutions repliables du guide.

Les huit écarts de température du DT11 ont été recalculés. Pour le programme de QC.7, les deux conditions de commande ont été vérifiées pour chacun des 1 024 codes possibles avec les deux états antérieurs de D2. Il s’agit d’un contrôle logique sur les valeurs du sujet, sans essai matériel.
