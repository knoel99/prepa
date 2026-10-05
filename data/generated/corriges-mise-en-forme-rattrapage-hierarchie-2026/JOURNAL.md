# Rattrapage hiérarchie 2026

Passe du 2026-10-05, titres seulement, sur les clés 2026 déjà publiées
avant le lot lettres et maths. Règle `813820a`
(`813820a642b06b3582573d1c687491dea558d147`) sur
`cursor/mise-en-forme-corriges-40a4` (PR #128, non fusionnée).
Seule `_titres_questions` est appliquée : parties et `I —` en `##`,
questions en `###`, sous-questions `(a)` / `1.1` en `####`.
Pas d'encadré, pas de `d` romain, pas de nombre SI, pas de réparation de TeX.
Le corps qui n'est pas un titre n'est pas réécrit. Une phrase collée au gras
d'un intitulé en sort, inchangée.

`sync_docs_to_r2` n'a pas été lancé. Les PR #94 et #128 ne sont pas fusionnées.
PDF jumeaux : ETag et taille inchangés. `Content-Type` : `text/markdown`.
Second `get` confirmé. Zéro échec MD5. Sauvegarde locale = objet R2 avant écriture.

`copies/ccinp/mp/sciences-industrielles/2026/claude-code.md` n'a pas été
réécrite : la passe titres ne changeait rien. ETag inchangé
`62e438a97fda91c0100ee7d5b2e00e04`. Les cinq autres clés protégées sont hors lot.

238 sous-questions passées de `###` à `####`. 289 intitulés de partie promus en `##`.

## Lot A — sous-questions

Neuf clés. `ccinp/mp/physique` reçoit aussi sept parties en `##`.

| Clé | MD5 avant | MD5 après | `##` | `####` |
| --- | --- | --- | ---: | ---: |
| `copies/agro-veto/bcpst/modelisation-mathematique-et-informatique/2026/claude-code.md` | `87c20b96be1f7825516a9b1772034bc5` | `afe4bc071ed859ae322fce2ee2431163` | +0 | +66 |
| `copies/banque-pt/pt/maths-a/2026/claude-code.md` | `476138a559595d947a6d8d91c8256a8a` | `07a963d1c2a19b6a2446fca15d9e7b16` | +0 | +22 |
| `copies/banque-pt/pt/sciences-industrielles-c/2026/claude-code.md` | `9f3d9834fa757165637fe70bec20c314` | `10066eb8bd30cffb929c3267b0ebd202` | +0 | +19 |
| `copies/ccinp/mp/maths-2/2026/claude-code.md` | `2d95c6823fb0f7ad6c1bdae20a524f0b` | `12310472850f76647998116e671802e0` | +0 | +6 |
| `copies/ccinp/mp/physique/2026/claude-code.md` | `a0f7ca1ed5d3c2f70c20667e8e4de3e4` | `11962c2ebd2a007362f781706dab0f04` | +7 | +36 |
| `copies/e3a-polytech/mp/maths/2026/claude-code.md` | `4f2a8329cf5b65f4269c17e09ab5be3d` | `060b0c300c33e70db4496cdfb40dbb08` | +0 | +23 |
| `copies/x-ens/mp/maths-a/2026/opus.md` | `7580fa8e1191ac8091e8ff5a79502e5d` | `809599100496c64e21ae165cab1e3a82` | +0 | +6 |
| `copies/x-ens/pc/physique-b/2026/claude-code.md` | `2e0f9ccaac1cafed5f57285f3474d1e0` | `2a7169f2abc7e1212e9dfd2895ad88ff` | +0 | +12 |
| `copies/x/mp/physique-et-si/2026/opus.md` | `3860f50d62c388dd7ae658e643399bab` | `78605b6c5ea03a946eb15544f1558c9d` | +0 | +23 |

## Lot B — parties et autres titres

Quarante-deux clés. Le repérage au gras `**Partie**` / `**I —**` en donnait
trente-huit hors du lot A ; la règle en ajoute quatre dont l'intitulé était
une ligne nue ou un reste de titre (`biotechnologies`, `maths-b` Banque PT,
modélisation TSI, chimie A). Une clé déjà conforme n'est pas réécrite.

| Clé | MD5 avant | MD5 après | `##` | `####` |
| --- | --- | --- | ---: | ---: |
| `copies/agro-veto/tb/biotechnologies/2026/claude-code.md` | `6146697135b14917dd22791cfc9e1f4b` | `72457045d5d319399d4e332cadb043f6` | +3 | +0 |
| `copies/ats/ats/physique/2026/claude-code.md` | `809d6838e384a2ce0768e119125c5069` | `55677cd4a013f2b25a5b45526f92f20a` | +3 | +0 |
| `copies/banque-pt/pt/maths-b/2026/claude-code.md` | `93f05a2f11cbb3650801c84e32fb44f1` | `2ca2059f0f51b593e8ce195b9830f090` | +8 | +0 |
| `copies/banque-pt/pt/physique-b---chimie/2026/claude-code.md` | `3c8646ccbb6f4c89b089934325118c28` | `66292b94348b8e560119e7a39a863658` | +2 | +25 |
| `copies/ccinp/mp/physique-chimie/2026/claude-code.md` | `44a8f40e372badc591da758cb5f99cfc` | `bfe242082750db2b4180a64d8c9228ab` | +5 | +0 |
| `copies/ccinp/mpi/informatique/2026/claude-code.md` | `efd907b0f03ea127daf9a8e5f570c7ea` | `c1ec308827862f83ab5e8e40b3a6352f` | +6 | +0 |
| `copies/ccinp/mpi/physique-chimie/2026/claude-code.md` | `8e349cc71c3af3fdc45a12c78586dcfa` | `71b61161da392ed076f85520702c0c25` | +4 | +0 |
| `copies/ccinp/pc/chimie/2026/claude-code.md` | `f1188e2f98f09542d8d47d2e9f0d76c7` | `bd23dcdf41f5d454cd1a9479864736de` | +16 | +0 |
| `copies/ccinp/pc/maths/2026/claude-code.md` | `ad0c55ede5d769adb645e10caa1cd7a9` | `b43054245e022f8754ac9452f2cec494` | +9 | +0 |
| `copies/ccinp/pc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md` | `b97133586eb33300ad87ac393fbff429` | `86eb4943a4cfd699e7ba337a3f73cda8` | +5 | +0 |
| `copies/ccinp/pc/physique/2026/claude-code.md` | `78d838c0047975884c59b34d75f5ae59` | `8314c27abedb80e514d9f305959baf42` | +4 | +0 |
| `copies/ccinp/psi/modelisation-et-ingenierie-numerique/2026/claude-code.md` | `b2bad521ccfd92df1a772e5af0a5843a` | `90b35ae8ae533f8fcca4c9802b8b744a` | +3 | +0 |
| `copies/ccinp/psi/physique-chimie/2026/claude-code.md` | `5f89fabbfe30782d82e3a0f018f3d0e8` | `4d60d682407d53dbc5cbce4c6bbf6796` | +2 | +0 |
| `copies/ccinp/psi/sciences-industrielles/2026/claude-code.md` | `6091222c0a7adda196693a72187d7425` | `a5a4f55d72c9e7e2fe975516655832cd` | +4 | +0 |
| `copies/ccinp/tpc/chimie/2026/claude-code.md` | `f8a6e1d8e5a7d93397cd8bcf5a96e0e4` | `2b7a6125a8685b299a12af3a9df7205a` | +16 | +0 |
| `copies/ccinp/tpc/informatique/2026/claude-code.md` | `dad48672c28ca7b8f50bf88fe078c17b` | `cebb32f6be7af26136da1c71e918e3d7` | +7 | +0 |
| `copies/ccinp/tpc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md` | `9f88be49e7f4a0623d47758051e93936` | `771c955e6ec39492c368d98ecd2b4f3d` | +4 | +0 |
| `copies/ccinp/tpc/physique/2026/claude-code.md` | `55f2708e80d4cd5ffc723d2cd530d88c` | `16ae81a954e8de24194c4227457a1cea` | +8 | +0 |
| `copies/ccinp/tsi/informatique/2026/claude-code.md` | `74b4fb94d3bce1d054141ba92eb38f07` | `f9dd2bb5510b582a94bf94f289fe3807` | +7 | +0 |
| `copies/ccinp/tsi/modelisation/2026/claude-code.md` | `304ed0c1e708649d816ca54ffffcf7a2` | `36a2e2dab53e5aebb2d6bd98d427e3b2` | +8 | +0 |
| `copies/ccinp/tsi/physique-chimie/2026/claude-code.md` | `fc115635e626911373ffaac3e9faada1` | `e9810a06d0566bc3e9af278cb2be53cb` | +9 | +0 |
| `copies/ccinp/tsi/sciences-industrielles/2026/claude-code.md` | `d5d6fba550de021049a640b6a9b8f996` | `9172f9f31a4ba31b8ec8451b2c1e7af5` | +2 | +0 |
| `copies/centrale-supelec/mp/informatique/2026/claude-code.md` | `5646c38e73ee6ec95c9fd64cbe2892d1` | `85d576965edc488696df4fc46f0a0c7a` | +9 | +0 |
| `copies/centrale-supelec/mp/maths-1/2026/claude-code.md` | `9a25c637b37e4e3088edd51252ad2d0b` | `a25ae997b3f6306dd47ba1498d0a6f90` | +9 | +0 |
| `copies/centrale-supelec/mp/maths-2/2026/claude-code.md` | `6412884f79c8a50a89c7649cccce0da9` | `7411f73ea97638818714ed02f8c4c779` | +10 | +0 |
| `copies/centrale-supelec/mp/physique-chimie-1/2026/claude-code.md` | `e24ad079eefd04359b53e0e6923c02d7` | `04efa4f919a28c3ef04292f150e1bb26` | +7 | +0 |
| `copies/centrale-supelec/mp/physique-chimie-2/2026/claude-code.md` | `69f304e90d0d02f82ec5dce272bd4921` | `5cb7ba3767372bc14cce3223f6db4d85` | +5 | +0 |
| `copies/centrale-supelec/mpi/informatique/2026/claude-code.md` | `9fa3cd32a29a24b6865dcb1acdcc8b8c` | `cb673b02d32890fc5aac48f21a99f360` | +8 | +0 |
| `copies/centrale-supelec/mpi/physique-chimie-1/2026/claude-code.md` | `8ba26f8103e8f0f0ce779acac932293f` | `7797340022914dc77be9734a274cd1b3` | +9 | +0 |
| `copies/centrale-supelec/mpi/physique-chimie-2/2026/claude-code.md` | `91d7f3a0454074ba8680664c9f785f25` | `e0b259a5ebb9cd315c20d9add7cfdcad` | +6 | +0 |
| `copies/centrale-supelec/pc/chimie/2026/claude-code.md` | `7833da5b2a4addf5d78437579ba56890` | `6f92fdf707edcf5fdc85fa23848c5669` | +8 | +0 |
| `copies/centrale-supelec/pc/physique-1/2026/claude-code.md` | `ef64ba36b4c1a15bb9c0e6c0a24d0cc2` | `7745257ceae8de8a54034bf87263b8cf` | +12 | +0 |
| `copies/centrale-supelec/pc/physique-2/2026/claude-code.md` | `f94fa27780e9e7085e527e1ea840b157` | `4002cf503add51e1be0c3e840d44ce66` | +2 | +0 |
| `copies/centrale-supelec/psi/physique-chimie-1/2026/claude-code.md` | `d9316ee7c2055b6ddb3d918a368bd46d` | `f8caa0c27692e217f599dc29f52dc3b1` | +9 | +0 |
| `copies/centrale-supelec/psi/physique-chimie-2/2026/claude-code.md` | `62f6f994b04411259d8a2c706f013fa4` | `9ec8c39ab7cc8c8d857ed094bda92857` | +6 | +0 |
| `copies/centrale-supelec/tsi/physique-chimie-1/2026/claude-code.md` | `a2055511ff8006db072bc12540bde0f9` | `25ef8f8680898e3f3457e69d48122230` | +8 | +0 |
| `copies/centrale-supelec/tsi/physique-chimie-2/2026/claude-code.md` | `253334da9e29556a06d59ba4fd2175ba` | `729a664ee6338c0c6aa8e24031456bc2` | +5 | +0 |
| `copies/e3a-polytech/mpi/physique-chimie/2026/claude-code.md` | `5879678b13b9aa0c7427f878b48170ce` | `7808d69cc31e0922d9497a3a94e84f8c` | +5 | +0 |
| `copies/e3a-polytech/pc/physique-chimie/2026/claude-code.md` | `62df2419924f17f87836073099256165` | `195997176334fbb7ab615bc90d300a06` | +8 | +0 |
| `copies/e3a-polytech/psi/physique-chimie/2026/claude-code.md` | `d482edea54ad2ed93cdfbfb3f2d1b613` | `7f1e48f4fdc3f56e688ef2e8ab342fc5` | +8 | +0 |
| `copies/g2e/bcpst/biologie/2026/claude-code.md` | `79f0ab8081ab7687d7cd4c982e4cc8ed` | `d032d38519f412c83d63defbe4d4d6b7` | +10 | +0 |
| `copies/x-ens/pc/chimie-a/2026/claude-code.md` | `d9f7e87fbc0da2c8aff16f0f56fb99e2` | `c5ccd99bb8408a6c03167d1734984d18` | +3 | +0 |

## Titres encore non convertibles

La règle `813820a` ne les prend pas. Rien n'a été inventé.

- `**I.1.2 — …**`, `**I.1.3 — …**`, `**II.1.1 — …**` (CCINP PC modélisation) : le motif s'arrête à `I.1`, pas à `I.1.2`.
- `**Partie II — Ångström, Rydberg... et Bohr**` (E3A PC physique-chimie) : les points de suspension sont lus comme une phrase.
- Titres coupés par une formule : `**Q13. Condition sur** $K$ **pour…**`, `**Q19. Condition de contact…**`, `**Question 36 (** $\star$**)**`.
- Renvois : `**Q1** : …`, `**Q19** et l'énergie…`, `**Q1.11** (deux vues…)`.
- Commentaires : `**Questions discriminantes.**`, `**Questions à points rapides.**`.
- `**Q Q Q**` (CCINP TSI informatique), en-têtes de tableau.
- `**I** $= HClO$` et `**III** $= Cl^{-}$` : symbole chimique, pas une partie.

## Échecs

Aucun.
