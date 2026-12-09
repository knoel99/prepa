# Revue du corrigé — Mines-Ponts PC — Maths 1 2023

Les 24 questions (Q1–Q24, cinq parties) sont traitées dans les deux versions, dans la numérotation du sujet. L'énoncé textuel est la seule source fournie ; aucune copie antérieure ni aucun rapport de jury n'a été utilisé. Aucune question ne dépend d'une figure.

## Limites de la source

- **Inégalité admise après Q5 et énoncé de Q7** : l'extraction texte de l'énoncé a dégradé ces deux formules (symboles de sommes/produits et exposants déplacés). L'inégalité admise a été restituée sous la forme
  $$2\max\{x_1,\dots,x_n\}\Big(\frac{1}{n}\sum_{k=1}^n x_k - \Big(\prod_{k=1}^n x_k\Big)^{1/n}\Big) \ge \frac{1}{n}\sum_{k=1}^n \Big(x_k - \Big(\prod_{j=1}^n x_j\Big)^{1/n}\Big)^2,$$
  seule lecture compatible avec les quatre grands opérateurs présents dans le texte extrait (deux sommes, deux produits d'exposant $1/n$) ; elle se démontre d'ailleurs directement ($\frac{1}{n}\sum x_k^2 \le M m$ avec $M = \max x_i$, $m$ moyenne arithmétique). L'énoncé de Q7 a été restitué sous la forme
  $$\frac{\mathrm{Tr}(M)}{n} - \det(M)^{1/n} \ge \frac{1}{2n\|M\|_2}\,\|M - \det(M)^{1/n} I_n\|_2^2,$$
  seule forme homogène (de degré 1 des deux côtés, ce qu'exige la présence de $M$ non nulle quelconque) qui se déduit de l'inégalité admise via $\lambda_{\max} \le \|M\|_2$ ; c'est bien une conséquence « en déduire » de Q5–Q6. Cette reconstruction est signalée ici comme limite de la source ; aucune autre lecture cohérente n'a été écartée sans raison.
- **Domaine de $\alpha$ (Q20)** : lu comme $\alpha \in \left]-\frac{1}{n}, +\infty\right[ \setminus \{0\}$, seule lecture cohérente avec la condition $1 + n\alpha > 0$ utilisée en Q23.

## Vérifications effectuées

- **Cohérence des résultats entre questions** : Q7 utilise exactement l'inégalité admise et Q5 (signe de $m - g$) ; Q10 s'appuie sur Q8 (positivité des $d_i$) et Q9 + Q4 ; Q11 sur Q10 et la concavité de $\ln$ ; Q12 est le passage au $\ln$ de Q11 ; Q17 généralise le cas $A = I_n$ via Q3 et la cyclicité de la trace ; Q18 redémontre la formule de Jacobi via Q17 (évite une formule hors programme) ; Q19 dérive $\Phi(t)(A+tM) = I_n$ ; Q20 utilise Q16 (positivité de $\det(A+tM)$ sur l'intervalle, indispensable pour la puissance réelle) et Q18 ; Q21 utilise Q17 et Q19 ; Q22 la racine carrée de Q3 ; Q23 la réalité du spectre (Q22) et Cauchy–Schwarz ; Q24 Taylor–Young à l'ordre 2.
- **Signes et conventions** : signe de $\varphi_\alpha'$ (négatif, le $1/\alpha$ simplifie le $\alpha$ de la dérivée de $u^{-\alpha}$) ; inégalité $\ln(1+u) \le u$ valable seulement pour $u \ge 0$, d'où la restriction $t \ge 0$ en Q14 ; $m - g \ge 0$ (Q5) indispensable pour remplacer $\lambda_{\max}$ par $\|M\|_2$ en Q7 ; $1 + n\alpha > 0$ strictement, ce qui rend la minoration de Q23 non triviale.
- **Cas limites** : Q5 avec $\det(M) = 0$ ; Q11 avec $A$ ou $B$ semi-définie singulière (membre de droite nul, membre de gauche positif par Q2) ; Q16 avec $M = 0$ ($\varepsilon_0$ quelconque) ; Q2 : $S_n^{++}$ ne contient pas 0, $S_n^+$ n'est pas stable par opposé.
- **Forme** : en-têtes conformes, sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers, numérotation `### Q1` … `### Q24` suivie de `#### Solution` ; indications `> [!INDICATION]` avant chaque solution du guidé ; aucune figure ; pas de `\begin{align}`, `\newcommand` ni TikZ ; une relation par ligne dans les blocs `$$…$$` ; aucun caractère de contrôle. Le guidé fait 1,43 fois la taille du brut (ratio exigé : au moins 1,2).

## Compteurs

- erreurs_majeures : 0
- erreurs_mineures : 1 (énoncé de Q7 et inégalité admise après Q5 reconstruits à partir de l'extraction dégradée, cf. « Limites de la source »)
- questions_non_traitees_source : 0
