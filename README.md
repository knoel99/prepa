# prepa

Génération de **copies IA** détaillées de sujets de concours, **ancrées sur les rapports de
jury** et les **programmes officiels**, via l'API Claude (Anthropic).

Le principe : on envoie au modèle le sujet, le rapport de jury de la même épreuve et les
programmes officiels de la filière, et il rédige une copie complète qui suit la numérotation
du sujet, n'emploie que des outils au programme, et tient compte des attentes et des erreurs
fréquentes signalées par le jury.

> **Deux termes.** Ce que produit le modèle est une **copie IA** (la production d'une
> IA-candidate). Quand elle est générée avec le **rapport du jury de l'épreuve** (niveau
> `jury`), c'est un **corrigé** ; sinon, une copie IA. Les fichiers sont préfixés `copie_` ;
> leur nature (`type`) est portée par la métadonnée jumelle.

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
│   ├── generation/         # 3. moteur de production : copies IA ET sujets
│   ├── benchmark/          # 4. mesure : niveaux touriste..jury, comparer, evaluer, campagne
│   ├── llm/                # couche d'appel Claude (Opus 4.8 / Fable 5) + sortie structurée
│   └── prompts/            # prompts de correction et de génération
├── data/
│   ├── sources/            # entrées : annales/ (sujets + rapports), programmes/
│   └── generated/          # sorties : corriges/, sujets/, evaluations/, graphiques/
├── docs/                   # doctrine (BAREME.md) + bilan (BILAN.md)
└── scripts/                # lanceurs : generer_copies_*.sh, copie_to_pdf.py
```

Les PDF d'annales et les sorties générées ne sont pas versionnés (voir `.gitignore`) ;
les programmes officiels (publics) et les README le sont.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[ocr,viz,providers]"   # ocr (PDF→MD), viz (figures), providers (fournisseurs compatibles OpenAI)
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

## Générer une copie IA

Le plus simple : laisser le corpus résoudre sujet, rapport et programme (du bon millésime)
à partir de la matière et de l'année. Au niveau `jury`, la copie produite est un **corrigé**
(rapport du jury injecté) ; aux autres niveaux, une **copie IA**.

```bash
prepa copie --niveau jury \
  --concours X-ENS --filiere MP --matiere "Maths A" --annee 2022 \
  --provider opus --effort high
```

> L'ancienne commande `prepa corriger` reste disponible comme **alias** de `prepa copie`.

`--niveau` choisit le **niveau de préparation de l'IA-candidat** (voir [Benchmark](#benchmark)) ;
`jury` = documentation complète (programme + annales + rapport du jury). On peut aussi passer
les documents explicitement avec `--sujet`, `--rapport`, `--programme` (sans `--niveau`).

Deux fichiers sont écrits dans `data/generated/corriges/` (Markdown, maths en LaTeX) :

- `copie_<slug>_<provider>.md` — la copie finale, à publier ;
- `analyse_<slug>_<provider>.md` — l'audit : correspondance question → remarques du
  jury (avec citations), pour relecture avant publication.

### En lot — toutes les épreuves X MP

```bash
bash scripts/generer_copies_x.sh                          # tout ce qui est disponible
bash scripts/generer_copies_x.sh --matiere "Maths A"      # filtre par matière
bash scripts/generer_copies_x.sh --annee 2023             # filtre par année
bash scripts/generer_copies_x.sh --provider opus --effort high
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
- `copie_sujet_<slug>_<provider>.md` — copie IA de référence (preuve de faisabilité) ;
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

Le package `benchmark` mesure les modèles selon une **échelle de préparation de l'IA-candidat**
(quatre paliers **cumulatifs** : chacun reprend le précédent et ajoute un cran de préparation) :

| Code | Préparation de l'IA-candidat (cumulative) |
|------|-------------------------------------------|
| `touriste` | Découvre le sujet le jour J, sans rien avoir préparé. |
| `programme` | A appris le programme, puis découvre le sujet. |
| `annales` | A appris le programme et s'est entraînée sur les annales (sujets, rapports et copies IA des années passées). |
| `jury` | A appris le programme, s'est entraînée sur les annales et a lu le rapport de jury de l'épreuve qu'elle compose. |

```bash
prepa campagne --plan     # affiche la matrice modèle × niveau × effort
prepa campagne            # lance la campagne (X-ENS Maths A 2022 par défaut)
prepa comparer --copie opus=A.md --copie fable=B.md --sujet … --rapport … --concours X-ENS …
prepa graphiques          # figures dans data/generated/graphiques/ (extra viz)
```

Les graphiques sont pilotés par les `evaluation_*.json` de `prepa evaluer` (barème 6+1 /20,
fidélité en axe séparé, points reliés selon l'effort). Synthèse à jour : `docs/BILAN.md`.

## Modèles et réglages

**Claude (Anthropic)** — natif, PDF envoyés tels quels :

- `--provider opus` → `claude-opus-4-8` (par défaut)
- `--provider sonnet` → `claude-sonnet-4-6` (sortie 64K ; pas de `xhigh`/`max`)
- `--provider haiku` → `claude-haiku-4-5` (sortie 64K ; **n'accepte ni `effort` ni `thinking:adaptive`** → réflexion à budget fixe)
- `--provider fable` → `claude-fable-5` (⚠️ API de génération plus disponible ; copies existantes conservées et toujours *notables*, le juge étant opus)

**Compatibles OpenAI** (extra `providers` ; clé propre à chaque fournisseur dans `.env`) — atteints via le SDK `openai` (un `base_url` par fournisseur). N'ayant pas d'API PDF native, **leurs PDF sont d'abord convertis en Markdown par Mistral OCR** (extra `ocr`, `MISTRAL_API_KEY`) puis injectés en texte.

Chaque distributeur a **trois paliers raisonneurs** (comme `haiku`/`sonnet`/`opus` chez Claude) : `--provider <fournisseur>-small | -medium | -large`. Le nom nu vaut le palier `-large` (flagship). Tous activent la réflexion (max sur le `-large`).

| `--provider` (clé `.env`) | small | medium | large (= nom nu) |
|---|---|---|---|
| `openai` (`OPENAI_API_KEY`) | `gpt-5.4-nano` | `gpt-5.4-mini` | `gpt-5.5` (effort `xhigh`) |
| `gemini` (`GEMINI_API_KEY`) | `gemini-3.1-flash-lite` | `gemini-3.5-flash` | `gemini-3.1-pro-preview` |
| `mistral` (`MISTRAL_API_KEY`) | `mistral-small-latest` | `mistral-medium-latest` | `magistral-medium-latest` |
| `deepseek` (`DEEPSEEK_API_KEY`) | `deepseek-v4-flash` | `deepseek-v4-pro` (high) | `deepseek-v4-pro` (max) |
| `zai` (`ZAI_API_KEY`) | `glm-5-turbo` | `glm-5.1` | `glm-5.2` |
| `nvidia` (`NVIDIA_API_KEY`) | Nemotron-3 Nano | Super | Ultra (coût `n/d`) |
| `kimi` (`MOONSHOT_API_KEY`) | `kimi-k2.5` | `kimi-k2.6` | `kimi-k2.7-code` |

Deux variantes supplémentaires (comme `opus-fast`/`fable` chez Claude) :

- `--provider openai-pro` → **`gpt-5.5-pro`** (réflexion maximale). ⚠️ Servi par l'**API Responses non streamée** (réponse en plusieurs minutes possible) ; chemin dédié dans le provider, pas de suivi en direct. Tarif 30 / 180 $/Mtok.
- `--provider deepseek-r1` → **`deepseek/deepseek-r1-0528`** via **OpenRouter** (`OPENROUTER_API_KEY`) — R1 n'est plus servi par l'API DeepSeek officielle (l'alias `deepseek-reasoner` route désormais vers V4-flash).

Chaque modèle de palier est surchargeable par `.env` : `PREPA_MODEL_<FOURNISSEUR>_<PALIER>` (ex. `PREPA_MODEL_OPENAI_PRO=gpt-5.5-pro`, `PREPA_MODEL_DEEPSEEK_R1=deepseek/deepseek-r1`).

- `--effort` → `low | medium | high | xhigh | max` (défaut `high`) ; `xhigh`/`max` réservés à Opus côté Claude, et ramenés à `high` sur les modèles compatibles OpenAI qui exposent `reasoning_effort` (openai, gemini ; ignoré ailleurs).
- Sortie plafonnée par modèle ; la boucle de continuation recoud les copies plus longues. Comparatif des modèles × niveaux : `docs/BILAN.md`.

En fin de génération le provider affiche le temps et le coût. Exemple :

```text
[opus] modèle=claude-opus-4-8 effort=high — x-ens_mp_maths-a_2022…
[opus] stop=end_turn | entrée 84 k jetons, sortie 61 k jetons
[opus] durée 8 min 14 s — coût ≈ 2.37 $
[opus] corrigé : data/generated/corriges/copie_x-ens_mp_maths-a_2022_opus.md (63 421 caractères)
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
