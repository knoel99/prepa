# Revue du corrigé — Bac général Terminale — Sciences de l’ingénieur (spécialité) — jour 2 2023

## Périmètre

Relecture du brut et du guidé par confrontation avec le sujet 23-SCIPCJ2ME1. Le fichier [sujet.txt](../../../../sources/annales/bac-general_terminale_sciences-de-l-ingenieur-specialite-jour-2_2023/sujet.txt) a été lu en entier, documents réponses compris. Le [PDF du sujet](../../../../sources/annales/bac-general_terminale_sciences-de-l-ingenieur-specialite-jour-2_2023/sujet.pdf), présent dans le même dossier, fournit les éléments graphiques omis par l’extraction. Les références ci-dessous suivent la pagination imprimée. Les deux versions couvrent les 20 questions de sciences de l’ingénieur, les 6 de l’exercice A et les 7 de l’exercice B.

## Éléments absents ou incomplets dans le texte

| Questions | Limite de l’extraction | Vérification et traitement |
| --- | --- | --- |
| SI Q1.1, Q1.3, Q1.7, Q1.10, Q1.13, Q1.17 et Q1.20 | Les cartouches de la figure 3 sont absents. La distance d’arrêt et la limite d’inclinaison sont reprises dans le texte. | Le PDF p. 4 confirme la précision de ±2 mm, l’arrêt sous 0,25 m, la vitesse de 5 km/h à ±0,5 km/h près, l’autonomie de sept heures, l’inclinaison maximale de 10° et le levage en une seconde. |
| SI Q1.5 à Q1.7 | L’extraction perd des symboles et les signes des vecteurs de la figure 5. | Les pages 6 et 7 fixent l’axe longitudinal vers le bas de la pente et la composante tangentielle de freinage vers le haut. La projection sur l’axe de la pente retrouve l’expression demandée. |
| SI Q1.8 à Q1.10 et Q1.14 | La numérotation et les afficheurs de la figure 6 manquent. | Le PDF p. 8 identifie batterie, hacheur, moteur et réducteur. Les afficheurs donnent 1,438 m/s, 42,808 m et 83,252 C pour la simulation d’une chaîne de motorisation. |
| SI Q1.4 et Q1.12 | Le texte conserve le code à trous et les valeurs du tableau, avec la mise en page partiellement perdue. | Le DR1 p. 14 fixe les fonctions de commande et le compteur gauche. Le DR2 p. 15 confirme que les 150 C couvrent les deux moteurs sur l’aller-retour et que le coût électronique est forfaitaire. |
| SI Q1.15 à Q1.17 | Les positions des pivots, la géométrie du parallélogramme et le sens de parcours ne figurent pas dans le texte. | La figure 8 p. 11 et le DR3 p. 16 permettent la construction. Les solutions décrivent le traçage des arcs, le placement de $U'$, $V'$ et $W'$ et la conservation de l’orientation de la pince. |
| SI Q1.18 à Q1.20 | L’extraction conserve les graduations de la figure 9. La courbe est absente. | Le maximum p. 12 se lit légèrement sous 30 N·m vers 30°, soit environ 29,5 N·m. Les couples et la puissance qui en découlent sont arrondis. La figure 10 p. 13 situe $\omega_{\mathrm{mr}}$ à la sortie du motoréducteur. La vitesse calculée sur cet arbre est d’environ 3,95 rad/s. |
| Exercice A Q1 | Le champ U.1 est absent de l’extraction. La valeur d’intensité à démontrer permet de retrouver un niveau voisin de 77 dB. | La carte grise de la figure 1 p. 17 indique 77 dB. Le calcul de l’intensité part de cette valeur. |
| Exercice A Q4 et Q6 | Le tracé acoustique et le dessin des microphones et de la caméra sont absents du texte. | Les figures 2 et 3 p. 18 permettent d’identifier trois dépassements de 85 dB et le rôle des images synchronisées. Les heures sont des estimations graphiques. Chaque pic doit être associé à un véhicule par confrontation avec les images et la localisation sonore. |
| Exercice B Q6 et Q7 | L’équation de la droite est lisible dans le texte, tandis que la position des cinq points est perdue. | La figure 1 p. 21 confirme que les points suivent la droite de modélisation passant par l’origine. L’équation fournit directement la pente utilisée pour la masse. |

## Points de calcul et d’interprétation

- **SI Q1.2 à Q1.4.** La géométrie et le réducteur donnent un pas nominal de 2,019 mm et une cible de 9 905 impulsions à 20 m. Avec cette cible, l’écart idéal est d’environ 0,15 mm. Le DR1 impose le pas arrondi à 2 mm, soit 10 000 impulsions pour la même consigne. Le code conserve ce pas et mémorise le compteur de départ pour travailler avec un comptage cumulatif. La conclusion de précision reste liée au modèle géométrique nominal.
- **SI Q1.7.** Le temps d’arrêt de 0,16 s est une valeur arrondie. En recalculant le temps à vitesse nulle à partir de 1,4 m/s et de l’accélération de −9 m/s², on retrouve une distance arrondie de 0,11 m.
- **SI Q1.13 et Q1.14.** Le résultat d’autonomie correspond aux cycles de 60 s en utilisant la capacité indiquée. La charge simulée excède la référence expérimentale d’environ 11 %, avec un trajet plus long et une vitesse plus élevée. Une appréciation quantitative de la validité du modèle nécessiterait un essai aux mêmes conditions.
- **Exercice A Q4 et Q5.** Le décompte des véhicules de la Q4 est conditionné à l’attribution des pics. La borne de cinq motos de la Q5 repose sur les intensités nominales égales au point de mesure. Le niveau calculé pour cinq motos est à environ 0,01 dB du seuil, ce qui rend le classement très sensible aux conditions de mesure.
- **Exercice B Q7.** L’estimation de 4,05 millions de masses solaires tombe dans l’intervalle annoncé en 2002 et sous celui de 2021. La pente de l’ajustement est fournie sans incertitude, ce qui limite la comparaison aux valeurs et intervalles indiqués dans le sujet.
