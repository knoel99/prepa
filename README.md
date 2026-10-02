# La Belle Copie

> Anciennement `prepa` — le slug technique (package Python, CLI, services) est `bellecopie`.

Génère des **copies IA** de sujets de concours, ancrées sur les **rapports de jury** et les
**programmes officiels** — et les publie sur un **site de consultation** rapide : sujet,
rapport de jury et corrigé, lisibles en PDF comme en Markdown/LaTeX copiable.

**Corpus** : X / X-ENS, filière MP, 2010–2024 (Maths A, Maths B, Physique, Informatique A).
État détaillé : [`INVENTAIRE.md`](INVENTAIRE.md).

> **Copie IA vs corrigé** — toute production est une *copie IA*. Avec le rapport du jury de
> l'épreuve (niveau `jury`), c'est un *corrigé*. Tous les fichiers sont préfixés `copie_` ;
> la nature est portée par le `.meta.json` jumeau.

## Les trois briques

1. **Le moteur** (`src/bellecopie/`, CLI `bellecopie`) — génère copies et sujets, note, compare,
   convertit les PDF en Markdown (OCR). Fonctionne hors-ligne du site.
2. **La pipeline d'ingestion** (commandes Django, [`docs/PIPELINE.md`](docs/PIPELINE.md)) —
   pousse documents (PDF + Markdown) et copies dans Postgres. Indépendante du site.
3. **Le site** (`apps/api/` + `apps/web/`) — pure consultation, publique, sans comptes :
   catalogue avec recherche, onglets Sujet / Rapport / Corrigé / Copie IA, source
   Markdown copiable en un clic, PDF servis avec cache.

## Installation

```bash
make setup     # crée le venv, installe tout (moteur + web + providers), copie les .env
make dev       # API + site en local, contenu de démonstration semé automatiquement
```

Le front (`apps/web`, Next.js 16) exige **Node.js ≥ 20.9**. La CI et `.nvmrc` utilisent Node 22.
`make setup` et `make dev` s'arrêtent tout de suite si Node est absent ou trop ancien.

Puis va sur **http://localhost:3000**. Ctrl+C pour arrêter.

## Commandes du moteur

| Commande | Rôle |
|----------|------|
| `bellecopie corpus --status` | Inventaire du corpus (sans télécharger) |
| `bellecopie convert --batch` | OCR des programmes PDF → `.md` |
| `bellecopie copie` | Génère une copie IA (`corriger` = alias) |
| `bellecopie generer-sujet` | Sujet d'entraînement inédit |
| `bellecopie evaluer` | Note une copie sur le barème X |
| `bellecopie campagne --plan` | Matrice modèle × niveau × effort |
| `bellecopie graphiques` | Figures de campagne (extra `viz`) |

Exemple — corrigé Maths A 2022 :

```bash
bellecopie copie --niveau jury --concours X-ENS --filiere MP --matiere "Maths A" \
    --annee 2022 --provider opus --effort high
```

Génération en lot : `bash scripts/generer_copies_x.sh --matiere "Maths A"`.
Alimentation de la base : `make pipeline` (cf. [`docs/PIPELINE.md`](docs/PIPELINE.md)).

## Niveaux de préparation

Quatre paliers **cumulatifs** (levier expérimental du benchmark) :

| Niveau | L'IA-candidate a… |
|--------|-------------------|
| `touriste` | rien (modèle nu, sujet seul) |
| `programme` | + le programme officiel |
| `annales` | + les annales antérieures |
| `jury` | + le rapport de jury de l'épreuve (*corrigé*) |

## Modèles

Défaut : `--provider opus` (`claude-opus-4-8`), `--effort high`. Variantes Claude :
`sonnet`, `haiku`, `opus-fast`. Fournisseurs compatibles OpenAI : `openai`, `gemini`, `mistral`,
`deepseek`, `zai`, `nvidia`, `kimi` (3 paliers `-small|-medium|-large` chacun).

Registre complet, tarifs et clés `.env` : [`CLAUDE.md`](CLAUDE.md).

## Qualité

```bash
make ci        # reproduit la CI GitHub Actions : ruff + pytest + tests Django + build web
```

## Documentation

| Fichier | Contenu |
|---------|---------|
| [`CLAUDE.md`](CLAUDE.md) | Architecture, couche LLM, flux de génération |
| [`docs/PIPELINE.md`](docs/PIPELINE.md) | Pipeline d'alimentation de la base |
| [`docs/BAREME.md`](docs/BAREME.md) | Grille de notation 6+1 critères /20 |
| [`docs/BILAN.md`](docs/BILAN.md) | Synthèse des campagnes |
| [`apps/api/README.md`](apps/api/README.md) | API de consultation Django |
| [`apps/web/README.md`](apps/web/README.md) | Site Next.js (catalogue, onglets, copie Markdown) |

> Réforme 2021 : programme 2013 pour les sessions ≤ 2022, 2021 au-delà (résolu automatiquement).
