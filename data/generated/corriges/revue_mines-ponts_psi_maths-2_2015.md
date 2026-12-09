# Revue — Mines-Ponts PSI — Maths 2 2015

**Source et couverture.** Le sujet fourni est une extraction de texte (5 pages, 3 parties I–III, 19 questions Q1–Q19) ; il ne comporte **aucune figure**. Les 19 questions ont été traitées, dans la numérotation exacte du sujet, dans le brut et dans le guidé (chaque question avec sa section `#### Solution`, précédée de 1 à 3 indications `> [!INDICATION]` dans le guidé). Aucun rapport de jury ni aucune copie source distincte de l'énoncé n'ont été fournis.

**Artefacts d'extraction restitués.** L'extraction contient des symboles OCR dégradés à la place des opérateurs usuels ; les formules concernées ont été restituées dans leur lecture standard, unique cohérente avec la suite de l'énoncé :

- « œ » → $\in$ ; « µ » → $\subset$ ; « ” » → $\neq$ ; « ﬂ » → $\cap$ ; « Æ » → $\leq$ ; « · · · » → $\dots$ ;
- « ≠ » lu comme le signe $-$ à l'intérieur des formules : « ≠–In » → $-\lambda I_n$, « BD≠1 » → $B D^{-1}$, « t AD ≠ t CB » → ${}^t A D - {}^t C B$, « DVi ”= 0 » → $D V_i \neq 0$ ;
- « – » lu comme la lettre $\lambda$ (« K(–) », « ≠–In », « –B ») ;
- « LU = [[U, 0n],[0n, t ≠1 U]] » → $L_U = \begin{pmatrix} U & 0_n \\ 0_n & {}^t U^{-1} \end{pmatrix}$ ;
- transposée notée ${}^t$ (notation standard), produit scalaire $(U \mid V) = {}^t U V$.

Gravité : mineure (lecture standard, aucune ambiguïté réelle ; aucun résultat du corrigé ne dépend d'une autre interprétation — Q2 et Q3 confirment la lecture de $K(\lambda)$ et $L_U$, Q14 celle de ${}^t A D - {}^t C B$). **Aucune figure illisible** : le sujet ne contient que du texte, donc aucune donnée chiffrée ou graphique n'a été inventée.

**Vérifications ponctuelles.**

- Q1 : $J^2 = \begin{pmatrix} -I_n & 0_n \\ 0_n & -I_n \end{pmatrix} = -I_{2n}$, ${}^t J = -J$, $J^{-1} = -J$. Cohérent.
- Q2 : ${}^t J J J = (-J)JJ = J$ ; ${}^t K(\lambda) J K(\lambda)$ calculé par blocs $= J$ (les termes en $\lambda$ se compensent). Cohérent.
- Q3 : ${}^t L_U J L_U = J$ avec ${}^t U\,{}^t U^{-1} = {}^t(U^{-1}U) = I_n$. Cohérent.
- Q4 : $\det({}^t M J M) = (\det M)^2 \det J = \det J$ et $\det J \neq 0$ (Q1) donnent $(\det M)^2 = 1$. Cohérent.
- Q5–Q7 : stabilité par produit, inverse (inversion membre à membre avec $J^{-1} = -J$), transposée (inversion de la relation de Q6). Cohérent.
- Q8 : ${}^t M J M = \begin{pmatrix} {}^t C A - {}^t A C & {}^t C B - {}^t A D \\ {}^t D A - {}^t B C & {}^t D B - {}^t B D \end{pmatrix}$ ; égal à $J$ équivaut aux trois relations retenues (la 4e est la transposée de la 3e). Cohérent.
- Q10 : $L = {}^t K(-1) \in \mathrm{Sp}_{2n}$ (Q2+Q7), ${}^t L = K(-1)$ (Q2) ; $ML = LM$ donne $C = 0_n$, $D = A$ ; $M{}^tL = {}^tL M$ donne $B = 0_n$ ; Q8 donne ${}^t A A = I_n$ donc $A \in G_n$. Cohérent.
- Q11–Q12 : $M L_U = L_U M$ donne $AU = UA$ pour tout $U \in G_n$ ; $I_n + E_{ij} \in G_n$ ($\det = 1$) donne $A E_{ij} = E_{ij} A$ ; coefficients : $A_{ii} = A_{jj}$ et $A_{ki} = 0$ ($k \neq i$), donc $A = \lambda I_n$, et ${}^t A A = I_n$ donne $\lambda = \pm 1$. Cohérent.
- Q13 : $\begin{pmatrix} I_n & Q \\ 0_n & I_n \end{pmatrix}\begin{pmatrix} U & 0_n \\ V & W \end{pmatrix} = \begin{pmatrix} U+QV & QW \\ V & W \end{pmatrix}$ ; avec $D$ inversible, $Q = BD^{-1}$, $U = A - BD^{-1}C$, $V = C$, $W = D$ réalise l'égalité. Cohérent.
- Q14 : ${}^t B D$ symétrique (Q8) $\Rightarrow$ ${}^t(BD^{-1}) = BD^{-1}$ ; $\det M = \det U \det W$ (triangulaires par blocs) ; ${}^t U W = {}^t A D - {}^t C B = I_n$ ; donc $\det M = \det({}^t U W) = 1$. Cohérent.
- Q15 : ${}^t P Q$ symétrique $\Rightarrow$ $(PV_1 \mid QV_2) = (QV_1 \mid PV_2)$ ; avec $QV_i = s_i PV_i$ et $s_1 \neq s_2$, on obtient $(PV_1 \mid PV_2) = 0$, d'où $(QV_1 \mid QV_2) = s_1 s_2 \cdot 0 = 0$. Cohérent.
- Q16 : $X \in \ker B \cap \ker D$ $\Rightarrow$ $X = ({}^t A D - {}^t C B)X = 0$ (Q8). Cohérent.
- Q17 : $DV_i = s_i BV_i \neq 0$ (sinon $V_i \in \ker B \cap \ker D$, Q16) ; Q15 appliquée à $P = B$, $Q = D$ (${}^t B D$ symétrique, Q8) donne $(DV_i \mid DV_k) = 0$ pour $i \neq k$ : famille orthogonale de vecteurs non nuls, donc libre. Cohérent.
- Q18 : $p(\lambda) = \det(D - \lambda B)$, $\deg p \leq n$ ; si $p \equiv 0$, $n+1$ réels non nuls distincts donneraient $n+1$ vecteurs $DV_i$ libres dans $E_n$ (Q17), absurde ; donc $p \neq 0$, qui a au plus $n$ racines : il existe $\lambda$ avec $D - \lambda B$ inversible. Cohérent.
- Q19 : $M' = K(\lambda)M \in \mathrm{Sp}_{2n}$ (Q2, Q5), de blocs $\begin{pmatrix} A & B \\ C - \lambda A & D - \lambda B \end{pmatrix}$ ; Q14 appliquée à $M'$ donne $\det M' = 1$ ; $\det K(\lambda) = 1$ donne $\det M = 1$. Cohérent avec Q4 ($+1$ au lieu de $\pm 1$).

Aucun résultat ne dépend d'une donnée manquante ; aucune valeur numérique n'a été inventée (le sujet est purement théorique, sans figure ni application numérique).

**Forme.** En-têtes conformes (`# Mines-Ponts PSI — Maths 2 2015 · Corrigé` / `· Corrigé guidé`), avertissement en italique et signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` présents dans les deux fichiers ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; parties `## Partie I — …`, `## Partie II — …`, `## Partie III — …` ; numérotation `### Q1`…`### Q19` avec `#### Solution` dans les deux corrigés ; indications `> [!INDICATION]` avant chaque solution du guidé (1 à 3 par question, graduées, sans le résultat), blocs `> [!METHODE]` et `> [!PIEGE]` ajoutés quand ils apportent quelque chose ; rappels de cours (« Rappels de cours » en tête de partie et blocs « Compléments de cours ») dans le guidé ; taille du guidé ≈ 1,87 fois celle du brut (27 770 octets contre 14 878, règle ≥ 1,2× respectée) ; LaTeX limité à KaTeX (`pmatrix` pour les matrices, `\boxed`, `\begin{cases}` ; pas d'environnement `align`, pas de `\newcommand`, pas de TikZ) ; une seule relation par ligne de bloc `$$…$$` (pas de relations séparées par des virgules ou `\quad` sur une même ligne) ; aucun caractère de contrôle ; trois fichiers exactement dans le répertoire, pas de `meta.json`.

- erreurs_majeures : 0
- erreurs_mineures : 1 (artefacts d'extraction OCR restitués : symboles $\in$, $\subset$, $\neq$, $\cap$, $\leq$, $-$ dans les formules, $\lambda$, transposée, lecture de $K(\lambda)$ et $L_U$)
- questions_non_traitees_source : 0
