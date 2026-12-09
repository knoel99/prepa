# Revue — Mines-Ponts PSI — Maths 2 2021

**Source et couverture.** Le sujet fourni est une extraction de texte (6 pages, 3 parties, 23 questions Q1–Q23) ; il ne comporte aucune figure. Les 23 questions ont été traitées, dans la numérotation exacte du sujet, dans le brut et dans le guidé (chaque question avec sa section `#### Solution`, précédée d'au moins une indication dans le guidé). Aucun rapport de jury ni aucune copie source distincte de l'énoncé n'ont été fournis.

**Artefacts d'extraction restitués.** L'extraction contient des caractères de contrôle à la place de délimiteurs usuels ; les formules concernées ont été restituées dans leur lecture standard, unique cohérente avec le reste de l'énoncé :

- condition (L) de Q6 : lecture $|f(x,y)-f(x_0,y_0)|\leq M\big(|x-x_0|+|y-y_0|\big)$ (les caractères de contrôle encadrent les deux membres) ;
- Q5 : identité de Fubini $\int_a^x\int_c^d f(u,t)\,dt\,du=\int_c^d\int_a^x f(u,t)\,du\,dt$ (les délimiteurs d'intégrales doubles étaient partiellement perdus) ;
- Q18 : relation admise $\sum_{k=0}^{+\infty}\frac{1}{(k+1/2)^4}=\frac{\pi^4}{96}$ ;
- Q23 : somme demandée $\sum_{k=0}^{+\infty}\frac{1}{(k+1/2)^2}$.

Gravité : mineure (lecture standard, aucune ambiguïté réelle ; aucun résultat du corrigé ne dépend d'une autre interprétation).

**Vérifications ponctuelles.**

- Q2 et Q15 : le signe des valeurs propres ($\lambda\|X\|^2=X^TAX\geq 0$) est cohérent en matrice (Q2) et en opérateur (Q15, via les sommes de Riemann et la définition de NTP).
- Q11 : $\langle K_x|K_y\rangle_H=\min(x,y)$ vérifié pour $x\leq y$ ; le cas $y\leq x$ est symétrique. $K_x(0)=0$ et $K_x$ C¹ par morceaux : $K_x\in H$.
- Q16 : en dérivant $g(x)=\int_0^x tf(t)dt+x\int_x^1 f(t)dt$, on retrouve bien $g''=-f$, $g(0)=0$, $g'(1)=0$ ; unicité par $h''=0$, $h(0)=h'(1)=0$.
- Q17 : $\cos\omega_k=\cos\frac{(2k+1)\pi}{2}=0$ ; $\lambda_k=\frac{4}{(2k+1)^2\pi^2}$ strictement décroissante ; $\int_0^1 2\sin^2(\omega_k x)dx=1$ car $\sin(2\omega_k)=\sin((2k+1)\pi)=0$ : $e_k$ est bien unitaire. Cohérence avec Q15 : $\lambda_k>0$.
- Q18 : calcul direct $\iint K^2=2\int_0^1\frac{x^3}{3}dx=\frac16$ ; et $\sum\lambda_k^2=\frac{16}{\pi^4}\cdot\frac{1}{16}\cdot\frac{\pi^4}{96}=\frac16$ : les deux membres coïncident.
- Q19–Q20 : identité pivot $\langle K_x|e_k\rangle=u_K(e_k)(x)=\lambda_k e_k(x)$ ; Pythagore puis intégration donnent $\int_0^1\|K_x-p_n(K_x)\|_2^2dx=\sum_{k>n}\lambda_k^2\to 0$ ; Cauchy–Schwarz donne alors la convergence $L^2$ de Q20. Chaîne cohérente.
- Q21 : $\sum\lambda_k<+\infty$ car $\lambda_k=O(k^{-2})$ ; Weierstrass licite (borne $\sqrt2\lambda_k\|f\|_2$) ; égalité ponctuelle entre somme uniforme et $u_K(f)$ par unicité presque partout entre fonctions continues.
- Q22–Q23 : convergence normale de $K_0$ sur $[0,1]^2$ (borne $2\lambda_k$) ; $u_{K_0}=u_K$ par intégration terme à terme, puis Q12 ; trace $\int_0^1 x\,dx=\frac12=\sum\lambda_k$, d'où $\sum\frac{1}{(k+1/2)^2}=\frac{\pi^2}{2}$, cohérent avec $\sum_{k\geq0}\frac{1}{(2k+1)^2}=\frac{\pi^2}{8}$ (série des impairs de $\zeta(2)=\pi^2/6$).

Aucun résultat ne dépend d'une donnée manquante ; aucune valeur numérique n'a été inventée (le sujet ne contient ni figure ni application numérique).

- erreurs_majeures : 0
- erreurs_mineures : 1 (artefacts d'extraction restitués : condition (L), Q5, Q18, Q23)
- questions_non_traitees_source : 0
