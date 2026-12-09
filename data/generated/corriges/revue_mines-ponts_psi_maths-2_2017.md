# Revue — Mines-Ponts PSI — Maths 2 2017

**Source et couverture.** Le sujet fourni est une extraction de texte (6 pages, 6 parties A–F, 22 questions Q1–Q22) ; il ne comporte aucune figure. Les 22 questions ont été traitées, dans la numérotation exacte du sujet, dans le brut et dans le guidé (chaque question avec sa section `#### Solution`, précédée d'au moins une indication dans le guidé). Aucun rapport de jury ni aucune copie source distincte de l'énoncé n'ont été fournis.

**Artefacts d'extraction restitués.** L'extraction contient des symboles OCR dégradés à la place des opérateurs usuels ; les formules concernées ont été restituées dans leur lecture standard, unique cohérente avec le reste de l'énoncé :

- « E = F ü G » → $E = F \oplus G$ ; « u(F) µ G » → $u(F) \subset G$ ; « œ » → $\in$ ; « Ï ¶ u ¶ Ï≠1 » → $\varphi \circ u \circ \varphi^{-1}$ avec ≠ lu comme $-$ ; « Ø » → $\geq$ ; « € » → $\cup$ ; « · » → multiplication ;
- « ” » et « ⁄ » → $\lambda$ ; « µ » → $\mu$ ;
- Q4–Q5 : les blocs de $M$ et $D$ ont été lus comme $M = \begin{pmatrix} 0_n & A \\ B & 0_p \end{pmatrix}$ avec $A \in M_{n,p}(\mathbb{C})$, $B \in M_{p,n}(\mathbb{C})$ et $D = \operatorname{diag}(I_n, -I_p)$, seule paire cohérente avec la conclusion demandée $DMD^{-1} = -M$ (les indices de l'extraction sont incohérents entre eux ; la lecture retenue est celle qui rend le calcul de Q5 exact) ;
- Q11 : « Ker(v k ) ... kœN » → la suite $(\operatorname{Ker} v^k)_{k\in\mathbb{N}}$ est croissante ;
- Q12 : « ∀k Ø p » → $\forall k \geq p$ ;
- Q20 : « valeurs propres de φ parmi λ et −λ » → parmi $\nu$ et $-\nu$ avec $\nu^2 = \lambda$, où $\lambda$ désigne l'unique valeur propre de $\varphi^2$.

Gravité : mineure (lecture standard, aucune ambiguïté réelle ; aucun résultat du corrigé ne dépend d'une autre interprétation). **Aucune figure illisible** : le sujet ne contient que du texte, donc aucune donnée chiffrée ou graphique n'a été inventée.

**Vérifications ponctuelles.**

- Q1 : $\operatorname{tr}(-u) = \operatorname{tr}(\varphi u \varphi^{-1}) = \operatorname{tr}(u)$ par invariance de la trace, d'où $\operatorname{tr} u = 0$. Cohérent.
- Q2 : Cayley–Hamilton en dimension 2 : $u^2 - (tr u)u + \det(u)I = 0$ ; avec $tr u = 0$ et $\lambda^2 = -\det u$ : $u^2 = \lambda^2 I$. $\chi_u(X) = X^2 - \lambda^2 = (X-\lambda)(X+\lambda)$ ; $\det u \neq 0$ donne $\lambda \neq 0$, donc deux sous-espaces propres de dimension 1. Cohérent.
- Q3 : $e_1 + e_2$ et $e_1 - e_2$ forment une base (déterminant $-2 \neq 0$) ; $u(e_1+e_2) = \lambda e_1 - \lambda e_2$ non colinéaire à $e_1+e_2$ car $\lambda \neq 0$ ; avec $F = \operatorname{Vect}(e_1+e_2)$, $G = u(F)$ : $E = F \oplus G$, $u(G) = u^2(F) = \lambda^2 F \subset F$. Échangeur. Cohérent.
- Q4 : $M^2 = \begin{pmatrix} AB & 0 \\ 0 & BA \end{pmatrix}$ ; $M = M_1 + M_2$ avec $M_1^2 = M_2^2 = 0$, vérifié par blocs. Cohérent.
- Q5 : $D^2 = I$ donc $D^{-1} = D$ ; $DMD^{-1} = \begin{pmatrix} 0 & -A \\ -B & 0 \end{pmatrix} = -M$. Cohérent.
- Q6–Q7 : matrice antidiagonale par blocs dans la base adaptée ; Q4–Q5 transportées par l'isomorphisme de coordonnées ; cas $F = \{0\}$ ou $G = \{0\}$ ⇒ $u = 0$, (C2) et (C3) triviales. Cohérent.
- Q8–Q10 : $\operatorname{Im} f \subset \operatorname{Ker} f$ et $\dim \operatorname{Ker} f \geq \frac{\dim E}{2}$ (rang) ; $x = u(u^{-1}x) = a(u^{-1}x) + b(u^{-1}x) \in \operatorname{Ker} a + \operatorname{Ker} b$ ; $\operatorname{Ker} a \cap \operatorname{Ker} b = \{0\}$ car $u$ injectif ; donc $E = \operatorname{Ker} a \oplus \operatorname{Ker} b$, chaque dimension vaut $\frac{\dim E}{2}$, d'où $\operatorname{Ker} a = \operatorname{Im} a$ et $\operatorname{Ker} b = \operatorname{Im} b$ ; $u(F) = b(F) \subset G$, $u(G) = a(G) \subset F$. Chaîne cohérente.
- Q11–Q12 : croissance des $\operatorname{Ker} v^k$ ; stabilisation par les dimensions majorées ; propagation de $\operatorname{Ker} v^k = \operatorname{Ker} v^{k+1}$ à $k+2$ ; union égale à $\operatorname{Ker} v^p$ ; $p$ pair en prenant $p+1$ si besoin. Cohérent.
- Q13 : $\operatorname{Ker} v^{2p} = \operatorname{Ker} v^p$ (car $2p \geq p$) ; rang ⇒ $\operatorname{Im} v^{2p} = \operatorname{Im} v^p$ ⇒ $v^p$ bijectif sur $\operatorname{Im} v^p$ ; décomposition $E = \operatorname{Ker} v^{2p} \oplus \operatorname{Im} v^p$ (intersection nulle : $z = v^p x \in \operatorname{Ker} v^{2p}$ ⇒ $x \in \operatorname{Ker} v^p$ ⇒ $z = 0$) ; stabilité par $f$. Cohérent.
- Q14 : sur $\operatorname{Im} v^p$, $v$ injectif ⇒ $\lambda \notin \operatorname{Sp}(f|_{\operatorname{Im} v^p})$ ; sur $E_\lambda \neq \{0\}$, $v$ nilpotent ⇒ $\operatorname{Sp}(v|_{E_\lambda}) = \{0\}$ ⇒ $\operatorname{Sp}(f|_{E_\lambda}) = \{\lambda\}$. Cohérent.
- Q15 : $\chi_{f|_{\operatorname{Im} v^p}} = (X-\mu)^q$ ($\lambda$ exclue par Q14, hypothèse sur $\mu$) ; Cayley–Hamilton ⇒ $\operatorname{Im} v^p \subset \operatorname{Ker}(f-\mu I)^q \subset E_\mu(f)$ ; avec Q13, $E = E_\lambda(f) \oplus E_\mu(f)$. Cohérent.
- Q16 : $u^2 = ab + ba$ ; $a u^2 = aba = u^2 a$ (car $a^2 = 0$), de même pour $b$. Cohérent.
- Q17 : $p$ pair ⇒ $u^p = (u^2)^{p/2}$ commute avec $a, b$ ⇒ $G = \operatorname{Im} u^p$ stable ; $a_G^2 = (a^2)_G = 0$, $b_G^2 = 0$. Cohérent.
- Q18 : $u^p$ bijectif sur $G$ (Q13, $\lambda = 0$) ⇒ $u|_G$ automorphisme de $G$ ⇒ Q10 applicable à $u_G = a_G + b_G$ ; sur $E_0(u)$, $u$ nilpotent ⇒ échangeur (théorème admis) ; $E = E_0(u) \oplus G$ (Q13) ; recollement $F = F_1 \oplus G_1$, $H = F_2 \oplus G_2$. Cohérent.
- Q19 : $\varphi u = -u\varphi$ ⇒ $\varphi^2 u = \varphi(-u\varphi) = -(\varphi u)\varphi = u\varphi^2$. Cohérent.
- Q20 : $u$ commute avec $\varphi^2$ ⇒ les $E_\lambda(\varphi^2)$ sont stables par $u$ ; décomposition primaire ; $\varphi$ les stabilise aussi et $-u = \varphi u \varphi^{-1}$ s'y restreint ⇒ chaque induit vérifie (C3) ; indécomposabilité ⇒ une seule valeur propre $\lambda$ pour $\varphi^2$, avec $\lambda \neq 0$ ($\varphi^2$ inversible) ; $\operatorname{Sp}(\varphi) \subset \{\pm\nu\}$, $\nu^2 = \lambda$. Cohérent.
- Q21 : Q15 avec $f = \varphi$, $\lambda = \nu$, $\mu = -\nu$ ⇒ $E = E_\nu(\varphi) \oplus E_{-\nu}(\varphi)$ ; $(\varphi+\nu I)u = -u(\varphi-\nu I)$ ⇒ $u(E_\nu(\varphi)) \subset E_{-\nu}(\varphi)$ et réciproquement ; $u$ échangeur (si un facteur est nul, $u = 0$). Cohérent.
- Q22 : récurrence sur $\dim E$ ; cas indécomposable = Q21 ; sinon décomposition selon la définition de l'indécomposabilité, hypothèse de récurrence sur chaque morceau (dimensions $< n$), recollement $(F_1\oplus G_1) \oplus (F_2\oplus G_2)$. Cohérent.

Aucun résultat ne dépend d'une donnée manquante ; aucune valeur numérique n'a été inventée (le sujet ne contient ni figure ni application numérique). La cohérence globale est assurée : B donne (C1) ⇒ (C2), (C3) ; C+E donnent (C2) ⇒ (C1) ; F donne (C3) ⇒ (C1), d'où l'équivalence (C1) ⇔ (C2) ⇔ (C3).

**Forme.** En-têtes conformes (`· Corrigé` / `· Corrigé guidé`), avertissement et signature présents dans les deux fichiers ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; numérotation `### Q1`…`### Q22` avec `#### Solution` dans les deux corrigés ; indications `> [!INDICATION]` avant chaque solution du guidé, graduées et sans le résultat ; rappels de cours (« Compléments de cours ») à chaque partie du guidé ; taille du guidé ≈ 2,0 fois celle du brut (41,4 ko contre 20,7 ko, règle ≥ 1,2× respectée) ; LaTeX limité à KaTeX (`pmatrix` pour les matrices, `\boxed`, pas de `\begin{align}`, `\newcommand` ni TikZ) ; une seule relation par ligne de bloc `$$…$$` ; aucun caractère de contrôle ; trois fichiers exactement, pas de `meta.json`.

- erreurs_majeures : 0
- erreurs_mineures : 1 (artefacts d'extraction OCR restitués : symboles ⊕, ⊂, ∈, φ, ∘, −, λ, μ, ≥, ∪ et lecture des blocs de M et D)
- questions_non_traitees_source : 0
