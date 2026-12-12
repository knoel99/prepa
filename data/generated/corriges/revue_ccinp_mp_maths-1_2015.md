# Revue — CCINP MP Maths 1 2015 (ccinp_mp_maths-1_2015)

*Relecture du corrigé rédigé par IA, non officiel. Signalez toute erreur.*

## Périmètre et fichiers

Relecture des deux corrigés produits pour l'épreuve CCINP MP Mathématiques 1 2015 (MPMA102, session 2015, 4 h, calculatrices interdites) :

- `corrige-brut_ccinp_mp_maths-1_2015.md` (16 524 octets, 458 lignes) ;
- `corrige-guide_ccinp_mp_maths-1_2015.md` (29 317 octets, 620 lignes) ;
- `revue_ccinp_mp_maths-1_2015.md` (le présent fichier).

Exactement trois fichiers écrits dans `data/generated/corriges/_lot/ccinp_mp_maths-1_2015/` ; **pas de `meta.json`** (consigne explicite de la tâche). Le guidé fait 29 317 / 16 524 ≈ 1,77 fois le brut (≥ 1,2 requis).

## Source et limites

Le sujet a été lu en entier dans `data/sources/annales/ccinp_mp_maths-1_2015/sujet.txt` (extraction texte du PDF). **Limite majeure** : l'extraction s'arrête au pied de page 3/4, après la question III.7 ; la page 4 du PDF (292 Ko, non extraite en texte) contient la fin de la partie 3 — application du théorème de Dini et démonstration du théorème de Weierstrass, ce que le texte extrait annonce pourtant (titre « Partie 3. Exemple via un théorème de Dini » et introduction : le théorème « sera démontré dans la dernière partie »). Ces questions absentes du texte n'ont **pas été inventées** : elles ne sont pas traitées, et la limite est signalée dans la section « Présentation du sujet » et dans le « Bilan » des deux corrigés. Toutes les questions présentes dans le texte extrait sont traitées : I.1, II.1, II.2, II.3, III.1, III.2, III.3.a, III.3.b, III.4.a, III.4.b, III.5, III.6.a, III.6.b, III.6.c, III.6.d, III.7 — soit 16 questions (Q1 à Q16), dans l'ordre du sujet.

### Artefacts de l'extraction interprétés

| Extrait brut (sujet.txt) | Lecture retenue | Justification |
|---|---|---|
| `fn (x) = e−nx − 2e−2nx` | $f_n(x) = e^{-nx} - 2e^{-2nx}$ | contexte (intégrales convergentes, signe changeant) |
| `h : x ↦ .` sur `]0,1]` | $h(x) = 1/x$ | seule lecture cohérente avec la question (non bornée en 0+) |
| `gx (t) = t + 12 (x − t2 )` | $g_x(t) = t + \frac{1}{2}(x - t^2)$ | « 12 » = 1/2 ; point fixe $\sqrt{x}$ |
| `I = ]−∞, x]` avec `√` détaché après « Question préliminaire » | $I = ]-\infty, \sqrt{x}]$ | seule lecture cohérente : c'est le plus grand intervalle stable de $g_x$ (avec $]-\infty,x]$, la suite en sortirait, ex. $x=1/4$, $u_3 > x$) |
| `N1 = sup x∈[−2,−1]`, `N2 = sup x∈[1,2]` | intervalles tels quels | cohérents avec $f = x^2$ sur $[-2,-1]$ et $f = x^3$ sur $[1,2]$ |
| `f = x2 / 1 / x3` | $f(x)=x^2$, $1$, $x^3$ | raccords continus en ±1 |
| `In = n! / (1 − i)n+1` | $I_n = \frac{n!}{(1-i)^{n+1}}$ | résultat classique de Laplace |
| `x4k e−x x3 sin x` | $x^{4k} e^{-x} x^3 \sin x$ | exposant $4k+3$ visé par $(1-i)^4 = -4$ |
| `uk f (u)du` | $u^k f(u)\,du$ | moment d'ordre $k$ |
| caractères de contrôle (`\u001c`–`\u001f`) | bornes de sommes/intégrales supprimées | aucun caractère de contrôle conservé dans les fichiers publiés |

## Erreurs trouvées à la relecture et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q3 (brut, première version) | coquille d'indice `\sum_{n=1^{+\infty}}` | mineure (forme) | corrigé en `\sum_{n=1}^{+\infty}` |
| Q1, Q2, Q3, Q8, Q13, Q14, Q16 (brut et guidé) | chaînes d'égalités sur une même ligne dans des blocs `$$…$$` (ex. `A = B = C`), contre la règle « une relation par ligne de bloc » | mineure (forme) | éclatées en un bloc par relation ; quantificateurs (« pour tout $k$ », « pour tout $x$ ») déplacés en prose |
| Toutes | relecture mathématique des résultats | — | aucune erreur mathématique trouvée ; résultats revérifiés (voir ci-dessous) |

**Revérification mathématique** : Q1 $G_X(s)=e^{\lambda(s-1)}$, $\mathbb{E}(X)=V(X)=\lambda$ ; Q2 $\int_0^{+\infty} f_n = 0$ ; Q3 $S(x)=\frac{1}{1+e^x}$, $\int_0^{+\infty} S = \ln 2$ ; Q4 divergence de $\sum\int|f_n|$ (valeur a posteriori $\int|f_n| = \frac{1}{2n}$, harmonique) ; Q5 non-bornitude de $1/x$ ; Q6 $P_N$ fermé (dimension $N+1$) ; Q8 limites $X^2$ ($N_1$) et $X^3$ ($N_2$) ; Q9–Q10 théorème des moments ($\int f^2 = 0 \Rightarrow f=0$) ; Q11 $F^\perp=\{0\}$ et $E \neq F \oplus F^\perp$ ; Q12 $I_n = \frac{n!}{(1-i)^{n+1}}$ ; Q13 $(1-i)^4 = -4$ réel donc $\int x^{4k}e^{-x}x^3\sin x = 0$ ; Q14 $f(u)=e^{-u^{1/4}}\sin(u^{1/4})$ à moments tous nuls par $x=u^{1/4}$ ; Q15 polynôme borné sur $[0,+\infty[$ constant ; Q16 suite croissante majorée par $\sqrt{x}$, limite $\sqrt{x}$.

## Vérifications de forme

- En-tête exact `# CCINP MP — Maths 1 2015 · Corrigé` (brut) / `· Corrigé guidé` (guide), suivi de `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`, puis de `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé.
- 16 questions `### Q1` à `### Q16`, chacune suivie de `#### Solution` ; dans le guidé, au moins un bloc `> [!INDICATION]` avant chaque solution, plus rappels de cours et blocs `[!METHODE]` / `[!PIEGE]`.
- LaTeX : aucun `\begin{align}`, `\newcommand` ou TikZ ; aucune matrice (pmatrix non nécessaire ici) ; blocs `$$…$$` par paires, une seule relation par bloc ; pas de caractères de contrôle ; pas d'emoji.
- Le graphe de III.3.b est décrit en texte précis et en bloc ` ```text ` (pas de figure SVG produite).

## Questions non traitées

Toute question située après III.7 dans le PDF original (page 4, non extraite en texte : application du théorème de Dini et démonstration du théorème de Weierstrass) est hors périmètre du texte source et n'a pas été traitée — conformément à la règle « n'inventer rien », aucun énoncé de question manquant n'a été reconstruit.
