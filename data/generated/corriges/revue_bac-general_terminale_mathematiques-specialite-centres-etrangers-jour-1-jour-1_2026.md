# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers jour 1, jour 1 2026 · Revue du corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Sol max · vitesse standard

## Périmètre

Relecture du brut et du guidé pour le sujet 26-MATJ1G11. Les sept pages de `sujet.txt` ont été lues. Le `sujet.pdf` du même dossier a servi à vérifier les notations mathématiques et les figures perdues à l’extraction. Les deux versions couvrent 38 questions et sous-questions, réparties en 10, 5, 9 et 14 selon les exercices.

## Limites de l’extraction

| Question | Lacune dans le texte | Vérification et traitement |
|---|---|---|
| Exercice 1, A.1 | L’arbre de probabilités est absent. | Les trois branches de provenance et les deux issues par fournisseur sont lisibles sur le PDF, page 2. Les poids se déduisent des pourcentages de l’énoncé et figurent dans un arbre en texte. |
| Exercice 1, A.2 et partie C | La barre de l’événement contraire, la formule de la moyenne et les signes d’inégalité sont perdus. | La page 3 confirme que A.2 porte sur $A\cap\overline T$. Elle confirme aussi la définition de $M_n$ et les seuils complémentaires $\ge2$ et $<2$. |
| Exercice 2 | Des opérations, indices, exposants et fractions sont effacés. | Les cinq affirmations ont été confrontées à la page 4 avant leur résolution. |
| Exercice 3 | Le dessin du cube et la valeur annoncée pour la distance sont absents. | La page 5 confirme les milieux et la valeur $\frac43$ demandée en Q4b. Les coordonnées, l’angle et les intersections sont obtenus par calcul dans le repère donné. |
| Exercice 4, partie A et B.4 | Plusieurs formules sont incomplètes, dont la définition de la fonction, l’abscisse d’inflexion dans les bornes de A.6b et A.7, et le quotient de B.4. | Les pages 6 et 7 rétablissent $f(x)=\ln(x)/x^2$, la borne $\mathrm e^{5/6}$ et les signes dans la formule de $I_n$. |
| Exercice 4, B.3 | Le graphique et les bornes de l’intégrale sont absents. | La page 7 montre les rectangles de largeur $1$ sur $[1\,;\,10]$. Le premier atteint le maximum en $\sqrt{\mathrm e}$. Pour les huit suivants, la hauteur se lit à l’extrémité gauche. Le script s’appuie sur ces hauteurs vérifiées. |

## Vérifications de fond

- **Exercice 1** — Les calculs binomiaux donnent environ $0{,}120$ pour six lames non conformes et $0{,}422$ pour plus de huit. En partie C, l’indépendance justifie la somme des variances et le facteur de la moyenne est mis au carré. Le seuil de 37 compétitions est une garantie issue de Bienaymé–Tchebychev.
- **Exercice 2** — Les verdicts vérifiés sont, dans l’ordre, vrai, vrai, faux, vrai et vrai. La somme géométrique de Q5 commence au rang zéro et contient $n+1$ termes.
- **Exercice 3** — Le projeté $L$ vérifie l’équation de $(AIJ)$ et appartient à $(KC)$. Les directions de $(IM)$ et $(KC)$ sont non colinéaires. Leur coplanarité exige une intersection, obtenue exactement quand $m=\frac13$.
- **Exercice 4** — La concavité donne la comparaison avec la tangente jusqu’à $\mathrm e^{5/6}$. Au-delà, les variations de $f$ et de $x\mapsto x-1$ prolongent la comparaison. Pour B.3, la somme des rectangles vaut environ $0{,}7794$, au-dessus de l’aire exacte $I_{10}\approx0{,}6697$. Le signe du terme de bord de l’intégration par parties et la limite $I_n\to1$ ont été vérifiés.
