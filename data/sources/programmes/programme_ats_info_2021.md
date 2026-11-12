23 août 2025

JOURNAL OFFICIEL DE LA RÉPUBLICQUE FRANÇAISE

Texte 1 sur 60

# Annexe IV

## Objectifs de formation et programme d'informatique de la classe préparatoire scientifique d'ATS Ingénierie Industrielle

### Objectifs de formation

Le programme d'informatique d'ATS s'inscrit entre deux continuités : en amont avec les programmes de BTS et BUT, en aval avec les enseignements dispensés dans les grandes écoles, et plus généralement les poursuites d'études universitaires. Il a pour objectif la formation de futurs ingénieures et ingénieurs, enseignantes et enseignants, chercheuses et chercheurs et, avant tout, des personnes informées, capables de gouverner leur vie professionnelle et citoyenne nourrie par les pratiques de la démarche scientifique, en pleine connaissance et maîtrise des techniques et des enjeux de l'informatique.

**Organisation du Programme** L'enseignement d'informatique en classe d'ATS s'effectue exclusivement à travers des séances de manipulation individuelle sur ordinateur, éventuellement complétées par des évaluations. À ce titre, le programme d'informatique présente des notions qui permettent d'allier les concepts fondamentaux et leur bonne appropriation.

**Sur le langage et les partis pris par le programme** L'enseignement repose sur le langage de programmation Python. Une annexe liste les éléments exigibles des étudiants ainsi que ceux pouvant être attendus avec documentation. L'apprentissage du langage Python vise à instaurer une bonne discipline de programmation en se concentrant sur un fragment du langage.

Le programme impose des choix de présentation et de notation privilégiant la bonne maîtrise d'un socle restreint de notions.

**Mode d'emploi** Le programme est structuré en trois parties. La première partie présente les bases de la programmation impérative avec Python et correspond, de manière indicative, à une moitié des séances. La deuxième partie prolonge et approfondit ces notions et la dernière partie présente les bases de l'algorithmique numérique dans l'objectif de renforcer la pratique tout en permettant des liens avec les autres disciplines scientifiques.

L'organisation de la progression relève de la responsabilité pédagogique des enseignants, avec des notions revisitées tout au long de l'année.

### Programme

#### Introduction à la programmation impérative avec Python

*Cette première partie de l'année a pour objectif de donner les bases de la programmation impérative aux élèves. Les algorithmes étudiés permettent de pratiquer cette programmation afin de renforcer cet apprentissage, mais l'analyse théorique de ceux-ci est hors programme.*

[tbl-0.md](tbl-0.md)

23 août 2025

JOURNAL OFFICIEL DE LA RÉPUBLIQUE FRANÇAISE

Texte 1 sur 60

[tbl-1.md](tbl-1.md)

# Approfondissement et exploration

Cette partie du programme permet aux élèves d'approfondir leurs connaissances sans introduire de notions trop éloignées des précédentes.

[tbl-2.md](tbl-2.md)

23 août 2025

JOURNAL OFFICIEL DE LA RÉPUBLICQUE FRANÇAISE

Texte 1 sur 60

[tbl-3.md](tbl-3.md)

## Algorithmique numérique

*L'algorithmique numérique fournit ici des exemples de programmes que les élèves retrouvent soit directement, soit à travers des bibliothèques de calcul, dans les autres disciplines scientifiques. La résolution numérique n'étant pas l'objectif premier, l'efficacité des solutions est moins importante que la pratique raisonnée des notions vues précédemment. À ce titre, l'usage de structures de données autres que celles introduites dans ce programme est à proscrire. En particulier, numpy est hors programme. L'étude de ces algorithmes ne doit pas faire l'objet de développements mathématiques, et se contente d'un point de vue expérimental pour comparer la qualité des solutions.*

[tbl-4.md](tbl-4.md)

23 août 2025

JOURNAL OFFICIEL DE LA RÉPUBLIQUE FRANÇAISE

Texte 1 sur 60

## A Langage Python

Cette annexe liste limitativement les éléments du langage Python (version 3 ou supérieure) dont la connaissance est exigible des étudiants. Aucun concept sous-jacent n'est exigible au titre de la présente annexe.

Aucune connaissance sur un module particulier n'est exigible des étudiants.

Toute utilisation d'autres éléments du langage que ceux que liste cette annexe, ou d'une fonction d'un module, doit obligatoirement être accompagnée de la documentation utile, sans que puisse être attendue une quelconque maîtrise par les étudiants de ces éléments.

### Traits généraux

- Typage dynamique : l'interpréteur détermine le type à la volée lors de l'exécution du code.
- Principe d'indentation.
- Évaluation et affectation.

### Types de base

- Opérations sur les entiers (int) : +, -, *, //, **, % avec des opérandes positives.
- Opérations sur les flottants (float) : +, -, *, /, **.
- Opérations sur les booléens (bool) : not, or, and (et leur caractère paresseux).
- Chaînes de caractères (str) : conversion vers un entier ou un flottant.
- Comparaisons : ==, !=, <, >, <=, >=.

### Listes

- Création explicite de listes finies $[e_1, \dots, e_n]$.
- Création par append successifs.
- Fonction len, accès par indice positif valide.

### Structures de contrôle

- Instruction d'affectation avec =.
- Instruction conditionnelle : if, elif, else.
- Boucle while (sans else). return dans un corps de boucle.
- Boucle for (sans else) et itération sur range (debut, arrêt), une liste.
- Définition d'une fonction def $f(p_1, \dots, p_n)$, return.

### Divers

- Introduction d'un commentaire avec #.
- Utilisation simple de print pour afficher une ou plusieurs expressions, sans paramètre optionnel.
- Importation de modules avec
  import module, import module as alias, from module import f, g, ...
- Assertion : assert (sans message d'erreur).
