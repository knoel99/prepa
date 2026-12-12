# Revue du corrigé — Bac technologique STI2D SIN 2024, Polynésie — CIME

## Périmètre de la relecture

Le fichier `sujet.txt` demandé reproduit les 21 pages du document de correction **24-2D2IDSINPO1C**. Il a été lu intégralement, y compris les documents réponses. La relecture confronte les deux rédactions à cette source et aux données de l’énoncé.

L’énoncé candidat **24-2D2IDSINPO1**, également présent dans les annales du dépôt, fournit les hypothèses, les figures et les documents techniques auxquels renvoie le corrigé. Les pages citées ci-dessous sont celles imprimées sur les documents. Les deux versions traitent dans l’ordre **27 questions communes et 12 questions spécifiques**, sans omission.

## Corrections apportées

### Points qui modifient un raisonnement ou une donnée

- **Q1.5 et Q1.6 — Périmètre du bilan, gravité majeure.** La synthèse de la page 4/21 qualifie de consommations par passager les 1 180 et 1 710 kWh d’énergie primaire calculés pour toute la délégation. Les deux rédactions séparent les consommations par place à plein chargement, les consommations rapportées aux 91 voyageurs et les totaux du trajet. Le facteur de 1 409 g éq. CO₂/km concerne un car. Pour deux cars sur 186 km, il conduit à 524,148 kg éq. CO₂. Le zéro des vans vaut pour les émissions directes en circulation.
- **Q2.4 — Inégalité de sécurité inversée, gravité majeure.** La page 5/21 indique à tort $2\geqslant\sigma_e/\sigma$. Pour résister avec la marge exigée, le rapport $\sigma_e/\sigma$ doit être au moins égal à 2. Les contraintes admissibles sont donc 16 MPa pour le bois, 147,5 MPa pour l’acier et 30 MPa pour le béton. La conclusion favorable aux trois poteaux reste valable en compression simple.
- **QA.3 — Décimale du DRS2, gravité majeure.** À 23 °C, la page 19/21 donne 0,023 V. Avec 10 mV/°C, le LM35 produit **0,230 V**. Cette valeur redonne les 1,825 V après adaptation, puis le code décimal 373, soit `0101110101` sur dix bits et `175` en hexadécimal. Les autres colonnes de cette ligne sont cohérentes.
- **QA.6 — Effet de la bande proportionnelle, gravité majeure.** La page 17/21 suggère d’élargir la bande pour réduire l’écart statique. Dans la zone linéaire du DTS4, pour une même commande nécessaire à l’équilibre, l’écart est proportionnel à la largeur de bande. L’élargir réduirait le gain et augmenterait cet écart. Le DTS6 confirme 0,3 °C d’écart pour 10 % de commande et une bande de 3 °C. Les corrigés retiennent le constat de stabilité et l’effet possible d’une action intégrale.

### Arrondis, conventions et précisions

- **Q1.2 et Q1.3 — Arrondis intermédiaires, gravité mineure.** La consommation exacte du van sur l’aller est de 38,688 kWh. Le document retient 56,7 L par car et 38,68 kWh par van, puis annonce respectivement 215,46 € et 103,68 € pour la délégation. Avec 56,73 L et 38,688 kWh conservés jusqu’à la fin, les coûts s’arrondissent à **215,57 €** et **103,71 €**.
- **Q1.4 et Q1.5 — Précision des coefficients, gravité mineure.** Le rendement de 94 % de la page 5/44 lève l’ambiguïté de la graphie `094`. Les facteurs arrondis à 0,052 et 0,101 par place-kilomètre expliquent les totaux de la source. Le calcul par véhicule sans arrondi intermédiaire donne **1 185,29** et **1 716,78 kWh d’énergie primaire**. L’ordre des deux solutions reste le même.
- **Q4.2 — Rubans fractionnaires, gravité mineure.** Les 31,2, 51,6, 43,4 et 29,4 du DR4 sont des équivalents en rouleaux de 5 m. Pour des commandes séparées, il faut prévoir 32, 52, 44 et 30 rouleaux. Seule la longueur posée contribue à la puissance. Les 400 W du DT8 et la limite de 16,5 A sous 24 V, soit 396 W, conduisent aux mêmes nombres de blocs avec une répartition adaptée.
- **QA.4 — Arrondi du DRS3, gravité mineure.** Les valeurs 66,66 % et 6,66 V sont tronquées. À 16 °C, la fraction de pleine échelle est de deux tiers. Les valeurs arrondies au centième sont 66,67 % et 6,67 V.
- **QA.5 — En-tête du fichier, gravité mineure.** La division par 981 165 octets à la page 16/21 répète les 45 octets d’en-tête chaque année. Dans un fichier unique, on réserve ces 45 octets une fois puis on compte 981 120 octets par année de 365 jours. Le maximum reste **4 076 années complètes** avec la limite décimale de 4 Go imposée par le sujet.

## Figures et données absentes de l’extraction texte

Les renvois « voir document réponses » laissent plusieurs figures vides dans le texte. Les tracés, valeurs et instructions ci-dessous ont pu être vérifiés sur les PDF locaux.

- **Q2.2 à Q2.5.** La figure 3 de la page 7/44 donne la charge de tête de 19 600 N. La page 8/44 demande d’ajouter le poids propre. L’approximation $g\simeq10\ \mathrm{N/kg}$ reproduit les trois contraintes du DR1. Avec 9,81 N/kg, l’acier donnerait 3,37 MPa au lieu de 3,39 MPa. Le classement du DR2 reste inchangé.
- **Q3.1 à Q3.4.** Les DT3 à DT6 distinguent les effectifs, le débit maximal par caisson, la vitesse limite de 4 m/s pour une salle de sport et la perte de charge des filtres. La section intérieure de 2 550 × 935 mm de la page 9/44 détermine la vitesse. Les dimensions hors tout de la page 15/44 servent à identifier le caisson.
- **Q4.2 à Q4.4.** La consigne de la page 7/21 est interrompue après le renvoi au DR4. La page 10/44 et les DT7 à DT11 précisent les calculs, le câblage du bouton et la priorité des sélections. Les deux algorigrammes du DR5, page 12/21, sont transcrits en pseudo-code avec le retour d’interruption.
- **QA.2 à QA.6.** Les DTS1 à DTS6 et le DRS1, page 19/21, permettent de donner les points des deux droites, les niveaux de commande, la taille des lignes du CSV et les températures en régime établi. Le comptage des octets suit le codage explicité par le DTS5.
- **QB.3 et QB.4.** Les chronogrammes ne subsistent que sous forme de titres dans `sujet.txt`. La page 20/21 a été comparée aux DTS7, DTS9, DTS10 et au DRS5 de la page 43/44. Les deux lettres sont transmises sur vingt temps de bit. Pour les onze créneaux du DRS5, `01101001101` donne `01011101011` après XOR. Les demi-sinusoïdes décrivent la convention graphique simplifiée de l’exercice. Aucune fréquence absolue n’est déduite du croquis.
- **QB.5.** Le DRS6 de la page 21/21 a été lu avec le DTS11 et la feuille à compléter des pages 41 et 44/44. Les deux versions donnent les sept arguments demandés. Le numéro reste masqué comme dans le DTS11. La chaîne du SMS reprend le libellé développé du DRS6 et l’instruction `write(26)` représente la validation sans insérer de caractère de contrôle dans le Markdown.

## Incertitudes et portée des conclusions

- **Q3.4.** Les diamètres sont seulement annoncés inférieurs à 10 µm. Le filtre A7 est le plus fin des modèles qui respectent simultanément le débit, les dimensions et la perte de charge. L’efficacité sur l’ensemble des poussières ne se déduit pas de ces seules données.
- **Q5.5.** Le DR6 candidat de la page 25/44 comporte trois lignes. Le document corrigé, page 13/21, ajoute une ligne « Passerelle Internet » avec trois « OUI ». Le DT12 donne `172.16.0.254/16` pour cette passerelle et le rapport de la page 12/44 décrit trois réseaux en `/24` sans routage entre eux. Les neuf cases demandées sont déterminées. Les corrigés isolent la ligne ajoutée, car le dossier ne décrit aucune route permettant aux postes de joindre cette passerelle.
- **QA.3.** Les 0,196 °C par pas établissent la finesse de conversion. Le LM35 est déjà annoncé à ±0,5 °C à 25 °C. La précision globale exigerait un bilan des erreurs de tous les étages.
- **QB.6.** La parité améliore la détection d’erreurs sur la liaison série locale. Elle ne garantit ni la correction des données ni la remise du SMS au destinataire. Les vérifications concernent les trames et le programme du dossier, sans essai sur un terminal réel.

## Contrôles des deux versions

La numérotation des 39 solutions correspond à celle des deux documents sources. Les 63 indications du guide précèdent les solutions concernées. Le rendu local reconnaît tous les blocs repliables et toutes les formules KaTeX. Les points du DRS1, les codes du DRS2, les niveaux de TX1 et TX2 et les onze intervalles du DRS5 ont été contrôlés par calcul. Les extraits du DRS6 ont passé une vérification de syntaxe C++ avec des déclarations de substitution pour les interfaces matérielles.
