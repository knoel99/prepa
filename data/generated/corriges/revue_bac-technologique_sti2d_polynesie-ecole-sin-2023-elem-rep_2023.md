# Bac technologique STI2D — Polynésie Ecole SIN 2023 elem rep 2023 · Revue

## Périmètre de la relecture

Le fichier `data/sources/annales/bac-technologique_sti2d_polynesie-ecole-sin-2023-elem-rep_2023/sujet.txt` a été lu en entier, y compris les documents techniques et les documents réponses. Il s’agit des **éléments de réponse** de l’épreuve. Le PDF associé comporte 28 pages, malgré la mention de 33 pages en couverture. La dernière question, B.6, est posée sans réponse.

L’énoncé candidat de la même session, `data/sources/annales/bac-technologique_sti2d_polynesie-ecole-sin-2023_2023/sujet.txt`, et son PDF ont servi à vérifier les consignes, les données des capteurs et les annexes DTS1 à DTS8. Les renvois ci-dessous utilisent la pagination imprimée de chaque document. Les vérifications se limitent aux fichiers du dépôt.

Les deux corrigés suivent les **29 questions** dans l’ordre, avec 17 questions communes, 6 questions en A et 6 en B. Les mentions répétées de 1.6 sur DR2 et de A.1 sur DRS1 renvoient aux questions déjà traitées. Les réponses à reporter sur DR1, DR2, DRS1 et DRS2 sont fournies dans les solutions correspondantes.

## Écarts relevés et corrections apportées

| Repère | Nature et importance | Décision de rédaction |
|---|---|---|
| 1.2 et 1.3 | Précision de vocabulaire | Le chemin du DT2 aboutit à la RT globale pour l’existant. Les critères présentés sous l’intitulé RT 2012 du DT3 sont ensuite appliqués au cas étudié. Le besoin bioclimatique et le coefficient de transmission du bâti sont distingués. |
| 1.3 | Justification incomplète, importante | Le DT4 donne deux tests de consommation. Le scénario 1 baisse de 32,58 % mais dépasse sa référence de 144,26 avec 171,04 kWh d’énergie primaire par m². Le scénario 2 atteint 99,43 pour une référence de 133,47. Il est seul conforme. |
| 1.6 et 1.7 | Contradiction entre documents | Le DR2 des éléments de réponse indique un déclenchement sous 17 °C. Le DR2 candidat, page 20, indique 18 °C et les tracés du DT6 évoluent entre environ 18 et 20 °C. La réponse à 1.7 s’appuie sur les tracés. Les positions des blocs et le classement des signaux reprennent le DR2 rempli. |
| 1.7 et 1.9 | Confusion possible entre indicateurs, importante | Les rapports 4,6 et 3,50 concernent respectivement la durée de chauffe simulée et la consommation primaire de chauffage. Le gain global de 60,81 % concerne tous les postes du scénario 2. La baisse de facture de 30 à 50 % est un objectif dont la réalisation dépend aussi des tarifs. |
| 1.11 | Référence produit divergente, mineure | Les réponses nomment le DN130B. Le DT9 porte la référence DN140B LED20S/840 PSD-E WR. Les corrigés emploient le nom CoreLine Downlight et les valeurs de la fiche. L’angle d’ouverture demandé est 120°. La ligne distincte « Faisceau du luminaire » indique 90°. |
| 1.13 | Erreur numérique, majeure | Le numérateur 340 imprimé dans le quotient contredit les 300 lx du DT1. Avec 300 lx pour exigence et environ 140,3 lx par appareil, le facteur vaut 2,14. La question suivante fixe 2,15. |
| 1.13 à 1.17 | Périmètre du calcul, important | L’implantation 3 compte 41 appareils. Les 30 appareils correspondent au minimum théorique et à l’hypothèse explicite du bilan annuel. Aucune implantation à 30 appareils n’est présentée dans le DT10. |
| 1.15 et 1.17 | Interprétation physique, majeure | Le passage de 80 à 107 lm/W donne 33,75 % de gain d’efficacité. Pour un même flux et une même durée, la réduction théorique d’énergie vaut environ 25,2 %. Les 60 % de la gestion sont une hypothèse distincte. |
| 1.16 | Arrondi prématuré, mineur | Les 1 107 kWh initiaux se décomposent en 442,8 kWh consommés et 664,2 kWh évités. L’économie vaut 132,84 € au tarif donné, soit 133 € à l’euro près. |
| A.3 | Divergence d’un facteur dix, majeure | La première ligne cite 10 000 lx, alors que l’énoncé candidat, page 23, et le réglage 0 à 5 V portent sur 1 000 lx. Les deux cas sont calculés. À 10 000 lx le photocourant vaut 100 µA. À 1 000 lx, les 10 µA justifient une résistance de 500 kΩ. |
| A.4 | Correspondance tension-éclairement erronée, majeure | La sensibilité de 5 mV par lux fait correspondre 100 mV à 20 lx, conformément à la page 24 du sujet candidat. La mention 100 lx dans les éléments de réponse est erronée. Avec le quantum exact, le quotient vaut 20,48 avant troncature. Le code reste `0000010100`. |
| B.3 | Adresse réseau erronée, majeure | Le préfixe `178.16` est une coquille. L’énoncé et les baux concordent sur `172.16.0.0/16`. Le DTS4 décrit un Raspberry Pi 4, malgré la mention de la version 3 dans les éléments de réponse. L’identification repose sur la MAC et donne `172.16.48.41`, statique. |
| B.5 | Chemin manquant, majeur | Les deux URL proposées dans les éléments de réponse omettent `save_seuil.php`. L’attribut `action` du DTS7 impose ce chemin relatif. Les deux boutons sont de type `submit` et seul le bouton choisi fournit sa valeur à `btn`. |
| B.6 | Réponse absente | La conclusion relie le réglage par navigateur, la passerelle Ethernet à adresse fixe, la carte AL DALI HAT et la commande des gradateurs par zone. |

## Figures, lectures et limites

- **DT1, DT2 et DT4** (éléments de réponse, pages 12, 13 et 15). Les dessins et les tableaux de résultats manquent dans l’extraction texte. La lecture du PDF rétablit les exigences, les embranchements et les deux colonnes de référence. La case de conformité du confort d’été est exploitable sans valeur numérique de température.
- **DT6, DT8, DT9 et DT10** (pages 17 et 19 à 21). Les créneaux de chauffage, les courbes de coût, la fiche du luminaire et les cartes isolux sont lisibles dans le PDF. Les coûts à dix ans et les niveaux d’éclairement sont des lectures approchées. Les courbes isolux justifient le choix au centre sans garantir 300 lx en tout point de la pièce. Les relations simplifiées de 1.11 et 1.12 sont celles du sujet candidat, page 7.
- **DR2 et DRS1** (pages 23 et 28). Les positions et les intitulés ont été vérifiés sur les schémas remplis. Les tableaux des corrigés remplacent le dessin perdu dans le texte. Pour DR2, « externe » qualifie un signal échangé par un composant, y compris la température intérieure mesurée.
- **DTS1 à DTS3** (sujet candidat, pages 27 à 29). Le diagramme de blocs, le diagramme de séquence et la courbe de gradation complètent les réponses. La valeur 180 se lit sur l’axe vertical du DTS3. La projection sur l’axe horizontal donne environ 30 %. Le nombre d’appareils de la zone dessinée n’intervient dans aucune des questions A.1 à A.6.
- **DTS4 à DTS8** (sujet candidat, pages 30 à 33). L’aperçu du formulaire fournit les valeurs 250 et 300. Pour écrire des URL absolues, les solutions reprennent le protocole HTTP de l’exemple du DTS8 et supposent le formulaire à la racine du site. Le code côté serveur n’est pas fourni. L’effet du bouton d’annulation sur les données enregistrées demeure inconnu.

Toutes les questions disposent d’une solution. Les résultats fondés sur les figures sont bornés à ce que les pages locales permettent de lire ou de déduire.
