> **Terminé le 2026-11-11** : les branches citées ci-dessous sont archivées en tags `archive/…`.

# Prompt — session cloud « révision jury 2026, lot NN »

> Lancement : « Exécute docs/prompts/revision-jury-lot.md (branche donnees/revision-jury-2026)
> pour le lot 03. » Le numéro de lot est le seul paramètre. Une session relancée sur le même lot
> reprend là où la précédente s'est arrêtée.

Tu travailles sur le dépôt `knoel99/prepa` (sujets et corrigés de concours). Les corrigés 2026
(brut et guidé) ont été écrits **avant** la parution des rapports de jury. Ces rapports sont
maintenant parus pour la plupart des épreuves. Ta mission, pour chaque épreuve de **ton lot** :

- **mode `jury`** (rapport 2026 disponible) : relire les deux corrigés à la lumière du rapport du
  jury de l'épreuve, les corriger, et **aérer les formules** ;
- **mode `aeration`** (pas de rapport 2026) : seulement aérer les formules, sans changer le fond
  (corrige une erreur flagrante si tu en vois une, et note-la dans la revue).

Tu travailles sans surveillance : ne pose pas de question, tranche et consigne tes choix.

## 0. Mise en place

```bash
git fetch origin
git checkout -B revision-jury-2026-lot-NN origin/revision-jury-2026-lot-NN 2>/dev/null \
  || git checkout -B revision-jury-2026-lot-NN origin/donnees/revision-jury-2026
awk -F'\t' '$1=="NN"' data/generated/corriges/MANIFESTE-REVISION-2026.tsv
```

(Remplace `NN` par ton numéro de lot sur deux chiffres.)

- Lis **en entier** `docs/CORRIGES.md` : c'est la doctrine, elle **prime** sur tout le reste. Lis
  en particulier « Formules aérées » et la règle `[!JURY]` (rapport de la session, citation mot
  pour mot).
- Colonnes du manifeste : `lot`, `slug`, `mode` (`jury` ou `aeration`), `sujet` (un ou plusieurs
  chemins séparés par des virgules ; le PDF fait foi), `rapport_2026` (PDF de l'extrait du rapport
  pour cette épreuve, avec un `.md` jumeau issu de l'OCR quand il existe ; vide en mode
  `aeration`), et `rapport_url` (document officiel complet).
- Pour un rapport commun à plusieurs épreuves (Mines-Ponts, ATS), le PDF fourni est **l'extrait**
  de l'épreuve : page de garde, remarques générales de la discipline, section de l'épreuve,
  annexe.
- **Reprise** : saute toute épreuve dont `data/generated/corriges/revue-jury_<slug>.md` existe
  déjà sur ta branche et pour laquelle `python3 scripts/verifier_corriges.py <slug>` répond `[ok]`.

## 1. Une épreuve à la fois, déléguée à un sous-agent

Confie **chaque épreuve à un sous-agent** (outil Agent, deux en parallèle au maximum), avec ce
brief, le slug et la ligne du manifeste :

> Lis `docs/CORRIGES.md` (doctrine, à suivre à la lettre). Épreuve `<slug>`, mode `<mode>`,
> sources : `<ligne du manifeste>`. Fichiers à réviser dans `data/generated/corriges/` :
> `corrige-brut_<slug>.md`, `corrige-guide_<slug>.md`, `corrige_<slug>.meta.json`.
> 1. **Sujet** : relis-le (outil Read sur le PDF, par tranches de 20 pages au plus) pour avoir la
>    numérotation exacte et l'énoncé de chaque question sous les yeux.
> 2. **Rapport 2026** (mode `jury`) : lis l'extrait PDF en entier (le `.md` aide à citer, le PDF
>    fait foi). Relève, question par question : les réponses ou résultats attendus quand le rapport
>    les donne, les justifications exigées, les erreurs fréquentes, les remarques de rédaction, et
>    les statistiques utiles (taux de réussite, questions discriminantes).
> 3. **Revue** : compare chaque question des deux corrigés à ces attentes. Quand le rapport donne
>    un résultat différent du corrigé, **refais le calcul** (Python, sympy, numpy si besoin) avant
>    de trancher. Le rapport peut aussi se tromper ou être ambigu : dis-le alors dans la revue.
>    Écris `data/generated/corriges/revue-jury_<slug>.md` : un résumé (corrections de fond,
>    ajouts dus au rapport), puis un tableau
>    `| Question | Ce que dit le rapport 2026 (page) | Écart dans le corrigé | Correction faite |`,
>    puis une section « Incertitudes ». En mode `aeration`, la revue se limite à une ligne de
>    résumé et à la liste des erreurs éventuellement corrigées.
> 4. **Corrigé brut** : corrige le fond. Ajoute les justifications que le jury exige et qui
>    manquent. Ne change ni la numérotation ni le périmètre. Pas d'encadré pédagogique dans le
>    brut.
> 5. **Corrigé guidé** : même correction de fond. Puis, en mode `jury` :
>    - les `[!JURY]` s'appuient désormais sur le **rapport 2026** de l'épreuve (« rapport 2026 ») ;
>      remplace les renvois au rapport 2025 quand le rapport 2026 dit quelque chose sur la
>      question ; garde un renvoi 2025 seulement s'il apporte encore quelque chose ;
>    - une citation entre guillemets reproduit le rapport **mot pour mot** (vérifie-la dans le PDF) ;
>      sinon, paraphrase sans guillemets ;
>    - transforme les erreurs fréquentes relevées par le jury en `[!PIEGE]` là où elles éclairent,
>      et signale dans la présentation ou le bilan les questions que le jury juge discriminantes ;
>    - pas de remplissage : un encadré n'est ajouté que s'il apporte quelque chose.
> 6. **Aération des formules** (les deux corrigés, dans tous les modes) : une relation par ligne ;
>    un calcul en plusieurs étapes passe dans `$$\begin{aligned} … \end{aligned}$$`, une étape par
>    ligne ; pas plus de trois formules en ligne par phrase, et des paragraphes courts ; pas
>    d'égalités enchaînées par `\quad` ou une virgule dans un même bloc. Le contenu mathématique ne
>    change pas pendant cette passe : relis chaque bloc réécrit.
> 7. Ne touche ni aux figures (`figures/<slug>/`, liens `![…](figures/…)`), ni à l'avertissement de
>    tête, ni aux titres de questions. Aucune marque, aucun nom de site ou d'outil interne.
> 8. **Méta** : dans `corrige_<slug>.meta.json`, ne touche pas à `epreuve` ni à `slug`. En mode
>    `jury`, mets `source.rapport_reference` au chemin de l'extrait du rapport 2026. Ajoute
>    `"revision": {"date": "<AAAA-MM-JJ>", "mode": "<mode>", "modele": "<id du modèle de la
>    session>", "rapport": "<rapport_url ou null>", "corrections_fond": <n>,
>    "citations_jury_2026": <n>}`, et `sorties.revue_jury` = `revue-jury_<slug>.md`.
> 9. Lance `python3 scripts/verifier_corriges.py <slug>` jusqu'à obtenir `[ok]`. Les alertes `!`
>    de densité (« formules en ligne », « relations sur une ligne de bloc ») doivent **toutes**
>    disparaître ; s'il en reste une, justifie-la en une ligne dans la revue.
> 10. Réponds en 5 lignes : corrections de fond, citations du rapport 2026 ajoutées, alertes
>     restantes, incertitudes.

À la fin de **chaque** épreuve, c'est toi (l'agent principal) qui commites et pousses :

```bash
git add -f data/generated/corriges/corrige-brut_<slug>.md data/generated/corriges/corrige-guide_<slug>.md \
  data/generated/corriges/corrige_<slug>.meta.json data/generated/corriges/revue-jury_<slug>.md
git commit -m "Révision jury 2026 <slug> (<mode>)"
git push -u origin revision-jury-2026-lot-NN
```

## 2. Clôture du lot

Écris `data/generated/corriges/BILAN-REVISION-LOT-NN.md` : un tableau
`| slug | mode | corrections de fond | citations 2026 | alertes restantes | incertitudes |`, les
épreuves non terminées, et les écarts récurrents entre nos corrigés et les attentes des jurys.
Commite et pousse ce fichier.

## Règles

- Tu ne modifies **que** les fichiers de `data/generated/corriges/` qui portent un slug de ton lot,
  plus `BILAN-REVISION-LOT-NN.md`. Pas de code, pas de docs, pas de manifeste, pas de `.tex` ni de
  `.pdf` (ils sont régénérés depuis le Markdown après la campagne).
- **N'ouvre pas de PR et ne fusionne rien.** La branche poussée suffit.
- L'exactitude prime sur la vitesse. Un doute qui persiste se dit dans la revue ; il ne se
  maquille pas en réponse assurée.
- Écris en français soigné.
