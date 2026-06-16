# prepa

Génère des **copies IA** de sujets de concours, ancrées sur les **rapports de jury** et les
**programmes officiels**. On injecte au modèle le sujet, le rapport de jury et le programme du
bon millésime ; il rédige une copie qui suit la numérotation du sujet, n'emploie que des outils
au programme et tient compte des attentes du jury.

**Corpus** : X / X-ENS, filière MP, 2010–2024 (Maths A, Maths B, Physique, Informatique A).
État détaillé : [`INVENTAIRE.md`](INVENTAIRE.md).

> **Copie IA vs corrigé** — toute production est une *copie IA*. Avec le rapport du jury de
> l'épreuve (niveau `jury`), c'est un *corrigé*. Tous les fichiers sont préfixés `copie_` ;
> la nature est portée par le `.meta.json` jumeau.

## Installation

```bash
make setup     # crée le venv, installe tout (moteur + web + providers), copie les .env
```

Ou manuellement :

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,ocr,viz,providers,web]"
cp .env.example .env
```

Pour lancer l'API + le site web localement (et n'ouvrir que le navigateur) :

```bash
make dev
```

Puis va sur **http://localhost:3000**. Ctrl+C pour arrêter.

## Commandes

| Commande | Rôle |
|----------|------|
| `prepa corpus --status` | Inventaire du corpus (sans télécharger) |
| `prepa convert --batch` | OCR des programmes PDF → `.md` |
| `prepa copie` | Génère une copie IA (`corriger` = alias) |
| `prepa generer-sujet` | Sujet d'entraînement inédit |
| `prepa evaluer` | Note une copie sur le barème X |
| `prepa campagne --plan` | Matrice modèle × niveau × effort |
| `prepa graphiques` | Figures de campagne (extra `viz`) |

Exemple — corrigé Maths A 2022 :

```bash
prepa copie --niveau jury --concours X-ENS --filiere MP --matiere "Maths A" \
    --annee 2022 --provider opus --effort high
```

Génération en lot : `bash scripts/generer_copies_x.sh --matiere "Maths A"`.

## Niveaux de préparation

Quatre paliers **cumulatifs** (levier expérimental du benchmark) :

| Niveau | L'IA-candidate a… |
|--------|-------------------|
| `touriste` | rien (modèle nu, sujet seul) |
| `programme` | + le programme officiel |
| `annales` | + les annales antérieures |
| `jury` | + le rapport de jury de l'épreuve (*corrigé*) |

## Sorties

Fichiers dans `data/generated/copies/` :

- `copie_<slug>_<provider>.md` — copie à publier
- `analyse_<slug>_<provider>.md` — audit question → jury
- `copie_*.meta.json` — métadonnées (`type` : `corrigé` ou `copie IA`)

## Modèles

Défaut : `--provider opus` (`claude-opus-4-8`), `--effort high`. Variantes Claude :
`sonnet`, `haiku`, `opus-fast`. Fournisseurs compatibles OpenAI : `openai`, `gemini`, `mistral`,
`deepseek`, `zai`, `nvidia`, `kimi` (3 paliers `-small|-medium|-large` chacun).

Registre complet, tarifs et clés `.env` : [`CLAUDE.md`](CLAUDE.md).

## Documentation

| Fichier | Contenu |
|---------|---------|
| [`CLAUDE.md`](CLAUDE.md) | Architecture, couche LLM, flux de génération |
| [`docs/BAREME.md`](docs/BAREME.md) | Grille de notation 6+1 critères /20 |
| [`docs/BILAN.md`](docs/BILAN.md) | Synthèse des campagnes |
| [`apps/api/README.md`](apps/api/README.md) | SaaS API Django (catalogue, auth, billing, tuteur) |
| [`apps/web/README.md`](apps/web/README.md) | Interface Next.js (catalogue, auth, tuteur SSE) |

> Réforme 2021 : programme 2013 pour les sessions ≤ 2022, 2021 au-delà (résolu automatiquement).