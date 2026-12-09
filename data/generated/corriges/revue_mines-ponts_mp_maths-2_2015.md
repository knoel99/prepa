# Revue — Mines-Ponts MP — Maths 2 2015 (mines-ponts_mp_maths-2_2015)

*Relecture du corrigé rédigé par IA, non officiel. Signalez toute erreur.*

## Périmètre et fichiers

Relecture des deux corrigés produits pour l'épreuve Mines-Ponts MP Mathématiques 2, session 2015 (seconde épreuve de mathématiques, 4 h, calculatrices interdites) :

- `corrige-brut_mines-ponts_mp_maths-2_2015.md` (24 899 octets, 499 lignes) ;
- `corrige-guide_mines-ponts_mp_maths-2_2015.md` (33 026 octets, 585 lignes) ;
- `revue_mines-ponts_mp_maths-2_2015.md` (le présent fichier).

Exactement **trois fichiers** écrits dans `data/generated/corriges/_lot/mines-ponts_mp_maths-2_2015/` ; **pas de `meta.json`** (consigne explicite de la tâche). Le guidé fait 33 026 / 24 899 ≈ **1,33 fois** le brut (≥ 1,2 requis).

## Source et limites

Le sujet a été lu **en entier** dans `data/sources/annales/mines-ponts_mp_maths-2_2015/sujet.txt` (extraction texte du PDF, 5 pages) : problème unique « Norme d'une matrice aléatoire », en 4 parties mutuellement indépendantes (A, B, C, D) et **20 questions** (Q1–Q20). **Aucune figure** n'est présente dans ce sujet : il n'y a donc aucune image illisible, et rien n'a été inventé. En revanche, l'extraction comporte des **artefacts OCR systématiques** sur les signes de comparaison et les exposants, interprétés comme suit (chaque lecture est cohérente avec le reste de l'énoncé et a été redémontrée) :

### Artefacts de l'extraction interprétés

| Extrait brut (sujet.txt) | Lecture retenue | Justification |
|---|---|---|
| `Ê` dans `kM kop Ê …`, `X Ê λ`, `kyk Ê r n`, `P(X Ê k)`, `P(exp(…) Ê k)` | $\geq$ | Q12 est l'inégalité de Chernoff $P(X\geq\lambda)\leq…$ ; Q13 utilise $\sum P(X\geq k)$ ; Q19–Q20 sont des bornes de queue supérieures |
| `É` dans `… É …`, `1 É i,j É n`, `µ(K) É µ(K')` | $\leq$ | inégalité de Lipschitz Q2, bornes Q6–Q7, monotonie du volume (iii) |
| Q5 : `kM kop Ê max |M i,j|` | $\|M\|_{op} \geq \max_{i,j}|M_{ij}|$ | vrai via $\|Me_j\| \geq |M_{ij}|$ ; la lecture $\leq$ serait fausse (contre-exemple $J_n$) et redondante avec Q6 |
| Q19 : `E exp(γkyk²) É 5n` et `… É 5 e −γr²n` | $E[e^{\gamma\|y\|^2}] \leq 5^n$ et $P(\|y\|\geq r\sqrt n) \leq 5^n e^{-\gamma r^2 n}$ | par indépendance des lignes, $E[\prod_i e^{\gamma y_i^2}] = \prod_i E[\cdot] \leq 5^n$ (exposant $n$ perdu à l'extraction) ; Markov au seuil $e^{\gamma r^2 n}$ |
| Q20 : `… É 25 e −γr²n` | $P(\|M^{(n)}\|_{op} \geq 2r\sqrt n) \leq 25^n e^{-\gamma r^2 n}$ | réunion bornée sur $\Lambda_n$ : $|\Lambda_n| \leq 5^n$ (Q18) × $5^n$ (Q19) = $25^n$ |
| Q20 : `kM(n)kop Ê 2r√n implique … kM(n)ak Ê r√n` | $\|M^{(n)}\|_{op} \geq 2r\sqrt n \Rightarrow \exists a\in\Lambda_n,\ \|M^{(n)}a\| \geq r\sqrt n$ | c'est la direction utile (contraposée du contrôle par le net) ; la lecture $\leq$ serait fausse |
| `v uX X t (M i,j)2` (Q6) | $\sqrt{\sum_{i=1}^n\sum_{j=1}^n M_{ij}^2}$ (norme de Frobenius) | « v u t » = racine carrée avec limites de sommation |
| `p ¢ n`, `2 ¢n` (Q19–Q20) | $\sqrt{n}$ | « ¢ » = barre de racine carrée |
| `³ α2 t 2 ´` , `³t2 ´` | $\exp(\alpha^2 t^2/2)$, $\exp(t^2/2)$ | parenthèses OCR de exp |
| `ch(t) = (exp(t)+exp(−t))/2` | $\operatorname{ch}(t) = \frac{e^t+e^{-t}}{2}$ | inchangé |
| `ζ(s)`, `η = α−2 β−2` | $\zeta(s)$, $\eta = \alpha^{-2}\beta^{-2}$ | exposants négatifs perdus |
| `[[…]]`-style, `B a,r`, `Σn`, `Λn`, `µ` | $B_{a,r}$, $\Sigma_n$, $\Lambda_n$, volume $\mu$ | notations standard de l'énoncé |
| `αβ = p 2` (remarque après Q14) | $\alpha\beta = 1/\sqrt{2}$ | car alors $\eta = 2$ et $e^{\beta^2X^2/2} = e^{X^2/(4\alpha^2)}$, cohérent avec l'inégalité d'Orlicz annoncée |

Toutes les questions du texte extrait sont traitées, dans l'ordre du sujet, dans les deux corrigés.

## Erreurs trouvées à la relecture et corrections apportées

| Question / zone | Nature | Gravité | Correction |
|---|---|---|---|
| — | aucune erreur mathématique trouvée à la relecture | — | résultats revérifiés question par question (ci-dessous) |
| Q5, Q19, Q20 (brut et guidé) | sens des inégalités et exposants dictés par l'OCR (voir table ci-dessus) | mineure (source) | lectures retenues explicitées ici ; les démonstrations du corrigé établissent les énoncés retenus |
| Q2, Q3, Q6, Q7, Q8, Q10, Q11, Q13, Q14, Q16, Q17, Q18, Q19, Q20 (brut et guidé) | chaînes de plusieurs relations sur une même ligne de bloc `$$…$$` (`A ≤ B ≤ C`, `A = B = C`) | mineure (forme, règle « une relation par ligne de bloc ») | éclatées en blocs `$$\begin{aligned} … \end{aligned}$$` à une relation par ligne (environ 30 lignes corrigées par fichier) |
| Toutes | contrôle des interdits LaTeX | — | aucun `\begin{align}` nu, `\newcommand`, TikZ ; pas de matrice hors `pmatrix` ; `$$` par paires ; aucun caractère de contrôle |

**Revérification mathématique** (résultats finaux revus question par question) : Q1 $S^{n-1}$ compact, max atteint ; Q2 norme + Lipschitz ; Q3 $\|M\|_{op} = \max_{\lambda\in\sigma(M)}|\lambda|$ pour $M$ symétrique ; Q4 $\sigma(J_n)=\{0,n\}$, $\dim E_n=1$, $\dim E_0=n-1$, $\|J_n\|_{op}=n$ ; Q5 $\max_{i,j}|M_{ij}|\leq\|M\|_{op}$ ; Q6 $\|M\|_{op}\leq\|M\|_F$, égalité ssi $\operatorname{rang}(M)\leq1$ ; Q7 $\|M\|_{op}\leq n$ sur $\Sigma_n$, égalité ssi $M=u\,{}^tv$, $u,v\in\{\pm1\}^n$, soit $2^{2n-1}$ matrices ; Q8 $\operatorname{ch}(t)\leq e^{t^2/2}$ ; Q9 convexité ; Q10 variable centrée bornée par $\alpha$ est $\alpha$-sous-gaussienne ; Q11 stabilité par combinaison à coefficients de norme 1 ; Q12 $P(|X|\geq\lambda)\leq2e^{-\lambda^2/(2\alpha^2)}$ ; Q13 $\sum P(X\geq k)\leq E[X]\leq1+\sum P(X\geq k)$ ; Q14 $P(e^{\beta^2X^2/2}\geq k)\leq2k^{-\eta}$, $E[e^{\beta^2X^2/2}]\leq1+2\zeta(\eta)$ si $\alpha\beta<1$, Orlicz $E[e^{X^2/(4\alpha^2)}]\leq5$ ; Q15 recouvrement fini par boules de rayon $\varepsilon/2$ ; Q16 $\Lambda$ fini, $|\Lambda|\leq|A|$, maximal = recouvrement en rayon $\varepsilon$ ; Q17 $|\Lambda|\leq((2+\varepsilon)/\varepsilon)^n$ ; Q18 $1/2$-recouvrement de $S^{n-1}$ par $\leq5^n$ points ; Q19 $y_i$ $\alpha$-sous-gaussienne, $E[e^{\gamma\|y\|^2}]\leq5^n$, $P(\|y\|\geq r\sqrt n)\leq5^n e^{-\gamma r^2 n}$ ; Q20 $\|M^{(n)}\|_{op}\geq2r\sqrt n \Rightarrow \exists a\in\Lambda_n,\|M^{(n)}a\|\geq r\sqrt n$, et $P(\|M^{(n)}\|_{op}\geq2r\sqrt n)\leq25^n e^{-\gamma r^2 n}$.

## Vérifications de forme

- En-tête exact `# Mines-Ponts MP — Maths 2 2015 · Corrigé` (brut) / `# Mines-Ponts MP — Maths 2 2015 · Corrigé guidé` (guide), suivi de `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`, puis de `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ; 4 sections `## Partie A/B/C/D — …` dans chacun.
- 20 questions `### Q1` à `### Q20`, chacune suivie de `#### Solution` (**20/20** dans chaque fichier, numérotation exacte du sujet, aucune question sautée).
- Guidé : **39 blocs `> [!INDICATION]`** (au moins un avant chaque solution, gradués de la plus vague à la plus précise, aucun ne contient le résultat), **7 blocs `> [!METHODE]`**, **4 blocs `> [!PIEGE]`**, plus des « Compléments de cours » après chaque partie (rappels de cours) ; aucun bloc d'encadré pédagogique dans le brut.
- LaTeX : pas de `\begin{align}`, de `\newcommand`, de TikZ ; une seule relation par ligne dans chaque bloc `$$…$$` (les calculs en chaîne passent par `\begin{aligned}` à une relation par ligne) ; `$$` par paires ; résultats finaux en `$$\boxed{…}$$` ; aucun caractère de contrôle ; UTF-8, français soigné, sans emoji.
- Pas de `meta.json` dans le répertoire (consigne explicite) ; exactement trois fichiers.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
