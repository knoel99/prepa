# Archive Fable 5 — 2026-06-15

Corrigés, analyses, méta et évaluations produits avec **Claude Fable 5**, mis de côté.

Motif : l'API de génération Fable est coupée (non régénérable), et le corpus a changé de base
(annales Maths A 2010–2021 téléchargées, niveau `jury` rendu **cumulatif**). Les runs Fable, faits
sur l'ancienne base, ne sont plus comparables aux nouveaux et sont donc retirés de l'analyse
(`prepa graphiques` découvre les runs par glob de `data/generated/corriges/` — déplacer suffit à les exclure).

Contenu :
- `corriges/` — `corrige_*_fable*.{md,meta.json,pdf}` + `analyse_*_fable*.md`
- `evaluations/` — `evaluation_*_fable*.{json,md}` (juge opus)

Pour réintégrer : remonter les fichiers dans `data/generated/corriges/` et `data/generated/evaluations/`.
