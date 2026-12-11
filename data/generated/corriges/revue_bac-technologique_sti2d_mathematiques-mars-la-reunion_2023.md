# Revue — Bac technologique STI2D — Mathématiques (mars) — La Réunion 2023

## Sources et périmètre

La rédaction originale et la relecture s’appuient sur les quatorze pages de l’énoncé `sujet.txt` (23-2DPCMALR1), lues dans leur intégralité. Les éléments graphiques et le programme Python ont été vérifiés dans le `sujet.pdf` du même dossier. Les deux versions reprennent les 36 questions principales dans l’ordre des quatre exercices et conservent la numérotation des sous-questions de l’exercice 3.

## Limites de l’extraction texte

| Repères | Éléments vérifiés dans le PDF local |
| :-- | :-- |
| Exercice 1, Q1 à Q5 | Les deux graphiques sont absents du texte. Le premier donne environ 4 °C au départ et 9 °C après 8 h. Les deux courbes donnent à l’instant initial la température et le flux nécessaires au calcul de la résistance. La pente et la résistance obtenues sont des estimations graphiques. |
| Exercice 2, Q2 | Le schéma électrique est absent du texte. Le PDF précise que le générateur fournit une tension alternative de 230 V à 50 Hz. Le schéma de solution place les instruments selon les grandeurs mesurées. |
| Exercice 2, Q10 | Le texte donne l’échelle horizontale et le PDF fournit la trace. La photographie permet de dénombrer environ 9 à 10 divisions pour une période, soit environ 19 ms et une fréquence de l’ordre de 50 Hz. La Q11 fixe le fondamental à 50 Hz. |
| Exercice 2, Q12 | Le spectre et l’affichage de l’analyseur sont absents du texte. Les valeurs en volts du graphe et le THD affiché de 24,1 % sont lisibles dans le PDF. Le calcul emploie les amplitudes arrondies du graphe. |
| Exercice 3, Q2 et Q3 | Le demi-cercle trigonométrique et le programme Python sont absents du texte. Le choix de l’angle se déduit des signes des coordonnées. Le PDF confirme les noms des variables, l’initialisation et la ligne à compléter dans la boucle. |
| Exercice 4, Q1 à Q5 | Le schéma de la mine est absent du texte. La dissolution, la profondeur et la vitesse maximale sont données dans le texte et suffisent aux réponses. Le schéma de forces décrit le modèle vertical demandé. |

## Points de contrôle

- **Exercice 1, Q2 et Q8.** Les résultats portent sur des conditions initiales différentes. L’essai froid donne une hausse de 5 °C en 8 h. Le modèle chaud donne une baisse d’environ 11,9 °C sur la même durée.
- **Exercice 2, Q4 et Q6.** La lecture de 335 W est interprétée avec un pas d’affichage de 1 W pour la phase 1. Cette hypothèse fixe la contribution des 10 digits à 10 W. L’écart à la Q6 est rapporté à l’incertitude-type non arrondie de la mesure de puissance active, suivant la consigne.
- **Exercice 3, Q3 et Q4.** La boucle donne 461. La résolution algébrique confirme que le seuil réel se trouve entre 460 et 461. Le zéro positif de la dérivée est exactement 8/3 h, ce qui donne 2 h 40.
- **Exercice 4, Q4 et Q5.** Le travail du poids pendant la montée a un signe négatif. L’estimation de 23 s suppose la vitesse maximale sur la hauteur entière. La puissance positive requise à cette vitesse dans le modèle idéal est d’environ 270 kW.

## Portée des réponses sur le tir de mine

Les Q6, Q7 et Q9 à Q11 de l’exercice 4 sont traitées au niveau des méthodes générales de bilan énergétique, d’ajustement et de stœchiométrie. Le guide illustre la stœchiométrie avec une précipitation de carbonate de calcium. La Q8 répond qualitativement par la formation de gaz et leur échauffement en milieu confiné.
