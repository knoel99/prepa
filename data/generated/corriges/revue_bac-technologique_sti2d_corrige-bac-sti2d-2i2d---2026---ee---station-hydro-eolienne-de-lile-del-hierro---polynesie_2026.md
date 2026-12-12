# Revue du corrigé — Bac technologique STI2D, 2I2D, Énergies et environnement, Polynésie 2026

## Périmètre de la relecture

Le fichier `sujet.txt` demandé porte la référence **26-2D2IDEEPO1C**. Ses 13 pages contiennent des éléments de correction et des documents réponses remplis. La rédaction des deux versions s’appuie sur sa lecture intégrale et sur les figures de son PDF. Le dépôt contient aussi l’énoncé **26-2D2IDEEPO1**, de même session, même centre et même enseignement spécifique. Ses questions, données imposées et annexes permettent de vérifier les calculs.

- Le corrigé fourni se trouve dans `data/sources/annales/bac-technologique_sti2d_corrige-bac-sti2d-2i2d---2026---ee---station-hydro-eolienne-de-lile-del-hierro---polynesie_2026/`.
- L’énoncé et les annexes se trouvent dans `data/sources/annales/bac-technologique_sti2d_bac-sti2d-2i2d---2026---ee---station-hydro-eolienne-de-lile-del-hierro---polynesie_2026/`.

Les **32 repères** concordent entre ces deux documents. Les deux versions traitent les 20 questions de la partie commune et les 12 questions de la partie spécifique dans leur ordre d’origine. Les renvois aux DR1, DR2 et DRS1 à DRS5 sont développés. La présente revue porte sur les écarts avec les éléments de correction fournis. Aucun rapport de jury n’a été utilisé.

## Écarts qui modifient une réponse

### Q3.3 et Q3.4 — Bilan carbone, erreur majeure de conversion

Le DT5 donne 31 832 MWh pour le diesel et 31 845 MWh pour l’éolien. Avec les intensités de 956 et 13 g éq. CO₂/kWh du DT6, les masses sont respectivement de 30 431,392 t et **413,985 t**. La page 3 de la correction indique 41 t pour l’éolien. Son total de 30 471 t ne correspond pas non plus à la somme de ses deux postes affichés.

Le bilan recalculé atteint **30 845,377 t**. Le scénario tout-diesel donne 60 875,212 t. La réduction correcte est donc **30 029,835 t**, soit environ 30 030 t, au lieu des 30 404 t annoncées. Le calcul direct sur la production remplacée confirme ce résultat.

$$\Delta m=\frac{31\,845\times(956-13)}{1\,000}\ \mathrm{t}$$

La conclusion sur le seuil de 17 500 t du DT1 reste positive. La part renouvelable annuelle de 50,01 % reste insuffisante pour satisfaire l’autre exigence.

### Q4.1 à Q4.3 — Effort en côte et données imposées, erreurs de calcul

- **Q4.1.** La pente de 5 % donne un angle d’environ 2,8624°. Les 770 N de la source sont compatibles avec un arrondi prématuré à 3°. Avec le DT7 et l’angle conservé en mémoire, on trouve **734,8 N** pour la composante résistante et **968,3 N** pour la force motrice.
- **Q4.2.** La question impose ensuite 1 000 N. Les deux puissances obtenues sont **11,11 kW** et **13,89 kW**. La correction repart de 1 003,5 N.
- **Q4.3.** La puissance mesurée de 14 kW sur 25 min conduit à 5,833 kWh à l’aller et 3,792 kWh au retour. Le total non arrondi vaut **9,625 kWh** et le solde mobilisable **23,175 kWh**. Les deux nombres arrondis de la source, 5,8 et 3,77, donneraient 9,57 kWh. La soustraction imprimée emploie 8,57 kWh, incompatible avec le résultat affiché.

### Q5.1 et Q5.2 — Réseau et bornes IPv4, erreur majeure d’adressage

L’adresse `172.16.32.25/20` de la page 4 est correcte. Le DT8 la rattache au réseau **exploitant**. La mention « Installateur » est une erreur de libellé. L’interface installateur de cette éolienne porte `172.16.16.42/20`.

La correction limite à tort la plage au troisième octet 32. Le masque `255.255.240.0` laisse quatre bits variables dans cet octet, qui va de 32 à 47. La dernière machine est **`172.16.47.254`** et la diffusion **`172.16.47.255`**. La première machine `172.16.32.1` et les 4 094 adresses utilisables sont confirmées. Le DT1 demande que le réseau puisse desservir jusqu’à 2 500 machines.

### QA.5 — Puissance des pompes, erreur majeure qui inverse la conclusion

Les six pompes de 500 kW totalisent 3 MW. Les deux de 1 500 kW totalisent également 3 MW. La page 8 additionne les deux groupes mais annonce seulement 3 MW. Les 4,17 MW électriques qui en découlent correspondent donc à un seul de ces groupes.

La puissance totale est **6 MW**. Avec la convention de la correction, qui traite les puissances unitaires comme des puissances utiles, le rendement de 0,72 conduit à **8,33 MW absorbés**. Même si les valeurs nominales désignaient directement les puissances électriques, la somme de 6 MW dépasserait le solde éolien de 4,6 MW. **Les huit pompes ne peuvent pas toutes fonctionner à pleine charge sur ce seul solde.** Un fonctionnement partiel reste possible.

### QB.4 — Durée du cycle, erreur majeure de périmètre

La correction s’arrête à **30 s**. La charge de 123,3 Ah donne bien une perte de 0,2 Ah depuis les 123,5 Ah initiaux, soit environ 0,16 %. Les 500 trajets annoncés résultent de la division de 80 par ce pourcentage arrondi. Même sur ce seul tronçon, le calcul avant arrondi donnerait 494 répétitions.

Le DTS2 définit un trajet de **100 s**. La courbe redescend jusqu’à environ 122,9 Ah vers 55 s, puis remonte à environ 123,1 Ah. La perte nette lue au dixième est donc de 0,4 Ah, soit environ 0,32 %. En répétant le profil à l’identique, la réserve utilisable de 98,8 Ah autorise 247 cycles si la vérification se fait uniquement en fin de trajet.

Le prélèvement maximal avant récupération est d’environ 0,6 Ah. Au cours du 246ᵉ cycle, le cumul atteint 98,6 Ah. Au cours du 247ᵉ, il atteindrait 99,0 Ah. **Avec ces lectures, 246 cycles complets** respectent le seuil à tout instant. La courbe graduée par pas de 0,2 Ah ne permet pas de garantir un entier précis. Les deux versions donnent explicitement l’hypothèse et l’ordre de grandeur, environ 250 trajets.

## Précisions, arrondis et limites des figures

| Questions | Vérification et traitement retenu |
|---|---|
| Q1.1 à Q1.3 | Le DT1 permet de développer les identifiants. Les deux cotes du DT3 sont lisibles sur le PDF. Le volume de 360 714 m³ est une estimation selon le pavé droit imposé. La forme réelle du bassin est irrégulière. |
| Q2.1 à Q2.3 | Le DR1 graphique rétablit la turbine et l’énergie mécanique. L’exposant de la page 2 est aplati dans le texte. Le produit donne 971 190 000 000 J, soit 269,775 MWh avant rendement et 229,3 MWh après rendement. |
| Q2.4 et Q4.4 | La consommation de 42 GWh par an conduit à deux jours moyens. La page 8 de l’énoncé mentionne aussi trois jours. La question 4.4 demande explicitement deux jours supplémentaires à 5,2 MW et impose 23 kWh par voiture. Le calcul de l’appoint reste indépendant de l’autonomie initiale. Le quotient de 10 852,17 impose 10 853 voitures. |
| Q3.1 et Q3.2 | La correction ne donne que les extrêmes des deux années réunies. Le DT4 permet d’ajouter ceux de 2023, avec des énergies approximatives. Le DT5 fournit les valeurs exactes de 2024. Les parts du DR2 arrondies à l’unité sont confirmées. |
| Q5.4 | La droite du DT9 donne 51,5 °C au code 103. La lecture arrondie de 52 °C est cohérente. |
| QA.1 et QA.3 | Les abaques DRS1 et DRS2 manquent dans l’extraction texte. Les deux PDF permettent de vérifier les axes logarithmiques et les domaines Pelton et centrifuge. Les projections décrites utilisent les valeurs unitaires du DTS1. |
| QB.1 à QB.3 | Le DRS3 permet d’associer chaque grandeur à la bonne liaison. Les pointes du DTS2 se lisent approximativement. Le premier pic est voisin de 60 à 65 A vers 13 s, le second de 175 A vers 27 à 28 s. |
| QB.5 | Les points 1 et 3 sont préremplis. La partie entière des vitesses en rad/s est conservée comme sur le DRS4. Au point 8, le produit de −54 N·m par 201 rad/s vaut −10,854 kW, arrondi à −10,9 kW au dixième, contre −10,8 kW sur la feuille corrigée. |
| QB.6 | Le DRS4 place le couple en abscisse, le DTS3 le place en ordonnée. Les quadrants Q1 et Q4 suivent les signes définis dans le DTS3. Le schéma en texte donne le placement relatif. Les coordonnées numériques font foi. |
| QB.7 | Le DRS5 corrigé, vide dans le texte, montre le rouge de 10 à 55 s environ et le vert de 55 à 90 s environ. Le DTS2 situe le début de la décélération vers 50 s et l’arrêt vers 93 s. Les intervalles colorés suivent le signe du courant, avec une zone finale de courant négligeable. |

Les tableaux, tracés schématiques et consignes de construction remplacent les figures absentes du texte. Les valeurs lues sur des courbes restent des estimations.
