# Revue — CCINP PC — Maths 2016

Les 19 questions du sujet (PCMA002, session 2016) sont traitées dans les deux versions, dans la numérotation du sujet (Q1–Q19, sous-questions a–f traitées à l'intérieur de chaque solution). Aucune question ne dépend d'une figure ou d'une annexe : la seule « figure » demandée (3.d, tracé de la courbe, de T et de trois segments) est décrite en texte et en bloc `text`, la source étant un extrait de texte brut sans image lisible. Aucun rapport de jury ni aucune copie source distincte n'ont été fournis.

**Vérifications effectuées :**

- Cohérence interne des résultats : Q1.c redonne bien les coordonnées de 1.b ; 3.c cohérent avec 3.b ; Q6–Q7 : la matrice $A_n$ redonne bien $B_n(X^2) = X^2 + X(1-X)/n$ ; Q9.d–9.f : $(1-1/n)^n \to e^{-1}$ et $A_n^m = QD_n^mQ^{-1}$ ; Q13.c : $S_n(f) = \int_0^1 B_n(f)$ ; Q19.c : $S(1) = 1 = 1/t$ en $t=1$, cohérent avec Q18.
- Toutes les formules LaTeX sont en KaTeX (aucun environnement ou macro LaTeX hors KaTeX, aucun schéma vectoriel externe) ; matrices en `pmatrix` ; une seule relation par bloc `$$…$$` ; pas de caractère de contrôle.
- Le guidé fait 1,74 fois la taille du brut (44 956 octets contre 25 786), avec au moins une `> [!INDICATION]` avant chaque `#### Solution`.

**Précisions d'interprétation et points contrôlés (passages partiellement illisibles de la source texte) :**

- **Q5.c–5.d.** La ligne donnant $E(\bar T_r^2)$ et la troisième identité de 5.d sont partiellement illisibles dans l'extraction. On a retenu les énoncés mathématiques cohérents avec le reste du sujet : $E(\bar T_r^2) = \frac{t(1-t)}{r} + t^2 = \frac{t}{r} + \frac{r-1}{r}t^2$, d'où $\sum_{k=0}^r (k/r)^2 p_{k,r}(t) = t^2 + \frac{t(1-t)}{r}$. Aucune autre lecture n'est compatible avec 5.c.
- **Q9.e.** L'énoncé de la limite est partiellement illisible (exposant/indice de limite). Lecture retenue : pour $n \geq 2$ fixé, $\lim_{m\to+\infty} A_n^m = H$ (car $|1-1/n|<1$). La lecture alternative (exposant $m$ fixé, $n \to +\infty$, ce qui donnerait $I_3$) est indiquée en remarque dans la solution, présente dans les deux versions.
- **Q11.c.** La constante sous la racine de l'énoncé est illisible (le texte extrait montre « 2n »). On a démontré la borne $\frac{M_f}{2\sqrt n}$ (issue de $t(1-t) \leq 1/4$), qui entraîne a fortiori toute borne de la forme $\sqrt{M_f^2/(2n)}$ ; la chaîne complète $M_f\sqrt{t(1-t)/n}$ est donnée, donc aucune valeur de la constante ne change la méthode ni la conclusion 11.d.
- **Q13.a.** L'énoncé extrait annonce $a \in \mathbb{N}$, mais la formule n'a de sens que pour $a \geq 1$ (sinon le membre de droite contient $x^{-1}$ en 0) ; la solution précise $a \geq 1$, $b \geq 0$, ce qui est le cas utile en 13.b ($k \geq 0$, et pour $k = 0$ l'intégrale vaut directement $\frac{1}{n+1}$).
- **Q3.d.** La source ne contient aucune figure : le tracé est décrit en texte précis (équation de la parabole, sommets de T, trois segments tangents d'équations explicites) et en bloc `text` ; rien n'a été inventé.

**Points contrôlés sans difficulté particulière :**

- **Q4.a.** Le degré de $\phi_n(P)$ est bien $\leq n$ grâce à la compensation du terme en $X^{n+1}$ (écriture $X^j(j+(n-j)X)$).
- **Q4.d.** $B_n$ bijective : $B_n(P)=0$ ⇒ $P(k/n)=0$ pour tout $k$ (car $F$ est une base) ⇒ $P=0$ ; $\phi_n$ non bijective car $p_{0,n} \neq 0$ est dans le noyau.
- **Q8.** $H^2 = H$ (projecteur) ; $a=0$, $b=-1$ donnent $HQ = QD$.
- **Q15.** L'hypothèse $a+b \leq c-2$ assure la convergence en $+\infty$ (exposant $\leq -2$) et la domination en 15.b ; le changement de variable $u = t/(1-t)$ donne des intégrales bêta licites ($c-a-2 \geq b \geq 0$, $c-a-b-2 \geq 0$).
- **Q19.d.** $k$ étant fixé, $\sup_{[0,1]} f_n = f_n(k/n) \to \frac{k^k e^{-k}}{k!} \neq 0$ : pas de convergence normale ; la discontinuité de $S$ en 0 ($S(t) = 1/t$) le confirme.

**Compteurs :**

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0
