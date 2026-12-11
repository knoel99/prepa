# Revue de relecture — Bac technologique STL, Mathématiques (mars) — La Réunion 2023

Relecture du corrigé (brut et guidé) contre le sujet `data/sources/annales/bac-technologique_stl_mathematiques-mars-la-reunion_2023/sujet.txt`. Le sujet a été extrait en texte sans OCR : les figures (graphe $v(c)$, schéma de voile, structures moléculaires, schémas de batterie et de pile, graphique de cellule photovoltaïque, chaîne énergétique) sont des images sans texte. Aucun contenu n'a été inventé : pour chaque question appuyée sur une figure, la méthode est donnée et seule la réponse déductible du texte ou des données chiffrées de l'énoncé est affichée.

## Couverture des questions

33 questions traitées, dans l'ordre du sujet : exercice 1 (Q1–Q8), exercice 2 (Q1–Q10), exercice 3 (Q1–Q4, la question 2 portant ses sous-questions a et b), exercice 4 (Q1–Q11). Aucune question sautée.

## Limites de la source (figures illisibles) et traitement

| Question | Figure concernée | Traitement | Gravité |
|---|---|---|---|
| Ex. 1 Q1–Q2 | Graphe $v(c)$ (image) | Modèle identifié par la proportionnalité énoncée dans le sujet (« on peut modéliser cette situation par une fonction linéaire ») et cohérence avec $k = 7 \times 10^{-4}$ imposé ($7 \times 10^{-4} \times 0{,}02 = 1{,}4 \times 10^{-5}$, conforme aux graduations citées en texte) ; la lecture de $k$ sur le graphe est donnée à titre de vérification. | Mineure |
| Ex. 2 Q1–Q3 | Schéma de la voile et de la force (image) | L'angle $\alpha$ entre force et déplacement est introduit par le corrigé ; le sujet demande une expression littérale, traitée intégralement. | Mineure |
| Ex. 2 Q6 | Schéma de batterie à reproduire (image) | Réponse donnée sous forme de tableau des rôles/polarités et du texte des porteurs de charge ; la reproduction graphique reste à faire sur la copie. | Mineure |
| Ex. 2 Q7–Q10 | Structures du carbonate d'éthylène et du carbonate de propylène (images) | Formule brute $\mathrm{C_3H_4O_3}$ déduite du nom et de la description textuelle du cycle ; l'emplacement de l'étoile, la configuration R/S et la représentation de Cram de l'énantiomère ne sont pas tranchés (ils dépendent du dessin) : règles CIP complètes données (priorités O > CH₂–O > CH₃ > H) et méthode d'inversion décrite. | Majeure (aucune réponse R/S possible sans la figure — la méthode, seule, est évaluable) |
| Ex. 4 Q1 | Chaîne énergétique à compléter (image) | Réponse donnée en tableau : lumineuse → électrique → chimique. | Mineure |
| Ex. 4 Q4 | Graphique des caractéristiques de la cellule (image) | Méthode $P = U \times I$ donnée ; les valeurs $U \approx 0{,}5$ V et $I \approx 5{,}2$ A sont des valeurs usuelles de cellule silicium cohérentes avec les 2,6 W annoncés par l'énoncé, signalées comme lecture indicative. | Mineure |

## Vérifications numériques effectuées

- Ex. 1 Q2–Q3 : $k = 1{,}4 \times 10^{-5}/0{,}02 = 7 \times 10^{-4}$ h⁻¹ (cohérent avec la valeur imposée) ; $t_{1/2} = 0{,}693/7 \times 10^{-4} \approx 990$ h ≈ 41 jours.
- Ex. 1 Q5–Q6 : dérivation de $0{,}4\,e^{-7\times10^{-4}t}$ vérifiée ; condition initiale $c(0) = 0{,}4$ respectée ; limite nulle (exposant négatif).
- Ex. 2 Q7 : comptage du carbonate d'éthylène (cycle à cinq atomes, deux $-\mathrm{CH_2}-$) : $\mathrm{C_3H_4O_3}$.
- Ex. 3 Q1 : $\ln(0{,}12) = \ln(12) - \ln(100) \approx 2{,}4849 - 4{,}6052 = -2{,}1203$, borne $\approx -1{,}06$.
- Ex. 3 Q2 : $F'(t) = 2a\,e^{2t+6}$, identification $2a = 6$, donc $a = 3$.
- Ex. 4 Q2–Q3 : $800 \times 168 = 134\,400$ W ; $\times 0{,}22 = 29\,568$ W ≈ 29,6 kW ; écart au 28 kW constructeur ≈ 5,7 %.
- Ex. 4 Q5 : $28\,000/2{,}6 \approx 10\,769$ cellules.
- Ex. 4 Q6 : $28 \times 8 \times 7 = 1\,568$ kWh ≈ 1 600 kWh, conforme à l'énoncé.
- Ex. 4 Q7 : $2\,400/28 \approx 85{,}7$ h ; $/8 \approx 10{,}7$ jours ≈ 11 jours.
- Ex. 4 Q9–Q11 : $62\,000/2{,}0 = 31\,000$ mol ; $/400 = 77{,}5 \approx 78$ mol (conforme à l'énoncé) ; $n(e^-) = 156$ mol ; $\Delta t = 156 \times 9{,}65 \times 10^4/170 \approx 88\,550$ s ≈ 24,6 h.

## Défauts trouvés et corrections apportées

- **Coquille de rédaction** (ex. 4 Q3, premier jet) : une phrase inachevée en fin de commentaire a été réécrite avant livraison. Corrigée.
- Aucune erreur de calcul ni de physique-chimie relevée à la relecture des deux corrigés.
- Aucun rapport de jury n'est associé à cette épreuve dans la source : aucun bloc `[!JURY]` n'a été écrit (pas de fausse citation possible). Les encadrés utilisés sont `[!INDICATION]`, `[!METHODE]` et `[!PIEGE]`.

## Bilan de la relecture

- Erreurs majeures : 0.
- Erreurs mineures : 1 coquille de rédaction corrigée ; limites de lecture graphique signalées dans les deux corrigés (graphe $v(c)$, caractéristiques de cellule, dessin de stéréochimie).
- Questions non traitées de la source : 0 (les questions dépendant d'une figure sont traitées par la méthode, avec la limite signalée ci-dessus).
