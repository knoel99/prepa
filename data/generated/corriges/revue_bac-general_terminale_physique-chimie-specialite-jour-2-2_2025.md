# Bac général Terminale — Physique-chimie (spécialité) — jour 2 (2) 2025 · Revue

La relecture porte sur les quatorze pages du sujet 25-PYCJ2ME4 et sur les deux corrigés. Elle couvre 37 questions, réparties en 17 questions sur le savon, 9 sur la bille et 11 sur le technétium. Le PDF du sujet présent à côté de `sujet.txt` a servi à vérifier les figures et les symboles que l’extraction texte restitue mal.

## Limites de l’extraction texte

| Passage | Limite du texte | Lecture du PDF et traitement dans le corrigé |
|---|---|---|
| Exercice 1, Q1, p. 2 | La disposition des symboles chimiques ne suffit pas à restituer toutes les liaisons. | La formule semi-développée du PDF fixe la connectivité. Le tracé topologique en caractères monospace conserve les liaisons et permet de repérer le groupe ester. |
| Exercice 1, Q6, p. 3 | Les axes et graduations de la figure 1 sont transcrits sans les points. | Le PDF montre une pente qui s’aplatit et un palier vers $3{,}0\times10^{-3}\ \mathrm{mol}$. La réponse s’appuie sur les pentes, conformément à la définition de Q5. |
| Exercice 1, Q9 à Q11, p. 4–5 | Les témoins A et B sont nommés. Les taches et leurs hauteurs manquent. | La piste C de la figure 2 montre les taches correspondant aux deux témoins. À la figure 3, elle montre seulement celle qui coïncide avec B. |
| Exercice 1, Q13–Q14, p. 6 | L’alignement des atomes, des charges et des doublets du mécanisme est partiellement perdu. | Le PDF confirme la formation de l’intermédiaire tétraédrique, le départ de l’alcoolate et le transfert du proton. Les origines et les cibles des deux flèches courbes de Q13 sont décrites explicitement. |
| Exercice 1, Q16, p. 7 | Le radical de la formule d’incertitude est perdu. | Le PDF confirme que la racine carrée porte sur la somme des carrés des trois incertitudes relatives. |
| Exercice 2, Q2–Q3, p. 9 | La figure 2 et les numéros des séries sont absents. | La courbe 1 représente l’énergie cinétique et la courbe 2 l’énergie potentielle. La courbe 3 varie peu autour de $1{,}4\times10^{-2}\ \mathrm{J}$ sur l’intervalle tracé. |
| Exercice 2, Q4–Q5, p. 10 | Les extraits Python de la figure 4 sont absents. | Les indices `i-1` et `i+1` et les bornes exactes des boucles ont été lus sur le PDF. Les lignes 81 et 84 utilisent respectivement `z[i]` et la somme des deux énergies au même indice. |
| Exercice 2, Q6 à Q8, p. 10–11 | Le radical de Q6 et le graphique de la figure 5 manquent. Le modèle et la valeur de la pente figurent dans le texte. | Le PDF confirme la racine carrée dans l’expression de la vitesse et le tracé de $v^2$ en fonction de $h$. Le calcul de $g$ utilise la pente donnée. |
| Exercice 3, Q2, p. 12 | Les teintes indiquant les noyaux stables dans le diagramme sont perdues. | Les cases du molybdène 96 et du molybdène 98 ont la teinte des noyaux stables. |
| Exercice 3, Q5, p. 13 | Les noms des domaines du spectre sont absents. | Le PDF situe le début du domaine gamma à $3\times10^{19}\ \mathrm{Hz}$, sous la fréquence calculée de $3{,}40\times10^{19}\ \mathrm{Hz}$. |

## Hypothèses et précision des résultats

- **Exercice 1, Q11.** Le rendement isolé d’environ 76 % utilise la masse volumique de l’ester pour convertir les 9,4 mL recueillis. Cette estimation assimile la phase organique à l’ester. La CCM renseigne sur les espèces révélées à sa sensibilité et dans les conditions du protocole.
- **Exercice 1, Q16–Q17.** Le titre est de 17,6 °f avec une incertitude-type de 0,23 °f. La comparaison avec 30 °f est justifiée par le lien entre le titre et la concentration, quel que soit le qualificatif retenu à la frontière de 30 °f.
- **Exercice 2, Q4 et Q9.** En A, l’énergie cinétique nulle découle de la condition de lâcher. Le programme ne l’estime pas par différence centrée. La comparaison à la référence emploie l’incertitude-type sur la moyenne des huit mesures et donne un écart normalisé d’environ 1,5.
- **Exercice 3, Q4 et Q10.** La durée d’utilisation de la source dépend de l’activité nécessaire. Les quelque 30 h 20 min de Q10 correspondent au seuil de 3 % dans le modèle de décroissance radioactive de l’énoncé.

## Contrôles de forme

Les deux corrigés contiennent une solution pour chacune des 37 questions dans la numérotation du sujet. Le guidé contient 46 indications placées avant les solutions. Les blocs mathématiques ont été vérifiés par un rendu local.
