# Revue — Bac technologique STI2D, Ferme éolienne 2025

**Rédaction** · GPT-6.2 Sol max · vitesse standard

## Sources et périmètre

Le corrigé est une rédaction originale de l’épreuve 25-2D2IDSINME1 du 18 juin 2025. La revue porte sur les 44 questions, soit 26 en partie commune et 18 en enseignement spécifique SIN. Le fichier `sujet.txt` a été lu intégralement. Les figures et données perdues à l’extraction ont été relues dans le `sujet.pdf` du même dossier. Les pages ci-dessous correspondent à la pagination imprimée du sujet.

## Limites de l’extraction texte et vérifications sur le PDF

| Questions | Limite de `sujet.txt` | Vérification et réponse retenue |
| --- | --- | --- |
| Q1.1 | La carte, les symboles des habitations et la longueur visuelle de l’échelle manquent. | Sur le DR1 (p. 12), le rayon correspond à 2,5 fois la barre de 200 m. Le contrôle des distances sur les deux cartes confirme le respect du recul de 500 m. |
| Q3.2 | Les échantillons de traits de la légende sont absents. | Le DR4 (p. 13) indique un trait plein pour les recettes et un trait à tirets pour les dépenses. Les coordonnées permettent de tracer les deux droites. |
| Q4.1 à Q4.5 | Le diagramme des blocs internes est absent et le graphique du DR6 est réduit à ses axes. | Le DR5 (p. 14) permet de repérer les trois étiquettes de formes d’énergie, les points A et B, les liaisons et les cases de rendement. Le DR6 (p. 15) donne une puissance d’environ 1 000 kW à 5,5 m/s. C’est une lecture graphique approximative. |
| Q5.1 à Q5.3 | Les actions mécaniques et la carte de contraintes sont incomplètes, et la fraction du coefficient de sécurité manque. | Le DR7 (p. 15) permet de localiser la zone 1 au pied du mât. La formule de la p. 7 donne le rapport de la limite élastique à la contrainte maximale. |
| Q6.1, Q6.2 et Q6.4 | Le dessin du DR8 et les adresses IPv4 sont absents. | Le DR8 (p. 16) indique le sous-réseau `210.119.73.0/24`, le routeur LAN en `.1` et le serveur en `.5`. Le choix des cinq adresses est libre parmi les adresses hôtes restantes. |
| QA.1 à QA.3 | Le DRS1 et le tableau des codeurs ne sont pas transcrits. | Le DRS1 (p. 27) identifie les blocs et les quatre points. Le DTS1 (p. 24) donne la référence RM8003 et permet de vérifier sa plage multitours et son interface SSI. |
| QB.1 à QB.3 | L’oscillogramme, les cases du logigramme et le code à compléter sont absents. | La capture (p. 19) donne le mot Gray `101010001010`. Les DTS2 et DTS3 (p. 25) et les DRS2 et DRS3 (p. 27–28) fixent le sens de parcours et les emplacements à compléter. En QB.4, la valeur d’affichage fournit un contrôle indépendant des bits obtenus. |
| QC.1, QC.2, QC.4 et QC.5 | Le câblage, les légendes de la vue de dessus, les textes à placer et les courbes de la girouette manquent. | Les p. 21, 26, 29 et 30 établissent les bornes et couleurs du câblage, le sens positif, les branches de décision et la correspondance entre tension et direction. |
| QD.1 à QD.3 | Les tailles des champs, le réseau de supervision et les temps de la capture sont absents. | Les p. 22–23 donnent les cinq champs totalisant 16 octets par paramètre et la capture de 0 à 0,003601 s. Le renvoi « DTS5 » de QD.2 et QD.3 correspond à la capture insérée à la p. 23. |

## Points de relecture

- **QB.3 — omission bloquante si l’extrait est exécuté tel quel.** Le DRS3 initialise `tab_g` à zéro et ne montre aucun chargement du paramètre `nbre_a_conv`. Il utilise aussi `nbre_bin` sans initialisation visible. Le brut remplit les trois zones demandées et précise ces prérequis. Le guidé donne en plus le chargement bit à bit et l’initialisation du résultat. La conversion de la trame vérifie que le mot binaire obtenu vaut 3 315. Le facteur dix de QB.4 est la convention d’affichage donnée pour le test. Le pas géométrique de QA.5 découle du rapport d’engrenage et de la résolution du codeur.
- **QC.2 — ambiguïté de formulation.** La phrase qui suit les seuils peut prêter à confusion. Les deux losanges du DRS5 établissent sans ambiguïté que les rotations sont commandées en dehors de la bande de −6° à +6°. Le guidé explique aussi comment interpréter l’écart au voisinage de l’origine du cercle.
- **QC.3 à QC.5 — convention de quantification.** Le calcul divise la pleine échelle par 1 024 intervalles. Cela donne 7,5 V puis 270° pour le code 768. Une convention où le dernier code coïncide avec 10 V donnerait environ 270,26° et conduirait aussi à l’absence de rotation dans le cas chiffré. La décision porte sur les angles mesurés.
- **Q2.1 et Q4.6 — hypothèses de production.** Le bilan annuel de Q2.1 utilise le facteur de charge régional. Q4.6 utilise la puissance moyenne du vent et le produit des rendements. Q3.1 reprend l’estimation de 25 000 MWh imposée pour l’étude financière. Les valeurs numériques ont été contrôlées pour chaque modèle.
- **QD.2 et QD.3 — périmètre de la conclusion.** La durée retenue inclut le dernier acquittement, car la question fournit le dialogue complet. La capacité de 277 transferts par seconde suppose des transferts successifs à cette durée. Le temps de 0,3601 s pour les 100 éoliennes vérifie le rafraîchissement sur le LAN de supervision, à partir des données remontées chaque seconde comme l’indique l’énoncé.
