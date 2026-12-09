# Revue — Mines-Ponts PC Maths 1 2015 (mines-ponts_pc_maths-1_2015)

*Relecture du corrigé rédigé par IA, non officiel. Signalez toute erreur.*

## Périmètre et fichiers

Relecture des deux corrigés produits pour l'épreuve Mines-Ponts PC Mathématiques 1, session 2015 (épreuve A 2015 MATH. I PC, durée 3 h, calculatrice et ordinateur interdits), problème « Méthode de Stein » :

- `corrige-brut_mines-ponts_pc_maths-1_2015.md` (18 820 octets) ;
- `corrige-guide_mines-ponts_pc_maths-1_2015.md` (30 840 octets) ;
- `revue_mines-ponts_pc_maths-1_2015.md` (le présent fichier).

Exactement trois fichiers écrits dans `data/generated/corriges/_lot/mines-ponts_pc_maths-1_2015/` ; **pas de `meta.json`** (consigne explicite de la tâche). Le guidé fait 30 840 / 18 820 ≈ 1,64 fois le brut (≥ 1,2 requis).

## Source et limites

Le sujet a été lu en entier dans `data/sources/annales/mines-ponts_pc_maths-1_2015/sujet.txt` (extraction texte du PDF, 6 pages, 5 parties, 22 questions). Aucune figure dans l'énoncé. **Limite majeure** : l'extraction comporte des glyphes OCR dégradés, interprétés comme suit :

| Extrait brut (sujet.txt) | Lecture retenue | Justification |
|---|---|---|
| `⁄` (dans `⁄n`, `⁄f(n+1)`) | $\lambda$ | paramètre fixé strictement positif de tout l'énoncé |
| `Œ` en borne supérieure de `ÿ` | $+\infty$ | cohérent avec `Σ_{n=0}^{∞} p_n = 1` dans la définition de $\mathcal P$ |
| `≠` entre deux termes | $-$ (soustraction) | ex. `1 ≠ p` = $1-p$ ; `≠ f(n+1) ≠ f(n)` = $f(n+1)-f(n)$ |
| `Ø` dans `n Ø 0` | $\ge$ | « pour tout entier $n \ge 0$ » |
| `Æ` | $\le$ | dans les inégalités (5), Q14, Q18 |
| `ÿ ... k=0` avec `Œ` au-dessus | $\sum_{k=0}^{+\infty}$ | définition de $\mathcal P$, de `dist`, et de $\tilde h$ |
| `ÿ ... (n ≠ 1)` au-dessus, `k=0` en dessous | $\sum_{k=0}^{n-1}$ | formule (3) |
| `ÿŒ ... k=n` | $\sum_{k=n}^{+\infty}$ | formule (4) |
| `Δ` (dérivée discrète `f(n+1) − f(n)`) perdu : « la fonction     fm » (Q12), « sup     fm(n) » (Q14), « f0 (0) », « fm (m) » (Q13) | $\Delta f_m$ | cohérent avec l'indication de Q12 (« cas $1\le n<m$ et $n>m$ »), avec Q14 (sup de $|\Delta f_m|$) et avec l'objectif (5) $\sup_{n\ge1}|\Delta f(n)|$ |
| `h̃(n) = h(n) ≠ Σ h(k) p_k^(λ)` avec somme infinie | $\tilde h(n)=h(n)-\sum_{k=0}^{+\infty}h(k)p_k^{(\lambda)}$ | seule lecture cohérente avec (3) et (4) : la somme totale $\sum_k \tilde h(k)\lambda^k/k!$ doit être nulle, ce qui exige le centrage par l'espérance (somme infinie), pas par une somme partielle |

La lecture de Q13 a été retenue comme donnant les valeurs extrémales $\Delta f_0(0)=\frac{1-e^{-\lambda}}{\lambda}$ (avec la normalisation $f_0(0)=0$, seul $f(0)$ étant libre) et, pour $m>0$, $\Delta f_m(m)=\frac{e^{-\lambda}}{\lambda}\sum_{k=m+1}^{+\infty}\frac{\lambda^k}{k!}+\frac{e^{-\lambda}}{m}\sum_{k=0}^{m-1}\frac{\lambda^k}{k!}$ ; les deux membres de cette seconde identité ont été reconstitués à partir de Q10 (en $n=m$) et Q11 (en $n=m+1$), la version OCR étant illisible.

## Erreurs trouvées à la relecture et corrections apportées

| Question / zone | Nature | Gravité | Correction |
|---|---|---|---|
| Q14 (guidé, bloc [!PIEGE]) | mot étranger (« именно ») glissé dans la phrase | mineure (forme) | remplacé par « précisément » |
| Q2, Q4, Q5, Q6, Q8, Q9, Q12, Q14, Q16, Q18, Q19, Q21, Q22 (brut et guidé, première version) | chaînes de plusieurs relations sur une même ligne de bloc `$$…$$` (ex. `A = B = C`, `A ≤ B ≤ C`), contre la règle « une relation par ligne de bloc » | mineure (forme) | éclatées en un bloc `$$…$$` par relation, reliées par des mots de liaison (« donc », « d'où ») ou des blocs séparés ; quantificateurs de domaine déplacés en prose |
| Toutes | relecture mathématique des résultats | — | aucune erreur mathématique trouvée ; résultats revérifiés (voir ci-dessous) |

**Revérification mathématique** : Q1 $c=e^{-\lambda}$ ; Q2 $\operatorname{dist}=|p-q|$ ; Q3 convergence absolue par $M p_n$ ; Q4 $\sum n p_n^{(\lambda)}=\lambda$ ; Q5 identité de Stein par $\lambda p_n=(n+1)p_{n+1}$ ; Q6 $\lambda q_{k-1}=k q_k$ puis $q_k=e^{-\lambda}\lambda^k/k!$ ; Q7 bijection $S_h\leftrightarrow\mathbb R$ via $f(0)$, facteur sommant $u_n=\lambda^n f(n)/(n-1)!$ donnant (3) ; Q8 $\sum_k\tilde h(k)\lambda^k/k!=e^{\lambda}\sum_k\tilde h(k)p_k^{(\lambda)}=0$ donnant (4) ; Q9 $|f(n)|\le 2e^{\lambda}\sup|h|/n$ ; Q10 $f_m(n)=-\frac{(n-1)!}{\lambda^n}p_m^{(\lambda)}\sum_{k=0}^{n-1}\frac{\lambda^k}{k!}$ sur $[1,m]$ ; Q11 $f_m(n)=\frac{(n-1)!}{\lambda^n}p_m^{(\lambda)}\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}>0$ pour $n>m$ ; Q12 monotonie de $u_n$ ($u_{n+1}-u_n=\frac{(n-1)!}{\lambda^{n+1}}\sum_{k=0}^n(n-k)\frac{\lambda^k}{k!}>0$) et de $v_n$ ($\lambda T_n-nT_{n+1}=\sum_{j>n}(j-n)\frac{\lambda^j}{j!}>0$), d'où $\Delta f_m<0$ sur $\mathbb N\setminus\{0,m\}$ ; Q13 $\Delta f_m(m)$ ; Q14 $\sup_{n\ge1}|\Delta f_m(n)|=\Delta f_m(m)\le\frac{1-e^{-\lambda}}{\lambda}$ (inégalité $\frac{\lambda}{m}S_{m-1}\le S_m$ vérifiée, testée numériquement pour $\lambda=1$, $m=1,2$ et $\lambda=10$, $m=5$) ; Q15 $\widetilde{h^+}=\tilde h$ ; Q16–Q17 convergence et superposition ; Q18 $|\Delta f(n)|\le\frac{1-e^{-\lambda}}{\lambda}(\sup h-\inf h)$ par $h^+$ puis $h^-$ ; Q19–Q20 identités d'espérance ; Q21 $\operatorname{dist}=\sup_A|\mathbb E(\lambda f_A(S+1)-S f_A(S))|$ ; Q22 borne finale $\frac{1-e^{-\lambda}}{\lambda}\sum r_k^2$ (borne de Stein classique, constante optimale $\frac{1-e^{-\lambda}}{\lambda}$).

## Vérifications de forme

- En-tête exact `# Mines-Ponts PC — Maths 1 2015 · Corrigé` (brut) / `· Corrigé guidé` (guide), suivi de `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`, puis de `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ; titres de parties `## Partie I — …` à `## Partie V — …`.
- 22 questions `### Q1` à `### Q22`, chacune suivie de `#### Solution` ; dans le guidé, 1 à 2 blocs `> [!INDICATION]` avant chaque solution, plus rappels de cours en tête de partie et blocs `[!METHODE]` / `[!PIEGE]`.
- LaTeX : aucun `\begin{align}`, `\newcommand` ou TikZ ; pas de matrice (pmatrix non nécessaire) ; blocs `$$…$$` par paires, **une seule relation par bloc** ; pas de caractères de contrôle ; pas d'emoji.
- Le guidé fait ≈ 1,64 fois le brut (≥ 1,2 requis).

## Questions non traitées

Aucune : les 22 questions présentes dans le texte extrait (Q1–Q22) sont toutes traitées, dans l'ordre du sujet. Les seules incertitudes portent sur des glyphes OCR illisibles (Q12–Q14, Q13) ; les lectures retenues sont documentées ci-dessus et n'inventent aucun énoncé nouveau.
