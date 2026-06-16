# prepa

Génère des **copies IA** de sujets de concours, ancrées sur les **rapports de jury** et les
**programmes officiels**, via l'API Claude. On injecte au modèle le sujet, le rapport de jury
de l'épreuve et le programme du bon millésime ; il rédige une copie qui suit la numérotation
du sujet, n'emploie que des outils au programme et tient compte des attentes du jury.

> **Deux termes.** La production du modèle est une **copie IA**. Générée avec le rapport du
> jury de l'épreuve (niveau `jury`), c'est un **corrigé** ; sinon, une copie IA. Tous les
> fichiers sont préfixés `copie_` ; la nature est portée par la métadonnée jumelle.

Corpus : **X / X-ENS, MP, 2010–2024** (Maths A, Maths B, Physique, Informatique A). État
détaillé : `INVENTAIRE.md`.

## Installation

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,ocr,viz,providers]"
cp .env.example .env          # ANTHROPIC_API_KEY (+ MISTRAL_API_KEY pour l'OCR)
```

## Commandes

```bash
prepa corpus --status                          # inventaire du corpus
prepa convert --batch                          # OCR des programmes PDF → .md

# Générer une copie (--niveau résout sujet/rapport/programme ; jury = corrigé)
prepa copie --niveau jury --concours X-ENS --filiere MP --matiere "Maths A" \
    --annee 2022 --provider opus --effort high

prepa generer-sujet --epreuve A --annee 2024 --theme "réduction des endomorphismes"
prepa evaluer --copie c.md --sujet s.pdf --rapport r.pdf --concours X-ENS --filiere MP \
    --matiere "Maths A" --annee 2022
prepa campagne --plan                          # matrice modèle × niveau × effort
prepa graphiques                               # figures (extra viz)

bash scripts/generer_copies_x.sh --matiere "Maths A"   # génération en lot
```

`prepa corriger` reste un alias de `prepa copie`. Sorties dans `data/generated/` :
`copie_<slug>_<provider>.md` (à publier) + `analyse_*.md` (audit question → jury) + `.meta.json`.

## Niveaux de préparation (benchmark)

Quatre paliers **cumulatifs**, le levier expérimental principal :

| Niveau | L'IA-candidate a… |
|--------|-------------------|
| `touriste` | rien préparé (modèle nu) |
| `programme` | appris le programme |
| `annales` | + s'est entraînée sur les annales passées |
| `jury` | + lu le rapport de jury de l'épreuve (seul palier qui produit un *corrigé*) |

## Modèles

`--provider opus` (défaut, `claude-opus-4-8`), `sonnet`, `haiku`, `opus-fast`.
`--effort low|medium|high|xhigh|max` (défaut `high` ; `xhigh`/`max` réservés à Opus).

Fournisseurs compatibles OpenAI (`openai`, `gemini`, `mistral`, `deepseek`, `zai`, `nvidia`,
`kimi`), avec 3 paliers `-small|-medium|-large` chacun ; leurs PDF passent d'abord par l'OCR
Mistral. Liste complète des variantes, tarifs et clés `.env` : voir **CLAUDE.md**.

## Pour aller plus loin

- **CLAUDE.md** — architecture, couche LLM, registre des fournisseurs, détails API.
- **docs/BAREME.md** — grille de notation 6+1 critères /20 (doctrine X/X-ENS).
- **docs/BILAN.md** — synthèse des campagnes.
- **INVENTAIRE.md** — état du corpus fichier par fichier.
- **frontend/README.md** — interface Next.js (catalogue, auth, tuteur SSE).

> Réforme 2021 : programme 2013 pour les sessions ≤ 2022, 2021 au-delà (résolu automatiquement).
