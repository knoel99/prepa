# Rattrapage des titres 2026

Passe du 2026-10-05, titres seulement, sur les clés 2026 déjà réécrites
(maths pilote, physique/SI, chimie, chimie A, info/bio, SI CCINP).
Règles : `bellecopie mettre-en-forme`, commit `78a2c9b`
(`78a2c9badc530f98084f3f17280fc83825f1080f`) sur `cursor/mise-en-forme-corriges-40a4`
(PR #128). Les PR #94 et #128 ne sont pas fusionnées. `sync_docs_to_r2` n'a pas été lancé.
Le lot lettres n'est pas dans ce périmètre.

Seule `_titres_questions` est appliquée : pas de nouvel encadré, pas de `d` romain,
pas de nombre SI, pas de réparation de TeX. Une phrase qui suivait le gras reste le corps.

## Variantes ajoutées

- `**Question I.1**`, `**Question II.3**`, et `Question III.7` seul sur la ligne → `### Question I.n`
- `**Question A1.1**`, `**Question 1.(a)**`, `**Question 26-a**`, `**Q10.a)**`
- `**Q8 — libellé**`, `**Question 12 — question rédactionnelle**`, `**Q1. libellé**`
- `**Questions 8 et 9**`
- `**Question 1 Stratégie.**` suivi d'une phrase : le titre sort du gras, la phrase reste dessous
- `**Question 28 (question à prise d'initiative)**` et `(*)` déjà reconnu

## Clés écrites

Sauvegarde avant chaque `put`. MD5 relu = octets = ETag. Second `get` confirmé.
`Content-Type` : `text/markdown`. PDF jumeaux inchangés. Zéro échec.
`copies/x-ens/mp/informatique-a/2026/opus.md` n'a plus aucune ligne `**Question I.`.

| Clé | MD5 avant | MD5 après |
| --- | --- | --- |
| `copies/agro-veto/tb/biotechnologies/2026/claude-code.md` | `dca54a73c12e209534081d8159ef6b55` | `6146697135b14917dd22791cfc9e1f4b` |
| `copies/agro-veto/tb/physique-chimie/2026/claude-code.md` | `c4ba5638bc803b25c5e9c0c9c606a842` | `ff521dd9462207b0b74b9eaad2a8e735` |
| `copies/ats/ats/physique/2026/claude-code.md` | `20f0c1d139c271fc365c9a5c57d0931c` | `809d6838e384a2ce0768e119125c5069` |
| `copies/banque-pt/pt/maths-a/2026/claude-code.md` | `777002cd6d29bcb4fadc37bddf1ed95c` | `476138a559595d947a6d8d91c8256a8a` |
| `copies/banque-pt/pt/physique-b---chimie/2026/claude-code.md` | `3605c1369f6e494894f145beb0f3978c` | `3c8646ccbb6f4c89b089934325118c28` |
| `copies/ccinp/mp/maths-2/2026/claude-code.md` | `b51e2239afd620e8ea215cf5b05dd4ee` | `2d95c6823fb0f7ad6c1bdae20a524f0b` |
| `copies/ccinp/tpc/chimie/2026/claude-code.md` | `18b604437a9089ff97dc419da1dcee59` | `f8a6e1d8e5a7d93397cd8bcf5a96e0e4` |
| `copies/centrale-supelec/mp/maths-2/2026/claude-code.md` | `6d635ba5552411f1268d3b8c80034f5d` | `6412884f79c8a50a89c7649cccce0da9` |
| `copies/centrale-supelec/mp/physique-chimie-2/2026/claude-code.md` | `941ed749211ced815af386e2748798ae` | `69f304e90d0d02f82ec5dce272bd4921` |
| `copies/centrale-supelec/mpi/physique-chimie-2/2026/claude-code.md` | `32db9191d09ea9aa20e1f001bae26905` | `91d7f3a0454074ba8680664c9f785f25` |
| `copies/centrale-supelec/pc/physique-1/2026/claude-code.md` | `6965427ba9ed5132b53ba3850ccdde3f` | `ef64ba36b4c1a15bb9c0e6c0a24d0cc2` |
| `copies/centrale-supelec/tsi/physique-chimie-1/2026/claude-code.md` | `cd7c2097487afb9db9a1aa3d8831efed` | `a2055511ff8006db072bc12540bde0f9` |
| `copies/e3a-polytech/mp/maths/2026/claude-code.md` | `2bfae8a46546bd5cfb3533ec829901de` | `4f2a8329cf5b65f4269c17e09ab5be3d` |
| `copies/mines-ponts/mp/informatique-commune/2026/claude-code.md` | `995771af1005d19e61e6db70637b03d9` | `9035a6768d98c2f0f9342c5259f316b4` |
| `copies/x-ens/mp/informatique-a/2026/opus.md` | `3ce27348c1a900f190fc5d1e493b533d` | `12f267045f4b68f258f3662c01108ce5` |
| `copies/x-ens/mp/maths-a/2026/opus.md` | `ad9194ac588178481e59a98973f406d0` | `7580fa8e1191ac8091e8ff5a79502e5d` |

## Déjà en forme (0 changement)

85 clés relues, octets identiques, non réécrites.
`copies/ccinp/mp/sciences-industrielles/2026/claude-code.md` en fait partie :
rescan titres seulement, `split("\t")` inchangé.

- `copies/agro-veto/bcpst/biologie/2026/claude-code.md`
- `copies/agro-veto/bcpst/chimie/2026/claude-code.md`
- `copies/agro-veto/bcpst/modelisation-mathematique-et-informatique/2026/claude-code.md`
- `copies/agro-veto/bcpst/physique/2026/claude-code.md`
- `copies/agro-veto/bcpst/svt/2026/claude-code.md`
- `copies/agro-veto/tb/svt/2026/claude-code.md`
- `copies/ats/ats/sciences-industrielles/2026/claude-code.md`
- `copies/banque-pt/pt/informatique-et-modelisation/2026/claude-code.md`
- `copies/banque-pt/pt/maths-b/2026/claude-code.md`
- `copies/banque-pt/pt/maths-c/2026/claude-code.md`
- `copies/banque-pt/pt/physique-a/2026/claude-code.md`
- `copies/banque-pt/pt/physique-b---thermodynamique/2026/claude-code.md`
- `copies/banque-pt/pt/sciences-industrielles-a/2026/claude-code.md`
- `copies/banque-pt/pt/sciences-industrielles-b/2026/claude-code.md`
- `copies/banque-pt/pt/sciences-industrielles-c/2026/claude-code.md`
- `copies/ccinp/mp/informatique/2026/claude-code.md`
- `copies/ccinp/mp/maths-1/2026/claude-code.md`
- `copies/ccinp/mp/physique-chimie/2026/claude-code.md`
- `copies/ccinp/mp/physique/2026/claude-code.md`
- `copies/ccinp/mp/sciences-industrielles/2026/claude-code.md`
- `copies/ccinp/mpi/informatique/2026/claude-code.md`
- `copies/ccinp/mpi/physique-chimie/2026/claude-code.md`
- `copies/ccinp/pc/chimie/2026/claude-code.md`
- `copies/ccinp/pc/informatique/2026/claude-code.md`
- `copies/ccinp/pc/maths/2026/claude-code.md`
- `copies/ccinp/pc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md`
- `copies/ccinp/pc/physique/2026/claude-code.md`
- `copies/ccinp/psi/informatique/2026/claude-code.md`
- `copies/ccinp/psi/modelisation-et-ingenierie-numerique/2026/claude-code.md`
- `copies/ccinp/psi/physique-chimie/2026/claude-code.md`
- `copies/ccinp/psi/sciences-industrielles/2026/claude-code.md`
- `copies/ccinp/tpc/informatique/2026/claude-code.md`
- `copies/ccinp/tpc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md`
- `copies/ccinp/tpc/physique/2026/claude-code.md`
- `copies/ccinp/tsi/informatique/2026/claude-code.md`
- `copies/ccinp/tsi/modelisation/2026/claude-code.md`
- `copies/ccinp/tsi/physique-chimie/2026/claude-code.md`
- `copies/ccinp/tsi/sciences-industrielles/2026/claude-code.md`
- `copies/centrale-supelec/mp/informatique/2026/claude-code.md`
- `copies/centrale-supelec/mp/maths-1/2026/claude-code.md`
- `copies/centrale-supelec/mp/physique-chimie-1/2026/claude-code.md`
- `copies/centrale-supelec/mp/sciences-industrielles/2026/claude-code.md`
- `copies/centrale-supelec/mpi/informatique/2026/claude-code.md`
- `copies/centrale-supelec/mpi/physique-chimie-1/2026/claude-code.md`
- `copies/centrale-supelec/pc/chimie/2026/claude-code.md`
- `copies/centrale-supelec/pc/physique-2/2026/claude-code.md`
- `copies/centrale-supelec/psi/physique-chimie-1/2026/claude-code.md`
- `copies/centrale-supelec/psi/physique-chimie-2/2026/claude-code.md`
- `copies/centrale-supelec/psi/sciences-industrielles/2026/claude-code.md`
- `copies/centrale-supelec/tsi/physique-chimie-2/2026/claude-code.md`
- `copies/centrale-supelec/tsi/sciences-industrielles/2026/claude-code.md`
- `copies/e3a-polytech/mp/physique-chimie/2026/claude-code.md`
- `copies/e3a-polytech/mpi/physique-chimie/2026/claude-code.md`
- `copies/e3a-polytech/pc/physique-chimie/2026/claude-code.md`
- `copies/e3a-polytech/psi/physique-chimie/2026/claude-code.md`
- `copies/g2e/bcpst/biologie/2026/claude-code.md`
- `copies/g2e/bcpst/chimie/2026/claude-code.md`
- `copies/g2e/bcpst/physique/2026/claude-code.md`
- `copies/mines-ponts/mp/chimie/2026/claude-code.md`
- `copies/mines-ponts/mp/informatique/2026/claude-code.md`
- `copies/mines-ponts/mp/maths-1/2026/claude-code.md`
- `copies/mines-ponts/mp/maths-2/2026/claude-code.md`
- `copies/mines-ponts/mp/physique-1/2026/claude-code.md`
- `copies/mines-ponts/mp/physique-2/2026/claude-code.md`
- `copies/mines-ponts/mp/sciences-industrielles/2026/claude-code.md`
- `copies/mines-ponts/mpi/informatique-1/2026/claude-code.md`
- `copies/mines-ponts/mpi/informatique-2/2026/claude-code.md`
- `copies/mines-ponts/mpi/physique-1/2026/claude-code.md`
- `copies/mines-ponts/mpi/physique-2/2026/claude-code.md`
- `copies/mines-ponts/pc/maths-1/2026/claude-code.md`
- `copies/mines-ponts/pc/physique-1/2026/claude-code.md`
- `copies/mines-ponts/pc/physique-2/2026/claude-code.md`
- `copies/mines-ponts/psi/chimie/2026/claude-code.md`
- `copies/mines-ponts/psi/physique-1/2026/claude-code.md`
- `copies/mines-ponts/psi/physique-2/2026/claude-code.md`
- `copies/mines-ponts/psi/sciences-industrielles/2026/claude-code.md`
- `copies/x-ens/mp/informatique-b/2026/opus.md`
- `copies/x-ens/mp/physique/2026/opus.md`
- `copies/x-ens/mpi/physique-mpi/2026/opus.md`
- `copies/x-ens/pc/chimie-a/2026/claude-code.md`
- `copies/x-ens/pc/maths-pc/2026/claude-code.md`
- `copies/x-ens/pc/physique-b/2026/claude-code.md`
- `copies/x/mp/maths-b/2026/opus.md`
- `copies/x/mp/physique-et-si/2026/opus.md`
- `copies/x/pc/physique-a/2026/claude-code.md`

## Clés protégées

Non lues pour écriture :

- `copies/mines-ponts/pc/chimie/2026/claude-code.md`
- `copies/x-ens/mpi/informatique-c/2026/opus.md`
- `copies/agro-veto/tb/algorithmique-et-informatique/2026/claude-code.md`
- `copies/x-ens/mp/maths-a/2022/sonnet-programme.md`
- `copies/x-ens/mp/maths-a/2022/haiku-annales.md`

## Motifs laissés en gras

Ce ne sont pas des titres seuls, ou le titre est coupé par une formule :

- renvois dans une phrase : `**Q1** : …`, `**Q19** et l'énergie…`, `**Q13** est aussi important…`
- commentaires : `**Questions discriminantes.**`, `**Questions à points rapides.**`, `**Questions charnières.**`
- `**Q Q Q**` (en-tête de tableau déjà illisible, CCINP TSI informatique)
- titres coupés par une formule, non reconstruits :
  `**Q13. Condition sur** $K$ **pour la coexistence**` et
  `**Q19. Condition de contact…** $a$**,** $R$ **et** $R$`
  (Banque PT physique-chimie)
- `**Question 36 (** $\star$**)**` (E3A PSI physique-chimie), gras cassé autour de l'étoile

## Échecs

Aucun. 16 clés écrites, 85 inchangées, 0 échec MD5.
