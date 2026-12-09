# Revue du corrigé — HEC Option générale, Mathématiques I 1984

**Périmètre.** Le sujet `data/sources/annales/hec_option-generale_mathematiques-i_1984/sujet.txt` est lu en entier (113 lignes) : en-tête CCIP/HEC-ESCP-ESL, consignes (rédaction, encadrés, calculatrice interdite), Partie I (4 questions, la Q3 en (a),(b)) et Partie II (5 questions, la Q5 en (a),(b),(c)). Trois fichiers écrits dans le lot, aucune méta produite (hors consigne de ce lot).

**Couverture.** Les 9 questions du sujet sont traitées dans le brut et dans le guidé, dans la numérotation exacte du sujet (numérotation reprise à 1 à chaque partie) : I.1–I.4, II.1–II.5, les sous-questions (a)/(b)/(c) étant traitées à l'intérieur de leur question. Aucune question sautée ; aucune question inventée.

**Limites de lecture et reconstructions (extraction OCR dégradée).**

- Partie I, définitions : « fn(t) = (1 − t/n)^n » ; « gn(t) = e −t … (1 − t/n)^n » — le signe « − » entre les deux termes et l'exposant n final sont perdus dans l'extraction ; retenu $g_n(t)=e^{-t}-(1-\frac tn)^n$. « hn(t) = et gn0(t) » = $h_n(t)=e^t g_n'(t)$ (« gn0 » = $g_n'$). Cette lecture est la seule cohérente avec l'ensemble des questions : avec $g_n=e^{-t}-f_n$, on a $h_n=e^t(1-\frac tn)^{n-1}-1$, qui s'annule une unique fois sur $]0,n[$ (I.1 : maximum unique $x_n$ de $g_n$), et I.3.b n'a de sens que si $g_n=e^{-t}-f_n$, car $0\le e^{-t}-f_n\le e^{-t}$ via $1-u\le e^{-u}$ donne exactement l'encadrement demandé. Toute autre lecture (par ex. $g_n=e^{-t}(1-\frac tn)^n$) contredit I.2 ($g_n(0)=1>\frac{1}{ne}$).
- Le symbole de la fonction intégrale de I.3.a est perdu (« (x) = ∫_0^{+∞} e^{-t} t^{x-1} dt ») : il s'agit classiquement de la fonction Gamma ; retenu $\Gamma(x)$.
- Partie II, paramètre perdu (« Soit ___ un nombre réel strictement positif. On pose : P1( ) = 1 et ∀n ≥ 2, Pn( ) = (α+1)(2α+1)···[(n−1)α+1] ») : noté $\alpha$, cohérent avec $J_n(\alpha)=\int_0^1(1-t^\alpha)^n dt$.
- Récurrence de II.1 lue « (1+nα) J_n(α) = nα J_{n−1}(α) » (les α sont perdus dans l'extraction) ; confirmée par le calcul direct (intégration par parties) : $(1+n\alpha)J_n=n\alpha J_{n-1}$.
- Caractères perdus : « 6 » = ≤, « 8n > 2 » = ∀n ≥ 2, « e t » = $e^{-t}$, « e t2 » = $e^{-t^2}$, « : : : » = points de suspension. Formule de Stirling lue $n!\sim(\frac ne)^n\sqrt{2\pi n}$.
- II.5.b : « relation entre Γ(x), Γ(x/2) et Γ((x+1)/2) » ; la relation obtenue est la formule de duplication de Legendre $\Gamma(x)=\frac{2^{x-1}}{\sqrt\pi}\Gamma(\frac x2)\Gamma(\frac{x+1}{2})$, cohérente avec II.5.c ($\Gamma(\frac12)=\sqrt\pi$, intégrale de Gauss $\frac{\sqrt\pi}{2}$).
- Le sujet ne comporte aucune figure ; les « 1/?? » et « \f » du texte source sont des marques de pagination, pas des schémas. Rien n'a été inventé au-delà des reconstructions ci-dessus, forcées par la cohérence interne.

**Vérifications mathématiques (recalculées à la relecture).**

- I.1 : $h_n'(t)=\frac{e^t}{n}(1-\frac tn)^{n-2}(1-t)$ ; $h_n(0)=0$, $h_n(1)=e(1-\frac1n)^{n-1}-1>0$ car $(1+\frac1m)^m<e$, $h_n(n)=-1$ ; unicité de $x_n\in\,]1,n[$ pour $n\ge2$ ; cas $n=1$ traité à part ($x_1=1$, $h_1=e^t-1$).
- I.2 : $h_n(x_n)=0 \Rightarrow g_n(x_n)=\frac{x_n}{n}e^{-x_n}\le\frac{1}{ne}$ (max de $ue^{-u}$ en 1) ; cas $n=1$ : $g_1(1)=e^{-1}=\frac{1}{ne}$, égalité.
- I.3.b : $0\le\Gamma(x)-I_n(x)\le\int_0^c g_n t^{x-1}dt+\int_c^{+\infty}e^{-t}t^{x-1}dt$ par découpage $[0,n]=[0,c]\cup[c,n]$ et $g_n\le e^{-t}$ ; l'hypothèse $n>c$ assure $[0,c]\subset[0,n]$.
- I.4 : argument en $\frac{\varepsilon}{2}$ avec la majoration uniforme $g_n\le\frac{1}{ne}$ sur $[0,c]$ et $\int_0^c g_n t^{x-1}dt\le\frac{c^x}{nex}$.
- II.1–II.2 : $(1+n\alpha)J_n=n\alpha J_{n-1}$, $J_n(\alpha)=\frac{\alpha^n n!}{(1+n\alpha)P_n(\alpha)}$ ; test $\alpha=1,n=1$ : $J_1(1)=\frac12=\int_0^1(1-t)dt$.
- II.3 : $I_n(x)=\frac{n^x}{x}J_n(\frac1x)$ ; $J_n(\alpha)\sim\Gamma(1+\frac1\alpha)n^{-1/\alpha}$ ; $P_n(\alpha)\sim\frac{\sqrt{2\pi}\alpha^{n-1}}{\Gamma(1+1/\alpha)}\frac{n^{n+1/\alpha-1/2}}{e^n}$ ; test $\alpha=1$ redonne Stirling $n!\sim(\frac ne)^n\sqrt{2\pi n}$.
- II.4 : $Q_n(p,x)=x^nP_n(\frac px)$ ; test $p=x=1$ : $Q_n(1,1)=n!$.
- II.5.a : identité de produits vérifiée terme à terme ($x$ à $x+2n-1$). II.5.b : $Q_n(p,x)=\frac{p^{n+1}n!n^{x/p}}{(x+np)I_n(x/p)}$, passage à la limite avec $\frac{(2n)!}{(n!)^2}\sim\frac{4^n}{\sqrt{\pi n}}$ : on retrouve Legendre. II.5.c : $x=1$ donne $\Gamma(\frac12)=\sqrt\pi$ ; $u=t^2$ donne $\int_0^{+\infty}e^{-t^2}dt=\frac12\Gamma(\frac12)=\frac{\sqrt\pi}{2}$.

**Erreurs trouvées et corrections.** Aucune erreur mathématique majeure. Corrections de forme apportées à la relecture : blocs `$$` à une seule relation par ligne (chaînes d'égalités coupées en blocs séparés), aucun `\begin{align}`, `\newcommand` ou TikZ, en-têtes et signature conformes à la doctrine, sections « Présentation du sujet » et « Bilan » présentes dans le brut et le guidé, `### Q<n>` puis `#### Solution` pour chaque question, `> [!INDICATION]` avant chaque solution du guidé (indications sans le résultat), rappels de cours par partie, taille du guidé ≈ 1,74 × celle du brut (≥ 1,2 requis), aucun caractère de contrôle.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
