# Bac technologique STI2D — Le sujet de Nouvelle Calédonie STI2D au format Pdf pour une lecture rapide 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.3 Astra max · vitesse standard

## Revue des deux versions

**Épreuve 15ET2D, session 2015.** La rédaction s’appuie sur le texte intégral du sujet et sur les figures du PDF conservé dans le même dossier. Le contrôle porte sur les deux corrigés rédigés pour cette épreuve. Aucune copie antérieure ni aucun rapport de jury n’a servi de référence.

**Couverture.** Les 19 questions de la première partie et les 5 de la seconde figurent dans l’ordre du sujet. Les mentions répétées sur les documents réponses renvoient aux mêmes questions. La rubrique « Synthèse » contient deux calculs numérotés, Q1.4.7 et Q1.4.8.

## Limites du dossier et décisions de lecture

| Repère | Importance | Constat et traitement |
|---|---|---|
| Pagination | Mineure | La couverture annonce 24 pages. Le dossier fourni en comporte 25. Les DT1 à DT12 occupent les pages 13 à 23 et les DR1 à DR4 les pages 24 et 25. |
| Q1.1.2 à Q1.2.5 | Importante | Les nomenclatures, les axes et les formules de pesage disparaissent en partie ou en totalité de `sujet.txt`. Les vues du PDF, pages 4, 5 et 14 à 16, permettent de les rétablir. La vue de détail de l’unité possède sa propre légende de 1 à 8. |
| Q1.3.2 | Importante | La trame est une image. La capture de la page 6 donne la source `109.27.63.109` et les octets `32 34 32`. Les 242 vaches du relevé sont distinctes de l’effectif de 250 utilisé pour dimensionner l’équipement et calculer le surcoût. |
| Q1.3.3, projecteur | **Donnée manquante** | Même dans le PDF, le DT7 donne les caractéristiques électriques sans flux en lumens ni efficacité en lm/W. Le choix est donc conditionnel. Le 400 W est plus efficace si son flux dépasse 1,6 fois celui du 250 W. Les seules intensités électriques ne permettent pas de conclure. |
| Q1.3.3, DR1 | Convention de codage | Le DT7 indique que le numéro porté par le boîtier fournit les deux caractères de l’adresse. On code directement `1` et `8` en ASCII hexadécimal, soit `31 38`, après le départ `3A`. Les champs préremplis restent inchangés. |
| Q1.4.1, DR2 | Lecture graphique | Les entrées du modèle viennent de la fiche du DT8 à 1 000 W/m². La première ligne du DR2, déjà imprimée, est conservée malgré ses arrondis et l’écart avec la courbe simulée. Les lignes à 600 et 200 W/m² sont des estimations aux extrémités des courbes DT8 et DT11. Une différence d’un dixième de volt n’est pas significative à cette échelle. |
| Q1.4.2 | Lecture graphique | Le tracé de puissance du DT9 montre deux sommets. Le maximum global est voisin de 72 W vers 9,5 V. Celui de 33 W vers 20 V est local. |
| Q1.4.4 | Ambiguïté d’unité | Le texte parle de production d’électricité pour les 3,85 kWh/m² par jour. On les interprète comme l’énergie solaire reçue avant conversion pour utiliser le rendement global fourni. Les 11,7 MWh électriques annuels obtenus sont cohérents avec l’estimation de la synthèse. |
| Q2.2.1 | Hypothèse de répartition | Le plan de la page 12 montre dix modules dans la longueur et sept dans la pente. En partant du pignon, huit axes de section, de 0 à 14 m, sont sous le champ de 14,99 m. Le calcul donne la charge moyenne sur huit traverses de 5 m du seul versant équipé, avec une répartition uniforme du poids. |
| Q2.1.2 et Q2.2.2, DR4 | Restitution graphique | Les réponses décrivent la zone à entourer sur chaque figure, au faîtage. Elles indiquent le signe de la composante verticale et son amplitude. Le cercle du DT12 près du poteau concerne la contrainte. |

## Vérifications des résultats

- **Pesée.** Le total de 6 385 N et les charges de bord de 3 095 N et 3 440 N donnent des coordonnées de 1 212 mm et 474 mm après arrondi.
- **Commande OPALE.** Le flotteur à 1 interdit le départ. Le décompte de 90 s en marche suivi de 210 s à l’arrêt reconstitue les 5 min du cycle DR3.
- **Échangeur.** Le DT1 cite environ 30 °C pour illustrer l’exigence de refroidissement. Les calculs emploient les températures propres au circuit des pages 8 et 9, de 35 à 20 °C dans l’échangeur, puis de 20 à 4 °C dans le tank. La chaleur transmise à l’eau atteint 27 359 kWh et l’économie électrique du tank atteint 23 638,5 kWh.
- **Bilan électrique.** La production photovoltaïque et l’économie du tank totalisent environ 35 337 kWh par an. La synthèse utilise l’estimation fournie de 35 000 kWh sur 91 250 kWh, soit 38,4 %. L’électricité photovoltaïque est injectée sur le réseau.
- **Charpente.** Le DT12 donne 26 955 320 Pa puis 32 988 584 Pa. Le DR4 donne −5,835 mm puis −7,104 mm. Les deux hausses, 22,38 % et 21,75 %, respectent séparément la limite de 25 %. La conclusion reste circonscrite aux charges simulées.

Les réponses aux quatre documents figurent dans les solutions correspondantes. Seul le choix du projecteur en Q1.3.3 reste conditionnel, faute de données sur les flux lumineux.
