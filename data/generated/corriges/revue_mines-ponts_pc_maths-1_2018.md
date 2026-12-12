# Revue — Mines-Ponts PC — Maths 1 2018

**Périmètre.** Rédaction originale à partir du texte extrait fourni (`data/sources/annales/mines-ponts_pc_maths-1_2018/sujet.txt`). Les 27 questions (parties A à F) sont traitées dans les deux versions. Aucun rapport de jury ni aucune copie tierce n'ont été fournis. Aucune figure n'est présente dans le sujet.

**Limite de la source : extraction textuelle avec formules partiellement illisibles.** Plusieurs formules de l'extraction sont dégradées (les exposants/puissances et certains membres de droite). Pour chacune, l'énoncé retenu est la lecture mathématique usuelle du fragment, la méthode et la réponse déductible sont données dans les corrigés, et le point est signalé ici ; rien n'a été inventé au-delà de ces reconstitutions :

- **Q3** : l'exposant de la puissance de 2 se lit « $k-1$ » ; l'inégalité retenue $\binom{n}{k}2^{k-1} \le n^k$ est démontrée (via $\binom{n}{k} \le n^k/k!$ et $k! \ge 2^{k-1}$) et n'est utilisée que sous la forme $\binom{n}{k}2^k \le 2n^k$ en Q23.
- **Q21** : la logique de la négation de la $k$-universalité impose la forme $\bigcap_{i=1}^{d}\bigcup_{m=1}^{k}\{M_{i,j_m}\ne\varepsilon_m\}$ (intersection sur les lignes, union sur les colonnes du motif) ; c'est la forme corrigée de l'inclusion.
- **Q22** : la constante retenue est $\binom{n}{k}2^k(1-2^{-k})^d$ (union sur les $2^k$ motifs et les $\binom{n}{k}$ choix de colonnes, probabilité conditionnelle $(1-2^{-k})^d$ par indépendance des lignes).
- **Q23, inégalité (4)** : le membre de droite imprimé est illisible dans l'extraction. La preuve établit $\mathbb P \le \binom{n}{k}2^k e^{-d/2^k} \le 2n^{\ln n}\exp(-\tfrac12 n^{1-\ln 2}) \le 1/n^2$ pour $n$ assez grand (avec $d \ge n/2$, $k \le \ln n$, et $n^{1-\ln 2} = n^{0{,}30\dots}$) ; toute borne en $o(1)$ — ici $1/n^2$ — est ce que Q26–Q27 utilisent réellement.
- **Q26, inégalité (6)** : le membre de droite imprimé est illisible. La preuve établit, pour $k = [\ln n]$ et $n$ assez grand ($n-t_n \ge n/2$) : $\sum_{j=n-t_n+1}^{n-1} \mathbb P(L_{j+1}\in\mathrm{Vect}(L_1,\dots,L_j)) \le t_n(1/n^2 + 1/\sqrt{[\ln n]}) \le 3t_n/\sqrt{\ln n}$, par disjonction selon que $\{L_1,\dots,L_j\}$ est $k$-universel (Q24–Q25) ou non (Q23). Cette borne, avec le choix $t_n = \lfloor\ln\ln n\rfloor$ en Q27, suffit à conclure.

Aucune question n'est restée non traitable faute de figure ou d'énoncé.

**Contrôles effectués.** Q5–Q7 : les 16 matrices $2\times2$ équiprobables donnent $\mathbb E = 0$, $\mathrm{Var} = 2$, $\mathbb P(\det = 0) = 8/16 = 1/2$. Q8 : $2\cdot 2^{-n} = 2^{1-n}$. Q12 : $|H\cap\{-1,1\}^n| \le 2^d$ bien justifié par Q11. Q17 : $\sum a_k k!(n-k)! \le n!$ équivaut à $\sum a_k/\binom{n}{k} \le 1$. Q19–Q20 : $s_B - s_A = 2\sum_{B\setminus A} v_j \ge 2$ et le caractère ouvert de $J$ rend $\{A : s_A \in J\}$ anti-chaîne. Q24 : le support de $v$ est bien contenu dans les $k$ colonnes choisies. Q26 : cohérence des hypothèses ($t_n/n \to 0$ donne $n-t_n \ge n/2$, $j \le n-1$ donne $\mathrm{Vect}(V_j)^\perp \ne \{0\}$, $L_{j+1}$ indépendante de même loi). Q27 : $t_n = \lfloor\ln\ln n\rfloor$ est croissante, $t_n \to \infty$, $t_n/n \to 0$, et $2^{1-t_n} + 3t_n/\sqrt{\ln n} \to 0$. Forme : une seule relation par ligne dans les blocs `$$…$$`, matrices en `pmatrix`, pas de `\begin{align}` nu, pas de `\newcommand`, pas de TikZ, `$$` par paires, aucun caractère de contrôle.

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0
