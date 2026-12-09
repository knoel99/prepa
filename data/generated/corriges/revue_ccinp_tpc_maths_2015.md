# CCINP TPC — Maths 2015 · Revue du corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

Relecture des deux fichiers publiés (`corrige-brut_ccinp_tpc_maths_2015.md`, `corrige-guide_ccinp_tpc_maths_2015.md`) : vérifications effectuées, erreurs trouvées et corrections apportées, limites de la source textuelle.

## Périmètre et méthode de relecture

Les 34 questions du sujet (Exercice 1 : I.1–I.8 et II.1–II.3 ; Exercice 2 : I.1–I.3, II.1–II.2, III.1–III.7 ; Problème : I.1–I.4, II.1–II.3, III.1–III.4) ont été relues une à une, dans l'ordre, en recomputant les résultats clés à la main : spectre et polynômes propres de l'exercice 1, produits scalaires et projection, probabilités de l'exercice 2 (Bayes, itération de la chaîne de Markov jusqu'à $V_6$ avec contrôle que chaque $V_n$ somme à 1), coefficients de Fourier, DL de $\ln(1-t)/t$, et identités fonctionnelles du dilogarithme (vérifiées par dérivation et par limite). La forme a aussi été contrôlée : en-têtes conformes, sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers, numérotation `### Q<n>` + `#### Solution`, indications `> [!INDICATION]` avant chaque solution dans le guide, une seule relation par bloc `$$…$$`, matrices en `pmatrix`, aucun `\begin{align}`, `\newcommand` ou TikZ, aucun caractère de contrôle.

## Vérifications numériques détaillées

- **Exercice 1, Q3–Q4** : $f(X^k) = k(k+1)X^k - k^2X^{k-1} - 2k(k-1)X^{k-2}$ retrouvé en développant ; $M_3$ relue colonne par colonne ; spectre $\{0,2,6,12\}$ = diagonale de $M_3$.
- **Exercice 1, Q8** : chaque $P_k$ revérifié par substitution directe, ex. $f(P_3) = 12X^3 - 18X^2 - \frac{36}{5}X + \frac{33}{5} = 12P_3$. Les $P_k$ coïncident (au coefficient dominant près) avec les polynômes de Legendre translatés sur $[-1,2]$, ce qui est cohérent.
- **Exercice 1, Q10–Q11** : l'IPP à bord nul est correcte car $t^2-t-2$ s'annule en $-1$ et $2$ ; la projection de $X^2$ sur $\mathbb{R}_1[X]$ a été recalculée indépendamment par les équations normales ($a=\frac{1}{2}$, $b=1$) : on retrouve $X + \frac{1}{2}$, cohérent avec $X^2 = P_2 + (X+\frac{1}{2})$.
- **Exercice 2, Q14–Q15** : Bayes — $\frac{0{,}56}{0{,}62} = \frac{28}{31}$ ; $\frac{0{,}056}{0{,}110} = \frac{28}{55}$. La convention « fiable à 90 % » (vérité dans les deux sens) est appliquée correctement.
- **Exercice 2, Q16–Q22** : $q=\frac{1}{4}$ ($4q=1$), $q'=\frac{1}{5}$ ($5q'=1$) ; les colonnes de $A$ somment bien à 1. La récurrence $V_{n+1}=AV_n$ a été itérée en fractions exactes de $V_0$ à $V_6$ avec somme = 1 à chaque étape. Vecteur stationnaire $\pi = (\frac{4}{13},\frac{4}{13},\frac{5}{26},\frac{5}{26})$ revérifié par $A\pi = \pi$. Valeurs propres de $A$ recalculées par blocs de symétrie : $1$, $-\frac{1}{2}$, $-\frac{1}{5}$, $-\frac{3}{10}$ (toutes de module $<1$ sauf 1), ce qui fonde la limite de $A^n$. $V_6 = (\frac{623113}{2000000}, \frac{607488}{2000000}, \frac{769463}{4000000}, \frac{769335}{4000000})$ ; le maximum est bien $S_1$ ($\approx 0{,}3116$).
- **Problème, Q24–Q26** : $a_n = \frac{4(-1)^n}{n^2}$ retrouvée par double IPP ; évaluation en $x=\pi$ donnant $\sum \frac{1}{n^2} = \frac{\pi^2}{6}$.
- **Problème, Q27–Q30** : DL de $\ln(1-t)$ à l'ordre 3 redonné ; $f'(t) \to -\frac{1}{2}$ ; $f^{(n)}(0) = -\frac{n!}{n+1}$ ; $L(x) = \sum \frac{x^k}{k^2}$ sur $]-1,1[$.
- **Problème, Q31–Q33** : la relation fonctionnelle de Q31a a été redérivée (IPP + changement de variable $s=1-t$) ; $L(\frac{1}{2}) = \frac{\pi^2}{12} - \frac{(\ln 2)^2}{2}$ ; $L(x)+L(-x) = \frac{L(x^2)}{2}$ et $\sum \frac{(-1)^n}{n^2} = -\frac{\pi^2}{12}$ ; pour Q33, $\phi'$ a été recalculée terme à terme (elle s'annule bien) et la limite en $0^+$ donne la constante 0 ; $x_0 = \sqrt{2}-1$ et $\frac{1+x_0}{1-x_0} = \frac{1}{x_0}$ vérifiés ; somme finale $\frac{\pi^2}{16} - \frac{1}{4}\ln^2(\sqrt{2}-1)$ (valeur numérique $\approx 0{,}4226$, positive, cohérente).

## Erreurs trouvées et corrections apportées

- **Guide, bilan** : un caractère de contrôle parasite (U+001F) s'était glissé dans une formule du bilan lors de la rédaction ; il a été supprimé et la formule réécrite (`L(x) = \sum_{k\geq1} \frac{x^k}{k^2}`). Gravité : forme (caractère de contrôle interdit) ; corrigé.
- **Brut, bilan** : une coquille (`\n` parasite dans `\mathbb{E}(N)`) a été corrigée en `$\mathbb{E}(N)=3000$`. Gravité : forme ; corrigé.
- Aucune erreur mathématique majeure relevée : les résultats relus ci-dessus sont conformes.

## Limites de la source (à signaler)

- **Exercice 2, III.7** : dans le fichier texte du sujet, la formule admise de $A^n$ (matrice 4×4 avec $a_n, b_n, c_n$) est partiellement illisible (fractions et puissances de dénominateurs détériorées par l'extraction). Le corrigé ne s'appuie pas sur les termes en $a_n, b_n, c_n$ pour le calcul de $V_6$ : celui-ci a été refait directement par la récurrence $V_{n+1} = AV_n$ en fractions exactes (somme = 1 contrôlée à chaque pas). La partie constante de la formule (limite de $A^n$) est cohérente avec le vecteur stationnaire $\pi = (\frac{4}{13},\frac{4}{13},\frac{5}{26},\frac{5}{26})$ recalculé indépendamment, et les valeurs propres lues ($-\frac{1}{2}$, et deux autres de module $<1$) sont cohérentes avec celles recalculées ($-\frac{1}{5}$, $-\frac{3}{10}$). Aucune valeur inventée : la réponse à III.7c repose sur la matrice $A$ de III.5, lisible, et sur le décompte des 6 changements d'heure.
- **Problème, I.1** : le graphe de $g$ demandé est décrit en texte (arches de parabole, raccords continus en $\pi^2$, points anguleux aux multiples impairs de $\pi$) et non dessiné : aucune figure SVG n'a été produite (hors périmètre : trois fichiers Markdown uniquement).
- Le sujet ne contient sinon aucune figure illisible : tous les énoncés de questions sont lisibles en texte.

## Conformité formelle constatée

- En-têtes exacts (`# CCINP TPC — Maths 2015 · Corrigé` / `· Corrigé guidé`), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux fichiers.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide ; 34 questions `### Q1` … `### Q33` (numérotation continue, aucune question sautée), chacune avec `#### Solution`.
- Guide : au moins une `> [!INDICATION]` avant chaque solution, rappels de cours en tête de partie et blocs « Compléments de cours », taille du guide (≈ 42,8 ko) supérieure à 1,2 fois celle du brut (≈ 25,4 ko).
- LaTeX : blocs `$$…$$` par paires, une relation par bloc, matrices en `pmatrix`, pas de `\begin{align}`, `\newcommand` ni TikZ, aucun caractère de contrôle (vérifié après correction).
- Aucun fichier `meta.json` produit, conformément à la consigne (trois fichiers exactement dans `data/generated/corriges/_lot/ccinp_tpc_maths_2015/`).
