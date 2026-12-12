# Revue — CCINP TPC — Maths 2023

**Périmètre.** Les 28 questions (Q1–Q28, deux problèmes indépendants) sont traitées dans les deux versions (brut et guidé), dans la numérotation exacte du sujet, à partir du texte extrait `data/sources/annales/ccinp_tpc_maths_2023/sujet.txt` lu en entier. Épreuve à questions : pas de gabarit rédactionnel. Aucune figure ni annexe n'est nécessaire (sujet purement textuel). Aucun rapport de jury ni copie de référence n'ont été fournis.

**Réserves de lecture et conventions retenues** (glyphes illisibles dans l'extraction texte ; dans chaque cas la lecture retenue est la seule cohérente avec la suite de l'énoncé, aucune invention) :

- **Q2.** Le signe de l'inégalité « Soit $a\ldots 1$ » est illisible. Lecture retenue : $a>1$. Justification : la convergence absolue de $J_a=\int_1^{+\infty}\frac{\sin(\pi t)}{t^a}\,dt$ exige $a>1$ (minoration par morceaux de $|\sin(\pi t)|$), et Q3b traite précisément le cas $a\in\,]0,1]$. Avec $a<1$, l'assertion « absolument convergente » serait fausse.
- **Problème 1, partie IV (Q11–Q15).** L'exposant de $\varphi$ est dégradé. Lecture retenue : $\varphi(t,x)=\frac{e^{-\pi x t}}{1+t^2}$. Justification : c'est la seule qui fait de $H$ une solution de $(E): y''+\pi^2 y=\frac{\pi}{x}$ (Q13 : $H''+\pi^2H=\pi^2\int_0^{+\infty}e^{-\pi x t}dt=\frac{\pi}{x}$), et qui donne la borne $0\le H(x)\le\frac{1}{\pi x}$ écrite en Q15a. Avec $e^{-xt}$, on obtiendrait $y''+y=\frac1x$, incohérent avec $(E)$.
- **Q3a.** La formule extraite omet la constante de bord en $t=1$. Lecture retenue : $\int_1^X\frac{\sin(\pi t)}{t^a}dt=-\frac{\cos(\pi X)}{\pi X^a}-\frac{1}{\pi}-\frac{a}{\pi}\int_1^X\frac{\cos(\pi t)}{t^{a+1}}dt$ (IPP avec $u=t^{-a}$, $v' =\sin(\pi t)$). La constante $-1/\pi$ est sans influence sur la limite en Q3b.
- **Q10a.** Parenthèses et signe devant la seconde intégrale dégradés. Lecture retenue : $y_0=\cos(\pi x)\left(A_1-\int_1^x\frac{\sin(\pi t)}{t}dt\right)-\sin(\pi x)\left(B_1-\int_1^x\frac{\cos(\pi t)}{t}dt\right)$, seule lecture cohérente avec la formule de Q10b ($y_0=\cos(\pi x)\int_x^{+\infty}\frac{\sin(\pi t)}{t}dt-\sin(\pi x)\int_x^{+\infty}\frac{\cos(\pi t)}{t}dt$) et avec le fait que $y_0$ est solution de $(E)$ (les termes parasites se compensent à la dérivation).

**Vérifications effectuées (relecture des deux versions)** :

- Numérotation : Q1–Q28 présentes dans l'ordre dans le brut et le guidé, chacune avec sa `#### Solution` ; titres de parties conservés ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers.
- Calculs matriciels revérifiés à la main : $A^2=I_3$ (Q16b) ; $\ker(f-\mathrm{id})=\mathrm{Vect}((1,1,0),(0,0,1))$, $\ker(f+\mathrm{id})=\mathrm{Vect}((1,0,1))$ (Q16a) ; $\det B=1$ et $B^{-1}=\begin{pmatrix}2&0&1\\-1&1&1\\1&0&1\end{pmatrix}$ avec $BB^{-1}=I_3$ (Q17) ; blocs de $M$ identifiés à $A$, $B^{-1}$, $B$, $0$ (Q25).
- Cohérence algébrique : $\lambda-\frac1\lambda=\pm1 \Rightarrow \lambda=\frac{\pm1\pm\sqrt5}{2}$ (Q22d) ; dimensions des sous-espaces propres $p$ et $n-p$, somme $2n$ (Q23) ; en partie IV $n=3$, $p=2$, d'où dimensions $2,2,1,1$ sommant à $6$ (Q28a).
- Analyse revérifiée : $\int_0^1 t^{1-a}$ converge ssi $a<2$ (Q1) ; $\int_0^{+\infty}f_a$ converge ssi $a\in\,]0,2[$ (Q4) ; reste de série alternée majoré par $v_{N+1}\le\ln(1+\frac{1}{N+1})$ (Q6) ; $y_0''+\pi^2 y_0=\frac{\pi}{x}$ (Q10a) ; $H''+\pi^2H=\frac{\pi}{x}$ (Q13) ; limite finale $\int_0^{+\infty}\frac{\sin(\pi t)}{t}dt=\frac{\pi}{2}$ (Q15d).
- Mise en forme : en-têtes conformes (`# CCINP TPC — Maths 2023 · Corrigé` / `· Corrigé guidé`, avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ ; matrices en `pmatrix` ; `$$` par paires ; une relation par ligne dans les blocs `$$\ldots$$` ; aucun caractère de contrôle (vérifié par recherche de caractères de contrôle) ; indications du guidé placées avant chaque solution et ne contenant aucun résultat ; taille du guidé ≈ 1,8× celle du brut (44 851 octets contre 25 011 octets, conforme au contrat 1,5–2×).

**Erreurs trouvées et corrections apportées pendant la relecture** :

- Un caractère de contrôle parasite était présent dans la première rédaction de la solution de Q23d (brut) : supprimé, remplacé par la formulation « **$\varphi$ est diagonalisable** » (Q23d, mineure, corrigée).
- La constante de bord $-1/\pi$ avait d'abord été omise dans la formule de Q3a : restaurée (Q3a, mineure, corrigée).
- Aucune erreur majeure de mathématiques détectée ; aucune question sautée.

**Compteurs de relecture :**

- erreurs_majeures: 0
- erreurs_mineures: 2
- questions_non_traitees_source: 0
