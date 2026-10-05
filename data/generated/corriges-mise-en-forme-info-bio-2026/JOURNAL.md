# Lot informatique et bio / SVT 2026

Écriture R2 du 2026-10-05, vingt-cinq clés demandées, Markdown seulement, mêmes clés.
Règles : `appliquer` de `bellecopie mettre-en-forme`, commit `fedd2a3`
(`fedd2a39d6c15b74e2f4669434cb7a1242eac196`) sur `cursor/mise-en-forme-corriges-40a4`
(PR #128, motif `**Question Qn**` compris). Branche de journal prise sur `master`.
Les PR #94 et #128 ne sont pas fusionnées. `sync_docs_to_r2` n'a pas été lancé.

## PDF et annales

Chaque clé a un PDF jumeau. Aucun PDF n'a été réécrit (ETag inchangé).
`annales/` n'a pas été touché.

## Clés sautées

Les vingt-cinq clés demandées étaient présentes. Aucune absente.

Deux clés du lot sont laissées intactes (protégées). En-têtes relus après le lot,
identiques à ceux d'avant :

- `copies/agro-veto/tb/algorithmique-et-informatique/2026/claude-code.md`
  — 55 652 octets, `text/markdown; charset=utf-8`, ETag `657c1381a61d8afb6056e5c0bd9e97a5`
- `copies/x-ens/mpi/informatique-c/2026/opus.md`
  — 48 544 octets, `text/markdown; charset=utf-8`, ETag `464bbd6b46096ace8524b2687a1db656`

Les quatre autres clés du JSON de corrections ponctuelles n'ont pas bougé non plus
(mêmes longueurs et ETag qu'avant ce lot).

## Déjà en forme

Deux clés avaient déjà reçu `appliquer` au lot physique / SI (batch 2).
Le passage `fedd2a3` ne change aucun octet ; elles ont tout de même été réécrites
et relues. MD5 avant = MD5 après. Les compteurs d'encadrés, de `d` romain et de
nombres SI de ce passage sont à zéro ; les titres déjà posés sont toujours lus
(56 et 24 questions).

- `copies/ccinp/pc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md`
- `copies/ccinp/tpc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md`

## Titres non reconnus

La règle convertit une ligne qui n'est que `**Question n**`, `**Question Qn**` ou `### Qn`.
Aucun numéro n'est inventé. Le TeX n'est pas réparé. Aucune question sans phrase
n'a été signalée (`sans_justification` vide sur les vingt-cinq fichiers).

- `copies/x-ens/mp/informatique-a/2026/opus.md` — titres `**Question I.1**`
  (partie en romain devant le numéro) : 19 lignes en gras
  (I.1–I.10, II.1–II.6, III.1, III.2, III.8) et 6 lignes sans gras
  (`Question II.7`, `Question III.3` à `Question III.7`).
  Zéro titre `### Question`, zéro encadré. Un nombre SI. Le fond est inchangé.
- `copies/agro-veto/bcpst/biologie/2026/claude-code.md` — épreuve de synthèse,
  aucun titre de question. Zéro encadré, 13 nombres SI.
- `copies/mines-ponts/mp/informatique-commune/2026/claude-code.md` —
  `**Questions 8 et 9**` et les lignes `**Q8 — …**` (libellé dans le gras)
  restent en gras. Dix-neuf autres titres sont passés en `### Question`.
- `copies/agro-veto/tb/biotechnologies/2026/claude-code.md` —
  `**Question 12 — question rédactionnelle**` reste en gras.
- `copies/ccinp/tsi/informatique/2026/claude-code.md` — cinq lignes `**Q Q Q**`
  déjà présentes avant ce lot (en-tête de tableau illisible). Elles ne sont pas reconstruites.

`copies/agro-veto/bcpst/svt/2026/claude-code.md` numérote 1–11 puis repart à 1–13
(deux parties). L'ordre du fichier est conservé.

## MD5

Sauvegarde locale avant chaque `put`. MD5 relu = octets envoyés = ETag (objet simple).
Un second `get` après les vingt-cinq écritures confirme les mêmes empreintes.
`Content-Type` exactement `text/markdown`. Aucun échec.

| Clé | MD5 avant | MD5 après (relu) | Questions | Encadrés | d romain | Nombres SI |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| `copies/agro-veto/bcpst/modelisation-mathematique-et-informatique/2026/claude-code.md` | `342446ed533d693ff22b414f31dec819` | `87c20b96be1f7825516a9b1772034bc5` | 81 | 78 | 1 | 68 |
| `copies/banque-pt/pt/informatique-et-modelisation/2026/claude-code.md` | `28e2b0a227951623cba592769b170aa5` | `e1eccec0eab555f56397cedb23df765f` | 50 | 37 | 108 | 36 |
| `copies/ccinp/mp/informatique/2026/claude-code.md` | `afdc4e6b913fdb3b5cc932563e1c1510` | `647093e70836cc77ee5ee1a90459cee8` | 41 | 27 | 0 | 6 |
| `copies/ccinp/mpi/informatique/2026/claude-code.md` | `e9dc33f3bd87ea079a0be280b66a890f` | `efd907b0f03ea127daf9a8e5f570c7ea` | 41 | 37 | 1 | 38 |
| `copies/ccinp/pc/informatique/2026/claude-code.md` | `1ab6cc31a7814d7c5441558f9780bafc` | `ae62e62f8c1ee57b6cceaf5a50db6a4e` | 33 | 23 | 2 | 13 |
| `copies/ccinp/psi/informatique/2026/claude-code.md` | `a041b6a8dcd9c667c59ffde3090221bb` | `148de4b3a5348eca8473e3123661fb50` | 33 | 22 | 0 | 11 |
| `copies/ccinp/tpc/informatique/2026/claude-code.md` | `01a936f2d551305586e15211c2f26035` | `dad48672c28ca7b8f50bf88fe078c17b` | 27 | 14 | 1 | 7 |
| `copies/ccinp/tsi/informatique/2026/claude-code.md` | `5d5e64d76ba6381f8787a3d27f5384ce` | `74b4fb94d3bce1d054141ba92eb38f07` | 27 | 16 | 1 | 14 |
| `copies/ccinp/psi/modelisation-et-ingenierie-numerique/2026/claude-code.md` | `45267b19281bf067087751d945cd8dbe` | `b2bad521ccfd92df1a772e5af0a5843a` | 46 | 43 | 35 | 255 |
| `copies/ccinp/tsi/modelisation/2026/claude-code.md` | `651ccace129d8c102d020c30bc062222` | `304ed0c1e708649d816ca54ffffcf7a2` | 52 | 52 | 34 | 50 |
| `copies/ccinp/pc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md` | `b97133586eb33300ad87ac393fbff429` | `b97133586eb33300ad87ac393fbff429` | 56 | 0 | 0 | 0 |
| `copies/ccinp/tpc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md` | `9f88be49e7f4a0623d47758051e93936` | `9f88be49e7f4a0623d47758051e93936` | 24 | 0 | 0 | 0 |
| `copies/centrale-supelec/mp/informatique/2026/claude-code.md` | `a9e77a38a24bec573ea049a38564fdfd` | `5646c38e73ee6ec95c9fd64cbe2892d1` | 43 | 35 | 1 | 92 |
| `copies/centrale-supelec/mpi/informatique/2026/claude-code.md` | `5c649ef943683cfc6df46b84043bfa0d` | `9fa3cd32a29a24b6865dcb1acdcc8b8c` | 41 | 13 | 1 | 1 |
| `copies/mines-ponts/mp/informatique-commune/2026/claude-code.md` | `39225e55065c8b7c317aeab945c14bb3` | `995771af1005d19e61e6db70637b03d9` | 19 | 12 | 0 | 24 |
| `copies/mines-ponts/mp/informatique/2026/claude-code.md` | `b4067cc724d009be79570098414df1eb` | `ecd187925100b566c8677ff6916595b0` | 30 | 28 | 0 | 35 |
| `copies/mines-ponts/mpi/informatique-1/2026/claude-code.md` | `c861e11aa3bfe0fcfa5978a3b47e82a4` | `5146bd2e5661bb6de5c64d91b1374614` | 30 | 29 | 0 | 30 |
| `copies/mines-ponts/mpi/informatique-2/2026/claude-code.md` | `ea58c42afd5ac45baa275ef681f3dd5c` | `f49b9088ed5b1fa7ba03d76cbfa8f310` | 38 | 23 | 1 | 32 |
| `copies/x-ens/mp/informatique-a/2026/opus.md` | `37e9d0b6e20e647536f819497c38c483` | `3ce27348c1a900f190fc5d1e493b533d` | 0 | 0 | 0 | 1 |
| `copies/x-ens/mp/informatique-b/2026/opus.md` | `92bdb1b78ed2134fcb581c9bebcb07c0` | `0548506bdca90301d25ce657cb35416f` | 16 | 13 | 1 | 0 |
| `copies/agro-veto/bcpst/biologie/2026/claude-code.md` | `d3dbf0d9b199e82b5d6cefc15987f6b6` | `666bd10db44d08275b599ac972451ddd` | 0 | 0 | 0 | 13 |
| `copies/agro-veto/bcpst/svt/2026/claude-code.md` | `2e91b5d11526dda09c62bb0f2d53e11c` | `3b302585e273f86c56ce7816344eab74` | 24 | 6 | 2 | 74 |
| `copies/agro-veto/tb/biotechnologies/2026/claude-code.md` | `866a30f3d833db1baa36059bfd2fe566` | `dca54a73c12e209534081d8159ef6b55` | 28 | 9 | 3 | 45 |
| `copies/agro-veto/tb/svt/2026/claude-code.md` | `40c4f0dcab1572766d2483c279c25a04` | `9e472ef00106ca9da2bd424a86f2a2be` | 40 | 9 | 5 | 39 |
| `copies/g2e/bcpst/biologie/2026/claude-code.md` | `aa51296fe2a8f482cff595e2c9a9f05d` | `79f0ab8081ab7687d7cd4c982e4cc8ed` | 50 | 9 | 1 | 160 |

Les deux lignes dont le MD5 ne change pas sont les clés déjà en forme (encadrés de ce passage : 0).

## Échecs

Aucun. Vingt-cinq clés écrites, deux clés du lot sautées (protégées), zéro échec MD5.
