# Bac technologique STI2D — Mathématiques (octobre) 2022 · Revue du corrigé

## Périmètre

La transcription du sujet 22-2DPCMANC1 a été lue en entier, jusqu’au document réponse. Le PDF local a servi à vérifier les figures, le programme Python et les symboles mal restitués. La relecture porte sur les deux corrigés rédigés à partir de cet énoncé. [Transcription du sujet](../../../../sources/annales/bac-technologique_sti2d_mathematiques-octobre_2022/sujet.txt) · [PDF du sujet](../../../../sources/annales/bac-technologique_sti2d_mathematiques-octobre_2022/sujet.pdf)

Chaque version couvre les 33 questions proposées, avec la numérotation propre à chaque exercice. L’épreuve demande de traiter quatre questions sur les six du QCM et de choisir une seule des variantes 4-A et 4-B.

## Figures et limites de lecture

| Repère | Données vérifiées sur le PDF local et précision |
|---|---|
| Exercice 1, Q2, p. 2 | Le texte conserve les noms des forces. Les longueurs des flèches, indispensables à la comparaison, se lisent sur le PDF. Le poids l’emporte dans la situation 1 et les deux forces se compensent dans la situation 2. |
| Exercice 2, Q1, Q3 et Q6, p. 13 | Le tracé des fils manque dans la transcription. Sur le schéma 1, la sortie A est du côté de la borne positive et B de la borne négative. Sur le schéma 2, l’emplacement de gauche est sur la branche principale et celui du bas est en dérivation sur l’électrolyseur. Les deux versions décrivent les flèches, cases et appareils à reporter. |
| Exercice 2, Q5, p. 5 | La transcription conserve les axes et le tableau de mesures. La droite en pointillés visible dans le PDF passe près de l’origine et près de $16\,\mathrm{mL}$ pour $140\,\mathrm s$. Sa pente s’estime à quelque $0{,}11\,\mathrm{mL}\cdot\mathrm{s}^{-1}$ avec ces deux lectures. |
| Exercice 3, Q5, p. 7 | Le programme est une image dans le PDF. Il initialise la température à $600\,^\circ\mathrm C$, incrémente le temps d’une minute et remplace la température par la valeur du modèle. Le test de la proposition b donne un arrêt à 34 minutes. |
| Exercice 4-A, Q1, p. 9 | La correspondance entre les bornes et les bandes radio a été vérifiée sur le tracé du document 2. On lit BF, HF et UHF dans l’ordre des fréquences du tableau. |
| Exercice 4-B, Q2 et Q5 à Q7, p. 11–12 | Le graphique est absent de la transcription. Sur la courbe pleine, on lit environ $19$, $4$ et $0{,}8\,^\circ\mathrm C$ aux jours 0, 1 et 2. La courbe en pointillés part d’environ $19\,^\circ\mathrm C$ et atteint environ $11{,}5\,^\circ\mathrm C$ au jour 2. Le graphique s’arrête à deux jours. La réponse au jour 15 dépend d’une extrapolation exponentielle vers la température extérieure de $0\,^\circ\mathrm C$. Le demi-degré donné pour la maison rénovée est un ordre de grandeur de cette extrapolation. |

## Points de vigilance dans l’énoncé

- **Exercice 3, Q5.** La consigne vise une température strictement inférieure à $40\,^\circ\mathrm C$. La proposition b arrête la boucle dès que la température est inférieure ou égale à ce seuil. Le franchissement a lieu vers $33{,}67$ minutes, entre deux instants entiers, donc les deux critères donnent ici la même durée entière de 34 minutes.
- **Exercice 4-A, Q1 et Q5.** Les renvois de l’énoncé sont décalés d’une page. Les documents 1 et 2 figurent à la page imprimée 9 et le document 3 à la page imprimée 10.
- **Exercice 4-B, Q6.** Pour deux jours de même durée, le rapport des modules des flux moyens est le rapport des baisses de température. Les lectures graphiques donnent environ $15/3{,}2$, soit $4{,}7$. L’énoncé indique un facteur six. Les deux versions expliquent la diminution de la puissance thermique perdue à partir de la réduction de l’écart entre l’intérieur et l’extérieur.

## Vérifications de fond

- **Exercice 1.** La solution de l’équation différentielle vérifie la condition de vitesse nulle au largage. La conversion exacte de $200\,\mathrm{km}\cdot\mathrm{h}^{-1}$ donne $500/9\,\mathrm{m}\cdot\mathrm{s}^{-1}$. L’instant de franchissement est voisin de $14{,}8\,\mathrm s$.
- **Exercice 2.** Le bilan d’électrolyse conserve les atomes et les charges. La puissance reçue avant arrondi vaut $2{,}109\,\mathrm W$, d’où un rendement d’environ $68{,}3\,\%$, dans la plage industrielle donnée.
- **Exercice 3.** Les réponses dans l’ordre sont **c, a, b, a, b, b**. La résolution de l’inéquation donne une demi-droite dont la borne est le seuil $10\ln(29)$, inclus.
- **Exercice 4-A.** Le calcul de la longueur demi-onde utilise la longueur d’onde avant arrondi et un périmètre de $0{,}22\,\mathrm m$. Le quotient vaut environ $5\,050{,}5$. Le passage à $5\,051$ correspond au minimum de tours complets pour atteindre au moins la longueur calculée.
- **Exercice 4-B.** L’énergie reçue par la maison non rénovée est négative et de l’ordre de $-1{,}1\times 10^3\,\mathrm{MJ}$ sur deux jours. Le flux moyen du premier jour, calculé avec une baisse d’environ $15\,\mathrm K$ en $86\,400\,\mathrm s$, est voisin de $-10{,}4\,\mathrm{kW}$.
