# Prompt — session cloud « collecte historique, vague H1 lot X » ou « vague H5 »

> Lancement : une session par lot, partie de la branche qui porte ce fichier. Paramètres : la
> vague (`H1`, `H2`, `H3` ou `H5`) et le lot. Une session relancée reprend son
> fichier de sortie. Plan et volumétrie : `docs/couverture-nationale/collecte-historique/PLAN.md`.

Tu travailles sur `knoel99/prepa` (projet en français). Ta mission est celle de
`docs/prompts/collecte-masse.md`, **que tu lis en entier et appliques**, sections 0 à 4
(lecture préalable, règles non négociables, script, schéma de sortie, périmètre des lots), avec
les seules différences ci-dessous. Tu ne rédiges aucun corrigé. Tu travailles sans
surveillance : tranche toi-même et consigne tes choix.

## Différences pour la vague H1 (sessions 2000 à 2014)

- **Période** : sessions 2014 à 2000, des plus récentes aux plus anciennes. Une épreuve ou un
  concours qui n'existait pas encore (création, réforme, changement de nom) : une seule ligne
  `non_applicable` par épreuve et par période, avec la date de création et sa preuve, pas une
  ligne par session. Un concours qui a changé de nom (ex. ENA → INSP) se recense sous le nom de
  l'époque, avec le nom actuel en remarque.
- **Inventaire de l'existant** : `inventorier_couverture.py ... --debut 2000 --fin 2014`.
- **Archive web.** Beaucoup de pages officielles de cette époque ont disparu. Tu peux consulter
  leur copie dans l'archive web (Internet Archive), par ses pages ou par son API CDX documentée,
  à partir d'une URL officielle que tu as réellement trouvée (lien d'une page actuelle, ancienne
  adresse citée par l'organisateur). L'URL de la ligne est alors celle de la capture, et la
  `remarque` commence par `archive web de <URL officielle>, capture du <AAAA-MM-JJ>`. Pas de
  rafale : le délai d'au moins 1 s par hôte vaut aussi pour l'archive. Une capture qui n'est pas
  le PDF attendu (page d'erreur, HTML) → `douteux`.
- **Associations** : pour 2000–2014, l'APMEP et des associations disciplinaires gardent des
  sujets officiels scannés. Ils restent un `sujet` si le document est la reproduction intégrale
  du sujet officiel (en-tête, code, session) ; note `remarque : reproduction APMEP du sujet
  officiel`. Un énoncé ressaisi ou adapté n'est pas un sujet officiel : `douteux`.
- **Sortie** : `docs/couverture-nationale/collecte-historique/lot-H1-X.tsv` (colonne `lot` =
  `H1-X`) et `lot-H1-X.md`, même schéma de 20 colonnes. Vérification par
  `collecter_manifeste.py` sur ce fichier.
- **Modèles** : tu peux confier le relevé d'une page d'index à des sous-agents
  `model: "haiku"` (trois au plus en parallèle) ; tu gardes l'arbitrage, la complétude des
  sujets en plusieurs pièces et l'identité de chaque document.

## Différences pour les vagues H2 (1980–1999) et H3 (1950–1979)

- **Période** : H2 = sessions 1999 à 1980, H3 = 1979 à 1950, des plus récentes aux plus
  anciennes. Même règle `non_applicable` que H1 pour une épreuve qui n'existait pas encore.
- **Lots** (paramètre `X`) : `S` scolaire (bac, BEPC/brevet, CAP/BEP), `P` post-bac (X, ENS,
  écoles d'ingénieurs et de commerce, IEP, Concours général et olympiades), `E` enseignement et
  fonction publique (agrégations, CAPES, CAPET, CAPLP, instituteurs/CRPE, ENA, concours
  administratifs), `A` autres (santé, arts, secteurs restants ; H2 seulement, H3 le rattache à
  `P`).
- **Sources joignables d'abord.** Depuis le cloud, `web.archive.org`, `education.gouv.fr`,
  `eduscol.education.gouv.fr` et `gallica.bnf.fr` refusent la connexion
  (`docs/couverture-nationale/collecte-historique/sources-non-joignables.md`). Cherche les sites
  de jury, d'écoles, d'associations (APMEP, UdPPC, sociétés savantes), d'universités et
  d'archives numérisées joignables (archive.org hors Wayback, bibliothèques universitaires,
  HAL). Une source connue mais non joignable : une ligne `bloque` par source et par groupe
  d'épreuves, avec la page ou la capture (API `archive.org/wayback/available`), remarque
  « à récupérer à la main ».
- **Reproductions** : une ressaisie (APMEP ou autre) n'est pas un sujet officiel : `douteux`,
  remarque « ressaisie de <source> », comme en H1. Un scan intégral du sujet officiel est un
  `sujet`.
- **Droits** : un recueil commercial d'annales (éditeur) n'est jamais une source : au plus une
  mention en remarque.
- **Sortie** : `docs/couverture-nationale/collecte-historique/lot-<vague>-X.tsv` (colonne `lot`
  = `H2-S`…) et `.md`, même schéma ; vérification par `collecter_manifeste.py`.
- **Modèles** : sous-agents `model: "haiku"` pour relever un index, trois au plus ; tu gardes
  l'arbitrage.
- **Ne t'arrête pas après une première source** : continue tant qu'il reste des sources
  joignables pour ton lot, puis rends le rapport.

## Différences pour la vague H5 (Moyen Âge et Ancien Régime, exploratoire)

But : **recenser** ce qui subsiste des examens et concours d'avant la Révolution, et sous quelle
forme, pour décider ensuite s'il y a quelque chose à publier. Quelques centaines de lignes au
plus.

- **Pistes** (à vérifier, ce sont des hypothèses) : grades de l'Université de Paris (arts,
  droit, médecine, théologie : questions disputées, quodlibets) ; concours pour les cures après
  le concile de Trente (statuts synodaux, archives diocésaines) ; concours de chaires des
  facultés de droit et de médecine ; agrégation d'avant 1789.
- **Sources** : Gallica (BnF), Archives nationales, bibliothèques et archives numérisées
  publiques, éditions savantes en accès libre. La littérature secondaire (histoire des
  universités) sert à savoir où chercher, jamais de source d'un document.
- **Nature des lignes** : `type=sujet` pour un énoncé de question d'examen effectivement
  conservé ; épreuve purement orale sans trace écrite → `oral_seulement` avec la référence qui le
  dit. `session` = année ou siècle (`1482`, `XVe`). `zone` = ville ou diocèse. Pour un document
  d'un volume numérisé, `url` = le document, `remarque` = folios ou pages.
- **Sortie** : `docs/couverture-nationale/collecte-historique/lot-H5.tsv` (colonne `lot` =
  `H5`) et `lot-H5.md`, qui répond clairement : qu'est-ce qui existe, en quelle langue, sous
  quelle forme, avec quels droits, et est-ce un sujet de concours au sens du site ?
- **Modèle** : pas de sous-agent Haiku ; l'identification demande du jugement.

## Branche et commits

Ta branche de sortie est `donnees/collecte-historique-<vague>[-lot-X]`. Commits fréquents, en
français, terminés par la ligne `Co-Authored-By:` du modèle réel de la session. Pas de PR, rien
fusionné, rien publié.
