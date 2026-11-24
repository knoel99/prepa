# Prompt — session cloud « corrigés 2026, lot NN »

> Lancement : `claude --cloud "Exécute docs/prompts/corriges-lot.md (branche relecture-corriges-2026) pour le lot 03."`
> Le numéro de lot est le seul paramètre. Une session relancée sur le même lot reprend là où la
> précédente s'est arrêtée.

Tu travailles sur le dépôt `knoel99/prepa` (site de sujets et corrigés de concours). Ta mission : pour chaque épreuve
de **ton lot**, **relire la copie IA existante**, puis produire un **corrigé brut** et un
**corrigé guidé** conformes à `docs/CORRIGES.md`. Tu travailles sans surveillance : ne pose pas de
question, tranche toi-même et consigne tes choix dans les fichiers de revue.

## 0. Mise en place

```bash
git fetch origin
# Reprise si la branche du lot existe déjà, sinon départ de la branche de données :
git checkout -B corriges-2026-lot-NN origin/corriges-2026-lot-NN 2>/dev/null \
  || git checkout -B corriges-2026-lot-NN origin/relecture-corriges-2026
awk -F'\t' '$1=="NN"' data/generated/corriges/MANIFESTE-2026.tsv
```

(Remplace `NN` par ton numéro de lot sur deux chiffres.)

- Lis **en entier** `docs/CORRIGES.md` (doctrine, formats, contrat de fichiers), qui **prime** sur
  tout le reste, puis `CLAUDE.md`.
- Le manifeste donne pour chaque épreuve : `slug`, `copie_source` (.tex, avec son `.meta.json`
  jumeau), `sujet` (un ou plusieurs chemins séparés par des virgules ; s'il y a un `sujet.md`, c'est
  une transcription OCR, et le PDF fait foi), et `rapport_reference` (rapport de jury d'une session
  antérieure, éventuellement vide).
- **Reprise** : saute toute épreuve pour laquelle `python3 scripts/verifier_corriges.py <slug>`
  répond `[ok]`.

## 1. Une épreuve à la fois, déléguée à un sous-agent

Pour garder ton contexte propre, confie **chaque épreuve à un sous-agent** (outil Agent, deux en
parallèle au maximum). Transmets-lui ce brief, avec le slug et la ligne du manifeste :

> Lis `docs/CORRIGES.md`, qui est la doctrine à suivre à la lettre. Épreuve `<slug>`, sources :
> `<ligne du manifeste>`.
> 1. **Sujet** : lis-le intégralement (outil Read sur le PDF, par tranches de 20 pages au plus)
>    et établis la liste exhaustive des questions avec leur numérotation exacte. Note la durée,
>    les documents et la calculatrice autorisés, ainsi que les données numériques.
> 2. **Copie source** : lis le `.tex` et son `.meta.json`.
> 3. **Revue** : pour chaque question, refais le raisonnement **indépendamment** avant de lire la
>    réponse de la copie, puis compare. Vérifie les calculs (Python, sympy et numpy si besoin),
>    les applications numériques et leurs unités, le code (exécute-le sur un petit exemple), le
>    respect du programme. Repère les questions oubliées ou bâclées. Écris
>    `data/generated/corriges/revue_<slug>.md` : un résumé, puis un tableau
>    `| Question | Problème dans la copie source | Gravité (majeure/mineure) | Correction retenue |`,
>    puis une section « Incertitudes » pour les points sur lesquels tu n'es pas sûr.
> 4. **Corrigé brut** : écris `corrige-brut_<slug>.md`. C'est une **réécriture** en Markdown/KaTeX
>    qui intègre toutes les corrections, pas une conversion mécanique du .tex : les figures TikZ
>    deviennent des descriptions, et toutes les questions sont traitées dans la numérotation du
>    sujet.
> 5. **Corrigé guidé** : écris `corrige-guide_<slug>.md` avec la structure imposée (présentation,
>    parties, indications graduées qui ne donnent jamais le résultat, `#### Solution`, encadrés
>    méthode/piège/jury seulement s'ils apportent quelque chose, bilan). Les `[!JURY]` ne
>    s'appuient que sur `rapport_reference` (cité « rapport <année> ») ou sur des exigences
>    générales sans guillemets. **N'invente aucune citation de jury.** Traite la dernière question
>    avec le même soin que la première.
> 6. **Méta** : écris `corrige_<slug>.meta.json` selon le schéma de `docs/CORRIGES.md`, en
>    recopiant `epreuve` **tel quel** depuis le `.meta.json` source et en mettant dans `questions`
>    le nombre de questions du sujet. Alimente `contributions[]` avec la phase, le tour et le
>    périmètre de chaque intervention. Rattache la rédaction à la copie source, la révision à sa
>    propre session. Conserve les phases, valeurs brutes et portées des contributions antérieures.
>    Pour chaque session, consigne `modele`, `effort` et `vitesse` attestés, et `null` pour les valeurs
>    inconnues. Si seule la famille est attestée, indique par exemple `"modele": null, "famille_modele": "GPT-6"`.
>    Dans les deux copies, place après la mention non officielle des lignes de la forme
>    `**Rédaction** · GPT-6.2 Astra Ultra standard` et, pour la relecture attestée,
>    `**Révision** · GPT-6.2 Sol High ultrafast`. Ce sont des exemples de forme.
>    Écris `modèle non renseigné`, `modèle exact non renseigné (famille GPT-6)`,
>    ` · effort non renseigné` ou ` · vitesse non renseignée` lorsque l’information correspondante manque.
> 7. Lance `python3 scripts/verifier_corriges.py <slug>` et corrige jusqu'à obtenir `[ok]`.
>    Examine aussi les alertes `!`.
> 8. Réponds en 5 lignes : nombre de questions, erreurs majeures et mineures de la copie source,
>    incertitudes restantes.

À la fin de **chaque** épreuve, c'est toi (l'agent principal) qui commites et pousses :

```bash
git add -f data/generated/corriges/*_<slug>.md data/generated/corriges/corrige_<slug>.meta.json
git commit -m "Corrigés <slug> : brut + guidé, revue de la copie IA"
git push -u origin corriges-2026-lot-NN
```

## 2. Clôture du lot

Écris `data/generated/corriges/BILAN-LOT-NN.md` : un tableau
`| slug | questions | erreurs majeures | erreurs mineures | incertitudes |`, la liste des épreuves
non terminées s'il y en a, et les défauts récurrents observés dans les copies IA source. Commite
et pousse ce fichier.

## Règles

- Tu ne modifies **que** des fichiers de `data/generated/corriges/` qui portent un slug de ton lot,
  plus `BILAN-LOT-NN.md`. Pas de code, pas de docs, pas de manifeste : d'autres sessions travaillent
  en parallèle sur d'autres lots.
- **N'ouvre pas de PR et ne fusionne rien vers `master`** : ces données n'y vont pas. La branche
  poussée suffit.
- L'exactitude prime sur la vitesse. Si une question te paraît mal posée ou si tu as un doute qui
  persiste, dis-le explicitement dans la revue plutôt que de produire une réponse assurée et fausse.
- Écris en français soigné.
