# prepa

Génération de corrigés détaillés de sujets de concours, **ancrés sur les rapports de jury**
et les **programmes officiels**, via l'API Claude (Anthropic).

Le principe : on envoie au modèle le sujet, le rapport de jury de la même épreuve et les
programmes officiels de la filière, et il rédige un corrigé complet qui suit la numérotation
du sujet, n'emploie que des outils au programme, et tient compte des attentes et des erreurs
fréquentes signalées par le jury.

## Corpus X MP (2010-2024)

Quatre épreuves couvertes, **sujets avec URLs vérifiées** pour toutes les années :

| Épreuve | Années (sujets) | Années (rapports) | Source |
|---------|-----------------|-------------------|--------|
| Maths A (XLSR/XLCR) | 2010–2024 | 2010–2024 (hors 2019) | polytechnique.edu / vmaths.fr / ens.psl.eu |
| Maths B (X) | 2010–2024 | 2010–2024 (hors 2011, 2019) | polytechnique.edu / vmaths.fr / ens.psl.eu |
| Physique (XULSR/XULCR) | 2010–2024 | 2011–2024 (hors 2010, 2014, 2019) | polytechnique.edu / ens.psl.eu |
| Informatique A | 2010–2024 | 2010–2024 (hors 2019) | polytechnique.edu / ens.psl.eu |

Voir `INVENTAIRE.md` pour l'état détaillé fichier par fichier.

## Structure

Le projet est découpé en **4 packages fonctionnels** sous `src/prepa/`, plus deux couches
partagées (`llm/`, `prompts/`). Tout ce qui est *importé* vit dans `src/` ; `scripts/` ne
contient que des lanceurs minces.

```
prepa/
├── src/prepa/
│   ├── config.py           # chemins (data/) + millésime + clés (.env)
│   ├── cli.py              # dispatcher : prepa <commande>
│   ├── corpus/             # 1. scraping reproductible + index + millésime → programme
│   ├── conversion/         # 2. PDF → Markdown (OCR Mistral), appelable à la volée
│   ├── generation/         # 3. moteur de production : corrigés ET sujets
│   ├── benchmark/          # 4. mesure : niveaux N0..N3, comparer, evaluer, campagne
│   ├── llm/                # couche d'appel Claude (Opus 4.8 / Fable 5) + sortie structurée
│   └── prompts/            # prompts de correction et de génération
├── data/
│   ├── sources/            # entrées : annales/ (sujets + rapports), programmes/
│   └── generated/          # sorties : corriges/, sujets/, evaluations/, graphiques/
├── docs/                   # doctrine (BAREME.md) et conclusions de campagne
└── scripts/                # lanceurs : generer_corriges_*.sh, corrige_to_pdf.py
```

Les PDF d'annales et les sorties générées ne sont pas versionnés (voir `.gitignore`) ;
les programmes officiels (publics) et les README le sont.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[ocr,viz]"   # extras : ocr (conversion PDF→MD), viz (figures de campagne)
cp .env.example .env          # puis renseignez ANTHROPIC_API_KEY (+ MISTRAL_API_KEY pour l'OCR)
```

## Préparer les données

### 1. Télécharger le corpus

```bash
prepa corpus                 # tout le corpus (sujets, rapports, programmes) sous data/sources/
prepa corpus --only programmes
prepa corpus --only annales/x_mp_physique
prepa corpus --status        # inventaire sans télécharger
```

### 2. Convertir les programmes en Markdown

Les programmes `.pdf` sont convertis en `.md` (maths en LaTeX) via Mistral OCR, facturé à
la page (~2 $/1000 pages). La conversion est **mémoïsée** et appelée à la volée par le
pipeline si un `.md` manque ; on peut aussi la lancer explicitement :

```bash
prepa convert --batch                 # tous les PDF de data/sources/programmes/ sans .md
prepa convert --batch --force         # reconvertit tout
prepa convert data/sources/programmes/programme_mpsi_maths.pdf
```

Les programmes `.md` sont envoyés en bloc texte (hors plafond de 100 pages de l'API PDF).

## Corriger un sujet

Le plus simple : laisser le corpus résoudre sujet, rapport et programme (du bon millésime)
à partir de la matière et de l'année.

```bash
prepa corriger --niveau N3 \
  --concours X-ENS --filiere MP --matiere "Maths A" --annee 2022 \
  --provider opus --effort high
```

`--niveau` choisit la **connaissance injectée** (voir [Benchmark](#benchmark)) ; `N3` =
documentation complète (programme + sujet + rapport). On peut aussi passer les documents
explicitement avec `--sujet`, `--rapport`, `--programme` (sans `--niveau`).

Deux fichiers sont écrits dans `data/generated/corriges/` (Markdown, maths en LaTeX) :

- `corrige_<slug>_<provider>.md` — le corrigé final, à publier ;
- `analyse_<slug>_<provider>.md` — l'audit : correspondance question → remarques du
  jury (avec citations), pour relecture avant publication.

### En lot — toutes les épreuves X MP

```bash
bash scripts/generer_corriges_x.sh                          # tout ce qui est disponible
bash scripts/generer_corriges_x.sh --matiere "Maths A"      # filtre par matière
bash scripts/generer_corriges_x.sh --annee 2023             # filtre par année
bash scripts/generer_corriges_x.sh --provider opus --effort high
```

Le package sélectionne automatiquement le programme 2013 (épreuves ≤ 2022) ou 2021 (≥ 2023)
et saute silencieusement les épreuves dont le sujet ou le rapport est absent.

## Générer un sujet d'entraînement

Le programme injecté est celui du **millésime de l'année cible** (résolu automatiquement) ;
le pare-feu n'autorise que du matériau X / X-ENS comme référence.

```bash
prepa generer-sujet \
  --epreuve A --annee 2024 \
  --theme "réduction des endomorphismes" \
  --provider opus --effort high
```

Trois fichiers dans `data/generated/sujets/` :

- `sujet_<slug>_<provider>.md` — l'énoncé, à distribuer aux élèves ;
- `corrige_sujet_<slug>_<provider>.md` — corrigé de référence (preuve de faisabilité) ;
- `notice_<slug>_<provider>.md` — tableau pédagogique : point de programme, prérequis,
  difficulté et barème par question, pour validation.

| Option | Description |
|--------|-------------|
| `--theme THEME` | Thème(s) imposé(s), répétable. Omis → choix libre. |
| `--niveau NIVEAU` | Difficulté cible (`intermédiaire`, `difficile`…). |
| `--nb-questions N` | Nombre approximatif de questions. |
| `--reference PDF` | Sujet de référence pour le style (répétable). |
| `--rapport-reference PDF` | Rapport de référence pour la calibration (répétable). |

## Évaluer une copie

```bash
prepa evaluer \
  --copie     <copie.md> \
  --sujet     data/sources/annales/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf \
  --rapport   data/sources/annales/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_A_X.pdf \
  --concours  X-ENS --filiere MP --matiere "Maths A" --annee 2022
```

Produit une note jury `/20`, un score qualité `/20` et un retour détaillé sur 6+1 critères
calés sur la doctrine des rapports X/X-ENS, dans `data/generated/evaluations/`. Voir
`docs/BAREME.md` pour la grille. Pare-feu : une copie de l'X ne se note qu'avec un rapport
X / X-ENS.

## Benchmark

Le package `benchmark` mesure les modèles selon une **échelle de connaissance injectée** :

| Niveau | Connaissance fournie |
|--------|----------------------|
| `N0` | le sujet seul (modèle nu) |
| `N1` | programme (millésime) + sujet |
| `N2` | N1 + annales antérieures (sujets, rapports, corrigés générés) |
| `N3` | N2 + le rapport du jury du sujet étudié |

```bash
prepa campagne --plan     # affiche la matrice modèle × niveau × effort
prepa campagne            # lance la campagne (X-ENS Maths A 2022 par défaut)
prepa comparer --corrige opus=A.md --corrige fable=B.md --sujet … --rapport … --concours X-ENS …
prepa graphiques          # figures dans data/generated/graphiques/ (extra viz)
```

### Benchmark de *capacité* (réponses fermées, correction déterministe)

`campagne`/`comparer`/`evaluer` mesurent la **qualité d'un corrigé** via un **juge-LLM**
(subjectif, biais de juge assumé). `prepa capacite` mesure la **capacité brute du modèle**
sur des problèmes **à réponse fermée**, corrigés **sans juge** par confrontation à une
vérité-terrain (façon *Humanity's Last Exam*) — le modèle est interrogé **nu** (N0) et doit
conclure par `\boxed{...}`.

```bash
prepa capacite --jeu data/sources/capacite/echantillon.jsonl --plan         # plan, sans API
prepa capacite --jeu data/sources/capacite/echantillon.jsonl \
  --provider opus --provider fable --effort low                             # exécute (API)
prepa capacite --jeu data/sources/capacite/echantillon.jsonl --regrade      # re-corrige, 0 API
```

Quatre règles de correction (`numeric`, `expr` symbolique via sympy, `exact`, `choix`),
extra `[capacite]` (sympy). Format de jeu et garde-fous (droits, contamination) :
`data/sources/capacite/README.md`. Grader pur et testé : `src/prepa/benchmark/grader.py`
(`pytest tests/test_grader.py`, sans API). Sorties : `data/generated/capacite/<jeu>/`
(leaderboard + exactitude par type + détail par question).

## Modèles et réglages

- `--provider opus` → `claude-opus-4-8` (par défaut)
- `--provider fable` → `claude-fable-5`
- `--effort` → `low | medium | high | xhigh | max` (défaut `high`)

En fin de génération le provider affiche le temps et le coût. Exemple :

```text
[opus] modèle=claude-opus-4-8 effort=high — x-ens_mp_maths-a_2022…
[opus] stop=end_turn | entrée 84 k jetons, sortie 61 k jetons
[opus] durée 8 min 14 s — coût ≈ 2.37 $
[opus] corrigé : data/generated/corriges/corrige_x-ens_mp_maths-a_2022_opus.md (63 421 caractères)
```

> **Limite à connaître** : l'API PDF d'Anthropic plafonne à 100 pages par requête. Le
> programme MPSI seul fait 99 pages. C'est pourquoi les programmes sont fournis en `.md`
> (sortie OCR) : envoyés comme blocs texte, ils ne comptent pas dans le quota de pages.
> Sujet et rapport restent en PDF (≤ 20 pages chacun).

## Programmes et réforme 2021

| Programme | Applicable à |
|-----------|-------------|
| 2013 (MPSI + MP) | Sessions 2010–2022 |
| 2021 (MPSI + MP) | Sessions 2023+ |

`corpus.millesime.programme_pour_annee()` sélectionne automatiquement le bon jeu selon
l'année (bascule à `config.MILLESIME_BASCULE`), avec repli sur 2013 si le 2021 manque.
Voir `data/sources/programmes/README.md` pour les URLs sources de tous les programmes.
