# Mines-Ponts 2026 — Informatique — filière MP

Copie IA rédigée dans les conditions du concours

Épreuve d'informatique MP, option informatique, session 2026 — durée 3 heures
## Avertissement

**Le rapport du jury de la session 2026 n'est pas paru** (les rapports du Concours commun
Mines-Ponts sont publiés à l'automne suivant les épreuves). Cette copie ne peut donc s'appuyer sur
aucune source d'autorité concernant les attentes du jury, les taux de réussite ou le barème de cette
épreuve. En conséquence :
— aucune statistique, aucun seuil, aucune citation de rapport n'est reproduit ici;
— les blocs « Commentaire du correcteur » énoncent les pièges que j'identifie moi-même en
rédigeant, les erreurs qui me paraissent probables et les points de vigilance; ils n'engagent que
cette relecture;
— la carte stratégique ci-dessous est une proposition d'organisation, pas un barème.
Le périmètre est celui des programmes officiels 2021 : Informatique de tronc commun (MPSI/MP)
et Option informatique filière MP. Les outils employés (automates finis déterministes et non déterministes, déterminisation, stabilité par union / intersection / complémentaire, lemme de l'étoile,
déduction naturelle propositionnelle, OCaml de l'annexe A) y figurent tous. Une réserve importante
est signalée en tête de la partie 4 : l'étude des quantificateurs est explicitement hors programme en
logique; le sujet fournit donc lui-même, en annexe, les règles qui manquent, et tout ce qui concerne
l'arithmétique de Presburger doit être traité à partir des seules définitions de l'énoncé.
## Thème et fil directeur

Le problème construit, de bout en bout, **une procédure de décision pour l'arithmétique**
**de Presburger** — l'arithmétique des entiers naturels avec addition, sans multiplication — par la
méthode dite de Büchi. L'idée directrice tient en une phrase : on code un $n$-uplet d'entiers par un
mot sur l'alphabet $\Sigma_{n}$ des colonnes de bits, une lettre par rang binaire, bit de poids faible en tête;
un ensemble de $n$-uplets devient alors un langage, et une formule logique devient un automate.
Le fil est parfaitement rectiligne. La partie 1 met en place le codage (bijection $\left[0,2^{n}-1\right] \leftrightarrow \Sigma_{n}$) et
son implémentation. La partie 2 installe la boîte à outils opératoire : reconnaissance, déterminisation,
complémentaire, intersection — c'est-à-dire, sur le versant logique, la négation et la conjonction. La
partie 3 montre que l'addition est reconnaissable (automate à retenue) alors que la multiplication
ne l'est pas : c'est exactement la raison pour laquelle Presburger est décidable et l'arithmétique
complète ne l'est pas. La partie 4 fixe la syntaxe et la sémantique des formules et les ramène à une
forme simple ne comportant que $\neg$, $\wedge$, $\exists$ et des égalités atomiques — les trois opérations dont on
dispose déjà sur les automates. La partie 5 referme la boucle : la quantification existentielle est une
projection (effacement d'une ligne), à ceci près qu'il faut autoriser l'ajout de zéros non significatifs,
d'où la fonction **sans\_zero**; on obtient par induction structurelle un automate reconnaissant $L_{\varphi}$, et
la satisfiabilité d'une formule close se lit alors sur un unique bit : l'état initial est-il final?

## Carte stratégique

**Volume.** 30 questions en 3 heures, soit environ 6 minutes par question en moyenne. Le sujet
est long mais très progressif; il est conçu pour que l'on puisse admettre les résultats non démontrés
(l'énoncé y invite explicitement) et poursuivre.
**Ordre de traitement conseillé.**
1. Acquis rapides (viser 45 minutes) : questions 1 à 4, 7, 9, 11, 13, 15, 18, 19, 24, 30. Ce sont des
questions de cours ou de mise en œuvre directe; la question 30 est une des plus courtes du sujet
et se traite dès qu'on a compris la question 26, sans avoir écrit le code de la question 28.
2. Cœur du problème (viser 1 h 15) : questions 5, 6, 8, 10, 12, 14, 16, 21, 22, 23, 25, 26.
3. Questions exigeantes (le temps restant) : questions 17 (lemme de l'étoile), 20 (mise en forme
simple, la plus technique du sujet), 27 (déroulé à la main, long mais entièrement mécanique), 28
et 29.
**Questions que j'estime discriminantes** (et pourquoi) :
— **Q12** : la convention « l'état initial est toujours l'état 0 » est incompatible avec le codage
naturel des sous-ensembles par des entiers, puisque $\{q_{0}\}$ se code $1$. Il faut échanger les codes
$0$ et $1$. Une copie qui ne voit pas le problème rend une fonction fausse.
— **Q13** : le complémentaire ne s'obtient pas en échangeant les états finaux d'un automate non
déterministe. Il faut déterminiser (et compléter) d'abord.
— **Q17** : la seule question du sujet où l'on démontre une non-reconnaissabilité; elle demande de
fabriquer soi-même une famille de mots.
— **Q20** : l'aplatissement des termes (point (iii) de la forme simple) est le vrai travail; l'élimination
de $\vee$, $\rightarrow$, $\forall$ est immédiate.
— **Q23 et Q26** : la fonction **sans\_zero** n'a de sens que si l'on a compris le problème des zéros
non significatifs. C'est le point de bascule conceptuel du sujet.
— **Q29** : la correction demande d'énoncer proprement l'invariant (« $L_{\varphi}$ est stable par ajout de
zéros à droite ») avant de dérouler l'induction.
**Remarques préliminaires sur l'énoncé** (règle du signalement) :
— Le quintuplet définissant un automate est écrit $\mathcal{A} = (\Sigma,Q,q_{0},F,\delta)$ lors de la définition, puis
$\mathcal{A} = (\Sigma,Q,q_{0},\delta,F)$ deux lignes plus bas et dans tout le reste du sujet. C'est une coquille sans
conséquence; on adopte partout l'ordre $(\Sigma,Q,q_{0},\delta,F\right)$.
— L'ensemble $E$ de la question 5 est défini par « $v_{2}(m$ est la plus grande puissance de $2$ qui
divise $v_{1}(m)$ ». Cette phrase n'a pas de sens lorsque $v_{1}(m) = 0$ (toute puissance de $2$ divise
$0$) : on convient donc, et on le justifie, que $m \in E$ impose $v_{1}(m) /= 0$.
— Les noms $\mathcal{A}_{1},\mathcal{A}_{2}$ désignent les automates des figures 1 et 2, puis sont réutilisés à la question 14
pour deux automates quelconques. On les renomme $\mathcal{B}_{1},\mathcal{B}_{2}$ à la question 14 pour éviter toute
confusion.
— Conventions d'écriture adoptées dans cette copie. Une lettre de $\Sigma_{2}$ est notée $\bigl(_{b}^{a}\bigr)$; une lettre
de $\Sigma_{3}$ est notée $\langle a,b,c\rangle$, où $a$, $b$, $c$ sont les composantes de haut en bas. Les lignes d'un mot
sont numérotées de $1$ à $n$ (numérotation de l'énoncé), les indices des tableaux OCaml de $0$ à
$n - 1$ : la ligne $i$ correspond à l'indice $i - 1$.
## Partie 1 — Implémentation de quelques fonctions utiles

**Question 1**

**Stratégie.** L'interdiction des décalages et l'exigence d'une complexité logarithmique imposent l'exponentiation rapide : on écrit $2^{n} = (2^{n/2})^{2}$ pour $n$ pair et $2^{n} = 2 \cdot (2^{\lfloor n/2\rfloor})^{2}$ pour $n$ impair. Le point

à ne pas manquer est de nommer l'appel récursif dans un `let` : écrire `pow2 (n/2) * pow2 (n/2)`
doublerait le nombre d'appels et donnerait une complexité linéaire.

**Rédaction.**
```
(* pow2 n renvoie 2^n, pour n entier naturel *)
let rec pow2 n =
if n = 0 then 1
else
let p = pow2 (n / 2) in
if n mod 2 = 0 then p * p else 2 * p * p
```
Correction. Montrons par récurrence forte sur $n \in \mathbb{N}$ que `pow2 n` termine et renvoie $2^{n}$. Pour
$n = 0$ la fonction renvoie $1 = 2^{0}$. Soit $n \geq 1$ et supposons le résultat acquis pour tout entier $< n$.
Comme $n \geq 1$, on a $\lfloor n/2\rfloor < n$, donc l'appel `pow2 (n/2)` termine et vaut $p = 2^{\lfloor n/2\rfloor}$. Si $n$ est pair,
$n = 2\lfloor n/2\rfloor$ et la fonction renvoie $p^{2} = 2^{2\lfloor n/2\rfloor} = 2^{n}$. Si $n$ est impair, $n = 2\lfloor n/2\rfloor + 1$ et la fonction
renvoie $2p^{2} = 2^{2\lfloor n/2\rfloor+1} = 2^{n}$. $\square$

**Commentaire du correcteur.** Question de prise en main. Les deux fautes que j'attends : le
double appel récursif non partagé (qui ruine la complexité demandée et rend la question 2 fausse),
et l'oubli du cas impair. Un candidat qui écrit une boucle `for` ne répond pas à la question, qui
exige une fonction récursive. Enfin, l'énoncé interdit `lsl` et `lsr` : écrire `1 lsl n` est un hors-sujet
volontairement fermé.

**Question 2**

**Stratégie.** On compte les appels récursifs : chaque appel divise l'argument par $2$, on itère donc
jusqu'à atteindre $0$. On note explicitement le modèle de coût utilisé, car c'est ici la seule subtilité.

**Rédaction.** On se place dans le modèle de coût unitaire : conformément à l'hypothèse simplificatrice de l'énoncé (mémoire infinie, variables de taille arbitraire), chaque opération arithmétique
élémentaire ( `*`, `/`, `mod`, comparaison) est comptée pour $O(1)$.
Notons $C(n)$ le nombre d'appels à `pow2` déclenchés par l'appel `pow2 n` (lui-même compris). Le
corps de la fonction effectue, hors appel récursif, un nombre borné d'opérations élémentaires : le coût
total est donc $\Theta(C(n))$. On a $C(0) = 1$ et, pour $n \geq 1$, $C(n) = 1 + C(\lfloor n/2\rfloor)$.
Montrons par récurrence forte que pour tout $n \geq 1$, $C(n) = \lfloor log_{2} n\rfloor + 2$.
— $n = 1$ : $C(1) = 1 + C(0) = 2 = \lfloor log_{2} 1\rfloor + 2$.
— Soit $n \geq 2$, le résultat étant supposé vrai pour tout entier de $\left[1,n - 1\right]$. On a $1 \leq \lfloor n/2\rfloor < n$,
donc $C(n) = 1 + \lfloor log_{2}\lfloor n/2\rfloor\rfloor + 2$. Or, pour $n \geq 2$, $\lfloor log_{2}\lfloor n/2\rfloor\rfloor = \lfloor log_{2} n\rfloor - 1$ : en effet, si
$2^{k} \leq n < 2^{k+1}$ avec $k \geq 1$, alors $2^{k-1} \leq \lfloor n/2\rfloor < 2^{k}$ (la première inégalité car $n/2 \geq 2^{k-1}$ et
$2^{k-1}$ est entier, la seconde car $\lfloor n/2\rfloor \leq n/2 < 2^{k}$). D'où $C(n) = \lfloor log_{2} n\rfloor + 2$.

Le coût total de `pow2 n` est donc $\Theta(logn)$, et en particulier $O(log n)$ . $\square$

**Remarque.** Le modèle de coût unitaire mérite d'être signalé : les entiers manipulés atteignent $2^{n}$,
donc $n + 1$ bits. Dans un modèle où le coût d'une multiplication dépend de la taille des opérandes,
la complexité ne serait plus logarithmique. L'énoncé, en postulant des variables « aussi grandes que
l'on souhaite », place clairement l'épreuve dans le modèle unitaire.

**Commentaire du correcteur.** Le piège est de se contenter d'écrire « $T(n) = T(n/2) + O(1)$
donc $T(n) = O(log n)$ » sans justifier la résolution : c'est acceptable si le théorème est invoqué

correctement (récurrence sur le nombre de divisions par 2 avant d'atteindre 0), mais une copie
qui ne dit rien du nombre d'appels ne démontre rien. Point de vigilance : la partie entière. Écrire
$T(n) = T(n/2) + 1$ avec un $n/2$ réel est une approximation; sur une question dont le seul contenu
est le comptage, je conseille de traiter les parties entières explicitement.

**Question 3**

**Stratégie.** La bijection attendue est l'écriture binaire, bit de poids faible en tête, conformément
à la convention $v(u) = \sum_{j} 2^{j}u_{j}$ posée dans l'introduction. On définit l'application dans le sens
$\Sigma_{n} \rightarrow \left[0,2^{n} - 1\right]$ (c'est la fonction $v$ elle-même), on vérifie qu'elle est bien définie et injective, et on
conclut par un argument de cardinal : les deux ensembles sont finis de même cardinal $2^{n}$.

**Rédaction.** Identifions une lettre de $\Sigma_{n}$ à la famille $t = (t_{1},...,t_{n}) \in \{0,1\}^{n}$ de ses composantes
de haut en bas, et posons
$n$
$\gamma : \Sigma_{n} -\rightarrow \mathbb{Z}, \gamma(t) = \sum_{i=1}^{i-1}2 t_{i}.$

$\gamma$ est à valeurs dans $\left[0,2^{n} - 1\right]$. Les $t_{i}$ sont dans $\{0,1\}$, donc $0 \leq \gamma(t) \leq \sum_{i=1}^{n} 2^{i-1} = 2^{n} - 1$.

$\gamma$ est injective. Soient $s /= t$ dans $\Sigma_{n}$ et $j = max\{i \in \left[1,n\right] : s_{i} /= t_{i}\}$ (l'ensemble est non vide et
fini). Quitte à échanger $s$ et $t$, on peut supposer $s_{j} = 1$ et $t_{j} = 0$. Alors

$j-1 j-1$
$\gamma(s) - \gamma(t) = 2^{j-1}(s_{j} - t_{j}) + \sum_{i=1}^{i-1}2 (s_{i} - t_{i}) \geq 2^{j-1} - \sum_{i=1}^{i-1}2 = 2^{j-1} - (2^{j-1} - 1) = 1 > 0,$

où l'on a utilisé $s_{i} - t_{i} \geq -1$ et $s_{i} = t_{i}$ pour $i > j$. Donc $\gamma(s) /= \gamma(t)$.
Conclusion. $\Sigma_{n}$ et $\left[0,2^{n} - 1\right]$ sont finis de cardinal $2^{n}$, et $\gamma$ est une injection du premier dans le
second : c'est donc une bijection. Sa réciproque est

$\beta : \left[0,2^{n} - 1\right] -\rightarrow \Sigma_{n}, \beta(x) = \Bigl(\bigl\lfloor x/2^{i-1}\bigr\rfloor mod 2\Bigr)_{1\leq i\leq n},$

c'est-à-dire l'écriture binaire de $x$ sur $n$ bits, rangée du poids faible (en haut) au poids fort (en bas).
$\square$

poids $2^{0}$ poids $2^{1}$ poids $2^{2}$ poids $2^{3}$

$1 0 1 1 \leftarrow\rightarrow 1 + 0 \cdot 2 + 1 \cdot 4 + 1 \cdot 8 = 13$

ligne 1 ligne 2 ligne 3 ligne 4

sens de lecture du mot : poids faible en tête

**Figure 1** – La bijection $\beta$ pour $n = 4$ et $x = 13$ : les lignes de la colonne portent les bits de $x$ du
poids faible au poids fort. C'est la même convention que celle de $v(u)$, qui lit les lettres d'un mot de
gauche à droite en leur affectant les poids $1,2,4,8,...$

**Commentaire du correcteur.** Deux écueils. D'abord l'ordre des bits : le sujet impose le poids
faible en tête, à l'inverse de l'écriture usuelle; une bijection « à l'endroit » n'est pas fausse mathématiquement (c'est encore une bijection), mais elle rend incohérentes toutes les questions suivantes,
où $v_{i}(m)$ lit le mot de gauche à droite. Ensuite la preuve : « c'est l'écriture binaire, donc c'est une
bijection » est une assertion, pas une démonstration. L'argument injectivité $+$ égalité des cardinaux
(deux ensembles finis) est le plus court; l'argument par double composition $\gamma \circ \beta = id$ et $\beta \circ \gamma = id$
est également recevable, mais plus long à rédiger.

**Question 4**

**Stratégie.** On implémente $\beta$ par divisions euclidiennes successives par $2$, ce qui évite de calculer les
puissances $2^{i-1}$ : on maintient dans une référence le quotient courant $\lfloor x/2^{i}\rfloor$. L'assertion demandée
traduit exactement $x \in \left[0,2^{n} - 1\right]$, et `pow2` (question 1) fournit $2^{n}$.

**Rédaction.**
```
(* decompose x n : le vecteur de Sigma_n associe a x par la bijection beta.
La case d'indice i (0 <= i < n) porte le bit de poids 2^i, soit la ligne i+1. *)
let decompose x n =
assert (0 <= x && x < pow2 n);
let t = Array.make n 0 in
let y = ref x in
for i = 0 to n - 1 do
t.(i) <- !y mod 2;
y := !y / 2
done;
t
```
Correction. Invariant de boucle : avant l'itération d'indice $i$, on a `!y` $= \lfloor x/2^{i}\rfloor$ et $\forall j < i$, `t.(j)` $=$
$\lfloor x/2^{j}\rfloor mod 2$. L'invariant est vrai avant la première itération ( $i = 0$, $\lfloor x/2^{0}\rfloor = x$). S'il est vrai avant
l'itération $i$, on affecte `t.(i)` $= \lfloor x/2^{i}\rfloor mod 2$ puis `!y` $= \lfloor\lfloor x/2^{i}\rfloor/2\rfloor = \lfloor x/2^{i+1}\rfloor$ (composition des
divisions euclidiennes), ce qui est l'invariant au rang $i + 1$. À la sortie, $t$ est bien $\beta(x)$. $\square$

La complexité est $\Theta(n)$ opérations élémentaires, plus le coût de `pow2 n`, soit $\Theta(logn)$ : au total
$\Theta(n)$.

**Commentaire du correcteur.** L'assertion est demandée : l'omettre coûte. Attention à sa
forme : `assert (0 <= x && x <= pow2 n - 1)` et `assert (0 <= x && x < pow2 n)` sont équivalentes, mais assert (x < pow2 n) seule laisse passer les $x$ négatifs. Piège d'implémentation : en
OCaml, `mod` sur un entier négatif renvoie un résultat négatif; c'est précisément l'assertion qui garantit qu'on n'entre jamais dans ce cas. Enfin, la case d'indice $i$ doit correspondre au poids $2^{i}$ : c'est
cette convention, et pas une autre, qui rendra les questions 11 et 12 cohérentes.
## Partie 2 — Automates finis sur $\Sigma_{n}$

**Question 5**

**Stratégie.** L'automate $\mathcal{A}_{1}$ est déterministe (chaque état a au plus une transition par lettre) et
l'état $q_{2}$ est bloquant : aucun mot n'en sort. On commenc $e_{\ast}$ donc par décrire combinatoirement les
mots acceptés — ils forment un ensemble de la forme $\bigl(_{0}^{0}\bigr) \bigl(_{1}^{1}\bigr)\{\bigl(_{0}^{0}\bigr),\bigl(_{0}^{1}\bigr)\}^{\ast}$ — puis on traduit cette
description en termes de $v_{1}$ et $v_{2}$ grâce à l'unicité de l'écriture binaire. On raisonne par double
inclusion, en réglant d'abord le cas dégénéré $v_{1}(m) = 0$.

$\bigl(0_{0}\bigr) \bigl(0_{0}\bigr),\bigl(1_{0}\bigr)$
$\bigl(1_{1}\bigr) \bigl(0_{1}\bigr),\bigl(1_{1}\bigr)$

$q_{0} q_{1} q_{2}$

$\bigl(1_{0}\bigr),\bigl(0_{1}\bigr)$

phase 1 : $k$ lettres $\bigl(_{0}^{0}\bigr)$ phase 3 : ligne 2 nulle état bloquant
( $v_{1}$ et $v_{2}$ nuls jusqu'au rang $k - 1$) (le bit $k$ de $v_{1}$ vaut 1) (non final, sans sortie)

**Figure 2** – L'automate $\mathcal{A}_{1}$ et la lecture de son fonctionnement : il vérifie que la ligne 2 porte un
unique $1$, au rang $k$ du premier $1$ de la ligne 1.

**Rédaction.** Écrivons $m = m_{0}m_{1} \cdot\cdot\cdot m_{\ell-1}$ avec $m_{j} = \bigl(_{w_{j}}^{u_{j}}\bigr)$, de sorte que $v_{1}(m) = \sum_{j} 2^{j}u_{j}$ et
$v_{2}(m) = \sum_{j} 2^{j}w_{j}$.

Étape 1 : description des mots acceptés. La fonction de transition de $\mathcal{A}_{1}$ associe à tout couple
(état, lettre) au plus un état, et $\delta(q_{2},a) = \emptyset$ pour toute lettre $a$ : $\mathcal{A}_{1}$ est déterministe et $q_{2}$ est
bloquant. Un mot $m$ est donc accepté si et seulement si son unique chemin issu de $q_{0}$ ne se bloque
pas et aboutit à $q_{1}$, seul état final. Lisons ce chemin : tant qu'on est en $q_{0}$, seule la lettre $\bigl(_{0}^{0}\bigr)$ y
maintient, la lettre $\bigl(_{1}^{1}\bigr)$ mène en $q_{1}$, et les deux autres mènent en $q_{2}$, d'où le mot est refusé. Depuis
$q_{1}$, les lettres $\bigl(_{0}^{0}\bigr)$ et $\bigl(_{0}^{1}\bigr)$ y maintiennent, les deux autres mènent en $q_{2}$. Par conséquent :

$\mathcal{L}(\mathcal{A}_{1}) = \Bigl\{ \bigl(_{0}^{0}\bigr)^{k} \bigl(_{1}^{1}\bigr) s : k \in \mathbb{N}, s \in \bigl\{\bigl(_{0}^{0}\bigr),\bigl(_{0}^{1}\bigr)\bigr\}^{\ast}\Bigr\}.$ ( $\star$)

Étape 2 : le cas dégénéré. Si $v_{1}(m) = 0$, l'ensemble des puissances de $2$ divisant $v_{1}(m)$ est
$\{2^{k},k \in \mathbb{N}\}$ tout entier : il n'a pas de plus grand élément, donc $m \in/ E$. De même $m \in/ \mathcal{L}(\mathcal{A}_{1})$ d'après
$(\star)$, puisque tout mot accepté comporte un $1$ sur la ligne 1. Les deux ensembles coïncident donc sur
les mots tels que $v_{1}(m) = 0$ (en particulier sur $\epsilon$), et on suppose désormais $v_{1}(m) /= 0$.
Étape 3 : $\mathcal{L}\left(\mathcal{A}_{1}\right) \subseteq E$. Soit $m$ accepté; écrivons-le comme en $(\star)$. Alors $w_{j} = 0$ pour $j /= k$ et
$w_{k} = 1$, donc $v_{2} m = 2^{k}$ ; et $u_{j} = 0$ pour $j < k$, $u_{k} = 1$, donc

$k\Bigl( \Bigr) k$
$v_{1}(m) = \sum_{j\geq k}^{j}2 u_{j} = 2 1 + \sum_{j>k}^{j-k}2 u_{j} = 2 (1 + 2t)$ avec $t = \sum_{j>k}^{j-k-1}2 u_{j} \in \mathbb{N}.$

Ainsi $2^{k}$ divise $v_{1}(m)$, tandis que $2^{k+1}$ ne le divise pas (sinon $1+2t$ serait pair). Comme les puissances
de $2$ divisant $v_{1}(m)$ sont exactement les $2^{i}$ avec $i \leq k$, la plus grande d'entre elles est $2^{k} = v_{2}(m)$ :
$m \in E$.
Étape 4 : $E \subseteq \mathcal{L}(\mathcal{A}_{1})$. Soit $m \in E$, de longueur $\ell$. Posons $v_{1}(m) = 2^{k}q$ avec $q$ impair ( $k$ est
la valuation $2$-adique de $v_{1}(m) /= 0$); la plus grande puissance de $2$ divisant $v_{1}(m)$ est $2^{k}$, donc
$v_{2}(m) = 2^{k}$. De $v_{2}(m) = 2^{k} = \sum_{j} 2^{j}w_{j}$ et de l'unicité de l'écriture binaire (question 3, appliquée
à $n = \ell$) on tire $w_{k} = 1$ et $w_{j} = 0$ pour $j /= k$ ; en particulier $\ell \geq k + 1$. De même, $2^{k} \vert v_{1}(m)$
et $2^{k+1} \nmid v_{1}\left(m)$ imposent $u_{j} = 0$ pour $j < k$ et $u_{k} = 1$ : en effet, si $i_{0} = min\{j : u_{j} = 1\}$, alors
$v_{1}(m) = 2^{i0} 1 + 2t^{\prime})$ avec $t^{\prime} \in \mathbb{N}$, donc $i_{0}$ est la valuation $2$-adique de $v_{1}(m)$, c'est-à-dire $i_{0} = k$. Le
mot $m$ a donc la forme $(\star)$ et est accepté.
Conclusion. $\mathcal{L}(\mathcal{A}_{1}) = E$. $\square$

**Commentaire du correcteur.** C'est la première vraie démonstration du sujet et, à mon sens,
un révélateur. Trois points de vigilance. (i) Le cas $v_{1}(m) = 0$ : l'énoncé ne le mentionne pas, il faut

le lever soi-même; une copie qui écrit « $v_{2}(m) = 2^{v2(v1(m))}$ » sans jamais s'interroger sur $v_{1}(m) = 0$
raisonne sur un objet mal défini. (ii) La double inclusion doit être réellement faite dans les deux
sens : le sens $E \subseteq \mathcal{L}(\mathcal{A}_{1})$ repose sur l'unicité de l'écriture binaire, qui est le résultat de la question 3
— c'est l'occasion de le citer. (iii) La description $(\star)$ des mots acceptés doit être justifiée par le
déterminisme et le caractère bloquant de $q_{2}$, pas simplement lue sur le dessin. Erreur probable :
oublier que les mots peuvent continuer après le $1$ de la ligne 2 et croire que $\mathcal{L}(\mathcal{A}_{1})$ ne contient que
des mots de la forme $\bigl(_{0}^{0}\bigr)^{k}\bigl(_{1}^{1}\bigr)$.

**Question 6**

**Stratégie.** Tout est déjà démontré : l'étape 3 de la question 5 fournit l'écriture $v_{1}(m) = v_{2}(m)(1+$
$2t)$. Il n'y a qu'à réorganiser.

**Rédaction.** Soit $m \in \mathcal{L}\left(\mathcal{A}_{1})$. D'après l'étape 3 de la question 5, il existe $k \in \mathbb{N}$ et $t \in \mathbb{N}$ tels que
$v_{2}(m) = 2^{k}$ et $v_{1}(m) = 2^{k} 1 + 2t)$. Alors

$v_{1}(m) - v_{2}(m) = 2^{k}(1 + 2t) - 2^{k} = 2^{k+1}t = t \cdot \bigl(2 \times v_{2}(m)\bigr),$

c'est-à-dire $v_{1}(m) \equiv v_{2}(m) [2 \times v_{2}(m)]$ . $\square$

**Remarque.** Lue à l'envers, cette congruence dit que $v_{1}(m)/v_{2}(m)$ est impair : c'est une reformulation de « $v_{2}(m)$ est la plus grande puissance de $2$ divisant $v_{1}(m)$ ». La réciproque est d'ailleurs vraie
sous l'hypothèse que $v_{2}(m)$ est une puissance de $2$ divisant $v_{1}(m)$.

**Commentaire du correcteur.** Question courte : elle ne vaut que si l'on cite la question 5 et
l'écriture qu'elle fournit. Le piège est de repartir de zéro et de se perdre. Point de vigilance : le
module est $2 \times v_{2}(m)$ et non $v_{2}(m)$; écrire $v_{1} \equiv v_{2} [v_{2}]$ serait trivial (et faux comme réponse à la
question posée, puisque cela revient à $v_{2} \vert v_{1}$).

**Question 7**

**Stratégie.** L'automate $\mathcal{A}_{2}$ est déterministe complet à deux états : il calcule donc un invariant
binaire du préfixe lu. Comme les lettres sont lues du poids faible au poids fort, le bit de poids le plus
fort décide de la comparaison : l'état doit mémoriser le résultat de la comparaison des préfixes.

**Rédaction.** $\mathcal{L}(\mathcal{A}_{2}) = \{m \in \Sigma_{2}^{\ast} : v_{1}(m) > v_{2}(m)\}$.

L'énoncé ne demande pas de justification; voici néanmoins l'invariant qui la fournit immédiate-
$j l$
ment. Pour $0 \leq j \leq \vert m\vert$, notons $V_{i} = \sum_{l<j} 2 (m_{l})_{i}$ la valeur du préfixe de longueur $j$ sur la ligne $i$.
$j j$
On vérifie par récurrence sur $j$ que l'état atteint après lecture de $j$ lettres est $q_{1}$ si $V_{1} > V_{2}$ , et $q_{0}$
sinon. L'hérédité tient à ce qu'un bit de poids $2^{j}$ l'emporte sur toute la somme des poids inférieurs :
$2^{j} > \sum_{l<j} 2^{l} = 2^{j} -1$. Ainsi, en lisant la lettre $\bigl(_{b}^{a}\bigr)$ au rang $j$ : si $a > b$ le nouveau préfixe de la ligne 1
l'emporte strictement (on va en $q_{1}$); si $a < b$ c'est l'inverse (on va en $q_{0}$); si $a = b$ la comparaison
est inchangée (boucle).

$\bigl(0_{0}\bigr),\bigl(0_{1}\bigr),\bigl(1_{1}\bigr) \bigl(0_{0}\bigr),\bigl(1_{0}\bigr),\bigl(1_{1}\bigr)$
$\bigl(1_{0}\bigr)$

$q_{0} q_{1}$

$\bigl(0_{1}\bigr)$
**invariant :** $V_{1} \leq V_{2}$ **invariant :** $V_{1} > V_{2}$

**Figure 3** – L'automate $\mathcal{A}_{2}$ : l'état mémorise la comparaison des préfixes déjà lus. Comme la lecture
se fait du poids faible au poids fort, chaque nouvelle lettre peut renverser la comparaison, et c'est la
dernière qui tranche.

**Commentaire du correcteur.** L'erreur que j'attends le plus ici est $v_{1}(m) \geq v_{2}(m)$ : elle vient
d'oublier que $q_{0}$ n'est pas final, donc que le mot vide (et tous les mots à lignes égales) est rejeté.
Deuxième erreur probable : conclure $v_{1}(m) < v_{2}(m)$ en lisant le mot dans le mauvais sens. Le test
mental le plus rapide : le mot d'une lettre $\bigl(_{0}^{1}\bigr)$ donne $v_{1} = 1 > 0 = v_{2}$ et il est accepté; le mot $\bigl(_{1}^{0}\bigr)$
donne $v_{1} = 0 < 1 = v_{2}$ et il est refusé.

**Question 8**

**Stratégie.** Un automate déterministe devrait mémoriser séparément les deux tests ( $v_{1} = v_{3}$ ?
$v_{2} = v_{3}$ ?), soit trois états utiles plus un puits : quatre états. La contrainte « 3 états » est donc
l'indice qu'il faut du non-déterminisme : on devine dès la première lettre laquelle des deux égalités
on va vérifier, et on s'y tient.

**Rédaction.** Remarquons d'abord que pour deux lignes $i,j$ et un mot $m$ de longueur $\ell$, on a
$v_{i}(m) = v_{j}(m)$ si et seulement si $\pi_{i}(m) = \pi_{j}(m)$ : c'est l'unicité de l'écriture binaire sur $\ell$ bits
(question 3). Il s'agit donc de reconnaître les mots dont toutes les lettres $\langle a,b,c\rangle$ vérifient $a = c$, ou
dont toutes vérifient $b = c$.
On pose $\mathcal{A} = (\Sigma_{3},\{q_{0},q_{1},q_{2}\},q_{0},\delta,\{q_{0},q_{1},q_{2}\})$ avec, pour toute lettre $\langle a,b,c\rangle$ :

$\delta(q_{0},\langle a,b,c\rangle) = \{q_{1}$ si $a = c\} \cup \{q_{2}$ si $b = c\},$
$\delta(q_{1},\langle a,b,c\rangle) = \{q_{1}$ si $a = c\}, \delta(q_{2},\langle a,b,c\rangle) = \{q_{2}$ si $b = c\}.$

$a = c$

$q1$ **branche «** $v1 = v3$ **»**
$a=c$

$q_{0}$

$b=c$

$q2$ **branche «** $v2 = v3$ **»**

$b = c$

**Figure 4** – Automate non déterministe à trois états reconnaissant $L$. Les étiquettes $a = c$ (resp.
$b = c$) désignent l'ensemble des lettres $\langle a,b,c\rangle$ de $\Sigma_{3}$ vérifiant cette condition, soit quatre lettres à
chaque fois. Les trois états sont finaux.

Vérification. Le mot vide est accepté ( $q_{0}$ est final) et $v_{1}(\epsilon) = v_{3}(\epsilon) = 0$. Un mot non vide est
accepté si et seulement s'il existe un chemin acceptant; comme les seuls chemins possibles restent,
après la première lettre, dans $q_{1}$ (toutes les lettres vérifiant $a = c$) ou dans $q_{2}$ (toutes vérifiant $b = c$),
l'acceptation équivaut à $\pi_{1}(m) = \pi_{3}(m)$ ou $\pi_{2}(m) = \pi_{3}(m)$, soit $v_{1}(m) = v_{3}(m)$ ou $v_{2}(m) = v_{3}(m)$.
$\square$

**Commentaire du correcteur.** Le point de vigilance est le mot vide : $q_{0}$ doit être final, sans quoi
$\epsilon$, qui appartient à $L$, serait rejeté. Le piège principal est de chercher un automate déterministe :
on aboutit à quatre états et on dépasse la contrainte. Erreur probable également : oublier que le
non-déterminisme est ici utile, c'est-à-dire qu'une même lettre peut mener à la fois en $q_{1}$ et en $q_{2}$ (par
exemple $\langle1,1,1\rangle$); c'est justement ce qui permet à un mot vérifiant les deux égalités d'être accepté
par l'une ou l'autre branche.

**Question 9**

**Stratégie.** Il faut parcourir tous les couples (état, lettre) et tester $\vert\delta(q,a)\vert = 1$. L'alphabet $\Sigma_{n}$
compte $\vert\Sigma_{n}\vert = 2^{n}$ lettres, énumérées par `decompose x n` pour $x \in \left[0,2^{n} - 1\right]$ (question 3). Pour
respecter la complexité annoncée, on construit chaque lettre une seule fois — boucle externe sur les
lettres, interne sur les états — et l'on teste la longueur de la liste par filtrage, en $O(1)$, sans appeler
`List.length` sur toute la liste.

**Rédaction.**
```
let est_deterministe_complet a =
let taille = pow2 a.n in (* nombre de lettres de Sigma_n *)
let ok = ref true in
for x = 0 to taille - 1 do
let lettre = decompose x a.n in (* la lettre est construite une seule fois *)
for q = 0 to a.k - 1 do
match a.delta q lettre with
| [_] -> () (* exactement un etat : on continue *)
| _ -> ok := false
done
```

`done;`
`!ok`

Correction. L'automate est déterministe complet si et seulement si $\vert\delta(q,a)\vert = 1$ pour tout état
$q \in \left[0,k-1\right]$ et toute lettre $a \in \Sigma_{n}$. La boucle externe énumère exactement une fois chaque lettre de
$\Sigma_{n}$ (bijection de la question 3) et la boucle interne chaque état; le filtrage `[_]` reconnaît les listes de
longueur $1$. La variable `ok`, initialisée à `true`, est mise à `false` dès qu'un couple viole la condition,
et n'est jamais remise à `true` : elle vaut donc en sortie la conjonction cherchée. $\square$

Complexité. Notons $\vert Q\vert = k$ et $\vert\Sigma_{n}\vert = 2^{n}$. La boucle externe s'exécute $\vert\Sigma_{n}\vert$ fois; chaque tour
construit une lettre en $\Theta(n)$ (question 4 : $\Theta(n)$ pour la boucle de division, plus le $\Theta(logn)$ de l'appel
à `pow2` contenu dans l'assertion de `decompose`, négligeable devant $n$), puis effectue $\vert Q\vert$ tours de
boucle interne coûtant chacun $O(1)$ (un appel à `delta`, supposé de coût constant, et un filtrage à
un motif). Le coût total est donc

$\Theta\bigl(\vert\Sigma_{n}\vert \times (n + \vert Q\vert)\bigr) = O\bigl(n \times \vert Q\vert \times \vert\Sigma_{n}\vert\bigr),$

la dernière majoration valant car $n + \vert Q\vert \leq n\vert Q\vert + n\vert Q\vert = 2n\vert Q\vert$ dès que $n \geq 1$ et $\vert Q\vert \geq 1$. $\square$

**Remarque.** Cette complexité est exponentielle en $n$, mais c'est inévitable : l'alphabet lui-même a
$2^{n}$ lettres, et la propriété testée porte sur chacune d'elles. On ne peut pas faire mieux qu'un parcours
exhaustif sans hypothèse supplémentaire sur $\delta$, fournie ici comme une boîte noire.

**Commentaire du correcteur.** Trois pièges. (i) Reconstruire la lettre à l'intérieur de la boucle sur
les états donne $\Theta(n\vert Q\vert\vert\Sigma_{n}\vert)$ — ce qui reste dans la borne demandée, mais c'est un coup de chance,
pas un raisonnement; l'ordre des boucles mérite d'être justifié. (ii) Appeler `List.length` sur `a.delta`
`q lettre` est correct, mais coûte la longueur de la liste, qui peut valoir $\vert Q\vert$ : la complexité devient
$\Theta\bigl(n\vert Q\vert\vert\Sigma_{n}\vert + \vert Q\vert^{2}\vert\Sigma_{n}\vert\bigr)$, hors de la borne demandée. Le filtrage `[_]` règle le problème en une ligne.
(iii) La justification de complexité est explicitement demandée : il faut y faire apparaître $\vert\Sigma_{n}\vert = 2^{n}$,
sans quoi la formule de l'énoncé reste opaque. Point de vigilance enfin : « déterministe complet »
signifie exactement un état successeur — ni zéro (incomplet), ni deux ou plus (non déterministe).

**Question 10**

**Stratégie.** C'est la construction par sous-ensembles (déterminisation), au programme. On la donne
formellement, puis on démontre l'égalité des langages par récurrence sur la longueur des mots, en
prouvant l'identité clé $\widehat{\delta}^{\prime}(\{q_{0}\},m) = \bigl\{\widehat{\delta}(q_{0},m)\bigr\}$ (l'unique état de $\mathcal{A}^{\prime}$ atteint après lecture de $m$ est
la partie $\widehat{\delta}(q_{0},m)$).

**Rédaction.** Étendons $\delta$ aux mots : $\widehat{\delta} : Q \times \Sigma^{\ast} \rightarrow \mathcal{P}(Q)$ définie par $\widehat{\delta}(q,\epsilon) = \{q\}$ et $\widehat{\delta}(q,ma) =$
$\widehat{\bigcup_{r\in\delta(q,m)}} \delta(r,a)$, de sorte que $\mathcal{L}(\mathcal{A}) = \{m \in \Sigma^{\ast} : \widehat{\delta}(q_{0},m) \cap F /= \emptyset\}$.

On pose $\mathcal{A}^{\prime} = (\Sigma, \mathcal{P}(Q), \{q \}, \delta^{\prime}, F^{\prime})$ où
$\delta (S,a) = \bigcup_{q\in S}^{0}\delta(q,a)$ et $F = \{S \in \mathcal{P}(Q) : S \cap F /= \emptyset\}.$
$\prime \Bigl\{ \Bigr\} \prime$

(La fonction de transition prend ses valeurs dans $\mathcal{P}(\mathcal{P}(Q))$ et renvoie toujours un singleton : $\mathcal{A}^{\prime}$ est
bien déterministe complet.)
Lemme. Pour tout mot $m \in \Sigma^{\ast}$, $\widehat{\delta}^{\prime}(\{q_{0}\},m) = \bigl\{\widehat{\delta}(q_{0},m)\bigr\}$.

Preuve par récurrence sur $\vert m\vert$. Pour $m = \epsilon$ : $\widehat{\delta}^{\prime}(\{q_{0}\},\epsilon) = \{\{q_{0}\}\} = \{\widehat{\delta}(q_{0},\epsilon)\}$. Supposons le
résultat acquis pour $m$ et soit $a \in \Sigma$. Alors

$\widehat{\delta}^{\prime}(\{q_{0}\},ma) = \bigcup_{S\in\delta^{\prime}(\{q0\},m)}\delta^{\prime}(S,a) = \delta^{\prime}\bigl(\widehat{\delta}(q_{0},m),a\bigr) = \Bigl\{\bigcup_{q\in\delta\widehat(q0,m)}\delta(q,a)\Bigr\} = \bigl\{\widehat{\delta}(q_{0},ma)\bigr\}. \square$

$\widehat$

Conclusion. Pour tout mot $m$ : $m \in \mathcal{L}(\mathcal{A}^{\prime})$ si et seulement si l'unique état atteint, $\widehat{\delta}(q_{0},m)$,
appartient à $F^{\prime}$, c'est-à-dire si et seulement si $\widehat{\delta}(q_{0},m) \cap F /= \emptyset$, c'est-à-dire si et seulement si
$m \in \mathcal{L}(\mathcal{A})$. Donc $\mathcal{L}(\mathcal{A}^{\prime}) = \mathcal{L}(\mathcal{A})$ et $\mathcal{A}^{\prime}$ est déterministe complet, à $2^{\vert Q\vert}$ états. $\square$

**Commentaire du correcteur.** La construction est du cours; ce qui se juge, c'est la précision.
Points de vigilance : l'état initial est $\{q_{0}\}$ (le singleton) et non $q_{0}$ ; l'ensemble des états finaux est
formé des parties rencontrant $F$, et non des parties incluses dans $F$ — confusion classique et lourde
de conséquences, puisqu'elle rend la question 13 fausse; l'ensemble vide est un état légitime de $\mathcal{A}^{\prime}$,
non final, et c'est lui qui assure la complétude. Erreur probable : oublier de démontrer quoi que ce
soit. L'énoncé dit « donner la construction formelle », donc la preuve n'est pas formellement exigée,
mais l'identité $\widehat{\delta}^{\prime}(\{q_{0}\},m) = \bigl\{\widehat{\delta}(q_{0},m)\bigr\}$ tient en trois lignes et vaut mieux que rien — d'autant
qu'elle resservira à la question 29.

**Question 11**

**Stratégie.** La spécification décrit exactement l'image d'un ensemble d'états par une lettre,
$\bigcup_{q\in S} \delta(q,a)$, avec des ensembles représentés par des tableaux indicateurs. On alloue le tableau résultat à $0$, puis on marque à $1$ chaque état atteint.

**Rédaction.**
```
(* union etats a lettre : indicateur de l'union des delta(q, lettre)
pour q parcourant les etats marques dans le tableau etats. *)
let union etats a lettre =
let t = Array.make a.k 0 in
for q = 0 to a.k - 1 do
if etats.(q) = 1 then
List.iter (fun i -> t.(i) <- 1) (a.delta q lettre)
done;
t
```
Correction. Le tableau `t` est initialisé à $0$ partout. Une case `t.(i)` passe à $1$ si et seulement s'il
existe $q$ tel que `etats.(q) = 1` et $i \in \delta(q,$ `lettre`$)$ : c'est exactement la spécification demandée. Les
affectations multiples sont sans effet (idempotence de `t.(i) <- 1`). $\square$

Complexité. $\Theta(k)$ pour l'allocation et la boucle, plus le coût cumulé des appels à `delta` et le
parcours des listes renvoyées : $O(k +$ nombre de transitions issues de $S)$, soit $O(k^{2})$ dans le pire cas.

**Commentaire du correcteur.** Question facile, mais deux détails coûtent : allouer le tableau
de taille `Array.length etats` plutôt que `a.k` (identiques ici, mais c'est `a.k` qui est la donnée sémantique), et surtout modifier le tableau etats reçu au lieu de renvoyer un tableau neuf — ce qui
casserait la question 12, où l'on réutilise l'ensemble de départ. Point de vigilance : la fonction doit
renvoyer un tableau de $0$ et de $1$, non de booléens, conformément à la signature imposée.

**Question 12**

**Stratégie.** On applique la construction de la question 10 en codant les parties de $Q$ par des entiers :
la partie $S$ est codée par $\sum_{q\in S} 2^{q}$, et `decompose` (question 4) fait la conversion inverse, du code vers
le tableau indicateur. Une difficulté propre à l'énoncé apparaît alors : le type `automate` impose que
l'état initial soit l'état 0, alors que l'état initial de l'automate déterminisé est $\{q_{0}\}$, dont le code vaut
$2^{0} = 1$. On compose donc le codage avec la transposition qui échange $0$ et $1$.

parties de $Q$ code $\sum_{q\in S} 2^{q}$ numéro d'état

$\emptyset$ 0 1

$\{q_{0}\}$ 1 0

$\{q_{1}\}$ 2 2

$\{q_{0},q_{1}\}$ 3 3
transposition echange : $0 \leftrightarrow 1$, les autres codes inchangés
(elle place $\{q_{0}\}$ sur l'état 0, comme l'exige le type automate)

**Figure 5** – Codage des parties de $Q$ par des entiers, pour $k = 2$. Le codage binaire naturel place
$\{q_{0}\}$ en position 1; la transposition $0 \leftrightarrow 1$ rétablit la convention « l'état initial est l'état 0 ».

Rédaction.
```
(* code t : entier dont l'ecriture binaire est
l'indicateur t (le bit q a pour poids 2^q) *)
let code t =
let s = ref 0 in
for q = Array.length t - 1 downto 0 do
s := 2 * !s + t.(q)
done;
!s
```
```
(* transposition involutive qui echange les codes 0 et 1 *)
let echange x = if x = 0 then 1 else if x = 1 then 0 else x
```
`let determinise a =`
```
let kk = pow2 a.k in (* nombre de parties de Q *)
let ens x = decompose (echange x) a.k in (* partie representee par l'etat x *)
let num t = echange (code t) in (* numero d'etat de la partie t *)
let finaux = Array.make kk false in
for x = 0 to kk - 1 do
let t = ens x in
for q = 0 to a.k - 1 do
if t.(q) = 1 && a.finaux.(q) then finaux.(x) <- true
done
done;
{ k = kk;
n = a.n;
finaux = finaux;
delta = (fun x lettre ->
[ num (union (ens x) a lettre) ]) }
```
Correction. Notons $\rho$ la transposition `echange`; c'est une involution de $\left[0,2^{k} - 1\right]$ (on a $k \geq 1$
puisque $Q$ contient $q_{0}$, donc $2^{k} \geq 2$ et les codes $0$ et $1$ existent). L'application $x \mapsto$ `ens` $(x)$ est
la bijection $\beta \circ \rho$ de $\left[0,2^{k} - 1\right]$ sur les indicateurs des parties de $Q$ (composée de deux bijections,
questions 3 et 4), et `num` $= \rho \circ \gamma$ en est la réciproque. L'automate renvoyé est donc, à ce renommage
bijectif des états près, exactement l'automate $\mathcal{A}^{\prime}$ de la question 10 :

— son état initial, numéroté $0$, représente $\rho(0) = 1 = \gamma(\{q_{0}\})$, c'est-à-dire la partie $\{q_{0}\}$ : c'est
bien l'état initial de $\mathcal{A}^{\prime}$ ;

— $\delta$ renvoie une liste à un élément, dont le contenu est `num` $(\bigcup_{q\in S} \delta(q,a))$ d'après la question 11 :
l'automate est déterministe complet;
— l'état $x$ est final si et seulement si la partie qu'il représente rencontre $F$.
Un renommage bijectif des états ne modifie pas le langage reconnu; donc `determinise a` reconnaît
$\mathcal{L}(\mathcal{A})$ et est déterministe complet. $\square$

Complexité. Le calcul du tableau `finaux` coûte $\Theta(2^{k} k)$. Chaque appel à la fonction de transition
coûte $\Theta(k)$ pour `ens`, $O(k^{2})$ pour `union` et $\Theta(k)$ pour `code`, soit $O(k^{2})$.

**Commentaire du correcteur. C'est, à mon avis, la question la plus piégeuse du sujet.**
La convention « l'état initial est toujours l'état 0 », posée discrètement au moment de la définition
du type, entre en collision frontale avec le codage binaire des parties, où $\{q_{0}\}$ a pour code $1$ et où
l'état $0$ code $\emptyset$. Une copie qui écrit `delta = fun x l -> [code (union (decompose x a.k) a l)]`
construit un automate dont l'état initial représente $\emptyset$, donc qui reconnaît le langage vide : la fonction
est fausse, silencieusement. Deux remèdes acceptables : la transposition $0 \leftrightarrow 1$ retenue ici, ou bien
le décalage $x \mapsto x ou exclusif 1$ (qui échange $0 \leftrightarrow 1$, $2 \leftrightarrow 3$, etc., et convient aussi). Signaler le
problème et le traiter, même maladroitement, vaut mieux que de l'ignorer. Autre point de vigilance :
ne pas oublier que `decompose` contient une assertion — l'argument doit rester dans $\left[0,2^{k} - 1\right]$, ce
que $\rho$ respecte.

**Question 13**

**Stratégie.** Le complémentaire s'obtient en échangeant états finaux et non finaux — mais cette
opération n'est correcte que sur un automate déterministe complet. On compose donc avec la question 12.

**Rédaction.**

`let complementaire a =`
`let d = determinise a in`
```
{ d with finaux = Array.map (fun b -> not b) d.finaux }
```
Correction. Soit $\mathcal{D} =$ `determinise a`, déterministe complet et reconnaissant $\mathcal{L}(\mathcal{A})$ (question 12).
Comme $\mathcal{D}$ est déterministe complet, tout mot $m \in \Sigma_{n}^{\ast}$ possède exactement un chemin issu de l'état
initial; notons $\widehat{\delta}_{\mathcal{D}}(0,m)$ son état d'arrivée. L'automate $\mathcal{C}$ renvoyé a la même fonction de transition,
donc le même chemin, et

$m \in \mathcal{L}(\mathcal{C}) \Leftarrow\Rightarrow \widehat{\delta}_{\mathcal{D}}(0,m) \in/ F_{\mathcal{D}} \Leftarrow\Rightarrow m \in/ \mathcal{L}(\mathcal{D}) \Leftarrow\Rightarrow m \in \mathcal{L}(\mathcal{A}).$

Donc $\mathcal{L}(\mathcal{C}) = \mathcal{L}(\mathcal{A})$. $\square$

**Commentaire du correcteur.** Piège classique, et sanctionné partout : échanger les états finaux
d'un automate non déterministe ne donne pas le complémentaire. Co $n_{a}$ tre-exem $p_{a}$ le minimal, qu'il est
bon de citer en une ligne : sur $\Sigma = \{a\}$, l'automate à deux états $p_{0} -\rightarrow p_{0}$, $p_{0} -\rightarrow p_{1}$ avec $F = \{p_{1}\}$
reconnaît $a^{+}$ ; en échangeant les finaux on obtient $F = \{p_{0}\}$ et l'automate reconnaît encore $a^{\ast}$, qui
n'est pas le complémentaire de $a^{+}$. Deuxième point de vigilance, plus subtil : même sur un automate
déterministe, la complétude est indispensable — un automate déterministe incomplet (comme $\mathcal{A}_{1}$ de
la figure 1, où $q_{2}$ est bloquant, ou comme l'automate de la question 15) rejette certains mots faute
de transition, et l'échange des finaux ne les récupère pas. La fonction `determinise` de la question 12
fournit les deux propriétés d'un coup, ce qui rend la réponse tenable en deux lignes.

**Question 14**

**Stratégie.** Construction produit : on fait fonctionner les deux automates « en parallèle » sur
le même mot, en mémorisant le couple des états courants. L'acceptation demande que les deux
composantes soient finales.

**Rédaction.** Pour éviter la collision de noms avec les automates des figures 1 et 2, notons $\mathcal{B}_{1} =$
$(\Sigma_{n},Q_{1},q_{1},\delta_{1},F_{1})$ et $\mathcal{B}_{2} = (\Sigma_{n},Q_{2},q_{2},\delta_{2},F_{2})$. On pose

$\mathcal{B} = \bigl(\Sigma_{n}, Q_{1} \times Q_{2}, (q_{1},q_{2}), \delta, F_{1} \times F_{2}\bigr), \delta\bigl((p,q),a\bigr) = \delta_{1}(p,a) \times \delta_{2}(q,a).$

Lemme. Pour tout mot $m$ et tout couple $(p,q)$, $\widehat{\delta}\bigl((q_{1},q_{2}),m\bigr) = \widehat{\delta}_{1}(q_{1},m) \times \widehat{\delta}_{2}(q_{2},m)$.

Preuve par récurrence sur $\vert m\vert$. Pour $m = \epsilon$, les deux membres valent $\{(q_{1},q_{2})\} = \{q_{1}\}\times\{q_{2}\}$. Si
l'égalité vaut pour $m$, alors pour toute lettre $a$ :

$\widehat{\delta}\bigl((q_{1},q_{2}),ma\bigr) =\bigcup_{(p,q)\in\delta1(q1,m)\times\delta\widehat2(q2,m)}\delta_{1}(p,a) \times \delta_{2}(q,a)$

$= \bigcup_{p\in\delta\widehat1(q1,m)}^{\widehat}\delta_{1}(p,a) \times \bigcup_{q\in\delta\widehat2(q2,m)}\delta_{2}(q,a) = \widehat{\delta}_{1}(q_{1},ma) \times \widehat{\delta}_{2}(q_{2},ma),$
$\Bigl( \Bigr) \Bigl( \Bigr)$

la deuxième égalité résultant de ce qu'un couple $(r,s)$ appartient au membre de gauche si et seulement
s'il existe $p$ et $q$ avec $r \in \delta_{1}(p,a)$ et $s \in \delta_{2}(q,a)$ — les deux choix étant indépendants, puisque $p$ et $q$
parcourent des ensembles distincts. $\square$

Conclusion. $m \in \mathcal{L}(\mathcal{B})$ si et seulement si $\widehat{\delta}((q_{1},q_{2}),m)$ rencontre $F_{1} \times F_{2}$, c'est-à-dire s'il
$1$ et $s \in \widehat{\delta}_{2}(q_{2},m) \cap F_{2}$, c'est-à-dire si $m \in \mathcal{L}(\mathcal{B}_{1})$ et $m \in \mathcal{L}(\mathcal{B}_{2})$. Donc
$\frac{existe r \in \delta_{1}(q_{1},m) \cap F}{\mathcal{L}(\mathcal{B}) = \mathcal{L}(\mathcal{B}_{1}) \cap \mathcal{L}(\mathcal{B}_{2}).}\widehat$
$\square$

états de $\mathcal{B}1$ en abscisse

$p0,q0 a p1,q0 p2,q0$

$a$ **état** $=$ **couple (état de** $\mathcal{B}_{1}$**, état**
**de** $\mathcal{B}_{2}$**)**
$p_{0,q1} p_{1,q1} p_{2,q1}$ **final** $\Leftarrow\Rightarrow$ les deux **compo-**
$a$ **santes sont finales**
**(pour l'union, on prendrait**
états de $\mathcal{B}2 (F_{1} \times Q_{2}) \cup (Q_{1} \times F_{2})$**)**

**Figure 6** – L'automate produit : ses états forment la grille $Q_{1} \times Q_{2}$ et une lettre déplace simultanément les deux coordonnées. Un chemin acceptant est un chemin acceptant dans chaque automate,
lu sur la même étiquette.

**Commentaire du correcteur.** L'énoncé impose l'ensemble d'états $Q_{1} \times Q_{2}$ : la seule liberté
porte sur $\delta$ et $F$. Erreur probable : prendre $F = \left(F_{1} \times Q_{2}) \cup (Q_{1} \times F_{2})$, qui donne l'union et non
l'intersection; ou définir $\delta((p,q),a) = \delta_{1}(p,a) \cup \delta_{2} q,a)$, ce qui n'a même pas le bon type. Point de
vigilance : dans le cas non déterministe, il faut prendre le produit cartésien des deux ensembles de
successeurs, et l'argument d'indépendance des choix mérite d'être écrit — c'est là que la preuve se
joue. À noter, pour l'union de deux automates non déterministes, le produit fonctionne aussi mais
la construction usuelle (deux copies disjointes) échouerait ici : le type impose un unique état initial.

## Partie 3 — Opérations arithmétiques

**Question 15**

**Stratégie.** L'addition binaire se fait de droite à gauche dans l'écriture usuelle, c'est-à-dire du poids
faible au poids fort : exactement le sens de lecture des mots. La seule information à mémoriser d'un
rang au suivant est la retenue, qui vaut $0$ ou $1$ : d'où deux états. Le mot est accepté lorsqu'il ne reste
pas de retenue en fin de lecture.

**Rédaction.** On note $\langle a,b,c\rangle$ la lettre de $\Sigma_{3}$ de composantes $a$ (ligne 1), $b$ (ligne 2), $c$ (ligne 3). On
pose $\mathcal{A}_{+} = (\Sigma_{3},\{r_{0},r_{1}\},r_{0},\delta_{+},\{r_{0}\})$, l'état $r_{e}$ signifiant « retenue $e$ », avec, pour $e \in \{0,1\}$ :

$\Bigl\{ \prime \prime \prime$
$\bigl( \bigr) \{r_{e} \}$ si $a + b + e = c + 2e$ pour un (unique) $e \in \{0,1\},$
$\delta_{+} r_{e},\langle a,b,c\rangle =$
$\emptyset$ sinon, c'est-à-dire si $a + b + e /\equiv c [2].$

Explicitement :

état lettres menant en $r_{0}$ lettres menant en $r_{1}$

$r_{0} \left\langle0,0,0\right\rangle, \langle1,0,1\rangle, \langle0,1,1\rangle \left\langle1,1,0\right\rangle$
$r_{1} 0,0,1 1,0,0 , \langle0,1,0\rangle, \langle1,1,1\rangle$

Les quatre autres couples (état, lettre) n'ont pas de transition : l'automate est déterministe mais
incomplet.

$\langle0,0,0\rangle,\langle1,0,1\rangle,\langle0,1,1\rangle \langle1,0,0\rangle,\langle0,1,0\rangle,\langle1,1,1\rangle$
$\langle1,1,0\rangle$

$r_{0} r_{1}$

$\langle0,0,1\rangle$
retenue $0$ (état final) retenue $1$

**Figure 7** – L'automate de l'addition : l'état est la retenue courante, et une transition existe si et
seulement si le bit de somme $c$ a la bonne parité. Le mot est accepté quand la retenue finale est
nulle.

**Commentaire du correcteur.** La question demande de donner l'automate, sans justification
(celle-ci vient à la question suivante) : il faut donc être complet et précis sur les transitions, sans
perdre de temps. Deux pièges : oublier que l'état de retenue nulle est aussi l'état initial et l'état final
(le mot vide est accepté, et $0 + 0 = 0$); et déclarer l'automate complet en ajoutant un puits, ce qui
n'est pas faux mais coûte un troisième état, en contradiction avec l'énoncé. Point de vigilance : ne
pas confondre les rôles des lignes; ici la ligne 3 porte la somme.

**Question 16**

**Stratégie.** On démontre par récurrence sur la longueur du préfixe lu l'invariant qui donne son
sens à l'état : « après $j$ lettres, l'automate est dans l'état $r_{e}$ si et seulement si les valeurs partielles
vérifient $V_{1}+V_{2} = V_{3}+e2^{j}$ ». Le facteur $2^{j}$ est le poids de la retenue, qui « attend » au rang suivant.
On conclut en $j = \vert m\vert$.

**Rédaction.** Soit $m = m_{0} \cdot\cdot\cdot m_{\ell-1}$ avec $m_{j} = \langle a_{j},b_{j},c_{j}\rangle$. Pour $0 \leq j \leq \ell$, posons

$A_{j} = \sum_{l<j}^{l}2 a_{l}, B_{j} = \sum_{l<j}^{l}2 b_{l}, C_{j} = \sum_{l<j}^{l}2 c_{l}.$

Notons $S_{j} = \widehat{\delta}_{+}(r_{0},m_{0} \cdot\cdot\cdot m_{j-1})$ l'ensemble des états atteints après lecture de $j$ lettres. Observons
d'emblée que $0 \leq A_{j},B_{j},C_{j} \leq 2^{j} - 1$ (somme des poids $2^{l}$, $l < j$), donc

$-2^{j} < A_{j} + B_{j} - C_{j} < 2^{j+1}.$ ( $B_{j}$)

Invariant. Pour tout $j \in \left[0,\ell\right]$ :

$S_{j} = \bigl\{r_{e} : e \in \{0,1\}$ et $A_{j} + B_{j} = C_{j} + e2^{j} \bigr\}.$ ( $I_{j}$)

Preuve par récurrence sur $j$.
— $j = 0$ : $S_{0} = \{r_{0}\}$, et $A_{0} + B_{0} = 0 = C_{0} + 0 \cdot 2^{0}$ tandis que $A_{0} + B_{0} = C_{0} + 1 \cdot 2^{0}$ est faux. $(I_{0})$
est donc vraie.
— Hérédité. Supposons $(I_{j})$ vraie avec $j < \ell$ et notons $\langle a,b,c\rangle = m_{j}$. Par définition de $\delta_{+}$ et de
$\widehat{\delta}_{+}$, pour $e^{\prime} \in \{0,1\}$ :

$r_{e}\prime \in S_{j+1} \Leftarrow\Rightarrow \exists e \in \{0,1\}, r_{e} \in S_{j}$ et $a + b + e = c + 2e^{\prime}.$

Il suffit donc de montrer, en utilisant $(I_{j})$, l'équivalence

$\Bigl( j \prime\Bigr) \prime j_{+1}$
$\exists e \in \{0,1\}, A_{j} + B_{j} = C_{j} + e2$ et $a + b + e = c + 2e \Leftarrow\Rightarrow A_{j+1} + B_{j+1} = C_{j+1} + e 2 .$

Sens direct. Si un tel $e$ existe, alors

$A_{j+1} + B_{j+1} = A_{j} + B_{j} + 2^{j}(a + b) = C_{j} + 2^{j}(a + b + e) = C_{j} + 2^{j}(c + 2e^{\prime}) = C_{j+1} + e^{\prime}2^{j+1}.$

Sens réciproque. Supposons $A_{j+1} + B_{j+1} = C_{j+1} + e^{\prime}2^{j+1}$ et posons $e = c + 2e^{\prime} - a - b \in \mathbb{Z}$.
Le calcul précédent, lu à l'envers, donne $A_{j} + B_{j} = C_{j} + e2^{j}$, et la majoration $(B_{j}\right)$ impose
$-1 < e < 2$, donc $e \in \{0,1\}$; enfin $a + b + e = c + 2e^{\prime}$ par définition de $e$. D'où $(I_{j+1}$ .

Conclusion. Prenons $j = \ell$. Comme $A_{\ell} = v_{1}(m)$, $B_{\ell} = v_{2}(m)$, $C_{\ell} = v_{3}(m)$ :

$m \in \mathcal{L}(\mathcal{A}_{+}) \Leftarrow\Rightarrow r_{0} \in \widehat{\delta}_{+}(r_{0},m) \Leftarrow\Rightarrow v_{1}(m) + v_{2}(m) = v_{3}(m) + 0 \Leftarrow\Rightarrow m \in L_{+}.$

Donc $\mathcal{L}(\mathcal{A}_{+}) = L_{+}$. $\square$

**Remarque.** On voit sur cette preuve pourquoi $r_{1}$ ne doit pas être final : accepter en retenue $1$
reviendrait à écrire $v_{1} + v_{2} = v_{3} + 2^{\ell}$, c'est-à-dire à autoriser un débordement hors du mot. C'est
aussi pourquoi l'automate est nécessairement incomplet : une lettre de mauvaise parité rend l'égalité
impossible pour toute continuation.

**Commentaire du correcteur.** La difficulté est d'écrire un invariant quantifié correctement.
L'énoncé « l'état vaut la retenue » n'est pas un invariant tant qu'on n'a pas dit ce que « retenue » signifie sur les valeurs partielles : c'est le terme $e2^{j}$ qui porte tout. Erreurs probables : oublier
le facteur $2^{j}$ ; ne démontrer qu'une inclusion (il faut les deux sens, et l'équivalence dans $(I_{j})$ les
donne d'un coup); ne pas traiter le cas où le chemin se bloque, alors que c'est précisément lui qui
exclut les mots de mauvaise parité. Point de vigilance : la récurrence porte sur les préfixes, pas sur
les mots — une récurrence « sur $m$ » mal posée ne mène nulle part.

**Question 17**

**Stratégie.** $L_{\times}$ n'est pas reconnaissable, et l'outil au programme pour le démontrer est le lemme de
l'étoile. Il faut fabriquer, pour chaque taille $N$, un mot de $L_{\times}$ assez long dont tout facteur pompable
soit inoffensif à repérer : on choisit $v_{1} = v_{2} = 2^{p}$ et $v_{3} = 2^{2p}$, dont les écritures commencent par de
longs blocs de zéros. Le pompage décale alors de $t$ rangs l'unique $1$ de chacune des trois lignes : il
multiplie $v_{1}$, $v_{2}$ et $v_{3}$ par $2^{t}$ chacun, donc le produit $v_{1} \times v_{2}$ par $2^{2t}$ alors que $v_{3}$ n'est multiplié que
par $2^{t}$ : l'égalité est détruite.

**Rédaction.** $L_{\times}$ n'est pas reconnaissable.
Raisonnons par l'absurde en supposant $L_{\times}$ reconnu par un automate à $N$ états. Posons $p = N$
et considérons le mot $m$ de longueur $2p + 1$ sur $\Sigma_{3}$ défini par

$\pi_{1}(m) = 0^{p} 10^{p}, \pi_{2}(m) = 0^{p} 10^{p}, \pi_{3}(m) = 0^{2p} 1.$

(Les trois projections ont bien la même longueur $2p+1$, ce qui définit un mot de $\Sigma_{3}^{\ast}$.) On a $v_{1}(m) =$
$v_{2}(m) = 2^{p}$ et $v_{3}(m) = 2^{2p}$, donc $v_{1}(m)\times v_{2}(m) = 2^{2p} = v_{3}(m)$ : $m \in L_{\times}$. De plus $\vert m\vert = 2p+1 \geq N$.

Le lemme de l'étoile s'applique : il existe $x,y,z$ tels que $m = xyz$, $\vert xy\vert \leq N = p$, $y /= \epsilon$
et $xy^{\ast}z \subseteq L_{\times}$. Posons $t = \vert y\vert \geq 1$. Comme $\vert xy\vert \leq p$, le facteur $y$ est entièrement contenu dans
le préfixe formé des $p$ premières lettres de $m$, lesquelles valent toutes $\langle0,0,0\rangle$. Considérons alors
$m^{\prime} = xy^{2}z \in L_{\times}$ : il est obtenu à partir de $m$ en insérant $t$ lettres $\langle0,0,0\rangle$ dans ce préfixe, donc

$\pi_{1}(m^{\prime}) = 0^{p+t} 10^{p}, \pi_{2}(m^{\prime}) = 0^{p+t} 10^{p}, \pi_{3}(m^{\prime}) = 0^{2p+t} 1,$

d'où $v_{1}(m^{\prime}) = v_{2}(m^{\prime}) = 2^{p+t}$ et $v_{3}(m^{\prime}) = 2^{2p+t}$. Or

$v_{1}(m^{\prime}) \times v_{2}(m^{\prime}) = 2^{2p+2t} /= 2^{2p+t} = v_{3}(m^{\prime})$ puisque $t \geq 1.$

Donc $m^{\prime} \in/ L_{\times}$, ce qui contredit $xy^{\ast}z \subseteq L_{\times}$. Aucun automate fini ne reconnaît $L_{\times}$. $\square$

$p$ lettres $\langle0,0,0\rangle$ : le facteur $y$ y est piégé

$\pi1 0\cdot\cdot\cdot0 1 0\cdot\cdot\cdot0 0$

$\pi2 0\cdot\cdot\cdot0 1 0\cdot\cdot\cdot0 0$

$\pi3 0\cdot\cdot\cdot0 0 0\cdot\cdot\cdot0 1$

$xy$

**Figure 8** – Le mot $m$ utilisé pour le lemme de l'étoile : $v_{1} = v_{2} = 2^{p}$, $v_{3} = 2^{2p}$. Comme $\vert xy\vert \leq N = p$,
le facteur pompé $y$ n'est fait que de lettres nulles; le pomper décale les trois $1$ du même nombre de
rangs, ce qui multiplie $v_{1}$, $v_{2}$ et $v_{3}$ par $2^{t}$ — mais le produit, lui, est multiplié par $2^{2t}$.

**Remarque.** Ce résultat est le pivot du sujet : c'est parce que la multiplication n'est pas reconnaissable — et l'addition oui (question 16) — que la méthode des parties 4 et 5 s'applique à l'arithmétique
de Presburger (sans multiplication) et pas à l'arithmétique complète.

**Commentaire du correcteur.** Deux pièges. Le premier est de croire à la reconnaissabilité parce
qu'un « automate qui multiplie » semble concevable : il faudrait mémoriser une retenue non bornée,
ce qu'un nombre fini d'états interdit. Le second est d'appliquer le lemme de l'étoile à un mot mal
choisi : si l'on prend $v_{1} = v_{2}$ quelconques, le pompage peut tomber sur des lettres non nulles et la
contradiction ne se lit plus. Le choix $0^{p}10^{p}$ pour les deux facteurs concentre toute l'information après

la zone pompable. Points de vigilance dans la rédaction : vérifier $\vert m\vert \geq N$ (condition d'application
du lemme); vérifier que les trois projections ont même longueur (sans quoi $m$ n'est pas un mot
de $\Sigma_{3}^{\ast}$); utiliser $i = 2$ (ou tout $i \geq 2$) et non $i = 0$, qui marcherait aussi ici mais demande $t \leq$
$p$ pour rester licite. Signalons enfin que l'énoncé ne précise pas si « reconnaissable » signifie «
par un automate déterministe » ou « non déterministe » : c'est indifférent, par le théorème de
déterminisation (question 10).
## Partie 4 — Arithmétique de Presburger

**Remarque** (Périmètre du programme)**.** Le programme d'option informatique de MP précise que «
l'étude des quantificateurs est hors programme » en logique, et que la déduction naturelle n'y est
présentée que pour le calcul propositionnel. Cette partie sort donc du cours : c'est pourquoi l'énoncé
définit lui-même, intégralement, la syntaxe et la sémantique des formules, et fournit en annexe le jeu
de règles de déduction — y compris deux règles supplémentaires ( $ax_{=}$ et $sub_{=}$) qui n'appartiennent
pas au système propositionnel du cours. La consigne qui s'impose est donc stricte : ne rien utiliser
qui ne soit dans l'énoncé, et en particulier n'invoquer aucune règle de quantificateur qui n'y figure
pas.

**Question 18**

**Stratégie.** « $x$ est pair » signifie « $x$ est la somme de deux entiers égaux ». La seule difficulté est
de n'utiliser que ce qui est autorisé : variables, addition, égalité, quantificateurs.

**Rédaction.** On pose
$div_{2}(x) := \exists y. x = y + y$

La variable libre est $x$; $y$ est liée. Pour une assignation $a$ de $x$, la formule est vraie si et seulement
s'il existe $N \in \mathbb{N}$ tel que $a(x) = 2N$, c'est-à-dire si et seulement si $a(x)$ est divisible par $2$. $\square$

**Commentaire du correcteur.** Question de mise en jambes. Deux pièges de syntaxe : écrire «
$x = 2y$ » (le symbole $2$ n'existe pas dans le langage, et la multiplication non plus), ou « $\exists y. x/2 = y$
» (pas de division). Point de vigilance : les variables sont à valeurs dans $\mathbb{N}$, ce qui rend beaucoup de
formules plus simples qu'à valeurs dans $\mathbb{Z}$ — on s'en servira à la question suivante pour définir $\leq$ et
donc « être le plus petit élément non nul ».

**Question 19**

**Stratégie.** Puisque $n$ n'est pas un terme, il faut le fabriquer : on définit d'abord « $x = 0$ », puis
« $x = 1$ », puis « $x = n$ » comme somme de $n$ variables toutes égales à $1$. Le point astucieux est «
$x = 0$ », qui s'exprime sans constante par $x = x + x$; puis « $x = 1$ » se dit : « $x$ n'est pas nul et $x$
est plus petit que tout entier non nul ».

**Rédaction.** Posons successivement, avec des variables deux à deux distinctes :

$\varphi_{\leq}(x,y) := \exists z. y = x + z$ ( $x \leq y$, formule donnée dans l'énoncé);
$z_{0}(x) := x = x + x$ ( $x = 0$);
$u_{1}(x) := \neg z_{0}(x) \wedge \forall y.\bigl(\neg z_{0}(y) \rightarrow \varphi_{\leq}(x,y)\bigr)$ ( $x = 1$).

Justification de $z_{0}$ et $u_{1}$. Dans $\mathbb{N}$, $x = x+x \Leftarrow\Rightarrow x = 0$. Ensuite $u_{1}(x)$ dit : $x /= 0$ et $x \leq y$ pour
tout $y /= 0$; en prenant $y = 1$ on obtient $x \leq 1$, et avec $x /= 0$ il vient $x = 1$. Réciproquement $x = 1$
vérifie ces deux conditions, car tout entier non nul est $\geq 1$.

On définit alors $f_{n}$ par récurrence sur $n$, en prenant à chaque étape des variables fraîches $y_{n},t_{n}$
(l'ensemble $V$ est infini, et la condition de l'énoncé — pour former $\exists x.\phi$, la variable $x$ ne doit pas
déjà apparaître juste après un quantificateur dans $\phi$ — est ainsi respectée) :

$f_{0}(x) := z_{0}(x), f_{n+1}(x) := \exists y_{n}. \exists t_{n}. \bigl(f_{n}(y_{n}) \wedge u_{1}(t_{n}) \wedge x = y_{n} + t_{n}\bigr).$

Preuve que $f_{n}(x)$ est vraie si et seulement si $x = n$, par récurrence sur $n$. Pour $n = 0$ c'est la
justification de $z_{0}$. Supposons le résultat pour $n$. Alors, pour une assignation $a$ :

$\left[f_{n+1}\right]_{a}$ vrai $\Leftarrow\Rightarrow \exists N,M \in \mathbb{N}, \bigl(\left[f_{n}\right]_{[yn\mapsto N]}$ vrai$, M = 1, a(x) = N + M\bigr) \Leftarrow\Rightarrow a(x) = n + 1,$

la deuxième équivalence utilisant l'hypothèse de récurrence ( $N = n$) et l'unicité de $M = 1$. $\square$

**Remarque.** La taille de $f_{n}$ croît linéairement en $n$ : la formule $f_{n}$ comporte de l'ordre de $n$ quantificateurs. On pourrait la rendre logarithmique en codant $n$ par doublements successifs ( $x = y + y$
répété), mais l'énoncé ne demande rien de tel.

**Commentaire du correcteur.** L'avertissement « $n$ n'est pas un terme » est un signal : la faute
attendue est d'écrire $f_{n}(x) := (x = n)$ ou $x = \{1 + \cdot\}\cdot\{\cdot + 1\}$, où $1$ est une constante illégale. Le second
$n$
piège est de définir $x = 1$ sans définir $x = 0$ d'abord — il faut bien un point de départ. Point
de vigilance : la définition de $f_{n}$ est par récurrence sur $n$, c'est-à-dire qu'on définit une famille de
formules et non une formule unique; il faut le dire, et il faut prendre des variables fraîches à chaque
étage, faute de quoi la formule obtenue ne serait plus une formule légale au sens de l'énoncé.

**Question 20**

**Stratégie.** Trois choses à éliminer, dans cet ordre : les connecteurs $\vee$ et $\rightarrow$, le quantificateur $\forall$ (par
les équivalences classiques, à vérifier sémantiquement), puis les termes composés dans les égalités
atomiques. Ce dernier point est le vrai travail : on aplatit un terme en introduisant une variable
fraîche par nœud d'addition, quantifiée existentiellement.

$\varphi1 \vee \varphi2 \equiv \forall x.\varphi \equiv t1 = t2 \equiv$
formule $\neg^{(\neg\varphi}1 \wedge^{\neg\varphi}2^{)} \neg\exists x.\neg\varphi \exists^{z.(\theta}t1^{(z) \wedge \theta}t2^{(}a^{z)}t^{)}$ omes aplatis :
sans $\vee$, sans $\rightarrow$ sans $\forall$
quelconque $\varphi$ forme simple

**Figure 9** – Les trois passes de la mise en forme simple. Chaque flèche est une réécriture descendante
(par induction structurelle), et chacune préserve l'ensemble des variables libres ainsi que la valeur
de vérité sous toute assignation.

**Rédaction.** Soit $\varphi$ une formule de Presburger. On procède en trois étapes, chacune par induction
structurelle sur la formule (resp. sur les termes).
Étape 1 : élimination de $\vee$, $\rightarrow$ et $\forall$. Pour toutes formules $\varphi_{1},\varphi_{2}$, toute variable $x$ et toute
assignation $a$ des variables libres concernées, on a les équivalences sémantiques

$\varphi_{1} \rightarrow \varphi_{2} \equiv \neg\bigl(\varphi_{1} \wedge \neg\varphi_{2}\bigr), \varphi_{1} \vee \varphi_{2} \equiv \neg\bigl(\neg\varphi_{1} \wedge \neg\varphi_{2}\bigr), \forall x.\varphi \equiv \neg\exists x.\neg\varphi.$

Les deux premières se vérifient sur les tables de vérité des connecteurs (elles ne dépendent que des
valeurs de vérité de $\varphi_{1}$ et $\varphi_{2}$ sous $a$). Pour la troisième : $\left[\forall x.\varphi\right]_{a}$ est vrai si et seulement si $\left[\varphi\right]_{a[x\mapsto N]}$
est vrai pour tout $N \in \mathbb{N}$, si et seulement s'il n'existe pas de $N$ rendant $\neg\varphi$ vrai, c'est-à-dire si

et seulement si $\left[\neg\exists x.\neg\varphi\right]_{a}$ est vrai. En remplaçant de proche en proche, par induction structurelle
sur $\varphi$ (le remplacement se fait à chaque nœud, les sous-formules étant déjà traitées), on obtient
une formule équivalente n'utilisant que $\neg$, $\wedge$, $\exists$ et les égalités atomiques, avec le même ensemble de
variables libres.
Étape 2 : aplatissement des termes. Pour un terme $t$ et une variable $z$ n'apparaissant pas dans
$t$, définissons par induction structurelle sur $t$ la formule $\theta_{t}(z)$ :

$\theta_{x}(z) := (z = x)$ si $t = x \in V, \theta_{t1+t2}(z) := \exists u.\exists v.\bigl(\theta_{t1}(u) \wedge \theta_{t2}(v) \wedge z = u + v\bigr),$

où $u$ et $v$ sont deux variables fraîches (n'apparaissant ni dans $t_{1}$, ni dans $t_{2}$, ni ailleurs dans la formule
en construction).
Lemme. Pour toute assignation $a$ des variables de $t$ et tout $N \in \mathbb{N}$ : $\left[\theta_{t}(z)\right]_{a[z\mapsto N]}$ est vrai si et
seulement si $N$ est la valeur du terme $t$ sous $a$.
Preuve par induction sur $t$. Si $t = x$, $\theta_{t}(z)$ est $z = x$, vraie si et seulement si $N = a(x)$. Si
$t = t_{1} + t_{2}$, la formule $\theta_{t}(z)$ est vraie sous $a[z \mapsto N]$ si et seulement s'il existe $N_{1},N_{2}$ tels que $\theta_{t1}(u)$
soit vraie sous $a[u \mapsto N_{1}]$, $\theta_{t2}(v)$ vraie sous $a[v \mapsto N_{2}]$ et $N = N_{1} + N_{2}$ ; par hypothèse d'induction,
cela équivaut à $N_{1} = val_{a}(t_{1})$, $N_{2} = val_{a}(t_{2})$ et $N = N_{1} + N_{2}$, c'est-à-dire à $N = val_{a}(t)$. (Les
variables fraîches garantissent que les substitutions ne capturent aucune variable de $t$.) $\square$

$+ z$ (variable fraîche)
Chaque nœud interne reçoit une variable fraîche
et produit un atome variable $=$ variable $+$ va-
$u + x_{3} v$ riable ; chaque feuille produit un atome variable
$=$ variable. Ici :
$\theta(z) = \exists u.\exists v.\bigl(\theta_{x_{1}+x_{2}}(u) \wedge (v = x_{3}) \wedge z = u + v\bigr)$.
$x_{1} x_{2}$

**Figure 10** – Aplatissement du terme $(x_{1}+x_{2})+x_{3}$ : on parcourt son arbre syntaxique et on nomme
chaque nœud interne par une variable fraîche quantifiée existentiellement. Le nombre de variables
introduites est le nombre de nœuds de l'arbre, donc la taille de la formule reste linéaire en celle du
terme.

On en déduit, pour deux termes quelconques et $z$ fraîche :

$t_{1} = t_{2} \equiv \exists z.\bigl(\theta_{t1}(z) \wedge \theta_{t2}(z)\bigr),$

puisque les deux membres expriment « il existe un entier qui est à la fois la valeur de $t_{1}$ et celle de
$t_{2}$ ». Or la formule de droite ne contient que $\exists$, $\wedge$ et des égalités atomiques de la forme (variable $=$
variable) ou (variable $=$ variable $+$ variable) : elle satisfait le point (iii).
Étape 3 : conclusion. On applique l'étape 1 à $\varphi$, puis l'étape 2 à chacune de ses égalités atomiques
(l'étape 2 n'introduit ni $\vee$, ni $\rightarrow$, ni $\forall$, donc ne détruit pas le travail de l'étape 1; et l'étape 1
n'introduit aucun atome nouveau). Quitte à renommer les variables liées par des variables fraîches
— ce qui ne change pas la valeur de vérité — la formule obtenue est une formule légale au sens de
l'énoncé, elle a les mêmes variables libres que $\varphi$ et lui est équivalente : elle est sous forme simple.
$\square$

**Commentaire du correcteur.** C'est la question la plus technique de la partie 4, et je la crois
nettement discriminante. Ce que je vois comme le point de rupture : beaucoup de copies traiteront
(i) et (ii) — trois équivalences bien connues — et s'arrêteront là, en oubliant (iii), qui est pourtant
l'essentiel du travail et la clé de la partie 5 (c'est parce que les atomes sont aplatis que trois automates de base suffisent). Autres points de vigilance : justifier les équivalences sémantiquement (par
la définition de $\left[\cdot\right]_{a}$) et pas par un « c'est classique »; dire que la réécriture est une induction structurelle, donc qu'elle termine; et prendre des variables fraîches, sans quoi on fabrique des captures

de variables et des formules illégales. Erreur probable enfin : croire qu'il faut aussi éliminer $\neg$ devant
les atomes (mise en forme prénexe ou normale) — ce n'est pas demandé, la forme simple autorise $\neg$
n'importe où.

**Question 21**

**Stratégie.** Le séquent est propositionnel : $\varphi(x)$ et $\psi(y)$ jouent le rôle de deux propositions atomiques $A$ et $B$, et aucune règle de quantificateur n'est nécessaire (il n'y en a d'ailleurs pas dans
l'annexe). On dépile les deux implications par $\rightarrow_{i}$, puis on raisonne par cas sur $A \vee B$ avec $\vee_{e}$ ; la
branche $A$ est absurde puisque $\neg A$ est en hypothèse.

**Rédaction.** Notons $A = \varphi(x)$, $B = \psi(y)$ et $\Gamma = A \vee B, \neg A$ (les contextes sont des ensembles de
formules). Construisons d'abord la dérivation $\mathcal{D}$ de $\Gamma,A \dashv B$ :

$ax ax$
$\frac{\Gamma,A \dashv \neg A \Gamma,A \dashv A}{\Gamma,A \dashv \perp} \neg$
$\mathcal{D} = \frac{e}{\Gamma,A \dashv B} \perp_{e}$

(les deux axiomes sont licites car $\neg A \in \Gamma$ et $A$ figure dans le contexte). On assemble ensuite :

$ax \mathcal{D} ax$
$\frac{\Gamma \dashv A \vee B \Gamma,B \dashv B}{\Gamma \dashv B} \vee$
$\frac{e}{A \vee B \dashv \neg A \rightarrow B} \rightarrow$
$\frac{i}{\dashv (A \vee B) \rightarrow (\neg A \rightarrow B)} \rightarrow i$

Le séquent $\dashv (\varphi(x) \vee \psi(y)) \rightarrow (\neg\varphi(x) \rightarrow \psi(y))$ est donc prouvable. $\square$

**Commentaire du correcteur.** Le programme d'option informatique de MP (section 2.3, Déduction naturelle pour la logique propositionnelle) précise que « toute technicité dans les preuves dans
ce système est à proscrire » : la preuve attendue est courte, et c'est la lisibilité de l'arbre qui compte.
Points de vigilance. (i) Les deux $\rightarrow_{i}$ doivent être appliqués à la racine : on part du bas, on décharge
$A \vee B$ puis $\neg A$ dans le contexte. (ii) La règle $\vee_{e}$ exige trois prémisses, dont deux avec la même
conclusion $C$ : oublier la troisième est l'erreur la plus fréquente sur cette règle. (iii) La branche $A$
ne se conclut pas par $ax$ (on veut $B$, pas $A$) : il faut passer par $\perp$ via $\neg_{e}$, puis $\perp_{e}$. (iv) On n'a pas
besoin du tiers exclu ni de RAA ici : les invoquer n'est pas faux, mais allonge inutilement. Enfin, les
variables $x$ et $y$ ne jouent aucun rôle — si une copie tente une règle d'introduction du quantificateur,
elle sort du jeu de règles fourni.

**Question 22**

**Stratégie.** La transitivité s'écrit $(x = y \wedge y = z) \rightarrow x = z$. Pour la prouver, il faut disposer des
deux égalités dans le contexte (la règle $sub_{=}$ exige une hypothèse de la forme $x = t$) : on utilise
donc $cut$ pour scinder la conjonction, puis $sub_{=}$ avec l'hypothèse $x = y$ appliquée à la formule
$\varphi = (x = z)$, dont la substituée est $\varphi[y/x] = (y = z)$, elle-même axiome.

**Rédaction.** La formule demandée est

$\varphi(x,y,z) := (x = y \wedge y = z) \rightarrow x = z$

Ses trois variables libres sont $x$, $y$, $z$, et elle exprime bien la transitivité de l'égalité sur les variables.
Notons $\Gamma_{0} = x = y, y = z$. La règle $sub_{=}$, appliquée avec la variable $x$, le terme $t = y$ et la
formule $\varphi = (x = z)$ — pour laquelle $\varphi[y/x]$ est $(y = z)$ — transforme une preuve de $\Gamma_{0} \dashv y = z$ en

une preuve de $\Gamma_{0} \dashv x = z$. D'où l'arbre :

$ax$
$\frac{x = y, y = z \dashv y = z}{x = y, y = z \dashv x = z} sub$
$\frac{=}{x = y \wedge y = z \dashv x = z} cut$

$\rightarrow_{i}$
$\dashv (x = y \wedge y = z) \rightarrow x = z$

La règle $cut$ de l'annexe est exactement $\frac{\Gamma,A,B \dashv C}{\Gamma,A \wedge B \dashv C}$, appliquée ici avec $\Gamma = \emptyset$, $A = (x = y)$,

$B = (y = z)$, $C = (x = z)$; la règle $\rightarrow_{i}$ décharge enfin la conjonction. $\square$

**Remarque.** La règle $ax_{=}$ ( $\Gamma \dashv t = t$, la réflexivité) n'est pas nécessaire ici, mais elle le deviendrait
pour prouver la symétrie : de $x = y$ on tire $y = x$ en appliquant $sub_{=}$ à $\varphi = (y = x)$, dont la
substituée $\varphi[y/x]$ est $(y = y)$, obtenue par $ax_{=}$. Le lecteur pourra vérifier que cet arbre a la même
forme que celui ci-dessus.

**Commentaire du correcteur.** Deux difficultés, toutes deux de lecture des règles. (i) $sub_{=}$ se lit
de bas en haut comme les autres règles : la prémisse est la formule substituée, la conclusion la formule
d'origine. Se tromper de sens conduit à un arbre inversé et faux. (ii) $sub_{=}$ exige que l'hypothèse
$x = t$ soit dans le contexte : d'où la nécessité de $cut$ pour casser la conjonction avant de l'utiliser.
$g$
Une copie qui essaie $\wedge e$ obtient $\Gamma \dashv x = y$ comme conclusion d'une branche, ce qui ne met pas
$x = y$ dans le contexte de l'autre branche : c'est le piège de la question. Point de vigilance enfin sur
la formule elle-même : elle doit avoir exactement trois variables libres, donc pas de quantificateur
en tête; écrire $\forall x\forall y\forall z.(...)$ serait une formule close, à zéro variable libre, ce qui ne répond pas à
l'énoncé (et rendrait la preuve impossible avec le jeu de règles fourni, puisqu'il n'y a pas de règle
pour $\forall$).
## Partie 5 — Retour sur les automates

**Question 23**

**Stratégie.** Il s'agit de calculer l'ensemble des états co-accessibles par des transitions nulles : on
part des états finaux et on remonte les transitions étiquetées par la lettre nulle. Comme la fonction
$\delta$ n'est donnée que « en avant », on ne peut pas remonter les arcs; on calcule donc le plus petit point
fixe par saturation : on marque les états finaux, puis on marque tout état dont un successeur par la
lettre nulle est marqué, et l'on recommence jusqu'à stabilisation.

**Rédaction.** On note $0$ la lettre de $\Sigma_{n}$ dont toutes les composantes sont nulles. Une « suite de
transitions » pouvant être vide, tout état final doit rester final : l'ensemble cherché est $F^{\prime} = \{q \in$
$Q : \exists p \geq 0, \widehat{\delta}(q,0^{p}) \cap F /= \emptyset\}$.

`let sans_zero a =`
`let zero = Array.make a.n 0 in`
`let f = Array.copy a.finaux in`
`let change = ref true in`
`while !change do`
`change := false;`
`for q = 0 to a.k - 1 do`
`if not f.(q) then`
`List.iter`
```
(fun r -> if f.(r) then (f.(q) <- true; change := true))
```

`(a.delta q zero)`
`done`
`done;`
`{ a with finaux = f }`

Terminaison. Le tableau `f` ne reçoit que des passages de `false` à `true`; à chaque tour de boucle
`while` où `change` devient vrai, le nombre de cases vraies augmente d'au moins $1$. Ce nombre est
majoré par $k$, donc il y a au plus $k + 1$ tours.
Correction. Notons $M$ l'ensemble des états marqués en sortie. (i) $M \subseteq F^{\prime}$ : par récurrence sur
l'ordre des marquages, un état est marqué soit parce qu'il est final ( $p = 0$), soit parce qu'il a un
successeur par $0$ déjà marqué, donc dans $F^{\prime}$ par hypothèse de récurrence, d'où $q \in F^{\prime}$. (ii) $F^{\prime} \subseteq M$ :
par récurrence sur le plus petit $p$ tel que $\widehat{\delta}\left(q,0^{p})$ rencontre $F$. Si $p = 0$, $q$ est final donc marqué
dès l'initialisation. Si $p \geq 1$, il existe $r \in \delta q,0)$ tel que $\widehat{\delta}(r,0^{p-1})$ rencontre $F$ ; par hypothèse de
récurrence $r$ est marqué en sortie, donc $r$ l'était déjà à la fin d'un certain tour; le tour suivant
examine $q$ et le marque (sinon la boucle se serait arrêtée avec `change` faux alors que le test sur $q$
aurait réussi). Donc $M = F^{\prime}$. $\square$

Complexité. $O(k)$ tours de boucle `while`, chacun coûtant $O(k)$ appels à `delta` et le parcours des
listes renvoyées, soit $O(k^{2})$ par tour dans le pire cas : au total $O\left(k^{3}\right)$. Un parcours en profondeur sur
le graphe inverse des transitions nulles (construit une fois en $O k^{2}$ ) ramènerait le coût à $O(k^{2})$; la
version par saturation a le mérite de tenir en dix lignes sans structure auxiliaire.

$0 0 0$
$q_{3} q_{2} q_{1} q_{0}$

$a /= 0$
**marqué au marqué au marqué au final :**
$3^{e}$ **tour** $2^{e}$ **tour** $1^{er}$ **tour marqué d'emblée**

**Figure 11** – Saturation opérée par `sans_zero` : le marquage se propage à rebours le long des seules
transitions étiquetées par la lettre nulle $0$. La transition étiquetée $a /= 0$ ne propage rien.

**Commentaire du correcteur.** Trois points de vigilance. (i) La suite de transitions peut être
vide : les états finaux d'origine restent finaux. Initialiser `f` à `false` partout est une erreur silencieuse
qui casse toute la partie 5. (ii) Il faut itérer jusqu'au point fixe : un seul balayage des états ne suffit
pas, car l'ordre des indices n'a aucune raison de suivre l'ordre des transitions (dans la figure ci-dessus,
un balayage de $q_{0}$ à $q_{3}$ marquerait tout d'un coup, mais l'ordre inverse ne marquerait qu'un état).
(iii) La fonction doit renvoyer une copie : `Array.copy` est indispensable, sinon on modifie l'automate
reçu en argument, ce qui se paie très cher à la question 26 où le même automate peut être réutilisé.
Enfin, la terminaison mérite une ligne : c'est une boucle `while`, la seule du sujet.

**Question 24**

**Stratégie.** Application directe de la définition : on garde les lignes $1$ et $3$ de chaque mot de $L$
et on laisse la ligne $2$ libre, à longueur constante. Il suffit donc de compter : un mot de longueur $\ell$
engendre $2^{\ell}$ mots.

$\Bigl(0_{1}\Bigr) \Bigl(0_{0}\Bigr)\Bigl(1_{1}\Bigr)$
**Rédaction.** $L$ contient trois mots : $\epsilon$ (longueur $0$), $1$ (longueur $1$) et $0 1$ (longueur $2$).
En faisant varier librement la ligne $2$ :

$\left\{ \left(0\right) \left(0\right) \left( 0 \right)\left( 1 \right) \right\}$
$L^{\exists2} = \epsilon, \left(0\right), \left(1\right), \left(b_{0}\right)\left(b_{1}\right)$ pour $(b_{0},b_{1}) \in \{0,1\}^{2}$
$\left\{ 1 1 0 1 \right\}$

soit $1 + 2 + 4 = 7$ mots au total. $\square$

**Commentaire du correcteur.** Question de vérification de la compréhension, à ne pas manquer.
Pièges : oublier $\epsilon$ (qui donne $\epsilon$ et lui seul); oublier que la longueur est conservée, et écrire des mots
de longueur variable; ne donner qu'un représentant par mot de $L$ au lieu des $2^{\ell}$ variantes. Point
de vigilance de lecture : la condition « $\forall k /= i, \pi_{k}(m) = \pi_{k}(w)$ » impose implicitement $\vert m\vert = \vert w\vert$,
puisque deux mots dont une projection coïncide ont même longueur (dès que $n \geq 2$).

**Question 25**

**Stratégie.** Passer de $L$ à $L^{\exists i}$, c'est « oublier » la ligne $i$ : une transition doit devenir franchissable
dès qu'une valeur du bit $i$ la rendait franchissable. On garde donc les mêmes états, les mêmes états
finaux, et l'on remplace $\delta(q,a)$ par $\delta(q,a[i \leftarrow 0]) \cup \delta(q,a[i \leftarrow 1])$. C'est typiquement une opération
qui crée du non-déterminisme.

**Rédaction.** Rappelons la convention : la ligne $i \in \left[1,n\right]$ correspond à l'indice $i - 1$ du tableau
représentant une lettre.

`let automate_existe a i =`
`let delta q lettre =`
```
let l0 = Array.copy lettre and l1 = Array.copy lettre in
l0.(i - 1) <- 0;
l1.(i - 1) <- 1;
List.sort_uniq compare (a.delta q l0 @ a.delta q l1)
in
{ a with delta = delta }
```
Correction. Notons $\mathcal{A}^{\prime}$ l'automate renvoyé et, pour une lettre $a$ et $b \in \{0,1\}$, $a[i \leftarrow b]$ la lettre
obtenue en forçant la ligne $i$ à $b$. Par construction, $\delta^{\prime}(q,a) = \delta(q,a[i\leftarrow0]) \cup \delta(q,a[i\leftarrow1])$. Montrons
par récurrence sur $\ell = \vert m\vert$ que, pour tout $q$,

$\widehat{\delta}^{\prime}(q,m) = \bigcup_{w}\widehat{\delta}(q,w),$

l'union portant sur les mots $w$ de longueur $\ell$ tels que $\pi_{k}(w) = \pi_{k}(m)$ pour tout $k /= i$. C'est clair pour
$\ell = 0$ (les deux membres valent $\{q\}$). Hérédité : si $m^{\prime} = ma$, tout mot $w^{\prime}$ admissible pour $m^{\prime}$ s'écrit
de façon unique $w^{\prime} = wb$ avec $w$ admissible pour $m$ et $b \in \{a[i\leftarrow0],a[i\leftarrow1]\}$, et réciproquement;
en distribuant l'union, on obtient $\widehat{\delta}^{\prime}(q,ma) = \bigcup_{w,b} \widehat{\delta}(q,wb)$, ce qui est le résultat voulu. Comme les
états finaux sont inchangés,

$m \in \mathcal{L}(\mathcal{A}^{\prime}) \Leftarrow\Rightarrow \exists w, \vert w\vert = \vert m\vert, \forall k /= i, \pi_{k}(w) = \pi_{k}(m), w \in \mathcal{L}(\mathcal{A}) \Leftarrow\Rightarrow m \in \mathcal{L}(\mathcal{A})^{\exists i}. \square$

**Commentaire du correcteur.** L'erreur d'indice — écrire `l0.(i)` au lieu de `l0.(i-1)` — est ici
la plus probable, et elle est invisible à la relecture si l'on n'a pas pris soin d'énoncer la convention.
Deuxième piège, plus grave : modifier directement le tableau `lettre` reçu, alors qu'il appartient
à l'appelant; d'où les deux `Array.copy`. Troisième point : la fonction `delta` construite est une
fermeture qui capture `a`; c'est exactement ce qu'on veut, mais cela signifie que le coût de chaque
appel double à chaque emboîtement de quantificateurs (question 26). Le `List.sort_uniq` n'est
pas indispensable — une liste avec doublons décrit le même ensemble d'états — mais il évite une
explosion de la taille des listes lors des compositions.

**Question 26**

**Stratégie.** La forme simple a été conçue pour cela : ses quatre constructeurs correspondent exactement aux quatre opérations dont on dispose sur les automates. On décrit donc un algorithme
récursif suivant la structure de la formule. Le seul point qui ne va pas de soi est le quantificateur
existentiel : la projection ne suffit pas, parce que le témoin peut avoir besoin de plus de bits que le
mot lu; d'où le rattrapage par `sans_zero`.

**Rédaction.** L'algorithme procède par induction structurelle sur la formule $\varphi$ sous forme simple,
l'entier $n$ (indice de la plus grande variable) étant fixé une fois pour toutes; tous les automates
construits sont sur l'alphabet $\Sigma_{n}$, la ligne $j$ du mot portant l'écriture binaire de la valeur de la
variable $x_{j}$.

**(a) Égalité entre deux variables** ( $\varphi$ est $x_{i} = x_{j}$) : on renvoie directement l'automate
`automate_egalite n i j`, qui reconnaît les mots dont les lignes $i$ et $j$ ont même valeur.
**(b) Égalité avec une somme** ( $\varphi$ est $x_{i} = x_{j} + x_{k}$) : on renvoie `automate_somme n j k i` —
attention à l'ordre : la fonction fournie reconnaît « ligne du $1^{er}$ argument $+$ ligne du $2^{e} =$ ligne
du $3^{e}$ », et c'est ici $x_{i}$ qui joue le rôle de la somme.
**(c) Négation** ( $\varphi = \neg\psi$) : on construit récursivement l'automate de $\psi$, puis on prend son complémentaire (question 13, qui déterminise d'abord). En effet, une assignation rend $\neg\psi$ vraie
exactement quand elle ne rend pas $\psi$ vraie : $L_{\neg\psi} = \Sigma_{n}^{\ast} \backslash L_{\psi}$.
**(d) Conjonction** ( $\varphi = \psi_{1}\wedge\psi_{2}$) : on construit récursivement les deux automates et on renvoie leur
`intersection` (question 14), car $L_{\psi1\wedge\psi2} = L_{\psi1} \cap L_{\psi2}$ : les deux sous-formules lisent les valeurs
des variables sur les mêmes lignes du même mot.
**(e) Quantification existentielle** ( $\varphi = \exists x_{i}.\psi$) : on construit récursivement l'automate de $\psi$,
on lui applique `automate_existe` (qui laisse la ligne $i$ libre, question 25), puis `sans_zero`
(question 23).

Pourquoi **sans\_zero** ? `automate_existe` n'autorise le témoin qu'à s'écrire sur autant de bits que
le mot lu. Or un mot $m$ peut satisfaire $\exists x_{i}.\psi$ avec un témoin très grand : par exemple, pour $\psi$ disant
« $x_{2} < x_{1}$ », le mot $m$ de longueur $1$ portant $x_{2} = 1$ n'admet aucun témoin $x_{1}$ sur un seul bit
( $x_{1} \in \{0,1\}$), alors que $x_{1} = 2$ convient. La solution tient à ce que l'ajout de zéros à droite d'un mot
ne change aucune des valeurs $v_{j}$ : $v_{j}(m0^{p}) = v_{j}(m)$. On accepte donc $m$ dès qu'un prolongement
$m0^{p}$ est accepté — ce que réalise exactement `sans_zero`, qui rend final tout état d'où l'on atteint
un état final en ne lisant que des lettres nulles.

$\exists x_{1}. \bigl(\neg(x_{2} = x_{1} + x_{1}) \wedge x_{3} = x_{1}\bigr)$

`sans_zero` $\circ$ `automate_existe` $i = 1$

$\neg(x_{2} = x_{1} + x_{1}) \wedge x_{3} = x_{1}$

**tion inter**
**ersec sect**
**int ion**
$\neg(x_{2} = x_{1} + x_{1}) x3 = x1$

`complementaire` $a^{utomate_egalite}$ **n 3 1**

$x_{2} = x_{1} + x_{1}$

**automate\_somme n 1 1 2**

**Figure 12** – L'algorithme parcourt l'arbre syntaxique de la formule des feuilles vers la racine; à chaque nœud correspond une opération sur les automates. Les feuilles sont fournies par
`automate_egalite` et `automate_somme`.

**Commentaire du correcteur.** La question est notée sur l'explication, pas sur le code : il faut
donc être explicite sur les cinq cas et sur la raison du `sans_zero`, qui est le seul point non évident.
Ce que je considère comme la faute majeure ici : oublier ce rattrapage et prétendre que la projection
suffit — l'algorithme obtenu est faux (il rejette des mots satisfaisant la formule), et la question 27
le révélerait. Deux autres pièges : intervertir les arguments de `automate_somme` (relire la définition
de $L_{i,j,k}$ !), et croire que le complémentaire peut se prendre « en échangeant les états finaux », alors
que les automates issus de `automate_existe` sont non déterministes. Point de vigilance conceptuel :
la contrainte syntaxique de l'énoncé (« une variable ne peut pas être quantifiée deux fois ») est ce
qui autorise à attribuer une ligne fixe à chaque variable; sans elle, tout l'édifice s'effondrerait.

**Question 27**

**Stratégie.** On déroule l'algorithme sur $\varphi(x_{2}) := \neg\exists x_{1}.\neg(x_{1} = x_{2})$, avec $n = 2$. Il faut fixer un
automate concret pour la feuille $x_{1} = x_{2}$ ; on prend le plus naturel (déterministe complet à deux
états), en précisant que tout autre choix donnerait le même langage. On applique ensuite, dans
l'ordre : complémentaire, projection sur la ligne 1, `sans_zero`, complémentaire. On vérifie enfin le
résultat sémantiquement.

**Rédaction.** Ici $n = 2$ : les mots sont sur $\Sigma_{2}$, la ligne 1 porte $x_{1}$ et la ligne 2 porte $x_{2}$.

**Étape 0 : la feuille** $x_{1} = x_{2}$**.** On prend pour `automate_egalite 2 1 2` l'automate déterministe
complet $\mathcal{E}$ à deux états, $0$ (initial et final) et $1$ (puits non final) :

$\delta_{\mathcal{E}}\bigl(0,\bigl(_{b}^{a}\bigr)\bigr) = \{0\}$ si $a = b, \{1\}$ sinon$; \delta_{\mathcal{E}}\bigl(1,\cdot\bigr) = \{1\}.$

Il reconnaît $\{m : \pi_{1}(m) = \pi_{2}(m)\} = \{m : v_{1}(m) = v_{2}(m)\}$.

**Étape 1 :** $\neg(x_{1} = x_{2})$**, soit** `complementaire` $\mathcal{E}$**.** On déterminise d'abord $\mathcal{E}$ : les états sont les
parties de $\{0,1\}$, numérotées selon la convention de la question 12 ( $0 \mapsto \{0\}$, $1 \mapsto \emptyset$, $2 \mapsto \{1\}$,
$3 \mapsto \{0,1\}$). Comme $\mathcal{E}$ est déjà déterministe complet, la déterminisation ne fait que recopier sa
structure sur les singletons :

$a=b a/=b$ tout
$\{0\} ---\rightarrow \{0\}, \{0\} ---\rightarrow \{1\}, \{1\} ----\rightarrow \{1\},$
tout $a=b a/=b$
$\emptyset ----\rightarrow \emptyset, \{0,1\} ---\rightarrow \{0,1\}, \{0,1\} ---\rightarrow \{1\}.$

Les états finaux du déterminisé sont les parties rencontrant $\{0\}$, soit $\{0\}$ et $\left\{0,1\}$ (états $0$ et $3$).
Après échange des états finaux, l'automate $\mathcal{B}$ obtenu a pour états finaux $\emptyset$ et $1\}$ (états $1$ et $2$). Il
reconnaît bien $\{m : v_{1}(m) /= v_{2}(m)\}$ : par exemple $\epsilon$ est rejeté (l'état initial $\{0\}$ n'est pas final) et
$\bigl(_{1}^{0}\bigr)$ est accepté (on arrive en $\{1\}$).

**Étape 2 :** `automate_existe` $\mathcal{B} 1$**.** On oublie la ligne 1 : pour chaque état $q$ et chaque lettre $\bigl(_{b}^{a}\bigr)$,
$\delta_{\mathcal{C}}(q,\bigl(_{b}^{a}\bigr)) = \delta_{\mathcal{B}}(q,\bigl(_{b}^{0}\bigr)) \cup \delta_{\mathcal{B}}(q,\bigl(_{b}^{1}\bigr))$. On obtient, quelle que soit la valeur de $b$ :

état de $\mathcal{C}$ successeurs (pour toute lettre) final?

$0 = \{0\} \{0\} \cup \{1\}$, soit les états $0$ et $2$ non
$1 = \emptyset$ état $1$ oui
$2 = \left\{1\}$ état $2$ oui
$3 = 0,1\}$ états $2$ et $3$ non

$\mathcal{C}$ est non déterministe (deux successeurs depuis l'état $0$). Il reconnaît $\Sigma_{2}^{\ast} \backslash \{\epsilon\}$ : dès qu'une lettre
est lue, on peut choisir la ligne 1 de sorte que les deux lignes diffèrent.

**Étape 3 :** `sans_zero` $\mathcal{C}$**.** La lettre nulle est $\bigl(_{0}^{0}\bigr)$. L'état $0$ mène par $\bigl(_{0}^{0}\bigr)$ à l'état $2$, qui est final : il
devient donc final. L'état $3$ mène à l'état $2$ : il devient final. Les états $1$ et $2$ l'étaient déjà. **Tous** les
états de l'automate $\mathcal{D}$ obtenu sont finaux, donc $\mathcal{L}(\mathcal{D}) = \Sigma_{2}^{\ast}$. C'est bien le langage de $\exists x_{1}.\neg(x_{1} = x_{2})$ :
quelle que soit la valeur de $x_{2}$, il existe un entier $x_{1}$ qui en diffère — et le mot vide est désormais
accepté, ce qu'il ne pouvait pas être à l'étape 2 faute de bits pour écrire le témoin.

**Étape 4 :** $\neg\exists x_{1}.\neg(x_{1} = x_{2})$**, soit** `complementaire` $\mathcal{D}$**.** On déterminise $\mathcal{D}$ : ses états sont les
parties de $\left\{0,1,2,3\}$, numérotées $0 \mapsto \{0\}$ (l'état initial), $1 \mapsto \emptyset$, et $x \mapsto$ la partie de code $x$ sinon.
Partant de $0\}$, toute lettre mène à $\{0,2\}$ (code $2^{0}+2^{2} = 5$), puis $\{0,2\}$ mène à $\{0,2\}\cup\{2\} = \{0,2\}$ :
seuls deux états sont accessibles, $\{0\}$ et $\{0,2\}$. Tous deux rencontrent l'ensemble des états finaux de
$\mathcal{D}$ (qui est $\{0,1,2,3\}$ tout entier), donc tous deux sont finaux dans le déterminisé, donc **aucun** ne
l'est après échange. L'automate final reconnaît

$\mathcal{L} = \emptyset$

**Vérification sémantique.** $\varphi(x_{2}) = \neg\exists x_{1}.\neg(x_{1} = x_{2})$ signifie « tout entier est égal à $x_{2}$ », ce qui
est faux pour toute valeur de $x_{2}$ puisque $\mathbb{N}$ a au moins deux éléments. On a donc bien $L_{\varphi} = \emptyset$. $\square$

$a = b$ tout $a = b$ tout

$a /= b a /= b$
$0 1 0 2$

$\mathcal{E}$ : $x1 = x2 \mathcal{B}$ : $x_{1} /= x_{2}$

tout tout tout tout

tout tout
$0 2 0 2$

$\mathcal{C}$ : projection $\mathcal{D}$ : après **sans\_zero**
(non déterministe) (tout est final)

**Figure 13** – Les quatre automates intermédiaires du déroulé (partie accessible seulement; les états
$1 = \emptyset$ et $3 = \{0,1\}$, inaccessibles, sont omis). Le complémentaire final de $\mathcal{D}$, dont tous les états
accessibles sont finaux, reconnaît le langage vide.

**Commentaire du correcteur.** C'est une question longue mais entièrement mécanique : elle récompense la méthode et la patience. Points de vigilance. (i) Il faut vraiment détailler les automates
intermédiaires, y compris les états inaccessibles créés par la déterminisation — on peut les mentionner puis les écarter, mais il faut dire qu'on les écarte. (ii) L'étape 3 est celle où le mot vide
entre dans le langage : c'est le symptôme visible du rôle de `sans_zero`, et c'est ce qui rend l'étape 4
non triviale. (iii) La vérification sémantique finale ne coûte qu'une ligne et sécurise tout le déroulé :
si l'on trouvait autre chose que $\emptyset$, c'est qu'une étape serait fausse. Erreur probable : oublier que
`complementaire` commence par déterminiser, et échanger directement les états finaux de $\mathcal{D}$ — on
obtiendrait alors l'automate sans état final, donc $\emptyset$ aussi, mais par un raisonnement faux (et sur un
autre exemple, le résultat serait erroné).

**Question 28**

**Stratégie.** Transcription directe de la question 26 : un filtrage sur le constructeur de la formule,
un appel récursif par sous-formule. On traite explicitement le cas d'une formule qui ne serait pas
sous forme simple, par un `failwith`.

**Rédaction.**
```
let rec automate_formule phi n =
match phi with
| Egale (V i, V j) -> automate_egalite n i j
| Egale (V i, Plus (j, k)) -> automate_somme n j k i (* x_j + x_k = x_i *)
| Egale (Plus (j, k), V i) -> automate_somme n j k i (* egalite symetrique *)
| Egale (Plus _, Plus _) -> failwith "formule non sous forme simple"
| Non psi -> complementaire (automate_formule psi n)
| Et (psi1, psi2) -> intersection (automate_formule psi1 n)
(automate_formule psi2 n)
| Existe (i, psi) ->
sans_zero (automate_existe (automate_formule psi n) i)
```
Terminaison. Chaque appel récursif porte sur une sous-formule stricte de $\varphi$ : la récursion suit
l'arbre syntaxique, qui est fini. $\square$

**Commentaire du correcteur.** Le filtrage doit être exhaustif : OCaml signale sinon un
avertissement de non-exhaustivité, ce qui, sur une copie, se voit. Deux pièges concrets :
l'ordre des arguments de `automate_somme` (déjà signalé), et l'oubli de `sans_zero` dans le cas
`Existe` — la fonction compile parfaitement et reste fausse. Point de vigilance : la composition
`sans_zero (automate_existe ...)` et non l'inverse. Appliquer `sans_zero` avant la projection donnerait $\{m : \exists w, w$ égal à $m$ hors ligne $i, \exists p, w0^{p} \in L_{\psi}\}$ : le prolongement par des zéros porterait
alors sur toutes les lignes, ligne $i$ comprise, si bien que le témoin resterait cantonné aux $\vert m\vert$ premiers
bits — c'est-à-dire exactement le défaut que `sans_zero` était censé corriger. Dans le bon ordre, les
$p$ positions supplémentaires sont libres sur la ligne $i$ et peuvent accueillir un témoin arbitrairement
grand.

**Question 29**

**Stratégie.** Induction structurelle sur $\varphi$, dont l'énoncé de l'hypothèse doit être soigné : ce n'est
pas seulement « l'automate reconnaît $L_{\varphi}$ », c'est aussi le lemme de stabilité par ajout de zéros, sans
lequel le cas $\exists$ ne passe pas.

**Rédaction.** Rappelons la définition : pour une formule $\varphi$ sous forme simple dont toutes les variables ont un indice $\leq n$, $L_{\varphi} = \{m \in \Sigma_{n}^{\ast} : \left[\varphi\right]_{am}$ est vrai $\}$, où $a_{m}$ affecte à chaque variable libre $x_{j}$
la valeur $v_{j}(m)$.
Lemme 1 (stabilité par zéros). Pour tout mot $m$, tout $p \geq 0$ et tout $j$, on a $v_{j}(m0^{p}) = v_{j}(m)$,
car les bits ajoutés sont nuls. Donc $a_{m0}p = a_{m}$ et, pour toute formule $\varphi$ : $m \in L_{\varphi} \Leftarrow\Rightarrow m0^{p} \in L_{\varphi}$.

Lemme 2 (sémantique du quantificateur). Pour $\varphi = \exists x_{i}.\psi$ :

$L_{\varphi} = \bigl\{m \in \Sigma_{n}^{\ast} : \exists p \geq 0, m0^{p} \in (L_{\psi})^{\exists i}\bigr\}.$

Preuve. ( $\subseteq$) Soit $m \in L_{\varphi}$ : il existe $N \in \mathbb{N}$ tel que $\psi$ soit vraie sous $a_{m}[x_{i} \mapsto N]$. Choisissons $p$ tel
que $N < 2^{\vert m\vert+p}$ et notons $w$ le mot de longueur $\vert m\vert + p$ dont la ligne $i$ est l'écriture binaire de $N$
et dont les autres lignes sont celles de $m0^{p}$. Alors $v_{i}(w) = N$ et $v_{j}(w) = v_{j}(m0^{p}) = v_{j}(m)$ pour
$j /= i$ (lemme 1), donc $a_{w} = a_{m}[x_{i} \mapsto N]$ sur les variables libres de $\psi$ et $w \in L_{\psi}$ ; comme $w$ et $m0^{p}$
ont même longueur et coïncident hors de la ligne $i$, on a $m0^{p} \in (L_{\psi})^{\exists i}$. ( $\supseteq$) Réciproquement, si
$m0^{p} \in (L_{\psi})^{\exists i}$, il existe $w \in L_{\psi}$ de même longueur coïncidant hors ligne $i$; en posant $N = v_{i}(w)$, on
a $a_{w} = a_{m}[x_{i} \mapsto N]$, donc $\psi$ est vraie sous cette assignation et $m \in L_{\varphi}$. $\square$

Lemme 3 ( **sans\_zero**). Pour tout automate $\mathcal{A}$ sur $\Sigma_{n}$, $\mathcal{L}($ `sans_zero` $\mathcal{A}) = \{m : \exists p \geq 0, m0^{p} \in$
$\mathcal{L}(\mathcal{A})\}$. Preuve. Par la question 23, les états finaux de `sans_zero` $\mathcal{A}$ sont exactement les états $q$ tels
que $\widehat{\delta}(q,0^{p})$ rencontre $F$ pour un certain $p$. Or $m$ est accepté par `sans_zero` $\mathcal{A}$ si et seulement s'il
existe $q \in \widehat{\delta}(q_{0},m)$ de ce type, c'est-à-dire si et seulement s'il existe $p$ tel que $\widehat{\delta}(q_{0},m0^{p})$ rencontre
$F$ (car $\widehat{\delta}(q_{0},m0^{p}) = \widehat{\bigcup_{q\in\delta(q0,m)}} \widehat{\delta}(q,0^{p})$), soit $m0^{p} \in \mathcal{L}(\mathcal{A})$. $\square$

Théorème. Pour toute formule $\varphi$ sous forme simple dont les variables ont un indice $\leq n$,
`automate_formule phi n` termine et renvoie un automate reconnaissant $L_{\varphi}$.
Preuve par induction structurelle sur $\varphi$.
— $\varphi$ est $x_{i} = x_{j}$ : par hypothèse sur `automate_egalite`, l'automate renvoyé reconnaît $L_{=i,j} =$
$\{m : v_{i}(m) = v_{j}(m)\}$, et $\left[\varphi\right]_{am}$ est vrai si et seulement si $a_{m}(x_{i}) = a_{m}(x_{j})$, c'est-à-dire $v_{i}(m) =$
$v_{j}(m)$. Donc $\mathcal{L} = L_{\varphi}$. Même argument pour $x_{i} = x_{j} + x_{k}$ avec `automate_somme n j k i` et
$L_{j,k,i} = \{m : v_{j}(m) + v_{k}(m) = v_{i}(m)\}$.
— $\varphi = \neg\psi$ : par hypothèse d'induction, l'automate de $\psi$ reconnaît $L_{\psi}$ ; la question 13 donne alors
un automate reconnaissant $\Sigma_{n}^{\ast} \backslash L_{\psi}$. Or $\varphi$ et $\psi$ ont les mêmes variables libres, donc la même
assignation $a_{m}$, et $\left[\neg\psi\right]_{am}$ est vrai si et seulement si $\left[\psi\right]_{am}$ est faux : $L_{\neg\psi} = \Sigma_{n}^{\ast} \backslash L_{\psi}$.
— $\varphi = \psi_{1} \wedge \psi_{2}$ : la valeur de vérité d'une formule ne dépend que des valeurs affectées à ses
variables libres, et $a_{m}$ affecte à $x_{j}$ la valeur $v_{j}(m)$ quelle que soit la formule considérée; donc
$\left[\psi_{1} \wedge \psi_{2}\right]_{am}$ est vrai si et seulement si les deux le sont, soit $L_{\varphi} = L_{\psi1} \cap L_{\psi2}$. La question 14
conclut.
— $\varphi = \exists x_{i}.\psi$ : par hypothèse d'induction et par la question 25, `automate_existe` appliqué à
l'automate de $\psi$ reconnaît $(L_{\psi})^{\exists i}$. Le lemme 3 montre alors que `sans_zero` de cet automate
reconnaît $\{m : \exists p, m0^{p} \in (L_{\psi})^{\exists i}\}$, qui vaut $L_{\varphi}$ par le lemme 2.
La terminaison a été établie à la question 28 (récursion sur des sous-formules strictes). $\square$

**Commentaire du correcteur.** La question demande « la correction de votre algorithme » :
une induction structurelle est donc attendue, avec un cas par constructeur. Ce qui distingue une
bonne copie, à mon sens : (i) avoir isolé le lemme 1 (stabilité par ajout de zéros), qui est la clé
de tout; (ii) avoir remarqué, dans le cas $\wedge$, que les deux sous-formules n'ont pas nécessairement
les mêmes variables libres — ce qui n'est pas un problème parce que $a_{m}$ est définie uniformément
par $x_{j} \mapsto v_{j}(m)$; c'est un point que beaucoup passeront sous silence sans le voir; (iii) avoir traité
le quantificateur par une double inclusion explicite (lemme 2), avec le choix de $p$ assez grand pour
écrire le témoin. Erreur probable : écrire « par induction, c'est immédiat » et ne traiter que le cas
de la négation.

**Question 30**

**Stratégie.** Une formule close n'a pas de variable libre : son langage $L_{\varphi}$ ne dépend d'aucune donnée
du mot, donc vaut $\Sigma_{n}^{\ast}$ (si $\varphi$ est vraie) ou $\emptyset$ (si elle est fausse). Il suffit donc de tester l'appartenance
d'un seul mot — autant prendre $\epsilon$, dont l'acceptation se lit sur un unique bit : l'état initial, c'est-àdire l'état $0$, est-il final?

**Rédaction.** Soit $\varphi$ close sous forme simple, $n$ le plus grand indice de ses variables. L'assignation
$a_{m}$ étant la fonction vide pour toute $m$, la valeur de vérité $\left[\varphi\right]_{am}$ ne dépend pas de $m$; donc

$\Bigl\{ \ast$
$\Sigma_{n}$ si $\varphi$ est vraie$,$
$L_{\varphi} =$
$\emptyset$ sinon.

Dans le premier cas $\epsilon \in L_{\varphi}$, dans le second non : $\varphi$ est vraie si et seulement si l'automate construit
à la question 28 accepte $\epsilon$, c'est-à-dire si et seulement si son état initial — l'état $0$, par la convention
du type `automate` — est final.

`let est_vraie phi n =`
```
let a = automate_formule phi n in
a.finaux.(0)
```
Correction. L'automate `a` reconnaît $L_{\varphi}$ (question 29). On a $\epsilon \in \mathcal{L}($ `a`$)$ si et seulement si l'état
initial est final, puisque $\widehat{\delta}(0,\epsilon) = \{0\}$. Par ce qui précède, cela équivaut à la vérité de $\varphi$. $\square$

**Remarque.** On vient de démontrer, en trente questions, que **l'arithmétique de Presburger est**
**décidable** : toute formule close se ramène (question 20) à une formule sous forme simple, à laquelle
on associe un automate (questions 26 à 29), dont on lit la valeur de vérité en temps constant. C'est le
théorème de Presburger (1929), obtenu ici par la méthode automatique de Büchi. Le contraste avec la
question 17 est frappant : ajouter la multiplication au langage rendrait déjà $L_{\times}$ non reconnaissable,
et la théorie complète de $(\mathbb{N},+,\times)$ est indécidable.

**Commentaire du correcteur.** La réponse tient en une ligne de code, à condition d'avoir vu que
le langage est $\Sigma_{n}^{\ast}$ ou $\emptyset$ : c'est le raisonnement, et non le code, qui est demandé. Deux pièges. (i)
Tester la non-vacuité du langage par un parcours d'accessibilité (chercher un état final accessible)
est correct mais bien plus long, et suppose de programmer un parcours de graphe sur un automate
dont le nombre d'états est astronomique. (ii) Tester l'acceptation d'un mot particulier non vide
fonctionnerait aussi, mais il faudrait le fabriquer; $\epsilon$ évite tout calcul. Point de vigilance : la lecture
`a.finaux.(0)` n'est légitime que grâce à la convention « l'état initial est toujours l'état 0 » — la
même convention qui rendait la question 12 piégeuse. Une copie qui a bâclé la question 12 obtient
ici, silencieusement, la mauvaise réponse.
## Conclusion — ce que le problème aura construit

En trente questions, le sujet aura mené du codage binaire d'un entier à un algorithme complet
de décision. On peut résumer la correspondance qu'il installe :

Logique (arithmétique de Presburger) Automates sur $\Sigma_{n}$
$n$-uplet d'entiers mot, une ligne par variable, poids faible en tête (Q3, Q4)
atome $x_{i} = x_{j}$, $x_{i} = x_{j} + x_{k}$ `automate_egalite`, `automate_somme` (Q15, Q16)
$\neg$ complémentaire, donc déterminisation (Q10, Q12, Q13)
$\wedge$ intersection, automate produit (Q14)
$\exists x_{i}$ projection sur la ligne $i$, puis zéros non significatifs (Q23, Q25)
$\vee$, $\rightarrow$, $\forall$ éliminés au préalable (Q20)
vérité d'une formule close « l'état initial est-il final? » (Q30)

La question 17 marque la frontière : la multiplication n'entre pas dans ce dictionnaire, et c'est pour
cela que l'arithmétique de Presburger s'arrête à l'addition.
