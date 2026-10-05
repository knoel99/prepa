# Repasse — titres `Question Qn`

Écriture R2 du 2026-10-05, deux clés seulement, Markdown seul.
Règle corrigée : commit `fedd2a3` sur `cursor/mise-en-forme-corriges-40a4` (PR #128).
`**Question Q1**` devient `### Question Q1`. Le `Q` écrit est conservé.
Pas de fusion dans `master`, pas de `sync_docs_to_r2`, pas de PDF, pas d'`annales/`.
Les six clés protégées n'ont pas été écrites.

Le premier passage (batch 1) n'avait pas reconnu ces titres : aucun encadré n'avait été posé.
Cette repasse encadre le dernier résultat de chaque question, sans réécrire le fond.
Le `d` romain et les nombres SI, déjà appliqués, ne bougent plus (0 nouvelle substitution).

| Clé | MD5 avant | MD5 après (relu) | Questions | Encadrés |
| --- | --- | --- | ---: | ---: |
| `copies/ccinp/mp/physique-chimie/2026/claude-code.md` | `fb64dcead4ccff8e8bc1b1fd13f59dae` | `44a8f40e372badc591da758cb5f99cfc` | 33 | 33 |
| `copies/centrale-supelec/mp/physique-chimie-1/2026/claude-code.md` | `5fc0531fc38cc4b2a1516b18cf8459c8` | `e24ad079eefd04359b53e0e6923c02d7` | 46 | 44 |

Premiers titres : `### Question Q1`, `### Question Q2`, `### Question Q3`.
Aucun `**Question` restant. Ordre conservé. Aucune question sans phrase signalée.
MD5 relu = octets envoyés = ETag. Second `get` identique. `Content-Type` : `text/markdown`.
Aucun échec.

