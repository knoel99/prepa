# Repasse X-ENS PC chimie A 2026 — titres `(*)`

Écriture R2 du 2026-10-05, une seule clé, Markdown seulement.
Règles : `appliquer` de `bellecopie mettre-en-forme`, commit `5dad233`
(`5dad233a7ab895ad5078fd07a1ef3a1f1c92645e`) sur `cursor/mise-en-forme-corriges-40a4`
(PR #128). La règle ajoutée après `fedd2a3` reconnaît

`**Question N** (*)`

(espaces optionnels, astérisque écrit `(*)` ou `(\*)`, N numérique, `Question Qn` compris)
et le réécrit en

`### Question N (*)`

Le marqueur est recopié hors du gras. Aucun numéro n'est inventé.
Les PR #94 et #128 ne sont pas fusionnées. `sync_docs_to_r2` n'a pas été lancé.

## Clé

`copies/x-ens/pc/chimie-a/2026/claude-code.md`

Sauvegarde locale avant le `put`. MD5 relu = octets envoyés = ETag.
Un second `get` confirme la même empreinte. `Content-Type` : `text/markdown`.

| | MD5 | Octets |
| --- | --- | ---: |
| avant | `b5d04eee7d681f314a816c24991404f1` | 66 278 |
| après | `d9f7e87fbc0da2c8aff16f0f56fb99e2` | 66 334 |

Les dix lignes en gras sont devenues des titres :

- `### Question 6 (\*)`
- `### Question 7 (\*)`
- `### Question 12 (\*)`
- `### Question 16 (\*)`
- `### Question 22 (\*)`
- `### Question 33 (\*)`
- `### Question 41 (\*)`
- `### Question 54 (\*)`
- `### Question 56 (\*)`
- `### Question 57 (\*)`

Plus aucune ligne `**Question` dans le fichier. 56 questions lues, dans l'ordre du fichier.
Aucune question sans phrase.

## Encadrés de ce passage

Les dix blocs sont maintenant des questions à part. La règle d'encadré, déjà en place,
pose `\boxed{}` sur la dernière égalité du bloc quand il n'y a pas de carré.
Sept égalités déjà écrites sont encadrées ; le `d` romain et les nombres SI ne bougent pas
(0 et 0 sur ce passage). Le TeX n'est pas réparé.

## PDF

Le PDF jumeau n'a pas été réécrit (ETag `5d7b3f5a995a3072de59d0a9ed88bae7`, 379 865 octets).
`annales/` n'a pas été touché. Aucune autre clé `copies/` n'a été écrite.

## Échecs

Aucun.
