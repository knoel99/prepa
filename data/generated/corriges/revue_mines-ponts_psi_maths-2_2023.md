# Revue — Mines-Ponts PSI — Maths 2 2023

**Source et couverture.** Le sujet fourni est une extraction de texte (6 pages, 3 parties, 22 questions Q1–Q22) ; il ne comporte aucune figure. Les 22 questions ont été traitées, dans la numérotation du sujet, dans le brut et dans le guidé. Aucun rapport de jury ni aucune copie source distincte de l'énoncé n'ont été fournis.

**Q13 — formule extraite incomplète, forme exacte rétablie.** Telle qu'extraite, la relation imprimée semble manquer la valeur absolue sur la somme intérieure $\sum_{i=n-k+1}^{+\infty}\frac{(-1)^i}{i!}$ et le facteur $e^{-1}$ sur la queue $\sum_{k=n+1}^{+\infty}\frac{1}{k!}$. Or, par Q5, $p_{X_n}(k)-\pi_1(k) = -\frac{1}{k!}S_{n-k+1}$ avec $S_m = \sum_{i\ge m}\frac{(-1)^i}{i!}$, queue d'une série alternée, du signe de $(-1)^m$ : la valeur absolue est indispensable, et pour $k>n$ l'écart vaut $\pi_1(k) = e^{-1}/k!$, d'où le facteur $e^{-1}$. Vérification pour $n=1$ ($X_1 \equiv 1$) : $2d_{VT}(\delta_1,\pi_1) = 2-2e^{-1}$, que redonne exactement la formule avec $\left|S_m\right|$ et $e^{-1}$, et non la formule extraite. Les deux corrigés énoncent l'identité sous sa forme correcte, déductible de Q5 et de la définition de $d_{VT}$. Gravité : mineure (cohérente avec Q14–Q15, qui concluent $O(2^n/(n+1)!)$).

**Q18 — valeurs absolues perdues dans l'extraction.** L'inégalité utile en Q19 comporte $\left|(x*y)(k)-(u*v)(k)\right|$ au membre de gauche et $y(j)\left|x(i)-u(i)\right|$, $u(i)\left|y(j)-v(j)\right|$ au membre de droite ; l'extraction a perdu les barres. La forme correcte est rétablie et prouvée (décomposition $x(i)y(j)-u(i)v(j) = y(j)(x(i)-u(i)) + u(i)(y(j)-v(j))$ puis inégalité triangulaire). Gravité : mineure.

**Q15 — lecture du grand O.** Les délimiteurs de contrôle encadrant $\frac{2^n}{(n+1)!}$ dans l'extraction sont lus comme les parenthèses d'un grand O : la conclusion visée est $d_{VT}(p_{X_n},\pi_1) = O\!\left(\frac{2^n}{(n+1)!}\right)$, cohérente avec la majoration de Q14 ($r_n \le \frac{1}{(n+1)!}\sum_j (n+2)^{-j}$) et la somme des coefficients binomiaux $\sum_{j=0}^n \binom{n+1}{j+1} = 2^{n+1}-1$.

**Vérifications ponctuelles.** Q4 : $d_0/0! = 1$, $d_1/1! = 0$, $d_2/2! = 1/2$, cohérents avec $\sum_{i=0}^n (-1)^i/i!$. Q7 : $E(X_n) = V(X_n) = 1$, cohérent avec la loi limite $\mathcal{P}(1)$ (Q8–Q9). Q12 : $\lambda(1-e^{-\lambda})$ s'annule en $\lambda = 0$ et vaut $\sim \lambda^2$, cohérent avec la minoration demandée. Q13–Q15 : chaîne cohérente ($|S_m| \le 1/m!$, $r_n \sim 1/(n+1)!$, $d_{VT} \to 0$). Aucun résultat ne dépend d'une donnée manquante ; aucune valeur numérique n'a été inventée (le sujet ne contient pas de figure ni d'application numérique).

- erreurs_majeures : 0
- erreurs_mineures : 2
- questions_non_traitees_source : 0
