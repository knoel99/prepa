# X-ENS PSI — Maths PSI 1999 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Sol ultra · vitesse standard

## Sources et couverture

Le texte du sujet a été lu en entier. L'extraction omet de nombreuses formules affichées et certains indices. Les huit pages du PDF local ont permis de vérifier la numérotation, les hypothèses et les estimations demandées. Aucune réponse ne dépend d'une lecture de figure. [Extraction texte](../../../../sources/annales/x-ens_psi_maths-psi_1999/sujet.txt) · [PDF local](../../../../sources/annales/x-ens_psi_maths-psi_1999/sujet.pdf)

Les deux versions couvrent les 30 questions et sous-questions de l'énoncé, réparties en 8, 14 et 8 dans les trois parties. Les entrées 1, 3, 7, 9, 11 et 14 qui portent des sous-questions sont traitées sous leurs repères lettrés. Le PDF passe directement de Q5 à Q7 entre les pages 3 et 4. Le saut de numérotation a été conservé.

## Coquilles et conventions de l'énoncé

| Repère | Constat sur le PDF | Traitement dans les corrigés |
|---|---|---|
| Introduction et parties II–III | L'introduction affiche $e^{-k\phi}$, les questions de Laplace emploient $e^{k\phi}$ avec un maximum de $\phi$. | Le signe des formules numérotées est suivi dans les parties II et III. |
| Q1.b | La couronne entière et un intervalle angulaire semi-ouvert sont présentés comme reliés par un difféomorphisme. | Le rayon de coupure et les bords, d'aire nulle, sont retirés pour le changement de variable. |
| Q9.a | Les bornes $x_1$ et $x_2$ ne sont pas définies. | Le segment est celui des hypothèses, $[a_1,a_2]$. |
| Q10 | La majoration auxiliaire imprimée est unilatérale. | La preuve donne une borne en valeur absolue en intégrant $\lvert y\rvert e^{-ky^2/2}$. |
| Q11.b | La liste des coefficients commence à l'indice $1$, mais la formule contient aussi $a_0$. | Le coefficient constant $a_0$ est pris comme donné. |
| Q15 | Le symbole $\pi$ désigne l'inverse de $\psi$. | La notation $\pi_\psi$ distingue cet inverse de la constante des intégrales gaussiennes. |
| Q17 | La borne imprimée porte sur $R_j(n)$ sans valeur absolue. | La démonstration établit la borne plus forte sur $\lvert R_j(n)\rvert$. |

## Points de contrôle mathématiques

- **Q3–Q5.** La domination utilisée pour la dérivation de $F_\varepsilon$ est intégrable. Pour le paramètre complexe, la convergence absolue vaut sur tout $\mathbb C$ et le calcul repose sur une translation réelle.
- **Q8–Q13.** La borne des queues en Q8 et l'estimation du reste en Q13 valent pour tout $k>0$. En Q9 le maximum strict fournit un écart uniforme hors du voisinage. En Q10, le jacobien au centre fournit le facteur lié à la courbure. Le terme principal donne un équivalent lorsque $a(x_0)\ne0$.
- **Q16–Q18.** Le degré impair de Taylor en Q16 donne l'ordre demandé du reste après intégration. Le coefficient $b_1=1/12$ est retrouvé dans le guidé à partir des moments des degrés quatre et six en Q18. La preuve directe majore uniformément le reste par une puissance de $n^{-1/2}$ fois un polynôme multiplié par une gaussienne intégrable.
- **Q19.** La régularité $C^{2n+3}$ de la phase laisse une amplitude transformée de classe $C^{2n}$. Le reste intégral est d'ordre $k^{-n-1/2}$ avant extraction du facteur gaussien, ce qui donne l'ordre $k^{-n}$ dans les crochets de l'énoncé.
