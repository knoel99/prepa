# Revue — BEL BL — Mathématiques (oral, tronc commun) — 15 juin, planche 2 2024

Rédaction originale à partir du texte extrait du sujet (`sujet.txt`). Aucune copie antérieure ni aucun rapport de jury ne sont fournis. Les deux corrigés couvrent l'intégralité de la planche : exercice 1 (Q1 à Q5) et exercice 2 (Q1a à Q1c, Q2a à Q2b), soit **10 questions traitées**, dans la numérotation du sujet.

## Limites de la source

- Le sujet ne comporte **aucune figure** ; les « ??? » du texte sont des séparateurs de page. Tout l'énoncé est lisible en texte brut.
- **Exercice 2, Q1c** : l'extraction affiche l'intervalle « [1, 2 ] ». La lecture retenue est $[1, n/2]$ : c'est le seul intervalle pour lequel l'inégalité $f(t-1)>f(t)$ soit vraie pour tout $n\ge 2$ et permette de conclure que le maximum est sur $]0,1[$. En effet, avec l'intervalle littéral $[1,2]$ et $n=2$, on aurait $\frac{f(t-1)}{f(t)}=\frac{3-t}{t}<1$ pour $t\in\,]3/2,2[$, ce qui contredit l'inégalité annoncée. La méthode (rapport $\frac{n+1-t}{t}$) et la réponse sont déductibles du texte ; l'interprétation est signalée ici et dans une indication du corrigé guidé. Aucune autre valeur n'est inventée : l'exercice 2 est qualitatif (existence et unicité de $t_n$), l'exercice 1 ne comporte que des probabilités exactes.

## Vérifications effectuées

- **Exercice 1.** Q1 : somme de 100 Bernoulli indépendantes de paramètre $1/100$ → loi $\mathcal{B}(100,1/100)$, formule $\binom{100}{k}(1/100)^k(99/100)^{100-k}$. Q2 : $B_k$ deux à deux disjoints → $S\in\{0,1\}$ et $\mathbb{P}(S=1)=\sum_k\mathbb{P}(B_k)=1$, donc $S=1$ p.s. Q3 : linéarité de l'espérance → $\mathbb{E}[S]=1$. Q4 : $\mathrm{Cov}(X_i,X_j)=\mathbb{P}(B_i\cap B_j)-10^{-4}$, minoration $-10^{-4}$ (si $B_i\cap B_j=\emptyset$), majoration $99\times10^{-4}$ (si $i=j$, c'est la variance $p(1-p)$ ; si $i\neq j$, via $B_i\cap B_j\subseteq B_i$). Q5 : $S^2=S+2\sum_{i<j}X_iX_j$ donne $\mathbb{E}[S^2]\le 1+2\binom{100}{2}\times\frac{1}{100}=100$ ; égalité réalisée quand tous les $B_k$ sont confondus ($S=100\,\mathbf{1}_B$, $\mathbb{E}[S^2]=10^4\times\frac{1}{100}=100$). Cohérence croisée : sous l'indépendance de Q1, $\mathbb{E}[S^2]=\mathrm{Var}(S)+\mathbb{E}[S]^2=\frac{99}{100}+1=1{,}99<100$, ce qui confirme que le cas d'égalité de Q5 est bien le cas non indépendant.
- **Exercice 2.** Q1a : $f=|\text{polynôme}|$, continue sur le compact $[0,n]$ → maximum atteint. Q1b : $f(n-t)=f(t)$ (changement d'indice $j=n-k$) → maximum atteint sur $[0,n/2]$. Q1c : $\frac{f(t-1)}{f(t)}=\frac{|t-(n+1)|}{|t|}=\frac{n+1-t}{t}$ pour $t\in[1,n]$ non entier ; pour $t\in[1,n/2]$ non entier, $\frac{n+1-t}{t}>1$ ; descente de tout point de $[1,n/2]$ vers $]0,1[$ → maximum sur $]0,1[$. Q2a : sur $]0,1[$, $P(t)=\prod(t-k)$ garde le signe $(-1)^n$, donc $f=(-1)^nP$ y est dérivable et non nulle, et $\frac{f'}{f}=\sum_{k=0}^n\frac{1}{t-k}=g$. Q2b : $g'=-\sum\frac{1}{(t-k)^2}<0$ (strictement décroissante), $\lim_{0^+}g=+\infty$, $\lim_{1^-}g=-\infty$, d'où un unique $t_n\in]0,1[$ avec $g(t_n)=0$ (TVI + stricte monotonie) ; comme $f>0$, $f$ croît sur $]0,t_n[$ puis décroît : maximum unique en $t_n$ sur $]0,1[$ ; $g(t_n)=0$ équivaut à $\frac{1}{t_n}=\sum_{k=1}^n\frac{1}{k-t_n}$. Par symétrie, le maximum global sur $[0,n]$ est aussi atteint en $n-t_n$. Tous les signes et télescopages ont été revérifiés.

## Compteurs

- erreurs_majeures : 0
- erreurs_mineures : 1 (interprétation de l'intervalle « [1, 2] » en $[1, n/2]$ en exercice 2, Q1c, signalée ci-dessus)
- questions_non_traitees_source : 0
