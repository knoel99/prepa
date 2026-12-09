# Revue — Mines-Ponts PSI — Maths 1 2015

**Source et couverture.** Le sujet fourni est une extraction de texte (6 pages, 5 parties I–V, 22 questions Q1–Q22) ; il ne comporte aucune figure. Les 22 questions ont été traitées, dans la numérotation exacte du sujet, dans le brut et dans le guidé (chaque question avec sa section `#### Solution`, précédée de 1 à 2 indications `> [!INDICATION]` dans le guidé). Aucun rapport de jury ni aucune copie source distincte de l'énoncé n'ont été fournis.

**Artefacts d'extraction restitués.** L'extraction contient des symboles OCR dégradés à la place des opérateurs usuels ; les formules concernées ont été restituées dans leur lecture standard, unique cohérente avec le reste de l'énoncé :

- « ⁄ » lu $\lambda$ ; « Ø » lu $\geq$ ; « œ » lu $\in$ ; « ≠ » lu $-$ (signe moins) ; « ÿ/Œ » lu $\sum$ ; « AµN » lu $A\subset\mathbb{N}$ ; « 1A » lu $\mathbb{1}_A$ ; « f » (préfixe) lu $\Delta$ ; « ⁄n / n! » lu $\lambda^n/n!$ ; « p(⁄)n » lu $p_n^{(\lambda)}$ ; « ⁄ f » lu $\Delta f$ ; « h̃ » conservé ; « TSVP » ignoré (bout de page).
- **Borne de la somme définissant $\tilde h$** : dans (2) et dans la définition de $\tilde h(n) = h(n) - \sum h(k)p_k^{(\lambda)}$, la borne supérieure est illisible ; elle a été lue $+\infty$. C'est la seule lecture cohérente : elle donne $\sum_k \tilde h(k)p_k^{(\lambda)} = 0$, indispensable à la formule (4) de Q8 (avec une borne $n$, Q8 serait fausse, contre-exemple $h=\mathbb{1}_{\{1\}}$, $\lambda=1$). C'est aussi le centrage standard de la méthode de Stein ($\tilde h = h - \mathbb{E}h(S)$, $S\sim P_\lambda$).
- **Q13** : l'extraction donne « $f_0(0) = \frac{1-e^{-\lambda}}{\lambda}$ » et une formule pour « $f_m(m)$ » avec les sommes $\sum_{k=m+1}^{+\infty}\lambda^k/k!$ et $\sum_{k=1}^{m}\lambda^k/k!$. Or $f_m(0)$ est le seul paramètre libre de $S_{\mathbb{1}_{\{m\}}}$ (Q7), donc $f_m(m)$ pour $m\ge1$ est déterminée et négative, et ne peut valoir une somme de termes positifs : la seconde identité porte nécessairement sur $\Delta f_m(m)$ (symbole $\Delta$ perdu à l'extraction), avec la seconde somme lue $\sum_{k=0}^{m-1}\lambda^k/k!$. La première identité porte sur $f_0(1)$ (valeur imposée par (2) en $n=0$) ; on peut réaliser $f_0(0)=\frac{1-e^{-\lambda}}{\lambda}$ par le choix licite $f_0(0)=f_0(1)$. Les identités retenues dans le corrigé sont celles déduites de (2), (3), (4) : $f_0(1)=\frac{1-e^{-\lambda}}{\lambda}$ et $\Delta f_m(m)=\frac{e^{-\lambda}}{\lambda}\sum_{k=m+1}^{+\infty}\frac{\lambda^k}{k!}+\frac{e^{-\lambda}}{m}\sum_{k=0}^{m-1}\frac{\lambda^k}{k!}$.

Gravité : mineure (lectures standard, rendues nécessaires par la cohérence interne de l'énoncé ; aucun résultat du corrigé ne dépend d'une autre interprétation). **Aucune figure illisible** : le sujet ne contient que du texte, donc aucune donnée chiffrée ou graphique n'a été inventée.

**Vérifications ponctuelles.**

- Q1 : $c\,e^{\lambda}=1$ donne $c=e^{-\lambda}$. Cohérent.
- Q2 : examen des parties $A\subset\{0,1\}$ ; $\operatorname{dist}=|p-q|$. Cohérent.
- Q3–Q4 : convergence absolue par $|f|\le M$ et $\sum n p_n^{(\lambda)}=\lambda$. Cohérent.
- Q5 : $\lambda p_n^{(\lambda)}=(n+1)p_{n+1}^{(\lambda)}$, changement d'indice $m=n+1$ justifié par Q4 ; identité (1) vérifiée. Cohérent.
- Q6 : $f=\mathbb{1}_{\{k\}}$ donne $\lambda q_{k-1}=kq_k$, d'où $q_k=\frac{\lambda^k}{k!}q_0$ et $q_0=e^{-\lambda}$ par normalisation. Cohérent.
- Q7 : en $n=0$, $\lambda f(1)=\tilde h(0)$ ; $f(0)$ libre, d'où une infinité de solutions ; $g$ de (3) satisfait (2) et $f-g$ est nulle sur $n\ge1$. Cohérent.
- Q8 : $\sum_k\tilde h(k)p_k^{(\lambda)}=0$ (centrage), d'où (4) = (3) moins la somme totale. Cohérent (et c'est ce qui justifie la lecture $+\infty$ de la borne de $\tilde h$).
- Q9 : $u_n=\frac{(n-1)!}{\lambda^n}T_n=\sum_{i\ge0}\frac{\lambda^i}{n(n+1)\cdots(n+i)}\le\frac{1}{n-\lambda}\to0$ ; bornitude. Cohérent.
- Q10–Q11 : pour $n\le m$, $\tilde h(k)=-p_m$ sur $[0,n-1]$ ; pour $n>m$, $\tilde h(k)=-p_m$ sur $[n,+\infty[$ ; signes de $f_m$ lus. Cohérent.
- Q12 : $v_n=nS_n-\lambda S_{n-1}$, $v_1=1$, $v_{n+1}-v_n=S_{n-1}>0$ ; $\lambda T_n=\sum_{j\ge n+1}j\lambda^j/j!>nT_{n+1}$ ; d'où $\Delta f_m<0$ sur $\mathbb{N}\setminus\{0,m\}$. Cohérent.
- Q13 : $\lambda f_0(1)=1-e^{-\lambda}$ ; $\Delta f_m(m)=f_m(m+1)-f_m(m)=\frac{e^{-\lambda}}{\lambda}T_{m+1}+\frac{e^{-\lambda}}{m}S_{m-1}>0$ (vérifié numériquement, ex. $\lambda=1$, $m=2$ : $0{,}448$). Cohérent.
- Q14 : trois cas ; cas $n>m$ via $f_m$ décroissante et $f_m(m+1)=\frac{e^{-\lambda}}{\lambda}T_{m+1}\le\frac{1-e^{-\lambda}}{\lambda}$ ; cas $1\le n<m$ via $|f_m|$ croissante et $\lambda e^{-\lambda}S_{m-1}=\sum_{j=1}^m jp_j\le m(1-e^{-\lambda})$ ; cas $n=m$ via $\frac{\lambda}{m}S_{m-1}\le\sum_{k=1}^m\frac{\lambda^k}{k!}$. Cohérent.
- Q15 : $\widetilde{h^+}=\tilde h$ car $C_{h^+}=C_h-\inf h$. Cohérent.
- Q16 : $|f_m(n)|\le\frac{p_m}{np_n}$ (via $S_{n-1},T_n\le e^{\lambda}$), d'où convergence absolue de $\sum h^+(m)f_m(n)$. Cohérent.
- Q17 : sommation des équations (2) pondérées par $h^+(m)$, justifiée par Q16 ; $f\in S_h$. Cohérent.
- Q18 : $\Delta f(n)\le h^+(n)\Delta f_n(n)\le(\sup h^+)\frac{1-e^{-\lambda}}{\lambda}$ (terme $m=n$ seul positif) ; l'autre sens par $-f\in S_{h^-}$ ; d'où (5). Cohérent.
- Q19 : $S=W_k+X_k$, $X_k\in\{0,1\}$ ; $W_k$ indépendante de $X_k$, $\mathbb{E}[f(W_k)X_k]=r_k\mathbb{E}f(W_k)$. Cohérent.
- Q20 : $Sf(S)=\sum X_kf(S)$ et $f(S+1)=X_kf(W_k+2)+(1-X_k)f(W_k+1)$ ; identité obtenue après sommation et retranchement. Cohérent.
- Q21 : (2) en $n=S$ puis espérance : $\mathbb{E}[\lambda f_A(S+1)-Sf_A(S)]=P(S\in A)-P_\lambda(A)$. Cohérent.
- Q22 : Q20 + Q21 + (5) avec $h=\mathbb{1}_A$ ($\operatorname{osc}\le1$, $W_k+1\ge1$) + $\mathbb{E}X_k=r_k$ : borne $\frac{1-e^{-\lambda}}{\lambda}\sum r_k^2$. Cohérent.

Aucun résultat ne dépend d'une donnée manquante ; aucune valeur numérique n'a été inventée (le sujet ne contient ni figure ni application numérique).

**Forme.** En-têtes conformes (`# Mines-Ponts PSI — Maths 1 2015 · Corrigé` / `· Corrigé guidé`), avertissement en italique et signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` présents dans les deux fichiers ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; titres de parties `## Partie I — …` à `## Partie V — …` ; numérotation `### Q1`…`### Q22` avec `#### Solution` dans les deux corrigés ; indications `> [!INDICATION]` avant chaque solution du guidé (1 à 2 par question, graduées, sans le résultat) ; blocs `> [!METHODE]` / `> [!PIEGE]` et rappels de cours (« Rappel de cours », « Compléments de cours ») dans le guidé ; taille du guidé ≈ 1,86 fois celle du brut (32,8 ko contre 17,7 ko, règle ≥ 1,2× respectée) ; LaTeX limité à KaTeX (`\boxed`, pas de `\begin{align}`, `\newcommand` ni TikZ ; aucune matrice, donc pas de `pmatrix` nécessaire) ; `$$` par paires et une seule relation par ligne de bloc ; aucun caractère de contrôle ; trois fichiers exactement (`corrige-brut_…`, `corrige-guide_…`, `revue_…`), pas de `meta.json`.

- erreurs_majeures : 0
- erreurs_mineures : 2 (borne $+\infty$ de la somme définissant $\tilde h$, rendue nécessaire par Q8 ; arguments de Q13 relus en $f_0(1)$ et $\Delta f_m(m)$)
- questions_non_traitees_source : 0
