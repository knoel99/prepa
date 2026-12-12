# Revue du corrigé — Bac technologique STI2D 2I2D SIN 2025 — Bateau nettoyeur

## Périmètre de la relecture

Le fichier `sujet.txt` demandé porte le code **25-2D2IDSINPO1C**. Ses 15 pages contiennent des éléments de correction et des documents réponses remplis. La revue porte sur ces éléments et sur leur restitution dans les deux versions rédigées.

La lecture intégrale du texte a été complétée par celle du PDF associé pour les tracés. L’énoncé correspondant **25-2D2IDSINPO1**, présent dans le dossier voisin `bac-technologique_sti2d_bac-sti2d-2i2d-sin-2025---bateau-nettoyeur_2025`, a permis de contrôler les questions, les consignes, les figures et les annexes. Les pages citées ci-dessous sont les pages numérotées sur les documents.

La partie commune compte **20 questions** (4, 5, 9 et 2 dans les parties 1 à 4) et la partie SIN **18 questions** (2, 7 et 9 dans les parties A à C). Les deux corrigés reprennent les **38 repères** dans l’ordre du fichier demandé. Les titres des parties 2 et 3 suivent sa formulation. Les simples renvois aux DR et DRS ont été remplacés par les réponses correspondantes.

## Corrections apportées

| Repère | Nature et importance de l’écart | Décision de rédaction |
|---|---|---|
| Q1.1 et Q1.3 | Passages tronqués et renvois incomplets | Les chiffres et l’horizon 2040 ont été vérifiés sur le DT1. Le DT2 mentionne la navigation, l’empreinte carbone et l’accueil du public. La mission scientifique est explicitée dans la mise en situation et corroborée par le laboratoire du DT3. |
| Q3.1 | Erreur d’unité, majeure | Le produit de 110 kW par 6 h fournit **660 kWh**. La page 4 du corrigé donne des kW. Le calcul sur 21 jours confirme 13 860 kWh. |
| Q3.8 | Confusion de symbole, mineure | Les 72 MWh évitant la dépense de fioul correspondent à l’énergie embarquée. Le besoin global reste de 110 MWh. Le montant de 15 480 € est conservé. |
| Q3.9 | Arrondi intermédiaire, incidence sur la durée | Le quotient de 690 000 € par 15 480 € vaut environ 44,57 transits. On atteint l’équilibre pendant le 45e, après 936 jours environ. Quarante-cinq transits entiers dureraient 945 jours. |
| Q4.1 et Q4.2 | Deux notes inversées sur le DR3, erreur majeure pour le tableau | Le DT5 donne à l’acier une très bonne résistance aux chocs et impose une surveillance régulière de la corrosion. Les deux premières notes sont donc **+1 puis −1**, dans l’ordre des colonnes. Le total de +1 et le choix de l’acier restent inchangés. |
| QC.2 | Hypothèse d’adressage manquante, importante | Un `/28` est optimal en capacité pour sept hôtes, avec sept adresses libres. Dans `192.168.110.128/28`, il faut réattribuer `.128` et `.143`, réservées, ainsi que `.210` et `.240`, hors du bloc. Conserver les sept adresses telles quelles dans un même sous-réseau impose de garder le `/24`. |
| QC.6 | Octet surnuméraire, erreur majeure de trame | La page 15 du corrigé affiche `00 02` pour le compteur. Le DTS4 et la capture surlignée de la page 24 de l’énoncé établissent un champ d’un seul octet **`02`**. Les cinq octets après le champ de longueur sont `01 03 02 19 3D`. |

## Figures et limites de lecture

- **Q2.4, DR1.** L’extraction textuelle laisse principalement les axes. Le tracé du PDF corrigé, page 7, confirme la projection de 22 h vers environ 1,75 t. La marge de 50 kg reste une estimation graphique.
- **QA.1 et QA.2, DTS1 et DRS1–DRS2.** Le texte perd les losanges et la courbe. Le diagramme de séquence de l’énoncé, page 25, indique **200 °C** pour le premier seuil. Le losange de la page 28 indique **250 °C**. Le tracé corrigé, page 14, place le premier front au voisinage de 250 °C. Les deux versions conservent ce seuil et précisent la divergence. Le second seuil est 600 °C. Les fronts sont situés vers les troisième et sixième divisions. Aucune durée en minutes par division ne peut être déduite des axes.
- **QB.1 et QB.3.** Le DTS2 permet de distinguer le TT-W2003, à l’entrée de l’échangeur, du TT-W2001 et du TT-W2005. Le DRS3 confirme les deux liaisons analogiques puis le mot numérique de 14 bits.
- **QB.4 à QB.7, DRS4.** Le code maximal représente 1 638,3 °C. L’énoncé fixe ensuite 1 638 °C pour le tracé. La lecture de 65 mV se fait sur le prolongement en pointillés et conduit à un gain approximatif de 154. Cela valide le dimensionnement dans le modèle fourni. Les erreurs réelles de mesure ne sont pas chiffrées.
- **QC.3 à QC.9.** Les captures des pages 23 et 24 permettent de vérifier les adresses, les 12 octets de requête et les 11 octets de réponse. Le registre `0x000C` désigne le capteur. Son contenu `0x193D` vaut 6 461 dixièmes de degré, soit 646,1 °C. Cette mesure ponctuelle se situe 153,9 °C sous la limite de pleine charge.

## Cohérence des bilans

**Collecte.** Le facteur de conversion du nœud est celui de l’énoncé. En Q2.3, la surface horaire arrondie à 0,269 km²/h donne 1,345 t par jour. Avec toutes les décimales, on obtient environ 1,346 t. Pour Q2.4 et Q2.5, la masse de 1,70 t par jour est fournie pour les quatre moyens de collecte réunis.

**Énergie.** Le DR2 arrondit la puissance des hydro-générateurs à 133 kW et aboutit à 70 980 kWh. Le calcul à 132,8 kW donne 70 896 kWh. Les **72 MWh** de Q3.7 et Q3.8 sont une donnée de l’énoncé, distincte de ces deux résultats.

**Rentabilité.** Le délai de 2,56 ans suppose une succession continue de transits identiques de 21 jours. Les 300 jours du DT4 concernent la collecte. Le nombre effectif de transits par année civile reste inconnu. La qualification « discutable » vaut donc sous l’hypothèse de continuité.
