# BTS CRSA — e4 bts crsa juin sujet 2 2021 · Revue

## Périmètre de la relecture

Le fichier demandé, `sujet.txt` du dossier `bts_crsa_e4-bts-crsa-juin-sujet-2_2021`, a été lu en entier. Il contient les neuf pages des *Éléments de correction* de l’épreuve E4, référence 2106-CSE4CSA-C, consacrées au conditionnement de savons. Le dossier ne contient ni les consignes détaillées du sujet candidat ni une copie d’élève à évaluer. La relecture porte sur les deux rédactions et leur concordance avec les réponses disponibles.

L’extraction a perdu tous les numéros de questions, les flèches des diagrammes, la mise en gras de la prise d’image et une partie des cotes. La lecture des neuf pages du `sujet.pdf` du même dossier a permis de rétablir la numérotation **Q1 à Q19** et de contrôler les tracés. Les titres thématiques servent à regrouper les questions.

## Correspondance avec les pages fournies

| Pages | Questions | Éléments vérifiés |
|---|---|---|
| 1 et 2 | Q1 à Q3 | Référence de l’épreuve, durée, coefficient, cadence, vitesses et tableau du document réponses 1. |
| 3 | Q4 | Diagramme d’activité du document réponses 2, décisions de conformité, de fin de couche et de fin de boîte. |
| 4 | Q5 et Q6 | Durées élémentaires, prise d’image, chronogramme et trois créneaux du document réponses 1. |
| 4 et 5 | Q7 à Q10 | Renvoi au document réponses 3, trois implantations et tableau de compatibilité. |
| 6 | Q11 et Q12 | Plan de protection et chiffrage TTC du document réponses 5. |
| 7 | Q13 et Q14 | Choix du robot et compatibilité des préhenseurs sur le document réponses 5. |
| 8 | Q15 à Q17 | Accumulation sans pression, pas maximaux, calcul des longueurs du document réponses 6. |
| 9 | Q18 et Q19 | Cartes de commande et liaisons du document réponses 7. |

## Écarts et points de vigilance

| Repère | Nature et importance | Traitement dans le corrigé |
|---|---|---|
| Q2 | Écart numérique mineur | Pour B, le document donne 4,78 m/min. La vitesse calculée avec la période exacte vaut environ 4,78833 m/min. L’arrondi au centième est **4,79 m/min**. Le réglage à 5 m/min demeure compatible. |
| Q3 | Convention d’arrondi | Les calculs reprennent le pas de 353 mm du tableau. Avec le pas avant arrondi, sept périodes donnent environ 29,647 s. Avec le pas du tableau, on retrouve 29,652 s pour A et 21,18 s pour B. |
| Q4 | Perte des raccordements dans le texte, incidence importante | Le PDF montre le départ parallèle et le retour de la branche conforme avant l’ouverture de la boîte de production. La branche non conforme aboutit à l’information de l’opérateur. Les deux boucles de remplissage sont restituées sous forme de tableau. |
| Q5 et Q6 | Perte de mise en forme et du chronogramme | Le sixième terme de la première somme, en gras sur la page 4, correspond à la prise d’image de 1 s. Cette seconde est comptée une fois. Les créneaux sont lus après les retours à l’origine. |
| Q7 à Q10 | Attribution individuelle incertaine | La page 4 regroupe les quatre numéros et la page 5 ne les répète pas. Par convention, Q7, Q8 et Q9 suivent les figures 1, 2 et 3, puis Q10 reprend le tableau. Le contenu des quatre réponses est couvert. |
| Q11 à Q13 | Données de chiffrage partielles | La cote de 1 300 mm figure en vue de dessus. La hauteur de grillage manque. La surface de 3,8 m² est déduite des 950 € à 250 €/m². Les tunnels sont représentés, sans prix distinct. Aucun coût supplémentaire n’est inventé. |
| Q13 | Portée de la justification | Le document invoque la proximité de l’opérateur sans donner la référence d’une norme. Le choix du modèle collaboratif et les coûts nuls de deux lignes du devis restent propres à ce scénario. Aucune conformité générale de l’installation n’est affirmée. |
| Q14 et Q15 | Précision technique | Le critère magnétique est la présence d’une surface ferromagnétique. La compatibilité avec l’accumulation sans pression tient à la commande indépendante des zones de rouleaux. |
| Q17 | Distance d’arrêt absente, incidence sur le dimensionnement | Six pas de 90 mm offrent 540 mm pour une caisse de 500 mm, donc la distance d’arrêt est au plus de 40 mm. Aucun chiffre plus précis ne découle des deux colonnes. La marge globale de 40 mm sur les 2 200 mm disponibles est une autre grandeur. |
| Q18 et Q19 | Légendes dissociées des équipements dans le texte | Le PDF permet de distinguer le convoyeur de caisses relié au routeur du convoyeur de savons dont la vitesse est réglée par le variateur. Les alternatives sont Modbus ou CANopen côté variateur et Modbus ou Ethernet côté robot. |

## Vérifications croisées

- **Cadence et temps libres.** Les trois sommes de Q5 donnent 8,5 s, 5,5 s et 6 s. Les créneaux de 10 s, 7 s et 6,5 s laissent respectivement 1,5 s, 1,5 s et 0,5 s. Chaque séquence tient dans son propre créneau.
- **Implantation.** La figure 1 donne un rectangle de 725 mm sur 675 mm. La cote de 1 125 mm de la figure 2 est un diamètre. La figure 3 place le convoyeur de boîtes hors de la bande de 1 000 mm. Les dimensions proviennent des cotes imprimées. Les tracés sont décrits dans le texte sans extrapoler de dimensions à partir des ruptures d’échelle.
- **Coûts.** Le supplément commun aux deux solutions classiques est de 5 150 € TTC. Les totaux sont 26 150 €, 25 150 € et 26 000 €. Le choix du robot collaboratif représente 850 € de plus que la solution la moins chère.
- **Convoyeur et commande.** Le pas commun doit respecter 130 mm au maximum. Quatre zones de 600 mm dépassent l’espace disponible de 200 mm. Quatre zones de 540 mm y tiennent. La commande des quatre zones peut être assurée par deux cartes de deux zones ou une carte de quatre zones.

**Les deux versions traitent les 19 questions.** Les réserves qui subsistent concernent le rattachement individuel des figures aux Q7 à Q10 et les données non publiées dans les neuf pages, notamment la hauteur du grillage et la distance d’arrêt exacte.
