# Lettres et maths restants 2026

Passe du 2026-10-05 sur les 36 clés lettres et maths 2026 encore non réécrites.
`appliquer` complet, règles `813820a` (`813820a642b06b3582573d1c687491dea558d147`)
sur `cursor/mise-en-forme-corriges-40a4` (PR #128, non fusionnée).
Les PR #94 et #128 ne sont pas fusionnées. `sync_docs_to_r2` n'a pas été lancé.
Aucune clé de `CLES_PROTEGEES`. Aucune clé `annales/`. PDF jumeaux non régénérés.

## Hiérarchie des titres

Le front ne documente pas de contrat commentaires ↔ headings exploitable :
`apps/web/src/lib/htmlCopie.ts` ne pose un `id` que sur les `h2`
(`ancre()` du texte). Le test `htmlCopie.test.ts` illustre `## Question 1.a`
uniquement comme exemple de slug. `Commentaire(..., ancre_question)` dans
`docs/COMPTES-ET-RENDER.md` n'est pas implémenté, et `Discussions.tsx`
n'accroche pas les fils aux headings. On ne force donc pas les questions en `h2`.

Hiérarchie figée dans `mettre-en-forme`, et appliquée à ce lot :

- partie, exercice, `I —` / `II.` au-dessus des questions → `##` ;
- question → `### Question …` (jamais `#`) ;
- sous-question `(a)` / `(b)` ou `1.1` → `####` ;
- la ligne de titre est un seul heading ATX ; la phrase qui suit reste le corps.

`Question I.1` et `Question A1.1` restent des questions (`###`) : le romain ou la
lettre fait partie de l'identifiant, ce n'est pas une sous-question `1.1`.
Un `I.` de dissertation non titré, ou une cellule de tableau, n'est pas promu.
Les numéros qui recommencent à chaque partie ne sont pas réordonnés.

## Clés écrites

36 présentes, 0 absente, 0 échec MD5. Sauvegarde avant chaque `put`.
MD5 relu = octets envoyés = ETag (objet simple). Second `get` confirmé.
`Content-Type` : `text/markdown`. PDF jumeaux : ETag et taille inchangés.
Aucune question sans phrase (`sans_justification` vide).

Quatre clés déjà au format : octets inchangés, `put` tout de même
(`text/markdown` déjà exact) — `copies/banque-pt/pt/francais-b/2026/claude-code.md`, `copies/centrale-supelec/mp/redaction/2026/claude-code.md`, `copies/centrale-supelec/tsi/redaction/2026/claude-code.md`, `copies/g2e/bcpst/composition-francaise/2026/claude-code.md`.

| Clé | MD5 avant | MD5 après | q | box | d | SI |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| `copies/agro-veto/bcpst/humanites/2026/claude-code.md` | `e12afbac4d685c09fa150c6665f6643a` | `2d78e4eabac72eeb591d0f234a29388e` | 0 | 0 | 0 | 0 |
| `copies/agro-veto/bcpst/maths/2026/claude-code.md` | `3c68ff2574125d849bba8cae763befc4` | `87f12f438e5ec596658961526578857b` | 37 | 37 | 80 | 36 |
| `copies/agro-veto/tb/composition-francaise/2026/claude-code.md` | `97d4274dcb6f6b1422b2d623b291b936` | `16173828e50a7289b0c3518e52c869ab` | 0 | 0 | 3 | 1 |
| `copies/agro-veto/tb/methodes-de-calcul-et-raisonnement/2026/claude-code.md` | `25eec9031d8a04d39393f69fe55add0a` | `395b628295374f7e6fcfea231f99fb2d` | 33 | 31 | 21 | 59 |
| `copies/ats/ats/francais/2026/claude-code.md` | `c8d4d2b4d4ca8c1c2825d0610f420c1a` | `fb8938a3d67239d528396bca7b8c436e` | 0 | 0 | 0 | 0 |
| `copies/ats/ats/genie-civil/2026/claude-code.md` | `c52c941530ae3a6adb1333a5091b2d90` | `e0e5621a3dbf78e0f6ef69c177fe1e02` | 50 | 46 | 55 | 714 |
| `copies/ats/ats/maths/2026/claude-code.md` | `ffe8f689de015b400f2f4aea9719e0f2` | `db4a48018af465b4b06697d3cb4c5b90` | 43 | 43 | 28 | 27 |
| `copies/banque-pt/pt/francais-a/2026/claude-code.md` | `0d8eaf1a65b7021943f01e1a9c1abd25` | `ad61e5853cad7a180f2bdd30f8445789` | 0 | 0 | 0 | 0 |
| `copies/banque-pt/pt/francais-b/2026/claude-code.md` | `c6917f8adc8e7329d8effc980b06efbd` | `c6917f8adc8e7329d8effc980b06efbd` | 0 | 0 | 0 | 0 |
| `copies/ccinp/mp/francais-philosophie/2026/claude-code.md` | `8e4840a7c7ca3b3cde327deb7aa6a67d` | `1b6989d2971b402c35a0d00b24e91478` | 0 | 0 | 0 | 0 |
| `copies/ccinp/mpi/maths-1/2026/claude-code.md` | `1820884e4a8a6f2a5cb423a7902d21e9` | `29f3703cb0d8d97b75ba5910aa295e12` | 22 | 18 | 51 | 24 |
| `copies/ccinp/mpi/maths-2/2026/claude-code.md` | `8973693cca750d38b6f84a69ce8299fc` | `b4a684f4782c95d20276f2a009074758` | 20 | 20 | 36 | 2 |
| `copies/ccinp/psi/maths/2026/claude-code.md` | `d87c41ad48d95b2858f8006316de03c8` | `3317c6bf68b7fbf40abcda2d983d7ce4` | 43 | 43 | 17 | 19 |
| `copies/ccinp/tpc/maths/2026/claude-code.md` | `16570cf02155a79277fd1ca1cd309a19` | `313a46eae077ea043c125af4b708361e` | 57 | 57 | 43 | 15 |
| `copies/ccinp/tsi/maths/2026/claude-code.md` | `495f72ea861a65604585caee6671bfb9` | `75eff5704467185ac1ca0af409436021` | 60 | 60 | 46 | 43 |
| `copies/centrale-supelec/mp/redaction/2026/claude-code.md` | `5929f55a1e942dae5c26d87ddedf54a8` | `5929f55a1e942dae5c26d87ddedf54a8` | 0 | 0 | 0 | 0 |
| `copies/centrale-supelec/pc/maths-1/2026/claude-code.md` | `3c25f301b534b7481fa28fbca9beed60` | `00d7f21881b3c2ae2c27320504606da2` | 34 | 33 | 0 | 9 |
| `copies/centrale-supelec/pc/maths-2/2026/claude-code.md` | `72e8b2296cf7ba6c7a604875e223dcd9` | `fbd0e711c29f949d7578231e0d4e7ce1` | 46 | 45 | 97 | 36 |
| `copies/centrale-supelec/psi/maths-1/2026/claude-code.md` | `b5fb4c7375140efa8118c04b9b1c44ed` | `971d11bbc9bff7c30f7138cc2388f79a` | 45 | 45 | 0 | 31 |
| `copies/centrale-supelec/psi/maths-2/2026/claude-code.md` | `45f91d671344cc201b6402d6d355ced0` | `081c6e5e2fb377ccba0c83690a6b710f` | 42 | 42 | 50 | 133 |
| `copies/centrale-supelec/tsi/maths-1/2026/claude-code.md` | `064fd195ad628f86d0c5c88c3b751d8c` | `9f49d0903909b3e6ef2612a010db16ac` | 52 | 52 | 32 | 26 |
| `copies/centrale-supelec/tsi/maths-2/2026/claude-code.md` | `2ea757129145f34b269b9e1f40cd70bc` | `e479bae7645f232e839900ffd96e3c41` | 41 | 41 | 0 | 43 |
| `copies/centrale-supelec/tsi/redaction/2026/claude-code.md` | `48a249f3f167e0300774e25a385339a0` | `48a249f3f167e0300774e25a385339a0` | 0 | 0 | 0 | 0 |
| `copies/e3a-polytech/mpi/maths/2026/claude-code.md` | `c4e67685d2a58c16f2f7e6a182594752` | `9446008d98f1464114e708b817aacec4` | 40 | 40 | 2 | 15 |
| `copies/e3a-polytech/pc/maths/2026/claude-code.md` | `66ba0c9dee24074a63ae602335e83b0b` | `6daca398e8bdaedeec5eb706eace7969` | 42 | 40 | 15 | 8 |
| `copies/e3a-polytech/psi/maths/2026/claude-code.md` | `1eb7731a93a587d894c1f19a4cab0ad6` | `ae3d4fcd00ec3784f35707fb6f1ba9a8` | 47 | 46 | 12 | 60 |
| `copies/g2e/bcpst/composition-francaise/2026/claude-code.md` | `afa20d5cad87aeffa475b1891343a209` | `afa20d5cad87aeffa475b1891343a209` | 0 | 0 | 0 | 0 |
| `copies/g2e/bcpst/geologie/2026/claude-code.md` | `ee5f4ffe64590f0e637f3042313c1e71` | `e52de1d8e349ce57df7fd3a502e33551` | 47 | 10 | 1 | 112 |
| `copies/g2e/bcpst/maths/2026/claude-code.md` | `93fcc636a6948fc841360a7543234cef` | `5a1becbcc73c565677ed72796e72c5d0` | 19 | 19 | 26 | 61 |
| `copies/mines-ponts/mp/francais/2026/claude-code.md` | `2f7c796135372bc228a60ac5120329c6` | `3ab58a30f665ec643213efb69acc2e53` | 0 | 0 | 1 | 0 |
| `copies/mines-ponts/mp/langue-vivante/2026/claude-code.md` | `151ec85d768ae36c77ebe2fe3e7f0df0` | `1d366c5dfd062b60e63ae64d46a49422` | 9 | 3 | 0 | 0 |
| `copies/mines-ponts/mpi/maths-1/2026/claude-code.md` | `e9195c376ac997e4a1851726fd9bee95` | `ebbd800a70f3d80fbf4bc62e04bfc29d` | 18 | 18 | 28 | 2 |
| `copies/mines-ponts/mpi/maths-2/2026/claude-code.md` | `09273e2daa73cd7fd31bd8509571b4f5` | `eb55a5e8ff4bc78159bad31d08112a0a` | 30 | 30 | 16 | 29 |
| `copies/mines-ponts/pc/maths-2/2026/claude-code.md` | `cca389b1957a398b2be7427a3906563e` | `a651579241a2856e3aad9a102722c8fe` | 25 | 25 | 5 | 3 |
| `copies/mines-ponts/psi/maths-1/2026/claude-code.md` | `8788251fa9970d48327bee4d6b51c865` | `07b654c49ef5d7a69e122f8f7134c011` | 25 | 25 | 0 | 8 |
| `copies/mines-ponts/psi/maths-2/2026/claude-code.md` | `59b42698ecc4fb05d525a046056a17aa` | `4b09cbb47d4ba07b6a0440d4b2857b38` | 25 | 25 | 19 | 1 |

## Titres laissés en gras

Renvois, faux titres ou libellés sans numéro. Rien n'a été inventé.

- `copies/agro-veto/tb/composition-francaise/2026/claude-code.md` : `**Question de vocabulaire**`
- `copies/ccinp/psi/maths/2026/claude-code.md` : `**Q15** qu'il faut invoquer, et le produit compte $n + 1$ facteurs, de $x$ à $x + n$. La stricte positivité de`
- `copies/ccinp/psi/maths/2026/claude-code.md` : `**Q17**, multiplié par $x > 0$, devient donc`
- `copies/ccinp/psi/maths/2026/claude-code.md` : `**Q41**, il existe des scalaires $\lambda_{i},\mu_{j},\nu_{j}$ tels que`
- `copies/ccinp/tpc/maths/2026/claude-code.md` : `**Q9** conditionne tout ce qui suit dans la partie III, **Q14.b**– **Q15** conditionnent Q16, et **Q16.c**`
- `copies/centrale-supelec/pc/maths-2/2026/claude-code.md` : `**Q6**, $\int_{-\infty}^{+\infty} \rho_{1}(t)\, \mathrm{d}t = 1$. On peut donc poser`
- `copies/centrale-supelec/pc/maths-2/2026/claude-code.md` : `**Q26**, on dérive deux fois grâce à **Q24** — c'est tout l'intérêt de la théorie — et l'hypothèse $S_{N} \rightarrow 0$`
- `copies/centrale-supelec/pc/maths-2/2026/claude-code.md` : `**Q30**) et les $f_{n}$ y sont continues : le théorème d'intégration terme à terme sur un segment s'applique.`
- `copies/centrale-supelec/tsi/maths-1/2026/claude-code.md` : `**Q49**– **Q50**.`
- `copies/centrale-supelec/tsi/redaction/2026/claude-code.md` : `**Question** — « Pourquoi ? » : parce qu'on y recouvre`
- `copies/e3a-polytech/mpi/maths/2026/claude-code.md` : `**Question de cours**`
- `copies/mines-ponts/psi/maths-1/2026/claude-code.md` : `**Questions discriminantes (analyse personnelle).** 14 (découpage par blocs de la sous-matrice),`
- `copies/mines-ponts/psi/maths-2/2026/claude-code.md` : `**Questions discriminantes (analyse du correcteur).**`

## Numéros qui recommencent

Le texte n'a pas été réordonné. L'avertissement d'ordre porte sur :

- `copies/agro-veto/tb/methodes-de-calcul-et-raisonnement/2026/claude-code.md`
- `copies/ats/ats/maths/2026/claude-code.md`
- `copies/e3a-polytech/mpi/maths/2026/claude-code.md`
- `copies/e3a-polytech/pc/maths/2026/claude-code.md`
- `copies/e3a-polytech/psi/maths/2026/claude-code.md`
- `copies/g2e/bcpst/maths/2026/claude-code.md`
- `copies/mines-ponts/mp/langue-vivante/2026/claude-code.md`

## Clés déjà écrites avant ce lot

Non réécrites ici. Lecture des 101 Markdown du rattrapage titres
(état après cette passe, sauvegardes locales). Aucune question en `#`.

Sous-questions `(a)` / `1.1` encore en `###`, au même niveau que la question :

- `copies/agro-veto/bcpst/modelisation-mathematique-et-informatique/2026/claude-code.md` (66)
- `copies/banque-pt/pt/maths-a/2026/claude-code.md` (22)
- `copies/banque-pt/pt/sciences-industrielles-c/2026/claude-code.md` (19)
- `copies/ccinp/mp/maths-2/2026/claude-code.md` (4)
- `copies/ccinp/mp/physique/2026/claude-code.md` (36)
- `copies/e3a-polytech/mp/maths/2026/claude-code.md` (23)
- `copies/x-ens/mp/maths-a/2026/opus.md` (6)
- `copies/x-ens/pc/physique-b/2026/claude-code.md` (12)
- `copies/x/mp/physique-et-si/2026/opus.md` (23)

Parties, exercices ou `I —` / `I.1 –` encore en gras (pas en `##`) : 39 clés
des lots déjà publiés (physique, chimie, info, maths pilote, bio). Le rattrapage
n'est pas fait dans ce lot.

## Échecs

Aucun.
