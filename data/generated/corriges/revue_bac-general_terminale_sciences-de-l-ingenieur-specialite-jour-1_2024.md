# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2024 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Sol max · vitesse standard

## Périmètre de la relecture

Les deux corrigés ont été rédigés à partir du sujet 24-SCIPCJ1ME1. La totalité de `sujet.txt` a été lue, y compris les trois documents réponses et les deux exercices de physique. Les versions couvrent les 34 questions dans l’ordre de l’épreuve. Le PDF présent dans le même dossier a servi à vérifier les figures et les passages dégradés dans l’extraction.

## Limites de l’extraction et lectures vérifiées

| Questions | Limite de `sujet.txt` | Vérification dans le PDF local |
| --- | --- | --- |
| Q1.2 à Q1.5 | Dessins, cotes horizontales et sens graphiques du DR1 absents. Les forces et l’échelle de tracé figurent dans le texte. | Le DR1, p. 17/24, situe A à −403 mm, G à −74 mm et B à 360 mm sur l’axe horizontal. Les deux corrigés donnent les points de départ et les sens des flèches, ainsi que la longueur à tracer en Q1.4. |
| Q1.8 | Courbe de couple et schéma à renseigner réduits à leurs légendes ou à des pointillés. | Le maximum d’environ $86\,\mathrm{N\,m}$ est lu sur la figure 10, p. 9/24. Les renvois du DR2, p. 18/24, fixent la place des six groupes de paramètres. |
| Q1.9 | Le tracé et les graduations de la figure 12 manquent. | La figure 12, p. 11/24, donne environ 2,75 A et 27 s. |
| Q1.10 à Q1.13 | Les tracés, graduations et moyennes de la figure 13 manquent. | La figure 13, p. 11/24, donne un maximum batterie de l’ordre de 5,7 à 5,8 A et un début de levée vers 2,5 s. Les durées totales sont d’environ 30 s et 25 s. Les moyennes annotées sont de 4,5 A et 0,6 A. |
| Exercice B, Q2 et Q5 | Le dessin de profil manque et la formule affichée à Q5 perd le coefficient $\mu$ à l’extraction. | La figure 4 et la formule sont lisibles p. 23/24. Le schéma textuel situe les forces sur la pierre et la relation de Q5 est redémontrée par le bilan d’énergie. |
| Exercice B, Q6 et Q7 | La distance au centre de la cible et les points des figures 5 et 6 manquent. | La figure 1, p. 22/24, donne 28,35 m. Les courbes p. 24/24 donnent un arrêt vers 24,5 m sans balayage et vers 28,1 m avec balayage. Les portions balayées, estimées par les paliers, se situent vers 17–19 m et 24–26 m. |

Le maximum du courant réel et la date de contact avec le sol se lisent à la résolution des courbes. Les écarts relatifs de Q1.11 sont des estimations calculées avec $5{,}7\,\mathrm A$ pour le maximum batterie et $2{,}5\,\mathrm s$ pour le début de la levée. En curling, les paliers et l’arrêt sont aussi estimés graphiquement. Le but de l’exercice est la proximité du centre de la cible, ce que montre le dernier point de la figure 6.

## Points de calcul et divergences du sujet

- **Q1.3 à Q1.7.** Avec les bras de levier de 329 et 763 mm au point A, l’équilibre retrouve les réactions annoncées. Le bras de levier au point O est de 403 mm et le couple de 344 N·m concerne les deux pieds arrière. Le couple de sortie d’une chaîne est de 172 N·m. Le calcul avec les trois rapports et rendements donne environ 0,104 N·m à l’arbre de chaque moteur.
- **Q1.11 à Q1.14.** L’écart relatif en temps porte sur la levée de la personne, soit environ $27{,}5\,\mathrm s$ en réel. Pour le cycle et l’autonomie, la montée consomme du courant pendant environ $30\,\mathrm s$, démarrage inclus. La comparaison de $55\,\mathrm s$ à une minute établit la compatibilité de la durée du cycle avec l’intervalle indiqué à mi-charge. Le résultat de 107 cycles utilise la charge par cycle de $0{,}042\,\mathrm{A\,h}$ demandée par le sujet. Avec les $150\,\mathrm{A\,s}$ conservés jusqu’à la division, le calcul donne 108 cycles. Dans les deux cas, le seuil demandé est de 80 cycles.
- **Q1.15 à Q1.18.** Les trois tensions de test préremplies du DR3 sont tronquées au centième. En divisant ces tensions tronquées par le quantum, on retrouve les codes entiers du document. Le calcul à pleine précision à partir des tensions batterie produit d’autres codes à ces mêmes niveaux.

| Charge | Code prérempli du DR3 | Code à pleine précision |
| --- | ---: | ---: |
| 80 % | 851 | 853 |
| 40 % | 815 | 816 |
| 10 % | 784 | 785 |

Pour la case à 20 %, l’affichage de la tension suit le DR3 avec $3{,}88\,\mathrm V$. Cette tension tronquée donnerait le code 794. Le calcul à partir de $11{,}66/3\,\mathrm V$ donne le code 795, qui correspond au seuil imprimé dans la branche Python. Les deux corrigés explicitent le choix de calcul et complètent uniquement les éléments demandés du programme.

- **Q1.20.** L’équation permet de vérifier le rôle du cordon d’urgence pour la montée. La figure 4 formule le seuil d’alerte comme strictement inférieur à 10 %, et le scénario de la p. 15/24 inclut la valeur 10 %. Le programme fourni clignote pour un code au plus égal à 784. À la tension batterie de $11{,}51\,\mathrm V$ le calcul à pleine précision donne 785, signe que le comportement au seuil dépend de la calibration utilisée.
- **Exercice A, Q2 à Q6.** La démonstration suit le modèle de propagation demandé par l’épreuve, avec la période d’émission prise dans le référentiel du récepteur. Le rapport vitesse sur célérité est de l’ordre de $10^{-3}$. Le décalage positif de fréquence et la longueur d’onde plus courte rendent compte du même rapprochement.
- **Exercice B, Q4 à Q7.** La distance d’arrêt est calculée avec la vitesse intermédiaire de $3{,}108\,\mathrm{m\,s^{-1}}$. Elle vaut environ $24{,}6\,\mathrm m$ avant arrondi et concorde avec la figure 5. La figure 6 ramène l’écart au centre de près de quatre mètres à quelques décimètres.
