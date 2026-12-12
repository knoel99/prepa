# Revue — Bac technologique STI2D ITEC, Polynésie 2024 — CIME

## Périmètre de la relecture

Le fichier `sujet.txt` demandé a été lu en entier, des consignes de la page 1 au schéma cinématique de la page 18. Il s’agit du **document de correction 24-2D2IDITECPO1C**. Il contient les réponses et des renvois aux documents réponses, avec plusieurs questions dont seul le numéro subsiste dans le texte. La revue porte sur ces éléments de correction et sur leur restitution dans les deux versions rédigées.

Pour retrouver les consignes et les données de calcul, la relecture s’appuie aussi sur **l’énoncé 24-2D2IDITECPO1** de la même session, présent dans le dépôt. Les références de pages ci-dessous sont celles imprimées sur les documents. L’énoncé comporte des feuillets blancs intercalés dans le PDF.

| Source locale | Usage |
|---|---|
| `data/sources/annales/bac-technologique_sti2d_corrige-bac-sti2d-itec-2024-polynesie---complexe-international-multisports-et-escalade-cime_2024/` | Texte intégral demandé et lecture des figures du `sujet.pdf` de 18 pages |
| `data/sources/annales/bac-technologique_sti2d_bac-sti2d-itec-2024-polynesie---complexe-international-multisports-et-escalade-cime_2024/` | Texte de l’énoncé, vérification des données et des coupes sur le `sujet.pdf` numéroté jusqu’à 35 |
| `docs/CORRIGES.md` et les deux exemples de `data/generated/corriges/_ref/` | Structure et présentation éditoriale |

Les deux corrigés couvrent **43 questions** dans l’ordre des documents. Les parties 1 à 5 en comptent respectivement 6, 6, 5, 5 et 5. Les parties A et B en comptent 7 et 9. Les réponses aux DR1 à DR6 et DRS1 à DRS6 sont intégrées aux questions concernées.

## Écarts relevés et corrections

| Questions | Nature et importance | Décision de rédaction |
|---|---|---|
| 1.2 et 1.3 | Mineure, troncatures et coût | L’aller de 186 km à 20,8 kWh/100 km donne 38,688 kWh, soit 38,69 au centième. La source affiche 38,68. Pour deux cars, 56,7 L au lieu de 56,73 L conduisent à 215,46 €. Pour treize vans, 38,68 kWh donnent 103,685608 €, tronqués à 103,68 €. En gardant les consommations exactes jusqu’au dernier calcul, les résultats sont **215,57 € et 103,71 €**. |
| 1.4 à 1.6 | Importante, périmètre et unités | Le rendement de raffinage est de 0,94. Les 0,052 et 0,101 kWh d’énergie primaire par kilomètre et par place sont arrondis à pleine occupation. Les 1 180 et 1 710 kWh qui en découlent concernent toute la délégation, malgré la mention « par passager » de la page 4. Les flottes parcourent respectivement 372 et 2 418 véhicules-kilomètres. Le calcul sans arrondi intermédiaire donne **1 185,3 et 1 716,78 kWh d’énergie primaire**. |
| 1.6 | Importante, comparaison des émissions | Les 1 409 g éq. CO₂ par kilomètre s’appliquent à un car. L’aller des deux cars représente 524,148 kg éq. CO₂. La valeur nulle des vans concerne les émissions directes indiquées dans le sujet. Les deux critères environnementaux aboutissent à des choix différents. |
| 2.3 | Convention de calcul | La figure 3 de l’énoncé, p. 7, donne la charge en tête de 19 600 N. La consigne p. 8 ajoute le poids propre. La convention de 10 N/kg restitue les trois contraintes du DR1. Avec 9,81 N/kg, on obtient 3,37 MPa pour l’acier au lieu de 3,39 MPa. La conclusion reste identique. |
| 2.4 | **Majeure, inégalité inversée** | La page 5 du corrigé place 2 du mauvais côté de la comparaison avec le coefficient disponible. Il faut $\sigma_e/\sigma\geqslant 2$, soit une contrainte au plus égale à la moitié de la limite élastique. Les trois poteaux satisfont ce critère en compression simple. |
| 2.5 et 2.6 | Vérification du critère mécanique | Le DR2 donne les notes sans expliciter l’indicateur de comparaison. Le classement par marge relative, calculée avant arrondi, restitue les notes indiquées. Passer du bilan à la tonne au bilan par poteau conserve aussi l’ordre. Le bois obtient 9 points, le béton 5 et l’acier 4. |
| 3.1 à 3.4 | Précision de lecture | Les effectifs du DR3 corrigé sont utilisés tels quels pour le basket et le handball. Le tennis est dimensionné pour quatre joueurs. Le débit maximal d’occupation de 54 100 m³/h et la consigne de 60 000 m³/h de l’énoncé p. 9 ont des fonctions différentes. La section utile de 2 550 × 935 mm sert au calcul de vitesse. Le choix du A7 repose sur les seuils simplifiés du DT6. |
| 4.2 | Mineure, quantités entières | Le DR4 indique des équivalents de rubans de 5 m. La colonne d’approvisionnement donne aussi les nombres entiers par tracé, sans mutualisation des chutes. La puissance est calculée sur les longueurs installées. La limite de 16,5 A du DT8 ne change pas les nombres de blocs pour une répartition équilibrée. |
| 5.5 | **Importante, divergence entre texte et figure** | Le texte extrait ajoute « Passerelle Internet » avec trois OUI. Le DR6 visible p. 13 du corrigé et p. 25 de l’énoncé comporte seulement trois lignes d’équipements. Les neuf cases sont traitées. La mention supplémentaire est isolée et qualifiée. Le /16 indiqué pour la passerelle au DT12 ne permet pas à lui seul de conclure à sa joignabilité depuis les postes en /24. |
| A.1 à A.6 | Portée du modèle | Les 7 kN correspondent au pictogramme doigt ouvert. La contrainte moyenne de 69,3 MPa, le seuil de présélection de 138,6 MPa et le maximum local de 568 MPa répondent à des étapes distinctes. Les 570 MPa du 7075-T6 suffisent pour le seul critère du DRS3. L’écart de 2 MPa ne permet aucune conclusion de certification. |
| B.3 | Mineure, repère erroné | La réponse p. 16 écrit « coque 7 ». L’énoncé et le DRS6 identifient la coque **6** et le capteur **7**. Le contact direct étudié relie les pièces 1 et 6. |
| B.7 à B.9 | Mineure, libellé et précision numérique | La cote de 100 m est la longueur. Le rapport exact des deux étages est $9/49$. Pour 1,3 tour, on obtient 0,23878 tour en sortie, soit 85,96° ou **86°** à l’unité, contre 85° dans la source. La rotation est suffisante pour 77,6°. Atteindre 90° demanderait environ 1,36 tour. La course complète annoncée ne se déduit donc pas de cet essai. |

## Figures absentes de l’extraction et restitution

| Repères | Éléments effectivement lisibles dans les PDF locaux | Traitement |
|---|---|---|
| 4.3 et 4.4 | DT10 et DT11, énoncé p. 18–19. DR5 complété, corrigé p. 12. | Le schéma montre la résistance de tirage de 10 kΩ. Le programme principal et l’interruption sont transcrits en pseudo-code, avec l’ordre des quatre tests et les deux affectations de la variable. |
| A.2 | Coupe A–A du DTS3, énoncé p. 30. | Le texte seul ne donne pas les cotes. Les deux côtés mesurent 5 × 10 mm et 3 × 9 mm. Deux retraits symétriques de 1,5 mm donnent une âme de 4 × 6 mm. La somme des trois aires redonne 101 mm². |
| A.4, A.5 et A.7 | DTS4–DTS6, énoncé p. 31–32. Graphique et DRS4 du corrigé, p. 15 et 17. | La lecture des deux seuils du diagramme prix-résistance est expliquée. Le maximum local est lu sur le DTS5. Les quatre états successifs de la pièce sont décrits dans l’ordre des dessins. |
| B.1, B.2 et B.4 | DTS8, énoncé p. 33. DRS5 et DRS6 complétés, corrigé p. 17–18. | La chaîne de puissance devient un tableau par fonction. Les deux pivots sont décrits avec leurs pièces, leur axe et la position du symbole sur le DRS6. |
| B.6 et B.7 | Triangles du corrigé p. 16 et projections du DTS9 p. 33 de l’énoncé. | Les deux réponses sont absentes du texte extrait à leur emplacement. Les cotes lisibles sont 22 m de hauteur, 35 m de largeur et 100 m de longueur. Les angles sont mesurés depuis la verticale descendante. |

**Limite de restitution.** Les tracés graphiques sont remplacés par les tableaux, les algorithmes et les descriptions de placement dans les deux Markdown. Les PDF locaux permettent de récupérer les données nécessaires aux 43 réponses. La vérification de la caméra concerne le balayage par orientations successives, sans hypothèse sur le champ optique instantané.

## Contrôles finaux

- Les deux versions reprennent les 43 repères communs à l’énoncé et à son corrigé, chacun suivi d’une solution. Le guide propose 61 indications et sept rappels de cours, pour une longueur de 1,98 fois celle du brut.
- Les consommations, les coûts, les contraintes, les débits, les quantités de matériel, la section de l’anneau, les angles et le rapport d’engrenages ont été recalculés et comparés aux résultats des deux versions.
- L’analyse Markdown et le rendu KaTeX en mode strict ont été vérifiés localement sur les 70 formules du brut, les 98 du guide et les 2 de la revue. Chaque ligne de calcul en bloc porte une seule relation.
