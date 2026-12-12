# Revue — X M prime — Première composition de mathématiques 1994

## Lecture du sujet

Le fichier `sujet.txt` a été lu intégralement. Les trois pages du `sujet.pdf` local ont permis de vérifier les passages dégradés par l’extraction, notamment les bornes des intégrales de Q2 à Q4, les indices des espaces et la lettre $\mu$. Les trois pages sont lisibles et les questions reposent sur du texte et des formules.

Les équations numérotées et la définition de l’itération, effacées dans l’extraction, ont été vérifiées sur le scan.

$$
(A-\mu I)(f)=h.
$$

$$
A(f)+a=he^f.
$$

$$
(A-\mu I)(\phi_{k+1})=he^{\phi_k}-a-\mu\phi_k.
$$

Le scan confirme $h\in E_0^p$ en Q4, puis $h\in E_1^p$ en Q8b et dans la partie V. Les deux corrigés couvrent les cinq parties, de Q1 à Q14, avec les sous-questions lettrées.

## Points vérifiés

- **Q4–Q6.** Le quotient de Q4 est prolongé en classe $C^1$ aux multiples de $\pi$. Le contrôle de Q5 utilise les deux bornes de l’intervalle fondamental. En Q6, la valeur de l’opérateur à une extrémité est donnée par Q3a.
- **Q8b.** L’approximation de Weierstrass est appliquée sur $[-1,1]$. Le choix d’une erreur géométrique permet de montrer la convergence uniforme des solutions approchées par une série normalement convergente. Leurs images par $A$ convergent aussi uniformément, ce qui justifie l’application de Q5.
- **Q9–Q12.** L’unicité de Cauchy est utilisée à partir d’un point intérieur de $]0,\pi[$. La seconde solution est définie sur tout cet intervalle et sa limite en $0^+$ est étudiée selon le signe de son coefficient.
- **Q13–Q14.** La comparaison utilise le renversement de l’ordre par l’inverse de $A-\mu I$. La contraction repose sur le minimum strictement positif de $h$ et sur les bornes des itérés. Le signe aux extrema établit l’unicité de (2) dans tout $E_2^p$.

## Portée de Q14a

Q14a est résolue en conservant le choix $\mu\ge\mu_0$ de Q13b. Cette lecture est nécessaire, car la convergence peut échouer pour un $\mu>0$ arbitraire. Par exemple, prenons $\mu=1$, $h=2\log 2$ et $a=3\log 2$. Les constantes $m=0$ et $M=\log 2$ vérifient les inégalités du sujet. Chaque itéré est alors constant et sa valeur suit la récurrence

$$
\phi_{k+1}=\phi_k+3\log 2-2(\log 2)e^{\phi_k}.
$$

En partant de $0$, les valeurs alternent entre $0$ et $\log 2$.
