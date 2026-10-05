# Lot chimie 2026

Écriture R2 du 2026-10-05, huit clés demandées, Markdown seulement, mêmes clés.
Règles : `appliquer` de `bellecopie mettre-en-forme`, commit `fedd2a3`
(`fedd2a39d6c15b74e2f4669434cb7a1242eac196`) sur `cursor/mise-en-forme-corriges-40a4`
(PR #128, motif `**Question Qn**` compris). Branche de journal prise sur `master`.
Les PR #94 et #128 ne sont pas fusionnées. `sync_docs_to_r2` n'a pas été lancé.

## PDF et annales

Chaque clé a un PDF jumeau. Aucun PDF n'a été réécrit. `annales/` n'a pas été touché.

## Clés sautées

Les huit clés demandées étaient présentes. Aucune absente.

Clé du lot laissée intacte (protégée, correction ponctuelle du trait d'union
aldolisation-crotonisation). En-tête relu après le lot :
166 299 octets, `Content-Type: text/markdown; charset=utf-8`,
ETag `605058a8b462ac940148473e6276d84e`.

- `copies/mines-ponts/pc/chimie/2026/claude-code.md`

Les autres clés du JSON de corrections ponctuelles n'ont pas été écrasées par ce lot.
Leur `Content-Type` reste `text/markdown; charset=utf-8`, sauf la clé SI déjà
réécrite au lot précédent (titres seuls, ETag inchangé
`62e438a97fda91c0100ee7d5b2e00e04`) :

- `copies/x-ens/mpi/informatique-c/2026/opus.md`
- `copies/agro-veto/tb/algorithmique-et-informatique/2026/claude-code.md`
- `copies/ccinp/mp/sciences-industrielles/2026/claude-code.md`
- `copies/x-ens/mp/maths-a/2022/sonnet-programme.md`
- `copies/x-ens/mp/maths-a/2022/haiku-annales.md`

## Titres non reconnus

La règle convertit une ligne qui n'est que `**Question n**`, `**Question Qn**` ou `### Qn`.
Deux fichiers gardent des titres en gras ; aucun numéro n'est inventé, le TeX n'est pas réparé.

- `copies/ccinp/tpc/chimie/2026/claude-code.md` — 49 lignes
  `**Question N Stratégie.**` avec la phrase de stratégie dans le gras.
  Zéro titre `### Question`, zéro encadré. Les nombres SI sont appliqués (142).
  Chaque titre porte déjà sa phrase : ce n'est pas une question vide.
- `copies/x-ens/pc/chimie-a/2026/claude-code.md` — 10 lignes
  `**Question N** (*)` laissées telles quelles :
  6, 7, 12, 16, 22, 33, 41, 54, 56, 57.
  Les 46 autres titres sont passés en `### Question`. L'ordre du fichier est conservé.

Aucune question sans phrase n'a été signalée (`sans_justification` vide sur les huit fichiers).
L'ordre des numéros reconnus est celui du fichier.

## MD5

Sauvegarde locale avant chaque `put`. MD5 relu = octets envoyés = ETag (objet simple).
Un second `get` après les huit écritures confirme les mêmes empreintes.
Contrôle d'en-tête ultérieur : les huit ETag égalent encore le MD5 d'après,
`Content-Type` exactement `text/markdown`. Aucun échec.

| Clé | MD5 avant | MD5 après (relu) | Questions | Encadrés | d romain | Nombres SI |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| `copies/agro-veto/bcpst/chimie/2026/claude-code.md` | `042848bd680290e3369ad4ce6d91f68b` | `f952a379dc7318908fcb6dd78d33f4a4` | 44 | 40 | 8 | 229 |
| `copies/ccinp/pc/chimie/2026/claude-code.md` | `edfc8bc73885fb06da849ca8c8b1225c` | `f1188e2f98f09542d8d47d2e9f0d76c7` | 50 | 43 | 0 | 256 |
| `copies/ccinp/tpc/chimie/2026/claude-code.md` | `9bd1c63980dfed6689d3f6d383b334a8` | `18b604437a9089ff97dc419da1dcee59` | 0 | 0 | 0 | 142 |
| `copies/centrale-supelec/pc/chimie/2026/claude-code.md` | `6fbc4a1eaf93fdcfd39fb7c3a3a04c65` | `7833da5b2a4addf5d78437579ba56890` | 48 | 41 | 14 | 276 |
| `copies/g2e/bcpst/chimie/2026/claude-code.md` | `7d6686b30f86a2ee9c351348e7aa6bcb` | `6a7aec8f1b3568e02690df81152f12cd` | 33 | 30 | 0 | 114 |
| `copies/mines-ponts/mp/chimie/2026/claude-code.md` | `a7b86dbb1b3629d0e019f3a95dd097fe` | `e335095f4cef455907ff50a219724ec1` | 26 | 23 | 10 | 226 |
| `copies/mines-ponts/psi/chimie/2026/claude-code.md` | `5ed8c788859cb0c09da98a090acc0c7e` | `b3553086af8635763fe1f0c493d81403` | 26 | 23 | 5 | 230 |
| `copies/x-ens/pc/chimie-a/2026/claude-code.md` | `450eaac196300db8694be5eb1f11c806` | `b5d04eee7d681f314a816c24991404f1` | 46 | 37 | 20 | 93 |

## Échecs

Aucun. Huit clés écrites, une clé du lot sautée (protégée), zéro échec MD5.
