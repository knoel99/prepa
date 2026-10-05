# Matrices aplaties et radicaux — #163

Réécriture en place des Markdown `copies/` sur R2, suite de #156. Sauvegarde `backup/parentheses-163/<clé>` (premier original, non écrasé). Relecture : MD5 des octets envoyés = ETag. `Content-Type: text/markdown`. PDF et `annales/` intacts.

185 Markdown sous `copies/` ont été lus. 56 clés réécrites. Aucune n'a plus d'échecs KaTeX (`throwOnError`) qu'avant, ni sans macro ni avec les macros du front.

## Cinq clés

Contrôle KaTeX `throwOnError` avec les macros de `apps/web/src/lib/htmlCopie.ts` (`\lambdabar` → `{\bar{\lambda}}`, `\*` → `{*}`), les mêmes que le rendu.

| Clé | Échecs avant | Échecs après | Traitement |
| --- | ---: | ---: | --- |
| `copies/x-ens/pc/chimie-a/2026/claude-code.md` | 1 | 0 | source : `\?slurbelow` retiré, époxyde en `\overset{O}{CH-CH}` |
| `copies/x-ens/mp/maths-a/2022/haiku-annales.md` | 1 | 0 | source : `P_{ij}^e_b` → `(P_b^e)_{ij}`, comme la rédaction qui suit |
| `copies/x-ens/mp/maths-a/2022/haiku-programme.md` | 1 | 0 | source : `V'_{k-1}^\perp` → `(V'_{k-1})^{\perp}` |
| `copies/x-ens/pc/physique-c/2025/claude-cours.md` | 0 | 0 | inchangé : 6 `\lambdabar`, déjà macro du front |
| `copies/x-ens/pc/chimie-a/2025/claude-cours.md` | 0 | 0 | inchangé : 23 `\*`, déjà macro du front |

Sans les macros du front, physique C 2025 compte encore 6 échecs `\lambdabar` et chimie A 2025 encore 23 échecs `\*`. Le rendu les accepte déjà (`htmlCopie.test.ts` couvre `\lambdabar_C` et `\pi^\*`). Pas de réécriture de masse, pas de macro ajoutée.

## Matrices

Une matrice aplatie est reconstruite seulement quand les lignes, éparpillées dans des spans voisins autour d'un `\left( \right)` vide, sont confirmées par le texte (produit extérieur, code Python jumeau, permutation lue sur la matrice, dérivées secondes déjà écrites). Les autres aplatissements (colonnes de Pascal, matrice de conception à points de suspension, arguments de Nernst) restent en place.

- `copies/agro-veto/bcpst/maths/2026/claude-code.md` — `Mat_B(L) = diag(0!,1!,2!,3!)` redevient la matrice diagonale `1, 1, 2, 6`.
- `copies/banque-pt/pt/maths-a/2026/claude-code.md` — `Q = \alpha\beta^\top` avec `\alpha = (0,1/2,1/2,0)` et `\beta = (1/2,0,0,1/2)`, lignes 1 et 4 nulles, lignes 2 et 3 égales à `(1/4, 0, 0, 1/4)`.
- `copies/banque-pt/pt/maths-c/2026/claude-code.md` — hessienne de `\varphi`, lue sur les trois dérivées secondes déjà rédigées.
- `copies/ccinp/mp/physique-chimie/2026/claude-code.md` et `copies/ccinp/mpi/physique-chimie/2026/claude-code.md` — matrice `gob`, identique au `np.array` du script.
- `copies/ccinp/pc/maths/2026/claude-code.md` — `M` par blocs, `A = diag(1,2)`, quatre lignes `(1,0,1,0)` et `(0,2,0,2)` alternées.
- `copies/ccinp/tsi/modelisation/2026/claude-code.md` — `g_3 \in SE(3)`, rotation d'axe `y` et d'angle `\pi`, translation `(5,2,0)`.
- `copies/centrale-supelec/tsi/maths-2/2026/claude-code.md` — `N` (permutation `\sigma(1)=1`, `\sigma(2)=4`, `\sigma(3)=3`, `\sigma(4)=2`), puis `XI_4-N`, le mineur `3\times 3` et `N-I_4`.
- `copies/ats/ats/maths/2026/claude-code.md` — `A^n` symétrique en `a_n`, `b_n`.
- `copies/centrale-supelec/tsi/maths-1/2026/claude-code.md` — gradient `\nabla E(a,b)`, deux composantes.
- `copies/g2e/bcpst/physique/2026/claude-code.md` — vecteur d'état `(T, dT/dx)`.

## Radicaux

171 `\surd` dont le radicande est un `\frac` — en indice (`\surd_{\frac{a}{b}}`) ou collé juste après (`\surd\frac{a}{b}`) — deviennent `\sqrt{\frac{a}{b}}`. Les deux arguments doivent ressembler à des maths (un mot coupé comme `\frac{al}{2}` n'est pas touché). Les `\surd` qui coupent un mot français, et ceux dont le radicande est épars dans la phrase sans être ce `\frac`, restent : les rattacher demanderait le PDF. Physique B 2026, déjà repris au #156, n'est pas réécrit.

Exemples :

- `copies/banque-pt/pt/informatique-et-modelisation/2026/claude-code.md` — `\sin(\theta(z)) = \sqrt{\frac{\mathrm{d}x}{\mathrm{d}x^{2}+\mathrm{d}z^{2}}}`.
- `copies/ccinp/tsi/modelisation/2026/claude-code.md` — `\vec{u} = \sqrt{\frac{1}{3}}(1,1,-1)`, et la norme des `g_i` est `\sqrt{\frac{1}{2}}`.
- `copies/centrale-supelec/tsi/maths-1/2026/claude-code.md` — `u_i = \sqrt{\frac{1}{\lambda_i}} Av_i`.

## Clés

| Clé | MD5 avant | MD5 après |
| --- | --- | --- |
| `copies/agro-veto/bcpst/maths/2026/claude-code.md` | `ce1d35e13086de8e994f347cc6682227` | `f34250ab8268fb1bfe96c5e3f12f304a` |
| `copies/agro-veto/bcpst/physique/2026/claude-code.md` | `83a848b2c549d6fcc03ab83ad01111a4` | `55545e07f9c567a5841236f809dfe95e` |
| `copies/ats/ats/genie-civil/2026/claude-code.md` | `b45ac00225f943de28c44d9298e32fe0` | `19defacd92cbce68d0e5f0cc62793488` |
| `copies/ats/ats/maths/2026/claude-code.md` | `9882e12c22906a84991df889d6c630db` | `f1650dbf791c99c01ee0ad64e2ca0036` |
| `copies/ats/ats/sciences-industrielles/2026/claude-code.md` | `1dab9370052dcd12cb5d04798202364d` | `27784412e235f436f833b3868f7de452` |
| `copies/banque-pt/pt/informatique-et-modelisation/2026/claude-code.md` | `cb24d0bb3581f4e71095b1ace2bf9471` | `0e8e199cbb32aefd28621d1b5b23bdf7` |
| `copies/banque-pt/pt/maths-a/2026/claude-code.md` | `97459d1c46cb3d59af4cc416719a4ec0` | `be53e4aad8eeed2f1e663671f84e7321` |
| `copies/banque-pt/pt/maths-b/2026/claude-code.md` | `10715750c1989aaf02d86a7c863add1d` | `21bf8a311116479c60c0e2d5ef5ef350` |
| `copies/banque-pt/pt/maths-c/2026/claude-code.md` | `f453654a23edc39b92bfb15d3517182d` | `e5e517fb5f2e5687b1725f84f2b26730` |
| `copies/banque-pt/pt/physique-b---thermodynamique/2026/claude-code.md` | `217613cc62c13bc5f11589060d03e7c8` | `98a4065c5e0082f0aabd950a0865cbdb` |
| `copies/banque-pt/pt/sciences-industrielles-a/2026/claude-code.md` | `ded0ee94ff1b24472b20bc12e28332dc` | `3f581272313590414586c1778e00c5ee` |
| `copies/ccinp/mp/physique-chimie/2026/claude-code.md` | `3fe3b606c91aa3f01b957e4d44bc8549` | `1f5d5d6e9cb10ec1aed3de1aa0e09874` |
| `copies/ccinp/mp/physique/2026/claude-code.md` | `6803a4255d25358e90807632c91632b6` | `d9bbafc2dfa406ee7755e359afe166f6` |
| `copies/ccinp/mp/sciences-industrielles/2026/claude-code.md` | `2b8786a3c2968c9565c2656822e0834d` | `7e83aeed488d616cf8c611cdf25c123f` |
| `copies/ccinp/mpi/physique-chimie/2026/claude-code.md` | `e6bd625c6a9db1bffb4b53a69d0b85a5` | `dece0104523cc0b02f28e48d02424d25` |
| `copies/ccinp/pc/maths/2026/claude-code.md` | `01aed9ca236f12ae8eabd48b928ceaac` | `33778eb3ecb2d47aa72a6d3f91fbc4ff` |
| `copies/ccinp/pc/physique/2026/claude-code.md` | `0842cd9ef72240f8fe098a79f9efe0ad` | `89421f867075c39fbfd3665b8ae627c0` |
| `copies/ccinp/psi/modelisation-et-ingenierie-numerique/2026/claude-code.md` | `d5fd2cf503968c51878338d12ecf5b71` | `270e2a7f26add77bccc7ac12b7aee9ce` |
| `copies/ccinp/psi/physique-chimie/2026/claude-code.md` | `126a4bee010576010e1ccdceb2fc5c62` | `0c91a8b306113bdee2493e364282c242` |
| `copies/ccinp/tpc/maths/2026/claude-code.md` | `20a12ae112dea27593a2498a3dafd7d7` | `27f79aad650a60ce8d8d1914114c3316` |
| `copies/ccinp/tpc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md` | `fb19156c6f6ba325936cd3af761b813f` | `afc9c097bd064792052260ec709c4152` |
| `copies/ccinp/tsi/maths/2026/claude-code.md` | `b8e013592e98fb02aeefe2fb609f4381` | `600aa041522ee27421f1a795b251fd08` |
| `copies/ccinp/tsi/modelisation/2026/claude-code.md` | `4ac3eb3fd98835bfe42678e58833f9f5` | `ffb3516a751376d5ecdc1d2adaa4bb1a` |
| `copies/ccinp/tsi/sciences-industrielles/2026/claude-code.md` | `6cedb2ddc3b36d67816b5cb2b8ead7da` | `39e0557ce4f4ec33f6929b7218f6a670` |
| `copies/centrale-supelec/mp/maths-2/2026/claude-code.md` | `fbeadb7ab10757488846924394aa2ca2` | `273d9bda5dd34a4fe5f36854bf82b8a4` |
| `copies/centrale-supelec/mp/physique-chimie-1/2026/claude-code.md` | `ffaf9ca62611b4ca5729bcd0ae960a0c` | `b2a061ea73615d75b084bebaefc67495` |
| `copies/centrale-supelec/mp/sciences-industrielles/2026/claude-code.md` | `8f577f5e8a7ab2539ba9003b6716665e` | `580ed4f8c45daaa766b099800b2efe08` |
| `copies/centrale-supelec/mpi/physique-chimie-2/2026/claude-code.md` | `42481d8605b2895c3aa0c778aadaf06c` | `2fe7480b5200bf5468a88075d49fb9c7` |
| `copies/centrale-supelec/pc/maths-1/2026/claude-code.md` | `96105f321414caed40c5729a70ac8388` | `d1c7437cf61b2e0e3745b3609f2ebf97` |
| `copies/centrale-supelec/pc/physique-1/2026/claude-code.md` | `1bdcbce8a30ec9e9a3a16f47b64ccc10` | `ac2b8e1eed499c1444c8e052db6cf51a` |
| `copies/centrale-supelec/pc/physique-2/2026/claude-code.md` | `90496144de21b913de7a8e25889b8170` | `20534698b7ca95c4ad13afcba3be16b6` |
| `copies/centrale-supelec/psi/maths-2/2026/claude-code.md` | `5ffcd0183526ce5fe885306884e63b0f` | `f4c250b27ec2030e9de0008ef2e0573b` |
| `copies/centrale-supelec/psi/physique-chimie-1/2026/claude-code.md` | `2b1b1838851299679215c82b7b111c2c` | `1bf8f567f4c04e7286bdb6d75a64f244` |
| `copies/centrale-supelec/psi/physique-chimie-2/2026/claude-code.md` | `76d2beb283e2d5bb826a298839651531` | `aa38fd4995c0722ac4d8d3fd31695743` |
| `copies/centrale-supelec/tsi/maths-1/2026/claude-code.md` | `fd69afda9184ed560d2a2c59fd868a66` | `e2e12f9c20cf806c2f40f3ae5e752e2e` |
| `copies/centrale-supelec/tsi/maths-2/2026/claude-code.md` | `0b107c9ee96799d1694f2a8eb71cc35c` | `6328c8db99876f02e319c1500ef85108` |
| `copies/centrale-supelec/tsi/physique-chimie-2/2026/claude-code.md` | `51e3a9c7fa14b37ecb8a61f7a1d9b2a3` | `09cf95193df4cb5c5b80715967ab94ed` |
| `copies/e3a-polytech/pc/physique-chimie/2026/claude-code.md` | `30e155859a86bd369a89c2ef810ca1ae` | `aab17f263fe5ee9103be02c1615b0cd2` |
| `copies/g2e/bcpst/physique/2026/claude-code.md` | `cab5e0ca0a847ee4a900c1be33cd7a36` | `f45275ed925d6a19d5f7e9421cdee41c` |
| `copies/mines-ponts/mp/chimie/2026/claude-code.md` | `bbaaf319d8f0b698cbfcbeaa8fba4332` | `179a4e0a8b8ab63a61d073765ff1250c` |
| `copies/mines-ponts/mp/maths-1/2026/claude-code.md` | `5dd28c0986681c675a588a975a1be56b` | `45b1c773b7afd0dcad3832c0c5a559ae` |
| `copies/mines-ponts/mp/physique-1/2026/claude-code.md` | `0b53c8e53d3c99b2491b46aa8339cf89` | `f04ac7867d1f6212ae9a29a65841f7e4` |
| `copies/mines-ponts/mpi/maths-1/2026/claude-code.md` | `0ee6c43b7a19d70912dc19a92b698fe0` | `44f9685e4da584ef0c6a11247e843f52` |
| `copies/mines-ponts/mpi/physique-1/2026/claude-code.md` | `d2779c6e9471381daa491ab4e622a53c` | `e940e9e0a267a26fa5ec4737d69acd45` |
| `copies/mines-ponts/mpi/physique-2/2026/claude-code.md` | `cd9ad40f801a89d7f55bb245ee74e7cd` | `f46373ba4a4363dea0270af237636fae` |
| `copies/mines-ponts/pc/physique-1/2026/claude-code.md` | `7b23925b9d923e674cfce073e8ac4d6c` | `ec3d9f2e933a741b0b491170e56952bf` |
| `copies/mines-ponts/pc/physique-2/2026/claude-code.md` | `10e2226c5f424a1b2835026739f88928` | `b676d1f7ef0f83a5d78f920772a538bd` |
| `copies/mines-ponts/psi/chimie/2026/claude-code.md` | `cba2099e84d6fcb04b58ae4595b4f7d1` | `3afaddcb550ceb62bd0546c0725f473e` |
| `copies/mines-ponts/psi/physique-1/2026/claude-code.md` | `0e683829c3038081086279b8e0bc5d7d` | `3f5795380b8313703fe6118978f129f3` |
| `copies/mines-ponts/psi/physique-2/2026/claude-code.md` | `bf94867eead43a40a56bcbe3542830d1` | `6b08c0b0d0321b6d1918c2414c2dc2c1` |
| `copies/x-ens/mp/maths-a/2022/haiku-annales.md` | `5cb6694fe957ff561d48d19536d9a058` | `b6057145cd847f9c3d4b87e2fafd997c` |
| `copies/x-ens/mp/maths-a/2022/haiku-programme.md` | `f83f75c80c2670de95c6885710df4847` | `84e7f3e2ffefdc10d7777d92fa2b7d28` |
| `copies/x-ens/mp/maths-a/2026/opus.md` | `a8a6c1e884a5f11ca740b5f414d0f08d` | `1286d75f68804cc6a4be907076eaf2c8` |
| `copies/x-ens/mp/physique/2026/opus.md` | `a35e373cd3e785dd4cc1fd2f61a8d3da` | `80fdd068d61068e2f9587fbe0a918977` |
| `copies/x-ens/pc/chimie-a/2026/claude-code.md` | `a64210c3371daa9eaab413d521a9a073` | `3e9a5c8f5ac1b9ae3bec2361a408a499` |
| `copies/x/mp/maths-b/2026/opus.md` | `a0060bf4bc01dfc9c7418ca534cdd45f` | `1fa4e87eae4830cb6c606542b3fede34` |

56 clés. Sauvegarde `backup/parentheses-163/<clé>`.
