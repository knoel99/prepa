# Revue du corrigé — Bac technologique STI2D, Architecture et construction — Nouvelle-Calédonie 2023

## Périmètre de la relecture

Le fichier `sujet.txt` demandé correspond aux **éléments de correction 23-2D2IDACNC1C**. Les treize pages ont été lues, y compris les DR1 à DR4 et le DRS1 remplis. Le PDF du même dossier permet de vérifier les tracés, les cases et la disposition des champs.

Les consignes et les données techniques ont été confrontées à l’énoncé **23-2D2IDACNC1** du même dépôt, dans `data/sources/annales/bac-technologique_sti2d_bac-sti2d---architecture-et-construction---nouvelle-caledonie---2023_2023/`. Les numéros de page ci-dessous sont ceux imprimés sur les documents. La revue porte sur ces sources et sur les deux rédactions produites.

Les deux versions traitent **29 questions** dans l’ordre du sujet. Les 21 questions communes se répartissent en quatre parties de 4, 4, 9 et 4 questions. Les 8 questions spécifiques se répartissent entre A et B. Les réponses des cinq documents à rendre figurent aux questions correspondantes.

## Écarts qui modifient le raisonnement ou la conclusion

- **Q3.9 — Précision importante sur la parité.** La page 4 du corrigé attribue à la parité une garantie de fiabilité. Le DR3 donne bien deux bits à 1 et une parité à 0. Une erreur isolée est détectée, mais deux inversions peuvent conserver une parité paire. Les deux versions valident la cohérence de la commande reçue et précisent la portée du contrôle. La chaîne n° 3 est donnée par la situation de la page 7 de l’énoncé. L’octet hexadécimal `11` indique la fermeture de la trappe orange.
- **Q4.3 et Q4.4 — Contradiction numérique majeure.** La page 5 du corrigé calcule 3 886 kg de CO₂ puis annonce plus de quatre tonnes. La production de 48 575 kWh à 80 g par kWh donne **3,886 t par an**, soit 114 kg de moins que quatre tonnes. Il s’agit des émissions évitées pour la production électrique remplacée selon le facteur du sujet.
- **Q4.4 — Réserve importante sur la rentabilité.** Le dossier ne fournit ni tarif d’achat de l’électricité consommée par le centre, ni durée de vie des panneaux ou de l’onduleur. On peut calculer la recette de vente et le temps de retour simple. La rentabilité nette reste conditionnée par les dépenses et la durée d’exploitation.
- **QA.1 et QA.2 — Confusion majeure entre moment et contrainte.** La page 11 du corrigé attribue au moment fléchissant le résultat de la division par le module de flexion. Le moment s’exprime en N·mm, le module en mm³ et leur quotient est une contrainte en MPa. Le dénominateur du coefficient de sécurité est cette contrainte. B2 satisfait au critère de résistance. En QA.3, sa flèche dépasse de 0,7 mm la limite de 16 mm.
- **QB.1 à QB.4 — Deux efforts distincts, incidence numérique importante.** Le DRS1 conduit à **2 540 N**. La première phrase de B.2, page 22 de l’énoncé, fixe **2 300 N**. L’écart ne provient pas des arrondis. Les versions conservent le calcul de B.1 et utilisent la donnée explicite de B.2 pour la suite, comme les pages 11 et 12 du corrigé. Avec 2 540 N, on trouverait à titre de contrôle 0,747 MPa en appui direct et 0,0254 m² au minimum. Dans les deux cas, il faut élargir l’appui.
- **QB.4 — Portée de la conclusion.** La semelle de 20 cm de côté fournit 40 000 mm². Sous 2 300 N, la pression vaut 0,0575 MPa. L’effort admissible de 4 000 N laisse 1 700 N pour le poids propre après application du coefficient 1,35. Le poids de la semelle est inconnu. Il manque aussi son épaisseur et son poids volumique pour le calculer. La réponse reste donc un prédimensionnement.

## Précisions de calcul et arrondis

- **Q1.1 à Q1.4.** Les masses des trois flux totalisent 197 600 tonnes par an. Le graphique du DT3 compare les modes de collecte sur 50 ans. La valeur négative du multiflux traduit un crédit net d’énergie non renouvelable. Le gain de 2 800 000 équivalents-jours est la différence entre les deux bilans.
- **Q2.1 à Q2.4.** Le volume sphérique est voisin de 0,06545 m³. L’énoncé fournit directement 1 384 sacs théoriques pour une benne de 90 m³. La majoration porte sur ce nombre, ce qui donne 1 730 sacs. La page 5 fixe ensuite 1 800 sacs pour l’étude du débit. La cadence prescrite vaut pour une ligne. Le temps de 9 h indiqué dans le guidé correspond à 18 remorques au débit minimal cumulé, hors interruptions.
- **Q3.4 à Q3.8.** La trame est décrite ici au niveau d’un caractère. Le relevé de 104,16 µs donne environ 9 600,6 bit/s, compatible avec le réglage. Les onze intervalles donnent 1 145,76 µs en conservant la lecture du DR3. La suite temporelle `10001000` devient `00010001` lorsque les bits sont rangés du poids fort au poids faible.
- **Q4.2 — Coquille de saisie.** La page 5 du corrigé affiche « 150 00 ». Les deux versions reprennent les 150 000 € indiqués page 8 de l’énoncé. La somme des douze productions mensuelles du DT8 confirme 48 575 kWh. La recette exacte de 9 229,25 € par an donne un retour simple d’environ 16,25 ans.
- **QA.1 — Lecture graphique.** L’annotation du DTS1 porte $1{,}71\times10^6\ \mathrm{N\,mm}$, contre $1{,}70\times10^6\ \mathrm{N\,mm}$ dans le corrigé. Avec le module de 43 800 mm³ du DTS2, les deux valeurs conduisent à 39 MPa au mégapascal près.
- **QB.1 — Arrondis intermédiaires.** La somme non arrondie des charges permanentes vaut 1 881,629 N. Le DRS1 rempli indique 1 881,5 N en retenant 408 N et 385,5 N pour les poids propres. L’effort ultime arrondi au newton reste identique.
- **QB.4 — Arrondi du côté minimal.** La racine carrée de 0,023 m² vaut environ 0,15166 m. La valeur tronquée à 0,151 m du corrigé serait trop petite si on la retenait comme dimension. Le choix proposé de 0,20 m est conservé.

## Figures et limites de lecture

L’extraction texte omet des flèches, des paliers et plusieurs légendes. Les PDF locaux ont permis de contrôler les informations suivantes.

- **Q1.2, Q1.3 et Q2.3.** Le diagramme de contexte page 3 identifie le biométhane. La figure 2 page 5 cote à 1,5 m l’écart entre sacs orange. Le DT3 page 10 permet une lecture approchée des barres. Les valeurs retenues sont celles du DR1 corrigé page 6, qui signale lui-même le manque de précision de l’échelle.
- **Q3.1 à Q3.9.** Le DT6 page 12, la figure 4 page 7 et le DR3 page 17 confirment les adresses, les ordres et le sens de transmission des bits. Les crochets remplacent l’ovale du DR3 corrigé. Le niveau bas à prolonger pendant la parité est décrit explicitement.
- **Q4.1 et Q4.2.** Le DT7 page 13 distingue la part des besoins couverts du rendement des modules. Le DT8 page 14 fournit l’énergie alternative annuelle. L’ordre des conversions et la place du compteur sont contrôlés sur le DR4 corrigé page 9.
- **QA.1 à QB.4.** Les DTS1 à DTS3, pages 23 à 25, permettent de vérifier le moment, la flèche de 16,7 mm, le module de flexion et la section d’acier de 34 cm². La proposition d’un IPE 140 en QA.4 illustre une augmentation de rigidité. Il faudrait vérifier la flèche de la poutre modifiée, par calcul ou par simulation. La partie B conserve l’IPE 120 prévu par son énoncé.

Aucune question ne reste sans réponse faute de figure lisible. Deux limites subsistent. L’échelle du DT3 impose une lecture approchée du bilan et le poids inconnu de la semelle empêche la validation définitive de l’appui.
