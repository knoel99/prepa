# Corrigés : brut et guidé

Doctrine éditoriale des deux corrigés publiés pour chaque épreuve, et contrat de fichiers entre la
production (sessions Claude Code) et la plateforme (ingestion Django + front Next.js).

## Pourquoi deux corrigés

Les éditeurs d'annales de référence séparent ce dont le candidat a besoin selon le moment où il
travaille un sujet :

- **Corrigés « secs »** : les éléments de correction de l'UPS/UPSTI, les solutions des épreuves
  corrigées Ellipses. Ils donnent les réponses complètes dans la numérotation du sujet, sans discours.
  On les utilise pour **vérifier** une réponse ou corriger une copie.
- **Corrigés « commentés »** : la collection *Annales des concours* (H&K) en est le modèle. Chaque
  sujet s'ouvre sur une **présentation** (thèmes, parties, difficulté, notions mobilisées), suivie
  d'**indications par question**, rangées par partie et formulées comme des pistes (« Appliquer le
  théorème de Gauss à… », « Penser à une invariance par translation… »), puis du **corrigé** enrichi
  de **remarques** méthodologiques. Le mode d'emploi recommandé est : chercher seul, lire
  l'indication en cas de blocage, réessayer, et seulement ensuite lire la solution.

Ce découpage rejoint la littérature sur les **exemples travaillés** : les solutions rédigées sont
efficaces quand on introduit une méthode, puis il faut **retirer progressivement l'aide** (*fading*)
pour que l'élève porte lui-même le raisonnement. Donner des indications avant la réponse limite la
dépendance au corrigé.

Choix retenus :

| | Corrigé brut | Corrigé guidé |
|---|---|---|
| Usage | vérifier, s'autocorriger | apprendre, débloquer, progresser |
| Équivalent | éléments de correction UPS | *Annales des concours* H&K |
| Contenu | réponses complètes, rien d'autre | présentation, indications graduées, solution, méthode, pièges, bilan |
| Longueur | ≈ une excellente copie | ≈ 1,5 à 2 × le brut |

## Corrigé brut — règles

1. **Toutes les questions**, dans l'ordre et la **numérotation exacte du sujet** (titres de partie
   compris). Aucune question sautée : si une question est infaisable ou mal posée, on le dit et on
   explique pourquoi.
2. Rédaction de **très bonne copie** : chaque affirmation est justifiée au niveau attendu, sans
   digression ni pédagogie. Les **résultats finaux** sont mis en évidence (formule encadrée en
   `$$\boxed{…}$$` ou phrase-conclusion en gras).
3. **Outils au programme** de la filière (programme 2021) exclusivement. Si un résultat hors
   programme raccourcirait la preuve, on ne l'utilise pas.
4. **Applications numériques** : expression littérale d'abord, puis valeur avec unité et un nombre
   de chiffres significatifs cohérent avec les données.
5. **Informatique** : code dans le langage imposé par le sujet (Python, OCaml, SQL), en blocs
   ` ```python ` / ` ```ocaml ` / ` ```sql `, avec la complexité quand elle est demandée.
6. **Épreuves littéraires et de langues** (français, philosophie, rédaction, langue vivante,
   humanités) : une **proposition complète** (dissertation, résumé, synthèse, version, essai)
   respectant les contraintes de l'épreuve (nombre de mots, plan, langue), précédée d'une ligne
   annonçant la problématique. Pas de méta-commentaire dans le brut.
7. Zéro bloc d'encadré pédagogique (`[!INDICATION]` etc.) dans le brut.

## Corrigé guidé — structure imposée

```
# <Concours> <Filière> — <Matière> <Année> · Corrigé guidé

## Présentation du sujet
   (thèmes, découpage en parties et ce que fait chacune, notions du programme mobilisées,
    difficulté et longueur, questions abordables à ne pas laisser passer, gestion du temps)

## Partie I — <titre du sujet>
   (1–3 phrases : où va la partie, quels outils)

### Question 1
> [!INDICATION]
> Piste générale : ce qu'il faut reconnaître.

> [!INDICATION]
> Idée-clé plus précise (ne donne pas le résultat).

#### Solution
   (solution rédigée complète — même exigence que le brut, éventuellement plus détaillée)

> [!METHODE]
> Le réflexe réutilisable que la question illustre.

> [!PIEGE]
> L'erreur fréquente ou la confusion classique.

> [!JURY]
> Ce que le jury attend en rédaction (seulement si c'est fondé, voir plus bas).

### Question 2
…

## Bilan
   (méthodes à retenir, prérequis à revoir, questions classiques transposables à d'autres sujets)
```

Règles :

- **Indications graduées** : 1 à 3 par question, de la plus vague à la plus précise. Une indication
  **ne contient jamais le résultat** : elle oriente (théorème, invariance, changement de variable,
  structure de preuve). Pour une question immédiate, une indication courte suffit.
- `[!METHODE]`, `[!PIEGE]` et `[!JURY]` **ne sont pas systématiques** : on ne les met que s'ils
  apportent quelque chose. Il faut viser la densité d'H&K, pas le remplissage.
- **Pas de fausse citation du jury.** Un bloc `[!JURY]` s'appuie sur le rapport du jury de la
  même épreuve : celui de la session quand il est paru (« rapport 2026 »), sinon le plus récent
  d'une session antérieure (« rapport 2025 »), ou sur des exigences générales de rédaction
  formulées sans guillemets ni attribution. Une citation entre guillemets reproduit le rapport mot
  pour mot. On n'invente jamais une phrase de rapport.
- Épreuves littéraires et de langues : la présentation analyse les textes et le thème. Les
  « questions » sont les étapes du travail (comprendre le sujet, problématiser, construire le plan,
  rédiger l'introduction…), chacune avec ses indications, puis le devoir complet en solution.

## Épreuves rédactionnelles : dissertation et synthèse

Dissertations (culture générale, ESH, HGGMC) et synthèses (note de synthèse, étude et synthèse
de textes, contraction) n'ont pas de questions numérotées : le gabarit à questions ci-dessus ne
s'applique pas. Les épreuves littéraires mixtes des écoles d'ingénieurs (français-philosophie,
rédaction, langues) gardent la règle « épreuves littéraires » du gabarit à questions. La grille
de notation est dans `docs/BAREME-DISSERTATION.md`.

### Choix : un second gabarit de `corrige_guide`, pas une nouvelle nature

Une épreuve rédactionnelle publie, comme les autres, un **brut** et un **guidé** :

- le **brut** est la copie rédigée complète, celle d'un excellent candidat ;
- le **guidé** est le plan commenté : analyse du sujet, problématique, plan détaillé,
  références, pièges, avec indications repliées et solutions.

Aucune nature n'est ajoutée à `GeneratedCopy.nature`. Le contrat de fichiers
(`corrige-{brut,guide}_<slug>.md`, `corrige_<slug>.meta.json`), les clés R2
(`corriges/<slug>/{brut,guide}.md`), `sync_catalog_from_r2.creer_corriges_absents`, l'ingestion,
la bascule **Brut | Guidé**, l'export PDF et l'outil MCP `lire_corrige` servent tels quels. Une
nature `corrige_plan` aurait demandé une migration, une clé R2, une troisième ligne par méta,
un troisième mode d'onglet et de MCP, et un cas de plus partout où l'on suppose deux corrigés :
plus de risque de régression, pour un contenu que le guidé sait déjà porter (indications
repliées, `#### Solution`, encadrés).

### Détection

`bellecopie.redaction.genre_epreuve(matiere)` lit le libellé (ou le code) de la matière dans une
table locale : code exact (`esh`, `hggmc`, `hgg`, `culture-generale`, `cg`, `synthese`,
`note de synthese`, `management`) ou suite de mots (« culture générale », « économie,
sociologie et histoire », « histoire, géographie et géopolitique », « géopolitique », « note de
synthèse », « étude de synthèse », « synthèse de textes », « synthèse de documents »,
« contraction de texte », « résumé de texte », « management », « sciences de gestion »).

| Genre | Exemples | Gabarit du corrigé | Prompt public |
|---|---|---|---|
| `dissertation` | Culture générale, ESH, HGGMC | rédactionnel | sans numérotation |
| `synthese` | Synthèse de textes, note de synthèse, résumé de texte | rédactionnel (variante synthèse) | sans numérotation, dossier en entier |
| `etude_de_cas` | Management et sciences de gestion | à questions (dossiers numérotés) | numérotation du sujet, annexes en entier |
| aucun | tout le reste, dont français, philosophie, langues | à questions | inchangé |

### Corrigé brut — copie rédigée

1. **Une copie complète**, celle qu'un excellent candidat rendrait dans le temps imparti.
   Dissertation : introduction (amorce, définition des termes, bornes du sujet, problématique,
   annonce du plan), développement en deux ou trois parties, conclusion qui répond à la
   problématique. Synthèse : une confrontation problématisée de tous les documents, en
   paragraphes.
2. **Ni titre ni numérotation apparente** dans le corps (pas de `##`, pas de « I. », « 1) ») :
   le plan se lit dans l'annonce et les transitions. Une ligne `* * *` (ligne vide avant et
   après) sépare l'introduction, les parties et la conclusion.
3. Après la signature, une ligne `**Problématique** : …` annonce la question à laquelle
   répond la copie.
4. **Références exactes** : auteur, titre et date justes. Aucune référence, aucune citation ni
   aucune donnée inventée. Une citation entre guillemets est exacte mot pour mot ; sinon, on
   paraphrase sans guillemets.
5. **Exemples précis**, datés et localisés, et exploités : chaque exemple sert un argument,
   aucun n'est seulement cité.
6. **Respect des consignes** de l'épreuve : longueur, forme imposée. Synthèse : aucune
   appréciation personnelle ni connaissance extérieure au dossier, chaque auteur nommé, nombre
   de mots dans la limite et indiqué en dernière ligne, `*(N mots)*`.
7. **Le dossier documentaire fait partie du sujet** quand il y en a un (textes d'une synthèse,
   documents d'une dissertation d'HGGMC, annexes) : il est lu et exploité en entier. Dans une
   dissertation, les documents aident le raisonnement sans en être l'objet : pas de paraphrase.
8. Zéro bloc d'encadré pédagogique (`[!INDICATION]` etc.) dans le brut.

### Corrigé guidé — gabarit dissertation

```
# <Concours> <Filière> — <Matière> <Année> · Corrigé guidé

## Présentation du sujet
   (nature de l'épreuve et consignes : durée, longueur, documents fournis ; place du sujet dans
    le programme ou le thème de l'année ; difficulté ; gestion du temps)

## Analyse du sujet
> [!INDICATION]
> Ce qu'il faut interroger dans l'énoncé (un mot, une forme, un présupposé).

#### Solution
   (chaque terme défini et discuté, bornes spatiales, temporelles et disciplinaires,
    présupposés, sens de la forme du sujet, ce qui est hors sujet)

## Problématique
> [!INDICATION]
> La tension à faire apparaître.

#### Solution
   (la problématique retenue, pourquoi elle met le sujet en tension, une variante acceptable)

## Plan détaillé
   (1 à 3 phrases : la logique du plan, et pourquoi ce plan plutôt qu'un plan chronologique
    ou thématique)

### Partie I — <idée directrice>
> [!INDICATION]
> Ce que la partie doit établir.

#### Solution
   - **I.1 — <sous-partie>** : argument ; références ; exemples.
   - **I.2 — <sous-partie>** : …
   - *Transition* : …

### Partie II — <idée directrice>
…

## Références et exemples
   (tableau : référence ou exemple, ce qu'il apporte, où il sert dans le plan)

## Introduction et conclusion rédigées
#### Solution
   (facultatif : l'introduction et la conclusion complètes, telles qu'au brut)

## Pièges à éviter
> [!PIEGE]
> Le hors-sujet, le plan ou la référence mal employée qui guette ce sujet.

> [!JURY]
> Ce que le jury attend ou sanctionne (seulement si c'est fondé).

## Bilan
   (méthode à retenir, notions et références à revoir, sujets voisins)
```

### Corrigé guidé — gabarit synthèse

```
# <Concours> <Filière> — <Matière> <Année> · Corrigé guidé

## Présentation du sujet
   (consignes : nombre de mots et tolérance, durée, nombre de documents ; enjeu commun du dossier)

## Analyse du dossier
### Document 1 — <auteur, titre, date>
> [!INDICATION]
> Ce qu'il faut repérer dans ce document.

#### Solution
   (thèse, mouvement de l'argumentation, notions-clés, ton et genre, contexte)

### Document 2 — <auteur, titre, date>
…

## Problématique
> [!INDICATION]
> La question à laquelle les documents répondent différemment.

#### Solution
   (la problématique retenue et pourquoi elle couvre tout le dossier)

## Plan détaillé
   (tableau de confrontation : chaque question de la synthèse, la position de chaque auteur,
    convergences et divergences)

### Partie I — <question de la partie>
> [!INDICATION]
> Les documents à faire dialoguer ici.

#### Solution
   (ce que dit chaque auteur sur cette question, comment les rapprocher ou les opposer)

### Partie II — <question de la partie>
…

## Pièges à éviter
> [!PIEGE]
> La juxtaposition, l'avis personnel, le contresens sur un auteur.

## Bilan
   (méthode de la synthèse, gestion du nombre de mots)
```

### Règles du guidé rédactionnel

- **Deux ou trois parties** (`### Partie I — …`), chacune avec 1 à 3 indications graduées puis
  sa `#### Solution`. Une indication **ne donne jamais la réponse** : elle oriente (un terme à
  interroger, une tension, un auteur à convoquer), elle ne livre ni la problématique ni le plan.
- Les sous-parties d'une solution sont des **puces en gras** (`- **I.1 — …**`), pas des titres :
  un titre fermerait la solution repliée.
- Le plan est **un plan possible**, pas un corrigé type : la présentation le dit, et la
  problématique peut citer une variante.
- **Références vérifiables uniquement** : auteur, titre et date exacts. Un auteur dont on n'est
  pas sûr n'est pas cité. Une citation entre guillemets est exacte mot pour mot.
- `[!PIEGE]` et `[!JURY]` suivent les règles du gabarit à questions : pas de fausse citation
  du jury, qui s'appuie sur le rapport de la même épreuve (session courante ou antérieure).
- **Synthèse** : aucune référence extérieure au dossier, ni dans le plan ni dans le brut ;
  les sections « Références et exemples » et « Introduction et conclusion rédigées » n'y
  figurent pas.

### Résumé de texte (contraction)

Le résumé de texte (BCE ECT « Résumé de texte (ICN-ISC) », ECRICOME ECG « Résumé de texte ») et la
contraction suivent le **gabarit synthèse** : même contrainte de longueur en mots (`*(N mots)*` en
dernière ligne du brut, `consignes.mots` et tolérance dans la méta), même absence d'avis personnel
et de connaissance extérieure. Pas de genre dédié : la seule différence est un dossier d'**un seul
texte**, que le gabarit porte déjà.

- **Brut** : le résumé lui-même, qui suit l'ordre et le mouvement du texte, reformulé sans citation,
  à la place de l'auteur (pas de « l'auteur dit »). La ligne `**Problématique** : …` énonce la
  question à laquelle le texte répond.
- **Guidé** : « Analyse du dossier » n'a qu'un `### Document 1 — <auteur, titre, date>` ; les
  `### Partie` sont les deux ou trois **mouvements du texte** ; le « Plan détaillé » montre le
  découpage du texte et le nombre de mots visé par mouvement.
- Si le sujet ajoute une question de discussion ou d'argumentation après le résumé, elle est
  traitée à la suite du résumé, dans le brut comme dans le guidé (après la dernière partie).

### Décompte des mots (synthèse et résumé)

Le `*(N mots)*` du brut suit la convention de `benchmark.grader.compter_mots` (gabarit
`synthese`), celle des jurys BCE et ECRICOME :

- un mot est une suite de lettres ou de chiffres ; **l'apostrophe coupe** (« l'homme » = 2,
  « aujourd'hui » = 2), le trait d'union ne coupe pas (« peut-être » = 1) ; un nombre ou une date
  compte pour un mot ; chaque nom d'auteur du dossier compte pour un mot, prénom compris
  (rapport BCE 2025) ;
- toujours hors décompte : le titre `#`, l'avertissement et la signature, les séparateurs `* * *`, l'annonce
  `*(N mots)*` et les **repères de décompte** que pose le candidat : `//`, `// (100)`, ou un
  cumul seul `(50)` (multiple de 50 inférieur à 1 000, pour ne pas effacer une date entre
  parenthèses) ;
- **synthèse de textes** : la question de la ligne `**Problématique** : …` compte, sans son
  libellé : c'est la question initiale, que le jury compte (rapport BCE 2025) ;
- **résumé de texte** (`redaction.est_resume`) : il n'a pas de question initiale ; la ligne
  `**Problématique**` est hors décompte, comme le **titre** éventuel, reconnu seulement s'il est
  la première ligne du corps entièrement en gras (`**Le mur, de l'enclos à l'œuvre peinte**`) :
  le sujet ECRICOME exclut le titre du compte.

Les sept corrigés de synthèse et de résumé BCE/ECRICOME 2025–2026 annoncent exactement le nombre
ainsi compté (noms d'auteurs fournis pour les synthèses).

### Méta et contrôle

- La méta porte `"gabarit": "dissertation"` ou `"gabarit": "synthese"` (absent : gabarit à
  questions) et `"questions": 0`. Zéro et non un : `questions` reste le nombre de questions
  numérotées du sujet, et le contrôle du nombre de `#### Solution` n'a pas d'objet ici.
- Synthèse : `"consignes": {"mots": 300, "tolerance": 0.1}` quand le sujet fixe une longueur.
- `scripts/verifier_corriges.py` refuse : un gabarit inconnu ; `questions` différent de 0 ; une
  matière rédactionnelle sans le bon `gabarit`, ou l'inverse ; un titre `##` (ou plus profond)
  dans le brut ; une section obligatoire absente du guidé (`Présentation du sujet`, `Analyse du
  sujet` ou `Analyse du dossier`, `Problématique`, `Plan détaillé`, `Bilan`, plus `Références et
  exemples` pour une dissertation) ; moins de deux `### Partie` ; une synthèse sans `*(N mots)*`
  ou hors de la tolérance de `consignes`. Il alerte au-delà de trois parties, sans ligne
  `**Problématique**` dans le brut, et sans `[!PIEGE]` ni `[!JURY]` dans le guidé.

### Fichiers à produire pour une épreuve rédactionnelle

Les mêmes que pour toute épreuve (contrat de fichiers plus bas), en général sans figure :
`corrige-brut_<slug>.md` (la copie rédigée), `corrige-guide_<slug>.md` (le plan commenté,
gabarit dissertation ou synthèse), `revue_<slug>.md` (relecture de la copie IA source :
contresens, hors-sujet, références fausses ou inventées, consignes non respectées) et
`corrige_<slug>.meta.json` avec `gabarit` et `"questions": 0`.

### Dissertations à sujets au choix

Une session reste une seule épreuve et conserve son slug. Lorsque l'énoncé demande de
choisir un sujet parmi plusieurs, le corrigé peut proposer une copie modèle **pour chaque
option**, sans laisser croire que le candidat doit toutes les traiter. La méta porte
`gabarit: "dissertation"`, `questions: 0` et
`sujets_au_choix: [{"numero": 1, "intitule": "…"}, {"numero": 2, "intitule": "…"}]`.
`numero` indique la position. Si le sujet emploie des lettres, conserver son repère officiel,
par exemple `{"numero": 1, "repere": "A", "intitule": "…"}`, avec un titre `## Sujet A — …`.
Les repères doivent être distincts ; la lettre n'est jamais renumérotée silencieusement.

Après le titre, l'avertissement et la signature communs, le brut sépare les copies par `## Sujet 1 — …`,
`## Sujet 2 — …`, dans l'ordre officiel. Chaque copie reste intégralement rédigée, sans
sous-titres. Le guidé emploie les mêmes titres de sujets ; **chacun** contient toutes les
sections du gabarit dissertation décalées d'un niveau (`### Analyse du sujet`,
`### Plan détaillé`, `#### Partie I`, `##### Solution`, etc.). Les sections et le plan d'une
option ne compensent jamais une option manquante. Le vérificateur contrôle chaque option
séparément. Les intitulés et le nombre d'options doivent être confrontés à la source officielle.

## Format technique (commun aux deux)

- **Markdown + maths KaTeX** : `$…$` en ligne, `$$…$$` en bloc. Environnements KaTeX uniquement
  (`aligned`, `cases`, `pmatrix`, `array`, `\boxed`, `\underbrace`…). Pas de `\begin{align}` nu, de
  `\newcommand`, de TikZ ni de paquet LaTeX.
- **Formules aérées** : une seule relation par ligne. Un calcul en plusieurs étapes va dans un bloc
  `$$\begin{aligned} … \end{aligned}$$`, une étape par ligne (`\\`), et non dans une suite de
  `=` ou de `$…$` sur une même ligne. Pas plus de trois formules en ligne par phrase, et des
  paragraphes courts : au-delà, on passe en bloc ou on coupe la phrase. On n'enchaîne pas plusieurs
  égalités dans un même bloc avec `\quad` ou une virgule.
- **Figures** : un schéma indispensable est un **SVG autonome** (section « Figures » ci-dessous). À
  défaut, il est décrit en texte précis, en tableau Markdown ou en bloc ` ```text `. Le site ne rend
  pas TikZ.
- Encadrés = **alertes de style GitHub** (`> [!INDICATION]`, `> [!METHODE]`, `> [!PIEGE]`,
  `> [!JURY]`). Le texte reste lisible tel quel en vue Source, et le front les met en forme (voir
  plus bas).
- Une première ligne de titre `# …`, puis une ligne d'avertissement en italique :
  `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` (aucune marque ni nom de
  site dans le contenu publié : `tests/engine/test_sans_marque.py`)
- **Signature** : sous la mention non officielle, écrire sur une ligne le rôle puis le modèle,
  l’effort et la vitesse de la session. Exemple fictif de forme : `**Rédaction** · GPT-6.2 Astra Ultra standard`.
  Pour une révision attestée, écrire une seconde ligne, par exemple `**Révision** · GPT-6.2 Sol High ultrafast`.
  Employer les paramètres attestés pour chaque rôle. Une donnée inconnue s’affiche dans sa position :
  `modèle non renseigné`, ` · effort non renseigné`, ` · vitesse non renseignée`.
  Si seule la famille est attestée, écrire `modèle exact non renseigné (famille GPT-6)`.
- Encodage UTF-8, français soigné, sans emoji.

## Contrat de fichiers

Répertoire : `data/generated/corriges/` (ignoré par git : `git add -f` sur les branches de travail).

> **Piège du `.gitignore`.** Le bloc « Repli legacy » du `.gitignore` ignore
> `data/generated/corriges/*.md`, `*.pdf` et `*.json`. Sur une branche `donnees/*`, les corrigés
> déjà suivis restent versionnés, mais un **nouveau** fichier (nouveau corrigé, `revue-programme_*`,
> `revue_*`, `BILAN-*`) est ignoré **en silence** par `git add` et n'apparaît pas dans
> `git status` (le 2026-11-12, un commit de données a ainsi annoncé des fichiers qu'il ne contenait
> pas). Avant chaque commit de données :
>
> ```bash
> python3 scripts/verifier_corriges.py   # signale les fichiers ignorés (erreur sur donnees/*)
> make donnees-add ARGS=--dry-run         # liste ce qui serait ajouté
> make donnees-add                        # git add -f, jamais .construction/
> ```
Slug canonique = `bellecopie.corpus.index.slug` (ex. `ccinp_mp_maths-1_2026`).

| Fichier | Contenu |
|---|---|
| `corrige-brut_<slug>.md` | corrigé brut |
| `corrige-guide_<slug>.md` | corrigé guidé |
| `revue_<slug>.md` | relecture de la copie IA source : erreurs trouvées (question, nature, gravité), corrections apportées |
| `corrige_<slug>.meta.json` | métadonnées (ci-dessous) |

```json
{
  "horodatage": "2026-11-06T21:00:00",
  "slug": "ccinp_mp_maths-1_2026",
  "epreuve": {"concours": "CCINP", "filiere": "MP", "matiere": "Maths 1", "annee": 2026},
  "modele": {"provider": "claude-code", "model": "<id du modèle de la session>"},
  "contributions": [
    {"phase": "redaction", "modele": null, "famille_modele": "GPT-6", "effort": null,
     "vitesse": null, "perimetre": "Copie source, ensemble de l'épreuve."},
    {"phase": "relecture_corrige", "tour": 1, "modele": "GPT-6.2 Sol", "effort": "high",
     "vitesse": "ultrafast", "perimetre": "Relecture des deux versions."}
  ],
  "source": {"copie": "copie_ccinp_mp_maths-1_2026_claude-code_latex.tex",
             "sujet": ["data/sources/annales/ccinp_mp_maths-1_2026/sujet.pdf"],
             "rapport_reference": null},
  "sorties": {"corrige_brut": "corrige-brut_ccinp_mp_maths-1_2026.md",
              "corrige_guide": "corrige-guide_ccinp_mp_maths-1_2026.md",
              "revue": "revue_ccinp_mp_maths-1_2026.md"},
  "revue": {"erreurs_majeures": 0, "erreurs_mineures": 0, "questions_non_traitees_source": 0},
  "questions": 0
}
```

`epreuve` est **recopié tel quel** depuis le `.meta.json` de la copie source, jamais retapé, pour
garder le même slug que la base. Le champ `questions` donne le nombre de questions du sujet, c'est
aussi le nombre de questions traitées dans chacun des deux corrigés.

### Signature de la rédaction et de la révision

Le journal `contributions[]` décrit les interventions dans l’ordre. Dans une réécriture,
la rédaction se rattache à la session de la copie source ; pour un corrigé original, elle se
rattache à la session qui l’a rédigé. Une relecture d’une figure ou d’une question garde cette
portée dans `perimetre`. Consigner la `phase`, le `tour` lorsqu’il est connu, le `modele`,
l’`effort` et la `vitesse` de la session concernée. Conserver les dates, les indications
de modification, les valeurs brutes et les champs supplémentaires des contributions archivées.
Une capitalisation d’affichage ne modifie pas la forme historique d’une valeur en JSON.

Le journal public du 18 novembre 2026 enregistre par exemple `lecture_rapport_jury`,
`redaction`, `retouches`, `relecture_corrige` et `verification_gel`, parfois sur plusieurs
tours. Une retouche de Q17 et le contrôle de gel suivant y sont deux contributions distinctes.
[Exemple historique, Mines-Ponts PC physique 1, 2024](https://github.com/knoel99/corriges-concours/blob/ab1551a1f9ad38880e9a989e2a9bc8448d0a29ad/2024/mines-ponts/mines-ponts_pc_physique-1_2024/meta.json#L18).

Employer le modèle déclaré par la session ou par l’API et l’effort effectivement transmis.
Le niveau de service observé renseigne la vitesse ; une vitesse explicitement archivée dans
le journal de session conserve son sens et sa valeur. Si la seule information attestée est une
famille, consigner `"modele": null, "famille_modele": "GPT-6"`. Un identifiant exact
`gpt-6` réellement fourni par l’API peut figurer dans `modele`. Pour un réglage inconnu,
consigner `null` ; la durée d’exécution ou une configuration par défaut ne permettent pas de
le retrouver.

Si le modèle ou le niveau de service change entre deux continuations de la même copie,
le moteur conserve chaque couple par appel abouti et inscrit les parties correspondantes
dans le périmètre du journal. La date individuelle d’un appel reste nulle quand elle n’a
pas été relevée. Le suffixe daté d’un modèle est conservé à l’affichage.

Le versement place la signature de rédaction et celle des révisions attestées sous la mention
non officielle dans les deux Markdown, puis dans les exports LaTeX et PDF. Les valeurs connues
forment un seul groupe, par exemple `**Rédaction** · GPT-6.2 Astra Ultra standard`.
Exemples d’informations partielles : `**Révision** · GPT-6.2 Sol High · vitesse non renseignée`
et `**Rédaction** · modèle exact non renseigné (famille GPT-6) · effort non renseigné · vitesse non renseignée`.
Les exemples illustrent le format ; les valeurs du journal de l’épreuve déterminent son affichage.

## Figures

Contrat entre les sessions de production (skill `schematic-figure`, prompt
`docs/prompts/figures-lot.md`) et la plateforme.

### Fichiers

| Fichier | Contenu |
|---|---|
| `figures/<slug>/<nom>.svg` | SVG **autonome** publié (sous `data/generated/corriges/`) |
| `figures/<slug>/src/<nom>/…` | sources du dessin (script, PNG de contrôle) : **jamais publiées** |

- `<slug>` est le slug **source**, celui du champ `slug` de la méta, y compris pour une épreuve
  commune (`centrale-supelec_mp-mpi_maths-1_2026`).
- `<nom>` est en kebab-case ASCII : `[a-z0-9]+(-[a-z0-9]+)*`, au plus 80 caractères, extension
  `.svg` en minuscules (`q12-circuit-rlc.svg`). Tout autre nom n'est pas publié.
- La méta gagne `"figures": [{"fichier": "figures/<slug>/<nom>.svg", "question": "12", "legende": "…"}]`,
  une entrée par figure citée, ni plus ni moins.

### Syntaxe dans le brut et le guidé

Chaque figure est un **paragraphe seul** (ligne vide avant et après), chemin relatif à
`data/generated/corriges/` :

```markdown
![Figure 3 — Circuit RLC série en régime sinusoïdal forcé](figures/ccinp_mp_physique_2026/q12-circuit-rlc.svg)
```

- Le texte entre crochets est à la fois l'`alt` (accessibilité) et la **légende** affichée sous la
  figure : « Figure N — … », en **texte simple** (pas de `$…$` : il ne serait pas rendu).
  Unicode autorisé (`v₁`, `θ`, `→`).
- Dans le guidé, la figure se place là où elle sert : dans une `#### Solution` (elle est repliée
  avec la solution) ou dans une indication (repliée avec elle). Le même SVG peut servir au brut et
  au guidé.
- Une image au milieu d'une phrase reste une petite image en ligne : à éviter.

### Interdits

`scripts/verifier_corriges.py` les refuse (erreur bloquante) :

- `<svg>` ou `<img>` écrits en HTML dans le Markdown : le site neutralise le HTML brut et
  l'afficherait **comme du texte** ;
- image `data:` (vidée au rendu), chemin absolu (`/…`), URL externe (`https://…`), chemin vers un
  autre slug ou vers `src/`, fichier absent ;
- figure citée mais absente de `meta.figures`, ou déclarée mais jamais citée ;
- dans le SVG : `<script>`, `<foreignObject>`, attribut `on…=`, `javascript:`, et toute
  référence externe (`href`, `xlink:href`, `src` ou `url(…)` qui n'est ni `#ancre` ni `data:`).

Au-delà de **400 Ko**, le contrôle alerte (le serveur refuse au-delà de 2 Mo).

### Polices et formules (skill `schematic-figure`)

Un SVG affiché par `<img>` est isolé : le navigateur n'y charge **aucune ressource externe**, ni
police, ni image, même de la même origine. Constat sur le skill (`foundation/tools/render.mjs`,
lu le 2026-11-06) :

- les étiquettes sont des `<text>` vivants. Familles par défaut : `Arial, Helvetica, sans-serif`
  (texte), `Cambria, "Times New Roman", serif` (maths) ; en mode « latex »,
  `'Latin Modern Roman', 'Latin Modern Math'`, déclarées en `@font-face` dans `engine/page.html`,
  **hors** du SVG ;
- l'export SVG sérialise le `<svg>` et n'embarque que les `<image>` (en `data:`). Les polices ne
  sont **ni embarquées ni converties** en tracés. Le PNG et le PDF, eux, sont rendus avec les
  bonnes polices.

Conséquence, vérifiée dans Chromium par la route réelle (`/figures/corriges/…` dans un `<img>`) :
un SVG qui **nomme** Latin Modern, ou qui la déclare par `url('/…otf')`, s'affiche avec une police
de repli (la police externe n'est même pas demandée) ; les positions ayant été calculées sur
Latin Modern, des étiquettes peuvent se chevaucher. Le même SVG avec un `@font-face` en `data:`
s'affiche au pixel près comme la référence. La CSP de la route (`font-src data:`) l'autorise.

Parades, dans l'ordre de préférence :

1. **Polices système** (défaut du skill, sans mode « latex ») : rendu proche du PNG, écarts de
   métrique mineurs. Laisser une marge autour des étiquettes.
2. **Police embarquée et sous-ensemblée** : ajouter dans le `<svg>` un
   `<style>@font-face{font-family:'Latin Modern Roman';src:url(data:font/woff2;base64,…)}</style>`
   restreint aux glyphes utilisés (`pyftsubset … --flavor=woff2 --text=…`). Une police complète
   pèse 100 à 700 Ko : sans sous-ensemble, l'alerte 400 Ko tombe. Attention, `lmroman10-*` ne
   contient pas le grec : les lettres grecques viennent de `latinmodern-math`.
3. **Texte vectorisé** : convertir les `<text>` en `<path>`
   (`inkscape --export-text-to-path --export-plain-svg`). Rendu identique au PNG, plus de
   texte sélectionnable : l'`alt` (légende) porte alors seul l'accessibilité.

## Plateforme

- **Modèle** : `GeneratedCopy.nature` ∈ {`copie`, `corrige_brut`, `corrige_guide`} (défaut `copie`),
  unicité `(epreuve, provider, nature)`. `avec_rapport_jury` reste un indicateur de provenance.
  Une épreuve rédactionnelle n'ajoute aucune nature : son guidé suit le gabarit dissertation
  ou synthèse (section « Épreuves rédactionnelles »), sous les mêmes fichiers et clés.
- **Ingestion** : `ingest_catalog` lit aussi `data/generated/corriges/corrige_*.meta.json` et
  upsert deux lignes (`corrige_brut`, `corrige_guide`) avec `analyse` = contenu de `revue_<slug>.md`.
- **R2** : `sync_docs_to_r2 --canonique` pousse `corriges/<slug>/brut.md`, `corriges/<slug>/guide.md`
  et les figures `corriges/<slug>/figures/<nom>.svg`.
- **Figures** : `ingest_catalog` (et `seed_demo`) réécrit `](figures/<slug>/<nom>.svg)` en
  `](/figures/corriges/<slug>/<nom>.svg)` (`catalog.corriges.reecrire_figures`). Cette URL est
  servie **même origine** par une route Next (`app/figures/corriges/[slug]/[fichier]`) qui relaie
  vers `GET /api/catalog/figures/corriges/<slug>/<nom>.svg` (Django lit la clé R2). Le front met
  chaque figure sur une carte à fond blanc, légende dessous, lien « Ouvrir en grand ».
  `--fiches-par-filiere` rattache un corrigé d'épreuve commune à chaque fiche par filière.
- **Front** : l'onglet **Corrigé IA** propose une bascule **Brut | Guidé**
  (`/epreuves/<slug>?doc=corrige&mode=guide`, `brut` par défaut). En mode guidé, chaque
  `[!INDICATION]` est **repliée** (« Indication 1 », « Indication 2 »…) et chaque `#### Solution`
  aussi (« Voir la solution »), avec un bouton « Tout déplier ». `[!METHODE]`, `[!PIEGE]` et
  `[!JURY]` sont des encadrés stylés et toujours visibles. La vue Source reste le Markdown brut.
  Il n'y a plus d'onglet **Copie IA** : la copie d'origine faisait doublon avec le corrigé
  (`?doc=copie` retombe sur l'onglet Corrigé IA).

## Export LaTeX et PDF

Chaque corrigé publié existe aussi en **LaTeX** et en **PDF**, téléchargeables depuis l'onglet
**Corrigé IA** (liens « PDF » et « Source LaTeX » du mode affiché, Brut ou Guidé).

### Choix : le Markdown reste la source unique

Le `.tex` est **généré** à partir du Markdown, jamais rédigé à part : un LaTeX écrit par un
modèle divergerait du site à la première correction, coûterait 280 rédactions et ajouterait un
risque d'erreur. Toute correction se fait dans le Markdown, **dans le dépôt public
`knoel99/corriges-concours`** (seule source depuis le 2026-11-14, `docs/DEPOT-PUBLIC.md`), puis
la publication régénère. Le `.tex` produit reste lisible et se livre tel quel ; ni `.tex` ni
`.pdf` ne sont versionnés.

Chaîne (`scripts/exporter/` du dépôt public : `pur.py` pour les fonctions pures, `exporter.py`
pour les appels externes ; `python3 scripts/exporter/exporter.py --pdf [<slug> …]`) :

1. **Préparation en Python** (fonctions pures, testées hors ligne) : le titre `# …` passe dans
   l'en-tête du gabarit ; les maths en ligne `$…$` sont relues avec les règles de remark-math
   (celles du site) et réécrites en `\(…\)`, car pandoc refuse `$V = $` ou `S$_\text{N}$2` que
   le site affiche ; une équation chimique écrite d'un bloc dans `\mathrm{A + B = C}` est
   découpée en `\mathrm{A} + \mathrm{B} = \mathrm{C}` (même rendu, mais coupable en fin de ligne).
2. **pandoc** (`markdown+tex_math_single_backslash-raw_tex-raw_html`, `--listings`) avec le
   gabarit `scripts/exporter/ressources/corrige.latex` et le filtre `ressources/corrige.lua` :
   - `> [!INDICATION|METHODE|PIEGE|JURY]` → encadrés `tcolorbox` titrés (« Indication N »,
     « Méthode », « Piège », « Jury »), en niveaux de gris, coupables entre deux pages ;
     indications numérotées par question ;
   - indications et `#### Solution` **visibles** (le PDF s'imprime : rien n'est replié) ;
   - figure `figures/<nom>.svg` → PDF vectoriel (`rsvg-convert -f pdf`, à côté du SVG,
     `figures/<nom>.pdf`), centrée, largeur ≤ `\linewidth`, légende = texte alt (sans
     second numéro) ; `figure[H]` hors encadré, `\captionof*` dans un encadré ;
   - équation hors texte → `\equationajustee{…}` : réduite à la largeur de ligne si elle
     déborde (`\tag` excepté) ;
   - code en ligne en `\texttt` (listings refuse l'Unicode dans `\lstinline`), avec coupures
     après la ponctuation pour les longues chaînes (SMILES) ; blocs de code en `listings`
     (coupure des lignes longues) ;
   - tableaux dont le contenu dépasse la ligne : largeurs de colonnes tirées du contenu.
3. **lualatex** via `latexmk` (Latin Modern, `unicode-math`, babel français, A4). Les glyphes
   absents de Latin Modern (indices Unicode `O₂`, flèches, filets de schémas texte) viennent de
   DejaVu par la table de repli de luaotfload. Les macros propres à KaTeX (`\R`, `\N`, `\dd`,
   `\llbracket`…) sont définies dans le gabarit, **jamais** en éditant les corrigés.
   En-tête : nature, banque · filière · matière · année, « Corrigé rédigé par IA, non officiel »,
   sans marque, nom de site ni URL (métadonnées PDF : `pdfauthor` « Rédigé par IA ») ; pied de
   page `n / N`.

Sorties à côté des Markdown, dans `<année>/<banque>/<slug>/` : `{brut,guide}.{tex,pdf}` et
`figures/<nom>.pdf`, ignorées par git. Le journal de chaque compilation est analysé (pages,
« Missing $ », images manquantes, débordements > 20 pt, erreurs) et résumé par `--bilan`. Les
fichiers de construction restent dans `.construction/`, avec une empreinte SHA-256 par document
(Markdown, figures citées, gabarit, filtre, scripts) : un document inchangé n'est pas recompilé.
La CI du dépôt public compile les épreuves modifiées par chaque PR (`--depuis`).

Outils : `pandoc` ≥ 3, `latexmk` + `lualatex` (`texlive-luatex texlive-latex-extra
texlive-lang-french texlive-science texlive-fonts-recommended`), `rsvg-convert`
(`librsvg2-bin`), polices DejaVu.

### Ce que le pilote a montré

Pilote sur six épreuves (X-ENS MP Maths A, CCINP MP Physique avec figures, X-ENS PC Chimie A,
CCINP MP Informatique, CCINP PSI SI, CCINP Français-philosophie), PDF relus page par page :

- babel-french rend `!` actif : une couleur `black!50` évaluée dans le document (listings,
  encadrés) casse la compilation. Le gabarit n'utilise que des gris **nommés** ;
- `upquote` de listings échoue sous lualatex : retiré ;
- `\lstinline` refuse `→` ou `…` : code en ligne en `\texttt` ;
- l'italique de Latin Modern Mono est trop espacé : commentaires de code en gris droit ;
- le titre du Markdown répète la nature (« · Corrigé guidé ») : retiré du titre, la nature
  est au-dessus ;
- formules chimiques d'un bloc en `\mathrm{…}`, tableaux à colonnes `l` et SMILES en
  `\texttt` débordaient : corrigés par les trois traitements décrits plus haut.

### Publication

- `publication-r2.yml` (prepa) récupère le dépôt public, compile, convertit l'arborescence au
  format plat (`outils/depot-public/vers_publication.py`), puis `sync_docs_to_r2 --canonique`
  envoie `corriges/<slug>/{brut,guide}.{pdf,tex}` à côté du Markdown ; pour une épreuve commune, aussi sous le slug de
  chaque fiche par filière (`slugs_par_filiere`). Les PDF de figures ne partent pas : la
  source LaTeX se compile avec le dossier `figures/` local.
- L'API expose `has_corrige_{brut,guide}_{pdf,tex}` (inventaire du store, comme les autres
  drapeaux de fichiers, sans requête par ligne) ; `GET /api/catalog/documents/corriges/<slug>/
  <mode>.pdf` sert le PDF comme les autres (redirection pré-signée sur R2, flux `inline`
  en local, nom `corrige-<mode>_<slug>.pdf`) ; `.tex` est servi en `text/plain; charset=utf-8`,
  `inline`, `nosniff`.
- Front : dans l'onglet Corrigé IA, boutons « PDF » et « Source LaTeX » à côté de
  « Markdown », pour le mode affiché, seulement s'ils existent
  (captures : `docs/captures/corrige-pdf-{brut,guide}.png`).

### Limites connues

Corpus 2026 (140 épreuves) : **280/280 PDF compilés**, 4 803 pages, 561 figures converties ;
zéro « Missing $ », zéro image ou glyphe manquant, aucun débordement au-delà de 20 pt
(`BILAN-PDF.md` sur la branche de données `corriges-pdf-2026`). Limites :

- **Fautes de la source** : elles ne sont pas réparées par l'export. Une seule en 2026,
  `agro-veto_tb_physique-chimie_2026` (`SO_4^{2-}_{(aq)}`, double indice, que KaTeX refuse
  aussi) : le PDF sort, LaTeX ignore le second indice. La correction passe par le pipeline
  des corrigés, puis on régénère.
- **Tolérances de KaTeX réécrites** (rendu identique, Markdown intact) : `$x $`, `$…$2`,
  `_\mathcal{C}`, `_\mathrm p`, `\mathrm{I_3^-}_{(aq)}`, mots accentués en formule
  (`E_{consommée}` → `\text{consommée}`). Une autre tolérance de KaTeX non prévue sortirait en
  erreur LaTeX dans le bilan : l'ajouter à `ajuster_formule`, pas au corrigé.
- **Équations très longues** : réduites à la largeur de la ligne, donc en plus petit corps ;
  les listes longues en ligne se coupent après les virgules, même à l'intérieur d'un ensemble.
- **Largeurs de tableaux** estimées sur le nombre de caractères (racine carrée), sans
  mesure du rendu : une colonne de formules peut rester un peu étroite.
- **Schémas en texte** (` ```text `) : police à chasse fixe avec repli DejaVu pour les filets ;
  un dessin plus large que la page est coupé à la ligne par listings.
- **Source LaTeX publiée seule** : elle référence `figures/<slug>/<nom>.pdf`, qui ne part pas
  sur R2. Pour recompiler, reprendre la branche de données (ou régénérer les PDF de figures).
- **Durée** : environ 70 minutes pour les 280 documents sur 4 cœurs (latexmk, 2 ou 3 passes).
  `--slug` pour une reprise ciblée, `--bilan-seul` pour refaire le bilan sans recompiler.

Sources : collection *Annales des concours* (H&K), préface et corrigés E3A/Mines PSI 2013 ;
éléments de correction UPSTI ; Education Endowment Foundation, *Improving Mathematics in Key
Stages 2 and 3* (exemples travaillés) ; Sweller et Renkl sur le *fading*.
