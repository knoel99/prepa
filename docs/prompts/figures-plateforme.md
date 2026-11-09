# Prompt — session cloud « plateforme : figures dans les corrigés »

> Lancement : la routine fait `git fetch origin && git checkout corriges-figures`, puis lit ce fichier.

Tu travailles sur le dépôt `knoel99/prepa` (site de sujets et corrigés de concours). En parallèle, dix sessions ajoutent
des **schémas SVG** aux corrigés brut et guidé 2026 (prompt `docs/prompts/figures-lot.md`). Ta
mission : que ces figures **s'affichent sur le site** et passent par la pipeline (fichiers →
R2 → base → front). Tu ne touches pas à `data/`. Tu travailles sans surveillance : ne pose pas de
question, tranche et documente tes choix dans la PR.

## Contrat des fichiers (fixé, les sessions de lot l'appliquent déjà)

- SVG autonome : `data/generated/corriges/figures/<slug>/<nom>.svg`, avec `<nom>` en kebab-case
  ASCII (`q12-circuit-rlc`). Les sources du dessin sont dans `figures/<slug>/src/<nom>/`, à ne pas
  publier.
- Dans `corrige-brut_<slug>.md` et `corrige-guide_<slug>.md`, chaque figure est un paragraphe seul :
  `![Figure N — légende](figures/<slug>/<nom>.svg)`, chemin relatif à `data/generated/corriges/`.
- `corrige_<slug>.meta.json` gagne `"figures": [{"fichier", "question", "legende"}]`.
- `<slug>` est le slug **source** de la méta. Pour 8 épreuves communes, c'est un slug composite
  (`centrale-supelec_mp-mpi_maths-1_2026`). En prod, leurs corrigés sont rattachés à **chaque fiche
  par filière** (`centrale-supelec_mp_maths-1_2026`, `…_mpi_…`), parce que la sync périodique R2
  supprime les fiches composites. Une URL de figure ne doit donc **pas** dépendre du slug de la
  fiche qui l'affiche.

## Constat à corriger (vérifié sur master)

`apps/web/src/lib/htmlCopie.ts` (remark → rehype, `defaultUrlTransform`, sans `rehype-raw`) :
- `![a](/chemin/absolu.svg)` donne un `<img>` correct ;
- `![a](figures/x.svg)` donne un `<img>` relatif, résolu sous `/epreuves/…`, donc 404 ;
- `data:image/...` : le `src` est vidé ;
- `<svg>` ou `<img>` en HTML brut : affiché **comme du texte**.
La CSP (Report-Only) a `img-src 'self' data: blob: …`. Une URL R2 publique tierce serait signalée.

## À faire

**Service des figures**
1. Une URL **même origine**, par ex. `/figures/corriges/<slug_source>/<nom>.svg`. Elle est servie par
   une route Next qui relaie vers Django avec l'en-tête secret (même modèle que
   `app/api/[...path]`), et Django lit la clé R2 `corriges/<slug_source>/figures/<nom>.svg` par le
   client de stockage existant. Regarde d'abord comment les PDF de copies et les documents R2 sont
   servis aujourd'hui, et réutilise ce chemin s'il convient. Valide `<slug>` et `<nom>` par une
   regex stricte et réponds 404 sinon. En-têtes : `Content-Type: image/svg+xml`,
   `X-Content-Type-Options: nosniff`,
   `Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; font-src data:; img-src data:`
   (un SVG ouvert directement dans un onglet ne doit rien exécuter), `Cache-Control` public long
   (une journée au moins, avec `stale-while-revalidate`).
2. `sync_docs_to_r2 --canonique --corriges-dir` envoie `figures/<slug>/*.svg` vers
   `corriges/<slug>/figures/<nom>.svg` (content-type `image/svg+xml`), sans `src/`. Il est idempotent.
   La sync périodique (`sync_r2`, préfixes `annales` et `copies`) doit continuer d'ignorer
   `corriges/` : vérifie-le par un test.

**Ingestion**
3. Une fonction pure partagée, par ex. `catalog.corriges.reecrire_figures(contenu, slug_source)`,
   remplace `](figures/<slug_source>/<nom>.svg)` par `](/figures/corriges/<slug_source>/<nom>.svg)`.
   Elle est idempotente et refuse (avertissement) une image qui sort de ce motif. `ingest_catalog`
   l'applique au brut et au guidé et recopie `figures` dans `meta`. Elle doit être réutilisable
   telle quelle par le script qui rattache les épreuves communes à chaque fiche par filière.
   Documente ce script dans `docs/PIPELINE.md` : c'est aujourd'hui un `manage.py shell` ad hoc, et
   une commande `--fiches-par-filiere` ou équivalente serait bienvenue si elle reste simple.

**Front** (respecter `apps/web/AGENTS.md`, lire la doc Next locale avant d'écrire une route)
4. Dans `htmlCopie` (passe rehype), un paragraphe qui ne contient qu'une image devient
   `<figure>` + `<img loading="lazy" decoding="async" alt="…">` + `<figcaption>` (texte de l'alt).
   La figure prend toute la largeur utile, sans débordement sur mobile, sur une **carte à fond blanc**
   avec marge interne dans les deux thèmes. Un lien « ouvrir en grand » mène au SVG. Le repli des
   `#### Solution` et des indications (`alertesCorrige`) doit continuer de marcher quand une figure
   est dedans. La vue Source garde le Markdown, et `CopierBouton` aussi.
5. Tests front (`node --test`) : image seule → `<figure>`, image dans une solution repliée, chemin
   relatif non réécrit (on documente le comportement), HTML brut toujours neutralisé.

**Contrôle et démo**
6. `scripts/verifier_corriges.py` : chaque image pointe vers `figures/<slug>/…svg` existant, pas de
   `<svg>`, `<img>`, `data:` ni chemin absolu, concordance avec `meta.figures`, SVG sans `<script>`,
   `on…=` ni `href` externe (erreur), et alerte au-delà de 400 Ko.
7. `seed_demo` : une petite figure SVG versionnée dans la démo, insérée dans le corrigé brut et le
   guidé, pour que `make dev` montre la fonctionnalité de bout en bout.
8. Vérifie qu'un SVG produit par le skill `schematic-figure`
   (`https://github.com/lgwrightlab/schematic-figure`, Node ≥ 22 et Chromium, demo
   `foundation/demo/figure.js`, `tools/render.mjs`) s'affiche dans un `<img>` comme le PNG : les
   polices sont-elles embarquées ou converties ? Les formules utilisent-elles des polices
   externes ? Si le rendu diffère, documente la parade (option de rendu, ou `<text>` vectorisé). Si
   aucun Chromium n'est disponible dans ta session, dis-le dans la PR et teste avec un SVG écrit à
   la main qui embarque une police en `@font-face` `data:`.
9. Tests Django : route (200, en-têtes, 404 sur un nom invalide), réécriture à l'ingestion
   (idempotence, slug composite), upload R2 (clés). Puis `make ci` au vert.
10. Docs : `docs/CORRIGES.md` (section « Figures » : contrat ci-dessus, règles de syntaxe, interdits),
   `docs/PIPELINE.md`, `docs/LOCAL-DOCS-R2.md` (nouvelles clés), `CLAUDE.md` (site de consultation).

## Livraison

Commits en français, petits et thématiques. Pousse `corriges-figures`, puis ouvre **une PR vers
`master`** avec `gh pr create` : résumé, choix techniques, procédure de MEP (ordre : déployer, envoyer
les SVG sur R2, réingérer, rattacher les épreuves communes), et comment tester en local
(`make dev`). Termine le corps de la PR par
`🤖 Generated with [Claude Code](https://claude.com/claude-code)`. **Ne fusionne pas.**
