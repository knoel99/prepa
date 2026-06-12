# prepa

Génération de corrigés détaillés de sujets de concours, **ancrés sur les rapports de jury**
et les **programmes officiels**, via l'API Claude (Anthropic).

Le principe : on envoie au modèle le sujet, le rapport de jury de la même épreuve et les
programmes officiels de la filière, et il rédige un corrigé complet qui suit la numérotation
du sujet, n'emploie que des outils au programme, et tient compte des attentes et des erreurs
fréquentes signalées par le jury.

## Structure

```
prepa/
├── src/prepa/              # package Python
│   ├── config.py           # chemins + clés (.env)
│   ├── prompts.py          # construction du prompt de correction
│   ├── pipeline.py         # assemble une épreuve et génère le corrigé
│   ├── cli.py              # interface ligne de commande
│   └── providers/          # passerelle IA (Anthropic : Opus 4.8 / Fable 5)
├── rapports-jury/          # sujets + rapports de jury (entrée)
├── programmes/             # programmes officiels MPSI / MP (entrée, non versionnés)
└── corriges/               # corrigés générés (sortie)
```

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env        # puis renseignez ANTHROPIC_API_KEY
```

## Préparer les données

Les sujets et rapports de jury vont dans `rapports-jury/`. Les programmes officiels de
mathématiques (MPSI et MP) se téléchargent depuis le Bulletin officiel / Éduscol et se
placent dans `programmes/` (voir `programmes/README.md`).

Le CLI expose deux sous-commandes : `prepa corriger` et `prepa generer-sujet`.

## Corriger un sujet

```bash
prepa corriger \
  --sujet     rapports-jury/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf \
  --rapport   rapports-jury/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_A_X.pdf \
  --programme programmes/programme_mpsi_maths.md \
  --programme programmes/programme_mp_maths.md \
  --concours X-ENS --filiere MP --matiere "Maths A" --annee 2022 \
  --provider opus --effort max
```

Deux fichiers sont écrits dans `corriges/` (Markdown, maths en LaTeX) :

- `corrige_<slug>_<provider>.md` — le corrigé final, à publier ;
- `analyse_<slug>_<provider>.md` — l'audit : correspondance question → remarques du
  jury (avec citations), destiné à la relecture par un professeur avant publication.

## Générer un sujet

```bash
prepa generer-sujet \
  --programme programmes/programme_mpsi_maths.md \
  --programme programmes/programme_mp_maths.md \
  --concours X-ENS --filiere MP --matiere Maths --annee 2024 \
  --theme "réduction des endomorphismes" \
  --provider opus --effort high
```

Trois fichiers sont écrits dans `sujets/` :

- `sujet_<slug>_<provider>.md` — l'énoncé, à distribuer aux élèves ;
- `corrige_sujet_<slug>_<provider>.md` — le corrigé de référence (garde-fou :
  prouve que chaque question est faisable) ;
- `notice_<slug>_<provider>.md` — tableau pédagogique : point de programme, prérequis,
  difficulté et barème indicatif par question, pour validation par le professeur.

Paramètres spécifiques à `generer-sujet` :

| Option | Description |
|--------|-------------|
| `--theme THEME` | Thème(s) ciblé(s), répétable. Omis → choix libre dans le programme. |
| `--niveau NIVEAU` | Difficulté cible (ex. `intermédiaire`, `difficile`). |
| `--nb-questions N` | Nombre approximatif de questions. |
| `--reference PDF` | Sujet de référence pour calibrer le style (répétable). |
| `--rapport-reference PDF` | Rapport de jury de référence pour calibrer le niveau (répétable). |

> Relecture professeur recommandée avant distribution : vérifier que l'énoncé est
> correct, que les hypothèses sont complètes et que le corrigé est entièrement rédigé.

Le modèle reçoit, dans cet ordre, les programmes officiels (mis en cache car stables),
puis le sujet, puis le rapport de jury, et produit les deux blocs balisés que le
pipeline sépare.

## Modèles et réglages

- `--provider opus` → `claude-opus-4-8` (par défaut)
- `--provider fable` → `claude-fable-5` (tier supérieur, ~2× le prix)
- `--effort` → `low | medium | high | xhigh | max` (défaut `high` ; `max` pour les
  sujets les plus durs)

Les deux modèles partagent l'API Messages, la réflexion adaptative, une fenêtre d'un
million de jetons et jusqu'à 128k jetons de sortie. La réponse est **streamée** :
à 64k jetons de sortie, un appel non streamé serait refusé par le SDK (garde
anti-timeout). Si un corrigé sort tronqué, augmentez `--max-tokens` (jusqu'à 128000).

En fin de génération, le provider affiche le suivi en direct (questions répondues/total),
puis le temps et le coût calculés depuis l'usage réel. Exemple de sortie pour le sujet
X-ENS Maths A MP 2022 avec Fable 5 (`--effort high`) :

```text
[fable] modèle=claude-fable-5 effort=high — x-ens_mp_maths-a_2022…
[fable] réponses 33/33 (100%)
[fable] stop=end_turn | entrée 172145+0cw+0cr, sortie 69571 jetons
[fable] durée 11 min 28 s — coût ≈ 5.20 $
[fable] audit (rapport) : corriges/analyse_x-ens_mp_maths-a_2022_fable.md
[fable] corrigé : corriges/corrige_x-ens_mp_maths-a_2022_fable.md (67013 caractères)
```

> Limite à connaître : l'API PDF d'Anthropic plafonne à 100 pages et 32 Mo par requête.
> Le seul programme MPSI fait 99 pages : envoyé en PDF avec le MP, le sujet et le
> rapport, on dépasse les 100 pages et la requête échoue. C'est pourquoi les programmes
> sont fournis **en `.md`** (sortie OCR) : un document `.md` est envoyé en bloc texte,
> hors plafond de pages et bien moins cher. Le provider choisit automatiquement selon
> l'extension : `.pdf` → bloc document, autre → bloc texte. Sujet et rapport restent en
> PDF (12 pages au total, bien en dessous du plafond).

### Convertir les programmes en Markdown (équations)

`scripts/programme_ocr_mistral.py` produit le `.md` à partir du PDF via **Mistral OCR**,
service dédié au parsing (équations en LaTeX), facturé à la page (~2 $/1000 pages, soit
**~0,26 $** pour les deux programmes). À lancer **une seule fois** ; le `.md` est ensuite
réutilisé tel quel. Nécessite `pip install -e ".[ocr]"` et `MISTRAL_API_KEY`.

```bash
python scripts/programme_ocr_mistral.py \
  programmes/programme_mpsi_maths.pdf programmes/programme_mpsi_maths.md
python scripts/programme_ocr_mistral.py \
  programmes/programme_mp_maths.pdf programmes/programme_mp_maths.md
```

Claude n'intervient pas dans cette étape : il est réservé à la génération du corrigé.

### Versions des programmes

Les `.md` installés sont les programmes **2013** (MPSI : `© 2013` ; MP : `© 2013`).
C'est la version qui fait foi pour les sessions **2020 à 2022** : la réforme de 2021
(arrêté du 5 janvier 2021) ne s'est appliquée au MP qu'à partir de 2022-2023, donc le
concours 2022 relève encore du programme 2013. Pour corriger un sujet **2023 ou
ultérieur**, remplacez-les par le programme 2021 (MPSI 2021 + MP/MPI 2021).
