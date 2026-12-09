# Revue — HEC Option générale — Mathématiques I 1985

**Périmètre.** Les 12 questions du sujet (I.1(a)–(b), I.2, I.3, II.1 à II.5, III.1 à III.4) sont traitées, dans l'ordre, dans les deux versions (brut et guidé). Aucune question ne dépend d'une figure ou d'une annexe.

**Lecture des notations dégradées (extraction texte du sujet).** Plusieurs glyphes ont disparu dans `sujet.txt` ; les choix de lecture suivants ont été faits, sans rien inventer :

- les valeurs des conditions aux limites `f(0) = ; f(1) = ;` ont perdu leurs glyphes ; elles sont notées $\alpha$ et $\beta$. Toutes les méthodes et toutes les constantes ($h^2/8$, $h^4/12$, $h^2/24$, $(n+1)^2/2$) en sont indépendantes ; seules les données de bord $b'_1 = h^2b(t_1)+\alpha$ et $b'_n = h^2b(t_n)+\beta$ de III.3 les contiennent.
- le signe entre $f''$ et $a f$ dans l'équation différentielle a été perdu ; on a lu $f'' + a f = b$, cohérent avec la relation (2) telle qu'imprimée et avec $a(t) > 0$, qui donne $a_k = 2 + h^2 a(t_k) > 2$ (hypothèse exigée par la partie II). Le signe opposé ne changerait que le signe du terme en $b$ au second membre du système discret.
- les signes « − » de la sous-diagonale du système (1) ont été perdus ; la structure tridiagonale standard $-u_{k-1} + a_k u_k - u_{k+1} = b_k$ est la seule cohérente avec $a_k > 2$, avec la récurrence $c_{k+1} = 1/(a_{k+1} - c_k)$ et avec la positivité de II.3.
- le résidu de (2), lu « "k », est noté $\varepsilon_k$ ; le « h » de I.3 (sup des écarts nodaux) est noté $\varepsilon$.

**Contrôles effectués (recalculs indépendants).**

- I.1(a) : $G'(t) = \frac{1}{(t-\xi)^2}\int_\xi^t (s-\xi)g''(s)\,\mathrm{d}s$ retrouvé par Taylor intégral ; $\int_\xi^t |s-\xi|\,\mathrm{d}s = (t-\xi)^2/2$, d'où $|G'| \le M_2(g)/2$ ; continuité de $G'$ en $\xi$ et $G'(\xi) = g''(\xi)/2$.
- I.1(b) : accroissements finis sur $G$ entre $t$ et $\eta$ avec $G(\eta)=0$ ; I.2 : max de $|(t-t_k)(t-t_{k+1})|$ égal à $h^2/4$ au milieu du segment, d'où $h^2/8$.
- II.1 : $c_k \in \,]0,1]$ par récurrence ($a_{k+1} - c_k > 1$). II.2 : équivalence (1) ⇔ (T) vérifiée dans les deux sens, cas $k=1$ compris. II.4 : $d_k \le k$ par récurrence, puis $u_k \le \sum_{j=1}^n j = n(n+1)/2 \le (n+1)^2/2$. II.5 : encadrement $-Bw \le u \le Bw$ par positivité appliquée à $b+B$ et $B-b$.
- III.1 : $F'''(x) = \int_{t-x}^{t+x} f^{(4)}$, $|F'''| \le 2|x|M_4$ ; $\int_0^x (x-s)^2 s\,\mathrm{d}s = x^4/12$ (changement $s = xu$) ; parité de $F$. III.4 : $(n+1)^2 h^4 / 24 = h^2/24$ car $(n+1)h = 1$ ; constante finale $A = M_2(f)/8 + M_4(f)/24$ conforme à l'énoncé.

Aucune incertitude résiduelle n'affecte les résultats : les seuls points de lecture (ci-dessus) sont des notations, pas des résultats.

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0
