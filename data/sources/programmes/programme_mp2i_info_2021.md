![LOGO](Liberté Égalité Fraternité RÉPUBLIQUE FRANÇAISE MINISTÈRE DE L'ENSEIGNEMENT SUPÉRIEUR, DE LA RECHERCHE ET DE L'INNOVATION)

# Classes préparatoires aux grandes écoles

# Filière scientifique

# Voies Mathématiques, physique, ingénierie et informatique (MP2I) et Mathématiques, physique, informatique (MPI)

# Annexe 1

# Programmes d’informatique

© Ministère de l’enseignement supérieur, de la recherche et de l’innovation, 2021
http://www.enseignementsup-recherche.gouv.fr

Informatique – MP2I-MPI

# Programme d'informatique
Filière Mathématiques, Physique, Informatique (MPI)
Première et deuxième années

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
1/24

# Table des matières

[tbl-0.md](tbl-0.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
2/24

## Introduction au programme

**Les objectifs du programme** L'enseignement d'informatique de classe préparatoire MPI a pour objectif la formation de futurs ingénieurs et ingénieurs, enseignantes et enseignants, chercheuses et chercheurs et avant tout des personnes informées, capables de gouverner leur vie professionnelle et citoyenne nourrie par les pratiques de la démarche scientifique, en pleine connaissance et maîtrise des techniques et des enjeux de l'informatique.

Le présent programme a pour ambition de poser les bases d'un enseignement cohérent et mesuré d'une science informatique encore jeune et dont les manifestations technologiques connaissent des cycles d'obsolescence rapide. On garde donc à l'esprit :

- de privilégier la présentation de concepts fondamentaux pérennes sans s'attacher outre mesure à la description de technologies, protocoles ou normes actuels;
- de donner aux futurs diplômées et diplômés les moyens de réussir dans un domaine en mutation rapide et dont les technologies qui en sont issues peuvent sauter brutalement d'un paradigme à un autre très différent;
- de préparer les étudiantes et étudiants à tout un panel de professions et de situations de la vie professionnelle qui les amène à remplir tour à tour une mission d'expertise, de création ou d'invention, de prescription de méthodes ou de techniques, de contrôle critique des choix opérés ou encore de décision en interaction avec des spécialistes;
- d'enseigner de manière à donner aux étudiantes et étudiants la flexibilité de travailler dans de nombreuses disciplines, l'informatique étant un domaine vaste qui se connecte à et tire parti de nombreuses autres disciplines.

**Compétences visées** Au delà de l'acquisition d'un bagage substantiel de connaissances et de méthodes de l'informatique, ce programme vise à développer les six grandes compétences suivantes :

**analyser et modéliser** un problème ou une situation, notamment en utilisant les objets conceptuels de l'informatique pertinents (table relationnelle, graphe, arbre, automate, modèle abstrait d'ordonnancement, etc.);

**imaginer et concevoir une solution**, décomposer en blocs, se ramener à des sous-problèmes simples et indépendants, adopter une stratégie appropriée, décrire une démarche, un algorithme ou une structure de données permettant de résoudre le problème;

**décrire et spécifier** une syntaxe, les caractéristiques d'un processus, les données d'un problème, ou celles manipulées par un algorithme ou une fonction en utilisant le formalisme approprié (notamment langue française, formule logique, grammaire formelle);

**mettre en œuvre une solution**, par le choix d'un langage, par la traduction d'un algorithme ou d'une structure de données dans un langage de programmation ou un langage de requête;

**justifier et critiquer une solution**, que ce soit en démontrant un algorithme par une preuve mathématique, en développant des processus d'évaluation, de contrôle, de validation d'un code que l'on a produit ou en écrivant une preuve au sein d'un système formel;

**communiquer à l'écrit ou à l'oral**, présenter des travaux informatiques, une problématique et sa solution; défendre ses choix; documenter sa production et son implémentation.

L'enseignement de ce programme ne saurait rester aveugle aux questions sociales, juridiques, éthiques et culturelles inhérentes à la discipline de l'informatique. Ces enjeux deviennent particulièrement prégnants eu égard au rôle croissant que jouent l'intelligence artificielle et les techniques d'analyse de données dans la technologie contemporaine. La professeure ou le professeur expose ses étudiants et étudiantes à l'interaction des questions éthiques et des problèmes techniques qui jouent un rôle important dans le développement des algorithmes et des systèmes informatiques.

**Sur les partis pris par le programme** Ce programme impose aussi souvent que possible des choix de vocabulaire ou de notation de certaines notions. Les choix opérés ne présumant pas la supériorité de l'option retenue. Ils ont été précisés dans l'unique but d'aligner les pratiques d'une classe à une autre et d'éviter l'introduction de longues définitions récapitulatives préliminaires à un exercice ou un problème. Quand des termes peu usités ont été clarifiés par leur traduction en anglais, seul le libellé en langue française est au programme. De même, ce programme nomme aussi souvent que possible l'un des algorithmes parmi les classiques qui répondent à un problème donné. Là encore, le programme ne défend pas la prééminence d'un algorithme ou d'une méthode par rapport à un autre mais il invite à faire bien plutôt que beaucoup.

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
3/24

**Sur les langages et la programmation** L'enseignement du présent programme repose sur un langage de manipulation de données (SQL) ainsi que deux langages de programmation, C et OCaml. Des annexes listent de façon limitative les éléments de ces langages qui sont exigibles des étudiants ainsi que ceux auxquels les étudiants sont familiarisés et qui peuvent être attendus à condition qu'ils soient accompagnés d'une documentation. Après des enseignements centrés sur les langages enseignés dans les classes du secondaire (au jour de l'écriture de ce programme : Scratch et Python), ces trois nouveaux langages de natures très différentes permettent d'approfondir le multilinguisme des étudiants tout en illustrant la diversité des paradigmes de programmation ou la diversité des moyens de contrôler les ressources de la machine physique et de les abstraire.

L'apprentissage du langage C conduit en particulier les étudiants à adopter immédiatement une bonne discipline de programmation tout en se concentrant sur le noyau du langage plutôt que sur une API pléthorique. En tant que langage dit de bas niveau d'abstraction utilisé entre autres pour écrire tous les systèmes d'exploitation, il permet une gestion explicite de la mémoire et des ressources de la machine, indispensable dans le cas où celles-ci sont limitées (systèmes embarqués, mobiles).

L'apprentissage du langage OCaml permet en particulier aux étudiants de recourir rapidement à un niveau d'abstraction supérieur et de manipuler facilement des structures de données récursives. Pour autant, son utilisation peut également simplifier certaines manipulations sur les fils d'exécution (*threads*), par exemple. La plupart des algorithmes qui figurent au programme se prêtent indifféremment à une programmation en C ou en OCaml. On veille à développer de façon parallèle les compétences de programmation dans ces deux langages.

Il convient de ne pas axer uniquement l'enseignement de ce programme sur le développement de compétences en programmation : si la capacité à écrire des programmes courts, précis, agréables à lire et documentés fait partie d'une formation exhaustive en informatique, un accent trop important sur l'écriture de code peut donner une vision étroite et trompeuse de la place de la programmation dans la discipline informatique. Les défauts, les bogues et les failles de logique constituent systématiquement la cause première des vulnérabilités des logiciels exploitées de façon malveillante. La vigilance vis-à-vis de pratiques de programmation sûres est apprise dès les premiers stades de l'apprentissage de la programmation. On s'attache à sensibiliser les étudiants à ces techniques, à la prévention des vulnérabilités et à une validation formelle ou expérimentale rigoureuse des résultats obtenus. Les étudiants sont incités à analyser les sources possibles d'invalidité des données manipulées par leurs programmes, y compris en cas d'exécution concurrente, et à savoir appliquer des principes de programmation défensive.

**Mode d'emploi** Pour une meilleure lisibilité de l'ensemble, les acquis d'apprentissage finaux ont été structurés par chapitres thématiques, sans chercher à éviter une redondance qui ne fait que témoigner des liens que ces thèmes entretiennent. Des repères temporels peuvent être proposés mais l'organisation de la progression au sein de ces acquis relève de la responsabilité pédagogique de la professeure ou du professeur et le tissage de liens entre les thèmes contribue à la valeur de son enseignement. Les symboles S1, S2 et S3-4 indiquent que les notions associées sont étudiées avant la fin du premier ou du second semestre de la première année, ou durant la deuxième année, respectivement ; ces notions sont régulièrement revisitées tout au long des deux années d'enseignement. Lorsqu'une telle spécification s'applique uniformément à une section ou sous-section, elle n'est pas répétée aux niveaux inférieurs.

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
4/24

# 1 Méthodes de programmation S1 S2 S3-4

Le programme construit une progression à partir des acquis du lycée en matière d'algorithmique et programmation, dont on rappelle qu'ils ont permis, *a minima*, de rencontrer les notions de variables, de type, d'affectation, d'instruction conditionnelle, de boucles conditionnelles ou inconditionnelles et de manipuler de façon simple les listes en Python.

## 1.1 Algorithmes et programmes S1

Ce paragraphe introduit notamment le principe de validation d'un algorithme ou d'un programme et celui d'étude de son efficacité, qui sont pratiqués tout au long des deux années.

[tbl-1.md](tbl-1.md)

## 1.2 Discipline de programmation S1 S2 S3-4

Ce paragraphe définit une discipline de programmation qui a vocation à être observée dès le début et durant toute la durée des deux années d'enseignement.

[tbl-2.md](tbl-2.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
5/24

### 1.3 Validation, test S1

La validation de code par sa soumission à des jeux de tests est une phase essentielle du cycle de développement logiciel. On en fait percevoir l'importance dès le début et durant toute la durée des deux années d'enseignement.

[tbl-3.md](tbl-3.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
6/24

## 2 Récursivité et induction S1 S2

La capacité d'un programme à faire appel à lui-même est un concept primordial en informatique. Historiquement, l'auto-référence est au cœur du paradigme de programmation fonctionnelle. Elle imprègne aujourd'hui, de manière plus ou moins marquée, la plupart des langages de programmation contemporains. Le principe d'induction est une notion fondamentale et transverse à l'ensemble de ce programme. Il permet d'écrire des démonstrations avec facilité dès que l'on s'intéresse à toute sorte de structures (arbres, formules de logiques, classes de langage, etc.).

[tbl-4.md](tbl-4.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
7/24

### 3 Structures de données S1 S2 S3-4

On insiste sur le fait que le développement d'un algorithme va de pair avec la conception d'une structure de données taillée à la mesure du problème que l'on cherche à résoudre et des opérations sur les données que l'on est amené à répéter.

#### 3.1 Types et abstraction S1

[tbl-5.md](tbl-5.md)

#### 3.2 Structures de données séquentielles S1 S2

[tbl-6.md](tbl-6.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
8/24

### 3.3 Structures de données hiérarchiques S2 S3-4

[tbl-7.md](tbl-7.md)

### 3.4 Structures de données relationnelles S2

Il s'agit de définir le modèle des graphes, leurs représentations et leurs manipulations.

On s'efforce de mettre en avant des applications importantes et si possibles modernes : réseau de transport, graphe du web, réseaux sociaux, bio-informatique. On précise autant que possible la taille typique de tels graphes.

[tbl-8.md](tbl-8.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
9/24

## 4 Algorithmique S2 S3-4

Les algorithmes sont présentés au tableau en spécifiant systématiquement les entrées et sorties et en étudiant, dans la mesure du possible, leur correction et leur complexité.

### 4.1 Algorithmes probabilistes, algorithmes d'approximation S3-4

[tbl-9.md](tbl-9.md)

### 4.2 Exploration exhaustive S2 S3-4

[tbl-10.md](tbl-10.md)

### 4.3 Décomposition d'un problème en sous-problèmes S2 S3-4

[tbl-11.md](tbl-11.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
10/24

[tbl-12.md](tbl-12.md)

#### 4.4 Algorithmique des textes S2

[tbl-13.md](tbl-13.md)

#### 4.5 Algorithmique des graphes S2 S3-4

[tbl-14.md](tbl-14.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
11/24

# **Mise en œuvre**

Une attention particulière est portée sur le choix judicieux du mode de représentation d'un graphe en fonction de l'application et du problème considéré. On étudie en conséquence l'impact de la représentation sur la conception d'un algorithme et sur sa complexité (en temps et en espace). On se concentre sur l'approfondissement des algorithmes cités dans le programme et le ré-emploi de leurs idées afin de résoudre des problèmes similaires. La connaissance d'une bibliothèque d'algorithmes fonctionnant sur des principes différents mais résolvant un même problème n'est pas un objectif du programme.

#### 4.6 Algorithmique pour l'intelligence artificielle et l'étude des jeux S3-4

Cette partie permet d'introduire les concepts d'apprentissage, de stratégie et d'heuristique. Ce dernier est abordé par des exemples où l'heuristique est précisément définie mais sans en évaluer la performance.

[tbl-15.md](tbl-15.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
12/24

## 5 Gestion des ressources de la machine S1 S3-4

Le programme vise à donner un premier aperçu des liens qu'assurent les systèmes d'exploitation (plus largement les plates-formes d'exécution) entre les programmes et les ressources offertes par les machines qui les exécutent. Le fonctionnement du matériel, l'architecture des ordinateurs, la conception des systèmes, la gestion des interfaces, les protocoles de communication, la virtualisation (de la mémoire, des processeurs, etc.) sont hors programme. Ce programme se focalise sur trois aspects de la gestion de la machine :

- — la mémoire au sein d'un processus qui exécute un programme ;
- — les systèmes de fichiers qui permettent d'interagir avec un processus, en entrée et sortie ;
- — la concurrence au sein des processus par des fils d'exécution, exploitant les possibilités d'exécution concurrente des processeurs actuels.

Bien que ces notions soient indépendantes du système d'exploitation, le système Linux est le plus propice pour introduire les éléments de ce programme.

### 5.1 Gestion de la mémoire d'un programme S1

[tbl-16.md](tbl-16.md)

### 5.2 Gestion des fichiers et entrées-sorties S1

[tbl-17.md](tbl-17.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
13/24

### 5.3 Gestion de la concurrence et synchronisation S3-4

L'apprentissage des notions liées au parallélisme d'exécution se limite au cas de fils d'exécutions (*threads*) internes à un processus, sur une machine. Les problèmes d'algorithmes répartis et les notions liées aux réseaux et à la communication asynchrone sont hors programme.

[tbl-18.md](tbl-18.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
14/24

## 6 Logique S2 S3-4

### 6.1 Syntaxe des formules logiques S2

Le but de cette partie est de familiariser progressivement les étudiants avec la différence entre syntaxe et sémantique d'une part et de donner le vocabulaire permettant de modéliser une grande variété de situations (par exemple, satisfaction de contraintes, planification, diagnostic, vérification de modèles, etc.).

L'étude des quantificateurs est l'occasion de formaliser les notions de variables libres et liées, et de portée, notions que l'on retrouve dans la pratique de la programmation.

[tbl-19.md](tbl-19.md)

### 6.2 Sémantique de vérité du calcul propositionnel S2

Par souci d'éviter trop de technicité, on ne présente la notion de valeur de vérité que pour des formules sans quantificateurs.

[tbl-20.md](tbl-20.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
15/24

### 6.3 Déduction naturelle S3-4

Il s'agit de présenter les preuves comme permettant de pallier deux problèmes de la présentation précédente du calcul propositionnel : nature exponentielle de la vérification d'une tautologie, faible lien avec les preuves mathématiques.

Il ne s'agit, en revanche, que d'introduire la notion d'arbre de preuve. La déduction naturelle est présentée comme un jeu de règles d'inférence simple permettant de faire un calcul plus efficace que l'étude de la table de vérité. Toute technicité dans les preuves dans ce système est à proscrire.

[tbl-21.md](tbl-21.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
16/24

## 7 Bases de données S2

On se limite volontairement à une description applicative des bases de données en langage SQL. Il s'agit de permettre d'interroger une base présentant des données à travers plusieurs relations. On ne présente ni l'algèbre relationnelle ni le calcul relationnel.

[tbl-22.md](tbl-22.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
17/24

## 8 Langages formels S3-4

### 8.1 Langages réguliers

On introduit les expressions régulières comme formalisme dénotationnel pour spécifier un motif dans le cadre d'une recherche textuelle.

[tbl-23.md](tbl-23.md)

### 8.2 Automates finis

Les automates constituent un modèle de calcul puissant qui irrigue de nombreuses branches de l'informatique. On voit ici les automates comme un formalisme opérationnel efficace pour la recherche de motifs. On vérifie que le formalisme des automates coïncide exactement avec l'expressivité des expressions régulières.

[tbl-24.md](tbl-24.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
18/24

### 8.3 Grammaires non contextuelles

Les grammaires formelles ont pour principal intérêt de définir des syntaxes structurées, en particulier celles des langages informatiques (langage de programmation, langage de requête, langage de balisage, etc.). On s'intéresse surtout à la manière dont les mots s'obtiennent par la grammaire et, de façon modeste, à la manière d'analyser un mot (un programme) en une structure de données qui le représente.

[tbl-25.md](tbl-25.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
19/24

## 9 Décidabilité et classes de complexité S3-4

On s'intéresse à la question de savoir ce qu'un algorithme peut ou ne peut pas faire, inconditionnellement ou sous condition de ressources en temps. Cette partie permet de justifier la construction, plus haut, d'algorithmes exhaustifs, approchés, probabilistes, etc. On s'appuie sur une compréhension pratique de ce qu'est un algorithme.

[tbl-26.md](tbl-26.md)

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
20/24

## A Langage C

La présente annexe liste limitativement les éléments du langage C (norme C99 ou plus récente) dont la connaissance, selon les modalités de chaque sous-section, est exigible des étudiants à la fin de la première année. Ces éléments s'inscrivent dans la perspective de lire et d'écrire des programmes en C; aucun concept sous-jacent n'est exigible au titre de la présente annexe.

À l'écrit, on travaille toujours sous l'hypothèse que les entêtes suivants ont tous été inclus : <assert.h>, <stdbool.h>, <stddef.h>, <stdint.h>, <stdio.h>, <stdlib.h>. Mais ces fichiers ne font pas en soi l'objet d'une étude et aucune connaissance particulière des fonctionnalités qu'ils apportent n'est exigible.</stdlib.h></stdbool.h></assert.h></stdbool.h></assert.h>

### A.1 Traits et éléments techniques à connaître

Les éléments et notations suivants du langage C doivent pouvoir être compris et utilisés par les étudiants sans faire l'objet d'un rappel, y compris lorsqu'ils n'ont pas accès à un ordinateur.

#### Traits généraux

- Typage statique. Types indiqués par le programme lors de la déclaration ou définition.
- Passage par valeur.
- Délimitation des portées par les accolades. Les retours à la ligne et l'indentation ne sont pas signifiants mais sont nécessaires pour la lisibilité du code.
- Déclaration et définition de fonctions, uniquement dans le cas d'un nombre fixé de paramètres.
- Gestion de la mémoire : pile et tas, allocation statique et dynamique, durée de vie des objets.

#### Définitions et types de base

- Types entiers signés int8_t, int32_t et int64_t, types entiers non signés uint8_t, uint32_t et uint64_t. Lorsque la spécification d'une taille précise pour le type n'apporte rien à l'exercice, on utilise les types signé int et non signé unsigned int. Opérations arithmétiques +, -, /, *. Opération % entre opérandes positifs. Ces opérations sont sujettes à dépassement de capacité. À l'écrit, on élude les difficultés liées à la sémantique des constantes syntaxiques. On ne présente pas les opérateurs d'incrémentation.
- Le type char sert exclusivement à représenter des caractères codés sur un octet. Notation '\0' pour le caractère nul.
- Type double (on considère qu'il est sur 64 bits). Opérations +, -, *, /.
- Type bool et les constantes true et false. Opérateurs !, &&, || (y compris évaluation paresseuse). Les entiers ne doivent pas être utilisés comme booléens, ni l'inverse.
- Opérateurs de comparaison ==, !=, <, >, <=, >=.
- Les constantes du programme sont définies par const type c = v. On n'utilise pas la directive du préprocesseur #define à cette fin.

#### Types structurés

- Tableaux statiques : déclaration par type T[s] où s est une constante littérale entière. Lecture et écriture d'un terme de tableau par son indice T[i] ; le langage ne vérifie pas la licéité des accès. Tableaux statiques multidimensionnels.
- Définition d'un type structuré par struct nom_s {type₁ champ₁; ... typeₙ champₙ;} et ensuite typedef struct nom_s nom (la syntaxe doit cependant être rappelée si les étudiants sont amenés à écrire de telles définitions). Lecture et écriture d'un champ d'une valeur de type structure par v. champ ainsi que v->champ. L'organisation en mémoire des structures n'est pas à connaître.
- Chaînes de caractères vues comme des tableaux de caractères avec sentinelle nulle. Fonctions strlen, strcpy, strcat.

#### Structures de contrôle

- Conditionnelle if (c) s_T, if (c) s_T else s_F.
- Boucle while (c) s; boucle for (init; fin; incr) s, possibilité de définir une variable dans init; break.

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
21/24

— Définition et déclaration de fonction, passage des paramètres par valeur, y compris des pointeurs. Cas particuliers : passage de paramètre de type tableau, simulation de valeurs de retour multiples.

# Pointeurs et gestion de la mémoire

- — Pointeur vers un objet alloué, notation type* p = &v. On considère que les pointeurs sont sur 64 bits.
- — Déréférencement d'un pointeur valide, notation *p. On ne fait pas d'arithmétique des pointeurs.
- — Pointeurs comme moyen de réaliser une structure récursive. Pointeur NULL.
- — Création d'un objet sur le tas avec malloc et sizeof (on peut présenter size_t pour cet usage mais sa connaissance n'est pas exigible). Libération avec free.
- — Transtypage de données depuis et vers le type void* dans l'optique stricte de l'utilisation de fonctions comme malloc.
- — En particulier : gestion de tableaux de taille non statiquement connue; linéarisation de tels tableaux quand ils sont multidimensionnels.

# Divers

- — Utilisation de assert lors d'opérations sur les pointeurs, les tableaux, les chaînes.
- — Flux standard.
- — Utilisation élémentaire de printf et de scanf. La syntaxe des chaînes de format n'est pas exigible.
- — Notion de fichier d'en-tête. Directive #include "fichier.h".
- — Commentaires /* ... */ et commentaires ligne //

# A.2 Éléments techniques devant être reconnus et utilisables après rappel

Les éléments suivants du langage C doivent pouvoir être utilisés par les étudiants pour écrire des programmes dès lors qu'ils ont fait l'objet d'un rappel et que la documentation correspondante est fournie.

# Traits généraux et divers

- — Utilisation de #define, #ifndef et #endif lors de l'écriture d'un fichier d'en-tête pour rendre son inclusion idempotente.
- — Rôle des arguments de la fonction int main(int argc, char* argv[]); utilisation des arguments à partir de la ligne de commande.
- — Fonctions de conversion de chaînes de caractères vers un type de base comme atoi.
- — Définition d'un tableau par un initialisateur {t₀, t₁, ..., t_{N-1}}.
- — Définition d'une valeur de type structure par un initialisateur {.c₁ = v₁, .c₂ = v₂, ...}.
- — Compilation séparée.

# Gestions des ressources de la machine

- — Gestion de fichiers : fopen (dans les modes r ou w), fclose, fscanf, fprintf avec rappel de la syntaxe de formatage.
- — Fils d'exécution : inclusion de l'entête pthread.h, type pthread_t, commandes pthread_create avec attributs par défaut, pthread_join sans récupération des valeurs de retour.
- — Mutex : inclusion de l'entête pthread.h, type pthread_mutex_t, commandes pthread_mutex_lock, pthread_mutex_unlock, pthread_mutex_destroy.
- — Sémaphore : inclusion de l'entête semaphore.h, type sem_t, commandes sem_init, sem_destroy, sem_wait, sem_post.

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
22/24

## B Langage OCaml

La présente annexe liste limitativement les éléments du langage OCaml (version 4 ou supérieure) dont la connaissance, selon les modalités de chaque sous-section, est exigible des étudiants. Aucun concept sous-jacent n'est exigible au titre de la présente annexe.

### B.1 Traits et éléments techniques à connaître

Les éléments et notations suivants du langage OCaml doivent pouvoir être compris et utilisés par les étudiants sans faire l'objet d'un rappel, y compris lorsqu'ils n'ont pas accès à un ordinateur.

#### Traits généraux

- Typage statique, inférence des types par le compilateur. Idée naïve du polymorphisme.
- Passage par valeur.
- Portée lexicale : lorsqu'une définition utilise une variable globale, c'est la valeur de cette variable au moment de la définition qui est prise en compte.
- Curryfication des fonctions. Fonction d'ordre supérieur.
- Gestion automatique de la mémoire.
- Les retours à la ligne et l'indentation ne sont pas signifiants mais sont nécessaires pour la lisibilité du code.

#### Définitions et types de base

- let, let rec (pour des fonctions), let rec ... and ..., fun x y -> e.
- let v = e in e', let rec f x = e in e'.
- Expression conditionnelle if e then eV else eF.
- Types de base : int et les opérateurs +, -, *, /, l'opérateur mod quand toutes les grandeurs sont positives; exception Division_by_zero; float et les opérateurs +, -, *, /, ; bool, les constantes true et false et les opérateurs not, &&, || (y compris évaluation paresseuse). Entiers et flottants sont sujets aux dépassements de capacité.
- Comparaisons sur les types de base : =, <>, <, >, <=, >=.
- Types char et string; 'x' quand x est un caractère imprimable, "x" quand x est constituée de caractères imprimables, String.length, s. [i], opérateur ~. Existence d'une relation d'ordre total sur char. Immuabilité des chaînes.

#### Types structurés

- n-uplets; non-nécessité d'un match pour récupérer les valeurs d'un n-uplet.
- Listes : type 'a list, constructeurs [] et ::, notation [x; y; z]; opérateur @ (y compris sa complexité); List.length. Motifs de filtrage associés.
- Tableaux : type 'a array, notations [|...|], t. (i), t. (i) <- v; fonctions length, make, et copy (y compris le caractère superficiel de cette copie) du module Array.
- Type 'a option.
- Déclaration de type, y compris polymorphe.
- Types énumérés (ou sommes, ou unions), récursifs ou non; les constructeurs commencent par une majuscule, contrairement aux identifiants. Motifs de filtrage associés.
- Filtrage : match e with p0 -> v0 | p1 -> v1 ...; les motifs ne doivent pas comporter de variable utilisée antérieurement ni deux fois la même variable; motifs plus ou moins généraux, notation _, importance de l'ordre des motifs quand ils ont des instances communes.

#### Programmation impérative

- Absence d'instruction; la programmation impérative est mise en œuvre par des expressions impures; unit, ().
- Références : type 'a ref, notations ref, !, :=. Les références doivent être utilisées à bon escient.
- Séquence ;. La séquence intervient entre deux expressions.
- Boucle while c do b done; boucle for v = d to f do b done.

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
23/24

# Divers

- Usage de begin ... end.
- print_int, print_float, print_string, read_int, read_float, read_line.
- Exceptions : levée et filtrage d'exceptions existantes avec raise, try ... with ...; dans les cas irrattrapables, on peut utiliser failwith.
- Utilisation d'un module : notation M.f. Les noms des modules commencent par une majuscule.
- Syntaxe des commentaires, à l'exclusion de la nécessité d'équilibrer les délimiteurs dans un commentaire.

## B.2 Éléments techniques devant être reconnus et utilisables après rappel

Les éléments suivants du langage OCaml doivent pouvoir être utilisés par les étudiants pour écrire des programmes dès lors qu'ils ont fait l'objet d'un rappel et que la documentation correspondante est fournie.

# Traits divers

- Types de base : opérateur mod avec opérandes de signes quelconques, opérateur **.
- Types enregistrements mutables ou non, notation {c₀ : t₀; c₁ : t₁; ...}, {c₀ : t₀; mutable c₁ : t₁; ...}; leurs valeurs, notations {c₀ = v₀; c₁ = v₁; ...}, e.c, e.c <- v.
- Fonctions de conversion entre types de base.
- Listes : fonctions mem, exists, for_all, filter, map, iter du module List.
- Tableaux : fonctions make_matrix, init, mem, exists, for_all, map et iter du module Array.
- Types mutuellement récursifs.
- Filtrage : plusieurs motifs peuvent être rassemblés s'ils comportent exactement les mêmes variables. Notation function p₀ -> v₀ | p₁ -> v₁ ...
- Boucle for v = f downto d do b done.
- Piles et files mutables : fonctions create, is_empty, push et pop des modules Queue et Stack ainsi que l'exception Empty.
- Dictionnaires mutables réalisés par tables de hachage sans liaison multiple ni randomisation par le module Hashtbl : fonctions create, add, remove, mem, find (y compris levée de Not_found), find_opt, iter.
- Sys.argv.
- Utilisation de ocamlc ou ocamlopt pour compiler un fichier dépendant uniquement de la bibliothèque standard.

# Gestions des ressources de la machine

- Gestion de fichiers : fonctions open_in, open_out, close_in, close_out, input_line, output_string.
- Fils d'exécution : recours au module Thread, fonctions Thread.create, Thread.join.
- Mutex : recours au module Mutex, fonctions Mutex.create, Mutex.lock, Mutex.unlock.

© Ministère de l'enseignement supérieur, de la recherche et de l'innovation, 2021
https://www.enseignementsup-recherche.gouv.fr

Informatique — Filière MPI
24/24
