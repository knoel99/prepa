![LOGO]

# Programmes des classes préparatoires aux Grandes Ecoles

**Filière : scientifique**

**Voie : Mathématiques, physique et sciences de l'ingénieur (MPSI) – Mathématiques et physique (MP)**

**Discipline : Option Informatique**

**Première et seconde années**

© Ministère de l'enseignement supérieur et de la recherche, 2013
http://www.enseignementsup-recherche.gouv.fr

1

# Option informatique

## Objectifs de formation

L'enseignement de l'informatique en classes préparatoires MPSI, MP ou MP* a pour objectif la formation de futurs chercheurs et ingénieurs. L'informatique est un secteur marqué à la fois par une forte croissance de la recherche et développement mais aussi par une obsolescence rapide des technologies.

C'est pourquoi ce programme met l'accent sur les méthodes générales et l'ingénierie logicielle qui seront utilisées dans une démarche de résolution de problème. Cette formation doit permettre de développer les compétences suivantes :

- analyser et modéliser un problème, une situation, en lien avec les autres disciplines scientifiques ;
- concevoir une solution modulaire, utilisant les méthodes de programmation et les structures de données appropriées ;
- traduire un algorithme dans un langage de programmation ;
- spécifier rigoureusement les modules ou fonctions ;
- développer des processus d'évaluation, de contrôle et de validation ;
- communiquer à l'écrit ou à l'oral, une problématique, une solution.

Le programme se veut ambitieux, cohérent, sans toutefois aborder des concepts trop difficiles, et en restant dans un cadre pratique. Les étudiants doivent mettre en œuvre les outils conceptuels étudiés, en programmant dans un langage de programmation, sous la forme de programmes clairs, courts et précis.

Une note de service précisera la liste des langages recommandés.

La virtuosité dans l'écriture de programmes ou une connaissance exhaustive des bibliothèques de programmation ne sont pas des objectifs de la formation.

© Ministère de l'enseignement supérieur et de la recherche, 2013
http://www.enseignementsup-recherche.gouv.fr

2

# Programme de première année

## Méthodes de programmation

On présente la méthode d'analyse descendante (par raffinements successifs). Même si on ne prouve pas systématiquement tous les algorithmes, il faut dégager l'idée qu'un algorithme doit se prouver.

On étudie la complexité des algorithmes du programme ainsi que le lien entre complexité et structures de données : on présente des exemples de complexité logarithmique, linéaire, quadratique, polynomiale, exponentielle, en ne s'attachant qu'à l'étude du cas le pire. On s'intéresse également aux questions d'occupation de la mémoire. Les récurrences usuelles : T(n)=T(n-1)+a n, T(n)=a T(n/2)+b, ou T(n)=2 T(n/2)+f(n) seront introduites au fur et à mesure de l'étude de la complexité des différents algorithmes rencontrés.

On s'attache à obtenir des étudiants une documentation aussi complète que possible de leurs algorithmes (condition d'entrée, de sortie, invariants dans les boucles ou les appels récursifs). Toutes ces notions sont dégagées à partir des algorithmes étudiés sans aucune théorie générale sur les prédicats ou les invariants de boucles.

### Itération

Boucles conditionnelles et boucles inconditionnelles.

### Récursivité

On mettra l'accent sur la gestion au niveau de la machine, en terme d'occupation mémoire, de pile d'exécution, et de temps de calcul, en évoquant les questions de sauvegarde et restauration du contexte.

On évitera de se limiter à des exemples informatiquement peu pertinents (factorielle, suite de Fibonacci...).

Toute théorie générale de la dérécursification est hors programme.

[tbl-0.md](tbl-0.md)

### Diviser pour régner

L'objectif poursuivi ici est de parvenir à ce que les étudiants puissent par eux-mêmes, dans une situation donnée, mettre en œuvre la stratégie « diviser pour régner ».

[tbl-1.md](tbl-1.md)

© Ministère de l'enseignement supérieur et de la recherche, 2013
http://www.enseignementsup-recherche.gouv.fr

3

[tbl-2.md](tbl-2.md)

### **Programmation dynamique**

On attend des étudiants qu'ils sachent reconnaître, dans les cas simples, les situations où la programmation dynamique peut être utilisée, puis qu'ils l'utilisent effectivement, de façon autonome. Les cas plus complexes seront guidés.

On utilise la programmation dynamique dans différents algorithmes du programme des deux années (par exemple, l'algorithme de Floyd-Warshall sur les graphes).

[tbl-3.md](tbl-3.md)

### **Structures de données et algorithmes**

Il s'agit de montrer l'intérêt et l'influence des structures de données sur les algorithmes et les méthodes de programmation.

On insiste sur la distinction entre structure de données abstraite (un type muni d'opérations, ou encore : une interface) et une structure de données concrètes (une implémentation). On montre l'intérêt d'une structure de données abstraite en termes de modularité : plusieurs réalisations concrètes sont interchangeables.

On distingue les structures de données persistantes (ou immuables) des impératives (ou modifiables). L'accès à des mémoires de taille toujours croissante permet aujourd'hui de reconsidérer l'intérêt des structures de données persistantes : on peut ainsi par exemple assurer une gestion d'historique d'une base de données, à l'instar de ce que permet Wikipedia.

Les algorithmes sont présentés au tableau, en étudiant, dans la mesure du possible, leur complexité. On limitera les calculs de complexité au cas le pire.

Certains de ces algorithmes font l'objet d'une programmation effective : les programmes correspondants doivent rester clairs, courts et précis.

Aucune connaissance sur les bibliothèques de l'environnement de programmation n'est exigible.

© Ministère de l'enseignement supérieur et de la recherche, 2013
http://www.enseignementsup-recherche.gouv.fr

4

## Structures de données

[tbl-4.md](tbl-4.md)

## Tableaux et listes

[tbl-5.md](tbl-5.md)

## Arbres

[tbl-6.md](tbl-6.md)

© Ministère de l'enseignement supérieur et de la recherche, 2013
http://www.enseignementsup-recherche.gouv.fr

5

# Programme de deuxième année

## Structures de données et algorithmes

### Arbres

Les arbres permettent la réalisation de structures de données : structure persistante de dictionnaire, structure persistante de file de priorité. Ils permettent aussi de représenter des expressions arithmétiques ou des formules logiques.

[tbl-7.md](tbl-7.md)

## Notions de logique

Le but de cette partie est de familiariser progressivement les étudiants avec la différence entre syntaxe et sémantique, à travers l'étude des expressions logiques et arithmétiques. L'étude du calcul des prédicats et les théorèmes généraux de la logique du premier ordre sont hors programme.

### Calcul propositionnel

[tbl-8.md](tbl-8.md)

© Ministère de l'enseignement supérieur et de la recherche, 2013
http://www.enseignementsup-recherche.gouv.fr

6

## Exemples de manipulation formelle de termes et de formules sans quantificateurs

[tbl-9.md](tbl-9.md)

## Graphes

Il s'agit de définir le modèle des graphes, leurs représentations, leurs manipulations, et les algorithmes de parcours les plus fondamentaux.

On s'efforce de mettre en avant des applications importantes et si possible modernes : carte routière, métro, graphe du web, bio-informatique. On précise autant que possible la taille typique de tels graphes.

Une attention toute particulière est portée sur le choix judicieux du mode de représentation en fonction de l'application et du problème considéré.

On étudie en conséquence l'impact de la représentation sur la conception d'un algorithme et sur sa complexité (en temps et en espace).

### Vocabulaire des graphes

[tbl-10.md](tbl-10.md)

### Représentation des graphes

[tbl-11.md](tbl-11.md)

© Ministère de l'enseignement supérieur et de la recherche, 2013
http://www.enseignementsup-recherche.gouv.fr

7

## Algorithmes sur les graphes

[tbl-12.md](tbl-12.md)

## Motifs, automates et expressions

La recherche de motifs est une pratique récurrente dans de nombreux secteurs du numérique : on peut par exemple citer la biotechnologie (et tout particulièrement la recherche de certains facteurs génétiques ou bien de repliements de code) ou encore l'analyse du langage naturel et les bases de données textuelles.

L'objectif est, à partir du problème simple de la recherche de motifs, d'introduire les expressions rationnelles comme formalisme dénotationnel pour spécifier les motifs, et les automates finis comme formalisme opérationnel efficace pour la recherche de motifs.

On souligne l'intérêt de l'approche modulaire qui consiste à spécifier le motif dans un formalisme haut niveau, traduire efficacement ces expressions rationnelles dans le formalisme bas niveau, pour finalement exécuter l'automate déterministe sur le texte afin de trouver toutes les occurrences du motif cherché.

On étudie la complexité dans le cas le pire, en temps et en espace, des algorithmes et on privilégie les algorithmes efficaces pouvant être utilisés en pratique pour la recherche de motifs dans les compilateurs, les traitements de textes...

### Recherche de motifs

On introduit les motifs au moyen d'exemples en dimension 2 (une croix, un chiffre, un flashcode) et en dimension 1 (un code barre, une adresse mail, un identificateur dans un programme).

© Ministère de l'enseignement supérieur et de la recherche, 2013
http://www.enseignementsup-recherche.gouv.fr

8

Un motif définit un ensemble d'objets. Ainsi, les croix dans une image peuvent avoir différentes largeurs, hauteurs, épaisseurs, couleurs...

Dans la suite, on se concentre sur les motifs en dimension 1 qui définissent donc des ensembles de mots.

On insiste sur la nécessité d'avoir un formalisme pour définir les motifs.

Les algorithmes naïfs de recherche d'un motif permettent de faire pressentir la notion d'état.

[tbl-13.md](tbl-13.md)

### Expressions rationnelles

[tbl-14.md](tbl-14.md)

© Ministère de l'enseignement supérieur et de la recherche, 2013
http://www.enseignementsup-recherche.gouv.fr

9

## Automates

[tbl-15.md](tbl-15.md)

© Ministère de l'enseignement supérieur et de la recherche, 2013
http://www.enseignementsup-recherche.gouv.fr

10
