# X M prime — Première composition de mathématiques 1988 · Revue

## Sources et limites

Le fichier **sujet.txt** a été lu en entier. Les trois pages du **sujet.pdf** conservé dans le même dossier ont permis de confirmer la numérotation et de rétablir les formules dégradées par la reconnaissance optique. L’épreuve ne comporte aucune figure à interpréter. Les deux versions ont été rédigées à partir de l’énoncé, puis relues sur les trois parties.

| Passage | Limite de la transcription | Lecture confirmée sur le PDF |
|---|---|---|
| Partie I et Q2 | Le nom de l’endomorphisme et le dernier symbole de Q2 sont déformés. | L’endomorphisme est $\Gamma$. La Q2 demande la valeur de $\Gamma^{-1}(X)$. |
| Q4 et Q10.a | La transposée est mal distinguée dans certaines formules. | La formule de Q4 est $\Gamma(X)=AX^{\mathsf T}A^*$. En Q10.a, $\Phi'(X)$ est la transposée de $\Phi(X)$. |
| Q6.b | Les deux équations de l’hypothèse sont omises. | Pour $i=1,2$, les images sont $\Phi(x_i y_0^{\mathsf T})=p_i q_i^{\mathsf T}$. |
| Q8.b | Le second produit de rang $1$ est incomplet. | La matrice étudiée est $xy_0^{\mathsf T}+x'(y'_0)^{\mathsf T}$. |
| Q9.e | La définition de l’application trilinéaire est dégradée. | Le produit $\Phi(xy^{\mathsf T})u$ définit $\varphi(x,y,u)$. |
| Q11 et Q12 | Plusieurs lettres et exposants sont déformés. | Le paramètre de Q11.a est $\mu$. La Q12.a demande de conclure à $\operatorname{sp}(GX)=\operatorname{sp}X$, et la Q12.b à $G=I$. |

## Relecture mathématique

- **Q3.b.** La comparaison dépend des dimensions des espaces propres associés à $0$ et à $\operatorname{tr}X$. Deux matrices de même rang et de même spectre algébrique en dimension $4$ montrent que les données spectrales de l’énoncé peuvent laisser la comparaison indéterminée.
- **Q4.** Le calcul a été vérifié avec l’adjointe au dernier facteur. La commutation avec les unités matricielles justifie que seuls les deux signes de la matrice obtenue sont possibles.
- **Q6 à Q10.** La relecture a vérifié les deux possibilités pour $y_0$ fixé, la contradiction de Q8 et la normalisation du facteur gauche en Q9.c. En Q9.e, les rangs calculés sont les dimensions des images de $f$ et de $g$ dans $\mathcal M$.
- **Q11 et Q12.** La comparaison de degrés donne d’abord une inégalité de rang. La bijectivité permet de l’appliquer en sens inverse. La relecture a ensuite vérifié l’emploi de la surjectivité en Q12.a, le test par les unités matricielles en Q12.b et les réciproques de la classification.

## Contrôle de forme

Chaque version suit l’ordre des 26 questions et sous-questions. Le guidé contient 36 indications, placées avant les solutions, et mesure environ 1,94 fois la longueur du brut en caractères. Les en-têtes, les délimiteurs, la présence d’une seule relation par bloc, le rendu des formules avec KaTeX et l’absence de caractères de contrôle hors sauts de ligne ont été vérifiés localement.
