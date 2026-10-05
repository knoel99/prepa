# Lot physique / SI 2026 — batch 2

Écriture R2 du 2026-10-05, clés identiques, Markdown seulement.
Règles : `appliquer` de `bellecopie mettre-en-forme`
(commit `92d992b` sur `cursor/mise-en-forme-corriges-40a4`, PR #128).
Même branche que le batch 1 (`cursor/corriges-physique-si-2026-5eb5`), prise sur `master`.
La lignée #94 / #128 n'est pas fusionnée, et `sync_docs_to_r2` n'a pas été lancé.
Les 18 clés du batch 1 n'ont pas été réécrites : leur ETag égale encore le MD5 d'après du batch 1.

## PDF et annales

Aucun PDF jumeau n'a été réécrit. `annales/` n'a pas été touché.

## Clés sautées

Les 36 clés demandées étaient toutes présentes. Aucune n'était protégée.
La clé thématique protégée n'a pas été écrasée
(son `Content-Type` reste `text/markdown; charset=utf-8`, signe qu'elle n'a pas été réécrite par ce lot) :

- `copies/ccinp/mp/sciences-industrielles/2026/claude-code.md`

Les cinq autres clés protégées n'ont pas été écrasées non plus.

## Titres non reconnus

La règle attend `**Question 1**` ou `### Q1` (identifiant commençant par un chiffre, ligne entière).
Deux fichiers ne matchent pas ; le `d` romain et les nombres SI y sont appliqués, aucun titre n'est inventé :

- `copies/agro-veto/tb/physique-chimie/2026/claude-code.md` — titres `**Question A1.1**`
- `copies/banque-pt/pt/physique-b---chimie/2026/claude-code.md` — titres `**Q1. …**` avec le libellé dans le gras

Aucune question sans phrase n'a été signalée par le formateur. L'ordre des numéros reconnus est celui du fichier.

## MD5

Sauvegarde locale avant chaque `put`. MD5 relu = octets envoyés = ETag.
Un second `get` après les trente-six écritures confirme les mêmes empreintes.
Aucun échec. `Content-Type` posé à `text/markdown`.

| Clé | MD5 avant | MD5 après (relu) | Questions | Encadrés | d romain | Nombres SI |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| `copies/agro-veto/bcpst/physique/2026/claude-code.md` | `9a097740221a42c8755100d75d371cdd` | `20a749806c3635027efa02c73caa427f` | 31 | 31 | 95 | 168 |
| `copies/agro-veto/tb/physique-chimie/2026/claude-code.md` | `f2c20f5c40b09b9293db02d1c8fe87cb` | `c4ba5638bc803b25c5e9c0c9c606a842` | 0 | 0 | 65 | 166 |
| `copies/ats/ats/physique/2026/claude-code.md` | `e5c5b3387bde5856ac3b1387867525eb` | `20f0c1d139c271fc365c9a5c57d0931c` | 45 | 44 | 101 | 174 |
| `copies/ats/ats/sciences-industrielles/2026/claude-code.md` | `04f6a64e17f250d59d9e4845fd2c1853` | `34d59eeb4a2c8f197a6e8daf04a33389` | 64 | 58 | 19 | 217 |
| `copies/banque-pt/pt/physique-a/2026/claude-code.md` | `2d7a559b7fbe6539c1d949ca9b2d3598` | `776bd14114f69b29bbf59f72519c5c91` | 50 | 48 | 47 | 213 |
| `copies/banque-pt/pt/physique-b---chimie/2026/claude-code.md` | `2f84c7324f41d063d6175298822936cd` | `3605c1369f6e494894f145beb0f3978c` | 0 | 0 | 3 | 100 |
| `copies/banque-pt/pt/physique-b---thermodynamique/2026/claude-code.md` | `0708c33a4f0d2c0a563f9fca2af99045` | `af9922762787e11c36ebc07559d987e6` | 30 | 24 | 41 | 57 |
| `copies/banque-pt/pt/sciences-industrielles-a/2026/claude-code.md` | `f382e9c6682f6451d3b387157dd736be` | `30ee2a17a091c3e467cab1becefa835d` | 48 | 43 | 53 | 214 |
| `copies/banque-pt/pt/sciences-industrielles-b/2026/claude-code.md` | `f851e7f53394f380ff4e4f349763d5f2` | `780f550a68b6dd55498a481fff1d9735` | 56 | 53 | 18 | 183 |
| `copies/banque-pt/pt/sciences-industrielles-c/2026/claude-code.md` | `5ebc482c39656c8ce5e54e6b749dea77` | `9f3d9834fa757165637fe70bec20c314` | 32 | 24 | 7 | 92 |
| `copies/ccinp/pc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md` | `0ce167fbb0a2cc96d04a9884d66451ca` | `b97133586eb33300ad87ac393fbff429` | 56 | 46 | 65 | 37 |
| `copies/ccinp/tpc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md` | `0507c547812e8fb727913f95368f107a` | `9f88be49e7f4a0623d47758051e93936` | 24 | 23 | 69 | 34 |
| `copies/ccinp/tpc/physique/2026/claude-code.md` | `62e52d135c6255432fdc163ec80938ba` | `55f2708e80d4cd5ffc723d2cd530d88c` | 53 | 50 | 89 | 75 |
| `copies/ccinp/tsi/physique-chimie/2026/claude-code.md` | `409fb66b058cabbc53e212488de4688d` | `fc115635e626911373ffaac3e9faada1` | 69 | 66 | 29 | 279 |
| `copies/ccinp/tsi/sciences-industrielles/2026/claude-code.md` | `b32a9c3fe98e272af2851d51d2bd0d1a` | `d5d6fba550de021049a640b6a9b8f996` | 58 | 56 | 20 | 105 |
| `copies/centrale-supelec/mpi/physique-chimie-1/2026/claude-code.md` | `7738b4e5c1496d422a9d58ce5a548bcc` | `8ba26f8103e8f0f0ce779acac932293f` | 43 | 43 | 70 | 115 |
| `copies/centrale-supelec/mpi/physique-chimie-2/2026/claude-code.md` | `a4051c976faeb6abe66d48cd0900ec06` | `32db9191d09ea9aa20e1f001bae26905` | 38 | 36 | 26 | 305 |
| `copies/centrale-supelec/pc/physique-1/2026/claude-code.md` | `c393dccc6deff0ca2aa28c3f5b610d33` | `6965427ba9ed5132b53ba3850ccdde3f` | 47 | 47 | 77 | 264 |
| `copies/centrale-supelec/pc/physique-2/2026/claude-code.md` | `008b2981538d815ca3e0c3d279900363` | `f94fa27780e9e7085e527e1ea840b157` | 43 | 42 | 24 | 138 |
| `copies/centrale-supelec/psi/physique-chimie-1/2026/claude-code.md` | `507cdb48ea8c2d67afc29eeef7127228` | `d9316ee7c2055b6ddb3d918a368bd46d` | 44 | 41 | 15 | 202 |
| `copies/centrale-supelec/psi/physique-chimie-2/2026/claude-code.md` | `99937db7c8a373e84261b2be9e9f3791` | `62f6f994b04411259d8a2c706f013fa4` | 45 | 45 | 75 | 203 |
| `copies/centrale-supelec/psi/sciences-industrielles/2026/claude-code.md` | `e7ec9b65388b0f62f70018fb0b11cdf2` | `e892bbb5858b827905fc8b2f4ff0d227` | 30 | 30 | 11 | 170 |
| `copies/centrale-supelec/tsi/physique-chimie-1/2026/claude-code.md` | `7aba070c19dacde028ec252bfd39e881` | `cd7c2097487afb9db9a1aa3d8831efed` | 51 | 47 | 59 | 246 |
| `copies/centrale-supelec/tsi/physique-chimie-2/2026/claude-code.md` | `8a556f8355ae520e6ab6f5d1db0035c7` | `253334da9e29556a06d59ba4fd2175ba` | 48 | 46 | 40 | 187 |
| `copies/centrale-supelec/tsi/sciences-industrielles/2026/claude-code.md` | `ba8c1ea1f08b21edfbc222196d073ac4` | `27fa84876d8c96b9027ec01598edeed7` | 37 | 33 | 50 | 240 |
| `copies/e3a-polytech/mp/physique-chimie/2026/claude-code.md` | `d1cc2a091ba18b7b1ef127e4a3a366cd` | `88c61e38cd62a96b9c3578232b5e4a6a` | 43 | 40 | 25 | 110 |
| `copies/e3a-polytech/mpi/physique-chimie/2026/claude-code.md` | `eec336dfeeefe0651d500b9ded1d7d9b` | `5879678b13b9aa0c7427f878b48170ce` | 37 | 33 | 11 | 111 |
| `copies/e3a-polytech/pc/physique-chimie/2026/claude-code.md` | `fe4abbf51badf5540ca5030426def97a` | `62df2419924f17f87836073099256165` | 43 | 36 | 22 | 87 |
| `copies/e3a-polytech/psi/physique-chimie/2026/claude-code.md` | `a8e9a6d16ca918c26540baa6c80eb3f9` | `d482edea54ad2ed93cdfbfb3f2d1b613` | 40 | 35 | 50 | 133 |
| `copies/g2e/bcpst/physique/2026/claude-code.md` | `72c772b75dcdf083340cc613d44c9c02` | `d7e5c1d130a443b3a2c3030ff930e847` | 51 | 50 | 130 | 150 |
| `copies/mines-ponts/mpi/physique-1/2026/claude-code.md` | `9109d53b0dce42002a924c698bd00814` | `7a92c14f65a3673dfec0c4f6d407b5dd` | 24 | 24 | 60 | 106 |
| `copies/mines-ponts/mpi/physique-2/2026/claude-code.md` | `4ec151bc65490aa7ee64e1cea0fbee0d` | `c548962a7b0184fae87a0bf9a14a1b4a` | 27 | 26 | 85 | 68 |
| `copies/mines-ponts/pc/physique-1/2026/claude-code.md` | `34fa04741d8c49f32af5be4d480b2b45` | `230ec5abdda730eda2f4f054cd8e3666` | 24 | 24 | 49 | 92 |
| `copies/mines-ponts/pc/physique-2/2026/claude-code.md` | `caa31e18519dfef3cfbf95a90ae82e6e` | `9d1a51849ff29b96f109dd34255066f3` | 35 | 35 | 134 | 90 |
| `copies/mines-ponts/psi/physique-2/2026/claude-code.md` | `dee07d5c61b30a4a450ba21980cb44ac` | `38e55e27491e12e41b1b80d8f2293519` | 40 | 39 | 74 | 12 |
| `copies/mines-ponts/psi/sciences-industrielles/2026/claude-code.md` | `f4d3f79ca47e6f6fe0e978e60a05188a` | `b01cc3f44b7d54a77c63a8ce9630e9be` | 35 | 30 | 31 | 109 |

## Extrait

`copies/agro-veto/bcpst/physique/2026/claude-code.md` : le premier titre de question
passe de `**Question …**` à `### Question …` quand le motif est reconnu.
Le fond n'est pas réécrit. Le TeX cassé n'est pas réparé.

## Échecs

Aucun. Trente-six clés écrites, zéro absente, zéro échec MD5.
Avec le batch 1, le périmètre physique / SI 2026 est couvert, hors clé protégée.

