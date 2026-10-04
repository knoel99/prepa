# Concours Centrale-Supélec 2026 — Informatique — Filière MPI

Logique déontique : SQL, analyse lexicale et syntaxique, univers de Kripke, déduction
naturelle

Copie rédigée intégralement
## Présentation du sujet et fil directeur

Le sujet construit, en quatre parties largement indépendantes, une chaîne complète de traitement
de la logique déontique — la logique du « devoir être ». Le monde réel y coexiste avec des mondes
idéaux : une propriété est obligatoire lorsqu'elle est vraie dans tous les mondes idéaux, autorisée
lorsqu'elle est vraie dans au moins l'un d'eux. Ces deux quantificateurs, $\forall$ et $\exists$ sur les mondes, sont
le fil rouge du sujet : ils apparaissent successivement comme un GROUP BY ... HAVING en SQL
(partie A), comme les opérateurs $\square$ et $\diamond$ d'un langage formel (parties B et C), puis comme les règles
d'inférence D1, D2, D3 d'un système de déduction (partie D).
La partie A interroge une base de données à 21 mondes. La partie B construit, en OCaml,
un analyseur lexical puis un analyseur syntaxique par descente récursive, en passant par l'étude de
deux grammaires non contextuelles. La partie C, la plus longue, donne aux formules une sémantique
de Kripke, la programme en C, puis démontre successivement la décidabilité de **DSat** et la NPcomplétude de Total-DSat. La partie D revient à la syntaxe pure : on prouve dans un système
de déduction naturelle étendu que les obligations ne peuvent pas se contredire et que $\square$ commute
avec la conjonction.

**Avertissement.** Le rapport du jury de cette épreuve n'est pas publié au moment où cette copie
est rédigée. Aucune statistique, aucune citation, aucun barème chiffré ne peut donc être invoqué :
les blocs « Commentaire du correcteur » ne s'appuient que sur le programme officiel de la filière
MPI et sur les pièges intrinsèques de chaque question.
## Carte stratégique

Partie Contenu Questions Caractère
A Base de données (SQL) Q1–Q5 5 questions courtes, à faire d'abord
B Analyse lexicale et syntaxique (OCaml) Q6–Q15 10 questions, progression douce
C Univers de Kripke (C + théorie) Q16–Q39 24 questions, le cœur de l'épreuve
D Déduction naturelle Q40–Q42 3 questions courtes, indépendantes

**Ordre de traitement conseillé.** Les quatre parties sont indépendantes ; à l'intérieur de la partie
C, les sections I (Q16–Q19, programmation C élémentaire) et II (Q20–Q25, sémantique) le sont
largement aussi. Un ordre efficace est : A, puis D (trois questions rapides que l'on oublie souvent
faute de temps, alors qu'elles ne demandent que les règles de la figure 1), puis B, puis C dans l'ordre.

**Questions à points rapides.** Q1–Q4, Q6, Q7, Q13, Q14, Q15, Q16, Q17, Q18, Q21, Q22, Q26,
Q28, Q30, Q40.

**Questions discriminantes.** Q5 (quantification universelle en SQL), Q8–Q9 (l'automate se traduit
en code, indices compris), Q11–Q12 (une inclusion de langages et une ambiguïté se démontrent),
Q19 et Q31 (allocation et copie profonde en C, sans partage de mémoire), Q25, Q32, Q33, Q34 (la
chaîne qui mène à la décidabilité), Q38–Q39 (le certificat polynomial). C'est sur ce dernier bloc que
se joue le haut du classement : Q32 et Q38 sont deux raisonnements par induction structurelle dont
la rédaction complète demande de la place.

sm **C** a **o** otid **n** saf **v** au **e** cx **n** ti **t** iom **i** n **o** b **n** aruiq **d** um **e** éos **r** n **é** (dl **d** ae **a** p $i$ **c**,r **t** o $\vert$ **i** $\varphi$ **o** fo $\vert$ **n** nl**.** daetuDarialmlnesoddteaolu $\varphi$ et)ec;olaomnmcoaeptiaoer,ubj $\mathbb{U}$ roeu, $=$ rest $m(mSd^{\mathbb{U}}d(,(\varphi R\varphi)^{\mathbb{U}})\leq)$ led $N$ nésooimgùnb $N$ ereuemnstauxlneimivneaorlmsd,b' $\mathbb{U}$ orepé $\vert$ t $=$ ro $a^{i}$ tta $\varphi$ eludrlaes

symboles $\square$ et $\diamond$ de $\varphi$.
## Partie A — Base de données (SQL)

Les deux tables sont `commune(Nom, INSEE)`, de clef primaire `INSEE`, et `conseiller(INSEE,`
`Département, Monde)`, où `Monde` vaut $0$ pour le monde réel et $i \in \{1,...,20\}$ pour le monde idéal
du $i$-ième conseiller. Le vocabulaire déontique se traduit alors directement :
• une proposition est possible (autorisée) si elle est vraie pour au moins un `Monde` $\in \{1,...,20\}$ ;
• elle est obligatoire si elle est vraie pour les vingt mondes idéaux.

obligatoire $=$ **vrai pour les 20** possible $=$ **vrai pour au moins 1**
$\{\}\{\}$

**Monde 0 1 2 3** $\cdot\cdot\cdot$ **20**

monde réel mondes idéaux des 20 conseillers

Figure 1: Les 21 mondes de la base. Les quantificateurs déontiques portent sur les mondes $1$ à $20$
seulement ; le monde $0$ n'intervient que dans les questions qui opposent explicitement le devoir-être
à l'être.

**Question 1**

**Stratégie.** « Proposer de créer le département du Gévaudan » signifie : dans le monde idéal
de ce conseiller, au moins une commune est rattachée au Gévaudan. L'énoncé précise que ce
département n'existe pas dans le monde réel ; il suffit donc de projeter la colonne `Monde` sur les
lignes de département `'Gévaudan'`, en écartant le monde $0$ et en supprimant les doublons comme
demandé.

**Rédaction.**

`SELECT DISTINCT Monde`
`FROM conseiller`
```
WHERE Département = 'Gévaudan' AND Monde <> 0;
```
Le `DISTINCT` est indispensable : un conseiller qui rattache trois communes au Gévaudan produit
trois lignes. La condition `Monde <> 0` garantit que le résultat ne contient que des numéros de
conseillers, c'est-à-dire des entiers de $1$ à $20$. $\square$

**Commentaire du correcteur.** Deux omissions coûtent des points ici : le `DISTINCT`, explicitement
réclamé par l'énoncé (« sans doublon »), et l'exclusion du monde $0$. Cette seconde condition est

logiquement redondante ici — le Gévaudan n'existe pas dans le monde réel — mais elle rend la
requête correcte pour n'importe quel département, et c'est le genre de robustesse qu'on attend
d'une réponse à une question de prise en main. Si l'on veut coller au verbe « créer » sans utiliser
l'information donnée dans le texte, on écrit la version générale :
```
SELECT DISTINCT Monde FROM conseiller
WHERE Département = 'Gévaudan' AND Monde <> 0
EXCEPT
SELECT DISTINCT Monde FROM conseiller
WHERE Monde <> 0
AND 'Gévaudan' IN (SELECT Département FROM conseiller WHERE Monde = 0);
```
mais elle est inutilement lourde et l'on s'en tient à la première.

**Question 2**

**Stratégie.** Le nom de la commune est dans `commune`, son rattachement dans `conseiller` : il faut
une jointure interne sur `INSEE`, puis deux conditions de sélection. L'indication « une seule commune
porte ce nom » garantit que la jointure ne ramène qu'une commune.

**Rédaction.**

`SELECT DISTINCT c.Monde`
```
FROM conseiller AS c JOIN commune AS m ON c.INSEE = m.INSEE
WHERE m.Nom = 'Mont-Saint-Michel'
AND c.Département = 'Ille-et-Vilaine'
AND c.Monde <> 0;
```
$\square$

**Commentaire du correcteur.** La jointure doit être écrite avec la clause `ON` de la norme ( `JOIN`
```
... ON`) ou, à défaut, en produit cartésien `FROM conseiller, commune WHERE conseiller.INSEE
```
`= commune.INSEE` : les deux sont au programme. Le piège classique consiste à oublier le renommage
( `AS c`, `AS m`) et à écrire `INSEE` sans préfixe alors que la colonne existe dans les deux tables : la
requête est alors ambiguë et rejetée par le moteur. Le `DISTINCT` n'est pas exigé par l'énoncé — le
couple ( `INSEE`, `Monde`) ne devrait apparaître qu'une fois — mais rien dans le schéma ne l'impose, et
le conserver ne coûte rien.

**Question 3**

**Stratégie.** « Peut faire partie de la Sarthe » est le quantificateur existentiel sur les mondes idéaux :
il suffit qu'une ligne existe. Une simple sélection-projection convient.

**Rédaction.**

`SELECT DISTINCT INSEE`
`FROM conseiller`
```
WHERE Département = 'Sarthe' AND Monde <> 0;
```
$\square$

**Commentaire du correcteur.** La condition `Monde <> 0` est cette fois indispensable : sans elle,
une commune qui est en Sarthe dans le monde réel mais dans aucun monde idéal figurerait à tort
dans le résultat, alors qu'elle n'est précisément pas autorisée à y être. C'est la première question
où le monde réel n'est pas un monde idéal comme les autres, et la confusion se paie ici et aux deux
questions suivantes.

**Question 4**

**Stratégie.** On retranche du résultat de la question 3 l'ensemble des communes qui sont en Sarthe
dans le monde réel. La différence ensembliste `EXCEPT` est au programme et se prête exactement à
cette lecture.

**Rédaction.**
```
SELECT INSEE FROM conseiller WHERE Département = 'Sarthe' AND Monde <> 0
EXCEPT
SELECT INSEE FROM conseiller WHERE Département = 'Sarthe' AND Monde = 0;
```
L'opérateur `EXCEPT` élimine les doublons : la clause `DISTINCT` de la question 3 devient inutile. $\square$

**Commentaire du correcteur.** On voit parfois la tentative `WHERE Département = 'Sarthe' AND`
`Monde <> 0 AND Département <> 'Sarthe'`, qui n'a pas de sens : les deux conditions ne portent
pas sur la même ligne. Le point de méthode est là — « vrai dans un monde idéal et faux dans le
monde réel » met en jeu deux lignes distinctes de la table, donc deux requêtes combinées par un
opérateur ensembliste, jamais deux conditions dans un même `WHERE`.

**Question 5**

**Stratégie.** « Obligatoire » est un quantificateur universel sur les vingt mondes idéaux ; en SQL,
un « pour tout » se traduit par un comptage : le couple ( `INSEE`, `Département`) doit apparaître dans
les vingt mondes idéaux. On regroupe donc sur ce couple, on filtre les groupes par `HAVING`, puis on
retranche par `EXCEPT` les couples déjà réalisés dans le monde réel.

**Rédaction.**

`SELECT INSEE, Département`
`FROM conseiller`
`WHERE Monde <> 0`
`GROUP BY INSEE, Département`
```
HAVING COUNT(DISTINCT Monde) = 20
EXCEPT
SELECT INSEE, Département
FROM conseiller
WHERE Monde = 0;
```
La table renvoyée a bien les deux colonnes demandées, le numéro INSEE et le nom du
département. $\square$

Vérification. Cette requête, ainsi que les quatre précédentes, a été exécutée sur une base d'essai
conforme au schéma de l'énoncé. Avec une commune rattachée au Gévaudan par les vingt conseillers
et à la Lozère dans le monde réel, elle renvoie exactement ce couple ; une commune rattachée à la
Sarthe par les vingt conseillers et dans le monde réel est correctement écartée par le `EXCEPT` ; une
commune rattachée à la Sarthe par dix conseillers seulement est écartée par le `HAVING`.

**Commentaire du correcteur.** Trois points de vigilance.
• Le `WHERE Monde <> 0` doit précéder le regroupement : s'il manque, une commune présente
dans dix-neuf mondes idéaux et dans le monde réel atteint le compte de vingt et passe à tort
le filtre.
• `COUNT(DISTINCT Monde)` plutôt que `COUNT(*)` : rien dans l'énoncé n'interdit qu'un même
monde produise deux lignes identiques. Si l'on admet que le couple ( `INSEE`, `Monde`) identifie
une ligne, `COUNT(*)` convient.
• La constante $20$ vient de l'énoncé (« 20 conseillers »). On peut la rendre dynamique par
```
HAVING COUNT(DISTINCT Monde) = (SELECT COUNT(DISTINCT Monde) FROM conseiller
```
`WHERE Monde <> 0)`, à condition de supposer que chaque conseiller mentionne au moins une
commune — ce que le texte garantit puisque chacun décrit son monde idéal en entier.
Enfin le `HAVING` n'est pas interchangeable avec un `WHERE` : un `WHERE COUNT(...) = 20` est rejeté,
le filtrage d'un agrégat se fait après regroupement.
## Partie B — Analyse lexicale et syntaxique d'une formule déontique
## (OCaml)

**I — Analyse lexicale**

**Question 6**

**Stratégie.** On parcourt la chaîne caractère par caractère. La version récursive terminale est la
plus courte et bénéficie de l'évaluation paresseuse de `&&` et `||`, qui arrête le parcours dès que le
caractère est trouvé.

**Rédaction.**

`let appartient chaine c =`
```
let n = String.length chaine in
let rec parcours i =
i < n && (chaine.[i] = c || parcours (i + 1))
in
parcours 0
```
La fonction `parcours` a le type `int -> bool` et `appartient` le type `string -> char -> bool`
demandé. La terminaison est assurée : $n - i$ décroît strictement à chaque appel et le test $i < n$
arrête la récursion. La complexité est $O(n)$ dans le pire cas. $\square$

**Commentaire du correcteur.** L'évaluation paresseuse de `&&` est ici essentielle et pas seulement
une optimisation : sans elle, `chaine.[i]` serait évalué lorsque $i = n$ et lèverait `Invalid_argument`.
Une boucle `while` avec une référence est tout aussi acceptable ; en revanche l'écriture `if chaine.[i]`
`= c then true else parcours (i+1)` sans garde $i < n$ est fausse.

**Question 7**

**Stratégie.** L'énoncé interdit `String.sub` mais autorise explicitement le recours à une assertion
pour signaler l'appel invalide. On teste donc d'abord la validité des indices, puis on construit la
chaîne caractère par caractère par concaténations successives.

**Rédaction.**
```
let sous_chaine chaine debut longueur =
assert (debut >= 0 && longueur >= 0
&& debut + longueur <= String.length chaine);
let resultat = ref "" in
for i = debut to debut + longueur - 1 do
resultat := !resultat ^ String.make 1 chaine.[i]
done;
!resultat
```
Contrôle sur les exemples de l'énoncé. Pour `"abracadabra"`, les caractères d'indices $3,4,5,6$ sont
```
'a'`, `'c'`, `'a'`, `'d'` : `sous_chaine "abracadabra" 3 4` renvoie bien `"acad"`. Pour `sous_chaine
```
`"abc" 1 3`, on a $1 + 3 = 4 > 3 =$ `String.length "abc"` : l'assertion échoue et l'exception
`Assert_failure` est levée, comme demandé. $\square$

**Commentaire du correcteur.** La chaîne est immuable en OCaml : on ne peut pas la remplir
en place, d'où la concaténation. Le coût est quadratique en la longueur extraite ( $O(\ell^{2})$ caractères
copiés), ce qu'il faut savoir dire ; sur des lexèmes de quelques caractères c'est sans conséquence. Deux
écritures linéaires existent, `String.init longueur (fun i -> chaine.[debut + i])` et le passage
par `Bytes.create`/ `Bytes.set`/ `Bytes.to_string` : elles sont préférables si l'on s'en souvient, mais
aucune n'est exigible au titre de l'annexe OCaml du programme, qui ne retient de `String` que
`String.length`, `s.[i]` et l'opérateur `ˆ`. Le vrai piège de la question est ailleurs : le troisième
argument est une longueur, pas un indice de fin, et la condition de validité est $0 \leq$ `debut`, $0 \leq$
`longueur` et `debut` $+$ `longueur` $\leq$ `String.length chaine` — oublier le cas `longueur` $= 0$ ou tester
`debut` $+$ `longueur` $< n$ au lieu de $\leq n$ sont les deux erreurs les plus faciles à commettre.

**Question 8**

**Stratégie.** L'automate se lit directement comme un programme. Depuis l'état $0$, on consomme
les espacements (boucle $\mathcal{E}$) ; le premier caractère non espacé décide : une parenthèse mène à l'état
$3$, terminal et sans successeur, donc le lexème a un seul caractère ; une lettre mène à l'état $1$,
d'où l'on reste dans $\{1,2\}$ tant qu'on lit des lettres ou des tirets bas. Comme les états $1$ et $2$ sont
tous deux acceptants et que ni l'un ni l'autre n'a de transition sortante sur un autre symbole, la
lecture gloutonne (« la plus grande sous-chaîne reconnue ») consiste simplement à avancer tant que
le caractère courant est dans $\mathcal{A} \cup \{$ `_` $\}$.

$\mathcal{E} \mathcal{A} \mathcal{A}$

$\mathcal{A}$ \_
0 1 2

\_

$\mathcal{P}$

3

Fesitgu $\mathcal{E}r_{\ast}$ e $\bigl(\mathcal{P}$ 2: L $\cup$'a $\mathcal{A}$ ut $($ o $\mathcal{A}$ m $\cup$ at $\{$ e `_` d $\}$ e$)_{\ast}$ l $\bigr)$'én: oanpcréè.sÉavtaotirs asacucetpétlaenstess(pdaocuembleenctesr,culen) l:ex $1$ è,m $2$ eetes $3$ t.sLoiet luannegapgaerernecthonèsneu,

soit un identificateur commençant par une lettre.

**Rédaction.**

```
let detecte_lexeme chaine debut =
let n = String.length chaine in
let i = ref debut in
(* boucle E sur l'état 0 : on saute les caractères d'espacement *)
while !i < n && appartient espaces chaine.[!i] do
i := !i + 1
done;
let debut_lexeme = !i in
if debut_lexeme >= n then raise Erreur_Lexicale
else if chaine.[debut_lexeme] = '(' || chaine.[debut_lexeme] = ')' then
(* transition P vers l'état 3, acceptant et sans transition sortante *)
(debut_lexeme, debut_lexeme + 1)
else if appartient alphabet chaine.[debut_lexeme] then begin
(* transition A vers l'état 1, puis boucles sur les états 1 et 2 *)
let j = ref (debut_lexeme + 1) in
while !j < n
&& (appartient alphabet chaine.[!j] || chaine.[!j] = '_') do
j := !j + 1
done;
(debut_lexeme, !j)
end
else raise Erreur_Lexicale
```
Contrôle sur l'exemple de l'énoncé. Sur `"non doit manger_crepe"` avec `debut` $= 3$ : le caractère
d'indice $3$ est un espace, donc `debut_lexeme` $= 4$ ; le caractère `'d'` est une lettre, et les indices $5,6,7$
portent `'o'`, `'i'`, `'t'` ; l'indice $8$ porte un espace, qui n'est ni une lettre ni un tiret bas, donc la
boucle s'arrête et la fonction renvoie $(4,8)$. Avec `debut` $= 4$, la première boucle ne s'exécute pas
et la suite est identique : on obtient également $(4,8)$. Les deux valeurs demandées sont donc bien
produites. $\square$

**Commentaire du correcteur.** Quatre pièges se cumulent dans cette question. (i) Le tiret bas
n'est pas dans $\mathcal{A}$ : il n'y a aucune transition étiquetée `_` depuis l'état $0$, ce qui traduit exactement la
contrainte « ce caractère spécial ne doit pas être le premier caractère » ; un identificateur commençant
par `_` doit donc lever `Erreur_Lexicale`. (ii) Les états $1$ et $2$ ayant les mêmes transitions sortantes
à ceci près que $2$ boucle aussi sur `_`, il est inutile de les distinguer dans le code après le premier
caractère. (iii) L'indice `fin_lexeme` est exclu : c'est l'indice du premier caractère non consommé,
et non celui du dernier caractère du lexème. (iv) Le cas d'une chaîne réduite, après `debut`, à des
espacements doit lever l'exception : l'état $0$ n'est pas acceptant, aucun préfixe n'est donc reconnu.

**Question 9**

**Stratégie.** On itère `detecte_lexeme` puis `produit_lexeme` en repartant chaque fois de l'indice de
fin. La seule subtilité est la condition d'arrêt : la chaîne peut se terminer par des espacements, qu'il
faut accepter sans lever d'exception, alors que `detecte_lexeme` lèverait `Erreur_Lexicale` sur un
suffixe fait uniquement d'espacements. On teste donc ce cas avant d'appeler.

**Rédaction.**

`let analyse_lexicale chaine =`
```
let n = String.length chaine in
(* vrai si chaine, à partir de i, n'a plus que des espacements *)
let rec fini i =
```

```
i >= n || (appartient espaces chaine.[i] && fini (i + 1))
in
let rec parcours debut =
if fini debut then []
else
let (d, f) = detecte_lexeme chaine debut in
produit_lexeme chaine d f :: parcours f
in
parcours 0
```
Terminaison. À chaque appel récursif, l'indice passe de `debut` à `f` avec `f` $>$ `debut` :
`detecte_lexeme` renvoie en effet `fin_lexeme` $\geq$ `debut_lexeme` $+ 1 >$ `debut_lexeme` $\geq$ `debut` dans
les deux branches où elle ne lève pas d'exception. La quantité $n -$ `debut` décroît strictement, ce qui
assure la terminaison.
Contrôle sur l'exemple de l'énoncé. Sur `"non doit manger_crepe"` : `detecte_lexeme` $... 0 =$
$(0,3)$, et `produit_lexeme` appelle `sous_chaine chaine 0 3` $=$ `"non"`, d'où `Lex_non` ; puis $(4,8)$
donne `"doit"`, d'où `Lex_doit` ; puis $(9,21)$ donne `"manger_crepe"`, d'où `Lex_var "manger_crepe"` ;
enfin `fini` $21$ est vrai. La liste produite est `[Lex_non; Lex_doit; Lex_var "manger_crepe"]`,
conforme à l'énoncé. $\square$

**Commentaire du correcteur.** L'exception `Erreur_Lexicale` n'a pas à être levée explicitement
ici : elle remonte de `detecte_lexeme`, ce qu'il faut dire en une phrase plutôt que de l'entourer d'un
`try ... with` qui la relèverait à l'identique. La fonction `parcours` n'est pas récursive terminale
(le `::` attend le résultat de l'appel) ; c'est acceptable, la profondeur de pile étant le nombre de
lexèmes. Une version terminale s'obtient avec un accumulateur suivi de `List.rev`, mais surtout pas
en accumulant par `@`, dont le coût est linéaire à chaque étape.

**II — Grammaire non contextuelle**

Dans toute cette sous-partie, on écrit les mots sur l'alphabet terminal $\{n,$ `et`$,$ `non`$,$ `doit`$,$ `(`$,$ `)` $\}$, la
variable propositionnelle générique étant notée $n$. Ainsi

$m_{1} = n$ `doit (` $n$ `et` $n$ `)`$, m_{2} = n$ `et doit ( non` $n$ `et` $n$ `)`$.$

**Question 10**

**Stratégie.** Pour une réponse négative, on remonte à la première étape de dérivation : le symbole
initial n'offre qu'un petit nombre de règles, et le premier terminal du mot en élimine la plupart.
Pour une réponse positive, on exhibe une dérivation complète.

**Rédaction.** Le mot $m_{1}$ ne dérive ni de $G$ ni de $H$.
Observons d'abord que tout mot engendré par $G$ (depuis $A$ ou depuis $E$) est bien parenthésé :
chacune des cinq règles produit les parenthèses par paires, donc par induction immédiate sur la
dérivation, tout mot dérivé contient autant de `(` que de `)`, et tout préfixe en contient au moins
autant de `(`.
Supposons $A \Rightarrow^{\ast} m_{1}$. La première règle utilisée est l'une des suivantes.
•• $AA \rightarrow\rightarrow E$ `(` $E$, p`)` u:isim: possible, $m_{1}$ ne commence pas par `(`.

**––** $EE \rightarrow\rightarrow n$ `no`: `n` i $A$ mpoouss $E$ ib $\rightarrow$ le, `d` $mo_{1}$ `it` a $A$ sep:timlepttorsessibtleer,m $m$ inacleosmemt ennocneupnaer ; $n$ ;
$1$

**–** so $E$ euuv $\rightarrow$ lreano $A$ tcecu `e` ert `t` rea $A$ nucceu: nd $m$ ee $f^{1}$ `e` e `t` rsm,'écacenritqreau,iitilim $u$ n'p `e` e `t` osts $v$ epa $u$ avs $=$ ebci $n$ e $A$ n `d` p `o` $\Rightarrow$ a `i` r $t^{\ast}$ en `(` $u$ th $n$ eéts:é $A$ c,ed $\Rightarrow$ omn $o^{\ast}$ ctn $v$ c'.oesntOtipernas $m$ t d $u^{1}$ énrceiovpnaatbirleeenntdtheuè $A$ nsee.

Contradiction.
Donc $m_{1} \in/ L(G)$.
Supposons $E \Rightarrow^{\ast} m_{1}$ dans $H$. Les trois règles de $E$ donnent respectivement un mot égal à $n$, un
mot commençant par `(`, ou un mot commençant par `non` ou `doit` (via $C$). Or $m_{1}$ commence par $n$
et n'est pas réduit à $n$. Donc $m_{1} \in/ L(H)$.

Le mot $m_{2}$ dérive de $G$ mais pas de $H$.
Dérivation dans $G$ (les symboles réécrits sont soulignés par le contexte) :

$A \Rightarrow \Rightarrow$ `et` $A \Rightarrow$ `et` $A \Rightarrow n$ `et` $\Rightarrow n$ `et` $\Rightarrow n$ `et doit`
$\frac{E}{n} \frac{A}{do} \frac{E}{\Rightarrow} \frac{A}{A} \frac{E}{n} \frac{A}{et}$
$\Rightarrow$ `et it ( )` $n$ `et doit ( et` $A$`)` $\Rightarrow$ `et doit (` $A$`)`
$\frac{E}{no} \ast \frac{E}{=}$
$\Rightarrow n$ `et doit ( n` $A$ `et` $A$`)` $\Rightarrow n$ `et doit ( non` $n$ `et` $n$ `)` $m_{2}.$

Dans $H$ en revanche, le même argument que pour $m_{1}$ s'applique : $m_{2}$ commence par $n$ sans être
réduit à $n$, donc aucune des trois règles de $E$ ne peut être appliquée en premier, et $m_{2} \in/ L(H)$.

Conclusion. $m_{1}$ ne dérive d'aucune des deux grammaires ; $m_{2}$ dérive de $G$ et ne dérive pas de
$H$. $\square$

**Commentaire du correcteur.** La réponse ne vaut que par sa justification : il ne suffit pas d'écrire
« $m_{1}$ n'est pas une formule bien formée ». L'argument efficace tient en deux mots — le premier
terminal du mot détermine la (les) règle(s) applicable(s) — et le bon parenthésage est l'invariant
qmbuieo'ntilvffooarluomtnétpaeminreasmeisrecànotmé«npomonrcateelrfuopnromu `e` ér `t` »énli(omdneinupexarrfeponrrtomhpuérsleeéms, ecjunetxqtlauaperoè $H$ sgéleeisn $E$ tsearn $\rightarrow$ dsitc $A$ o:n `e` lne `t` esc $A$ tde.euurNx),orttéeaprnodqniusseesq $m$ un $e^{1}$ ég $m$ eas $t_{2}$ tiveuesnst

n'ont pas la même cause.

**Question 11**

**Stratégie.** La question 10 fournit déjà un mot de $L(G) \backslash L(H)$ : les deux langages diffèrent. On
complète en montrant l'inclusion $L(H) \subseteq L(G)$, qui décrit exactement la situation.

**Rédaction.** Les deux grammaires n'engendrent pas le même langage. En effet $m_{2} \in L(G)$ et
$m_{2} \in/ L(H)$ d'après la question 10, ce qui suffit à conclure. Un contre-exemple plus court est le mot
ud `(` ne $n$ sep`)` paa:rreeinlnttehhsètèsseeenso.guevnrdarnétpeaerst $GE$ v $\rightarrow$ ia $A$ `(` $B\rightarrow$`)` a `(` v $E$ ec`)` $B$ pu $\rightarrow$ is $EE$ `e` $\rightarrow$ `t` $En$,,aqluoirsimqpuoesdealansp $H$ réselancseeudl'eunrè `e` g `t` leàplr'oindtuéirsiaeuntr

On a de plus l'inclusion $L(H) \subseteq L(G)$, ce qui précise la comparaison. Montrons par induction
structurelle sur la dérivation la propriété

$\mathcal{P} : \bigl(E \Rightarrow_{H}^{\ast} w \Rightarrow A \Rightarrow_{G}^{\ast} w\bigr)$ et $\bigl(C \Rightarrow_{H}^{\ast} w \Rightarrow A \Rightarrow_{G}^{\ast} w\bigr)$ et $\bigl(B \Rightarrow_{H}^{\ast} w \Rightarrow E \Rightarrow_{G}^{\ast} w\bigr).$

On raisonne sur la dernière règle appliquée en tête.
••• $EEE \rightarrow\rightarrow\rightarrow n$ `(` $CB$::`)` dcaaovnnesccl $G$ u $B$ s,io $A\Rightarrow$ n $\Rightarrow_{H}^{\ast}$ im $uE$ m:é $\Rightarrow$ dpiaa $n$ rt.ehyppaorthhyèpseotdh'èinsedudc'tiniodnuc $E$ tio $\Rightarrow n_{G}^{\ast}$ su $u$ r, $C$ do.nc $A \Rightarrow_{G}$ `(` $E$`)` $\Rightarrow_{G}^{\ast}$ `(` $u$`)`.

• $Bu \rightarrow$ `et` $Eu_{1}$. `et` $E_{2}$ avec $E_{i} \Rightarrow_{H}^{\ast} u_{i}$ : par hypothèse d'induction $A \Rightarrow_{G}^{\ast} u_{i}$, donc $E \Rightarrow_{G} A$ `et` $A \Rightarrow_{G}^{\ast}$

$1 2$

• $C$ `non` $\rightarrow u$ `n`. `o` M `n` ê $E$ maevcehco $E$ se $\Rightarrow$ p $o_{H}^{\ast}$ ur $uC$: p $\rightarrow$ ar `d` h `o` y `i` p `t` o $E$ th.èse d'induction $A \Rightarrow_{G}^{\ast} u$, donc $A \Rightarrow_{G} E \Rightarrow_{G}$ `non` $A \Rightarrow_{G}^{\ast}$

D'où $L(H) \subseteq L(G)$, l'inclusion étant stricte. $\square$

Contrôle. Un analyseur exhaustif écrit pour l'occasion (comptage des arbres de dérivation par
programmation dynamique sur les sous-mots) confirme, sur les $158$ mots de $L(H)$ de longueur au
plus $7$, qu'aucun n'échappe à $L(G)$, et que les plus courts mots de $L(G) \backslash L(H)$ sont $n$ `et` $n$ d'une
part, `(` $n$ `)` d'autre part.

**Commentaire du correcteur.** Un seul contre-exemple, correctement justifié dans les deux sens
(il est dans un langage, il n'est pas dans l'autre), répond à la question ; le « il n'est pas dans l'autre »
est la moitié qu'on escamote le plus souvent. L'inclusion $L(H) \subseteq L(G)$ n'était pas demandée mais
elle est courte et donne son sens à la comparaison : $H$ est la version « entièrement parenthésée » de
$G$, obtenue précisément pour lever l'ambiguïté étudiée à la question suivante.

**Question 12**

**Stratégie.** Pour l'ambiguïté de $G$, on exhibe un mot muni de deux arbres de dérivation distincts.
Pour $H$, l'énoncé n'exige qu'une justification brève : on invoque le fait que le premier lexème
détermine la règle à appliquer, ce qui est exactement le principe de l'analyseur par descente récursive
de la sous-partie III.

**Rédaction.** La grammaire $G$ est ambiguë. Le mot $w =$ `non` $n$ `et` $n$ admet deux arbres de dérivation
distincts depuis $A$ :
• $A \Rightarrow E \Rightarrow$ `non` $A$, le $A$ interne se dérivant en $E \Rightarrow A$ `et` $A \Rightarrow^{\ast} n$ `et` $n$ : le `non` porte sur la
conjonction entière ;
• $A \Rightarrow E \Rightarrow A$ `et` $A$, le premier $A$ se dérivant en $E \Rightarrow$ `non` $A \Rightarrow^{\ast}$ `non` $n$ et le second en $E \Rightarrow n$ :
le `non` ne porte que sur la première variable.
Ces deux arbres ont des racines étiquetées différemment au deuxième niveau, ils sont donc distincts ;
$G$ est ambiguë. (Le mot $m_{2}$ de la question 10, qui contient $w$ entre parenthèses, admet lui aussi
exactement deux arbres, pour la même raison.)

$A A$

$E E$

`non` $A A$ `et` $A$

$E E E$

$A$ `et` $A$ `non` $A n$

$E E E$

$n n n$

Figure 3: Les deux arbres de dérivation du mot `non` $n$ `et` $n$ dans la grammaire $G$ : à gauche
`non` $(n$ `et` $n)$, à droite $($ `non` $n)$ `et` $n$. La grammaire $G$ est donc ambiguë.

La grammaire $H$ n'est pas ambiguë. Justification brève. Soit $w \in L(H)$, non vide. Le premier
terminal de $w$ détermine la première règle appliquée depuis $E$ :
•• ssii cc''eesstt $n$ `(`,, sseeuullee $EE \rightarrow\rightarrow$ `(` $nB$ e`)` steastppalpicpalibclaeb,leet;alors $w = n$ ;

• si c'est `non` (resp. `doit`), seules $E \rightarrow C$ puis $C \rightarrow$ `non` $E$ (resp. $C \rightarrow$ `doit` $E$) le sont.

Iqinludneue $L$ crt $($ ei $H$ ostn$)$ esedusortnlsacalànosnjugpsurtéeiufifirexre—q:uuaenulcm'uuonnticmditeoét $L$ d $($ de $H$ ela$)L$ e $($ ds $H$ étc$)$ soounipt'ee $n$ st,dsaponriéstfiulxanermèstgorltiecbt $B$ iedn $\rightarrow$'upn $E$ ar $a^{1}$ eun `e` ttr `t` heé. $Es^{2}$ éC.ceEolamllsem'ovebinetçnieatnndtteppaacerr

`(` et se terminant à la parenthèse fermante qui lui correspond, soit `non` $u$ ou `doit` $u$ avec $u \in L(H)$.
Si $u_{1}$ `et` $u_{2} = v_{1}$ `et` $v_{2}$ avec $u_{1},v_{1} \in L(H)$, l'un des deux est préfixe de l'autre, donc $u_{1} = v_{1}$, puis
$u_{2} = v_{2}$ : la découpe est unique, et l'arbre de dérivation aussi. $\square$

Contrôle. Le comptage exhaustif des arbres de dérivation confirme les deux réponses : le mot
`non` $n$ `et` $n$ en a exactement $2$ dans $G$ (et le mot $m_{2}$ de la question 10 également, pour la même
raison), tandis qu'aucun des $158$ mots de $L(H)$ de longueur au plus $7$ n'en a plus d'un.

**Commentaire du correcteur.** L'ambiguïté d'une grammaire porte sur les arbres de dérivation,
pas sur les dérivations : deux ordres de réécriture différents pour le même arbre ne prouvent rien.
C'est l'erreur la plus fréquente sur ce type de question, et elle est évitée en dessinant les deux arbres,
ou en donnant les deux lectures sémantiques du mot — ici $\neg(x\wedge y)$ contre $(\neg x) \wedge y$, qui ne sont pas
équivalentes. Pour la non-ambiguïté de $H$, l'énoncé dispense de la preuve formelle ; encore faut-il
donner l'argument (le premier lexème décide) et non un simple « on voit que ».

**III — Analyse syntaxique**

**Question 13**

**Stratégie.** On est dans la branche où `derive_E` a produit une première formule `f1` et où le lexème
rseucivoallnetr leesst d `L` e `e` u `x` x `_e` fo `t` rm: ulalesrèpgaler $B$ le c $\rightarrow$ on $E$ str `e` u `t` cte $E$ urim `Et` p.ose d'analyser un second $E$ sur le reste `q`, puis de

**Rédaction.** Le « bloc de code 1 » de la ligne 16 est

`let (f2, q2) = derive_E q in`
`(Et (f1, f2), q2)`

soit, pour la fonction complète,
```
and derive_B lexemes = match derive_E lexemes with
| f1, Lex_et :: q -> (* B -> E et E *)
begin
let (f2, q2) = derive_E q in
(Et (f1, f2), q2)
end
| _ -> raise Erreur_Syntaxique
```
$\square$

**Commentaire du correcteur.** Le reste renvoyé doit être `q2`, celui du second appel : renvoyer
`q` ferait analyser deux fois la même sous-formule et mettrait la fonction en boucle ou la ferait
échouer sur la parenthèse fermante attendue par `derive_E`. On remarque au passage que `derive_B`
ne consomme pas la parenthèse fermante : c'est `derive_E` qui s'en charge dans sa branche `Lex_PO`,
et cette répartition des rôles doit être respectée sous peine d'incohérence entre les deux fonctions.

**Question 14**

t **S** o **t** u **r** t **at** a **é** u **g** tr **ie** e**.** casLeastrèugnlee $C$ err $\rightarrow$ eur `no` d `n` e $E$ syn $\vert$ t `d` a `o` x `i` e `t`. $E$ se filtre directement sur la tête de la liste de lexèmes ;

**Rédaction.** Le « bloc de code 2 » de la ligne 21 est
```
| Lex_non :: q -> (* C -> non E *)
let (f, reste) = derive_E q in
(Non f, reste)
| Lex_doit :: q -> (* C -> doit E *)
let (f, reste) = derive_E q in
(Doit f, reste)
| _ -> raise Erreur_Syntaxique
```
$\square$

Vérification sur l'exemple de l'énoncé. Appelons `derive_E` sur la liste
```
[Lex_non; Lex_var "manger_crepe"; Lex_et; Lex_doit;
Lex_var "remercier_mamie"; Lex_PF]
```
La tête n'est ni `Lex_var` ni `Lex_PO`, donc le dernier motif s'applique et l'on passe à `derive_C`
sur la même liste. Celle-ci filtre `Lex_non :: q` et appelle `derive_E q`, qui renvoie la formule
`Var "manger_crepe"` et le reste `[Lex_et; Lex_doit; Lex_var "remercier_mamie"; Lex_PF]`. La
branche produit donc

`(Non (Var "manger_crepe"),`
```
[Lex_et; Lex_doit; Lex_var "remercier_mamie"; Lex_PF])
```
qui est exactement le résultat annoncé par l'énoncé.

**Commentaire du correcteur.** La terminaison du groupe de fonctions mutuellement récursives
mérite une phrase : `derive_E` appelle `derive_C` sur la même liste, mais `derive_C` n'appelle que
`derive_E` sur une liste strictement plus courte ; il n'y a donc pas de cycle sans consommation de
lexème. Le cas de la liste vide est couvert : `derive_E []` tombe sur le motif `_`, appelle `derive_C`
`[]` qui lève `Erreur_Syntaxique`.

**Remarque.** Le squelette fourni par l'énoncé comporte une coquille typographique : la ligne 4, `|`
`Lex_var x :: q -> (Var x, q);` se termine par un point-virgule, qui introduit en OCaml une
séquence et rend le code non compilable devant la barre du motif suivant. Il faut le supprimer.
Cette coquille n'a évidemment aucune incidence sur la réponse attendue.

**Question 15**

**Stratégie.** `derive_E` rend un couple (formule, reste). L'analyse syntaxique complète réussit si
et seulement si le reste est vide : sinon, des lexèmes n'ont pas été consommés et le mot n'est pas
engendré par la grammaire.

**Rédaction.**

```
let analyse_syntaxique lexemes =
match derive_E lexemes with
| (f, []) -> f
| (_, _ :: _) -> raise Erreur_Syntaxique
```
La fonction a bien le type `lexeme list -> formule`. Elle lève `Erreur_Syntaxique` dans deux
situations : lorsque `derive_E` échoue en cours d'analyse (l'exception remonte alors seule), et lorsque
l'analyse réussit sur un préfixe strict. $\square$

`Et`
```
Var "Grand_mere_a_prepare_des_crepes" Doit
```
`Var "je_mange_les_crepes"`

Figure 4: Valeur de type `formule` produite par `analyse_syntaxique` sur la liste de lexèmes de
la phrase d'introduction, écrite dans la syntaxe de $H$ : `( Grand_mere_a_prepare_des_crepes et`
`doit je_mange_les_crepes )`.

**Commentaire du correcteur.** Le test du reste vide est le cœur de la question : sans lui, la
chaîne `"n )"` serait acceptée et rendrait `Var "n"`, ce qui est faux. Le second motif peut s'écrire `|`
`_ -> raise Erreur_Syntaxique` ; l'écrire `(_, _ :: _)` présente l'avantage de rendre le filtrage
exhaustif de façon visible et d'éviter tout avertissement du compilateur.
## Partie C — Univers de Kripke (en C)

**I — Formules déontiques**

**Question 16**

**Stratégie.** Allocation sur le tas par `malloc`, contrôle du succès de l'allocation par `assert`, puis
remplissage des quatre champs dans l'ordre.

**Rédaction.**
```
formule *cree_formule(int op, int variable, formule *fg, formule *fd) {
formule *f = malloc(sizeof(formule));
assert(f != NULL);
f->op = op;
f->variable = variable;
f->gauche = fg;
f->droite = fd;
return f;
}
```
$\square$

**Commentaire du correcteur.** `sizeof(formule)` et non `sizeof(formule *)` : c'est la structure
que l'on alloue, pas un pointeur. Le test `assert(f != NULL)` est attendu, le programme mentionnant
explicitement « utilisation de `assert` lors d'opérations sur les pointeurs ». Aucune vérification de

cohérence entre `op` et les autres champs n'est demandée : la fonction est un constructeur brut, à
charge de l'appelant de passer `NULL` et $-1$ aux bons endroits.

**Question 17**

**Stratégie.** Parcours récursif de l'arbre, en additionnant les occurrences trouvées dans les deux
sous-arbres. Le champ `droite` vaut `NULL` pour les opérateurs unaires et les variables, d'où un test
de nullité en tête qui unifie tous les cas.

**Rédaction.**

`int compter_peut(formule *f) {`
`if (f == NULL) { return 0; }`
`int n = 0;`
`if (f->op == PEUT) { n = 1; }`
```
return n + compter_peut(f->gauche) + compter_peut(f->droite);
}
```
Sur la formule $X_{1}\vee\diamond X_{2}$ de l'énoncé, le nœud racine `OU` apporte $0$, le fils gauche `VARIABLE` apporte
$0$, le fils droit `PEUT` apporte $1$ et son fils $0$ : la fonction renvoie $1$, comme annoncé. $\square$

**Commentaire du correcteur.** Le test `f == NULL` n'est pas une précaution superflue : c'est lui
qui traite les feuilles et les opérateurs unaires sans écrire de cas particulier par opérateur. Écrire `if`
`(f->op == PEUT) return 1;` est en revanche faux : une formule $\diamond(\diamond X_{1})$ en contient deux, il faut
poursuivre la descente après avoir compté.

**Question 18**

**Stratégie.** Libération en post-ordre : on libère les sous-arbres avant le nœud, faute de quoi les
pointeurs `f->gauche` et `f->droite` seraient lus dans une zone déjà libérée.

**Rédaction.**
```
void free_formule(formule *f) {
if (f == NULL) { return; }
free_formule(f->gauche);
free_formule(f->droite);
free(f);
}
```
Sur $X_{1} \vee \diamond X_{2}$, les appels libèrent successivement le nœud `VARIABLE` de $X_{1}$, le nœud `VARIABLE`
de $X_{2}$, le nœud `PEUT` puis le nœud `OU` : quatre structures, conformément à l'énoncé. $\square$

**Commentaire du correcteur.** L'ordre des trois instructions est toute la question : un `free(f)`
placé en premier produit un accès à une zone libérée (use after free), défaut que le programme range
explicitement parmi les vulnérabilités à prévenir. Il ne faut pas non plus tester `f->gauche != NULL`
avant l'appel : le test est déjà fait à l'entrée de la fonction, et `free(NULL)` est de toute façon licite
et sans effet.

**Question 19**

**Stratégie.** Les trois contraintes de l'énoncé — remplacer les implications, ne pas modifier `f`, ne
partager aucun emplacement mémoire — imposent une copie profonde : chaque nœud du résultat est
alloué par `cree_formule`, y compris pour les feuilles. On construit récursivement les copies des deux
ssoonuts-raercborpesié,spàuils'idonenatsiqseume.ble selon l'opérateur : $\varphi \rightarrow \psi$ devient $\neg\varphi \vee \psi$, tous les autres opérateurs

**Rédaction.**
```
formule *retirer_implications(formule *f) {
if (f == NULL) { return NULL; }
if (f->op == VARIABLE) {
return cree_formule(VARIABLE, f->variable, NULL, NULL);
}
formule *g = retirer_implications(f->gauche);
formule *d = retirer_implications(f->droite);
if (f->op == IMPLIQUE) {
return cree_formule(OU, -1, cree_formule(NON, -1, g, NULL), d);
}
return cree_formule(f->op, f->variable, g, d);
}
```
Correction. On vérifie les trois points par induction sur la structure de `f`. Aucune écriture n'est
faite dans `f` : la formule d'entrée est inchangée. Tout nœud renvoyé provient d'un `cree_formule`,
donc d'un `malloc` frais : aucun emplacement n'est partagé. Enfin, si `f` contient un nœud `IMPLIQUE`,
il est remplacé par le sous-arbre `OU` $($ `NON` $(g),d)$ où $g$ et $d$ sont déjà sans implication par hypothèse
d'induction ; le résultat n'en contient donc aucune. $\square$

IMPLIQUE OU

$\varphi \psi \mapstochar-\rightarrow$ NON $\psi^{\prime}$

$\varphi^{\prime}$

Figure 5: Transformation appliquée par `retirer_implications` au nœud `IMPLIQUE` : $\varphi^{\prime}$ et $\psi^{\prime}$ sont
des copies de $\varphi$ et $\psi$, allouées séparément, dans lesquelles les implications ont elles-mêmes été
éliminées.

**Commentaire du correcteur.** La contrainte « aucune sous-formule de $f$ et de $g$ ne
partage un même emplacement mémoire » interdit le raccourci `return cree_formule(OU,`
`-1, cree_formule(NON, -1, f->gauche, NULL), f->droite);`, qui partagerait les deux sousarbres. La conséquence pratique est concrète : un free_formule(g) suivi d'un free_formule(f)
provoquerait une double libération. C'est aussi pour cette raison que le cas `VARIABLE` doit allouer un
nouveau nœud plutôt que renvoyer `f`. Enfin, le nœud `NON` créé a bien `droite = NULL` et `variable`
`= -1`, conformément à la convention de l'énoncé pour les opérateurs unaires.

**II — Modèles d'une formule déontique**

**Question 20**

**Stratégie.** Les formules concernées n'ont que trois formes : une variable, une négation, une
conjonction. On les traite par une cascade de tests, la valeur d'une variable étant lue directement
dans le tableau `valuation`.

**Rédaction.**
```
bool satisfaction(monde *m, formule *f) {
if (f->op == VARIABLE) {
assert(0 <= f->variable && f->variable < m->taille);
return m->valuation[f->variable];
}
if (f->op == NON) { return !satisfaction(m, f->gauche); }
assert(f->op == ET);
return satisfaction(m, f->gauche) && satisfaction(m, f->droite);
}
```
$\square$

**Commentaire du correcteur.** Un monde ne représente qu'un nombre fini de variables :
l'assertion sur l'indice est ici une vraie garde, pas un ornement — une formule portant sur $X_{42}$ dans
un monde de taille $10$ produirait sinon une lecture hors tableau. On ne peut pas utiliser un `switch`
sur `f->op` : les étiquettes de `case` doivent être des expressions constantes au sens de la norme C, et
les identificateurs `ET`, `NON`, `VARIABLE` déclarés `const int` n'en sont pas. La cascade de `if` est donc
la bonne réponse, et non un pis-aller.

**Question 21**

**S** $\square$ **t** $Q$ **ra**. **t** I **é** l **g** s **i** u **e** ffi**.** t dOonncapdp'ulinquseuclcaesdséefiunriftaiountif:. $\mathbb{E} \vert=_{i} \square\square Q$ demande que tout successeur de $i$ satisfasse

$\neg P,Q$

$j$
$P,\neg Q \neg P,\neg Q$

$i l$
$P,Q$

$k$

Figure 6: L'univers $\mathbb{E}$ de l'énoncé. Chaque monde porte sa valuation ; $l$ est son propre monde idéal,
ce qui assure la condition « tout monde a au moins un successeur ».

**Rédaction.** Les successeurs de $i$ sont $j$ et $k$. Le seul successeur de $j$ est $l$, dans lequel $Q$ est
fausse ; donc $\mathbb{E} /\vert=_{j} \square Q$. Il existe donc un successeur de $i$ qui ne satisfait pas $\square Q$, d'où

$\mathbb{E} /\vert=_{i} \square\square Q$

Cet univers n'est pas un modèle de $\square\square Q$ au monde $i$. $\square$

**Commentaire du correcteur.** La confusion à éviter est de croire que $\square\square Q$ signifie « $Q$ est vraie
dans tous les mondes accessibles en une ou deux étapes ». Elle signifie « $Q$ est vraie dans tous les
mondes accessibles en exactement deux étapes ». Ici les mondes à distance $2$ de $i$ sont $l$ (via $j$) et
$l$ (via $k$), et $Q$ y est fausse : la réponse est négative, mais pour cette raison-là. Noter aussi que
l $k$'é)n:ocn'ceéstguanrabntoint c $\mathbb{E}$ on $\vert=$ t $r_{i}$ ô $\neg$ le $Q$ d $\wedge$ e l $\square$ ec $Q$ tu, rceedquuidesessvinéraifivaenstudrelaréfipgounrdere( $Q$. est fausse en $i$, vraie en $j$ et en

**Question 22**

**Stratégie.** $\diamond$ est un quantificateur existentiel : il suffit d'exhiber un successeur de $i$ qui satisfait
$P \wedge \square\neg P$.

**Rédaction.** Prenons le successeur $k$ de $i$.
•• $\mathbb{E}\mathbb{E} \vert\vert==_{k}^{k} \square P\neg$: $P$ la:vlaeluseautilosnucdcees $k$ seeustr $($ d $P$ e$,kQ$ e$)$,std $l$ o,ndce $P$ vaylueasttiovnra $($ i $\neg$ e. $P,\neg Q)$, dans lequel $\neg P$ est vraie.

Donc $\mathbb{E} \vert=_{k} P \wedge \square\neg P$, et comme $R_{\mathbb{E}}(i,k)$,

$\mathbb{E} \vert=_{i} \diamond(P \wedge \square\neg P)$

Cet univers est bien un modèle de la formule au monde $i$. $\square$

**Commentaire du correcteur.** L'autre successeur, $j$, ne convient pas ( $P$ y est fausse) : cela
ne change rien, un seul témoin suffit pour un $\diamond$. Ces deux questions sont les seules du sujet à ne
demander qu'une lecture de figure ; la rédaction attendue est courte mais doit nommer explicitement
le monde témoin et vérifier les deux conjoints séparément. Contrôle : les réponses aux questions 21
et 22 ont été confirmées en exécutant la fonction `satisfaction2` de la question 29 sur cet univers.

**Question 23**

l **S** $P$ a **tr** cs **a** ooin **t** t **é** c **g** lfua **i** us **e** is**.** osneD $\square$ àe $P$ duixsvtrcaaonincese.trP $1$ uoceuttirovn $\neg$ rsa $\theta i_{1}$ ee,xàiplldifcaiisuttteasna.cuePco $2$ ou,nrctre $\theta a^{1}$ qirue $=$ i $\square$ i $\square$ n $\square$ t $\square$ e $P$ r $P$ dvit $\rightarrow$ ratioe $\square$ ue $P$ ttu, $\square$ nlei $P$ vpefrlaususrséssflieme:xpiilfleefeatsuitmtddpeoonsreecnuqdnureee

« chaîne ».

**Rédaction.** $\theta_{1}$ est satisfiable. Soit $\mathbb{U}_{1}$ l'univers à un seul monde $w$, muni de l'unique arc $(w,w)$, et
de la valuation rendant $P$ vraie. La condition de sérialité (tout monde a un successeur) est vérifiée.
cLoensceluusliosuncvcreassiee,udrodnec $w\mathbb{U}$ es $\vert=$ t $w\theta$, o.ù $P$ est vraie, donc $\mathbb{U}_{1} \vert=_{w} \square P$ ; l'implication $\square\square P \rightarrow \square P$ a sa

$1 w 1$
$\neg\theta_{1}$ est satisfiable. Soit $\mathbb{U}_{2}$ défini par $S = \{i,j,k\}$, $R = \{(i,j),(j,k),(k,k)\}$, $P$ fausse en $i$ et en
$j$, vraie en $k$. Chaque monde a un successeur.
• d $\mathbb{U}o_{2}$ n $\vert$ c $=\mathbb{U}_{i}\square\vert\square=P\square$: $P$ l'.unique successeur de $i$ est $j$ ; l'unique successeur de $j$ est $k$, où $P$ est vraie,

$2 j$
• $\mathbb{U}_{2} /\vert=_{i} \square P$ : le successeur $j$ de $i$ ne satisfait pas $P$.

L'implication a donc une prémisse vraie et une conclusion fausse : $\mathbb{U}_{2} /\vert=_{i} \theta_{1}$, c'est-à-dire $\mathbb{U}_{2} \vert=_{i} \neg\theta_{1}$.

$\theta_{1}$ et $\neg\theta_{1}$ sont toutes deux satisfiables.

$\square$

$a$
$\neg P$

$P \neg P \neg P P \neg P$

$w i j k i \neg P P$
$\mathbb{U}1 \mathbb{U}2 c$
$\vert=w \theta1, \vert=w \theta2 \vert=i \neg\theta1$ et $\vert=i \neg\theta2 \mathbb{U}b$
$\vert=i \theta1$ e $t^{3} /\vert=i \theta2$

Figure 7: Les trois univers utilisés aux questions 23 à 25. À gauche, un modèle commun de $\theta_{1}$ et
$\theta_{2}$ ; au centre, un modèle commun de $\neg\theta_{1}$ et $\neg\theta_{2}$ ; à droite, le contre-modèle de la question 25, où
$\theta_{1}$ est vraie et $\theta_{2}$ fausse.

**Commentaire du correcteur.** Trois précautions rendent la réponse complète. D'abord, un
univers doit être sériel : l'énoncé impose que tout monde ait au moins un successeur, et un
«pcorpénmtarries-vseaexce:umritepénled»r)qeue $\square$ sit $P$ l'hovourrbasliiedeésfi(upnffiaitrti.oenEx.nemfiEnpn,lselu'ei $i$ txeh $\rightarrow$,ibsai $j$ ttiioasnfvaeidcr'eu $j$ nusnuaenniisvmespruslcicncae'estssiotenuurnn,e'oopùbrlei $\square$ gue $P$ vepasqesureaàistsialvt'orisanfiaeviréeernifisae $j$

explicitement la formule dessus, monde par monde ; le dessin seul ne démontre rien.

**Question 24**

$\square$ **St** $P$ **ra** $\rightarrow$ **tég** $P$ **i**. **e.** Le $\theta p_{2}$ re $=$ m $\square$ ie $($ r $\square$ u $P$ niv $\rightarrow$ ers $P$ d$)$ eeslat uquneesotibolnig2a3tiocnon:veiellneteesntcvorraei.ePenou $i$ rs $\neg$ i $\theta$ tou $\equiv$ t s $\diamond$ u $($ c $\square$ ce $P$ ss $\wedge$ eu $\neg$ r $P$ d$)$ e, $i$ ilsfaatuistfauint

$2$
successeur où $P$ est fausse mais où $\square P$ est vraie : c'est exactement la situation du monde $j$ de $\mathbb{U}_{2}$.

**Rédaction.** $\theta_{2}$ est satisfiable. Reprenons $\mathbb{U}_{1}$ (un monde $w$, arc $(w,w)$, $P$ vraie). Le seul successeur
dsuecc $w$ esessetur $w$ s d;eo $w$ r $\mathbb{U}$ s $a_{1}$ ti $\vert$ s $=$ f $a_{w}$ isa $P$ n,td $\square$ o $P$ nc $\rightarrow$ l'i $P$ m,polincaatio $\mathbb{U}$ n $\vert\square=P \theta\rightarrow$. $P$ y est vraie (conclusion vraie). Tous les

$1 w 2$
$\neg\theta_{2}$ est satisfiable. Reprenons $\mathbb{U}_{2}$ ( $S = \{i,j,k\}$, $R = \{(i,j),(j,k),(k,k)\}$, $P$ fausse en $i$ et $j$,
vraie en $k$). Le monde $j$ est un successeur de $i$ et :
•• $\mathbb{U}\mathbb{U}_{2} /\vert\vert==_{j} P\square P$. , car l'unique successeur de $j$ est $k$, où $P$ est vraie ;

$2 j$
$\mathbb{U}$ Don$/\vert=$ c $\mathbb{U}\theta_{2}$,$/\vert=$ c$'_{j}$ es $($ t $\square$-à $P$-di $\rightarrow$ re $\mathbb{U}P)\vert=$: l $\neg$ e $\theta$ m.onde $i$ possède un successeur qui ne satisfait pas $\square P \rightarrow P$, d'où

$2 i 2 2 i 2$

$\theta_{2}$ et $\neg\theta_{2}$ sont toutes deux satisfiables.

$\square$

**Commentaire du correcteur.** La négation d'une obligation est une possibilité : $\neg\square\varphi \equiv \diamond\neg\varphi$,
eéetvtiiotceùi d $\neg P$ e $\theta^{2}$ etsâ $\equiv$ ttop $\diamond$ no $\neg$ nue $($ rr $\square$ ta: $P$ not $\rightarrow$ nobs $P$ alii$)$ gta $\equiv$ atloo $\diamond$ irr $($ se $\square$ p— $P$ ré $\wedge$ cuins $\neg$ ée $P$ ms$)$ ie.tnuTtartcaieodnquuidr'eiellffaaauunttéeg,caoctneiosqtnruuaiivreaesn,ttulendepsrucohcpceoercssshmeeurêrmleoeùcod $P$ netrleaes-tlmofgaoiudqsèusleee

déontique. Économie appréciable : le même univers $\mathbb{U}_{2}$ sert pour $\neg\theta_{1}$ et $\neg\theta_{2}$.

**Question 25**

**Stratégie.** Le sens « $\theta_{2}$ entraîne $\theta_{1}$ » se démontre directement à partir de la sémantique, sans
hypothèse sur l'univers. Le sens réciproque se réfute par un contre-modèle ; comme $\theta_{1}$ est une
implication, le plus économique est de rendre sa prémisse $\square\square P$ fausse, ce qui la satisfait sans
contrainte, tout en installant à côté la faute qui met $\theta_{2}$ en défaut.

$\square$ **R** $($ **é** $\square$ **d** $P$ **act** $\rightarrow$ **ion** $P$**.** $)$. $\theta_{1}$ Meosnttcroonnsséq $\mathbb{U}$ ue $\vert=$ nce $\square$ lo $\square$ gi $P$ que $\rightarrow$ de $\square P\theta_{2}$.. SSuopitpo $($ s $\mathbb{U}$ o$,$ n $i$ s$) \mathbb{U}$ un $\vert=$ mo $\square$ dè $\square$ le $P$ deet $\theta s_{2}$ o,itc'e $j$ stu-nà-dsiurcece $\mathbb{U}$ sse $\vert=$ u $r_{i}$

$i i$
quelconque de $i$.
•• DDee $\mathbb{U}\mathbb{U} \vert\vert==_{i}^{i} \square\theta_{2}\square$ o $P$ n toinreti $\mathbb{U}$ re $\vert=\mathbb{U}_{j} \vert=\square^{j}P\square\rightarrow P$. $P$.

PL'airmmploicdautsiopnon $\theta$ enesstsédmonacntsiaqtuisef,a $\mathbb{U}$ ite $\vert=$ e $n_{j} Pi$..TCouetcimvoadlaènlet dpeou $\theta$ r teosuttaisnuscicuesnsemurod $j$ èldeed $i$ e, $\theta$ on. a $\mathbb{U} \vert=_{i} \square P$.

$1 2 1$
$\theta_{2}$ n'est pas conséquence logique de $\theta_{1}$. Soit $\mathbb{U}_{3}$ l'univers

$S = \{i,a,b,c\}, R = \{(i,a),(i,b),(a,a),(b,c),(c,c)\},$

muni de la valuation rendant $P$ fausse en $i$, $a$ et $b$, et vraie en $c$. Chaque monde a au moins un
successeur.
• $\mathbb{U}$ i $l_{3}$ s'$/\vert=$ e $n_{a}$ su $\square$ it $P\mathbb{U}$: l$/\vert$' $=$ uni $\square$ qu $\square$ e $P$ s.ucLcaespsreéumr idsese $a$ deest $\theta a$,étoaùnt $P$ faeustssfea,u $\mathbb{U}$ sse $\vert$. $=$ Co $\theta$ m.me $a$ est un successeur de $i$,

$3 i 1 3 i 1$
• e $\mathbb{U}t_{3}$ c $\vert=$ o $m_{b}$ m $\square$ e $Pb$ (le'sutnuiqnuesuscuccecsessesuerurdede $i$, $b\mathbb{U}$ est$/\vert=c$, o $\theta$ ù. $P$ est vraie) et $\mathbb{U}_{3} /\vert=_{b} P$. Donc $\mathbb{U}_{3} /\vert=_{b} (\square P \rightarrow P)$,

$3 i 2$
Le couple $(\mathbb{U}_{3},i)$ est donc un modèle de $\theta_{1}$ qui n'est pas un modèle de $\theta_{2}$.

$\theta_{1}$ est conséquence logique de $\theta_{2},$ mais $\theta_{2}$ n'est pas conséquence logique de $\theta_{1}.$

$\square$

Contrôle. L'implication « tout modèle de $\theta_{2}$ est modèle de $\theta_{1}$ » a été vérifiée exhaustivement par
machine sur tous les univers sériels d'au plus trois mondes à une variable : aucun contre-exemple.
Le contre-modèle $\mathbb{U}_{3}$ a été vérifié de même.

**Commentaire du correcteur.** Deux erreurs guettent. La première est de croire que $\mathbb{U}_{2}$ (question
23–24) répond à la seconde moitié de la question : il satisfait $\neg\theta_{1}$ et $\neg\theta_{2}$, donc il n'est modèle
d'aucune des deux et ne prouve rien. Il faut vraiment un univers où $\theta_{1}$ est vraie et $\theta_{2}$ fausse, d'où
le branchement de $\mathbb{U}_{3}$ : une branche ( $a$) casse la prémisse de $\theta_{1}$, l'autre ( $b$) installe la faute qui
cecos'etnsttvraeslduidirtec $\theta$ e $»^{2}$ t.t:eLcdaeéssfiednceiotunioxdneén(etroorneucutérsmecosotdïnèdlceeidcdeoenntf $\psi$ obneidesrtnemi«coi, $\varphi$ dmèelesatidsceosen $\varphi$ us)léqqleuue'pinlrcefeamuliotegrriqaeuissteonddnéefie $\psi$ rn.i»Opaanvrerlceem«sau $\psi$ rjqet $\rightarrow$ u,ere $\varphi$ at

enfin que la démonstration du premier sens n'utilise à aucun moment la sérialité : elle vaut dans
n'importe quel graphe de mondes.

**III — Formules réduites**

**Question 26**

**Stratégie.** Question de cours : il s'agit d'énoncer les deux lois de De Morgan pour le calcul
propositionnel.

**Rédaction.** Pour toutes formules $\varphi$ et $\psi$ :

$\neg(\varphi \wedge \psi) \equiv \neg\varphi \vee \neg\psi, \neg(\varphi \vee \psi) \equiv \neg\varphi \wedge \neg\psi,$

où $\equiv$ désigne l'équivalence logique (mêmes modèles). Autrement dit, la négation échange $\wedge$ et $\vee$ en
se distribuant sur les deux membres. $\square$

**Commentaire du correcteur.** Une question de rappel ne se néglige pas : il faut écrire les deux
lois, et pas seulement l'une d'elles. Dans le cadre de ce sujet, elles sont valables en chaque monde
dcàa'ull'cniuntluépnrriiveoueprross,di'tpuiuoninesnqmeuleoadlpeapsliltciqéla.uuéseessaduemlaonddéefin $i$ i;tico'nestdece $\mathbb{U}$ qu $\vert=i^{i}$ aputoourris $\wedge$ e,à $\vee$ s'eetn $\neg$ sersvoinrtàexlaacqtueemsteinotncseulilveasndtue

**Question 27**

**Stratégie.** Il s'agit de la mise sous forme normale négative. On procède par induction structurelle,
mais avec une astuce indispensable : on construit simultanément une forme réduite de $\varphi$ et une forme
réduite de $\neg\varphi$, sans quoi le cas $\varphi = \neg\psi$ ne se referme pas. On a besoin de trois lemmes préliminaires.

**Rédaction.** Lemme 1 (dualités modales). Pour toute formule déontique $\varphi$,

$\neg\square\varphi \equiv \diamond\neg\varphi$ et $\neg\diamond\varphi \equiv \square\neg\varphi.$

$\mathbb{U}$ Psurce $\vert=$ cuevses $\neg$.e $\varphi$ uSro; $j$ itcd' $\mathbb{U}$ eest $i$ usneaxtuainscftiavesemsresen $\varphi$ ett, $\mathbb{U}$ c $i$'eu $\vert=$ snt-mà $\diamond$-od $\neg$ ni $\varphi$ rde.eq.LuPa'ialsreexdcioésfintendieutiniodnseu,nc $\mathbb{U}$ tcite $\vert$ é $=$ ss $s^{i}$ e'u $\neg$ orb $\square$ t $j\varphi$ iednestig $i$ dnteeifilmequêqmeu' $\mathbb{U}$ eile$/\vert$ e $=$ n $s_{j}$ té $\varphi$ fcah,uacxn'egqsetua-eàn-ttdoliuerest

$j i$
quantificateurs. $\diamond$

Lemme 2 (double négation). $\neg\neg\varphi \equiv \varphi$ : immédiat, la clause de $\neg$ est une négation booléenne.
Lemme 3 (compatibilité avec les contextes). Si $\varphi \equiv \varphi^{\prime}$, alors $\square\varphi \equiv \square\varphi^{\prime}$, $\diamond\varphi \equiv \diamond\varphi^{\prime}$, et $\varphi \wedge \psi \equiv$
$\varphi^{\prime} \wedge \psi$, $\varphi \vee \psi \equiv \varphi^{\prime} \vee \psi$. Preuve. La valeur de vérité de $\square\varphi$ en $i$ ne dépend que des valeurs de vérité
de $\varphi$ aux successeurs de $i$ ; deux formules équivalentes y prennent les mêmes valeurs. Les autres cas
sont identiques. $\diamond$

Construction. On définit, par induction sur le nombre de connecteurs de $\varphi$, deux formules $r(\varphi)$
et $n(\varphi)$ :
$\varphi = P r(\varphi) = P n(\varphi) = \neg P$
$\varphi = \neg\psi r(\varphi) = n(\psi) n(\varphi) = r(\psi)$
$\varphi = \psi \wedge \chi r(\varphi) = r(\psi) \wedge r(\chi) n(\varphi) = n(\psi) \vee n(\chi)$
$\varphi = \psi \vee \chi r(\varphi) = r(\psi) \vee r(\chi) n(\varphi) = n(\psi) \wedge n(\chi)$
$\varphi = \psi \rightarrow \chi r(\varphi) = n(\psi) \vee r(\chi) n(\varphi) = r(\psi) \wedge n(\chi)$
$\varphi = \square\psi r(\varphi) = \square r(\psi) n(\varphi) = \diamond n(\psi)$
$\varphi = \diamond\psi r(\varphi) = \diamond r(\psi) n(\varphi) = \square n(\psi)$

Chaque ligne ne fait appel qu'à des sous-formules strictes de $\varphi$ : la définition est légitime et le calcul
termine.
Ces formules sont réduites. Par induction : les cas de base $P$ et $\neg P$ sont réduits par la clause (i)
de la définition ; les cas $\wedge$, $\vee$ préservent la réduction par la clause (ii), les cas $\square$, $\diamond$ par la clause (iii).
Aucune implication n'est produite, et aucune négation ne porte sur autre chose qu'une variable.
Ces formules ont la valeur voulue : $r(\varphi) \equiv \varphi$ et $n(\varphi) \equiv \neg\varphi$. Induction simultanée sur le nombre
de connecteurs.
• $\varphi = P$ : trivial.

• $\varphi = \neg\psi$ : $r(\varphi) = n(\psi) \equiv \neg\psi = \varphi$ et $n(\varphi) = r(\psi) \equiv \psi \equiv \neg\neg\psi = \neg\varphi$ par le lemme 2.
• $\varphi = \psi \wedge \chi$ : $r(\varphi) \equiv \psi \wedge \chi$ par le lemme 3, et $n(\varphi) = n(\psi) \vee n(\chi) \equiv \neg\psi \vee \neg\chi \equiv \neg(\psi \wedge \chi)$ par
De Morgan (question 26). Cas $\vee$ symétrique.
• $\varphi\neg\psi=\vee\psi\chi\rightarrow\equiv\chi\varphi$:; leatd $\neg$ é $\varphi$ fin $\equiv$ iti $\neg$ on $(\neg$ m $\psi$ ê $\vee$ m $\chi$ e$)$ d $\equiv$ e la $\psi$ s $\wedge$ at $\neg$ is $\chi$ fapcatiroDn edoMnnoreg $\varphi$ an $\equiv$ et $\neg$ d $\psi$ o $\vee$ u $\chi$ bl,edn'oéùga $r$ t $($ i $\varphi$ o$)$ n, $=$ ce $n($ q $\psi$ u$)$ i $\vee$ es $r$ t $(\chi$ b$)$ ie $\equiv$ n

$n(\varphi)$.
• $\varphi = \square\psi$ : $r(\varphi) = \square r(\psi) \equiv \square\psi$ par le lemme 3, et $n(\varphi) = \diamond n(\psi) \equiv \diamond\neg\psi \equiv \neg\square\psi$ par les
lemmes 3 et 1. Cas $\diamond$ symétrique.

Ainsi toute formule déontique $\varphi$ est logiquement équivalente à la formule réduite $r(\varphi)$.

Toute formule déontique admet une forme réduite équivalente.

$\square$

$\rho(\varphi$ T$)$ a $\leq$ ill $\rho$ e $($ d $\psi$ u$) +$ rés $\rho$ u $($ l $\chi$ ta$)$ t $+$. E $2$ npnooutranutn $\rho$ c $($ o $\varphi$ n$)$ n $=$ ect $\vert r$ e $($ u $\varphi$ r$)$ b $\vert$ i $+$ na $\vert n$ ir $($ e $\varphi$, $)\rho\vert$, $(\varphi$ le$)$ s $\leq$ rel $\rho$ a $($ t $\psi$ io$)$ n $+$ s c $2$ i-dpeosusrusundocnonnennetct $\rho$ e $($ u $P$ r$)$ u $=$ na $2$ ireet.

Uesntedreéccouûrrtelninceéaiimrem. éCdeiapteoindtonsnerev $\rho$ ir $($ a $\varphi$ à$) =$ la $O$ qu $($ e $\vert\varphi$ st $\vert$ i$)$ o,ndo3n9.c $\vert r(\varphi)\vert = O(\vert\varphi\vert)$ : la mise sous forme réduite

**Commentaire du correcteur.** L'induction simple « toute formule est équivalente à une formule
réduite » ne passe pas : dans le cas $\varphi = \neg\psi$, l'hypothèse d'induction donne une réduite pour $\psi$,
mais on veut une réduite pour sa négation, et rien ne dit qu'on l'obtient en ajoutant un $\neg$ devant.
C'est pour cela qu'il faut renforcer l'énoncé et construire les deux formes en parallèle : c'est le point
technique de la question. Il faut par ailleurs démontrer $\neg\square\varphi \equiv \diamond\neg\varphi$ : l'énoncé fournit $\neg\square\neg\varphi \equiv \diamond\varphi$,
dont on peut aussi la déduire en remplaçant $\varphi$ par $\neg\varphi$ et en simplifiant la double négation, mais la
déduire directement de la sémantique est plus court et plus sûr. Enfin l'implication ne s'oublie pas :
les formules réduites n'en contiennent pas.

**Question 28**

**Stratégie.** La définition inductive se traduit littéralement : une formule réduite est une variable,
une négation d'une variable, une conjonction ou une disjonction de deux réduites, ou une modalité
appliquée à une réduite. Une implication n'est jamais réduite.

**Rédaction.**

`bool est_reduite(formule *f) {`
```
if (f->op == VARIABLE) { return true; }
if (f->op == NON) { return f->gauche->op == VARIABLE; }
if (f->op == ET || f->op == OU) {
return est_reduite(f->gauche) && est_reduite(f->droite);
}
if (f->op == DOIT || f->op == PEUT) { return est_reduite(f->gauche); }
return false; /* il ne reste que IMPLIQUE */
}
```
$\square$

**Commentaire du correcteur.** Le cas `NON` est le seul qui demande de l'attention : il ne faut pas
écrire `return est_reduite(f->gauche);`, qui accepterait $\neg\square P$ ou $\neg(P \wedge Q)$, formules non réduites.
Il faut tester que le fils est exactement une variable. Le dernier `return false` traite le cas `IMPLIQUE`,
absent des formules réduites par définition : l'omettre laisse la fonction sans valeur de retour sur ce

chemin, ce qui est un comportement indéfini. On notera que la fonction ne teste jamais `f == NULL` :
l'énoncé garantit qu'une formule bien formée n'a jamais de fils gauche nul en dehors des variables,
et le premier test intercepte ce cas.

Question 29

Stratégie. On étend `satisfaction` aux deux modalités, qui deviennent une boucle sur les mondes :
$\square$ est un « et » sur les successeurs, $\diamond$ un « ou ». La matrice d'adjacence donne les successeurs de $i$
en temps $O(N)$.

Rédaction.
```
bool satisfaction2(univers *u, int i, formule *f) {
if (f->op == VARIABLE) {
assert(0 <= f->variable && f->variable < u->mondes[i].taille);
return u->mondes[i].valuation[f->variable];
}
/* f est réduite : le fils d'un NON est une variable */
if (f->op == NON) {
assert(f->gauche->op == VARIABLE);
return !u->mondes[i].valuation[f->gauche->variable];
}
if (f->op == ET) {
return satisfaction2(u, i, f->gauche)
&& satisfaction2(u, i, f->droite);
}
if (f->op == OU) {
return satisfaction2(u, i, f->gauche)
|| satisfaction2(u, i, f->droite);
}
if (f->op == DOIT) { /* pour tout successeur j de i */
for (int j = 0; j < u->nb_mondes; j = j + 1) {
if (u->matrice[i][j] && !satisfaction2(u, j, f->gauche)) {
return false;
}
}
return true;
}
assert(f->op == PEUT); /* il existe un successeur j de i */
for (int j = 0; j < u->nb_mondes; j = j + 1) {
if (u->matrice[i][j] && satisfaction2(u, j, f->gauche)) {
return true;
}
}
return false;
}
```
Terminaison. La récursion porte sur `f->gauche` et `f->droite`, donc sur des sous-formules
strictes : elle termine, quelle que soit la taille de l'univers, y compris en présence de cycles dans le
graphe des mondes.
Vérification. Exécutée sur l'univers $\mathbb{E}$ de l'énoncé (codé avec $P = X_{0}$ et $Q = X_{1}$), cette fonction
renvoie `false` pour $\square\square Q$ au monde $i$ et `true` pour $\diamond(P\wedge\square\neg P)$, confirmant les réponses des questions

21 et 22, ainsi que `true` pour la formule $\neg Q \wedge \square Q$ annoncée par l'énoncé. $\square$

**Commentaire du correcteur.** La sortie anticipée ( `return false` dès qu'un successeur échoue
pour $\square$) est une commodité, pas une nécessité ; ce qui est en revanche indispensable est de ne
considérer que les $j$ tels que `u->matrice[i][j]` vaut `true`. Le traitement du cas `NON` exploite la
réduction : puisque $f$ est réduite, le fils d'un `NON` est nécessairement une variable, ce qui évite d'écrire
une récursion. Un appel récursif `!satisfaction2(u, i, f->gauche)` donnerait le même résultat
elet grerastpehrea,itucnor $\square$ reccotû;tle'a $O$ ss $($ e $N$ rt$)$ ioanpdpoelcsu,md'eonùte $O$ l' $($ h $N$ y $p_{\vert\varphi}o_{\vert})$ thdèasnesdleelp'éirneoncacés.siClo'omnpnleexmitéém: osaïsnesphaysp—othcè'seestsucer

coût que la question 37 fera tomber grâce à la totalité de l'univers.

**IV — Décidabilité de la satisfiabilité d'une formule déontique**

**Question 30**

**Stratégie.** L'algorithme est décrit récursivement, la taille l'est donc aussi : un univers arborescent
de profondeur $0$ compte un monde ; à la profondeur $N$, on compte la racine plus la somme des tailles
des sous-arbres construits sur les successeurs de $i$.

**Rédaction.** En notant $T(i,N)$ le nombre de mondes de `arborescent(U, N, i)` :

$T(i,0) = 1, T(i,N) = 1 + \sum_{j :R_{\mathbb{U}}(i,j)}T(j,N - 1) (N \geq 1).$
```
int taille(univers *u, int i, int N) {
if (N == 0) { return 1; }
int s = 1; /* la racine r */
for (int j = 0; j < u->nb_mondes; j = j + 1) {
if (u->matrice[i][j]) { s = s + taille(u, j, N - 1); }
}
return s;
}
```
Vérification. Sur l'univers $\mathbb{E}$ et le monde $i$ : $T(i,0) = 1$, $T(i,1) = 1 + T(j,0) + T(k,0) = 3$ et
$T(i,2) = 1+T(j,1)+T(k,1) = 1+2+2 = 5$. Ces trois valeurs ont été confirmées par exécution. $\square$

**Commentaire du correcteur.** La fonction compte les mondes de l'arbre, pas ceux de $\mathbb{U}$ : un
même monde de $\mathbb{U}$ est dupliqué autant de fois qu'il y a de chemins qui y mènent, et c'est exactement
ce que fait la somme. Le premier réflexe erroné est d'écrire $1+\sum_{j} T(j,N -1)$ en sommant sur tous
les $j$ sans tester l'arc. La terminaison ne pose pas de problème (le paramètre $N$ décroît strictement),
mais la croissance est spectaculaire : si tout monde a $d$ successeurs, $T(i,N)$ vaut $1 + d + \cdot\cdot\cdot + d^{N}$,
exponentiel en $N$. C'est le prix de l'arborescence, et la raison d'être de la question 33.

**Question 31**

**Stratégie.** On alloue d'abord l'univers résultat à la bonne taille — connue grâce à la question
30 — puis on le remplit par un parcours récursif qui distribue les indices dans l'ordre préfixe. Un
compteur passé par pointeur joue le rôle de « prochain indice libre » ; la racine reçoit ainsi l'indice
$0$, comme l'exige l'énoncé.

Rédaction.
```
/* Place à l'indice *suivant une copie du monde i, développe ses
fils si N > 0, et renvoie l'indice de la racine créée. */
int remplir(univers *u, int i, int N, univers *a, int *suivant) {
int r = *suivant;
*suivant = r + 1;
int t = u->mondes[i].taille; /* copie de la valuation */
a->mondes[r].taille = t;
a->mondes[r].valuation = malloc(t * sizeof(bool));
assert(a->mondes[r].valuation != NULL);
for (int v = 0; v < t; v = v + 1) {
a->mondes[r].valuation[v] = u->mondes[i].valuation[v];
}
if (N == 0) {
a->matrice[r][r] = true; /* unique arc : la boucle */
return r;
}
for (int j = 0; j < u->nb_mondes; j = j + 1) {
if (u->matrice[i][j]) {
int rj = remplir(u, j, N - 1, a, suivant);
a->matrice[r][rj] = true;
}
}
return r;
}
```
```
univers *arborescent(univers *u, int i, int N) {
int n = taille(u, i, N);
univers *a = malloc(sizeof(univers));
assert(a != NULL);
a->nb_mondes = n;
a->mondes = malloc(n * sizeof(monde));
a->matrice = malloc(n * sizeof(bool *));
assert(a->mondes != NULL && a->matrice != NULL);
for (int r = 0; r < n; r = r + 1) {
a->matrice[r] = malloc(n * sizeof(bool));
assert(a->matrice[r] != NULL);
for (int c = 0; c < n; c = c + 1) { a->matrice[r][c] = false; }
}
int suivant = 0;
remplir(u, i, N, a, &suivant); /* la racine a l'indice 0 */
return a;
}
```
Correction. La racine est créée avant tout appel récursif, donc reçoit `suivant` $= 0$ : le monde
numéro zéro est bien la racine. Chaque appel à `remplir` incrémente `*suivant` exactement une fois
pour lui-même, et le nombre total d'appels vaut $T(i,N) = n$ : tous les indices de $0$ à $n - 1$ sont
utilisés exactement une fois, sans débordement. Enfin, tout monde de $A$ a bien un successeur : une
feuille par sa boucle, un nœud interne par ses fils, puisque $\mathbb{U}$ est sérial et que $i$ a donc au moins un
successeur.
Vérification. Sur $\mathbb{E}$ avec $i$ et $N = 2$, le résultat compte $5$ mondes, sa racine $0$ (copie de $i$) pointe
vers $1$ (copie de $j$) et $3$ (copie de $k$), le monde $1$ pointe vers $2$ (copie de $l$, avec boucle) et le monde

$3$ vers $4$ (copie de $l$, avec boucle). L'exécution confirme cette structure. $\square$

$1$ (copie de $j$) $2$ (copie de $l$)

$\neg P,Q \neg P,\neg Q$

$P,\neg Q$

$0$ (racine, copie de $i$)
$P,Q \neg P,\neg Q$

$3$ (copie de $k$) $4$ (copie de $l$)

Figure 8: L'univers arborescent `arborescent(` $\mathbb{E}$`, 2,` $i$`)` : cinq mondes, le monde $l$ de $\mathbb{E}$ étant
dupliqué une fois par chemin qui y mène. Les indices sont ceux produits par le parcours préfixe de
`remplir`.

**Commentaire du correcteur.** Trois exigences se cumulent et se sanctionnent séparément. (i)
La matrice doit être initialisée à `false` : `malloc` ne met pas la mémoire à zéro, et une matrice non
initialisée produit un graphe aléatoire. (ii) Les valuations doivent être copiées et non partagées avec
$\mathbb{U}$, faute de quoi libérer $A$ détruirait $\mathbb{U}$. (iii) Le compteur doit être partagé entre tous les appels
récursifs, donc passé par pointeur : une variable locale à chaque appel attribuerait le même indice à
plusieurs mondes. On peut se passer de la fonction auxiliaire en faisant renvoyer à `arborescent` le
prochain indice libre, mais l'énoncé impose la signature `univers *arborescent(univers *u, int`
`i, int N)` ; la fonction auxiliaire est donc la voie naturelle.

**Question 32**

**S** lca' **t** e **r** ss **a** tat **t** ci **é** se **g** faq **i** c **e** ut**.** iiopnOerenmnevutenudtem:roan $\mathbb{U}$ idsoe $\vert=$ nn $n^{i}$ ee $\varphi$ rd«é $\Rightarrow$ pseon $A$ uds- $\vert=$ aqr $u^{r}$ ber $\varphi$ ed.epDalareuspoxauristn-ieagrrdbéudreieg»nr.atspE.hneDsua'aictbceeosursdnibeuleinnddleeupmcutmiiosencdesetmrulooccntaduleirteél—le:

sur $\varphi$ ; c'est ici que l'hypothèse « $\varphi$ réduite » est décisive, car sans négation devant les modalités,
l'implication ne se retourne jamais et une induction à sens unique suffit.

**Rédaction.** On note $A_{n}(j)$ l'univers `arborescent(U, n, j)` et $md(\varphi)$ la profondeur modale de
$m\varphi$, $d$ d $(\diamond$ éfi $\psi$ n$)$ ie $=$ p $1$ a $+$ r $mmdd\left(P\psi\right)$. $=$ O $m$ n $d$ a $($ é $\neg$ v $P$ id$)$ em $=$ m $0$ e,n $m$ t $dm(\psi d(\wedge\varphi)\chi\leq) =N$, $m$ o $d$ ù $(\psi N\vee$ es $\chi$ t$)$ le $=$ no $m$ m $a$ b $x$ r $($ e $m$ d $d$ e $\psi$ s$,$ y $m$ m $d$ b $\chi$ ol$)$ eset $\square m$ e $d$ t $(\diamond\square$ d $\psi$ e$) \varphi=$.

Lemme de localité. Soient $\mathbb{V}$ et $\mathbb{W}$ deux univers, $x$ un monde de $\mathbb{V}$, $y$ un monde de $\mathbb{W}$. Si
la restriction de $\mathbb{V}$ aux mondes accessibles depuis $x$ (arcs et valuations compris) est isomorphe,
par un isomorphisme envoyant $x$ sur $y$, à la restriction de $\mathbb{W}$ aux mondes accessibles depuis $y$,
lapelrsoorpssuocpscioteuisorsnetnuoerusllteedsefno $x$ er,mdqéuuplieens $\varphi$ od,net $\mathbb{V}$ nta $\vert$ c $=$ qc $u^{x}$ ees $\varphi$ sdibe $\Leftrightarrow$ lleas $\mathbb{W}$ vdael $\vert$ p $=$ uu $a^{y}$ tisi $\varphi$ o $x$ n. ePdtered $x$ uo,vneett. ll'Ieinssodcmulacoutrispoenhsimsimmomedacélodenisasnteeervsfeounrlet $\varphi$ sins:toeulresvs-egncrliaarpuqhsueeess

accessibles. $\diamond$

En particulier, dans $A_{n}(j)$ avec $n \geq 1$, les successeurs de la racine $r$ sont exactement les racines
$r_{k}$ des $A_{n-1}(k)$, pour $k$ successeur de $j$ dans $\mathbb{U}$ ; et l'ensemble des mondes accessibles depuis $r_{k}$ dans
$A_{n}(j)$, muni de ses arcs et valuations, est exactement (une copie de) $A_{n-1}(k)$ — c'est un arbre, la
seule façon d'atteindre $r_{k}$ étant de passer par $r$. Le lemme de localité donne donc

$A_{n}(j) \vert=_{r_{k}} \psi \Leftarrow\Rightarrow A_{n-1}(k) \vert=_{r_{k}} \psi$ pour toute formule $\psi.$ ( $\ast$)

Proposition. Pour toute formule réduite $\varphi$, tout entier $n \geq md(\varphi)$ et tout monde $j$ de $\mathbb{U}$ :

$\mathbb{U} \vert=_{j} \varphi =\Rightarrow A_{n}(j) \vert=_{r} \varphi,$ où $r$ est la racine de $A_{n}(j).$

Démonstration, par induction structurelle sur la formule réduite $\varphi$.

• $\varphi = P$ ou $\varphi = \neg P$. Alors $md(\varphi) = 0$ et, quel que soit $n \geq 0$, la racine de $A_{n}(j)$ est une copie
du monde $j$ : elle a la même valuation. Donc $A_{n}(j) \vert=_{r} \varphi$.

• dL $\varphi$'ei $=$ ncda $\psi$ usc $\varphi\wedge$ tio $=\chi$ n. $\psi$ (Oa $\vee$ un $\chi$ maeê $n$ smte $\geq$ id $n$ e $m$ net $d$ ti $($ qa $\varphi$ uu$)$ e,m $\geq$ aêv $m$ mec $d$ e $($ u $j\psi$ n)$)$ sdeeoutnl $n$ ndee $\geq$ s $A$ d $m_{n}$ e $(dj$ u $()$ x $\chi\vert=$ c$)$. $o_{r}$ nD $\psi$ joeient $\mathbb{U}$ ts $A$. $\vert=_{n}(^{j}j\psi) \vert=$ e $t_{r} \mathbb{U}\chi$, $\vert=$ d$'^{j}$ où $\chi$, $Al_{n}$'h $($ y $j$ p$)$ o $\vert=$ t $h_{r}$ è $\varphi$ se.

• $\varphi = \square\psi$. Alors $n \geq md(\varphi) = 1 + md(\psi) \geq 1$. Soit $r^{\prime}$ un successeur quelconque de $r$ dans
$A_{n}(j)$ : par construction $r^{\prime} = r_{k}$ est la racine de $A_{n-1}(k)$ pour un certain successeur $k$ de $j$
$A$ d $Aa_{n}n_{-}($ s $j_{1})(\mathbb{U}k\vert=$.$)$ D $\vert=\square e_{r}\psi_{k}\mathbb{U}$. $\psi\vert=,^{j}$ p $\square$ ui $\psi$ s $($ o $\ast$ n$)$ tdiroenn $\mathbb{U}$ e $\vert=A_{n}^{k}(\psi j)$; $\vert$ c $=o_{r}m_{k}$ m $\psi$ e. $n$ T$-$ ou $1$ s $\geq$ les $m$ s $d$ u $($ c $\psi$ ce$)$ s,sle'huyrspodtehè $r$ sesadt'iisnfadiusactniton $\psi$,doonnnae

$n r$
• $\varphi$ DLao $=$ nrca $\diamond$ c $A\psi$ in.e $($ M $jr)_{k}$ ê $\vert=$ mdee $\diamond An\psi_{n}\geq_{-}._{1}(1k$.$)$ Deest $\mathbb{U}$ un $\vert=s^{j}$ u $\diamond$ cc $\psi$ esosenutrirdeel $r$'exdiasntesn $A$ c $e_{n}($ d $j$'$)$ u,netsuccocmesmseeucri- $k$ dedsesu $j$ s a $Av_{n}$ ec $(j\mathbb{U}) \vert=\vert=_{r_{k}}^{k} \psi\psi$..

$n r$

Appliquée à $j = i$ et $n = N \geq md(\varphi)$, la proposition donne exactement l'énoncé :

$\mathbb{U} \vert=_{i} \varphi =\Rightarrow A \vert=_{r} \varphi, A =$ `arborescent` $(\mathbb{U},N,i).$

$\square$

**Commentaire du correcteur.** Le point à ne pas manquer est la raison pour laquelle l'énoncé
impose $\varphi$ réduite. Sans cette hypothèse, l'implication ne se propagerait pas : pour traiter $\neg\square\psi$ il
faudrait la réciproque de l'hypothèse d'induction, et donc démontrer une équivalence — ce qui est
vrai (l'arbre est bisimilaire à $\mathbb{U}$ jusqu'à la profondeur $n$) mais demande un travail sensiblement plus
lourd. La forme réduite rend le raisonnement monotone : $\wedge$, $\vee$, $\square$, $\diamond$ et les littéraux préservent tous
le sens de l'implication. Deuxième point : l'induction doit se faire « pour tout $n \geq md(\varphi)$ et pour
tout monde $j$ », et non pour le seul couple $(N,i)$ ; sinon le cas $\square$ n'a pas d'hypothèse d'induction
utilisable, puisqu'il fait descendre à la fois la formule et la profondeur. Enfin le lemme de localité
est ce qui autorise à passer de « $A_{n-1}(k)$ satisfait $\psi$ en sa racine » à « $A_{n}(j)$ satisfait $\psi$ en $r_{k}$ » ; on
peut se contenter de l'énoncer en une phrase, mais l'escamoter complètement laisse un trou.

**Question 33**

**Stratégie.** La modification supprime, parmi les sous-arbres $A_{j}$ construits sous une même racine,
les doublons : si deux d'entre eux sont identiques, on n'en garde qu'un. On reprend la démonstration
de la question 32 en observant que le cas $\square$ ne peut que s'améliorer (il y a moins de successeurs
à vérifier) et que le cas $\diamond$ conserve son témoin, puisque le sous-arbre supprimé est identique à un
sous-arbre conservé.

**Rédaction.** Notons $A_{n}^{\prime}(j)$ l'univers arborescent construit par l'algorithme modifié. Convenons
que deux univers arborescents pointés sont identiques lorsqu'il existe un isomorphisme de graphes
entre eux qui préserve les valuations et envoie racine sur racine. Le lemme de localité de la question
32 s'applique alors : deux univers arborescents identiques satisfont exactement les mêmes formules
en leurs racines.

ensePmabrleco $\mathcal{C}$ nsdtreusct $A$ i $o_{\prime}$ n, $($ l $k$'e$)$ n,s $k$ empbalrecoduersansotulse-sarsburcecsescsoenusresrvdées $j$ s,outsellaqureactionuet d $Ae_{\prime} A_{n}^{\prime}\left(kj\right)$ seusptpurinmséouesst-

$n-1 n-1$
identique à un élément de $\mathcal{C}$.
Reprenons alors mot pour mot la démonstration de la question 32, en remplaçant $A_{n}$ par $A_{n}^{\prime}$.
Seuls deux cas changent.

• $\varphi = \square\psi$. Les successeurs de la racine de $A_{n}^{\prime}(j)$ forment un sous-ensemble de l'ensemble des
racines considérées en question 32. La conclusion « tous les successeurs satisfont $\psi$ » reste
donc acquise : on en vérifie moins.

• $\varphi A_{\prime}= \diamond(k\psi)$. $\vert=$ Il e $\psi$ xiesntesuanrascuicncee.ssSeiu $A$ r $\prime k$ de $(kj)$ daaéntsé $\mathbb{U}$ coanvseecrv $\mathbb{U}$ é, $\vert=$ c$'_{k}$ es $\psi$ t,tdeormnci,npé.arSihnyopno,tihlèaseédté'insudpupctriiomné,

$n-1 n-1$
parce qu'il est identique à un sous-arbre conservé $T \in \mathcal{C}$ ; par le lemme de localité, $T$ satisfait
$\psi$ en sa racine, laquelle est un successeur de la racine de $A_{n}^{\prime}(j)$. Donc $A_{n}^{\prime}(j) \vert=_{r} \diamond\psi$.

Les autres cas sont inchangés. On conclut :

$\mathbb{U} \vert=_{i} \varphi =\Rightarrow A^{\prime} \vert=_{r} \varphi$ pour l'algorithme sans doublons.

$\square$

**Commentaire du correcteur.** C'est le cas $\diamond$ qui porte toute la question : un $\square$ ne peut que
profiter d'une suppression de successeurs, alors qu'un $\diamond$ risque de perdre son témoin. La réponse
tient à ce que la suppression ne se fait qu'en présence d'un doublon : le témoin n'est pas perdu, il
est remplacé par une copie conforme. Encore faut-il dire ce que « identiques » veut dire (isomorphes
comme arbres valués pointés) et énoncer que deux univers identiques satisfont les mêmes formules
— sans quoi l'argument est une intuition, pas une preuve. L'intérêt de la modification apparaît à
la question suivante : elle borne le nombre de sous-arbres distincts sous une racine, et c'est ce qui
rend l'espace de recherche fini.

**Question 34**

**Stratégie.** On enchaîne quatre réductions. (1) Se ramener à une formule réduite (question 27).
(2) Se ramener à des mondes qui ne valuent que les variables figurant dans la formule, en nombre
fini. (3) Se ramener, grâce aux questions 32 et 33, à des univers arborescents de profondeur $N$ sans
sous-arbres frères identiques — il n'y en a qu'un nombre fini, énumérable. (4) Tester chacun par
l'algorithme de la question 29, qui termine toujours. On obtient un algorithme qui répond en temps
fini, donc la décidabilité.

**Rédaction.** Soit $\varphi$ une formule déontique.
Étape 1. On calcule $\varphi^{\prime} = r(\varphi)$, formule réduite équivalente à $\varphi$ (question 27) ; le calcul est
explicite et termine. Comme $\varphi \equiv \varphi^{\prime}$, elles ont les mêmes modèles : $\varphi$ est satisfiable si et seulement
si $\varphi^{\prime}$ l'est. Soit $N$ le nombre de symboles $\square$ et $\diamond$ de $\varphi^{\prime}$, et $X_{a1},...,X_{am}$ les variables qui y figurent
( $m \leq \vert\varphi^{\prime}\vert$). $\prime$

Étape 2 (restriction aux variables utiles). Une induction immédiate sur $\varphi$ montre que la valeur
Ovdaenri $\mathbb{U}$ apbe $\vert=$ lu $e^{x}$ ts : $\varphi$ d $o^{\prime}$ ilnnnce,'ydséaapnpeslnucdsh,aqenungeec $2$ r $h_{m}$ alaqmuseoantmidsoefanscdpteioos $x$ ns,,ibqrlueesme. pdleascevralecuhrasquperismesonpdaer lpeasrvsaariarbesletsric $X$ t $i^{a}o^{1}$ n$,.$ à$..,$ c $X$ e $s^{am}m$.

D $A_{\prime}$'acpÉortnèassptelreus3itq(useaesnsptasicosenosudse3-2arreebctrhe3es3rcfahrpèerpefilsinqiiud)é.eenstSiauqvpuepecsocsveoétntrseifi $\varphi$ pe $r^{\prime}A$ os $f_{\prime}$ aotn $\vert=$ idsfieua $\varphi$ b $r_{\prime}$ l. $N$ e :O $\geq$ ri,l $m$ àe $d$ x $($ vi $\varphi$ sat $l^{\prime}$ eu$)$,a $($ tl $\mathbb{U}$'iuo$,$ nn $i$ is$)$ verarevssetcarre $\mathbb{U}$ binotr $\vert$ e $=$ es $s^{i}$ cae $\varphi$ un $x^{\prime}$ t.

$r$

$m$ variables utiles, l'ensemble $\mathcal{T}_{n}$ des univers arborescents de profondeur $n$ sans sous-arbres frères
identiques est fini : en notant $f(n) = \vert\mathcal{T}_{n}\vert$,

$f(0) = 2^{m}, f(n + 1) = 2^{m}\bigl(2^{f(n)} - 1\bigr),$

car un tel arbre est déterminé par la valuation de sa racine et par l'ensemble, non vide, de ses sousarbres de profondeur $n$ (non vide car $\mathbb{U}$ est sérial, tout monde a un successeur). Ces ensembles sont
finis et explicitement énumérables.
puanrivÉle'traaslpgfieonr4ii)t(.hamOlgenordriéethplmoaneqd)u.oeOustinioséninlu'2um9n,èrqdeuesilettsees $f$ rtm $($ s $N$ irné$)$ euéstlsoéimut,jeonnuotrsnsd(serién $\mathcal{T}$ c $o^{N}$ unr.s;iopnousrucrhlaacustnr,uocntutreestdee $T$ la $\vert=$ f $o^{ra}r^{c}m^{in}u^{e}$ l $\varphi$ e$,^{\prime}$

Correction de l'algorithme. Si un test réussit, $T$ est un univers (fini, non vide, et sérial : les
feuilles bouclent sur elles-mêmes, les nœuds internes ont au moins un fils) et $\varphi^{\prime}$ y est satisfaite : $\varphi^{\prime}$,
donc $\varphi$, est satisfiable. Réciproquement, si $\varphi^{\prime}$ est satisfiable, l'étape 3 fournit un élément de $\mathcal{T}_{N}$ sur
lequel le test réussit. L'algorithme termine toujours, puisque $\mathcal{T}_{N}$ est fini et chaque test aussi.

`DSat` est décidable.

$\square$

**Commentaire du correcteur.** La démonstration est une chaîne : chaque maillon manquant la
casse. Le maillon le plus souvent oublié est l'étape 2 — sans restriction aux variables utiles, un
« monde » est une valuation de l'ensemble infini $\Delta$, il y en a une infinité et l'énumération n'a pas de
sens. Le deuxième est la finitude de $\mathcal{T}_{N}$, qui exige la question 33 : sans l'élimination des doublons, un
univers arborescent peut avoir un nombre arbitraire de fils sous une même racine, et l'ensemble des
candidats est infini. On notera que $f(N)$ est une tour d'exponentielles : l'algorithme est parfaitement
inutilisable en pratique, mais l'énoncé prévient qu'on ne se soucie pas de la complexité dans cette
section — la seule chose à établir est la terminaison.

**V — NP-complétude**

**Question 35**

**Stratégie.** Un sens est purement définitionnel. L'autre demande de montrer que `DSat` est NPdifficile inconditionnellement : on réduit Sat, dont la NP-complétude est le théorème de Cook-Levin,
admis au programme. La réduction est l'identité, car toute formule propositionnelle est une formule
déontique.

**Rédaction.** Sens direct. Si `DSat` est NP-complet, il est en particulier dans NP : c'est la définition
même de la NP-complétude (être dans NP et être NP-difficile).
Sens réciproque. Supposons `DSat` $\in$ NP. Il reste à montrer que `DSat` est NP-difficile.
C $\rightarrow$ onestiddéersonvasrliaabrléeds,uscatinosn $\square$ idneni t $\diamond$ it)éa $\varphi$ sso $\mapsto$ cie $\varphi$ l,aqmuiêmàeufnoermfourlme uvlueepcroompomsietifoonrnmeulllee (dbéâotnietiqsuuer. $\wedge$ E,ll $\vee$ e,e $\neg$ st,

calculable en temps linéaire. Montrons qu'elle réduit `Sat` à `DSat`.
• Si $\varphi$ est satisfiable au sens propositionnel par une valuation $v$, soit $\mathbb{U}$ l'univers à un seul monde
$w$ de valuation $v$, muni de l'arc $(w,w)$ : c'est bien un univers (non vide, sérial). Une induction
ismi $v$ mséadtiiastfeaistu $\varphi$ r. $\varphi$ D—oncqu $\varphi$ i $\in$ ne `D` c `S` om `at` p.orte aucune modalité — montre que $\mathbb{U} \vert=_{w} \varphi$ si et seulement

• lRqauévecailpleuroamtqoiuonendmedee $x$ n $x$ t),.ssDaito $\mathbb{U}$ isnfc $\vert$ a $=$ i $\varphi t^{x} \varphi\varphi\in$ a `S` puo `a` u `t` ser.nusnpuronpivoesritsio $\mathbb{U}$ nneetlu(nlesmcolnaudsee $x$ s,dlea $\wedge$ m,ê $\vee$ m,e $\neg$ i,n $\rightarrow$ duncteiofonnmt ionntterreveqnuier

Ainsi `Sat` $\leq_{p}$ `DSat`. Comme `Sat` est NP-complet (théorème de Cook-Levin), tout problème de NP
se réduit polynomialement à `Sat`, donc à `DSat` par composition de deux réductions polynomiales :
`DSat` est NP-difficile. Avec l'hypothèse `DSat` $\in$ NP, `DSat` est NP-complet.

`DSat` est NP-complet $\Leftarrow\Rightarrow$ `DSat` $\in$ NP$.$

$\square$

**Commentaire du correcteur.** Toute la substance est dans le sens réciproque, et il faut résister
à l'envie de le traiter en une ligne : il faut dire quelle réduction on utilise (l'identité), vérifier qu'elle
est polynomiale, et surtout démontrer les deux implications de l'équivalence « satisfiable au sens
propositionnel $\Leftarrow\Rightarrow$ satisfiable au sens déontique ». Le sens qui demande une vraie construction est
le premier : un univers doit être non vide et sérial, d'où la boucle $(w,w)$. Le sens de la réduction,
enfin, ne s'inverse pas : c'est `Sat` qui se réduit à `DSat`, le problème connu vers le problème étudié.

**Question 36**

**Stratégie.** Dans un univers total, tout monde est successeur de tout monde, y compris de luimême : les modalités perdent leur caractère local. En particulier $\square\psi$ y entraîne $\psi$. Il suffit donc
d'une formule qui affirme à la fois $P$ et l'obligation de $\neg P$.

**Rédaction.** Posons $\varphi = P \wedge \square\neg P$.
$\varphi$ est satisfiable. Soit $\mathbb{U}$ défini par $S = \{i,j\}$, $R = \{(i,j),(j,j)\}$, $P$ vraie en $i$ et fausse en $j$.
Cdo'ensct $\mathbb{U}$ un $\vert=$ un $\square$ iv $\neg$ e $P$ rs.(Anoinnsivi $\mathbb{U}$ de $\vert=$, sé $\varphi$ ri.al). On a $\mathbb{U} \vert=_{i} P$, et le seul successeur de $i$ est $j$, où $\neg P$ est vraie,

$i i$
$\varphi$ n'est satisfiable dans aucun univers total. Soit $\mathbb{U}$ un univers total et $i$ un de ses mondes. Par
tdoatnaslitlaé,cll'aaursce $($ d $i,$ e $i)\square$ e)x,icsteeq. uSiiclo'onntreadvairiatit $\mathbb{U}\mathbb{U}\vert=\vert=_{i}\square P\neg$. $P$ D, aolnocrs $\mathbb{U}$ en$/\vert=$ pa $\varphi$ r,tipcouulirerto $\mathbb{U}$ ut $\vert=m_{i}$ o $\neg$ n $P$ de( $i$ endeprteonuatnutn $j$ iv $=$ ers $i$

$i i$
total.
$\varphi = P \wedge \square\neg P$ est satisfiable, mais dans aucun univers total.

$\square$

Contrôle. Une énumération exhaustive de tous les univers totaux d'au plus quatre mondes sur
la variable $P$ ne fournit aucun modèle de $\varphi$, ce qui confirme le raisonnement.

**Commentaire du correcteur.** Le levier est la réflexivité imposée par la totalité (« même dans
le cas particulier où $i = j$ », précise l'énoncé, et cette parenthèse est la clef de la question). Dans
un univers total, $\square$ se comporte comme un « pour tout monde » absolu et $\diamond$ comme un « il existe
un monde » absolu, indépendamment du monde d'évaluation ; toutes les formules du type « c'est
faux mais ça devrait être vrai » deviennent donc insatisfiables — ce qui est philosophiquement
intéressant : les univers totaux ne peuvent pas représenter la faute, qui est pourtant le sujet même
de la logique déontique.

**Question 37**

**Stratégie.** Dans un univers total, la valeur de vérité de $\square\psi$ et de $\diamond\psi$ ne dépend pas du monde
d'évaluation : ce sont respectivement le « et » et le « ou » de $\psi$ sur tous les mondes. On calcule
donc, par programmation dynamique ascendante sur les sous-formules, un tableau $sat[\psi][j]$, et chaque
sous-formule coûte $O(N)$.

**Rédaction.** Soit $\mathbb{U}$ un univers total à $N$ mondes et $\varphi$ une formule réduite ; notons $\psi_{1},...,\psi_{s}$
$s$ se $a$ s $t[1$ s$.$ o$.$ u $s]$ s $[$- $0$ fo$..$ r $N$ mu$-$ le $1$ s$]$, ooùrd $s$ o $a$ n $t[$ n $t]$ é $[$ e $j$ s$]$ vpaaurdtraail $\mathbb{U}$ le $\vert=$ cro $\psi$ iss.ante, avec $s \leq \vert\varphi\vert$. On remplit un tableau booléen
$j t$
Observation (totalité). Comme tout monde est successeur de tout monde,

$\mathbb{U} \vert=_{j} \square\psi \Leftarrow\Rightarrow \forall k \in S, \mathbb{U} \vert=_{k} \psi, \mathbb{U} \vert=_{j} \diamond\psi \Leftarrow\Rightarrow \exists k \in S, \mathbb{U} \vert=_{k} \psi,$

et ces conditions ne dépendent pas de $j$.
Remplissage. Pour $t = 1$ à $s$, selon la forme de $\psi_{t}$ :
• $\psi_{t} = P$ : $sat[t][j]$ est la valeur de $P$ dans le monde $j$ — coût $O(N)$.
• $\psi_{t} = \neg P$ : la négation de la précédente — coût $O(N)$.
• $\psi_{t} = \psi_{a} \wedge \psi_{b}$ (ou $\vee$) : $sat[t][j] = sat[a][j] \&\& sat[b][j]$ (ou $\Vert$), les indices $a,b < t$ car $\psi_{a},\psi_{b}$
sont plus petites — coût $O(N)$.
• $\psi$ t $o_{t}$ u $=$ t $j\square$— $\psi_{a}$ c:oûotn $O$ ca $(N$ lcu$)$.le en $O(N)$ le booléen $c = \bigwedge_{k\in S} sat[a][k]$, puis on pose $sat[t][j] = c$ pour

• $\psi_{t} = \diamond\psi_{a}$ : de même avec un $\bigvee$ — coût $O(N)$.

lCehcaoqûutetsootuals-efsotrmule coûte donc $O(N)$ opérations élémentaires, et il y a au plus $\vert\varphi\vert$ sous-formules :

$\frac{O(N \vert\varphi\vert)}{] où \psi = \varphi.}$

et la réponse à la question posée est $sat[s][i s$ L'espace occupé est également $O(N\vert\varphi\vert)$. $\square$

**Commentaire du correcteur.** C'est la totalité qui fait tomber la complexité et elle doit être
invoquée explicitement. Sans elle, l'évaluation d'un $\square$ demande de parcourir les successeurs du
lmm'aoéltnghodoreidtechomtureraanrnéstfc,éurcrasebiflqenueaisïtfdodcnleansleasiq $N$ quueeps:tairodcnèosu2rq9su, 'dqueunie $N$ nveamlmeouénrmdeoesrstispceaarlrcieusnolé,ueess-ptfolubrsmieienuulreps,irfdeooiesnn,ccoo $O$ nre $($ l. $N$ a $L^{2}$ rea $\vert\varphi$ np $\vert$ g$)$ oein—dtadneest

un tableau et on remplit par taille croissante. Il faut enfin remarquer que $\varphi$ est réduite, donc que le
cas $\neg$ ne se présente que devant une variable : cela évite d'avoir à traiter la négation d'une modalité.

**Question 38**

**Stratégie.** Un témoignage doit conserver, pour chaque sous-formule $\diamond\psi$ de $\varphi$, au moins un monde
où $\psi$ est vraie. On en choisit donc un seul par sous-formule $\diamond\psi$, on ajoute $i$, et l'on prend le soussfgoarratmipshfeaecrétinidodunuitieets.t—prtéostearlv,épeu, icsequqeui $\mathbb{U}$ sel'efsati.t Opanr oubnteieinntdauuctpiolnusà $\vert\varphi$ se $\vert$ n $+$ s $1$ unmiqouned,eàs.nRoeusvteeaàu mpeornmtrieser qpuaer llaa

**Rédaction.** Soit $\varphi$ réduite, $\mathbb{U}$ total à $N$ mondes, $i$ un monde avec $\mathbb{U} \vert=_{i} \varphi$.
Construction. Pour chaque sous-formule de $\varphi$ de la forme $\diamond\psi$ telle qu'il existe au moins un
monde $k$ de $\mathbb{U}$ avec $\mathbb{U} \vert=_{k} \psi$, choisissons-en un et notons-le $k_{\psi}$. Posons

$S_{T} = \{i\} \cup \{k_{\psi} : \diamond\psi$ sous-formule de $\varphi$ avec un tel témoin $\},$

et soit $T$ le sous-graphe de $\mathbb{U}$ induit par $S_{T}$ (mêmes valuations, tous les arcs de $\mathbb{U}$ entre mondes de
$S_{T}$).
$T$ est un témoignage. Il est sous-graphe de $\mathbb{U}$ par construction. Il est total : $\mathbb{U}$ étant total, tous
les arcs entre mondes de $S_{T}$, boucles comprises, sont présents dans $\mathbb{U}$, donc dans le sous-graphe
induit. Enfin, pour toute sous-formule $\diamond\psi$ de $\varphi$ ayant au moins un témoin dans $\mathbb{U}$, le monde $k_{\psi}$
en est un et appartient à $S_{T}$. C'est aussi un univers licite : non vide (il contient $i$) et sérial (par
totalité, chaque monde a au moins l'arc vers lui-même).

$\vert\varphi\vert$. **T** D **a** o **il** n **le** c**.** $\vert S$ Le $\vert$ n $\leq$ om $\vert\varphi$ b $\vert$ r $+$ e d $1$ e:sloausta-fiollremeuslteslindéeailrae,fodromnec $\diamond$ po $\psi$ lyensotmauialpel,uesnle $\vert\varphi$ n $\vert$.ombre de nœuds de $\varphi$, soit

$T$
**de** $\varphi T$ **e** $\vert=$ **t** $t_{i}$ **o** $\varphi$ **u.t m** M **o** o **n** n **d** tr **e** o $x$ ns $\in$ p $S$ ar **,** in $\mathbb{U}$ du $\vert=$ ctio $\chi$ n $\Rightarrow$ str $T$ uc $\vert=$ ture $\chi$ ll**.** e la propriété : **pour toute sous-formule (réduite)** $\chi$
$T x x$

• $\chi = P$ ou $\chi = \neg P$ : les valuations sont identiques dans $T$ et dans $\mathbb{U}$.

• $\chi = \chi_{1} \wedge \chi_{2}$ : par hypothèse d'induction sur chacun des conjoints, en $x$. Cas $\vee$ identique.

• $\chi = \square\chi_{1}$ : soit $y$ un successeur de $x$ dans $T$. Alors $y \in S_{T}$ et $(x,y)$ est un arc de $\mathbb{U}$, donc
$\mathbb{U} \vert=_{y} \chi_{1}$ puisque $\mathbb{U} \vert=_{x} \square\chi_{1}$ ; par hypothèse d'induction $T \vert=_{y} \chi_{1}$. Donc $T \vert=_{x} \square\chi_{1}$.

• é $\chi k$ ta $=$ n $\in$ t $\diamond$ t $S$ o $\chi t^{1}$ alv:,étrdoifieuet $\mathbb{U}\mathbb{U}$ m $\vert$ o $=\vert=n^{x}$ de $\diamond$ e $\chi\chi s^{1}$ t os;unpcacterirsehseylup'eroxtdihsetèes $x$ ne)c.deL'idna'dusuoncutmsi-ofononrd $T$ meu $\vert=$ l $k$ e d $\diamond$ e $\chi\chi_{1}\mathbb{U}$ d.aeCv $\varphi$ eocma $\mathbb{U}$ mdoe $\vert=$ n $Tc^{k}$ ue $\chi$ n $s^{1}$ ttté(olm'tuaonli,niv, $k$ eerst

$\chi1 T k_{\chi1} 1 k_{\chi1} 1 \chi1$
est un successeur de $x$ dans $T$ : $T \vert=_{x} \diamond\chi_{1}$.

Appliquée à $\chi = \varphi$ et $x = i \in S_{T}$, la propriété donne $T \vert=_{i} \varphi$.

Il existe un témoignage $T$ de $\varphi$ contenant $i,$ de taille $\leq \vert\varphi\vert + 1,$ tel que $T \vert=_{i} \varphi.$

$\square$

$\mathbb{U}$ **total,** $N$ **mondes** $T$ **total,** $\leq \vert\varphi\vert + 1$ **mondes**

$i k^{\psi}1 i k_{\psi}$
$1$

$k\psi_{2}$
$k\psi_{2}$

Figure 9: Extraction du témoignage : on conserve $i$ et un témoin par sous-formule $\diamond\psi$ de $\varphi$, et l'on
garde tous les arcs entre eux. Le sous-graphe induit d'un graphe total est total : les arcs manquants
sur le dessin de gauche n'existent pas, ils sont simplement omis pour la lisibilité.

**Commentaire du correcteur.** Trois points sont vérifiés séparément et doivent apparaître
séparément : $T$ est un témoignage **au sens de la définition donnée** (les trois puces de l'énoncé),
$T$ est petit, et $T$ satisfait encore $\varphi$ en $i$. Le troisième est le seul qui demande une induction, et
là encore c'est la forme réduite qui la rend unidirectionnelle : pour un $\square$, restreindre l'univers ne
peut qu'aider ; pour un $\diamond$, le témoin a été conservé exprès. Il faut aussi ne pas oublier de mettre
$i$ lui-même dans $S_{T}$ : rien dans la définition d'un témoignage ne l'y met, et l'énoncé demande un
témoignage **contenant** $i$.

**Question 39**

**Stratégie.** On applique le schéma standard : appartenance à NP par un certificat polynomial (le
témoignage de la question 38, vérifié par l'algorithme de la question 37), puis NP-difficulté par la
même réduction depuis **Sat** qu'à la question 35.

**Rédaction. Total-DSat** $\in$ NP. Soit $\varphi$ une formule déontique de taille $n$.

• Certificat. On propose le couple $(T,i)$ où $T$ est un univers total dont les mondes sont des
rvéadluuaitteiodnes $\varphi$ re),stertei $i$ nlt'eusnaduexsevsamriaobnldeess.deCo $\varphi$ m, mavee $\vert$ c $\varphi a_{\prime}\vert$ u $=$ p $O$ lu $($ s $n\vert\varphi(^{\prime}$ q $\vert$ u $+$ es $1$ tiomno2n7d)eest(q $\varphi u^{\prime}$ eécthaanqtuleamfoornmdee
se code par au plus $n$ bits, la taille du certificat est $O(n^{2}\right)$ : elle est polynomiale.

• Vérification. On calcule $\varphi^{\prime} = r(\varphi)$ en temps $O(n)$ ; on vérifie que $T$ est total (toutes les cases
$O$ de $(\vert$ l $T$ a $\vert$ m $\cdot \vert$ a $\varphi t_{\prime}$ r $\vert)$ ic $=$ e à $O($ **t** $nr_{2}$ **u**$)$ **e**.)Leento $O$ u $($ t $ne^{2}$ s$)$ t;poonlynéovmaluiael. $T \vert=_{i} \varphi^{\prime}$ par l'algorithme de la question 37 en

• Complétude et validité du certificat. Si $\varphi \in$ **Total-DSat**, il existe un univers total $B$ et
dOuenn $\varphi$ m $p^{\prime}$ eoucnotdneetne $x$ noaaunvtterce $x$,r $B$ etsot $\vert=$ rte $a^{x}$ iln, $\varphi$ dd,reedtloeansicllvea $B$ l $\leq$ u $\vert$ a $=$ t $\vert\varphi^{x}$ i $o^{\prime}$ n $\vert\varphi$ s $+^{\prime}$ a; $1$ ul,xaavqvauerceias $T$ tbiloen $\vert=$ s $x$ d3e8 $\varphi\varphi f^{\prime}o_{\prime}$ u:srancn'ietsstachlouarnnsgcueernrtlitafiécmsaaottiigsafncaaccgetpeiotné $T$..

$\varphi$ Ré $\in$ ci **T** pr **o** o **t** q **a** u **l** em**-D** e **S** nt **a**, **t** s.i un certificat est accepté, $T$ est un univers total avec $T \vert=_{i} \varphi^{\prime} \equiv \varphi$, donc

Donc **Total-DSat** $\in$ NP.
**Total-DSat** est NP-difficile. On reprend la réduction identité de la question 35, de **Sat** vers
**Total-DSat**. Soit $\varphi$ une formule propositionnelle.
• Si une valuation $v$ satisfait $\varphi$, l'univers à un seul monde $w$ de valuation $v$ muni de l'arc $(w,w)$
seastnstomtaold(alleitsée.uDl oconucp $\varphi$ le $\in$ de **To** m **t** o **a** n **l** d**-** e **D** s **S** es **a** t **t** $($. $w,w)$ et l'arc y est), et $\mathbb{U} \vert=_{w} \varphi$ par induction sur $\varphi$,

• Rpréocpiporsoitqiounemneeln, tp,osuir $B$ la $\vert=m_{x}$ êm $\varphi$ e praoiusronu.n univers total $B$, la valuation de $x$ satisfait $\varphi$ au sens

La réduction est calculable en temps linéaire, donc **Sat** $\leq_{p}$ **Total-DSat**, et **Sat** étant NP-complet
(Cook-Levin), **Total-DSat** est NP-difficile.

**Total-DSat** est NP-complet.

$\square$

**Commentaire du correcteur.** La question est la synthèse de la section : l'appartenance à NP
repose entièrement sur la question 38 (le certificat est petit) et sur la question 37 (il se vérifie
vite) ; la difficulté repose sur la question 35. Il faut donc citer ces trois questions et non refaire
leurs preuves. Deux détails techniques sont souvent négligés : (i) l'entrée de **Total-DSat** est une
formule déontique quelconque, pas réduite, d'où le passage préalable par la forme réduite, dont il faut
avoir noté au passage qu'elle est de taille linéaire ; (ii) un certificat doit être de taille polynomiale
en l'entrée, ce qui interdit de proposer « un univers total quelconque » sans borne de taille. Enfin,
la conclusion demande les deux moitiés : dans NP et NP-difficile.
## Partie D — Déduction naturelle pour la logique déontique

Dans toute cette partie, les contextes $\Gamma$ sont des ensembles (ou des multi-ensembles) de formules,
notés par juxtaposition : $\Gamma,A$ désigne le contexte $\Gamma$ auquel on ajoute $A$. La règle Ax s'applique
donc à tout séquent $\Gamma \dashv A$ dès que $A \in \Gamma$.

**Question 40**

**S** $A$ **t**$,$ **r** $B$ **at** $\dashv$ **ég** $A$ **ie** $\wedge$**.** $B$ L. eCbetutteecsotnujonnecitmiopnlisc'aintitornod:uoitnpl'airntIr $\wedge$ odàupitaprtairr Id $\rightarrow$ e d, eduexuxaxfoioism, ecse.qui ramène à prouver

**Rédaction.**
Ax Ax
$\frac{A,B \dashv A A,B \dashv B}{A,B \dashv A \wedge B}$ I $\wedge$

I $\rightarrow$
$\frac{A \dashv B \rightarrow (A \wedge B)}{\dashv A \rightarrow \bigl(B \rightarrow (A \wedge B)\bigr)}$ I $\rightarrow$

Les deux feuilles sont bien des instances de Ax : la règle $\Gamma,A \dashv A$ s'applique avec $\Gamma = \{B\}$ pour la
première et $\Gamma = \{A\}$ pour la seconde. $\square$

**Commentaire du correcteur.** L'arbre se construit de bas en haut : on part du but et on applique
les règles à l'envers, jusqu'à tomber sur des axiomes. Chaque trait doit porter le nom de la règle
utilisée — c'est ce qui distingue un arbre de preuve d'un empilement de séquents. On veillera à ce
qnu'eexilgeecloensterèxgtleess'TenEricohuisRseAbAie:nl'àéncohnacqéueesIt $\rightarrow$ int:uliatiofonrnmisutleemiennttrovdauliidtee.passe à gauche du $\dashv$. Rien ici

**Question 41**

**Stratégie.** On veut une négation : la règle I $\neg$ ramène à dériver $\perp$ depuis le contexte $\{\square A\wedge\square\neg A\}$.
Les deux conjoints donnent $\square A$ et $\square\neg A$ ; la règle D3 appliquée à $\square A$ fournit $\neg\square\neg A$, qui contredit
directement le second conjoint via E $\neg$.

**Rédaction.** Posons $\Gamma = \{\square A \wedge \square\neg A\}$. On construit d'abord les deux prémisses de la
contradiction :

Ax
$\frac{\Gamma \dashv \square A \wedge \square\neg A}{\Gamma \dashv \square A}$ E $\wedge$ Ax
$\pi_{1} = \frac{1}{\Gamma \dashv \neg\square\neg A}$ D3 $\pi_{2} = \frac{\Gamma \dashv \square A \wedge \square\neg A}{\Gamma \dashv \square\neg A} E_{2}\wedge$

(la règle D3, appliquée avec $\varphi = A$, transforme $\Gamma \dashv \square A$ en $\Gamma \dashv \neg\square\neg A$). L'arbre complet est alors

$\frac{\pi_{2} \pi_{1}}{\Gamma \dashv \perp}$ E $\neg$

I $\neg$
$\dashv \neg(\square A \wedge \square\neg A)$

où E $\neg$ est appliquée avec la formule $\square\neg A$ : sa prémisse gauche est $\Gamma \dashv \square\neg A$ ( $= \pi_{2}$) et sa prémisse
droite $\Gamma \dashv \neg\square\neg A$ ( $= \pi_{1}$).
Le séquent $\dashv \neg(\square A \wedge \square\neg A)$ est donc prouvable dans $D$ : le système interdit qu'une formule et
sa négation soient toutes deux obligatoires. $\square$

**Commentaire du correcteur.** Toute la question tient dans le rôle de la règle D3, qui est la
traduction syntaxique de la sérialité de l'univers : « ce qui est obligatoire est autorisé », puisque
$\neg\square\neg\varphi$ est précisément $\diamond\varphi$. Sans D3 le séquent n'est pas prouvable, et un univers sans successeur
(interdit par l'énoncé, justement) fournirait un contre-modèle où $\square A$ et $\square\neg A$ seraient simultanément
vraies par vacuité. Il faut donc dire quelle règle porte la contradiction, et ne pas confondre E $\neg$ (qui
produit $\perp$ à partir de $A$ et $\neg A$) avec I $\neg$ (qui décharge l'hypothèse et produit la négation).

**Question 42**

**Stratégie.** Les deux sens se traitent par le même schéma : on part d'un théorème propositionnel
prouvable sans contexte, on le « modalise » par D1, puis on distribue le $\square$ sur l'implication par
Dde2s,ceentdla'onnt ucotinlicsleutleptahréodreèsmEe $\rightarrow$ de. lLaeqsueensstiomno4n0ta.nt utilise $(A \wedge B) \rightarrow A$ et $(A \wedge B) \rightarrow B$ ; le sens

théorèm $\dashv$ e p $\varphi$ ro $\rightarrow$ po $\psi$ sitionnel $\dashv \square($ D $\varphi$ 1 $\rightarrow \psi) \dashv \square\varphi$ D $\rightarrow$ 2 $\square\psi$ E $\rightarrow \Gamma$ av $\dashv$ ec $\square\Gamma\psi\dashv \square\varphi$

Figure 10: Le schéma de raisonnement commun aux deux implications de la question 42 : D1
tcroanncslupsoirotne. uLna rtèhgéloerèAmffesedratnàs rleeplmacoenrdleesidsééqaul,enDts2 slaensdicsotnritbeuxetesduarnsl'ilme pcloincatetxiotne, $\Gamma$ E. $\rightarrow$ en tire la

**Rédaction.** Sens 1 : $\dashv \square(A \wedge B) \rightarrow (\square A \wedge \square B)$.

On prouve d'abord les deux théorèmes propositionnels

Ax Ax
$\frac{A \wedge B \dashv A \wedge B}{A \wedge B \dashv A}$ E $\wedge \frac{A \wedge B \dashv A \wedge B}{A \wedge B \dashv B}$ E $\wedge$
$\sigma_{1} = \frac{1}{\dashv (A \wedge B) \rightarrow A}$ I $\rightarrow \sigma_{2} = \frac{2}{\dashv (A \wedge B) \rightarrow B}$ I $\rightarrow$

Ces deux séquents étant prouvés sans contexte, la règle D1 s'applique, puis D2 :
$\frac{\sigma_{1}}{\dashv \square\bigl((A \wedge B) \rightarrow A\bigr)}$ D1 $\frac{\sigma_{2}}{\dashv \square\bigl((A \wedge B) \rightarrow B\bigr)}$ D1

$\tau_{1} =$ D2 $\tau_{2} =$ D2
$\dashv \square(A \wedge B) \rightarrow \square A \dashv \square(A \wedge B) \rightarrow \square B$

Posons $\Gamma = \{\square(A \wedge B)\}$. La règle Aff permet de faire entrer $\tau_{1}$ et $\tau_{2}$ dans ce contexte, ce qui donne
les deux dérivations
$\frac{\tau_{1}}{\Gamma \dashv \square(A \wedge B) \rightarrow \square A}$ Aff Ax
$\rho_{1} = \frac{\Gamma \dashv \square(A \wedge B)}{\Gamma \dashv \square A}$ E $\rightarrow$

$\frac{\tau_{2}}{\Gamma \dashv \square(A \wedge B) \rightarrow \square B}$ Aff Ax
$\rho_{2} = \frac{\Gamma \dashv \square(A \wedge B)}{\Gamma \dashv \square B}$ E $\rightarrow$

puis l'on conclut :
$\frac{\rho_{1} \rho_{2}}{\Gamma \dashv \square A \wedge \square B}$ I $\wedge$

$\dashv \square(A \wedge B) \rightarrow (\square A \wedge \square B)$ I $\rightarrow$

Sens 2 : $\dashv (\square A \wedge \square B) \rightarrow \square(A \wedge B)$. $\bigl( \bigr)$

prouOvné psaanrts dcounttheéxotreè,mDe1dpeulias Dqu2esdtoionnne4n0t, $\dashv A \rightarrow B \rightarrow (A \wedge B)$ , que l'on note $\pi_{40}$. Comme il est

$\frac{\pi_{40}}{\Bigl( \bigl( \bigr)\Bigr)}$ D1
$\tau_{3} = \dashv \square A \rightarrow B \rightarrow (A \wedge B)$ D2

$\dashv \square A \rightarrow \square\bigl(B \rightarrow (A \wedge B)\bigr)$

Ax Ax
Posons $\Delta = \{\square A \wedge \square B\}$, et notons $\alpha = \frac{\Delta \dashv \square A \wedge \square B}{\Delta \dashv \square A} E_{1}\wedge$ et $\beta = \frac{\Delta \dashv \square A \wedge \square B}{\Delta \dashv \square B} E_{2}\wedge$.

On obtient successivement
$\frac{\tau_{3}}{\Delta \dashv \square A \rightarrow \square\bigl(B \rightarrow (A \wedge B)\bigr)}$ Aff $\alpha$

$\gamma = \Delta \dashv \square\bigl(B \rightarrow (A \wedge B)\bigr)$ E $\rightarrow$

puis
$\delta = \frac{\gamma}{\Delta \dashv \square B \rightarrow \square(A \wedge B)}$ D2

— la règle D2 étant ici employée avec le contexte $\Delta$, ce que sa formulation autorise. On conclut :

$\frac{\delta \beta}{\Delta \dashv \square(A \wedge B)}$ E $\rightarrow$

$\dashv (\square A \wedge \square B) \rightarrow \square(A \wedge B)$ I $\rightarrow$

danLs eles sdyesutxèmséeq $D$ ue.nts demandés étant prouvés, l'équivalence $\square(A \wedge B) \leftrightarrow (\square A \wedge \square B)$ est établie

$\dashv \square(A \wedge B) \rightarrow (\square A \wedge \square B)$ et $\dashv (\square A \wedge \square B) \rightarrow \square(A \wedge B).$

$\square$

**Commentaire du correcteur.** Le piège est la règle D1, dont l'énoncé souligne lui-même l'absence
de contexte : elle ne s'applique qu'à un séquent $\dashv \varphi$ prouvé à partir de rien. On ne peut donc pas,
dans le contexte $\Delta = \{\square A\wedge\square B\}$, « modaliser » une hypothèse ; il faut construire les théorèmes $\sigma_{1}$,
$\sigma_{2}$ et $\pi_{40}$ à part, hors contexte, puis les faire entrer dans $\Delta$ par Aff — et c'est seulement possible
parce que ce sont des théorèmes. La règle D2, elle, garde son contexte, ce qui permet de l'utiliser
au milieu de la dérivation ( $\delta$ ci-dessus) : lire attentivement les trois règles avant de commencer fait
gagner beaucoup de temps. Enfin, une double implication demande deux arbres : établir un seul
sens ne prouve pas l'équivalence.
## Conclusion

Le sujet est remarquablement homogène : les mêmes deux quantificateurs sur les mondes se lisent
successivement comme un GROUP BY ... HAVING, comme une boucle sur une ligne de matrice
d'adjacence, comme une induction structurelle et comme deux règles d'inférence. Les trois questions
charnières sont la 27 (la forme réduite, qui rend toutes les inductions ultérieures unidirectionnelles),
la 32 (le dépliage en arbre) et la 38 (le témoignage de taille polynomiale) ; les questions 34 et 39 ne
font que les assembler. Un candidat qui a compris que « réduite » signifie « sans négation devant
une modalité, donc monotone » tient la clef des parties III à V.
