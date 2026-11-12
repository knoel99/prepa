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
risque d'erreur. Toute correction se fait dans le Markdown (pipeline des corrigés), puis on
régénère. Le `.tex` produit reste lisible et se livre tel quel.

Chaîne (`src/bellecopie/export/corriges_latex.py`, `bellecopie exporter-corriges`,
`make corriges-pdf`) :

1. **Préparation en Python** (fonctions pures, testées hors ligne) : le titre `# …` passe dans
   l'en-tête du gabarit ; les maths en ligne `$…$` sont relues avec les règles de remark-math
   (celles du site) et réécrites en `\(…\)`, car pandoc refuse `$V = $` ou `S$_\text{N}$2` que
   le site affiche ; une équation chimique écrite d'un bloc dans `\mathrm{A + B = C}` est
   découpée en `\mathrm{A} + \mathrm{B} = \mathrm{C}` (même rendu, mais coupable en fin de ligne).
2. **pandoc** (`markdown+tex_math_single_backslash-raw_tex-raw_html`, `--listings`) avec le
   gabarit `export/ressources/corrige.latex` et le filtre `export/ressources/corrige.lua` :
   - `> [!INDICATION|METHODE|PIEGE|JURY]` → encadrés `tcolorbox` titrés (« Indication N »,
     « Méthode », « Piège », « Jury »), en niveaux de gris, coupables entre deux pages ;
     indications numérotées par question ;
   - indications et `#### Solution` **visibles** (le PDF s'imprime : rien n'est replié) ;
   - figure `figures/<slug>/<nom>.svg` → PDF vectoriel (`rsvg-convert -f pdf`, à côté du SVG,
     `figures/<slug>/<nom>.pdf`), centrée, largeur ≤ `\linewidth`, légende = texte alt (sans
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

Sorties à côté des Markdown : `corrige-{brut,guide}_<slug>.{tex,pdf}` et
`figures/<slug>/<nom>.pdf`. Le journal de chaque compilation est analysé (pages, « Missing $ »,
images manquantes, débordements > 20 pt, erreurs) et résumé dans `BILAN-PDF.md`
(`--bilan`). Les fichiers de construction restent dans `.construction/`.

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

- `sync_docs_to_r2 --canonique` envoie `corriges/<slug>/{brut,guide}.{pdf,tex}` quand les
  exports existent à côté des Markdown ; pour une épreuve commune, aussi sous le slug de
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
