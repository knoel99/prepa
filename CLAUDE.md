# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

> Le projet, sa doctrine et sa documentation sont en **français** — écris le code, les commentaires et les commits en français pour rester cohérent.

## Objet

`prepa` génère des **corrigés de sujets de concours** (et des sujets d'entraînement), ancrés sur les **rapports de jury** et les **programmes officiels**, via l'API Claude. Principe central : on injecte au modèle le sujet, le rapport de jury de la même épreuve et le programme du bon millésime ; il rédige un corrigé qui suit la numérotation du sujet, n'emploie que des outils au programme, et tient compte des attentes du jury.

Corpus de référence : **X / X-ENS, filière MP, 2010–2024** (Maths A, Maths B, Physique, Informatique A). **Pare-feu doctrinal** : une copie/épreuve de l'X ne se note ou ne se référence qu'avec du matériau X / X-ENS — jamais une autre banque (Centrale, Mines…).

## Commandes

```bash
# Installation (extras : ocr = conversion PDF→MD, viz = figures de campagne)
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,ocr,viz]"
cp .env.example .env          # ANTHROPIC_API_KEY (+ MISTRAL_API_KEY pour l'OCR)

# Lint (seul outillage qualité configuré ; ligne 100, src=["src"])
ruff check src
ruff format src

# CLI — un dispatcher unique `prepa <commande>` (voir src/prepa/cli.py)
prepa corpus --status                          # inventaire du corpus sans télécharger
prepa convert --batch                          # OCR tous les PDF programmes sans .md
prepa corriger --niveau N3 --concours X-ENS --filiere MP --matiere "Maths A" \
    --annee 2022 --provider opus --effort high
prepa generer-sujet --epreuve A --annee 2024 --theme "réduction des endomorphismes"
prepa evaluer --copie c.md --sujet s.pdf --rapport r.pdf --concours X-ENS --filiere MP \
    --matiere "Maths A" --annee 2022
prepa campagne --plan                          # matrice modèle × niveau × effort
prepa graphiques                               # figures dans data/generated/graphiques/
bash scripts/generer_corriges_x.sh --matiere "Maths A"   # génération en lot
```

> **Pas de suite de tests** dans le dépôt (`pytest` est déclaré en extra `dev` mais aucun `test_*.py` projet n'existe). La validation se fait par exécution CLI réelle et relecture des fichiers `analyse_*.md` produits.

## Architecture

Tout ce qui est **importé** vit sous `src/prepa/` ; `scripts/` ne contient que des lanceurs minces. Quatre packages fonctionnels + deux couches partagées :

| Package | Rôle |
|---------|------|
| `corpus/` | Scraping reproductible du corpus, index, et résolution **millésime → programme** et **matière+année → sujet/rapport** |
| `conversion/` | PDF → Markdown via **Mistral OCR**, mémoïsé, appelé à la volée si un `.md` manque |
| `generation/` | Moteur de production : **corrigés** (`corrige.py`) **et sujets** (`sujet.py`) |
| `benchmark/` | Mesure : échelle de connaissance N0..N3, `comparer`, `evaluer` (barème X), `campagne`, `graphiques` |
| `llm/` | Couche d'appel Claude — un seul `AnthropicProvider` paramétré par variante |
| `prompts/` | Prompts de correction et de génération |

`config.py` est le **point de vérité unique des chemins** (tout sous `data/`) et des modèles par défaut. `cli.py` ne fait que router vers le `main(argv)` de chaque module — chaque sous-commande parse ses propres arguments.

### Flux de génération d'un corrigé
1. `--niveau` résout sujet/rapport/programmes via `corpus` (`benchmark.niveaux.composer` → un `Plan`) ; sinon les documents sont passés explicitement.
2. `generation.corriger` construit un `Epreuve` et appelle le provider.
3. Le provider met les **documents en tête** du message (`<document><source>…`), tâche après ; pose deux points de **cache** (système stable + après le dernier programme).
4. Deux fichiers écrits dans `data/generated/corriges/` : `corrige_<slug>_<provider>.md` (à publier) et `analyse_<slug>_<provider>.md` (audit question→jury, pour relecture).

### Échelle de connaissance (benchmark)
`N0` sujet seul (modèle nu) · `N1` programme+sujet · `N2` N1+annales antérieures (sujets, rapports, corrigés générés) · `N3` N2+rapport du sujet étudié. C'est le levier expérimental principal ; cf. `docs/BILAN.md` pour les conclusions (sonnet N3 ≈ opus à ~60 % du coût).

### Couche LLM — points à connaître (`llm/anthropic_provider.py`)
- **Une seule classe** `AnthropicProvider(variant=...)` pour toutes les variantes : `opus` (`claude-opus-4-8`, défaut), `opus-fast` (même modèle, `speed="fast"` via namespace `beta` + header `fast-mode-2026-02-01`, tarif 2×), `fable` (API de génération **plus disponible** ; corrigés existants conservés et notables), `sonnet` (`claude-sonnet-4-6`), `haiku` (`claude-haiku-4-5`).
- **Effort** `low|medium|high|xhigh|max` (défaut `high`) via `output_config.effort` ; `xhigh`/`max` réservés à Opus. **Haiku** n'accepte **ni effort ni thinking adaptatif** → budget de réflexion fixe.
- **Plafond de sortie** par variante (Opus/Fable 128K, Sonnet/Haiku 64K) ; `max_tokens` y est borné. Une **boucle de continuation** (`_MAX_PARTIES`=6) recoud les réponses tronquées (`stop=max_tokens`).
- **Streaming obligatoire** (le SDK lève au-delà de 64K en non-streamé). Coût/durée affichés en fin de génération.
- **API PDF d'Anthropic plafonnée à 100 pages/requête** → les programmes (le MPSI seul fait 99 p.) sont envoyés en **bloc texte `.md`** (sortie OCR), hors quota de pages ; sujet et rapport restent en PDF (≤ 20 p.).

### Millésimes (réforme 2021)
Programme **2013** pour les sessions ≤ `config.MILLESIME_BASCULE` (2022), **2021** au-delà. `corpus.millesime.programme_pour_annee()` choisit automatiquement, avec repli sur 2013 si le 2021 manque.

## Données et versionnement
`data/sources/` = entrées (`annales/` sujets+rapports, `programmes/`) ; `data/generated/` = sorties (`corriges/`, `sujets/`, `evaluations/`, `graphiques/`). Les **PDF d'annales et les sorties générées ne sont pas versionnés** (`.gitignore`) ; les programmes officiels (publics), les README, et la doctrine (`docs/BAREME.md`, `docs/BILAN.md`) le sont. État détaillé du corpus : `INVENTAIRE.md`.

## Doctrine de notation
`prepa evaluer` note sur une grille **6+1 critères /20** calée sur les rapports X/X-ENS (`docs/BAREME.md`), produit une note jury `/20` + un score qualité `/20`. Effet de plafond connu : les meilleurs modèles saturent tous ~20/20, l'axe qualité ne discrimine plus (cf. `graphiques.py` et `docs/BILAN.md`).
