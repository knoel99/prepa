# Parenthèses et délimiteurs — #156

Réécriture en place des Markdown `copies/` sur R2. Sauvegarde `backup/parentheses-156/<clé>` (premier original, non écrasé). Relecture : MD5 des octets envoyés = ETag. `Content-Type: text/markdown`. PDF et `annales/` intacts.

## Épreuve signalée

`copies/x-ens/pc/physique-b/2026/claude-code.md`

| | MD5 | octets |
| --- | --- | ---: |
| avant | `b17d9cc5360289e28a6f61989acc3647` | 44003 |
| après | `47c6672e4337dd0443a7382c564f7fd8` | 43860 |

Le PDF jumeau (non réécrit) porte les formules justes. Le Markdown avait les délimiteurs arrachés du contenu : crochets d'intervalle dans un span vide, radicaux `\surd` séparés de leur argument, parenthèses vides `\Bigl( \Bigr)`, indices remontés dans un `\frac`.

Exemples :

- Question 1, avant : `$u - u$`, `$u - - u$`, `\frac{n+1 n n 1 n}{mu\ddot_{n}=\cdots}`. Après : `$u_{n+1}-u_n$`, `$u_{n-1}-u_n$`, `\boxed{m\ddot{u}_n=\beta(u_{n+1}-u_n)+\cdots}`.
- Question 3, avant : `$k \in -\frac{\pi}{a},\frac{\pi}{a}$` puis `$\Bigl[ \Bigr]$`. Après : `$k \in \Bigl[-\frac{\pi}{a},\frac{\pi}{a}\Bigr]$`.
- Question 7.1, avant : `sin 2)` et un `\Bigl( \Bigr)` vide. Après : `\sin^{2}(ka/2)\leqslant 1`.
- Question 25, avant : les deux dérivées suivies d'un `\Bigl( \Bigr)` vide. Après : `H\left(\partial_x u+\partial_y v\right)`.

Contrôle KaTeX (`throwOnError`) sur cette clé : 0 formule en échec, nombre de `$` pair.

## Autres copies

185 Markdown sous `copies/` ont été lus. 117 autres clés 2026 ont été réécrites, uniquement là où le correctif est local :

- span dont le corps n'est qu'un délimiteur vide (`\Bigl( \Bigr)`, `\left( \right)`, `\surd` seul avec ces délimiteurs, `\left(` ou `\right)` orphelin sans autre atome) — le span est retiré ;
- `\left(…)` / `\left[…]` / `\left\{…\}` fermé par une parenthèse ordinaire, sans parenthèse imbriquée : insertion de `\right` devant la fermante, gardée seulement si KaTeX accepte le résultat ;
- `\right)`, `\right]`, `\right\}`, `\right|`, `\right.` sans `\left` dans le même span : le `\right` est retiré, la fermante reste, gardé seulement si KaTeX accepte.

Aucun fichier n'a vu son nombre d'échecs KaTeX augmenter. Les matrices aplaties, les `\surd` dont le radicande est ailleurs dans la phrase, et les accents `E\vec` ne sont pas reconstruits (hors de l'épreuve ci-dessus). Le rendu répare déjà `E\vec`, `\lambdabar` et `\right` orphelin à l'affichage ; on ne réécrit pas ces cas quand le correctif de source n'est pas sûr.

Cinq clés non réécrites ont encore un échec KaTeX, d'une autre famille : `\?slurbelow` (chimie A 2026), double indice (maths A 2022 haiku), `\lambdabar` (physique C 2025, deux fichiers de cours). 67 clés au total sont inchangées.

## Clés

| Clé | MD5 avant | MD5 après |
| --- | --- | --- |
| `copies/agro-veto/bcpst/chimie/2026/claude-code.md` | `062d203811eaa9de5dac40d33b02c1d9` | `86f7860f7c2ffef1c1b65422aa7e5157` |
| `copies/agro-veto/bcpst/maths/2026/claude-code.md` | `b2a0db565cae3889f54c511b822d2854` | `ce1d35e13086de8e994f347cc6682227` |
| `copies/agro-veto/bcpst/modelisation-mathematique-et-informatique/2026/claude-code.md` | `b16f69c6fd6d7637935d59cfb7e182e5` | `06356aea9dd40e626356f49d3d7d9f2a` |
| `copies/agro-veto/bcpst/physique/2026/claude-code.md` | `5d0ec7c066c37f59f8e58f0160afd958` | `83a848b2c549d6fcc03ab83ad01111a4` |
| `copies/agro-veto/tb/algorithmique-et-informatique/2026/claude-code.md` | `657c1381a61d8afb6056e5c0bd9e97a5` | `d54874cbd1c96c35d03b07716627277a` |
| `copies/agro-veto/tb/biotechnologies/2026/claude-code.md` | `902a214ae0d1f249d73b6a59716b0d46` | `a1d81f11a0d6eb2a98f2f09745ad296f` |
| `copies/agro-veto/tb/methodes-de-calcul-et-raisonnement/2026/claude-code.md` | `c98cf90b6670b1f8aa236ed48132d77b` | `419936af944db88e8cdc7d937ddf7e29` |
| `copies/agro-veto/tb/physique-chimie/2026/claude-code.md` | `d80303a202a50d45fa101ea6bbe320c9` | `aa0cfd92552ec0b7482b31c2ca7eec9d` |
| `copies/ats/ats/genie-civil/2026/claude-code.md` | `d6df8993131d4f22559b73c566402975` | `b45ac00225f943de28c44d9298e32fe0` |
| `copies/ats/ats/maths/2026/claude-code.md` | `7427da5089bd5bd4217201146daf7692` | `9882e12c22906a84991df889d6c630db` |
| `copies/ats/ats/physique/2026/claude-code.md` | `45601f733047ecd76dad797b9aeab0d6` | `4ed48d3c12ef3265e042a0da9790107f` |
| `copies/ats/ats/sciences-industrielles/2026/claude-code.md` | `986dbd865a1bff931c6379d9686b144d` | `1dab9370052dcd12cb5d04798202364d` |
| `copies/banque-pt/pt/informatique-et-modelisation/2026/claude-code.md` | `1727085944201686c0c7cef4578cda55` | `cb24d0bb3581f4e71095b1ace2bf9471` |
| `copies/banque-pt/pt/maths-a/2026/claude-code.md` | `c9cc8e367d0c7759c23b692f21211a59` | `97459d1c46cb3d59af4cc416719a4ec0` |
| `copies/banque-pt/pt/maths-b/2026/claude-code.md` | `1dc61034c89679bc9fc0e604251c8166` | `10715750c1989aaf02d86a7c863add1d` |
| `copies/banque-pt/pt/maths-c/2026/claude-code.md` | `6377101150f7185c8cf7a57e7ad71b15` | `f453654a23edc39b92bfb15d3517182d` |
| `copies/banque-pt/pt/physique-a/2026/claude-code.md` | `0f70955d09e06db3f5460a8e99371853` | `a60b55d63ca0939872d285b76e806932` |
| `copies/banque-pt/pt/physique-b---thermodynamique/2026/claude-code.md` | `35722451bc1271c8a4e47042813c0131` | `217613cc62c13bc5f11589060d03e7c8` |
| `copies/banque-pt/pt/sciences-industrielles-a/2026/claude-code.md` | `f15339ae76534d7dd98cf23ad0903682` | `ded0ee94ff1b24472b20bc12e28332dc` |
| `copies/banque-pt/pt/sciences-industrielles-b/2026/claude-code.md` | `b6f578c5eba5adaabdb5160393a30276` | `83c7061a4ad212a1144f88f78da324a4` |
| `copies/banque-pt/pt/sciences-industrielles-c/2026/claude-code.md` | `62cdbc67ed54f454590bd67a3e4500ec` | `c5f304cdf38119571743388da73f4fe4` |
| `copies/ccinp/mp/informatique/2026/claude-code.md` | `ced4f40b72d19bb24f4b9a08a4186669` | `09aae6e23de03f20a914c7010bb0755f` |
| `copies/ccinp/mp/maths-1/2026/claude-code.md` | `2265293047558e84fa99227e9e2559cc` | `4d54c3777571409c0b57f348de9dd5a5` |
| `copies/ccinp/mp/maths-2/2026/claude-code.md` | `8c117a4262f3d94aa6f45a6b6b3c1153` | `7a1862baee8103fb725fd86fb58e89fa` |
| `copies/ccinp/mp/physique-chimie/2026/claude-code.md` | `af360d2fc93932152bee60d36be324c8` | `3fe3b606c91aa3f01b957e4d44bc8549` |
| `copies/ccinp/mp/physique/2026/claude-code.md` | `0f170e23581186f95ef48c22469f983e` | `6803a4255d25358e90807632c91632b6` |
| `copies/ccinp/mp/sciences-industrielles/2026/claude-code.md` | `62e438a97fda91c0100ee7d5b2e00e04` | `2b8786a3c2968c9565c2656822e0834d` |
| `copies/ccinp/mpi/maths-1/2026/claude-code.md` | `c8de3e056d3520034557d3966a6412b0` | `474692def845aa06e162acbf999883c9` |
| `copies/ccinp/mpi/physique-chimie/2026/claude-code.md` | `bb63868e07ec103f43a13998e200f0fc` | `e6bd625c6a9db1bffb4b53a69d0b85a5` |
| `copies/ccinp/pc/chimie/2026/claude-code.md` | `5355f3042ba8af33332f231ccf6bf3b1` | `e5ef525c16d87fb6a2f2fa83fa384fc7` |
| `copies/ccinp/pc/informatique/2026/claude-code.md` | `e2e80bbb900ac6264e3fdfb3986e54b1` | `3ea380c653bca0ab4c7d64158352a2d4` |
| `copies/ccinp/pc/maths/2026/claude-code.md` | `ddda14b1a83e6d346810a8f54186e3d3` | `01aed9ca236f12ae8eabd48b928ceaac` |
| `copies/ccinp/pc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md` | `1ffbeed31007227424792ec7047262ed` | `ebff9006c00f9b57eb3b2ffade675655` |
| `copies/ccinp/pc/physique/2026/claude-code.md` | `73b1a26a56832c105cf842d64e22fad4` | `0842cd9ef72240f8fe098a79f9efe0ad` |
| `copies/ccinp/psi/maths/2026/claude-code.md` | `96be89fb638e1048eea11f5df63c1265` | `187c06ab91959f3ddaa6fb9a5066ae38` |
| `copies/ccinp/psi/modelisation-et-ingenierie-numerique/2026/claude-code.md` | `474cbe4c0df6f79ba3628d045a3b84fd` | `d5fd2cf503968c51878338d12ecf5b71` |
| `copies/ccinp/psi/physique-chimie/2026/claude-code.md` | `634517042e603f251de42a1b223fcaaf` | `126a4bee010576010e1ccdceb2fc5c62` |
| `copies/ccinp/psi/sciences-industrielles/2026/claude-code.md` | `286e7c2ec230fb0e4b73e2b161b28597` | `585e0987d360f04ecbdccf2568ef1c9a` |
| `copies/ccinp/tpc/chimie/2026/claude-code.md` | `1c913ba23baab26811942e55c72b80af` | `02dd9457d44ec301405a7d6126bed027` |
| `copies/ccinp/tpc/maths/2026/claude-code.md` | `78df32397484223da37a3c8973fad533` | `20a12ae112dea27593a2498a3dafd7d7` |
| `copies/ccinp/tpc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md` | `5c3a8dd990a3bd147d44d689e16bda51` | `fb19156c6f6ba325936cd3af761b813f` |
| `copies/ccinp/tpc/physique/2026/claude-code.md` | `92d6ecb5ad5443626e1d949d7e7edff4` | `4e171a0d02da9e59e383ecf948f31d15` |
| `copies/ccinp/tsi/informatique/2026/claude-code.md` | `571c67fc962810b15562d0547995a1ae` | `fd701f938019c4b0968ee6f1a11d5a89` |
| `copies/ccinp/tsi/maths/2026/claude-code.md` | `9a6f163ae3b0379e97aa6c313d22d417` | `b8e013592e98fb02aeefe2fb609f4381` |
| `copies/ccinp/tsi/modelisation/2026/claude-code.md` | `befc49b0551e18cceffdc2cfe727fca2` | `4ac3eb3fd98835bfe42678e58833f9f5` |
| `copies/ccinp/tsi/physique-chimie/2026/claude-code.md` | `8df6921ed28dbc54c993bf6ddb6d4bf3` | `5d6ebc107263ce5799d9767c4729dc3c` |
| `copies/ccinp/tsi/sciences-industrielles/2026/claude-code.md` | `15710421550eef8ffbc93dd09b8ad8d7` | `6cedb2ddc3b36d67816b5cb2b8ead7da` |
| `copies/centrale-supelec/mp/informatique/2026/claude-code.md` | `1bf4f2f797fd1fe68fc01183a32fcf04` | `fc0fa07ebf3195f69cbf82bf580a5c1a` |
| `copies/centrale-supelec/mp/maths-1/2026/claude-code.md` | `684e392352b520db5bf2cdf6c0c552e2` | `9d116f0051c81cb3dae7bd6ae1488421` |
| `copies/centrale-supelec/mp/maths-2/2026/claude-code.md` | `6844adfe4bb7297ff95df15e1b65e8ac` | `fbeadb7ab10757488846924394aa2ca2` |
| `copies/centrale-supelec/mp/physique-chimie-1/2026/claude-code.md` | `748dfae216d4e8dba4992d1ab7c250c3` | `ffaf9ca62611b4ca5729bcd0ae960a0c` |
| `copies/centrale-supelec/mp/physique-chimie-2/2026/claude-code.md` | `add14495767013606f341a6dfa8cd9a4` | `b4268f3f90b19e342ee96a62de986af8` |
| `copies/centrale-supelec/mp/sciences-industrielles/2026/claude-code.md` | `fa234d345f9b9915aa43a10414c691bc` | `8f577f5e8a7ab2539ba9003b6716665e` |
| `copies/centrale-supelec/mpi/informatique/2026/claude-code.md` | `aaff1422f50631bfde8a4ad4336feab6` | `7e0b08a587b707bb16866ace0d389cc8` |
| `copies/centrale-supelec/mpi/physique-chimie-1/2026/claude-code.md` | `cb69555182221c44e18f5f4b2cbf0756` | `70a456c40b4811a55d3fdec057bf0646` |
| `copies/centrale-supelec/mpi/physique-chimie-2/2026/claude-code.md` | `aaf0daba184ba75cb6d73c3cc457a522` | `42481d8605b2895c3aa0c778aadaf06c` |
| `copies/centrale-supelec/pc/chimie/2026/claude-code.md` | `bdf00ccd8ade7ae3f399802591bb3f0e` | `84228290497ba989d8b828007b9f0632` |
| `copies/centrale-supelec/pc/maths-1/2026/claude-code.md` | `aaa1b764b167d24407ca2b479c46faa8` | `96105f321414caed40c5729a70ac8388` |
| `copies/centrale-supelec/pc/maths-2/2026/claude-code.md` | `1a10b5ec7c02331c9af3e8a6ea1f0d55` | `9ec8398e66dcd54855c4c2d1d883a1d3` |
| `copies/centrale-supelec/pc/physique-1/2026/claude-code.md` | `c52104eb8058a7121f0d8f6c355b3745` | `1bdcbce8a30ec9e9a3a16f47b64ccc10` |
| `copies/centrale-supelec/pc/physique-2/2026/claude-code.md` | `603480af159e3a365d2dd1fc98acfacb` | `90496144de21b913de7a8e25889b8170` |
| `copies/centrale-supelec/psi/maths-1/2026/claude-code.md` | `4938d0f89e095a8320d76e678e0ac333` | `e9de55eccc97b2c8466ff3703d151b5a` |
| `copies/centrale-supelec/psi/maths-2/2026/claude-code.md` | `1758e0913ac9be14ae2d2437ba028dc8` | `5ffcd0183526ce5fe885306884e63b0f` |
| `copies/centrale-supelec/psi/physique-chimie-1/2026/claude-code.md` | `756a60716688e0b13b55ab45dbcfafd0` | `2b1b1838851299679215c82b7b111c2c` |
| `copies/centrale-supelec/psi/physique-chimie-2/2026/claude-code.md` | `e158a798e2b58251b2a6b94ddb7ababe` | `76d2beb283e2d5bb826a298839651531` |
| `copies/centrale-supelec/psi/sciences-industrielles/2026/claude-code.md` | `c53581426171f26834daf049a46c8b50` | `e01a4c97e2aec23fb734ebe486258a07` |
| `copies/centrale-supelec/tsi/maths-1/2026/claude-code.md` | `c7255243af761c0451b61d46331b751e` | `fd69afda9184ed560d2a2c59fd868a66` |
| `copies/centrale-supelec/tsi/maths-2/2026/claude-code.md` | `634c49b437efcfdbc198dd806d90e5f0` | `0b107c9ee96799d1694f2a8eb71cc35c` |
| `copies/centrale-supelec/tsi/physique-chimie-1/2026/claude-code.md` | `6a374618fe10b4cfcb3b8baf4d1e510a` | `5a137cb1b09f6c20ab980de257c2ad57` |
| `copies/centrale-supelec/tsi/physique-chimie-2/2026/claude-code.md` | `e8dfc316d58dec60ab7e2084a592dcf6` | `51e3a9c7fa14b37ecb8a61f7a1d9b2a3` |
| `copies/centrale-supelec/tsi/sciences-industrielles/2026/claude-code.md` | `06fff8382a5d354d839d1184ecb2194e` | `a0b1b3374966ea570d3a2771d83dccc1` |
| `copies/e3a-polytech/mp/maths/2026/claude-code.md` | `1a16919b83c3316ffbe1e156f1915116` | `c8cdf4331982fa154a02392a3f9ef8e4` |
| `copies/e3a-polytech/mp/physique-chimie/2026/claude-code.md` | `4c1027907d0cbe5e87a767ff53da61ed` | `decbd31ee6313247e665a45c729d4142` |
| `copies/e3a-polytech/mpi/maths/2026/claude-code.md` | `0983ce56371fb6090440b85dcca73221` | `d10313d9fa49a3da7b89f63c2348a0b3` |
| `copies/e3a-polytech/mpi/physique-chimie/2026/claude-code.md` | `7c5d215f5d951df55a57565e942aa0e1` | `4413fe484c7480c9992754f63e0637b7` |
| `copies/e3a-polytech/pc/maths/2026/claude-code.md` | `f6834db19d55b49eaa80dc08e35963c2` | `c810b9faf38df8ae552da33e36dab072` |
| `copies/e3a-polytech/pc/physique-chimie/2026/claude-code.md` | `73ddb56e60ecd8e9e6a7eb7f29d99a7c` | `30e155859a86bd369a89c2ef810ca1ae` |
| `copies/e3a-polytech/psi/maths/2026/claude-code.md` | `e17d707fa1034ec45109907c0edccef2` | `49fda6218987873ec6af13e49426ead9` |
| `copies/e3a-polytech/psi/physique-chimie/2026/claude-code.md` | `d88d1b78879ab1ba723a2946c246ad8f` | `d77314a32a1198489f6c19f8a2c6536d` |
| `copies/g2e/bcpst/chimie/2026/claude-code.md` | `a25a42380b002b1915db6d24b1884b6b` | `bf4131693d0709e8676f87a3e63eb8d6` |
| `copies/g2e/bcpst/geologie/2026/claude-code.md` | `b177e1e6defa5289b235020052eca639` | `fc31188296fefa567b63ffc8fda9813a` |
| `copies/g2e/bcpst/maths/2026/claude-code.md` | `723d5739e432b8181a735d27f9e42ca1` | `4c57465ab52eca416f6d00b421510f5d` |
| `copies/g2e/bcpst/physique/2026/claude-code.md` | `61a50e2e5d06f263769f7c3132dd15c3` | `cab5e0ca0a847ee4a900c1be33cd7a36` |
| `copies/mines-ponts/mp/chimie/2026/claude-code.md` | `6435819f7cd00493455424e31225a8c4` | `bbaaf319d8f0b698cbfcbeaa8fba4332` |
| `copies/mines-ponts/mp/informatique/2026/claude-code.md` | `e1a53b602abb87590c98615445836c94` | `15a54870a1e20cff8c0ce0bcb9a86da4` |
| `copies/mines-ponts/mp/maths-1/2026/claude-code.md` | `4c8b9b0887e7b20bf153dd3282413aab` | `5dd28c0986681c675a588a975a1be56b` |
| `copies/mines-ponts/mp/maths-2/2026/claude-code.md` | `7362b2580419a77208702553987d96db` | `94efa0b7c39d840ee295e7be2a61fac3` |
| `copies/mines-ponts/mp/physique-1/2026/claude-code.md` | `8e341ab3e9b3772a7bdd062037fb8b77` | `0b53c8e53d3c99b2491b46aa8339cf89` |
| `copies/mines-ponts/mp/physique-2/2026/claude-code.md` | `c0ca55f89b247fef6df3f18549940cba` | `9770f23d5ef5a7cd395a3be77e279e37` |
| `copies/mines-ponts/mp/sciences-industrielles/2026/claude-code.md` | `6f540250c2031ad9f33a6d09bbd02fb0` | `2de445f8e9b7305b8480dc28954dfd6b` |
| `copies/mines-ponts/mpi/informatique-1/2026/claude-code.md` | `acde6f67660bb6c14510f0e17254cc00` | `944002ce071392fc789d54a47e5e72dd` |
| `copies/mines-ponts/mpi/informatique-2/2026/claude-code.md` | `9bc45bd86a4d14d0c04d5f7b9956ae5d` | `f4421fcca3f641f7e5ac24c727d45300` |
| `copies/mines-ponts/mpi/maths-1/2026/claude-code.md` | `cd0d72251a450514dfdc2da8234467c4` | `0ee6c43b7a19d70912dc19a92b698fe0` |
| `copies/mines-ponts/mpi/maths-2/2026/claude-code.md` | `9c1342635a5f408ffc76214bb8086607` | `b2dc298e504d48d52c607454ec228d61` |
| `copies/mines-ponts/mpi/physique-1/2026/claude-code.md` | `bea659226ad5883bdc11315d25e007c0` | `d2779c6e9471381daa491ab4e622a53c` |
| `copies/mines-ponts/mpi/physique-2/2026/claude-code.md` | `59ad2eeaaf6336ec35991a15a0ae2b91` | `cd9ad40f801a89d7f55bb245ee74e7cd` |
| `copies/mines-ponts/pc/chimie/2026/claude-code.md` | `605058a8b462ac940148473e6276d84e` | `d7335e6e901b75bdc519c1b3a58802bf` |
| `copies/mines-ponts/pc/maths-1/2026/claude-code.md` | `a4df678e1ba45815036ae51c5d6558d4` | `bb4c17263b301ad683546c09409482f9` |
| `copies/mines-ponts/pc/maths-2/2026/claude-code.md` | `15dd1aa2e9f3d5e383807d8abe53802d` | `10ddaf675adcdd25350844130e2897c2` |
| `copies/mines-ponts/pc/physique-1/2026/claude-code.md` | `58ede7e441cd1de2fb56721cda7ad172` | `7b23925b9d923e674cfce073e8ac4d6c` |
| `copies/mines-ponts/pc/physique-2/2026/claude-code.md` | `d6f872d4c2432f0933cf9a501f7c5f4c` | `10e2226c5f424a1b2835026739f88928` |
| `copies/mines-ponts/psi/chimie/2026/claude-code.md` | `1e6a749e89058c2161c9bc058d467337` | `cba2099e84d6fcb04b58ae4595b4f7d1` |
| `copies/mines-ponts/psi/maths-1/2026/claude-code.md` | `1de33a940776675d58a0e065142c1534` | `6de350b2a042501199c48203e82ed46b` |
| `copies/mines-ponts/psi/maths-2/2026/claude-code.md` | `0134a395e61e26b1975db81ec376aed6` | `7ac737042360f4905274cce4ca57c663` |
| `copies/mines-ponts/psi/physique-1/2026/claude-code.md` | `3c16d5beaa7f4ee9447cf6ed3c9a417f` | `0e683829c3038081086279b8e0bc5d7d` |
| `copies/mines-ponts/psi/physique-2/2026/claude-code.md` | `58269192f4e7b97e08f9f766bb8ae455` | `bf94867eead43a40a56bcbe3542830d1` |
| `copies/mines-ponts/psi/sciences-industrielles/2026/claude-code.md` | `cdba7458e827bbbd98ccfe9cae9dfd43` | `3cc8722c013ff6aeab33fd52bb916cd5` |
| `copies/x-ens/mp/informatique-a/2026/opus.md` | `cf28e7c903664312e4ccc6127c447e4e` | `7b3abd0567a8349f486c58c9c41ac1bf` |
| `copies/x-ens/mp/informatique-b/2026/opus.md` | `e3b50689b7a039a711c747079b522d14` | `9598212e9d68ea0df9db1a3c3a736a9b` |
| `copies/x-ens/mp/maths-a/2026/opus.md` | `be3cd685a6689a1a6671e9fa291a1dd1` | `a8a6c1e884a5f11ca740b5f414d0f08d` |
| `copies/x-ens/mp/physique/2026/opus.md` | `830382489c8a1347765337fdd3d87775` | `a35e373cd3e785dd4cc1fd2f61a8d3da` |
| `copies/x-ens/mpi/informatique-c/2026/opus.md` | `464bbd6b46096ace8524b2687a1db656` | `c821df2024f9e1f4237518848eabb21d` |
| `copies/x-ens/mpi/physique-mpi/2026/opus.md` | `d5077bcd8e25c6b75cb554616b487c04` | `a35c8bd8b60d6e7b7b711e3f8912a763` |
| `copies/x-ens/pc/maths-pc/2026/claude-code.md` | `0779daaff4d2b932fd696ee151134e68` | `25deb9584b73ad18c493e64dad89932c` |
| `copies/x-ens/pc/physique-b/2026/claude-code.md` | `b17d9cc5360289e28a6f61989acc3647` | `47c6672e4337dd0443a7382c564f7fd8` |
| `copies/x/mp/maths-b/2026/opus.md` | `530f5dadea9b98f60e70d536d85482d8` | `a0060bf4bc01dfc9c7418ca534cdd45f` |
| `copies/x/mp/physique-et-si/2026/opus.md` | `1c6b8c48a92f83c05e34d85fe28506b2` | `e2db567957ac81ee8758eceed26f6719` |
| `copies/x/pc/physique-a/2026/claude-code.md` | `9515a56d949aae0e536b0e4856c22d3a` | `3a3decb8c59e262f483047e775d3c5d6` |
