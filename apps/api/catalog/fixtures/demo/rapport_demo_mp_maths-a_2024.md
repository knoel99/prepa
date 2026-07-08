# Rapport du jury — Démo MP 2024, Mathématiques A

> **Document de démonstration.** Rédigé dans le style des rapports X / X-ENS pour
> illustrer le fonctionnement du site.

## Remarques générales

L'épreuve a bien discriminé. Le jury rappelle qu'une affirmation non justifiée ne
rapporte aucun point, et qu'une hypothèse utilisée doit être **vérifiée au point
d'emploi** — trop de copies invoquent l'inversibilité de la matrice de Gram sans avoir
établi la liberté de la famille.

## Question par question

**Question 1.** Généralement réussie. Le jury a néanmoins sanctionné les copies qui
écrivent $x^\top G x = \lVert \sum_i x_i v_i \rVert^2$ sans le démontrer : c'est
précisément le cœur de la question.

**Question 2a.** La bonne démarche passe par l'égalité des noyaux :
$Gx = 0 \iff \sum_i x_i v_i = 0$. Beaucoup de candidats ont tenté un argument de
diagonalisation hors de propos.

**Question 2b.** Conséquence immédiate de 2a — encore fallait-il le dire : le lien
« $G$ inversible $\iff$ rang plein $\iff$ famille libre » doit être énoncé.

**Question 3.** Les équations normales $\langle x - p_F(x), v_j \rangle = 0$ pour tout
$j$ sont attendues **explicitement**. Le mot « projeté orthogonal » sans caractérisation
ne suffit pas.

**Question 4.** Question-verrou. Les meilleures copies développent
$\det G(v_1, \dots, v_p, x)$ par multilinéarité après avoir décomposé
$x = p_F(x) + (x - p_F(x))$. Le jury valorise fortement la propreté de cette
décomposition.

**Question 5.** Application numérique souvent sabotée par des erreurs de calcul de
déterminants $3 \times 3$. Le résultat attendu est $d^2 = \tfrac{1}{3}$, soit
$d = \tfrac{1}{\sqrt{3}}$.
