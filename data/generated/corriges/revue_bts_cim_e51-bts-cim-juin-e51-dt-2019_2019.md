# BTS CIM — e51 bts cim juin — e51 dt 2019 2019 · Revue du corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.3 Astra max · vitesse standard

## Périmètre de la relecture

Le fichier demandé, `data/sources/annales/bts_cim_e51-bts-cim-juin-e51-dt-2019_2019/sujet.txt`, contient les douze pages du **dossier technique** de l’épreuve 19-CDE5PI-ME1. Il a été lu en entier. Ses sept rubriques décrivent les documents mis à disposition du candidat. La première, par exemple, est une mise en situation.

Le rapprochement de trois dossiers locaux de la session 2019 permet de passer de ces rubriques aux questions de l’épreuve.

| Dossier dans `data/sources/annales/` | Documents exploités | Rôle |
|---|---|---|
| `bts_cim_e51-bts-cim-juin-e51-dt-2019_2019` | Texte et PDF, DT1 à DT12 | Données, cotes, simulations, catalogues et diagramme |
| `bts_cim_e51-bts-cim-juin-e51-td-2019_2019` | Texte, TD1 et TD2 | Travail demandé, titres des sept parties, numérotation et renvois DR1 à DR8 |
| `bts_cim_e51-bts-cim-juin-e51-corrige-2019_2019` | Texte et PDF, proposition 19-CDE5PI-ME1C | Contrôle des résultats, des dessins et du barème proposé |

Les deux versions couvrent **les 19 questions** du fascicule TD, dans l’ordre. La répartition est de 3, 4, 3, 2, 4, 1 et 2 questions. Le barème proposé au DC10 confirme ces repères. Les observations qui suivent concernent les documents de la session et les choix de rédaction. Aucune copie IA antérieure n’a servi de source.

## Écarts et décisions de correction

| Questions | Nature et importance | Décision retenue |
|---|---|---|
| Q1.1 et Q1.2 | Données graphiques indispensables | Le TD fixe l’écart minimal à 8 mm. La cote de 11,50 mm est celle du DC1. Le rayon d’environ 44 mm dans le guidé résulte d’un calcul inverse sur cette cote. |
| Q1.3 | Hypothèse de tarification importante | Le DT4 indique 60 €/h sur la ligne de préparation du moule. Le DC2 applique aussi ce taux à l’injection. Le calcul reprend cette convention explicitement. |
| Q1.3 | Écart arithmétique mineur avec incidence sur le seuil | Le DC2 affiche 1,67 g et 0,00332 € de matière. À 2 000 €/t, 1,67 g donnerait 0,00334 €. Avec les masses non arrondies du calcul, 1,66625 g coûtent 0,0033325 €. Le montage revient à 0,111111… € avant arrondi au centime. |
| Q2.1 | Risque de confusion entre quantités, important | Le TD emploie « lot de 8 pièces ». Les équations sont données pour des groupes de huit puis pour des pièces, unité de l’abscisse du DR3. Les frais de préparation et d’entretien sont répartis sur les 8 000 pièces du lot mensuel. |
| Q2.2 à Q2.4 | Écart numérique mineur, décision inchangée | Les deux tracés se confondent pratiquement à l’échelle demandée. Le tableau ci-dessous distingue les coûts et les points d’intersection. L’investissement est couvert à la fin du deuxième lot dans les deux cas. |
| Q3.1 | Arrondi intermédiaire mineur | Calcul sur 45,14 cm², soit 45 140 daN. La valeur de 45 000 daN au DC4 correspond à une aire arrondie à 45 cm². |
| Q3.2 et Q3.3 | Divergence entre tableaux, sans effet sur le choix | Le DT4 indique 15 cm³ pour l’ARBURG 170S et le DC4 affiche 34 cm³. Le tableau constructeur fourni au DT4 prévaut. Le volume demandé de 12,784 cm³ reste compatible. Le verrouillage élimine cette presse. |
| Q4.1 et Q4.2 | Renvoi de pages erroné au DC5 | Le TD2 situe correctement les trois études aux DT5, DT6 et DT7. Le renvoi aux DT7 à DT9 du DC5 englobe les catalogues et a été écarté. |
| Q5.3 | Renvoi de feuille erroné au DC7 | La coupe B-B et les détails C et D relèvent du DR7 selon le TD2. Le DR6 porte les réponses de Q5.1 et Q5.2. |
| Q6.1 | Portée du diagramme | La zone commune aux deux exigences justifie une famille. Le diagramme ne permet pas de certifier une nuance ou un état métallurgique particulier. |
| Q7.1 et Q7.2 | Ambiguïté de notation au DC9 | Le DT11 réserve la lettre bêta à la correction de 3,5°. L’angle de 93,5° coté sur la matrice reçoit un symbole distinct. La tolérance de ±0,5° s’applique à la pièce finie. |

## Contrôle économique

| Grandeur | Calcul sans arrondi intermédiaire | Montants repris du DC2 |
|---|---:|---:|
| Coût par support hors moule | 0,156943611… € | 0,15582 € |
| Coût de 8 000 supports hors moule | 1 255,55 € | 1 246,56 € |
| Abscisse de l’intersection | 14 574,86 pièces | 14 527,28 pièces |
| Première quantité par grappes entières dans le modèle affine | 14 576 | 14 528 |
| Délai moyen | 1,82 mois | 1,82 mois |
| Gain après deux lots, moule déduit | 488,90 € | 506,88 € |

Le DC3 indique environ 14 527 pièces et 1,8 mois. Le calcul de seuil utilise le modèle affine du DR3. En pratique, les frais de lot sont engagés à chaque campagne. La vérification à 16 000 supports porte sur deux lots complets et justifie la décision indépendamment de l’interpolation entre les deux fins de mois.

## Figures et limites de restitution

- **Q1.1, Q1.2 et Q2.2.** Le texte seul perd la géométrie de la grappe et le tracé des coûts. La lecture des DC1 et DC3 a permis de restituer la disposition, les cotes utiles, les échelles et les points de construction.
- **Q4.1 et Q4.2.** Les légendes ont été relues séparément sur les six cartes des PDF locaux. Le classement de la gaine libre est celui du DC5. Il concorde avec la comparaison des maxima. Une préférence fondée sur les minima ne donnerait pas le même résultat. La simulation 2 mentionne aussi une épaisseur modifiée.
- **Q5.1.** Les cotes du plot proviennent du DT3. Le Ø 2 porté côté fendu sur la coupe du DC6 ne remplace pas la cote de 1,89 mm du dessin de définition. Les jeux sont localisés suivant DC6. L’appui de la carte impose un jeu axial positif dont la valeur exacte manque. Le profil est défini par des positions axiales et des diamètres réels. Le facteur d’agrandissement du DR6 vierge n’est pas disponible.
- **Q5.2 et Q5.3.** Le DT8 laisse la batterie non dimensionnée. Les longueurs en place sont des estimations graphiques sur le détail C à l’échelle 2 pour 1 du DC7 en A3. Elles justifient les longueurs de catalogue indiquées au DC6 et vérifiées aux DT8 et DT9. Elles ne constituent pas des cotes de fabrication. La coupe de principe distingue les deux appuis et les deux mouvements.
- **Q5.4.** Le DT10 donne une définition partielle. La variante à deux éléments du DC8 a été retenue. La longueur de 24 mm suppose que les faces arrière affleurent. La gamme laisse ouverts les paramètres non cotés, dont la largeur exacte de l’ouverture et le diamètre de la goupille.
- **Q6.1 à Q7.2.** Le PDF du DT12 fournit les contours des familles omis dans le texte. Le DT11 donne la cote d’épaisseur, les bornes de la table et la convention d’angle. La position de l’arc de cote est contrôlée sur le DC9.

Les feuilles réponses vierges ne figurent pas dans les trois dossiers consultés. Les schémas en caractères et les tableaux de cotes se lisent comme des constructions de principe. Ils ne garantissent aucune échelle physique à l’impression.
