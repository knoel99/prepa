# Mines-Ponts 2026 — Informatique 1 — filière MPI

La Belle Copie — copie rédigée par une IA

27 juillet 2026
## En-tête et fil directeur

**Épreuve.** Concours Commun Mines-Ponts, session 2026, première épreuve d'informatique, filière
MPI. Problème unique, 30 questions, cinq sections. Langage imposé : OCaml.
**Thème.** Le problème conduit, question après question, à une preuve de décidabilité de l'arithmétique de Presburger par les automates finis. La section 1 installe l'outillage de représentation binaire
(poids faible à gauche) et la bijection $\left[0,2^{n} - 1\right] \rightarrow \Sigma_{n}$. La section 2 fait le tour des constructions
classiques sur les automates : déterminisation par sous-ensembles, complémentaire, produit cartésien
pour l'intersection; c'est la boîte à outils de clôture booléenne. La section 3 montre que l'addition
binaire est reconnaissable (automate à deux états, l'état étant la retenue) alors que la multiplication
ne l'est pas (lemme de l'étoile). La section 4 met la logique en forme : forme simple, puis trois preuves
en déduction naturelle. La section 5 recolle tout : on compile une formule sous forme simple en un
automate, par induction structurelle, en faisant correspondre $\neg$ au complémentaire, $\wedge$ à l'intersection
et $\exists$ à l'effacement d'une ligne suivi de la fermeture par zéros non significatifs.

**Le point technique qui tient tout.** Comme les mots se lisent poids faible à gauche, ajouter
des colonnes nulles à droite d'un mot ne change aucune des valeurs $v_{i}(m)$. Tout langage $L_{\varphi}$ est donc
stable par ajout de colonnes nulles à droite : c'est ce qui rend la fonction **sans\_zero** indispensable
au traitement du quantificateur $\exists$ (le témoin peut demander plus de bits que le mot n'a de lettres)
et c'est le lemme central de la question 29.
## Avertissement sur les commentaires

**Cette copie ne s'appuie sur aucune source extérieure à l'énoncé.** Elle ne contient donc
aucune statistique de réussite, aucune répartition de points et aucune citation d'autorité : elle n'en
invente aucune. Les blocs « Commentaire du correcteur » n'engagent que l'analyse du rédacteur; ils
signalent le piège identifié à la lecture du sujet, l'erreur que l'on peut raisonnablement anticiper, et
le point de vigilance de rédaction. Ils sont à lire comme des observations personnelles, et non comme
des attentes officielles.
## Carte stratégique

**Ordre de traitement conseillé.** Le problème est très linéaire (chaque section réutilise la précédente), mais il contient beaucoup de questions courtes et sûres, qu'il faut ramasser avant d'attaquer
les blocs longs.

1. Premier passage, questions rentables : 1, 2, 3 (technique de base), 5, 6, 7 (lecture des automates
donnés), 9, 10, 12, 13 (constructions de cours), 14, 17, 18, 20, 24, 25, 30. Ces dix-sept questions
ne demandent aucune idée nouvelle et représentent l'essentiel des points sûrs de l'épreuve.

2. Deuxième passage, questions de métier : 4, 8, 11, 15, 21, 22, 28. Elles demandent une rédaction soignée (invariant d'automate, complexité justifiée, arbre de preuve complet) mais aucune
invention.
3. Troisième passage, questions discriminantes : 16, 19, 23, 26, 27, 29. Ce sont elles qui séparent les
copies. La question 16 (non-reconnaissabilité de la multiplication) et la question 23 (réduction
depuis **Sat-Cnf**) sont les deux meilleurs investissements de temps du lot : une demi-page chacune
pour un résultat spectaculaire.

**Questions charnières.** La question 4 fixe la méthode de toutes les preuves d'automates du
sujet (invariant d'état + double inclusion) : la soigner rend les questions 15 et 29 mécaniques. La
question 26 conditionne 27, 28 et 29 : mieux vaut trente lignes de description exacte en 26 que du
code approximatif en 28.
**Pièges globaux.** (i) Le sens de lecture est inversé (poids faible à gauche) : toute récurrence
« sur le dernier bit lu » manipule le bit de poids fort. (ii) Les lignes sont numérotées de $1$ à $n$
en mathématiques mais de $0$ à $n - 1$ dans les tableaux OCaml. (iii) Le complémentaire exige un
automate déterministe complet : l'oubli de la complétude est l'erreur classique de la question 12. (iv)
« Reconnaissable » signifie « reconnu par un automate fini »; la question 16 attend donc le lemme
de l'étoile, pas un argument de cardinalité.
**Conventions de rédaction adoptées dans cette copie.**
— On note $0_{n}$ la lettre de $\Sigma_{n}$ dont toutes les composantes sont nulles, et $\epsilon$ le mot vide; $v_{i}(\epsilon) = 0$
pour tout $i$.
— Une lettre de $\Sigma_{n}$ est écrite $(a_{1},...,a_{n})^{T}$ dans les figures, pour économiser la place; c'est bien un
vecteur colonne.
— En OCaml, la ligne mathématique $i \in \left[1,n\right]$ correspond à l'indice **i-1** du tableau. Ce décalage
est rappelé à chaque fonction concernée.
— On suppose, conformément au programme (« les opérations élémentaires sont les lectures et
écritures en mémoire, les opérations arithmétiques »), que les opérations arithmétiques et un
appel à **delta** coûtent $O(1)$. Sans cette hypothèse, aucune des complexités demandées n'a de
sens.
## 1. Implémentation de quelques fonctions utiles

Avant toute chose, fixons la convention de lecture, source de la moitié des erreurs de signe du
problème.

**poids** $1 2 4 8 16 32 64 128$

$\pi_{1}(m) 0 1 1 0 1 0 1 1 v_{1}(m) = 214$

$\pi_{2}(m) 1 0 0 0 1 1 0 0 v_{2}(m) = 49$

$\pi_{3}(m) 1 1 0 0 1 1 1 0 v_{3}(m) = 115$

sens de lecture $=$ poids croissants

**Figure 1** – Le mot $m$ de l'énoncé, vu comme une matrice $3 \times 8$ de bits. Une lettre est une colonne,
une ligne $\pi_{i}(m)$ est un entier écrit en binaire poids faible à gauche. Ajouter des colonnes nulles à
droite ajoute des bits de poids fort nuls : les trois valeurs $v_{i}(m)$ sont inchangées.

**Question 1**

**Stratégie.** La contrainte $O(log n)$ interdit la récurrence naïve $2^{n} = 2 \times 2^{n-1}$, qui est linéaire. On
applique l'exponentiation rapide : on calcule $2^{n/2}$ une seule fois, puis on l'élève au carré, en corrigeant
par un facteur $2$ si $n$ est impair. La récurrence de coût est alors $T(n) = T(n/2) + O(1)$.

**Rédaction.**

`let rec pow2 n =`
`assert (n >= 0);`
`if n = 0 then 1`
`else`
`let p = pow2 (n / 2) in`
```
if n mod 2 = 0 then p * p else 2 * p * p
```
Correction. Par récurrence forte sur $n$. Si $n = 0$, la fonction renvoie $1 = 2^{0}$. Si $n \geq 1$, alors
$n/2 < n$ (division euclidienne) et, par hypothèse de récurrence, $p = 2^{\lfloor n/2\rfloor}$. Si $n$ est pair, $n = 2\lfloor n/2\rfloor$
et $p \times p = 2^{2\lfloor n/2\rfloor} = 2^{n}$. Si $n$ est impair, $n = 2\lfloor n/2\rfloor + 1$ et $2 \times p \times p = 2^{2\lfloor n/2\rfloor+1} = 2^{n}$.

Complexité. Notons $T(n)$ le nombre d'opérations élémentaires. Chaque appel effectue un nombre
borné d'opérations arithmétiques (supposées en $O(1)$) et un appel récursif sur $\lfloor n/2\rfloor$ : $T(n) =$
$T(\lfloor n/2\rfloor)+O(1)$, d'où $T(n) = O(log n)$ puisque la suite $n,\lfloor n/2\rfloor,\lfloor n/4\rfloor,...$ atteint $0$ en $\lfloor log_{2} n\rfloor+1$
étapes. $\square$

**Commentaire du correcteur.** Voici les pièges que j'identifie à la seule lecture de l'énoncé. Le
premier est de ne pas lier `p` : écrire `pow2 (n/2) * pow2 (n/2)` rétablit une complexité en $O(n)$
(l'arbre d'appels a $n$ feuilles), c'est l'erreur classique et elle coûte le bénéfice de la question. Le
second est d'oublier le cas impair, ou de le traiter par `p * p + p` au lieu de $2p^{2}$. Le troisième est de
ne pas justifier la complexité alors qu'elle est explicitement exigée : une ligne de récurrence suffit,
mais il faut l'écrire. Enfin, l'hypothèse « les opérations arithmétiques sont élémentaires » mérite
d'être mentionnée : sur des entiers de taille arbitraire, la multiplication n'est pas en $O(1)$, et le sujet
nous invite précisément à travailler avec des entiers aussi grands que l'on veut.

**Question 2**

**Stratégie.** On propose l'application « écriture binaire sur $n$ bits, poids faible sur la ligne $1$ »,
c'est-à-dire l'inverse de $v$. Le plus court est de définir l'application dans le sens $\Sigma_{n} \rightarrow \left[0,2^{n} - 1\right]$, de
vérifier qu'elle est bien à valeurs dans cet intervalle, de montrer qu'elle est injective par l'argument
du plus grand indice où deux vecteurs diffèrent, puis de conclure par égalité des cardinaux — ce qui
évite d'écrire la division euclidienne itérée.

**Rédaction.** Posons

$n$
$\psi : \Sigma_{n} -\rightarrow \mathbb{Z}, \psi\bigl((a_{1},...,a_{n})^{T}\bigr) = \sum_{i=1}^{i-1}2 a_{i}.$

Avec la notation de l'énoncé, $\psi(a) = v(a_{1}a_{2} \cdot\cdot\cdot a_{n})$ : c'est la valeur du mot de $\{0,1\}^{n}$ obtenu en
lisant la colonne de haut en bas.
$\psi$ est à valeurs dans $\left[0,2^{n} - 1\right]$. Les $a_{i}$ valent $0$ ou $1$, donc $0 \leq \psi(a) \leq \sum_{i=1}^{n} 2^{i-1} = 2^{n} - 1$.

$\psi$ est injective. Soient $a /= b$ dans $\Sigma_{n}$. L'ensemble $\{i : a_{i} /= b_{i}\}$ est une partie non vide de $\left[1,n\right]$ :
elle admet un plus grand élément $i_{0}$. Quitte à échanger $a$ et $b$, on suppose $a_{i0} = 1$ et $b_{i0} = 0$. Alors

$i0 i0-1$
$\psi(a) - \psi(b) = \sum_{i=1}^{i-1}2 (a_{i} - b_{i}) = 2^{i0-1} + \sum_{i=1}^{i-1}2 (a_{i} - b_{i})$

$i0-1$
$\geq 2^{i0-1} - \sum_{i=1}^{i-1}2 = 2^{i0-1} - (2^{i0-1} - 1) = 1 > 0,$

car $a_{i} - b_{i} \geq -1$ pour tout $i$ et $a_{i} = b_{i}$ pour $i > i_{0}$. Donc $\psi(a) /= \psi(b)$.
Conclusion. $\Sigma_{n}$ est en bijection avec $\{0,1\}^{n}$, donc $\vert\Sigma_{n}\vert = 2^{n} = \vert\left[0,2^{n} - 1\right]\vert$. Une application
injective entre deux ensembles finis de même cardinal est bijective : $\psi$ est une bijection de $\Sigma_{n}$ sur
$\left[0,2^{n} - 1\right]$, et la bijection demandée est sa réciproque

$\varphi = \psi^{-1} : \left[0,2^{n} - 1\right] -\rightarrow \Sigma_{n},$

qui à $x$ associe le vecteur de ses $n$ bits, le bit de poids $2^{i-1}$ étant placé en ligne $i$. $\square$

**Remarque.** La même preuve d'injectivité montre que, à longueur fixée, un mot de $\{0,1\}^{\ell}$ est
déterminé par sa valeur : pour $u,u^{\prime} \in \{0,1\}^{\ell}$, $v(u) = v(u^{\prime}) \Leftarrow\Rightarrow u = u^{\prime}$. On s'en servira sans le
redémontrer aux questions 4 et 7.

**Commentaire du correcteur.** La question paraît triviale et c'est exactement pour cela qu'elle
est piégeuse : « exhiber une bijection » demande de prouver la bijectivité, pas seulement de décrire
l'application. Trois écueils me semblent probables. D'abord donner $\varphi$ (l'entier vers le vecteur) et
prétendre conclure sans montrer qu'elle est bien définie : c'est plus long que de passer par $\psi$. Ensuite
écrire l'injectivité « par unicité de l'écriture binaire » sans citer de résultat de cours précis —
l'argument du plus grand indice de différence tient en quatre lignes et ne coûte rien. Enfin, il faut
fixer la convention de placement des poids ici, car toute la suite du problème en dépend : le poids
faible est en ligne $1$, cohérent avec $v_{i}(m) = v(\pi_{i}(m))$ lu de gauche à droite.

**Question 3**

**Stratégie.** On implémente $\varphi = \psi^{-1}$ par divisions euclidiennes successives par $2$ : le reste donne
le bit courant, le quotient devient la nouvelle valeur. La ligne $i$ mathématique est l'indice `i-1` du
tableau, donc le bit de poids $2^{i-1}$ va en position `i-1` : la boucle produit les bits dans l'ordre naturel
du tableau.

**Rédaction.**

`let decompose x n =`
`assert (0 <= x && x < pow2 n);`
`let a = Array.make n 0 in`
`let r = ref x in`
```
for i = 0 to n - 1 do (* i = indice OCaml, ligne i+1 en mathématiques *)
a.(i) <- !r mod 2; (* bit de poids 2^i *)
r := !r / 2
done;
a
```
Correction. Montrons l'invariant : avant l'itération d'indice $i$, on a $x = \sum_{j=0}^{i-1} 2^{j}$ `a.(j)` $+ 2^{i}$ `!r`. Il
est vrai pour $i = 0$ (somme vide, `!r` $= x$). S'il est vrai avant l'itération $i$, la division euclidienne de

`!r` par $2$ s'écrit `!r` $= 2q + s$ avec $s =$ `!r mod 2` et $q =$ `!r/2`, d'où $2^{i}$`!r` $= 2^{i}s + 2^{i+1}q$ : l'invariant est
rétabli avec les nouvelles valeurs. En sortie ( $i = n$) : $x = \sum_{j=0}^{n-1} 2^{j}$ `a.(j)` $+2^{n}$`!r`, et comme $0 \leq x < 2^{n}$
et `!r` $\geq 0$, on a nécessairement `!r` $= 0$. Le tableau renvoyé est donc bien $\varphi(x)$. $\square$

Complexité. $n$ itérations à coût $O(1)$, plus l'assertion qui appelle `pow2 n` en $O(log n)$ : au total
$O(n)$.

$0 p^{oids} 1$

$x = 6 3 1 0 \frac{1}{1}$
$\div2 \div2 \div2 p^{oids} 2$
reste $0$ reste $1$ reste $1 p_{oids} 4$

**Figure 2** – Exécution de `decompose 6 3` : les restes successifs des divisions par $2$ remplissent le
tableau de l'indice $0$ (poids faible, ligne $1$) vers l'indice $n - 1$ (poids fort). On obtient la lettre
$(0,1,1)^{T}$, qui vaut bien $0 \cdot 1 + 1 \cdot 2 + 1 \cdot 4 = 6$.

**Commentaire du correcteur.** L'énoncé impose l'assertion : `assert (0 <= x && x < pow2 n)`
— l'oublier, ou la remplacer par un commentaire, est une perte sèche. Deux inversions guettent :
remplir le tableau à l'envers ( `a.(n-1-i)`), ce qui met le poids faible en dernière ligne et casse toute
la suite du sujet; et confondre `mod` et `/`. Notons enfin que `x mod 2` et `x / 2` sont ici sans surprise
car $x \geq 0$; sur des entiers négatifs, `mod` en OCaml suit le signe du dividende, ce qui est une raison
de plus de valider l'entrée.
## 2. Automates finis sur $\Sigma_{n}$

Rappelons d'abord l'automate $\mathcal{A}_{1}$ de l'énoncé, en lui adjoignant la lecture de ses états que la
question 4 va valider.

$\bigl(0\bigr) \bigl(0\bigr),\bigl(1\bigr)$
$0 0 0$
$\bigl(1\bigr) \bigl(0\bigr),\bigl(1\bigr)$
$1 1 1$

$q_{0} q_{1} q_{2}$

$\bigl(1\bigr),\bigl(0\bigr)$
$0 1$

aucun $1$ lu le $1$ de poids faible puits
sur la ligne 1 a été lu, en accord (aucune transition)
avec la ligne 2

**Figure 3** – L'automate $\mathcal{A}_{1}$ de la figure 1 de l'énoncé, et la signification de ses trois états. Il
est déterministe (au plus une transition par couple état/lettre) mais non complet : $q_{2}$ n'a aucune
transition sortante et n'est pas final, c'est un puits de rejet.

**Question 4**

**Stratégie.** On procède en deux temps, ce qui évite d'entremêler com $b_{\ast}$ inatoire des $m_{\ast}$ ots et arithmétique. D'abord on décrit $\mathcal{L}(\mathcal{A}_{1})$ comme un langage explicite $R = \bigl(\bigl(_{0}^{0}\bigr)\bigr) \bigl(_{1}^{1}\bigr)\bigl\{\bigl(_{0}^{0}\bigr),\bigl(_{0}^{1}\bigr)\bigr\}$ , en exploitant
le déterminisme et le fait que $q_{2}$ est un puits. Ensuite on prouve $R = E$ par double inclusion, en traduisant la forme du mot en valuation $2$-adique. Le cas dégénéré $v_{1}(m) = 0$ doit être traité d'abord :

$0$ est divisible par toutes les puissances de $2$, il n'existe donc pas de « plus grande puissance de $2$
divisant $0$ », et un tel mot n'est pas dans $E$.

**Rédaction.** Notons $\ast$
$R = \Bigl\{\bigl(_{0}^{0}\bigr)^{k} \bigl(_{1}^{1}\bigr)w ; k \in \mathbb{N}, w \in \Bigl\{\bigl(_{0}^{0}\bigr),\bigl(_{0}^{1}\bigr)\Bigr\} \Bigr\}.$

**Étape 1 :** $\mathcal{L}(\mathcal{A}_{1}) = R$**.**
$R \subseteq \mathcal{L}(\mathcal{A}_{1})$. Soit $m = \bigl(_{0}^{0}\bigr)^{k}\bigl(_{1}^{1}\bigr)w$ avec $w \in \{\bigl(_{0}^{0}\bigr),\bigl(_{0}^{1}\bigr)\}^{\ast}$. En partant de $q_{0}$, les $k$ premières lettres $\bigl(_{0}^{0}\bigr)$
bouclent sur $q_{0}$, la lettre $\bigl(_{1}^{1}\bigr)$ mène en $q_{1}$, puis chaque lettre de $w$ boucle sur $q_{1}$. Le calcul se termine
dans $q_{1} \in F$ : $m$ est reconnu.
$m_{0} m\ell-1$
$\mathcal{L}(\mathcal{A}_{1}) \subseteq R$. Soit $m = m_{0}m_{1} \cdot\cdot\cdot m_{\ell-1}$ reconnu, et $q_{(0)} --\rightarrow q_{(1)} \rightarrow \cdot\cdot\cdot ---\rightarrow q_{(\ell)}$ un calcul
acceptant, avec $q_{(0)} = q_{0}$ et $q_{(\ell)} = q_{1}$ (seul état final).
— Le calcul ne passe jamais par $q_{2}$. Si $q_{(t)} = q_{2}$ pour un $t$, alors ou bien $t < \ell$ et la transition
$mt$
$q_{(t)} --\rightarrow q_{(t+1)}$ n'existe pas (aucune transition ne part de $q_{2}$), ou bien $t = \ell$ et l'état final du calcul
serait $q_{2} \in/ F$. Les deux cas sont exclus.
— Ainsi $q_{(t)} \in \{q_{0},q_{1}\}$ pour tout $t$. Comme $q_{(0)} = q_{0} /= q_{1} = q_{(\ell)}$, l'ensemble $\{t : q_{(t)} = q_{1}\}$ est non
vide; soit $k$ son plus petit élément, de sorte que $k \geq 1$ et $q_{(t)} = q_{0}$ pour $t < k$.
— Pour $t < k - 1$, la transition part de $q_{0}$ et arrive en $q_{0}$ : d'après la figure, la seule telle lettre est
$\bigl(_{0}^{0}\bigr)$. La transition d'indice $k -1$ part de $q_{0}$ et arrive en $q_{1}$ : $m_{k-1} = \bigl(_{1}^{1}\bigr)$. Pour $t \geq k$, la transition
part de $q_{1}$ et n'arrive pas en $q_{2}$ (point précédent) : elle arrive en $q_{1}$ et $m_{t} \in \{\bigl(_{0}^{0}\bigr),\bigl(_{0}^{1}\bigr)\}$.

Donc $m = \bigl(_{0}^{0}\bigr)^{k-1}\bigl(_{1}^{1}\bigr)w$ avec $w \in \{\bigl(_{0}^{0}\bigr),\bigl(_{0}^{1}\bigr)\}^{\ast}$, soit $m \in R$.

**Étape 2 :** $R = E$**.**
$R \subseteq E$. Soit $m = \bigl(_{0}^{0}\bigr)^{k}\bigl(_{1}^{1}\bigr)w \in R$, et posons $u = \pi_{1}(w) \in \{0,1\}^{\vert w\vert}$. Alors

$\pi_{1}(m) = 0^{k} 1u, \pi_{2}(m) = 0^{k} 10^{\vert w\vert},$

d'où $v_{2}(m) = 2^{k}$ et
$\vert w\vert-1$
$v_{1}(m) = 2^{k} + \sum_{j=0}^{k+1+j}2 u_{j} = 2^{k}\bigl(1 + 2v(u)\bigr).$

L'entier $1+2v(u)$ est impair, donc la valuation $2$-adique de $v_{1}(m)$ vaut exactement $k$ : la plus grande
puissance de $2$ divisant $v_{1}(m)$ est $2^{k} = v_{2}(m)$. Ainsi $m \in E$.

$E \subseteq R$. Soit $m \in E$, de longueur $\ell$. D'abord $v_{1}(m) /= 0$ : sinon toute puissance de $2$ diviserait
$v_{1}(m) = 0$ et il n'y aurait pas de plus grande telle puissance, si bien que la condition définissant $E$
serait vide de sens — donc fausse. Notons $k$ la valuation $2$-adique de $v_{1}(m)$, c'est-à-dire l'indice du
premier $1$ de $\pi_{1}(m)$ (lu de gauche à droite); il existe car $v_{1}(m) /= 0$, et $k \leq \ell - 1$. Par hypothèse
$v_{2}(m) = 2^{k}$. Or $\pi_{2}(m)$ est un mot de $\{0,1\}^{\ell}$ de valeur $2^{k}$, et $0^{k}10^{\ell-k-1}$ en est un autre : par
l'injectivité de $v$ à longueur fixée (remarque de la question 2), $\pi_{2}(m) = 0^{k}10^{\ell-k-1}$. Par conséquent :
pour $t < k$, la $t$-ième lettre a ses deux composantes nulles, c'est $\bigl(_{0}^{0}\bigr)$; la $k$-ième lettre est $\bigl(_{1}^{1}\bigr)$; et pour
$t > k$ la composante $2$ est nulle, donc la lettre appartient à $\{\bigl(_{0}^{0}\bigr),\bigl(_{0}^{1}\bigr)\}$. D'où $m \in R$.

Par transitivité, $\mathcal{L}(\mathcal{A}_{1}) = E$. $\square$

position $k$ : le $1$ de poids faible de $v1$

$\pi_{1}(m) u u \cdot\cdot\cdot$ (quelconque) $v1 = 2^{k}(1 + 2v(u))$
$\frac{0 0 \cdot\cdot\cdot 0 1 0 1}{0 0 \cdot\cdot\cdot 0 1 0 0 \cdot\cdot\cdot 0} k$

$\pi_{2}(m) v2 = 2$

$k$ lettres

**Figure 4** – Forme d'un mot de $E = \mathcal{L}(\mathcal{A}_{1})$ : la ligne 2 marque, par son unique $1$, la position du $1$
de poids faible de la ligne 1. C'est la lecture « géométrique » de l'égalité $v_{2}(m) = 2^{\nu2(v1(m))}$.

**Commentaire du correcteur.** Question centrale de la section, et probablement la plus discriminante du premier tiers du sujet, car elle demande une preuve là où beaucoup de copies se contenteront
d'une paraphrase de la figure. Trois pièges se dessinent. Premier piège : le cas $v_{1}(m) = 0$ (en particulier $m = \epsilon$, ou $m$ composé de colonnes nulles). Il n'existe pas de plus grande puissance de $2$ divisant
$0$; ces mots ne sont donc pas dans $E$, et l'automate les refuse bien puisque $q_{0}$ n'est pas final. Une
copie qui n'écrit pas cette ligne laisse un trou dans l'inclusion $E \subseteq R$. Deuxième piège : oublier de
justifier que le calcul ne visite jamais $q_{2}$ ; c'est court, mais c'est ce qui rend légitime la lecture « le
mot a la forme $0^{k}1\cdot\cdot\cdot$ ». Troisième piège : passer de $v_{2}(m) = 2^{k}$ à « la ligne 2 est $0^{k}10\cdot\cdot\cdot0$ » sans
invoquer l'unicité de l'écriture binaire à longueur fixée. La question 2 a été faite pour cela : il faut
s'y référer explicitement.

**Question 5**

**Stratégie.** Tout est déjà dans le calcul de l'étape 2 de la question 4 : il suffit de réécrire $v_{1}(m)$
sous la forme $v_{2}(m) + 2v_{2}(m) \times ($ entier$)$.

**Rédaction.** Soit $m \in \mathcal{L}(\mathcal{A}_{1})$. D'après la question 4, il existe $k \in \mathbb{N}$ et $u \in \{0,1\}^{\ast}$ tels que
$v_{2}(m) = 2^{k}$ et $v_{1}(m) = 2^{k}\bigl(1 + 2v(u)\bigr) = 2^{k} + 2^{k+1}v(u)$. Donc

$v_{1}(m) - v_{2}(m) = 2^{k+1} v(u) = \bigl(2 \times v_{2}(m)\bigr) \times v(u),$

et $v(u) \in \mathbb{N}$ : ainsi $2 \times v_{2}(m)$ divise $v_{1}(m) - v_{2}(m)$, c'est-à-dire

$v_{1}(m) \equiv v_{2}(m) \bigl[2 \times v_{2}(m)\bigr].$

$\square$

**Commentaire du correcteur.** Question de contrôle : elle vérifie qu'on a bien compris la question
4, et se traite en trois lignes si l'on a écrit $v_{1}(m) = 2^{k}(1 + 2v(u))$ à la question précédente. Le seul
vrai risque est de repartir de zéro par une récurrence sur la longueur du mot, qui fonctionne mais
consomme du temps sans rien rapporter de plus. Signalons aussi que le résultat se lit agréablement :
$v_{2}(m) = 2^{k}$ est bien « le reste de $v_{1}(m)$ modulo $2^{k+1}$ », ce qui est une autre façon de dire que $2^{k}$
divise $v_{1}(m)$ mais pas $2^{k+1}$.

**Question 6**

**Stratégie.** L'énoncé dispense de justifier; on identifie l'invariant des deux états. Les lettres où les
deux lignes coïncident ne changent pas d'état, la lettre $\bigl(_{0}^{1}\bigr)$ mène en $q_{1}$ et la lettre $\bigl(_{1}^{0}\bigr)$ mène en $q_{0}$ :
l'état courant ne retient donc que la dernière lettre où les deux lignes diffèrent, c'est-à-dire le bit de
poids fort où les deux entiers diffèrent.

**Rédaction.** Pour tout mot $m$ sur $\Sigma_{2}$ :

$m \in \mathcal{L}(\mathcal{A}_{2}) \Leftarrow\Rightarrow v_{1}(m) > v_{2}(m).$

**Justification (non demandée, donnée pour la cohérence de la copie).** Montrons par récurrence sur
$t$ que l'état atteint après lecture du préfixe $m_{0} \cdot\cdot\cdot m_{t-1}$ est $q_{1}$ si $v(\pi_{1})_{<t} > v(\pi_{2})_{<t}$ et $q_{0}$ sinon, où
l'indice $< t$ désigne la valeur du préfixe de longueur $t$. C'est vrai pour $t = 0$ ( $0 > 0$ est faux, état
$q_{0}$). Soit $t \geq 0$ et $(a,b) = m_{t}$ ; en notant $A = v(\pi_{1})_{<t}$, $B = v(\pi_{2})_{<t}$, on a $v(\pi_{1})_{<t+1} = A + 2^{t}a$
et $v(\pi_{2})_{<t+1} = B + 2^{t}b$. Comme $\vert A - B\vert < 2^{t}$ (les deux valeurs sont dans $\left[0,2^{t} - 1\right]$), le signe de
$(A+2^{t}a)-(B+2^{t}b) = (A-B)+2^{t}(a-b)$ est celui de $a-b$ si $a /= b$, et celui de $A-B$ si $a = b$. C'est
exactement la table des transitions : $\bigl(_{0}^{1}\bigr)$ mène en $q_{1}$, $\bigl(_{1}^{0}\bigr)$ mène en $q_{0}$, et les deux lettres diagonales
conservent l'état. Comme $q_{1}$ est le seul état final, on conclut en prenant $t = \vert m\vert$. $\square$

**Commentaire du correcteur.** Le piège est l'inégalité stricte et son sens. Trois vérifications de
sécurité, à faire mentalement en trente secondes : $\epsilon$ n'est pas reconnu, or $v_{1} = v_{2} = 0$, donc la
condition doit être fausse en cas d'égalité (ce qui exclut « $\geq$ »); $\bigl(_{0}^{1}\bigr)$ est reconnu et donne $1 > 0$;
$\bigl(_{0}^{1}\bigr)\bigl(_{1}^{0}\bigr)$ n'est pas reconnu et donne $1 > 2$, faux. Une copie qui répond « $v_{1}(m) \geq v_{2}(m)$ » ou «
$v_{1}(m) < v_{2}(m)$ » perd tout le bénéfice de la question; ces trois tests l'en préservent. Autre point de
vigilance : la condition demandée doit porter sur les **valeurs** $v_{1}(m)$ et $v_{2}(m)$, pas sur la forme des
lignes.

**Question 7**

**Stratégie.** D'après la remarque de la question 2, deux lignes de **même longueur** ont la même valeur
si et seulement si elles sont égales lettre à lettre. Chacune des deux conditions $v_{1} = v_{3}$ et $v_{2} = v_{3}$ se
teste donc par un unique état bouclant sur les lettres compatibles. Pour réaliser la disjonction avec
seulement trois états, on utilise le non-déterminisme : l'état initial, final pour accepter $\epsilon$, choisit à
la première lettre laquelle des deux conditions il va surveiller.

**Rédaction.** On pose $\mathcal{B} = (\Sigma_{3},\{r_{0},r_{1},r_{2}\},r_{0},\delta,\{r_{0},r_{1},r_{2}\})$ où, pour $a = (a_{1},a_{2},a_{3})^{T} \in \Sigma_{3}$ :

$\delta(r_{0},a) = \{r_{1} ; a_{1} = a_{3}\} \cup \{r_{2} ; a_{2} = a_{3}\}$ (l'un, l'autre, les deux, ou aucun)$,$

$\Bigl\{ \Bigl\{$
$\{r_{1}\}$ si $a_{1} = a_{3}, \{r_{2}\}$ si $a_{2} = a_{3},$
$\delta(r_{1},a) = \delta(r_{2},a) =$
$\emptyset$ sinon$, \emptyset$ sinon$.$

$a1 = a3$

$=_{a3} r_{1}$ on vérifie $\pi_{1} = \pi_{3}$
$a1$

$r_{0}$ accepte $\epsilon$

$a2=a$
$3 r_{2}$ on vérifie $\pi_{2} = \pi_{3}$

$a2 = a3$

**Figure 5** – Un automate non déterministe à trois états reconnaissant $L = \{m \in \Sigma_{3}^{\ast} \vert v_{1}(m) =$
$v_{3}(m)$ ou $v_{2}(m) = v_{3}(m)\}$. Chaque étiquette « $a_{i} = a_{j}$ » désigne les quatre lettres $a$ de $\Sigma_{3}$ vérifiant
cette égalité. Les trois états sont finaux.

Vérification. Un mot non vide est reconnu si et seulement s'il existe un calcul acceptant; un tel
calcul passe à la première lettre en $r_{1}$ ou en $r_{2}$ et y reste. Passer par $r_{1}$ impose $a_{1} = a_{3}$ pour toutes
les lettres, c'est-à-dire $\pi_{1}(m) = \pi_{3}(m)$, donc $v_{1}(m) = v_{3}(m)$; de même par $r_{2}$. Réciproquement, si
$\pi_{1}(m) = \pi_{3}(m)$ le calcul passant par $r_{1}$ existe. Enfin $\epsilon$ est reconnu ( $r_{0}$ est final) et appartient bien
à $L$ car $v_{1}(\epsilon) = v_{3}(\epsilon) = 0$. $\square$

**Commentaire du correcteur.** Le piège est le mot vide : $\epsilon \in L$, donc l'état initial doit être
final; un automate à trois états dont l'initial ne serait pas final rate $\epsilon$. Deuxième piège : croire
qu'il faut comparer des valeurs, alors que la remarque de la question 2 ramène l'égalité des valeurs
à l'égalité des lignes — c'est ce qui rend un automate fini possible ici, alors que la question 16
montrera qu'aucun automate ne peut tester un produit. Troisième remarque : le sujet dit « sans
justifier », mais quatre lignes de vérification coûtent peu et protègent contre un automate faux; en
revanche il ne faut pas y passer dix minutes. Enfin, on notera qu'un automate déterministe à trois
états conviendrait aussi (états : « les deux conditions tiennent encore », « seule $\pi_{1} = \pi_{3}$ tient », «
seule $\pi_{2} = \pi_{3}$ tient »), mais il faut alors un quatrième état puits, ou accepter l'incomplétude.

**Question 8**

**Stratégie.** Être déterministe complet, c'est vérifier $\vert\delta(q,a)\vert = 1$ pour tous les couples $(q,a)$ de
$Q \times \Sigma_{n}$. Il faut donc énumérer $\Sigma_{n}$ : c'est exactement ce que permet la bijection de la question 3, en
faisant parcourir à $x$ l'intervalle $\left[0,2^{n} -1\right]$. On construit chaque lettre une seule fois, puis on boucle
sur les états : le coût de `decompose` n'est ainsi payé qu'une fois par lettre.

**Rédaction.**
```
let est_deterministe_complet a =
let ok = ref true in
for x = 0 to pow2 a.n - 1 do (* x parcourt les 2^n lettres de Sigma_n *)
let lettre = decompose x a.n in
for q = 0 to a.k - 1 do
match a.delta q lettre with
| [_] -> () (* exactement un successeur *)
| _ -> ok := false (* 0 successeur, ou au moins 2 *)
```

`done`
`done;`
`!ok`

Correction. La question 2 assure que $x \mapsto$ `decompose x n` est une bijection de $\left[0,2^{n} - 1\right]$ sur
$\Sigma_{n}$ : la double boucle parcourt donc exactement une fois chaque couple $(q,a) \in Q \times \Sigma_{n}$. Le filtrage
`[_]` reconnaît les listes à un seul élément; `ok` passe à `false` dès qu'un couple viole $\vert\delta(q,a)\vert = 1$, et
reste à `true` sinon. C'est bien la définition de l'énoncé. $\square$

Complexité. La borne `pow2 a.n` est évaluée une seule fois, en $O(log n)$. Pour chacune des $2^{n} =$
$\vert\Sigma_{n}\vert$ valeurs de $x$ : un appel à `decompose` en $O(n)$, puis $\vert Q\vert$ itérations à coût $O(1)$ chacune (le
filtrage d'une liste sur son premier constructeur ne parcourt pas la liste, et l'appel à `delta` est
supposé élémentaire). Le coût total est

$O(log n) + \vert\Sigma_{n}\vert \times \bigl(O(n) + O(\vert Q\vert)\bigr) = O\bigl(\vert\Sigma_{n}\vert \times (n + \vert Q\vert)\bigr) \subseteq O\bigl(n \times \vert Q\vert \times \vert\Sigma_{n}\vert\bigr),$

la dernière inclusion venant de $n+\vert Q\vert \leq 2n\vert Q\vert$ pour $n \geq 1$ et $\vert Q\vert \geq 1$. La complexité demandée est
atteinte. $\square$

**Commentaire du correcteur.** Le point qui fait la différence est la justification demandée par
l'énoncé, et elle a deux subtilités. (i) Il faut dire que $\vert\Sigma_{n}\vert = 2^{n}$ et que l'énumération des lettres passe
par la bijection de la question 2 : sans cela, on ne sait même pas énumérer $\Sigma_{n}$. (ii) Il faut éviter
`List.length (a.delta q lettre) = 1`, qui parcourt toute la liste : si $\delta(q,a)$ peut contenir jusqu'à
$\vert Q\vert$ états, la complexité devient $O(n\vert Q\vert^{2}\vert\Sigma_{n}\vert)$ et sort du cadre demandé — le filtrage `[_]` est en
$O(1)$. Piège d'appel : `for x = 0 to pow2 a.n - 1`; écrire `for x = 0 to pow2 a.n` déborde d'une
lettre et déclenche l'assertion de `decompose`. Enfin, une sortie anticipée (exception ou boucle `while`)
est acceptable et ne change pas la complexité dans le pire cas.

**Question 9**

**Stratégie.** C'est la construction par sous-ensembles (déterminisation), au programme. On prend
pour états les parties de $Q$, l'état initial étant $\{q_{0}\}$, la transition étant l'union des images, et un
état étant final dès qu'il contient un état final de $\mathcal{A}$. On accompagne la construction du lemme
d'invariance qui la justifie, car la question 29 en aura besoin.

**Rédaction.** Soit $\mathcal{A} = (\Sigma,Q,q_{0},\delta,F)$ un automate fini non déterministe. On pose

$\mathcal{A}^{d} = \bigl(\Sigma, \mathcal{P}(Q), \{q_{0}\}, \delta^{d}, F^{d}\bigr), \delta^{d}(S,a) = \Bigl\{\bigcup_{q\in S} \delta(q,a)\Bigr\}, F^{d} = \{S \subseteq Q ; S \cap F /= \emptyset\}.$

(Avec la convention de l'énoncé, $\delta^{d}$ est à valeurs dans $\mathcal{P}(\mathcal{P}(Q))$ et renvoie toujours un singleton : $\mathcal{A}^{d}$
est déterministe complet.) Notons $\Delta(q,m) \subseteq Q$ l'ensemble des états accessibles depuis $q$ en lisant
$m$, et $\Delta^{d}(S,m)$ l'unique état de $\mathcal{A}^{d}$ atteint depuis $S$ en lisant $m$.
Lemme. Pour tout $S \subseteq Q$ et tout mot $m$ : $\Delta^{d}(S,m) = \bigcup_{q\in S} \Delta(q,m)$.
Preuve. Récurrence sur $\vert m\vert$. Si $m = \epsilon$, les deux membres valent $S$. Si $m = m^{\prime}a$ avec $a \in$
$\Sigma$ : par hypothèse de récurrence $\Delta^{d}(S,m ) = \bigcup_{q\in S} \Delta(q,m^{\prime}) =: T$, puis $\Delta^{d}(S,m) = \delta^{d}(T,a) =$
$\bigcup_{p\in T} \delta(p,a) = \bigcup_{q\in S} \bigcup_{p\in\Delta(q,m )}\prime \delta(p,a) = \bigcup_{q\in S}^{\prime} \Delta(q,m)$. $\square$

Conclusion. $m \in \mathcal{L}(\mathcal{A}^{d}) \Leftarrow\Rightarrow \Delta^{d}(\{q_{0}\},m) \in F^{d} \Leftarrow\Rightarrow \Delta(q_{0},m) \cap F /= \emptyset \Leftarrow\Rightarrow m \in \mathcal{L}(\mathcal{A})$. Donc
$\mathcal{A}^{d}$ est un automate déterministe complet reconnaissant $\mathcal{L}(\mathcal{A})$. $\square$

$a$

$a a,b$
$q_{1}$
$a$
sous-ensembles $a b$
$q0 \{q_{0}\} \{q_{1},q_{2}\} \emptyset$

$a$
$q_{2}$
$b$

$a \mathcal{A}^{d}$ (déterministe complet)
$\mathcal{A}$ (non déterministe)

**Figure 6** – Principe de la déterminisation : un état de $\mathcal{A}^{d}$ est l'ensemble des états où $\mathcal{A}$ « pourrait
se trouver ». L'ensemble vide joue le rôle de puits, ce qui assure la complétude; un état est final dès
qu'il contient un état final de $\mathcal{A}$.

**Commentaire du correcteur.** Question de cours : tout se joue sur la précision de l'énoncé
de la construction. Deux erreurs sont à éviter. La première est de prendre $F^{d} = \{S : S \subseteq F\}$ ou
$\{S : S\cap F /= \emptyset, S /= \emptyset\}$ : c'est bien l'intersection non vide qui convient, et l'ensemble vide n'est jamais
final, ce qui est automatique. La seconde est d'oublier de dire que l'automate obtenu est complet
— c'est pourtant ce dont on aura besoin en question 12. Enfin, l'énoncé donne des automates sans
$\epsilon$-transition : il n'y a donc pas de clôture à effectuer sur l'état initial. Si l'on souhaitait traiter le cas
général, il faudrait partir de la clôture de $\{q_{0}\}$ par $\epsilon$-transitions — le préciser vaut mieux que de le
supposer.

**Question 10**

**Stratégie.** La fonction calcule $\bigcup_{q\in S} \delta(q,\ell)$, où $S$ est donné par son vecteur caractéristique `etats`.
On alloue le tableau résultat à $0$, on parcourt les états présents et on marque tous leurs successeurs.

**Rédaction.**

`let union etats a lettre =`
`let t = Array.make a.k 0 in`
`for q = 0 to a.k - 1 do`
`if etats.(q) = 1 then`
```
List.iter (fun i -> t.(i) <- 1) (a.delta q lettre)
done;
t
```
Correction. À la fin, `t.(i) = 1` si et seulement si la case a été écrite, c'est-à-dire s'il existe $q$
**lettre**
avec `etats.(q)=1` et $i \in \delta(q,$ `lettre`$)$, autrement dit $q ----\rightarrow i$ : c'est la spécification demandée. Le
tableau est neuf, donc les autres cases valent $0$. $\square$

Complexité. $O(\vert Q\vert)$ pour l'allocation et le parcours, plus la somme des longueurs des listes
$\delta(q,$ `lettre`$)$ pour $q \in S$, soit $O(\vert Q\vert^{2})$ dans le pire cas (chaque liste peut contenir jusqu'à $\vert Q\vert$ états).

**Commentaire du correcteur.** Trois vigilances. D'abord ne pas modifier `etats` en place : l'appelant (question 11) réutilise ce tableau. Ensuite ne pas oublier Array.make a.k 0 — un tableau
partagé, obtenu par exemple par `Array.copy etats`, donnerait un résultat faux. Enfin, le type de
retour est bien `int array` de valeurs dans $\{0,1\}$, et non une liste d'états : c'est ce codage par vecteur
caractéristique qui rendra la question 11 possible, puisqu'il s'identifie à un élément de $\Sigma_{k}$.

**Question 11**

**Stratégie.** On applique la construction de la question 9. Le point technique est le codage des états :
une partie de $\left[0,k - 1\right]$ est exactement un vecteur caractéristique, c'est-à-dire un élément de $\Sigma_{k}$,
donc un entier de $\left[0,2^{k}-1\right]$ via la bijection de la question 2 — d'où l'indication d'utiliser `decompose`.
Une seule difficulté : l'énoncé impose que l'état initial porte le numéro $0$, alors que $\{q_{0}\}$ a pour code
$1$. On compose donc le codage avec la transposition qui échange $0$ et $1$.

**Rédaction.**
```
(* echange est une involution de [0, 2^k - 1] : elle transpose les codes 0 et 1,
de sorte que l'ensemble {q_0}, de code 1, reçoive le numéro d'état 0. *)
let echange x = if x = 0 then 1 else if x = 1 then 0 else x
```
`let determinise a =`
`let kd = pow2 a.k in`
```
let ens i = decompose (echange i) a.k in (* numéro d'état -> vecteur car. *)
let code t = (* vecteur car. -> numéro d'état *)
let x = ref 0 and p = ref 1 in
for q = 0 to a.k - 1 do
if t.(q) = 1 then x := !x + !p;
p := 2 * !p
done;
echange !x
in
let finaux = Array.make kd false in
for i = 0 to kd - 1 do
let s = ens i in
for q = 0 to a.k - 1 do
if s.(q) = 1 && a.finaux.(q) then finaux.(i) <- true
done
done;
{ k = kd ;
n = a.n ;
finaux = finaux ;
delta = (fun i lettre -> [ code (union (ens i) a lettre) ]) }
```
Correction. L'application $i \mapsto$ `ens i` est une bijection de $\left[0,2^{k} - 1\right]$ sur les parties de $\left[0,k - 1\right]$
(composée de la transposition `echange`, involutive, et de la bijection de la question 2); `code` en
est la réciproque. L'état $0$ code `decompose 1 a.k`, c'est-à-dire le vecteur caractéristique de $\{0\} =$
$\{q_{0}\}$ : l'état initial est bien l'état numéro $0$, comme l'exige l'énoncé. La fonction `delta` renvoie le
singleton contenant le code de $\bigcup_{q\in S} \delta(q,a)$ (question 10) : c'est $\delta^{d}$ de la question 9, et l'automate est
déterministe complet. Enfin `finaux.(i)` vaut `true` si et seulement si l'ensemble codé par $i$ rencontre
$F$. Par la question 9, $\mathcal{L}($ `determinise a`$) = \mathcal{L}($ `a`$)$. $\square$

Complexité. Construction du tableau `finaux` : $O(2^{k}\times k)$. Chaque appel à `delta` coûte $O(k)$ pour
`ens`, $O(k^{2})$ pour `union` et $O(k)$ pour `code`, soit $O(k^{2})$.

partie de $\{0,1,2\} \{0\} \{1\} \{0,1\} \{2\} \{0,2\} \cdot\cdot\cdot$
$\frac{\emptyset}{vecteur car. 000 100 010 110 001 101 \cdot\cdot\cdot}$

code binaire $t_{ra}0_{nsposition} 0 \leftrightarrow1_{1} 2 3 4 5 \cdot\cdot\cdot$

numéro d'état $1 0 2 3 4 5 \cdot\cdot\cdot$

**Figure 7** – Codage des états du déterminisé pour $k = 3$. Le vecteur caractéristique est lu comme
une lettre de $\Sigma_{k}$ (poids faible en tête, comme partout dans le sujet); la transposition finale n'échange
que les codes $0$ et $1$, de façon que $\{q_{0}\}$ porte le numéro $0$ imposé par l'énoncé.

**Commentaire du correcteur.** C'est la question de programmation la plus exigeante de la section,
et le détail qui la décide est la contrainte « l'état initial est toujours l'état $0$ », facile à oublier. Trois
solutions correctes existent : la transposition $0 \leftrightarrow 1$ retenue ici, le ou exclusif avec $1$ ( `x lxor 1`, qui
est aussi une involution), ou une renumérotation par table. Ce qui serait faux, c'est de numéroter les
parties dans l'ordre naturel en espérant que $\{q_{0}\}$ tombe en $0$. Deuxième piège : l'énoncé demande un
automate déterministe complet ; `delta` doit donc renvoyer une liste à un élément pour toute lettre,
y compris quand l'ensemble atteint est vide — l'ensemble vide est un état légitime (numéro $1$ après
transposition), c'est le puits. Troisième piège : la taille $2^{k}$ est exponentielle, mais l'énoncé autorise
explicitement une mémoire infinie; il n'y a donc pas lieu de chercher à n'engendrer que les états
accessibles, même si c'est ce qu'on ferait en pratique.

**Question 12**

**Stratégie.** Le complémentaire s'obtient en échangeant états finaux et non finaux, mais seulement
si l'automate est déterministe complet : c'est la seule situation où chaque mot possède exactement
un calcul. On teste donc la propriété avec la question 8 et, à défaut, on déterminise avec la question
11.

**Rédaction.**

`let complementaire a =`
```
let d = if est_deterministe_complet a then a else determinise a in
{ k = d.k ;
n = d.n ;
finaux = Array.map not d.finaux ; (* tableau neuf : d n'est pas modifié *)
delta = d.delta }
```
Correction. Soit $d$ l'automate déterministe complet obtenu (par la question 11 si nécessaire), qui
vérifie $\mathcal{L}(d) = \mathcal{L}($ `a`$)$. Comme $d$ est déterministe complet, pour tout mot $m$ sur $\Sigma_{n}$ il existe un unique
calcul de $d$ étiqueté par $m$; notons $p(m)$ son état d'arrivée. Alors

$m \in \mathcal{L}($ `complementaire a`$) \Leftarrow\Rightarrow p(m) \in/ F_{d} \Leftarrow\Rightarrow m \in/ \mathcal{L}(d) \Leftarrow\Rightarrow m \in \mathcal{L}($ `a`$).$

L'automate renvoyé reconnaît donc le complémentaire de $\mathcal{L}($ `a`$)$ dans $\Sigma_{n}^{\ast}$. $\square$

**Commentaire du correcteur.** L'erreur emblématique de cette question — et sans doute la plus
fréquente de tout le sujet — est d'échanger les états finaux sans déterminiser ni compléter. Un
contre-exemple d'une ligne suffit à s'en convaincre et mérite de figurer sur la copie : soit l'automate
$(_{0}^{0}) (_{1}^{1})$
à un seul état $s_{0}$, initial et final, muni des seules transitions $s_{0} --\rightarrow s_{0}$ et $s_{0} --\rightarrow s_{0}$ ; il reconnaît
$\{m \in \Sigma_{2}^{\ast} \vert \pi_{1}(m) = \pi_{2}(m)\}$. En échangeant les finaux on obtient $F = \emptyset$, donc le langage vide,

qui n'est certainement pas le complémentaire. La raison est générale : sur un automate incomplet,
un mot sans aucun calcul est refusé par les deux automates. Deuxième vigilance : ne pas muter le
tableau `finaux` de l'automate d'entrée — `Array.map` alloue un tableau neuf, c'est le bon réflexe.
Troisième remarque : le test de la question 8 est un luxe; déterminiser systématiquement serait
correct, mais ferait passer un automate déjà déterministe de $k$ à $2^{k}$ états.

**Question 13**

**Stratégie.** Automate produit : on fait fonctionner les deux automates en parallèle sur le même
mot, l'état courant étant le couple des deux états courants. Un mot est accepté quand les deux
composantes terminent dans un état final. Aucune hypothèse de déterminisme n'est nécessaire, à la
différence de la question 12.

**Rédaction.** Soient $\mathcal{A}_{1} = (\Sigma_{n},Q_{1},q_{1},\delta_{1},F_{1})$ et $\mathcal{A}_{2} = (\Sigma_{n},Q_{2},q_{2},\delta_{2},F_{2})$. On pose

$\mathcal{A}_{\cap} = \bigl(\Sigma_{n}, Q_{1} \times Q_{2}, (q_{1},q_{2}), \delta, F_{1} \times F_{2}\bigr), \delta\bigl((p,q),a\bigr) = \delta_{1}(p,a) \times \delta_{2}(q,a).$

Correction. Notons $\Delta_{i}$ (resp. $\Delta$) la fonction d'accessibilité par un mot dans $\mathcal{A}_{i}$ (resp. $\mathcal{A}_{\cap}$).
Montrons par récurrence sur $\vert m\vert$ que $\Delta\bigl((p,q),m\bigr) = \Delta_{1}(p,m) \times \Delta_{2}(q,m)$. Pour $m = \epsilon$, les deux
membres valent $\{(p,q)\} = \{p\} \times \{q\}$. Pour $m = m^{\prime}a$ :

$\Delta\bigl((p,q),m\bigr) = \bigcup_{(p^{\prime},q^{\prime})\in\Delta((p,q),m^{\prime})}\delta\bigl((p^{\prime},q^{\prime}),a\bigr) = \bigcup_{p^{\prime}\in\Delta1(p,m^{\prime})} \bigcup_{q^{\prime}\in\Delta2(q,m^{\prime})}\delta_{1}(p^{\prime},a) \times \delta_{2}(q^{\prime},a)$

$\Bigl( \prime \Bigr) \Bigl( \prime \Bigr)$
$= \bigcup_{p^{\prime}\in\Delta1(p,m^{\prime})}\delta_{1}(p ,a) \times \bigcup_{q^{\prime}\in\Delta2(q,m^{\prime})}\delta_{2}(q ,a) = \Delta_{1}(p,m) \times \Delta_{2}(q,m),$

la dernière égalité parce qu'une union de produits indexée par un produit est le produit des unions.
Enfin, pour deux ensembles $R_{1} \subseteq Q_{1}$, $R_{2} \subseteq Q_{2}$ : $(R_{1} \times R_{2}) \cap (F_{1} \times F_{2}) /= \emptyset \Leftarrow\Rightarrow R_{1} \cap F_{1} /= \emptyset$ et
$R_{2} \cap F_{2} /= \emptyset$. Appliqué à $R_{i} = \Delta_{i}(q_{i},m)$, cela donne

$m \in \mathcal{L}(\mathcal{A}_{\cap}) \Leftarrow\Rightarrow m \in \mathcal{L}(\mathcal{A}_{1})$ et $m \in \mathcal{L}(\mathcal{A}_{2}),$

c'est-à-dire $\mathcal{L}(\mathcal{A}_{\cap}) = \mathcal{L}(\mathcal{A}_{1}) \cap \mathcal{L}(\mathcal{A}_{2})$. $\square$

$(p0,q1) a (p1,q1) a (p2,q1)$
$\delta\bigl((p,q),a\bigr) = \delta_{1}(p,a) \times \delta_{2}(q,a)$ **:**
$c^{omposante}$ **les deux automates avancent**
$\mathcal{A}2 a$ simultanément**, chacun sur**
$(_{p0,q0)} a (_{p1,q0)} a (_{p2,q0)}$ **sa propre composante.**

**composante** $\mathcal{A}1$

**Figure 8** – Automate produit : les états forment une grille $Q_{1} \times Q_{2}$, une lettre fait avancer les deux
coordonnées en même temps. Les états finaux sont les cases $F_{1} \times F_{2}$.

**Commentaire du correcteur.** Question de cours, mais deux précisions font la différence. La
première : $F_{1} \times F_{2}$ pour l'intersection — pour l'union il faudrait $(F_{1} \times Q_{2})\cup(Q_{1} \times F_{2})$, et beaucoup
de copies confondent les deux, d'autant que l'union est aussi obtenable par le produit. La seconde :
la construction produit ne demande aucun déterminisme, contrairement au complémentaire; le dire
explicitement montre qu'on a compris pourquoi la question 12 exigeait un détour par la déterminisation. Enfin, la preuve gagne à s'appuyer sur l'identité ensembliste $(R_{1} \times R_{2}) \cap (F_{1} \times F_{2}) /= \emptyset \Leftarrow\Rightarrow$
$R_{1} \cap F_{1} /= \emptyset$ et $R_{2} \cap F_{2} /= \emptyset$, qui n'est pas valable pour une partie quelconque de $Q_{1} \times Q_{2}$ : c'est bien
parce que l'ensemble des états accessibles est un produit que l'argument fonctionne.

## 3. Opérations arithmétiques

**Question 14**

**Stratégie.** L'addition binaire poids faible en tête se fait « à la main » de la maternelle : on
additionne colonne par colonne en propageant une retenue. La retenue vaut $0$ ou $1$ : c'est exactement
l'information à mémoriser, d'où deux états. Un mot est accepté quand la retenue finale est nulle,
faute de quoi la somme déborde au-delà de la longueur du mot.

**Rédaction.** On pose $\mathcal{A}_{+} = (\Sigma_{3},\{r_{0},r_{1}\},r_{0},\delta_{+},\{r_{0}\})$, où $r_{c}$ signifie « la retenue courante vaut $c$
», et où, pour $a = (\alpha,\beta,\sigma)^{T} \in \Sigma_{3}$ :

$\delta_{+}(r_{c},a) = \left\{\right\}\{r_{c}\prime\}$ avec $c^{\prime} = \frac{\alpha + \beta + c - \sigma}{2}$ si $\sigma \equiv \alpha + \beta + c [2],$

$\right\}\left\{\emptyset$ sinon.

$(\alpha,\beta,\sigma)^{T} \prime$
Autrement dit, on autorise la transition $r_{c} -----\rightarrow r_{c}\prime$ exactement quand $\alpha + \beta + c = \sigma + 2c$ .
Explicitement :

$(0,0,0)^{T}$, $(1,0,1)^{T}$, $(0,1,1)^{T} (1,0,0)^{T}$, $(0,1,0)^{T}$, $(1,1,1)^{T}$
$(1,1,0)^{T}$

$r_{0} r_{1}$

$(0,0,1)^{T}$

retenue $0$ retenue $1$
(état final) (état non final)

**Figure 9** – L'automate $\mathcal{A}_{+}$ de l'addition sur $\Sigma_{3}$ : l'état mémorise la retenue, la lettre $(\alpha,\beta,\sigma)^{T}$
n'est autorisée que si $\alpha + \beta + c = \sigma + 2c^{\prime}$. Les quatre lettres non listées à partir d'un état donné
n'ont pas de transition : le mot est rejeté. L'état final unique $r_{0}$ traduit « pas de retenue résiduelle
».

**Commentaire du correcteur.** Trois pièges. Le premier : oublier que la lecture se fait poids faible
en tête; avec la convention inverse, la retenue se propagerait de droite à gauche et aucun automate
fini à deux états ne conviendrait (il faudrait lire le mot à l'envers). Le deuxième : rendre $r_{1}$ final. Le
mot $(1,1,0)^{T}$ donne $v_{1} = v_{2} = 1$, $v_{3} = 0$ et $1 + 1 /= 0$ : il ne doit pas être accepté, alors qu'il mène
en $r_{1}$. Le troisième : vouloir compléter l'automate avec un puits — c'est licite mais inutile, l'énoncé
demande deux états et l'absence de transition suffit à rejeter. Vérification de sécurité : $\epsilon$ est accepté
et $0 + 0 = 0$; $(1,0,1)^{T}$ est accepté et $1 + 0 = 1$; $(1,1,0)^{T}(0,0,1)^{T}$ est accepté et $1 + 1 = 2$.

**Question 15**

**Stratégie.** On démontre l'invariant qui a servi à construire l'automate : après lecture de $t$ lettres, il
existe un calcul si et seulement si la somme des deux premières lignes et la troisième ligne coïncident
« à une retenue de poids $2^{t}$ près », et cette retenue est alors l'indice de l'état atteint. La double
implication est essentielle : le sens direct donne la correction, le sens réciproque interdit qu'un mot
de $L_{+}$ soit rejeté faute de transition. Le point clé du sens réciproque est l'encadrement $\vert A_{t}-B_{t}\vert < 2^{t}$,
qui force la retenue à valoir $0$ ou $1$.

**Rédaction.** Soit $m = m_{0}m_{1} \cdot\cdot\cdot m_{\ell-1}$ un mot de $\Sigma_{3}^{\ast}$, avec $m_{t} = (\alpha_{t},\beta_{t},\sigma_{t})^{T}$. Pour $0 \leq t \leq \ell$,
posons
$A_{t} = \sum_{j<t}^{j}2 \alpha_{j}, B_{t} = \sum_{j<t}^{j}2 \beta_{j}, S_{t} = \sum_{j<t}^{j}2 \sigma_{j},$

de sorte que $A_{\ell} = v_{1}(m)$, $B_{\ell} = v_{2}(m)$, $S_{\ell} = v_{3}(m)$, et $0 \leq A_{t},B_{t},S_{t} \leq 2^{t} - 1$.

Propriété $\mathcal{P}(t)$. Il existe un calcul de $\mathcal{A}_{+}$ depuis $r_{0}$ étiqueté par $m_{0} \cdot\cdot\cdot m_{t-1}$ si et seulement s'il
existe $c \in \{0,1\}$ tel que $A_{t} +B_{t} = S_{t} +2^{t}c$; un tel $c$ est alors unique, le calcul est unique et son état
d'arrivée est $r_{c}$.
Preuve par récurrence sur $t$. Pour $t = 0$ : le calcul vide existe et arrive en $r_{0}$, et $A_{0} + B_{0} = 0 =$
$S_{0} + 2^{0} \times 0$; l'unicité de $c$ vient de $2^{0}c = 0 \Rightarrow c = 0$.

Supposons $\mathcal{P}(t)$ et posons $(\alpha,\beta,\sigma) = m_{t}$.
$(\Rightarrow)$ Si un calcul existe sur $m_{0} \cdot\cdot\cdot m_{t}$, sa restriction aux $t_{m}$ premières lettres est un calcul arrivant,
$t t \prime \prime$
par $\mathcal{P}(t)$, en $r_{c}$ avec $A_{t} + B_{t} = S_{t} + 2 c$, et la transition $r_{c} --\rightarrow r_{c}$ existe, donc $\alpha + \beta + c = \sigma + 2c$ .
Alors
$A_{t+1} + B_{t+1} = A_{t} + B_{t} + 2^{t}(\alpha + \beta) = S_{t} + 2^{t}\bigl(c + \alpha + \beta\bigr) = S_{t} + 2^{t}\bigl(\sigma + 2c^{\prime}\bigr) = S_{t+1} + 2^{t+1}c^{\prime}.$

$(\Leftarrow)$ Réciproquement, supposons $A_{t+1} + B_{t+1} = S_{t+1} + 2^{t+1}c^{\prime}$ avec $c^{\prime} \in \{0,1\}$. En reportant
$A_{t+1} = A_{t} + 2^{t}\alpha$ (et de même pour $B$ et $S$), il vient $A_{t} + B_{t} = S_{t} + 2^{t}c$ où l'on a posé $c :=$
$\sigma - \alpha - \beta + 2c^{\prime} \in \mathbb{Z}$. Montrons $c \in \{0,1\}$ : comme $A_{t},B_{t} \geq 0$ et $S_{t} \leq 2^{t} - 1$,

$2^{t}c = A_{t} + B_{t} - S_{t} \geq -(2^{t} - 1) > -2^{t} =\Rightarrow c \geq 0,$

et comme $A_{t} + B_{t} \leq 2(2^{t} - 1)$ et $S_{t} \geq 0$,

$2^{t}c \leq 2^{t+1} - 2 < 2^{t+1} =\Rightarrow c \leq 1.$

Par $\mathcal{P}(t)$, le calcul sur $m_{0} \cdot\cdot\cdot m_{t-1}$ existe et arrive en $r_{c}$ ; et l'égalité $\alpha + \beta + c = \sigma + 2c^{\prime}$ (qui
n'e $s_{m}$ t qu'une réécriture de la définition de $c$) est précisément la condition d'existence de la transition
$t \prime \prime$
$r_{c} --\rightarrow r_{c}$ . Le calcul se prolonge donc jusqu'en $r_{c}$ .
L'unicité de $c^{\prime}$ à l'étape $t + 1$ vient de $2^{t+1}c^{\prime} = A_{t+1} + B_{t+1} - S_{t+1}$, et l'unicité du calcul du
déterminisme de $\mathcal{A}_{+}$. D'où $\mathcal{P}(t + 1)$.
Conclusion. Appliquons $\mathcal{P}(\ell)$. Si $m$ est reconnu, le calcul existe et arrive dans l'unique état final
$r_{0}$, donc $v_{1}(m)+v_{2}(m) = A_{\ell} +B_{\ell} = S_{\ell} +2^{\ell} \times0 = v_{3}(m)$, soit $m \in L_{+}$. Réciproquement si $m \in L_{+}$,
alors $A_{\ell} + B_{\ell} = S_{\ell} + 2^{\ell} \times 0$, donc le calcul existe et, par unicité de $c$, arrive en $r_{0}$ : $m$ est reconnu.
Ainsi $\mathcal{L}(\mathcal{A}_{+}) = L_{+}$. $\square$

**Commentaire du correcteur.** C'est la question de rédaction la plus exigeante de la section 3,
et le piège est d'y démontrer une seule implication. Beaucoup de copies écriront le calcul $(\Rightarrow)$, qui
est facile, et concluront : il manque alors la garantie qu'aucun mot de $L_{+}$ n'est rejeté par absence de
transition. C'est le sens $(\Leftarrow)$, et il repose sur l'encadrement $-2^{t} < A_{t} + B_{t} - S_{t} < 2^{t+1}$ qui force la
retenue à rester binaire — l'argument mérite d'être écrit noir sur blanc. Deuxième piège : formuler
l'invariant sur les valeurs $v_{i}$ du préfixe sans le facteur $2^{t}$ devant la retenue; la retenue sortant du rang
$t$ pèse $2^{t}$, l'oublier fausse toute la récurrence. Enfin, on peut se dispenser de traiter le déterminisme
de $\mathcal{A}_{+}$ : il est visible sur la figure, mais le mentionner justifie de parler « du » calcul.

**Question 16**

**Stratégie.** La réponse est non. L'outil au programme pour prouver la non-reconnaissabilité est
le lemme de l'étoile. On choisit donc un mot de $L_{\times}$ long, dont le début est constitué de colonnes
nulles : le facteur pompé sera nécessairement fait de colonnes nulles, et pomper décale les trois lignes
de façon dissymétrique — $v_{1}$ et $v_{2}$ sont chacune multipliées par $2^{\lambda}$, donc leur produit par $2^{2\lambda}$, tandis
que $v_{3}$ ne l'est que par $2^{\lambda}$.

**Rédaction.** Supposons par l'absurde $L_{\times}$ reconnaissable, et soit $\mathcal{A}$ un automate à $N$ états le
reconnaissant. Posons $p = N$ et considérons le mot $m \in \Sigma_{3}^{\ast}$ de longueur $2p + 1$ défini par

$\pi_{1}(m) = 0^{p} 10^{p}, \pi_{2}(m) = 0^{p} 10^{p}, \pi_{3}(m) = 0^{2p} 1.$

Alors $v_{1}(m) = v_{2}(m) = 2^{p}$ et $v_{3}(m) = 2^{2p} = v_{1}(m) \times v_{2}(m)$ : $m \in L_{\times}$, et $\vert m\vert = 2p + 1 \geq N$.
Le lemme de l'étoile fournit une factorisation $m = xyz$ avec $\vert xy\vert \leq N \leq p$, $y /= \epsilon$ et $xy^{i}z \in L_{\times}$
pour tout $i \in \mathbb{N}$. Comme $\vert xy\vert \leq p$, le facteur $y$ est contenu dans le préfixe formé des $p$ premières
lettres de $m$, qui sont toutes égales à la lettre nulle $0_{3}$. Donc $y = 0_{3}^{\lambda}$ avec $\lambda = \vert y\vert \geq 1$, et $xy^{2}z$
s'obtient en insérant $\lambda$ colonnes nulles supplémentaires avant les positions $p$ et $2p$ des trois lignes :

$\pi_{1}(xy^{2}z) = 0^{p+\lambda} 10^{p}, \pi_{2}(xy^{2}z) = 0^{p+\lambda} 10^{p}, \pi_{3}(xy^{2}z) = 0^{2p+\lambda} 1.$

Ainsi $v_{1}(xy^{2}z) = v_{2}(xy^{2}z) = 2^{p+\lambda}$ et $v_{3}(xy^{2}z) = 2^{2p+\lambda}$, d'où

$v_{1}(xy^{2}z) \times v_{2}(xy^{2}z) = 2^{2p+2\lambda} /= 2^{2p+\lambda} = v_{3}(xy^{2}z)$ puisque $\lambda \geq 1.$

Donc $xy^{2}z \in/ L_{\times}$, ce qui contredit le lemme de l'étoile. Conclusion :

$L_{\times}$ n'est pas reconnaissable.

$\square$

$xy$, avec $\vert xy\vert \leq N \leq p$ : $y$ ne contient que des colonnes nulles

$\pi1 0\cdot\cdot\cdot0 1 0\cdot\cdot\cdot0 0 v1 = 2^{p}$
$\pi_{2} v_{2} = 2^{p}$
$\frac{0\cdot\cdot\cdot0 1 0\cdot\cdot\cdot0 0}{0\cdot\cdot\cdot0 0 0\cdot\cdot\cdot0 1} 2_{p}$
$\pi_{3} v_{3} = 2$

$p$ lettres nulles

**Figure 10** – Le mot choisi pour le lemme de l'étoile. Le préfixe de longueur $p$ n'est fait que de
colonnes nulles : pomper y insère des zéros de poids faible, ce qui multiplie $v_{1}$, $v_{2}$ et $v_{3}$ par $2^{\lambda}$. Le
produit $v_{1}v_{2}$ est donc multiplié par $2^{2\lambda}$ et l'égalité est détruite.

**Remarque.** Le même argument, appliqué au mot de $\Sigma_{2}^{\ast}$ de longueur $2p + 1$ tel que $\pi_{1} = 0^{p}10^{p}$ et
$\pi_{2} = 0^{2p}1$ (les deux lignes ont bien la même longueur, comme l'exige la définition d'un mot sur $\Sigma_{2}$),
montre que le langage $\{m \in \Sigma_{2}^{\ast} \vert v_{2}(m) = v_{1}(m)^{2}\}$ n'est pas reconnaissable : la non-reconnaissabilité
tient au caractère non linéaire de l'opération, pas au nombre de lignes. C'est la raison profonde pour
laquelle l'arithmétique de Presburger, qui exclut la multiplication, sera décidable en section 5, alors
que l'arithmétique complète ne l'est pas.

**Commentaire du correcteur.** Question courte mais très rentable, à ne pas manquer. Le piège
principal est le choix du mot : il faut que le facteur pompé tombe forcément dans une zone de
colonnes nulles, sinon le calcul des nouvelles valeurs devient inextricable. Placer $p \geq N$ colonnes
nulles en tête est la ruse à retenir. Deuxième piège : appliquer le lemme dans le mauvais sens. Le
lemme donne une propriété nécessaire ; on l'utilise donc par contraposée, en exhibant un mot de $L_{\times}$
dont aucune factorisation admissible ne se pompe — ici toutes les factorisations admissibles ont $y$
nul, ce qui est justement le point à écrire. Troisième piège : oublier de traiter le quantificateur «
pour toute factorisation » et se contenter d'une factorisation particulière; la contrainte $\vert xy\vert \leq N$ est
là pour rendre le raisonnement uniforme. Enfin, un argument de cardinalité (« il y a une infinité de
produits ») ne prouve rien : le langage $L_{+}$ est tout aussi infini et pourtant reconnaissable.

## 4. Arithmétique de Presburger

Rappel des contraintes syntaxiques : un terme est une variable ou une somme de termes; il n'y
a donc **aucune constante** dans le langage. Toute mention de $0$, de $1$ ou d'un entier $n$ devra être
définie par une formule.

**Question 17**

**Stratégie.** « $x$ est divisible par $2$ » s'écrit « il existe $y$ tel que $x = y + y$ », et tout est disponible :
$y + y$ est un terme, l'égalité est atomique, $\exists$ est autorisé. Comme les variables sont à valeurs dans
$\mathbb{N}$, il n'y a pas à se soucier d'un quotient négatif.

**Rédaction.**
$\frac{div_{2}(x) := \exists y. x = y + y}{a avec a(x) = k \in \mathbb{N} : si \left[div}$

Justification. Pour une assignation $2(x)\right]_{a}$ est vrai, il existe $j \in \mathbb{N}$ avec
$k = 2j$, donc $2 \vert k$. Réciproquement si $2 \vert k$, alors $j = k/2$ est un entier naturel et témoigne de la
formule. La variable $y$ est liée, $x$ est la seule variable libre. $\square$

**Commentaire du correcteur.** Question de démarrage, deux lignes suffisent. Le seul écueil serait
d'écrire $\exists y. x = 2 \times y$ (la multiplication n'existe pas dans le langage) ou $\exists y. x = y \times 2$ : il faut voir
le doublement comme une addition. On peut aussi remarquer que le sujet demande une formule à
une variable libre : préciser que $y$ est liée et $x$ libre coûte une demi-ligne et montre qu'on a lu les
définitions.

**Question 18**

**Stratégie.** L'entier $n$ ne peut pas apparaître comme terme : il faut le caractériser logiquement. On
définit d'abord $0$ (le seul entier idempotent pour l'addition : $z = z + z$), puis $1$ (le seul entier non
nul qui ne se décompose pas en somme de deux entiers non nuls), et enfin $x = n$ s'écrit « $x$ est la
somme de $n$ copies de $1$ ».

**Rédaction.** Posons, pour $z$ et $u$ des variables :

$zero(z) := \bigl(z = z + z\bigr), un(u) := \neg zero(u) \wedge \forall s.\forall t. \Bigl(u = s + t \rightarrow \bigl(zero(s) \vee zero(t)\bigr)\Bigr).$

Ces deux formules caractérisent bien $0$ et $1$. Dans $\mathbb{N}$, $z = z + z$ équivaut à $z = 0$. Ensuite, si
$u = 1$ et $1 = s + t$ avec $s,t \in \mathbb{N}$, alors $\{s,t\} = \{0,1\}$ et l'un des deux est nul : $un(1)$ est vraie.
Réciproquement, si $u \geq 2$, la décomposition $u = 1 + (u - 1)$ a ses deux termes non nuls, donc $un(u)$
est fausse; et $un(0)$ est fausse par le premier facteur. Donc $un(u)$ est vraie si et seulement si $u = 1$.
On définit alors, pour $n \in \mathbb{N}$ :

$f_{0}(x) := \bigl(x = x + x\bigr), f_{n}(x) := \exists u. \Bigl(un(u) \wedge x = u\{ + u +\}\{\cdot\cdot\cdot + u\}\Bigr) (n \geq 1).$

$n$ termes

Justification. Pour $n = 0$ : $\left[f_{0}(x)\right]_{a}$ est vrai si et seulement si $a(x) = 0$. Pour $n \geq 1$ : la formule est
vraie pour l'assignation $a$ si et seulement s'il existe $u \in \mathbb{N}$ valant $1$ (par la caractérisation ci-dessus)
tel que $a(x) = nu = n$, c'est-à-dire si et seulement si $a(x) = n$. Le terme $u + \cdot\cdot\cdot + u$ est licite (une
somme de $n$ variables est un terme, l'associativité rendant le parenthésage indifférent), les variables
$u,s,t$ sont fraîches et liées, et $x$ est la seule variable libre. $\square$

**Commentaire du correcteur.** Le piège est annoncé par l'énoncé lui-même (« $n$ n'est pas un
terme »), et il en cache un second : $1$ non plus n'est pas un terme, si bien qu'écrire $x = 1+1+\cdot\cdot\cdot+1$
est tout aussi interdit. Il faut donc deux définitions préalables, $0$ puis $1$, et c'est là que se joue la
question. Une variante correcte et plus courte pour $un$ : « $u$ est non nul et minore tout entier non
nul », soit $\neg zero(u)\wedge\forall v.(\neg zero(v) \rightarrow \exists w. v = u+w)$. Autre piège : ne pas traiter le cas $n = 0$, pour
lequel la formule générale $\exists u.(un(u)\wedge x =$ somme vide$)$ n'a pas de sens. Enfin, la copie doit justifier
l'équivalence, pas seulement exhiber la formule : c'est un exercice de sémantique.

**Question 19**

**Stratégie.** Récurrence structurelle sur les formules, avec trois familles de réécritures : les équivalences classiques pour éliminer $\vee$, $\rightarrow$ et $\forall$; puis l'aplatissement des atomes, où l'on nomme par
des variables fraîches, quantifiées existentiellement, toutes les sommes partielles. La correction de ce
dernier point repose sur un lemme du témoin unique : $\exists z.(z = t\wedge\psi)$ équivaut à $\psi$ où $z$ est remplacé
par $t$, dès que $z$ est fraîche.

**Rédaction.** Lemme 1 (forme des termes). Tout terme $t$ s'écrit $t = y_{1} + y_{2} + \cdot\cdot\cdot + y_{p}$ avec $p \geq 1$
et $y_{1},...,y_{p}$ des variables (non nécessairement distinctes). Preuve : récurrence structurelle. Une
variable est de cette forme avec $p = 1$; si $t_{1}$ et $t_{2}$ le sont, leur somme aussi, par concaténation des
deux listes et associativité. $\square$

Lemme 2 (témoin unique). Soient $t$ un terme, $\psi$ une formule et $z$ une variable n'apparaissant pas
dans $t$ ni dans $\psi$. Alors $\exists z.\bigl(z = t \wedge \psi\bigr)$ et $\psi[t/z]$ sont équivalentes. Preuve : pour toute assignation
$a$ des variables libres, le seul $z$ possible est la valeur de $t$ sous $a$, qui existe dans $\mathbb{N}$ et est unique; les
deux formules ont donc la même valeur de vérité. $\square$

Aplatissement d'un atome. Soit un atome $t_{1} = t_{2}$, avec par le lemme 1 $t_{1} = y_{1} + \cdot\cdot\cdot + y_{p}$ et
$t_{2} = y_{1}^{\prime} + \cdot\cdot\cdot + y_{q}^{\prime}$. Choisissons des variables fraîches $z_{2},...,z_{p}$ et $z_{2}^{\prime},...,z_{q}^{\prime}$ (l'ensemble $V$ est infini)
et posons

$Plat(t_{1} = t_{2}) := \exists z_{2} \cdot\cdot\cdot\exists z_{p} \exists z_{2}^{\prime} \cdot\cdot\cdot\exists z_{q}^{\prime} \Bigl(\bigwedge_{r=2}^{p}\bigl(z_{r} = z_{r-1} + y_{r}\bigr) \wedge \bigwedge_{s=2}^{q}\bigl(z_{s}^{\prime} = z_{s-1}^{\prime} + y_{s}^{\prime}\bigr) \wedge Z = Z^{\prime}\Bigr),$

avec les conventions $z_{1} := y_{1}$, $z_{1}^{\prime} := y_{1}^{\prime}$, $Z := z_{p}$ et $Z^{\prime} := z_{q}^{\prime}$ (donc $Z = y_{1}$ si $p = 1$). Chaque
conjonction est de la forme « variable $=$ variable $+$ variable » ou « variable $=$ variable » : la contrainte
(iii) est respectée. En appliquant $p-1+q-1$ fois le lemme 2, de l'intérieur vers l'extérieur, la formule
est équivalente à $y_{1} +\cdot\cdot\cdot+y_{p} = y_{1}^{\prime} +\cdot\cdot\cdot+y_{q}^{\prime}$, c'est-à-dire à l'atome de départ; et les variables libres
sont inchangées.
Transformation $S$. On définit $S(\varphi)$ par récurrence structurelle :

$S(t_{1} = t_{2}) := Plat(t_{1} = t_{2}), S(\neg\varphi) := \neg S(\varphi),$
$S(\varphi_{1} \wedge \varphi_{2}) := S(\varphi_{1}) \wedge S(\varphi_{2}), S(\exists x.\varphi) := \exists x.S(\varphi),$
$S(\varphi_{1} \vee \varphi_{2}) := \neg\bigl(\neg S(\varphi_{1}) \wedge \neg S(\varphi_{2})\bigr), S(\varphi_{1} \rightarrow \varphi_{2}) := \neg\bigl(S(\varphi_{1}) \wedge \neg S(\varphi_{2})\bigr),$
$S(\forall x.\varphi) := \neg\exists x.\neg S(\varphi).$

Conclusion. Montrons par récurrence structurelle que, pour toute formule $\varphi$, $S(\varphi)$ est sous forme
simple et équivalente à $\varphi$.
— Atomes : traité ci-dessus (forme simple et équivalence par le lemme 2).
— $\neg$, $\wedge$, $\exists$ : la propriété (i)–(iii) est stable par ces trois constructeurs, et l'équivalence se transmet
car la valeur de vérité de $\neg\varphi$, $\varphi_{1} \wedge \varphi_{2}$, $\exists x.\varphi$ ne dépend des sous-formules que par leur valeur de
vérité (pour $\exists$ : pour chaque valeur assignée à $x$).

— $\vee$ et $\rightarrow$ : pour toute assignation, $\varphi_{1} \vee \varphi_{2}$ et $\neg(\neg\varphi_{1} \wedge \neg\varphi_{2})$ ont la même valeur de vérité (lois de
De Morgan, la logique étant à deux valeurs), de même que $\varphi_{1} \rightarrow \varphi_{2}$ et $\neg(\varphi_{1} \wedge \neg\varphi_{2})$; on conclut
avec l'hypothèse de récurrence.
— $\forall$ : pour toute assignation, $\forall x.\varphi$ est vraie si et seulement si aucune valeur de $x$ ne rend $\varphi$ fausse,
c'est-à-dire si et seulement si $\neg\exists x.\neg\varphi$ est vraie.
Toute formule de Presburger est donc équivalente à une formule sous forme simple. $\square$

$+$

$a^{platissement} \exists z_{2}. \exists z_{3}. \bigl(z_{2} = x + y \wedge z_{3} = z_{2} + z \wedge z_{3} = w\bigr)$
$x +$

pour l'atome $x + (y + z) = w$
$y z$

chaque conjonct est de la forme imposée :
terme $x + (y + z)$
« variable $=$ variable $+$ variable ».

**Figure 11** – Mise sous forme simple d'un atome : l'arbre du terme est linéarisé en une chaîne de
sommes partielles nommées par des variables fraîches, quantifiées existentiellement. Chaque variable
fraîche n'a qu'un seul témoin possible, ce qui préserve la valeur de vérité (lemme 2).

**Commentaire du correcteur.** Question longue, et sans doute l'une des plus discriminantes du
sujet, parce qu'elle demande trois choses là où beaucoup de copies n'en verront qu'une. La première,
facile, est l'élimination de $\vee$, $\rightarrow$ et $\forall$. La deuxième, souvent oubliée, est la condition (iii) sur les
atomes : c'est elle qui impose le travail sur les termes, et c'est elle qui rendra la section 5 possible,
puisque les seuls automates de base fournis reconnaissent $v_{i} = v_{j}$ et $v_{i} + v_{j} = v_{k}$. La troisième est
la justification de l'aplatissement : sans le lemme du témoin unique, remplacer $x + (y + z) = w$
par une conjonction quantifiée n'est pas évidemment innocent. Deux pièges de rédaction : ne pas
prendre de variables fraîches (on écraserait une variable libre du contexte), et oublier de vérifier que
la transformation préserve l'ensemble des variables libres — l'énoncé définit l'équivalence pour deux
formules de mêmes variables libres.

**Question 20**

**Stratégie.** Le séquent à prouver est une implication d'implication : deux règles $\rightarrow_{i}$ mettent tout
dans le contexte, et il reste $\varphi(x) \vee \psi(y), \neg\varphi(x) \dashv \psi(y)$. On élimine alors la disjonction : dans la
branche $\psi(y)$ c'est un axiome, dans la branche $\varphi(x)$ on obtient $\perp$ en confrontant $\varphi(x)$ et $\neg\varphi(x)$, puis
on conclut par la règle $\perp$ (ex falso).

**Rédaction.** Notons $A := \varphi(x)$, $B := \psi(y)$ et $\Gamma := \{A \vee B, \neg A\}$. Les variables $x$ et $y$ ne jouent
aucun rôle : aucune règle de quantificateur n'intervient.
Sous-arbre $(\ast)$ : la branche « $A$ ».

$\frac{\Gamma,A \dashv \neg A (ax) \Gamma,A \dashv A (ax)}{\Gamma,A \dashv \perp} \neg$
$\frac{e}{\Gamma,A \dashv B} \perp$

Arbre principal.

$\frac{\Gamma \dashv A \vee B (ax) (\ast) \Gamma,B \dashv B (ax)}{\Gamma \dashv B} \vee$
$\frac{e}{A \vee B \dashv \neg A \rightarrow B} \rightarrow$
$\frac{i}{\dashv (A \vee B) \rightarrow (\neg A \rightarrow B)} \rightarrow i$

Toutes les règles employées figurent en annexe : (ax), $\neg_{e}$, $\perp$, $\vee_{e}$ et $\rightarrow_{i}$. Le séquent $\dashv (\varphi(x) \vee$
$\psi(y)) \rightarrow (\neg\varphi(x) \rightarrow \psi(y))$ est donc prouvable. $\square$

**Commentaire du correcteur.** Trois points de vigilance. Premier : l'ordre des règles. On applique
$\rightarrow_{i}$ en premier en lisant l'arbre de bas en haut, ce qui met les deux hypothèses dans le contexte;
commencer par $\vee_{e}$ oblige à réintroduire les implications ensuite. Deuxième : la règle $\vee_{e}$ de l'annexe
a trois prémisses, $\Gamma \dashv A\vee B$, $\Gamma,A \dashv C$ et $\Gamma,B \dashv C$ ; en omettre une est la faute classique. Troisième :
le passage de $\perp$ à $B$ se fait par la règle notée $\perp$ (ex falso quodlibet), pas par RAA — RAA sert
à conclure $A$ à partir de $\Gamma,\neg A \dashv \perp$ et serait ici un détour inutile. Enfin, l'énoncé insiste sur les
variables libres $x$ et $y$ : c'est un leurre, aucune règle de quantificateur n'est nécessaire, et il vaut
mieux le dire que de tenter une acrobatie sur $\forall_{i}$.

**Question 21**

**Stratégie.** La formule doit être close : on quantifie universellement les trois variables. Pour la
preuve, la règle `cut` de l'annexe permet de découper la conjonction en deux hypothèses, et la règle
$sub_{=}$ fait tout le travail : avec $x = y$ dans le contexte, il suffit de prouver l'énoncé où $x$ a été remplacé
par $y$.

**Rédaction.** On prend la formule close

$T := \forall x.\forall y.\forall z. \Bigl(\bigl(x = y \wedge y = z\bigr) \rightarrow x = z\Bigr).$

Preuve. Posons $\Delta := \{y = z, x = y \}$. La règle $sub_{=}$ s'applique avec la variable $x$, le terme
$t := y$, le contexte $\Gamma := \{y = z\}$ et la formule $\varphi := (x = z)$, pour laquelle $\varphi[y/x]$ est $(y = z)$ :

$\frac{\Delta \dashv y = z (ax)}{\Delta \dashv x = z} sub_{=}$

On remonte ensuite jusqu'à la formule close :

$\frac{\Delta \dashv x = z}{x = y \wedge y = z \dashv x = z}$ cut

$\rightarrow_{i}$
$\frac{\dashv (x = y \wedge y = z) \rightarrow x = z}{\dashv \forall z.\bigl((x = y \wedge y = z) \rightarrow x = z\bigr)} \forall i$

$\bigl( \bigr) \forall_{i} (\times2)$
$\dashv \forall x.\forall y.\forall z. (x = y \wedge y = z) \rightarrow x = z$

Les trois applications de $\forall_{i}$ sont licites : le contexte est vide, donc $FV (\emptyset) = \emptyset$ et la condition «
$x \in/ FV (\Gamma)$ » est trivialement satisfaite pour chacune des trois variables. $\square$

**Commentaire du correcteur.** Deux exigences sont faciles à manquer. La première : l'énoncé
demande une formule sans variable libre ; oublier les trois $\forall$ rend la réponse fausse même si la preuve
qui suit est juste. La seconde : la règle $sub_{=}$ se lit dans le sens « pour prouver $\varphi$ sous l'hypothèse
$x = t$, il suffit de prouver $\varphi[t/x]$ » — donc de bas en haut on remplace $x$ par $t$. La lire à l'envers
est le piège de la question; il est prudent d'écrire explicitement, comme ci-dessus, quels sont $\Gamma$, $x$,
$t$ et $\varphi$ dans l'instance utilisée. Enfin, la règle `cut` de l'annexe est exactement l'outil pour passer de
$g d$
deux hypothèses séparées à une hypothèse conjonctive; sans elle, il faudrait $\wedge e$ et $\wedge_{e}$ puis `aff`, ce
qui marche aussi mais rallonge l'arbre.

**Question 22**

**Stratégie.** La formule dit : si $x \geq y$ et $y \geq z$ alors $x \geq z$, le témoin étant $c = b + a$. On travaille
de l'intérieur vers l'extérieur : on part des deux égalités comme hypothèses, on les « injecte » l'une
après l'autre par $sub_{=}$ pour obtenir $x = z + b + a$, on conclut par $\exists_{i}$ avec le terme $b + a$, puis on
remonte par **cut**, $\exists_{e}^{\prime}$ (deux fois), $\rightarrow_{i}$ et $\forall_{i}$ (trois fois). Attention : seule l'associativité de l'addition
est autorisée, pas la commutativité — c'est ce qui impose le témoin $b + a$ et non $a + b$.

**Rédaction.** Posons $\Delta := \{x = y + a, y = z + b\}$ et $\Phi := \bigl(\exists a.\exists b. (x = y + a \wedge y = z + b)\bigr) \rightarrow$
$\bigl(\exists c. x = z + c\bigr)$.

Étape 1 : $\Delta \dashv x = z + b + a$. On applique deux fois $sub_{=}$, en partant d'une instance de $ax_{=}$ avec
le terme $z + b + a$ :
$\frac{\Delta \dashv z + b + a = z + b + a (ax_{=})}{\Delta \dashv y + a = z + b + a} sub$
$\frac{=}{\Delta \dashv x = z + b + a} sub_{=}$

Détail des deux instances, à écrire sur la copie car c'est là que tout se joue :
— première application (celle du haut) : variable $y$, terme $t = z + b$, contexte $\{x = y + a\}$, formule
$\varphi = (y + a = z + b + a)$; alors $\varphi[(z + b)/y]$ est $\bigl((z + b) + a = z + b + a\bigr)$, qui est bien l'instance
de $ax_{=}$ écrite au-dessus, à l'associativité près (autorisée par l'énoncé);
— seconde application : variable $x$, terme $t = y+a$, contexte $\{y = z+b\}$, formule $\varphi = (x = z+b+a)$;
alors $\varphi[(y + a)/x]$ est $(y + a = z + b + a)$, la conclusion de l'étape précédente.
Étape 2 : introduction de l'existentielle. Avec la règle $\exists_{i}$ appliquée à $A := (x = z +c)$ et au terme
$t := b + a$, on a $A[t/c] = \bigl(x = z + (b + a)\bigr) = (x = z + b + a)$ par associativité, d'où

$\frac{\Delta \dashv x = z + b + a}{\Delta \dashv \exists c. x = z + c} \exists i$

Étape 3 : remontée jusqu'au séquent demandé.

$\frac{\Delta \dashv \exists c.x = z + c}{x = y + a \wedge y = z + b \dashv \exists c.x = z + c}$ cut

$\exists^{\prime}$
$\frac{\exists b.(x = y + a \wedge y = z + b) \dashv \exists c.x = z + c e}{\exists a.\exists b.(x = y + a \wedge y = z + b) \dashv \exists c.x = z + c} \exists^{\prime}$
$\frac{e}{\dashv \Phi} \rightarrow$
$\frac{i}{\dashv \forall x.\forall y.\forall z. \Phi} \forall_{i} (\times3)$

Vérification des conditions de bord. Pour les deux applications de $\exists_{e}^{\prime}$ (règle $\Gamma,A \dashv B$ donne
$\Gamma,\exists v.A \dashv B$ si $v \in/ FV (\Gamma) \cup FV (B)$) : à la première, $v = b$, $\Gamma = \emptyset$ et $B = \exists c.x = z + c$ dont les
variables libres sont $x$ et $z$ ; comme $b \in/ \{x,z\}$, la condition est vérifiée. À la seconde, $v = a$, $\Gamma = \emptyset$
et le même $B$ : $a \in/ \{x,z\}$, condition vérifiée. Pour les trois $\forall_{i}$, le contexte est vide, la condition
$x \in/ FV (\Gamma)$ est immédiate. $\square$

$x = y + a$ et $y = z + b$ donnent $x = (z + b) + a = z + (b + a)$ :
le témoin de $\exists c$ est $b + a$, obtenu par associativité seule.

$c = b + a$

$b a$

$0 z y x$

**Figure 12** – Lecture sémantique de la question 22 : la relation « $\exists a, x = y + a$ » est l'ordre $y \leq x$
dans $\mathbb{N}$, et la formule exprime sa transitivité. La preuve formelle ne fait que suivre ce découpage, en
n'utilisant que l'associativité de l'addition.

**Commentaire du correcteur.** C'est la question la plus technique de la section 4 et le détail
décisif est l'ordre du témoin : l'énoncé autorise l'associativité, et seulement elle. Prendre $c := a + b$
oblige à passer de $z +b+a$ à $z +a+b$, c'est-à-dire à utiliser la commutativité, qui n'est ni donnée ni
prouvable avec les règles fournies; le témoin $b + a$ évite entièrement le problème. Deuxième piège :
utiliser $\exists_{e}$ (à trois prémisses) plutôt que $\exists_{e}^{\prime}$, ce qui est possible mais alourdit considérablement l'arbre
— l'annexe fournit $\exists_{e}^{\prime}$ précisément pour cet usage. Troisième piège : oublier de vérifier les conditions
de bord $v \in/ FV (\Gamma) \cup FV (B)$, qui sont ici satisfaites mais doivent être écrites : c'est la partie «
formelle » de la déduction naturelle. Enfin, on écrira les instances de $sub_{=}$ explicitement (quelle
variable, quel terme, quelle formule) : un arbre de preuve sans ces précisions n'est pas vérifiable.
## 5. Retour sur les automates

**Question 23**

**Stratégie.** Une réduction polynomiale de **Sat-Cnf** vers **Tautologie-Presburger** doit transformer, en temps polynomial, une formule propositionnelle $\varphi$ en une formule de Presburger close $\Psi$
telle que $\varphi$ soit satisfiable si et seulement si $\Psi$ est vraie. On code chaque variable propositionnelle
par une variable entière, avec la convention « vrai $=$ non nul », et on existentialise : l'assignation
booléenne devient un choix de valeurs entières. Aucune constante n'est nécessaire puisque « $u$ est
nul » s'écrit $u = u + u$.

**Rédaction.** Soit $\varphi$ une instance de **Sat-Cnf**, formule propositionnelle sans quantificateur, sous
forme normale conjonctive, sur les variables $p_{1},...,p_{N}$. Introduisons $N$ variables de Presburger
$u_{1},...,u_{N}$ et posons, pour $1 \leq i \leq N$,

$T_{i} := \neg\bigl(u_{i} = u_{i} + u_{i}\bigr)$ (« $u_{i} /= 0$ »)$.$

Définissons la traduction $tr$ des formules propositionnelles par récurrence structurelle :

$tr(p_{i}) := T_{i}, tr(\neg\alpha) := \neg tr(\alpha), tr(\alpha \wedge \beta) := tr(\alpha) \wedge tr(\beta), tr(\alpha \vee \beta) := tr(\alpha) \vee tr(\beta),$

et enfin
$\Psi := \exists u_{1}. \exists u_{2} \cdot\cdot\cdot\exists u_{N}. tr(\varphi).$
$\Psi$ est une formule de Presburger sans variable libre : c'est une instance de **Tautologie-**
**Presburger**.

Correction de la réduction. À une assignation booléenne $\theta : \{p_{1},...,p_{N}\} \rightarrow \{V,F\}$ associons
n'importe quel $N$-uplet $(n_{1},...,n_{N}) \in \mathbb{N}^{N}$ tel que $n_{i} /= 0$ si et seulement si $\theta(p_{i}) = V$ (par exemple

$n_{i} \in \{0,1\}$); réciproquement, tout $N$-uplet d'entiers définit une telle assignation. Une récurrence
structurelle immédiate sur $\alpha$ montre alors que $\left[tr(\alpha)\right]_{(n1,...,n_{N})}$ est vrai si et seulement si $\alpha$ est vraie
sous $\theta$ : c'est vrai pour les atomes par construction de $T_{i}$, et les trois connecteurs sont interprétés
de la même façon des deux côtés. Par conséquent :

$\Psi$ est vraie $\Leftarrow\Rightarrow \exists(n_{1},...,n_{N}) \in \mathbb{N}^{N}, \left[tr(\varphi)\right]$ vrai $\Leftarrow\Rightarrow \exists\theta, \varphi$ vraie sous $\theta \Leftarrow\Rightarrow \varphi$ est satisfiable$.$

Coût. Chaque occurrence de littéral est remplacée par une formule de taille constante, et l'on
ajoute $N$ quantificateurs : $\vert\Psi\vert = O(\vert\varphi\vert)$, et la construction se fait par un simple parcours de $\varphi$, donc
en temps linéaire — a fortiori polynomial. La transformation est bien une réduction polynomiale :

**Sat-Cnf** $\leq_{p}$ **Tautologie-Presburger**$. \square$

**Remarque.** Comme **Sat** est **NP**-complet (théorème de Cook-Levin, admis au programme),
**Tautologie-Presburger** est **NP**-difficile : il n'en existe pas d'algorithme polynomial sauf si
$\mathbf{P} = \mathbf{N}\mathbf{P}$. La suite du problème montre néanmoins qu'il est décidable — décidabilité et efficacité
sont deux questions distinctes, et l'algorithme des questions 26 à 30 est d'ailleurs de complexité
redoutable (chaque négation peut faire exploser exponentiellement le nombre d'états).

**Commentaire du correcteur.** Le premier piège est le sens de la réduction : on part de **Sat-Cnf**
et on arrive à **Tautologie-Presburger**, donc c'est l'instance propositionnelle qu'on transforme.
Réduire dans l'autre sens ne prouverait rien d'utile. Deuxième piège : oublier les quantificateurs
existentiels. Sans eux, la formule obtenue a des variables libres et n'est pas une instance valide du
problème cible; c'est précisément l'existentielle qui traduit « il existe une assignation », c'est-à-dire
la satisfiabilité. Troisième piège : vouloir coder « vrai » par la valeur $1$, ce qui suppose de définir
$1$ (question 18); « non nul » est plus simple et tout aussi correct — et il faut alors dire que tout
$N$-uplet d'entiers correspond à une assignation booléenne, ce qui rend la correspondance surjective.
Enfin, l'énoncé demande une réduction polynomiale : la justification du coût, même en deux lignes,
fait partie de la réponse. Le fait que la forme normale conjonctive ne serve à rien ici n'est pas gênant :
une réduction depuis un cas particulier de **Sat** reste une réduction.

**Question 24**

**Stratégie.** $L^{\exists2}$ est l'ensemble des mots qui coïncident avec un mot de $L$ sur toutes les lignes sauf
la deuxième. La longueur est donc imposée par le mot de $L$ choisi, et la ligne $2$ devient totalement
libre : on énumère.

**Rédaction.** Ici $n = 3$ et $L = \bigl\{\epsilon, (0,1,1)^{T}, (0,0,0)^{T}(1,1,1)^{T}\bigr\}$. Pour $w \in L$, les mots $m$ tels que
$\pi_{1}(m) = \pi_{1}(w)$ et $\pi_{3}(m) = \pi_{3}(w)$ sont ceux obtenus en remplaçant la ligne $2$ de $w$ par un mot
quelconque de $\{0,1\}^{\vert w\vert}$. D'où, en distinguant les trois mots de $L$ :

$w = \epsilon : \{\epsilon\};$
$w = (0,1,1)^{T} : \bigl\{(0,0,1)^{T}, (0,1,1)^{T}\bigr\};$
$w = (0,0,0)^{T}(1,1,1)^{T} : \bigl\{(0,\beta,0)^{T}(1,\beta^{\prime},1)^{T} ; \beta,\beta^{\prime} \in \{0,1\}\bigr\}.$

Finalement, $L^{\exists2}$ contient $1 + 2 + 4 = 7$ mots :

$\exists_{2} \Bigl\{ T T$
$L = \epsilon, (0,0,1) , (0,1,1) ,$
$(0,0,0)^{T}(1,0,1)^{T}, (0,0,0)^{T}(1,1,1)^{T},$
$T T T T \Bigr\}$
$(0,1,0) (1,0,1) , (0,1,0) (1,1,1) .$

$\square$

**Commentaire du correcteur.** Question de vérification de lecture, à ne pas rater. Trois pièges.
Premier : la définition impose $\pi_{k}(m) = \pi_{k}(w)$ pour tout $k /= i$, ce qui force $\vert m\vert = \vert w\vert$; on ne peut pas
allonger ni raccourcir les mots — c'est exactement la limitation que la fonction `sans_zero` viendra
corriger en question 26. Deuxième : ne pas oublier $\epsilon$, qui appartient à $L$ et donne $\epsilon$. Troisième :
$L \subseteq L^{\exists2}$ (prendre $m = w$), donc les trois mots de départ doivent figurer dans la réponse; c'est un
bon test de cohérence. Compter les mots ( $1 + 2 + 4 = 7$) est une seconde vérification gratuite.

**Question 25**

**Stratégie.** Sur la ligne $i$, l'automate doit accepter n'importe quel bit : il suffit, à chaque lecture
d'une lettre, de suivre les transitions correspondant aux deux valeurs possibles de cette composante.
On garde le même ensemble d'états, le même état initial et les mêmes états finaux; seule la fonction
de transition change, et l'automate devient non déterministe.

**Rédaction.** Formellement, si $\mathcal{A} = (\Sigma_{n},Q,q_{0},\delta,F)$, on pose $\mathcal{A}^{\exists i} = (\Sigma_{n},Q,q_{0},\delta^{\prime},F)$ avec, pour
$a \in \Sigma_{n}$,
$\delta^{\prime}(q,a) = \delta\bigl(q, a[i \leftarrow 0]\bigr) \cup \delta\bigl(q, a[i \leftarrow 1]\bigr),$

où $a[i \leftarrow \beta]$ désigne la lettre $a$ dont la composante $i$ a été remplacée par $\beta$.

`let automate_existe a i =`
`let delta' q lettre =`
```
let l0 = Array.copy lettre and l1 = Array.copy lettre in
l0.(i - 1) <- 0; (* ligne i (maths) = indice i-1 (OCaml) *)
l1.(i - 1) <- 1;
List.sort_uniq compare (a.delta q l0 @ a.delta q l1)
in
{ k = a.k ; n = a.n ; finaux = a.finaux ; delta = delta' }
```
Correction. Montrons $\mathcal{L}(\mathcal{A}^{\exists i}) = \mathcal{L}(\mathcal{A})^{\exists i}$. Soit $m = m_{0} \cdot\cdot\cdot m_{\ell-1}$.
$(\subseteq)$ Si $m$ est reconnu par $\mathcal{A}^{\exists i}$, fixons un calcul acceptant $q_{(0)} \rightarrow \cdot\cdot\cdot \rightarrow q_{(\ell)}$. Pour chaque $t$,
$q_{(t+1)} \in \delta^{\prime}(q_{(t)},m_{t})$ signifie qu'il existe $\beta_{t} \in \{0,1\}$ avec $q_{(t+1)} \in \delta\bigl(q_{(t)},m_{t}[i \leftarrow \beta_{t}]\bigr)$. Le mot $w$
de lettres $w_{t} := m_{t}[i \leftarrow \beta_{t}]$ est alors reconnu par $\mathcal{A}$ (mêmes états, mêmes états finaux) et vérifie
$\pi_{k}(w) = \pi_{k}(m)$ pour tout $k /= i$. Donc $m \in \mathcal{L}(\mathcal{A})^{\exists i}$.

$(\supseteq)$ Réciproquement, si $w \in \mathcal{L}(\mathcal{A})$ coïncide avec $m$ hors de la ligne $i$, alors $\vert w\vert = \vert m\vert$ et $w_{t} =$
$m_{t}[i \leftarrow \pi_{i}(w)_{t}]$ pour tout $t$; tout calcul acceptant de $\mathcal{A}$ sur $w$ est donc un calcul acceptant de $\mathcal{A}^{\exists i}$
sur $m$, puisque $\delta(q,w_{t}) \subseteq \delta^{\prime}(q,m_{t})$. $\square$

Complexité. Chaque appel à `delta'` recopie deux fois la lettre ( $O(n)$), appelle deux fois $\delta$ et
trie une liste d'au plus $2\vert Q\vert$ états : $O\bigl(n + \vert Q\vert log \vert Q\vert\bigr)$. Le tri n'est qu'un confort (il supprime les
doublons) : la liste brute `a.delta q l0 @ a.delta q l1` conviendrait aussi, l'ensemble des états
atteints étant le même.

$\pi^{1} 0 1 1 0 1 \delta_{\prime}$ à chaque lettre, l'automate devine
$\pi2$ le bit manquant de la ligne $i$ :
$\frac{? ? ? ? ?}{1 0 0 1 1} \prime$
$\pi3 \delta (q,a) = \delta(q,a[i\leftarrow0]) \cup \delta(q,a[i\leftarrow1])$.

**Figure 13** – L'automate $\mathcal{A}^{\exists i}$ (ici $i = 2$) : la ligne $i$ est « effacée » du mot lu, le non-déterminisme
choisissant sa valeur lettre par lettre. La longueur du mot, en revanche, n'est pas modifiée : c'est la
limite que `sans_zero` lèvera.

**Commentaire du correcteur.** Trois pièges de programmation. Premier : le décalage d'indice,
`i - 1` et non `i`, puisque les lignes sont numérotées à partir de $1$ dans l'énoncé et les tableaux à
partir de $0$. Deuxième : ne pas modifier `lettre` en place — la lettre appartient à l'appelant, la
muter provoquerait des bugs à distance; d'où les deux `Array.copy`. Troisième : conserver les mêmes
états finaux; le langage change par la fonction de transition, pas par l'acceptation. On notera enfin
que l'automate obtenu est non déterministe même si $\mathcal{A}$ était déterministe : c'est inévitable, et
c'est précisément pourquoi la question 11 (déterminisation) sera indispensable au traitement de la
négation en question 28.

**Question 26**

**Stratégie.** La forme simple a été conçue pour permettre exactement une récurrence structurelle :
les atomes correspondent aux automates fournis, la conjonction à l'intersection, la négation au complémentaire, et l'existentielle à l'effacement d'une ligne. Le seul point non mécanique est le quantificateur existentiel, où la longueur du mot peut être insuffisante pour coder le témoin : c'est le rôle
de `sans_zero`.

**Rédaction.** Description de l'algorithme. On calcule l'automate par un parcours récursif de la
formule $\varphi$, l'entier $n$ (indice de la plus grande variable) restant fixé pendant tout le calcul, de sorte
que tous les automates construits travaillent sur le même alphabet $\Sigma_{n}$.

(a) Atome $x_{i} = x_{j}$. On renvoie `automate_egalite n i j`, qui reconnaît $\{m \vert v_{i}(m) = v_{j}(m)\}$ :
c'est exactement l'ensemble des mots dont l'assignation associée rend l'atome vrai.
(b) Atome $x_{i} = x_{j} + x_{l}$. L'automate fourni `automate_somme n i j k` reconnaît $\{m \vert v_{i}(m) +$
$v_{j}(m) = v_{k}(m)\}$; on l'appelle donc avec les rôles `automate_somme n j l i`, c'est-à-dire «
$v_{j} + v_{l} = v_{i}$ ». Ce sont les deux seules formes d'atome autorisées par la forme simple.
(c) Négation $\neg\psi$. On calcule récursivement l'automate de $\psi$ et on renvoie son complémentaire (question 12) : un mot rend $\neg\psi$ vraie exactement quand il ne rend pas $\psi$ vraie, et le complémentaire
est pris dans $\Sigma_{n}^{\ast}$, l'univers commun à tous ces langages.
(d) Conjonction $\psi_{1} \wedge \psi_{2}$. On calcule les deux automates et on renvoie leur intersection (question
13), puisqu'un mot doit satisfaire les deux sous-formules simultanément — les deux automates
lisent bien le même mot, donc les mêmes valeurs pour les variables communes.
(e) Existentielle $\exists x_{i}.\psi$. On calcule l'automate de $\psi$, on lui applique `automate_existe` sur la ligne
$i$ (question 25) — ce qui rend la ligne $i$ libre, donc « devinée » —, puis on applique `sans_zero`
au résultat.

Pourquoi `sans_zero` ? L'opération $L \mapsto L^{\exists i}$ ne change pas la longueur des mots : elle n'autorise
donc pour $x_{i}$ que les valeurs représentables sur $\vert m\vert$ bits, alors que la sémantique de $\exists x_{i}$ demande
d'explorer tout $\mathbb{N}$. Or ajouter des colonnes nulles à droite d'un mot ne modifie aucune valeur $v_{k}$ :
quitte à allonger $m$ par des lettres $0_{n}$, on peut toujours donner assez de place au témoin. La fonction
`sans_zero` rend finaux tous les états depuis lesquels on atteint un état final en ne lisant que des
$\exists i j$
lettres $0_{n}$ ; l'automate obtenu accepte donc $m$ si et seulement si $\mathcal{A}$ accepte $m0n$ pour un certain
$j \geq 0$ — c'est exactement la clôture voulue.
Exemple minimal montrant que `sans_zero` est indispensable. Prenons $n = 2$ et $\varphi(x_{2}) :=$
$\exists x_{1}. x_{1} = x_{2} + x_{2}$. Le mot $m$ de longueur $1$ avec $v_{2}(m) = 1$ devrait être accepté (le témoin $x_{1} = 2$
existe), mais aucun mot de longueur $1$ ne code la valeur $2$ sur la ligne $1$ : sans la fermeture par
zéros, $m$ serait rejeté à tort.

$\neg$ `complementaire` (déterminise puis inverse les finaux)

$\exists x_{1}$ `sans_zero (automate_existe` ů `1)`

$\wedge$ `intersection`

$x1 = x2 x_{3} = x_{1} + x_{2}$
```
automate_egalite n 1 2 automate_somme n 1 2 3
```
**Figure 14** – Compilation d'une formule sous forme simple en automate : l'arbre syntaxique est
parcouru des feuilles vers la racine, chaque constructeur logique étant remplacé par l'opération
d'automate correspondante. Les feuilles sont les seuls automates que l'on ne construit pas soi-même.

**Commentaire du correcteur.** La question demande une explication « en langage courant », ce
qui n'autorise pas l'imprécision : il faut les cinq cas, et surtout le pourquoi de `sans_zero`, qui est
le cœur du sujet et que l'énoncé a pris soin d'introduire juste avant. Une copie qui traite $\exists$ par
le seul `automate_existe` passe à côté du problème des zéros non significatifs et rendra fausse la
question 29. Deuxième point de vigilance : l'ordre des arguments de `automate_somme`, qui reconnaît
$v_{i} + v_{j} = v_{k}$ alors que l'atome de la forme simple s'écrit $x_{i} = x_{j} + x_{l}$ — l'inversion est une faute
silencieuse, invisible à la relecture rapide. Troisième point : rappeler que $n$ ne change jamais au cours
de la récursion, de sorte que tous les automates partagent l'alphabet $\Sigma_{n}$ ; sans quoi ni l'intersection
ni le complémentaire n'auraient de sens.

**Question 27**

**Stratégie.** On déroule l'algorithme de la question 26 sur $\varphi(x_{2}) := \neg\exists x_{1}. \neg(x_{1} = x_{2})$, avec $n = 2$.
On explicite les quatre étapes en partant de la feuille : automate de l'égalité, complémentaire,
effacement de la ligne $1$ puis fermeture par zéros, complémentaire final. On vérifie à la fin que le
résultat coïncide avec la sémantique : $\varphi(x_{2})$ affirme qu'il n'existe aucun $x_{1}$ différent de $x_{2}$, ce qui
est faux pour tout $x_{2}$.

**Rédaction.** Étape 1 — l'atome $x_{1} = x_{2}$. `automate_egalite 2 1 2` reconnaît $\{m \in \Sigma_{2}^{\ast} \vert v_{1}(m) =$
$v_{2}(m)\}$, c'est-à-dire (remarque de la question 2) les mots dont toutes les lettres sont $\bigl(_{0}^{0}\bigr)$ ou $\bigl(_{1}^{1}\bigr)$.
Un état suffit : $\mathcal{B}_{1} = \bigl(\Sigma_{2},\{s_{0}\},s_{0},\delta_{1},\{s_{0}\}\bigr)$ avec $\delta_{1}(s_{0},\bigl(_{0}^{0}\bigr)) = \delta_{1}(s_{0},\bigl(_{1}^{1}\bigr)) = \{s_{0}\}$ et $\delta_{1}(s_{0},\bigl(_{1}^{0}\bigr)) =$
$\delta_{1}(s_{0},\bigl(_{0}^{1}\bigr)) = \emptyset$.

Étape 2 — la négation intérieure. On applique `complementaire`. L'automate $\mathcal{B}_{1}$ n'étant pas
complet, on déterminise d'abord : les parties accessibles sont $\{s_{0}\}$ et $\emptyset$, avec

$(_{0}^{0}),(_{1}^{1}) (_{1}^{0}),(_{0}^{1}) t_{oute} l_{ettre}$
$\{s_{0}\} ----\rightarrow \{s_{0}\}, \{s_{0}\} ----\rightarrow \emptyset, \emptyset -------\rightarrow \emptyset,$

l'unique état final étant $\{s_{0}\}$. On échange alors les états finaux. En renommant $t_{0} := \{s_{0}\}$ (initial)
et $t_{1} := \emptyset$, on obtient $\mathcal{B}_{2}$ : $t_{0}$ non final, $t_{1}$ final, qui reconnaît $\{m \vert v_{1}(m) /= v_{2}(m)\}$, c'est-à-dire les
mots ayant au moins une lettre $\bigl(_{1}^{0}\bigr)$ ou $\bigl(_{0}^{1}\bigr)$.

$\bigl(0\bigr),\bigl(1\bigr) \bigl(0\bigr),\bigl(1\bigr)$
$0 1 0 1$ toutes

$\bigl(0\bigr),\bigl(1\bigr)$
$1 0$
$s0 t_{0} t_{1}$

$\mathcal{B}_{1}$ **:** $v_{1} = v_{2} \mathcal{B}_{2}$ **:** $v_{1} /= v_{2}$ **(après déterminisation et échange des finaux)**

**Figure 15** – Étapes 1 et 2 de la question 27. La déterminisation crée l'état $\emptyset$, renommé $t_{1}$, qui
devient final après complémentation : c'est lui qui « retient » qu'une différence a été vue.

Étape 3 — l'existentielle, partie `automate_existe`. On efface la ligne $1$ : $\delta_{3}(q,a) = \delta_{2}\bigl(q,a[1 \leftarrow$
$0]\bigr) \cup \delta_{2}\bigl(q,a[1 \leftarrow 1]\bigr)$. Détaillons depuis $t_{0}$. Si la lettre lue a $a_{2} = 0$, les deux lettres possibles sont
$\bigl(_{0}^{0}\bigr)$ (qui mène en $t_{0}$) et $\bigl(_{0}^{1}\bigr)$ (qui mène en $t_{1}$) : $\delta_{3}(t_{0},a) = \{t_{0},t_{1}\}$. Si $a_{2} = 1$, les deux lettres sont $\bigl(_{1}^{0}\bigr)$
(vers $t_{1}$) et $\bigl(_{1}^{1}\bigr)$ (vers $t_{0}$) : encore $\{t_{0},t_{1}\right\}$. Et $\delta_{3}(t_{1},a) = \{t_{1}\}$ pour toute lettre. L'automate $\mathcal{B}_{3}$ obtenu
(finaux : $\{t_{1}\}$) reconnaît donc $\Sigma_{2}^{\ast} \backslash \{\epsilon$ : tout mot non vide est accepté, le mot vide ne l'est pas.
Étape 4 — l'existentielle, partie `sans_zero`. Depuis $t_{0}$, la lettre nulle $\bigl(_{0}^{0}\bigr)$ mène (dans $\mathcal{B}_{3}$) à
$\{t_{0},t_{1}\}$, qui contient l'état final $t_{1}$ : $t_{0}$ devient donc final. L'automate $\mathcal{B}_{4}$ a les mêmes transitions que
$\mathcal{B}_{3}$ et tous ses états sont finaux : il reconnaît $\Sigma_{2}^{\ast}$ tout entier.

Contrôle sémantique. $\exists x_{1}.\neg(x_{1} = x_{2})$ est vraie pour toute valeur de $x_{2}$ (il suffit de prendre
$x_{1} = x_{2} + 1$), y compris pour le mot vide où $v_{2} = 0$ : on doit bien trouver $\Sigma_{2}^{\ast}$, et c'est `sans_zero`
qui rattrape le cas $m = \epsilon$ que l'étape 3 rejetait.
Étape 5 — la négation extérieure. On applique `complementaire` à $\mathcal{B}_{4}$. Il faut d'abord déterminiser : depuis $\{t_{0}\}$, toute lettre mène à $\{t_{0},t_{1}\}$, puis $\{t_{0},t_{1}\}$ boucle sur lui-même. Les deux états
accessibles contiennent un état final de $\mathcal{B}_{4}$, ils sont donc tous deux finaux; après échange, aucun ne
l'est. L'automate final $\mathcal{B}_{5}$ reconnaît

$\mathcal{L}(\mathcal{B}_{5}) = \emptyset = L_{\varphi}.$

toutes
toutes toutes

toutes toutes
$t0 t1 \{t_{0}\} \{t_{0},t_{1}\}$

$\mathcal{B}4$ **: après sans\_zero,** $\mathcal{B}_{5}$ **: complémentaire,**
$t0$ **devient final** $\Rightarrow \Sigma_{2}^{\ast}$ **aucun état final** $\Rightarrow \emptyset$

**Figure 16** – Étapes 4 et 5 de la question 27. À gauche, l'automate obtenu après `sans_zero` : tous
ses états sont finaux. À droite, son complémentaire (déterminisé) : plus aucun état final, le langage
est vide, conformément à la sémantique de $\neg\exists x_{1}.\neg(x_{1} = x_{2})$.

**Commentaire du correcteur.** La question veut voir les automates intermédiaires : une copie
qui répond directement « le langage est vide » sans dérouler les étapes ne répond pas à la question
posée, même si la conclusion est juste. Deux pièges se cachent dans le déroulé. Le premier est l'étape
2 : complémenter $\mathcal{B}_{1}$ sans le compléter donnerait le langage vide, et tout le reste s'effondrerait —
c'est l'occasion de montrer que l'on a compris la question 12. Le second est le mot vide à l'étape
4 : c'est le seul endroit où `sans_zero` change quelque chose, et c'est donc là que la question teste la

compréhension de la question 26. Enfin, le contrôle sémantique final (la formule est fausse pour tout
$x_{2}$, donc $L_{\varphi} = \emptyset$) doit être écrit : il valide tout le déroulé et coûte deux lignes.

**Question 28**

**Stratégie.** On traduit littéralement la description de la question 26 : un filtrage sur le constructeur
de la formule, avec un appel récursif par sous-formule. L'entier $n$ est transmis inchangé. Les deux
formes d'atome autorisées par la forme simple sont traitées; les autres sont signalées comme hors
forme simple.

**Rédaction.**
```
let rec automate_formule phi n =
match phi with
(* atomes : la forme simple garantit que le membre gauche est une variable *)
| Egale (V i, V j) -> automate_egalite n i j
| Egale (V i, Plus (j, l)) -> automate_somme n j l i (* v_j + v_l = v_i *)
| Egale (Plus (j, l), V i) -> automate_somme n j l i (* atome symétrique *)
| Egale (Plus _, Plus _) -> failwith "formule non simple"
(* connecteurs *)
| Non psi -> complementaire (automate_formule psi n)
| Et (psi1, psi2) ->
intersection (automate_formule psi1 n) (automate_formule psi2 n)
| Existe (i, psi) ->
sans_zero (automate_existe (automate_formule psi n) i)
```
Chaque appel récursif porte sur une sous-formule stricte : la récursion termine (récurrence structurelle sur $\varphi$). L'automate renvoyé travaille toujours sur l'alphabet $\Sigma_{n}$, puisque $n$ n'est jamais
modifié et que les quatre opérations utilisées ( `complementaire`, `intersection`, `automate_existe`,
`sans_zero`) préservent le champ `n`.

**Commentaire du correcteur.** Le piège numéro un est l'ordre des arguments de `automate_somme` :
l'atome $x_{i} = x_{j} + x_{l}$ demande `automate_somme n j l i`, car la fonction fournie reconnaît « ligne $1$
$+$ ligne $2 =$ ligne $3$ » dans l'ordre $(i,j,k)$ de ses paramètres. Le piège numéro deux est l'oubli de
`sans_zero` dans le cas `Existe`, qui rend l'algorithme faux sur les formules dont le témoin est grand.
Le piège numéro trois est de croire qu'il faut déterminiser explicitement avant `complementaire` : la
fonction de la question 12 s'en charge — le refaire ne serait pas faux, seulement coûteux. Enfin, il
est bon de dire un mot de la terminaison : elle est structurelle, ce qui se voit à ce que chaque appel
récursif porte sur une sous-formule immédiate.

**Question 29**

**Stratégie.** Récurrence structurelle sur $\varphi$, avec un lemme préalable : les valeurs $v_{k}$ sont invariantes
par ajout de colonnes nulles à droite, donc tout langage $L_{\psi}$ est stable par cette opération. Ce lemme
sert deux fois dans le cas $\exists$ : pour allonger le mot afin de loger le témoin, et pour garantir que
l'allongement ne perturbe pas les autres variables.

**Rédaction.** Notons $\mathcal{A}_{\varphi}$ l'automate renvoyé par `automate_formule` $\varphi n$. On veut : $\mathcal{L}(\mathcal{A}_{\varphi}) = L_{\varphi}$
pour toute formule $\varphi$ sous forme simple dont les variables sont parmi $x_{1},...,x_{n}$.
$\ast j$
Lemme 3 (invariance par colonnes nulles). Pour tout $m \in \Sigma_{n}$, tout $j \in \mathbb{N}$ et tout $k$ : $v_{k}(m0n) =$
$j$
$v_{k}(m)$. En conséquence $a_{m0}j_{n} = a_{m}$ et donc, pour toute formule $\psi$, $m \in L_{\psi} \Leftarrow\Rightarrow m0n \in L_{\psi}$.

Preuve : $\pi_{k}(m0n) = \pi_{k}(m)0$ et, pour $u \in \{0,1\}$ , $v(u0 ) = \sum_{t<\ell} 2 u_{t} + \sum_{t=\ell}^{\ell+j-1} 2 \times 0 = v(u)$ : les
$j j \ell j t t$
colonnes ajoutées sont des bits de poids fort nuls. Les assignations associées sont donc les mêmes,
et la valeur de vérité de $\psi$ aussi. $\square$
Lemme 4 (place pour un témoin). Soient $m \in \Sigma_{n}^{\ast}$, $i \in \left[1,n\right]$ et $N \in \mathbb{N}$. Il existe $j \in \mathbb{N}$ et $w \in \Sigma_{n}^{\ast}$
$j$
tels que $\vert w\vert = \vert m\vert + j$, $\pi_{k}(w) = \pi_{k}(m0n)$ pour tout $k /= i$, et $v_{i}(w) = N$. Preuve : choisir $j$ tel que
$2^{\vert m\vert+j} > N$, puis prendre pour $\pi_{i}(w)$ l'écriture binaire de $N$ sur $\vert m\vert+j$ bits (question 2) et recopier
$j$
les autres lignes de $m0n$. $\square$

Récurrence structurelle.
**(a) Atome** $x_{i} = x_{j}$**.** $\mathcal{A}_{\varphi} =$ `automate_egalite n i j` reconnaît $L_{=}^{i,j} = \{m \vert v_{i}(m) = v_{j}(m)\}$
par hypothèse de l'énoncé. Or $a_{m}$ affecte $v_{i}(m)$ à $x_{i}$ et $v_{j}(m)$ à $x_{j}$, donc $\left[x_{i} = x_{j}\right]_{am}$ est vrai si et
seulement si $v_{i}(m) = v_{j}(m)$ : $L_{\varphi} = L_{=}^{i,j}$.

**(b) Atome** $x_{i} = x_{j} + x_{l}$**.** De même, `automate_somme n j l i` reconnaît $\{m \vert v_{j}(m) + v_{l}(m) =$
$v_{i}(m)\}$, qui est exactement l'ensemble des $m$ tels que $\left[x_{i} = x_{j} + x_{l}\right]_{am}$ soit vrai.
**(c)** $\varphi = \neg\psi$**.** Par hypothèse de récurrence $\mathcal{L}(\mathcal{A}_{\psi}) = L_{\psi}$. La question 12 donne $\mathcal{L}(\mathcal{A}_{\varphi}) = \Sigma_{n}^{\ast} \backslash L_{\psi}$.
Or, pour tout $m \in \Sigma_{n}^{\ast}$, $\left[\neg\psi\right]_{am}$ est vrai si et seulement si $\left[\psi\right]_{am}$ est faux (les variables libres de $\neg\psi$
et de $\psi$ sont les mêmes, donc $a_{m}$ est la même assignation) : $L_{\varphi} = \Sigma_{n}^{\ast} \backslash L_{\psi} = \mathcal{L}(\mathcal{A}_{\varphi})$.

**(d)** $\varphi = \psi_{1} \wedge \psi_{2}$**.** La question 13 donne $\mathcal{L}(\mathcal{A}_{\varphi}) = \mathcal{L}(\mathcal{A}_{\psi1}) \cap \mathcal{L}(\mathcal{A}_{\psi2}) = L_{\psi1} \cap L_{\psi2}$ par hypothèse
de récurrence. Et $\left[\psi_{1} \wedge \psi_{2}\right]_{am}$ est vrai si et seulement si les deux le sont, l'assignation $a_{m}$ restreinte
aux variables libres de $\psi_{1}$ (resp. $\psi_{2}$) étant celle qui intervient dans $L_{\psi1}$ (resp. $L_{\psi2}$) : c'est bien le
même mot $m$ qui fournit les valeurs. D'où $L_{\varphi} = L_{\psi1} \cap L_{\psi2}$.
**(e)** $\varphi = \exists x_{i}.\psi$**.** Posons $\mathcal{C} =$ `automate_existe` $\mathcal{A}_{\psi} i$ et $\mathcal{A}_{\varphi} =$ `sans_zero` $\mathcal{C}$. Par la question 25 et
l'hypothèse de récurrence, $\mathcal{L}(\mathcal{C}) = (L_{\psi})^{\exists i}$ ; et par définition de `sans_zero`,

$m \in \mathcal{L}(\mathcal{A}_{\varphi}) \Leftarrow\Rightarrow \exists j \geq 0, m0_{n}^{j} \in (L_{\psi})^{\exists i}.$

$j \exists i j$
Inclusion $\subseteq$. Supposons $m0n \in (L_{\psi})$ : il existe $w \in L_{\psi}$ avec $\pi_{k}(w) = \pi_{k}(m0n)$ pour tout $k /= i$.
Notons $N := v_{i}(w)$. Par le lemme 3, $v_{k}(w) = v_{k}(m)$ pour $k /= i$. Comme $\left[\psi\right]_{aw}$ est vrai et que $a_{w}$
affecte $v_{k}(w)$ à chaque variable libre $x_{k}$ de $\psi$, on a $\left[\psi\right]$ vrai pour l'assignation qui donne $v_{k}(m)$ à
chaque $x_{k}$ libre dans $\varphi$ et $N$ à $x_{i}$. Donc $\left[\exists x_{i}.\psi\right]_{am}$ est vrai, c'est-à-dire $m \in L_{\varphi}$.
Inclusion $\supseteq$. Supposons $m \in L_{\varphi}$ : il existe $N \in \mathbb{N}$ tel que $\psi$ soit vraie sous l'assignation qui
donne $v_{k}(m)$ à $x_{k}$ ( $k /= i$, $x_{k}$ libre dans $\psi$) et $N$ à $x_{i}$. Le lemme 4 fournit $j$ et $w$ avec $\vert w\vert = \vert m\vert + j$,
$j$
$\pi_{k}(w) = \pi_{k}(m0n)$ pour $k /= i$ et $v_{i}(w) = N$. Alors $a_{w}$ est exactement l'assignation ci-dessus (lemme
$j \exists i$
3 pour les lignes $k /= i$), donc $w \in L_{\psi}$, donc $m0n \in (L_{\psi})$ , donc $m$ est reconnu par $\mathcal{A}_{\varphi}$.
Les cinq cas couvrent tous les constructeurs de la forme simple (pas de $\vee$, de $\rightarrow$ ni de $\forall$ à
traiter, par définition de la forme simple, et pas d'autre forme d'atome par la condition (iii)). Donc
$\mathcal{L}(\mathcal{A}_{\varphi}) = L_{\varphi}$ pour toute formule $\varphi$ sous forme simple. $\square$

**Commentaire du correcteur.** C'est la question la plus exigeante du sujet et, à mon sens, la plus
discriminante : elle demande une récurrence structurelle complète, dont un seul cas — le quantificateur — est réellement difficile. Trois conseils. Premier : énoncer le lemme d'invariance par colonnes
nulles avant la récurrence, comme un résultat autonome; il sert partout et le mettre en facteur
raccourcit la preuve. Deuxième : dans le cas $\exists$, écrire les deux inclusions séparément; l'inclusion «
$\supseteq$ » est celle qui exige le lemme 4 (allonger le mot pour loger le témoin), et c'est elle que l'on oublie.
Troisième : ne pas confondre « l'assignation $a_{m}$ » et « le mot $m$ » — la sémantique ne dépend
que des valeurs des lignes correspondant aux variables libres, ce qui est précisément la raison pour
laquelle effacer la ligne $i$ traduit correctement la liaison de $x_{i}$. Un dernier mot : la forme simple
élimine $\forall$, $\vee$ et $\rightarrow$, donc il n'y a que cinq cas; le dire explicitement montre qu'on sait pourquoi la
question 19 précédait.

**Question 30**

**Stratégie.** Si $\varphi$ est close, l'assignation $a_{m}$ est l'assignation vide pour tout $m$ : la valeur de vérité
de $\varphi$ ne dépend pas de $m$, donc $L_{\varphi}$ vaut $\Sigma_{n}^{\ast}$ (si $\varphi$ est vraie) ou $\emptyset$ (sinon). Il suffit donc de tester si
l'automate accepte un mot, par exemple le mot vide — ce qui revient à regarder si l'état initial est
final.

**Rédaction.**

`let est_vraie phi n =`
```
let a = automate_formule phi n in
a.finaux.(0) (* l'état initial est toujours l'état 0 *)
```
Correction. Comme $\varphi$ n'a pas de variable libre, $\left[\varphi\right]_{am}$ ne dépend pas de $m$; donc $L_{\varphi} = \Sigma_{n}^{\ast}$ si $\varphi$
est vraie et $L_{\varphi} = \emptyset$ sinon. Par la question 29, $\mathcal{L}(a) = L_{\varphi}$. Or le mot vide est reconnu si et seulement
si l'état initial — l'état $0$, par convention de l'énoncé — est final. Donc
`a.finaux.(0)` $=$ `true` $\Leftarrow\Rightarrow \epsilon \in \mathcal{L}(a) \Leftarrow\Rightarrow L_{\varphi} = \Sigma_{n}^{\ast} \Leftarrow\Rightarrow \varphi$ est vraie. $\square$

Variante robuste (test de vacuité). Si l'on préfère ne pas s'appuyer sur la dichotomie $L_{\varphi} \in \{\emptyset,\Sigma_{n}^{\ast}\}$,
on teste la non-vacuité du langage par un parcours de l'automate depuis l'état initial : le langage
est non vide si et seulement si un état final est accessible.

`let est_vraie_bis phi n =`
```
let a = automate_formule phi n in
let vus = Array.make a.k false in
let rec explore q =
if not vus.(q) then begin
vus.(q) <- true;
for x = 0 to pow2 a.n - 1 do
List.iter explore (a.delta q (decompose x a.n))
done
end
in
explore 0;
let res = ref false in
for q = 0 to a.k - 1 do
if vus.(q) && a.finaux.(q) then res := true
done;
!res
```
Chaque état n'est exploré qu'une fois (marquage `vus`), et l'on examine ses $2^{n}$ lettres : la complexité
de ce parcours est $O\bigl(\vert Q\vert \times 2^{n} \times (n + \vert Q\vert)\bigr)$, sans compter la construction de l'automate, qui domine
largement.

**Commentaire du correcteur.** La réponse en une ligne est correcte, mais elle doit être justifiée : c'est l'absence de variable libre qui rend $L_{\varphi}$ trivial, et c'est cette phrase qui porte toute la
démonstration. Une copie qui écrit `a.finaux.(0)` sans explication n'a rien démontré; une copie qui
écrit le parcours de graphe sans remarquer la dichotomie répond aussi, plus laborieusement. Piège
de programmation dans la variante : oublier le marquage `vus` donne un parcours qui ne termine pas
(les automates ont des cycles). Dernière remarque, de culture générale utile en conclusion de copie :
cet algorithme décide **Tautologie-Presburger**, ce qui prouve la décidabilité de l'arithmétique
de Presburger — alors que l'arithmétique complète, qui contient la multiplication, ne l'est pas; la
question 16 a montré au passage que cette multiplication est bien ce qui échappe aux automates.

## Conclusion

Le problème referme sa boucle : la question 16 identifie l'obstacle (la multiplication n'est pas
reconnaissable), la question 19 réduit la syntaxe au strict nécessaire, les questions 9 à 13 fournissent
la clôture booléenne des langages reconnaissables, la question 25 traduit le quantificateur existentiel,
et les questions 26 à 30 assemblent le tout en une procédure de décision. Le fil rouge technique, sur
lequel repose la correction de l'ensemble, tient en une ligne : ajouter des colonnes nulles à droite
d'un mot ne change aucune des valeurs $v_{i}$, ce qui rend les langages $L_{\varphi}$ stables par allongement et
permet de donner à un témoin autant de bits qu'il en faut.
