# ENS MP-PC — Mathématiques-informatique 2006 · Revue du corrigé

## Source et périmètre

Le fichier texte contient sept sauts de page. La rédaction et la relecture s'appuient sur les sept pages lues intégralement dans le PDF de l'épreuve 60.24M. Le scan permet de lire les formules et les hypothèses de toutes les questions. [Extraction texte](../../../../sources/annales/ens_mp-pc_mathematiques-informatique_2006/sujet.txt) · [PDF du sujet](../../../../sources/annales/ens_mp-pc_mathematiques-informatique_2006/sujet.pdf)

Les deux versions traitent les vingt questions principales et leurs sous-questions, dans l'ordre du sujet. La revue porte sur une rédaction originale. Le dossier source contient le sujet et son extraction texte, sans copie de référence ni rapport de jury.

## Points de l'énoncé précisés

| Questions | Point relevé | Traitement dans les deux versions |
|---|---|---|
| Q2.1 à Q2.3 | Sur un corps arbitraire, des quotients partiels non nuls peuvent conduire à la division par zéro. L'hypothèse est insuffisante pour garantir un convergent dans le corps à tout rang. | Le produit matriciel donne le couple homogène dans tous les cas. Q2.1 et Q2.3 précisent les conditions d'emploi des quotients. Q2.2 détecte une inversion illégitime de l'expression imbriquée et décrit le test à utiliser pour l'extension par couples. |
| Q3.3 et Q3.4 | La meilleure approximation, appliquée entre $q_0$ et $q_1$, exige la formule de valuation de l'erreur dès l'indice $0$. Le cas où le dénominateur est proportionnel à celui d'un convergent doit aussi être traité. | L'initialisation matricielle à l'indice $-1$ permet de calculer l'erreur au rang $0$. Dans le cas proportionnel, la valuation strictement positive de l'image de la différence des numérateurs force l'égalité. |
| Q4.3 | L'identité entre la norme d'un convergent et $Q_k$ vaut pour tout $D$ admissible. La déduction qu'un $Q_k$ est constant reprend l'hypothèse d'existence de la primitive logarithmique de Q4.1 et Q4.2. | L'hypothèse est explicitée au moment de la déduction. La quasi-périodicité est démontrée à partir du retour à un quotient complet proportionnel à celui de rang $1$. |
| Q4.4 | La liste des entrées mentionne $D$ et $h$. Le point $x_0$, fixé par l'intégrale, intervient dans l'égalité avec le logarithme recherché. | Les tests dépendent de $D$ et $h$. Le couple retourné est normalisé en $x_0$ pour donner un argument strictement positif sur l'intervalle et un logarithme nul au point de départ. |

## Vérifications mathématiques

- En Q1.1, la borne sur le nombre de termes est atteignable. En Q1.5 et Q1.6, la récurrence couvre aussi une erreur de Newton identiquement nulle, et la stabilisation suffit à identifier le carré de la limite coefficient par coefficient.
- En Q2.1, dans $\mathbb Q$, le choix $(a_1,a_2)=(1,-1)$ donne $q_2=0$. Le choix $(a_1,a_2,a_3)=(1,1,-1)$ donne $q_3=-1$ avec une inversion de zéro dans un suffixe. La positivité de Q2.4 et les degrés des quotients partiels de la partie 3 excluent ces deux situations.
- En Q3.5, la récurrence s'arrête au coefficient d'indice $m$ lorsque $\deg D=2m$. C'est le dernier coefficient contribuant à une puissance non négative de $x$. En Q3.6, la division par $Q_k$ est exacte dans le calcul de $Q_{k+1}$ et euclidienne dans celui de $a'_k$.
- En Q4.3, le signe obtenu au premier rang est négatif, en accord avec $P_1=\psi(\sqrt D)$ et $Q_1=D-P_1^2$. En Q4.4, les deux tests de dérivation sont nécessaires pour sélectionner l'intégrande demandé. La norme seule permet de contrôler les zéros du candidat.
- Un calcul polynomial exact sur le quartique illustratif du sujet a retrouvé au rang $4$ le rapport des deux polynômes imprimés. Il confirme la récurrence de Q3.6, le signe de l'identité de norme et les tests de dérivation de Q4.4.

La condition reprise en Q4.3 est essentielle. Par exemple, $D=(x-2)^2(x^2-1)$ est admissible et strictement positif sur $[3,4]$. Supposons qu'il existe deux polynômes vérifiant $p^2-Dq^2=\mu$ avec $q\ne0$ et $\mu\ne0$ constant. Posons $x=(t+t^{-1})/2$ et $y=(t-t^{-1})/2$. On considère alors le polynôme de Laurent $G(t)=p(x)+(x-2)q(x)y$. Comme $y^2=x^2-1$, on aurait $G(t)G(t^{-1})=\mu$. Si le plus petit et le plus grand exposant de $G$ différaient, leur écart serait le plus grand exposant du produit, avec un coefficient non nul. Ainsi $G$ serait un monôme $c t^n$.

Pour $t_0=2+\sqrt3$, la substitution donne la valeur $2$ en $t_0$ et en son inverse. On a donc $G(t_0)=G(t_0^{-1})$, ce qui force $n=0$ puisque $t_0>1$. La différence $G(t)-G(t^{-1})$ est alors nulle, alors qu'elle vaut $2(x-2)q(x)y$. Comme $x$ est une fraction non constante de $t$, cela force $q=0$, en contradiction avec l'hypothèse. L'identité de Q4.3 exclut donc tout $Q_k$ constant pour cet exemple.
