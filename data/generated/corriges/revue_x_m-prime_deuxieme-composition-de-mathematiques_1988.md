# Revue — X M prime — Deuxième composition de mathématiques 1988

## Source et couverture

Les trois pages de `sujet.txt` ont été lues en entier et vérifiées sur le fac-similé local `sujet.pdf`. La reconnaissance optique brouillait plusieurs exposants, les noms des espaces et des symboles de l’équation. Le scan permet de rétablir notamment le poids $t^{\gamma-\delta}$ en I.1.d, les deux poids critiques en I.2.d, l’exposant $1/2+1/n-\alpha$ de la suite en II.1.c et les puissances des fonctions $f$ et $g$ dans la partie III. Le sujet ne comporte aucune figure à interpréter.

Les deux corrigés sont rédigés directement à partir du sujet. Le dossier local contient le texte et le fac-similé du sujet. La revue ne s’appuie sur aucune copie antérieure ni sur un rapport de jury. Les 27 sous-questions sont traitées dans l’ordre. Q1 à Q8 couvrent la partie I, Q9 à Q15 la partie II et Q16 à Q27 la partie III. Chaque solution conserve son repère imprimé.

## Écart confirmé dans l’énoncé

| Repère | Gravité | Constat et traitement |
|---|---|---|
| III.2.b (Q19) | Majeure, au bord droit | Le fac-similé inclut explicitement $\pi$ dans l’intervalle de convergence vers $f$. Tous les modes s’annulent en $\pi$, alors que $f(\pi)=\pi^{-\alpha}>0$. Les corrigés démontrent la convergence vers $f$ sur $]0,\pi[$ et donnent la valeur de la somme en $\pi$. Ils établissent aussi la non-uniformité près de zéro et vérifient séparément la convergence en norme demandée en III.2.c. |

## Vérifications mathématiques

- **I.1 et I.2 (Q1 à Q8).** Les estimations distinguent les seuils $\gamma=0$ et $\alpha=1/2$. Les exemples vérifient à la fois l’intégrabilité supposée et le comportement critique demandé. L’exemple logarithmique de I.2.d fait diverger l’intégrale critique elle-même, puisque l’intégrande pondéré y est positif.
- **II.1 (Q9 à Q11).** La suite du sujet appartient à $\mathcal G$. Sa limite existe pour la norme de $\mathcal E$ et sort de $\mathcal F$ par divergence d’une intégrale dont l’intégrande se comporte comme une constante positive divisée par $t$.
- **II.2 et II.3 (Q12 à Q15).** L’équation fournit l’intégrabilité de la dérivée seconde avec le poids demandé. La limite du produit pondéré suffit à contrôler le bord en zéro. Le signe du wronskien correspond à l’ordre $\psi_\lambda\psi_\mu'-\psi_\mu\psi_\lambda'$ imprimé dans le sujet.
- **III.1 à III.3 (Q16 à Q22).** La classification inclut $\lambda=0$. En III.1.a, les corrigés précisent le degré de liberté du prolongement de $\theta$ quand la réduction est imposée seulement sur le domaine de l’équation. Les calculs de séries utilisent le télescopage trigonométrique et l’orthonormalité. La constante de l’équivalent de $\widehat g_n$ est strictement positive et son exposant est $\beta=\alpha-1$.
- **III.4 (Q23 et Q24).** La convergence absolue des coefficients assure une intégrale de carré pondéré finie. L’appartenance de la somme à $\mathcal E$ exige aussi la régularité $C^1$. Le contre-exemple à fréquences $2^j$ établit une perte possible de dérivabilité en un point intérieur et l’échec possible de la convergence uniforme sur $]0,\pi]$.
- **III.5 (Q25 à Q27).** L’unicité est vérifiée pour toute solution admissible. Le signe de $\beta_n=-\gamma_n/n^2$, les deux dérivations terme à terme après transformation et les deux intégrabilités de $\mathcal F$ sont contrôlés.

## Contrôle de forme

Les deux versions comportent les 27 rubriques `### Q<n>` et leurs solutions. Le guidé ajoute des indications avant chaque solution et des rappels de cours dans les trois parties. Sa longueur dépasse 1,2 fois celle du brut. Les trois fichiers Markdown forment le lot demandé.
