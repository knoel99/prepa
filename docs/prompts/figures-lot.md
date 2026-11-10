# Prompt — session cloud « figures des corrigés 2026, lot NN »

> Lancement : la routine dit « Ton lot est NN ». Le prompt se lit sur la branche `corriges-figures` :
> `git show origin/corriges-figures:docs/prompts/figures-lot.md`. Une session relancée sur le même
> lot reprend là où la précédente s'est arrêtée.

Tu travailles sur le dépôt `knoel99/prepa` (site de sujets et corrigés de concours). Les 140 épreuves 2026 ont déjà un
**corrigé brut** et un **corrigé guidé** (Markdown + KaTeX, `docs/CORRIGES.md`). Lors de leur
rédaction, les figures TikZ des copies IA source ont été remplacées par des descriptions en mots.
Ta mission, pour chaque épreuve de **ton lot** : **réanalyser** le sujet, la copie IA source et les
deux corrigés, repérer les endroits où un **schéma** aide vraiment à comprendre, **dessiner ces
schémas avec le skill `schematic-figure`**, puis les **insérer comme images Markdown** dans les deux
corrigés. Tu travailles sans surveillance : ne pose pas de question, tranche toi-même et consigne
tes choix.

## 0. Mise en place

```bash
git fetch origin
git checkout -B figures-2026-lot-NN origin/figures-2026-lot-NN 2>/dev/null \
  || git checkout -B figures-2026-lot-NN origin/corriges-2026-lot-NN
awk -F'\t' '$1=="NN"' data/generated/corriges/MANIFESTE-2026.tsv
```

Lis `docs/CORRIGES.md` et `CLAUDE.md`. Le manifeste donne pour chaque épreuve son `slug`, la
`copie_source` (.tex, souvent avec des `tikzpicture`), le `sujet` (PDF qui fait foi) et le
`rapport_reference`.

**Installer le skill** (licence MIT) :

```bash
git clone --depth 1 https://github.com/lgwrightlab/schematic-figure /tmp/schematic-figure
mkdir -p ~/.claude/skills && cp -r /tmp/schematic-figure/.claude/skills/* ~/.claude/skills/
export SF=~/.claude/skills/schematic-figure            # SKILL.md, reference/, foundation/
```

Le skill a été copié en cours de session : il n'apparaîtra peut-être pas dans l'outil Skill. Ce
n'est pas grave. **Lis `$SF/SKILL.md`** puis les fichiers `reference/` qu'il cite
(`process.md`, `modes.md`, `style.md`, `principles.md`, `lib-api.md` et le `lib-<domaine>.md`
utile), et **suis-les comme si le skill était chargé**. Les outils se lancent depuis
`$SF/foundation` avec `--root <dossier de travail>` : la fondation n'est pas recopiée.

**Prérequis** : Node ≥ 22 et un Chromium. Vérifie dans cet ordre, et arrête-toi au premier qui
marche :
1. `node --version` (si < 22 : `nvm install 22`, ou le binaire officiel de nodejs.org dans `/tmp`) ;
2. un Chromium déjà présent (`which chromium chromium-browser google-chrome`, `ls ~/.cache/ms-playwright`) ;
3. `npx -y playwright@1.49.1 install --with-deps chromium`, puis
   `export CHROME=$(ls ~/.cache/ms-playwright/chromium-*/chrome-linux/chrome | head -1)` ;
4. `sudo apt-get install -y chromium` (ou `chromium-browser`).

**Test de fumée** : rends `demo/figure.js` de la fondation avec `tools/render.mjs --quick`
(voir `process.md` § Layout). Si aucun rendu n'est possible après ces essais, écris
`data/generated/corriges/BLOCAGE-FIGURES-LOT-NN.md` (commandes essayées, erreurs exactes),
commite, pousse et **arrête-toi** : ne remplace pas le skill par un autre outil de dessin.

**Reprise** : saute toute épreuve dont `corrige_<slug>.meta.json` a déjà une clé `"figures"`.

## 1. Une épreuve à la fois, déléguée à un sous-agent

Confie **chaque épreuve à un sous-agent** (outil Agent, deux en parallèle au maximum). Transmets-lui
ce brief avec le slug, la ligne du manifeste et le chemin `$SF` :

> Épreuve `<slug>`, sources : `<ligne du manifeste>`. Skill : lis `$SF/SKILL.md` et les références
> qu'il cite, puis suis-les.
>
> **A. Réanalyse.** Lis le sujet (PDF, par tranches de 20 pages au plus), la copie source `.tex`
> (relève chaque `tikzpicture` et ce qu'elle montre), puis `corrige-brut_<slug>.md` et
> `corrige-guide_<slug>.md`. Dresse la liste des schémas utiles : un endroit où un lecteur de prépa
> comprend mieux avec un dessin qu'avec du texte. Cas typiques : circuit, montage optique ou de
> chimie, bilan de forces, géométrie (figure de la question), cycle thermodynamique (allure), graphe,
> arbre, automate, structure de données ou état d'un algorithme, schéma-bloc, courbe d'allure qui
> porte le raisonnement, schéma de principe en SI ou en biologie. **Zéro schéma est une réponse
> valable** (français, philosophie, langues, sujets purement calculatoires). Un schéma qui ne fait
> que décorer est refusé. Vise **6 schémas au plus** par épreuve, et donne la priorité à ceux qui
> remplacent une description en mots laissée à la place d'une figure TikZ. Ne reproduis pas une
> figure du sujet à l'identique : redessine-la seulement si la solution l'annote ou la complète.
> En relisant, si tu vois une **erreur manifeste** dans un corrigé, corrige-la et consigne-la dans
> `revue_<slug>.md`, sous une section `## Seconde relecture (figures)` (tableau
> `| Question | Problème | Correction |`). Ne réécris rien d'autre.
>
> **B. Dessin, un schéma à la fois.** Dossier de travail `/tmp/fig/<slug>/<nom>/` (structure de
> `process.md`, `--root` sur ce dossier). `<nom>` est en kebab-case ASCII et commence par la
> question, par ex. `q12-circuit-rlc` ou `partie2-montage-michelson`. Options du skill :
> `mode=describe` (la description vient du corrigé et du sujet), `route=flat`, `depth=standard`,
> `web=off`, `figure.format='journal'`, largeur 89 mm (120 mm si le schéma est large), fond blanc
> opaque (**pas** de `--transparent` : le site affiche la figure sur une carte blanche, y compris
> en thème sombre). Textes **en français**, notations **identiques** au sujet et au corrigé (mêmes
> lettres, mêmes indices, mêmes orientations et conventions de signe), rien sur la figure qui
> relève de la légende. `docs/facts.md` cite pour chaque libellé la question du sujet ou la ligne du
> corrigé d'où il vient. La passe de fidélité (step 9) vérifie chaque sens de flèche, polarité,
> ordre et connexion contre ces faits. Rendu complet `tools/render.mjs`, gate `tools/check.mjs`
> sans FAIL. Regarde le PNG avant de valider : texte lisible, rien qui se chevauche.
>
> **C. Livrables, par schéma.**
> - `data/generated/corriges/figures/<slug>/<nom>.svg` : le SVG autonome produit par le skill.
>   Il ne doit contenir **aucun** `<script>`, attribut `on…=`, ni lien externe (`href` vers http).
>   Taille visée < 400 Ko.
> - `data/generated/corriges/figures/<slug>/src/<nom>/` : `figure/figure.js` (et `parts.js`,
>   `data/` s'il y en a), `docs/spec.md`, `docs/facts.md`, `docs/caption.md`. Pas les PNG ni les PDF.
>
> **D. Insertion dans les deux corrigés.** Insère le schéma dans `corrige-brut_<slug>.md` **et**
> dans `corrige-guide_<slug>.md`, à l'endroit où il sert. Dans le guidé, c'est dans la
> `#### Solution` correspondante, ou dans « Présentation du sujet » pour un schéma de mise en
> situation. Jamais dans un encadré `> [!…]`. Syntaxe imposée, seule dans son paragraphe (ligne
> vide avant et après) :
>
> `![Figure N — légende courte et autoportante](figures/<slug>/<nom>.svg)`
>
> Le chemin est **relatif au dossier `data/generated/corriges/`**, ce qui permet l'aperçu sur
> GitHub et dans VS Code. La plateforme le réécrit à l'ingestion en URL du site. **Interdits** : une
> balise `<svg>` ou `<img>` en HTML, une URI `data:`, un chemin absolu ou une URL http (le moteur
> Markdown du site affiche le HTML brut comme du texte et vide les `data:`). Numérote les figures
> dans l'ordre d'apparition, par corrigé. Si une description en mots remplaçait la figure, raccourcis-la
> pour qu'elle complète le schéma au lieu de le répéter.
>
> **E. Méta.** Ajoute à `corrige_<slug>.meta.json` une clé
> `"figures": [{"fichier": "figures/<slug>/<nom>.svg", "question": "Q12", "legende": "…"}]`,
> avec une liste vide si l'épreuve n'a besoin d'aucun schéma.
>
> **F. Contrôles.** `python3 scripts/verifier_corriges.py <slug>` doit répondre `[ok]`, puis lance
> ce contrôle des images, qui ne doit rien afficher :
>
> ```bash
> python3 - <<'PY' <slug>
> import json, re, sys, pathlib
> s = sys.argv[1]; d = pathlib.Path("data/generated/corriges")
> meta = json.loads((d / f"corrige_{s}.meta.json").read_text())
> declarees = {f["fichier"] for f in meta.get("figures", [])}
> vues = set()
> for n in (f"corrige-brut_{s}.md", f"corrige-guide_{s}.md"):
>     t = (d / n).read_text()
>     if re.search(r"<svg|<img|data:image|\]\((?:/|https?:)", t): print(n, ": HTML, data: ou chemin absolu interdit")
>     for p in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", t):
>         vues.add(p)
>         if not p.startswith(f"figures/{s}/") or not (d / p).is_file(): print(n, ": image introuvable", p)
> for p in declarees ^ vues: print("méta et corrigés ne concordent pas :", p)
> for p in (d / "figures" / s).glob("*.svg"):
>     x = p.read_text(errors="ignore")
>     if re.search(r"<script|\son\w+=|href=\"https?:", x): print(p, ": contenu actif ou lien externe")
>     if p.stat().st_size > 400_000: print(p, ": plus de 400 Ko")
> PY
> ```
>
> **G. Réponse en 5 lignes** : nombre de schémas (et pourquoi zéro le cas échéant), questions
> couvertes, erreurs corrigées en seconde relecture, points incertains.

À la fin de **chaque** épreuve, c'est toi (l'agent principal) qui commites et pousses :

```bash
git add -f data/generated/corriges/*_<slug>.md data/generated/corriges/corrige_<slug>.meta.json \
  data/generated/corriges/figures/<slug> 2>/dev/null
git commit -m "Figures <slug> : N schéma(s) dans les corrigés brut et guidé"
git push -u origin figures-2026-lot-NN
```

## 2. Clôture du lot

Écris `data/generated/corriges/BILAN-FIGURES-LOT-NN.md` : un tableau
`| slug | schémas | questions couvertes | erreurs corrigées | remarques |`, les épreuves non
terminées, et ce que tu as observé sur le skill (parts manquantes, défauts récurrents de rendu).
Commite et pousse.

## Règles

- Tu ne modifies **que** des fichiers de `data/generated/corriges/` qui portent un slug de ton lot
  (corrigés, revue, méta, `figures/<slug>/`) et `BILAN-FIGURES-LOT-NN.md`. Pas de code, pas de
  docs : la session plateforme travaille en parallèle sur l'affichage.
- **N'ouvre pas de PR et ne fusionne rien vers `master`.** La branche poussée suffit.
- L'exactitude prime : un schéma faux est pire qu'aucun schéma. Dans le doute sur une géométrie
  ou un sens de flèche, reste schématique et dis-le dans la revue.
- Écris en français soigné.
