# Revue — Mines-Ponts PC — Maths 2 2022

- **Source et couverture.** Rédaction originale à partir du texte intégral du sujet (6 pages, extraction propre). Les 20 questions (Q1 à Q20) sont traitées dans les deux versions, dans la numérotation et le découpage en parties du sujet. Aucune copie antérieure ni aucun rapport de jury n'a été fourni.
- **Figures et annexes.** Le sujet ne comporte aucune figure : aucune réponse ne dépend d'un document graphique. Aucun passage illisible dans la source textuelle ; les notations perdues à l'extraction (dérivées notées « f 0 », produit scalaire « t » pour la transposée) ont été rétablies sans ambiguïté.
- **Vérifications de calcul.**
  - Q2 : la forme $X^TMY$ est bilinéaire (transposée, non adjointe) ; l'égalité du Cauchy–Schwarz est atteinte par $V = \overline{U}/\lVert U\rVert$, ce qui est bien cohérent avec $\lvert V^TU\rvert \le \lVert V\rVert\lVert U\rVert$.
  - Q4 : $\begin{pmatrix}1&1\\0&1\end{pmatrix}^k = \begin{pmatrix}1&k\\0&1\end{pmatrix}$, d'où $\lVert M^k\rVert_{op} \ge \sqrt{1+k^2}$ ; le contre-exemple est valide pour tout $n \ge 2$ par plongement.
  - Q7–Q8 : convergence absolue de $\sum M^j/z^{j+1}$ via $\sum b(M)/\lvert z\rvert^{j+1} = b(M)/(\lvert z\rvert-1)$ pour $\lvert z\rvert>1$ ; le télescopage $(zI-M)\sum_{j=0}^m M^j/z^{j+1} = I - M^{m+1}/z^{m+1}$ est exact.
  - Q9–Q10 : $\frac{1}{2\pi}\int_{-\pi}^{\pi}e^{i(k-j)t}dt = \delta_{jk}$ pour $j,k \in \mathbb{N}$ ; les $c_j = X^TM^jY/r^{j+1}$ sont sommables en module grâce à $b(M)$.
  - Q11 : $V(\sin(mt)) = 4m$ (intégrale de $\lvert\cos\rvert$ sur $2m$ demi-périodes).
  - Q12–Q13 : la convention de borne semi-ouverte sur les $\psi_j$ rend le décompte $N(y) = \sum_j \psi_j(y)$ exact ; l'inégalité (2) s'en déduit par intégration sur $[-\lVert f\rVert_\infty,\lVert f\rVert_\infty]$.
  - Q14 : $S(X) = e^{-iu}PQ^* + e^{iu}P^*Q - 2y\,QQ^*$ avec $P^*(X) = X^n\overline{P}(1/X)$ ; degré $\le 2n$ ; $S \not\equiv 0$ car $f_u$ non constante et $Q \neq 0$ sur $\mathcal{U}$ ; d'où au plus $2n$ antécédents.
  - Q15 : $\int_{-\pi}^{\pi}\lvert\cos(u-\omega)\rvert du = 4$ par périodicité de $\lvert\cos\rvert$ ; $\int_{-\pi}^{\pi}\lvert a\cos u + b\sin u\rvert du = 4\sqrt{a^2+b^2}$.
  - Q16–Q17 : $\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert du = 4\lvert f'(t)\rvert$, d'où $\int V(f_u)du = 4V(f)$ ; avec $V(f_u) \le 4n\lVert f\rVert_\infty$ (Q13 + Q14 + $\lVert f_u\rVert_\infty \le \lVert f\rVert_\infty$), on obtient $V(f) \le 2\pi n\lVert f\rVert_\infty$.
  - Q18 : $F_r(z) = X^TR_{rz}(M)Y = \tilde P/\tilde Q$ avec $\tilde Q(z) = \chi_M(rz)/r^n$ unitaire de degré $n$ ; pôles dans $\sigma(M)/r \subset \mathcal{D}_{1/r}$ ; (i) vient de $\phi_M(rz) \le b_0(M)$ et de Q2 ; (ii) est exactement Q10.
  - Q19 : les termes de bord de l'intégration par parties s'annulent par $2\pi$-périodicité de $F_r(e^{it})$ (pôles strictement à l'intérieur du disque) ; on obtient $\lvert X^TM^kY\rvert \le \frac{r^{k+1}n\,b_0(M)}{(k+1)(r-1)}$.
  - Q20 : pour $m = k+1$, $\inf_{r>1} r^m/(r-1) = m^m/(m-1)^{m-1}$ (atteint en $r = m/(m-1)$ pour $m\ge2$, inf $=1$ pour $m=1$) ; comme $m(1+1/(m-1))^{m-1} \le em$, on a $\lVert M^k\rVert_{op} \le e\,n\,b_0(M)$ pour tout $k$, d'où (4).
- **Portée des résultats.** Q3–Q4 : $\sigma(M) \subset \mathcal{D}$ nécessaire mais non suffisant pour $\mathcal{B}_n$. Q8 : $\phi_M \le b(M)$ justifie la définition de $b_0(M)$ et $b_0(M) \le b(M)$. Q20 : constante $e\,n$, annoncée asymptotiquement optimale par l'énoncé (non redémontrée, hors demande).
- **Forme.** En-têtes conformes, sections « Présentation du sujet » et « Bilan » présentes dans le brut et le guide, numérotation `### Q1`…`### Q20` suivie de `#### Solution` ; indications `> [!INDICATION]` avant chaque solution du guide ; blocs `$$...$$` en paires avec une relation par ligne ; aucune construction LaTeX hors KaTeX (environnement d'alignement brut, macro utilisateur, schéma vectoriel) ; matrices en `pmatrix` ; aucun caractère de contrôle. Le guide fait environ 1,54 fois la taille du brut (39 812 octets contre 25 793).
- **Incertitudes.** Aucune : le texte fourni permet de déterminer toutes les réponses. Aucune erreur majeure ou mineure relevée à la relecture.

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0
