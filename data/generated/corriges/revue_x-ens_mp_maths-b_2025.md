# X-ENS MP — Maths B 2025 · Revue du corrigé

## Périmètre

Les deux versions ont été rédigées directement à partir du sujet complet de la session 2025, lu dans `data/sources/annales/x-ens_mp_maths-b_2025/sujet.txt`. Le PDF local de la même épreuve a permis de vérifier les notations et le libellé de Q13. Les exemples publiés ont servi de modèles de présentation. La signature reprend le libellé fourni pour ce lot.

La revue porte sur les démonstrations des deux versions. Aucune copie antérieure ni aucun rapport de jury n’a été utilisé. Les 21 questions, soit 44 repères en distinguant les sous-questions, sont traitées dans l’ordre. Aucune figure n’est nécessaire.

## Q13 — Erreur majeure dans l’énoncé

La demande de stricte positivité de toutes les coordonnées est impossible. Le PDF confirme cette formulation. Notons $P_j$ le produit des facteurs $X-r_\ell$ d’indices strictement supérieurs à $j$.

- Pour $j=0$, le produit est le polynôme unitaire de degré $n$ orthogonal aux degrés inférieurs. Il s’agit de $a_n$, dont seule la dernière coordonnée vaut un. Toutes les autres sont nulles.
- Pour $1\le j\le n-1$, le degré impose des coordonnées nulles aux indices supérieurs à $n-j$. Les coordonnées d’indices $0$ à $n-j$ sont toutes strictement positives par les changements de base des Q11 et Q12.

**Vérification indépendante en degré deux.** Prenons le poids constant $1$ sur $[-1,1]$. La base unitaire orthogonale est $(1,X,X^2-1/3)$. En effet, $X$ est orthogonal aux deux termes pairs par symétrie. L’intégrale de $X^2$ vaut $2/3$, donc celle de $X^2-1/3$ est nulle. Avec $D=X^2-1/3$, les deux vecteurs de coordonnées sont

$$[P_0]_{\mathcal B}=\begin{pmatrix}0\\0\\1\end{pmatrix}.$$

$$[P_1]_{\mathcal B}=\begin{pmatrix}1/\sqrt{3}\\1\\0\end{pmatrix}.$$

Ce calcul illustre les deux obstacles à la stricte positivité. La conclusion commune, à savoir la positivité au sens large de toutes les coordonnées, suffit en Q21. Les deux corrigés énoncent et démontrent cette correction.

## Portée des hypothèses

- **Q3 à Q6 — Normalisation du quotient, essentielle pour Q20.** Le dénominateur de $Q$ est l’associé unitaire de $P$. Les multiplicités des racines communes en 4b s’ajoutent grâce au facteur $P_1P_2$ dans le reste.
- **Q4a — Extension mineure du domaine.** La question autorise les deux bornes. La preuve par Taylor et le reste intégral utilisent alors les dérivées unilatérales.
- **Q5 — Cas limite de notation.** Lorsque $P$ est constant non nul, les nœuds extrêmes servant à écrire l’intervalle n’existent pas. L’annulation en $t$ est directe et, pour $P=1$, on peut choisir $\xi=t$.
- **Q7d à Q13 — Précision importante sur la forme bilinéaire.** Le produit scalaire de 7d est garanti jusqu’au degré $n-j-1$. Pour $j\ge 1$, la forme s’annule sur le couple $(q_{j,n-j},q_{j,n-j})$ bien que ce polynôme soit non nul. En effet, son produit par $f_j$ est proportionnel à $D$. Au degré limite, on utilise l’identité intégrale d’orthogonalité. L’unicité se démontre sur les différences de degré inférieur.
- **Q17d — Portée de la récurrence.** L’intégration par parties change simultanément le poids et le paramètre du polynôme. L’hypothèse de récurrence est établie pour tout $\lambda>1/2$.
- **Q20 — Cas non unitaire.** Le test sur un point et les racines intérieures assurent que le coefficient dominant du premier facteur est strictement positif. Le passage à son associé unitaire préserve donc le type positif.
- **Q21 — Compatibilité des parties II et III.** Le poids est nul aux bornes. Sa stricte positivité sur l’intervalle ouvert garantit que tout carré de polynôme non nul a une intégrale pondérée strictement positive.

## Vérifications finales

Le symbole du produit coefficient par coefficient, effacé dans l’extraction textuelle, est $\odot$. Le paramètre de la dernière page est $\lambda=N/2-1$, ce qui donne au poids l’exposant $(N-3)/2$. Le type positif de ces polynômes et la localisation de leurs racines simples sont utilisés aux endroits où le sujet les admet.

Les deux textes ont les mêmes 21 titres numérotés et 21 solutions. Le guidé comporte 46 indications, avec au moins une indication avant chaque solution. Sa longueur en caractères représente environ 1,80 fois celle du brut. Le contrôle local a porté sur les délimiteurs mathématiques, le rendu KaTeX, la séparation des relations dans les calculs et l’absence de caractères de contrôle parasites.
