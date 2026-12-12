# Revue — Mines-Ponts MP Maths 1 2015 (mines-ponts_mp_maths-1_2015)

*Relecture du corrigé rédigé par IA, non officiel. Signalez toute erreur.*

## Périmètre et fichiers

Relecture des deux corrigés produits pour l'épreuve Mines-Ponts MP Mathématiques 1, session 2015 (première épreuve de mathématiques, 3 h, calculatrice interdite) :

- `corrige-brut_mines-ponts_mp_maths-1_2015.md` (21 147 octets, 328 lignes) ;
- `corrige-guide_mines-ponts_mp_maths-1_2015.md` (38 009 octets, 504 lignes) ;
- `revue_mines-ponts_mp_maths-1_2015.md` (le présent fichier).

Exactement trois fichiers écrits dans `data/generated/corriges/_lot/mines-ponts_mp_maths-1_2015/` ; **pas de `meta.json`** (consigne explicite de la tâche). Le guidé fait 38 009 / 21 147 ≈ 1,80 fois le brut (≥ 1,2 requis).

## Source et limites

Le sujet a été lu **en entier** dans `data/sources/annales/mines-ponts_mp_maths-1_2015/sujet.txt` (extraction texte du PDF, 5 pages) : problème unique « Opérateur de Volterra et équations différentielles » en 4 parties (A, B, C, D) et **16 questions** (Q1–Q16). **Aucune figure** n'est présente dans ce sujet : aucune question n'est appuyée sur une image illisible, rien n'a été inventé. Seuls des artefacts de l'extraction OCR sont à interpréter (table ci-dessous) ; les 16 questions du texte extrait sont traitées, dans l'ordre du sujet.

### Artefacts de l'extraction interprétés

| Extrait brut (sujet.txt) | Lecture retenue | Justification |
|---|---|---|
| `π2`, `π³` (ex. « [0, π2 ] », « Z π³/2 ») | $\pi/2$ | exposant parasite de l'OCR |
| `〈f ,g〉` | $\langle f,g\rangle$ | chevrons perdus |
| Q4 : `1` flottant au-dessus de `λ = (2n+1) 2` | $\lambda = \frac{1}{(2n+1)^2}$ | barre de fraction perdue ; confirmé par Q13 ($\langle V^*V(f),\phi_n\rangle = \frac{1}{(2n+1)^2}\langle f,\phi_n\rangle$) et par le calcul direct de Q4 |
| Q11 : `π` flottant au-dessus du `2` en tête de formule | membre gauche $\frac{\pi}{2}-\max(x,t)$ | vérifié par points tests et recoupement (voir ci-dessous) |
| Q12 : `Z π³/2 … − max(x,t) f(t) dt / 0 2` | $\int_0^{\pi/2}\left(\frac{\pi}{2}-\max(x,t)\right)f(t)\,dt$ | Fubini sur $\{x\le s\le\pi/2,\ 0\le t\le s\}$ |
| `p2π cos (2n + 1)t` | $\phi_n(t) = \frac{2}{\pi}\cos((2n+1)t)$ | barre de fraction perdue ; la normalisation $\|\phi_n\|=1$ la confirme |
| `Zn = n` | $Z_n = S_n/n$ | « S » perdu ; $Z_n$ prend les valeurs $k/n$ (Q6) |
| `Ã ! … 0ÉkÉn … k n … Êα` | $\sum_{0\le k\le n,\ |k/n-x|\ge\alpha}\binom{n}{k}x^k(1-x)^{n-k}$ | symboles de somme, intervalle, binôme, ≥ |
| `¡ … ¢` | parenthèses | artefact OCR |
| Q14 : `³ λ ´` et `1− (2n+1)²` | $\left(1-\frac{\lambda}{(2n+1)^2}\right)\langle g,\phi_n\rangle = \frac{1}{(2n+1)^2}\langle h,\phi_n\rangle$ | crochet et fraction perdus |

## Erreurs trouvées à la relecture et corrections apportées

| Question / zone | Nature | Gravité | Correction |
|---|---|---|---|
| Q5, Q9 (brut et guidé) | un bloc `$$…$$` contenait deux relations sur une même ligne (loi binomiale « i.e. » pmf ; espérance et variance séparées par `\qquad` ; $\alpha_0$ et $\alpha_n$ séparés par une virgule) | mineure (forme, règle « une relation par ligne de bloc ») | éclaté en blocs `$$…$$` distincts, une relation par bloc (6 lignes corrigées au total) |
| Toutes | relecture mathématique des résultats (voir ci-dessous) | — | aucune erreur mathématique trouvée |

## Revérification mathématique (résultats finaux revus question par question)

- Q1 : Fubini sur le triangle $0\le t\le x\le \pi/2$ ; $\langle V(f),g\rangle = \langle f,V^*(g)\rangle$. OK.
- Q2 : $\langle V^*V(f),g\rangle = \langle V(f),V(g)\rangle$ (symétrie) ; $\langle V^*V(f),f\rangle = \lVert V(f)\rVert^2 > 0$ si $f\neq 0$ ; $\lambda\lVert f_\lambda\rVert^2 > 0$ donc $\lambda > 0$. OK.
- Q3 : $(V^*V(u))' = -V(u)$, $(V^*V(u))'' = -u$ ; $f_\lambda = \frac{1}{\lambda}V^*V(f_\lambda)$ est $C^2$, $f_\lambda'' + \frac{1}{\lambda}f_\lambda = 0$, $f_\lambda(\pi/2) = 0$, $f_\lambda'(0) = 0$. OK.
- Q4 : $\omega = 2n+1$, $\lambda = \frac{1}{(2n+1)^2}$ ; réciproque par calcul direct $V^*V(\cos((2n+1)\cdot)) = \frac{1}{(2n+1)^2}\cos((2n+1)\cdot)$. OK.
- Q5 : $S_n\sim\mathcal{B}(n,x)$, $\mathbb{E}[S_n] = nx$, $\operatorname{Var}(S_n) = nx(1-x)$. OK.
- Q6 : Bienaymé-Tchebychev sur $S_n/n$ + $x(1-x)\le\frac14$ ⇒ borne $\frac{1}{4n\alpha^2}$. OK.
- Q7 : identité par $(x+1-x)^n = 1$ ; découpage continuité uniforme (Heine) / Q6 ; borne indépendante de $x$ ⇒ convergence uniforme des $B_n(f)$. OK.
- Q8 : récurrence avec $2\cos a\cos b = \cos(a+b)+\cos(a-b)$ ; $p(\cos t)\in F_n$. OK.
- Q9 : $\langle c_n,c_m\rangle_G = 0$ ($n\neq m$), $\pi$ ($n=m=0$), $\frac{\pi}{2}$ ($n=m\ge1$) ; $\alpha_0 = \frac{1}{\sqrt{\pi}}$, $\alpha_n = \sqrt{\frac{2}{\pi}}$ ; totalité via $h(u) = f(\arccos u)$ + Weierstrass sur $[-1,1]$. OK.
- Q10 : Parseval (famille totale) + Pythagore ⇒ $\lVert f-P_{F_n}(f)\rVert_G^2 = \sum_{k>n}\langle f,e_k\rangle_G^2\to0$ ; limite uniforme ⇒ limite $L^2$ ⇒ unicité ⇒ $g=f$ (continuité). OK.
- Q11 : coordonnées nulles en rang pair (antisymétrie $g_x(\pi-t)=-g_x(t)$) ; rang impair : $\frac{4\cos((2m+1)x)}{\pi(2m+1)^2}-\frac{2(-1)^m}{2m+1}$ ; identité $\frac{\pi}{2}-\max(x,t) = \frac{4}{\pi}\sum_m\frac{\cos((2m+1)x)\cos((2m+1)t)}{(2m+1)^2}$ par Dirichlet + série en créneau. **Points tests** : en $x=t=0$, $\frac{4}{\pi}\sum_n\frac{1}{(2n+1)^2} = \frac{4}{\pi}\cdot\frac{\pi^2}{8} = \frac{\pi}{2}$ = membre gauche ; en $x=\pi/2$, les deux membres sont nuls ; par la série classique $\sum_n\frac{\cos((2n+1)\theta)}{(2n+1)^2} = \frac{\pi^2}{8}-\frac{\pi|\theta|}{4}$ ($|\theta|\le\pi$) et la formule de duplication, on retrouve exactement $\frac{\pi}{2}-\max(x,t)$. OK.
- Q12 : Fubini ⇒ $V^*V(f)(x) = \int_0^{\pi/2}(\frac{\pi}{2}-\max(x,t))f(t)\,dt$ ; substitution de Q11 (convergence normale uniforme en $x$) ; $a_n(f) = \frac{4}{\pi(2n+1)^2}\int_0^{\pi/2}f(t)\cos((2n+1)t)\,dt$. OK.
- Q13 : $(\phi_n)$ orthonormée ($\int_0^{\pi/2}\cos((2n+1)t)\cos((2m+1)t)\,dt = \frac{\pi}{4}\delta_{nm}$) ; $V^*V(\phi_n) = \frac{1}{(2n+1)^2}\phi_n$ (Q4) ; symétrie (Q2). OK.
- Q14 : $V^*V(g'') = -g$ grâce à $g'(0)=0$, $g(\pi/2)=0$ ; équivalence dans les deux sens ; $\left(1-\frac{\lambda}{(2n+1)^2}\right)\langle g,\phi_n\rangle = \frac{1}{(2n+1)^2}\langle h,\phi_n\rangle$ ; totalité de $(\phi_n)$ par prolongement antisymétrique + Q9 ; $g = \sum_n\langle g,\phi_n\rangle\phi_n$. OK.
- Q15 : $|(2n+1)^2-\lambda|\ge\frac12(2n+1)^2$ pour $n$ grand ; Cauchy-Schwarz + Bessel ⇒ convergence normale dans $(E,\lVert\cdot\rVert_\infty)$ (Banach) ; coefficients de la somme ; annulation de tous les coefficients de $g-\lambda V^*V(g)-V^*V(h)$ ⇒ égalité par totalité ⇒ Q14. OK.
- Q16 : au rang $p$ : $0\cdot\langle g,\phi_p\rangle = \frac{1}{(2p+1)^2}\langle h,\phi_p\rangle$ ; si $\langle h,\phi_p\rangle = 0$ : infinité de solutions $g_c = \sum_{n\neq p}\frac{\langle h,\phi_n\rangle}{(2n+1)^2-(2p+1)^2}\phi_n + c\phi_p$ (convergence normale car $|(2n+1)^2-(2p+1)^2|\ge 4(n+p+1)$ pour $n\neq p$) ; si $\langle h,\phi_p\rangle\neq0$ : aucune solution. OK.

## Vérifications de forme

- En-tête exact `# Mines-Ponts MP — Maths 1 2015 · Corrigé` (brut) / `· Corrigé guidé` (guide), suivi de `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`, puis de `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ; 4 sections `## Partie A` à `## Partie D`.
- 16 questions `### Q1` à `### Q16`, chacune suivie de `#### Solution` (16/16 dans chaque fichier) ; dans le guidé, 35 blocs `> [!INDICATION]` (au moins un avant chaque solution), 7 `> [!METHODE]`, 5 `> [!PIEGE]`, plus des « Compléments de cours » après chaque partie.
- LaTeX : aucun `\begin{align}`, `\newcommand` ou TikZ ; aucune matrice (le `pmatrix` n'a donc pas été nécessaire) ; blocs `$$…$$` par paires, une seule relation par bloc (pas de virgule ni `\quad` séparant des relations dans un bloc) ; pas de caractères de contrôle ; pas d'emoji.
- Ratio guidé/brut = 38 009 / 21 147 ≈ 1,80 ≥ 1,2.

## Questions non traitées

Aucune : les 16 questions figurant dans le texte extrait du sujet sont traitées, dans l'ordre. Le sujet ne comportant aucune figure, aucune question n'est restée sans réponse faute d'image ; les seuls points de vigilance sont les artefacts OCR listés ci-dessus, tous interprétés de façon cohérente avec le contexte mathématique et recoupés entre eux (Q4 vs Q13 pour $\lambda = \frac{1}{(2n+1)^2}$ ; Q11 vérifiée en des points tests et par la série trigonométrique classique).
