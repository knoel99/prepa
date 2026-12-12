# Revue — Mines-Ponts MP Maths 1 2020 (mines-ponts_mp_maths-1_2020)

*Relecture du corrigé rédigé par IA, non officiel. Signalez toute erreur.*

## Périmètre et fichiers

Relecture des deux corrigés produits pour l'épreuve Mines-Ponts MP Mathématiques 1, session 2020 (première épreuve de mathématiques, 3 h, calculatrices interdites) :

- `corrige-brut_mines-ponts_mp_maths-1_2020.md` (30 431 octets, 404 lignes) ;
- `corrige-guide_mines-ponts_mp_maths-1_2020.md` (49 006 octets, 609 lignes) ;
- `revue_mines-ponts_mp_maths-1_2020.md` (le présent fichier).

Exactement trois fichiers écrits dans `data/generated/corriges/_lot/mines-ponts_mp_maths-1_2020/` ; **pas de `meta.json`** (consigne explicite de la tâche). Le guidé fait 49 006 / 30 431 ≈ 1,61 fois le brut (≥ 1,2 requis).

## Source et limites

Le sujet a été lu **en entier** dans `data/sources/annales/mines-ponts_mp_maths-1_2020/sujet.txt` (extraction texte du PDF, 5 pages) : problème unique « Espaces vectoriels d'endomorphismes nilpotents » en 4 parties et **24 questions** (Q1–Q24), visant le théorème de Gerstenhaber (1958). **Aucune figure** n'est présente dans ce sujet : il n'y a donc aucune image illisible, aucune question appuyée sur un schéma, et rien n'a été inventé. Seuls des artefacts de symboles OCR sont à interpréter (table ci-dessous) ; toutes les questions du texte extrait sont traitées, dans l'ordre du sujet.

### Artefacts de l'extraction interprétés

| Extrait brut (sujet.txt) | Lecture retenue | Justification |
|---|---|---|
| `p Ø 0`, `p Ø q Ø 1`, `p Ø n≠1` | $p \geq 0$, $p \geq q \geq 1$, $p \geq n-1$ | « Ø » = ≥ (barre oblique) |
| `dim V Æ n(n≠1)/2` | $\dim V \leq \frac{n(n-1)}{2}$ | « Æ » = ≤ ; le « ≠ » des exposants est un tiret (moins) |
| `up≠1 (x)` | $u^{p-1}(x)$ | idem |
| `[[1, n]]` | $\llbracket 1, n\rrbracket$ | double crochet |
| `‹(u)` | $\iota(u)$ (nilindice) | « ‹ » = iota grec |
| `u œ N (E)`, `V µ N (E)` | $u \in \mathcal{N}(E)$, $V \subset \mathcal{N}(E)$ | œ = ∈, µ = ⊂ |
| `ÿ` | $\sum$ | sigma majuscule |
| `f0 , . . . , fk` avec exposant `(k)` | $(f_0^{(k)}, \ldots, f_k^{(k)})$ | exposant entre parenthèses |
| `⁄k œ R` | $\lambda_k \in \mathbb{R}$ | « ⁄ » = lambda |
| `a ¢ x` | $a \otimes x$ | produit tensoriel de rang 1 |
| `(≠ | ≠)` | $(\cdot \mid \cdot)$ | produit scalaire euclidien |
| `V •` | $V^\bullet$ | puce = \bullet |
| `ﬁ` (projection) | $\pi$ | « ﬁ » = pi |
| `u` défini par `u(z) = ﬁ(u(z))` | $\bar u$ | barre perdue à l'OCR |
| `V := {u \| u œ W}` | $\bar V$ | barre perdue à l'OCR |
| `Vect(x)‹`, `L‹` | $\operatorname{Vect}(x)^\perp$, $L^\perp$ | « ‹ » = ⊥ |
| `Vect(x) ü Vx` | $\operatorname{Vect}(x) \oplus V_x$ | « ü » = ⊕ |
| `Rú` | $\mathbb{R}^*$ | « ú » = étoile |
| `”= 0` | $\neq 0$ | « ” » = ≠ |
| `Im u ﬂ Ker u` | $\operatorname{Im} u \cap \ker u$ | « ﬂ » = ∩ |

## Erreurs trouvées à la relecture et corrections apportées

| Question / zone | Nature | Gravité | Correction |
|---|---|---|---|
| Q2, Q3, Q5, Q8, Q9, Q10, Q11, Q12, Q15, Q16, Q17, Q18, Q19, Q20, Q21, Q22, Q23, Q24 (brut et guidé) | plusieurs relations sur une même ligne de bloc `$$…$$` (chaînes `A = B = C`, `A \subset B \subset C`, ou relations séparées par `\quad`, `,` ou `\qquad`) | mineure (forme, règle « une relation par ligne de bloc ») | éclatées en un bloc `$$…$$` par relation (30 lignes corrigées par fichier) |
| Q8, Q10, Q11, Q12, Q23 (brut et guidé) | quantificateurs (« pour tout $t$ », « pour tous $u,v$ »…) placés dans le bloc `$$…$$` | mineure (forme) | quantificateurs déplacés en prose avant le bloc |
| Q11 (brut et guidé) | chaîne `$v(x) = v(u^{p-1}(y)) = -u(f_1^{(p-1)}(y))$` en ligne | mineure (forme) | simplifiée en `$v(x) = -u(f_1^{(p-1)}(y))$` |
| Partie IV, introduction (guidé) | span mathématique `$…$` coupé par un saut de ligne (artefact d'écriture) | mineure (forme, KaTeX) | joint en une seule ligne : `$\bar u : z \mapsto \pi(u(z))$` |
| Toutes | relecture mathématique des résultats | — | aucune erreur mathématique trouvée ; résultats revérifiés (voir ci-dessous) |

**Revérification mathématique** (résultats finaux revus question par question) : Q1 $\operatorname{tr}(u^k)=0$ ; Q2 $\mathcal{N}_B$ sous-espace nilpotent, $\dim \mathcal{N}_B = \frac{n(n-1)}{2}$ ; Q3 $\{\iota(u)\} = \llbracket 1, n\rrbracket$ (bloc de Jordan $M_k = \sum_{i<k} E_{i,i+1}$) ; Q4 familles libres (puissances décroissantes de $u$) ; Q5 $\operatorname{Im} u^{p-1} = \operatorname{Im} u \cap \ker u$, dimension 1 si $p \geq n-1$ ; Q6 $a \mapsto a \otimes x$ bijection (Riesz) ; Q7 $\operatorname{tr}(a \otimes x) = (a|x)$ ; Q8 $f_1^{(k)} = \sum_{i=0}^{k-1} u^i v u^{k-1-i}$ ; Q9 $f_1^{(p)} = 0$ car $(u+tv)^p = 0$ ; Q10 $\operatorname{tr}(f_1^{(k+1)}) = (k+1)\operatorname{tr}(u^k v)$ et lemme A $\operatorname{tr}(u^k v)=0$ (Q1 appliqué à $u+tv$) ; Q11 $f_1^{(p-1)}(y) \in K(V)$ (Vandermonde), $u\,f_1^{(p-1)}(y) = -v\,u^{p-1}(y)$, $v(x) \in u(K(V))$ ; Q12 lemme B ($K(V) \subset \operatorname{Vect}(x)$ puis $v(x)=0$) ; Q13–Q14 sous-espaces et $\dim V = \dim V_x + \dim Z + \dim \bar V$ (deux rangs) ; Q15 $Z = \{a \otimes x : a \in L\}$, $\dim L = \dim Z$, $x \in L^\perp$ (Q1+Q7) ; Q16 $u^k(x) \in L^\perp$ (lemme A + Q7) ; Q17 $\operatorname{Vect}(x) \cap V_x = \{0\}$ et $\dim V_x + \dim L \leq n-1$ ; Q18 $(\bar u)^k = \pi \circ u^k|_H$ (astuce $u(w)=u(\pi(w))$), $\bar V$ nilpotent ; Q19 $\dim V \leq \frac{n(n-1)}{2}$ ; Q20 égalités $L^\perp = \operatorname{Vect}(x) \oplus V_x$, $\dim \bar V = \frac{(n-1)(n-2)}{2}$ ; Q21 $p \geq n-1$ ($\bar V = \mathcal{N}_{B'}$ + Q3) et triangularisation stricte si $V_x = \{0\}$ (base $(x, B')$) ; Q22 $\operatorname{Im} v^{p-1} = \operatorname{Vect}(v^{q-1}(x)) \subset \operatorname{Vect}(x) \oplus V_x$ (Q5 + Q20) ; Q23 idem pour tout $v$ (Vandermonde sur $v + t v_0$) ; Q24 $K(V) \subset \operatorname{Vect}(x) + V_x$ puis lemme B, donc $V_x = \{0\}$, conclusion par Q21(b) : théorème de Gerstenhaber.

## Vérifications de forme

- En-tête exact `# Mines-Ponts MP — Maths 1 2020 · Corrigé` (brut) / `· Corrigé guidé` (guide), suivi de `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`, puis de `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ; 4 sections `## Partie …`.
- 24 questions `### Q1` à `### Q24`, chacune suivie de `#### Solution` (24/24 dans chaque fichier) ; dans le guidé, 42 blocs `> [!INDICATION]` (au moins un avant chaque solution), 10 `> [!METHODE]`, 7 `> [!PIEGE]`, plus des « Compléments de cours » après chaque partie.
- LaTeX : aucun `\begin{align}`, `\newcommand` ou TikZ ; une seule matrice, en `pmatrix` (exemple du bloc de Jordan, guidé Q3) ; blocs `$$…$$` par paires (62 dans le brut, 64 dans le guidé), une seule relation par ligne de bloc, aucun `\quad` ni virgule séparant des relations dans un bloc ; pas de caractères de contrôle (vérifié caractère par caractère) ; pas d'emoji.
- Ratio guidé/brut = 49 006 / 30 431 ≈ 1,61 ≥ 1,2.

## Questions non traitées

Aucune : les 24 questions figurant dans le texte extrait du sujet sont traitées, dans l'ordre. Le sujet ne comportant aucune figure, aucune question n'est restée sans réponse faute d'image ; les seuls points de vigilance sont les artefacts OCR listés ci-dessus, tous interprétés de façon cohérente avec le contexte mathématique.
