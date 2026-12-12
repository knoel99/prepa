# BTS CIM — E51 · Session 2021 · Revue du corrigé

## Documents et périmètre

Le fichier `data/sources/annales/bts_cim_e51-bts-cim-juin-corrige-e51-2021_2021/sujet.txt` a été lu en entier. Il contient le **barème et la correction** de l’épreuve 21-CDE5PI-ME1C, sur neuf pages. Le fichier `sujet.pdf` du même répertoire a permis de lire les dessins et les graphes absents de l’extraction. La revue porte sur les réponses de ce document et les deux rédactions produites.

Le dossier `data/sources/annales/bts_cim_e51-bts-cim-juin-sujet-e51-2021_2021/` contient l’énoncé correspondant, 21-CDE5PI-ME1. Ses documents techniques DT1 à DT11, son travail demandé et ses documents réponses DR1 à DR6 précisent les données de calcul et les contraintes de conception. Les sept activités reprennent les intitulés du travail demandé. Les deux versions couvrent Q1 à Q19 dans l’ordre, avec les deux volets de Q12 sous un même titre.

## Écarts qui modifient un résultat

### Q9 et Q10 — Erreur majeure dans la combinaison des tolérances

Les expressions littérales de la page 6 de la correction donnent le bon principe. Dans les substitutions numériques, les écarts de 0,41 mm du châssis et du tambour s’annulent. La seconde ligne juxtapose de plus les résultats 0,6 et 0,2 mm. La table de DT6 et le plan de DT7 donnent bien deux écarts de ±0,41 mm et deux de ±0,10 mm. Aucune consigne d’appairage n’impose la compensation des deux grandes cotes.

| Contrôle en mm | Minimum | Maximum |
|---|---:|---:|
| Jeu demandé | 0,20 | 0,80 |
| Jeu si la différence châssis moins tambour reste à 11,50 | 0,20 | 0,60 |
| Jeu aux extrêmes des quatre cotes | −0,62 | 1,42 |

La somme des quatre demi-tolérances vaut 1,02 mm autour d’un nominal de 0,40 mm. Le contrôle des 16 combinaisons de cotes aux limites reproduit les deux extrêmes. **La conformité du guidage n’est pas garantie pour des pièces interchangeables.** Le résultat favorable du barème est conservé avec l’hypothèse qui le rend valable. Le guidé donne aussi les limites d’un éventuel appairage, déduites des jeux autorisés.

### Q19 — Erreur majeure d’unité dans le coût par pièce

La formule de DT10, reprise page 9 de la correction, rapporte l’outillage et les lancements à des nombres de fermetures. Elle rapporte déjà le temps machine et la matière à une pièce. Appliquée telle quelle, elle donne **0,1258 €**, résultat attendu du barème.

Une fermeture produit quatre paliers. En répartissant les deux premiers postes sur le nombre de paliers correspondant, on obtient **0,06714 € par pièce**. Un contrôle sur toute la série donne 15 800 € de moule et d’entretien, 3 750 € de lancements, environ 29 166,67 € de machine et 18 424,50 € de matière. Les 67 141,17 € couvrent un million de paliers. **Les deux montants unitaires restent inférieurs à 0,20 €.**

## Précisions de calcul et de lecture

| Questions | Nature et importance | Traitement |
|---|---|---|
| Q2 à Q5 | Écart mineur de précision entre tableau, équations et graphique de la page 4 | Les temps sont valorisés à 25 €/h sans arrondi intermédiaire. Le tableau présente quatre décimales. Les coefficients du graphique sont repris séparément pour expliquer les seuils imprimés. |
| Q5 et Q6 | Deux horizons économiques | S3 minimise le coût pour 500 000 assemblages. À 50 000 par an, la récupération de l’investissement face à S2 prend environ 1,72 an. Le choix de S2 répond à la contrainte de moins d’un an. La fragilité du clip est un risque signalé dans la correction, sans mesure de rupture. |
| Q7 | Réserve sur les plages de propriétés | Les contraintes de montage de 60 MPa pour le POM et 48 MPa pour l’ABS sont à l’intérieur des plages de limites élastiques. La nuance doit être vérifiée. Le classement environnemental se lit sur le troisième graphe de DR3. |
| Q16 et Q17 | Arrondi sans effet sur la décision | La surface projetée totale non arrondie est voisine de 2 687,95 mm². Avec les 2 688 mm² du tableau, on retrouve 228 480 N. La marge de fermeture est de 21,52 kN. La validation porte sur les trois critères demandés. |
| Q18 | Unité et dernière décimale | Les 10 000 de DR6 sont des fermetures par lancement malgré le symbole monétaire de la case. La grappe de 8,65 cm³ pèse 0,012283 kg. Le coût matière calculé est de 0,0184245 € par palier, soit 0,01842 € à cinq décimales. La correction affiche 0,01843 €. L’écart ne modifie pas Q19 à quatre décimales. |

**Contrôle des seuils de Q5.** Les chiffres du tableau ci-dessous sont les abscisses d’égalité des coûts arrondies à l’unité la plus proche.

| Base de calcul | S3 et S1 | S3 et S2 |
|---|---:|---:|
| Temps de DR1 et tarifs de DT4, sans arrondi préalable | 38 510 | 85 919 |
| Prix variables affichés au dix-millième d’euro | 38 500 | 85 837 |
| Pentes affichées sur le graphe du barème, 0,184, 0,116 et 0,046 €/roue | 38 696 | 85 714 |

Avec les temps d’origine, les deux intersections se situent à environ 38 509,62 et 85 918,85 assemblages. Les premiers effectifs entiers donnant un gain strict sont donc 38 510 et 85 919.

## Figures et limites de restitution

L’extraction textuelle perd les traits de coupe, les cartes de simulation et le coloriage des faces. Les schémas en caractères, les tableaux et les descriptions s’appuient sur les PDF locaux. Ils ne donnent ni dessin coté à l’échelle ni coloriage directement superposé aux vues originales.

- **Q1, DT3 et page 3.** Le dessin permet de reconnaître le bossage, les deux feutrines, le ressort, le presseur et l’axe à deux tenons. Les logements d’arrêt proposés pour les tenons sont un choix de conception. Aucun effort de ressort ni couple de freinage n’est chiffré.
- **Q4 et Q7, pages 4 et 5.** Les points de tracé complètent le graphique en caractères. Les lectures des plages environnementales restent approximatives. Aucun résultat précis par nuance n’est déduit des seules ellipses.
- **Q8 à Q13, DT6 à DT8 et pages 6 et 7.** La chaîne de cotes est orientée et les trois modifications sont décrites en coupe ou en vue de principe. Les retassures sont des défauts prévisibles d’après les cartes, sans profondeur mesurée. Les dimensions de la cuvette, des alvéoles et des oreilles restent à définir sur pièce.
- **Q14 et Q15, DR5 et pages 7 et 8.** Une légende par face remplace le coloriage. La distinction entre la broche mobile d’alésage et la lame fixe passant par la fenêtre est vérifiée sur la coupe de l’outillage. Le schéma détaille une empreinte. La répartition en quatre branches vient de DT9. Les dimensions du seuil et des éjecteurs ne sont pas prescrites.
- **Q17 et Q18, DT9 à DT11.** Les caractéristiques maximales sont celles de DT9. La fiche de réglage DT11 fournit une pression d’injection de 850 bar et une durée de cycle de 14 s pour quatre pièces. Le calcul matière emploie le volume théorique demandé à Q16.

## Contrôle éditorial

Les deux versions comportent chacune 19 titres de question et 19 solutions. Le guidé comporte 33 indications, avec une ou deux pistes avant chaque solution. Les contrôles de forme et de densité du dépôt ne remontent aucune anomalie. Les tableaux, les paires de délimiteurs mathématiques et la présence d’une seule relation par ligne de calcul ont été vérifiés. Les formules des deux corrigés passent le rendu local de KaTeX en mode strict.
