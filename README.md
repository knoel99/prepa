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

```
prepa/
├── src/prepa/              # package Python
│   ├── config.py           # chemins + clés (.env)
│   ├── prompts.py          # prompts de correction et de génération de sujets
│   ├── pipeline.py         # assemble une épreuve et génère le corrigé
│   ├── cli.py              # interface ligne de commande
│   └── providers/          # passerelle IA (Anthropic : Opus 4.8 / Fable 5)
├── rapports-jury/          # sujets + rapports de jury (entrée, non versionnés)
├── programmes/             # programmes officiels MPSI/MP (entrée, non versionnés)
├── corriges/               # corrigés générés (sortie, non versionnés)
├── sujets/                 # sujets d'entraînement générés (sortie, non versionnés)
├── comparaisons/           # agrégats de comparaison entre runs (partiellement versionné)
└── scripts/                # outils de corpus et de génération en lot
```

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env        # puis renseignez ANTHROPIC_API_KEY (+ MISTRAL_API_KEY pour l'OCR)
```

## Préparer les données

### 1. Télécharger le corpus

```bash
# Tout le corpus (sujets, rapports, programmes)
python scripts/download_corpus.py

# Ou cibler une section
python scripts/download_corpus.py --only programmes
python scripts/download_corpus.py --only rapports-jury/x_mp_physique
python scripts/download_corpus.py --status          # inventaire sans télécharger
```

### 2. Convertir les programmes en Markdown

Les programmes `.pdf` doivent être convertis en `.md` (maths en LaTeX) via Mistral OCR,
facturé à la page (~2 $/1000 pages). À lancer **une seule fois**.

```bash
python scripts/programme_ocr_mistral.py --batch           # tous les PDFs sans .md
python scripts/programme_ocr_mistral.py --batch --force   # reconvertit tout
```

Ou fichier par fichier :
```bash
python scripts/programme_ocr_mistral.py \
  programmes/programme_mpsi_maths.pdf programmes/programme_mpsi_maths.md
```

Les programmes `.md` sont envoyés en bloc texte (hors plafond de 100 pages de l'API PDF).

## Corriger un sujet

```bash
prepa corriger \
  --sujet     rapports-jury/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf \
  --rapport   rapports-jury/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_A_X.pdf \
  --programme programmes/programme_mpsi_maths.md \
  --programme programmes/programme_mp_maths.md \
  --concours X-ENS --filiere MP --matiere "Maths A" --annee 2022 \
  --provider opus --effort high
```

Deux fichiers sont écrits dans `corriges/` (Markdown, maths en LaTeX) :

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

Le script sélectionne automatiquement le programme 2013 (épreuves ≤ 2022) ou 2021 (≥ 2023)
et saute silencieusement les épreuves dont le sujet ou le rapport est absent.

## Générer un sujet d'entraînement

```bash
prepa generer-sujet \
  --programme programmes/programme_mpsi_maths.md \
  --programme programmes/programme_mp_maths.md \
  --concours X-ENS --filiere MP --matiere "Maths A" --annee 2024 \
  --theme "réduction des endomorphismes" \
  --provider opus --effort high
```

Trois fichiers dans `sujets/` :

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
python scripts/evaluer_copie.py \
  --copie     <copie.md> \
  --corrige   corriges/corrige_<slug>_opus.md \
  --rapport   rapports-jury/.../rapport.pdf \
  --concours  X-ENS --matiere "Maths A" --annee 2022
```

Produit une note jury `/20`, un score qualité `/20` et un retour détaillé sur 6+1 critères
calés sur la doctrine des rapports X/X-ENS. Voir `comparaisons/BAREME.md` pour la grille.

## Modèles et réglages

- `--provider opus` → `claude-opus-4-8` (par défaut)
- `--provider fable` → `claude-fable-5`
- `--effort` → `low | medium | high | xhigh | max` (défaut `high`)

En fin de génération le provider affiche le temps et le coût. Exemple :

```text
[opus] modèle=claude-opus-4-8 effort=high — x-ens_mp_maths-a_2022…
[opus] stop=end_turn | entrée 84 k jetons, sortie 61 k jetons
[opus] durée 8 min 14 s — coût ≈ 2.37 $
[opus] corrigé : corriges/corrige_x-ens_mp_maths-a_2022_opus.md (63 421 caractères)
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

`generer_corriges_x.sh` sélectionne automatiquement le bon jeu selon l'année.
Voir `programmes/README.md` pour les URLs sources de tous les programmes.
