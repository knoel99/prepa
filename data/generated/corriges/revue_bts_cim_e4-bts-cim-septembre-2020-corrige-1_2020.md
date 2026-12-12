# BTS CIM — Épreuve E4 de septembre 2020 · Revue du corrigé

## Périmètre et sources

Le fichier demandé, `data/sources/annales/bts_cim_e4-bts-cim-septembre-2020-corrige-1_2020/sujet.txt`, a été lu en entier, y compris les documents réponses et la grille finale. Il s’agit des quatorze pages d’éléments de correction de l’imprimante d’étiquettes, code 20-CDE4CP-ME1C. La revue porte sur ces éléments et sur leur restitution dans les deux rédactions.

Le PDF `sujet.pdf` du même dossier a permis de relire les tracés des pages COR 8 à COR 13. Les fichiers `sujet.txt` et `sujet.pdf` du dossier local `data/sources/annales/bts_cim_e4-bts-cim-septembre-e4-2020-sujet_2020` donnent le sujet correspondant, code 20-CDE4CP-ME1, avec le dossier technique, le travail demandé et les documents réponses vierges. Ils permettent notamment de distinguer les données imposées pour la suite des résultats intermédiaires.

Les deux versions suivent les **huit activités et les 34 questions** du travail demandé. Les trois étapes 24.1 à 24.3 relèvent de la même Q24. La colonne « Activité » de la grille COR 14 décale les numéros après la première activité. Le sommaire TD1 et les intitulés des feuilles réponses fixent le découpage retenu.

## Écarts numériques et corrections

### Q5 et Q6 — Deux erreurs majeures de décimale

- **Q5.** COR 2 affiche 0,051 rad. La division de 0,036 mm par 7 mm donne 0,00514286 rad, soit 0,29466° environ. Les deux versions retiennent 0,295°. L’angle en degrés imprimé sur COR 2 (0,296°) est proche du résultat malgré l’erreur sur les radians.
- **Q6.** Le même feuillet indique 0,00197 puis 1/51. Le quotient de l’angle unitaire par 15° vaut environ 0,01964. Son inverse vaut 50,91. Le rapport retenu pour la suite est bien 1/51.

### Q1, Q7 à Q11 et Q18 — Notation, arrondis et données de commande

- **Q1, extraction.** Les exposants ont disparu dans la suite « 24 » et « 25 » du texte. Les capacités à comparer sont 16 et 32 codes.
- **Q7, imprécision mineure.** La relation de roulement porte sur une longueur d’arc. Les 0,144 mm d’avance donnent 1,17866° au galet et environ 60,11° au moteur avec la réduction retenue. Quatre pas entiers produisent 0,14373 mm. Pour la Q16, le TD5 prescrit l’avance nominale de 0,144 mm.
- **Q9 à Q11, périmètre des couples.** Le rapport est calculé en Q6 puis imposé au TD3. Le couple de 1,57 mN·m concerne la seule branche du galet 2. La validation du DR2 se fait avec le total de 4 mN·m donné au TD4. À 835 pas/s, la limite de démarrage lue graphiquement vaut environ 12 mN·m.
- **Q18, limite temporelle.** L’intervalle moyen associé à la Q9 est de 1,198 ms par pas. Le DR4 fixe une attente de 1,15 ms dans la boucle. Cette valeur est conservée. Les durées d’exécution des autres instructions ne sont pas chiffrées, ce qui empêche de vérifier la cadence complète par ce seul algorigramme. Le comptage donne bien 500 impressions et 2 000 commandes de pas.

### Q21 à Q30 — Choix techniques et points de fonctionnement

- **Q21 et Q22, deux choix admis.** La cible de 15 mA conduit à 73,3 Ω. La valeur retenue est 68 Ω, la plus proche. COR 4 admet aussi 82 Ω. Le boîtier 0402 de 62,5 mW couvre le cas le plus exigeant, soit 35,6 mW après application du facteur deux.
- **Q23, justification de la grille.** Les trois couples sont comparés sur la roue de sortie pour 7 N de coupe. Les simulations DT11 à DT13 donnent environ 372 mN·m, 80,6 mN·m et 33 à 41 mN·m. Le classement du DR5 est reproduit avec ses totaux de 7, 6 et 11. Les notes de complexité constituent une appréciation argumentée.
- **Q24, arrondi mineur.** Pour la figure a, COR 5 emploie 4,17 N puis 37,53 mN·m. Avec les 238 N·mm en B divisés par 57 mm, le calcul sans troncature donne 4,18 N et 37,58 mN·m aux arrondis affichés. Pour la figure b, il donne 6,10 N et 54,92 mN·m. La préférence pour la rotation horaire de la roue reste inchangée.
- **Q26 et Q27, mise en forme.** Les deux exposants 3 du rendement sont décalés dans le texte extrait. Le TD7 et le DT13 permettent de restituer trois engrènements et trois pivots. Les trois rapports de dentures donnent une réduction de 111,673 environ. Les calculs de puissance utilisent les valeurs absolues des vitesses. Les sens sont traités en Q25.
- **Q28, divergence de consigne.** Le TD8 impose 37 mN·m à la sortie, ce qui donne **0,53 mN·m** à l’entrée. COR 6 réemploie le couple statique de la figure a et trouve **0,54 mN·m**. Les deux résultats sont explicités.
- **Q29, arrondi.** Les nombres de dents conduisent à un seuil de 3 350,2 tr/min. Le minimum à l’entier supérieur est de 3 351 tr/min. On retrouve ce nombre en employant directement la réduction arrondie à 111,7.
- **Q30, distinction importante.** Le renvoi à la Q32 sur COR 6 est erroné. Le TD8 renvoie à la Q28 et impose 0,50 mN·m. Le tableau du DR6 est donc rempli à ce couple avec environ 4 200 tr/min, 70 mA et 220 mW sous 6 V pour le Mabuchi RF-300EA-8Z485. La lecture de COR 6 à 0,54 mN·m (4 150 tr/min et 80 mA) sert de contrôle complémentaire.
- **Q30, limites du comparatif.** Les puissances de 330 et 350 mW sont préremplies sur le DR6 pour les deux autres moteurs. Au couple strict de 0,50 mN·m, leurs vitesses donneraient environ 303 et 309 mW. Les valeurs du tableau sont conservées. Les deux estimations dépassent aussi le minimum de 175 mW. Seul le courant départage les trois moteurs. Le dossier ne donne pas les dimensions des trois références pour établir un classement indépendant par encombrement.

### Q32 à Q34 — Précision du calcul d’autonomie

Le DT17 distingue le relevé sur 72 mm et le modèle sur 50 mm. Pour l’autonomie, le modèle avec les deux coupes et 10 s de repos donne 3 040 mA·s en 16,7 s. Les six piles en série conservent une capacité de 3 000 mA·h.

COR 7 indique 3 500 étiquettes, un ordre de grandeur. En utilisant la charge arrondie à 0,84 mA·h, on trouverait environ 3 571 étiquettes. En conservant la charge en mA·s jusqu’à la division finale, on obtient 3 552,63 cycles, soit **3 552 étiquettes complètes**. La conformité au seuil de 3 000 reste acquise dans le modèle nominal.

## Figures et limites de restitution

- **DR2 à DR4, Q2, Q3, Q11, Q13, Q17 et Q18.** L’extraction seule perd les fils, les croix et les blocs de décision. Les pages COR 8 à COR 10 et les DT10 et DT16 permettent de rétablir le tirage de PA0, le point de fonctionnement, le brochage et la séquence du port B. Le pseudo-code suit les deux retours de boucle du DR4. Le tracé de la Q11 représente la lecture à 835 pas/s seulement.
- **DR6, Q24.** Les flèches sont visibles sur COR 12. Le croquis de repérage distingue les positions de C par rapport à D. La rainure a été ramenée à l’horizontale dans les croquis. Sur le DR6, la flèche est perpendiculaire à la rainure inclinée.
- **DR7, Q31.** COR 13 montre un levier coudé et une piste sur la roue. Le DT15 fournit le microrupteur et le TD9 demande aussi sa mise et son maintien en position. La bosse unique, les pions, les vis et le rappel décrivent une solution proposée. Les deux vues sont schématiques. Le DT15 montre deux hauteurs de lamelle distantes de 1,9 mm. Cet écart ne fixe à lui seul ni la levée de came ni la surcourse admissible. Les longueurs des bras et les jeux de montage restent à définir en conception détaillée.

Les schémas, algorigrammes et tableaux sont intégrés aux deux fichiers Markdown. Les indications du guide précèdent chaque solution. Les calculs distinguent les deux moteurs, les deux longueurs d’étiquette et les couples de comparaison.
