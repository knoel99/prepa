# BTS CIM — Gant bionique, E4, session 2025 · Revue des corrigés

## Périmètre et provenance des questions

Le fichier demandé, `data/sources/annales/bts_cim_e4-bts-cim-gant-bionique-2025-3_2025/sujet.txt`, a été lu en entier, de la page de garde au tableau du DRV8800. Il contient le **dossier technique DT1 à DT16**. Malgré les en-têtes « Documents Réponses » de cette extraction, il ne contient aucune des questions numérotées.

La page de garde du sujet complet réunit les trois dossiers de la même épreuve. Deux autres fichiers locaux ont permis de retrouver les consignes et de vérifier la correspondance des pièces.

- `data/sources/annales/bts_cim_e4-bts-cim-gant-bionique-2025-2_2025/sujet.txt` contient les cinq problématiques, les huit pages de travail demandé et les cinq documents réponses. La numérotation continue va de **Q1 à Q36**.
- `data/sources/annales/bts_cim_e4-bts-cim-gant-bionique-2025_2025/sujet.txt` contient le sujet complet. La comparaison mot à mot, espaces normalisés, confirme l’identité des textes des seize fiches techniques hors en-têtes et pieds de page. Le travail demandé et les documents réponses concordent avec les pages 19 à 33 de ce sujet complet, pages de garde comprises.

Les figures absentes des extractions ont été lues dans les `sujet.pdf` locaux du dossier technique et du dossier de questions. Les deux corrigés sont des rédactions originales. La revue confronte leurs résultats aux pièces de l’épreuve. Aucune correction officielle ni appréciation de jury n’est invoquée.

## Points de vigilance et traitement retenu

| Questions | Nature et importance | Vérification et décision |
|---|---|---|
| Q1 à Q3 | Hypothèse de calcul | L’effort de 75 N concerne une main. Le partage uniforme donne 15 N par tendon. Le module du HMPE est de 116 GPa. Le calcul de l’allongement porte sur les 1 400 mm de tendon soumis à la traction. |
| Q4 et Q5 | Lecture graphique, précision limitée | Sur DR1 à 1/1, le développé du tracé vert donne environ 140 mm et 56 mm. Le trajet plié inclut les quatre tronçons du retour. Avec ces lectures arrondies, la course majorée vaut environ 127,4 mm. Les 150 mm sont une donnée nouvelle du TD2. |
| Q6 | Donnée manquante, majeure pour la conclusion | La colonne du DT8 donne la résistance à la traction, 3,6 GPa. La contrainte calculée est de 76,4 MPa au nominal et de 80,2 MPa en haut de tolérance. Le contrôle de rupture est favorable. La limite élastique manque pour garantir l’absence de déformation permanente. |
| Q7 | Appréciation qualitative | La grille du DR1 comporte bien cinq critères malgré la répétition de l’encombrement dans la consigne. Le DT8 ne chiffre pas la fiabilité. La case de la vis à billes est signalée comme une déduction fondée sur le roulement et l’usure. Une case laissée vide peut correspondre à une propriété non documentée. |
| Q8 à Q11 | Lecture de l’abaque et unités | Le DT9 indique un diamètre de 5 mm et un pas de 2 mm. Au DT10, la courbe centrale pour un facteur de 0,005 donne environ 0,96 à 7,26°. Le calcul avec l’angle de frottement confirme 0,962. Les flèches roses appartiennent à l’exemple imprimé. |
| Q12 à Q15 | Changement de données | Les poulies donnent un rapport sortie sur entrée de 0,525. Avec 3 000 tr/min et 5 mN·m à la vis, il faut 5 714 tr/min et 2,76 mN·m au moteur. La sélection utilise les valeurs plus exigeantes du TD3, 6 200 tr/min à 3 mN·m. |
| Q15 à Q20 | Comparaison et lecture graphique | Avec le modèle affine, le CR 2657 atteint de justesse la vitesse exigée. Le CXR 1741 est plus compact. Sur le DR2, on lit environ 6 800 tr/min à 3 mN·m sur l’axe noir et 2,0 A au blocage sur l’axe rouge. Le calcul à partir de la résistance d’induit donne 2,07 A. La limite de 2,8 A du DRV8800 est une limite de crête. |
| Q21 | Solution ouverte et limite de représentation | Le document DR3 laisse les supports à concevoir. La coupe de principe, les demi-coupes de paliers et les descriptions de fixation explicitent une solution possible en Markdown. Ces schémas ne sont pas à l’échelle 2/1 de la feuille. |
| Q22 à Q24 | Deux régimes de consommation | Le cycle du TD5 fournit 6,50 C en 18 s. Le choix de la RRC2054 repose sur la moyenne ultérieure de 0,40 A pendant 8 h. La comparaison au seuil de 15 V porte sur les tensions nominales du DT13. La tension à pleine charge n’est pas fournie. |
| Q25 et Q26 | Incohérence majeure entre deux données | Avec une impulsion par période sur une voie, le choix minimal est l’IE2-512. La réponse aux 155 tours moteur imposés est 79 360 impulsions. Or les 75 tours de vis et les poulies 21/40 donneraient 142,86 tours moteur et environ 73 143 impulsions. Le corrigé sépare ces deux hypothèses. |
| Q27 à Q30 | Ambiguïté du DT16 | Dans le cas 1, B précède A. Dans le cas 3, A précède B. La dernière ligne du tableau de freinage rapide recouvre un état de la ligne de freinage lent. Pour l’arrêt demandé, la combinaison PHASE à 1, ENABLE à 0, MODE à 1 et nSLEEP à 1 lève cette ambiguïté. L’absence de fronts est évaluée pendant la commande de retour. |
| Q31 | Égalités non définies dans le TD7 | Le DR4 imprime des comparaisons strictes. Le remplissage proposé conserve les codes de PORTB tels qu’imprimés et affecte les égalités au palier inférieur. Il allume donc le rouge pour 736. La variante du dernier test à 735 permet de réserver le rouge aux charges strictement inférieures à 20 %. |
| Q32 à Q35 | Précision de lecture | Le carré rouge du DT15 à 20 N se lit entre 0,7 et 0,8 kΩ, près de 0,75 kΩ. Dans cet intervalle, la résistance de réglage idéale varierait de 2,8 à 3,2 kΩ. Le choix E12 de 2,7 kΩ reste le même. Le calcul est nominal, sans tolérances de fabrication fournies. |
| Q36 | Repérage des branches | Le poussoir « − » de gauche rejoint PA1 et R1. Le poussoir « + » de droite rejoint PA0 et R2. Les deux rappels de 56 kΩ appartiennent au DR5 et sont distincts de la résistance du diviseur de force. |

## Limites du dessin d’ensemble

Le montage proposé en Q21 reprend les roulements et la portée de 5 mm du DR3, l’écrou cylindrique du DT9, les poulies et la courroie du DT11 et les fixations moteur du DT14. Le diamètre de 2 mm de l’arbre moteur est coté. Le diamètre de **3 mm du bout réduit de vis est estimé** par comparaison avec la portée de 5 mm. La référence de la poulie de 40 dents est conditionnée par cette lecture.

Le palier fixe à l’avant, les arrêts axiaux, la platine réglable, la chape et la languette sont des choix de conception. La matière et le diamètre utile des canaux du profilé restent à confirmer avant de figer la visserie autotaraudeuse. Le bout plat F est proposé sous l’hypothèse d’un métal tendre. Aucune dimension de fabrication manquante n’est présentée comme une cote du dossier.

## Contrôles réalisés

- Les deux corrigés suivent les cinq problématiques dans l’ordre et comportent chacun **36 solutions**. Le guide donne au moins une indication avant chaque solution.
- Les calculs de traction, de vitesse, de couple, de charge, de comptage et de tension ont fait l’objet de 25 vérifications numériques. Les cinq branches d’affichage ont été contrôlées pour les codes entiers de 0 à 859 dans les deux versions.
- La structure Markdown et le rendu local des formules avec KaTeX en mode strict ont été vérifiés. Les indices accentués de Q4 sont composés en texte. Les codes de PORTB sont isolés dans un bloc de texte pour préserver leur notation.
