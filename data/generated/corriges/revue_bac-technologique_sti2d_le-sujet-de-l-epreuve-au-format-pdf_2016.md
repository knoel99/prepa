# Bac technologique STI2D — Le sujet de l'épreuve au format Pdf 2016 · Revue

## Périmètre de la relecture

Rédaction originale à partir du sujet **16ET2D, Microcentrale hydroélectrique**. La relecture porte sur les deux corrigés. Le fichier `sujet.txt` a été lu en entier, y compris les DT1 à DT14 et les DR1 à DR8. Les figures ont été vérifiées sur les 25 pages du `sujet.pdf` conservé dans le même dossier. Les exemples publiés servent uniquement de modèles de forme.

Les **23 questions de la partie 1** et les **7 questions de la partie 2** sont traitées dans l'ordre d'origine. Les tableaux et les indications de tracé permettent de reporter les réponses sur les DR. Les feuilles du sujet restent vierges.

## Figures et limites de lecture

| Questions | Ce qui manque ou se dégrade dans le texte | Vérification dans le PDF local et traitement |
|---|---|---|
| Q1.1 à Q1.5 | Le premier feuillet du DT1, la coupe, la comparaison des turbines, le contexte et les courbes du DR1 sont en grande partie absents. | Pages 10 à 13 et 20. La cote entre plans d'eau est de 850 cm. À 8,50 m, la droite de 6,20 m³/s donne environ 400 kW. Le point à 330 kW se place sur la droite de 5,00 m³/s. Ces deux résultats sont des lectures graphiques. |
| Q1.6 et Q1.7 | Torseurs déformés, directions et points du DR2 perdus. | Pages 13 et 21. La composante axiale est libre en A et transmissible en B. Le triangle des forces à 38 kN/cm donne environ 56 kN en A et 144 kN en B. La direction de la résultante est celle de la flèche imprimée. Les longueurs et les projections restent approximatives. |
| Q1.8 à Q1.11 | Cotes de la coupe B-B et numérateur de la formule du DT7 illisibles. | Pages 14 et 22. Le U mesure 3,40 m sur 2,95 m hors tout avec une épaisseur de 0,30 m. Le facteur lu au DT7 est 0,7 divisé par 1,40. |
| Q1.12 à Q1.16 | Le texte ne conserve ni les flèches du DR4 ni les lignes de la fiche de la génératrice. | Pages 14, 15 et 23. Les cinq flux principaux sont identifiés. Le courant de 119 A confirme le choix de la ligne LSES 315 SN à 75 kW, 1 018 tr/min et 93,7 %. |
| Q1.17 à Q1.20 | Architecture du réseau absente du texte. | Pages 6, 7 et 24. La carte de la vis est en Wi-Fi. L'adresse `192.168.1.50` est libre sur le plan. L'analyse de connectivité se limite à la capture fournie, sans requête réelle. |
| Q1.23 | Histogramme absent. | Page 8. Les huit indicateurs sont inférieurs pour la microcentrale. Les 1 000 et 13 000 points d'écotoxicité aquatique sont des ordres de grandeur lus sur l'axe. |
| Q2.1 à Q2.4 | Diagrammes du DT10 et du DT11, pleine échelle du DT12 et cases des DR6 à DR8 manquants. | Pages 16 à 18, 24 et 25. Les sept blocs, l'étalonnage de 2 m pour 20 mA, les deux branches simultanées de chaque phase et la temporisation de 5 s sont lisibles. |
| Q2.5 à Q2.7 | Les valeurs du DT13 sont dissociées des noms des nuances. Les légendes de simulation du DT14 ne sont pas extraites. | Pages 18 et 19. On lit un minimum de 6,14 pour le coefficient de sécurité, un maximum de 44,91 MPa pour la contrainte et un déplacement maximal de 0,2735 mm. L'inox à 280 MPa couvre la limite calculée. |

## Points de vigilance et arbitrages

- **Q1.3 à Q1.5 — Débit et rendement.** Le DR1 conduit à environ 1,2 m³/s disponibles, comme le DR4. Le DT6 indique 1,22 m³/s pour la vis. Avec ce débit précis, la Kaplan doit rester à 4,98 m³/s au plus pour respecter le plafond de 6,2 m³/s. Le choix des machines repose sur le rendement de 92 % annoncé dans le DT3 et repris au DT10. Le bloc du DR4 porte 0,90. Cette dernière valeur seule ne suffirait pas à établir le dépassement strict de 90 %.
- **Q1.7 — Sens des efforts.** Le DR2 demande les actions des paliers sur la vis, l'énoncé celles de la vis sur les paliers. Les deux sens sont donnés. Les composantes verticales sont proches de 46 et 119 kN. Les 172 kN représentent la norme d'une résultante inclinée.
- **Q1.9 — Écart de 1 kN dans le DR3.** La ligne de la vis indique 164 kN au total mais répartit 46 et 119 kN. Les colonnes imprimées ont été conservées. Avec l'auge arrondie à 1 032 kN, on obtient 2 599 kN au total et 2 600 kN en additionnant les deux appuis. Cet écart ne change aucun nombre de micropieux.
- **Q1.11 — Portée de la vérification.** Le minimum de quatre micropieux en haut et cinq en bas suppose une répartition uniforme par appui. Les dix prévus sont suffisants pour le critère axial sous réserve de cette répartition minimale. Le calcul ne tranche pas à lui seul la stabilité globale de la digue.
- **Q1.13 à Q1.16 — Point de calcul.** Les 85,79 kW du DT6 sont déjà disponibles sur l'arbre de la vis. Les rendements de 0,874 et 0,937 donnent successivement 74,98 kW puis 70,26 kW. Partir de la valeur nominale arrondie de 75 kW donne 70,275 kW. L'objectif est apprécié aux bornes de la génératrice, avant le transformateur.
- **Q1.20 — Portée du test.** Les quatre réponses établissent la connectivité locale depuis le poste. La capture ne teste pas l'exécution d'une commande depuis Internet.
- **Q1.21 et Q1.22 — Recettes.** Les tarifs du DT9 sont appliqués aux seuls suppléments de production. La prime de petite installation vaut pour les deux saisons, la prime de régularité seulement pour l'hiver. Les aides réduisent la mise initiale, l'entretien diminue le gain annuel.
- **Q2.3 — Seuil du DR7.** Le relevé 3 donne le plus petit écart actif, 0,16 m. Les relevés 2 et 12 restent inactifs à 0,15 m. On retient 0,16 m selon la démarche du DR7. Ces relevés discrets ne précisent pas davantage le réglage entre ces deux valeurs.
- **Q2.4 — États parallèles.** Les actions du vérin A sont inscrites à gauche et celles de B à droite. Les états 2 et 3 s'exécutent ensemble, de même que les états 6 et 7.
- **Q2.6 — Limite de l'interprétation.** L'écart affiché de 0,0265 mm disparaît à l'arrondi au dixième. Les frottements négligés et la charge réelle peuvent aussi intervenir. La mesure communiquée ne permet pas de quantifier séparément ces effets.

## Contrôles croisés

- La section de béton armé se retrouve en additionnant le fond de 1,02 m² et deux parois de 0,795 m² chacune. Le poids linéique de 65,25 kN/m sur 15,81 m donne 1 031,60 kN avant arrondi au kilonewton.
- Les productions annuelles de 2 855 832 et 3 307 608 kWh diffèrent de 451 776 kWh. La somme des deux recettes saisonnières donne 41 825,07 € par an. Les 357 000 € restant à financer et le gain net de 40 825,07 € par an donnent un retour simple de 8,74 ans.
- Le produit de 6,14 par 44,91 MPa vaut 275,7474 MPa. Le choix de l'inox est cohérent avec le besoin mécanique et l'exposition à l'eau.
- Chaque corrigé compte 30 titres de question et 30 solutions. Le guide comprend 41 indications, avec au moins une piste avant chaque solution. Le rendu local en mode strict valide les 44 formules du brut et les 63 du guide.
